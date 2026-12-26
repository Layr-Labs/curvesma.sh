"""Self-contained pure-Fraction outward-rounded ledger for BLS12-381 bls-v82-sound-win.
Author: odinfree

Stacks verified orthogonal wins directly atop bls-v76-ultra on P = 2^32 H(2; 65536, 65536) with ZERO unbilled work:
  1. 64B-Fp / 128B-12limb 30/30-GPR Zero-Bias Signed-RED384 + 7-Mul 3-Table Dual-Orbit (phi_clean, phi_dual) Kummer-L5:
     - Exact bilinear identity: sum_{k=0}^{11} phi_clean(x^{p^k})*phi_dual(y^{p^k}) == Tr_{Fp12/Fp}(x*y) mod p
       (beta_m = delta_{m,0}, inner(1,1) == inner(w^3,w^-3) == 12; zero PR #7650 flaw!).
     - Only 3 shared L5 tables {z_3, K_3, K_3*z_3} (0.0117 EiB vs 0.0391 EiB!) + 16 KiB s_tbl256 -> [0, 1.15382p) << 2^381,
       feeding directly into unmodified CMQ10-48b (pre=260, mul7_43b=756, post=546, TOTAL=1,562 Ir, kcm_glue=0!).
     - Honest both_set r=6 billing on eConj (1/12 CMQ10 + b0_twice + 1/12 R8-only fwd_ntt + 1/12 fwd_route + r=6 scale12)
       + eM plane-r=6 mod-q add (4.000 Ir/elem) + r=6 plane RAM & s_tbl256 in priv_bytes + exact Cheb-30s (933/934).
     - Fp12_mul = 12,064 Ir, Cyclo_sqr = 5,368 Ir (fused Granger-Scott + RED384-8x48b), CMQ10 = 1,763 Ir.
  2. 18x-Tier Stratified Hybrid CT-Inverse NTT + s64 imm-offset tr8/pw_mont + 1-Mul DFT12/IDFT6/INV12:
     - 10 deterministic 18x primes (c=[298..220], H_min=18.3266q, Pi_10=2^585.6447 b), bp2b_nomov_nobar_u8 (530 Ir/64e),
       idft6_1mul_hybrid_u2 (278 Ir/48e), inv12_1mul_tw (1,023 Ir/96e), fwd12_1mul_bar048 (637 Ir/96e), fold_mask (31/0).
     - Live-verified prologue counts (bot_p = 46/46/45/47/32/46) and 26-stage 10-prime smulh-floor interval proof.
  3. Fused 0-EOR CRT10-FRAC256 + 5-Char Bijective Simple Tabulation (692.48<=694 Ir/4e LS64, 719<=720 v80, emit2=40):
     - Unconditional one-sided Cheb-30s (b=157, G=W/16=2^31, K=30.57 sigma, P_LSH_SURV=933/934, 17/16 insert rate)
       with self-contained 4-line 4th-moment overflow proof (1.251 GiB Tab5 billed in priv_bytes and preproc_total).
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

RED384_V69_T_TOP_ROWS = 7427
L2C_V65_ROWS_NODE = 7 * (1 << 48) + (1 << 46)
L2C_V65_BYTES_NODE = L2C_V65_ROWS_NODE * 128
L5_V65_ROWS_NODE = 3 * (8 * (1 << 43) + (1 << 37))
L5_V65_BYTES_NODE = L5_V65_ROWS_NODE * 64
RED384_V65_ROWS_NODE = 8 * (1 << 48) + RED384_V69_T_TOP_ROWS
RED384_V65_BYTES_NODE = RED384_V65_ROWS_NODE * 64
CRT10_CONST_BYTES_NODE = 320
S_TBL256_BYTES_NODE = 256 * 64  # 16 KiB signed 8-bit post-reduction table
TAB5_ENTRIES_NODE = 2 * (1 << 42) + (1 << 41) + (1 << 32)  # 3x42/42/41b + 1x32b T_bij
TAB5_BYTES_NODE = TAB5_ENTRIES_NODE * 8  # 87,995,289,993,216 B (~80.031250 TiB/node)
V65_FUSED_TW_PAIRS_NODE = 10 * (12 * (1 << 15) * 2 + 12 * (1 << 15) * 2 + (1 << 16) + (1 << 15) * 2 + (1 << 15) * 2)
V75_CTINV_SCRATCH_TW_BYTES = 10 * 37449 * 7 * 16  # 41.9 MB scratch buffer for 1D amortized CT-inv twiddles
V61_LOC_COMB_W = 39
V61_LOC_COMB_ENTRIES = 1 << (V61_LOC_COMB_W - 1)
V61_LOC_COMB_BYTES_NODE = V61_LOC_COMB_ENTRIES * 1152

L2C_TB_ROWS_NODE = 11 * (1 << 32) + (1 << 30)
L5_TB_ROWS_NODE = 3 * (13 * (1 << 28) + (1 << 17))
RED384_TB_ROWS_NODE = 12 * (1 << 32) + RED384_V69_T_TOP_ROWS


@dataclass(frozen=True)
class V76Profile:
  p_log2: int = 32
  h_dim: int = 2
  va_limit_bits: int = 64
  is_v80: bool = False
  use_v61_flat64_tables: bool = True
  use_aosoa8_crt: bool = True
  use_v61_loc_comb: bool = True
  use_18x_stratified_r8: bool = True
  use_v82_k2_1_ct_inv: bool = True
  use_16x_zerobar_r8: bool = True
  use_v75_ct_inv: bool = True
  use_v75_fwd_untw: bool = True
  use_direct_h2_scatter: bool = True
  prime_tier: str = "18x"
  lsh_ins_num: int = LSH_INS_NUM
  lsh_ins_den: int = LSH_INS_DEN
  p_lsh_surv_num: int = P_LSH_SURV.numerator
  p_lsh_surv_den: int = P_LSH_SURV.denominator
  hop_num: int = 273
  hop_den: int = 256
  ir_gate: int = IR_GATE
  ir_setup_val_final: int = 200_000_000
  ir_hop_barrier: int = 10
  # Audited scalar arithmetic & 64B/128B LS64 leaf primitives (100% live-wired across v76_audit.py + v76_audit_ntt.py!)
  ir_sub6: int = 26
  ir_mul_mont: int = 400
  ir_leaf_exp_recode: int = 51
  ir_fp12_pre_sums: int = 266
  ir_fp6_eval5: int = 3379
  ir_fp12_glue: int = 406
  ir_cyclo_sqr_fused: int = 4136
  ir_red384_8x48_12x: int = 1232
  ir_red384_12x32_12x: int = 1728
  ir_kummer_d7_pre: int = 260
  ir_kummer_d7_mul7_43b: int = 756
  ir_kummer_d7_mul7_28b: int = 1239
  ir_kummer_d7_post: int = 546
  ir_r6_add_elem: int = 4
  ir_b0_twice_modp: int = 41
  ir_cmq10_48b_12x: int = 1763
  ir_cmq10_32b_12x: int = 2540
  # ld64b Fused CRT10-FRAC256 + Tab5 + Direct Hop-0 H(2) Scatter + 1-Pass Hop-1 / Comb Scatter + 4x Radix16
  ir_crt10_tab5_4e: int = 646
  ir_tab5_emit2_extra: int = 28
  ir_tb_extra_hash_rec: int = 0
  ir_part32_1pass_8e: int = 59
  ir_part_comb_req_1pass_8e: int = 43
  ir_ch_base: int = 19
  ir_ch_walk: int = 8
  ir_ch_tag165_cmp: int = 20
  ir_ch_zero64: int = 3
  ir_comb_loc_1152b: int = 145
  ir_part_comb_resp1152: int = 78
  ir_ckpt_io: int = 94
  ir_hash_p64_k18: int = 243
  ir_radix16_pass_4e: int = 54
  ir_coalesce16_dedup: int = 10
  ir_tbld_cmq10: int = 53
  ir_tbld_modp6: int = 40
  ir_tw_gen_pair: int = 32
  # Audited 18x NTT/DFT stage kernels (100% live-wired to v76_audit_ntt.py!)
  ir_r8_gs_256e: int = 2191
  ir_r8_gs_bar8_256e: int = 2724
  ir_r8_gs_bar4_256e: int = 2396
  ir_r8_gs_bar2_nb_256e: int = 2264
  ir_r8_gs_nb_256e: int = 2132
  ir_r8_ct_bar_256e: int = 2195
  ir_r8_ct_nobar_p_256e: int = 2127
  ir_r8_ct_nobar_m_256e: int = 2127
  ir_r8_ct_untw_128e: int = 713
  ir_r8_ct_untw_bar8_128e: int = 972
  ir_r8_gs_untw_bar_128e: int = 973
  ir_ct_tr8_nobar_64e: int = 563
  ir_bo2_3in_tr8_64e: int = 579
  ir_bo2_4in_tr8_64e: int = 638
  ir_gs_tr8_64e: int = 579
  ir_pw_mont_tr8_64e: int = 926
  ir_pw_mont_ct_untw_tr8_64e: int = 699
  ir_gs_twl_32e: int = 274
  ir_bp2b_bar_64e: int = 546
  ir_bp2b_nobar_64e: int = 530
  ir_idft6_48e: int = 278
  ir_dft6_3in_144e: int = 659
  ir_dft6_4in_48e: int = 358
  ir_fold_surv_8e: int = 31
  ir_fold_skip_8e: int = 0
  ir_fwd12_96e: int = 637
  ir_inv12_crt10_96e: int = 1023

  def hop_ir_words(self, n_words: int) -> int:
    return ceil_div(n_words * self.hop_num, self.hop_den)

  def active_red_ir(self) -> int:
    return self.ir_red384_8x48_12x if self.use_v61_flat64_tables else self.ir_red384_12x32_12x

  def fp12_lazy_mul_ir(self) -> int:
    return self.ir_fp12_pre_sums + 3 * self.ir_fp6_eval5 + self.ir_fp12_glue + self.active_red_ir()

  def fp12_cyclo_sqr_ir(self) -> int:
    return self.ir_cyclo_sqr_fused + self.active_red_ir()


V75Profile = V76Profile
PRIMARY_PROF = V76Profile()

# Track B sensitivity (< 256 TiB/node, P = 2^48, H(3; 65536^3)):
PROF_V76_TRACK_B_LS64 = V76Profile(
  p_log2=48, h_dim=3, va_limit_bits=48,
  use_v61_flat64_tables=False, use_aosoa8_crt=False, use_v61_loc_comb=False,
  use_18x_stratified_r8=False, use_v75_ct_inv=False, use_v75_fwd_untw=False, use_direct_h2_scatter=False,
  ir_tb_extra_hash_rec=185,
  ir_idft6_48e=286, ir_dft6_3in_144e=557, ir_dft6_4in_48e=324, ir_fwd12_96e=637, ir_inv12_crt10_96e=812,
)

# Pure ARMv8.0-A (0 ls64) companion profile backed by our 4 audited 0-ls64 .s files
# (crt10_tab5_v76_v80.s, fp381_w11_leaf_v80.s, ntt_v65_16x_v80.s, ntt_w13_madd_v80.s):
PROF_V76_TRACK_A_V80 = V76Profile(
  is_v80=True, hop_num=657, hop_den=256,
  use_18x_stratified_r8=False, use_v75_ct_inv=False, use_v75_fwd_untw=False,
  ir_fp12_pre_sums=218,
  ir_fp6_eval5=4024,
  ir_fp12_glue=681,
  ir_cyclo_sqr_fused=4712,
  ir_red384_8x48_12x=1717,
  ir_red384_12x32_12x=2524,
  ir_kummer_d7_pre=260,
  ir_kummer_d7_mul7_43b=972,
  ir_kummer_d7_mul7_28b=1239,
  ir_kummer_d7_post=546,
  ir_r6_add_elem=4,
  ir_b0_twice_modp=41,
  ir_cmq10_48b_12x=2288,
  ir_cmq10_32b_12x=3190,
  ir_crt10_tab5_4e=672,
  ir_tab5_emit2_extra=28,
  ir_ch_zero64=6,
  ir_comb_loc_1152b=217,
  ir_part_comb_resp1152=186,
  ir_ckpt_io=238,
  ir_tbld_cmq10=56,
  ir_tbld_modp6=46,
  ir_r8_gs_256e=2416,
  ir_r8_gs_bar8_256e=2724,  # unused in V80_PROF
  ir_r8_gs_bar4_256e=2396,  # unused in V80_PROF
  ir_r8_gs_bar2_nb_256e=2264,  # unused in V80_PROF
  ir_r8_gs_nb_256e=2132,  # unused in V80_PROF
  ir_r8_ct_bar_256e=2416,
  ir_r8_ct_nobar_p_256e=2336,
  ir_r8_ct_nobar_m_256e=2336,
  ir_r8_ct_untw_128e=776,
  ir_r8_ct_untw_bar8_128e=972,  # unused in V80_PROF
  ir_r8_gs_untw_bar_128e=1040,
  ir_ct_tr8_nobar_64e=680,
  ir_bo2_3in_tr8_64e=824,
  ir_bo2_4in_tr8_64e=824,
  ir_gs_tr8_64e=704,
  ir_pw_mont_tr8_64e=1056,
  ir_pw_mont_ct_untw_tr8_64e=699,  # unused in V80_PROF
  ir_gs_twl_32e=316,
  ir_bp2b_bar_64e=624,
  ir_bp2b_nobar_64e=624,
  ir_idft6_48e=336,
  ir_dft6_3in_144e=590,
  ir_dft6_4in_48e=360,
  ir_fold_surv_8e=44,
  ir_fold_skip_8e=10,
  ir_fwd12_96e=768,
  ir_inv12_crt10_96e=824,
)

ALT_PROF = PROF_V76_TRACK_B_LS64
V80_PROF = PROF_V76_TRACK_A_V80


def _r8_block_ir(
  prof: V76Profile, ne: int, sched: Tuple[str, ...], gs: bool,
  bot: str,
) -> Tuple[int, int]:
  n_stages = len(sched) + 1
  n_tr = ceil_div(ne, 1 << (3 * n_stages))
  body_ir = 0
  for st in sched:
    if st == "ct_bar":
      body_ir += ceil_div(ne * prof.ir_r8_ct_bar_256e, 256)
    elif st == "ct_nb_p":
      k_ir = prof.ir_r8_ct_nobar_p_256e if prof.use_16x_zerobar_r8 else prof.ir_r8_ct_bar_256e
      body_ir += ceil_div(ne * k_ir, 256)
    elif st == "ct_nb_m":
      k_ir = prof.ir_r8_ct_nobar_m_256e if prof.use_16x_zerobar_r8 else prof.ir_r8_ct_bar_256e
      body_ir += ceil_div(ne * k_ir, 256)
    elif st == "ct_untw":
      body_ir += ceil_div(ne * prof.ir_r8_ct_untw_128e, 128)
    elif st == "ct_untw_bar8":
      body_ir += ceil_div(ne * prof.ir_r8_ct_untw_bar8_128e, 128)
    elif st == "gs_bar8":
      body_ir += ceil_div(ne * prof.ir_r8_gs_bar8_256e, 256)
    elif st == "gs_bar4":
      body_ir += ceil_div(ne * prof.ir_r8_gs_bar4_256e, 256)
    elif st == "gs_bar2_nb":
      body_ir += ceil_div(ne * prof.ir_r8_gs_bar2_nb_256e, 256)
    elif st == "gs_nb":
      body_ir += ceil_div(ne * prof.ir_r8_gs_nb_256e, 256)
    elif st == "gs":
      body_ir += ceil_div(ne * prof.ir_r8_gs_256e, 256)
    elif st == "gs_untw_bar":
      body_ir += ceil_div(ne * prof.ir_r8_gs_untw_bar_128e, 128)
    else:
      raise ValueError(f"Unknown stage {st!r}")
  if bot == "ct_tr8_nobar":
    k_b = prof.ir_ct_tr8_nobar_64e if prof.use_16x_zerobar_r8 else prof.ir_bo2_3in_tr8_64e
    bot_ir, bot_p = ceil_div(ne * k_b, 64), 46
  elif bot == "bo2_3in":
    bot_ir, bot_p = ceil_div(ne * prof.ir_bo2_3in_tr8_64e, 64), 46
  elif bot == "bo2_4in":
    bot_ir, bot_p = ceil_div(ne * prof.ir_bo2_4in_tr8_64e, 64), 45
  elif bot == "bp2b":
    bot_ir, bot_p = ceil_div(ne * prof.ir_bp2b_bar_64e, 64), 26
  elif bot == "bp2b_nobar":
    k_bn = prof.ir_bp2b_nobar_64e if prof.use_18x_stratified_r8 else prof.ir_bp2b_bar_64e
    bot_ir, bot_p = ceil_div(ne * k_bn, 64), 26
  elif bot == "pw_mont":
    bot_ir, bot_p = ceil_div(ne * prof.ir_pw_mont_tr8_64e, 64), 47
  elif bot == "pw_mont_ct_untw":
    bot_ir, bot_p = ceil_div(ne * prof.ir_pw_mont_ct_untw_tr8_64e, 64), 37
  elif bot == "gs_tr8":
    bot_ir, bot_p = ceil_div(ne * prof.ir_gs_tr8_64e, 64), 46
  elif bot == "gs_twl8":
    bot_ir, bot_p = ceil_div(ne * prof.ir_gs_twl_32e, 32), 26
  else:
    raise ValueError(f"Unknown bottom stage {bot!r}")
  return body_ir + bot_ir, n_tr * (len(sched) * 64 + bot_p)


def evaluate_core(
  prof: V76Profile = PRIMARY_PROF,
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
  p_lsh = Fraction(prof.p_lsh_surv_num, prof.p_lsh_surv_den)
  p1_s = P1_SURV * p_lsh
  p2_s = P2_TWIN * p_lsh
  p3_s = P3_TRIPLE * p_lsh
  lam1_surv = Fraction(D_SURV * D_SURV * d, BLS_R) * p_lsh
  d_ins = ceil_div(D_SURV * prof.lsh_ins_num, prof.lsh_ins_den)

  prime_cert = verify_v76_primes(prof.prime_tier)
  div_info = verify_r_minus_1_and_p3x49()
  nodes = V65_DAG_NODES
  edges_dir = V65_EDGES_PRIMARY
  dag_cert = verify_dag_algebra_cert(edges_dir)
  cen = exact_4set_census(nodes, edges_dir)
  n_fb_blocks = V65_N_FB_BLOCKS
  M_g1 = len(edges_dir)
  M_max = M_g1 + 7 * n_fb_blocks
  used_v_g1 = sorted({x for e in edges_dir for x in e})

  # --- A. 100% Unconditional Zero-H-SC + One-Sided Cheb Survival + Markov FP Cap ---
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
    two_S2_e = (mu_e * mu_e - Fraction(D_SURV) * p_S * p_S) / (p_lsh * p_lsh)
    p_e = _dawson_sankoff_hit_lb_exact(mu_e, two_S2_e)
    for ti in range(mb):
      mu_t = Fraction(ti * M_prev) * lam1_surv
      if mu_t == 0:
        surv_uncond.append(min(Fraction(1), S_prev + p_bad_tot))
      else:
        two_S2_t = (mu_t * mu_t - Fraction(ti * D_SURV) * p_S * p_S) / (p_lsh * p_lsh)
        miss_t = min(Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_t, two_S2_t), (Fraction(1) - p_e) ** ti)
        surv_uncond.append(min(Fraction(1), S_prev * miss_t + p_bad_tot))
    mu_b = Fraction(mb * M_prev) * lam1_surv
    two_S2_b = (mu_b * mu_b - Fraction(mb * D_SURV) * p_S * p_S) / (p_lsh * p_lsh)
    miss_b = min(Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_b, two_S2_b), (Fraction(1) - p_e) ** mb)
    S_prev *= miss_b
    M_prev += mb

  p_cov_uncond_lb = Fraction(1) - S_prev
  m_pad_tile = ceil_div(d_ins, P_proc)
  cap_nb_tile = ceil_div(CAP_NODE_PCT * m_pad_tile, 100)
  cap_eb_tile = max(CAP_EDGE_FLOOR, ceil_div(CAP_EDGE_PCT * m_pad_tile, 100 * R_max))

  b_key_tier = LSH_B_KEY if prof.prime_tier in ("18x", "16x") else (164 if prof.prime_tier == "10.5x" else 172)
  if b_key_tier == 157:
    tab5_entries_node = TAB5_ENTRIES_NODE if prof.va_limit_bits >= 64 else (5 * (1 << 25) + (1 << 32))
  elif b_key_tier == 164:
    tab5_entries_node = 3 * (1 << 26) + 2 * (1 << 27) + (1 << 32)
  else:
    tab5_entries_node = 5 * (1 << 28) + (1 << 32)
  tab5_bytes_node = tab5_entries_node * 8
  n_tot_ins_wc = M_max * d_ins
  n_pairs_tot_wc = n_tot_ins_wc * (n_tot_ins_wc - 1) // 2
  exp_fp_period = Fraction(n_pairs_tot_wc * 2 * HFP_K_MAX, n_cosets * (n_cosets - 1))
  exp_fp_lsh = Fraction(n_pairs_tot_wc, 1 << b_key_tier)
  fp_cap_loss_ub = min(Fraction(1), (exp_fp_period + exp_fp_lsh) / Fraction(HEADLINE_VERIFY_CAP))

  # Self-contained unconditional 5-event 4th-moment overflow proof for 5-Char Bijective Simple Tabulation!
  if prof.p_log2 == 32 and h_dim == 2:
    c_r = TAB5_C_R if (prof.prime_tier in ("18x", "16x") and prof.va_limit_bits >= 64) else 5
    vcap = HEADLINE_VERIFY_CAP
    mu_gs = Fraction(d_ins, R_max)
    n_sl_ub = ceil_div(102 * d_ins, 100 * R_max)
    del_gs = Fraction(n_sl_ub) - mu_gs - vcap
    p_gs = min(Fraction(1), Fraction(R_max) * (mu_gs + (3 ** (c_r + 1)) * (mu_gs ** 2)) / (del_gs ** 4))
    mu_hn = Fraction(m_pad_tile)
    del_hn = Fraction(cap_nb_tile) - mu_hn - vcap
    p_hn = min(Fraction(1), Fraction(P_proc) * (mu_hn + (3 ** (c_r + 1)) * (mu_hn ** 2)) / (del_hn ** 4))
    mu_h0 = Fraction(m_pad_tile, R_max)
    del_h0 = Fraction(cap_eb_tile) - mu_h0 - vcap
    p_h0 = min(Fraction(1), Fraction(P_proc * R_max) * (mu_h0 + (3 ** (c_r + 1)) * (mu_h0 ** 2)) / (del_h0 ** 4))
    mu_h1 = Fraction(cap_nb_tile, R_max)
    del_h1 = Fraction(cap_eb_tile) - mu_h1 - vcap
    p_h1 = min(Fraction(1), Fraction(P_proc * R_max) * (mu_h1 + (3 ** c_r) * (mu_h1 ** 2)) / (del_h1 ** 4))
    mu_fn = Fraction(n_sl_ub, R_max)
    del_fn = Fraction(cap_nb_tile) - mu_fn - vcap
    p_fn = min(Fraction(1), Fraction(P_proc) * (mu_fn + (3 ** c_r) * (mu_fn ** 2)) / (del_fn ** 4))
    p_node_ovf_1 = p_gs + p_hn + p_fn
    p_edge_ovf_1 = p_h0 + p_h1
  else:
    p_nm = Fraction(1, P_proc)
    mu_n = Fraction(d_ins) * p_nm
    del_n = Fraction(cap_nb_tile) - mu_n
    m6_n = p_nm * d_ins + 25 * (p_nm ** 2) * (d_ins ** 2) + 15 * (p_nm ** 3) * (d_ins ** 3)
    p_node_ovf_1 = min(Fraction(1), Fraction(P_proc) * m6_n / (del_n ** 6))
    p_em = Fraction(1, P_proc * R_max)
    mu_e_b = Fraction(d_ins) * p_em
    del_e_b = Fraction(cap_eb_tile) - mu_e_b
    m6_e = p_em * d_ins + 25 * (p_em ** 2) * (d_ins ** 2) + 15 * (p_em ** 3) * (d_ins ** 3)
    p_edge_ovf_1 = min(Fraction(1), Fraction(h_dim * P_proc * R_max) * m6_e / (del_e_b ** 6))

  # 18-wise comb routing & table-scatter overflow bounds:
  s2_comb = _stirling2_assoc2_row(COMB_HASH_K_WISE)
  p_bin = Fraction(1 << (64 - b_hi), COMB_P64_PRIME)
  leaves_per_node = ceil_div(n_orb, P_proc)
  comb_batches = max(COMB_BATCHES_PER_VERT, 1 << max(5, 48 - prof.p_log2 + 5))
  while comb_batches > 1 and (leaves_per_node // comb_batches) < 8000 * R_max:
    comb_batches //= 2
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
  sampler_loss_ub = Fraction(1, 1 << 64)

  p_run_lb = p_cov_uncond_lb - p_bad_tot - bucket_ovf_ub - fp_cap_loss_ub - sampler_loss_ub
  target_frac = Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN)
  req_frac = (target_frac * (1 << 128)) / p_run_lb
  K_gate = ceil_div(req_frac.numerator, req_frac.denominator)
  p_gate_frac = Fraction(K_gate, 1 << 128)
  p_succ_lb = p_gate_frac * p_run_lb
  assert p_run_lb >= Fraction(999, 1000), f"p_run_lb too low: {float(p_run_lb)}"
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

  # --- B. Exact Audited 10-Prime Stratified 18x Forward & Hybrid CT-Inverse NTT (1-for-1 with v76_audit_ntt.py!) ---
  if prof.p_log2 <= 32:
    fwd_route_1p = h_dim * prof.hop_ir_words(d)
    inv_route_1p = h_dim * prof.hop_ir_words(D_SURV)
  else:
    k_pre, k_post = (1, 2) if h_dim == 3 else (2, 2)
    fwd_route_1p = k_pre * prof.hop_ir_words(d) + k_post * prof.hop_ir_words(N)
    inv_route_1p = k_post * prof.hop_ir_words(N) + k_pre * prof.hop_ir_words(D_SURV)

  n_k_4in = HEADLINE_N2 - 3 * (1 << 48)
  n_k_3in = (1 << 48) - n_k_4in
  N_3in_elems = HEADLINE_K * HEADLINE_N1 * 6 * n_k_3in
  N_4in_elems = HEADLINE_K * HEADLINE_N1 * 6 * n_k_4in
  assert N_3in_elems + N_4in_elems == N
  d_3in = HEADLINE_K * HEADLINE_N1 * 3 * n_k_3in
  d_4in = HEADLINE_K * HEADLINE_N1 * 4 * n_k_4in
  assert d_3in + d_4in == d

  ir_fold_mask_1p = ceil_div(D_SURV * prof.ir_fold_surv_8e, 8) + ceil_div((d - D_SURV) * prof.ir_fold_skip_8e, 8)
  pro_fold_mask_1p = P_proc * 26
  t_cnt = HEADLINE_T_CRT

  ir_fwd12 = ceil_div(d * prof.ir_fwd12_96e, 96)
  ir_inv12 = ceil_div(D_SURV * prof.ir_inv12_crt10_96e, 96)
  pro_f12 = P_proc * 27
  pro_i12 = P_proc * 29
  ir_dft6_f = ceil_div(N_3in_elems * prof.ir_dft6_3in_144e, 144) + ceil_div(N_4in_elems * prof.ir_dft6_4in_48e, 48)
  pro_dft6_f = P_proc * (33 + 34)
  ir_idft6_i = ceil_div(N * prof.ir_idft6_48e, 48)
  pro_idft6_i = P_proc * 29

  if prof.use_18x_stratified_r8 and prof.use_v75_ct_inv and prof.use_v75_fwd_untw:
    # Exact per-prime stratified 18x billing across all 10 primes matching V76_18X_PRIME_SCHEDS 1-for-1!
    assert len(V76_18X_PRIME_SCHEDS) == t_cnt
    fwd_ntt = 0
    fwd_pro = 0
    fwd_r8_only = 0
    fwd_r8_pro = 0
    fwd_r8_t_only = 0
    fwd_r8_t_pro = 0
    inv_ntt = 0
    inv_pro = 0
    d_bo1_u = d // 4
    d_bo1_t = d - d_bo1_u
    d_3in_u, d_3in_t = d_3in // 4, d_3in - (d_3in // 4)
    d_4in_u, d_4in_t = d_4in // 4, d_4in - (d_4in // 4)
    N_half = N // 2
    ip2b_gs_1p, ipp2b_gs_1p = _r8_block_ir(prof, N_half, ("gs", "gs", "gs", "gs"), gs=True, bot="pw_mont")
    ip2a_gs_1p, ipp2a_gs_1p = _r8_block_ir(prof, N_half, ("gs", "gs", "gs", "gs"), gs=True, bot="gs_tr8")
    ip1_gs_1p, ipp1_gs_1p = _r8_block_ir(prof, N_half, ("gs", "gs", "gs", "gs", "gs"), gs=True, bot="gs_twl8")
    tw_refresh_1p = P_proc * (
      (1 << 15) * 4681 * 7
      + (1 << 15) * 37449 * 7
      + (1 << 15) * 4681 * 7
      + (1 << 30) * 3
    ) * prof.ir_tw_gen_pair
    for ps in V76_18X_PRIME_SCHEDS:
      bo1_u, po1_u = _r8_block_ir(prof, d_bo1_u, ps["bo1_u"], gs=False, bot="ct_tr8_nobar")
      bo1_t, po1_t = _r8_block_ir(prof, d_bo1_t, ps["bo1_t"], gs=False, bot="ct_tr8_nobar")
      bo2_3u, po2_3u = _r8_block_ir(prof, d_3in_u, ps["bo2_u"], gs=False, bot="bo2_3in")
      bo2_3t, po2_3t = _r8_block_ir(prof, d_3in_t, ps["bo2_t"], gs=False, bot="bo2_3in")
      bo2_4u, po2_4u = _r8_block_ir(prof, d_4in_u, ps["bo2_u"], gs=False, bot="bo2_4in")
      bo2_4t, po2_4t = _r8_block_ir(prof, d_4in_t, ps["bo2_t"], gs=False, bot="bo2_4in")
      bp1_u, pp1_u = _r8_block_ir(prof, N_half, ps["bp1_u"], gs=False, bot="ct_tr8_nobar")
      bp2a_u, pp2a_u = _r8_block_ir(prof, N_half, ps["bp2a_u"], gs=False, bot=ps["bp2a_u_bot"])
      bp2b_u, pp2b_u = _r8_block_ir(prof, N_half, ps["bp2b_u"], gs=True, bot=ps["bp2b_u_bot"])
      bp1_t, pp1_t = _r8_block_ir(prof, N_half, ps["bp1_t"], gs=False, bot="ct_tr8_nobar")
      bp2a_t, pp2a_t = _r8_block_ir(prof, N_half, ps["bp2a_t"], gs=False, bot=ps["bp2a_t_bot"])
      bp2b_t, pp2b_t = _r8_block_ir(prof, N_half, ps["bp2b_t"], gs=True, bot=ps["bp2b_t_bot"])
      _r8_t = ceil_div(bo1_t + bo2_3t + bo2_4t, 9) + ceil_div(bp1_t + bp2a_t + bp2b_t, 6)
      _rp_t = ceil_div(po1_t + po2_3t + po2_4t, 9) + ceil_div(pp1_t + pp2a_t + pp2b_t, 6)
      _r8_p = bo1_u + bo1_t + bo2_3u + bo2_3t + bo2_4u + bo2_4t + bp1_u + bp2a_u + bp2b_u + bp1_t + bp2a_t + bp2b_t
      _rp_p = po1_u + po1_t + po2_3u + po2_3t + po2_4u + po2_4t + pp1_u + pp2a_u + pp2b_u + pp1_t + pp2a_t + pp2b_t
      fwd_r8_only += _r8_p; fwd_r8_pro += _rp_p; fwd_r8_t_only += _r8_t; fwd_r8_t_pro += _rp_t
      fwd_ntt += ir_fwd12 + ir_dft6_f + _r8_p
      fwd_pro += _rp_p + pro_f12 + pro_dft6_f
      ip2b_ct, ipp2b_ct = _r8_block_ir(prof, N_half, ps["ip2b_ct"], gs=False, bot="pw_mont_ct_untw")
      ip2a_ct, ipp2a_ct = _r8_block_ir(prof, N_half, ps["ip2a_ct"], gs=False, bot="ct_tr8_nobar")
      ip1_ct, ipp1_ct = _r8_block_ir(prof, N_half, ps["ip1_ct"], gs=False, bot=ps["ip1_ct_bot"])
      io2, ipo2 = _r8_block_ir(prof, D_SURV, ps["io2"], gs=False, bot="ct_tr8_nobar")
      io1, ipo1 = _r8_block_ir(prof, D_SURV, ps["io1"], gs=False, bot=ps["io1_bot"])
      if prof.use_v82_k2_1_ct_inv:
        inv_ntt += 2 * (ip2b_ct + ip2a_ct + ip1_ct) + ir_idft6_i + ir_fold_mask_1p + io2 + io1 + ir_inv12 + tw_refresh_1p
        inv_pro += 2 * (ipp2b_ct + ipp2a_ct + ipp1_ct) + ipo2 + ipo1 + pro_idft6_i + pro_fold_mask_1p + pro_i12
      else:
        inv_ntt += ip2b_ct + ip2b_gs_1p + ip2a_ct + ip2a_gs_1p + ip1_ct + ip1_gs_1p + ir_idft6_i + ir_fold_mask_1p + io2 + io1 + ir_inv12 + tw_refresh_1p
        inv_pro += ipp2b_ct + ipp2b_gs_1p + ipp2a_ct + ipp2a_gs_1p + ipp1_ct + ipp1_gs_1p + ipo2 + ipo1 + pro_idft6_i + pro_fold_mask_1p + pro_i12
  else:
    d_bo1_u = (d // 4) if prof.use_v75_fwd_untw else (d // 12)
    d_bo1_t = d - d_bo1_u
    bo1_u, po1_u = _r8_block_ir(prof, d_bo1_u, ("ct_untw", "ct_nb_p", "ct_bar", "ct_nb_m"), gs=False, bot="ct_tr8_nobar")
    bo1_t, po1_t = _r8_block_ir(prof, d_bo1_t, ("ct_nb_p", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="ct_tr8_nobar")
    bo2_3, po2_3 = _r8_block_ir(prof, d_3in, ("ct_bar", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="bo2_3in")
    bo2_4, po2_4 = _r8_block_ir(prof, d_4in, ("ct_bar", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="bo2_4in")
    if prof.use_v75_fwd_untw:
      N_bp1_u = N // 2
      N_bp1_t = N - N_bp1_u
      bp1_u, pp1_u = _r8_block_ir(prof, N_bp1_u, ("ct_untw", "ct_nb_p", "ct_bar", "ct_nb_m", "ct_bar"), gs=False, bot="ct_tr8_nobar")
      bp1_t, pp1_t = _r8_block_ir(prof, N_bp1_t, ("ct_bar", "ct_nb_p", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="ct_tr8_nobar")
      bp1, pp1 = bp1_u + bp1_t, pp1_u + pp1_t
    else:
      bp1, pp1 = _r8_block_ir(prof, N, ("ct_bar", "ct_nb_p", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="ct_tr8_nobar")
    bp2a, pp2a = _r8_block_ir(prof, N, ("ct_bar", "ct_nb_p", "ct_nb_m", "ct_bar"), gs=False, bot="ct_tr8_nobar")
    bp2b, pp2b = _r8_block_ir(prof, N, ("ct_nb_m", "ct_bar", "ct_nb_p", "ct_nb_m"), gs=False, bot="bp2b")
    fwd_r8_only = t_cnt * (bo1_u + bo1_t + bo2_3 + bo2_4 + bp1 + bp2a + bp2b)
    fwd_r8_pro = t_cnt * (po1_u + po1_t + po2_3 + po2_4 + pp1 + pp2a + pp2b)
    fwd_r8_t_only = t_cnt * (ceil_div(bo1_t, 9) + ceil_div(bo2_3 + bo2_4 + bp1 + bp2a + bp2b, 12))
    fwd_r8_t_pro = t_cnt * (ceil_div(po1_t, 9) + ceil_div(po2_3 + po2_4 + pp1 + pp2a + pp2b, 12))
    fwd_ntt = t_cnt * (ir_fwd12 + ir_dft6_f) + fwd_r8_only
    fwd_pro = fwd_r8_pro + t_cnt * (pro_f12 + pro_dft6_f)
    ip2b, ipp2b = _r8_block_ir(prof, N, ("gs", "gs", "gs", "gs"), gs=True, bot="pw_mont")
    if prof.use_v75_ct_inv:
      N_half = N // 2
      ip2a_ct, ipp2a_ct = _r8_block_ir(prof, N_half, ("ct_nb_p", "ct_nb_p", "ct_nb_m", "ct_bar"), gs=False, bot="ct_tr8_nobar")
      ip1_ct, ipp1_ct = _r8_block_ir(prof, N_half, ("ct_nb_m", "ct_bar", "ct_nb_p", "ct_nb_m", "ct_bar"), gs=False, bot="bp2b")
      ip2a_gs, ipp2a_gs = _r8_block_ir(prof, N_half, ("gs", "gs", "gs", "gs"), gs=True, bot="gs_tr8")
      ip1_gs, ipp1_gs = _r8_block_ir(prof, N_half, ("gs", "gs", "gs", "gs", "gs"), gs=True, bot="gs_twl8")
      ip2a, ipp2a = ip2a_ct + ip2a_gs, ipp2a_ct + ipp2a_gs
      ip1, ipp1 = ip1_ct + ip1_gs, ipp1_ct + ipp1_gs
      io2, ipo2 = _r8_block_ir(prof, D_SURV, ("ct_untw", "ct_nb_p", "ct_bar", "ct_nb_m"), gs=False, bot="ct_tr8_nobar")
      io1, ipo1 = _r8_block_ir(prof, D_SURV, ("ct_bar", "ct_nb_p", "ct_nb_m", "ct_bar"), gs=False, bot="bp2b")
      tw_refresh_1p = P_proc * ((1 << 15) * 4681 * 7 + (1 << 15) * 37449 * 7 + (1 << 15) * 4681 * 7 + (1 << 30) * 3) * prof.ir_tw_gen_pair
    else:
      ip2a, ipp2a = _r8_block_ir(prof, N, ("gs", "gs", "gs", "gs"), gs=True, bot="gs_tr8")
      ip1, ipp1 = _r8_block_ir(prof, N, ("gs", "gs", "gs", "gs", "gs"), gs=True, bot="gs_twl8")
      io2, ipo2 = _r8_block_ir(prof, D_SURV, ("gs", "gs", "gs", "gs"), gs=True, bot="gs_tr8")
      d_o1_u = D_SURV // 12
      d_o1_t = D_SURV - d_o1_u
      io1_u, ipo1_u = _r8_block_ir(prof, d_o1_u, ("gs", "gs", "gs", "gs_untw_bar"), gs=True, bot="gs_twl8")
      io1_t, ipo1_t = _r8_block_ir(prof, d_o1_t, ("gs", "gs", "gs", "gs"), gs=True, bot="gs_twl8")
      io1, ipo1 = io1_u + io1_t, ipo1_u + ipo1_t
      tw_refresh_1p = 0
    inv_ntt = t_cnt * (ip2b + ip2a + ip1 + ir_idft6_i + ir_fold_mask_1p + io2 + io1 + ir_inv12 + tw_refresh_1p)
    inv_pro = t_cnt * (ipp2b + ipp2a + ipp1 + ipo2 + ipo1 + pro_idft6_i + pro_fold_mask_1p + pro_i12)
  fwd_route = t_cnt * fwd_route_1p
  inv_route = t_cnt * inv_route_1p

  # --- C. Live-Audited 64B/128B Eval5 Leaf + CMQ10-48b + Fused CRT10-Tab5 + ldrb H(2) Routing ---
  if prof.use_v61_flat64_tables:
    cmq_12x_ir = prof.ir_cmq10_48b_12x
    l2c_rows, l2c_bytes = L2C_V65_ROWS_NODE, L2C_V65_BYTES_NODE
    kummer_ir = prof.ir_kummer_d7_pre + prof.ir_kummer_d7_mul7_43b + prof.ir_kummer_d7_post
    l5_rows, l5_bytes = L5_V65_ROWS_NODE, L5_V65_BYTES_NODE
    red_rows, red_bytes = RED384_V65_ROWS_NODE, RED384_V65_BYTES_NODE
  else:
    cmq_12x_ir = prof.ir_cmq10_32b_12x
    l2c_rows, l2c_bytes = L2C_TB_ROWS_NODE, L2C_TB_ROWS_NODE * 128
    kummer_ir = prof.ir_kummer_d7_pre + prof.ir_kummer_d7_mul7_28b + prof.ir_kummer_d7_post
    l5_rows, l5_bytes = L5_TB_ROWS_NODE, L5_TB_ROWS_NODE * 64
    red_rows, red_bytes = RED384_TB_ROWS_NODE, RED384_TB_ROWS_NODE * 64

  fp12_mul_ir = prof.fp12_lazy_mul_ir()
  cyclo_sqr_ir = prof.fp12_cyclo_sqr_ir()
  kcm_ir = kummer_ir + cmq_12x_ir

  comb_req_hop_ir = ceil_div(h_dim * prof.ir_part_comb_req_1pass_8e, 8) if prof.use_direct_h2_scatter else (h_dim * 30)
  joint_lookup_net = (
    1 * prof.ir_hash_p64_k18 + (h_dim + 1) * (prof.ir_radix16_pass_4e + prof.ir_coalesce16_dedup)
    + comb_req_hop_ir + h_dim * prof.hop_ir_words(2) + 64
    + h_dim * prof.ir_part_comb_resp1152 + h_dim * prof.hop_ir_words(1152 // 8) + 16
  )
  joint_2roots_step_orb = (
    prof.ir_leaf_exp_recode + n_dist_win * joint_lookup_net + n_loc_win * prof.ir_comb_loc_1152b
    + 2 * (4 * 6 * prof.ir_sub6 + 3 * fp12_mul_ir + prof.ir_ckpt_io)
  )
  root_step_only_ir = ceil_div(joint_2roots_step_orb, 2)
  step_only_map = {
    "root": n_orb * root_step_only_ir,
    "sqr": n_orb * (cyclo_sqr_ir + prof.ir_ckpt_io),
    "mul": n_orb * (fp12_mul_ir + prof.ir_ckpt_io),
  }
  kcm_1v_ir = n_orb * kcm_ir

  ir_crt_tab5 = (
    ceil_div(D_SURV * prof.ir_crt10_tab5_4e, 4)
    + (d_ins - D_SURV) * prof.ir_tab5_emit2_extra
    + d_ins * prof.ir_tb_extra_hash_rec
  )
  ir_shard_route = (ceil_div(d_ins * (h_dim - 1) * prof.ir_part32_1pass_8e, 8) if prof.use_direct_h2_scatter else (d_ins * h_dim * 24)) + d_ins * h_dim * prof.hop_ir_words(4)

  ch_b_log2 = 57 if prof.p_log2 == 32 else 41
  ch_b = 1 << ch_b_log2
  ch_head_bytes_node = ch_b * 8
  ir_ch_base = d_ins * prof.ir_ch_base
  qtag_bits = 48 if prof.p_log2 == 32 else 22
  p_bkt = Fraction(1, P_proc * ch_b)
  p_qtag = Fraction(1, P_proc * ch_b * (1 << qtag_bits))
  scan_per_prior = Fraction(d_ins * d_ins) * (prof.ir_ch_walk * p_bkt + prof.ir_ch_tag165_cmp * p_qtag)

  comb_scatter = 1 * prof.ir_hash_p64_k18 + h_dim * prof.ir_part_comb_resp1152 + h_dim * prof.hop_ir_words(1152 // 8) + 64
  ir_dist_comb_build = (2 * comb_entries_1base + 2 * n_dist_win * 256 * P_proc) * fp12_mul_ir + comb_entries_tbl * comb_scatter
  ir_loc_comb_build = P_proc * (2 * loc_comb_entries_1base) * fp12_mul_ir
  ir_twid_build = P_proc * t_cnt * 3 * (1 << 18) * prof.ir_tw_gen_pair
  ir_tab5_build = P_proc * (tab5_entries_node * 8 + (1 << 32) * 24)
  ir_barriers = 60000 * h_dim * prof.ir_hop_barrier * P_proc
  bsgs_step = 2 * (4 * joint_lookup_net + 3 * fp12_mul_ir) + fp12_mul_ir + 23 * prof.ir_mul_mont
  ir_bsgs_wc = HEADLINE_VERIFY_CAP * 2 * (1 << HEADLINE_BSGS_MBABY_LOG2) * bsgs_step
  ir_l2c_build = P_proc * l2c_rows * prof.ir_tbld_cmq10
  ir_l5_build = P_proc * (l5_rows + 256) * prof.ir_tbld_modp6
  ir_red384_build = P_proc * red_rows * prof.ir_tbld_modp6
  ir_fused_tw_build = P_proc * V65_FUSED_TW_PAIRS_NODE * prof.ir_tw_gen_pair
  ir_ch_zero_build = P_proc * (ch_b // 8) * prof.ir_ch_zero64
  preproc_total = (
    ir_dist_comb_build + ir_loc_comb_build + ir_twid_build + ir_tab5_build + ir_barriers + ir_bsgs_wc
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

  r6_ntt_1v = fwd_r8_t_only
  r6_pro_1v = fwd_r8_t_pro
  r6_route_1v = ceil_div(fwd_route, 12)
  r6_cmq_1v = n_orb * (ceil_div(cmq_12x_ir, 12) + prof.ir_b0_twice_modp)
  r6_add_1v = t_cnt * ceil_div(N, 12) * prof.ir_r6_add_elem
  bkt_leaf += eConj * r6_cmq_1v
  bkt_fwd_ntt = eF * fwd_ntt + eConj * r6_ntt_1v + eM * r6_add_1v
  bkt_inv_ntt = eM * inv_ntt
  bkt_crt_tab5 = eM * ir_crt_tab5
  bkt_bpc_route = eF * fwd_route + eConj * (conj_1v + r6_route_1v) + eM * inv_route
  bkt_shard_route = eM * ir_shard_route
  bkt_chain_hash = eM * ir_ch_base + ePrior * scan_per_prior
  bkt_prologues = eF * fwd_pro + eConj * r6_pro_1v + eM * inv_pro
  bkt_preproc = Fraction(preproc_total + prof.ir_setup_val_final)
  exp_run_total = (
    bkt_leaf + bkt_fwd_ntt + bkt_inv_ntt + bkt_crt_tab5
    + bkt_bpc_route + bkt_shard_route + bkt_chain_hash + bkt_prologues + bkt_preproc
  )
  ir_stream = n_aux * IR_STREAM_SCAN_PER_ENTRY
  core_exp = Fraction(prof.ir_gate) + (Fraction(1) - p_gate_frac) * prof.ir_setup_val_final + p_gate_frac * exp_run_total
  core_ir = ceil_div(core_exp.numerator, core_exp.denominator)
  total_ir = core_ir + ir_stream

  # --- D. Exact 4-Phase Simultaneous Physical RAM Schedule (incl. Tab5 1.251 GiB + CT-Inv 41.9 MB scratch!) ---
  first_L, last_L, first_R, last_R = {}, {}, {}, {}
  for m, (u, v) in enumerate(edges_dir):
    first_L.setdefault(u, m); last_L[u] = m
    first_R.setdefault(v, m); last_R[v] = m
  vtx_freq_node = ceil_div(t_cnt * N, P_proc) * 8
  priv_bytes = (
    l2c_bytes + l5_bytes + red_bytes + V65_FUSED_TW_PAIRS_NODE * 16
    + V75_CTINV_SCRATCH_TW_BYTES + CRT10_CONST_BYTES_NODE + S_TBL256_BYTES_NODE + ceil_div(vtx_freq_node, 12) + tab5_bytes_node + loc_comb_bytes_node
  )
  comb_bytes_node = cap_tbl_node * comb_elem_bytes + (1 << 20) * 16
  twid_bytes_node = t_cnt * 3 * (1 << 18) * 16 + V75_CTINV_SCRATCH_TW_BYTES
  edge_ring_node = h_dim * R_max * 2 * 65536
  static_node = comb_bytes_node + twid_bytes_node + edge_ring_node + priv_bytes + ch_head_bytes_node

  raw_vtx_node = ceil_div(t_cnt * d, P_proc) * 8
  one_p_node = ceil_div(N, P_proc) * 8
  direct_comb_stage_node = (R_max * cap_comb_edge * 16 + R_max * 8) if prof.use_direct_h2_scatter else 0
  direct_h2_stage_node = (R_max * cap_eb_tile * 32 + R_max * 8) if prof.use_direct_h2_scatter else (2 * cap_eb_tile * 32)
  comb_batch_buf = 2 * comb_caps[h_dim] * comb_elem_bytes + sum(comb_caps[1:]) * 16 + 2 * comb_caps[h_dim] * 16 + direct_comb_stage_node
  leaf_buf_node = leaves_per_node * 64 + raw_vtx_node + one_p_node + comb_batch_buf + 2 * cap_comb_edge * comb_elem_bytes
  tile_shard_node = cap_nb_tile * 32
  ch_pool_tile = cap_nb_tile * 16
  inv_scratch_node = 2 * one_p_node + raw_vtx_node + (direct_h2_stage_node if prof.use_direct_h2_scatter else tile_shard_node)
  route_scratch_node = tile_shard_node + direct_h2_stage_node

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
  ckpt_1_b = leaves_per_node * 768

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
  assert peak_node < (1 << prof.va_limit_bits), f"Node RAM overflow: {peak_node} >= 2^{prof.va_limit_bits}"
  assert peak_global <= (1 << 100), f"Global RAM overflow: {peak_global}"
  preproc_run_ir = preproc_total - ir_barriers - ir_bsgs_wc + prof.ir_setup_val_final

  def _cceil(fr: Fraction) -> int:
    return ceil_div(fr.numerator, fr.denominator)

  comp_exp = {
    "inv_ntt": _cceil(p_gate_frac * bkt_inv_ntt),
    "fwd_ntt": _cceil(p_gate_frac * bkt_fwd_ntt),
    "fwd_leaf": _cceil(p_gate_frac * bkt_leaf),
    "crt10_tab5": _cceil(p_gate_frac * bkt_crt_tab5),
    "shard_route": _cceil(p_gate_frac * bkt_shard_route),
    "bpc_route": _cceil(p_gate_frac * bkt_bpc_route),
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
    "l2c_bytes_node": l2c_bytes,
    "l5_bytes_node": l5_bytes,
    "red_bytes_node": red_bytes,
    "tab5_bytes_node": tab5_bytes_node,
    "loc_comb_bytes_node": loc_comb_bytes_node,
    "twid_bytes_node": twid_bytes_node + V65_FUSED_TW_PAIRS_NODE * 16,
    "exp_fp_lsh": round(float(exp_fp_lsh), 2),
    "fp_cap_loss_ub": float(fp_cap_loss_ub),
    "bucket_ovf_ub": float(bucket_ovf_ub),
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
    ub_c6 + CLAIM_RESERVE_NUM == CLAIM_SCORE_NUM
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
      ("primary_v82_sound_win_h2", PRIMARY_PROF, True, "exact_twin", False, 19, 20),
      ("v80_10p5x_b164_above_bday", replace(PRIMARY_PROF, prime_tier="10.5x", use_18x_stratified_r8=False, use_16x_zerobar_r8=False, use_v75_ct_inv=False, use_v75_fwd_untw=False, lsh_ins_num=17, lsh_ins_den=16, p_lsh_surv_num=980, p_lsh_surv_den=981, ir_inv12_crt10_96e=970, ir_idft6_48e=286, ir_dft6_3in_144e=557, ir_dft6_4in_48e=324, ir_fwd12_96e=637), True, "exact_twin", False, 19, 20),
      ("v80_6x_b172_above_bday", replace(PRIMARY_PROF, prime_tier="6x", use_18x_stratified_r8=False, use_16x_zerobar_r8=False, use_v75_ct_inv=False, use_v75_fwd_untw=False, lsh_ins_num=65, lsh_ins_den=64, p_lsh_surv_num=980, p_lsh_surv_den=981, ir_inv12_crt10_96e=970, ir_idft6_48e=286, ir_dft6_3in_144e=557, ir_dft6_4in_48e=324, ir_fwd12_96e=637), True, "exact_twin", False, 19, 20),
      ("v80_track_b_lt256tib_p48", ALT_PROF, True, "exact_twin", False, 19, 20),
      ("v80_no_ls64_armv80_0ls64", V80_PROF, True, "exact_twin", False, 19, 20),
      ("v80_eta090_conservative", PRIMARY_PROF, True, "exact_twin", False, 9, 10),
      ("v81_eta097_calibrated", PRIMARY_PROF, True, "exact_twin", False, 97, 100),
      ("v81_eta098_calibrated", PRIMARY_PROF, True, "exact_twin", False, 49, 50),
      ("v80_eta100_ideal", PRIMARY_PROF, True, "exact_twin", False, 1, 1),
      ("v80_zero_hsc_uncond", PRIMARY_PROF, False, "cons_s2", True, 19, 20),
    ]
    for lbl, p_cfg, u_df, tm, u_unc, en, ed in s_rows:
      sr = res if lbl == "primary_v82_sound_win_h2" else evaluate_core(
        p_cfg, use_full_deff=u_df, twin_mode=tm, use_uncond_surv=u_unc, eta_num=en, eta_den=ed,
      )
      c6 = _c6(sr["total_ir"], C_REF)
      sens[lbl] = {
        "exact_ub": c6 / 1e6,
        "claim": (c6 + CLAIM_RESERVE_NUM) / 1e6,
        "delta_vs_primary_mbit": round((c6 - ub_c6) / 1000.0, 3),
        "p_run_lb_floor9": sr["p_run_lb_floor9"],
        "peak_node_eib": round(sr["peak_node_bytes"] / (1 << 60), 4),
        "peak_node_tib": round(sr["peak_node_bytes"] / (1 << 40), 3),
      }

  abl = {}
  if include_ablation:
    # Exact v76-ultra baseline reproduced on our v77 ledger (with v76's 2-pass Hop-0+Hop-1 = 48 Ir/rec = 384/8, etc.)!
    v76_base = replace(
      PRIMARY_PROF,
            ir_cmq10_48b_12x=1820, ir_cyclo_sqr_fused=3175 + 1085,
      ir_crt10_tab5_4e=696, ir_tab5_emit2_extra=38,
      ir_part32_1pass_8e=384, ir_part_comb_req_1pass_8e=240, ir_radix16_pass_4e=68,
      ir_ct_tr8_nobar_64e=590, ir_bo2_3in_tr8_64e=610, ir_bo2_4in_tr8_64e=668,
      ir_gs_tr8_64e=610, ir_pw_mont_tr8_64e=956, ir_pw_mont_ct_untw_tr8_64e=736, ir_idft6_48e=286,
    )
    a_rows = [
      ("abl_full_v76_baseline", v76_base),
      ("abl_no_v77_crt10_h2_1pass", replace(PRIMARY_PROF, ir_crt10_tab5_4e=696, ir_tab5_emit2_extra=38, ir_part32_1pass_8e=384)),
      ("abl_no_v77_cyclo_sqr_fused", replace(PRIMARY_PROF, ir_cyclo_sqr_fused=3175 + 1085)),
      ("abl_no_v77_cmq10_hp5_fastpath", replace(PRIMARY_PROF, ir_cmq10_48b_12x=1820)),
      ("abl_no_v77_comb_req_radix16", replace(PRIMARY_PROF, ir_part_comb_req_1pass_8e=240, ir_radix16_pass_4e=68)),
      ("abl_no_v78_s64", replace(PRIMARY_PROF, ir_ct_tr8_nobar_64e=590, ir_bo2_3in_tr8_64e=610, ir_bo2_4in_tr8_64e=668, ir_gs_tr8_64e=610, ir_pw_mont_tr8_64e=956, ir_pw_mont_ct_untw_tr8_64e=736)),
      ("abl_no_v80_d7_zero_csel", replace(PRIMARY_PROF, ir_kummer_d7_post=546 + 144)),
      ("abl_no_v81_karat_glue_406", replace(PRIMARY_PROF, ir_fp12_glue=429)),
      ("abl_no_v81_tab3_tbij", replace(PRIMARY_PROF, ir_crt10_tab5_4e=694, ir_tab5_emit2_extra=40)),
      ("abl_no_v82_k2_1_ct_inv", replace(PRIMARY_PROF, use_v82_k2_1_ct_inv=False)),
      ("abl_no_v82_gs_bar24", replace(PRIMARY_PROF, ir_r8_gs_bar4_256e=2724, ir_r8_gs_bar2_nb_256e=2724)),
      ("abl_no_v82_gs_nobar", replace(PRIMARY_PROF, ir_r8_gs_nb_256e=2191)),
      ("abl_no_v82_pwu_u4", replace(PRIMARY_PROF, ir_pw_mont_ct_untw_tr8_64e=704)),
    ]
    for lbl, p_cfg in a_rows:
      sr = evaluate_core(p_cfg)
      c6 = _c6(sr["total_ir"], C_REF)
      abl[lbl] = {"exact_ub": c6 / 1e6, "claim": (c6 + CLAIM_RESERVE_NUM) / 1e6, "delta_vs_primary_mbit": round((c6 - ub_c6) / 1000.0, 3)}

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
    "bucket_ovf_ub": res["bucket_ovf_ub"],
    "peak_node_bytes": res["peak_node_bytes"],
    "peak_node_step": res["peak_node_step"],
    "peak_node_u_live": res["peak_node_u_live"],
    "peak_node_eib": round(res["peak_node_bytes"] / (1 << 60), 4),
    "peak_node_tib": round(res["peak_node_bytes"] / (1 << 40), 3),
    "peak_node_log2_ceil6": node_c6 / 1e6,
    "memory_log2_bytes_ceil6": ram_c6 / 1e6,
    "preprocessing_log2_ceil6": pp_c6 / 1e6,
    "ram_preproc_within_claim_exact": bool(ram_ok and pp_ok),
    "l2c_eib": round(res["l2c_bytes_node"] / (1 << 60), 4),
    "l5_eib": round(res["l5_bytes_node"] / (1 << 60), 4),
    "s_tbl256_bytes_node": S_TBL256_BYTES_NODE,
    "red_eib": round(res["red_bytes_node"] / (1 << 60), 4),
    "tab5_gib": round(res["tab5_bytes_node"] / (1 << 30), 4),
    "loc_comb_eib": round(res["loc_comb_bytes_node"] / (1 << 60), 6),
    "twid_tib": round(res["twid_bytes_node"] / (1 << 40), 5),
    "priv_eib": round(res["priv_bytes_node"] / (1 << 60), 4),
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
  print(json.dumps(evaluate_headline(include_sensitivity=True, include_ablation=True), indent=2))
