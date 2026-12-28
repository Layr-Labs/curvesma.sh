#!/usr/bin/env python3
"""V15 primary row: package_v15 with production F=[6]+[8]*16 emitted tablebuild
(cr-ntt23-tablebuild-prod COMPLETE: hardware-faithful corrected tbF.S sha256 f5e1b67f...; exact measured
897503068597571080 Ir over all-10-primes both directions 39406496739490760 pairs
= 22437576714939277/985162418487269 = 22.775510204086448 Ir/pair) + own
raw-supported H-SC eta=990/1000 primary (compact 4-row/37,500-trial raw support
decoded/verified in audit_derivations; eta=985/1000 sensitivity; eta=994
historical DNC reference) + OPT self-contained non-NTT buckets + audited exact
17-stage fast addendum + real emittedhybrid3 IO + leaf10 reported avg 11523.37
(388 main/212 extra/600 split) + best4 DAG + cyclo5118 + KCM2326 + field394 +
API guard 108. Exact Fraction/Decimal replay outside Lean.
Labels: exact stage model + emitted H3/tablebuild-prod measurements + exact
bucket/table arithmetic + compact raw-support replay = PROVEN outside Lean at
cited emulator/model scope; shared global table, OPT semantic premises
(crt20 asm layout/Tab3, 3-word key, local conjugation fusion, prologue/route
model pins, aux_stream=0), production P_len extrapolation/no native LS64,
H-SC(990/1000) empirical = CONDITIONAL/model-relative; all rows DNC for
top/submission acceptance; NOT A SUBMISSION; no top-beat claim.
"""
import json, sys
from decimal import Decimal, localcontext, ROUND_CEILING
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
HERE=Path(__file__).resolve().parent
if str(HERE) not in sys.path: sys.path.insert(0,str(HERE))
import ledger as L, v10_primary as V10
from ledger_prob import frac, frac_s, ceil_frac, ceil_micro

# ---- exact production stage model (cr-audit23-stageexact r8overhead addendum) ----
PLEN=6*8**16
def cost_r8(variant,P,cnt):
    if cnt<=0 or P<=0: return 0
    if P==1: return (43 + 469*cnt) if variant=='tw' else (34 + 372*cnt)
    if P==6: return (35 + 2797*cnt) if variant=='tw' else (34 + 2122*cnt)
    if variant=='tw':
        if P%4==0: return 35 + cnt*(30 + 463*P)
        return 35 + cnt*(31 + 466*P)
    if P%4==0: return 34 + cnt*(21 + 347*P)
    return 34 + cnt*(22 + 350*P)
def cost_r6(variant,P,cnt):
    if cnt<=0 or P<=0: return 0
    if P==1: return (39 + 466*cnt) if variant=='tw' else (39 + 330*cnt)
    if variant=='tw': return 29 + cnt*(16 + 466*P)
    return 29 + cnt*(15 + 331*P)
def production_stage_table():
    F=[6]+[8]*16; rows=[]
    for l in range(17):
        P=1
        for f in F[:l]: P*=f
        r=F[l]; M=PLEN//(P*r); n0=6*(M-1)//7
        f=cost_r8 if r==8 else cost_r6
        untw=f('untw',P,1); left=n0; right=M-1-n0
        twl=f('tw',P,left) if left>0 else 0
        twr=f('tw',P,right) if right>0 else 0
        cost=untw+twl+twr
        rows.append({'level':l,'r':r,'P':P,'M':M,'n0':n0,'buffer_ir':cost,
                     'rate_per_256e':frac_s(Fraction(cost*32,PLEN)),
                     'rate_float':float(Fraction(cost*32,PLEN))})
    return rows
STAGE_ROWS=production_stage_table()
R_STAGE=sum((Fraction(r['buffer_ir']*32,PLEN) for r in STAGE_ROWS),Fraction(0))
assert R_STAGE==Fraction(555958316053374617,17592186044416)
STAGE=frac_s(R_STAGE)

# ---- high precision Decimal outward UB (fixes audit D9; 200 decimal digits ceiling, verified at prec 500) ----
def log2_hp(num,den=2000,prec=280):
    with localcontext() as box:
        box.prec=prec
        v=(Decimal(num).ln()-Decimal(den).ln())/Decimal(2).ln()
        q=Decimal(1).scaleb(-200)
        return v, str(v.quantize(q,rounding=ROUND_CEILING))
