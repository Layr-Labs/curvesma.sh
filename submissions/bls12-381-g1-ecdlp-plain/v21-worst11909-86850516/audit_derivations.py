#!/usr/bin/env python3
"""V19 frozen submission-candidate derivation/replay audit: cold-ungated BASE +
tablebuildfast2 corrected-EXTR + nttstage2 exact17 + leaftop + leafbound PROVEN
worst<=11909 PRIMARY + raw-supported HSC eta990/985; avg/main388/max600
retained as sensitivities. Self-contained; no external report/log/network.
PROVEN outside Lean at tested/emulated/static scope."""
import base64, hashlib, json, lzma, math, re, sys
from decimal import Decimal, localcontext, ROUND_CEILING
from fractions import Fraction
from pathlib import Path
HERE=Path(__file__).resolve().parent
PKG=HERE if (HERE/"submission.json").exists() else (HERE/"files" if (HERE/"files"/"submission.json").exists() else HERE)
if str(PKG) not in sys.path: sys.path.insert(0,str(PKG))
_PINH={'submission.json': '87d108b540078b4f00e3e6e61a70ade4cc469949b45e84b85a1a505f3fdedded', 'proof.md': '5f01584690e6ca5ecfb9a327240ab9a7b667576c7cbb5cc5e342bbe840f3446c', 'proof_algo.md': '637cb4f26b69b1c132c6d5ac6f1ffe1a4275eab129bec5fc68815851ed5984f7', 'proof_ledger.md': 'e05e38d93558a227289ea1ff7051693bda2989354b0ca7d167e5a8725dd085e4', 'kernel_audit.json': 'bb9956e9d363bfdedad9e7faac1da143589faae6095f174ff6e0e2ad27bd45e1', 'kernels.json': '1458d7f09ad41d3570b2fb9af431c3920f6924c1bd6d15763d3eae8e048a189a', 'data_core.json': '30f83e91f66f9a3e53d76518ae69bdb8236ecaf15acfe875450c8975953c6781', 'data_survival.json': '2e6b96fb875f9b0a09a7608be2a1d831fe4954c66d9d02cfef0301be899235aa', 'v15_primary.py': '6982bda934fe78ed9cb805e0520ca2270d62c668415a1ca2f5019d352091fb27', 'ledger.py': '3aac7883ad72028345d6ab6244d966b6d7ddb10782be1ff2fa4be6b4f393096a', 'ledger_prob.py': '0d5db2801e170968cc6960391d595035ac3b789f8d5bc8115f9e1b40b4380e0d', 'evidence.py': '1192a0917a5e6d49ba6ec071038a8e7e14a5243b92e10ba0a8a62e9ee4e41eb9', 'files.txt': '60042c9e1f4a41c21c2f1357014e3c909ddf979d21f3c6ee18e7125a4e887c79', 'NOTICE': 'e0656191815ec9e5c0b0adbbde3b36cb149f92acf63e9d0da39fe9adddc22c2c', 'LICENSE': '74921377bd149cceb38e79e04a0315e50b88fc17663c847f6d917d74e3e169e1'}
def _pincheck():
 import hashlib as _h
 bad=[f for f,x in _PINH.items() if not (PKG/f).exists() or _h.sha256((PKG/f).read_bytes()).hexdigest()!=x]
 if bad: raise SystemExit('PINFAIL '+','.join(bad))
_pincheck()

import canon_guard, ledger, ledger_prob, v10_primary, v12_primary, v15_primary
sys.set_int_max_str_digits(0)
STATUS="V19_SUBMISSION_CANDIDATE_FROZEN_GATING_CORRECTED_BASE_PER_NODE_ACTUALGEOM_TABLEBUILDFAST2_NTTSTAGE2_LEAFTOP_LEAFBOUND_WORST11909_PRIMARY_HSC990_ETA_CONDITIONAL"
WORST_CLAIM=86850516; WORST_TOTAL=279023146529925498801729658024
WORST_UB="86.85051527370945044103878747919252989455506179035034947964190797863392499830079030214080165251248355379275194062546980537430327653262556468201071735848642821022893134147497533700454374856927459196666687"
WORST_MARGIN=416850580787025629931951297
MAX600_CLAIM=86845238; MAX600_TOTAL=278004199759261029516611912120
MAX388_CLAIM=86845208; MAX388_TOTAL=277998491373991200557031420547
# V19 PRIMARY = PROVEN leafbound worst11909 row; avg row retained as sensitivity
CLAIM=WORST_CLAIM; TOTAL=WORST_TOTAL; UB=WORST_UB; MARGIN=WORST_MARGIN
AVG_CLAIM=86843337; AVG_TOTAL=277638156070384097628661023813
AVG_UB="86.84333631953633411029535069424181589331653729781109321299469004353725893558419857151741941619743474379429704408690319139083113868013086199075318594254783418581388881601865061674640298346766960625322291"
AVG_MARGIN=1801841040328426803000585508
TB_RATE="33716681138847479/1970324836974538"; TB_TOTAL=674333622776949580; TB_PER_DIR=33716681138847479
SUMHASH="ce57d488b683731890157c235c84d3234d2de6a8d91fb34ccbad49f670572f2c"
PROOF_LEAFBOUND={
 'leafbound_branch_bound_results.json':'a910cbc32ca064747438c037bd0ce0105ee9f2c80e618dc0181d89ae2e0b3960',
 'leafbound_forms_coeff.json':'bf8c97caccf8cfdf7ace616e2963e50030840c193798e30ec74c585eb0cdaa30',
 'leafbound_verify_bound.py':'5f1aeb59168752c9590e2ad1a084259a3af5aab9b45e39b281c3003cd6c842bc',
 'leafbound_controls_check.json':'b20573571e86ec189b3ad5a87b4632ed10909886e970f6be02a4611c0d6e7be1',
 'leafbound_controls_check.py':'cdd640ac06b1d0e57ada4f2b13e25fde99502ca1b37bfe59b85a6955af98a1da',
 'leafbound_row_margin.py':'606acd3f14edf18df3bedb4fb854bfb6f3e8fd7ee16e4db12c5c2a533b8ec4a8',
 'leafbound_row_margin_results.json':'26bbb93ff168f785c3117aa9ff980924e5ff727975edeba538b8ac91327f1dd7',
 'leafbound_input_hashes.json':'42b6078c3ac032bdb0946c4c78c1d95cab2f3f4360c750fcd6db3430d309d6be',
 'leafbound_run.log':'3d26bd5462fdccf8e78c6a8fbd8c7194e8e126b2a9512244ce118d6807348f81',
 'leafbound_SHA256SUMS.txt':'9968c644204c53c144dde2d50b5b1d6dd43abc2f5303a59969340cbc86c53381'}
