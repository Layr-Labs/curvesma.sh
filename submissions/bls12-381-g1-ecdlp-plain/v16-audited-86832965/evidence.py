#!/usr/bin/env python3
"""Self-contained evidence harness for v15 OPT+production-tablebuild exact17-fast-addendum+emittedhybrid3-IO+own raw-supported HSC eta990 leaf10avg cyclo5118 KCM2326 conditional scaffold; NOT A SUBMISSION."""
import hashlib, json, sys, time
from fractions import Fraction
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
PKG=HERE if (HERE/"submission.json").exists() else (HERE/"files" if (HERE/"files"/"submission.json").exists() else HERE)
if str(PKG) not in sys.path: sys.path.insert(0,str(PKG))
import canon_guard, ledger, ledger_prob, audit_derivations, v10_primary, v12_primary, v15_primary
TRACK_ID="bls12-381-g1-ecdlp-plain"
VALID_MODES=("verify","default","diagnostics","kernels","sensitivity","ablation")
STATUS="V15_BEST4_PRODUCTION_TABLEBUILD_EXACT17_ADDENDUM_OPT_HSC_ETA990_EMITTEDHYBRID3_IO_LEAF10_CYCLO5118_KCM2326_CONDITIONAL_NOT_SUBMISSION"
def _fail(msg): raise AssertionError(msg)
def hygiene_snapshot():
    entries=sorted(p for p in PKG.iterdir() if p.is_file()); files=[p.name for p in entries]
    if "submission.json" not in files: _fail("submission.json missing")
    if len(files)>32: _fail(f"file count {len(files)} > 32")
    total=0; sha={}
    for p in entries:
        raw=p.read_bytes(); total+=len(raw)
        if len(raw)>65536: _fail(f"file too large: {p.name} {len(raw)}")
        if raw.startswith(b"\xef\xbb\xbf") or b"\x00" in raw: _fail(f"NUL/BOM in {p.name}")
        try: txt=raw.decode("ascii")
        except UnicodeDecodeError: _fail(f"non-ASCII in {p.name}")
        if p.name.endswith((".pyc",".o")) or "__pycache__" in str(p): _fail(f"forbidden artifact {p.name}")
        if ("/"+"Users"+"/") in txt: _fail(f"hardcoded host path in {p.name}")
        sha[p.name]=hashlib.sha256(raw).hexdigest()
    if total>1048576: _fail(f"total bytes {total} > hard 1048576")
    return {"n_files":len(files),"total_bytes":total,"sha256":sha,"files":files,"max_file_bytes":max(len(p.read_bytes()) for p in entries)}
def check_inventory(hyg):
    names=set(hyg["files"]); listed=[ln.strip() for ln in (PKG/"files.txt").read_text(encoding="ascii").splitlines() if ln.strip()]
    if len(listed)!=len(set(listed)): _fail("duplicate line in files.txt")
    if names-{"files.txt"}!=set(listed): _fail("files.txt mismatch")
    enc=json.loads((PKG/"encoding_audit.json").read_text(encoding="ascii"))
    want=sorted(names-{"encoding_audit.json","submission.json"})
    ef={k:v for k,v in enc["files"].items() if k!="submission.json"}
    if sorted(ef.keys())!=want: _fail("encoding_audit file list mismatch")
    for fn,info in ef.items():
        if info["bytes"]!=(PKG/fn).stat().st_size or info["sha256"]!=hyg["sha256"][fn] or info.get("encoding")!="ascii": _fail(f"encoding_audit hash mismatch {fn}")
    return {"files_txt_entries":len(listed),"encoding_audit_entries":len(ef),"hashes_match":True}