def show_ub(num):
    return log2_hp(num)[1]

# ---- real emittedhybrid3 extra-stage rates (per single-array element) ----
CMQ_IN=Fraction(97565,6144); INPUT_PERM=Fraction(7705,6144); PW=Fraction(6481,384)
PERM=Fraction(7705,6144); FOLD_E=Fraction(69923,6144); SCALE=Fraction(7425,2048)
UNPACK=Fraction(721,192); CANON=Fraction(26503,3072)
CMQ_OLD=Fraction(14215,3072); PACK_OLD=Fraction(16927,6144); FOLD_OLD=Fraction(55,8)
PAIRS_TOTAL=39406496739490760
PAD_PAIRS=804214219172980
TABLE_RATE_CEILING=Fraction(640)                # historical V13 sensitivity only
TABLEBUILD_RATE_H2=Fraction(95678,4083)         # historical V14 H2 numeric reference only; upstream H2 ASM defective EXTR, hashes NOT pinned
TABLEBUILD_RATE_PROD=Fraction(22437576714939277,985162418487269)
TABLEBUILD_RATE=TABLEBUILD_RATE_PROD
TABLEBUILD_PROD_TOTAL_IR=897503068597571080
TABLEBUILD_PROD_PER_DIR_IR=44875153429878554
TABLEBUILD_PROD_PAIRS=39406496739490760
TABLEBUILD_PROD_META_SHA='a1dc8a182300e5378c76bde93d794b0c7d73bb469b9827f386b914c5a9e7e6a7'
TABLEBUILD_PROD_OBJ_SHA='e8e4aaf6bdac3e765e438d747bf29cb17b02c13cf18b1fcaf23561a32ab4a6ac'
TABLEBUILD_RATES={'768':Fraction(37336,1766),'3072':Fraction(146316,7138),'4096':Fraction(95678,4083)}
assert TABLEBUILD_RATES['4096']==TABLEBUILD_RATE_H2
assert PAIRS_TOTAL*TABLEBUILD_RATE_PROD==Fraction(TABLEBUILD_PROD_TOTAL_IR)
assert TABLEBUILD_PROD_TOTAL_IR==20*TABLEBUILD_PROD_PER_DIR_IR
assert TABLEBUILD_PROD_PAIRS==PAIRS_TOTAL
TABLE_BYTES=PAIRS_TOTAL*16
PREPROC_PAIR_IR=TABLEBUILD_RATE_PROD
PREPROC_TABLE_IR=Fraction(TABLEBUILD_PROD_TOTAL_IR)
TABLEBUILD_BOUND_IR=ceil_frac(PREPROC_TABLE_IR)
EMITTED_H3_TABLE_BOUND_IR=54624000

eta_primary=Fraction(990,1000)
eta_985=Fraction(985,1000)
eta_994=Fraction(497,500)

cl=L.CleanLedger(); geom=cl.geom; N=geom.N; C=cl.core; c=C['constants']
STAGE_PART=Fraction(10)*Fraction(N,256)*R_STAGE
FWD_IR=STAGE_PART+Fraction(10)*N*(CMQ_IN+INPUT_PERM)
INV_IR=STAGE_PART+Fraction(10)*N*(PW+PERM+FOLD_E+SCALE+UNPACK+CANON)
assert FWD_IR.denominator==1 and INV_IR.denominator==1
FWD_IR=int(FWD_IR); INV_IR=int(INV_IR)
assert FWD_IR==30591432733008009054922997760 and INV_IR==36768536016841855650811084800
FWD_OLD=int(STAGE_PART+Fraction(10)*N*(CMQ_OLD+PACK_OLD))
INV_OLD=int(STAGE_PART+Fraction(10)*N*(PW+PERM+FOLD_OLD+SCALE+UNPACK+CANON))
assert FWD_OLD==28469449159846741152261734400 and INV_OLD==35788066481752252737430487040

CRT_BASE=Fraction(425,8); CRT_OPT=Fraction(317,16)
SHARD_BASE=Fraction(35,2); SHARD_OPT=Fraction(16)
CHAIN_BASE=Fraction(14); CHAIN_BASE_OPT=Fraction(23,4)
TAB3_RATE=Fraction(425,8)
TOP_CLAIM=86852669

