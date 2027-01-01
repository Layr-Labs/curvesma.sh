"""Authoritative manifest for bls-v116-vcap (exact verify-cap retune of bls-v115-eval22-comb by odinfree)."""
from __future__ import annotations
from dataclasses import replace
from fractions import Fraction
from typing import Dict,List,Tuple

RELEASE_MANIFEST:Dict={
 "release_name":"bls-v116-vcap",
 "parent_release":"bls-v115-eval22-comb",
 "parent_uuids":{
  "bls12-381-fixed-g1-invert-g2":"3d73e0fe-0987-4dbf-8591-784a98fb13f6",
  "bls12-381-fixed-g2-invert-g1":"c9c00aa8-31b6-4cb6-84d1-1379c73d620d",
  "bls12-381-g1-ecdlp-plain":"e9d8b4be-66f1-48e7-b1ad-3370ea019368",
  "bls12-381-g1-ecdlp":"ba92e992-737a-4efb-b677-f4c5feb544bf",
 },
 "audit_modules":("v110_audit.py","v108_audit_leaf.py","v108_audit_ntt.py","v108_audit_fuse.py","v108_audit_seams.py"),
 "ledger_modules":("ledger.py","w56_manifest.py"),
 "crt10_lock_specs":(
  ("crt10_tab5_v109_ls64.s","cmp_lsl28",24,".globl _crt10_tab3_b164"),
  ("crt10_tab5_v91_v80.s","x16",1,".globl _v78_kummer"),
 ),
 "caps":{
  "max_files":32,
  "max_file_bytes":60000,
  "max_bundle_bytes":1020000,
 },
 "thresholds":{
  "min_p_succ_lb":0.390000001,
  "verify_cap":2211301204,
  "hsc_eta_num":399,
  "hsc_eta_den":400,
  "cal_trials":25887180,
  "cal_z_min":10.0,
  "cal_haz5k_z_min":5.5,
  "cal_new24_z_min":5.5,
  "id6_nb_primes":10,
  "b_total":149,
  "corner_kernels":92,
  "seam_c_elems":512,
  "max_crt10_ulp":18,
  "dc_pad_q":0.5,
  "tab5_min_gib":4325376.0,
  "min_tile_scratch":4096*(1 << 20),
 },
 "forbidden_sub_tokens":(
  "bls-v109-w54","bls-v108-w52","bls-v107-w50","bls-v106-w48","bls-v105-w45","bls-v104-w43","bls-v103-w42","bls-v102-w40",
  "bls-v101-w38","bls-v100-w36","bls-v99-w35","bls-v98-w31","bls-v94-fold-eta0995",
  "bls-v93-allct-ip2b","bls-v92-eta0995","bls-v92-sub8374","28-curve","48-curve",
  "199/200","bls-v91","bls-v90","bls-v89","G=W/64",
 ),
 "forbidden_proof_tokens":(
  "bls-v113-sparse-cap","bls-v108-w52","bls-v107-w50","bls-v106-w48","bls-v105-w45","bls-v104-w43","bls-v103-w42","bls-v102-w40",
  "bls-v101-w38","bls-v100-w36","bls-v94-fold-eta0995","bls-v93-allct-ip2b","bls-v92-eta0995",
  "bls-v92-sub8374","28-curve","48-curve","bls-v91","bls-v90","bls-v89","G=W/64",
 ),
 "required_proof_tokens":(
  "CRT10-FRAC256","Simple Tabulation","V_0 = g^{a0} z^{b0}",
  "E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2",
  "Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)","55","mu_6",
  "Hinge-Q2","TV <= 2^-156","G_eff = G - 18","2x sig2","25,887,180",
  "88-curve","399/400","triv_55_ok=60/60","BLS_P + 2^336",
  "RED384-7x50+T49","Zero-Half-p","m_blocks = 256","total_bytes=",
 ),
}