PROOF_TB={
 'tablebuild_prod_tbF.S':'f8bcd234d889aaa2f3815cf29e7e1382a0a253a3c42ca0bd09ef4d23b7e065ef',
 'tablebuild_prod_tbF.o':'6553d4726622bb2ad3bee6b39b03d0d37f15c1380102df48110244bfbf1ef26a',
 'tablebuild_prod_exact_ir.json':'569ac11ab456ad358c2f268254d7c991f7b1d2e0dbf7be61bab1fb454f752096',
 'tablebuild_prod_meta.json':'1d49ac3ffa8c289760190953aabefe628350afcace5cbd315f9124be2177a1ac',
 'tablebuild_prod_parity_3072_all.json':'276e39c47567660b5ad9bf8c283692c93fa389dd184dfabbb53fd30c91a37c90',
 'tablebuild_prod_rows_all.json':'9964329781d8711c450edfae34e00bc28d9dc5081d2afd6af3c6b25a91320f0b',
 'tablebuild_prod_stages_all.json':'1ea9200ce626fcd45980492fa353cdc16ca2bccc46987449c15cb04c9c741f82',
 'tablebuild_prod_tbgenF.py':'6f0672786b7ded88ff38605c5dd69588eb360e71ef4ba26abe21a8737b76fcb0',
 'tablebuild_prod_emuF.py':'af320271eac7365db9c634dbc9092b248d945a826489ba60044a01c2617437a9'}
STALE=('f5e1b67f5d4ee48718ca11dee18e3466e9082bb270beaafe0536d04395a54889','e8e4aaf6bdac3e765e438d747bf29cb17b02c13cf18b1fcaf23561a32ab4a6ac','201,063','13,006','204,934','13,027','1801840880328094612576746992','V17_SUBMISSION_CANDIDATE')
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
def _stage_independent():
    PL=6*8**16
    def c8(v,P,c):
        if c<=0 or P<=0: return 0
        if P==1: return (43+462*c) if v=='tw' else (34+372*c)
        if P==6: return (35+2761*c) if v=='tw' else (34+2122*c)
        if v=='tw': return 35+c*((30+457*P) if P%4==0 else (31+460*P))
        return 34+c*((21+347*P) if P%4==0 else (22+350*P))
    def c6(v,P,c):
        if c<=0 or P<=0: return 0
        if P==1: return (39+447*c) if v=='tw' else (39+321*c)
        return 32+c*((16+447*P) if v=='tw' else (15+322*P))
    F=[6]+[8]*16; R=Fraction(0); rows=[]
    for l in range(17):
        P=1
        for ff in F[:l]: P*=ff
        r=F[l]; M=PL//(P*r); n0=6*(M-1)//7; fn=c8 if r==8 else c6
        cost=fn('untw',P,1)+(fn('tw',P,n0) if n0>0 else 0)+(fn('tw',P,M-1-n0) if M-1-n0>0 else 0)
        rr=Fraction(cost*32,PL); R+=rr; rows.append((l,r,P,M,n0,cost,rr))
    return R,rows
def _items():
    items={}
    for bp in sorted(PKG.glob("asm_bundle_*.json")):
        obj=json.loads(bp.read_text(encoding="ascii"))
        for it in obj["items"]:
            raw=lzma.decompress(base64.b85decode(it["b85"]))
            items[it["name"]]=(it,raw)
    return items
def leafbound_errors(bbr,forms,ctrl,it_hashes,C):
    e=[]
    for nm,h in PROOF_LEAFBOUND.items():
        if it_hashes.get(nm)!=h: e.append("hash_"+nm)
    if not isinstance(bbr,dict) or bbr.get('schema')!='cr-subfix23-leafbound/branch-bound-v1': e.append('bbr_schema')
    else:
        if bbr.get('asm_sha256')!='d13174b6536a4f722b3483365d0cf125a851c2323f8a10986d6b5c6a8422b98c': e.append('bbr_asm')
        st=bbr.get('static',{}); rp=bbr.get('range_proof',{}); ob=bbr.get('observed_600',{})
        if not (st.get('static_total_insns')==12461 and st.get('zero_baseline_ir')==11129 and st.get('point_cross_sites')==48 and st.get('direct_cross_sites')==24 and st.get('canon_b_.lo_sites')==12 and st.get('point_block_non_cbz_insns')==[24] and st.get('direct_block_non_cbz_insns')==[7] and st.get('other_data_branches')==0): e.append('bbr_static')
        if st.get('cost_deltas_vs_zero')!={'point_top0':0,'point_top_pm1':9,'point_top_m2':16,'direct_top0':0,'direct_top_m1':7,'canon_taken':1}: e.append('bbr_deltas')
        P=int(C['constants']['p_hex'],16); H=(P-1)//2
        if not (int(rp.get('P','0'))==P and int(rp.get('H','0'))==H): e.append('bbr_PH')
        if not (rp.get('12H_lt_2_384') is True and rp.get('28H_lt_2_2_384') is True and rp.get('H_lt_2_384') is True and rp.get('2H_lt_2_384') is True): e.append('bbr_ineq_flags')
        if not (12*H < (1<<384) and 28*H < 2*(1<<384) and H < (1<<384) and 2*H < (1<<384)): e.append('bbr_ineq')
        if not (rp.get('low_forms_indices')==list(range(12)) and rp.get('high_forms_indices')==list(range(12,24)) and set(rp.get('low_l1_values',[]))=={6,12} and max(rp.get('low_l1_values',[0]))==12 and set(rp.get('high_l1_values',[]))=={21,28} and max(rp.get('high_l1_values',[0]))==28): e.append('bbr_l1')
        if not (rp.get('low_top_set')==[-1,0] and rp.get('high_top_set')==[-2,-1,0,1] and rp.get('direct_top_set')==[-1,0]): e.append('bbr_top_sets')
        if rp.get('event_counts')!={'low_point_events':24,'high_point_events':24,'direct_events':24,'canon_stores_max':12}: e.append('bbr_events')
        if rp.get('max_extra_ir')!={'point_low':216,'point_high':384,'direct':168,'canon':12,'total':780}: e.append('bbr_maxextra')
        if rp.get('proven_worst_dynamic_ir')!=11909 or rp.get('naive_all_point_m2_hull_ir')!=12077: e.append('bbr_worst')
        if not (ob.get('vectors')==600 and ob.get('parity_bad')==0 and ob.get('range_bad')==0 and ob.get('steps_min')==11129 and ob.get('steps_max')==11552 and ob.get('steps_sum')==6854835 and ob.get('formula_exact_all') is True and ob.get('bound_holds_all') is True): e.append('bbr_observed')
    if not isinstance(forms,dict) or forms.get('CA')!=forms.get('CB'): e.append('forms_equal')
    else:
        CA=forms.get('CA')
        if not (isinstance(CA,list) and len(CA)==24 and all(isinstance(r,list) and len(r)==12 and all(isinstance(x,int) for x in r) for r in CA)): e.append('forms_shape')
        else:
            l1=[sum(abs(c) for c in row) for row in CA]
            if not (all(x<=12 for x in l1[:12]) and max(l1[:12])==12 and all(21<=x<=28 for x in l1[12:]) and max(l1[12:])==28 and 12*H<(1<<384) and 28*H<2*(1<<384)): e.append('forms_l1')
    if not isinstance(ctrl,dict): e.append('ctrl_schema')
    else:
        if not (ctrl.get('asm_sha256')=='d13174b6536a4f722b3483365d0cf125a851c2323f8a10986d6b5c6a8422b98c' and ctrl.get('asm_bytes')==228302 and ctrl.get('assembler_rc')==0 and ctrl.get('static_insns_source')==12461 and ctrl.get('static_insns_objdump')==12461 and ctrl.get('x18_source_mentions')==0 and ctrl.get('x18_dump_mentions')==0 and ctrl.get('ls64_source_total')==729 and ctrl.get('ls64_dump_total')==729 and ctrl.get('ls64_source')=={'ld64b':477,'st64b':252} and ctrl.get('ls64_dump')=={'ld64b':477,'st64b':252} and ctrl.get('controls_preserved') is True): e.append('ctrl_values')
    return e

