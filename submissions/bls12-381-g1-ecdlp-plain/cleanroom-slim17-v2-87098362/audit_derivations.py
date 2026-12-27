#!/usr/bin/env python3
"""Self-contained derivation/replay audit for the slim17 v2 package."""
import hashlib, json, math, re, sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path
HERE = Path(__file__).resolve().parent
def pkgdir():
  return HERE if (HERE/"submission.json").exists() else (HERE/"files" if (HERE/"files"/"submission.json").exists() else HERE)
PKG = pkgdir()
if str(PKG) not in sys.path: sys.path.insert(0, str(PKG))
import canon_guard, ledger, ledger_prob
sys.set_int_max_str_digits(0)
f = ledger_prob.frac
cd = lambda a,b: (a+b-1)//b
hop = lambda n: cd(273*n,256)
def prime64(n):
  if n<2: return False
  for q in (2,3,5,7,11,13,17,19,23,29,31,37):
    if n%q==0: return n==q
  d,s=n-1,0
  while d%2==0: d//=2; s+=1
  for a in (2,325,9375,28178,450775,9780504,1795265022):
    if a%n==0: continue
    x=pow(a,d,n)
    if x in (1,n-1): continue
    for _ in range(s-1):
      x=x*x%n
      if x==n-1: break
    else: return False
  return True