def check_submission(hyg,claim_c6,claim_num,claim_den,exact_ub):
    sub=json.loads((PKG/"submission.json").read_text(encoding="ascii"))
    if set(sub.keys())!={"version","title","claims","experiments"} or sub["version"]!=1: _fail("submission top/version")
    cl=sub["claims"][0]
    if set(cl.keys())!={"statement","score","evidence"}: _fail("claim keys")
    num,den=cl["score"]["numerator"],cl["score"]["denominator"]
    if not (isinstance(num,str) and isinstance(den,str)): _fail("score strings")
    if int(num)!=claim_num or int(den)!=claim_den or int(num)*1000000!=claim_c6*int(den): _fail("claim fraction mismatch")
    ev=cl["evidence"]
    if not isinstance(ev,list) or not ev or len(ev)>32 or len(ev)!=len(set(ev)): _fail("bad evidence list")
    for e in ev:
        if e=="submission.json" or e not in hyg["files"]: _fail(f"bad evidence {e}")
    for req in ("proof.md","proof_algo.md","proof_ledger.md","audit_derivations.py","kernel_audit.json","data_core.json","data_survival.json","kernels.json","ledger.py","ledger_prob.py","evidence.py","verify_package.py","v15_primary.py","asm_bundle_06.json","asm_bundle_07.json"):
        if req not in ev: _fail(f"evidence missing {req}")
    st=cl["statement"]; title=sub["title"]; cs=f"{claim_c6/1e6:.6f}"; low=st.lower()
    if TRACK_ID not in st or "C_ref=2000" not in st: _fail("statement track/cref")
    if cs not in title or cs not in st: _fail("claim score missing title/statement")
    if "v15 best4 production-tablebuild exact17 addendum opt hsc-eta990 emittedhybrid3 io leaf10 cyclo5118 kcm2326" not in low or "not a submission" not in low: _fail("status marker")
    if exact_ub not in st: _fail("statement missing exact_ub")
    for stale in ("placeholder","no ntt kernel bundled","pending incoming","87.098362","1.367744","87.128987","87.113221","87113221","86831013/1000000"):
        if stale in low: _fail(f"stale token {stale}")
    for bad in ("reports/cr-","8cc25940","pass-with-defects","submission-ready: yes"):
        if bad in low: _fail(f"external/stale token {bad}")
    ex=sub["experiments"][0]
    if set(ex.keys())!={"id","source","purpose","input_schema","initial_inputs"} or ex["source"]!="evidence.py": _fail("experiment schema")
    sch=ex["input_schema"]
    if (set(sch.keys())!={"type","required","additionalProperties","properties"} or sch.get("additionalProperties") is not False
        or sorted(sch.get("required",[]))!=["mode","quick"] or set(sch["properties"].keys())!={"quick","mode"}
        or set(sch["properties"]["mode"]["enum"])!=set(VALID_MODES) or sch["properties"]["quick"]["type"]!="boolean"
        or sch["properties"]["mode"]["type"]!="string" or ex["initial_inputs"]!=[{"quick":True,"mode":"default"}]): _fail("input schema")
    return sub,claim_c6
def check_guard():
    checks=canon_guard.self_test(); bad=[n for n,ok in checks if not ok]
    if bad: _fail(f"guard failures {bad}")
    return {"checks":len(checks),"all_pass":True,"costs":{"leaf_24":canon_guard.guard_cost_accepted(24),"cyclo_kcm_12":canon_guard.guard_cost_accepted(12)}}