EXPECT={
 "claim_c6":86832965,
 "total_ir":275649401315794338166601409334,
 "exact_ub":"86.83296493510783688887024480995750106882918765201613776390155287057232419999921582812130433789996689095194708433929216604058037906392206897927606957771346519681652279737946575532058243365532728732511765",
 "delta_c6":-19704,
 "leaf10_avg":"1152337/100","leaf10_max":11659,"leaf10_min":11200,
 "threshold_leaf":12856,"threshold_claim_c6":86852669,"threshold_plus1_claim_c6":86852684,
 "eta_primary":"990/1000","eta_985_claim_c6":86835419,"eta_994_historical_claim_c6":86831013,
 "leaf10max_total":276035192329408525631478332548,"leaf10max_claim_c6":86834983,
 "leaf10min_total":274729619675128391343792026934,"leaf10min_claim_c6":86828143,
 "leaf7avg_total":275888329644682205879380602518,"leaf7avg_claim_c6":86834215,
 "leaf7_11607_total":275887284316287464666424546291,"leaf7_11607_claim_c6":86834210,
 "leaf14486_total":284076268350432359250844750781,"leaf14486_claim_c6":86876409,
 "per_node_total":277153426379925356799756626191,"per_node_claim_c6":86840816,
 "zeroHSC_total":855412216810004997521154177411,"zeroHSC_claim_c6":88466751,
 "eta985_total":276118516645535725832795063469,
 "eta994_hist_total":275276578560390207708599366577,
}

