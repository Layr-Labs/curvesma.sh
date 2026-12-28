"""Self-contained pure-Fraction ledger for BLS12-381 bls-v105-w45 (Author: odinfree)."""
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
RED384_V81_MAIN_ROWS_NODE=4*(1 << 50)+3*(1 << 49)
RED384_V81_TOP49_ROWS_NODE=(1 << 49)+3584
RED384_V81_ROWS_NODE=RED384_V81_MAIN_ROWS_NODE+RED384_V81_TOP49_ROWS_NODE
RED384_V81_BYTES_NODE=RED384_V81_ROWS_NODE*64
RED384_V65_MAIN_ROWS_NODE=7*(1 << 50)+(1 << 49)
RED384_V65_ROWS_NODE=RED384_V65_MAIN_ROWS_NODE+RED384_V69_T_TOP_ROWS
RED384_V65_BYTES_NODE=RED384_V65_ROWS_NODE*64
PURE_R8_TILE_SCRATCH_BYTES=4096*(1 << 20)
L2C_V81_ROWS_NODE=7*(1 << 48)+(1 << 45)
L2C_V81_BYTES_NODE=L2C_V81_ROWS_NODE*128
L2C_V65_ROWS_NODE=8*(1 << 48)
L2C_V65_BYTES_NODE=L2C_V65_ROWS_NODE*128
L5_V65_ROWS_NODE=3*8*(1 << 48)
L5_V65_BYTES_NODE=L5_V65_ROWS_NODE*64
KUMMER_PTAB_BYTES_NODE=384
CRT10_CONST_BYTES_NODE=960
TAB5_ENTRIES_NODE=TAB5_C_R*(1 << TAB5_CHAR_BITS)+2*(1 << 16)
TAB5_BYTES_NODE=TAB5_ENTRIES_NODE*8
TAB3_T0_ENTRIES_NODE=1 << 48
TAB3_T1_ENTRIES_NODE=1 << 48
TAB3_T2_B156_ENTRIES_NODE=1 << 44
TAB3_T2_B157_ENTRIES_NODE=1 << 45
TAB3_T2_B164_ENTRIES_NODE=1 << 52
TAB3_P1_R32K_ENTRIES_NODE=1 << 15
TAB3_P1_R64K_ENTRIES_NODE=1 << 16
TAB3_B156_ENTRIES_NODE=TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B156_ENTRIES_NODE+TAB3_P1_R32K_ENTRIES_NODE
TAB3_B156_BYTES_NODE=TAB3_B156_ENTRIES_NODE*8
TAB3_B157_ENTRIES_NODE=TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B157_ENTRIES_NODE+TAB3_P1_R64K_ENTRIES_NODE
TAB3_B157_BYTES_NODE=TAB3_B157_ENTRIES_NODE*8
TAB3_B164_ENTRIES_NODE=TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B164_ENTRIES_NODE+TAB3_P1_R64K_ENTRIES_NODE
TAB3_B164_BYTES_NODE=TAB3_B164_ENTRIES_NODE*8
V65_FUSED_TW_PAIRS_NODE=10*(12*(1 << 15)*2+12*(1 << 15)*2+(1 << 16)+(1 << 15)*2+(1 << 15)*2)
V81_IDFT6_TW8_PAIRS_NODE=10*2*(1 << 18)
V75_CTINV_SCRATCH_TW_BYTES=10*37449*8*16
V61_LOC_COMB_W=39
V61_LOC_COMB_ENTRIES=1 <<(V61_LOC_COMB_W-1)
V61_LOC_COMB_BYTES_NODE=V61_LOC_COMB_ENTRIES*1152
L2C_TB_ROWS_NODE=11*(1 << 32)+(1 << 30)
L5_TB_ROWS_NODE=3*(13*(1 << 28)+(1 << 20))
RED384_TB_MAIN_ROWS_NODE=12*(1 << 32)
RED384_TB_ROWS_NODE=RED384_TB_MAIN_ROWS_NODE+RED384_V69_T_TOP_ROWS
@ dataclass(frozen=True)
class V81Profile:
 p_log2:int=31
 h_dim:int=2
 va_limit_bits:int=64
 is_v80:bool=False
 use_l24_dag:bool=True
 use_red7x50:bool=False
 use_cmq0hp:bool=False
 use_zero_f2_io:bool=True
 use_v61_flat64_tables:bool=True
 use_aosoa8_crt:bool=True
 use_v61_loc_comb:bool=True
 use_18x_stratified_r8:bool=True
 use_16x_zerobar_r8:bool=True
 use_v75_ct_inv:bool=True
 use_v75_fwd_untw:bool=True
 use_allct_inv:bool=True
 use_allct_ip2b:bool=True
 use_v95_nolsl_fold:bool=True
 use_direct_h2_scatter:bool=True
 use_pure_r8_m32:bool=True
 use_zero_tr_bo2:bool=True
 use_j0_untw_bar:bool=True
 use_idft6_nobar_x0:bool=True
 use_f26o_sched:bool=True
 use_w42_hybrid_r4:bool=True
 use_w43_r8_12bf_r444:bool=True
 use_w45_v105_kernels:bool=True
 prime_tier:str="18x"
 lsh_b_key:int=LSH_B_KEY
 lsh_ins_num:int=LSH_INS_NUM
 lsh_ins_den:int=LSH_INS_DEN
 p_lsh_surv_num:int=P_LSH_SURV.numerator
 p_lsh_surv_den:int=P_LSH_SURV.denominator
 verify_cap:int=HEADLINE_VERIFY_CAP
 hop_num:int=273
 hop_den:int=256
 ir_gate:int=IR_GATE
 ir_setup_val_final:int=200_000_000
 ir_hop_barrier:int=10
 ir_fp12_conj:int=57
 ir_mul_mont:int=399
 ir_leaf_exp_recode:int=51
 ir_fp12_mul_red8:int=10819
 ir_fp12_mul_red12:int=11881
 ir_cyclo_sqr_red8:int=4773
 ir_cyclo_sqr_red12:int=5800
 ir_kummer_cmq10_48b:int=2250
 ir_kummer_cmq10_32b:int=4425
 ir_crt10_tab3_4e:Fraction=Fraction(1805,3)
 ir_tab3_emit2_extra:int=25
 ir_tb_extra_hash_rec:int=0
 ir_part31_1pass_8e:Fraction=Fraction(97,2)
 ir_part_comb_req_1pass_8e:int=37
 ir_ch_base_4e:Fraction=Fraction(61,1)
 ir_ch_walk:int=5
 ir_ch_tag165_cmp:int=20
 ir_ch_zero64_8b:Fraction=Fraction(33,2)
 ir_comb_loc_1152b:int=127
 ir_part_comb_resp1152:int=78
 ir_ckpt_io:int=94
 ir_hash_p64_k18:int=168
 ir_radix16_pass_4e:int=46
 ir_coalesce16_dedup:int=10
 ir_tbld_cmq10:int=38
 ir_tbld_modp6:Fraction=Fraction(109,8)
 ir_tbld_tab3_8e:int=78
 ir_tw_gen_pair:int=28
 ir_r8_gs_256e:Fraction=Fraction(21912,10)
 ir_r8_gs_nv8_256e:int=2206
 ir_r8_ct_bar_256e:Fraction=Fraction(58275,32)
 ir_r8_ct_bar_nv8_256e:Fraction=Fraction(3659,2)
 ir_r8_ct_nobar_p_256e:Fraction=Fraction(56099,32)
 ir_r8_ct_nobar_p_nv8_256e:Fraction=Fraction(3523,2)
 ir_r8_ct_nobar_m_256e:Fraction=Fraction(56099,32)
 ir_r8_ct_nobar_m_nv8_256e:Fraction=Fraction(3523,2)
 ir_r8_ct_nobar_nv64_256e:Fraction=Fraction(1754,1)
 ir_r8_ct_bar_nv64_256e:Fraction=Fraction(1822,1)
 ir_r8_ct_nobar_m32_256e:Fraction=Fraction(56143,32)
 ir_r8_ct_bar_m32_256e:Fraction=Fraction(58319,32)
 ir_r8_ct_nobar_neg_256e:Fraction=Fraction(14025,8)
 ir_r8_ct_bar_neg_256e:Fraction=Fraction(14569,8)
 ir_r8_ct_untw_128e:Fraction=Fraction(5155,8)
 ir_r8_ct_untw_b4_256e:Fraction=Fraction(6195,4)
 ir_r8_ct_untw_b5_256e:Fraction=Fraction(6451,4)
 ir_r8_ct_untw_b4_neg_256e:Fraction=Fraction(6339,4)
 ir_r8_ct_untw_b5_neg_256e:Fraction=Fraction(6595,4)
 ir_r4x4x4_bot_ppp_64e:Fraction=Fraction(6905,8)
 ir_r4x4x4_bot_bpp_64e:Fraction=Fraction(3581,4)
 ir_r4x4x4_bot_pbp_64e:Fraction=Fraction(3581,4)
 ir_r4x4x4_bot_ppb_64e:Fraction=Fraction(3581,4)
 ir_r4x4x4_bot_bpp_pos_64e:Fraction=Fraction(3709,4)
 ir_r4x4x4_bot_pbp_pos_64e:Fraction=Fraction(3709,4)
 ir_r4x4x4_bot_ppb_pos_64e:Fraction=Fraction(3709,4)
 ir_r8_gs_untw_bar_128e:int=975
 ir_ct_tr8_nobar_64e:Fraction=Fraction(1121,2)
 ir_bo2_3in_tr8_64e:int=578
 ir_bo2_4in_tr8_64e:int=636
 ir_gs_tr8_64e:int=610
 ir_pw_mont_tr8_64e:Fraction=Fraction(2661,4)
 ir_gs_twl_32e:int=274
 ir_bp2b_bar_64e:Fraction=Fraction(494,1)
 ir_bp2b_sa_bar_64e:Fraction=Fraction(485,1)
 ir_bp2b_nobar_64e:int=470
 ir_bp2b_nobar_m_64e:int=470
 ir_idft6_48e:int=342
 ir_idft6_nobar_x0_48e:int=325
 ir_idft6_v95_s4_96e:Fraction=Fraction(3059,4)
 ir_idft6_v95_s1_48e:int=283
 ir_idft6_v95_s2_48e:int=335
 ir_idft6_v95_s3_48e:int=382
 ir_idft6_v95_s5_48e:int=408
 ir_idft6_v95_nb_s4_96e:Fraction=Fraction(2915,4)
 ir_idft6_v95_nb_s1_48e:int=266
 ir_idft6_v95_nb_s2_48e:int=318
 ir_idft6_v95_nb_s3_48e:int=365
 ir_idft6_v95_nb_s5_48e:int=391
 ir_fold_sub2_8e:Fraction=Fraction(59,2)
 ir_dft6_3in_144e:Fraction=Fraction(2395,4)
 ir_dft6_4in_48e:int=323
 ir_fold_surv_32e:Fraction=Fraction(233,2)
 ir_fold_skip_8e:int=0
 ir_fwd12_96e:Fraction=Fraction(2565,4)
 ir_inv12_crt10_96e:Fraction=Fraction(7097,8)
 pro_r8_ct_bar:int=43
 pro_r8_ct_nobar:int=41
 pro_r8_ct_untw:int=51
 pro_r8_ct_untw_bar:int=54
 pro_r4x4x4_bot:int=30
 pro_pw_mont:int=42
 pro_fwd12:int=35
 pro_inv12:int=40
 pro_dft6_3in:int=36
 pro_dft6_4in:int=33
 pro_idft6:int=41
 pro_fold_sub2:int=17
 pro_fold_surv:int=22
 bo1_t_stage0_neg_frac:Fraction=Fraction(4,9)
 bp1_t_stage0_neg_frac:Fraction=Fraction(1,2)
 ip2a_ct_stage0_neg_frac:Fraction=Fraction(1,2)
 def hop_ir_words(self,n_words:int)->int:
  return ceil_div(n_words*self.hop_num,self.hop_den)
 def fp12_lazy_mul_ir(self)->int:
  if not self.use_v61_flat64_tables:
   return self.ir_fp12_mul_red12
  return self.ir_fp12_mul_red8
 def fp12_cyclo_sqr_ir(self)->int:
  if not self.use_v61_flat64_tables:
   return self.ir_cyclo_sqr_red12
  return self.ir_cyclo_sqr_red8
 def kummer_cmq10_ir(self)->int:
  return self.ir_kummer_cmq10_48b if self.use_v61_flat64_tables else self.ir_kummer_cmq10_32b
V76Profile=V81Profile
V75Profile=V81Profile
def _cd_fr(num,den:int)->int:
 f=Fraction(num)
 return ceil_div(f.numerator,den*f.denominator)
