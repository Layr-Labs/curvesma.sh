#!/usr/bin/env python3
"""V12 primary row: direct emitted-pipeline profile reconciled per cr-profile23-fix.
Best4 lshdag4 geometry/hazard + exact measured emittedhybrid2 stage/IO constants + exact
production table inventory at conservative 640 Ir/pair bound + leaf6 max 11889 (avg 11753.37)
+ cyclo5118 + KCM2326 + field394 + API guard 108 + eta497/500.
Exact Fraction/Decimal replay outside Lean; CONDITIONAL/model-relative and DNC for
top/submission acceptance (honest direct row is +0.026889 bit above unverified top at leaf6 max).
The older emittedhybrid2 mix-patch (tags1791/base0) projection row 86796355 is retained as
conditional/DNC projection in mix_projection_row(); v11 primary 87083544 via v10_primary.py.
"""
import copy, json, sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
HERE=Path(__file__).resolve().parent
if str(HERE) not in sys.path: sys.path.insert(0,str(HERE))
import ledger as L, v10_primary as V10
from ledger_prob import frac, frac_s, ceil_frac, ceil_micro, log2_ratio

# Direct emitted-profile constants (cr-profile23-fix exact measured worst-stage/per-call rates)
R6=Fraction(82245,32); R8=Fraction(7951,4)
CMQ=Fraction(14215,3072); PACK=Fraction(16927,6144); PW=Fraction(6481,384); PERM=Fraction(7705,6144)
FOLD16=Fraction(55,8); SCALE=Fraction(7425,2048); UNPACK=Fraction(721,192); CANON=Fraction(26503,3072)
PREPROC_PAIR_IR=Fraction(640)
PAIRS_TOTAL=39406496739490760
PREPROC_TABLE_IR=PAIRS_TOTAL*PREPROC_PAIR_IR
TABLE_BYTES=PAIRS_TOTAL*16

# Emittedhybrid2 mix-patch projection constants (conditional/DNC optimistic row)
EMIT_TAGS={k:Fraction(1791) for k in ("ct_bar","ct_nb_p","ct_nb_m","gs","ct_untw")}
EMIT_PATCH_MIX={"fwd12":Fraction(53,3),"inv12":Fraction(65,3),"dft6_3in":Fraction(14),"dft6_4in":Fraction(46,3),"idft6":Fraction(18),"fold":Fraction(2311,3072),"cmq_in":Fraction(14215,3072),"cmq_out":Fraction(26503,3072)}

EXPECT={
 "leaf_max":11889,"leaf_avg":"1175337/100","cyclo_ir":5118,"kcm_ir":2326,"field":394,"extra_root":108,
 "total_ir":284696876340748397254285490722,"exact_ub":'86.879557131165178991916991825569345455167820094790769436411780235537679718326986250533027701962148054067074372468335337319629363264453350953',"claim_c6":86879558,
 "p_run_floor9":0.999551873,"p_gate_floor9":0.390174848,"p_succ_floor9":0.390000001,
 "K_gate":132769620966804613167819284509279634400,
 "census_end":[264,49,4,154],"conj":[2,7,11,13,24,30,31,32],
 "avg_total_ir":284311249010015293454094437552,"avg_exact_ub":'86.877601648640167737609591195740303109229177077615163526970151174823360814732134209918411544757407066984327628744594444579972103452885995324',"avg_claim_c6":86877602,
 "mix_proj_total":268742447770131320613162512381,"mix_proj_ub":'86.796354679568228039684743121395240782142164521865739314369753241620490114989174019217735695217809870447996491861115672871364414912910153113',"mix_proj_claim":86796355,
 "mix_proj_avg_total":268356820439398216812971459212,"mix_proj_avg_claim":86794284,
}

def direct_row(leaf=11889, cyclo=5118, kcm=2326, table_per_node=False):
    cl=L.CleanLedger(); g=cl.geom; N=g.N
    ntt=Fraction(10)*Fraction(N,256)*(R6+16*R8)
    FWD=ntt+Fraction(10)*N*(CMQ+PACK)
    INV=ntt+Fraction(10)*N*(PW+PERM+FOLD16+SCALE+UNPACK+CANON)
    old=L.transform_instructions; L.transform_instructions=lambda *a,**k:(FWD,INV)
    try: r=V10._eval(V10.CAND,kcm,leaf=Fraction(leaf),cyclo=cyclo,field=394,extra_root=108)
    finally: L.transform_instructions=old
    b={k:frac(v) for k,v in r["buckets"].items()}
    table_ir=PREPROC_TABLE_IR*(int(cl.core["constants"]["P_proc"]) if table_per_node else 1)
    b["emitted_table_preproc_bound"]=Fraction(table_ir)
    pg=frac(r["p_gate"]); setup=int(cl.core["constants"]["setup_ir"]); sb=sum(b.values(),Fraction(0))
    total=ceil_frac(pg*sb+setup+16)+108
    l2=log2_ratio(total,2000,140); c6=ceil_micro(l2)
    comps={k:int(ceil_frac(pg*v)) for k,v in b.items()}
    recon=total-sum(comps.values()); comps["emitted_table_preproc_bound"]+=recon
    out=dict(r)
    out.update({
      "profile":"v12_direct_emitted_profile_leaf6_cyclo5118_kcm2326_best4",
      "leaf_ir":Fraction(leaf),"leaf_max_ir":11889,"leaf_avg":"1175337/100",
      "fwd_ir":frac_s(FWD),"inv_ir":frac_s(INV),
      "table_preproc_ir":str(table_ir),"preproc_pair_ir":str(PREPROC_PAIR_IR),
      "table_pairs_total":PAIRS_TOTAL,"table_bytes":TABLE_BYTES,
      "buckets":{k:frac_s(v) for k,v in b.items()},"sum_buckets":frac_s(sb),
      "components":comps,"component_rounding_reconcile_ir":recon,
      "component_formula":"ceil(p_gate*b_i) for all buckets incl emitted_table_preproc_bound; preproc reconciles setup_ir+16+extra_root_ir+ceil_of_sum_reconcile; sum(components)==total_ir",
      "total_ir":total,"exact_ub":str(l2),"claim_c6":c6,
      "certify_claim_c6":bool(Decimal(c6)/Decimal(1000000)>=l2 and Decimal(c6-1)/Decimal(1000000)<l2),
      "certify_claim_c6_minus_1":bool(Decimal(c6-1)/Decimal(1000000)>=l2),
      "status":"V12 primary direct emitted-profile conditional/model-relative AND DNC for top/submission acceptance (leaf6 max leaf11889 row is above unverified top; production P_len stages extrapolated from N<=4096; mirror table sharing conditional; public/top UNVERIFIED)",
      "labels":"exact Fraction/Decimal replay PROVEN outside Lean at cited model scope; direct emitted profile measured-rate constants PROVEN at emulated/tested N<=4096; production extrapolation/mirror-table sharing/leaf6 range/H-SC/other buckets CONDITIONAL; top/public UNVERIFIED; no submission",
    })
    out["K_minimal"]=bool(frac(r["p_succ"])>=frac(f"{cl.prob.target.numerator}/{cl.prob.target.denominator}") if False else r["K_minimal"])
    return out