@lru_cache(maxsize=None)
def eval_row(leaf=Fraction(1152337,100), mode='opt', table_rate=TABLEBUILD_RATE_PROD,
             table_per_node=False, eta=eta_primary, fwd_ir=None, inv_ir=None,
             crt_rate=None, shard_rate=None, chain_base=None, bpc_conj=None,
             aux_rate_256e=Fraction(0), route_extra_ir=0, prologue_extra_ir=0):
    fwd = FWD_IR if fwd_ir is None else int(fwd_ir)
    inv = INV_IR if inv_ir is None else int(inv_ir)
    old=L.transform_instructions
    L.transform_instructions=lambda *a,**k:(fwd,inv)
    try:
        r=V10._eval(V10.CAND,2326,eta=eta,leaf=leaf,cyclo=5118,field=394,extra_root=108)
    finally:
        L.transform_instructions=old
    eF=frac(r['eF']); eM=frac(r['eM']); eConj=frac(r['eConj']); ePrior=frac(r['ePrior'])
    tail=frac(r['tail_sum']); sqw=frac(r['sqr_weight']); mulw=frac(r['mul_weight'])
    d=geom.d; DS=geom.D_SURV; DI=geom.D_INS
    n_orb=d//12; root=3*leaf+1841; sqr=5118+94; mul=leaf+94
    leaf_cond=n_orb*((2+2*tail)*root+sqw*sqr+mulw*mul+eF*2326)
    rr=c['rates']
    fwd_route=20*((273*d+255)//256); inv_route=20*((273*DS+255)//256); conj_1v=20*((273*N+255)//256)
    if mode=='base':
        crt_base_c=CRT_BASE; shard_base_c=SHARD_BASE; chain_base_c=CHAIN_BASE; conj_base_c=True
    elif mode=='opt':
        crt_base_c=CRT_OPT; shard_base_c=SHARD_OPT; chain_base_c=CHAIN_BASE_OPT; conj_base_c=False
    else: raise KeyError(mode)
    cr = crt_base_c if crt_rate is None else Fraction(crt_rate)
    sh=shard_base_c if shard_rate is None else Fraction(shard_rate)
    ch=chain_base_c if chain_base is None else Fraction(chain_base)
    cj=conj_base_c if bpc_conj is None else bool(bpc_conj)
    crt=eM*DS*cr; shard=eM*DI*sh
    chain=eM*ch*DI+ePrior*cl.scan_rate
    bpc=eF*(fwd_route+route_extra_ir)+eM*(inv_route+route_extra_ir)+(eConj*conj_1v if cj else 0)
    rates={'crt':frac_s(cr),'shard':frac_s(sh),'chain_base':frac_s(ch),'include_conj':cj}
    pre=cl.honest_preproc(leaf,394,True); preproc=Fraction(int(pre['preproc_total_ir']))
    fwd_ntt=eF*Fraction(fwd); inv_ntt=eM*Fraction(inv)
    prologues=eF*Fraction(int(rr['fwd_pro'])+prologue_extra_ir)+eM*Fraction(int(rr['inv_pro'])+prologue_extra_ir)
    aux_stream=(eF+eM)*Fraction(10*N,256)*Fraction(aux_rate_256e)
    table_charge=Fraction(PAIRS_TOTAL)*table_rate*(int(c['P_proc']) if table_per_node else 1)
    buckets={'inv_ntt':inv_ntt,'fwd_ntt':fwd_ntt,'fwd_leaf':leaf_cond,'crt10_tab5':crt,
      'shard_route':shard,'bpc_route':bpc,'chain_hash':chain,'preproc':preproc,
      'prologues':prologues,'aux_stream':aux_stream,'emitted_table_preproc_bound':table_charge}
    sb=sum(buckets.values(),Fraction(0)); pg=frac(r['p_gate']); setup=int(c['setup_ir'])
    total=ceil_frac(pg*sb+setup+16)+int(r['extra_root_ir'])
    l2_hp,ex_ub=log2_hp(total)
    c6=ceil_micro(l2_hp)
    comps={k:int(ceil_frac(pg*v)) for k,v in buckets.items()}
    comps['emitted_table_preproc_bound']+=total-sum(comps.values())
    assert sum(comps.values())==total
    out=dict(r)
    out.update({
      "profile":"v15_opt_exact17_stage_emittedhybrid3_io_tablebuild_prod_leaf10_cyclo5118_kcm2326_best4_eta990",
      "mode":mode,"eta_primary":"990/1000","eta":"990/1000","eta_fraction":r["eta"],
      "leaf_ir":leaf,"leaf_max_ir":11659,"leaf_avg":"1152337/100",
      "fwd_ir":str(fwd),"inv_ir":str(inv),"stage_rate_256e":frac_s(R_STAGE),
      "table_preproc_ir":frac_s(table_charge),"preproc_pair_ir":frac_s(table_rate),
      "table_rate_exact":frac_s(table_rate),"table_pairs_total":PAIRS_TOTAL,
      "table_pairs_pad":PAD_PAIRS,"table_bytes":TABLE_BYTES,
      "tablebuild_rate_worst_n4096":frac_s(TABLEBUILD_RATE_H2),
      "tablebuild_h2_historical_status":"HISTORICAL numeric only; upstream H2 tb.S defective EXTR as filed; hashes NOT pinned; DNC",
      "tablebuild_prod_hardware_faithful_EXTR_fix":True,
      "tablebuild_production_rate":frac_s(TABLEBUILD_RATE_PROD),
      "tablebuild_production_total_ir":TABLEBUILD_PROD_TOTAL_IR,
      "tablebuild_build_bound_ir":str(ceil_frac(table_charge)),
      "io_constants":{"CMQ_IN":frac_s(CMQ_IN),"INPUT_PERM":frac_s(INPUT_PERM),"PW":frac_s(PW),
        "PERM":frac_s(PERM),"FOLD_COMB":frac_s(FOLD_E),"SCALE":frac_s(SCALE),
        "UNPACK":frac_s(UNPACK),"CANON":frac_s(CANON)},
      "rates":{**rates,'fwd_route':fwd_route+route_extra_ir,'inv_route':inv_route+route_extra_ir,
               'conj_1v':conj_1v,'scan_rate':frac_s(cl.scan_rate),'fwd_pro':int(rr['fwd_pro'])+prologue_extra_ir,
               'inv_pro':int(rr['inv_pro'])+prologue_extra_ir,'table_rate':frac_s(table_rate),
               'aux_rate_256e':frac_s(aux_rate_256e)},
      "buckets":{k:frac_s(v) for k,v in buckets.items()},"sum_buckets":frac_s(sb),
      "components":comps,"component_rounding_reconcile_ir":total-sum(comps.values()),
      "component_formula":"ceil(p_gate*b_i) for all buckets incl emitted_table_preproc_bound; emitted_table_preproc_bound reconciles ceil-of-sum; sum(components)==total_ir",
      "total_ir":total,"exact_ub":ex_ub,"exact_ub_digits":200,
      "exact_ub_method":"Decimal prec=280 ROUND_CEILING quantize 200 digits (outward upper bound; verified >= 500-digit replay)",
      "claim_c6":c6,
      "certify_claim_c6":bool(Decimal(c6)/Decimal(1000000)>=Decimal(ex_ub) and Decimal(c6-1)/Decimal(1000000)<l2_hp),
      "certify_claim_c6_minus_1":bool(Decimal(c6-1)/Decimal(1000000)>=l2_hp),
      "delta_claim_c6_vs_top":c6-TOP_CLAIM,
      "delta_bits_vs_top":str(l2_hp-Decimal('86.852669')),
      "status":"V15 primary: OPT buckets + exact17 fast stage + emittedhybrid3 real IO + production F=[6]+[8]*16 emitted tablebuild exact rate 22437576714939277/985162418487269 Ir/pair (897503068597571080 Ir all10 bothdirs) at leaf10 reported avg 11523.37 + own raw-supported H-SC eta=990/1000; CONDITIONAL/model-relative AND DNC for top/submission acceptance; NOT A SUBMISSION; no top-beat claim",
      "labels":"exact stage model + emitted H3/tablebuild-prod measurements + compact raw-support replay + Fraction/Decimal replay PROVEN outside Lean at emulated/tested scope; P_len extrapolation, shared table, OPT semantic premises, prologue/route pins, aux_stream=0, other buckets, H-SC(990/1000) CONDITIONAL; top/public UNVERIFIED; DNC top/submission; no submission",
    })
    out["K_minimal"]=bool(r["K_minimal"])
    return out

def primary_row():
    r=eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary)
    assert r["total_ir"]==EXPECT["total_ir"],(r["total_ir"],EXPECT["total_ir"])
    assert r["exact_ub"]==EXPECT["exact_ub"]
    assert r["claim_c6"]==EXPECT["claim_c6"] and r["delta_claim_c6_vs_top"]==EXPECT["delta_c6"]
    assert r["leaf_ir"]==Fraction(1152337,100) and r["cyclo_ir"]==5118 and r["kcm_ir"]==2326
    assert sum(int(v) for v in r["components"].values())==r["total_ir"]
    assert int(frac(r["p_run"])*10**9)/1e9==0.999551873
    assert int(frac(r["p_gate"])*10**9)/1e9==0.390174848
    assert int(frac(r["p_succ"])*10**9)/1e9==0.390000001
    assert r["K_gate"]==132769620966804613167819284509279634400 and r["K_minimal"]
    assert r["table_rate_exact"]=="22437576714939277/985162418487269"
    assert r["tablebuild_production_total_ir"]==897503068597571080
    assert r["eta"]=="990/1000"
    return r

