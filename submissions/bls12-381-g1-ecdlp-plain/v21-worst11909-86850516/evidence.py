#!/usr/bin/env python3
"""Self-contained evidence harness for V19 frozen submission-candidate package
(PRIMARY = leafbound PROVEN worst<=11909 row, reversible worst-case proven;
cold-ungated BASE + tablebuildfast2 + nttstage2 + leaftop + avg/main388/max600
sensitivities + raw-supported HSC eta990/985). Six modes; deterministic JSON
except elapsed_s; rejects bogus inputs by rc!=0."""
import hashlib, json, sys, time
from fractions import Fraction
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
PKG=HERE if (HERE/"submission.json").exists() else (HERE/"files" if (HERE/"files"/"submission.json").exists() else HERE)
if str(PKG) not in sys.path: sys.path.insert(0,str(PKG))
import canon_guard, ledger, ledger_prob, audit_derivations, v10_primary, v12_primary, v15_primary, verify_package
TRACK_ID="bls12-381-g1-ecdlp-plain"
VALID_MODES=("verify","default","diagnostics","kernels","sensitivity","ablation")
STATUS="V19_SUBMISSION_CANDIDATE_FROZEN_GATING_CORRECTED_BASE_PER_NODE_ACTUALGEOM_TABLEBUILDFAST2_NTTSTAGE2_LEAFTOP_LEAFBOUND_WORST11909_PRIMARY_HSC990_ETA_CONDITIONAL"
def _fail(msg): raise AssertionError(msg)
def hygiene():
    entries=sorted(p for p in PKG.iterdir() if p.is_file()); files=[p.name for p in entries]
    if "submission.json" not in files: _fail("submission.json missing")
    if len(files)>32: _fail(f"file count {len(files)} > 32")
    total=0; sha={}
    for p in entries:
        raw=p.read_bytes(); total+=len(raw)
        if len(raw)>65536: _fail(f"file too large {p.name} {len(raw)}")
        if raw.startswith(b"\xef\xbb\xbf") or b"\x00" in raw: _fail(f"NUL/BOM {p.name}")
        try: raw.decode("ascii")
        except UnicodeDecodeError: _fail(f"non-ASCII {p.name}")
        if p.name.endswith((".pyc",".o")) or "__pycache__" in str(p): _fail(f"forbidden artifact {p.name}")
        if ("/"+"Users"+"/") in raw.decode("ascii"): _fail(f"host path {p.name}")
        sha[p.name]=hashlib.sha256(raw).hexdigest()
    if total>1048576: _fail(f"total bytes {total}>1048576")
    return {"n_files":len(files),"total_bytes":total,"files":files,"sha256":sha,"max_file_bytes":max(len(p.read_bytes()) for p in entries)}
def check_inventory(hyg):
    names=set(hyg["files"]); listed=[x.strip() for x in (PKG/"files.txt").read_text(encoding="ascii").splitlines() if x.strip()]
    if len(listed)!=len(set(listed)) or names-{"files.txt"}!=set(listed): _fail("files.txt mismatch")
    enc=json.loads((PKG/"encoding_audit.json").read_text(encoding="ascii"))
    want=sorted(names-{"encoding_audit.json","submission.json"})
    ef={k:v for k,v in enc["files"].items() if k!="submission.json"}
    if sorted(ef.keys())!=want: _fail("encoding_audit list mismatch")
    for fn,info in ef.items():
        if info["bytes"]!=(PKG/fn).stat().st_size or info["sha256"]!=hyg["sha256"][fn] or info.get("encoding")!="ascii": _fail(f"encoding hash mismatch {fn}")
    return {"files_txt_entries":len(listed),"encoding_audit_entries":len(ef),"hashes_match":True}
def check_submission(hyg,claim_c6,cn,cd,ub):
    sub=json.loads((PKG/"submission.json").read_text(encoding="ascii"))
    errs=verify_package.validate_submission_doc(sub,hyg["files"],claim_c6,cn,cd,ub)
    if errs: _fail(f"submission invalid {errs}")
    return sub
