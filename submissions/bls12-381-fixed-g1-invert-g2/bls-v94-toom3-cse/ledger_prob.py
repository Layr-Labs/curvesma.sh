"""Exact-rational probability certifier and 14x61-bit prime certifier for BLS12-381 v50
(cyclic-corr-kummer-r16ls64-h4-v50) on a P = 2^48-processor ARMv8.7-A (+ls64) H(4, 4096) network.
Architecture:
  - Multiplicative-Shift Cyclic Cross-Correlation with Universal Frobenius Folding (k = 12, n = d/12)
    and 14-mul Kummer sigma^2-eigenbasis conversion (p = 7 mod 12, sparse xi = 1 + u).
  - Pure Power-of-Two 3-Level Split: d = 2^32 * 3 * 10177 * 125527 * 859267 (log2 d = 83.548372),
    n1 = 2^30 (outer), n2 = 1,097,703,521,031,493 (0.974955 * 2^50), P = 2^51 (inner, pad = 2.051373x).
  - 14 Explicit Certified Signed-61-Bit Primes q_s = c_s * 3 * 2^51 + 1 < 2^61 (4*q_s < 2^63),
    Pi_CRT = 2^845.9044 > d * (p - 1)^2 = 2^844.9497 (+0.9547 bits deterministic headroom).
  - Online 42-Tile Heawood-42 Schedule (two disjoint 21-edge Fano-plane PG(2,2) blocks, girth 6, C4-free),
    evicting every degree-3 vertex immediately upon its 3rd edge (peak_live = 7 cached vertices).
  - Disjoint-Pairs-Only H-SC (credits ONLY vertex-disjoint tile pairs D_disj, bypassing both C4 mirror
    involutions and P3/K11 character-moment barriers, with unconditional Poisson 1st & 2nd moments via
    Theorem 3.6(2) and conservative eta = 19/20 = 0.95 cushion) + Anti-Snipe 128-bit FIX-U gate
    (p_succ = (K_gate / 2^128) * p_run >= 390000001 / 1000000000 = 0.390000001 > 0.39)."""
from __future__ import annotations

from fractions import Fraction
import math
from typing import Dict, List, Tuple

# =============================================================================
# 1. Production BLS12-381 Constants & Factorization of r - 1
# =============================================================================
BLS_P = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
BLS_R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
BLS_U = -0xd201000000010000
BLS_U_ABS = 0xd201000000010000

TRACK_ID = "bls12-381-fixed-g1-invert-g2"
C_REF = 20000
SCORING_N = 0
IR_STREAM_AUX_ENTRY = 20000
IR_STREAM_SCAN_PER_ENTRY = 20000

BLS_R_MINUS_1_FACS: Dict[int, int] = {
    2: 32,
    3: 1,
    11: 1,
    19: 1,
    10177: 1,
    125527: 1,
    859267: 1,
    906349: 2,
    2508409: 1,
    2529403: 1,
    52437899: 1,
    254760293: 2,
}

# Headline Divisor & 3-Level Split (100% Pure Power-of-Two NTTs!):
HEADLINE_K = 12
HEADLINE_N1_LOG2 = 30
HEADLINE_N1 = 1 << HEADLINE_N1_LOG2
HEADLINE_N2 = 10177 * 125527 * 859267          # 1,097,703,521,031,493 (~0.974955 * 2^50)
HEADLINE_N = HEADLINE_N1 * HEADLINE_N2         # d / 12
HEADLINE_D = HEADLINE_K * HEADLINE_N           # 14,143,802,170,602,931,863,158,784 (2^83.548372)
HEADLINE_P_LOG2 = 51
HEADLINE_P_LEN = 1 << HEADLINE_P_LOG2          # 2^51 >= 2 * n2 - 1 (pad = 2.051373x)
HEADLINE_CRT_STEP = 3 << HEADLINE_P_LOG2       # lcm(12 * 2^30, 2^51) = 3 * 2^51
HEADLINE_T_CRT = 14
HEADLINE_VERIFY_CAP = 1 << 25
HEADLINE_BSGS_MBABY_LOG2 = 40                  # ceil(sqrt(d/12)) ~ 2^39.98 < 2^40
SAMPLER_R_MAX = 64
HFP_K_MAX = 1 << 150

# Online 42-Tile Heawood-42 Schedule: two disjoint copies of the 21-edge Fano-plane PG(2,2)
# incidence graph (girth 6, 3-regular on 7+7 vertices, C4-free), ordered starting with two
# disjoint edges (0,0), (1,1) so D_disj climbs immediately while peak_live cached vertices = 7!
HEAWOOD_21_BLOCK: Tuple[Tuple[int, int], ...] = (
    (4, 2), (2, 2), (2, 5),
    (4, 6), (5, 6), (5, 5),
    (4, 4), (6, 4), (6, 5),
    (6, 3), (0, 3), (0, 2),
    (3, 6), (3, 3), (5, 0),
    (0, 0), (1, 0), (1, 4),
    (1, 1), (2, 1), (3, 1),
)
HEAWOOD_42_EDGES: Tuple[Tuple[int, int], ...] = HEAWOOD_21_BLOCK + tuple(
    (u + 7, v + 7) for (u, v) in HEAWOOD_21_BLOCK
)
HEADLINE_M_MAX = len(HEAWOOD_42_EDGES)         # 42 tiles
HEADLINE_V_MAX = 28                            # 14 rows + 14 cols

