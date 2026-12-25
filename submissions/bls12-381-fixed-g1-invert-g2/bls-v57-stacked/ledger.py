"""Analytical scalar ARMv8.7-A (+ls64) & pure ARMv8.0-A expected-work ledger, exact 4-phase
per-node RAM schedule (< 2^48 B/node incl. L3a_v57 +2.56 TiB unbarretted CRT14 + 1.50 TiB P191 +
4.00 TiB chain_hash + 4,096 B/orb Side-B checkpoints), and full Track B + Track A sensitivity
matrix for BLS12-381 bls-v57-stacked on P = 2^48 H(4, 4096) nodes."""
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
L3A_V57_BIAS = 5 << 60
def compute_l3a_v57_rows(specs: List[Tuple[int, int, int]]) -> int:
  tot = 0
  for _, q, _ in specs:
    max_amp = int(2.80 * q)
    hi_min = (L3A_V57_BIAS - max_amp) >> 31
    hi_max = (L3A_V57_BIAS + max_amp) >> 31
    tot += (1 << 31) + (hi_max - hi_min + 1)
  return tot
L2C_ROWS_NODE = 12 * (1 << 30) + (1 << 22)
L2C_BYTES_NODE = L2C_ROWS_NODE * 128
L3A_V57_ROWS_NODE = compute_l3a_v57_rows(CRT14_PRIME_SPECS)
L3A_V57_BYTES_NODE = L3A_V57_ROWS_NODE * 64
L3A_ROWS_NODE = L3A_V57_ROWS_NODE
L3A_BYTES_NODE = L3A_V57_BYTES_NODE
L5_N_CONSTS = 16
L5_ROWS_PER_CONST = 15 * (1 << 24) + (BLS_P >> 360) + 1
L5_ROWS_NODE = L5_N_CONSTS * L5_ROWS_PER_CONST
L5_BYTES_NODE = L5_ROWS_NODE * 64
V52_PRIV_TBL_BYTES_NODE = L2C_BYTES_NODE + L3A_V57_BYTES_NODE + L5_BYTES_NODE
RED384_TOP_ROWS = ((24 * BLS_P * BLS_P) >> (384 + 352)) + 16
RED384_BANK_ROWS = [1 << 32] * 11 + [RED384_TOP_ROWS]
RED384_TOTAL_ROWS = sum(RED384_BANK_ROWS)
RED384_BYTES_NODE = RED384_TOTAL_ROWS * 64
V57_FUSED_TW_PAIRS_NODE = HEADLINE_T_CRT * (
  12 * (1 << 17) * 2 + 12 * (1 << 29) * 2 + (1 << 15) + (1 << 15) * 2 + (1 << 28) * 2
)
V57_FUSED_TW_BYTES_NODE = V57_FUSED_TW_PAIRS_NODE * 16
D15_FUSED_TW_PAIRS_NODE = HEADLINE_T_CRT * (
  12 * (1 << 16) * 2 + 12 * (1 << 30) * 2 + (1 << 17) + (1 << 17) * 2 + (1 << 28) * 2
)
V56_FUSED_TW_PAIRS_NODE = V57_FUSED_TW_PAIRS_NODE
V56_P191_TBL_ROWS_NODE = 12 * (1 << 32)
V56_P191_TBL_BYTES_NODE = V56_P191_TBL_ROWS_NODE * 32
V57_PRIV_TBL_BYTES_NODE = (
  V52_PRIV_TBL_BYTES_NODE + RED384_BYTES_NODE + V57_FUSED_TW_BYTES_NODE + V56_P191_TBL_BYTES_NODE
)
V56_PRIV_TBL_BYTES_NODE = V57_PRIV_TBL_BYTES_NODE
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
  comb_elem_bytes: int = 1024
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
  ir_r2_top_gs_per16es: int = 64
  ir_r2_top_gs_pro: int = 25
  ir_dft12_per12: int = 128
  ir_dft12_pro: int = 23
  ir_twist_per8: int = 85
  ir_twist_pro: int = 24
  ir_prune_per8: int = 6
  ir_prune_pro: int = 5
  ir_shrink_per8: int = 21
  ir_shrink_pro: int = 6
  ir_mont_red6: int = 210
  ir_mul_mont: int = 386
  ir_fp2_mul_lazy: int = 653
  ir_add6: int = 31
  ir_sub6: int = 26
  ir_halve6: int = 31
  ir_cmq14: int = 626
  ir_leaf_exp_recode: int = 224
  ir_crt14: int = 795
  use_v52_fp12_toom3: bool = True
  ir_fp6_eval: int = 301
  ir_fp6_interp: int = 1156
  use_v52_cmq14_l2c: bool = True
  ir_cmq14_l2c: int = 423
  use_v52_kummer13: bool = True
  ir_kummer_mul_const: int = 248
  use_v52_priv_tables: bool = True
  ir_tbld_cmq14: int = 97
  ir_tbld_modp6: int = 40
  use_v52_comb_k18: bool = True
  ir_hash_p64_k18: int = 243
  use_v53_fused_tw: bool = True
  use_v53_lazy12_glue: bool = True
  use_v53_red384: bool = True
  use_v54_toom3_comb: bool = True
  ir_v53_r2_ct_shrink: int = 64
  ir_v53_r2_ct_shrink_pro: int = 19
  ir_v53_tw_gen_pair: int = 32
  ir_v53_fp12_glue_lazy12: int = 659
  ir_v53_red384_12x: int = 2020
  ir_v54_toom3_5pt_addsub: int = 318
  ir_v54_fp12_glue_neg: int = 749
  ir_part_comb_resp1024: int = 80
  ir_v55_cyclo_sqr_body: int = 5791
  use_v56_lazy_step_chain: bool = True
  ir_v56_ckpt_copy_576b: int = 35
  ir_v56_ckpt_io: int = 70
  ir_v56_preeval_io: int = 102
  use_v56_chain_hash: bool = True
  ir_v56_ch_base: int = 20
  ir_v56_ch_walk: int = 8
  ir_v56_ch_zero_per64B: int = 3
  ir_v56_ch_tag167_verify: int = 18
  use_v57_crt_p191_knuth: bool = True
  ir_v57_crt_p191_knuth: int = 712     # _explicit_crt14_p191_knuth_nobar_v57_ls64_asm (31 ls64 -> 805 v8.0-A!)
  ir_v57_tbld_l3a_packq: int = 38      # _tbld_l3a_packq_v57_step_asm (0 ls64!)
  ir_v56_tbld_p191: int = 22
  ir_v55b_shoup_scale_per8: int = 29
  ir_v55b_shoup_scale_pro: int = 7
  use_v57_ct_stage0: bool = True
  ir_v57_5x_r16_ct_stage0_blk: int = 1559  # _ntt60_v57_5x_r16_ct_4bar_ls64_asm (112 ls64 -> 1895 v8.0-A!)
  ir_v57_dft11_5x_num: int = 2311          # R2 smulh-floor-safe centered DFT_11 (2,311/88 LS64; 335/11 v8.0-A!)
  ir_v57_dft11_den: int = 88
  ir_v57_dft11_pro: int = 27
  ir_v56_r16_grp: int = 10
  ir_v56_r16_pro: int = 32
  ir_v56_5x_r16_ct_blk: int = 1623
  ir_v56_8x_r16_ct_blk: int = 1559
  ir_v56_20x_r16_ct_blk: int = 1491
  ir_v56_5x_r16_gs_blk: int = 1614
  ir_v56_8x_r16_gs_blk: int = 1598
  ir_v56_20x_r16_gs_blk: int = 1550
  ir_v56_r16_tw_loc_pro: int = 22
  ir_v56_5x_r16_ct_tw_loc: int = 204
  ir_v56_5x_r16_gs_tw_loc: int = 204
  ir_v56_8x_r16_gs_tw_loc: int = 202
  ir_v56_20x_r16_gs_tw_loc: int = 190
  ir_v56_r4_tw_pro: int = 28
  ir_v56_r4_untw_pro: int = 27
  ir_v56_r4_ct_tw_5x: int = 277
  ir_v56_r4_ct_tw_8x: int = 213
  ir_v56_r4_gs_tw: int = 212
  ir_v56_r4_gs_untw_5x: int = 181
  ir_v56_dft15_5x_num: int = 1793
  ir_v56_dft15_den: int = 120
  ir_v56_dft15_pro: int = 27
  ir_v56_pw_nobar_per8: int = 48
  ir_v56_pw_nobar_pro: int = 16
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
    return self.ir_v55_cyclo_sqr_body + red_ir
  def fp12_lazy_mul_ir(self) -> int:
    fp6_no_red = 2 * self.ir_fp6_eval + 5 * self.ir_fp2_mul_lazy + self.ir_fp6_interp
    red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
    return 12 * self.ir_add6 + 3 * fp6_no_red + self.ir_v53_fp12_glue_lazy12 + red_ir
  def fp12_comb_pair_mul_ir(self) -> int:
    fp6_pe = 5 * self.ir_fp2_mul_lazy + self.ir_fp6_interp
    red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
    glue_wc = max(self.ir_v53_fp12_glue_lazy12, self.ir_v54_fp12_glue_neg)
    return 2 * self.ir_v54_toom3_5pt_addsub + 3 * fp6_pe + glue_wc + red_ir
  def kummer14_ir(self) -> int:
    c_mul = 13 * self.ir_kummer_mul_const if self.use_v52_kummer13 else 14 * self.ir_mul_mont
    return c_mul + 40 * self.ir_add6 + 24 * self.ir_sub6 + 4 * self.ir_halve6 + 120
  def comb_lookup_net_ir(self) -> int:
    coalesce_step = 4 * self.ir_radix16_pass + self.ir_coalesce16_dedup
    resp_words = self.active_comb_bytes() // 8
    return (
      4 * self.ir_hash_p64_k18 + 5 * coalesce_step
      + 4 * self.ir_part_comb_req16 + 4 * self.hop_ir_words(2) + 64
      + 4 * self.ir_part_comb_resp1024 + 4 * self.hop_ir_words(resp_words) + 16
    )
  def comb_leaf_ir(self) -> int:
    mul_ir = 2 * self.fp12_comb_pair_mul_ir() + self.fp12_lazy_mul_ir()
    cmq = self.ir_cmq14_l2c if self.use_v52_cmq14_l2c else self.ir_cmq14
    return self.ir_leaf_exp_recode + 4 * self.comb_lookup_net_ir() + mul_ir + self.kummer14_ir() + 12 * cmq + 168
  def lazy_step_a_ir(self, c_idx: int) -> int:
    if c_idx == 0:
      return self.comb_leaf_ir() + self.ir_v56_ckpt_io
    cmq = self.ir_cmq14_l2c if self.use_v52_cmq14_l2c else self.ir_cmq14
    return self.fp12_cyclo_sqr_ir() + self.kummer14_ir() + 12 * cmq + 168 + self.ir_v56_ckpt_io
  def lazy_step_b_ir(self, e_idx: int) -> int:
    if e_idx == 0:
      return self.comb_leaf_ir() + self.ir_v56_ckpt_io
    cmq = self.ir_cmq14_l2c if self.use_v52_cmq14_l2c else self.ir_cmq14
    kcm = self.kummer14_ir() + 12 * cmq + 168
    y2_setup = self.fp12_cyclo_sqr_ir() + 6 * self.ir_add6 + 3 * self.ir_fp6_eval + self.ir_v56_preeval_io
    half_mul = self.fp12_lazy_mul_ir() - 6 * self.ir_add6 - 3 * self.ir_fp6_eval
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
  ir_r2_top_gs_per16es=76, ir_twist_per8=91, ir_twist_pro=27, ir_prune_per8=12, ir_shrink_per8=27,
  ir_fp6_interp=1186, ir_cmq14_l2c=504, ir_kummer_mul_const=302,
  ir_tbld_cmq14=115, ir_tbld_modp6=46,
  ir_v53_r2_ct_shrink=76,
  ir_v53_red384_12x=2524, ir_part_comb_resp1024=176,
  ir_v55_cyclo_sqr_body=5791,
  ir_v56_ckpt_copy_576b=89, ir_v56_ckpt_io=178, ir_v56_preeval_io=240,
  ir_v56_ch_base=20, ir_v56_ch_walk=8, ir_v56_ch_zero_per64B=6, ir_v56_ch_tag167_verify=18,
  ir_v57_crt_p191_knuth=805,           # 712 + 3*31 ls64!
  ir_v57_tbld_l3a_packq=38,            # 0 ls64!
  ir_v56_tbld_p191=22,
  ir_v55b_shoup_scale_per8=35,
  ir_v57_5x_r16_ct_stage0_blk=1895,    # 1559 + 3*112 ls64!
  ir_v57_dft11_5x_num=335,             # R2 smulh-floor-safe 0-ls64 Rader DFT_11 across all 14 primes!
  ir_v57_dft11_den=11,
  ir_v57_dft11_pro=21,
  ir_v56_5x_r16_ct_blk=1959, ir_v56_8x_r16_ct_blk=1895, ir_v56_20x_r16_ct_blk=1827,
  ir_v56_5x_r16_gs_blk=1950, ir_v56_8x_r16_gs_blk=1934, ir_v56_20x_r16_gs_blk=1886,
  ir_v56_5x_r16_ct_tw_loc=216, ir_v56_5x_r16_gs_tw_loc=216,
  ir_v56_8x_r16_gs_tw_loc=214,
  ir_v56_20x_r16_gs_tw_loc=202,
  ir_v56_r4_ct_tw_5x=319, ir_v56_r4_ct_tw_8x=255, ir_v56_r4_gs_tw=254, ir_v56_r4_gs_untw_5x=223,
  ir_v56_dft15_5x_num=241, ir_v56_dft15_den=15, ir_v56_dft15_pro=20,
  ir_v56_pw_nobar_per8=57, ir_v56_fold_nobar_per8=65, ir_v56_transp8x8_stp_per64=108,
)
PROF_OPTION_B_ZERO_EXTRA_RAM = CyclicCorrH4Profile(
  use_v52_cmq14_l2c=False, use_v52_kummer13=False, use_v52_priv_tables=False,
  use_v53_fused_tw=False, use_v53_red384=False, use_v57_crt_p191_knuth=False,
)
def _div_geometry(div_name: str) -> Dict:
  if div_name == "d_11_15":
    return {
      "d": HEADLINE_D, "n_orb": HEADLINE_N, "n1_m": HEADLINE_N1_M, "n1_e2": HEADLINE_N1_LOG2,
      "n1": HEADLINE_N1, "n2": HEADLINE_N2, "p_m": HEADLINE_P_M, "p_s": HEADLINE_P_S,
      "p_len": HEADLINE_P_LEN, "n1_sa": HEADLINE_N1_SA, "n1_sb": HEADLINE_N1_SB,
      "s1": HEADLINE_P_S1, "s2": HEADLINE_P_S2, "s3": HEADLINE_P_S3,
      "tiers": (V57_N_5X, V57_N_8X, V57_N_20X), "specs": CRT14_PRIME_SPECS,
      "step": HEADLINE_CRT_STEP, "h8": V57_HIGH8X_CS, "h20": V57_HIGH20X_CS,
      "fused_tw_pairs": V57_FUSED_TW_PAIRS_NODE,
      "l3a_v57_rows": L3A_V57_ROWS_NODE,
    }
  if div_name == "d_15":
    return {
      "d": D15_D, "n_orb": D15_D // 12, "n1_m": 1, "n1_e2": 30,
      "n1": D15_N1, "n2": D15_N2, "p_m": 15, "p_s": 46,
      "p_len": D15_P_LEN, "n1_sa": 16, "n1_sb": 14,
      "s1": 18, "s2": 16, "s3": 12,
      "tiers": (10, 2, 2), "specs": D15_PRIME_SPECS,
      "step": D15_CRT_STEP, "h8": frozenset((1013, 1010)), "h20": frozenset((428, 419)),
      "fused_tw_pairs": D15_FUSED_TW_PAIRS_NODE,
      "l3a_v57_rows": compute_l3a_v57_rows(D15_PRIME_SPECS),
    }
  raise ValueError(f"Unknown divisor {div_name}")
