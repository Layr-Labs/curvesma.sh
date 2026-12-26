from __future__ import annotations
from dataclasses import dataclass,replace
from fractions import Fraction
import math
import os
import sys
from typing import Dict,List,Tuple
_HERE=os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
 sys.path.insert(0,_HERE)
from ledger_prob import *
from ledger_prob import _dawson_sankoff_hit_lb_exact,_stirling2_assoc2_row
RED384_V69_T_TOP_ROWS=32768
RED384_V89_T49_ROWS=1<<49
L2C_V65_ROWS_NODE=8*(1<<48)
L2C_V65_BYTES_NODE=L2C_V65_ROWS_NODE*128
L5_V65_ROWS_NODE=3*8*(1<<48)
L5_V65_BYTES_NODE=L5_V65_ROWS_NODE*64
KUMMER_PTAB_BYTES_NODE=512
RED384_V65_ROWS_NODE=7*(1<<50)+RED384_V89_T49_ROWS
RED384_V65_BYTES_NODE=RED384_V65_ROWS_NODE*64
PURE_R8_TILE_SCRATCH_BYTES=512*(1<<20)
CRT10_CONST_BYTES_NODE=320
TAB5_ENTRIES_NODE=TAB5_C_R*(1<<TAB5_CHAR_BITS)+2*(1<<16)
TAB5_BYTES_NODE=TAB5_ENTRIES_NODE*8
TAB3_T0_ENTRIES_NODE=1<<48
TAB3_T1_ENTRIES_NODE=1<<48
TAB3_T2_B156_ENTRIES_NODE=1<<44
TAB3_T2_B157_ENTRIES_NODE=1<<45
TAB3_T2_B164_ENTRIES_NODE=1<<52
TAB3_P1_ENTRIES_NODE=1<<16
TAB3_B156_BYTES_NODE=(TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B156_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE)*8
TAB3_B157_BYTES_NODE=(TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B157_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE)*8
TAB3_B164_BYTES_NODE=(TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B164_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE)*8
assert TAB3_B156_BYTES_NODE==(TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B156_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE)*8
assert TAB3_B157_BYTES_NODE==(TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B157_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE)*8
assert TAB3_B164_BYTES_NODE==(TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B164_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE)*8
V65_FUSED_TW_PAIRS_NODE=10*(12*(1<<15)*2+12*(1<<15)*2+(1<<16)+(1<<15)*2+(1<<15)*2)
V75_CTINV_SCRATCH_TW_BYTES=10*37449*7*16
V61_LOC_COMB_W=39
V61_LOC_COMB_ENTRIES=1<<(V61_LOC_COMB_W-1)
V61_LOC_COMB_BYTES_NODE=V61_LOC_COMB_ENTRIES*1152
L2C_TB_ROWS_NODE=11*(1<<32)+(1<<30)
L5_TB_ROWS_NODE=3*(13*(1<<28)+(1<<20))
RED384_TB_ROWS_NODE=12*(1<<32)+RED384_V69_T_TOP_ROWS
@dataclass(frozen=True)
class V76Profile:
 p_log2:int=32
 h_dim:int=2
 va_limit_bits:int=64
 is_v80:bool=False
 use_v61_flat64_tables:bool=True
 use_aosoa8_crt:bool=True
 use_v61_loc_comb:bool=True
 use_18x_stratified_r8:bool=True
 use_16x_zerobar_r8:bool=True
 use_v75_ct_inv:bool=True
 use_v75_fwd_untw:bool=True
 use_allct_inv:bool=True
 use_direct_h2_scatter:bool=True
 use_pure_r8_m32:bool=True
 use_allct_ip2b:bool=True
 prime_tier:str="18x"
 lsh_ins_num:int=LSH_INS_NUM
 lsh_ins_den:int=LSH_INS_DEN
 p_lsh_surv_num:int=P_LSH_SURV.numerator
 p_lsh_surv_den:int=P_LSH_SURV.denominator
 hop_num:int=273
 hop_den:int=256
 ir_gate:int=IR_GATE
 ir_setup_val_final:int=200_000_000
 ir_hop_barrier:int=10
 ir_fp12_conj:int=57
 ir_mul_mont:int=399
 ir_leaf_exp_recode:int=51
 ir_fp12_mul_red8:int=11566
 ir_fp12_mul_red12:int=12189
 ir_cyclo_sqr_red8:int=4928
 ir_cyclo_sqr_red12:int=5576
 ir_kummer_cmq10_48b:int=2619
 ir_kummer_cmq10_32b:int=4425
 ir_crt10_tab3_8e:int=1209
 ir_tab3_emit2_extra:int=26
 ir_tb_extra_hash_rec:int=0
 ir_part32_1pass_8e:int=49
 ir_part_comb_req_1pass_8e:int=37
 ir_ch_base_4e:int=49
 ir_ch_walk_2x:int=26
 ir_ch_tag165_cmp:int=20
 ir_ch_zero64_16b:int=33
 ir_comb_loc_1152b:int=127
 ir_part_comb_resp1152:int=78
 ir_ckpt_io:int=94
 ir_hash_p64_k18:int=168
 ir_radix16_pass_4e:int=46
 ir_coalesce16_dedup:int=10
 ir_tbld_cmq10:int=53
 ir_tbld_modp6_4x:int=81
 ir_tbld_tab3_8e:int=14
 ir_tw_gen_pair:int=28
 ir_r8_gs_256e:int=2191
 ir_r8_ct_bar_256e:int=2191
 ir_r8_ct_nobar_p_256e:int=2123
 ir_r8_ct_nobar_m_256e:int=2123
 ir_r8_ct_nobar_m32_256e:int=2127
 ir_r8_ct_bar_m32_256e:int=2195
 ir_r8_ct_untw_128e:int=712
 ir_r8_untw_m1_128e:int=658
 ir_r8_gs_untw_bar_128e:int=973
 ir_ct_tr8_nobar_256e:int=2242
 ir_bo2_3in_tr8_64e:int=578
 ir_bo2_4in_tr8_64e:int=636
 ir_gs_tr8_64e:int=610
 ir_pw_mont_tr8_64e:int=698
 ir_gs_twl_32e:int=274
 ir_bp2b_bar_64e:int=541
 ir_bp2b_nobar_64e:int=526
 ir_bp2b_nobar_m_64e:int=526
 ir_idft6_96e:int=648
 ir_dft6_3in_144e:int=631
 ir_dft6_4in_48e:int=358
 ir_fold_surv_32e:int=117
 ir_fold_skip_8e:int=0
 ir_fwd12_96e:int=629
 ir_inv12_crt10_96e:int=1008
 def hop_ir_words(self,n_words:int)->int:
  return ceil_div(n_words*self.hop_num,self.hop_den)
 def fp12_lazy_mul_ir(self)->int:
  return self.ir_fp12_mul_red8 if self.use_v61_flat64_tables else self.ir_fp12_mul_red12
 def fp12_cyclo_sqr_ir(self)->int:
  return self.ir_cyclo_sqr_red8 if self.use_v61_flat64_tables else self.ir_cyclo_sqr_red12
 def kummer_cmq10_ir(self)->int:
  return self.ir_kummer_cmq10_48b if self.use_v61_flat64_tables else self.ir_kummer_cmq10_32b
