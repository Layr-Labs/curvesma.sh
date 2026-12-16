"""Analytical scalar AArch64 ledger, pure-integer probability certifier, and
exact arbitrary-precision integer RAM model for bls12-381-g1-ecdlp (G1 ECDLP
with auxiliary powers A_1..A_n at scoring n = 2^20 = 1,048,576, C = 2,000)
on a literal P = 2^48-processor ARMv8.0-A 48-bit-VA 48D Binary Hypercube.

Exploratory Mode A (single disclosed heuristic H-FP: K_coll <= 2^150 colliding
coset pairs of the fixed single-period map T: F_r*/H -> F_p at BLS12-381 scale where
n = (r-1)/d ~ 2^176.89 and random-map expectation C(n,2)/p ~ 2^-27.91 << 1).
All remaining probability terms (Bonferroni/second-moment witness collision Phi(lam),
zero-denominator loss, bounded exact rejection sampling R_max = 64, 2-stage 8-wise P192
hash collision 2/P192, Markov duplicate-h guard, and 8th-moment 2-associated Stirling
48D radix-bucket overflow bound) are 100% unconditional in exact rational arithmetic.

Constant work function W(n) = W_0 for all integers 1 <= n < r (zero number-theoretic
preconditions on n; accessing only n, T, and A[0] = A_1 = [s]P_0 as explicitly
permitted by tracks/bls12-381-g1-ecdlp/target-profile.json).

Machine model strictly within classical-group-work-v2.json ("Sum all processors' work,
including coordination; elapsed time does not define the score"):
  - P = 2^48 identical standard scalar ARMv8.0-A 64-bit processors indexed u in {0,1}^48.
  - Every processor uses strictly < 2^48 bytes (256 TiB, standard ARMv8.0-A 48-bit user VA):
    ZERO invented instructions, ZERO bank-select, ZERO pointer aliasing; every local
    load/store is a literal native ARMv8.0-A ldr/str.
  - Each hypercube edge (u, u ^ 2^k) (k = 0..47) is a 64 KiB shared-RAM double-buffered
    window (3.0 MiB/processor, included in RAM), executed in synchronous instruction
    lockstep via bulk ldp/stp (2.504 literal insns/word -> 3 Ir/word; isolated 1-word
    barriers & setup broadcast charged at unamortized 25 Ir/word).
  - Direct 1D 7x122-bit Proth-2^85 (q_lo64 == 1) Radix-4 Lazy NTT + 2-Swap 3-Pass BPC
    Half-Hop Routing (half_d = 24 even -> 0 leftover R2 in Passes 2 & 3) + Direct Explicit
    CRT7 (2-step CIOS Montgomery mod BLS_P) + Multi-Chunk Overlap-Add 1D Streaming
    (os=8, c=8, 0-hop residue-domain overlap).
  - Distributed sorting & merge (Phases 5 & 6): 2-stage 8-wise P192 Proth-2^128 hash
    (40B records, dest = K mod 2^48), 48 synchronous fixed-length lockstep radix-bucket
    routing stages (cap_send = ceil(0.51*m_pad), cap_node = ceil(1.01*m_pad)), 8-pass
    100% local 18-bit LSD radix sort on remaining 144 key bits, linear local two-pointer
    merge scan, and 48-stage min-reduction tree.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict, List, Tuple

# =============================================================================
# 1. Production BLS12-381 Constants & Factorization of r - 1
# =============================================================================
BLS_P = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
BLS_R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
BLS_U = -0xd201000000010000
BLS_U_ABS = 0xd201000000010000
C_REF_G1 = 2000  # Fixed BLS12-381 G1 batched incomplete affine addition unit from classical-group-work-v2.json
SCORING_N = 1 << 20  # Scoring powers-sequence length n = 1,048,576 from target-profile.json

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

# Headline Exploratory Mode A (H-FP) operating point (L=1, pure indep4, verify_cap=1, B=2^78, os=8, c=8, dim=48)
HEADLINE_L = 1
HEADLINE_D = 294415511793552601402368  # 2^10 * 3 * 11 * 19 * 10177 * 859267 * 52437899
HEADLINE_M = 312979045188660245138525344
HEADLINE_VERIFY_CAP = 1
SAMPLER_R_MAX = 64  # Bounded exact rejection retries per field sample

CLAIM_SCORE_NUM = 93350000
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN  # 93.350000 (= log2(W(2^20)) upper bound)
HASH_K_WISE = 8        # Degree-7 F_{P192} polynomial hash -> exact 8-wise independence
TRUNC_KEY_BITS = 192   # 192-bit key in F_{P192} (3 words = 24B, dest = K mod 2^48)
DUP_GUARD_T = 10_000_000  # Markov duplicate-pair guard (2*T = 2e7 << 0.001*m_pad)

# Certified 192-bit Proth-2^128 hash prime: P192 = c_192 * 2^128 + 1 < 2^192 (q0=1, q1=0, q2=2^64-63, Proth witness g=3)
P192_C = (1 << 64) - 63
P192_PRIME = (P192_C << 128) + 1
P192_WITNESS = 3

# 7 Certified 122-bit Proth NTT primes: q_j = c_j * 2^85 + 1 < 2^122 (q_lo64 == 1, -q^{-1} mod 2^64 == -1!)
CERTIFIED_CRT7_PRIMES: List[Tuple[int, int, int]] = [
    (137438953469, (137438953469 << 85) + 1, 3),
    (137438953383, (137438953383 << 85) + 1, 5),
    (137438953371, (137438953371 << 85) + 1, 5),
    (137438953265, (137438953265 << 85) + 1, 3),
    (137438953251, (137438953251 << 85) + 1, 5),
    (137438953131, (137438953131 << 85) + 1, 5),
    (137438953089, (137438953089 << 85) + 1, 13),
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
    """Deterministically certify all 7x122-bit Proth primes (q_j = c_j * 2^85 + 1 < 2^122,
    c_j < 2^37 < 2^85 => Proth's theorem proves primality deterministically via g^((q-1)/2) == -1 mod q),
    exact order-2^85 roots, q_lo64 == 1, and zero-overflow 2-limb Montgomery bound (< 2^251 < 2^256)."""
    prod = 1
    seen = set()
    max_mont_bits = 0
    for c, q, g in CERTIFIED_CRT7_PRIMES:
        if not (q == (c << 85) + 1 and q < (1 << 122)):
            raise ValueError("CRT7 Proth prime out of range")
        if (q & ((1 << 64) - 1)) != 1:
            raise ValueError("Proth prime low 64-bit limb != 1")
        if not (c < (1 << 85) and (c & 1) == 1):
            raise ValueError("Proth condition c < 2^85 odd failed")
        if q in seen:
            raise ValueError("Duplicate CRT7 modulus")
        seen.add(q)
        # Deterministic Proth primality certificate: g^((q-1)/2) == q - 1 mod q with c < 2^85 proves q is prime!
        if pow(g, (q - 1) // 2, q) != q - 1:
            raise ValueError("Deterministic Proth primality witness failed")
        w85 = pow(g, c, q)
        if not (pow(w85, 1 << 84, q) == q - 1 and pow(w85, 1 << 85, q) == 1):
            raise ValueError("Order-2^85 root check failed")
        # Worst-case 2-limb lazy Proth Montgomery intermediate for a in [0, 8*q), b in [0, q) AND a, b in [0, 2*q):
        max_inter = max((2 * q - 1) ** 2, (8 * q - 1) * (q - 1)) + ((1 << 128) - 1) * q
        if not (max_inter < (1 << 251) < (1 << 256) and (max_inter >> 128) < 2 * q):
            raise ValueError("2-limb Proth Montgomery overflow bound failed")
        max_mont_bits = max(max_mont_bits, max_inter.bit_length())
        prod *= q
    # Deterministically certify 192-bit Proth-2^128 hash prime P192 = P192_C * 2^128 + 1 < 2^192:
    if not (P192_PRIME == (P192_C << 128) + 1 and P192_PRIME < (1 << 192) and P192_C < (1 << 128) and (P192_C & 1) == 1):
        raise ValueError("P192 Proth structure invalid")
    if pow(P192_WITNESS, (P192_PRIME - 1) // 2, P192_PRIME) != P192_PRIME - 1:
        raise ValueError("P192 deterministic Proth primality witness failed")
    return {
        "n_primes": len(CERTIFIED_CRT7_PRIMES),
        "prod": prod,
        "capacity_bits": math.log2(prod),
        "max_mont_inter_bits": max_mont_bits,
        "p192_certified": True,
    }


def verify_r_minus_1_and_headline() -> Dict:
    r_prod = 1
    for p, e in BLS_R_MINUS_1_FACS.items():
        if not is_prime_det64(p):
            raise ValueError("Non-prime factor in r-1")
        r_prod *= p ** e
    if r_prod != BLS_R - 1:
        raise ValueError("Factorization product != r-1")
    if not (pow(BLS_P % BLS_R, 12, BLS_R) == 1 and pow(BLS_P % BLS_R, 6, BLS_R) != 1 and pow(BLS_P % BLS_R, 4, BLS_R) != 1):
        raise ValueError("ord_r(p) != 12")

    divs = [1]
    for p, e in BLS_R_MINUS_1_FACS.items():
        lo = 2 if p == 2 else (1 if p == 3 else 0)
        pows = [p ** k for k in range(lo, e + 1)]
        divs = [d * pw for d in divs for pw in pows]
    divs.sort()
    if len(divs) != 71424:
        raise ValueError("Divisor count mismatch")

    d = HEADLINE_D
    if not ((BLS_R - 1) % d == 0 and d % 12 == 0):
        raise ValueError("Headline divisor invalid")
    omega_d = pow(7, (BLS_R - 1) // d, BLS_R)
    if pow(omega_d, d, BLS_R) != 1:
        raise ValueError("omega_d^d != 1")
    for q in BLS_R_MINUS_1_FACS:
        if d % q == 0 and pow(omega_d, d // q, BLS_R) == 1:
            raise ValueError("omega_d order < d")
    if pow(BLS_P % BLS_R, d, BLS_R) != 1:
        raise ValueError("p mod r not in H")
    return {
        "eligible_divisors_12": len(divs),
        "d": d,
        "d_log2": round(math.log2(d), 6),
        "omega_d_hex": f"0x{omega_d:064x}",
        "p_mod_r_order": 12,
    }


def ceil_pow2(x: int) -> int:
    return 1 if x <= 1 else (1 << (x - 1).bit_length())


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


# =============================================================================
# 2. Pure-Integer Binary-Squaring log2 & Exploratory Mode A Probability Certifier
# =============================================================================
def log2_upper_frac(num: int, den: int, prec_bits: int = 40, scale_bits: int = 128) -> Fraction:
    """Guaranteed rational upper bound on log2(num / den) using pure integer squaring."""
    if not (num > 0 and den > 0):
        raise ValueError("Positive arguments required")
    k = num.bit_length() - den.bit_length()
    n_s, d_s = (num, den << k) if k >= 0 else (num << (-k), den)
    while n_s < d_s:
        n_s <<= 1
        k -= 1
    while n_s >= (d_s << 1):
        d_s <<= 1
        k += 1
    one = 1 << scale_bits
    two = one << 1
    y_hi = (n_s * one + d_s - 1) // d_s
    frac_int = 0
    for _ in range(prec_bits):
        frac_int <<= 1
        y_hi = (y_hi * y_hi + one - 1) // one
        if y_hi >= two:
            frac_int |= 1
            y_hi = (y_hi + 1) >> 1
    return Fraction(k) + Fraction(frac_int + 1, 1 << prec_bits)


def log2_lower_frac(num: int, den: int, prec_bits: int = 40, scale_bits: int = 128) -> Fraction:
    """Guaranteed rational lower bound on log2(num / den) using pure integer squaring."""
    if not (num > 0 and den > 0):
        raise ValueError("Positive arguments required")
    k = num.bit_length() - den.bit_length()
    n_s, d_s = (num, den << k) if k >= 0 else (num << (-k), den)
    while n_s < d_s:
        n_s <<= 1
        k -= 1
    while n_s >= (d_s << 1):
        d_s <<= 1
        k += 1
    one = 1 << scale_bits
    two = one << 1
    y_lo = (n_s * one) // d_s
    frac_int = 0
    for _ in range(prec_bits):
        frac_int <<= 1
        y_lo = (y_lo * y_lo) // one
        if y_lo >= two:
            frac_int |= 1
            y_lo >>= 1
    return Fraction(k) + Fraction(frac_int, 1 << prec_bits)


def _stirling2_assoc2_row(k: int) -> List[int]:
    """Exact 2-associated Stirling numbers of the second kind S_2(k, r) for r = 0..k//2:
    number of partitions of {1..k} into r subsets each of size >= 2.
    Recurrence: S_2(n, r) = r * S_2(n-1, r) + (n-1) * S_2(n-2, r-1), with S_2(0,0) = 1."""
    dp = [[0] * (k // 2 + 1) for _ in range(k + 1)]
    dp[0][0] = 1
    for n in range(2, k + 1):
        for r in range(1, n // 2 + 1):
            dp[n][r] = r * dp[n - 1][r] + (n - 1) * dp[n - 2][r - 1]
    return dp[k]


K_COLL_HFP_CAP = 1 << 150  # Disclosed Mode A H-FP cap on colliding unordered coset pairs of T: F_r*/H -> F_p


def certify_exploratory_l1_probability(
    d: int,
    M: int,
    L: int = 1,
    dim: int = 48,
    r_max: int = SAMPLER_R_MAX,
) -> Dict:
    """Exact rational probability certifier under Exploratory Mode A (single disclosed heuristic H-FP).
    Let n = (r - 1) / d be the number of nontrivial cosets of H in F_r*, and let K_coll be the exact
    number of unordered colliding coset pairs {C1, C2} of the fixed map Tbar: F_r*/H -> F_p.
    Over independent uniform shifts (alpha, gamma) ~ Unif(F_r^2), each cross-list pair (a_i, b_j) is
    exact uniform on F_r^2, so unconditionally E[FP_period] = M^2 * (2 d^2 K_coll / r^2) <= M^2 * (2 K_coll / n^2).
    Similarly, within each list (over (alpha, beta) uniform on F_r x F_r*), distinct indices have exact
    cross-coset collision probability 2 d^2 K_coll / (r (r - 1)) < 2 K_coll / n^2.
    At BLS12-381 production scale (n ~ 2^176.89, p ~ 2^381), the random-map expectation is
    C(n, 2) / p ~ 2^-27.91 << 1 (predicting global injectivity K_coll = 0). Heuristic H-FP assumes
    only the strictly weaker density bound K_coll <= K_COLL_HFP_CAP = 2^150 (> 2^177.9x above random
    expectation), giving exact rational cross-coset collision rate <= 2*K_COLL_HFP_CAP / n^2 ~ 2^-202.79.
    ALL OTHER TERMS ARE 100% UNCONDITIONAL (exact rational):
      - Pairwise-independent Bonferroni/second-moment witness bound Phi(lam) (ZERO Poisson heuristic!),
      - Zero-denominator loss (2M+2)/r,
      - Bounded exact rejection sampling abort loss (R_max = 64 retries, 16 draws),
      - 2-stage P192 hash FP bound (2/P192), Markov duplicate-h guard, and 8th-moment 2-associated
        Stirling 48D radix-bucket overflow bound."""
    if L != 1:
        raise ValueError("Exploratory Mode A certifier expects L == 1")
    log2_p_lo = log2_lower_frac(BLS_P, 1, prec_bits=40)
    eps_uncond = log2_upper_frac(2 * d * BLS_R, BLS_R - 1, prec_bits=40) / (2 * log2_p_lo)

    n_cosets = (BLS_R - 1) // d
    if n_cosets * d != BLS_R - 1:
        raise ValueError("d does not divide r - 1")
    rand_expected_k_coll = Fraction(n_cosets * (n_cosets - 1), 2 * BLS_P)

    lam = Fraction(d * M * M, BLS_R)
    r_f = Fraction(BLS_R)
    p_bonf = lam - (lam * lam) / 2 + lam / (2 * r_f)
    p_pz = lam / (1 + lam - Fraction(1, BLS_R))
    p_gen = p_bonf if p_bonf >= p_pz else p_pz

    # 1. Disclosed Mode A heuristic H-FP (K_coll <= 2^150 -> exact density 2*K_coll / n^2)
    #    + unconditional 2-stage P192 hash FP bound (2 / P192)
    h_fp_period_ub = Fraction(2 * K_COLL_HFP_CAP, n_cosets * n_cosets)
    trunc_coll_ub = Fraction(2, P192_PRIME)
    fp_pair_ub = h_fp_period_ub + trunc_coll_ub
    exp_period_fp_ub = Fraction(M * M) * h_fp_period_ub
    exp_trunc_fp_ub = Fraction(M * M) * trunc_coll_ub
    exp_fp_ub = Fraction(M * M) * fp_pair_ub
    zero_loss_ub = Fraction(2 * M + 2, BLS_R)

    # 2. Bounded exact rejection sampling for u_1 in F_r*, (alpha,beta,gamma,delta) in F_r^4, (a0..a2, c0..c7) in F_{P192}^{11}:
    rej_u = Fraction((1 << 255) - (BLS_R - 1), 1 << 255)
    rej_r = Fraction((1 << 255) - BLS_R, 1 << 255)
    rej_192 = Fraction((1 << 192) - P192_PRIME, 1 << 192)
    if not (rej_u < Fraction(1, 2) and rej_r < Fraction(1, 2) and rej_192 < Fraction(1, 2)):
        raise ValueError("Rejection probability >= 1/2")
    sampler_abort_ub = (
        1 * (rej_u ** r_max)
        + 4 * (rej_r ** r_max)
        + (3 + HASH_K_WISE) * (rej_192 ** r_max)
    )

    # 3. 8th-moment bucket & send-cap overflow abort bound for 48D radix-bucket routing (under H-FP for dup-h):
    exp_dup_pairs_ub = Fraction(M * (M - 1)) * (
        Fraction(d, BLS_R) + h_fp_period_ub + Fraction(1, P192_PRIME)
    )
    dup_guard_abort_ub = exp_dup_pairs_ub / DUP_GUARD_T

    P = 1 << dim
    m_pad = ceil_div((M + 1) // 2, P) + ceil_div(M // 2, P)
    cap_node = ceil_div(101 * m_pad, 100)
    cap_send = ceil_div(51 * m_pad, 100)
    mu_node_ub = Fraction(m_pad) + Fraction(P * m_pad, P192_PRIME)
    mu_send_ub = Fraction(m_pad, 2) + Fraction(P * m_pad, P192_PRIME)
    delta_node = Fraction(cap_node) - mu_node_ub - 2 * DUP_GUARD_T
    delta_send = Fraction(cap_send) - mu_send_ub - 2 * DUP_GUARD_T
    if not (delta_node > Fraction(9 * m_pad, 1000) and delta_send > Fraction(9 * m_pad, 1000)):
        raise ValueError("Insufficient radix-routing deviation slack")

    s2_row = _stirling2_assoc2_row(HASH_K_WISE)
    mom_node = sum(s2_row[r_idx] * (mu_node_ub ** r_idx) for r_idx in range(1, HASH_K_WISE // 2 + 1))
    mom_send = sum(s2_row[r_idx] * (mu_send_ub ** r_idx) for r_idx in range(1, HASH_K_WISE // 2 + 1))
    p_single_node_ovf = mom_node / (delta_node ** HASH_K_WISE)
    p_single_send_ovf = mom_send / (delta_send ** HASH_K_WISE)
    bucket_ovf_ub = 2 * P * ((dim + 1) * p_single_node_ovf + dim * p_single_send_ovf)
    route_abort_ub = dup_guard_abort_ub + bucket_ovf_ub

    p_succ_lb = p_gen - exp_fp_ub - zero_loss_ub - sampler_abort_ub - route_abort_ub
    if not (p_succ_lb >= Fraction(398718, 1000000) > Fraction(39, 100)):
        raise ValueError("Certified Mode A probability below 0.398718")
    return {
        "mode": "exploratory_mode_A_H_FP_Kcoll_cap",
        "conditional_on_h_fp": True,
        "n_cosets_log2": round(math.log2(n_cosets), 6),
        "k_coll_hfp_cap_log2": 150,
        "random_map_expected_k_coll_log2": round(math.log2(float(rand_expected_k_coll)), 6),
        "lam_float": float(lam),
        "eps_uncond_thm2_float": float(eps_uncond),
        "p_gen_lb_float": float(p_gen),
        "exp_period_fp_ub_float": float(exp_period_fp_ub),
        "exp_trunc_fp_ub_float": float(exp_trunc_fp_ub),
        "exp_fp_ub_float": float(exp_fp_ub),
        "zero_loss_ub_float": float(zero_loss_ub),
        "sampler_abort_ub_float": float(sampler_abort_ub),
        "dup_guard_abort_ub_float": float(dup_guard_abort_ub),
        "bucket_ovf_ub_float": float(bucket_ovf_ub),
        "route_abort_ub_float": float(route_abort_ub),
        "p_succ_lb_float": float(p_succ_lb),
        "p_succ_lb_floor6": (p_succ_lb.numerator * 1000000 // p_succ_lb.denominator) / 1000000.0,
        "exceeds_0_39": p_succ_lb >= Fraction(398718, 1000000),
    }


# =============================================================================
# 3. Literal P = 2^48-Processor ARMv8.0-A 48-Bit-VA 48D Hypercube Profile
# =============================================================================
@dataclass(frozen=True)
class HypercubeAArch64Profile:
    hypercube_dim: int = 48             # P = 2^48 standard ARMv8.0-A processors (half_d = 24 even -> 0 leftover R2 in Pass 2/3!)
    va_limit_bits: int = 48             # Standard ARMv8.0-A 48-bit user VA (256 TiB/node)
    local_ntt_log2_elems: int = 33      # 1D NTTs <= 2^33 16B elems (128 GiB) fit 100% locally on 1 node
    edge_ring_bytes: int = 65536        # 64 KiB shared-RAM double-buffered window per hypercube edge
    k_primes: int = 7                   # 7 certified 122-bit Proth-2^85 primes (q_lo64 == 1)
    two_adicity: int = 85               # 2^85 | q_j - 1 -> direct 1D NTT up to 2^85 (ZERO 2D padding!)
    os_mult: int = 8                    # Overlap-save ring multiplier: chunk S1 = 7*B, ring = 8*B = 2^81 <= 2^85
    c_chunks: int = 8                   # 8 pre-inverted chunks I_0..I_7 (56*B outputs/outer block, 0-hop overlap-add!)
    rec_bytes: int = 40                 # 24B (192-bit) P192 hash key (bits 0..47 = dest) + 16B tagged signed index
    fp_bytes: int = 64                  # Padded 8-word (64B) Fp element in native 48-bit VA
    gt_rec_bytes: int = 608             # 576B uncompressed canonical Fp12 + 32B h_canon
    radix_passes_rem: int = 8           # 8 x 18b = 144 == 192 - 48 remaining key bits (2 MiB hist inside 32 MiB fixed RAM!)
    radix_passes_gt: int = 288          # 288 x 16b = 4,608 >= 4,572 bits
    n_global_barriers: int = 20000      # Explicit 48D butterfly barriers across all 6 phases

    # Native ARMv8.0-A 48-bit-VA local & bulk ldp/stp lockstep 1-hop hypercube instruction bounds:
    # Bulk 2,040-word batch: TX ldp/stp (1.25/w) + RX ldp/stp (1.25/w) + sync/ack (0.004/w) = 2.504 -> 3 Ir/word (+19.8% margin!)
    ir_hop_word: int = 3                # 1-hop bulk ldp/stp lockstep exchange of 1 64-bit word (2.504 literal -> 3 Ir)
    ir_hop_barrier: int = 25            # 1-hop isolated 1-word barrier/sync exchange (no bulk ldp/stp amortization)
    ir_hop_122b: int = 6                # 2 words * 3 Ir/word = 6 Ir per 122-bit Proth element hop
    ir_hop_40b: int = 15                # 5 words * 3 Ir/word = 15 Ir per 40B record hop
    ir_hop_64b: int = 24                # 8 words * 3 Ir/word = 24 Ir per 64B Fp element hop (reflection/gather)
    ir_hop_608b: int = 228              # 76 words * 3 Ir/word = 228 Ir per 608B record hop
    ir_bpc_stage_oh: int = 2            # Local per-element half-array index/stride bookkeeping per BPC stage (2 Ir)
    ir_bfly_r4_equiv_122: int = 43      # Radix-4 lazy [0,2q) Proth-122 bfly: 154 insns / 4 r2-bflys = 38.5 -> 43 Ir/r2-bfly (+11.7%)
    ir_bfly_r2_122: int = 54            # Leftover odd Radix-2 lazy Proth-122 bfly: 44 literal -> 54 Ir (+22.7%)
    ir_ntt_elem_oh_122: int = 60        # Per-elem (m >= 79 or local): <=1.016 N_loc precombined twiddles (30) + scale/ctrl (30)
    ir_ntt_elem_oh_122_mid: int = 90    # Per-elem (72 <= m <= 78): <=2 N_loc precombined twiddles (60) + scale/ctrl (30)
    ir_pw_mul_122: int = 36             # Native 48b VA: 2 ldp + lazy mont122 (28) + stp + loop = 32 -> 36 Ir (+12.5%)
    ir_pw_ratmerge_122: int = 215       # Native 48b VA + fused NTT-domain X-shift: 5 ldp + 6x lazy mont122 (168) + 12 = 185 -> 215 Ir (+16.2%)
    ir_fwd_modq7: int = 580             # Native 48b VA: 3x128b fused single Proth-122 red/prime (509 literal -> 580 Ir, +14.0%)
    ir_crt7_modp: int = 580             # Native 48b VA: Direct Explicit CRT7 + 2-step CIOS Mont mod p (497 literal -> 580 Ir, +16.7%)
    ir_res_overlap_add: int = 12        # Residue-domain 2-limb overlap-add P_m[0..B-1] + prev_hi[0..B-1] mod q_j (100% node-local!)
    ir_fp_addsub: int = 60              # Native 48b VA: 12 ldr + 6-limb add/sub & cond +-p + 6 str + loop
    ir_hash_p192: int = 720             # 2-universal 3x128b compress + deg-7 Horner mod P192 (10 x 63 = 630 -> 720 Ir, +14.3%)
    ir_pack_rec40: int = 80             # Native 48b VA: pack 3-word P192 hash key + 128b tagged idx + b_j mod r filter
    ir_fp_mul: int = 750                # 6-limb Fp mul (~2x pinned blst_fp_mul = 383 Ir)
    ir_scalar_mul_r: int = 350          # 4-limb modular mul mod r
    ir_scalar_inv_r: int = 180000       # Fermat b^(r-2) mod r (<= 510 * 350 = 178,500 Ir)
    ir_gt_mul: int = 23000              # Pinned blst_fp12_mul = 22,996 Ir rounded up
    ir_frob: int = 15000                # Fp12 Frobenius endomorphism (10 Fp muls + cached constants)
    ir_gt_exp: int = 1600000            # Fixed-base Win8 256-bit exp: 31 muls * 23K = 713K -> 1.6M Ir (4.5 MiB/base, built cold!)
    ir_gt_exp_var: int = 11750000       # Variable-base 255-bit binary exp: <= 510 * 23K = 11.73M -> 11.75M Ir (candidate W verify)
    ir_orbit_leaf: int = 550000         # Algebraic Trace-Newton deg-12 leaf: 16 Fp12 muls + 135 Fp muls = 469K -> 550K Ir
    ir_win8_tbl_node: int = 1000000000  # Per-node cold-start build of 5 Win8 tables (5 * 32 * 255 * 23K = 938.4M -> 1.0B Ir/node)
    ir_part_40b: int = 32               # Native 48b VA branchless stay/send partition of 40B record (24 literal -> 32 Ir, +33%)
    ir_compact_40b: int = 24            # Native 48b VA copy/compact of 40B record into next buf (16 literal -> 24 Ir, +50%)
    ir_radix40_local: int = 64          # Native 48b VA 18-bit LSD radix pass over 40B records (32 literal -> 64 Ir, 2.0x)
    ir_radix608_local: int = 800        # Native 48b VA 16-bit LSD radix pass over 608B records
    ir_bitonic_merge608: int = 800      # Native 48b VA local two-pointer merge-split of 608B records (Phase 1 table)
    ir_merge_scan40: int = 60           # Native 48b VA strictly linear local two-pointer min-pair merge scan (30 literal -> 60 Ir, 2.0x)
    ir_bsearch_608b: int = 600          # Native 48b VA worst-case 72-word comparison probe (word 71..0)
    ir_tbl_rec_build: int = 500         # Native 48b VA 608B record write + h_c = h_0 * p^{s*} bookkeeping
    # Explicitly itemized cold-start setup + online param construction + validation + 2 setup pairings + G1 final check:
    ir_setup_val_final: int = 350000000


PROF_POT = HypercubeAArch64Profile()


# =============================================================================
# 4. Exact Direct 1D 7x122-Bit Proth NTT + 2-Swap 3-Pass BPC Half-Hop Costs
# =============================================================================
@lru_cache(maxsize=None)
def ntt_1d_cost(N: int, prof: HypercubeAArch64Profile) -> Tuple[int, int]:
    """Exact integer Ir cost (compute_ir, route_ir) of ONE unpruned direct 1D Radix-4/2 NTT of length N = 2^m <= 2^85
    modulo a 122-bit Proth prime (ZERO 2D bivariate padding, ZERO 2D carry, 100% full log2(N) stages!):
      - log2(N) <= 33 (<= 128 GiB): 100% node-local, 0 network hops; floor(m/2) R4 stages + (m&1) R2 stage.
      - 33 < log2(N) < 72 (k_loc < dim/2 = 24): direct hypercube subcube DIF/DIT (<= min(dim, log_N) + 1 elem-hops).
      - log2(N) >= 72 (k_loc >= 24): exact 2-Swap 3-Pass BPC Half-Hop DIF/DIT (dim/2 = 24 deterministic
        half-array swaps = 24.0 elem-hops = 48 word-hops + dim * ir_bpc_stage_oh local bit-swap overhead!).
        Across the 3 local passes (k_loc, 24, 24), Pass 2 and Pass 3 each have 12 R4 + 0 R2 stages, and Pass 1
        has (k_loc // 2) R4 + (k_loc & 1) R2 stage -> exact r2_rem = k_loc & 1 leftover R2 stages!"""
    if not (N >= 2 and (N & (N - 1)) == 0):
        raise ValueError("1D NTT length must be power of two >= 2")
    log_N = N.bit_length() - 1
    if log_N > prof.two_adicity:
        raise ValueError("1D NTT length exceeds 2^85 two-adicity")
    half_d = prof.hypercube_dim // 2  # 24
    if log_N <= prof.local_ntt_log2_elems:
        r2_rem = log_N & 1
        r4_eq = log_N - r2_rem
        bfly_ir = (N // 2) * (r4_eq * prof.ir_bfly_r4_equiv_122 + r2_rem * prof.ir_bfly_r2_122) + N * prof.ir_ntt_elem_oh_122
        return bfly_ir, 0
    if log_N >= prof.hypercube_dim + half_d:
        k_loc = log_N - prof.hypercube_dim
        r2_rem = (k_loc & 1) + 2 * (half_d & 1)  # 0 or 1 leftover R2 stages since half_d = 24 is even
        r4_eq = log_N - r2_rem
        elem_oh = prof.ir_ntt_elem_oh_122 if log_N >= 79 else prof.ir_ntt_elem_oh_122_mid
        bfly_ir = (N // 2) * (r4_eq * prof.ir_bfly_r4_equiv_122 + r2_rem * prof.ir_bfly_r2_122) + N * elem_oh
        route_ir = N * half_d * prof.ir_hop_122b + N * prof.hypercube_dim * prof.ir_bpc_stage_oh
        return bfly_ir, route_ir
    # Intermediate 1D sizes (34 <= log_N <= 71): conservative direct hypercube DIF/DIT (all R2 stages!)
    bfly_ir = (N // 2) * log_N * prof.ir_bfly_r2_122 + N * prof.ir_ntt_elem_oh_122
    route_ir = N * (min(prof.hypercube_dim, log_N) + 1) * prof.ir_hop_122b
    return bfly_ir, route_ir


@lru_cache(maxsize=None)
def ntt_linear_cost(op_len: int, prof: HypercubeAArch64Profile) -> Tuple[int, int, int]:
    """Exact integer Ir cost of ONE direct 1D linear NTT (length 2*ceil_pow2(op_len), ZERO 2D doubling!)."""
    out_len = 2 * ceil_pow2(op_len)
    bfly_ir, route_ir = ntt_1d_cost(out_len, prof)
    return bfly_ir, route_ir, out_len


@lru_cache(maxsize=None)
def ntt_cyclic_cost(B: int, prof: HypercubeAArch64Profile) -> Tuple[int, int, int]:
    """Exact integer Ir cost of ONE direct 1D cyclic NTT mod (X^B - 1) (length B, ZERO 2D doubling!)."""
    bfly_ir, route_ir = ntt_1d_cost(B, prof)
    return bfly_ir, route_ir, B


@lru_cache(maxsize=None)
def poly_merge_cost(op_len: int, prof: HypercubeAArch64Profile) -> Tuple[int, int]:
    """Cost of merging two constant-1 split nodes (N1, Dt1) and (N2, Dt2) of degree op_len (1D CRT7).
    Multiplication by X on Dt1*Dt2 and N1*Dt2+N2*Dt1 (deg <= 2*op_len-2 < grid) is fused pointwise in the
    permuted BPC NTT domain via omega_grid^k(u,j) (charged inside ir_pw_ratmerge_122 = 215 Ir), delivering
    X*(Dt1*Dt2) and X*(N1*Dt2+N2*Dt1) directly in natural cyclic striping with ZERO extra shift hops."""
    cf, rf, grid = ntt_linear_cost(op_len, prof)
    comp_ntt = prof.k_primes * (6 * cf + grid * prof.ir_pw_ratmerge_122)
    route_ntt = prof.k_primes * (6 * rf)
    conv = 4 * op_len * prof.ir_fwd_modq7 + 4 * op_len * prof.ir_crt7_modp
    shift_adds = 4 * op_len * prof.ir_fp_addsub
    return comp_ntt + conv + shift_adds, route_ntt


def subproduct_tree_cost_exact(D_eff: int, prof: HypercubeAArch64Profile) -> Tuple[int, int]:
    """Exact binary subproduct tree cost over D_eff/12 degree-12 leaves."""
    if not (D_eff % 12 == 0 and D_eff >= 12):
        raise ValueError("D_eff must be a positive multiple of 12")
    full_count, full_deg, rem_deg = D_eff // 12, 12, 0
    tot_c, tot_r = 0, 0
    while (full_count + (1 if rem_deg > 0 else 0)) > 1:
        pairs = full_count // 2
        if pairs > 0:
            c, r = poly_merge_cost(full_deg, prof)
            tot_c += pairs * c
            tot_r += pairs * r
        if full_count & 1:
            if rem_deg > 0:
                c, r = poly_merge_cost(max(full_deg, rem_deg), prof)
                tot_c += c
                tot_r += r
                rem_deg += full_deg
            else:
                rem_deg = full_deg
        full_count = pairs
        full_deg *= 2
    return tot_c, tot_r


def newton_inv_and_extend_cost(D_eff: int, B: int, prof: HypercubeAArch64Profile) -> Tuple[int, int]:
    """Exact integer Ir cost of:
      (a) Newton inversion I_0 = D(X)^(-1) mod X^{S1} where S1 = (os_mult - 1) * B = 7*B (direct 1D CRT7), and
      (b) Extending I_0 -> I_1 .. I_{c_chunks-1} via (c_chunks - 1) exact 1/D streaming steps (each 1 length-2B
          wrap on I_{t-1}^{top}*D + 1 length-ring_len product R_next * I_0)."""
    S1 = (prof.os_mult - 1) * B
    ring_len = prof.os_mult * B
    tot_c, tot_r = 0, 0
    # Explicit gather/scatter of first 2^33 coeffs onto/from node 0 for initial local Newton steps
    tot_r += 2 * prof.hypercube_dim * (1 << prof.local_ntt_log2_elems) * prof.ir_hop_64b
    n = 1
    while n < S1:
        cf1, rf1, g1 = ntt_cyclic_cost(2 * n, prof)
        s1_c = (
            prof.k_primes * (3 * cf1 + g1 * prof.ir_pw_mul_122)
            + 3 * n * prof.ir_fwd_modq7
            + n * prof.ir_crt7_modp
            + n * prof.ir_fp_addsub
        )
        s1_r = prof.k_primes * (3 * rf1)

        cf2, rf2, g2 = ntt_linear_cost(n, prof)
        s2_c = (
            prof.k_primes * (3 * cf2 + g2 * prof.ir_pw_mul_122)
            + 2 * n * prof.ir_fwd_modq7
            + n * prof.ir_crt7_modp
        )
        s2_r = prof.k_primes * (3 * rf2)

        tot_c += s1_c + s2_c
        tot_r += s1_r + s2_r
        n *= 2

    if prof.c_chunks > 1:
        cf_ring, rf_ring, g_ring = ntt_cyclic_cost(ring_len, prof)
        cf_wrap, rf_wrap, g_wrap = ntt_linear_cost(B, prof)  # length 2*B
        tot_c += (prof.c_chunks - 1) * (
            (B + D_eff) * prof.ir_fwd_modq7
            + prof.k_primes * (2 * cf_wrap + g_wrap * prof.ir_pw_mul_122 + 2 * cf_ring + g_ring * prof.ir_pw_mul_122)
            + (D_eff + S1) * prof.ir_crt7_modp
            + D_eff * prof.ir_fp_addsub
        )
        tot_r += (prof.c_chunks - 1) * prof.k_primes * (2 * rf_wrap + 2 * rf_ring)
    return tot_c, tot_r


def series_expansion_cost(D_eff: int, M: int, prof: HypercubeAArch64Profile) -> Tuple[int, int, int, int, int, int]:
    """Two-sided palindromic Multi-Chunk Overlap-Add 1D streaming for Lists A & B (direct 1D CRT7).
    Each chunk has length S1 = (os_mult - 1) * B = 7*B inside ring_len = os_mult * B = 8*B.
    With c_chunks = 8 cached inverse chunks I_0..I_7, each outer block produces S_tot = c_chunks * S1 = 56*B
    outputs using:
      - 1 forward length-8B NTT of R_t (amortized across all 8 chunks!),
      - c_chunks pointwise muls + inverse length-8B NTTs + 100%-local residue-domain overlap-add (P = 2^48 | B!)
        + S1 Direct Explicit CRT7 conversions (strictly 1 CRT7 per output, max integer coeff <= D_eff*(p-1)^2!),
      - 1 Step-2 length-2B linear wrap F_t^{top} * D per outer block (0-hop local extraction since P | B!)."""
    B = ceil_pow2(D_eff + 2)
    if not (D_eff + 1 < B):
        raise ValueError("Require D_eff + 1 < B")
    S1 = (prof.os_mult - 1) * B
    ring_len = prof.os_mult * B
    S_tot = prof.c_chunks * S1

    M_pos = (M + 1) // 2
    M_neg = M // 2
    outer_pos = ceil_div(M_pos, S_tot)
    outer_neg = ceil_div(M_neg, S_tot)
    inner_pos = ceil_div(M_pos, S1)
    inner_neg = ceil_div(M_neg, S1)
    outer_per_list = outer_pos + outer_neg
    inner_per_list = inner_pos + inner_neg
    wrap_per_list = max(0, outer_pos - 1) + max(0, outer_neg - 1)

    cf_ring, rf_ring, g_ring = ntt_cyclic_cost(ring_len, prof)
    cf_wrap, rf_wrap, g_wrap = ntt_linear_cost(B, prof)  # length 2*B

    tot_c, tot_r = 0, 0
    # Transform & cache c_chunks inverse chunks I_0..I_{c-1} (1x per list) + cached D (length 2*B)
    tot_c += 2 * prof.c_chunks * (S1 * prof.ir_fwd_modq7 + prof.k_primes * cf_ring)
    tot_r += 2 * prof.c_chunks * (prof.k_primes * rf_ring)
    if wrap_per_list > 0 or prof.c_chunks > 1:
        tot_c += 2 * ((D_eff + 1) * prof.ir_fwd_modq7 + prof.k_primes * cf_wrap)
        tot_r += 2 * (prof.k_primes * rf_wrap)

    # Outer R_t forward length-8B NTTs
    tot_c += 2 * outer_per_list * (D_eff * prof.ir_fwd_modq7 + prof.k_primes * cf_ring)
    tot_r += 2 * outer_per_list * (prof.k_primes * rf_ring)

    # Inner chunks: pw_mul + inv length-8B NTT + local residue-domain overlap-add + S1 Direct Explicit CRT7
    tot_c += 2 * inner_per_list * (
        prof.k_primes * (cf_ring + g_ring * prof.ir_pw_mul_122 + B * prof.ir_res_overlap_add)
        + S1 * prof.ir_crt7_modp
    )
    tot_r += 2 * inner_per_list * (prof.k_primes * rf_ring)

    # Palindromic -rev(N): local negation + 2*48 = 96-hop congestion-free hypercube reflection (64B coeffs)
    tot_c += 2 * D_eff * prof.ir_fp_addsub
    tot_r += 2 * D_eff * (2 * prof.hypercube_dim * prof.ir_hop_64b)

    # Step-2 wrap (once per outer block): length-2B linear product F_t^{top} * D -> R_{t+1} = -upper_half[B : B+D_eff]
    s2_tot = 2 * wrap_per_list
    if s2_tot > 0:
        tot_c += s2_tot * (
            B * prof.ir_fwd_modq7
            + prof.k_primes * (2 * cf_wrap + g_wrap * prof.ir_pw_mul_122)
            + D_eff * prof.ir_crt7_modp
            + D_eff * prof.ir_fp_addsub
        )
        tot_r += s2_tot * (prof.k_primes * 2 * rf_wrap)
    return tot_c, tot_r, outer_pos, outer_neg, inner_pos, inner_neg


# =============================================================================
# 5. Exact Arbitrary-Precision Integer Per-Node (< 2^48 B) & Total RAM Schedule
# =============================================================================
def compute_ram_schedule_exact(d: int, M: int, B: int, prof: HypercubeAArch64Profile) -> Dict[str, int]:
    """Complete 6-phase concurrent live-buffer RAM schedule in exact Python integers
    for BOTH per-processor RAM (strictly < 2^48 B = 256 TiB native ARMv8.0-A VA)
    and total RAM across all P = 2^48 processors."""
    P = 1 << prof.hypercube_dim
    va_limit = 1 << prof.va_limit_bits
    if B % P != 0:
        raise ValueError("B must be divisible by P")
    B_loc = B // P
    S1_loc = (prof.os_mult - 1) * B_loc
    ring_loc = prof.os_mult * B_loc
    wrap_loc = 2 * B_loc
    M_pos = (M + 1) // 2
    M_neg = M // 2
    m_pad = ceil_div(M_pos, P) + ceil_div(M_neg, P)
    cap_node = ceil_div(101 * m_pad, 100)
    cap_send = ceil_div(51 * m_pad, 100)
    tbl_pad = ceil_div(d // 12, P)

    # Per-processor fixed allocations (resident across all 6 phases):
    #   - 7 primes x 2^33 16B local Pass-1/2/3 twiddle tables (896 GiB, covers ring_loc = 8*2^30 = 2^33!)
    #   - 48 hypercube edge 64 KiB shared-RAM windows (3.0 MiB)
    #   - 32 MiB: 5 Fixed-Base Win8 tables (22.5 MiB) + 18-bit radix histogram (2.0 MiB) + code/stack (7.5 MiB)
    twid_local = prof.k_primes * (1 << 33) * 16
    edges_local = prof.hypercube_dim * prof.edge_ring_bytes
    fixed_local = twid_local + edges_local + (32 << 20)

    tbl_node = tbl_pad * prof.gt_rec_bytes
    list_node = m_pad * prof.rec_bytes
    cap_node_bytes = cap_node * prof.rec_bytes
    cap_send_bytes = cap_send * prof.rec_bytes

    # Phase 1: Build & sort 608B canonical {g^h} table (3 local buffers: cur, peer_rx, out)
    p1_node = 3 * tbl_node + fixed_local

    # Phase 2: Subproduct tree DFS (2nd tree while List A retained)
    tree_node = 6 * B_loc * prof.fp_bytes + (64 + 32 + 2 * prof.k_primes * 16) * B_loc
    p2_node = tbl_node + list_node + tree_node + fixed_local

    # Phase 3: Newton inversion mod X^{7B} + extension to I_0..I_7 while List A retained
    newt_node = (prof.c_chunks + 2) * S1_loc * prof.fp_bytes + (3 * 16 + prof.k_primes * 16) * ring_loc
    p3_node = tbl_node + list_node + newt_node + fixed_local

    # Phase 4: Multi-chunk overlap-add streaming: cached c_chunks I_hat + R_t_hat + cached D_hat + overlap tail + scratch
    cache_I_and_R = (prof.c_chunks + 1) * prof.k_primes * ring_loc * 16
    cache_D_and_tail = prof.k_primes * (wrap_loc + B_loc) * 16
    stream_node = (2 * B_loc + S1_loc) * prof.fp_bytes + cache_I_and_R + cache_D_and_tail + 3 * ring_loc * 16
    p4_node = tbl_node + 2 * list_node + stream_node + fixed_local

    # Phase 5: 48-stage lockstep radix-bucket routing (List A then List B) + 8-pass 18-bit local LSD radix
    p5_node = tbl_node + 3 * cap_node_bytes + 2 * cap_send_bytes + fixed_local

    # Phase 6: 100% local two-pointer merge scan on co-located sorted List A & List B (2 * cap_node)
    p6_node = tbl_node + 2 * cap_node_bytes + fixed_local

    per_node_peak = max(p1_node, p2_node, p3_node, p4_node, p5_node, p6_node)
    if not (per_node_peak < va_limit):
        raise ValueError("Per-processor peak RAM exceeds 48-bit ARMv8.0-A VA limit (2^48 B)")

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
    }


# =============================================================================
# 6. Complete bls12-381-g1-ecdlp Hypercube Ledger Evaluator (C = 2,000)
# =============================================================================
def evaluate_pot_headline(
    d: int = HEADLINE_D,
    M: int = HEADLINE_M,
    L: int = HEADLINE_L,
    prof: HypercubeAArch64Profile = PROF_POT,
) -> Dict:
    crt = verify_crt7_primes()
    div_info = verify_r_minus_1_and_headline()
    prob = certify_exploratory_l1_probability(d, M, L, dim=prof.hypercube_dim)

    P = 1 << prof.hypercube_dim
    dim = prof.hypercube_dim
    D_eff = L * d
    B = ceil_pow2(D_eff + 2)
    ring_len = prof.os_mult * B
    if ring_len > (1 << prof.two_adicity):
        raise ValueError("ring_len = os_mult * B exceeds direct 1D 2^85 two-adicity")
    crt_need = 2 * B * (BLS_P - 1) * (BLS_P - 1)
    if crt_need >= crt["prod"]:
        raise ValueError("CRT7 capacity exceeded")
    crt_need_bits = math.log2(crt_need)
    crt_headroom_bits = crt["capacity_bits"] - crt_need_bits

    # 1. Orbit leaves for Lists A and B (100% node-local, zero hops, Fixed-Base Win8 + Algebraic Trace-Newton)
    n_orb_tot = D_eff // 12
    w_scale = 12 * prof.ir_fp_mul
    ir_leaves = n_orb_tot * (
        4 * prof.ir_gt_exp
        + 2 * (prof.ir_orbit_leaf + w_scale)
        + 4 * prof.ir_scalar_mul_r
    )

    # 2. Subproduct trees (2 independent full trees)
    c_tree, r_tree = subproduct_tree_cost_exact(D_eff, prof)
    c_tree *= 2
    r_tree *= 2

    # 3. Newton inversions mod X^{7B} + extension to I_0..I_7 (2 independent inverses)
    c_newt, r_newt = newton_inv_and_extend_cost(D_eff, B, prof)
    c_newt *= 2
    r_newt *= 2

    # 4. Two-sided Multi-Chunk Overlap-Add 1D Streaming (os_mult = 8, c_chunks = 8)
    c_ser, r_ser, K_outer_pos, K_outer_neg, K_inner_pos, K_inner_neg = series_expansion_cost(D_eff, M, prof)

    # 5. Phase 5 & 6: 2-stage 8-wise P192 hash + 48-stage fixed-length lockstep
    #    hypercube radix-bucket routing + 8-pass local 18-bit LSD radix + 100% local two-pointer merge + min-reduce
    M_pos = (M + 1) // 2
    M_neg = M // 2
    m_pad = ceil_div(M_pos, P) + ceil_div(M_neg, P)
    cap_node = ceil_div(101 * m_pad, 100)
    cap_send = ceil_div(51 * m_pad, 100)
    M_pad_tot = m_pad * P
    n_bitonic_stages = dim * (dim + 1) // 2  # 1,176 (used only for Phase 1 608B {g^h} table)
    # 5a. 2-universal 3x128b compression + deg-7 Horner mod P192 + 40B record pack
    ir_hash_pack = (2 * M_pad_tot) * (prof.ir_hash_p192 + prof.ir_pack_rec40)
    # 5b. 48 synchronous fixed-length lockstep radix-bucket routing stages per list:
    #     partition <= cap_node records into stay/send, exchange exactly cap_send padded 40B records,
    #     compact <= cap_node stay+recv records into next buffer (zero data-dependent wait loops!)
    ir_radix_route = 2 * P * dim * (
        cap_node * prof.ir_part_40b
        + cap_send * prof.ir_hop_40b
        + cap_node * prof.ir_compact_40b
    )
    # 5c. 8-pass 100% local 18-bit LSD radix sort on remaining 144 key bits + 100% local two-pointer merge
    #     + 48-stage global min-reduction tree over 40B winning candidates
    ir_local_sort_merge = (
        2 * P * cap_node * (prof.radix_passes_rem * prof.ir_radix40_local + prof.ir_merge_scan40)
        + P * dim * (2 * prof.ir_hop_40b)
    )
    ir_sort = ir_hash_pack + ir_radix_route + ir_local_sort_merge

    # 6. Phase 1: 608B canonical {g^h} table + 288-pass local radix + 1,176-stage Bitonic Merge-Split
    tbl_pad = ceil_div(d // 12, P)
    tbl_tot = tbl_pad * P
    ir_verify_tbl = tbl_tot * (
        prof.ir_gt_exp
        + 11 * prof.ir_frob
        + 11 * prof.ir_bsearch_608b
        + 3 * prof.ir_scalar_mul_r
        + prof.ir_tbl_rec_build
        + prof.radix_passes_gt * prof.ir_radix608_local
        + n_bitonic_stages * (prof.ir_hop_608b + prof.ir_bitonic_merge608)
    ) + P * (255 * prof.ir_scalar_mul_r)

    # 7. Candidate verification (verify_cap = 1): variable-base W = (z*g^{alpha+i*beta})^(b_j^{-1}) + <= (dim+1)-probe E-cube bsearch
    local_bsearch_probes = tbl_pad.bit_length()
    ir_verify_cands = HEADLINE_VERIFY_CAP * (
        prof.ir_gt_exp
        + prof.ir_gt_exp_var
        + prof.ir_gt_mul
        + 11 * prof.ir_frob
        + 11 * prof.ir_bsearch_608b
        + prof.ir_scalar_inv_r
        + 4 * prof.ir_scalar_mul_r
        + (dim + 1) * (2 * dim * prof.ir_hop_608b + 2 * prof.ir_bsearch_608b)
        + local_bsearch_probes * prof.ir_bsearch_608b
    )

    # 8. Explicit global hypercube barriers (25 Ir/word unamortized), 48-stage 1,024-word setup broadcast,
    #    7-prime local twiddle build (2^33 half-table), AND per-node cold-start build of all 5 Fixed-Base Win8 tables!
    ir_coord = (
        prof.n_global_barriers * P * dim * prof.ir_hop_barrier
        + P * dim * 1024 * prof.ir_hop_barrier
        + P * prof.k_primes * (1 << 33) * 50
        + P * prof.ir_win8_tbl_node
    )

    # 9. Explicit itemized cold-start setup, online param construction, validation, pairings, and output
    ir_setup_final = prof.ir_setup_val_final

    ir_route = r_tree + r_newt + r_ser
    total_ir = (
        ir_leaves + c_tree + c_newt + c_ser + ir_route
        + ir_sort + ir_verify_tbl + ir_verify_cands + ir_coord + ir_setup_final
    )
    ram = compute_ram_schedule_exact(d, M, B, prof)

    # Exact integer claim checks (zero floating-point logarithms!)
    # total_ir / 2000 <= 2^(93.35) = 2^(1867/20) <=> total_ir^20 <= 2000^20 * 2^1867
    within_claim_exact = (total_ir ** 20) <= (C_REF_G1 ** 20) * (1 << 1867)
    preproc_ir = ir_verify_tbl + ir_coord + ir_setup_final
    ram_log2_ub = log2_upper_frac(ram["peak_bytes"], 1, prec_bits=40)
    preproc_log2_ub = log2_upper_frac(preproc_ir, C_REF_G1, prec_bits=40)
    ram_ceil6_num = (ram_log2_ub.numerator * 1000000 + ram_log2_ub.denominator - 1) // ram_log2_ub.denominator
    preproc_ceil6_num = (preproc_log2_ub.numerator * 1000000 + preproc_log2_ub.denominator - 1) // preproc_log2_ub.denominator
    per_node_log2_ub = log2_upper_frac(ram["per_node_peak_bytes"], 1, prec_bits=40)
    per_node_ceil6_num = (per_node_log2_ub.numerator * 1000000 + per_node_log2_ub.denominator - 1) // per_node_log2_ub.denominator

    ram_within_claim_exact = (
        ram_log2_ub <= Fraction(95364154, 1000000)
        and per_node_log2_ub <= Fraction(47364154, 1000000)
    )
    preproc_within_claim_exact = preproc_log2_ub <= Fraction(85042121, 1000000)

    log2_ir = math.log2(total_ir)
    score_pot = math.log2(total_ir / float(C_REF_G1))
    preproc_log2_ceil6 = preproc_ceil6_num / 1000000.0
    ram_log2_ceil6 = ram_ceil6_num / 1000000.0
    per_node_ram_log2_ceil6 = per_node_ceil6_num / 1000000.0

    return {
        "track": "bls12-381-g1-ecdlp",
        "c_ref_g1": C_REF_G1,
        "scoring_n": SCORING_N,
        "valid_n_range": "1 <= n < r",
        "w_n_constant_over_valid_n": True,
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
        "K_pos": K_outer_pos,
        "K_neg": K_outer_neg,
        "K_per_list": K_outer_pos + K_outer_neg,
        "K_inner_per_list": K_inner_pos + K_inner_neg,
        "verify_cap": HEADLINE_VERIFY_CAP,
        "sampler_r_max": SAMPLER_R_MAX,
        "n_processors_log2": dim,
        "va_limit_bits": prof.va_limit_bits,
        "n_bitonic_stages": n_bitonic_stages,
        "n_radix_route_stages": dim,
        "radix_cap_node": cap_node,
        "radix_cap_send": cap_send,
        "hash_k_wise": HASH_K_WISE,
        "trunc_key_bits": TRUNC_KEY_BITS,
        "crt_capacity_bits": round(crt["capacity_bits"], 6),
        "crt_need_bits_ceil6": math.ceil(crt_need_bits * 1000000) / 1000000.0,
        "crt_headroom_bits_floor6": math.floor(crt_headroom_bits * 1000000) / 1000000.0,
        "max_mont_inter_bits": crt["max_mont_inter_bits"],
        "eligible_divisors_12": div_info["eligible_divisors_12"],
        "omega_d_hex": div_info["omega_d_hex"],
        "probability": prob,
        "total_ir_str": str(total_ir),
        "log2_ir_float": round(log2_ir, 6),
        "time_log2_float": round(score_pot, 6),
        "claimed_time_log2": CLAIM_SCORE,
        "reserve_bits_float": round(CLAIM_SCORE - score_pot, 6),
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
        "breakdown_log2_ir": {
            "leaves_orbit": round(math.log2(ir_leaves), 4),
            "subprod_tree": round(math.log2(c_tree), 4),
            "newton_inv": round(math.log2(c_newt), 4),
            "series_exp": round(math.log2(c_ser), 4),
            "hcube_ntt_route": round(math.log2(ir_route), 4),
            "radix_bucket_sort_merge": round(math.log2(ir_sort), 4),
            "verify_tbl": round(math.log2(ir_verify_tbl), 4),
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
        },
    }