def format_conj_bndry_prose(conj_bndry_ir:int,total_ir:int)->str:
 """Programmatic W48 MINOR-R2-1 fix: derive conj_bndry_neg_1v text solely from evaluate_core()."""
 rel=conj_bndry_ir/float(total_ir)
 return f"`conj_bndry_neg_1v = {conj_bndry_ir:,} Ir` (`{rel:.2e}` relative)"

def format_seam_b_off_prose(n2:int,s48:int)->str:
 """Programmatic W50 MINOR-1 fix: derive exact HEADLINE_N2 - 3*2^48 cyclic fold offset."""
 off=n2-3*s48
 return f"`HEADLINE_N2 - 3*2^48 = {off:,} === {off & 7} (mod 8)`"

W56_REF_KW:Dict=dict(
 use_w61_v115_eval22_comb=False,
 ir_tbld_modp6=Fraction(823,64),
 verify_cap=18*(1 << 27),
)

W54_REF_KW:Dict=dict(
 use_w61_v115_eval22_comb=False,
 use_w56_v110_kernels=False,
 ir_fp12_mul_red8=10579,
 ir_fp12_mul_red12=11672,
 ir_fwd12_96e=Fraction(20449,32),
 ir_inv12_crt10_96e=Fraction(28065,32),
 ir_idft6_v95_s4_96e=Fraction(50051,64),
 ir_idft6_v95_s3_48e=Fraction(22531,64),
 ir_idft6_v95_s5_48e=Fraction(24963,64),
 ir_idft6_v95_nb_s4_96e=Fraction(47747,64),
 ir_idft6_v95_nb_s3_48e=Fraction(21379,64),
 ir_idft6_v95_nb_s5_48e=Fraction(23811,64),
 pro_inv12=38,
)

W52_REF_KW:Dict={
 **W54_REF_KW,
 **dict(
  use_w54_v109_kernels=False,
  ir_fp12_conj=56,
  ir_fp12_mul_red8=10663,
  ir_fp12_mul_red12=11743,
  ir_cyclo_sqr_red8=4769,
  ir_crt10_tab3_4e=Fraction(4781,8),
 ),
}

W50_REF_KW:Dict={
 **W52_REF_KW,
 **dict(
  ir_fp12_conj=57,
  ir_fp12_mul_red8=10770,
  ir_fp12_mul_red12=11850,
  ir_crt10_tab3_4e=Fraction(4805,8),
  ir_part31_1pass_8e=Fraction(385,8),
  ir_part_comb_req_1pass_8e=37,
  ir_ch_base_4e=Fraction(449,8),
  ir_ch_zero64_8b=Fraction(129,8),
  ir_part_comb_resp1152=Fraction(303,4),
  ir_hash_p64_k18=168,
  ir_radix16_pass_4e=Fraction(145,4),
  ir_coalesce16_dedup=10,
  ir_tbld_cmq10=Fraction(289,8),
  ir_tbld_modp6=Fraction(421,32),
  ir_tbld_tab3_8e=78,
  ir_r8_ct_bar_256e=Fraction(58257,32),
  ir_r8_ct_bar_nv8_256e=Fraction(14609,8),
  ir_r8_ct_nobar_p_256e=Fraction(56081,32),
  ir_r8_ct_nobar_p_nv8_256e=Fraction(14065,8),
  ir_r8_ct_nobar_m_256e=Fraction(56081,32),
  ir_r8_ct_nobar_m_nv8_256e=Fraction(14065,8),
  ir_r8_ct_nobar_nv64_256e=Fraction(112185,64),
  ir_r8_ct_bar_nv64_256e=Fraction(116537,64),
  ir_r8_ct_nobar_m32_256e=Fraction(56121,32),
  ir_r8_ct_bar_m32_256e=Fraction(58297,32),
  ir_r8_ct_nobar_neg_256e=Fraction(28041,16),
  ir_r8_ct_bar_neg_256e=Fraction(29129,16),
  ir_r8_ct_untw_128e=Fraction(20611,32),
  ir_r8_ct_untw_b4_256e=Fraction(24771,16),
  ir_r8_ct_untw_b5_256e=Fraction(25795,16),
  ir_r8x8_bot_pp_64e=Fraction(13713,16),
  ir_r8x8_bot_bp_64e=Fraction(13985,16),
  ir_r8x8_bot_pb_64e=Fraction(14033,16),
  ir_r8x8_bot_pp_pos_64e=Fraction(14225,16),
  ir_r8x8_bot_bp_pos_64e=Fraction(14497,16),
  ir_r8x8_bot_pb_pos_64e=Fraction(14545,16),
  ir_pw_mont_tr8_64e=Fraction(10625,16),
  ir_idft6_v95_s4_96e=Fraction(25027,32),
  ir_idft6_v95_s1_48e=Fraction(7939,32),
  ir_idft6_v95_s2_48e=Fraction(9731,32),
  ir_idft6_v95_s3_48e=Fraction(11267,32),
  ir_idft6_v95_s5_48e=Fraction(12483,32),
  ir_idft6_v95_nb_s4_96e=Fraction(23875,32),
  ir_idft6_v95_nb_s1_48e=Fraction(7363,32),
  ir_idft6_v95_nb_s2_48e=Fraction(9155,32),
  ir_idft6_v95_nb_s3_48e=Fraction(10691,32),
  ir_idft6_v95_nb_s5_48e=Fraction(11907,32),
  ir_fold_sub2_8e=Fraction(281,8),
  ir_dft6_3in_144e=Fraction(19139,32),
  ir_fwd12_96e=Fraction(10225,16),
  ir_inv12_crt10_96e=Fraction(14033,16),
  pro_r8_ct_bar=48,
  pro_r8_ct_nobar=46,
 ),
}

