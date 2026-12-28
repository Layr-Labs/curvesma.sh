#!/usr/bin/env python3
"""Self-contained derivation/replay audit for v15 OPT+production-tablebuild exact17 fast stage + real emittedhybrid3 IO + own raw-supported HSC eta990 + leaf10/cyclo5118/KCM2326/best4 conditional scaffold."""
import base64, hashlib, json, lzma, math, re, sys
from fractions import Fraction
from pathlib import Path
HERE = Path(__file__).resolve().parent
PKG = HERE if (HERE/"submission.json").exists() else (HERE/"files" if (HERE/"files"/"submission.json").exists() else HERE)
if str(PKG) not in sys.path: sys.path.insert(0, str(PKG))
import canon_guard, ledger, ledger_prob, v10_primary, v12_primary, v15_primary
sys.set_int_max_str_digits(0)
f = ledger_prob.frac

def scan_text(txt):
    x18=ls=bad=ins=0
    for line in txt.splitlines():
        code=line.split("//")[0]
        if ".quad" in code: continue
        if re.search(r"\bx18\b",code): x18+=1
        if re.match(r"^\s*[a-zA-Z][a-zA-Z0-9_.]*(?:\s|$)",code): ins+=1
        ls+=len(re.findall(r"\b(ld64b|st64b)\b",code))
        for mm in re.finditer(r"\b(ld64b|st64b)\s+x(\d+)\s*,\s*\[x(\d+)",code):
            dst,base=int(mm.group(2)),int(mm.group(3))
            if base==18 or dst<=18<dst+8: bad+=1
    return {"insns":ins,"x18_lines":x18,"ls64_ops":ls,"ls64_x18_bad":bad}

def _emitted_fwd_inv(geom, opt_sched, C):
    """Independent block-schedule rate replay under emitted base0/tags1791/mix patch."""
    sz=geom.sizes(); tags={k:Fraction(1791) for k in ("ct_bar","ct_nb_p","ct_nb_m","gs","ct_untw")}
    bot={"bp2b_u":"bp2b_u_bot","bp2b_t":"bp2b_t_bot","ip1_ct":"ip1_ct_bot","io1":"io1_bot"}
    def bl(ne,tg): return Fraction(ne)*(sum(tags[t] for t in tg))/256
    fw=Fraction(0); iv=Fraction(0)
    iv += 10*bl(geom.N,("gs","gs","gs","ct_untw"))
    for sc in opt_sched:
        for field,ne in (("bo1_u",sz["d_u"]),("bo1_t",sz["d_t"]),("bo2_u",sz["d3_u"]),("bo2_u",sz["d4_u"]),
                         ("bo2_t",sz["d3_t"]),("bo2_t",sz["d4_t"]),("bp1_u",sz["N_half"]),("bp1_t",sz["N_half"]),
                         ("bp2a_u",sz["N_half"]),("bp2a_t",sz["N_half"]),("bp2b_u",sz["N_half"]),("bp2b_t",sz["N_half"]),
                         ("ip2a_ct",sz["N"]),("ip1_ct",sz["N"]),("io2",sz["D_SURV"]),("io1",sz["D_SURV"])):
            val=bl(ne,sc[field])
            if field in ("io2","io1","ip2a_ct","ip1_ct"): iv+=val
            else: fw+=val
    patch=v12_primary.EMIT_PATCH_MIX
    cr=lambda k: patch[k]
    ir_fwd12=ledger_prob.ceil_frac(Fraction(geom.d)*cr("fwd12"))
    ir_inv12=ledger_prob.ceil_frac(Fraction(geom.D_SURV)*cr("inv12"))
    ir_dft6_f=ledger_prob.ceil_frac(Fraction(geom.N3)*cr("dft6_3in"))+ledger_prob.ceil_frac(Fraction(geom.N4)*cr("dft6_4in"))
    ir_idft6=ledger_prob.ceil_frac(Fraction(geom.N)*cr("idft6"))
    ir_fold=ledger_prob.ceil_frac(Fraction(geom.D_SURV)*cr("fold"))
    ir_cmq_in=ledger_prob.ceil_frac(Fraction(geom.d)*cr("cmq_in"))
    ir_cmq_out=ledger_prob.ceil_frac(Fraction(geom.N)*cr("cmq_out"))
    twpr=C["profile_derivations"]["transforms"]["twiddle_regen"]
    tw_body_prime=2*(int(twpr["S4096"])+int(twpr["S32768"]))
    tw_regen_prime=geom.P_proc*tw_body_prime*int(twpr["pair_ir"])
    fw += 10*(ir_fwd12+ir_dft6_f+ir_cmq_in)
    iv += 10*(ir_inv12+ir_idft6+ir_fold+ir_cmq_out+tw_regen_prime)
    return fw,iv

