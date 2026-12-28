#!/usr/bin/env python3
"""Standalone verification for v15 OPT+production-tablebuild exact17 fast-stage+emittedhybrid3-IO+own raw-supported HSC eta990 leaf10 cyclo5118 KCM2326 conditional scaffold; NOT A SUBMISSION."""
import base64, hashlib, json, lzma, math, re, subprocess, sys
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
PKG=HERE if (HERE/"submission.json").exists() else (HERE/"files" if (HERE/"files"/"submission.json").exists() else HERE)
if str(PKG) not in sys.path: sys.path.insert(0,str(PKG))
import canon_guard, ledger, ledger_prob, audit_derivations, v10_primary, v12_primary, v15_primary
CHECKS=[]
def check(name,cond,detail=""):
    ok=bool(cond); CHECKS.append({"name":name,"ok":ok,"detail":str(detail)[:240]}); return ok
STATUS='V15_BEST4_PRODUCTION_TABLEBUILD_EXACT17_ADDENDUM_OPT_HSC_ETA990_EMITTEDHYBRID3_IO_LEAF10_CYCLO5118_KCM2326_CONDITIONAL_NOT_SUBMISSION'
CLAIM=86832965; TOTAL=275649401315794338166601409334
UB='86.83296493510783688887024480995750106882918765201613776390155287057232419999921582812130433789996689095194708433929216604058037906392206897927606957771346519681652279737946575532058243365532728732511765'
TB_RATE='22437576714939277/985162418487269'
def ls64_bad_blocks(text):
    bad=0
    for line in text.splitlines():
        code=line.split("//")[0]
        if ".quad" in code: continue
        for m in re.finditer(r"\b(ld64b|st64b)\s+x(\d+)\s*,\s*\[x(\d+)",code):
            dst,base=int(m.group(2)),int(m.group(3))
            if base==18 or dst<=18<dst+8: bad+=1
    return bad
def validate_submission_doc(sub,available_files,claim_c6,claim_num,claim_den,exact_ub):
    errs=[]
    if set(sub.keys())!={"version","title","claims","experiments"}: errs.append("top_keys")
    if sub.get("version")!=1: errs.append("version")
    claims=sub.get("claims")
    if not isinstance(claims,list) or not claims: return errs+["claims_empty"]
    cl=claims[0]
    if set(cl.keys())!={"statement","score","evidence"}: errs.append("claim_keys")
    sc=cl.get("score",{})
    if set(sc.keys())!={"numerator","denominator"}: errs.append("score_keys")
    else:
        try: n,d=int(sc["numerator"]),int(sc["denominator"])
        except Exception: return errs+["score_not_int"]
        if d<=0 or n<=0 or math.gcd(n,d)!=1: errs.append("score_not_positive_reduced")
        if n!=claim_num or d!=claim_den: errs.append("score_fraction")
    ev=cl.get("evidence")
    if not isinstance(ev,list) or not ev or len(ev)>32 or len(ev)!=len(set(ev)): errs.append("evidence_list")
    else:
        for e in ev:
            if e=="submission.json": errs.append("submission_json_in_evidence")
            if e not in available_files: errs.append("missing_evidence_file")
    st=cl.get("statement",""); low=st.lower()
    if "bls12-381-g1-ecdlp-plain" not in st or "C_ref=2000" not in st: errs.append("statement_track_or_cref")
    if "v15 best4 production-tablebuild exact17 addendum opt hsc-eta990 emittedhybrid3 io leaf10 cyclo5118 kcm2326" not in low or "not a submission" not in low:
        errs.append("statement_status_marker")
    for stale in ("placeholder","no ntt kernel bundled","pending incoming","87.098362","1.367744","87.128987","87.113221","87113221","86831013/1000000"):
        if stale in low: errs.append("statement_stale_placeholder"); break
    for req in ("proof.md","proof_algo.md","proof_ledger.md","audit_derivations.py","kernel_audit.json","v15_primary.py","kcm2326_kernel.s","kernels.json","asm_bundle_06.json","asm_bundle_07.json"):
        if req not in st: errs.append("statement_self_contained_refs"); break
    for bad in ("reports/cr-","8cc25940","pass-with-defects","submission-ready: yes"):
        if bad in low: errs.append("statement_external_evidence"); break
    claim_s=f"{claim_c6/1e6:.6f}"
    if claim_s not in st or claim_s not in sub.get("title",""): errs.append("claim_string")
    if exact_ub not in st: errs.append("statement_exact_ub")
    if len(str(sub.get("title","")))<8: errs.append("title")
    exps=sub.get("experiments")
    if not isinstance(exps,list) or not exps: errs.append("experiments")
    else:
        ex=exps[0]
        if set(ex.keys())!={"id","source","purpose","input_schema","initial_inputs"}: errs.append("experiment_keys")
        if ex.get("source")!="evidence.py": errs.append("experiment_source")
        sch=ex.get("input_schema",{})
        if set(sch.keys())!={"type","required","additionalProperties","properties"}: errs.append("schema_keys")
        if sch.get("additionalProperties") is not False: errs.append("schema_additional_properties")
        if sorted(sch.get("required",[]))!=["mode","quick"]: errs.append("schema_required")
        if set(sch.get("properties",{}).keys())!={"quick","mode"}: errs.append("schema_properties")
        if set(sch.get("properties",{}).get("mode",{}).get("enum",[]))!={"verify","default","diagnostics","kernels","sensitivity","ablation"}: errs.append("schema_mode_enum")
        if ex.get("initial_inputs")!=[{"quick":True,"mode":"default"}]: errs.append("initial_inputs")
    return errs
def d8_metadata_errors(ka,claim):
    e=[]
    na=ka.get("ntt_artifacts",{}); pm=ka.get("preproc_and_memory",{}); eb=pm.get("emitted_table_preproc_bound",{})
    if na.get("primary_claim_c6")!=claim: e.append("ntt_primary_claim")
    if not str(na.get("primary_profile","")).startswith("v15_") or "tablebuild_prod" not in str(na.get("primary_profile","")): e.append("ntt_primary_profile")
    if "v15" not in str(na.get("status","")): e.append("ntt_status")
    if eb.get("preproc_pair_ir")!=TB_RATE: e.append("preproc_pair_ir")
    if eb.get("table_ir")!=897503068597571080 or eb.get("table_ir_exact")!="897503068597571080": e.append("preproc_table_ir")
    if eb.get("production_build_emitted") is not True: e.append("preproc_build_emitted")
    ts=str(pm.get("tablebuild_status",""))
    if "PRODUCTION" not in ts or TB_RATE not in ts or "not ready" in ts.lower(): e.append("tablebuild_status")
    if "v13_tablebuild_partial_H2_only_production_640_ceiling_retained" in ka.get("disclosures",[]): e.append("stale_disclosure")
    if "86847787" in json.dumps(ka): e.append("stale_86847787")
    return e
