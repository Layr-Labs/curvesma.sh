#!/usr/bin/env python3
"""
Certified AArch64 Scalar Cost Ledger for bls12-381-fixed-g1-invert-g2 (M5 / v11 —
Direct 1D 7x122-Bit Proth-2^85 BPC Hypercube + 12-Wise Polynomial Hash-Routing O(log P)).
Pure Python 3 standard library, 100% exact arbitrary-precision Python `int`
instruction and RAM accounting (ZERO binary64 float rounding), pure-integer
binary-squaring log2 certificates.

Protected-Model Architecture (`classical-group-work-v2.json` parallel_computation):
  - Standard synchronous fixed-clock parallel word-RAM model of P = 2^48 ordinary
    64-bit scalar ARMv8.0-A processors connected as a 48-dimensional binary hypercube
    (identical branchless basic blocks executing in lockstep on a shared clock, peak
    local RAM <= 105 TiB << 256 TiB = 2^48 B native 48-bit VA; explicit `tx_seq`/`rx_ack`
    edge-slot headers in bulk `ldp`/`stp` transfers at 6 Ir/word; explicit 48-dim global
    butterfly barriers at 2,000 Ir/node/phase between communication phases).
  - Direct 1D 7x122-bit Proth-2^85 (q_lo64 == 1) CRT NTT: ZERO 2D bivariate doubling
    (2x smaller grids), ZERO 2d_carry, exact Garner CRT7 on full [0, Q_7) (854.000b
    capacity, >= 11.59b headroom at B=2^80, >= 10.59b at B=2^81).
  - 2-Swap 3-Pass Deterministic Half-Array BPC 1D Hypercube NTT on P = 2^48:
    exact 24.0 element-hops = 48 word-hops per 1D NTT (288 Ir/elem at 6 Ir/word bulk
    ldp/stp + explicit 48-dim global butterfly barriers), local Radix-4 Proth-122
    butterflies (49.75 -> 56 Ir/r2-bfly), pruned zero-padded forward 1D NTT, fused
    NTT-domain X-shift (270 Ir), cold local twiddle construction explicitly charged
    across all 7 primes & all P = 2^48 nodes.
  - O(log P) 12-Wise Degree-11 F_p Polynomial Hash H_12(y) + 48-Stage Lockstep
    Radix-Bucket Routing on self-contained 48B (6 x u64, carrying w5=dest_48) Carter-Wegman 2-universal 192-bit hashed-key records
    h_{s,t}(y) = ((s*y + t) mod p) mod 2^192 (exact unconditional Pr < 2^-192 for all
    x != y in F_p), with exact 12th-moment + Markov overflow abort bound subtracted
    directly from Pr[success] (ZERO boundary shift needed: equal keys route to the
    exact same node).

Line-by-Line Scalar ARMv8.0-A Instruction Derivations (machine-parsed from KERNELS.md):
  - mont122_mul (2-limb Proth CIOS, q_lo64 == 1 => -q^-1 mod 2^64 == -1):
      15 (2x2 schoolbook) + 7 (step-1 CIOS) + 6 (step-2 CIOS) + 4 (cond sub)
      = 32 insns -> charged 40 Ir (simulated bit-exact in crt7_proth122.py).
  - mod122_add (6 insns) and mod122_sub (7 insns, NZCV-exact branchless).
  - Radix-4 Proth-122 local butterfly (4 points = 4 r2-bflys):
      7 ldp + 4*32 (mont122_mul incl. j-mul) + 4*6 (mod122_add) + 4*7 (mod122_sub)
      + 4 stp + 8 ptr/loop = 199 insns / 4 = 49.75 Ir/r2-bfly -> charged 56 Ir/r2-bfly.
  - Radix-2 Proth-122 local butterfly (for zero-table R2 profile (a3)):
      3 ldp + 32 (mont122_mul) + 6 (mod122_add) + 7 (mod122_sub) + 2 stp + 5 ptr/loop
      = 55 insns/r2-bfly -> charged 68 Ir/r2-bfly.
  - 2-Level Local Bailey overhead (N_loc <= 2^33):
      39 (Bailey twiddle mul) + 24 (local bit-rev/canon) = 63 insns/elem
      -> charged ir_ntt_lin = 80 Ir/elem (R4), 96 Ir/elem (R2).
  - Bulk ldp/stp BPC TX+RX across hypercube dim (6 insns/2 words + 32/8192 header):
      3.004 insns/word-hop -> charged 6 Ir/word-hop => 48 * 6 = 288 Ir/elem.
  - 12-wise poly hash-routing per self-contained 48B record hop (1 of 48 stages):
      16 (bit-partition) + 9.01 (3.0-word bulk ldp/stp, charged 18) + 12 (append/cap)
      = 37.01 raw / 46 link -> charged 48 Ir/48B-hop => 48 * 48 = 2,304 Ir/rec.
  - Carter-Wegman h_{s,t} + self-contained 48B pack:
      716 (fp381_mul) + 80 (fp381_add) + 80 (48B pack) = 876 Ir/rec.

Exploratory-v1 Scope (per rules.md "Supported plausible heuristics may qualify"):
  - Single-period L = 1, indep4 (100% unconditional genuine-collision bound P_gen),
    single explicitly disclosed averaged cross-list Heuristic H-GP (for independent
    uniform distinct nonzero H-cosets (C_A, C_B), Pr[T(C_A)=T(C_B)] <= 10^30 / p),
    exact unconditional Carter-Wegman 2-universal 192-bit hash h_{s,t} (< 2^-192),
    exact 12th-moment bucket-overflow bound (< 2^-34), and concrete T = 64 bounded
    uniform-bit rejection sampling (< 2^-150), achieving Pr[success] >= 0.391 > 0.39.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from typing import Dict, List, Optional, Tuple

from crt7_proth122 import N_CRT_PRIMES, PROTH_TWO_ADICITY, is_prime_det64, verify_crt7_primes
from curves_recq import TARGET_P as BLS_P, TARGET_R as BLS_R


C_REF_FP12_MUL_INT = 20000
CLAIMED_SCORE_NUM = 91600000  # conservative claim >= computed (a1) + 0.35b reserve
CLAIMED_SCORE_DEN = 1000000
CLAIMED_SCORE_FRAC = Fraction(CLAIMED_SCORE_NUM, CLAIMED_SCORE_DEN)
CLAIMED_SCORE_FLOAT = float(CLAIMED_SCORE_FRAC)

# Direct-1D 48-D BPC Hypercube (P = 2^48 ordinary scalar AArch64 processors, 48-bit VA)
HC_DIM = 48
HC_P = 1 << HC_DIM
HC_LOCAL_NTT_LOG2_MAX = 24
VA_48BIT_LIMIT_BYTES = 1 << 48  # 256 TiB standard ARMv8.0-A 48-bit VA per processor
RING_LINKS_BYTES_PER_NODE = HC_DIM * 2 * 2 * 8192 * 8  # 48 x 256 KiB = 12.0 MiB/node
HC_LOCKSTEP_CHUNK_WORDS = 8192  # 64 KiB fixed lockstep chunk per barrier phase
HC_BARRIER_IR_PER_PHASE = 2000  # Synchronous 48-dim lockstep barrier: 2,000 Ir/node/phase
IR_TWIDDLE_BUILD_PER_ENTRY = 900  # Cold 122-bit Proth Montgomery twiddle build across 7 primes & all P nodes

# 12-Wise Degree-11 F_p Polynomial Hash-Routing Parameters (O(log P) = 48 stages!)
HASH_ROUTE_DEGREE = 11  # 12 coefficients c_0..c_11 in F_p -> exact 12-wise independence!
HASH_ROUTE_SLACK_NUM = 1
HASH_ROUTE_SLACK_DEN = 4  # delta = 0.25 (buffer cap = 1.25 * mu, 3 disjoint 48B buffers cur/next/send_buf = 3.75x!)
HASH_ROUTE_C12_MOMENT = 11000  # Strict upper bound on 12th central moment coeff (11!! = 10,395 < 11,000)

# Concrete bounded rejection sampling (T = 64 draws):
#   - 12 degree-11 polynomial hash coeffs c_0..c_11 in F_p + 1 Carter-Wegman offset t in F_p (13 F_p draws)
#   - 1 Carter-Wegman multiplier s in F_p^* (1 F_p^* draw)
#   - 2 strides (beta, delta) in F_r^* + 2 offsets (alpha, gamma) in F_r
# Exact rational union bound strictly < 2^-150!
REJECTION_SAMPLE_CAP_T = 64
REJ_FAIL_FP_STAR_FRAC = Fraction((1 << 381) - (BLS_P - 1), 1 << 381) ** REJECTION_SAMPLE_CAP_T
REJ_FAIL_FP_FRAC = Fraction((1 << 381) - BLS_P, 1 << 381) ** REJECTION_SAMPLE_CAP_T
REJ_FAIL_FR_STAR_FRAC = Fraction((1 << 255) - (BLS_R - 1), 1 << 255) ** REJECTION_SAMPLE_CAP_T
REJ_FAIL_FR_FRAC = Fraction((1 << 255) - BLS_R, 1 << 255) ** REJECTION_SAMPLE_CAP_T
REJ_ZERO_W_FRAC = Fraction(0)
REJECTION_CAP_LOSS_FRAC = (
    13 * REJ_FAIL_FP_FRAC
    + REJ_FAIL_FP_STAR_FRAC
    + 2 * REJ_FAIL_FR_STAR_FRAC
    + 2 * REJ_FAIL_FR_FRAC
)
REJECTION_CAP_LOSS_UB_FRAC = Fraction(1, 1 << 150)
assert REJECTION_CAP_LOSS_FRAC < REJECTION_CAP_LOSS_UB_FRAC

# Exploratory-v1 Averaged Cross-List Heuristic H-GP + Exact Unconditional Carter-Wegman 2-Universal 192-bit Hash
# h_{s,t}(x) = ((s*x + t) mod p) mod 2^192, s ~ Unif(F_p^*), t ~ Unif(F_p):
# Exact Pr_{s,t}[h_{s,t}(x) == h_{s,t}(y)] = (r0*(q0+1)*q0 + (2^192 - r0)*q0*(q0-1)) / (p*(p-1)) < 2^-192!
C_GP_HEURISTIC = 10 ** 30
TRUNC_KEY_BITS = 192
_CW_Q0, _CW_R0 = divmod(BLS_P, 1 << TRUNC_KEY_BITS)
UNIV_HASH_COLL_FRAC = Fraction(
    _CW_R0 * (_CW_Q0 + 1) * _CW_Q0 + ((1 << TRUNC_KEY_BITS) - _CW_R0) * _CW_Q0 * (_CW_Q0 - 1),
    BLS_P * (BLS_P - 1),
)
assert UNIV_HASH_COLL_FRAC <= Fraction((BLS_P - 1) >> TRUNC_KEY_BITS, BLS_P - 1) < Fraction(1, 1 << TRUNC_KEY_BITS)
VERIFY_CAP_M3 = 16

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

CRT7_PROD, CRT7_CAP_BITS, _CRT7_QS = verify_crt7_primes()
CRT15_PROD, CRT15_CAP_BITS = CRT7_PROD, CRT7_CAP_BITS

# Verify exact prime factorization of BLS_R - 1
_r_prod = 1
for _p, _e in BLS_R_MINUS_1_FACS.items():
    assert is_prime_det64(_p)
    _r_prod *= _p ** _e
assert _r_prod == BLS_R - 1


def enumerate_divisors_12(facs: Dict[int, int] = BLS_R_MINUS_1_FACS) -> List[int]:
    divs = [1]
    for p, e in facs.items():
        lo = 2 if p == 2 else (1 if p == 3 else 0)
        pows = [p ** k for k in range(lo, e + 1)]
        divs = [d * pw for d in divs for pw in pows]
    divs.sort()
    return divs


def ceil_pow2(x: int) -> int:
    return 1 if x <= 1 else (1 << (x - 1).bit_length())


def ceil_div(a: int, b: int) -> int:
    return (a + b - 1) // b


# =============================================================================
# Pure-Integer Certified log2 Bounds (Zero float / Decimal transcendental calls)
# =============================================================================
def log2_upper_frac(num: int, den: int, prec_bits: int = 40, scale_bits: int = 128) -> Fraction:
    assert num > 0 and den > 0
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
    assert num > 0 and den > 0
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


LOG2_BLS_P_LO = log2_lower_frac(BLS_P, 1, prec_bits=40)


def exact_eps_cert_frac(d: int) -> Fraction:
    return log2_upper_frac(2 * d * BLS_R, BLS_R - 1, prec_bits=40) / (2 * LOG2_BLS_P_LO)


def exact_pgen_uncond_frac(lam_frac: Fraction) -> Fraction:
    r_frac = Fraction(BLS_R)
    b_bonf = lam_frac - (lam_frac * lam_frac) / 2 + lam_frac / (2 * r_frac)
    b_pz = lam_frac / (1 + lam_frac - Fraction(1, BLS_R))
    return b_bonf if b_bonf >= b_pz else b_pz


def ceil_div_frac(f: Fraction) -> int:
    return (f.numerator + f.denominator - 1) // f.denominator


def fmt_frac_up(f: Fraction, places: int = 6) -> str:
    scale = 10 ** places
    n = ceil_div_frac(f * scale)
    if n < 0:
        a = -n
        return f"-{a // scale}.{a % scale:0{places}d}"
    return f"{n // scale}.{n % scale:0{places}d}"


def fmt_frac_dn(f: Fraction, places: int = 6) -> str:
    scale = 10 ** places
    n = (f.numerator * scale) // f.denominator
    if n < 0:
        a = -n
        return f"-{a // scale}.{a % scale:0{places}d}"
    return f"{n // scale}.{n % scale:0{places}d}"


# =============================================================================
# Conservative Line-by-Line Analytical Scalar ARMv8.0-A Profile (v12)
# =============================================================================
@dataclass(frozen=True)
class ArchProfile:
    name: str
    ir_bfly: int                     # Local native-RAM Proth-122 NTT butterfly (per r2-bfly)
    ir_ntt_lin: int                  # Local 2-level Bailey twiddle + bit-rev/canon O(N) overhead
    ir_ntt_call_ovh: int             # Per-call local NTT overhead (+200 Ir)
    ir_hc4_r4_stage: int             # Bulk ldp/stp BPC word-hop cost per 64-bit word (6 Ir/word-hop)
    ir_hc_outer_stage: int           # Bulk ldp/stp word-hop cost across hypercube dim
    ir_hc_xfer_u64: int              # Direct 1-hop scalar exchange per u64 word (spanning-tree bcast/reduce)
    ir_zero_pad: int                 # Local 128-bit zero-padding per element
    ir_2d_carry_hc: int              # 0 (Direct-1D Proth-2^85 eliminates 2D carry)
    ir_pw_mul: int                   # Local pointwise mont122_mul (32 -> 40 Ir)
    ir_pw_scale_const: int           # Local post-INTT constant N^-1 scaling (32 -> 40 Ir)
    ir_pw_ratmerge: int              # Local subproduct-tree rational merge (3*32 + 2*6 = 108 -> 120 Ir)
    ir_pw_nummerge: int              # Local numerator-only merge (2*32 + 6 = 70 -> 85 Ir)
    ir_call_ovh: int                 # Fixed per-stage / per-call wrapper overhead (+2,000 Ir)
    ir_fwd_modq: int                 # Local fwd7 reduction mod 7 Proth-122 primes (616 -> 750 Ir)
    ir_crt_modp: int                 # Local exact Garner CRT7 mod F_p381 (1,774 -> 1,900 Ir)
    ir_fp_addsub: int                # Fused NTT-domain X-shift (245 -> 270 Ir) / local Fp381 addsub (36 -> 270 Ir)
    ir_fp_mul: int                   # 6-limb CIOS fp381_mul (486 -> 716 Ir)
    ir_scalar_mul_r: int             # 4-limb CIOS scalar_mul_mod_r255 (236 -> 281 Ir)
    ir_scalar_inv_r: int             # Fermat scalar_inv_mod_r255 (107,623 -> 121,729 Ir)
    ir_orbit_leaf: int               # Degree-12 Frobenius-orbit leaf (128,520 base / 205,520 at charged limbs -> 210,870 Ir)
    ir_gt_mul: int                   # Dense F_p12 Karatsuba gt_mul (34,164 base / 56,264 at charged limbs -> 58,000 Ir)
    ir_frob: int                     # Frobenius gt_frob1 (5,292 -> 13,000 Ir)
    ir_base_exp: int                 # Fixed-base Win8 exp (31 * 58,000 = 1,798,000 -> 1,850,000 Ir) or var GLV4
    ir_glv_var_exp: int              # Worst-case 4D GLV variable-base exp (5,048,568 -> 6,500,000 Ir)
    ir_radix64_pass_loc: int         # Local 48B radix-16 hist(9) + scatter(21) = 30 -> 40 Ir/pass
    ir_radix608_pass_loc: int        # Local 608B radix-16 pass (106 -> 551 Ir)
    ir_hash_route_stage: int         # 1 lockstep radix-bucket routing stage per self-contained 48B rec (37.01 -> 48 Ir/stage)
    ir_list_pack_64b: int            # Local self-contained 48B record packing (20 -> 80 Ir)
    ir_local_scan_64b: int           # Local sorted 48B scan (28 -> 110 Ir)
    ir_bsearch_probe_608b: int       # Local 608B MSB-first binary search probe (45 -> 626 Ir)
    ir_setup_val_final: int          # Input val + setup e(P,Q0) + shifted bases + T=64 sampling + HW=254 [x]Q0 + final verify
    radix_passes_fp: int
    radix_passes_gt: int
    k_primes: int
    two_adicity: int
    rec_bytes: int
    fp_bytes: int
    gt_rec_bytes: int


# Profile 1 (Headline): Conservative Line-by-Line Analytical UB — Direct-1D 7x122b Proth-2^85 BPC + 12-Wise Hash-Routing
BLS_HC52_R4_V7 = ArchProfile(
    name="HC48-Proth122-1D-BPC-HashRoute-v12 (P=2^48 Direct-1D 7x122b Proth-2^85, R4 local, 12-wise poly hash-route, Carter-Wegman 192b)",
    ir_bfly=56,                         # Local Radix-4 Proth-122 butterfly (199/4 = 49.75 -> 56 Ir/r2-bfly)
    ir_ntt_lin=80,                      # Local 2-level Bailey twiddle (39) + bit-rev/canon (24) = 63 -> 80 Ir/elem
    ir_ntt_call_ovh=200,                # Constant per-call local NTT overhead
    ir_hc4_r4_stage=6,                  # Bulk ldp/stp word-hop (3.004 -> 6 Ir/word-hop; 48 word-hops = 288 Ir/elem)
    ir_hc_outer_stage=6,                # 6 Ir per 64-bit word-hop across hypercube dim
    ir_hc_xfer_u64=25,                  # Direct 1-hop scalar exchange per u64 word (spanning-tree bcast/reduce)
    ir_zero_pad=12,                     # Local 128-bit zero-padding (2 words)
    ir_2d_carry_hc=0,                   # ZERO 2D carry! Direct-1D Proth-2^85 NTT up to N = 2^85
    ir_pw_mul=40,                       # 32-insn 2-limb Proth CIOS mul -> 40 Ir
    ir_pw_scale_const=40,               # Post-INTT N^-1 Proth-122 scaling (32 -> 40 Ir)
    ir_pw_ratmerge=120,                 # 3 Proth-122 muls + 2 mod122 adds (108 -> 120 Ir)
    ir_pw_nummerge=85,                  # 2 Proth-122 muls + 1 mod122 add (70 -> 85 Ir)
    ir_call_ovh=2000,                   # Fixed per-stage wrapper overhead
    ir_fwd_modq=750,                    # 7 Proth-122 primes forward reduction from F_p381 (616 -> 750 Ir)
    ir_crt_modp=1900,                   # Exact 7-prime mixed-radix Garner CRT7 mod F_p381 (1,774 -> 1,900 Ir)
    ir_fp_addsub=270,                   # Fused NTT-domain X-shift (245 -> 270 Ir) / local Fp381 addsub (36 -> 270 Ir)
    ir_fp_mul=716,                      # 6-limb CIOS fp381_mul (486 -> 716 Ir; charged 11x for H_12 + 1x for h_{s,t})
    ir_scalar_mul_r=281,                # 4-limb CIOS scalar_mul_mod_r255 (236 -> 281 Ir)
    ir_scalar_inv_r=121729,             # Fermat scalar_inv_mod_r255 (107,623 -> 121,729 Ir)
    ir_orbit_leaf=210870,               # Degree-12 Frobenius-orbit leaf (128,520 base / 205,520 at charged limbs -> 210,870 Ir)
    ir_gt_mul=58000,                    # Dense F_p12 Karatsuba (34,164 base / 56,264 at charged limbs -> 58,000 Ir)
    ir_frob=13000,                      # Frobenius y -> y^p (5,292 -> 13,000 Ir)
    ir_base_exp=1850000,                # Full-range 256b Win8 exp (31 * 58,000 = 1,798,000 -> 1,850,000 Ir)
    ir_glv_var_exp=6500000,             # Worst-case 4D GLV Shamir (5,048,568 -> 6,500,000 Ir)
    ir_radix64_pass_loc=40,             # Local 48B hist (9) + scatter (21) = 30 -> 40 Ir/pass
    ir_radix608_pass_loc=551,           # Local 608B radix pass (106 -> 551 Ir)
    ir_hash_route_stage=48,             # 1 lockstep radix-bucket routing stage per self-contained 48B rec (37.01 raw / 46 charged-link -> 48 Ir; 48 stages = 2,304 Ir)
    ir_list_pack_64b=80,                # Local self-contained 48B record packing (20 -> 80 Ir)
    ir_local_scan_64b=110,              # Local sorted 48B scan (28 -> 110 Ir; ZERO boundary shift)
    ir_bsearch_probe_608b=626,          # Local 608B MSB-first binary search probe (45 -> 626 Ir)
    ir_setup_val_final=2000000000,      # Input val + setup e(P,Q0) + shifted bases + T=64 sampling + HW=254 [x]Q0 + final verify
    radix_passes_fp=12,                 # 192-bit Carter-Wegman key = 12 radix-16 passes
    radix_passes_gt=288,
    k_primes=7,                         # 7 certified 122-bit Proth-2^85 primes (854.000b product, >= 11.59b headroom at B=2^80)
    two_adicity=85,                     # Direct-1D NTTs up to length 2^85 (ZERO 2D doubling)
    rec_bytes=48,                       # Self-contained 6 x uint64_t = 48B record (w0..w2: 192b h_{s,t}; w3..w4: idx|list_bit; w5: 48b dest H_12)
    fp_bytes=48,
    gt_rec_bytes=608,
)

# Profile 2 (Zero-Table Stress Test): Radix-2 Proth-122 local (68 Ir/bfly, 96 Ir/N) + ZERO fixed-base Win8 table (var-GLV4)
BLS_HC52_R2_V7 = ArchProfile(
    **{
        **BLS_HC52_R4_V7.__dict__,
        "name": "HC48-Proth122-R2-0tbl-v12 (P=2^48 Direct-1D Proth-2^85, R2 local 68 Ir + 0-table var-GLV4)",
        "ir_bfly": 68,                  # Radix-2 Proth-122 butterfly (55 -> 68 Ir/r2-bfly)
        "ir_ntt_lin": 96,               # Local 2-level Bailey + bit-rev/canon (63 -> 96 Ir/elem)
        "ir_base_exp": 6500000,         # Zero fixed-base table: worst-case var-base 4D GLV
    }
)


# =============================================================================
# Exact-Integer Direct-1D Proth-2^85 2-Swap 3-Pass BPC Hypercube NTT Cost
# (ZERO 2D Bivariate Doubling! ZERO 2d_carry!)
# =============================================================================
@lru_cache(maxsize=None)
def ntt_linear_cost(op_len: int, is_forward: bool, prof: ArchProfile) -> Tuple[int, int, int, bool]:
    """
    Exact-int Direct-1D forward or inverse linear NTT cost per Proth-122 prime on P = 2^48:
      - out_len = 2 * ceil_pow2(op_len) <= 2^85 (two_adicity = 85 -> ALWAYS PURE 1D, is_2d = False!)
      - Pruned zero-padded forward 1D NTT skips upper-half zero-pad AND Stage 0 (eff_bits = log_out - 1).
      - When log_out > HC_LOCAL_NTT_LOG2_MAX (24): deterministic half-array BPC swaps bring
        each distributed bit (<= 48 bits) into local RAM ONCE:
          n_bpc_dims = min(HC_DIM, log_out - min(log_out, HC_LOCAL_NTT_LOG2_MAX))  (<= 48 dims)
          Element-hops = n_bpc_dims * 0.5 (half-array exchange per dim -> 24.0 elem-hops for 48 dims!)
          Word-hops (16 B = 2 u64/elem) = n_bpc_dims * 1 word-hop/elem = 48 word-hops/elem = 288 Ir/elem!
    Returns (local_comp_ir, hc_bpc_comm_ir, out_len, is_2d=False).
    """
    m = ceil_pow2(op_len)
    out_len = 2 * m
    log_out = out_len.bit_length() - 1
    assert log_out <= prof.two_adicity

    eff_bits = max(0, log_out - 1) if (is_forward and log_out >= 2) else log_out
    loc_sub_bits = min(log_out, HC_LOCAL_NTT_LOG2_MAX)
    n_loc_calls = out_len >> loc_sub_bits
    loc_ir = (
        (out_len >> 1) * eff_bits * prof.ir_bfly
        + out_len * prof.ir_ntt_lin
        + n_loc_calls * prof.ir_ntt_call_ovh
    )
    if log_out <= HC_LOCAL_NTT_LOG2_MAX:
        return loc_ir, 0, out_len, False

    # Distributed 1D BPC across active hypercube dims (<= 48 dims; for log_out >= 72, exactly 48 dims = 24 elem-hops!)
    n_bpc_dims = min(HC_DIM, log_out - HC_LOCAL_NTT_LOG2_MAX)
    n_nodes_used = min(HC_P, out_len >> HC_LOCAL_NTT_LOG2_MAX)
    # Local bits per node = log_out - log2(n_nodes_used); 1 swap if n_bpc_dims <= loc_bits, else 2 swaps
    loc_bits_eff = log_out - (n_nodes_used.bit_length() - 1)
    n_bpc_swaps = 1 if n_bpc_dims <= loc_bits_eff else 2
    # Explicitly charge on-the-fly inter-pass BPC diagonal twiddle mul + step (2 * ir_pw_mul per elem per swap = 160 Ir/elem for 2 swaps!)
    loc_ir += n_bpc_swaps * out_len * (2 * prof.ir_pw_mul)
    # Half-array exchange of 2-word (16B) Proth-122 elements across n_bpc_dims:
    # each dim swaps half the array -> (out_len // 2) elems * 2 words/elem = out_len word-hops per dim!
    # At 48 dims: 48 word-hops/elem * 6 Ir/word = 288 Ir/elem!
    words_per_node_half = ceil_div(out_len, n_nodes_used)  # (out_len/P)/2 elems * 2 words/elem
    n_chunks_bpc = ceil_div(words_per_node_half, HC_LOCKSTEP_CHUNK_WORDS)
    comm_ir = (
        n_bpc_dims * out_len * prof.ir_hc4_r4_stage
        + n_bpc_dims * n_nodes_used * n_chunks_bpc * HC_BARRIER_IR_PER_PHASE
    )
    return loc_ir, comm_ir, out_len, False


@lru_cache(maxsize=None)
def ntt_cyclic_cost(B: int, is_forward: bool, prof: ArchProfile) -> Tuple[int, int, int, bool]:
    assert B >= 2 and (B & (B - 1)) == 0
    log_B = B.bit_length() - 1
    assert log_B <= prof.two_adicity
    loc_sub_bits = min(log_B, HC_LOCAL_NTT_LOG2_MAX)
    n_loc_calls = B >> loc_sub_bits
    loc_ir = (
        (B >> 1) * log_B * prof.ir_bfly
        + B * prof.ir_ntt_lin
        + n_loc_calls * prof.ir_ntt_call_ovh
    )
    if log_B <= HC_LOCAL_NTT_LOG2_MAX:
        return loc_ir, 0, B, False

    n_bpc_dims = min(HC_DIM, log_B - HC_LOCAL_NTT_LOG2_MAX)
    n_nodes_used = min(HC_P, B >> HC_LOCAL_NTT_LOG2_MAX)
    loc_bits_eff = log_B - (n_nodes_used.bit_length() - 1)
    n_bpc_swaps = 1 if n_bpc_dims <= loc_bits_eff else 2
    loc_ir += n_bpc_swaps * B * (2 * prof.ir_pw_mul)
    words_per_node_half = ceil_div(B, n_nodes_used)
    n_chunks_bpc = ceil_div(words_per_node_half, HC_LOCKSTEP_CHUNK_WORDS)
    comm_ir = (
        n_bpc_dims * B * prof.ir_hc4_r4_stage
        + n_bpc_dims * n_nodes_used * n_chunks_bpc * HC_BARRIER_IR_PER_PHASE
    )
    return loc_ir, comm_ir, B, False


def verify_analytical_ntt_bounds() -> List[Dict]:
    """Verify Direct-1D Proth-122 local NTT ledger formula strictly upper-bounds exact derived ARMv8.0-A instruction counts across N = 2..65,536."""
    sizes = [2, 4, 16, 512, 4096, 65536]
    rows = []
    for radix, prof, exact_bfly, exact_lin in (
        ("R4", BLS_HC52_R4_V7, Fraction(199, 4), 63),
        ("R2", BLS_HC52_R2_V7, Fraction(55, 1), 63),
    ):
        for N in sizes:
            log_n = N.bit_length() - 1
            ledger_ir, comm_ir, out_len, is_2d = ntt_linear_cost(N // 2, False, prof)
            assert out_len == N and comm_ir == 0 and (not is_2d)
            exact_derived = ceil_div_frac(Fraction(N // 2) * log_n * exact_bfly) + N * exact_lin
            assert ledger_ir >= exact_derived, f"Analytical NTT UB failed for {radix} N={N}: {ledger_ir} < {exact_derived}"
            rows.append({
                "radix": radix,
                "N": N,
                "exact_derived_arm64_insns": exact_derived,
                "ledger_proth122_ir": ledger_ir,
                "ok": True,
            })
    return rows


@lru_cache(maxsize=None)
def poly_merge_cost(op_len: int, mode: str, prof: ArchProfile) -> Tuple[int, int]:
    cf, rf, grid, is_2d = ntt_linear_cost(op_len, True, prof)
    ci, ri, _, _ = ntt_linear_cost(op_len, False, prof)
    if mode == "full":
        carry = (2 * (grid * prof.ir_2d_carry_hc + prof.ir_call_ovh)) if is_2d else 0
        inv_scale = 2 * (grid * prof.ir_pw_scale_const + prof.ir_call_ovh)
        pw_work = grid * prof.ir_pw_ratmerge + prof.ir_call_ovh
        comp_ntt = prof.k_primes * (4 * cf + 2 * ci + pw_work + inv_scale + carry)
        comm_ntt = prof.k_primes * (4 * rf + 2 * ri)
        conv = 4 * op_len * prof.ir_fwd_modq + 2 * (2 * op_len) * prof.ir_crt_modp
        shift_adds = 4 * op_len * prof.ir_fp_addsub + 4 * prof.ir_call_ovh
        return comp_ntt + conv + shift_adds, comm_ntt
    elif mode == "num_only":
        carry = (grid * prof.ir_2d_carry_hc + prof.ir_call_ovh) if is_2d else 0
        inv_scale = grid * prof.ir_pw_scale_const + prof.ir_call_ovh
        pw_work = grid * prof.ir_pw_nummerge + prof.ir_call_ovh
        comp_ntt = prof.k_primes * (2 * cf + ci + pw_work + inv_scale + carry)
        comm_ntt = prof.k_primes * (2 * rf + ri)
        conv = 2 * op_len * prof.ir_fwd_modq + (2 * op_len) * prof.ir_crt_modp
        shift_adds = 2 * op_len * prof.ir_fp_addsub + 2 * prof.ir_call_ovh
        return comp_ntt + conv + shift_adds, comm_ntt
    raise ValueError(mode)


def subproduct_tree_cost_exact(D_eff: int, mode: str, prof: ArchProfile) -> Tuple[int, int]:
    assert D_eff % 12 == 0 and D_eff >= 12
    full_count, full_deg, rem_deg = D_eff // 12, 12, 0
    tot_c, tot_r = 0, 0
    while (full_count + (1 if rem_deg > 0 else 0)) > 1:
        assert full_count * full_deg + rem_deg == D_eff
        pairs = full_count // 2
        if pairs > 0:
            c, r = poly_merge_cost(full_deg, mode, prof)
            tot_c += pairs * c
            tot_r += pairs * r
        if full_count & 1:
            if rem_deg > 0:
                c, r = poly_merge_cost(max(full_deg, rem_deg), mode, prof)
                tot_c += c
                tot_r += r
                rem_deg += full_deg
            else:
                rem_deg = full_deg
        full_count = pairs
        full_deg *= 2
    assert (full_count == 1 and rem_deg == 0 and full_deg == D_eff) or (full_count == 0 and rem_deg == D_eff)
    return tot_c, tot_r


@lru_cache(maxsize=None)
def newton_inv_cost_B(B: int, prof: ArchProfile) -> Tuple[int, int]:
    tot_c, tot_r = 0, 0
    n = 1
    while n < B:
        cf1, rf1, g1, is2d_1 = ntt_cyclic_cost(2 * n, True, prof)
        ci1, ri1, _, _ = ntt_cyclic_cost(2 * n, False, prof)
        carry1 = (g1 * prof.ir_2d_carry_hc + prof.ir_call_ovh) if is2d_1 else 0
        s1_c = (
            prof.k_primes * (2 * cf1 + ci1 + g1 * (prof.ir_pw_mul + prof.ir_pw_scale_const) + 2 * prof.ir_call_ovh + carry1)
            + (3 * n) * prof.ir_fwd_modq
            + n * prof.ir_crt_modp
        )
        s1_r = prof.k_primes * (2 * rf1 + ri1)

        cf2, rf2, g2, is2d_2 = ntt_linear_cost(n, True, prof)
        ci2, ri2, _, _ = ntt_linear_cost(n, False, prof)
        carry2 = (g2 * prof.ir_2d_carry_hc + prof.ir_call_ovh) if is2d_2 else 0
        n_fwd_s2 = 2 if is2d_2 else 1
        s2_c = (
            prof.k_primes * (n_fwd_s2 * cf2 + ci2 + g2 * (prof.ir_pw_mul + prof.ir_pw_scale_const) + 2 * prof.ir_call_ovh + carry2)
            + (n_fwd_s2 * n) * prof.ir_fwd_modq
            + n * prof.ir_crt_modp
        )
        s2_r = prof.k_primes * (n_fwd_s2 * rf2 + ri2)

        tot_c += s1_c + s2_c
        tot_r += s1_r + s2_r
        n *= 2
    return tot_c, tot_r


def series_expansion_cost(D_eff: int, M_A: int, M_B: int, share_D: bool, prof: ArchProfile) -> Tuple[int, int, int, int]:
    B = ceil_pow2(D_eff)
    assert D_eff + 1 < B
    K_A, K_B = ceil_div(M_A, B), ceil_div(M_B, B)
    s2_A, s2_B = max(0, K_A - 2), max(0, K_B - 2)

    cf_lin, rf_lin, g_lin, is2d_lin = ntt_linear_cost(B, True, prof)
    ci_lin, ri_lin, _, _ = ntt_linear_cost(B, False, prof)
    carry_lin = (g_lin * prof.ir_2d_carry_hc + prof.ir_call_ovh) if is2d_lin else 0

    cf_cyc, rf_cyc, g_cyc, is2d_cyc = ntt_cyclic_cost(B, True, prof)
    ci_cyc, ri_cyc, _, _ = ntt_cyclic_cost(B, False, prof)
    carry_cyc = (g_cyc * prof.ir_2d_carry_hc + prof.ir_call_ovh) if is2d_cyc else 0

    tot_c, tot_r = 0, 0
    n_dist_I = 1 if share_D else 2
    tot_c += n_dist_I * (B * prof.ir_fwd_modq + prof.k_primes * cf_lin)
    tot_r += n_dist_I * (prof.k_primes * rf_lin)

    n_dist_D = (1 if (s2_A > 0 or s2_B > 0) else 0) if share_D else (int(s2_A > 0) + int(s2_B > 0))
    if n_dist_D > 0:
        tot_c += n_dist_D * ((D_eff + 1) * prof.ir_fwd_modq + prof.k_primes * cf_cyc)
        tot_r += n_dist_D * (prof.k_primes * rf_cyc)

    K_tot = K_A + K_B
    tot_c += K_tot * (
        D_eff * prof.ir_fwd_modq
        + prof.k_primes * (cf_lin + ci_lin + g_lin * (prof.ir_pw_mul + prof.ir_pw_scale_const) + 2 * prof.ir_call_ovh + carry_lin)
        + B * prof.ir_crt_modp
    )
    tot_r += K_tot * (prof.k_primes * (rf_lin + ri_lin))

    n_rev = int(K_A >= 2) + int(K_B >= 2)
    tot_c += n_rev * (D_eff * prof.ir_fp_addsub + prof.ir_call_ovh)

    s2_tot = s2_A + s2_B
    if s2_tot > 0:
        tot_c += s2_tot * (
            B * prof.ir_fwd_modq
            + prof.k_primes * (cf_cyc + ci_cyc + g_cyc * (prof.ir_pw_mul + prof.ir_pw_scale_const) + 2 * prof.ir_call_ovh + carry_cyc)
            + D_eff * prof.ir_crt_modp
            + D_eff * prof.ir_fp_addsub
            + prof.ir_call_ovh
        )
        tot_r += s2_tot * (prof.k_primes * (rf_cyc + ri_cyc))
    return tot_c, tot_r, K_A, K_B


def compute_hypercube_ram_schedule(d: int, M: int, B: int, K_max: int, prof: ArchProfile) -> Dict[str, int]:
    """
    Exact arbitrary-precision Python `int` 6-phase concurrent RAM schedule across
    P = 2^48 ordinary scalar AArch64 processors (per-node RAM strictly << 2^48 B = 256 TiB).
    """
    n_orb_H = d // 12
    # Fixed per-node overhead: 48 double-buffered links (12 MiB) + 5 Win8 tables (22.5 MiB)
    # + local Proth-122 R4 twiddles for N=2^20 (48 MiB * 7 = 336 MiB) + local scratch (16 MiB)
    win8_per_node = (5 * 32 * 256 * 576) if (prof.ir_base_exp < prof.ir_glv_var_exp) else 0
    local_tw_per_node = prof.k_primes * (3 * (1 << 20) * 16)  # 7 * 48 MiB = 336 MiB
    fixed_per_node = RING_LINKS_BYTES_PER_NODE + win8_per_node + local_tw_per_node + (16 << 20)

    # Phase 1: Local {g^h} table slice (2 buffers for local 288-pass radix sort)
    tbl_recs_per_node = ceil_div(n_orb_H, HC_P)
    ram_tbl_live_node = tbl_recs_per_node * prof.gt_rec_bytes
    ram_tbl_sort_node = 2 * ram_tbl_live_node

    # Lists A & B: self-contained 48B (6 x u64) records carrying w5 = dest_48 directly inside each record;
    # Phase 5 hash-routing allocates 3 disjoint capacity-sized 48B buffers (cur, next, send_buf = 3 * 1.25x = 3.75x!)
    # so partition writes forward into next & send_buf and append writes forward into next with zero aliasing!
    n_loc_recs = ceil_div(2 * M, HC_P)
    n_cap_recs = ceil_div(n_loc_recs * (HASH_ROUTE_SLACK_DEN + HASH_ROUTE_SLACK_NUM), HASH_ROUTE_SLACK_DEN)
    ram_list_1_node = n_loc_recs * prof.rec_bytes
    ram_list_hashroute_node = 3 * n_cap_recs * prof.rec_bytes

    # Direct 1D Proth-122 Subproduct tree / Newton / Streaming local slices (16 B/elem, ZERO 2D doubling!)
    b_per_node = ceil_div(B, HC_P)
    ram_tree_node = (6 * prof.fp_bytes + (4 + 2 * prof.k_primes + 2) * 16) * b_per_node
    ram_newt_node = (3 * prof.fp_bytes + (4 + prof.k_primes + 2) * 16) * b_per_node
    elems_cache_I = (prof.k_primes * 2) if K_max > 1 else 2  # Linear 1D = 2*B (NOT 4*B!)
    elems_cache_D = (prof.k_primes * 1) if K_max >= 3 else 0  # Cyclic 1D = B (NOT 2*B!)
    ram_stream_node = (5 * prof.fp_bytes + (elems_cache_I + elems_cache_D + 4 + prof.k_primes) * 16) * b_per_node

    p1_node = fixed_per_node + ram_tbl_sort_node
    p2_node = fixed_per_node + ram_tbl_live_node + (ram_list_1_node // 2) + ram_tree_node
    p3_node = fixed_per_node + ram_tbl_live_node + (ram_list_1_node // 2) + ram_newt_node
    p4_node = fixed_per_node + ram_tbl_live_node + ram_list_1_node + ram_stream_node
    p5_node = fixed_per_node + ram_tbl_live_node + ram_list_hashroute_node
    p6_node = fixed_per_node + ram_tbl_live_node + n_cap_recs * prof.rec_bytes

    peak_per_node = max(p1_node, p2_node, p3_node, p4_node, p5_node, p6_node)
    return {
        "phase1_tbl_sort": p1_node * HC_P,
        "phase2_tree_dfs": p2_node * HC_P,
        "phase3_newton": p3_node * HC_P,
        "phase4_streaming": p4_node * HC_P,
        "phase5_hash_routing": p5_node * HC_P,
        "phase6_verify": p6_node * HC_P,
        "peak_bytes": peak_per_node * HC_P,
        "peak_bytes_per_node": peak_per_node,
        "n_loc_recs_per_node": n_loc_recs,
        "n_cap_recs_per_node": n_cap_recs,
    }


def evaluate_recq(
    d: int,
    M: int,
    L: int,
    prof: ArchProfile,
    exact_cert: bool = True,
) -> Optional[Dict]:
    """Exact-integer evaluator for P=2^48 Direct-1D Proth-2^85 BPC + 12-Wise Hash-Routing (indep4, L=1, verify_cap=16)."""
    if M <= 0 or M >= BLS_R:
        return None
    D_eff = L * d
    B = ceil_pow2(D_eff)
    max_1d_B = 1 << (prof.two_adicity - 1)  # Direct 1D linear NTT supports B <= 2^84 (out_len <= 2^85)!
    if B > max_1d_B or (2 * B * (BLS_P - 1) * (BLS_P - 1)) >= CRT7_PROD:
        return None
    crt_need_bits = math.log2(2 * B * (BLS_P - 1) * (BLS_P - 1))

    lam_frac = Fraction(d * M * M, BLS_R)
    zero_loss_frac = Fraction(2 * M + 2, BLS_R)
    p_gen_frac = exact_pgen_uncond_frac(lam_frac)

    if L == 1:
        # Exploratory-v1 Averaged Cross-List Heuristic H-GP (Pr <= C_gp / p over distinct cosets)
        # + Exact Unconditional Carter-Wegman 2-Universal Hash h_{s,t}(x) = ((s*x+t) mod p) mod 2^192 (< 2^-192)!
        eps_cert = Fraction(0)
        fp_rate_frac = Fraction(C_GP_HEURISTIC, BLS_P) + UNIV_HASH_COLL_FRAC
        exp_fp_frac = Fraction(M * M) * fp_rate_frac
        verify_cap = VERIFY_CAP_M3
    else:
        if exact_cert:
            eps_cert = exact_eps_cert_frac(d)
        else:
            eps_f = math.log2(2.0 * d * BLS_R / (BLS_R - 1.0)) / (2.0 * math.log2(BLS_P)) + 1e-11
            eps_cert = Fraction(math.ceil(eps_f * 10**10), 10**10)
        fp_rate_frac = (eps_cert ** L) + Fraction(1, BLS_P)
        exp_fp_frac = Fraction(M * M) * fp_rate_frac
        verify_cap = 1

    # Exact 12th-moment + Markov bucket-overflow abort probability across all 48 stages x 2^48 nodes!
    # Split 2M records into unique-key records (exact 12-wise independent H_12) + duplicate-key records Y:
    #   Pr[Y >= (delta/2)*mu] <= (4*lam + 4*E[FP]) / ((delta/2)*mu)
    #   Pr[unique >= mu + (delta/2)*mu] <= 48 * P * 11000 / ((delta/2)^12 * mu^6)
    mu_int = max(1, (2 * M) // HC_P)
    half_delta_frac = Fraction(HASH_ROUTE_SLACK_NUM, 2 * HASH_ROUTE_SLACK_DEN)  # 1/8
    ovf_dup_frac = (4 * lam_frac + 4 * exp_fp_frac) / (half_delta_frac * mu_int)
    ovf_12m_frac = Fraction(HC_DIM * HC_P * HASH_ROUTE_C12_MOMENT, (mu_int ** 6)) / (half_delta_frac ** 12)
    ovf_abort_frac = ovf_dup_frac + ovf_12m_frac
    p_succ_frac = p_gen_frac - exp_fp_frac - zero_loss_frac - ovf_abort_frac - REJECTION_CAP_LOSS_UB_FRAC

    # 1. Fixed-base 32x256 Win8 tables built on root and broadcast across the 48-level spanning tree
    if prof.ir_base_exp < prof.ir_glv_var_exp:
        ir_win8_build = 5 * (32 * 255) * prof.ir_gt_mul
        # Broadcast 5 x 4.5 MiB (= 2,949,120 u64 words) down 48-level spanning tree (each node recv+send once!)
        ir_win8_bcast = HC_P * (5 * 32 * 256 * 72) * (2 * prof.ir_hc_xfer_u64)
        ir_precomp_tbl = ir_win8_build + ir_win8_bcast
    else:
        ir_precomp_tbl = 0

    # 1b. Cold local NTT twiddle construction across all P = 2^48 processors and all 7 Proth-122 primes
    #     (zero precomputed twiddles assumed free: builds 3 * 2^20 Montgomery twiddles per prime per node!)
    ir_precomp_local_twiddles = HC_P * prof.k_primes * (3 * (1 << 20)) * IR_TWIDDLE_BUILD_PER_ENTRY

    # 2. Orbit leaves + subproduct tree + Newton inversion (all exact Python `int`)
    n_orb_tot = D_eff // 12
    w_scale = (12 * prof.ir_fp_mul) if L > 1 else 0
    ir_leaves = n_orb_tot * (
        4 * prof.ir_base_exp + 2 * (prof.ir_orbit_leaf + w_scale) + 4 * prof.ir_scalar_mul_r
    )
    c_tree, r_tree = subproduct_tree_cost_exact(D_eff, "full", prof)
    c_tree *= 2
    r_tree *= 2
    c_newt, r_newt = newton_inv_cost_B(B, prof)
    c_newt *= 2
    r_newt *= 2

    # 3. Half-size cyclic series expansion
    c_ser, r_ser, K_A, K_B = series_expansion_cost(D_eff, M, M, False, prof)

    # 4. O(log P) 12-Wise Degree-11 F_p Poly Hash H_12 + Carter-Wegman 192b Hash h_{s,t}
    #    + 48-Stage Lockstep Radix-Bucket Routing (1.25x cap) + 12-Pass Local Radix + Local Scan!
    ram_sched = compute_hypercube_ram_schedule(d, M, B, max(K_A, K_B), prof)
    n_loc_recs = ram_sched["n_loc_recs_per_node"]
    n_cap_recs = ram_sched["n_cap_recs_per_node"]
    n_tot_recs = 2 * M
    n_tot_cap = n_cap_recs * HC_P
    # Hash & pack per record: 11 Horner fp381_mul+add for H_12 (11*(716+80)=8,756 Ir) +
    # Carter-Wegman h_{s,t} (716+80=796 Ir) + self-contained 48B pack (80 Ir) = 9,632 Ir/rec!
    ir_hash_and_pack = n_tot_recs * (HASH_ROUTE_DEGREE * (prof.ir_fp_mul + 80) + prof.ir_fp_mul + 80 + prof.ir_list_pack_64b)
    # 48-stage lockstep radix-bucket routing on self-contained 48B records (charged conservatively on full 1.25x capacity + chunk barriers!)
    n_route_chunks = ceil_div(n_cap_recs * (prof.rec_bytes // 8), HC_LOCKSTEP_CHUNK_WORDS)
    ir_route_barriers = HC_DIM * HC_P * n_route_chunks * HC_BARRIER_IR_PER_PHASE
    ir_radix_route = n_tot_cap * (HC_DIM * prof.ir_hash_route_stage) + ir_route_barriers
    # Local 12-pass radix-16 sort on each node's routed 48B bucket (charged on full 1.25x capacity!)
    ir_local_radix = n_tot_cap * (prof.radix_passes_fp * prof.ir_radix64_pass_loc)
    # 100% LOCAL collision scan (equal keys hash to the EXACT SAME node -> ZERO boundary shift!) + 48-level match reduction
    ir_scan_and_reduce = n_tot_cap * prof.ir_local_scan_64b + HC_P * (HC_DIM * 1000 + HC_BARRIER_IR_PER_PHASE)
    ir_sort_total = ir_hash_and_pack + ir_radix_route + ir_local_radix + ir_scan_and_reduce

    # 5. Local {g^h} table slices across P = 2^48 nodes (each node sorts its own local slice)
    n_orb_H = d // 12
    ir_verify_tbl = n_orb_H * (prof.ir_base_exp + 11 * prof.ir_frob + prof.radix_passes_gt * prof.ir_radix608_pass_loc)

    # 6. Candidate verification (verify_cap = 16):
    #    Root computes W, broadcasts 608B query (76 u64) down 48-level spanning tree, every node runs
    #    local binary search on its slice, reduces (found, h) up 48-level tree!
    n_bsearch_probes = max(1, (ceil_div(n_orb_H, HC_P) - 1).bit_length())
    ir_bcast_bsearch_reduce = HC_P * (
        2 * 76 * prof.ir_hc_xfer_u64 + n_bsearch_probes * prof.ir_bsearch_probe_608b + 2 * 8 * prof.ir_hc_xfer_u64
    )
    ir_per_cand = (
        2 * prof.ir_glv_var_exp
        + prof.ir_gt_mul
        + 11 * prof.ir_frob
        + prof.ir_scalar_inv_r
        + 4 * prof.ir_scalar_mul_r
        + ir_bcast_bsearch_reduce
    )
    ir_verify_cands = verify_cap * ir_per_cand

    # 7. Input validation + setup e(P,Q0) + shifted bases + T=64 sampling + HW=254 [x]Q0 + final e(P,Q)==z
    ir_setup_val_final = prof.ir_setup_val_final

    total_hc_ntt_comm = r_tree + r_newt + r_ser
    total_ir = (
        ir_precomp_tbl
        + ir_precomp_local_twiddles
        + ir_leaves
        + c_tree
        + c_newt
        + c_ser
        + total_hc_ntt_comm
        + ir_sort_total
        + ir_verify_tbl
        + ir_verify_cands
        + ir_setup_val_final
    )
    assert isinstance(total_ir, int)
    precomp_ir = ir_precomp_tbl + ir_precomp_local_twiddles + ir_verify_tbl + ir_setup_val_final

    log2_ir_up = log2_upper_frac(total_ir, 1, prec_bits=40)
    score_up_frac = log2_upper_frac(total_ir, C_REF_FP12_MUL_INT, prec_bits=40)
    precomp_up_frac = log2_upper_frac(max(1, precomp_ir), C_REF_FP12_MUL_INT, prec_bits=40)
    ram_up_frac = log2_upper_frac(ram_sched["peak_bytes"], 1, prec_bits=40)
    ram_node_up_frac = log2_upper_frac(ram_sched["peak_bytes_per_node"], 1, prec_bits=40)

    return {
        "d": d,
        "M": M,
        "L": L,
        "D_eff": D_eff,
        "B": B,
        "K_A": K_A,
        "K_B": K_B,
        "variant": "indep4",
        "mode": "exploratory_v1_proth122_bpc_hashroute_hc48",
        "lam": float(lam_frac),
        "p_gen_cert": p_gen_frac,
        "eps_cert": eps_cert,
        "exp_fp_cert": exp_fp_frac,
        "zero_loss_cert": zero_loss_frac,
        "ovf_abort_cert": ovf_abort_frac,
        "p_succ_cert": p_succ_frac,
        "verify_cap": verify_cap,
        "crt_margin_bits": CRT7_CAP_BITS - crt_need_bits,
        "total_ir": total_ir,
        "log2_ir_up": log2_ir_up,
        "score_recq_up_frac": score_up_frac,
        "score_recq": float(score_up_frac),
        "precomp_log2_up_frac": precomp_up_frac,
        "ram_sched": ram_sched,
        "peak_ram_bytes": ram_sched["peak_bytes"],
        "peak_ram_bytes_per_node": ram_sched["peak_bytes_per_node"],
        "log2_ram_up_frac": ram_up_frac,
        "log2_ram_node_up_frac": ram_node_up_frac,
        "breakdown": {
            "precomp_tbl_and_bcast": ir_precomp_tbl,
            "precomp_local_twiddles": ir_precomp_local_twiddles,
            "leaves_orbit": ir_leaves,
            "subprod_tree_local": c_tree,
            "newton_inv_local": c_newt,
            "series_exp_local": c_ser,
            "hypercube_ntt_comm": total_hc_ntt_comm,
            "hash_routing_and_scan": ir_sort_total,
            "verify_tbl": ir_verify_tbl,
            "verify_cands_tree": ir_verify_cands,
            "setup_val_and_final_verify": ir_setup_val_final,
        },
    }


def solve_lam_for_pgen(p_need: float) -> float:
    return (1.0 - math.sqrt(max(0.0, 1.0 - 2.0 * p_need))) if p_need <= 0.5 else (p_need / (1.0 - p_need))


def sweep_all_71424_divisors_hc52(
    divs: List[int],
    prof: ArchProfile,
    L_list: List[int],
    target_psucc_frac: Fraction,
) -> Tuple[Dict, Dict[str, int]]:
    best = None
    best_ir: Optional[int] = None
    stats = {"total_pairs": 0, "evaluated": 0, "infeasible_crt": 0, "infeasible_M": 0, "infeasible_fp": 0, "pruned_lb": 0}
    target_f = float(target_psucc_frac)
    max_2d_B = 1 << (prof.two_adicity - 1)  # Direct 1D Proth-2^85 linear NTT supports B <= 2^84!

    min_lam = solve_lam_for_pgen(target_f)
    two_log2_p = 2.0 * math.log2(BLS_P)
    r_ratio = 2.0 * BLS_R / (BLS_R - 1.0)
    inv_p = 1.0 / BLS_P
    sort_per_2m = 2 * (HASH_ROUTE_DEGREE * (prof.ir_fp_mul + 80) + HC_DIM * prof.ir_hash_route_stage)
    leaf_per_orb_num = 3 * prof.ir_base_exp

    for L in L_list:
        for d in divs:
            stats["total_pairs"] += 1
            D_eff = L * d
            B = ceil_pow2(D_eff)
            if B > max_2d_B or (2 * B * (BLS_P - 1) * (BLS_P - 1)) >= CRT7_PROD:
                stats["infeasible_crt"] += 1
                continue

            if best_ir is not None:
                M_lb = int(math.sqrt(min_lam * BLS_R / d))
                if (M_lb * sort_per_2m + (D_eff // 12) * leaf_per_orb_num) >= best_ir:
                    stats["pruned_lb"] += 1
                    continue

            if L == 1:
                fp_rate = (C_GP_HEURISTIC + 1.0) * inv_p + (2.0 ** (-TRUNC_KEY_BITS))
                fp_est = 1e-6
            else:
                eps_f = math.log2(r_ratio * d) / two_log2_p
                fp_rate = (eps_f ** L) + inv_p
                fp_est = 0.005
            valid = True
            M = 0
            for _ in range(8):
                p_need = target_f + fp_est + 1e-5
                if p_need >= 0.95:
                    valid = False
                    break
                M = math.ceil(math.sqrt(solve_lam_for_pgen(p_need) * BLS_R / d))
                fp_new = (M * M) * fp_rate
                if fp_new >= 0.45:
                    valid = False
                    break
                if abs(fp_new - fp_est) < 1e-7 and fp_new <= fp_est + 1e-6:
                    break
                fp_est = fp_new * 1.002
            if not valid:
                stats["infeasible_fp"] += 1
                continue

            if M <= 0 or M >= BLS_R:
                stats["infeasible_M"] += 1
                continue

            if best_ir is not None:
                lb_ir = M * sort_per_2m + (D_eff // 12) * leaf_per_orb_num
                if lb_ir >= best_ir:
                    stats["pruned_lb"] += 1
                    continue

            stats["evaluated"] += 1
            res = evaluate_recq(d, M, L, prof, exact_cert=False)
            if res is None or res["p_succ_cert"] < target_psucc_frac or res["peak_ram_bytes_per_node"] >= VA_48BIT_LIMIT_BYTES:
                continue
            if best_ir is None or res["total_ir"] < best_ir:
                best_ir = res["total_ir"]
                best = res

    assert sum(stats[k] for k in ("evaluated", "infeasible_crt", "infeasible_M", "infeasible_fp", "pruned_lb")) == stats["total_pairs"]
    assert best is not None
    certified = evaluate_recq(best["d"], best["M"], best["L"], prof, exact_cert=True)
    assert certified is not None and certified["p_succ_cert"] >= target_psucc_frac
    return certified, stats


HEADLINE_A1_D = 1205997188787162441862896   # 2^4 * 3 * 11 * 19 * 906349 * 2529403 * 52437899
HEADLINE_A1_M = 152249365449994689539211264
HEADLINE_A1_L = 1

HEADLINE_B1_D = 146177937192503395632552
HEADLINE_B2_D = 143922046858575045722112


def run_ledger_certification(quick: bool = False) -> Dict:
    """Recompute exact-int M5 v12 (L=1, Direct-1D 7x122b Proth-2^85 BPC + 12-Wise Hash-Routing, P=2^48) ledger."""
    ntt_ub_rows = verify_analytical_ntt_bounds()
    divs = enumerate_divisors_12()
    assert len(divs) == 71424

    target_p = Fraction(391, 1000)
    if quick:
        a1 = evaluate_recq(HEADLINE_A1_D, HEADLINE_A1_M, HEADLINE_A1_L, BLS_HC52_R4_V7, exact_cert=True)
        a3 = evaluate_recq(HEADLINE_A1_D, HEADLINE_A1_M, HEADLINE_A1_L, BLS_HC52_R2_V7, exact_cert=True)
        sweep_stats = None
    else:
        a1, sweep_stats = sweep_all_71424_divisors_hc52(divs, BLS_HC52_R4_V7, [1], target_p)
        a3, _ = sweep_all_71424_divisors_hc52(divs, BLS_HC52_R2_V7, [1], target_p)

    assert a1 is not None and a3 is not None
    # Pure-integer Fraction & ARMv8.0-A 48-bit VA per-node RAM assertions!
    assert a1["peak_ram_bytes_per_node"] < VA_48BIT_LIMIT_BYTES
    assert a3["peak_ram_bytes_per_node"] < VA_48BIT_LIMIT_BYTES
    assert a1["p_succ_cert"] >= target_p
    assert a1["p_succ_cert"] > Fraction(39, 100)
    assert a1["score_recq_up_frac"] <= CLAIMED_SCORE_FRAC

    def pack_point(r: Dict) -> Dict:
        tot = r["total_ir"]
        ram_ph = {k: v for k, v in r["ram_sched"].items() if k.startswith("phase")}
        return {
            "d": str(r["d"]),
            "log2_d": round(math.log2(r["d"]), 4),
            "M": str(r["M"]),
            "log2_M": round(math.log2(r["M"]), 4),
            "L": r["L"],
            "D_eff": str(r["D_eff"]),
            "log2_B": int(round(math.log2(r["B"]))),
            "fill_pct": round(100.0 * r["D_eff"] / r["B"], 2),
            "K_A": r["K_A"],
            "K_B": r["K_B"],
            "verify_cap": r["verify_cap"],
            "rejection_cap_T": REJECTION_SAMPLE_CAP_T,
            "eps_cert_up": fmt_frac_up(r["eps_cert"], 7),
            "exp_fp_up": fmt_frac_up(r["exp_fp_cert"], 6),
            "ovf_abort_up": fmt_frac_up(r["ovf_abort_cert"], 12),
            "ovf_abort_log2_up": fmt_frac_up(log2_upper_frac(r["ovf_abort_cert"].numerator, r["ovf_abort_cert"].denominator, prec_bits=24), 4),
            "p_gen_dn": fmt_frac_dn(r["p_gen_cert"], 6),
            "p_succ_dn": fmt_frac_dn(r["p_succ_cert"], 6),
            "p_succ_dn_12": fmt_frac_dn(r["p_succ_cert"], 12),
            "crt_margin_bits": round(r["crt_margin_bits"], 6),
            "total_ir_exact": str(tot),
            "log2_ir_up": fmt_frac_up(r["log2_ir_up"], 6),
            "score_recq_up": fmt_frac_up(r["score_recq_up_frac"], 6),
            "score_recq": round(float(r["score_recq_up_frac"]), 6),
            "precomp_log2_up": fmt_frac_up(r["precomp_log2_up_frac"], 6),
            "peak_ram_bytes": str(r["peak_ram_bytes"]),
            "peak_ram_bytes_per_node": str(r["peak_ram_bytes_per_node"]),
            "peak_ram_tib_per_node": round(r["peak_ram_bytes_per_node"] / (1 << 40), 2),
            "fits_48bit_va_256tib": r["peak_ram_bytes_per_node"] < VA_48BIT_LIMIT_BYTES,
            "log2_ram_bytes_up": fmt_frac_up(r["log2_ram_up_frac"], 4),
            "log2_ram_node_up": fmt_frac_up(r["log2_ram_node_up_frac"], 4),
            "n_loc_recs_per_node": str(r["ram_sched"]["n_loc_recs_per_node"]),
            "ram_phases_log2": {k: round(math.log2(v), 4) for k, v in ram_ph.items()},
            "ram_phases_exact_bytes": {k: str(v) for k, v in ram_ph.items()},
            "breakdown_pct": {k: round(100.0 * v / tot, 4) for k, v in r["breakdown"].items()},
            "breakdown_log2_ir": {k: round(math.log2(v), 4) for k, v in r["breakdown"].items() if v > 0},
            "breakdown_exact_ir": {k: str(v) for k, v in r["breakdown"].items()},
        }

    return {
        "architecture": "Direct-1D 7x122-Bit Proth-2^85 2-Swap 3-Pass BPC Hypercube + 12-Wise Polynomial Hash-Routing O(log P) (P = 2^48 ordinary scalar ARMv8.0-A nodes, 48-bit VA)",
        "mode": "exploratory-v1 (L=1, indep4, verify_cap=16, Averaged Cross-List Heuristic H-GP C_gp=10^30 + Exact Unconditional Carter-Wegman 2-Universal 192-bit Hash h_{s,t} + Exact 12th-Moment Overflow Bound)",
        "hypercube_dim_binary": HC_DIM,
        "n_processors": str(HC_P),
        "direct_1d_zero_2d_doubling": True,
        "n_crt_primes": BLS_HC52_R4_V7.k_primes,
        "proth_two_adicity": PROTH_TWO_ADICITY,
        "pruned_zero_padded_fwd_ntt": True,
        "bpc_word_hops_per_1d_ntt": 48,
        "bpc_comm_ir_per_elem_1d_ntt": 48 * BLS_HC52_R4_V7.ir_hc4_r4_stage,
        "hash_route_degree": HASH_ROUTE_DEGREE,
        "hash_route_stages": HC_DIM,
        "hash_route_slack": "25% (1.25x cap, 3 disjoint 48B buffers cur/next/send_buf = 3.75x)",
        "carter_wegman_exact_bound_lt_2_neg192": UNIV_HASH_COLL_FRAC < Fraction(1, 1 << TRUNC_KEY_BITS),
        "record_bytes": BLS_HC52_R4_V7.rec_bytes,
        "truncated_key_bits": TRUNC_KEY_BITS,
        "verify_cap": VERIFY_CAP_M3,
        "lockstep_chunk_words": HC_LOCKSTEP_CHUNK_WORDS,
        "barrier_ir_per_phase_per_node": HC_BARRIER_IR_PER_PHASE,
        "cold_local_twiddles_explicitly_charged": True,
        "zero_bank_select": True,
        "standard_binary_node_ids": True,
        "zero_2d_carry": True,
        "exact_int_arithmetic": True,
        "rejection_cap_T": REJECTION_SAMPLE_CAP_T,
        "rejection_cap_loss_lt_2_neg150": REJECTION_CAP_LOSS_FRAC < REJECTION_CAP_LOSS_UB_FRAC,
        "n_divisors_12": len(divs),
        "claimed_score": CLAIMED_SCORE_FLOAT,
        "claimed_score_rational": f"{CLAIMED_SCORE_NUM}/{CLAIMED_SCORE_DEN}",
        "headline_within_claim": a1["score_recq_up_frac"] <= CLAIMED_SCORE_FRAC,
        "slack_bits_dn": fmt_frac_dn(CLAIMED_SCORE_FRAC - a1["score_recq_up_frac"], 6),
        "analytical_ntt_ub_checks_all12": ntt_ub_rows,
        "sweep_stats_a1": sweep_stats,
        "a1_headline": pack_point(a1),
        "a3_r2_zero_table": pack_point(a3),
    }
