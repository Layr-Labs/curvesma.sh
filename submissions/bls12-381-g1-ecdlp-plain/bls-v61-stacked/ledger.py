"""Analytical scalar ARMv8.7-A (+ls64) & pure ARMv8.0-A expected-work ledger, exact 4-phase
per-node RAM schedule (< 2^48 B/node: 5.625 TiB L2c 12x32b, 2.031 TiB L5 28b Kummer_SD,
4.302 TiB L3a_v61 zero-bias signed, 2.781 TiB P191_TBL64 [0 B on ABL_NO_V61_CRT_FAST], 4.000 TiB
chain_hash, 640 B/orb lazy checkpoints, <= 206.0 TiB/node peak), and full 16-row Track B + Track A +
Ablation + L2_CS + no-LS64 + Zero-H-SC sensitivity matrix for BLS12-381 bls-v61-stacked."""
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
L3A_V61_MAX_AMP_NUM = 240
L3A_V61_MAX_AMP_DEN = 100
L3A_V60_BIAS = 4 << 60
L3A_V60_MAX_AMP_NUM = L3A_V61_MAX_AMP_NUM
L3A_V60_MAX_AMP_DEN = L3A_V61_MAX_AMP_DEN
def compute_l3a_v61_rows(specs: List[Tuple[int, int, int]]) -> int:
  tot = 0
  for _, q, _ in specs:
    max_amp = (L3A_V61_MAX_AMP_NUM * q) // L3A_V61_MAX_AMP_DEN
    hi_min = (-max_amp) >> 31
    hi_max = max_amp >> 31
    tot += (1 << 31) + (hi_max - hi_min + 1)
  return tot
