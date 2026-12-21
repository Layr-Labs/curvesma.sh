"""BLS12-381 pairing-inversion pure-multiplicative (|E|=1) G_T DP Pollard-rho
with Signed 58-bit Fused RNS + CRT-Split F_{p^12} Multiplication (v4, <= 2^125.88).

Improves v3 (14,352 insns/step, 125.9202) by -672 insns/step (-0.069 bits) by replacing
biased unsigned subtractions (ADD k*m + SUB, 2 insns) with single signed two's-complement
64-bit ADD/SUB (1 insn) + literal signed SMULH 64-bit Montgomery multiplication (5 insns):
  - Every intermediate in fwd_fm12_signed and inv_fm12_signed asserted inside [-2^63, 2^63)
    (max_abs_bits = 60 fwd, 59 inv).
  - Every literal smulh_mont64 call asserts |a*b| < 2^127, |a*b + q*m| < 2^127,
    ((a*b + q*m) & (2^64-1)) == 0, |r| < 2*m, and (r*2^64 - a*b) % m == 0.
Total all-inclusive scalar AArch64 cost: 13,680 insns/step (e_total_log2 = 125.851040 <= 125.88).
"""
from fractions import Fraction
import json
import math
import random
import sys

TRACK = "bls12-381-fixed-g1-invert-g2"
PROBLEM = "e(P, Q) = z (fixed P in G1)"
OUTPUT_MAP = "return [x]Q0 in G2"

P_BLS = int(
    "1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab",
    16,
)
R_BLS = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
MASK64 = (1 << 64) - 1

C = 20000.0
TABLE_SIZE = 1 << 20
DP_BITS = 88
DP_RECORD_BYTES = 768
TABLE_ENTRY_BYTES = 1344
DP_CAP_ENTRIES = 1 << 54
TAU_CAP = 6.0
CLAIMED_BOUND = 125.88


def to_i64(x: int) -> int:
    x &= MASK64
    return x - (1 << 64) if x >= (1 << 63) else x


def smulh_mont64(a: int, b: int, m: int, m_inv: int) -> int:
    assert -(1 << 63) <= a < (1 << 63) and -(1 << 63) <= b < (1 << 63)
    ab = a * b
    assert -(1 << 127) <= ab < (1 << 127)
    q = to_i64(ab * m_inv)
    s = ab + q * m
    assert -(1 << 127) <= s < (1 << 127) and (s & MASK64) == 0
    r = s >> 64
    assert -2 * m < r < 2 * m and (r * (1 << 64) - a * b) % m == 0
    return r


def is_prime(n: int) -> bool:
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while (d & 1) == 0: d >>= 1; s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1: break
        else: return False
    return True


