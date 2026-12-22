"""Exact pure-Fraction rational certificate for P256-STB-v6 Octad-CAS
(p256-stb-v6-octad-cas: Direct-Home AXI5 CAS fabric N_H=2^89, HB=44, HB_OVF=41,
N_G=2^57 < 2^58 wrap-free H_OVF_CUR invariant, exact 158.643-bit filter via contiguous L0[30:20] (zero bfi)).
Zero floating point in any certified quantity: every probability bound, cost row,
memory bound, log2 enclosure, and sensitivity (no-LS64, 256B-ZVA) is computed
with exact Python fractions.Fraction directly from the 6 .s files.
"""
from __future__ import annotations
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

# Direct-Home AXI5 CAS topology (exact secp256k1-ecdlp #1 7d94a435 90-bit fabric precedent):
#   H-nodes: N_H = 2^89, HB = 44 (2^44 inline 32-B slots = 512 TiB, quarter-zeroed 128 TiB),
#            HB_OVF = 41 (2^41 local 8-B overflow heads = 16 TiB, G_sib = 2^3 = 8 inline slots/head),
#            R2_OVERFLOW at [0xFFFF_0000_0000_0000, 2^64) -> CAP_H = 2^43 - 1 usable 32-B slots (256 TiB) + 1 sink
#   G-nodes: N_G = 2^57 (STRICTLY < 2^58 => 32 * N_G = 2^62 < 2^63, H_OVF_CUR can NEVER wrap 2^64!)
#   Phase-0 subset: N_P0 = 2^73 H-nodes (2^36 x 2^37 sub-grid running unchanged v59 zero-Weil-sum Phase 0)
N_H = 1 << 89
HB = 44
HB_OVF = 41
HH_INLINE_SLOTS = 1 << HB              # 2^44 slots/H-node (512 TiB)
HH_OVF_HEADS = 1 << HB_OVF             # 2^41 heads/H-node (16 TiB, G_sib = 2^3 = 8 inline slots/head)
G_SIB = 1 << (HB - HB_OVF)
N_SLOTS_TOT = N_H * HH_INLINE_SLOTS    # 2^133 global inline slots
N_OVF_HEADS_TOT = N_H * HH_OVF_HEADS   # 2^130 global overflow chains
CAP_H = (1 << 43) - 1                  # 256 TiB R2_OVERFLOW at [0xFFFF_0000_0000_0000, 2^64)
CHAIN_CAP = 47                         # home_ovf_scan_p256 max chain walk (mov x16, #47)

N_G = 1 << 57                          # STRICTLY < 2^58 => 32 * N_G = 2^62 < 2^63 wrap-free!
assert 32 * N_G < (1 << 63)
N_P0 = 1 << 73
H_P0_ROWS = 1 << 36
H_P0_COLS = 1 << 37
assert H_P0_ROWS * H_P0_COLS == N_P0
N_TOT = N_H + N_G

# P256-STB-v5 Dual-Octad cohort & shared T-bank parameters (globally optimal N_POOLS=256, K_COH=256):
K_COH = 256                            # 256 G-nodes per cohort
N_COH = N_G // K_COH                   # 2^50 cohorts
N_POOLS = 256                          # 256 disjoint X-pools
COHS_PER_POOL = N_COH // N_POOLS       # 2^44 cohorts/pool
OCTADS_PER_G = 2
P_X_OCT = 4
M_X_OCT = 2 * P_X_OCT                  # 8 X-points/octad
M_X = OCTADS_PER_G * M_X_OCT           # 16 X-points/G-node -> 32 leaves/Y/G-node
PAIRS_GLOBAL = N_POOLS * K_COH         # 65,536 distinct octad-pairs
OCTADS_GLOBAL = PAIRS_GLOBAL * OCTADS_PER_G  # 131,072 distinct octads
X_GLOBAL = PAIRS_GLOBAL * M_X          # 1,048,576 distinct X-points

# Shared Read-Only T-Bank Dimensions (sharded across N_H = 2^89 H-nodes -> ~3.984 TiB/H-node!):
Q_TOOM3_V0_ROWS = 1 << 96              # v0 = a (96b)
Q_TOOM3_V1_ROWS = 1 << 98              # v1 = a + b + c (98b)
Q_TOOM3_V2_ROWS = 1 << 98              # v2 = (a - b + c) mod 2^98 (signed 2's comp, 98b)
Q_TOOM3_V3_ROWS = 1 << 98              # v3 = 2*(v1 + c) - a = a + 2b + 4c (98b)
Q_TOOM3_V4_ROWS = 8 * (1 << 64)        # v4 = c_ext = (x15[2:0] || x11), conservative full 3-bit passive slice (5*2^64 used)
Q_TOOM3_ROWS_PER_X = Q_TOOM3_V0_ROWS + Q_TOOM3_V1_ROWS + Q_TOOM3_V2_ROWS + Q_TOOM3_V3_ROWS + Q_TOOM3_V4_ROWS
Q_TOOM3_REANCHOR_STRIDE = 1 << 20      # Re-anchor 256b fixed-point E_tor every 2^20 rows (< 2^-24 ULP!)
K8_N_BANKS = 18                        # 18 banks x 100b = 1,800 >= 1,792b (t^1..t^7)
K8_BANK_ROWS = 1 << 100
NEWTON_86_BANKS_PER_PAIR = 36
NEWTON_86_ROWS = 1 << 86

# Exact 158.643-bit Direct-Home CAS bit partition (verified in bwd_k6_v4_r3_cas + home_ovf_scan_p256):
#   h_id = (L2[63:14] (50b), L1[19:14] (6b), L0[63:31] (33b)) = 89 bits -> N_H = 2^89 H-nodes
#   bkt  = L1[63:20] (44b)                                    = 44 bits -> 2^44 HH_INLINE slots/H-node
#   q    = L0 directly (zero bfi!):
#          L0[30:20] = 11b contiguous Stage-1 tag (checked via single tst x11, #0x7FF00000)
#          L0[19:0]  = 20b guard (Stage-2 window [-20,+20] = 41/2^20 => 14.643b)
#   Total Stage-1 exact filter = 89 + 44 + 11 = 144 bits; Stage-1+2 = 158.643 bits!
ERR0_LO, ERR0_HI = -9, 9
BAD0_RESIDUES = ERR0_HI - ERR0_LO      # 18 forbidden residues mod 2^20
ERR1_LO, ERR1_HI = -9, 9
BAD1_RESIDUES = ERR1_HI - ERR1_LO      # 18 forbidden residues mod 2^14
ERR2_LO, ERR2_HI = -9, 9
BAD2_RESIDUES = ERR2_HI - ERR2_LO      # 18 forbidden residues mod 2^14
GUARD0_BITS = 20
GUARD1_BITS = 14
GUARD2_BITS = 14
H_L2_BITS = 50                         # L2[63:14] (14b guard below)
H_L0_BITS = 33                         # L0[63:31]
L0_TAG_BITS = 11                       # L0[30:20] (contiguous 11b Stage-1 tag)
H_L1_BITS = 6                          # L1[19:14] (14b guard below)
assert H_L2_BITS + GUARD2_BITS == 64
assert HB + H_L1_BITS + GUARD1_BITS == 64
assert H_L0_BITS + L0_TAG_BITS + GUARD0_BITS == 64
assert H_L2_BITS + H_L1_BITS + H_L0_BITS == 89
assert H_L2_BITS + H_L1_BITS + H_L0_BITS + HB + L0_TAG_BITS == 144
KEY0_BITS = 192 - GUARD0_BITS

