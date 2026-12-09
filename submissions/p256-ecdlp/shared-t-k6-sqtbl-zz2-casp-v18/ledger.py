#!/usr/bin/env python3
"""Exact pure-Fraction rational certificate for shared-t-k6-sqtbl-zz2-casp-v18 (p256-ecdlp).
Zero floating point in any certified quantity: every probability bound, cost row,
100% full-domain shared-T table build cost, direct-home CASP + R2_OVERFLOW capacity
and post-barrier home_ovf_drain_p256 linear-probing bound, log2 enclosure, and
no-LS64 / 256B-ZVA / pure_grid72 sensitivity figure is computed with exact Python
fractions.Fraction arithmetic directly from the 6 assembled .s files.
"""
from __future__ import annotations
from fractions import Fraction
import math
import os
import re
from typing import Dict, List, Tuple
# 1. Protected NIST P-256 (SEC 2 v2.0 Section 2.4.2) & Cost-Model Constants
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
R256 = 1 << 256
EPS = R256 - P
C_UNIT = 1000
SUCCESS_TARGET = Fraction(39, 100)
N_NODES = 1 << 72
SIDE = 1 << 36
K_COH = 8
N_COH = N_NODES // K_COH
N_POOLS = 256
COHS_PER_POOL = N_COH // N_POOLS   # 2^61 cohorts sharing each pool's passive read-only T banks
N_PL = N_POOLS * K_COH
N_HEX = 80
assert N_HEX % 2 == 0
N_HEX_PAIRS = N_HEX // 2
P_X = 3 * N_HEX
M_X = 6 * N_HEX
PAIRS_PER_POOL = P_X * K_COH       # 1,920 distinct pairs per pool (3,840 X's/pool)
P_GLOBAL = N_POOLS * PAIRS_PER_POOL
X_GLOBAL = 2 * P_GLOBAL
D_STAR_BITS = 56
ERR_LO = -7
ERR_HI = 7
BAD_RESIDUES = ERR_HI - ERR_LO
GUARD_BITS = 20
KEY_BITS = 192 - GUARD_BITS
G_GRP = 4950
B_Y = 32768
L_SEG = 1 << 20
assert L_SEG % B_Y == 0
BATCHES_PER_SEG = L_SEG // B_Y
SEGS_PER_GRP = 47_025
assert SEGS_PER_GRP % 3 == 0
Y_PER_GRP = SEGS_PER_GRP * L_SEG
Y_TOT_FULL = G_GRP * Y_PER_GRP
LEAVES_PER_NODE_FULL = Y_TOT_FULL * 2 * M_X
S_MAX = N_NODES * LEAVES_PER_NODE_FULL
C_SEG_TOT = N_COH * G_GRP * SEGS_PER_GRP
L_SEG_LEAVES = K_COH * L_SEG * 2 * M_X
M_COH_LEAVES = K_COH * 2 * M_X
# Hash table (15.5 EiB = 31 * 2^53 buckets/node) & strict finite capacity caps:
HH_BKTS = 31 << 53
HH_SLOTS = 2 * HH_BKTS
K_DIR = 1024
N_BKTS_TOT = N_NODES * HH_BKTS
N_SLOTS_TOT = 2 * N_BKTS_TOT
PROBE_CAP = 128
OVF_CAP_NODE = 1 << 47
CAND_CAP = 1 << 43
REQ_CAP_NODE = 1 << 44
T_REJ = 16
P0_BATCH = 2048
P0_CHAINS_PER_NODE = 512 * P0_BATCH
P0_CHAIN_LEN = 1 << 20
P0_PTS_PER_NODE = P0_CHAINS_PER_NODE * P0_CHAIN_LEN
P0_CHAINS_TOT = N_NODES * P0_CHAINS_PER_NODE
P0_PTS_TOT = N_NODES * P0_PTS_PER_NODE
P0_RECV_CAP = 1 << 46
P0_SID_SLACK = 1 << 20
P0_RECV_SLACK = 1 << 18
P0_TAKE = P_GLOBAL + P0_SID_SLACK
P0_SID_FILTER_WC = 1 << 70
WINS_STD = (43, 43, 42, 43, 43, 42)
WINS_COMB = (43, 43, 42, 43, 43, 43)
ROWS_STD = sum(1 << w for w in WINS_STD)
ROWS_COMB = sum(1 << w for w in WINS_COMB)
# 3. Exact Rational Helpers (Zero Floating Point!)
def floor_frac_at_scale(x: Fraction, scale: int) -> Fraction:
 return Fraction((x.numerator * scale) // x.denominator, scale)
def ceil_frac_at_scale(x: Fraction, scale: int) -> Fraction:
 return Fraction((x.numerator * scale + x.denominator - 1) // x.denominator, scale)
def ceil_sqrt_frac(x: Fraction, scale: int = 10**24) -> Fraction:
 """Exact rational upper bound >= sqrt(x) via integer isqrt (zero floating point)."""
 assert x >= 0
 if x == 0:
  return Fraction(0, 1)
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
 a, b = x.numerator, x.denominator
 while 2 * a > b:
  b <<= 1
  k += 1
 n_even = terms if (terms % 2 == 0) else terms + 1
 num, den = 1, 1
 for j in range(n_even, 0, -1):
  bj = b * j
  num = den * bj - num * a
  den = den * bj
 scale = 10**60
 q = (num * scale + den - 1) // den
 d = scale
 for _ in range(k):
  q = (q * q * scale + d * d - 1) // (d * d)
  d = scale
 return Fraction(q, d)
def exp_pos_upper(x: Fraction, terms: int = 24) -> Fraction:
 """Exact rational upper bound on exp(x) for 0 <= x <= 1."""
 assert 0 <= x <= 1
 a, b = x.numerator, x.denominator
 num, den = terms + 3, terms + 1
 for j in range(terms, 0, -1):
  bj = b * j
  num = den * bj + num * a
  den = den * bj
 return Fraction(num, den)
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
 """Parse exact static hot/cold/WC instruction & LS64 counts directly from the 6 .s files."""
 fwd_txt = open(os.path.join(base_dir, "field_fwd_p256.s"), encoding="utf-8").read()
 bwd_txt = open(os.path.join(base_dir, "bwd_emit_p256.s"), encoding="utf-8").read()
 rt_txt = open(os.path.join(base_dir, "route_p256.s"), encoding="utf-8").read()
 hm_txt = open(os.path.join(base_dir, "home_p256.s"), encoding="utf-8").read()
 sf_txt = open(os.path.join(base_dir, "shared_fwd_p256.s"), encoding="utf-8").read()
 sb_txt = open(os.path.join(base_dir, "shared_bwd_p256.s"), encoding="utf-8").read()
 bf = _parse_blocks(fwd_txt)
 bb = _parse_blocks(bwd_txt)
 br = _parse_blocks(rt_txt)
 bh = _parse_blocks(hm_txt)
 bsf = _parse_blocks(sf_txt)
 bsb = _parse_blocks(sb_txt)
 ba: Dict[str, List[str]] = {}
 for d in (bf, bb, br, bh, bsf, bsb):
  for k, v in d.items():
   if k == "__top__":
    continue
   assert k not in ba, f"Duplicate label across units: {k}"
   ba[k] = v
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
 gfp_mul_wc = n(bf, "gfp_mul_p256")
 gfp_sqr_wc = n(bf, "gfp_sqr_p256")
 gfp_sub_wc = n(bf, "gfp_sub_mod_p", "L_gsub_ok")
 gfp_add_c = n(bf, "gfp_add_mod_p_canon")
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
 ychain_batch_wc = ychain_const_wc + B_Y * ychain_per_lane_wc
 ychain_p0_wc = ychain_const_wc + P0_BATCH * ychain_per_lane_wc
 assert ls64_extra(bf, "ychain_batch_p256", "L_yc_fwd", "L_yc_fwd_l0", "L_yc_mul",
          "L_yc_fnext", "L_yc_mid", "L_yc_bwd", "L_yc_bwd_mul",
          "L_yc_last", "L_yc_add", "L_yc_epi") == 0
 yprep_wc = (
  n(bf, "yprep_p256", "L_yp_t2_ok", "L_yp_t_ok") + 5 * n(bf, "L_yp_cf")
  + gfp_sqr_wc + 2 * gfp_sub_wc + gfp_mul_wc + 6 * gfp_add_c + 7 * yprep_frac_wc
 )
 ypipe_tx_wc = n(bf, "ypipe_tx_entry_p256") + (n(bf, "L_yptx_wait") - 2) + n(bf, "L_yptx_send")
 ypipe_tx_ls64 = ls64_extra(bf, "L_yptx_send")
 ypipe_pro_epi = n(bf, "y_pipe_step_p256", "L_ypipe_done")
 ypipe_entry_wc = n(bf, "L_ypipe_wait") + max(n(bf, "L_ypipe_xfer"), 3 + n(bf, "L_ypipe_xfer_nofwd"))
 ypipe_entry_ls64 = max(ls64_extra(bf, "L_ypipe_xfer"), ls64_extra(bf, "L_ypipe_xfer_nofwd"))
 yprep_k6_wc = (
  n(bsf, "yprep_k6_p256", "L_ypk6_t_pos", "L_ypk6_t4_pos")
  + 4 * gfp_mul_wc + 3 * gfp_sqr_wc + 2 * gfp_sub_wc + 2 * gfp_add_c + 3 * yprep_frac_wc
 )
 yprep_k6_ls64 = ls64_extra(bsf, "L_ypk6_t4_pos")
 ylatch_k6_wc = n(bsf, "ylatch_k6_p256")
 ylatch_k6_ls64 = ls64_extra(bsf, "ylatch_k6_p256")
 assert ylatch_k6_wc == 10 and ylatch_k6_ls64 == 12
 fwd_k6_epi = 9
 fwd_k6_pro_epi = n(bsf, "fwd_k6_p256") + fwd_k6_epi
 fwd_k6_2hex_hot = (
  n(bsf, "L_fk6_loop")
  + (n(bsf, "L_fk6_fA_chk_p") - 5)
  + n(bsf, "L_fk6_fA_done")
  + (n(bsf, "L_fk6_fB_chk_p") - 5)
  + (n(bsf, "L_fk6_fB_done") - 4)
  + (n(bsf, "L_fk6_mmA_done") - 4)
  + (n(bsf, "L_fk6_mmB_done") - fwd_k6_epi)
 )
 fwd_k6_fold_cold = n(bsf, "L_fk6_fA_fix") + 5
 fwd_k6_mm_cold = 4
 fwd_k6_2hex_wc = fwd_k6_2hex_hot + 2 * fwd_k6_fold_cold + 2 * fwd_k6_mm_cold
 fwd_k6_2hex_ls64 = ls64_extra(bsf, "L_fk6_loop", "L_fk6_fB_done")
 assert fwd_k6_2hex_hot == 402 and fwd_k6_fold_cold == 11 and fwd_k6_2hex_ls64 == 42
 ldec_emit_one_hot = n(bsb, "L_k6_ldec_emit_one", "L_k6_sq_ok", "L_k6_ret_p", "L_k6_ret_m")
 ldec_sq_fix_wc = max(n(bsb, "L_k6_sq_fix"), 2 + n(bsb, "L_k6_sq_neg"))
 casp_s1_enter = n(bsb, "L_k6_cold_p") - 1  # skips 1 hot stp on Slot-0 miss
 casp_ovf_extra = (n(bsb, "L_k6_cold_p") - 2) + n(bsb, "L_k6_ovf1_p", "L_k6_ovf_p") - 1 - casp_s1_enter
 ldec_emit_one_ls64 = ls64_extra(bsb, "L_k6_ldec_emit_one", "L_k6_sq_ok")
 assert ldec_emit_one_hot == 182 and ldec_sq_fix_wc == 7
 assert casp_s1_enter == 8 and casp_ovf_extra == 7 and ldec_emit_one_ls64 == 33
 assert n(bsb, "L_k6_cold_m") == n(bsb, "L_k6_cold_p") and n(bsb, "L_k6_ovf_m") == n(bsb, "L_k6_ovf_p")
 bwd_k6_epi = 9
 bwd_k6_pro_epi = n(bsb, "bwd_k6_p256") + bwd_k6_epi
 assert n(bsb, "bwd_k6_neg_p256") == n(bsb, "bwd_k6_p256")
 bwd_k6_neg_iq = n(bsb, "L_bkn_mm_iq")
 bwd_k6_i2_f1 = 6
 bwd_k6_i2_f2 = 4
 bwd_k6_hex_pos_hot = (
  (n(bsb, "L_bk_loop") - 4)
  + (n(bsb, "L_bk_mm_iq") - 4)
  + n(bsb, "L_bk_mm_ia")
  + (n(bsb, "L_bk_c0_chk_p") - 5) + n(bsb, "L_bk_c0_done")
  + (n(bsb, "L_bk_c1_chk_p") - 5) + n(bsb, "L_bk_c1_done")
  + (n(bsb, "L_bk_c2_chk_p") - 5)
  + (n(bsb, "L_bk_c2_done") - 4)
  + sum((n(bsb, f"L_bk_m12_{m}") - 4) + (n(bsb, f"L_bk_td_{m}") - 4) + (n(bsb, f"L_bk_mi1_{m}") - 10) for m in range(3))
  + (n(bsb, "L_bk_i2ok_0") - 4)
  + (n(bsb, "L_bk_i2ok_1") - 4)
  + (n(bsb, "L_bk_i2ok_2") - bwd_k6_epi)
 )
 bwd_k6_hex_neg_hot = (
  (n(bsb, "L_bkn_loop") - 4)
  + bwd_k6_neg_iq
  + (n(bsb, "L_bkn_iq_zero") - 4)
  + n(bsb, "L_bkn_mm_ia")
  + (n(bsb, "L_bkn_c0_chk_p") - 5) + n(bsb, "L_bkn_c0_done")
  + (n(bsb, "L_bkn_c1_chk_p") - 5) + n(bsb, "L_bkn_c1_done")
  + (n(bsb, "L_bkn_c2_chk_p") - 5)
  + (n(bsb, "L_bkn_c2_done") - 4)
  + sum((n(bsb, f"L_bkn_m12_{m}") - 4) + (n(bsb, f"L_bkn_td_{m}") - 4) + (n(bsb, f"L_bkn_mi1_{m}") - 10) for m in range(3))
  + (n(bsb, "L_bkn_i2ok_0") - 4)
  + (n(bsb, "L_bkn_i2ok_1") - 4)
  + (n(bsb, "L_bkn_i2ok_2") - bwd_k6_epi)
 )
 assert bwd_k6_hex_neg_hot == bwd_k6_hex_pos_hot + bwd_k6_neg_iq
 bwd_k6_hex_wc_arith = (
  bwd_k6_hex_neg_hot
  + 8 * 4
  + 3 * 11
  + 3 * (4 + bwd_k6_i2_f1 + bwd_k6_i2_f2)
  + 6 * (ldec_emit_one_hot + ldec_sq_fix_wc)
 )
 bwd_k6_hex_ls64 = ls64_extra(bsb, "L_bk_mm_ia") + 6 * ldec_emit_one_ls64
 assert ls64_extra(bsb, "L_bkn_mm_ia") == ls64_extra(bsb, "L_bk_mm_ia") == 48
 byk6_pro_epi = n(bsf, "batch_y_k6_driver_p256") + (n(bsf, "L_byk6_fwd") - 12) + (n(bsf, "L_byk6_after_bwd") - 4)
 byk6_per_y = 12 + max(n(bsf, "L_byk6_bwd"), (n(bsf, "L_byk6_bwd") - 2) + n(bsf, "L_byk6_call_neg")) + 4 + 2 * ylatch_k6_wc
 byk6_per_y_ls64 = 2 * ylatch_k6_ls64
 hod_pro_epi = n(bsf, "home_ovf_drain_p256", "L_hod_done")
 hod_step_miss = 7 + 5 + n(bsf, "L_hod_adv")  # ld64b + Slot-0 miss (<=7) + Slot-1 miss (<=5) + advance (6) = 18
 hod_cand_hit = 13
 hod_rec_base = n(bsf, "L_hod_rec_loop") + hod_step_miss + 17  # loop head + primary step + terminal insert/drop + next
 hod_step_ls64 = ls64_extra(bsf, "L_hod_probe_step")
 assert hod_step_miss == 18 and hod_rec_base == 41 and hod_step_ls64 == 3
 tsq_pro_epi = n(bsf, "tbld_sq_p256", "L_tsq_tail_chk", "L_tsq_done")
 tsq_loop8_wc = n(
  bsf, "L_tsq_loop8",
  *(f"L_tsq_vf_{u}" for u in range(8)),
  *(f"L_tsq_vok_{u}" for u in range(8)),
  *(f"L_tsq_df_{u}" for u in range(8)),
  *(f"L_tsq_dok_{u}" for u in range(8)),
 )
 tsq_tail_wc = n(bsf, "L_tsq_tail", "L_tsq_tvf", "L_tsq_tvok", "L_tsq_tdf", "L_tsq_tdok")
 tk2_pro_epi = n(bsf, "tbld_k6_2col_p256", "L_tk2_tail_chk", "L_tk2_done")
 tk2_loop16_wc = n(
  bsf, "L_tk2_loop16",
  *(f"L_tk2_aok_{u}" for u in range(16)),
  *(f"L_tk2_bok_{u}" for u in range(16)),
 )
 tk2_tail_wc = n(bsf, "L_tk2_tail", "L_tk2_taok", "L_tk2_tbok")
 byd_per_y = n(bf, "L_byd_fwd") + max(n(bf, "L_byd_bwd_pos"), n(bf, "L_byd_bwd_neg"))
 byd_pro_epi = n(bf, "batch_y_driver_p256", "L_byd_inv", "L_byd_bwd_pos_done", "L_byd_done")
 fwd_epi = 10
 fwd_pro_epi = n(bf, "fwd_pair_p256") + fwd_epi
 fwd_pair_hot = (n(bf, "L_fp_loop") - 6) + (n(bf, "L_fp_efold_ok") - 6) + (n(bf, "L_fp_mm_done") - fwd_epi)
 fwd_pair_wc = fwd_pair_hot + 12
 fwd_pair_ls64 = ls64_extra(bf, "L_fp_loop", "L_fp_efold_ok", "L_fp_mm_done")
 bwd_pro = n(bb, "bwd_pair_p256")
 bwd_epi = 7
 bwd_i2_fold1 = 8
 bwd_i2_fold2_step = n(bb, "L_bp_i2_fold2")
 bwd_pair_hot = (
  (n(bb, "L_bp_loop") - 6) + (n(bb, "L_bp_i12_done") - 6) + (n(bb, "L_bp_bn_done") - 6)
  + (n(bb, "L_bp_tmx2_ok") - 6) + (n(bb, "L_bp_i1_done") - 8)
  + n(bb, "L_bp_i2_done", "L_flp_ret_x1")
  + n(bb, "L_flm_ret_x1", "L_flp_ret_x2") + (n(bb, "L_flm_ret_x2") - bwd_epi)
 )
 bwd_pair_wc_arith = bwd_pair_hot + 4 * 6 + bwd_i2_fold1 + bwd_i2_fold2_step
 bwd_pair_ls64 = ls64_extra(bb, "L_bp_loop", "L_bp_i12_done", "L_bp_bn_done", "L_bp_i2_done", "L_flm_ret_x1")
 bwd_flush_stub_wrap = n(bb, "L_flp_x1")
 gate_wc = n(ba, "gate_p256")
 btx_128 = n(ba, "block_tx_128_p256")
 btx_128_ls64 = ls64_extra(ba, "block_tx_128_p256")
 r1_128_hot = n(ba, "relay1_block_p256", *(f"L_r1ra_{u}" for u in range(64)), *(f"L_r1rb_{u}" for u in range(64)))
 r1_128_ls64 = ls64_extra(ba, "relay1_block_p256", *(f"L_r1rb_{u}" for u in range(63)))
 r1_flush_stub_wrap = max(n(ba, "L_r1fa_0", "L_r1_flA_c"), n(ba, "L_r1fb_0", "L_r1_flB_c"))
 hb_128_hot = n(ba, "home_block_p256", *(f"L_hbnA_{u}" for u in range(64)), *(f"L_hbnB_{u}" for u in range(64)))
 hb_128_ls64_hot = ls64_extra(ba, "home_block_p256", *(f"L_hbnA_{u}" for u in range(64)), *(f"L_hbnB_{u}" for u in range(63)))
 hb_cold_enter_s1 = n(ba, "L_hboA_0") - 2
 hb_cold_full_init = (
  (n(ba, "L_hboA_0") - 3 - 2) + n(ba, "L_hbfA_0", "L_hb_full_A")
  + max(n(ba, "L_hb_ins0_A") - 5, n(ba, "L_hb_ins1_A") - 2, n(ba, "L_hb_drop_A") - 10)
  - hb_cold_enter_s1
 )
 hb_cold_step_miss = n(ba, "L_hb_adv_A", "L_hb_chk1_A")
 hb_cold_cand_hit = max(
  n(ba, "L_hbpA_0", "L_hb_v0_init_A"),
  n(ba, "L_hb_v0_A", "L_hb_v0_ret_A"),
  n(ba, "L_hb_v1_A", "L_hb_v1_ret_A"),
 )
 hb_cold_step_ls64 = ls64_extra(ba, "L_hb_adv_A")
 zva_loop_2048 = n(ba, "L_zva_loop")
 assert zva_loop_2048 == 514
 tt_loop_32_wc = n(ba, "L_tt_loop", *(f"L_tt_ok_{u}" for u in range(32)))
 tt_loop_32_hot = tt_loop_32_wc - 32 * 4
 tt_pro_epi = n(ba, "tbld_tau0_p256", "L_tt_tail_chk", "L_tt_done")
 tt_tail_wc = n(ba, "L_tt_tail", "L_tt_tail_ok")
 tc1_pro_epi = n(ba, "tbld_c1_p256", "L_tc1_done")
 tc1_loop_32 = n(ba, "L_tc1_loop")
 tcb_loop_32_wc = n(ba, "L_tcb_loop", *(f"L_tcb_ok_{u}" for u in range(32)))
 tcb_loop_32_hot = tcb_loop_32_wc - 32 * 4
 tcb_pro_epi = n(ba, "tbld_comb_p256", "L_tcb_tail_chk", "L_tcb_done")
 tcb_tail_wc = n(ba, "L_tcb_tail", "L_tcb_tail_ok")
 dtx_pro = n(ba, "drain_tx_var_p256")
 dtx_loop = n(ba, "L_dtx_loop")
 dtx_odd = n(ba, "L_dtx_odd")
 dtx_full2 = n(ba, "L_dtx_full2")
 dtx_done = n(ba, "L_dtx_done")
 dtx_var_wc = dtx_pro + 63 * (dtx_loop + dtx_full2) + max(dtx_loop + dtx_full2, dtx_loop + dtx_odd) + dtx_done
 dtx_var_ls64 = ls64_extra(ba, "drain_tx_var_p256") + 64 * ls64_extra(ba, "L_dtx_loop", "L_dtx_full2")
 dr1_var_wc = n(ba, "drain_relay1_var_p256") + 64 * n(ba, "L_dr1_loop", "L_dr1_retA", "L_dr1_retB") + n(ba, "L_dr1_done")
 dr1_fl_wrap = max(n(ba, "L_dr1_flA"), n(ba, "L_dr1_flB"))
 dr1_var_ls64 = ls64_extra(ba, "drain_relay1_var_p256") + 64 * ls64_extra(ba, "L_dr1_loop")
 dhb_var_hot_wc = n(ba, "drain_home_var_p256") + 64 * n(ba, "L_dhb_loop", "L_dhb_next_A", "L_dhb_next_B") + n(ba, "L_dhb_done")
 dhb_var_ls64 = ls64_extra(ba, "drain_home_var_p256") + 64 * ls64_extra(ba, "L_dhb_loop", "L_dhb_next_A")
 txr_wrap = n(ba, "tx_row_sched_p256") + (n(ba, "L_txr_poll") - 2) + n(ba, "L_txr_send")
 txc_wrap = n(ba, "tx_col_sched_p256") + (n(ba, "L_txc_poll") - 2) + n(ba, "L_txc_send")
 dtxc_wrap = n(ba, "drain_tx_col_sched_p256") + (n(ba, "L_dtxc_poll") - 2) + n(ba, "L_dtxc_send")
 dtxr_wrap = n(ba, "drain_tx_row_sched_p256") + (n(ba, "L_dtxr_poll") - 2) + n(ba, "L_dtxr_send")
 wfe_iter_wc = max(
  n(ba, "L_txr_poll"), n(ba, "L_txc_poll"), n(ba, "L_dtxc_poll"), n(ba, "L_dtxr_poll"),
  n(ba, "L_yptx_wait"), n(ba, "L_ypipe_wait", "L_ypipe_wfe"),
  n(ba, "L_bdt_col_poll"), n(ba, "L_bdt_row_poll"),
  n(ba, "L_bs_poll", "L_bs_chk_bar"), n(ba, "L_bs_m4"),
  n(ba, "L_br_poll", "L_br_chk_bar"), n(ba, "L_br_m4"),
 )
 rx_row_disp_wc = max(
  2 + n(ba, "L_txr_rx"), 2 + n(ba, "L_txc_rx_row"), 2 + n(ba, "L_dtxc_rx_row"),
  2 + n(ba, "L_dtxr_rx"), 2 + n(ba, "L_yptx_rx_row"), 2 + n(ba, "L_ypipe_rx_row"),
  2 + n(ba, "L_bdt_c_rxrow"),
  2 + max(n(ba, "L_bdt_r_rxrow"), 3 + n(ba, "L_bdt_r_rxrow_v")),
  2 + max(n(ba, "L_bs_rxrow"), 3 + n(ba, "L_bs_rxrow_v")),
  2 + max(n(ba, "L_br_rxrow"), 3 + n(ba, "L_br_rxrow_v")),
 )
 rx_col_disp_wc = max(
  4 + n(ba, "L_txc_rx_col"), 4 + n(ba, "L_dtxc_rx_col"),
  4 + n(ba, "L_yptx_rx_col"), 4 + n(ba, "L_ypipe_rx_col"),
  4 + max(n(ba, "L_bdt_c_rxcol"), 2 + n(ba, "L_bdt_c_rxcol_v")),
  5 + max(n(ba, "L_bs_rxcol"), 2 + n(ba, "L_bs_rxcol_v")),
  5 + max(n(ba, "L_br_rxcol"), 2 + n(ba, "L_br_rxcol_v")),
 )
 bar_drain_tx_wc = n(ba, "bar_drain_tx_p256") + (n(ba, "L_bdt_col_poll") - 2) + n(ba, "L_bdt_done") + wfe_iter_wc
 bar_send_wc = n(ba, "bar_send_p256") + (n(ba, "L_bs_poll", "L_bs_chk_bar") - 2) + n(ba, "L_bs_send") + wfe_iter_wc
 bar_recv_wc = n(ba, "bar_recv_p256") + (n(ba, "L_br_poll", "L_br_chk_bar") - 2) + n(ba, "L_br_recv") + wfe_iter_wc
 bar_tree_pass_wc = (
  n(ba, "bar_tree_pass_p256", "L_bt_up_done", "L_bt_bcast", "L_bt_done")
  + 2 * n(ba, "L_bt_up_loop") + 3 * bar_recv_wc + 3 * bar_send_wc
 )
 bar_quiesce_wc = (
  n(ba, "bar_quiesce_axis_p256")
  + max(n(ba, "L_bq_pass2_col"), n(ba, "L_bq_fin_row", "L_bq_pass2_row"))
  + n(ba, "L_bq_pass2") + bar_drain_tx_wc + 2 * bar_tree_pass_wc
 )
 bar_mid_grp_per_node = 3 * bar_quiesce_wc + 2 * bar_tree_pass_wc + 4
 bar_mid_grp_ls64 = 8 * 3 * (ls64_extra(ba, "L_bs_send") + ls64_extra(ba, "L_br_recv"))
 bar_grp_per_node = 4 * bar_quiesce_wc + 2 * bar_tree_pass_wc + 4
 bar_grp_ls64 = 10 * 3 * (ls64_extra(ba, "L_bs_send") + ls64_extra(ba, "L_br_recv"))
 return {
  "gfp_mul_wc": gfp_mul_wc,
  "gfp_sqr_wc": gfp_sqr_wc,
  "gfp_sub_wc": gfp_sub_wc,
  "gfp_inv_wc": gfp_inv_wc,
  "yprep_frac_wc": yprep_frac_wc,
  "ychain_per_lane_wc": ychain_per_lane_wc,
  "ychain_const_wc": ychain_const_wc,
  "ychain_batch_wc": ychain_batch_wc,
  "ychain_p0_wc": ychain_p0_wc,
  "yprep_wc": yprep_wc,
  "yprep_k6_wc": yprep_k6_wc,
  "yprep_k6_ls64": yprep_k6_ls64,
  "ylatch_k6_wc": ylatch_k6_wc,
  "ylatch_k6_ls64": ylatch_k6_ls64,
  "ypipe_tx_wc": ypipe_tx_wc,
  "ypipe_tx_ls64": ypipe_tx_ls64,
  "ypipe_pro_epi": ypipe_pro_epi,
  "ypipe_entry_wc": ypipe_entry_wc,
  "ypipe_entry_ls64": ypipe_entry_ls64,
  "fwd_k6_pro_epi": fwd_k6_pro_epi,
  "fwd_k6_2hex_hot": fwd_k6_2hex_hot,
  "fwd_k6_fold_cold": fwd_k6_fold_cold,
  "fwd_k6_mm_cold": fwd_k6_mm_cold,
  "fwd_k6_2hex_wc": fwd_k6_2hex_wc,
  "fwd_k6_2hex_ls64": fwd_k6_2hex_ls64,
  "ldec_emit_one_hot": ldec_emit_one_hot,
  "ldec_sq_fix_wc": ldec_sq_fix_wc,
  "casp_s1_enter": casp_s1_enter,
  "casp_ovf_extra": casp_ovf_extra,
  "ldec_emit_one_ls64": ldec_emit_one_ls64,
  "bwd_k6_pro_epi": bwd_k6_pro_epi,
  "bwd_k6_neg_iq": bwd_k6_neg_iq,
  "bwd_k6_i2_f1": bwd_k6_i2_f1,
  "bwd_k6_i2_f2": bwd_k6_i2_f2,
  "bwd_k6_hex_pos_hot": bwd_k6_hex_pos_hot,
  "bwd_k6_hex_neg_hot": bwd_k6_hex_neg_hot,
  "bwd_k6_hex_wc_arith": bwd_k6_hex_wc_arith,
  "bwd_k6_hex_ls64": bwd_k6_hex_ls64,
  "byk6_pro_epi": byk6_pro_epi,
  "byk6_per_y": byk6_per_y,
  "byk6_per_y_ls64": byk6_per_y_ls64,
  "hod_pro_epi": hod_pro_epi,
  "hod_rec_base": hod_rec_base,
  "hod_step_miss": hod_step_miss,
  "hod_cand_hit": hod_cand_hit,
  "hod_step_ls64": hod_step_ls64,
  "tsq_pro_epi": tsq_pro_epi,
  "tsq_loop8_wc": tsq_loop8_wc,
  "tsq_tail_wc": tsq_tail_wc,
  "tk2_pro_epi": tk2_pro_epi,
  "tk2_loop16_wc": tk2_loop16_wc,
  "tk2_tail_wc": tk2_tail_wc,
  "tc1_pro_epi": tc1_pro_epi,
  "tc1_loop_32": tc1_loop_32,
  "tcb_loop_32_hot": tcb_loop_32_hot,
  "tcb_pro_epi": tcb_pro_epi,
  "tcb_tail_wc": tcb_tail_wc,
  "tt_loop_32_hot": tt_loop_32_hot,
  "tt_pro_epi": tt_pro_epi,
  "tt_tail_wc": tt_tail_wc,
  "byd_per_y": byd_per_y,
  "byd_pro_epi": byd_pro_epi,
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
  "gate_no_retry": gate_wc,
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
  "zva_loop_2048": zva_loop_2048,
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
  "bar_mid_grp_per_node": bar_mid_grp_per_node,
  "bar_mid_grp_ls64": bar_mid_grp_ls64,
  "bar_grp_per_node": bar_grp_per_node,
  "bar_grp_ls64": bar_grp_ls64,
 }
def fixed_layout() -> Dict[str, object]:
 """Explicit disjoint 64-bit flat virtual address layout inside [0, 2^64) per node,
 plus exact cluster-wide shared-T backing-store byte accounting.
 """
 seed_segs_per_node = G_GRP * SEGS_PER_GRP
 regions = [
  ("HH_TABLE",     0x0000_0000_0000_0000, HH_BKTS * 64),             # 15.5000 EiB (31 * 2^59 B)
  ("SQ0_AP",       0xF800_0000_0000_0000, 1 << 55),                  # 32 PiB decode aperture (2^49 x 64B)
  ("SQ1_AP",       0xF880_0000_0000_0000, 1 << 55),                  # 32 PiB decode aperture (2^49 x 64B)
  ("SQ2_AP",       0xF900_0000_0000_0000, 1 << 56),                  # 64 PiB decode aperture (2^50 x 64B)
  ("K6_96_AP",     0xFA00_0000_0000_0000, 8 * (1 << 46)),            # 512 TiB (8 x 64 TiB windows)
  ("K6_103_AP",    0xFA10_0000_0000_0000, 5 * (1 << 51)),            # 10 PiB (5 x 2 PiB windows)
  ("Z5_AP",        0xFB00_0000_0000_0000, M_X * (1 << 47)),          # 60 PiB (480 x 128 TiB per-X_j slots)
  ("PHASE0_STG",   0xFF80_0000_0000_0000, 2 * SIDE * 8192 + 2 * SIDE * 8),  # Phase-0 2-hop staging
  ("PHASE0_BUF",   0xFFA0_0000_0000_0000, P0_RECV_CAP * 64),         # 4 PiB Phase-0 receive buffer
  ("R2_OVERFLOW",  0xFFB0_0000_0000_0000, OVF_CAP_NODE * 32),        # 4 PiB (2^47 x 32B direct-home overflow)
  ("TBLD_AP",      0xFFD0_0000_0000_0000, 1 << 52),                  # 4 PiB table-builder write aperture
  ("SEED_ARCHIVE", 0xFFE0_0000_0000_0000, seed_segs_per_node * 128), # ~28 GiB
  ("CAND_BUF",     0xFFE1_0000_0000_0000, CAND_CAP * 64),            # 512 TiB (2^43 x 64B)
  ("REQ_BUF",      0xFFE9_0000_0000_0000, REQ_CAP_NODE * 64),        # 1 PiB (2^44 x 64B)
  ("SCRATCH_CODE", 0xFFF9_0000_0000_0000, 1 << 44),                  # 16 TiB scratch, stacks & code
  ("PORT_MMIO",    0xFFFA_0000_0000_0000, 0x1000),                   # 4 KiB 5-port + latch MMIO window
  ("HW_FIFOS",     0xFFFA_0000_0000_1000, 18_048),                   # 17.625 KiB 1-pkt FIFOs (9-line YPIPE)
 ]
 regions_sorted = sorted(regions, key=lambda t: t[1])
 prev_end = 0
 for name, start, size in regions_sorted:
  assert start % 64 == 0 and size > 0
  assert start >= prev_end, f"Overlap at {name}: {hex(start)} < {hex(prev_end)}"
  end = start + size
  assert end <= (1 << 64), f"Region {name} exceeds 2^64!"
  prev_end = end
 ap_names = {"SQ0_AP", "SQ1_AP", "SQ2_AP", "K6_96_AP", "K6_103_AP", "Z5_AP", "TBLD_AP"}
 per_node_va_bytes = sum(sz for _, _, sz in regions)
 per_node_local_bytes = sum(sz for nm, _, sz in regions if nm not in ap_names)
 sq_bytes = ((1 << 113) + (1 << 113) + (1 << 114)) * 64
 z5_bytes = X_GLOBAL * ((1 << 103) + (1 << 102) + (1 << 103) + (1 << 102) + (1 << 102)) * 64
 k6_96_bytes = N_PL * 8 * (1 << 96) * 16384
 k6_103_bytes = N_PL * (2 * (1 << 103) + 3 * (1 << 102)) * 4096
 shared_t_bytes = sq_bytes + z5_bytes + k6_96_bytes + k6_103_bytes
 cluster_bytes = N_NODES * per_node_local_bytes + shared_t_bytes
 node_l2_lo, node_l2_hi = log2_enclosure(Fraction(per_node_va_bytes, 1))
 clus_l2_lo, clus_l2_hi = log2_enclosure(Fraction(cluster_bytes, 1))
 t_l2_lo, t_l2_hi = log2_enclosure(Fraction(shared_t_bytes, 1))
 return {
  "regions": [(nm, hex(st), sz) for nm, st, sz in regions],
  "per_node_bytes": per_node_va_bytes,
  "per_node_local_bytes": per_node_local_bytes,
  "per_node_log2_hi": node_l2_hi,
  "shared_t_bytes": shared_t_bytes,
  "shared_t_log2_hi": t_l2_hi,
  "cluster_bytes": cluster_bytes,
  "cluster_log2_lo": clus_l2_lo,
  "cluster_log2_hi": clus_l2_hi,
  "fits_in_64bit": True,
 }
def compute_pure_grid72_sensitivity(cnt: Dict[str, int]) -> Dict[str, object]:
 """Exact pure-Fraction sensitivity under strict local-RAM-only 2-hop grid72 (zero shared-T, zero H_LATCH),
 evaluated on the retained assembled v17 kernels in field_fwd_p256.s / bwd_emit_p256.s / route_p256.s / home_p256.s.
 """
 k_coh_g = 1 << 10
 n_coh_g = N_NODES // k_coh_g
 n_pools_g = 2048
 cohs_pool_g = n_coh_g // n_pools_g
 p_x_g = 35
 m_x_g = 70
 p_glob_g = n_pools_g * p_x_g * k_coh_g
 segs_g = 322_500
 y_tot_g = G_GRP * segs_g * L_SEG
 leaves_node_g = y_tot_g * 2 * m_x_g
 s_max_g = N_NODES * leaves_node_g
 l_seg_leaves_g = k_coh_g * L_SEG * 2 * m_x_g
 m_coh_leaves_g = k_coh_g * 2 * m_x_g
 bad_res_g = 21
 width_192_ub = (P + (1 << 192) - 1) // (1 << 192)
 e_bad_ub = 2 * bad_res_g * (1 << KEY_BITS) * width_192_ub + 1
 e_good_cond_lb = R - e_bad_ub - 8
 p_pair_lb = Fraction(2 * e_good_cond_lb, R * R) * Fraction(R - 3, R - 1)
 p_pair_ub = Fraction(2, R)
 cross_pairs = (n_pools_g * (n_pools_g - 1) // 2) * cohs_pool_g * cohs_pool_g
 l_coh_grp = segs_g * L_SEG * m_coh_leaves_g
 gamma_unit = cross_pairs * l_coh_grp * l_coh_grp
 r_adj = Fraction(R * R, (R - 1) * (R - 1))
 ps_g: List[Fraction] = [Fraction(1, 1)]
 for g in range(1, G_GRP + 1):
  gg = gamma_unit * g * g
  sg = (s_max_g * g) // G_GRP
  mu_lb = Fraction(gg, 1) * p_pair_lb
  b1 = Fraction(4 * gg * sg * l_seg_leaves_g, 1) * (p_pair_ub ** 2)
  b2_2 = Fraction(2 * gg * l_seg_leaves_g * l_seg_leaves_g, 1) * (p_pair_ub ** 2) * r_adj
  cs = ceil_frac_at_scale(exp_neg_upper(floor_frac_at_scale(mu_lb, 10**24), 28) + 2 * b1 + b2_2, 10**24)
  ps_g.append(min(Fraction(1, 1), cs))
 fl_ub = Fraction(1, 10**6)
 ps_eff_g = [Fraction(1, 1), Fraction(1, 1)] + [
  min(Fraction(1, 1), ps_g[g - 1] + ceil_frac_at_scale(Fraction(2 * gamma_unit * (g - 1) ** 2, 1) * p_pair_ub * fl_ub, 10**24))
  for g in range(2, G_GRP)
 ]
 e_inc_g = Fraction(s_max_g, 2) * (sum(ps_eff_g) / Fraction(G_GRP, 1))
 p_efold = Fraction(24 * EPS, R)
 p_lazy = Fraction(1, 2) + Fraction(16 * EPS, R)
 p_f1 = Fraction(1, 2) + Fraction(4 * (1 << D_STAR_BITS), 1 << 64) + Fraction(16 * EPS, R)
 p_f2 = Fraction(2 * (1 << (256 - (64 - D_STAR_BITS))), R) + Fraction(4 * EPS, R)
 fwd_exp = Fraction(cnt["fwd_pair_hot"], 1) + 6 * p_efold + 6 * p_lazy
 bwd_exp = Fraction(cnt["bwd_pair_hot"], 1) + 18 * p_lazy + 3 + cnt["bwd_i2_fold1"] * p_f1 + cnt["bwd_i2_fold2_step"] * p_f2
 rcb_dbl_wc = 3 * cnt["gfp_sqr_wc"] + 10 * cnt["gfp_mul_wc"] + 28 * cnt["gfp_sub_wc"] + 167
 rcb_add_wc = 14 * cnt["gfp_mul_wc"] + 35 * cnt["gfp_sub_wc"] + 160
 k_by = B_Y.bit_length() - 1
 seg_tree_wc = k_by * cnt["ychain_const_wc"] + (B_Y - 1) * (cnt["ychain_per_lane_wc"] + 16) + k_by * 32
 seg_init_wc = 3 * 256 * (rcb_dbl_wc + rcb_add_wc) + rcb_add_wc + 2_000 + k_by * rcb_dbl_wc + cnt["gfp_inv_wc"] + (5 * (k_by + 2)) * cnt["gfp_mul_wc"] + 5_000 + seg_tree_wc + 6 * B_Y + 32
 leader_y = Fraction((BATCHES_PER_SEG - 1) * cnt["ychain_batch_wc"], L_SEG) + cnt["yprep_wc"] + cnt["ypipe_tx_wc"] + cnt["wfe_iter_wc"] + Fraction(seg_init_wc, L_SEG)
 per_y_g = (
  Fraction(cnt["gfp_inv_wc"] + cnt["byd_pro_epi"] + 64, B_Y * m_x_g)
  + Fraction(cnt["ypipe_entry_wc"] + 2 * cnt["wfe_iter_wc"] + Fraction(cnt["ypipe_pro_epi"], B_Y), m_x_g)
  + leader_y / (k_coh_g * m_x_g) + Fraction(cnt["byd_per_y"], m_x_g)
 )
 r1_fl = max(cnt["r1_flush_stub_wrap"], cnt["dr1_fl_wrap"])
 h1_sch = cnt["txc_wrap"] + cnt["rx_col_disp_wc"] + 2 * cnt["wfe_iter_wc"]
 h2_sch = cnt["txr_wrap"] + cnt["rx_row_disp_wc"] + 2 * cnt["wfe_iter_wc"]
 xport_rec = Fraction(cnt["bwd_flush_stub_wrap"] + cnt["btx_128"] + h1_sch + cnt["r1_128_hot"] + r1_fl + cnt["btx_128"] + h2_sch + cnt["hb_128_hot"], 128)
 tt_1 = (ROWS_STD // 32) * cnt["tt_loop_32_hot"] + (ROWS_STD // K_DIR + 6 * K_DIR) * 4 + 6 * K_DIR * (cnt["tt_pro_epi"] + 31 * cnt["tt_tail_wc"]) + 6 * 2_000_000
 tc1_1 = (ROWS_STD // 32) * cnt["tc1_loop_32"] + 6 * 8192
 tcb_1 = (ROWS_COMB // 32) * cnt["tcb_loop_32_hot"] + (ROWS_COMB // K_DIR + 6 * K_DIR) * 4 + 6 * K_DIR * (cnt["tcb_pro_epi"] + 31 * cnt["tcb_tail_wc"]) + 6 * 2_000_000
 bld_g = Fraction(N_NODES * (p_x_g * tt_1 + m_x_g * tc1_1 + m_x_g * tcb_1 + 65536), 1)
 zva_g = Fraction(N_NODES * ((HH_BKTS * 64 // 524288) * cnt["zva_loop_2048"] + 2 * SIDE * 8 + 1024), 1)
 p0_g = Fraction(N_NODES * 1792 * 2048 * (1 << 20) * 1400, 1)
 e_run_g = e_inc_g * ((fwd_exp * p_x_g + cnt["fwd_pro_epi"]) / m_x_g + (bwd_exp * p_x_g + cnt["bwd_pro_epi"]) / m_x_g + per_y_g + 2 * xport_rec + Fraction(22, 10)) + bld_g + zva_g + p0_g
 lo_g = Fraction(1, 1) - ps_g[G_GRP] - Fraction(1, 10**6)
 p_gate_g = SUCCESS_TARGET / lo_g
 _, l2_hi_g = log2_enclosure((Fraction(256, 1) + p_gate_g * e_run_g) / C_UNIT)
 return {
  "claim_frac": ceil_frac_at_scale(l2_hi_g, 10**15),
  "log2_hi": l2_hi_g,
  "p_glob": p_glob_g,
 }
def compute_certificate(base_dir: str) -> Dict[str, object]:
 cnt = parse_kernel_counts(base_dir)
 lay = fixed_layout()
 assert Y_TOT_FULL < (1 << 52), "u_tot must fit in 52 bits"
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
 q_p0_node_ub = Fraction(2 * (1 << (256 - 72)), R)
 p0_node_mean = Fraction(P0_PTS_TOT, 1) * q_p0_node_ub
 p0_node_var = p0_node_mean + Fraction(P0_CHAINS_TOT * (P0_CHAIN_LEN ** 2), 1) * r_pair_adj * (q_p0_node_ub ** 2)
 E_p0_ovf = mu_p0_ub * (p0_node_var / ((Fraction(P0_RECV_CAP - 2 * P0_CHAIN_LEN, 1) - p0_node_mean) ** 2))
 delta_p0_recv_loss = E_p0_ovf / Fraction(P0_RECV_SLACK, 1)
 E_bad_C = Fraction(P0_PTS_TOT ** 4, 1) * q_p0_max / Fraction(R, 1)
 E_bad_C_shared = Fraction(64 * (P0_PTS_TOT ** 6), 1) * q_p0_max / Fraction(R * R, 1)
 E_bad_C2 = E_bad_C + E_bad_C * E_bad_C + E_bad_C_shared
 p_sid_C = E_bad_C2 / Fraction((1 << 18) ** 2, 1)
 E_bad_other = (
  Fraction(16, 1) * (mu_p0_ub ** 4) / Fraction(R, 1)
  + Fraction(80, 1) * (mu_p0_ub ** 3) / Fraction(R, 1)
  + Fraction(84, 1) * (mu_p0_ub ** 2) / Fraction(R, 1)
  + Fraction(4 * P0_PTS_TOT * P0_PTS_TOT, R)
  + Fraction(2, 1) * mu_p0_ub / Fraction(R, 1)
 )
 p_sid_other = E_bad_other / Fraction(1 << 17, 1)
 delta_p0_sidon = p_sid_C + p_sid_other
 delta_p0_bin3 = (
  Fraction(P0_PTS_TOT * (P0_PTS_TOT - 1) * (P0_PTS_TOT - 2), 6) * (q_p0_max ** 2)
  + Fraction(P0_CHAINS_TOT * P0_CHAIN_LEN * (P0_CHAIN_LEN - 1) * P0_PTS_TOT, 2) * r_pair_adj * (q_p0_max ** 2)
  + Fraction(P0_CHAINS_TOT * P0_CHAIN_LEN * (P0_CHAIN_LEN - 1), 2) * q_p0_max
 )
 p_rej_r_once = Fraction(R256 - R + 1, R256)
 p_rej_p_once = Fraction(EPS + 1, R256)
 delta_p0_rej = Fraction(3 * P0_CHAINS_TOT, 1) * (p_rej_r_once ** T_REJ)
 delta_phase0 = delta_p0_count + delta_p0_reuse + delta_p0_recv_loss + delta_p0_bin3 + delta_p0_sidon + delta_p0_rej
 width_192_ub = (P + (1 << 192) - 1) // (1 << 192)
 E_bad_ub = 2 * BAD_RESIDUES * (1 << KEY_BITS) * width_192_ub + 1
 E_good_lb = R - E_bad_ub
 eta_guard = Fraction(E_bad_ub, R)
 E_good_cond_lb = E_good_lb - 8
 w_174_exp = (((1 << GUARD_BITS) + BAD_RESIDUES) * P + (1 << 192) - 1) // (1 << 192) + 2
 w_136_Sub_exp = (((1 << 56) + BAD_RESIDUES) * P + (1 << 192) - 1) // (1 << 192) + 2
 w_136_exp = w_136_Sub_exp
 w_node_exp = (1 << 64) * w_136_Sub_exp
 def v_count_L_bkts(L: int) -> int:
  return ((L * 2048 + 30) // 31) * w_136_Sub_exp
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
 delta_flush_1leaf = Fraction(0, 1)
 ps_eff: List[Fraction] = [ps[g] for g in range(G_GRP)]
 sum_ps = sum(ps_eff)
 sum_ps_mid = sum(ps_eff[:-1])
 E_factor = sum_ps / Fraction(G_GRP, 1)
 E_inc_open = Fraction(S_MAX, 2) * E_factor
 load_slot_asymp = Fraction(S_MAX, 2) * q_L_eff(1 << 20) / Fraction(1 << 20, 1)
 assert load_slot_asymp < Fraction(1, 2), f"load_slot_asymp={float(load_slot_asymp)}"
 L_GRP_LEAVES = S_MAX // G_GRP
 C_SEG_GRP = N_COH * SEGS_PER_GRP
 v_node_ratio = Fraction(w_node_exp, P)
 q_node_eff = (Fraction(1, 1) + eps_hash) * v_node_ratio
 p_hvy_node = Fraction(2, 1) / (eps_hash * eps_hash * Fraction((R - 1) * w_node_exp, P))
 mu_home_grp = Fraction(L_GRP_LEAVES, 1) * q_node_eff
 ovf_usable = OVF_CAP_NODE - 2 * L_SEG_LEAVES - 2
 assert mu_home_grp < Fraction(ovf_usable, 2), f"mu_home_grp={float(mu_home_grp)} too close to {ovf_usable}"
 pair_prob_node = Fraction(2, R - 1) * v_node_ratio + v_node_ratio * v_node_ratio
 sum_seg_pairs_node = Fraction(C_SEG_GRP * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * pair_prob_node
 gap_ovf = Fraction(ovf_usable, 1) - mu_home_grp
 delta_ovf_1grp = p_hvy_node + (mu_home_grp + 2 * sum_seg_pairs_node) / (gap_ovf * gap_ovf)
 delta_ovf_fixed = Fraction(G_GRP, 1) * delta_ovf_1grp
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
  use_det_c12 = (2 * L_cur - 2 > 4 * L_SEG_LEAVES + mu_hi)
  if use_det_c12:
   k_need = 2 * L_cur - 2 - 2 * L_SEG_LEAVES
   p_win_extra = Fraction(0, 1)
  else:
   k_need = 2 * L_cur - 2
   p_win_extra = (
    Fraction(2 * (M_COH_LEAVES - 1), 1)
    * (Fraction(v_count_L_bkts(L_hi), P - 1) + Fraction(2, E_good_cond_lb))
    + Fraction(2 * L_SEG_LEAVES, 1) * Fraction(2 * v_count_L_bkts(L_hi), R) * r_adj
   )
  assert mu_hi < k_need, f"mu_hi={float(mu_hi)} >= k_need={k_need} at L={L_cur}"
  pair_prob_seg = Fraction(2, R - 1) * v_hi_ratio + v_hi_ratio * v_hi_ratio
  sum_seg_pairs = Fraction(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * pair_prob_seg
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
  gap = Fraction(k_need, 1) - mu_hi
  b_cheb_fixed_b = p_hvy + (mu_hi + 2 * sum_seg_pairs) / (gap * gap)
  scale_bound = p_win_extra + bkt_mass_pass_cond * min(b_chern_fixed_b, b_cheb_fixed_b)
  delta_probe_fixed += ceil_frac_at_scale(scale_bound, 10**24)
  if L_hi == HH_BKTS:
   break
  L_cur = L_hi + 1
 E_cand_h_fixed = (
  Fraction(S_MAX * S_MAX, 2) * q_key174_det * r_adj * q_node_cond_det
  + Fraction(S_MAX * M_COH_LEAVES, 2) * q_node_cond_det * (q_key174_f_approx + Fraction(2, R))
  + Fraction(2 * L_SEG_LEAVES * S_MAX, 1) * q_key174_det
  + Fraction(L_SEG_LEAVES * L_SEG_LEAVES, 1) * q_key174_det * r_adj
  + Fraction(M_COH_LEAVES * M_COH_LEAVES, 1) * (q_key174_f_approx + Fraction(2, R))
 )
 delta_cand_fixed = E_cand_h_fixed / Fraction(CAND_CAP - 1, 1)
 E_req_node_fixed = (
  Fraction(LEAVES_PER_NODE_FULL * S_MAX, 1) * q_key174_det
  + Fraction(LEAVES_PER_NODE_FULL * LEAVES_PER_NODE_FULL, 1) * q_key174_det * r_adj
  + Fraction(LEAVES_PER_NODE_FULL * M_COH_LEAVES, 1) * (q_key174_f_approx + Fraction(2, R))
 )
 delta_req_fixed = Fraction(2, 1) * E_req_node_fixed / Fraction(REQ_CAP_NODE - 1, 1)
 delta_res_blk_coll = Fraction(2 * 4096, 1) * q_key174_det * r_adj
 delta_cap_fixed = delta_ovf_fixed + delta_probe_fixed + delta_cand_fixed + delta_req_fixed + delta_res_blk_coll
 delta_cap_tot = mu_ub * delta_cap_fixed
 n_batches_tot = N_NODES * (Y_TOT_FULL // B_Y)
 delta_rej_main = (
  Fraction(2, 1) * (p_rej_p_once ** T_REJ)
  + Fraction(3 * C_SEG_TOT, 1) * (p_rej_r_once ** T_REJ)
  + Fraction(n_batches_tot, 1) * (p_rej_p_once ** T_REJ)
 )
 delta_zero_batch = Fraction(2 * S_MAX, R)
 delta_fail_det = ceil_frac_at_scale(delta_phase0 + delta_cap_tot + delta_rej_main + delta_zero_batch, 10**24)
 delta_tot = p_no_coll_full + delta_fail_det
 lo_run = Fraction(1, 1) - delta_tot
 assert lo_run > Fraction(999, 1000), f"lo_run too low: {float(lo_run)}"
 R128 = 1 << 128
 need_num = SUCCESS_TARGET.numerator * R128 * lo_run.denominator
 need_den = SUCCESS_TARGET.denominator * lo_run.numerator
 K_gate = (need_num + need_den - 1) // need_den
 p_gate = Fraction(K_gate, R128)
 assert p_gate * lo_run >= SUCCESS_TARGET
 assert Fraction(K_gate - 1, R128) * lo_run < SUCCESS_TARGET
 p_k6_sextic_fold = Fraction(12 * 14 * EPS, R - 1)
 p_k6_quartic_fold = Fraction(8 * 9 * EPS, R - 1)
 p_thm1_lazy = Fraction(1, 2) + Fraction(16 * EPS, R)
 p_i2_f1 = Fraction(1, 2) + Fraction(4 * (1 << D_STAR_BITS), 1 << 64) + Fraction(16 * EPS, R)
 p_i2_f2 = Fraction(2 * (1 << (256 - (64 - D_STAR_BITS))), R) + Fraction(4 * EPS, R)
 fwd_k6_2hex_exp = (
  Fraction(cnt["fwd_k6_2hex_hot"], 1)
  + 2 * cnt["fwd_k6_fold_cold"] * p_k6_sextic_fold
  + 2 * cnt["fwd_k6_mm_cold"] * p_thm1_lazy
 )
 bwd_k6_hex_exp = (
  Fraction(cnt["bwd_k6_hex_pos_hot"], 1)
  + Fraction(cnt["bwd_k6_neg_iq"], 2)              # sigma_2 = -1 with exact prob 1/2
  + 8 * 4 * p_thm1_lazy
  + 3 * 11 * p_k6_quartic_fold
  + 3 * 4
  + 3 * (cnt["bwd_k6_i2_f1"] * p_i2_f1 + cnt["bwd_k6_i2_f2"] * p_i2_f2)
  + 6 * (cnt["ldec_emit_one_hot"] + cnt["ldec_sq_fix_wc"])
 )
 inst_fwd_per_inc = (fwd_k6_2hex_exp * N_HEX_PAIRS + cnt["fwd_k6_pro_epi"]) / M_X
 inst_bwd_per_inc = (bwd_k6_hex_exp * N_HEX + cnt["bwd_k6_pro_epi"]) / M_X
 rcb_dbl_wc = 3 * cnt["gfp_sqr_wc"] + 10 * cnt["gfp_mul_wc"] + 28 * cnt["gfp_sub_wc"] + 167
 rcb_add_wc = 14 * cnt["gfp_mul_wc"] + 35 * cnt["gfp_sub_wc"] + 160
 assert rcb_dbl_wc == 2_022 and rcb_add_wc == 2_316
 k_by = B_Y.bit_length() - 1
 assert (1 << k_by) == B_Y
 seg_tree_wc = k_by * cnt["ychain_const_wc"] + (B_Y - 1) * (cnt["ychain_per_lane_wc"] + 16) + k_by * 32
 seg_init_wc = (
  3 * 256 * (rcb_dbl_wc + rcb_add_wc) + rcb_add_wc + 2_000
  + k_by * rcb_dbl_wc
  + cnt["gfp_inv_wc"] + (5 * (k_by + 2)) * cnt["gfp_mul_wc"] + 5_000
  + seg_tree_wc
  + 6 * B_Y + 32
 )
 leader_per_Y = (
  Fraction((BATCHES_PER_SEG - 1) * cnt["ychain_batch_wc"], L_SEG)
  + Fraction(cnt["yprep_k6_wc"], 1)
  + Fraction(cnt["ypipe_tx_wc"] + cnt["wfe_iter_wc"], 1)
  + Fraction(seg_init_wc, L_SEG)
 )
 per_Y_per_inc = (
  Fraction(cnt["gfp_inv_wc"] + cnt["byk6_pro_epi"] + 64, B_Y * M_X)
  + Fraction(
   cnt["ypipe_entry_wc"] + 2 * cnt["wfe_iter_wc"] + Fraction(cnt["ypipe_pro_epi"], B_Y),
   M_X,
  )
  + leader_per_Y / (K_COH * M_X)
  + Fraction(cnt["byk6_per_y"], M_X)
 )
 inst_leaf_hot = inst_fwd_per_inc + inst_bwd_per_inc + per_Y_per_inc
 C_PROBE_MAX = (
  cnt["casp_s1_enter"] + cnt["casp_ovf_extra"] + cnt["hod_rec_base"] + PROBE_CAP * cnt["hod_step_miss"]
 )
 L_WIN_OWN = 2 * L_SEG_LEAVES + PROBE_CAP
 w_own_prox_v = v_count_L_bkts(L_WIN_OWN + PROBE_CAP)
 p_own_prox = (
  Fraction(M_COH_LEAVES - 1, 1) * (Fraction(2 * w_own_prox_v, P - 1) + Fraction(2, R))
  + Fraction(L_SEG_LEAVES, 1) * Fraction(2 * w_own_prox_v, R) * r_adj
  + Fraction(2 * L_SEG * M_X, R)
 )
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
 p_heavy_and_dpair_uncond = Fraction(PROBE_CAP + 1, 1) * delta_probe_fixed + Fraction(S_MAX, R)
 for L in range(1, PROBE_CAP + 1):
  v_r = Fraction(v_count_L_bkts(L), P)
  p_h_L = bkt_mass_pass_uncond * p_heavy_fixed_b(L)
  p_oth2_L = bkt_mass_pass_uncond * Fraction(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * (
   Fraction(2, R - 1) * v_r + v_r * v_r
  )
  p_heavy_and_dpair_uncond += (L + 1) * (p_h_L + p_oth2_L)
 p_heavy_and_dpair_uncond = ceil_frac_at_scale(p_heavy_and_dpair_uncond, 10**24)
 w_1bkt_es_num = 2 * w_1bkt_v_ub + 2 * B_Y * M_X
 Delta_ES = Fraction(2 * PROBE_CAP * L_SEG_LEAVES * C_PROBE_MAX * w_1bkt_es_num, R)
 Delta_ES_steps = Fraction(2 * PROBE_CAP * L_SEG_LEAVES * (PROBE_CAP + 1) * w_1bkt_es_num, R)
 fact2 = [1] * (PROBE_CAP + 1)
 fact2p1 = [1] * (PROBE_CAP + 1)
 f_cur = 1
 for L in range(1, PROBE_CAP + 1):
  f_cur *= (2 * L - 1) * (2 * L)
  fact2[L] = f_cur
  fact2p1[L] = f_cur * (2 * L + 1)
 q1_eff = q_L_eff(1)
 L_EXACT = 15
 assert Fraction(2048, 31) + Fraction(30, 31 * (L_EXACT + 1)) == Fraction((2048 * (L_EXACT + 1) + 30) // 31, L_EXACT + 1)
 cold_probe_sum_insns = Fraction(0, 1)
 cold_probe_sum_steps = Fraction(0, 1)
 es_total_slack_insns = Fraction(0, 1)
 PROBE_BLK = 4
 for b0 in range(0, G_GRP, PROBE_BLK):
  b1 = min(G_GRP - 1, b0 + PROBE_BLK - 1)
  blk_len = b1 - b0 + 1
  S_g_end = (S_MAX * (b1 + 1)) // G_GRP
  C_g = (b1 + 1) * C_SEG_GRP
  u1_g = ceil_frac_at_scale(Fraction(S_g_end, 2) * q1_eff, 10**12)
  u_tail = ceil_frac_at_scale(Fraction(S_g_end, 2) * q_L_eff(L_EXACT + 1) / (L_EXACT + 1), 10**12)
  a_tail = ceil_frac_at_scale(u_tail * exp_pos_upper(Fraction(1, 1) - u_tail, 18), 10**12)
  assert a_tail < 1
  a2_t = a_tail * a_tail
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
   p_s0_occ_g * cnt["casp_s1_enter"]
   + p_full1_g * (cnt["casp_ovf_extra"] + cnt["hod_rec_base"])
   + e_extra_bkts_g * cnt["hod_step_miss"]
  )
  bar_steps_bern_g = p_full1_g + e_extra_bkts_g
  es_std_g = ceil_sqrt_frac(Fraction(C_g, 2)) * Delta_ES
  es_std_steps_g = ceil_sqrt_frac(Fraction(C_g, 2)) * Delta_ES_steps
  uncond_slack_g = (
   C_PROBE_MAX * (p_own_prox + p_own_run_uncond + p_heavy_and_dpair_uncond + Fraction(1, R))
   + es_std_g
  )
  uncond_steps_g = (
   (PROBE_CAP + 1) * (p_own_prox + p_own_run_uncond + p_heavy_and_dpair_uncond + Fraction(1, R))
   + es_std_steps_g
  )
  w_blk = sum(ps_eff[b0:b1 + 1])
  cold_probe_sum_insns += w_blk * (2 * bar_c_bern_g) + blk_len * (2 * uncond_slack_g)
  cold_probe_sum_steps += w_blk * (2 * bar_steps_bern_g) + blk_len * (2 * uncond_steps_g)
  es_total_slack_insns += blk_len * (2 * uncond_slack_g)
 cold_probe_E_insns_per_inc = cold_probe_sum_insns / sum_ps
 cold_probe_E_steps_per_inc = cold_probe_sum_steps / sum_ps
 es_slack_per_inc = es_total_slack_insns / sum_ps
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
 E_cands_tot = mu_ub
 for g in range(G_GRP):
  S_g_end = (S_MAX * (g + 1)) // G_GRP
  E_l1_matches_tot += ps_eff[g] * Fraction(L_GRP_LEAVES, 1) * (Fraction(S_g_end, 1) * q_l1_det + own_l1_per_leaf)
  E_cands_tot += ps_eff[g] * Fraction(L_GRP_LEAVES, 1) * (Fraction(S_g_end, 1) * q_key174_det + own_174_per_leaf)
 E_l1_matches_tot += E_cands_tot
 row_leaf_hot = E_inc_open * inst_leaf_hot
 row_xport_hot = Fraction(0, 1)
 l1_match_wc = cnt["casp_ovf_extra"] + cnt["hod_rec_base"] + 2 * cnt["hod_cand_hit"]
 row_home_cold = E_inc_open * cold_probe_E_insns_per_inc + E_l1_matches_tot * l1_match_wc
 row_grp_drain = Fraction(N_NODES, 1) * sum_ps * cnt["hod_pro_epi"]
 assert (HH_BKTS * 64) % 524288 == 0
 zva_per_node = (HH_BKTS * 64 // 524288) * cnt["zva_loop_2048"] + 2 * SIDE * 8 + 1024
 row_zero_init = Fraction(N_NODES * zva_per_node, 1)
 zva256_extra_per_node = (HH_BKTS * 64 // 65536 - HH_BKTS * 64 // 524288) * cnt["zva_loop_2048"]
 sq_bank_setup_wc = 3 * cnt["gfp_mul_wc"] + cnt["tsq_pro_epi"] + 64
 bld_sq_tot = (
  2 * (1 << 64) * (((1 << 49) // 8) * cnt["tsq_loop8_wc"] + sq_bank_setup_wc)
  + (1 << 64) * (((1 << 50) // 8) * cnt["tsq_loop8_wc"] + sq_bank_setup_wc)
 )
 c1_bank_setup_wc = cnt["gfp_mul_wc"] + cnt["yprep_frac_wc"] + cnt["tc1_pro_epi"] + 64
 bld_z0_1x = (1 << 64) * (((1 << 39) // 32) * cnt["tc1_loop_32"] + c1_bank_setup_wc)
 bld_z1_1x = (1 << 64) * (((1 << 38) // 32) * cnt["tc1_loop_32"] + c1_bank_setup_wc)
 def _comb_bank_wc(row_bits: int) -> int:
  n_r = 1 << row_bits
  return (
   (n_r // 32) * cnt["tcb_loop_32_hot"]
   + (n_r // K_DIR + K_DIR) * 4
   + K_DIR * (cnt["tcb_pro_epi"] + 31 * cnt["tcb_tail_wc"] + 256)
   + 2 * cnt["gfp_mul_wc"] + cnt["yprep_frac_wc"] + 128
  )
 bld_z20_1x = 2_000_000 + (1 << 64) * _comb_bank_wc(39)
 bld_z21_1x = 2_000_000 + (1 << 64) * _comb_bank_wc(38)
 bld_zz2_1x = 2_000_000 + (1 << 64) * _comb_bank_wc(38)
 bld_z5_tot = X_GLOBAL * (bld_z0_1x + bld_z1_1x + bld_z20_1x + bld_z21_1x + bld_zz2_1x)
 k6_col_calls_96 = N_HEX_PAIRS + 2 * N_HEX
 bld_k6_96_1pl = 8 * (1 << 64) * k6_col_calls_96 * (
  ((1 << 32) // 16) * cnt["tk2_loop16_wc"] + cnt["tk2_pro_epi"] + 2 * cnt["gfp_mul_wc"] + 128
 )
 bld_k6_103_1pl = (1 << 64) * N_HEX_PAIRS * (
  2 * (((1 << 39) // 16) * cnt["tk2_loop16_wc"] + cnt["tk2_pro_epi"] + 2 * cnt["gfp_mul_wc"] + 128)
  + 3 * (((1 << 38) // 16) * cnt["tk2_loop16_wc"] + cnt["tk2_pro_epi"] + 2 * cnt["gfp_mul_wc"] + 128)
 )
 bld_k6_poly_prep = N_PL * N_HEX * 1_000_000
 bld_k6_tot = bld_k6_poly_prep + N_PL * (bld_k6_96_1pl + bld_k6_103_1pl)
 row_tbl_build = Fraction(bld_sq_tot + bld_z5_tot + bld_k6_tot + N_NODES * (cnt["bar_grp_per_node"] + 65536), 1)
 tbl_st64b_tot = (
  (1 << 115)
  + X_GLOBAL * ((1 << 103) + (1 << 102) + (1 << 103) + (1 << 102) + (1 << 102))
  + N_PL * (
   8 * (1 << 96) * k6_col_calls_96
   + N_HEX_PAIRS * (2 * (1 << 103) + 3 * (1 << 102))
  )
 )
 hop1_sched_per_blk = cnt["txc_wrap"] + cnt["rx_col_disp_wc"] + 2 * cnt["wfe_iter_wc"]
 hop2_sched_per_blk = cnt["txr_wrap"] + cnt["rx_row_disp_wc"] + 2 * cnt["wfe_iter_wc"]
 end_grp_drain_per_node = SIDE * (
  cnt["dtxc_wrap"] + cnt["dtx_var_wc"] + cnt["rx_col_disp_wc"] + cnt["dr1_var_wc"]
  + cnt["dtxr_wrap"] + cnt["dtx_var_wc"] + cnt["rx_row_disp_wc"] + cnt["dhb_var_hot_wc"]
  + 4 * cnt["wfe_iter_wc"]
 )
 p0_xport_per_pt = Fraction(
  2 * cnt["btx_128"] + cnt["r1_128_hot"] + hop1_sched_per_blk + hop2_sched_per_blk,
  64,
 )
 p0_per_pt_insns = (
  Fraction(cnt["ychain_p0_wc"] * (P0_CHAIN_LEN - 1), P0_BATCH * P0_CHAIN_LEN)
  + cnt["gfp_mul_wc"]   # z = MontMul(x_mont, 2^-192 mod P) = (x_std * 2^-192) mod P in [0, P)
  + p0_xport_per_pt
  + 450
  + 64
 )
 p0_chain_init_exact = 2 * 256 * (rcb_dbl_wc + rcb_add_wc) + 5_000
 p0_per_node_insns = (
  Fraction(P0_CHAINS_PER_NODE * p0_chain_init_exact, 1)
  + Fraction(P0_PTS_PER_NODE, 1) * p0_per_pt_insns
  + Fraction(end_grp_drain_per_node, 1)
  + Fraction(cnt["bar_grp_per_node"], 1)
  + Fraction(1 << 32, 1)
 )
 row_phase0 = Fraction(N_NODES, 1) * p0_per_node_insns + Fraction(P0_SID_FILTER_WC, 1)
 res_seed_rcb_wc = (
  2_000
  + 3 * 256 * (rcb_dbl_wc + rcb_add_wc) + rcb_add_wc + 8 * rcb_dbl_wc
  + cnt["gfp_inv_wc"] + 50 * cnt["gfp_mul_wc"] + 5_000
 )
 res_yc256_wc = cnt["ychain_const_wc"] + 256 * cnt["ychain_per_lane_wc"]
 res_expand256_wc = 8 * cnt["ychain_const_wc"] + 255 * (cnt["ychain_per_lane_wc"] + 16) + 8 * 32 + 6 * 256 + 32
 res_scan4096_wc = res_expand256_wc + (15 + 16) * res_yc256_wc
 res_key4096_wc = 4096 * (cnt["gfp_mul_wc"] + cnt["yprep_frac_wc"] + 96)
 res_1endpt_wc = res_seed_rcb_wc + res_scan4096_wc + res_key4096_wc
 res_final_verify_wc = 10_000 + 50_000 + 256 * (rcb_dbl_wc + rcb_add_wc) + 5_000
 cand_res_wc = 2 * res_1endpt_wc + res_final_verify_wc
 row_sync_res = (
  Fraction(N_NODES, 1) * (sum_ps_mid * cnt["bar_mid_grp_per_node"] + ps_eff[G_GRP - 1] * cnt["bar_grp_per_node"])
  + E_cands_tot * cand_res_wc
 )
 wc_inst_per_inc = (
  Fraction(cnt["fwd_k6_2hex_wc"] * N_HEX_PAIRS + cnt["fwd_k6_pro_epi"], M_X)
  + Fraction(cnt["bwd_k6_hex_wc_arith"] * N_HEX + cnt["bwd_k6_pro_epi"], M_X)
  + per_Y_per_inc
  + 2 * (cnt["casp_s1_enter"] + cnt["casp_ovf_extra"] + cnt["hod_rec_base"]
     + PROBE_CAP * (cnt["hod_step_miss"] + 2 * cnt["hod_cand_hit"]))
 )
 W_opened_wc = (
  Fraction(S_MAX, 2) * wc_inst_per_inc
  + Fraction(N_NODES, 1) * (G_GRP * cnt["hod_pro_epi"] + (G_GRP - 1) * cnt["bar_mid_grp_per_node"] + cnt["bar_grp_per_node"])
  + row_zero_init
  + row_tbl_build
  + row_phase0
  + Fraction(N_NODES * P0_RECV_CAP * 450, 1)
  + Fraction(N_NODES * CAND_CAP, 1) * cand_res_wc
 )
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
 nols64_per_inc = (
  Fraction(cnt["fwd_k6_2hex_ls64"] * N_HEX_PAIRS, M_X)
  + Fraction(cnt["bwd_k6_hex_ls64"] * N_HEX, M_X)
  + Fraction(cnt["ypipe_entry_ls64"] + cnt["byk6_per_y_ls64"], M_X)
  + Fraction(cnt["ypipe_tx_ls64"] + cnt["yprep_k6_ls64"], K_COH * M_X)
  + cold_probe_E_steps_per_inc * cnt["hod_step_ls64"]
 )
 nols64_bld = Fraction(tbl_st64b_tot * 3, 1)
 drain_ls64_per_buf = 2 * cnt["dtx_var_ls64"] + cnt["dr1_var_ls64"] + cnt["dhb_var_ls64"]
 nols64_bar = Fraction(N_NODES, 1) * (
  ps_eff[G_GRP - 1] * cnt["bar_grp_ls64"] + sum_ps_mid * cnt["bar_mid_grp_ls64"]
 )
 nols64_p0 = (
  Fraction(P0_PTS_TOT, 1) * (Fraction(2 * cnt["btx_128_ls64"] + cnt["r1_128_ls64"], 64) + 48)
  + Fraction(N_NODES * (SIDE * drain_ls64_per_buf + cnt["bar_grp_ls64"] + 6 * P0_TAKE), 1)
  + Fraction(1 << 66, 1)
 )
 nols64_wc = (
  Fraction(S_MAX, 2) * (nols64_per_inc + 2 * (PROBE_CAP + 1) * cnt["hod_step_ls64"])
  + nols64_bld
  + nols64_p0
  + Fraction(N_NODES * P0_RECV_CAP * 48, 1)
  + Fraction(N_NODES * CAND_CAP * 48, 1)
  + Fraction(N_NODES, 1) * (cnt["bar_grp_ls64"] + (G_GRP - 1) * cnt["bar_mid_grp_ls64"])
 )
 E_run_nols64 = E_run + E_inc_open * nols64_per_inc + nols64_bld + nols64_bar + nols64_p0 + delta_fail_det * nols64_wc
 E_tot_nols64_units = (Fraction(GATE_WC_INSTS, 1) + p_gate * E_run_nols64) / C_UNIT
 nols64_l2_lo, nols64_l2_hi = log2_enclosure(E_tot_nols64_units)
 nols64_claim = ceil_frac_at_scale(nols64_l2_hi, 10**15)
 E_run_zva256 = E_run + (Fraction(1, 1) + delta_fail_det) * Fraction(N_NODES * zva256_extra_per_node, 1)
 E_tot_zva256_units = (Fraction(GATE_WC_INSTS, 1) + p_gate * E_run_zva256) / C_UNIT
 zva256_l2_lo, zva256_l2_hi = log2_enclosure(E_tot_zva256_units)
 zva256_claim = ceil_frac_at_scale(zva256_l2_hi, 10**15)
 pure_grid72 = compute_pure_grid72_sensitivity(cnt)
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
   "delta_flush_1leaf": delta_flush_1leaf,
   "delta_ovf_fixed": delta_ovf_fixed,
   "delta_phase0": delta_phase0,
   "delta_p0_count": delta_p0_count,
   "delta_p0_reuse": delta_p0_reuse,
   "delta_p0_recv_loss": delta_p0_recv_loss,
   "delta_p0_bin3": delta_p0_bin3,
   "delta_p0_sidon": delta_p0_sidon,
   "delta_probe_fixed": delta_probe_fixed,
   "delta_cand_fixed": delta_cand_fixed,
   "delta_req_fixed": delta_req_fixed,
   "delta_res_blk_coll": delta_res_blk_coll,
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
  "tbl_breakdown": {
   "sq_tot": bld_sq_tot,
   "z5_tot": bld_z5_tot,
   "k6_tot": bld_k6_tot,
  },
  "inst_fwd_per_inc": inst_fwd_per_inc,
  "inst_bwd_per_inc": inst_bwd_per_inc,
  "per_Y_per_inc": per_Y_per_inc,
  "seg_init_wc": seg_init_wc,
  "cand_res_wc": cand_res_wc,
  "res_1endpt_wc": res_1endpt_wc,
  "inst_leaf_hot": inst_leaf_hot,
  "eff_inst_per_inc": E_run / E_inc_open,
  "es_slack_per_inc": es_slack_per_inc,
  "nols64": {
   "extra_per_inc": nols64_per_inc,
   "claim_frac": nols64_claim,
   "log2_hi": nols64_l2_hi,
  },
  "zva256": {
   "extra_per_inc": Fraction(N_NODES * zva256_extra_per_node, 1) / E_inc_open,
   "claim_frac": zva256_claim,
   "log2_hi": zva256_l2_hi,
  },
  "pure_grid72": pure_grid72,
 }
def main() -> None:
 base_dir = os.path.dirname(os.path.abspath(__file__))
 c = compute_certificate(base_dir)
 E_inc = c["E_inc_open"]
 E_run = c["E_run"]
 live_v16 = Fraction(1946480232524881, 15625000000000)
 gain_vs_v16 = live_v16 - c["claim_frac"]
 print(f"Exact claim rational : {c['claim_frac'].numerator}/{c['claim_frac'].denominator}")
 print(f"Exact claim decimal  : {fmt_frac_ceil(c['claim_frac'], 15)}")
 print(f"Gain vs #1 SOTA v16  : -{fmt_frac_floor(gain_vs_v16, 15)} bits (-{fmt_frac_floor(gain_vs_v16 * 1000, 4)} mbit)")
 print(f"Log2 enclosure       : [{fmt_frac_floor(c['log2_lo'], 18)}, {fmt_frac_ceil(c['log2_hi'], 18)}]")
 print(f"E_run insts log2     : <= {fmt_frac_ceil(c['E_run_insts_l2_hi'], 6)}  (units <= {fmt_frac_ceil(c['E_run_units_l2_hi'], 6)})")
 print(f"E_total insts log2   : <= {fmt_frac_ceil(c['E_total_insts_l2_hi'], 6)}")
 print(f"Prep (p0+bld+zva) l2 : <= {fmt_frac_ceil(c['prep_l2_hi'], 6)}")
 print(f"no-LS64 sensitivity  : {fmt_frac_ceil(c['nols64']['claim_frac'], 15)} (+{fmt_frac_ceil(c['nols64']['extra_per_inc'], 2)} insts/inc)")
 print(f"256B-ZVA sensitivity : {fmt_frac_ceil(c['zva256']['claim_frac'], 15)} (+{fmt_frac_ceil(c['zva256']['extra_per_inc'], 2)} insts/inc)")
 print(f"pure_grid72 sens.    : {fmt_frac_ceil(c['pure_grid72']['claim_frac'], 15)} (zero shared-T / zero H_LATCH)")
 print(f"K_gate               : {c['K_gate']}")
 print(f"p_gate (ceil)        : <= {fmt_frac_ceil(c['p_gate'], 15)}")
 print(f"lo_run (floor)       : >= {fmt_frac_floor(c['lo_run'], 15)}")
 for k, v in c["failures"].items():
  print(f"  {k:19s}: <= {float(v):.4e}")
 print(f"mu_g (floor)         : >= {fmt_frac_floor(c['mu_g_full_lb'], 9)}  (mu_ub={fmt_frac_ceil(c['mu_ub'], 6)})")
 print(f"leaf parts (ceil)    : fwd={fmt_frac_ceil(c['inst_fwd_per_inc'], 4)}, bwd={fmt_frac_ceil(c['inst_bwd_per_inc'], 4)}, perY={fmt_frac_ceil(c['per_Y_per_inc'], 4)}, seg_init={c['seg_init_wc']}")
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
 print(f"Per-node VA bytes    : {lay['per_node_bytes']} (2^{fmt_frac_ceil(lay['per_node_log2_hi'], 6)} B < 2^64 B)")
 print(f"Shared-T RAM bytes   : {lay['shared_t_bytes']} (2^{fmt_frac_ceil(lay['shared_t_log2_hi'], 6)} B)")
 print(f"Cluster RAM bytes    : {lay['cluster_bytes']} (2^{fmt_frac_ceil(lay['cluster_log2_hi'], 6)} B)")
 print(f"cand_res_wc (exact)  : {c['cand_res_wc']} (1-endpoint={c['res_1endpt_wc']})")
 print(f"All-path WC log2     : <= {fmt_frac_ceil(c['wc_l2_hi'], 6)}")
if __name__ == "__main__":
 main()