def notice_errors(text):
    e=[]
    for tok in ("V19","86.850516","86850516","279023146529925498801729658024","86.843337","86843337","277638156070384097628661023813","11909","86845238","86845208","reversible worst-case proven","f8bcd234","6553d472","b941eb67","47d425ed","d13174b6","a910cbc3","5f1aeb59"):
        if tok not in text: e.append("notice_missing_"+tok[:12])
    for bad in ("476661","99416","584927","119904","897503068597571080","29610","29,610","194,784","19059876994410619","985162418487269","762395079776424760","11523.37","11521.14","11659","11200","13012","1801840880328094612576746992","1441247787009750701459099927","f35af038","13f8d523","f5e1b67f","e8e4aaf6","NOT A SUBMISSION","NOT SUBMITTED","not submitted","V15 ","V16 "):
        if bad in text: e.append("notice_stale_"+bad[:14])
    return e

def metadata_errors(C,K,KM,pr=None):
    pr=pr or v15_primary.primary_row(); wr=v15_primary.worst_row(); e=[]
    if not (C.get("status")==K.get("status")==KM.get("status")==STATUS): e.append("status")
    cr=C.get("candidate_rates",{})
    if cr.get("primary_claim_c6")!=CLAIM or cr.get("primary_total_ir")!=TOTAL or cr.get("primary_exact_ub")!=UB or cr.get("primary_margin_ir")!=MARGIN: e.append("cr_primary")
    if cr.get("primary_avg_claim_c6")!=AVG_CLAIM or cr.get("primary_avg_total_ir")!=AVG_TOTAL or cr.get("primary_avg_exact_ub")!=AVG_UB or cr.get("primary_avg_margin_ir")!=AVG_MARGIN: e.append("cr_avg")
    if cr.get("primary_worst_proven_claim_c6")!=WORST_CLAIM or cr.get("primary_worst_proven_total_ir")!=WORST_TOTAL or cr.get("primary_worst_proven_exact_ub")!=WORST_UB or cr.get("primary_worst_proven_margin_ir")!=WORST_MARGIN: e.append("cr_worst")
    if cr.get("primary_max600_claim_c6")!=MAX600_CLAIM or cr.get("primary_max600_total_ir")!=MAX600_TOTAL: e.append("cr_max600")
    if cr.get("leaf_proven_worst")!=11909: e.append("cr_leafbound")
    if cr.get("primary_is_worst11909") is not True: e.append("cr_primary_worst_flag")
    rs=K.get("rates_and_steps",{})
    if rs.get("claim_c6")!=CLAIM or rs.get("total_ir")!=TOTAL or rs.get("exact_ub")!=UB or rs.get("margin_ir_to_top_ceiling")!=MARGIN: e.append("ka_row")
    ar=rs.get("avg_sensitivity",{})
    if ar.get("claim_c6")!=AVG_CLAIM or ar.get("total_ir")!=AVG_TOTAL or ar.get("exact_ub")!=AVG_UB or ar.get("margin_ir_to_top_ceiling")!=AVG_MARGIN: e.append("ka_avg")
    if rs.get("buckets_postgate_components")!=pr["components"]: e.append("ka_components")
    wp=rs.get("worst_proven11909",{})
    if wp.get("claim_c6")!=WORST_CLAIM or wp.get("total_ir")!=WORST_TOTAL or wp.get("exact_ub")!=WORST_UB or wp.get("margin_ir_to_top_ceiling")!=WORST_MARGIN or wp.get("components")!=wr["components"] or wp.get("required_total_cut_ir")!=0: e.append("ka_worst")
    na=K.get("ntt_artifacts",{})
    if na.get("primary_claim_c6")!=CLAIM or na.get("primary_profile")!="v19_submission_candidate_base_pernode_actualgeom_tablebuildfast2_nttstage2_leaftop_leafbound_worst11909_primary_hsc990": e.append("ka_ntt_profile")
    if na.get("tablebuild_prod",{}).get("rate")!=TB_RATE or na["tablebuild_prod"].get("total_ir")!=TB_TOTAL: e.append("ka_tb")
    if na.get("tablebuild_prod",{}).get("tbF.S_sha256")!=PROOF_TB["tablebuild_prod_tbF.S"] or na["tablebuild_prod"].get("tbF.o_sha256")!=PROOF_TB["tablebuild_prod_tbF.o"]: e.append("ka_tb_hashes")
    nt=na.get("nttstage2",{})
    if nt.get("R6_max")!="76285/32" or nt.get("R8_max")!="118287/64" or nt.get("R_stage")!="547902770291322035/17592186044416" or nt.get("FWD_IR")!=str(v15_primary.FWD_IR) or nt.get("INV_IR")!=str(v15_primary.INV_IR): e.append("ka_nttstage2")
    lt=na.get("leaftop",{})
    if lt.get("avg")!="11423.76" or lt.get("max600")!=11552 or lt.get("main388_max")!=11550 or lt.get("proven_worst")!=11909 or lt.get("sha256")!="d13174b6536a4f722b3483365d0cf125a851c2323f8a10986d6b5c6a8422b98c": e.append("ka_leaftop")
    rp=K.get("range_proof",{})
    if rp.get("leaf_proven_worst_ir")!=11909 or rp.get("leaf_naive_all_point_m2_hull_ir")!=12077 or rp.get("leaf_old_leaf10_12436_hull_ir")!=12436 or rp.get("leafbound",{}).get("proven_worst_dynamic_ir")!=11909 or rp.get("leafbound",{}).get("artifact_sha256")!=PROOF_LEAFBOUND: e.append("ka_range_proof")
    eb=K.get("preproc_and_memory",{}).get("emitted_table_preproc_bound",{})
    if eb.get("preproc_pair_ir")!=TB_RATE or eb.get("table_ir")!=str(TB_TOTAL) or eb.get("table_ir_exact")!=str(TB_TOTAL): e.append("ka_preproc")
    kmp=KM.get("candidate_ledger_primary",{})
    if kmp.get("claim_c6")!=CLAIM or kmp.get("total_ir")!=TOTAL or kmp.get("exact_ub")!=UB: e.append("km_primary")
    if kmp.get("avg_sensitivity",{}).get("claim_c6")!=AVG_CLAIM or kmp.get("avg_sensitivity",{}).get("total_ir")!=AVG_TOTAL or kmp.get("avg_sensitivity",{}).get("exact_ub")!=AVG_UB: e.append("km_avg")
    if kmp.get("leaf10_max600")!=11552 or kmp.get("leaf10_proven_worst")!=11909 or kmp.get("leaf10_avg")!="1142376/100": e.append("km_leaf_max")
    w2=kmp.get("worst_proven11909",{})
    if w2.get("claim_c6")!=WORST_CLAIM or w2.get("total_ir")!=WORST_TOTAL or w2.get("exact_ub")!=WORST_UB or w2.get("margin_ir_to_top_ceiling")!=WORST_MARGIN: e.append("km_worst")
    le=KM.get("leaf10_evidence",{})
    if le.get("dynamic_ir_avg")!="11423.76" or le.get("dynamic_ir_max")!=11550 or le.get("static_insns")!=12461 or le.get("sha256")!=lt.get("sha256") or le.get("main_vectors")!=388 or le.get("extra_vectors")!=212 or le.get("total_vectors")!=600 or le.get("max600")!=11552 or le.get("proven_worst_dynamic_ir")!=11909: e.append("km_leaf")
    lbe=KM.get("leafbound_evidence",{})
    if lbe.get("proven_worst_dynamic_ir")!=11909 or lbe.get("artifact_sha256")!=PROOF_LEAFBOUND or lbe.get("asm_sha256")!=lt.get("sha256"): e.append("km_leafbound")
    te=KM.get("tablebuild_prod_evidence",{})
    if te.get("tbF_S_sha256")!=PROOF_TB["tablebuild_prod_tbF.S"] or te.get("tbF_o_sha256")!=PROOF_TB["tablebuild_prod_tbF.o"] or te.get("production_total_ir_all10_bothdirs")!=TB_TOTAL or te.get("ir_per_pair_exact")!=TB_RATE: e.append("km_tb")
    if KM.get("scan_summary",{}).get("combined_scan",{})!={"insns":195052,"ls64_ops":12575,"ls64_x18_bad":0,"x18_lines":0}: e.append("km_scan")
    prof=C.get("profile_derivations",{}).get("v14_direct_emitted_profile",{})
    rows=prof.get("rows",{})
    rw=rows.get("v19_combined_proven_worst11909_primary",{})
    if rw.get("claim_c6")!=WORST_CLAIM or rw.get("total_ir")!=str(WORST_TOTAL) or rw.get("exact_ub")!=WORST_UB or rw.get("margin_ir_to_top_ceiling")!=WORST_MARGIN or rw.get("required_total_cut_ir")!=0: e.append("prof_worst")
    ra=rows.get("v19_combined_avg_reconciled_sensitivity",{})
    if ra.get("claim_c6")!=AVG_CLAIM or ra.get("total_ir")!=str(AVG_TOTAL) or ra.get("exact_ub")!=AVG_UB or ra.get("margin_ir_to_top_ceiling")!=AVG_MARGIN or ra.get("required_total_cut_ir")!=0: e.append("prof_avg")
    if prof.get("stage_model",{}).get("R_stage")!="547902770291322035/17592186044416": e.append("prof_stage")
    if prof.get("table",{}).get("preproc_pair_ir")!=TB_RATE or prof.get("table",{}).get("preproc_table_ir")!=str(TB_TOTAL): e.append("prof_table")
    if prof.get("non_ntt_buckets",{}).get("table_sharing",{}).get("pair_ir_primary")!=TB_RATE: e.append("prof_ts")
    if prof.get("leaf10_evidence",{}).get("proven_worst_dynamic_ir")!=11909: e.append("prof_leaf")
    lb=C.get("profile_derivations",{}).get("leafbound",{})
    if lb.get("proven_worst_dynamic_ir")!=11909 or lb.get("artifact_sha256")!=PROOF_LEAFBOUND: e.append("prof_leafbound")
    if C.get("profile_derivations",{}).get("emittedhybrid3_real_io",{}).get("FWD_IR")!=str(v15_primary.FWD_IR): e.append("prof_io")
    if C.get("profile_derivations",{}).get("hsc_support",{}).get("primary_eta")!="990/1000" or C["profile_derivations"]["hsc_support"].get("sensitivity_eta")!="985/1000": e.append("prof_hsc")
    tbe=K.get("tablebuild_evidence",{}).get("measured",{})
    if tbe.get("production_total_ir_all10_bothdirs")!=TB_TOTAL or tbe.get("primary_table_bound_ir")!=TB_TOTAL or tbe.get("production_total_ir_per_dir")!=TB_PER_DIR or tbe.get("tbF_S_bytes")!=482487 or tbe.get("tbF_o_bytes")!=100488 or tbe.get("tbgenF_sha256")!=PROOF_TB["tablebuild_prod_tbgenF.py"] or tbe.get("scan")!={"insns":24756,"ls64_ops":66,"ls64_x18_bad":0,"x18_lines":0}: e.append("ka_tb_evidence")
    if "f8bcd234" not in K.get("preproc_and_memory",{}).get("tablebuild_status","") or "f35af038" in json.dumps(K) or "13f8d523" in json.dumps(K): e.append("ka_tb_status_stale")
    kr=KM.get("candidate_rates",{})
    lab=kr.get("label","")
    if not all(x in lab for x in ("V19","86.850516","86850516","86843337","11909","416850580787025629931951297","1801841040328426803000585508","f8bcd234","6553d472","reversible worst-case proven")) or "1801840880328094612576746992" in lab or "not submitted" in lab.lower() or "not a submission" in lab.lower(): e.append("km_label")
    pe=KM.get("tablebuild_prod_evidence",{})
    if pe.get("scan")!={"insns":24756,"ls64_ops":66,"ls64_x18_bad":0,"x18_lines":0} or pe.get("tbF_S_bytes")!=482487 or pe.get("tbF_o_bytes")!=100488 or pe.get("production_total_ir_all10_bothdirs")!=TB_TOTAL or pe.get("ir_per_pair_exact")!=TB_RATE or pe.get("tbF_S_sha256")!=PROOF_TB["tablebuild_prod_tbF.S"] or pe.get("tbF_o_sha256")!=PROOF_TB["tablebuild_prod_tbF.o"]: e.append("km_tb_prod_evidence")
    if any(x in json.dumps(KM) for x in ("f35af038","13f8d523","f5e1b67f","e8e4aaf6","897503068597571080","584927","119904")): e.append("km_stale_tb_tokens")
    disc=json.dumps(K.get("disclosures",[]))
    if not all(x in disc for x in ("11909","86850516","f8bcd234","b941eb67")) or "stale old disposition" in disc: e.append("ka_disclosures")
    if any(x in json.dumps(C) for x in ("f35af038","13f8d523","555958316053374617")): e.append("c_stale_tb_tokens")
    for blob in (json.dumps(K),json.dumps(KM),json.dumps(C)):
        if any(x in blob.lower() for x in ("not a submission","not submitted")): e.append("status_marker_stale"); break
    return e