SUM_SHA='f1df9fcab717369239d41b7620334d787bb6de6881db52df8ff78d0ebbf9dd06'
PROOF_TB_HASHES={
 'tablebuild_prod_tbF.S':'f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889',
 'tablebuild_prod_tbF.o':'e8e4aaf6bdac3e765e438d747bf29cb17b02c13cf18b1fcaf23561a32ab4a6ac',
 'tablebuild_prod_exact_ir.json':'e2378d2b1dd42ddb48ce69eb6ac43b4dc65f3f8c3ca4ce9afad61eff7c8b0c68',
 'tablebuild_prod_meta.json':'a1dc8a182300e5378c76bde93d794b0c7d73bb469b9827f386b914c5a9e7e6a7',
 'tablebuild_prod_parity_3072_all.json':'1d5b8db88fa52dfcbf609fbdc26a66622d33890472ed2aa7b569dd48edaf1d36',
 'tablebuild_prod_rows_all.json':'afa0828e23a56ecdce3ec1e79f91b128f4ddf4320d3ffe6f1df2f3faec0bdf15',
 'tablebuild_prod_stages_all.json':'84d1c5a672d62a21038a53c71ebfc2fddba9ceffe28364a99b586b867559d696',
 'tablebuild_prod_tbgenF.py':'8e96c73440343e8c01003d85c21843545578f50984f3f357309eb0d6820e8444',
 'tablebuild_prod_emuF.py':'d3b9e7722c6cc2f6417b650aaa168a8cdbc48f48db983447c20590d6407d5f78'}
STALE_PROOF_HASHES=('0c43ac0e27be83348aaed5ddb92d3746279c88cd8e6040a85092dc2ad1ebd38a','a9dca7aae753336436f79079b36d146ca6432c0d816c845e4f567795fa8b9c04','7f6b177654e8fa0c5888332cec5cbe0958ce111f89fe8f96e104cd11e64b4d05','c47de7a2439a2c01d5ada06318601c2456b30486b36f878dfe744b1aba516bfc','204,934','13,027')
def d8_residual_errors(C,K,KM):
    e=[]
    cr=C.get('candidate_rates',{})
    if cr.get('primary_claim_c6')!=CLAIM: e.append('cr_claim')
    if cr.get('primary_total_ir')!=TOTAL: e.append('cr_total')
    if cr.get('primary_exact_ub')!=UB: e.append('cr_ub')
    if cr.get('status')!='primary_v15_best4_production_tablebuild_exact17_addendum_opt_hsc_eta990_conditional_dnc_top': e.append('cr_status')
    cl=str(cr.get('label',''))
    if 'V15 primary' not in cl or '86832965' not in cl or TB_RATE not in cl or '95678/4083' in cl or 'not emitted' in cl.lower(): e.append('cr_label')
    note=str(K.get('note',''))
    if 'V15 primary' not in note or TB_RATE not in note or 'eta=990/1000' not in note or 'not emitted' in note.lower(): e.append('ka_note')
    la=K.get('labels',{})
    lc=str(la.get('conditional','')); lp=str(la.get('proven',''))
    if 'production tablebuild NOT emitted' in lc or 'H-SC(990/1000)' not in lc or 'OPT semantic premises' not in lc: e.append('ka_labels_conditional')
    if 'H2 tablebuilder 60/60' in lp or not all(t in lp for t in ('20/20','80/80','1897','production F=[6]+[8]*16','corrected EXTR')): e.append('ka_labels_proven')
    tbe=K.get('tablebuild_evidence',{}); tbm=tbe.get('measured',{})
    if not (tbm.get('production_build_emitted') is True and tbm.get('production_inventory_ready') is True and tbm.get('primary_table_rate')==TB_RATE and tbm.get('primary_table_bound_ir')==897503068597571080 and 'HARDWARE-FAITHFUL CORRECTED' in str(tbe.get('status','')) and 'NOT emitted' not in str(tbe.get('status',''))): e.append('ka_tablebuild_evidence')
    if tbe!=KM.get('tablebuild_evidence'): e.append('ka_tablebuild_evidence_drift')
    rs=K.get('rates_and_steps',{}); rp=rs.get('rates_primary',{})
    ps=str(rs.get('profile_source',''))
    if 'production F=[6]+[8]*16' not in ps or TB_RATE not in ps or '95678/4083' in ps or 'eta=990/1000' not in ps: e.append('ka_profile_source')
    if rp.get('table_rate_worst')!=TB_RATE: e.append('ka_table_rate_worst')
    if rp.get('table_rate_h2_historical')!='95678/4083': e.append('ka_table_rate_h2_hist')
    pe=K.get('profile23_buckets_evidence',{}); po=pe.get('opt_row',{})
    if po.get('claim_c6')!=CLAIM or po.get('total_ir')!=TOTAL or po.get('exact_ub')!=UB: e.append('ka_profile23_opt_row')
    pel=str(pe.get('labels',''))
    if 'V15' not in pel or '86832965' not in pel or 'not emitted' in pel.lower(): e.append('ka_profile23_labels')
    if 'OPT primary is 86832965' not in str(pe.get('base_verification',{}).get('note','')): e.append('ka_profile23_base_note')
    if 'HISTORICAL' not in str(pe.get('opt_row_historical_v14',{}).get('status','')): e.append('ka_profile23_hist_label')
    pg=K.get('profile_geometry_blocker',{})
    if pg.get('preproc_pair_ir')!=TB_RATE or str(pg.get('preproc_table_ir'))!='897503068597571080': e.append('ka_pg_preproc')
    pgn=str(pg.get('note',''))
    if 'V15' not in pgn or TB_RATE not in pgn or 'NOT emitted' in pgn: e.append('ka_pg_note')
    ts=pg.get('v14_non_ntt_buckets',{}).get('table_sharing',{})
    if ts.get('pair_ir_primary')!=TB_RATE or ts.get('production_build_emitted') is not True or ts.get('production_inventory_ready') is not True: e.append('ka_pg_table_sharing')
    tss=str(ts.get('status',''))
    if 'V15' not in tss or 'PRODUCTION' not in tss or 'NOT emitted' in tss: e.append('ka_pg_table_sharing_status')
    se=K.get('stageexactint_evidence',{})
    if se.get('historical_v14_snapshot') is not True or 'HISTORICAL V14' not in str(se.get('status','')) or 'DNC' not in str(se.get('status','')): e.append('ka_stageexact_hist_label')
    tb=C.get('profile_derivations',{}).get('v14_direct_emitted_profile',{})
    tbs=str(tb.get('table',{}).get('tablebuild_status',''))
    if 'PRODUCTION' not in tbs or TB_RATE not in tbs or 'NOT emitted' in tbs: e.append('dc_tablebuild_status')
    pb=tb.get('profile23_buckets',{})
    for nm,obj in (('pb_labels',pb),('digest_labels',pb.get('digest',{}))):
        s=str(obj.get('labels',''))
        if 'HISTORICAL V14' not in s or 'DNC' not in s or '86832965' not in s: e.append('dc_'+nm)
    for nm,obj in (('pb_opt_row',pb.get('opt_row',{})),('digest_opt_row',pb.get('digest',{}).get('opt_row',{}))):
        s=str(obj.get('labels',''))
        if 'HISTORICAL V14' not in s or 'DNC' not in s or '86832965' not in s: e.append('dc_'+nm)
    row=KM.get('conditional_rows',{}).get('v13_profile23_buckets_opt_leaf10avg',{})
    st=str(row.get('status',''))
    if 'HISTORICAL V14' not in st or 'DNC' not in st or '86832965' not in st or 'V14 PRIMARY' in st or 'not emitted' in st.lower(): e.append('km_v13_row_status')
    bn=str(KM.get('profile23_buckets_evidence',{}).get('base_verification',{}).get('note',''))
    if 'OPT primary is 86832965' not in bn or 'V15' not in bn or '86831013' in bn.replace('historical V14 86831013 retained DNC only',''): e.append('km_base_note')
    return e