# Unchecked 3-bank efold carry-drop bound per leaf (Lemma V):
UNCHECKED_EFOLD_CARRIES_PER_LEAF = 45

# Schedule parameters (126 <= 127 payload bits in (w2|1, w3): 57b g_id + 43b seg + 26b u; L_LAG = 0!):
G_GRP = 93_000
B_Y = 65_536
L_SEG = 1 << 26
assert L_SEG % B_Y == 0
BATCHES_PER_SEG = L_SEG // B_Y         # 1,024 batches/seg
SEGS_PER_GRP = 38_400_000              # G_GRP * SEGS_PER_GRP = 3.5712e12 < 2^43 (exact same S_MAX!)
assert G_GRP * SEGS_PER_GRP < (1 << 43)
L_LAG = 0                              # Direct AXI5 CAS + dsb sy before barrier => ZERO mesh drain lag!
Y_PER_GRP = SEGS_PER_GRP * L_SEG
Y_TOT_FULL = G_GRP * Y_PER_GRP
LEAVES_PER_G_FULL = Y_TOT_FULL * 2 * M_X
S_MAX = N_G * LEAVES_PER_G_FULL        # 1.105e39 leaves (exact same S_MAX as v59!)
C_SEG_TOT = N_COH * G_GRP * SEGS_PER_GRP
L_SEG_LEAVES = K_COH * L_SEG * 2 * M_X
M_COH_LEAVES = K_COH * 2 * M_X

CAND_CAP = 1 << 34                     # 2 TiB CAND_BUF/H-node
REQ_CAP_NODE = 1 << 53                 # 1.000 EiB REQ_BUF on G-node (G_RAM = 1.002 EiB << 16 EiB!)
BLK_RECS = 512
T_REJ = 16

# Phase-0 4-collision Equal-Sum Octad mining on N_P0 = 2^73 H-node subset (unchanged v59 proof!)
P0_BATCH = 2048
P0_CHAINS_PER_H = 4864 * P0_BATCH
P0_CHAIN_LEN = 1 << 20
P0_PTS_PER_H = P0_CHAINS_PER_H * P0_CHAIN_LEN
P0_PTS_TOT = N_P0 * P0_PTS_PER_H
P0_M_SIDE = P0_PTS_TOT // 2
P0_LOW_BITS = 118
P0_K_BLOCKS = 128
P0_RECV_CAP = 1 << 48                  # 16 PiB PHASE0_BUF on ONLY the N_P0 = 2^73 Phase-0 H-node subset!
P0_SID_SLACK = 1 << 19
P0_RECV_SLACK = 1 << 18
P0_TAKE = OCTADS_GLOBAL + P0_SID_SLACK
P0_SID_FILTER_WC = 1 << 66


def total_stb_bytes() -> int:
    q_b = X_GLOBAL * Q_TOOM3_ROWS_PER_X * 64
    k_b = (PAIRS_GLOBAL * (K8_N_BANKS * K8_BANK_ROWS + NEWTON_86_BANKS_PER_PAIR * NEWTON_86_ROWS) + 3 * NEWTON_86_ROWS) * 64
    return q_b + k_b


