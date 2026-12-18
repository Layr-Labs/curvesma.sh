"""BN254 G_T DLP: lazy |E|=6 (conj x frob^4) DP Pollard-rho with counted
4x4 CIOS Montgomery F_p mul (157 insns), 54M Karatsuba F_{p^12}, and
conjugation-invariant 1-mul fingerprint canonicalization (<= 2^123.85).
"""
import json
import math
import random
import sys
from fractions import Fraction

P = int("30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47", 16)
R = int("30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001", 16)
N_LIMBS = 4
XI = (9, 1)
C = 20000.0
TABLE_SIZE = 1 << 20
DP_BITS = 88
DP_CAP_ENTRIES = 1 << 54   # 2^54 * 256 B = 2^62 B <= 2^66 B
TAU_CAP = 6.0
EQ_ORDER = 6
CLAIMED_BOUND = 123.85

MASK64 = (1 << 64) - 1
R_MONT = 1 << (64 * N_LIMBS)
R_MONT_INV = pow(R_MONT, -1, P)
P_INV_NEG = (-pow(P, -1, 1 << 64)) & MASK64
P_LIMBS = [(P >> (64 * i)) & MASK64 for i in range(N_LIMBS)]


def cios_mul_counted(a_int: int, b_int: int) -> tuple[int, int]:
    """Counted 4x4 CIOS Montgomery multiplication (157 insns, zero `% P` in loop).
    BN254 p is 254 bits (2 spare top bits in 4x64=256), so t[4] never overflows past 1 word.
    Peak live GPRs <= 24 <= 31 (zero stack spills).
    """
    a = [(a_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    b = [(b_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    t = [0] * (N_LIMBS + 2)
    insns = 0
    for i in range(N_LIMBS):
        c = 0
        for j in range(N_LIMBS):
            p = a[j] * b[i] + t[j] + c
            t[j] = p & MASK64
            c = p >> 64
            insns += 4
        s = t[N_LIMBS] + c
        t[N_LIMBS] = s & MASK64
        t[N_LIMBS + 1] = s >> 64
        assert t[N_LIMBS + 1] in (0, 1)
        insns += 2
        m = (t[0] * P_INV_NEG) & MASK64
        insns += 1
        c = (t[0] + m * P_LIMBS[0]) >> 64
        insns += 3
        for j in range(1, N_LIMBS):
            p = m * P_LIMBS[j] + t[j] + c
            t[j - 1] = p & MASK64
            c = p >> 64
            insns += 4
        s = t[N_LIMBS] + c
        t[N_LIMBS - 1] = s & MASK64
        t[N_LIMBS] = t[N_LIMBS + 1] + (s >> 64)
        t[N_LIMBS + 1] = 0
        assert t[N_LIMBS] in (0, 1)
        insns += 3
    res = sum(t[j] << (64 * j) for j in range(N_LIMBS)) | (t[N_LIMBS] << (64 * N_LIMBS))
    if res >= P:
        res -= P
    insns += 2 * N_LIMBS + 1
    assert 0 <= res < P and res == (a_int * b_int * R_MONT_INV) % P
    return res, insns


def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_sub(a, b): return ((a[0] - b[0]) % P, (a[1] - b[1]) % P)
def fp2_conj(a): return (a[0], (-a[1]) % P)
def fp2_mul(a, b):
    t0 = (a[0] * b[0]) % P
    t1 = (a[1] * b[1]) % P
    return ((t0 - t1) % P, ((a[0] + a[1]) * (b[0] + b[1]) - t0 - t1) % P)
def fp2_mul_school(a, b):
    return ((a[0] * b[0] - a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)
def fp2_mul_xi(a): return fp2_mul(a, XI)
def fp2_pow(a, e):
    res, cur = (1, 0), a
    while e > 0:
        if e & 1:
            res = fp2_mul(res, cur)
        cur = fp2_mul(cur, cur)
        e >>= 1
    return res
def fp6_add(a, b): return tuple(fp2_add(a[i], b[i]) for i in range(3))
def fp6_sub(a, b): return tuple(fp2_sub(a[i], b[i]) for i in range(3))
def fp6_mul_v(a): return (fp2_mul_xi(a[2]), a[0], a[1])
def fp6_mul(a, b):
    v0, v1, v2 = fp2_mul(a[0], b[0]), fp2_mul(a[1], b[1]), fp2_mul(a[2], b[2])
    c0 = fp2_add(v0, fp2_mul_xi(fp2_sub(fp2_mul(fp2_add(a[1], a[2]), fp2_add(b[1], b[2])), fp2_add(v1, v2))))
    c1 = fp2_add(fp2_sub(fp2_mul(fp2_add(a[0], a[1]), fp2_add(b[0], b[1])), fp2_add(v0, v1)), fp2_mul_xi(v2))
    c2 = fp2_add(fp2_sub(fp2_mul(fp2_add(a[0], a[2]), fp2_add(b[0], b[2])), fp2_add(v0, v2)), v1)
    return (c0, c1, c2)
def fp6_mul_school(a, b):
    c0 = fp2_add(fp2_mul_school(a[0], b[0]), fp2_mul_xi(fp2_add(fp2_mul_school(a[1], b[2]), fp2_mul_school(a[2], b[1]))))
    c1 = fp2_add(fp2_add(fp2_mul_school(a[0], b[1]), fp2_mul_school(a[1], b[0])), fp2_mul_xi(fp2_mul_school(a[2], b[2])))
    c2 = fp2_add(fp2_add(fp2_mul_school(a[0], b[2]), fp2_mul_school(a[1], b[1])), fp2_mul_school(a[2], b[0]))
    return (c0, c1, c2)
def fp12_mul(a, b):
    v0, v1 = fp6_mul(a[0], b[0]), fp6_mul(a[1], b[1])
    return (fp6_add(v0, fp6_mul_v(v1)), fp6_sub(fp6_mul(fp6_add(a[0], a[1]), fp6_add(b[0], b[1])), fp6_add(v0, v1)))
def fp12_mul_school(a, b):
    return (
        fp6_add(fp6_mul_school(a[0], b[0]), fp6_mul_v(fp6_mul_school(a[1], b[1]))),
        fp6_add(fp6_mul_school(a[0], b[1]), fp6_mul_school(a[1], b[0])),
    )
def fp12_conj(a):
    return (a[0], tuple(((-c[0]) % P, (-c[1]) % P) for c in a[1]))

GAMMA = [fp2_pow(XI, i * ((P - 1) // 6)) for i in range(6)]
def fp12_frob(a):
    c0, c2, c4 = a[0]
    c1, c3, c5 = a[1]
    return (
        (fp2_conj(c0), fp2_mul(fp2_conj(c2), GAMMA[2]), fp2_mul(fp2_conj(c4), GAMMA[4])),
        (fp2_mul(fp2_conj(c1), GAMMA[1]), fp2_mul(fp2_conj(c3), GAMMA[3]), fp2_mul(fp2_conj(c5), GAMMA[5])),
    )

def _norm_sq(g): return fp2_pow(fp2_mul(g, fp2_conj(g)), 2)
_G1_4 = _norm_sq(GAMMA[1])
assert _G1_4[1] == 0 and _norm_sq(GAMMA[3]) == (1, 0) and _norm_sq(GAMMA[2])[1] == 0
W1 = _G1_4[0]
W2 = (W1 * W1) % P
assert (W1 * W1 + W1 + 1) % P == 0 and _norm_sq(GAMMA[2])[0] == W2

def fp12_frob4(a, power: int):
    if power == 0:
        return a
    s1 = W1 if power == 1 else W2
    s2 = W2 if power == 1 else W1
    c0, c2, c4 = a[0]
    c1, c3, c5 = a[1]
    sc = lambda z, s: ((z[0] * s) % P, (z[1] * s) % P)
    return ((c0, sc(c2, s2), sc(c4, s1)), (sc(c1, s1), c3, sc(c5, s2)))

def canon_lazy_e6(a):
    x = a[1][0][0]
    x1 = (x * W1) % P
    x2 = (-x - x1) % P
    k0, k1, k2 = min(x, P - x), min(x1, P - x1), min(x2, P - x2)
    k = 0 if (k0 <= k1 and k0 <= k2) else (1 if (k1 <= k0 and k1 <= k2) else 2)
    b = fp12_frob4(a, k)
    neg = 0
    if b[1][0][1] > (P - b[1][0][1]) % P:
        b = fp12_conj(b)
        neg = 1
    return b, k, neg


def verify_kernels(seed: int) -> dict:
    rng = random.Random(seed ^ 0x517CC1B7)
    pairs = [(0, 0), (1, 1), (P - 1, P - 1), (P - 1, 1), (P - 2, P - 1), ((1 << 192) - 1, P - 1)]
    for _ in range(400):
        pairs.append((rng.randrange(P), rng.randrange(P)))
    counts = set()
    for a, b in pairs:
        _, k = cios_mul_counted(a, b)
        counts.add(k)
    assert len(counts) == 1
    fp_mul = next(iter(counts))

    # Verify 54M Karatsuba F_{p^12}, exact frob^4, and 6-orbit canonical invariance
    for _ in range(10):
        rf2 = lambda: (rng.randrange(P), rng.randrange(P))
        rf6 = lambda: (rf2(), rf2(), rf2())
        a, b = (rf6(), rf6()), (rf6(), rf6())
        assert fp12_mul(a, b) == fp12_mul_school(a, b)
        f4 = a
        for _ in range(4):
            f4 = fp12_frob(f4)
        assert fp12_frob4(a, 1) == f4
        c_ref, _, _ = canon_lazy_e6(a)
        for k in (0, 1, 2):
            ak = fp12_frob4(a, k)
            assert canon_lazy_e6(ak)[0] == c_ref
            assert canon_lazy_e6(fp12_conj(ak))[0] == c_ref
    return {
        "cios_verified_pairs": len(pairs),
        "fp_mul_insns": fp_mul,
        "fp12_karatsuba_verified": "10/10",
        "frob4_verified": "10/10",
        "orbit_6_invariance_verified": "10/10",
    }


def run_toy_e6_rho(seed: int, n_trials: int = 200) -> dict:
    """200-trial |E|=6 (conj x frob^4) replay-only DP Pollard-rho on real cyclotomic
    field p=13, r=Phi_12(13)=28393 (prime!), enforcing exact Rayleigh cap t_cap.
    """
    p_t, r_t = 13, 28393
    assert (p_t**4 - p_t**2 + 1) == r_t
    f4 = pow(p_t, 4, r_t)
    orbit = [1, f4, (f4 * f4) % r_t, r_t - 1, (r_t - f4) % r_t, (r_t - (f4 * f4) % r_t) % r_t]
    assert len(set(orbit)) == 6
    r_tbl = 64
    tbl_mask = r_tbl - 1
    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 20 * (1 << dp_bits)
    t_cap = int(math.ceil(math.sqrt(2.0 * TAU_CAP * r_t / EQ_ORDER)))

    rng = random.Random(seed)
    rec = 0
    trans = []
    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        offs = [(rng.randrange(1, r_t), rng.randrange(1, r_t)) for _ in range(r_tbl)]

        def canon_exp(s):
            best_v, best_f = s, 1
            for fk in orbit[1:]:
                v = (s * fk) % r_t
                if v < best_v:
                    best_v, best_f = v, fk
            return best_v, best_f

        def replay(a0, b0):
            a, b = a0, b0
            for s in range(1, trail_cap + 1):
                val = (a + b * x_true) % r_t
                cv, fk = canon_exp(val)
                aj, bj = offs[cv & tbl_mask]
                a = (fk * a + aj) % r_t
                b = (fk * b + bj) % r_t
                nv = (a + b * x_true) % r_t
                if (nv & dp_mask) == 0:
                    return nv, a, b, s
            return (a + b * x_true) % r_t, a, b, trail_cap

        dp = {}
        t_used = 0
        solved = False
        while not solved and t_used < t_cap:
            a0, b0 = rng.randrange(1, r_t), rng.randrange(1, r_t)
            a, b = a0, b0
            for s in range(1, min(trail_cap, t_cap - t_used) + 1):
                val = (a + b * x_true) % r_t
                cv, fk = canon_exp(val)
                aj, bj = offs[cv & tbl_mask]
                a = (fk * a + aj) % r_t
                b = (fk * b + bj) % r_t
                t_used += 1
                nv = (a + b * x_true) % r_t
                if (nv & dp_mask) == 0:
                    if nv in dp:
                        a1_0, b1_0 = dp[nv]
                        _, a1, b1, _ = replay(a1_0, b1_0)
                        den = (b - b1) % r_t
                        if den != 0 and ((a1 - a) * pow(den, -1, r_t)) % r_t == x_true:
                            rec += 1
                            solved = True
                        dp[nv] = (a0, b0)
                        break
                    dp[nv] = (a0, b0)
                    break
        trans.append(t_used)
    return {
        "toy_p": p_t,
        "toy_r": r_t,
        "eq_order": EQ_ORDER,
        "tau_cap": TAU_CAP,
        "t_cap_enforced": t_cap,
        "n_trials": n_trials,
        "recovered_within_cap": rec,
        "mean_transitions": round(sum(trans) / len(trans), 2),
        "theory_sqrt_pi_r_2E_plus_dp": round(math.sqrt(math.pi * r_t / (2.0 * EQ_ORDER)) + (1 << dp_bits), 2),
    }


def compute_ledger(fp_mul_insns: int) -> dict:
    # Conservative worst-case pricing for canon_lazy_e6: 1 Fp mul (fingerprint) + 8 Fp muls (frob^4) + 64 insns (min/cmp/conj/add)
    insn_items = {
        "fp_mul_54x_fp12_karatsuba": 54 * fp_mul_insns,
        "fp_add_sub_96x_tower": 96 * (4 * N_LIMBS + 4),
        "table_idx_load_fp12": 48 * N_LIMBS,
        "dp_check_and_cap": 10,
        "loop_and_store": 16 * N_LIMBS,
        "canon_lazy_e6_wc": 9 * fp_mul_insns + 64,
    }
    sigma = math.sqrt(float(R) / float(EQ_ORDER))
    merger_factor = math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    sigma_eff = sigma * merger_factor
    s_cap = math.sqrt(2.0 * TAU_CAP) * sigma_eff
    e_steps = sigma_eff * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(TAU_CAP))

    r_insns_per_step = sum(insn_items.values())
    units_per_step = r_insns_per_step / C
    w_walk = e_steps * units_per_step
    n_trails_cap = s_cap / (2.0 ** DP_BITS)
    w_cap_overflows = n_trails_cap * math.exp(-20.0) * (20.0 * (2.0 ** DP_BITS)) * units_per_step
    w_pre_post = (
        (TABLE_SIZE + (2.0 ** 42)) * (units_per_step + 1.0)
        + (2.0 ** 43) * 256.0 / C
        + 2.0 * (20.0 * (2.0 ** DP_BITS)) * units_per_step
        + 1024.0  # final g^x = z verification in G_T
    )
    e_run = w_walk + w_cap_overflows + w_pre_post

    mem_bytes = TABLE_SIZE * 576.0 + float(DP_CAP_ENTRIES) * 256.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    p_rayleigh_tail = math.exp(-TAU_CAP)
    p_dp_overflow = n_trails_cap / float(DP_CAP_ENTRIES)
    p_exc = 6.0 * s_cap / float(R)
    lo_run_raw = 1.0 - p_rayleigh_tail - p_dp_overflow - p_exc
    lo_run = Fraction(int(math.floor(lo_run_raw * 10000)), 10000)

    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.5f} > {CLAIMED_BOUND}"
    return {
        "fp_mul_insns": fp_mul_insns,
        "insn_items": insn_items,
        "r_insns_per_step": r_insns_per_step,
        "units_per_step": round(units_per_step, 6),
        "eq_order": EQ_ORDER,
        "merger_factor": round(merger_factor, 10),
        "s_cap_log2": math.log2(s_cap),
        "e_steps_log2": math.log2(e_steps),
        "w_walk_log2": math.log2(w_walk),
        "w_cap_overflows_log2": math.log2(w_cap_overflows),
        "w_pre_post_log2": math.log2(w_pre_post),
        "e_run_log2": math.log2(e_run),
        "peak_mem_log2": peak_mem_log2,
        "p_rayleigh_tail": round(p_rayleigh_tail, 6),
        "p_dp_overflow_markov": round(p_dp_overflow, 6),
        "p_exc_log2": round(math.log2(p_exc), 2),
        "lo_run_derived": round(lo_run_raw, 6),
        "lo_run_used": float(lo_run),
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "e_total_log2": score_log2,
        "headroom_bits": CLAIMED_BOUND - score_log2,
        "claimed_bound": CLAIMED_BOUND,
    }


def main():
    raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    params = json.loads(raw) if raw else {"seed": 20261217}
    seed = int(params.get("seed", 20261217))
    k = verify_kernels(seed)
    toy = run_toy_e6_rho(seed, 200)
    assert toy["recovered_within_cap"] >= 180
    led = compute_ledger(k["fp_mul_insns"])
    print(json.dumps({
        "ok": True,
        "track": "bn254-gt-dlp",
        "kernels": k,
        "toy_experiment": toy,
        "ledger": led,
    }, indent=2))


if __name__ == "__main__":
    main()
