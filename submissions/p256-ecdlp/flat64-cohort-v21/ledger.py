#!/usr/bin/env python3
"""Exact pure-Fraction rational certificate for flat64-cohort-v21 (p256-ecdlp).

Zero floating point in any certified quantity: every probability bound, cost row,
memory bound, log2 enclosure, and no-LS64 sensitivity figure is computed with
exact Python fractions.Fraction arithmetic directly from the assembled .s files.
"""

from __future__ import annotations
from fractions import Fraction
F = Fraction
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
SUCCESS_TARGET = F(39, 100)

# 2. Architecture Parameters (100% Flat 64-bit grid72, Zero Custom Bridge)
N_NODES = 1 << 72
SIDE = 1 << 36                     # peers along each row / column
K_COH = 1 << 10
N_COH = N_NODES // K_COH           # 2^62 independent Y-cohorts
N_POOLS = 2048
COHS_PER_POOL = N_COH // N_POOLS   # 2^51 cohorts per pool
P_X = 24
M_X = 2 * P_X                      # 48 permanent X points per node
PAIRS_PER_POOL = P_X * K_COH       # 24,576 distinct pairs per pool (49,152 X's/pool)
P_GLOBAL = N_POOLS * PAIRS_PER_POOL
D_STAR_BITS = 56

# 6-window flat 64-bit lookup tables:
#   tau0, c1 : (43, 43, 42, 43, 43, 42) -> 5 * 2^43 rows
WINS_STD = (43, 43, 42, 43, 43, 42)
WINS_COMB = (43, 43, 42, 43, 43, 43)
ROWS_STD = sum(1 << w for w in WINS_STD)    # 5 * 2^43
ROWS_COMB = sum(1 << w for w in WINS_COMB)  # 11 * 2^42

ERR_LO = -21
ERR_HI = 9
BAD_RESIDUES = ERR_HI - ERR_LO     # 30
GUARD_BITS = 20
KEY_BITS = 192 - GUARD_BITS

G_GRP = 2900
B_Y = 65536
L_SEG = 1 << 20
assert L_SEG % B_Y == 0
BATCHES_PER_SEG = L_SEG // B_Y
SEGS_PER_GRP = 816_000
assert SEGS_PER_GRP % 3 == 0
M_STAGE_SEGS = SEGS_PER_GRP // 3
Y_PER_GRP = SEGS_PER_GRP * L_SEG
Y_TOT_FULL = G_GRP * Y_PER_GRP
LEAVES_PER_NODE_FULL = Y_TOT_FULL * 2 * M_X
S_MAX = N_NODES * LEAVES_PER_NODE_FULL
C_SEG_TOT = N_COH * G_GRP * SEGS_PER_GRP
L_SEG_LEAVES = K_COH * L_SEG * 2 * M_X
M_COH_LEAVES = K_COH * 2 * M_X

# Hash table (15.6875 EiB = 1004 * 2^48 buckets) & strict finite capacity caps:
K_HH = 1004
HH_BKTS = K_HH << 48
HH_SLOTS = 2 * HH_BKTS             # 1004 * 2^49 x 32B slots per node
BLK_RECS = 256
YPKT = 64
K_DIR = 1024                       # Dirichlet-stride search parameter (d_small <= floor(P/1024))
N_BKTS_TOT = N_NODES * HH_BKTS
N_SLOTS_TOT = 2 * N_BKTS_TOT
PROBE_CAP = 128
CAND_CAP = 1 << 43                 # 2^43 candidates/home (512 TiB/node)
REQ_CAP_NODE = 1 << 44             # 2^44 resolution queries/node (1 PiB/node)
T_REJ = 16

P0_BATCH = 2048
P0_CHAINS_PER_NODE = 1536 * P0_BATCH
P0_CHAIN_LEN = 1 << 20
P0_PTS_PER_NODE = P0_CHAINS_PER_NODE * P0_CHAIN_LEN
P0_CHAINS_TOT = N_NODES * P0_CHAINS_PER_NODE
P0_PTS_TOT = N_NODES * P0_PTS_PER_NODE
P0_RECV_CAP = 1 << 46                                # 16x+ mean per node (4 PiB)
P0_SID_SLACK = 1 << 20
P0_RECV_SLACK = 1 << 18
P0_TAKE = P_GLOBAL + P0_SID_SLACK
P0_SID_FILTER_WC = 1 << 70

