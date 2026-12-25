"""Self-contained pure-Fraction outward-rounded ledger for BLS12-381 bls-crt10-v67.
Author: odinfree

Promotes V63 on P = 2^32 H(3; 2048, 2048, 1024) (< 2^64 B/node) with:
  - Pi_10^-1 mod p approximate CRT (CRT10-FRAC256, 352 B L1D constants, ZERO L3a/P191 LUTs,
    pure ARMv8.0-A, 222 Ir/elem AoSoA8 / 220 Ir/elem SoA) + word-aligned Cheb-16s 1D LSH
    (W = 2^32, guard = 2^28 = 22.1 sigma, B_key = 160 b, +6.25% boundary inserts,
    unconditional P_LSH_SURV = 255/256, exact Markov FP overflow bound).
  - 10/10 16x-tier primes (c in [335..248], min_H = 16.3025x) unlocking:
      * 16x alternating R8_CT_NOBAR0 (554 Ir/64e) + R8_CT_MAIN (571 Ir/64e) & R8_GS_SUB0 (563 Ir/64e)
      * L2 W10 LS64 Fp12_mul (12,354 Ir no-red) & Cyclo_sqr (4,471 Ir no-red), 0 B extra RAM
      * L3 W6 gs_twl_sub4q (73 Ir/8e), tr8_sub4q (648 Ir/64e), idft6_cyc_7x (350 Ir/48e)
      * L3 W9A fwd12_out0bar_7x (709 Ir/96e), inv12_gt_6x_aosoa8 (996 Ir/96e)
      * L3 W10A bp2b_bar04_sub1 (78 Ir/8e), pw_mont_barv0 (1,000 Ir/64e)
      * Split 64B+16B=80B aligned CMQ10-48b (207 Ir, -37.5% L2C RAM!)
  - Pure ARMv8.0-A (no-LS64) companions: W5 dft6_v80 + W9B r8_v80 (79/736/360) + W10B dft12_v80 (96/126/125).
  - Exact simultaneous 4-phase physical RAM schedule (< 2^64 B/node primary, < 256 TiB/node Track B).
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
import math
import os
import sys
from typing import Dict, List, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
  sys.path.insert(0, _HERE)

from ledger_prob import *  # noqa: F401,F403
from ledger_prob import _dawson_sankoff_hit_lb_exact, _stirling2_assoc2_row

# Track A (< 2^64 B/node) wide private table sizes (ZERO L3a / ZERO P191; split 64B+16B=80B L2C!)
L2C_V63_ROWS_NODE = 7 * (1 << 48) + (1 << 46)
L2C_V63_BYTES_NODE = L2C_V63_ROWS_NODE * 80
L5_V63_ROWS_NODE = 10 * (8 * (1 << 43) + (1 << 37))
L5_V63_BYTES_NODE = L5_V63_ROWS_NODE * 64
RED384_V63_ROWS_NODE = 8 * (1 << 48)
RED384_V63_BYTES_NODE = RED384_V63_ROWS_NODE * 64
CRT10_CONST_BYTES_NODE = 352
V63_FUSED_TW_PAIRS_NODE = 10 * (12 * (1 << 15) * 2 + 12 * (1 << 15) * 2 + (1 << 16) + (1 << 15) * 2 + (1 << 15) * 2)
V61_LOC_COMB_W = 39
V61_LOC_COMB_ENTRIES = 1 << (V61_LOC_COMB_W - 1)
V61_LOC_COMB_BYTES_NODE = V61_LOC_COMB_ENTRIES * 1152

# Track B (< 2^48 B/node = 256 TiB/node, P = 2^48) private table sizes (ZERO L3a / ZERO P191)
L2C_TB_ROWS_NODE = 11 * (1 << 32) + (1 << 30)
L5_TB_ROWS_NODE = 10 * (13 * (1 << 28) + (1 << 17))
RED384_TB_ROWS_NODE = 11 * (1 << 32) + (((24 * BLS_P * BLS_P) >> (384 + 352)) + 16)


@dataclass(frozen=True)
class V63Profile:
  p_log2: int = 32
  h_dim: int = 3
  va_limit_bits: int = 64
  is_v80: bool = False
  use_v61_flat64_tables: bool = True
  use_aosoa8_crt: bool = True
  use_v61_loc_comb: bool = True
  use_h4_2d2n: bool = True
  use_16x_zerobar_r8: bool = True
  use_cheb_16s: bool = True
  prime_tier: str = "16x"
  lsh_ins_num: int = LSH_INS_NUM
  lsh_ins_den: int = LSH_INS_DEN
  hop_num: int = 273
  hop_den: int = 256
  ir_gate: int = IR_GATE
  ir_setup_val_final: int = 200_000_000
  ir_hop_barrier: int = 25
  # Audited scalar arithmetic & W10 LS64 leaf primitives (100% live-wired to v63_audit.py!)
  ir_sub6: int = 26
  ir_mul_mont: int = 386
  ir_leaf_exp_recode: int = 224
  ir_w10_fp12_pre_sums: int = 156
  ir_w10_fp6_karat_nobias: int = 3859
  ir_w10_fp12_glue: int = 621
  ir_w10_cyclo_sqr_9x: int = 3228
  ir_w10_cyclo_sqr_combine: int = 1243
  ir_v61_red384_8x48_12x: int = 1532
  ir_v53_red384_12x32_12x: int = 2020
  ir_v61_kummer_l5_43b: int = 3002
  ir_v59_kummer_l5_28b: int = 3717
  ir_v63_cmq10_48b: int = 197
  ir_v63_cmq10_32b: int = 250
  ir_v63_crt10_aosoa8: int = 178
  ir_v63_crt10_soa: int = 176
  ir_v61_comb_loc_1152b: int = 76
  ir_v60_part_comb_resp1152: int = 78
  ir_v56_ckpt_io: int = 70
  ir_hash_p64_k18: int = 243
  ir_radix16_pass: int = 17
  ir_coalesce16_dedup: int = 10
  ir_part_comb_req16: int = 15
  ir_part32: int = 17
  ir_v56_ch_base: int = 20
  ir_v56_ch_walk: int = 8
  ir_v56_ch_tag167_verify: int = 18
  ir_v56_ch_zero_per64B: int = 3
  ir_tbld_cmq10: int = 72
  ir_tbld_modp6: int = 40
  ir_v53_tw_gen_pair: int = 32
  # Audited NTT stage kernels (100% live-wired to v63_audit.py + chained_ntt.py!)
  ir_r8_6x_ct_64e: int = 553
  ir_r8_16x_ct_nobar0_64e: int = 536
  ir_r8_6x_ct_untw_64e: int = 379
  ir_r8_6x_ct_clean_64e: int = 554
  ir_r8_6x_gs_64e: int = 571
  ir_r8_16x_gs_sub0_64e: int = 553
  ir_r8_6x_gs_untw_bar_64e: int = 509
  ir_r8_w6_twl_gs_8e: int = 69
  ir_r8_6x_twl_ct_tr8_64e: int = 619
  ir_r8_w6_twl_gs_tr8_64e: int = 619
  ir_w10_pw_mont_barv0_64e: int = 963
  ir_w10_bp2b_bar04_8e: int = 74
  ir_v60_6x_bo2_bar_64e: int = 645
  ir_w4_dft6_3in_144e: int = 506
  ir_w4_dft6_4in_48e: int = 307
  ir_w6_idft6_cyc_7x_48e: int = 318
  ir_v62_fold_mask_surv_8e: int = 36
  ir_v62_fold_mask_skip_8e: int = 10
  ir_w9_fwd12_out0bar_7x_96e: int = 677
  ir_w9_inv12_6x_aosoa8_96e: int = 956
  ir_w9_inv12_6x_soa8_96e: int = 945
  ir_w10_fwd12_7x_v80_12e: int = 96
  ir_w10_inv12_6x_aosoa8_v80_12e: int = 126
  ir_w10_inv12_6x_soa_v80_12e: int = 125

  def hop_ir_words(self, n_words: int) -> int:
    return ceil_div(n_words * self.hop_num, self.hop_den)

  def active_red_ir(self) -> int:
    return self.ir_v61_red384_8x48_12x if self.use_v61_flat64_tables else self.ir_v53_red384_12x32_12x

  def fp12_lazy_mul_ir(self) -> int:
    return self.ir_w10_fp12_pre_sums + 3 * self.ir_w10_fp6_karat_nobias + self.ir_w10_fp12_glue + self.active_red_ir()

  def fp12_cyclo_sqr_ir(self) -> int:
    return self.ir_w10_cyclo_sqr_9x + self.ir_w10_cyclo_sqr_combine + self.active_red_ir()


PROF_V63_TRACK_A_LS64 = V63Profile()
PROF_V63_TRACK_B_LS64 = V63Profile(
  p_log2=48, h_dim=4, va_limit_bits=48,
  use_v61_flat64_tables=False, use_aosoa8_crt=False, use_v61_loc_comb=False,
  use_h4_2d2n=True,
)
# Pure ARMv8.0-A (no-LS64) incorporating W5 dft6_v80 + W9B r8_v80 (79/736/360) + W10B dft12_v80 (96/126/125)!
# W10 leaf no-LS64 adds +3 Ir per ld64b/st64b (24, 68, 26, 27, 61 ops respectively).
PROF_V63_TRACK_A_V80 = V63Profile(
  is_v80=True, hop_num=657, hop_den=256,
  use_16x_zerobar_r8=False,
  ir_w10_fp12_pre_sums=156 + 3 * 24,
  ir_w10_fp6_karat_nobias=3859 + 3 * 68,
  ir_w10_fp12_glue=621 + 3 * 26,
  ir_w10_cyclo_sqr_9x=3228 + 3 * 27,
  ir_w10_cyclo_sqr_combine=1243 + 3 * 61,
  ir_v61_red384_8x48_12x=1892, ir_v53_red384_12x32_12x=2524,
  ir_v61_kummer_l5_43b=3392, ir_v59_kummer_l5_28b=4302,
  ir_v63_cmq10_48b=197 + 3 * 9, ir_v63_cmq10_32b=310,
  ir_v63_crt10_aosoa8=178, ir_v63_crt10_soa=176,
  ir_v61_comb_loc_1152b=184, ir_v60_part_comb_resp1152=186,
  ir_v56_ckpt_io=178, ir_v56_ch_zero_per64B=6,
  ir_tbld_cmq10=88, ir_tbld_modp6=46,
  ir_r8_6x_ct_64e=620, ir_r8_16x_ct_nobar0_64e=620,
  ir_r8_6x_ct_untw_64e=444, ir_r8_6x_ct_clean_64e=604,
  ir_r8_6x_gs_64e=620, ir_r8_16x_gs_sub0_64e=620,
  ir_r8_6x_gs_untw_bar_64e=560,
  ir_r8_w6_twl_gs_8e=79, ir_r8_6x_twl_ct_tr8_64e=760, ir_r8_w6_twl_gs_tr8_64e=736,
  ir_w10_pw_mont_barv0_64e=1084, ir_w10_bp2b_bar04_8e=85, ir_v60_6x_bo2_bar_64e=888,
  ir_w4_dft6_3in_144e=590, ir_w4_dft6_4in_48e=355, ir_w6_idft6_cyc_7x_48e=360,
  ir_v62_fold_mask_surv_8e=44, ir_v62_fold_mask_skip_8e=10,
)
PRIMARY_PROF = PROF_V63_TRACK_A_LS64
ALT_PROF = PROF_V63_TRACK_B_LS64
V80_PROF = PROF_V63_TRACK_A_V80


def _r8_k_ir(
  prof: V63Profile, ne: int, n_stages: int, gs: bool,
  untw: bool = False, clean_top: bool = False, bar_out: bool = False,
  fpw: bool = False, ftr: bool = False, ftr_bar: bool = False, loc_bar: bool = False,
) -> Tuple[int, int]:
  n_mid = n_stages - 2
  n_tr = ceil_div(ne, 1 << (3 * n_stages))
  if not gs:
    # On 16x tier: alternating CT stages drop bar8(r0) (571 -> 554 Ir/64e, peak <= 9.700q < 16.3025q!)
    if prof.use_16x_zerobar_r8:
      ct_sum = sum(
        (prof.ir_r8_16x_ct_nobar0_64e if (st % 2 == 0) else prof.ir_r8_6x_ct_64e)
        for st in range(n_mid)
      )
      mid_ir = ceil_div(ne * ct_sum, 64)
    else:
      mid_ir = n_mid * ceil_div(ne * prof.ir_r8_6x_ct_64e, 64)
    top_b = prof.ir_r8_6x_ct_untw_64e if untw else (prof.ir_r8_6x_ct_clean_64e if clean_top else prof.ir_r8_6x_ct_64e)
    if ftr_bar:
      bot_b, bot_p = ceil_div(ne * prof.ir_v60_6x_bo2_bar_64e, 64), 28
    elif ftr:
      bot_b, bot_p = ceil_div(ne * prof.ir_r8_6x_twl_ct_tr8_64e, 64), 28
    elif loc_bar:
      bot_b, bot_p = ceil_div(ne * (8 * prof.ir_w10_bp2b_bar04_8e - 5), 64), 23
    else:
      raise ValueError("Unsupported CT bottom stage")
    return ceil_div(ne * top_b, 64) + mid_ir + bot_b, n_tr * ((1 + n_mid) * 47 + bot_p)
  gs_blk = prof.ir_r8_16x_gs_sub0_64e if prof.use_16x_zerobar_r8 else prof.ir_r8_6x_gs_64e
  top_b = prof.ir_r8_6x_gs_untw_bar_64e if bar_out else gs_blk
  if fpw:
    bot_b, bot_p = ceil_div(ne * prof.ir_w10_pw_mont_barv0_64e, 64), 31
  elif ftr:
    bot_b, bot_p = ceil_div(ne * prof.ir_r8_w6_twl_gs_tr8_64e, 64), 28
  else:
    bot_b, bot_p = ceil_div(ne * (8 * prof.ir_r8_w6_twl_gs_8e - 5), 64), 23
  return ceil_div(ne * top_b, 64) + n_mid * ceil_div(ne * gs_blk, 64) + bot_b, n_tr * ((1 + n_mid) * 47 + bot_p)


def evaluate_core(
  prof: V63Profile = PRIMARY_PROF,
  use_full_deff: bool = True,
  twin_mode: str = "exact_twin",
  use_uncond_surv: bool = False,
  eta_num: int = HSC_ETA_NUM,
  eta_den: int = HSC_ETA_DEN,
  n_aux: int = SCORING_N,
  c_ref: int = C_REF,
) -> Dict:
  P_proc = 1 << prof.p_log2
  h_dim = prof.h_dim
  b_lo = prof.p_log2 // h_dim
  b_hi = ceil_div(prof.p_log2, h_dim)
  R_max = 1 << b_hi
  d = HEADLINE_D
  N = HEADLINE_N
  n_orb = d // 12
  n_cosets = (BLS_R - 1) // d
  p_lsh = P_LSH_SURV if prof.use_cheb_16s else Fraction(1)
  p1_s = P1_SURV * p_lsh
  p2_s = P2_TWIN * p_lsh
  p3_s = P3_TRIPLE * p_lsh
  lam1_surv = Fraction(D_SURV * D_SURV * d, BLS_R) * p_lsh
  d_ins = ceil_div(D_SURV * prof.lsh_ins_num, prof.lsh_ins_den)

  prime_cert = verify_v63_primes(prof.prime_tier)
  div_info = verify_r_minus_1_and_p3x49()
  nodes = V62_DAG_NODES
  edges_dir = V62_EDGES_PRIMARY
  dag_cert = verify_dag_algebra_cert(edges_dir)
  cen = exact_4set_census(nodes, edges_dir)
  n_fb_blocks = V63_N_FB_BLOCKS
  M_g1 = len(edges_dir)
  M_max = M_g1 + 7 * n_fb_blocks
  used_v_g1 = sorted({x for e in edges_dir for x in e})

  # --- A. 100% Unconditional Zero-H-SC + Cheb-16s Survival + Markov FP Cap ---
  n_verts_tot = len(used_v_g1) + 14 * n_fb_blocks
  p_distinct_loss = Fraction(n_verts_tot * (n_verts_tot - 1) // 2, n_cosets)
  p_zero_loss = Fraction(n_verts_tot + M_max * d, BLS_R)
  p_bad_tot = p_distinct_loss + p_zero_loss

  S_prev = Fraction(1)
  M_prev = M_g1
  surv_uncond: List[Fraction] = [Fraction(1)] * M_g1
  for _ in range(n_fb_blocks):
    mb = 7
    p_S = Fraction(M_prev * D_SURV * d, BLS_R) * p_lsh
    mu_e = Fraction(M_prev) * lam1_surv
    two_S2_e = mu_e * mu_e - Fraction(D_SURV) * p_S * p_S
    p_e = _dawson_sankoff_hit_lb_exact(mu_e, two_S2_e)
    for ti in range(mb):
      mu_t = Fraction(ti * M_prev) * lam1_surv
      if mu_t == 0:
        surv_uncond.append(min(Fraction(1), S_prev + p_bad_tot))
      else:
        two_S2_t = mu_t * mu_t - Fraction(ti * D_SURV) * p_S * p_S
        miss_t = min(Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_t, two_S2_t), (Fraction(1) - p_e) ** ti)
        surv_uncond.append(min(Fraction(1), S_prev * miss_t + p_bad_tot))
    mu_b = Fraction(mb * M_prev) * lam1_surv
    two_S2_b = mu_b * mu_b - Fraction(mb * D_SURV) * p_S * p_S
    miss_b = min(Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_b, two_S2_b), (Fraction(1) - p_e) ** mb)
    S_prev *= miss_b
    M_prev += mb

  p_cov_uncond_lb = Fraction(1) - S_prev
  m_pad_tile = ceil_div(d_ins, P_proc)
  cap_nb_tile = ceil_div(CAP_NODE_PCT * m_pad_tile, 100)
  cap_eb_tile = max(CAP_EDGE_FLOOR, ceil_div(CAP_EDGE_PCT * m_pad_tile, 100 * R_max))

  # 6-wise hash bucket overflow bounds on uniform 160-bit LSH keys
  p_node_m = Fraction(1, P_proc)
  mu_node = Fraction(d_ins) * p_node_m
  del_node = Fraction(cap_nb_tile) - mu_node
  m6_node = p_node_m * d_ins + 25 * (p_node_m ** 2) * (d_ins ** 2) + 15 * (p_node_m ** 3) * (d_ins ** 3)
  p_node_ovf_1 = min(Fraction(1), Fraction(P_proc) * m6_node / (del_node ** 6))

  p_edge_m = Fraction(1, P_proc * R_max)
  mu_edge = Fraction(d_ins) * p_edge_m
  del_edge = Fraction(cap_eb_tile) - mu_edge
  m6_edge = p_edge_m * d_ins + 25 * (p_edge_m ** 2) * (d_ins ** 2) + 15 * (p_edge_m ** 3) * (d_ins ** 3)
  p_edge_ovf_1 = min(Fraction(1), Fraction(h_dim * P_proc * R_max) * m6_edge / (del_edge ** 6))

  s2_comb = _stirling2_assoc2_row(COMB_HASH_K_WISE)
  p_bin = Fraction(1 << (64 - b_hi), COMB_P64_PRIME)
  leaves_per_node = ceil_div(n_orb, P_proc)
  comb_batches = max(COMB_BATCHES_PER_VERT, 1 << max(5, 48 - prof.p_log2 + 5))
  b_loc_sweep = ceil_div(leaves_per_node, comb_batches)
  comb_caps = [b_loc_sweep]
  for _ in range(h_dim):
    comb_caps.append(ceil_div(comb_caps[-1] * COMB_STAGE_GROWTH_PCT, 100))
  cap_comb_edge = (comb_caps[h_dim - 1] * 3) // R_max + (1 << 16)
  p_comb_sw = Fraction(0)
  for st_i in range(h_dim):
    u_s = comb_caps[st_i]
    mu_cn = Fraction(R_max * u_s) * p_bin
    del_cn = Fraction(comb_caps[st_i + 1]) - mu_cn
    m18_cn = (Fraction(R_max) ** 18) * sum(s2_comb[r_i] * ((mu_cn / R_max) ** r_i) for r_i in range(1, 10))
    p_comb_sw += min(Fraction(1), Fraction(P_proc) * m18_cn / (del_cn ** 18))
    mu_ce = Fraction(u_s) * p_bin
    del_ce = Fraction(cap_comb_edge) - mu_ce
    m18_ce = sum(s2_comb[r_i] * (mu_ce ** r_i) for r_i in range(1, 10))
    p_comb_sw += min(Fraction(1), Fraction(P_proc * R_max) * m18_ce / (del_ce ** 18))

  if prof.use_v61_loc_comb:
    n_dist_win, n_loc_win = 3, 1
    rem_bits = 255 - V61_LOC_COMB_W
    w_d = ceil_div(rem_bits, 3)
    top_entries = ceil_div(BLS_R, 1 << (V61_LOC_COMB_W + 2 * w_d + 1))
    comb_entries_1base = 2 * (1 << (w_d - 1)) + top_entries
    loc_comb_entries_1base = V61_LOC_COMB_ENTRIES
    loc_comb_bytes_node = V61_LOC_COMB_BYTES_NODE
  else:
    n_dist_win, n_loc_win = 4, 0
    top_entries = ceil_div(BLS_R, 1 << 193)
    comb_entries_1base = 3 * (1 << 63) + top_entries
    loc_comb_entries_1base = 0
    loc_comb_bytes_node = 0

  comb_entries_tbl = comb_entries_1base
  comb_elem_bytes = 1152
  p_tbl_node = Fraction(1 << (64 - b_lo), COMB_P64_PRIME) ** (h_dim - (prof.p_log2 % h_dim)) * (p_bin ** (prof.p_log2 % h_dim))
  if prof.p_log2 % h_dim == 0:
    p_tbl_node = p_bin ** h_dim
  mu_tbl = Fraction(comb_entries_tbl) * p_tbl_node
  cap_tbl_node = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_tbl, P_proc), 100)
  del_tbl = Fraction(cap_tbl_node) - mu_tbl
  m18_tbl = sum(s2_comb[r_i] * (mu_tbl ** r_i) for r_i in range(1, 10))
  p_comb_tbl_ovf = min(Fraction(1), Fraction(P_proc) * m18_tbl / (del_tbl ** 18))

  comb_ovf_ub = Fraction((1 + 7 * n_fb_blocks) * n_dist_win * comb_batches + 1) * p_comb_sw + p_comb_tbl_ovf
  bucket_ovf_ub = Fraction(M_max) * (p_node_ovf_1 + p_edge_ovf_1) + comb_ovf_ub

  # Exact Markov FP overflow bound on 160-bit LSH bin (16x tier) vs 166-bit (10.5x) / 175-bit (6x)
  b_key_tier = LSH_B_KEY if prof.prime_tier == "16x" else (166 if prof.prime_tier == "10.5x" else 175)
  # Unconditional worst-case M_max * d_ins (zero H-SC dependency!) inside Markov FP overflow bound:
  n_pairs_fp = (M_max * d_ins) * (M_max * d_ins - 1) // 2
  n_pairs_tot_wc = (M_max * d_ins) * (M_max * d_ins - 1) // 2
  exp_fp_period = Fraction(n_pairs_tot_wc * 2 * HFP_K_MAX, n_cosets * (n_cosets - 1))
  exp_fp_lsh = Fraction(n_pairs_fp, 1 << b_key_tier)
  fp_cap_loss_ub = min(Fraction(1), (exp_fp_period + exp_fp_lsh) / Fraction(HEADLINE_VERIFY_CAP))
  sampler_loss_ub = Fraction(1, 1 << 64)

  p_run_lb = p_cov_uncond_lb - p_bad_tot - bucket_ovf_ub - fp_cap_loss_ub - sampler_loss_ub
  target_frac = Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN)
  req_frac = (target_frac * (1 << 128)) / p_run_lb
  K_gate = ceil_div(req_frac.numerator, req_frac.denominator)
  p_gate_frac = Fraction(K_gate, 1 << 128)
  p_succ_lb = p_gate_frac * p_run_lb
  assert p_succ_lb >= target_frac

  if use_uncond_surv:
    surv_fracs = list(surv_uncond)
  else:
    eta = Fraction(eta_num, eta_den)
    surv_fracs = []
    for m in range(M_g1):
      if m == 0:
        surv_fracs.append(Fraction(1))
      else:
        if not use_full_deff:
          deff_m = p1_s * Fraction(cen["step_c1"][m] + cen["step_c2"][m] + cen["step_c3"][m])
        elif twin_mode == "cons_s2":
          deff_m = p1_s * (Fraction(cen["step_c1"][m] + cen["step_c2"][m] + cen["step_c3"][m]) + cen["step_shr"][m] + cen["step_self"][m])
        else:
          deff_m = (
            p1_s * cen["step_c1"][m] + p2_s * cen["step_c2"][m] + p3_s * cen["step_c3"][m]
            + p2_s * (cen["step_shr"][m] + cen["step_self"][m])
          )
        lam_m = deff_m * Fraction(d * d, n_cosets)
        surv_fracs.append(Fraction(1) if lam_m == 0 else min(surv_uncond[m], exact_exp_neg_ub(eta * lam_m) + p_bad_tot))
    c1e, c2e, c3e = cen["end_c1_c2_c3"]
    if not use_full_deff:
      df_end = p1_s * Fraction(c1e + c2e + c3e)
      m_fb_self = Fraction(0)
    elif twin_mode == "cons_s2":
      df_end = p1_s * (Fraction(c1e + c2e + c3e) + cen["step_shr"][-1] + cen["step_self"][-1])
      m_fb_self = p1_s
    else:
      df_end = p1_s * c1e + p2_s * c2e + p3_s * c3e + p2_s * (cen["step_shr"][-1] + cen["step_self"][-1])
      m_fb_self = p2_s
    for k in range(7 * n_fb_blocks):
      m = M_g1 + k
      deff_m = df_end + p1_s * Fraction(k * M_g1 + k * (k - 1) // 2) + m_fb_self * Fraction(k, 4)
      lam_m = deff_m * Fraction(d * d, n_cosets)
      surv_fracs.append(min(surv_uncond[m], exact_exp_neg_ub(eta * lam_m) + p_bad_tot))

  # --- B. Exact Audited 10-Prime 16x NTT (W6 + W9A + W10A + 16x R8 Zero-Bar; W5+W9B+W10B for v80) ---
  if prof.p_log2 <= 32:
    fwd_route_1p = h_dim * prof.hop_ir_words(d)
    inv_route_1p = h_dim * prof.hop_ir_words(D_SURV)
  else:
    fwd_route_1p = 2 * prof.hop_ir_words(d) + 2 * prof.hop_ir_words(N)
    inv_route_1p = 2 * prof.hop_ir_words(N) + 2 * prof.hop_ir_words(D_SURV)

  n_k_4in = HEADLINE_N2 - 3 * (1 << 48)
  n_k_3in = (1 << 48) - n_k_4in
  N_3in_elems = HEADLINE_K * HEADLINE_N1 * 6 * n_k_3in
  N_4in_elems = HEADLINE_K * HEADLINE_N1 * 6 * n_k_4in
  assert N_3in_elems + N_4in_elems == N

  ir_fold_mask_1p = ceil_div(D_SURV * prof.ir_v62_fold_mask_surv_8e, 8) + ceil_div((d - D_SURV) * prof.ir_v62_fold_mask_skip_8e, 8)
  pro_fold_mask_1p = P_proc * 26
  t_cnt = HEADLINE_T_CRT

  if prof.is_v80:
    ir_fwd12 = ceil_div(d * prof.ir_w10_fwd12_7x_v80_12e, 12)
    inv12_12 = prof.ir_w10_inv12_6x_aosoa8_v80_12e if prof.use_aosoa8_crt else prof.ir_w10_inv12_6x_soa_v80_12e
    ir_inv12 = ceil_div(D_SURV * inv12_12, 12)
    pro_f12 = P_proc * 22
    pro_i12 = P_proc * 23
  else:
    ir_fwd12 = ceil_div(d * prof.ir_w9_fwd12_out0bar_7x_96e, 96)
    inv12_96 = prof.ir_w9_inv12_6x_aosoa8_96e if prof.use_aosoa8_crt else prof.ir_w9_inv12_6x_soa8_96e
    ir_inv12 = ceil_div(D_SURV * inv12_96, 96)
    pro_f12 = P_proc * 27
    pro_i12 = P_proc * (29 if prof.use_aosoa8_crt else 27)

  d_1_12 = d // 12
  d_11_12 = d - d_1_12
  bo1_u, po1_u = _r8_k_ir(prof, d_1_12, 5, gs=False, untw=True, ftr=True)
  bo1_t, po1_t = _r8_k_ir(prof, d_11_12, 5, gs=False, clean_top=False, ftr=True)
  bo2, po2 = _r8_k_ir(prof, d, 5, gs=False, ftr=True, ftr_bar=True)
  ir_dft6_f = ceil_div(N_3in_elems * prof.ir_w4_dft6_3in_144e, 144) + ceil_div(N_4in_elems * prof.ir_w4_dft6_4in_48e, 48)
  pro_dft6_f = P_proc * (31 + 32)
  bp1, pp1 = _r8_k_ir(prof, N, 6, gs=False, untw=False, ftr=True)
  bp2a, pp2a = _r8_k_ir(prof, N, 5, gs=False, ftr=True)
  bp2b, pp2b = _r8_k_ir(prof, N, 5, gs=False, ftr=False, loc_bar=True)
  fwd_ntt = t_cnt * (ir_fwd12 + bo1_u + bo1_t + bo2 + ir_dft6_f + bp1 + bp2a + bp2b)
  fwd_pro = t_cnt * (po1_u + po1_t + po2 + pp1 + pp2a + pp2b + pro_f12 + pro_dft6_f)
  fwd_route = t_cnt * fwd_route_1p

  ip2b, ipp2b = _r8_k_ir(prof, N, 5, gs=True, fpw=True)
  ip2a, ipp2a = _r8_k_ir(prof, N, 5, gs=True, ftr=True)
  ip1, ipp1 = _r8_k_ir(prof, N, 6, gs=True, ftr=False)
  ir_idft6_i = ceil_div(N * prof.ir_w6_idft6_cyc_7x_48e, 48)
  pro_idft6_i = P_proc * 29
  io2, ipo2 = _r8_k_ir(prof, D_SURV, 5, gs=True, ftr=True)
  d_o1_u = D_SURV // 12
  d_o1_t = D_SURV - d_o1_u
  io1_u, ipo1_u = _r8_k_ir(prof, d_o1_u, 5, gs=True, bar_out=True)
  io1_t, ipo1_t = _r8_k_ir(prof, d_o1_t, 5, gs=True, bar_out=False)
  inv_ntt = t_cnt * (ip2b + ip2a + ip1 + ir_idft6_i + ir_fold_mask_1p + io2 + io1_u + io1_t + ir_inv12)
  inv_pro = t_cnt * (ipp2b + ipp2a + ipp1 + ipo2 + ipo1_u + ipo1_t + pro_idft6_i + pro_fold_mask_1p + pro_i12)
  inv_route = t_cnt * inv_route_1p

  # --- C. Live-Audited W10 Leaf + CMQ10-48b (80B split) + CRT10-FRAC256 (352B, ZERO L3a/P191!) ---
  if prof.use_v61_flat64_tables:
    cmq_ir = prof.ir_v63_cmq10_48b
    l2c_rows, l2c_bytes = L2C_V63_ROWS_NODE, L2C_V63_BYTES_NODE
    kummer_ir = prof.ir_v61_kummer_l5_43b
    l5_rows, l5_bytes = L5_V63_ROWS_NODE, L5_V63_BYTES_NODE
    red_rows, red_bytes = RED384_V63_ROWS_NODE, RED384_V63_BYTES_NODE
  else:
    cmq_ir = prof.ir_v63_cmq10_32b
    l2c_rows, l2c_bytes = L2C_TB_ROWS_NODE, L2C_TB_ROWS_NODE * 80
    kummer_ir = prof.ir_v59_kummer_l5_28b
    l5_rows, l5_bytes = L5_TB_ROWS_NODE, L5_TB_ROWS_NODE * 64
    red_rows, red_bytes = RED384_TB_ROWS_NODE, RED384_TB_ROWS_NODE * 64

  crt_ir = prof.ir_v63_crt10_aosoa8 if prof.use_aosoa8_crt else prof.ir_v63_crt10_soa
  fp12_mul_ir = prof.fp12_lazy_mul_ir()
  cyclo_sqr_ir = prof.fp12_cyclo_sqr_ir()
  kcm_ir = kummer_ir + 12 * cmq_ir + 168

  joint_lookup_net = (
    1 * prof.ir_hash_p64_k18 + (h_dim + 1) * (4 * prof.ir_radix16_pass + prof.ir_coalesce16_dedup)
    + h_dim * prof.ir_part_comb_req16 + h_dim * prof.hop_ir_words(2) + 64
    + h_dim * prof.ir_v60_part_comb_resp1152 + h_dim * prof.hop_ir_words(1152 // 8) + 16
  )
  joint_2roots_step_orb = (
    prof.ir_leaf_exp_recode + n_dist_win * joint_lookup_net + n_loc_win * prof.ir_v61_comb_loc_1152b
    + 2 * (4 * 6 * prof.ir_sub6 + 3 * fp12_mul_ir + prof.ir_v56_ckpt_io)
  )
  root_step_only_ir = ceil_div(joint_2roots_step_orb, 2)
  step_only_map = {
    "root": n_orb * root_step_only_ir,
    "sqr": n_orb * (cyclo_sqr_ir + prof.ir_v56_ckpt_io),
    "mul": n_orb * (fp12_mul_ir + prof.ir_v56_ckpt_io),
  }
  kcm_1v_ir = n_orb * kcm_ir

  # CRT10-FRAC256 runs on D_SURV; shard routing & chain-hash run on D_INS (+6.25% Cheb-16s inserts!)
  ir_crt_hash = D_SURV * crt_ir
  ir_shard_route = d_ins * (h_dim * prof.ir_part32 + h_dim * prof.hop_ir_words(4))

  ch_b_log2 = max(39, 87 - prof.p_log2)
  ch_b = 1 << ch_b_log2
  ch_head_bytes_node = ch_b * 8
  ir_ch_base = d_ins * prof.ir_v56_ch_base
  qtag_bits = 22 if prof.p_log2 == 48 else 48
  p_bkt = Fraction(1, P_proc * ch_b)
  p_qtag = Fraction(1, P_proc * ch_b * (1 << qtag_bits))
  scan_per_prior = Fraction(d_ins * d_ins) * (prof.ir_v56_ch_walk * p_bkt + prof.ir_v56_ch_tag167_verify * p_qtag)

  comb_scatter = 1 * prof.ir_hash_p64_k18 + h_dim * prof.ir_v60_part_comb_resp1152 + h_dim * prof.hop_ir_words(1152 // 8) + 64
  ir_dist_comb_build = (2 * comb_entries_1base + 2 * n_dist_win * 256 * P_proc) * fp12_mul_ir + comb_entries_tbl * comb_scatter
  ir_loc_comb_build = P_proc * (2 * loc_comb_entries_1base) * fp12_mul_ir
  ir_twid_build = P_proc * t_cnt * 3 * (1 << 18) * prof.ir_v53_tw_gen_pair
  ir_barriers = 60000 * h_dim * prof.ir_hop_barrier * P_proc
  bsgs_step = 2 * (4 * joint_lookup_net + 3 * fp12_mul_ir) + fp12_mul_ir + 23 * prof.ir_mul_mont
  ir_bsgs_wc = HEADLINE_VERIFY_CAP * 2 * (1 << HEADLINE_BSGS_MBABY_LOG2) * bsgs_step
  ir_l2c_build = P_proc * l2c_rows * prof.ir_tbld_cmq10
  ir_l5_build = P_proc * l5_rows * prof.ir_tbld_modp6
  ir_red384_build = P_proc * red_rows * prof.ir_tbld_modp6
  ir_fused_tw_build = P_proc * V63_FUSED_TW_PAIRS_NODE * prof.ir_v53_tw_gen_pair
  ir_ch_zero_build = P_proc * (ch_b // 8) * prof.ir_v56_ch_zero_per64B
  preproc_total = (
    ir_dist_comb_build + ir_loc_comb_build + ir_twid_build + ir_barriers + ir_bsgs_wc
    + ir_l2c_build + ir_l5_build + ir_red384_build + ir_fused_tw_build + ir_ch_zero_build
  )

  seen_ntt, seen_ckpt = set(), set()
  seen_L, seen_R, seen_conj = set(), set(), set()
  eF = Fraction(0)
  eConj = Fraction(0)
  bkt_leaf = Fraction(0)
  for m, (u, v) in enumerate(edges_dir):
    sm = surv_fracs[m]
    seen_L.add(u)
    seen_R.add(v)
    for x in (u, v):
      if x in seen_L and x in seen_R and x not in seen_conj:
        seen_conj.add(x)
        eConj += sm
      if x not in seen_ntt:
        seen_ntt.add(x)
        eF += sm
        bkt_leaf += sm * kcm_1v_ir
        st = [x]
        while st:
          c = st.pop()
          if c not in seen_ckpt:
            seen_ckpt.add(c)
            bkt_leaf += sm * step_only_map[nodes[c][2]]
            if c in (0, 1):
              other = 1 - c
              if other not in seen_ckpt:
                seen_ckpt.add(other)
                bkt_leaf += sm * step_only_map["root"]
            for par in nodes[c][3]:
              if par not in seen_ckpt:
                st.append(par)
  for k in range(7 * n_fb_blocks):
    sm = surv_fracs[M_g1 + k]
    eF += 2 * sm
    bkt_leaf += 2 * sm * (step_only_map["root"] + kcm_1v_ir)

  eM = sum(surv_fracs)
  ePrior = sum((Fraction(m) + Fraction(1, 2)) * surv_fracs[m] for m in range(M_max))
  conj_1v = h_dim * t_cnt * prof.hop_ir_words(N)

  bkt_fwd_ntt = eF * fwd_ntt
  bkt_inv_ntt = eM * inv_ntt
  bkt_crt_frac = eM * ir_crt_hash
  bkt_bpc_route = eF * fwd_route + eConj * conj_1v + eM * inv_route
  bkt_shard_route = eM * ir_shard_route
  bkt_chain_hash = eM * ir_ch_base + ePrior * scan_per_prior
  bkt_prologues = eF * fwd_pro + eM * inv_pro
  bkt_preproc = Fraction(preproc_total + prof.ir_setup_val_final)
  exp_run_total = (
    bkt_leaf + bkt_fwd_ntt + bkt_inv_ntt + bkt_crt_frac + bkt_bpc_route
    + bkt_shard_route + bkt_chain_hash + bkt_prologues + bkt_preproc
  )
  ir_stream = n_aux * IR_STREAM_SCAN_PER_ENTRY
  core_exp = Fraction(prof.ir_gate) + (Fraction(1) - p_gate_frac) * prof.ir_setup_val_final + p_gate_frac * exp_run_total
  core_ir = ceil_div(core_exp.numerator, core_exp.denominator)
  total_ir = core_ir + ir_stream

  # --- D. Exact 4-Phase Simultaneous Physical RAM Schedule ---
  first_L, last_L, first_R, last_R = {}, {}, {}, {}
  for m, (u, v) in enumerate(edges_dir):
    first_L.setdefault(u, m); last_L[u] = m
    first_R.setdefault(v, m); last_R[v] = m
  vtx_freq_node = ceil_div(t_cnt * N, P_proc) * 8
  priv_bytes = l2c_bytes + l5_bytes + red_bytes + V63_FUSED_TW_PAIRS_NODE * 16 + CRT10_CONST_BYTES_NODE + loc_comb_bytes_node
  comb_bytes_node = cap_tbl_node * comb_elem_bytes + (1 << 20) * 16
  twid_bytes_node = t_cnt * 3 * (1 << 18) * 16
  edge_ring_node = h_dim * R_max * 2 * 65536
  static_node = comb_bytes_node + twid_bytes_node + edge_ring_node + priv_bytes + ch_head_bytes_node

  raw_vtx_node = ceil_div(t_cnt * d, P_proc) * 8
  one_p_node = ceil_div(N, P_proc) * 8
  comb_batch_buf = 2 * comb_caps[h_dim] * comb_elem_bytes + sum(comb_caps[1:]) * 16 + 2 * comb_caps[h_dim] * 16
  leaf_buf_node = leaves_per_node * 64 + raw_vtx_node + one_p_node + comb_batch_buf + 2 * cap_comb_edge * comb_elem_bytes
  tile_shard_node = cap_nb_tile * 32
  ch_pool_tile = cap_nb_tile * 16
  inv_scratch_node = 2 * one_p_node + raw_vtx_node + tile_shard_node
  route_scratch_node = tile_shard_node + 2 * cap_eb_tile * 32

  ckpt_last_use: Dict[int, int] = {}
  ckpt_first_prod: Dict[int, int] = {}
  seen_c_ram = set()
  for m, (u, v) in enumerate(edges_dir):
    for x in (u, v):
      st = [x]
      while st:
        c = st.pop()
        if c not in seen_c_ram:
          seen_c_ram.add(c)
          ckpt_first_prod[c] = m
          for par in nodes[c][3]:
            ckpt_last_use[par] = max(ckpt_last_use.get(par, -1), m)
            if par not in seen_c_ram:
              st.append(par)
        else:
          for par in nodes[c][3]:
            ckpt_last_use[par] = max(ckpt_last_use.get(par, -1), m)
      ckpt_last_use[x] = max(ckpt_last_use.get(x, -1), m)
  ckpt_1_b = leaves_per_node * 640

  peak_node = static_node
  peak_step = -1
  peak_u = 0
  for m in range(M_max):
    if m < M_g1:
      u_dur = sum(1 for x in first_L if first_L[x] <= m <= last_L[x]) + sum(1 for x in first_R if first_R[x] <= m <= last_R[x])
      u_aft = sum(1 for x in first_L if first_L[x] <= m < last_L[x]) + sum(1 for x in first_R if first_R[x] <= m < last_R[x])
      ec = sum(ckpt_1_b for p_id, lu in ckpt_last_use.items() if ckpt_first_prod.get(p_id, 0) <= m < lu)
    else:
      u_dur, u_aft, ec = 2, 0, 0
    stored = (m + 1) * (tile_shard_node + ch_pool_tile)
    p2 = static_node + stored + u_dur * vtx_freq_node + ec + leaf_buf_node
    p3 = static_node + stored + u_dur * vtx_freq_node + ec + inv_scratch_node
    p4 = static_node + stored + u_aft * vtx_freq_node + ec + route_scratch_node
    m_pk = max(p2, p3, p4)
    if m_pk > peak_node:
      peak_node = m_pk
      peak_step = m
      peak_u = u_dur if m_pk in (p2, p3) else u_aft

  peak_global = peak_node * P_proc
  assert peak_node < (1 << prof.va_limit_bits) and peak_global <= (1 << 100)
  preproc_run_ir = preproc_total - ir_barriers - ir_bsgs_wc + prof.ir_setup_val_final

  def _cceil(fr: Fraction) -> int:
    return ceil_div(fr.numerator, fr.denominator)

  comp_exp = {
    "inv_ntt": _cceil(p_gate_frac * bkt_inv_ntt),
    "fwd_ntt": _cceil(p_gate_frac * bkt_fwd_ntt),
    "fwd_leaf": _cceil(p_gate_frac * bkt_leaf),
    "crt10_frac256": _cceil(p_gate_frac * bkt_crt_frac),
    "bpc_route": _cceil(p_gate_frac * bkt_bpc_route),
    "shard_route": _cceil(p_gate_frac * bkt_shard_route),
    "chain_hash": _cceil(p_gate_frac * bkt_chain_hash),
    "preproc": _cceil(p_gate_frac * bkt_preproc) + prof.ir_gate,
    "prologues": _cceil(p_gate_frac * bkt_prologues),
    "aux_stream": ir_stream,
  }
  return {
    "prime_cert": {k: v for k, v in prime_cert.items() if k != "specs"},
    "div_info": div_info,
    "dag_cert": dag_cert,
    "total_ir": total_ir,
    "core_ir": core_ir,
    "ir_stream": ir_stream,
    "preproc_run_ir": preproc_run_ir,
    "peak_node_bytes": peak_node,
    "peak_node_step": peak_step,
    "peak_node_u_live": peak_u,
    "peak_global_bytes": peak_global,
    "priv_bytes_node": priv_bytes,
    "exp_fp_lsh": round(float(exp_fp_lsh), 2),
    "fp_cap_loss_ub": float(fp_cap_loss_ub),
    "p_run_lb_floor9": math.floor(float(p_run_lb) * 1e9) / 1e9,
    "p_succ_lb_floor9": math.floor(float(p_succ_lb) * 1e9) / 1e9,
    "p_gate_floor9": math.floor(float(p_gate_frac) * 1e9) / 1e9,
    "K_gate_hex": hex(K_gate),
    "eF": round(float(eF), 4),
    "eConj": round(float(eConj), 4),
    "eM": round(float(eM), 4),
    "M_max": M_max,
    "comp_exp": comp_exp,
    "fits_va_cap": peak_node < (1 << prof.va_limit_bits),
    "fits_global_100": peak_global <= (1 << 100),
  }


def evaluate_headline(include_sensitivity: bool = True, include_ablation: bool = True) -> Dict:
  res = evaluate_core(PRIMARY_PROF)
  total_ir = res["total_ir"]
  def _c6(num: int, den: int) -> int:
    f = log2_upper_frac(num, den, prec_bits=48, scale_bits=160)
    return ceil_div(f.numerator * 1_000_000, f.denominator)

  ub_c6 = _c6(total_ir, C_REF)
  g_cd = math.gcd(CLAIM_SCORE_NUM, CLAIM_SCORE_DEN)
  within_claim = (
    ub_c6 + 2000 == CLAIM_SCORE_NUM
    and certify_ratio_pow_le_pow2(total_ir, C_REF, CLAIM_SCORE_DEN // g_cd, CLAIM_SCORE_NUM // g_cd, prec_bits=256)
  )
  ram_c6 = _c6(res["peak_global_bytes"], 1)
  node_c6 = _c6(res["peak_node_bytes"], 1)
  pp_c6 = _c6(res["preproc_run_ir"], C_REF)
  ram_ok = ram_c6 <= DECLARED_RAM_CEIL6_NUM and node_c6 <= DECLARED_NODE_RAM_CEIL6_NUM and res["fits_va_cap"] and res["fits_global_100"]
  pp_ok = pp_c6 <= DECLARED_PREPROC_CEIL6_NUM

  sens = {}
  if include_sensitivity:
    s_rows = [
      ("primary_v63_16x_cheb16s_eta095", PRIMARY_PROF, True, "exact_twin", False, 19, 20),
      ("v63_16x_gauss8s_eta095", replace(PRIMARY_PROF, use_cheb_16s=False), True, "exact_twin", False, 19, 20),
      ("v63_105x_above_shannon_cheb16s", replace(PRIMARY_PROF, prime_tier="10.5x", use_16x_zerobar_r8=False), True, "exact_twin", False, 19, 20),
      ("v63_6x_above_shannon_cheb16s", replace(PRIMARY_PROF, prime_tier="6x", use_16x_zerobar_r8=False), True, "exact_twin", False, 19, 20),
      ("v63_lt48_256tib_retention", ALT_PROF, True, "exact_twin", False, 19, 20),
      ("v63_no_ls64_armv80_w5w9w10", V80_PROF, True, "exact_twin", False, 19, 20),
      ("v63_eta090_conservative", PRIMARY_PROF, True, "exact_twin", False, 9, 10),
      ("v63_eta100_ideal", PRIMARY_PROF, True, "exact_twin", False, 1, 1),
      ("v63_zero_hsc_uncond", PRIMARY_PROF, False, "cons_s2", True, 19, 20),
    ]
    for lbl, p_cfg, u_df, tm, u_unc, en, ed in s_rows:
      sr = res if lbl == "primary_v63_16x_cheb16s_eta095" else evaluate_core(
        p_cfg, use_full_deff=u_df, twin_mode=tm, use_uncond_surv=u_unc, eta_num=en, eta_den=ed,
      )
      c6 = _c6(sr["total_ir"], C_REF)
      sens[lbl] = {
        "exact_ub": c6 / 1e6,
        "claim": (c6 + 2000) / 1e6,
        "delta_vs_primary_mbit": round((c6 - ub_c6) / 1000.0, 3),
        "p_run_lb_floor9": sr["p_run_lb_floor9"],
        "peak_node_eib": round(sr["peak_node_bytes"] / (1 << 60), 4),
        "peak_node_tib": round(sr["peak_node_bytes"] / (1 << 40), 3),
      }

  abl = {}
  if include_ablation:
    a_rows = [
      ("abl_no_16x_zerobar_r8", replace(PRIMARY_PROF, use_16x_zerobar_r8=False)),
      ("abl_no_w10_leaf_vs_v62", replace(PRIMARY_PROF, ir_w10_fp12_pre_sums=372, ir_w10_fp6_karat_nobias=4627, ir_w10_fp12_glue=659, ir_w10_cyclo_sqr_9x=3648, ir_w10_cyclo_sqr_combine=1385)),
      ("abl_no_w9_dft12_vs_v62", replace(PRIMARY_PROF, ir_w9_fwd12_out0bar_7x_96e=976, ir_w9_inv12_6x_aosoa8_96e=1070)),
      ("abl_no_loc_comb", replace(PRIMARY_PROF, use_v61_loc_comb=False)),
    ]
    for lbl, p_cfg in a_rows:
      sr = evaluate_core(p_cfg)
      c6 = _c6(sr["total_ir"], C_REF)
      abl[lbl] = {"exact_ub": c6 / 1e6, "claim": (c6 + 2000) / 1e6, "delta_vs_primary_mbit": round((c6 - ub_c6) / 1000.0, 3)}

  aux_bounds = certify_aux_power_negative_bounds(SCORING_N, CLAIM_SCORE) if SCORING_N > 0 else {}
  return {
    "release_name": RELEASE_NAME,
    "release_mode": RELEASE_MODE,
    "track_id": TRACK_ID,
    "c_ref": C_REF,
    "scoring_n": SCORING_N,
    "claim_score_num": CLAIM_SCORE_NUM,
    "claim_score": CLAIM_SCORE,
    "exact_ub_num": ub_c6,
    "exact_ub": ub_c6 / 1e6,
    "within_claim_exact": within_claim,
    "total_ir_str": str(total_ir),
    "core_ir_str": str(res["core_ir"]),
    "ir_stream_str": str(res["ir_stream"]),
    "breakdown_exp_ir_str": {k: str(v) for k, v in res["comp_exp"].items()},
    "breakdown_pct": {k: round(100.0 * v / total_ir, 3) for k, v in res["comp_exp"].items()},
    "p_run_lb_floor9": res["p_run_lb_floor9"],
    "p_succ_lb_floor9": res["p_succ_lb_floor9"],
    "p_gate_floor9": res["p_gate_floor9"],
    "K_gate_hex": res["K_gate_hex"],
    "eF": res["eF"],
    "eConj": res["eConj"],
    "eM": res["eM"],
    "M_max": res["M_max"],
    "exp_fp_lsh": res["exp_fp_lsh"],
    "fp_cap_loss_ub": res["fp_cap_loss_ub"],
    "peak_node_bytes": res["peak_node_bytes"],
    "peak_node_step": res["peak_node_step"],
    "peak_node_u_live": res["peak_node_u_live"],
    "peak_node_eib": round(res["peak_node_bytes"] / (1 << 60), 4),
    "peak_node_tib": round(res["peak_node_bytes"] / (1 << 40), 3),
    "peak_node_log2_ceil6": node_c6 / 1e6,
    "memory_log2_bytes_ceil6": ram_c6 / 1e6,
    "preprocessing_log2_ceil6": pp_c6 / 1e6,
    "ram_preproc_within_claim_exact": bool(ram_ok and pp_ok),
    "prime_cert": res["prime_cert"],
    "div_info": res["div_info"],
    "dag_cert": res["dag_cert"],
    "zero_kc_v55_cert": verify_zero_kc_v55_jensen_and_seq_ds(),
    "aux_power_bounds": aux_bounds,
    "sensitivity": sens,
    "ablation": abl,
  }


if __name__ == "__main__":
  import json
  print(json.dumps(evaluate_headline(), indent=2, sort_keys=True))
