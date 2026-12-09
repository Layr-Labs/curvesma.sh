"""Exact pure-Fraction rational certificate for flat64-cohort-v40 (p256-ecdlp).
Zero floating point in any certified quantity: every probability bound, cost row,
memory bound, log2 enclosure, and sensitivity (no-LS64, 256B-ZVA, scalar-fabric)
is computed with exact Python fractions.Fraction directly from the .s files.
"""
from __future__ import annotations
from fractions import Fraction
F=Fraction
import math
import os
import re
from typing import Dict, List, Tuple
P=0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R=0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
R256=1 << 256
EPS=R256-P
C_UNIT=1000
SUCCESS_TARGET=F(39, 100)
N_NODES=1 << 72
SIDE=1 << 36
K_COH=1 << 10
N_COH=N_NODES // K_COH
N_POOLS=2048
COHS_PER_POOL=N_COH // N_POOLS
P_X=24
M_X=2*P_X
assert 2*M_X <= (1 << 7)
PAIRS_PER_POOL=P_X*K_COH
P_GLOBAL=N_POOLS*PAIRS_PER_POOL
D_STAR_BITS=58
WINS_STD=(43, 43, 42, 43, 43, 42)
WINS_COMB=(43, 43, 42, 43, 43, 43)
ROWS_STD=sum(1 << w for w in WINS_STD)
ROWS_COMB=sum(1 << w for w in WINS_COMB)
ERR0_LO, ERR0_HI=-11, 11
BAD0_RESIDUES=ERR0_HI-ERR0_LO
ERR1_LO, ERR1_HI=-5, 5
BAD1_RESIDUES=ERR1_HI-ERR1_LO
ERR2_LO, ERR2_HI=-5, 5
BAD2_RESIDUES=ERR2_HI-ERR2_LO
GUARD0_BITS=20
GUARD1_BITS=14
GUARD2_BITS=14
W0_BITS=(28-GUARD2_BITS)+(64-GUARD1_BITS)
assert W0_BITS == 64
KEY0_BITS=192-GUARD0_BITS
L2_EXP_WIDTH=(1 << GUARD2_BITS)+BAD2_RESIDUES
U_HI_BITS=20
RES_BLK_STEPS=1 << (20-U_HI_BITS)
assert RES_BLK_STEPS == 1
G_GRP=93_000
B_Y=65536
L_SEG=1 << 20
assert L_SEG % B_Y == 0
BATCHES_PER_SEG=L_SEG // B_Y
SEGS_PER_GRP=25_000
L_LAG=51
Y_PER_GRP=SEGS_PER_GRP*L_SEG
Y_TOT_FULL=G_GRP*Y_PER_GRP
LEAVES_PER_NODE_FULL=Y_TOT_FULL*2*M_X
S_MAX=N_NODES*LEAVES_PER_NODE_FULL
C_SEG_TOT=N_COH*G_GRP*SEGS_PER_GRP
L_SEG_LEAVES=K_COH*L_SEG*2*M_X
M_COH_LEAVES=K_COH*2*M_X
K_HH=993
HH_BKTS=K_HH << 48
HH_SLOTS=2*HH_BKTS
BLK_RECS=512
YPKT=32
K_DIR=262_144
N_BKTS_TOT=N_NODES*HH_BKTS
N_SLOTS_TOT=2*N_BKTS_TOT
PROBE_CAP=47
CAND_CAP=1 << 46
REQ_CAP_NODE=1 << 48
SW8_STAGES=12
T_REJ=16
P0_BATCH=2048
P0_CHAINS_PER_NODE=768*P0_BATCH
P0_CHAIN_LEN=1 << 20
P0_PTS_PER_NODE=P0_CHAINS_PER_NODE*P0_CHAIN_LEN
P0_CHAINS_TOT=N_NODES*P0_CHAINS_PER_NODE
P0_PTS_TOT=N_NODES*P0_PTS_PER_NODE
P0_RECV_CAP=1 << 45
P0_SID_SLACK=1 << 20
P0_RECV_SLACK=1 << 18
P0_TAKE=P_GLOBAL+P0_SID_SLACK
P0_SID_FILTER_WC=1 << 70
def floor_frac_at_scale(x: F, scale: int) -> F:
 return F((x.numerator*scale) // x.denominator, scale)
def ceil_frac_at_scale(x: F, scale: int) -> F:
 return F((x.numerator*scale+x.denominator-1) // x.denominator, scale)
cfs=ceil_frac_at_scale
def ceil_sqrt_frac(x: F, scale: int=10**24) -> F:
 assert x >= 0
 if x == 0:
  return F(0)
 s2=scale*scale
 need=(x.numerator*s2+x.denominator-1) // x.denominator
 k=math.isqrt(need)
 if k*k < need:
  k += 1
 out=F(k, scale)
 assert out*out >= x
 return out
def exp_neg_lower(x: F, terms: int=41, scale: int=10**60) -> F:
 assert x >= 0
 if x == 0:
  return F(1)
 k=0
 a, b=x.numerator, x.denominator
 while 2*a > b:
  b <<= 1
  k += 1
 n_odd=terms if (terms % 2 == 1) else terms+1
 num, den=1, 1
 for j in range(n_odd, 0, -1):
  bj=b*j
  num=den*bj-num*a
  den=den*bj
 assert num >= 0
 q=(num*scale) // den
 d=scale
 for _ in range(k):
  q=(q*q*scale) // (d*d)
  d=scale
 return F(q, d)
def exp_neg_upper(x: F, terms: int=40, scale: int=10**60) -> F:
 assert x >= 0
 k=0
 a, b=x.numerator, x.denominator
 while 2*a > b:
  b <<= 1
  k += 1
 n_even=terms if (terms % 2 == 0) else terms+1
 num, den=1, 1
 for j in range(n_even, 0, -1):
  bj=b*j
  num=den*bj-num*a
  den=den*bj
 q=(num*scale+den-1) // den
 d=scale
 for _ in range(k):
  q=(q*q*scale+d*d-1) // (d*d)
  d=scale
 return F(q, d)
def exp_pos_upper(x: F, terms: int=24) -> F:
 assert 0 <= x <= 1
 a, b=x.numerator, x.denominator
 num, den=terms+3, terms+1
 for j in range(terms, 0, -1):
  bj=b*j
  num=den*bj+num*a
  den=den*bj
 return F(num, den)
def ln_enclosure(x: F, terms: int=44) -> Tuple[F, F]:
 assert x > 0
 e=x.numerator.bit_length()-x.denominator.bit_length()
 m=x/(F(1 << e) if e >= 0 else F(1, 1 << (-e)))
 while m >= F(4, 3):
  m /= 2
  e += 1
 while m < F(2, 3):
  m *= 2
  e -= 1
 def _ln_near_1(v: F) -> Tuple[F, F]:
  u=(v-1)/(v+1)
  u2=u*u
  s=F(0)
  p=u
  for j in range(terms):
   s += p/(2*j+1)
   p *= u2
  rem=abs(p)/((2*terms+1)*(1-u2))
  if u >= 0:
   return 2*s, 2*(s+rem)
  return 2*(s-rem), 2*s
 ln_m_lo, ln_m_hi=_ln_near_1(m)
 l1_lo, l1_hi=_ln_near_1(F(5, 4))
 l2_lo, l2_hi=_ln_near_1(F(128, 125))
 ln2_lo=3*l1_lo+l2_lo
 ln2_hi=3*l1_hi+l2_hi
 if e >= 0:
  return ln_m_lo+e*ln2_lo, ln_m_hi+e*ln2_hi
 return ln_m_lo+e*ln2_hi, ln_m_hi+e*ln2_lo
def log2_enclosure(x: F, terms: int=40) -> Tuple[F, F]:
 assert x > 0
 e=x.numerator.bit_length()-x.denominator.bit_length()
 m=x/(F(1 << e) if e >= 0 else F(1, 1 << (-e)))
 while m >= 2:
  m /= 2
  e += 1
 while m < 1:
  m *= 2
  e -= 1
 if m == 1:
  return F(e), F(e)
 m_lo=floor_frac_at_scale(m, 10**30)
 m_hi=cfs(m, 10**30)
 lm_lo, _=ln_enclosure(m_lo, terms)
 _, lm_hi=ln_enclosure(m_hi, terms)
 l2_lo, l2_hi=ln_enclosure(F(2), terms)
 return F(e)+lm_lo/l2_hi, F(e)+lm_hi/l2_lo
def fmt_frac_floor(x: F, digits: int) -> str:
 scale=10 ** digits
 v=(x.numerator*scale) // x.denominator
 s=f"{v:0{digits+1}d}"
 return f"{s[:-digits]}.{s[-digits:]}"
def fmt_frac_ceil(x: F, digits: int) -> str:
 scale=10 ** digits
 v=(x.numerator*scale+x.denominator-1) // x.denominator
 s=f"{v:0{digits+1}d}"
 return f"{s[:-digits]}.{s[-digits:]}"
def _parse_blocks(asm_text: str) -> Dict[str, List[str]]:
 blocks: Dict[str, List[str]]={}
 cur="__top__"
 blocks[cur]=[]
 for raw in asm_text.splitlines():
  s=raw.split("//", 1)[0].split(";", 1)[0].strip()
  if not s or s.startswith("."):
   continue
  while ":" in s:
   m=re.match(r"^([A-Za-z_.$][A-Za-z0-9_.$]*)\s*:\s*(.*)$", s)
   if not m:
    break
   cur=m.group(1)
   blocks.setdefault(cur, [])
   s=m.group(2).strip()
  if s:
   blocks.setdefault(cur, []).append(s)
 return blocks
def parse_kernel_counts(base_dir: str) -> Dict[str, int]:
 asm_files=(
  "field_fwd_p256.s","fwd_a_p256.s","fwd_b_p256.s",
  "bwd_pos_a_p256.s","bwd_pos_b_p256.s","bwd_pos_c_p256.s",
  "bwd_neg_a_p256.s","bwd_neg_b_p256.s","bwd_neg_c_p256.s",
  "relay1_p256.s","route_p256.s","home_a_p256.s","home_b_p256.s",
 )
 by_file={fn: _parse_blocks(open(os.path.join(base_dir, fn), encoding="utf-8").read()) for fn in asm_files}
 bf=by_file["field_fwd_p256.s"]
 ba: Dict[str, List[str]]={}
 for d in by_file.values():
  for k, v in d.items():
   if k == "__top__":
    continue
   assert k not in ba, f"Duplicate label across units: {k}"
   ba[k]=v
 def n(d: Dict[str, List[str]], *lbls: str) -> int:
  return sum(len(d[l]) for l in lbls)
 def ls64_extra(d: Dict[str, List[str]], *lbls: str) -> int:
  c=0
  for l in lbls:
   for ins in d[l]:
    if ins.split()[0].lower() in ("ld64b","st64b"):
     c += 3
  return c
 gfp_mul_wc=n(bf, "gfp_mul_p256")
 gfp_sqr_wc=n(bf, "gfp_sqr_p256")
 gfp_sub_wc=n(bf, "gfp_sub_mod_p","L_gsub_ok")
 gfp_add_c=n(bf, "gfp_add_mod_p_canon")
 yprep_frac_wc=n(bf, "yprep_frac256_p256")+9*n(bf, "L_yf_loop")+n(bf, "L_yf_done")
 sqn_pro=n(bf, "gfp_sqr_n_p256")
 sqn_body=n(bf, "L_sqn_loop")
 gfp_inv_wc=(
  n(bf, "gfp_inv_p256")+10*sqn_pro+254*sqn_body+255*gfp_sqr_wc+13*gfp_mul_wc
 )
 yc_pro=n(bf, "ychain_batch_p256")
 yc_fwd_head=n(bf, "L_yc_fwd")
 yc_fwd_l0=n(bf, "L_yc_fwd_l0")
 yc_fwd_mul=n(bf, "L_yc_mul")
 yc_fnext=n(bf, "L_yc_fnext")
 yc_mid=n(bf, "L_yc_mid")
 yc_bwd_head=n(bf, "L_yc_bwd")
 yc_bwd_mul=n(bf, "L_yc_bwd_mul")
 yc_last=n(bf, "L_yc_last")
 yc_add=n(bf, "L_yc_add")
 yc_epi=n(bf, "L_yc_epi")
 ychain_per_lane_wc=(
  yc_fwd_head+yc_fwd_mul+yc_fnext+yc_bwd_head+yc_bwd_mul+yc_add
 +5*gfp_mul_wc+6*gfp_sub_wc+1*gfp_sqr_wc
 )
 ychain_const_wc=(
  yc_pro+yc_mid+gfp_inv_wc+yc_epi
 +(yc_fwd_l0-yc_fwd_mul)+(yc_last-yc_bwd_mul)-3*gfp_mul_wc
 )
 ychain_batch_wc=ychain_const_wc+B_Y*ychain_per_lane_wc
 ychain_p0_wc=ychain_const_wc+P0_BATCH*ychain_per_lane_wc
 assert ls64_extra(bf, "ychain_batch_p256","L_yc_fwd","L_yc_fwd_l0","L_yc_mul",
           "L_yc_fnext","L_yc_mid","L_yc_bwd","L_yc_bwd_mul",
           "L_yc_last","L_yc_add","L_yc_epi") == 0
 yprep_wc=(
  n(bf, "yprep_p256","L_yp_t_ok")+5*n(bf, "L_yp_cf")+5*n(bf, "L_yp_t2e")
 +gfp_sqr_wc+gfp_sub_wc+2*gfp_mul_wc+6*gfp_add_c+7*yprep_frac_wc
 )
 ypipe_tx_pkt32_wc=(
  n(bf, "ypipe_tx_pkt32_p256")+(n(bf, "L_yptx_wait")-2)
 +n(bf, "L_yptx_send")+YPKT*n(bf, "L_yptx_32")+n(bf, "L_yptx_done")
 )
 ypipe_tx_pkt32_ls64=YPKT*ls64_extra(bf, "L_yptx_32")
 ypipe_pro_epi=n(bf, "y_pipe_step_p256","L_ypipe_done")
 ypipe_pkt32_wc=max(
  (n(bf, "L_ypipe_wait_fwd")-2)+n(bf, "L_ypipe_xfer")+(YPKT // 8)*n(bf, "L_ypipe_fwd32")+n(bf, "L_ypipe_fwd32_end"),
  (n(bf, "L_ypipe_wait_nf")-2)+n(bf, "L_ypipe_xfer_nofwd")+YPKT*n(bf, "L_ypipe_nf32")+n(bf, "L_ypipe_nf32_end"),
 )
 ypipe_pkt32_ls64=max((YPKT // 8)*ls64_extra(bf, "L_ypipe_fwd32"), YPKT*ls64_extra(bf, "L_ypipe_nf32"))
 seed_send_wc=n(bf, "seed_send_p256")+(n(bf, "L_ss_wait")-2)+n(bf, "L_ss_send")+n(bf, "L_ss_wait")
 seed_send_ls64=ls64_extra(bf, "L_ss_send")
 seed_recv_wc=(
  n(bf, "seed_recv_p256","L_sr_done")
 +max((n(bf, "L_sr_wait_fwd")-2)+n(bf, "L_sr_xfer_fwd")+2*n(bf, "L_sr_wait_fwd"),
      (n(bf, "L_sr_wait_nf")-2)+n(bf, "L_sr_xfer_nf")+n(bf, "L_sr_wait_nf"))
 )
 seed_recv_ls64=max(ls64_extra(bf, "L_sr_xfer_fwd"), ls64_extra(bf, "L_sr_xfer_nf"))
 byd_per_y=0
 byd_pro_epi=max(n(bf, "batch_y_driver_p256"), n(bf, "batch_y_driver_p256")-2+n(bf, "L_byd_bwd_neg"))+n(bf, "L_byd_done")
 assert ls64_extra(bf, "batch_y_driver_p256","L_byd_bwd_neg","L_byd_done") == 0
 assert P_X == 24
 fwd_pro_epi=n(ba, "fwd_pair_p256","L_fp_done")
 fwd_y_ovh=n(ba, "L_fp_y_loop","L_fp_y_next")+1
 fwd_y_ls64=ls64_extra(ba, "L_fp_y_loop")
 def _fwd_dp_hot(u: int) -> int:
  tail_sub=1 if u == 5 else 0
  return (
   (n(ba, f"L_fp_u{u}")-4)+(n(ba, f"L_fp_efA_ok_{u}")-4)+(n(ba, f"L_fp_efB_ok_{u}")-4)
 +(n(ba, f"L_fp_mmA_done_{u}")-4)+(n(ba, f"L_fp_mmB_done_{u}")-tail_sub)
  )
 def _fwd_dp_ls64(u: int) -> int:
  return ls64_extra(ba, f"L_fp_u{u}", f"L_fp_efA_ok_{u}", f"L_fp_efB_ok_{u}", f"L_fp_mmA_done_{u}", f"L_fp_mmB_done_{u}")
 fwd_dp_hot_u0=_fwd_dp_hot(0)
 fwd_dp_hot=_fwd_dp_hot(1)
 assert fwd_dp_hot_u0 == 255 and fwd_dp_hot == 262 and fwd_y_ovh == 8
 for u in range(1, 12):
  assert _fwd_dp_hot(u) == fwd_dp_hot, f"fwd dp {u} mismatch: {_fwd_dp_hot(u)} vs {fwd_dp_hot}"
 fwd_dp_hot_sum=sum(_fwd_dp_hot(u) for u in range(12))
 fwd_dp_ls64_sum=sum(_fwd_dp_ls64(u) for u in range(12))
 fwd_dp_wc_sum=fwd_dp_hot_sum+12*16
 assert P_X % 12 == 0
 bwd_pro_epi=n(ba, "bwd_pair_p256","L_bp_mod12_ok","L_bp_done")+(P_X // 12+1)*n(ba, "L_bp_mod12")
 # Per 12-pair pass: u0=739 (-1 vs 740), u3/u7=+1 (b), u11=+5 (loop) => net +6/pass; 2*8,886+4+6=17,782==24*740+22
 bwd_y_ovh=n(ba, "L_bp_y_loop","L_bp_y_next")+(P_X // 12)*(2+5-1)
 bwd_i2_fold1=5
 bwd_i2_cred1=n(ba, "L_bp_i2_cred1_0")
 bwd_i2_fold2_step=n(ba, "L_bp_i2_fold2_0")
 bwd_flush_stub_wrap=n(ba, "L_flp_x1_0","L_bp_flush_common")
 bwd_flush_stub_ls64=ls64_extra(ba, "L_bp_flush_common")
 assert ls64_extra(ba, "L_bpn_flush_common") == bwd_flush_stub_ls64
 def _bwd_copy_hot(pfx, fpfx, fmpfx, u):
  tail_sub=1 if u in (3, 7) else (5 if u == 11 else 0)
  return (
   (n(ba, f"{pfx}_u{u}")-4)+(n(ba, f"{pfx}_bn_done_{u}")-4)+(n(ba, f"{pfx}_i12_done_{u}")-4)
 +n(ba, f"{pfx}_tmx2_ok_{u}")+(n(ba, f"{pfx}_i2_m1ok_{u}")-4)+(n(ba, f"{pfx}_i1_done_{u}")-5)
 +n(ba, f"{pfx}_i2_done_{u}", f"{fpfx}_ret_x2_{u}", f"{fmpfx}_ret_x2_{u}")
 +n(ba, f"{fpfx}_ret_x1_{u}", f"{fmpfx}_ret_x1_{u}")-tail_sub
  )
 def _bwd_copy_ls64(pfx, fpfx, fmpfx, u):
  return ls64_extra(
   ba, f"{pfx}_u{u}", f"{pfx}_bn_done_{u}", f"{pfx}_i12_done_{u}", f"{pfx}_tmx2_ok_{u}",
   f"{pfx}_i2_m1ok_{u}", f"{pfx}_i1_done_{u}", f"{pfx}_i2_done_{u}",
   f"{fpfx}_ret_x2_{u}", f"{fmpfx}_ret_x2_{u}", f"{fpfx}_ret_x1_{u}", f"{fmpfx}_ret_x1_{u}",
  )
 bwd_pair_hot=_bwd_copy_hot("L_bp","L_flp","L_flm", 1)
 bwd_pair_ls64=_bwd_copy_ls64("L_bp","L_flp","L_flm", 1)
 assert bwd_pair_hot == 740 and bwd_y_ovh == 22, f"bwd_pair_hot={bwd_pair_hot}, bwd_y_ovh={bwd_y_ovh}"
 for u in range(12):
  exp_u=bwd_pair_hot-1 if u == 0 else bwd_pair_hot
  assert _bwd_copy_hot("L_bp","L_flp","L_flm", u) == exp_u
  assert _bwd_copy_hot("L_bpn","L_flnp","L_flnm", u) == exp_u
  assert _bwd_copy_ls64("L_bp","L_flp","L_flm", u) == bwd_pair_ls64
  assert _bwd_copy_ls64("L_bpn","L_flnp","L_flnm", u) == bwd_pair_ls64
  assert n(ba, f"L_bp_i2_cred1_{u}") == bwd_i2_cred1 and n(ba, f"L_bpn_i2_cred1_{u}") == bwd_i2_cred1
  assert n(ba, f"L_bp_i2_fold2_{u}") == bwd_i2_fold2_step and n(ba, f"L_bpn_i2_fold2_{u}") == bwd_i2_fold2_step
  assert n(ba, f"L_flp_x1_{u}","L_bp_flush_common") == bwd_flush_stub_wrap
  assert n(ba, f"L_flnp_x1_{u}","L_bpn_flush_common") == bwd_flush_stub_wrap
 bwd_pair_wc_arith=bwd_pair_hot+4*4+bwd_i2_cred1+bwd_i2_fold1+bwd_i2_fold2_step
 assert n(ba, "bwd_pair_neg_p256","L_bpn_mod12_ok","L_bpn_done")+(P_X // 12+1)*n(ba, "L_bpn_mod12") == bwd_pro_epi
 assert n(ba, "L_bpn_y_loop","L_bpn_y_next")+(P_X // 12)*(2+5-1) == bwd_y_ovh
 gate_wc=n(ba, "gate_p256")
 gate_no_retry=gate_wc
 btx_512=n(ba, "block_tx_512_p256","L_btx_body")
 btx_512_ls64=ls64_extra(ba, "L_btx_body")
 r1_512_hot=(
  n(ba, "relay1_block_p256","L_r1_done")
 +2*n(ba, "L_r1_body", *(f"L_r1ra_{u}" for u in range(128)), *(f"L_r1rb_{u}" for u in range(128)))
 )
 r1_512_ls64=2*ls64_extra(ba, "L_r1_body", *(f"L_r1rb_{u}" for u in range(127)))
 r1_flush_stub_wrap=max(n(ba, "L_r1fa_0","L_r1_flA_c"), n(ba, "L_r1fb_0","L_r1_flB_c"))
 r1_flush_stub_ls64=max(ls64_extra(ba, "L_r1_flA_c"), ls64_extra(ba, "L_r1_flB_c"))
 hb_512_hot=(
  n(ba, "home_block_p256","L_hb_done")
 +2*n(
   ba, "L_hb_p0","L_hb_p64",
   *(f"L_hbsB_{u}" for u in range(128)), *(f"L_hbnB_{u}" for u in range(128)),
   *(f"L_hbsA_{u}" for u in range(128)), *(f"L_hbnA_{u}" for u in range(128)),
  )
 )
 hb_512_ls64_hot=2*ls64_extra(
  ba, "L_hb_p0","L_hb_p64",
  *(f"L_hbsB_{u}" for u in range(128)), *(f"L_hbnB_{u}" for u in range(128)),
  *(f"L_hbsA_{u}" for u in range(128)), *(f"L_hbnA_{u}" for u in range(128)),
 )
 hb_cold_enter_s1=n(ba, "L_hboA_0","L_hbcA_0")-2
 hb_cold_full_init=(
  (n(ba, "L_hboA_0","L_hbcA_0")-1)+n(ba, "L_hb_full_A")
 +max(n(ba, "L_hb_ins0_A")-5, n(ba, "L_hb_ins1_A")-2, n(ba, "L_hb_drop_A")-10)
 -hb_cold_enter_s1
 )
 hb_cold_step_miss=n(ba, "L_hb_adv_A","L_hb_chk1_A")
 hb_cold_l1_s1=max(n(ba, "L_hbpA_0")-2, n(ba, "L_hb_v0_A"), n(ba, "L_hb_v1_A"))
 hb_cold_l1_s2=max(2+n(ba, "L_hb_v0i_s2_A","L_hb_v0i_ret_A"), n(ba, "L_hb_v0_s2_A"), n(ba, "L_hb_v1_s2_A"))
 hb_cold_cand_wr=max(n(ba, "L_hb_v0i_wr_A"), n(ba, "L_hb_v0_wr_A","L_hb_v0_ret_A"), n(ba, "L_hb_v1_wr_A","L_hb_v1_ret_A"))
 hb_cold_cand_skip=max(3, 4+n(ba, "L_hb_v0_ret_A"), 4+n(ba, "L_hb_v1_ret_A"))
 hb_cold_cand_hit=hb_cold_l1_s1+hb_cold_l1_s2+hb_cold_cand_wr
 hb_cold_cand_hit_capfull=hb_cold_l1_s1+hb_cold_l1_s2+hb_cold_cand_skip
 assert hb_cold_enter_s1 == 3 and hb_cold_full_init == 4 and hb_cold_step_miss == 10
 assert hb_cold_l1_s1 == 3 and hb_cold_l1_s2 == 8 and hb_cold_cand_wr == 13 and hb_cold_cand_skip == 6
 assert hb_cold_cand_hit == 24 and hb_cold_cand_hit_capfull == 17
 assert n(ba, "L_hboB_0","L_hbcB_0")-2 == 3 and n(ba, "L_hb_full_B") == 3 and n(ba, "L_hb_adv_B","L_hb_chk1_B") == 10
 assert max(n(ba, "L_hbpB_0")-2, n(ba, "L_hb_v0_B"), n(ba, "L_hb_v1_B")) == hb_cold_l1_s1
 assert max(2+n(ba, "L_hb_v0i_s2_B","L_hb_v0i_ret_B"), n(ba, "L_hb_v0_s2_B"), n(ba, "L_hb_v1_s2_B")) == hb_cold_l1_s2
 hb_cold_step_ls64=ls64_extra(ba, "L_hb_adv_A")
 zva_loop_2048=n(ba, "L_zva_loop")
 assert zva_loop_2048 == 514
 tt_loop_64_fast=n(ba, "L_tt_loop","L_tt_next")
 assert ba["L_tt_s64_ok"][-1] == "b L_tt_next"
 tt_slow64_wc=5+n(ba, "L_tt_slow64")+64*(n(ba, "L_tt_s64_iter")+n(ba, "L_tt_s64_ok")-1)+1+n(ba, "L_tt_next")
 tt_slow64_extra=tt_slow64_wc-tt_loop_64_fast
 tt_pro_epi=n(ba, "tbld_tau0_p256","L_tt_d64_ok","L_tt_tail_chk","L_tt_done")
 tt_tail_wc=n(ba, "L_tt_tail","L_tt_tail_ok")
 tc1_loop_32=n(ba, "L_tc1_loop")
 tcb_loop_64_fast=n(ba, "L_tcb_loop","L_tcb_next")
 assert ba["L_tcb_s64_ok"][-1] == "b L_tcb_next"
 tcb_slow64_wc=5+n(ba, "L_tcb_slow64")+64*(n(ba, "L_tcb_s64_iter")+n(ba, "L_tcb_s64_ok")-1)+1+n(ba, "L_tcb_next")
 tcb_slow64_extra=tcb_slow64_wc-tcb_loop_64_fast
 tcb_pro_epi=n(ba, "tbld_comb_p256","L_tcb_d64_ok","L_tcb_tail_chk","L_tcb_done")
 tcb_tail_wc=n(ba, "L_tcb_tail","L_tcb_tail_ok")
 assert tt_loop_64_fast == 455 and tc1_loop_32 == 194 and tcb_loop_64_fast == 647
 assert tt_slow64_extra == 450 and tcb_slow64_extra == 450
 assert ls64_extra(ba, "L_tt_loop","L_tt_s64_iter","L_tt_tail") == 0
 dtx_pro=n(ba, "drain_tx_var_p256")
 dtx_loop=n(ba, "L_dtx_loop")
 dtx_odd=n(ba, "L_dtx_odd")
 dtx_full2=n(ba, "L_dtx_full2")
 dtx_done=n(ba, "L_dtx_done")
 dtx_var_wc=dtx_pro+255*(dtx_loop+dtx_full2)+max(dtx_loop+dtx_full2, dtx_loop+dtx_odd)+dtx_done
 dtx_var_ls64=ls64_extra(ba, "drain_tx_var_p256")+256*ls64_extra(ba, "L_dtx_loop","L_dtx_full2")
 dr1_pro=n(ba, "drain_relay1_var_p256")
 dr1_iter=n(ba, "L_dr1_loop","L_dr1_retA","L_dr1_retB")
 dr1_done=n(ba, "L_dr1_done")
 dr1_var_wc=dr1_pro+256*dr1_iter+dr1_done
 dr1_fl_wrap=max(n(ba, "L_dr1_flA"), n(ba, "L_dr1_flB"))
 dr1_var_ls64=ls64_extra(ba, "drain_relay1_var_p256")+256*ls64_extra(ba, "L_dr1_loop")+max(ls64_extra(ba, "L_dr1_flA"), ls64_extra(ba, "L_dr1_flB"))
 dhb_pro=n(ba, "drain_home_var_p256")
 dhb_iter=n(ba, "L_dhb_loop","L_dhb_next_B","L_dhb_do_A","L_dhb_next_A")
 dhb_done=n(ba, "L_dhb_done")
 dhb_var_hot_wc=dhb_pro+256*dhb_iter+dhb_done
 dhb_var_ls64=ls64_extra(ba, "drain_home_var_p256")+256*ls64_extra(ba, "L_dhb_loop","L_dhb_do_A")
 assert n(ba, "L_dhb_occ_A") == 2 and n(ba, "L_dhb_occ_B") == 2
 txr_wrap=n(ba, "tx_row_sched_p256")+(n(ba, "L_txr_poll")-2)+n(ba, "L_txr_send")
 txc_wrap=n(ba, "tx_col_sched_p256")+(n(ba, "L_txc_poll")-2)+n(ba, "L_txc_send")
 dtxc_wrap=n(ba, "drain_tx_col_sched_p256")+(n(ba, "L_dtxc_poll")-2)+n(ba, "L_dtxc_send")
 dtxr_wrap=n(ba, "drain_tx_row_sched_p256")+(n(ba, "L_dtxr_poll")-2)+n(ba, "L_dtxr_send")
 wfe_iter_wc=max(
  n(ba, "L_txr_poll"), n(ba, "L_txc_poll"), n(ba, "L_dtxc_poll"), n(ba, "L_dtxr_poll"),
  n(ba, "L_yptx_wait"), n(ba, "L_ypipe_wait_fwd"), n(ba, "L_ypipe_wait_nf"),
  n(ba, "L_ss_wait"), n(ba, "L_sr_wait_fwd"), n(ba, "L_sr_wait_nf"),
  n(ba, "L_bdt_col_poll"), n(ba, "L_bdt_row_poll"),
  n(ba, "L_bs_poll"), n(ba, "L_bs_m2"), n(ba, "L_bs_m4"), n(ba, "L_bs_m8"),
  n(ba, "L_br_poll"), n(ba, "L_br_m2"), n(ba, "L_br_m4"), n(ba, "L_br_m8"),
 )
 rx_row_disp_wc=max(
  2+n(ba, "L_txr_rx"), 2+n(ba, "L_txc_rx_row"), 2+n(ba, "L_dtxc_rx_row"), 2+n(ba, "L_dtxr_rx"),
  2+n(ba, "L_yptx_rx_row"), 2+n(ba, "L_ypipe_rx_row"), 2+n(ba, "L_ypipe_rx_row_nf"),
  2+n(ba, "L_ss_rx_row"), 2+n(ba, "L_sr_rx_row"), 2+n(ba, "L_sr_rx_row_nf"),
  2+n(ba, "L_bdt_c_rxrow"), 2+max(n(ba, "L_bdt_r_rxrow"), 3+n(ba, "L_bdt_r_rxrow_v")),
  2+max(n(ba, "L_bs_rxrow"), 3+n(ba, "L_bs_rxrow_v"), n(ba, "L_bs_rxrow_m2"), 3+n(ba, "L_bs_rxrow_m2_v")),
  2+max(n(ba, "L_br_rxrow"), 3+n(ba, "L_br_rxrow_v"), n(ba, "L_br_rxrow_m2"), 3+n(ba, "L_br_rxrow_m2_v")),
  2+n(ba, "L_rtxr_rx"), 2+n(ba, "L_rtxc_rx_row"), 2+n(ba, "L_rbdt_c_row"), 2+n(ba, "L_rbdt_r_row"),
  2+n(ba, "L_rbs_c_row"), 2+n(ba, "L_rbs_r_row"), 2+n(ba, "L_rbr_c_row"), 2+n(ba, "L_rbr_r_row"),
 )
 rx_col_disp_wc=max(
  4+n(ba, "L_txc_rx_col"), 4+n(ba, "L_dtxc_rx_col"), 4+n(ba, "L_yptx_rx_col"),
  4+n(ba, "L_ypipe_rx_col"), 4+n(ba, "L_ypipe_rx_col_nf"),
  4+n(ba, "L_ss_rx_col"), 4+n(ba, "L_sr_rx_col"), 4+n(ba, "L_sr_rx_col_nf"),
  4+max(n(ba, "L_bdt_c_rxcol"), 2+n(ba, "L_bdt_c_rxcol_v")),
  4+max(n(ba, "L_bs_rxcol"), 2+n(ba, "L_bs_rxcol_v")),
  4+max(n(ba, "L_br_rxcol"), 2+n(ba, "L_br_rxcol_v")),
  4+n(ba, "L_rtxc_rx_col"), 4+n(ba, "L_rbdt_c_col"), 4+n(ba, "L_rbs_c_col"), 4+n(ba, "L_rbr_c_col"),
 )
 bar_drain_tx_wc=n(ba, "bar_drain_tx_p256")+(n(ba, "L_bdt_col_poll")-2)+n(ba, "L_bdt_done")+wfe_iter_wc
 bar_send_wc=n(ba, "bar_send_p256")+(n(ba, "L_bs_poll")-2)+n(ba, "L_bs_send")+wfe_iter_wc
 bar_recv_wc=n(ba, "bar_recv_p256")+(n(ba, "L_br_poll")-2)+n(ba, "L_br_recv")+wfe_iter_wc
 bar_send_pay_wc=n(ba, "bar_send_p256")+(n(ba, "L_bs_m8")-2)+n(ba, "L_bs_send_pay")+wfe_iter_wc
 bar_recv_pay_wc=n(ba, "bar_recv_p256")+(n(ba, "L_br_m8")-2)+n(ba, "L_br_recv_pay")+wfe_iter_wc
 extract_pass_wc=(
  n(ba, "bar_tree_pass_p256","L_bt_ext","L_bt_ext_up_done","L_bt_ext_ret")
 +2*(n(ba, "L_bt_ext_up_loop","L_bt_ext_skip")+bar_recv_pay_wc)
 +max(bar_send_pay_wc, n(ba, "L_bt_ext_root"))
 )
 extract_ls64_wc=2*ls64_extra(ba, "L_br_recv_pay")+ls64_extra(ba, "L_bs_send_pay")
 bar_tree_pass_wc=(
  n(ba, "bar_tree_pass_p256","L_bt_up_done","L_bt_bcast","L_bt_done")
 +2*n(ba, "L_bt_up_loop")+3*bar_recv_wc+3*bar_send_wc
 )
 bar_quiesce_wc=(
  n(ba, "bar_quiesce_axis_p256")
 +max(n(ba, "L_bq_pass2_col"), n(ba, "L_bq_fin_row","L_bq_pass2_row"))
 +n(ba, "L_bq_pass2")+bar_drain_tx_wc+2*bar_tree_pass_wc
 )
 res_rx_req_wc=n(ba, "res_rx_row_p256")
 res_rx_rep_wc=5+n(ba, "L_rrx_reply","L_rrx_done")
 res_tx_row_req_wc=n(ba, "res_tx_row_sched_p256")+3+7+n(ba, "L_rtxr_done")+wfe_iter_wc
 res_tx_row_rep_wc=n(ba, "res_tx_row_sched_p256")+3+n(ba, "L_rtxr_send","L_rtxr_done")+wfe_iter_wc
 res_relay_col_req_wc=n(ba, "res_relay_col_p256","L_rrel_go")
 res_relay_col_rep_wc=11+n(ba, "L_rrel_rep","L_rrel_go")
 res_tx_col_req_wc=n(ba, "res_tx_col_sched_p256")+5+7+n(ba, "L_rtxc_done")+wfe_iter_wc
 res_tx_col_rep_wc=n(ba, "res_tx_col_sched_p256")+5+n(ba, "L_rtxc_send","L_rtxc_done")+wfe_iter_wc
 res_net_per_cand_wc=2*(
  res_tx_col_req_wc+res_relay_col_req_wc+res_tx_row_req_wc+res_rx_req_wc
 +res_tx_col_rep_wc+res_relay_col_rep_wc+res_tx_row_rep_wc+res_rx_rep_wc
 +2*(rx_col_disp_wc+rx_row_disp_wc)+32*wfe_iter_wc
 )
 res_net_per_cand_ls64=2*(24+45)
 res_bar_drain_tx_wc=n(ba, "res_bar_drain_tx_p256")+(n(ba, "L_rbdt_col")-2)+n(ba, "L_rbdt_done")+wfe_iter_wc
 res_bar_send_wc=n(ba, "res_bar_send_p256")+(n(ba, "L_rbs_col")-2)+n(ba, "L_rbs_send")+wfe_iter_wc
 res_bar_recv_wc=n(ba, "res_bar_recv_p256")+(n(ba, "L_rbr_col")-2)+n(ba, "L_rbr_recv")+wfe_iter_wc
 res_bar_tree_pass_wc=(
  n(ba, "res_bar_tree_pass_p256","L_rbt_up_done","L_rbt_bcast","L_rbt_done")
 +2*n(ba, "L_rbt_up_loop")+3*res_bar_recv_wc+3*res_bar_send_wc
 )
 res_quiesce_wc=(
  n(ba, "res_quiesce_axis_p256")
 +max(n(ba, "L_rbq_p2_col"), n(ba, "L_rbq_fin_row","L_rbq_p2_row"))
 +n(ba, "L_rbq_done")+res_bar_drain_tx_wc+res_bar_tree_pass_wc+max(res_bar_tree_pass_wc, bar_tree_pass_wc)
 )
 res_bar_grp_per_node=4*res_quiesce_wc
 res_bar_grp_ls64=8*3*(ls64_extra(ba, "L_rbs_send")+ls64_extra(ba, "L_rbr_recv"))
 bar_mid_grp_per_node=2*bar_quiesce_wc+res_bar_grp_per_node+2*bar_tree_pass_wc
 bar_mid_grp_ls64=6*3*(ls64_extra(ba, "L_bs_send")+ls64_extra(ba, "L_br_recv"))+res_bar_grp_ls64
 bar_grp_per_node=4*bar_quiesce_wc+res_bar_grp_per_node+2*bar_tree_pass_wc
 bar_grp_ls64=10*3*(ls64_extra(ba, "L_bs_send")+ls64_extra(ba, "L_br_recv"))+res_bar_grp_ls64
 sw8_scan_wc=n(ba, "sw8_step_p256")+8*(n(ba, "L_sw8_loop")+n(ba, "L_sw8_next"))+n(ba, "L_sw8_tail")+n(ba, "L_sw8_done")
 sw8_hdr_ovh=n(ba, "L_sw8_fwd")+n(ba, "L_sw8_len_ok")
 sw8_fwd256_extra=sw8_hdr_ovh+16*n(ba, "L_sw8_u16")+1
 sw8_var_per_line=n(ba, "L_sw8_var")
 sw8_pkt256_stage_wc=3*sw8_scan_wc+sw8_fwd256_extra
 sw8_pkt1_stage_wc=3*sw8_scan_wc+sw8_hdr_ovh+sw8_var_per_line
 sw8_pkt2_stage_wc=3*sw8_scan_wc+sw8_hdr_ovh+2*sw8_var_per_line
 sw8_pkt257_stage_wc=3*sw8_scan_wc+sw8_hdr_ovh+257*sw8_var_per_line
 sw8_mb_scan_wc=n(ba, "sw8_step_p256")+n(ba, "L_sw8_mbcast")+8*(n(ba, "L_sw8_mb_loop")+n(ba, "L_sw8_mb_next"))+n(ba, "L_sw8_mb_tail")+n(ba, "L_sw8_mb_save")+n(ba, "L_sw8_done")
 sw8_marker_wave_core_wc=24*sw8_scan_wc+8*n(ba, "L_sw8_m_in")+16*sw8_mb_scan_wc+8*n(ba, "L_sw8_mb_out")
 sw8_ep_rx_disp_extra=n(ba, "L_sw8q_col_loop")+max(n(ba, "L_sw8q_c_col_v"), n(ba, "L_sw8q_c_col_res"))
 sw8_ep_marker_wc=n(ba, "sw8_quiesce_axis_p256")+n(ba, "L_sw8q_send_m")+n(ba, "L_sw8q_port_ok")+2*(n(ba, "L_sw8q_col_loop")+n(ba, "L_sw8q_c_wfe"))+n(ba, "L_sw8q_c_got_m")+n(ba, "L_sw8q_c_bar_res")+n(ba, "L_sw8q_done")
 _L=locals()
 _out={k: _L[k] for k in (
  "gfp_mul_wc","gfp_sqr_wc","gfp_sub_wc","gfp_inv_wc","yprep_frac_wc","ychain_per_lane_wc","ychain_const_wc","ychain_batch_wc","ychain_p0_wc","yprep_wc","ypipe_tx_pkt32_wc","ypipe_tx_pkt32_ls64","ypipe_pro_epi","ypipe_pkt32_wc","ypipe_pkt32_ls64","seed_send_wc","seed_send_ls64","seed_recv_wc","seed_recv_ls64","byd_per_y","byd_pro_epi","fwd_pro_epi","fwd_y_ovh","fwd_y_ls64","fwd_dp_hot_u0","fwd_dp_hot","fwd_dp_hot_sum","fwd_dp_wc_sum","fwd_dp_ls64_sum","bwd_pro_epi","bwd_y_ovh","bwd_pair_hot","bwd_pair_wc_arith","bwd_i2_cred1","bwd_i2_fold1","bwd_i2_fold2_step","bwd_pair_ls64","bwd_flush_stub_wrap","bwd_flush_stub_ls64","gate_no_retry","gate_wc","btx_512","btx_512_ls64","r1_512_hot","r1_512_ls64","r1_flush_stub_wrap","r1_flush_stub_ls64","hb_512_hot","hb_512_ls64_hot","hb_cold_enter_s1","hb_cold_full_init","hb_cold_step_miss","hb_cold_l1_s1","hb_cold_l1_s2","hb_cold_cand_wr","hb_cold_cand_skip","hb_cold_cand_hit","hb_cold_cand_hit_capfull","hb_cold_step_ls64","zva_loop_2048","tt_loop_64_fast","tt_slow64_extra","tt_pro_epi","tt_tail_wc","tc1_loop_32","tcb_loop_64_fast","tcb_slow64_extra","tcb_pro_epi","tcb_tail_wc","dtx_var_wc","dtx_var_ls64","dr1_var_wc","dr1_fl_wrap","dr1_var_ls64","dhb_var_hot_wc","dhb_var_ls64","txr_wrap","txc_wrap","dtxc_wrap","dtxr_wrap","wfe_iter_wc","rx_row_disp_wc","rx_col_disp_wc","bar_drain_tx_wc","bar_send_wc","bar_recv_wc","bar_send_pay_wc","bar_recv_pay_wc","extract_pass_wc","extract_ls64_wc","bar_tree_pass_wc","bar_quiesce_wc","res_quiesce_wc","res_bar_grp_per_node","res_bar_grp_ls64","res_net_per_cand_wc","res_net_per_cand_ls64","bar_mid_grp_per_node","bar_mid_grp_ls64","bar_grp_per_node","bar_grp_ls64","sw8_scan_wc","sw8_pkt256_stage_wc","sw8_pkt1_stage_wc","sw8_pkt2_stage_wc","sw8_pkt257_stage_wc","sw8_mb_scan_wc","sw8_marker_wave_core_wc","sw8_ep_rx_disp_extra","sw8_ep_marker_wc",
 )}
 _out["gfp_add_wc"]=gfp_add_c
 return _out
def fixed_layout() -> Dict[str, object]:
 tbl_bytes=((P_X // 2)*ROWS_STD+M_X*ROWS_STD+M_X*ROWS_COMB)*64
 seed_segs_per_node=G_GRP*SEGS_PER_GRP
 regions=[
  ("HH_TABLE",     0x0000_0000_0000_0000, (HH_BKTS+PROBE_CAP)*64),
  ("CAND_BUF",     0xF841_0000_0000_0000, CAND_CAP*128),
  ("REQ_BUF",      0xF8C1_0000_0000_0000, REQ_CAP_NODE*128),
  ("TABLES",       0xFB42_0000_0000_0000, tbl_bytes),
  ("HOP1_STAGE",   0xFFB0_0000_0000_0000, SIDE*32768),
  ("HOP2_STAGE",   0xFFB8_0000_0000_0000, SIDE*32768),
  ("PHASE0_BUF",   0xFFC0_0000_0000_0000, P0_RECV_CAP*64),
  ("HOP1_PTRS",    0xFFC8_0000_0000_0000, SIDE*8),
  ("HOP2_PTRS",    0xFFC8_0080_0000_0000, SIDE*8),
  ("SEED_ARCHIVE", 0xFFC8_0100_0000_0000, seed_segs_per_node*128),
  ("SCRATCH_CODE", 0xFFC9_0000_0000_0000, 1 << 28),
  ("PORT_MMIO",    0xFFC9_1000_0000_0000, 0x1000),
  ("HW_FIFOS",     0xFFC9_1000_0000_1000, 107_008),
 ]
 regions_sorted=sorted(regions, key=lambda t: t[1])
 prev_end=0
 for name, start, size in regions_sorted:
  assert start % 64 == 0 and size > 0
  assert start >= prev_end, f"Overlap at {name}: {hex(start)} < {hex(prev_end)}"
  end=start+size
  assert end <= (1 << 64), f"Region {name} exceeds 2^64!"
  prev_end=end
 per_node_bytes=sum(sz for _, _, sz in regions)
 cluster_bytes=N_NODES*per_node_bytes
 node_l2_lo, node_l2_hi=log2_enclosure(F(per_node_bytes))
 clus_l2_lo, clus_l2_hi=log2_enclosure(F(cluster_bytes))
 return {
  "regions": [(nm, hex(st), sz) for nm, st, sz in regions],
  "per_node_bytes": per_node_bytes, "per_node_log2_hi": node_l2_hi,
  "cluster_bytes": cluster_bytes, "cluster_log2_lo": clus_l2_lo, "cluster_log2_hi": clus_l2_hi,
  "fits_in_64bit": True,
 }
def compute_certificate(base_dir: str) -> Dict[str, object]:
 cnt=parse_kernel_counts(base_dir)
 lay=fixed_layout()
 assert Y_TOT_FULL < (1 << 52), "u_tot must fit in 52 bits"
 assert G_GRP*SEGS_PER_GRP < (1 << 32), "seg_idx must fit strictly in 32 bits"
 B_p0=(P+(1 << D_STAR_BITS)-1) // (1 << D_STAR_BITS)
 q_p0_lb=F(1, B_p0)-F(2, R*B_p0)-F(2, R)
 p0_cross_pairs=(P0_CHAINS_TOT*(P0_CHAINS_TOT-1) // 2)*P0_CHAIN_LEN*P0_CHAIN_LEN
 mu_p0_lb=F(p0_cross_pairs)*q_p0_lb
 q_p0_max=F(2*(1 << D_STAR_BITS), R)
 mu_p0_ub=F(p0_cross_pairs)*q_p0_max
 r_pair_adj=F(R, R-1)
 var_p0_3ch=F(P0_CHAINS_TOT*(P0_CHAIN_LEN ** 2)*(P0_PTS_TOT ** 2), 1)*(q_p0_max ** 2)
 var_p0_2ch=F((P0_CHAINS_TOT ** 2)*(P0_CHAIN_LEN ** 4), 2)*r_pair_adj*(q_p0_max ** 2)
 var_p0_ub=mu_p0_ub+var_p0_3ch+var_p0_2ch
 delta_p0_reuse=var_p0_3ch+2*var_p0_2ch
 p0_target=P0_TAKE+P0_RECV_SLACK+2
 assert mu_p0_lb > p0_target, f"mu_p0_lb={float(mu_p0_lb)} <= target={p0_target}"
 delta_p0_count=var_p0_ub/((mu_p0_lb-p0_target) ** 2)
 q_p0_node_ub=F(2*(1 << (256-72)), R)
 p0_node_mean=F(P0_PTS_TOT)*q_p0_node_ub
 p0_node_var=p0_node_mean+F(P0_CHAINS_TOT*(P0_CHAIN_LEN ** 2), 1)*r_pair_adj*(q_p0_node_ub ** 2)
 E_p0_ovf=mu_p0_ub*(p0_node_var/((F(P0_RECV_CAP-2*P0_CHAIN_LEN)-p0_node_mean) ** 2))
 delta_p0_recv_loss=E_p0_ovf/F(P0_RECV_SLACK)
 E_bad_C=F(P0_PTS_TOT ** 4)*q_p0_max/F(R)
 E_bad_C_shared=F(64*(P0_PTS_TOT ** 6), 1)*q_p0_max/F(R*R)
 E_bad_C2=E_bad_C+E_bad_C*E_bad_C+E_bad_C_shared
 p_sid_C=E_bad_C2/F((1 << 18) ** 2, 1)
 E_bad_other=(
  F(16)*(mu_p0_ub ** 4)/F(R)+F(16)*(mu_p0_ub ** 3)/F(R)
 +F(64)*(mu_p0_ub ** 3)/F(R)+F(64)*(mu_p0_ub ** 2)/F(R)
 +F(20)*(mu_p0_ub ** 2)/F(R)+F(5*P0_PTS_TOT*P0_PTS_TOT, R)
 +F(2)*mu_p0_ub/F(R)
 )
 p_sid_other=E_bad_other/F(1 << 17)
 delta_p0_sidon=p_sid_C+p_sid_other
 delta_p0_bin3=(
  F(P0_PTS_TOT*(P0_PTS_TOT-1)*(P0_PTS_TOT-2), 6)*(q_p0_max ** 2)
 +F(P0_CHAINS_TOT*P0_CHAIN_LEN*(P0_CHAIN_LEN-1)*P0_PTS_TOT, 2)*r_pair_adj*(q_p0_max ** 2)
 +F(P0_CHAINS_TOT*P0_CHAIN_LEN*(P0_CHAIN_LEN-1), 2)*q_p0_max
 )
 p_rej_r_once=F(R256-R+1, R256)
 p_rej_p_once=F(EPS+1, R256)
 delta_p0_rej=F(3*P0_CHAINS_TOT)*(p_rej_r_once ** T_REJ)
 delta_phase0=delta_p0_count+delta_p0_reuse+delta_p0_recv_loss+delta_p0_bin3+delta_p0_sidon+delta_p0_rej
 width_192_ub=(P+(1 << 192)-1) // (1 << 192)
 width_128_ub=(P+(1 << 128)-1) // (1 << 128)
 width_64_ub=(P+(1 << 64)-1) // (1 << 64)
 B_bad_0=BAD0_RESIDUES*(1 << KEY0_BITS)*width_192_ub
 B_bad_1=BAD1_RESIDUES*(1 << (128-GUARD1_BITS))*width_128_ub
 B_bad_2=BAD2_RESIDUES*(1 << (64-GUARD2_BITS))*width_64_ub
 B_bad_tot=B_bad_0+B_bad_1+B_bad_2
 mu_bad_f=F((R-1)*B_bad_tot, P)
 eps_bad_f=F(1, 1 << 20)
 delta_bad_f=F(2)/(eps_bad_f*eps_bad_f*mu_bad_f)
 _eb_rhs=(F(1)+eps_bad_f)*mu_bad_f
 E_bad_ub=(_eb_rhs.numerator // _eb_rhs.denominator)+2
 E_good_lb=R-E_bad_ub
 eta_guard=F(E_bad_ub, R)
 E_good_cond_lb=E_good_lb-8
 L2_SLICE_UB=(1 << 28)+BAD2_RESIDUES
 L2_SLICE_IN=(1 << 28)-BAD2_RESIDUES
 L2_SUB_UB=(1 << GUARD2_BITS)+BAD2_RESIDUES
 L1_SUB_UB=(1 << GUARD1_BITS)+BAD1_RESIDUES
 w_bot_g0_exp=(((45+2*BAD0_RESIDUES)*P+(1 << 192)-1) // (1 << 192))+4
 w_174_exp=(((1 << GUARD0_BITS)+BAD0_RESIDUES)*P+(1 << 192)-1) // (1 << 192)+4
 w_164_exp=(((1 << 28)+BAD0_RESIDUES)*P+(1 << 192)-1) // (1 << 192)+4
 w_cand_exp=L2_EXP_WIDTH*L1_SUB_UB*w_bot_g0_exp
 w_l144_exp=L2_SUB_UB*L1_SUB_UB*w_174_exp
 w_l1_exp=L2_SUB_UB*L1_SUB_UB*w_164_exp
 w_node_exp=L2_SLICE_UB*(1 << 64)*w_164_exp
 W0_BKT_SCALE=1 << (W0_BITS-48)
 assert W0_BKT_SCALE == 65536
 def v_count_L_bkts(L: int) -> int:
  return ((L*W0_BKT_SCALE+K_HH-1) // K_HH)*L2_SUB_UB*L1_SUB_UB*w_164_exp
 w_1bkt_v_ub=v_count_L_bkts(1)
 q_key_f_approx=F(2*w_cand_exp, P-1)
 q_key_det=F(2*w_cand_exp, R)
 q_node_cond_det=F(2*w_node_exp, E_good_cond_lb)
 bkt_mass_pass_cond=F(N_BKTS_TOT*2*w_1bkt_v_ub, E_good_cond_lb)
 bkt_mass_pass_uncond=F(N_BKTS_TOT*2*w_1bkt_v_ub, R)
 eps_hash=F(1, 1 << 20)
 def q_L_eff(L: int) -> F:
  return (F(1)+eps_hash)*F(v_count_L_bkts(L), P)
 def p_heavy_fixed_b(L: int) -> F:
  mu_S=F((R-1)*v_count_L_bkts(L), P)
  return F(2)/(eps_hash*eps_hash*mu_S)
 p_pair_lb=F(2*E_good_cond_lb, R*R)*F(R-3, R-1)
 p_pair_ub=F(2, R)
 cross_pool_coh_pairs=(N_POOLS*(N_POOLS-1) // 2)*COHS_PER_POOL*COHS_PER_POOL
 same_pool_coh_pairs=N_POOLS*(COHS_PER_POOL*(COHS_PER_POOL-1) // 2)
 L_coh_y=SEGS_PER_GRP*L_SEG
 Gamma_unit=(
  cross_pool_coh_pairs*M_COH_LEAVES*M_COH_LEAVES
 +same_pool_coh_pairs*(M_COH_LEAVES*(M_COH_LEAVES-2) // 2)
 )*L_coh_y*L_coh_y
 r_adj=F(R*R, (R-1)*(R-1))
 mu_unit_lb=F(Gamma_unit)*p_pair_lb
 b12_1_unit=F(8*Gamma_unit*(S_MAX // G_GRP)*L_SEG_LEAVES, 1)*(p_pair_ub ** 2)
 b2_2_unit=F(2*Gamma_unit*L_SEG_LEAVES*L_SEG_LEAVES)*(p_pair_ub ** 2)*r_adj
 _Q=1 << 64
 _SC=1 << 80
 _mu_u_q=(mu_unit_lb.numerator << 64) // mu_unit_lb.denominator
 _b_tail_max=b12_1_unit*(G_GRP ** 3)+b2_2_unit*(G_GRP ** 2)
 _b_tail_sc=(_b_tail_max.numerator*_SC+_b_tail_max.denominator-1) // _b_tail_max.denominator
 ps_int: List[int]=[_SC]
 for g in range(1, G_GRP+1):
  X=_mu_u_q*(g*g)
  S=_Q
  term=_Q
  for k in range(1, 55):
   term=((term*X) >> 64) // k
   if term == 0:
    break
   S += term
  cs_sc=((_Q*_SC+S-1) // S)+_b_tail_sc
  ps_int.append(_SC if cs_sc >= _SC else cs_sc)
 for g in range(1, G_GRP+1):
  assert ps_int[g] <= ps_int[g-1]
 p_no_coll_full=F(ps_int[G_GRP], _SC)
 Gamma_tot=Gamma_unit*G_GRP*G_GRP
 mu_g_full_lb=F(Gamma_tot)*p_pair_lb
 mu_ub=F(Gamma_tot)*p_pair_ub
 # Exact Abel-summation T1+T2 convolution over L_LAG sub-groups (finer dt_sub=2,500)
 w_d0_in=(L2_SLICE_IN*P) // (1 << 64)-2
 w_d0_ub=(L2_SLICE_UB*P+(1 << 64)-1) // (1 << 64)+2
 w_164_in=(((1 << 28)-BAD0_RESIDUES)*P) // (1 << 192)-4
 w_d01_in=L2_SLICE_IN*(1 << 64)*w_164_in
 w_d01_ub=w_node_exp
 assert w_d0_in > 0 and w_d01_in > 0
 pass_d0=F(SIDE*2*w_d0_ub, R)
 pass_d01=F(N_NODES*2*w_d01_ub, R)
 eps_fl=F(1, 1 << 20)
 mu_f_d0_in=F((R-1)*w_d0_in, P)
 mu_f_d0_ub=F((R-1)*w_d0_ub, P)
 mu_f_d01_in=F((R-1)*w_d01_in, P)
 mu_f_d01_ub=F((R-1)*w_d01_ub, P)
 p_bad_f_d0=F(2)/(eps_fl*eps_fl*mu_f_d0_in)+F(2)/(eps_fl*eps_fl*mu_f_d0_ub)
 p_bad_f_d01=F(2)/(eps_fl*eps_fl*mu_f_d01_in)+F(2)/(eps_fl*eps_fl*mu_f_d01_ub)
 q_d0_in=(F(1)-eps_fl)*F((R-1)*w_d0_in, P*R)
 q_d0_ub=(F(1)+eps_fl)*F((R-1)*w_d0_ub, P*R)
 q_d01_in=(F(1)-eps_fl)*F((R-1)*w_d01_in, P*R)
 q_d01_ub=(F(1)+eps_fl)*F((R-1)*w_d01_ub, P*R)
 n_sib_pairs=(2*M_X)*(2*M_X-1) // 2
 r_d0_in=F(w_d0_in, P)
 r_d01_in=F(w_d01_in, P)
 E_B_d0=F(n_sib_pairs)*(r_d0_in*r_d0_in+F(2, R)*r_d0_in)
 E_B_d01=F(n_sib_pairs)*(r_d01_in*r_d01_in+F(2, R)*r_d01_in)
 theta_d0=F(1, 28)*F(2*M_X)*q_d0_in
 alpha_bad_rows=F(1, 24)
 theta_d01=F(1, 1000)*F(2*M_X)*q_d01_in
 p_sib_d0_1node=E_B_d0/theta_d0
 p_sib_d0_col=p_sib_d0_1node/alpha_bad_rows
 p_sib_d01_col=E_B_d01/theta_d01
 L_SEG_NODE=L_SEG*2*M_X
 p_zero_seg_node=F(L_SEG*(2*M_X+1), R)
 p_1_seg_lb=(
  (F(1)-F(1, 28))*F(L_SEG_NODE)*q_d0_in
 -F(L_SEG_NODE*L_SEG_NODE, 2)*F(R, R-1)*(q_d0_ub*q_d0_ub)
 -p_zero_seg_node
 )
 assert p_1_seg_lb > 0
 fl_thr=BLK_RECS-1
 def _chern_lt_512(mu: F) -> F:
  if mu <= fl_thr:
   return F(1)
  return min(F(1), cfs(((mu/F(fl_thr)) ** fl_thr)*exp_neg_upper(mu-F(fl_thr), 40, 10**100), 10**24))
 n_good_rows=((SIDE-1)*(alpha_bad_rows.denominator-alpha_bad_rows.numerator)) // alpha_bad_rows.denominator
 p_2_seg_base=(
  F(L_SEG_NODE)*q_d01_in
 -F(L_SEG_NODE*L_SEG_NODE, 2)*F(R, R-1)*(q_d01_ub*q_d01_ub)
 -p_zero_seg_node
 )
 dt_sub=2_500
 assert SEGS_PER_GRP % dt_sub == 0
 sub_per_grp=SEGS_PER_GRP // dt_sub
 p_2_sub_base=F(dt_sub)*p_2_seg_base-F((dt_sub*L_SEG_NODE) ** 2, 2)*(q_d01_ub*q_d01_ub)
 p_prior_ub_sub=F(dt_sub*L_SEG_NODE)*q_d01_ub
 # Precompute Hop-1 Chernoff tail p1_sub[s] for s sub-blocks (s=0..L_LAG*sub_per_grp)
 max_subs=L_LAG*sub_per_grp
 p1_sub: List[F]=[F(1)]*(max_subs+1)
 for s in range(1, max_subs+1):
  if p1_sub[s-1] <= F(1, 10**24):
   p1_sub[s]=p1_sub[s-1]
   continue
  mu_s=floor_frac_at_scale(F(s*dt_sub)*p_1_seg_lb, 10**12)
  p1_sub[s]=min(p1_sub[s-1], _chern_lt_512(mu_s))
 p1_grp=[p1_sub[t*sub_per_grp] for t in range(L_LAG+1)]
 # Precompute Stage-2 Chernoff tail p2_grp[t1] (t1=1..L_LAG) using L_rem = L_LAG - t1 sub-groups
 _SC_24=10**24
 _p1_sub_int=[(p.numerator*_SC_24+p.denominator-1) // p.denominator for p in p1_sub]
 _base_r=F(n_good_rows)*p_2_sub_base
 _base_int=(_base_r.numerator*_SC_24) // _base_r.denominator
 _prior_int=(p_prior_ub_sub.numerator*_SC_24+p_prior_ub_sub.denominator-1) // p_prior_ub_sub.denominator
 _pen_r=F(SIDE)*F(dt_sub*L_SEG)*theta_d01
 _pen_int=(_pen_r.numerator*_SC_24+ _pen_r.denominator-1) // _pen_r.denominator
 p2_grp: List[F]=[F(1)]*(L_LAG+1)
 mu_fl_2_by_t1: List[F]=[F(0)]*(L_LAG+1)
 for t1 in range(1, L_LAG):
  b_tot=(L_LAG-t1)*sub_per_grp
  mu2_int=0
  for b_sub in range(1, b_tot):
   pf_i=_p1_sub_int[b_tot-b_sub]
   if pf_i >= _SC_24:
    continue
   one_m_pr=_SC_24-(b_sub-1)*_prior_int
   if one_m_pr <= 0:
    continue
   eff_i=(_base_int*one_m_pr) // _SC_24-_pen_int
   if eff_i > 0:
    mu2_int += (eff_i*(_SC_24-pf_i)) // _SC_24
  mu_fl_2_by_t1[t1]=F(mu2_int // 10**12, 10**12)
  p2_grp[t1]=_chern_lt_512(mu_fl_2_by_t1[t1])
 # Enforce exact monotonicity of p2_grp (non-decreasing, p2_grp[L_LAG]=1)
 for t1 in range(L_LAG-1, 0, -1):
  if p2_grp[t1] > p2_grp[t1+1]:
   p2_grp[t1]=p2_grp[t1+1]
 for t1 in range(1, L_LAG):
  assert p2_grp[t1] <= p2_grp[t1+1]
  assert p1_grp[t1] <= p1_grp[t1-1]
 # Abel summation by parts: Pr[T1 > L_LAG or B2*(T1) | f] <= p2[1] + sum_{t=1}^{L_LAG-1} p1[t]*(p2[t+1]-p2[t])
 p_conv_12=p2_grp[1]+sum(p1_grp[t]*(p2_grp[t+1]-p2_grp[t]) for t in range(1, L_LAG))
 mu_fl_1=floor_frac_at_scale(F(18*SEGS_PER_GRP)*p_1_seg_lb, 10**12)
 mu_fl_2=mu_fl_2_by_t1[18]
 delta_flush_1leaf=cfs(
  pass_d0*(p_bad_f_d0+p_sib_d0_1node)
 +pass_d01*(p_bad_f_d0+p_bad_f_d01+p_sib_d0_col+p_sib_d01_col+p_conv_12),
  10**24,
 )
 fl_unit=F(2*Gamma_unit)*p_pair_ub*delta_flush_1leaf
 _fl_num, _fl_den=fl_unit.numerator*_SC, fl_unit.denominator
 ps_lag_int: List[int]=[_SC]*(L_LAG+1)
 fl_int: List[int]=[0]*(L_LAG+1)
 ps_eff_int: List[int]=[_SC]*(L_LAG+1)
 for g in range(L_LAG+1, G_GRP):
  k_fl=g-L_LAG
  fl_g_sc=(_fl_num*(k_fl*k_fl)+_fl_den-1) // _fl_den
  pl_g_sc=ps_int[k_fl]
  pe_g_sc=pl_g_sc+fl_g_sc
  ps_lag_int.append(pl_g_sc)
  fl_int.append(fl_g_sc)
  ps_eff_int.append(_SC if pe_g_sc >= _SC else pe_g_sc)
 assert all(a+b <= _SC for a, b in zip(ps_lag_int, fl_int))
 sum_ps=F(sum(ps_eff_int), _SC)
 sum_ps_mid=F(sum(ps_eff_int[:-1]), _SC)
 sum_ps_lag=F(sum(ps_lag_int), _SC)
 ps_eff_last=F(ps_eff_int[G_GRP-1], _SC)
 max_flush_prob_g=F(max(fl_int), _SC)
 E_factor=sum_ps/F(G_GRP)
 E_inc_open=F(S_MAX, 2)*E_factor
 load_slot_asymp=F(S_MAX, 2)*q_L_eff(1 << 20)/F(1 << 20)
 assert load_slot_asymp < F(1, 2), f"load_slot_asymp={float(load_slot_asymp)}"
 delta_probe_fixed=F(0)
 L_cur=PROBE_CAP
 n_probe_scales=0
 while L_cur <= HH_BKTS:
  L_hi=min(512, L_cur+3) if L_cur < 512 else min(HH_BKTS, (5*L_cur) // 4)
  n_probe_scales += 1
  q_hi=q_L_eff(L_hi)
  v_hi_ratio=F(v_count_L_bkts(L_hi), P)
  mu_hi=F(S_MAX)*q_hi
  p_hvy=p_heavy_fixed_b(L_hi)
  use_det_c12=(2*L_cur-2 > 4*L_SEG_LEAVES+mu_hi)
  if use_det_c12:
   k_need=2*L_cur-2-2*L_SEG_LEAVES
   p_win_extra=F(0)
  else:
   k_need=2*L_cur-2
   p_win_extra=(
    F(2*(M_COH_LEAVES-1), 1)*(F(v_count_L_bkts(L_hi), P-1)+F(2, E_good_cond_lb))
   +F(2*L_SEG_LEAVES)*F(2*v_count_L_bkts(L_hi), R)*r_adj
   )
  assert mu_hi < k_need
  pair_prob_seg=F(2, R-1)*v_hi_ratio+v_hi_ratio*v_hi_ratio
  sum_seg_pairs=F(C_SEG_TOT*L_SEG_LEAVES*(L_SEG_LEAVES-1), 2)*pair_prob_seg
  rho=cfs(mu_hi/F(k_need), 10**12)
  assert rho < 1
  alpha_ub=cfs(rho*exp_pos_upper(F(1)-rho, 18), 10**9)
  assert alpha_ub < 1
  p_bern=F(1)
  base_p=alpha_ub
  rem_e=min(k_need, 1024)
  while rem_e > 0:
   if rem_e & 1:
    p_bern=cfs(p_bern*base_p, 10**30)
   rem_e >>= 1
   if rem_e > 0:
    base_p=cfs(base_p*base_p, 10**30)
  b_chern_fixed_b=p_hvy+sum_seg_pairs+p_bern
  gap=F(k_need)-mu_hi
  b_cheb_fixed_b=p_hvy+(mu_hi+2*sum_seg_pairs)/(gap*gap)
  scale_bound=p_win_extra+bkt_mass_pass_cond*min(b_chern_fixed_b, b_cheb_fixed_b)
  delta_probe_fixed += cfs(scale_bound, 10**24)
  if L_hi == HH_BKTS:
   break
  L_cur=L_hi+1
 R_DET_CAND=2*M_COH_LEAVES*M_COH_LEAVES
 K_c=CAND_CAP-1-R_DET_CAND
 assert K_c > 0
 K_c4=K_c // 4
 K_c2=K_c-2*K_c4
 q_node_det=F(2*w_node_exp, R)
 pass_h=F(N_NODES*2*w_node_exp, E_good_cond_lb)
 r_1=F(R, R-1)
 r_6=F(2, R-6)
 E_cand_own=(
  F(2*L_SEG_LEAVES*S_MAX)*q_key_det
 +F(2*L_SEG_LEAVES*L_SEG_LEAVES)*(q_key_f_approx+r_6)
 )
 E_cand_ss=(
  F(C_SEG_TOT*L_SEG*M_COH_LEAVES*(M_COH_LEAVES-1), 2)*q_node_det*(q_key_f_approx+F(2, R))
 +F(C_SEG_TOT*L_SEG_LEAVES*(L_SEG_LEAVES-1), 2)*q_node_det*q_key_det*r_adj
 )
 E_cand_x2=(
  (F(S_MAX*S_MAX, 2)*q_node_det*q_key_det) ** 2
 +F(S_MAX ** 3*L_SEG_LEAVES)*q_node_det*(q_key_det ** 2)
 +F(S_MAX*S_MAX*M_COH_LEAVES*M_COH_LEAVES, 2)*q_node_det*q_key_det
 +F(S_MAX*S_MAX*L_SEG_LEAVES*L_SEG_LEAVES)*q_node_det*(q_key_det ** 2)*r_1
 )
 delta_cand_fixed=E_cand_own/F(K_c4)+pass_h*(E_cand_ss/F(K_c4)+E_cand_x2/F(K_c2*K_c2))
 R_DET_REQ=8*M_X*M_COH_LEAVES
 K_r=REQ_CAP_NODE-1-R_DET_REQ
 assert K_r > 0
 K_r4=K_r // 4
 K_r2=K_r-2*K_r4
 E_req_own=(
  F(2*L_SEG_NODE*S_MAX+2*LEAVES_PER_NODE_FULL*L_SEG_LEAVES)*q_key_det
 +F(4*L_SEG_NODE*L_SEG_LEAVES)*(q_key_f_approx+r_6)
 )
 E_req_ss=(
  F(LEAVES_PER_NODE_FULL*M_COH_LEAVES)*(q_key_f_approx+F(2, R))
 +F(LEAVES_PER_NODE_FULL*L_SEG_LEAVES)*q_key_det*r_adj
 )
 E_req_x2=(
  (F(LEAVES_PER_NODE_FULL*S_MAX)*q_key_det) ** 2
 +F(LEAVES_PER_NODE_FULL*L_SEG_NODE*S_MAX*S_MAX+3*(LEAVES_PER_NODE_FULL ** 2)*S_MAX*L_SEG_LEAVES, 1)*(q_key_det ** 2)
 +F(2*LEAVES_PER_NODE_FULL*S_MAX*M_COH_LEAVES*M_COH_LEAVES)*q_key_det
 +F(4*LEAVES_PER_NODE_FULL*S_MAX*L_SEG_LEAVES*L_SEG_LEAVES)*(q_key_det ** 2)*r_1
 )
 delta_req_fixed=F(2)*(E_req_own/F(K_r4)+E_req_ss/F(K_r4)+E_req_x2/F(K_r2*K_r2))
 delta_res_blk_coll=F(2)*(
  F(2*M_X-1)*(q_key_f_approx+r_6)
 +F(2*M_X*(RES_BLK_STEPS-1), 1)*q_key_det*r_adj
 )
 delta_cap_fixed=delta_probe_fixed+delta_cand_fixed+delta_req_fixed+delta_res_blk_coll
 delta_cap_tot=mu_ub*delta_cap_fixed
 n_batches_tot=N_NODES*(Y_TOT_FULL // B_Y)
 delta_rej_main=(
  F(3)*(p_rej_p_once ** T_REJ)
 +F(3*C_SEG_TOT)*(p_rej_r_once ** T_REJ)
 +F(n_batches_tot)*(p_rej_p_once ** T_REJ)
 )
 delta_zero_batch=F(2*S_MAX, R)
 delta_fail_det=cfs(delta_phase0+delta_cap_tot+delta_rej_main+delta_zero_batch+delta_bad_f, 10**24)
 delta_tot=p_no_coll_full+delta_fail_det
 lo_run=F(1)-delta_tot
 assert lo_run > F(999, 1000), f"lo_run too low: {float(lo_run)}"
 R128=1 << 128
 need_num=SUCCESS_TARGET.numerator*R128*lo_run.denominator
 need_den=SUCCESS_TARGET.denominator*lo_run.numerator
 K_gate=(need_num+need_den-1) // need_den
 p_gate=F(K_gate, R128)
 assert p_gate*lo_run >= SUCCESS_TARGET
 assert F(K_gate-1, R128)*lo_run < SUCCESS_TARGET
 p_efold=F(1, 2)+F(64*EPS, R)
 p_thm1_indep=F(1, 4)+F(16*EPS, R)
 p_i2_cred1=F((1 << (256-(64-D_STAR_BITS)))+EPS, P-1)+F(4, R)
 p_i2_f1=F(1, 2)+F(16*EPS, R)
 p_i2_f2=F(16*EPS, R)
 fwd_all_dp_exp=F(cnt["fwd_dp_hot_sum"])+12*(8*p_efold+8*p_thm1_indep)
 bwd_pair_exp=(
  F(cnt["bwd_pair_hot"])
 +12*p_thm1_indep
 +F(2)
 +cnt["bwd_i2_cred1"]*p_i2_cred1
 +cnt["bwd_i2_fold1"]*p_i2_f1
 +cnt["bwd_i2_fold2_step"]*p_i2_f2
 )
 inst_fwd_per_inc=(
  fwd_all_dp_exp+cnt["fwd_y_ovh"]+F(cnt["fwd_pro_epi"], B_Y)
 )/M_X
 inst_bwd_per_inc=(bwd_pair_exp*P_X+cnt["bwd_y_ovh"]+F(cnt["bwd_pro_epi"], B_Y))/M_X
 rcb_dbl_wc=3*cnt["gfp_sqr_wc"]+10*cnt["gfp_mul_wc"]+28*cnt["gfp_sub_wc"]+167
 rcb_add_wc=14*cnt["gfp_mul_wc"]+35*cnt["gfp_sub_wc"]+160
 assert rcb_dbl_wc == 1_996 and rcb_add_wc == 2_288
 k_by=B_Y.bit_length()-1
 assert (1 << k_by) == B_Y
 seg_tree_wc=k_by*cnt["ychain_const_wc"]+(B_Y-1)*(cnt["ychain_per_lane_wc"]+16)+k_by*32
 seg_init_wc=(
  3*256*(rcb_dbl_wc+rcb_add_wc)+rcb_add_wc+2_000+k_by*rcb_dbl_wc
 +cnt["gfp_inv_wc"]+(5*(k_by+2))*cnt["gfp_mul_wc"]+5_000+seg_tree_wc+6*B_Y+32
 )
 leader_per_Y=(
  F((BATCHES_PER_SEG-1)*cnt["ychain_batch_wc"], L_SEG)+F(cnt["yprep_wc"])
 +F(cnt["ypipe_tx_pkt32_wc"]+cnt["wfe_iter_wc"], YPKT)+F(seg_init_wc, L_SEG)
 )
 per_Y_per_inc=(
  F(cnt["gfp_inv_wc"]+cnt["byd_pro_epi"]+256, B_Y*M_X)
 +F(F(cnt["ypipe_pkt32_wc"]+2*cnt["wfe_iter_wc"], YPKT)+F(cnt["ypipe_pro_epi"], B_Y), M_X)
 +leader_per_Y/(K_COH*M_X)
 )
 inst_leaf_hot=inst_fwd_per_inc+inst_bwd_per_inc+per_Y_per_inc
 r1_fl_wc=max(cnt["r1_flush_stub_wrap"], cnt["dr1_fl_wrap"])
 hop1_sched_per_blk=cnt["txc_wrap"]+cnt["rx_col_disp_wc"]+2*cnt["wfe_iter_wc"]
 hop2_sched_per_blk=cnt["txr_wrap"]+cnt["rx_row_disp_wc"]+2*cnt["wfe_iter_wc"]
 xport_hot_per_rec=(
  F(cnt["bwd_flush_stub_wrap"]+cnt["btx_512"]+hop1_sched_per_blk, BLK_RECS)
 +F(cnt["r1_512_hot"], BLK_RECS)
 +F(r1_fl_wc+cnt["btx_512"]+hop2_sched_per_blk, BLK_RECS)
 +F(cnt["hb_512_hot"], BLK_RECS)
 )
 C_PROBE_MAX=cnt["hb_cold_enter_s1"]+cnt["hb_cold_full_init"]+PROBE_CAP*cnt["hb_cold_step_miss"]
 L_WIN_OWN=2*L_SEG_LEAVES+PROBE_CAP
 w_own_prox_v=v_count_L_bkts(L_WIN_OWN+PROBE_CAP)
 p_own_prox=(
  F(M_COH_LEAVES-1)*(F(2*w_own_prox_v, P-1)+F(2, R))
 +F(L_SEG_LEAVES)*F(2*w_own_prox_v, R)*r_adj
 +F(2*L_SEG*M_X, R)
 )
 p_own_run_uncond=F(0)
 L_wcur=L_WIN_OWN
 while L_wcur <= HH_BKTS:
  L_whi=min(HH_BKTS, (5*L_wcur) // 4)
  q_whi=q_L_eff(L_whi)
  v_whi=F(v_count_L_bkts(L_whi), P)
  mu_whi=F(S_MAX)*q_whi
  k_wneed=2*L_wcur-L_SEG_LEAVES
  assert mu_whi < k_wneed
  gap_w=F(k_wneed)-mu_whi
  pair_w=F(2, R-1)*v_whi+v_whi*v_whi
  sum_pairs_w=F(C_SEG_TOT*L_SEG_LEAVES*(L_SEG_LEAVES-1), 2)*pair_w
  p_w_cheb=p_heavy_fixed_b(L_whi)+(mu_whi+2*sum_pairs_w)/(gap_w*gap_w)
  p_own_run_uncond += cfs(bkt_mass_pass_uncond*p_w_cheb, 10**24)
  if L_whi == HH_BKTS:
   break
  L_wcur=L_whi+1
 # Finite-window Poissonization + Spitzer-Renewal bad events on I_W = [b*-47, b*+46] (M_W = 94)
 M_W=2*PROBE_CAP
 v_mw_r=F(v_count_L_bkts(M_W), P)
 p_heavy_mw=bkt_mass_pass_uncond*F(M_W)*p_heavy_fixed_b(1)
 p_dupseg_mw=bkt_mass_pass_uncond*F(C_SEG_TOT*L_SEG_LEAVES*(L_SEG_LEAVES-1), 2)*(F(2, R-1)*v_mw_r+v_mw_r*v_mw_r)
 eps_pois=F(1, 1 << 25)
 q_pois_1=(F(1)+eps_pois)*exp_neg_upper(eps_pois, 40, 10**60)
 assert q_pois_1 < 1
 C_SEG_GRP=N_COH*SEGS_PER_GRP
 p_pois_under=exp_neg_upper(F(C_SEG_GRP)*(F(1)-q_pois_1), 40, 10**60)
 assert p_pois_under < F(1, 10**30)
 p_spitzer_bad_uncond=cfs(delta_probe_fixed+p_heavy_mw+p_dupseg_mw+p_pois_under+F(S_MAX, R), 10**24)
 w_1bkt_es_num=2*w_1bkt_v_ub+2*B_Y*M_X
 Delta_ES=F(2*PROBE_CAP*L_SEG_LEAVES*C_PROBE_MAX*w_1bkt_es_num, R)
 Delta_ES_steps=F(2*PROBE_CAP*L_SEG_LEAVES*PROBE_CAP*w_1bkt_es_num, R)
 q1_eff=q_L_eff(1)
 L_EXACT=20
 cold_probe_sum_insns=F(0)
 cold_probe_sum_steps=F(0)
 es_total_slack_insns=F(0)
 es_total_slack_steps=F(0)
 L_GRP_LEAVES=S_MAX // G_GRP
 _SC_P=10**24
 _SC_18=10**18
 _SC_12=10**12
 def _exp_neg_lo_24(x_num: int, x_den: int) -> int:
  if x_num == 0:
   return _SC_P
  k=0
  a, b=x_num, x_den
  while 2*a > b:
   b <<= 1
   k += 1
  num, den=1, 1
  for j in range(25, 0, -1):
   bj=b*j
   num=den*bj-num*a
   den=den*bj
  assert num >= 0
  q=(num*_SC_P) // den
  for _ in range(k):
   q=(q*q) // _SC_P
  return q
 def _exp_pos_hi_18(x_num: int, x_den: int) -> int:
  assert 0 <= x_num <= x_den
  num, den=21, 19
  for j in range(18, 0, -1):
   bj=x_den*j
   num=den*bj+num*x_num
   den=den*bj
  return (num*_SC_18+den-1) // den
 def _pois_tail_18(a: int, b: int, m: int, e_lo_24: int) -> int:
  t=e_lo_24
  cdf=t
  for j in range(1, m):
   t=(t*a) // (b*j)
   cdf += t
  cdf_18=cdf // 10**6
  if cdf_18 >= _SC_18:
   return 0
  if cdf_18 <= 0:
   return _SC_18
  return _SC_18-cdf_18
 _q1_u_r=(F(1)+eps_pois)*F(S_MAX, 2*G_GRP)*q1_eff
 _q1_num, _q1_den=_q1_u_r.numerator, _q1_u_r.denominator
 _base_uncond_r=p_own_prox+p_own_run_uncond+p_spitzer_bad_uncond+delta_flush_1leaf+F(1, R)
 _base_uncond_insns=C_PROBE_MAX*_base_uncond_r
 _base_uncond_steps=PROBE_CAP*_base_uncond_r
 _es_sq_sum=0
 _sp_insns_sc=0
 _sp_steps_sc=0
 _fl_tot_sc=0
 PROBE_BLK=16
 assert cnt["hb_cold_enter_s1"] == 3 and cnt["hb_cold_full_init"] == 4 and cnt["hb_cold_step_miss"] == 10
 for b0 in range(0, G_GRP, PROBE_BLK):
  b1=min(G_GRP-1, b0+PROBE_BLK-1)
  blk_len=b1-b0+1
  b1_plus=min(G_GRP-1, b1+L_LAG)
  C_g=(b1_plus+1)*C_SEG_GRP
  u_12=((b1_plus+1)*_q1_num*_SC_12+_q1_den-1) // _q1_den
  assert u_12 < _SC_12
  ep_18=_exp_pos_hi_18(_SC_12-u_12, _SC_12)
  a_12=(u_12*ep_18+_SC_18-1) // _SC_18
  assert a_12 < _SC_12
  a2_18=(a_12*a_12+10**6-1) // 10**6
  e_lo_1=_exp_neg_lo_24(2*u_12, _SC_12)
  e_lo_L=_SC_P
  a2_pow=_SC_18
  sum_pL_18=0
  sum_pL_over_L_18=0
  for L in range(1, L_EXACT+1):
   e_lo_L=(e_lo_L*e_lo_1) // _SC_P
   a2_pow=(a2_pow*a2_18+_SC_18-1) // _SC_18
   pL_18=_pois_tail_18(2*L*u_12, _SC_12, 2*L, e_lo_L)
   if a2_pow < pL_18:
    pL_18=a2_pow
   sum_pL_18 += pL_18
   sum_pL_over_L_18 += (pL_18+L-1) // L
  a_start=(a2_pow*a2_18+_SC_18-1) // _SC_18
  one_m_a2=_SC_18-a2_18
  tail_p=(a_start*_SC_18+one_m_a2-1) // one_m_a2
  tail_pL=(a_start*_SC_18+(L_EXACT+1)*one_m_a2-1) // ((L_EXACT+1)*one_m_a2)
  sum_pL_18 += tail_p
  sum_pL_over_L_18 += tail_pL
  e_sp_lo=_exp_neg_lo_24(sum_pL_over_L_18, _SC_18)
  p_n2_18=(_SC_P-e_sp_lo+10**6-1) // 10**6 if e_sp_lo < _SC_P else 0
  bar_c_18=6*u_12*10**6+p_n2_18+10*sum_pL_18
  w_lag_sc=sum(ps_lag_int[b0:b1+1])
  w_fl_sc=sum(fl_int[b0:b1+1])
  _sp_insns_sc += w_lag_sc*(2*bar_c_18)
  _sp_steps_sc += w_lag_sc*(2*sum_pL_18)
  _fl_tot_sc += w_fl_sc
  _cg_half=(C_g+1) // 2
  _sq_c=math.isqrt(_cg_half)
  if _sq_c*_sq_c < _cg_half:
   _sq_c += 1
  _es_sq_sum += blk_len*_sq_c
 _es_insns_sum=F(2*G_GRP)*_base_uncond_insns+F(2*_es_sq_sum)*Delta_ES
 _es_steps_sum=F(2*G_GRP)*_base_uncond_steps+F(2*_es_sq_sum)*Delta_ES_steps
 es_total_slack_insns=F(_fl_tot_sc, _SC)*(2*C_PROBE_MAX)+_es_insns_sum
 es_total_slack_steps=F(_fl_tot_sc, _SC)*(2*PROBE_CAP)+_es_steps_sum
 cold_probe_sum_insns=F(_sp_insns_sc, _SC*_SC_18)+es_total_slack_insns
 cold_probe_sum_steps=F(_sp_steps_sc, _SC*_SC_18)+es_total_slack_steps
 cold_probe_E_insns_per_inc=cold_probe_sum_insns/sum_ps
 cold_probe_E_steps_per_inc=cold_probe_sum_steps/sum_ps
 es_slack_per_inc=es_total_slack_insns/sum_ps
 q_l1_det=F(2*w_l1_exp, R)
 q_l1_f_approx=F(2*w_l1_exp, P-1)
 q_l144_det=F(2*w_l144_exp, R)
 q_l144_f_approx=F(2*w_l144_exp, P-1)
 own_l1_sameY=F(M_COH_LEAVES-1)*(q_l1_f_approx+F(2, R))
 own_l1_diffY=F(L_SEG_LEAVES)*q_l1_det*r_adj
 own_l144_sameY=F(M_COH_LEAVES-1)*(q_l144_f_approx+F(2, R))
 own_l144_diffY=F(L_SEG_LEAVES)*q_l144_det*r_adj
 own_cand_sameY=F(M_COH_LEAVES-1)*(q_key_f_approx+F(2, R))
 own_cand_diffY=F(L_SEG_LEAVES)*q_key_det*r_adj
 assert S_MAX == G_GRP*L_GRP_LEAVES
 sum_g1_ps=F(sum((g+1)*ps_eff_int[g] for g in range(G_GRP)), _SC)
 E_l1_matches_tot=(
  F(S_MAX)*own_l1_sameY+sum_g1_ps*F(L_GRP_LEAVES*L_GRP_LEAVES)*q_l1_det+sum_ps*F(L_GRP_LEAVES)*own_l1_diffY
 )
 E_l144_matches_tot=(
  F(S_MAX)*own_l144_sameY+sum_g1_ps*F(L_GRP_LEAVES*L_GRP_LEAVES)*q_l144_det+sum_ps*F(L_GRP_LEAVES)*own_l144_diffY
 )
 E_cands_tot=(
  mu_ub+F(S_MAX)*own_cand_sameY+sum_g1_ps*F(L_GRP_LEAVES*L_GRP_LEAVES)*q_key_det+sum_ps*F(L_GRP_LEAVES)*own_cand_diffY
 )
 E_l144_matches_tot += E_cands_tot
 E_l1_matches_tot += E_l144_matches_tot
 inst_leaf_wc=(
  (F(cnt["fwd_dp_wc_sum"]+cnt["fwd_y_ovh"], 1)+F(cnt["fwd_pro_epi"], B_Y))/M_X
 +(F(cnt["bwd_pair_wc_arith"]*P_X+cnt["bwd_y_ovh"])+F(cnt["bwd_pro_epi"], B_Y))/M_X
 +per_Y_per_inc
 )
 E_inc_lag=F(S_MAX, 2)*sum_ps_lag/F(G_GRP)
 E_inc_fl=E_inc_open-E_inc_lag
 assert E_inc_fl >= 0
 row_leaf_hot=E_inc_lag*inst_leaf_hot+E_inc_fl*inst_leaf_wc
 row_xport_hot=E_inc_open*(2*xport_hot_per_rec)
 row_home_cold=(
  E_inc_open*cold_probe_E_insns_per_inc
 +E_l1_matches_tot*cnt["hb_cold_l1_s1"]
 +E_l144_matches_tot*cnt["hb_cold_l1_s2"]
 +E_cands_tot*cnt["hb_cold_cand_wr"]
 )
 end_grp_drain_per_node=SIDE*(
  cnt["dtxc_wrap"]+cnt["dtx_var_wc"]+cnt["rx_col_disp_wc"]+cnt["dr1_var_wc"]
 +cnt["dtxr_wrap"]+cnt["dtx_var_wc"]+cnt["rx_row_disp_wc"]+cnt["dhb_var_hot_wc"]
 +4*cnt["wfe_iter_wc"]
 )
 row_grp_drain=F(N_NODES)*ps_eff_last*end_grp_drain_per_node
 assert (HH_BKTS*64) % 524288 == 0
 zva_per_node=(HH_BKTS*64 // 524288+1+72)*cnt["zva_loop_2048"]+2*SIDE*8+1024
 row_zero_init=F(N_NODES*zva_per_node)
 zva256_extra_per_node=(HH_BKTS*64 // 65536-HH_BKTS*64 // 524288+7*73)*cnt["zva_loop_2048"]
 assert ROWS_STD % 64 == 0 and ROWS_COMB % 64 == 0
 tt_1tbl_wc=(
  (ROWS_STD // 64)*cnt["tt_loop_64_fast"]+(ROWS_STD // K_DIR+6*K_DIR)*cnt["tt_slow64_extra"]
 +6*K_DIR*(cnt["tt_pro_epi"]+63*cnt["tt_tail_wc"])+6*350_000_000
 )
 tc1_1tbl_wc=(ROWS_STD // 32)*cnt["tc1_loop_32"]+6*8192
 tcb_1tbl_wc=(
  (ROWS_COMB // 64)*cnt["tcb_loop_64_fast"]+(ROWS_COMB // K_DIR+6*K_DIR)*cnt["tcb_slow64_extra"]
 +6*K_DIR*(cnt["tcb_pro_epi"]+63*cnt["tcb_tail_wc"])+6*350_000_000
 )
 bld_per_node=P_X*tt_1tbl_wc+M_X*tc1_1tbl_wc+M_X*tcb_1tbl_wc+65536
 row_tbl_build=F(N_NODES*bld_per_node)
 p0_xport_per_pt=F(2*cnt["btx_512"]+cnt["r1_512_hot"]+hop1_sched_per_blk+hop2_sched_per_blk, BLK_RECS // 2)
 p0_per_pt_insns=(
  F(cnt["ychain_p0_wc"]*(P0_CHAIN_LEN-1), P0_BATCH*P0_CHAIN_LEN)
 +cnt["gfp_mul_wc"]+p0_xport_per_pt+450+64
 )
 p0_chain_init_exact=2*256*(rcb_dbl_wc+rcb_add_wc)+5_000
 assert p0_chain_init_exact <= 2_800_000
 p0_per_node_insns=(
  F(P0_CHAINS_PER_NODE*p0_chain_init_exact)+F(P0_PTS_PER_NODE)*p0_per_pt_insns
 +F(end_grp_drain_per_node)+F(cnt["bar_grp_per_node"])+F(1 << 32)
 )
 row_phase0=F(N_NODES)*p0_per_node_insns+F(P0_SID_FILTER_WC)
 # Exact-u (20-bit u, RES_BLK_STEPS=1) 48-X batch-inverted R2 resolver + Both-Sign R4 + Extraction + Seed Dist
 res_seed_rcb_wc=(
  2_000+3*256*(rcb_dbl_wc+rcb_add_wc)+rcb_add_wc
 +cnt["gfp_inv_wc"]+50*cnt["gfp_mul_wc"]+M_X*cnt["gfp_sub_wc"]+5_000
 )
 res_step_scan_wc=(
  cnt["gfp_inv_wc"]+3*(M_X-1)*cnt["gfp_mul_wc"]
 +M_X*(
   7*cnt["gfp_sub_wc"]+4*cnt["gfp_mul_wc"]+2*cnt["gfp_sqr_wc"]
  +2*cnt["gfp_add_wc"]+2*cnt["yprep_frac_wc"]+256
  )
 )
 res_1endpt_wc=res_seed_rcb_wc+res_step_scan_wc
 res_final_verify_wc=cnt["res_net_per_cand_wc"]+2*(50_000+256*(rcb_dbl_wc+rcb_add_wc)+5_000)
 cand_res_wc=2*res_1endpt_wc+res_final_verify_wc
 seed_dist_per_seg=cnt["seed_send_wc"]+(K_COH-1)*cnt["seed_recv_wc"]
 seed_dist_ls64_per_seg=cnt["seed_send_ls64"]+(K_COH-1)*cnt["seed_recv_ls64"]
 seed_dist_open=sum_ps*F(C_SEG_GRP*seed_dist_per_seg)
 seed_dist_wc=F(C_SEG_TOT*seed_dist_per_seg)
 extract_tot_wc=F(2*N_NODES*cnt["extract_pass_wc"])
 extract_tot_ls64=F(2*N_NODES*cnt["extract_ls64_wc"])
 row_sync_res=(
  F(N_NODES)*(sum_ps_mid*cnt["bar_mid_grp_per_node"]+ps_eff_last*cnt["bar_grp_per_node"])
 +E_cands_tot*cand_res_wc+seed_dist_open+extract_tot_wc
 )
 wc_inst_per_inc=(
  (F(cnt["fwd_dp_wc_sum"]+cnt["fwd_y_ovh"], 1)+F(cnt["fwd_pro_epi"], B_Y))/M_X
 +(F(cnt["bwd_pair_wc_arith"]*P_X+cnt["bwd_y_ovh"])+F(cnt["bwd_pro_epi"], B_Y))/M_X
 +per_Y_per_inc+2*xport_hot_per_rec
 +2*(cnt["hb_cold_enter_s1"]+cnt["hb_cold_full_init"]+PROBE_CAP*(cnt["hb_cold_step_miss"]+2*cnt["hb_cold_cand_hit_capfull"]))
 )
 W_opened_wc=(
  F(S_MAX, 2)*wc_inst_per_inc
 +F(N_NODES)*(end_grp_drain_per_node+(G_GRP-1)*cnt["bar_mid_grp_per_node"]+cnt["bar_grp_per_node"])
 +row_zero_init+row_tbl_build+row_phase0+F(N_NODES*P0_RECV_CAP*450)
 +F(N_NODES*CAND_CAP)*(cand_res_wc+(cnt["hb_cold_cand_wr"]-cnt["hb_cold_cand_skip"]))
 +seed_dist_wc+extract_tot_wc
 )
 row_cap_tail=delta_fail_det*W_opened_wc
 E_run=(
  row_leaf_hot+row_xport_hot+row_home_cold+row_grp_drain
 +row_zero_init+row_tbl_build+row_phase0+row_sync_res+row_cap_tail
 )
 GATE_WC_INSTS=256
 assert cnt["gate_wc"] == 6 <= GATE_WC_INSTS
 E_total_insts=F(GATE_WC_INSTS)+p_gate*E_run
 E_total_units=E_total_insts/C_UNIT
 log2_lo, log2_hi=log2_enclosure(E_total_units)
 claim_frac=cfs(log2_hi, 10**15)
 assert log2_lo < log2_hi <= claim_frac
 e_run_insts_l2_lo, e_run_insts_l2_hi=log2_enclosure(E_run)
 e_run_units_l2_lo, e_run_units_l2_hi=log2_enclosure(E_run/C_UNIT)
 e_tot_insts_l2_lo, e_tot_insts_l2_hi=log2_enclosure(E_total_insts)
 prep_units=(row_zero_init+row_tbl_build+row_phase0)/C_UNIT
 prep_l2_lo, prep_l2_hi=log2_enclosure(prep_units)
 wc_tot_units=(F(GATE_WC_INSTS)+W_opened_wc)/C_UNIT
 wc_l2_lo, wc_l2_hi=log2_enclosure(wc_tot_units)
 nols64_per_inc=(
  F(cnt["fwd_dp_ls64_sum"]+cnt["fwd_y_ls64"], M_X)
 +F(cnt["bwd_pair_ls64"]*P_X, M_X)
 +F(cnt["ypipe_pkt32_ls64"], YPKT*M_X)
 +F(cnt["ypipe_tx_pkt32_ls64"], YPKT*K_COH*M_X)
 +2*F(
   cnt["bwd_flush_stub_ls64"]+2*cnt["btx_512_ls64"]
 +cnt["r1_512_ls64"]+cnt["r1_flush_stub_ls64"]+cnt["hb_512_ls64_hot"],
   BLK_RECS,
  )
 +cold_probe_E_steps_per_inc*cnt["hb_cold_step_ls64"]
 )
 nols64_bld=F(N_NODES*(ROWS_STD*M_X+ROWS_COMB*M_X)*3, 1)
 drain_ls64_per_buf=2*cnt["dtx_var_ls64"]+cnt["dr1_var_ls64"]+cnt["dhb_var_ls64"]
 nols64_drain=F(N_NODES)*(
  ps_eff_last*(SIDE*drain_ls64_per_buf+cnt["bar_grp_ls64"])+sum_ps_mid*cnt["bar_mid_grp_ls64"]
 )+sum_ps*F(C_SEG_GRP*seed_dist_ls64_per_seg)+extract_tot_ls64
 nols64_p0=(
  F(P0_PTS_TOT)*(F(2*cnt["btx_512_ls64"]+cnt["r1_512_ls64"]+cnt["r1_flush_stub_ls64"], BLK_RECS // 2)+48)
 +F(N_NODES*(SIDE*drain_ls64_per_buf+cnt["bar_grp_ls64"]+6*P0_TAKE), 1)
 +F(1 << 66)
 )
 nols64_wc=(
  F(S_MAX, 2)*(nols64_per_inc+2*PROBE_CAP*cnt["hb_cold_step_ls64"])
 +nols64_bld+nols64_p0+F(N_NODES*P0_RECV_CAP*48)
 +F(N_NODES*CAND_CAP*cnt["res_net_per_cand_ls64"])
 +F(N_NODES)*(SIDE*drain_ls64_per_buf+cnt["bar_grp_ls64"]+(G_GRP-1)*cnt["bar_mid_grp_ls64"])
 +F(C_SEG_TOT*seed_dist_ls64_per_seg)+extract_tot_ls64
 )
 E_run_nols64=(
  E_run+E_inc_open*nols64_per_inc+nols64_bld+nols64_drain+nols64_p0
 +E_cands_tot*cnt["res_net_per_cand_ls64"]+delta_fail_det*nols64_wc
 )
 E_tot_nols64_units=(F(GATE_WC_INSTS)+p_gate*E_run_nols64)/C_UNIT
 nols64_l2_lo, nols64_l2_hi=log2_enclosure(E_tot_nols64_units)
 nols64_claim=cfs(nols64_l2_hi, 10**15)
 E_run_zva256=E_run+(F(1)+delta_fail_det)*F(N_NODES*zva256_extra_per_node)
 E_tot_zva256_units=(F(GATE_WC_INSTS)+p_gate*E_run_zva256)/C_UNIT
 zva256_l2_lo, zva256_l2_hi=log2_enclosure(E_tot_zva256_units)
 zva256_claim=cfs(zva256_l2_hi, 10**15)
 sw_ep=F(cnt["sw8_ep_rx_disp_extra"])
 sw_256=F(SW8_STAGES*cnt["sw8_pkt256_stage_wc"])+sw_ep
 sw_1=F(SW8_STAGES*cnt["sw8_pkt1_stage_wc"])
 sw_1d=sw_1+sw_ep
 sw_2d=F(SW8_STAGES*cnt["sw8_pkt2_stage_wc"])+sw_ep
 sw_257=F(SW8_STAGES*cnt["sw8_pkt257_stage_wc"])+sw_ep
 sw_mwave=F(SW8_STAGES*(N_NODES // 8)*cnt["sw8_marker_wave_core_wc"]+N_NODES*cnt["sw8_ep_marker_wc"], 1)
 sw_leaf_per_inc=F(4, BLK_RECS)*sw_256
 sw_p0=(
  F(P0_PTS_TOT, BLK_RECS // 2)*2*sw_256
 +F(N_NODES*SIDE*2)*sw_257
 +F(N_NODES*(10*3+P0_TAKE+4), 1)*sw_1
 +4*sw_mwave
 )
 sw_bar=F(N_NODES)*(sum_ps_mid*8*3+ps_eff_last*10*3+2*3)*sw_1
 sw_mwave_grp=(sum_ps_mid*6+ps_eff_last*8)*sw_mwave
 sw_drain=ps_eff_last*F(N_NODES*SIDE*2)*sw_257
 sw_res_per_cand=4*(sw_1d+sw_2d)
 sw_res=E_cands_tot*sw_res_per_cand
 sw_startup=F(4*SW8_STAGES*(N_NODES // 8)*cnt["sw8_scan_wc"], 1)
 sw_wc=(
  F(S_MAX, 2)*sw_leaf_per_inc+sw_p0+sw_startup
 +F(N_NODES)*((G_GRP-1)*8*3+10*3+2*3)*sw_1
 +((G_GRP-1)*6+8)*sw_mwave
 +F(N_NODES*SIDE*2)*sw_257
 +F(N_NODES*CAND_CAP)*sw_res_per_cand
 )
 sw_extra_run=E_inc_open*sw_leaf_per_inc+sw_p0+sw_bar+sw_mwave_grp+sw_drain+sw_res+sw_startup+delta_fail_det*sw_wc
 E_run_sw=E_run+sw_extra_run
 E_tot_sw_units=(F(GATE_WC_INSTS)+p_gate*E_run_sw)/C_UNIT
 sw_l2_lo, sw_l2_hi=log2_enclosure(E_tot_sw_units)
 sw_claim=cfs(sw_l2_hi, 10**15)
 _L=locals()
 _fkeys=("p_no_coll_full","delta_flush_1leaf","max_flush_prob_g","delta_phase0","delta_p0_count","delta_p0_reuse","delta_p0_recv_loss","delta_p0_bin3","delta_p0_sidon","delta_probe_fixed","delta_cand_fixed","delta_req_fixed","delta_res_blk_coll","delta_cap_tot","delta_rej_main","delta_zero_batch","delta_bad_f","delta_fail_det")
 _tkeys=("claim_frac","log2_lo","log2_hi","E_total_insts","E_total_units","E_run","K_gate","p_gate","lo_run","eta_guard","mu_ub","E_factor","E_inc_open","load_slot_asymp","mu_fl_1","mu_fl_2","inst_fwd_per_inc","inst_bwd_per_inc","per_Y_per_inc","seg_init_wc","cand_res_wc","res_1endpt_wc","res_final_verify_wc","inst_leaf_hot","es_slack_per_inc")
 out={k: _L[k] for k in _tkeys}
 out.update({
  "counts": cnt, "layout": lay, "E_total_insts_l2_hi": e_tot_insts_l2_hi,
  "E_run_insts_l2_hi": e_run_insts_l2_hi, "E_run_units_l2_hi": e_run_units_l2_hi,
  "prep_l2_hi": prep_l2_hi, "wc_l2_hi": wc_l2_hi, "mu_g_full_lb": mu_g_full_lb,
  "n_probe_scales": n_probe_scales, "eff_inst_per_inc": E_run/E_inc_open,
  "failures": {k: _L[k] for k in _fkeys},
  "rows": {k: _L["row_"+k] for k in ("leaf_hot","xport_hot","home_cold","grp_drain","zero_init","tbl_build","phase0","sync_res","cap_tail")},
  "nols64": {"extra_per_inc": nols64_per_inc, "claim_frac": nols64_claim, "log2_hi": nols64_l2_hi},
  "zva256": {"extra_per_inc": F(N_NODES*zva256_extra_per_node)/E_inc_open, "claim_frac": zva256_claim, "log2_hi": zva256_l2_hi},
  "sw8": {"extra_per_inc": sw_extra_run/E_inc_open, "claim_frac": sw_claim, "log2_hi": sw_l2_hi},
 })
 return out
def fmt_sci_ceil(x: F, digits: int=4) -> str:
 if x == 0:
  return f"0.{'0'*digits}e+00"
 e=int(math.floor(math.log10(float(x))))
 while x < (F(10**e) if e >= 0 else F(1, 10**(-e))):
  e -= 1
 while x >= (F(10**(e+1), 1) if e+1 >= 0 else F(1, 10**(-(e+1)))):
  e += 1
 m=x*(F(1, 10**e) if e >= 0 else F(10**(-e), 1))
 sc=10**digits
 v=(m.numerator*sc+m.denominator-1) // m.denominator
 if v == 10*sc:
  v //= 10
  e += 1
 s=f"{v:0{digits+1}d}"
 return f"{s[0]}.{s[1:]}e{e:+03d}"
def main() -> None:
 base_dir=os.path.dirname(os.path.abspath(__file__))
 c=compute_certificate(base_dir)
 E_inc=c["E_inc_open"]
 E_run=c["E_run"]
 print(f"Exact claim rational : {c['claim_frac'].numerator}/{c['claim_frac'].denominator}")
 print(f"Exact claim decimal  : {fmt_frac_ceil(c['claim_frac'], 15)}")
 print(f"Log2 enclosure       : [{fmt_frac_floor(c['log2_lo'], 18)}, {fmt_frac_ceil(c['log2_hi'], 18)}]")
 print(f"E_run insts log2     : <= {fmt_frac_ceil(c['E_run_insts_l2_hi'], 6)}  (units <= {fmt_frac_ceil(c['E_run_units_l2_hi'], 6)})")
 print(f"E_total insts log2   : <= {fmt_frac_ceil(c['E_total_insts_l2_hi'], 6)}")
 print(f"Prep (p0+bld+zva) l2 : <= {fmt_frac_ceil(c['prep_l2_hi'], 6)}")
 print(f"no-LS64 sensitivity  : {fmt_frac_ceil(c['nols64']['claim_frac'], 15)} (+{fmt_frac_ceil(c['nols64']['extra_per_inc'], 2)} insts/inc)")
 print(f"256B-ZVA sensitivity : {fmt_frac_ceil(c['zva256']['claim_frac'], 15)} (+{fmt_frac_ceil(c['zva256']['extra_per_inc'], 2)} insts/inc)")
 print(f"sw8-12st sensitivity : {fmt_frac_ceil(c['sw8']['claim_frac'], 15)} (+{fmt_frac_ceil(c['sw8']['extra_per_inc'], 2)} insts/inc)")
 print(f"K_gate               : {c['K_gate']}")
 print(f"p_gate (ceil)        : <= {fmt_frac_ceil(c['p_gate'], 15)}")
 print(f"lo_run (floor)       : >= {fmt_frac_floor(c['lo_run'], 15)}")
 for k, v in c["failures"].items():
  print(f"  {k:19s}: <= {fmt_sci_ceil(v, 4)}")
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
  print(f"  row {k:12s}: <= {fmt_frac_ceil(v/E_inc, 4):>8s} insts/inc ({fmt_frac_ceil((v*100)/E_run, 3):>6s}%)")
 lay=c["layout"]
 print(f"Per-node RAM bytes   : {lay['per_node_bytes']} (2^{fmt_frac_ceil(lay['per_node_log2_hi'], 6)} B < 2^64 B)")
 print(f"Cluster RAM bytes    : {lay['cluster_bytes']} (2^{fmt_frac_ceil(lay['cluster_log2_hi'], 6)} B)")
 print(f"cand_res_wc (exact)  : {c['cand_res_wc']} (1-endpoint={c['res_1endpt_wc']}, verify={c['res_final_verify_wc']})")
 print(f"All-path WC log2     : <= {fmt_frac_ceil(c['wc_l2_hi'], 6)}")
 print(f"Counts dict          : {c['counts']}")
if __name__ == "__main__":
 main()