V75Profile=V76Profile
PRIMARY_PROF=V76Profile()
PROF_V76_TRACK_B_LS64=V76Profile(p_log2=48,h_dim=3,va_limit_bits=48,use_v61_flat64_tables=False,use_aosoa8_crt=False,use_v61_loc_comb=False,use_18x_stratified_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,use_allct_inv=False,use_direct_h2_scatter=False,use_pure_r8_m32=False,use_allct_ip2b=False,ir_pw_mont_tr8_64e=919,ir_tb_extra_hash_rec=185,ir_idft6_96e=572,ir_dft6_3in_144e=557,ir_dft6_4in_48e=324,ir_fwd12_96e=637,ir_inv12_crt10_96e=812,)
PROF_V76_TRACK_A_V80=V76Profile(is_v80=True,hop_num=657,hop_den=256,use_18x_stratified_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,use_allct_inv=False,use_pure_r8_m32=False,use_allct_ip2b=False,ir_fp12_conj=156,ir_fp12_mul_red8=14688,ir_cyclo_sqr_red8=6429,ir_kummer_cmq10_48b=4170,ir_crt10_tab3_8e=1632,ir_tab3_emit2_extra=27,ir_part32_1pass_8e=62,ir_part_comb_req_1pass_8e=44,ir_ch_base_4e=56,ir_ch_walk_2x=26,ir_ch_zero64_16b=84,ir_comb_loc_1152b=199,ir_part_comb_resp1152=186,ir_ckpt_io=238,ir_hash_p64_k18=225,ir_radix16_pass_4e=54,ir_tbld_cmq10=56,ir_tbld_modp6_4x=100,ir_tbld_tab3_8e=20,ir_r8_gs_256e=2416,ir_r8_ct_bar_256e=2416,ir_r8_ct_nobar_p_256e=2336,ir_r8_ct_nobar_m_256e=2336,ir_r8_ct_untw_128e=776,ir_r8_gs_untw_bar_128e=1040,ir_ct_tr8_nobar_256e=2720,ir_bo2_3in_tr8_64e=824,ir_bo2_4in_tr8_64e=824,ir_gs_tr8_64e=704,ir_pw_mont_tr8_64e=1056,ir_gs_twl_32e=316,ir_bp2b_bar_64e=624,ir_bp2b_nobar_64e=624,ir_idft6_96e=672,ir_dft6_3in_144e=590,ir_dft6_4in_48e=360,ir_fold_surv_32e=176,ir_fold_skip_8e=10,ir_fwd12_96e=768,ir_inv12_crt10_96e=824,)
ALT_PROF=PROF_V76_TRACK_B_LS64
V80_PROF=PROF_V76_TRACK_A_V80
def _r8_block_ir(prof:V76Profile,ne:int,sched:Tuple[str,...],gs:bool,bot:str,)->Tuple[int,int]:
 fq=len(sched)+1
 fs=ceil_div(ne,1<<(3*fq))
 a7=0
 for st in sched:
  if st=="ct_bar":
   a7+=ceil_div(ne*prof.ir_r8_ct_bar_256e,256)
  elif st=="ct_nb_p":
   cy=prof.ir_r8_ct_nobar_p_256e if prof.use_16x_zerobar_r8 else prof.ir_r8_ct_bar_256e
   a7+=ceil_div(ne*cy,256)
  elif st=="ct_nb_m":
   cy=prof.ir_r8_ct_nobar_m_256e if prof.use_16x_zerobar_r8 else prof.ir_r8_ct_bar_256e
   a7+=ceil_div(ne*cy,256)
  elif st=="ct_untw":
   a7+=ceil_div(ne*prof.ir_r8_ct_untw_128e,128)
  elif st=="ct_untw_m1":
   a7+=ceil_div(ne*prof.ir_r8_untw_m1_128e,128)
  elif st=="gs":
   a7+=ceil_div(ne*prof.ir_r8_gs_256e,256)
  elif st=="gs_untw_bar":
   a7+=ceil_div(ne*prof.ir_r8_gs_untw_bar_128e,128)
  elif st=="pw_mont_ct_untw":
   a7+=ceil_div(ne*prof.ir_pw_mont_tr8_64e,64)
  else:
   raise ValueError(f"Unknown stage {st!r}")
 if bot=="ct_tr8_nobar":
  ab=ceil_div(ne*prof.ir_ct_tr8_nobar_256e,256) if prof.use_16x_zerobar_r8 else ceil_div(ne*prof.ir_bo2_3in_tr8_64e,64)
  ac=32
 elif bot=="bo2_3in":
  ab,ac=ceil_div(ne*prof.ir_bo2_3in_tr8_64e,64),32
 elif bot=="bo2_4in":
  ab,ac=ceil_div(ne*prof.ir_bo2_4in_tr8_64e,64),32
 elif bot=="bp2b":
  ab,ac=ceil_div(ne*prof.ir_bp2b_bar_64e,64),26
 elif bot=="bp2b_nobar":
  jl=prof.ir_bp2b_nobar_64e if prof.use_18x_stratified_r8 else prof.ir_bp2b_bar_64e
  ab,ac=ceil_div(ne*jl,64),26
 elif bot=="bp2b_nobar_m":
  jl=prof.ir_bp2b_nobar_m_64e if prof.use_18x_stratified_r8 else prof.ir_bp2b_bar_64e
  ab,ac=ceil_div(ne*jl,64),26
 elif bot=="pw_mont":
  ab,ac=ceil_div(ne*prof.ir_pw_mont_tr8_64e,64),34
 elif bot=="gs_tr8":
  ab,ac=ceil_div(ne*prof.ir_gs_tr8_64e,64),32
 elif bot=="gs_twl8":
  ab,ac=ceil_div(ne*prof.ir_gs_twl_32e,32),26
 elif bot=="r8_m32_p":
  cy=prof.ir_r8_ct_nobar_m32_256e if prof.use_pure_r8_m32 else prof.ir_ct_tr8_nobar_256e
  ab,ac=ceil_div(ne*cy,256),48
 elif bot=="r8_m32_m":
  cy=prof.ir_r8_ct_nobar_m32_256e if prof.use_pure_r8_m32 else prof.ir_ct_tr8_nobar_256e
  ab,ac=ceil_div(ne*cy,256),48
 elif bot=="r8_m32_b":
  cy=prof.ir_r8_ct_bar_m32_256e if prof.use_pure_r8_m32 else prof.ir_bp2b_bar_64e*4
  ab,ac=ceil_div(ne*cy,256),48
 else:
  raise ValueError(f"Unknown bottom stage {bot!r}")
 return a7+ab,fs*(len(sched)*48+ac)
