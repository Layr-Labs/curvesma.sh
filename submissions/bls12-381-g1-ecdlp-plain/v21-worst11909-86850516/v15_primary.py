"""V19 gating-corrected primary row (rules.md: charge all preprocessing,
advice, trials and failures; do not assume free advice / free oracles).

V19 promotes the cr-subfix23-leafbound PROVEN deterministic worst-case
eval11_leaftop <= 11909 Ir row (same ASM d13174b6, no new kernel; exact static
branch enumeration + exact coefficient L1 range proof; audit PASS) to PRIMARY.
V17 tablebuildfast2/nttstage2/cyclo5335/prolog-bpc and V18 metadata fixes
retained. Avg/main388/max600 rows are retained as sensitivities. Exact
worst-case row passes unverified top 86.852669 by 2153 c6 within this
model-relative ledger; submission candidate (frozen), reversible worst-case
proven, no submission performed.

Fixes package_v16_specfix so deterministic cold preprocessing, actual KCM2326 +
cyclo5118 geometry build, barriers and per-node NTT twiddle-table build are
UNCONDITIONAL/UNGATED work charged regardless of the acceptance coin; only
runtime buckets and BSGS/trial work are multiplied by p_gate. Also integrates
the manager BASE row (OPT refuted), per-node NTT table, actual KCM/cyclo
geometry/memory reconciliation, V17 tablebuildfast2 rate
33716681138847479/1970324836974538 (674333622776949580 Ir all10 bothdirs),
cyclo5118 canonical worst +217 (5335), emitted H3 prologue/bpc replacement
(0 separate buckets), tablebuildfast2, nttstage2, leaftop avg 11423.76,
and cr-subfix23-leafbound PROVEN deterministic worst-case <=11909 Ir.

Labels: exact stage model + emitted H3/tablebuild measurements + compact
raw-support replay + Fraction/Decimal replay PROVEN outside Lean at
emulated/tested scope; production P_len extrapolation, per-node table
replication model, actual geometry row-build rates, emitted-H3 equivalence,
OPT historical semantic premises, H-SC(990/1000) empirical =
CONDITIONAL/model-relative; model-relative submission candidate (frozen); reversible worst-case proven;
no submission performed; top/public/BLS/security UNVERIFIED.
"""
import json, sys
from decimal import Decimal, localcontext, ROUND_CEILING
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
HERE=Path(__file__).resolve().parent
if str(HERE) not in sys.path: sys.path.insert(0,str(HERE))
import ledger as L, v10_primary as V10
from ledger_prob import frac, frac_s, ceil_frac, ceil_micro, ungated_total_ir, cold_ungated_components

# ---- exact production stage model (cr-audit23-stageexact r8overhead addendum) ----
PLEN=6*8**16
def cost_r8(variant,P,cnt):
    # V17 cr-subfix23-nttstage2 emitted hy.S/hy.o stage formulas (R8 -1.49%)
    if cnt<=0 or P<=0: return 0
    if P==1: return (43 + 462*cnt) if variant=='tw' else (34 + 372*cnt)
    if P==6: return (35 + 2761*cnt) if variant=='tw' else (34 + 2122*cnt)
    if variant=='tw':
        if P%4==0: return 35 + cnt*(30 + 457*P)
        return 35 + cnt*(31 + 460*P)
    if P%4==0: return 34 + cnt*(21 + 347*P)
    return 34 + cnt*(22 + 350*P)