def check_proof(claim_c6,exact_ub):
    txt=(PKG/"proof.md").read_text(encoding="ascii"); pa=(PKG/"proof_algo.md").read_text(encoding="ascii"); pl=(PKG/"proof_ledger.md").read_text(encoding="ascii")
    cs=f"{claim_c6/1e6:.6f}"
    need=[TRACK_ID,"C_ref=2000",cs,exact_ub,"V15","not a submission","proof_algo.md","proof_ledger.md","audit_derivations.py","kernel_audit.json","86832965","DO-NOT-CITE","emittedhybrid3","eval11_leaf10.S","cyclo5118","KCM2326","poststruct","prod_shave","V8/V9/V10/V11/V12/V13/V14","H-SC","x18","no external","31602.571428571457","22437576714939277/985162418487269","990/1000","985/1000","12856","D8","D9","D10","D11"]
    missing=[x for x in need if x not in txt]
    if missing: _fail(f"proof.md missing {missing}")
    for fn in ("proof.md","proof_algo.md","proof_ledger.md"):
        raw=(PKG/fn).read_bytes()
        if len(raw)>65536: _fail(f"{fn} >64KiB")
        t=raw.decode("ascii")
        for bad in ("FINAL CLEAN-ROOM CANDIDATE","SUBMISSION-READY: YES","PASS-with-defects","8cc25940","reports/cr-","agents/cr-"):
            if bad in t: _fail(f"{fn} stale/external {bad}")
    for tok in ("H-SC","eta=990/1000","Dawson","p_run","KCM","V15","success","Pre-run randomized acceptance gate"):
        if tok.lower() not in pa.lower(): _fail(f"proof_algo missing {tok}")
    for tok in ("cost","Tab3","64-byte","twiddle","preproc","memory","emulated","KCM","profile","425/8","35/2","parametric","V15","22437576714939277/985162418487269","317/16"):
        if tok.lower() not in pl.lower(): _fail(f"proof_ledger missing {tok}")
    ka=json.loads((PKG/"kernel_audit.json").read_text(encoding="ascii")); ks=ka.get("rates_and_steps",{})
    if ka.get("status")!=STATUS: _fail("kernel_audit status")
    if (ks.get("claim_c6")!=claim_c6 or ks.get("total_ir")!=275649401315794338166601409334
        or sum(ks.get("buckets_postgate_components",{}).values())!=275649401315794338166601409334
        or ks.get("historical_v14_primary",{}).get("claim_c6")!=86831013
        or ks.get("historical_v11_primary",{}).get("claim_c6")!=87083544
        or ka.get("static_counts",{}).get("kcm",{}).get("static_insns_main")!=2326
        or ka.get("static_counts",{}).get("leaf10",{}).get("static_insns")!=13012): _fail("kernel_audit v15 fields")
    if "no_external_audit_evidence" not in ka.get("disclosures",[]): _fail("kernel_audit disclosure")
    if ka.get("ntt_artifacts",{}).get("primary_claim_c6")!=claim_c6: _fail("D8 ntt_artifacts")
    if (ka.get("preproc_and_memory",{}).get("emitted_table_preproc_bound",{}).get("preproc_pair_ir")!="22437576714939277/985162418487269"): _fail("D8 tablebuild")
    return {"proof_bytes":len(txt.encode("ascii")),"proof_algo_bytes":len(pa.encode("ascii")),"proof_ledger_bytes":len(pl.encode("ascii"))}
def check_ledger(suite,claim_c6,row,avg):
    if not all(suite["integrity"].values()): _fail("ledger integrity")
    if row["claim_c6"]!=claim_c6 or claim_c6!=86832965: _fail("v15 claim mismatch")
    if row["total_ir"]!=275649401315794338166601409334: _fail("v15 total mismatch")
    if not str(row["exact_ub"]).startswith("86.8329649351078368"): _fail("v15 UB mismatch")
    if (row["leaf_ir"],row["cyclo_ir"],row["kcm_ir"])!=(Fraction(1152337,100),5118,2326): _fail("v15 rates mismatch")
    if row["table_rate_exact"]!="22437576714939277/985162418487269" or row["table_pairs_total"]!=39406496739490760 or row["tablebuild_production_total_ir"]!=897503068597571080: _fail("v15 tablebuild rate mismatch")
    if row["eta"]!="990/1000": _fail("v15 eta")
    if sum(int(v) for v in row["components"].values())!=row["total_ir"] or "sum(components)==total_ir" not in row.get("component_formula",""): _fail("components/formula")
    if not row["certify_claim_c6"] or row["certify_claim_c6_minus_1"] or not row["K_minimal"]: _fail("certificate/probability")
    if (int(ledger_prob.frac(row["p_run"])*10**9)/1e9!=0.999551873 or int(ledger_prob.frac(row["p_gate"])*10**9)/1e9!=0.390174848
        or int(ledger_prob.frac(row["p_succ"])*10**9)/1e9!=0.390000001): _fail("p floors")
    if row["K_gate"]!=132769620966804613167819284509279634400: _fail("K_gate")
    if avg["claim_c6"]!=86832965 or avg["total_ir"]!=275649401315794338166601409334: _fail("avg row")
    sr=v15_primary.sensitivity_rows()
    if not (sr["v15_leaf10avg_eta985"]["claim_c6"]==86835419 and sr["v15_leaf10avg_eta994_historical"]["claim_c6"]==86831013 and sr["v15_threshold_leaf_12856"]["claim_c6"]==86852669 and sr["v15_leaf14486_fails"]["claim_c6"]==86876409): _fail("v15 sensitivity")
    v11=v10_primary.primary_row()
    if v11["claim_c6"]!=87083544 or v11["total_ir"]!=327935746356661026783083206759: _fail("v11 reference")
    mem=row["memory"]
    if not (mem["fits_node_cap_2p64"] and mem["fits_global_cap_2p100"] and round(mem["peak_node_log2_ceil6"]*1e6)==63514518 and round(mem["peak_global_log2_ceil6"]*1e6)==95514518): _fail("memory")
    if not (row["preproc"]["bsgs_step"]>0 and row["preproc"]["preproc_run_log2_over_2000"]>78.6 and row["preproc"]["preproc_total_log2_over_2000"]>79.2): _fail("preproc")
    return suite