PRIMARY_PROF=V81Profile()
PROF_V81_TRACK_B_LS64=V81Profile(
p_log2=48,h_dim=3,va_limit_bits=48,
use_red7x50=False,use_cmq0hp=False,use_zero_f2_io=False,
use_v61_flat64_tables=False,use_aosoa8_crt=False,use_v61_loc_comb=False,
use_18x_stratified_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,use_allct_inv=False,use_allct_ip2b=False,use_v95_nolsl_fold=False,use_direct_h2_scatter=False,use_pure_r8_m32=False,use_zero_tr_bo2=False,use_j0_untw_bar=False,use_idft6_nobar_x0=False,use_f26o_sched=False,use_w42_hybrid_r4=False,use_w43_r8_12bf_r444=False,use_w45_v105_kernels=False,
lsh_b_key=156,lsh_ins_num=33,lsh_ins_den=32,
ir_tb_extra_hash_rec=185,
ir_idft6_48e=286,ir_dft6_3in_144e=557,ir_dft6_4in_48e=324,ir_fwd12_96e=638,ir_inv12_crt10_96e=812,
)
PROF_V81_TRACK_A_V80=V81Profile(
is_v80=True,hop_num=657,hop_den=256,
use_red7x50=False,use_cmq0hp=False,use_zero_f2_io=False,
use_18x_stratified_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,use_allct_inv=False,use_allct_ip2b=False,use_v95_nolsl_fold=False,use_w42_hybrid_r4=False,use_w43_r8_12bf_r444=False,use_w45_v105_kernels=False,
ir_fp12_conj=156,
ir_fp12_mul_red8=16585,
ir_cyclo_sqr_red8=6429,
ir_kummer_cmq10_48b=4170,
ir_crt10_tab3_4e=813,
ir_tab3_emit2_extra=27,
ir_part31_1pass_8e=63,
ir_part_comb_req_1pass_8e=45,
ir_ch_base_4e=82,
ir_ch_walk=9,
ir_ch_zero64_8b=44,
ir_comb_loc_1152b=199,
ir_part_comb_resp1152=187,
ir_ckpt_io=238,
ir_hash_p64_k18=225,
ir_radix16_pass_4e=55,
ir_tbld_cmq10=42,
ir_tbld_modp6=22,
ir_tbld_tab3_8e=82,
ir_r8_gs_256e=2421,ir_r8_gs_nv8_256e=2433,
ir_r8_ct_bar_256e=2420,ir_r8_ct_bar_nv8_256e=2432,
ir_r8_ct_nobar_p_256e=2340,ir_r8_ct_nobar_p_nv8_256e=2352,
ir_r8_ct_nobar_m_256e=2340,ir_r8_ct_nobar_m_nv8_256e=2352,
ir_r8_ct_untw_128e=780,
ir_r8_gs_untw_bar_128e=1044,
ir_ct_tr8_nobar_64e=680,
ir_bo2_3in_tr8_64e=824,
ir_bo2_4in_tr8_64e=824,
ir_gs_tr8_64e=704,
ir_pw_mont_tr8_64e=1056,
ir_gs_twl_32e=320,
ir_bp2b_bar_64e=628,ir_bp2b_sa_bar_64e=628,
ir_bp2b_nobar_64e=628,ir_bp2b_nobar_m_64e=628,
ir_idft6_48e=356,ir_idft6_nobar_x0_48e=356,
ir_dft6_3in_144e=590,
ir_dft6_4in_48e=364,
ir_fold_surv_32e=180,
ir_fold_skip_8e=10,
ir_fwd12_96e=772,
ir_inv12_crt10_96e=828,
)
ALT_PROF=PROF_V81_TRACK_B_LS64
V80_PROF=PROF_V81_TRACK_A_V80
def _r8_block_ir(prof:V81Profile,ne:int,sched:Tuple[str,...],bot:str,gs:bool=False,last_stage_nv8:bool=False,j0_spec:Tuple[Tuple[int,int,int],...]=(),stage0_neg_frac:Fraction=Fraction(0))->Tuple[int,int]:
 n_stages=len(sched)+1
 n_tr=ceil_div(ne,1 <<(3*n_stages))
 body_ir=0
 n_sc=len(sched)
 j0_map={si:(g_j,bm) for si,g_j,bm in j0_spec if bm in(5,7)} if prof.use_j0_untw_bar else{}
 stage_pro=0
 for idx_s,st in enumerate(sched):
  is_nv8=bool(last_stage_nv8 and((gs and idx_s==0) or((not gs) and idx_s==n_sc-1)))
  is_nv64=bool((not gs) and(not prof.is_v80) and((last_stage_nv8 and idx_s==n_sc-2) or(bot=="bp2b" and(not last_stage_nv8) and idx_s==n_sc-1)))
  if st in("ct_bar","ct_nb_p","ct_nb_m"):
   if st=="ct_bar" or not prof.use_16x_zerobar_r8:
    k_base=prof.ir_r8_ct_bar_256e
    k_ir=prof.ir_r8_ct_bar_nv8_256e if is_nv8 else(prof.ir_r8_ct_bar_nv64_256e if is_nv64 else k_base)
    k_neg=prof.ir_r8_ct_bar_neg_256e
    sp_st=74 if prof.is_v80 else prof.pro_r8_ct_bar
   elif st=="ct_nb_p":
    k_base=prof.ir_r8_ct_nobar_p_256e
    k_ir=prof.ir_r8_ct_nobar_p_nv8_256e if is_nv8 else(prof.ir_r8_ct_nobar_nv64_256e if is_nv64 else k_base)
    k_neg=prof.ir_r8_ct_nobar_neg_256e
    sp_st=74 if prof.is_v80 else prof.pro_r8_ct_nobar
   else:
    k_base=prof.ir_r8_ct_nobar_m_256e
    k_ir=prof.ir_r8_ct_nobar_m_nv8_256e if is_nv8 else(prof.ir_r8_ct_nobar_nv64_256e if is_nv64 else k_base)
    k_neg=prof.ir_r8_ct_nobar_neg_256e
    sp_st=74 if prof.is_v80 else prof.pro_r8_ct_nobar
   if is_nv64:
    k_neg=k_ir+(k_neg-k_base)+Fraction(1,16)
   if idx_s==0 and stage0_neg_frac>0 and not prof.is_v80:
    k_ir=stage0_neg_frac*k_neg+(Fraction(1)-stage0_neg_frac)*k_ir
   stage_pro+=sp_st
   if idx_s in j0_map:
    g_j,bm=j0_map[idx_s]
    k_j0=W43_LEGACY_REF["r8_ub5"] if bm==5 else W43_LEGACY_REF["r8_ub7"]
    ne_j0=ne//g_j
    if not prof.is_v80 and g_j>1:
     n_neg_rem=(g_j//4)
     k_rem=Fraction(n_neg_rem,g_j-1)*k_neg+Fraction(g_j-1-n_neg_rem,g_j-1)*k_ir
    else:
     k_rem=k_ir
    body_ir+=_cd_fr(ne_j0*k_j0,256)+_cd_fr((ne-ne_j0)*k_rem,256)
    stage_pro+=W43_LEGACY_REF["p_ub"]
   else:
    body_ir+=_cd_fr(ne*k_ir,256)
  elif st=="ct_untw":
   body_ir+=_cd_fr(ne*prof.ir_r8_ct_untw_128e,128)
   stage_pro+=74 if prof.is_v80 else prof.pro_r8_ct_untw
  elif st=="gs":
   k_ir=prof.ir_r8_gs_nv8_256e if is_nv8 else prof.ir_r8_gs_256e
   body_ir+=_cd_fr(ne*k_ir,256)
   stage_pro+=74
  elif st=="gs_untw_bar":
   body_ir+=ceil_div(ne*prof.ir_r8_gs_untw_bar_128e,128)
   stage_pro+=74
  else:
   raise ValueError(f"Unknown stage {st!r}")
 if bot=="ct_tr8_nobar":
  k_b=prof.ir_ct_tr8_nobar_64e if prof.use_16x_zerobar_r8 else prof.ir_bo2_3in_tr8_64e
  bot_ir,bot_p=_cd_fr(ne*k_b,64),37
 elif bot=="r8_ct_nobar":
  k_b=prof.ir_r8_ct_nobar_p_256e if prof.use_16x_zerobar_r8 else prof.ir_r8_ct_bar_256e
  bot_ir,bot_p=_cd_fr(ne*k_b,256),(prof.pro_r8_ct_nobar if prof.use_16x_zerobar_r8 else prof.pro_r8_ct_bar)
 elif bot=="r8_ct_nobar_exit":
  k_b=W43_LEGACY_REF["r8_nb_ex"] if prof.use_16x_zerobar_r8 else W43_LEGACY_REF["r8_b_ex"]
  bot_ir,bot_p=_cd_fr(ne*k_b,256),(W43_LEGACY_REF["p_nb_ex"] if prof.use_16x_zerobar_r8 else W43_LEGACY_REF["p_b_ex"])
 elif bot=="r8_ct_bar_exit":
  bot_ir,bot_p=_cd_fr(ne*W43_LEGACY_REF["r8_b_ex"],256),W43_LEGACY_REF["p_b_ex"]
 elif bot=="r8_ct_nobar_m":
  k_b=prof.ir_r8_ct_nobar_m_256e if prof.use_16x_zerobar_r8 else prof.ir_r8_ct_bar_256e
  bot_ir,bot_p=_cd_fr(ne*k_b,256),(prof.pro_r8_ct_nobar if prof.use_16x_zerobar_r8 else prof.pro_r8_ct_bar)
 elif bot=="r8_ct_bar":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_r8_ct_bar_256e,256),prof.pro_r8_ct_bar
 elif bot in("r8_m32_p","r8_m32_m"):
  k_m=prof.ir_r8_ct_nobar_m32_256e if prof.use_pure_r8_m32 else prof.ir_ct_tr8_nobar_64e*4
  bot_ir,bot_p=_cd_fr(ne*k_m,256),(prof.pro_r8_ct_nobar if prof.use_pure_r8_m32 else 37)
 elif bot=="r8_m32_b":
  k_m=prof.ir_r8_ct_bar_m32_256e if prof.use_pure_r8_m32 else prof.ir_bp2b_bar_64e*4
  bot_ir,bot_p=_cd_fr(ne*k_m,256),(prof.pro_r8_ct_bar if prof.use_pure_r8_m32 else W43_LEGACY_REF["p_bp2b_b"])
 elif bot=="bo2_3in":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_bo2_3in_tr8_64e,64),47
 elif bot=="bo2_4in":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_bo2_4in_tr8_64e,64),46
 elif bot=="bp2b":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_bp2b_bar_64e,64),W43_LEGACY_REF["p_bp2b_b"]
 elif bot=="bp2b_sa":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_bp2b_sa_bar_64e,64),W43_LEGACY_REF["p_bp2b_b"]
 elif bot=="bp2b_nobar":
  k_bn=prof.ir_bp2b_nobar_64e if prof.use_18x_stratified_r8 else prof.ir_bp2b_bar_64e
  bot_ir,bot_p=_cd_fr(ne*k_bn,64),(W43_LEGACY_REF["p_bp2b_nb"] if prof.use_18x_stratified_r8 else W43_LEGACY_REF["p_bp2b_b"])
 elif bot=="bp2b_nobar_m":
  k_bn=prof.ir_bp2b_nobar_m_64e if prof.use_18x_stratified_r8 else prof.ir_bp2b_bar_64e
  bot_ir,bot_p=_cd_fr(ne*k_bn,64),(W43_LEGACY_REF["p_bp2b_nb"] if prof.use_18x_stratified_r8 else W43_LEGACY_REF["p_bp2b_b"])
 elif bot=="pw_mont":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_pw_mont_tr8_64e,64),44
 elif bot=="gs_tr8":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_gs_tr8_64e,64),32
 elif bot=="gs_twl8":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_gs_twl_32e,32),26
 else:
  raise ValueError(f"Unknown bottom stage {bot!r}")
 return body_ir+bot_ir,n_tr*(stage_pro+bot_p)