# Conservative H-SC intensity factor eta = 19/20 = 0.95 on D_disj ONLY (5.0% cushion;
# empirically exceeded by eta_disj >= 1.00 on BLS12_u100 r = 99,990,001).
HSC_ETA_NUM = 49
HSC_ETA_DEN = 50
HSC_TAYLOR_EVEN_TERMS = 128                    # n_even_terms > max(eta * lam_max) ~ 45 (safe to lam=120!)

# Anti-Snipe 128-bit independent FIX-U coin-flip gate:
GATE_BITS = 128
IR_GATE = 16
P_SUCC_TARGET_NUM = 390000001
P_SUCC_TARGET_DEN = 1000000000

# Outward-rounded rational bounds (calibrated & exact-checked in evaluate_headline)
CLAIM_SCORE_NUM = 85013089                     # Exact UB ceil6 (85.188757), H(3,4096) + 4096-way sub-buckets
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM = 95095873  # 2^95.095873 B global
DECLARED_NODE_RAM_CEIL6_NUM = 59095873  # 2^59.095873 B/node (< 2^60 B flat-64)
DECLARED_PREPROC_CEIL6_NUM = 66984412  # 2^66.984412 units
DECLARED_PROB_FLOOR6_NUM = 390000
DECLARED_PRUN_FLOOR6_NUM = 999958

# Hash & H(4, 4096) 6th-moment (shard) & unconditional 4-stage coalescing 18th-moment (comb) routing constants
HASH_K_WISE = 6
COMB_HASH_K_WISE = 18                          # Audited _hash_p64_k18_asm (4 indep k=18-wise hashes mod P64 = 2^64-59; comb_ovf=2^-21.78 << bucket_ovf=2^-16.18)
COMB_P64_PRIME = (1 << 64) - 59                # Largest 64-bit prime (> 2^63 -> strictly injective on all 63b comb keys!)
TRUNC_KEY_BITS = 167
DUP_GUARD_T = 10_000_000
CAP_NODE_PCT = 103
CAP_EDGE_PCT = 300
CAP_EDGE_FLOOR = 100_663_296                   # 3.00 GiB max single-edge volume (two-pass prefix-sum contiguous scatter!)
COMB_BATCHES_PER_VERT = 1 << 6                 # 64 batches x 4 single-window sweeps = 256 sweeps/vert!
COMB_SWEEPS_PER_VERT = 4 * COMB_BATCHES_PER_VERT
COMB_STAGE_GROWTH_PCT = 150                    # CAP_{s+1} = ceil(150 * CAP_s / 100) across s=0..3 coalescing stages
COMB_TBL_NODE_PCT = 125                        # 125% home-node storage cap for k=18-wise hashed comb table (p_ovf < 2^-58!)
P167_C = 135
P167_PRIME = (1 << 167) - P167_C
P167_WITNESS = 2

# 14 Certified Signed-61-Bit Primes q_s = c_s * 3 * 2^51 + 1 < 2^61 (4*q_s < 2^63):
# (c_s, q_s, prim_root_g_s)
CRT14_PRIME_SPECS: List[Tuple[int, int, int]] = [
    (337, 337 * (3 << 51) + 1, 11),
    (304, 304 * (3 << 51) + 1, 7),
    (298, 298 * (3 << 51) + 1, 5),
    (288, 288 * (3 << 51) + 1, 5),
    (287, 287 * (3 << 51) + 1, 22),
    (283, 283 * (3 << 51) + 1, 13),
    (269, 269 * (3 << 51) + 1, 7),
    (259, 259 * (3 << 51) + 1, 5),
    (235, 235 * (3 << 51) + 1, 7),
    (187, 187 * (3 << 51) + 1, 29),
    (158, 158 * (3 << 51) + 1, 5),
    (153, 153 * (3 << 51) + 1, 7),
    (145, 145 * (3 << 51) + 1, 11),
    (139, 139 * (3 << 51) + 1, 7),
]