def proof_errors(proof,items,tot):
    e=[]; lines=[l for l in proof.splitlines() if l.startswith("- Tablebuild-prod embedded evidence")]
    if len(lines)!=1: return ["line_count"]
    line=lines[0]
    for nm,h in PROOF_TB.items():
        if h not in line: e.append("missing_"+nm)
        if nm not in items or items[nm][0].get("sha256")!=h: e.append("bundle_hash_"+nm)
    llines=[l for l in proof.splitlines() if l.startswith("- Leafbound embedded evidence")]
    if len(llines)!=1: return e+["leafbound_line_count"]
    lline=llines[0]
    for nm,h in PROOF_LEAFBOUND.items():
        if h not in lline: e.append("missing_leaf_"+nm)
        if nm not in items or items[nm][0].get("sha256")!=h: e.append("bundle_hash_leaf_"+nm)
    for bad in STALE:
        if bad in proof: e.append("stale_"+bad[:12])
    if "195,052" not in line: e.append("scan_insns")
    if "12,575" not in line: e.append("scan_ls64")
    for tok in ("V19","86.850516",UB,"86.843337",AVG_UB,"12055.04","86843337","86850516","11909","86845238","reversible worst-case proven"):
        if tok not in proof: e.append("v19_tokens_"+tok[:10])
    if tot.get("insns")!=195052 or tot.get("ls64_ops")!=12575 or tot.get("x18_lines")!=0 or tot.get("ls64_x18_bad")!=0: e.append("tot_mismatch")
    return e

