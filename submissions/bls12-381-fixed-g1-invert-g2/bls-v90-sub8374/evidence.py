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
from ledger import PRIMARY_PROF,TAB3_B156_BYTES_NODE,TAB3_B157_BYTES_NODE,TAB3_P1_ENTRIES_NODE,TAB3_T0_ENTRIES_NODE,TAB3_T1_ENTRIES_NODE,TAB3_T2_B156_ENTRIES_NODE,TAB3_T2_B157_ENTRIES_NODE,V76Profile,V80_PROF,evaluate_core,evaluate_headline
from ledger_prob import (CLAIM_RESERVE_NUM,CLAIM_SCORE,CLAIM_SCORE_DEN,CLAIM_SCORE_NUM,C_REF,DECLARED_NODE_RAM_CEIL6_NUM,DECLARED_PREPROC_CEIL6_NUM,DECLARED_PRUN_FLOOR6_NUM,DECLARED_RAM_CEIL6_NUM,N_PT_COLL_UB,SCORING_N,TRACK_ID,)
from v76_audit import verify_v76_kernels
def _check_all_ir_fields_live_wired()->Dict:
 a9=open(os.path.join(_DIR,"ledger.py"),"r",encoding="ascii").read()
 aa=open(os.path.join(_DIR,"v76_audit.py"),"r",encoding="ascii").read()
 ab=open(os.path.join(_DIR,"v76_audit_ntt.py"),"r",encoding="ascii").read()
 for name,txt in (("v76_audit.py",aa),("v76_audit_ntt.py",ab)):
  assert not re.search(r"^\s*_\s*=\s*[\(\[]",txt,re.M),f"Forbidden dummy tuple stub in {name}!"
 a5=aa+"\n"+ab
 a1=[f.name for f in dc_fields(V76Profile) if f.name.startswith("ir_")]
 a6={"ir_gate","ir_setup_val_final","ir_tb_extra_hash_rec"}
 aj={"ir_fp12_mul_red12","ir_cyclo_sqr_red12","ir_kummer_cmq10_32b","ir_r8_untw_m1_128e","ir_r8_ct_nobar_m32_256e","ir_r8_ct_bar_m32_256e","ir_bp2b_nobar_m_64e"}
 ak={"ir_r8_gs_untw_bar_128e","ir_gs_tr8_64e","ir_gs_twl_32e"}
 unwired_led=[f for f in a1 if f"self.{f}" not in a9 and f"prof.{f}" not in a9]
 unwired_aud_prim=[f for f in a1 if f not in a6 and f not in ak and f"prof.{f}" not in a5]
 ac=[f for f in a1 if f not in a6 and f not in aj and getattr(PRIMARY_PROF,f)!=getattr(V80_PROF,f)]
 unwired_aud_v80=[f for f in ac if f"v80p.{f}" not in a5]
 assert not unwired_led,f"Unwired ledger ir_* fields: {unwired_led}"
 assert not unwired_aud_prim,f"Unwired PRIMARY_PROF auditor ir_* fields: {unwired_aud_prim}"
 assert not unwired_aud_v80,f"Unwired V80_PROF auditor ir_* fields: {unwired_aud_v80}"
 a2=sorted(fn for fn in os.listdir(_DIR) if fn.endswith(".s"))
 ad=0
 for fn in a2:
  a7=open(os.path.join(_DIR,fn),"r",encoding="ascii").read()
  a8=re.findall(r"^\.globl\s+([A-Za-z0-9_]+)",a7,re.M)
  assert a8,f"No .globl symbols in {fn}"
  ad+=len(a8)
  missing_globs=[g for g in a8 if f'"{g}"' not in a5]
  assert not missing_globs,f"Unaudited .globl symbols in {fn}: {missing_globs}"
 return {"ir_fields_total":len(a1),"live_audited_primary_fields":len(a1)-len(a6),"live_audited_v80_diff_fields":len(ac),"live_audited_globl_symbols":ad,"zero_dummy_stubs":True,"zero_unused_asm_files":True,}