compute_l3a_v60_rows = compute_l3a_v61_rows
L2C_ROWS_NODE = 11 * (1 << 32) + (1 << 30)
L2C_BYTES_NODE = L2C_ROWS_NODE * 128
L3A_V61_ROWS_NODE = compute_l3a_v61_rows(CRT14_PRIME_SPECS)
L3A_V61_BYTES_NODE = L3A_V61_ROWS_NODE * 64
L5_N_CONSTS = 10
L5_ROWS_PER_CONST = 13 * (1 << 28) + (BLS_P >> 364) + 1
L5_ROWS_NODE = L5_N_CONSTS * L5_ROWS_PER_CONST
L5_BYTES_NODE = L5_ROWS_NODE * 64
RED384_TOP_ROWS = ((24 * BLS_P * BLS_P) >> (384 + 352)) + 16
RED384_BANK_ROWS = [1 << 32] * 11 + [RED384_TOP_ROWS]
RED384_TOTAL_ROWS = sum(RED384_BANK_ROWS)
RED384_BYTES_NODE = RED384_TOTAL_ROWS * 64
V61_FUSED_TW_PAIRS_NODE = HEADLINE_T_CRT * (
  12 * (1 << 15) * 2 + 12 * (1 << 15) * 2 + (1 << 16) + (1 << 15) * 2 + (1 << 15) * 2
)
V61_FUSED_TW_BYTES_NODE = V61_FUSED_TW_PAIRS_NODE * 16
V61_P191_TBL64_ROWS_NODE = 11 * (1 << 32) + (1 << 29)
V61_P191_TBL64_BYTES_NODE = V61_P191_TBL64_ROWS_NODE * 64
V61_PRIV_TBL_BYTES_NODE = (
  L2C_BYTES_NODE + L3A_V61_BYTES_NODE + L5_BYTES_NODE
  + RED384_BYTES_NODE + V61_FUSED_TW_BYTES_NODE + V61_P191_TBL64_BYTES_NODE
)
V56_CHAIN_HASH_HEAD_BYTES_NODE = CHAIN_HASH_B * 8
V56_CHAIN_HASH_NODE_BYTES = 16
V56_CKPT_A_BYTES_ORBIT = 576
V61_CKPT_RAM_BYTES_ORBIT = 640
V56_CKPT_B_BYTES_ORBIT = 4096
@dataclass(frozen=True)
class CyclicCorrH4Profile:
  hamming_s: int = 4
  hamming_R: int = 4096
  hamming_b: int = 12
  hypercube_dim: int = 48
  va_limit_bits: int = 48
  t_crt: int = HEADLINE_T_CRT
  k_frob: int = HEADLINE_K
  comb_elem_bytes: int = 640
  comb_joint_elem_bytes: int = 1216
  rec_bytes: int = 32
  edge_ring_bytes: int = 65536
  cap_node_pct: int = CAP_NODE_PCT
  cap_edge_pct: int = CAP_EDGE_PCT
  cap_edge_floor: int = CAP_EDGE_FLOOR
  n_global_barriers: int = 60000
  ir_gate: int = IR_GATE
  ir_setup_val_final: int = 200_000_000
  is_v80: bool = False
  hop_num: int = 273
  hop_den: int = 256
  ir_hop_barrier: int = 25
  ir_shrink_per8: int = 21
  ir_shrink_pro: int = 6
  ir_mont_red6: int = 210
  ir_mul_mont: int = 386
  ir_add6: int = 31
  ir_sub6: int = 26
  ir_halve6: int = 31
  ir_cmq14: int = 626
  ir_leaf_exp_recode: int = 224
  ir_crt14: int = 795
  ir_v58_fp2_mul_lazy: int = 646
  ir_v58_fp6_karat_sums: int = 91
  ir_v58_fp6_karat_combine: int = 569
  ir_v53_fp12_glue_lazy12: int = 659
  use_v53_red384: bool = True
  ir_v53_red384_12x: int = 2020
  ir_v58_cyclo_sqr_9x: int = 3648
  ir_v58_cyclo_sqr_combine: int = 1385
  use_v59_kummer_sd: bool = True
  ir_v59_kummer_mul_28b: int = 203
  ir_v59_kummer_pre: int = 246
  ir_v59_kummer_dft3_pre: int = 581
  ir_v59_kummer_dft3_post: int = 251
  use_v59_cmq14_32b: bool = True
  use_v61_cmq_fast: bool = True
  ir_v61_cmq14_linf: int = 328
  ir_v61_cmq14_l2cs: int = 322
  ir_v61_l2_norm_cert: int = 11
  ir_v59_cmq14_32b: int = 336
  use_v52_priv_tables: bool = True
  ir_tbld_cmq14: int = 97
  ir_tbld_modp6: int = 40
  ir_hash_p64_k18: int = 243
  use_v53_fused_tw: bool = True
  ir_v53_tw_gen_pair: int = 32
  use_v60_joint_comb: bool = True
  ir_part_comb_resp640: int = 57
  ir_v61_part_comb_resp1216: int = 92
  ir_v56_ckpt_copy_576b: int = 35
  ir_v56_ckpt_io: int = 70
  ir_v56_preeval_io: int = 120
  use_v56_chain_hash: bool = True
  ir_v56_ch_base: int = 20
  ir_v56_ch_walk: int = 8
  ir_v56_ch_zero_per64B: int = 3
  ir_v56_ch_tag167_verify: int = 18
  use_v61_crt_fast: bool = True
  ir_v61_crt_p191_fast: int = 662
  ir_v61_tbld_p191_64b: int = 24
  ir_v59_crt_p191_fast: int = 717
  ir_v61_tbld_l3a_packq: int = 44
  use_v60_ntt_fused: bool = True
  use_v61_dft25_gt: bool = True
  use_v61_dft25_inv6x: bool = True
  use_v61_split_c295: bool = True
  ir_v59_r8_pro: int = 37
  ir_v59_r8_grp: int = 10
  ir_v59_6x_r8_ct_blk: int = 571
  ir_v59_6x_r8_gs_blk: int = 571
  ir_v59_5x_r8_ct_blk: int = 588
  ir_v59_5x_r8_gs_blk: int = 588
  ir_v59_6x_r8_ct_untw_blk: int = 379
  ir_v59_5x_r8_ct_untw_blk: int = 396
  ir_v59_6x_r8_gs_untw_blk: int = 379
  ir_v59_5x_r8_gs_untw_blk: int = 396
  ir_v59_6x_r8_ct_clean_blk: int = 554
  ir_v59_5x_r8_ct_clean_blk: int = 571
  ir_v59_6x_r8_gs_untw_bar_blk: int = 509
  ir_v59_5x_r8_gs_untw_bar_blk: int = 526
  ir_v59_r8_twl_pro: int = 23
  ir_v59_6x_r8_ct_twl: int = 73
  ir_v59_6x_r8_gs_twl: int = 74
  ir_v59_5x_r8_ct_twl: int = 75
  ir_v59_5x_r8_gs_twl: int = 75
  ir_v59_r8_tr8_pro: int = 28
  ir_v59_6x_r8_ct_twl_tr8: int = 648
  ir_v59_5x_r8_ct_twl_tr8: int = 664
  ir_v59_6x_r8_gs_twl_tr8: int = 656
  ir_v59_5x_r8_gs_twl_tr8: int = 664
  ir_v60_pw_mont_gs_twl_tr8_64e: int = 984
  ir_v60_pw_mont_gs_twl_tr8_pro: int = 31
  ir_v60_6x_r8_ct_twl_bar_8e: int = 89
  ir_v60_5x_r8_ct_twl_bar_8e: int = 91
  ir_v60_6x_r8_ct_twl_tr8_bar_64e: int = 776
  ir_v60_5x_r8_ct_twl_tr8_bar_64e: int = 792
  ir_v60_r2_ct_tw_bar_16e: int = 64
  ir_v60_r2_ct_tw_bar_pro: int = 18
  ir_v61_dft25_gt12_6x: int = 3507
  ir_v61_dft25_gt13_6x: int = 3598
  ir_v61_dft25_gt12_5x: int = 3603
  ir_v61_dft25_gt13_5x: int = 3702
  ir_v61_dft25_gt_pro: int = 41
  ir_v61_dft25_inv_6x: int = 3933
  ir_v61_dft25_inv_6x_pro: int = 27
  ir_v60_dft25_6x_num: int = 4013
  ir_v60_dft25_5x_num: int = 4093
  ir_v60_dft25_den: int = 200
  ir_v60_dft25_pro: int = 27
  ir_v59_pw_mont_r8_gs_twl: int = 117
  ir_v59_pw_mont_pro: int = 26
  ir_v59_r2_untw_16e: int = 24
  ir_v59_r2_untw_pro: int = 11
  ir_v59_fold_cyc_8e: int = 32
  ir_v59_fold_cyc_pro: int = 16
  ir_v59_fwd12_sd_bar_num: int = 976
  ir_v59_fwd12_sd_bar_den: int = 96
  ir_v59_fwd12_sd_bar_pro: int = 31
  ir_v59_inv12_gt_num: int = 1061
  ir_v59_inv12_gt_den: int = 96
  ir_v59_inv12_gt_pro: int = 27
  ir_v56_fold_nobar_per8: int = 56
  ir_v56_transp8x8_stp_per64: int = 84
  ir_v56_transp8x8_stp_pro: int = 15
  ir_v59_conj_rev_per2: int = 6
  ir_v59_conj_rev_pro: int = 2
  ir_radix16_pass: int = 17
  ir_coalesce16_dedup: int = 10
  ir_part32: int = 17
  ir_part_comb_req16: int = 15
  ir_radix32_pass: int = 18
  ir_merge_scan: int = 16
  ir_merge_scan_ro: int = 12
  def hop_ir_words(self, n_words: int) -> int:
    return ceil_div(n_words * self.hop_num, self.hop_den)
  def active_comb_bytes(self) -> int:
    return self.comb_joint_elem_bytes if self.use_v60_joint_comb else self.comb_elem_bytes
  def p191_tbl_active(self) -> bool:
    return bool(self.use_v61_crt_fast)
  def active_cmq14_ir(self, use_l2_cs: bool = False) -> int:
    if not self.use_v59_cmq14_32b:
      return self.ir_cmq14
    if self.use_v61_cmq_fast:
      return self.ir_v61_cmq14_l2cs if use_l2_cs else self.ir_v61_cmq14_linf
    return self.ir_v59_cmq14_32b
  def fp12_cyclo_sqr_ir(self) -> int:
    red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
    return self.ir_v58_cyclo_sqr_9x + self.ir_v58_cyclo_sqr_combine + red_ir
  def fp6_karat_no_red_ir(self) -> int:
    return 2 * self.ir_v58_fp6_karat_sums + 6 * self.ir_v58_fp2_mul_lazy + self.ir_v58_fp6_karat_combine
  def fp12_lazy_mul_ir(self) -> int:
    red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
    return 12 * self.ir_add6 + 3 * self.fp6_karat_no_red_ir() + self.ir_v53_fp12_glue_lazy12 + red_ir
  def kummer_sd_ir(self) -> int:
    if self.use_v59_kummer_sd:
      return 13 * self.ir_v59_kummer_mul_28b + self.ir_v59_kummer_pre + self.ir_v59_kummer_dft3_pre + self.ir_v59_kummer_dft3_post
    return 14 * self.ir_mul_mont + 40 * self.ir_add6 + 24 * self.ir_sub6 + 4 * self.ir_halve6 + 120
  def comb_lookup_net_ir(self, joint_mode: bool | None = None) -> int:
    jm = self.use_v60_joint_comb if joint_mode is None else joint_mode
    coalesce_step = 4 * self.ir_radix16_pass + self.ir_coalesce16_dedup
    if jm:
      assert self.comb_joint_elem_bytes >= 1216, f"t130 M-01 guard: comb_joint_elem_bytes {self.comb_joint_elem_bytes} < 1216"
      resp_words = self.comb_joint_elem_bytes // 8
      return (
        1 * self.ir_hash_p64_k18 + 5 * coalesce_step
        + 4 * self.ir_part_comb_req16 + 4 * self.hop_ir_words(2) + 64
        + 4 * self.ir_v61_part_comb_resp1216 + 4 * self.hop_ir_words(resp_words) + 16
      )
    resp_words = self.comb_elem_bytes // 8
    return (
      4 * self.ir_hash_p64_k18 + 5 * coalesce_step
      + 4 * self.ir_part_comb_req16 + 4 * self.hop_ir_words(2) + 64
      + 4 * self.ir_part_comb_resp640 + 4 * self.hop_ir_words(resp_words) + 16
    )
  def comb_root_step_only_ir(self, joint_pair: bool = False) -> int:
    if joint_pair and self.use_v60_joint_comb:
      both_ir = (
        self.ir_leaf_exp_recode + 4 * self.comb_lookup_net_ir(joint_mode=True)
        + 2 * (4 * 6 * self.ir_sub6 + 3 * self.fp12_lazy_mul_ir() + self.ir_v56_ckpt_io)
      )
      return ceil_div(both_ir, 2)
    return (
      self.ir_leaf_exp_recode + 4 * self.comb_lookup_net_ir(joint_mode=self.use_v60_joint_comb)
      + 4 * 6 * self.ir_sub6 + 3 * self.fp12_lazy_mul_ir() + self.ir_v56_ckpt_io
    )
  def comb_leaf_ir(self, use_l2_cs: bool = False) -> int:
    cmq = self.active_cmq14_ir(use_l2_cs=use_l2_cs)
    return self.comb_root_step_only_ir(joint_pair=self.use_v60_joint_comb) + self.kummer_sd_ir() + 12 * cmq + 168