# 3. Exact Rational Helpers (Zero Floating Point!)
def floor_frac_at_scale(x: F, scale: int) -> F:
  return F((x.numerator * scale) // x.denominator, scale)

def ceil_frac_at_scale(x: F, scale: int) -> F:
  return F((x.numerator * scale + x.denominator - 1) // x.denominator, scale)
cfs = ceil_frac_at_scale

def ceil_sqrt_frac(x: F, scale: int = 10**24) -> F:
  """Exact rational upper bound >= sqrt(x) via integer isqrt (zero floating point)."""
  assert x >= 0
  if x == 0:
    return F(0, 1)
  s2 = scale * scale
  need = (x.numerator * s2 + x.denominator - 1) // x.denominator
  k = math.isqrt(need)
  if k * k < need:
    k += 1
  out = F(k, scale)
  assert out * out >= x
  return out

def exp_neg_lower(x: F, terms: int = 41) -> F:
  """Exact rational lower bound on exp(-x) for x >= 0 via halving + odd-order alternating Taylor."""
  assert x >= 0
  if x == 0:
    return F(1, 1)
  k = 0
  a, b = x.numerator, x.denominator
  while 2 * a > b:
    b <<= 1
    k += 1
  n_odd = terms if (terms % 2 == 1) else terms + 1
  num, den = 1, 1
  for j in range(n_odd, 0, -1):
    bj = b * j
    num = den * bj - num * a
    den = den * bj
  assert num >= 0
  scale = 10**60
  q = (num * scale) // den
  d = scale
  for _ in range(k):
    q = (q * q * scale) // (d * d)
    d = scale
  return F(q, d)


def exp_neg_upper(x: F, terms: int = 40) -> F:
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
  return F(q, d)

def exp_pos_upper(x: F, terms: int = 24) -> F:
  """Exact rational upper bound on exp(x) for 0 <= x <= 1."""
  assert 0 <= x <= 1
  a, b = x.numerator, x.denominator
  num, den = terms + 3, terms + 1
  for j in range(terms, 0, -1):
    bj = b * j
    num = den * bj + num * a
    den = den * bj
  return F(num, den)

def ln_enclosure(x: F, terms: int = 44) -> Tuple[F, F]:
  """Exact rational enclosure [lo, hi] for ln(x), x > 0, using atanh series."""
  assert x > 0
  e = x.numerator.bit_length() - x.denominator.bit_length()
  m = x / (F(1 << e, 1) if e >= 0 else F(1, 1 << (-e)))
  while m >= F(4, 3):
    m /= 2
    e += 1
  while m < F(2, 3):
    m *= 2
    e -= 1

  def _ln_near_1(v: F) -> Tuple[F, F]:
    u = (v - 1) / (v + 1)
    u2 = u * u
    s = F(0, 1)
    p = u
    for j in range(terms):
      s += p / (2 * j + 1)
      p *= u2
    rem = abs(p) / ((2 * terms + 1) * (1 - u2))
    if u >= 0:
      return 2 * s, 2 * (s + rem)
    return 2 * (s - rem), 2 * s

  ln_m_lo, ln_m_hi = _ln_near_1(m)
  l1_lo, l1_hi = _ln_near_1(F(5, 4))
  l2_lo, l2_hi = _ln_near_1(F(128, 125))
  ln2_lo = 3 * l1_lo + l2_lo
  ln2_hi = 3 * l1_hi + l2_hi
  if e >= 0:
    return ln_m_lo + e * ln2_lo, ln_m_hi + e * ln2_hi
  return ln_m_lo + e * ln2_hi, ln_m_hi + e * ln2_lo

def log2_enclosure(x: F, terms: int = 40) -> Tuple[F, F]:
  """Exact rational enclosure [lo, hi] for log2(x), x > 0."""
  assert x > 0
  e = x.numerator.bit_length() - x.denominator.bit_length()
  m = x / (F(1 << e, 1) if e >= 0 else F(1, 1 << (-e)))
  while m >= 2:
    m /= 2
    e += 1
  while m < 1:
    m *= 2
    e -= 1
  if m == 1:
    return F(e, 1), F(e, 1)
  m_lo = floor_frac_at_scale(m, 10**30)
  m_hi = cfs(m, 10**30)
  lm_lo, _ = ln_enclosure(m_lo, terms)
  _, lm_hi = ln_enclosure(m_hi, terms)
  l2_lo, l2_hi = ln_enclosure(F(2, 1), terms)
  return F(e, 1) + lm_lo / l2_hi, F(e, 1) + lm_hi / l2_lo

def fmt_frac_floor(x: F, digits: int) -> str:
  scale = 10 ** digits
  v = (x.numerator * scale) // x.denominator
  s = f"{v:0{digits + 1}d}"
  return f"{s[:-digits]}.{s[-digits:]}"

def fmt_frac_ceil(x: F, digits: int) -> str:
  scale = 10 ** digits
  v = (x.numerator * scale + x.denominator - 1) // x.denominator
  s = f"{v:0{digits + 1}d}"
  return f"{s[:-digits]}.{s[-digits:]}"

# 4. Exact Static Assembly Parser & Disjoint 64-Bit Virtual Address Layout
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
  """Parse exact static hot/cold/WC instruction & LS64 counts directly from the 10 .s files."""
  asm_files = (
    "field_fwd_p256.s", "fwd_a_p256.s", "fwd_b_p256.s",
    "bwd_pos_a_p256.s", "bwd_pos_b_p256.s", "bwd_neg_a_p256.s", "bwd_neg_b_p256.s",
    "relay1_p256.s", "route_p256.s", "home_p256.s",
  )
  by_file = {fn: _parse_blocks(open(os.path.join(base_dir, fn), encoding="utf-8").read()) for fn in asm_files}
  bf = by_file["field_fwd_p256.s"]
  ba: Dict[str, List[str]] = {}
  for d in by_file.values():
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

  # 1. Core field ops (gfp_mul_p256 and gfp_sqr_p256 are 100% branchless strictly canonical [0, P)!):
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
  ypipe_tx_pkt64_wc = (
    n(bf, "ypipe_tx_pkt64_p256") + (n(bf, "L_yptx_wait") - 2)
    + n(bf, "L_yptx_send") + (YPKT // 4) * n(bf, "L_yptx_64") + n(bf, "L_yptx_done")
  )
  ypipe_tx_pkt64_ls64 = (YPKT // 4) * ls64_extra(bf, "L_yptx_64")
  ypipe_pro_epi = n(bf, "y_pipe_step_p256", "L_ypipe_done")
  ypipe_pkt64_wc = n(bf, "L_ypipe_wait") + max(
    n(bf, "L_ypipe_xfer") + (YPKT // 4) * n(bf, "L_ypipe_fwd64") + n(bf, "L_ypipe_fwd64_end"),
    1 + n(bf, "L_ypipe_xfer_nofwd") + (YPKT // 4) * n(bf, "L_ypipe_nf64") + n(bf, "L_ypipe_nf64_end"),
  )
  ypipe_pkt64_ls64 = (YPKT // 4) * max(ls64_extra(bf, "L_ypipe_fwd64"), ls64_extra(bf, "L_ypipe_nf64"))
  byd_per_y = 0
  byd_pro_epi = max(n(bf, "batch_y_driver_p256"), n(bf, "batch_y_driver_p256") - 2 + n(bf, "L_byd_bwd_neg")) + n(bf, "L_byd_done")
  assert ls64_extra(bf, "batch_y_driver_p256", "L_byd_bwd_neg", "L_byd_done") == 0

  # 2. fwd_pair_p256 (fwd_a/b_p256.s: fused B_Y, 24x unroll, hoisted x22/x30, u0 reuses t^2):
  assert P_X % 24 == 0
  fwd_pro_epi = n(ba, "fwd_pair_p256", "L_fp_mod24_ok", "L_fp_done") + (P_X // 24 + 1) * n(ba, "L_fp_mod24")
  fwd_y_ovh = n(ba, "L_fp_y_loop", "L_fp_y_next") - 2 + (P_X // 24) * 4
  fwd_pair_hot = (n(ba, "L_fp_u1") - 4) + (n(ba, "L_fp_efold_ok_1") - 4) + n(ba, "L_fp_mm_done_1")
  fwd_pair_ls64 = ls64_extra(ba, "L_fp_u1", "L_fp_efold_ok_1", "L_fp_mm_done_1")
  assert (n(ba, "L_fp_u0_fast") - 4) + (n(ba, "L_fp_efold_ok_0") - 4) + n(ba, "L_fp_mm_done_0") == fwd_pair_hot - 2
  assert ls64_extra(ba, "L_fp_u0_fast", "L_fp_efold_ok_0", "L_fp_mm_done_0") == fwd_pair_ls64
  for u in range(1, 24):
    tail_sub = 1 if u == 11 else (3 if u == 23 else 0)
    hot_u = (n(ba, f"L_fp_u{u}") - 4) + (n(ba, f"L_fp_efold_ok_{u}") - 4) + (n(ba, f"L_fp_mm_done_{u}") - tail_sub)
    assert hot_u == fwd_pair_hot, f"fwd copy {u} hot mismatch: {hot_u} vs {fwd_pair_hot}"
    assert ls64_extra(ba, f"L_fp_u{u}", f"L_fp_efold_ok_{u}", f"L_fp_mm_done_{u}") == fwd_pair_ls64
  fwd_pair_wc = fwd_pair_hot + 8

  # 3. bwd_pair[_neg]_p256 (bwd_pos/neg_a/b_p256.s): 6x unroll, emit_cfg[6..7]=(B_ptr,pq_ptr+64), hoisted p-consts!
  assert P_X % 6 == 0
  bwd_pro_epi = n(ba, "bwd_pair_p256", "L_bp_mod6_ok", "L_bp_done") + (P_X // 6 + 1) * n(ba, "L_bp_mod6")
  bwd_y_ovh = n(ba, "L_bp_y_loop", "L_bp_y_next") + (P_X // 6) * 3
  bwd_i2_fold1 = 5
  bwd_i2_cred1 = n(ba, "L_bp_i2_cred1_0")
  bwd_i2_fold2_step = n(ba, "L_bp_i2_fold2_0")
  bwd_flush_stub_wrap = n(ba, "L_flp_x1_0")
  def _bwd_copy_hot(pfx, fpfx, fmpfx, i2l, u):
    tail_sub = 1 if u == 2 else (2 if u == 5 else 0)
    return (
      (n(ba, f"{pfx}_u{u}") - 4)
      + (n(ba, f"{pfx}_bn_done_{u}") - 4)
      + (n(ba, f"{pfx}_i12_done_{u}") - 4)
      + (n(ba, f"{pfx}_tmx2_ok_{u}") - 4)
      + n(ba, f"{pfx}_i1_done_{u}") + (n(ba, f"{pfx}_{i2l}_{u}") - 5)
      + n(ba, f"{pfx}_i2_done_{u}", f"{fpfx}_ret_x1_{u}")
      + n(ba, f"{fmpfx}_ret_x1_{u}", f"{fpfx}_ret_x2_{u}", f"{fmpfx}_ret_x2_{u}") - tail_sub
    )
  def _bwd_copy_ls64(pfx, fmpfx, u):
    return ls64_extra(ba, f"{pfx}_u{u}", f"{pfx}_bn_done_{u}", f"{pfx}_i12_done_{u}", f"{pfx}_i2_done_{u}", f"{fmpfx}_ret_x1_{u}")
  bwd_pair_hot = _bwd_copy_hot("L_bp", "L_flp", "L_flm", "i2_add", 0)
  bwd_pair_ls64 = _bwd_copy_ls64("L_bp", "L_flm", 0)
  for u in range(6):
    assert _bwd_copy_hot("L_bp", "L_flp", "L_flm", "i2_add", u) == bwd_pair_hot
    assert _bwd_copy_hot("L_bpn", "L_flnp", "L_flnm", "i2_sub", u) == bwd_pair_hot
    assert _bwd_copy_ls64("L_bp", "L_flm", u) == bwd_pair_ls64
    assert _bwd_copy_ls64("L_bpn", "L_flnm", u) == bwd_pair_ls64
    assert n(ba, f"L_bp_i2_cred1_{u}") == bwd_i2_cred1 and n(ba, f"L_bpn_i2_cred1_{u}") == bwd_i2_cred1
    assert n(ba, f"L_bp_i2_fold2_{u}") == bwd_i2_fold2_step and n(ba, f"L_bpn_i2_fold2_{u}") == bwd_i2_fold2_step
    assert n(ba, f"L_flp_x1_{u}") == bwd_flush_stub_wrap and n(ba, f"L_flnp_x1_{u}") == bwd_flush_stub_wrap
  bwd_pair_wc_arith = bwd_pair_hot + 4 * 4 + bwd_i2_cred1 + bwd_i2_fold1 + bwd_i2_fold2_step
  assert n(ba, "bwd_pair_neg_p256", "L_bpn_mod6_ok", "L_bpn_done") + (P_X // 6 + 1) * n(ba, "L_bpn_mod6") == bwd_pro_epi
  assert n(ba, "L_bpn_y_loop", "L_bpn_y_next") + (P_X // 6) * 3 == bwd_y_ovh

  # 4. Route, Home (128x straight-line btx/r1, 2x64 x27-counter home, 15.6875 EiB, 2-stage L1), Gate, ZVA, Builders:
  gate_wc = n(ba, "gate_p256")
  gate_no_retry = gate_wc

  btx_256 = n(ba, "block_tx_256_p256", "L_btx_body", "L_btx_done")
  btx_256_ls64 = ls64_extra(ba, "L_btx_body")

  r1_256_hot = (
    n(ba, "relay1_block_p256", "L_r1_body", *(f"L_r1ra_{u}" for u in range(128)), *(f"L_r1rb_{u}" for u in range(128)), "L_r1_done")
  )
  r1_256_ls64 = ls64_extra(ba, "L_r1_body", *(f"L_r1rb_{u}" for u in range(127)))
  r1_flush_stub_wrap = max(
    n(ba, "L_r1fa_0", "L_r1_flA_c"),
    n(ba, "L_r1fb_0", "L_r1_flB_c"),
  )

  hb_256_hot = (
    n(ba, "home_block_p256")
    + 2 * n(
      ba, "L_hb_half",
      *(f"L_hbsB_{u}" for u in range(64)),
      *(f"L_hbnB_{u}" for u in range(64)),
      *(f"L_hbsA_{u}" for u in range(64)),
      *(f"L_hbnA_{u}" for u in range(64)),
    )
    + n(ba, "L_hb_done")
  )
  hb_256_ls64_hot = 2 * ls64_extra(
    ba, "L_hb_half",
    *(f"L_hbsB_{u}" for u in range(64)),
    *(f"L_hbnB_{u}" for u in range(64)),
    *(f"L_hbsA_{u}" for u in range(64)),
    *(f"L_hbnA_{u}" for u in range(64)),
  )
  hb_cold_enter_s1 = n(ba, "L_hboA_0") - 2
  hb_cold_full_init = (
    (n(ba, "L_hboA_0") - 1)
    + n(ba, "L_hb_full_A")
    + max(n(ba, "L_hb_ins0_A") - 5, n(ba, "L_hb_ins1_A") - 2, n(ba, "L_hb_drop_A") - 10)
    - hb_cold_enter_s1
  )
  hb_cold_step_miss = n(ba, "L_hb_adv_A", "L_hb_chk1_A")
  hb_cold_l1_s1 = max(n(ba, "L_hbpA_0", "L_hb_v0_init_A", "L_hb_c1_init_A") - 1, n(ba, "L_hb_v0_A"), n(ba, "L_hb_v1_A"))
  hb_cold_l1_s2 = max(n(ba, "L_hb_v0i_s2_A"), n(ba, "L_hb_v0_s2_A"), n(ba, "L_hb_v1_s2_A"))
  hb_cold_cand_wr = max(n(ba, "L_hb_v0i_wr_A"), n(ba, "L_hb_v0_wr_A", "L_hb_v0_ret_A"), n(ba, "L_hb_v1_wr_A", "L_hb_v1_ret_A"))
  hb_cold_cand_hit = hb_cold_l1_s1 + hb_cold_l1_s2 + hb_cold_cand_wr
  assert hb_cold_enter_s1 == 3 and hb_cold_full_init == 4 and hb_cold_step_miss == 12
  assert hb_cold_l1_s1 == 7 and hb_cold_l1_s2 == 3 and hb_cold_cand_wr == 13 and hb_cold_cand_hit == 23
  assert n(ba, "L_hboB_0") - 2 == 3 and n(ba, "L_hb_full_B") == 3 and n(ba, "L_hb_adv_B", "L_hb_chk1_B") == 12
  assert max(n(ba, "L_hbpB_0", "L_hb_v0_init_B", "L_hb_c1_init_B") - 1, n(ba, "L_hb_v0_B"), n(ba, "L_hb_v1_B")) == hb_cold_l1_s1
  hb_cold_step_ls64 = ls64_extra(ba, "L_hb_adv_A")

  zva_loop_2048 = n(ba, "L_zva_loop")
  assert zva_loop_2048 == 514
  tt_loop_32_wc = n(ba, "L_tt_loop", *(f"L_tt_ok_{u}" for u in range(32)))
  tt_loop_32_hot = tt_loop_32_wc - 32 * 4
  tt_pro_epi = n(ba, "tbld_tau0_p256", "L_tt_tail_chk", "L_tt_done")
  tt_tail_wc = n(ba, "L_tt_tail", "L_tt_tail_ok")
  tc1_loop_32 = n(ba, "L_tc1_loop")
  tcb_loop_32_wc = n(ba, "L_tcb_loop", *(f"L_tcb_ok_{u}" for u in range(32)))
  tcb_loop_32_hot = tcb_loop_32_wc - 32 * 4
  tcb_pro_epi = n(ba, "tbld_comb_p256", "L_tcb_tail_chk", "L_tcb_done")
  tcb_tail_wc = n(ba, "L_tcb_tail", "L_tcb_tail_ok")
  assert tt_loop_32_hot == 226 and tc1_loop_32 == 194 and tcb_loop_32_hot == 354

  # 5. Count-aware end-of-group partial drain kernels (0 <= k <= 128 valid records, zero stale tail!):
  dtx_pro = n(ba, "drain_tx_var_p256")
  dtx_loop = n(ba, "L_dtx_loop")
  dtx_odd = n(ba, "L_dtx_odd")
  dtx_full2 = n(ba, "L_dtx_full2")
  dtx_done = n(ba, "L_dtx_done")
  dtx_var_wc = dtx_pro + 127 * (dtx_loop + dtx_full2) + max(dtx_loop + dtx_full2, dtx_loop + dtx_odd) + dtx_done
  dtx_var_ls64 = ls64_extra(ba, "drain_tx_var_p256") + 128 * ls64_extra(ba, "L_dtx_loop", "L_dtx_full2")

  dr1_pro = n(ba, "drain_relay1_var_p256")
  dr1_iter = n(ba, "L_dr1_loop", "L_dr1_retA", "L_dr1_retB")
  dr1_done = n(ba, "L_dr1_done")
  dr1_var_wc = dr1_pro + 128 * dr1_iter + dr1_done
  dr1_fl_wrap = max(n(ba, "L_dr1_flA"), n(ba, "L_dr1_flB"))
  dr1_var_ls64 = ls64_extra(ba, "drain_relay1_var_p256") + 128 * ls64_extra(ba, "L_dr1_loop")

  dhb_pro = n(ba, "drain_home_var_p256")
  dhb_iter = n(ba, "L_dhb_loop", "L_dhb_next_B", "L_dhb_do_A", "L_dhb_next_A")
  dhb_done = n(ba, "L_dhb_done")
  dhb_var_hot_wc = dhb_pro + 128 * dhb_iter + dhb_done
  dhb_var_ls64 = ls64_extra(ba, "drain_home_var_p256") + 128 * ls64_extra(ba, "L_dhb_loop", "L_dhb_do_A")
  assert n(ba, "L_dhb_occ_A") == 5 and n(ba, "L_dhb_occ_B") == 5

  # 6. Level-ordered bounded-FIFO schedulers & distributed binary-tree quiescence barriers (exact from .s!):
  txr_wrap = n(ba, "tx_row_sched_p256") + (n(ba, "L_txr_poll") - 2) + n(ba, "L_txr_send")
  txc_wrap = n(ba, "tx_col_sched_p256") + (n(ba, "L_txc_poll") - 2) + n(ba, "L_txc_send")
  dtxc_wrap = n(ba, "drain_tx_col_sched_p256") + (n(ba, "L_dtxc_poll") - 2) + n(ba, "L_dtxc_send")
  dtxr_wrap = n(ba, "drain_tx_row_sched_p256") + (n(ba, "L_dtxr_poll") - 2) + n(ba, "L_dtxr_send")
  wfe_iter_wc = max(
    n(ba, "L_txr_poll"),
    n(ba, "L_txc_poll"),
    n(ba, "L_dtxc_poll"),
    n(ba, "L_dtxr_poll"),
    n(ba, "L_yptx_wait"),
    n(ba, "L_ypipe_wait", "L_ypipe_wfe"),
    n(ba, "L_bdt_col_poll"),
    n(ba, "L_bdt_row_poll"),
    n(ba, "L_bs_poll", "L_bs_chk_bar"),
    n(ba, "L_bs_m4"),
    n(ba, "L_br_poll", "L_br_chk_bar"),
    n(ba, "L_br_m4"),
  )
  rx_row_disp_wc = max(
    2 + n(ba, "L_txr_rx"),
    2 + n(ba, "L_txc_rx_row"),
    2 + n(ba, "L_dtxc_rx_row"),
    2 + n(ba, "L_dtxr_rx"),
    2 + n(ba, "L_yptx_rx_row"),
    2 + n(ba, "L_ypipe_rx_row"),
    2 + n(ba, "L_bdt_c_rxrow"),
    2 + max(n(ba, "L_bdt_r_rxrow"), 3 + n(ba, "L_bdt_r_rxrow_v")),
    2 + max(n(ba, "L_bs_rxrow"), 3 + n(ba, "L_bs_rxrow_v")),
    2 + max(n(ba, "L_br_rxrow"), 3 + n(ba, "L_br_rxrow_v")),
  )
  rx_col_disp_wc = max(
    4 + n(ba, "L_txc_rx_col"),
    4 + n(ba, "L_dtxc_rx_col"),
    4 + n(ba, "L_yptx_rx_col"),
    4 + n(ba, "L_ypipe_rx_col"),
    4 + max(n(ba, "L_bdt_c_rxcol"), 2 + n(ba, "L_bdt_c_rxcol_v")),
    5 + max(n(ba, "L_bs_rxcol"), 2 + n(ba, "L_bs_rxcol_v")),
    5 + max(n(ba, "L_br_rxcol"), 2 + n(ba, "L_br_rxcol_v")),
  )
  bar_drain_tx_wc = n(ba, "bar_drain_tx_p256") + (n(ba, "L_bdt_col_poll") - 2) + n(ba, "L_bdt_done") + wfe_iter_wc
  bar_send_wc = n(ba, "bar_send_p256") + (n(ba, "L_bs_poll", "L_bs_chk_bar") - 2) + n(ba, "L_bs_send") + wfe_iter_wc
  bar_recv_wc = n(ba, "bar_recv_p256") + (n(ba, "L_br_poll", "L_br_chk_bar") - 2) + n(ba, "L_br_recv") + wfe_iter_wc
  bar_tree_pass_wc = (
    n(ba, "bar_tree_pass_p256", "L_bt_up_done", "L_bt_bcast", "L_bt_done")
    + 2 * n(ba, "L_bt_up_loop")
    + 3 * bar_recv_wc
    + 3 * bar_send_wc
  )
  bar_quiesce_wc = (
    n(ba, "bar_quiesce_axis_p256")
    + max(
      n(ba, "L_bq_pass2_col"),
      n(ba, "L_bq_fin_row", "L_bq_pass2_row"),
    )
    + n(ba, "L_bq_pass2")
    + bar_drain_tx_wc
    + 2 * bar_tree_pass_wc
  )
  # Full per-node distributed quiescence + 2D global stop:
  bar_mid_grp_per_node = 3 * bar_quiesce_wc + 2 * bar_tree_pass_wc
  bar_mid_grp_ls64 = 8 * 3 * (ls64_extra(ba, "L_bs_send") + ls64_extra(ba, "L_br_recv"))
  bar_grp_per_node = 4 * bar_quiesce_wc + 2 * bar_tree_pass_wc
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
    "ypipe_tx_pkt64_wc": ypipe_tx_pkt64_wc,
    "ypipe_tx_pkt64_ls64": ypipe_tx_pkt64_ls64,
    "ypipe_pro_epi": ypipe_pro_epi,
    "ypipe_pkt64_wc": ypipe_pkt64_wc,
    "ypipe_pkt64_ls64": ypipe_pkt64_ls64,
    "byd_per_y": byd_per_y,
    "byd_pro_epi": byd_pro_epi,
    "fwd_pro_epi": fwd_pro_epi,
    "fwd_y_ovh": fwd_y_ovh,
    "fwd_pair_hot": fwd_pair_hot,
    "fwd_pair_wc": fwd_pair_wc,
    "fwd_pair_ls64": fwd_pair_ls64,
    "bwd_pro_epi": bwd_pro_epi,
    "bwd_y_ovh": bwd_y_ovh,
    "bwd_pair_hot": bwd_pair_hot,
    "bwd_pair_wc_arith": bwd_pair_wc_arith,
    "bwd_i2_cred1": bwd_i2_cred1,
    "bwd_i2_fold1": bwd_i2_fold1,
    "bwd_i2_fold2_step": bwd_i2_fold2_step,
    "bwd_pair_ls64": bwd_pair_ls64,
    "bwd_flush_stub_wrap": bwd_flush_stub_wrap,
    "gate_no_retry": gate_no_retry,
    "gate_wc": gate_wc,
    "btx_256": btx_256,
    "btx_256_ls64": btx_256_ls64,
    "r1_256_hot": r1_256_hot,
    "r1_256_ls64": r1_256_ls64,
    "r1_flush_stub_wrap": r1_flush_stub_wrap,
    "hb_256_hot": hb_256_hot,
    "hb_256_ls64_hot": hb_256_ls64_hot,
    "hb_cold_enter_s1": hb_cold_enter_s1,
    "hb_cold_full_init": hb_cold_full_init,
    "hb_cold_step_miss": hb_cold_step_miss,
    "hb_cold_l1_s1": hb_cold_l1_s1,
    "hb_cold_l1_s2": hb_cold_l1_s2,
    "hb_cold_cand_wr": hb_cold_cand_wr,
    "hb_cold_cand_hit": hb_cold_cand_hit,
    "hb_cold_step_ls64": hb_cold_step_ls64,
    "zva_loop_2048": zva_loop_2048,
    "tt_loop_32_hot": tt_loop_32_hot,
    "tt_pro_epi": tt_pro_epi,
    "tt_tail_wc": tt_tail_wc,
    "tc1_loop_32": tc1_loop_32,
    "tcb_loop_32_hot": tcb_loop_32_hot,
    "tcb_pro_epi": tcb_pro_epi,
    "tcb_tail_wc": tcb_tail_wc,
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
  """Explicit disjoint 64-bit flat virtual address layout inside [0, 2^64) per node."""
  tbl_bytes = (P_X * ROWS_STD + M_X * ROWS_STD + M_X * ROWS_COMB) * 64
  seed_segs_per_node = G_GRP * SEGS_PER_GRP
  regions = [
    ("HH_TABLE",     0x0000_0000_0000_0000, HH_BKTS * 64),             # 15.6875 EiB (1004 * 2^54 B)
    ("TABLES",       0xFB00_0000_0000_0000, tbl_bytes),                # 0.3047 EiB (P_X=24)
    ("HOP1_STAGE",   0xFFE0_0000_0000_0000, SIDE * 16384),             # 1 PiB (16 KiB stride, 256-rec)
    ("HOP2_STAGE",   0xFFE4_0000_0000_0000, SIDE * 16384),             # 1 PiB (16 KiB stride, 256-rec)
    ("PHASE0_BUF",   0xFFE8_0000_0000_0000, P0_RECV_CAP * 64),         # 4 PiB (64B/rec)
    ("SEED_ARCHIVE", 0xFFF8_0000_0000_0000, seed_segs_per_node * 128), # ~282 GiB
    ("HOP1_PTRS",    0xFFF8_0080_0000_0000, SIDE * 8),                 # 512 GiB
    ("HOP2_PTRS",    0xFFF8_0100_0000_0000, SIDE * 8),                 # 512 GiB
    ("SCRATCH_CODE", 0xFFF9_0000_0000_0000, 1 << 28),                  # 256 MiB (incl. NodeCtx, stacks, code)
    ("PORT_MMIO",    0xFFF9_1000_0000_0000, 0x1000),                   # 4 KiB 5-port MMIO register window
    ("HW_FIFOS",     0xFFF9_1000_0000_1000, 98_816),                   # 96.5 KiB 1-pkt FIFOs (129L COL/ROW, 512L YPIPE)
    ("CAND_BUF",     0xFFFA_0000_0000_0000, CAND_CAP * 64),            # 512 TiB (2^43 x 64B)
    ("REQ_BUF",      0xFFFC_0000_0000_0000, REQ_CAP_NODE * 64),        # 1 PiB (2^44 x 64B)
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
  node_l2_lo, node_l2_hi = log2_enclosure(F(per_node_bytes, 1))
  clus_l2_lo, clus_l2_hi = log2_enclosure(F(cluster_bytes, 1))
  return {
    "regions": [(nm, hex(st), sz) for nm, st, sz in regions],
    "per_node_bytes": per_node_bytes,
    "per_node_log2_hi": node_l2_hi,
    "cluster_bytes": cluster_bytes,
    "cluster_log2_lo": clus_l2_lo,
    "cluster_log2_hi": clus_l2_hi,
    "fits_in_64bit": True,
  }

# 5. Complete Exact Rational Certificate (Zero Heuristics, Zero Weil, |E_good|-8)
def compute_certificate(base_dir: str) -> Dict[str, object]:
  cnt = parse_kernel_counts(base_dir)
  lay = fixed_layout()
  assert Y_TOT_FULL < (1 << 52), "u_tot must fit in 52 bits"
  assert G_GRP * SEGS_PER_GRP < (1 << 32), "seg_idx must fit strictly in 32 bits (w2[11:0] + w3[19:0])"

  B_p0 = (P + (1 << D_STAR_BITS) - 1) // (1 << D_STAR_BITS)
  q_p0_lb = F(1, B_p0) - F(2, R * B_p0) - F(2, R)
  p0_cross_pairs = (P0_CHAINS_TOT * (P0_CHAINS_TOT - 1) // 2) * P0_CHAIN_LEN * P0_CHAIN_LEN
  mu_p0_lb = F(p0_cross_pairs, 1) * q_p0_lb
  q_p0_max = F(2 * (1 << D_STAR_BITS), R)
  mu_p0_ub = F(p0_cross_pairs, 1) * q_p0_max
  r_pair_adj = F(R, R - 1)
  var_p0_3ch = F(P0_CHAINS_TOT * (P0_CHAIN_LEN ** 2) * (P0_PTS_TOT ** 2), 1) * (q_p0_max ** 2)
  var_p0_2ch = F((P0_CHAINS_TOT ** 2) * (P0_CHAIN_LEN ** 4), 2) * r_pair_adj * (q_p0_max ** 2)
  var_p0_ub = mu_p0_ub + var_p0_3ch + var_p0_2ch
  delta_p0_reuse = var_p0_3ch + 2 * var_p0_2ch
  p0_target = P0_TAKE + P0_RECV_SLACK + 2
  assert mu_p0_lb > p0_target, f"mu_p0_lb={float(mu_p0_lb)} <= target={p0_target}"
  delta_p0_count = var_p0_ub / ((mu_p0_lb - p0_target) ** 2)
  q_p0_node_ub = F(2 * (1 << (256 - 72)), R)
  p0_node_mean = F(P0_PTS_TOT, 1) * q_p0_node_ub
  p0_node_var = p0_node_mean + F(P0_CHAINS_TOT * (P0_CHAIN_LEN ** 2), 1) * r_pair_adj * (q_p0_node_ub ** 2)
  E_p0_ovf = mu_p0_ub * (p0_node_var / ((F(P0_RECV_CAP - 2 * P0_CHAIN_LEN, 1) - p0_node_mean) ** 2))
  delta_p0_recv_loss = E_p0_ovf / F(P0_RECV_SLACK, 1)

  # Unconditional pre-selection Sidon-filter bound over all 8 (m, k) topologies (proof.md Sec 2.3 Lemma 1(5)):
  E_bad_C = F(P0_PTS_TOT ** 4, 1) * q_p0_max / F(R, 1)
  E_bad_C_shared = F(64 * (P0_PTS_TOT ** 6), 1) * q_p0_max / F(R * R, 1)
  E_bad_C2 = E_bad_C + E_bad_C * E_bad_C + E_bad_C_shared
  p_sid_C = E_bad_C2 / F((1 << 18) ** 2, 1)
  E_bad_other = (
    F(16, 1) * (mu_p0_ub ** 4) / F(R, 1)
    + F(16, 1) * (mu_p0_ub ** 3) / F(R, 1)
    + F(64, 1) * (mu_p0_ub ** 3) / F(R, 1)
    + F(64, 1) * (mu_p0_ub ** 2) / F(R, 1)
    + F(20, 1) * (mu_p0_ub ** 2) / F(R, 1)
    + F(4 * P0_PTS_TOT * P0_PTS_TOT, R)
    + F(2, 1) * mu_p0_ub / F(R, 1)
  )
  p_sid_other = E_bad_other / F(1 << 17, 1)
  delta_p0_sidon = p_sid_C + p_sid_other

  delta_p0_bin3 = (
    F(P0_PTS_TOT * (P0_PTS_TOT - 1) * (P0_PTS_TOT - 2), 6) * (q_p0_max ** 2)
    + F(P0_CHAINS_TOT * P0_CHAIN_LEN * (P0_CHAIN_LEN - 1) * P0_PTS_TOT, 2) * r_pair_adj * (q_p0_max ** 2)
    + F(P0_CHAINS_TOT * P0_CHAIN_LEN * (P0_CHAIN_LEN - 1), 2) * q_p0_max
  )
  p_rej_r_once = F(R256 - R + 1, R256)
  p_rej_p_once = F(EPS + 1, R256)
  delta_p0_rej = F(3 * P0_CHAINS_TOT, 1) * (p_rej_r_once ** T_REJ)
  delta_phase0 = delta_p0_count + delta_p0_reuse + delta_p0_recv_loss + delta_p0_bin3 + delta_p0_sidon + delta_p0_rej

  # 5B. Good-Point Set E_good, Expanded-Cell Preimages (Lemma 4A), 2-Wise Hash f(x)
  width_192_ub = (P + (1 << 192) - 1) // (1 << 192)
  E_bad_ub = 2 * BAD_RESIDUES * (1 << KEY_BITS) * width_192_ub + 1
  E_good_lb = R - E_bad_ub
  eta_guard = F(E_bad_ub, R)
  E_good_cond_lb = E_good_lb - 8

  w_174_exp = (((1 << GUARD_BITS) + BAD_RESIDUES) * P + (1 << 192) - 1) // (1 << 192) + 2
  w_164_exp = (((1 << 28) + BAD_RESIDUES) * P + (1 << 192) - 1) // (1 << 192) + 2
  w_136_exp = (1 << 28) * w_164_exp
  w_node_exp = (1 << 92) * w_164_exp

  def v_count_L_bkts(L: int) -> int:
    return (1 << 28) * ((L * 65536 + K_HH - 1) // K_HH) * w_164_exp

  w_1bkt_v_ub = v_count_L_bkts(1)
  q_key174_f_approx = F(2 * w_174_exp, P - 1)
  q_key174_det = F(2 * w_174_exp, R)
  q_node_cond_det = F(2 * w_node_exp, E_good_cond_lb)
  bkt_mass_pass_cond = F(N_BKTS_TOT * 2 * w_1bkt_v_ub, E_good_cond_lb)
  bkt_mass_pass_uncond = F(N_BKTS_TOT * 2 * w_1bkt_v_ub, R)

  eps_hash = F(1, 1 << 20)

  def q_L_eff(L: int) -> F:
    return (F(1, 1) + eps_hash) * F(v_count_L_bkts(L), P)

  def p_heavy_fixed_b(L: int) -> F:
    mu_S = F((R - 1) * v_count_L_bkts(L), P)
    return F(2, 1) / (eps_hash * eps_hash * mu_S)

  # Cross-pool collision rate & Chen-Stein survival upper bound:
  p_pair_lb = F(2 * E_good_cond_lb, R * R) * F(R - 3, R - 1)
  p_pair_ub = F(2, R)
  cross_pool_coh_pairs = (N_POOLS * (N_POOLS - 1) // 2) * COHS_PER_POOL * COHS_PER_POOL
  same_pool_coh_pairs = N_POOLS * (COHS_PER_POOL * (COHS_PER_POOL - 1) // 2)
  L_coh_y = SEGS_PER_GRP * L_SEG
  Gamma_unit = (
    cross_pool_coh_pairs * M_COH_LEAVES * M_COH_LEAVES
    + same_pool_coh_pairs * (M_COH_LEAVES * (M_COH_LEAVES - 2) // 2)
  ) * L_coh_y * L_coh_y
  r_adj = F(R * R, (R - 1) * (R - 1))

  ps: List[F] = [F(1, 1)]
  for g in range(1, G_GRP + 1):
    Gamma_g = Gamma_unit * g * g
    S_g = (S_MAX * g) // G_GRP
    mu_g_lb = F(Gamma_g, 1) * p_pair_lb
    b1_g = F(4 * Gamma_g * S_g * L_SEG_LEAVES, 1) * (p_pair_ub ** 2)
    b2_1seg_g = F(4 * Gamma_g * S_g * L_SEG_LEAVES, 1) * (p_pair_ub ** 2)
    b2_2seg_g = F(2 * Gamma_g * L_SEG_LEAVES * L_SEG_LEAVES, 1) * (p_pair_ub ** 2) * r_adj
    cs_g = cfs(
      exp_neg_upper(floor_frac_at_scale(mu_g_lb, 10**24), 28) + b1_g + b2_1seg_g + b2_2seg_g,
      10**24,
    )
    ps.append(min(F(1, 1), cs_g))
  for g in range(1, G_GRP + 1):
    assert ps[g] <= ps[g - 1]

  p_no_coll_full = ps[G_GRP]
  Gamma_tot = Gamma_unit * G_GRP * G_GRP
  mu_g_full_lb = F(Gamma_tot, 1) * p_pair_lb
  mu_ub = F(Gamma_tot, 1) * p_pair_ub

  # Lemma 6: Exact 3-Stage Independent-Bernoulli Zero-Mid-Run-Drain Flush Bound (proof.md Sec 5.3):
  w_d0_in = (((1 << 156) - BAD_RESIDUES) * P) // (1 << 192) - 2
  w_d0_ub = (((1 << 156) + BAD_RESIDUES) * P + (1 << 192) - 1) // (1 << 192) + 2
  w_164_in = (((1 << 28) - BAD_RESIDUES) * P) // (1 << 192) - 2
  w_d01_in = (1 << 92) * w_164_in
  w_d01_ub = w_node_exp
  assert w_d0_in > 0 and w_d01_in > 0

  pass_d0 = F(SIDE * 2 * w_d0_ub, R)
  pass_d01 = F(N_NODES * 2 * w_d01_ub, R)
  eps_fl = F(1, 1 << 20)
  mu_f_d0_in = F((R - 1) * w_d0_in, P)
  mu_f_d0_ub = F((R - 1) * w_d0_ub, P)
  mu_f_d01_in = F((R - 1) * w_d01_in, P)
  mu_f_d01_ub = F((R - 1) * w_d01_ub, P)
  p_bad_f_d0 = F(2, 1) / (eps_fl * eps_fl * mu_f_d0_in) + F(2, 1) / (eps_fl * eps_fl * mu_f_d0_ub)
  p_bad_f_d01 = F(2, 1) / (eps_fl * eps_fl * mu_f_d01_in) + F(2, 1) / (eps_fl * eps_fl * mu_f_d01_ub)

  q_d0_in = (F(1, 1) - eps_fl) * F((R - 1) * w_d0_in, P * R)
  q_d0_ub = (F(1, 1) + eps_fl) * F((R - 1) * w_d0_ub, P * R)
  q_d01_in = (F(1, 1) - eps_fl) * F((R - 1) * w_d01_in, P * R)
  q_d01_ub = (F(1, 1) + eps_fl) * F((R - 1) * w_d01_ub, P * R)

  n_sib_pairs = (2 * M_X) * (2 * M_X - 1) // 2
  r_d0_in = F(w_d0_in, P)
  r_d01_in = F(w_d01_in, P)
  E_B_d0 = F(n_sib_pairs, 1) * (r_d0_in * r_d0_in + F(2, R) * r_d0_in)
  E_B_d01 = F(n_sib_pairs, 1) * (r_d01_in * r_d01_in + F(2, R) * r_d01_in)
  theta_d0 = F(1, 10) * F(2 * M_X, 1) * q_d0_in
  alpha_bad_rows = F(1, 10)
  theta_d01 = F(1, 1000) * F(2 * M_X, 1) * q_d01_in
  p_sib_d0_1node = E_B_d0 / theta_d0
  p_sib_d0_col = p_sib_d0_1node / alpha_bad_rows
  p_sib_d01_col = E_B_d01 / theta_d01

  L_SEG_NODE = L_SEG * 2 * M_X
  p_zero_seg_node = F(L_SEG * (2 * M_X + 1), R)
  p_1_seg_lb = (
    F(9, 10) * F(L_SEG_NODE, 1) * q_d0_in
    - F(L_SEG_NODE * L_SEG_NODE, 2) * F(R, R - 1) * (q_d0_ub * q_d0_ub)
    - p_zero_seg_node
  )
  assert p_1_seg_lb > 0
  mu_fl_1 = floor_frac_at_scale(F(M_STAGE_SEGS, 1) * p_1_seg_lb, 10**12)
  fl_thr = BLK_RECS - 1
  assert mu_fl_1 > fl_thr, f"mu_fl_1={float(mu_fl_1)} <= {fl_thr}"
  p_chern_1 = cfs(
    ((mu_fl_1 / F(fl_thr, 1)) ** fl_thr) * exp_neg_upper(mu_fl_1 - F(fl_thr, 1), 40),
    10**24,
  )

  n_good_rows = ((SIDE - 1) * (alpha_bad_rows.denominator - alpha_bad_rows.numerator)) // alpha_bad_rows.denominator
  p_2_seg_base = (
    F(L_SEG_NODE, 1) * q_d01_in
    - F(L_SEG_NODE * L_SEG_NODE, 2) * F(R, R - 1) * (q_d01_ub * q_d01_ub)
    - p_zero_seg_node
  )
  p_2_row_quad = F((M_STAGE_SEGS * L_SEG_NODE) ** 2, 2) * (q_d01_ub * q_d01_ub)
  sum_pA_lb = (
    F(n_good_rows, 1) * (F(M_STAGE_SEGS, 1) * p_2_seg_base - p_2_row_quad)
    - F(SIDE - 1, 1) * F(M_STAGE_SEGS * L_SEG, 1) * theta_d01
  )
  mu_fl_2 = floor_frac_at_scale((F(1, 1) - p_chern_1) * sum_pA_lb, 10**12)
  assert mu_fl_2 > fl_thr, f"mu_fl_2={float(mu_fl_2)} <= {fl_thr}"
  p_chern_2 = cfs(
    ((mu_fl_2 / F(fl_thr, 1)) ** fl_thr) * exp_neg_upper(mu_fl_2 - F(fl_thr, 1), 40),
    10**24,
  )

  delta_flush_1leaf = cfs(
    pass_d0 * (p_bad_f_d0 + p_sib_d0_1node + p_chern_1)
    + pass_d01 * (p_bad_f_d0 + p_bad_f_d01 + p_sib_d0_col + p_sib_d01_col + p_chern_2),
    10**24,
  )

  #   g in {0, 1}: ps_eff[g] = 1 (flush_prob = 0)
  ps_lag: List[F] = [F(1, 1), F(1, 1)]
  flush_prob: List[F] = [F(0, 1), F(0, 1)]
  ps_eff: List[F] = [F(1, 1), F(1, 1)]
  for g in range(2, G_GRP):
    mu_ub_gm1 = F(Gamma_unit * (g - 1) * (g - 1), 1) * p_pair_ub
    fl_g = cfs(F(2, 1) * mu_ub_gm1 * delta_flush_1leaf, 10**24)
    ps_lag.append(ps[g - 1])
    flush_prob.append(fl_g)
    ps_eff.append(min(F(1, 1), ps[g - 1] + fl_g))

  sum_ps = sum(ps_eff)
  sum_ps_mid = sum(ps_eff[:-1])
  E_factor = sum_ps / F(G_GRP, 1)
  E_inc_open = F(S_MAX, 2) * E_factor

  # 5C. Theorem 0: Fixed-Pair Capacity & Linear Probing Bounds (proof.md Sec 5.2)
  load_slot_asymp = F(S_MAX, 2) * q_L_eff(1 << 20) / F(1 << 20, 1)
  assert load_slot_asymp < F(1, 2), f"load_slot_asymp={float(load_slot_asymp)}"

  delta_probe_fixed = F(0, 1)
  L_cur = PROBE_CAP
  n_probe_scales = 0
  while L_cur <= HH_BKTS:
    if L_cur < 512:
      L_hi = min(512, L_cur + 3)
    else:
      L_hi = min(HH_BKTS, (5 * L_cur) // 4)
    n_probe_scales += 1
    q_hi = q_L_eff(L_hi)
    v_hi_ratio = F(v_count_L_bkts(L_hi), P)
    mu_hi = F(S_MAX, 1) * q_hi
    p_hvy = p_heavy_fixed_b(L_hi)

    use_det_c12 = (2 * L_cur - 2 > 4 * L_SEG_LEAVES + mu_hi)
    if use_det_c12:
      k_need = 2 * L_cur - 2 - 2 * L_SEG_LEAVES
      p_win_extra = F(0, 1)
    else:
      k_need = 2 * L_cur - 2
      # + 2-wise uniform other steps of (c1, c2):
      p_win_extra = (
        F(2 * (M_COH_LEAVES - 1), 1)
        * (F(v_count_L_bkts(L_hi), P - 1) + F(2, E_good_cond_lb))
        + F(2 * L_SEG_LEAVES, 1) * F(2 * v_count_L_bkts(L_hi), R) * r_adj
      )
    assert mu_hi < k_need, f"mu_hi={float(mu_hi)} >= k_need={k_need} at L={L_cur}"

    # Exact E_{f,c}[X_c(b)*(X_c(b)-1)] over ALL pairs of distinct leaves in segment c (NO Lemma 3 needed!):
    pair_prob_seg = F(2, R - 1) * v_hi_ratio + v_hi_ratio * v_hi_ratio
    sum_seg_pairs = F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * pair_prob_seg

    # Bound 1 (Fixed-b Two-Step Bernoulli Chernoff):
    rho = cfs(mu_hi / F(k_need, 1), 10**12)
    assert rho < 1
    alpha_ub = cfs(rho * exp_pos_upper(F(1, 1) - rho, 18), 10**9)
    assert alpha_ub < 1
    exp_pow = min(k_need, 1024)
    p_bern = F(1, 1)
    base_p = alpha_ub
    rem_e = exp_pow
    while rem_e > 0:
      if rem_e & 1:
        p_bern = cfs(p_bern * base_p, 10**30)
      rem_e >>= 1
      if rem_e > 0:
        base_p = cfs(base_p * base_p, 10**30)
    b_chern_fixed_b = p_hvy + sum_seg_pairs + p_bern

    # Bound 2 (Fixed-b Elementary Chebyshev on N_{-e}(I_{L_hi, b})):
    gap = F(k_need, 1) - mu_hi
    b_cheb_fixed_b = p_hvy + (mu_hi + 2 * sum_seg_pairs) / (gap * gap)

    scale_bound = p_win_extra + bkt_mass_pass_cond * min(b_chern_fixed_b, b_cheb_fixed_b)
    delta_probe_fixed += cfs(scale_bound, 10**24)
    if L_hi == HH_BKTS:
      break
    L_cur = L_hi + 1

  E_cand_h_fixed = (
    F(S_MAX * S_MAX, 2) * q_key174_det * r_adj * q_node_cond_det
    + F(S_MAX * M_COH_LEAVES, 2) * q_node_cond_det * (q_key174_f_approx + F(2, R))
    + F(2 * L_SEG_LEAVES * S_MAX, 1) * q_key174_det
    + F(L_SEG_LEAVES * L_SEG_LEAVES, 1) * q_key174_det * r_adj
    + F(M_COH_LEAVES * M_COH_LEAVES, 1) * (q_key174_f_approx + F(2, R))
  )
  delta_cand_fixed = E_cand_h_fixed / F(CAND_CAP - 1, 1)

  E_req_node_fixed = (
    F(LEAVES_PER_NODE_FULL * S_MAX, 1) * q_key174_det
    + F(LEAVES_PER_NODE_FULL * LEAVES_PER_NODE_FULL, 1) * q_key174_det * r_adj
    + F(LEAVES_PER_NODE_FULL * M_COH_LEAVES, 1) * (q_key174_f_approx + F(2, R))
  )
  delta_req_fixed = F(2, 1) * E_req_node_fixed / F(REQ_CAP_NODE - 1, 1)

  # Unconditional bound that any other step u' != u in either endpoint's 8,192-step block (7-bit u_hi = u_step >> 13) shares key_172(Z*):
  delta_res_blk_coll = F(2 * 8192, 1) * q_key174_det * r_adj
  # Selection-bias-free Theorem 0 weighted union bound over ALL Gamma_tot cross-pool pairs:
  delta_cap_fixed = delta_probe_fixed + delta_cand_fixed + delta_req_fixed + delta_res_blk_coll
  delta_cap_tot = mu_ub * delta_cap_fixed

  n_batches_tot = N_NODES * (Y_TOT_FULL // B_Y)
  delta_rej_main = (
    F(2, 1) * (p_rej_p_once ** T_REJ)
    + F(3 * C_SEG_TOT, 1) * (p_rej_r_once ** T_REJ)
    + F(n_batches_tot, 1) * (p_rej_p_once ** T_REJ)
  )

  delta_zero_batch = F(2 * S_MAX, R)

  delta_fail_det = cfs(delta_phase0 + delta_cap_tot + delta_rej_main + delta_zero_batch, 10**24)
  delta_tot = p_no_coll_full + delta_fail_det
  lo_run = F(1, 1) - delta_tot
  assert lo_run > F(999, 1000), f"lo_run too low: {float(lo_run)}"

  R128 = 1 << 128
  need_num = SUCCESS_TARGET.numerator * R128 * lo_run.denominator
  need_den = SUCCESS_TARGET.denominator * lo_run.numerator
  K_gate = (need_num + need_den - 1) // need_den
  p_gate = F(K_gate, R128)
  assert p_gate * lo_run >= SUCCESS_TARGET
  assert F(K_gate - 1, R128) * lo_run < SUCCESS_TARGET

  # 5D. Exact Expected-Work Cost Ledger (proof.md Sec 3.4 & Sec 6)
  p_efold = F(24 * EPS, R)
  p_thm1_lazy = F(1, 2) + F(16 * EPS, R)
  # Factor 4: I12'' = sigma1'/((t-x1)(t-x2)) -> <= 2 quadratic roots t in F_p x <= 2 curve points (t, +/-y) per residue!
  p_i2_cred1 = F(4 * (1 << (256 - (64 - D_STAR_BITS))) + 4 * EPS, R)
  p_i2_f1 = F(1, 2) + F(16 * EPS, R)
  p_i2_f2 = F(16 * EPS, R)

  fwd_pair_exp = F(cnt["fwd_pair_hot"], 1) + 4 * p_efold + 4 * p_thm1_lazy
  bwd_pair_exp = (
    F(cnt["bwd_pair_hot"], 1)
    + 4 * p_thm1_lazy
    + 4 * p_thm1_lazy
    + F(2, 1)
    + 4 * p_thm1_lazy
    + cnt["bwd_i2_cred1"] * p_i2_cred1              # rare c_red=1 branch-out (5 insns, <= (4*2^248+4*EPS)/R)
    + cnt["bwd_i2_fold1"] * p_i2_f1                 # i_2 1st fold (5 insns, exact Theorem 1 sigma_1 symmetry)
    + cnt["bwd_i2_fold2_step"] * p_i2_f2            # i_2 2nd fold (5 insns, only on EPS lazy overlap)
  )
  inst_fwd_per_inc = (fwd_pair_exp * P_X + cnt["fwd_y_ovh"] + F(cnt["fwd_pro_epi"], B_Y)) / M_X
  inst_bwd_per_inc = (bwd_pair_exp * P_X + cnt["bwd_y_ovh"] + F(cnt["bwd_pro_epi"], B_Y)) / M_X

  rcb_dbl_wc = 3 * cnt["gfp_sqr_wc"] + 10 * cnt["gfp_mul_wc"] + 28 * cnt["gfp_sub_wc"] + 167
  rcb_add_wc = 14 * cnt["gfp_mul_wc"] + 35 * cnt["gfp_sub_wc"] + 160
  assert rcb_dbl_wc == 1_996 and rcb_add_wc == 2_288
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
    F((BATCHES_PER_SEG - 1) * cnt["ychain_batch_wc"], L_SEG)
    + F(cnt["yprep_wc"], 1)
    + F(cnt["ypipe_tx_pkt64_wc"] + cnt["wfe_iter_wc"], YPKT)
    + F(seg_init_wc, L_SEG)
  )
  per_Y_per_inc = (
    F(cnt["gfp_inv_wc"] + cnt["byd_pro_epi"] + 64, B_Y * M_X)
    + F(
      F(cnt["ypipe_pkt64_wc"] + 2 * cnt["wfe_iter_wc"], YPKT) + F(cnt["ypipe_pro_epi"], B_Y),
      M_X,
    )
    + leader_per_Y / (K_COH * M_X)
  )
  inst_leaf_hot = inst_fwd_per_inc + inst_bwd_per_inc + per_Y_per_inc

  # Packet-Event Charging Theorem (proof.md Sec 2.5): every TX/RX transition charges <= wfe_iter_wc (10 insns)
  r1_fl_wc = max(cnt["r1_flush_stub_wrap"], cnt["dr1_fl_wrap"])
  hop1_sched_per_blk = cnt["txc_wrap"] + cnt["rx_col_disp_wc"] + 2 * cnt["wfe_iter_wc"]
  hop2_sched_per_blk = cnt["txr_wrap"] + cnt["rx_row_disp_wc"] + 2 * cnt["wfe_iter_wc"]
  xport_hot_per_rec = (
    F(cnt["bwd_flush_stub_wrap"] + cnt["btx_256"] + hop1_sched_per_blk, BLK_RECS)
    + F(cnt["r1_256_hot"], BLK_RECS)
    + F(r1_fl_wc + cnt["btx_256"] + hop2_sched_per_blk, BLK_RECS)
    + F(cnt["hb_256_hot"], BLK_RECS)
  )

  C_PROBE_MAX = cnt["hb_cold_enter_s1"] + cnt["hb_cold_full_init"] + PROBE_CAP * cnt["hb_cold_step_miss"]
  L_WIN_OWN = 2 * L_SEG_LEAVES + PROBE_CAP
  w_own_prox_v = v_count_L_bkts(L_WIN_OWN + PROBE_CAP)
  p_own_prox = (
    F(M_COH_LEAVES - 1, 1) * (F(2 * w_own_prox_v, P - 1) + F(2, R))
    + F(L_SEG_LEAVES, 1) * F(2 * w_own_prox_v, R) * r_adj
    + F(2 * L_SEG * M_X, R)
  )
  p_own_run_uncond = F(0, 1)
  L_wcur = L_WIN_OWN
  while L_wcur <= HH_BKTS:
    L_whi = min(HH_BKTS, (5 * L_wcur) // 4)
    q_whi = q_L_eff(L_whi)
    v_whi = F(v_count_L_bkts(L_whi), P)
    mu_whi = F(S_MAX, 1) * q_whi
    k_wneed = 2 * L_wcur - L_SEG_LEAVES
    assert mu_whi < k_wneed
    gap_w = F(k_wneed, 1) - mu_whi
    pair_w = F(2, R - 1) * v_whi + v_whi * v_whi
    sum_pairs_w = F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * pair_w
    p_w_cheb = p_heavy_fixed_b(L_whi) + (mu_whi + 2 * sum_pairs_w) / (gap_w * gap_w)
    p_own_run_uncond += cfs(bkt_mass_pass_uncond * p_w_cheb, 10**24)
    if L_whi == HH_BKTS:
      break
    L_wcur = L_whi + 1

  p_heavy_and_dpair_uncond = F(PROBE_CAP + 1, 1) * delta_probe_fixed + F(S_MAX, R)
  for L in range(1, PROBE_CAP + 1):
    v_r = F(v_count_L_bkts(L), P)
    p_h_L = bkt_mass_pass_uncond * p_heavy_fixed_b(L)
    p_oth2_L = bkt_mass_pass_uncond * F(C_SEG_TOT * L_SEG_LEAVES * (L_SEG_LEAVES - 1), 2) * (
      F(2, R - 1) * v_r + v_r * v_r
    )
    p_heavy_and_dpair_uncond += (L + 1) * (p_h_L + p_oth2_L)
  p_heavy_and_dpair_uncond = cfs(p_heavy_and_dpair_uncond, 10**24)

  w_1bkt_es_num = 2 * w_1bkt_v_ub + 2 * B_Y * M_X
  Delta_ES = F(2 * PROBE_CAP * L_SEG_LEAVES * C_PROBE_MAX * w_1bkt_es_num, R)
  Delta_ES_steps = F(2 * PROBE_CAP * L_SEG_LEAVES * PROBE_CAP * w_1bkt_es_num, R)

  fact2 = [1] * (PROBE_CAP + 1)
  fact2p1 = [1] * (PROBE_CAP + 1)
  f_cur = 1
  for L in range(1, PROBE_CAP + 1):
    f_cur *= (2 * L - 1) * (2 * L)
    fact2[L] = f_cur
    fact2p1[L] = f_cur * (2 * L + 1)

  q1_eff = q_L_eff(1)
  L_EXACT = 15
  # Exact 1-line tail dominance for HH_BKTS = K_HH << 48:
  # For all L >= L_EXACT + 1: ceil(65536*L/K_HH)/L <= (65536*L + K_HH - 1)/(K_HH*L) <= (65536*(L_EXACT+1) + K_HH - 1)/(K_HH*(L_EXACT+1))!
  q_tail_per_bkt = (
    (F(1, 1) + eps_hash)
    * F((1 << 28) * (65536 * (L_EXACT + 1) + K_HH - 1) * w_164_exp, K_HH * (L_EXACT + 1) * P)
  )
  cold_probe_sum_insns = F(0, 1)
  cold_probe_sum_steps = F(0, 1)
  es_total_slack_insns = F(0, 1)
  es_total_slack_steps = F(0, 1)
  C_SEG_GRP = N_COH * SEGS_PER_GRP
  L_GRP_LEAVES = S_MAX // G_GRP
  L_BIN = 6
  fact_small = [1] * (2 * L_BIN + 2)
  for _j in range(1, len(fact_small)):
    fact_small[_j] = fact_small[_j - 1] * _j

  def binom_tail_ub(n_seg: int, mu_bar: F, m: int, e_lo: F) -> F:
    """Exact pure-Fraction upper bound on Pr[Bin(n_seg, mu_bar/n_seg) >= m] (proof.md Sec 5.4).
    Uses (1-p)^(n-j) >= (1-p)^n >= exp(-mu*(1+p)) >= e_lo and binom(n,j)p^j >= (mu^j/j!)*(1-j(j-1)/(2n)).
    """
    s_lo = F(0, 1)
    mu_pow = F(1, 1)
    for j in range(m):
      corr = F(2 * n_seg - j * (j - 1), 2 * n_seg)
      assert corr > 0
      s_lo += (mu_pow / F(fact_small[j], 1)) * corr
      mu_pow *= mu_bar
    return max(F(0, 1), min(F(1, 1), F(1, 1) - e_lo * s_lo))

  PROBE_BLK = 1
  for b0 in range(0, G_GRP, PROBE_BLK):
    b1 = min(G_GRP - 1, b0 + PROBE_BLK - 1)
    blk_len = b1 - b0 + 1
    S_g_end = (S_MAX * (b1 + 1)) // G_GRP
    C_g = (b1 + 1) * C_SEG_GRP
    u1_g = cfs(F(S_g_end, 2) * q1_eff, 10**12)
    u_tail = cfs(F(S_g_end, 2) * q_tail_per_bkt, 10**12)
    a_tail = cfs(u_tail * exp_pos_upper(F(1, 1) - u_tail, 18), 10**12)
    assert a_tail < 1
    a2_t = a_tail * a_tail

    p_s0_ovf_g = F(0, 1)
    e_extra_bkts_g = F(0, 1)
    p_full1_g = F(0, 1)
    p_s0_primary_g = min(F(1, 1), 2 * u1_g)
    for L in range(1, L_EXACT + 1):
      u_L = cfs(F(S_g_end, 2) * q_L_eff(L) / L, 10**12)
      a_L = cfs(u_L * exp_pos_upper(F(1, 1) - u_L, 18), 10**12)
      a_L_pow = cfs(a_L ** (2 * L), 10**18)
      mu_L = 2 * L * u_L
      b_comb = cfs((mu_L ** (2 * L)) / fact2[L], 10**18)
      b_comb_ovf = cfs((mu_L ** (2 * L + 1)) / fact2p1[L], 10**18)
      a_ovf_pow = cfs(a_L_pow * a_L, 10**18)
      if L <= L_BIN:
        p_bar = mu_L / F(C_g, 1)
        assert p_bar <= F(1, 2)
        x_lo = cfs(mu_L * (F(1, 1) + p_bar), 10**18)
        e_lo = floor_frac_at_scale(exp_neg_lower(x_lo, 25), 10**18)
        if L == 1:
          p_s0_primary_g = min(p_s0_primary_g, cfs(binom_tail_ub(C_g, mu_L, 1, e_lo), 10**18))
        b_bin_full = cfs(binom_tail_ub(C_g, mu_L, 2 * L, e_lo), 10**18)
        b_bin_ovf = cfs(binom_tail_ub(C_g, mu_L, 2 * L + 1, e_lo), 10**18)
        p_L = min(b_bin_full, b_comb, a_L_pow)
        p_ovf_L = min(b_bin_ovf, b_comb_ovf, a_ovf_pow)
      else:
        p_L = min(b_comb, a_L_pow)
        p_ovf_L = min(b_comb_ovf, a_ovf_pow)
      e_extra_bkts_g += L * p_L
      p_full1_g += p_L
      p_s0_ovf_g += p_ovf_L

    a_t_start = cfs(a2_t ** (L_EXACT + 1), 10**18)
    one_m_a2 = F(1, 1) - a2_t
    tail_sum = cfs(a_t_start * (L_EXACT * one_m_a2 + 1) / (one_m_a2 * one_m_a2), 10**18)
    tail_full = cfs(a_t_start / one_m_a2, 10**18)
    e_extra_bkts_g += tail_sum
    p_full1_g = min(F(1, 1), p_full1_g + tail_full)
    p_s0_ovf_g += cfs(tail_full * a_tail, 10**18)
    p_s0_occ_g = min(F(1, 1), p_s0_primary_g + p_s0_ovf_g)

    bar_c_bern_g = (
      p_s0_occ_g * cnt["hb_cold_enter_s1"]
      + p_full1_g * cnt["hb_cold_full_init"]
      + e_extra_bkts_g * cnt["hb_cold_step_miss"]
    )
    es_std_g = ceil_sqrt_frac(F(C_g, 2)) * Delta_ES
    es_std_steps_g = ceil_sqrt_frac(F(C_g, 2)) * Delta_ES_steps
    uncond_slack_g = (
      C_PROBE_MAX * (p_own_prox + p_own_run_uncond + p_heavy_and_dpair_uncond + F(1, R))
      + es_std_g
    )
    uncond_steps_g = (
      PROBE_CAP * (p_own_prox + p_own_run_uncond + p_heavy_and_dpair_uncond + F(1, R))
      + es_std_steps_g
    )
    w_lag_blk = sum(ps_lag[b0:b1 + 1])
    w_fl_blk = sum(flush_prob[b0:b1 + 1])
    cold_probe_sum_insns += w_lag_blk * (2 * bar_c_bern_g) + w_fl_blk * (2 * C_PROBE_MAX) + blk_len * (2 * uncond_slack_g)
    cold_probe_sum_steps += w_lag_blk * (2 * e_extra_bkts_g) + w_fl_blk * (2 * PROBE_CAP) + blk_len * (2 * uncond_steps_g)
    es_total_slack_insns += w_fl_blk * (2 * C_PROBE_MAX) + blk_len * (2 * uncond_slack_g)
    es_total_slack_steps += w_fl_blk * (2 * PROBE_CAP) + blk_len * (2 * uncond_steps_g)

  cold_probe_E_insns_per_inc = cold_probe_sum_insns / sum_ps
  cold_probe_E_steps_per_inc = cold_probe_sum_steps / sum_ps
  es_slack_per_inc = es_total_slack_insns / sum_ps

  # 2-stage L1 verify (136-bit L1 -> 144-bit (L1,L0_tag) -> 172-bit full key):
  w_144_exp = (1 << 28) * w_174_exp
  q_l1_det = F(2 * w_136_exp, R)
  q_l1_f_approx = F(2 * w_136_exp, P - 1)
  q_l144_det = F(2 * w_144_exp, R)
  q_l144_f_approx = F(2 * w_144_exp, P - 1)
  own_l1_per_leaf = (
    F(M_COH_LEAVES - 1, 1) * (q_l1_f_approx + F(2, R))
    + F(L_SEG_LEAVES, 1) * q_l1_det * r_adj
  )
  own_l144_per_leaf = (
    F(M_COH_LEAVES - 1, 1) * (q_l144_f_approx + F(2, R))
    + F(L_SEG_LEAVES, 1) * q_l144_det * r_adj
  )
  own_174_per_leaf = (
    F(M_COH_LEAVES - 1, 1) * (q_key174_f_approx + F(2, R))
    + F(L_SEG_LEAVES, 1) * q_key174_det * r_adj
  )
  E_l1_matches_tot = F(0, 1)
  E_l144_matches_tot = F(0, 1)
  E_cands_tot = mu_ub
  for g in range(G_GRP):
    S_g_end = (S_MAX * (g + 1)) // G_GRP
    E_l1_matches_tot += ps_eff[g] * F(L_GRP_LEAVES, 1) * (F(S_g_end, 1) * q_l1_det + own_l1_per_leaf)
    E_l144_matches_tot += ps_eff[g] * F(L_GRP_LEAVES, 1) * (F(S_g_end, 1) * q_l144_det + own_l144_per_leaf)
    E_cands_tot += ps_eff[g] * F(L_GRP_LEAVES, 1) * (F(S_g_end, 1) * q_key174_det + own_174_per_leaf)
  E_l144_matches_tot += E_cands_tot
  E_l1_matches_tot += E_l144_matches_tot

  # Double-locked stopping-time leaf cost (proof.md Sec 5.3 & 5.4):
  #   - On {W_{g-1} = 0} (weight ps_lag[g], strictly independent of sigma_1, sigma_2): exact sign-averaged inst_leaf_hot.
  #   - On E_flush^*(g-1) (weight ps_eff[g] - ps_lag[g]): deterministic worst-case inst_leaf_wc (belt-and-suspenders!).
  inst_leaf_wc = (
    (F(cnt["fwd_pair_wc"] * P_X + cnt["fwd_y_ovh"], 1) + F(cnt["fwd_pro_epi"], B_Y)) / M_X
    + (F(cnt["bwd_pair_wc_arith"] * P_X + cnt["bwd_y_ovh"], 1) + F(cnt["bwd_pro_epi"], B_Y)) / M_X
    + per_Y_per_inc
  )
  E_inc_lag = F(S_MAX, 2) * sum(ps_lag) / F(G_GRP, 1)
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

  # Count-aware partial buffer drain runs ONLY ONCE on final group g = G_GRP - 1 (zero mid-run drains; Lemma 6!):
  end_grp_drain_per_node = SIDE * (
    cnt["dtxc_wrap"] + cnt["dtx_var_wc"] + cnt["rx_col_disp_wc"] + cnt["dr1_var_wc"]
    + cnt["dtxr_wrap"] + cnt["dtx_var_wc"] + cnt["rx_row_disp_wc"] + cnt["dhb_var_hot_wc"]
    + 4 * cnt["wfe_iter_wc"]
  )
  row_grp_drain = F(N_NODES, 1) * ps_eff[G_GRP - 1] * end_grp_drain_per_node

  assert (HH_BKTS * 64) % 524288 == 0
  # Include 72*512KiB = 36 MiB startup zeroing of yprep batch buffer so skipped carry_fold[0] (+192..+255) is provably 0
  zva_per_node = (HH_BKTS * 64 // 524288 + 72) * cnt["zva_loop_2048"] + 2 * SIDE * 8 + 1024
  row_zero_init = F(N_NODES * zva_per_node, 1)
  # Exact BS=6 (256B DC ZVA) sensitivity delta:
  zva256_extra_per_node = (HH_BKTS * 64 // 65536 - HH_BKTS * 64 // 524288 + 7 * 72) * cnt["zva_loop_2048"]

  # Deterministic Dirichlet-stride (K_DIR=1024) + 32x-unrolled table builds:
  # By Pigeonhole on {0, s, ..., K_DIR*s} mod P, d_small <= floor(P/K_DIR), so total +P fixups across
  # m <= K_DIR residue classes of N rows is deterministically <= N//K_DIR + K_DIR; plus <= 31 tail rows/class
  # and 2,000,000 insts/window for exact K_DIR-point sort + residue-class start setup.
  assert ROWS_STD % 32 == 0 and ROWS_COMB % 32 == 0
  tt_1tbl_wc = (
    (ROWS_STD // 32) * cnt["tt_loop_32_hot"]
    + (ROWS_STD // K_DIR + 6 * K_DIR) * 4
    + 6 * K_DIR * (cnt["tt_pro_epi"] + 31 * cnt["tt_tail_wc"])
    + 6 * 2_000_000
  )
  tc1_1tbl_wc = (ROWS_STD // 32) * cnt["tc1_loop_32"] + 6 * 8192
  tcb_1tbl_wc = (
    (ROWS_COMB // 32) * cnt["tcb_loop_32_hot"]
    + (ROWS_COMB // K_DIR + 6 * K_DIR) * 4
    + 6 * K_DIR * (cnt["tcb_pro_epi"] + 31 * cnt["tcb_tail_wc"])
    + 6 * 2_000_000
  )
  bld_per_node = P_X * tt_1tbl_wc + M_X * tc1_1tbl_wc + M_X * tcb_1tbl_wc + 65536
  row_tbl_build = F(N_NODES * bld_per_node, 1)

  p0_xport_per_pt = F(
    2 * cnt["btx_256"] + cnt["r1_256_hot"] + hop1_sched_per_blk + hop2_sched_per_blk,
    BLK_RECS // 2,
  )
  p0_per_pt_insns = (
    F(cnt["ychain_p0_wc"] * (P0_CHAIN_LEN - 1), P0_BATCH * P0_CHAIN_LEN)
    + cnt["gfp_mul_wc"]   # canonical z = MontMul(x_mont, 2^64 mod P) = (x_std * 2^64) mod P in [0, P)
    + p0_xport_per_pt
    + 450
    + 64    # pack + receive + chain-id tag
  )
  p0_chain_init_exact = 2 * 256 * (rcb_dbl_wc + rcb_add_wc) + 5_000
  assert p0_chain_init_exact <= 2_800_000
  p0_per_node_insns = (
    F(P0_CHAINS_PER_NODE * p0_chain_init_exact, 1)
    + F(P0_PTS_PER_NODE, 1) * p0_per_pt_insns
    + F(end_grp_drain_per_node, 1)
    + F(cnt["bar_grp_per_node"], 1)       # Phase-0 distributed quiescence barriers
    + F(1 << 32, 1)
  )
  row_phase0 = F(N_NODES, 1) * p0_per_node_insns + F(P0_SID_FILTER_WC, 1)

  # Exact instruction-level 8,192-step candidate resolver upper bound (7-bit u_hi = u_step >> 13,
  # leaving 32 full bits for seg_idx < 2^32; proof.md Sec 2.4 & Sec 6),
  # derived directly from parsed kernel counts and used IDENTICALLY in row_sync_res and W_opened_wc!
  # Per endpoint (B_res = 256 lanes, 32 batches = 8,192 steps):
  #   (a) Seed archive read + scalar b' = (b_c + 8192*u_hi*s_c) mod r: <= 2,000 insts
  #   (b) 3x 256-bit RCB scalar mults ([b']P, [c_c]Q, [s_c]P) + 1 RCB add + 8 RCB doublings ([2^k s_c]P, k=0..7)
  #       + 10-point batch affine convert (1 gfp_inv + 50 gfp_mul + 5,000):
  res_seed_rcb_wc = (
    2_000
    + 3 * 256 * (rcb_dbl_wc + rcb_add_wc) + rcb_add_wc + 8 * rcb_dbl_wc
    + cnt["gfp_inv_wc"] + 50 * cnt["gfp_mul_wc"] + 5_000
  )
  #   (c) 8-round binary-doubling expansion to 256 lanes + 31 advances of ychain_batch_p256(256)
  #       + 32 affine-addition batches ychain_batch_p256(256) for X_j + s*Y(u) (8,192 leaves):
  res_yc256_wc = cnt["ychain_const_wc"] + 256 * cnt["ychain_per_lane_wc"]
  res_expand256_wc = 8 * cnt["ychain_const_wc"] + 255 * (cnt["ychain_per_lane_wc"] + 16) + 8 * 32 + 6 * 256 + 32
  res_scan8192_wc = res_expand256_wc + (31 + 32) * res_yc256_wc
  #   (d) 8,192 exact key evaluations f(x) = M_hash*x + A_hash (gfp_mul + gfp_add) + yprep_frac256 + |L_exact - key| check:
  res_key8192_wc = 8192 * (cnt["gfp_mul_wc"] + cnt["yprep_frac_wc"] + 96)
  res_1endpt_wc = res_seed_rcb_wc + res_scan8192_wc + res_key8192_wc
  #   (e) Two endpoints + 4x 1-packet query/reply hops (<= 10,000) + mod-r linear solve (<= 50,000)
  #       + final [x]P = Q RCB check (256*(rcb_dbl + rcb_add) + 5,000):
  res_final_verify_wc = 10_000 + 50_000 + 256 * (rcb_dbl_wc + rcb_add_wc) + 5_000
  cand_res_wc = 2 * res_1endpt_wc + res_final_verify_wc

  row_sync_res = (
    F(N_NODES, 1) * (sum_ps_mid * cnt["bar_mid_grp_per_node"] + ps_eff[G_GRP - 1] * cnt["bar_grp_per_node"])
    + E_cands_tot * cand_res_wc
  )

  wc_inst_per_inc = (
    (F(cnt["fwd_pair_wc"] * P_X + cnt["fwd_y_ovh"], 1) + F(cnt["fwd_pro_epi"], B_Y)) / M_X
    + (F(cnt["bwd_pair_wc_arith"] * P_X + cnt["bwd_y_ovh"], 1) + F(cnt["bwd_pro_epi"], B_Y)) / M_X
    + per_Y_per_inc
    + 2 * xport_hot_per_rec
    + 2 * (cnt["hb_cold_enter_s1"] + cnt["hb_cold_full_init"]
               + PROBE_CAP * (cnt["hb_cold_step_miss"] + 2 * cnt["hb_cold_cand_hit"]))
  )
  W_opened_wc = (
    F(S_MAX, 2) * wc_inst_per_inc
    + F(N_NODES, 1) * (end_grp_drain_per_node + (G_GRP - 1) * cnt["bar_mid_grp_per_node"] + cnt["bar_grp_per_node"])
    + row_zero_init
    + row_tbl_build
    + row_phase0
    + F(N_NODES * P0_RECV_CAP * 450, 1)
    + F(N_NODES * CAND_CAP, 1) * cand_res_wc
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
  E_total_insts = F(GATE_WC_INSTS, 1) + p_gate * E_run
  E_total_units = E_total_insts / C_UNIT

  log2_lo, log2_hi = log2_enclosure(E_total_units)
  claim_frac = cfs(log2_hi, 10**15)
  assert log2_lo < log2_hi <= claim_frac

  e_run_insts_l2_lo, e_run_insts_l2_hi = log2_enclosure(E_run)
  e_run_units_l2_lo, e_run_units_l2_hi = log2_enclosure(E_run / C_UNIT)
  e_tot_insts_l2_lo, e_tot_insts_l2_hi = log2_enclosure(E_total_insts)
  prep_units = (row_zero_init + row_tbl_build + row_phase0) / C_UNIT
  prep_l2_lo, prep_l2_hi = log2_enclosure(prep_units)
  wc_tot_units = (F(GATE_WC_INSTS, 1) + W_opened_wc) / C_UNIT
  wc_l2_lo, wc_l2_hi = log2_enclosure(wc_tot_units)

  # 5E. Exact no-LS64 Sensitivity (+3 insns per ld64b/st64b)
  nols64_per_inc = (
    F(cnt["fwd_pair_ls64"] * P_X, M_X)
    + F(cnt["bwd_pair_ls64"] * P_X, M_X)
    + F(cnt["ypipe_pkt64_ls64"], YPKT * M_X)
    + F(cnt["ypipe_tx_pkt64_ls64"], YPKT * K_COH * M_X)
    + 2 * F(2 * cnt["btx_256_ls64"] + cnt["r1_256_ls64"] + cnt["hb_256_ls64_hot"], BLK_RECS)
    + cold_probe_E_steps_per_inc * cnt["hb_cold_step_ls64"]
  )
  nols64_bld = F(N_NODES * (ROWS_STD * (P_X + M_X) + ROWS_COMB * M_X) * 3, 1)
  drain_ls64_per_buf = 2 * cnt["dtx_var_ls64"] + cnt["dr1_var_ls64"] + cnt["dhb_var_ls64"]
  nols64_drain = F(N_NODES, 1) * (
    ps_eff[G_GRP - 1] * (SIDE * drain_ls64_per_buf + cnt["bar_grp_ls64"])
    + sum_ps_mid * cnt["bar_mid_grp_ls64"]
  )
  nols64_p0 = (
    F(P0_PTS_TOT, 1) * (F(2 * cnt["btx_256_ls64"] + cnt["r1_256_ls64"], BLK_RECS // 2) + 48)
    + F(N_NODES * (SIDE * drain_ls64_per_buf + cnt["bar_grp_ls64"] + 6 * P0_TAKE), 1)
    + F(1 << 66, 1)
  )
  nols64_wc = (
    F(S_MAX, 2) * (nols64_per_inc + 2 * PROBE_CAP * cnt["hb_cold_step_ls64"])
    + nols64_bld
    + nols64_p0
    + F(N_NODES * P0_RECV_CAP * 48, 1)
    + F(N_NODES * CAND_CAP * 48, 1)
    + F(N_NODES, 1) * (SIDE * drain_ls64_per_buf + cnt["bar_grp_ls64"] + (G_GRP - 1) * cnt["bar_mid_grp_ls64"])
  )
  E_run_nols64 = E_run + E_inc_open * nols64_per_inc + nols64_bld + nols64_drain + nols64_p0 + delta_fail_det * nols64_wc
  E_tot_nols64_units = (F(GATE_WC_INSTS, 1) + p_gate * E_run_nols64) / C_UNIT
  nols64_l2_lo, nols64_l2_hi = log2_enclosure(E_tot_nols64_units)
  nols64_claim = cfs(nols64_l2_hi, 10**15)

  E_run_zva256 = E_run + (F(1, 1) + delta_fail_det) * F(N_NODES * zva256_extra_per_node, 1)
  E_tot_zva256_units = (F(GATE_WC_INSTS, 1) + p_gate * E_run_zva256) / C_UNIT
  zva256_l2_lo, zva256_l2_hi = log2_enclosure(E_tot_zva256_units)
  zva256_claim = cfs(zva256_l2_hi, 10**15)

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
      "max_flush_prob_g": max(flush_prob),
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
    "mu_fl_1": mu_fl_1,
    "mu_fl_2": mu_fl_2,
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
      "extra_per_inc": F(N_NODES * zva256_extra_per_node, 1) / E_inc_open,
      "claim_frac": zva256_claim,
      "log2_hi": zva256_l2_hi,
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
  print(f"256B-ZVA sensitivity : {fmt_frac_ceil(c['zva256']['claim_frac'], 15)} (+{fmt_frac_ceil(c['zva256']['extra_per_inc'], 2)} insts/inc)")
  print(f"K_gate               : {c['K_gate']}")
  print(f"p_gate (ceil)        : <= {fmt_frac_ceil(c['p_gate'], 15)}")
  print(f"lo_run (floor)       : >= {fmt_frac_floor(c['lo_run'], 15)}")
  for k, v in c["failures"].items():
    print(f"  {k:19s}: <= {float(v):.4e}")
  print(f"mu_g (floor)         : >= {fmt_frac_floor(c['mu_g_full_lb'], 9)}  (mu_ub={fmt_frac_ceil(c['mu_ub'], 6)})")
  print(f"mu_fl_1/2 (floor)    : >= {fmt_frac_floor(c['mu_fl_1'], 6)} / >= {fmt_frac_floor(c['mu_fl_2'], 6)}")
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
  print(f"Per-node RAM bytes   : {lay['per_node_bytes']} (2^{fmt_frac_ceil(lay['per_node_log2_hi'], 6)} B < 2^64 B)")
  print(f"Cluster RAM bytes    : {lay['cluster_bytes']} (2^{fmt_frac_ceil(lay['cluster_log2_hi'], 6)} B)")
  print(f"cand_res_wc (exact)  : {c['cand_res_wc']} (1-endpoint={c['res_1endpt_wc']})")
  print(f"All-path WC log2     : <= {fmt_frac_ceil(c['wc_l2_hi'], 6)}")
  print(f"Counts dict          : {c['counts']}")

if __name__ == "__main__":
  main()