def fixed_layouts() -> Dict[str, object]:
    """Certify strictly disjoint < 2^64 B flat virtual memory maps for BOTH G-nodes and H-nodes.
    R2_OVERFLOW occupies [0xFFFF_0000_0000_0000, 2^64) = 256 TiB (CAP_H = 2^43 - 1 usable 32-B slots + 1 sink),
    so bit 63 == 1 on every valid address and bit 63 == 0 on wrap past 2^64 (caught by tbz #63, L_v4_cas_sink!).
    """
    stb_tot = total_stb_bytes()
    stb_per_h = ((stb_tot + N_H - 1) // N_H + 63) // 64 * 64
    seed_segs_per_g = G_GRP * SEGS_PER_GRP
    g_regions = [
        ("REQ_BUF",      0x0000_0000_0000_0000, REQ_CAP_NODE * 128),        # 1.000 EiB
        ("SEED_ARCHIVE", 0x2000_0000_0000_0000, seed_segs_per_g * 128),     # 554 TiB
        ("YVIEW_WIN",    0x3000_0000_0000_0000, B_Y * 1024),                 # 64 MiB
        ("SCRATCH_CODE", 0xFFC0_0000_0000_0000, 1 << 28),
        ("H_ACT_AP",     0xFFC9_0000_0000_0000, 0x2000),
        ("PORT_MMIO",    0xFFC9_1000_0000_0000, 0x1000),
        ("HW_FIFOS",     0xFFC9_1000_0000_1000, 107_008),
    ]
    r2_base = (1 << 64) - (CAP_H + 1) * 32
    assert r2_base == 0xFFFF_0000_0000_0000
    h_regions = [
        ("HH_INLINE",    0x0000_0000_0000_0000, HH_INLINE_SLOTS * 32),      # 512 TiB
        ("HH_OVF",       0x0100_0000_0000_0000, HH_OVF_HEADS * 8),          # 2 TiB
        ("NX_OVF",       0x0200_0000_0000_0000, (CAP_H + 1) * 8),           # 64 TiB
        ("CAND_BUF",     0x0300_0000_0000_0000, CAND_CAP * 128),            # 8 TiB
        ("STB_SHARD",    0x0400_0000_0000_0000, stb_per_h),                 # ~0.18 TiB (22x smaller than v4!)
        ("H_OVF_CUR",    0x0600_0000_0000_0000, 4096),                      # 4 KiB
        ("PHASE0_BUF",   0x1000_0000_0000_0000, P0_RECV_CAP * 64),          # 16 PiB (backed ONLY on N_P0 = 2^73 subset!)
        ("SCRATCH_CODE", 0xFFC0_0000_0000_0000, 1 << 28),
        ("PORT_MMIO",    0xFFC9_1000_0000_0000, 0x1000),
        ("HW_FIFOS",     0xFFC9_1000_0000_1000, 107_008),
        ("R2_OVERFLOW",  r2_base,               (CAP_H + 1) * 32),          # 256 TiB top-of-VA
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
    h_p0_bytes = _check(h_regions)
    h_bytes = h_p0_bytes - P0_RECV_CAP * 64  # Standard H-node (does not back PHASE0_BUF)
    cluster_bytes = (N_H - N_P0) * h_bytes + N_P0 * h_p0_bytes + N_G * g_bytes
    _, g_l2_hi = log2_enclosure(F(g_bytes))
    _, h_l2_hi = log2_enclosure(F(h_bytes))
    _, h_p0_l2_hi = log2_enclosure(F(h_p0_bytes))
    clus_l2_lo, clus_l2_hi = log2_enclosure(F(cluster_bytes))
    return {
        "g_regions": [(nm, hex(st), sz) for nm, st, sz in g_regions],
        "h_regions": [(nm, hex(st), sz) for nm, st, sz in h_regions],
        "stb_total_bytes": stb_tot,
        "stb_per_h_bytes": stb_per_h,
        "r2_base": hex(r2_base),
        "g_node_bytes": g_bytes, "g_node_log2_hi": g_l2_hi,
        "h_node_bytes": h_bytes, "h_node_log2_hi": h_l2_hi,
        "h_p0_node_bytes": h_p0_bytes, "h_p0_node_log2_hi": h_p0_l2_hi,
        "per_node_bytes": max(g_bytes, h_p0_bytes), "per_node_log2_hi": max(g_l2_hi, h_p0_l2_hi),
        "cluster_bytes": cluster_bytes, "cluster_log2_lo": clus_l2_lo, "cluster_log2_hi": clus_l2_hi,
        "fits_in_64bit": True,
    }


def compute_certificate(base_dir: str) -> Dict[str, object]:
    cnt = parse_kernel_counts(base_dir, B_Y, P0_BATCH)
    lay = fixed_layouts()
    assert G_GRP * SEGS_PER_GRP < (1 << 43) and L_SEG <= (1 << 26)

    # 1. Exact Unconditional Zero-Weil-Sum Phase-0 4-Collision Equal-Sum Octad Bound on N_P0 = 2^73 subset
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
    eps0 = F(1, 1 << 20)
    eta0 = F(1, 1 << 40)
    delta_p0_f0 = (
        F(4) / (eta0 * eps0 * eps0 * F((R - 1) * q_p, P))
        + F(4 * K_p0) / (eta0 * eps0 * eps0 * F((R - 1) * q_blk, P))
        + F(4 * K_p0) / (eps0 * eps0 * F((R - 1) * W_blk, P))
    )
    q_u_lb = (F(1) - eps0) * F((R - 1) * q_p, P * R)
    q_u_ub = (F(1) + eps0) * F((R - 1) * (q_p + 1), P * R)
    q_tu_lb = (F(1) - eps0) * F((R - 1) * q_blk, P * R)
    q_tu_ub = (F(1) + eps0) * F((R - 1) * (q_blk + 1), P * R)
    q_good_ub = F(B_low) * (q_u_ub ** 2)
    q_bin_abs = F(2 * (q_p + 1), R)

    # Exact closed-form rational Holder weight w(s) = (m / q_p)^3:
    # sum_{s in S} w(s)^(4/3) = (2 / q_p^4) * sum_{m=1}^{q_p} m^4 = (q_p+1)(2*q_p+1)(3*q_p^2+3*q_p-1) / (15 * q_p^3)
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
    p_A_ext_ub = exp_neg_upper(F(2 * (C_side - 4)) * x_c_lb, 40, 10**30)
    p_A_ext_ub_m1 = exp_neg_upper(F(2 * (C_side - 5)) * x_c_lb, 40, 10**30)
    p_AB_lb = (
        p_A_ext_lb
        - F(32 * (P0_CHAIN_LEN - 1)) * r_pair_adj * q_u_ub
        - F(16 * (P0_CHAIN_LEN - 1) * P0_M_SIDE, R) * r_pair_adj
        - F(64 * (P0_CHAIN_LEN - 1) ** 2, R) * (r_pair_adj ** 2)
        - F(2 * P0_M_SIDE * P0_M_SIDE, R)
    )
    mu_oct_lb = F(n_tau) * sum_p4_lb * p_AB_lb
    mu_oct_ub = cfs(mu_raw_ub * p_A_ext_ub, 10**12)
    mu_oct_ub_m1 = cfs(mu_raw_ub * p_A_ext_ub_m1, 10**12)

    p0_chain_share_ub = F(32 * P0_CHAIN_LEN, P0_M_SIDE) * (r_pair_adj ** 8) * (mu_all_raw_ub ** 2)
    lam_p0_ub = F(P0_M_SIDE) * q_u_ub
    E_D2_sum = F(8) * mu_oct_ub + p0_chain_share_ub
    E_CA2_sum = (
        F(8) * lam_p0_ub * mu_oct_ub_m1
        + F(32 * P0_CHAIN_LEN, P0_M_SIDE) * (lam_p0_ub ** 2) * r_pair_adj * (mu_raw_ub + (r_pair_adj ** 8) * (mu_raw_ub ** 2))
    )
    E_CB2_sum = (
        F(4 * P0_M_SIDE * P0_M_SIDE, R) * mu_raw_ub
        + F(8 * C_side * P0_CHAIN_LEN * P0_CHAIN_LEN * P0_M_SIDE * P0_M_SIDE, R * R) * r_pair_adj * (mu_raw_ub + (r_pair_adj ** 8) * (mu_raw_ub ** 2))
        + F(16 * P0_M_SIDE ** 3, R * R) * (r_pair_adj ** 9) * (mu_raw_ub ** 2)
        + F(256 * P0_M_SIDE * P0_CHAIN_LEN * P0_CHAIN_LEN, R) * (r_pair_adj ** 8) * (mu_raw_ub ** 2)
    )
    var_oct_ub = E_D2_sum + F(2) * E_CA2_sum + F(2) * E_CB2_sum
    p0_target = P0_TAKE + P0_RECV_SLACK + 2
    assert mu_oct_lb > p0_target
    delta_p0_count = delta_p0_f0 + var_oct_ub / ((mu_oct_lb - F(p0_target)) ** 2)

    q_p0_node_ub = F(2 * ((1 << (256 - 73)) + (1 << (P0_LOW_BITS - 73))), R)
    p0_node_mean = F(P0_PTS_TOT) * q_p0_node_ub
    p0_node_var = p0_node_mean + F(2 * C_side * P0_CHAIN_LEN * (P0_CHAIN_LEN - 1)) * r_pair_adj * (q_p0_node_ub ** 2)
    assert F(P0_RECV_CAP - 8 * P0_CHAIN_LEN) > p0_node_mean
    E_p0_ovf_A = mu_raw_ub * (F(8) * p0_node_var / ((F(P0_RECV_CAP - 8 * P0_CHAIN_LEN) - p0_node_mean) ** 2))
    q_B_node_ub = F(4 * ((q_p + 1 + N_P0 - 1) // N_P0), R)
    p0_B_mean = F(P0_M_SIDE * P0_M_SIDE) * q_B_node_ub
    assert F(P0_RECV_CAP - 8 * P0_CHAIN_LEN) > p0_B_mean
    lam_abs_ub = F(P0_M_SIDE) * q_bin_abs
    p0_B_var = F(2) * p0_B_mean + F(2 * P0_CHAIN_LEN, C_side) * r_pair_adj * (p0_B_mean ** 2) + F(2) * lam_abs_ub * p0_B_mean + F(2 * P0_CHAIN_LEN, C_side) * (lam_abs_ub ** 2) * r_pair_adj * (F(2) * (p0_B_mean ** 2) + p0_B_mean)
    E_p0_ovf_B = mu_raw_ub * (p0_B_var / ((F(P0_RECV_CAP - 8 * P0_CHAIN_LEN) - p0_B_mean) ** 2))
    delta_p0_recv_loss = (E_p0_ovf_A + E_p0_ovf_B) / F(P0_RECV_SLACK)

    # Stage B deterministically enforces 8 distinct chain IDs (4 distinct L0 + 4 distinct L1 chains)
    # on every emitted octad -> delta_p0_samechain_oct == 0 identically (zero 3-wise chain assumption)!
    delta_p0_samechain_oct = F(0)
    oct_1pt_fixed = F(P0_M_SIDE ** 8, 24) * q_bin_abs * F(8, R ** 4)
    oct_deg4_2pt = F(P0_M_SIDE ** 8, 24) * q_bin_abs * F(16, R ** 4)
    oct_deg10_2pt = F(P0_M_SIDE ** 8, 24) * q_bin_abs * F(40, R ** 4)
    E_sidon_bad_full = (
        F(8 * (8 ** 4)) * (mu_all_raw_ub ** 3) * oct_1pt_fixed
        + F(4 * (8 ** 3) + 8 * 3 * 28 * 64) * (mu_all_raw_ub ** 2) * oct_1pt_fixed
        + (F(2 * 64 + 4 * 2 * 28 * 8 + 8 * 2 * 56 * 8) * oct_1pt_fixed + F(8 * 28 * 28) * oct_deg4_2pt) * mu_all_raw_ub
        + F(4 * 56 + 8 * 70) * oct_deg4_2pt
        + F(4 * 3 * (8 ** 3)) * (mu_all_raw_ub ** 2) * oct_1pt_fixed
        + F(4 * 3 * 56 * 8) * mu_all_raw_ub * oct_1pt_fixed
        + F(4 * 3 * 56) * oct_deg10_2pt
    )
    delta_p0_sidon = delta_p0_samechain_oct + p0_chain_share_ub + F(4) * E_sidon_bad_full / F(P0_SID_SLACK)
    mu_pair_ub = cfs(F(P0_M_SIDE * P0_M_SIDE) * F(q_p + 1, P - 1), 10**12)
    p_rej_r_once = F(R256 - R + 1, R256)
    p_rej_p_once = F(EPS + 1, R256)
    delta_p0_rej = F(3 * N_P0 * P0_CHAINS_PER_H) * (p_rej_r_once ** T_REJ) + F(2) * (p_rej_p_once ** T_REJ)
    delta_phase0 = delta_p0_count + delta_p0_recv_loss + delta_p0_sidon + delta_p0_rej

    # 2. Exact Centered 5-Bank Guard Envelope + Unchecked-Efold Defect Bound + 158.643b CAS Filter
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
    delta_wlt_leaf = F(UNCHECKED_EFOLD_CARRIES_PER_LEAF * EPS, P - 1)
    delta_wlt_pair = F(2) * delta_wlt_leaf
    E_good_lb = R - E_bad_ub
    eta_guard = F(E_bad_ub, R) + delta_wlt_pair
    E_good_cond_lb = E_good_lb - 8

    # Carry-invariant preimage widths for CAS (N_H=2^89, HB=44, HB_OVF=41, 144b S1 + 14.643b S2):
    L2_SUB_UB = (1 << GUARD2_BITS) + BAD2_RESIDUES
    L1_SUB_UB = (1 << GUARD1_BITS) + BAD1_RESIDUES
    L1_HNODE_UB = (1 << HB) * L1_SUB_UB                                  # 44b bkt free, 6b h_id fixed
    L1_OVF_UB = G_SIB * L1_SUB_UB                                        # G_SIB=2^3 bkts/head, 6b h_id fixed
    w_L0_hnode = (((1 << (L0_TAG_BITS + GUARD0_BITS)) + BAD0_RESIDUES) * P + (1 << 192) - 1) // (1 << 192) + 4
    w_node_exp = L2_SUB_UB * L1_HNODE_UB * w_L0_hnode                    # preimage of 1 H-node (88b)
    w_slot_exp = L2_SUB_UB * L1_SUB_UB * w_L0_hnode                      # preimage of 1 HH_INLINE slot (132b)
    w_ovfhead_exp = L2_SUB_UB * L1_OVF_UB * w_L0_hnode                   # preimage of 1 HH_OVF head (129b)

    # Two-sided pair-thickened preimages for 144b Stage-1 and 158.643b Stage-1+2 matches:
    L2_PAIR_UB = (1 << GUARD2_BITS) + 2 * BAD2_RESIDUES + 1
    L1_PAIR_UB = (1 << GUARD1_BITS) + 2 * BAD1_RESIDUES + 1
    w_bot_g0_pair = (82 * P + (1 << 192) - 1) // (1 << 192) + 4
    w_174_pair = (((1 << GUARD0_BITS) + 2 * BAD0_RESIDUES + 1) * P + (1 << 192) - 1) // (1 << 192) + 4
    w_cand_pair = L2_PAIR_UB * L1_PAIR_UB * w_bot_g0_pair                # 158.643-bit false-candidate pair!
    w_s1_pair = L2_PAIR_UB * L1_PAIR_UB * w_174_pair                     # 144-bit Stage-1 match pair!
    L2_2M_UB = 2 * (1 << GUARD2_BITS) + BAD2_RESIDUES
    L1_2M_UB = 2 * (1 << GUARD1_BITS) + BAD1_RESIDUES
    w_bot_g0_2m = (161 * P + (1 << 192) - 1) // (1 << 192) + 4
    w_cand_2m = L2_2M_UB * L1_2M_UB * w_bot_g0_2m

    _d2_same = 4 * L2_SUB_UB + 5
    _d1_same = 4 * L1_SUB_UB + 5
    _d0_cand = 206 * width_192_ub
    _d0_s1 = (2 * ((1 << GUARD0_BITS) + 2 * BAD0_RESIDUES + 1) + 1) * width_192_ub
    q_diff_cand = F(4 * _d2_same * _d1_same * _d0_cand + 2, R - 1)
    q_diff_s1 = F(4 * _d2_same * _d1_same * _d0_s1 + 2, R - 1)
    q_key_det = F(2 * w_cand_pair, R)
    q_s1_det = F(2 * w_s1_pair, R)
    q_key_2m = F(2 * w_cand_2m, R)
    q_node_det = F(2 * w_node_exp, R)
    q_slot_det = F(2 * w_slot_exp, R)
    q_ovfhead_det = F(2 * w_ovfhead_exp, R)

    # 3. Cross-Pool + Strictly-Ordered Same-Pool Chen-Stein Survival (Lemma L2, N_POOLS=256, L_LAG=0!)
    p_pair_lb = F(2 * E_good_cond_lb, R * R) * F(R - 3, R - 1) * (F(1) - delta_wlt_pair)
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
    # L_LAG = 0 (Direct AXI5 CAS + dsb sy before barrier => ZERO mesh drain lag!)
    ps_eff_int = ps_int[:G_GRP]
    p_no_coll_full = F(ps_int[G_GRP], _SC)
    Gamma_tot = Gamma_unit * G_GRP * G_GRP
    mu_g_full_lb = F(Gamma_tot) * p_pair_lb
    mu_ub = F(Gamma_tot) * p_pair_ub
    sum_ps = F(sum(ps_eff_int), _SC)
    sum_ps_mid = F(sum(ps_eff_int[:-1]), _SC)
    ps_eff_last = F(ps_eff_int[G_GRP - 1], _SC)
    E_factor = sum_ps / F(G_GRP)
    E_inc_open = F(S_MAX, 2) * E_factor

    # 4. Exact Direct-Home CAS Capacity & Chain-Cap Tail Bounds (R2_OVERFLOW CAP_H, CHAIN_CAP=47, CAND_CAP, REQ_CAP)
    # (a) R2_OVERFLOW overflow on target H-node (CAP_H = 2^43 - 1 vs expected total arrivals <= S_MAX * q_node_det ~ 2^41.7!):
    #     Even bounding ALL leaves hitting the target H-node (not just overflows, 18x conservative!):
    #     mu_h_full = S_MAX * q_node_det ~ 2^41.7 << CAP_H = 2^43 - 1 (even stronger: actual overflows are only ~0.055 * mu_h_full ~ 2^37.5!).
    #     Use exact 2nd-moment Chebyshev on ALL arrivals to H-node h* (conservative upper bound on overflows):
    eps_hash = F(1, 1 << 20)
    mu_h_f = F((R - 1) * w_node_exp, P)
    p_hvy_hnode = F(2) / (eps_hash * eps_hash * mu_h_f)
    q_h_eff = (F(1) + eps_hash) * F(w_node_exp, P)
    mu_h_all = F(S_MAX) * q_h_eff
    assert mu_h_all < F(CAP_H)  # Even ALL leaves hitting H-node < CAP_H (before 18x inline CAS filter!)
    v_h_ratio = F(w_node_exp, P)
    var_h_all = mu_h_all + F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1)) * (F(2, R - 1) * v_h_ratio + v_h_ratio * v_h_ratio)
    pass_h = F(N_H * 2 * w_node_exp, E_good_cond_lb)
    gap_cap_h = F(CAP_H - 2 * L_SEG_LEAVES) - mu_h_all
    assert gap_cap_h > 0
    delta_r2_ovf_fixed = pass_h * (p_hvy_hnode + var_h_all / (gap_cap_h * gap_cap_h))

    # (b) HH_OVF chain length >= CHAIN_CAP = 47 on target head (N_OVF_HEADS_TOT = 2^126; mean ALL leaves per head ~ 2^3.7,
    #     actual overflows per head ~ 2^3.7 * 0.2 < 2.6 << 47!):
    #     Bound ALL leaves hitting the target HH_OVF head >= CHAIN_CAP via exact Chernoff/Chebyshev (zero heuristic!):
    mu_head_f = F((R - 1) * w_ovfhead_exp, P)
    p_hvy_head = F(2) / (eps_hash * eps_hash * mu_head_f)
    q_head_eff = (F(1) + eps_hash) * F(w_ovfhead_exp, P)
    mu_head_all = F(S_MAX) * q_head_eff
    assert mu_head_all < F(CHAIN_CAP - 2)
    v_head_ratio = F(w_ovfhead_exp, P)
    sum_seg_pairs_head = F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * (F(2, R - 1) * v_head_ratio + v_head_ratio * v_head_ratio)
    rho_ch = cfs(mu_head_all / F(CHAIN_CAP - 2), 10**12)
    assert rho_ch < 1
    alpha_ch = cfs(rho_ch * exp_pos_upper(F(1) - rho_ch, 18), 10**9)
    p_bern_ch, base_c, rem_c = F(1), alpha_ch, CHAIN_CAP - 2
    while rem_c > 0:
        if rem_c & 1:
            p_bern_ch = cfs(p_bern_ch * base_c, 10**30)
        rem_c >>= 1
        if rem_c > 0:
            base_c = cfs(base_c * base_c, 10**30)
    pass_head = F(N_OVF_HEADS_TOT * 2 * w_ovfhead_exp, E_good_cond_lb)
    p_win_head = F(2 * (M_COH_LEAVES - 1)) * F(4 * (4 * L2_SUB_UB + 5) * (4 * L1_OVF_UB + 5) * (2 * ((1 << (L0_TAG_BITS + GUARD0_BITS)) + 2 * BAD0_RESIDUES + 1) + 1) * width_192_ub + 2, R - 1) + F(2 * L_SEG_LEAVES) * q_ovfhead_det * r_adj
    delta_chain_fixed = p_win_head + pass_head * (p_hvy_head + sum_seg_pairs_head + p_bern_ch)

    # (c) CAND_BUF overflow (CAND_CAP = 2^28) & REQ_BUF overflow (REQ_CAP_NODE = 2^53)
    #     Use exact 2nd-moment Chebyshev Var(X) / (K - E[X])^2 (cross-segment mu^2 cancels in Var(X) = E[X^2] - mu^2!).
    R_DET_CAND = 2 * M_COH_LEAVES * M_COH_LEAVES
    K_c = CAND_CAP - 1 - R_DET_CAND
    assert K_c > 0
    K_c4, K_c2 = K_c // 4, K_c - 2 * (K_c // 4)
    r_6 = F(2, R - 6)
    E_cand_own = F(2 * L_SEG_LEAVES * S_MAX) * q_key_2m + F(2 * L_SEG_LEAVES * L_SEG_LEAVES) * (q_diff_cand + r_6)
    Var_cand_own = E_cand_own + F(2 * L_SEG_LEAVES * S_MAX * L_SEG_LEAVES) * (q_key_2m ** 2) * r_adj + F(2 * L_SEG_LEAVES * L_SEG_LEAVES) * (q_diff_cand + r_6)
    assert F(K_c4) > E_cand_own
    E_cand_ss = F(C_SEG_TOT * L_SEG * M_COH_LEAVES * (M_COH_LEAVES - 1), 2) * q_node_det * q_diff_cand + F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * q_node_det * q_key_det * r_adj
    E_cand_x_mean = F(S_MAX * S_MAX, 2) * q_node_det * q_key_det
    assert F(K_c2) > E_cand_x_mean
    Var_cand_x = (
        E_cand_x_mean
        + F(S_MAX**3 * M_COH_LEAVES) * q_node_det * (q_key_2m ** 2)
        + F(S_MAX**3 * L_SEG_LEAVES) * q_node_det * (q_key_det ** 2) * r_adj
        + F(S_MAX * S_MAX * M_COH_LEAVES * M_COH_LEAVES, 2) * q_node_det * q_key_det
        + F(S_MAX * S_MAX * M_COH_LEAVES * L_SEG_LEAVES) * q_node_det * (q_key_2m ** 2) * r_adj
        + F(S_MAX * S_MAX * L_SEG_LEAVES * L_SEG_LEAVES) * q_node_det * (q_key_det ** 2) * (r_adj ** 2)
    )
    delta_cand_fixed = Var_cand_own / ((F(K_c4) - E_cand_own) ** 2) + pass_h * (E_cand_ss / F(K_c4) + Var_cand_x / ((F(K_c2) - E_cand_x_mean) ** 2))

    L_SEG_NODE = L_SEG * 2 * M_X
    R_DET_REQ = 8 * M_X * M_COH_LEAVES
    K_r = REQ_CAP_NODE - 1 - R_DET_REQ
    K_r4, K_r2 = K_r // 4, K_r - 2 * (K_r // 4)
    E_req_own = F(2 * L_SEG_NODE * S_MAX + 2 * LEAVES_PER_G_FULL * L_SEG_LEAVES) * q_key_2m + F(4 * L_SEG_NODE * L_SEG_LEAVES) * (q_diff_cand + r_6)
    E_req_ss = F(LEAVES_PER_G_FULL * M_COH_LEAVES) * q_diff_cand + F(LEAVES_PER_G_FULL * L_SEG_LEAVES) * q_key_det * r_adj
    E_req_x_mean = F(LEAVES_PER_G_FULL * S_MAX) * q_key_det
    assert F(K_r2) > E_req_x_mean
    Var_req_x = (
        E_req_x_mean
        + F((LEAVES_PER_G_FULL * S_MAX * S_MAX + (LEAVES_PER_G_FULL ** 2) * S_MAX) * M_COH_LEAVES) * (q_key_2m ** 2)
        + F(LEAVES_PER_G_FULL * L_SEG_NODE * S_MAX * S_MAX + 3 * (LEAVES_PER_G_FULL ** 2) * S_MAX * L_SEG_LEAVES, 1) * (q_key_det ** 2) * r_adj
        + F(2 * LEAVES_PER_G_FULL * S_MAX * M_COH_LEAVES * M_COH_LEAVES) * q_key_det
        + F(4 * LEAVES_PER_G_FULL * S_MAX * M_COH_LEAVES * L_SEG_LEAVES) * (q_key_2m ** 2) * r_adj
        + F(4 * LEAVES_PER_G_FULL * S_MAX * L_SEG_LEAVES * L_SEG_LEAVES) * (q_key_det ** 2) * (r_adj ** 2)
    )
    delta_req_fixed = F(2) * (E_req_own / F(K_r4) + E_req_ss / F(K_r4) + Var_req_x / ((F(K_r2) - E_req_x_mean) ** 2))
    delta_res_blk_coll = F(2) * F(2 * M_X - 1) * q_diff_cand
    delta_cap_fixed = delta_r2_ovf_fixed + delta_chain_fixed + delta_cand_fixed + delta_req_fixed + delta_res_blk_coll
    delta_cap_tot = mu_ub * delta_cap_fixed

    n_batches_tot = N_G * (Y_TOT_FULL // B_Y)
    delta_rej_main = F(3) * (p_rej_p_once ** T_REJ) + F(3 * C_SEG_TOT) * (p_rej_r_once ** T_REJ) + F(n_batches_tot) * (p_rej_p_once ** T_REJ)
    delta_zero_batch = F(2 * S_MAX, R)
    delta_fail_det = cfs(delta_phase0 + delta_cap_tot + delta_rej_main + delta_zero_batch + delta_bad_f, 10**24)
    delta_tot = p_no_coll_full + delta_fail_det
    lo_run = F(1) - delta_tot
    assert lo_run > F(999, 1000), f"lo_run={float(lo_run)}"

    R128 = 1 << 128
    need_num = SUCCESS_TARGET.numerator * R128 * lo_run.denominator
    need_den = SUCCESS_TARGET.denominator * lo_run.numerator
    K_gate = (need_num + need_den - 1) // need_den
    p_gate = F(K_gate, R128)
    assert p_gate * lo_run >= SUCCESS_TARGET and F(K_gate - 1, R128) * lo_run < SUCCESS_TARGET

    # 5. Exact Zero-Heuristic Branch Expectations for P256-STB-v5 Dual-Octad CAS
    p_red_cold = F(3 * EPS, P - 1)
    p_ptwise_half = F(1, 2) + F(16 * EPS, R)
    fwd_pair_exp = F(cnt["fk_hot"]) + 4 * (2 * p_red_cold)
    bwd_oct_exp = F(cnt["bv_hot"]) + 4 * (2 * p_red_cold + 2 * p_ptwise_half)
    inst_fwd_per_inc = (fwd_pair_exp + F(cnt["fk_pro_epi"], B_Y)) / M_X
    inst_bwd_per_inc = (bwd_oct_exp + F(cnt["bv_pro_epi"], B_Y)) / M_X_OCT

    rcb_dbl_wc = 3 * cnt["gfp_sqr_wc"] + 10 * cnt["gfp_mul_wc"] + 18 * cnt["fe_add_ct_wc"] + 10 * cnt["fe_sub_ct_wc"] + 167
    rcb_add_wc = 14 * cnt["gfp_mul_wc"] + 20 * cnt["fe_add_ct_wc"] + 15 * cnt["fe_sub_ct_wc"] + 160
    k_by = B_Y.bit_length() - 1
    seg_tree_wc = k_by * cnt["ychain_const_wc"] + (B_Y - 1) * (cnt["ychain_per_lane_wc"] + 16) + k_by * 32
    seg_init_wc = (
        3 * 256 * (rcb_dbl_wc + rcb_add_wc) + rcb_add_wc + 2_000 + k_by * rcb_dbl_wc
        + cnt["gfp_inv_wc"] + (5 * (k_by + 2)) * cnt["gfp_mul_wc"] + 5_000 + seg_tree_wc + 6 * B_Y + 32
    )
    # Direct G -> B -> YVIEW cohort delivery (0 ypipe hops; leader computes real yprep_stb_v5_p256 + ychain + seg_init):
    leader_per_Y = F((BATCHES_PER_SEG - 1) * cnt["ychain_batch_wc"], L_SEG) + F(cnt["yprep_v5_wc"]) + F(seg_init_wc, L_SEG)
    per_Y_per_inc = F(2 * cnt["gfp_inv_wc"] + cnt["byd_pro_epi"] + 256, B_Y * M_X) + leader_per_Y / (K_COH * M_X)
    inst_leaf_hot = inst_fwd_per_inc + inst_bwd_per_inc + per_Y_per_inc

    # 6. Exact CAS Overflow, home_ovf_scan_p256, Zero-Init, Real 3-Kernel T_BUILD_ALL, Phase 0, R1-R4
    # Exact affine-concentrated slot & head collision probabilities (same f(x)=M*x+A concentration as v59 q_L_eff!):
    # Adding the rare heavy-slot event p_hvy_slot <= 2 / (eps_hash^2 * mu_slot_f) < 2^-83 directly into q_slot_eff:
    mu_slot_f = F((R - 1) * w_slot_exp, P)
    p_hvy_slot = F(2) / (eps_hash * eps_hash * mu_slot_f)
    q_slot_eff = (F(1) + eps_hash) * F(w_slot_exp, P) + p_hvy_slot * q_slot_det
    q_ovfhead_eff = (F(1) + eps_hash) * F(w_ovfhead_exp, P) + p_hvy_head * q_ovfhead_det
    L_GRP_LEAVES = S_MAX // G_GRP
    sum_g1_ps = F(sum((g + 1) * ps_eff_int[g] for g in range(G_GRP)), _SC)
    sum_g2_ps = F(sum((g + 1) * (g + 1) * ps_eff_int[g] for g in range(G_GRP)), _SC)
    sum_g3_ps = F(sum((g + 1) ** 3 * ps_eff_int[g] for g in range(G_GRP)), _SC)
    E_ovf_leaves_tot = (
        sum_g1_ps * F(L_GRP_LEAVES * L_GRP_LEAVES) * q_slot_eff
        + sum_ps * F(L_GRP_LEAVES * L_SEG_LEAVES) * q_slot_eff * r_adj
    )
    # Expected chain link traversals in home_ovf_scan_p256:
    E_chain_steps_tot = (
        sum_g2_ps * F(L_GRP_LEAVES ** 3) * (q_slot_eff ** 2)
        + sum_g3_ps * F(L_GRP_LEAVES ** 4) * (q_slot_eff ** 2) * q_ovfhead_eff
        + sum_g1_ps * F(L_GRP_LEAVES * L_GRP_LEAVES * L_SEG_LEAVES) * (q_slot_eff ** 2) * r_adj
        + sum_g2_ps * F((L_GRP_LEAVES ** 3) * L_SEG_LEAVES) * (q_slot_eff ** 2) * q_ovfhead_eff * r_adj
    )
    # Exact 144-bit S1 & 158.643-bit S2 match counts:
    E_s1_tot = F(S_MAX) * F(M_COH_LEAVES - 1) * q_diff_s1 + sum_g1_ps * F(L_GRP_LEAVES * L_GRP_LEAVES) * q_s1_det + sum_ps * F(L_GRP_LEAVES * L_SEG_LEAVES) * q_s1_det * r_adj
    E_cands_tot = mu_ub + F(S_MAX) * F(M_COH_LEAVES - 1) * q_diff_cand + sum_g1_ps * F(L_GRP_LEAVES * L_GRP_LEAVES) * q_key_det + sum_ps * F(L_GRP_LEAVES * L_SEG_LEAVES) * q_key_det * r_adj
    E_s1_tot += E_cands_tot

    row_leaf_hot = E_inc_open * inst_leaf_hot
    # G-side CAS overflow handler (L_v5_hh_common = 11 insns/overflowing leaf, ZERO remote SWP!)
    row_cas_ovf_g = E_ovf_leaves_tot * cnt["hh_ovf_g_insns"]
    # H-side home_ovf_scan_p256 (called once per H-node per group + per overflowing leaf + chain steps + S2/CAND):
    row_home_scan = (
        E_ovf_leaves_tot * cnt["hos_rec_base"]
        + E_chain_steps_tot * cnt["hos_link_step"]
        + E_s1_tot * max(cnt["hos_s2_extra"], cnt["hos_cloop_s2_extra"])
        + E_cands_tot * max(cnt["hos_cand_extra"], cnt["hos_cloop_cand_extra"])
        + sum_ps * F(N_H * cnt["hos_pro_epi"])
    )

    # Quarter-zeroed HH_INLINE (128 TiB = 1/4 of 512 TiB; only word 0 w2 of each 32-B slot needs zeroing, packed into 256-slot stripes)
    # + full-zeroed HH_OVF (2 TiB) via 2048-B DC ZVA (514 insns per 512 KiB):
    zva_inl_bytes = HH_INLINE_SLOTS * 8     # 128 TiB quarter-zeroed sentinel word-0 stripes
    zva_ovf_bytes = HH_OVF_HEADS * 8        # 2 TiB full-zeroed overflow heads
    assert zva_inl_bytes % 524288 == 0 and zva_ovf_bytes % 524288 == 0
    zva_per_h = ((zva_inl_bytes + zva_ovf_bytes) // 524288) * cnt["zva_loop_2048"] + 256
    zva_per_g = 64 * cnt["zva_loop_2048"] + 256
    row_zero_init = F(N_H * zva_per_h + N_G * zva_per_g)
    zva256_extra_tot = F(N_H * (7 * ((zva_inl_bytes + zva_ovf_bytes) // 524288) * cnt["zva_loop_2048"]) + N_G * (7 * 64 * cnt["zva_loop_2048"]))

    # Exact T_BUILD_ALL from ALL 5 real assembled tbld_* kernels!
    q_rows_tot = X_GLOBAL * Q_TOOM3_ROWS_PER_X
    q_reanchors = (q_rows_tot + Q_TOOM3_REANCHOR_STRIDE - 1) // Q_TOOM3_REANCHOR_STRIDE
    bld_q = F(q_rows_tot * cnt["tqt_row_wc"] + q_reanchors * (cnt["tqt_pro_epi"] + 600))
    bld_k = (
        F(PAIRS_GLOBAL * (K8_N_BANKS * K8_BANK_ROWS + NEWTON_86_BANKS_PER_PAIR * NEWTON_86_ROWS)) * cnt["tsk_row_wc"]
        + F(3 * NEWTON_86_ROWS) * cnt["tsm_64_row"]
    )
    bld_setup = F(N_H * 64)
    row_tbl_build = bld_q + bld_k + bld_setup

    hop1_sched_per_blk = cnt["txc_wrap"] + cnt["rx_col_disp_wc"] + 2 * cnt["wfe_iter_wc"]
    hop2_sched_per_blk = cnt["txr_wrap"] + cnt["rx_row_disp_wc"] + 2 * cnt["wfe_iter_wc"]
    p0_xport_per_rec = F(2 * cnt["btx_512"] + cnt["r1_512_hot"] + hop1_sched_per_blk + hop2_sched_per_blk, BLK_RECS // 2)
    p0_per_pt_insns = F(cnt["ychain_p0_wc"] * (P0_CHAIN_LEN - 1), P0_BATCH * P0_CHAIN_LEN) + p0_xport_per_rec + 500
    p0_chain_init_exact = 2 * 256 * (rcb_dbl_wc + rcb_add_wc) + 5_000
    end_grp_drain_p0 = H_P0_COLS * (cnt["rx_col_disp_wc"] + cnt["dr1_var_wc"] + cnt["dtxr_wrap"] + cnt["dtx_var_wc"] + cnt["rx_row_disp_wc"] + cnt["dhb_var_hot_wc"] + 4 * cnt["wfe_iter_wc"])
    row_phase0 = (
        F(N_P0 * P0_CHAINS_PER_H * p0_chain_init_exact)
        + F(P0_PTS_TOT) * p0_per_pt_insns
        + mu_pair_ub * (p0_xport_per_rec + 500)
        + F(N_P0 * (2 * end_grp_drain_p0 + 2 * cnt["bar_grp_per_node"] + (1 << 32)))
        + F(P0_SID_FILTER_WC)
    )

    res_seed_rcb_wc = 2_000 + 3 * 256 * (rcb_dbl_wc + rcb_add_wc) + rcb_add_wc + cnt["gfp_inv_wc"] + 50 * cnt["gfp_mul_wc"] + M_X * cnt["fe_sub_ct_wc"] + 5_000
    res_step_scan_wc = (
        2 * cnt["gfp_inv_wc"] + 3 * (M_X - 1) * cnt["gfp_mul_wc"]
        + M_X * (7 * cnt["fe_sub_ct_wc"] + 4 * cnt["gfp_mul_wc"] + 2 * cnt["gfp_sqr_wc"]
                 + 2 * cnt["fe_add_ct_wc"] + 2 * cnt["yprep_frac_wc"] + 256)
    )
    res_1endpt_wc = res_seed_rcb_wc + res_step_scan_wc
    res_final_verify_wc = cnt["res_net_per_cand_wc"] + 2 * (50_000 + 256 * (rcb_dbl_wc + rcb_add_wc) + 5_000)
    cand_res_wc = 2 * res_1endpt_wc + res_final_verify_wc
    # Per-group lightweight CAS barrier across N_G G-nodes + N_H H-nodes (binary tree, 44+44 depth -> bar_tree_pass_wc per node!)
    C_SEG_GRP = N_COH * SEGS_PER_GRP
    seed_dist_per_seg = cnt["seed_send_wc"] + (K_COH - 1) * cnt["seed_recv_wc"]
    seed_dist_ls64_per_seg = cnt["seed_send_ls64"] + (K_COH - 1) * cnt["seed_recv_ls64"]
    seed_dist_open = sum_ps * F(C_SEG_GRP * seed_dist_per_seg)
    seed_dist_wc = F(C_SEG_TOT * seed_dist_per_seg)
    # 1 lightweight barrier pass per group on active nodes (bar_tree_pass_wc ~ 220 insns/node -> 2^88 * 220 * 22k / E_inc ~ 0.01/inc!)
    bar_cas_grp_node = 2 * cnt["bar_tree_pass_wc"]
    extract_tot_wc = F(2 * N_TOT * cnt["extract_pass_wc"])
    row_sync_res = sum_ps * F(N_TOT * bar_cas_grp_node) + E_cands_tot * cand_res_wc + seed_dist_open + extract_tot_wc

    # All-path worst-case opened work W_opened_wc for row_cap_tail
    inst_leaf_wc = (
        (F(cnt["fk_wc"]) + F(cnt["fk_pro_epi"], B_Y)) / M_X
        + (F(cnt["bv_wc"]) + F(cnt["bv_pro_epi"], B_Y)) / M_X_OCT
        + per_Y_per_inc
    )
    wc_inst_per_inc = inst_leaf_wc + 2 * (cnt["hh_ovf_sink_wc"] + cnt["hos_rec_wc"])
    W_opened_wc = (
        F(S_MAX, 2) * wc_inst_per_inc
        + F(N_TOT * G_GRP * bar_cas_grp_node)
        + F(N_H * G_GRP * cnt["hos_pro_epi"])
        + row_zero_init + row_tbl_build + row_phase0
        + F(P0_M_SIDE) * (p0_xport_per_rec + 500) + F(N_P0 * P0_RECV_CAP * 500)
        + F(min(N_H * CAND_CAP, (CHAIN_CAP + 1) * S_MAX)) * cand_res_wc
        + seed_dist_wc + extract_tot_wc
    )
    row_cap_tail = delta_fail_det * W_opened_wc

    E_run = cfs(
        row_leaf_hot + row_cas_ovf_g + row_home_scan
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

    # 7. Exact Pure-Fraction Sensitivities: no-LS64 (+3/LS64 op), 256B-ZVA
    hot_ls64_ops_per_inc = F(cnt["fk_ls64_ops"], M_X) + F(cnt["bv_ls64_ops"], M_X_OCT)
    nols64_per_inc = F(cnt["fk_ls64_extra"], M_X) + F(cnt["bv_ls64_extra"], M_X_OCT)
    stb_64b_rows = q_rows_tot + PAIRS_GLOBAL * (K8_N_BANKS * K8_BANK_ROWS + NEWTON_86_BANKS_PER_PAIR * NEWTON_86_ROWS) + 3 * NEWTON_86_ROWS
    nols64_bld = F(stb_64b_rows * 3, 1)
    nols64_sync = sum_ps * F(C_SEG_GRP * seed_dist_ls64_per_seg) + F(2 * N_TOT * cnt["extract_ls64_wc"])
    nols64_p0 = (F(P0_PTS_TOT) + mu_pair_ub) * (F(2 * cnt["btx_512_ls64"] + cnt["r1_512_ls64"] + cnt["r1_flush_stub_ls64"], BLK_RECS // 2) + 48) + F(1 << 64)
    nols64_wc = F(S_MAX, 2) * nols64_per_inc + nols64_bld + nols64_p0 + F(C_SEG_TOT * seed_dist_ls64_per_seg) + F(2 * N_TOT * cnt["extract_ls64_wc"])
    E_run_nols64 = cfs(E_run + E_inc_open * nols64_per_inc + nols64_bld + nols64_sync + nols64_p0 + E_cands_tot * cnt["res_net_per_cand_ls64"] + delta_fail_det * nols64_wc, 10**24)
    _, nols64_l2_hi = log2_enclosure(cfs((F(GATE_WC_INSTS) + p_gate * E_run_nols64) / C_UNIT, 10**24))
    nols64_claim = cfs(nols64_l2_hi, 10**15)

    E_run_zva256 = cfs(E_run + (F(1) + delta_fail_det) * zva256_extra_tot, 10**24)
    _, zva256_l2_hi = log2_enclosure(cfs((F(GATE_WC_INSTS) + p_gate * E_run_zva256) / C_UNIT, 10**24))
    zva256_claim = cfs(zva256_l2_hi, 10**15)

    lam_inline_open = F(2) * E_inc_open / F(N_SLOTS_TOT)
    ovf_frac_open = E_ovf_leaves_tot / (F(2) * E_inc_open)

    _L = locals()
    fkeys = (
        "p_no_coll_full", "delta_phase0", "delta_p0_f0", "delta_p0_count",
        "delta_p0_samechain_oct", "p0_chain_share_ub", "delta_p0_recv_loss", "delta_p0_sidon",
        "delta_r2_ovf_fixed", "delta_chain_fixed", "delta_cand_fixed", "delta_req_fixed",
        "delta_res_blk_coll", "delta_cap_tot", "delta_rej_main", "delta_zero_batch",
        "delta_bad_f", "delta_wlt_pair", "delta_fail_det",
    )
    tkeys = (
        "claim_frac", "log2_lo", "log2_hi", "E_total_insts", "E_total_units", "E_run",
        "K_gate", "p_gate", "lo_run", "eta_guard", "mu_ub", "E_factor", "E_inc_open",
        "lam_inline_open", "ovf_frac_open", "inst_fwd_per_inc", "inst_bwd_per_inc",
        "per_Y_per_inc", "seg_init_wc", "cand_res_wc", "res_1endpt_wc", "res_final_verify_wc",
        "inst_leaf_hot", "mu_oct_lb", "rcb_dbl_wc", "rcb_add_wc", "hot_ls64_ops_per_inc",
    )
    out = {k: _L[k] for k in tkeys}
    out.update({
        "counts": cnt, "layout": lay, "E_total_insts_l2_hi": e_tot_insts_l2_hi,
        "E_run_insts_l2_hi": e_run_insts_l2_hi, "E_run_units_l2_hi": e_run_units_l2_hi,
        "prep_l2_hi": prep_l2_hi, "wc_l2_hi": wc_l2_hi, "mu_g_full_lb": mu_g_full_lb,
        "eff_inst_per_inc": E_run / E_inc_open,
        "failures": {k: _L[k] for k in fkeys},
        "rows": {k: _L["row_" + k] for k in ("leaf_hot", "cas_ovf_g", "home_scan", "zero_init", "tbl_build", "phase0", "sync_res", "cap_tail")},
        "nols64": {"extra_per_inc": nols64_per_inc, "claim_frac": nols64_claim, "log2_hi": nols64_l2_hi},
        "zva256": {"extra_per_inc": zva256_extra_tot / E_inc_open, "claim_frac": zva256_claim, "log2_hi": zva256_l2_hi},
    })
    return out


def main() -> None:
    c = compute_certificate(_HERE)
    E_inc, E_run = c["E_inc_open"], c["E_run"]
    print(f"Exact claim rational : {c['claim_frac'].numerator}/{c['claim_frac'].denominator}")
    print(f"Exact claim decimal  : {fmt_frac_ceil(c['claim_frac'], 15)}")
    print(f"Log2 enclosure       : [{fmt_frac_floor(c['log2_lo'], 18)}, {fmt_frac_ceil(c['log2_hi'], 18)}]")
    print(f"E_run insts log2     : <= {fmt_frac_ceil(c['E_run_insts_l2_hi'], 6)}  (units <= {fmt_frac_ceil(c['E_run_units_l2_hi'], 6)})")
    print(f"no-LS64 sensitivity  : {fmt_frac_ceil(c['nols64']['claim_frac'], 15)} (+{fmt_frac_ceil(c['nols64']['extra_per_inc'], 2)} insts/inc)")
    print(f"256B-ZVA sensitivity : {fmt_frac_ceil(c['zva256']['claim_frac'], 15)} (+{fmt_frac_ceil(c['zva256']['extra_per_inc'], 2)} insts/inc)")
    print(f"K_gate               : {c['K_gate']}")
    print(f"p_gate / lo_run      : <= {fmt_frac_ceil(c['p_gate'], 15)} / >= {fmt_frac_floor(c['lo_run'], 15)}")
    print(f"lam_inline / ovf_fr  : <= {fmt_frac_ceil(c['lam_inline_open'], 6)} / <= {fmt_frac_ceil(c['ovf_frac_open'], 6)}")
    print(f"leaf parts (ceil)    : fwd={fmt_frac_ceil(c['inst_fwd_per_inc'], 4)}, bwd={fmt_frac_ceil(c['inst_bwd_per_inc'], 4)}, perY={fmt_frac_ceil(c['per_Y_per_inc'], 4)}, hot_LS64={fmt_frac_ceil(c['hot_ls64_ops_per_inc'], 4)}")
    print(f"Eff insts/inc (ceil) : <= {fmt_frac_ceil(c['eff_inst_per_inc'], 6)}")
    for k, v in c["rows"].items():
        print(f"  row {k:12s}: <= {fmt_frac_ceil(v / E_inc, 4):>8s} insts/inc ({fmt_frac_ceil((v * 100) / E_run, 3):>6s}%)")
    lay = c["layout"]
    print(f"G-node RAM bytes     : {lay['g_node_bytes']} (2^{fmt_frac_ceil(lay['g_node_log2_hi'], 6)} B < 2^64 B)")
    print(f"H-node RAM bytes     : {lay['h_node_bytes']} (2^{fmt_frac_ceil(lay['h_node_log2_hi'], 6)} B < 2^64 B)")
    print(f"Cluster RAM bytes    : {lay['cluster_bytes']} (2^{fmt_frac_ceil(lay['cluster_log2_hi'], 6)} B)")


if __name__ == "__main__":
    main()
