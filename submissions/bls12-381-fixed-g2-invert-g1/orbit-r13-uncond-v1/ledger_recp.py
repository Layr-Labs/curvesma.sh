"""Analytical scalar AArch64 ledger, pure-integer probability certifier, and
exact arbitrary-precision integer RAM model for bls12-381-fixed-g2-invert-g1 (recover-P).

All probability certificates use exact integer / Fraction binary-squaring bounds
(zero floating-point logarithms), including the explicit abort probability of the
bounded exact rejection sampler (R_max = 64 retries per sample).

All instruction counts are conservative, first-principles analytical scalar AArch64
upper bounds with:
  - Pure Radix-2 Cooley-Tukey butterflies (36 Ir/butterfly; full log2(N) stages)
    plus explicit 120 Ir/element local-transform overhead (Montgomery-in/out,
    bit-reversal, local twiddle build, inverse scaling, zero-padding)
  - Literal unfused Bailey routing matching crt15_bailey.py 1-to-1:
    1 twiddled + 2 untwiddled transposes (1D 2-factor), and
    2 twiddled + 5 untwiddled transposes (2D 4-factor)
  - Abstract banked scalar AArch64 word-RAM model (2 GiB banks, 20 Ir/banked word
    access, padded 64B Fp elements with zero shard straddling)
  - Explicit limb-by-limb CRT forward (2,100 Ir) and reconstruction (4,500 Ir)
  - Plain textbook 255-bit binary GT exponentiation (11,750,000 Ir) and naive
    degree-12 Fp12 orbit leaves (8,910,000 Ir covering all 354 muls + 500 adds)
  - Explicitly itemized cold-start setup, online parameter construction, input
    validation, setup pairing, bounded sampling, initial base exps, final [a]P0,
    pairing check, and output encoding (350,000,000 Ir; 0 bytes uncharged advice)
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
C_REF_FP12 = 20000  # Fixed dense Fp12 normalization unit from classical-group-work-v2.json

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

# Headline unconditional single-check operating point (L=56, indep4, verify_cap=1)
HEADLINE_L = 56
HEADLINE_D = 119353644363605221676832  # 2^5 * 3 * 11 * 859267 * 2508409 * 52437899
HEADLINE_M = 560668485724669434082099200
HEADLINE_VERIFY_CAP = 1
SAMPLER_R_MAX = 64  # Bounded exact rejection retries per field sample

CLAIM_SCORE_NUM = 95500000
CLAIM_SCORE_DEN = 1000000
CLAIM_SCORE = CLAIM_SCORE_NUM / CLAIM_SCORE_DEN  # 95.500000

# 15 Certified 61-bit Proth NTT primes: q_j = c_j * 2^50 + 1 < 2^61
# (Writing c_j = c_odd * 2^v yields standard Proth form c_odd * 2^(50+v) + 1 with c_odd < 2^(50+v).)
CERTIFIED_CRT15_PRIMES: List[Tuple[int, int, int]] = [
    (2032, 0x1fc0000000000001, 3),
    (2022, 0x1f98000000000001, 11),
    (2002, 0x1f48000000000001, 3),
    (1947, 0x1e6c000000000001, 13),
    (1929, 0x1e24000000000001, 5),
    (1917, 0x1df4000000000001, 19),
    (1864, 0x1d20000000000001, 3),
    (1824, 0x1c80000000000001, 7),
    (1813, 0x1c54000000000001, 3),
    (1795, 0x1c0c000000000001, 6),
    (1788, 0x1bf0000000000001, 5),
    (1780, 0x1bd0000000000001, 3),
    (1777, 0x1bc4000000000001, 3),
    (1774, 0x1bb8000000000001, 3),
    (1767, 0x1b9c000000000001, 7),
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


def verify_crt15_primes() -> Dict:
    prod = 1
    seen = set()
    max_mont_bits = 0
    for c, q, g in CERTIFIED_CRT15_PRIMES:
        if not (q == (c << 50) + 1 and q < (1 << 61)):
            raise ValueError("CRT prime out of range")
        # Extract any extra powers of 2 from c to check canonical Proth condition c_odd < 2^k
        c_odd, k_pow = c, 50
        while (c_odd & 1) == 0:
            c_odd >>= 1
            k_pow += 1
        if not (c_odd < (1 << k_pow) and (c_odd << k_pow) + 1 == q):
            raise ValueError("Proth condition failed")
        if q in seen or not is_prime_det64(q):
            raise ValueError("Duplicate or composite CRT modulus")
        seen.add(q)
        # Proth primality witness: g^((q-1)/2) == -1 mod q
        if pow(g, (q - 1) // 2, q) != q - 1:
            raise ValueError("Proth witness failed")
        # Exact order-2^50 root of unity
        w50 = pow(g, c, q)
        if not (pow(w50, 1 << 49, q) == q - 1 and pow(w50, 1 << 50, q) == 1):
            raise ValueError("Order-2^50 root check failed")
        # Zero-overflow 128-bit Montgomery bound on lazy Harvey inputs a, b < 4q
        max_inter = (4 * q - 1) ** 2 + ((1 << 64) - 1) * q
        if not (max_inter < (1 << 127) < (1 << 128) and (max_inter >> 64) < 3 * q):
            raise ValueError("Montgomery overflow bound failed")
        max_mont_bits = max(max_mont_bits, max_inter.bit_length())
        prod *= q
    return {
        "n_primes": len(CERTIFIED_CRT15_PRIMES),
        "prod": prod,
        "capacity_bits": math.log2(prod),
        "max_mont_inter_bits": max_mont_bits,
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
# 2. Pure-Integer Binary-Squaring log2 & Unconditional Probability Certifier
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


def certify_unconditional_probability(d: int, M: int, L: int, r_max: int = SAMPLER_R_MAX) -> Dict:
    """Exact rational proof of Pr[success] >= 0.450029 > 0.39 under ideal independent coins
    and bounded exact rejection sampling (R_max retries per sample -> strict worst-case time)."""
    log2_p_lo = log2_lower_frac(BLS_P, 1, prec_bits=40)
    eps_cert = log2_upper_frac(2 * d * BLS_R, BLS_R - 1, prec_bits=40) / (2 * log2_p_lo)

    lam = Fraction(d * M * M, BLS_R)
    r_f = Fraction(BLS_R)
    p_bonf = lam - (lam * lam) / 2 + lam / (2 * r_f)
    p_pz = lam / (1 + lam - Fraction(1, BLS_R))
    p_gen = p_bonf if p_bonf >= p_pz else p_pz

    fp_pair_ub = (eps_cert ** L) + Fraction(1, BLS_P)
    exp_fp_ub = Fraction(M * M) * fp_pair_ub

    # Exceptional zero events: beta=0, delta=0, any a+alpha+i*beta=0, any gamma+j*delta=0
    zero_loss_ub = Fraction(2 * M + 2, BLS_R)

    # Bounded rejection sampler abort probability (2L+4 = 116 samples, R_max=64 draws each, plus w==0 event):
    # Each rejection probability is exact:
    #   u_s in F_r^*: draw in [0, 2^255), accept iff 1 <= x < r -> rej = (2^255 - (r-1)) / 2^255 < 1/2
    #   alpha,beta,gamma,delta in F_r: draw in [0, 2^255), accept iff x < r -> rej = (2^255 - r) / 2^255 < 1/2
    #   w_s in F_p: draw in [0, 2^381), accept iff x < p -> rej = (2^381 - p) / 2^381 < 1/2
    rej_u = Fraction((1 << 255) - (BLS_R - 1), 1 << 255)
    rej_r = Fraction((1 << 255) - BLS_R, 1 << 255)
    rej_p = Fraction((1 << 381) - BLS_P, 1 << 381)
    if not (rej_u < Fraction(1, 2) and rej_r < Fraction(1, 2) and rej_p < Fraction(1, 2)):
        raise ValueError("Rejection probability >= 1/2")
    sampler_abort_ub = (
        L * (rej_u ** r_max)
        + 4 * (rej_r ** r_max)
        + L * (rej_p ** r_max)
        + Fraction(1, BLS_P ** L)
    )

    p_succ_lb = p_gen - exp_fp_ub - zero_loss_ub - sampler_abort_ub
    if not (p_succ_lb >= Fraction(450029, 1000000) > Fraction(39, 100)):
        raise ValueError("Certified probability below 0.450029")
    return {
        "lam_float": float(lam),
        "eps_cert_ub_float": float(eps_cert),
        "p_gen_lb_float": float(p_gen),
        "exp_fp_ub_float": float(exp_fp_ub),
        "zero_loss_ub_float": float(zero_loss_ub),
        "sampler_abort_ub_float": float(sampler_abort_ub),
        "p_succ_lb_float": float(p_succ_lb),
        "p_succ_lb_floor6": (p_succ_lb.numerator * 1000000 // p_succ_lb.denominator) / 1000000.0,
        "exceeds_0_39": p_succ_lb >= Fraction(39, 100),
    }


# =============================================================================
# 3. Conservative Analytical Scalar AArch64 Cost Profile (F1-F6 Closed)
# =============================================================================
@dataclass(frozen=True)
class ScalarAArch64Profile:
    shard_log2_words: int = 28          # 2^28 words = 2 GiB/bank (separate 15 GiB twiddle scratch)
    l1_log2_ptrs: int = 28              # 2^28 bank handles = 2 GiB per L1 descriptor array
    gt_shard_log2_recs: int = 21        # 2^21 * 608B = 1.1875 GiB <= 2 GiB per GT bank
    k_primes: int = 15                  # 15 certified 61-bit Proth primes
    two_adicity: int = 50               # 2^50 | q_j - 1
    rec_bytes: int = 64                 # 48B Fp key + 16B signed index (evenly divides 2 GiB)
    fp_bytes: int = 64                  # Padded 8-word (64B) Fp element (zero bank straddling!)
    gt_rec_bytes: int = 608             # 576B uncompressed canonical Fp12 + 32B h_canon
    radix_passes_fp: int = 24           # 24 x 16b = 384 >= 381 bits
    radix_passes_gt: int = 288          # 288 x 16b = 4,608 >= 4,572 bits

    # Line-by-line derived analytical scalar AArch64 instruction upper bounds:
    ir_bfly_r2: int = 36                # 21 scalar insns + 15 Ir outer loop / addr margin
    ir_ntt_elem_oh: int = 120           # Per-element mont-in + bitrev + twiddle-build + inv-scale + mont-out + zero-pad
    ir_trans_only_h2: int = 120         # 1 banked rd (20) + 1 banked wr (20) + 128b index swap (40) + loop (40)
    ir_trans_twid_h2: int = 170         # 120 + 2x mont61 (40) + row-step update (10)
    ir_2d_carry_h2: int = 100           # 2 banked rd (40) + 1 banked wr (20) + add/csel (10) + 128b idx (30)
    ir_pw_mul_h2: int = 100             # 2 banked rd (40) + 1 banked wr (20) + mont61 (20) + loop (20)
    ir_pw_ratmerge_h2: int = 220        # 4 banked rd (80) + 2 banked wr (40) + 3x mont61 (60) + add/loop (40)
    ir_fwd_modq_h2: int = 2100          # 1 banked 6-limb rd (60) + 15x Horner (1650) + 15 banked wr (300) + ctrl (90)
    ir_crt_modp_h2: int = 4500          # 15 banked rd (300) + 15 inv-muls (375) + 15x14 MAC (1500) + mod Q (400) + mod p (1725) + wr/ctrl (200)
    ir_fp_addsub_h2: int = 180          # 2 banked 6-limb rd + 1 banked wr + 6-limb add/sub mod p
    ir_pack_rec64_h2: int = 120         # Serialize 6-limb Fp + 128b signed idx + filter unique b_j==0 in List B
    ir_fp_mul: int = 750                # 6-limb Fp mul (~2x pinned blst_fp_mul = 383 Ir)
    ir_scalar_mul_r: int = 350          # 4-limb modular mul mod r
    ir_scalar_inv_r: int = 180000       # Fermat b^(r-2) mod r (<= 510 * 350 = 178,500 Ir)
    ir_gt_mul: int = 23000              # Pinned blst_fp12_mul = 22,996 Ir rounded up
    ir_frob: int = 15000                # Fp12 Frobenius endomorphism (10 Fp muls + cached constants)
    ir_gt_exp: int = 510 * 23000 + 20000            # 11,750,000 Ir: plain 255-bit binary sq-and-mul + loop ctrl
    ir_orbit_leaf: int = 22 * 15000 + 360 * 23000 + 500 * 600  # 8,910,000 Ir: all 354 literal muls + 500 Fp12 adds
    ir_radix64_h2: int = 200            # 16-bit LSD radix pass (count + hist + scatter) over 64B records via banked RAM
    ir_radix608_h2: int = 1000          # 16-bit LSD radix pass over 608B records via banked RAM
    ir_merge_64b_h2: int = 150          # Sorted 64B banked merge scan (lazy equal-key Cartesian runs)
    ir_bsearch_608b_h2: int = 750       # Banked 72-word comparison probe (word 71..0)
    ir_tbl_rec_build: int = 500         # Initial 608B banked write + h_c = h_0 * p^{s*} bookkeeping
    # Explicitly itemized cold-start setup + online param construction + validation + pairings + output:
    #   online r-1 factor + omega_d + 15 Proth primes/roots: 100,000,000
    #   input decode & subgroup validation ([r]Q=O, z^r=1):   25,000,000
    #   setup pairing g = e(P0, Q) (Miller + binary hard FE): 60,000,000
    #   bounded rejection sampling (116 * 64 draws max):       5,000,000
    #   4 initial GT base exps (U_A, V_A, U_B, V_B) + mul:    47,023,000
    #   final [a]P0 + e(P,Q)=z pairing check + JSON encode:   66,000,000
    #   subtotal = 303,023,000 -> conservatively rounded up to 350,000,000 Ir
    ir_setup_val_final: int = 350000000


PROF_RECP = ScalarAArch64Profile()


# =============================================================================
# 4. Exact Full-Stage NTT & Literal Unfused Bailey Routing Cost Functions
# =============================================================================
@lru_cache(maxsize=None)
def ntt_linear_cost(op_len: int, prof: ScalarAArch64Profile) -> Tuple[int, int, int, bool]:
    """Exact integer Ir cost of ONE linear NTT (FULL log2 stages + per-elem overhead + literal unfused Bailey)."""
    m = ceil_pow2(op_len)
    out_len = 2 * m
    log_out = out_len.bit_length() - 1
    if log_out <= prof.two_adicity:
        bfly_ir = (out_len // 2) * log_out * prof.ir_bfly_r2 + out_len * prof.ir_ntt_elem_oh
        if log_out <= prof.shard_log2_words:
            return bfly_ir, 0, out_len, False
        # Literal 2-factor Bailey (matches ntt_bailey_2factor): 1 twiddled + 2 untwiddled transposes
        route_ir = out_len * (1 * prof.ir_trans_twid_h2 + 2 * prof.ir_trans_only_h2)
        return bfly_ir, route_ir, out_len, False

    log_N1 = prof.two_adicity - 1
    log_N2 = (m.bit_length() - 1) - log_N1
    if log_N2 < 1:
        log_N2 = 1
        log_N1 = (m.bit_length() - 1) - 1
    if not (log_N1 + 1 <= prof.two_adicity and log_N2 + 1 <= prof.two_adicity):
        raise ValueError("2D linear NTT dimensions exceed two-adicity")
    grid = 4 * m
    bfly_ir = (grid // 2) * (log_N1 + log_N2 + 2) * prof.ir_bfly_r2 + grid * (2 * prof.ir_ntt_elem_oh)
    # Literal unfused 4-factor 2D Bailey (matches crt15_bailey.py 1-to-1): 2 twiddled + 5 untwiddled transposes
    route_ir = grid * (2 * prof.ir_trans_twid_h2 + 5 * prof.ir_trans_only_h2)
    return bfly_ir, route_ir, grid, True


@lru_cache(maxsize=None)
def ntt_cyclic_cost(B: int, prof: ScalarAArch64Profile) -> Tuple[int, int, int, bool]:
    """Exact integer Ir cost of ONE cyclic NTT mod (X^B - 1) (FULL stages + literal unfused Bailey)."""
    if not (B >= 2 and (B & (B - 1)) == 0):
        raise ValueError("Cyclic NTT size must be power of two >= 2")
    log_B = B.bit_length() - 1
    if log_B <= prof.two_adicity:
        bfly_ir = (B // 2) * log_B * prof.ir_bfly_r2 + B * prof.ir_ntt_elem_oh
        if log_B <= prof.shard_log2_words:
            return bfly_ir, 0, B, False
        route_ir = B * (1 * prof.ir_trans_twid_h2 + 2 * prof.ir_trans_only_h2)
        return bfly_ir, route_ir, B, False

    log_N1 = prof.two_adicity - 1
    log_N2 = log_B - log_N1
    if log_N2 < 1:
        log_N2 = 1
        log_N1 = log_B - 1
    if not (log_N1 + 1 <= prof.two_adicity and log_N2 <= prof.two_adicity):
        raise ValueError("2D cyclic NTT dimensions exceed two-adicity")
    grid = 2 * B
    bfly_ir = (grid // 2) * (log_N1 + 1 + log_N2) * prof.ir_bfly_r2 + grid * (2 * prof.ir_ntt_elem_oh)
    route_ir = grid * (2 * prof.ir_trans_twid_h2 + 5 * prof.ir_trans_only_h2)
    return bfly_ir, route_ir, grid, True


@lru_cache(maxsize=None)
def poly_merge_cost(op_len: int, prof: ScalarAArch64Profile) -> Tuple[int, int]:
    """Cost of merging two constant-1 split nodes (N1, Dt1) and (N2, Dt2) of degree op_len."""
    cf, rf, grid, is_2d = ntt_linear_cost(op_len, prof)
    carry = (4 * op_len * prof.ir_2d_carry_h2) if is_2d else 0
    comp_ntt = prof.k_primes * (6 * cf + grid * prof.ir_pw_ratmerge_h2 + carry)
    route_ntt = prof.k_primes * (6 * rf)
    conv = 4 * op_len * prof.ir_fwd_modq_h2 + 4 * op_len * prof.ir_crt_modp_h2
    shift_adds = 4 * op_len * prof.ir_fp_addsub_h2
    return comp_ntt + conv + shift_adds, route_ntt


def subproduct_tree_cost_exact(D_eff: int, prof: ScalarAArch64Profile) -> Tuple[int, int]:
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


def newton_inv_cost_B(B: int, prof: ScalarAArch64Profile) -> Tuple[int, int]:
    """Exact integer Ir cost of Newton inversion D(X)^(-1) mod X^B."""
    tot_c, tot_r = 0, 0
    n = 1
    while n < B:
        cf1, rf1, g1, is2d_1 = ntt_cyclic_cost(2 * n, prof)
        carry1 = (2 * n * prof.ir_2d_carry_h2) if is2d_1 else 0
        s1_c = (
            prof.k_primes * (3 * cf1 + g1 * prof.ir_pw_mul_h2 + carry1)
            + 3 * n * prof.ir_fwd_modq_h2
            + n * prof.ir_crt_modp_h2
            + n * prof.ir_fp_addsub_h2
        )
        s1_r = prof.k_primes * (3 * rf1)

        cf2, rf2, g2, is2d_2 = ntt_linear_cost(n, prof)
        carry2 = (2 * n * prof.ir_2d_carry_h2) if is2d_2 else 0
        s2_c = (
            prof.k_primes * (3 * cf2 + g2 * prof.ir_pw_mul_h2 + carry2)
            + 2 * n * prof.ir_fwd_modq_h2
            + n * prof.ir_crt_modp_h2
        )
        s2_r = prof.k_primes * (3 * rf2)

        tot_c += s1_c + s2_c
        tot_r += s1_r + s2_r
        n *= 2
    return tot_c, tot_r


def series_expansion_cost(D_eff: int, M: int, prof: ScalarAArch64Profile) -> Tuple[int, int, int, int]:
    """Two-sided palindromic streaming cost for Lists A & B (indep4, independent D_A and D_B)."""
    B = ceil_pow2(D_eff)
    if not (D_eff + 1 < B):
        raise ValueError("Require D_eff + 1 < B")
    M_pos = (M + 1) // 2
    M_neg = M // 2
    K_pos = ceil_div(M_pos, B)
    K_neg = ceil_div(M_neg, B)
    K_per_list = K_pos + K_neg
    s2_per_list = max(0, K_pos - 1) + max(0, K_neg - 1)

    cf_lin, rf_lin, g_lin, is2d_lin = ntt_linear_cost(B, prof)
    carry_lin = (2 * B * prof.ir_2d_carry_h2) if is2d_lin else 0

    cf_cyc, rf_cyc, g_cyc, is2d_cyc = ntt_cyclic_cost(B, prof)
    carry_cyc = (B * prof.ir_2d_carry_h2) if is2d_cyc else 0

    tot_c, tot_r = 0, 0
    tot_c += 2 * (B * prof.ir_fwd_modq_h2 + prof.k_primes * cf_lin)
    tot_r += 2 * (prof.k_primes * rf_lin)
    if s2_per_list > 0:
        tot_c += 2 * ((D_eff + 1) * prof.ir_fwd_modq_h2 + prof.k_primes * cf_cyc)
        tot_r += 2 * (prof.k_primes * rf_cyc)

    K_tot = 2 * K_per_list
    tot_c += K_tot * (
        D_eff * prof.ir_fwd_modq_h2
        + prof.k_primes * (2 * cf_lin + g_lin * prof.ir_pw_mul_h2 + carry_lin)
        + B * prof.ir_crt_modp_h2
    )
    tot_r += K_tot * (prof.k_primes * 2 * rf_lin)

    tot_c += 2 * D_eff * prof.ir_fp_addsub_h2

    s2_tot = 2 * s2_per_list
    if s2_tot > 0:
        tot_c += s2_tot * (
            B * prof.ir_fwd_modq_h2
            + prof.k_primes * (2 * cf_cyc + g_cyc * prof.ir_pw_mul_h2 + carry_cyc)
            + D_eff * prof.ir_crt_modp_h2
            + D_eff * prof.ir_fp_addsub_h2
        )
        tot_r += s2_tot * (prof.k_primes * 2 * rf_cyc)
    return tot_c, tot_r, K_pos, K_neg


# =============================================================================
# 5. Exact Arbitrary-Precision Integer 6-Phase RAM Schedule (RAM1-RAM5 Closed)
# =============================================================================
def exact_h2_bytes_word_or_64b(data_bytes: int, prof: ScalarAArch64Profile) -> int:
    """Exact integer bytes for aligned word/64B array + 2-level bank descriptor tables."""
    if data_bytes <= 0:
        return 0
    bank_bytes = (1 << prof.shard_log2_words) * 8  # 2 GiB (evenly divisible by 8B and 64B!)
    l1_fanout = 1 << prof.l1_log2_ptrs             # 2^28 handles = 2 GiB
    n_banks = ceil_div(data_bytes, bank_bytes)
    n_l1 = ceil_div(n_banks, l1_fanout)
    return data_bytes + n_banks * 8 + n_l1 * 8


def exact_h2_bytes_gt608(n_records: int, prof: ScalarAArch64Profile) -> int:
    """Exact integer bytes for 608-byte GT records using 2^21-record (1.1875 GiB <= 2 GiB) banks."""
    if n_records <= 0:
        return 0
    recs_per_bank = 1 << prof.gt_shard_log2_recs
    l1_fanout = 1 << prof.l1_log2_ptrs
    n_banks = ceil_div(n_records, recs_per_bank)
    n_l1 = ceil_div(n_banks, l1_fanout)
    return n_records * prof.gt_rec_bytes + n_banks * 8 + n_l1 * 8


def compute_ram_schedule_exact(d: int, M: int, B: int, prof: ScalarAArch64Profile) -> Dict[str, int]:
    """Complete 6-phase concurrent live-buffer RAM schedule in exact Python integers
    with padded 64B Fp elements (zero bank straddling) and separate Phase-1 double buffers."""
    n_orb_H = d // 12
    # Fixed scratch: 15 primes x 2^27 twiddle words (15 GiB) + 1 MiB radix hist + 1 MiB code/stack
    fixed_scratch = prof.k_primes * (1 << (prof.shard_log2_words - 1)) * 8 + (2 << 20)

    tbl_live = exact_h2_bytes_gt608(n_orb_H, prof)
    # Separate primary + ping-pong buffers for Phase 1 radix sort (closes RAM3)
    tbl_sort_double = 2 * tbl_live
    list_one = exact_h2_bytes_word_or_64b(M * prof.rec_bytes, prof)

    # Phase 1: Build & 288-pass double-buffered LSD radix sort of 608B canonical {g^h} table
    p1 = tbl_sort_double + fixed_scratch

    # Phase 2: Subproduct tree DFS (2nd tree while List A retained):
    #   6*B padded 64B Fp poly stack (DFS holds <= 2x root size for N & Dt plus merge outputs)
    #   + NTT scratch: 2 linear grids (2 * 4B * 8B = 64B) + 15-prime CRT residue buffers (2 * 15 * 8B) + 32B transpose ping-pong
    tree_polys = 6 * B * prof.fp_bytes
    tree_ntt = (64 + 2 * prof.k_primes * 8 + 32) * B
    p2 = tbl_live + list_one + exact_h2_bytes_word_or_64b(tree_polys + tree_ntt, prof) + fixed_scratch

    # Phase 3: Newton inversion D^(-1) mod X^B while List A retained:
    #   3*B padded 64B Fp polys (D, I, scratch) + 1 linear grid (32B) + transpose ping-pong (32B) + 15-prime CRT buf (15*8B) + extra (32B)
    newt_buf = 3 * B * prof.fp_bytes + (64 + prof.k_primes * 8 + 32) * B
    p3 = tbl_live + list_one + exact_h2_bytes_word_or_64b(newt_buf, prof) + fixed_scratch

    # Phase 4: Two-sided half-size cyclic streaming + cached 15-prime NTTs of I (4B*8B/prime) and D (2B*8B/prime):
    #   5*B padded 64B Fp polys (N, D, I, R_t, F_t) + cached NTTs + active linear grid & transpose ping-pong
    cache_I = prof.k_primes * 4 * B * 8
    cache_D = prof.k_primes * 2 * B * 8
    stream_buf = 5 * B * prof.fp_bytes + cache_I + cache_D + (64 + prof.k_primes * 8) * B
    p4 = tbl_live + 2 * list_one + exact_h2_bytes_word_or_64b(stream_buf, prof) + fixed_scratch

    # Phase 5: 24-pass full-key double-buffered 64B banked radix sort of Lists A & B (PEAK)
    p5 = tbl_live + 4 * list_one + fixed_scratch

    # Phase 6: Sorted merge scan + binary search in 608B {g^h} table
    p6 = tbl_live + 2 * list_one + fixed_scratch

    peak = max(p1, p2, p3, p4, p5, p6)
    return {
        "phase1_tbl_sort": p1,
        "phase2_tree_dfs": p2,
        "phase3_newton": p3,
        "phase4_streaming": p4,
        "phase5_list_sort": p5,
        "phase6_verify": p6,
        "peak_bytes": peak,
    }


# =============================================================================
# 6. Complete recp Ledger Evaluator
# =============================================================================
def evaluate_recp_headline(
    d: int = HEADLINE_D,
    M: int = HEADLINE_M,
    L: int = HEADLINE_L,
    prof: ScalarAArch64Profile = PROF_RECP,
) -> Dict:
    crt = verify_crt15_primes()
    div_info = verify_r_minus_1_and_headline()
    prob = certify_unconditional_probability(d, M, L)

    D_eff = L * d
    B = ceil_pow2(D_eff)
    max_2d_B = 1 << (2 * (prof.two_adicity - 1))
    if B > max_2d_B:
        raise ValueError("B exceeds 2D NTT capacity")
    crt_need = 2 * B * (BLS_P - 1) * (BLS_P - 1)
    if crt_need >= crt["prod"]:
        raise ValueError("CRT capacity exceeded")
    crt_need_bits = math.log2(crt_need)
    crt_headroom_bits = crt["capacity_bits"] - crt_need_bits

    # 1. Orbit leaves for Lists A and B (indep4)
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

    # 3. Newton inversions (2 independent inversions mod X^B)
    c_newt, r_newt = newton_inv_cost_B(B, prof)
    c_newt *= 2
    r_newt *= 2

    # 4. Two-sided half-size cyclic series expansion
    c_ser, r_ser, K_pos, K_neg = series_expansion_cost(D_eff, M, prof)

    # 5. Record packing + unique b_j==0 omission + 24-pass 64B banked LSD radix sort + merge scan
    ir_sort = (2 * M) * (
        prof.ir_pack_rec64_h2
        + prof.radix_passes_fp * prof.ir_radix64_h2
        + prof.ir_merge_64b_h2
    )

    # 6. Full-key 288-pass 608B canonical {g^h} table build & sort
    n_orb_H = d // 12
    ir_verify_tbl = n_orb_H * (
        prof.ir_gt_exp
        + 11 * prof.ir_frob
        + 11 * prof.ir_bsearch_608b_h2
        + 3 * prof.ir_scalar_mul_r
        + prof.ir_tbl_rec_build
        + prof.radix_passes_gt * prof.ir_radix608_h2
    )

    # 7. Candidate verification (verify_cap = 1; worst-case binary search probes = bit_length(n_orb_H))
    n_bsearch_probes = n_orb_H.bit_length()
    ir_verify_cands = HEADLINE_VERIFY_CAP * (
        2 * prof.ir_gt_exp
        + prof.ir_gt_mul
        + 11 * prof.ir_frob
        + 11 * prof.ir_bsearch_608b_h2
        + prof.ir_scalar_inv_r
        + 4 * prof.ir_scalar_mul_r
        + n_bsearch_probes * prof.ir_bsearch_608b_h2
    )

    # 8. Explicit itemized cold-start setup, online param construction, validation, pairings, and output
    ir_setup_final = prof.ir_setup_val_final

    ir_route = r_tree + r_newt + r_ser
    total_ir = (
        ir_leaves + c_tree + c_newt + c_ser + ir_route
        + ir_sort + ir_verify_tbl + ir_verify_cands + ir_setup_final
    )
    ram = compute_ram_schedule_exact(d, M, B, prof)

    # Exact integer claim checks (zero floating-point logarithms!)
    # total_ir / 20000 <= 2^(95.5) <=> total_ir^2 <= 20000^2 * 2^191
    within_claim_exact = (total_ir * total_ir) <= (C_REF_FP12 * C_REF_FP12) * (1 << 191)
    preproc_ir = ir_verify_tbl + ir_setup_final
    ram_within_claim_exact = log2_upper_frac(ram["peak_bytes"], 1, prec_bits=40) <= Fraction(96857340, 1000000)
    preproc_within_claim_exact = log2_upper_frac(preproc_ir, C_REF_FP12, prec_bits=40) <= Fraction(82328805, 1000000)

    log2_ir = math.log2(total_ir)
    score_recp = math.log2(total_ir / float(C_REF_FP12))
    preproc_log2_ceil6 = math.ceil(math.log2(preproc_ir / float(C_REF_FP12)) * 1000000) / 1000000.0
    ram_log2_ceil6 = math.ceil(math.log2(ram["peak_bytes"]) * 1000000) / 1000000.0

    return {
        "d": d,
        "d_log2": div_info["d_log2"],
        "M": M,
        "M_log2": round(math.log2(M), 6),
        "L": L,
        "D_eff": D_eff,
        "D_eff_log2": round(math.log2(D_eff), 6),
        "B": B,
        "B_log2": B.bit_length() - 1,
        "K_pos": K_pos,
        "K_neg": K_neg,
        "K_per_list": K_pos + K_neg,
        "verify_cap": HEADLINE_VERIFY_CAP,
        "sampler_r_max": SAMPLER_R_MAX,
        "crt_capacity_bits": round(crt["capacity_bits"], 6),
        "crt_need_bits_ceil6": math.ceil(crt_need_bits * 1000000) / 1000000.0,
        "crt_headroom_bits_floor6": math.floor(crt_headroom_bits * 1000000) / 1000000.0,
        "max_mont_inter_bits": crt["max_mont_inter_bits"],
        "eligible_divisors_12": div_info["eligible_divisors_12"],
        "omega_d_hex": div_info["omega_d_hex"],
        "probability": prob,
        "total_ir_str": str(total_ir),
        "log2_ir_float": round(log2_ir, 6),
        "time_log2_float": round(score_recp, 6),
        "claimed_time_log2": CLAIM_SCORE,
        "reserve_bits_float": round(CLAIM_SCORE - score_recp, 6),
        "within_claim_exact": within_claim_exact,
        "ram_preproc_within_claim_exact": ram_within_claim_exact and preproc_within_claim_exact,
        "preprocessing_log2_ceil6": preproc_log2_ceil6,
        "memory_log2_bytes_ceil6": ram_log2_ceil6,
        "nonuniform_advice_log2_bytes": 0.0,
        "ram_peak_bytes_str": str(ram["peak_bytes"]),
        "ram_phases_log2_ceil4": {k: math.ceil(math.log2(v) * 10000) / 10000.0 for k, v in ram.items()},
        "breakdown_log2_ir": {
            "leaves_orbit": round(math.log2(ir_leaves), 4),
            "subprod_tree": round(math.log2(c_tree), 4),
            "newton_inv": round(math.log2(c_newt), 4),
            "series_exp": round(math.log2(c_ser), 4),
            "bailey_route": round(math.log2(ir_route), 4),
            "radix_sort": round(math.log2(ir_sort), 4),
            "verify_tbl": round(math.log2(ir_verify_tbl), 4),
            "verify_cands": round(math.log2(ir_verify_cands), 4),
            "setup_final": round(math.log2(ir_setup_final), 4),
        },
        "breakdown_pct": {
            "leaves_orbit": round(100.0 * ir_leaves / total_ir, 3),
            "subprod_tree": round(100.0 * c_tree / total_ir, 3),
            "newton_inv": round(100.0 * c_newt / total_ir, 3),
            "series_exp": round(100.0 * c_ser / total_ir, 3),
            "bailey_route": round(100.0 * ir_route / total_ir, 3),
            "radix_sort": round(100.0 * ir_sort / total_ir, 3),
            "verify_tbl": round(100.0 * ir_verify_tbl / total_ir, 3),
        },
    }
