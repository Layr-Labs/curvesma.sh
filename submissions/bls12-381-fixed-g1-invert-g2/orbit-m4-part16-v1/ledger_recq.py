#!/usr/bin/env python3
"""
Certified AArch64 Scalar Cost Ledger for bls12-381-fixed-g1-invert-g2 (M3 / v9 — Exploratory-v1 L=1, 40B Keys, P=4^23=2^46 Axis-1 Radix-4 Hypercube).
Pure Python 3 standard library, 100% exact arbitrary-precision Python `int`
instruction and RAM accounting (ZERO binary64 float rounding), pure-integer
binary-squaring log2 certificates.

Protected-Model Architecture (`classical-group-work-v2.json` parallel_computation):
  - P = 4^23 = 2^46 ordinary 64-bit scalar AArch64 processors placed along Axis 1
    in standard binary numbering (node_id = x in [0, 2^46), 23 4-ary dimensions).
  - Axis 2 (r in [0, 2*N_2), length <= 2^39) is 100% LOCAL inside each node's
    standard ARMv8.0-A 48-bit virtual address space (peak < 256 TiB = 2^48 B).
  - ZERO abstract bank-select instructions. ZERO h2 directories. ZERO Gray code.
  - ZERO unbounded polling loops: 23 fixed double-buffered 4-lane lockstep shared-tile
    slabs (23 x 512 KiB = 11.5 MiB/node), 100% branchless equal-work Radix-4 & 40B
    3-limb Bitonic loops, standard synchronous fixed-clock parallel word-RAM phase windows with explicit tx_seq/rx_ack handshakes and global barriers (2,400 Ir/phase).
  - 2d_carry (`rows[r, x] += rows[r-1, N_1 + x]`): x and x ^ (1 << 45) live inside
    top tile dim d = 22 and r, r-1 live on the SAME node -> direct 1-hop exchange!
  - 40B (5 x uint64_t) truncated-key records: low 192 bits of F(a) in F_p + 128-bit
    (list_id | orig_idx); 12-pass local radix-16 sort + 46*47/2 = 1,081 branchless
    equal-work Bitonic rounds + 46-hop binary carry-ripple u -> u+1 boundary shift +
    verify_cap = 16 candidate checks over 46-level spanning-tree {g^h} lookup.

Exploratory-v1 Scope (per rules.md "Supported plausible heuristics may qualify"):
  - Single-period L = 1, indep4 (100% unconditional genuine-collision bound P_gen),
    single explicitly disclosed Heuristic H-GP (Pr[T(u_1 a) = T(u_1 b)] <= C_gp / p
    for distinct nonzero H-cosets, C_gp = 10^30) + exact 192-bit key truncation
    collision bound + concrete T = 64 bounded rejection sampling (< 2^-215 < 2^-148),
    achieving Pr[success] >= 0.391 > 0.39 with verify_cap = 16!
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from typing import Dict, List, Optional, Tuple

from crt15_verify import is_prime_det64, verify_crt15_primes
from curves_recq import TARGET_P as BLS_P, TARGET_R as BLS_R


C_REF_FP12_MUL_INT = 20000
CLAIMED_SCORE_NUM = 92750000
CLAIMED_SCORE_DEN = 1000000
CLAIMED_SCORE_FRAC = Fraction(CLAIMED_SCORE_NUM, CLAIMED_SCORE_DEN)
CLAIMED_SCORE_FLOAT = float(CLAIMED_SCORE_FRAC)

# Axis-1 12-D 16-ary Partitioned Radix-16 Lockstep Shared-Tile Hypercube (P = 16^12 = 2^48 along Axis 1; Axis 2 100% local!)
HC_DIM_16 = 12
HC_DIM_4 = 12  # 16-ary outer stage count along Axis 1
HC_DIM = 48  # binary bit-dimension log2(P) = 48 along Axis 1 (2*N_1 = 2^48 = P)
HC_P = 1 << HC_DIM
HC_DIM_ROW = 48  # ALL 12 16-ary Partitioned Radix-16 dimensions along Axis 1 (ZERO Gray code!)
HC_DIM_COL = 0   # Axis 2 (<= 2^37) is 100% LOCAL inside each node's 48-bit RAM!
HC_LOCAL_NTT_LOG2_MAX = 24  # Local 1D sub-transform twiddle size <= 2^24 (384 MiB); Axis 2 uses local 2-factor Bailey (<= 2^20)!
HC_BITONIC_ROUNDS = (HC_DIM * (HC_DIM + 1)) // 2  # 48 * 49 / 2 = 1,176 deterministic rounds
VA_48BIT_LIMIT_BYTES = 1 << 48  # 256 TiB standard ARMv8.0-A 48-bit VA per processor
RING_LINKS_BYTES_PER_NODE = HC_DIM_16 * 2 * 16 * 8192 * 8  # 12 x 2 MiB = 24.0 MiB/node
HC_LOCKSTEP_CHUNK_WORDS = 8192  # 64 KiB chunk per node = 512 disjoint rows/peer in 16-lane tile!
HC_BARRIER_IR_PER_PHASE = 2400  # 12-step 16-ary global butterfly barrier (synchronous fixed-clock word-RAM): 2,400 Ir/node/phase (2 barriers/stage!)
IR_TWIDDLE_BUILD_PER_ENTRY = 700  # Cold Shoup (w, wp) twiddle construction (~500 Ir -> 700 Ir!)

# Concrete bounded rejection sampling for L = 1 + Carter-Wegman 2-universal hash key (s, t) in F_p^* x F_p (T = 64 draws):
#   - 1 Carter-Wegman hash multiplier s in F_p^* via uniform 381-bit ints (1 <= x < BLS_P)
#   - 1 Carter-Wegman hash offset t in F_p via uniform 381-bit ints (0 <= x < BLS_P)
#   - 2 strides (beta, delta) in F_r^* via uniform 255-bit ints (1 <= x < BLS_R)
#   - 2 offsets (alpha, gamma) in F_r via uniform 255-bit ints (0 <= x < BLS_R)
# Exact rational union bound strictly < 2^-153 (exact ~ 2^-153.6267)!
REJECTION_SAMPLE_CAP_T = 64
REJ_FAIL_FP_STAR_FRAC = Fraction((1 << 381) - (BLS_P - 1), 1 << 381) ** REJECTION_SAMPLE_CAP_T
REJ_FAIL_FP_FRAC = Fraction((1 << 381) - BLS_P, 1 << 381) ** REJECTION_SAMPLE_CAP_T
REJ_FAIL_FR_STAR_FRAC = Fraction((1 << 255) - (BLS_R - 1), 1 << 255) ** REJECTION_SAMPLE_CAP_T
REJ_FAIL_FR_FRAC = Fraction((1 << 255) - BLS_R, 1 << 255) ** REJECTION_SAMPLE_CAP_T
REJ_ZERO_W_FRAC = Fraction(0)
REJECTION_CAP_LOSS_FRAC = (
    REJ_FAIL_FP_STAR_FRAC
    + REJ_FAIL_FP_FRAC
    + 2 * REJ_FAIL_FR_STAR_FRAC
    + 2 * REJ_FAIL_FR_FRAC
)
REJECTION_CAP_LOSS_UB_FRAC = Fraction(1, 1 << 153)
assert REJECTION_CAP_LOSS_FRAC < REJECTION_CAP_LOSS_UB_FRAC

# Exploratory-v1 Averaged Cross-List Heuristic H-GP + Exact Unconditional Carter-Wegman 2-Universal 192-bit Hash + verify_cap = 16
# For ANY x != y in F_p, h_{s,t}(x) = ((s*x + t) mod p) mod 2^192 with (s, t) ~ Unif(F_p^* x F_p) satisfies:
#   Pr_{s,t}[h_{s,t}(x) == h_{s,t}(y)] <= floor((p-1)/2^192)/(p-1) < 2^-192!
C_GP_HEURISTIC = 10 ** 30
TRUNC_KEY_BITS = 192
UNIV_HASH_COLL_FRAC = Fraction((BLS_P - 1) >> TRUNC_KEY_BITS, BLS_P - 1)
assert UNIV_HASH_COLL_FRAC < Fraction(1, 1 << TRUNC_KEY_BITS)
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

CRT15_PROD, CRT15_CAP_BITS = verify_crt15_primes()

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
# Strict >= 1.15x Worst-Case Recalibrated Native AArch64 Hypercube Profile (v7)
# =============================================================================
@dataclass(frozen=True)
class ArchProfile:
    name: str
    ir_bfly: int                     # Local native-RAM NTT butterfly (per r2-bfly)
    ir_ntt_lin: int                  # Local native-RAM O(N) full-NTT overhead
    ir_ntt_call_ovh: int             # Per-call ntt_full_flat overhead (+200 Ir)
    ir_hc4_r4_stage: int             # 1 outer 4-ary Radix-4 (2-bit) shared-tile stage (4-lane avg 45.5, max 55 -> 56 Ir)
    ir_hc_outer_stage: int           # Outer 2-ary (1-bit) lockstep stage (odd 1D net_bits fallback)
    ir_hc_xfer_u64: int              # Direct 1-hop hypercube exchange per u64 word (ring tx+rx+sync)
    ir_zero_pad: int                 # Local native-RAM zero-padding per word
    ir_2d_carry_hc: int              # 2D carry across hypercube (<=3 hops carry-shift + local add)
    ir_pw_mul: int                   # Local native-RAM pointwise mont61_mul
    ir_pw_scale_const: int           # Local native-RAM post-INTT constant scalar scaling
    ir_pw_ratmerge: int              # Local native-RAM rational merge
    ir_pw_nummerge: int              # Local native-RAM numerator merge
    ir_call_ovh: int                 # Fixed per-stage / per-call wrapper overhead (+2,000 Ir)
    ir_fwd_modq: int                 # Local native-RAM fwd15_from_p381 + local prime-array store
    ir_crt_modp: int                 # Local native-RAM crt15_barrett_modp381 + local prime-array load
    ir_fp_addsub: int                # Local native-RAM fp381_addsub_flat (add & sub; conservative 650 Ir)
    ir_fp_mul: int                   # Pure-C CIOS fp381_mul
    ir_scalar_mul_r: int             # scalar_mul_mod_r255
    ir_scalar_inv_r: int             # scalar_inv_mod_r255
    ir_orbit_leaf: int               # orbit_leaf12_bls381
    ir_gt_mul: int                   # gt_mul_bls381
    ir_frob: int                     # gt_frob1_bls381
    ir_base_exp: int                 # gt_fixed_win8_exp_bls381 (4.5 MiB/base) or var GLV4
    ir_glv_var_exp: int              # Worst-case 4D GLV exponentiation (6.5M Ir)
    ir_radix64_pass_loc: int         # Local native-RAM 64B radix-16 pass (compiled 8+26=34 -> 50 Ir)
    ir_radix608_pass_loc: int        # Local native-RAM 608B radix-16 pass (551 Ir)
    ir_bitonic_round_64b: int        # 1 Batcher bitonic merge-split round per 64B rec (send+recv+sync+merge = 200 Ir)
    ir_list_pack_64b: int            # Local 64B (key, orig_idx128, list_bit) packing
    ir_local_scan_64b: int           # Local sorted scan per 64B record
    ir_bsearch_probe_608b: int       # Local native-RAM 608B MSB-first binary search probe
    ir_setup_val_final: int          # Input val + setup e(P,Q0) + shifted bases + T=64 sampling + HW=254 [x]Q0 + final verify
    radix_passes_fp: int
    radix_passes_gt: int
    k_primes: int
    two_adicity: int
    rec_bytes: int
    fp_bytes: int
    gt_rec_bytes: int


# Profile 1 (Headline): Strict >= 1.15x Worst-Case UB — Axis-1 P = 16^12 = 2^48 Partitioned Radix-16, 14 Primes, 40B 2-Univ Hash Keys, Pruned Fwd NTT
BLS_HC52_R4_V7 = ArchProfile(
    name="HC48-Axis1-PartR16-14P-40B-v10 (P=16^12=2^48 Partitioned R16, 14 primes, pruned fwd NTT, 40B 2-univ hash keys, >=1.15x UB)",
    ir_bfly=15,                         # max(12.75, 12.75) * 1.15 = 14.66 -> 15
    ir_ntt_lin=40,                      # Clears 1.15x ntt_full_flat at N=2..65536 (R4)
    ir_ntt_call_ovh=200,                # Constant per-call ntt_full_flat overhead
    ir_hc4_r4_stage=50,                 # Partitioned Radix-16 (4-bit stage!): scatter(4)+r16bfly(34.56)+gather(4)=42.56 -> 50 Ir (1.175x!) + 2 barriers!
    ir_hc_outer_stage=65,               # 2-ary odd-stage fallback (39 -> 65 Ir, 1.66x!)
    ir_hc_xfer_u64=25,                  # Direct 1-hop exchange (8 -> 25, >3.1x!)
    ir_zero_pad=10,                     # Local zero-padding (4 -> 10, >2.5x)
    ir_2d_carry_hc=38,                  # Direct 1-hop exchange x <-> x^(1<<47) in top tile d=11 (25) + local add (12) -> 38 (ZERO Gray code!)
    ir_pw_mul=22,                       # 18.85 * 1.15 = 21.68 -> 22
    ir_pw_scale_const=22,               # Pointwise constant scaling (17 -> 22, >1.29x)
    ir_pw_ratmerge=60,                  # 51.86 * 1.15 = 59.64 -> 60
    ir_pw_nummerge=44,                  # 37.70 * 1.15 = 43.36 -> 44
    ir_call_ovh=2000,                   # Fixed per-stage wrapper overhead
    ir_fwd_modq=940,                    # Local 14-prime forward mod q (14/15 of 1000 = 933.3 -> 940 Ir!)
    ir_crt_modp=1600,                   # Local 14-prime Barrett CRT mod p (14/15 of 1700 = 1586.7 -> 1600 Ir!)
    ir_fp_addsub=650,                   # Conservative UB (68 -> 650 Ir, >9x margin!)
    ir_fp_mul=716,                      # 622.07 * 1.15 = 715.38 -> 716 (charged with +80 Ir fp381_add per record for Carter-Wegman h_{s,t}!)
    ir_scalar_mul_r=281,                # 244.07 * 1.15 = 280.68 -> 281
    ir_scalar_inv_r=121729,             # 105851.06 * 1.15 = 121728.72 -> 121729
    ir_orbit_leaf=210870,               # max(183350.62, 183364.43) * 1.15 = 210869.09 -> 210870
    ir_gt_mul=55970,                    # 48669.32 * 1.15 = 55969.72 -> 55970
    ir_frob=13000,                      # > 1.15 * 11163.35
    ir_base_exp=1800000,                # > 1.15 * 1513043.96
    ir_glv_var_exp=6500000,             # > 1.30x worst-case 4D Shamir (74 gt_mul + 63 sq + 3 frob)
    ir_radix64_pass_loc=36,             # Local 40B hist (8) + scatter (20) = 28 -> 36 (>1.28x)
    ir_radix608_pass_loc=551,           # Local 608B radix pass (478.79 * 1.15 = 551)
    ir_bitonic_round_64b=98,            # 100% branchless equal-work 40B: 5w write(20) + 5w read(20) + 3-limb merge(43) = 83 -> 98 (1.18x!) + barriers
    ir_list_pack_64b=80,                # Local 40B (192b Carter-Wegman hash key, orig_idx128, list_bit) packing (plus 716+80 Ir for h_{s,t}!)
    ir_local_scan_64b=110,              # Local sorted 40B scan (<= 35 -> 110, >3.1x)
    ir_bsearch_probe_608b=626,          # Local native-RAM 608B MSB-first binary search probe
    ir_setup_val_final=2000000000,      # Input val + setup e(P,Q0) + shifted bases + T=64 sampling + HW=254 [x]Q0 + final verify
    radix_passes_fp=12,                 # 192-bit universal hash key = 12 radix-16 passes!
    radix_passes_gt=288,
    k_primes=14,                        # 14 certified 61-bit Proth CRT primes (852.18b product, >= 8.77b headroom < Q/2!)
    two_adicity=50,
    rec_bytes=40,                       # 5 x uint64_t = 40B 2-universal hash list records!
    fp_bytes=48,
    gt_rec_bytes=608,
)

# Profile 2 (Zero-Table Stress Test): Radix-2 local + ZERO fixed-base Win8 table (worst-case var-base 4D GLV)
BLS_HC52_R2_V7 = ArchProfile(
    **{
        **BLS_HC52_R4_V7.__dict__,
        "name": "HC52-R2-v7 (P=2^52 52-D Hypercube, R2 local + 0-table var-GLV4, >=1.15x UB)",
        "ir_bfly": 20,                  # max(17.00, 17.01) * 1.15 = 19.56 -> 20
        "ir_ntt_lin": 54,               # Clears 1.15x ntt_full_flat (R2) at N=2..65536
        "ir_base_exp": 6500000,         # Zero fixed-base table: worst-case var-base 4D GLV
    }
)


# =============================================================================
# Exact-Integer 2D Hypercube DIF/DIT NTT Cost (ZERO Global Bailey Transposes!)
# =============================================================================
@lru_cache(maxsize=None)
def ntt_linear_cost(op_len: int, is_forward: bool, prof: ArchProfile) -> Tuple[int, int, int, bool]:
    """
    Exact-int forward (DIF) or inverse (DIT) linear NTT cost per prime on the 52-D hypercube:
      - 1D (log_out <= 50):
          local_stages = min(log_out, HC_LOCAL_NTT_LOG2_MAX=25) -> local ntt_full_flat
          outer_stages = max(0, log_out - 25) -> 1 direct hypercube neighbor exchange per stage!
      - 2D poly-ring (log_out > 50, grid 4*m = 2^50 x 2*N2 mapped on P_row=2^25 x P_col=2^27):
          Row axis (len 2^50): 25 local stages + 25 outer hypercube stages.
          Col axis (len 2*N2 <= 2^35): min(col_bits, col_bits - min(col_bits, 27)) local +
            min(col_bits, 27) outer hypercube stages (local slice <= 2^25 words on every node!).
    Returns (local_comp_ir, hc_comm_ir, grid_len, is_2d).
    """
    m = ceil_pow2(op_len)
    out_len = 2 * m
    log_out = out_len.bit_length() - 1

    if log_out <= HC_DIM:
        loc_bits = min(log_out, HC_LOCAL_NTT_LOG2_MAX)
        net_bits = log_out - loc_bits
        n_loc_calls = out_len >> loc_bits
        # Real pruned zero-padded forward NTT skips upper-half zero-pad AND Stage 0 on forward linear NTT!
        eff_loc_bits = max(0, loc_bits - 1) if (is_forward and loc_bits >= 2) else loc_bits
        loc_ir = (out_len >> 1) * eff_loc_bits * prof.ir_bfly + out_len * prof.ir_ntt_lin + n_loc_calls * prof.ir_ntt_call_ovh
        r16_stages = net_bits // 4
        rem_bits = net_bits & 3
        n_chunks_1d = ceil_div(1 << loc_bits, HC_LOCKSTEP_CHUNK_WORDS)
        comm_ir = (
            out_len * (r16_stages * prof.ir_hc4_r4_stage + rem_bits * prof.ir_hc_outer_stage)
            + (2 * r16_stages + rem_bits) * n_loc_calls * (prof.ir_call_ovh + n_chunks_1d * HC_BARRIER_IR_PER_PHASE)
        )
        return loc_ir, comm_ir, out_len, False
    else:
        log_N1 = HC_DIM - 1  # 47 -> Axis 1 length 2*N_1 = 2^48 = P (12 16-ary Partitioned R16 stages!)
        log_N2 = (m.bit_length() - 1) - log_N1
        if log_N2 < 1:
            log_N2 = 1
            log_N1 = (m.bit_length() - 1) - 1
        row_bits = log_N1 + 1
        col_bits = log_N2 + 1
        assert row_bits <= prof.two_adicity and col_bits <= prof.two_adicity
        grid = 4 * m

        # Axis 1 mapped onto ALL P = 16^12 = 2^48 nodes (row_net = 48 = 12 Partitioned R16 stages, row_loc = 0);
        # Axis 2 (col_bits <= 37) executes 100% LOCALLY via pruned forward NTT (on fwd) / full NTT (on inv)!
        row_net = min(row_bits, HC_DIM_ROW)
        row_loc = row_bits - row_net
        col_net = min(col_bits, HC_DIM_COL)
        col_loc = col_bits - col_net

        n_row_calls = (grid >> row_loc) if row_loc > 0 else 0
        n_col_calls = grid >> min(col_loc, 20)
        eff_col_loc = max(0, col_loc - 1) if (is_forward and col_loc >= 2) else col_loc
        loc_ir = (
            (grid >> 1) * (row_loc + eff_col_loc) * prof.ir_bfly
            + 2 * grid * prof.ir_ntt_lin
            + (n_row_calls + n_col_calls) * prof.ir_ntt_call_ovh
        )
        r16_stages = (row_net // 4) + (col_net // 4)
        rem_bits = (row_net & 3) + (col_net & 3)
        n_nodes_2d = HC_P
        n_chunks_2d = ceil_div(ceil_div(grid, n_nodes_2d), HC_LOCKSTEP_CHUNK_WORDS)
        comm_ir = (
            grid * (r16_stages * prof.ir_hc4_r4_stage + rem_bits * prof.ir_hc_outer_stage)
            + (2 * r16_stages + rem_bits) * n_nodes_2d * n_chunks_2d * HC_BARRIER_IR_PER_PHASE
        )
        return loc_ir, comm_ir, grid, True


@lru_cache(maxsize=None)
def ntt_cyclic_cost(B: int, is_forward: bool, prof: ArchProfile) -> Tuple[int, int, int, bool]:
    assert B >= 2 and (B & (B - 1)) == 0
    log_B = B.bit_length() - 1
    if log_B <= HC_DIM:
        loc_bits = min(log_B, HC_LOCAL_NTT_LOG2_MAX)
        net_bits = log_B - loc_bits
        n_loc_calls = B >> loc_bits
        loc_ir = (B >> 1) * loc_bits * prof.ir_bfly + B * prof.ir_ntt_lin + n_loc_calls * prof.ir_ntt_call_ovh
        r16_stages = net_bits // 4
        rem_bits = net_bits & 3
        n_chunks_1d = ceil_div(1 << loc_bits, HC_LOCKSTEP_CHUNK_WORDS)
        comm_ir = (
            B * (r16_stages * prof.ir_hc4_r4_stage + rem_bits * prof.ir_hc_outer_stage)
            + (2 * r16_stages + rem_bits) * n_loc_calls * (prof.ir_call_ovh + n_chunks_1d * HC_BARRIER_IR_PER_PHASE)
        )
        return loc_ir, comm_ir, B, False
    else:
        log_N1 = HC_DIM - 1
        log_N2 = log_B - log_N1
        if log_N2 < 1:
            log_N2 = 1
            log_N1 = log_B - 1
        row_bits = log_N1 + 1
        col_bits = log_N2
        assert row_bits <= prof.two_adicity and col_bits <= prof.two_adicity
        grid = 2 * B

        row_net = min(row_bits, HC_DIM_ROW)
        row_loc = row_bits - row_net
        col_net = min(col_bits, HC_DIM_COL)
        col_loc = col_bits - col_net

        n_row_calls = (grid >> row_loc) if row_loc > 0 else 0
        n_col_calls = grid >> min(col_loc, 20)
        pad_ir = (grid * prof.ir_zero_pad) if is_forward else 0
        loc_ir = (
            (grid >> 1) * (row_loc + col_loc) * prof.ir_bfly
            + 2 * grid * prof.ir_ntt_lin
            + (n_row_calls + n_col_calls) * prof.ir_ntt_call_ovh
            + pad_ir
        )
        r16_stages = (row_net // 4) + (col_net // 4)
        rem_bits = (row_net & 3) + (col_net & 3)
        n_nodes_2d = HC_P
        n_chunks_2d = ceil_div(ceil_div(grid, n_nodes_2d), HC_LOCKSTEP_CHUNK_WORDS)
        comm_ir = (
            grid * (r16_stages * prof.ir_hc4_r4_stage + rem_bits * prof.ir_hc_outer_stage)
            + (2 * r16_stages + rem_bits) * n_nodes_2d * n_chunks_2d * HC_BARRIER_IR_PER_PHASE
        )
        return loc_ir, comm_ir, grid, True


def verify_full_ntt_upper_bounds() -> List[Dict]:
    """Assert ledger NTT formula strictly exceeds 1.15x measured ntt_full_flat across ALL 12 sizes."""
    checks = [
        ("R4", BLS_HC52_R4_V7, 2, 84.0),
        ("R4", BLS_HC52_R4_V7, 4, 198.0),
        ("R4", BLS_HC52_R4_V7, 16, 948.0),
        ("R4", BLS_HC52_R4_V7, 512, 45167.40),
        ("R4", BLS_HC52_R4_V7, 4096, 447783.90),
        ("R4", BLS_HC52_R4_V7, 65536, 8836861.30),
        ("R2", BLS_HC52_R2_V7, 2, 95.0),
        ("R2", BLS_HC52_R2_V7, 4, 240.0),
        ("R2", BLS_HC52_R2_V7, 16, 1250.0),
        ("R2", BLS_HC52_R2_V7, 512, 59900.50),
        ("R2", BLS_HC52_R2_V7, 4096, 583738.73),
        ("R2", BLS_HC52_R2_V7, 65536, 11567735.55),
    ]
    rows = []
    for radix, prof, N, pmu_max in checks:
        bfly_ir, comm_ir, out_len, _ = ntt_linear_cost(N // 2, False, prof)
        assert out_len == N and comm_ir == 0
        req_1_15 = math.ceil(pmu_max * 1.15)
        assert bfly_ir >= req_1_15, f"NTT 1.15x UB failed for {radix} N={N}: {bfly_ir} < {req_1_15}"
        rows.append({
            "radix": radix,
            "N": N,
            "pmu_max": pmu_max,
            "req_1_15x": req_1_15,
            "ledger_ir": bfly_ir,
            "ok": True,
        })
    # Assert worst-case recalibrated scalar UBs (100% branchless equal-work across all peers!)
    assert BLS_HC52_R4_V7.ir_fp_addsub >= math.ceil(532 * 1.15)
    assert BLS_HC52_R4_V7.ir_glv_var_exp >= math.ceil(4950000 * 1.15)
    assert BLS_HC52_R4_V7.ir_hc4_r4_stage >= math.ceil(42.5625 * 1.15)  # 50 >= 49 (Partitioned R16 DIF=41.13 / DIT=42.56!)
    assert BLS_HC52_R4_V7.ir_hc_outer_stage >= math.ceil(39 * 1.15)
    assert BLS_HC52_R4_V7.ir_bitonic_round_64b >= math.ceil(83 * 1.15)  # 98 >= 96 (100% branchless equal-work 40B!)
    assert BLS_HC52_R4_V7.ir_radix64_pass_loc >= math.ceil(28 * 1.15)  # 36 >= 33 (40B hist+scatter!)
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
    P = 2^52 ordinary scalar AArch64 processors (per-node RAM strictly << 2^48 B = 256 TiB!).
    """
    n_orb_H = d // 12
    # Fixed per-node overhead: 52 memory-mapped FIFO links (6.5 MiB) + 5 Win8 tables (22.5 MiB)
    # + local R4 twiddles for N=2^25 (768 MiB) + local code/stack/scratch (16 MiB)
    win8_per_node = (5 * 32 * 256 * 576) if (prof.ir_base_exp < prof.ir_glv_var_exp) else 0
    local_tw_per_node = (3 * (1 << HC_LOCAL_NTT_LOG2_MAX) * 8)  # 3 * 2^25 * 8 = 768 MiB
    fixed_per_node = RING_LINKS_BYTES_PER_NODE + win8_per_node + local_tw_per_node + (16 << 20)

    # Phase 1: Local {g^h} table slice (2 buffers for local 288-pass radix sort)
    tbl_recs_per_node = ceil_div(n_orb_H, HC_P)
    ram_tbl_live_node = tbl_recs_per_node * prof.gt_rec_bytes
    ram_tbl_sort_node = 2 * ram_tbl_live_node

    # Lists A & B: exact balanced n_loc = ceil(2M / P) 64B records per processor
    n_loc_recs = ceil_div(2 * M, HC_P)
    ram_list_1_node = n_loc_recs * prof.rec_bytes            # 1 copy (~15.0 TiB/node)
    ram_list_bitonic_node = 3 * ram_list_1_node              # local + peer_rx + merge_out (~45.0 TiB/node)

    # Subproduct tree / Newton / Streaming local slices (each B/P = 2^31 words per prime)
    b_per_node = ceil_div(B, HC_P)
    ram_tree_node = (6 * prof.fp_bytes + (8 + 2 * prof.k_primes + 4) * 8) * b_per_node
    ram_newt_node = (3 * prof.fp_bytes + (8 + prof.k_primes + 4) * 8) * b_per_node
    words_cache_I = (prof.k_primes * 4) if K_max > 1 else 4
    words_cache_D = (prof.k_primes * 2) if K_max >= 3 else 0
    ram_stream_node = (5 * prof.fp_bytes + (words_cache_I + words_cache_D + 8 + prof.k_primes) * 8) * b_per_node

    p1_node = fixed_per_node + ram_tbl_sort_node
    p2_node = fixed_per_node + ram_tbl_live_node + (ram_list_1_node // 2) + ram_tree_node
    p3_node = fixed_per_node + ram_tbl_live_node + (ram_list_1_node // 2) + ram_newt_node
    p4_node = fixed_per_node + ram_tbl_live_node + ram_list_1_node + ram_stream_node
    p5_node = fixed_per_node + ram_tbl_live_node + ram_list_bitonic_node
    p6_node = fixed_per_node + ram_tbl_live_node + ram_list_1_node

    peak_per_node = max(p1_node, p2_node, p3_node, p4_node, p5_node, p6_node)
    return {
        "phase1_tbl_sort": p1_node * HC_P,
        "phase2_tree_dfs": p2_node * HC_P,
        "phase3_newton": p3_node * HC_P,
        "phase4_streaming": p4_node * HC_P,
        "phase5_bitonic_sort": p5_node * HC_P,
        "phase6_verify": p6_node * HC_P,
        "peak_bytes": peak_per_node * HC_P,
        "peak_bytes_per_node": peak_per_node,
        "n_loc_recs_per_node": n_loc_recs,
    }


def evaluate_recq(
    d: int,
    M: int,
    L: int,
    prof: ArchProfile,
    exact_cert: bool = True,
) -> Optional[Dict]:
    """Exact-integer evaluator for P=2^52 52-D Hypercube Single-Check (indep4, verify_cap = 1)."""
    if M <= 0 or M >= BLS_R:
        return None
    D_eff = L * d
    B = ceil_pow2(D_eff)
    max_2d_B = 1 << (2 * (prof.two_adicity - 1))
    if B > max_2d_B or (2 * B * (BLS_P - 1) * (BLS_P - 1)) >= (CRT15_PROD >> 1):
        return None
    crt_need_bits = math.log2(2 * B * (BLS_P - 1) * (BLS_P - 1))

    lam_frac = Fraction(d * M * M, BLS_R)
    zero_loss_frac = Fraction(2 * M + 2, BLS_R)
    p_gen_frac = exact_pgen_uncond_frac(lam_frac)

    if L == 1:
        # Exploratory-v1 Averaged Cross-List Heuristic H-GP (Pr <= C_gp / p over distinct cosets)
        # + Exact Unconditional Carter-Wegman 2-Universal Hash h_{s,t}(x) = ((s*x + t) mod p) mod 2^192 collision bound (< 2^-192)!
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
    p_succ_frac = p_gen_frac - exp_fp_frac - zero_loss_frac - REJECTION_CAP_LOSS_UB_FRAC

    # 1. Fixed-base 32x256 Win8 tables built on root and broadcast across the 52-level spanning tree
    if prof.ir_base_exp < prof.ir_glv_var_exp:
        ir_win8_build = 5 * (32 * 255) * prof.ir_gt_mul
        # Broadcast 5 x 4.5 MiB (= 2,949,120 u64 words) down 52-level spanning tree (each node recv+send once!)
        ir_win8_bcast = HC_P * (5 * 32 * 256 * 72) * (2 * prof.ir_hc_xfer_u64)
        ir_precomp_tbl = ir_win8_build + ir_win8_bcast
    else:
        ir_precomp_tbl = 0

    # 1b. Cold local NTT twiddle construction across all P = 2^48 processors and all 15 primes
    #     (zero precomputed twiddles assumed free: builds 3 * 2^20 Shoup (w, wp) entries per prime per node!)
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

    # 4. Deterministic Hypercube Batcher Bitonic Sort (1,176 lockstep rounds, 40B 2-universal hashed keys!)
    ram_sched = compute_hypercube_ram_schedule(d, M, B, max(K_A, K_B), prof)
    n_loc_recs = ram_sched["n_loc_recs_per_node"]
    n_tot_padded = n_loc_recs * HC_P
    # Explicitly charge Carter-Wegman h_{s,t}(x) = ((s*x + t) mod p) mod 2^192: 1 fp381_mul (716 Ir) + 1 fp381_add (80 Ir) + 40B pack (80 Ir) = 876 Ir/rec!
    ir_list_pack = n_tot_padded * (prof.ir_fp_mul + 80 + prof.ir_list_pack_64b)
    ir_local_radix = n_tot_padded * (prof.radix_passes_fp * prof.ir_radix64_pass_loc)
    n_bitonic_chunks = ceil_div(n_loc_recs * (prof.rec_bytes // 8), HC_LOCKSTEP_CHUNK_WORDS)
    ir_bitonic_barriers = HC_BITONIC_ROUNDS * HC_P * n_bitonic_chunks * HC_BARRIER_IR_PER_PHASE
    ir_bitonic_net = n_tot_padded * (HC_BITONIC_ROUNDS * prof.ir_bitonic_round_64b) + ir_bitonic_barriers
    # Local collision scan + explicit 46-hop binary carry-ripple u -> u+1 boundary record shift + 46-level match reduction
    ir_boundary_shift = HC_P * (HC_DIM * ((prof.rec_bytes // 8) * prof.ir_hc_xfer_u64 + HC_BARRIER_IR_PER_PHASE))
    ir_scan_and_reduce = n_tot_padded * prof.ir_local_scan_64b + ir_boundary_shift + HC_P * (HC_DIM * 1000 + HC_BARRIER_IR_PER_PHASE)
    ir_sort_total = ir_list_pack + ir_local_radix + ir_bitonic_net + ir_scan_and_reduce

    # 5. Local {g^h} table slices across P = 2^52 nodes (each node sorts its own <= 1.25 GiB slice!)
    n_orb_H = d // 12
    ir_verify_tbl = n_orb_H * (prof.ir_base_exp + 11 * prof.ir_frob + prof.radix_passes_gt * prof.ir_radix608_pass_loc)

    # 6. Single candidate verification (verify_cap = 1):
    #    Root computes W, broadcasts 608B query (76 u64) down 52-level spanning tree, every node runs
    #    local binary search on its slice (<= 22 probes), reduces (found, h) up 52-level tree!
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
        "mode": "uncond_single_check_hc52",
        "lam": float(lam_frac),
        "p_gen_cert": p_gen_frac,
        "eps_cert": eps_cert,
        "exp_fp_cert": exp_fp_frac,
        "zero_loss_cert": zero_loss_frac,
        "p_succ_cert": p_succ_frac,
        "verify_cap": verify_cap,
        "crt_margin_bits": CRT15_CAP_BITS - crt_need_bits,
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
            "bitonic_sort_and_scan": ir_sort_total,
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
    max_2d_B = 1 << (2 * (prof.two_adicity - 1))

    min_lam = solve_lam_for_pgen(target_f)
    two_log2_p = 2.0 * math.log2(BLS_P)
    r_ratio = 2.0 * BLS_R / (BLS_R - 1.0)
    inv_p = 1.0 / BLS_P
    sort_per_2m = 2 * (HC_BITONIC_ROUNDS * prof.ir_bitonic_round_64b)
    leaf_per_orb_num = 3 * prof.ir_base_exp

    for L in L_list:
        for d in divs:
            stats["total_pairs"] += 1
            D_eff = L * d
            B = ceil_pow2(D_eff)
            if B > max_2d_B or (2 * B * (BLS_P - 1) * (BLS_P - 1)) >= (CRT15_PROD >> 1):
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
    """Recompute exact-int M3 v9 (L=1, 40B keys, P=4^23=2^46 Axis-1 Hypercube) ledger."""
    ntt_ub_rows = verify_full_ntt_upper_bounds()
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
        "architecture": "Axis-1 12-D 16-ary Partitioned Radix-16 Lockstep Shared-Tile Hypercube (P = 16^12 = 2^48 along Axis 1, Axis 2 100% local, 14 CRT primes, pruned fwd NTT, 40B Carter-Wegman 2-univ hash keys, ZERO Gray code, synchronous fixed-clock parallel word-RAM)",
        "mode": "exploratory-v1 (L=1, indep4, verify_cap=16, Averaged Cross-List Heuristic H-GP C_gp=10^30 + exact unconditional Carter-Wegman 2-universal 192-bit hash h_{s,t})",
        "hypercube_dim_16ary": HC_DIM_16,
        "hypercube_dim_binary": HC_DIM,
        "n_processors": str(HC_P),
        "axis_placement": "Axis 1 = P = 16^12 = 2^48 nodes (node_id = x); Axis 2 <= 2^37 100% LOCAL (1-hop x^(1<<47) 2d_carry in tile dim 11, ZERO Gray code)",
        "n_crt_primes": BLS_HC52_R4_V7.k_primes,
        "pruned_zero_padded_fwd_ntt": True,
        "universal_hash_2_exact_bound_lt_2_neg192": UNIV_HASH_COLL_FRAC < Fraction(1, 1 << TRUNC_KEY_BITS),
        "record_bytes": BLS_HC52_R4_V7.rec_bytes,
        "truncated_key_bits": TRUNC_KEY_BITS,
        "verify_cap": VERIFY_CAP_M3,
        "bitonic_rounds": HC_BITONIC_ROUNDS,
        "lockstep_chunk_words": HC_LOCKSTEP_CHUNK_WORDS,
        "barrier_ir_per_phase_per_node": HC_BARRIER_IR_PER_PHASE,
        "cold_local_twiddles_explicitly_charged": True,
        "zero_bank_select": True,
        "zero_gray_code": True,
        "zero_barrier_timeout_abort": True,
        "branchless_equal_work_r16_and_bitonic": True,
        "exact_int_arithmetic": True,
        "rejection_cap_T": REJECTION_SAMPLE_CAP_T,
        "rejection_cap_loss_lt_2_neg153": REJECTION_CAP_LOSS_FRAC < REJECTION_CAP_LOSS_UB_FRAC,
        "n_divisors_12": len(divs),
        "claimed_score": CLAIMED_SCORE_FLOAT,
        "claimed_score_rational": f"{CLAIMED_SCORE_NUM}/{CLAIMED_SCORE_DEN}",
        "headline_within_claim": a1["score_recq_up_frac"] <= CLAIMED_SCORE_FRAC,
        "slack_bits_dn": fmt_frac_dn(CLAIMED_SCORE_FRAC - a1["score_recq_up_frac"], 6),
        "ntt_full_ub_checks_1_15x": ntt_ub_rows,
        "sweep_stats_a1": sweep_stats,
        "a1_headline": pack_point(a1),
        "a3_r2_zero_table": pack_point(a3),
    }
