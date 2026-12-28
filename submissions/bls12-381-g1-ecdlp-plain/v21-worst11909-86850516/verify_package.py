#!/usr/bin/env python3
"""Standalone verification for V19 frozen submission-candidate package:
PRIMARY = PROVEN leafbound worst<=11909 row (reversible worst-case proven;
audited PASS) + cold-ungated BASE + tablebuildfast2 corrected-EXTR + nttstage2
exact17 + leaftop + avg/main388/max600 retained as sensitivities + HSC eta990/985.
Submission candidate (frozen); no submission performed; CONDITIONAL/model-relative;
top/public/BLS/security UNVERIFIED."""
import base64, hashlib, json, lzma, math, re, subprocess, sys
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
PKG=HERE if (HERE/"submission.json").exists() else (HERE/"files" if (HERE/"files"/"submission.json").exists() else HERE)
if str(PKG) not in sys.path: sys.path.insert(0,str(PKG))
_PINH={'submission.json': '87d108b540078b4f00e3e6e61a70ade4cc469949b45e84b85a1a505f3fdedded', 'proof.md': '5f01584690e6ca5ecfb9a327240ab9a7b667576c7cbb5cc5e342bbe840f3446c', 'proof_algo.md': '637cb4f26b69b1c132c6d5ac6f1ffe1a4275eab129bec5fc68815851ed5984f7', 'proof_ledger.md': 'e05e38d93558a227289ea1ff7051693bda2989354b0ca7d167e5a8725dd085e4', 'kernel_audit.json': 'bb9956e9d363bfdedad9e7faac1da143589faae6095f174ff6e0e2ad27bd45e1', 'kernels.json': '1458d7f09ad41d3570b2fb9af431c3920f6924c1bd6d15763d3eae8e048a189a', 'data_core.json': '30f83e91f66f9a3e53d76518ae69bdb8236ecaf15acfe875450c8975953c6781', 'data_survival.json': '2e6b96fb875f9b0a09a7608be2a1d831fe4954c66d9d02cfef0301be899235aa', 'v15_primary.py': '6982bda934fe78ed9cb805e0520ca2270d62c668415a1ca2f5019d352091fb27', 'ledger.py': '3aac7883ad72028345d6ab6244d966b6d7ddb10782be1ff2fa4be6b4f393096a', 'ledger_prob.py': '0d5db2801e170968cc6960391d595035ac3b789f8d5bc8115f9e1b40b4380e0d', 'evidence.py': '1192a0917a5e6d49ba6ec071038a8e7e14a5243b92e10ba0a8a62e9ee4e41eb9', 'files.txt': '60042c9e1f4a41c21c2f1357014e3c909ddf979d21f3c6ee18e7125a4e887c79', 'NOTICE': 'e0656191815ec9e5c0b0adbbde3b36cb149f92acf63e9d0da39fe9adddc22c2c', 'LICENSE': '74921377bd149cceb38e79e04a0315e50b88fc17663c847f6d917d74e3e169e1'}
def _pincheck():
 import hashlib as _h
 bad=[f for f,x in _PINH.items() if not (PKG/f).exists() or _h.sha256((PKG/f).read_bytes()).hexdigest()!=x]
 if bad: raise SystemExit('PINFAIL '+','.join(bad))
_pincheck()

import canon_guard, ledger, ledger_prob, audit_derivations, v10_primary, v12_primary, v15_primary
CHECKS=[]
def check(name,cond,detail=""):
    ok=bool(cond); CHECKS.append({"name":name,"ok":ok,"detail":str(detail)[:240]}); return ok
