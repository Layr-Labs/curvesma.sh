"""Exact pure-Fraction rational certificate for p256-krasnov-bwd (p256-ecdlp).
Zero floating point in any certified quantity: every probability bound, cost row,
memory bound, log2 enclosure, and sensitivity (no-LS64, 256B-ZVA, sw8-13st)
is computed with exact Python fractions.Fraction directly from the 14 .s files.
"""
from __future__ import annotations
import math
import os
import sys
from fractions import Fraction
from typing import Dict, List

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from kernel_counts import (
    ASM_UNITS,
    cfs,
    exp_neg_lower,
    exp_neg_upper,
    exp_pos_upper,
    floor_frac_at_scale,
    fmt_frac_ceil,
    fmt_frac_floor,
    fmt_sci_ceil,
    log2_enclosure,
    parse_kernel_counts,
)

F = Fraction

P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
R256 = 1 << 256
EPS = R256 - P
C_UNIT = 1000
SUCCESS_TARGET = F(39, 100)

# Role-separated flat-64 grid73_sep topology:
#   H-grid (home/relay): H_ROWS x H_COLS = 2^38 x 2^35 = 2^73 nodes
#   G-grid (generators): G_ROWS x G_COLS = 2^25 x 2^35 = 2^60 nodes
H_ROWS = 1 << 38
H_COLS = 1 << 35
N_H = H_ROWS * H_COLS
G_ROWS = 1 << 25
G_COLS = H_COLS
N_G = G_ROWS * G_COLS
N_TOT = N_H + N_G

K_COH = 1 << 13               # 8,192 G-nodes per row cohort
N_COH = N_G // K_COH          # 2^47 cohorts
N_POOLS = 4096                # 4,096 disjoint X-pools
COHS_PER_POOL = N_COH // N_POOLS
P_X = 4                       # 4 equal-sum pairs = 1 Octad per G-node
M_X = 2 * P_X                 # 8 X-points -> 16 leaves per Y per G-node
OCTADS_GLOBAL = N_POOLS * K_COH
X_GLOBAL = OCTADS_GLOBAL * M_X

# Local flat64 tables on dedicated G-nodes (15.081 EiB STRICT Model M1 < 16 EiB)
WINS_STD = (52, 51, 51, 51, 51)
WINS_COMB = (52, 51, 51, 51, 51, 51)   # extra 51-bit Win-4 for MontSqr carry c=1
ROWS_STD = sum(1 << w for w in WINS_STD)
ROWS_COMB = sum(1 << w for w in WINS_COMB)

# Centered 11-row rescaled Toom-6 (k=0 floor, k=1..10 nearest-rounded; nearest-rounded cf[w0] +4) error envelopes
ERR0_LO, ERR0_HI = -23, 23
BAD0_RESIDUES = ERR0_HI - ERR0_LO      # 46 forbidden residues mod 2^21 (k*f448 omitted col-3 hi(k*f_-1))
G0_PAIR_RES = 4 * BAD0_RESIDUES + 2    # 186: full two-sided [-23,+23] on +/-46 Stage-2 -> [-92,+92] (185) + 1 boundary
G0_2M_RES = 6 * BAD0_RESIDUES + 2      # 278: non-wrap [-92,+92] + both wrap strips + 1 boundary
G0_DIFF_RES = 8 * BAD0_RESIDUES + 8    # 376: [-92,+92] + both +/-2^21 wrap strips + eta in {-1,0} endpoint shifts
ERR1_LO, ERR1_HI = -10, 10
BAD1_RESIDUES = ERR1_HI - ERR1_LO      # 20 forbidden residues mod 2^13
ERR2_LO, ERR2_HI = -11, 11
BAD2_RESIDUES = ERR2_HI - ERR2_LO      # 22 forbidden residues mod 2^13
GUARD0_BITS = 21
GUARD1_BITS = 13
GUARD2_BITS = 13
L0_TAG_BITS = 8                        # d1 = 35b [63:29], L0_tag = 8b [28:21], G0 = 21b [20:0]
assert 35 + L0_TAG_BITS + GUARD0_BITS == 64
W0_BITS = (26 - GUARD2_BITS) + (64 - GUARD1_BITS)
assert W0_BITS == 64
KEY0_BITS = 192 - GUARD0_BITS
U_HI_BITS = 24
RES_BLK_STEPS = 1 << (24 - U_HI_BITS)
assert RES_BLK_STEPS == 1

# Schedule parameters (exact 42-bit seg = [w2[37:0] | w3[3:0]], 25-bit r_src = w2[62:38], 35-bit c_src = w3[62:28], 24-bit u = w3[27:4])
G_GRP = 225_000
B_Y = 1 << 24
L_SEG = 1 << 24
assert L_SEG % B_Y == 0
BATCHES_PER_SEG = L_SEG // B_Y
SEGS_PER_GRP = 15_360_000
L_LAG = 47
Y_PER_GRP = SEGS_PER_GRP * L_SEG
Y_TOT_FULL = G_GRP * Y_PER_GRP
LEAVES_PER_G_FULL = Y_TOT_FULL * 2 * M_X
S_MAX = N_G * LEAVES_PER_G_FULL
C_SEG_TOT = N_COH * G_GRP * SEGS_PER_GRP
L_SEG_LEAVES = K_COH * L_SEG * 2 * M_X
M_COH_LEAVES = K_COH * 2 * M_X

# Power-of-2 8 EiB HH_TABLE on H-nodes (2^57 64-B 2-slot buckets + 43 tail guards)
HH_BKTS = 1 << 57
HH_SLOTS = 2 * HH_BKTS
BLK_RECS = 512
YPKT = 96
K_DIR = 262_144
N_BKTS_TOT = N_H * HH_BKTS
N_SLOTS_TOT = 2 * N_BKTS_TOT
PROBE_CAP = 42
CAND_CAP = 1 << 44
REQ_CAP_NODE = (38 * (1 << 52)) // 10  # 1.90 EiB REQ_BUF on G-node (15.481 EiB < 16 EiB!)
SW8_STAGES = 13                        # max(ceil(38 / 3), ceil(35 / 3)) = 13 stages along both axes
T_REJ = 16

# Phase-0 4-collision Equal-Sum Octad mining on N_H = 2^73 H-nodes
P0_BATCH = 65536
P0_CHAINS_PER_H = 32 * P0_BATCH        # 2,097,152 chains / H-node (half L_0, half L_1)
P0_CHAIN_LEN = 1 << 22
P0_PTS_PER_H = P0_CHAINS_PER_H * P0_CHAIN_LEN
P0_PTS_TOT = N_H * P0_PTS_PER_H
P0_M_SIDE = P0_PTS_TOT // 2
P0_LOW_BITS = 118                      # Stage-A match f_0(x_a)+f_0(x_b) = 0 mod 2^118
P0_K_BLOCKS = 16384                    # exact convex optimum for Holder / 2-lift Stage-B bounds
P0_RECV_CAP = 1 << 48
P0_SID_SLACK = 1 << 19
P0_RECV_SLACK = 1 << 18
P0_TAKE = OCTADS_GLOBAL + P0_SID_SLACK
P0_SID_FILTER_WC = 1 << 66


# Exact 128-bit-aligned rescaled Toom-6 pow2 partition bs = (42, 43, 43, 43, 43, 42) for leaves j in {1,2,3,5,6,7}
TOOM6_BS = (42, 43, 43, 43, 43, 42)
TOOM6_PTS = (
    (1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1),
    (2, 1, 1, 1, 1, 1), (2, -1, 1, -1, 1, -1),
    (1, 1, 2, 4, 8, 16), (1, -1, 2, -4, 8, -16),
    (64, 16, 8, 4, 2, 1), (-64, 16, -8, 4, -2, 1),
    (1, 2, 8, 32, 128, 512), (1, -2, 8, -32, 128, -512),
    (2048, 256, 64, 16, 4, 1),
)


def _toom6_leaf_rows(signed_d5: bool) -> int:
    tot = 0
    for cs in TOOM6_PTS:
        lo = hi = 0
        for i, c in enumerate(cs):
            if i == 5 and signed_d5:
                a, b = -(1 << TOOM6_BS[5]), (1 << TOOM6_BS[5]) - 1
            else:
                a, b = 0, (1 << TOOM6_BS[i]) - 1
            lo += c * (a if c > 0 else b)
            hi += c * (b if c > 0 else a)
        tot += hi - lo + 1
    return tot


TOOM6_U42_ROWS = _toom6_leaf_rows(False)
TOOM6_S43_ROWS = _toom6_leaf_rows(True)
TOOM6_ROWS_TOT = 2 * TOOM6_U42_ROWS + 4 * TOOM6_S43_ROWS


def fixed_layouts() -> Dict[str, object]:
    """Certify strictly disjoint < 2^64 B flat virtual memory maps for BOTH G-nodes and H-nodes."""
    g_tbl_bytes = (5 * ROWS_STD + 2 * ROWS_COMB + TOOM6_ROWS_TOT) * 64
    seed_segs_per_g = G_GRP * SEGS_PER_GRP
    t6_u42_bytes = TOOM6_U42_ROWS * 64
    t6_s43_bytes = TOOM6_S43_ROWS * 64
    t6_base = 0x6000_0000_0000_0000
    t6_j2 = t6_base
    t6_j6 = t6_j2 + t6_u42_bytes
    t6_j1 = t6_j6 + t6_u42_bytes
    t6_j3 = t6_j1 + t6_s43_bytes
    t6_j5 = t6_j3 + t6_s43_bytes
    t6_j7 = t6_j5 + t6_s43_bytes
    g_regions = [
        ("G_U_5W",       0x0000_0000_0000_0000, ROWS_STD * 64),
        ("G_CB_C04",     0x0C00_0000_0000_0000, 2 * (1 << 57)),
        ("G_L01_5W",     0x1000_0000_0000_0000, ROWS_STD * 64),
        ("G_L23_5W",     0x2000_0000_0000_0000, ROWS_STD * 64),
        ("G_W0_QR4X",    0x3000_0000_0000_0000, 4 * (1 << 58)),
        ("G_W14_QR16X",  0x4000_0000_0000_0000, 16 * (1 << 57)),
        ("G_T6_J2_U42",  t6_j2,                 t6_u42_bytes),
        ("G_T6_J6_U42",  t6_j6,                 t6_u42_bytes),
        ("G_T6_J1_S43",  t6_j1,                 t6_s43_bytes),
        ("G_T6_J3_S43",  t6_j3,                 t6_s43_bytes),
        ("G_T6_J5_S43",  t6_j5,                 t6_s43_bytes),
        ("G_T6_J7_S43",  t6_j7,                 t6_s43_bytes),
        ("REQ_BUF",      0xE130_0000_0000_0000, REQ_CAP_NODE * 128),
        ("SCRATCH_CODE", 0xFFC0_0000_0000_0000, 1 << 35),
        ("PORT_MMIO",    0xFFC9_1000_0000_0000, 0x1000),
        ("HW_FIFOS",     0xFFC9_1000_0000_1000, 107_008),
        ("HOP1_PTRS",    0xFFD0_0000_0000_0000, H_ROWS * 8),
        ("SEED_ARCHIVE", 0xFFD8_0000_0000_0000, seed_segs_per_g * 128),
        ("HOP1_STAGE",   0xFFE0_0000_0000_0000, H_ROWS * 32768),
    ]
    assert (0xFFE0_0000_0000_0000 & ((H_ROWS * 32768) - 1)) == 0
    assert (0xFFD0_0000_0000_0000 & ((H_ROWS * 8) - 1)) == 0
    assert sum(sz for nm, _, sz in g_regions if nm.startswith("G_")) == g_tbl_bytes
    h_regions = [
        ("HH_TABLE",     0x0000_0000_0000_0000, (HH_BKTS + PROBE_CAP) * 64),
        ("CAND_BUF",     0x9000_0000_0000_0000, CAND_CAP * 128),
        ("HOP2_STAGE",   0xA000_0000_0000_0000, H_COLS * 32768),
        ("PHASE0_BUF",   0xB000_0000_0000_0000, P0_RECV_CAP * 64),
        ("HOP2_PTRS",    0xC000_0000_0000_0000, H_COLS * 8),
        ("SCRATCH_CODE", 0xFFC0_0000_0000_0000, 1 << 28),
        ("PORT_MMIO",    0xFFC9_1000_0000_0000, 0x1000),
        ("HW_FIFOS",     0xFFC9_1000_0000_1000, 107_008),
    ]

    def _check(regs):
        prev = 0
        for nm, st, sz in sorted(regs, key=lambda t: t[1]):
            assert st % 64 == 0 and sz > 0
            assert st >= prev, f"Overlap at {nm}: {hex(st)} < {hex(prev)}"
            assert st + sz <= (1 << 64), f"Region {nm} exceeds 2^64!"
            prev = st + sz
        return sum(sz for _, _, sz in regs)

    g_bytes = _check(g_regions)
    h_bytes = _check(h_regions)
    max_node_bytes = max(g_bytes, h_bytes)
    cluster_bytes = N_H * h_bytes + N_G * g_bytes
    _, g_l2_hi = log2_enclosure(F(g_bytes))
    _, h_l2_hi = log2_enclosure(F(h_bytes))
    clus_l2_lo, clus_l2_hi = log2_enclosure(F(cluster_bytes))
    return {
        "g_regions": [(nm, hex(st), sz) for nm, st, sz in g_regions],
        "h_regions": [(nm, hex(st), sz) for nm, st, sz in h_regions],
        "g_node_bytes": g_bytes, "g_node_log2_hi": g_l2_hi,
        "h_node_bytes": h_bytes, "h_node_log2_hi": h_l2_hi,
        "per_node_bytes": max_node_bytes, "per_node_log2_hi": max(g_l2_hi, h_l2_hi),
        "cluster_bytes": cluster_bytes, "cluster_log2_lo": clus_l2_lo, "cluster_log2_hi": clus_l2_hi,
        "fits_in_64bit": True,
    }


