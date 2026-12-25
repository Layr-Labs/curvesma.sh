"""Analytical scalar ARMv8.7-A (+ls64) & pure ARMv8.0-A expected-work ledger, exact 4-phase
per-node RAM schedule (< 2^48 B/node with 0 B P191_TBL via V58-CRT14-NO-P191TBL, compact 640 B
Karatsuba comb, 4.00 TiB L3a_v58, 4.00 TiB chain_hash, 4,096 B/orb Side-B checkpoints), and full
Track B + Track A + L2_CS + no-LS64 + Zero-H-SC sensitivity matrix for BLS12-381 bls-v58-stacked."""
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
from ledger_prob import _build_disjoint_block_schedule
L3A_V58_BIAS = 4 << 60
L3A_V58_MAX_AMP_NUM = 235
L3A_V58_MAX_AMP_DEN = 100
def compute_l3a_v58_rows(specs: List[Tuple[int, int, int]]) -> int:
  tot = 0
  for _, q, _ in specs:
    max_amp = (L3A_V58_MAX_AMP_NUM * q) // L3A_V58_MAX_AMP_DEN
    assert max_amp < L3A_V58_BIAS
    hi_min = (L3A_V58_BIAS - max_amp) >> 31
    hi_max = (L3A_V58_BIAS + max_amp) >> 31
    tot += (1 << 31) + (hi_max - hi_min + 1)
  return tot
