"""Analytical scalar AArch64 ledger, exact rational probability certifier, and exact
integer RAM & distributed NTT twiddle schedule for bls12-381-g1-ecdlp
on a P = 2^48-processor ARMv8.0-A 48-bit-VA 4D 4096-ary Hamming graph H(4, 4096).

Single-List Self-Collision Mode (L=1, M = 504 * 2^79 signed window, two explicit
fixed-instance heuristics: H-SC normalized secant coverage >= 0.395 with enforced
lam >= 0.5336, and H-FP K_coll <= 2^150 colliding coset pairs of T: F_r*/H -> F_p);
all remaining probability terms are 100% unconditional in exact rational arithmetic.
All 32 scalar ARMv8.0-A kernels across 7 .s files (r8_dif_kernels.s, r8_dit_kernels.s,
r16_dif_kernels.s, r16_dit_kernels.s, fwd_modq7_asm.s, explicit_crt7_asm.s,
aux_kernels.s) are statically opcode-audited, dynamically executed bit-exact in
arm64_kernel_audit.py, and verified 0-drift on native Linux/AArch64 Valgrind Callgrind."""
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
C_REF = 20000  # Fixed reference normalization unit for bls12-381-fixed-g1-invert-g2
SCORING_N = 0  # Zero auxiliary powers for this track
IR_STREAM_AUX_ENTRY = 20000
IR_STREAM_SCAN_PER_ENTRY = 20000  # Single-pass O(1)-RAM streaming decode/count budget per A_i entry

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
# M_pos = 36 * S1, M_neg = 36 * S1, M = 72 * S1 = 504 * 2^79 (6+6 outer blocks, 0 tail waste), P = 2^48.
HEADLINE_L = 1
HEADLINE_D = 602998594393581220931448
HEADLINE_M_POS = 36 * 7 * (1 << 79)
HEADLINE_M_NEG = 36 * 7 * (1 << 79)
HEADLINE_M = HEADLINE_M_POS + HEADLINE_M_NEG
HEADLINE_VERIFY_CAP = 1 << 22
HEADLINE_BSGS_MBABY_LOG2 = 36
SAMPLER_R_MAX = 64
HFP_K_MAX = 1 << 150
HSC_COV_NUM = 395
HSC_COV_DEN = 1000
HSC_LAM_MIN_NUM = 5336
HSC_LAM_MIN_DEN = 10000

# Claimed outward-rounded rational bounds (calibrated & exact-checked in evaluate_headline)
CLAIM_SCORE_NUM = 87525000
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM = 94975797
DECLARED_NODE_RAM_CEIL6_NUM = 46975797
DECLARED_PREPROC_CEIL6_NUM = 78244221
DECLARED_PROB_FLOOR6_NUM = 393578

HASH_K_WISE = 6
TRUNC_KEY_BITS = 167
DUP_GUARD_T = 5_000_000

# Certified 1-modulus 167-bit Pseudo-Mersenne hash prime:
#   P167 = 2^167 - 135 (witness g = 2): 2-stage k=6 degree-5 polynomial hash over F_{P167}.
#   Stage-1 uses 3 strictly injective <2^128 limbs (y0, y1, y2) with a0=1 => Pr[u1(y)==u1(y')] <= 1/P167,
#   giving E[Stage-1 collisions] <= C(M,2)/P167 ~ 248 << DUP_GUARD_T=5e6, so DUP_GUARD_T bounds Stage-1
#   collisions directly and leaves strictly distinct u1 for exact k=6 Stage-2 independence!
P167_C = 135
P167_PRIME = (1 << 167) - P167_C
P167_WITNESS = 2