def check_payload(hyg):
    km=json.loads((PKG/"kernels.json").read_text(encoding="ascii"))
    if km["status"]!=STATUS: _fail("kernels status")
    if "v15 best4" not in km["payload_status"].lower() or "not a final submission" not in km["payload_status"].lower(): _fail("payload status")
    km_txt=json.dumps(km)
    for bad in ("FINAL CLEAN-ROOM CANDIDATE","SUBMISSION-READY: YES","PASS-with-defects","8cc25940","reports/cr-","agents/cr-"):
        if bad in km_txt: _fail(f"kernels stale/external {bad}")
    C=json.loads((PKG/"data_core.json").read_text(encoding="ascii"))
    if C["candidate_rates"]["candidate_max"]!={"leaf":"1152337/100","leaf10_max":11659,"cyclo":5118,"kcm":2326}: _fail("data_core candidate_max")
    if C["candidate_rates"]["historical_v8_candidate_max"]!={"leaf":14486,"cyclo":7178,"kcm":2358}: _fail("historical pins")
    if km["candidate_ledger_primary"]["claim_c6"]!=86832965 or km["candidate_ledger_primary"]["total_ir"]!=275649401315794338166601409334 or km["candidate_ledger_primary"]["leaf6_avg"]!="1175337/100": _fail("primary metadata")
    if km["candidate_ledger_v11_reference"]["claim_c6"]!=87083544: _fail("v11 ref metadata")
    if km["candidate_ledger_v14_reference"]["claim_c6"]!=86831013 or "HISTORICAL" not in km["candidate_ledger_v14_reference"]["status"]: _fail("v14 historical metadata")
    ev=km["emittedhybrid2_evidence"]
    if ev["cases"]["N768"]["parity_pass"]!=10 or ev["cases"]["N3072"]["parity_pass"]!=10 or ev["cases"]["N4096"]["parity_pass"]!=10: _fail("emitted cases")
    if ev["rate_model"]["preproc_ir_per_pair"]!=8: _fail("preproc8 label")
    le=km["leaf10_evidence"]
    if le["dynamic_ir_max"]!=11659 or le["static_insns"]!=13012 or le["dynamic_ir_avg"]!="11523.37" or le.get("main_vectors")!=388 or le.get("extra_vectors")!=212 or le.get("total_vectors")!=600: _fail("leaf10 evidence")
    if km["poststruct_prodshave_evidence"]["poststruct"]["static_dynamic_ir"]!=2335 or km["poststruct_prodshave_evidence"]["prod_shave"]["dynamic_ir_avg"]!=6849.44: _fail("poststruct/prodshave")
    if km["profile23_buckets_evidence"]["opt_row"]["claim_c6"]!=86832965 or km["r8overhead_evidence"]["measured"]["R6_max"]!="238573/96" or km["r8overhead_evidence"]["measured"]["hy_o_sha256"]!="7bc8e5432b26dadd5b53b1ea906e08a196ac12b36844e62ced264530def2cfc3": _fail("addendum/buckets evidence")
    tbm=km["tablebuild_evidence"]["measured"]
    if tbm["production_inventory_ready"] is not True or tbm["production_build_emitted"] is not True or tbm["primary_table_rate"]!="22437576714939277/985162418487269" or tbm["primary_table_bound_ir"]!=897503068597571080 or "DO-NOT-CITE" not in tbm["historical_h2"]["status"]: _fail("tablebuild evidence")
    if km["tablebuild_prod_evidence"]["tbF_S_sha256"]!="f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889": _fail("tablebuild prod evidence")
    if km["hsc_compact_evidence"]["trials_total"]!=37500 or km["hsc_compact_evidence"]["primary_eta"]!="990/1000": _fail("hsc evidence")
    if any(b in km_txt for b in ("0fc3"+"a781","a237"+"804a","63d9"+"8cbe","54ce"+"12a8","659c"+"5de8","2f1d"+"f763","31a4"+"ad4b")): _fail("defective EXTR hash pinned")
    if km["profile23_buckets_evidence"].get("derive_buckets_standalone_runnable") is not False or "absent inputs" not in km["profile23_buckets_evidence"].get("derive_buckets_inputs_note",""): _fail("D11 derive_buckets")
    prof=C["profile_derivations"]
    if prof["v14_direct_emitted_profile"]["stage_model"]["R_stage"]!="555958316053374617/17592186044416" or prof["v14_direct_emitted_profile"]["non_ntt_buckets"]["table_sharing"]["pair_ir_primary"]!="22437576714939277/985162418487269" or prof["v14_direct_emitted_profile"]["non_ntt_buckets"]["table_sharing"]["production_build_emitted"] is not True: _fail("v15 profile/table")
    if prof["hsc_support"]["primary_eta"]!="990/1000" or prof["hsc_support"]["sensitivity_eta"]!="985/1000": _fail("hsc primary eta")
    dnc=km["dnc_corrected_rows"]
    if dnc["v13_combined_unaudited"]["primary_claim_c6"]!=86847787 or "DO-NOT-CITE" not in dnc["v13_combined_unaudited"]["status"] or km["candidate_ledger_primary"]["claim_c6"]==86847787: _fail("86847787 DNC label")
    if dnc["gapclose"]["corrected_boundary_x10_claim_c6"]!=86865716 or "DO-NOT-CITE" not in dnc["gapclose"]["status"]: _fail("gapclose DNC")
    if dnc["layoutopt"]["corrected_conservative_claim_c6"]!=86861937: _fail("layoutopt DNC")
    if dnc["layoutsafe"]["corrected_claim_c6"]!=86879332: _fail("layoutsafe DNC")
    if dnc["r4x4_spurious"]["claim_c6"]!=86549771: _fail("r4x4 DNC")
    if "DO-NOT-CITE" not in dnc["fused_rows"]["status"]: _fail("fused DNC")
    if dnc["trustedledger"]["report_primary_claim_c6"]!=87606532: _fail("trustedledger ref")
    return {"payload_status":km["payload_status"],"emitted_cases_total":30,"leaf10_avg":"11523.37","leaf10_split":"388/212/600","poststruct_ir":2335,"profile23_buckets_opt_claim":86832965,"tablebuild_primary_rate":"22437576714939277/985162418487269","hsc_primary_eta":"990/1000"}