W48_REF_KW:Dict={
 **W50_REF_KW,
 **dict(
  use_w50_v107_kernels=False,
  ir_fp12_mul_red8=10797,
  ir_fp12_mul_red12=11861,
  ir_crt10_tab3_4e=Fraction(2403,4),
  ir_part31_1pass_8e=Fraction(193,4),
  ir_ch_base_4e=Fraction(225,4),
  ir_radix16_pass_4e=Fraction(73,2),
  ir_tbld_modp6=Fraction(211,16),
  ir_r8_ct_bar_256e=Fraction(29137,16),
  ir_r8_ct_bar_nv8_256e=Fraction(3655,2),
  ir_r8_ct_nobar_p_256e=Fraction(28049,16),
  ir_r8_ct_nobar_p_nv8_256e=Fraction(3519,2),
  ir_r8_ct_nobar_m_256e=Fraction(28049,16),
  ir_r8_ct_nobar_m_nv8_256e=Fraction(3519,2),
  ir_r8_ct_nobar_nv64_256e=Fraction(28053,16),
  ir_r8_ct_bar_nv64_256e=Fraction(29141,16),
  ir_r8_ct_nobar_m32_256e=Fraction(14031,8),
  ir_r8_ct_bar_m32_256e=Fraction(14575,8),
  ir_r8_ct_nobar_neg_256e=Fraction(14025,8),
  ir_r8_ct_bar_neg_256e=Fraction(14569,8),
  ir_r8x8_bot_pp_64e=Fraction(6889,8),
  ir_r8x8_bot_bp_64e=Fraction(7025,8),
  ir_r8x8_bot_pb_64e=Fraction(7049,8),
  ir_r8x8_bot_pp_pos_64e=Fraction(7145,8),
  ir_r8x8_bot_bp_pos_64e=Fraction(7281,8),
  ir_r8x8_bot_pb_pos_64e=Fraction(7305,8),
  ir_idft6_v95_s4_96e=Fraction(12227,16),
  ir_idft6_v95_s1_48e=Fraction(1987,8),
  ir_idft6_v95_s2_48e=Fraction(2387,8),
  ir_idft6_v95_s3_48e=Fraction(2771,8),
  ir_idft6_v95_s5_48e=Fraction(3051,8),
  ir_idft6_v95_nb_s4_96e=Fraction(11651,16),
  ir_idft6_v95_nb_s1_48e=Fraction(1843,8),
  ir_idft6_v95_nb_s2_48e=Fraction(2243,8),
  ir_idft6_v95_nb_s3_48e=Fraction(2627,8),
  ir_idft6_v95_nb_s5_48e=Fraction(2907,8),
  ir_fold_sub2_8e=Fraction(59,2),
  ir_dft6_3in_144e=Fraction(9571,16),
  ir_fwd12_96e=Fraction(10257,16),
  ir_inv12_crt10_96e=Fraction(7017,8),
  pro_r8_ct_bar=47,
  pro_r8_ct_nobar=45,
  pro_fwd12=35,
 ),
}

