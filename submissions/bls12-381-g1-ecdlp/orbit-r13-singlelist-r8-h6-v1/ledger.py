"""Analytical scalar AArch64 ledger, exact rational probability certifier, and exact
integer RAM & distributed NTT twiddle schedule for bls12-381-g1-ecdlp
on a P = 2^48-processor ARMv8.0-A 48-bit-VA 6D 256-ary Hamming graph H(6, 256).

Single-List Self-Collision Mode (L=1, M = 504 * 2^79 signed window, two explicit
fixed-instance heuristics: H-SC normalized secant coverage >= 0.395 and H-FP
K_coll <= 2^150 colliding coset pairs of T: F_r*/H -> F_p); all remaining
probability terms are 100% unconditional in exact rational arithmetic. All scalar
ARMv8.0-A kernels (_r8_dif_asm, _r8_dit_asm, _r8_dit_m1_skip_asm,
_shoup_twid_build_loop_asm, fwd_modq7_asm, explicit_crt7_fast_asm) are statically
opcode-audited and dynamically executed in arm64_kernel_audit.py."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict, List, Tuple

# =========================================
# 1. Production BLS12-381 Constants & Factorization of r - 1
# =========================================
BLS_P = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
BLS_R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
BLS_U = -0xd201000000010000
BLS_U_ABS = 0xd201000000010000
TRACK_ID = 'bls12-381-g1-ecdlp'
C_REF = 2000  # Fixed BLS12-381 G1 reference normalization unit from classical-group-work-v2.json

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

# Headline Single-List Self-Collision (H-SC + H-FP) operating point:
# L=1, d = 2^3 * 3 * 11 * 19 * 906349 * 2529403 * 52437899 (log2 d = 78.996501),
# B = 2^79, os = 8 (S1 = 7*B, ring = 8*B = 2^82), c = 6 (S_tot = 42*B),
# M_pos = 36 * S1, M_neg = 36 * S1, M = 72 * S1 = 504 * 2^79 (exact 6+6 outer blocks, 0 tail waste), P = 2^48.
HEADLINE_L = 1
HEADLINE_D = 602998594393581220931448
HEADLINE_M_POS = 36 * 7 * (1 << 79)
HEADLINE_M_NEG = 36 * 7 * (1 << 79)
HEADLINE_M = HEADLINE_M_POS + HEADLINE_M_NEG  # 304649306542886552025956352 (< 2^88)
HEADLINE_VERIFY_CAP = 1 << 22                 # 4,194,304 worst-case verified candidates
HEADLINE_BSGS_MBABY_LOG2 = 36                 # Per-candidate Node-0 BSGS baby table: 2^36 x 608B (double-buf 83.6 TB < 2^48 B)
SAMPLER_R_MAX = 64
HFP_K_MAX = 1 << 150
HSC_COV_NUM = 395
HSC_COV_DEN = 1000

CLAIM_SCORE_NUM = 91380000
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN  # 91.380000 (= 4569/50); W(n) = (T_core + 20000*n)/2000, scored n=2^20
SCORING_N = 1048576
IR_STREAM_A_ENTRY = 20000  # O(1)-RAM UTF-8 JSON scan bound per A[i] entry
# Literal declared outward-rounded manifest bounds (verified in exact rational arithmetic below)
DECLARED_RAM_CEIL6_NUM = 94907183
DECLARED_NODE_RAM_CEIL6_NUM = 46907183
DECLARED_PREPROC_CEIL6_NUM = 83598874
DECLARED_PROB_FLOOR6_NUM = 394782

HASH_K_WISE = 8           # Degree-7 F_{P167} polynomial hash -> exact 8-wise independence
TRUNC_KEY_BITS = 167      # 167-bit key in F_{P167} (bits 0..47 = H(6, 256) dest, bits 48..166 local)
DUP_GUARD_T = 5_000_000   # Markov duplicate-pair guard (2*T = 1e7 << 0.05*m_pad/256)

# Certified 167-bit Proth-2^128 hash prime: P167 = (2^39 - 41)*2^128 + 1 < 2^167 (witness g = 5)
P167_C = (1 << 39) - 41
P167_PRIME = (P167_C << 128) + 1
P167_WITNESS = 5

# 7 Certified 122-bit Proth-2^85 NTT primes: q_j = c_j * 2^85 + 1 = 2^122 - d_j * 2^85 + 1
CERTIFIED_CRT7_PRIMES: List[Tuple[int, int, int]] = [
    (137438953469, (137438953469 << 85) + 1, 3),   # d_j = 3
    (137438953383, (137438953383 << 85) + 1, 5),   # d_j = 89
    (137438953371, (137438953371 << 85) + 1, 5),   # d_j = 101
    (137438953265, (137438953265 << 85) + 1, 3),   # d_j = 207
    (137438953251, (137438953251 << 85) + 1, 5),   # d_j = 221
    (137438953131, (137438953131 << 85) + 1, 5),   # d_j = 341
    (137438953089, (137438953089 << 85) + 1, 13),  # d_j = 383
]


def is_prime_det64(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def verify_crt7_primes() -> Dict:
    """Deterministic Proth primality + order-2^85 root + red6_pm + Shoup/Mont overflow certification."""
    seen = set()
    prod = 1
    max_mont_inter = 0
    max_shoup_r_over_q = 0.0
    max_red6_r_over_q = 0.0
    for c_j, q_j, g_j in CERTIFIED_CRT7_PRIMES:
        if not (1 <= c_j < (1 << 85) and (c_j & 1) == 1):
            raise ValueError("Invalid Proth multiplier c_j")
        if q_j != (c_j << 85) + 1 or q_j >= (1 << 122):
            raise ValueError("Prime not in 122-bit Proth-2^85 form")
        d_j = (1 << 37) - c_j
        if not (0 < d_j <= 383 and q_j == (1 << 122) - (d_j << 85) + 1):
            raise ValueError(f"Prime failed special-Proth form 2^122 - d_j*2^85 + 1: d_j={d_j}")
        if (q_j & ((1 << 64) - 1)) != 1:
            raise ValueError("q_lo64 != 1")
        if pow(g_j, (q_j - 1) >> 1, q_j) != q_j - 1:
            raise ValueError(f"Proth witness failed for c_j={c_j}")
        if pow(g_j, q_j - 1, q_j) != 1:
            raise ValueError(f"Fermat check failed for c_j={c_j}")
        w85 = pow(g_j, c_j, q_j)
        if pow(w85, 1 << 84, q_j) != q_j - 1 or pow(w85, 1 << 85, q_j) != 1:
            raise ValueError(f"Order-2^85 root failed for c_j={c_j}")
        if q_j in seen:
            raise ValueError("Duplicate CRT prime")
        seen.add(q_j)
        prod *= q_j
        # Exact lazy Montgomery intermediate bit bound for [0, 4q)^2: 16*q^2 + (2^128 - 1)*q < 2^251 < 2^256
        inter = 16 * q_j * q_j + ((1 << 128) - 1) * q_j
        if inter.bit_length() > max_mont_inter:
            max_mont_inter = inter.bit_length()
        # Exact Proth-Shoup upper bound on r/q for x < 32*q: 32*q/2^128 + 3 < 3.5 < 4.0
        shoup_ub = (32.0 * q_j) / float(1 << 128) + 3.0
        if shoup_ub > max_shoup_r_over_q:
            max_shoup_r_over_q = shoup_ub
        # Exact 6-insn red6_pm upper bound for x < 2^128: (2^122 - 1) + 63*d_j*2^85 - 63 < 1.00001*q_j
        red6_max = ((1 << 122) - 1) + ((63 * d_j) << 85) - 63
        red6_ub = red6_max / float(q_j)
        if red6_ub > max_red6_r_over_q:
            max_red6_r_over_q = red6_ub

    if not (1 <= P167_C < (1 << 39) and (P167_C & 1) == 1):
        raise ValueError("Invalid P167 Proth multiplier")
    if P167_PRIME != (P167_C << 128) + 1 or P167_PRIME >= (1 << 167) or P167_PRIME <= (1 << 166):
        raise ValueError("Invalid P167 prime")
    if pow(P167_WITNESS, (P167_PRIME - 1) >> 1, P167_PRIME) != P167_PRIME - 1:
        raise ValueError("P167 Proth witness failed")
    if pow(P167_WITNESS, P167_PRIME - 1, P167_PRIME) != 1:
        raise ValueError("P167 Fermat check failed")

    return {
        "n_primes": len(CERTIFIED_CRT7_PRIMES),
        "prod": prod,
        "capacity_bits": math.log2(prod),
        "max_mont_inter_bits": max_mont_inter,
        "max_shoup_r_over_q_ub": math.ceil(max_shoup_r_over_q * 1000000) / 1000000.0,
        "max_red6_r_over_q_ub": math.ceil(max_red6_r_over_q * 1000000) / 1000000.0,
        "p167_certified": True,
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
    # Verify exact factorization of HEADLINE_D
    d_fac_check = (2 ** 3) * 3 * 11 * 19 * 906349 * 2529403 * 52437899
    if d_fac_check != HEADLINE_D:
        raise ValueError("HEADLINE_D factorization mismatch")
    # Primitive root 7 mod r
    for q_fac in BLS_R_MINUS_1_FACS:
        if pow(7, (BLS_R - 1) // q_fac, BLS_R) == 1:
            raise ValueError("7 is not primitive mod r")
    omega_d = pow(7, (BLS_R - 1) // HEADLINE_D, BLS_R)
    if pow(omega_d, HEADLINE_D, BLS_R) != 1:
        raise ValueError("omega_d^d != 1")
    for q_fac in BLS_R_MINUS_1_FACS:
        if HEADLINE_D % q_fac == 0 and pow(omega_d, HEADLINE_D // q_fac, BLS_R) == 1:
            raise ValueError(f"omega_d order divides d/{q_fac}")
    eligible = 1
    for q_fac, exp in BLS_R_MINUS_1_FACS.items():
        if q_fac == 2:
            eligible *= (exp - 1)
        elif q_fac == 3:
            eligible *= exp
        else:
            eligible *= (exp + 1)
    return {
        "eligible_divisors_12": eligible,
        "d": HEADLINE_D,
        "d_log2": round(math.log2(HEADLINE_D), 6),
        "n_cosets": (BLS_R - 1) // HEADLINE_D,
        "n_cosets_log2": round(math.log2((BLS_R - 1) // HEADLINE_D), 6),
        "omega_d_hex": f"0x{omega_d:064x}",
    }


def ceil_pow2(x: int) -> int:
    return 1 if x <= 1 else (1 << (x - 1).bit_length())


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


# =========================================
# 2. Pure-Integer Binary-Squaring Log2 & Exploratory Mode A (H-FP) Certifier
# =========================================
def log2_upper_frac(num: int, den: int, prec_bits: int = 40, scale_bits: int = 128) -> Fraction:
    if num <= 0 or den <= 0:
        raise ValueError("log2 requires positive arguments")
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
        d_s = den << k
        n_s = num
    else:
        if (num << (-k)) < den:
            k -= 1
        n_s = num << (-k)
        d_s = den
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


def log2_lower_frac(num: int, den: int, prec_bits: int = 40, scale_bits: int = 128) -> Fraction:
    if num <= 0 or den <= 0:
        raise ValueError("log2 requires positive arguments")
    k = num.bit_length() - den.bit_length()
    if k >= 0:
        if num < (den << k):
            k -= 1
        d_s = den << k
        n_s = num
    else:
        if (num << (-k)) < den:
            k -= 1
        n_s = num << (-k)
        d_s = den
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


def _stirling2_assoc2_row(k: int) -> List[int]:
    dp = [[0] * (k // 2 + 1) for _ in range(k + 1)]
    dp[0][0] = 1
    for n in range(2, k + 1):
        for r in range(1, n // 2 + 1):
            dp[n][r] = r * dp[n - 1][r] + (n - 1) * dp[n - 2][r - 1]
    return dp[k]


def certify_exploratory_l1_probability(
    d: int,
    M: int,
    L: int = 1,
    s_dim: int = 6,
    R_ary: int = 256,
    r_max: int = SAMPLER_R_MAX,
    k_max: int = HFP_K_MAX,
    verify_cap: int = HEADLINE_VERIFY_CAP,
    M_pos: int = -1,
    M_neg: int = -1,
) -> Dict:
    """Exact rational Single-List Self-Collision (H-SC + H-FP) probability certificate.
    Disclosed fixed-instance heuristics:
      (1) H-SC: normalized secant image U(H, M) excluding {+-1, +-u, +-u^-1} satisfies
          |U(H, M)| / r >= 0.395 (vs Poisson random-set expectation 1 - exp(-lam) = 0.41355);
      (2) H-FP: K_coll <= 2^150 colliding unordered coset pairs of T: F_r*/H -> F_p.
    Every remaining term (zero-point, h=-1 mirror, and 4 BLS12 seed-ratio bad-shift exclusions,
    exact pairwise-uniform false-positive expectations across C(M,2) pairs, bounded exact rejection
    sampling R_max=64, 2-stage 8-wise P167_Proth hash collisions with Markov total-candidate cap
    C_tot = W + F <= verify_cap, Markov duplicate-h guard, and 8th-moment 2-associated Stirling
    6-stage H(6, 256) single-list overflow bound) is 100% unconditional in exact rational arithmetic.
    Per-candidate Node-0 Frobenius-canonicalized BSGS (m_baby = 2^36) has zero probability loss."""
    if L != 1:
        raise ValueError("Single-List L=1 certifier expects L == 1")
    if M_pos < 0 or M_neg < 0:
        M_pos = (M + 1) // 2
        M_neg = M // 2
    if M_pos + M_neg != M:
        raise ValueError("M_pos + M_neg must equal M")
    dim = s_dim * (R_ary.bit_length() - 1)
    if (1 << dim) != (R_ary ** s_dim):
        raise ValueError("R_ary must be a power of two")

    log2_p_lo = log2_lower_frac(BLS_P, 1, prec_bits=40)
    eps_cert = log2_upper_frac(2 * d * BLS_R, BLS_R - 1, prec_bits=40) / (2 * log2_p_lo)

    n_cosets = (BLS_R - 1) // d
    rand_exp_kcoll_log2 = math.log2(n_cosets * (n_cosets - 1) / (2.0 * float(BLS_P)))

    n_pairs = M * (M - 1) // 2
    # Exclude h in {+-1, +-u, +-u^-1} (6 algebraic elements) from lam; keep full (d-1) in upper bounds!
    lam = Fraction(n_pairs * (d - 6), BLS_R)
    pois_ref_float = 1.0 - math.exp(-float(lam))
    p_cov = Fraction(HSC_COV_NUM, HSC_COV_DEN)

    # Unconditional bad-shift exclusions over uniform u_shift = (x + alpha)/beta in F_r:
    # (a) zero point a_i == 0 mod r (<= M shifts),
    # (b) h = -1 mirror symmetry 2*u == -(i+j) (<= 2*M - 1 shifts),
    # (c) 4 BLS12 seed-ratio elements h in {+-u, +-u^-1} with |u| < M (<= 4 * 2 * |u| * M shifts).
    zero_loss_ub = Fraction(M, BLS_R)
    mirror_loss_ub = Fraction(2 * M - 1, BLS_R)
    seed_ratio_loss_ub = Fraction(8 * BLS_U_ABS * M, BLS_R)
    bad_shift_loss_ub = zero_loss_ub + mirror_loss_ub + seed_ratio_loss_ub

    # Within-list pairs C(M, 2): every fixed pair (j < i) has (a_i, a_j) 100% unconditionally uniform
    # over all r*(r-1) ordered distinct pairs in F_r^2 (since beta in F_r*, alpha in F_r).
    rho_period_within = Fraction(2 * d * d * k_max, BLS_R * (BLS_R - 1))
    trunc_coll_ub = Fraction(2, P167_PRIME)
    exp_true_all_ub = Fraction(n_pairs * (d - 1), BLS_R)
    exp_period_fp_ub = Fraction(n_pairs) * rho_period_within
    exp_trunc_fp_ub = Fraction(n_pairs) * trunc_coll_ub
    exp_fp_ub = exp_period_fp_ub + exp_trunc_fp_ub
    fp_cap_abort_ub = (exp_true_all_ub + exp_fp_ub) / Fraction(verify_cap + 1)

    # Bounded exact rejection sampling: 2 draws (u_1, beta) in F_r*, 1 draw alpha in F_r,
    # 11 draws (a_0..a_2, c_0..c_7) in F_{P167} (14 total draws, <= 896 worst-case compares)
    rej_u = Fraction((1 << 255) - (BLS_R - 1), 1 << 255)
    rej_r = Fraction((1 << 255) - BLS_R, 1 << 255)
    rej_167 = Fraction((1 << 167) - P167_PRIME, 1 << 167)
    if not (rej_u < Fraction(1, 2) and rej_r < Fraction(1, 2) and rej_167 < Fraction(1, 2)):
        raise ValueError("Rejection probability >= 1/2")
    sampler_abort_ub = 2 * (rej_u ** r_max) + (rej_r ** r_max) + (3 + HASH_K_WISE) * (rej_167 ** r_max)

    # Single-list duplicate-h Markov guard (unconditional linearity of expectation across C(M, 2) pairs)
    exp_dup_pairs_ub = exp_true_all_ub + exp_fp_ub
    dup_guard_abort_ub = exp_dup_pairs_ub / DUP_GUARD_T

    # Self-contained 8th-moment 2-associated Stirling 6-stage H(6, 256) single-list overflow bound
    P = 1 << dim
    m_pad = ceil_div(M_pos, P) + ceil_div(M_neg, P)
    cap_node = ceil_div(102 * m_pad, 100)
    cap_edge = ceil_div(105 * m_pad, 100 * R_ary)
    mu_node_ub = Fraction(m_pad) + Fraction(P * m_pad, P167_PRIME)
    mu_edge_ub = Fraction(m_pad, R_ary) + Fraction(P * m_pad, P167_PRIME)
    delta_node = Fraction(cap_node) - mu_node_ub - 2 * DUP_GUARD_T
    delta_edge = Fraction(cap_edge) - mu_edge_ub - 2 * DUP_GUARD_T
    if not (delta_node > Fraction(15 * m_pad, 1000) and delta_edge > Fraction(4 * m_pad, 100 * R_ary)):
        raise ValueError("Insufficient H(6, 256) radix-routing deviation slack")

    s2_row = _stirling2_assoc2_row(HASH_K_WISE)
    mom_node = sum(s2_row[r_idx] * (mu_node_ub ** r_idx) for r_idx in range(1, HASH_K_WISE // 2 + 1))
    mom_edge = sum(s2_row[r_idx] * (mu_edge_ub ** r_idx) for r_idx in range(1, HASH_K_WISE // 2 + 1))
    p_single_node_ovf = mom_node / (delta_node ** HASH_K_WISE)
    p_single_edge_ovf = mom_edge / (delta_edge ** HASH_K_WISE)
    bucket_ovf_ub = P * ((s_dim + 1) * p_single_node_ovf + s_dim * R_ary * p_single_edge_ovf)
    route_abort_ub = dup_guard_abort_ub + bucket_ovf_ub

    p_succ_lb = p_cov - fp_cap_abort_ub - bad_shift_loss_ub - sampler_abort_ub - route_abort_ub
    if not (p_succ_lb >= Fraction(DECLARED_PROB_FLOOR6_NUM, 1000000) > Fraction(39, 100)):
        raise ValueError(f"Certified probability below {DECLARED_PROB_FLOOR6_NUM/1e6:.6f}: {float(p_succ_lb)}")
    return {
        "lam_float": float(lam),
        "pois_ref_float": pois_ref_float,
        "hsc_cov_lb_float": float(p_cov),
        "eps_cert_ub_float": float(eps_cert),
        "n_cosets_log2": round(math.log2(n_cosets), 6),
        "rand_exp_kcoll_log2": round(rand_exp_kcoll_log2, 6),
        "hfp_k_max_log2": k_max.bit_length() - 1,
        "p_gen_lb_float": float(p_cov),
        "exp_period_fp_ub_float": float(exp_period_fp_ub),
        "exp_trunc_fp_ub_float": float(exp_trunc_fp_ub),
        "exp_fp_ub_float": float(exp_fp_ub),
        "fp_cap_abort_ub_float": float(fp_cap_abort_ub),
        "zero_loss_ub_float": float(zero_loss_ub),
        "mirror_loss_ub_float": float(mirror_loss_ub),
        "seed_ratio_loss_ub_float": float(seed_ratio_loss_ub),
        "sampler_abort_ub_float": float(sampler_abort_ub),
        "dup_guard_abort_ub_float": float(dup_guard_abort_ub),
        "bucket_ovf_ub_float": float(bucket_ovf_ub),
        "route_abort_ub_float": float(route_abort_ub),
        "p_succ_lb_float": float(p_succ_lb),
        "p_succ_lb_floor6": (p_succ_lb.numerator * 1000000 // p_succ_lb.denominator) / 1000000.0,
        "exceeds_0_39": p_succ_lb >= Fraction(39, 100),
    }


# =========================================
# 3. Literal P = 2^48-Processor ARMv8.0-A 48-Bit-VA H(6, 256) Hamming Profile
# =========================================
@dataclass(frozen=True)
class HammingH6ShoupR8Profile:
    hamming_s: int = 6                  # 6D 256-ary Hamming graph H(6, 256): P = 256^6 = 2^48
    hamming_R: int = 256                # Radix R = 2^8 = 256 per coordinate (b = 8 bits)
    hamming_b: int = 8                  # Coordinate bit width b = 8 (degree 6*255 = 1,530)
    hypercube_dim: int = 48             # Total log2(P) = s * b = 48 (H(48, 2) subset H(6, 256))
    va_limit_bits: int = 48             # Standard ARMv8.0-A 48-bit user VA (256 TiB/node)
    local_ntt_log2_elems: int = 31      # Strict B_loc = 2^31 local tree slice (fits 100% in tree_node)
    edge_ring_bytes: int = 65536        # 64 KiB shared-RAM double-buffered window per H(6, 256) edge (95.625 MiB/node)
    k_primes: int = 7                   # 7 certified 122-bit Proth-2^85 primes (q_j = 2^122 - d_j*2^85 + 1)
    two_adicity: int = 85               # 2^85 | q_j - 1 -> direct 1D NTT up to 2^85
    os_mult: int = 8                    # Overlap-add ring multiplier: S1 = 7*B, ring = 8*B = 2^82 <= 2^85
    c_chunks: int = 6                   # 6 pre-inverted chunks I_0..I_5 (S_tot = 42*B outputs/outer block)
    super_leaf_leaves: int = 341        # 341 deg-12 leaves -> deg-4092 super-leaf (99.90% fill of 2^12)
    rec_bytes: int = 32                 # 32B aligned record: 167b P167 key + 88b idx_u + 1b valid = 256b (4 words)
    fp_bytes: int = 64                  # Padded 8-word (64B) Fp element in native 48-bit VA
    gt_rec_bytes: int = 608             # 576B uncompressed canonical Fp12 + 32B r_baby (Node-0 BSGS baby table)
    radix_passes_rem: int = 8           # 8 x 16b = 128 >= 167 - 48 = 119 remaining key bits after H(6, 256) routing
    radix_passes_gt: int = 288          # 288 x 16b = 4,608 >= 4,572 bits (Node-0 BSGS baby table)
    n_global_barriers: int = 20000      # Explicit 6-stage H(6, 256) butterfly barriers across all 6 phases

    # Line-by-line derived and bundled native scalar ARMv8.0-A instruction bounds (audited in arm64_kernel_audit.py):
    ir_hop_word: int = 3                # Bulk 2,040-word ldp/stp TX+RX+sync: 2.504 literal -> 3 Ir/w (+19.8% margin)
    ir_hop_barrier: int = 25            # Isolated 1-word barrier/sync exchange (unamortized)
    ir_bpc_stage_oh: int = 2            # R-ary BPC strided pointer/loop overhead per stage (<0.5 literal -> 2 Ir/elem)
    ir_r8_inner_per8: int = 304         # r8_kernels.s exact audited inner loop: DIF 304 / DIT 303 insns per 8-elem block
    ir_r8_s8_geom_per8: int = 16        # Exact geometric sum 14*sum(s8_j) <= 14*(8/7)*(N/8) = 16*(N/8) across all R8 stages in pass
    ir_r8_call_proepi: int = 25         # Exact per-stage call prologue(18)+epilogue(7)=25 insns/proc (covers all N>=8 incl. N=8)
    ir_bfly_r4_equiv_122: int = 29      # Leftover Radix-4 Shoup + red6_pm: 104/4 = 26.0 -> 29 Ir (+11.5%)
    ir_bfly_r2_122: int = 38            # Leftover Radix-2 Shoup + red6_pm: 29 literal -> 38 Ir (+31.0%)
    ir_ntt_elem_oh_fwd: int = 8         # Forward DIF outer stage/setup overhead (in-loop ptr/ctrl inside r8_kernels.s)
    ir_ntt_elem_oh_inv: int = 26        # Inverse DIT N^-1*R*inv_M_j shoup15 (15) + mem/loop (5) + setup (6) = 26 Ir (0 cond-sub)
    ir_pruned_fwd_elem: int = 24        # Pruned top-t zero-padded DIF element (15 shoup15 + 4 mem/loop = 19 -> 24 Ir)
    ir_intt_s1_save_per8: int = 138     # r8_kernels.s _r8_dit_m1_skip_asm exact 166 inner vs 304 regular (304 - 166 = 138/8, 18<=25 proepi)
    ir_pw_mul_122: int = 36             # Lazy mont122 ([0,4q)^2 -> [0,1.25q), 28 insns) + 5 mem/loop = 33 -> 36 Ir
    ir_pw_ratmerge_122: int = 210       # Fused X-shift ratmerge w/ red6_pm (3 mont122 + 4 shoup15 + 2 red6_pm): 190 -> 210 Ir
    ir_fwd_modq7: int = 445             # fwd_modq7_asm.s (121/128/128/4b split + 2-step Proth Mont): 433 dyn <= 445 Ir (+2.8%)
    ir_crt7_modp: int = 525             # explicit_crt7_asm.s (direct [0,7q)^7, 8-insn k_est): 514 dyn <= 525 Ir (+2.1%)
    ir_res_overlap_add: int = 10        # Pure 2-limb add [0,3.5q)+[0,3.5q)->[0,7q) (0 reduction, 7 literal -> 10 Ir)
    ir_fp_addsub: int = 60              # 6-limb Fp add/sub + cond +-p
    ir_hash_p167: int = 620             # 3 compress + 7 Horner mod P167_Proth (550 <= 620 Ir)
    ir_pack_rec32: int = 64             # Pack 167b P167 key + 88b idx_u + 1b valid into 4 words (32B)
    ir_fp_mul: int = 750                # 6-limb Fp mul (~2x blst_fp_mul = 383 Ir)
    ir_scalar_mul_r: int = 350          # 4-limb modular mul mod r
    ir_scalar_inv_r: int = 180000       # Fermat (1-h)^(r-2) mod r (<= 178,500 Ir)
    ir_gt_mul: int = 23000              # Pinned blst_fp12_mul = 22,996 Ir rounded up
    ir_frob: int = 15000                # Fp12 Frobenius endomorphism
    ir_gt_exp: int = 1600000            # Fixed-base Win8 256-bit exp (<= 713K -> 1.6M Ir)
    ir_gt_exp_var: int = 11750000       # Variable-base 255-bit binary exp (<= 11.73M -> 11.75M Ir)
    ir_orbit_leaf: int = 550000         # Algebraic Trace-Newton deg-12 leaf (16 Fp12 + 135 Fp muls)
    ir_win8_tbl_node: int = 1000000000  # Per-node cold-start build of Win8 tables (<= 1.0B Ir/node)
    ir_shoup_twid_build: int = 150      # _shoup_twid_build_loop_asm (<= 76*cnt -> 150 Ir/entry)
    ir_twid_layer_init: int = 200000    # Per-layer base exp + 7 base/step pairs (<50K -> 200K Ir)
    ir_part_32b: int = 32               # 256-bin Histogram + Pointer-Scatter on 32B rec (19 -> 32 Ir)
    ir_radix32_local: int = 40          # 16-bit LSD radix pass on 32B rec (21 -> 40 Ir)
    ir_radix608_local: int = 800        # 16-bit LSD radix pass on 608B Node-0 BSGS baby records
    ir_merge_scan32: int = 80           # Linear local equal-key self-collision scan on 32B recs (<= 35 -> 80 Ir)
    ir_bsearch_608b: int = 600          # Worst-case 72-word comparison probe (word 71..0)
    ir_tbl_rec_build: int = 500         # 608B record write + h_c = h_0 * p^{s*} bookkeeping
    # Cold-start setup on Node 0 (2 pairings 120M + online construction 100M + canonical JSON
    # decode/val (n,T,A[0]) 25M + rej sample 5M + initial GT exps 24M + [s]P0=T check 4M -> 350M Ir):
    ir_setup_val_final: int = 350000000

    @property
    def ir_hop_122b(self) -> int: return 2 * self.ir_hop_word      # 6 Ir
    @property
    def ir_hop_32b(self) -> int: return 4 * self.ir_hop_word       # 12 Ir
    @property
    def ir_hop_64b(self) -> int: return 8 * self.ir_hop_word       # 24 Ir
    @property
    def ir_hop_608b(self) -> int: return 76 * self.ir_hop_word     # 228 Ir


PROF_H6 = HammingH6ShoupR8Profile()


# =========================================
# 4. Exact Direct 1D Proth-Shoup Radix-8 NTT & Subtree-Localized H(6, 256) BPC
# =========================================
def _pass_bfly_ir(N: int, stages: int, prof: HammingH6ShoupR8Profile, n_active_procs: int = 1) -> int:
    """Exact butterfly Ir for a 100%-local NTT pass of `stages` stages using Radix-8
    with exact leftover Radix-4 (stages % 3 == 2) or Radix-2 (stages % 3 == 1).
    Unmodified r8_kernels.s executes exact 25 + 14*s8 + 304*(N_loc/8) per R8 stage;
    across r8_calls >= 1 stages in a pass, sum(14*s8_j) <= 14*(8/7)*(N_loc/8) = 16*(N_loc/8)
    identically, so (N//8)*(304*r8_calls + 16) + n_active_procs*r8_calls*25 is a
    strict universal upper bound for every legal (s8, n_blocks) >= (1, 1) (incl. N=8: 343 <= 345)."""
    if stages <= 0:
        return 0
    rem = stages % 3
    r8_stages = stages - rem
    r4_stages = 2 if rem == 2 else 0
    r2_stages = 1 if rem == 1 else 0
    r8_calls = r8_stages // 3
    r8_ir = (
        (N // 8) * (r8_calls * prof.ir_r8_inner_per8 + prof.ir_r8_s8_geom_per8)
        + n_active_procs * r8_calls * prof.ir_r8_call_proepi
    ) if r8_calls > 0 else 0
    return r8_ir + (N // 2) * (
        r4_stages * prof.ir_bfly_r4_equiv_122
        + r2_stages * prof.ir_bfly_r2_122
    )


def _bpc_pass_stages(log_N: int, subcube_dim: int, hamming_b: int) -> List[int]:
    """Exact coordinate-aligned 1-Swap 2-Pass / 2-Swap 3-Pass BPC pass decomposition on H(s, R).
    Never splits any hamming_b-bit Hamming coordinate across two swaps, guaranteeing every active
    coordinate is exchanged at most once (full_coords*(R-1)/R + partial*(R_sub-1)/R_sub hops)."""
    if subcube_dim == 0:
        return [log_N]
    k_loc = log_N - subcube_dim
    if k_loc < 1:
        raise ValueError(f"k_loc={k_loc} < 1 for log_N={log_N}, subcube_dim={subcube_dim}")
    if subcube_dim <= k_loc:
        return [k_loc, subcube_dim]
    full_coords = subcube_dim // hamming_b
    s_lo = (full_coords + 1) // 2
    p3 = s_lo * hamming_b
    p2 = subcube_dim - p3
    if p2 < 1 or p3 < 1 or p2 > k_loc or p3 > k_loc:
        raise ValueError(f"Coordinate-aligned 2-Swap BPC infeasible: k_loc={k_loc}, p2={p2}, p3={p3}")
    return [k_loc, p2, p3]


@lru_cache(maxsize=None)
def ntt_1d_cost(
    N: int,
    prof: HammingH6ShoupR8Profile,
    subcube_dim: int = -1,
    is_inv: bool = False,
    prune_fwd_top: int = 0,
    skip_intt_s1: bool = False,
) -> Tuple[int, int]:
    """Exact integer Ir cost (compute_ir, route_ir) of ONE direct 1D Proth-Shoup
    Radix-8/4/2 NTT of length N = 2^m <= 2^85 across a subcube of dimension `subcube_dim`
    embedded in H(6, 256) (s = 6 coordinates of b = 8 bits, R = 256)."""
    if not (N >= 2 and (N & (N - 1)) == 0):
        raise ValueError("1D NTT length must be power of two >= 2")
    if prune_fwd_top > 0 and (is_inv or skip_intt_s1):
        raise ValueError("prune_fwd_top applies strictly to forward zero-padded DIF")
    if skip_intt_s1 and not is_inv:
        raise ValueError("skip_intt_s1 applies strictly to inverse DIT right after mont122_lazy")
    log_N = N.bit_length() - 1
    if log_N > prof.two_adicity:
        raise ValueError("1D NTT length exceeds 2^85 two-adicity")

    if subcube_dim < 0:
        subcube_dim = 0 if log_N <= prof.local_ntt_log2_elems else min(prof.hypercube_dim, log_N - prof.local_ntt_log2_elems)
        if log_N >= prof.hypercube_dim + (prof.hypercube_dim // 2):
            subcube_dim = prof.hypercube_dim

    elem_oh = prof.ir_ntt_elem_oh_inv if is_inv else prof.ir_ntt_elem_oh_fwd
    stages = _bpc_pass_stages(log_N, subcube_dim, prof.hamming_b)
    if subcube_dim == 0:
        route_ir = 0
    else:
        # Exact H(6, 256) R-ary BPC swap routing across subcube_dim bits (each coordinate swapped once):
        full_coords = subcube_dim // prof.hamming_b
        rem_bits = subcube_dim % prof.hamming_b
        R = prof.hamming_R
        route_ir = full_coords * ((N * (R - 1) // R) * prof.ir_hop_122b + N * prof.ir_bpc_stage_oh)
        if rem_bits > 0:
            R_sub = 1 << rem_bits
            route_ir += (N * (R_sub - 1) // R_sub) * prof.ir_hop_122b + N * prof.ir_bpc_stage_oh

    n_active_procs = 1 << subcube_dim
    if prune_fwd_top > 0:
        if stages[0] < prune_fwd_top:
            raise ValueError("prune_fwd_top exceeds node-local Pass-1 stages")
        s0 = stages[0] - prune_fwd_top
        bfly_ir = (
            _pass_bfly_ir(N, s0, prof, n_active_procs=n_active_procs)
            + sum(_pass_bfly_ir(N, st, prof, n_active_procs=n_active_procs) for st in stages[1:])
            + ((1 << prune_fwd_top) - 1) * (N >> prune_fwd_top) * prof.ir_pruned_fwd_elem
            + N * elem_oh
        )
        return bfly_ir, route_ir

    bfly_ir = sum(_pass_bfly_ir(N, st, prof, n_active_procs=n_active_procs) for st in stages) + N * elem_oh
    if skip_intt_s1:
        # Strict R8-aligned m=1 gate: lowest-stride pass (stages[-1]) must be a positive multiple of 3
        # (for global arrays stages[-1] = 24 = 8*3; for local arrays log_N % 3 == 0).
        if stages[-1] < 3 or (stages[-1] % 3 != 0):
            raise ValueError(f"skip_intt_s1 requires an R8-aligned m=1 stage (stages={stages})")
        bfly_ir -= (N // 8) * prof.ir_intt_s1_save_per8
    return bfly_ir, route_ir


@lru_cache(maxsize=None)
def poly_merge_cost(op_len: int, prof: HammingH6ShoupR8Profile, subcube_dim: int) -> Tuple[int, int]:
    grid = 2 * ceil_pow2(op_len)
    log_g = grid.bit_length() - 1
    # 4 forward NTTs of 50%-zero-padded deg <= op_len polynomials (pruned top 1 stage in local Pass 1)
    cf_f, rf_f = ntt_1d_cost(grid, prof, subcube_dim=subcube_dim, is_inv=False, prune_fwd_top=1)
    # N_out = N1*D2 + N2*D1 is sum of 2 mont122 outputs (< 2.5q) -> unskipped INTT;
    # D_out = D1*D2 (< 1.25q) -> skip m=1 strictly when lowest-stride pass is R8-aligned (mult of 3)!
    cf_in, rf_in = ntt_1d_cost(grid, prof, subcube_dim=subcube_dim, is_inv=True, skip_intt_s1=False)
    last_pass_stages = _bpc_pass_stages(log_g, subcube_dim, prof.hamming_b)[-1]
    can_skip_d = (last_pass_stages >= 3) and (last_pass_stages % 3 == 0)
    cf_id, rf_id = ntt_1d_cost(grid, prof, subcube_dim=subcube_dim, is_inv=True, skip_intt_s1=can_skip_d)
    comp_ntt = prof.k_primes * (4 * cf_f + cf_in + cf_id + grid * prof.ir_pw_ratmerge_122)
    route_ntt = prof.k_primes * (4 * rf_f + rf_in + rf_id)
    conv = 4 * op_len * prof.ir_fwd_modq7 + 4 * op_len * prof.ir_crt7_modp
    shift_adds = 4 * op_len * prof.ir_fp_addsub
    return comp_ntt + conv + shift_adds, route_ntt


def subproduct_tree_cost_exact(D_eff: int, B: int, prof: HammingH6ShoupR8Profile) -> Tuple[int, int]:
    """Exact binary subproduct tree with 341-leaf power-of-two super-leaf packing (deg 4092)
    and subtree-localized BPC routing (each subtree of size grid = 2^m spans strictly
    sub_dim = max(0, min(dim, m - local_cap)) hypercube dimensions)."""
    if not (D_eff % 12 == 0 and D_eff >= 12):
        raise ValueError("D_eff must be a positive multiple of 12")
    P = 1 << prof.hypercube_dim
    B_loc = B // P
    local_cap = min(prof.local_ntt_log2_elems, B_loc.bit_length() - 1)  # strictly 31 (2^31 == B_loc)
    tot_c, tot_r = 0, 0

    def merge_level(op_len: int, count: int) -> Tuple[int, int]:
        grid = 2 * ceil_pow2(op_len)
        log_g = grid.bit_length() - 1
        sub_dim = max(0, min(prof.hypercube_dim, log_g - local_cap))
        c, r = poly_merge_cost(op_len, prof, subcube_dim=sub_dim)
        return count * c, count * r

    # Stage 1: 100% node-local packing of K = 341 deg-12 leaves into deg-4092 super-leaves (0 hops)
    n_leaves = D_eff // 12
    K = prof.super_leaf_leaves
    n_full_sl = n_leaves // K
    rem_leaves = n_leaves % K

    def local_superleaf_cost(k_leaves: int) -> int:
        fc, fd, rd = k_leaves, 12, 0
        cost = 0
        while (fc + (1 if rd > 0 else 0)) > 1:
            pairs = fc // 2
            if pairs > 0:
                c, _ = poly_merge_cost(fd, prof, subcube_dim=0)
                cost += pairs * c
            if fc & 1:
                if rd > 0:
                    c, _ = poly_merge_cost(max(fd, rd), prof, subcube_dim=0)
                    cost += c
                    rd += fd
                else:
                    rd = fd
            fc = pairs
            fd *= 2
        return cost

    tot_c += n_full_sl * local_superleaf_cost(K)
    if rem_leaves > 1:
        tot_c += local_superleaf_cost(rem_leaves)

    # Stage 2: Distributed binary merge of deg-4092 super-leaves
    full_count = n_full_sl
    full_deg = 12 * K
    rem_deg = 12 * rem_leaves
    while (full_count + (1 if rem_deg > 0 else 0)) > 1:
        pairs = full_count // 2
        if pairs > 0:
            c, r = merge_level(full_deg, pairs)
            tot_c += c
            tot_r += r
        if full_count & 1:
            if rem_deg > 0:
                c, r = merge_level(max(full_deg, rem_deg), 1)
                tot_c += c
                tot_r += r
                rem_deg += full_deg
            else:
                rem_deg = full_deg
        full_count = pairs
        full_deg *= 2
    return tot_c, tot_r


def newton_inv_and_extend_cost(D_eff: int, B: int, prof: HammingH6ShoupR8Profile) -> Tuple[int, int]:
    """Exact integer Ir cost of optimized Newton inversion:
      (a) Doubling n -> 2n up to n = B (I_B = D^{-1} mod X^B), reusing NTT_{2n}(I_n) from Step 1
          inside Step 2 (5 NTTs/doubling) with pruned top-1 fwds and INTT m=1 skip;
      (b) B -> 2B -> 4B -> 7B doubling via exact length-B cyclic wraps (caching NTT_B(D) once);
      (c) Extending I_0 -> I_1 .. I_{c_chunks-1} via length-B cyclic wraps + pruned top-3 8B fwds."""
    S1 = (prof.os_mult - 1) * B
    ring_len = prof.os_mult * B
    P = 1 << prof.hypercube_dim
    local_cap = min(prof.local_ntt_log2_elems, (B // P).bit_length() - 1)
    tot_c, tot_r = 0, 0
    # Explicit gather/scatter of first 2^local_cap coeffs onto/from Node 0 across H(6, 256)
    tot_r += 2 * prof.hamming_s * (1 << local_cap) * prof.ir_hop_64b

    # (a) Newton doubling up to n = B (reusing I_n_hat in Step 2!)
    n = 1
    while n < B:
        log_2n = (2 * n).bit_length() - 1
        sub_dim = max(0, min(prof.hypercube_dim, log_2n - local_cap))
        cf_full, rf_full = ntt_1d_cost(2 * n, prof, subcube_dim=sub_dim, is_inv=False)
        cf_p1, rf_p1 = ntt_1d_cost(2 * n, prof, subcube_dim=sub_dim, is_inv=False, prune_fwd_top=1)
        last_st = _bpc_pass_stages(log_2n, sub_dim, prof.hamming_b)[-1]
        can_skip = (last_st >= 3) and (last_st % 3 == 0)
        cf_inv, rf_inv = ntt_1d_cost(2 * n, prof, subcube_dim=sub_dim, is_inv=True, skip_intt_s1=can_skip)
        # Step 1: D_2n * I_n mod (X^{2n}-1) -> 1 full fwd + 1 pruned-1 fwd + 1 inv (keep I_n_hat!)
        s1_c = (
            prof.k_primes * (cf_full + cf_p1 + cf_inv + (2 * n) * prof.ir_pw_mul_122)
            + (min(2 * n, D_eff + 1) + n) * prof.ir_fwd_modq7
            + n * prof.ir_crt7_modp
            + n * prof.ir_fp_addsub
        )
        s1_r = prof.k_primes * (rf_full + rf_p1 + rf_inv)
        # Step 2: -I_n * H_1 mod X^n reusing I_n_hat -> 1 pruned-1 fwd + 1 inv
        s2_c = (
            prof.k_primes * (cf_p1 + cf_inv + (2 * n) * prof.ir_pw_mul_122)
            + n * prof.ir_fwd_modq7
            + n * prof.ir_crt7_modp
        )
        s2_r = prof.k_primes * (rf_p1 + rf_inv)
        tot_c += s1_c + s2_c
        tot_r += s1_r + s2_r
        n *= 2

    # (b) B -> 2B -> 4B -> 7B doubling via exact length-B cyclic wraps (R_k = (1 - (I_{kB} mod (X^B-1))*D) mod (X^B-1))
    cf_b, rf_b = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=False)
    cf_bi, rf_bi = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True)
    cf_2bp1, rf_2bp1 = ntt_1d_cost(2 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=1)
    cf_2bi, rf_2bi = ntt_1d_cost(2 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True)
    cf_4b, rf_4b = ntt_1d_cost(4 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=False)
    cf_4bp1, rf_4bp1 = ntt_1d_cost(4 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=1)
    cf_4bp2, rf_4bp2 = ntt_1d_cost(4 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=2)
    cf_4bi, rf_4bi = ntt_1d_cost(4 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True)

    # Transform & cache NTT_B(D) once (reused for all length-B cyclic wraps in (b), (c), and Phase 4!)
    tot_c += (D_eff + 1) * prof.ir_fwd_modq7 + prof.k_primes * cf_b
    tot_r += prof.k_primes * rf_b

    # b1 (B -> 2B): R_1 via length-B wrap, then I_{B..2B} = (I_B * R_1) mod X^B via length-2B
    tot_c += (
        B * prof.ir_fwd_modq7 + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122) + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
        + (B + D_eff) * prof.ir_fwd_modq7 + prof.k_primes * (2 * cf_2bp1 + cf_2bi + (2 * B) * prof.ir_pw_mul_122) + B * prof.ir_crt7_modp
    )
    tot_r += prof.k_primes * (rf_b + rf_bi + 2 * rf_2bp1 + rf_2bi)

    # b2 (2B -> 4B): fold I_{2B} mod (X^B-1), R_2 via length-B wrap, then I_{2B..4B} = (I_{2B} * R_2) mod X^{2B} via length-4B
    tot_c += (
        B * prof.ir_fp_addsub + B * prof.ir_fwd_modq7 + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122) + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
        + (2 * B + D_eff) * prof.ir_fwd_modq7 + prof.k_primes * (cf_4bp1 + cf_4bp2 + cf_4bi + (4 * B) * prof.ir_pw_mul_122) + (2 * B) * prof.ir_crt7_modp
    )
    tot_r += prof.k_primes * (rf_b + rf_bi + rf_4bp1 + rf_4bp2 + rf_4bi)

    # b3 (4B -> 7B): fold I_{4B} mod (X^B-1), R_4 via length-B wrap, then I_{4B..7B} = (I_{3B} * R_4) mod X^{3B} via length-4B (deg < 4B exact!)
    tot_c += (
        3 * B * prof.ir_fp_addsub + B * prof.ir_fwd_modq7 + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122) + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
        + (3 * B + D_eff) * prof.ir_fwd_modq7 + prof.k_primes * (cf_4b + cf_4bp2 + cf_4bi + (4 * B) * prof.ir_pw_mul_122) + (3 * B) * prof.ir_crt7_modp
    )
    tot_r += prof.k_primes * (rf_b + rf_bi + rf_4b + rf_4bp2 + rf_4bi)

    # (c) Extend I_0 -> I_1 .. I_{c_chunks-1} via length-B cyclic wraps + pruned top-3 length-8B fwds
    if prof.c_chunks > 1:
        cf_ring, rf_ring = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False)
        cf_ring_p3, rf_ring_p3 = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=3)
        cf_ring_i, rf_ring_i = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True)
        # Transform & cache NTT_{8B}(I_0) once (reused directly in Phase 4!)
        tot_c += S1 * prof.ir_fwd_modq7 + prof.k_primes * cf_ring
        tot_r += prof.k_primes * rf_ring
        tot_c += (prof.c_chunks - 1) * (
            6 * B * prof.ir_fp_addsub + B * prof.ir_fwd_modq7 + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122) + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
            + D_eff * prof.ir_fwd_modq7 + prof.k_primes * (cf_ring_p3 + cf_ring_i + ring_len * prof.ir_pw_mul_122) + S1 * prof.ir_crt7_modp
        )
        tot_r += (prof.c_chunks - 1) * prof.k_primes * (rf_b + rf_bi + rf_ring_p3 + rf_ring_i)
    return tot_c, tot_r


def series_expansion_cost(
    D_eff: int, M_pos: int, M_neg: int, prof: HammingH6ShoupR8Profile
) -> Tuple[int, int, int, int, int, int]:
    B = ceil_pow2(D_eff + 2)
    if not (D_eff + 1 < B):
        raise ValueError("Require D_eff + 1 < B")
    S1 = (prof.os_mult - 1) * B
    ring_len = prof.os_mult * B
    S_tot = prof.c_chunks * S1

    outer_pos = ceil_div(M_pos, S_tot)
    outer_neg = ceil_div(M_neg, S_tot)
    inner_pos = ceil_div(M_pos, S1)
    inner_neg = ceil_div(M_neg, S1)
    outer_per_list = outer_pos + outer_neg
    inner_per_list = inner_pos + inner_neg
    wrap_per_list = max(0, outer_pos - 1) + max(0, outer_neg - 1)

    cf_ring, rf_ring = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False)
    cf_ring_p3, rf_ring_p3 = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=3)
    cf_ring_i, rf_ring_i = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True)
    cf_b, rf_b = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=False)
    cf_bi, rf_bi = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True)

    tot_c, tot_r = 0, 0
    # Single-List: transform remaining c_chunks - 1 inverse chunks I_1..I_{c-1} once (I_0 already transformed in Newton (c))
    n_xform_I = (prof.c_chunks - 1) if prof.c_chunks > 1 else 1
    tot_c += n_xform_I * (S1 * prof.ir_fwd_modq7 + prof.k_primes * cf_ring)
    tot_r += n_xform_I * (prof.k_primes * rf_ring)

    # Outer R_t forward length-8B NTTs (pruned top-3 stages since deg(R_t) < D_eff < B)
    tot_c += outer_per_list * (D_eff * prof.ir_fwd_modq7 + prof.k_primes * cf_ring_p3)
    tot_r += outer_per_list * (prof.k_primes * rf_ring_p3)

    # Inner chunks: pw_mul + inv length-8B NTT (skip m=1) + pure 2-limb overlap-add + S1 Direct Explicit CRT7 ([0, 7q)^7)
    tot_c += inner_per_list * (
        prof.k_primes * (cf_ring_i + ring_len * prof.ir_pw_mul_122 + B * prof.ir_res_overlap_add)
        + S1 * prof.ir_crt7_modp
    )
    tot_r += inner_per_list * (prof.k_primes * rf_ring_i)

    # Palindromic -rev(N): local negation + 2*6 = 12-hop congestion-free H(6, 256) reflection (64B coeffs)
    tot_c += D_eff * prof.ir_fp_addsub
    tot_r += D_eff * (2 * prof.hamming_s * prof.ir_hop_64b)

    # Step-2 length-B cyclic wrap (once per outer block transition): fold F_t mod (X^B-1) + multiply cached NTT_B(D)
    s2_tot = wrap_per_list
    if s2_tot > 0:
        tot_c += s2_tot * (
            S_tot * prof.ir_fp_addsub
            + B * prof.ir_fwd_modq7
            + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122)
            + D_eff * prof.ir_crt7_modp
            + D_eff * prof.ir_fp_addsub
        )
        tot_r += s2_tot * (prof.k_primes * (rf_b + rf_bi))
    return tot_c, tot_r, outer_pos, outer_neg, inner_pos, inner_neg


def pass_twid_entries_and_layers(log_N: int, subcube_dim: int, hamming_b: int, prune_top: int = 0) -> Tuple[int, int]:
    """Exact per-proc (w, w') entry count (sum 2^st-1) and layer count for one BPC direction."""
    stages = _bpc_pass_stages(log_N, subcube_dim, hamming_b)
    entries = sum((1 << st) - 1 for st in stages)
    n_layers = 0
    for idx, st in enumerate(stages):
        rem = st
        if idx == 0 and prune_top > 0:
            if prune_top > st:
                raise ValueError("prune_top exceeds Pass-1 stage count")
            n_layers += 1
            rem -= prune_top
        n_layers += (rem // 3) + (1 if (rem % 3) else 0)
    return entries, n_layers


def compute_twiddle_schedule_exact(D_eff: int, B: int, prof: HammingH6ShoupR8Profile) -> Dict[str, int]:
    """Exact distributed NTT twiddle build & disjoint 6-buffer RAM schedule (zero phase aliasing)."""
    P = 1 << prof.hypercube_dim
    local_cap = min(prof.local_ntt_log2_elems, (B // P).bit_length() - 1)
    hb = prof.hamming_b

    local_entries = local_layers = 0
    for m in range(1, local_cap + 1):
        e0, l0 = pass_twid_entries_and_layers(m, 0, hb, 0)
        e1, l1 = pass_twid_entries_and_layers(m, 0, hb, 1) if m >= 2 else (0, 0)
        ei, li = pass_twid_entries_and_layers(m, 0, hb, 0)
        local_entries += e0 + e1 + ei + (1 << m) + 4
        local_layers += l0 + l1 + li + 1

    log_B = B.bit_length() - 1
    global_entries = global_layers = 0
    for ln, pts in ((log_B, (0,)), (log_B + 1, (1,)), (log_B + 2, (0, 1, 2)), (log_B + 3, (0,))):
        for pt in pts:
            e, l = pass_twid_entries_and_layers(ln, prof.hypercube_dim, hb, pt)
            global_entries += e
            global_layers += l
        ei, li = pass_twid_entries_and_layers(ln, prof.hypercube_dim, hb, 0)
        global_entries += ei + 4
        global_layers += li

    n_leaves, K = D_eff // 12, prof.super_leaf_leaves
    full_count, full_deg, rem_deg = n_leaves // K, 12 * K, 12 * (n_leaves % K)
    tree1_e = tree1_l = max_tree_buf = 0

    def _add_tree(op_deg: int, n_merges: int) -> None:
        nonlocal tree1_e, tree1_l, max_tree_buf
        log_g = (2 * ceil_pow2(op_deg)).bit_length() - 1
        sd = max(0, min(prof.hypercube_dim, log_g - local_cap))
        if sd > 0:
            ap = min(P, n_merges * (1 << sd))
            e1, l1 = pass_twid_entries_and_layers(log_g, sd, hb, 1)
            ei, li = pass_twid_entries_and_layers(log_g, sd, hb, 0)
            per_p = e1 + ei + (1 << (log_g - sd)) + 4
            tree1_e += ap * per_p
            tree1_l += ap * (l1 + li + 1)
            if per_p > max_tree_buf:
                max_tree_buf = per_p

    while (full_count + (1 if rem_deg > 0 else 0)) > 1:
        pairs = full_count // 2
        if pairs > 0:
            _add_tree(full_deg, pairs)
        if full_count & 1:
            if rem_deg > 0:
                _add_tree(max(full_deg, rem_deg), 1)
                rem_deg += full_deg
            else:
                rem_deg = full_deg
        full_count, full_deg = pairs, full_deg * 2

    newt1_e = newt1_l = max_newt_buf = 0
    n = 1
    while n < B:
        log_2n = (2 * n).bit_length() - 1
        sd = max(0, min(prof.hypercube_dim, log_2n - local_cap))
        if sd > 0:
            ap = 1 << sd
            e0, l0 = pass_twid_entries_and_layers(log_2n, sd, hb, 0)
            e1, l1 = pass_twid_entries_and_layers(log_2n, sd, hb, 1)
            ei, li = pass_twid_entries_and_layers(log_2n, sd, hb, 0)
            per_p = e0 + e1 + ei + 4
            newt1_e += ap * per_p
            newt1_l += ap * (l0 + l1 + li)
            if per_p > max_newt_buf:
                max_newt_buf = per_p
        n *= 2

    sub_buf = max(max_tree_buf, max_newt_buf)
    ram_entries = local_entries + global_entries + sub_buf
    kp, ir_e, ir_l = prof.k_primes, prof.ir_shoup_twid_build, prof.ir_twid_layer_init
    ir_cold = kp * (P * (local_entries + global_entries) * ir_e + P * (local_layers + global_layers) * ir_l)
    # Single-List: exactly ONE subproduct tree and ONE Newton inversion!
    ir_tree = kp * (tree1_e * ir_e + tree1_l * ir_l)
    ir_newt = kp * (newt1_e * ir_e + newt1_l * ir_l)
    return {
        "local_entries_per_prime": local_entries,
        "global_entries_per_prime": global_entries,
        "subtree_scratch_entries_per_prime": sub_buf,
        "twid_ram_entries_per_prime": ram_entries,
        "twid_ram_bytes_per_node": kp * ram_entries * 32,
        "ir_twid_cold": ir_cold,
        "ir_twid_tree_online": ir_tree,
        "ir_twid_newt_online": ir_newt,
        "ir_twid_total": ir_cold + ir_tree + ir_newt,
    }


# =========================================
# 5. Exact Arbitrary-Precision Integer Per-Node (< 2^48 B) & Total 6-Phase RAM
# =========================================
def compute_ram_schedule_exact(
    d: int, M_pos: int, M_neg: int, B: int, prof: HammingH6ShoupR8Profile, D_eff: int = 0
) -> Dict[str, int]:
    P = 1 << prof.hypercube_dim
    va_limit = 1 << prof.va_limit_bits
    if B % P != 0:
        raise ValueError("B must be divisible by P")
    if D_eff <= 0:
        D_eff = HEADLINE_L * d
    B_loc = B // P
    S1_loc = (prof.os_mult - 1) * B_loc
    ring_loc = prof.os_mult * B_loc
    m_pad = ceil_div(M_pos, P) + ceil_div(M_neg, P)
    cap_node = ceil_div(102 * m_pad, 100)
    cap_edge = ceil_div(105 * m_pad, 100 * prof.hamming_R)
    baby_node_entries = 1 << HEADLINE_BSGS_MBABY_LOG2  # 2^36 entries resident on Node 0 during Phase 6 only

    # Resident per-node fixed allocations (disjoint 6-buffer twiddle layout, zero phase aliasing):
    #   - 7 primes x (twid_local[1..31] + twid_global[B,2B,4B,8B] + twid_subtree_scratch) x 32B (22.818 TiB)
    #   - 6 * 255 = 1,530 H(6, 256) edge 64 KiB shared-RAM double-buffered windows (95.625 MiB)
    #   - 32 MiB: 5 Fixed-Base Win8 tables (22.5 MiB) + code + 2 KiB routing histogram + 512 KiB radix histogram + stack
    twid_sched = compute_twiddle_schedule_exact(D_eff, B, prof)
    twid_entries_per_prime = twid_sched["twid_ram_entries_per_prime"]
    twid_local = twid_sched["twid_ram_bytes_per_node"]
    edges_local = prof.hamming_s * (prof.hamming_R - 1) * prof.edge_ring_bytes
    fixed_local = twid_local + edges_local + (32 << 20)

    list_node = m_pad * prof.rec_bytes
    cap_node_bytes = cap_node * prof.rec_bytes
    send_pool_bytes = (prof.hamming_R - 1) * cap_edge * prof.rec_bytes
    cand_buf_bytes = HEADLINE_VERIFY_CAP * 32  # 128 MiB/node candidate buffer cap
    bsgs_node0_bytes = 2 * baby_node_entries * prof.gt_rec_bytes  # 2 * 2^36 * 608B = 83.56 TB double-buf on Node 0

    # Phase 1: Cold-start setup, pairings, Win8 tables, and global/local twiddle build (no global BSGS table)
    p1_node = fixed_local

    # Phase 2: Single Subproduct tree DFS (no retained list yet)
    tree_node = 6 * B_loc * prof.fp_bytes + (64 + 32 + 2 * prof.k_primes * 16) * B_loc
    p2_node = tree_node + fixed_local

    # Phase 3: Single Optimized Newton inversion (cached NTT_B(D) + I_0..I_{c-1} + scratch)
    cache_d_b = prof.k_primes * B_loc * 16
    newt_node = (prof.c_chunks + 2) * S1_loc * prof.fp_bytes + cache_d_b + (3 * 16 + prof.k_primes * 16) * ring_loc
    p3_node = newt_node + fixed_local

    # Phase 4: Single-List Multi-chunk overlap-add streaming + running F_t fold buffer (1 list_node only)
    cache_I_and_R = (prof.c_chunks + 1) * prof.k_primes * ring_loc * 16
    cache_D_and_tail = prof.k_primes * (2 * B_loc) * 16
    stream_node = (3 * B_loc + S1_loc) * prof.fp_bytes + cache_I_and_R + cache_D_and_tail + 3 * ring_loc * 16
    p4_node = list_node + stream_node + fixed_local

    # Phase 5: Single-List 6-stage H(6, 256) lockstep Histogram + Pointer-Scatter routing
    # (cur + next = 2*cap_node_bytes + contiguous outbound send_pool_bytes; RX streams directly into next via 64 KiB edge window)
    p5_node = 2 * cap_node_bytes + send_pool_bytes + fixed_local

    # Phase 6: Local double-buffered 8-pass radix sort + adjacent-pair self-collision scan, then Node-0 2^36 BSGS
    p6_node = max(2 * cap_node_bytes + cand_buf_bytes, bsgs_node0_bytes + cand_buf_bytes) + fixed_local

    per_node_peak = max(p1_node, p2_node, p3_node, p4_node, p5_node, p6_node)
    if not (per_node_peak < va_limit):
        raise ValueError(f"Per-processor peak RAM {per_node_peak} >= 2^48 B")

    return {
        "phase1_tbl_sort": p1_node * P,
        "phase2_tree_dfs": p2_node * P,
        "phase3_newton": p3_node * P,
        "phase4_streaming": p4_node * P,
        "phase5_list_sort": p5_node * P,
        "phase6_verify": p6_node * P,
        "peak_bytes": per_node_peak * P,
        "per_node_phase1": p1_node,
        "per_node_phase2": p2_node,
        "per_node_phase3": p3_node,
        "per_node_phase4": p4_node,
        "per_node_phase5": p5_node,
        "per_node_phase6": p6_node,
        "per_node_peak_bytes": per_node_peak,
        "per_node_fits_48bit_va": int(per_node_peak < va_limit),
        "twid_entries_per_prime": twid_entries_per_prime,
        "edges_local_bytes": edges_local,
    }


# =========================================
# 6. Complete bls12-381-g1-ecdlp H(6, 256) Ledger Evaluator
# =========================================
def evaluate_headline(
    d: int = HEADLINE_D,
    M_pos: int = HEADLINE_M_POS,
    M_neg: int = HEADLINE_M_NEG,
    L: int = HEADLINE_L,
    prof: HammingH6ShoupR8Profile = PROF_H6,
    n_aux: int = SCORING_N,
) -> Dict:
    M = M_pos + M_neg
    if M >= (1 << 88):
        raise ValueError("M must fit in 88-bit unsigned biased index inside 32B record")
    crt = verify_crt7_primes()
    div_info = verify_r_minus_1_and_headline()
    prob = certify_exploratory_l1_probability(
        d, M, L=L, s_dim=prof.hamming_s, R_ary=prof.hamming_R, verify_cap=HEADLINE_VERIFY_CAP, M_pos=M_pos, M_neg=M_neg
    )

    P = 1 << prof.hypercube_dim
    dim = prof.hypercube_dim
    s_dim = prof.hamming_s
    R_ary = prof.hamming_R
    D_eff = L * d
    B = ceil_pow2(D_eff + 2)
    ring_len = prof.os_mult * B
    if ring_len > (1 << prof.two_adicity):
        raise ValueError("ring_len exceeds direct 1D 2^85 two-adicity")
    crt_need = 2 * B * (BLS_P - 1) * (BLS_P - 1)
    if crt_need >= crt["prod"]:
        raise ValueError("CRT7 capacity exceeded")
    crt_need_bits = math.log2(crt_need)
    crt_headroom_bits = crt["capacity_bits"] - crt_need_bits

    # 1. Single-List Orbit leaves (100% node-local, Fixed-Base Win8 + Algebraic Trace-Newton)
    n_orb_tot = D_eff // 12
    w_scale = 12 * prof.ir_fp_mul
    ir_leaves = n_orb_tot * (
        2 * prof.ir_gt_exp
        + (prof.ir_orbit_leaf + w_scale)
        + 2 * prof.ir_scalar_mul_r
    )

    # 2. Single Subproduct tree (341-leaf super-leaves + localized H(6, 256) BPC)
    c_tree, r_tree = subproduct_tree_cost_exact(D_eff, B, prof)

    # 3. Single Optimized Newton inversion mod X^B + B->2B->4B->7B + length-B cyclic wraps to I_0..I_5
    c_newt, r_newt = newton_inv_and_extend_cost(D_eff, B, prof)

    # 4. Single-List Multi-Chunk Overlap-Add 1D Streaming (os=8, c=6, 6+6 outer blocks) + length-B cyclic wrap
    c_ser, r_ser, K_outer_pos, K_outer_neg, K_inner_pos, K_inner_neg = series_expansion_cost(D_eff, M_pos, M_neg, prof)

    # 5. Phase 5 & 6: Single-List 2-stage 8-wise P167_Proth hash + 6-stage H(6, 256) Histogram/Pointer-Scatter
    #    + 8-pass local 16-bit LSD radix sort + linear local equal-key self-collision scan + gather C_tot to Node 0
    m_pad = ceil_div(M_pos, P) + ceil_div(M_neg, P)
    cap_node = ceil_div(102 * m_pad, 100)
    cap_edge = ceil_div(105 * m_pad, 100 * R_ary)
    M_pad_tot = m_pad * P
    n_bitonic_stages = 0  # Eliminated: per-candidate BSGS runs 100% locally on Node 0!
    ir_hash_pack = M_pad_tot * (prof.ir_hash_p167 + prof.ir_pack_rec32)
    ir_radix_route = P * s_dim * (
        cap_node * prof.ir_part_32b
        + (R_ary - 1) * cap_edge * prof.ir_hop_32b
        + R_ary * 8
    )
    ir_local_sort_merge = (
        P * cap_node * (prof.radix_passes_rem * prof.ir_radix32_local + prof.ir_merge_scan32)
        + P * HEADLINE_VERIFY_CAP * prof.ir_merge_scan32
        + P * s_dim * (R_ary - 1) * prof.ir_hop_barrier
        + s_dim * HEADLINE_VERIFY_CAP * prof.ir_hop_32b
    )
    ir_sort = ir_hash_pack + ir_radix_route + ir_local_sort_merge

    # 6. No Phase-1 global BSGS baby table (per-candidate recovery runs locally on Node 0 in Phase 6)
    m_baby = 1 << HEADLINE_BSGS_MBABY_LOG2
    n_orb = d // 12
    m_giant = ceil_div(n_orb, m_baby)
    baby_pad = m_baby
    ir_verify_tbl = 0

    # 7. Per-candidate Node-0 Frobenius-Canonicalized BSGS recovery (worst-case verify_cap = 2^22 pairs (j < i)):
    #    Check U==1, V==1, U*V==1 (h=-1), then solve U = V^h via local 2^36 baby table (288-pass LSD radix sort)
    #    + m_giant giant steps + 37-probe local binary search + 12 Frobenius conjugate checks + scalar recovery.
    local_bsearch_probes = m_baby.bit_length()
    ir_baby_step = (
        prof.ir_gt_exp_var
        + 11 * prof.ir_frob
        + 11 * prof.ir_bsearch_608b
        + prof.ir_tbl_rec_build
        + prof.radix_passes_gt * prof.ir_radix608_local
    )
    ir_giant_step = (
        prof.ir_gt_exp_var
        + 11 * prof.ir_frob
        + 11 * prof.ir_bsearch_608b
        + local_bsearch_probes * prof.ir_bsearch_608b
    )
    ir_verify_cands = HEADLINE_VERIFY_CAP * (
        2 * prof.ir_gt_exp
        + 4 * prof.ir_gt_mul
        + m_baby * ir_baby_step
        + m_giant * ir_giant_step
        + 12 * (prof.ir_gt_exp_var + prof.ir_bsearch_608b)
        + prof.ir_scalar_inv_r
        + 8 * prof.ir_scalar_mul_r
    )

    # 8. Explicit global barriers + setup broadcast + full disjoint cold-start & online per-regime twiddle schedule + 5 Win8 tables/node
    twid_sched = compute_twiddle_schedule_exact(D_eff, B, prof)
    c_tree += twid_sched["ir_twid_tree_online"]
    c_newt += twid_sched["ir_twid_newt_online"]
    ram = compute_ram_schedule_exact(d, M_pos, M_neg, B, prof, D_eff=D_eff)
    ir_coord = (
        prof.n_global_barriers * P * s_dim * prof.ir_hop_barrier
        + P * s_dim * 1024 * prof.ir_hop_barrier
        + twid_sched["ir_twid_cold"]
        + P * prof.ir_win8_tbl_node
    )

    # 9. Setup on Node 0 + streaming O(1)-RAM UTF-8 JSON scan of A[0..n-1]
    if not (isinstance(n_aux, int) and not isinstance(n_aux, bool) and 1 <= n_aux < BLS_R):
        raise ValueError("n_aux must satisfy 1 <= n_aux < r")
    ir_stream_scan = IR_STREAM_A_ENTRY * n_aux
    ir_setup_final = prof.ir_setup_val_final + ir_stream_scan

    ir_route = r_tree + r_newt + r_ser
    core_ir_without_stream = (
        ir_leaves + c_tree + c_newt + c_ser + ir_route
        + ir_sort + ir_verify_tbl + ir_verify_cands + ir_coord + prof.ir_setup_val_final
    )
    total_ir = core_ir_without_stream + ir_stream_scan

    # Exact integer claim check: total_ir / 2000 <= 2^(4569/50) <=> total_ir^50 <= 2000^50 * 2^4569
    within_claim_exact = (total_ir ** 50) <= (C_REF ** 50) * (1 << 4569)

    preproc_ir = ir_verify_tbl + ir_coord + ir_setup_final
    ram_log2_ub = log2_upper_frac(ram["peak_bytes"], 1, prec_bits=40)
    preproc_log2_ub = log2_upper_frac(preproc_ir, C_REF, prec_bits=40)
    per_node_log2_ub = log2_upper_frac(ram["per_node_peak_bytes"], 1, prec_bits=40)

    ram_ceil6_num = (ram_log2_ub.numerator * 1000000 + ram_log2_ub.denominator - 1) // ram_log2_ub.denominator
    preproc_ceil6_num = (preproc_log2_ub.numerator * 1000000 + preproc_log2_ub.denominator - 1) // preproc_log2_ub.denominator
    per_node_ceil6_num = (per_node_log2_ub.numerator * 1000000 + per_node_log2_ub.denominator - 1) // per_node_log2_ub.denominator

    log2_ir = math.log2(total_ir)
    score_track = math.log2(total_ir / float(C_REF))
    preproc_log2_ceil6 = preproc_ceil6_num / 1000000.0
    ram_log2_ceil6 = ram_ceil6_num / 1000000.0
    per_node_ram_log2_ceil6 = per_node_ceil6_num / 1000000.0

    # Strict upward-rounded exact rational certificates against literal declared manifest constants
    ram_within_claim_exact = (
        ram_log2_ub <= Fraction(ram_ceil6_num, 1000000) <= Fraction(DECLARED_RAM_CEIL6_NUM, 1000000)
        and per_node_log2_ub <= Fraction(per_node_ceil6_num, 1000000) <= Fraction(DECLARED_NODE_RAM_CEIL6_NUM, 1000000)
        and ram["per_node_peak_bytes"] < (1 << prof.va_limit_bits)
    )
    preproc_within_claim_exact = (
        preproc_log2_ub <= Fraction(preproc_ceil6_num, 1000000) <= Fraction(DECLARED_PREPROC_CEIL6_NUM, 1000000)
    )

    return {
        "track_id": TRACK_ID,
        "c_ref": C_REF,
        "scoring_n": n_aux,
        "ir_stream_scan_per_entry": IR_STREAM_A_ENTRY,
        "ir_stream_scan_str": str(ir_stream_scan),
        "core_ir_without_stream_str": str(core_ir_without_stream),
        "d": d,
        "d_log2": div_info["d_log2"],
        "M": M,
        "M_log2": round(math.log2(M), 6),
        "L": L,
        "D_eff": D_eff,
        "D_eff_log2": round(math.log2(D_eff), 6),
        "B": B,
        "B_log2": B.bit_length() - 1,
        "os_mult": prof.os_mult,
        "c_chunks": prof.c_chunks,
        "super_leaf_leaves": prof.super_leaf_leaves,
        "K_pos": K_outer_pos,
        "K_neg": K_outer_neg,
        "K_per_list": K_outer_pos + K_outer_neg,
        "K_inner_per_list": K_inner_pos + K_inner_neg,
        "verify_cap": HEADLINE_VERIFY_CAP,
        "bsgs_m_baby_log2": HEADLINE_BSGS_MBABY_LOG2,
        "bsgs_m_giant": m_giant,
        "sampler_r_max": SAMPLER_R_MAX,
        "n_processors_log2": dim,
        "hamming_s": s_dim,
        "hamming_R": R_ary,
        "va_limit_bits": prof.va_limit_bits,
        "n_bitonic_stages": n_bitonic_stages,
        "n_radix_route_stages": s_dim,
        "radix_cap_node": cap_node,
        "radix_cap_edge": cap_edge,
        "m_pad": m_pad,
        "baby_pad": baby_pad,
        "hash_k_wise": HASH_K_WISE,
        "trunc_key_bits": TRUNC_KEY_BITS,
        "crt_capacity_bits": round(crt["capacity_bits"], 6),
        "crt_need_bits_ceil6": math.ceil(crt_need_bits * 1000000) / 1000000.0,
        "crt_headroom_bits_floor6": math.floor(crt_headroom_bits * 1000000) / 1000000.0,
        "max_mont_inter_bits": crt["max_mont_inter_bits"],
        "max_shoup_r_over_q_ub": crt["max_shoup_r_over_q_ub"],
        "max_red6_r_over_q_ub": crt["max_red6_r_over_q_ub"],
        "eligible_divisors_12": div_info["eligible_divisors_12"],
        "omega_d_hex": div_info["omega_d_hex"],
        "probability": prob,
        "total_ir_str": str(total_ir),
        "log2_ir_float": round(log2_ir, 6),
        "time_log2_float": round(score_track, 6),
        "claimed_time_log2": CLAIM_SCORE,
        "reserve_bits_float": round(CLAIM_SCORE - score_track, 6),
        "within_claim_exact": within_claim_exact,
        "per_node_fits_48bit_va": bool(ram["per_node_fits_48bit_va"]),
        "ram_preproc_within_claim_exact": ram_within_claim_exact and preproc_within_claim_exact,
        "preprocessing_log2_ceil6": preproc_log2_ceil6,
        "memory_log2_bytes_ceil6": ram_log2_ceil6,
        "per_node_peak_bytes_str": str(ram["per_node_peak_bytes"]),
        "per_node_peak_log2_ceil6": per_node_ram_log2_ceil6,
        "nonuniform_advice_log2_bytes": 0.0,
        "ram_peak_bytes_str": str(ram["peak_bytes"]),
        "ram_phases_log2_ceil4": {
            k: math.ceil(math.log2(v) * 10000) / 10000.0
            for k, v in ram.items()
            if k.startswith("phase") or k == "peak_bytes"
        },
        "per_node_phases_log2_ceil4": {
            k: math.ceil(math.log2(v) * 10000) / 10000.0
            for k, v in ram.items()
            if k.startswith("per_node_phase") or k == "per_node_peak_bytes"
        },
        "twiddle_schedule": {
            "local_entries_per_prime": twid_sched["local_entries_per_prime"],
            "global_entries_per_prime": twid_sched["global_entries_per_prime"],
            "subtree_scratch_entries_per_prime": twid_sched["subtree_scratch_entries_per_prime"],
            "twid_ram_bytes_per_node_str": str(twid_sched["twid_ram_bytes_per_node"]),
            "ir_twid_cold_str": str(twid_sched["ir_twid_cold"]),
            "ir_twid_tree_online_str": str(twid_sched["ir_twid_tree_online"]),
            "ir_twid_newt_online_str": str(twid_sched["ir_twid_newt_online"]),
            "ir_twid_total_str": str(twid_sched["ir_twid_total"]),
            "ir_twid_total_pct": round(100.0 * twid_sched["ir_twid_total"] / total_ir, 3),
        },
        "breakdown_log2_ir": {
            "leaves_orbit": round(math.log2(ir_leaves), 4),
            "subprod_tree": round(math.log2(c_tree), 4),
            "newton_inv": round(math.log2(c_newt), 4),
            "series_exp": round(math.log2(c_ser), 4),
            "hcube_ntt_route": round(math.log2(ir_route), 4),
            "radix_bucket_sort_merge": round(math.log2(ir_sort), 4),
            "verify_tbl": 0.0,
            "coord_barriers_twid": round(math.log2(ir_coord), 4),
            "verify_cands": round(math.log2(ir_verify_cands), 4),
            "setup_final": round(math.log2(ir_setup_final), 4),
        },
        "breakdown_pct": {
            "leaves_orbit": round(100.0 * ir_leaves / total_ir, 3),
            "subprod_tree": round(100.0 * c_tree / total_ir, 3),
            "newton_inv": round(100.0 * c_newt / total_ir, 3),
            "series_exp": round(100.0 * c_ser / total_ir, 3),
            "hcube_ntt_route": round(100.0 * ir_route / total_ir, 3),
            "radix_bucket_sort_merge": round(100.0 * ir_sort / total_ir, 3),
            "verify_tbl": round(100.0 * ir_verify_tbl / total_ir, 3),
            "coord_barriers_twid": round(100.0 * ir_coord / total_ir, 3),
            "verify_cands": round(100.0 * ir_verify_cands / total_ir, 3),
            "setup_final": round(100.0 * ir_setup_final / total_ir, 3),
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(evaluate_headline(), indent=2))