PROF_LS64 = CyclicCorrH4Profile()
PROF_V80_SOA4 = CyclicCorrH4Profile(
  is_v80=True, hop_num=657, hop_den=256,
  ir_shrink_per8=27,
  ir_v53_red384_12x=2524,
  ir_v59_kummer_mul_28b=248,
  ir_v61_cmq14_linf=403,
  ir_v61_cmq14_l2cs=397,
  ir_v59_cmq14_32b=411,
  ir_tbld_cmq14=115, ir_tbld_modp6=46, ir_part_comb_resp640=117,
  ir_v61_part_comb_resp1216=206,
  ir_v56_ckpt_copy_576b=89, ir_v56_ckpt_io=178, ir_v56_preeval_io=282,
  ir_v56_ch_zero_per64B=6,
  use_v61_crt_fast=True,
  ir_v61_crt_p191_fast=791,
  ir_v59_crt_p191_fast=810,
  ir_v59_6x_r8_ct_blk=691, ir_v59_6x_r8_gs_blk=691,
  ir_v59_5x_r8_ct_blk=708, ir_v59_5x_r8_gs_blk=708,
  ir_v59_6x_r8_ct_untw_blk=499, ir_v59_5x_r8_ct_untw_blk=516,
  ir_v59_6x_r8_gs_untw_blk=499, ir_v59_5x_r8_gs_untw_blk=516,
  ir_v59_6x_r8_ct_clean_blk=674, ir_v59_5x_r8_ct_clean_blk=691,
  ir_v59_6x_r8_gs_untw_bar_blk=629, ir_v59_5x_r8_gs_untw_bar_blk=646,
  ir_v59_6x_r8_ct_twl=85, ir_v59_6x_r8_gs_twl=86,
  ir_v59_5x_r8_ct_twl=87, ir_v59_5x_r8_gs_twl=87,
  ir_v59_6x_r8_ct_twl_tr8=744, ir_v59_5x_r8_ct_twl_tr8=760,
  ir_v59_6x_r8_gs_twl_tr8=752, ir_v59_5x_r8_gs_twl_tr8=760,
  ir_v60_pw_mont_gs_twl_tr8_64e=1104,
  ir_v60_6x_r8_ct_twl_bar_8e=101,
  ir_v60_5x_r8_ct_twl_bar_8e=103,
  ir_v60_6x_r8_ct_twl_tr8_bar_64e=872,
  ir_v60_5x_r8_ct_twl_tr8_bar_64e=888,
  ir_v60_r2_ct_tw_bar_16e=76,
  ir_v61_dft25_gt12_6x=4131,
  ir_v61_dft25_gt13_6x=4249,
  ir_v61_dft25_gt12_5x=4227,
  ir_v61_dft25_gt13_5x=4353,
  ir_v61_dft25_inv_6x=4683,
  ir_v60_dft25_6x_num=733, ir_v60_dft25_5x_num=733, ir_v60_dft25_den=25, ir_v60_dft25_pro=20,
  ir_v59_pw_mont_r8_gs_twl=132,
  ir_v59_r2_untw_16e=36, ir_v59_fold_cyc_8e=41,
  ir_v59_fwd12_sd_bar_num=118, ir_v59_fwd12_sd_bar_den=12, ir_v59_fwd12_sd_bar_pro=20,
  ir_v59_inv12_gt_num=138, ir_v59_inv12_gt_den=12, ir_v59_inv12_gt_pro=22,
  ir_v56_fold_nobar_per8=65, ir_v56_transp8x8_stp_per64=108,
)
def _r8_15_ir(
  n_elems: int, prof: CyclicCorrH4Profile, tier: str, gs: bool,
  untw: bool = False, clean_top: bool = False, bar_out: bool = False,
  fpw: bool = False, ftr: bool = False, ftr_bar: bool = False, loc_bar: bool = False,
) -> Tuple[int, int, int]:
  """Call-inclusive 5-stage 2^15 Radix-8 NTT body + exact prologue & group overhead (585 groups/2^15)."""
  n_tr = ceil_div(n_elems, 1 << 15)
  grp_tot = 1 + 8 + 64 + 512
  v60 = prof.use_v60_ntt_fused
  if tier == "5x":
    ct_b, gs_b = prof.ir_v59_5x_r8_ct_blk, prof.ir_v59_5x_r8_gs_blk
    ctu_b, gsu_b = prof.ir_v59_5x_r8_ct_untw_blk, prof.ir_v59_5x_r8_gs_untw_blk
    ctc_b, gub_b = prof.ir_v59_5x_r8_ct_clean_blk, prof.ir_v59_5x_r8_gs_untw_bar_blk
    twl_c, twl_g = prof.ir_v59_5x_r8_ct_twl, prof.ir_v59_5x_r8_gs_twl
    twl_cb = prof.ir_v60_5x_r8_ct_twl_bar_8e
    tr_c, tr_g = prof.ir_v59_5x_r8_ct_twl_tr8, prof.ir_v59_5x_r8_gs_twl_tr8
    tr_cb = prof.ir_v60_5x_r8_ct_twl_tr8_bar_64e
  else:
    ct_b, gs_b = prof.ir_v59_6x_r8_ct_blk, prof.ir_v59_6x_r8_gs_blk
    ctu_b, gsu_b = prof.ir_v59_6x_r8_ct_untw_blk, prof.ir_v59_6x_r8_gs_untw_blk
    ctc_b, gub_b = prof.ir_v59_6x_r8_ct_clean_blk, prof.ir_v59_6x_r8_gs_untw_bar_blk
    twl_c, twl_g = prof.ir_v59_6x_r8_ct_twl, prof.ir_v59_6x_r8_gs_twl
    twl_cb = prof.ir_v60_6x_r8_ct_twl_bar_8e
    tr_c, tr_g = prof.ir_v59_6x_r8_ct_twl_tr8, prof.ir_v59_6x_r8_gs_twl_tr8
    tr_cb = prof.ir_v60_6x_r8_ct_twl_tr8_bar_64e
  if not gs:
    top_b = ctu_b if untw else (ctc_b if clean_top else ct_b)
    if ftr_bar:
      bot_b = ceil_div(n_elems * tr_cb, 64)
      bot_p = prof.ir_v59_r8_tr8_pro
    elif ftr:
      bot_b = ceil_div(n_elems * tr_c, 64)
      bot_p = prof.ir_v59_r8_tr8_pro
    elif loc_bar and v60:
      bot_b = ceil_div(n_elems * twl_cb, 8)
      bot_p = prof.ir_v59_r8_twl_pro
    else:
      bot_b = ceil_div(n_elems * twl_c, 8)
      bot_p = prof.ir_v59_r8_twl_pro
    body = ceil_div(n_elems * top_b, 64) + 3 * ceil_div(n_elems * ct_b, 64) + bot_b
    pro = n_tr * (4 * prof.ir_v59_r8_pro + grp_tot * prof.ir_v59_r8_grp + bot_p)
  else:
    top_b = gub_b if bar_out else (gsu_b if untw else gs_b)
    if fpw:
      if v60:
        bot_b = ceil_div(n_elems * prof.ir_v60_pw_mont_gs_twl_tr8_64e, 64)
        bot_p = prof.ir_v60_pw_mont_gs_twl_tr8_pro
      else:
        bot_b = ceil_div(n_elems * prof.ir_v59_pw_mont_r8_gs_twl, 8)
        bot_p = prof.ir_v59_pw_mont_pro
    elif ftr:
      bot_b = ceil_div(n_elems * tr_g, 64)
      bot_p = prof.ir_v59_r8_tr8_pro
    else:
      bot_b = ceil_div(n_elems * twl_g, 8)
      bot_p = prof.ir_v59_r8_twl_pro
    body = ceil_div(n_elems * top_b, 64) + 3 * ceil_div(n_elems * gs_b, 64) + bot_b
    pro = n_tr * (4 * prof.ir_v59_r8_pro + grp_tot * prof.ir_v59_r8_grp + bot_p)
  return body, pro, 5 * n_tr
