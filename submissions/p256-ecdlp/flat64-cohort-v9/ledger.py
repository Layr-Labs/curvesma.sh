#!/usr/bin/env python3
"""Exact pure-Fraction rational certificate for flat64-cohort-v9 (p256-ecdlp).

Zero floating point in any certified quantity: every probability bound, cost row,
memory bound, log2 enclosure, and no-LS64 sensitivity figure is computed with
exact Python fractions.Fraction arithmetic directly from the assembled .s files.
"""

from __future__ import annotations
from fractions import Fraction
import math
import os
import re
from typing import Dict, List, Tuple

# =============================================================================
# 1. Protected NIST P-256 (SEC 2 v2.0 Section 2.4.2) & Cost-Model Constants
# =============================================================================
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
R256 = 1 << 256
EPS = R256 - P
C_UNIT = 1000
SUCCESS_TARGET = Fraction(39, 100)

# =============================================================================
# 2. Architecture Parameters (100% Flat 64-bit grid72, Zero Custom Bridge)
# =============================================================================
N_NODES = 1 << 72                  # 2^36 x 2^36 2D processor grid (grid72)
SIDE = 1 << 36                     # peers along each row / column
K_COH = 1 << 10                    # 1,024 nodes per contiguous row Y-cohort
N_COH = N_NODES // K_COH           # 2^62 independent Y-cohorts
N_POOLS = 2048                     # 2,048 completely disjoint cohort X-pools (zero swap duplicates!)
COHS_PER_POOL = N_COH // N_POOLS   # 2^51 cohorts per pool
P_X = 28                           # 28 mined 1-word Montgomery-delta X-pairs per node
M_X = 2 * P_X                      # 56 permanent X points per node
PAIRS_PER_POOL = P_X * K_COH       # 28,672 distinct pairs per pool (57,344 X's/pool)
P_GLOBAL = N_POOLS * PAIRS_PER_POOL  # 58,720,256 globally distinct endpoint-disjoint pairs
D_STAR_BITS = 58                   # 0 < ((x2 - x1) * 2^64) mod P < 2^58

# 6-window flat 64-bit lookup tables:
#   tau0, c1 : (43, 43, 42, 43, 43, 42) -> 5 * 2^43 rows
#   comb     : (43, 43, 42, 43, 43, 43) -> 5.5 * 2^43 rows (win5=43b absorbs branchless MontSqr carry!)
WINS_STD = (43, 43, 42, 43, 43, 42)
WINS_COMB = (43, 43, 42, 43, 43, 43)
ROWS_STD = sum(1 << w for w in WINS_STD)    # 5 * 2^43
ROWS_COMB = sum(1 << w for w in WINS_COMB)  # 11 * 2^42

# Exact real-value R/2^192Z LDEC label error envelope (proof.md Section 3.3):
#   Delta_A in [0, 12 + 12*2^-21), Delta_B in [0, 9), {R_real} in [0, 1):
#   X+Y: (-12.00001, +10) cap Z = [-12, +9]; X-Y: (-21.00001, +1) cap Z = [-21, 0];
#   Union: [-21, +9] -> exact 21 + 9 = 30 forbidden residues mod 2^18!
ERR_LO = -21
ERR_HI = 9
BAD_RESIDUES = ERR_HI - ERR_LO     # 30
GUARD_BITS = 18
KEY_BITS = 192 - GUARD_BITS        # 174 exact key bits (L[255:82]: 36 d0 + 28 L2_lo + 64 L1 + 36 d1 + 10 L0_tag)

# Run geometry & Hash Table (14.0 EiB = 7 * 2^55 x 64B 2-slot buckets = 7 * 2^56 x 32B slots):
G_GRP = 512                        # sequential stopping groups
B_Y = 2048                         # Y-batch size for gfp_inv_p256 batching (114,688 inc/inv!)
L_SEG = 1 << 20                    # 1,048,576 Y-steps = 512 * B_Y (strictly segment-local batches!)
assert L_SEG % B_Y == 0
BATCHES_PER_SEG = L_SEG // B_Y     # 512 batches per segment (zero cross-segment batching!)
SEGS_PER_GRP = 3_980_000           # tuned so mu_g ~ 11.0, load_max ~ 0.474 on 7*2^56 slots, Y_TOT < 2^51!
Y_PER_GRP = SEGS_PER_GRP * L_SEG
Y_TOT_FULL = G_GRP * Y_PER_GRP
LEAVES_PER_NODE_FULL = Y_TOT_FULL * 2 * M_X
S_MAX = N_NODES * LEAVES_PER_NODE_FULL
C_SEG_TOT = N_COH * G_GRP * SEGS_PER_GRP
L_SEG_LEAVES = K_COH * L_SEG * 2 * M_X
M_COH_LEAVES = K_COH * 2 * M_X

# Hash table & strict finite capacity caps:
HH_BKTS = 7 << 55                  # 7 * 2^55 x 64B buckets = 14.0 EiB per node
HH_SLOTS = 2 * HH_BKTS             # 7 * 2^56 x 32B slots per node
N_BKTS_TOT = N_NODES * HH_BKTS     # 7 * 2^127 total 64B buckets across cluster
N_SLOTS_TOT = 2 * N_BKTS_TOT       # 7 * 2^128 total 32B slots across cluster
PROBE_CAP = 128                    # hard linear-probing cap in home_block_p256 (256 slots!)
CAND_CAP = 1 << 37                 # 2^37 candidates/home (8 TiB/node)
REQ_CAP_NODE = 1 << 37             # 2^37 resolution queries/node (8 TiB/node)
T_REJ = 16                         # hard RNDR / modular rejection retry cap everywhere

# Phase-0 mining parameters (pairwise-independent chains + deterministic radix-sort Sidon filter):
P0_CHAINS_PER_NODE = 1 << 22
P0_CHAIN_LEN = 1 << 20
P0_PTS_PER_NODE = P0_CHAINS_PER_NODE * P0_CHAIN_LEN  # 2^42
P0_CHAINS_TOT = N_NODES * P0_CHAINS_PER_NODE         # 2^94
P0_PTS_TOT = N_NODES * P0_PTS_PER_NODE               # 2^114
P0_RECV_CAP = 1 << 46                                # 16x mean 2^42 per node (4 PiB)
P0_SID_SLACK = 1 << 20                               # 1,048,576 slack pairs for deterministic Sidon filter
P0_RECV_SLACK = 1 << 18                              # 262,144 slack pairs for P0_RECV_CAP overflow
P0_TAKE = P_GLOBAL + P0_SID_SLACK                    # 59,768,832 chain-disjoint pairs entering Sidon filter
P0_SID_FILTER_WC = 1 << 70                           # conservative WC insns for 16-pass radix-sort Sidon filter