def proof_tablebuild_errors(proof,items,combined_scan):
    e=[]
    lines=[l for l in str(proof).splitlines() if l.startswith('- Tablebuild-prod embedded evidence')]
    if len(lines)!=1: return ['embedded_evidence_line_count']
    line=lines[0]
    for nm,h in PROOF_TB_HASHES.items():
        if h not in line: e.append('missing_hash_'+nm)
        it=items.get(nm)
        if it is None or it[0].get('sha256')!=h: e.append('bundle_hash_mismatch_'+nm)
    for bad in STALE_PROOF_HASHES:
        if bad in str(proof): e.append('stale_'+bad[:12])
    if '201,063' not in line: e.append('missing_insns_201063')
    if '13,006' not in line: e.append('missing_ls64_13006')
    if combined_scan.get('insns')!=201063 or combined_scan.get('ls64_ops')!=13006 or combined_scan.get('x18_lines')!=0: e.append('combined_scan_mismatch')
    return e
def summary_drift_errors(sumj,items):
    e=[]; fh=sumj.get('file_hashes',{})
    mp={'work/tbF.S':'tablebuild_prod_tbF.S','work/tbF.o':'tablebuild_prod_tbF.o','work/meta.json':'tablebuild_prod_meta.json','work/parity_3072_all.json':'tablebuild_prod_parity_3072_all.json','work/rows_all.json':'tablebuild_prod_rows_all.json','work/stages_all.json':'tablebuild_prod_stages_all.json','work/exact_ir.json':'tablebuild_prod_exact_ir.json','tbgenF.py':'tablebuild_prod_tbgenF.py','emuF.py':'tablebuild_prod_emuF.py'}
    for k,nm in mp.items():
        it=items.get(nm)
        if it is None or fh.get(k)!=it[0].get('sha256'): e.append('drift_'+k)
    if 'D14' not in str(sumj.get('file_hashes_note','')): e.append('missing_file_hashes_note')
    return e
def leaf10_errors(km):
    e=[]; le=km.get("leaf10_evidence",{})
    for k in ("main_vectors","dynamic_ir_avg_main_vectors","extra_vectors","dynamic_ir_avg_extra_vectors","total_vectors","avg_split_note"):
        if k not in le: e.append("missing_"+k)
    if le.get("main_vectors")!=388 or le.get("extra_vectors")!=212 or le.get("total_vectors")!=600: e.append("split_counts")
    if le.get("dynamic_ir_avg_main_vectors")!="11523.37" or le.get("dynamic_ir_avg_extra_vectors")!="11521.14": e.append("split_avgs")
    return e
def exact_ub_errors(row):
    e=[]; s=row.get("exact_ub","")
    if not isinstance(s,str) or "." not in s or len(s.split(".")[1])<200: e.append("digits_lt_200")
    try:
        total=row["total_ir"]
        with localcontext() as box:
            box.prec=560
            v=(Decimal(total).ln()-Decimal(2000).ln())/Decimal(2).ln()
        if not (Decimal(s) >= v and Decimal(s)-v < Decimal("1e-199")): e.append("not_outward_200_ceiling")
    except Exception as ex: e.append("replay_error")
    if not row.get("certify_claim_c6") or row.get("certify_claim_c6_minus_1"): e.append("certificate")
    return e