V80_PROF_KW:Dict=dict(
 is_v80=True,hop_num=657,hop_den=256,
 use_red7x50=False,use_cmq0hp=False,use_zero_f2_io=False,
 use_18x_stratified_r8=False,use_v75_ct_inv=False,use_v75_fwd_untw=False,
 use_allct_inv=False,use_allct_ip2b=False,use_v95_nolsl_fold=False,
 use_w42_hybrid_r4=False,use_w43_r8_12bf_r444=False,use_w45_v105_kernels=False,
 use_w48_v106_kernels=False,use_w50_v107_kernels=False,use_w54_v109_kernels=False,
 use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False,
 ir_fp12_conj=156,ir_fp12_mul_red8=16585,ir_cyclo_sqr_red8=6429,
 ir_kummer_cmq10_48b=4170,ir_crt10_tab3_4e=813,ir_tab3_emit2_extra=27,
 ir_part31_1pass_8e=63,ir_part_comb_req_1pass_8e=45,ir_ch_base_4e=82,
 ir_ch_walk=9,ir_ch_zero64_8b=44,ir_comb_loc_1152b=199,
 ir_part_comb_resp1152=187,ir_ckpt_io=238,ir_hash_p64_k18=225,
 ir_radix16_pass_4e=55,ir_coalesce16_dedup=10,
 ir_tbld_cmq10=42,ir_tbld_modp6=22,ir_tbld_tab3_8e=82,
 ir_r8_gs_256e=2421,ir_r8_gs_nv8_256e=2433,
 ir_r8_ct_bar_256e=2420,ir_r8_ct_bar_nv8_256e=2432,
 ir_r8_ct_nobar_p_256e=2340,ir_r8_ct_nobar_p_nv8_256e=2352,
 ir_r8_ct_nobar_m_256e=2340,ir_r8_ct_nobar_m_nv8_256e=2352,
 ir_r8_ct_untw_128e=780,ir_r8_gs_untw_bar_128e=1044,
 ir_ct_tr8_nobar_64e=680,ir_bo2_3in_tr8_64e=824,ir_bo2_4in_tr8_64e=824,
 ir_gs_tr8_64e=704,ir_pw_mont_tr8_64e=1056,ir_gs_twl_32e=320,
 ir_bp2b_bar_64e=628,ir_bp2b_sa_bar_64e=628,ir_bp2b_nobar_64e=628,ir_bp2b_nobar_m_64e=628,
 ir_idft6_48e=356,ir_idft6_nobar_x0_48e=356,ir_dft6_3in_144e=590,ir_dft6_4in_48e=364,
 ir_fold_surv_32e=180,ir_fold_skip_8e=10,ir_fwd12_96e=772,ir_inv12_crt10_96e=828,
)

def _cd_fr(num,den:int)->int:
 f=Fraction(num)
 return (f.numerator+den*f.denominator-1)//(den*f.denominator)