L2C_ROWS_NODE = 12 * (1 << 30) + (1 << 22)
L2C_BYTES_NODE = L2C_ROWS_NODE * 128
L3A_V58_ROWS_NODE = compute_l3a_v58_rows(CRT14_PRIME_SPECS)
L3A_V58_BYTES_NODE = L3A_V58_ROWS_NODE * 64
L3A_ROWS_NODE = L3A_V58_ROWS_NODE
L3A_BYTES_NODE = L3A_V58_BYTES_NODE
L5_N_CONSTS = 16
L5_ROWS_PER_CONST = 15 * (1 << 24) + (BLS_P >> 360) + 1
L5_ROWS_NODE = L5_N_CONSTS * L5_ROWS_PER_CONST
L5_BYTES_NODE = L5_ROWS_NODE * 64
V52_PRIV_TBL_BYTES_NODE = L2C_BYTES_NODE + L3A_V58_BYTES_NODE + L5_BYTES_NODE
RED384_TOP_ROWS = ((24 * BLS_P * BLS_P) >> (384 + 352)) + 16
RED384_BANK_ROWS = [1 << 32] * 11 + [RED384_TOP_ROWS]
RED384_TOTAL_ROWS = sum(RED384_BANK_ROWS)
RED384_BYTES_NODE = RED384_TOTAL_ROWS * 64
V58_FUSED_TW_PAIRS_NODE = HEADLINE_T_CRT * (
  12 * (1 << 15) * 2 + 12 * (1 << 29) * 2 + (1 << 15) + (1 << 15) * 2 + (1 << 27) * 2
)
V58_FUSED_TW_BYTES_NODE = V58_FUSED_TW_PAIRS_NODE * 16
V58_P191_TBL_BYTES_NODE = 0
V58_PRIV_TBL_BYTES_NODE = (
  V52_PRIV_TBL_BYTES_NODE + RED384_BYTES_NODE + V58_FUSED_TW_BYTES_NODE + V58_P191_TBL_BYTES_NODE
)
V56_CHAIN_HASH_HEAD_BYTES_NODE = CHAIN_HASH_B * 8
V56_CHAIN_HASH_NODE_BYTES = 16
V56_CKPT_A_BYTES_ORBIT = 576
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
  ir_twist_per8: int = 85
  ir_twist_pro: int = 24
  ir_prune_per8: int = 6
  ir_prune_pro: int = 5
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
  use_v58_kummer_fast: bool = True
  ir_v58_kummer_mul_const: int = 222
  ir_v58_kummer_dft6_pre: int = 417
  ir_v58_kummer_dft6_post: int = 135
  use_v58_cmq14_fast: bool = True
  ir_v58_cmq14_fast: int = 368
  use_v52_priv_tables: bool = True
  ir_tbld_cmq14: int = 97
  ir_tbld_modp6: int = 40
  ir_hash_p64_k18: int = 243
  use_v53_fused_tw: bool = True
  ir_v53_tw_gen_pair: int = 32
  ir_part_comb_resp640: int = 57
  use_v56_lazy_step_chain: bool = True
  ir_v56_ckpt_copy_576b: int = 35
  ir_v56_ckpt_io: int = 70
  ir_v56_preeval_io: int = 120
  use_v56_chain_hash: bool = True
  ir_v56_ch_base: int = 20
  ir_v56_ch_walk: int = 8
  ir_v56_ch_zero_per64B: int = 3
  ir_v56_ch_tag167_verify: int = 18
  use_v58_crt_p191_notbl: bool = True
  ir_v58_crt_p191_notbl: int = 725
  ir_v58_tbld_l3a_packq: int = 40
  ir_v55b_shoup_scale_per8: int = 29
  ir_v55b_shoup_scale_pro: int = 7
  ir_v58_r8_pro: int = 37
  ir_v58_r8_grp: int = 10
  ir_v58_6x_r8_ct_blk: int = 573
  ir_v58_6x_r8_gs_blk: int = 571
  ir_v58_5x_r8_ct_blk: int = 590
  ir_v58_5x_r8_gs_blk: int = 588
  ir_v58_6x_r8_ct_untw_blk: int = 379
  ir_v58_5x_r8_ct_untw_blk: int = 396
  ir_v58_6x_r8_gs_untw_blk: int = 379
  ir_v58_5x_r8_gs_untw_blk: int = 396
  ir_v58_r8_pruned_blk: int = 344
  ir_v58_r8_pruned_pro: int = 29
  ir_v58_r8_twl_pro: int = 23
  ir_v58_6x_r8_ct_twl: int = 73
  ir_v58_6x_r8_gs_twl: int = 74
  ir_v58_5x_r8_ct_twl: int = 75
  ir_v58_5x_r8_gs_twl: int = 75
  ir_v58_pw_r8_gs_twl: int = 119
  ir_v58_pw_r8_gs_twl_pro: int = 26
  ir_v56_r4_ct_tw_8x: int = 213
  ir_v56_r4_gs_tw: int = 212
  ir_v56_r4_tw_pro: int = 28
  ir_v58_dft3_safe_num: int = 167
  ir_v58_dft3_safe_den: int = 24
  ir_v58_dft3_safe_pro: int = 25
  ir_v58_dft12_num: int = 1006
  ir_v58_dft12_den: int = 96
  ir_v58_dft12_pro: int = 28
  ir_v58_dft11_num: int = 2282
  ir_v58_dft11_den: int = 88
  ir_v58_dft11_pro: int = 29
  ir_v58_dft19_num: int = 4697
  ir_v58_dft19_den: int = 152
  ir_v58_dft19_pro: int = 29
  ir_v56_fold_nobar_per8: int = 56
  ir_v56_fold_nobar_pro: int = 22
  ir_v56_transp8x8_stp_per64: int = 84
  ir_v56_transp8x8_stp_pro: int = 15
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
    return self.comb_elem_bytes
  def fp12_cyclo_sqr_ir(self) -> int:
    red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
    return self.ir_v58_cyclo_sqr_9x + self.ir_v58_cyclo_sqr_combine + red_ir
  def fp6_karat_no_red_ir(self) -> int:
    return 2 * self.ir_v58_fp6_karat_sums + 6 * self.ir_v58_fp2_mul_lazy + self.ir_v58_fp6_karat_combine
  def fp12_lazy_mul_ir(self) -> int:
    red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
    return 12 * self.ir_add6 + 3 * self.fp6_karat_no_red_ir() + self.ir_v53_fp12_glue_lazy12 + red_ir
  def kummer14_ir(self) -> int:
    if self.use_v58_kummer_fast:
      return (
        13 * self.ir_v58_kummer_mul_const
        + 2 * (self.ir_v58_kummer_dft6_pre + self.ir_v58_kummer_dft6_post)
        + 12 * self.ir_add6 + 8 * self.ir_sub6 + 4 * self.ir_halve6 + 80
      )
    return 14 * self.ir_mul_mont + 40 * self.ir_add6 + 24 * self.ir_sub6 + 4 * self.ir_halve6 + 120
  def comb_lookup_net_ir(self) -> int:
    coalesce_step = 4 * self.ir_radix16_pass + self.ir_coalesce16_dedup
    resp_words = self.active_comb_bytes() // 8
    return (
      4 * self.ir_hash_p64_k18 + 5 * coalesce_step
      + 4 * self.ir_part_comb_req16 + 4 * self.hop_ir_words(2) + 64
      + 4 * self.ir_part_comb_resp640 + 4 * self.hop_ir_words(resp_words) + 16
    )
  def comb_leaf_ir(self) -> int:
    cmq = self.ir_v58_cmq14_fast if self.use_v58_cmq14_fast else self.ir_cmq14
    return (
      self.ir_leaf_exp_recode + 4 * self.comb_lookup_net_ir()
      + 4 * 6 * self.ir_sub6 + 3 * self.fp12_lazy_mul_ir()
      + self.kummer14_ir() + 12 * cmq + 168
    )
  def lazy_step_a_ir(self, c_idx: int) -> int:
    if c_idx == 0:
      return self.comb_leaf_ir() + self.ir_v56_ckpt_io
    cmq = self.ir_v58_cmq14_fast if self.use_v58_cmq14_fast else self.ir_cmq14
    return self.fp12_cyclo_sqr_ir() + self.kummer14_ir() + 12 * cmq + 168 + self.ir_v56_ckpt_io
  def lazy_step_b_ir(self, e_idx: int) -> int:
    if e_idx == 0:
      return self.comb_leaf_ir() + self.ir_v56_ckpt_io
    cmq = self.ir_v58_cmq14_fast if self.use_v58_cmq14_fast else self.ir_cmq14
    kcm = self.kummer14_ir() + 12 * cmq + 168
    y2_setup = self.fp12_cyclo_sqr_ir() + 6 * self.ir_add6 + 3 * self.ir_v58_fp6_karat_sums + self.ir_v56_preeval_io
    half_mul = self.fp12_lazy_mul_ir() - 6 * self.ir_add6 - 3 * self.ir_v58_fp6_karat_sums
    if e_idx == 1:
      return y2_setup + half_mul + kcm + self.ir_v56_ckpt_io + self.ir_v56_ckpt_copy_576b
    if e_idx == 4:
      return y2_setup + half_mul + kcm + self.ir_v56_ckpt_io + self.ir_v56_ckpt_copy_576b + self.ir_v56_preeval_io
    if e_idx <= 8:
      return half_mul + kcm + self.ir_v56_ckpt_io + self.ir_v56_preeval_io
    return 2 * half_mul + kcm + self.ir_v56_ckpt_io + 2 * self.ir_v56_preeval_io