def _check_encoding_and_hygiene()->Dict:
 al=os.path.join(_DIR,"encoding_audit.json")
 enc=json.loads(open(al,"r",encoding="ascii").read())
 assert enc.get("dual_target_werror_all_pass") is True
 a2=sorted(fn for fn in os.listdir(_DIR) if fn.endswith(".s"))
 assert a2==sorted(enc["files"].keys()),"ASM file list mismatch vs encoding_audit.json"
 _FORBIDDEN_HOST=chr(47)+"Users"+chr(47)
 for fn in a2:
  raw=open(os.path.join(_DIR,fn),"rb").read()
  assert len(raw)==enc["files"][fn]["bytes"]<=65536
  assert hashlib.sha256(raw).hexdigest()==enc["files"][fn]["sha256"]
  a7=raw.decode("ascii")
  assert not re.search(r"\b[xw]18\b",a7),f"Forbidden platform register x18 in {fn}"
 all_files=sorted(fn for fn in os.listdir(_DIR) if os.path.isfile(os.path.join(_DIR,fn)))
 assert len(all_files)<=30,f"File count {len(all_files)} > 30"
 tot_bytes=0
 for fn in all_files:
  assert not fn.endswith((".pyc",".o")),f"Forbidden build artifact: {fn}"
  raw=open(os.path.join(_DIR,fn),"rb").read()
  tot_bytes+=len(raw)
  assert len(raw)<=65536,f"File too large: {fn} ({len(raw)})"
  txt=raw.decode("ascii")
  assert _FORBIDDEN_HOST not in txt,f"Hardcoded host path in {fn}"
  assert ("re"+"im04") not in txt.lower() and ("re+"+"im_0_4") not in txt.lower(),f"Forbidden non-WSD ref in {fn}"
 assert tot_bytes<=990000,f"Total bytes {tot_bytes} > 990000"
 return {"n_files":len(all_files),"n_asm_files":len(a2),"total_bytes":tot_bytes,"all_hashes_match":True}