def check_core():
    C=json.loads((PKG/"data_core.json").read_text(encoding="ascii")); K=json.loads((PKG/"kernel_audit.json").read_text(encoding="ascii")); KM=json.loads((PKG/"kernels.json").read_text(encoding="ascii"))
    pr=v15_primary.primary_row(); avg=v15_primary.avg_row(); worst=v15_primary.worst_row(); sr=v15_primary.sensitivity_rows()
    if not (pr["claim_c6"]==86850516 and pr["total_ir"]==279023146529925498801729658024 and pr["leaf_ir"]==11909 and pr["margin_ir_to_top_ceiling"]==416850580787025629931951297 and pr["delta_claim_c6_vs_top"]==-2153 and pr["required_total_cut_ir"]==0 and pr["certify_claim_c6"] and not pr["certify_claim_c6_minus_1"] and sum(int(v) for v in pr["components"].values())==pr["total_ir"]): _fail("primary")
    if not (worst["claim_c6"]==86850516 and worst["total_ir"]==279023146529925498801729658024 and worst["margin_ir_to_top_ceiling"]==416850580787025629931951297 and worst["required_total_cut_ir"]==0 and worst["certify_claim_c6"] and not worst["certify_claim_c6_minus_1"] and sum(int(v) for v in worst["components"].values())==worst["total_ir"] and pr["claim_c6"]==worst["claim_c6"] and pr["total_ir"]==worst["total_ir"]): _fail("worst")
    if not (pr["table_rate_exact"]=="33716681138847479/1970324836974538" and pr["tablebuild_production_total_ir"]==674333622776949580 and pr["stage_rate_256e"]=="547902770291322035/17592186044416" and pr["fwd_ir"]=="30202201795014227632796467200" and pr["inv_ir"]=="36379305078848074228684554240"): _fail("rates")
    if not (avg["claim_c6"]==86843337 and avg["total_ir"]==277638156070384097628661023813 and v15_primary.avg_row()["exact_ub"]=="86.84333631953633411029535069424181589331653729781109321299469004353725893558419857151741941619743474379429704408690319139083113868013086199075318594254783418581388881601865061674640298346766960625322291" and avg["margin_ir_to_top_ceiling"]==1801841040328426803000585508 and avg["delta_claim_c6_vs_top"]==-9332 and avg["leaf_ir"]==Fraction(1142376,100) and avg["required_total_cut_ir"]==0 and avg["certify_claim_c6"] and not avg["certify_claim_c6_minus_1"]): _fail("avg")
    if not (sr["v19_combined_proven_worst11909_primary"]["claim_c6"]==86850516 and sr["v19_combined_avg_reconciled_sensitivity"]["claim_c6"]==86843337 and sr["v19_combined_main388max11550_sensitivity"]["claim_c6"]==86845208 and sr["v19_combined_max600_11552_sensitivity"]["claim_c6"]==86845238 and sr["v19_naive_hull12077_reconciled"]["claim_c6"]==86852993 and sr["v19_old_hull12436_reconciled"]["claim_c6"]==86858272 and sr["v19_threshold_leaf_1205504"]["claim_c6"]==86852669 and sr["v19_threshold_plus1_leaf_1205505"]["claim_c6"]==86852670): _fail("rows")
    if not (C["status"]==K["status"]==KM["status"]==STATUS and not audit_derivations.metadata_errors(C,K,KM,pr)): _fail("metadata")
    proof=(PKG/"proof.md").read_text(encoding="ascii")
    if not all(t in proof for t in ("V19","86.850516",pr["exact_ub"],"86.843337",v15_primary.avg_row()["exact_ub"],"12055.04","86850516","86843337","11909","reversible worst-case proven","leafbound","tablebuildfast2","nttstage2","leaftop","H-SC")): _fail("proof tokens")
    if any(b in proof for b in ("reports/cr-","agents/cr-","NOT A SUBMISSION","not a submission")): _fail("proof stale/external")
    if not all(ok for _,ok in canon_guard.self_test()): _fail("guard")
    led=ledger.CleanLedger()
    if not all(led.suite()["integrity"].values()): _fail("ledger integrity")
    audit=audit_derivations.run_checks()
    if not (audit.get("all_ok") is True and audit["checks"]["hsc_compact_raw_support"] and audit["checks"]["tablebuild_prod_evidence"] and audit["checks"]["tablebuild_prod_arithmetic"] and audit["checks"]["primary_exact"] and audit["checks"]["avg_sensitivity_exact"] and audit["checks"]["worst11909_exact"] and audit["checks"]["leafbound_embedded_proof"] and audit["checks"]["metadata_consistency"]): _fail("audit")
    return C,K,KM,pr,sr,audit