def cost_r6(variant,P,cnt):
    # V17 cr-subfix23-nttstage2 pair-fused/two-bank r6 formulas (R6 -4.07%)
    if cnt<=0 or P<=0: return 0
    if P==1: return (39 + 447*cnt) if variant=='tw' else (39 + 321*cnt)
    if variant=='tw': return 32 + cnt*(16 + 447*P)
    return 32 + cnt*(15 + 322*P)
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
assert R_STAGE==Fraction(547902770291322035,17592186044416)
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
TABLEBUILD_RATE_H2=Fraction(95678,4083)
TABLEBUILD_RATE_FAST_PREV=Fraction(19059876994410619,985162418487269)
TABLEBUILD_PROD_TOTAL_IR_PREV=762395079776424760         # historical V14 H2 numeric reference only; upstream H2 ASM defective EXTR, hashes NOT pinned
TABLEBUILD_RATE_OLD_PROD=Fraction(22437576714939277,985162418487269)
TABLEBUILD_PROD_TOTAL_IR_OLD=897503068597571080
TABLEBUILD_RATE_FAST=Fraction(33716681138847479,1970324836974538)
TABLEBUILD_RATE_PROD=TABLEBUILD_RATE_FAST
TABLEBUILD_RATE=TABLEBUILD_RATE_FAST
TABLEBUILD_PROD_TOTAL_IR=674333622776949580
TABLEBUILD_PROD_PER_DIR_IR=33716681138847479
TABLEBUILD_PROD_PAIRS=39406496739490760
TABLEBUILD_PROD_S_FAST2='f8bcd234d889aaa2f3815cf29e7e1382a0a253a3c42ca0bd09ef4d23b7e065ef'
TABLEBUILD_PROD_META_SHA=TABLEBUILD_PROD_S_FAST2  # tablebuildfast2 work/tbF.S
TABLEBUILD_PROD_OBJ_SHA='6553d4726622bb2ad3bee6b39b03d0d37f15c1380102df48110244bfbf1ef26a'  # tablebuildfast2 work/tbF.o
NTT_V17_HY_S_SHA='b941eb67751cc740404f9b7551bf7da518ddc3568698071b4e434ee22660bbfa'
NTT_V17_HY_O_SHA='47d425ed249e0350bd357085dfd0b2914f8d87f2ab3763da391c70fd446dc04a'
LEAFTOP_V17_SHA='d13174b6536a4f722b3483365d0cf125a851c2323f8a10986d6b5c6a8422b98c'
TABLEBUILD_RATES={'768':Fraction(37336,1766),'3072':Fraction(146316,7138),'4096':Fraction(95678,4083)}
assert TABLEBUILD_RATES['4096']==TABLEBUILD_RATE_H2
assert PAIRS_TOTAL*TABLEBUILD_RATE_FAST==Fraction(TABLEBUILD_PROD_TOTAL_IR)
assert PAIRS_TOTAL*TABLEBUILD_RATE_OLD_PROD==Fraction(TABLEBUILD_PROD_TOTAL_IR_OLD)
assert TABLEBUILD_PROD_TOTAL_IR==20*TABLEBUILD_PROD_PER_DIR_IR
assert TABLEBUILD_PROD_PAIRS==PAIRS_TOTAL
TABLE_BYTES=PAIRS_TOTAL*16
PREPROC_PAIR_IR=TABLEBUILD_RATE_FAST
PREPROC_TABLE_IR=Fraction(TABLEBUILD_PROD_TOTAL_IR)
TABLEBUILD_BOUND_IR=ceil_frac(PREPROC_TABLE_IR)
EMITTED_H3_TABLE_BOUND_IR=54624000
P_PROC=1<<32
CMQ_ROWS=8*(1<<48); WSD_ROWS=3*8*(1<<48); TTOP_ROWS=4096
KCM_ROWS=CMQ_ROWS+WSD_ROWS+TTOP_ROWS
CYCLO_ROWS=6755399441059328
ACTUAL_KCM_BUILD_PER_NODE=KCM_ROWS*26
CYCLO_BUILD_IR_PER_NODE=92042317384433856
ACTUAL_GEOM_BUILD=P_PROC*(ACTUAL_KCM_BUILD_PER_NODE+CYCLO_BUILD_IR_PER_NODE)
CYCLO_CANON_WORST=217
CYCLO_DEFAULT=5118+CYCLO_CANON_WORST
TOP_CEIL_IR=279439997110712524431661609321
LEAFBOUND_WORST_IR=11909
LEAFBOUND_NAIVE_HULL_IR=12077
LEAFBOUND_OLD_HULL_IR=12436
LEAFBOUND_ASM_SHA='d13174b6536a4f722b3483365d0cf125a851c2323f8a10986d6b5c6a8422b98c'
LEAFBOUND_ARTIFACT_SHA={
 'leafbound_branch_bound_results.json':'a910cbc32ca064747438c037bd0ce0105ee9f2c80e618dc0181d89ae2e0b3960',
 'leafbound_forms_coeff.json':'bf8c97caccf8cfdf7ace616e2963e50030840c193798e30ec74c585eb0cdaa30',
 'leafbound_verify_bound.py':'5f1aeb59168752c9590e2ad1a084259a3af5aab9b45e39b281c3003cd6c842bc',
 'leafbound_controls_check.json':'b20573571e86ec189b3ad5a87b4632ed10909886e970f6be02a4611c0d6e7be1',
 'leafbound_controls_check.py':'cdd640ac06b1d0e57ada4f2b13e25fde99502ca1b37bfe59b85a6955af98a1da',
 'leafbound_row_margin.py':'606acd3f14edf18df3bedb4fb854bfb6f3e8fd7ee16e4db12c5c2a533b8ec4a8',
 'leafbound_row_margin_results.json':'26bbb93ff168f785c3117aa9ff980924e5ff727975edeba538b8ac91327f1dd7',
 'leafbound_input_hashes.json':'42b6078c3ac032bdb0946c4c78c1d95cab2f3f4360c750fcd6db3430d309d6be',
 'leafbound_run.log':'3d26bd5462fdccf8e78c6a8fbd8c7194e8e126b2a9512244ce118d6807348f81',
 'leafbound_SHA256SUMS.txt':'9968c644204c53c144dde2d50b5b1d6dd43abc2f5303a59969340cbc86c53381',
}
def leafbound_evidence():
 return {
  'status':'PROVEN outside Lean at emitted-ASM/static + emulated scope; preform ASM<->DAG linear-form correspondence verified by basis extraction/linear check/DAG equality (not full bit-level symbolic microcode re-proof); production row model CONDITIONAL/model-relative',
  'asm':'eval11_leaftop.S','asm_sha256':LEAFBOUND_ASM_SHA,'bytes':228302,
  'static_total_insns':12461,'zero_baseline_ir':11129,
  'point_cross_sites':48,'direct_cross_sites':24,'canon_b_lo_sites':12,
  'point_block_non_cbz_insns':24,'direct_block_non_cbz_insns':7,'other_data_branches':0,
  'low_forms':'indices 0..11 L1 norms in {6,12}, max 12; 12H<2^384 => |f|<2^384 => top in {-1,0}',
  'high_forms':'indices 12..23 L1 norms in {21,28}, max 28; 28H<2*2^384 => |f|<2*2^384 => top in {-2,-1,0,+1}',
  'direct_operands':'H<2^384 and 2H=P-1<2^384 => top in {-1,0}',
  'event_counts':{'low_point_events':24,'high_point_events':24,'direct_events':24,'canon_stores_max':12},
  'cost_deltas_vs_zero':{'point_top_pm1':9,'point_top_m2':16,'direct_top_m1':7,'canon_taken':1},
  'max_extra_ir':{'point_low':216,'point_high':384,'direct':168,'canon':12,'total':780},
  'proven_worst_dynamic_ir':LEAFBOUND_WORST_IR,
  'naive_all_point_m2_hull_ir':LEAFBOUND_NAIVE_HULL_IR,
  'old_leaf10_12436_hull_ir':LEAFBOUND_OLD_HULL_IR,
  'observed_600':{'vectors':600,'parity_bad':0,'range_bad':0,'steps_min':11129,'steps_max':11552,'steps_sum':6854835,'steps_avg':'11424.725','formula_exact_all':True,'bound_holds_all':True},
  'artifact_sha256':LEAFBOUND_ARTIFACT_SHA,
 }