def legacy_r8_block_ir(prof,ne:int,sched:Tuple[str,...],bot:str,w43_ref:Dict,gs:bool=False,last_stage_nv8:bool=False,j0_spec:Tuple[Tuple[int,int,int],...]=(),stage0_neg_frac:Fraction=Fraction(0))->Tuple[int,int]:
 n_stages=len(sched)+1
 n_tr=(ne+(1 <<(3*n_stages))-1)//(1 <<(3*n_stages))
 body_ir=0;n_sc=len(sched);stage_pro=0
 j0_map={si:(g_j,bm) for si,g_j,bm in j0_spec if bm in(5,7)} if prof.use_j0_untw_bar else{}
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
    k_j0=w43_ref["r8_ub5"] if bm==5 else w43_ref["r8_ub7"]
    ne_j0=ne//g_j
    k_rem=(Fraction(g_j//4,g_j-1)*k_neg+Fraction(g_j-1-(g_j//4),g_j-1)*k_ir) if(not prof.is_v80 and g_j>1) else k_ir
    body_ir+=_cd_fr(ne_j0*k_j0,256)+_cd_fr((ne-ne_j0)*k_rem,256)
    stage_pro+=w43_ref["p_ub"]
   else:
    body_ir+=_cd_fr(ne*k_ir,256)
  elif st=="ct_untw":
   body_ir+=_cd_fr(ne*prof.ir_r8_ct_untw_128e,128);stage_pro+=74 if prof.is_v80 else prof.pro_r8_ct_untw
  elif st=="gs":
   body_ir+=_cd_fr(ne*(prof.ir_r8_gs_nv8_256e if is_nv8 else prof.ir_r8_gs_256e),256);stage_pro+=74
  elif st=="gs_untw_bar":
   body_ir+=(ne*prof.ir_r8_gs_untw_bar_128e+127)//128;stage_pro+=74
  else:
   raise ValueError(f"Unknown stage {st!r}")
 if bot=="ct_tr8_nobar":
  bot_ir,bot_p=_cd_fr(ne*(prof.ir_ct_tr8_nobar_64e if prof.use_16x_zerobar_r8 else prof.ir_bo2_3in_tr8_64e),64),37
 elif bot=="r8_ct_nobar":
  bot_ir,bot_p=_cd_fr(ne*(prof.ir_r8_ct_nobar_p_256e if prof.use_16x_zerobar_r8 else prof.ir_r8_ct_bar_256e),256),(prof.pro_r8_ct_nobar if prof.use_16x_zerobar_r8 else prof.pro_r8_ct_bar)
 elif bot=="r8_ct_nobar_exit":
  bot_ir,bot_p=_cd_fr(ne*(w43_ref["r8_nb_ex"] if prof.use_16x_zerobar_r8 else w43_ref["r8_b_ex"]),256),(w43_ref["p_nb_ex"] if prof.use_16x_zerobar_r8 else w43_ref["p_b_ex"])
 elif bot=="r8_ct_bar_exit":
  bot_ir,bot_p=_cd_fr(ne*w43_ref["r8_b_ex"],256),w43_ref["p_b_ex"]
 elif bot=="r8_ct_nobar_m":
  bot_ir,bot_p=_cd_fr(ne*(prof.ir_r8_ct_nobar_m_256e if prof.use_16x_zerobar_r8 else prof.ir_r8_ct_bar_256e),256),(prof.pro_r8_ct_nobar if prof.use_16x_zerobar_r8 else prof.pro_r8_ct_bar)
 elif bot=="r8_ct_bar":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_r8_ct_bar_256e,256),prof.pro_r8_ct_bar
 elif bot in("r8_m32_p","r8_m32_m"):
  bot_ir,bot_p=_cd_fr(ne*(prof.ir_r8_ct_nobar_m32_256e if prof.use_pure_r8_m32 else prof.ir_ct_tr8_nobar_64e*4),256),(prof.pro_r8_ct_nobar if prof.use_pure_r8_m32 else 37)
 elif bot=="r8_m32_b":
  bot_ir,bot_p=_cd_fr(ne*(prof.ir_r8_ct_bar_m32_256e if prof.use_pure_r8_m32 else prof.ir_bp2b_bar_64e*4),256),(prof.pro_r8_ct_bar if prof.use_pure_r8_m32 else w43_ref["p_bp2b_b"])
 elif bot=="bo2_3in":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_bo2_3in_tr8_64e,64),47
 elif bot=="bo2_4in":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_bo2_4in_tr8_64e,64),46
 elif bot=="bp2b":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_bp2b_bar_64e,64),w43_ref["p_bp2b_b"]
 elif bot=="bp2b_sa":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_bp2b_sa_bar_64e,64),w43_ref["p_bp2b_b"]
 elif bot=="bp2b_nobar":
  bot_ir,bot_p=_cd_fr(ne*(prof.ir_bp2b_nobar_64e if prof.use_18x_stratified_r8 else prof.ir_bp2b_bar_64e),64),(w43_ref["p_bp2b_nb"] if prof.use_18x_stratified_r8 else w43_ref["p_bp2b_b"])
 elif bot=="bp2b_nobar_m":
  bot_ir,bot_p=_cd_fr(ne*(prof.ir_bp2b_nobar_m_64e if prof.use_18x_stratified_r8 else prof.ir_bp2b_bar_64e),64),(w43_ref["p_bp2b_nb"] if prof.use_18x_stratified_r8 else w43_ref["p_bp2b_b"])
 elif bot=="pw_mont":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_pw_mont_tr8_64e,64),44
 elif bot=="gs_tr8":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_gs_tr8_64e,64),32
 elif bot=="gs_twl8":
  bot_ir,bot_p=_cd_fr(ne*prof.ir_gs_twl_32e,32),26
 else:
  raise ValueError(f"Unknown bottom stage {bot!r}")
 return body_ir+bot_ir,n_tr*(stage_pro+bot_p)

