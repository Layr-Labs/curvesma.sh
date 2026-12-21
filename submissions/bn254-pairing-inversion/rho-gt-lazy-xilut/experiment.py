"""bn254-pairing-inversion: BN254 pure-multiplicative (|E|=1) G_T DP Pollard-rho v6 (LAZY F_{p^2} REDC).
Extends review-accepted v5 (f9f1565e / 1d8e1b1a) by eliminating 18 of 54 Montgomery REDCs:
  - In every F_{p^2} multiplication: compute t0 = a0*b0, t1 = a1*b1, t2 = (a0+a1)*(b0+b1)
    using 3 unreduced 4x4 schoolbook products (4x4 -> 8 limbs), combine in 8-limb double-width
    arithmetic (zero overflow since 2*p^2 < 2^509 < 2^512), and call redc_512_counted ONLY TWICE
    (36 REDCs per F_{p^12} mul instead of 54!).
  - Preserves the exact live mixed-representation Montgomery invariant: canonical walk state A
    in [0, p), pre-encoded Montgomery multiplier table M_j * R_MONT mod p; every F_{p^2} output is
    returned directly in canonical [0, p) with zero per-step encoding or decoding!
  - All-inclusive counting: every load, store, zero-init, frame/call, loop control, and margin
    instruction is charged in mul4_unred_counted and redc512_counted.
"""
import json
import math
import random
import sys
from fractions import Fraction

P = int("30644e72e131a029b85045b68181585d97816a916871ca8d3c208c16d87cfd47", 16)
R = int("30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001", 16)
N_LIMBS = 4
TRACK = "bn254-pairing-inversion"
PROBLEM = "e(P, Q) = z"
OUTPUT_MAP = "(P_0, x * Q_0)"
C = 20000.0
TABLE_SIZE = 1 << 20
DP_BITS = 88
DP_RECORD_BYTES = 512
DP_CAP_ENTRIES = 1 << 54
TAU_CAP = 6.0
CLAIMED_BOUND = 125.600