def compute_certificate(base_dir: str) -> Dict[str, object]:
    cnt = parse_kernel_counts(base_dir, B_Y, P0_BATCH)
    lay = fixed_layouts()
    assert G_GRP < (1 << 32) and SEGS_PER_GRP < (1 << 32) and L_SEG == (1 << 24)
    assert G_GRP * SEGS_PER_GRP < (1 << 42), "seg_idx must fit strictly in 42 bits"
    assert (G_ROWS.bit_length() - 1) + 42 + (H_COLS.bit_length() - 1) + 24 == 126 <= 127

    # -----------------------------------------------------------------------
    # 1. Exact Unconditional Zero-Weil-Sum Phase-0 Equal-Sum Octad Bound (r=4)
    # -----------------------------------------------------------------------
    B_low = 1 << P0_LOW_BITS
    q_p = P // B_low
    r_p = P % B_low
    assert r_p == (1 << 96) - 1 and 0 < r_p < B_low
    C_side = P0_M_SIDE // P0_CHAIN_LEN
    r_adj = F(R * R, (R - 1) * (R - 1))
    r_pair_adj = F(R, R - 1)

    K_p0 = P0_K_BLOCKS
    q_blk = q_p // K_p0
    W_blk = q_blk * B_low
    assert (K_p0 + 1) * q_blk > q_p + 1
    eps0 = F(1, 1 << 20)
    eta0 = F(1, 1 << 40)
    mu_u_min = F((R - 1) * q_p, P)
    mu_tu = F((R - 1) * q_blk, P)
    mu_I_min = F((R - 1) * W_blk, P)
    delta_p0_f0 = (
        F(4) / (eta0 * eps0 * eps0 * mu_u_min)
        + F(4 * K_p0) / (eta0 * eps0 * eps0 * mu_tu)
        + F(4 * K_p0) / (eps0 * eps0 * mu_I_min)
    )
    q_u_lb = (F(1) - eps0) * F((R - 1) * q_p, P * R)
    q_u_ub = (F(1) + eps0) * F((R - 1) * (q_p + 1), P * R)
    q_tu_lb = (F(1) - eps0) * F((R - 1) * q_blk, P * R)
    q_tu_ub = (F(1) + eps0) * F((R - 1) * (q_blk + 1), P * R)
    q_good_ub = F(B_low) * (q_u_ub ** 2)
    q_bin_abs = F(2 * (q_p + 1), R)

    # Exact closed-form rational Holder weight w(s) = (m / q_p)^3:
    # sum_{s in S} w(s)^(4/3) = (2 / q_p^4) * sum_{m=1}^{q_p} m^4
    sum_w43 = F((q_p + 1) * (2 * q_p + 1) * (3 * q_p * q_p + 3 * q_p - 1), 15 * (q_p ** 3))
    w_sum_lb = F(0)
    p4_blk_sum = F(0)
    for s_ab in range(2 * K_p0 - 1):
        mult_ab = min(s_ab + 1, 2 * K_p0 - 1 - s_ab)
        if s_ab <= K_p0 - 2:
            m_min = s_ab * q_blk
            w_sum_lb += F(mult_ab) * F(m_min ** 3, q_p ** 3)
            p_cap = F(2) * (F(1) + eps0) * F((R - 1) * (s_ab + 2) * W_blk, P * R * R)
        elif s_ab >= K_p0 + 1:
            q_m_j = 2 * q_p - (s_ab + 2) * q_blk - 2
            if q_m_j > 0:
                w_sum_lb += F(mult_ab) * F(q_m_j ** 3, q_p ** 3)
            suf_w = P - (s_ab - K_p0 - 1) * W_blk
            p_cap = min(F(2, R), F(2) * (F(1) + eps0) * F((R - 1) * suf_w, P * R * R))
        else:
            p_cap = F(2, R)
        p4_blk_sum += F(mult_ab) * (p_cap ** 3)

    E_w_lb = (F(1) - eta0) * F(B_low) * (q_tu_lb ** 2) * w_sum_lb
    sum_p4_lb = (
        (E_w_lb ** 4) / (sum_w43 ** 3)
        - F(48) * q_good_ub * q_u_ub / F(R ** 3)
        - F(128) * q_bin_abs / F(R ** 4)
        - F(384) * q_good_ub / F(R ** 4)
    )
    assert sum_p4_lb > 0
    q_top_pair = F(4 * K_p0 * B_low, R) * q_u_ub
    sum_p4_ub = F(B_low) * (q_tu_ub ** 2) * p4_blk_sum + q_top_pair * F(8, R ** 3)
    sum_p4_all_ub = (
        F(B_low) * (q_tu_ub ** 2) * p4_blk_sum
        + F(4 * K_p0 * B_low, R) * q_bin_abs * F(8, R ** 3)
        + eta0 * F(B_low) * (q_bin_abs ** 2) * F(8, R ** 3)
    )

    n_tau = (C_side * (C_side - 1) * (C_side - 2) * (C_side - 3) * (P0_CHAIN_LEN ** 4)) ** 2 // 24
    mu_raw_ub = cfs(F(n_tau) * sum_p4_ub, 10**12)
    mu_all_raw_ub = cfs(F(P0_M_SIDE ** 8, 24) * sum_p4_all_ub, 10**12)
    x_c_ub = F(4 * P0_CHAIN_LEN) * q_u_ub
    p_A_ext_lb = exp_neg_lower(F(2 * (C_side - 4)) * x_c_ub / (F(1) - x_c_ub), 40, 10**30)
    x_c_lb = F(4 * P0_CHAIN_LEN) * q_u_lb - F(8 * P0_CHAIN_LEN * P0_CHAIN_LEN) * r_pair_adj * (q_u_ub ** 2)
    assert x_c_lb > 0
    p_A_ext_ub = exp_neg_upper(F(2 * (C_side - 4)) * x_c_lb, 40, 10**30)
    p_A_ext_ub_m1 = exp_neg_upper(F(2 * (C_side - 5)) * x_c_lb, 40, 10**30)
    p_AB_lb = (
        p_A_ext_lb
        - F(32 * (P0_CHAIN_LEN - 1)) * r_pair_adj * q_u_ub
        - F(16 * (P0_CHAIN_LEN - 1) * P0_M_SIDE, R) * r_pair_adj
        - F(64 * (P0_CHAIN_LEN - 1) ** 2, R) * (r_pair_adj ** 2)
        - F(2 * P0_M_SIDE * P0_M_SIDE, R)
    )
    assert p_AB_lb > 0
    mu_oct_lb = F(n_tau) * sum_p4_lb * p_AB_lb
    mu_oct_ub = cfs(mu_raw_ub * p_A_ext_ub, 10**12)
    mu_oct_ub_m1 = cfs(mu_raw_ub * p_A_ext_ub_m1, 10**12)

    p0_chain_share_ub = F(32 * P0_CHAIN_LEN, P0_M_SIDE) * (r_pair_adj ** 8) * (mu_all_raw_ub ** 2)
    lam_p0_ub = F(P0_M_SIDE) * q_u_ub
    E_D2_sum = F(8) * mu_oct_ub + p0_chain_share_ub
    E_CA2_sum = (
        F(8) * lam_p0_ub * mu_oct_ub_m1
        + F(32 * P0_CHAIN_LEN, P0_M_SIDE) * (lam_p0_ub ** 2) * r_pair_adj * mu_raw_ub
        + F(32 * P0_CHAIN_LEN, P0_M_SIDE) * (lam_p0_ub ** 2) * (r_pair_adj ** 9) * (mu_raw_ub ** 2)
    )
    E_CB2_shared_z = (
        F(16 * (P0_M_SIDE ** 3), R * R) * (r_pair_adj ** 9) * (mu_raw_ub ** 2)
        + F(256 * P0_M_SIDE * P0_CHAIN_LEN * P0_CHAIN_LEN, R) * (r_pair_adj ** 8) * (mu_raw_ub ** 2)
    )
    E_CB2_sum = (
        F(4 * P0_M_SIDE * P0_M_SIDE, R) * mu_raw_ub
        + F(8 * C_side * P0_CHAIN_LEN * P0_CHAIN_LEN * P0_M_SIDE * P0_M_SIDE, R * R)
          * r_pair_adj * (mu_raw_ub + (r_pair_adj ** 8) * (mu_raw_ub ** 2))
        + E_CB2_shared_z
    )
    var_oct_ub = E_D2_sum + F(2) * E_CA2_sum + F(2) * E_CB2_sum
    p0_target = P0_TAKE + P0_RECV_SLACK + 2
    assert mu_oct_lb > p0_target, f"mu_oct_lb={float(mu_oct_lb)} <= target={p0_target}"
    delta_p0_count = delta_p0_f0 + var_oct_ub / ((mu_oct_lb - F(p0_target)) ** 2)

    q_p0_node_ub = F(2 * ((1 << (256 - 73)) + (1 << (P0_LOW_BITS - 73))), R)
    p0_node_mean = F(P0_PTS_TOT) * q_p0_node_ub
    p0_node_var = p0_node_mean + F(2 * C_side * P0_CHAIN_LEN * (P0_CHAIN_LEN - 1)) * r_pair_adj * (q_p0_node_ub ** 2)
    assert F(P0_RECV_CAP - 8 * P0_CHAIN_LEN) > p0_node_mean
    E_p0_ovf_A = mu_raw_ub * (F(8) * p0_node_var / ((F(P0_RECV_CAP - 8 * P0_CHAIN_LEN) - p0_node_mean) ** 2))
    q_B_node_ub = F(4 * ((q_p + 1 + N_H - 1) // N_H), R)
    p0_B_mean = F(P0_M_SIDE * P0_M_SIDE) * q_B_node_ub
    assert F(P0_RECV_CAP - 8 * P0_CHAIN_LEN) > p0_B_mean
    lam_abs_ub = F(P0_M_SIDE) * q_bin_abs
    p0_B_var_D = F(2) * p0_B_mean + F(2 * P0_CHAIN_LEN, C_side) * r_pair_adj * (p0_B_mean ** 2)
    p0_B_var_C = F(2) * lam_abs_ub * p0_B_mean + F(2 * P0_CHAIN_LEN, C_side) * (lam_abs_ub ** 2) * r_pair_adj * (F(2) * (p0_B_mean ** 2) + p0_B_mean)
    p0_B_var = p0_B_var_D + p0_B_var_C
    E_p0_ovf_B = mu_raw_ub * (p0_B_var / ((F(P0_RECV_CAP - 8 * P0_CHAIN_LEN) - p0_B_mean) ** 2))
    delta_p0_recv_loss = (E_p0_ovf_A + E_p0_ovf_B) / F(P0_RECV_SLACK)

    # Stage B deterministically enforces 8 distinct chain IDs (4 L_0 + 4 L_1) per emitted octad
    delta_p0_samechain_oct = F(0)
    oct_1pt_fixed = F(P0_M_SIDE ** 8, 24) * q_bin_abs * F(8, R ** 4)
    oct_deg4_2pt = F(P0_M_SIDE ** 8, 24) * q_bin_abs * F(16, R ** 4)
    oct_deg10_2pt = F(P0_M_SIDE ** 8, 24) * q_bin_abs * F(40, R ** 4)
    E_sid_h4 = F(8 * (8 ** 4)) * (mu_all_raw_ub ** 3) * oct_1pt_fixed
    E_sid_h3 = F(4 * (8 ** 3) + 8 * 3 * 28 * 64) * (mu_all_raw_ub ** 2) * oct_1pt_fixed
    E_sid_h2 = (F(2 * 64 + 4 * 2 * 28 * 8 + 8 * 2 * 56 * 8) * oct_1pt_fixed + F(8 * 28 * 28) * oct_deg4_2pt) * mu_all_raw_ub
    E_sid_h1 = F(4 * 56 + 8 * 70) * oct_deg4_2pt
    E_sid_rep3 = (
        F(4 * 3 * (8 ** 3)) * (mu_all_raw_ub ** 2) * oct_1pt_fixed
        + F(4 * 3 * 56 * 8) * mu_all_raw_ub * oct_1pt_fixed
        + F(4 * 3 * 56) * oct_deg10_2pt
    )
    E_sidon_bad_full = E_sid_h4 + E_sid_h3 + E_sid_h2 + E_sid_h1 + E_sid_rep3
    delta_p0_sidon = delta_p0_samechain_oct + p0_chain_share_ub + F(4) * E_sidon_bad_full / F(P0_SID_SLACK)
    mu_pair_ub = cfs(F(P0_M_SIDE * P0_M_SIDE) * F(q_p + 1, P - 1), 10**12)
    p_rej_r_once = F(R256 - R + 1, R256)
    p_rej_p_once = F(EPS + 1, R256)
    delta_p0_rej = F(3 * N_H * P0_CHAINS_PER_H) * (p_rej_r_once ** T_REJ) + F(2) * (p_rej_p_once ** T_REJ)
    delta_p0_zero_batch = F(2 * P0_PTS_TOT, R)
    delta_phase0 = delta_p0_count + delta_p0_recv_loss + delta_p0_sidon + delta_p0_rej + delta_p0_zero_batch

    # -----------------------------------------------------------------------
    # 2. Exact Centered 11-Row Guard Envelope & Fixed-Difference Degree-4 Fiber Bounds
    # -----------------------------------------------------------------------
    width_192_ub = (P + (1 << 192) - 1) // (1 << 192)
    width_128_ub = (P + (1 << 128) - 1) // (1 << 128)
    width_64_ub = (P + (1 << 64) - 1) // (1 << 64)
    B_bad_0 = BAD0_RESIDUES * (1 << KEY0_BITS) * width_192_ub
    B_bad_1 = BAD1_RESIDUES * (1 << (128 - GUARD1_BITS)) * width_128_ub
    B_bad_2 = BAD2_RESIDUES * (1 << (64 - GUARD2_BITS)) * width_64_ub
    B_bad_tot = B_bad_0 + B_bad_1 + B_bad_2
    mu_bad_f = F((R - 1) * B_bad_tot, P)
    eps_bad_f = F(1, 1 << 20)
    delta_bad_f = F(2) / (eps_bad_f * eps_bad_f * mu_bad_f)
    _eb_rhs = (F(1) + eps_bad_f) * mu_bad_f
    E_bad_ub = (_eb_rhs.numerator // _eb_rhs.denominator) + 2
    E_good_lb = R - E_bad_ub
    eta_guard = F(E_bad_ub, R)
    E_good_cond_lb = E_good_lb - 8

    # Lemma 4A: Carry-Invariant Single-Side Fixed-Cell vs Two-Sided Pair-Thickened Preimages
    # 1) Single-side thickened widths (valid ONLY for fixed bucket b or fixed H-node (d0, d1)):
    L2_SLICE_UB = (1 << 26) + BAD2_RESIDUES
    L2_SLICE_IN = (1 << 26) - BAD2_RESIDUES
    L2_SUB_UB = (1 << GUARD2_BITS) + BAD2_RESIDUES
    L1_SUB_UB = (1 << GUARD1_BITS) + BAD1_RESIDUES
    w_164_exp = (((1 << (L0_TAG_BITS + GUARD0_BITS)) + BAD0_RESIDUES) * P + (1 << 192) - 1) // (1 << 192) + 4
    w_node_exp = L2_SLICE_UB * (1 << 64) * w_164_exp

    def v_count_L_bkts(L: int) -> int:
        return (128 * L) * L2_SUB_UB * L1_SUB_UB * w_164_exp

    w_1bkt_v_ub = v_count_L_bkts(1)

    # 2) Two-sided pair-thickened widths (for independent-leaf pair matching across arbitrary cells):
    #    sum_{c} ((W + Delta)/2^64)^2 = (W + 2*Delta + Delta^2/W) / 2^64 < (W + 2*Delta + 1) / 2^64.
    L2_PAIR_UB = (1 << GUARD2_BITS) + 2 * BAD2_RESIDUES + 1
    L1_PAIR_UB = (1 << GUARD1_BITS) + 2 * BAD1_RESIDUES + 1
    w_bot_g0_pair = (G0_PAIR_RES * P + (1 << 192) - 1) // (1 << 192) + 4
    w_174_pair = (((1 << GUARD0_BITS) + 2 * BAD0_RESIDUES + 1) * P + (1 << 192) - 1) // (1 << 192) + 4
    w_164_pair = (((1 << (L0_TAG_BITS + GUARD0_BITS)) + 2 * BAD0_RESIDUES + 1) * P + (1 << 192) - 1) // (1 << 192) + 4
    w_cand_pair = L2_PAIR_UB * L1_PAIR_UB * w_bot_g0_pair
    w_l144_pair = L2_PAIR_UB * L1_PAIR_UB * w_174_pair
    w_l1_pair = L2_PAIR_UB * L1_PAIR_UB * w_164_pair

    # 3) Pointwise worst-case widths for ANY fixed leaf Q_1 (straddling adjacent cells + wrap strips):
    L2_2M_UB = 2 * (1 << GUARD2_BITS) + BAD2_RESIDUES
    L1_2M_UB = 2 * (1 << GUARD1_BITS) + BAD1_RESIDUES
    w_bot_g0_2m = (G0_2M_RES * P + (1 << 192) - 1) // (1 << 192) + 4
    w_cand_2m = L2_2M_UB * L1_2M_UB * w_bot_g0_2m

    # Fixed-Difference-Window + Degree-4 Pole-Divisor Fiber bounds (hold DETERMINISTICALLY for EVERY fixed (M, A_aff))
    _d2_same = 4 * L2_SUB_UB + 5
    _d1_same = 4 * L1_SUB_UB + 5
    _d0_cand = G0_DIFF_RES * width_192_ub  # [-92,+92] non-wrap + both +-2^21 wrap strips + eta in {-1,0}
    _d0_l144 = (2 * ((1 << GUARD0_BITS) + 2 * BAD0_RESIDUES + 1) + 1) * width_192_ub
    _d0_l1   = (2 * ((1 << (L0_TAG_BITS + GUARD0_BITS)) + 2 * BAD0_RESIDUES + 1) + 1) * width_192_ub
    q_diff_cand = F(4 * _d2_same * _d1_same * _d0_cand + 2, R - 1)
    q_diff_l144 = F(4 * _d2_same * _d1_same * _d0_l144 + 2, R - 1)
    q_diff_l1   = F(4 * _d2_same * _d1_same * _d0_l1 + 2, R - 1)

    def q_diff_L_bkts_exact(L: int) -> F:
        return F(4 * (256 * L + 128) * (2 * L2_SUB_UB + 3) * (2 * L1_SUB_UB + 3) * _d0_l1 + 2, R - 1)

    q_key_det = F(2 * w_cand_pair, R)
    q_key_2m = F(2 * w_cand_2m, R)
    bkt_mass_pass_cond = F(N_BKTS_TOT * 2 * w_1bkt_v_ub, E_good_cond_lb)
    bkt_mass_pass_uncond = F(N_BKTS_TOT * 2 * w_1bkt_v_ub, R)
    eps_hash = F(1, 1 << 20)

    def q_L_eff(L: int) -> F:
        return (F(1) + eps_hash) * F(v_count_L_bkts(L), P)

    def p_heavy_fixed_b(L: int) -> F:
        mu_S = F((R - 1) * v_count_L_bkts(L), P)
        return F(2) / (eps_hash * eps_hash * mu_S)

    # -----------------------------------------------------------------------
    # 3. Cross-Pool + Strictly-Ordered Same-Pool Chen-Stein Survival (Lemma L2)
    #    Same-pool ordered segment pairs u_1 < u_2 restrict to j_1 < j_2 (M_coh*(M_coh-2)/2);
    #    two-shared-segment same-(Y_1,Y_2) pairs have det in {-2,0,+2}: full rank <= 4/r^2,
    #    rank 1 excluded deterministically by extended E_sidon (incl. 2*X_a +- X_b +- X_c = O).
    # -----------------------------------------------------------------------
    # Explicit exact billing of unchecked 5w efold (v01, Q23, Ip1/Ip3, L_m) and single-borrow Q01_neg:
    # Per leaf j: v01 (<= 16*EPS) + Q01_neg (<= 8*EPS) + Q23 (<= 32*EPS) + Ip1/Ip3 (<= 16*EPS)
    # + L_m (<= 6*EPS) = <= 78*EPS bad Y per side (<= 156*EPS / E_good_cond_lb = 3.65e-08 across both endpoints),
    # strictly dominated by 2 * p_efold_oct_def = 4.30e-08 (p_efold_oct_def = 12*EPS/(P-1) + 80*EPS/(R-1)).
    p_efold_oct_def = F(12 * EPS, P - 1) + F(80 * EPS, R - 1)
    assert p_efold_oct_def > 0
    p_pair_lb = F(2 * E_good_cond_lb, R * R) * F(R - 3, R - 1) * (F(1) - 2 * p_efold_oct_def)
    p_pair_ub = F(2, R)
    cross_pool_coh_pairs = (N_POOLS * (N_POOLS - 1) // 2) * COHS_PER_POOL * COHS_PER_POOL
    same_pool_coh_pairs = N_POOLS * (COHS_PER_POOL * (COHS_PER_POOL - 1) // 2)
    L_coh_y = SEGS_PER_GRP * L_SEG
    Gamma_unit = (
        cross_pool_coh_pairs * M_COH_LEAVES * M_COH_LEAVES
        + same_pool_coh_pairs * (M_COH_LEAVES * (M_COH_LEAVES - 2) // 2)
    ) * L_coh_y * L_coh_y
    mu_unit_lb = F(Gamma_unit) * p_pair_lb
    b12_1_unit = F(8 * Gamma_unit * (S_MAX // G_GRP) * L_SEG_LEAVES, 1) * (p_pair_ub ** 2)
    b2_2_unit = F(2 * Gamma_unit * L_SEG_LEAVES * L_SEG_LEAVES) * (p_pair_ub ** 2) * r_adj

    _Q = 1 << 64
    _SC = 1 << 80
    _mu_u_q = (mu_unit_lb.numerator << 64) // mu_unit_lb.denominator
    _b_tail_max = b12_1_unit * (G_GRP ** 3) + b2_2_unit * (G_GRP ** 2)
    _b_tail_sc = (_b_tail_max.numerator * _SC + _b_tail_max.denominator - 1) // _b_tail_max.denominator
    ps_int: List[int] = [_SC]
    for g in range(1, G_GRP + 1):
        X = _mu_u_q * (g * g)
        S_acc = _Q
        term = _Q
        for k in range(1, 55):
            term = ((term * X) >> 64) // k
            if term == 0:
                break
            S_acc += term
        cs_sc = ((_Q * _SC + S_acc - 1) // S_acc) + _b_tail_sc
        ps_int.append(_SC if cs_sc >= _SC else cs_sc)
    for g in range(1, G_GRP + 1):
        assert ps_int[g] <= ps_int[g - 1]
    p_no_coll_full = F(ps_int[G_GRP], _SC)
    Gamma_tot = Gamma_unit * G_GRP * G_GRP
    mu_g_full_lb = F(Gamma_tot) * p_pair_lb
    mu_ub = F(Gamma_tot) * p_pair_ub

    # -----------------------------------------------------------------------
    # 4. Exact Abel-Summation T1+T2 Flush Convolution over L_LAG = 24 Groups
    # -----------------------------------------------------------------------
    w_d0_in = (L2_SLICE_IN * P) // (1 << 64) - 2
    w_d0_ub = (L2_SLICE_UB * P + (1 << 64) - 1) // (1 << 64) + 2
    w_164_in = (((1 << (L0_TAG_BITS + GUARD0_BITS)) - BAD0_RESIDUES) * P) // (1 << 192) - 4
    w_d01_in = L2_SLICE_IN * (1 << 64) * w_164_in
    w_d01_ub = w_node_exp
    assert w_d0_in > 0 and w_d01_in > 0
    pass_d0 = F(H_ROWS * 2 * w_d0_ub, R)
    pass_d01 = F(N_H * 2 * w_d01_ub, R)
    eps_fl = F(1, 1 << 20)
    mu_f_d0_in = F((R - 1) * w_d0_in, P)
    mu_f_d0_ub = F((R - 1) * w_d0_ub, P)
    mu_f_d01_in = F((R - 1) * w_d01_in, P)
    mu_f_d01_ub = F((R - 1) * w_d01_ub, P)
    p_bad_f_d0 = F(2) / (eps_fl * eps_fl * mu_f_d0_in) + F(2) / (eps_fl * eps_fl * mu_f_d0_ub)
    p_bad_f_d01 = F(2) / (eps_fl * eps_fl * mu_f_d01_in) + F(2) / (eps_fl * eps_fl * mu_f_d01_ub)
    q_d0_in = (F(1) - eps_fl) * F((R - 1) * w_d0_in, P * R)
    q_d0_ub = (F(1) + eps_fl) * F((R - 1) * w_d0_ub, P * R)
    q_d01_in = (F(1) - eps_fl) * F((R - 1) * w_d01_in, P * R)
    q_d01_ub = (F(1) + eps_fl) * F((R - 1) * w_d01_ub, P * R)

    n_sib_pairs = (2 * M_X) * (2 * M_X - 1) // 2
    r_d0_in = F(w_d0_in, P)
    r_d01_in = F(w_d01_in, P)
    E_B_d0 = F(n_sib_pairs) * (r_d0_in * r_d0_in + F(2, R) * r_d0_in)
    E_B_d01 = F(n_sib_pairs) * (r_d01_in * r_d01_in + F(2, R) * r_d01_in)
    theta_d0 = F(1, 64) * F(2 * M_X) * q_d0_in
    alpha_bad_rows = F(1, 48)
    theta_d01 = F(1, 1000) * F(2 * M_X) * q_d01_in
    p_sib_d0_1node = E_B_d0 / theta_d0
    p_sib_d0_col = p_sib_d0_1node / alpha_bad_rows
    p_sib_d01_col = E_B_d01 / theta_d01

    L_SEG_NODE = L_SEG * 2 * M_X
    p_zero_seg_node = F(L_SEG * (2 * M_X + 1), R)
    p_1_seg_lb = (
        (F(1) - F(1, 64)) * F(L_SEG_NODE) * q_d0_in
        - F(L_SEG_NODE * L_SEG_NODE, 2) * F(R, R - 1) * (q_d0_ub * q_d0_ub)
        - p_zero_seg_node
    )
    assert p_1_seg_lb > 0
    fl_thr = BLK_RECS - 1

    def _chern_lt_512(mu: F) -> F:
        if mu <= fl_thr:
            return F(1)
        u = mu / F(fl_thr)
        base = cfs(u * exp_neg_upper(u - F(1), 40, 10**30), 10**30)
        if base >= 1:
            return F(1)
        out, cur, rem = F(1), base, fl_thr
        while rem > 0:
            if rem & 1:
                out = cfs(out * cur, 10**30)
            rem >>= 1
            if rem > 0:
                cur = cfs(cur * cur, 10**30)
        return min(F(1), cfs(out, 10**24))

    n_good_g_rows = ((G_ROWS - 1) * (alpha_bad_rows.denominator - alpha_bad_rows.numerator)) // alpha_bad_rows.denominator
    p_2_seg_base = (
        F(L_SEG_NODE) * q_d01_in
        - F(L_SEG_NODE * L_SEG_NODE, 2) * F(R, R - 1) * (q_d01_ub * q_d01_ub)
        - p_zero_seg_node
    )
    dt_sub = SEGS_PER_GRP // 32
    assert SEGS_PER_GRP % dt_sub == 0
    sub_per_grp = SEGS_PER_GRP // dt_sub
    p_2_sub_base = F(dt_sub) * p_2_seg_base - F((dt_sub * L_SEG_NODE) ** 2, 2) * (q_d01_ub * q_d01_ub)
    p_prior_ub_sub = F(dt_sub * L_SEG_NODE) * q_d01_ub
    max_subs = L_LAG * sub_per_grp
    p1_sub: List[F] = [F(1)] * (max_subs + 1)
    for s in range(1, max_subs + 1):
        if p1_sub[s - 1] <= F(1, 10**24):
            p1_sub[s] = p1_sub[s - 1]
            continue
        mu_s = floor_frac_at_scale(F(s * dt_sub) * p_1_seg_lb, 10**12)
        p1_sub[s] = min(p1_sub[s - 1], _chern_lt_512(mu_s))
    p1_grp = [p1_sub[t * sub_per_grp] for t in range(L_LAG + 1)]

    _SC_24 = 10**24
    _p1_sub_int = [(p.numerator * _SC_24 + p.denominator - 1) // p.denominator for p in p1_sub]
    _base_r = F(n_good_g_rows) * p_2_sub_base
    _base_int = (_base_r.numerator * _SC_24) // _base_r.denominator
    _prior_int = (p_prior_ub_sub.numerator * _SC_24 + p_prior_ub_sub.denominator - 1) // p_prior_ub_sub.denominator
    _pen_r = F(G_ROWS) * F(dt_sub * L_SEG) * theta_d01
    _pen_int = (_pen_r.numerator * _SC_24 + _pen_r.denominator - 1) // _pen_r.denominator
    p2_grp: List[F] = [F(1)] * (L_LAG + 1)
    mu_fl_2_by_t1: List[F] = [F(0)] * (L_LAG + 1)
    for t1 in range(1, L_LAG):
        b_tot = (L_LAG - t1) * sub_per_grp
        mu2_int = 0
        for b_sub in range(1, b_tot):
            pf_i = _p1_sub_int[b_tot - b_sub]
            if pf_i >= _SC_24:
                continue
            one_m_pr = _SC_24 - (b_sub - 1) * _prior_int
            if one_m_pr <= 0:
                continue
            eff_i = (_base_int * one_m_pr) // _SC_24 - _pen_int
            if eff_i > 0:
                mu2_int += (eff_i * (_SC_24 - pf_i)) // _SC_24
        mu_fl_2_by_t1[t1] = F(mu2_int // 10**12, 10**12)
        p2_grp[t1] = _chern_lt_512(mu_fl_2_by_t1[t1])
    for t1 in range(L_LAG - 1, 0, -1):
        if p2_grp[t1] > p2_grp[t1 + 1]:
            p2_grp[t1] = p2_grp[t1 + 1]
    for t1 in range(1, L_LAG):
        assert p2_grp[t1] <= p2_grp[t1 + 1] and p1_grp[t1] <= p1_grp[t1 - 1]
    p_conv_12 = p2_grp[1] + sum(p1_grp[t] * (p2_grp[t + 1] - p2_grp[t]) for t in range(1, L_LAG))
    mu_fl_1 = floor_frac_at_scale(F(SEGS_PER_GRP) * p_1_seg_lb, 10**12)
    mu_fl_2 = mu_fl_2_by_t1[1]
    delta_flush_1leaf = cfs(
        pass_d0 * (p_bad_f_d0 + p_sib_d0_1node)
        + pass_d01 * (p_bad_f_d0 + p_bad_f_d01 + p_sib_d0_col + p_sib_d01_col + p_conv_12),
        10**24,
    )
    fl_unit = F(2 * Gamma_unit) * p_pair_ub * delta_flush_1leaf
    _fl_num, _fl_den = fl_unit.numerator * _SC, fl_unit.denominator
    ps_lag_int: List[int] = [_SC] * (L_LAG + 1)
    fl_int: List[int] = [0] * (L_LAG + 1)
    ps_eff_int: List[int] = [_SC] * (L_LAG + 1)
    for g in range(L_LAG + 1, G_GRP):
        k_fl = g - L_LAG
        fl_g_sc = (_fl_num * (k_fl * k_fl) + _fl_den - 1) // _fl_den
        pl_g_sc = ps_int[k_fl]
        pe_g_sc = pl_g_sc + fl_g_sc
        ps_lag_int.append(pl_g_sc)
        fl_int.append(fl_g_sc)
        ps_eff_int.append(_SC if pe_g_sc >= _SC else pe_g_sc)
    assert all(a + b <= _SC for a, b in zip(ps_lag_int, fl_int))
    sum_ps = F(sum(ps_eff_int), _SC)
    sum_ps_mid = F(sum(ps_eff_int[:-1]), _SC)
    sum_ps_lag = F(sum(ps_lag_int), _SC)
    ps_eff_last = F(ps_eff_int[G_GRP - 1], _SC)
    max_flush_prob_g = F(max(fl_int), _SC)
    E_factor = sum_ps / F(G_GRP)
    E_inc_open = F(S_MAX, 2) * E_factor

    # -----------------------------------------------------------------------
    # 5. Forward Non-Wrapping Linear Probing & Capacity Tail Bounds (Lemma L4)
    #    Drop at b* requires full [b*, b*+42] -> maximal full [a, b*+42] of length L in [43, M+42],
    #    hash interval I(b*, L) = [a, b_clip] <= W_pin(b*, L_hi) pinned at b_clip = min(b*+42, M-1).
    # -----------------------------------------------------------------------
    load_slot_asymp = F(S_MAX, 2) * q_L_eff(1 << 20) / F(1 << 20)
    assert load_slot_asymp < F(1, 2), f"load_slot_asymp={float(load_slot_asymp)}"
    delta_probe_fixed = F(0)
    L_cur = PROBE_CAP
    n_probe_scales = 0
    while L_cur <= HH_BKTS:
        L_hi = min(512, L_cur + 3) if L_cur < 512 else min(HH_BKTS, (5 * L_cur) // 4)
        n_probe_scales += 1
        q_hi = q_L_eff(L_hi)
        v_hi_ratio = F(v_count_L_bkts(L_hi), P)
        mu_hi = F(S_MAX) * q_hi
        p_hvy = p_heavy_fixed_b(L_hi)
        use_det_c12 = (2 * L_cur - 2 > 4 * L_SEG_LEAVES + mu_hi)
        if use_det_c12:
            k_need = 2 * L_cur - 2 - 2 * L_SEG_LEAVES
            p_win_extra = F(0)
        else:
            k_need = 2 * L_cur - 2
            p_win_extra = (
                F(2 * (M_COH_LEAVES - 1), 1) * q_diff_L_bkts_exact(L_hi)
                + F(2 * L_SEG_LEAVES) * F(2 * v_count_L_bkts(L_hi), R) * r_adj
            )
        assert mu_hi < k_need
        pair_prob_seg = F(2, R - 1) * v_hi_ratio + v_hi_ratio * v_hi_ratio
        sum_seg_pairs = F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * pair_prob_seg
        rho = cfs(mu_hi / F(k_need), 10**12)
        assert rho < 1
        alpha_ub = cfs(rho * exp_pos_upper(F(1) - rho, 18), 10**9)
        assert alpha_ub < 1
        p_bern, base_p, rem_e = F(1), alpha_ub, min(k_need, 1024)
        while rem_e > 0:
            if rem_e & 1:
                p_bern = cfs(p_bern * base_p, 10**30)
            rem_e >>= 1
            if rem_e > 0:
                base_p = cfs(base_p * base_p, 10**30)
        b_chern_fixed_b = p_hvy + sum_seg_pairs + p_bern
        gap = F(k_need) - mu_hi
        b_cheb_fixed_b = p_hvy + (mu_hi + 2 * sum_seg_pairs) / (gap * gap)
        scale_bound = p_win_extra + bkt_mass_pass_cond * min(b_chern_fixed_b, b_cheb_fixed_b)
        delta_probe_fixed += cfs(scale_bound, 10**24)
        if L_hi == HH_BKTS:
            break
        L_cur = L_hi + 1

    R_DET_CAND = 2 * M_COH_LEAVES * M_COH_LEAVES
    K_c = CAND_CAP - 1 - R_DET_CAND
    assert K_c > 0
    K_c4 = K_c // 4
    K_c2 = K_c - 2 * K_c4
    q_node_det = F(2 * w_node_exp, R)
    pass_h = F(N_H * 2 * w_node_exp, E_good_cond_lb)
    r_1 = F(R, R - 1)
    r_6 = F(2, R - 6)
    E_cand_own = (
        F(2 * L_SEG_LEAVES * S_MAX) * q_key_2m
        + F(2 * L_SEG_LEAVES * L_SEG_LEAVES) * (q_diff_cand + r_6)
    )
    E_cand_ss = (
        F(C_SEG_TOT * L_SEG * M_COH_LEAVES * (M_COH_LEAVES - 1), 2) * q_node_det * q_diff_cand
        + F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * q_node_det * q_key_det * r_adj
    )
    E_cand_x2 = (
        (F(S_MAX * S_MAX, 2) * q_node_det * q_key_det) ** 2
        + F(S_MAX**3 * M_COH_LEAVES) * q_node_det * (q_key_2m ** 2)
        + F(S_MAX**3 * L_SEG_LEAVES) * q_node_det * (q_key_det ** 2) * r_adj
        + F(S_MAX * S_MAX * M_COH_LEAVES * M_COH_LEAVES, 2) * q_node_det * q_key_det
        + F(S_MAX * S_MAX * M_COH_LEAVES * L_SEG_LEAVES) * q_node_det * (q_key_2m ** 2) * r_adj
        + F(S_MAX * S_MAX * L_SEG_LEAVES * L_SEG_LEAVES) * q_node_det * (q_key_det ** 2) * (r_adj ** 2)
    )
    delta_cand_fixed = E_cand_own / F(K_c4) + pass_h * (E_cand_ss / F(K_c4) + E_cand_x2 / F(K_c2 * K_c2))

    R_DET_REQ = 8 * M_X * M_COH_LEAVES
    K_r = REQ_CAP_NODE - 1 - R_DET_REQ
    assert K_r > 0
    K_r4 = K_r // 4
    K_r2 = K_r - 2 * K_r4
    E_req_own = (
        F(2 * L_SEG_NODE * S_MAX + 2 * LEAVES_PER_G_FULL * L_SEG_LEAVES) * q_key_2m
        + F(4 * L_SEG_NODE * L_SEG_LEAVES) * (q_diff_cand + r_6)
    )
    E_req_ss = (
        F(LEAVES_PER_G_FULL * M_COH_LEAVES) * q_diff_cand
        + F(LEAVES_PER_G_FULL * L_SEG_LEAVES) * q_key_det * r_adj
    )
    E_req_x2 = (
        (F(LEAVES_PER_G_FULL * S_MAX) * q_key_det) ** 2
        + F((LEAVES_PER_G_FULL * S_MAX * S_MAX + (LEAVES_PER_G_FULL ** 2) * S_MAX) * M_COH_LEAVES) * (q_key_2m ** 2)
        + F(LEAVES_PER_G_FULL * L_SEG_NODE * S_MAX * S_MAX + 3 * (LEAVES_PER_G_FULL ** 2) * S_MAX * L_SEG_LEAVES, 1) * (q_key_det ** 2) * r_adj
        + F(2 * LEAVES_PER_G_FULL * S_MAX * M_COH_LEAVES * M_COH_LEAVES) * q_key_det
        + F(4 * LEAVES_PER_G_FULL * S_MAX * M_COH_LEAVES * L_SEG_LEAVES) * (q_key_2m ** 2) * r_adj
        + F(4 * LEAVES_PER_G_FULL * S_MAX * L_SEG_LEAVES * L_SEG_LEAVES) * (q_key_det ** 2) * (r_adj ** 2)
    )
    delta_req_fixed = F(2) * (E_req_own / F(K_r4) + E_req_ss / F(K_r4) + E_req_x2 / F(K_r2 * K_r2))
    delta_res_blk_coll = F(2) * (
        F(2 * M_X - 1) * q_diff_cand
        + F(2 * M_X * (RES_BLK_STEPS - 1), 1) * q_key_2m * r_adj
    )
    delta_cap_fixed = delta_probe_fixed + delta_cand_fixed + delta_req_fixed + delta_res_blk_coll
    delta_cap_tot = mu_ub * delta_cap_fixed

    n_batches_tot = N_G * (Y_TOT_FULL // B_Y)
    delta_rej_main = (
        F(3) * (p_rej_p_once ** T_REJ)
        + F(3 * C_SEG_TOT) * (p_rej_r_once ** T_REJ)
        + F(2 * n_batches_tot) * (p_rej_p_once ** T_REJ)
    )
    delta_zero_batch = F(26 * S_MAX, R)
    delta_fail_det = cfs(delta_phase0 + delta_cap_tot + delta_rej_main + delta_zero_batch + delta_bad_f, 10**24)
    delta_tot = p_no_coll_full + delta_fail_det
    lo_run = F(1) - delta_tot
    assert lo_run > F(999, 1000), f"lo_run too low: {float(lo_run)}"

    R128 = 1 << 128
    need_num = SUCCESS_TARGET.numerator * R128 * lo_run.denominator
    need_den = SUCCESS_TARGET.denominator * lo_run.numerator
    K_gate = (need_num + need_den - 1) // need_den
    p_gate = F(K_gate, R128)
    assert p_gate * lo_run >= SUCCESS_TARGET and F(K_gate - 1, R128) * lo_run < SUCCESS_TARGET

    # -----------------------------------------------------------------------
    # 6. Exact Zero-Heuristic Branch Expectations for Equal-Sum Octad (r=4, M_X=8)
    # -----------------------------------------------------------------------
    p_efold_t2 = F(1, 2) + F(64 * EPS, R)
    p_thm1_indep = F(1, 4) + F(16 * EPS, R)
    # W3-1 Exact 2D-DFT Wiener-algebra & 1D-DFT tent-rearrangement bounds (zero Weil sums, zero heuristics):
    # Single-triangle Wiener norm: ||1_{T_1}||_A <= 1/4 + (1+ln H)(3/2+ln H) + (1/2)(1+ln H) + 1/6 < 32,000 < 40,000.
    W_tri_ub = F(40_000)
    p_dft_1tri = F(1, 1 << 100)
    p_dft_2tri = F(1, 1 << 85)
    assert F(16 * P, R * (P - 1)) * W_tri_ub < p_dft_1tri, "1-triangle 2D-DFT Wiener discrepancy must be < p_dft_1tri"
    assert F(4 * P, R * (P - 1)) * (1 + 8 * W_tri_ub) * (2 * W_tri_ub) < p_dft_2tri, "2-triangle 2D-DFT Wiener discrepancy must be < p_dft_2tri"
    assert F(8) * (W_tri_ub ** 2) * (1 << 200) < R - 1, "1-triangle 2D-DFT slack must dominate"
    assert F(4) * (W_tri_ub ** 4) * (1 << 170) < R - 1, "2-triangle 2D-DFT slack must dominate"
    # Exact 1D-DFT tent second-difference rearrangement bound for E_u[min(mu(u), mu(gamma*u))/P] (gamma != +-1):
    # a_1 > 1/pi_ub^2, a_3 < 1/(9*pi_lb^2) + 1/P; E[|f(u)-f(gu)|] >= 2*E[(f(u)-f(gu))^2] >= 8*(a_1-a_3)^2.
    pi_lb = F(31415926, 10_000_000)
    pi_ub = F(355, 113)
    a1_lb = F(1) / (pi_ub * pi_ub)
    a3_ub = F(1) / (9 * pi_lb * pi_lb) + F(1, P)
    assert a1_lb > a3_ub
    p_uc3_tent_ub = F(1, 4) - F(4) * ((a1_lb - a3_ub) ** 2) + F(4, P)
    p_uc1_w3 = F(1, 4) + p_dft_1tri + F(16 * EPS, R)
    p_q01_w3 = F(1, 4) + p_dft_1tri + F(32 * EPS, R)
    p_uc3_w3 = p_uc3_tent_ub + p_dft_2tri + F(16 * EPS, R)
    p_efold_5w = F(8 * EPS, R - 1)
    p_efold_5w_modp = F(6 * EPS, P - 1)

    fwd_oct_exp = (
        F(cnt["fwd_oct_6_hot"], 6)
        + 4 * p_uc1_w3 + 4 * p_uc3_w3 + 4 * p_q01_w3
        + 4 * p_thm1_indep + 4 * p_thm1_indep
    )
    bwd_oct_exp = (
        F(cnt["bwd_oct_6_hot"], 6)
        + 2 * (
            4 * (p_thm1_indep + p_thm1_indep + p_thm1_indep)
            + 2 * (4 * p_thm1_indep)
        )
    )
    inst_fwd_per_inc = (fwd_oct_exp + F(cnt["fwd_pro_epi"], B_Y)) / M_X
    inst_bwd_per_inc = (bwd_oct_exp + F(cnt["bwd_pro_epi"], B_Y)) / M_X

    # Self-contained RCB-2016 constant-time projective formulas (Algorithms 4 & 6 on a = -3)
    rcb_dbl_wc = 3 * cnt["gfp_sqr_wc"] + 10 * cnt["gfp_mul_wc"] + 18 * cnt["fe_add_ct_wc"] + 10 * cnt["fe_sub_ct_wc"] + 167
    rcb_add_wc = 14 * cnt["gfp_mul_wc"] + 20 * cnt["fe_add_ct_wc"] + 15 * cnt["fe_sub_ct_wc"] + 160
    k_by = B_Y.bit_length() - 1
    assert (1 << k_by) == B_Y
    seg_tree_wc = k_by * cnt["ychain_const_wc"] + (B_Y - 1) * (cnt["ychain_per_lane_wc"] + 16) + k_by * 32
    seg_init_wc = (
        3 * 256 * (rcb_dbl_wc + rcb_add_wc) + rcb_add_wc + 2_000 + k_by * rcb_dbl_wc
        + cnt["gfp_inv_wc"] + (5 * (k_by + 2)) * cnt["gfp_mul_wc"] + 5_000 + seg_tree_wc + 6 * B_Y + 32
    )
    leader_per_Y = (
        F((BATCHES_PER_SEG - 1) * cnt["ychain_batch_wc"], L_SEG) + F(cnt["yprep_wc"])
        + F(cnt["ypipe_tx_pkt32_wc"] + cnt["wfe_iter_wc"], YPKT) + F(seg_init_wc, L_SEG)
    )
    per_Y_per_inc = (
        F(cnt["gfp_inv_wc"] + cnt["byd_pro_epi"] + 256, B_Y * M_X)
        + F(F(cnt["ypipe_pkt32_wc"] + 2 * cnt["wfe_iter_wc"], YPKT) + F(cnt["ypipe_pro_epi"], B_Y), M_X)
        + leader_per_Y / (K_COH * M_X)
    )
    inst_leaf_hot = inst_fwd_per_inc + inst_bwd_per_inc + per_Y_per_inc

    # -----------------------------------------------------------------------
    # 7. Transport, Cold Linear Probing (Spitzer-Renewal), Init, Build, Phase 0, R1-R4
    # -----------------------------------------------------------------------
    r1_fl_wc = max(cnt["r1_flush_stub_wrap"], cnt["dr1_fl_wrap"])
    hop1_sched_per_blk = cnt["txc_wrap"] + cnt["rx_col_disp_wc"] + 2 * cnt["wfe_iter_wc"]
    hop2_sched_per_blk = cnt["txr_wrap"] + cnt["rx_row_disp_wc"] + 2 * cnt["wfe_iter_wc"]
    xport_hot_per_rec = (
        F(cnt["bwd_flush_stub_wrap"] + cnt["btx_512"] + hop1_sched_per_blk, BLK_RECS)
        + F(cnt["r1_512_hot"], BLK_RECS)
        + F(r1_fl_wc + cnt["btx_512"] + hop2_sched_per_blk, BLK_RECS)
        + F(cnt["hb_512_hot"], BLK_RECS)
    )

    C_PROBE_MAX = cnt["hb_cold_enter_s1"] + cnt["hb_cold_full_init"] + PROBE_CAP * cnt["hb_cold_step_miss"]
    L_WIN_OWN = 2 * L_SEG_LEAVES + PROBE_CAP
    w_own_prox_v = v_count_L_bkts(L_WIN_OWN + PROBE_CAP)
    p_own_prox = (
        F(M_COH_LEAVES - 1) * q_diff_L_bkts_exact(L_WIN_OWN + PROBE_CAP)
        + F(L_SEG_LEAVES) * F(2 * w_own_prox_v, R) * r_adj
        + F(2 * L_SEG * M_X, R)
    )
    p_own_run_uncond = F(0)
    L_wcur = L_WIN_OWN
    while L_wcur <= HH_BKTS:
        L_whi = min(HH_BKTS, (5 * L_wcur) // 4)
        q_whi = q_L_eff(L_whi)
        v_whi = F(v_count_L_bkts(L_whi), P)
        mu_whi = F(S_MAX) * q_whi
        k_wneed = 2 * L_wcur - L_SEG_LEAVES
        assert mu_whi < k_wneed
        gap_w = F(k_wneed) - mu_whi
        pair_w = F(2, R - 1) * v_whi + v_whi * v_whi
        sum_pairs_w = F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * pair_w
        p_w_cheb = p_heavy_fixed_b(L_whi) + (mu_whi + 2 * sum_pairs_w) / (gap_w * gap_w)
        p_own_run_uncond += cfs(bkt_mass_pass_uncond * p_w_cheb, 10**24)
        if L_whi == HH_BKTS:
            break
        L_wcur = L_whi + 1

    M_W = 2 * PROBE_CAP
    v_mw_r = F(v_count_L_bkts(M_W), P)
    p_heavy_mw = bkt_mass_pass_uncond * F(M_W) * p_heavy_fixed_b(1)
    p_dupseg_mw = bkt_mass_pass_uncond * F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * (F(2, R - 1) * v_mw_r + v_mw_r * v_mw_r)
    eps_pois = F(1, 1 << 25)
    q_pois_1 = (F(1) + eps_pois) * exp_neg_upper(eps_pois, 40, 10**60)
    assert q_pois_1 < 1
    C_SEG_GRP = N_COH * SEGS_PER_GRP
    C_SEG_POOL_GRP = COHS_PER_POOL * SEGS_PER_GRP
    # Classwise Poissonization across all N_POOLS = 4,096 independent pools (Lemma L5.1):
    # within each fixed pool c, all n_{g,c} >= C_SEG_POOL_GRP segments are strictly i.i.d.
    # conditioned on (X, M, A_aff); union-bound underflow across all N_POOLS independent Poissons.
    p_pois_under = F(N_POOLS) * exp_neg_upper(F(C_SEG_POOL_GRP) * (F(1) - q_pois_1), 40, 10**60)
    assert p_pois_under < F(1, 10**30)
    p_spitzer_bad_uncond = cfs(delta_probe_fixed + p_heavy_mw + p_dupseg_mw + p_pois_under + F(S_MAX, R), 10**24)
    w_1bkt_es_num = 2 * w_1bkt_v_ub + 2 * B_Y * M_X
    # Exact Independent-Copy Resampling Coupling bound for stopping-time covariance:
    # Replacing every segment hitting the 2*PROBE_CAP local window by an independent copy
    # changes 1_surv with prob <= 8 * mu_ub * p_hit_seg_loc, while conditioning the remaining
    # segments on avoiding the window perturbs the Chen-Stein survival bound by <= delta_es_cond.
    p_hit_seg_loc = F(2 * PROBE_CAP * L_SEG_LEAVES * w_1bkt_es_num, R)
    assert p_hit_seg_loc < F(1, 100)
    delta_es_cond = (
        mu_ub * (F(2) * r_pair_adj * p_hit_seg_loc + F(2 * M_COH_LEAVES * M_W * 2 * w_1bkt_v_ub, R))
        + F(5) * p_hit_seg_loc * _b_tail_max
    )
    delta_es_resamp = F(8) * mu_ub * p_hit_seg_loc + delta_es_cond
    q1_eff = q_L_eff(1)
    L_EXACT = 20
    L_GRP_LEAVES = S_MAX // G_GRP
    _SC_P, _SC_18, _SC_12 = 10**24, 10**18, 10**12

    def _exp_neg_lo_24(x_num: int, x_den: int) -> int:
        if x_num == 0:
            return _SC_P
        k, a, b = 0, x_num, x_den
        while 2 * a > b:
            b <<= 1
            k += 1
        num, den = 1, 1
        for j in range(25, 0, -1):
            bj = b * j
            num = den * bj - num * a
            den = den * bj
        q = (num * _SC_P) // den
        for _ in range(k):
            q = (q * q) // _SC_P
        return q

    def _exp_pos_hi_18(x_num: int, x_den: int) -> int:
        num, den = 21, 19
        for j in range(18, 0, -1):
            bj = x_den * j
            num = den * bj + num * x_num
            den = den * bj
        return (num * _SC_18 + den - 1) // den

    def _pois_tail_18(a: int, b: int, m: int, e_lo_24: int) -> int:
        t = e_lo_24
        cdf = t
        for j in range(1, m):
            t = (t * a) // (b * j)
            cdf += t
        cdf_18 = cdf // 10**6
        if cdf_18 >= _SC_18:
            return 0
        return _SC_18 if cdf_18 <= 0 else _SC_18 - cdf_18

    _q1_u_r = (F(1) + eps_pois) * F(S_MAX, 2 * G_GRP) * q1_eff
    _q1_num, _q1_den = _q1_u_r.numerator, _q1_u_r.denominator
    _base_uncond_r = p_own_prox + p_own_run_uncond + p_spitzer_bad_uncond + delta_flush_1leaf + delta_es_resamp + F(1, R)
    _base_uncond_insns = C_PROBE_MAX * _base_uncond_r
    _base_uncond_steps = PROBE_CAP * _base_uncond_r
    _sp_insns_sc = _sp_steps_sc = _fl_tot_sc = 0
    PROBE_BLK = 32
    for b0 in range(0, G_GRP, PROBE_BLK):
        b1 = min(G_GRP - 1, b0 + PROBE_BLK - 1)
        b1_plus = min(G_GRP - 1, b1 + L_LAG)
        u_12 = ((b1_plus + 1) * _q1_num * _SC_12 + _q1_den - 1) // _q1_den
        assert u_12 < _SC_12
        ep_18 = _exp_pos_hi_18(_SC_12 - u_12, _SC_12)
        a_12 = (u_12 * ep_18 + _SC_18 - 1) // _SC_18
        a2_18 = (a_12 * a_12 + 10**6 - 1) // 10**6
        e_lo_1 = _exp_neg_lo_24(2 * u_12, _SC_12)
        e_lo_L, a2_pow = _SC_P, _SC_18
        sum_pL_18 = sum_pL_over_L_18 = 0
        for L in range(1, L_EXACT + 1):
            e_lo_L = (e_lo_L * e_lo_1) // _SC_P
            a2_pow = (a2_pow * a2_18 + _SC_18 - 1) // _SC_18
            pL_18 = _pois_tail_18(2 * L * u_12, _SC_12, 2 * L, e_lo_L)
            if a2_pow < pL_18:
                pL_18 = a2_pow
            sum_pL_18 += pL_18
            sum_pL_over_L_18 += (pL_18 + L - 1) // L
        a_start = (a2_pow * a2_18 + _SC_18 - 1) // _SC_18
        one_m_a2 = _SC_18 - a2_18
        sum_pL_18 += (a_start * _SC_18 + one_m_a2 - 1) // one_m_a2
        sum_pL_over_L_18 += (a_start * _SC_18 + (L_EXACT + 1) * one_m_a2 - 1) // ((L_EXACT + 1) * one_m_a2)
        e_sp_lo = _exp_neg_lo_24(sum_pL_over_L_18, _SC_18)
        p_n2_18 = (_SC_P - e_sp_lo + 10**6 - 1) // 10**6 if e_sp_lo < _SC_P else 0
        bar_c_18 = 6 * u_12 * 10**6 + p_n2_18 + 10 * sum_pL_18
        w_lag_sc = sum(ps_lag_int[b0:b1 + 1])
        w_fl_sc = sum(fl_int[b0:b1 + 1])
        _sp_insns_sc += w_lag_sc * (2 * bar_c_18)
        _sp_steps_sc += w_lag_sc * (2 * sum_pL_18)
        _fl_tot_sc += w_fl_sc

    _es_insns_sum = F(2 * G_GRP) * _base_uncond_insns
    _es_steps_sum = F(2 * G_GRP) * _base_uncond_steps
    es_total_slack_insns = F(_fl_tot_sc, _SC) * (2 * C_PROBE_MAX) + _es_insns_sum
    es_total_slack_steps = F(_fl_tot_sc, _SC) * (2 * PROBE_CAP) + _es_steps_sum
    cold_probe_sum_insns = F(_sp_insns_sc, _SC * _SC_18) + es_total_slack_insns
    cold_probe_sum_steps = F(_sp_steps_sc, _SC * _SC_18) + es_total_slack_steps
    cold_probe_E_insns_per_inc = cold_probe_sum_insns / sum_ps
    cold_probe_E_steps_per_inc = cold_probe_sum_steps / sum_ps
    es_slack_per_inc = es_total_slack_insns / sum_ps

    q_l1_det = F(2 * w_l1_pair, R)
    q_l144_det = F(2 * w_l144_pair, R)
    own_l1_sameY = F(M_COH_LEAVES - 1) * q_diff_l1
    own_l1_diffY = F(L_SEG_LEAVES) * q_l1_det * r_adj
    own_l144_sameY = F(M_COH_LEAVES - 1) * q_diff_l144
    own_l144_diffY = F(L_SEG_LEAVES) * q_l144_det * r_adj
    own_cand_sameY = F(M_COH_LEAVES - 1) * q_diff_cand
    own_cand_diffY = F(L_SEG_LEAVES) * q_key_det * r_adj
    assert S_MAX == G_GRP * L_GRP_LEAVES
    sum_g1_ps = F(sum((g + 1) * ps_eff_int[g] for g in range(G_GRP)), _SC)
    E_l1_matches_tot = F(S_MAX) * own_l1_sameY + sum_g1_ps * F(L_GRP_LEAVES * L_GRP_LEAVES) * q_l1_det + sum_ps * F(L_GRP_LEAVES) * own_l1_diffY
    E_l144_matches_tot = F(S_MAX) * own_l144_sameY + sum_g1_ps * F(L_GRP_LEAVES * L_GRP_LEAVES) * q_l144_det + sum_ps * F(L_GRP_LEAVES) * own_l144_diffY
    E_cands_tot = mu_ub + F(S_MAX) * own_cand_sameY + sum_g1_ps * F(L_GRP_LEAVES * L_GRP_LEAVES) * q_key_det + sum_ps * F(L_GRP_LEAVES) * own_cand_diffY
    E_l144_matches_tot += E_cands_tot
    E_l1_matches_tot += E_l144_matches_tot

    inst_leaf_wc = (
        (F(cnt["fwd_oct_6_wc"], 6) + F(cnt["fwd_pro_epi"], B_Y)) / M_X
        + (F(cnt["bwd_oct_6_wc"], 6) + F(cnt["bwd_pro_epi"], B_Y)) / M_X
        + per_Y_per_inc
    )
    E_inc_lag = F(S_MAX, 2) * sum_ps_lag / F(G_GRP)
    E_inc_fl = E_inc_open - E_inc_lag
    assert E_inc_fl >= 0
    row_leaf_hot = E_inc_lag * inst_leaf_hot + E_inc_fl * inst_leaf_wc
    row_xport_hot = E_inc_open * (2 * xport_hot_per_rec)
    row_home_cold = (
        E_inc_open * cold_probe_E_insns_per_inc
        + E_l1_matches_tot * cnt["hb_cold_l1_s1"]
        + E_l144_matches_tot * cnt["hb_cold_l1_s2"]
        + E_cands_tot * cnt["hb_cold_cand_wr"]
    )
    end_grp_drain_g = H_ROWS * (cnt["dtxc_wrap"] + cnt["dtx_var_wc"] + 2 * cnt["wfe_iter_wc"])
    end_grp_drain_h = H_COLS * (cnt["rx_col_disp_wc"] + cnt["dr1_var_wc"] + cnt["dtxr_wrap"] + cnt["dtx_var_wc"] + cnt["rx_row_disp_wc"] + cnt["dhb_var_hot_wc"] + 4 * cnt["wfe_iter_wc"])
    row_grp_drain = ps_eff_last * (F(N_G * end_grp_drain_g) + F(N_H * end_grp_drain_h))

    assert (HH_BKTS * 64) % 524288 == 0
    zva_per_h = (HH_BKTS * 64 // 524288 + 1) * cnt["zva_loop_2048"] + H_COLS * 8 + 1024
    zva_per_g = 72 * cnt["zva_loop_2048"] + H_ROWS * 8 + 1024
    row_zero_init = F(N_H * zva_per_h + N_G * zva_per_g)
    zva256_extra_h = (HH_BKTS * 64 // 65536 - HH_BKTS * 64 // 524288 + 7) * cnt["zva_loop_2048"]
    zva256_extra_g = 7 * 72 * cnt["zva_loop_2048"]
    zva256_extra_tot = F(N_H * zva256_extra_h + N_G * zva256_extra_g)

    assert ROWS_STD % 64 == 0 and ROWS_COMB % 64 == 0
    tu_1tbl_wc = (
        (ROWS_STD // 64) * cnt["tu_loop_64_fast"] + (ROWS_STD // K_DIR + 5 * K_DIR) * cnt["tu_slow64_extra"]
        + 5 * K_DIR * (cnt["tu_pro_epi"] + 63 * cnt["tu_tail_wc"]) + 5 * 350_000_000
    )
    tud_1tbl_wc = ROWS_STD * cnt["tud_loop_wc"] + 5 * 8192
    tc1_1tbl_wc = (ROWS_STD // 32) * cnt["tc1_loop_32"] + 5 * 8192
    tcm_1tbl_wc = (
        (ROWS_STD // 64) * cnt["tcm_loop_64_fast"] + (ROWS_STD // K_DIR + 5 * K_DIR) * cnt["tcm_slow64_extra"]
        + 5 * K_DIR * (cnt["tcm_pro_epi"] + 63 * cnt["tcm_tail_wc"]) + 5 * 350_000_000
    )
    tcb_1tbl_wc = (
        (ROWS_COMB // 64) * cnt["tcb_loop_64_fast"] + (ROWS_COMB // K_DIR + 6 * K_DIR) * cnt["tcb_slow64_extra"]
        + 6 * K_DIR * (cnt["tcb_pro_epi"] + 63 * cnt["tcb_tail_wc"]) + 6 * 350_000_000
    )
    tt6_tot_wc = (
        (TOOM6_ROWS_TOT // 8) * cnt["tt6_loop_8_wc"]
        + 66 * (cnt["tt6_pro_epi"] + 7 * cnt["tt6_tail_wc"] + 8192)
    )
    bld_per_g = 1 * tu_1tbl_wc + 2 * tud_1tbl_wc + 2 * tcm_1tbl_wc + 2 * tcb_1tbl_wc + tt6_tot_wc + 500_000
    row_tbl_build = F(N_G * bld_per_g)

    p0_xport_per_rec = F(2 * cnt["btx_512"] + cnt["r1_512_hot"] + hop1_sched_per_blk + hop2_sched_per_blk, BLK_RECS // 2)
    p0_per_pt_insns = F(cnt["ychain_p0_wc"] * (P0_CHAIN_LEN - 1), P0_BATCH * P0_CHAIN_LEN) + p0_xport_per_rec + 500
    p0_chain_init_exact = 2 * 256 * (rcb_dbl_wc + rcb_add_wc) + 5_000
    p0_stageB_insns = mu_pair_ub * (p0_xport_per_rec + 500)
    row_phase0 = (
        F(N_H * P0_CHAINS_PER_H * p0_chain_init_exact)
        + F(P0_PTS_TOT) * p0_per_pt_insns
        + p0_stageB_insns
        + F(N_H * (2 * end_grp_drain_h + 2 * cnt["bar_grp_per_node"] + (1 << 32)))
        + F(P0_SID_FILTER_WC)
    )

    res_seed_rcb_wc = (
        2_000 + 3 * 256 * (rcb_dbl_wc + rcb_add_wc) + rcb_add_wc
        + cnt["gfp_inv_wc"] + 50 * cnt["gfp_mul_wc"] + M_X * cnt["fe_sub_ct_wc"] + 5_000
    )
    res_step_scan_wc = (
        cnt["gfp_inv_wc"] + 3 * (M_X - 1) * cnt["gfp_mul_wc"]
        + M_X * (7 * cnt["fe_sub_ct_wc"] + 4 * cnt["gfp_mul_wc"] + 2 * cnt["gfp_sqr_wc"]
                 + 2 * cnt["fe_add_ct_wc"] + 2 * cnt["yprep_frac_wc"] + 256)
    )
    res_1endpt_wc = res_seed_rcb_wc + res_step_scan_wc
    res_final_verify_wc = cnt["res_net_per_cand_wc"] + 2 * (50_000 + 256 * (rcb_dbl_wc + rcb_add_wc) + 5_000)
    cand_res_wc = 2 * res_1endpt_wc + res_final_verify_wc
    seed_dist_per_seg = cnt["seed_send_wc"] + (K_COH - 1) * cnt["seed_recv_wc"]
    seed_dist_ls64_per_seg = cnt["seed_send_ls64"] + (K_COH - 1) * cnt["seed_recv_ls64"]
    seed_dist_open = sum_ps * F(C_SEG_GRP * seed_dist_per_seg)
    seed_dist_wc = F(C_SEG_TOT * seed_dist_per_seg)
    extract_tot_wc = F(2 * N_TOT * cnt["extract_pass_wc"])
    extract_tot_ls64 = F(2 * N_TOT * cnt["extract_ls64_wc"])
    row_sync_res = (
        F(N_TOT) * (sum_ps_mid * cnt["bar_mid_grp_per_node"] + ps_eff_last * cnt["bar_grp_per_node"])
        + E_cands_tot * cand_res_wc + seed_dist_open + extract_tot_wc
    )

    wc_inst_per_inc = (
        inst_leaf_wc + 2 * xport_hot_per_rec
        + 2 * (cnt["hb_cold_enter_s1"] + cnt["hb_cold_full_init"] + PROBE_CAP * (cnt["hb_cold_step_miss"] + 2 * cnt["hb_cold_cand_hit_capfull"]))
    )
    W_opened_wc = (
        F(S_MAX, 2) * wc_inst_per_inc
        + F(N_G * end_grp_drain_g + N_H * end_grp_drain_h)
        + F(N_TOT) * ((G_GRP - 1) * cnt["bar_mid_grp_per_node"] + cnt["bar_grp_per_node"])
        + row_zero_init + row_tbl_build + row_phase0 + F(P0_M_SIDE) * (p0_xport_per_rec + 500) + F(N_H * P0_RECV_CAP * 500)
        + F(N_H * CAND_CAP) * (cand_res_wc + (cnt["hb_cold_cand_wr"] - cnt["hb_cold_cand_skip"]))
        + seed_dist_wc + extract_tot_wc
    )
    row_cap_tail = delta_fail_det * W_opened_wc

    E_run = cfs(
        row_leaf_hot + row_xport_hot + row_home_cold + row_grp_drain
        + row_zero_init + row_tbl_build + row_phase0 + row_sync_res + row_cap_tail,
        10**24,
    )
    GATE_WC_INSTS = 256
    assert cnt["gate_wc"] == 6 <= GATE_WC_INSTS
    E_total_insts = cfs(F(GATE_WC_INSTS) + p_gate * E_run, 10**24)
    E_total_units = E_total_insts / C_UNIT
    log2_lo, log2_hi = log2_enclosure(E_total_units)
    claim_frac = cfs(log2_hi, 10**15)
    assert log2_lo < log2_hi <= claim_frac

    _, e_run_insts_l2_hi = log2_enclosure(E_run)
    _, e_run_units_l2_hi = log2_enclosure(E_run / C_UNIT)
    _, e_tot_insts_l2_hi = log2_enclosure(E_total_insts)
    _, prep_l2_hi = log2_enclosure(cfs((row_zero_init + row_tbl_build + row_phase0) / C_UNIT, 10**24))
    _, wc_l2_hi = log2_enclosure(cfs((F(GATE_WC_INSTS) + W_opened_wc) / C_UNIT, 10**24))

    # -----------------------------------------------------------------------
    # 8. Exact Pure-Fraction Sensitivities: no-LS64, 256B-ZVA, sw8-13st
    # -----------------------------------------------------------------------
    nols64_per_inc = (
        (F(cnt["fwd_oct_6_ls64"], 6) + F(cnt["bwd_oct_6_ls64"], 6)) / M_X
        + F(cnt["bwd_pro_epi_ls64"], B_Y * M_X)
        + F(cnt["ypipe_pkt32_ls64"], YPKT * M_X)
        + F(cnt["ypipe_tx_pkt32_ls64"], YPKT * K_COH * M_X)
        + 2 * F(
            cnt["bwd_flush_stub_ls64"] + 2 * cnt["btx_512_ls64"]
            + cnt["r1_512_ls64"] + cnt["r1_flush_stub_ls64"] + cnt["hb_512_ls64_hot"],
            BLK_RECS,
        )
        + cold_probe_E_steps_per_inc * cnt["hb_cold_step_ls64"]
    )
    nols64_bld = F(N_G * (5 * ROWS_STD + 2 * ROWS_COMB + TOOM6_ROWS_TOT) * 3, 1)
    drain_ls64_g = H_ROWS * cnt["dtx_var_ls64"]
    drain_ls64_h = H_COLS * (cnt["dtx_var_ls64"] + cnt["dr1_var_ls64"] + cnt["dhb_var_ls64"])
    nols64_drain = (
        ps_eff_last * (F(N_G * drain_ls64_g + N_H * drain_ls64_h) + F(N_TOT * cnt["bar_grp_ls64"]))
        + sum_ps_mid * F(N_TOT * cnt["bar_mid_grp_ls64"])
        + sum_ps * F(C_SEG_GRP * seed_dist_ls64_per_seg) + extract_tot_ls64
    )
    nols64_p0 = (
        (F(P0_PTS_TOT) + mu_pair_ub) * (F(2 * cnt["btx_512_ls64"] + cnt["r1_512_ls64"] + cnt["r1_flush_stub_ls64"], BLK_RECS // 2) + 48)
        + F(N_H * (2 * drain_ls64_h + 2 * cnt["bar_grp_ls64"] + 8 * P0_TAKE), 1)
        + F(1 << 64)
    )
    nols64_wc = (
        F(S_MAX, 2) * (nols64_per_inc + 2 * PROBE_CAP * cnt["hb_cold_step_ls64"])
        + nols64_bld + nols64_p0 + F(P0_M_SIDE) * (F(2 * cnt["btx_512_ls64"] + cnt["r1_512_ls64"] + cnt["r1_flush_stub_ls64"], BLK_RECS // 2) + 48) + F(N_H * P0_RECV_CAP * 48)
        + F(N_H * CAND_CAP * cnt["res_net_per_cand_ls64"])
        + F(N_G * drain_ls64_g + N_H * drain_ls64_h)
        + F(N_TOT) * (cnt["bar_grp_ls64"] + (G_GRP - 1) * cnt["bar_mid_grp_ls64"])
        + F(C_SEG_TOT * seed_dist_ls64_per_seg) + extract_tot_ls64
    )
    E_run_nols64 = cfs(
        E_run + E_inc_open * nols64_per_inc + nols64_bld + nols64_drain + nols64_p0
        + E_cands_tot * cnt["res_net_per_cand_ls64"] + delta_fail_det * nols64_wc,
        10**24,
    )
    _, nols64_l2_hi = log2_enclosure(cfs((F(GATE_WC_INSTS) + p_gate * E_run_nols64) / C_UNIT, 10**24))
    nols64_claim = cfs(nols64_l2_hi, 10**15)

    E_run_zva256 = cfs(E_run + (F(1) + delta_fail_det) * zva256_extra_tot, 10**24)
    _, zva256_l2_hi = log2_enclosure(cfs((F(GATE_WC_INSTS) + p_gate * E_run_zva256) / C_UNIT, 10**24))
    zva256_claim = cfs(zva256_l2_hi, 10**15)

    sw_ep = F(cnt["sw8_ep_rx_disp_extra"])
    sw_256 = F(SW8_STAGES * cnt["sw8_pkt256_stage_wc"]) + sw_ep
    sw_1 = F(SW8_STAGES * cnt["sw8_pkt1_stage_wc"])
    sw_1d = sw_1 + sw_ep
    sw_2d = F(SW8_STAGES * cnt["sw8_pkt2_stage_wc"]) + sw_ep
    sw_257 = F(SW8_STAGES * cnt["sw8_pkt257_stage_wc"]) + sw_ep
    sw_mwave = F(SW8_STAGES * (N_TOT // 8) * cnt["sw8_marker_wave_core_wc"] + N_TOT * cnt["sw8_ep_marker_wc"], 1)
    sw_leaf_per_inc = F(4, BLK_RECS) * sw_256
    sw_p0 = (
        (F(P0_PTS_TOT) + mu_pair_ub) / F(BLK_RECS // 2) * 2 * sw_256
        + F(N_H * H_COLS * 4) * sw_257
        + F(N_TOT * (10 * 3 + 4) + N_H * P0_TAKE, 1) * sw_1
        + 8 * sw_mwave
    )
    sw_bar = F(N_TOT) * (sum_ps_mid * 8 * 3 + ps_eff_last * 10 * 3 + 2 * 3) * sw_1
    sw_mwave_grp = (sum_ps_mid * 6 + ps_eff_last * 8) * sw_mwave
    sw_drain = ps_eff_last * F(N_G * H_ROWS + N_H * H_COLS * 2) * sw_257
    sw_res_per_cand = 4 * (sw_1d + sw_2d)
    sw_res = E_cands_tot * sw_res_per_cand
    sw_startup = F(4 * SW8_STAGES * (N_TOT // 8) * cnt["sw8_scan_wc"], 1)
    sw_wc = (
        F(S_MAX, 2) * sw_leaf_per_inc + sw_p0 + F(P0_M_SIDE) / F(BLK_RECS // 2) * 2 * sw_256 + sw_startup
        + F(N_TOT) * ((G_GRP - 1) * 8 * 3 + 10 * 3 + 2 * 3) * sw_1
        + ((G_GRP - 1) * 6 + 8) * sw_mwave
        + F(N_G * H_ROWS + N_H * H_COLS * 2) * sw_257
        + F(N_H * CAND_CAP) * sw_res_per_cand
    )
    sw_extra_run = cfs(E_inc_open * sw_leaf_per_inc + sw_p0 + sw_bar + sw_mwave_grp + sw_drain + sw_res + sw_startup + delta_fail_det * sw_wc, 10**24)
    _, sw_l2_hi = log2_enclosure(cfs((F(GATE_WC_INSTS) + p_gate * (E_run + sw_extra_run)) / C_UNIT, 10**24))
    sw_claim = cfs(sw_l2_hi, 10**15)

    _L = locals()
    fkeys = (
        "p_no_coll_full", "delta_flush_1leaf", "max_flush_prob_g", "delta_phase0",
        "delta_p0_f0", "delta_p0_count", "delta_p0_samechain_oct", "p0_chain_share_ub",
        "delta_p0_recv_loss", "delta_p0_sidon", "delta_probe_fixed", "delta_cand_fixed",
        "delta_req_fixed", "delta_res_blk_coll", "delta_cap_tot", "delta_rej_main",
        "delta_zero_batch", "delta_bad_f", "p_efold_oct_def", "delta_fail_det",
    )
    tkeys = (
        "claim_frac", "log2_lo", "log2_hi", "E_total_insts", "E_total_units", "E_run",
        "K_gate", "p_gate", "lo_run", "eta_guard", "mu_ub", "E_factor", "E_inc_open",
        "load_slot_asymp", "mu_fl_1", "mu_fl_2", "inst_fwd_per_inc", "inst_bwd_per_inc",
        "per_Y_per_inc", "seg_init_wc", "cand_res_wc", "res_1endpt_wc", "res_final_verify_wc",
        "inst_leaf_hot", "es_slack_per_inc", "mu_oct_lb", "rcb_dbl_wc", "rcb_add_wc",
    )
    out = {k: _L[k] for k in tkeys}
    out.update({
        "counts": cnt, "layout": lay, "E_total_insts_l2_hi": e_tot_insts_l2_hi,
        "E_run_insts_l2_hi": e_run_insts_l2_hi, "E_run_units_l2_hi": e_run_units_l2_hi,
        "prep_l2_hi": prep_l2_hi, "wc_l2_hi": wc_l2_hi, "mu_g_full_lb": mu_g_full_lb,
        "n_probe_scales": n_probe_scales, "eff_inst_per_inc": E_run / E_inc_open,
        "failures": {k: _L[k] for k in fkeys},
        "rows": {k: _L["row_" + k] for k in ("leaf_hot", "xport_hot", "home_cold", "grp_drain", "zero_init", "tbl_build", "phase0", "sync_res", "cap_tail")},
        "nols64": {"extra_per_inc": (E_run_nols64 - E_run) / E_inc_open, "claim_frac": nols64_claim, "log2_hi": nols64_l2_hi},
        "zva256": {"extra_per_inc": zva256_extra_tot / E_inc_open, "claim_frac": zva256_claim, "log2_hi": zva256_l2_hi},
        "sw8": {"extra_per_inc": sw_extra_run / E_inc_open, "claim_frac": sw_claim, "log2_hi": sw_l2_hi},
    })
    return out


def main() -> None:
    c = compute_certificate(_HERE)
    E_inc, E_run = c["E_inc_open"], c["E_run"]
    print(f"Exact claim rational : {c['claim_frac'].numerator}/{c['claim_frac'].denominator}")
    print(f"Exact claim decimal  : {fmt_frac_ceil(c['claim_frac'], 15)}")
    print(f"Log2 enclosure       : [{fmt_frac_floor(c['log2_lo'], 18)}, {fmt_frac_ceil(c['log2_hi'], 18)}]")
    print(f"E_run insts log2     : <= {fmt_frac_ceil(c['E_run_insts_l2_hi'], 6)}  (units <= {fmt_frac_ceil(c['E_run_units_l2_hi'], 6)})")
    print(f"E_total insts log2   : <= {fmt_frac_ceil(c['E_total_insts_l2_hi'], 6)}")
    print(f"Prep (p0+bld+zva) l2 : <= {fmt_frac_ceil(c['prep_l2_hi'], 6)}")
    print(f"no-LS64 sensitivity  : {fmt_frac_ceil(c['nols64']['claim_frac'], 15)} (+{fmt_frac_ceil(c['nols64']['extra_per_inc'], 2)} insts/inc)")
    print(f"256B-ZVA sensitivity : {fmt_frac_ceil(c['zva256']['claim_frac'], 15)} (+{fmt_frac_ceil(c['zva256']['extra_per_inc'], 2)} insts/inc)")
    print(f"sw8-13st sensitivity : {fmt_frac_ceil(c['sw8']['claim_frac'], 15)} (+{fmt_frac_ceil(c['sw8']['extra_per_inc'], 2)} insts/inc)")
    print(f"K_gate               : {c['K_gate']}")
    print(f"p_gate (ceil)        : <= {fmt_frac_ceil(c['p_gate'], 15)}")
    print(f"lo_run (floor)       : >= {fmt_frac_floor(c['lo_run'], 15)}")
    for k, v in c["failures"].items():
        print(f"  {k:19s}: <= {fmt_sci_ceil(v, 4)}")
    print(f"Phase-0 mu_oct (lb)  : >= {fmt_frac_floor(c['mu_oct_lb'], 1)} (needed {OCTADS_GLOBAL}, take {P0_TAKE})")
    print(f"mu_g (floor)         : >= {fmt_frac_floor(c['mu_g_full_lb'], 9)}  (mu_ub={fmt_frac_ceil(c['mu_ub'], 6)})")
    print(f"mu_fl_1/2 (floor)    : >= {fmt_frac_floor(c['mu_fl_1'], 6)}/>= {fmt_frac_floor(c['mu_fl_2'], 6)}")
    print(f"leaf parts (ceil)    : fwd={fmt_frac_ceil(c['inst_fwd_per_inc'], 4)}, bwd={fmt_frac_ceil(c['inst_bwd_per_inc'], 4)}, perY={fmt_frac_ceil(c['per_Y_per_inc'], 4)}, seg_init={c['seg_init_wc']}")
    print(f"load_slot_asymp      : <= {fmt_frac_ceil(c['load_slot_asymp'], 6)}  (scales={c['n_probe_scales']})")
    print(f"eta_guard (ceil)     : <= {fmt_frac_ceil(c['eta_guard'], 9)}")
    print(f"E_factor (ceil)      : <= {fmt_frac_ceil(c['E_factor'], 9)}")
    print(f"Leaf hot insts/inc   : <= {fmt_frac_ceil(c['inst_leaf_hot'], 6)}")
    print(f"ES/LOO slack/inc     : <= {fmt_sci_ceil(c['es_slack_per_inc'], 4)}")
    print(f"Eff insts/inc (ceil) : <= {fmt_frac_ceil(c['eff_inst_per_inc'], 6)}")
    for k, v in c["rows"].items():
        print(f"  row {k:12s}: <= {fmt_frac_ceil(v / E_inc, 4):>8s} insts/inc ({fmt_frac_ceil((v * 100) / E_run, 3):>6s}%)")
    lay = c["layout"]
    print(f"G-node RAM bytes     : {lay['g_node_bytes']} (2^{fmt_frac_ceil(lay['g_node_log2_hi'], 6)} B < 2^64 B)")
    print(f"H-node RAM bytes     : {lay['h_node_bytes']} (2^{fmt_frac_ceil(lay['h_node_log2_hi'], 6)} B < 2^64 B)")
    print(f"Cluster RAM bytes    : {lay['cluster_bytes']} (2^{fmt_frac_ceil(lay['cluster_log2_hi'], 6)} B)")
    print(f"RCB-2016 dbl/add WC  : {c['rcb_dbl_wc']} / {c['rcb_add_wc']}")
    print(f"cand_res_wc (exact)  : {c['cand_res_wc']} (1-endpoint={c['res_1endpt_wc']}, verify={c['res_final_verify_wc']})")
    print(f"All-path WC log2     : <= {fmt_frac_ceil(c['wc_l2_hi'], 6)}")


if __name__ == "__main__":
    main()