def avg_row(): return primary_row()
def leaf14486_row():
    r=eval_row(14486,'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary)
    assert r["total_ir"]==EXPECT["leaf14486_total"] and r["claim_c6"]==EXPECT["leaf14486_claim_c6"]
    return r
def v14_reference_row():
    """Historical V14 OPT+H2-extrapolated tablebuild eta=994 row (86831013)."""
    r=eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_H2,False,eta=eta_994)
    assert r["claim_c6"]==86831013
    r=dict(r); r["status"]="HISTORICAL V14 reference (H2 extrapolated rate 95678/4083, eta=994/1000); superseded by V15 production tablebuild + eta=990/1000; DNC top/submission"
    return r
def base640_row(leaf=Fraction(1152337,100)):
    r=eval_row(leaf,'base',TABLE_RATE_CEILING,False,eta=eta_primary)
    r=dict(r); r["status"]="BASE conservative premises + historical 640 table ceiling, eta=990/1000; sensitivity/DNC"
    return r
def stageexact_reference_row(leaf):
    r=eval_row(leaf,'base',TABLE_RATE_CEILING,False,eta=eta_994,fwd_ir=FWD_OLD,inv_ir=INV_OLD)
    r=dict(r); r["status"]="DNC reference: old optimistic IO (cmq_center/fold16), eta=994 historical; superseded"
    return r