eta_primary=Fraction(990,1000)
eta_985=Fraction(985,1000)
eta_994=Fraction(497,500)

cl=L.CleanLedger(); geom=cl.geom; N=geom.N; C=cl.core; c=C['constants']
STAGE_PART=Fraction(10)*Fraction(N,256)*R_STAGE
FWD_IR=STAGE_PART+Fraction(10)*N*(CMQ_IN+INPUT_PERM)
INV_IR=STAGE_PART+Fraction(10)*N*(PW+PERM+FOLD_E+SCALE+UNPACK+CANON)
assert FWD_IR.denominator==1 and INV_IR.denominator==1
FWD_IR=int(FWD_IR); INV_IR=int(INV_IR)
assert FWD_IR==30202201795014227632796467200 and INV_IR==36379305078848074228684554240
FWD_OLD=int(STAGE_PART+Fraction(10)*N*(CMQ_OLD+PACK_OLD))
INV_OLD=int(STAGE_PART+Fraction(10)*N*(PW+PERM+FOLD_OLD+SCALE+UNPACK+CANON))
assert FWD_OLD==28080218221852959730135203840 and INV_OLD==35398835543758471315303956480

CRT_BASE=Fraction(425,8); CRT_OPT=Fraction(317,16)
SHARD_BASE=Fraction(35,2); SHARD_OPT=Fraction(16)
CHAIN_BASE=Fraction(14); CHAIN_BASE_OPT=Fraction(23,4)
TAB3_RATE=Fraction(425,8)
TOP_CLAIM=86852669

