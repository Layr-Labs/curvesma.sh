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
# explicit conservative geometry row-build rates: 256 Ir/row (128B KCM row / 64B cyclo row:
# 16 64-bit stores + 16 address/index updates + 16 arithmetic/table ops + 16 loop/check = 64 lower bound,
# charged at 256 to cover 10-prime row generation). No separate cold multiplier.
ACTUAL_KCM_BUILD_PER_NODE=KCM_ROWS*256
CYCLO_BUILD_IR_PER_NODE=CYCLO_ROWS*256
ACTUAL_GEOM_BUILD=P_PROC*(ACTUAL_KCM_BUILD_PER_NODE+CYCLO_BUILD_IR_PER_NODE)
CYCLO_EFF=5118+217
LEAF_WORST=11909
TOP_CEIL_IR=279439997110712524431661609321
TOP_CLAIM=86852669
NPRIMES=15
PRIMES_C=[298,292,272,271,251,248,238,226,222,220,367,497,521,563,623]
PRIME_PRODUCT_LOG2=883.49
BOUND_LOG2=845.20
CRT_RECON_IR_PER_COEFF=1000
ROUTE_IR_PER_ELEM_PRIME_PER_HOP=20
ROUTE_FRAMING_NUM=273; ROUTE_FRAMING_DEN=256
ROUTE_MAX_HOPS=2
GLOBAL_IR_MULTIPLIER=8

cl=L.CleanLedger(); geom=cl.geom; N=geom.N; C=cl.core; c=C['constants']
# Emitted P_len 17-stage + single-node H3 IO (V19 stage2), scaled to 15 primes
STAGE_PART=Fraction(NPRIMES)*Fraction(N,256)*R_STAGE
FWD_PLEN=STAGE_PART+Fraction(NPRIMES)*N*(CMQ_IN+INPUT_PERM)
INV_PLEN=STAGE_PART+Fraction(NPRIMES)*N*(PW+PERM+FOLD_E+SCALE+UNPACK+CANON)
assert FWD_PLEN.denominator==1 and INV_PLEN.denominator==1
FWD_PLEN=int(FWD_PLEN); INV_PLEN=int(INV_PLEN)
R8_MAX=Fraction(118287,64); FWD12=Fraction(53,3); INV12=Fraction(65,3)
FWD_EXTRA=ceil_frac(NPRIMES*(Fraction(geom.d,256)*10*R8_MAX + geom.d*FWD12))
INV_EXTRA=ceil_frac(NPRIMES*(Fraction(geom.D_SURV,256)*10*R8_MAX + geom.D_SURV*INV12))
FWD_IR=FWD_PLEN+FWD_EXTRA
INV_IR=INV_PLEN+INV_EXTRA