_HYB43_BITS={"r8u":3,"r8":3,"r8_nv64":3,"r8_m32":3,"r8_nv8":3,"r8_ex":3,"r4x4x4":6,"r4x4x4_pos":6}
def _w43_hybrid_block_ir(prof:V81Profile,ne:int,total_bits:int,kinds:Tuple[str,...],sched:str,j0_spec:Tuple[Tuple[int,int,int],...]=(),stage0_neg_frac:Fraction=Fraction(0),j0_s1_neg_frac:Fraction=Fraction(0))->Tuple[int,int]:
 assert sum(_HYB43_BITS[k] for k in kinds)==total_bits
 n_tr=ceil_div(ne,1 << total_bits)
 valid_j0=(4,5) if prof.use_w45_v105_kernels else (5,7)
 j0_map={si:(g_j,bm) for si,g_j,bm in j0_spec if bm in valid_j0} if prof.use_j0_untw_bar else{}
 body_ir=0;stage_pro=0;pos=0
 for si,kd in enumerate(kinds):
  if kd in("r4x4x4","r4x4x4_pos"):
   pat=sched[pos:pos+3];pos+=3
   if kd=="r4x4x4":
    _m={"PPP":prof.ir_r4x4x4_bot_ppp_64e,"BPP":prof.ir_r4x4x4_bot_bpp_64e,"PBP":prof.ir_r4x4x4_bot_pbp_64e,"PPB":prof.ir_r4x4x4_bot_ppb_64e}
   else:
    _m={"BPP":prof.ir_r4x4x4_bot_bpp_pos_64e,"PBP":prof.ir_r4x4x4_bot_pbp_pos_64e,"PPB":prof.ir_r4x4x4_bot_ppb_pos_64e}
   body_ir+=_cd_fr(ne*_m[pat],64)
   stage_pro+=prof.pro_r4x4x4_bot
  else:
   ch=sched[pos];pos+=1;is_b=(ch=="B")
   if kd=="r8u":
    assert ch=="U"
    body_ir+=_cd_fr(ne*prof.ir_r8_ct_untw_128e,128)
    stage_pro+=prof.pro_r8_ct_untw
   else:
    if kd=="r8":
     k_ir=prof.ir_r8_ct_bar_256e if is_b else prof.ir_r8_ct_nobar_p_256e
     sp_st=prof.pro_r8_ct_bar if is_b else prof.pro_r8_ct_nobar
     if si==0 and stage0_neg_frac>0:
      k_neg=prof.ir_r8_ct_bar_neg_256e if is_b else prof.ir_r8_ct_nobar_neg_256e
      k_ir=max(k_ir,stage0_neg_frac*k_neg+(Fraction(1)-stage0_neg_frac)*k_ir)
      stage_pro+=sp_st
    elif kd=="r8_nv64":
     k_ir=prof.ir_r8_ct_bar_nv64_256e if is_b else prof.ir_r8_ct_nobar_nv64_256e
     sp_st=prof.pro_r8_ct_bar if is_b else prof.pro_r8_ct_nobar
    elif kd=="r8_m32":
     k_ir=prof.ir_r8_ct_bar_m32_256e if is_b else prof.ir_r8_ct_nobar_m32_256e
     sp_st=prof.pro_r8_ct_bar if is_b else prof.pro_r8_ct_nobar
    elif kd=="r8_nv8":
     k_ir=prof.ir_r8_ct_bar_nv8_256e if is_b else prof.ir_r8_ct_nobar_p_nv8_256e
     sp_st=prof.pro_r8_ct_bar if is_b else prof.pro_r8_ct_nobar
    elif kd=="r8_ex":
     k_ir=W43_LEGACY_REF["r8_b_ex"] if is_b else W43_LEGACY_REF["r8_nb_ex"]
     sp_st=W43_LEGACY_REF["p_b_ex"] if is_b else W43_LEGACY_REF["p_nb_ex"]
    else:
     raise ValueError(f"Unknown hybrid kind {kd!r}")
    stage_pro+=sp_st
    if si in j0_map:
     g_j,bm=j0_map[si]
     if prof.use_w45_v105_kernels:
      k_pos=prof.ir_r8_ct_untw_b4_256e if bm==4 else prof.ir_r8_ct_untw_b5_256e
      if si==1 and j0_s1_neg_frac>0:
       k_neg_j0=prof.ir_r8_ct_untw_b4_neg_256e if bm==4 else prof.ir_r8_ct_untw_b5_neg_256e
       k_j0=j0_s1_neg_frac*k_neg_j0+(Fraction(1)-j0_s1_neg_frac)*k_pos
       stage_pro+=prof.pro_r8_ct_untw_bar
      else:
       k_j0=k_pos
     else:
      k_j0=W43_LEGACY_REF["r8_ub5"] if bm==5 else W43_LEGACY_REF["r8_ub7"]
     ne_j0=ne//g_j
     body_ir+=_cd_fr(ne_j0*k_j0,256)+_cd_fr((ne-ne_j0)*k_ir,256)
     stage_pro+=prof.pro_r8_ct_untw_bar+(sp_st if g_j>=64 else 0)
    else:
     body_ir+=_cd_fr(ne*k_ir,256)
 assert pos==len(sched),f"Hybrid sched len mismatch: {pos} != {len(sched)}"
 return body_ir,n_tr*stage_pro
_HYB_BITS={"r8u":3,"r8":3,"r8_m32":3,"r8_ex":3,"r4":2,"r4_n32":2,"r4_n8":2,"r4_n2":2,"r4x4":4,"r4x4_pos":4}
def _hybrid_block_ir(prof:V81Profile,ne:int,total_bits:int,kinds:Tuple[str,...],sched:str,j0_spec:Tuple[Tuple[int,int,int],...]=(),stage0_neg_frac:Fraction=Fraction(0))->Tuple[int,int]:
 assert sum(_HYB_BITS[k] for k in kinds)==total_bits
 n_tr=ceil_div(ne,1 << total_bits)
 j0_map={si:(g_j,bm) for si,g_j,bm in j0_spec if bm==3} if prof.use_j0_untw_bar else{}
 body_ir=0;stage_pro=0;pos=0;R=W42_R4_REF
 for si,kd in enumerate(kinds):
  if kd in("r4x4","r4x4_pos"):
   pair=sched[pos:pos+2];pos+=2
   k_b=(R["nn"] if pair=="PP" else(R["bn"] if pair=="BP" else R["nb"])) if kd=="r4x4" else(R["bn_pos"] if pair=="BP" else R["nb_pos"])
   body_ir+=_cd_fr(ne*k_b,64);stage_pro+=R["p_bot"]
  else:
   ch=sched[pos];pos+=1;is_b=(ch=="B")
   if kd=="r8u":
    assert ch=="U";body_ir+=_cd_fr(ne*prof.ir_r8_ct_untw_128e,128);stage_pro+=prof.pro_r8_ct_untw
   elif kd=="r8":
    k_ir=prof.ir_r8_ct_bar_256e if is_b else prof.ir_r8_ct_nobar_p_256e
    if si==0 and stage0_neg_frac>0:
     k_neg=prof.ir_r8_ct_bar_neg_256e if is_b else prof.ir_r8_ct_nobar_neg_256e
     k_ir=max(k_ir,stage0_neg_frac*k_neg+(Fraction(1)-stage0_neg_frac)*k_ir)
    body_ir+=_cd_fr(ne*k_ir,256);stage_pro+=prof.pro_r8_ct_bar if is_b else prof.pro_r8_ct_nobar
   elif kd=="r8_m32":
    body_ir+=_cd_fr(ne*(prof.ir_r8_ct_bar_m32_256e if is_b else prof.ir_r8_ct_nobar_m32_256e),256);stage_pro+=prof.pro_r8_ct_bar if is_b else prof.pro_r8_ct_nobar
   elif kd=="r8_ex":
    body_ir+=_cd_fr(ne*(W43_LEGACY_REF["r8_b_ex"] if is_b else W43_LEGACY_REF["r8_nb_ex"]),256);stage_pro+=W43_LEGACY_REF["p_b_ex"] if is_b else W43_LEGACY_REF["p_nb_ex"]
   elif kd in("r4","r4_n32","r4_n8","r4_n2"):
    stage_pro+=R["p_b"] if is_b else R["p_nb"]
    if kd=="r4_n2":
     body_ir+=_cd_fr(ne*(R["r4_n2_b"] if is_b else R["r4_n2_nb"]),64)
    else:
     k_ir=R[f"{kd}_{'b' if is_b else 'nb'}"]
     if si in j0_map:
      g_j,_=j0_map[si];ne_j0=ne//g_j
      body_ir+=_cd_fr(ne_j0*R["r4_ub3"],256)+_cd_fr((ne-ne_j0)*k_ir,256);stage_pro+=R["p_ub3"]
     else:
      body_ir+=_cd_fr(ne*k_ir,256)
   else:
    raise ValueError(f"Unknown hybrid kind {kd!r}")
 assert pos==len(sched),f"Hybrid sched len mismatch: {pos} != {len(sched)}"
 return body_ir,n_tr*stage_pro
