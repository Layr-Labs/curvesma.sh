#!/usr/bin/env python3
"""V10/V11 primary row: certified lshdag4 best4 13-node/33-edge DAG + KCM2326 + cyclo5118.
Exact Fraction/Decimal replay outside Lean; conditional/model-relative (lazy/noncanonical cyclo table billing).
V11 keeps the exact primary claim 87083544/total_ir unchanged and fixes D2 component
allocation: components sum exactly to total_ir via ceil-of-sum reconciliation in preproc."""
import copy, json, sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import ledger as L
from ledger_prob import ceil_frac, frac, frac_s, log2_ratio, ceil_micro, exp_neg_upper

CAND = {"schema":"cr-algo22-lshdag4/cand-v1","name":"best33_target3_idx7",
 "pool_closure":[0,1,2,7,12,13,14,16,18,21,22,29,37],
 "active":[0,1,2,7,12,13,14,16,18,21,22,29,37],
 "nodes":[[[1,0],"root",[]],[[0,1],"root",[]],[[2,0],"sqr",[0]],[[0,2],"sqr",[1]],[[1,1],"mul",[0,1]],[[2,1],"mul",[2,1]],[[1,2],"mul",[0,3]],[[0,3],"mul",[1,3]],[[1,3],"mul",[6,1]],[[4,1],"mul",[2,5]],[[1,4],"mul",[6,3]],[[2,4],"sqr",[6]],[[2,6],"sqr",[8]]],
 "edges_original_order":[[0,3],[6,3],[0,6],[6,1],[2,1],[2,6],[0,11],[1,11],[2,3],[8,11],[8,1],[8,2],[4,11],[0,4],[4,3],[8,4],[1,12],[6,12],[2,12],[0,12],[8,3],[5,12],[5,4],[5,11],[0,5],[1,5],[5,6],[10,2],[10,3],[10,9],[9,2],[4,10],[7,0]]}
EXPECT = {
 "kcm_ir": 2326,
 "cyclo_ir": 5118,
 "total_ir": 327935746356661026783083206759,
 "exact_ub": "87.083543637117890804847034910805761753571176780355426570775872139582795932398853745464739810748588477444386746093467128905805769823899793773",
 "claim_c6": 87083544,
 "p_run_floor9": 0.999551873,
 "p_gate_floor9": 0.390174848,
 "p_succ_floor9": 0.390000001,
 "K_gate": 132769620966804613167819284509279634400,
 "census_end": [264,49,4,154],
 "conj": [2,7,11,13,24,30,31,32],
}

def _ds_hit(s1,two_s2):
    if s1<=0: return Fraction(0)
    if two_s2<=0: return min(Fraction(1),s1)
    k=int(two_s2/s1)+1
    if k<1: k=1
    theta=two_s2/Fraction(k)
    return min(Fraction(1),(Fraction(2)*s1-theta)/Fraction(k+1))

def _census(edges):
    from itertools import combinations
    verts=sorted({v for e in edges for v in e}); n=len(edges)
    out=[(0,0,0,0)]; chosen=set(); c1=c2=c3=sh=0
    for m,(u,v) in enumerate(edges):
        for a,b in edges[:m]:
            if (a==u or a==v or b==u or b==v) and len({u,v,a,b})==3: sh+=1
        newset=chosen | {tuple(sorted((u,v)))}
        for others in combinations([x for x in verts if x not in (u,v)],2):
            a,b=others; ss=(u,v,a,b); q=tuple(sorted(ss))
            def mt(S):
                cnt=0
                for p,r in (((q[0],q[1]),(q[2],q[3])),((q[0],q[2]),(q[1],q[3])),((q[0],q[3]),(q[1],q[2]))):
                    if tuple(sorted(p)) in S and tuple(sorted(r)) in S: cnt+=1
                return cnt
            om,nm=mt(chosen),mt(newset)
            if nm!=om:
                if om==0 and nm==1: c1+=1
                elif om==1 and nm==2: c1-=1; c2+=1
                elif om==2 and nm==3: c2-=1; c3+=1
                else: raise RuntimeError((om,nm))
        chosen=newset; out.append((c1,c2,c3,sh))
    return out

def _conj(seq):
    Ls=set(); Rs=set(); seen=set(); out=[]
    for m,(u,v) in enumerate(seq):
        Ls.add(u); Rs.add(v)
        for x in (u,v):
            if x in Ls and x in Rs and x not in seen: seen.add(x); out.append(m)
    return tuple(out)