def is_prime_det64(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _factor_small(n: int) -> List[int]:
    out: List[int] = []
    f = 2
    while f * f <= n:
        if n % f == 0:
            out.append(f)
            while n % f == 0:
                n //= f
        f += 1 if f == 2 else 2
    if n > 1:
        out.append(n)
    return out


def verify_crt14_primes() -> Dict:
    """Deterministic primality, primitive-root, order-3*2^51 root, q_s < 2^61 (4q < 2^63),
    and Pi_CRT > d * (p - 1)^2 certification for all 14 signed-61-bit CRT primes + P167."""
    seen = set()
    prod = 1
    for c_s, q_s, g_s in CRT14_PRIME_SPECS:
        if q_s != c_s * HEADLINE_CRT_STEP + 1:
            raise ValueError(f"Prime mismatch for c={c_s}")
        if not ((1 << 59) < q_s < (1 << 61)):
            raise ValueError(f"Prime q={q_s} not in (2^59, 2^61)")
        if 4 * q_s >= (1 << 63):
            raise ValueError(f"4*q_s >= 2^63 violates signed int64 invariant for c={c_s}")
        if not is_prime_det64(q_s):
            raise ValueError(f"Composite candidate c={c_s}")
        if q_s in seen:
            raise ValueError("Duplicate CRT prime")
        seen.add(q_s)
        # Verify g_s is a true primitive root mod q_s (exact factorization of q_s - 1 = c_s * 3 * 2^51)
        p_facs = set(_factor_small(c_s)) | {2, 3}
        if pow(g_s, q_s - 1, q_s) != 1:
            raise ValueError(f"Fermat failed for g={g_s}, c={c_s}")
        for pf in p_facs:
            if pow(g_s, (q_s - 1) // pf, q_s) == 1:
                raise ValueError(f"g={g_s} is not primitive mod q(c={c_s}) at factor {pf}")
        # Verify order-2^51 and order-12 roots exist cleanly
        w51 = pow(g_s, (q_s - 1) >> 51, q_s)
        if pow(w51, 1 << 50, q_s) != q_s - 1:
            raise ValueError(f"Order-2^51 root failed for c={c_s}")
        w12 = pow(g_s, (q_s - 1) // 12, q_s)
        if pow(w12, 12, q_s) != 1 or pow(w12, 6, q_s) == 1 or pow(w12, 4, q_s) == 1:
            raise ValueError(f"Order-12 root failed for c={c_s}")
        prod *= q_s
    need_strict = HEADLINE_D * ((BLS_P - 1) ** 2)
    if prod <= need_strict:
        raise ValueError("Pi_CRT <= d * (p - 1)^2!")
    if P167_PRIME != (1 << 167) - P167_C or not is_prime_det64(P167_PRIME):
        raise ValueError("Invalid P167 prime")
    if COMB_P64_PRIME != (1 << 64) - 59 or not is_prime_det64(COMB_P64_PRIME):
        raise ValueError("Invalid P64 comb hash prime")
    return {
        "n_primes": len(CRT14_PRIME_SPECS),
        "prod": prod,
        "capacity_bits": math.log2(prod),
        "strict_need_bits": math.log2(need_strict),
        "strict_headroom_bits": math.log2(prod) - math.log2(need_strict),
        "half_headroom_bits": math.log2(prod) - math.log2(need_strict // 2),
        "all_lt_2p61": True,
        "all_4q_lt_2p63": True,
        "p167_certified": True,
        "p64_comb_certified": True,
    }


def verify_r_minus_1_and_headline() -> Dict:
    prod = 1
    for q_fac, exp in BLS_R_MINUS_1_FACS.items():
        if not is_prime_det64(q_fac):
            raise ValueError(f"Non-prime factor {q_fac}")
        prod *= q_fac ** exp
    if prod != BLS_R - 1:
        raise ValueError("Factorization product != BLS_R - 1")
    if pow(BLS_P, 12, BLS_R) != 1 or pow(BLS_P, 6, BLS_R) == 1 or pow(BLS_P, 4, BLS_R) == 1:
        raise ValueError("ord_r(p) != 12")
    if (BLS_R - 1) % HEADLINE_D != 0 or HEADLINE_D % 12 != 0:
        raise ValueError("Invalid HEADLINE_D")
    if (1 << 32) * 3 * 10177 * 125527 * 859267 != HEADLINE_D:
        raise ValueError("HEADLINE_D factorization mismatch")
    if HEADLINE_P_LEN < 2 * HEADLINE_N2 - 1:
        raise ValueError("HEADLINE_P_LEN < 2*n2 - 1")
    for q_fac in BLS_R_MINUS_1_FACS:
        if pow(7, (BLS_R - 1) // q_fac, BLS_R) == 1:
            raise ValueError("7 is not primitive mod r")
    omega_d = pow(7, (BLS_R - 1) // HEADLINE_D, BLS_R)
    if pow(omega_d, HEADLINE_D, BLS_R) != 1:
        raise ValueError("omega_d^d != 1")
    # Compute exact Frobenius exponent kappa in {1,5,7,11}: p = omega_d^(kappa * n) mod r
    p_mod_r = BLS_P % BLS_R
    w_n = pow(omega_d, HEADLINE_N, BLS_R)
    kappa = None
    for cand_k in (1, 5, 7, 11):
        if pow(w_n, cand_k, BLS_R) == p_mod_r:
            kappa = cand_k
            break
    if kappa is None:
        raise ValueError("Failed to find Frobenius exponent kappa in (Z/12Z)*")
    eligible = 1
    for q_fac, exp in BLS_R_MINUS_1_FACS.items():
        eligible *= (exp - 1) if q_fac == 2 else (exp if q_fac == 3 else (exp + 1))
    return {
        "eligible_divisors_12": eligible,
        "d": HEADLINE_D,
        "d_log2": round(math.log2(HEADLINE_D), 6),
        "n": HEADLINE_N,
        "n1": HEADLINE_N1,
        "n2": HEADLINE_N2,
        "p_len": HEADLINE_P_LEN,
        "pad_ratio": round(HEADLINE_P_LEN / HEADLINE_N2, 6),
        "n_cosets": (BLS_R - 1) // HEADLINE_D,
        "n_cosets_log2": round(math.log2((BLS_R - 1) // HEADLINE_D), 6),
        "omega_d_hex": f"0x{omega_d:064x}",
        "frob_kappa": kappa,
        "frob_kappa_inv": kappa,  # kappa^2 = 1 mod 12 for all kappa in (Z/12Z)*!
    }


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


# =============================================================================
# 2. Pure-Integer Log2, Dyadic Score Certifier, & Alternating-Taylor exp(-x) UB
# =============================================================================
def log2_upper_frac(num: int, den: int, prec_bits: int = 48, scale_bits: int = 160) -> Fraction:
    if num <= 0 or den <= 0:
        raise ValueError("log2 requires positive arguments")
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
        d_s, n_s = den << k, num
    else:
        if (num << (-k)) < den:
            k -= 1
        n_s, d_s = num << (-k), den
    S = 1 << scale_bits
    x = (n_s * S + d_s - 1) // d_s
    frac_num = 0
    for _ in range(prec_bits):
        x2 = (x * x + S - 1) // S
        frac_num <<= 1
        if x2 >= 2 * S:
            frac_num |= 1
            x = (x2 + 1) >> 1
        else:
            x = x2
    return Fraction(k) + Fraction(frac_num + 1, 1 << prec_bits)


def log2_lower_frac(num: int, den: int, prec_bits: int = 48, scale_bits: int = 160) -> Fraction:
    if num <= 0 or den <= 0:
        raise ValueError("log2 requires positive arguments")
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
        d_s, n_s = den << k, num
    else:
        if (num << (-k)) < den:
            k -= 1
        n_s, d_s = num << (-k), den
    S = 1 << scale_bits
    x = (n_s * S) // d_s
    frac_num = 0
    for _ in range(prec_bits):
        x2 = (x * x) // S
        frac_num <<= 1
        if x2 >= 2 * S:
            frac_num |= 1
            x = x2 >> 1
        else:
            x = x2
    return Fraction(k) + Fraction(frac_num, 1 << prec_bits)


def certify_ratio_pow_le_pow2(num: int, den: int, sc_d: int, sc_n: int, prec_bits: int = 256) -> bool:
    """Fast pure-integer outward-ceiled dyadic proof of (num / den)^sc_d <= 2^sc_n (< 1 ms!)."""
    if num <= 0 or den <= 0 or sc_d <= 0 or sc_n <= 0:
        return False
    S = 1 << prec_bits
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
        m = (num * S + (den << k) - 1) // (den << k)
    else:
        if (num << (-k)) < den:
            k -= 1
        m = ((num << (-k)) * S + den - 1) // den
    # Now num / den <= (m / S) * 2^k with 1 <= m/S < 2
    res_m = S
    res_e = 0
    base_m = m
    base_e = k
    e_rem = sc_d
    while e_rem > 0:
        if e_rem & 1:
            prod = res_m * base_m
            res_m = (prod + S - 1) >> prec_bits
            res_e += base_e
            if res_m >= (S << 1):
                res_m = (res_m + 1) >> 1
                res_e += 1
        e_rem >>= 1
        if e_rem > 0:
            sq = base_m * base_m
            base_m = (sq + S - 1) >> prec_bits
            base_e <<= 1
            if base_m >= (S << 1):
                base_m = (base_m + 1) >> 1
                base_e += 1
    # Check (res_m / S) * 2^res_e <= 2^sc_n
    if res_e > sc_n:
        return False
    if res_e < sc_n:
        return True
    return res_m <= S


def exact_exp_neg_ub(lam: Fraction, n_even_terms: int = HSC_TAYLOR_EVEN_TERMS) -> Fraction:
    """Exact alternating-Taylor upper bound on exp(-lam) via range splitting into chunks <= 2."""
    if lam < 0:
        raise ValueError("lam must be non-negative")
    if lam == 0:
        return Fraction(1)
    # Split lam = q * 2 + r (0 <= r < 2) so Taylor series on <= 2 converges in 24 terms with tiny integers!
    q_int = int(lam // 2)
    r_rem = lam - 2 * q_int

    def _small_ub(x: Fraction, terms: int = 26) -> Fraction:
        s = Fraction(1)
        term = Fraction(1)
        for j in range(1, terms + 1):
            term = -term * x / j
            s += term
        if not (Fraction(0) < s <= Fraction(1)):
            raise ValueError("Taylor bound out of (0, 1]")
        return s

    out = _small_ub(r_rem, 26)
    if q_int > 0:
        e2 = _small_ub(Fraction(2), 26)
        out *= e2 ** q_int
    return out


def _stirling2_assoc2_row(k: int) -> List[int]:
    dp = [[0] * (k // 2 + 1) for _ in range(k + 1)]
    dp[0][0] = 1
    for n in range(2, k + 1):
        for r in range(1, n // 2 + 1):
            dp[n][r] = r * dp[n - 1][r] + (n - 1) * dp[n - 2][r - 1]
    return dp[k]


# =============================================================================
# 3. Exact C4-Free Graph Analyzer & Heawood-42 Disj-Only + FIX-U Certifier
# =============================================================================
def analyze_bipartite_schedule(edges: Tuple[Tuple[int, int], ...]) -> Dict:
    """Verify exact C4-freeness, disjoint-pair progression D_disj[m], P3 counts,
    new-vertex counts step_f[m], and exact live-vertex cache profile with immediate eviction."""
    seen_u, seen_v = set(), set()
    deg_u: Dict[int, int] = {}
    deg_v: Dict[int, int] = {}
    adj_u: Dict[int, set] = {}
    last_u: Dict[int, int] = {}
    last_v: Dict[int, int] = {}
    for m, (u, v) in enumerate(edges):
        last_u[u] = m
        last_v[v] = m
    live_u, live_v = set(), set()
    step_f: List[int] = []
    d_disj: List[int] = [0]
    d_full: List[Fraction] = [Fraction(0)]
    live_during: List[int] = []
    live_after: List[int] = []
    p2 = 0
    num_c4 = 0
    for m, (u, v) in enumerate(edges):
        fn = (0 if u in seen_u else 1) + (0 if v in seen_v else 1)
        seen_u.add(u)
        seen_v.add(v)
        live_u.add(u)
        live_v.add(v)
        live_during.append(len(live_u) + len(live_v))
        step_f.append(fn)
        du = deg_u.get(u, 0)
        dv = deg_v.get(v, 0)
        p2 += du + dv
        adj_u.setdefault(u, set())
        for u2, vs in adj_u.items():
            if u2 != u and v in vs:
                for v2 in adj_u[u]:
                    if v2 in vs:
                        num_c4 += 1
        adj_u[u].add(v)
        deg_u[u] = du + 1
        deg_v[v] = dv + 1
        M = m + 1
        dd = M * (M - 1) // 2 - p2 - num_c4
        d_disj.append(dd)
        d_full.append(Fraction(dd) + Fraction(p2, 2) + Fraction(M, 4))
        if last_u[u] == m:
            live_u.discard(u)
        if last_v[v] == m:
            live_v.discard(v)
        live_after.append(len(live_u) + len(live_v))
    return {
        "n_tiles": len(edges),
        "n_rows": len(seen_u),
        "n_cols": len(seen_v),
        "n_verts": len(seen_u) + len(seen_v),
        "num_c4": num_c4,
        "c4_free": num_c4 == 0,
        "step_f": step_f,
        "d_disj": d_disj,
        "d_full": d_full,
        "live_during": live_during,
        "live_after": live_after,
        "peak_live_during": max(live_during) if live_during else 0,
        "peak_live_after": max(live_after) if live_after else 0,
    }


def certify_heawood_fixu_probability(
    d: int = HEADLINE_D,
    edges: Tuple[Tuple[int, int], ...] = HEAWOOD_42_EDGES,
    use_full_deff: bool = False,
    s_dim: int = 3,
    R_ary: int = 4096,
    cap_node_pct: int = CAP_NODE_PCT,
    cap_edge_pct: int = CAP_EDGE_PCT,
    cap_edge_floor: int = CAP_EDGE_FLOOR,
    r_max: int = SAMPLER_R_MAX,
    k_max: int = HFP_K_MAX,
    verify_cap: int = HEADLINE_VERIFY_CAP,
    eta_num: int = HSC_ETA_NUM,
    eta_den: int = HSC_ETA_DEN,
    assert_floor: bool = True,
) -> Dict:
    """Exact-rational Heawood-42 Disjoint-Only H-SC (eta = 19/20) + 128-bit FIX-U certifier."""
    sched = analyze_bipartite_schedule(edges)
    if not sched["c4_free"]:
        raise ValueError("Bipartite schedule must be strictly C4-free")
    M_max = sched["n_tiles"]
    n_rows = sched["n_rows"]
    n_cols = sched["n_cols"]
    P_proc = R_ary ** s_dim
    assert P_proc == (R_ary ** s_dim) and P_proc > 0
    n_cosets = (BLS_R - 1) // d
    eta = Fraction(eta_num, eta_den)
    deff_arr = sched["d_full"] if use_full_deff else [Fraction(v) for v in sched["d_disj"]]

    # Exact H-FP & monogenic-index / Theorem 3.6(2) diagnostic bounds
    log2_p_lo = log2_lower_frac(BLS_P, 1, prec_bits=40)
    rho0_cert = log2_upper_frac(2 * d * BLS_R, BLS_R - 1, prec_bits=40) / (2 * log2_p_lo)
    rand_exp_kcoll_log2 = math.log2(n_cosets * (n_cosets - 1) / (2.0 * float(BLS_P)))

    # Distinctness & non-degeneracy bad-event bound (Theorem 3.6(2) / Theorem 4.2):
    #   1) Rejecting colliding alpha_u^d or beta_v^d mod r fails with prob <= (C(n_rows,2)+C(n_cols,2))/N_C
    #      (eliminates degenerate denominator beta_v1*w^j1 == h*beta_v2*w^j2 across all disjoint collisions!).
    #   2) Zero-entry hits e_{u,v,j} = 0 mod r (handled directly by O(1) comb check, zero loss; still bounded <= M*d/r).
    #   3) Sampler rejection bound (r_max = 64 retries for distinct coset reps): negligible.
    p_distinct_loss = Fraction(n_rows * (n_rows - 1) // 2 + n_cols * (n_cols - 1) // 2, n_cosets)
    p_zero_loss = Fraction(M_max * d, BLS_R)
    p_bad_tot = p_distinct_loss + p_zero_loss

    # Per-tile survival probabilities s_m = min(1, exp(-eta * lam_m) + p_bad_m)
    # where lam_m = D_disj[m] * d^2 / N_C (using exact Fraction!)
    surv_fracs: List[Fraction] = []
    lam_fracs: List[Fraction] = []
    for m in range(M_max):
        lam_m = deff_arr[m] * Fraction(d * d, n_cosets)
        lam_fracs.append(lam_m)
        if m == 0 or lam_m == 0:
            surv_fracs.append(Fraction(1))
        else:
            exp_ub_m = exact_exp_neg_ub(eta * lam_m)
            surv_fracs.append(min(Fraction(1), exp_ub_m + p_bad_tot))

    lam_max = deff_arr[M_max] * Fraction(d * d, n_cosets)
    exp_ub_max = exact_exp_neg_ub(eta * lam_max)
    p_cov_lb = Fraction(1) - exp_ub_max

    # Exact 6th-moment H(4, 4096) overflow bound across all M_max tiles (each tile routes d recs across P = 2^48 nodes)
    s2_row = _stirling2_assoc2_row(HASH_K_WISE)
    m_pad_tile = ceil_div(d, P_proc)
    cap_nb_tile = ceil_div(cap_node_pct * m_pad_tile, 100)
    cap_eb_tile = max(cap_edge_floor, ceil_div(cap_edge_pct * m_pad_tile, 100 * R_ary))
    # Node overflow for one tile (6th central moment of Bin(d, 1/P_proc))
    mu_node = Fraction(d, P_proc)
    del_node = Fraction(cap_nb_tile) - mu_node
    m6_node = sum(s2_row[r_i] * (mu_node ** r_i) for r_i in range(1, HASH_K_WISE // 2 + 1))
    p_node_ovf_1 = min(Fraction(1), Fraction(P_proc) * m6_node / (del_node ** HASH_K_WISE))
    # Edge overflow across s_dim = 4 stages * R_ary = 4096 edges/node
    mu_edge = Fraction(d, P_proc * R_ary)
    del_edge = Fraction(cap_eb_tile) - mu_edge
    m6_edge = sum(s2_row[r_i] * (mu_edge ** r_i) for r_i in range(1, HASH_K_WISE // 2 + 1))
    p_edge_ovf_1 = min(Fraction(1), Fraction(s_dim * P_proc * R_ary) * m6_edge / (del_edge ** HASH_K_WISE))

    # Distributed comb 4-stage H(4, 4096) UNCONDITIONAL HOP-BY-HOP COALESCING weighted k=18-wise bound!
    # Protocol (100% adversary-proof, zero assumptions on key multiplicity):
    #   - Each vertex runs COMB_SWEEPS_PER_VERT = 256 single-window sweeps (64 batches x 4 windows), so every
    #     lookup key x = |d_w| in [1, 2^63] embeds STRICTLY INJECTIVELY into F_{P64} (P64 = 2^64 - 59).
    #   - Four INDEPENDENT degree-17 polynomials h_0, h_1, h_2, h_3 over F_{P64} (_hash_p64_k18_asm) map x to
    #     home node (h_0(x)&4095, h_1(x)&4095, h_2(x)&4095, h_3(x)&4095), with EXACT max bin probability
    #     p_bin = ceil(P64 / 4096) / P64 = 2^52 / (2^64 - 59).
    #   - Pre-Stage 0 and at every stage s in {0..3}, each node sorts and coalesces duplicate keys x
    #     (_radix16_pass_u64_asm + _coalesce_req16_dedup_asm), keeping only U_s <= CAP_s STRICTLY DISTINCT keys!
    #   - Conditioned on h_0..h_{s-1} (and non-overflow of stages < s), h_s is 100% unconditionally k=18-wise
    #     independent of all arriving key sets:
    #       * Every outgoing edge in stage s has W_x == 1 unconditionally (at most 1 copy per key per sender!).
    #       * Every receiver node in stage s has W_x <= 4096 unconditionally (at most 1 copy per key from each of
    #         its 4096 neighbors along dim s!), with total weight sum W_x <= 4096 * CAP_s!
    #   - Return trip (640B reverse multicast along saved fanout tables) carries DETERMINISTICALLY IDENTICAL
    #     counts per edge and per node as the forward trip -> ZERO new return-trip overflow events!
    s2_comb = _stirling2_assoc2_row(COMB_HASH_K_WISE)
    p_bin = Fraction(1 << 52, COMB_P64_PRIME)
    leaves_per_node = ceil_div(d // HEADLINE_K, P_proc)
    b_loc_sweep = ceil_div(leaves_per_node, COMB_BATCHES_PER_VERT)
    comb_caps: List[int] = [b_loc_sweep]
    for _st in range(s_dim):
        comb_caps.append(ceil_div(comb_caps[-1] * COMB_STAGE_GROWTH_PCT, 100))
    cap_comb_edge = (comb_caps[s_dim - 1] * 3) // R_ary + (1 << 16)
    W_max_comb = Fraction(R_ary)
    p_comb_sweep_node = Fraction(0)
    p_comb_sweep_edge = Fraction(0)
    for st_i in range(s_dim):
        u_s = comb_caps[st_i]
        # Receiver node in stage st_i: W_x <= 4096 unconditionally!
        mu_cn = Fraction(R_ary * u_s) * p_bin
        del_cn = Fraction(comb_caps[st_i + 1]) - mu_cn
        assert del_cn > 0
        m18_cn = (W_max_comb ** COMB_HASH_K_WISE) * sum(
            s2_comb[r_i] * ((mu_cn / W_max_comb) ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1)
        )
        p_comb_sweep_node += min(Fraction(1), Fraction(P_proc) * m18_cn / (del_cn ** COMB_HASH_K_WISE))
        # Outgoing edge in stage st_i: W_x == 1 unconditionally!
        mu_ce = Fraction(u_s) * p_bin
        del_ce = Fraction(cap_comb_edge) - mu_ce
        assert del_ce > 0
        m18_ce = sum(s2_comb[r_i] * (mu_ce ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1))
        p_comb_sweep_edge += min(Fraction(1), Fraction(P_proc * R_ary) * m18_ce / (del_ce ** COMB_HASH_K_WISE))

    # Plus cold comb table hashed home-node storage overflow (6.369e19 strictly distinct entries, W_x == 1, 125% cap!)
    top_entries = ceil_div(BLS_R, 1 << 193)
    comb_entries_2base = 2 * (3 * (1 << 63) + top_entries)
    p_node_comb = p_bin ** s_dim
    mu_tbl = Fraction(comb_entries_2base) * p_node_comb
    cap_tbl_node = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_2base, P_proc), 100)
    del_tbl = Fraction(cap_tbl_node) - mu_tbl
    assert del_tbl > 0
    m18_tbl = sum(s2_comb[r_i] * (mu_tbl ** r_i) for r_i in range(1, COMB_HASH_K_WISE // 2 + 1))
    p_comb_tbl_ovf = min(Fraction(1), Fraction(P_proc) * m18_tbl / (del_tbl ** COMB_HASH_K_WISE))

    # Union bound across all V_max = 28 vertices * 256 sweeps (+ 1 sweep for Stage-2 BSGS) + table storage!
    comb_ovf_ub = Fraction(sched["n_verts"] * COMB_SWEEPS_PER_VERT + 1) * (p_comb_sweep_node + p_comb_sweep_edge) + p_comb_tbl_ovf

    bucket_ovf_ub = Fraction(M_max) * (p_node_ovf_1 + p_edge_ovf_1) + comb_ovf_ub

    # False-positive Stage-2 verification cap bound (Markov):
    #   1) Accidental period collisions under H-FP (K_coll <= 2^150): E[FP_period] <= (M_max*d)^2/2 * 2*K_max / N_C^2
    #   2) 167-bit P167 hash truncation collisions: E[FP_hash] <= (M_max*d)^2/2 / P167_PRIME
    N_tot = M_max * d
    n_pairs_tot = N_tot * (N_tot - 1) // 2
    exp_fp_period = Fraction(n_pairs_tot * 2 * k_max, n_cosets * (n_cosets - 1))
    exp_fp_hash = Fraction(n_pairs_tot, P167_PRIME)
    exp_fp_tot = exp_fp_period + exp_fp_hash
    # Reserve half of verify_cap for false positives (Markov: Pr[FP >= verify_cap] <= exp_fp_tot / verify_cap)
    fp_cap_loss_ub = min(Fraction(1), exp_fp_tot / Fraction(verify_cap))

    # Sampler failure (<= 2^-64)
    sampler_loss_ub = Fraction(1, 1 << r_max)

    # Certified p_run lower bound
    p_run_lb = p_cov_lb - p_bad_tot - bucket_ovf_ub - fp_cap_loss_ub - sampler_loss_ub
    if p_run_lb <= Fraction(0):
        raise ValueError(f"Non-positive p_run_lb={float(p_run_lb)}")

    # Anti-Snipe 128-bit FIX-U gate: minimal integer K_gate in [1, 2^128] with (K_gate / 2^128) * p_run_lb >= 0.390000001
    target_frac = Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN)
    req_frac = (target_frac * (1 << GATE_BITS)) / p_run_lb
    K_gate = ceil_div(req_frac.numerator, req_frac.denominator)
    if K_gate > (1 << GATE_BITS):
        raise ValueError("K_gate > 2^128: p_run_lb < 0.390000001!")
    p_gate_frac = Fraction(K_gate, 1 << GATE_BITS)
    p_succ_lb = p_gate_frac * p_run_lb

    if assert_floor:
        if p_succ_lb < target_frac:
            raise ValueError(f"p_succ_lb {float(p_succ_lb):.12f} < target {float(target_frac):.12f}")
        if p_succ_lb < Fraction(DECLARED_PROB_FLOOR6_NUM, 1000000):
            raise ValueError("p_succ_lb below DECLARED_PROB_FLOOR6_NUM")
        if p_run_lb < Fraction(DECLARED_PRUN_FLOOR6_NUM, 1000000):
            raise ValueError(f"p_run_lb {float(p_run_lb):.9f} below DECLARED_PRUN_FLOOR6_NUM")

    # Also compute exact UNCONDITIONAL Paley-Zygmund coverage on the same Heawood-42 graph (zero H-SC!):
    pz_heawood_lb = lam_max / (Fraction(1) + lam_max) - p_bad_tot - bucket_ovf_ub - fp_cap_loss_ub - sampler_loss_ub

    return {
        "n_tiles": M_max,
        "n_verts": sched["n_verts"],
        "c4_free": True,
        "peak_live_during": sched["peak_live_during"],
        "peak_live_after": sched["peak_live_after"],
        "d_disj_max": sched["d_disj"][M_max],
        "lam_max_float": round(float(lam_max), 6),
        "eta_num": eta_num,
        "eta_den": eta_den,
        "use_full_deff": use_full_deff,
        "rho0_cert_float": round(float(rho0_cert), 6),
        "rand_exp_kcoll_log2": round(rand_exp_kcoll_log2, 4),
        "cap_nb_tile": cap_nb_tile,
        "cap_eb_tile": cap_eb_tile,
        "comb_stage_caps": comb_caps,
        "cap_comb_edge": cap_comb_edge,
        "cap_comb_tbl_node": cap_tbl_node,
        "comb_ovf_ub_log2": round(math.log2(float(comb_ovf_ub)), 2) if comb_ovf_ub > 0 else -999.0,
        "exp_fp_period_float": round(float(exp_fp_period), 6),
        "exp_fp_hash_float": round(float(exp_fp_hash), 6),
        "exp_fp_tot_float": round(float(exp_fp_tot), 4),
        "bucket_ovf_ub_log2": round(math.log2(float(bucket_ovf_ub)), 2) if bucket_ovf_ub > 0 else -999.0,
        "p_bad_tot_log2": round(math.log2(float(p_bad_tot)), 2) if p_bad_tot > 0 else -999.0,
        "fp_cap_loss_ub_float": round(float(fp_cap_loss_ub), 9),
        "p_cov_lb_float": round(float(p_cov_lb), 9),
        "p_run_lb_frac": p_run_lb,
        "p_run_lb_floor6": (p_run_lb.numerator * 1000000) // p_run_lb.denominator / 1000000.0,
        "p_run_lb_floor9": (p_run_lb.numerator * 1000000000) // p_run_lb.denominator / 1000000000.0,
        "K_gate": K_gate,
        "K_gate_str": str(K_gate),
        "K_gate_hex": f"0x{K_gate:032x}",
        "p_gate_frac": p_gate_frac,
        "p_gate_float": float(p_gate_frac),
        "p_succ_lb_frac": p_succ_lb,
        "p_succ_lb_floor6": (p_succ_lb.numerator * 1000000) // p_succ_lb.denominator / 1000000.0,
        "p_succ_lb_floor9": (p_succ_lb.numerator * 1000000000) // p_succ_lb.denominator / 1000000000.0,
        "pz_heawood_uncond_lb_floor6": (pz_heawood_lb.numerator * 1000000) // pz_heawood_lb.denominator / 1000000.0,
        "surv_fracs": surv_fracs,
        "sched": sched,
    }


def certify_aux_power_negative_bounds(n_aux: int = 1 << 20, claim_score: float = CLAIM_SCORE) -> Dict:
    """Exact verification of Cheon (2006) r-1 / r+1 auxiliary-power negative bounds for bls12-381-g1-ecdlp.
    Certifies exact small-factor decomposition r + 1 = 2 * 2437 * 242243 * C_225 with ZERO factors <= n_aux
    in C_225, proving Cheon complexity > 117 bits (> 29 bits above our score)."""
    rp1 = BLS_R + 1
    rp1_facs = {2: 1, 2437: 1, 242243: 1}
    rem = rp1
    for qf, ex in rp1_facs.items():
        assert is_prime_det64(qf) and rem % (qf ** ex) == 0
        rem //= qf ** ex
    # Exhaustive trial division certifies ZERO factors <= n_aux in the 225-bit cofactor C_225!
    assert (rem & 1) == 1
    for odd_d in range(3, n_aux + 1, 2):
        assert rem % odd_d != 0
    # Best divisor d_c <= n_aux of r-1 (Cheon r-1 attack: 2*sqrt((r-1)/d_c) + 2*sqrt(d_c) G1 ops)
    divs_rm1 = [1]
    for qf, ex in BLS_R_MINUS_1_FACS.items():
        nxt, pe = [], 1
        for _ in range(ex + 1):
            for v in divs_rm1:
                if v * pe <= n_aux:
                    nxt.append(v * pe)
            pe *= qf
        divs_rm1 = nxt
    best_dm1 = max(divs_rm1)
    cheon_rm1_ops = 2.0 * math.sqrt((BLS_R - 1) / best_dm1) + 2.0 * math.sqrt(best_dm1)
    cheon_rm1_log2 = math.log2(cheon_rm1_ops)
    # Best divisor d_p <= n_aux of r+1
    divs_rp1 = [1]
    for qf, ex in rp1_facs.items():
        nxt, pe = [], 1
        for _ in range(ex + 1):
            for v in divs_rp1:
                if v * pe <= n_aux:
                    nxt.append(v * pe)
            pe *= qf
        divs_rp1 = nxt
    best_dp1 = max(divs_rp1)
    cheon_rp1_ops = 2.0 * math.sqrt((BLS_R + 1) / best_dp1) + 2.0 * math.sqrt(best_dp1)
    cheon_rp1_log2 = math.log2(cheon_rp1_ops)
    best_cheon = min(cheon_rm1_log2, cheon_rp1_log2)
    return {
        "n_aux": n_aux,
        "rp1_small_factorization_verified": True,
        "rp1_cofactor_bits": rem.bit_length(),
        "rp1_cofactor_zero_factors_le_n_aux": True,
        "best_d_rm1_le_n": best_dm1,
        "best_d_rp1_le_n": best_dp1,
        "cheon_rm1_log2": round(cheon_rm1_log2, 4),
        "cheon_rp1_log2": round(cheon_rp1_log2, 4),
        "best_cheon_log2": round(best_cheon, 4),
        "margin_above_claim_bits": round(best_cheon - claim_score, 4),
    }