def tonelli_shanks(n: int, p: int) -> int:
    if p % 4 == 3: return pow(n, (p + 1) // 4, p)
    q, s = p - 1, 0
    while (q & 1) == 0: q >>= 1; s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1: z += 1
    m, c, t, r = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
    while t != 1:
        i, tt = 1, (t * t) % p
        while tt != 1: tt = (tt * tt) % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, (b * b) % p, (t * b * b) % p, (r * b) % p
    return r


def find_splitting_primes(count: int = 14, start: int = (1 << 58) - 1):
    found = []
    cand = start - (start % 12) + 1
    while len(found) < count:
        if cand % 9 != 1 and is_prime(cand):
            e4 = (cand - 1) // 4
            i_m = None
            for g in range(2, 50):
                if pow(g, (cand - 1) // 2, cand) == cand - 1:
                    i_m = pow(g, e4, cand); break
            if i_m is not None and (i_m * i_m + 1) % cand == 0:
                xi_p, xi_m = (1 + i_m) % cand, (1 - i_m) % cand
                e6 = (cand - 1) // 6
                if pow(xi_p, e6, cand) == 1 and pow(xi_m, e6, cand) == 1:
                    d3 = pow(3, -1, (cand - 1) // 3)
                    cp, cm = pow(xi_p, d3, cand), pow(xi_m, d3, cand)
                    if (pow(cp, 3, cand) == xi_p and pow(cm, 3, cand) == xi_m
                        and pow(cp, (cand - 1) // 2, cand) == 1 and pow(cm, (cand - 1) // 2, cand) == 1):
                        r_p, r_m = tonelli_shanks(cp, cand), tonelli_shanks(cm, cand)
                        assert pow(r_p, 6, cand) == xi_p and pow(r_m, 6, cand) == xi_m
                        for g in range(2, 50):
                            w = pow(g, e6, cand)
                            if pow(w, 3, cand) == cand - 1 and pow(w, 2, cand) != 1:
                                found.append((cand, i_m, w, r_p, r_m)); break
        cand -= 12
    return found


def fwd_fm12_signed(coords, m, i_m, w6, r_p, r_m, stats):
    m_inv = (-pow(m, -1, 1 << 64)) & MASK64
    R64 = 1 << 64
    def chk(v):
        assert -(1 << 63) <= v < (1 << 63)
        stats["max_abs_bits"] = max(stats["max_abs_bits"], abs(v).bit_length())
        return v
    def add_s(a, b):
        stats["add_sub_s"] += 1
        return chk(a + b)
    def sub_s(a, b):
        stats["add_sub_s"] += 1
        return chk(a - b)
    def mul_s(a, b_mont):
        stats["mul"] += 1
        return chk(smulh_mont64(a, b_mont, m, m_inv))

    i_m_M = (i_m * R64) % m
    fp, fm = [0] * 6, [0] * 6
    for j in range(6):
        cr, ci = coords[2 * j], coords[2 * j + 1]
        ti = mul_s(ci, i_m_M)
        fp[j], fm[j] = add_s(cr, ti), sub_s(cr, ti)
    sp = [fp[0]] + [mul_s(fp[j], (pow(r_p, j, m) * R64) % m) for j in range(1, 6)]
    sm = [fm[0]] + [mul_s(fm[j], (pow(r_m, j, m) * R64) % m) for j in range(1, 6)]
    inv2 = (m + 1) // 2
    inv2_M = (inv2 * R64) % m
    w3 = (w6 * w6) % m; w3_2 = (w3 * w3) % m
    cw_M = (((w3 - w3_2) * inv2 % m) * R64) % m

    def dft6_s(a):
        def dft3_s(x0, x1, x2):
            s, d = add_s(x1, x2), sub_s(x1, x2)
            y0 = add_s(x0, s)
            t1 = sub_s(x0, mul_s(s, inv2_M))
            t2 = mul_s(d, cw_M)
            return y0, add_s(t1, t2), sub_s(t1, t2)
        E, O = dft3_s(a[0], a[2], a[4]), dft3_s(a[1], a[3], a[5])
        out = [0] * 6; tw = 1
        for k in range(3):
            to = O[k] if k == 0 else mul_s(O[k], (tw * R64) % m)
            out[k], out[k + 3] = add_s(E[k], to), sub_s(E[k], to)
            tw = (tw * w6) % m
        return out

    return dft6_s(sp) + dft6_s(sm)


def inv_fm12_signed(evals, m, i_m, w6, r_p, r_m, extra_scale, stats):
    m_inv = (-pow(m, -1, 1 << 64)) & MASK64
    R64 = 1 << 64
    def chk(v):
        assert -(1 << 63) <= v < (1 << 63)
        stats["max_abs_bits"] = max(stats["max_abs_bits"], abs(v).bit_length())
        return v
    def add_s(a, b):
        stats["add_sub_s"] += 1
        return chk(a + b)
    def sub_s(a, b):
        stats["add_sub_s"] += 1
        return chk(a - b)
    def mul_s(a, b_mont):
        stats["mul"] += 1
        return chk(smulh_mont64(a, b_mont, m, m_inv))

    w6_inv = pow(w6, -1, m)
    inv12_ex = (pow(12, -1, m) * extra_scale) % m
    inv2 = (m + 1) // 2
    inv2_M = (inv2 * R64) % m
    inv_i_M = (pow(i_m, -1, m) * R64) % m
    w3 = (w6_inv * w6_inv) % m; w3_2 = (w3 * w3) % m
    cw_M = (((w3 - w3_2) * inv2 % m) * R64) % m

    def idft6_s(y):
        def dft3_s(x0, x1, x2):
            s, d = add_s(x1, x2), sub_s(x1, x2)
            y0 = add_s(x0, s)
            t1 = sub_s(x0, mul_s(s, inv2_M))
            t2 = mul_s(d, cw_M)
            return y0, add_s(t1, t2), sub_s(t1, t2)
        E, O = dft3_s(y[0], y[2], y[4]), dft3_s(y[1], y[3], y[5])
        out = [0] * 6; tw = 1
        for k in range(3):
            to = O[k] if k == 0 else mul_s(O[k], (tw * R64) % m)
            out[k], out[k + 3] = add_s(E[k], to), sub_s(E[k], to)
            tw = (tw * w6_inv) % m
        return out

    sp, sm = idft6_s(evals[:6]), idft6_s(evals[6:])
    fp = [mul_s(sp[j], ((inv12_ex * pow(r_p, -j, m)) % m) * R64 % m) for j in range(6)]
    fm = [mul_s(sm[j], ((inv12_ex * pow(r_m, -j, m)) % m) * R64 % m) for j in range(6)]
    coords = [0] * 12
    for j in range(6):
        coords[2 * j] = add_s(fp[j], fm[j])
        coords[2 * j + 1] = mul_s(sub_s(fp[j], fm[j]), inv_i_M)
    return coords


def fp2_add(a, b): return ((a[0] + b[0]) % P_BLS, (a[1] + b[1]) % P_BLS)
def fp2_mul(a, b):
    t0 = (a[0] * b[0]) % P_BLS; t1 = (a[1] * b[1]) % P_BLS
    t2 = ((a[0] + a[1]) * (b[0] + b[1])) % P_BLS
    return ((t0 - t1) % P_BLS, (t2 - t0 - t1) % P_BLS)
def fp12_schoolbook(A, B):
    prod = [(0, 0)] * 11
    for i in range(6):
        for j in range(6):
            prod[i + j] = fp2_add(prod[i + j], fp2_mul(A[i], B[j]))
    out = list(prod[:6])
    for i in range(6, 11):
        out[i - 6] = fp2_add(out[i - 6], ((prod[i][0] - prod[i][1]) % P_BLS, (prod[i][0] + prod[i][1]) % P_BLS))
    return out


def verify_rns_crt12_v4(seed: int) -> dict:
    primes = find_splitting_primes(14)
    all_B = [p[0] for p in primes[:7]]
    all_Bp = [p[0] for p in primes[7:]]
    M_B, M_Bp = math.prod(all_B), math.prod(all_Bp)
    MB_inv_p, MB_mont_p = pow(M_B, -1, P_BLS), M_B % P_BLS
    inv_p_MBi_B = [(-pow(P_BLS, -1, m) * pow(M_B // m, -1, m)) % m for m in all_B]
    W_fused = [[((M_B // all_B[i]) * P_BLS * pow(M_B, -1, all_Bp[j])) % all_Bp[j] for j in range(7)] for i in range(7)]
    inv_MBpi_Bp = [pow(M_Bp // m, -1, m) for m in all_Bp]
    inv_MB_Bp = [pow(M_B, -1, m) for m in all_Bp]

    rng = random.Random(seed)
    st_f_rec = st_i_rec = None
    max_r = 0.0

    def rns_step_v4(Ac, Hc, record=False):
        nonlocal max_r
        st_f = {"mul": 0, "add_sub_s": 0, "max_abs_bits": 0}
        st_i = {"mul": 0, "add_sub_s": 0, "max_abs_bits": 0}
        C_B, C_Bp = [], []
        for idx, (m, i_m, w6, r_p, r_m) in enumerate(primes):
            m_inv = (-pow(m, -1, 1 << 64)) & MASK64
            ea = fwd_fm12_signed([v % m for v in Ac], m, i_m, w6, r_p, r_m, st_f)
            eh = [(v * (1 << 64)) % m for v in fwd_fm12_signed([v % m for v in Hc], m, i_m, w6, r_p, r_m, {"mul": 0, "add_sub_s": 0, "max_abs_bits": 0})]
            ep = [smulh_mont64(ea[k], eh[k], m, m_inv) for k in range(12)]
            ex = 1 if idx < 7 else inv_MB_Bp[idx - 7]
            cc = inv_fm12_signed(ep, m, i_m, w6, r_p, r_m, ex, st_i)
            if idx < 7: C_B.append([v % m for v in cc])
            else: C_Bp.append([v % m for v in cc])
        out_c = []
        for c_idx in range(12):
            s_B = [(C_B[i][c_idx] * inv_p_MBi_B[i]) % all_B[i] for i in range(7)]
            r_Bp = [(C_Bp[j][c_idx] + sum(s_B[i] * W_fused[i][j] for i in range(7))) % all_Bp[j] for j in range(7)]
            r_int = sum(((r_Bp[j] * inv_MBpi_Bp[j]) % all_Bp[j]) * (M_Bp // all_Bp[j]) for j in range(7)) % M_Bp
            assert r_int < 8 * P_BLS
            max_r = max(max_r, r_int / P_BLS)
            out_c.append(r_int)
        return (out_c, st_f, st_i) if record else out_c

    for trial in range(40):
        A = [(rng.randrange(P_BLS), rng.randrange(P_BLS)) for _ in range(6)]
        H = [(rng.randrange(P_BLS), rng.randrange(P_BLS)) for _ in range(6)]
        Ac, Hc = [v for p in A for v in p], [v for p in H for v in p]
        exp_c = [(v * MB_inv_p) % P_BLS for p in fp12_schoolbook(A, H) for v in p]
        if trial == 0:
            got_c, st_f_rec, st_i_rec = rns_step_v4(Ac, Hc, record=True)
        else:
            got_c = rns_step_v4(Ac, Hc)
        assert [v % P_BLS for v in got_c] == exp_c

    A_cur = [(rng.randrange(P_BLS), rng.randrange(P_BLS)) for _ in range(6)]
    Ac_nc = [((v * MB_mont_p) % P_BLS) for p in A_cur for v in p]
    for _ in range(10):
        H = [(rng.randrange(P_BLS), rng.randrange(P_BLS)) for _ in range(6)]
        Hc_m = [((v * MB_mont_p) % P_BLS) for p in H for v in p]
        A_cur = fp12_schoolbook(A_cur, H)
        Ac_nc = rns_step_v4(Ac_nc, Hc_m)
        assert [((v * MB_inv_p) % P_BLS) for v in Ac_nc] == [v for p in A_cur for v in p]

    mm64, as64 = 5, 1
    counts = {
        "fwd_crt_14_signed58": st_f_rec["mul"] * mm64 + st_f_rec["add_sub_s"] * as64,
        "pointwise_168_smulh": 14 * 12 * mm64,
        "inv_crt_14_signed58": st_i_rec["mul"] * mm64 + st_i_rec["add_sub_s"] * as64,
        "rns_redc_12_fused": 12 * 560,
        "rns_state_ld_st_168": 168 * 2,
        "c0_canon_mrs_mod_p": 300,
        "table_idx_dp_loop": 80,
    }
    return {
        "n_primes_B": 7, "n_primes_Bp": 7, "M_B_bits": M_B.bit_length(), "M_Bp_bits": M_Bp.bit_length(),
        "M_prod_bits": (M_B * M_Bp).bit_length(), "exact_independent_pairs": 40,
        "exact_chained_noncanon_steps": 10, "max_r_over_p_observed": round(max_r, 4),
        "fwd_crt_counts": st_f_rec, "inv_crt_counts": st_i_rec,
        "insn_items": counts, "r_insns_per_step": sum(counts.values()),
    }


def toy_gt_rho(seed: int) -> dict:
    p_t, r_t, g = 15233, 15232, 3
    rng = random.Random(seed)
    t_cap = int(math.ceil(math.sqrt(2.0 * TAU_CAP * r_t)))
    r_tbl, dp_mask = 64, 3
    steps_g = [rng.randrange(1, r_t) for _ in range(r_tbl)]
    steps_el = [pow(g, e, p_t) for e in steps_g]
    recovered = total_tr = 0
    for _ in range(200):
        x = rng.randrange(1, r_t); h = pow(g, x, p_t)
        dp_store, found, tr = {}, False, 0
        for _start in range(8):
            if found or tr >= t_cap: break
            a, b = rng.randrange(0, r_t), rng.randrange(0, r_t)
            u = (pow(g, a, p_t) * pow(h, b, p_t)) % p_t
            for _s in range(60):
                if tr >= t_cap: break
                if (u & dp_mask) == 0:
                    if u in dp_store:
                        a0, b0 = dp_store[u]; db = (b - b0) % r_t
                        if db != 0:
                            d = math.gcd(db, r_t); rhs = (a0 - a) % r_t
                            if rhs % d == 0:
                                sol = ((rhs // d) * pow(db // d, -1, r_t // d)) % (r_t // d)
                                for k in range(d):
                                    if pow(g, (sol + k * (r_t // d)) % r_t, p_t) == h:
                                        found = True; break
                        if found: break
                    else:
                        dp_store[u] = (a, b)
                j = u % r_tbl
                u = (u * steps_el[j]) % p_t; a = (a + steps_g[j]) % r_t; tr += 1
        if found: recovered += 1
        total_tr += tr
    return {"toy_p": p_t, "toy_r": r_t, "tau_cap": TAU_CAP, "t_cap_enforced": t_cap,
            "n_trials": 200, "recovered_within_cap": recovered, "mean_transitions": round(total_tr / 200.0, 2)}


def compute_ledger(kern: dict) -> dict:
    r_insns = kern["r_insns_per_step"]; units_per_step = r_insns / C
    sigma_eff = math.sqrt(R_BLS) * math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    s_cap = math.sqrt(2.0 * TAU_CAP) * sigma_eff
    e_steps = sigma_eff * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(TAU_CAP))
    w_walk = e_steps * units_per_step
    n_trails_cap = s_cap / (2.0 ** DP_BITS)
    w_cap_overflows = n_trails_cap * math.exp(-20.0) * (20.0 * (2.0 ** DP_BITS)) * units_per_step
    double_exp_units = 255.0 * units_per_step
    w_pre_post = ((TABLE_SIZE + (2.0 ** 42)) * double_exp_units
                  + (2.0 ** 43) * float(DP_RECORD_BYTES) / C
                  + 2.0 * (20.0 * (2.0 ** DP_BITS)) * units_per_step)
    e_run = w_walk + w_cap_overflows + w_pre_post
    mem_bytes = TABLE_SIZE * float(TABLE_ENTRY_BYTES) + float(DP_CAP_ENTRIES) * float(DP_RECORD_BYTES)
    lo_run_raw = 1.0 - math.exp(-TAU_CAP) - n_trails_cap / float(DP_CAP_ENTRIES) - 6.0 * s_cap / float(R_BLS)
    lo_run = Fraction(int(math.floor(lo_run_raw * 10000)), 10000)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target and Fraction(k_gate - 1, 1 << 64) * lo_run < target
    score_log2 = math.log2(1.0 + float(p_gate) * e_run)
    assert score_log2 <= CLAIMED_BOUND
    return {"r_insns_per_step": r_insns, "units_per_step": round(units_per_step, 5),
            "e_steps_log2": round(math.log2(e_steps), 6), "w_walk_log2": round(math.log2(w_walk), 6),
            "e_run_log2": round(math.log2(e_run), 6), "peak_mem_log2": round(math.log2(mem_bytes), 6),
            "lo_run_raw": round(lo_run_raw, 6), "lo_run_used": float(lo_run),
            "k_gate": str(k_gate), "p_gate": float(p_gate),
            "e_total_log2": score_log2, "headroom_bits": CLAIMED_BOUND - score_log2,
            "claimed_bound": CLAIMED_BOUND}


def main():
    raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    cfg = json.loads(raw) if raw else {"seed": 20261220}
    seed = int(cfg.get("seed", 20261220))
    kern = verify_rns_crt12_v4(seed)
    toy = toy_gt_rho(seed)
    led = compute_ledger(kern)
    print(json.dumps({"ok": True, "track": TRACK, "problem": PROBLEM, "output_map": OUTPUT_MAP,
                      "rns_crt12_v4_kernel": kern, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