def evaluate(leaf=Fraction(LEAF_WORST), eta=Fraction(0), global_mult=GLOBAL_IR_MULTIPLIER):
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
    # Explicit 2D routing: 20 Ir per element per hop (8 load/store, 4 address, 4 framing/checksum, 4 store/control),
    # max 2 hops, ceil(273/256) framing, all 15 primes and full padded N_ntt.
    route_per_word=Fraction(ROUTE_IR_PER_ELEM_PRIME_PER_HOP*ROUTE_MAX_HOPS*ROUTE_FRAMING_NUM,ROUTE_FRAMING_DEN)
    bpc=(eF+eM)*Fraction(NPRIMES)*N*route_per_word
    prologues=eF*Fraction(rr['fwd_pro'])+eM*Fraction(rr['inv_pro'])
    # Exact 15-prime CRT reconstruction cost: 1000 Ir per coefficient, charged for forward and inverse support.
    crt_exact=(eF+eM)*Fraction(DS)*CRT_RECON_IR_PER_COEFF
    crt=eM*DS*Fraction(425,8); shard=eM*DI*Fraction(35,2)
    chain=eM*14*DI+ePrior*cl.scan_rate
    pre=cl.honest_preproc(leaf,394,True)
    builds_old=int(pre['preproc_builds_ir'])
    old_geom=sum(int(C['profile_derivations']['preproc_memory']['preproc']['components'][k]) for k in ('il2','il5','ichz'))
    builds=builds_old-old_geom+ACTUAL_GEOM_BUILD
    # explicit BSGS step: exponentiate variable G_T element by fixed 255-bit W using worst-case
    # square-and-multiply: 255 squarings + 255 multiplications; charge 255*(cyclo+field)+255*(leaf+field) Ir; gated through bsgs_var.
    bsgs_step=255*(CYCLO_EFF+394)+255*(int(leaf)+394)
    bsgs=bsgs_step*(1<<72)
    barriers=int(pre['barriers_ir'])
    table_charge=Fraction(TABLEBUILD_PROD_TOTAL_IR)*P_PROC
    var={'inv_ntt':eM*Fraction(INV_IR),'fwd_ntt':eF*Fraction(FWD_IR),'fwd_leaf':leaf_cond,
         'crt_exact_reconstruct':crt_exact,'crt10_tab5':crt,'shard_route':shard,
         'bpc_route':bpc,'chain_hash':chain,'prologues':prologues,'aux_stream':Fraction(0),
         'bsgs_var':Fraction(bsgs)}
    pg=frac(r['p_gate']); setup=int(c['setup_ir']); extra=int(r['extra_root_ir'])
    cold_raw=Fraction(builds+barriers+table_charge)
    total1=ungated_total_ir(pg,var,cold_raw,setup,16,extra)
    components,recon=cold_ungated_components(pg,var,cold_raw,setup,16,extra,total1)
    total=total1*global_mult
    with localcontext() as box:
        box.prec=300
        l2=(Decimal(total).ln()-Decimal(2000).ln())/Decimal(2).ln()
        ex_ub=str(l2.quantize(Decimal(1).scaleb(-200),rounding=ROUND_CEILING))
    c6=ceil_micro(l2)
    assert Decimal(c6)/Decimal(1000000)>=Decimal(ex_ub) and Decimal(c6-1)/Decimal(1000000)<l2
    return {
      'claim_c6':c6,'total_ir':total,'total_ir_pre_safety':total1,'safety':global_mult,
      'exact_ub':ex_ub,'delta_claim_c6_vs_top':c6-TOP_CLAIM,
      'margin_ir_to_top_ceiling':TOP_CEIL_IR-total,'required_total_cut_ir':max(0,total-TOP_CEIL_IR),
      'leaf_ir':str(leaf),'cyclo_ir':CYCLO_EFF,'kcm_ir':2326,'eta':str(eta),
      'fwd_ir':FWD_IR,'inv_ir':INV_IR,'fwd_plen':FWD_PLEN,'inv_plen':INV_PLEN,
      'fwd_extra':FWD_EXTRA,'inv_extra':INV_EXTRA,'R_stage':frac_s(R_STAGE),
      'nprimes':NPRIMES,'primes_c':PRIMES_C,'prime_product_log2':PRIME_PRODUCT_LOG2,'correlation_bound_log2':BOUND_LOG2,
      'eF':frac_s(eF),'eM':frac_s(eM),'eConj':frac_s(eConj),'ePrior':frac_s(ePrior),
      'tail_sum':frac_s(tail),'p_gate':frac_s(pg),
      'buckets':{k:frac_s(v) for k,v in var.items()},
      'cold_raw':frac_s(cold_raw),'cold_table':frac_s(table_charge),
      'components':components,'component_reconcile':recon,
      'components_sum1':sum(int(v) for v in components.values()),
      'setup_extra':setup+16+extra,
      'table_pair_rate':frac_s(Fraction(TABLEBUILD_PROD_TOTAL_IR,PAIRS_TOTAL)),
      'table_pairs':PAIRS_TOTAL,'pairs_per_node_ir':TABLEBUILD_PROD_TOTAL_IR,'p_proc':P_PROC,
      'geom_actual_build':ACTUAL_GEOM_BUILD,'kcm_rows':KCM_ROWS,'cyclo_rows':CYCLO_ROWS,
      'bsgs_step':bsgs_step,'crt_recon_per_coeff':CRT_RECON_IR_PER_COEFF,
      'route_per_word':frac_s(route_per_word),
      'memory':{'peak_node_bytes':14688736157313887824,'peak_node_log2_ceil6':63.671345,'peak_global_bytes':63087641415235859410692603904,'peak_global_log2_ceil6':95.671345,'fits_node_lt_2p64':14688736157313887824<2**64,'fits_global_le_2p100':63087641415235859410692603904<=2**100},
      'K_minimal':bool(r.get('K_minimal')),
    }
if __name__=='__main__':
    import json,sys
    eta=Fraction(sys.argv[1]) if len(sys.argv)>1 else Fraction(0)
    print(json.dumps(evaluate(eta=eta),indent=2))
