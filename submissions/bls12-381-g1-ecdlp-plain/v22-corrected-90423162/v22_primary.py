"""Clean-room v22 corrected evaluator: full 3-axis NTT, charged routing/prologue,
cold-ungated per-node tables/geometry with 10x table/preproc safety, eta=0
unconditional (no H-SC heuristic), 3x global conservative scalar-instruction
multiplier covering LS64(8 Ir max) and emulator/model uncertainties.
"""
import json, sys
from decimal import Decimal, localcontext, ROUND_CEILING
from fractions import Fraction
from pathlib import Path
HERE=Path(__file__).resolve().parent
if str(HERE) not in sys.path: sys.path.insert(0,str(HERE))
import ledger as L, v10_primary as V10
from ledger_prob import frac, frac_s, ceil_frac, ceil_micro, ungated_total_ir, cold_ungated_components, log2_ratio

# Existing emitted P_len 17-stage rates (unchanged V19 artifacts)
PLEN=6*8**16
def cost_r8(variant,P,cnt):
    if cnt<=0 or P<=0: return 0
    if P==1: return (43 + 462*cnt) if variant=='tw' else (34 + 372*cnt)
    if P==6: return (35 + 2761*cnt) if variant=='tw' else (34 + 2122*cnt)
    if variant=='tw':
        if P%4==0: return 35 + cnt*(30 + 457*P)
        return 35 + cnt*(31 + 460*P)
    if P%4==0: return 34 + cnt*(21 + 347*P)
    return 34 + cnt*(22 + 350*P)
def cost_r6(variant,P,cnt):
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
                     'rate_per_256e':frac_s(Fraction(cost*32,PLEN))})
    return rows
STAGE_ROWS=production_stage_table()
R_STAGE=sum((Fraction(r['buffer_ir']*32,PLEN) for r in STAGE_ROWS),Fraction(0))
assert R_STAGE==Fraction(547902770291322035,17592186044416)

CMQ_IN=Fraction(97565,6144); INPUT_PERM=Fraction(7705,6144); PW=Fraction(6481,384)
PERM=Fraction(7705,6144); FOLD_E=Fraction(69923,6144); SCALE=Fraction(7425,2048)
UNPACK=Fraction(721,192); CANON=Fraction(26503,3072)
PAIRS_TOTAL=39406496739490760
TABLEBUILD_PROD_TOTAL_IR=674333622776949580
P_PROC=1<<32
CMQ_ROWS=8*(1<<48); WSD_ROWS=3*8*(1<<48); TTOP_ROWS=4096
KCM_ROWS=CMQ_ROWS+WSD_ROWS+TTOP_ROWS
CYCLO_ROWS=6755399441059328
ACTUAL_KCM_BUILD_PER_NODE=KCM_ROWS*26
CYCLO_BUILD_IR_PER_NODE=92042317384433856
ACTUAL_GEOM_BUILD=P_PROC*(ACTUAL_KCM_BUILD_PER_NODE+CYCLO_BUILD_IR_PER_NODE)
CYCLO_EFF=5118+217
LEAF_WORST=11909
TOP_CEIL_IR=279439997110712524431661609321
TOP_CLAIM=86852669

cl=L.CleanLedger(); geom=cl.geom; N=geom.N; C=cl.core; c=C['constants']
# Emitted P_len 17-stage + single-node H3 IO (V19 stage2)
STAGE_PART=Fraction(10)*Fraction(N,256)*R_STAGE
FWD_PLEN=STAGE_PART+Fraction(10)*N*(CMQ_IN+INPUT_PERM)
INV_PLEN=STAGE_PART+Fraction(10)*N*(PW+PERM+FOLD_E+SCALE+UNPACK+CANON)
assert FWD_PLEN.denominator==1 and INV_PLEN.denominator==1
FWD_PLEN=int(FWD_PLEN); INV_PLEN=int(INV_PLEN)
# Missing 3D transform axes: N1=2^30=8^10 radix-8 stages + K=12 DFT12/IDFT12.
# Forward operates on d=K*N1*N2; inverse on surviving support D_SURV.
R8_MAX=Fraction(118287,64)   # emitted nttstage2 measured worst r8 stage, Ir/256e
FWD12=Fraction(53,3); INV12=Fraction(65,3)
FWD_EXTRA=ceil_frac(10*(Fraction(geom.d,256)*10*R8_MAX + geom.d*FWD12))
INV_EXTRA=ceil_frac(10*(Fraction(geom.D_SURV,256)*10*R8_MAX + geom.D_SURV*INV12))
FWD_IR=FWD_PLEN+FWD_EXTRA
INV_IR=INV_PLEN+INV_EXTRA