def _single_prime_fwd_ntt_ir(prof: CyclicCorrH4Profile, t_fwd: str, d25_tier: str) -> Tuple[int, int, int, int]:
  d = HEADLINE_D
  N = HEADLINE_N_FULL
  P_proc = 1 << prof.hypercube_dim
  v60 = prof.use_v60_ntt_fused
  if prof.is_v80:
    ir_fwd12 = ceil_div(d * prof.ir_v59_fwd12_sd_bar_num, prof.ir_v59_fwd12_sd_bar_den) + ceil_div(d * prof.ir_shrink_per8, 8)
    pro_f12 = prof.ir_v59_fwd12_sd_bar_pro + prof.ir_shrink_pro
  else:
    ir_fwd12 = ceil_div(d * prof.ir_v59_fwd12_sd_bar_num, prof.ir_v59_fwd12_sd_bar_den)
    pro_f12 = prof.ir_v59_fwd12_sd_bar_pro
  if prof.use_v61_dft25_gt and v60:
    gt12 = prof.ir_v61_dft25_gt12_5x if d25_tier == "5x" else prof.ir_v61_dft25_gt12_6x
    gt13 = prof.ir_v61_dft25_gt13_5x if d25_tier == "5x" else prof.ir_v61_dft25_gt13_6x
    ir_d25 = ceil_div(HEADLINE_N_GT12 * gt12 + HEADLINE_N_GT13 * gt13, 8)
    pro_d25 = 50 * prof.ir_v61_dft25_gt_pro
  else:
    d25_num = prof.ir_v60_dft25_5x_num if (d25_tier == "5x" or not v60) else prof.ir_v60_dft25_6x_num
    ir_d25 = ceil_div(N * d25_num, prof.ir_v60_dft25_den)
    pro_d25 = prof.ir_v60_dft25_pro
  d_1_12 = d // 12
  d_11_12 = d - d_1_12
  bo1_u, po1_u, co1_u = _r8_15_ir(d_1_12, prof, t_fwd, gs=False, untw=True, ftr=True)
  bo1_t, po1_t, co1_t = _r8_15_ir(d_11_12, prof, t_fwd, gs=False, clean_top=True, ftr=True)
  bo1, po1, co1 = bo1_u + bo1_t, po1_u + po1_t, co1_u + co1_t
  bo2, po2, co2 = _r8_15_ir(d, prof, t_fwd, gs=False, ftr=True, ftr_bar=True)
  bp1, pp1, cp1 = _r8_15_ir(N, prof, t_fwd, gs=False, untw=True, ftr=True)
  ir_r2_f = ceil_div(N * prof.ir_v60_r2_ct_tw_bar_16e, 16)
  bp2a, pp2a, cp2a = _r8_15_ir(N, prof, t_fwd, gs=False, ftr=True)
  bp2b, pp2b, cp2b = _r8_15_ir(N, prof, t_fwd, gs=False, ftr=False, loc_bar=v60)
  abl_bp2b_sh = 0 if v60 else ceil_div(N * prof.ir_shrink_per8, 8)
  abl_bp2b_pro = 0 if v60 else (P_proc * prof.ir_shrink_pro)
  ir_zpad = ceil_div((N - d) * prof.ir_v56_ch_zero_per64B, 8)
  ir_ntt = ir_fwd12 + bo1 + bo2 + ir_zpad + ir_d25 + bp1 + ir_r2_f + bp2a + bp2b + abl_bp2b_sh
  pro_ir = po1 + po2 + pp1 + pp2a + pp2b + P_proc * (pro_f12 + 4 + pro_d25 + prof.ir_v60_r2_ct_tw_bar_pro) + abl_bp2b_pro
  return ir_ntt, pro_ir, co1 + co2 + cp1 + cp2a + cp2b, 3 * prof.hop_ir_words(d) + 2 * prof.hop_ir_words(N)
def _single_prime_inv_ntt_ir(prof: CyclicCorrH4Profile, t_inv: str, d25_tier: str) -> Tuple[int, int, int, int]:
  d = HEADLINE_D
  N = HEADLINE_N_FULL
  P_proc = 1 << prof.hypercube_dim
  v60 = prof.use_v60_ntt_fused
  ir_inv12 = ceil_div(d * prof.ir_v59_inv12_gt_num, prof.ir_v59_inv12_gt_den)
  if prof.use_v61_dft25_inv6x and v60 and d25_tier == "6x":
    ir_d25 = ceil_div(N * prof.ir_v61_dft25_inv_6x, 200)
    pro_d25 = prof.ir_v61_dft25_inv_6x_pro
  else:
    d25_num = prof.ir_v60_dft25_5x_num if (d25_tier == "5x" or not v60) else prof.ir_v60_dft25_6x_num
    ir_d25 = ceil_div(N * d25_num, prof.ir_v60_dft25_den)
    pro_d25 = prof.ir_v60_dft25_pro
  ip2b, ipp2b, cp2b = _r8_15_ir(N, prof, t_inv, gs=True, fpw=True)
  ip2a, ipp2a, cp2a = _r8_15_ir(N, prof, t_inv, gs=True, ftr=True)
  ip1, ipp1, cp1 = _r8_15_ir(N, prof, t_inv, gs=True, ftr=False)
  io2, ipo2, co2 = _r8_15_ir(d, prof, t_inv, gs=True, ftr=True)
  d_1_12 = d // 12
  d_11_12 = d - d_1_12
  io1_u, ipo1_u, co1_u = _r8_15_ir(d_1_12, prof, t_inv, gs=True, untw=True, bar_out=True)
  io1_t, ipo1_t, co1_t = _r8_15_ir(d_11_12, prof, t_inv, gs=True, untw=False, bar_out=False)
  io1, ipo1, co1 = io1_u + io1_t, ipo1_u + ipo1_t, co1_u + co1_t
  ir_r2_i = ceil_div(N * prof.ir_v59_r2_untw_16e, 16)
  fc_8e = prof.ir_v59_fold_cyc_8e if v60 else prof.ir_v56_fold_nobar_per8
  ir_fold = ceil_div(d * fc_8e, 8)
  extra_tr = 0 if v60 else ceil_div(N * prof.ir_v56_transp8x8_stp_per64, 64)
  pro_tr = 0 if v60 else (3 * P_proc * prof.ir_v56_transp8x8_stp_pro)
  ir_ntt = ip2b + extra_tr + ip2a + ir_d25 + ip1 + ir_r2_i + ir_fold + io2 + io1 + ir_inv12
  pro_ir = ipp2b + ipp2a + ipp1 + ipo2 + ipo1 + P_proc * (prof.ir_v59_r2_untw_pro + prof.ir_v59_fold_cyc_pro + prof.ir_v59_inv12_gt_pro + pro_d25) + pro_tr
  return ir_ntt, pro_ir, cp2b + cp2a + cp1 + co2 + co1, 2 * prof.hop_ir_words(N) + 3 * prof.hop_ir_words(d)
def _prime_dispatch_groups(specs: List[Tuple[int, int, int]], split_c295: bool = True) -> Tuple[Tuple[str, str, str, int], ...]:
  n5 = n_split = n6_c284 = n6_hi = 0
  for c_s, _, _ in specs:
    if c_s in V61_5X_FWD_CS:
      n5 += 1
    elif c_s in V61_SPLIT_C295_CS:
      n_split += 1
    elif c_s in V61_DFT25_5X_CS:
      n6_c284 += 1
    else:
      n6_hi += 1
  return (
    ("5x", "5x", "5x", n5),
    ("6x" if split_c295 else "5x", "5x", "5x", n_split),
    ("6x", "6x", "5x", n6_c284),
    ("6x", "6x", "6x", n6_hi),
  )
def single_vertex_fwd_ir(prof: CyclicCorrH4Profile, specs: List[Tuple[int, int, int]] = CRT14_PRIME_SPECS, use_l2_cs: bool = False) -> Dict[str, int]:
  ntt_t = pro_t = calls_t = route_t = 0
  for t_fwd, _t_inv, d25_t, cnt in _prime_dispatch_groups(specs, split_c295=prof.use_v61_split_c295):
    if cnt == 0:
      continue
    n1, p1, c1, r1 = _single_prime_fwd_ntt_ir(prof, t_fwd, d25_t)
    ntt_t += cnt * n1
    pro_t += cnt * p1
    calls_t += cnt * c1
    route_t += cnt * r1
  ir_leaf = HEADLINE_N * prof.comb_leaf_ir(use_l2_cs=use_l2_cs)
  return {"leaf": ir_leaf, "ntt": ntt_t, "pro": pro_t, "fast_calls_total": calls_t, "route": route_t, "total": ir_leaf + ntt_t + pro_t + route_t}
def single_tile_inv_ir(prof: CyclicCorrH4Profile, specs: List[Tuple[int, int, int]] = CRT14_PRIME_SPECS) -> Dict:
  d = HEADLINE_D
  P_proc = 1 << prof.hypercube_dim
  ntt_t = pro_t = calls_t = route_t = 0
  for _t_fwd, t_inv, d25_t, cnt in _prime_dispatch_groups(specs, split_c295=prof.use_v61_split_c295):
    if cnt == 0:
      continue
    n1, p1, c1, r1 = _single_prime_inv_ntt_ir(prof, t_inv, d25_t)
    ntt_t += cnt * n1
    pro_t += cnt * p1
    calls_t += cnt * c1
    route_t += cnt * r1
  crt_elem = prof.ir_v61_crt_p191_fast if prof.p191_tbl_active() else (prof.ir_v59_crt_p191_fast if prof.use_v52_priv_tables else (prof.ir_crt14 + 2 * prof.ir_hash_p64_k18))
  ir_crt_hash = d * crt_elem
  ir_shard_route = d * (4 * prof.ir_part32 + 4 * prof.hop_ir_words(4))
  knuth_mult = KNUTH5_COND_MULT
  if prof.use_v56_chain_hash:
    ir_sort_base = d * prof.ir_v56_ch_base
    p_bkt = Fraction(ceil_div(P191_PRIME, P_proc * CHAIN_HASH_B), P191_PRIME)
    p_qtag = Fraction(ceil_div(P191_PRIME, P_proc * CHAIN_HASH_B * (1 << CHAIN_HASH_QTAG_BITS)), P191_PRIME)
    scan_per_prior_frac = knuth_mult * Fraction(d * d) * (prof.ir_v56_ch_walk * p_bkt + prof.ir_v56_ch_tag167_verify * p_qtag)
  else:
    ir_sort_base = d * (3 * prof.ir_radix32_pass + prof.ir_merge_scan)
    scan_per_prior_frac = Fraction(2 * d * prof.ir_merge_scan_ro)
  return {
    "ntt": ntt_t, "pro": pro_t, "fast_calls_total": calls_t, "route_ntt": route_t,
    "crt_hash": ir_crt_hash, "shard_route": ir_shard_route, "sort_base": ir_sort_base,
    "scan_per_prior_frac": scan_per_prior_frac,
    "total_base": ntt_t + pro_t + route_t + ir_crt_hash + ir_shard_route + ir_sort_base,
  }
