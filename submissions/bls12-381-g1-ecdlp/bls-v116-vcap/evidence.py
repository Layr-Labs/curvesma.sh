"""Self-contained evidence harness for BLS12-381 bls-v116-vcap (parent bls-v115-eval22-comb by odinfree; exact verify-cap retune by Phoenix0075)."""
from __future__ import annotations
from dataclasses import fields as dc_fields,replace as dc_replace
import hashlib
import importlib
import json
import math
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
CRT10_CONST_BYTES_NODE,L2C_V65_BYTES_NODE,L5_V65_BYTES_NODE,PRIMARY_PROF,PURE_R8_TILE_SCRATCH_BYTES,RED384_V65_BYTES_NODE,
RED384_V65_MAIN_ROWS_NODE,RED384_V69_T_TOP_ROWS,TAB3_B156_BYTES_NODE,
TAB3_B156_ENTRIES_NODE,V65_FUSED_TW_PAIRS_NODE,V75_CTINV_SCRATCH_TW_BYTES,
V80_PROF,V81_IDFT6_TW8_PAIRS_NODE,V81Profile,evaluate_core,evaluate_headline,
)
from ledger_prob import(
CLAIM_SCORE,CLAIM_SCORE_DEN,CLAIM_SCORE_NUM,C_REF,
DECLARED_NODE_RAM_CEIL6_NUM,DECLARED_PREPROC_CEIL6_NUM,
DECLARED_PRUN_FLOOR6_NUM,DECLARED_RAM_CEIL6_NUM,
HEADLINE_N2,HEADLINE_VERIFY_CAP,HSC_ETA_DEN,HSC_ETA_NUM,
L24_TRIV_MU6_COLLS,SCORING_N,TRACK_ID,
V76_CRT10_18X_C_LIST,_V110_18X_HYBRID_ROWS,
)
from v110_audit import L24_HSC_CAL_88CURVES,verify_v110_kernels
from w56_manifest import RELEASE_MANIFEST,format_conj_bndry_prose,format_seam_b_off_prose
def _check_all_ir_fields_live_wired()->Dict:
 led_txt="\n".join(open(os.path.join(_DIR,m),"r",encoding="ascii").read() for m in RELEASE_MANIFEST["ledger_modules"])
 aud_parts=[]
 for name in RELEASE_MANIFEST["audit_modules"]:
  txt=open(os.path.join(_DIR,name),"r",encoding="ascii").read()
  assert not re.search(r"^\s*_\s*=\s*[\(\[]",txt,re.M),f"Forbidden dummy tuple stub in {name}!"
  aud_parts.append(txt)
 aud_all="\n".join(aud_parts)
 ir_flds=[f.name for f in dc_fields(V81Profile) if f.name.startswith("ir_")]
 arch_consts={"ir_gate","ir_setup_val_final","ir_tb_extra_hash_rec"}
 v80_unused_tb_only={
"ir_fp12_mul_red12","ir_cyclo_sqr_red12","ir_kummer_cmq10_32b",
"ir_r8_ct_nobar_m32_256e","ir_r8_ct_bar_m32_256e",
"ir_r8_ct_nobar_nv64_256e","ir_r8_ct_bar_nv64_256e",
"ir_r8_ct_nobar_neg_256e","ir_r8_ct_bar_neg_256e",
"ir_r8_ct_untw_b2_256e","ir_r8_ct_untw_b3_256e","ir_r8_ct_untw_b4_256e","ir_r8_ct_untw_b4s1_256e","ir_r8_ct_untw_b5_256e",
"ir_r8_ct_untw_b4_neg_256e","ir_r8_ct_untw_b5_neg_256e",
"ir_r8x8_bot_pp_64e","ir_r8x8_bot_bp_64e","ir_r8x8_bot_pb_64e",
"ir_r8x8_bot_bp_perm_64e","ir_r8x8_bot_pb_perm_64e",
"ir_r8x8_bot_pp_pos_64e","ir_r8x8_bot_bp_pos_64e","ir_r8x8_bot_pb_pos_64e",
"ir_dft6_3in_bar0_144e","ir_dft6_3in_nobar_144e",
"ir_inv12_1bar10_crt10_96e","ir_inv12_1bar16_crt10_96e","ir_inv12_nobar_crt10_96e",
"ir_r4x4x4_bot_ppp_64e","ir_r4x4x4_bot_bpp_64e","ir_r4x4x4_bot_pbp_64e","ir_r4x4x4_bot_ppb_64e",
"ir_r4x4x4_bot_bpp_pos_64e","ir_r4x4x4_bot_pbp_pos_64e","ir_r4x4x4_bot_ppb_pos_64e",
"ir_idft6_v95_s4_96e","ir_idft6_v95_s1_48e","ir_idft6_v95_s2_48e","ir_idft6_v95_s3_48e","ir_idft6_v95_s5_48e",
"ir_idft6_v95_nb_s4_96e","ir_idft6_v95_nb_s1_48e","ir_idft6_v95_nb_s2_48e","ir_idft6_v95_nb_s3_48e","ir_idft6_v95_nb_s5_48e",
"ir_fold_sub2_8e","ir_root4_conj1_plan",
"ir_eval11_preb_red8","ir_eval11_preab_red8","ir_eval22_build","ir_part_comb_resp2560",
}
 v80_only_legacy_gs={"ir_r8_gs_256e","ir_r8_gs_nv8_256e","ir_r8_gs_untw_bar_128e","ir_ct_tr8_nobar_64e","ir_bo2_3in_tr8_64e","ir_bo2_4in_tr8_64e","ir_gs_tr8_64e","ir_gs_twl_32e","ir_bp2b_bar_64e","ir_bp2b_sa_bar_64e","ir_bp2b_nobar_64e","ir_bp2b_nobar_m_64e","ir_idft6_48e","ir_idft6_nobar_x0_48e","ir_r4x4x4_bot_ppp_64e","ir_r4x4x4_bot_bpp_64e","ir_r4x4x4_bot_pbp_64e","ir_r4x4x4_bot_ppb_64e","ir_r4x4x4_bot_bpp_pos_64e","ir_r4x4x4_bot_pbp_pos_64e","ir_r4x4x4_bot_ppb_pos_64e"}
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
 pro_flds=[f.name for f in dc_fields(V81Profile) if f.name.startswith("pro_")]
 pro_legacy={"pro_r4x4x4_bot"}
 assert not[f for f in pro_flds if f"prof.{f}" not in led_txt],"Unwired ledger pro fields"
 assert not[f for f in pro_flds if f not in pro_legacy and f"prof.{f}" not in aud_all],"Unwired auditor pro fields"
 # Active W56 + W54 + W50 Seam B + W48 polarity & conj_1v boundary-sign fixup live verification
 assert PRIMARY_PROF.use_w50_v107_kernels is True and PRIMARY_PROF.use_w48_v106_kernels is True and PRIMARY_PROF.use_w54_v109_kernels is True and PRIMARY_PROF.use_w56_v110_kernels is True and PRIMARY_PROF.use_w61_v115_eval22_comb is True
 c_prim=evaluate_core(PRIMARY_PROF)
 assert c_prim["conj_bndry_neg_1v_ir"]>0,"W48/W50 conj_1v k1 in {0,2^29}/k48 in {0,2^47} boundary neg unbilled!"
 assert evaluate_core(dc_replace(PRIMARY_PROF,use_w50_v107_kernels=False))["total_ir"]>c_prim["total_ir"],"W50 Seam B switch is dead!"
 assert evaluate_core(dc_replace(PRIMARY_PROF,use_w54_v109_kernels=False))["total_ir"]>c_prim["total_ir"],"W54 root4_conj1 switch is dead!"
 assert evaluate_core(dc_replace(PRIMARY_PROF,use_w56_v110_kernels=False))["total_ir"]>c_prim["total_ir"],"W56 v110 switch is dead!"
 assert evaluate_core(dc_replace(PRIMARY_PROF,use_w61_v115_eval22_comb=False))["total_ir"]>c_prim["total_ir"],"W61 eval22 switch is dead!"
 for pf_act in ("bo1_t_stage0_neg_frac","ip2a_ct_stage0_neg_frac"):
  assert f"prof.{pf_act}" in aud_all,f"Unaudited active polarity field {pf_act}"
  c_pert=evaluate_core(dc_replace(PRIMARY_PROF,**{pf_act:0}))
  assert c_pert["total_ir"]!=c_prim["total_ir"],f"Active W48/W50 polarity field {pf_act} is dead!"
 w45_abl=dc_replace(PRIMARY_PROF,use_w48_v106_kernels=False,use_w50_v107_kernels=False)
 c_w45=evaluate_core(w45_abl)
 assert c_w45["conj_bndry_neg_1v_ir"]==0,"W45 ablation must not bill W48/W50 conj_bndry_neg_1v"
 assert evaluate_core(dc_replace(w45_abl,bp1_t_stage0_neg_frac=0))["total_ir"]!=c_w45["total_ir"],"W45 bp1_t_stage0_neg_frac dead!"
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
 caps=RELEASE_MANIFEST["caps"]
 enc_path=os.path.join(_DIR,"encoding_audit.json")
 enc=json.loads(open(enc_path,"r",encoding="ascii").read())
 assert enc.get("dual_target_werror_all_pass") is True
 asm_files=sorted(fn for fn in os.listdir(_DIR) if fn.endswith(".s"))
 assert asm_files==sorted(enc["files"].keys()),"ASM file list mismatch vs encoding_audit.json"
 _FORBIDDEN_HOST=chr(47)+"Users"+chr(47)
 for fn in asm_files:
  raw=open(os.path.join(_DIR,fn),"rb").read()
  assert len(raw)==enc["files"][fn]["bytes"]<=caps["max_file_bytes"]
  assert hashlib.sha256(raw).hexdigest()==enc["files"][fn]["sha256"]
  stxt=raw.decode("ascii")
  assert not re.search(r"\b[xw]18\b",stxt),f"Forbidden platform register x18 in {fn}"
 all_files=sorted(fn for fn in os.listdir(_DIR) if os.path.isfile(os.path.join(_DIR,fn)))
 assert len(all_files)<=caps["max_files"],f"File count {len(all_files)} > {caps['max_files']}"
 tot_bytes=0
 for fn in all_files:
  assert not fn.endswith((".pyc",".o",".so",".dylib")),f"Forbidden build artifact: {fn}"
  raw=open(os.path.join(_DIR,fn),"rb").read()
  tot_bytes+=len(raw)
  assert len(raw)<=caps["max_file_bytes"],f"File too large: {fn} ({len(raw)})"
  txt=raw.decode("ascii")
  assert _FORBIDDEN_HOST not in txt,f"Hardcoded host path in {fn}"
 assert tot_bytes<=caps["max_bundle_bytes"],f"Total bytes {tot_bytes} > {caps['max_bundle_bytes']}"
 return{"n_files":len(all_files),"n_asm_files":len(asm_files),"total_bytes":tot_bytes,"all_hashes_match":True}