def evaluate(leaf=Fraction(LEAF_WORST), eta=Fraction(0), safety=3, cold_safety=10):
    old=L.transform_instructions
    L.transform_instructions=lambda *a,**k:(FWD_IR,INV_IR)
    try:
        r=V10._eval(V10.CAND,2326,eta=eta,leaf=leaf,cyclo=CYCLO_EFF,field=394,extra_root=108)
    finally:
        L.transform_instructions=old
    eF=frac(r['eF']); eM=frac(r['eM']); eConj=frac(r['eConj']); ePrior=frac(r['ePrior'])
    tail=frac(r['tail_sum']); sqw=frac(r['sqr_weight']); mulw=frac(r['mul_weight'])
    d=geom.d; DS=geom.D_SURV; DI=geom.D_INS; n_orb=d//12
    root=3*leaf+1841; sqr=CYCLO_EFF+94; mul=leaf+94
    leaf_cond=n_orb*((2+2*tail)*root+sqw*sqr+mulw*mul+eF*2326)
    rr=c['rates']
    fwd_route=20*((273*d+255)//256); inv_route=20*((273*DS+255)//256); conj_1v=20*((273*N+255)//256)
    crt=eM*DS*Fraction(425,8); shard=eM*DI*Fraction(35,2)
    chain=eM*14*DI+ePrior*cl.scan_rate
    bpc=eF*fwd_route+eM*inv_route+eConj*conj_1v
    prologues=eF*Fraction(rr['fwd_pro'])+eM*Fraction(rr['inv_pro'])
    pre=cl.honest_preproc(leaf,394,True)
    builds_old=int(pre['preproc_builds_ir'])
    old_geom=sum(int(C['profile_derivations']['preproc_memory']['preproc']['components'][k]) for k in ('il2','il5','ichz'))
    builds=builds_old-old_geom+ACTUAL_GEOM_BUILD
    bsgs=int(pre['bsgs_wc_ir']); barriers=int(pre['barriers_ir'])
    table_charge=Fraction(TABLEBUILD_PROD_TOTAL_IR)*P_PROC
    var={'inv_ntt':eM*Fraction(INV_IR),'fwd_ntt':eF*Fraction(FWD_IR),'fwd_leaf':leaf_cond,
         'crt10_tab5':crt,'shard_route':shard,'bpc_route':bpc,'chain_hash':chain,
         'prologues':prologues,'aux_stream':Fraction(0),'bsgs_var':Fraction(bsgs)}
    pg=frac(r['p_gate']); setup=int(c['setup_ir']); extra=int(r['extra_root_ir'])
    cold_raw=Fraction(builds+barriers+table_charge)
    cold=cold_raw*cold_safety
    # base total before global safety: same cold-ungated reconciled formula
    total1=ungated_total_ir(pg,var,cold,setup,16,extra)
    components,recon=cold_ungated_components(pg,var,cold,setup,16,extra,total1)
    total=total1*safety
    # exact log2 UB
    with localcontext() as box:
        box.prec=300
        l2=(Decimal(total).ln()-Decimal(2000).ln())/Decimal(2).ln()
        ex_ub=str(l2.quantize(Decimal(1).scaleb(-200),rounding=ROUND_CEILING))
    c6=ceil_micro(l2)
    assert Decimal(c6)/Decimal(1000000)>=Decimal(ex_ub) and Decimal(c6-1)/Decimal(1000000)<l2
    return {
      'claim_c6':c6,'total_ir':total,'total_ir_pre_safety':total1,'safety':safety,'cold_safety':cold_safety,
      'exact_ub':ex_ub,'delta_claim_c6_vs_top':c6-TOP_CLAIM,
      'margin_ir_to_top_ceiling':TOP_CEIL_IR-total,'required_total_cut_ir':max(0,total-TOP_CEIL_IR),
      'leaf_ir':str(leaf),'cyclo_ir':CYCLO_EFF,'kcm_ir':2326,'eta':str(eta),
      'fwd_ir':FWD_IR,'inv_ir':INV_IR,'fwd_plen':FWD_PLEN,'inv_plen':INV_PLEN,
      'fwd_extra':FWD_EXTRA,'inv_extra':INV_EXTRA,'R_stage':frac_s(R_STAGE),
      'eF':frac_s(eF),'eM':frac_s(eM),'eConj':frac_s(eConj),'ePrior':frac_s(ePrior),
      'tail_sum':frac_s(tail),'p_gate':frac_s(pg),
      'buckets':{k:frac_s(v) for k,v in var.items()},
      'cold_raw':frac_s(cold_raw),'cold_scaled':frac_s(cold),'cold_table':frac_s(table_charge),
      'components':components,'component_reconcile':recon,
      'components_sum1':sum(int(v) for v in components.values()),
      'setup_extra':setup+16+extra,
      'table_pair_rate':frac_s(Fraction(TABLEBUILD_PROD_TOTAL_IR,PAIRS_TOTAL)),
      'table_pairs':PAIRS_TOTAL,'pairs_per_node_ir':TABLEBUILD_PROD_TOTAL_IR,'p_proc':P_PROC,
      'geom_actual_build':ACTUAL_GEOM_BUILD,'kcm_rows':KCM_ROWS,'cyclo_rows':CYCLO_ROWS,
      'uncond_flag':bool(r.get('K_minimal')),'K_minimal':bool(r.get('K_minimal')),
      'p_run':'pinned exact probability model eta=0',
    }
if __name__=='__main__':
    import json,sys
    eta=Fraction(sys.argv[1]) if len(sys.argv)>1 else Fraction(0)
    print(json.dumps(evaluate(eta=eta),indent=2))