# =============================================================================
# 3. Exact Rational Helpers (Zero Floating Point!)
# =============================================================================
def floor_frac_at_scale(x: Fraction, scale: int) -> Fraction:
    return Fraction((x.numerator * scale) // x.denominator, scale)


def ceil_frac_at_scale(x: Fraction, scale: int) -> Fraction:
    return Fraction((x.numerator * scale + x.denominator - 1) // x.denominator, scale)


def ceil_sqrt_frac(x: Fraction, scale: int = 10**24) -> Fraction:
    """Exact rational upper bound >= sqrt(x) via integer isqrt (zero floating point)."""
    assert x >= 0
    if x == 0:
        return Fraction(0, 1)
    # Find smallest k >= 0 with (k / scale)^2 >= x  <=>  k^2 >= ceil(x * scale^2)
    s2 = scale * scale
    need = (x.numerator * s2 + x.denominator - 1) // x.denominator
    k = math.isqrt(need)
    if k * k < need:
        k += 1
    out = Fraction(k, scale)
    assert out * out >= x
    return out


def exp_neg_upper(x: Fraction, terms: int = 40) -> Fraction:
    """Exact rational upper bound on exp(-x) for x >= 0 via halving + alternating Taylor."""
    assert x >= 0
    k = 0
    y = x
    while y > Fraction(1, 2):
        y /= 2
        k += 1
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    n_even = terms if (terms % 2 == 0) else terms + 1
    for j in range(1, n_even + 1):
        term = -term * y / j
        s += term
    for _ in range(k):
        s = s * s
    return s


def exp_pos_upper(x: Fraction, terms: int = 24) -> Fraction:
    """Exact rational upper bound on exp(x) for 0 <= x <= 1."""
    assert 0 <= x <= 1
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    for j in range(1, terms + 1):
        term = term * x / j
        s += term
    s += 2 * term / (terms + 1)
    return s


def ln_enclosure(x: Fraction, terms: int = 44) -> Tuple[Fraction, Fraction]:
    """Exact rational enclosure [lo, hi] for ln(x), x > 0, using atanh series."""
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    m = x / (Fraction(1 << e, 1) if e >= 0 else Fraction(1, 1 << (-e)))
    while m >= Fraction(4, 3):
        m /= 2
        e += 1
    while m < Fraction(2, 3):
        m *= 2
        e -= 1

    def _ln_near_1(v: Fraction) -> Tuple[Fraction, Fraction]:
        u = (v - 1) / (v + 1)
        u2 = u * u
        s = Fraction(0, 1)
        p = u
        for j in range(terms):
            s += p / (2 * j + 1)
            p *= u2
        rem = abs(p) / ((2 * terms + 1) * (1 - u2))
        if u >= 0:
            return 2 * s, 2 * (s + rem)
        return 2 * (s - rem), 2 * s

    ln_m_lo, ln_m_hi = _ln_near_1(m)
    l1_lo, l1_hi = _ln_near_1(Fraction(5, 4))
    l2_lo, l2_hi = _ln_near_1(Fraction(128, 125))
    ln2_lo = 3 * l1_lo + l2_lo
    ln2_hi = 3 * l1_hi + l2_hi
    if e >= 0:
        return ln_m_lo + e * ln2_lo, ln_m_hi + e * ln2_hi
    return ln_m_lo + e * ln2_hi, ln_m_hi + e * ln2_lo


def log2_enclosure(x: Fraction, terms: int = 40) -> Tuple[Fraction, Fraction]:
    """Exact rational enclosure [lo, hi] for log2(x), x > 0."""
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    m = x / (Fraction(1 << e, 1) if e >= 0 else Fraction(1, 1 << (-e)))
    while m >= 2:
        m /= 2
        e += 1
    while m < 1:
        m *= 2
        e -= 1
    if m == 1:
        return Fraction(e, 1), Fraction(e, 1)
    m_lo = floor_frac_at_scale(m, 10**30)
    m_hi = ceil_frac_at_scale(m, 10**30)
    lm_lo, _ = ln_enclosure(m_lo, terms)
    _, lm_hi = ln_enclosure(m_hi, terms)
    l2_lo, l2_hi = ln_enclosure(Fraction(2, 1), terms)
    return Fraction(e, 1) + lm_lo / l2_hi, Fraction(e, 1) + lm_hi / l2_lo


def fmt_frac_floor(x: Fraction, digits: int) -> str:
    scale = 10 ** digits
    v = (x.numerator * scale) // x.denominator
    s = f"{v:0{digits + 1}d}"
    return f"{s[:-digits]}.{s[-digits:]}"


def fmt_frac_ceil(x: Fraction, digits: int) -> str:
    scale = 10 ** digits
    v = (x.numerator * scale + x.denominator - 1) // x.denominator
    s = f"{v:0{digits + 1}d}"
    return f"{s[:-digits]}.{s[-digits:]}"


# =============================================================================
# 4. Exact Static Assembly Parser & Disjoint 64-Bit Virtual Address Layout
# =============================================================================
def _parse_blocks(asm_text: str) -> Dict[str, List[str]]:
    blocks: Dict[str, List[str]] = {}
    cur = "__top__"
    blocks[cur] = []
    for raw in asm_text.splitlines():
        s = raw.split("//", 1)[0].split(";", 1)[0].strip()
        if not s or s.startswith("."):
            continue
        while ":" in s:
            m = re.match(r"^([A-Za-z_.$][A-Za-z0-9_.$]*)\s*:\s*(.*)$", s)
            if not m:
                break
            cur = m.group(1)
            blocks.setdefault(cur, [])
            s = m.group(2).strip()
        if s:
            blocks.setdefault(cur, []).append(s)
    return blocks


def parse_kernel_counts(base_dir: str) -> Dict[str, int]:
    """Parse exact static hot/cold/WC instruction & LS64 counts directly from the 3 .s files."""
    fwd_txt = open(os.path.join(base_dir, "field_fwd_p256.s"), encoding="utf-8").read()
    bwd_txt = open(os.path.join(base_dir, "bwd_emit_p256.s"), encoding="utf-8").read()
    rt_txt = open(os.path.join(base_dir, "route_home_p256.s"), encoding="utf-8").read()
    bf = _parse_blocks(fwd_txt)
    bb = _parse_blocks(bwd_txt)
    br = _parse_blocks(rt_txt)

    def n(d: Dict[str, List[str]], *lbls: str) -> int:
        return sum(len(d[l]) for l in lbls)

    def ls64_extra(d: Dict[str, List[str]], *lbls: str) -> int:
        """Conservative no-LS64 replacement cost: every ld64b/st64b -> 4x ldp/stp = +3 insns."""
        c = 0
        for l in lbls:
            for ins in d[l]:
                if ins.split()[0].lower() in ("ld64b", "st64b"):
                    c += 3
        return c

    # 1. Core field ops (gfp_mul_p256 and gfp_sqr_p256 are 100% branchless strictly canonical [0, P)!):
    gfp_mul_wc = n(bf, "gfp_mul_p256")
    gfp_sqr_wc = n(bf, "gfp_sqr_p256")
    gfp_sub_wc = n(bf, "gfp_sub_mod_p", "L_gsub_ok")
    gfp_add_c = n(bf, "gfp_add_mod_p_canon")
    gfp_shl64_wc = n(bf, "gfp_shl64_mod_p", "L_sh64_chk")
    yprep_frac_wc = n(bf, "yprep_frac256_p256") + 9 * n(bf, "L_yf_loop") + n(bf, "L_yf_done")
    sqn_pro = n(bf, "gfp_sqr_n_p256")
    sqn_body = n(bf, "L_sqn_loop")
    gfp_inv_wc = (
        n(bf, "gfp_inv_p256")
        + 10 * sqn_pro
        + 254 * sqn_body
        + 255 * gfp_sqr_wc
        + 13 * gfp_mul_wc
    )
    # Exact all-path worst-case count of ychain_batch_p256(B) directly from field_fwd_p256.s:
    #   For B >= 1 lanes: 5B - 3 muls, 6B subs, B sqrs, 1 inv, plus exact control/pro/epi insns.
    yc_pro = n(bf, "ychain_batch_p256")
    yc_fwd_head = n(bf, "L_yc_fwd")
    yc_fwd_l0 = n(bf, "L_yc_fwd_l0")
    yc_fwd_mul = n(bf, "L_yc_mul")
    yc_fnext = n(bf, "L_yc_fnext")
    yc_mid = n(bf, "L_yc_mid")
    yc_bwd_head = n(bf, "L_yc_bwd")
    yc_bwd_mul = n(bf, "L_yc_bwd_mul")
    yc_last = n(bf, "L_yc_last")
    yc_add = n(bf, "L_yc_add")
    yc_epi = n(bf, "L_yc_epi")
    ychain_per_lane_wc = (
        yc_fwd_head + yc_fwd_mul + yc_fnext + yc_bwd_head + yc_bwd_mul + yc_add
        + 5 * gfp_mul_wc + 6 * gfp_sub_wc + 1 * gfp_sqr_wc
    )
    ychain_const_wc = (
        yc_pro + yc_mid + gfp_inv_wc + yc_epi
        + (yc_fwd_l0 - yc_fwd_mul) + (yc_last - yc_bwd_mul) - 3 * gfp_mul_wc
    )
    ychain_2048_wc = ychain_const_wc + B_Y * ychain_per_lane_wc
    assert ls64_extra(bf, "ychain_batch_p256", "L_yc_fwd", "L_yc_fwd_l0", "L_yc_mul",
                      "L_yc_fnext", "L_yc_mid", "L_yc_bwd", "L_yc_bwd_mul",
                      "L_yc_last", "L_yc_add", "L_yc_epi") == 0
    yprep_wc = (
        n(bf, "yprep_p256", "L_yp_t2_ok") + 5 * n(bf, "L_yp_cf")
        + gfp_sqr_wc + gfp_sub_wc + gfp_mul_wc + 6 * gfp_add_c + 4 * gfp_shl64_wc + 9 * yprep_frac_wc
    )
    ypipe_tx_wc = n(bf, "ypipe_tx_entry_p256") + (n(bf, "L_yptx_wait") - 2) + n(bf, "L_yptx_send")
    ypipe_tx_ls64 = ls64_extra(bf, "L_yptx_send")
    ypipe_pro_epi = n(bf, "y_pipe_step_p256", "L_ypipe_done")
    ypipe_entry_wc = (
        n(bf, "L_ypipe_wait")
        + n(bf, "L_ypipe_xfer", "L_ypipe_nofwd_hdr", *(f"L_ypipe_nf_{i}" for i in range(10)))
    )
    ypipe_entry_ls64 = ls64_extra(
        bf, "L_ypipe_xfer", "L_ypipe_nofwd_hdr", *(f"L_ypipe_nf_{i}" for i in range(10))
    )

    # 2. fwd_pair_p256 (merged 64B PQ_buf, x30 loop counter):
    fwd_epi = 10  # ldr x14 + 2 stp + 6 ldp + ret
    fwd_pro_epi = n(bf, "fwd_pair_p256") + fwd_epi
    fwd_loop_pre_sub = n(bf, "L_fp_loop") - 6
    fwd_loop_mid_pre_sub = n(bf, "L_fp_efold_ok") - 6
    fwd_loop_tail = n(bf, "L_fp_mm_done") - fwd_epi
    fwd_pair_hot = fwd_loop_pre_sub + fwd_loop_mid_pre_sub + fwd_loop_tail
    fwd_pair_wc = fwd_pair_hot + 12  # efold sub P (6) + MontRed sub P (6)
    fwd_pair_ls64 = ls64_extra(bf, "L_fp_loop")

    # 3. bwd_pair_p256 (branchless MontSqr, 1-shot i2 + cold fold2, ld64b inv & carry_fold):
    bwd_pro = n(bb, "bwd_pair_p256")
    bwd_epi = 7
    bwd_i12_hot = n(bb, "L_bp_loop") - 6
    bwd_bn_hot = n(bb, "L_bp_i12_done") - 6
    bwd_tmx2_hot = n(bb, "L_bp_bn_done") - 6
    bwd_i1_hot = n(bb, "L_bp_tmx2_ok") - 6
    bwd_i2_hot = n(bb, "L_bp_i1_done") - 9  # 9 insns inside 1st-fold (2 orr + 4 sub + b.cs + subs + cbnz)
    bwd_i2_fold1 = 9
    bwd_i2_fold2_step = n(bb, "L_bp_i2_fold2")  # 8 insns per 2nd-fold pass (max 2 passes in WC -> 16)
    bwd_x1_hot = n(bb, "L_bp_i2_done", "L_flp_ret_x1")
    bwd_x2_hot = n(bb, "L_flm_ret_x1", "L_flp_ret_x2") + (n(bb, "L_flm_ret_x2") - bwd_epi)
    bwd_pair_hot = bwd_i12_hot + bwd_bn_hot + bwd_tmx2_hot + bwd_i1_hot + bwd_i2_hot + bwd_x1_hot + bwd_x2_hot
    # 4 conditional 6-insn sub P's (I_12, B_next, t-x2, i_1; MontSqrs are 100% branchless!) + i2 fold1 (9) + 2*fold2 (16):
    bwd_pair_wc_arith = bwd_pair_hot + 4 * 6 + bwd_i2_fold1 + 2 * bwd_i2_fold2_step
    bwd_pair_ls64 = ls64_extra(bb, "L_bp_loop", "L_bp_i12_done", "L_bp_i2_done", "L_flm_ret_x1")
    bwd_flush_stub_wrap = n(bb, "L_flp_x1")

    # 4. Route, Home (8x unrolled, 1-insn umulh 14.0 EiB, fast 64-bit L1 filter), Ideal-Coin Gate, ZVA, Builders:
    gate_wc = n(br, "gate_p256")       # exact 6-insn constant-time ideal random-word gate
    gate_no_retry = gate_wc

    btx_128 = n(br, "block_tx_128_p256") + 4 * n(br, "L_btx_loop")
    btx_128_ls64 = 4 * ls64_extra(br, "L_btx_loop")

    r1_pro_epi = n(br, "relay1_block_p256") + 5
    r1_iter_hot = (
        n(br, "L_r1_loop",
          *(f"L_r1_retA_{u}" for u in range(8)),
          *(f"L_r1_retB_{u}" for u in range(7)))
        + (n(br, "L_r1_retB_7") - 5)
    )
    r1_128_hot = r1_pro_epi + 8 * r1_iter_hot
    r1_128_ls64 = 8 * ls64_extra(br, "L_r1_loop", *(f"L_r1_retB_{u}" for u in range(7)))
    r1_flush_stub_wrap = n(br, "L_r1_flA_0")

    hb_pro_epi = n(br, "home_block_p256") + 8
    hb_iter_hot = (
        n(br, "L_hb_loop",
          *(f"L_hb_next_A{u}" for u in range(8)),
          *(f"L_hb_next_B{u}" for u in range(7)))
        + (n(br, "L_hb_next_B7") - 8)
    )
    hb_128_hot = hb_pro_epi + 8 * hb_iter_hot
    hb_128_ls64_hot = 8 * ls64_extra(
        br, "L_hb_loop",
        *(f"L_hb_next_A{u}" for u in range(8)),
        *(f"L_hb_next_B{u}" for u in range(7)),
    )
    # Cold entry when Slot 0 occupied & Slot 1 empty (bl + cmp + b.eq + tbnz + 2 stp + ret + b = 8 insns!):
    hb_cold_enter_s1 = 2 + n(br, "L_hb_probe_A", "L_hb_c1_init_A")
    # Cold full-bucket setup (mov 256 + str + cmp + b.eq = 4 insns, once if primary bucket full):
    hb_cold_full_init = n(br, "L_hb_full_A")
    # Per extra bucket probed (adv + chk1 miss = 15 insns!):
    hb_cold_step_miss = n(br, "L_hb_adv_A", "L_hb_chk1_A")
    # Full 102-bit verify + candidate store on 64-bit L1 match (WC includes all verify + store insns):
    hb_cold_cand_hit = n(br, "L_hb_v0_init_A")
    hb_cold_step_ls64 = ls64_extra(br, "L_hb_adv_A")

    zva_loop_64 = n(br, "L_zva_loop")
    tt_loop = n(br, "L_tt_loop")
    tc1_loop = n(br, "L_tc1_loop")
    tcb_loop = n(br, "L_tcb_loop")

    # 5. Count-aware end-of-group partial drain kernels (0 <= k <= 128 valid records, zero stale tail!):
    dtx_pro = n(br, "drain_tx_var_p256")
    dtx_loop = n(br, "L_dtx_loop")
    dtx_odd = n(br, "L_dtx_odd")
    dtx_full2 = n(br, "L_dtx_full2")
    dtx_done = n(br, "L_dtx_done")
    # Worst case across k in [0, 128]: k=127 (63 full2 + 1 odd) vs k=128 (64 full2):
    dtx_var_wc = dtx_pro + 63 * (dtx_loop + dtx_full2) + max(dtx_loop + dtx_full2, dtx_loop + dtx_odd) + dtx_done
    dtx_var_ls64 = ls64_extra(br, "drain_tx_var_p256") + 64 * ls64_extra(br, "L_dtx_loop", "L_dtx_full2")

    dr1_pro = n(br, "drain_relay1_var_p256")
    dr1_iter = n(br, "L_dr1_loop", "L_dr1_retA", "L_dr1_retB")
    dr1_done = n(br, "L_dr1_done")
    dr1_var_wc = dr1_pro + 64 * dr1_iter + dr1_done
    dr1_fl_wrap = max(n(br, "L_dr1_flA"), n(br, "L_dr1_flB"))
    dr1_var_ls64 = ls64_extra(br, "drain_relay1_var_p256") + 64 * ls64_extra(br, "L_dr1_loop")

    dhb_pro = n(br, "drain_home_var_p256")
    dhb_iter = n(br, "L_dhb_loop", "L_dhb_next_A", "L_dhb_next_B")
    dhb_done = n(br, "L_dhb_done")
    dhb_var_hot_wc = dhb_pro + 64 * dhb_iter + dhb_done
    dhb_var_ls64 = ls64_extra(br, "drain_home_var_p256") + 64 * ls64_extra(br, "L_dhb_loop", "L_dhb_next_A")
    assert n(br, "L_dhb_occ_A") == 2 and n(br, "L_dhb_occ_B") == 2

    # 6. Level-ordered bounded-FIFO schedulers & distributed binary-tree quiescence barriers (exact from .s!):
    txr_wrap = n(br, "tx_row_sched_p256") + (n(br, "L_txr_poll") - 2) + n(br, "L_txr_send")
    txc_wrap = n(br, "tx_col_sched_p256") + (n(br, "L_txc_poll") - 2) + n(br, "L_txc_send")
    dtxc_wrap = n(br, "drain_tx_col_sched_p256") + (n(br, "L_dtxc_poll") - 2) + n(br, "L_dtxc_send")
    dtxr_wrap = n(br, "drain_tx_row_sched_p256") + (n(br, "L_dtxr_poll") - 2) + n(br, "L_dtxr_send")
    wfe_iter_wc = max(
        n(br, "L_txr_poll"),
        n(br, "L_txc_poll"),
        n(br, "L_dtxc_poll"),
        n(br, "L_dtxr_poll"),
        n(bf, "L_yptx_wait"),
        n(bf, "L_ypipe_wait", "L_ypipe_wfe"),
        n(br, "L_bdt_col_poll"),
        n(br, "L_bdt_row_poll"),
        n(br, "L_bs_poll", "L_bs_chk_bar"),
        n(br, "L_bs_m4"),
        n(br, "L_br_poll", "L_br_chk_bar"),
        n(br, "L_br_m4"),
    )
    rx_row_disp_wc = max(
        2 + n(br, "L_txr_rx"),
        2 + n(br, "L_txc_rx_row"),
        2 + n(br, "L_dtxc_rx_row"),
        2 + n(br, "L_dtxr_rx"),
        2 + n(bf, "L_yptx_rx_row"),
        2 + n(bf, "L_ypipe_rx_row"),
        2 + n(br, "L_bdt_c_rxrow"),
        2 + max(n(br, "L_bdt_r_rxrow"), 3 + n(br, "L_bdt_r_rxrow_v")),
        2 + max(n(br, "L_bs_rxrow"), 3 + n(br, "L_bs_rxrow_v")),
        2 + max(n(br, "L_br_rxrow"), 3 + n(br, "L_br_rxrow_v")),
    )
    rx_col_disp_wc = max(
        4 + n(br, "L_txc_rx_col"),
        4 + n(br, "L_dtxc_rx_col"),
        4 + n(bf, "L_yptx_rx_col"),
        4 + n(bf, "L_ypipe_rx_col"),
        4 + max(n(br, "L_bdt_c_rxcol"), 2 + n(br, "L_bdt_c_rxcol_v")),
        5 + max(n(br, "L_bs_rxcol"), 2 + n(br, "L_bs_rxcol_v")),
        5 + max(n(br, "L_br_rxcol"), 2 + n(br, "L_br_rxcol_v")),
    )
    bar_drain_tx_wc = n(br, "bar_drain_tx_p256") + (n(br, "L_bdt_col_poll") - 2) + n(br, "L_bdt_done") + wfe_iter_wc
    bar_send_wc = n(br, "bar_send_p256") + (n(br, "L_bs_poll", "L_bs_chk_bar") - 2) + n(br, "L_bs_send") + wfe_iter_wc
    bar_recv_wc = n(br, "bar_recv_p256") + (n(br, "L_br_poll", "L_br_chk_bar") - 2) + n(br, "L_br_recv") + wfe_iter_wc
    bar_tree_pass_wc = (
        n(br, "bar_tree_pass_p256", "L_bt_up_done", "L_bt_bcast", "L_bt_done")
        + 2 * n(br, "L_bt_up_loop")
        + 3 * bar_recv_wc
        + 3 * bar_send_wc
    )
    bar_quiesce_wc = (
        n(br, "bar_quiesce_axis_p256")
        + max(
            n(br, "L_bq_pass2_col"),
            n(br, "L_bq_fin_row", "L_bq_pass2_row"),
        )
        + n(br, "L_bq_pass2")
        + bar_drain_tx_wc
        + 2 * bar_tree_pass_wc
    )
    # Full per-node distributed quiescence + 2D global stop per group (4 axis quiesces + 2 global-stop passes):
    bar_grp_per_node = 4 * bar_quiesce_wc + 2 * bar_tree_pass_wc
    bar_grp_ls64 = 10 * 3 * (ls64_extra(br, "L_bs_send") + ls64_extra(br, "L_br_recv"))

    return {
        "gfp_mul_wc": gfp_mul_wc,
        "gfp_sqr_wc": gfp_sqr_wc,
        "gfp_sub_wc": gfp_sub_wc,
        "gfp_shl64_wc": gfp_shl64_wc,
        "gfp_inv_wc": gfp_inv_wc,
        "ychain_per_lane_wc": ychain_per_lane_wc,
        "ychain_const_wc": ychain_const_wc,
        "ychain_2048_wc": ychain_2048_wc,
        "yprep_wc": yprep_wc,
        "ypipe_tx_wc": ypipe_tx_wc,
        "ypipe_tx_ls64": ypipe_tx_ls64,
        "ypipe_pro_epi": ypipe_pro_epi,
        "ypipe_entry_wc": ypipe_entry_wc,
        "ypipe_entry_ls64": ypipe_entry_ls64,
        "fwd_pro_epi": fwd_pro_epi,
        "fwd_pair_hot": fwd_pair_hot,
        "fwd_pair_wc": fwd_pair_wc,
        "fwd_pair_ls64": fwd_pair_ls64,
        "bwd_pro_epi": bwd_pro + bwd_epi,
        "bwd_pair_hot": bwd_pair_hot,
        "bwd_pair_wc_arith": bwd_pair_wc_arith,
        "bwd_i2_fold1": bwd_i2_fold1,
        "bwd_i2_fold2_step": bwd_i2_fold2_step,
        "bwd_pair_ls64": bwd_pair_ls64,
        "bwd_flush_stub_wrap": bwd_flush_stub_wrap,
        "gate_no_retry": gate_no_retry,
        "gate_wc": gate_wc,
        "btx_128": btx_128,
        "btx_128_ls64": btx_128_ls64,
        "r1_128_hot": r1_128_hot,
        "r1_128_ls64": r1_128_ls64,
        "r1_flush_stub_wrap": r1_flush_stub_wrap,
        "hb_128_hot": hb_128_hot,
        "hb_128_ls64_hot": hb_128_ls64_hot,
        "hb_cold_enter_s1": hb_cold_enter_s1,
        "hb_cold_full_init": hb_cold_full_init,
        "hb_cold_step_miss": hb_cold_step_miss,
        "hb_cold_cand_hit": hb_cold_cand_hit,
        "hb_cold_step_ls64": hb_cold_step_ls64,
        "zva_loop_64": zva_loop_64,
        "tt_loop": tt_loop,
        "tc1_loop": tc1_loop,
        "tcb_loop": tcb_loop,
        "dtx_var_wc": dtx_var_wc,
        "dtx_var_ls64": dtx_var_ls64,
        "dr1_var_wc": dr1_var_wc,
        "dr1_fl_wrap": dr1_fl_wrap,
        "dr1_var_ls64": dr1_var_ls64,
        "dhb_var_hot_wc": dhb_var_hot_wc,
        "dhb_var_ls64": dhb_var_ls64,
        "txr_wrap": txr_wrap,
        "txc_wrap": txc_wrap,
        "dtxc_wrap": dtxc_wrap,
        "dtxr_wrap": dtxr_wrap,
        "wfe_iter_wc": wfe_iter_wc,
        "rx_row_disp_wc": rx_row_disp_wc,
        "rx_col_disp_wc": rx_col_disp_wc,
        "bar_drain_tx_wc": bar_drain_tx_wc,
        "bar_send_wc": bar_send_wc,
        "bar_recv_wc": bar_recv_wc,
        "bar_tree_pass_wc": bar_tree_pass_wc,
        "bar_quiesce_wc": bar_quiesce_wc,
        "bar_grp_per_node": bar_grp_per_node,
        "bar_grp_ls64": bar_grp_ls64,
    }


def fixed_layout() -> Dict[str, object]:
    """Explicit disjoint 64-bit flat virtual address layout inside [0, 2^64) per node."""
    tbl_bytes = (P_X * ROWS_STD + M_X * ROWS_STD + M_X * ROWS_COMB) * 64
    seed_segs_per_node = G_GRP * SEGS_PER_GRP
    regions = [
        ("HH_TABLE",     0x0000_0000_0000_0000, HH_BKTS * 64),             # 14.0000 EiB (7 * 2^61 B)
        ("TABLES",       0xE000_0000_0000_0000, tbl_bytes),                # 0.4063 EiB
        ("HOP1_STAGE",   0xE800_0000_0000_0000, SIDE * 8192),              # 512 TiB (8 KiB stride)
        ("HOP2_STAGE",   0xE808_0000_0000_0000, SIDE * 8192),              # 512 TiB (8 KiB stride)
        ("HOP1_PTRS",    0xE810_0000_0000_0000, SIDE * 8),                 # 512 GiB
        ("HOP2_PTRS",    0xE810_0080_0000_0000, SIDE * 8),                 # 512 GiB
        ("PHASE0_BUF",   0xE820_0000_0000_0000, P0_RECV_CAP * 64),         # 4 PiB (64B/rec)
        ("SEED_ARCHIVE", 0xE860_0000_0000_0000, seed_segs_per_node * 128), # ~243 GiB
        ("CAND_BUF",     0xE870_0000_0000_0000, CAND_CAP * 64),            # 8 TiB
        ("REQ_BUF",      0xE878_0000_0000_0000, REQ_CAP_NODE * 64),        # 8 TiB
        ("SCRATCH_CODE", 0xE880_0000_0000_0000, 1 << 28),                  # 256 MiB (incl. NodeCtx, stacks, code)
        ("PORT_MMIO",    0xF000_0000_0000_0000, 0x1000),                   # 4 KiB 5-port MMIO register window
        ("HW_FIFOS",     0xF000_0000_0000_1000, 18_176),                   # 17.75 KiB 1-pkt FIFOs (COL+ROW+YPIPE+BAR_COL+BAR_ROW)
    ]
    regions_sorted = sorted(regions, key=lambda t: t[1])
    prev_end = 0
    for name, start, size in regions_sorted:
        assert start % 64 == 0 and size > 0
        assert start >= prev_end, f"Overlap at {name}: {hex(start)} < {hex(prev_end)}"
        end = start + size
        assert end <= (1 << 64), f"Region {name} exceeds 2^64!"
        prev_end = end
    per_node_bytes = sum(sz for _, _, sz in regions)
    cluster_bytes = N_NODES * per_node_bytes
    node_l2_lo, node_l2_hi = log2_enclosure(Fraction(per_node_bytes, 1))
    clus_l2_lo, clus_l2_hi = log2_enclosure(Fraction(cluster_bytes, 1))
    return {
        "regions": [(nm, hex(st), sz) for nm, st, sz in regions],
        "per_node_bytes": per_node_bytes,
        "per_node_log2_hi": node_l2_hi,
        "cluster_bytes": cluster_bytes,
        "cluster_log2_lo": clus_l2_lo,
        "cluster_log2_hi": clus_l2_hi,
        "fits_in_64bit": True,
    }


# =============================================================================
# 5. Complete Exact Rational Certificate (Zero Heuristics, Zero Weil, |E_good|-8)
# =============================================================================
def compute_certificate(base_dir: str) -> Dict[str, object]:
    cnt = parse_kernel_counts(base_dir)
    lay = fixed_layout()
    assert Y_TOT_FULL < (1 << 52), "u_tot must fit in 52 bits"

    # 5A. Phase-0 Mining & Deterministic Sidon Filter (Pairwise-Indep Chains)
    B_p0 = (P + (1 << D_STAR_BITS) - 1) // (1 << D_STAR_BITS)
    q_p0_lb = Fraction(1, B_p0) - Fraction(2, R * B_p0) - Fraction(2, R)
    p0_cross_pairs = (P0_CHAINS_TOT * (P0_CHAINS_TOT - 1) // 2) * P0_CHAIN_LEN * P0_CHAIN_LEN
    mu_p0_lb = Fraction(p0_cross_pairs, 1) * q_p0_lb
    q_p0_max = Fraction(2 * (1 << D_STAR_BITS), R)
    mu_p0_ub = Fraction(p0_cross_pairs, 1) * q_p0_max
    r_pair_adj = Fraction(R, R - 1)
    var_p0_3ch = Fraction(P0_CHAINS_TOT * (P0_CHAIN_LEN ** 2) * (P0_PTS_TOT ** 2), 1) * (q_p0_max ** 2)
    var_p0_2ch = Fraction((P0_CHAINS_TOT ** 2) * (P0_CHAIN_LEN ** 4), 2) * r_pair_adj * (q_p0_max ** 2)
    var_p0_ub = mu_p0_ub + var_p0_3ch + var_p0_2ch
    delta_p0_reuse = var_p0_3ch + 2 * var_p0_2ch
    p0_target = P0_TAKE + P0_RECV_SLACK + 2
    assert mu_p0_lb > p0_target, f"mu_p0_lb={float(mu_p0_lb)} <= target={p0_target}"
    delta_p0_count = var_p0_ub / ((mu_p0_lb - p0_target) ** 2)
    # Exact max curve points per 72-bit prefix z[255:184]: <= 2 * 2^184 points (all prefixes < floor(p/2^184) have 2^184 z-values):
    q_p0_node_ub = Fraction(2 * (1 << (256 - 72)), R)
    p0_node_mean = Fraction(P0_PTS_TOT, 1) * q_p0_node_ub
    p0_node_var = p0_node_mean + Fraction(P0_CHAINS_TOT * (P0_CHAIN_LEN ** 2), 1) * r_pair_adj * (q_p0_node_ub ** 2)
    E_p0_ovf = mu_p0_ub * (p0_node_var / ((Fraction(P0_RECV_CAP - 2 * P0_CHAIN_LEN, 1) - p0_node_mean) ** 2))
    delta_p0_recv_loss = E_p0_ovf / Fraction(P0_RECV_SLACK, 1)

    # Unconditional pre-selection Sidon-filter bound over all 8 (m, k) topologies (proof.md Sec 2.3 Lemma 1(5)):
    #   Masked Topology-C count N_tilde_bad_C := N_bad_C * 1_{W_reuse = 0} kills every partial-chain overlap!
    E_bad_C = Fraction(P0_PTS_TOT ** 4, 1) * q_p0_max / Fraction(R, 1)
    E_bad_C_shared = Fraction(64 * (P0_PTS_TOT ** 6), 1) * q_p0_max / Fraction(R * R, 1)
    E_bad_C2 = E_bad_C + E_bad_C * E_bad_C + E_bad_C_shared
    p_sid_C = E_bad_C2 / Fraction((1 << 18) ** 2, 1)
    E_bad_other = (
        Fraction(16, 1) * (mu_p0_ub ** 4) / Fraction(R, 1)       # Topology A (m=4, k=4): <= (16/3)*mu^4/R <= 16*mu^4/R
        + Fraction(16, 1) * (mu_p0_ub ** 3) / Fraction(R, 1)     # Topology B (m=4, k=3): <= 16*mu^3/R
        + Fraction(64, 1) * (mu_p0_ub ** 3) / Fraction(R, 1)     # Case 3a    (m=3, k=3): <= (64/3)*mu^3/R <= 64*mu^3/R
        + Fraction(64, 1) * (mu_p0_ub ** 2) / Fraction(R, 1)     # Case 3b    (m=3, k=2): <= 32*mu^2/R <= 64*mu^2/R
        + Fraction(20, 1) * (mu_p0_ub ** 2) / Fraction(R, 1)     # Case 2a    (m=2, k=2): 10 eqs (incl. +-3) -> 20*mu^2/R
        + Fraction(4 * P0_PTS_TOT * P0_PTS_TOT, R)               # Case 2b    (m=2, k=1): 8 eqs (incl. +-3), drop bin -> 4*N_pts^2/R
        + Fraction(2, 1) * mu_p0_ub / Fraction(R, 1)             # Case 1     (m=1, k=1): 0 on P_raw <= 2*mu/R
    )
    p_sid_other = E_bad_other / Fraction(1 << 17, 1)
    delta_p0_sidon = p_sid_C + p_sid_other

    # Exact-size-2 linear Phase-0 bin scan (<= 1 pair / 2 recs on EVERY path, zero quadratic heavy-bin work!):
    # Preserves 100% of Z_mine whenever no 2^58-bin contains >= 3 Phase-0 points (event {T_bin3 == 0}):
    delta_p0_bin3 = (
        Fraction(P0_PTS_TOT * (P0_PTS_TOT - 1) * (P0_PTS_TOT - 2), 6) * (q_p0_max ** 2)
        + Fraction(P0_CHAINS_TOT * P0_CHAIN_LEN * (P0_CHAIN_LEN - 1) * P0_PTS_TOT, 2) * r_pair_adj * (q_p0_max ** 2)
        + Fraction(P0_CHAINS_TOT * P0_CHAIN_LEN * (P0_CHAIN_LEN - 1), 2) * q_p0_max
    )
    p_rej_r_once = Fraction(R256 - R + 1, R256)
    p_rej_p_once = Fraction(EPS + 1, R256)
    delta_p0_rej = Fraction(3 * P0_CHAINS_TOT, 1) * (p_rej_r_once ** T_REJ)
    delta_phase0 = delta_p0_count + delta_p0_reuse + delta_p0_recv_loss + delta_p0_bin3 + delta_p0_sidon + delta_p0_rej

    # 5B. Good-Point Set E_good, Expanded-Cell Preimages (Lemma 4A), 2-Wise Hash f(x)
    width_192_ub = (P + (1 << 192) - 1) // (1 << 192)
    E_bad_ub = 2 * BAD_RESIDUES * (1 << KEY_BITS) * width_192_ub + 1
    E_good_lb = R - E_bad_ub
    eta_guard = Fraction(E_bad_ub, R)
    E_good_cond_lb = E_good_lb - 8

    w_174_exp = (((1 << GUARD_BITS) + BAD_RESIDUES) * P + (1 << 192) - 1) // (1 << 192) + 2
    w_164_exp = (((1 << 28) + BAD_RESIDUES) * P + (1 << 192) - 1) // (1 << 192) + 2
    w_136_exp = (1 << 28) * w_164_exp
    w_node_exp = (1 << 92) * w_164_exp

    def v_count_L_bkts(L: int) -> int:
        return (1 << 28) * ((L * 512 + 6) // 7) * w_164_exp

    w_1bkt_v_ub = v_count_L_bkts(1)
    q_key174_f_approx = Fraction(2 * w_174_exp, P - 1)
    q_key174_det = Fraction(2 * w_174_exp, R)
    q_node_cond_det = Fraction(2 * w_node_exp, E_good_cond_lb)
    bkt_mass_pass_cond = Fraction(N_BKTS_TOT * 2 * w_1bkt_v_ub, E_good_cond_lb)
    bkt_mass_pass_uncond = Fraction(N_BKTS_TOT * 2 * w_1bkt_v_ub, R)

    eps_hash = Fraction(1, 1 << 20)

    def q_L_eff(L: int) -> Fraction:
        return (Fraction(1, 1) + eps_hash) * Fraction(v_count_L_bkts(L), P)

    def p_heavy_fixed_b(L: int) -> Fraction:
        mu_S = Fraction((R - 1) * v_count_L_bkts(L), P)
        return Fraction(2, 1) / (eps_hash * eps_hash * mu_S)

    # Cross-pool collision rate & Chen-Stein survival upper bound:
    p_pair_lb = Fraction(2 * E_good_cond_lb, R * R) * Fraction(R - 3, R - 1)
    p_pair_ub = Fraction(2, R)
    cross_pool_coh_pairs = (N_POOLS * (N_POOLS - 1) // 2) * COHS_PER_POOL * COHS_PER_POOL
    L_coh_grp = SEGS_PER_GRP * L_SEG * M_COH_LEAVES
    Gamma_unit = cross_pool_coh_pairs * L_coh_grp * L_coh_grp
    r_adj = Fraction(R * R, (R - 1) * (R - 1))

    ps: List[Fraction] = [Fraction(1, 1)]
    for g in range(1, G_GRP + 1):
        Gamma_g = Gamma_unit * g * g
        S_g = (S_MAX * g) // G_GRP
        mu_g_lb = Fraction(Gamma_g, 1) * p_pair_lb
        b1_g = Fraction(4 * Gamma_g * S_g * L_SEG_LEAVES, 1) * (p_pair_ub ** 2)
        b2_1seg_g = Fraction(4 * Gamma_g * S_g * L_SEG_LEAVES, 1) * (p_pair_ub ** 2)
        b2_2seg_g = Fraction(2 * Gamma_g * L_SEG_LEAVES * L_SEG_LEAVES, 1) * (p_pair_ub ** 2) * r_adj
        cs_g = ceil_frac_at_scale(
            exp_neg_upper(floor_frac_at_scale(mu_g_lb, 10**24), 28) + b1_g + b2_1seg_g + b2_2seg_g,
            10**24,
        )
        ps.append(min(Fraction(1, 1), cs_g))
    for g in range(1, G_GRP + 1):
        assert ps[g] <= ps[g - 1]

    p_no_coll_full = ps[G_GRP]
    Gamma_tot = Gamma_unit * G_GRP * G_GRP
    mu_g_full_lb = Fraction(Gamma_tot, 1) * p_pair_lb
    mu_ub = Fraction(Gamma_tot, 1) * p_pair_ub
    sum_ps = sum(ps[:G_GRP])
    E_factor = sum_ps / Fraction(G_GRP, 1)
    E_inc_open = Fraction(S_MAX, 2) * E_factor

    # -------------------------------------------------------------------------
    # 5C. Theorem 0: Selection-Bias-Free Fixed-Pair Capacity & Probing Bounds
    # -------------------------------------------------------------------------
    # Effective asymptotic expanded-cell slot load at full run:
    load_slot_asymp = Fraction(S_MAX, 2) * q_L_eff(1 << 20) / Fraction(1 << 20, 1)
    assert load_slot_asymp < Fraction(1, 2), f"load_slot_asymp={float(load_slot_asymp)}"

    # (1) Fixed-pair linear-probing drop (PROBE_CAP = 128 buckets = 256 slots on 7 * 2^55 buckets):
    # Exact 6-line fixed-b 2-wise-hash reduction (proof.md Section 5.2):
    #   For each scale [L_cur, L_hi] covering [PROBE_CAP, HH_BKTS]:
    #     - Either colliding segments (c1, c2) send >= 1 extra leaf into I_{L_hi, b*} (for L_hi <= 2^40, prob <= p_win_extra;
    #       for L_hi > 2^40, subtract deterministic max 2*L_SEG_LEAVES from k_need instead!),
    #     - OR b* in Bad_run(f, W_{-e}, L_hi) := { b : N_{-e}(I_{L_hi, b}) >= k_need }, whose conditional prob given I_e=1
    #       is <= bkt_mass_pass_cond * max_b Pr_{f, W_{-e}}[ N_{-e}(I_{L_hi, b}) >= k_need ]!
    #   For a FIXED b, split on Heavy_f(L_hi, b) (prob <= p_heavy_fixed_b(L_hi)), and on its complement take
    #   min(Two-Step Bernoulli Chernoff, Elementary Chebyshev) using exact 2-wise independence of f for E_{f,c}[C(X_c, 2)]!
    delta_probe_fixed = Fraction(0, 1)
    L_cur = PROBE_CAP
    n_probe_scales = 0
    while L_cur <= HH_BKTS:
        if L_cur < 512:
            L_hi = min(512, L_cur + 3)
        else:
            L_hi = min(HH_BKTS, (5 * L_cur) // 4)
        n_probe_scales += 1
        q_hi = q_L_eff(L_hi)
        v_hi_ratio = Fraction(v_count_L_bkts(L_hi), P)
        mu_hi = Fraction(S_MAX, 1) * q_hi
        p_hvy = p_heavy_fixed_b(L_hi)

        # Colliding segments (c1, c2) extra-leaf bound vs deterministic subtraction:
        use_det_c12 = (2 * L_cur - 2 > 4 * L_SEG_LEAVES + mu_hi)
        if use_det_c12:
            k_need = 2 * L_cur - 2 - 2 * L_SEG_LEAVES
            p_win_extra = Fraction(0, 1)
        else:
            k_need = 2 * L_cur - 2
            # Exact 2-wise hash bound for same-Y siblings (x != x* -> <= |I|/ (P-1), x == x* -> <= 2/E_good_cond_lb)
            # + 2-wise uniform other steps of (c1, c2):
            p_win_extra = (
                Fraction(2 * (M_COH_LEAVES - 1), 1)
                * (Fraction(v_count_L_bkts(L_hi), P - 1) + Fraction(2, E_good_cond_lb))
                + Fraction(2 * L_SEG_LEAVES, 1) * Fraction(2 * v_count_L_bkts(L_hi), R) * r_adj
            )
        assert mu_hi < k_need, f"mu_hi={float(mu_hi)} >= k_need={k_need} at L={L_cur}"

        # Exact E_{f,c}[X_c(b)*(X_c(b)-1)] over ALL pairs of distinct leaves in segment c (NO Lemma 3 needed!):
        #   - x(l1) == x(l2): prob <= 2/R (same-Y) or 2/(R-1) (diff-Y), times v_hi_ratio
        #   - x(l1) != x(l2): by 2-wise independence of f, Pr_f[both in I] <= v_hi_ratio^2!
        pair_prob_seg = Fraction(2, R - 1) * v_hi_ratio + v_hi_ratio * v_hi_ratio
        sum_seg_pairs = Fraction(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * pair_prob_seg

        # Bound 1 (Fixed-b Two-Step Bernoulli Chernoff):
        rho = ceil_frac_at_scale(mu_hi / Fraction(k_need, 1), 10**12)
        assert rho < 1
        alpha_ub = ceil_frac_at_scale(rho * exp_pos_upper(Fraction(1, 1) - rho, 18), 10**9)
        assert alpha_ub < 1
        exp_pow = min(k_need, 1024)
        p_bern = Fraction(1, 1)
        base_p = alpha_ub
        rem_e = exp_pow
        while rem_e > 0:
            if rem_e & 1:
                p_bern = ceil_frac_at_scale(p_bern * base_p, 10**30)
            rem_e >>= 1
            if rem_e > 0:
                base_p = ceil_frac_at_scale(base_p * base_p, 10**30)
        b_chern_fixed_b = p_hvy + sum_seg_pairs + p_bern

        # Bound 2 (Fixed-b Elementary Chebyshev on N_{-e}(I_{L_hi, b})):
        #   sum_c E_{f,c}[X_c^2] = sum_c E[X_c] + 2 * sum_c E[C(X_c, 2)] <= mu_hi + 2 * sum_seg_pairs!
        gap = Fraction(k_need, 1) - mu_hi
        b_cheb_fixed_b = p_hvy + (mu_hi + 2 * sum_seg_pairs) / (gap * gap)

        scale_bound = p_win_extra + bkt_mass_pass_cond * min(b_chern_fixed_b, b_cheb_fixed_b)
        delta_probe_fixed += ceil_frac_at_scale(scale_bound, 10**24)
        if L_hi == HH_BKTS:
            break
        L_cur = L_hi + 1

    # (2) Fixed-pair CAND_CAP = 2^37 at e's home node H(Z*) (expanded cells covering ALL E_good + E_bad records!):
    E_cand_h_fixed = (
        Fraction(S_MAX * S_MAX, 2) * q_key174_det * r_adj * q_node_cond_det
        + Fraction(S_MAX * M_COH_LEAVES, 2) * q_node_cond_det * (q_key174_f_approx + Fraction(2, R))
        + Fraction(2 * L_SEG_LEAVES * S_MAX, 1) * q_key174_det
        + Fraction(L_SEG_LEAVES * L_SEG_LEAVES, 1) * q_key174_det * r_adj
        + Fraction(M_COH_LEAVES * M_COH_LEAVES, 1) * (q_key174_f_approx + Fraction(2, R))
    )
    delta_cand_fixed = E_cand_h_fixed / Fraction(CAND_CAP - 1, 1)

    # (3) Fixed-pair REQ_CAP_NODE = 2^37 at e's two source nodes (expanded cells covering ALL E_good + E_bad records!):
    E_req_node_fixed = (
        Fraction(LEAVES_PER_NODE_FULL * S_MAX, 1) * q_key174_det
        + Fraction(LEAVES_PER_NODE_FULL * LEAVES_PER_NODE_FULL, 1) * q_key174_det * r_adj
        + Fraction(LEAVES_PER_NODE_FULL * M_COH_LEAVES, 1) * (q_key174_f_approx + Fraction(2, R))
    )
    delta_req_fixed = Fraction(2, 1) * E_req_node_fixed / Fraction(REQ_CAP_NODE - 1, 1)

    # Selection-bias-free Theorem 0 weighted union bound over ALL Gamma_tot cross-pool pairs:
    delta_cap_fixed = delta_probe_fixed + delta_cand_fixed + delta_req_fixed
    delta_cap_tot = mu_ub * delta_cap_fixed

    # (4) Bounded rejection-sampling exhaustion (T_REJ = 16 for hash (M_hash, A_hash), segment seeds & batch blinds):
    n_batches_tot = N_NODES * (Y_TOT_FULL // B_Y)
    delta_rej_main = (
        Fraction(2, 1) * (p_rej_p_once ** T_REJ)
        + Fraction(3 * C_SEG_TOT, 1) * (p_rej_r_once ** T_REJ)
        + Fraction(n_batches_tot, 1) * (p_rej_p_once ** T_REJ)
    )

    # (5) Global zero-denominator / zero-product batch inversion exclusion across ALL incidences + ychain steps:
    #   Across S_MAX/2 incidences + S_MAX/(2*M_X) main Y-steps + P0_PTS_TOT Phase-0 steps, probability that ANY
    #   Montgomery batch inversion anywhere encounters x_Y == x_X or Y == O is <= 2*S_MAX/R < 2^-126.9!
    delta_zero_batch = Fraction(2 * S_MAX, R)

    # Combined detection/abort failure event E_fail_det (used BOTH in lo_run AND in actual-stopping E_run!):
    delta_fail_det = ceil_frac_at_scale(delta_phase0 + delta_cap_tot + delta_rej_main + delta_zero_batch, 10**24)
    delta_tot = p_no_coll_full + delta_fail_det
    lo_run = Fraction(1, 1) - delta_tot
    assert lo_run > Fraction(999, 1000), f"lo_run too low: {float(lo_run)}"

    # Gate K_gate (exact least 128-bit integer with (K_gate / 2^128) * lo_run >= 39/100):
    R128 = 1 << 128
    need_num = SUCCESS_TARGET.numerator * R128 * lo_run.denominator
    need_den = SUCCESS_TARGET.denominator * lo_run.numerator
    K_gate = (need_num + need_den - 1) // need_den
    p_gate = Fraction(K_gate, R128)
    assert p_gate * lo_run >= SUCCESS_TARGET
    assert Fraction(K_gate - 1, R128) * lo_run < SUCCESS_TARGET

    # -------------------------------------------------------------------------
    # 5D. Exact Expected-Work Cost Ledger (Zero Heuristics, All Work Included Once!)
    # -------------------------------------------------------------------------
    # (A) Hot arithmetic + emit per incidence:
    #   Exact zero-heuristic conditional probabilities (explicitly guarding lazy [P, R) & zero-batch operands!):
    #     - fwd efold (6 insns): sum_lo + c*EPS >= 2^256 (1<=c<=6) requires q_j mod P in [EPS, 7*EPS)
    #       -> <= 24 * EPS / R (< 2^-27)!
    #     - fwd P_j, bwd I_12, bwd B_next, bwd i_1 (6 insns each): <= 1/2 + 16*EPS/R by exact Theorem 1
    #       (r_1 -> P - r_1 or sigma_1 -> -sigma_1, explicitly excluding all lazy [P, R) & zero-product inputs!)
    #     - bwd t - x_2 (6 insns): 100% DETERMINISTIC WORST CASE!
    #     - bwd i_2 fold1 (9 insns): <= 1/2 + 4*2^58/2^64 + 16*EPS/R = 9/16 + 16*EPS/R (exact sigma_1 + D_STAR_BITS=58!)
    #     - bwd i_2 fold2 (2*8=16 insns WC): <= 2*2^(256-(64-58))/R + 4*EPS/R = 1/32 + 4*EPS/R (exact counting!)
    #     - bwd MontSqr(i_1) & MontSqr(i_2): 100% BRANCHLESS (carry in comb win5)!
    p_efold = Fraction(24 * EPS, R)
    p_thm1_lazy = Fraction(1, 2) + Fraction(16 * EPS, R)
    p_i2_f1 = Fraction(1, 2) + Fraction(4 * (1 << D_STAR_BITS), 1 << 64) + Fraction(16 * EPS, R)
    p_i2_f2 = Fraction(2 * (1 << (256 - (64 - D_STAR_BITS))), R) + Fraction(4 * EPS, R)

    fwd_pair_exp = Fraction(cnt["fwd_pair_hot"], 1) + 6 * p_efold + 6 * p_thm1_lazy
    bwd_pair_exp = (
        Fraction(cnt["bwd_pair_hot"], 1)
        + 6 * p_thm1_lazy                               # I_12 (Thm 1 via sigma_1 + lazy guard)
        + 6 * p_thm1_lazy                               # B_next (Thm 1 via r_1 + lazy guard)
        + Fraction(6, 1)                                # t - x_2 (100% deterministic WC!)
        + 6 * p_thm1_lazy                               # i_1 (Thm 1 via sigma_1 + lazy guard)
        + cnt["bwd_i2_fold1"] * p_i2_f1                 # i_2 1st fold (exact sigma_1 + D_STAR_BITS=58 + lazy guard)
        + (2 * cnt["bwd_i2_fold2_step"]) * p_i2_f2      # i_2 2nd fold WC (exact counting + lazy guard)
    )
    inst_fwd_per_inc = (fwd_pair_exp * P_X + cnt["fwd_pro_epi"]) / M_X
    inst_bwd_per_inc = (bwd_pair_exp * P_X + cnt["bwd_pro_epi"]) / M_X

    leader_per_Y = (
        Fraction(cnt["ychain_2048_wc"], B_Y)
        + Fraction(cnt["yprep_wc"], 1)
        + Fraction(cnt["ypipe_tx_wc"] + cnt["wfe_iter_wc"], 1)
        + Fraction(2_400_000, L_SEG)
    )
    per_Y_per_inc = (
        Fraction(cnt["gfp_inv_wc"], B_Y * M_X)
        + Fraction(
            cnt["ypipe_entry_wc"] + 2 * cnt["wfe_iter_wc"] + Fraction(cnt["ypipe_pro_epi"], B_Y) + 16,
            M_X,
        )
        + leader_per_Y / (K_COH * M_X)
        + Fraction(40, M_X)
    )
    inst_leaf_hot = inst_fwd_per_inc + inst_bwd_per_inc + per_Y_per_inc

    # (B) Explicit 2-hop 128-record block transport + deadlock-free bounded-FIFO schedulers + Home insert:
    # Packet-Event Charging Theorem (proof.md Sec 2.5): every TX/RX transition charges <= wfe_iter_wc (10 insns)
    # and every incoming packet charges <= rx_col_disp_wc (10) / rx_row_disp_wc (7) wrapper insns!
    r1_fl_wc = max(cnt["r1_flush_stub_wrap"], cnt["dr1_fl_wrap"])
    hop1_sched_per_blk = cnt["txc_wrap"] + cnt["rx_col_disp_wc"] + 2 * cnt["wfe_iter_wc"]
    hop2_sched_per_blk = cnt["txr_wrap"] + cnt["rx_row_disp_wc"] + 2 * cnt["wfe_iter_wc"]
    xport_hot_per_rec = (
        Fraction(cnt["bwd_flush_stub_wrap"] + cnt["btx_128"] + hop1_sched_per_blk, 128)
        + Fraction(cnt["r1_128_hot"], 128)
        + Fraction(r1_fl_wc + cnt["btx_128"] + hop2_sched_per_blk, 128)
        + Fraction(cnt["hb_128_hot"], 128)
    )

    # Exact Stopping-Time Conditional Probing Cost E[1_{W_g = 0} * C_g^cold] (proof.md Sec 5.4):
    C_PROBE_MAX = cnt["hb_cold_enter_s1"] + cnt["hb_cold_full_init"] + PROBE_CAP * cnt["hb_cold_step_miss"]
    L_WIN_OWN = 2 * L_SEG_LEAVES + PROBE_CAP
    # Own-segment proximity probability (within [-L_WIN_OWN, +PROBE_CAP-1] buckets; 2x overlap + zero-batch guard!):
    w_own_prox_v = v_count_L_bkts(L_WIN_OWN + PROBE_CAP)
    p_own_prox = (
        Fraction(M_COH_LEAVES - 1, 1) * (Fraction(2 * w_own_prox_v, P - 1) + Fraction(2, R))
        + Fraction(L_SEG_LEAVES, 1) * Fraction(2 * w_own_prox_v, R) * r_adj
        + Fraction(2 * L_SEG * M_X, R)
    )
    # Leave-one-segment-out geometric cover over [L_WIN_OWN, HH_BKTS] for T_g^{(-c_g)}:
    p_own_run_uncond = Fraction(0, 1)
    L_wcur = L_WIN_OWN
    while L_wcur <= HH_BKTS:
        L_whi = min(HH_BKTS, (5 * L_wcur) // 4)
        q_whi = q_L_eff(L_whi)
        v_whi = Fraction(v_count_L_bkts(L_whi), P)
        mu_whi = Fraction(S_MAX, 1) * q_whi
        k_wneed = 2 * L_wcur - L_SEG_LEAVES
        assert mu_whi < k_wneed
        gap_w = Fraction(k_wneed, 1) - mu_whi
        pair_w = Fraction(2, R - 1) * v_whi + v_whi * v_whi
        sum_pairs_w = Fraction(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * pair_w
        p_w_cheb = p_heavy_fixed_b(L_whi) + (mu_whi + 2 * sum_pairs_w) / (gap_w * gap_w)
        p_own_run_uncond += ceil_frac_at_scale(bkt_mass_pass_uncond * p_w_cheb, 10**24)
        if L_whi == HH_BKTS:
            break
        L_wcur = L_whi + 1

    # Unconditional Heavy_f + D_pair(f, b') + segment-local zero-batch guard + long-tail >= PROBE_CAP slack:
    p_heavy_and_dpair_uncond = Fraction(PROBE_CAP + 1, 1) * delta_probe_fixed + Fraction(S_MAX, R)
    for L in range(1, PROBE_CAP + 1):
        v_r = Fraction(v_count_L_bkts(L), P)
        p_h_L = bkt_mass_pass_uncond * p_heavy_fixed_b(L)
        p_oth2_L = bkt_mass_pass_uncond * Fraction(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * (
            Fraction(2, R - 1) * v_r + v_r * v_r
        )
        p_heavy_and_dpair_uncond += (L + 1) * (p_h_L + p_oth2_L)
    p_heavy_and_dpair_uncond = ceil_frac_at_scale(p_heavy_and_dpair_uncond, 10**24)

    # Efron-Stein bounded difference per independent segment S_c = ((b_c,c_c,s_c), {r_{1,c,b}}_{b=0}^{511})
    # holding BOTH (f, sigma_1) fixed; w_{b'} <= (2*w_1bkt_v_ub + 2*B_Y*M_X)/R includes zero-batch guard!
    w_1bkt_es_num = 2 * w_1bkt_v_ub + 2 * B_Y * M_X
    Delta_ES = Fraction(2 * PROBE_CAP * L_SEG_LEAVES * C_PROBE_MAX * w_1bkt_es_num, R)
    Delta_ES_steps = Fraction(2 * PROBE_CAP * L_SEG_LEAVES * PROBE_CAP * w_1bkt_es_num, R)

    fact2 = [1] * (PROBE_CAP + 1)
    fact2p1 = [1] * (PROBE_CAP + 1)
    f_cur = 1
    for L in range(1, PROBE_CAP + 1):
        f_cur *= (2 * L - 1) * (2 * L)
        fact2[L] = f_cur
        fact2p1[L] = f_cur * (2 * L + 1)

    q1_eff = q_L_eff(1)
    L_EXACT = 14
    # Per-group exact E[1_{W_g = 0} * C_g^probe] summed over g = 0..G_GRP-1 (measured in insns/inc weighted by ps):
    cold_probe_sum_insns = Fraction(0, 1)
    cold_probe_sum_steps = Fraction(0, 1)
    es_total_slack_insns = Fraction(0, 1)
    es_total_slack_steps = Fraction(0, 1)
    C_SEG_GRP = N_COH * SEGS_PER_GRP
    L_GRP_LEAVES = S_MAX // G_GRP
    for g in range(G_GRP):
        S_g_end = (S_MAX * (g + 1)) // G_GRP
        C_g = (g + 1) * C_SEG_GRP
        u1_g = ceil_frac_at_scale(Fraction(S_g_end, 2) * q1_eff, 10**12)
        u_tail = ceil_frac_at_scale(Fraction(S_g_end, 2) * q_L_eff(L_EXACT + 1) / (L_EXACT + 1), 10**12)
        a_tail = ceil_frac_at_scale(u_tail * exp_pos_upper(Fraction(1, 1) - u_tail, 18), 10**12)
        assert a_tail < 1
        a2_t = a_tail * a_tail

        # f-independent deterministic Bernoulli Chernoff bounds for group g:
        #   - p_s0_ovf_g: overflow into Slot 0 of b' from [b'-L, b'-1] having >= 2L+1 primary leaves
        #   - p_full1_g: primary bucket full (m = 1, [b'+1-L, b'] having >= 2L primary leaves)
        #   - e_extra_bkts_g: sum_{m=1}^{128} Pr[P_extra >= m] <= sum_L min(L, 128) * p_L
        p_s0_ovf_g = Fraction(0, 1)
        e_extra_bkts_g = Fraction(0, 1)
        p_full1_g = Fraction(0, 1)
        for L in range(1, L_EXACT + 1):
            u_L = ceil_frac_at_scale(Fraction(S_g_end, 2) * q_L_eff(L) / L, 10**12)
            a_L = ceil_frac_at_scale(u_L * exp_pos_upper(Fraction(1, 1) - u_L, 18), 10**12)
            a_L_pow = ceil_frac_at_scale(a_L ** (2 * L), 10**18)
            mu_L = 2 * L * u_L
            b_comb = ceil_frac_at_scale((mu_L ** (2 * L)) / fact2[L], 10**18)
            p_L = min(b_comb, a_L_pow)
            e_extra_bkts_g += L * p_L
            p_full1_g += p_L
            # Exact >= 2L+1 bound for Slot-0 overflow from [b'-L, b'-1]:
            #   min(mu_L^(2L+1)/(2L+1)!, ((2L/(2L+1))*u_L * exp(1 - (2L/(2L+1))*u_L))^(2L+1))
            #   Note (2L/(2L+1))*u_L < u_L and t*exp(1-t) is strictly increasing on [0,1], so a_L^(2L+1) is a valid UB!
            b_comb_ovf = ceil_frac_at_scale((mu_L ** (2 * L + 1)) / fact2p1[L], 10**18)
            a_ovf_pow = ceil_frac_at_scale(a_L_pow * a_L, 10**18)
            p_s0_ovf_g += min(b_comb_ovf, a_ovf_pow)

        a_t_start = ceil_frac_at_scale(a2_t ** (L_EXACT + 1), 10**18)
        one_m_a2 = Fraction(1, 1) - a2_t
        tail_sum = ceil_frac_at_scale(a_t_start * (L_EXACT * one_m_a2 + 1) / (one_m_a2 * one_m_a2), 10**18)
        tail_full = ceil_frac_at_scale(a_t_start / one_m_a2, 10**18)
        e_extra_bkts_g += tail_sum
        p_full1_g = min(Fraction(1, 1), p_full1_g + tail_full)
        p_s0_ovf_g += ceil_frac_at_scale(tail_full * a_tail, 10**18)
        p_s0_occ_g = min(Fraction(1, 1), 2 * u1_g + p_s0_ovf_g)

        bar_c_bern_g = (
            p_s0_occ_g * cnt["hb_cold_enter_s1"]
            + p_full1_g * cnt["hb_cold_full_init"]
            + e_extra_bkts_g * cnt["hb_cold_step_miss"]
        )
        # Unconditional Efron-Stein + leave-one-out + Heavy_f + D_pair + z=O slack for group g (1_{W_g=0} <= 1!):
        es_std_g = ceil_sqrt_frac(Fraction(C_g, 2)) * Delta_ES
        es_std_steps_g = ceil_sqrt_frac(Fraction(C_g, 2)) * Delta_ES_steps
        uncond_slack_g = (
            C_PROBE_MAX * (p_own_prox + p_own_run_uncond + p_heavy_and_dpair_uncond + Fraction(1, R))
            + es_std_g
        )
        uncond_steps_g = (
            PROBE_CAP * (p_own_prox + p_own_run_uncond + p_heavy_and_dpair_uncond + Fraction(1, R))
            + es_std_steps_g
        )
        cold_probe_sum_insns += ps[g] * (2 * bar_c_bern_g) + 2 * uncond_slack_g
        cold_probe_sum_steps += ps[g] * (2 * e_extra_bkts_g) + 2 * uncond_steps_g
        es_total_slack_insns += 2 * uncond_slack_g
        es_total_slack_steps += 2 * uncond_steps_g

    cold_probe_E_insns_per_inc = cold_probe_sum_insns / sum_ps
    cold_probe_E_steps_per_inc = cold_probe_sum_steps / sum_ps
    es_slack_per_inc = es_total_slack_insns / sum_ps

    # Exact group-by-group tower-property bound for 64-bit L1 matches & 174-bit candidate hits (expanded cells!):
    # Conditioned on (S^{(-c_g)}, f), every other leaf occupies one deterministic expanded 136-bit / 174-bit cell!
    q_l1_det = Fraction(2 * w_136_exp, R)
    q_l1_f_approx = Fraction(2 * w_136_exp, P - 1)
    own_l1_per_leaf = (
        Fraction(M_COH_LEAVES - 1, 1) * (q_l1_f_approx + Fraction(2, R))
        + Fraction(L_SEG_LEAVES, 1) * q_l1_det * r_adj
    )
    own_174_per_leaf = (
        Fraction(M_COH_LEAVES - 1, 1) * (q_key174_f_approx + Fraction(2, R))
        + Fraction(L_SEG_LEAVES, 1) * q_key174_det * r_adj
    )
    E_l1_matches_tot = Fraction(0, 1)
    E_cands_tot = mu_ub  # covers all true cross-pool collisions unconditionally
    for g in range(G_GRP):
        S_g_end = (S_MAX * (g + 1)) // G_GRP
        E_l1_matches_tot += ps[g] * Fraction(L_GRP_LEAVES, 1) * (Fraction(S_g_end, 1) * q_l1_det + own_l1_per_leaf)
        E_cands_tot += ps[g] * Fraction(L_GRP_LEAVES, 1) * (Fraction(S_g_end, 1) * q_key174_det + own_174_per_leaf)
    E_l1_matches_tot += E_cands_tot

    row_leaf_hot = E_inc_open * inst_leaf_hot
    row_xport_hot = E_inc_open * (2 * xport_hot_per_rec)
    row_home_cold = E_inc_open * cold_probe_E_insns_per_inc + E_l1_matches_tot * cnt["hb_cold_cand_hit"]

    # Count-aware end-of-group partial buffer drain + bounded-FIFO schedulers (0 <= k <= 128 valid recs, zero stale tail!):
    # Sub-phase 1: drain_tx_col_sched -> drain_relay1_var; Sub-phase 2: drain_tx_row_sched -> drain_home_var.
    end_grp_drain_per_node = SIDE * (
        cnt["dtxc_wrap"] + cnt["dtx_var_wc"] + cnt["rx_col_disp_wc"] + cnt["dr1_var_wc"]
        + cnt["dtxr_wrap"] + cnt["dtx_var_wc"] + cnt["rx_row_disp_wc"] + cnt["dhb_var_hot_wc"]
        + 4 * cnt["wfe_iter_wc"]
    )
    row_grp_drain = Fraction(N_NODES, 1) * sum_ps * end_grp_drain_per_node

    # (C) Startup 256-byte DC ZVA zeroing of HH_TABLE (14.0 EiB) + HOP1/2_PTRS init:
    zva_per_node = (HH_BKTS * 64 // 16384) * cnt["zva_loop_64"] + 2 * SIDE * 8 + 1024
    row_zero_init = Fraction(N_NODES * zva_per_node, 1)

    # (D) Per-node 6-window flat table build (32 tau0 + 64 c1 + 64 comb [win5=43b]) + (M_hash, A_hash, sigma_1) setup:
    bld_per_node = (
        ROWS_STD * (P_X * cnt["tt_loop"] + M_X * cnt["tc1_loop"])
        + ROWS_COMB * (M_X * cnt["tcb_loop"])
        + (P_X + 2 * M_X) * 6 * 8192
        + 65536
    )
    row_tbl_build = Fraction(N_NODES * bld_per_node, 1)

    # (E) Phase-0 mining (ychain + z=MontMul + 64B-rec scheduled 2-hop + bin-only radix sort + swap scan + tree collect + Sidon):
    p0_xport_per_pt = Fraction(
        2 * cnt["btx_128"] + cnt["r1_128_hot"] + hop1_sched_per_blk + hop2_sched_per_blk,
        64,   # 64B Phase-0 records (z[183:0], chain_id[94b], step_t[20b]) -> 64 recs per 4 KiB block!
    )
    p0_per_pt_insns = (
        Fraction(cnt["ychain_2048_wc"], B_Y)
        + cnt["gfp_mul_wc"]   # canonical z = MontMul(x_mont, 2^64 mod P) = (x_std * 2^64) mod P in [0, P)
        + p0_xport_per_pt
        + 450   # 8-pass 16-bit radix sort on z[183:58] (<= 400) + linear exact-size-2 swap scan on z[57:0] (<= 50/rec)
        + 64    # pack + receive + chain-id tag
    )
    p0_per_node_insns = (
        Fraction(P0_CHAINS_PER_NODE * 2_800_000, 1)  # full RCB scalar mult for BOTH [a_c]P and [s_c]P
        + Fraction(P0_PTS_PER_NODE, 1) * p0_per_pt_insns
        + Fraction(end_grp_drain_per_node, 1)        # Phase-0 end-of-routing partial buffer drain
        + Fraction(cnt["bar_grp_per_node"], 1)       # Phase-0 distributed quiescence barriers
        + Fraction(1 << 32, 1)                       # P0_TAKE-bounded tree collect (<= 2*P0_TAKE recs/node) & broadcast
    )
    row_phase0 = Fraction(N_NODES, 1) * p0_per_node_insns + Fraction(P0_SID_FILTER_WC, 1)

    # (F) Assembled distributed quiescence & 2D global-stop barriers (bar_quiesce_axis x4 + bar_tree_pass x2) + Resolution + [x]P==Q:
    row_sync_res = Fraction(N_NODES, 1) * sum_ps * cnt["bar_grp_per_node"] + E_cands_tot * 3_000_000

    # (G) Strict Finite Deterministic All-Path Worst-Case of an Opened Run:
    wc_inst_per_inc = (
        Fraction(cnt["fwd_pair_wc"] * P_X + cnt["fwd_pro_epi"], M_X)
        + Fraction(cnt["bwd_pair_wc_arith"] * P_X + cnt["bwd_pro_epi"], M_X)
        + per_Y_per_inc
        + 2 * xport_hot_per_rec
        + 2 * (cnt["hb_cold_enter_s1"] + cnt["hb_cold_full_init"]
               + PROBE_CAP * (cnt["hb_cold_step_miss"] + 2 * cnt["hb_cold_cand_hit"]))
    )
    W_opened_wc = (
        Fraction(S_MAX, 2) * wc_inst_per_inc
        + Fraction(N_NODES * G_GRP, 1) * (end_grp_drain_per_node + cnt["bar_grp_per_node"])
        + row_zero_init
        + row_tbl_build
        + row_phase0
        + Fraction(N_NODES * P0_RECV_CAP * 450, 1)
        + Fraction(N_NODES * CAND_CAP, 1) * 3_000_000
    )

    # (H) Actual-Stopping Post-Capacity-Loss Continuation Work Tail (A_g^run <= I_g^surv + 1_{E_fail_det}):
    row_cap_tail = delta_fail_det * W_opened_wc

    E_run = (
        row_leaf_hot
        + row_xport_hot
        + row_home_cold
        + row_grp_drain
        + row_zero_init
        + row_tbl_build
        + row_phase0
        + row_sync_res
        + row_cap_tail
    )

    # Strict bounded gate + input decode + identity x=0 check (6 exact constant-time gate + 250 decode/check = 256 WC):
    GATE_WC_INSTS = 256
    assert cnt["gate_wc"] == 6 <= GATE_WC_INSTS
    E_total_insts = Fraction(GATE_WC_INSTS, 1) + p_gate * E_run
    E_total_units = E_total_insts / C_UNIT

    log2_lo, log2_hi = log2_enclosure(E_total_units)
    claim_frac = ceil_frac_at_scale(log2_hi, 10**15)
    assert log2_lo < log2_hi <= claim_frac

    e_run_insts_l2_lo, e_run_insts_l2_hi = log2_enclosure(E_run)
    e_run_units_l2_lo, e_run_units_l2_hi = log2_enclosure(E_run / C_UNIT)
    e_tot_insts_l2_lo, e_tot_insts_l2_hi = log2_enclosure(E_total_insts)
    prep_units = (row_zero_init + row_tbl_build + row_phase0) / C_UNIT
    prep_l2_lo, prep_l2_hi = log2_enclosure(prep_units)
    wc_tot_units = (Fraction(GATE_WC_INSTS, 1) + W_opened_wc) / C_UNIT
    wc_l2_lo, wc_l2_hi = log2_enclosure(wc_tot_units)

    # -------------------------------------------------------------------------
    # 5E. Exact no-LS64 Sensitivity (Replace EVERY ld64b/st64b with 4x ldp/stp = +3 insns!)
    # -------------------------------------------------------------------------
    nols64_per_inc = (
        Fraction(cnt["fwd_pair_ls64"] * P_X, M_X)
        + Fraction(cnt["bwd_pair_ls64"] * P_X, M_X)
        + Fraction(cnt["ypipe_entry_ls64"], M_X)
        + Fraction(cnt["ypipe_tx_ls64"], K_COH * M_X)
        + 2 * Fraction(2 * cnt["btx_128_ls64"] + cnt["r1_128_ls64"] + cnt["hb_128_ls64_hot"], 128)
        + cold_probe_E_steps_per_inc * cnt["hb_cold_step_ls64"]
    )
    nols64_bld = Fraction(N_NODES * (ROWS_STD * (P_X + M_X) + ROWS_COMB * M_X) * 3, 1)
    drain_ls64_per_buf = 2 * cnt["dtx_var_ls64"] + cnt["dr1_var_ls64"] + cnt["dhb_var_ls64"]
    nols64_drain = Fraction(N_NODES, 1) * sum_ps * (SIDE * drain_ls64_per_buf + cnt["bar_grp_ls64"])
    nols64_p0 = (
        Fraction(P0_PTS_TOT, 1) * (Fraction(2 * cnt["btx_128_ls64"] + cnt["r1_128_ls64"], 64) + 48)
        + Fraction(N_NODES * (SIDE * drain_ls64_per_buf + cnt["bar_grp_ls64"] + 6 * P0_TAKE), 1)
        + Fraction(1 << 66, 1)
    )
    nols64_wc = (
        Fraction(S_MAX, 2) * (nols64_per_inc + 2 * PROBE_CAP * cnt["hb_cold_step_ls64"])
        + nols64_bld
        + nols64_p0
        + Fraction(N_NODES * P0_RECV_CAP * 48, 1)
        + Fraction(N_NODES * G_GRP, 1) * (SIDE * drain_ls64_per_buf + cnt["bar_grp_ls64"])
    )
    E_run_nols64 = E_run + E_inc_open * nols64_per_inc + nols64_bld + nols64_drain + nols64_p0 + delta_fail_det * nols64_wc
    E_tot_nols64_units = (Fraction(GATE_WC_INSTS, 1) + p_gate * E_run_nols64) / C_UNIT
    nols64_l2_lo, nols64_l2_hi = log2_enclosure(E_tot_nols64_units)
    nols64_claim = ceil_frac_at_scale(nols64_l2_hi, 10**15)

    return {
        "counts": cnt,
        "layout": lay,
        "claim_frac": claim_frac,
        "log2_lo": log2_lo,
        "log2_hi": log2_hi,
        "E_total_insts": E_total_insts,
        "E_total_units": E_total_units,
        "E_total_insts_l2_hi": e_tot_insts_l2_hi,
        "E_run": E_run,
        "E_run_insts_l2_hi": e_run_insts_l2_hi,
        "E_run_units_l2_hi": e_run_units_l2_hi,
        "prep_l2_hi": prep_l2_hi,
        "wc_l2_hi": wc_l2_hi,
        "K_gate": K_gate,
        "p_gate": p_gate,
        "lo_run": lo_run,
        "eta_guard": eta_guard,
        "mu_g_full_lb": mu_g_full_lb,
        "mu_ub": mu_ub,
        "E_factor": E_factor,
        "E_inc_open": E_inc_open,
        "load_slot_asymp": load_slot_asymp,
        "n_probe_scales": n_probe_scales,
        "failures": {
            "p_no_coll_full": p_no_coll_full,
            "delta_phase0": delta_phase0,
            "delta_p0_count": delta_p0_count,
            "delta_p0_reuse": delta_p0_reuse,
            "delta_p0_recv_loss": delta_p0_recv_loss,
            "delta_p0_bin3": delta_p0_bin3,
            "delta_p0_sidon": delta_p0_sidon,
            "delta_probe_fixed": delta_probe_fixed,
            "delta_cand_fixed": delta_cand_fixed,
            "delta_req_fixed": delta_req_fixed,
            "delta_cap_tot": delta_cap_tot,
            "delta_rej_main": delta_rej_main,
            "delta_zero_batch": delta_zero_batch,
            "delta_fail_det": delta_fail_det,
        },
        "rows": {
            "leaf_hot": row_leaf_hot,
            "xport_hot": row_xport_hot,
            "home_cold": row_home_cold,
            "grp_drain": row_grp_drain,
            "zero_init": row_zero_init,
            "tbl_build": row_tbl_build,
            "phase0": row_phase0,
            "sync_res": row_sync_res,
            "cap_tail": row_cap_tail,
        },
        "inst_leaf_hot": inst_leaf_hot,
        "eff_inst_per_inc": E_run / E_inc_open,
        "es_slack_per_inc": es_slack_per_inc,
        "nols64": {
            "extra_per_inc": nols64_per_inc,
            "claim_frac": nols64_claim,
            "log2_hi": nols64_l2_hi,
        },
    }


def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    c = compute_certificate(base_dir)
    E_inc = c["E_inc_open"]
    E_run = c["E_run"]
    print(f"Exact claim rational : {c['claim_frac'].numerator}/{c['claim_frac'].denominator}")
    print(f"Exact claim decimal  : {fmt_frac_ceil(c['claim_frac'], 15)}")
    print(f"Log2 enclosure       : [{fmt_frac_floor(c['log2_lo'], 18)}, {fmt_frac_ceil(c['log2_hi'], 18)}]")
    print(f"E_run insts log2     : <= {fmt_frac_ceil(c['E_run_insts_l2_hi'], 6)}  (units <= {fmt_frac_ceil(c['E_run_units_l2_hi'], 6)})")
    print(f"E_total insts log2   : <= {fmt_frac_ceil(c['E_total_insts_l2_hi'], 6)}")
    print(f"Prep (p0+bld+zva) l2 : <= {fmt_frac_ceil(c['prep_l2_hi'], 6)}")
    print(f"no-LS64 sensitivity  : {fmt_frac_ceil(c['nols64']['claim_frac'], 15)} (+{fmt_frac_ceil(c['nols64']['extra_per_inc'], 2)} insts/inc)")
    print(f"K_gate               : {c['K_gate']}")
    print(f"p_gate (ceil)        : <= {fmt_frac_ceil(c['p_gate'], 15)}")
    print(f"lo_run (floor)       : >= {fmt_frac_floor(c['lo_run'], 15)}")
    for k, v in c["failures"].items():
        print(f"  {k:19s}: <= {float(v):.4e}")
    print(f"mu_g (floor)         : >= {fmt_frac_floor(c['mu_g_full_lb'], 9)}  (mu_ub={fmt_frac_ceil(c['mu_ub'], 6)})")
    print(f"load_slot_asymp      : <= {fmt_frac_ceil(c['load_slot_asymp'], 6)}  (scales={c['n_probe_scales']})")
    print(f"eta_guard (ceil)     : <= {fmt_frac_ceil(c['eta_guard'], 9)}")
    print(f"E_factor (ceil)      : <= {fmt_frac_ceil(c['E_factor'], 9)}")
    print(f"Leaf hot insts/inc   : <= {fmt_frac_ceil(c['inst_leaf_hot'], 6)}")
    print(f"ES/LOO slack/inc     : <= {float(c['es_slack_per_inc']):.4e}")
    print(f"Eff insts/inc (ceil) : <= {fmt_frac_ceil(c['eff_inst_per_inc'], 6)}")
    for k, v in c["rows"].items():
        pct = float(v / E_run) * 100.0
        print(f"  row {k:12s}: <= {float(v / E_inc):8.4f} insts/inc ({pct:6.3f}%)")
    lay = c["layout"]
    print(f"Per-node RAM bytes   : {lay['per_node_bytes']} (2^{fmt_frac_ceil(lay['per_node_log2_hi'], 6)} B < 2^64 B)")
    print(f"Cluster RAM bytes    : {lay['cluster_bytes']} (2^{fmt_frac_ceil(lay['cluster_log2_hi'], 6)} B)")
    print(f"All-path WC log2     : <= {fmt_frac_ceil(c['wc_l2_hi'], 6)}")
    print(f"Counts dict          : {c['counts']}")


if __name__ == "__main__":
    main()