def _independent_row(leaf, C, S, mode='opt', table_rate=Fraction(22437576714939277,985162418487269), table_per_node=False, eta=Fraction(99,100)):
    geom=ledger.Geometry(C["constants"]); base,opt=geom.schedules(C)
    # v13 exact 17-stage addendum production model + real emittedhybrid3 extra-stage IO (independent replay)
    N=geom.N
    def c8(v,P,c):
        if c<=0 or P<=0: return 0
        if P==1: return (43+469*c) if v=='tw' else (34+372*c)
        if P==6: return (35+2797*c) if v=='tw' else (34+2122*c)
        if v=='tw': return 35+c*((30+463*P) if P%4==0 else (31+466*P))
        return 34+c*((21+347*P) if P%4==0 else (22+350*P))
    def c6(v,P,c):
        if c<=0 or P<=0: return 0
        if P==1: return (39+466*c) if v=='tw' else (39+330*c)
        return 29+c*((16+466*P) if v=='tw' else (15+331*P))
    F=[6]+[8]*16; PL=6*8**16; R=Fraction(0)
    for l in range(17):
        P=1
        for ff in F[:l]: P*=ff
        r=F[l]; M=PL//(P*r); n0=6*(M-1)//7
        fn=c8 if r==8 else c6
        cost=fn('untw',P,1)+(fn('tw',P,n0) if n0>0 else 0)+(fn('tw',P,M-1-n0) if M-1-n0>0 else 0)
        R+=Fraction(cost*32,PL)
    assert R==Fraction(555958316053374617,17592186044416)
    ntt=Fraction(10)*Fraction(N,256)*R
    fw=ntt+Fraction(10)*N*(Fraction(97565,6144)+Fraction(7705,6144))
    iv=ntt+Fraction(10)*N*(Fraction(6481,384)+Fraction(7705,6144)+Fraction(69923,6144)+Fraction(7425,2048)+Fraction(721,192)+Fraction(26503,3072))
    assert int(fw)==30591432733008009054922997760 and int(iv)==36768536016841855650811084800
    c=C["constants"]; rr=int(c["r_hex"],16); P_len=c["P_len"]; N2=c["N2"]; d=geom.d; DS=geom.D_SURV; DI=geom.D_INS
    sc=2*P_len-3*N2+2; SF=Fraction(sc,N2); ep=1-SF; P1=SF*SF; P2=1-4*ep**2+Fraction(10,3)*ep**3
    pl=Fraction(1868,1869); p1,p2=P1*pl,P2*pl; Q1=p1*Fraction(rr,rr-1); Q2=p2*Fraction(rr,rr-1)
    QS=Q2*Fraction(d-2,d); LS=Fraction(d**3,rr)
    edges=[tuple(e) for e in v10_primary.CAND["edges_original_order"]]
    n=len(edges); total_st=n+14; cens=v10_primary._census(edges); lams=[]
    for m in range(n+1):
        c1,c2,c3,sh=cens[m]
        lams.append(LS*(Q1*c1+Q2*(c2+c3+Fraction(sh,2))+QS*Fraction(m,4)))
    base_lam=lams[n]
    for k in range(1,total_st-n):
        lams.append(base_lam+LS*(Q1*(n*k+k*(k-1)//2)+Q2*Fraction(k,4)))
    lams=lams[:total_st]
    pin=C["probability_pin"]; pbad=f(pin["p_bad_tot"]); sampler=f(pin["sampler_loss"])
    target=f(f"{pin['target_num']}/{pin['target_den']}")
    def ds_hit(s1,two_s2):
        if s1<=0: return Fraction(0)
        if two_s2<=0: return min(Fraction(1),s1)
        k=int(two_s2/s1)+1
        if k<1: k=1
        th=two_s2/Fraction(k)
        return min(Fraction(1),(Fraction(2)*s1-th)/Fraction(k+1))
    def uncond_seq(ne,tot):
        lam1=Fraction(DS*DS*d,rr)*pl; Sp=Fraction(1); Mp=ne; surv=[Fraction(1)]*ne
        for _ in range(2):
            mb=7; pS=Fraction(Mp*DS*d,rr)*pl; me=Fraction(Mp)*lam1
            two=(me*me-Fraction(DS)*pS*pS)/(pl*pl); pe=ds_hit(me,two)
            for ti in range(mb):
                mt=Fraction(ti*Mp)*lam1
                if mt==0: surv.append(min(Fraction(1),Sp+pbad))
                else:
                    tt=(mt*mt-Fraction(ti*DS)*pS*pS)/(pl*pl)
                    surv.append(min(Fraction(1),Sp*min(1-ds_hit(mt,tt),(1-pe)**ti)+pbad))
            mub=Fraction(mb*Mp)*lam1; t2=(mub*mub-Fraction(mb*DS)*pS*pS)/(pl*pl)
            Sp*=min(1-ds_hit(mub,t2),(1-pe)**mb); Mp+=mb
        return surv[:tot],Fraction(1)-Sp
    unc,cov=uncond_seq(n,total_st); base_unc,base_cov=uncond_seq(42,56)
    surv=[Fraction(1) if lams[m]==0 else min(unc[m],ledger_prob.exp_neg_upper(eta*lams[m])+pbad) for m in range(total_st)]
    parents={i:tuple(nd[2]) for i,nd in enumerate(v10_primary.CAND["nodes"])}
    kinds={i:nd[1] for i,nd in enumerate(v10_primary.CAND["nodes"])}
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
    eF=sum(surv[m]*fc[m] for m in range(n))+sum(surv[m]*2 for m in range(n,total_st))
    eM=sum(surv,Fraction(0)); eConj=sum((surv[p] for p in v10_primary._conj(edges)),Fraction(0))
    ePrior=sum(surv[m]*Fraction(2*m+1,2) for m in range(total_st))
    tail=sum(surv[n:total_st],Fraction(0))
    nw={}
    for x,midx in first.items():
        w=surv[midx]
        for nd in anc.get(x,{x}):
            if w>nw.get(nd,Fraction(0)): nw[nd]=w
    sqw=sum((nw.get(i,Fraction(0)) for i in kinds if kinds[i]=="sqr"),Fraction(0))
    mulw=sum((nw.get(i,Fraction(0)) for i in kinds if kinds[i]=="mul"),Fraction(0))
    def fp_cap(tot):
        ntot=tot*DI; nc=(rr-1)//d
        el=Fraction(ntot*(ntot-1),2*2**157); epd=Fraction(ntot*(ntot-1)*2**150,nc*(nc-1))
        return (el+epd)/Fraction(1<<31),el,epd
    base_fp,_,_=fp_cap(56); buck_ovf=max(Fraction(0),base_cov-pbad-base_fp-sampler-f(pin["p_run_lb"]))
    fp,_,_=fp_cap(total_st); prun=cov-pbad-buck_ovf-fp-sampler
    kg=ledger_prob.ceil_frac(target*Fraction(1<<128)/prun); pg=Fraction(kg,1<<28*0+128)
    steps={"root":3*leaf+1841,"sqr":5118+94,"mul":leaf+94,"kcm":2326}
    no=d//12
    leaf_cond=no*((2+2*tail)*steps["root"]+sqw*steps["sqr"]+mulw*steps["mul"]+eF*steps["kcm"])
    pre=ledger.CleanLedger().honest_preproc(leaf,394,True)
    r=c["rates"]
    if mode=='opt':
        crt_rate=Fraction(317,16); shard_rate=Fraction(16); chain_base=Fraction(23,4); bpc_conj=False
    elif mode=='base':
        crt_rate=Fraction(425,8); shard_rate=Fraction(35,2); chain_base=Fraction(14); bpc_conj=True
    else:
        raise KeyError(mode)
    scan=Fraction(DI*DI)*(Fraction(14*2,geom.P_proc*(1<<57))+Fraction(20*2,geom.P_proc*(1<<57)*(1<<48)))
    bpc=eF*r["fwd_route"]+eM*r["inv_route"]+(eConj*r["conj_1v"] if bpc_conj else Fraction(0))
    table=Fraction(39406496739490760)*table_rate*(int(c["P_proc"]) if table_per_node else 1)
    buckets={
      "inv_ntt":eM*iv, "fwd_ntt":eF*fw, "fwd_leaf":leaf_cond,
      "crt10_tab5":eM*DS*crt_rate, "shard_route":eM*shard_rate*DI,
      "bpc_route":bpc,
      "chain_hash":eM*chain_base*DI+ePrior*scan,
      "preproc":Fraction(int(pre["preproc_total_ir"])),
      "prologues":eF*r["fwd_pro"]+eM*r["inv_pro"], "aux_stream":Fraction(0),
      "emitted_table_preproc_bound":table}
    sum_b=sum(buckets.values(),Fraction(0))
    total_ir=ledger_prob.ceil_frac(pg*sum_b+int(c["setup_ir"])+16)+108
    from decimal import Decimal, localcontext, ROUND_CEILING
    with localcontext() as box:
        box.prec=280
        l2=(Decimal(total_ir).ln()-Decimal(2000).ln())/Decimal(2).ln()
        ubstr=str(l2.quantize(Decimal(1).scaleb(-200),rounding=ROUND_CEILING))
    c6=ledger_prob.ceil_micro(l2)
    return {"fwd_ir":fw,"inv_ir":iv,"buckets":buckets,"p_gate":pg,"p_run":prun,"sum_buckets":sum_b,"total_ir":total_ir,"exact_ub":ubstr,"claim_c6":c6}

def _hsc_nll(h,M,lam,eta):
    S=[1.0]
    for x in lam: S.append(math.exp(-eta*x))
    t=0.0
    for m in range(1,M+1):
        n=h[m]
        if n:
            p=S[m-1]-S[m]
            if p<=0: return 1e300
            t+=n*math.log(p)
    c=h[M+1]
    return -(t+(c*math.log(max(S[-1],1e-300)) if c else 0.0))
def _hsc_fit(h,M,lam):
    lo,hi=0.5,1.15; g=(math.sqrt(5)-1)/2
    c=hi-g*(hi-lo); d=lo+g*(hi-lo); fc=_hsc_nll(h,M,lam,c); fd=_hsc_nll(h,M,lam,d)
    for _ in range(80):
        if fc<fd: hi=d; d=c; fd=fc; c=hi-g*(hi-lo); fc=_hsc_nll(h,M,lam,c)
        else: lo=c; c=d; fc=fd; d=lo+g*(hi-lo); fd=_hsc_nll(h,M,lam,d)
    e=(lo+hi)/2; q=1e-4; f0=_hsc_nll(h,M,lam,e); fp=_hsc_nll(h,M,lam,e+q); fm=_hsc_nll(h,M,lam,e-q)
    inf=(fp-2*f0+fm)/(q*q); se=1/math.sqrt(inf) if inf>0 else float('nan')
    S=[1.0]
    for x in lam: S.append(math.exp(-e*x))
    obs=[h[m] for m in range(1,M+1)]+[h[M+1]]; N=sum(obs)
    ps=[S[m-1]-S[m] for m in range(1,M+1)]+[S[-1]]
    chi=0.0; nb=0
    for n,p in zip(obs,ps):
        if n>0: E=N*p; chi+=(n-E)**2/E; nb+=1
    return e,se,chi,nb-2,nb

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
def _d8_residual_errors(C,K,KM):
    e=[]; TB='22437576714939277/985162418487269'; CLAIM=86832965; TOTAL=275649401315794338166601409334; UB=K['v15_primary']['exact_ub']
    cr=C.get('candidate_rates',{})
    if cr.get('primary_claim_c6')!=CLAIM: e.append('cr_claim')
    if cr.get('primary_total_ir')!=TOTAL: e.append('cr_total')
    if cr.get('primary_exact_ub')!=UB: e.append('cr_ub')
    if cr.get('status')!='primary_v15_best4_production_tablebuild_exact17_addendum_opt_hsc_eta990_conditional_dnc_top': e.append('cr_status')
    cl=str(cr.get('label',''))
    if 'V15 primary' not in cl or '86832965' not in cl or TB not in cl or '95678/4083' in cl or 'not emitted' in cl.lower(): e.append('cr_label')
    note=str(K.get('note',''))
    if 'V15 primary' not in note or TB not in note or 'eta=990/1000' not in note or 'not emitted' in note.lower(): e.append('ka_note')
    la=K.get('labels',{}); lc=str(la.get('conditional','')); lp=str(la.get('proven',''))
    if 'production tablebuild NOT emitted' in lc or 'H-SC(990/1000)' not in lc or 'OPT semantic premises' not in lc: e.append('ka_labels_conditional')
    if 'H2 tablebuilder 60/60' in lp or not all(t in lp for t in ('20/20','80/80','1897','production F=[6]+[8]*16','corrected EXTR')): e.append('ka_labels_proven')
    tbe=K.get('tablebuild_evidence',{}); tbm=tbe.get('measured',{})
    if not (tbm.get('production_build_emitted') is True and tbm.get('production_inventory_ready') is True and tbm.get('primary_table_rate')==TB and tbm.get('primary_table_bound_ir')==897503068597571080 and 'HARDWARE-FAITHFUL CORRECTED' in str(tbe.get('status','')) and 'NOT emitted' not in str(tbe.get('status',''))): e.append('ka_tablebuild_evidence')
    if tbe!=KM.get('tablebuild_evidence'): e.append('ka_tablebuild_evidence_drift')
    rs=K.get('rates_and_steps',{}); rp=rs.get('rates_primary',{}); ps=str(rs.get('profile_source',''))
    if 'production F=[6]+[8]*16' not in ps or TB not in ps or '95678/4083' in ps or 'eta=990/1000' not in ps: e.append('ka_profile_source')
    if rp.get('table_rate_worst')!=TB: e.append('ka_table_rate_worst')
    if rp.get('table_rate_h2_historical')!='95678/4083': e.append('ka_table_rate_h2_hist')
    pe=K.get('profile23_buckets_evidence',{}); po=pe.get('opt_row',{})
    if po.get('claim_c6')!=CLAIM or po.get('total_ir')!=TOTAL or po.get('exact_ub')!=UB: e.append('ka_profile23_opt_row')
    pel=str(pe.get('labels',''))
    if 'V15' not in pel or '86832965' not in pel or 'not emitted' in pel.lower(): e.append('ka_profile23_labels')
    if 'OPT primary is 86832965' not in str(pe.get('base_verification',{}).get('note','')): e.append('ka_profile23_base_note')
    if 'HISTORICAL' not in str(pe.get('opt_row_historical_v14',{}).get('status','')): e.append('ka_profile23_hist_label')
    pg=K.get('profile_geometry_blocker',{})
    if pg.get('preproc_pair_ir')!=TB or str(pg.get('preproc_table_ir'))!='897503068597571080': e.append('ka_pg_preproc')
    pgn=str(pg.get('note',''))
    if 'V15' not in pgn or TB not in pgn or 'NOT emitted' in pgn: e.append('ka_pg_note')
    ts=pg.get('v14_non_ntt_buckets',{}).get('table_sharing',{})
    if ts.get('pair_ir_primary')!=TB or ts.get('production_build_emitted') is not True or ts.get('production_inventory_ready') is not True: e.append('ka_pg_table_sharing')
    tss=str(ts.get('status',''))
    if 'V15' not in tss or 'PRODUCTION' not in tss or 'NOT emitted' in tss: e.append('ka_pg_table_sharing_status')
    se=K.get('stageexactint_evidence',{})
    if se.get('historical_v14_snapshot') is not True or 'HISTORICAL V14' not in str(se.get('status','')) or 'DNC' not in str(se.get('status','')): e.append('ka_stageexact_hist_label')
    tb=C.get('profile_derivations',{}).get('v14_direct_emitted_profile',{}); tbs=str(tb.get('table',{}).get('tablebuild_status',''))
    if 'PRODUCTION' not in tbs or TB not in tbs or 'NOT emitted' in tbs: e.append('dc_tablebuild_status')
    pb=tb.get('profile23_buckets',{})
    for nm,obj in (('pb_labels',pb),('digest_labels',pb.get('digest',{})),('pb_opt_row',pb.get('opt_row',{})),('digest_opt_row',pb.get('digest',{}).get('opt_row',{}))):
        s=str(obj.get('labels',''))
        if 'HISTORICAL V14' not in s or 'DNC' not in s or '86832965' not in s: e.append('dc_'+nm)
    row=KM.get('conditional_rows',{}).get('v13_profile23_buckets_opt_leaf10avg',{}); st=str(row.get('status',''))
    if 'HISTORICAL V14' not in st or 'DNC' not in st or '86832965' not in st or 'V14 PRIMARY' in st or 'not emitted' in st.lower(): e.append('km_v13_row_status')
    bn=str(KM.get('profile23_buckets_evidence',{}).get('base_verification',{}).get('note',''))
    if 'OPT primary is 86832965' not in bn or 'V15' not in bn or '86831013' in bn.replace('historical V14 86831013 retained DNC only',''): e.append('km_base_note')
    return e
def _proof_tb_errors(proof,items,combined_scan):
    e=[]
    lines=[l for l in proof.splitlines() if l.startswith('- Tablebuild-prod embedded evidence')]
    if len(lines)!=1: return ['line_count']
    line=lines[0]
    for nm,h in PROOF_TB_HASHES.items():
        if h not in line: e.append('missing_'+nm)
        it=items.get(nm)
        if it is None or it[0].get('sha256')!=h: e.append('bundle_'+nm)
    for bad in STALE_PROOF_HASHES:
        if bad in proof: e.append('stale_'+bad[:12])
    if '201,063' not in line: e.append('insns')
    if '13,006' not in line: e.append('ls64')
    if combined_scan.get('insns')!=201063 or combined_scan.get('ls64_ops')!=13006 or combined_scan.get('x18_lines')!=0: e.append('scan_summary')
    return e
def _summary_drift_errors(sumj,items):
    e=[]; fh=sumj.get('file_hashes',{})
    mp={'work/tbF.S':'tablebuild_prod_tbF.S','work/tbF.o':'tablebuild_prod_tbF.o','work/meta.json':'tablebuild_prod_meta.json','work/parity_3072_all.json':'tablebuild_prod_parity_3072_all.json','work/rows_all.json':'tablebuild_prod_rows_all.json','work/stages_all.json':'tablebuild_prod_stages_all.json','work/exact_ir.json':'tablebuild_prod_exact_ir.json','tbgenF.py':'tablebuild_prod_tbgenF.py','emuF.py':'tablebuild_prod_emuF.py'}
    for k,nm in mp.items():
        it=items.get(nm)
        if it is None or fh.get(k)!=it[0].get('sha256'): e.append('drift_'+k)
    if 'D14' not in str(sumj.get('file_hashes_note','')): e.append('note')
    return e
def run_checks():
    C=json.loads((PKG/"data_core.json").read_text(encoding="ascii"))
    S=json.loads((PKG/"data_survival.json").read_text(encoding="ascii"))
    K=json.loads((PKG/"kernel_audit.json").read_text(encoding="ascii"))
    KM=json.loads((PKG/"kernels.json").read_text(encoding="ascii"))
    ch={}; hsc_summary={}
    c=C["constants"]; r=int(c["r_hex"],16); d=12*(1<<30)*856104967040627; N=12*(1<<30)*1688849860263936
    sc=2*1688849860263936-3*856104967040627+2; DS=d*sc//856104967040627; DI=(17*DS+15)//16
    nodes=v10_primary.CAND["nodes"]; edges=v10_primary.CAND["edges_original_order"]
    ch["geometry_best4"]=bool(len(nodes)==13 and len(set(map(tuple,edges)))==33 and len(edges)==33
        and c["C_ref"]==2000 and d==11030828506147952605003776 and N==21760664753063325144711168
        and DS==10428843987682818244214784 and DI==11080646736912994384478208)
    TB_PROD=Fraction(22437576714939277,985162418487269)
    pr=v15_primary.primary_row(); ar=v15_primary.avg_row()
    ind=_independent_row(Fraction(1152337,100),C,S,'opt',TB_PROD,False,Fraction(99,100))
    inda=_independent_row(Fraction(1152337,100),C,S,'opt',TB_PROD,False,Fraction(99,100))
    ch["v15_primary_exact"]=bool(pr["claim_c6"]==86832965 and pr["total_ir"]==275649401315794338166601409334
        and pr["exact_ub"]==KM["candidate_ledger_primary"]["exact_ub"]
        and pr["leaf_ir"]==Fraction(1152337,100) and pr["cyclo_ir"]==5118 and pr["kcm_ir"]==2326
        and sum(int(v) for v in pr["components"].values())==pr["total_ir"]
        and pr["certify_claim_c6"] and not pr["certify_claim_c6_minus_1"]
        and pr["K_minimal"] and pr["K_gate"]==132769620966804613167819284509279634400
        and int(f(pr["p_run"])*10**9)/10**9==0.999551873
        and int(f(pr["p_gate"])*10**9)/10**9==0.390174848
        and int(f(pr["p_succ"])*10**9)/10**9==0.390000001
        and pr["census_end"]==[264,49,4,154] and pr["conj"]==[2,7,11,13,24,30,31,32]
        and pr["table_rate_exact"]=="22437576714939277/985162418487269" and pr["table_pairs_total"]==39406496739490760
        and pr["tablebuild_production_total_ir"]==897503068597571080 and pr["tablebuild_rate_worst_n4096"]=="95678/4083"
        and pr["eta"]=="990/1000" and pr["eta_fraction"]=="99/100")
    ch["v15_avg_exact"]=bool(ar["claim_c6"]==86832965 and ar["total_ir"]==275649401315794338166601409334
        and ar["exact_ub"]==pr["exact_ub"])
    ch["independent_rate_replay"]=bool(int(f(pr["fwd_ir"]))==int(ind["fwd_ir"]) and int(f(pr["inv_ir"]))==int(ind["inv_ir"])
        and pr["total_ir"]==ind["total_ir"] and pr["exact_ub"]==ind["exact_ub"] and pr["claim_c6"]==ind["claim_c6"]
        and f(pr["sum_buckets"])==ind["sum_buckets"]
        and all(f(pr["buckets"][k])==v for k,v in ind["buckets"].items())
        and ar["total_ir"]==inda["total_ir"] and ar["claim_c6"]==inda["claim_c6"])
    # independent eta985/eta994/base replays
    ind985=_independent_row(Fraction(1152337,100),C,S,'opt',TB_PROD,False,Fraction(197,200))
    ind994=_independent_row(Fraction(1152337,100),C,S,'opt',TB_PROD,False,Fraction(497,500))
    indbase=_independent_row(Fraction(1152337,100),C,S,'base',TB_PROD,False,Fraction(99,100))
    sr=v15_primary.sensitivity_rows()
    ch["independent_semantic_probability_rows"]=bool(ind985["claim_c6"]==86835419 and ind985["total_ir"]==276118516645535725832795063469
        and ind994["claim_c6"]==86831013 and ind994["total_ir"]==275276578560380207708599366577
        and indbase["claim_c6"]==86844679 and indbase["total_ir"]==277896567259795510093646967598)
    ch["v15_sensitivity_rows"]=bool(sr["v15_threshold_leaf_12856"]["claim_c6"]==86852669 and sr["v15_threshold_plus1_12857"]["claim_c6"]==86852684
        and sr["v15_leaf14486_fails"]["claim_c6"]==86876409 and sr["v15_leaf14486_fails"]["total_ir"]==284076268350432359250844750781
        and sr["v15_leaf10avg_table_per_node"]["claim_c6"]==86840816 and sr["v15_leaf10avg_eta985"]["claim_c6"]==86835419
        and sr["v15_leaf10avg_eta994_historical"]["claim_c6"]==86831013 and sr["v15_leaf10avg_zeroHSC"]["claim_c6"]==88466751
        and sr["v15_sem_crt_base_only"]["claim_c6"]==86840279 and sr["v15_sem_shard_base_only"]["claim_c6"]==86833316
        and sr["v15_sem_chain_base_only"]["claim_c6"]==86834894 and sr["v15_sem_bpc_conj_only"]["claim_c6"]==86835113
        and sr["v15_sem_route_plus1"]["total_ir"]==275649401315794338166601409340
        and sr["v15_sem_prologue_plus1"]["total_ir"]==275649401315794338166601409340
        and sr["v15_sem_aux_1_per256e"]["claim_c6"]==86832995)
    v14r=v15_primary.v14_reference_row()
    ch["v14_historical_reference"]=bool(v14r["claim_c6"]==86831013 and v14r["total_ir"]==275276578560390320888344906036 and "HISTORICAL" in v14r["status"])
    v12r=v12_primary.primary_row()
    ch["v12_reference_row"]=bool(v12r["claim_c6"]==86879558 and v12r["total_ir"]==284696876340748397254285490722 and "DNC" in v12r["status"])
    v11=v10_primary.primary_row()
    ch["v11_reference_row"]=bool(v11["claim_c6"]==87083544 and v11["total_ir"]==327935746356661026783083206759
        and v11["leaf_ir"]==14486 and v11["cyclo_ir"]==5118 and v11["kcm_ir"]==2326)
    mix=v12_primary.mix_projection_row()
    ch["mix_projection_dnc"]=bool(mix["claim_c6"]==86796355 and mix["total_ir"]==268742447770131320613162512381 and "DNC" in mix["status"])
    # bundles
    items={}; raw_scan={}; bad_hashes=[]
    for bp in sorted(PKG.glob("asm_bundle_*.json")):
        obj=json.loads(bp.read_text(encoding="ascii"))
        for it in obj["items"]:
            name=it["name"]; raw=lzma.decompress(base64.b85decode(it["b85"]))
            if len(raw)!=it["bytes"] or hashlib.sha256(raw).hexdigest()!=it["sha256"]: bad_hashes.append(name)
            try: txt=raw.decode("ascii")
            except UnicodeDecodeError: txt=""
            if it["kind"].startswith("asm"):
                s=scan_text(txt)
                if s!=it["scan"]: bad_hashes.append(name+":scan")
            items[name]=(it,raw,txt)
    raw_asm=sorted(p for p in PKG.iterdir() if p.is_file() and p.name.endswith((".s",".S")))
    for p in raw_asm: raw_scan[p.name]=scan_text(p.read_text(encoding="ascii"))
    known={
      "eval11_leaf6.S":"09b20cdeb76c4995c246199b19d80f1010f46d647994889afc35d89c8f56abc6",
      "cyclo_clean.S":"9eba1c512e3d8acda5269aa35804963d429aaefab655d330401c59ed656a0ce8",
      "poststruct.S":"0532573294952ede8c92944a55ddff8bc5bf3c901183f85a9a99c305027bc42d",
      "prod_shave.S":"9a95cb0a0c60446a277be3673cf28dd2865d72059ec8e24b51d61d2141f1c8c2",
      "eval11_leaf7.S":"ea9e6916bb2454d4b67124c099e1dfa224396924fc5d3536edaadadbd4e0913a",
      "hy.S":"b5a1ae0d085982949857b9543be6f7a5358e120cd4815d28889b82da52418c5b",
      "bound.S":"2904e063de15344a906fe028be244a55e532d678ed78f248bcbfac90eb561b09",
      "extra.S":"2db092f23c98a259acc73a76194806a8f811687cf4912a07cb02fceb7297f738",
      "pointsoa_kernels.S":"615558ddbcfb3a20a7cf6c11e3a230f6c607884ad9e72285e5132b5d8838fe38",
      "gap_kernels_actual.S":"ca3745bf62c087dc41da7e4f08eb5e3c2682e013b97d3bee7f0d90adaaa3feda",
      "kcm2358_kernel.S":"98445f9c3d8dab282ce280440dd3bd4b211ce69d380b67411a3d29d0451161e0",
      "eval11_leaf10.S":"3579f1397e0067f280f6cb87f35697d657fcff1932e24b0c92fafd0931875f4b",
      "r8overhead_hy.S":"d4c47bb71c0453005fdc04946597d5b66ab1b7a4a90c3d8767fc64f95bed4134",
      "tablebuild_prod_tbF.S":"f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889",
    }
    hyo_raw=base64.b64decode(items["r8overhead_hy.o.b64"][1])
    hsc_items=[("hsc_row0_20000.raw","eded639d8e97c357473851cb30f407d9df5a3216799351b7e541ad4c3bd44e95"),("hsc_row1_3000.raw","502d60be2ec5d0c27c28343a5de9980ce354538ac4935f29dba949aff4c7624b"),("hsc_row2_12000.raw","3a39dba3f70daac27bb5766ebd010ca678f1a54bb65c8cb44118fccda1e365f1"),("hsc_row3_2500.raw","99b04ee6fb22a512bbf24a1d3b63ed2eef5ec694c98802ca73f5972c43374d1b")]
    ch["bundle_integrity"]=bool(not bad_hashes and all(n in items and items[n][0]["sha256"]==h for n,h in known.items())
        and all(n in items and items[n][0]["sha256"]==h for n,h in hsc_items)
        and items["r8overhead_hy.o.b64"][0].get("decoded_sha256")==hashlib.sha256(hyo_raw).hexdigest()
        and hashlib.sha256(hyo_raw).hexdigest()=="7bc8e5432b26dadd5b53b1ea906e08a196ac12b36844e62ced264530def2cfc3"
        and hashlib.sha256(items["profile23_buckets_derive_buckets.py"][1]).hexdigest()=="1062ea8ba68e2dd3eb5a834c126d2ce546528d319d1247322abe5cb314b6ac52"
        and hashlib.sha256(items["profile23_buckets_results.json"][1]).hexdigest()=="cec2dfea808cfbd89acc926dd618b3448dbcc5ab1acf7e38a3cea2ef20dc5f06"
        and hashlib.sha256(items["profile23_buckets_report.md"][1]).hexdigest()=="8ddf6a27c8e4ed3637e22f9ae762de36a3f78b9fb803b00f9693a334a79006aa"
        and hashlib.sha256(items["tablebuild_prod_tbgenF.py"][1]).hexdigest()=="8e96c73440343e8c01003d85c21843545578f50984f3f357309eb0d6820e8444"
        and hashlib.sha256(items["tablebuild_prod_emuF.py"][1]).hexdigest()=="d3b9e7722c6cc2f6417b650aaa168a8cdbc48f48db983447c20590d6407d5f78"
        and hashlib.sha256(items["tablebuild_prod_summary.json"][1]).hexdigest()==SUM_SHA)
    sumj=json.loads(items["emittedhybrid2_summary.json"][2]); ledj=json.loads(items["emittedhybrid2_ledger_results.json"][2])
    cases=[x for NN in ("768","3072","4096") for x in sumj["by_N"][NN]["cases"]]
    maxqs={NN:max(x["max_abs_q"] for x in sumj["by_N"][NN]["cases"]) for NN in ("768","3072","4096")}
    ch["emittedhybrid2_evidence"]=bool(len(cases)==30 and all(x["parity"] and x["canonical_output"] and x["signed64_safe"] for x in cases)
        and maxqs["768"]<4.81 and maxqs["3072"]<6.96 and maxqs["4096"]<7.12
        and any(x["label"]=="HONEST_ALLIN_SHARED_leaf14486_mix" and x["claim_c6"]==86859890 and x["total_ir"]==280842097088539481943626921310 for x in ledj)
        and hashlib.sha256(items["emittedhybrid2_summary.json"][1]).hexdigest()=="e985a7047034a9ca4d47b3a7dcb80fda7cca020a81071f72de2391da4506a121"
        and hashlib.sha256(items["emittedhybrid2_ledger_results.json"][1]).hexdigest()=="f2119d906f65fec5362f60fc28f2e98723bafbc67ad52bf9e56cd18a4a5005b1")
    ce=json.loads(items["canonopt_emu_results.json"][2]); ps=json.loads(items["poststruct_emu_results.json"][2]); prs=json.loads(items["prodshave_emu_results.json"][2]); ie=json.loads(items["integrate4_emu_results.json"][2]); le10=json.loads(items["leaf10_emu_results.json"][2])
    ch["leaf_stage_evidence"]=bool(ce.get("parity_bad")==0 and ce.get("range_bad")==0 and ce.get("steps_max")==11889 and ce.get("steps_min")==11430 and abs(ce.get("steps_avg",0)-11753.37)<1e-9
        and ps.get("parity_bad")==0 and ps.get("dynamic_ir_max")==2335 and ps.get("vectors")==388
        and prs.get("parity_bad")==0 and prs.get("steps_max")==6992 and prs.get("steps_min")==6533
        and ie.get("parity_bad")==0 and ie.get("steps_max")==11743 and ie.get("steps_avg")==11607.37
        and le10.get("parity_bad")==0 and le10.get("range_bad")==0 and le10.get("steps_max")==11659 and le10.get("steps_min")==11200 and abs(le10.get("steps_avg",0)-11523.37)<1e-9
        and hashlib.sha256(items["eval11_leaf10.S"][1]).hexdigest()=="3579f1397e0067f280f6cb87f35697d657fcff1932e24b0c92fafd0931875f4b")
    # tablebuild-prod exact verification
    meta_j=json.loads(items["tablebuild_prod_meta.json"][2]); ex_j=json.loads(items["tablebuild_prod_exact_ir.json"][2])
    par=json.loads(items["tablebuild_prod_parity_3072_all.json"][2]); rowsj=json.loads(items["tablebuild_prod_rows_all.json"][2]); stagesj=json.loads(items["tablebuild_prod_stages_all.json"][2])
    tbscan=scan_text(items["tablebuild_prod_tbF.S"][2])
    sum_parts=ex_j["production_full"]["prologue"]+ex_j["production_full"]["epilogue"]+sum(x["pre"]+x["stage_ir"] for x in ex_j["production_full"]["stages"])
    prod_rate=Fraction(ex_j["production_total_ir_all10_bothdirs"],ex_j["pairs_all10_bothdirs"])
    _pairs_one=1+6*(meta_j["PLEN"]//6-1); _P=6
    for _l in range(16):
        _M=meta_j["PLEN"]//_P//8; _pairs_one += (4+7*(_M-1)) if _M>1 else 4; _P*=8
    pairs_formula=20*_pairs_one
    ch["tablebuild_prod_evidence"]=bool(
        items["tablebuild_prod_tbF.S"][0]["sha256"]=="f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889"
        and items["tablebuild_prod_tbF.o"][0]["sha256"]=="e8e4aaf6bdac3e765e438d747bf29cb17b02c13cf18b1fcaf23561a32ab4a6ac"
        and meta_j["asm_sha256"]=="f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889"
        and meta_j["PLEN"]==1688849860263936 and meta_j["F"]==[6]+[8]*16 and len(ex_j["production_full"]["stages"])==17
        and tbscan["x18_lines"]==0 and tbscan["ls64_x18_bad"]==0 and tbscan==items["tablebuild_prod_tbF.S"][0]["scan"])
    ch["tablebuild_prod_arithmetic"]=bool(
        sum_parts==ex_j["production_total_ir_per_dir"]==44875153429878554
        and ex_j["production_total_ir_all10_bothdirs"]==ex_j["production_total_ir_per_dir"]*20==897503068597571080
        and ex_j["pairs_all10_bothdirs"]==39406496739490760==pairs_formula
        and prod_rate==Fraction(22437576714939277,985162418487269)
        and prod_rate==v15_primary.TABLEBUILD_RATE_PROD
        and Fraction(39406496739490760)*prod_rate==897503068597571080
        and par["all_parity"] is True and len(par["cases"])==10 and all(x["parity_byte_exact"] and x["abi_x18_callee_ok"] and x["fwd_ir"]==81880 and x["inv_ir"]==81880 and x["pairs_unique"]==7138 for x in par["cases"])
        and rowsj["all_parity"] is True and rowsj["checks"]==1897 and rowsj["bad"]==0 and rowsj["primes"]==10
        and stagesj["all_parity"] is True and len(stagesj["cases"])==80 and all(x["parity_byte_exact"] for x in stagesj["cases"])
        and sum(x["dynamic_ir"] for x in stagesj["cases"] if x["level"]==14 and x["direction"]=="fwd")==10*11461
        and all(x["dynamic_ir"]==ex_j["standalone_stage_counts"][x["level"]]["total"] for x in stagesj["cases"]))
    # HSC compact raw support decode + MLE/WLS replay
    hc=C["profile_derivations"]["hsc_compact"]; hrows=hc["subset"]["rows"]; names=hc.get("raw_support_bundle_items",[])
    w=[]; trials=0; hsc_bad=[]
    for rr_row,nm in zip(hrows,names):
        raw=items[nm][1]; M=rr_row["M"]; Ntr=rr_row["N"]
        if len(raw)!=Ntr or hashlib.sha256(raw).hexdigest()!=rr_row["raw_sha256"]: hsc_bad.append(nm+":raw")
        h=[0]*(M+2)
        for v in raw:
            if not (v==255 or 1<=v<=M): hsc_bad.append(nm+":val"); break
            h[M+1 if v==255 else v]+=1
        cen=hc["census"][rr_row["schedule"]]
        if cen["M"]!=M: hsc_bad.append(nm+":censusM")
        scv=Fraction(rr_row["d"]**3,rr_row["r"]); lam=[]
        for m in range(1,M+1):
            lam.append(float(scv*(cen["c1"][m-1]+cen["c2"][m-1]+cen["c3"][m-1]+Fraction(cen["sh"][m-1],2)+Fraction(m,4))))
        e,se_,chi,dof,nb=_hsc_fit(h,M,lam); frw=rr_row["fit_raw"]
        if not (abs(e-frw["eta"])<1e-6 and abs(se_-frw["se"])<1e-5 and abs(chi-frw["chi2"])<1e-4 and dof==frw["dof"]): hsc_bad.append(nm+":fit")
        w.append((rr_row["d"],e,se_)); trials+=Ntr
    Sw=sum(1/se_**2 for _,_,se_ in w); Sx=sum(1/dd/se_**2 for dd,_,se_ in w); Sy=sum(e/se_**2 for _,e,se_ in w)
    Sxx=sum(1/dd**2/se_**2 for dd,_,se_ in w); Sxy=sum(1/dd*e/se_**2 for dd,e,se_ in w); det=Sw*Sxx-Sx*Sx
    a=(Sxx*Sy-Sx*Sxy)/det; b=(Sw*Sxy-Sx*Sy)/det; ser=math.sqrt(Sxx/det)
    chi_w=sum((e-(a+b/dd))**2/se_**2 for dd,e,se_ in w); dof_w=len(w)-2; bir=math.sqrt(chi_w/dof_w); sea=ser*bir; sem=max(ser,sea)
    fc=hc["subset"]["fit_combined"]
    m985=(a-0.985)/sem; m990=(a-0.99)/sem; m994=(a-0.994)/sem
    ch["hsc_compact_raw_support"]=bool(not hsc_bad and trials==37500 and hc["subset"]["trials"]==37500 and len(hrows)==4
        and abs(a-fc["a"])<1e-6 and abs(b-fc["b"])<1e-5 and abs(ser-fc["se_a_raw"])<1e-6 and abs(sea-fc["se_a_birge"])<1e-6
        and abs(m985-fc["margins_sigma"]["0.985"])<1e-5 and abs(m990-fc["margins_sigma"]["0.99"])<1e-5 and abs(m994-fc["margins_sigma"]["0.994"])<1e-5
        and m985>2.5 and m990>2.5 and m994<2.5 and names==["hsc_row0_20000.raw","hsc_row1_3000.raw","hsc_row2_12000.raw","hsc_row3_2500.raw"])
    hsc_summary={"pass":not hsc_bad,"rows":len(hrows),"trials":trials,"a":a,"se":sem,"margins":{".985":m985,".99":m990,".994":m994}}
    tot={"insns":0,"x18_lines":0,"ls64_ops":0,"ls64_x18_bad":0}
    for it,raw,txt in items.values():
        if it["kind"].startswith("asm"):
            for k in tot: tot[k]+=it["scan"][k]
    for s in raw_scan.values():
        for k in tot: tot[k]+=s[k]
    ch["x18_ls64_scans"]=bool(tot["x18_lines"]==0 and tot["ls64_x18_bad"]==0 and tot["ls64_ops"]>12000
        and tot["insns"]==KM["scan_summary"]["combined_scan"]["insns"] and tot["ls64_ops"]==KM["scan_summary"]["combined_scan"]["ls64_ops"]
        and len(KM["scan_summary"]["bundle_asm_files"])==22
        and raw_scan["radix8_kernel.S"]["x18_lines"]==0 and raw_scan["kcm2326_kernel.s"]["x18_lines"]==0 and raw_scan["canon_guard_wrap.s"]["x18_lines"]==0)
    ch["dnc_flagged"]=bool("DO-NOT-CITE" in KM["dnc_corrected_rows"]["v13_combined_unaudited"]["status"] and KM["dnc_corrected_rows"]["v13_combined_unaudited"]["primary_claim_c6"]==86847787 and "DO-NOT-CITE" in KM["dnc_corrected_rows"]["gapclose"]["status"]
        and KM["dnc_corrected_rows"]["gapclose"]["corrected_boundary_x10_claim_c6"]==86865716
        and KM["dnc_corrected_rows"]["layoutopt"]["corrected_conservative_claim_c6"]==86861937
        and KM["dnc_corrected_rows"]["layoutsafe"]["corrected_claim_c6"]==86879332
        and "DO-NOT-CITE" in KM["dnc_corrected_rows"]["fused_rows"]["status"]
        and KM["dnc_corrected_rows"]["r4x4_spurious"]["claim_c6"]==86549771
        and KM["dnc_corrected_rows"]["trustedledger"]["report_primary_claim_c6"]==87606532
        and "DNC" in KM["candidate_ledger_primary"]["status"]
        and ("CONDITIONAL" in KM["profile_geometry_blocker"]["status"] or "UNRESOLVED" in KM["profile_geometry_blocker"]["status"]))
    ch["metadata_consistency"]=bool(C["status"]==K["status"]==KM["status"]=="V15_BEST4_PRODUCTION_TABLEBUILD_EXACT17_ADDENDUM_OPT_HSC_ETA990_EMITTEDHYBRID3_IO_LEAF10_CYCLO5118_KCM2326_CONDITIONAL_NOT_SUBMISSION"
        and K["rates_and_steps"]["claim_c6"]==pr["claim_c6"] and K["rates_and_steps"]["total_ir"]==pr["total_ir"]
        and K["rates_and_steps"]["exact_ub"]==pr["exact_ub"]
        and K["rates_and_steps"]["buckets_postgate_components"]==pr["components"]
        and K["v15_primary"]["claim_c6"]==86832965 and K["v15_primary"]["total_ir"]==275649401315794338166601409334
        and K["v15_primary"]["eta_primary"]=="990/1000" and K["v15_primary"]["leaf14486_claim_c6"]==86876409
        and K["v14_primary"]["claim_c6"]==86831013 and "HISTORICAL" in K["v14_primary"]["status"]
        and K["static_counts"]["kcm"]["static_insns_main"]==2326 and K["static_counts"]["kcm2358_historical_v8"]["static_insns_main"]==2358
        and K["static_counts"]["leaf"]["static_insns"]==13242 and K["static_counts"]["leaf"]["max_dynamic_ir"]==11889
        and K["static_counts"]["leaf10"]["static_insns"]==13012 and K["static_counts"]["leaf10"]["max_dynamic_ir"]==11659
        and K["static_counts"]["poststruct"]["static_insns"]==2335
        and KM["profile23_buckets_evidence"]["opt_row"]["claim_c6"]==86832965
        and KM["tablebuild_evidence"]["measured"]["primary_table_rate"]=="22437576714939277/985162418487269"
        and KM["tablebuild_evidence"]["measured"]["production_build_emitted"] is True
        and KM["candidate_ledger_primary"]["leaf6_avg"]=="1175337/100"
        and KM["leaf10_evidence"]["main_vectors"]==388 and KM["leaf10_evidence"]["extra_vectors"]==212 and KM["leaf10_evidence"]["total_vectors"]==600
        and canon_guard.self_test() and all(ok for _,ok in canon_guard.self_test()))
    # D8-D11 active metadata/staleness checks
    allmeta=json.dumps({"C":C,"K":K,"KM":KM},sort_keys=True)
    stale=[]
    for tok in ("86834105","275867163564728831534452660503","-18564","86836120","276252790895461935334643713672","86829289","274947772177939283920147810996","87087329","328797103247005149246869023579"):
        if tok in allmeta: stale.append(tok)
    na=K["ntt_artifacts"]; pm=K["preproc_and_memory"]
    ch["v15_no_stale_metadata"]=bool(not stale
        and na["primary_claim_c6"]==86832965 and str(na["primary_profile"]).startswith("v15_") and "tablebuild_prod" in na["primary_profile"]
        and "v15" in na["status"] and "tablebuild-prod" in na["status"]
        and pm["emitted_table_preproc_bound"]["preproc_pair_ir"]=="22437576714939277/985162418487269"
        and pm["emitted_table_preproc_bound"]["table_ir"]==897503068597571080
        and pm["emitted_table_preproc_bound"]["production_build_emitted"] is True
        and "PRODUCTION" in pm["tablebuild_status"] and "22437576714939277/985162418487269" in pm["tablebuild_status"]
        and "not ready" not in pm["tablebuild_status"].lower()
        and "historical_v13_640_ceiling" in pm and "HISTORICAL" in pm["historical_v13_640_ceiling"]["label"]
        and "v13_tablebuild_partial_H2_only_production_640_ceiling_retained" not in K["disclosures"]
        and any("production_tablebuild_F=[6]+[8]*16_emitted_measured" in d for d in K["disclosures"])
        and any("HSC_primary_eta=990/1000_own_raw_support" in d for d in K["disclosures"])
        and "v14_direct_emitted_profile" in C["profile_derivations"]
        and C["profile_derivations"]["emittedhybrid3_real_io"]["FWD_IR"]=="30591432733008009054922997760"
        and C["profile_derivations"]["emittedhybrid3_real_io"]["INV_IR"]=="36768536016841855650811084800"
        and C["profile_derivations"]["v14_direct_emitted_profile"]["non_ntt_buckets"]["table_sharing"]["production_build_emitted"] is True
        and C["profile_derivations"]["v14_direct_emitted_profile"]["non_ntt_buckets"]["table_sharing"]["pair_ir_primary"]=="22437576714939277/985162418487269"
        and C["profile_derivations"]["hsc_support"]["primary_eta"]=="990/1000"
        and C["profile_derivations"]["hsc_support"]["sensitivity_eta"]=="985/1000"
        and C["profile_derivations"]["hsc_compact"]["primary_eta"]=="990/1000"
        and "eta=990/1000" in S["source"]
        and KM["profile23_buckets_evidence"]["derive_buckets_standalone_runnable"] is False
        and "absent inputs" in KM["profile23_buckets_evidence"]["derive_buckets_inputs_note"]
        and "profile23_buckets_digest.json" in items and "profile23_buckets_results.json" in items
        and "v14_build_evidence.json" in items and "r8overhead_hy.o.b64" in items)
    proof_txt=(PKG/"proof.md").read_text(encoding="ascii")
    ch["v15_proofs_and_notice_updated"]=bool("V15" in proof_txt and "86832965" in proof_txt and "86.832965" in proof_txt
        and "V15" in (PKG/"NOTICE").read_text(encoding="ascii") and "V15" in (PKG/"proof_algo.md").read_text(encoding="ascii")
        and "V15" in (PKG/"proof_ledger.md").read_text(encoding="ascii")
        and "990/1000" in proof_txt and "22437576714939277/985162418487269" in proof_txt
        and all(tok not in proof_txt for tok in ("86834105","275867163564728831534452660503")))
    d8r=_d8_residual_errors(C,K,KM)
    ch["v16_d8_residual_no_stale_metadata"]=not d8r
    perr=_proof_tb_errors(proof_txt,items,KM["scan_summary"]["combined_scan"])
    ch["v16_proof_tablebuild_hashes_scans"]=bool(not perr and tot["insns"]==201063 and tot["ls64_ops"]==13006)
    summ=json.loads(items["tablebuild_prod_summary.json"][2])
    serr=_summary_drift_errors(summ,items)
    ch["v16_summary_file_hashes_no_drift"]=bool(not serr and items["tablebuild_prod_summary.json"][0]["sha256"]==SUM_SHA)
    return {"all_ok":all(ch.values()),"checks":ch,"hsc_summary":hsc_summary,"summary":{"files":len([p for p in PKG.iterdir() if p.is_file()]),
        "asm_files_scanned":len(raw_asm)+len([1 for it,_,_ in items.values() if it["kind"].startswith("asm")]),
        "x18_lines":tot["x18_lines"],"ls64_instructions":tot["ls64_ops"],"ls64_x18_bad":tot["ls64_x18_bad"],
        "combined_insns":tot["insns"],"guard_checks":len(canon_guard.self_test()),
        "v15_claim":pr["claim_c6"],"v15_total_ir":pr["total_ir"],"tablebuild_prod_total_ir":897503068597571080}}

if __name__=="__main__":
    a=run_checks(); print(json.dumps(a,indent=2,sort_keys=True)); raise SystemExit(0 if a["all_ok"] else 1)