def main()->None:
 t0=time.perf_counter()
 thr=RELEASE_MANIFEST["thresholds"]
 caps=RELEASE_MANIFEST["caps"]
 rel_name=RELEASE_MANIFEST["release_name"]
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
 assert s_den>0 and math.gcd(s_num,s_den)==1 and s_num*CLAIM_SCORE_DEN==CLAIM_SCORE_NUM*s_den
 _claim_whole,_claim_rem=divmod(CLAIM_SCORE_NUM,CLAIM_SCORE_DEN)
 claim_s=f"{_claim_whole}.{_claim_rem:012d}"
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
 _nB=sum(sum(s.count("B") for s in r[4:10]) for r in _V110_18X_HYBRID_ROWS)
 _nb=0
 _nU=sum(sum(s.count("U") for s in r[4:10]) for r in _V110_18X_HYBRID_ROWS)
 _nid6=sum(1 for r in _V110_18X_HYBRID_ROWS if r[1]>=1)
 assert _c_str in cl0["statement"],f"Prime list mismatch in submission.json: {_c_str}"
 assert f"B={_nB}" in cl0["statement"] and f"U={_nU}" in cl0["statement"] and f"id6_nb={_nid6}/10" in cl0["statement"]
 assert f"eta={HSC_ETA_NUM}/{HSC_ETA_DEN}" in cl0["statement"] and "G=W/32" in cl0["statement"] and "G=W/32" in exp0["purpose"]
 assert rel_name in cl0["statement"] and rel_name in exp0["purpose"]
 assert f"{len(L24_HSC_CAL_88CURVES)}-curve" in exp0["purpose"] and HEADLINE_VERIFY_CAP==thr["verify_cap"] and f"VERIFY_CAP={HEADLINE_VERIFY_CAP}" in exp0["purpose"]
 assert all(b not in sub_txt for b in RELEASE_MANIFEST["forbidden_sub_tokens"]) and not re.search(r"(?<!\d)99/100(?!\d)",sub_txt)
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
 pct_matches=re.findall(r"^\| `[a-z0-9_]+` \| `([0-9]+\.[0-9]+)%` \|",proof_txt,re.M)
 assert len(pct_matches)==10 and abs(sum(float(x) for x in pct_matches)-100.0)<=0.01
 hl=evaluate_headline(
include_sensitivity=(mode in("default","diagnostics","sensitivity","verify")),
include_ablation=(mode in("default","diagnostics","ablation","verify")),
)
 assert hl["release_name"]==rel_name
 assert hl["within_claim_exact"] is True and hl["ram_preproc_within_claim_exact"] is True
 assert hl["dag_cert"]["scaled_4set_dups"]==0 and hl["dag_cert"]["scaled_3set_dups"]==0
 assert hl["n_triv_mu6_det"]==L24_TRIV_MU6_COLLS==55 and hl["p_succ_lb_floor9"]>=thr["min_p_succ_lb"]
 assert PRIMARY_PROF.verify_cap==thr["verify_cap"]
 assert hl["fp_cap_loss_ub_frac_diff_ge55"] is True
 # Programmatic W48 MINOR-R2-1 & W50 MINOR-1 locks
 assert format_conj_bndry_prose(hl["conj_bndry_neg_1v_ir"],int(hl["total_ir_str"])) in proof_txt,"conj_bndry_neg_1v prose drift in proof.md!"
 assert format_seam_b_off_prose(HEADLINE_N2,1 << 48) in proof_txt,"HEADLINE_N2 - 3*2^48 prose drift in proof.md!"
 P_proc=1 << PRIMARY_PROF.p_log2
 _min_priv=(
L2C_V65_BYTES_NODE+L5_V65_BYTES_NODE+RED384_V65_BYTES_NODE
+TAB3_B156_BYTES_NODE+V81_IDFT6_TW8_PAIRS_NODE*16+V65_FUSED_TW_PAIRS_NODE*16
)
 assert hl["tab5_bytes_node"]==TAB3_B156_BYTES_NODE and hl["tab5_gib"]>=thr["tab5_min_gib"]
 assert hl["priv_bytes_node"]>=_min_priv
 assert PURE_R8_TILE_SCRATCH_BYTES>=thr["min_tile_scratch"]
 assert hl["peak_node_bytes"]>=hl["priv_bytes_node"]+PURE_R8_TILE_SCRATCH_BYTES
 assert "((BLS_P+(1 << 336))**2)" in open(os.path.join(_DIR,"ledger_prob.py"),"r",encoding="ascii").read()
 assert hl["peak_node_bytes"]>=((15 << 60)+(1 << 56))
 assert V81_IDFT6_TW8_PAIRS_NODE>=10*2*(1 << 18) and RED384_V69_T_TOP_ROWS>=32768 and CRT10_CONST_BYTES_NODE>=960
 assert V65_FUSED_TW_PAIRS_NODE>=10*(12*(1 << 15)*2+12*(1 << 15)*2+(1 << 16)+(1 << 15)*2+(1 << 15)*2)
 assert V75_CTINV_SCRATCH_TW_BYTES>=10*37449*8*16
 assert RED384_V65_MAIN_ROWS_NODE>=7*(1 << 50)+(1 << 49) and L2C_V65_BYTES_NODE>=8*(1 << 48)*128 and L5_V65_BYTES_NODE>=3*8*(1 << 48)*64
 assert TAB3_B156_BYTES_NODE>=((1 << 48)*2+(1 << 44)+(1 << 15))*8 and TAB3_B156_ENTRIES_NODE>=(1 << 48)*2+(1 << 44)+(1 << 15)
 assert hl["red_main_rows_node"]>=7*(1 << 50)+(1 << 49) and hl["red_top_rows_node"]>=32768
 _exp_red_build=(P_proc*(7*(1 << 50)+(1 << 49)+32768)*PRIMARY_PROF.ir_tbld_modp6.numerator+PRIMARY_PROF.ir_tbld_modp6.denominator-1)//PRIMARY_PROF.ir_tbld_modp6.denominator
 assert hl["ir_red384_build"]>=_exp_red_build
 _exp_tab3_build=P_proc*(((((1 << 48)*2+(1 << 44)+(1 << 15))*PRIMARY_PROF.ir_tbld_tab3_8e.numerator)+8*PRIMARY_PROF.ir_tbld_tab3_8e.denominator-1)//(8*PRIMARY_PROF.ir_tbld_tab3_8e.denominator))
 assert hl["ir_tab5_build"]>=_exp_tab3_build
 _min_twid_b=(10*3*(1 << 18)+V81_IDFT6_TW8_PAIRS_NODE+V65_FUSED_TW_PAIRS_NODE)*16+V75_CTINV_SCRATCH_TW_BYTES
 assert hl["twid_bytes_node"]>=_min_twid_b
 _min_tw_ref=P_proc*((1 << 15)*4681*8+(1 << 15)*37449*8+(1 << 15)*4681*8+(1 << 30)*3+(1 << 32)*2)*PRIMARY_PROF.ir_tw_gen_pair
 assert hl["tw_refresh_1p"]>=_min_tw_ref
 assert abs(sum(hl["breakdown_pct"].values())-100.0)<=0.01
 _r_e0=evaluate_core(PRIMARY_PROF,eta_num=0,eta_den=1)
 _r_e1=evaluate_core(PRIMARY_PROF,eta_num=1,eta_den=1)
 assert _r_e0["p_run_lb_floor9"]==hl["p_run_lb_floor9"]==_r_e1["p_run_lb_floor9"],"H-SC eta leaked into p_run_lb!"
 assert _r_e0["p_succ_lb_floor9"]==hl["p_succ_lb_floor9"]==_r_e1["p_succ_lb_floor9"],"H-SC eta leaked into p_succ_lb!"
 assert _r_e0["K_gate_hex"]==hl["K_gate_hex"]==_r_e1["K_gate_hex"],"H-SC eta leaked into K_gate!"
 k_res=verify_v110_kernels(quick=quick)
 assert k_res["sparse_instruction_storage"]["total_insns"]==k_res["sparse_instruction_storage"]["fast_insns"]+k_res["sparse_instruction_storage"]["slow_raw_insns"]
 assert k_res["sparse_instruction_storage"]["total_insns"]==7627146 and k_res["sparse_instruction_storage"]["slow_raw_insns"]==218174
 assert k_res["all_ok"] is True and k_res["root4_conj1_plan_v109_all16_ok"] is True and k_res["root4_conj1_plan_v109_ir"]<=15 and k_res["root4_conj1_zero_shim_total_ir"]<=PRIMARY_PROF.ir_fp12_conj+PRIMARY_PROF.ir_root4_conj1_plan and k_res["root4_conj1_lazy_gt_p_stages_hit"]>=3 and k_res["root4_conj1_plan_v115_all16_ok"] is True and k_res["root4_conj1_plan_v115_ir"]<=15 and k_res["root4_conj1_v115_zero_shim_total_ir"]<=2*PRIMARY_PROF.ir_fp12_conj+PRIMARY_PROF.ir_root4_conj1_plan and k_res["root4_conj1_v115_lazy_gt_p_stages_hit"]==3 and k_res["eval22_build_ir"]<=PRIMARY_PROF.ir_eval22_build and k_res["eval11_preb_red8_ir"]<=PRIMARY_PROF.ir_eval11_preb_red8 and k_res["eval11_preab_red8_ir"]<=PRIMARY_PROF.ir_eval11_preab_red8 and HSC_ETA_NUM==thr["hsc_eta_num"] and HSC_ETA_DEN==thr["hsc_eta_den"] and k_res["l24_frstar_and_88curve_hsc_cal"]["cal_88curves_total_trials"]==thr["cal_trials"] and k_res["l24_frstar_and_88curve_hsc_cal"]["cal_z_birge_vs_eta"]>=thr["cal_z_min"] and k_res["l24_frstar_and_88curve_hsc_cal"]["cal_haz5k_z_birge_vs_eta"]>=thr["cal_haz5k_z_min"] and k_res["l24_frstar_and_88curve_hsc_cal"]["cal_new24_z_birge_vs_eta"]>=thr["cal_new24_z_min"]
 _ivp=k_res["interval_proof_w48_hybrid_18x"]
 assert _ivp["all_pass"] is True and _ivp["id6_nb_primes"]==thr["id6_nb_primes"] and _ivp["B_total"]==thr["b_total"]
 _fsp=k_res["fused_shoup_bf_proof"]
 assert _fsp["all_corners_pass"] is True and _fsp["corner_kernels_verified"]==thr["corner_kernels"] and _fsp["corner_seam_b_ok"] is True and _fsp["corner_seam_c_ok"] is True and _fsp["corner_seam_e_zero_r8_ex_ok"] is True and _fsp["corner_seam_e_w48_sbo2_prop_ok"] is True and _fsp["corner_w48_r8x8_pw_12bf_seam_ok"] is True and _fsp["algebraic_z64_proof"]["all_10_primes_both_polarities_exact"] is True
 assert _ivp["bug_a_idft6_odd_bar_verified"] is True and _ivp["bug_b_gs_b0_y0_bar_verified"] is True and _ivp["dc_pad_q"]==thr["dc_pad_q"]
 assert k_res["ct_inv_and_tab3_proof"]["allct_ip2b_512pt_conv_ok"] is True
 _zsm=k_res["zero_f2_live_seams"]
 assert PRIMARY_PROF.use_w50_v107_kernels is True and PRIMARY_PROF.use_w48_v106_kernels is True and PRIMARY_PROF.use_w45_v105_kernels is True and PRIMARY_PROF.use_w43_r8_12bf_r444 is True and PRIMARY_PROF.use_v95_nolsl_fold is True and _zsm["seam_a_io2_io1_zero_r8ex_inv12_neg_6144e_ok"] is True and _zsm["seam_b_ip1_r8x8_pos_idft6_u32_zero_shim_384e_ok"] is True and _zsm["seam_b_w50_5stage_r8x8_idft6_io_inv12_s8_ns8_ok"] is True and _zsm["seam_b_w50_off3_fold_ok"] is True and _zsm["seam_c_r8x8_pw_12bf_ip2b_ok"] is True and _zsm["seam_c_elements_verified"]==thr["seam_c_elems"] and _zsm["seam_d_w48_hybrid_4096pt_new12bf_r8_r8x8_bitexact"] is True and _zsm["v98_crt10_3alpha_max_da_ulp"]<=thr["max_crt10_ulp"]
 assert PRIMARY_PROF.use_allct_ip2b is True and PRIMARY_PROF.use_j0_untw_bar is True and PRIMARY_PROF.use_zero_tr_bo2 is True and PRIMARY_PROF.use_idft6_nobar_x0 is True
 _mm_q=_ivp["min_margin_q_floor4"]
 assert f"min_margin={_mm_q:.4f}q" in cl0["statement"],f"min_margin mismatch in submission.json: {_mm_q:.4f}q"
 _dc=k_res["wsd6_dc_shift_cert"]
 assert _dc["all_pass"] is True and _dc["mismatches"]==0 and _dc["unique_shifts"]==1 and _dc["max_d_ulp"]<=thr["max_crt10_ulp"] and _dc["max_tau_ulp"]<=thr["max_crt10_ulp"]
 for tok in RELEASE_MANIFEST["required_proof_tokens"]:
  assert tok in proof_txt,f"Missing required proof token: {tok!r}"
 assert hygiene["total_bytes"]<=caps["max_bundle_bytes"]
 assert all(b not in proof_txt for b in RELEASE_MANIFEST["forbidden_proof_tokens"]) and not re.search(r"(?<!\d)99/100(?!\d)",proof_txt)
 for _cfn,_rg,_cnt,_anc in RELEASE_MANIFEST["crt10_lock_specs"]:
  _ct=open(os.path.join(_DIR,_cfn),"r",encoding="ascii").read().split(_anc)[0]
  if _rg=="cmp_lsl28":
   assert len(re.findall(r"^orr x23,xzr,#0xf800000000000000$",_ct,re.M))==6
   assert len(re.findall(r"^cmp x23,x\d+,lsl #28$",_ct,re.M))==_cnt
   assert len(re.findall(r"^cmp x23,x\d+,lsl #28\nb\.hi ",_ct,re.M))==_cnt
   assert len(re.findall(r"^cmp x23,x\d+,lsl #29$",_ct,re.M))==0
   assert "0xfc00000000000000" not in _ct
  else:
   assert len(re.findall(rf"^ubfx {_rg},x\d+,#31,#5$",_ct,re.M))==_cnt
   assert len(re.findall(rf"^cmp {_rg},#31$",_ct,re.M))==_cnt
  assert len(re.findall(r"^ubfx x\d+,x\d+,#30,#6$",_ct,re.M))==0
  assert len(re.findall(r"^and x6,x5,#0xffff$",_ct,re.M))==0
 assert f"Track:** `{TRACK_ID}`" in proof_txt and f"`C_ref = {C_REF}`" in proof_txt and f"`scoring_n = {SCORING_N}`" in proof_txt
 if hl.get("sensitivity"):
  _nl=f"{hl['sensitivity']['v81_no_ls64_armv80_0ls64']['claim']:.6f}"
  _zh=f"{hl['sensitivity']['v81_zero_hsc_uncond']['claim']:.6f}"
  assert _nl in proof_txt and _nl in cl0["statement"]
  assert _zh in proof_txt and _zh in cl0["statement"]
 if TRACK_ID=="bls12-381-g1-ecdlp-plain":
  assert "G1-to-GT" in proof_txt and "x = 0" in proof_txt and "FAPI-1" not in proof_txt.split("## 2.")[0]
 if TRACK_ID=="bls12-381-g1-ecdlp":
  assert "W(n)" in proof_txt and "1 <= s < r" in proof_txt and "aux_stream" in proof_txt and "FAPI-1" not in proof_txt.split("## 2.")[0]
 wc_res=None
 if SCORING_N>0 and mode!="kernels":
  wire_codec=importlib.import_module("wire_codec")
  wc_res=wire_codec.verify_production_pyecc_interop(quick=quick)
  assert wc_res.get("canonical_json_wire_codec_ok") is True
 out={
"release_name":hl["release_name"],"track_id":TRACK_ID,"mode":mode,"quick":quick,
"all_ok":True,"checks_ok":True,"claim_score":hl["claim_score"],"claim_exact":f"{CLAIM_SCORE_NUM}/{CLAIM_SCORE_DEN}","exact_ub":hl["exact_ub"],"exact_ub_rational":hl["exact_ub_rational"],
"peak_node_eib":hl["peak_node_eib"],"peak_node_tib":hl["peak_node_tib"],
"peak_node_log2_ceil6":hl["peak_node_log2_ceil6"],"memory_log2_bytes_ceil6":hl["memory_log2_bytes_ceil6"],
"preprocessing_log2_ceil6":hl["preprocessing_log2_ceil6"],"p_run_lb_floor9":hl["p_run_lb_floor9"],
"p_succ_lb_floor9":hl["p_succ_lb_floor9"],"exp_fp_lsh":hl["exp_fp_lsh"],"bucket_ovf_ub":hl["bucket_ovf_ub"],
"sched_bar_counts":{"B":_nB,"b":_nb,"total":_nB+_nb,"U":_nU},
"hygiene":hygiene,"wired_ir_fields":wired,"kernel_audit":k_res,
"elapsed_s":round(time.perf_counter()-t0,3),
}
 if mode in("default","diagnostics","sensitivity","verify"):out["sensitivity"]=hl["sensitivity"]
 if mode in("default","diagnostics","ablation","verify"):out["ablation"]=hl["ablation"]
 if mode in("diagnostics","verify"):out["breakdown_pct"]=hl["breakdown_pct"];out["zero_kc_v55_cert"]=hl["zero_kc_v55_cert"]
 if wc_res is not None:out["wire_codec"]={"ok":True,"streaming_peak_bytes_n4096":wc_res.get("streaming_peak_bytes_n4096")}
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
 main()