def summary_drift_errors(sumj,items):
    e=[]; fh=sumj.get("file_hashes",{})
    mp={'work/tbF.S':'tablebuild_prod_tbF.S','work/tbF.o':'tablebuild_prod_tbF.o','work/meta.json':'tablebuild_prod_meta.json','work/parity_3072_all.json':'tablebuild_prod_parity_3072_all.json','work/rows_all.json':'tablebuild_prod_rows_all.json','work/stages_all.json':'tablebuild_prod_stages_all.json','work/exact_ir.json':'tablebuild_prod_exact_ir.json','tbgenF.py':'tablebuild_prod_tbgenF.py','emuF.py':'tablebuild_prod_emuF.py'}
    for k,nm in mp.items():
        if nm not in items or fh.get(k)!=items[nm][0].get("sha256"): e.append("drift_"+k)
    if "V17" not in str(sumj.get("file_hashes_note","")): e.append("note")
    return e

def canonical_errors():
    """Canonical active-field assertions for docs/submission/JSON (non-vacuous mutation guards)."""
    e=[]
    try:
        sub=json.loads((PKG/"submission.json").read_text(encoding="ascii"))
        st=json.dumps(sub)
        for tok in ("482487 B","100488 B","195,052 insns","12,575 LS64","86850516/1000000","86.850516","claim 86.850516 = 86850516/1000000","279023146529925498801729658024","reversible worst-case proven","submission candidate"):
            if tok not in st: e.append("sub_missing_"+tok[:14])
        for bad in ("584927","584,927","119904","119,904","29,610","201,063","13,006","NOT SUBMITTED","not submitted","not a submission"):
            if bad in st: e.append("sub_stale_"+bad[:14])
        proof=(PKG/"proof.md").read_text(encoding="ascii")
        for tok in ("V19","86.850516","86850516","279023146529925498801729658024","margin `416850580787025629931951297` Ir","(482,487 B)","(100,488 B)","24,756 insns / 66 LS64","-9332 c6","86.843337","V16 GATING-CORRECTED HISTORICAL DNC","HISTORICAL V16 DNC","reversible worst-case proven"):
            if tok not in proof: e.append("proof_missing_"+tok[:14])
        for bad in ("(584,927 B)","(119,904 B)","29,610 insns","101 LS64","-19704","86.832965","No honest cold-ungated row is below top","margin `999` Ir","claim 86843337/1000000 = 86.832965"):
            if bad in proof: e.append("proof_stale_"+bad[:14])
        v15=[l for l in proof.splitlines() if l.startswith("**Status/labels.** V15 supersedes")]
        if len(v15)!=1 or not all(t in v15[0] for t in ("(482,487 B)","(100,488 B)","24,756 insns / 66 LS64","-9332 c6","86.843337")): e.append("proof_v15_line")
        pa=(PKG/"proof_algo.md").read_text(encoding="ascii")
        for tok in ("V19 PRIMARY claimed row","86850516","279023146529925498801729658024","30,202,201,795,014,227,632,796,467,200","36,379,305,078,848,074,228,684,554,240","(482,487 B)","(100,488 B)","674,333,622,776,949,580","61,593","24,756 insns/66 LS64","1808056823982316491754274716","2896240856420199148740935680","DO-NOT-CITE"):
            if tok not in pa: e.append("pa_missing_"+tok[:14])
        for bad in ("30,591,432,733,008,009,054,922,997,760","30591432733008009054922997760","36,768,536,016,841,855,650,811,084,800","36768536016841855650811084800","584,927","119,904","897,503,068,597,571,080","81,880","29,610","101 LS64","1801848818079831137138754252","3274461934271055336004648960","f35af038","13f8d523"):
            if bad in pa: e.append("pa_stale_"+bad[:14])
        if pa.count("30,202,201,795,014,227,632,796,467,200")<2 or pa.count("36,379,305,078,848,074,228,684,554,240")<2: e.append("pa_fwd_inv_count")
        pl=(PKG/"proof_ledger.md").read_text(encoding="ascii")
        for tok in ("86850516","279023146529925498801729658024","33716681138847479/1970324836974538","674,333,622,776,949,580","f8bcd234","6553d472","inv_ntt `146700768126941007161710184226`","fwd_leaf `45931815787579581598609191133`","cold_preproc_and_table `4704297680407669601250410396`","ceil_reconcile `-3`","86845756","278104036326288531410088378226","88462143","852684418943862546927360755150","86845238","278004199759261029516611912120","86854176","279731881210047585752066776117","86888054","286378400950100113221193050721","old V16 BASE claim 86,860,043","eta985 86845756 total 278104036326288531410088378226"):
            if tok not in pl: e.append("pl_missing_"+tok[:14])
        for bad in ("86847139","278370918518061025454765693931","88479664","863103285547547627589538581406","148270354941716566602929144874","44842329331190246592544426805","5076310752356040433898603212","ceil_reconcile `-4`","86854146","279726172824777756792486284543","86902836","superseded by final V18"):
            if bad in pl: e.append("pl_stale_"+bad[:14])
        K=json.loads((PKG/"kernel_audit.json").read_text(encoding="ascii"))
        KM=json.loads((PKG/"kernels.json").read_text(encoding="ascii"))
        def optok(o,nm):
            if o.get("leaf") not in ("12055.04",12055.04): e.append(nm+"_opt_leaf")
            if o.get("plus1_claim_c6") not in (86852670,"86852670"): e.append(nm+"_opt_plus1")
            if o.get("total_ir") not in (279439971663098120009262954387,"279439971663098120009262954387"): e.append(nm+"_opt_total")
            if str(o.get("claim_c6")) not in ("86852669",): e.append(nm+"_opt_claim")
            st=str(o.get("status",""))
            if "V19" not in st or "12055.04" not in st: e.append(nm+"_opt_status")
        optok(K.get("profile23_buckets_evidence",{}).get("opt_threshold",{}),"ka")
        optok(KM.get("profile23_buckets_evidence",{}).get("opt_threshold",{}),"km")
        if str(K.get("rates_and_steps",{}).get("rates_primary",{}).get("threshold_leaf_opt_tb")) != "12055.04": e.append("ka_threshold_leaf_opt_tb")
        if not str(K.get("r8overhead_evidence",{}).get("status","")).startswith("V19 "): e.append("ka_r8_status")
        for nm,d in (("ka",K),("km",KM)):
            note=str(d.get("profile23_buckets_evidence",{}).get("base_verification",{}).get("note",""))
            if "V19 primary is 86850516" not in note or "279023146529925498801729658024" not in note: e.append(nm+"_base_note")
        ps=str(KM.get("payload_status",""))
        if not ps.startswith("V19 SUBMISSION CANDIDATE (FROZEN): primary = PROVEN leafbound worst11909 row") or not all(t in ps for t in ("claim 86850516","total 279023146529925498801729658024","reversible worst-case proven")): e.append("km_payload_status")
        for nm,d in (("ka",K),("km",KM)):
            if not str(d.get("status","")).startswith("V19_SUBMISSION_CANDIDATE_FROZEN"): e.append(nm+"_status")
    except Exception as ex:
        e.append("canonical_exception:"+type(ex).__name__)
    return e