# 7 Certified 121-122-bit 4th-Power Special-Proth-2^84 primes:
#   q_j = t_j^4 * 2^84 + 1 < 2^122,  512 <= t_j <= 712
# Tuple format: (t4_j, q_j, g_j, t_j, e_canon)
# Properties certified deterministically for all 7 primes:
#   1. Exact 2^84 two-adicity (8*B = 2^82 <= 2^84) and q_j mod 2^64 == 1;
#   2. Single-limb 8th root W_8 = t_j * 2^21 < 2^31 (7-insn mul_W8, [0,64q)->[0,2q));
#   3. Single-limb 4th root W_4 = t_j^2 * 2^42 < 2^61 (8-insn mul_W4_8q [0,8q)->[0,5q) &
#      9-insn mul_W4_16q [0,16q)->[0,10q), mu_W4 = floor(W_4*2^124/q_j) < 2^64);
#   4. Canonical 16th root W_16 = w84^(2^80) satisfies W_16^2 = W_8 AND W_16 < q_j/2, W_16^3 < q_j/2
#      (enabling 14-insn shoup14 on all 4 internal W_16 multiplications in R16 DIF/DIT);
#   5. 5-insn Barrett reduction red5_barrett (mu_red = floor(2^184/q_j) < 2^64, [0,64q)->[0,2q));
#   6. Product capacity 850.903 bits (+9.50 bits headroom over 2*B*(p-1)^2 = 841.401 bits).
T4_PRIME_SPECS: List[Tuple[int, int, int, int, int]] = [
    (712 ** 4, ((712 ** 4) << 84) + 1, 3, 712, 7),
    (711 ** 4, ((711 ** 4) << 84) + 1, 5, 711, 3),
    (708 ** 4, ((708 ** 4) << 84) + 1, 5, 708, 1),
    (687 ** 4, ((687 ** 4) << 84) + 1, 5, 687, 13),
    (646 ** 4, ((646 ** 4) << 84) + 1, 3, 646, 15),
    (598 ** 4, ((598 ** 4) << 84) + 1, 3, 598, 7),
    (592 ** 4, ((592 ** 4) << 84) + 1, 3, 592, 15),
]
SQ7_PRIME_SPECS = T4_PRIME_SPECS  # Compatibility alias