EXPECT={
 "claim_c6":86850516,
 "total_ir":279023146529925498801729658024,
 "exact_ub":"86.85051527370945044103878747919252989455506179035034947964190797863392499830079030214080165251248355379275194062546980537430327653262556468201071735848642821022893134147497533700454374856927459196666687",
 "delta_c6":-2153,
 "margin_ir":416850580787025629931951297,
 "avg_claim_c6":86843337,"avg_total":277638156070384097628661023813,
 "avg_exact_ub":"86.84333631953633411029535069424181589331653729781109321299469004353725893558419857151741941619743474379429704408690319139083113868013086199075318594254783418581388881601865061674640298346766960625322291",
 "avg_delta_c6":-9332,"avg_margin_ir":1801841040328426803000585508,
 "top_ceiling_ir":TOP_CEIL_IR,
 "required_cut_ir":0,
 "leaf_avg":"1142376/100","leaf_max":11550,"leaf_max600":11552,"leaf_proven_worst":11909,"leaf_primary":11909,"leaf_static_worst":12436,
 "threshold_leaf":"12055.04","threshold_next_leaf":"12055.05",
 "main388max_claim_c6":86845208,"main388max_total":277998491373991200557031420547,
 "max600_claim_c6":86845238,"max600_total":278004199759261029516611912120,
 "worst_proven_claim_c6":86850516,"worst_proven_total":279023146529925498801729658024,
 "worst_proven_exact_ub":"86.85051527370945044103878747919252989455506179035034947964190797863392499830079030214080165251248355379275194062546980537430327653262556468201071735848642821022893134147497533700454374856927459196666687",
 "worst_proven_delta_c6":-2153,"worst_proven_margin_ir":416850580787025629931951297,"worst_proven_required_cut_ir":0,
 "naive12077_claim_c6":86852993,"naive12077_total":279502650892591131406490950213,"naive12077_required_cut_ir":62653781878606974829340892,
 "old12436_claim_c6":86858272,"old12436_total":280527306048525429651189187690,
 "old12436_required_cut_ir":1087308937812905219527578369,
 "worststatic_claim_c6":86858272,"worststatic_total":280527306048525429651189187690,
 "worststatic_required_cut_ir":1087308937812905219527578369,
 "table_only_avg_claim_c6":86852287,"table_only_avg_total":279365837521170653864115887810,
 "table_only_max_claim_c6":86854176,"table_only_max_total":279731881210047585752066776117,
 "table_only_worst_claim_c6":86867130,"table_only_worst_total":282254987499311985886644051687,
 "allungated_avg_claim_c6":86844782,"allungated_avg_total":277916481826690544007611340148,
 "allungated_worst_claim_c6":86859808,"allungated_worst_total":280826052593247129594897196381,
 "globaltable_avg_claim_c6":86828208,"globaltable_avg_total":274741915214638232102697037713,
 "eta985_claim_c6":86845756,"eta985_total":278104036326288531410088378226,
 "historical_v15_base_claim_c6":86844679,"historical_v15_base_total":277896567259795510093646967598,
 "historical_v15_opt_claim_c6":86832965,"historical_v15_opt_total":275649401315794338166601409334,
 "eta_primary":"990/1000",
}
@lru_cache(maxsize=None)
def eval_row(leaf=Fraction(1142376,100), mode='base', table_rate=None,
             table_per_node=True, eta=eta_primary, fwd_ir=None, inv_ir=None,
             crt_rate=None, shard_rate=None, chain_base=None, bpc_conj=None,
             aux_rate_256e=Fraction(0), route_extra_ir=0, prologue_extra_ir=0,
             cyclo_eff=CYCLO_DEFAULT, use_profile_prologues=False,
             use_profile_bpc=False, geom_actual=True, gating='reconciled',
             bsgs_gated=True, table_total_ir=None):
    fwd = FWD_IR if fwd_ir is None else int(fwd_ir)
    inv = INV_IR if inv_ir is None else int(inv_ir)
    old=L.transform_instructions
    L.transform_instructions=lambda *a,**k:(fwd,inv)
    try:
        r=V10._eval(V10.CAND,2326,eta=eta,leaf=leaf,cyclo=cyclo_eff,field=394,extra_root=108)
    finally:
        L.transform_instructions=old
    eF=frac(r['eF']); eM=frac(r['eM']); eConj=frac(r['eConj']); ePrior=frac(r['ePrior'])
    tail=frac(r['tail_sum']); sqw=frac(r['sqr_weight']); mulw=frac(r['mul_weight'])
    cl=L.CleanLedger(); geom=cl.geom; N=geom.N; C=cl.core; c=C['constants']
    d=geom.d; DS=geom.D_SURV; DI=geom.D_INS
    n_orb=d//12; root=3*leaf+1841; sqr=cyclo_eff+94; mul=leaf+94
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
    bpc=(eF*(fwd_route+route_extra_ir)+eM*(inv_route+route_extra_ir)+(eConj*conj_1v if cj else 0)) if use_profile_bpc else Fraction(0)
    prologues=(eF*Fraction(int(rr['fwd_pro'])+prologue_extra_ir)+eM*Fraction(int(rr['inv_pro'])+prologue_extra_ir)) if use_profile_prologues else Fraction(0)
    rates={'crt':frac_s(cr),'shard':frac_s(sh),'chain_base':frac_s(ch),'include_conj':cj}
    pre=cl.honest_preproc(leaf,394,True)
    builds_old=int(pre['preproc_builds_ir'])
    old_geom=sum(int(C['profile_derivations']['preproc_memory']['preproc']['components'][k]) for k in ('il2','il5','ichz'))
    builds=builds_old-old_geom+ACTUAL_GEOM_BUILD if geom_actual else builds_old
    bsgs=int(pre['bsgs_wc_ir']); barriers=int(pre['barriers_ir'])
    if table_total_ir is None:
        if table_rate is None:
            table_charge=Fraction(TABLEBUILD_PROD_TOTAL_IR)*(P_PROC if table_per_node else 1)
            tbase=TABLEBUILD_PROD_TOTAL_IR
        else:
            table_charge=Fraction(PAIRS_TOTAL)*Fraction(table_rate)*(P_PROC if table_per_node else 1)
            tbase=Fraction(PAIRS_TOTAL)*Fraction(table_rate)
    else:
        tbase=Fraction(table_total_ir)
        table_charge=tbase*(P_PROC if table_per_node else 1)
    fwd_ntt=eF*Fraction(fwd); inv_ntt=eM*Fraction(inv)
    aux_stream=(eF+eM)*Fraction(10*N,256)*Fraction(aux_rate_256e)
    var={'inv_ntt':inv_ntt,'fwd_ntt':fwd_ntt,'fwd_leaf':leaf_cond,'crt10_tab5':crt,
         'shard_route':shard,'bpc_route':bpc,'chain_hash':chain,
         'prologues':prologues,'aux_stream':aux_stream}
    pg=frac(r['p_gate']); setup=int(c['setup_ir']); extra=int(r['extra_root_ir'])
    if gating=='v15_gated':
        var_total=dict(var)
        var_total['preproc']=Fraction(builds+bsgs+barriers)
        var_total['emitted_table_preproc_bound']=Fraction(table_charge)
        sb=sum(var_total.values(),Fraction(0)); cold=Fraction(0)
        total=ceil_frac(pg*sb+setup+16)+extra
        comps={k:int(ceil_frac(pg*v)) for k,v in var_total.items()}
        recon=total-sum(comps.values())
        comps['emitted_table_preproc_bound']+=recon
        assert sum(comps.values())==total
        formula="historical v15 all-buckets-gated formula (NON-COMPLIANT rules.md; DNC): ceil(p_gate*sum(all buckets incl preproc/table)+setup+16)+extra_root; emitted_table_preproc_bound reconciles; sum(components)==total_ir"
    elif gating=='all_ungated':
        var_total=dict(var); cold=Fraction(builds+bsgs+barriers+table_charge)
        sb=sum(var_total.values(),Fraction(0))
        total=ungated_total_ir(pg,var_total,cold,setup,16,extra)
        comps,recon=cold_ungated_components(pg,var_total,cold,setup,16,extra,total)
        formula="cold-ungated ALL sensitivity (also ungates BSGS): ceil(p_gate*sum(runtime buckets)+builds+bsgs+barriers+table+setup+16)+extra; sum(components)==total_ir"
    elif gating in ('reconciled','table_gated'):
        var_total=dict(var)
        cold=Fraction(builds+barriers)
        if bsgs_gated: var_total['bsgs_var']=Fraction(bsgs)
        else: cold+=bsgs
        if gating=='table_gated': var_total['emitted_table_preproc_bound']=Fraction(table_charge)
        else: cold+=table_charge
        sb=sum(var_total.values(),Fraction(0))
        total=ungated_total_ir(pg,var_total,cold,setup,16,extra)
        comps,recon=cold_ungated_components(pg,var_total,cold,setup,16,extra,total)
        formula="cold-ungated reconciled: ceil(p_gate*sum(runtime buckets+bsgs_var)+builds+barriers+per_node_table+setup+16)+extra; sum(components)==total_ir"
    else:
        raise KeyError(gating)
    l2_hp,ex_ub=log2_hp(total)
    c6=ceil_micro(l2_hp)
    out=dict(r)
    out.update({
      "profile":"v19_submission_candidate_BASE_pernode_actualgeom_tablebuildfast2_nttstage2_leaftop_leafbound_worst11909_primary_cyclo5335_prologBpc0_eta990",
      "mode":mode,"gating":gating,"bsgs_gated":bool(bsgs_gated) if gating!='v15_gated' else True,
      "eta_primary":"990/1000","eta":"990/1000","eta_fraction":r["eta"],
      "leaf_ir":leaf,"leaf_max_ir":11550,"leaf_max600_ir":11552,"leaf_proven_worst_ir":LEAFBOUND_WORST_IR,"leaf_avg":"1142376/100",
      "cyclo_ir":cyclo_eff,"cyclo_canon_worst":CYCLO_CANON_WORST,
      "use_profile_prologues":bool(use_profile_prologues),
      "use_profile_bpc":bool(use_profile_bpc),
      "geom_actual":bool(geom_actual),"table_per_node":bool(table_per_node),
      "fwd_ir":str(fwd),"inv_ir":str(inv),"stage_rate_256e":frac_s(R_STAGE),
      "table_preproc_ir":frac_s(table_charge),"preproc_pair_ir":frac_s(PREPROC_PAIR_IR),
      "table_rate_exact":frac_s(table_rate if table_rate is not None else Fraction(TABLEBUILD_PROD_TOTAL_IR,PAIRS_TOTAL)),
      "table_pairs_total":PAIRS_TOTAL,"table_total_ir_used":frac_s(tbase),
      "table_pairs_pad":PAD_PAIRS,"table_bytes":TABLE_BYTES,
      "tablebuild_rate_old":frac_s(TABLEBUILD_RATE_OLD_PROD),
      "tablebuild_rate_fast":frac_s(TABLEBUILD_RATE_FAST),
      "tablebuild_production_rate":frac_s(TABLEBUILD_RATE_FAST),
      "tablebuild_production_total_ir":TABLEBUILD_PROD_TOTAL_IR,
      "tablebuild_production_total_ir_old":TABLEBUILD_PROD_TOTAL_IR_OLD,
      "tablebuild_prod_meta_sha":TABLEBUILD_PROD_META_SHA,
      "tablebuild_prod_obj_sha":TABLEBUILD_PROD_OBJ_SHA,
      "ntt_v17_hy_S_sha":NTT_V17_HY_S_SHA,"ntt_v17_hy_o_sha":NTT_V17_HY_O_SHA,
      "leaftop_v17_sha":LEAFTOP_V17_SHA,
      "builds_pre_gate":builds,"builds_old_profile_pre_gate":builds_old,
      "old_geom_pre_gate":old_geom,"actual_geom_pre_gate":ACTUAL_GEOM_BUILD,
      "geom_delta_pre_gate":ACTUAL_GEOM_BUILD-old_geom,
      "bsgs_pre_gate":bsgs,"bsgs_step":int(pre['bsgs_step']),"barriers":barriers,
      "ntt_table_build_pre_gate":frac_s(table_charge),
      "setup_pre_gate":setup,
      "cold_preproc_and_table":frac_s(cold),
      "variable_sum_pre_gate":frac_s(sb),
      "sum_buckets_pre_gate":frac_s(sb+cold),
      "io_constants":{"CMQ_IN":frac_s(CMQ_IN),"INPUT_PERM":frac_s(INPUT_PERM),"PW":frac_s(PW),
        "PERM":frac_s(PERM),"FOLD_COMB":frac_s(FOLD_E),"SCALE":frac_s(SCALE),
        "UNPACK":frac_s(UNPACK),"CANON":frac_s(CANON)},
      "rates":{**rates,'fwd_route':fwd_route+route_extra_ir,'inv_route':inv_route+route_extra_ir,
               'conj_1v':conj_1v,'scan_rate':frac_s(cl.scan_rate),'fwd_pro':int(rr['fwd_pro'])+prologue_extra_ir,
               'inv_pro':int(rr['inv_pro'])+prologue_extra_ir,'table_rate':frac_s(table_rate if table_rate is not None else TABLEBUILD_RATE_FAST),
               'aux_rate_256e':frac_s(aux_rate_256e)},
      "buckets":{k:frac_s(v) for k,v in var_total.items()},
      "components":comps,"component_rounding_reconcile_ir":recon,
      "component_formula":formula,
      "total_ir":total,"exact_ub":ex_ub,"exact_ub_digits":200,
      "exact_ub_method":"Decimal prec=280 ROUND_CEILING quantize 200 digits (outward upper bound; verified >= 500-digit replay)",
      "claim_c6":c6,
      "certify_claim_c6":bool(Decimal(c6)/Decimal(1000000)>=Decimal(ex_ub) and Decimal(c6-1)/Decimal(1000000)<l2_hp),
      "certify_claim_c6_minus_1":bool(Decimal(c6-1)/Decimal(1000000)>=l2_hp),
      "delta_claim_c6_vs_top":c6-TOP_CLAIM,
      "delta_bits_vs_top":str(l2_hp-Decimal('86.852669')),
      "top_total_ceiling_int_floor":TOP_CEIL_IR,
      "margin_ir_to_top_ceiling":TOP_CEIL_IR-total,
      "required_total_cut_ir":max(0,total-TOP_CEIL_IR),
      "status":"V19 submission candidate (frozen): primary = PROVEN leafbound worst-case <=11909 Ir; cold-ungated BASE+pernode+actualgeom+tablebuildfast2+nttstage2+leaftop+cyclo5335+prologBpc0 eta990; reversible worst-case proven; avg/main388/max600 retained as sensitivities; CONDITIONAL/model-relative; top/public/BLS/security UNVERIFIED; no submission performed",
      "labels":"exact stage model + emitted H3/nttstage2/tablebuildfast2/leaftop/leafbound branch+range proof measurements + compact raw-support replay + Fraction/Decimal replay PROVEN outside Lean at emulated/tested/static scope; P_len extrapolation, per-node table replication, geometry build rates, emitted-H3 replacement, prologue/route pins, aux_stream=0, H-SC(990/1000), preform ASM<->DAG correspondence CONDITIONAL/model-relative; top/public/BLS/security UNVERIFIED; submission candidate (frozen); reversible worst-case proven; no submission performed",
      "leafbound_evidence":leafbound_evidence(),
    })
    out["K_minimal"]=bool(r["K_minimal"])
    out["components_sum"]=sum(int(v) for v in comps.values())
    return out