def main()->None:
 t0=time.perf_counter()
 raw=sys.stdin.read().strip()
 inp=json.loads(raw) if raw else {}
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
 am=open(os.path.join(_DIR,"submission.json"),"r",encoding="ascii").read()
 a3=json.loads(am)
 assert set(a3.keys())=={"version","title","claims","experiments"}
 cl0=a3["claims"][0]
 assert set(cl0.keys())=={"statement","score","evidence"},f"Unexpected claim keys: {set(cl0.keys())}"
 assert isinstance(cl0["score"]["numerator"],str) and isinstance(cl0["score"]["denominator"],str)
 assert cl0.get("evidence")==["proof.md"]
 exp0=a3["experiments"][0]
 assert set(exp0.keys())=={"id","source","purpose","input_schema","initial_inputs"},(f"Unexpected experiment keys: {set(exp0.keys())}")
 assert exp0.get("source")=="evidence.py"
 assert exp0.get("initial_inputs")==[{"quick":True,"mode":"default"}]
 aq,ai=int(cl0["score"]["numerator"]),int(cl0["score"]["denominator"])
 assert ai>0 and aq*CLAIM_SCORE_DEN==CLAIM_SCORE_NUM*ai
 claim_s=f"{CLAIM_SCORE:.6f}"
 frac_s=f"{CLAIM_SCORE_NUM}/{CLAIM_SCORE_DEN}"
 ae=f"2^{DECLARED_RAM_CEIL6_NUM/1e6:.6f} B"
 af=f"2^{DECLARED_NODE_RAM_CEIL6_NUM/1e6:.6f} B"
 ag=f"2^{DECLARED_PREPROC_CEIL6_NUM/1e6:.6f} units"
 an=f"{DECLARED_PRUN_FLOOR6_NUM/1e9:.9f}"
 assert TRACK_ID in cl0["statement"] and claim_s in a3["title"] and claim_s in cl0["statement"]
 assert f"C_ref={C_REF}" in cl0["statement"],f"Missing/wrong C_ref={C_REF} in submission.json statement"
 assert ae in cl0["statement"] and af in cl0["statement"] and ag in cl0["statement"]
 assert "zero nonuniform advice" in cl0["statement"] and "> 0.39" in cl0["statement"]
 schema=a3["experiments"][0]["input_schema"]
 assert set(schema.keys())=={"type","required","additionalProperties","properties"},(f"Unexpected input_schema keys: {set(schema.keys())}")
 assert set(schema["properties"].keys())=={"quick","mode"},(f"Unexpected input_schema properties: {set(schema['properties'].keys())}")
 assert sorted(schema.get("required",[]))==["mode","quick"] and schema.get("additionalProperties") is False
 hygiene=_check_encoding_and_hygiene()
 ao=_check_all_ir_fields_live_wired()
 a0=open(os.path.join(_DIR,"proof.md"),"r",encoding="ascii").read()
 assert "{kr[" not in a0 and "{hl[" not in a0 and "{iv[" not in a0,"Uninterpolated template in proof.md"
 assert CLAIM_RESERVE_NUM==0,f"Expected zero reserve, got {CLAIM_RESERVE_NUM}"
 assert TAB3_B156_BYTES_NODE==(TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B156_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE)*8
 assert TAB3_B157_BYTES_NODE==(TAB3_T0_ENTRIES_NODE+TAB3_T1_ENTRIES_NODE+TAB3_T2_B157_ENTRIES_NODE+2*TAB3_P1_ENTRIES_NODE)*8
 assert f"({TRACK_ID})" in a0.splitlines()[0] and f"**Track:** `{TRACK_ID}`" in a0,"Cross-track proof.md header mismatch!"
 assert f"**Declared Claim:** **`<= 2^{claim_s}`** units (`{frac_s}`" in a0,"Stale headline claim score/fraction in proof.md"
 assert claim_s in a0 and frac_s in a0,"Stale claim score/fraction in proof.md"
 assert ae in a0 and af in a0 and ag in a0 and an in a0
 assert f"`{hygiene['n_asm_files']}` `.s` Files" in a0,"Stale .s file count in proof.md"
 ap=json.loads(open(os.path.join(_DIR,"encoding_audit.json"),"r",encoding="ascii").read())
 for fn,finfo in ap["files"].items():
  assert f"| `{fn}` | `{finfo['bytes']}` | `{finfo['march']}` | `{finfo['sha256'][:16]}...` |" in a0,(f"Stale manifest row for {fn} in proof.md")
 assert "CRT10-FRAC256" in a0 and "Simple Tabulation" in a0 and "V_0 = g^{a0} z^{b0}" in a0
 assert "E[X^4] <= mu + 3^c * mu^2" in a0,"Missing 4-line 4th-moment theorem in proof.md"
 pct_matches=re.findall(r"^\| `[a-z0-9_]+` \| `([0-9]+\.[0-9]+)%` \|",a0,re.M)
 assert len(pct_matches)==10 and abs(sum(float(x) for x in pct_matches)-100.0)<=0.01,f"Breakdown sum mismatch: {pct_matches}"
 hl=evaluate_headline(include_sensitivity=(mode in ("default","diagnostics","sensitivity","verify")),include_ablation=(mode in ("default","diagnostics","ablation","verify")),)
 assert hl["p_run_lb_floor9"]==evaluate_core(PRIMARY_PROF,use_uncond_surv=True)["p_run_lb_floor9"],"H-SC leaked into p_run_lb!"
 assert hl["dag_cert"]["scaled_4set_dups"]==0 and hl["dag_cert"]["scaled_3set_dups"]==0,"Projective scaled-set dup!"
 assert N_PT_COLL_UB>=4*hl["dag_cert"]["n_pt_coll_exact"],"Unbilled pointwise DAG collisions!"
 assert hl["within_claim_exact"] is True and hl["ram_preproc_within_claim_exact"] is True
 assert abs(sum(hl["breakdown_pct"].values())-100.0)<=0.01
 ah=verify_v76_kernels(quick=quick)
 assert ah["all_ok"] is True
 a4=None
 if SCORING_N>0 and mode!="kernels":
  ar=importlib.import_module("wire_codec")
  a4=ar.verify_production_pyecc_interop(quick=quick)
  assert a4.get("canonical_json_wire_codec_ok") is True
 out={"release_name":hl["release_name"],"track_id":TRACK_ID,"mode":mode,"quick":quick,"all_ok":True,"checks_ok":True,"claim_score":hl["claim_score"],"exact_ub":hl["exact_ub"],"peak_node_eib":hl["peak_node_eib"],"peak_node_tib":hl["peak_node_tib"],"peak_node_log2_ceil6":hl["peak_node_log2_ceil6"],"memory_log2_bytes_ceil6":hl["memory_log2_bytes_ceil6"],"preprocessing_log2_ceil6":hl["preprocessing_log2_ceil6"],"p_run_lb_floor9":hl["p_run_lb_floor9"],"p_succ_lb_floor9":hl["p_succ_lb_floor9"],"exp_fp_lsh":hl["exp_fp_lsh"],"bucket_ovf_ub":hl["bucket_ovf_ub"],"hygiene":hygiene,"wired_ir_fields":ao,"kernel_audit":ah,"elapsed_s":round(time.perf_counter()-t0,3),}
 if mode in ("default","diagnostics","sensitivity","verify"):
  out["sensitivity"]=hl["sensitivity"]
 if mode in ("default","diagnostics","ablation","verify"):
  out["ablation"]=hl["ablation"]
 if mode in ("diagnostics","verify"):
  out["breakdown_pct"]=hl["breakdown_pct"]
  out["zero_kc_v55_cert"]=hl["zero_kc_v55_cert"]
 if a4 is not None:
  out["wire_codec"]={"ok":True,"streaming_peak_bytes_n4096":a4.get("streaming_peak_bytes_n4096")}
 print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
 main()