def _mix_projection_eval(cand, leaf, cyclo=5118, kcm=2326):
    oldb=dict(L._BASE_RATE_256); oldt=dict(L._TAG_RATE_256); oldp=copy.deepcopy(L.PROFILE["transforms"])
    try:
        L._BASE_RATE_256={k:Fraction(0) for k in L._BASE_NAMES}
        L._TAG_RATE_256=dict(EMIT_TAGS)
        for k,v in EMIT_PATCH_MIX.items(): L.PROFILE["transforms"][k]["rate_per_e"]=str(v)
        return V10._eval(cand,kcm,leaf=Fraction(leaf),cyclo=cyclo,field=394,extra_root=108)
    finally:
        L._BASE_RATE_256=oldb; L._TAG_RATE_256=oldt; L.PROFILE["transforms"]=oldp

def mix_projection_row(leaf=11889, cyclo=5118, kcm=2326):
    r=_mix_projection_eval(V10.CAND,leaf,cyclo,kcm)
    r["status"]="CONDITIONAL/DNC projection only: emittedhybrid2 mix-patch tags1791/base0; audit D1-D2 show non-conservative tag calibration and cmq/fold stage-semantics mismatch; superseded for primary by direct_row"
    return r

def primary_row():
    r=direct_row(EXPECT["leaf_max"])
    assert r["total_ir"]==EXPECT["total_ir"],(r["total_ir"],EXPECT["total_ir"])
    assert r["exact_ub"]==EXPECT["exact_ub"]
    assert r["claim_c6"]==EXPECT["claim_c6"]
    assert r["K_gate"]==EXPECT["K_gate"]
    assert int(r["leaf_ir"])==EXPECT["leaf_max"] and r["cyclo_ir"]==5118 and r["kcm_ir"]==2326
    assert int(frac(r["p_run"])*10**9)/1e9==EXPECT["p_run_floor9"]
    assert int(frac(r["p_gate"])*10**9)/1e9==EXPECT["p_gate_floor9"]
    assert int(frac(r["p_succ"])*10**9)/1e9==EXPECT["p_succ_floor9"]
    assert r["census_end"]==EXPECT["census_end"] and r["conj"]==EXPECT["conj"]
    assert sum(int(v) for v in r["components"].values())==r["total_ir"]
    return r

def avg_row():
    r=direct_row(Fraction(1175337,100))
    assert r["total_ir"]==EXPECT["avg_total_ir"]
    assert r["exact_ub"]==EXPECT["avg_exact_ub"]
    assert r["claim_c6"]==EXPECT["avg_claim_c6"]
    return r

def sensitivity_rows():
    out={}
    for name,leaf in (("direct_leaf6_max_11889",11889),("direct_leaf6_avg_1175337_100",Fraction(1175337,100)),
                      ("direct_leaf7_avg_1160737_100",Fraction(1160737,100)),("direct_leaf7_max_11743",11743),
                      ("direct_threshold_leaf_10040",10040),("direct_leaf14486_reference",14486)):
        r=direct_row(Fraction(leaf))
        out[name]={"leaf":str(leaf),"total_ir":r["total_ir"],"exact_ub":r["exact_ub"],"claim_c6":r["claim_c6"],"delta_claim_c6_vs_top":r["claim_c6"]-86852669}
    for name,leaf in (("mix_projection_leaf6_max_11889",11889),("mix_projection_leaf6_avg_1175337_100",Fraction(1175337,100))):
        r=_mix_projection_eval(V10.CAND,leaf)
        out[name]={"leaf":str(leaf),"total_ir":r["total_ir"],"exact_ub":r["exact_ub"],"claim_c6":r["claim_c6"],"status":"CONDITIONAL/DNC projection"}
    return out

if __name__=="__main__":
    r=primary_row()
    print(json.dumps({k:r[k] for k in ("leaf_ir","cyclo_ir","kcm_ir","total_ir","exact_ub","claim_c6","K_gate","status")},default=str))
    print('SELECTED_V12', int(r["leaf_ir"]), r["cyclo_ir"], r["kcm_ir"], r["total_ir"], r["exact_ub"][:24], r["claim_c6"])