def worst_row():
    w=eval_row(Fraction(LEAFBOUND_WORST_IR))
    assert w["claim_c6"]==EXPECT["worst_proven_claim_c6"] and w["total_ir"]==EXPECT["worst_proven_total"] and w["exact_ub"]==EXPECT["worst_proven_exact_ub"]
    assert w["delta_claim_c6_vs_top"]==EXPECT["worst_proven_delta_c6"] and w["margin_ir_to_top_ceiling"]==EXPECT["worst_proven_margin_ir"] and w["required_total_cut_ir"]==0
    assert w["leaf_ir"]==Fraction(LEAFBOUND_WORST_IR) and w["cyclo_ir"]==5335 and w["kcm_ir"]==2326
    assert w["stage_rate_256e"]=="547902770291322035/17592186044416" and w["fwd_ir"]=="30202201795014227632796467200" and w["inv_ir"]=="36379305078848074228684554240"
    assert w["certify_claim_c6"] and not w["certify_claim_c6_minus_1"]
    assert sum(int(v) for v in w["components"].values())==w["total_ir"]
    assert int(frac(w["p_run"])*10**9)/1e9==0.999551873
    assert int(frac(w["p_gate"])*10**9)/1e9==0.390174848
    assert int(frac(w["p_succ"])*10**9)/1e9==0.390000001
    assert w["K_gate"]==132769620966804613167819284509279634400 and w["K_minimal"]
    assert w["table_rate_exact"]=="33716681138847479/1970324836974538" and w["tablebuild_production_total_ir"]==674333622776949580
    assert w["eta"]=="990/1000" and w["gating"]=="reconciled" and w["table_per_node"] is True and w["geom_actual"] is True
    assert w["builds_pre_gate"]==1808056823982316491754274716 and w["ntt_table_build_pre_gate"]=="2896240856420199148740935680" and w["cold_preproc_and_table"]=="4704297680407669601250410396"
    return w