def main():
    t0=time.perf_counter(); raw=sys.stdin.read().strip()
    try: inp=json.loads(raw) if raw else {}
    except Exception: _fail("invalid JSON")
    if not isinstance(inp,dict): _fail("stdin JSON must be object")
    extra=set(inp.keys())-{"quick","mode"}
    if extra: _fail(f"unexpected keys {sorted(extra)}")
    if "quick" in inp and not isinstance(inp["quick"],bool): _fail("quick must be boolean")
    quick=inp.get("quick",True); mode=inp.get("mode","default")
    if mode not in VALID_MODES: _fail(f"unknown mode {mode!r}")
    hyg=hygiene(); inv=check_inventory(hyg)
    C,K,KM,pr,sr,audit=check_core()
    claim=pr["claim_c6"]
    sub=check_submission(hyg,claim,claim,1000000,pr["exact_ub"])
    res={"all_ok":True,"checks_ok":True,"mode":mode,"quick":quick,"track_id":TRACK_ID,
         "status":STATUS,"claim_c6":claim,"claim_fraction":f"{claim}/1000000",
         "total_ir":pr["total_ir"],"exact_ub":pr["exact_ub"],"primary_is_leafbound_worst11909":True,
         "rows":{"primary":86850516,"primary_total_ir":279023146529925498801729658024,"primary_exact_ub":pr["exact_ub"],"primary_margin_ir":416850580787025629931951297,"primary_required_cut_ir":0,"avg_sensitivity":86843337,"avg_sensitivity_total_ir":277638156070384097628661023813,"avg_sensitivity_exact_ub":v15_primary.avg_row()["exact_ub"],"main388max11550":86845208,"max600_11552":86845238,"proven_worst11909":86850516,"proven_worst_total_ir":279023146529925498801729658024,"proven_worst_margin_ir":416850580787025629931951297,"proven_worst_required_cut_ir":0,"naive_hull12077":86852993,"old_hull12436":86858272,"threshold_leaf":"12055.04"},
         "tables":{"table_rate_exact":pr["table_rate_exact"],"table_total_ir":pr["tablebuild_production_total_ir"],"stage_rate_256e":pr["stage_rate_256e"],"fwd_ir":pr["fwd_ir"],"inv_ir":pr["inv_ir"]},
         "package":{"files":hyg["n_files"],"total_bytes":hyg["total_bytes"],"max_file_bytes":hyg["max_file_bytes"]},
         "inventory":inv,"audit":{"all_ok":audit["all_ok"],"checks":len(audit["checks"]),"summary":audit["summary"],"hsc":audit["hsc_summary"]},
         "limits":"PROVEN outside Lean at emulated/tested/static scope (primary = reversible worst-case proven leafbound worst11909; audited PASS); production P_len/per-node-table/geometry/H-SC empirical CONDITIONAL/model-relative; top/public/BLS/security UNVERIFIED; submission candidate (frozen); no submission performed"}
    if mode=="kernels":
        res["kernels"]={"leaf":{"asm":"eval11_leaftop.S","avg":"11423.76","max388":11550,"max600":11552,"proven_worst":11909,"naive_hull":12077,"old_hull":12436,"static_insns":12461,"sha256":KM["leaf10_evidence"]["sha256"]},"leafbound":KM["leafbound_evidence"],"ntt":{"hy_S_sha256":K["r8overhead_evidence"]["measured"]["hy_S_sha256"],"hy_o_sha256":K["r8overhead_evidence"]["measured"]["hy_o_sha256"],"R6_max":"76285/32","R8_max":"118287/64"},"tablebuild":{"tbF.S_sha256":KM["tablebuild_prod_evidence"]["tbF_S_sha256"],"tbF.o_sha256":KM["tablebuild_prod_evidence"]["tbF_o_sha256"],"rate":KM["tablebuild_prod_evidence"]["ir_per_pair_exact"]},"scan":KM["scan_summary"]["combined_scan"]}
    elif mode=="sensitivity":
        res["sensitivity"]={k:v for k,v in sr.items()}
    elif mode=="diagnostics":
        res["diagnostics"]={"ledger_rows":len(ledger.CleanLedger().suite()),"audit_checks":audit["checks"],"hygiene_files":hyg["files"],"component_reconcile":pr["component_rounding_reconcile_ir"]}
    elif mode=="ablation":
        res["ablation"]={"v10_reference":v10_primary.primary_row()["claim_c6"],"v12_reference":v12_primary.primary_row()["claim_c6"],"opt_refuted":True,"base_self_contained_buckets":True,"tablebuildfast2_vs_fast":-0.11550632911390185,"nttstage2_vs_old_cut_pct":1.44895,"leaftop_vs_leaf10_avg_delta":-99.61,"leafbound_worst_ir":11909,"leafbound_removes_from_naive_hull_ir":168,"leafbound_vs_old_hull_claim_delta":-7756}
    elif mode=="verify":
        res["verify_summary"]={"submission_claims":len(sub["claims"]),"evidence_items":len(sub["claims"][0]["evidence"]),"checks":{"safe":True}}
    res["elapsed_s"]=round(time.perf_counter()-t0,3)
    print(json.dumps(res,sort_keys=True))
if __name__=="__main__": main()
