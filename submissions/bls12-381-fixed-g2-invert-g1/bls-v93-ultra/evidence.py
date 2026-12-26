"""Self-contained evidence harness for BLS12-381 bls-v93-ultra (Author: odinfree)."""
from __future__ import annotations
from dataclasses import fields as dc_fields
import hashlib
import importlib
import json
import os
import re
import sys
import time
from typing import Dict
_HERE=os.path.dirname(os.path.abspath(__file__))
_DIR=os.path.join(_HERE,"files") if os.path.isdir(os.path.join(_HERE,"files")) else _HERE
if _DIR not in sys.path:
 sys.path.insert(0,_DIR)
from ledger import(
L2C_V65_BYTES_NODE,L5_V65_BYTES_NODE,PRIMARY_PROF,PURE_R8_TILE_SCRATCH_BYTES,RED384_V65_BYTES_NODE,
RED384_V65_MAIN_ROWS_NODE,RED384_V69_T_TOP_ROWS,TAB3_B156_BYTES_NODE,
TAB3_B156_ENTRIES_NODE,V65_FUSED_TW_PAIRS_NODE,V75_CTINV_SCRATCH_TW_BYTES,
V80_PROF,V81_IDFT6_TW8_PAIRS_NODE,V81Profile,evaluate_headline,
)
from ledger_prob import(
CLAIM_SCORE,CLAIM_SCORE_DEN,CLAIM_SCORE_NUM,C_REF,
DECLARED_NODE_RAM_CEIL6_NUM,DECLARED_PREPROC_CEIL6_NUM,
DECLARED_PRUN_FLOOR6_NUM,DECLARED_RAM_CEIL6_NUM,
HEADLINE_VERIFY_CAP,HSC_ETA_DEN,HSC_ETA_NUM,
L24_TRIV_MU6_COLLS,RELEASE_NAME,SCORING_N,TRACK_ID,
V76_CRT10_18X_C_LIST,_V76_18X_SCHED_ROWS,
)
from v81_audit import L24_HSC_CAL_48CURVES,verify_v81_kernels
def _check_all_ir_fields_live_wired()->Dict:
 led_txt=open(os.path.join(_DIR,"ledger.py"),"r",encoding="ascii").read()
 aud1=open(os.path.join(_DIR,"v81_audit.py"),"r",encoding="ascii").read()
 aud2=open(os.path.join(_DIR,"v81_audit_ntt.py"),"r",encoding="ascii").read()
 for name,txt in(("v81_audit.py",aud1),("v81_audit_ntt.py",aud2)):
  assert not re.search(r"^\s*_\s*=\s*[\(\[]",txt,re.M),f"Forbidden dummy tuple stub in {name}!"
 aud_all=aud1+"\n"+aud2
 ir_flds=[f.name for f in dc_fields(V81Profile) if f.name.startswith("ir_")]
 arch_consts={"ir_gate","ir_setup_val_final","ir_tb_extra_hash_rec"}
 v80_unused_tb_only={"ir_fp12_mul_red12","ir_cyclo_sqr_red12","ir_kummer_cmq10_32b","ir_r8_ct_nobar_m32_256e","ir_r8_ct_bar_m32_256e","ir_idft6_v94_s4_96e","ir_idft6_v94_s1_48e","ir_idft6_v94_s2_48e","ir_idft6_v94_s3_48e","ir_idft6_v94_s5_48e","ir_fold_sub2_8e"}
 v80_only_legacy_gs={"ir_r8_gs_untw_bar_128e","ir_gs_tr8_64e","ir_gs_twl_32e","ir_idft6_48e"}
 unwired_led=[f for f in ir_flds if f"self.{f}" not in led_txt and f"prof.{f}" not in led_txt]
 unwired_aud_prim=[f for f in ir_flds if f not in arch_consts and f not in v80_only_legacy_gs and f"prof.{f}" not in aud_all]
 v80_diff_flds=[
f for f in ir_flds
if f not in arch_consts and f not in v80_unused_tb_only and getattr(PRIMARY_PROF,f)!=getattr(V80_PROF,f)
]
 unwired_aud_v80=[f for f in v80_diff_flds if f"v80p.{f}" not in aud_all]
 assert not unwired_led,f"Unwired ledger ir_* fields: {unwired_led}"
 assert not unwired_aud_prim,f"Unwired PRIMARY_PROF auditor ir_* fields: {unwired_aud_prim}"
 assert not unwired_aud_v80,f"Unwired V80_PROF auditor ir_* fields: {unwired_aud_v80}"
 asm_files=sorted(fn for fn in os.listdir(_DIR) if fn.endswith(".s"))
 total_globs=0
 for fn in asm_files:
  stxt=open(os.path.join(_DIR,fn),"r",encoding="ascii").read()
  globs=re.findall(r"^\.globl\s+([A-Za-z0-9_]+)",stxt,re.M)
  assert globs,f"No .globl symbols in {fn}"
  total_globs+=len(globs)
  missing_globs=[g for g in globs if f'"{g}"' not in aud_all]
  assert not missing_globs,f"Unaudited .globl symbols in {fn}: {missing_globs}"
 return{
"ir_fields_total":len(ir_flds),
"live_audited_primary_fields":len(ir_flds)-len(arch_consts)-len(v80_only_legacy_gs),
"live_audited_v80_diff_fields":len(v80_diff_flds),
"live_audited_globl_symbols":total_globs,
"zero_dummy_stubs":True,
"zero_unused_asm_files":True,
}
def _check_encoding_and_hygiene()->Dict:
 enc_path=os.path.join(_DIR,"encoding_audit.json")
 enc=json.loads(open(enc_path,"r",encoding="ascii").read())
 assert enc.get("dual_target_werror_all_pass") is True
 asm_files=sorted(fn for fn in os.listdir(_DIR) if fn.endswith(".s"))
 assert asm_files==sorted(enc["files"].keys()),"ASM file list mismatch vs encoding_audit.json"
 _FORBIDDEN_HOST=chr(47)+"Users"+chr(47)
 for fn in asm_files:
  raw=open(os.path.join(_DIR,fn),"rb").read()
  assert len(raw)==enc["files"][fn]["bytes"]<=65536
  assert hashlib.sha256(raw).hexdigest()==enc["files"][fn]["sha256"]
  stxt=raw.decode("ascii")
  assert not re.search(r"\b[xw]18\b",stxt),f"Forbidden platform register x18 in {fn}"
 all_files=sorted(fn for fn in os.listdir(_DIR) if os.path.isfile(os.path.join(_DIR,fn)))
 assert len(all_files)<=32,f"File count {len(all_files)} > 32"
 tot_bytes=0
 for fn in all_files:
  assert not fn.endswith((".pyc",".o")),f"Forbidden build artifact: {fn}"
  raw=open(os.path.join(_DIR,fn),"rb").read()
  tot_bytes+=len(raw)
  assert len(raw)<=65536,f"File too large: {fn} ({len(raw)})"
  txt=raw.decode("ascii")
  assert _FORBIDDEN_HOST not in txt,f"Hardcoded host path in {fn}"
  if fn!="evidence.py":assert "v79_18x_idft6" not in txt,f"Banned v79_18x_idft6 in {fn}"
 assert tot_bytes<=1035000,f"Total bytes {tot_bytes} > 1035000"
 return{"n_files":len(all_files),"n_asm_files":len(asm_files),"total_bytes":tot_bytes,"all_hashes_match":True}