@lru_cache(maxsize=None)
def _sensitivity_rows():
    def row(r,status="CONDITIONAL/model-relative AND DNC top/submission"):
        if "DNC" not in status: status = status + "; DNC top/submission"
        return {"leaf":str(r["leaf_ir"]),"eta":r.get("eta"),"total_ir":r["total_ir"],"exact_ub":r["exact_ub"],
                "claim_c6":r["claim_c6"],"delta_claim_c6_vs_top":r["claim_c6"]-TOP_CLAIM,"status":status}
    out={}
    out["v15_primary_leaf10avg_1152337_100_eta990_prodTB"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary))
    out["v15_leaf10_max_11659"]=row(eval_row(11659,'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary))
    out["v15_leaf10_min_11200"]=row(eval_row(11200,'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary))
    out["v15_leaf7_11607"]=row(eval_row(11607,'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary))
    out["v15_leaf7_avg_1160737_100"]=row(eval_row(Fraction(1160737,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary))
    out["v15_leaf14486_fails"]=row(eval_row(14486,'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary),"FAILS top +0.023740 bit")
    out["v15_leaf14486_table_per_node"]=row(eval_row(14486,'opt',TABLEBUILD_RATE_PROD,True,eta=eta_primary),"shared-table residual sensitivity")
    out["v15_leaf10avg_table_per_node"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,True,eta=eta_primary),"shared-table residual sensitivity")
    out["v15_leaf10avg_eta985"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_985),"H-SC eta=985/1000 sensitivity (compact raw support +3.03 sigma)")
    out["v15_leaf10avg_eta994_historical"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_994),"H-SC eta=994/1000 historical marginal sensitivity (subset +2.28 sigma; NOT primary)")
    out["v15_leaf10avg_zeroHSC"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=Fraction(0)),"CONDITIONAL zero-HSC sensitivity FAILS top (eta=0)")
    out["v15_threshold_leaf_12856"]=row(eval_row(12856,'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary),"threshold under V15 OPT+prodTB eta990 (claim==top 86852669)")
    out["v15_threshold_plus1_12857"]=row(eval_row(12857,'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary),"FAILS top")
    out["v15_v14_historical_H2_eta994"]=row(v14_reference_row(),"HISTORICAL V14 reference (H2 extrapolation + eta994); DNC")
    # BASE conservative premises (all four OPT premises reverted) with production tablebuild + eta990
    out["v15_base_prodTB_leaf10avg_eta990"]=row(eval_row(Fraction(1152337,100),'base',TABLEBUILD_RATE_PROD,False,eta=eta_primary),"all OPT semantic premises reverted to BASE (crt 425/8, shard 35/2, chain 14, conj charged); shared prod table")
    out["v15_base640_leaf10avg_eta990"]=row(base640_row(),"BASE 640 historical power ceiling + eta990")
    out["v15_base_leaf14486_table_per_node_eta990"]=row(eval_row(14486,'base',TABLEBUILD_RATE_PROD,True,eta=eta_primary),"BASE per-node sensitivity")
    # single-premise reversions / model-pin tolerances
    out["v15_sem_crt_base_only"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary,crt_rate=CRT_BASE),"premise reverted: crt20 asm layout/Tab3 -> base 425/8")
    out["v15_sem_shard_base_only"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary,shard_rate=SHARD_BASE),"premise reverted: 3-word key shard -> base 35/2")
    out["v15_sem_chain_base_only"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary,chain_base=CHAIN_BASE),"premise reverted: chain opt 23/4 -> base 14")
    out["v15_sem_bpc_conj_only"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary,bpc_conj=True),"premise reverted: local conjugation fusion drop -> charge eConj*conj_1v")
    out["v15_sem_route_plus1"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary,route_extra_ir=1),"route model pin tolerance: +1 Ir/e on fwd+inv route")
    out["v15_sem_prologue_plus1"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary,prologue_extra_ir=1),"prologue model pin tolerance: +1 Ir/e on fwd+inv prologue")
    out["v15_sem_aux_1_per256e"]=row(eval_row(Fraction(1152337,100),'opt',TABLEBUILD_RATE_PROD,False,eta=eta_primary,aux_rate_256e=1),"aux_stream=0 assumption tolerance: +1 Ir/256e fwd+inv")
    out["v15_dnc_stageexact_old_io_leaf11607"]=row(stageexact_reference_row(11607),"DNC favorable old-IO reference")
    out["v15_dnc_stageexact_old_io_leaf14486"]=row(stageexact_reference_row(14486),"DNC favorable old-IO reference")
    return out

def sensitivity_rows(): return json.loads(json.dumps(_sensitivity_rows()))

if __name__=="__main__":
    r=primary_row()
    print(json.dumps({k:r[k] for k in ("leaf_ir","cyclo_ir","kcm_ir","total_ir","exact_ub","claim_c6","K_gate","status")},default=str))
    print('SELECTED_V15',r["claim_c6"],r["total_ir"],r["exact_ub"][:24])