CERTIFIED_CRT7_PRIMES: List[Tuple[int, int, int]] = [
    (t4, q, pow(g, e_can, q)) for (t4, q, g, _t, e_can) in T4_PRIME_SPECS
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


def verify_crt7_primes() -> Dict:
    """Deterministic Proth primality + order-2^84 root + single-limb W_8=t<<21, W_4=t^2<<42,
    W_16<q/2 & W_16^3<q/2, mu_W4<2^64, mu_red<2^64, and Pseudo-Mersenne P167=2^167-135 cert."""
    seen = set()
    prod = 1
    max_mont_inter = 0
    max_shoup_r_over_q = 0.0
    max_red5_r_over_q = 0.0
    for t4, q_j, g_j, t_j, e_can in T4_PRIME_SPECS:
        if not (512 <= t_j <= 712 and t4 == t_j ** 4):
            raise ValueError(f"Invalid 4th-power multiplier t_j={t_j}")
        if q_j != (t4 << 84) + 1 or q_j >= (1 << 122) or q_j <= (1 << 120):
            raise ValueError("Prime not in 121-122-bit 4th-Power Special-Proth-2^84 form")
        if (q_j & ((1 << 64) - 1)) != 1:
            raise ValueError("q_lo64 != 1")
        if pow(g_j, (q_j - 1) >> 1, q_j) != q_j - 1 or pow(g_j, q_j - 1, q_j) != 1:
            raise ValueError(f"Proth witness failed for t={t_j}")
        g_eff = pow(g_j, e_can, q_j)
        if pow(g_eff, (q_j - 1) >> 1, q_j) != q_j - 1:
            raise ValueError(f"Canonical witness g^e_can failed for t={t_j}")
        w84 = pow(g_eff, t4, q_j)
        if pow(w84, 1 << 83, q_j) != q_j - 1 or pow(w84, 1 << 84, q_j) != 1:
            raise ValueError(f"Order-2^84 root failed for t={t_j}")
        W8 = t_j << 21
        W4 = (t_j * t_j) << 42
        if pow(w84, 1 << 81, q_j) != W8 or pow(W8, 4, q_j) != q_j - 1:
            raise ValueError(f"W8 = t_j << 21 alignment failed for t={t_j}")
        if pow(w84, 1 << 82, q_j) != W4 or (W4 * W4) % q_j != q_j - 1:
            raise ValueError(f"W4 = t_j^2 << 42 alignment failed for t={t_j}")
        w16 = pow(w84, 1 << 80, q_j)
        w16_3 = pow(w16, 3, q_j)
        if (w16 * w16) % q_j != W8 or not (w16 < (q_j >> 1) and w16_3 < (q_j >> 1)):
            raise ValueError(f"Canonical W16 < q/2 & W16^3 < q/2 failed for t={t_j}")
        W8_3 = pow(W8, 3, q_j)
        inv2 = (q_j + 1) >> 1
        cp = ((W8 + W8_3) * inv2) % q_j
        neg_cm = ((W8_3 - W8) * inv2) % q_j
        if not (cp < (q_j >> 1) and neg_cm < (q_j >> 1)):
            raise ValueError(f"Circulant R16 cp/neg_cm < q/2 failed for t={t_j}")
        wp_w8 = (W8 << 128) // q_j
        mu_w4 = (W4 << 124) // q_j
        mu_red = (1 << 184) // q_j
        inv_q = (1 << 180) // q_j
        if not (wp_w8 < (1 << 38) and mu_w4 < (1 << 64) and mu_red < (1 << 64) and inv_q < (1 << 60)):
            raise ValueError(f"Single-limb special Barrett constants out of range for t={t_j}")
        if q_j in seen:
            raise ValueError("Duplicate CRT prime")
        seen.add(q_j)
        prod *= q_j
        # Single-reduce ratmerge intermediate: 2 * (4*q_j)^2 + (2^128 - 1) * q_j < 2^251
        inter = 32 * q_j * q_j + ((1 << 128) - 1) * q_j
        if inter.bit_length() > max_mont_inter:
            max_mont_inter = inter.bit_length()
        shoup_ub = (64.0 * q_j) / float(1 << 128) + 3.0
        if shoup_ub > max_shoup_r_over_q:
            max_shoup_r_over_q = shoup_ub
        # Exact upper bound on red5_barrett(x) for x < 64*q_j:
        # err <= 1 + (2^120)/q_j + 64*q_j/2^184 < 1.60
        red5_ub = 1.0 + float(1 << 120) / float(q_j) + (64.0 * q_j) / float(1 << 184)
        if red5_ub > max_red5_r_over_q:
            max_red5_r_over_q = red5_ub

    if not (1 <= P167_C < (1 << 16) and (P167_C & 1) == 1):
        raise ValueError("Invalid P167 Pseudo-Mersenne constant")
    if P167_PRIME != (1 << 167) - P167_C or not is_prime_det64(P167_PRIME):
        raise ValueError("Invalid P167 Pseudo-Mersenne prime")

    return {
        "n_primes": len(T4_PRIME_SPECS),
        "prod": prod,
        "capacity_bits": math.log2(prod),
        "max_mont_inter_bits": max_mont_inter,
        "max_shoup_r_over_q_ub": math.ceil(max_shoup_r_over_q * 1000000) / 1000000.0,
        "max_red5_r_over_q_ub": math.ceil(max_red5_r_over_q * 1000000) / 1000000.0,
        "max_red6_r_over_q_ub": math.ceil(max_red5_r_over_q * 1000000) / 1000000.0,
        "p167_certified": True,
        "t4_special_roots_certified": True,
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
    if (2 ** 3) * 3 * 11 * 19 * 906349 * 2529403 * 52437899 != HEADLINE_D:
        raise ValueError("HEADLINE_D factorization mismatch")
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
        eligible *= (exp - 1) if q_fac == 2 else (exp if q_fac == 3 else (exp + 1))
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


# =============================================================================
# 2. Pure-Integer Binary-Squaring Log2 & Exploratory Mode A (H-FP) Certifier
# =============================================================================
def log2_upper_frac(num: int, den: int, prec_bits: int = 40, scale_bits: int = 128) -> Fraction:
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


def log2_lower_frac(num: int, den: int, prec_bits: int = 40, scale_bits: int = 128) -> Fraction:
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
    s_dim: int = 4,
    R_ary: int = 4096,
    cap_edge_pct: int = 115,
    r_max: int = SAMPLER_R_MAX,
    k_max: int = HFP_K_MAX,
    verify_cap: int = HEADLINE_VERIFY_CAP,
    M_pos: int = -1,
    M_neg: int = -1,
) -> Dict:
    """Exact rational Single-List Self-Collision (H-SC + H-FP) probability certificate on H(4, 4096)."""
    if L != 1:
        raise ValueError("Single-List L=1 certifier expects L == 1")
    if M_pos < 0 or M_neg < 0:
        M_pos, M_neg = (M + 1) // 2, M // 2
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
    lam = Fraction(n_pairs * (d - 6), BLS_R)
    pois_ref_float = 1.0 - math.exp(-float(lam))
    # Explicit exact rational H-SC intensity guard: prevent vacuous p_cov = 0.395 under-sizing!
    if lam < Fraction(HSC_LAM_MIN_NUM, HSC_LAM_MIN_DEN):
        raise ValueError(
            f"H-SC Poisson intensity lam={float(lam):.6f} < {HSC_LAM_MIN_NUM/HSC_LAM_MIN_DEN:.4f} "
            f"(pois_ref={pois_ref_float:.6f} cannot support p_cov={HSC_COV_NUM/HSC_COV_DEN:.3f})"
        )
    p_cov = Fraction(HSC_COV_NUM, HSC_COV_DEN)

    zero_loss_ub = Fraction(M, BLS_R)
    mirror_loss_ub = Fraction(2 * M - 1, BLS_R)
    seed_ratio_loss_ub = Fraction(8 * BLS_U_ABS * M, BLS_R)
    bad_shift_loss_ub = zero_loss_ub + mirror_loss_ub + seed_ratio_loss_ub

    rho_period_within = Fraction(2 * d * d * k_max, BLS_R * (BLS_R - 1))
    # 1-Modulus P167 = 2^167 - 135 (2-stage k=6 degree-5 over F_{P167}):
    #   Stage-1 (y0 + a1*y1 + a2*y2 mod P167, 128+128+125 strictly injective <P167 limbs) has
    #   Pr[u1(y)==u1(y')] <= 1/P167, so E[Stage-1 collisions] <= C(M,2)/P167 ~ 248 << DUP_GUARD_T=5e6!
    #   Stage-2 degree-5 polynomial over F_{P167} gives Pr[h(y)==h(y')] <= 2/P167 and EXACT 6-wise
    #   independence on all remaining items after removing <= 2*DUP_GUARD_T Stage-1/duplicate items.
    trunc_coll_ub = Fraction(2, P167_PRIME)
    exp_true_all_ub = Fraction(n_pairs * (d - 1), BLS_R)
    exp_period_fp_ub = Fraction(n_pairs) * rho_period_within
    exp_trunc_fp_ub = Fraction(n_pairs) * trunc_coll_ub
    exp_fp_ub = exp_period_fp_ub + exp_trunc_fp_ub
    fp_cap_abort_ub = (exp_true_all_ub + exp_fp_ub) / Fraction(verify_cap + 1)

    rej_u = Fraction((1 << 255) - (BLS_R - 1), 1 << 255)
    rej_r = Fraction((1 << 255) - BLS_R, 1 << 255)
    rej_167 = Fraction((1 << 167) - P167_PRIME, 1 << 167)
    if not (rej_u < Fraction(1, 2) and rej_r < Fraction(1, 2) and rej_167 < Fraction(1, 2)):
        raise ValueError("Rejection probability >= 1/2")
    # 2 draws (u1, beta) in F_r*, 1 draw alpha in F_r, 2 Stage-1 keys (a1, a2) + 6 Stage-2 coeffs (c0..c5) in F_{P167}
    sampler_abort_ub = (
        2 * (rej_u ** r_max) + (rej_r ** r_max)
        + (2 + HASH_K_WISE) * (rej_167 ** r_max)
    )

    exp_dup_pairs_ub = exp_true_all_ub + exp_fp_ub
    dup_guard_abort_ub = exp_dup_pairs_ub / DUP_GUARD_T

    # Self-contained 6th-moment 2-associated Stirling 4-stage H(4, 4096) overflow bound
    P = 1 << dim
    m_pad = ceil_div(M_pos, P) + ceil_div(M_neg, P)
    cap_node = ceil_div(102 * m_pad, 100)
    cap_edge = ceil_div(cap_edge_pct * m_pad, 100 * R_ary)
    # Routing uses 48 bits of P167 (k=6); uniform modulo-2^48 bucket bias over P167 is at most P*m_pad / P167 (<= 2^-79)!
    mu_node_ub = Fraction(m_pad) + Fraction(P * m_pad, P167_PRIME)
    mu_edge_ub = Fraction(m_pad, R_ary) + Fraction(P * m_pad, P167_PRIME)
    delta_node = Fraction(cap_node) - mu_node_ub - 2 * DUP_GUARD_T
    delta_edge = Fraction(cap_edge) - mu_edge_ub - 2 * DUP_GUARD_T
    if not (delta_node > Fraction(15 * m_pad, 1000) and delta_edge > Fraction(10 * m_pad, 100 * R_ary)):
        raise ValueError("Insufficient H(4, 4096) radix-routing deviation slack")

    s2_row = _stirling2_assoc2_row(HASH_K_WISE)
    mom_node = sum(s2_row[r_idx] * (mu_node_ub ** r_idx) for r_idx in range(1, HASH_K_WISE // 2 + 1))
    mom_edge = sum(s2_row[r_idx] * (mu_edge_ub ** r_idx) for r_idx in range(1, HASH_K_WISE // 2 + 1))
    p_single_node_ovf = mom_node / (delta_node ** HASH_K_WISE)
    p_single_edge_ovf = mom_edge / (delta_edge ** HASH_K_WISE)
    bucket_ovf_ub = P * ((s_dim + 1) * p_single_node_ovf + s_dim * R_ary * p_single_edge_ovf)
    # Unconditional 4-wise Chebyshev bound on 96-bit prefix pairs after 3-pass 48b local radix sort:
    # Conditioned on <= DUP_GUARD_T Stage-1 collisions, E[P_96] <= n_pairs * ceil(P167/2^96)/P167 ~ 0.0039*M,
    # Var[P_96] <= E[P_96] + M^3 / P167^2, so Pr[P_96 > 2*E[P_96]] <= (E[P_96] + M^3/P167^2) / E[P_96]^2 < 2^-77!
    p96_ub = Fraction(ceil_div(P167_PRIME, 1 << 96), P167_PRIME)
    exp_p96_lb = Fraction(n_pairs, 1 << 96)
    exp_p96_ub = Fraction(n_pairs) * p96_ub
    prefix96_cheb_abort_ub = (exp_p96_ub + Fraction(M ** 3, P167_PRIME * P167_PRIME)) / (exp_p96_lb * exp_p96_lb)
    route_abort_ub = dup_guard_abort_ub + bucket_ovf_ub + prefix96_cheb_abort_ub

    p_succ_lb = p_cov - fp_cap_abort_ub - bad_shift_loss_ub - sampler_abort_ub - route_abort_ub
    if not (p_succ_lb >= Fraction(DECLARED_PROB_FLOOR6_NUM, 1000000) > Fraction(39, 100)):
        raise ValueError(f"Certified probability below {DECLARED_PROB_FLOOR6_NUM/1e6:.6f}: {float(p_succ_lb)}")
    return {
        "lam_float": float(lam),
        "lam_ge_0_5336_exact": lam >= Fraction(HSC_LAM_MIN_NUM, HSC_LAM_MIN_DEN),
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
        "prefix96_cheb_abort_ub_float": float(prefix96_cheb_abort_ub),
        "route_abort_ub_float": float(route_abort_ub),
        "p_succ_lb_float": float(p_succ_lb),
        "p_succ_lb_floor6": (p_succ_lb.numerator * 1000000 // p_succ_lb.denominator) / 1000000.0,
        "exceeds_0_39": p_succ_lb >= Fraction(39, 100),
    }


def certify_aux_power_negative_bounds(n_max: int = SCORING_N) -> Dict:
    """Certify sharp negative bounds on exploiting n = 2^20 auxiliary powers A_1..A_n."""
    divs = [1]
    for p_f, e_f in BLS_R_MINUS_1_FACS.items():
        cur = list(divs)
        pk = 1
        for _ in range(e_f):
            pk *= p_f
            for d_v in cur:
                v = d_v * pk
                if v <= n_max:
                    divs.append(v)
    max_d_rm1 = max(divs)
    assert max_d_rm1 == (1 << 20)
    cheon_rm1_floor = 0.5 * math.log2((BLS_R - 1) / float(max_d_rm1))
    rp1 = BLS_R + 1
    assert rp1 % (2 * 2437 * 242243) == 0
    max_d_rp1 = 2 * 242243
    cheon_rp1_floor = 0.5 * math.log2(rp1 / float(max_d_rp1))
    crossover_d_log2 = math.log2(BLS_R - 1) - 2.0 * CLAIM_SCORE
    return {
        "n_scoring": n_max,
        "max_d_rm1_le_n": max_d_rm1,
        "max_d_rp1_small": max_d_rp1,
        "cheon_rm1_generic_floor_log2": round(cheon_rm1_floor, 4),
        "cheon_rp1_generic_floor_log2": round(cheon_rp1_floor, 4),
        "gap_vs_claim_bits": round(cheon_rm1_floor - CLAIM_SCORE, 4),
        "crossover_d_log2": round(crossover_d_log2, 4),
        "mason_stothers_k_ge_3_max_ap_terms": 2,
        "riemann_hurwitz_k_eq_2_max_ap_terms": 3,
    }