STATUS="V19_SUBMISSION_CANDIDATE_FROZEN_GATING_CORRECTED_BASE_PER_NODE_ACTUALGEOM_TABLEBUILDFAST2_NTTSTAGE2_LEAFTOP_LEAFBOUND_WORST11909_PRIMARY_HSC990_ETA_CONDITIONAL"
CLAIM=86850516; TOTAL=279023146529925498801729658024; MARGIN=416850580787025629931951297
UB="86.85051527370945044103878747919252989455506179035034947964190797863392499830079030214080165251248355379275194062546980537430327653262556468201071735848642821022893134147497533700454374856927459196666687"
AVG_CLAIM=86843337; AVG_TOTAL=277638156070384097628661023813; AVG_MARGIN=1801841040328426803000585508
AVG_UB="86.84333631953633411029535069424181589331653729781109321299469004353725893558419857151741941619743474379429704408690319139083113868013086199075318594254783418581388881601865061674640298346766960625322291"
TB_RATE="33716681138847479/1970324836974538"; TB_TOTAL=674333622776949580
NTT="547902770291322035/17592186044416"; LEAF_SHA="d13174b6536a4f722b3483365d0cf125a851c2323f8a10986d6b5c6a8422b98c"
TB_SHA="f8bcd234d889aaa2f3815cf29e7e1382a0a253a3c42ca0bd09ef4d23b7e065ef"; TB_O="6553d4726622bb2ad3bee6b39b03d0d37f15c1380102df48110244bfbf1ef26a"
HY_S="b941eb67751cc740404f9b7551bf7da518ddc3568698071b4e434ee22660bbfa"; HY_O="47d425ed249e0350bd357085dfd0b2914f8d87f2ab3763da391c70fd446dc04a"
SUMSHA="ce57d488b683731890157c235c84d3234d2de6a8d91fb34ccbad49f670572f2c"
WORST_CLAIM=CLAIM; WORST_TOTAL=TOTAL; WORST_MARGIN=MARGIN
WORST_UB=UB
MAX600_CLAIM=86845238; MAX600_TOTAL=278004199759261029516611912120
MAX388_CLAIM=86845208; MAX388_TOTAL=277998491373991200557031420547
def ls64_bad_blocks(text):
    bad=0
    for line in text.splitlines():
        code=line.split("//")[0]
        if ".quad" in code: continue
        for m in re.finditer(r"\b(ld64b|st64b)\s+x(\d+)\s*,\s*\[x(\d+)",code):
            dst,base=int(m.group(2)),int(m.group(3))
            if base==18 or dst<=18<dst+8: bad+=1
    return bad
def validate_submission_doc(sub,names,claim_c6,claim_num,claim_den,exact_ub):
    e=[]
    if set(sub.keys())!={"version","title","claims","experiments"} or sub.get("version")!=1: e.append("top")
    cl=sub.get("claims",[{}])[0]
    if set(cl.keys())!={"statement","score","evidence"}: e.append("claim_keys")
    sc=cl.get("score",{})
    if set(sc.keys())!={"numerator","denominator"}: e.append("score_keys")
    else:
        try: n,d=int(sc["numerator"]),int(sc["denominator"])
        except Exception: return e+["score_int"]
        if d<=0 or n<=0: e.append("score_positive")
        if n!=claim_num or d!=claim_den: e.append("score_value")
    ev=cl.get("evidence",[])
    if not isinstance(ev,list) or not ev or len(ev)>32 or len(ev)!=len(set(ev)): e.append("evidence_list")
    else:
        for x in ev:
            if x=="submission.json" or x not in names: e.append("evidence_missing")
    st=cl.get("statement",""); low=st.lower(); title=sub.get("title","")
    if "bls12-381-g1-ecdlp-plain" not in st or "C_ref=2000" not in st: e.append("track")
    if f"{claim_c6/1e6:.6f}" not in st or f"{claim_c6/1e6:.6f}" not in title: e.append("claim_string")
    if exact_ub not in st: e.append("exact_ub")
    if "submission candidate" not in low or "reversible worst-case proven" not in low: e.append("status_marker")
    if "not a submission" in low or "not submitted" in low: e.append("stale_status")
    for req in ("proof.md","proof_algo.md","proof_ledger.md","audit_derivations.py","kernel_audit.json","v15_primary.py","kcm2326_kernel.s","kernels.json","asm_bundle_06.json","asm_bundle_07.json"):
        if req not in st: e.append("self_refs"); break
    for bad in ("reports/cr-","agents/cr-","8cc25940","pass-with-defects","submission-ready: yes"):
        if bad in low or bad in str(title).lower(): e.append("external"); break
    for stale in ("placeholder","pending incoming","86832965","275649401315794338166601409334","11523.37","22.775510","1801840880328094612576746992"):
        if stale in st or stale in title: e.append("stale_token"); break
    ex=sub.get("experiments",[{}])[0]
    if set(ex.keys())!={"id","source","purpose","input_schema","initial_inputs"} or ex.get("source")!="evidence.py": e.append("experiment")
    sch=ex.get("input_schema",{})
    if set(sch.keys())!={"type","required","additionalProperties","properties"} or sch.get("additionalProperties") is not False or sorted(sch.get("required",[]))!=["mode","quick"] or set(sch.get("properties",{}).keys())!={"quick","mode"} or set(sch.get("properties",{}).get("mode",{}).get("enum",[]))!={"verify","default","diagnostics","kernels","sensitivity","ablation"} or ex.get("initial_inputs")!=[{"quick":True,"mode":"default"}]: e.append("input_schema")
    return e
def exact_ub_errors(row):
    e=[]; s=row.get("exact_ub","")
    if not isinstance(s,str) or "." not in s or len(s.split(".")[1])<200: e.append("digits")
    try:
        with localcontext() as box:
            box.prec=560
            v=(Decimal(row["total_ir"]).ln()-Decimal(2000).ln())/Decimal(2).ln()
        if not (Decimal(s)>=v and Decimal(s)-v<Decimal("1e-199")): e.append("outward")
    except Exception: e.append("replay")
    if not row.get("certify_claim_c6") or row.get("certify_claim_c6_minus_1"): e.append("cert")
    return e