def main()->None:
 t0=time.perf_counter()
 raw=sys.stdin.read().strip()
 inp=json.loads(raw) if raw else{}
 assert isinstance(inp,dict),"stdin JSON must be an object"
 extra_keys=set(inp.keys())-{"quick","mode"}
 assert not extra_keys,f"Unexpected stdin keys: {sorted(extra_keys)}"
 if "quick" in inp:
  assert isinstance(inp["quick"],bool),"quick must be a boolean"
 quick=inp.get("quick",True)
 mode=inp.get("mode","default")
 VALID_MODES=("verify","default","diagnostics","kernels","sensitivity","ablation")
 if mode not in VALID_MODES:
  raise AssertionError(f"unknown mode {mode!r}")
 sub_txt=open(os.path.join(_DIR,"submission.json"),"r",encoding="ascii").read()
 sub_doc=json.loads(sub_txt)
 assert set(sub_doc.keys())=={"version","title","claims","experiments"}
 cl0=sub_doc["claims"][0]
 assert set(cl0.keys())=={"statement","score","evidence"},f"Unexpected claim keys: {set(cl0.keys())}"
 assert isinstance(cl0["score"]["numerator"],str) and isinstance(cl0["score"]["denominator"],str)
 assert cl0.get("evidence")==["proof.md"]
 exp0=sub_doc["experiments"][0]
 assert set(exp0.keys())=={"id","source","purpose","input_schema","initial_inputs"}
 assert exp0.get("source")=="evidence.py"
 assert exp0.get("initial_inputs")==[{"quick":True,"mode":"default"}]
 s_num,s_den=int(cl0["score"]["numerator"]),int(cl0["score"]["denominator"])
 assert s_den>0 and s_num*CLAIM_SCORE_DEN==CLAIM_SCORE_NUM*s_den
 claim_s=f"{CLAIM_SCORE:.6f}"
 frac_s=f"{CLAIM_SCORE_NUM}/{CLAIM_SCORE_DEN}"
 ram_s=f"2^{DECLARED_RAM_CEIL6_NUM / 1e6:.6f} B"
 node_s=f"2^{DECLARED_NODE_RAM_CEIL6_NUM / 1e6:.6f} B"
 pp_s=f"2^{DECLARED_PREPROC_CEIL6_NUM / 1e6:.6f} units"
 prun_s=f"{DECLARED_PRUN_FLOOR6_NUM / 1e9:.9f}"
 assert TRACK_ID in cl0["statement"] and claim_s in sub_doc["title"] and claim_s in cl0["statement"]
 assert f"C_ref={C_REF}" in cl0["statement"]
 assert ram_s in cl0["statement"] and node_s in cl0["statement"] and pp_s in cl0["statement"]
 assert "zero nonuniform advice" in cl0["statement"] and "> 0.39" in cl0["statement"]
 _c_str="["+",".join(str(c) for c in V76_CRT10_18X_C_LIST)+"]"
 _nB=sum(s.count("B") for r in _V76_18X_SCHED_ROWS for s in r[1:] if len(s)>1)
 _nb=sum(1 for r in _V76_18X_SCHED_ROWS for s in r[1:] if s=="b")
 _nU=sum(s.count("U") for r in _V76_18X_SCHED_ROWS for s in r[1:] if len(s)>1)
 assert _c_str in cl0["statement"],f"Prime list mismatch in submission.json: {_c_str}"
 assert f"B={_nB+_nb} ({_nB}B+{_nb}b)" in cl0["statement"] and f"U={_nU}" in cl0["statement"]
 assert f"eta={HSC_ETA_NUM}/{HSC_ETA_DEN}" in cl0["statement"] and "G=W/32" in cl0["statement"] and "G=W/32" in exp0["purpose"]
 assert RELEASE_NAME=="bls-v93-ultra" and RELEASE_NAME in sub_doc["title"] and RELEASE_NAME in cl0["statement"] and RELEASE_NAME in exp0["purpose"],f"RELEASE_NAME mismatch: {RELEASE_NAME!r}"
 assert "Double-Factored F26O" in cl0["statement"] and "Double-Factored F26O" in exp0["purpose"] and "Factored-(2,6)" not in sub_txt,"F26O mismatch in submission.json"
 assert f"{len(L24_HSC_CAL_48CURVES)}-curve" in exp0["purpose"] and HEADLINE_VERIFY_CAP==18*(1 << 27) and "VERIFY_CAP=18*2^27" in exp0["purpose"]
 assert all(b not in cl0["statement"] for b in("unchanged from bls-v81","B=162","0.6743q","B=133","272,226,222"))
 assert all(b not in exp0["purpose"] for b in("bls-v90","bls-v89","19-curve","G=W/64","B=162","0.6743q"))
 assert all(b not in cl0["statement"] for b in("bls-v90","bls-v89"))
 assert all(b not in sub_txt for b in("bls-v92-eta0995","bls-v92-sub8374","28-curve","99/100","bls-v92-ultra","bls-v90","bls-v89","G=W/64"))
 schema=exp0["input_schema"]
 assert set(schema.keys())=={"type","required","additionalProperties","properties"}
 assert set(schema["properties"].keys())=={"quick","mode"}
 assert sorted(schema.get("required",[]))==["mode","quick"] and schema.get("additionalProperties") is False
 hygiene=_check_encoding_and_hygiene()
 wired=_check_all_ir_fields_live_wired()
 proof_txt=open(os.path.join(_DIR,"proof.md"),"r",encoding="ascii").read()
 assert "{kr[" not in proof_txt and "{hl[" not in proof_txt and "{iv[" not in proof_txt,"Uninterpolated template in proof.md"
 assert f"**Declared Claim:** **`<= 2^{claim_s}`** units (`{frac_s}`" in proof_txt,"Stale headline claim in proof.md"
 assert claim_s in proof_txt and frac_s in proof_txt
 assert ram_s in proof_txt and node_s in proof_txt and pp_s in proof_txt and prun_s in proof_txt
 assert f"`{hygiene['n_asm_files']}` `.s` Files" in proof_txt
 enc_doc=json.loads(open(os.path.join(_DIR,"encoding_audit.json"),"r",encoding="ascii").read())
 for fn,finfo in enc_doc["files"].items():
  assert f"| `{fn}` | `{finfo['bytes']}` | `{finfo['march']}` | `{finfo['sha256'][:16]}...` |" in proof_txt
 assert "CRT10-FRAC256" in proof_txt and "Simple Tabulation" in proof_txt and "V_0 = g^{a0} z^{b0}" in proof_txt
 assert "E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2" in proof_txt
 assert "Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)" in proof_txt,"Missing 128b Dietzfelbinger 2-universality theorem in proof.md"
 assert "0 mu_2/mu_24 trivial collisions" not in proof_txt and "vanishing to 0 at d = 10,080" not in proof_txt
 assert "55" in proof_txt and "mu_6" in proof_txt
 pct_matches=re.findall(r"^\| `[a-z0-9_]+` \| `([0-9]+\.[0-9]+)%` \|",proof_txt,re.M)
 assert len(pct_matches)==10 and abs(sum(float(x) for x in pct_matches)-100.0)<=0.01
 hl=evaluate_headline(
include_sensitivity=(mode in("default","diagnostics","sensitivity","verify")),
include_ablation=(mode in("default","diagnostics","ablation","verify")),
)
 assert hl["release_name"]==RELEASE_NAME=="bls-v93-ultra",f"hl release_name mismatch: {hl['release_name']!r}"
 assert hl["within_claim_exact"] is True and hl["ram_preproc_within_claim_exact"] is True
 assert hl["dag_cert"]["scaled_4set_dups"]==0 and hl["dag_cert"]["scaled_3set_dups"]==0,"Projective scaled-set dup!"
 assert hl["n_triv_mu6_det"]==L24_TRIV_MU6_COLLS==55 and hl["p_succ_lb_floor9"]>=0.390000001
 assert PRIMARY_PROF.verify_cap==18*(1 << 27),"vcap guard"
 assert hl["fp_cap_loss_ub_frac_diff_ge55"] is True,"F-01 guard: +55 mu_6 trivial collisions missing from fp_cap_loss_ub"
 P_proc=1 << PRIMARY_PROF.p_log2
 _min_priv=(
L2C_V65_BYTES_NODE+L5_V65_BYTES_NODE+RED384_V65_BYTES_NODE
+TAB3_B156_BYTES_NODE+V81_IDFT6_TW8_PAIRS_NODE*16+V65_FUSED_TW_PAIRS_NODE*16
)
 assert hl["tab5_bytes_node"]==TAB3_B156_BYTES_NODE and hl["tab5_gib"]>=4325376.0
 assert hl["priv_bytes_node"]>=_min_priv,f"M5 guard: priv_bytes_node={hl['priv_bytes_node']} < {_min_priv}"
 assert PURE_R8_TILE_SCRATCH_BYTES>=4096*(1 << 20),"PURE_R8_TILE_SCRATCH_BYTES < 4 GiB for m_blocks=256"
 assert hl["peak_node_bytes"]>=hl["priv_bytes_node"]+PURE_R8_TILE_SCRATCH_BYTES
 assert "((BLS_P+(1 << 336))**2)" in open(os.path.join(_DIR,"ledger_prob.py"),"r",encoding="ascii").read(),"MINOR-3: missing widened (BLS_P+2^336)^2 in ledger_prob.py"
 assert hl["peak_node_bytes"]>=((15 << 60)+(1 << 56)),"M5 guard: peak_node_bytes too low"
 assert hl["red_main_rows_node"]==RED384_V65_MAIN_ROWS_NODE and hl["red_top_rows_node"]==RED384_V69_T_TOP_ROWS
 _exp_red_build=P_proc*(RED384_V65_MAIN_ROWS_NODE+RED384_V69_T_TOP_ROWS)*PRIMARY_PROF.ir_tbld_modp6
 assert hl["ir_red384_build"]==_exp_red_build,"T_top49 build underbilling guard triggered!"
 _exp_tab3_build=P_proc*((TAB3_B156_ENTRIES_NODE*PRIMARY_PROF.ir_tbld_tab3_8e+7)//8)
 assert hl["ir_tab5_build"]==_exp_tab3_build,"Tab3 SplitMix64 build guard triggered!"
 assert V75_CTINV_SCRATCH_TW_BYTES>=10*37449*8*16,f"V75_CTINV_SCRATCH_TW_BYTES underbilled: {V75_CTINV_SCRATCH_TW_BYTES}"
 _min_twid_b=(10*3*(1 << 18)+V81_IDFT6_TW8_PAIRS_NODE+V65_FUSED_TW_PAIRS_NODE)*16+V75_CTINV_SCRATCH_TW_BYTES
 assert hl["twid_bytes_node"]>=_min_twid_b,"F5 twiddle RAM underbilling guard triggered!"
 _min_tw_ref=P_proc*((1 << 30)*3+(1 << 32)*2)*PRIMARY_PROF.ir_tw_gen_pair
 assert hl["tw_refresh_1p"]>=_min_tw_ref,"F5 inv12/idft6 twiddle refresh guard triggered!"
 assert abs(sum(hl["breakdown_pct"].values())-100.0)<=0.01
 k_res=verify_v81_kernels(quick=quick)
 assert k_res["all_ok"] is True and HSC_ETA_NUM==199 and HSC_ETA_DEN==200 and k_res["l24_frstar_and_48curve_hsc_cal"]["cal_48curves_total_trials"]==9896396 and k_res["l24_frstar_and_48curve_hsc_cal"]["cal_z_birge_vs_eta"]>=10.0 and k_res["l24_frstar_and_48curve_hsc_cal"]["cal_haz5k_z_birge_vs_eta"]>=5.5
 _ivp=k_res["interval_proof_26stage_18x"]
 assert _ivp["bug_a_idft6_odd_bar_verified"] is True,"Bug A guard missing"
 assert _ivp["bug_b_gs_b0_y0_bar_verified"] is True,"Bug B guard missing"
 assert _ivp["dc_pad_q"]==0.5,f"Missing +0.5q DC margin: {_ivp['dc_pad_q']}"
 assert k_res["ct_inv_and_tab3_proof"]["allct_ip2b_512pt_conv_ok"] is True,"Missing ALL-CT ip2b 512-pt conv proof"
 assert PRIMARY_PROF.use_allct_ip2b is True and PRIMARY_PROF.use_v94_nolsl_fold is True and PRIMARY_PROF.use_f26_sched is True and PRIMARY_PROF.use_f26o_sched is True and PRIMARY_PROF.ir_pw_mont_tr8_64e==697 and PRIMARY_PROF.ir_bp2b_nobar_m_64e==526 and k_res["ct_inv_and_tab3_proof"]["allct_ip2b_512pt_primes_checked"]==10,"ALL-CT ip2b/v92 profile guard"
 _mm_q=_ivp["min_margin_q_floor4"]
 assert f"min_margin={_mm_q:.4f}q" in cl0["statement"],f"min_margin mismatch in submission.json: {_mm_q:.4f}q"
 _dc=k_res["wsd6_dc_shift_cert"]
 assert _dc["all_pass"] is True and _dc["mismatches"]==0 and _dc["unique_shifts"]==1 and _dc["max_d_ulp"]<=18 and _dc["max_tau_ulp"]<=18,f"DC shift cert failed: {_dc}"
 assert "Hinge-Q2" in proof_txt and "TV <= 2^-156" in proof_txt and "G_eff = G - 18" in proof_txt and "2x sig2" in proof_txt and "9,896,396" in proof_txt and "48-curve" in proof_txt and "199/200" in proof_txt and "triv_55_ok=20/20" in proof_txt and "BLS_P + 2^336" in proof_txt and "RED384-7x50+T49" in proof_txt and "Zero-Half-" in proof_txt and "m_blocks = 256" in proof_txt and "PURE_R8_TILE_SCRATCH_BYTES" in proof_txt,"Missing Wave 6 theorem tokens in proof.md"
 assert f"total_bytes={hygiene['total_bytes']}" in proof_txt,f"proof.md total_bytes mismatch vs {hygiene['total_bytes']}"
 assert all(b not in proof_txt for b in("bls-v92-eta0995","bls-v92-sub8374","28-curve","99/100","bls-v92-ultra","bls-v90","bls-v89","G=W/64")),"Stale release token in proof.md"
 for _cfn,_rg,_cnt,_anc in(("crt10_tab5_v91_ls64.s","x25",16,".globl _crt10_tab3_b164"),("crt10_tab5_v91_v80.s","x16",1,".globl _v78_kummer")):
  _ct=open(os.path.join(_DIR,_cfn),"r",encoding="ascii").read().split(_anc)[0]
  assert len(re.findall(rf"^ubfx {_rg},x\d+,#31,#5$",_ct,re.M))==_cnt,f"Bad gd32 ubfx in {_cfn}"
  assert len(re.findall(rf"^ubfx {_rg},x\d+,#30,#6$",_ct,re.M))==0,f"Stale gd64 ubfx in {_cfn}"
  assert len(re.findall(rf"^cmp {_rg},#31$",_ct,re.M))==_cnt,f"Bad gd32 cmp in {_cfn}"
  assert len(re.findall(r"^and x6,x5,#0xffff$",_ct,re.M))==0,f"Stale P=2^32 mask in {_cfn}"
 assert f"Track:** `{TRACK_ID}`" in proof_txt and f"`C_ref = {C_REF}`" in proof_txt and f"`scoring_n = {SCORING_N}`" in proof_txt,"Track header mismatch in proof.md"
 if hl.get("sensitivity"):
  _nl=f"{hl['sensitivity']['v81_no_ls64_armv80_0ls64']['claim']:.6f}"
  _zh=f"{hl['sensitivity']['v81_zero_hsc_uncond']['claim']:.6f}"
  assert _nl in proof_txt and _nl in cl0["statement"],f"Stale no_ls64 {_nl}"
  assert _zh in proof_txt and _zh in cl0["statement"],f"Stale zero_hsc_uncond {_zh}"
 if TRACK_ID=="bls12-381-g1-ecdlp-plain":
  assert "G1-to-GT" in proof_txt and "x = 0" in proof_txt and "FAPI-1" not in proof_txt and "83.72" not in proof_txt and "83.73" not in proof_txt and "83.74" not in proof_txt
 if TRACK_ID=="bls12-381-g1-ecdlp":
  assert "W(n)" in proof_txt and "1 <= s < r" in proof_txt and "aux_stream" in proof_txt and "FAPI-1" not in proof_txt and "83.72" not in proof_txt and "83.73" not in proof_txt and "83.74" not in proof_txt
 wc_res=None
 if SCORING_N>0 and mode!="kernels":
  wire_codec=importlib.import_module("wire_codec")
  wc_res=wire_codec.verify_production_pyecc_interop(quick=quick)
  assert wc_res.get("canonical_json_wire_codec_ok") is True
 out={
"release_name":hl["release_name"],
"track_id":TRACK_ID,
"mode":mode,
"quick":quick,
"all_ok":True,
"checks_ok":True,
"within_claim_exact":hl["within_claim_exact"],
"ram_preproc_within_claim_exact":hl["ram_preproc_within_claim_exact"],
"claim_score":hl["claim_score"],
"exact_ub":hl["exact_ub"],
"peak_node_eib":hl["peak_node_eib"],
"peak_node_tib":hl["peak_node_tib"],
"peak_node_log2_ceil6":hl["peak_node_log2_ceil6"],
"memory_log2_bytes_ceil6":hl["memory_log2_bytes_ceil6"],
"preprocessing_log2_ceil6":hl["preprocessing_log2_ceil6"],
"p_run_lb_floor9":hl["p_run_lb_floor9"],
"p_succ_lb_floor9":hl["p_succ_lb_floor9"],
"exp_fp_lsh":hl["exp_fp_lsh"],
"bucket_ovf_ub":hl["bucket_ovf_ub"],
"sched_bar_counts":{"B":_nB,"b":_nb,"total":_nB+_nb,"U":_nU},
"hygiene":hygiene,
"wired_ir_fields":wired,
"kernel_audit":k_res,
"elapsed_s":round(time.perf_counter()-t0,3),
}
 if mode in("default","diagnostics","sensitivity","verify"):
  out["sensitivity"]=hl["sensitivity"]
 if mode in("default","diagnostics","ablation","verify"):
  out["ablation"]=hl["ablation"]
 if mode in("diagnostics","verify"):
  out["breakdown_pct"]=hl["breakdown_pct"]
  out["zero_kc_v55_cert"]=hl["zero_kc_v55_cert"]
 if wc_res is not None:
  out["wire_codec"]={"ok":True,"streaming_peak_bytes_n4096":wc_res.get("streaming_peak_bytes_n4096")}
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
 main()