def _tier_ntt_1d_ir(
  n_elems: int, stages: int, prof: CyclicCorrH4Profile, tier: str,
  gs: bool, fused_twist: bool, stage0_le_1p1q: bool = False,
) -> Tuple[int, int, int]:
  """Exact integer 1D NTT body + prologue + call counts for stages in {12, 14, 15, 16, 17, 18}."""
  n_tr = ceil_div(n_elems, 1 << stages)
  if tier == "5x":
    r16_b = prof.ir_v56_5x_r16_gs_blk if gs else prof.ir_v56_5x_r16_ct_blk
    r16_l = prof.ir_v56_5x_r16_gs_tw_loc if gs else prof.ir_v56_5x_r16_ct_tw_loc
    r4_ct = prof.ir_v56_r4_ct_tw_5x
    r4_u = prof.ir_v56_r4_gs_untw_5x
  elif tier == "8x":
    r16_b = prof.ir_v56_8x_r16_gs_blk if gs else prof.ir_v56_8x_r16_ct_blk
    r16_l = prof.ir_v56_8x_r16_gs_tw_loc if gs else prof.ir_v56_5x_r16_ct_tw_loc
    r4_ct = prof.ir_v56_r4_ct_tw_8x
    r4_u = prof.ir_v56_r4_gs_untw_5x
  else:  # 20x: ALWAYS Barretted r4_gs_untw_5x (F-02 safe!) and 5x_r16_ct_tw_loc (exits <=4.02q!)
    r16_b = prof.ir_v56_20x_r16_gs_blk if gs else prof.ir_v56_20x_r16_ct_blk
    r16_l = prof.ir_v56_20x_r16_gs_tw_loc if gs else prof.ir_v56_5x_r16_ct_tw_loc
    r4_ct = prof.ir_v56_r4_ct_tw_8x
    r4_u = prof.ir_v56_r4_gs_untw_5x
  r4_gs_tw = prof.ir_v56_r4_gs_tw
  use_st0 = bool(prof.use_v57_ct_stage0 and not gs and tier == "5x" and stage0_le_1p1q)
  r16_st0 = prof.ir_v57_5x_r16_ct_stage0_blk if use_st0 else r16_b
  body, pro, calls = 0, 0, 0
  if stages == 12:
    if tier == "20x" and not gs:
      body += ceil_div(n_elems * r16_b, 128) + ceil_div(n_elems * prof.ir_v56_8x_r16_ct_blk, 128)
    else:
      body += 2 * ceil_div(n_elems * r16_b, 128)
    pro += n_tr * (2 * prof.ir_v56_r16_pro + (1 + 16) * prof.ir_v56_r16_grp) + n_tr * prof.ir_v56_r16_tw_loc_pro
    body += ceil_div(n_elems * r16_l, 16)
    calls += 2 * n_tr
  elif stages == 14:
    r4_top = (r4_gs_tw if fused_twist else r4_u) if gs else r4_ct
    r4_pro = prof.ir_v56_r4_tw_pro if (not gs or fused_twist) else prof.ir_v56_r4_untw_pro
    body += ceil_div(n_elems * r4_top, 32)
    pro += n_tr * r4_pro
    if tier == "20x" and not gs:
      body += ceil_div(n_elems * r16_b, 128) + ceil_div(n_elems * prof.ir_v56_8x_r16_ct_blk, 128)
    else:
      body += 2 * ceil_div(n_elems * r16_b, 128)
    pro += n_tr * (2 * prof.ir_v56_r16_pro + (4 + 64) * prof.ir_v56_r16_grp) + n_tr * prof.ir_v56_r16_tw_loc_pro
    body += ceil_div(n_elems * r16_l, 16)
    calls += 2 * n_tr
  elif stages == 15:
    if not gs:
      body += ceil_div(n_elems * prof.ir_v53_r2_ct_shrink, 16)
      pro += n_tr * prof.ir_v53_r2_ct_shrink_pro
      body += ceil_div(n_elems * r4_ct, 32)
      pro += n_tr * prof.ir_v56_r4_tw_pro
    else:
      body += ceil_div(n_elems * prof.ir_r2_top_gs_per16es, 16) + ceil_div(n_elems * r4_gs_tw, 32)
      pro += n_tr * (prof.ir_r2_top_gs_pro + prof.ir_v56_r4_tw_pro)
    if tier == "20x" and not gs:
      body += ceil_div(n_elems * r16_b, 128) + ceil_div(n_elems * prof.ir_v56_8x_r16_ct_blk, 128)
    else:
      body += 2 * ceil_div(n_elems * r16_b, 128)
    pro += n_tr * (2 * prof.ir_v56_r16_pro + (8 + 128) * prof.ir_v56_r16_grp) + n_tr * prof.ir_v56_r16_tw_loc_pro
    body += ceil_div(n_elems * r16_l, 16)
    calls += 2 * n_tr
  elif stages == 16:
    if tier == "20x" and not gs:
      body += 2 * ceil_div(n_elems * r16_b, 128) + ceil_div(n_elems * prof.ir_v56_8x_r16_ct_blk, 128)
    else:
      body += 3 * ceil_div(n_elems * r16_b, 128)
    pro += n_tr * (3 * prof.ir_v56_r16_pro + (1 + 16 + 256) * prof.ir_v56_r16_grp) + n_tr * prof.ir_v56_r16_tw_loc_pro
    body += ceil_div(n_elems * r16_l, 16)
    calls += 3 * n_tr
  elif stages == 17:
    if not gs and use_st0:
      body += ceil_div(n_elems * r16_st0, 128) + ceil_div(n_elems * prof.ir_v53_r2_ct_shrink, 16) + 2 * ceil_div(n_elems * r16_b, 128)
      pro += n_tr * (3 * prof.ir_v56_r16_pro + (1 + 32 + 512) * prof.ir_v56_r16_grp + 16 * prof.ir_v53_r2_ct_shrink_pro + prof.ir_v56_r16_tw_loc_pro)
      body += ceil_div(n_elems * r16_l, 16)
      calls += 3 * n_tr
    else:
      if not gs:
        body += ceil_div(n_elems * prof.ir_v53_r2_ct_shrink, 16)
        pro += n_tr * prof.ir_v53_r2_ct_shrink_pro
      else:
        body += ceil_div(n_elems * prof.ir_r2_top_gs_per16es, 16)
        pro += n_tr * prof.ir_r2_top_gs_pro
      if tier == "20x" and not gs:
        body += 2 * ceil_div(n_elems * r16_b, 128) + ceil_div(n_elems * prof.ir_v56_8x_r16_ct_blk, 128)
      else:
        body += 3 * ceil_div(n_elems * r16_b, 128)
      pro += n_tr * (3 * prof.ir_v56_r16_pro + (2 + 32 + 512) * prof.ir_v56_r16_grp) + n_tr * prof.ir_v56_r16_tw_loc_pro
      body += ceil_div(n_elems * r16_l, 16)
      calls += 3 * n_tr
  elif stages == 18:
    assert gs and not fused_twist
    body += ceil_div(n_elems * r4_u, 32)
    pro += n_tr * prof.ir_v56_r4_untw_pro
    body += 3 * ceil_div(n_elems * r16_b, 128)
    pro += n_tr * (3 * prof.ir_v56_r16_pro + (4 + 64 + 1024) * prof.ir_v56_r16_grp) + n_tr * prof.ir_v56_r16_tw_loc_pro
    body += ceil_div(n_elems * r16_l, 16)
    calls += 3 * n_tr
  else:
    raise ValueError(f"Unsupported 1D stages={stages}")
  return body, pro, calls