def _eval(cand, kcm=2326, eta=Fraction(497,500), extra_root=108, leaf=14486, cyclo=5118, field=394):
    cl=L.CleanLedger(); geom=cl.geom; core=cl.core; c=core["constants"]
    r=int(c["r_hex"],16); d=geom.d; DS=geom.D_SURV; DI=geom.D_INS; Pl=c["P_len"]; N2=c["N2"]
    sc=2*Pl-3*N2+2; SF=Fraction(sc,N2); ep=1-SF
    P1=SF*SF; P2=1-4*ep**2+Fraction(10,3)*ep**3; pl=Fraction(1868,1869)
    p1,p2=P1*pl,P2*pl; Q1=p1*Fraction(r,r-1); Q2=p2*Fraction(r,r-1)
    QS=Q2*Fraction(d-2,d); LS=Fraction(d**3,r)
    edges=[tuple(e) for e in cand["edges_original_order"]]
    n=len(edges); total=n+14
    cens=_census(edges)
    lams=[]
    for m in range(n+1):
        c1,c2,c3,sh=cens[m]
        lams.append(LS*(Q1*c1+Q2*(c2+c3+Fraction(sh,2))+QS*Fraction(m,4)))
    base=lams[n]
    for k in range(1,total-n):
        lams.append(base+LS*(Q1*(n*k+k*(k-1)//2)+Q2*Fraction(k,4)))
    lams=lams[:total]
    pin=core["probability_pin"]; pbad=frac(pin["p_bad_tot"])
    sampler=frac(pin["sampler_loss"]); target=frac(f"{pin['target_num']}/{pin['target_den']}")
    def uncond_seq(ne,tot):
        lam1=Fraction(DS*DS*d,r)*pl; Sp=Fraction(1); Mp=ne; surv=[Fraction(1)]*ne
        for _ in range(2):
            mb=7; pS=Fraction(Mp*DS*d,r)*pl; me=Fraction(Mp)*lam1
            two=(me*me-Fraction(DS)*pS*pS)/(pl*pl); pe=_ds_hit(me,two)
            for ti in range(mb):
                mt=Fraction(ti*Mp)*lam1
                if mt==0: surv.append(min(Fraction(1),Sp+pbad))
                else:
                    tt=(mt*mt-Fraction(ti*DS)*pS*pS)/(pl*pl)
                    surv.append(min(Fraction(1),Sp*min(1-_ds_hit(mt,tt),(1-pe)**ti)+pbad))
            mub=Fraction(mb*Mp)*lam1; t2b=(mub*mub-Fraction(mb*DS)*pS*pS)/(pl*pl)
            Sp*=min(1-_ds_hit(mub,t2b),(1-pe)**mb); Mp+=mb
        return surv[:tot],Fraction(1)-Sp
    unc,cov=uncond_seq(n,total)
    surv=[Fraction(1) if lams[m]==0 else min(unc[m],exp_neg_upper(eta*lams[m])+pbad) for m in range(total)]
    parents={i:tuple(nd[2]) for i,nd in enumerate(cand["nodes"])}
    kinds={i:nd[1] for i,nd in enumerate(cand["nodes"])}
    anc={}
    for i in parents:
        seen=set(); st=[i]
        while st:
            x=st.pop()
            if x in seen: continue
            seen.add(x); st.extend(parents.get(x,()))
        anc[i]=seen
    first={}; fc=[]; seen=set()
    for idx,(u,v) in enumerate(edges):
        add=0
        for x in (u,v):
            if x not in seen: seen.add(x); first[x]=idx; add+=1
        fc.append(add)
    eF=sum(surv[m]*fc[m] for m in range(n))+sum(surv[m]*2 for m in range(n,total))
    eM=sum(surv,Fraction(0)); ePrior=sum(surv[m]*Fraction(2*m+1,2) for m in range(total))
    conj=_conj(edges); eConj=sum((surv[p] for p in conj),Fraction(0)); tail=sum(surv[n:total],Fraction(0))
    nw={}
    for x,midx in first.items():
        w=surv[midx]
        for nd in anc.get(x,{x}):
            if w>nw.get(nd,Fraction(0)): nw[nd]=w
    sqw=sum((nw.get(i,Fraction(0)) for i in kinds if kinds[i]=='sqr'),Fraction(0))
    mulw=sum((nw.get(i,Fraction(0)) for i in kinds if kinds[i]=='mul'),Fraction(0))
    # recompute pinned v8 full42 baseline probability pieces for conservative p_bad/bucket_ovf
    base_unc,base_cov=uncond_seq(42,56)
    def fp_cap(tot):
        ntot=tot*DI; nc=(r-1)//d
        el=Fraction(ntot*(ntot-1),2*2**157); epd=Fraction(ntot*(ntot-1)*2**150,nc*(nc-1))
        return (el+epd)/Fraction(1<<31),el,epd
    base_fp,_,_=fp_cap(56)
    buck_ovf=max(Fraction(0),base_cov-pbad-base_fp-sampler-frac(pin["p_run_lb"]))
    fp,_,_=fp_cap(total)
    p_run=cov-pbad-buck_ovf-fp-sampler
    k_gate=ceil_frac(target*Fraction(2**128)/p_run)
    p_gate=Fraction(k_gate,2**128); p_succ=p_gate*p_run
    tag_rates=L._tag_rates('honest'); base_rates=L._base_rates('honest')
    fwd_ir,inv_ir=L.transform_instructions(geom,cl.base_sched,cl.opt_sched,1015,634,tag_rates,base_rates=base_rates,clean_post=True)
    n_orb=geom.d//12; steps={'root':3*leaf+1841,'sqr':cyclo+94,'mul':leaf+94,'kcm':kcm}
    leaf_cond=n_orb*((2+2*tail)*steps['root']+sqw*steps['sqr']+mulw*steps['mul']+eF*steps['kcm'])
    pre=cl.honest_preproc(leaf,field,True); pinned_pre=int(pre['preproc_total_ir']); setup=int(c['setup_ir']); rr=c['rates']
    buckets={'inv_ntt':eM*inv_ir,'fwd_ntt':eF*fwd_ir,'fwd_leaf':leaf_cond,
      'crt10_tab5':eM*DS*cl.crt_rate,'shard_route':eM*DI*cl.shard_rate,
      'bpc_route':eF*rr['fwd_route']+eM*rr['inv_route']+eConj*rr['conj_1v'],
      'chain_hash':eM*cl.chain_base_rate*DI+ePrior*cl.scan_rate,
      'preproc':Fraction(pinned_pre),'prologues':eF*rr['fwd_pro']+eM*rr['inv_pro'],'aux_stream':Fraction(0)}
    sum_b=sum(buckets.values(),Fraction(0))
    total_ir=ceil_frac(p_gate*sum_b+setup+16)+int(extra_root)
    log2_val=log2_ratio(total_ir,2000,140); c6=ceil_micro(log2_val)
    # D2 fix: exact component allocation; sum(components)==total_ir.
    comps={name:ceil_frac(p_gate*b) for name,b in buckets.items()}
    comps['preproc'] += setup + 16 + int(extra_root)
    recon = total_ir - sum(comps.values())
    comps['preproc'] += recon
    assert sum(comps.values()) == total_ir
    verdict=bool(c6==ceil_micro(log2_val) and Decimal(c6)/1000000>=log2_val>Decimal(c6-1)/1000000)
    return {'profile':'v10_best4_lshdag4_cyclo5118_kcm2326','eta':f'{eta.numerator}/{eta.denominator}',
      'survival_origin':'exact_recomputed_best4_dag','leaf_ir':leaf,'cyclo_ir':cyclo,'kcm_ir':kcm,
      'extra_root_ir':int(extra_root),'field_mul_mont':int(field),'ntt_mode':'honest','steps':steps,
      'eF':frac_s(eF),'eM':frac_s(eM),'eConj':frac_s(eConj),'ePrior':frac_s(ePrior),
      'tail_sum':frac_s(tail),'sqr_weight':frac_s(sqw),'mul_weight':frac_s(mulw),
      'fwd_ir':frac_s(fwd_ir),'inv_ir':frac_s(inv_ir),
      'buckets':{k:frac_s(v) for k,v in buckets.items()},'components':comps,
      'component_formula':'ceil(p_gate*b_i) for i!=preproc; preproc=ceil(p_gate*b_preproc)+setup_ir+16+extra_root_ir+ceil_of_sum_reconcile; sum(components)==total_ir',
      'component_rounding_reconcile_ir':recon,'sum_buckets':frac_s(sum_b),
      'total_ir':total_ir,'exact_ub':str(log2_val),'claim_c6':c6,
      'certify_claim_c6':verdict,'certify_claim_c6_minus_1':bool(Decimal(c6-1)/1000000>=log2_val),
      'leaf_meta':{'n_orb':n_orb,'root_weight':frac_s(2+2*tail),'sqr_weight':frac_s(sqw),'mul_weight':frac_s(mulw)},
      'memory':cl.memory('best'),'preproc':pre,
      'p_run':frac_s(p_run),'p_gate':frac_s(p_gate),'p_succ':frac_s(p_succ),'K_gate':k_gate,'K_minimal':bool(p_succ>=target and Fraction(k_gate-1,2**128)*p_run<target),
      'fp_cap':frac_s(fp),'p_bad':frac_s(pbad),'bucket_ovf':frac_s(buck_ovf),'census_end':list(cens[-1]),'conj':list(conj),'total_stages':total}

def primary_row():
    r=_eval(CAND,2326)
    assert r['total_ir']==EXPECT['total_ir'],(r['total_ir'],EXPECT['total_ir'])
    assert r['exact_ub']==EXPECT['exact_ub']
    assert r['claim_c6']==EXPECT['claim_c6']
    assert r['K_gate']==EXPECT['K_gate']
    assert r['cyclo_ir']==EXPECT['cyclo_ir'] and r['kcm_ir']==EXPECT['kcm_ir']
    assert int(frac(r['p_run'])*10**9)/1e9==EXPECT['p_run_floor9']
    assert int(frac(r['p_gate'])*10**9)/1e9==EXPECT['p_gate_floor9']
    assert int(frac(r['p_succ'])*10**9)/1e9==EXPECT['p_succ_floor9']
    assert r['census_end']==EXPECT['census_end'] and r['conj']==EXPECT['conj']
    return r

if __name__=='__main__':
    r=primary_row()
    print(json.dumps({**{k:r[k] for k in ('total_ir','exact_ub','claim_c6','K_gate')},'p_run':r['p_run'],'p_gate':r['p_gate'],'p_succ':r['p_succ']},default=str))
    print('SELECTED_V10',r['leaf_ir'],r['cyclo_ir'],r['kcm_ir'],r['total_ir'],r['exact_ub'][:24],r['claim_c6'])