_HYB_BITS={"r8u":3,"r8":3,"r8_m32":3,"r8_ex":3,"r4":2,"r4_n32":2,"r4_n8":2,"r4_n2":2,"r4x4":4,"r4x4_pos":4}
def legacy_hybrid_block_ir(prof,ne:int,total_bits:int,kinds:Tuple[str,...],sched:str,w42_ref:Dict,w43_ref:Dict,j0_spec:Tuple[Tuple[int,int,int],...]=(),stage0_neg_frac:Fraction=Fraction(0))->Tuple[int,int]:
 assert sum(_HYB_BITS[k] for k in kinds)==total_bits
 n_tr=(ne+(1 << total_bits)-1)//(1 << total_bits)
 j0_map={si:(g_j,bm) for si,g_j,bm in j0_spec if bm==3} if prof.use_j0_untw_bar else{}
 body_ir=0;stage_pro=0;pos=0;R=w42_ref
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
    body_ir+=_cd_fr(ne*(w43_ref["r8_b_ex"] if is_b else w43_ref["r8_nb_ex"]),256);stage_pro+=w43_ref["p_b_ex"] if is_b else w43_ref["p_nb_ex"]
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

def build_sensitivity_rows(PRIMARY_PROF,ALT_PROF,V80_PROF,LEGACY_SENS_KW,HSC_ETA_NUM,HSC_ETA_DEN):
 return[
  ("primary_v111_w57_hsc",PRIMARY_PROF,True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),
  ("v81_v65_dag_p32_hsc0985",replace(PRIMARY_PROF,use_l24_dag=False,p_log2=32,lsh_b_key=157,lsh_ins_num=17,lsh_ins_den=16,verify_cap=1 << 31),True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),
  ("v81_l24_p32_lowram_hsc0985",replace(PRIMARY_PROF,p_log2=32,lsh_b_key=157,lsh_ins_num=17,lsh_ins_den=16,verify_cap=1 << 31),True,"exact_twin",False,HSC_ETA_NUM,HSC_ETA_DEN),
  ("v81_10p5x_b164_above_bday",replace(PRIMARY_PROF,**LEGACY_SENS_KW["10p5x"]),True,"exact_twin",False,19,20),
  ("v81_6x_b172_above_bday",replace(PRIMARY_PROF,**LEGACY_SENS_KW["6x"]),True,"exact_twin",False,19,20),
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

def build_ablation_rows(PRIMARY_PROF,LEGACY_ABL_KW):
 v80_wsd_base=replace(PRIMARY_PROF,**LEGACY_ABL_KW["v80_wsd"],use_w50_v107_kernels=False,use_w54_v109_kernels=False,use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False)
 return[
  ("abl_base_v80_wsd_ref",v80_wsd_base),
  ("abl_no_v116_vcap_parent_cap",replace(PRIMARY_PROF,verify_cap=133*(1 << 24))),
  ("abl_no_w61_eval22_comb_v114",replace(PRIMARY_PROF,use_w61_v115_eval22_comb=False)),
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
  ("abl_no_w60_dirichlet_tbld_v113",replace(PRIMARY_PROF,ir_tbld_modp6=Fraction(193,16))),
  ("abl_no_w57_all_v111_w56_ref",replace(PRIMARY_PROF,**W56_REF_KW)),
  ("abl_no_w57_modp6_bwd_v111",replace(PRIMARY_PROF,ir_tbld_modp6=Fraction(823,64))),
  ("abl_no_w57_vcap33_v111",replace(PRIMARY_PROF,verify_cap=18*(1 << 27))),
  ("abl_no_w56_all_v110_w54_ref",replace(PRIMARY_PROF,**{**W54_REF_KW,**W56_REF_KW})),
  ("abl_no_w56_eval11_v110",replace(PRIMARY_PROF,ir_fp12_mul_red8=10579)),
  ("abl_no_w56_idft6_v110",replace(PRIMARY_PROF,ir_idft6_v95_s4_96e=Fraction(50051,64),ir_idft6_v95_s3_48e=Fraction(22531,64),ir_idft6_v95_s5_48e=Fraction(24963,64),ir_idft6_v95_nb_s4_96e=Fraction(47747,64),ir_idft6_v95_nb_s3_48e=Fraction(21379,64),ir_idft6_v95_nb_s5_48e=Fraction(23811,64))),
  ("abl_no_w56_bp2b_perm_v110",replace(PRIMARY_PROF,ir_r8x8_bot_bp_perm_64e=Fraction(27969,32),ir_r8x8_bot_pb_perm_64e=Fraction(28065,32))),
  ("abl_no_w54_all_v109_w52_ref",replace(PRIMARY_PROF,**W52_REF_KW)),
  ("abl_no_w52_all_v108_w50_ref",replace(PRIMARY_PROF,**W50_REF_KW)),
  ("abl_no_w50_all_v107_w48_ref",replace(PRIMARY_PROF,**W48_REF_KW)),
  ("abl_no_w50_seam_b_ip1_pos",replace(PRIMARY_PROF,use_w50_v107_kernels=False)),
  ("abl_no_w48_all_v106_w45_ref",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w45_ref"],use_w50_v107_kernels=False,use_w54_v109_kernels=False,use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False)),
  ("abl_no_w48_idft6_edge_u8",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w48_idft6_edge"])),
  ("abl_no_w45_all_v105_w43_ref",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w43_ref"],use_w50_v107_kernels=False,use_w54_v109_kernels=False,use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False)),
  ("abl_no_w43_r8_12bf_r444_leaf_inv12_w42_ref",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w42_ref"],use_w50_v107_kernels=False,use_w54_v109_kernels=False,use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False)),
  ("abl_no_w42_hybrid_r4_w40_r8",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w40_r8"],use_w50_v107_kernels=False,use_w54_v109_kernels=False,use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False)),
  ("abl_no_w40_leaf_cmq_ntt",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w40_leaf"],use_w54_v109_kernels=False,use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False)),
  ("abl_no_w38_fwd_leaf_and_ntt",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w38_ntt"],use_w50_v107_kernels=False,use_w54_v109_kernels=False,use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False)),
  ("abl_no_w36_sign_absorbed_9f",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w36_9f"],use_w50_v107_kernels=False,use_w54_v109_kernels=False,use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False)),
  ("abl_no_w35_fused_shoup_bf",replace(PRIMARY_PROF,**LEGACY_ABL_KW["w35_sh"],use_w50_v107_kernels=False,use_w54_v109_kernels=False,use_w56_v110_kernels=False,use_w61_v115_eval22_comb=False)),
 ]