def _single_prime_fwd_ntt_ir(prof: CyclicCorrH4Profile, tier: str, is_side_b: bool, geom: Dict) -> Tuple[int, int, int, int]:
  d = geom["d"]
  N = HEADLINE_K * geom["n1"] * geom["p_len"]
  P_proc = 1 << prof.hypercube_dim
  ftw = prof.use_v53_fused_tw
  ir_d12 = ceil_div(d * prof.ir_dft12_per12, 12)
  if geom["n1_m"] == 11:
    ir_d11 = ceil_div(d * prof.ir_v57_dft11_5x_num, prof.ir_v57_dft11_den)
    pro_d11 = P_proc * prof.ir_v57_dft11_pro
  else:
    ir_d11, pro_d11 = 0, 0
  ir_pre, pro_pre = ceil_div(d * prof.ir_shrink_per8, 8), P_proc * prof.ir_shrink_pro
  if is_side_b:
    ir_pre += ceil_div(N * prof.ir_v55b_shoup_scale_per8, 8)
    pro_pre += P_proc * prof.ir_v55b_shoup_scale_pro
  ir_prune = ceil_div((N // 2) * prof.ir_prune_per8, 8)
  pro_base_ntt = P_proc * (prof.ir_dft12_pro + prof.ir_prune_pro + (0 if ftw else 5 * prof.ir_twist_pro))
  tr_d = ceil_div(d * prof.ir_v56_transp8x8_stp_per64, 64)
  tr_n = ceil_div(N * prof.ir_v56_transp8x8_stp_per64, 64)
  pro_tr = 4 * P_proc * prof.ir_v56_transp8x8_stp_pro
  tw_d = 0 if ftw else ceil_div(d * prof.ir_twist_per8, 8)
  tw_n = 0 if ftw else ceil_div(N * prof.ir_twist_per8, 8)
  tw_nh = 0 if ftw else ceil_div((N // 2) * prof.ir_twist_per8, 8)
  ir_d15 = ceil_div(N * prof.ir_v56_dft15_5x_num, prof.ir_v56_dft15_den)
  pro_d15 = P_proc * prof.ir_v56_dft15_pro
  b_o1, p_o1, c_o1 = _tier_ntt_1d_ir(d, geom["n1_sa"], prof, tier, gs=False, fused_twist=ftw, stage0_le_1p1q=(geom["n1_m"] == 11))
  b_o2, p_o2, c_o2 = _tier_ntt_1d_ir(d, geom["n1_sb"], prof, tier, gs=False, fused_twist=ftw)
  b_p1e, p_p1e, c_p1e = _tier_ntt_1d_ir(N // 2, geom["s1"] - 1, prof, tier, gs=False, fused_twist=False)
  b_p1o, p_p1o, c_p1o = _tier_ntt_1d_ir(N // 2, geom["s1"] - 1, prof, tier, gs=False, fused_twist=ftw)
  b_p2a, p_p2a, c_p2a = _tier_ntt_1d_ir(N, geom["s2"], prof, tier, gs=False, fused_twist=ftw)
  b_p2b, p_p2b, c_p2b = _tier_ntt_1d_ir(N, geom["s3"], prof, tier, gs=False, fused_twist=ftw)
  ir_ntt = (
    ir_d12 + ir_d11 + 2 * tw_d + 2 * tr_d + b_o1 + b_o2
    + ir_pre + ir_prune + tw_nh + b_p1e + b_p1o
    + 2 * tw_n + 2 * tr_n + b_p2a + b_p2b + ir_d15
  )
  pro_ir = p_o1 + p_o2 + pro_pre + pro_base_ntt + p_p1e + p_p1o + p_p2a + p_p2b + pro_tr + pro_d15 + pro_d11
  return ir_ntt, pro_ir, c_o1 + c_o2 + c_p1e + c_p1o + c_p2a + c_p2b, 3 * prof.hop_ir_words(d) + 2 * prof.hop_ir_words(N)
def _single_prime_inv_ntt_ir(prof: CyclicCorrH4Profile, tier: str, geom: Dict) -> Tuple[int, int, int, int]:
  d = geom["d"]
  N = HEADLINE_K * geom["n1"] * geom["p_len"]
  P_proc = 1 << prof.hypercube_dim
  ftw = prof.use_v53_fused_tw
  ir_pw = ceil_div(N * prof.ir_v56_pw_nobar_per8, 8)
  ir_fold = ceil_div(d * prof.ir_v56_fold_nobar_per8, 8)
  ir_d12 = ceil_div(d * prof.ir_dft12_per12, 12)
  if geom["n1_m"] == 11:
    ir_d11 = ceil_div(d * prof.ir_v57_dft11_5x_num, prof.ir_v57_dft11_den)
    pro_d11 = P_proc * prof.ir_v57_dft11_pro
  else:
    ir_d11, pro_d11 = 0, 0
  tr_d = ceil_div(d * prof.ir_v56_transp8x8_stp_per64, 64)
  tr_n = ceil_div(N * prof.ir_v56_transp8x8_stp_per64, 64)
  pro_misc = P_proc * (prof.ir_v56_pw_nobar_pro + prof.ir_v56_fold_nobar_pro + 4 * prof.ir_v56_transp8x8_stp_pro + prof.ir_v56_dft15_pro + prof.ir_dft12_pro + (0 if ftw else 4 * prof.ir_twist_pro)) + pro_d11
  tw_d = 0 if ftw else ceil_div(d * prof.ir_twist_per8, 8)
  tw_n = 0 if ftw else ceil_div(N * prof.ir_twist_per8, 8)
  ir_d15 = ceil_div(N * prof.ir_v56_dft15_5x_num, prof.ir_v56_dft15_den)
  b_p1a, p_p1a, c_p1a = _tier_ntt_1d_ir(N, geom["s2"], prof, tier, gs=True, fused_twist=ftw)
  b_p1b, p_p1b, c_p1b = _tier_ntt_1d_ir(N, geom["s3"], prof, tier, gs=True, fused_twist=ftw)
  b_p2, p_p2, c_p2 = _tier_ntt_1d_ir(N, geom["s1"], prof, tier, gs=True, fused_twist=False)
  b_o1, p_o1, c_o1 = _tier_ntt_1d_ir(d, geom["n1_sa"], prof, tier, gs=True, fused_twist=ftw)
  b_o2, p_o2, c_o2 = _tier_ntt_1d_ir(d, geom["n1_sb"], prof, tier, gs=True, fused_twist=ftw)
  ir_ntt = (
    ir_pw + 2 * tr_n + b_p1a + 2 * tw_n + b_p1b + ir_d15 + b_p2
    + ir_fold + 2 * tr_d + b_o1 + 2 * tw_d + b_o2 + ir_d11 + ir_d12
  )
  pro_ir = p_p1a + p_p1b + p_p2 + p_o1 + p_o2 + pro_misc
  return ir_ntt, pro_ir, c_p1a + c_p1b + c_p2 + c_o1 + c_o2, 2 * prof.hop_ir_words(N) + 3 * prof.hop_ir_words(d)
def single_vertex_fwd_ir(prof: CyclicCorrH4Profile, is_side_b: bool = False, div_name: str = "d_11_15") -> Dict[str, int]:
  geom = _div_geometry(div_name)
  n5, n8, n20 = geom["tiers"]
  ntt_t = pro_t = calls_t = route_t = 0
  for tier, cnt in (("5x", n5), ("8x", n8), ("20x", n20)):
    if cnt == 0:
      continue
    n1, p1, c1, r1 = _single_prime_fwd_ntt_ir(prof, tier, is_side_b=is_side_b, geom=geom)
    ntt_t += cnt * n1; pro_t += cnt * p1; calls_t += cnt * c1; route_t += cnt * r1
  ir_leaf = geom["n_orb"] * prof.comb_leaf_ir()
  return {"leaf": ir_leaf, "ntt": ntt_t, "pro": pro_t, "fast_calls_total": calls_t, "route": route_t, "total": ir_leaf + ntt_t + pro_t + route_t}
def single_tile_inv_ir(prof: CyclicCorrH4Profile, div_name: str = "d_11_15") -> Dict:
  geom = _div_geometry(div_name)
  d = geom["d"]
  P_proc = 1 << prof.hypercube_dim
  n5, n8, n20 = geom["tiers"]
  ntt_t = pro_t = calls_t = route_t = 0
  for tier, cnt in (("5x", n5), ("8x", n8), ("20x", n20)):
    if cnt == 0:
      continue
    n1, p1, c1, r1 = _single_prime_inv_ntt_ir(prof, tier, geom=geom)
    ntt_t += cnt * n1; pro_t += cnt * p1; calls_t += cnt * c1; route_t += cnt * r1
  ir_crt_hash = d * (prof.ir_v57_crt_p191_knuth if prof.use_v57_crt_p191_knuth else (prof.ir_crt14 + 2 * prof.ir_hash_p64_k18))
  ir_shard_route = d * (4 * prof.ir_part32 + 4 * prof.hop_ir_words(4))
  knuth_mult = KNUTH5_COND_MULT if prof.use_v57_crt_p191_knuth else Fraction(1)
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
def cold_preproc_and_bsgs_ir(prof: CyclicCorrH4Profile, div_name: str = "d_11_15") -> Dict[str, int]:
  geom = _div_geometry(div_name)
  P_proc = 1 << prof.hypercube_dim
  top_entries = ceil_div(BLS_R, 1 << 193)
  comb_entries_2base = 2 * (3 * (1 << 63) + top_entries)
  resp_words = prof.active_comb_bytes() // 8
  comb_scatter = 4 * prof.ir_hash_p64_k18 + 4 * prof.ir_part_comb_resp1024 + 4 * prof.hop_ir_words(resp_words) + 64
  ir_comb_preeval = comb_entries_2base * 2 * prof.ir_fp6_eval
  ir_comb_build = (comb_entries_2base + 2 * 4 * 256 * P_proc) * prof.fp12_lazy_mul_ir() + ir_comb_preeval + comb_entries_2base * comb_scatter
  ir_twid_build = P_proc * prof.t_crt * 3 * (1 << 18) * prof.ir_v53_tw_gen_pair
  ir_barriers = prof.n_global_barriers * prof.hamming_s * prof.ir_hop_barrier * P_proc
  mul_pair_bsgs = 2 * prof.fp12_comb_pair_mul_ir() + prof.fp12_lazy_mul_ir()
  bsgs_step = 2 * (4 * prof.comb_lookup_net_ir() + mul_pair_bsgs) + prof.fp12_lazy_mul_ir() + 23 * prof.ir_mul_mont
  ir_bsgs_wc = HEADLINE_VERIFY_CAP * 2 * (1 << HEADLINE_BSGS_MBABY_LOG2) * bsgs_step
  ir_l2c_l5_build = 0
  ir_l3a_build = 0
  if prof.use_v52_priv_tables:
    ir_l2c_l5_build = P_proc * (L2C_ROWS_NODE * prof.ir_tbld_cmq14 + (L5_ROWS_NODE * prof.ir_tbld_modp6 if prof.use_v52_kummer13 else 0))
    ir_l3a_build = P_proc * geom["l3a_v57_rows"] * prof.ir_v57_tbld_l3a_packq if prof.use_v57_crt_p191_knuth else 0
  ir_v52_priv_build = ir_l2c_l5_build + ir_l3a_build
  ir_red384_build = (P_proc * RED384_TOTAL_ROWS * prof.ir_tbld_modp6) if prof.use_v53_red384 else 0
  ir_fused_tw_build = (P_proc * geom["fused_tw_pairs"] * prof.ir_v53_tw_gen_pair) if prof.use_v53_fused_tw else 0
  ir_p191_tbl_build = (P_proc * V56_P191_TBL_ROWS_NODE * prof.ir_v56_tbld_p191) if prof.use_v57_crt_p191_knuth else 0
  ir_priv_tbl_build = ir_v52_priv_build + ir_red384_build + ir_fused_tw_build + ir_p191_tbl_build
  ir_ch_zero_build = (P_proc * (CHAIN_HASH_B // 8) * prof.ir_v56_ch_zero_per64B) if prof.use_v56_chain_hash else 0
  return {
    "comb_build": ir_comb_build, "comb_preeval": ir_comb_preeval, "twid_build": ir_twid_build,
    "l2c_l5_build": ir_l2c_l5_build, "l3a_v57_build": ir_l3a_build, "v52_priv_build": ir_v52_priv_build,
    "red384_build": ir_red384_build, "fused_tw_build": ir_fused_tw_build, "p191_tbl_build": ir_p191_tbl_build,
    "priv_tbl_build": ir_priv_tbl_build, "ch_zero_build": ir_ch_zero_build,
    "barriers": ir_barriers, "bsgs_wc": ir_bsgs_wc,
    "total": ir_comb_build + ir_twid_build + ir_priv_tbl_build + ir_ch_zero_build + ir_barriers + ir_bsgs_wc,
  }
def compute_exact_ram_schedule(
  prof: CyclicCorrH4Profile,
  edges: Tuple[Tuple[int, int], ...] = V57_SCHEDULE_EDGES,
  chain_members_u: Dict[int, List[int]] | None = None,
  chain_members_v: Dict[int, List[int]] | None = None,
  div_name: str = "d_11_15",
) -> Dict:
  geom = _div_geometry(div_name)
  d = geom["d"]
  N = HEADLINE_K * geom["n1"] * geom["p_len"]
  P_proc = 1 << prof.hypercube_dim
  sched = analyze_bipartite_schedule(edges, d=d)
  top_entries = ceil_div(BLS_R, 1 << 193)
  comb_entries_2base = 2 * (3 * (1 << 63) + top_entries)
  comb_b = prof.active_comb_bytes()
  cap_comb_tbl_node = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_2base, P_proc), 100)
  comb_bytes_node = cap_comb_tbl_node * comb_b + (1 << 20) * 16
  twid_bytes_node = prof.t_crt * 3 * (1 << 18) * 16
  edge_ring_node = prof.hamming_s * prof.hamming_R * 2 * prof.edge_ring_bytes
  l3a_bytes = (geom["l3a_v57_rows"] * 64) if (prof.use_v52_priv_tables and prof.use_v57_crt_p191_knuth) else 0
  v52_priv_b = (L2C_BYTES_NODE + l3a_bytes + (L5_BYTES_NODE if prof.use_v52_kummer13 else 0)) if prof.use_v52_priv_tables else 0
  red384_b = RED384_BYTES_NODE if prof.use_v53_red384 else 0
  ftw_b = (geom["fused_tw_pairs"] * 16) if prof.use_v53_fused_tw else 0
  p191_b = V56_P191_TBL_BYTES_NODE if prof.use_v57_crt_p191_knuth else 0
  all_priv_b = v52_priv_b + red384_b + ftw_b + p191_b
  ch_head_b = V56_CHAIN_HASH_HEAD_BYTES_NODE if prof.use_v56_chain_hash else 0
  static_node = comb_bytes_node + twid_bytes_node + edge_ring_node + all_priv_b + ch_head_b
  vtx_freq_node = (prof.t_crt * N // P_proc) * 8
  raw_vtx_node = ceil_div(prof.t_crt * d, P_proc) * 8
  one_p_node = (N // P_proc) * 8
  leaves_per_node = ceil_div(geom["n_orb"], P_proc)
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
    first_u.setdefault(u, m); first_v.setdefault(v, m)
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
    if p2 > peak_p2: peak_p2, peak_p2_m = p2, m
    if p3 > peak_p3: peak_p3, peak_p3_m = p3, m
    if p4 > peak_p4: peak_p4 = p4
  per_node_peak = max(static_node, peak_p2, peak_p3, peak_p4)
  peak_phase = "Phase 2 (Forward build)" if peak_p2 >= peak_p3 and peak_p2 >= peak_p4 else (
    "Phase 3 (Inverse tile)" if peak_p3 >= peak_p4 else "Phase 4 (Route)"
  )
  peak_tile_idx = peak_p2_m if peak_p2 >= peak_p3 else peak_p3_m
  return {
    "static_node_bytes": static_node, "comb_bytes_node": comb_bytes_node,
    "twid_bytes_node": twid_bytes_node, "l3a_v57_bytes_node": l3a_bytes,
    "v57_all_priv_bytes_node": all_priv_b, "v56_p191_bytes_node": p191_b,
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
  div_name: str = "d_11_15",
  n_aux: int = SCORING_N,
  eta_num: int = HSC_ETA_NUM,
  eta_den: int = HSC_ETA_DEN,
  use_uncond_surv_for_ew: bool = False,
  blocks: Tuple[Tuple[Tuple[int, int], ...], ...] = V57_BLOCK_DEFS,
  part_u_g1: Tuple[int, ...] | None = V57_PART_U_G1,
  part_v_g1: Tuple[int, ...] | None = V57_PART_V_G1,
  use_full_deff: bool = True,
  assert_floor: bool = True,
) -> Dict:
  geom = _div_geometry(div_name)
  crt = verify_crt14_primes(
    specs=geom["specs"], step=geom["step"], d=geom["d"],
    high8x=geom["h8"], high20x=geom["h20"], exp_counts=geom["tiers"],
  )
  div_info = verify_r_minus_1_and_headline()
  prob = certify_v57_uncond_fixu_probability(
    d=geom["d"], blocks=blocks, part_u_g1=part_u_g1, part_v_g1=part_v_g1,
    use_m4_bp=False, use_fused_p191_horner=prof.use_v57_crt_p191_knuth,
    use_knuth5_cond=prof.use_v57_crt_p191_knuth,
    use_uncond_surv_for_ew=use_uncond_surv_for_ew, use_full_deff=use_full_deff,
    eta_num=eta_num, eta_den=eta_den, assert_floor=assert_floor,
  )
  all_edges, _ = _build_disjoint_block_schedule(blocks)
  M_max = len(all_edges)
  fwd_a = single_vertex_fwd_ir(prof, is_side_b=False, div_name=div_name)
  fwd_b = single_vertex_fwd_ir(prof, is_side_b=True, div_name=div_name)
  inv = single_tile_inv_ir(prof, div_name=div_name)
  aux_ir = cold_preproc_and_bsgs_ir(prof, div_name=div_name)
  cm_u, cm_v = prob["chain_members_u"], prob["chain_members_v"]
  ram = compute_exact_ram_schedule(prof, all_edges, cm_u, cm_v, div_name=div_name)
  surv_fracs = prob["surv_fracs"]
  step_f_a, step_f_b = prob["sched"]["step_f_a"], prob["sched"]["step_f_b"]
  p_gate_frac = prob["p_gate_frac"]
  first_u: Dict[int, int] = {}
  first_v: Dict[int, int] = {}
  for m, (u, v) in enumerate(all_edges):
    first_u.setdefault(u, m); first_v.setdefault(v, m)
  n_orb = geom["n_orb"]
  exp_run_leaf = Fraction(0)
  wc_run_leaf = 0
  if prof.use_v56_lazy_step_chain and (part_u_g1 is not None or part_v_g1 is not None):
    for mems in cm_u.values():
      for c_idx, u in enumerate(sorted(mems, key=lambda x: first_u[x])):
        c_ir = n_orb * prof.lazy_step_a_ir(c_idx)
        exp_run_leaf += surv_fracs[first_u[u]] * c_ir; wc_run_leaf += c_ir
    for mems in cm_v.values():
      for e_idx, v in enumerate(sorted(mems, key=lambda x: first_v[x])):
        c_ir = n_orb * prof.lazy_step_b_ir(e_idx)
        exp_run_leaf += surv_fracs[first_v[v]] * c_ir; wc_run_leaf += c_ir
  else:
    for mems in cm_u.values():
      for u in mems:
        c_ir = n_orb * prof.comb_leaf_ir()
        exp_run_leaf += surv_fracs[first_u[u]] * c_ir; wc_run_leaf += c_ir
    for mems in cm_v.values():
      for v in mems:
        c_ir = n_orb * prof.comb_leaf_ir()
        exp_run_leaf += surv_fracs[first_v[v]] * c_ir; wc_run_leaf += c_ir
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
    "fwd_leaf_v57_lazy_step_cyclo_oddprime_kummer_cmq14": _cceil(p_gate_frac * exp_run_leaf),
    "fwd_ntt_d11_15_dft11_dft12_3tier_r16_st0": _cceil(p_gate_frac * exp_fwd_ntt),
    "inv_ntt_d11_15_pw_fold_3tier_r16_dft15_dft11_dft12": _cceil(p_gate_frac * exp_inv_ntt),
    "ntt_per_call_prologues_and_groups": _cceil(p_gate_frac * (exp_fwd_pro + exp_inv_pro)),
    "bpc_route_ntt_3hop_2hop": _cceil(p_gate_frac * (exp_fwd_rt + exp_inv_rt)),
    "explicit_crt14_p191_knuth5_nobar": _cceil(p_gate_frac * exp_crt_hash),
    "shard_route_4stage_ubfx": _cceil(p_gate_frac * exp_shard_rt),
    "chain_hash_o1_dedup_probe_insert": _cceil(p_gate_frac * exp_dedup),
    "cold_preproc_comb_twid_l3av57_p191_chzero_barriers_bsgs": _cceil(p_gate_frac * exp_preproc) + prof.ir_setup_val_final + prof.ir_gate,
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
  res = _evaluate_core(prof, div_name="d_11_15", n_aux=n_aux, assert_floor=assert_floor)
  prob = res["prob"]
  ram = res["ram"]
  total_ir = res["total_ir"]
  score_track = res["score_track"]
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
      ("primary_ls64_v57_d11_dfull_eta095", PROF_LS64, "d_11_15", 19, 20, False, True, V57_BLOCK_DEFS, V57_PART_U_G1, V57_PART_V_G1),
      ("v57_d11_dfull_eta090", PROF_LS64, "d_11_15", 18, 20, False, True, V57_BLOCK_DEFS, V57_PART_U_G1, V57_PART_V_G1),
      ("v57_d11_dfull_eta100", PROF_LS64, "d_11_15", 20, 20, False, True, V57_BLOCK_DEFS, V57_PART_U_G1, V57_PART_V_G1),
      ("track_a_d15_strict_linf_eta095", PROF_LS64, "d_15", 19, 20, False, False, D15_BLOCK_DEFS, (10, 2), (9, 1)),
      ("track_a_d11_strict_linf_eta095", PROF_LS64, "d_11_15", 19, 20, False, False, V57_STRICT_BLOCK_DEFS, V57_PART_U_G1, V57_PART_V_G1),
      ("no_ls64_armv80_v57_d11_eta095", PROF_V80_SOA4, "d_11_15", 19, 20, False, True, V57_BLOCK_DEFS, V57_PART_U_G1, V57_PART_V_G1),
      ("no_ls64_armv80_v57_d11_eta090", PROF_V80_SOA4, "d_11_15", 18, 20, False, True, V57_BLOCK_DEFS, V57_PART_U_G1, V57_PART_V_G1),
      ("v57_no_chain_hash_radix_fallback", replace(PROF_LS64, use_v56_chain_hash=False), "d_11_15", 19, 20, False, True, V57_BLOCK_DEFS, V57_PART_U_G1, V57_PART_V_G1),
      ("option_b_zero_extra_ram", PROF_OPTION_B_ZERO_EXTRA_RAM, "d_11_15", 19, 20, False, True, V57_BLOCK_DEFS, V57_PART_U_G1, V57_PART_V_G1),
      ("zero_hsc_100pct_uncond_d11_v57", PROF_LS64, "d_11_15", 19, 20, True, False, V57_BLOCK_DEFS, None, None),
      ("zero_hsc_100pct_uncond_d15_v57", PROF_LS64, "d_15", 19, 20, True, False, D15_ZERO_HSC_BLOCK_DEFS, None, None),
    )
    for lbl, p_cfg, dn, en, ed, u_unc, u_df, blks, pu, pv in rows:
      is_same = (lbl == "primary_ls64_v57_d11_dfull_eta095" and prof == PROF_LS64)
      sr = res if is_same else _evaluate_core(
        p_cfg, div_name=dn, n_aux=n_aux, eta_num=en, eta_den=ed,
        use_uncond_surv_for_ew=u_unc, use_full_deff=u_df,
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
  prob_json = {
    k: v for k, v in prob.items()
    if k not in ("surv_fracs", "surv_uncond", "sched", "p_run_lb_frac", "p_gate_frac", "p_succ_lb_frac", "chain_members_u", "chain_members_v")
  }
  return {
    "track_id": TRACK_ID, "c_ref": C_REF, "scoring_n": n_aux,
    "ir_stream_scan_str": str(res["ir_stream_scan"]),
    "core_ir_without_stream_str": str(res["core_ir_without_stream"]),
    "aux_power_negative_bounds": aux_bounds,
    "d": HEADLINE_D, "d_log2": res["div_info"]["d_log2"],
    "n_orbits": HEADLINE_N, "n1_log2": HEADLINE_N1_LOG2, "n2": HEADLINE_N2,
    "p_len": HEADLINE_P_LEN, "pad_ratio": res["div_info"]["pad_ratio"],
    "crt_n_5x_primes": res["crt"]["n_5x_primes"],
    "crt_n_8x_primes": res["crt"]["n_8x_primes"],
    "crt_n_20x_primes": res["crt"]["n_20x_primes"],
    "crt_capacity_bits": round(res["crt"]["capacity_bits"], 6),
    "crt_need_centered_bits": round(res["crt"]["need_centered_bits"], 6),
    "crt_centered_headroom_bits": round(res["crt"]["centered_headroom_bits"], 6),
    "schedule_name": "TRACK_B_D11_LINF_PRIMARY K_{9,7}(45) A:(8,1)/B:(6,1) + 7x DisjMatch-7 (Zero-BP4, DFULL-MIRROR, Knuth-5 P191)",
    "m_max_tiles": prob["n_tiles"], "v_max_verts": prob["n_verts"],
    "peak_live_verts_during": prob["peak_live_during"],
    "eF_float": round(res["eF_float"], 6), "eM_float": round(res["eM_float"], 6),
    "eLeaf_equiv_float": round(res["eLeaf_equiv_float"], 6),
    "fp12_cyclo_sqr_ir": prof.fp12_cyclo_sqr_ir(),
    "crt14_p191_knuth_ir": prof.ir_v57_crt_p191_knuth,
    "probability": prob_json,
    "K_gate_str": prob["K_gate_str"], "K_gate_hex": prob["K_gate_hex"],
    "p_gate_float": round(prob["p_gate_float"], 9),
    "total_ir_str": str(total_ir),
    "time_log2_float": round(score_track, 9),
    "exact_ceil6_num": prim_ceil6,
    "claimed_time_log2": CLAIM_SCORE,
    "reserve_bits_float": round(CLAIM_SCORE - score_track, 9),
    "within_claim_exact": within_claim_exact,
    "per_node_fits_48bit_va": bool(ram["per_node_fits_48bit_va"]),
    "ram_preproc_within_claim_exact": ram_ok and pp_ok,
    "preprocessing_log2_ceil6": preproc_ceil6 / 1000000.0,
    "memory_log2_bytes_ceil6": ram_ceil6 / 1000000.0,
    "per_node_peak_bytes_str": str(ram["per_node_peak_bytes"]),
    "per_node_peak_tib_ceil3": ceil_div(ram["per_node_peak_bytes"] * 1000, 1 << 40) / 1000.0,
    "per_node_phase2_fwd_tib_ceil3": ceil_div(ram["per_node_phase2_fwd"] * 1000, 1 << 40) / 1000.0,
    "per_node_phase3_inv_tib_ceil3": ceil_div(ram["per_node_phase3_inv"] * 1000, 1 << 40) / 1000.0,
    "peak_phase_label": ram["peak_phase_label"],
    "peak_tile_index": ram["peak_tile_index"],
    "per_node_peak_log2_ceil6": node_ram_ceil6 / 1000000.0,
    "nonuniform_advice_log2_bytes": 0.0,
    "comb_preeval_build_ir_str": str(res["aux_ir"]["comb_preeval"]),
    "priv_tbl_build_ir_str": str(res["aux_ir"]["priv_tbl_build"]),
    "l2c_l5_build_ir_str": str(res["aux_ir"]["l2c_l5_build"]),
    "l3a_v57_build_ir_str": str(res["aux_ir"]["l3a_v57_build"]),
    "v53_red384_build_ir_str": str(res["aux_ir"]["red384_build"]),
    "v57_fused_tw_build_ir_str": str(res["aux_ir"]["fused_tw_build"]),
    "v56_p191_tbl_build_ir_str": str(res["aux_ir"]["p191_tbl_build"]),
    "v56_ch_zero_build_ir_str": str(res["aux_ir"]["ch_zero_build"]),
    "v57_all_priv_bytes_node": int(ram["v57_all_priv_bytes_node"]),
    "l3a_v57_bytes_node": int(ram["l3a_v57_bytes_node"]),
    "v56_p191_bytes_node": int(ram["v56_p191_bytes_node"]),
    "v56_ch_head_bytes_node": int(ram["v56_ch_head_bytes_node"]),
    "v56_ch_pool_total_bytes_node": int(ram["v56_ch_pool_total_bytes_node"]),
    "peak_ckpt_bytes_node": int(ram["peak_ckpt_bytes_node"]),
    "ram_peak_bytes_str": str(ram["peak_bytes"]),
    "per_node_phases_log2_ceil4": {
      k: math.ceil(math.log2(v) * 10000) / 10000.0
      for k, v in ram.items() if k.startswith("per_node_phase") or k == "per_node_peak_bytes"
    },
    "sensitivity": sensitivity,
    "breakdown_exp_ir_str": {k: str(v) for k, v in res["comp_exp"].items()},
    "breakdown_pct": {k: round(100.0 * v / total_ir, 3) for k, v in res["comp_exp"].items()},
  }
if __name__ == "__main__":
  import json
  print(json.dumps(evaluate_headline(), indent=2))