def expub(lam,terms=26):
  if lam==0: return Fraction(1)
  q=int(lam//2); r=lam-2*q; rlo=Fraction((r.numerator<<96)//r.denominator,1<<96)
  def sm(x):
    s=Fraction(1); t=Fraction(1)
    for j in range(1,terms+1): t=-t*x/j; s+=t
    if not (0<s<=1): raise ValueError("Taylor")
    return s
  return sm(rlo)*(sm(Fraction(2))**q if q else 1)
def ds(s1,s2):
  if s1<=0: return Fraction(0)
  if s2<=0: k=1
  else:
    q=s2/s1; k=max(1,q.numerator//q.denominator+1)
  th=s2/k
  return min(Fraction(1),(2*s1-th)/(k+1))
def census(E,up):
  V=sorted({x for e in E for x in e}); S={tuple(sorted(e)) for e in E[:up]}; c1=c2=c3=0
  for a,b,c,d in combinations(V,4):
    m=0
    for p,q in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
      if tuple(sorted(p)) in S and tuple(sorted(q)) in S: m+=1
    if m==1: c1+=1
    elif m==2: c2+=1
    elif m==3: c3+=1
  sh=0
  for i in range(up):
    for j in range(i+1,up):
      if len(set(E[i])&set(E[j]))==1: sh+=1
  return c1,c2,c3,sh
def proir(sz,sch,fwd):
  bp={"ct_tr8_nobar":32,"bo2_3in":32,"bo2_4in":32,"bp2b":26,"bp2b_nobar":26,"pw_mont":34,"gs_tr8":32,"gs_twl8":26}
  bk={"bp2b_u":"bp2b_u_bot","bp2b_t":"bp2b_t_bot","ip1_ct":"ip1_ct_bot","io1":"io1_bot"}
  tot=0
  def pr(ne,tg,b): return cd(ne,1<<(3*(len(tg)+1)))*(len(tg)*48+bp[b])
  for s in sch:
    if fwd:
      tot+=pr(sz["d_u"],s["bo1_u"],"ct_tr8_nobar")+pr(sz["d_t"],s["bo1_t"],"ct_tr8_nobar")
      tot+=pr(sz["d3_u"],s["bo2_u"],"bo2_3in")+pr(sz["d4_u"],s["bo2_u"],"bo2_4in")
      tot+=pr(sz["d3_t"],s["bo2_t"],"bo2_3in")+pr(sz["d4_t"],s["bo2_t"],"bo2_4in")
      for k in ("bp1_u","bp1_t","bp2a_u","bp2a_t"): tot+=pr(sz["N_half"],s[k],"ct_tr8_nobar")
      for k in ("bp2b_u","bp2b_t"): tot+=pr(sz["N_half"],s[k],s[bk[k]])
      tot+=94*(1<<32)
    else:
      tot+=pr(sz["N"],("gs","gs","gs","ct_untw"),"pw_mont")
      tot+=pr(sz["N"],s["ip2a_ct"],"ct_tr8_nobar")+pr(sz["N"],s["ip1_ct"],s[bk["ip1_ct"]])
      tot+=pr(sz["D_SURV"],s["io2"],"ct_tr8_nobar")+pr(sz["D_SURV"],s["io1"],s[bk["io1"]])
      tot+=84*(1<<32)
  return tot
def nttir(sz,sch):
  bot={"ct_tr8_nobar":562*4,"bo2_3in":578*4,"bo2_4in":636*4,"bp2b":546*4,"bp2b_nobar":530*4,"pw_mont":922*4}
  bk={"bp2b_u":"bp2b_u_bot","bp2b_t":"bp2b_t_bot","ip1_ct":"ip1_ct_bot","io1":"io1_bot"}
  tag={"ct_bar":Fraction(6058,3),"ct_nb_p":Fraction(6058,3),"ct_nb_m":Fraction(6058,3),"gs":Fraction(6058,3),"ct_untw":Fraction(2625,2)}
  fw=Fraction(0); iv=Fraction(0)
  def bl(ne,tg,b): return Fraction(ne)*(Fraction(bot[b])+sum(Fraction(tag[t]) for t in tg))/256
  iv+=10*bl(sz["N"],("gs","gs","gs","ct_untw"),"pw_mont")
  for s in sch:
    def ch(field,ne,forced=None):
      nonlocal fw,iv
      b=forced or (s[bk[field]] if field in bk else "ct_tr8_nobar")
      v=bl(ne,s[field],b)
      if field in ("io2","io1","ip2a_ct","ip1_ct"): iv+=v
      else: fw+=v
    ch("bo1_u",sz["d_u"]); ch("bo1_t",sz["d_t"])
    ch("bo2_u",sz["d3_u"],"bo2_3in"); ch("bo2_u",sz["d4_u"],"bo2_4in")
    ch("bo2_t",sz["d3_t"],"bo2_3in"); ch("bo2_t",sz["d4_t"],"bo2_4in")
    for k in ("bp1_u","bp1_t","bp2a_u","bp2a_t","bp2b_u","bp2b_t"): ch(k,sz["N_half"])
    for k in ("ip2a_ct","ip1_ct"): ch(k,sz["N"])
    for k in ("io2","io1"): ch(k,sz["D_SURV"])
  f12=ledger_prob.ceil_frac(Fraction(sz["d"]*637,96))
  i12=ledger_prob.ceil_frac(Fraction(sz["D_SURV"]*1015,96))
  d6f=ledger_prob.ceil_frac(Fraction(sz["N3"]*634,144))+ledger_prob.ceil_frac(Fraction(sz["N4"]*358,48))
  id6=ledger_prob.ceil_frac(Fraction(sz["N"]*327,48))
  fold=ledger_prob.ceil_frac(Fraction(sz["D_SURV"]*61,16))
  tw=28*(1<<32)*(32768*((4681+37449+4681)*7)+3221225472+8589934592)
  fw+=10*(f12+d6f); iv+=10*(i12+id6+fold)+10*tw
  if fw.denominator!=1 or iv.denominator!=1: raise AssertionError("fraction")
  return int(fw),int(iv)
def run_checks():
  C=json.loads((PKG/"data_core.json").read_text(encoding="ascii"))
  S=json.loads((PKG/"data_survival.json").read_text(encoding="ascii"))
  K=json.loads((PKG/"kernel_audit.json").read_text(encoding="ascii"))
  c=C["constants"]; r=int(c["r_hex"],16); p=int(c["p_hex"],16); P=c["P_proc"]; Kk,N1,N2,Pl=c["K"],c["N1"],c["N2"],c["P_len"]
  d=Kk*N1*N2; N=Kk*N1*Pl; sc=2*Pl-3*N2+2; DS=d*sc//N2; DI=(17*DS+15)//16; nc=(r-1)//d; no=d//12
  G=ledger.Geometry(c); sz=G.sizes(); base,opt=G.schedules(C); qs=[row["c"]*Pl+1 for row in opt]
  pi=1
  for q in qs: pi*=q
  ch={}
  ch["geometry"]=(Kk==12 and N1==1<<30 and N2==19*859267*52437899 and (r-1)%N2==0 and (r-1)%d==0
    and math.gcd(Kk*N1,N2)==1 and d==11030828506147952605003776 and N==21760664753063325144711168
    and sc==809384819405993 and DS==10428843987682818244214784 and DI==11080646736912994384478208
    and sz["D_SURV"]==DS and sz["D_INS"]==DI and sz["N3"]+sz["N4"]==N and sz["d3"]+sz["d4"]==d
    and c["C_ref"]==2000 and all(prime64(q) for q in qs) and len(set(qs))==10 and pi.bit_length()==586
    and abs(math.log2(pi)-585.644742139)<1e-9 and ((1<<63)-1)>=18*max(qs))
  nodes=C["candidate_v2"]["nodes"]; amap={int(k):int(v) for k,v in C["candidate_v2"]["active_node_map"].items()}
  EL=[tuple(e) for e in C["v65_edges_labels"]]; co={}; ok=(len(nodes)==16 and len(amap)==14 and len(EL)==42)
  for row in nodes:
    nid,xy,tp,pars=int(row[0]),tuple(row[1]),row[2],[int(x) for x in row[3]]; co[nid]=xy
    if tp=="root": ok=ok and xy in ((1,0),(0,1)) and pars==[]
    elif tp=="sqr": ok=ok and len(pars)==1 and all(x<nid for x in pars) and xy==(2*co[pars[0]][0],2*co[pars[0]][1])
    elif tp=="mul": ok=ok and len(pars)==2 and all(x<nid for x in pars) and xy==(co[pars[0]][0]+co[pars[1]][0],co[pars[0]][1]+co[pars[1]][1])
    else: ok=False
  act={u for e in EL for u in e}; ok=ok and set(amap)==act
  clo=set()
  for an in amap.values():
    st=[an]
    while st:
      x=st.pop()
      if x in clo: continue
      clo.add(x); st.extend(int(q) for q in next(row[3] for row in nodes if int(row[0])==x))
  ok=ok and clo==set(range(16))
  E=[(amap[u],amap[v]) for u,v in EL]
  det=all(co[u][0]*co[v][1]-co[v][0]*co[u][1]!=0 for u,v in E)
  sg=set()
  for u,v in E:
    vals=list(co[u])+list(co[v]); g=math.gcd(*vals); a=tuple(x//g for x in co[u]); b=tuple(x//g for x in co[v])
    if b<a: a,b=b,a
    sg.add((a,b))
  SF=Fraction(sc,N2); ep=1-SF; P1=SF*SF; P2=1-4*ep**2+Fraction(10,3)*ep**3; pl=Fraction(1868,1869)
  p1,p2=P1*pl,P2*pl; Q1=p1*Fraction(r,r-1); Q2=p2*Fraction(r,r-1); QS=Q2*Fraction(d-2,d); LS=Fraction(d**3,r)
  cen=[census(E,m) for m in range(43)]; lam=[]
  for m in range(43):
    c1,c2,c3,sh=cen[m]; lam.append(LS*(Q1*c1+Q2*(c2+c3+Fraction(sh,2))+QS*Fraction(m,4)))
  for k in range(1,14): lam.append(lam[42]+LS*(Q1*(42*k+k*(k-1)//2)+Q2*Fraction(k,4)))
  ch["dag_lambda"]=(ok and det and len(set(E))==42 and len(sg)==42 and cen[42]==(437,94,4,224) and lam==[f(x) for x in S["lam_v65"]])
  pbad=Fraction(861,nc)+Fraction(42+56*d,r); lam1=Fraction(DS*DS*d,r)*pl; unc=[Fraction(1)]*42; Sp,Mp=Fraction(1),42
  for _ in range(2):
    mb=7; pS=Fraction(Mp*DS*d,r)*pl; me=Mp*lam1; t2=(me*me-DS*pS*pS)/(pl*pl); pe=ds(me,t2)
    for ti in range(mb):
      mt=ti*Mp*lam1
      if mt==0: unc.append(min(Fraction(1),Sp+pbad))
      else:
        tt=(mt*mt-ti*DS*pS*pS)/(pl*pl); unc.append(min(Fraction(1),Sp*min(1-ds(mt,tt),(1-pe)**ti)+pbad))
    mub=mb*Mp*lam1; t2b=(mub*mub-mb*DS*pS*pS)/(pl*pl); Sp*=min(1-ds(mub,t2b),(1-pe)**mb); Mp+=mb
  pcov=1-Sp
  ch["uncond_bad"]=(unc==[f(x) for x in S["uncond_v65"]] and pbad==f(C["probability_pin"]["p_bad_tot"])
    and abs(float(pbad)-1.9290742657301953e-49)<1e-62 and abs(float(pcov)-0.9999640120323025)<1e-15)
  eta=Fraction(497,500); Bs=[Fraction(1) if lam[m]==0 else min(unc[m],expub(eta*lam[m])+pbad) for m in range(56)]
  fu={}
  for i,(a,b) in enumerate(EL):
    for z in (a,b): fu.setdefault(z,i)
  tail=sum(Bs[42:],Fraction(0)); eF=sum(Bs[fu[z]] for z in fu)+2*tail; eM=sum(Bs)
  eC=sum(Bs[q] for q in (2,7,16,22,25,31,41)); eP=sum(Fraction(2*m+1,2)*Bs[m] for m in range(56))
  par={int(x[0]):[int(z) for z in x[3]] for x in nodes}
  def anc(nid):
    seen=set(); fr=[nid]
    while fr:
      cur=fr.pop()
      if cur in seen: continue
      seen.add(cur); fr.extend(par[cur])
    return seen
  nw={}
  for nid in range(16):
    labs=[z for z,an in amap.items() if nid in anc(an)]
    if labs: nw[nid]=Bs[min(fu[z] for z in labs)]
  sq=sum(nw[int(x[0])] for x in nodes if x[2]=="sqr" and int(x[0]) in nw)
  mu=sum(nw[int(x[0])] for x in nodes if x[2]=="mul" and int(x[0]) in nw)
  es=S["eta994_summary"]
  ch["eta994"]=(tail==f(es["tail_sum"]) and eF==f(es["eF"]) and eM==f(es["eM"]) and eC==f(es["eConj"]) and eP==f(es["ePrior"]) and sq==f(es["sqr_weight"]) and mu==f(es["mul_weight"]))
  hd,Rm,bhi,Mm,nfb=2,1<<16,16,56,2; mp=cd(DI,P); cn=cd(105*mp,100); ce=max(100663296,cd(500*mp,100*Rm)); V=1<<31
  mg=Fraction(DI,Rm); nsl=cd(102*DI,100*Rm); mhn,mh0=Fraction(mp),Fraction(mp,Rm); mh1,mfn=Fraction(cn,Rm),Fraction(nsl,Rm)
  pgs=min(Fraction(1),Rm*(mg+81*mg**2)/(nsl-mg-V)**4); phn=min(Fraction(1),P*(mhn+81*mhn**2)/(cn-mhn-V)**4)
  ph0=min(Fraction(1),P*Rm*(mh0+81*mh0**2)/(ce-mh0-V)**4); ph1=min(Fraction(1),P*Rm*(mh1+27*mh1**2)/(ce-mh1-V)**4)
  pfn=min(Fraction(1),P*(mfn+27*mfn**2)/(cn-mfn-V)**4); pnode=pgs+phn+pfn; pedge=ph0+ph1
  dp=[[0]*19 for _ in range(19)]; dp[0][0]=1
  for j in range(1,19):
    for k in range(1,j+1): dp[j][k]=k*dp[j-1][k]+(j-1)*dp[j-2][k-1]
  s2=dp[18]; comb=2*(1<<71)+cd(r,1<<184); pb=Fraction(1<<(64-bhi),(1<<64)-59); lv=cd(no,P); cb=1<<max(5,48-32+5)
  while cb>1 and lv//cb<8000*Rm: cb//=2
  caps=[cd(lv,cb)]
  for _ in range(hd): caps.append(cd(caps[-1]*150,100))
  cce=(caps[hd-1]*3)//Rm+(1<<16); psw=Fraction(0)
  for i in range(hd):
    us=caps[i]; mcn=Fraction(Rm*us)*pb; dcn=caps[i+1]-mcn
    m18=(Fraction(Rm)**18)*sum(s2[k]*((mcn/Rm)**k) for k in range(1,10)); psw+=min(Fraction(1),P*m18/dcn**18)
    mce=Fraction(us)*pb; dce=cce-mce; m18=sum(s2[k]*mce**k for k in range(1,10)); psw+=min(Fraction(1),P*Rm*m18/dce**18)
  mt=Fraction(comb)*pb**hd; ct=cd(125*cd(comb,P),100); dt=ct-mt; m18=sum(s2[k]*mt**k for k in range(1,10)); ptbl=min(Fraction(1),P*m18/dt**18)
  cov=Fraction((1+7*nfb)*3*cb+1)*psw+ptbl; bov=Mm*(pnode+pedge)+cov; Ntot=Mm*DI
  el=Fraction(Ntot*(Ntot-1),2*(1<<157)); epd=Fraction(Ntot*(Ntot-1)*(1<<150),nc*(nc-1)); fpc=(el+epd)/V; smp=Fraction(1,1<<64); prun=pcov-pbad-bov-fpc-smp
  pin=C["probability_pin"]; tgt=Fraction(int(pin["target_num"]),int(pin["target_den"])); Kg=ledger_prob.ceil_frac(tgt*(1<<128)/prun); pg=Fraction(Kg,1<<128); psucc=pg*prun
  ch["probability"]=(abs(float(bov)-4.780191893409132e-6)<1e-16 and abs(float(fpc)-0.0004907237666450496)<1e-16
    and str(prun)==pin["p_run_lb"] and ledger_prob.ProbabilityModel.floor9(prun)==pin["p_run_floor9"]/10**9
    and ledger_prob.ProbabilityModel.floor9(pg)==pin["p_gate_floor9"]/10**9 and ledger_prob.ProbabilityModel.floor9(psucc)==pin["p_succ_floor9"]/10**9
    and Kg==int(pin["p_gate_hex"],16) and psucc>=tgt and Fraction(Kg-1,1<<128)*prun<tgt
    and abs(float(1-prun-pbad-fpc-smp)-4.076815959097293e-5)<1e-16)
  rates=c["rates"]; fr=20*hop(d); irt=20*hop(DS); cj=20*hop(N); fp=proir(sz,opt,True); ip=proir(sz,opt,False); fi,ii=nttir(sz,opt)
  leaf,cyc,kcm=14486,7178,4516; stp={"root":3*leaf+1841,"sqr":cyc+94,"mul":leaf+94,"kcm":kcm}
  jln=219+3*58+cd(76,8)+2*hop(2)+64+2*78+2*hop(144)+16; j2=51+3*jln+127+2*(4*57+3*11877+94); ro=cd(j2,2)-3*11877
  lc=no*((2+2*tail)*stp["root"]+sq*stp["sqr"]+mu*stp["mul"]+eF*stp["kcm"]); bc=eM*Fraction(25,2)*DI
  tc=Fraction(int(c["chain_bucket_target_v80"]))/pg; sr=(tc-bc)/eP
  bk={"inv_ntt":eM*ii,"fwd_ntt":eF*fi,"fwd_leaf":lc,"crt10_tab5":eM*DS*(Fraction(622,4)+Fraction(25,16)),
    "shard_route":eM*Fraction(65,4)*DI,"bpc_route":eF*fr+eM*irt+eC*cj,"chain_hash":bc+eP*sr,
    "prologues":eF*fp+eM*ip}
  cl=ledger.CleanLedger(); su=cl.suite(); row=su["rows"]["candidate_max_api_guard_eta994"]; av=su["rows"]["candidate_avg_api_guard_eta994"]
  sb=sum(bk.values())+int(row["preproc"]["preproc_total_ir"]); tot=ledger_prob.ceil_frac(pg*sb+int(c["setup_ir"])+16)+108
  l2=ledger_prob.log2_ratio(tot,2000,140); c6=ledger_prob.ceil_micro(l2)
  ch["rates_buckets"]=(fr==int(rates["fwd_route"]) and irt==int(rates["inv_route"]) and cj==int(rates["conj_1v"])
    and fp==int(rates["fwd_pro"]) and ip==int(rates["inv_pro"]) and fi==38256613024365300587023040512 and ii==39678735013391309605340971008
    and ro==1841 and jln==953 and stp==row["steps"] and all(str(ledger_prob.frac(bk[k]))==row["buckets"][k] for k in bk)
    and tot==row["total_ir"]==331321237737741197154767482120 and c6==row["claim_c6"]==87098362
    and ledger_prob.Decimal(c6-1)/10**6<l2<=ledger_prob.Decimal(c6)/10**6
    and av["total_ir"]==330255765637901878836468861792 and av["claim_c6"]==87093715
    and cd(DI*50,8)+DI*2*hop(4)==Fraction(65,4)*DI)
  top=cd(r,1<<184); cbe=2*(1<<71)+top; csctr=219+2*78+2*hop(144)+64; idist=(2*cbe+2*3*256*P)*11877+cbe*csctr
  iloc=P*2*(1<<38)*11877; itwid=P*10*3*(1<<18)*28; t0=1<<48; tother=(1<<48)+(1<<45)+2*(1<<16)
  itab=P*(cd(t0*14,8)+tother*8); ibar=60000*2*10*P; bstep=7*11877+8*jln+23*399; bwc=bstep*(1<<72)
  l2r=7*(1<<48)+(1<<46); l5r=3*(8*(1<<43)+(1<<40)); rdr=8*(1<<48)+7427
  il2=P*l2r*53; il5=P*l5r*22; ird=P*rdr*22; fpairs=10*(12*(1<<15)*2+12*(1<<15)*2+(1<<16)+(1<<15)*2+(1<<15)*2)
  ifus=P*fpairs*28; chb=1<<57; ichz=P*cd((chb//8)*18,8)
  builds=idist+iloc+itwid+itab+il2+il5+ird+ifus+ichz; prunp=builds+200000000; ptotal=prunp+bwc+ibar-200000000
  pp=C["preproc_pin"]; rr=1080782787191423767612693188+16082916845816980869224*(leaf-11877)
  rb=99940+7*(leaf-11877)+23*(394-399); rt=rr+rb*(1<<72)+5153960755200000-200000000
  coef=2*(2*(1<<71)+top)+2*3*256*P+2*P*(1<<38)
  ch["preproc"]=(prunp==int(pp["run_ir"]) and ptotal==int(pp["total_ir"]) and bstep==int(pp["bsgs_step"]) and ibar==int(pp["barriers"])
    and coef==16082916845816980869224 and rr==row["preproc"]["preproc_run_ir"]==1122743117242160270700498604
    and rb==row["preproc"]["bsgs_step"]==118088 and rt==row["preproc"]["preproc_total_ir"]==1680397930476424895250631852
    and abs(ledger_prob.ceil6_ratio(rr,2000)-78.893303)<1e-9 and abs(ledger_prob.ceil6_ratio(rt,2000)-79.475078)<1e-9)
  tm=t0+(1<<48)+(1<<45)+(1<<16); priv=l2r*128+l5r*64+rdr*64+tm*8+(1<<38)*1152+325058400+384+320
  ctbl=cd(125*cd(cbe,P),100); combb=ctbl*1152+(1<<24); static=priv+combb+(1<<57)*8+2*(1<<16)*2*65536+167772000
  lvm=cd(no,P); vf=240*Pl; bm=1<<18; bl=cd(lvm,bm); cm=[bl]
  for _ in range(2): cm.append(cd(cm[-1]*150,100))
  cem=(cm[1]*3)//65536+(1<<16); dcs=65536*cem*16+65536*8; dh2=65536*ce*32+65536*16
  cbb=2*cm[2]*1152+sum(cm[1:])*16+2*cm[2]*16+dcs; lvbuf=lvm*64+240*N2+24*Pl+cbb+2*cem*1152
  iscr=2*(24*Pl)+240*N2+dh2; tsh=cn*32; chp=cn*16; fL={}; lL={}; fR={}; lR={}
  for m,(u,v) in enumerate(E): fL.setdefault(u,m); lL[u]=m; fR.setdefault(v,m); lR[v]=m
  cf={}; clast={}; seen=set()
  for m,(u,v) in enumerate(E):
    for x in (u,v):
      st=[x]
      while st:
        cc=st.pop()
        if cc not in seen:
          seen.add(cc); cf[cc]=m
          for q in par[cc]: clast[q]=max(clast.get(q,-1),m); st.append(q) if q not in seen else None
        else:
          for q in par[cc]: clast[q]=max(clast.get(q,-1),m)
      clast[x]=max(clast.get(x,-1),m)
  peak,pm=static,0
  for m in range(56):
    if m<42:
      ud=sum(1 for x in fL if fL[x]<=m<=lL[x])+sum(1 for x in fR if fR[x]<=m<=lR[x])
      ec=sum(lvm*768 for q,lu in clast.items() if cf.get(q,0)<=m<lu)
    else: ud,ec=2,0
    sr2=(m+1)*(tsh+chp); val=max(static+sr2+ud*vf+ec+lvbuf,static+sr2+ud*vf+ec+iscr)
    if val>peak: peak,pm=val,m
  mb0=C["memory_pin"]["best"]; pgl=peak*P; nc6=ledger_prob.ceil6(peak); gc6=ledger_prob.ceil6(pgl)
  ch["memory"]=(peak==int(mb0["peak_node_bytes"])==13180241388376830416 and pm==int(mb0["peak_node_step"])==29
    and round(nc6*1e6)==int(mb0["peak_node_log2_ceil6"])==63515011 and round(gc6*1e6)==int(mb0["peak_global_log2_ceil6"])==95515011
    and peak<(1<<64) and pgl<=(1<<100))
  km=json.loads((PKG/"kernels.json").read_text(encoding="ascii")); man=km["payload_manifest"]
  files=sorted(x.name for x in PKG.iterdir() if x.is_file()); alls="\n".join((PKG/fn).read_text(encoding="ascii") for fn in man["files"] if fn.endswith(".s"))
  clines=[]; ls=0
  for line in alls.splitlines():
    code=line.split("//")[0]
    if ".quad" in code: continue
    clines.append(code); ls+=len(re.findall(r"\b(ld64b|st64b)\b",code))
  x18=sum(1 for line in clines if re.search(r"\bx18\b",line)); badls=0
  for line in clines:
    for mm in re.finditer(r"\b(ld64b|st64b)\s+x(\d+)\s*,\s*\[x(\d+)",line):
      op,dst,base=mm.group(1),int(mm.group(2)),int(mm.group(3)); w=8 if op=="ld64b" else 4
      if base==18 or dst<=18<dst+w: badls+=1
  hok=True
  for grp in ("leaf_chunks","kcm_chunks","cyclo_chunks"):
    for rec in man[grp]:
      raw=(PKG/rec["file"]).read_bytes(); hok=hok and len(raw)==rec["bytes"] and hashlib.sha256(raw).hexdigest()==rec["sha256"]
  for key,fn in (("ntt_e6","ntt_e6.s"),("guard","canon_guard_wrap.s"),("rodata_gen","rodata_gen.py")):
    rec=man[key]["_file"] if key=="ntt_e6" else man[key]; raw=(PKG/fn).read_bytes()
    hok=hok and hashlib.sha256(raw).hexdigest()==rec["sha256"]
  syms=[s for v in km["production_symbols"].values() for s in v]; gd=canon_guard.self_test(); tg=K["table_geometry"]
  qmx=max(qs); cmqr=((8*qmx-1)>>52)+1
  tok=(tg["leaf_bias_qtable_bytes"]==2*1024*8*8==131072 and tg["red384_split_table_rows"]==rdr and tg["red384_split_table_bytes"]==rdr*64
    and tg["cmq10_table_rows"]==7*(1<<48)+(1<<45) and tg["cmq10_table_bytes"]==(7*(1<<48)+(1<<45))*128
    and tg["wsd6_table_rows"]==l5r and tg["wsd6_table_bytes"]==l5r*64 and tg["kcm_qtable_bytes"]==512*64
    and tg["cmq_bucket_table_rows"]==cmqr==895 and tg["cmq_bucket_table_bytes"]==cmqr*256==229120
    and tg["tab3_table_entries"]==tm and tg["tab3_table_bytes"]==tm*8 and tg["loc_comb_bytes"]==(1<<38)*1152
    and tg["comb_entries"]==cbe and tg["comb_tbl_cap"]==ctbl and tg["comb_tbl_bytes"]==ctbl*1152+(1<<24))
  scnt=K["static_counts"]; csok=(sum(scnt["leaf"]["dynamic_classes"].values())==scnt["leaf"]["max_dynamic_ir"]==14486 and sum(scnt["kcm"]["dynamic_classes"].values())==scnt["kcm"]["max_dynamic_ir"]==4516)
  rp=K["range_proof"]; rok=(rp["leaf_max_intermediate_lt_2p768"] is True and 18*p*p<(1<<766) and 18*p*p>(1<<765) and 4*p<(1<<383)
    and rp["leaf_corners"]==4096 and rp["leaf_vectors"]==321 and rp["kcm_y_vectors"]==157 and rp["cyclo_vectors"]==8
    and rp["ntt_vectors"]==66 and rp["guard_checks"]==24 and rp["ntt_min_margin_q"]>=1.25
    and rp["kcm_worst_case_bound"]=="UNPROVEN" and rp["kcm_margin_crosses_zero_ir"]==4688)
  ch["payload_static"]=(x18==0 and ls==1378 and badls==0 and hok and len(man["files"])==14 and len(syms)==17 and all(s in alls for s in syms)
    and len(gd)==24 and all(x for _,x in gd) and tok and csok and rok
    and km["status"]=="RESUBMISSION_CANDIDATE_V2_PENDING_FINAL_AUDIT" and K["status"]=="RESUBMISSION_CANDIDATE_V2_PENDING_FINAL_AUDIT"
    and "no_external_audit_evidence" in K["disclosures"] and any("KCM worst-case branch bound UNPROVEN" in x for x in K["disclosures"]))
  summ={"geometry":{"d":d,"N":N,"D_SURV":DS,"D_INS":DI,"surv_cols":sc,"log2_pi10":round(math.log2(pi),9)},
    "hazard":{"census_end":list(cen[42]),"lam_m41":round(float(lam[41]),6),"lam_m55":round(float(lam[55]),9)},
    "probability":{"p_bad":float(pbad),"bucket_ovf":float(bov),"fp_cap":float(fpc),"p_cov":float(pcov),
      "p_run_floor9":ledger_prob.ProbabilityModel.floor9(prun),"p_gate_floor9":ledger_prob.ProbabilityModel.floor9(pg),
      "p_succ_floor9":ledger_prob.ProbabilityModel.floor9(psucc),"K_gate_hex":hex(Kg),"comb_batches":cb,"cap_comb_edge":cce,"S_final":float(Sp)},
    "rates":{"fwd_route":fr,"inv_route":irt,"conj_1v":cj,"fwd_pro":fp,"inv_pro":ip,"fwd_ir":fi,"inv_ir":ii,"root_offset":ro,"joint_lookup_net":jln,"steps":stp},
    "preproc":{"run_ir":prunp,"total_ir":ptotal,"bsgs_step":bstep,"refined_run_ir":rr,"refined_total_ir":rt,"refined_bsgs_step":rb},
    "memory":{"peak_node_bytes":peak,"peak_step":pm,"peak_global_bytes":pgl,"peak_node_log2_ceil6":nc6,"peak_global_log2_ceil6":gc6,"static_node":static,"priv_node":priv},
    "payload":{"files":len(files),"x18_lines":x18,"ls64_instructions":ls,"ls64_x18_bad":badls,"guard_checks":len(gd)}}
  return {"all_ok":all(ch.values()),"checks":ch,"summary":summ}
if __name__=="__main__":
  a=run_checks(); print(json.dumps(a,indent=2,sort_keys=True)); raise SystemExit(0 if a["all_ok"] else 1)