def evaluate_core(
prof:V81Profile=PRIMARY_PROF,
use_full_deff:bool=True,
twin_mode:str="exact_twin",
use_uncond_surv:bool=False,
eta_num:int=HSC_ETA_NUM,
eta_den:int=HSC_ETA_DEN,
n_aux:int=SCORING_N,
c_ref:int=C_REF,
)->Dict:
 P_proc=1 << prof.p_log2
 h_dim=prof.h_dim
 b_lo=prof.p_log2//h_dim
 b_hi=ceil_div(prof.p_log2,h_dim)
 R_0=1 << b_lo
 R_1=1 << b_hi
 R_max=R_1
 d=HEADLINE_D
 N=HEADLINE_N
 n_orb=d//12
 n_cosets=(BLS_R-1)//d
 p_lsh=Fraction(prof.p_lsh_surv_num,prof.p_lsh_surv_den)
 p1_s=P1_SURV*p_lsh
 p2_s=P2_TWIN*p_lsh
 p3_s=P3_TRIPLE*p_lsh
 lam1_surv=Fraction(D_SURV*D_SURV*d,BLS_R)*p_lsh
 d_ins=ceil_div(D_SURV*prof.lsh_ins_num,prof.lsh_ins_den)
 prime_cert=verify_v76_primes(prof.prime_tier)
 div_info=verify_r_minus_1_and_p3x49()
 if prof.use_l24_dag:
  nodes,edges_dir,n_fb_blocks=L24_DAG_NODES,L24_EDGES_PRIMARY,L24_N_FB_BLOCKS
  dag_name="L24_SZD1_M33_1MUL_CORE"
 else:
  nodes,edges_dir,n_fb_blocks=V65_DAG_NODES,V65_EDGES_PRIMARY,V65_N_FB_BLOCKS
  dag_name="V65_CRT10_DEEP_V15"
 dag_cert=verify_dag_algebra_cert(edges_dir,nodes,dag_name)
 cen=exact_4set_census(nodes,edges_dir)
 M_g1=len(edges_dir)
 M_max=M_g1+7*n_fb_blocks
 used_v_g1=sorted({x for e in edges_dir for x in e})
 n_verts_tot=len(used_v_g1)+14*n_fb_blocks
 p_distinct_loss=Fraction(n_verts_tot*(n_verts_tot-1)//2,n_cosets)
 p_zero_loss=Fraction(n_verts_tot+M_max*d,BLS_R)
 p_bad_tot=p_distinct_loss+p_zero_loss
 S_prev=Fraction(1)
 M_prev=M_g1
 surv_uncond:List[Fraction]=[Fraction(1)]*M_g1
 for _ in range(n_fb_blocks):
  mb=7
  p_S=Fraction(M_prev*D_SURV*d,BLS_R)*p_lsh
  mu_e=Fraction(M_prev)*lam1_surv
  two_S2_e=(mu_e*mu_e-Fraction(D_SURV)*p_S*p_S)/(p_lsh*p_lsh)
  p_e=_dawson_sankoff_hit_lb_exact(mu_e,two_S2_e)
  for ti in range(mb):
   mu_t=Fraction(ti*M_prev)*lam1_surv
   if mu_t==0:
    surv_uncond.append(min(Fraction(1),S_prev+p_bad_tot))
   else:
    two_S2_t=(mu_t*mu_t-Fraction(ti*D_SURV)*p_S*p_S)/(p_lsh*p_lsh)
    miss_t=min(Fraction(1)-_dawson_sankoff_hit_lb_exact(mu_t,two_S2_t),(Fraction(1)-p_e)**ti)
    surv_uncond.append(min(Fraction(1),S_prev*miss_t+p_bad_tot))
  mu_b=Fraction(mb*M_prev)*lam1_surv
  two_S2_b=(mu_b*mu_b-Fraction(mb*D_SURV)*p_S*p_S)/(p_lsh*p_lsh)
  miss_b=min(Fraction(1)-_dawson_sankoff_hit_lb_exact(mu_b,two_S2_b),(Fraction(1)-p_e)**mb)
  S_prev*=miss_b
  M_prev+=mb
 p_cov_uncond_lb=Fraction(1)-S_prev
 m_pad_tile=ceil_div(d_ins,P_proc)
 cap_nb_tile=ceil_div(CAP_NODE_PCT*m_pad_tile,100)
 cap_eb_h0=max(CAP_EDGE_FLOOR,ceil_div(CAP_EDGE_PCT*m_pad_tile,100*R_0))
 cap_eb_h1=max(CAP_EDGE_FLOOR,ceil_div(CAP_EDGE_PCT*m_pad_tile,100*R_1))
 cap_eb_tile=cap_eb_h1
 b_key_tier=prof.lsh_b_key if prof.prime_tier in("18x","16x") else(164 if prof.prime_tier=="10.5x" else 172)
 use_tab3=bool(prof.use_v61_flat64_tables and b_key_tier in(156,157,164))
 if use_tab3 and b_key_tier==156:
  tab3_total_entries=TAB3_B156_ENTRIES_NODE
  tab5_bytes_node=TAB3_B156_BYTES_NODE
 elif use_tab3 and b_key_tier==157:
  tab3_total_entries=TAB3_B157_ENTRIES_NODE
  tab5_bytes_node=TAB3_B157_BYTES_NODE
 elif use_tab3 and b_key_tier==164:
  tab3_total_entries=TAB3_B164_ENTRIES_NODE
  tab5_bytes_node=TAB3_B164_BYTES_NODE
 else:
  tab3_total_entries=TAB5_ENTRIES_NODE if b_key_tier in(156,157) else(5*(1 << 28)+2*(1 << 16))
  tab5_bytes_node=tab3_total_entries*8
 vcap=prof.verify_cap
 n_tot_ins_wc=M_max*d_ins
 n_pairs_tot_wc=n_tot_ins_wc*(n_tot_ins_wc-1)//2
 exp_fp_period=Fraction(n_pairs_tot_wc*2*HFP_K_MAX,n_cosets*(n_cosets-1))
 exp_fp_lsh=Fraction(n_pairs_tot_wc,1 << b_key_tier)
 n_triv_det=L24_TRIV_MU6_COLLS if prof.use_l24_dag else 0
 fp_cap_loss_ub=min(Fraction(1),(exp_fp_period+exp_fp_lsh+Fraction(n_triv_det))/Fraction(vcap))
 fp_cap_loss_ub_no_triv=min(Fraction(1),(exp_fp_period+exp_fp_lsh)/Fraction(vcap))
 if prof.p_log2 in(31,32) and h_dim==2:
  c_r=TAB3_C_R if use_tab3 else TAB5_C_R
  mu_gs=Fraction(d_ins,R_0)
  n_sl_ub=ceil_div(102*d_ins,100*R_0)
  del_gs=Fraction(n_sl_ub)-mu_gs-vcap
  p_gs=min(Fraction(1),Fraction(R_0)*(mu_gs+(3**(c_r+1))*(mu_gs**2))/(del_gs**4))
  mu_hn=Fraction(m_pad_tile)
  del_hn=Fraction(cap_nb_tile)-mu_hn-vcap
  p_hn=min(Fraction(1),Fraction(P_proc)*(mu_hn+(3**(c_r+1))*(mu_hn**2))/(del_hn**4))
  mu_h0=Fraction(m_pad_tile,R_0)
  del_h0=Fraction(cap_eb_h0)-mu_h0-vcap
  p_h0=min(Fraction(1),Fraction(P_proc*R_0)*(mu_h0+(3**(c_r+1))*(mu_h0**2))/(del_h0**4))
  mu_h1=Fraction(cap_nb_tile,R_1)
  del_h1=Fraction(cap_eb_h1)-mu_h1-vcap
  p_h1=min(Fraction(1),Fraction(P_proc*R_1)*(mu_h1+(3**c_r)*(mu_h1**2))/(del_h1**4))
  mu_fn=Fraction(n_sl_ub,R_1)
  del_fn=Fraction(cap_nb_tile)-mu_fn-vcap
  p_fn=min(Fraction(1),Fraction(P_proc)*(mu_fn+(3**c_r)*(mu_fn**2))/(del_fn**4))
  p_node_ovf_1=p_gs+p_hn+p_fn
  p_edge_ovf_1=p_h0+p_h1
 else:
  p_nm=Fraction(1,P_proc)
  mu_n=Fraction(d_ins)*p_nm
  del_n=Fraction(cap_nb_tile)-mu_n
  m6_n=p_nm*d_ins+25*(p_nm**2)*(d_ins**2)+15*(p_nm**3)*(d_ins**3)
  p_node_ovf_1=min(Fraction(1),Fraction(P_proc)*m6_n/(del_n**6))
  p_em=Fraction(1,P_proc*R_max)
  mu_e_b=Fraction(d_ins)*p_em
  del_e_b=Fraction(cap_eb_tile)-mu_e_b
  m6_e=p_em*d_ins+25*(p_em**2)*(d_ins**2)+15*(p_em**3)*(d_ins**3)
  p_edge_ovf_1=min(Fraction(1),Fraction(h_dim*P_proc*R_max)*m6_e/(del_e_b**6))
 s2_comb=_stirling2_assoc2_row(COMB_HASH_K_WISE)
 p_bin_lo=Fraction(1 <<(64-b_lo),COMB_P64_PRIME)
 p_bin=Fraction(1 <<(64-b_hi),COMB_P64_PRIME)
 leaves_per_node=ceil_div(n_orb,P_proc)
 comb_batches=max(COMB_BATCHES_PER_VERT,1 << max(5,48-prof.p_log2+5))
 while comb_batches>1 and(leaves_per_node//comb_batches)<8000*R_max:
  comb_batches//=2
 b_loc_sweep=ceil_div(leaves_per_node,comb_batches)
 comb_caps=[b_loc_sweep]
 for _ in range(h_dim):
  comb_caps.append(ceil_div(comb_caps[-1]*COMB_STAGE_GROWTH_PCT,100))
 cap_comb_edge=(comb_caps[h_dim-1]*3)//R_0+(1 << 16)
 p_comb_sw=Fraction(0)
 for st_i in range(h_dim):
  u_s=comb_caps[st_i]
  r_st=R_0 if(h_dim==2 and st_i==0) else R_max
  pb_st=p_bin_lo if(h_dim==2 and st_i==0) else p_bin
  mu_cn=Fraction(r_st*u_s)*pb_st
  del_cn=Fraction(comb_caps[st_i+1])-mu_cn
  m18_cn=(Fraction(r_st)**18)*sum(s2_comb[r_i]*((mu_cn/r_st)**r_i) for r_i in range(1,10))
  p_comb_sw+=min(Fraction(1),Fraction(P_proc)*m18_cn/(del_cn**18))
  mu_ce=Fraction(u_s)*pb_st
  del_ce=Fraction(cap_comb_edge)-mu_ce
  m18_ce=sum(s2_comb[r_i]*(mu_ce**r_i) for r_i in range(1,10))
  p_comb_sw+=min(Fraction(1),Fraction(P_proc*r_st)*m18_ce/(del_ce**18))
 if prof.use_v61_loc_comb:
  n_dist_win,n_loc_win=3,1
  rem_bits=255-V61_LOC_COMB_W
  w_d=ceil_div(rem_bits,3)
  top_entries=ceil_div(BLS_R,1 <<(V61_LOC_COMB_W+2*w_d+1))
  comb_entries_1base=2*(1 <<(w_d-1))+top_entries
  loc_comb_entries_1base=V61_LOC_COMB_ENTRIES
  loc_comb_bytes_node=V61_LOC_COMB_BYTES_NODE
 else:
  n_dist_win,n_loc_win=4,0
  top_entries=ceil_div(BLS_R,1 << 193)
  comb_entries_1base=3*(1 << 63)+top_entries
  loc_comb_entries_1base=0
  loc_comb_bytes_node=0
 comb_entries_tbl=comb_entries_1base
 comb_elem_bytes=1152
 p_tbl_node=(p_bin_lo**(h_dim-(prof.p_log2%h_dim)))*(p_bin**(prof.p_log2%h_dim))
 if prof.p_log2%h_dim==0:
  p_tbl_node=p_bin**h_dim
 mu_tbl=Fraction(comb_entries_tbl)*p_tbl_node
 cap_tbl_node=ceil_div(COMB_TBL_NODE_PCT*ceil_div(comb_entries_tbl,P_proc),100)
 del_tbl=Fraction(cap_tbl_node)-mu_tbl
 m18_tbl=sum(s2_comb[r_i]*(mu_tbl**r_i) for r_i in range(1,10))
 p_comb_tbl_ovf=min(Fraction(1),Fraction(P_proc)*m18_tbl/(del_tbl**18))
 comb_ovf_ub=Fraction((1+7*n_fb_blocks)*n_dist_win*comb_batches+1)*p_comb_sw+p_comb_tbl_ovf
 bucket_ovf_ub=Fraction(M_max)*(p_node_ovf_1+p_edge_ovf_1)+comb_ovf_ub
 sampler_loss_ub=Fraction(1,1 << 64)
 p_run_lb=p_cov_uncond_lb-p_bad_tot-bucket_ovf_ub-fp_cap_loss_ub-sampler_loss_ub
 target_frac=Fraction(P_SUCC_TARGET_NUM,P_SUCC_TARGET_DEN)
 req_frac=(target_frac*(1 << 128))/p_run_lb
 K_gate=ceil_div(req_frac.numerator,req_frac.denominator)
 p_gate_frac=Fraction(K_gate,1 << 128)
 p_succ_lb=p_gate_frac*p_run_lb
 assert p_run_lb>=Fraction(999,1000),f"p_run_lb too low: {float(p_run_lb)}"
 assert p_succ_lb>=target_frac
 if use_uncond_surv:
  surv_fracs=list(surv_uncond)
 else:
  eta=Fraction(eta_num,eta_den)
  surv_fracs=[]
  for m in range(M_g1):
   if m==0:
    surv_fracs.append(Fraction(1))
   else:
    if not use_full_deff:
     deff_m=p1_s*Fraction(cen["step_c1"][m]+cen["step_c2"][m]+cen["step_c3"][m])
    elif twin_mode=="cons_s2":
     deff_m=p1_s*(Fraction(cen["step_c1"][m]+cen["step_c2"][m]+cen["step_c3"][m])+cen["step_shr"][m]+cen["step_self"][m])
    else:
     deff_m=(
p1_s*cen["step_c1"][m]+p2_s*cen["step_c2"][m]+p3_s*cen["step_c3"][m]
+p2_s*(cen["step_shr"][m]+cen["step_self"][m])
)
    lam_m=deff_m*Fraction(d*d,n_cosets)
    surv_fracs.append(Fraction(1) if lam_m==0 else min(surv_uncond[m],exact_exp_neg_ub(eta*lam_m)+p_bad_tot))
  c1e,c2e,c3e=cen["end_c1_c2_c3"]
  if not use_full_deff:
   df_end=p1_s*Fraction(c1e+c2e+c3e)
   m_fb_self=Fraction(0)
  elif twin_mode=="cons_s2":
   df_end=p1_s*(Fraction(c1e+c2e+c3e)+cen["step_shr"][-1]+cen["step_self"][-1])
   m_fb_self=p1_s
  else:
   df_end=p1_s*c1e+p2_s*c2e+p3_s*c3e+p2_s*(cen["step_shr"][-1]+cen["step_self"][-1])
   m_fb_self=p2_s
  for k in range(7*n_fb_blocks):
   m=M_g1+k
   deff_m=df_end+p1_s*Fraction(k*M_g1+k*(k-1)//2)+m_fb_self*Fraction(k,4)
   lam_m=deff_m*Fraction(d*d,n_cosets)
   surv_fracs.append(min(surv_uncond[m],exact_exp_neg_ub(eta*lam_m)+p_bad_tot))
 if prof.p_log2<=32:
  fwd_route_1p=h_dim*prof.hop_ir_words(d)
  inv_route_1p=h_dim*prof.hop_ir_words(D_SURV)
 else:
  k_pre,k_post=(1,2) if h_dim==3 else(2,2)
  fwd_route_1p=k_pre*prof.hop_ir_words(d)+k_post*prof.hop_ir_words(N)
  inv_route_1p=k_post*prof.hop_ir_words(N)+k_pre*prof.hop_ir_words(D_SURV)
 n_k_4in=HEADLINE_N2-3*(1 << 48)
 n_k_3in=(1 << 48)-n_k_4in
 N_3in_elems=HEADLINE_K*HEADLINE_N1*6*n_k_3in
 N_4in_elems=HEADLINE_K*HEADLINE_N1*6*n_k_4in
 assert N_3in_elems+N_4in_elems==N
 d_3in=HEADLINE_K*HEADLINE_N1*3*n_k_3in
 d_4in=HEADLINE_K*HEADLINE_N1*4*n_k_4in
 assert d_3in+d_4in==d
 ir_fold_mask_1p=_cd_fr(D_SURV*prof.ir_fold_surv_32e,32)+ceil_div((d-D_SURV)*prof.ir_fold_skip_8e,8)
 pro_fold_mask_1p=P_proc*prof.pro_fold_surv
 t_cnt=HEADLINE_T_CRT
 ir_fwd12=_cd_fr(d*prof.ir_fwd12_96e,96)
 ir_inv12=_cd_fr(D_SURV*prof.ir_inv12_crt10_96e,96)
 pro_f12=P_proc*prof.pro_fwd12
 pro_i12=P_proc*(2*prof.pro_inv12 if prof.use_w45_v105_kernels else prof.pro_inv12)
 ir_dft6_f=_cd_fr(N_3in_elems*prof.ir_dft6_3in_144e,144)+ceil_div(N_4in_elems*prof.ir_dft6_4in_48e,48)
 pro_dft6_f=P_proc*(prof.pro_dft6_3in+prof.pro_dft6_4in)
 if prof.use_v95_nolsl_fold:
  _S48=1 << 48;_off=HEADLINE_N2-3*_S48;_Wov=2*HEADLINE_N2-6*_S48
  _n1,_n2,_n3,_n4,_n5=_off,_Wov-1-_off,_off,(_S48-_off)-(_Wov-1+_off)+1,_off-1
  assert _n1+_n2+_n3+_n4+_n5==_S48
  _kn1=HEADLINE_K*HEADLINE_N1
  ir_idft6_i=_kn1*(ceil_div(_n1*prof.ir_idft6_v95_s1_48e,8)+ceil_div(_n2*prof.ir_idft6_v95_s2_48e,8)+ceil_div(_n3*prof.ir_idft6_v95_s3_48e,8)+_cd_fr(_n4*prof.ir_idft6_v95_s4_96e,16)+ceil_div(_n5*prof.ir_idft6_v95_s5_48e,8))
  ir_idft6_i_nb=_kn1*(ceil_div(_n1*prof.ir_idft6_v95_nb_s1_48e,8)+ceil_div(_n2*prof.ir_idft6_v95_nb_s2_48e,8)+ceil_div(_n3*prof.ir_idft6_v95_nb_s3_48e,8)+_cd_fr(_n4*prof.ir_idft6_v95_nb_s4_96e,16)+ceil_div(_n5*prof.ir_idft6_v95_nb_s5_48e,8))
  ir_fold_mask_1p=_kn1*(_cd_fr(_n1*prof.ir_fold_sub2_8e,8)+_cd_fr(_n1*prof.ir_fold_surv_32e,32))
  pro_idft6_i=P_proc*(5*prof.pro_idft6)
  pro_fold_mask_1p=P_proc*(prof.pro_fold_sub2+prof.pro_fold_surv)
 else:
  ir_idft6_i=_cd_fr(N*prof.ir_idft6_48e,48)
  ir_idft6_i_nb=_cd_fr(N*prof.ir_idft6_nobar_x0_48e,48)
  pro_idft6_i=P_proc*40
 if prof.use_18x_stratified_r8 and prof.use_v75_ct_inv and prof.use_v75_fwd_untw and prof.use_w43_r8_12bf_r444 and prof.use_allct_inv and prof.use_allct_ip2b and prof.use_pure_r8_m32 and prof.use_zero_f2_io and prof.use_zero_tr_bo2:
  _hyb_scheds=V105_18X_HYBRID_SCHEDS if prof.use_w45_v105_kernels else V104_18X_HYBRID_SCHEDS
  assert len(_hyb_scheds)==t_cnt
  fwd_ntt=fwd_pro=inv_ntt=inv_pro=0
  d_bo1_u=d//4;d_bo1_t=d-d_bo1_u
  d_3in_u,d_3in_t=d_3in//4,d_3in-(d_3in//4)
  d_4in_u,d_4in_t=d_4in//4,d_4in-(d_4in//4)
  N_half=N//2
  ip2b_1p=_cd_fr(N*prof.ir_pw_mont_tr8_64e,64)
  ipp2b_1p=ceil_div(N,1 << 15)*prof.pro_pw_mont
  tw_refresh_1p=P_proc*((1 << 15)*4681*8+(1 << 15)*37449*8+(1 << 15)*4681*8+(1 << 30)*3+(1 << 32)*2)*prof.ir_tw_gen_pair
  _K43_BO1U=("r8u","r8","r8","r8","r8")
  _K43_BO2=("r8","r8","r8","r8","r8") if prof.use_w45_v105_kernels else ("r8","r8","r8","r8","r8_ex")
  _K43_BO1T=("r8","r8","r8","r8","r8")
  _K43_BP1U=("r8u","r8","r8","r8","r8","r8_m32")
  _K43_BP1T=("r8","r8","r8","r8","r8","r8_m32")
  _K43_BP2A=("r8","r8","r8","r8","r8_m32")
  _K43_BP2B=("r8","r8_nv64","r8_nv8","r4x4x4") if prof.use_w45_v105_kernels else ("r8","r8","r8_nv8","r4x4x4")
  _K43_IP2B=("r8_nv64","r8_nv8","r4x4x4") if prof.use_w45_v105_kernels else ("r8","r8_nv8","r4x4x4")
  _K43_IP1=("r8","r8","r8_nv64","r8_nv8","r4x4x4_pos") if prof.use_w45_v105_kernels else ("r8","r8","r8","r8_nv8","r4x4x4_pos")
  _bp1_nf=prof.bp1_t_stage0_neg_frac if prof.use_w45_v105_kernels else Fraction(0)
  for ps in _hyb_scheds:
   jm=ps["j0_modes"]
   bo1_u,po1_u=_w43_hybrid_block_ir(prof,d_bo1_u,15,_K43_BO1U,ps["bo_u"][:5],j0_spec=((1,8,jm["bo1_u"][0]),(2,64,jm["bo1_u"][1])))
   bo1_t,po1_t=_w43_hybrid_block_ir(prof,d_bo1_t,15,_K43_BO1T,ps["bo_t"][:5],stage0_neg_frac=prof.bo1_t_stage0_neg_frac)
   bo2_3u,po2_3u=_w43_hybrid_block_ir(prof,d_3in_u,15,_K43_BO2,ps["bo_u"][5:])
   bo2_3t,po2_3t=_w43_hybrid_block_ir(prof,d_3in_t,15,_K43_BO2,ps["bo_t"][5:])
   bo2_4u,po2_4u=_w43_hybrid_block_ir(prof,d_4in_u,15,_K43_BO2,ps["bo_u"][5:])
   bo2_4t,po2_4t=_w43_hybrid_block_ir(prof,d_4in_t,15,_K43_BO2,ps["bo_t"][5:])
   bp1_u,pp1_u=_w43_hybrid_block_ir(prof,N_half,18,_K43_BP1U,ps["bp_u"][:6],j0_spec=((1,8,jm["bp1_u"][0]),(2,64,jm["bp1_u"][1])),j0_s1_neg_frac=_bp1_nf)
   bp2a_u,pp2a_u=_w43_hybrid_block_ir(prof,N_half,15,_K43_BP2A,ps["bp_u"][6:11])
   bp2b_u,pp2b_u=_w43_hybrid_block_ir(prof,N_half,15,_K43_BP2B,ps["bp_u"][11:])
   bp1_t,pp1_t=_w43_hybrid_block_ir(prof,N_half,18,_K43_BP1T,ps["bp_t"][:6],stage0_neg_frac=_bp1_nf)
   bp2a_t,pp2a_t=_w43_hybrid_block_ir(prof,N_half,15,_K43_BP2A,ps["bp_t"][6:11])
   bp2b_t,pp2b_t=_w43_hybrid_block_ir(prof,N_half,15,_K43_BP2B,ps["bp_t"][11:])
   fwd_ntt+=ir_fwd12+bo1_u+bo1_t+bo2_3u+bo2_3t+bo2_4u+bo2_4t+ir_dft6_f+bp1_u+bp2a_u+bp2b_u+bp1_t+bp2a_t+bp2b_t
   fwd_pro+=po1_u+po1_t+po2_3u+po2_3t+po2_4u+po2_4t+pp1_u+pp2a_u+pp2b_u+pp1_t+pp2a_t+pp2b_t+pro_f12+pro_dft6_f
   ip2b_ct,ipp2b_ct=_w43_hybrid_block_ir(prof,N,12,_K43_IP2B,ps["ip"][:5],j0_spec=((0,8,jm["ip2b"][0]),(1,64,jm["ip2b"][1])))
   ip2a_ct,ipp2a_ct=_w43_hybrid_block_ir(prof,N,15,_K43_BP2A,ps["ip"][5:10],stage0_neg_frac=prof.ip2a_ct_stage0_neg_frac)
   ip1_ct,ipp1_ct=_w43_hybrid_block_ir(prof,N,18,_K43_IP1,ps["ip"][10:])
   io2,ipo2=_w43_hybrid_block_ir(prof,D_SURV,15,_K43_BO1U,ps["io"][:5],j0_spec=((1,8,jm["io2"][0]),(2,64,jm["io2"][1])))
   io1,ipo1=_w43_hybrid_block_ir(prof,D_SURV,15,_K43_BO2,ps["io"][5:])
   ir_idft6_p=ir_idft6_i_nb if(prof.use_idft6_nobar_x0 and ps["id6_nb"]>=1) else ir_idft6_i
   inv_ntt+=ip2b_1p+ip2b_ct+ip2a_ct+ip1_ct+ir_idft6_p+ir_fold_mask_1p+io2+io1+ir_inv12+tw_refresh_1p
   inv_pro+=ipp2b_1p+ipp2b_ct+ipp2a_ct+ipp1_ct+ipo2+ipo1+pro_idft6_i+pro_fold_mask_1p+pro_i12+60*P_proc
 elif prof.use_18x_stratified_r8 and prof.use_v75_ct_inv and prof.use_v75_fwd_untw and prof.use_w42_hybrid_r4 and prof.use_allct_inv and prof.use_allct_ip2b and prof.use_pure_r8_m32 and prof.use_zero_f2_io and prof.use_zero_tr_bo2:
  assert len(V103_18X_HYBRID_SCHEDS)==t_cnt
  fwd_ntt=fwd_pro=inv_ntt=inv_pro=0
  d_bo1_u=d//4;d_bo1_t=d-d_bo1_u
  d_3in_u,d_3in_t=d_3in//4,d_3in-(d_3in//4)
  d_4in_u,d_4in_t=d_4in//4,d_4in-(d_4in//4)
  N_half=N//2
  ip2b_1p=_cd_fr(N*prof.ir_pw_mont_tr8_64e,64)
  ipp2b_1p=ceil_div(N,1 << 15)*prof.pro_pw_mont
  tw_refresh_1p=P_proc*((1 << 15)*4681*8+(1 << 15)*37449*8+(1 << 15)*4681*8+(1 << 30)*3+(1 << 32)*2)*prof.ir_tw_gen_pair
  _K_BO1U=("r8u","r4","r4","r4","r4","r4","r4")
  _K_BO2=("r4","r4","r4","r4","r4","r4","r8_ex")
  _K_BO1T=("r8","r4","r4","r4","r4","r4","r4")
  _K_BP1U=("r8u","r4","r4","r4","r4","r4","r4","r8_m32")
  _K_BP1T=("r4","r4","r4","r4","r4","r4","r4","r4","r4_n32")
  _K_BP2A=("r8","r4","r4","r4","r4","r4","r4_n32")
  _K_BP2B=("r8","r4","r4_n32","r4_n8","r4_n2","r4x4")
  _K_IP2B=("r4","r4_n32","r4_n8","r4_n2","r4x4")
  _K_IP1=("r4","r4","r4","r4","r4_n32","r4_n8","r4_n2","r4x4_pos")
  for ps in V103_18X_HYBRID_SCHEDS:
   jm=ps["j0_modes"]
   bo1_u,po1_u=_hybrid_block_ir(prof,d_bo1_u,15,_K_BO1U,ps["bo_u"][:7],j0_spec=((1,8,jm["bo1_u"][0]),(2,32,jm["bo1_u"][1])))
   bo1_t,po1_t=_hybrid_block_ir(prof,d_bo1_t,15,_K_BO1T,ps["bo_t"][:7],stage0_neg_frac=prof.bo1_t_stage0_neg_frac)
   bo2_3u,po2_3u=_hybrid_block_ir(prof,d_3in_u,15,_K_BO2,ps["bo_u"][7:])
   bo2_3t,po2_3t=_hybrid_block_ir(prof,d_3in_t,15,_K_BO2,ps["bo_t"][7:])
   bo2_4u,po2_4u=_hybrid_block_ir(prof,d_4in_u,15,_K_BO2,ps["bo_u"][7:])
   bo2_4t,po2_4t=_hybrid_block_ir(prof,d_4in_t,15,_K_BO2,ps["bo_t"][7:])
   bp1_u,pp1_u=_hybrid_block_ir(prof,N_half,18,_K_BP1U,ps["bp_u"][:8],j0_spec=((1,8,jm["bp1_u"][0]),(2,32,jm["bp1_u"][1])))
   bp2a_u,pp2a_u=_hybrid_block_ir(prof,N_half,15,_K_BP2A,ps["bp_u"][8:15])
   bp2b_u,pp2b_u=_hybrid_block_ir(prof,N_half,15,_K_BP2B,ps["bp_u"][15:])
   bp1_t,pp1_t=_hybrid_block_ir(prof,N_half,18,_K_BP1T,ps["bp_t"][:9])
   bp2a_t,pp2a_t=_hybrid_block_ir(prof,N_half,15,_K_BP2A,ps["bp_t"][9:16])
   bp2b_t,pp2b_t=_hybrid_block_ir(prof,N_half,15,_K_BP2B,ps["bp_t"][16:])
   fwd_ntt+=ir_fwd12+bo1_u+bo1_t+bo2_3u+bo2_3t+bo2_4u+bo2_4t+ir_dft6_f+bp1_u+bp2a_u+bp2b_u+bp1_t+bp2a_t+bp2b_t
   fwd_pro+=po1_u+po1_t+po2_3u+po2_3t+po2_4u+po2_4t+pp1_u+pp2a_u+pp2b_u+pp1_t+pp2a_t+pp2b_t+pro_f12+pro_dft6_f
   ip2b_ct,ipp2b_ct=_hybrid_block_ir(prof,N,12,_K_IP2B,ps["ip"][:6],j0_spec=((0,8,jm["ip2b"][0]),(1,32,jm["ip2b"][1])))
   ip2a_ct,ipp2a_ct=_hybrid_block_ir(prof,N,15,_K_BP2A,ps["ip"][6:13],stage0_neg_frac=prof.ip2a_ct_stage0_neg_frac)
   ip1_ct,ipp1_ct=_hybrid_block_ir(prof,N,18,_K_IP1,ps["ip"][13:])
   io2,ipo2=_hybrid_block_ir(prof,D_SURV,15,_K_BO1U,ps["io"][:7],j0_spec=((1,8,jm["io2"][0]),(2,32,jm["io2"][1])))
   io1,ipo1=_hybrid_block_ir(prof,D_SURV,15,_K_BO2,ps["io"][7:])
   ir_idft6_p=ir_idft6_i_nb if(prof.use_idft6_nobar_x0 and ps["id6_nb"]>=1) else ir_idft6_i
   inv_ntt+=ip2b_1p+ip2b_ct+ip2a_ct+ip1_ct+ir_idft6_p+ir_fold_mask_1p+io2+io1+ir_inv12+tw_refresh_1p
   inv_pro+=ipp2b_1p+ipp2b_ct+ipp2a_ct+ipp1_ct+ipo2+ipo1+pro_idft6_i+pro_fold_mask_1p+pro_i12+60*P_proc
 elif prof.use_18x_stratified_r8 and prof.use_v75_ct_inv and prof.use_v75_fwd_untw:
  assert len(V76_18X_PRIME_SCHEDS)==t_cnt
  fwd_ntt=fwd_pro=inv_ntt=inv_pro=0
  d_bo1_u=d//4;d_bo1_t=d-d_bo1_u
  d_3in_u,d_3in_t=d_3in//4,d_3in-(d_3in//4)
  d_4in_u,d_4in_t=d_4in//4,d_4in-(d_4in//4)
  N_half=N//2
  if prof.use_allct_inv:
   if prof.use_allct_ip2b:
    ip2b_1p=_cd_fr(N*prof.ir_pw_mont_tr8_64e,64)
    ipp2b_1p=ceil_div(N,1 << 15)*prof.pro_pw_mont
   else:
    ip2b_1p,ipp2b_1p=_r8_block_ir(prof,N,("gs","gs","gs","ct_untw"),"pw_mont",True,True)
   ip2a_gs_1p=ipp2a_gs_1p=ip1_gs_1p=ipp1_gs_1p=0
   _tw_per_blk=8 if prof.use_f26o_sched else 7
   tw_refresh_1p=P_proc*((1 << 15)*4681*_tw_per_blk+(1 << 15)*37449*_tw_per_blk+(1 << 15)*4681*_tw_per_blk+(1 << 30)*3+(1 << 32)*2)*prof.ir_tw_gen_pair
  else:
   ip2b_1p,ipp2b_1p=_r8_block_ir(prof,N,("gs","gs","gs","gs"),"pw_mont",True,True)
   ip2a_gs_1p,ipp2a_gs_1p=_r8_block_ir(prof,N_half,("gs","gs","gs","gs"),"gs_tr8",True,True)
   ip1_gs_1p,ipp1_gs_1p=_r8_block_ir(prof,N_half,("gs","gs","gs","gs","gs"),"gs_twl8",True)
   tw_refresh_1p=P_proc*((1 << 15)*4681*7+(1 << 15)*37449*7+(1 << 15)*4681*7+(1 << 30)*3)*prof.ir_tw_gen_pair
  n_ip_ct=N if prof.use_allct_inv else N_half
  for ps in V76_18X_PRIME_SCHEDS:
   jm=ps["j0_modes"]
   bo1_u_bot=ps["bo1_u_bot"] if prof.use_zero_f2_io else "ct_tr8_nobar"
   bo1_t_bot=ps["bo1_t_bot"] if prof.use_zero_f2_io else "ct_tr8_nobar"
   bo1_u,po1_u=_r8_block_ir(prof,d_bo1_u,ps["bo1_u"],bo1_u_bot,j0_spec=((1,8,jm["bo1_u"][0]),(2,64,jm["bo1_u"][1])))
   bo1_t,po1_t=_r8_block_ir(prof,d_bo1_t,ps["bo1_t"],bo1_t_bot,stage0_neg_frac=prof.bo1_t_stage0_neg_frac)
   bo2_u_b3=("r8_ct_bar_exit" if ps["bo2_u_bot"]=="r8_ct_bar" else "r8_ct_nobar_exit") if prof.use_zero_tr_bo2 else "bo2_3in"
   bo2_t_b3=("r8_ct_bar_exit" if ps["bo2_t_bot"]=="r8_ct_bar" else "r8_ct_nobar_exit") if prof.use_zero_tr_bo2 else "bo2_3in"
   bo2_u_b4=("r8_ct_bar_exit" if ps["bo2_u_bot"]=="r8_ct_bar" else "r8_ct_nobar_exit") if prof.use_zero_tr_bo2 else "bo2_4in"
   bo2_t_b4=("r8_ct_bar_exit" if ps["bo2_t_bot"]=="r8_ct_bar" else "r8_ct_nobar_exit") if prof.use_zero_tr_bo2 else "bo2_4in"
   bo2_3u,po2_3u=_r8_block_ir(prof,d_3in_u,ps["bo2_u"],bo2_u_b3)
   bo2_3t,po2_3t=_r8_block_ir(prof,d_3in_t,ps["bo2_t"],bo2_t_b3)
   bo2_4u,po2_4u=_r8_block_ir(prof,d_4in_u,ps["bo2_u"],bo2_u_b4)
   bo2_4t,po2_4t=_r8_block_ir(prof,d_4in_t,ps["bo2_t"],bo2_t_b4)
   bp1_u_bot=ps["bp1_u_bot"] if prof.use_pure_r8_m32 else "ct_tr8_nobar"
   bp2a_u_bot=ps["bp2a_u_bot"] if prof.use_pure_r8_m32 else "ct_tr8_nobar"
   bp1_t_bot=ps["bp1_t_bot"] if prof.use_pure_r8_m32 else "ct_tr8_nobar"
   bp2a_t_bot=ps["bp2a_t_bot"] if prof.use_pure_r8_m32 else "ct_tr8_nobar"
   bp1_u,pp1_u=_r8_block_ir(prof,N_half,ps["bp1_u"],bp1_u_bot,j0_spec=((1,8,jm["bp1_u"][0]),(2,64,jm["bp1_u"][1])))
   bp2a_u,pp2a_u=_r8_block_ir(prof,N_half,ps["bp2a_u"],bp2a_u_bot,False,True)
   _bpu_bot="bp2b_sa" if ps["bp2b_u_bot"]=="bp2b" else ps["bp2b_u_bot"]
   _bpt_bot="bp2b_sa" if ps["bp2b_t_bot"]=="bp2b" else ps["bp2b_t_bot"]
   bp2b_u,pp2b_u=_r8_block_ir(prof,N_half,ps["bp2b_u"],_bpu_bot,False,True)
   bp1_t,pp1_t=_r8_block_ir(prof,N_half,ps["bp1_t"],bp1_t_bot)
   bp2a_t,pp2a_t=_r8_block_ir(prof,N_half,ps["bp2a_t"],bp2a_t_bot,False,True)
   bp2b_t,pp2b_t=_r8_block_ir(prof,N_half,ps["bp2b_t"],_bpt_bot,False,True)
   fwd_ntt+=ir_fwd12+bo1_u+bo1_t+bo2_3u+bo2_3t+bo2_4u+bo2_4t+ir_dft6_f+bp1_u+bp2a_u+bp2b_u+bp1_t+bp2a_t+bp2b_t
   fwd_pro+=po1_u+po1_t+po2_3u+po2_3t+po2_4u+po2_4t+pp1_u+pp2a_u+pp2b_u+pp1_t+pp2a_t+pp2b_t+pro_f12+pro_dft6_f
   if prof.use_allct_inv and prof.use_allct_ip2b:
    _ip2b_bot="bp2b_sa" if ps["ip2b_bot"]=="bp2b" else ps["ip2b_bot"]
    ip2b_ct,ipp2b_ct=_r8_block_ir(prof,N,ps["ip2b"],_ip2b_bot,False,True,j0_spec=((0,8,jm["ip2b"][0]),(1,64,jm["ip2b"][1])))
    _ip2a_neg_f=prof.ip2a_ct_stage0_neg_frac
   else:
    ip2b_ct,ipp2b_ct=0,0
    _ip2a_neg_f=Fraction(0)
   ip2a_bot=ps["ip2a_ct_bot"] if prof.use_pure_r8_m32 else "ct_tr8_nobar"
   ip2a_ct,ipp2a_ct=_r8_block_ir(prof,n_ip_ct,ps["ip2a_ct"],ip2a_bot,False,True,stage0_neg_frac=_ip2a_neg_f)
   ip1_ct,ipp1_ct=_r8_block_ir(prof,n_ip_ct,ps["ip1_ct"],ps["ip1_ct_bot"])
   io2_bot=ps["io2_bot"] if prof.use_zero_f2_io else "ct_tr8_nobar"
   io1_bot=("r8_ct_bar_exit" if ps["io1_bot"]=="r8_ct_bar" else "r8_ct_nobar_exit") if prof.use_zero_f2_io else("bp2b" if ps["io1_bot"]=="r8_ct_bar" else("bp2b_nobar_m" if ps["io1_bot"]=="r8_ct_nobar_m" else "bp2b_nobar"))
   io2,ipo2=_r8_block_ir(prof,D_SURV,ps["io2"],io2_bot,j0_spec=((1,8,jm["io2"][0]),(2,64,jm["io2"][1])))
   io1,ipo1=_r8_block_ir(prof,D_SURV,ps["io1"],io1_bot)
   ir_idft6_p=ir_idft6_i_nb if(prof.use_idft6_nobar_x0 and ps["id6_nb"]>=1) else ir_idft6_i
   inv_ntt+=ip2b_1p+ip2b_ct+ip2a_ct+ip2a_gs_1p+ip1_ct+ip1_gs_1p+ir_idft6_p+ir_fold_mask_1p+io2+io1+ir_inv12+tw_refresh_1p
   inv_pro+=ipp2b_1p+ipp2b_ct+ipp2a_ct+ipp2a_gs_1p+ipp1_ct+ipp1_gs_1p+ipo2+ipo1+pro_idft6_i+pro_fold_mask_1p+pro_i12+60*P_proc
 else:
  d_bo1_u=d//12;d_bo1_t=d-d_bo1_u
  bo1_u,po1_u=_r8_block_ir(prof,d_bo1_u,("ct_untw","ct_nb_p","ct_bar","ct_nb_m"),"ct_tr8_nobar")
  bo1_t,po1_t=_r8_block_ir(prof,d_bo1_t,("ct_nb_p","ct_nb_m","ct_bar","ct_nb_m"),"ct_tr8_nobar")
  bo2_3,po2_3=_r8_block_ir(prof,d_3in,("ct_bar","ct_nb_m","ct_bar","ct_nb_m"),"bo2_3in")
  bo2_4,po2_4=_r8_block_ir(prof,d_4in,("ct_bar","ct_nb_m","ct_bar","ct_nb_m"),"bo2_4in")
  bp1,pp1=_r8_block_ir(prof,N,("ct_bar","ct_nb_p","ct_nb_m","ct_bar","ct_nb_m"),"ct_tr8_nobar")
  bp2a,pp2a=_r8_block_ir(prof,N,("ct_bar","ct_nb_p","ct_nb_m","ct_bar"),"ct_tr8_nobar",False,True)
  bp2b,pp2b=_r8_block_ir(prof,N,("ct_nb_m","ct_bar","ct_nb_p","ct_nb_m"),"bp2b",False,True)
  fwd_ntt=t_cnt*(ir_fwd12+bo1_u+bo1_t+bo2_3+bo2_4+ir_dft6_f+bp1+bp2a+bp2b)
  fwd_pro=t_cnt*(po1_u+po1_t+po2_3+po2_4+pp1+pp2a+pp2b+pro_f12+pro_dft6_f)
  ip2b,ipp2b=_r8_block_ir(prof,N,("gs","gs","gs","gs"),"pw_mont",True,True)
  ip2a,ipp2a=_r8_block_ir(prof,N,("gs","gs","gs","gs"),"gs_tr8",True,True)
  ip1,ipp1=_r8_block_ir(prof,N,("gs","gs","gs","gs","gs"),"gs_twl8",True)
  io2,ipo2=_r8_block_ir(prof,D_SURV,("gs","gs","gs","gs"),"gs_tr8",True)
  d_o1_u=D_SURV//12;d_o1_t=D_SURV-d_o1_u
  io1_u,ipo1_u=_r8_block_ir(prof,d_o1_u,("gs","gs","gs","gs_untw_bar"),"gs_twl8",True)
  io1_t,ipo1_t=_r8_block_ir(prof,d_o1_t,("gs","gs","gs","gs"),"gs_twl8",True)
  io1,ipo1=io1_u+io1_t,ipo1_u+ipo1_t
  tw_refresh_1p=0
  inv_ntt=t_cnt*(ip2b+ip2a+ip1+ir_idft6_i+ir_fold_mask_1p+io2+io1+ir_inv12+tw_refresh_1p)
  inv_pro=t_cnt*(ipp2b+ipp2a+ipp1+ipo2+ipo1+pro_idft6_i+pro_fold_mask_1p+pro_i12)
 fwd_route=t_cnt*fwd_route_1p
 inv_route=t_cnt*inv_route_1p
 if prof.use_v61_flat64_tables:
  l2c_rows,l2c_bytes=(L2C_V81_ROWS_NODE,L2C_V81_BYTES_NODE) if prof.use_cmq0hp else(L2C_V65_ROWS_NODE,L2C_V65_BYTES_NODE)
  l5_rows,l5_bytes=L5_V65_ROWS_NODE,L5_V65_BYTES_NODE
  if prof.use_red7x50:
   red_main_rows,red_top_rows=RED384_V81_MAIN_ROWS_NODE,RED384_V81_TOP49_ROWS_NODE
   red_bytes=RED384_V81_BYTES_NODE
  else:
   red_main_rows,red_top_rows=RED384_V65_MAIN_ROWS_NODE,RED384_V69_T_TOP_ROWS
   red_bytes=RED384_V65_BYTES_NODE
 else:
  l2c_rows,l2c_bytes=L2C_TB_ROWS_NODE,L2C_TB_ROWS_NODE*128
  l5_rows,l5_bytes=L5_TB_ROWS_NODE,L5_TB_ROWS_NODE*64
  red_main_rows,red_top_rows=RED384_TB_MAIN_ROWS_NODE,RED384_V69_T_TOP_ROWS
  red_bytes=RED384_TB_ROWS_NODE*64
 fp12_mul_ir=prof.fp12_lazy_mul_ir()
 cyclo_sqr_ir=prof.fp12_cyclo_sqr_ir()
 kcm_ir=prof.kummer_cmq10_ir()
 comb_req_hop_ir=ceil_div(h_dim*prof.ir_part_comb_req_1pass_8e,8) if prof.use_direct_h2_scatter else(h_dim*30)
 joint_lookup_net=(
1*prof.ir_hash_p64_k18+(h_dim+1)*(prof.ir_radix16_pass_4e+prof.ir_coalesce16_dedup)
+comb_req_hop_ir+h_dim*prof.hop_ir_words(2)+64
+h_dim*prof.ir_part_comb_resp1152+h_dim*prof.hop_ir_words(1152//8)+16
)
 joint_2roots_step_orb=(
prof.ir_leaf_exp_recode+n_dist_win*joint_lookup_net+n_loc_win*prof.ir_comb_loc_1152b
+2*(4*prof.ir_fp12_conj+3*fp12_mul_ir+prof.ir_ckpt_io)
)
 root_step_only_ir=ceil_div(joint_2roots_step_orb,2)
 step_only_map={
"root":n_orb*root_step_only_ir,
"sqr":n_orb*(cyclo_sqr_ir+prof.ir_ckpt_io),
"mul":n_orb*(fp12_mul_ir+prof.ir_ckpt_io),
}
 kcm_1v_ir=n_orb*kcm_ir
 ir_crt_tab5=(
_cd_fr(D_SURV*prof.ir_crt10_tab3_4e,4)
+(d_ins-D_SURV)*prof.ir_tab3_emit2_extra
+d_ins*prof.ir_tb_extra_hash_rec
)
 ir_shard_route=(_cd_fr(d_ins*(h_dim-1)*prof.ir_part31_1pass_8e,8) if prof.use_direct_h2_scatter else(d_ins*h_dim*24))+d_ins*h_dim*prof.hop_ir_words(4)
 ch_b_log2=57 if prof.p_log2 in(31,32) else 41
 ch_b=1 << ch_b_log2
 ch_head_bytes_node=ch_b*8
 ir_ch_base=_cd_fr(d_ins*prof.ir_ch_base_4e,4)
 p_bkt=Fraction(258,128*P_proc*ch_b)
 p_qtag=Fraction(4,P_proc*(1 << 64))
 scan_per_prior=Fraction(d_ins*d_ins)*(prof.ir_ch_walk*p_bkt+prof.ir_ch_tag165_cmp*p_qtag)
 comb_scatter=1*prof.ir_hash_p64_k18+h_dim*prof.ir_part_comb_resp1152+h_dim*prof.hop_ir_words(1152//8)+64
 ir_dist_comb_build=(2*comb_entries_1base+2*n_dist_win*256*P_proc)*fp12_mul_ir+comb_entries_tbl*comb_scatter
 ir_loc_comb_build=P_proc*(2*loc_comb_entries_1base)*fp12_mul_ir
 ir_twid_build=P_proc*(t_cnt*3*(1 << 18)+V81_IDFT6_TW8_PAIRS_NODE)*prof.ir_tw_gen_pair
 ir_tab5_build=P_proc*ceil_div(tab3_total_entries*prof.ir_tbld_tab3_8e,8)
 ir_barriers=60000*h_dim*prof.ir_hop_barrier*P_proc
 bsgs_step=2*(4*joint_lookup_net+3*fp12_mul_ir)+fp12_mul_ir+23*prof.ir_mul_mont
 ir_bsgs_wc=vcap*2*(1 << HEADLINE_BSGS_MBABY_LOG2)*bsgs_step
 ir_l2c_build=_cd_fr(P_proc*l2c_rows*prof.ir_tbld_cmq10,1)
 ir_l5_build=_cd_fr(P_proc*l5_rows*prof.ir_tbld_modp6,1)+P_proc*1152
 ir_red384_build=_cd_fr(P_proc*(red_main_rows+red_top_rows)*prof.ir_tbld_modp6,1)+P_proc*512
 ir_fused_tw_build=P_proc*V65_FUSED_TW_PAIRS_NODE*prof.ir_tw_gen_pair
 ir_ch_zero_build=P_proc*_cd_fr((ch_b//8)*prof.ir_ch_zero64_8b,8)
 preproc_total=(
ir_dist_comb_build+ir_loc_comb_build+ir_twid_build+ir_tab5_build+ir_barriers+ir_bsgs_wc
+ir_l2c_build+ir_l5_build+ir_red384_build+ir_fused_tw_build+ir_ch_zero_build
)
 seen_ntt,seen_ckpt=set(),set()
 seen_L,seen_R,seen_conj=set(),set(),set()
 eF=Fraction(0)
 eConj=Fraction(0)
 bkt_leaf=Fraction(0)
 for m,(u,v) in enumerate(edges_dir):
  sm=surv_fracs[m]
  seen_L.add(u)
  seen_R.add(v)
  for x in(u,v):
   if x in seen_L and x in seen_R and x not in seen_conj:
    seen_conj.add(x)
    eConj+=sm
   if x not in seen_ntt:
    seen_ntt.add(x)
    eF+=sm
    bkt_leaf+=sm*kcm_1v_ir
    st=[x]
    while st:
     c=st.pop()
     if c not in seen_ckpt:
      seen_ckpt.add(c)
      bkt_leaf+=sm*step_only_map[nodes[c][2]]
      if c in(0,1):
       other=1-c
       if other not in seen_ckpt:
        seen_ckpt.add(other)
        bkt_leaf+=sm*step_only_map["root"]
      for par in nodes[c][3]:
       if par not in seen_ckpt:
        st.append(par)
 for k in range(7*n_fb_blocks):
  sm=surv_fracs[M_g1+k]
  eF+=2*sm
  bkt_leaf+=2*sm*(step_only_map["root"]+kcm_1v_ir)
 eM=sum(surv_fracs)
 ePrior=sum((Fraction(m)+Fraction(1,2))*surv_fracs[m] for m in range(M_max))
 conj_1v=h_dim*t_cnt*prof.hop_ir_words(N)
 bkt_fwd_ntt=eF*fwd_ntt
 bkt_inv_ntt=eM*inv_ntt
 bkt_crt_tab5=eM*ir_crt_tab5
 bkt_bpc_route=eF*fwd_route+eConj*conj_1v+eM*inv_route
 bkt_shard_route=eM*ir_shard_route
 bkt_chain_hash=eM*ir_ch_base+ePrior*scan_per_prior
 bkt_prologues=eF*fwd_pro+eM*(inv_pro+P_proc*40)
 bkt_preproc=Fraction(preproc_total+prof.ir_setup_val_final)
 exp_run_total=(
bkt_leaf+bkt_fwd_ntt+bkt_inv_ntt+bkt_crt_tab5
+bkt_bpc_route+bkt_shard_route+bkt_chain_hash+bkt_prologues+bkt_preproc
)
 ir_stream=n_aux*IR_STREAM_SCAN_PER_ENTRY
 core_exp=Fraction(prof.ir_gate)+(Fraction(1)-p_gate_frac)*prof.ir_setup_val_final+p_gate_frac*exp_run_total
 core_ir=ceil_div(core_exp.numerator,core_exp.denominator)
 total_ir=core_ir+ir_stream
 first_L,last_L,first_R,last_R={},{},{},{}
 for m,(u,v) in enumerate(edges_dir):
  first_L.setdefault(u,m);last_L[u]=m
  first_R.setdefault(v,m);last_R[v]=m
 vtx_freq_node=ceil_div(t_cnt*N,P_proc)*8
 idft6_tw8_bytes_node=V81_IDFT6_TW8_PAIRS_NODE*16
 priv_bytes=(
l2c_bytes+l5_bytes+red_bytes+KUMMER_PTAB_BYTES_NODE+V65_FUSED_TW_PAIRS_NODE*16
+idft6_tw8_bytes_node+V75_CTINV_SCRATCH_TW_BYTES+CRT10_CONST_BYTES_NODE
+tab5_bytes_node+loc_comb_bytes_node
)
 comb_bytes_node=cap_tbl_node*comb_elem_bytes+(1 << 20)*16
 twid_bytes_node=t_cnt*3*(1 << 18)*16+idft6_tw8_bytes_node+V75_CTINV_SCRATCH_TW_BYTES
 edge_ring_node=h_dim*R_max*2*65536
 static_node=comb_bytes_node+twid_bytes_node+edge_ring_node+priv_bytes+ch_head_bytes_node+(PURE_R8_TILE_SCRATCH_BYTES if prof.use_pure_r8_m32 else 0)
 raw_vtx_node=ceil_div(t_cnt*d,P_proc)*8
 one_p_node=ceil_div(N,P_proc)*8
 direct_comb_stage_node=(R_max*cap_comb_edge*16+R_max*8) if prof.use_direct_h2_scatter else 0
 direct_h2_stage_node=(
max(R_0*cap_eb_h0*32+R_0*16,R_1*cap_eb_h1*32+R_1*8)
if prof.use_direct_h2_scatter else(2*cap_eb_tile*32)
)
 comb_batch_buf=2*comb_caps[h_dim]*comb_elem_bytes+sum(comb_caps[1:])*16+2*comb_caps[h_dim]*16+direct_comb_stage_node
 leaf_buf_node=leaves_per_node*64+raw_vtx_node+one_p_node+comb_batch_buf+2*cap_comb_edge*comb_elem_bytes
 tile_shard_node=cap_nb_tile*32
 ch_pool_tile=cap_nb_tile*16
 inv_scratch_node=2*one_p_node+raw_vtx_node+(direct_h2_stage_node if prof.use_direct_h2_scatter else tile_shard_node)
 route_scratch_node=tile_shard_node+direct_h2_stage_node
 ckpt_last_use:Dict[int,int]={}
 ckpt_first_prod:Dict[int,int]={}
 seen_c_ram=set()
 for m,(u,v) in enumerate(edges_dir):
  for x in(u,v):
   st=[x]
   while st:
    c=st.pop()
    if c not in seen_c_ram:
     seen_c_ram.add(c)
     ckpt_first_prod[c]=m
     for par in nodes[c][3]:
      ckpt_last_use[par]=max(ckpt_last_use.get(par,-1),m)
      if par not in seen_c_ram:
       st.append(par)
    else:
     for par in nodes[c][3]:
      ckpt_last_use[par]=max(ckpt_last_use.get(par,-1),m)
   ckpt_last_use[x]=max(ckpt_last_use.get(x,-1),m)
 ckpt_1_b=leaves_per_node*768
 peak_node=static_node
 peak_step=-1
 peak_u=0
 for m in range(M_max):
  if m<M_g1:
   u_dur=sum(1 for x in first_L if first_L[x]<=m<=last_L[x])+sum(1 for x in first_R if first_R[x]<=m<=last_R[x])
   u_aft=sum(1 for x in first_L if first_L[x]<=m<last_L[x])+sum(1 for x in first_R if first_R[x]<=m<last_R[x])
   ec=sum(ckpt_1_b for p_id,lu in ckpt_last_use.items() if ckpt_first_prod.get(p_id,0)<=m<lu)
  else:
   u_dur,u_aft,ec=2,0,0
  stored=(m+1)*(tile_shard_node+ch_pool_tile)
  p2=static_node+stored+u_dur*vtx_freq_node+ec+leaf_buf_node
  p3=static_node+stored+u_dur*vtx_freq_node+ec+inv_scratch_node
  p4=static_node+stored+u_aft*vtx_freq_node+ec+route_scratch_node
  m_pk=max(p2,p3,p4)
  if m_pk>peak_node:
   peak_node=m_pk
   peak_step=m
   peak_u=u_dur if m_pk in(p2,p3) else u_aft
 peak_global=peak_node*P_proc
 assert peak_node<(1 << prof.va_limit_bits),f"Node RAM overflow: {peak_node} >= 2^{prof.va_limit_bits}"
 assert peak_global<=(1 << 100),f"Global RAM overflow: {peak_global}"
 preproc_run_ir=preproc_total-ir_barriers-ir_bsgs_wc+prof.ir_setup_val_final
 def _cceil(fr:Fraction)->int:
  return ceil_div(fr.numerator,fr.denominator)
 comp_exp={
"inv_ntt":_cceil(p_gate_frac*bkt_inv_ntt),
"fwd_ntt":_cceil(p_gate_frac*bkt_fwd_ntt),
"fwd_leaf":_cceil(p_gate_frac*bkt_leaf),
"crt10_tab5":_cceil(p_gate_frac*bkt_crt_tab5),
"shard_route":_cceil(p_gate_frac*bkt_shard_route),
"bpc_route":_cceil(p_gate_frac*bkt_bpc_route),
"chain_hash":_cceil(p_gate_frac*bkt_chain_hash),
"preproc":_cceil(p_gate_frac*bkt_preproc)+prof.ir_gate,
"prologues":_cceil(p_gate_frac*bkt_prologues),
"aux_stream":ir_stream,
}
 return{
"prime_cert":{k:v for k,v in prime_cert.items() if k!="specs"},
"div_info":div_info,
"dag_cert":dag_cert,
"total_ir":total_ir,
"core_ir":core_ir,
"ir_stream":ir_stream,
"preproc_run_ir":preproc_run_ir,
"peak_node_bytes":peak_node,
"peak_node_step":peak_step,
"peak_node_u_live":peak_u,
"peak_global_bytes":peak_global,
"priv_bytes_node":priv_bytes,
"l2c_bytes_node":l2c_bytes,
"l5_bytes_node":l5_bytes,
"red_bytes_node":red_bytes,
"red_main_rows_node":red_main_rows,
"red_top_rows_node":red_top_rows,
"ir_red384_build":ir_red384_build,
"ir_tab5_build":ir_tab5_build,
"tab5_bytes_node":tab5_bytes_node,
"loc_comb_bytes_node":loc_comb_bytes_node,
"twid_bytes_node":twid_bytes_node+V65_FUSED_TW_PAIRS_NODE*16,
"tw_refresh_1p":tw_refresh_1p,
"exp_fp_lsh":round(float(exp_fp_lsh),2),
"n_triv_mu6_det":n_triv_det,
"fp_cap_loss_ub":float(fp_cap_loss_ub),
"fp_cap_loss_ub_frac_diff_ge55":bool((fp_cap_loss_ub-fp_cap_loss_ub_no_triv)*vcap>=Fraction(n_triv_det)) if n_triv_det>0 else True,
"bucket_ovf_ub":float(bucket_ovf_ub),
"p_run_lb_floor9":math.floor(float(p_run_lb)*1e9)/1e9,
"p_succ_lb_floor9":math.floor(float(p_succ_lb)*1e9)/1e9,
"p_gate_floor9":math.floor(float(p_gate_frac)*1e9)/1e9,
"K_gate_hex":hex(K_gate),
"eF":round(float(eF),4),
"eConj":round(float(eConj),4),
"eM":round(float(eM),4),
"M_max":M_max,
"comp_exp":comp_exp,
"fits_va_cap":peak_node<(1 << prof.va_limit_bits),
"fits_global_100":peak_global<=(1 << 100),
}
def evaluate_headline(include_sensitivity:bool=True,include_ablation:bool=True)->Dict:
 res=evaluate_core(PRIMARY_PROF)
 total_ir=res["total_ir"]
 def _c6(num:int,den:int)->int:
  f=log2_upper_frac(num,den,prec_bits=48,scale_bits=160)
  return ceil_div(f.numerator*1_000_000,f.denominator)
 ub_c6=_c6(total_ir,C_REF)
 g_cd=math.gcd(CLAIM_SCORE_NUM,CLAIM_SCORE_DEN)
 within_claim=(
ub_c6+CLAIM_RESERVE_NUM==CLAIM_SCORE_NUM
and certify_ratio_pow_le_pow2(total_ir,C_REF,CLAIM_SCORE_DEN//g_cd,CLAIM_SCORE_NUM//g_cd,prec_bits=256)
)
 ram_c6=_c6(res["peak_global_bytes"],1)
 node_c6=_c6(res["peak_node_bytes"],1)
 pp_c6=_c6(res["preproc_run_ir"],C_REF)
 ram_ok=ram_c6<=DECLARED_RAM_CEIL6_NUM and node_c6<=DECLARED_NODE_RAM_CEIL6_NUM and res["fits_va_cap"] and res["fits_global_100"]
 pp_ok=pp_c6<=DECLARED_PREPROC_CEIL6_NUM
 sens={}
 if include_sensitivity:
  s_rows=[
("primary_v105_w45_hsc",PRIMARY_PROF,True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),
("v81_v65_dag_p32_hsc0985",replace(PRIMARY_PROF,use_l24_dag=False,p_log2=32,lsh_b_key=157,lsh_ins_num=17,lsh_ins_den=16,verify_cap=1 << 31),True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),
("v81_l24_p32_lowram_hsc0985",replace(PRIMARY_PROF,p_log2=32,lsh_b_key=157,lsh_ins_num=17,lsh_ins_den=16,verify_cap=1 << 31),True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),
("v81_10p5x_b164_above_bday",replace(PRIMARY_PROF,p_log2=32,prime_tier="10.5x",use_18x_stratified_r8=False,use_16x_zerobar_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,use_allct_inv=False,use_allct_ip2b=False,use_v95_nolsl_fold=False,use_zero_f2_io=False,use_pure_r8_m32=False,use_zero_tr_bo2=False,use_j0_untw_bar=False,use_idft6_nobar_x0=False,use_f26o_sched=False,use_w42_hybrid_r4=False,use_w43_r8_12bf_r444=False,use_w45_v105_kernels=False,ir_pw_mont_tr8_64e=919,lsh_ins_num=17,lsh_ins_den=16,p_lsh_surv_num=1961,p_lsh_surv_den=1962,verify_cap=1 << 31,ir_inv12_crt10_96e=970,ir_idft6_48e=286,ir_dft6_3in_144e=557,ir_dft6_4in_48e=324,ir_fwd12_96e=638),True,"exact_twin",False,19,20),
("v81_6x_b172_above_bday",replace(PRIMARY_PROF,p_log2=32,prime_tier="6x",use_18x_stratified_r8=False,use_16x_zerobar_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,use_allct_inv=False,use_allct_ip2b=False,use_v95_nolsl_fold=False,use_zero_f2_io=False,use_pure_r8_m32=False,use_zero_tr_bo2=False,use_j0_untw_bar=False,use_idft6_nobar_x0=False,use_f26o_sched=False,use_w42_hybrid_r4=False,use_w43_r8_12bf_r444=False,use_w45_v105_kernels=False,ir_pw_mont_tr8_64e=919,lsh_ins_num=65,lsh_ins_den=64,p_lsh_surv_num=1961,p_lsh_surv_den=1962,verify_cap=1 << 31,ir_inv12_crt10_96e=970,ir_idft6_48e=286,ir_dft6_3in_144e=557,ir_dft6_4in_48e=324,ir_fwd12_96e=638),True,"exact_twin",False,19,20),
("v81_track_b_lt256tib_p48",ALT_PROF,True,"exact_twin",False,19,20),
("v81_no_ls64_armv80_0ls64",V80_PROF,True,"exact_twin",False,19,20),
("v81_eta090_conservative",PRIMARY_PROF,True,"exact_twin",False,9,10),
("v81_eta095_conservative",PRIMARY_PROF,True,"exact_twin",False,19,20),
("v81_eta097_calibrated",PRIMARY_PROF,True,"exact_twin",False,97,100),
("v81_eta098_calibrated",PRIMARY_PROF,True,"exact_twin",False,49,50),
("v81_eta0985_calibrated",PRIMARY_PROF,True,"exact_twin",False,197,200),
("v81_eta099_calibrated",PRIMARY_PROF,True,"exact_twin",False,99,100),
("v81_eta0994_calibrated",PRIMARY_PROF,True,"exact_twin",False,497,500),
("v81_eta0995_prior",PRIMARY_PROF,True,"exact_twin",False,199,200),
("v81_eta0996_w28_prior",PRIMARY_PROF,True,"exact_twin",False,249,250),
("v81_eta09975_primary",PRIMARY_PROF,True,"exact_twin",False,399,400),
("v81_eta100_ideal",PRIMARY_PROF,True,"exact_twin",False,1,1),
("v81_zero_hsc_uncond",PRIMARY_PROF,False,"cons_s2",True,0,1),
]
  for lbl,p_cfg,u_df,tm,u_unc,en,ed in s_rows:
   sr=res if lbl=="primary_v105_w45_hsc" else evaluate_core(
p_cfg,use_full_deff=u_df,twin_mode=tm,use_uncond_surv=u_unc,eta_num=en,eta_den=ed,
)
   c6=_c6(sr["total_ir"],C_REF)
   sens[lbl]={
"exact_ub":c6/1e6,
"claim":(c6+CLAIM_RESERVE_NUM)/1e6,
"delta_vs_primary_mbit":round((c6-ub_c6)/1000.0,3),
"p_run_lb_floor9":sr["p_run_lb_floor9"],
"peak_node_eib":round(sr["peak_node_bytes"]/(1 << 60),4),
"peak_node_tib":round(sr["peak_node_bytes"]/(1 << 40),3),
}
 abl={}
 if include_ablation:
  v80_wsd_base=replace(PRIMARY_PROF,**LEGACY_ABL_KW["v80_wsd"])
  a_rows=[
("abl_base_v80_wsd_ref",v80_wsd_base),
("abl_no_l24_dag_p32",replace(PRIMARY_PROF,use_l24_dag=False,p_log2=32,lsh_b_key=157,lsh_ins_num=17,lsh_ins_den=16,verify_cap=1 << 31)),
("abl_no_p31_b156_g32",replace(PRIMARY_PROF,p_log2=32,lsh_b_key=157,lsh_ins_num=17,lsh_ins_den=16,verify_cap=1 << 31)),
("abl_no_gd32_d64_fallback",replace(PRIMARY_PROF,lsh_ins_num=65,lsh_ins_den=64)),
("abl_no_pure_r8_m32_ct_tr8_fallback",replace(PRIMARY_PROF,use_pure_r8_m32=False)),
("abl_no_v89_red7x50_t49_mul_sqr",replace(PRIMARY_PROF,ir_fp12_mul_red8=11650,ir_cyclo_sqr_red8=5012)),
("abl_no_v89_zerohalfp_l5_48b_cmq10",replace(PRIMARY_PROF,ir_kummer_cmq10_48b=2835)),
("abl_no_j0_untw_bar4_bar5",replace(PRIMARY_PROF,use_j0_untw_bar=False)),
("abl_no_cmq10_nobar_fwd12_bar4",replace(PRIMARY_PROF,ir_kummer_cmq10_48b=2619,ir_fwd12_96e=629)),
("abl_no_zero_tr_bo2",replace(PRIMARY_PROF,use_zero_tr_bo2=False)),
("abl_no_idft6_nobar_x0",replace(PRIMARY_PROF,use_idft6_nobar_x0=False)),
("abl_no_dft6_bar0_fusion",replace(PRIMARY_PROF,ir_dft6_4in_48e=358)),
("abl_no_zero_f2_pure_r8_io",replace(PRIMARY_PROF,use_zero_f2_io=False)),
("abl_no_v93_allct_ip2b_gs_fallback",replace(PRIMARY_PROF,use_allct_ip2b=False,ir_pw_mont_tr8_64e=919)),
("abl_no_v95_nolsl_fold_fallback",replace(PRIMARY_PROF,use_v95_nolsl_fold=False)),
("abl_no_w45_all_v105_w43_ref",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w43_ref"])),
("abl_no_w45_leaf_eval11_cyclo",replace(PRIMARY_PROF,ir_fp12_mul_red8=10935,ir_fp12_mul_red12=11991,ir_cyclo_sqr_red8=4789,ir_cyclo_sqr_red12=5816)),
("abl_no_w45_pw_mont_new12bf",replace(PRIMARY_PROF,ir_pw_mont_tr8_64e=673)),
("abl_no_w45_idft6_u8",replace(PRIMARY_PROF,ir_idft6_v95_s4_96e=773,ir_idft6_v95_nb_s4_96e=739)),
("abl_no_w43_r8_12bf_r444_leaf_inv12_w42_ref",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w42_ref"])),
("abl_no_w42_hybrid_r4_w40_r8",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w40_r8"])),
("abl_no_w40_leaf_cmq_ntt",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w40_leaf"])),
("abl_no_w38_fwd_leaf_and_ntt",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w38_ntt"])),
("abl_no_w36_sign_absorbed_9f",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w36_9f"])),
("abl_no_w35_fused_shoup_bf",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w35_sh"])),
]
  for lbl,p_cfg in a_rows:
   sr=evaluate_core(p_cfg)
   c6=_c6(sr["total_ir"],C_REF)
   abl[lbl]={"exact_ub":c6/1e6,"claim":(c6+CLAIM_RESERVE_NUM)/1e6,"delta_vs_primary_mbit":round((c6-ub_c6)/1000.0,3)}
 aux_bounds=certify_aux_power_negative_bounds(SCORING_N,CLAIM_SCORE) if SCORING_N>0 else{}
 return{
"release_name":RELEASE_NAME,
"release_mode":RELEASE_MODE,
"track_id":TRACK_ID,
"c_ref":C_REF,
"scoring_n":SCORING_N,
"claim_score_num":CLAIM_SCORE_NUM,
"claim_score":CLAIM_SCORE,
"exact_ub_num":ub_c6,
"exact_ub":ub_c6/1e6,
"within_claim_exact":within_claim,
"total_ir_str":str(total_ir),
"core_ir_str":str(res["core_ir"]),
"ir_stream_str":str(res["ir_stream"]),
"breakdown_exp_ir_str":{k:str(v) for k,v in res["comp_exp"].items()},
"breakdown_pct":{k:round(100.0*v/total_ir,3) for k,v in res["comp_exp"].items()},
"p_run_lb_floor9":res["p_run_lb_floor9"],
"p_succ_lb_floor9":res["p_succ_lb_floor9"],
"p_gate_floor9":res["p_gate_floor9"],
"K_gate_hex":res["K_gate_hex"],
"eF":res["eF"],
"eConj":res["eConj"],
"eM":res["eM"],
"M_max":res["M_max"],
"exp_fp_lsh":res["exp_fp_lsh"],
"n_triv_mu6_det":res["n_triv_mu6_det"],
"fp_cap_loss_ub":res["fp_cap_loss_ub"],
"fp_cap_loss_ub_frac_diff_ge55":res["fp_cap_loss_ub_frac_diff_ge55"],
"bucket_ovf_ub":res["bucket_ovf_ub"],
"peak_node_bytes":res["peak_node_bytes"],
"peak_node_step":res["peak_node_step"],
"peak_node_u_live":res["peak_node_u_live"],
"peak_node_eib":round(res["peak_node_bytes"]/(1 << 60),4),
"peak_node_tib":round(res["peak_node_bytes"]/(1 << 40),3),
"peak_node_log2_ceil6":node_c6/1e6,
"memory_log2_bytes_ceil6":ram_c6/1e6,
"preprocessing_log2_ceil6":pp_c6/1e6,
"ram_preproc_within_claim_exact":bool(ram_ok and pp_ok),
"l2c_eib":round(res["l2c_bytes_node"]/(1 << 60),4),
"l5_eib":round(res["l5_bytes_node"]/(1 << 60),4),
"red_eib":round(res["red_bytes_node"]/(1 << 60),4),
"red_main_rows_node":res["red_main_rows_node"],
"red_top_rows_node":res["red_top_rows_node"],
"ir_red384_build":res["ir_red384_build"],
"ir_tab5_build":res["ir_tab5_build"],
"tab5_gib":round(res["tab5_bytes_node"]/(1 << 30),4),
"tab5_bytes_node":res["tab5_bytes_node"],
"loc_comb_eib":round(res["loc_comb_bytes_node"]/(1 << 60),6),
"twid_tib":round(res["twid_bytes_node"]/(1 << 40),5),
"twid_bytes_node":res["twid_bytes_node"],
"tw_refresh_1p":res["tw_refresh_1p"],
"priv_bytes_node":res["priv_bytes_node"],
"priv_eib":round(res["priv_bytes_node"]/(1 << 60),4),
"prime_cert":res["prime_cert"],
"div_info":res["div_info"],
"dag_cert":res["dag_cert"],
"zero_kc_v55_cert":verify_zero_kc_v55_jensen_and_seq_ds(),
"aux_power_bounds":aux_bounds,
"sensitivity":sens,
"ablation":abl,
}
if __name__=="__main__":
 import json
 print(json.dumps(evaluate_headline(include_sensitivity=True,include_ablation=True),indent=2))