def cold_preproc_and_bsgs_ir(prof: CyclicCorrH4Profile, l3a_rows: int = L3A_V61_ROWS_NODE) -> Dict[str, int]:
  P_proc = 1 << prof.hypercube_dim
  top_entries = ceil_div(BLS_R, 1 << 193)
  comb_entries_1base = 3 * (1 << 63) + top_entries
  comb_entries_2base = 2 * comb_entries_1base
  if prof.use_v60_joint_comb:
    assert prof.comb_joint_elem_bytes >= 1216, f"t130 M-01 guard: comb_joint_elem_bytes {prof.comb_joint_elem_bytes} < 1216"
    resp_words = prof.comb_joint_elem_bytes // 8
    comb_scatter = 1 * prof.ir_hash_p64_k18 + 4 * prof.ir_v61_part_comb_resp1216 + 4 * prof.hop_ir_words(resp_words) + 64
    ir_comb_build = (comb_entries_2base + 2 * 4 * 256 * P_proc) * prof.fp12_lazy_mul_ir() + comb_entries_1base * comb_scatter
  else:
    resp_words = prof.comb_elem_bytes // 8
    comb_scatter = 4 * prof.ir_hash_p64_k18 + 4 * prof.ir_part_comb_resp640 + 4 * prof.hop_ir_words(resp_words) + 64
    ir_comb_build = (comb_entries_2base + 2 * 4 * 256 * P_proc) * prof.fp12_lazy_mul_ir() + comb_entries_2base * comb_scatter
  ir_twid_build = P_proc * prof.t_crt * 3 * (1 << 18) * prof.ir_v53_tw_gen_pair
  ir_barriers = prof.n_global_barriers * prof.hamming_s * prof.ir_hop_barrier * P_proc
  bsgs_step = 2 * (4 * prof.comb_lookup_net_ir() + 3 * prof.fp12_lazy_mul_ir()) + prof.fp12_lazy_mul_ir() + 23 * prof.ir_mul_mont
  ir_bsgs_wc = HEADLINE_VERIFY_CAP * 2 * (1 << HEADLINE_BSGS_MBABY_LOG2) * bsgs_step
  ir_l2c_l5_build = 0
  ir_l3a_build = 0
  if prof.use_v52_priv_tables:
    ir_l2c_l5_build = P_proc * (L2C_ROWS_NODE * prof.ir_tbld_cmq14 + (L5_ROWS_NODE * prof.ir_tbld_modp6 if prof.use_v59_kummer_sd else 0))
    ir_l3a_build = P_proc * l3a_rows * prof.ir_v61_tbld_l3a_packq
  ir_red384_build = (P_proc * RED384_TOTAL_ROWS * prof.ir_tbld_modp6) if prof.use_v53_red384 else 0
  ir_fused_tw_build = (P_proc * V61_FUSED_TW_PAIRS_NODE * prof.ir_v53_tw_gen_pair) if prof.use_v53_fused_tw else 0
  ir_p191_tbl_build = (P_proc * V61_P191_TBL64_ROWS_NODE * prof.ir_v61_tbld_p191_64b) if prof.p191_tbl_active() else 0
  ir_priv_tbl_build = ir_l2c_l5_build + ir_l3a_build + ir_red384_build + ir_fused_tw_build + ir_p191_tbl_build
  ir_ch_zero_build = (P_proc * (CHAIN_HASH_B // 8) * prof.ir_v56_ch_zero_per64B) if prof.use_v56_chain_hash else 0
  return {
    "comb_build": ir_comb_build, "twid_build": ir_twid_build,
    "l2c_l5_build": ir_l2c_l5_build, "l3a_v61_build": ir_l3a_build,
    "red384_build": ir_red384_build, "fused_tw_build": ir_fused_tw_build, "p191_tbl_build": ir_p191_tbl_build,
    "priv_tbl_build": ir_priv_tbl_build, "ch_zero_build": ir_ch_zero_build,
    "barriers": ir_barriers, "bsgs_wc": ir_bsgs_wc,
    "total": ir_comb_build + ir_twid_build + ir_priv_tbl_build + ir_ch_zero_build + ir_barriers + ir_bsgs_wc,
  }
def compute_exact_ram_schedule(
  prof: CyclicCorrH4Profile,
  edges_g1: Tuple[Tuple[int, int], ...] = V61_2M_EDGES,
  nodes: Tuple = V61_2M_DAG_NODES,
  n_fb_blocks: int = V61_N_FB_BLOCKS,
  l3a_rows: int = L3A_V61_ROWS_NODE,
) -> Dict:
  d = HEADLINE_D
  N = HEADLINE_N_FULL
  P_proc = 1 << prof.hypercube_dim
  sched = analyze_dag_schedule(edges_g1, n_pool=len(nodes), d=d)
  M_g1 = sched["n_edges_g1"]
  M_max = M_g1 + len(DISJ_MATCH_7) * n_fb_blocks
  top_entries = ceil_div(BLS_R, 1 << 193)
  comb_entries_1base = 3 * (1 << 63) + top_entries
  comb_entries_tbl = comb_entries_1base if prof.use_v60_joint_comb else (2 * comb_entries_1base)
  comb_b = prof.active_comb_bytes()
  cap_comb_tbl_node = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_tbl, P_proc), 100)
  comb_bytes_node = cap_comb_tbl_node * comb_b + (1 << 20) * 16
  twid_bytes_node = prof.t_crt * 3 * (1 << 18) * 16
  edge_ring_node = prof.hamming_s * prof.hamming_R * 2 * prof.edge_ring_bytes
  l3a_bytes = (l3a_rows * 64) if prof.use_v52_priv_tables else 0
  core_priv_b = (L2C_BYTES_NODE + l3a_bytes + (L5_BYTES_NODE if prof.use_v59_kummer_sd else 0)) if prof.use_v52_priv_tables else 0
  red384_b = RED384_BYTES_NODE if prof.use_v53_red384 else 0
  ftw_b = V61_FUSED_TW_BYTES_NODE if prof.use_v53_fused_tw else 0
  p191_b = V61_P191_TBL64_BYTES_NODE if prof.p191_tbl_active() else 0
  all_priv_b = core_priv_b + red384_b + ftw_b + p191_b
  ch_head_b = V56_CHAIN_HASH_HEAD_BYTES_NODE if prof.use_v56_chain_hash else 0
  static_node = comb_bytes_node + twid_bytes_node + edge_ring_node + all_priv_b + ch_head_b
  vtx_freq_node = (prof.t_crt * N // P_proc) * 8
  raw_vtx_node = ceil_div(prof.t_crt * d, P_proc) * 8
  one_p_node = (N // P_proc) * 8
  leaves_per_node = ceil_div(HEADLINE_N, P_proc)
  b_loc_sweep = ceil_div(leaves_per_node, COMB_BATCHES_PER_VERT)
  comb_caps: List[int] = [b_loc_sweep]
  for _ in range(prof.hamming_s):
    comb_caps.append(ceil_div(comb_caps[-1] * COMB_STAGE_GROWTH_PCT, 100))
  cap_comb_edge = (comb_caps[prof.hamming_s - 1] * 3) // prof.hamming_R + (1 << 16)
  comb_batch_buf = 2 * comb_caps[prof.hamming_s] * comb_b + sum(comb_caps[1:]) * 16 + 2 * comb_caps[prof.hamming_s] * 16
  leaf_buf_node = leaves_per_node * 64 + raw_vtx_node + one_p_node + comb_batch_buf + 2 * cap_comb_edge * comb_b
  m_pad_tile = ceil_div(d, P_proc)
  cap_nb_tile = ceil_div(prof.cap_node_pct * m_pad_tile, 100)
  tile_shard_node = cap_nb_tile * prof.rec_bytes
  ch_pool_per_tile = (cap_nb_tile * V56_CHAIN_HASH_NODE_BYTES) if prof.use_v56_chain_hash else 0
  inv_scratch_node = 2 * one_p_node + raw_vtx_node + tile_shard_node
  cap_eb_tile = max(prof.cap_edge_floor, ceil_div(prof.cap_edge_pct * m_pad_tile, 100 * prof.hamming_R))
  route_scratch_node = tile_shard_node + 2 * cap_eb_tile * prof.rec_bytes
  first_built: Dict[int, int] = {}
  for m, (u, v) in enumerate(edges_g1):
    for x in (u, v):
      st_r = [x]
      while st_r:
        c = st_r.pop()
        if c not in first_built:
          first_built[c] = m
          if prof.use_v60_joint_comb and c in (0, 1) and nodes[0][3] == "root" and nodes[1][3] == "root":
            first_built.setdefault(1 - c, m)
          for par in nodes[c][4]:
            st_r.append(par)
  ckpt_last_use: Dict[int, int] = {}
  for c_id, fb_m in first_built.items():
    for par in nodes[c_id][4]:
      ckpt_last_use[par] = max(ckpt_last_use.get(par, -1), fb_m)
  for x in sched["used_v_g1"]:
    ckpt_last_use[x] = max(ckpt_last_use.get(x, -1), sched["first_v"][x])
  ckpt_1_b = leaves_per_node * V61_CKPT_RAM_BYTES_ORBIT
  peak_p2 = peak_p3 = peak_p4 = peak_ckpt = 0
  peak_p2_m = peak_p3_m = 0
  for m in range(M_max):
    if m < M_g1:
      u_dur = sched["live_during"][m]
      u_aft = sched["live_after"][m]
      ec = sum(ckpt_1_b for p_id, lu in ckpt_last_use.items() if first_built[p_id] <= m < lu)
    else:
      u_dur, u_aft, ec = 2, 0, 0
    peak_ckpt = max(peak_ckpt, ec)
    stored = (m + 1) * (tile_shard_node + ch_pool_per_tile)
    p2 = static_node + stored + u_dur * vtx_freq_node + ec + leaf_buf_node
    p3 = static_node + stored + u_dur * vtx_freq_node + ec + inv_scratch_node
    p4 = static_node + stored + u_aft * vtx_freq_node + ec + route_scratch_node
    if p2 > peak_p2:
      peak_p2, peak_p2_m = p2, m
    if p3 > peak_p3:
      peak_p3, peak_p3_m = p3, m
    if p4 > peak_p4:
      peak_p4 = p4
  per_node_peak = max(static_node, peak_p2, peak_p3, peak_p4)
  peak_phase = "Phase 2 (Forward build)" if peak_p2 >= peak_p3 and peak_p2 >= peak_p4 else (
    "Phase 3 (Inverse tile)" if peak_p3 >= peak_p4 else "Phase 4 (Route)"
  )
  peak_tile_idx = peak_p2_m if peak_p2 >= peak_p3 else peak_p3_m
  return {
    "static_node_bytes": static_node, "comb_bytes_node": comb_bytes_node,
    "twid_bytes_node": twid_bytes_node, "l2c_bytes_node": L2C_BYTES_NODE,
    "l5_bytes_node": L5_BYTES_NODE, "l3a_v61_bytes_node": l3a_bytes,
    "v61_all_priv_bytes_node": all_priv_b, "v61_p191_bytes_node": p191_b,
    "v56_ch_head_bytes_node": ch_head_b, "v56_ch_pool_total_bytes_node": M_max * ch_pool_per_tile,
    "peak_ckpt_bytes_node": peak_ckpt,
    "per_node_phase1_setup": static_node, "per_node_phase2_fwd": peak_p2,
    "per_node_phase3_inv": peak_p3, "per_node_phase4_route": peak_p4,
    "per_node_peak_bytes": per_node_peak, "peak_phase_label": peak_phase,
    "peak_tile_index": peak_tile_idx, "per_node_fits_48bit_va": per_node_peak < (1 << prof.va_limit_bits),
    "phase1_setup": static_node * P_proc, "phase2_fwd": peak_p2 * P_proc,
    "phase3_inv": peak_p3 * P_proc, "phase4_route": peak_p4 * P_proc,
    "peak_bytes": per_node_peak * P_proc,
  }
def _evaluate_core(
  prof: CyclicCorrH4Profile,
  n_aux: int = SCORING_N,
  eta_num: int = HSC_ETA_NUM,
  eta_den: int = HSC_ETA_DEN,
  use_uncond_surv_for_ew: bool = False,
  edges_g1: Tuple[Tuple[int, int], ...] = V61_2M_EDGES,
  nodes: Tuple = V61_2M_DAG_NODES,
  n_fb_blocks: int = V61_N_FB_BLOCKS,
  use_full_deff: bool = True,
  use_l2_cs: bool = False,
  assert_floor: bool = True,
) -> Dict:
  specs = CRT14_L2CS_PRIME_SPECS if use_l2_cs else CRT14_PRIME_SPECS
  tiers = (1, 13) if use_l2_cs else (V61_N_5X, V61_N_6X)
  l3a_rows = compute_l3a_v61_rows(specs)
  crt = verify_crt14_primes(specs=specs, step=HEADLINE_CRT_STEP, d=HEADLINE_D, exp_counts=tiers, use_l2_cs=use_l2_cs)
  div_info = verify_r_minus_1_and_headline()
  prob = certify_v61_uncond_fixu_probability(
    d=HEADLINE_D, edges_g1=edges_g1, nodes=nodes, n_fb_blocks=n_fb_blocks,
    use_m4_bp=False, use_fused_p191_horner=True, use_knuth5_cond=True,
    use_v60_joint_comb=prof.use_v60_joint_comb,
    use_uncond_surv_for_ew=use_uncond_surv_for_ew, use_full_deff=use_full_deff,
    eta_num=eta_num, eta_den=eta_den, assert_floor=assert_floor,
  )
  fwd = single_vertex_fwd_ir(prof, specs=specs, use_l2_cs=use_l2_cs)
  inv = single_tile_inv_ir(prof, specs=specs)
  aux_ir = cold_preproc_and_bsgs_ir(prof, l3a_rows=l3a_rows)
  ram = compute_exact_ram_schedule(prof, edges_g1=edges_g1, nodes=nodes, n_fb_blocks=n_fb_blocks, l3a_rows=l3a_rows)
  surv_fracs = prob["surv_fracs"]
  sched = prob["sched"]
  both_set = sched["both_set"]
  M_g1 = len(edges_g1)
  M_max = len(surv_fracs)
  p_gate_frac = prob["p_gate_frac"]
  n_orb = HEADLINE_N
  cmq = prof.active_cmq14_ir(use_l2_cs=use_l2_cs)
  kcm_ir = prof.kummer_sd_ir() + 12 * cmq + 168
  cyclo_sqr_ir = prof.fp12_cyclo_sqr_ir()
  fp12_mul_ir = prof.fp12_lazy_mul_ir()
  half_mul_ir = fp12_mul_ir - 6 * prof.ir_add6 - 3 * prof.ir_v58_fp6_karat_sums
  y2_setup_ir = cyclo_sqr_ir + 6 * prof.ir_add6 + 3 * prof.ir_v58_fp6_karat_sums + prof.ir_v56_preeval_io
  l2_cert_ir_1v = (HEADLINE_D * prof.ir_v61_l2_norm_cert) if use_l2_cs else 0
  g0_root_step_ir = prof.comb_root_step_only_ir(joint_pair=prof.use_v60_joint_comb)
  fb_root_step_ir = prof.comb_root_step_only_ir(joint_pair=False)
  step_only_map = {
    "root": n_orb * g0_root_step_ir,
    "sqr": n_orb * (cyclo_sqr_ir + prof.ir_v56_ckpt_io),
    "mul": n_orb * (fp12_mul_ir + prof.ir_v56_ckpt_io),
    "b1": n_orb * (y2_setup_ir + half_mul_ir + prof.ir_v56_ckpt_io + prof.ir_v56_ckpt_copy_576b),
    "b2": n_orb * (half_mul_ir + prof.ir_v56_ckpt_io + prof.ir_v56_preeval_io),
  }
  kcm_1v_ir = n_orb * kcm_ir + l2_cert_ir_1v
  seen_ntt, seen_ckpt = set(), set()
  eF = Fraction(0)
  eConj = Fraction(0)
  billed_kcm_weight = Fraction(0)
  exp_run_leaf = Fraction(0)
  has_2_joint_roots = (prof.use_v60_joint_comb and len(nodes) >= 2 and nodes[0][3] == "root" and nodes[1][3] == "root")
  for m, (u, v) in enumerate(edges_g1):
    sm = surv_fracs[m]
    for x in (u, v):
      if x not in seen_ntt:
        seen_ntt.add(x)
        eF += sm
        if x in both_set:
          eConj += sm
        if x in seen_ckpt:
          exp_run_leaf += sm * (kcm_1v_ir + n_orb * prof.ir_v56_ckpt_copy_576b)
          billed_kcm_weight += sm
        else:
          exp_run_leaf += sm * kcm_1v_ir
          billed_kcm_weight += sm
          st = [x]
          while st:
            c = st.pop()
            if c not in seen_ckpt:
              seen_ckpt.add(c)
              exp_run_leaf += sm * step_only_map[nodes[c][3]]
              if has_2_joint_roots and c in (0, 1):
                other = 1 - c
                if other not in seen_ckpt:
                  seen_ckpt.add(other)
                  exp_run_leaf += sm * step_only_map["root"]
              for par in nodes[c][4]:
                if par not in seen_ckpt:
                  st.append(par)
  for k in range(M_max - M_g1):
    sm = surv_fracs[M_g1 + k]
    eF += 2 * sm
    billed_kcm_weight += 2 * sm
    exp_run_leaf += 2 * sm * (n_orb * fb_root_step_ir + kcm_1v_ir)
  assert billed_kcm_weight == eF, f"B-01 guard: billed_kcm_weight {billed_kcm_weight} != eF {eF}"
  N = HEADLINE_N_FULL
  P_proc = 1 << prof.hypercube_dim
  eM = sum(surv_fracs)
  ePrior = sum(Fraction(m) * surv_fracs[m] for m in range(M_max))
  conj_1v = prof.t_crt * (4 * prof.hop_ir_words(N) + ceil_div(N * prof.ir_v59_conj_rev_per2, 2) + P_proc * prof.ir_v59_conj_rev_pro)
  exp_fwd_ntt = eF * fwd["ntt"]
  exp_fwd_pro = eF * fwd["pro"]
  exp_fwd_rt = eF * fwd["route"] + eConj * conj_1v
  exp_inv_ntt = eM * inv["ntt"]
  exp_inv_pro = eM * inv["pro"]
  exp_inv_rt = eM * inv["route_ntt"]
  exp_crt_hash = eM * inv["crt_hash"]
  exp_shard_rt = eM * inv["shard_route"]
  intra_walk = (Fraction(1, 2) * eM * inv["scan_per_prior_frac"]) if prof.use_v56_chain_hash else Fraction(0)
  exp_dedup = eM * inv["sort_base"] + ePrior * inv["scan_per_prior_frac"] + intra_walk
  exp_preproc = Fraction(aux_ir["total"])
  exp_setup = Fraction(prof.ir_setup_val_final)
  exp_run_tot = (
    exp_run_leaf + exp_fwd_ntt + exp_fwd_pro + exp_fwd_rt
    + exp_inv_ntt + exp_inv_pro + exp_inv_rt + exp_crt_hash
    + exp_shard_rt + exp_dedup + exp_preproc + exp_setup
  )
  ir_stream = n_aux * IR_STREAM_SCAN_PER_ENTRY
  core_exp = Fraction(prof.ir_gate) + (Fraction(1) - p_gate_frac) * Fraction(prof.ir_setup_val_final) + p_gate_frac * exp_run_tot
  core_ir = ceil_div(core_exp.numerator, core_exp.denominator)
  total_ir = core_ir + ir_stream
  def _cceil(fr: Fraction) -> int:
    return ceil_div(fr.numerator, fr.denominator)
  comp_exp = {
    "fwd_leaf_v61_2m_dag_joint_comb_kummer_sd_cmq14": _cceil(p_gate_frac * exp_run_leaf),
    "fwd_ntt_v61_gt_pruned_dft25_split_c295_zero_shim": _cceil(p_gate_frac * exp_fwd_ntt),
    "inv_ntt_v61_zerobar_pw_tr8_dft25_inv6x_fold_inv12": _cceil(p_gate_frac * exp_inv_ntt),
    "ntt_per_call_prologues_and_groups": _cceil(p_gate_frac * (exp_fwd_pro + exp_inv_pro)),
    "bpc_route_ntt_3hop_and_4hop_conj": _cceil(p_gate_frac * (exp_fwd_rt + exp_inv_rt)),
    "explicit_crt14_p191_v61_fast_knuth5": _cceil(p_gate_frac * exp_crt_hash),
    "shard_route_4stage_ubfx": _cceil(p_gate_frac * exp_shard_rt),
    "chain_hash_o1_dedup_probe_insert": _cceil(p_gate_frac * exp_dedup),
    "cold_preproc_comb_twid_l2c_l5_l3a_p191tbl64_chzero_barriers_bsgs": _cceil(p_gate_frac * exp_preproc) + prof.ir_setup_val_final + prof.ir_gate,
    "aux_power_stream_scan": ir_stream,
  }
  return {
    "crt": crt, "div_info": div_info, "prob": prob, "fwd": fwd,
    "inv": inv, "aux_ir": aux_ir, "ram": ram,
    "eF_float": float(eF), "eConj_float": float(eConj), "eM_float": float(eM),
    "eLeaf_equiv_float": float(exp_run_leaf) / (n_orb * (g0_root_step_ir + kcm_ir)),
    "ir_stream_scan": ir_stream,
    "core_ir_without_stream": core_ir, "total_ir": total_ir,
    "score_track": math.log2(total_ir / C_REF), "comp_exp": comp_exp,
  }
def evaluate_headline(
  prof: CyclicCorrH4Profile = PROF_LS64,
  n_aux: int = SCORING_N,
  include_sensitivity: bool = True,
  assert_floor: bool = True,
) -> Dict:
  res = _evaluate_core(prof, n_aux=n_aux, assert_floor=assert_floor)
  prob = res["prob"]
  ram = res["ram"]
  total_ir = res["total_ir"]
  aux_bounds = certify_aux_power_negative_bounds(SCORING_N, CLAIM_SCORE) if SCORING_N > 0 else {}
  def _ceil6_log2(num: int, den: int) -> int:
    f = log2_upper_frac(num, den, prec_bits=48, scale_bits=160)
    return ceil_div(f.numerator * 1000000, f.denominator)
  prim_ceil6 = _ceil6_log2(total_ir, C_REF)
  g_cd = math.gcd(CLAIM_SCORE_NUM, CLAIM_SCORE_DEN)
  sc_n, sc_d = CLAIM_SCORE_NUM // g_cd, CLAIM_SCORE_DEN // g_cd
  score_ub_frac = log2_upper_frac(total_ir, C_REF, prec_bits=64, scale_bits=160)
  within_claim_exact = (
    score_ub_frac <= Fraction(CLAIM_SCORE_NUM, CLAIM_SCORE_DEN)
    and (certify_ratio_pow_le_pow2(total_ir, C_REF, sc_d, sc_n, prec_bits=256) if n_aux == SCORING_N else True)
  )
  preproc_run_ir = (
    res["aux_ir"]["comb_build"] + res["aux_ir"]["twid_build"]
    + res["aux_ir"]["priv_tbl_build"] + res["aux_ir"]["ch_zero_build"] + prof.ir_setup_val_final
  )
  ram_ceil6 = _ceil6_log2(ram["peak_bytes"], 1)
  node_ram_ceil6 = _ceil6_log2(ram["per_node_peak_bytes"], 1)
  preproc_ceil6 = _ceil6_log2(preproc_run_ir, C_REF)
  ram_ok = ram_ceil6 <= DECLARED_RAM_CEIL6_NUM and node_ram_ceil6 <= DECLARED_NODE_RAM_CEIL6_NUM and ram["per_node_fits_48bit_va"]
  pp_ok = preproc_ceil6 <= DECLARED_PREPROC_CEIL6_NUM
  sensitivity: Dict[str, Dict] = {}
  if include_sensitivity:
    rows = (
      ("primary_ls64_v61_d25x46_linf_eta095", PROF_LS64, 19, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("v61_d25x46_linf_eta090", PROF_LS64, 18, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("v61_d25x46_linf_eta100", PROF_LS64, 20, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("v61_d25x46_l2cs_det_eta095", PROF_LS64, 19, 20, False, True, True, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("track_a_v61_strict_linf_eta095", PROF_LS64, 19, 20, False, False, False, V61_TRACK_A_STRICT_EDGES, V61_2M_DAG_NODES),
      ("abl_v60_dag_on_v61_stack", PROF_LS64, 19, 20, False, True, False, V60_ALLSQR_12_EDGES, ALLSQR_12_DAG_NODES),
      ("abl_no_v61_dft25_gt", replace(PROF_LS64, use_v61_dft25_gt=False), 19, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("abl_no_v61_crt_fast", replace(PROF_LS64, use_v61_crt_fast=False), 19, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("abl_no_v61_dft25_inv6x", replace(PROF_LS64, use_v61_dft25_inv6x=False), 19, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("abl_no_v61_split_c295", replace(PROF_LS64, use_v61_split_c295=False), 19, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("abl_no_v61_cmq_fast", replace(PROF_LS64, use_v61_cmq_fast=False), 19, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("abl_no_joint_comb", replace(PROF_LS64, use_v60_joint_comb=False), 19, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("abl_no_v60_ntt_fused", replace(PROF_LS64, use_v60_ntt_fused=False), 19, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("abl_no_nonbipartite_k8x6_d25x46", replace(PROF_LS64, use_v60_joint_comb=False), 19, 20, False, True, False, BIP_CONTROL_EDGES, BIP_CONTROL_NODES),
      ("no_ls64_armv80_v61_d25x46_eta095", PROF_V80_SOA4, 19, 20, False, True, False, V61_2M_EDGES, V61_2M_DAG_NODES),
      ("zero_hsc_100pct_uncond_d25x46_v61", PROF_LS64, 19, 20, True, False, False, V61_2M_EDGES, V61_2M_DAG_NODES),
    )
    for lbl, p_cfg, en, ed, u_unc, u_df, u_l2, eg1, nds in rows:
      is_same = (lbl == "primary_ls64_v61_d25x46_linf_eta095" and prof == PROF_LS64)
      sr = res if is_same else _evaluate_core(
        p_cfg, n_aux=n_aux, eta_num=en, eta_den=ed,
        use_uncond_surv_for_ew=u_unc, use_full_deff=u_df, use_l2_cs=u_l2,
        edges_g1=eg1, nodes=nds, assert_floor=False,
      )
      sr_c6 = _ceil6_log2(sr["total_ir"], C_REF)
      sr_tib = ceil_div(sr["ram"]["per_node_peak_bytes"] * 1000, 1 << 40) / 1000.0
      sensitivity[lbl] = {
        "time_log2": sr_c6 / 1000000.0,
        "delta_vs_primary": round((sr_c6 - prim_ceil6) / 1000000.0, 6),
        "p_run_lb": sr["prob"]["p_run_lb_floor6"],
        "peak_node_tib": sr_tib,
        "total_ir_str": str(sr["total_ir"]),
      }
  breakdown_pct = {k: round(100.0 * v / total_ir, 4) for k, v in res["comp_exp"].items()}
  return {
    "track_id": TRACK_ID, "c_ref": C_REF, "scoring_n": n_aux,
    "claim_score_num": CLAIM_SCORE_NUM, "claim_score": CLAIM_SCORE,
    "exact_ceil6_num": prim_ceil6, "within_claim_exact": within_claim_exact,
    "d_log2": res["div_info"]["d_log2"], "pad_ratio": res["div_info"]["pad_ratio"],
    "frac_gt12": res["div_info"]["frac_gt12"], "frac_gt13": res["div_info"]["frac_gt13"],
    "crt_capacity_bits": res["crt"]["capacity_bits"],
    "crt_need_centered_bits": res["crt"]["need_centered_bits"],
    "crt_centered_headroom_bits": res["crt"]["centered_headroom_bits"],
    "fp12_cyclo_sqr_ir": prof.fp12_cyclo_sqr_ir(),
    "fp12_lazy_mul_ir": prof.fp12_lazy_mul_ir(),
    "kummer_sd_ir": prof.kummer_sd_ir(),
    "crt14_p191_v61_ir": prof.ir_v61_crt_p191_fast if prof.p191_tbl_active() else prof.ir_v59_crt_p191_fast,
    "eF_float": res["eF_float"], "eConj_float": res["eConj_float"],
    "eM_float": res["eM_float"], "eLeaf_equiv_float": res["eLeaf_equiv_float"],
    "total_ir_str": str(total_ir),
    "core_ir_without_stream_str": str(res["core_ir_without_stream"]),
    "ir_stream_scan_str": str(res["ir_stream_scan"]),
    "breakdown_exp_ir_str": {k: str(v) for k, v in res["comp_exp"].items()},
    "breakdown_pct": breakdown_pct,
    "l2c_l5_build_ir_str": str(res["aux_ir"]["l2c_l5_build"]),
    "l3a_v61_build_ir_str": str(res["aux_ir"]["l3a_v61_build"]),
    "v53_red384_build_ir_str": str(res["aux_ir"]["red384_build"]),
    "v61_fused_tw_build_ir_str": str(res["aux_ir"]["fused_tw_build"]),
    "v61_p191_tbl_build_ir_str": str(res["aux_ir"]["p191_tbl_build"]),
    "priv_tbl_build_ir_str": str(res["aux_ir"]["priv_tbl_build"]),
    "v56_ch_zero_build_ir_str": str(res["aux_ir"]["ch_zero_build"]),
    "l2c_bytes_node": ram["l2c_bytes_node"],
    "l5_bytes_node": ram["l5_bytes_node"],
    "l3a_v61_bytes_node": ram["l3a_v61_bytes_node"],
    "v61_all_priv_bytes_node": ram["v61_all_priv_bytes_node"],
    "v61_p191_bytes_node": ram["v61_p191_bytes_node"],
    "peak_ckpt_bytes_node": ram["peak_ckpt_bytes_node"],
    "peak_phase_label": ram["peak_phase_label"],
    "peak_tile_index": ram["peak_tile_index"],
    "per_node_fits_48bit_va": ram["per_node_fits_48bit_va"],
    "per_node_peak_tib_ceil3": ceil_div(ram["per_node_peak_bytes"] * 1000, 1 << 40) / 1000.0,
    "per_node_phase2_fwd_tib_ceil3": ceil_div(ram["per_node_phase2_fwd"] * 1000, 1 << 40) / 1000.0,
    "per_node_peak_log2_ceil6": node_ram_ceil6 / 1000000.0,
    "memory_log2_bytes_ceil6": ram_ceil6 / 1000000.0,
    "preprocessing_log2_ceil6": preproc_ceil6 / 1000000.0,
    "ram_preproc_within_claim_exact": bool(ram_ok and pp_ok),
    "per_node_phases_log2_ceil4": {
      "phase1_setup": round(math.log2(ram["per_node_phase1_setup"]), 4),
      "phase2_fwd": round(math.log2(ram["per_node_phase2_fwd"]), 4),
      "phase3_inv": round(math.log2(ram["per_node_phase3_inv"]), 4),
      "phase4_route": round(math.log2(ram["per_node_phase4_route"]), 4),
    },
    "K_gate_hex": prob["K_gate_hex"],
    "probability": {k: v for k, v in prob.items() if k not in ("sched", "surv_fracs", "surv_uncond", "p_run_lb_frac", "p_gate_frac", "p_succ_lb_frac")},
    "aux_power_bounds": aux_bounds,
    "sensitivity": sensitivity,
  }
if __name__ == "__main__":
  import json
  print(json.dumps(evaluate_headline(), indent=2, sort_keys=True))
