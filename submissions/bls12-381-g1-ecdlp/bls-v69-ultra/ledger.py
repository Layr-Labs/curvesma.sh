"""Self-contained pure-Fraction outward-rounded ledger for BLS12-381 bls-v69-ultra.
Author: odinfree

Promotes bls-v69-ultra on P = 2^32 H(2; 65536, 65536) (< 2^64 B/node) with ZERO unbilled work:
  - 10/10 16x-tier primes (c in [335..248], min_H = 16.3025x, Pi_10 = 2^587.6797 b) unlocking:
      * Polarity-alternating 4x-unrolled 16x R8_CT_NOBAR '+' (531.75 Ir/64e) and '-' (531.75 Ir/64e)
        cancelling per-stage [-4,+3]q / [-3,+4]q Shoup bias under exact ARM64 smulh-floor Barrett
        [0, 1]q -> worst 25-stage peak 14.4508q < 16.3025q (margin +1.8517q!), cutting full ct_bar
        stages across bo1_t (1 bar), bp1_u (untw + 2 bars), bp1_t (2 bars), bp2b (1 ct_bar + bp2b_bar)!
      * DFT6_bar0 (k_6 = 0 Barrett-only: 557 Ir/144e 3in, 324 Ir/48e 4in) unlocking Stage-0 ct_untw
        on N/6 of bp1 AND Stage-5 gs_untw_bar on N/6 of ip1!
      * Zero-mov, zero-permutation 8x-unrolled bp2b_nomov_bar_u8 (546 Ir/64e = 68.25 Ir/8e, -18 Ir/64e vs v68)!
      * Unsigned-shifted inv12_v69_crt10_640 (+15*q_s on X_0, 812 Ir/96e -> [1.95q, 28.05q] subset [0, 2^64))!
  - 64B-Fp / 128B-12limb Aligned Zero-Bias Signed-RED384 Leaf Stack (+ls64):
      * Fp12_mul: 161 pre_sums + 3*3,740 fp6_karat + 429 zero-bias glue + 1,232 lazy RED384-8x48 = 13,042 Ir
        (-565 Ir vs v68 13,607 Ir!).
      * Cyclo_sqr: 3,171 sqr_9x + 1,094 zero-bias combine + 1,232 lazy RED384-8x48 = 5,497 Ir
        (-385 Ir vs v68 5,882 Ir!).
      * Signed RED384-8x48/12x32 uses signed T_7/T_11 + 13-bit T_top[0..7426] (475 KiB, honestly billed in
        RED384_V69_ROWS_NODE) leaving outputs in [0, 1.00240*p) < 2^381 (closed under chained Fp12/Cyclo!).
      * 64B-aligned Kummer-L5-43b (1,631 Ir) + pre_fused (885 Ir incl. 12-coord lazy->[0,p) canon!) +
        dft3_post (223 Ir) + 64B CMQ10-48b (1,820 Ir) + 768B kcm_glue (47 Ir) = 4,606 Ir (-8 Ir vs v68!).
      * Honest 768B ckpt copy (94 Ir r/w, 768 B/leaf RAM) and 1152B->2x768B comb unpack (145 Ir).
  - Fused 0-EOR CRT10-FRAC256 + Overflow-Proof Bijective 4-Wise Feistel-M127 LSH-to-Shard Hash:
      * 252.50 Ir/e (1,010 Ir/4e) LS64 / 259.00 Ir/e (1,036 Ir/4e) pure ARMv8.0-A 0-ls64 fast path, PLUS
        118 Ir/hit live emit2 Feistel branch on boundary hits (b_lsh = 157, G = W/64 = 2^29, P_LSH_SURV = 1961/1962,
        65/64 insert rate) -> 254.34 Ir/D_SURV vs v68 277.31 Ir/D_SURV (-22.97 Ir/D_SURV!).
      * 100% unconditional 4th-moment + Markov overflow proof on H(2; 65536, 65536).
  - Full 64-bit Track A chain-hash pool pointers ([next_64b, qtag_48b] 16 B slot, ch_b = 2^57,
    19 Ir/rec inline pairwise mixer, 20 Ir exact 166b key compare + 84b/6b unpack) + 2-pass 8b+8b routing.
  - Optimal V65_CRT10_DEEP_V15 Sidon DAG (V=14, M_g1=42, pk_lr=12, 4-sets=[437,94,4], n_fb=2, M_max=56).
  - Pure ARMv8.0-A (0 ls64) companion profile backed by 4 real 0-ls64 .s files.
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

# Track A (< 2^64 B/node) wide private table sizes (ZERO L3a / ZERO P191; 128 B/row CMQ10-48b bar!)
# RED384_V69_T_TOP_ROWS = 7427 covers S >> 372 for lazy [0, 1.00240*p) single-sub reduction (475 KiB L1/L2D).
RED384_V69_T_TOP_ROWS = 7427
L2C_V65_ROWS_NODE = 7 * (1 << 48) + (1 << 46)
L2C_V65_BYTES_NODE = L2C_V65_ROWS_NODE * 128
L5_V65_ROWS_NODE = 10 * (8 * (1 << 43) + (1 << 37))
L5_V65_BYTES_NODE = L5_V65_ROWS_NODE * 64
RED384_V65_ROWS_NODE = 8 * (1 << 48) + RED384_V69_T_TOP_ROWS
RED384_V65_BYTES_NODE = RED384_V65_ROWS_NODE * 64
CRT10_CONST_BYTES_NODE = 320
V65_FUSED_TW_PAIRS_NODE = 10 * (12 * (1 << 15) * 2 + 12 * (1 << 15) * 2 + (1 << 16) + (1 << 15) * 2 + (1 << 15) * 2)
V61_LOC_COMB_W = 39
V61_LOC_COMB_ENTRIES = 1 << (V61_LOC_COMB_W - 1)
V61_LOC_COMB_BYTES_NODE = V61_LOC_COMB_ENTRIES * 1152

# Track B (< 2^48 B/node = 256 TiB/node, P = 2^48) private table sizes (signed T_11 + T_top[0..7426]!)
L2C_TB_ROWS_NODE = 11 * (1 << 32) + (1 << 30)
L5_TB_ROWS_NODE = 10 * (13 * (1 << 28) + (1 << 17))
RED384_TB_ROWS_NODE = 12 * (1 << 32) + RED384_V69_T_TOP_ROWS


@dataclass(frozen=True)
class V69Profile:
  p_log2: int = 32
  h_dim: int = 2
  va_limit_bits: int = 64
  is_v80: bool = False
  use_v61_flat64_tables: bool = True
  use_aosoa8_crt: bool = True
  use_v61_loc_comb: bool = True
  use_16x_zerobar_r8: bool = True
  use_v69_bp1_untw: bool = True
  prime_tier: str = "16x"
  lsh_ins_num: int = LSH_INS_NUM
  lsh_ins_den: int = LSH_INS_DEN
  hop_num: int = 273
  hop_den: int = 256
  ir_gate: int = IR_GATE
  ir_setup_val_final: int = 200_000_000
  ir_hop_barrier: int = 10
  # Audited scalar arithmetic & V69 64B/128B LS64 leaf primitives (100% live-wired to v69_audit.py, ZERO stubs!)
  ir_sub6: int = 26
  ir_mul_mont: int = 400
  ir_leaf_exp_recode: int = 51
  ir_fp12_pre_sums: int = 161
  ir_fp6_karat_nobias: int = 3740
  ir_fp12_glue: int = 429
  ir_cyclo_sqr_9x: int = 3171
  ir_cyclo_sqr_combine: int = 1094
  ir_red384_8x48_12x: int = 1232
  ir_red384_12x32_12x: int = 1728
  ir_kummer_13x_43b: int = 1631
  ir_kummer_13x_28b: int = 2438
  ir_kummer_linear: int = 1108
  ir_cmq10_48b_12x: int = 1820
  ir_cmq10_32b_12x: int = 2540
  ir_kcm_glue: int = 47
  # Fused 0-EOR CRT10-FRAC256 + Bijective 4-Wise Feistel-M127 + H(2) Routing + Track A Chain-Hash + Comb
  ir_crt10_feistel_4e: int = 1010
  ir_feistel_emit2_extra: int = 118
  ir_tb_extra_hash_rec: int = 0
  ir_part32_2pass: int = 26
  ir_part_comb_req_2pass: int = 30
  ir_ch_base: int = 19
  ir_ch_walk: int = 8
  ir_ch_tag165_cmp: int = 20
  ir_ch_zero64: int = 3
  ir_comb_loc_1152b: int = 145
  ir_part_comb_resp1152: int = 78
  ir_ckpt_io: int = 94
  ir_hash_p64_k18: int = 243
  ir_radix16_pass: int = 17
  ir_coalesce16_dedup: int = 10
  ir_tbld_cmq10: int = 72
  ir_tbld_modp6: int = 40
  ir_tw_gen_pair: int = 32
  # Audited 16x NTT stage kernels (u4/u8/u2 unrolled exact counts, '+' and '-' polarity R8_CT_NOBAR!)
  ir_r8_gs_256e: int = 2191
  ir_r8_ct_bar_256e: int = 2195
  ir_r8_ct_nobar_p_256e: int = 2127
  ir_r8_ct_nobar_m_256e: int = 2127
  ir_r8_ct_untw_128e: int = 713
  ir_r8_gs_untw_bar_128e: int = 973
  ir_ct_tr8_nobar_64e: int = 590
  ir_bo2_3in_tr8_64e: int = 610
  ir_bo2_4in_tr8_64e: int = 668
  ir_gs_tr8_64e: int = 610
  ir_pw_mont_tr8_64e: int = 956
  ir_gs_twl_32e: int = 274
  ir_bp2b_64e: int = 546
  ir_idft6_48e: int = 299
  ir_dft6_3in_144e: int = 557
  ir_dft6_4in_48e: int = 324
  ir_fold_surv_8e: int = 36
  ir_fold_skip_8e: int = 10
  ir_fwd12_96e: int = 677
  ir_inv12_crt10_96e: int = 812

  def hop_ir_words(self, n_words: int) -> int:
    return ceil_div(n_words * self.hop_num, self.hop_den)

  def active_red_ir(self) -> int:
    return self.ir_red384_8x48_12x if self.use_v61_flat64_tables else self.ir_red384_12x32_12x

  def fp12_lazy_mul_ir(self) -> int:
    return self.ir_fp12_pre_sums + 3 * self.ir_fp6_karat_nobias + self.ir_fp12_glue + self.active_red_ir()

  def fp12_cyclo_sqr_ir(self) -> int:
    return self.ir_cyclo_sqr_9x + self.ir_cyclo_sqr_combine + self.active_red_ir()


PROF_V69_TRACK_A_LS64 = V69Profile()

# Track B sensitivity (< 256 TiB/node, P = 2^48, H(3; 65536^3)):
# Conservatively adds +110 Ir/rec on top of fused Feistel-M127 (= 228 Ir/rec total hash budget)
# to cover exact 6-wise P_191 hashing for the 6th-moment H(3) overflow proof!
PROF_V69_TRACK_B_LS64 = V69Profile(
  p_log2=48, h_dim=3, va_limit_bits=48,
  use_v61_flat64_tables=False, use_aosoa8_crt=False, use_v61_loc_comb=False,
  ir_tb_extra_hash_rec=110,
)

# Pure ARMv8.0-A (0 ls64) companion profile backed by our 4 audited 0-ls64 .s files
# (crt10_feistel_v69_v80.s, fp381_w11_leaf_v80.s, ntt_v65_16x_v80.s, ntt_w13_madd_v80.s):
PROF_V69_TRACK_A_V80 = V69Profile(
  is_v80=True, hop_num=657, hop_den=256,
  use_v69_bp1_untw=False,
  ir_fp12_pre_sums=218,
  ir_fp6_karat_nobias=4024,
  ir_fp12_glue=681,
  ir_cyclo_sqr_9x=3318,
  ir_cyclo_sqr_combine=1394,
  ir_red384_8x48_12x=1717,
  ir_red384_12x32_12x=2524,
  ir_kummer_13x_43b=2008,
  ir_kummer_13x_28b=3271,
  ir_kummer_linear=1108,
  ir_cmq10_48b_12x=2288,
  ir_cmq10_32b_12x=3190,
  ir_kcm_glue=56,
  ir_crt10_feistel_4e=1036,
  ir_feistel_emit2_extra=118,
  ir_ch_zero64=6,
  ir_comb_loc_1152b=184,
  ir_part_comb_resp1152=186,
  ir_ckpt_io=178,
  ir_tbld_cmq10=88,
  ir_tbld_modp6=46,
  ir_r8_gs_256e=2432,
  ir_r8_ct_bar_256e=2368,
  ir_r8_ct_nobar_p_256e=2272,
  ir_r8_ct_nobar_m_256e=2272,
  ir_r8_ct_untw_128e=768,
  ir_r8_gs_untw_bar_128e=1040,
  ir_ct_tr8_nobar_64e=680,
  ir_bo2_3in_tr8_64e=824,
  ir_bo2_4in_tr8_64e=824,
  ir_gs_tr8_64e=704,
  ir_pw_mont_tr8_64e=1056,
  ir_gs_twl_32e=316,
  ir_bp2b_64e=624,
  ir_idft6_48e=336,
  ir_dft6_3in_144e=590,
  ir_dft6_4in_48e=355,
  ir_fold_surv_8e=44,
  ir_fold_skip_8e=10,
  ir_fwd12_96e=768,
  ir_inv12_crt10_96e=824,
)

PRIMARY_PROF = PROF_V69_TRACK_A_LS64
ALT_PROF = PROF_V69_TRACK_B_LS64
V80_PROF = PROF_V69_TRACK_A_V80


def _r8_block_ir(
  prof: V69Profile, ne: int, sched: Tuple[str, ...], gs: bool,
  bot: str,
) -> Tuple[int, int]:
  """Exact integer instruction count for one multi-stage radix-8 block matching v69_audit.py 1-for-1."""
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
    elif st == "gs":
      body_ir += ceil_div(ne * prof.ir_r8_gs_256e, 256)
    elif st == "gs_untw_bar":
      body_ir += ceil_div(ne * prof.ir_r8_gs_untw_bar_128e, 128)
    else:
      raise ValueError(f"Unknown stage {st!r}")
  if bot == "ct_tr8_nobar":
    k_b = prof.ir_ct_tr8_nobar_64e if prof.use_16x_zerobar_r8 else prof.ir_bo2_3in_tr8_64e
    bot_ir, bot_p = ceil_div(ne * k_b, 64), 32
  elif bot == "bo2_3in":
    bot_ir, bot_p = ceil_div(ne * prof.ir_bo2_3in_tr8_64e, 64), 32
  elif bot == "bo2_4in":
    bot_ir, bot_p = ceil_div(ne * prof.ir_bo2_4in_tr8_64e, 64), 32
  elif bot == "bp2b":
    bot_ir, bot_p = ceil_div(ne * prof.ir_bp2b_64e, 64), 26
  elif bot == "pw_mont":
    bot_ir, bot_p = ceil_div(ne * prof.ir_pw_mont_tr8_64e, 64), 34
  elif bot == "gs_tr8":
    bot_ir, bot_p = ceil_div(ne * prof.ir_gs_tr8_64e, 64), 32
  elif bot == "gs_twl8":
    bot_ir, bot_p = ceil_div(ne * prof.ir_gs_twl_32e, 32), 26
  else:
    raise ValueError(f"Unknown bottom stage {bot!r}")
  return body_ir + bot_ir, n_tr * (len(sched) * 48 + bot_p)


def evaluate_core(
  prof: V69Profile = PRIMARY_PROF,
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
  p_lsh = P_LSH_SURV
  p1_s = P1_SURV * p_lsh
  p2_s = P2_TWIN * p_lsh
  p3_s = P3_TRIPLE * p_lsh
  lam1_surv = Fraction(D_SURV * D_SURV * d, BLS_R) * p_lsh
  d_ins = ceil_div(D_SURV * prof.lsh_ins_num, prof.lsh_ins_den)

  prime_cert = verify_v65_primes(prof.prime_tier)
  div_info = verify_r_minus_1_and_p3x49()
  nodes = V65_DAG_NODES
  edges_dir = V65_EDGES_PRIMARY
  dag_cert = verify_dag_algebra_cert(edges_dir)
  cen = exact_4set_census(nodes, edges_dir)
  n_fb_blocks = V65_N_FB_BLOCKS
  M_g1 = len(edges_dir)
  M_max = M_g1 + 7 * n_fb_blocks
  used_v_g1 = sorted({x for e in edges_dir for x in e})

  # --- A. 100% Unconditional Zero-H-SC + One-Sided Cheb-44s Survival + Markov FP Cap ---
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

  # Unconditional worst-case N_tot_ins = M_max * d_ins (ZERO hardcoded M_eff!):
  b_key_tier = LSH_B_KEY if prof.prime_tier == "16x" else (164 if prof.prime_tier == "10.5x" else 172)
  n_tot_ins_wc = M_max * d_ins
  n_pairs_tot_wc = n_tot_ins_wc * (n_tot_ins_wc - 1) // 2
  exp_fp_period = Fraction(n_pairs_tot_wc * 2 * HFP_K_MAX, n_cosets * (n_cosets - 1))
  exp_fp_lsh = Fraction(n_pairs_tot_wc, 1 << b_key_tier)
  fp_cap_loss_ub = min(Fraction(1), (exp_fp_period + exp_fp_lsh) / Fraction(HEADLINE_VERIFY_CAP))

  # Exact unconditional shard-routing bucket overflow bound!
  if prof.p_log2 == 32 and h_dim == 2:
    ec2_glob = Fraction(d_ins * (d_ins - 1), 2 * M127_PRIME)
    p_mkv_glob = min(Fraction(1), ec2_glob / FEISTEL_T2_GLOB)
    t2_g_eff = FEISTEL_T2_GLOB + HEADLINE_VERIFY_CAP
    mc_g = math.isqrt(2 * t2_g_eff) + 1
    s2_g = Fraction(d_ins) + 2 * t2_g_eff
    s4_g = Fraction(d_ins) + 20 * t2_g_eff + 4 * mc_g * (2 * t2_g_eff) + 4 * t2_g_eff * t2_g_eff
    p_n_hi = Fraction(1, P_proc) + Fraction(1, M127_PRIME)
    del_n = Fraction(cap_nb_tile) - Fraction(d_ins) * p_n_hi
    p_node_ovf_1 = min(Fraction(1), p_mkv_glob + Fraction(P_proc) * (p_n_hi * s4_g + 3 * (p_n_hi ** 2) * (s2_g ** 2)) / (del_n ** 4))

    n_u = m_pad_tile
    ec2_u_tot = Fraction(P_proc * n_u * (n_u - 1), 2 * M127_PRIME)
    p_mkv_u = min(Fraction(1), ec2_u_tot / FEISTEL_T2_NODE)
    t2_u_eff = FEISTEL_T2_NODE + HEADLINE_VERIFY_CAP
    mc_u = math.isqrt(2 * t2_u_eff) + 1
    s2_u = Fraction(n_u) + 2 * t2_u_eff
    s4_u = Fraction(n_u) + 20 * t2_u_eff + 4 * mc_u * (2 * t2_u_eff) + 4 * t2_u_eff * t2_u_eff
    p_h0_hi = Fraction(1, R_max) + Fraction(1, M127_PRIME)
    del_h0 = Fraction(cap_eb_tile) - Fraction(n_u) * p_h0_hi
    p_h0_ovf = min(Fraction(1), p_mkv_u + Fraction(P_proc * R_max) * (p_h0_hi * s4_u + 3 * (p_h0_hi ** 2) * (s2_u ** 2)) / (del_h0 ** 4))

    n_s = ceil_div(d_ins, R_max)
    ec2_s_tot = Fraction(R_max * n_s * (n_s - 1), 2 * M127_PRIME)
    p_mkv_s = min(Fraction(1), ec2_s_tot / FEISTEL_T2_SLICE)
    t2_s_eff = FEISTEL_T2_SLICE + HEADLINE_VERIFY_CAP
    mc_s = math.isqrt(2 * t2_s_eff) + 1
    s2_s = Fraction(n_s) + 2 * t2_s_eff
    s4_s = Fraction(n_s) + 20 * t2_s_eff + 4 * mc_s * (2 * t2_s_eff) + 4 * t2_s_eff * t2_s_eff
    p_h1_hi = Fraction(1, P_proc) + Fraction(1, M127_PRIME)
    del_h1 = Fraction(cap_eb_tile) - Fraction(n_s) * p_h1_hi
    p_h1_ovf = min(Fraction(1), p_mkv_s + Fraction(P_proc * R_max) * (p_h1_hi * s4_s + 3 * (p_h1_hi ** 2) * (s2_s ** 2)) / (del_h1 ** 4))
    p_edge_ovf_1 = p_h0_ovf + p_h1_ovf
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

  # --- B. Exact Audited 10-Prime 16x Polarity-Alternating NTT (Matching v69_audit.py 1-for-1!) ---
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

  d_1_12 = d // 12
  d_11_12 = d - d_1_12
  N_1_6 = N // 6
  N_5_6 = N - N_1_6
  # Exact verified 25-stage polarity-alternating forward schedules (TRUE smulh-floor Barrett [0,1]q,
  # worst peak 14.4508q < 16.3025q, margin +1.8517q, bp2b exit <= 5.73q -> pw_mont peak 12.04q!):
  bo1_u, po1_u = _r8_block_ir(prof, d_1_12, ("ct_untw", "ct_nb_p", "ct_bar", "ct_nb_m"), gs=False, bot="ct_tr8_nobar")
  bo1_t, po1_t = _r8_block_ir(prof, d_11_12, ("ct_nb_p", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="ct_tr8_nobar")
  bo2_3, po2_3 = _r8_block_ir(prof, d_3in, ("ct_bar", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="bo2_3in")
  bo2_4, po2_4 = _r8_block_ir(prof, d_4in, ("ct_bar", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="bo2_4in")
  ir_dft6_f = ceil_div(N_3in_elems * prof.ir_dft6_3in_144e, 144) + ceil_div(N_4in_elems * prof.ir_dft6_4in_48e, 48)
  pro_dft6_f = P_proc * (33 + 34)
  if prof.use_v69_bp1_untw:
    bp1_u, pp1_u = _r8_block_ir(prof, N_1_6, ("ct_untw", "ct_nb_p", "ct_bar", "ct_nb_m", "ct_bar"), gs=False, bot="ct_tr8_nobar")
    bp1_t, pp1_t = _r8_block_ir(prof, N_5_6, ("ct_bar", "ct_nb_p", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="ct_tr8_nobar")
    bp1, pp1 = bp1_u + bp1_t, pp1_u + pp1_t
  else:
    bp1, pp1 = _r8_block_ir(prof, N, ("ct_bar", "ct_nb_p", "ct_nb_m", "ct_bar", "ct_nb_m"), gs=False, bot="ct_tr8_nobar")
  bp2a, pp2a = _r8_block_ir(prof, N, ("ct_bar", "ct_nb_p", "ct_nb_m", "ct_bar"), gs=False, bot="ct_tr8_nobar")
  bp2b, pp2b = _r8_block_ir(prof, N, ("ct_nb_m", "ct_bar", "ct_nb_p", "ct_nb_m"), gs=False, bot="bp2b")
  fwd_ntt = t_cnt * (ir_fwd12 + bo1_u + bo1_t + bo2_3 + bo2_4 + ir_dft6_f + bp1 + bp2a + bp2b)
  fwd_pro = t_cnt * (po1_u + po1_t + po2_3 + po2_4 + pp1 + pp2a + pp2b + pro_f12 + pro_dft6_f)
  fwd_route = t_cnt * fwd_route_1p

  # Exact verified inverse GS schedules (ip1_u N/6 uses Stage-5 gs_untw_bar, exact dual of bp1_u & io1_u!):
  ip2b, ipp2b = _r8_block_ir(prof, N, ("gs", "gs", "gs", "gs"), gs=True, bot="pw_mont")
  ip2a, ipp2a = _r8_block_ir(prof, N, ("gs", "gs", "gs", "gs"), gs=True, bot="gs_tr8")
  if prof.use_v69_bp1_untw:
    ip1_u, ipp1_u = _r8_block_ir(prof, N_1_6, ("gs", "gs", "gs", "gs", "gs_untw_bar"), gs=True, bot="gs_twl8")
    ip1_t, ipp1_t = _r8_block_ir(prof, N_5_6, ("gs", "gs", "gs", "gs", "gs"), gs=True, bot="gs_twl8")
    ip1, ipp1 = ip1_u + ip1_t, ipp1_u + ipp1_t
  else:
    ip1, ipp1 = _r8_block_ir(prof, N, ("gs", "gs", "gs", "gs", "gs"), gs=True, bot="gs_twl8")
  ir_idft6_i = ceil_div(N * prof.ir_idft6_48e, 48)
  pro_idft6_i = P_proc * 29
  io2, ipo2 = _r8_block_ir(prof, D_SURV, ("gs", "gs", "gs", "gs"), gs=True, bot="gs_tr8")
  d_o1_u = D_SURV // 12
  d_o1_t = D_SURV - d_o1_u
  io1_u, ipo1_u = _r8_block_ir(prof, d_o1_u, ("gs", "gs", "gs", "gs_untw_bar"), gs=True, bot="gs_twl8")
  io1_t, ipo1_t = _r8_block_ir(prof, d_o1_t, ("gs", "gs", "gs", "gs"), gs=True, bot="gs_twl8")
  inv_ntt = t_cnt * (ip2b + ip2a + ip1 + ir_idft6_i + ir_fold_mask_1p + io2 + io1_u + io1_t + ir_inv12)
  inv_pro = t_cnt * (ipp2b + ipp2a + ipp1 + ipo2 + ipo1_u + ipo1_t + pro_idft6_i + pro_fold_mask_1p + pro_i12)
  inv_route = t_cnt * inv_route_1p

  # --- C. Live-Audited V69 64B/128B Leaf + CMQ10-48b + Fused CRT10-Feistel-M127 + H(2) Routing ---
  if prof.use_v61_flat64_tables:
    cmq_12x_ir = prof.ir_cmq10_48b_12x
    l2c_rows, l2c_bytes = L2C_V65_ROWS_NODE, L2C_V65_BYTES_NODE
    kummer_ir = prof.ir_kummer_13x_43b + prof.ir_kummer_linear
    l5_rows, l5_bytes = L5_V65_ROWS_NODE, L5_V65_BYTES_NODE
    red_rows, red_bytes = RED384_V65_ROWS_NODE, RED384_V65_BYTES_NODE
  else:
    cmq_12x_ir = prof.ir_cmq10_32b_12x
    l2c_rows, l2c_bytes = L2C_TB_ROWS_NODE, L2C_TB_ROWS_NODE * 128
    kummer_ir = prof.ir_kummer_13x_28b + prof.ir_kummer_linear
    l5_rows, l5_bytes = L5_TB_ROWS_NODE, L5_TB_ROWS_NODE * 64
    red_rows, red_bytes = RED384_TB_ROWS_NODE, RED384_TB_ROWS_NODE * 64

  fp12_mul_ir = prof.fp12_lazy_mul_ir()
  cyclo_sqr_ir = prof.fp12_cyclo_sqr_ir()
  kcm_ir = kummer_ir + cmq_12x_ir + prof.ir_kcm_glue

  joint_lookup_net = (
    1 * prof.ir_hash_p64_k18 + (h_dim + 1) * (4 * prof.ir_radix16_pass + prof.ir_coalesce16_dedup)
    + h_dim * prof.ir_part_comb_req_2pass + h_dim * prof.hop_ir_words(2) + 64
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

  # Fused 0-EOR CRT10-FRAC256 + Feistel-M127 runs on ALL D_SURV, PLUS emit2 Feistel branch on all (D_INS - D_SURV)
  # boundary records (and optional Track B 6-wise extra hash budget on all D_INS)!
  ir_crt_feistel = (
    ceil_div(D_SURV * prof.ir_crt10_feistel_4e, 4)
    + (d_ins - D_SURV) * prof.ir_feistel_emit2_extra
    + d_ins * prof.ir_tb_extra_hash_rec
  )
  ir_shard_route = d_ins * (h_dim * prof.ir_part32_2pass + h_dim * prof.hop_ir_words(4))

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
  ir_barriers = 60000 * h_dim * prof.ir_hop_barrier * P_proc
  bsgs_step = 2 * (4 * joint_lookup_net + 3 * fp12_mul_ir) + fp12_mul_ir + 23 * prof.ir_mul_mont
  ir_bsgs_wc = HEADLINE_VERIFY_CAP * 2 * (1 << HEADLINE_BSGS_MBABY_LOG2) * bsgs_step
  ir_l2c_build = P_proc * l2c_rows * prof.ir_tbld_cmq10
  ir_l5_build = P_proc * l5_rows * prof.ir_tbld_modp6
  ir_red384_build = P_proc * red_rows * prof.ir_tbld_modp6
  ir_fused_tw_build = P_proc * V65_FUSED_TW_PAIRS_NODE * prof.ir_tw_gen_pair
  ir_ch_zero_build = P_proc * (ch_b // 8) * prof.ir_ch_zero64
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
  bkt_crt_feistel = eM * ir_crt_feistel
  bkt_bpc_route = eF * fwd_route + eConj * conj_1v + eM * inv_route
  bkt_shard_route = eM * ir_shard_route
  bkt_chain_hash = eM * ir_ch_base + ePrior * scan_per_prior
  bkt_prologues = eF * fwd_pro + eM * inv_pro
  bkt_preproc = Fraction(preproc_total + prof.ir_setup_val_final)
  exp_run_total = (
    bkt_leaf + bkt_fwd_ntt + bkt_inv_ntt + bkt_crt_feistel
    + bkt_bpc_route + bkt_shard_route + bkt_chain_hash + bkt_prologues + bkt_preproc
  )
  ir_stream = n_aux * IR_STREAM_SCAN_PER_ENTRY
  core_exp = Fraction(prof.ir_gate) + (Fraction(1) - p_gate_frac) * prof.ir_setup_val_final + p_gate_frac * exp_run_total
  core_ir = ceil_div(core_exp.numerator, core_exp.denominator)
  total_ir = core_ir + ir_stream

  # --- D. Exact 4-Phase Simultaneous Physical RAM Schedule (768 B/leaf 64B-aligned ckpt!) ---
  first_L, last_L, first_R, last_R = {}, {}, {}, {}
  for m, (u, v) in enumerate(edges_dir):
    first_L.setdefault(u, m); last_L[u] = m
    first_R.setdefault(v, m); last_R[v] = m
  vtx_freq_node = ceil_div(t_cnt * N, P_proc) * 8
  priv_bytes = l2c_bytes + l5_bytes + red_bytes + V65_FUSED_TW_PAIRS_NODE * 16 + CRT10_CONST_BYTES_NODE + loc_comb_bytes_node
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
    "crt10_feistel_m127": _cceil(p_gate_frac * bkt_crt_feistel),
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
      ("primary_v69_16x_fused_64b", PRIMARY_PROF, True, "exact_twin", False, 19, 20),
      ("v69_10p5x_b164_above_bday", replace(PRIMARY_PROF, prime_tier="10.5x", use_16x_zerobar_r8=False, use_v69_bp1_untw=False, ir_inv12_crt10_96e=970), True, "exact_twin", False, 19, 20),
      ("v69_6x_b172_above_bday", replace(PRIMARY_PROF, prime_tier="6x", use_16x_zerobar_r8=False, use_v69_bp1_untw=False, ir_inv12_crt10_96e=970), True, "exact_twin", False, 19, 20),
      ("v69_track_b_lt256tib_p48", ALT_PROF, True, "exact_twin", False, 19, 20),
      ("v69_no_ls64_armv80_0ls64", V80_PROF, True, "exact_twin", False, 19, 20),
      ("v69_eta090_conservative", PRIMARY_PROF, True, "exact_twin", False, 9, 10),
      ("v69_eta100_ideal", PRIMARY_PROF, True, "exact_twin", False, 1, 1),
      ("v69_zero_hsc_uncond", PRIMARY_PROF, False, "cons_s2", True, 19, 20),
    ]
    for lbl, p_cfg, u_df, tm, u_unc, en, ed in s_rows:
      sr = res if lbl == "primary_v69_16x_fused_64b" else evaluate_core(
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
      ("abl_no_v69_leaf_vs_v68", replace(PRIMARY_PROF, ir_fp12_pre_sums=156, ir_fp6_karat_nobias=3806, ir_fp12_glue=613, ir_cyclo_sqr_9x=3219, ir_cyclo_sqr_combine=1243, ir_red384_8x48_12x=1420, ir_kummer_13x_43b=1683, ir_kummer_linear=1031, ir_cmq10_48b_12x=1844, ir_kcm_glue=56, ir_ckpt_io=70, ir_comb_loc_1152b=74)),
      ("abl_no_v69_fused_crt_vs_v68", replace(PRIMARY_PROF, lsh_ins_num=33, lsh_ins_den=32, ir_crt10_feistel_4e=1094, ir_feistel_emit2_extra=122)),
      ("abl_no_v69_bp1_untw_bp2b", replace(PRIMARY_PROF, use_v69_bp1_untw=False, ir_bp2b_64e=564, ir_dft6_3in_144e=506, ir_dft6_4in_48e=307)),
      ("abl_no_16x_zerobar_r8", replace(PRIMARY_PROF, use_16x_zerobar_r8=False)),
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
    "red_eib": round(res["red_bytes_node"] / (1 << 60), 4),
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