def run_checks():
    ch={}
    C=json.loads((PKG/"data_core.json").read_text(encoding="ascii"))
    K=json.loads((PKG/"kernel_audit.json").read_text(encoding="ascii"))
    KM=json.loads((PKG/"kernels.json").read_text(encoding="ascii"))
    S=json.loads((PKG/"data_survival.json").read_text(encoding="ascii"))
    pr=v15_primary.primary_row(); avg=v15_primary.avg_row(); sr=v15_primary.sensitivity_rows()
    ch["primary_exact"]=bool(pr["claim_c6"]==CLAIM and pr["total_ir"]==TOTAL and pr["exact_ub"]==UB and pr["certify_claim_c6"] and not pr["certify_claim_c6_minus_1"] and sum(int(v) for v in pr["components"].values())==pr["total_ir"] and pr["margin_ir_to_top_ceiling"]==MARGIN and pr["leaf_ir"]==11909 and pr["delta_claim_c6_vs_top"]==-2153 and pr["required_total_cut_ir"]==0)
    wr=v15_primary.worst_row()
    ch["worst11909_exact"]=bool(wr["claim_c6"]==WORST_CLAIM and wr["total_ir"]==WORST_TOTAL and wr["exact_ub"]==WORST_UB and wr["margin_ir_to_top_ceiling"]==WORST_MARGIN and wr["delta_claim_c6_vs_top"]==-2153 and wr["required_total_cut_ir"]==0 and wr["certify_claim_c6"] and not wr["certify_claim_c6_minus_1"] and sum(int(v) for v in wr["components"].values())==wr["total_ir"] and pr["claim_c6"]==wr["claim_c6"] and pr["total_ir"]==wr["total_ir"])
    ch["avg_sensitivity_exact"]=bool(avg["claim_c6"]==AVG_CLAIM and avg["total_ir"]==AVG_TOTAL and avg["exact_ub"]==AVG_UB and avg["margin_ir_to_top_ceiling"]==AVG_MARGIN and avg["delta_claim_c6_vs_top"]==-9332 and avg["required_total_cut_ir"]==0 and avg["certify_claim_c6"] and not avg["certify_claim_c6_minus_1"])
    R,rows=_stage_independent()
    first=Fraction(v15_primary.STAGE_PART*256,10*v15_primary.N*32) if False else None
    ch["stage_model_exact"]=bool(R==Fraction(547902770291322035,17592186044416) and len(rows)==17 and all(Fraction(a)==Fraction(b['rate_per_256e']) for a,b in zip([x[6] for x in rows],v15_primary.STAGE_ROWS)))
    ch["ntt_io_exact"]=bool(v15_primary.FWD_IR==30202201795014227632796467200 and v15_primary.INV_IR==363793050788480742286742*0+36379305078848074228684554240)
    ch["rows_expected"]=bool(pr["claim_c6"]==86850516 and sr["v19_combined_proven_worst11909_primary"]["claim_c6"]==WORST_CLAIM and sr["v19_combined_proven_worst11909_primary"]["total_ir"]==WORST_TOTAL and sr["v19_combined_proven_worst11909_primary"]["margin_ir_to_top_ceiling"]==WORST_MARGIN and sr["v19_combined_avg_reconciled_sensitivity"]["claim_c6"]==AVG_CLAIM and sr["v19_combined_avg_reconciled_sensitivity"]["total_ir"]==AVG_TOTAL and sr["v19_combined_main388max11550_sensitivity"]["claim_c6"]==MAX388_CLAIM and sr["v19_combined_main388max11550_sensitivity"]["total_ir"]==MAX388_TOTAL and sr["v19_combined_max600_11552_sensitivity"]["claim_c6"]==MAX600_CLAIM and sr["v19_combined_max600_11552_sensitivity"]["total_ir"]==MAX600_TOTAL and sr["v19_naive_hull12077_reconciled"]["claim_c6"]==86852993 and sr["v19_naive_hull12077_reconciled"]["required_total_cut_ir"]==62653781878606974829340892 and sr["v19_old_hull12436_reconciled"]["claim_c6"]==86858272 and sr["v19_old_hull12436_reconciled"]["required_total_cut_ir"]==1087308937812905219527578369 and sr["v19_threshold_leaf_1205504"]["claim_c6"]==86852669 and sr["v19_threshold_plus1_leaf_1205505"]["claim_c6"]==86852670 and sr["v19_combined_avg_eta985"]["claim_c6"]==86845756 and sr["v19_table_only_avg_reconciled"]["claim_c6"]==86852287 and sr["v19_combined_avg_globaltable_reconciled_sensitivity"]["claim_c6"]==86828208)
    items=_items()
    tot={"insns":0,"x18_lines":0,"ls64_ops":0,"ls64_x18_bad":0}; scan_ok=True
    for nm,(it,raw) in items.items():
        if it["kind"].startswith("asm"):
            s=scan_text(raw.decode("ascii"))
            if s!=it["scan"] or s["x18_lines"] or s["ls64_x18_bad"]: scan_ok=False
            for k in tot: tot[k]+=s[k]
    raw_asm=sorted(p.name for p in PKG.iterdir() if p.is_file() and p.name.endswith((".s",".S")))
    raw_scan={}
    for n in raw_asm:
        s=scan_text((PKG/n).read_text(encoding="ascii")); raw_scan[n]=s
        if s["x18_lines"] or s["ls64_x18_bad"]: scan_ok=False
        for k in tot: tot[k]+=s[k]
    ch["x18_ls64_scans"]=bool(scan_ok and tot["insns"]==195052 and tot["ls64_ops"]==12575 and tot["x18_lines"]==0 and tot["ls64_x18_bad"]==0 and len(raw_asm)==3 and len(KM["scan_summary"]["bundle_asm_files"])==22)
    # tablebuild arithmetic
    ex_j=json.loads(items["tablebuild_prod_exact_ir.json"][1]); meta_j=json.loads(items["tablebuild_prod_meta.json"][1])
    par=json.loads(items["tablebuild_prod_parity_3072_all.json"][1]); rowsj=json.loads(items["tablebuild_prod_rows_all.json"][1]); stagesj=json.loads(items["tablebuild_prod_stages_all.json"][1])
    parts=ex_j["production_full"]["prologue"]+ex_j["production_full"]["epilogue"]+sum(s["pre"]+s["stage_ir"] for s in ex_j["production_full"]["stages"])
    rate=Fraction(ex_j["production_total_ir_all10_bothdirs"],ex_j["pairs_all10_bothdirs"])
    tbscan=scan_text(items["tablebuild_prod_tbF.S"][1].decode("ascii"))
    ch["tablebuild_prod_evidence"]=bool(items["tablebuild_prod_tbF.S"][0]["sha256"]==PROOF_TB["tablebuild_prod_tbF.S"] and items["tablebuild_prod_tbF.o"][0]["sha256"]==PROOF_TB["tablebuild_prod_tbF.o"] and tbscan["x18_lines"]==0 and tbscan["ls64_ops"]==66 and tbscan["insns"]==24756 and tbscan==items["tablebuild_prod_tbF.S"][0]["scan"] and par["all_parity"] is True and len(par["cases"])==10 and all(c["parity_byte_exact"] and c["abi_x18_callee_ok"] and c["fwd_ir"]==61593 and c["inv_ir"]==61593 and c["pairs_unique"]==7138 for c in par["cases"]))
    ch["tablebuild_prod_arithmetic"]=bool(meta_j["asm_sha256"]==PROOF_TB["tablebuild_prod_tbF.S"] and meta_j["PLEN"]==1688849860263936 and meta_j["F"]==[6]+[8]*16 and len(ex_j["production_full"]["stages"])==17 and parts==ex_j["production_total_ir_per_dir"]==TB_PER_DIR and ex_j["production_total_ir_all10_bothdirs"]==TB_TOTAL==TB_PER_DIR*20 and ex_j["pairs_all10_bothdirs"]==39406496739490760 and rate==Fraction(TB_RATE) and Fraction(39406496739490760)*Fraction(TB_RATE)==TB_TOTAL and rowsj["all_parity"] is True and rowsj["checks"]==1897 and rowsj["bad"]==0 and rowsj["primes"]==10 and stagesj["all_parity"] is True and len(stagesj["cases"])==80)
    summ_j=json.loads(items["tablebuild_prod_summary.json"][1]); sd=summary_drift_errors(summ_j,items)
    ch["summary_file_hashes_no_drift"]=bool(not sd and items["tablebuild_prod_summary.json"][0]["sha256"]==SUMHASH)
    bbr=json.loads(items["leafbound_branch_bound_results.json"][1]); forms=json.loads(items["leafbound_forms_coeff.json"][1]); ctrl=json.loads(items["leafbound_controls_check.json"][1])
    it_hashes={nm:it[0].get("sha256") for nm,it in items.items()}
    ch["leafbound_embedded_proof"]=bool(not leafbound_errors(bbr,forms,ctrl,it_hashes,C) and items["leafbound_row_margin_results.json"][0]["sha256"]=="26bbb93ff168f785c3117aa9ff980924e5ff727975edeba538b8ac91327f1dd7")
    # HSC compact raw support
    hc=C["profile_derivations"]["hsc_compact"]; hrows=hc["subset"]["rows"]; names=hc.get("raw_support_bundle_items",[])
    w=[]; trials=0; hbad=[]
    for rr_row,nm in zip(hrows,names):
        raw=items[nm][1]; M=rr_row["M"]; Ntr=rr_row["N"]
        if len(raw)!=Ntr or hashlib.sha256(raw).hexdigest()!=rr_row["raw_sha256"]: hbad.append(nm+":raw")
        h=[0]*(M+2)
        for v in raw:
            if not (v==255 or 1<=v<=M): hbad.append(nm+":val"); break
            h[M+1 if v==255 else v]+=1
        cen=hc["census"][rr_row["schedule"]]
        if cen["M"]!=M: hbad.append(nm+":censusM")
        scv=Fraction(rr_row["d"]**3,rr_row["r"]); lam=[]
        for m in range(1,M+1):
            lam.append(float(scv*(cen["c1"][m-1]+cen["c2"][m-1]+cen["c3"][m-1]+Fraction(cen["sh"][m-1],2)+Fraction(m,4))))
        e,se_,chi,dof,nb=_hsc_fit(h,M,lam); frw=rr_row["fit_raw"]
        if not (abs(e-frw["eta"])<1e-6 and abs(se_-frw["se"])<1e-5 and abs(chi-frw["chi2"])<1e-4 and dof==frw["dof"]): hbad.append(nm+":fit")
        w.append((rr_row["d"],e,se_)); trials+=Ntr
    Sw=sum(1/se_**2 for _,_,se_ in w); Sx=sum(1/dd/se_**2 for dd,_,se_ in w); Sy=sum(e/se_**2 for _,e,se_ in w)
    Sxx=sum(1/dd**2/se_**2 for dd,_,se_ in w); Sxy=sum(1/dd*e/se_**2 for dd,e,se_ in w); det=Sw*Sxx-Sx*Sx
    a=(Sxx*Sy-Sx*Sxy)/det; b=(Sw*Sxy-Sx*Sy)/det; ser=math.sqrt(Sxx/det)
    chi_w=sum((e-(a+b/dd))**2/se_**2 for dd,e,se_ in w); dof_w=len(w)-2; bir=math.sqrt(chi_w/dof_w); sea=ser*bir; sem=max(ser,sea)
    fc=hc["subset"]["fit_combined"]
    m985=(a-0.985)/sem; m990=(a-0.99)/sem; m994=(a-0.994)/sem
    ch["hsc_compact_raw_support"]=bool(not hbad and trials==37500 and hc["subset"]["trials"]==37500 and len(hrows)==4 and abs(a-fc["a"])<1e-6 and abs(b-fc["b"])<1e-5 and abs(ser-fc["se_a_raw"])<1e-6 and abs(sea-fc["se_a_birge"])<1e-6 and abs(m985-fc["margins_sigma"]["0.985"])<1e-5 and abs(m990-fc["margins_sigma"]["0.99"])<1e-5 and abs(m994-fc["margins_sigma"]["0.994"])<1e-5 and m985>2.5 and m990>2.5 and m994<2.5 and names==["hsc_row0_20000.raw","hsc_row1_3000.raw","hsc_row2_12000.raw","hsc_row3_2500.raw"])
    hsc_summary={"pass":not hbad,"rows":len(hrows),"trials":trials,"a":a,"se":sem,"margins":{".985":m985,".99":m990,".994":m994}}
    ch["metadata_consistency"]=bool(not metadata_errors(C,K,KM,pr) and not canonical_errors())
    proof=(PKG/"proof.md").read_text(encoding="ascii")
    ch["proof_tablebuild_hashes_scans"]=bool(not proof_errors(proof,items,tot) and "V19" in proof and "86.850516" in proof and UB in proof and "86.843337" in proof and AVG_UB in proof and "12055.04" in proof and "86850516" in proof and "11909" in proof)
    notice=(PKG/"NOTICE").read_text(encoding="ascii")
    ch["notice_consistent"]=bool(not notice_errors(notice) and "CURRENT:" not in proof)
    ch["guard"]=bool(all(ok for _,ok in canon_guard.self_test()) and canon_guard.guard_cost_accepted(24)==255 and canon_guard.guard_standalone_cost(12)==165)
    ch["references_exact"]=bool(v10_primary.primary_row()["claim_c6"]==87083544 and v12_primary.primary_row()["claim_c6"]==86879558)
    return {"all_ok":all(ch.values()),"checks":ch,"hsc_summary":hsc_summary,"summary":{"files":len([p for p in PKG.iterdir() if p.is_file()]),"asm_files_scanned":len(raw_asm)+len([1 for it,_ in items.values() if it["kind"].startswith("asm")]),"x18_lines":tot["x18_lines"],"ls64_instructions":tot["ls64_ops"],"ls64_x18_bad":tot["ls64_x18_bad"],"combined_insns":tot["insns"],"guard_checks":len(canon_guard.self_test()),"v19_primary_claim":pr["claim_c6"],"v19_primary_total_ir":pr["total_ir"],"v19_primary_is_worst11909":True,"v19_avg_claim":avg["claim_c6"],"v19_avg_total_ir":avg["total_ir"],"v19_worst_claim":WORST_CLAIM,"v19_worst_total_ir":WORST_TOTAL,"tablebuild_prod_total_ir":TB_TOTAL}}
if __name__=="__main__":
    a=run_checks(); print(json.dumps(a,indent=2,sort_keys=True)); raise SystemExit(0 if a["all_ok"] else 1)