PROF_LS64 = CyclicCorrH4Profile()
PROF_V80_SOA4 = CyclicCorrH4Profile(
  is_v80=True, hop_num=657, hop_den=256,
  ir_twist_per8=91, ir_twist_pro=27, ir_prune_per8=12, ir_shrink_per8=27,
  ir_v53_red384_12x=2524, ir_v58_kummer_mul_const=276, ir_v58_cmq14_fast=449,
  ir_tbld_cmq14=115, ir_tbld_modp6=46, ir_part_comb_resp640=117,
  ir_v56_ckpt_copy_576b=89, ir_v56_ckpt_io=178, ir_v56_preeval_io=282,
  ir_v56_ch_zero_per64B=6,
  ir_v58_crt_p191_notbl=818,
  ir_v55b_shoup_scale_per8=35,
  ir_v58_6x_r8_ct_blk=693, ir_v58_6x_r8_gs_blk=691,
  ir_v58_5x_r8_ct_blk=710, ir_v58_5x_r8_gs_blk=708,
  ir_v58_6x_r8_ct_untw_blk=499, ir_v58_5x_r8_ct_untw_blk=516,
  ir_v58_6x_r8_gs_untw_blk=499, ir_v58_5x_r8_gs_untw_blk=516,
  ir_v58_r8_pruned_blk=443,
  ir_v58_6x_r8_ct_twl=85, ir_v58_6x_r8_gs_twl=86,
  ir_v58_5x_r8_ct_twl=87, ir_v58_5x_r8_gs_twl=87,
  ir_v58_pw_r8_gs_twl=134,
  ir_v56_r4_ct_tw_8x=255, ir_v56_r4_gs_tw=254,
  ir_v58_dft3_safe_num=191,
  ir_v58_dft12_num=128, ir_v58_dft12_den=12, ir_v58_dft12_pro=23,
  ir_v58_dft11_num=332, ir_v58_dft11_den=11, ir_v58_dft11_pro=20,
  ir_v58_dft19_num=823, ir_v58_dft19_den=19, ir_v58_dft19_pro=20,
  ir_v56_fold_nobar_per8=65, ir_v56_transp8x8_stp_per64=108,
)
PROF_OPTION_B_ZERO_EXTRA_RAM = CyclicCorrH4Profile(
  use_v58_cmq14_fast=False, use_v58_kummer_fast=False, use_v52_priv_tables=False,
  use_v53_fused_tw=False, use_v53_red384=False, use_v58_crt_p191_notbl=False,
)
def _r8_1d_ir(
  n_elems: int, stages: int, prof: CyclicCorrH4Profile, tier: str,
  gs: bool, untw: bool = False, pruned: bool = False, fused_pw: bool = False,
) -> Tuple[int, int, int]:
  """Exact call-inclusive 1D Radix-8 NTT body + prologue/group + call counts for stages in {12, 14, 15}."""
  n_tr = ceil_div(n_elems, 1 << stages)
  if tier == "5x":
    ct_b, gs_b = prof.ir_v58_5x_r8_ct_blk, prof.ir_v58_5x_r8_gs_blk
    ctu_b, gsu_b = prof.ir_v58_5x_r8_ct_untw_blk, prof.ir_v58_5x_r8_gs_untw_blk
    twl_c, twl_g = prof.ir_v58_5x_r8_ct_twl, prof.ir_v58_5x_r8_gs_twl
  else:
    ct_b, gs_b = prof.ir_v58_6x_r8_ct_blk, prof.ir_v58_6x_r8_gs_blk
    ctu_b, gsu_b = prof.ir_v58_6x_r8_ct_untw_blk, prof.ir_v58_6x_r8_gs_untw_blk
    twl_c, twl_g = prof.ir_v58_6x_r8_ct_twl, prof.ir_v58_6x_r8_gs_twl
  if stages == 12:
    grp_tot = 1 + 8 + 64
    if not gs:
      body = 3 * ceil_div(n_elems * ct_b, 64) + ceil_div(n_elems * twl_c, 8)
      pro = n_tr * (3 * prof.ir_v58_r8_pro + grp_tot * prof.ir_v58_r8_grp + prof.ir_v58_r8_twl_pro)
    else:
      bot = prof.ir_v58_pw_r8_gs_twl if fused_pw else twl_g
      bot_pro = prof.ir_v58_pw_r8_gs_twl_pro if fused_pw else prof.ir_v58_r8_twl_pro
      body = 3 * ceil_div(n_elems * gs_b, 64) + ceil_div(n_elems * bot, 8)
      pro = n_tr * (3 * prof.ir_v58_r8_pro + grp_tot * prof.ir_v58_r8_grp + bot_pro)
    return body, pro, 4 * n_tr
  if stages == 15:
    grp_tot = 1 + 8 + 64 + 512
    if not gs:
      if pruned:
        top_b = prof.ir_v58_r8_pruned_blk
        top_pro = prof.ir_v58_r8_pruned_pro
        grp_eff = 8 + 64 + 512
      else:
        top_b = ctu_b if untw else ct_b
        top_pro = prof.ir_v58_r8_pro
        grp_eff = grp_tot
      body = ceil_div(n_elems * top_b, 64) + 3 * ceil_div(n_elems * ct_b, 64) + ceil_div(n_elems * twl_c, 8)
      pro = n_tr * (top_pro + 3 * prof.ir_v58_r8_pro + grp_eff * prof.ir_v58_r8_grp + prof.ir_v58_r8_twl_pro)
    else:
      top_b = gsu_b if untw else gs_b
      bot = prof.ir_v58_pw_r8_gs_twl if fused_pw else twl_g
      bot_pro = prof.ir_v58_pw_r8_gs_twl_pro if fused_pw else prof.ir_v58_r8_twl_pro
      body = ceil_div(n_elems * top_b, 64) + 3 * ceil_div(n_elems * gs_b, 64) + ceil_div(n_elems * bot, 8)
      pro = n_tr * (4 * prof.ir_v58_r8_pro + grp_tot * prof.ir_v58_r8_grp + bot_pro)
    return body, pro, 5 * n_tr
  if stages == 14:
    grp_tot = 4 + 32 + 256
    r4_b = prof.ir_v56_r4_gs_tw if gs else prof.ir_v56_r4_ct_tw_8x
    main_b = gs_b if gs else ct_b
    bot_b = twl_g if gs else twl_c
    body = ceil_div(n_elems * r4_b, 32) + 3 * ceil_div(n_elems * main_b, 64) + ceil_div(n_elems * bot_b, 8)
    pro = n_tr * (prof.ir_v56_r4_tw_pro + 3 * prof.ir_v58_r8_pro + grp_tot * prof.ir_v58_r8_grp + prof.ir_v58_r8_twl_pro)
    return body, pro, 5 * n_tr
  raise ValueError(f"Unsupported 1D stages={stages}")