def evaluate_core(prof:V76Profile=PRIMARY_PROF,use_full_deff:bool=True,twin_mode:str="exact_twin",use_uncond_surv:bool=False,eta_num:int=HSC_ETA_NUM,eta_den:int=HSC_ETA_DEN,n_aux:int=SCORING_N,c_ref:int=C_REF,)->Dict:
 a0=1<<prof.p_log2
 h_dim=prof.h_dim
 ft=prof.p_log2//h_dim
 d7=ceil_div(prof.p_log2,h_dim)
 a1=1<<d7
 d=HEADLINE_D
 N=HEADLINE_N
 am=d//12
 an=(BLS_R-1)//d
 a6=Fraction(prof.p_lsh_surv_num,prof.p_lsh_surv_den)
 a8=P1_SURV*a6
 ao=P2_TWIN*a6
 d8=P3_TRIPLE*a6
 bn=Fraction(D_SURV*D_SURV*d,BLS_R)*a6
 a2=ceil_div(D_SURV*prof.lsh_ins_num,prof.lsh_ins_den)
 fu=verify_v76_primes(prof.prime_tier)
 fv=verify_r_minus_1_and_p3x49()
 ap=V65_DAG_NODES
 ae=V65_EDGES_PRIMARY
 fw=verify_dag_algebra_cert(ae)
 cen=exact_4set_census(ap,ae)
 ag=V65_N_FB_BLOCKS
 a9=len(ae)
 ah=a9+7*ag
 fx=sorted({x for e in ae for x in e})
 bo=len(fx)+14*ag
 fy=Fraction(bo*(bo-1)//2,an)
 fz=Fraction(bo+ah*d,BLS_R)
 aq=fy+fz
 b7=Fraction(1)
 ar=a9
 at:List[Fraction]=[Fraction(1)]*a9
 for _ in range(ag):
  mb=7
  p_S=Fraction(ar*D_SURV*d,BLS_R)*a6
  c3=Fraction(ar)*bn
  hi=(c3*c3-Fraction(D_SURV)*p_S*p_S)/(a6*a6)
  p_e=_dawson_sankoff_hit_lb_exact(c3,hi)
  for ti in range(mb):
   bh=Fraction(ti*ar)*bn
   if bh==0:
    at.append(min(Fraction(1),b7+aq))
   else:
    iv=(bh*bh-Fraction(ti*D_SURV)*p_S*p_S)/(a6*a6)
    iw=min(Fraction(1)-_dawson_sankoff_hit_lb_exact(bh,iv),(Fraction(1)-p_e)**ti)
    at.append(min(Fraction(1),b7*iw+aq))
  c4=Fraction(mb*ar)*bn
  hj=(c4*c4-Fraction(mb*D_SURV)*p_S*p_S)/(a6*a6)
  hk=min(Fraction(1)-_dawson_sankoff_hit_lb_exact(c4,hj),(Fraction(1)-p_e)**mb)
  b7*=hk
  ar+=mb
 g0=Fraction(1)-b7
 b8=ceil_div(a2,a0)
 ai=ceil_div(CAP_NODE_PCT*b8,100)
 au=max(CAP_EDGE_FLOOR,ceil_div(CAP_EDGE_PCT*b8,100*a1))
 av=LSH_B_KEY if prof.prime_tier in ("18x","16x") else (164 if prof.prime_tier=="10.5x" else 172)
 bp=bool(prof.use_v61_flat64_tables and av in (156,157,164))
 if bp and av==156:
  c5=TAB3_T0_ENTRIES_NODE
  bd=TAB3_T1_ENTRIES_NODE+TAB3_T2_B156_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE
  be=TAB3_B156_BYTES_NODE
 elif bp and av==157:
  c5=TAB3_T0_ENTRIES_NODE
  bd=TAB3_T1_ENTRIES_NODE+TAB3_T2_B157_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE
  be=TAB3_B157_BYTES_NODE
 elif bp and av==164:
  c5=TAB3_T0_ENTRIES_NODE
  bd=TAB3_T1_ENTRIES_NODE+TAB3_T2_B164_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE
  be=TAB3_B164_BYTES_NODE
 else:
  c5=0
  bd=TAB5_ENTRIES_NODE if av in (156,157) else (5*(1<<28)+2*(1<<16))
  be=bd*8
 d9=ah*a2
 da=d9*(d9-1)//2
 g1=Fraction(da*2*HFP_K_MAX,an*(an-1))
 db=Fraction(da,1<<av)
 assert N_PT_COLL_UB>=4*fw["n_pt_coll_exact"],"Pointwise DAG collisions unbilled!"
 dc=min(Fraction(1),(g1+db+Fraction(N_PT_COLL_UB))/Fraction(HEADLINE_VERIFY_CAP))
 if prof.p_log2==32 and h_dim==2:
  c_r=TAB3_C_R if bp else TAB5_C_R
  b0=HEADLINE_VERIFY_CAP
  c7=Fraction(a2,a1)
  eu=ceil_div(102*a2,100*a1)
  hl=Fraction(eu)-c7-b0
  hm=min(Fraction(1),Fraction(a1)*(c7+(3**(c_r+1))*(c7**2))/(hl**4))
  c8=Fraction(b8)
  hn=Fraction(ai)-c8-b0
  ho=min(Fraction(1),Fraction(a0)*(c8+(3**(c_r+1))*(c8**2))/(hn**4))
  c9=Fraction(b8,a1)
  hp=Fraction(au)-c9-b0
  hq=min(Fraction(1),Fraction(a0*a1)*(c9+(3**(c_r+1))*(c9**2))/(hp**4))
  ca=Fraction(ai,a1)
  hr=Fraction(au)-ca-b0
  hs=min(Fraction(1),Fraction(a0*a1)*(ca+(3**c_r)*(ca**2))/(hr**4))
  cb=Fraction(eu,a1)
  ht=Fraction(ai)-cb-b0
  hu=min(Fraction(1),Fraction(a0)*(cb+(3**c_r)*(cb**2))/(ht**4))
  ev=hm+ho+hu
  ew=hq+hs
 else:
  bf=Fraction(1,a0)
  hv=Fraction(a2)*bf
  hw=Fraction(ai)-hv
  hx=bf*a2+25*(bf**2)*(a2**2)+15*(bf**3)*(a2**3)
  ev=min(Fraction(1),Fraction(a0)*hx/(hw**6))
  bg=Fraction(1,a0*a1)
  hy=Fraction(a2)*bg
  hz=Fraction(au)-hy
  i0=bg*a2+25*(bg**2)*(a2**2)+15*(bg**3)*(a2**3)
  ew=min(Fraction(1),Fraction(h_dim*a0*a1)*i0/(hz**6))
 bq=_stirling2_assoc2_row(COMB_HASH_K_WISE)
 b9=Fraction(1<<(64-d7),COMB_P64_PRIME)
 ba=ceil_div(am,a0)
 aw=max(COMB_BATCHES_PER_VERT,1<<max(5,48-prof.p_log2+5))
 while aw>1 and (ba//aw)<8000*a1:
  aw//=2
 g2=ceil_div(ba,aw)
 aa=[g2]
 for _ in range(h_dim):
  aa.append(ceil_div(aa[-1]*COMB_STAGE_GROWTH_PCT,100))
 br=(aa[h_dim-1]*3)//a1+(1<<16)
 bs=Fraction(0)
 for dd in range(h_dim):
  u_s=aa[dd]
  ex=Fraction(a1*u_s)*b9
  i1=Fraction(aa[dd+1])-ex
  i2=(Fraction(a1)**18)*sum(bq[r_i]*((ex/a1)**r_i) for r_i in range(1,10))
  bs+=min(Fraction(1),Fraction(a0)*i2/(i1**18))
  ey=Fraction(u_s)*b9
  i3=Fraction(br)-ey
  i4=sum(bq[r_i]*(ey**r_i) for r_i in range(1,10))
  bs+=min(Fraction(1),Fraction(a0*a1)*i4/(i3**18))
 if prof.use_v61_loc_comb:
  bi,f8=3,1
  i5=255-V61_LOC_COMB_W
  w_d=ceil_div(i5,3)
  cc=ceil_div(BLS_R,1<<(V61_LOC_COMB_W+2*w_d+1))
  bu=2*(1<<(w_d-1))+cc
  ez=V61_LOC_COMB_ENTRIES
  cd=V61_LOC_COMB_BYTES_NODE
 else:
  bi,f8=4,0
  cc=ceil_div(BLS_R,1<<193)
  bu=3*(1<<63)+cc
  ez=0
  cd=0
 bt=bu
 bv=1152
 de=Fraction(1<<(64-ft),COMB_P64_PRIME)**(h_dim-(prof.p_log2%h_dim))*(b9**(prof.p_log2%h_dim))
 if prof.p_log2%h_dim==0:
  de=b9**h_dim
 df=Fraction(bt)*de
 dg=ceil_div(COMB_TBL_NODE_PCT*ceil_div(bt,a0),100)
 g3=Fraction(dg)-df
 g4=sum(bq[r_i]*(df**r_i) for r_i in range(1,10))
 g5=min(Fraction(1),Fraction(a0)*g4/(g3**18))
 g6=Fraction((1+7*ag)*bi*aw+1)*bs+g5
 dh=Fraction(ah)*(ev+ew)+g6
 g7=Fraction(1,1<<64)
 p_run_lb=g0-aq-dh-dc-g7
 di=Fraction(P_SUCC_TARGET_NUM,P_SUCC_TARGET_DEN)
 dj=(di*(1<<128))/p_run_lb
 dk=ceil_div(dj.numerator,dj.denominator)
 a4=Fraction(dk,1<<128)
 dl=a4*p_run_lb
 assert p_run_lb>=Fraction(999,1000),f"p_run_lb too low: {float(p_run_lb)}"
 assert dl>=di
 if use_uncond_surv:
  ad=list(at)
 else:
  eta=Fraction(eta_num,eta_den)
  ad=[]
  for m in range(a9):
   if m==0:
    ad.append(Fraction(1))
   else:
    if not use_full_deff:
     b5=a8*Fraction(cen["step_c1"][m]+cen["step_c2"][m]+cen["step_c3"][m])
    elif twin_mode=="cons_s2":
     b5=a8*(Fraction(cen["step_c1"][m]+cen["step_c2"][m]+cen["step_c3"][m])+cen["step_shr"][m]+cen["step_self"][m])
    else:
     b5=(a8*cen["step_c1"][m]+ao*cen["step_c2"][m]+d8*cen["step_c3"][m]+ao*(cen["step_shr"][m]+cen["step_self"][m]))
    bj=b5*Fraction(d*d,an)
    ad.append(Fraction(1) if bj==0 else min(at[m],exact_exp_neg_ub(eta*bj)+aq))
  c1e,c2e,c3e=cen["end_c1_c2_c3"]
  if not use_full_deff:
   cq=a8*Fraction(c1e+c2e+c3e)
   cr=Fraction(0)
  elif twin_mode=="cons_s2":
   cq=a8*(Fraction(c1e+c2e+c3e)+cen["step_shr"][-1]+cen["step_self"][-1])
   cr=a8
  else:
   cq=a8*c1e+ao*c2e+d8*c3e+ao*(cen["step_shr"][-1]+cen["step_self"][-1])
   cr=ao
  for k in range(7*ag):
   m=a9+k
   b5=cq+a8*Fraction(k*a9+k*(k-1)//2)+cr*Fraction(k,4)
   bj=b5*Fraction(d*d,an)
   ad.append(min(at[m],exact_exp_neg_ub(eta*bj)+aq))
 if prof.p_log2<=32:
  f0=h_dim*prof.hop_ir_words(d)
  f1=h_dim*prof.hop_ir_words(D_SURV)
 else:
  f9,fa=(1,2) if h_dim==3 else (2,2)
  f0=f9*prof.hop_ir_words(d)+fa*prof.hop_ir_words(N)
  f1=fa*prof.hop_ir_words(N)+f9*prof.hop_ir_words(D_SURV)
 bw=HEADLINE_N2-3*(1<<48)
 dm=(1<<48)-bw
 dn=HEADLINE_K*HEADLINE_N1*6*dm
 do=HEADLINE_K*HEADLINE_N1*6*bw
 assert dn+do==N
 ax=HEADLINE_K*HEADLINE_N1*3*dm
 ay=HEADLINE_K*HEADLINE_N1*4*bw
 assert ax+ay==d
 dp=ceil_div(D_SURV*prof.ir_fold_surv_32e,32)+ceil_div((d-D_SURV)*prof.ir_fold_skip_8e,8)
 dq=a0*26
 a5=HEADLINE_T_CRT
 dr=ceil_div(d*prof.ir_fwd12_96e,96)
 ds=ceil_div(D_SURV*prof.ir_inv12_crt10_96e,96)
 dt=a0*27
 du=a0*29
 dv=ceil_div(dn*prof.ir_dft6_3in_144e,144)+ceil_div(do*prof.ir_dft6_4in_48e,48)
 dw=a0*(33+34)
 dx=ceil_div(N*prof.ir_idft6_96e,96)
 dy=a0*29
 if prof.use_18x_stratified_r8 and prof.use_v75_ct_inv and prof.use_v75_fwd_untw:
  assert len(V76_18X_PRIME_SCHEDS)==a5
  ce=0
  cf=0
  cg=0
  ch=0
  b1=d//4
  ci=d-b1
  i9,ia=ax//4,ax-(ax//4)
  ib,ic=ay//4,ay-(ay//4)
  a3=N//2
  if prof.use_allct_inv:
   fg,fh=(0,0) if prof.use_allct_ip2b else _r8_block_ir(prof,N,("gs","gs","gs","ct_untw_m1"),gs=True,bot="pw_mont")
   fi,fj=0,0
   fk,fl=0,0
   b6=a0*((1<<15)*4681*7+(1<<15)*37449*7+(1<<15)*4681*7+(1<<30)*3+(1<<32)*2)*prof.ir_tw_gen_pair
  else:
   fg,fh=_r8_block_ir(prof,N,("gs","gs","gs","gs"),gs=True,bot="pw_mont")
   fi,fj=_r8_block_ir(prof,a3,("gs","gs","gs","gs"),gs=True,bot="gs_tr8")
   fk,fl=_r8_block_ir(prof,a3,("gs","gs","gs","gs","gs"),gs=True,bot="gs_twl8")
   b6=a0*((1<<15)*4681*7+(1<<15)*37449*7+(1<<15)*4681*7+(1<<30)*3)*prof.ir_tw_gen_pair
  f2=N if prof.use_allct_inv else a3
  def _m32_bot(st:str)->str:
   return "r8_m32_b" if st=="ct_bar" else ("r8_m32_m" if st=="ct_nb_m" else "r8_m32_p")
  for ps in V76_18X_PRIME_SCHEDS:
   cs,ct=_r8_block_ir(prof,b1,ps["bo1_u"][:-1],gs=False,bot=_m32_bot(ps["bo1_u"][-1]))
   cu,cv=_r8_block_ir(prof,ci,ps["bo1_t"][:-1],gs=False,bot=_m32_bot(ps["bo1_t"][-1]))
   ix,iy=_r8_block_ir(prof,i9,ps["bo2_u"],gs=False,bot="bo2_3in")
   iz,j0=_r8_block_ir(prof,ia,ps["bo2_t"],gs=False,bot="bo2_3in")
   j1,j2=_r8_block_ir(prof,ib,ps["bo2_u"],gs=False,bot="bo2_4in")
   j3,j4=_r8_block_ir(prof,ic,ps["bo2_t"],gs=False,bot="bo2_4in")
   cz,d0=_r8_block_ir(prof,a3,ps["bp1_u"][:-1],gs=False,bot=_m32_bot(ps["bp1_u"][-1]))
   j5,j6=_r8_block_ir(prof,a3,ps["bp2a_u"][:-1],gs=False,bot=_m32_bot(ps["bp2a_u"][-1]))
   j7,j8=_r8_block_ir(prof,a3,ps["bp2b_u"],gs=False,bot=ps["bp2b_u_bot"])
   d1,d2=_r8_block_ir(prof,a3,ps["bp1_t"][:-1],gs=False,bot=_m32_bot(ps["bp1_t"][-1]))
   j9,ja=_r8_block_ir(prof,a3,ps["bp2a_t"][:-1],gs=False,bot=_m32_bot(ps["bp2a_t"][-1]))
   jb,jc=_r8_block_ir(prof,a3,ps["bp2b_t"],gs=False,bot=ps["bp2b_t_bot"])
   ce+=dr+cs+cu+ix+iz+j1+j3+dv+cz+j5+j7+d1+j9+jb
   cf+=ct+cv+iy+j0+j2+j4+d0+j6+j8+d2+ja+jc+dt+dw
   fg_p,fh_p=_r8_block_ir(prof,N,("pw_mont_ct_untw",)+ps["ip2b"],gs=False,bot=ps["ip2b_bot"]) if (prof.use_allct_inv and prof.use_allct_ip2b) else (fg,fh)
   d3,d4=_r8_block_ir(prof,f2,ps["ip2a_ct"][:-1],gs=False,bot=_m32_bot(ps["ip2a_ct"][-1]))
   d5,d6=_r8_block_ir(prof,f2,ps["ip1_ct"][:-1],gs=False,bot=_m32_bot(ps["ip1_ct"][-1]))
   io2,bl=_r8_block_ir(prof,D_SURV,ps["io2"][:-1],gs=False,bot=_m32_bot(ps["io2"][-1]))
   io1,bm=_r8_block_ir(prof,D_SURV,ps["io1"],gs=False,bot=ps["io1_bot"])
   cg+=fg_p+d3+fi+d5+fk+dx+dp+io2+io1+ds+b6
   ch+=fh_p+d4+fj+d6+fl+bl+bm+dy+dq+du
 else:
  b1=(d//4) if prof.use_v75_fwd_untw else (d//12)
  ci=d-b1
  cs,ct=_r8_block_ir(prof,b1,("ct_untw","ct_nb_p","ct_bar","ct_nb_m"),gs=False,bot="ct_tr8_nobar")
  cu,cv=_r8_block_ir(prof,ci,("ct_nb_p","ct_nb_m","ct_bar","ct_nb_m"),gs=False,bot="ct_tr8_nobar")
  ie,ig=_r8_block_ir(prof,ax,("ct_bar","ct_nb_m","ct_bar","ct_nb_m"),gs=False,bot="bo2_3in")
  ih,ii=_r8_block_ir(prof,ay,("ct_bar","ct_nb_m","ct_bar","ct_nb_m"),gs=False,bot="bo2_4in")
  if prof.use_v75_fwd_untw:
   fb=N//2
   ij=N-fb
   cz,d0=_r8_block_ir(prof,fb,("ct_untw","ct_nb_p","ct_bar","ct_nb_m","ct_bar"),gs=False,bot="ct_tr8_nobar")
   d1,d2=_r8_block_ir(prof,ij,("ct_bar","ct_nb_p","ct_nb_m","ct_bar","ct_nb_m"),gs=False,bot="ct_tr8_nobar")
   bp1,pp1=cz+d1,d0+d2
  else:
   bp1,pp1=_r8_block_ir(prof,N,("ct_bar","ct_nb_p","ct_nb_m","ct_bar","ct_nb_m"),gs=False,bot="ct_tr8_nobar")
  ik,il=_r8_block_ir(prof,N,("ct_bar","ct_nb_p","ct_nb_m","ct_bar"),gs=False,bot="ct_tr8_nobar")
  im,io=_r8_block_ir(prof,N,("ct_nb_m","ct_bar","ct_nb_p","ct_nb_m"),gs=False,bot="bp2b")
  ce=a5*(dr+cs+cu+ie+ih+dv+bp1+ik+im)
  cf=a5*(ct+cv+ig+ii+pp1+il+io+dt+dw)
  ip,iq=_r8_block_ir(prof,N,("gs","gs","gs","gs"),gs=True,bot="pw_mont")
  if prof.use_v75_ct_inv:
   a3=N//2
   d3,d4=_r8_block_ir(prof,a3,("ct_nb_p","ct_nb_p","ct_nb_m","ct_bar"),gs=False,bot="ct_tr8_nobar")
   d5,d6=_r8_block_ir(prof,a3,("ct_nb_m","ct_bar","ct_nb_p","ct_nb_m","ct_bar"),gs=False,bot="bp2b")
   jd,je=_r8_block_ir(prof,a3,("gs","gs","gs","gs"),gs=True,bot="gs_tr8")
   jf,jg=_r8_block_ir(prof,a3,("gs","gs","gs","gs","gs"),gs=True,bot="gs_twl8")
   fm,fn=d3+jd,d4+je
   ip1,fo=d5+jf,d6+jg
   io2,bl=_r8_block_ir(prof,D_SURV,("ct_untw","ct_nb_p","ct_bar","ct_nb_m"),gs=False,bot="ct_tr8_nobar")
   io1,bm=_r8_block_ir(prof,D_SURV,("ct_bar","ct_nb_p","ct_nb_m","ct_bar"),gs=False,bot="bp2b")
   b6=a0*((1<<15)*4681*7+(1<<15)*37449*7+(1<<15)*4681*7+(1<<30)*3)*prof.ir_tw_gen_pair
  else:
   fm,fn=_r8_block_ir(prof,N,("gs","gs","gs","gs"),gs=True,bot="gs_tr8")
   ip1,fo=_r8_block_ir(prof,N,("gs","gs","gs","gs","gs"),gs=True,bot="gs_twl8")
   io2,bl=_r8_block_ir(prof,D_SURV,("gs","gs","gs","gs"),gs=True,bot="gs_tr8")
   fc=D_SURV//12
   ir=D_SURV-fc
   jh,ji=_r8_block_ir(prof,fc,("gs","gs","gs","gs_untw_bar"),gs=True,bot="gs_twl8")
   jj,jk=_r8_block_ir(prof,ir,("gs","gs","gs","gs"),gs=True,bot="gs_twl8")
   io1,bm=jh+jj,ji+jk
   b6=0
  cg=a5*(ip+fm+ip1+dx+dp+io2+io1+ds+b6)
  ch=a5*(iq+fn+fo+bl+bm+dy+dq+du)
 g8=a5*f0
 g9=a5*f1
 if prof.use_v61_flat64_tables:
  fd,cn=L2C_V65_ROWS_NODE,L2C_V65_BYTES_NODE
  fe,co=L5_V65_ROWS_NODE,L5_V65_BYTES_NODE
  ff,cp=RED384_V65_ROWS_NODE,RED384_V65_BYTES_NODE
 else:
  fd,cn=L2C_TB_ROWS_NODE,L2C_TB_ROWS_NODE*128
  fe,co=L5_TB_ROWS_NODE,L5_TB_ROWS_NODE*64
  ff,cp=RED384_TB_ROWS_NODE,RED384_TB_ROWS_NODE*64
 aj=prof.fp12_lazy_mul_ir()
 ga=prof.fp12_cyclo_sqr_ir()
 gb=prof.kummer_cmq10_ir()
 gc=ceil_div(h_dim*prof.ir_part_comb_req_1pass_8e,8) if prof.use_direct_h2_scatter else (h_dim*30)
 dz=(1*prof.ir_hash_p64_k18+(h_dim+1)*(prof.ir_radix16_pass_4e+prof.ir_coalesce16_dedup)+gc+h_dim*prof.hop_ir_words(2)+64+h_dim*prof.ir_part_comb_resp1152+h_dim*prof.hop_ir_words(1152//8)+16)
 gd=(prof.ir_leaf_exp_recode+bi*dz+f8*prof.ir_comb_loc_1152b+2*(4*prof.ir_fp12_conj+3*aj+prof.ir_ckpt_io))
 ge=ceil_div(gd,2)
 bx={"root":am*ge,"sqr":am*(ga+prof.ir_ckpt_io),"mul":am*(aj+prof.ir_ckpt_io),}
 e0=am*gb
 gf=(ceil_div(D_SURV*prof.ir_crt10_tab3_8e,8)+(a2-D_SURV)*prof.ir_tab3_emit2_extra+a2*prof.ir_tb_extra_hash_rec)
 gg=(ceil_div(a2*(h_dim-1)*prof.ir_part32_1pass_8e,8) if prof.use_direct_h2_scatter else (a2*h_dim*24))+a2*h_dim*prof.hop_ir_words(4)
 gh=57 if prof.p_log2==32 else 41
 bb=1<<gh
 gi=bb*8
 gj=ceil_div(a2*prof.ir_ch_base_4e,4)
 gk=48 if prof.p_log2==32 else 22
 gl=Fraction(2,a0*bb)
 gm=Fraction(2,a0*bb*(1<<gk))
 gn=Fraction(a2*a2)*(Fraction(prof.ir_ch_walk_2x,2)*gl+prof.ir_ch_tag165_cmp*gm)
 go=1*prof.ir_hash_p64_k18+h_dim*prof.ir_part_comb_resp1152+h_dim*prof.hop_ir_words(1152//8)+64
 gp=(2*bu+2*bi*256*a0)*aj+bt*go
 gq=a0*(2*ez)*aj
 gr=a0*a5*3*(1<<18)*prof.ir_tw_gen_pair
 gt=a0*(ceil_div(c5*prof.ir_tbld_tab3_8e,8)+bd*8)
 e1=60000*h_dim*prof.ir_hop_barrier*a0
 gu=2*(4*dz+3*aj)+aj+23*prof.ir_mul_mont
 e2=HEADLINE_VERIFY_CAP*2*(1<<HEADLINE_BSGS_MBABY_LOG2)*gu
 gv=a0*fd*prof.ir_tbld_cmq10
 gw=a0*ceil_div(fe*prof.ir_tbld_modp6_4x,4)
 gx=a0*ceil_div(ff*prof.ir_tbld_modp6_4x,4)
 gy=a0*V65_FUSED_TW_PAIRS_NODE*prof.ir_tw_gen_pair
 gz=a0*ceil_div((bb//8)*prof.ir_ch_zero64_16b,16)
 e3=(gp+gq+gr+gt+e1+e2+gv+gw+gx+gy+gz)
 f3,b2=set(),set()
 f4,f5,f6=set(),set(),set()
 eF=Fraction(0)
 by=Fraction(0)
 ak=Fraction(0)
 for m,(u,v) in enumerate(ae):
  sm=ad[m]
  f4.add(u)
  f5.add(v)
  for x in (u,v):
   if x in f4 and x in f5 and x not in f6:
    f6.add(x)
    by+=sm
   if x not in f3:
    f3.add(x)
    eF+=sm
    ak+=sm*e0
    st=[x]
    while st:
     c=st.pop()
     if c not in b2:
      b2.add(c)
      ak+=sm*bx[ap[c][2]]
      if c in (0,1):
       fp=1-c
       if fp not in b2:
        b2.add(fp)
        ak+=sm*bx["root"]
      for par in ap[c][3]:
       if par not in b2:
        st.append(par)
 for k in range(7*ag):
  sm=ad[a9+k]
  eF+=2*sm
  ak+=2*sm*(bx["root"]+e0)
 eM=sum(ad)
 h0=sum((Fraction(m)+Fraction(1,2))*ad[m] for m in range(ah))
 h1=h_dim*a5*prof.hop_ir_words(N)
 e4=eF*ce
 e5=eM*cg
 e6=eM*gf
 e7=eF*g8+by*h1+eM*g9
 e8=eM*gg
 e9=eM*gj+h0*gn
 ea=eF*cf+eM*ch
 eb=Fraction(e3+prof.ir_setup_val_final)
 h2=(ak+e4+e5+e6+e7+e8+e9+ea+eb)
 bz=n_aux*IR_STREAM_SCAN_PER_ENTRY
 ee=Fraction(prof.ir_gate)+(Fraction(1)-a4)*prof.ir_setup_val_final+a4*h2
 ef=ceil_div(ee.numerator,ee.denominator)
 al=ef+bz
 b3,cj,b4,ck={},{},{},{}
 for m,(u,v) in enumerate(ae):
  b3.setdefault(u,m);cj[u]=m
  b4.setdefault(v,m);ck[v]=m
 c0=ceil_div(a5*N,a0)*8
 eg=(cn+co+cp+KUMMER_PTAB_BYTES_NODE+V65_FUSED_TW_PAIRS_NODE*16+V75_CTINV_SCRATCH_TW_BYTES+CRT10_CONST_BYTES_NODE+be+cd)
 assert eg-(cn+co+cp+KUMMER_PTAB_BYTES_NODE+V65_FUSED_TW_PAIRS_NODE*16+V75_CTINV_SCRATCH_TW_BYTES+CRT10_CONST_BYTES_NODE+cd)==be,"TAB3 bytes dropped from priv_bytes_node!"
 h3=dg*bv+(1<<20)*16
 eh=a5*3*(1<<18)*16+V75_CTINV_SCRATCH_TW_BYTES
 h4=h_dim*a1*2*65536
 bc=h3+eh+h4+eg+gi+(PURE_R8_TILE_SCRATCH_BYTES if prof.use_pure_r8_m32 else 0)
 ei=ceil_div(a5*d,a0)*8
 ej=ceil_div(N,a0)*8
 h5=(a1*br*16+a1*8) if prof.use_direct_h2_scatter else 0
 ek=(a1*au*32+a1*16) if prof.use_direct_h2_scatter else (2*au*32)
 h6=2*aa[h_dim]*bv+sum(aa[1:])*16+2*aa[h_dim]*16+h5
 h7=ba*64+ei+ej+h6+2*br*bv
 c1=ai*32
 h8=ai*16
 h9=2*ej+ei+(ek if prof.use_direct_h2_scatter else c1)
 ha=c1+ek
 af:Dict[int,int]={}
 el:Dict[int,int]={}
 c2=set()
 for m,(u,v) in enumerate(ae):
  for x in (u,v):
   st=[x]
   while st:
    c=st.pop()
    if c not in c2:
     c2.add(c)
     el[c]=m
     for par in ap[c][3]:
      af[par]=max(af.get(par,-1),m)
      if par not in c2:
       st.append(par)
    else:
     for par in ap[c][3]:
      af[par]=max(af.get(par,-1),m)
   af[x]=max(af.get(x,-1),m)
 hb=ba*768
 peak_node=bc
 em=-1
 eo=0
 for m in range(ah):
  if m<a9:
   bk=sum(1 for x in b3 if b3[x]<=m<=cj[x])+sum(1 for x in b4 if b4[x]<=m<=ck[x])
   cw=sum(1 for x in b3 if b3[x]<=m<cj[x])+sum(1 for x in b4 if b4[x]<=m<ck[x])
   ec=sum(hb for jm,lu in af.items() if el.get(jm,0)<=m<lu)
  else:
   bk,cw,ec=2,0,0
  cl=(m+1)*(c1+h8)
  p2=bc+cl+bk*c0+ec+h7
  p3=bc+cl+bk*c0+ec+h9
  p4=bc+cl+cw*c0+ec+ha
  cm=max(p2,p3,p4)
  if cm>peak_node:
   peak_node=cm
   em=m
   eo=bk if cm in (p2,p3) else cw
 peak_global=peak_node*a0
 assert peak_node>=bc>=eg>=be,"Peak/priv node RAM failed to guard TAB3 bytes!"
 assert peak_node<(1<<prof.va_limit_bits),f"Node RAM overflow: {peak_node} >= 2^{prof.va_limit_bits}"
 assert peak_global<=(1<<100),f"Global RAM overflow: {peak_global}"
 hc=e3-e1-e2+prof.ir_setup_val_final
 def _cceil(fr:Fraction)->int:
  return ceil_div(fr.numerator,fr.denominator)
 hd={"inv_ntt":_cceil(a4*e5),"fwd_ntt":_cceil(a4*e4),"fwd_leaf":_cceil(a4*ak),"crt10_tab5":_cceil(a4*e6),"shard_route":_cceil(a4*e8),"bpc_route":_cceil(a4*e7),"chain_hash":_cceil(a4*e9),"preproc":_cceil(a4*eb)+prof.ir_gate,"prologues":_cceil(a4*ea),"aux_stream":bz,}
 return {"prime_cert":{k:v for k,v in fu.items() if k!="specs"},"div_info":fv,"dag_cert":fw,"total_ir":al,"core_ir":ef,"ir_stream":bz,"preproc_run_ir":hc,"peak_node_bytes":peak_node,"peak_node_step":em,"peak_node_u_live":eo,"peak_global_bytes":peak_global,"priv_bytes_node":eg,"l2c_bytes_node":cn,"l5_bytes_node":co,"red_bytes_node":cp,"tab5_bytes_node":be,"loc_comb_bytes_node":cd,"twid_bytes_node":eh+V65_FUSED_TW_PAIRS_NODE*16,"exp_fp_lsh":round(float(db),2),"fp_cap_loss_ub":float(dc),"bucket_ovf_ub":float(dh),"p_run_lb_floor9":math.floor(float(p_run_lb)*1e9)/1e9,"p_succ_lb_floor9":math.floor(float(dl)*1e9)/1e9,"p_gate_floor9":math.floor(float(a4)*1e9)/1e9,"K_gate_hex":hex(dk),"eF":round(float(eF),4),"eConj":round(float(by),4),"eM":round(float(eM),4),"M_max":ah,"comp_exp":hd,"fits_va_cap":peak_node<(1<<prof.va_limit_bits),"fits_global_100":peak_global<=(1<<100),}
def evaluate_headline(include_sensitivity:bool=True,include_ablation:bool=True)->Dict:
 res=evaluate_core(PRIMARY_PROF)
 al=res["total_ir"]
 def _c6(num:int,den:int)->int:
  f=log2_upper_frac(num,den,prec_bits=48,scale_bits=160)
  return ceil_div(f.numerator*1_000_000,f.denominator)
 az=_c6(al,C_REF)
 ep=math.gcd(CLAIM_SCORE_NUM,CLAIM_SCORE_DEN)
 he=(az+CLAIM_RESERVE_NUM==CLAIM_SCORE_NUM and certify_ratio_pow_le_pow2(al,C_REF,CLAIM_SCORE_DEN//ep,CLAIM_SCORE_NUM//ep,prec_bits=256))
 eq=_c6(res["peak_global_bytes"],1)
 er=_c6(res["peak_node_bytes"],1)
 es=_c6(res["preproc_run_ir"],C_REF)
 hf=eq<=DECLARED_RAM_CEIL6_NUM and er<=DECLARED_NODE_RAM_CEIL6_NUM and res["fits_va_cap"] and res["fits_global_100"]
 hg=es<=DECLARED_PREPROC_CEIL6_NUM
 et={}
 if include_sensitivity:
  i6=[("primary_v90_sub8374",PRIMARY_PROF,True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),("v90_10p5x_b164_above_bday",replace(PRIMARY_PROF,prime_tier="10.5x",use_18x_stratified_r8=False,use_16x_zerobar_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,use_allct_inv=False,use_pure_r8_m32=False,use_allct_ip2b=False,ir_pw_mont_tr8_64e=919,lsh_ins_num=17,lsh_ins_den=16,p_lsh_surv_num=1961,p_lsh_surv_den=1962,ir_inv12_crt10_96e=970,ir_idft6_96e=572,ir_dft6_3in_144e=557,ir_dft6_4in_48e=324,ir_fwd12_96e=637),True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),("v90_6x_b172_above_bday",replace(PRIMARY_PROF,prime_tier="6x",use_18x_stratified_r8=False,use_16x_zerobar_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,use_allct_inv=False,use_pure_r8_m32=False,use_allct_ip2b=False,ir_pw_mont_tr8_64e=919,lsh_ins_num=65,lsh_ins_den=64,p_lsh_surv_num=1961,p_lsh_surv_den=1962,ir_inv12_crt10_96e=970,ir_idft6_96e=572,ir_dft6_3in_144e=557,ir_dft6_4in_48e=324,ir_fwd12_96e=637),True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),("v90_track_b_lt256tib_p48",ALT_PROF,True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),("v90_no_ls64_armv80_0ls64",V80_PROF,True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),("v90_eta090_conservative",PRIMARY_PROF,True,"exact_twin",False,9,10),("v90_eta095_v80_level",PRIMARY_PROF,True,"exact_twin",False,19,20),("v90_eta0990_v89_level",PRIMARY_PROF,True,"exact_twin",False,99,100),("v90_eta100_ideal",PRIMARY_PROF,True,"exact_twin",False,1,1),("v90_zero_hsc_uncond",PRIMARY_PROF,False,"cons_s2",True,HSC_ETA_NUM,HSC_ETA_DEN),]
  for lbl,cx,it,tm,iu,en,ed in i6:
   sr=res if lbl=="primary_v90_sub8374" else evaluate_core(cx,use_full_deff=it,twin_mode=tm,use_uncond_surv=iu,eta_num=en,eta_den=ed,)
   c6=_c6(sr["total_ir"],C_REF)
   et[lbl]={"exact_ub":c6/1e6,"claim":(c6+CLAIM_RESERVE_NUM)/1e6,"delta_vs_primary_mbit":round((c6-az)/1000.0,3),"p_run_lb_floor9":sr["p_run_lb_floor9"],"peak_node_eib":round(sr["peak_node_bytes"]/(1<<60),4),"peak_node_tib":round(sr["peak_node_bytes"]/(1<<40),3),}
 abl={}
 if include_ablation:
  f7=replace(PRIMARY_PROF,use_pure_r8_m32=False,use_allct_ip2b=False,ir_pw_mont_tr8_64e=919,ir_fp12_mul_red8=11650,ir_cyclo_sqr_red8=5012,ir_kummer_cmq10_48b=2835)
  i8=[("abl_v88_kernels_on_v90_dag",f7,HSC_ETA_NUM,HSC_ETA_DEN),("abl_no_v90_allct_ip2b_gs_fallback",replace(PRIMARY_PROF,use_allct_ip2b=False,ir_pw_mont_tr8_64e=919),HSC_ETA_NUM,HSC_ETA_DEN),("abl_no_pure_r8_m32_ct_tr8_fallback",replace(PRIMARY_PROF,use_pure_r8_m32=False),HSC_ETA_NUM,HSC_ETA_DEN),("abl_no_v90_red7x50_t49_mul_sqr",replace(PRIMARY_PROF,ir_fp12_mul_red8=11650,ir_cyclo_sqr_red8=5012),HSC_ETA_NUM,HSC_ETA_DEN),("abl_no_v90_zerohalfp_l5_48b_cmq10",replace(PRIMARY_PROF,ir_kummer_cmq10_48b=2835),HSC_ETA_NUM,HSC_ETA_DEN),("abl_v90_kernels_at_eta095",PRIMARY_PROF,19,20),("abl_v90_kernels_at_eta0990",PRIMARY_PROF,99,100),]
  for lbl,cx,en,ed in i8:
   sr=evaluate_core(cx,eta_num=en,eta_den=ed)
   c6=_c6(sr["total_ir"],C_REF)
   abl[lbl]={"exact_ub":c6/1e6,"claim":(c6+CLAIM_RESERVE_NUM)/1e6,"delta_vs_primary_mbit":round((c6-az)/1000.0,3)}
 hh=certify_aux_power_negative_bounds(SCORING_N,CLAIM_SCORE) if SCORING_N>0 else {}
 return {"release_name":RELEASE_NAME,"release_mode":RELEASE_MODE,"track_id":TRACK_ID,"c_ref":C_REF,"scoring_n":SCORING_N,"claim_score_num":CLAIM_SCORE_NUM,"claim_score":CLAIM_SCORE,"exact_ub_num":az,"exact_ub":az/1e6,"within_claim_exact":he,"total_ir_str":str(al),"core_ir_str":str(res["core_ir"]),"ir_stream_str":str(res["ir_stream"]),"breakdown_exp_ir_str":{k:str(v) for k,v in res["comp_exp"].items()},"breakdown_pct":{k:round(100.0*v/al,3) for k,v in res["comp_exp"].items()},"p_run_lb_floor9":res["p_run_lb_floor9"],"p_succ_lb_floor9":res["p_succ_lb_floor9"],"p_gate_floor9":res["p_gate_floor9"],"K_gate_hex":res["K_gate_hex"],"eF":res["eF"],"eConj":res["eConj"],"eM":res["eM"],"M_max":res["M_max"],"exp_fp_lsh":res["exp_fp_lsh"],"fp_cap_loss_ub":res["fp_cap_loss_ub"],"bucket_ovf_ub":res["bucket_ovf_ub"],"peak_node_bytes":res["peak_node_bytes"],"peak_node_step":res["peak_node_step"],"peak_node_u_live":res["peak_node_u_live"],"peak_node_eib":round(res["peak_node_bytes"]/(1<<60),4),"peak_node_tib":round(res["peak_node_bytes"]/(1<<40),3),"peak_node_log2_ceil6":er/1e6,"memory_log2_bytes_ceil6":eq/1e6,"preprocessing_log2_ceil6":es/1e6,"ram_preproc_within_claim_exact":bool(hf and hg),"l2c_eib":round(res["l2c_bytes_node"]/(1<<60),4),"l5_eib":round(res["l5_bytes_node"]/(1<<60),4),"red_eib":round(res["red_bytes_node"]/(1<<60),4),"tab5_gib":round(res["tab5_bytes_node"]/(1<<30),4),"loc_comb_eib":round(res["loc_comb_bytes_node"]/(1<<60),6),"twid_tib":round(res["twid_bytes_node"]/(1<<40),5),"priv_eib":round(res["priv_bytes_node"]/(1<<60),4),"prime_cert":res["prime_cert"],"div_info":res["div_info"],"dag_cert":res["dag_cert"],"zero_kc_v55_cert":verify_zero_kc_v55_jensen_and_seq_ds(),"aux_power_bounds":hh,"sensitivity":et,"ablation":abl,}
if __name__=="__main__":
 import json
 print(json.dumps(evaluate_headline(include_sensitivity=True,include_ablation=True),indent=2))