def primary_row(): return worst_row()

def avg_row():
    r=eval_row()
    assert r["claim_c6"]==EXPECT["avg_claim_c6"] and r["total_ir"]==EXPECT["avg_total"] and r["exact_ub"]==EXPECT["avg_exact_ub"]
    assert r["delta_claim_c6_vs_top"]==EXPECT["avg_delta_c6"] and r["margin_ir_to_top_ceiling"]==EXPECT["avg_margin_ir"] and r["required_total_cut_ir"]==0
    assert r["leaf_ir"]==Fraction(1142376,100)
    assert r["certify_claim_c6"] and not r["certify_claim_c6_minus_1"]
    assert sum(int(v) for v in r["components"].values())==r["total_ir"]
    return r

def historical_v15_base_row():
    """Historical all-buckets-gated BASE v16 anchor (NON-COMPLIANT, DNC)."""
    return eval_row(Fraction(1152337,100),'base',table_per_node=False,eta=eta_primary,
                    cyclo_eff=5118,use_profile_prologues=True,use_profile_bpc=True,
                    geom_actual=False,gating='v15_gated',table_total_ir=TABLEBUILD_PROD_TOTAL_IR_OLD)
def historical_v15_opt_row():
    return eval_row(Fraction(1152337,100),'opt',table_per_node=False,eta=eta_primary,
                    cyclo_eff=5118,use_profile_prologues=True,use_profile_bpc=True,
                    geom_actual=False,gating='v15_gated',table_total_ir=TABLEBUILD_PROD_TOTAL_IR_OLD)