def main():
    files=sorted(p for p in PKG.iterdir() if p.is_file()); names=[p.name for p in files]
    sizes=[(p.name,p.stat().st_size) for p in files]; total=sum(s for _,s in sizes)
    C=json.loads((PKG/"data_core.json").read_text(encoding="ascii")); K=json.loads((PKG/"kernel_audit.json").read_text(encoding="ascii")); KM=json.loads((PKG/"kernels.json").read_text(encoding="ascii"))
    led=ledger.CleanLedger(); suite=led.suite(); prim=v15_primary.primary_row(); avg=v15_primary.avg_row(); worst=v15_primary.worst_row()
    claim_c6=prim["claim_c6"]; cn,cd=claim_c6,1000000
    check("limits/hard_max_files_32",len(files)<=32,len(files))
    check("limits/hard_max_file_65536",max(s for _,s in sizes)<=65536,max(s for _,s in sizes))
    check("limits/hard_max_total_1048576",total<=1048576,total)
    bad_enc=[]; bad_host=[]
    for p in files:
        raw=p.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf") or b"\x00" in raw: bad_enc.append(p.name)
        try: txt=raw.decode("ascii")
        except UnicodeDecodeError: bad_enc.append(p.name); continue
        if ("/"+"Users"+"/") in txt: bad_host.append(p.name)
    check("hygiene/ascii_no_nul_bom",not bad_enc,bad_enc)
    check("hygiene/no_host_paths",not bad_host,bad_host)
    check("hygiene/no_pyc_or_o",not any(n.endswith((".pyc",".o")) for n in names))
    listed=[x.strip() for x in (PKG/"files.txt").read_text(encoding="ascii").splitlines() if x.strip()]
    check("manifest/files_txt_exact",set(names)-{"files.txt"}==set(listed) and len(listed)==len(set(listed)),len(listed))
    enc=json.loads((PKG/"encoding_audit.json").read_text(encoding="ascii"))
    enc_expect=sorted(set(names)-{"encoding_audit.json","submission.json"})
    enc_files={k:v for k,v in enc["files"].items() if k!="submission.json"}
    enc_ok=sorted(enc_files.keys())==enc_expect
    for fn,info in enc_files.items():
        if fn in names:
            raw=(PKG/fn).read_bytes(); enc_ok=enc_ok and info["bytes"]==len(raw) and info["sha256"]==hashlib.sha256(raw).hexdigest() and info.get("encoding")=="ascii"
    check("manifest/encoding_audit_hashes",enc_ok,len(enc_files))
    check("manifest/submission_json_excluded_from_encoding_audit","submission.json" not in enc["files"])
    sub=json.loads((PKG/"submission.json").read_text(encoding="ascii"))
    serr=validate_submission_doc(sub,names,claim_c6,cn,cd,prim["exact_ub"])
    check("schema/submission_valid",not serr,serr)
    for label,mut,err in [
      ("judge_missing",lambda x:x["claims"][0]["evidence"].append("missing.md"),"evidence_missing"),
      ("bad_score",lambda x:x["claims"][0].__setitem__("score",{"numerator":"86850517","denominator":"1000000"}),"score_value"),
      ("bad_claim",lambda x:x["claims"][0].__setitem__("statement",x["claims"][0]["statement"].replace("86.850516","86.999999")),"claim_string"),
      ("stale_status",lambda x:x["claims"][0].__setitem__("statement","not a submission "+x["claims"][0]["statement"]),"stale_status")]:
        m1=json.loads(json.dumps(sub)); mut(m1)
        check("schema/neg_"+label+"_rejected",err in validate_submission_doc(m1,names,claim_c6,cn,cd,prim["exact_ub"]))
    stmt=sub["claims"][0]["statement"]
    check("schema/submission_v19_leafbound_primary_claim",all(x in stmt for x in ("PRIMARY","reversible worst-case proven","11909","86850516","86843337","86845238",WORST_UB,AVG_UB,"a910cbc3","5f1aeb59")) and "not submitted" not in stmt.lower() and "not a submission" not in stmt.lower() and "worststatic12436 above top" not in stmt)
    g=canon_guard.self_test(); check("guard/self_test",all(ok for _,ok in g),f"{sum(ok for _,ok in g)}/{len(g)}")
    check("guard/cost_leaf_255",canon_guard.guard_cost_accepted(24)==255 and canon_guard.guard_standalone_cost(12)==165)
    check("ledger/suite_integrity",all(bool(v) for v in suite["integrity"].values()),suite["integrity"])
    check("ledger/v19_primary_worst11909_exact",claim_c6==CLAIM and prim["total_ir"]==TOTAL and prim["exact_ub"]==UB and cn==86850516 and cd==1000000 and prim["margin_ir_to_top_ceiling"]==MARGIN and prim["leaf_ir"]==11909 and prim["delta_claim_c6_vs_top"]==-2153,[claim_c6,cn,cd])
    check("ledger/v19_certificate",prim["certify_claim_c6"] and not prim["certify_claim_c6_minus_1"] and worst["certify_claim_c6"] and not worst["certify_claim_c6_minus_1"] and worst["claim_c6"]==WORST_CLAIM and worst["total_ir"]==WORST_TOTAL and worst["exact_ub"]==WORST_UB and worst["margin_ir_to_top_ceiling"]==WORST_MARGIN and worst["delta_claim_c6_vs_top"]==-2153 and worst["required_total_cut_ir"]==0 and prim["claim_c6"]==worst["claim_c6"] and prim["total_ir"]==worst["total_ir"],[prim["claim_c6"],worst["claim_c6"]])
    check("ledger/v19_components_sum",sum(int(v) for v in prim["components"].values())==prim["total_ir"] and worst and sum(int(v) for v in worst["components"].values())==worst["total_ir"] and prim["component_rounding_reconcile_ir"]==-3 and "sum(components)==total_ir" in prim["component_formula"])
    check("ledger/v19_probability",int(Fraction(prim["p_run"])*10**9)/10**9==0.999551873 and int(Fraction(prim["p_gate"])*10**9)/10**9==0.390174848 and int(Fraction(prim["p_succ"])*10**9)/10**9==0.390000001 and prim["K_gate"]==132769620966804613167819284509279634400 and prim["K_minimal"] is True)
    check("ledger/v19_rates",prim["eta"]=="990/1000" and prim["table_rate_exact"]==TB_RATE and prim["tablebuild_production_total_ir"]==TB_TOTAL and prim["stage_rate_256e"]==NTT and prim["fwd_ir"]=="30202201795014227632796467200" and prim["inv_ir"]=="36379305078848074228684554240" and prim["leaf_ir"]==11909 and prim["cyclo_ir"]==5335)
    check("ledger/v19_avg_sensitivity_exact",avg["claim_c6"]==AVG_CLAIM and avg["total_ir"]==AVG_TOTAL and avg["exact_ub"]==AVG_UB and avg["margin_ir_to_top_ceiling"]==AVG_MARGIN and avg["delta_claim_c6_vs_top"]==-9332 and avg["required_total_cut_ir"]==0 and avg["leaf_ir"]==Fraction(1142376,100) and avg["certify_claim_c6"] and not avg["certify_claim_c6_minus_1"])
    check("ledger/v19_primary_rows",prim["required_total_cut_ir"]==0 and prim["margin_ir_to_top_ceiling"]==MARGIN and prim["delta_claim_c6_vs_top"]==-2153)
    sr=v15_primary.sensitivity_rows()
    check("ledger/v19_primary_and_sensitivity_rows",sr["v19_combined_proven_worst11909_primary"]["claim_c6"]==WORST_CLAIM and sr["v19_combined_proven_worst11909_primary"]["total_ir"]==WORST_TOTAL and sr["v19_combined_proven_worst11909_primary"]["margin_ir_to_top_ceiling"]==WORST_MARGIN and sr["v19_combined_proven_worst11909_primary"]["required_total_cut_ir"]==0 and sr["v19_combined_avg_reconciled_sensitivity"]["claim_c6"]==AVG_CLAIM and sr["v19_combined_avg_reconciled_sensitivity"]["total_ir"]==AVG_TOTAL and sr["v19_combined_main388max11550_sensitivity"]["claim_c6"]==MAX388_CLAIM and sr["v19_combined_main388max11550_sensitivity"]["total_ir"]==MAX388_TOTAL and sr["v19_combined_max600_11552_sensitivity"]["claim_c6"]==MAX600_CLAIM and sr["v19_combined_max600_11552_sensitivity"]["total_ir"]==MAX600_TOTAL and sr["v19_naive_hull12077_reconciled"]["claim_c6"]==86852993 and sr["v19_naive_hull12077_reconciled"]["required_total_cut_ir"]==62653781878606974829340892 and sr["v19_old_hull12436_reconciled"]["claim_c6"]==86858272 and sr["v19_old_hull12436_reconciled"]["required_total_cut_ir"]==1087308937812905219527578369 and sr["v19_threshold_leaf_1205504"]["claim_c6"]==86852669 and sr["v19_threshold_plus1_leaf_1205505"]["claim_c6"]==86852670 and sr["v19_combined_avg_eta985"]["claim_c6"]==86845756)
    check("ledger/v19_tableonly_allungated_sensitivity",sr["v19_table_only_avg_reconciled"]["claim_c6"]==86852287 and sr["v19_table_only_max600_reconciled"]["claim_c6"]==86854176 and sr["v19_table_only_worst_proven11909_reconciled"]["claim_c6"]==86859421 and sr["v19_table_only_worst12436_reconciled"]["claim_c6"]==86867130 and sr["v19_combined_avg_allungated_bsgs_sensitivity"]["claim_c6"]==86844782 and sr["v19_combined_worst_proven11909_allungated_bsgs_sensitivity"]["claim_c6"]==86852005 and sr["v19_combined_avg_globaltable_reconciled_sensitivity"]["claim_c6"]==86828208)
    check("ledger/v12_reference",v12_primary.primary_row()["claim_c6"]==86879558 and v10_primary.primary_row()["claim_c6"]==87083544)
    check("ledger/exact_ub_D9_outward_200digit",not exact_ub_errors(prim),exact_ub_errors(prim))
    badub=dict(prim); badub["exact_ub"]=prim["exact_ub"][:-3]
    check("ledger/neg_D9_truncated_ub_rejected",bool(exact_ub_errors(badub)))
    mem=prim["memory"]
    check("ram/peak_node_2p63_514518",round(mem["peak_node_log2_ceil6"]*1e6)==63671345 and mem["fits_node_cap_2p64"])
    check("ram/peak_global_2p95_514518",round(mem["peak_global_log2_ceil6"]*1e6)==95671345 and mem["fits_global_cap_2p100"])
    check("preproc/self_contained_profile",prim["preproc"]["bsgs_step"]>0 and prim["preproc"]["preproc_run_log2_over_2000"]>78.6 and prim["preproc"]["preproc_total_log2_over_2000"]>79.2)
    items={}; scan_ok=True; hash_bad=[]; tot={"insns":0,"x18_lines":0,"ls64_ops":0,"ls64_x18_bad":0}
    for bp in sorted(PKG.glob("asm_bundle_*.json")):
        for it in json.loads(bp.read_text(encoding="ascii"))["items"]:
            raw=lzma.decompress(base64.b85decode(it["b85"]))
            if len(raw)!=it["bytes"] or hashlib.sha256(raw).hexdigest()!=it["sha256"]: hash_bad.append(it["name"])
            if it["kind"].startswith("asm"):
                s=audit_derivations.scan_text(raw.decode("ascii"))
                if s!=it["scan"] or s["x18_lines"]!=0 or s["ls64_x18_bad"]!=0: scan_ok=False; hash_bad.append(it["name"]+":scan")
                for k in tot: tot[k]+=s[k]
            items[it["name"]]=(it,raw)
    raw_asm=sorted(n for n in names if n.endswith((".s",".S")))
    all_s="\n".join((PKG/n).read_text(encoding="ascii") for n in raw_asm)
    for n in raw_asm:
        s=audit_derivations.scan_text((PKG/n).read_text(encoding="ascii"))
        for k in tot: tot[k]+=s[k]
    check("payload/raw_asm_scan",len(raw_asm)==3 and set(raw_asm)=={"canon_guard_wrap.s","kcm2326_kernel.s","radix8_kernel.S"} and ls64_bad_blocks(all_s)==0 and ls64_bad_blocks("st64b x12, [x0]")==1,raw_asm)
    check("payload/bundle_integrity",not hash_bad,hash_bad[:5])
    check("payload/bundle_asm_scan_all",scan_ok and tot==KM["scan_summary"]["combined_scan"] and tot["insns"]==195052 and tot["ls64_ops"]==12575 and tot["x18_lines"]==0 and tot["ls64_x18_bad"]==0 and len(KM["scan_summary"]["bundle_asm_files"])==22,tot)
    check("payload/known_new_hashes",items["tablebuild_prod_tbF.S"][0]["sha256"]==TB_SHA and items["tablebuild_prod_tbF.o"][0]["sha256"]==TB_O and items["r8overhead_hy.S"][0]["sha256"]==HY_S and items["eval11_leaftop.S"][0]["sha256"]==LEAF_SHA and items["tablebuild_prod_summary.json"][0]["sha256"]==SUMSHA)
    hyo=base64.b64decode(items["r8overhead_hy.o.b64"][1])
    check("payload/hy_o_embedded_hash",hashlib.sha256(hyo).hexdigest()==HY_O and items["r8overhead_hy.o.b64"][0].get("decoded_sha256")==HY_O)
    ex_j=json.loads(items["tablebuild_prod_exact_ir.json"][1]); meta_j=json.loads(items["tablebuild_prod_meta.json"][1])
    par=json.loads(items["tablebuild_prod_parity_3072_all.json"][1]); rowsj=json.loads(items["tablebuild_prod_rows_all.json"][1]); stagesj=json.loads(items["tablebuild_prod_stages_all.json"][1])
    sum_parts=ex_j["production_full"]["prologue"]+ex_j["production_full"]["epilogue"]+sum(s["pre"]+s["stage_ir"] for s in ex_j["production_full"]["stages"])
    prod_rate=Fraction(ex_j["production_total_ir_all10_bothdirs"],ex_j["pairs_all10_bothdirs"])
    check("payload/tablebuild_prod_evidence",items["tablebuild_prod_tbF.S"][0]["sha256"]==TB_SHA and items["tablebuild_prod_tbF.o"][0]["sha256"]==TB_O and ex_j["production_total_ir_all10_bothdirs"]==TB_TOTAL and ex_j["pairs_all10_bothdirs"]==39406496739490760 and prod_rate==Fraction(TB_RATE))
    check("payload/tablebuild_prod_embedded_arithmetic",meta_j["asm_sha256"]==TB_SHA and meta_j["PLEN"]==1688849860263936 and meta_j["F"]==[6]+[8]*16 and len(ex_j["production_full"]["stages"])==17 and sum_parts==ex_j["production_total_ir_per_dir"]==33716681138847479 and ex_j["production_total_ir_all10_bothdirs"]==ex_j["production_total_ir_per_dir"]*20==TB_TOTAL and prod_rate==Fraction(TB_RATE) and par["all_parity"] is True and len(par["cases"])==10 and all(c["parity_byte_exact"] and c["abi_x18_callee_ok"] and c["fwd_ir"]==61593 and c["inv_ir"]==61593 and c["pairs_unique"]==7138 for c in par["cases"]) and rowsj["all_parity"] is True and rowsj["checks"]==1897 and rowsj["bad"]==0 and stagesj["all_parity"] is True and len(stagesj["cases"])==80)
    summ_j=json.loads(items["tablebuild_prod_summary.json"][1]); sd=audit_derivations.summary_drift_errors(summ_j,items)
    check("payload/tablebuild_prod_summary_file_hashes_no_drift",not sd and items["tablebuild_prod_summary.json"][0]["sha256"]==SUMSHA,sd)
    bbr=json.loads(items["leafbound_branch_bound_results.json"][1]); forms=json.loads(items["leafbound_forms_coeff.json"][1]); ctrl=json.loads(items["leafbound_controls_check.json"][1])
    ith={nm:it[0].get("sha256") for nm,it in items.items()}
    lbe=audit_derivations.leafbound_errors(bbr,forms,ctrl,ith,C)
    check("payload/leafbound_embedded_proof",not lbe and items["leafbound_row_margin_results.json"][0]["sha256"]=="26bbb93ff168f785c3117aa9ff980924e5ff727975edeba538b8ac91327f1dd7",lbe)
    b1=json.loads(json.dumps(bbr)); b1["range_proof"]["proven_worst_dynamic_ir"]=12077
    b2=json.loads(json.dumps(forms)); b2["CA"][12]=[0]*11+[29]
    b3=json.loads(json.dumps(ctrl)); b3["ls64_source_total"]=728
    b4=json.loads(json.dumps(bbr)); b4["static"]["other_data_branches"]=1
    check("payload/leafbound_neg_mutations_rejected",bool(audit_derivations.leafbound_errors(b1,forms,ctrl,ith,C)) and bool(audit_derivations.leafbound_errors(bbr,b2,ctrl,ith,C)) and bool(audit_derivations.leafbound_errors(bbr,forms,b3,ith,C)) and bool(audit_derivations.leafbound_errors(b4,forms,ctrl,ith,C)))
    check("payload/leaf_leaftop_evidence",KM["leaf10_evidence"]["dynamic_ir_avg"]=="11423.76" and KM["leaf10_evidence"]["dynamic_ir_max"]==11550 and KM["leaf10_evidence"]["static_insns"]==12461 and KM["leaf10_evidence"]["sha256"]==LEAF_SHA and KM["leaf10_evidence"]["main_vectors"]==388 and KM["leaf10_evidence"]["extra_vectors"]==212 and KM["leaf10_evidence"]["total_vectors"]==600)
    check("payload/nttstage2_evidence",K["ntt_artifacts"]["nttstage2"]["R6_max"]=="76285/32" and K["ntt_artifacts"]["nttstage2"]["R8_max"]=="118287/64" and K["ntt_artifacts"]["nttstage2"]["R_stage"]==NTT and K["r8overhead_evidence"]["measured"]["hy_S_sha256"]==HY_S and K["r8overhead_evidence"]["measured"]["hy_o_sha256"]==HY_O)
    check("payload/hsc_compact_evidence",KM["hsc_compact_evidence"]["trials_total"]==37500 and KM["hsc_compact_evidence"]["primary_eta"]=="990/1000" and KM["hsc_compact_evidence"]["sensitivity_eta"]=="985/1000")
    me=audit_derivations.metadata_errors(C,K,KM,prim)
    check("metadata/v19_no_stale_metadata",not me,me)
    proof=(PKG/"proof.md").read_text(encoding="ascii"); pa=(PKG/"proof_algo.md").read_text(encoding="ascii"); pl=(PKG/"proof_ledger.md").read_text(encoding="ascii")
    pe=audit_derivations.proof_errors(proof,items,tot)
    check("docs/proof_tablebuild_hashes_scans",not pe,pe)
    check("docs/v19_tokens",all(x in proof for x in ("V19","86.850516","86850516",UB,"86.843337","86843337",AVG_UB,"12055.04","86845238","reversible worst-case proven","leafbound","tablebuildfast2","nttstage2","leaftop","proof_algo.md","proof_ledger.md","audit_derivations.py","kernel_audit.json","H-SC")) and "V19" in pa and "V19" in pl and not audit_derivations.canonical_errors() and all(len((PKG/fn).read_bytes())<=65536 for fn in ("proof.md","proof_algo.md","proof_ledger.md")), [ (fn,len((PKG/fn).read_bytes())) for fn in ("proof.md","proof_algo.md","proof_ledger.md")]+audit_derivations.canonical_errors())
    notice=(PKG/"NOTICE").read_text(encoding="ascii")
    ne=audit_derivations.notice_errors(notice)
    check("docs/notice_v19_consistent",not ne and "CURRENT:" not in proof,ne)
    check("docs/notice_stale_mutation_rejected",bool(audit_derivations.notice_errors(notice.replace("86850516","86858272"))) and bool(audit_derivations.notice_errors(notice.replace("f8bcd234","f35af038"))) and bool(audit_derivations.notice_errors(notice.replace("11909","12436"))) and bool(audit_derivations.notice_errors(notice.replace("reversible worst-case proven","stale"))))
    ext_bad=[(tn,b) for tn,t in (("proof",proof),("pa",pa),("pl",pl),("ka",json.dumps(K)),("km",json.dumps(KM))) for b in ("reports/cr-","agents/cr-","PASS-with-defects","SUBMISSION-READY: YES") if b in t]
    check("docs/no_external_evidence_paths",not ext_bad,ext_bad[:5])
    # mutation suite: catch metadata, proof hashes/scans, summary drift mutations
    muts=True
    c1=json.loads(json.dumps(C)); c1["candidate_rates"]["primary_claim_c6"]=86847787
    k1=json.loads(json.dumps(K)); k1["rates_and_steps"]["claim_c6"]=86832965
    k2=json.loads(json.dumps(K)); k2["ntt_artifacts"]["leaftop"]["avg"]="11523.37"
    k3=json.loads(json.dumps(K)); k3["preproc_and_memory"]["emitted_table_preproc_bound"]["preproc_pair_ir"]="19059876994410619/985162418487269"
    k4=json.loads(json.dumps(K)); k4["rates_and_steps"]["worst_proven11909"]["claim_c6"]=86858272
    k5=json.loads(json.dumps(K)); k5["ntt_artifacts"]["leaftop"]["max600"]=11550
    c2=json.loads(json.dumps(C)); c2["candidate_rates"]["primary_worst_proven_claim_c6"]=86852470
    c3=json.loads(json.dumps(C)); c3["profile_derivations"]["leafbound"]["proven_worst_dynamic_ir"]=12077
    c4=json.loads(json.dumps(C)); c4["candidate_rates"]["primary_avg_claim_c6"]=86847787
    km1=json.loads(json.dumps(KM)); km1["candidate_ledger_primary"]["total_ir"]=275649401315794338166601409334
    km2=json.loads(json.dumps(KM)); km2["leaf10_evidence"]["static_insns"]=13012
    km3=json.loads(json.dumps(KM)); km3["scan_summary"]["combined_scan"]["insns"]=201063
    km4=json.loads(json.dumps(KM)); km4["candidate_ledger_primary"]["worst_proven11909"]["total_ir"]=279401367607776354988993371304
    km5=json.loads(json.dumps(KM)); km5["leafbound_evidence"]["proven_worst_dynamic_ir"]=11909; km5["leafbound_evidence"]["artifact_sha256"]["leafbound_branch_bound_results.json"]="0"*64
    k6=json.loads(json.dumps(K)); k6["tablebuild_evidence"]["measured"]["production_total_ir_all10_bothdirs"]=897503068597571080
    k7=json.loads(json.dumps(K)); k7["disclosures"]=["V17 stale old disposition"]
    km6=json.loads(json.dumps(KM)); km6["tablebuild_prod_evidence"]["scan"]["insns"]=29610
    km7=json.loads(json.dumps(KM)); km7["candidate_rates"]["label"]="V17 stale margin 1801840880328094612576746992"
    for cc,kk,mm in ((c1,K,KM),(C,k1,KM),(C,k2,KM),(C,k3,KM),(C,k4,KM),(C,k5,KM),(c2,K,KM),(c3,K,KM),(c4,K,KM),(C,K,km1),(C,K,km2),(C,K,km3),(C,K,km4),(C,K,km5),(k6,K,KM),(k7,K,KM),(C,K,km6),(C,K,km7)):
        muts=muts and bool(audit_derivations.metadata_errors(cc,kk,mm,prim))
    pb1=proof.replace(TB_SHA,"f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889")
    pb2=proof.replace("195,052","201,063"); pb3=proof.replace("12,575","13,006")
    pb4=proof.replace("5f1aeb59168752c9590e2ad1a084259a3af5aab9b45e39b281c3003cd6c842bc","0"*64)
    pb5=proof.replace("11909","12077")
    sb=json.loads(json.dumps(summ_j)); sb["file_hashes"]["work/parity_3072_all.json"]="f8b12a940a3d91736e7551b8a59e3a55735975b7ab685c81832a6c78ffbb24ce"
    sub=json.loads(json.dumps(sub))
    check("mutation_suite/metadata_proof_summary_caught",muts and bool(audit_derivations.proof_errors(pb1,items,tot)) and bool(audit_derivations.proof_errors(pb2,items,tot)) and bool(audit_derivations.proof_errors(pb3,items,tot)) and bool(audit_derivations.proof_errors(pb4,items,tot)) and bool(audit_derivations.proof_errors(pb5,items,tot)) and bool(audit_derivations.summary_drift_errors(sb,items)))
    audit=audit_derivations.run_checks()
    check("audit/all_ok",audit.get("all_ok") is True,[k for k,v in audit.get("checks",{}).items() if not v])
    check("audit/hsc_compact_raw_support",audit["checks"].get("hsc_compact_raw_support") is True and audit.get("hsc_summary",{}).get("trials")==37500 and audit.get("hsc_summary",{}).get("rows")==4,audit.get("hsc_summary"))
    check("audit/tablebuild_prod_exact",audit["checks"].get("tablebuild_prod_evidence") is True and audit["checks"].get("tablebuild_prod_arithmetic") is True)
    check("audit/v19_primary_metadata",audit["checks"].get("metadata_consistency") is True and audit["checks"].get("primary_exact") is True and audit["checks"].get("avg_sensitivity_exact") is True and audit["checks"].get("worst11909_exact") is True and audit["checks"].get("leafbound_embedded_proof") is True)
    cli=subprocess.run([sys.executable,"-I","-B",str(PKG/"ledger.py"),"--leaf","14000","--cyclo","7000","--kcm","4400","--generic","5000","--untw","4000","--base","4000"],capture_output=True,text=True,timeout=25)
    check("ledger/parametric_cli_interface",cli.returncode==0 and "SELECTED 14000 7000 4400" in cli.stdout and "88.126787" in cli.stdout,cli.stdout[-160:])
    bad=[c for c in CHECKS if not c["ok"]]
    out={"schema":"cr-pkg23-v19/verify-v1","all_pass":not bad,"passed":len(CHECKS)-len(bad),"total":len(CHECKS),"package":{"files":len(files),"total_bytes":total,"max_file_bytes":max(s for _,s in sizes),"headroom_bytes":1048576-total},"claim":{"claim_c6":claim_c6,"fraction":f"{cn}/{cd}","total_ir":prim["total_ir"],"exact_ub":prim["exact_ub"],"margin_ir_to_top_ceiling":prim["margin_ir_to_top_ceiling"],"delta_claim_c6_vs_top":prim["delta_claim_c6_vs_top"],"primary_is_leafbound_worst11909":True,"sensitivity_avg_claim_c6":avg["claim_c6"],"sensitivity_avg_total_ir":avg["total_ir"],"sensitivity_avg_exact_ub":avg["exact_ub"],"sensitivity_avg_margin_ir":avg["margin_ir_to_top_ceiling"],"status":"V19 submission candidate (frozen); PRIMARY = reversible worst-case proven leafbound worst11909; CONDITIONAL/model-relative; avg/max sensitivities below top in model; top UNVERIFIED; no submission performed"},"status":"V19 SUBMISSION CANDIDATE FROZEN: PRIMARY = REVERSIBLE WORST-CASE PROVEN LEAFFOUND WORST11909; no submission performed","failed":bad,"checks":CHECKS}
    print(json.dumps(out,indent=2,sort_keys=True)); raise SystemExit(1 if bad else 0)
if __name__=="__main__": main()