def _single_prime_fwd_ntt_ir(prof: CyclicCorrH4Profile, tier: str, is_side_b: bool) -> Tuple[int, int, int, int]:
  d = HEADLINE_D
  N = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
  P_proc = 1 << prof.hypercube_dim
  ftw = prof.use_v53_fused_tw
  ir_d19 = ceil_div(d * prof.ir_v58_dft19_num, prof.ir_v58_dft19_den)
  ir_d11 = ceil_div(d * prof.ir_v58_dft11_num, prof.ir_v58_dft11_den)
  ir_d12 = ceil_div(d * prof.ir_v58_dft12_num, prof.ir_v58_dft12_den)
  ir_d3 = ceil_div(N * prof.ir_v58_dft3_safe_num, prof.ir_v58_dft3_safe_den)
  ir_pre = ceil_div(d * prof.ir_shrink_per8, 8)
  pro_pre = P_proc * prof.ir_shrink_pro
  if is_side_b:
    ir_pre += ceil_div(N * prof.ir_v55b_shoup_scale_per8, 8)
    pro_pre += P_proc * prof.ir_v55b_shoup_scale_pro
  ir_prune = ceil_div((N // 2) * prof.ir_prune_per8, 8)
  tr_d = ceil_div(d * prof.ir_v56_transp8x8_stp_per64, 64)
  tr_n = ceil_div(N * prof.ir_v56_transp8x8_stp_per64, 64)
  tw_d = 0 if ftw else ceil_div(d * prof.ir_twist_per8, 8)
  tw_n = 0 if ftw else ceil_div(N * prof.ir_twist_per8, 8)
  bo1_u, po1_u, co1_u = _r8_1d_ir(d // 12, HEADLINE_N1_SA, prof, tier, gs=False, untw=True)
  bo1_t, po1_t, co1_t = _r8_1d_ir(11 * (d // 12), HEADLINE_N1_SA, prof, tier, gs=False, untw=False)
  bo1, po1, co1 = bo1_u + bo1_t, po1_u + po1_t, co1_u + co1_t
  bo2, po2, co2 = _r8_1d_ir(d, HEADLINE_N1_SB, prof, tier, gs=False)
  bp1, pp1, cp1 = _r8_1d_ir(N, HEADLINE_P_S1, prof, tier, gs=False, pruned=True)
  bp2a, pp2a, cp2a = _r8_1d_ir(N, HEADLINE_P_S2, prof, tier, gs=False)
  bp2b, pp2b, cp2b = _r8_1d_ir(N, HEADLINE_P_S3, prof, tier, gs=False)
  ir_ntt = (
    ir_d19 + ir_d11 + ir_d12 + ir_pre + 2 * tw_d + 2 * tr_d + bo1 + bo2
    + ir_prune + bp1 + 2 * tw_n + 2 * tr_n + bp2a + bp2b + ir_d3
  )
  pro_dfts = P_proc * (prof.ir_v58_dft19_pro + prof.ir_v58_dft11_pro + prof.ir_v58_dft12_pro + prof.ir_v58_dft3_safe_pro)
  pro_misc = P_proc * (prof.ir_prune_pro + 4 * prof.ir_v56_transp8x8_stp_pro + (0 if ftw else 4 * prof.ir_twist_pro))
  pro_ir = po1 + po2 + pp1 + pp2a + pp2b + pro_pre + pro_dfts + pro_misc
  return ir_ntt, pro_ir, co1 + co2 + cp1 + cp2a + cp2b, 3 * prof.hop_ir_words(d) + 2 * prof.hop_ir_words(N)
def _single_prime_inv_ntt_ir(prof: CyclicCorrH4Profile, tier: str) -> Tuple[int, int, int, int]:
  d = HEADLINE_D
  N = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
  P_proc = 1 << prof.hypercube_dim
  ftw = prof.use_v53_fused_tw
  ir_d19 = ceil_div(d * prof.ir_v58_dft19_num, prof.ir_v58_dft19_den)
  ir_d11 = ceil_div(d * prof.ir_v58_dft11_num, prof.ir_v58_dft11_den)
  ir_d12 = ceil_div(d * prof.ir_v58_dft12_num, prof.ir_v58_dft12_den)
  ir_d3 = ceil_div(N * prof.ir_v58_dft3_safe_num, prof.ir_v58_dft3_safe_den)
  ir_fold = ceil_div(d * prof.ir_v56_fold_nobar_per8, 8)
  ir_io1_sh = ceil_div(d * prof.ir_shrink_per8, 8)
  tr_d = ceil_div(d * prof.ir_v56_transp8x8_stp_per64, 64)
  tr_n = ceil_div(N * prof.ir_v56_transp8x8_stp_per64, 64)
  tw_d = 0 if ftw else ceil_div(d * prof.ir_twist_per8, 8)
  tw_n = 0 if ftw else ceil_div(N * prof.ir_twist_per8, 8)
  ip1b, ipp1b, cp1b = _r8_1d_ir(N, HEADLINE_P_S3, prof, tier, gs=True, fused_pw=True)
  ip1a, ipp1a, cp1a = _r8_1d_ir(N, HEADLINE_P_S2, prof, tier, gs=True)
  ip2, ipp2, cp2 = _r8_1d_ir(N, HEADLINE_P_S1, prof, tier, gs=True, untw=True)
  io2, ipo2, co2 = _r8_1d_ir(d, HEADLINE_N1_SB, prof, tier, gs=True)
  io1_u, ipo1_u, co1_u = _r8_1d_ir(d // 12, HEADLINE_N1_SA, prof, tier, gs=True, untw=True)
  io1_t, ipo1_t, co1_t = _r8_1d_ir(11 * (d // 12), HEADLINE_N1_SA, prof, tier, gs=True, untw=False)
  io1, ipo1, co1 = io1_u + io1_t, ipo1_u + ipo1_t, co1_u + co1_t
  ir_ntt = (
    2 * tr_n + 2 * tw_n + ip1b + ip1a + ip2 + ir_d3 + ir_fold
    + 2 * tr_d + 2 * tw_d + io2 + io1 + ir_io1_sh + ir_d19 + ir_d11 + ir_d12
  )
  pro_dfts = P_proc * (prof.ir_v58_dft19_pro + prof.ir_v58_dft11_pro + prof.ir_v58_dft12_pro + prof.ir_v58_dft3_safe_pro)
  pro_misc = P_proc * (
    prof.ir_v56_fold_nobar_pro + prof.ir_shrink_pro + 4 * prof.ir_v56_transp8x8_stp_pro
    + (0 if ftw else 4 * prof.ir_twist_pro)
  )
  pro_ir = ipp1b + ipp1a + ipp2 + ipo2 + ipo1 + pro_dfts + pro_misc
  return ir_ntt, pro_ir, cp1b + cp1a + cp2 + co2 + co1, 2 * prof.hop_ir_words(N) + 3 * prof.hop_ir_words(d)
def single_vertex_fwd_ir(prof: CyclicCorrH4Profile, is_side_b: bool = False, tiers: Tuple[int, int] = (V58_N_5X, V58_N_6X)) -> Dict[str, int]:
  n5, n6 = tiers
  ntt_t = pro_t = calls_t = route_t = 0
  for tier, cnt in (("5x", n5), ("6x", n6)):
    if cnt == 0:
      continue
    n1, p1, c1, r1 = _single_prime_fwd_ntt_ir(prof, tier, is_side_b=is_side_b)
    ntt_t += cnt * n1
    pro_t += cnt * p1
    calls_t += cnt * c1
    route_t += cnt * r1
  ir_leaf = HEADLINE_N * prof.comb_leaf_ir()
  return {"leaf": ir_leaf, "ntt": ntt_t, "pro": pro_t, "fast_calls_total": calls_t, "route": route_t, "total": ir_leaf + ntt_t + pro_t + route_t}
def single_tile_inv_ir(prof: CyclicCorrH4Profile, tiers: Tuple[int, int] = (V58_N_5X, V58_N_6X)) -> Dict:
  d = HEADLINE_D
  P_proc = 1 << prof.hypercube_dim
  n5, n6 = tiers
  ntt_t = pro_t = calls_t = route_t = 0
  for tier, cnt in (("5x", n5), ("6x", n6)):
    if cnt == 0:
      continue
    n1, p1, c1, r1 = _single_prime_inv_ntt_ir(prof, tier)
    ntt_t += cnt * n1
    pro_t += cnt * p1
    calls_t += cnt * c1
    route_t += cnt * r1
  ir_crt_hash = d * (prof.ir_v58_crt_p191_notbl if prof.use_v58_crt_p191_notbl else (prof.ir_crt14 + 2 * prof.ir_hash_p64_k18))
  ir_shard_route = d * (4 * prof.ir_part32 + 4 * prof.hop_ir_words(4))
  knuth_mult = KNUTH5_COND_MULT if prof.use_v58_crt_p191_notbl else Fraction(1)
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
def cold_preproc_and_bsgs_ir(prof: CyclicCorrH4Profile, l3a_rows: int = L3A_V58_ROWS_NODE) -> Dict[str, int]:
  P_proc = 1 << prof.hypercube_dim
  top_entries = ceil_div(BLS_R, 1 << 193)
  comb_entries_2base = 2 * (3 * (1 << 63) + top_entries)
  resp_words = prof.active_comb_bytes() // 8
  comb_scatter = 4 * prof.ir_hash_p64_k18 + 4 * prof.ir_part_comb_resp640 + 4 * prof.hop_ir_words(resp_words) + 64
  ir_comb_build = (comb_entries_2base + 2 * 4 * 256 * P_proc) * prof.fp12_lazy_mul_ir() + comb_entries_2base * comb_scatter
  ir_twid_build = P_proc * prof.t_crt * 3 * (1 << 18) * prof.ir_v53_tw_gen_pair
  ir_barriers = prof.n_global_barriers * prof.hamming_s * prof.ir_hop_barrier * P_proc
  bsgs_step = 2 * (4 * prof.comb_lookup_net_ir() + 3 * prof.fp12_lazy_mul_ir()) + prof.fp12_lazy_mul_ir() + 23 * prof.ir_mul_mont
  ir_bsgs_wc = HEADLINE_VERIFY_CAP * 2 * (1 << HEADLINE_BSGS_MBABY_LOG2) * bsgs_step
  ir_l2c_l5_build = 0
  ir_l3a_build = 0
  if prof.use_v52_priv_tables:
    ir_l2c_l5_build = P_proc * (L2C_ROWS_NODE * prof.ir_tbld_cmq14 + (L5_ROWS_NODE * prof.ir_tbld_modp6 if prof.use_v58_kummer_fast else 0))
    ir_l3a_build = P_proc * l3a_rows * prof.ir_v58_tbld_l3a_packq if prof.use_v58_crt_p191_notbl else 0
  ir_v52_priv_build = ir_l2c_l5_build + ir_l3a_build
  ir_red384_build = (P_proc * RED384_TOTAL_ROWS * prof.ir_tbld_modp6) if prof.use_v53_red384 else 0
  ir_fused_tw_build = (P_proc * V58_FUSED_TW_PAIRS_NODE * prof.ir_v53_tw_gen_pair) if prof.use_v53_fused_tw else 0
  ir_p191_tbl_build = 0
  ir_priv_tbl_build = ir_v52_priv_build + ir_red384_build + ir_fused_tw_build + ir_p191_tbl_build
  ir_ch_zero_build = (P_proc * (CHAIN_HASH_B // 8) * prof.ir_v56_ch_zero_per64B) if prof.use_v56_chain_hash else 0
  return {
    "comb_build": ir_comb_build, "twid_build": ir_twid_build,
    "l2c_l5_build": ir_l2c_l5_build, "l3a_v58_build": ir_l3a_build, "v52_priv_build": ir_v52_priv_build,
    "red384_build": ir_red384_build, "fused_tw_build": ir_fused_tw_build, "p191_tbl_build": ir_p191_tbl_build,
    "priv_tbl_build": ir_priv_tbl_build, "ch_zero_build": ir_ch_zero_build,
    "barriers": ir_barriers, "bsgs_wc": ir_bsgs_wc,
    "total": ir_comb_build + ir_twid_build + ir_priv_tbl_build + ir_ch_zero_build + ir_barriers + ir_bsgs_wc,
  }
def compute_exact_ram_schedule(
  prof: CyclicCorrH4Profile,
  edges: Tuple[Tuple[int, int], ...] = V58_SCHEDULE_EDGES,
  chain_members_u: Dict[int, List[int]] | None = None,
  chain_members_v: Dict[int, List[int]] | None = None,
  l3a_rows: int = L3A_V58_ROWS_NODE,
) -> Dict:
  d = HEADLINE_D
  N = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
  P_proc = 1 << prof.hypercube_dim
  sched = analyze_bipartite_schedule(edges, d=d)
  top_entries = ceil_div(BLS_R, 1 << 193)
  comb_entries_2base = 2 * (3 * (1 << 63) + top_entries)
  comb_b = prof.active_comb_bytes()
  cap_comb_tbl_node = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_2base, P_proc), 100)
  comb_bytes_node = cap_comb_tbl_node * comb_b + (1 << 20) * 16
  twid_bytes_node = prof.t_crt * 3 * (1 << 18) * 16
  edge_ring_node = prof.hamming_s * prof.hamming_R * 2 * prof.edge_ring_bytes
  l3a_bytes = (l3a_rows * 64) if (prof.use_v52_priv_tables and prof.use_v58_crt_p191_notbl) else 0
  v52_priv_b = (L2C_BYTES_NODE + l3a_bytes + (L5_BYTES_NODE if prof.use_v58_kummer_fast else 0)) if prof.use_v52_priv_tables else 0
  red384_b = RED384_BYTES_NODE if prof.use_v53_red384 else 0
  ftw_b = V58_FUSED_TW_BYTES_NODE if prof.use_v53_fused_tw else 0
  p191_b = V58_P191_TBL_BYTES_NODE
  all_priv_b = v52_priv_b + red384_b + ftw_b + p191_b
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
  ckpt_a_b = leaves_per_node * V56_CKPT_A_BYTES_ORBIT
  ckpt_b_b = leaves_per_node * V56_CKPT_B_BYTES_ORBIT
  first_u: Dict[int, int] = {}
  first_v: Dict[int, int] = {}
  for m, (u, v) in enumerate(edges):
    first_u.setdefault(u, m)
    first_v.setdefault(v, m)
  peak_p2 = peak_p3 = peak_p4 = peak_ckpt = 0
  peak_p2_m = peak_p3_m = 0
  for m in range(len(edges)):
    extra_c = 0
    if prof.use_v56_lazy_step_chain:
      if chain_members_u:
        for mems in chain_members_u.values():
          if len(mems) > 1 and min(first_u[u] for u in mems) <= m < max(first_u[u] for u in mems):
            extra_c += ckpt_a_b
      if chain_members_v:
        for mems in chain_members_v.values():
          if len(mems) > 1 and min(first_v[v] for v in mems) <= m < max(first_v[v] for v in mems):
            extra_c += ckpt_b_b
    else:
      pend = 0
      if chain_members_u:
        for mems in chain_members_u.values():
          if min(first_u[u] for u in mems) <= m:
            pend += sum(1 for u in mems if first_u[u] > m)
      if chain_members_v:
        for mems in chain_members_v.values():
          if min(first_v[v] for v in mems) <= m:
            pend += sum(1 for v in mems if first_v[v] > m)
      extra_c = pend * raw_vtx_node
    peak_ckpt = max(peak_ckpt, extra_c)
    stored = (m + 1) * (tile_shard_node + ch_pool_per_tile)
    p2 = static_node + stored + sched["live_during"][m] * vtx_freq_node + extra_c + leaf_buf_node
    p3 = static_node + stored + sched["live_during"][m] * vtx_freq_node + extra_c + inv_scratch_node
    p4 = static_node + stored + sched["live_after"][m] * vtx_freq_node + extra_c + route_scratch_node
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
    "twid_bytes_node": twid_bytes_node, "l3a_v58_bytes_node": l3a_bytes,
    "v58_all_priv_bytes_node": all_priv_b, "v58_p191_bytes_node": p191_b,
    "v56_ch_head_bytes_node": ch_head_b, "v56_ch_pool_total_bytes_node": len(edges) * ch_pool_per_tile,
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
  blocks: Tuple[Tuple[Tuple[int, int], ...], ...] = V58_BLOCK_DEFS,
  part_u_g1: Tuple[int, ...] | None = V58_PART_U_G1,
  part_v_g1: Tuple[int, ...] | None = V58_PART_V_G1,
  use_full_deff: bool = True,
  use_l2_cs: bool = False,
  assert_floor: bool = True,
) -> Dict:
  specs = CRT14_L2CS_PRIME_SPECS if use_l2_cs else CRT14_PRIME_SPECS
  tiers = (0, 14) if use_l2_cs else (V58_N_5X, V58_N_6X)
  l3a_rows = compute_l3a_v58_rows(specs)
  crt = verify_crt14_primes(specs=specs, step=HEADLINE_CRT_STEP, d=HEADLINE_D, exp_counts=tiers, use_l2_cs=use_l2_cs)
  div_info = verify_r_minus_1_and_headline()
  prob = certify_v58_uncond_fixu_probability(
    d=HEADLINE_D, blocks=blocks, part_u_g1=part_u_g1, part_v_g1=part_v_g1,
    use_m4_bp=False, use_fused_p191_horner=prof.use_v58_crt_p191_notbl,
    use_knuth5_cond=prof.use_v58_crt_p191_notbl,
    use_uncond_surv_for_ew=use_uncond_surv_for_ew, use_full_deff=use_full_deff,
    eta_num=eta_num, eta_den=eta_den, assert_floor=assert_floor,
  )
  all_edges, _ = _build_disjoint_block_schedule(blocks)
  M_max = len(all_edges)
  fwd_a = single_vertex_fwd_ir(prof, is_side_b=False, tiers=tiers)
  fwd_b = single_vertex_fwd_ir(prof, is_side_b=True, tiers=tiers)
  inv = single_tile_inv_ir(prof, tiers=tiers)
  aux_ir = cold_preproc_and_bsgs_ir(prof, l3a_rows=l3a_rows)
  cm_u, cm_v = prob["chain_members_u"], prob["chain_members_v"]
  ram = compute_exact_ram_schedule(prof, all_edges, cm_u, cm_v, l3a_rows=l3a_rows)
  surv_fracs = prob["surv_fracs"]
  step_f_a, step_f_b = prob["sched"]["step_f_a"], prob["sched"]["step_f_b"]
  p_gate_frac = prob["p_gate_frac"]
  first_u: Dict[int, int] = {}
  first_v: Dict[int, int] = {}
  for m, (u, v) in enumerate(all_edges):
    first_u.setdefault(u, m)
    first_v.setdefault(v, m)
  n_orb = HEADLINE_N
  l2_cert_ir_1v = (HEADLINE_D * 10) if use_l2_cs else 0
  exp_run_leaf = Fraction(0)
  if prof.use_v56_lazy_step_chain and (part_u_g1 is not None or part_v_g1 is not None):
    for mems in cm_u.values():
      for c_idx, u in enumerate(sorted(mems, key=lambda x: first_u[x])):
        exp_run_leaf += surv_fracs[first_u[u]] * (n_orb * prof.lazy_step_a_ir(c_idx) + l2_cert_ir_1v)
    for mems in cm_v.values():
      for e_idx, v in enumerate(sorted(mems, key=lambda x: first_v[x])):
        exp_run_leaf += surv_fracs[first_v[v]] * (n_orb * prof.lazy_step_b_ir(e_idx) + l2_cert_ir_1v)
  else:
    for mems in cm_u.values():
      for u in mems:
        exp_run_leaf += surv_fracs[first_u[u]] * (n_orb * prof.comb_leaf_ir() + l2_cert_ir_1v)
    for mems in cm_v.values():
      for v in mems:
        exp_run_leaf += surv_fracs[first_v[v]] * (n_orb * prof.comb_leaf_ir() + l2_cert_ir_1v)
  eF_a = sum(Fraction(step_f_a[m]) * surv_fracs[m] for m in range(M_max))
  eF_b = sum(Fraction(step_f_b[m]) * surv_fracs[m] for m in range(M_max))
  eM = sum(surv_fracs)
  ePrior = sum(Fraction(m) * surv_fracs[m] for m in range(M_max))
  exp_fwd_ntt = eF_a * fwd_a["ntt"] + eF_b * fwd_b["ntt"]
  exp_fwd_pro = eF_a * fwd_a["pro"] + eF_b * fwd_b["pro"]
  exp_fwd_rt = eF_a * fwd_a["route"] + eF_b * fwd_b["route"]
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
  ew_run_total_ir = ceil_div(exp_run_tot.numerator, exp_run_tot.denominator)
  ir_stream = n_aux * IR_STREAM_SCAN_PER_ENTRY
  core_exp = Fraction(prof.ir_gate) + (Fraction(1) - p_gate_frac) * Fraction(prof.ir_setup_val_final) + p_gate_frac * exp_run_tot
  core_ir = ceil_div(core_exp.numerator, core_exp.denominator)
  total_ir = core_ir + ir_stream
  def _cceil(fr: Fraction) -> int:
    return ceil_div(fr.numerator, fr.denominator)
  comp_exp = {
    "fwd_leaf_v58_karat640_cyclo_kummer_cmq14": _cceil(p_gate_frac * exp_run_leaf),
    "fwd_ntt_d209_3_dft19_11_12_r8_r4_dft3_shoup": _cceil(p_gate_frac * exp_fwd_ntt),
    "inv_ntt_d209_3_pw_r8_dft3_fold_r4_r8_dft19_11_12": _cceil(p_gate_frac * exp_inv_ntt),
    "ntt_per_call_prologues_and_groups": _cceil(p_gate_frac * (exp_fwd_pro + exp_inv_pro)),
    "bpc_route_ntt_3hop_2hop": _cceil(p_gate_frac * (exp_fwd_rt + exp_inv_rt)),
    "explicit_crt14_p191_notbl_knuth5": _cceil(p_gate_frac * exp_crt_hash),
    "shard_route_4stage_ubfx": _cceil(p_gate_frac * exp_shard_rt),
    "chain_hash_o1_dedup_probe_insert": _cceil(p_gate_frac * exp_dedup),
    "cold_preproc_comb_twid_l3av58_chzero_barriers_bsgs": _cceil(p_gate_frac * exp_preproc) + prof.ir_setup_val_final + prof.ir_gate,
    "aux_power_stream_scan": ir_stream,
  }
  return {
    "crt": crt, "div_info": div_info, "prob": prob, "fwd_a": fwd_a, "fwd_b": fwd_b,
    "inv": inv, "aux_ir": aux_ir, "ram": ram,
    "eF_float": float(eF_a + eF_b), "eM_float": float(eM),
    "eLeaf_equiv_float": float(exp_run_leaf) / (n_orb * prof.comb_leaf_ir()),
    "ew_run_total_ir": ew_run_total_ir, "ir_stream_scan": ir_stream,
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
      ("primary_ls64_v58_d209_linf_eta095", PROF_LS64, 19, 20, False, True, False, V58_BLOCK_DEFS, V58_PART_U_G1, V58_PART_V_G1),
      ("v58_d209_linf_eta090", PROF_LS64, 18, 20, False, True, False, V58_BLOCK_DEFS, V58_PART_U_G1, V58_PART_V_G1),
      ("v58_d209_linf_eta100", PROF_LS64, 20, 20, False, True, False, V58_BLOCK_DEFS, V58_PART_U_G1, V58_PART_V_G1),
      ("v58_d209_l2cs_det_eta095", PROF_LS64, 19, 20, False, True, True, V58_BLOCK_DEFS, V58_PART_U_G1, V58_PART_V_G1),
      ("track_a_d209_strict_linf_eta095", PROF_LS64, 19, 20, False, False, False, V58_STRICT_BLOCK_DEFS, V58_PART_U_G1, V58_PART_V_G1),
      ("no_ls64_armv80_v58_d209_eta095", PROF_V80_SOA4, 19, 20, False, True, False, V58_BLOCK_DEFS, V58_PART_U_G1, V58_PART_V_G1),
      ("no_ls64_armv80_v58_d209_eta090", PROF_V80_SOA4, 18, 20, False, True, False, V58_BLOCK_DEFS, V58_PART_U_G1, V58_PART_V_G1),
      ("v58_no_chain_hash_radix_fallback", replace(PROF_LS64, use_v56_chain_hash=False), 19, 20, False, True, False, V58_BLOCK_DEFS, V58_PART_U_G1, V58_PART_V_G1),
      ("option_b_zero_extra_ram", PROF_OPTION_B_ZERO_EXTRA_RAM, 19, 20, False, True, False, V58_BLOCK_DEFS, V58_PART_U_G1, V58_PART_V_G1),
      ("zero_hsc_100pct_uncond_d209_v58", PROF_LS64, 19, 20, True, False, False, V58_BLOCK_DEFS, None, None),
    )
    for lbl, p_cfg, en, ed, u_unc, u_df, u_l2, blks, pu, pv in rows:
      is_same = (lbl == "primary_ls64_v58_d209_linf_eta095" and prof == PROF_LS64)
      sr = res if is_same else _evaluate_core(
        p_cfg, n_aux=n_aux, eta_num=en, eta_den=ed,
        use_uncond_surv_for_ew=u_unc, use_full_deff=u_df, use_l2_cs=u_l2,
        blocks=blks, part_u_g1=pu, part_v_g1=pv, assert_floor=False,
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
    "crt_capacity_bits": res["crt"]["capacity_bits"],
    "crt_need_centered_bits": res["crt"]["need_centered_bits"],
    "crt_centered_headroom_bits": res["crt"]["centered_headroom_bits"],
    "fp12_cyclo_sqr_ir": prof.fp12_cyclo_sqr_ir(),
    "fp12_lazy_mul_ir": prof.fp12_lazy_mul_ir(),
    "kummer14_ir": prof.kummer14_ir(),
    "crt14_p191_notbl_ir": prof.ir_v58_crt_p191_notbl,
    "eF_float": res["eF_float"], "eM_float": res["eM_float"],
    "eLeaf_equiv_float": res["eLeaf_equiv_float"],
    "total_ir_str": str(total_ir),
    "core_ir_without_stream_str": str(res["core_ir_without_stream"]),
    "ir_stream_scan_str": str(res["ir_stream_scan"]),
    "breakdown_exp_ir_str": {k: str(v) for k, v in res["comp_exp"].items()},
    "breakdown_pct": breakdown_pct,
    "l2c_l5_build_ir_str": str(res["aux_ir"]["l2c_l5_build"]),
    "l3a_v58_build_ir_str": str(res["aux_ir"]["l3a_v58_build"]),
    "v53_red384_build_ir_str": str(res["aux_ir"]["red384_build"]),
    "v58_fused_tw_build_ir_str": str(res["aux_ir"]["fused_tw_build"]),
    "v58_p191_tbl_build_ir_str": str(res["aux_ir"]["p191_tbl_build"]),
    "priv_tbl_build_ir_str": str(res["aux_ir"]["priv_tbl_build"]),
    "v56_ch_zero_build_ir_str": str(res["aux_ir"]["ch_zero_build"]),
    "l3a_v58_bytes_node": ram["l3a_v58_bytes_node"],
    "v58_all_priv_bytes_node": ram["v58_all_priv_bytes_node"],
    "v58_p191_bytes_node": ram["v58_p191_bytes_node"],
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
    "probability": {k: v for k, v in prob.items() if k not in ("sched", "surv_fracs", "surv_uncond", "chain_members_u", "chain_members_v", "p_run_lb_frac", "p_gate_frac", "p_succ_lb_frac")},
    "aux_power_bounds": aux_bounds,
    "sensitivity": sensitivity,
  }
if __name__ == "__main__":
  import json
  print(json.dumps(evaluate_headline(), indent=2, sort_keys=True))