@lru_cache(maxsize=None)
def _sensitivity_rows():
    def row(r,status="SENSITIVITY: CONDITIONAL/model-relative; submission candidate (frozen); honest row evaluated vs top"):
        return {"leaf":str(r["leaf_ir"]),"cyclo":str(r.get("cyclo_ir",5335)),"eta":r.get("eta"),
                "gating":r.get("gating"),"table_per_node":r.get("table_per_node"),
                "geom_actual":r.get("geom_actual"),"total_ir":r["total_ir"],"exact_ub":r["exact_ub"],
                "claim_c6":r["claim_c6"],"delta_claim_c6_vs_top":r["claim_c6"]-TOP_CLAIM,
                "margin_ir_to_top_ceiling":r.get("margin_ir_to_top_ceiling"),
                "required_total_cut_ir":r.get("required_total_cut_ir"),"status":status}
    out={}
    out["v19_combined_avg_reconciled_sensitivity"]=row(eval_row(),"SENSITIVITY (avg leaftop 11423.76): CONDITIONAL/model-relative; below top by 9332 c6")
    out["v19_combined_main388max11550_sensitivity"]=row(eval_row(11550),"SENSITIVITY (main388 max leaf 11550): CONDITIONAL/model-relative; below top by 7461 c6")
    out["v19_combined_max600_11552_sensitivity"]=row(eval_row(11552),"SENSITIVITY (observed 600 max leaf 11552): CONDITIONAL/model-relative; below top by 7431 c6")
    out["v19_combined_proven_worst11909_primary"]=row(eval_row(LEAFBOUND_WORST_IR),"PRIMARY: PROVEN outside Lean at emitted-ASM/static scope deterministic worst-case bound 11909 (audited PASS); reversible worst-case proven; row model CONDITIONAL/model-relative; passes top by 2153 c6")
    out["v19_naive_hull12077_reconciled"]=row(eval_row(LEAFBOUND_NAIVE_HULL_IR),"superseded naive all-point-m2 hull; DNC for primary, shown for refinement comparison")
    out["v19_old_hull12436_reconciled"]=row(eval_row(LEAFBOUND_OLD_HULL_IR),"superseded old leaf10 12436 static hull; DNC for primary")
    out["v19_table_only_avg_reconciled"]=row(eval_row(cyclo_eff=5118,use_profile_prologues=True,use_profile_bpc=True))
    out["v19_table_only_max600_reconciled"]=row(eval_row(11552,cyclo_eff=5118,use_profile_prologues=True,use_profile_bpc=True))
    out["v19_table_only_worst12436_reconciled"]=row(eval_row(12436,cyclo_eff=5118,use_profile_prologues=True,use_profile_bpc=True))
    out["v19_table_only_worst_proven11909_reconciled"]=row(eval_row(11909,cyclo_eff=5118,use_profile_prologues=True,use_profile_bpc=True))
    out["v19_combined_avg_allungated_bsgs_sensitivity"]=row(eval_row(gating='all_ungated'),"all-ungated sensitivity (also ungates BSGS)")
    out["v19_combined_worst_proven11909_allungated_bsgs_sensitivity"]=row(eval_row(11909,gating='all_ungated'),"all-ungated sensitivity (also ungates BSGS)")
    out["v19_combined_avg_globaltable_reconciled_sensitivity"]=row(eval_row(table_per_node=False),"forbidden global-shared table sensitivity")
    out["v19_combined_avg_eta985"]=row(eval_row(eta=eta_985),"H-SC eta=985/1000 sensitivity")
    out["v19_combined_avg_zeroHSC"]=row(eval_row(eta=Fraction(0)),"zero-HSC eta=0 sensitivity")
    out["v19_combined_avg_leaf14486"]=row(eval_row(14486),"old leaf14486 sensitivity")
    out["v19_combined_avg_oldtable_pernode"]=row(eval_row(table_total_ir=TABLEBUILD_PROD_TOTAL_IR_OLD),"old table rate pernode cold-ungated")
    out["v19_threshold_leaf_1205504"]=row(eval_row(Fraction(1205504,100)),"threshold leaf claim==top 86852669")
    out["v19_threshold_plus1_leaf_1205505"]=row(eval_row(Fraction(1205505,100)),"threshold +0.01 fails")
    out["v19_historical_v15_base_allgated_DNC"]=row(historical_v15_base_row(),"historical NON-COMPLIANT all-buckets-gated v16 BASE anchor; DNC")
    out["v19_historical_v15_opt_allgated_DNC"]=row(historical_v15_opt_row(),"historical refuted OPT all-buckets-gated anchor; DNC")
    return out

def sensitivity_rows(): return json.loads(json.dumps(_sensitivity_rows()))

if __name__=="__main__":
    r=primary_row()
    print(json.dumps({k:r[k] for k in ("leaf_ir","cyclo_ir","kcm_ir","total_ir","exact_ub","claim_c6","required_total_cut_ir","K_gate","status")},default=str))
    print('SELECTED_V19_PRIMARY_WORST11909',r["claim_c6"],r["total_ir"],r["exact_ub"][:24])
    a=avg_row()
    print('V19_AVG_SENSITIVITY',a["claim_c6"],a["total_ir"],a["exact_ub"][:24])