def main():
    t0=time.perf_counter()
    raw=sys.stdin.read().strip(); inp=json.loads(raw) if raw else {}
    if not isinstance(inp,dict): _fail("stdin JSON must be object")
    extra=set(inp.keys())-{"quick","mode"}
    if extra: _fail(f"unexpected keys {sorted(extra)}")
    if "quick" in inp and not isinstance(inp["quick"],bool): _fail("quick must be boolean")
    quick=inp.get("quick",True); mode=inp.get("mode","default")
    if mode not in VALID_MODES: _fail(f"unknown mode {mode!r}")
    hyg=hygiene_snapshot(); inv=check_inventory(hyg); guard=check_guard()
    led=ledger.CleanLedger(); suite=led.suite(); row=v15_primary.primary_row(); avg=v15_primary.avg_row()
    claim_c6=row["claim_c6"]; fr=Fraction(claim_c6,1000000)
    sub,_=check_submission(hyg,claim_c6,fr.numerator,fr.denominator,row["exact_ub"])
    suite=check_ledger(suite,claim_c6,row,avg)
    km=check_payload(hyg); proof=check_proof(claim_c6,row["exact_ub"])
    audit=audit_derivations.run_checks()
    if not audit.get("all_ok"):
        bad=[k for k,v in audit.get("checks",{}).items() if not v]; _fail(f"audit_derivations failed: {bad}")
    out={"release_name":"cleanroom-pkg-v15-opt-prodtablebuild-exact17fastaddendum-hsc990-emittedhybrid3io-leaf10-cyclo5118-kcm2326-"+str(claim_c6),"track_id":TRACK_ID,"mode":mode,"quick":quick,"all_ok":True,"checks_ok":True,
         "status":"V15 BEST4 PRODUCTION-TABLEBUILD EXACT17-ADDENDUM OPT HSC-ETA990 EMITTEDHYBRID3-IO LEAF10 AVG CYCLO5118 KCM2326 SCAFFOLD (NOT A SUBMISSION; CONDITIONAL/MODEL-RELATIVE AND DNC TOP)",
         "claim_score":claim_c6/1e6,"claim_c6":claim_c6,"exact_ub":row["exact_ub"],
         "candidate_rates_primary_raw":{"leaf10_avg":"1152337/100","leaf10_max_sensitivity":11659,"cyclo":5118,"kcm":2326},
         "api_root_guard_ir":row["extra_root_ir"],
         "hygiene":{"n_files":hyg["n_files"],"total_bytes":hyg["total_bytes"],"max_file_bytes":hyg["max_file_bytes"],"headroom_bytes":1048576-hyg["total_bytes"]},
         "inventory":inv,"guard":guard,"kernels":km,"proof":proof,
         "audit_derivations":{"all_ok":audit["all_ok"],"checks":audit["checks"],"summary":audit["summary"]},
         "ledger_integrity":suite["integrity"],
         "probability":{"p_run_floor9":int(ledger_prob.frac(row["p_run"])*10**9)/1e9,"p_gate_floor9":int(ledger_prob.frac(row["p_gate"])*10**9)/1e9,
                        "p_succ_floor9":int(ledger_prob.frac(row["p_succ"])*10**9)/1e9,"K_gate_hex":hex(row["K_gate"]),"K_minimal":row["K_minimal"]},
         "memory":row["memory"],"preproc":row["preproc"],
         "labels":{"primary":"CONDITIONAL/model-relative AND DNC for top/submission acceptance","top_public":"UNVERIFIED","no_submission":True},
         "references":{"v11_claim_c6":87083544,"v12_claim_c6":86879558,"v13_base640_claim_c6":86842721,"v14_primary_claim_c6":86831013,"v15_eta985_claim_c6":86835419,"v15_eta994_hist_claim_c6":86831013,"leaf10max_claim_c6":86834983,"top_reference_claim_c6":86852669,"delta_claim_vs_top":claim_c6-86852669}}
    if mode in ("default","diagnostics","sensitivity","verify"):
        out["sensitivity"]=v15_primary.sensitivity_rows()
    if mode in ("default","diagnostics","ablation","verify"):
        out["ablation"]={"v11_reference_claim":87083544,"v12_reference_claim":86879558,"v13_base640_claim":86842721,"v14_historical_claim":86831013,"v15_primary_claim":claim_c6,"leaf10max_claim":86834983,
                         "delta_c6_vs_top":claim_c6-86852669,"status":"DNC for top/submission: production tablebuild closed, but shared table + OPT semantic premises + prologue/route pins + aux_stream=0 + H-SC990 empirical remain CONDITIONAL"}
    if mode in ("diagnostics","verify"):
        out["breakdown_pct"]={k:round(100.0*int(v)/row["total_ir"],4) for k,v in row["components"].items()}
        out["buckets"]=row["buckets"]
    out["elapsed_s"]=round(time.perf_counter()-t0,4)
    print(json.dumps(out,indent=2,sort_keys=True,default=str))
if __name__=="__main__": main()