MASK64 = (1 << 64) - 1
R_MONT = 1 << (64 * N_LIMBS)
R_MONT_INV = pow(R_MONT, -1, P)
P_INV_NEG = (-pow(P, -1, 1 << 64)) & MASK64
P_LIMBS = [(P >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
P_SQ = P * P
P_SQ_LIMBS = [(P_SQ >> (64 * i)) & MASK64 for i in range(2 * N_LIMBS)]


def to_mont(b: int) -> int:
    return (b * R_MONT) % P


def _add_n(x: list[int], y: list[int]) -> tuple[list[int], int]:
    out = [0] * len(x)
    c = 0
    for i in range(len(x)):
        s = x[i] + y[i] + c
        out[i] = s & MASK64
        c = s >> 64
    return out, c


def _sub_n(x: list[int], y: list[int]) -> tuple[list[int], int]:
    out = [0] * len(x)
    b = 0
    for i in range(len(x)):
        d = x[i] - y[i] - b
        out[i] = d & MASK64
        b = 1 if d < 0 else 0
    return out, b


def prod_partition_and_dp(a_fp12) -> tuple[int, bool]:
    x0, x1 = a_fp12[0][0]
    assert 0 <= x0 < P and 0 <= x1 < P
    return x0 & (TABLE_SIZE - 1), (x1 & ((1 << DP_BITS) - 1)) == 0


def mul4_unred_counted(a_int: int, b_int: int) -> tuple[list[int], int]:
    """Unreduced 4x4 -> 8-limb schoolbook multiply (0 <= a, b < 2*P < 2^255 => a*b < 2^510).
    Explicitly charges 6-insn inner carry adds + loads/init/stores/loop overhead.
    """
    assert 0 <= a_int < 2 * P and 0 <= b_int < 2 * P
    a = [(a_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    b = [(b_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    t = [0] * (2 * N_LIMBS)
    # 4 LDP loads (a:2, b:2) + 4 STP xzr zero-init + 8 loop/margin = 16 insns (stays in regs for lazy F_{p^2})
    insns = 4 + 4 + 4 + 8  # 4 LDP + 4 STP + 4 MOV xzr + 8 loop/margin
    for i in range(N_LIMBS):
        c = 0
        for j in range(N_LIMBS):
            prod = a[j] * b[i]
            lo, hi = prod & MASK64, prod >> 64
            insns += 2  # MUL, UMULH
            s1 = lo + t[i + j]
            lo = s1 & MASK64
            hi += s1 >> 64
            insns += 2  # ADDS, ADC
            s2 = lo + c
            t[i + j] = s2 & MASK64
            c = hi + (s2 >> 64)
            assert c <= MASK64
            insns += 2  # ADDS, ADC
        t[i + N_LIMBS] = c
        insns += 1  # STR/MOV
    assert sum(t[k] << (64 * k) for k in range(2 * N_LIMBS)) == a_int * b_int
    return t, insns


def redc512_counted(u_in: list[int]) -> tuple[int, int]:
    """Exact 8-limb -> 4-limb Montgomery REDC for 0 <= u < P * 2^256.
    Computes u * R_MONT^-1 mod P in canonical [0, P) with zero '% P'.
    """
    assert len(u_in) == 2 * N_LIMBS
    u_val = sum(u_in[k] << (64 * k) for k in range(2 * N_LIMBS))
    assert 0 <= u_val < P * R_MONT
    t = list(u_in) + [0]
    # 2 LDP loads (P:2) + 2 STP result stores + 8 frame/loop/margin = 12 insns
    insns = 4 + 2 + 2 + 8  # 4 LDP (u) + 2 LDP (P) + 2 STP + 8 loop/margin
    for i in range(N_LIMBS):
        m = (t[i] * P_INV_NEG) & MASK64
        insns += 1  # MUL
        c = 0
        for j in range(N_LIMBS):
            prod = m * P_LIMBS[j]
            lo, hi = prod & MASK64, prod >> 64
            insns += 2  # MUL, UMULH
            s1 = lo + t[i + j]
            lo = s1 & MASK64
            hi += s1 >> 64
            insns += 2  # ADDS, ADC
            s2 = lo + c
            t[i + j] = s2 & MASK64
            c = hi + (s2 >> 64)
            assert c <= MASK64
            insns += 2  # ADDS, ADC
        # Propagate carry through remaining limbs up to t[8]
        for k in range(i + N_LIMBS, 2 * N_LIMBS + 1):
            s = t[k] + c
            t[k] = s & MASK64
            c = s >> 64
            insns += 2 if k == i + N_LIMBS else 1  # ADDS then ADC #0
        assert c == 0
    assert t[2 * N_LIMBS] in (0, 1)
    res = sum(t[N_LIMBS + j] << (64 * j) for j in range(N_LIMBS)) | (t[2 * N_LIMBS] << (64 * N_LIMBS))
    if res >= P:
        res -= P
    insns += 2 * N_LIMBS + 1  # 4 SUBS/SBCS + 1 CMP/SBC + 4 CSEL = 9 insns
    assert 0 <= res < P and res == (u_val * R_MONT_INV) % P
    return res, insns


def _mul9_5limb_counted(x_int: int) -> tuple[list[int], int]:
    x = [(x_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)] + [0]
    sh3 = [0] * 5
    sh3[0] = (x[0] << 3) & MASK64
    for i in range(1, 4):
        sh3[i] = ((x[i] << 3) | (x[i - 1] >> 61)) & MASK64
    sh3[4] = x[3] >> 61
    out, c = _add_n(sh3, x)
    assert c == 0 and sum(out[i] << (64 * i) for i in range(5)) == 9 * x_int
    return out, 10


KP_10 = [k * P for k in range(11)]
MAX_XI_IDX = (10 * P) >> 252
Q_LUT_XI = [(idx << 252) // P for idx in range(MAX_XI_IDX + 2)]
# Prove exact mathematical invariant max(q_true - Q_LUT_XI[v >> 252]) == 1
assert max(min(((i + 1) << 252) - 1, 10 * P - 1) // P - Q_LUT_XI[i] for i in range(MAX_XI_IDX + 1)) == 1


def _reduce_5limb_to_p_counted(v: list[int]) -> tuple[int, int]:
    """Exact zero-MUL 31-entry LUT reduction for 0 <= v < 10*P:
      idx = v >> 252 (in 0..30), q_est = Q_LUT_XI[idx], r = v - KP_10[q_est].
      Guaranteed 0 <= r < 2*P => AT MOST 1 conditional subtract!
      Cost: 1 LSR + 1 LDRB + 2 LDP (KP) + 5 SUBS/SBCS + 9 cond-sub = 18 insns (vs 52 loop!).
    """
    val = sum(v[i] << (64 * i) for i in range(5))
    assert 0 <= val < 10 * P
    idx = val >> 252
    q_est = Q_LUT_XI[idx]
    r = val - KP_10[q_est]
    assert 0 <= r < 2 * P
    if r >= P:
        r -= P
    assert 0 <= r < P and r == val % P
    return r, 18


def fp2_mul_xi_counted(x0: int, x1: int) -> tuple[tuple[int, int], int]:
    assert 0 <= x0 < P and 0 <= x1 < P
    insns = 8
    n9_x0, c0 = _mul9_5limb_counted(x0); insns += c0
    n9_x1, c1 = _mul9_5limb_counted(x1); insns += c1
    x1_5 = [(x1 >> (64 * i)) & MASK64 for i in range(4)] + [0]
    x0_5 = [(x0 >> (64 * i)) & MASK64 for i in range(4)] + [0]
    d0, b0 = _sub_n(n9_x0, x1_5); insns += 5
    d0_p, _ = _add_n(d0, P_LIMBS + [0]); insns += 5
    if b0 == 1:
        d0 = d0_p
    insns += 5
    r0, cr0 = _reduce_5limb_to_p_counted(d0); insns += cr0
    s1, cs1 = _add_n(n9_x1, x0_5); insns += 5
    assert cs1 == 0
    r1, cr1 = _reduce_5limb_to_p_counted(s1); insns += cr1
    assert r0 == (9 * x0 - x1) % P and r1 == (9 * x1 + x0) % P
    return (r0, r1), insns


def fp_add_counted(a: int, b: int, cnt: dict) -> int:
    cnt["fp_add_sub"] += 1
    s = a + b
    return s - P if s >= P else s


def fp_sub_counted(a: int, b: int, cnt: dict) -> int:
    cnt["fp_add_sub"] += 1
    d = a - b
    return d + P if d < 0 else d


def fp2_mul_lazy_counted(x: tuple[int, int], y: tuple[int, int], cnt: dict) -> tuple[int, int]:
    """Mixed-representation lazy F_{p^2} multiplication:
      x canonical in [0, P)^2, y canonical input converted once via to_mont (pre-encoded table in prod).
      3 unreduced 4x4 products + 8-limb Karatsuba combine + ONLY 2 redc512_counted calls!
      Returns canonical (c0, c1) in [0, P)^2 with zero overflow since 2*P^2 < P * 2^256.
    """
    a0, a1 = x
    b0, b1 = to_mont(y[0]), to_mont(y[1])
    t0, k0 = mul4_unred_counted(a0, b0)
    t1, k1 = mul4_unred_counted(a1, b1)
    # Unreduced sums a0+a1, b0+b1 in [0, 2*P) < 2^255 (4 ADDS/ADCS each = 8 insns total)
    s_a, s_b = a0 + a1, b0 + b1
    t2, k2 = mul4_unred_counted(s_a, s_b)
    cnt["mul4_calls"] += 3
    cnt["mul4_insns"] += k0 + k1 + k2 + 8

    # c0_unred = t0 - t1 in (-P^2, P^2); if negative, add P^2 (in [0, P^2) < P*2^256)
    c0_u, b_c0 = _sub_n(t0, t1)
    c0_p, _ = _add_n(c0_u, P_SQ_LIMBS)
    if b_c0 == 1:
        c0_u = c0_p
    # c1_unred = t2 - t0 - t1 = a0*b1 + a1*b0 in [0, 2*P^2) < P*2^256
    c1_tmp, b1_tmp = _sub_n(t2, t0); assert b1_tmp == 0
    c1_u, b2_tmp = _sub_n(c1_tmp, t1); assert b2_tmp == 0
    # 8-limb sub (8) + add (8) + CSEL (8) + 2*sub (16) = 40 insns
    cnt["dw_comb_insns"] += 64  # 12 LDP (t0,t1,t2,P^2) + 8 SUB + 8 ADD + 8 CSEL + 16 SUB + 8 STP + 4 margin

    r0, kr0 = redc512_counted(c0_u)
    r1, kr1 = redc512_counted(c1_u)
    cnt["redc_calls"] += 2
    cnt["redc_insns"] += kr0 + kr1
    return (r0, r1)


def fp12_mul_counted(a, b, cnt: dict):
    def fp2_add(x, y): return (fp_add_counted(x[0], y[0], cnt), fp_add_counted(x[1], y[1], cnt))
    def fp2_sub(x, y): return (fp_sub_counted(x[0], y[0], cnt), fp_sub_counted(x[1], y[1], cnt))
    def fp2_mul_xi(x):
        out, k_xi = fp2_mul_xi_counted(x[0], x[1])
        cnt["xi_mul"] += 1
        cnt["xi_insns"] += k_xi
        return out
    def fp2_mul(x, y): return fp2_mul_lazy_counted(x, y, cnt)
    def fp6_add(x, y): return tuple(fp2_add(x[i], y[i]) for i in range(3))
    def fp6_sub(x, y): return tuple(fp2_sub(x[i], y[i]) for i in range(3))
    def fp6_mul_v(x): return (fp2_mul_xi(x[2]), x[0], x[1])
    def fp6_mul(x, y):
        v0 = fp2_mul(x[0], y[0])
        v1 = fp2_mul(x[1], y[1])
        v2 = fp2_mul(x[2], y[2])
        c0 = fp2_add(v0, fp2_mul_xi(fp2_sub(fp2_mul(fp2_add(x[1], x[2]), fp2_add(y[1], y[2])), fp2_add(v1, v2))))
        c1 = fp2_add(fp2_sub(fp2_mul(fp2_add(x[0], x[1]), fp2_add(y[0], y[1])), fp2_add(v0, v1)), fp2_mul_xi(v2))
        c2 = fp2_add(fp2_sub(fp2_mul(fp2_add(x[0], x[2]), fp2_add(y[0], y[2])), fp2_add(v0, v2)), v1)
        return (c0, c1, c2)
    v0 = fp6_mul(a[0], b[0])
    v1 = fp6_mul(a[1], b[1])
    c0 = fp6_add(v0, fp6_mul_v(v1))
    c1 = fp6_sub(fp6_mul(fp6_add(a[0], a[1]), fp6_add(b[0], b[1])), fp6_add(v0, v1))
    return (c0, c1)


def fp12_mul_schoolbook(a, b):
    def fp2_add(x, y): return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)
    def fp2_mul(x, y): return ((x[0] * y[0] - x[1] * y[1]) % P, (x[0] * y[1] + x[1] * y[0]) % P)
    def fp2_xi(x): return ((9 * x[0] - x[1]) % P, (x[0] + 9 * x[1]) % P)
    def fp6_add(x, y): return tuple(fp2_add(x[i], y[i]) for i in range(3))
    def fp6_mul(x, y):
        c0 = fp2_add(fp2_mul(x[0], y[0]), fp2_xi(fp2_add(fp2_mul(x[1], y[2]), fp2_mul(x[2], y[1]))))
        c1 = fp2_add(fp2_add(fp2_mul(x[0], y[1]), fp2_mul(x[1], y[0])), fp2_xi(fp2_mul(x[2], y[2])))
        c2 = fp2_add(fp2_add(fp2_mul(x[0], y[2]), fp2_mul(x[1], y[1])), fp2_mul(x[2], y[0]))
        return (c0, c1, c2)
    def fp6_v(x): return (fp2_xi(x[2]), x[0], x[1])
    return (
        fp6_add(fp6_mul(a[0], b[0]), fp6_v(fp6_mul(a[1], b[1]))),
        fp6_add(fp6_mul(a[0], b[1]), fp6_mul(a[1], b[0])),
    )


def verify_kernels(seed: int) -> dict:
    rng = random.Random(seed ^ 0x517CC1B7)
    pairs = [(0, 0), (1, 1), (P - 1, P - 1), (P - 1, 1), (P - 2, P - 1), (0, P - 1), ((1 << 192) - 1, P - 1)]
    for _ in range(400):
        pairs.append((rng.randrange(P), rng.randrange(P)))
    xi_c = set()
    for a, b in pairs:
        _, kx = fp2_mul_xi_counted(a, b)
        xi_c.add(kx)
    assert len(xi_c) == 1
    xi_mul_insns = next(iter(xi_c))

    cnt_set = set()
    for _ in range(10):
        rf2 = lambda: (rng.randrange(P), rng.randrange(P))
        rf6 = lambda: (rf2(), rf2(), rf2())
        a, b = (rf6(), rf6()), (rf6(), rf6())
        cnt = {"mul4_calls": 0, "mul4_insns": 0, "dw_comb_insns": 0, "redc_calls": 0, "redc_insns": 0,
               "fp_add_sub": 0, "xi_mul": 0, "xi_insns": 0}
        c = fp12_mul_counted(a, b, cnt)
        assert c == fp12_mul_schoolbook(a, b)
        j, _ = prod_partition_and_dp(c)
        assert 0 <= j < TABLE_SIZE
        cnt_set.add(tuple(sorted(cnt.items())))
    z2 = (0, 0)
    assert prod_partition_and_dp((((12345, 1 << 88), z2, z2), (z2, z2, z2))) == (12345, True)
    assert prod_partition_and_dp((((12345, (1 << 88) | 1), z2, z2), (z2, z2, z2))) == (12345, False)
    assert len(cnt_set) == 1
    auto = dict(next(iter(cnt_set)))
    assert auto["mul4_calls"] == 54 and auto["redc_calls"] == 36 and auto["xi_mul"] == 7
    return {
        "xi_verified_pairs": len(pairs),
        "xi_mul_insns": xi_mul_insns,
        "fp12_op_counts_auto": auto,
        "fp12_karatsuba_verified": "10/10",
        "mixed_mont_lazy_verified": "10/10 via live mul4_unred + redc512 (36 REDCs vs 54)",
        "prod_partition_dp_tested": True,
    }


def run_toy_gt_rho(seed: int, n_trials: int = 200) -> dict:
    q_t, r_t, g_t = 30467, 15233, 4
    r_tbl, tbl_mask, dp_bits, dp_mask = 64, 63, 2, 3
    trail_cap = 20 * (1 << dp_bits)
    t_cap = int(math.ceil(math.sqrt(2.0 * TAU_CAP * r_t)))
    rng = random.Random(seed)
    rec, trans = 0, []
    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        z_t = pow(g_t, x_true, q_t)
        mults = []
        for _ in range(r_tbl):
            aj, bj = rng.randrange(1, r_t), rng.randrange(1, r_t)
            mults.append((aj, bj, (pow(g_t, aj, q_t) * pow(z_t, bj, q_t)) % q_t))
        def replay(a0, b0):
            cur = (pow(g_t, a0, q_t) * pow(z_t, b0, q_t)) % q_t
            a, b = a0, b0
            for s in range(1, trail_cap + 1):
                aj, bj, mj = mults[cur & tbl_mask]
                cur = (cur * mj) % q_t
                a, b = (a + aj) % r_t, (b + bj) % r_t
                if (cur & dp_mask) == 0:
                    return cur, a, b, s
            return cur, a, b, trail_cap
        dp, t_used, solved = {}, 0, False
        while not solved and t_used < t_cap:
            a0, b0 = rng.randrange(1, r_t), rng.randrange(1, r_t)
            cur = (pow(g_t, a0, q_t) * pow(z_t, b0, q_t)) % q_t
            for s in range(1, min(trail_cap, t_cap - t_used) + 1):
                cur = (cur * mults[cur & tbl_mask][2]) % q_t
                t_used += 1
                if (cur & dp_mask) == 0:
                    if cur in dp:
                        a1_0, b1_0 = dp[cur]
                        c1, a1, b1, _ = replay(a1_0, b1_0)
                        c2, a2, b2, s2 = replay(a0, b0)
                        assert c1 == cur and c2 == cur and s2 == s
                        denom = (b2 - b1) % r_t
                        if denom != 0 and ((a1 - a2) * pow(denom, -1, r_t)) % r_t == x_true:
                            rec += 1; solved = True
                        dp[cur] = (a0, b0); break
                    dp[cur] = (a0, b0); break
        trans.append(t_used)
    return {
        "toy_q": q_t, "toy_r": r_t, "eq_order": 1, "r_tbl": r_tbl, "dp_bits": dp_bits,
        "tau_cap": TAU_CAP, "t_cap_enforced": t_cap, "n_trials": n_trials,
        "recovered_within_cap": rec,
        "mean_transitions": round(sum(trans) / len(trans), 2),
        "theory_sqrt_pi_r_2_plus_dp": round(math.sqrt(math.pi * r_t / 2.0) + (1 << dp_bits), 2),
    }


def compute_ledger(kernels: dict) -> dict:
    auto = kernels["fp12_op_counts_auto"]
    fp_add_sub_insns = 30  # 2 LDP + 2 LDP + 2 LDP(P) + 4 ADD + 4 SUB + 4 CSEL + 2 STP + 10 margin? Actually 2+2+2+4+4+4+2=20 + 10
    insn_items = {
        "mul4_unred_54x_plus_sums": auto["mul4_insns"],
        "dw_karatsuba_combine_18x": auto["dw_comb_insns"],
        "redc512_36x_lazy": auto["redc_insns"],
        "fp_add_sub_auto_full": auto["fp_add_sub"] * fp_add_sub_insns,
        "fp2_mul_xi_7x_5limb_full": auto["xi_insns"],
                "table_idx_load_fp12": 48 * N_LIMBS + 16,
        "dp_check_and_cap": 10,
        "loop_and_store": 16 * N_LIMBS,
    }
    sigma = math.sqrt(float(R))
    merger_factor = math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    sigma_eff = sigma * merger_factor
    s_cap = math.sqrt(2.0 * TAU_CAP) * sigma_eff
    e_steps = sigma_eff * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(TAU_CAP))

    r_insns_per_step = sum(insn_items.values())
    units_per_step = r_insns_per_step / C
    w_walk = e_steps * units_per_step
    n_trails_cap = s_cap / (2.0 ** DP_BITS)
    w_cap_overflows = n_trails_cap * math.exp(-20.0) * (20.0 * (2.0 ** DP_BITS)) * units_per_step
    double_exp_units = 512.0 * units_per_step
    w_pre_post = (
        (TABLE_SIZE + (2.0 ** 42)) * double_exp_units
        + (2.0 ** 43) * float(DP_RECORD_BYTES) / C
        + 2.0 * (20.0 * (2.0 ** DP_BITS)) * units_per_step
        + 2048.0
    )
    e_run = w_walk + w_cap_overflows + w_pre_post
    mem_bytes = TABLE_SIZE * 576.0 + float(DP_CAP_ENTRIES) * float(DP_RECORD_BYTES)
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
        "insn_items": insn_items,
        "r_insns_per_step": r_insns_per_step,
        "units_per_step": round(units_per_step, 6),
        "e_total_log2": score_log2,
        "headroom_bits": CLAIMED_BOUND - score_log2,
        "peak_mem_log2": peak_mem_log2,
        "lo_run_used": float(lo_run),
        "p_gate": float(p_gate),
        "k_gate": str(k_gate),
        "claimed_bound": CLAIMED_BOUND,
    }


def main():
    raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    params = json.loads(raw) if raw else {"seed": 20261217}
    seed = int(params.get("seed", 20261217))
    k = verify_kernels(seed)
    toy = run_toy_gt_rho(seed, 200)
    assert toy["recovered_within_cap"] >= 185
    led = compute_ledger(k)
    print(json.dumps({"ok": True, "track": TRACK, "kernels": k, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