def main():
    files=sorted(p for p in PKG.iterdir() if p.is_file()); names=[p.name for p in files]
    sizes=[(p.name,p.stat().st_size) for p in files]; total=sum(s for _,s in sizes)
    C=json.loads((PKG/"data_core.json").read_text(encoding="ascii")); prof=C["profile_derivations"]
    led=ledger.CleanLedger(); suite=led.suite(); prim=v15_primary.primary_row(); avg=v15_primary.avg_row()
    v12=v12_primary.primary_row(); v11=v10_primary.primary_row()
    claim_c6=prim["claim_c6"]; fr=Fraction(claim_c6,1000000); claim_num,claim_den=fr.numerator,fr.denominator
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
            raw=(PKG/fn).read_bytes()
            enc_ok=enc_ok and info["bytes"]==len(raw) and info["sha256"]==hashlib.sha256(raw).hexdigest() and info.get("encoding")=="ascii"
    check("manifest/encoding_audit_hashes",enc_ok,len(enc_files))
    check("manifest/submission_json_excluded_from_encoding_audit","submission.json" not in enc["files"])
    sub=json.loads((PKG/"submission.json").read_text(encoding="ascii"))
    sub_errs=validate_submission_doc(sub,names,claim_c6,claim_num,claim_den,prim["exact_ub"])
    check("schema/submission_valid",not sub_errs,sub_errs)
    mut=json.loads(json.dumps(sub)); mut["claims"][0]["evidence"]=["submission.json"]
    check("schema/neg_submission_json_evidence_rejected","submission_json_in_evidence" in validate_submission_doc(mut,names,claim_c6,claim_num,claim_den,prim["exact_ub"]))
    mut=json.loads(json.dumps(sub)); mut["claims"][0]["score"]={"numerator":str(claim_num*2),"denominator":str(claim_den*2)}
    check("schema/neg_unreduced_score_rejected","score_not_positive_reduced" in validate_submission_doc(mut,names,claim_c6,claim_num,claim_den,prim["exact_ub"]))
    mut=json.loads(json.dumps(sub)); mut["claims"][0]["evidence"]=["missing.md"]
    check("schema/neg_missing_evidence_rejected","missing_evidence_file" in validate_submission_doc(mut,names,claim_c6,claim_num,claim_den,prim["exact_ub"]))
    mut=json.loads(json.dumps(sub)); mut["claims"][0]["statement"]=mut["claims"][0]["statement"].replace("V15 BEST4 PRODUCTION-TABLEBUILD EXACT17 ADDENDUM OPT HSC-ETA990 EMITTEDHYBRID3 IO LEAF10 CYCLO5118 KCM2326","DRAFT")
    check("schema/neg_missing_status_marker_rejected","statement_status_marker" in validate_submission_doc(mut,names,claim_c6,claim_num,claim_den,prim["exact_ub"]))
    g=canon_guard.self_test(); check("guard/self_test",all(ok for _,ok in g),f"{sum(ok for _,ok in g)}/{len(g)}")
    vec=canon_guard.boundary_vectors()
    check("guard/accept_zero_one_halfp_pminus1",all(canon_guard.canon_check_ints([vec[n]])==0 for n in ("zero","one","half_p","p_minus_1")))
    check("guard/reject_noncanonical",all(canon_guard.canon_check_ints([vec[n]])==1 for n in ("p","p_plus_1","two_p_minus_1","seven_p","max_384")))
    check("guard/cost_leaf_255",canon_guard.guard_cost_accepted(24)==255)
    check("guard/cost_12_133",canon_guard.guard_cost_accepted(12)==133)
    check("guard/standalone_13n9",canon_guard.guard_standalone_cost(12)==165 and canon_guard.guard_standalone_cost(24)==321)
    check("ledger/suite_integrity",all(bool(v) for v in suite["integrity"].values()),suite["integrity"])
    check("ledger/gate_pre_run",suite["integrity"].get("gate_pre_run") is True and suite["integrity"].get("all_variable_buckets_gated_pre_run") is True and suite["integrity"].get("external_v80_pins_removed") is True)
    check("ledger/v15_primary_exact",claim_c6==CLAIM and prim["total_ir"]==TOTAL and prim["exact_ub"]==UB and claim_num==17366593 and claim_den==200000,[claim_c6,claim_num,claim_den])
    check("ledger/v15_certificate",prim["certify_claim_c6"] and not prim["certify_claim_c6_minus_1"],prim["claim_c6"])
    check("ledger/v15_components_sum",sum(int(v) for v in prim["components"].values())==prim["total_ir"] and prim["component_rounding_reconcile_ir"]==0 and "sum(components)==total_ir" in prim["component_formula"])
    check("ledger/v15_probability",int(Fraction(prim["p_run"])*10**9)/10**9==0.999551873 and int(Fraction(prim["p_gate"])*10**9)/10**9==0.390174848 and int(Fraction(prim["p_succ"])*10**9)/10**9==0.390000001 and prim["K_gate"]==132769620966804613167819284509279634400 and prim["K_minimal"] is True)
    check("ledger/v15_eta_primary",prim["eta"]=="990/1000" and prim["eta_primary"]=="990/1000" and prim["table_rate_exact"]==TB_RATE and prim["tablebuild_production_total_ir"]==897503068597571080)
    sr=v15_primary.sensitivity_rows()
    check("ledger/v15_rows",avg["claim_c6"]==CLAIM and avg["total_ir"]==TOTAL and avg["exact_ub"]==UB and sr["v15_leaf10_max_11659"]["claim_c6"]==86834983 and sr["v15_leaf10_min_11200"]["claim_c6"]==86828143 and sr["v15_leaf7_avg_1160737_100"]["claim_c6"]==86834215)
    l15=v15_primary.leaf14486_row()
    check("ledger/v15_leaf14486_fails_top",l15["claim_c6"]==86876409 and l15["total_ir"]==284076268350432359250844750781 and l15["delta_claim_c6_vs_top"]==23740)
    check("ledger/v15_sensitivities_dnc",all("DNC" in v["status"] for k,v in sr.items() if k.startswith("v15_")) and sr["v15_threshold_leaf_12856"]["claim_c6"]==86852669 and sr["v15_threshold_plus1_12857"]["claim_c6"]==86852684 and sr["v15_leaf10avg_table_per_node"]["claim_c6"]==86840816 and sr["v15_leaf10avg_eta985"]["claim_c6"]==86835419 and sr["v15_leaf10avg_eta994_historical"]["claim_c6"]==86831013 and sr["v15_leaf10avg_zeroHSC"]["claim_c6"]==88466751 and sr["v15_v14_historical_H2_eta994"]["claim_c6"]==86831013 and sr["v15_v14_historical_H2_eta994"]["total_ir"]==275276578560390320888344906036 and sr["v15_base_prodTB_leaf10avg_eta990"]["claim_c6"]==86844679 and sr["v15_base_prodTB_leaf10avg_eta990"]["total_ir"]==277896567259795510093646967598)
    check("ledger/v15_semantic_premise_sensitivities",sr["v15_sem_crt_base_only"]["claim_c6"]==86840279 and sr["v15_sem_shard_base_only"]["claim_c6"]==86833316 and sr["v15_sem_chain_base_only"]["claim_c6"]==86834894 and sr["v15_sem_bpc_conj_only"]["claim_c6"]==86835113 and sr["v15_sem_route_plus1"]["total_ir"]==TOTAL+6 and sr["v15_sem_prologue_plus1"]["total_ir"]==TOTAL+6 and sr["v15_sem_aux_1_per256e"]["claim_c6"]==86832995)
    check("ledger/v15_tablebuild_primary_rate",prim["table_rate_exact"]==TB_RATE and prim["table_pairs_total"]==39406496739490760 and prim["tablebuild_production_rate"]==TB_RATE and prim["tablebuild_build_bound_ir"]==str(897503068597571080) and prim["tablebuild_rate_worst_n4096"]=="95678/4083")
    check("ledger/v12_reference",v12["claim_c6"]==86879558 and v12["total_ir"]==284696876340748397254285490722 and v12["exact_ub"].startswith("86.8795571311651789"))
    check("ledger/v11_reference",v11["claim_c6"]==87083544 and v11["total_ir"]==327935746356661026783083206759 and v11["exact_ub"].startswith("87.0835436371178908"))
    check("ledger/candidate_score_matches_submission",int(sub["claims"][0]["score"]["numerator"])==claim_num and int(sub["claims"][0]["score"]["denominator"])==claim_den and int(sub["claims"][0]["score"]["numerator"])*1000000==claim_c6*int(sub["claims"][0]["score"]["denominator"]))
    cr=led.core["candidate_rates"]
    check("ledger/api_guard_charged",prim["extra_root_ir"]==cr["api_guard_ir"]["typical_root_24coord"]==108 and prim["leaf_ir"]==Fraction(1152337,100) and prim["cyclo_ir"]==5118 and prim["kcm_ir"]==2326)
    check("ledger/emitted_profile_mode",prim["ntt_mode"]=="honest" and prim["field_mul_mont"]==394 and prof["v14_direct_emitted_profile"]["stage_model"]["R_stage"]=="555958316053374617/17592186044416" and prof["v14_direct_emitted_profile"]["non_ntt_buckets"]["table_sharing"]["pair_ir_primary"]==TB_RATE and prof["v14_direct_emitted_profile"]["non_ntt_buckets"]["table_sharing"]["production_build_emitted"] is True)
    check("ledger/exact_ub_D9_outward_200digit",not exact_ub_errors(prim),exact_ub_errors(prim))
    badub=dict(prim); badub["exact_ub"]=prim["exact_ub"][:-3]
    check("ledger/neg_D9_truncated_ub_rejected",bool(exact_ub_errors(badub)))
    mem=prim["memory"]
    check("ram/peak_node_2p63_514518",round(mem["peak_node_log2_ceil6"]*1e6)==63514518 and mem["fits_node_cap_2p64"])
    check("ram/peak_global_2p95_514518",round(mem["peak_global_log2_ceil6"]*1e6)==95514518 and mem["fits_global_cap_2p100"])
    check("preproc/self_contained_profile",prim["preproc"]["bsgs_step"]>0 and prim["preproc"]["preproc_run_log2_over_2000"]>78.6 and prim["preproc"]["preproc_total_log2_over_2000"]>79.2)
    km=json.loads((PKG/"kernels.json").read_text(encoding="ascii")); ka=json.loads((PKG/"kernel_audit.json").read_text(encoding="ascii"))
    items={}; scan_ok=True; hash_bad=[]; tot={"insns":0,"x18_lines":0,"ls64_ops":0,"ls64_x18_bad":0}
    for bp in sorted(PKG.glob("asm_bundle_*.json")):
        obj=json.loads(bp.read_text(encoding="ascii"))
        for it in obj["items"]:
            raw=lzma.decompress(base64.b85decode(it["b85"]))
            if len(raw)!=it["bytes"] or hashlib.sha256(raw).hexdigest()!=it["sha256"]: hash_bad.append(it["name"])
            if it["kind"].startswith("asm"):
                txt=raw.decode("ascii"); s=audit_derivations.scan_text(txt)
                if s!=it["scan"] or s["x18_lines"]!=0 or s["ls64_x18_bad"]!=0: scan_ok=False; hash_bad.append(it["name"]+":scan")
                for k in tot: tot[k]+=s[k]
            items[it["name"]]=(it,raw)
    raw_asm=sorted(n for n in names if n.endswith((".s",".S")))
    all_s="\n".join((PKG/n).read_text(encoding="ascii") for n in raw_asm)
    x18_lines=sum(1 for line in all_s.splitlines() for code in [line.split("//")[0]] if ".quad" not in code and re.search(r"\bx18\b",code))
    for n in raw_asm:
        s=audit_derivations.scan_text((PKG/n).read_text(encoding="ascii"))
        for k in tot: tot[k]+=s[k]
    check("payload/raw_asm_scan",len(raw_asm)==3 and set(raw_asm)=={"canon_guard_wrap.s","kcm2326_kernel.s","radix8_kernel.S"} and x18_lines==0 and ls64_bad_blocks(all_s)==0 and ls64_bad_blocks("st64b x12, [x0]")==1,raw_asm)
    check("payload/bundle_integrity",not hash_bad,hash_bad[:5])
    check("payload/bundle_asm_scan_all",scan_ok and tot==km["scan_summary"]["combined_scan"] and tot["x18_lines"]==0 and tot["ls64_x18_bad"]==0 and tot["ls64_ops"]>12000 and len(km["scan_summary"]["bundle_asm_files"])==22,tot)
    known={"eval11_leaf6.S":"09b20cdeb76c4995c246199b19d80f1010f46d647994889afc35d89c8f56abc6","cyclo_clean.S":"9eba1c512e3d8acda5269aa35804963d429aaefab655d330401c59ed656a0ce8","poststruct.S":"0532573294952ede8c92944a55ddff8bc5bf3c901183f85a9a99c305027bc42d","prod_shave.S":"9a95cb0a0c60446a277be3673cf28dd2865d72059ec8e24b51d61d2141f1c8c2","eval11_leaf7.S":"ea9e6916bb2454d4b67124c099e1dfa224396924fc5d3536edaadadbd4e0913a","eval11_leaf10.S":"3579f1397e0067f280f6cb87f35697d657fcff1932e24b0c92fafd0931875f4b","hy.S":"b5a1ae0d085982949857b9543be6f7a5358e120cd4815d28889b82da52418c5b","bound.S":"2904e063de15344a906fe028be244a55e532d678ed78f248bcbfac90eb561b09","extra.S":"2db092f23c98a259acc73a76194806a8f811687cf4912a07cb02fceb7297f738","pointsoa_kernels.S":"615558ddbcfb3a20a7cf6c11e3a230f6c607884ad9e72285e5132b5d8838fe38","gap_kernels_actual.S":"ca3745bf62c087dc41da7e4f08eb5e3c2682e013b97d3bee7f0d90adaaa3feda","kcm2358_kernel.S":"98445f9c3d8dab282ce280440dd3bd4b211ce69d380b67411a3d29d0451161e0","r8overhead_hy.S":"d4c47bb71c0453005fdc04946597d5b66ab1b7a4a90c3d8767fc64f95bed4134","tablebuild_prod_tbF.S":"f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889"}
    check("payload/known_asm_hashes",all(n in items and items[n][0]["sha256"]==h for n,h in known.items()) and items["tablebuild_prod_tbgenF.py"][0]["sha256"]=="8e96c73440343e8c01003d85c21843545578f50984f3f357309eb0d6820e8444" and items["tablebuild_prod_emuF.py"][0]["sha256"]=="d3b9e7722c6cc2f6417b650aaa168a8cdbc48f48db983447c20590d6407d5f78" and items["tablebuild_prod_summary.json"][0]["sha256"]==SUM_SHA)
    hsc_expected=[("hsc_row0_20000.raw","eded639d8e97c357473851cb30f407d9df5a3216799351b7e541ad4c3bd44e95",20000),("hsc_row1_3000.raw","502d60be2ec5d0c27c28343a5de9980ce354538ac4935f29dba949aff4c7624b",3000),("hsc_row2_12000.raw","3a39dba3f70daac27bb5766ebd010ca678f1a54bb65c8cb44118fccda1e365f1",12000),("hsc_row3_2500.raw","99b04ee6fb22a512bbf24a1d3b63ed2eef5ec694c98802ca73f5972c43374d1b",2500)]
    banned_hex=("0fc3"+"a781","a237"+"804a","63d9"+"8cbe","54ce"+"12a8","659c"+"5de8","2f1d"+"f763","31a4"+"ad4b")
    bad_scan_names=[fn for fn in names if not fn.startswith("asm_bundle_") and fn not in ("verify_package.py","audit_derivations.py","evidence.py")]
    all_files_text="".join((PKG/fn).read_text(encoding="ascii") for fn in bad_scan_names)
    check("payload/no_defective_EXTR_hashes_pinned",not any(b in all_files_text for b in banned_hex))
    check("payload/hsc_raw_items",all(n in items and items[n][0]["sha256"]==h and len(items[n][1])==ln for n,h,ln in hsc_expected))
    ev=km["emittedhybrid2_evidence"]
    check("payload/emittedhybrid2_evidence",ev["cases"]["N768"]["parity_pass"]==10 and ev["cases"]["N3072"]["parity_pass"]==10 and ev["cases"]["N4096"]["parity_pass"]==10 and ev["cases"]["N4096"]["all_in_ir_per_256e"]=="34315.21875" and ev["rate_model"]["preproc_ir_per_pair"]==8)
    check("payload/leaf10_evidence_D10_split",km["leaf10_evidence"]["dynamic_ir_max"]==11659 and km["leaf10_evidence"]["dynamic_ir_avg"]=="11523.37" and km["leaf10_evidence"]["parity_vectors"]==600 and km["leaf10_evidence"]["static_insns"]==13012 and km["leaf10_evidence"]["poststruct_integrated"] is True and not leaf10_errors(km),leaf10_errors(km))
    badle=json.loads(json.dumps(km)); badle["leaf10_evidence"].pop("extra_vectors",None)
    check("payload/neg_D10_missing_split_rejected",bool(leaf10_errors(badle)))
    check("payload/stage_evidence_leaf6_leaf7",km["leaf6_evidence"]["dynamic_ir_max"]==11889 and km["leaf6_evidence"]["static_insns"]==13242 and km["poststruct_prodshave_evidence"]["prod_shave"]["dynamic_ir_avg"]==6849.44 and km["poststruct_prodshave_evidence"]["integrate4_leaf7"]["dynamic_ir_avg"]==11607.37)
    check("payload/poststruct_prodshave_evidence",km["poststruct_prodshave_evidence"]["poststruct"]["static_dynamic_ir"]==2335 and "INTEGRATED into leaf10" in km["poststruct_prodshave_evidence"]["poststruct_integration"])
    tbe=km["tablebuild_evidence"]["measured"]; tbp=km["tablebuild_prod_evidence"]
    summ_j=json.loads(items["tablebuild_prod_summary.json"][1].decode())
    meta_j=json.loads(items["tablebuild_prod_meta.json"][1].decode()); ex_j=json.loads(items["tablebuild_prod_exact_ir.json"][1].decode())
    sum_parts=ex_j["production_full"]["prologue"]+ex_j["production_full"]["epilogue"]+sum(s["pre"]+s["stage_ir"] for s in ex_j["production_full"]["stages"])
    prod_rate=Fraction(ex_j["production_total_ir_all10_bothdirs"],ex_j["pairs_all10_bothdirs"])
    par=json.loads(items["tablebuild_prod_parity_3072_all.json"][1].decode()); rowsj=json.loads(items["tablebuild_prod_rows_all.json"][1].decode()); stagesj=json.loads(items["tablebuild_prod_stages_all.json"][1].decode())
    check("payload/tablebuild_prod_evidence",tbe["production_build_emitted"] is True and tbe["production_inventory_ready"] is True and tbe["primary_table_rate"]==TB_RATE and tbe["primary_table_bound_ir"]==897503068597571080 and tbp["tbF_S_sha256"]=="f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889" and tbp["tbF_o_sha256"]=="e8e4aaf6bdac3e765e438d747bf29cb17b02c13cf18b1fcaf23561a32ab4a6ac" and items["tablebuild_prod_tbF.S"][0]["sha256"]=="f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889" and items["tablebuild_prod_tbF.o"][0]["sha256"]=="e8e4aaf6bdac3e765e438d747bf29cb17b02c13cf18b1fcaf23561a32ab4a6ac" and tbp["production_total_ir_all10_bothdirs"]==897503068597571080 and tbp["pairs_all10_bothdirs"]==39406496739490760 and tbp["ir_per_pair_exact"]==TB_RATE)
    check("payload/tablebuild_prod_embedded_arithmetic",meta_j["asm_sha256"]=="f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889" and meta_j["PLEN"]==1688849860263936 and meta_j["F"]==[6]+[8]*16 and len(ex_j["production_full"]["stages"])==17 and sum_parts==ex_j["production_total_ir_per_dir"]==44875153429878554 and ex_j["production_total_ir_all10_bothdirs"]==ex_j["production_total_ir_per_dir"]*20==897503068597571080 and ex_j["pairs_all10_bothdirs"]==39406496739490760 and prod_rate==Fraction(TB_RATE) and par["all_parity"] is True and len(par["cases"])==10 and all(c["parity_byte_exact"] and c["fwd_ir"]==81880 and c["inv_ir"]==81880 for c in par["cases"]) and rowsj["all_parity"] is True and rowsj["checks"]==1897 and rowsj["bad"]==0 and stagesj["all_parity"] is True and len(stagesj["cases"])==80)
    sd=summary_drift_errors(summ_j,items)
    check("payload/tablebuild_prod_summary_file_hashes_no_drift",not sd and items["tablebuild_prod_summary.json"][0]["sha256"]==SUM_SHA and meta_j.get("summary_sha256") in (None,SUM_SHA),sd)
    sb1=json.loads(json.dumps(summ_j)); sb1["file_hashes"]["work/parity_3072_all.json"]="f8b12a940a3d91736e7551b8a59e3a55735975b7ab685c81832a6c78ffbb24ce"
    sb2=json.loads(json.dumps(summ_j)); sb2["file_hashes"]["work/stages_all.json"]="7a1de720cbadc0b8577e3ec1999529eaa29e33ce6037bb4c63cb62a8c36f1f1a"
    check("payload/neg_D14_summary_file_hashes_mutation_rejected",bool(summary_drift_errors(sb1,items)) and bool(summary_drift_errors(sb2,items)))
    check("payload/r8overhead_tablebuild_stageexactint",km["r8overhead_evidence"]["measured"]["R6_max"]=="238573/96" and km["r8overhead_evidence"]["measured"]["R8_max"]=="240151/128" and km["r8overhead_evidence"]["measured"]["all_parity_canonical_signed64"] is True and km["r8overhead_evidence"]["measured"]["hy_o_sha256"]=="7bc8e5432b26dadd5b53b1ea906e08a196ac12b36844e62ced264530def2cfc3" and "DO-NOT-CITE" in km["tablebuild_evidence"]["measured"]["historical_h2"]["status"] and "NOT pinned" in km["tablebuild_evidence"]["measured"]["historical_h2"]["status"] and km["stageexactint_evidence"]["data"]["verdict"].startswith("audit_integrated 740 checks PASS") and km["profile23_buckets_evidence"]["opt_row"]["claim_c6"]==86832965 and "DNC" in km["r8overhead_evidence"]["status"])
    check("payload/D11_derive_buckets_absent_inputs_documented",km["profile23_buckets_evidence"]["derive_buckets_standalone_runnable"] is False and "absent inputs" in km["profile23_buckets_evidence"]["derive_buckets_inputs_note"] and "audit_derivations" in km["profile23_buckets_evidence"]["derive_buckets_inputs_note"])
    check("payload/hsc_compact_evidence",km["hsc_compact_evidence"]["trials_total"]==37500 and km["hsc_compact_evidence"]["rows"]==4 and km["hsc_compact_evidence"]["primary_eta"]=="990/1000" and km["hsc_compact_evidence"]["sensitivity_eta"]=="985/1000" and abs(km["hsc_compact_evidence"]["fit_combined"]["margins_sigma"]["0.99"]-2.6108198024)<1e-9 and abs(km["hsc_compact_evidence"]["fit_combined"]["margins_sigma"]["0.985"]-3.0289242227)<1e-9)
    hyo_item=items["r8overhead_hy.o.b64"][0]; hyo_raw=base64.b64decode(items["r8overhead_hy.o.b64"][1])
    check("payload/hy_o_embedded_hash",hashlib.sha256(hyo_raw).hexdigest()=="7bc8e5432b26dadd5b53b1ea906e08a196ac12b36844e62ced264530def2cfc3" and hyo_item.get("decoded_sha256")=="7bc8e5432b26dadd5b53b1ea906e08a196ac12b36844e62ced264530def2cfc3")
    check("payload/dnc_rows_flagged",km["dnc_corrected_rows"]["gapclose"]["corrected_boundary_x10_claim_c6"]==86865716 and "DO-NOT-CITE" in km["dnc_corrected_rows"]["gapclose"]["status"] and km["dnc_corrected_rows"]["layoutopt"]["corrected_conservative_claim_c6"]==86861937 and km["dnc_corrected_rows"]["layoutsafe"]["corrected_claim_c6"]==86879332 and "DO-NOT-CITE" in km["dnc_corrected_rows"]["fused_rows"]["status"] and km["dnc_corrected_rows"]["r4x4_spurious"]["claim_c6"]==86549771 and km["dnc_corrected_rows"]["trustedledger"]["report_primary_claim_c6"]==87606532 and "DNC" in km["candidate_ledger_primary"]["status"] and "DO-NOT-CITE" in km["dnc_corrected_rows"]["stageexact_old_io"]["status"])
    d8=d8_metadata_errors(ka,claim_c6)
    check("metadata/status_v15_D8",C["status"]==ka["status"]==km["status"]==STATUS and not d8 and ka["rates_and_steps"]["claim_c6"]==claim_c6 and ka["rates_and_steps"]["total_ir"]==prim["total_ir"] and ka["rates_and_steps"]["exact_ub"]==prim["exact_ub"] and ka["rates_and_steps"]["buckets_postgate_components"]==prim["components"] and ka["v15_primary"]["claim_c6"]==CLAIM and ka["v14_primary"]["claim_c6"]==86831013 and ka["rates_and_steps"]["historical_v14_primary"]["claim_c6"]==86831013 and ka["rates_and_steps"]["historical_v11_primary"]["claim_c6"]==87083544 and ka["static_counts"]["kcm"]["static_insns_main"]==2326 and ka["static_counts"]["leaf10"]["static_insns"]==13012,d8)
    ka_bad=json.loads(json.dumps(ka)); ka_bad["ntt_artifacts"]["primary_claim_c6"]=86847787
    ka_bad2=json.loads(json.dumps(ka)); ka_bad2["preproc_and_memory"]["tablebuild_status"]="not ready at build; 640 Ir/pair ceiling retained"
    ka_bad3=json.loads(json.dumps(ka)); ka_bad3["disclosures"].append("v13_tablebuild_partial_H2_only_production_640_ceiling_retained")
    check("metadata/neg_D8_mutations_rejected",bool(d8_metadata_errors(ka_bad,claim_c6)) and bool(d8_metadata_errors(ka_bad2,claim_c6)) and bool(d8_metadata_errors(ka_bad3,claim_c6)))
    d8r=d8_residual_errors(C,ka,km)
    check("metadata/status_v15_D8_residual_no_stale",not d8r,d8r)
    def _mr(c=None,k=None,k2=None): return bool(d8_residual_errors(C if c is None else c,ka if k is None else k,km if k2 is None else k2))
    c1=json.loads(json.dumps(C)); c1["candidate_rates"]["primary_claim_c6"]=86847787; c1["candidate_rates"]["primary_total_ir"]=0
    c2=json.loads(json.dumps(C)); c2["profile_derivations"]["v14_direct_emitted_profile"]["table"]["tablebuild_status"]="production F=[6]+[8]*16 build NOT emitted; worst 95678/4083"
    c3=json.loads(json.dumps(C)); c3["profile_derivations"]["v14_direct_emitted_profile"]["profile23_buckets"]["labels"]="OPT primary 86831013; production build not emitted"
    k1=json.loads(json.dumps(ka)); k1["note"]="V14 primary; production F=[6]+[8]*16 tablebuild not emitted"
    k2=json.loads(json.dumps(ka)); k2["labels"]["conditional"]="production tablebuild NOT emitted (H2 partial)"
    k3=json.loads(json.dumps(ka)); k3["labels"]["proven"]="emitted H2 tablebuilder 60/60 byte parity"
    k4=json.loads(json.dumps(ka)); k4["tablebuild_evidence"]["measured"]["production_build_emitted"]=False
    k5=json.loads(json.dumps(ka)); k5["rates_and_steps"]["profile_source"]="measured emitted tablebuild rate 95678/4083 on production inventory"
    k6=json.loads(json.dumps(ka)); k6["rates_and_steps"]["rates_primary"]["table_rate_worst"]="95678/4083"
    k7=json.loads(json.dumps(ka)); k7["profile23_buckets_evidence"]["opt_row"]["claim_c6"]=86831013
    k8=json.loads(json.dumps(ka)); k8["profile_geometry_blocker"]["preproc_pair_ir"]="640"
    k9=json.loads(json.dumps(ka)); k9["profile_geometry_blocker"]["v14_non_ntt_buckets"]["table_sharing"]["pair_ir_primary"]="95678/4083"
    k10=json.loads(json.dumps(ka)); k10["profile_geometry_blocker"]["note"]="640 Ir/pair ceiling; production build NOT emitted"
    km1=json.loads(json.dumps(km)); km1["profile23_buckets_evidence"]["base_verification"]["note"]="OPT primary is 86831013"
    km2=json.loads(json.dumps(km)); km2["conditional_rows"]["v13_profile23_buckets_opt_leaf10avg"]["status"]="V14 PRIMARY OPT+tablebuild rate 95678/4083; production tablebuild not emitted"
    check("metadata/neg_D8_residual_mutations_rejected",all([_mr(c=c1),_mr(c=c2),_mr(c=c3),_mr(k=k1),_mr(k=k2),_mr(k=k3),_mr(k=k4),_mr(k=k5),_mr(k=k6),_mr(k=k7),_mr(k=k8),_mr(k=k9),_mr(k=k10),_mr(k2=km1),_mr(k2=km2)]))
    proof=(PKG/"proof.md").read_text(encoding="ascii"); pa=(PKG/"proof_algo.md").read_text(encoding="ascii"); pl=(PKG/"proof_ledger.md").read_text(encoding="ascii")
    pe=proof_tablebuild_errors(proof,items,km["scan_summary"]["combined_scan"])
    check("docs/proof_tablebuild_hashes_scans",not pe,pe)
    pb1=proof.replace("a1dc8a182300e5378c76bde93d794b0c7d73bb469b9827f386b914c5a9e7e6a7","0c43ac0e27be83348aaed5ddb92d3746279c88cd8e6040a85092dc2ad1ebd38a")
    pb2=proof.replace("201,063","204,934")
    pb3=proof.replace("13,006","13,027")
    check("docs/neg_D13_proof_mutations_rejected",bool(proof_tablebuild_errors(pb1,items,km["scan_summary"]["combined_scan"])) and bool(proof_tablebuild_errors(pb2,items,km["scan_summary"]["combined_scan"])) and bool(proof_tablebuild_errors(pb3,items,km["scan_summary"]["combined_scan"])))
    check("docs/proofs_present",all(x in proof for x in ("V15","86.832965","86832965",UB,"DO-NOT-CITE","V8/V9/V10/V11/V12/V13/V14","proof_algo.md","proof_ledger.md","audit_derivations.py","kernel_audit.json","kcm2326_kernel.s","cyclo_clean.S","eval11_leaf10.S","r8overhead","tablebuild_prod","22437576714939277/985162418487269","990/1000","985/1000","12856","D8","D9","D10","D11")) and "V15" in pa and "V15" in pl and "Pre-run randomized acceptance gate" in pa and all(len((PKG/fn).read_bytes())<=65536 for fn in ("proof.md","proof_algo.md","proof_ledger.md")))
    check("docs/no_external_refs",not any(b in t for t in (proof,pa,pl,json.dumps(ka),json.dumps(km)) for b in ("PASS-with-defects","SUBMISSION-READY: YES","8cc25940","reports/cr-","agents/cr-")),"strict scan of proofs/metadata")
    ext_bad=[]
    for tname,t in (("proof",proof),("proof_algo",pa),("proof_ledger",pl),("kernel_audit",json.dumps(ka)),("kernels",json.dumps(km))):
        for b in ("reports/cr-","agents/cr-","PASS-with-defects","SUBMISSION-READY: YES"):
            if b in t: ext_bad.append((tname,b))
    check("docs/no_external_evidence_paths",not ext_bad,ext_bad[:5])
    audit=audit_derivations.run_checks()
    check("audit/all_ok",audit.get("all_ok") is True,[k for k,v in audit.get("checks",{}).items() if not v])
    check("audit/hsc_compact_raw_support",audit["checks"].get("hsc_compact_raw_support") is True and audit.get("hsc_summary",{}).get("trials")==37500 and audit.get("hsc_summary",{}).get("rows")==4,audit.get("hsc_summary"))
    check("audit/tablebuild_prod_exact",audit["checks"].get("tablebuild_prod_evidence") is True and audit["checks"].get("tablebuild_prod_arithmetic") is True)
    check("audit/v15_d8_no_stale_metadata",audit["checks"].get("v15_no_stale_metadata") is True)
    cli=subprocess.run([sys.executable,"-I","-B",str(PKG/"ledger.py"),"--leaf","14000","--cyclo","7000","--kcm","4400","--generic","5000","--untw","4000","--base","4000"],capture_output=True,text=True,timeout=25)
    check("ledger/parametric_cli_interface",cli.returncode==0 and "SELECTED 14000 7000 4400" in cli.stdout and "88.125489" in cli.stdout,cli.stdout[-160:])
    bad=[c for c in CHECKS if not c["ok"]]
    out={"schema":"cr-slim17-payload/verify-v15-opt-prodtablebuild-exact17-emittedhybrid3io-hsc990-leaf10-cyclo5118-kcm2326","all_pass":not bad,"passed":len(CHECKS)-len(bad),"total":len(CHECKS),"package":{"files":len(files),"total_bytes":total,"max_file_bytes":max(s for _,s in sizes),"headroom_bytes":1048576-total},"claim":{"claim_c6":claim_c6,"fraction":f"{claim_num}/{claim_den}","total_ir":prim["total_ir"],"exact_ub":prim["exact_ub"],"status":"CONDITIONAL/model-relative AND DNC for top/submission acceptance"},"status":"V15 BEST4 PRODUCTION-TABLEBUILD EXACT17-STAGE OPT HSC-ETA990 EMITTEDHYBRID3-IO LEAF10 CYCLO5118 KCM2326 SCAFFOLD (NOT A SUBMISSION)","failed":bad,"checks":CHECKS}
    print(json.dumps(out,indent=2,sort_keys=True)); raise SystemExit(1 if bad else 0)
if __name__=="__main__": main()
