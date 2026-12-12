"""filtsim_z12.py: Pure-Python-stdlib Z[zeta_12] filtering & product-form simulator for BLS12-381 CM-STNFS...""";import bisect;import collections;import heapq;import json;import math;import random;import sys;from pathlib import Path;HERE=Path(__file__).resolve().parent;ROOT=HERE/"files" if(HERE/"files").is_dir()else HERE
for _p in(str(ROOT),str(HERE)):
 if _p not in sys.path:sys.path.insert(0,_p)
from cm_models import LN2,primes_upto,rho_exact;Q_HX=1000033;CHI_HX=385966;U12=((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(-1,0,1,0),(0,-1,0,1),(-1,0,0,0),(0,-1,0,0),(0,0,-1,0),(0,0,0,-1),(1,0,-1,0),(0,1,0,-1),);U12_SET=set(U12);U12_INV={U12[k]:U12[(-k)%12]for k in range(12)}
def z12_mul(a,b):a0,a1,a2,a3=a;b0,b1,b2,b3=b;c0=a0*b0;c1=a0*b1+a1*b0;c2=a0*b2+a1*b1+a2*b0;c3=a0*b3+a1*b2+a2*b1+a3*b0;c4=a1*b3+a2*b2+a3*b1;c5=a2*b3+a3*b2;c6=a3*b3;return(c0-c4-c6,c1-c5,c2+c4,c3+c5)
_U12_MP={u:{v:z12_mul(u,v)for v in U12}for u in U12};_U12_NMP={u:{v:(-m[0],-m[1],-m[2],-m[3])for v,m in d.items()}for u,d in _U12_MP.items()}
def z12_add(a,b):return(a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3])
def z12_sub(a,b):return(a[0]-b[0],a[1]-b[1],a[2]-b[2],a[3]-b[3])
def z12_is_zero(a):return a==(0,0,0,0)
def z12_maxabs(a):return max(abs(a[0]),abs(a[1]),abs(a[2]),abs(a[3]))
_C2_HX=(CHI_HX*CHI_HX)%Q_HX;_C3_HX=(_C2_HX*CHI_HX)%Q_HX
def z12_eval_mod(v,chi=CHI_HX,q=Q_HX):
 if chi==CHI_HX and q==Q_HX:return(v[0]+v[1]*CHI_HX+v[2]*_C2_HX+v[3]*_C3_HX)%Q_HX
 c2=(chi*chi)%q;c3=(c2*chi)%q;return(v[0]+v[1]*chi+v[2]*c2+v[3]*c3)%q
def _poisson(rng,lam):
 if lam<=0.0:return 0
 if lam<25.0:
  L=math.exp(-lam);p=1.0;k=0
  while True:
   p*=rng.random()
   if p<=L:return k
   k+=1
 return max(0,round(rng.gauss(lam,math.sqrt(lam))))
def run_filtsim_z12(log2U=12,seed=1,lf=74.40,lg=74.76,nf=537.5,ng=662.4,excess=0.44,W_target=200,s_sm=4,w_mid_scale=1.0,planted_kernel=None,w_max=4096,pf_s=60.0,pg_s=61.3,sbf=359.0,sbg=359.0,sl_g_tgt=428.0,delta_jw=55,q_step=4.0):
 cO=random.Random(seed);I=1<<log2U;uf,ug=nf/lf,ng/lg;bJ=(2.0**lf)/(lf*LN2);co=(2.0**lg)/(lg*LN2);am=bJ+co;bI=int(round(I*bJ/am));cn=I-bI;cH=int(round(excess*I));Q=0.80;ax=min(Q*min(lf,lg),max(8.0,math.log2(max(16.0,cH/25.0))+math.log2(6.0)));aN=primes_upto(int(math.floor(2.0**ax)));aj=aN[::12];Z=2*len(aj);rf0,rg0=rho_exact(uf),rho_exact(ug);az=lambda t:rho_exact(uf-t)/rf0 if rf0>0 else 0.0;ay=lambda t:rho_exact(ug-t)/rg0 if rg0>0 else 0.0;nt=1000;ts,aR,aQ=_get_cdf_nb(lf,lg,Q);C=[];L=[]
 for p in aj:C.append(cH*min(0.99,12.0*az(math.log2(p)/lf)/p));L.append((0,math.log2(p),0.0));C.append(cH*min(0.99,12.0*ay(math.log2(p)/lg)/p));L.append((1,math.log2(p),0.0))
 aE=(1.0-Q)/nt;cG=bisect.bisect_left;a2=cO.random;bQ=4096;import cm_models as _CM;ca=_CM._RHO_C_REV;cb=_CM._RHO_C_LEN;cE=getattr(rho_exact,"__wrapped__",rho_exact);bO=math.exp
 for bU,cx,(b7,b1,aU,b2),bg,cp,bA,cv in((0,bI,aR,uf,lf,rf0,pf_s),(1,cn,aQ,ug,lg,rg0,pg_s)):
  ch=(excess*am/bA)if bA>0.0 else 0.0;cf=int(bg-1.0);cg=int(bg-Q)+1;cm={}
  for bo in range(max(1,cf),min(cb,cg+2)):
   cB=max(0.0,bo-(bg-Q));cC=min(1.0,bo-(bg-1.0));bn=_shift_rho_c(ca[bo],cB,cC,bo)
   if bn is not None:cm[bo]=bn
  cF=-cp*LN2
  for _ in range(cx):
   rv=a2();bi=int(rv*bQ)
   if bi>=bQ:bi=bQ-1
   bl=b2[bi]
   if bl<0:bl=cG(b7,rv,b1[bi],aU[bi])
   if bl>=nt:bl=nt-1
   t=ts[bl]+(a2()-0.5)*aE;lb=cp*t;ut=bg-t
   if ut<=1.0:bh=1.0
   else:
    ku=int(ut)
    if ut>ku:ku+=1
    bn=cm.get(ku)
    if bn is not None:
     cy,q0,q1,q2,q3,q4,q5,q6,q7,q8,q9,cu,ct,cs,cq=bn;x=cy-ut;v=(((((((((((((q0*x+q1)*x+q2)*x+q3)*x+q4)*x+q5)*x+q6)*x+q7)*x+q8)*x+q9)*x+cu)*x+ct)*x+cs)*x+cq);bh=v if v>0.0 else 0.0
    else:bh=cE(ut)
   bZ=ch*bh*bO(t*cF);C.append(float(cH)if bZ>cH else bZ);L.append((bU,lb,lb if lb>cv else 0.0))
 n_small=Z;n_cols=len(C);ag=0.0
 for aL,aK in((lf,az),(lg,ay)):
  a0,b0=ax/aL,Q
  if b0>a0:
   for i in range(64):t0=a0+(b0-a0)*i/64.0;t1=a0+(b0-a0)*(i+1)/64.0;ag+=aK(0.5*(t0+t1))*math.log(t1/t0)
 rows=[dict()for _ in range(cH)];cI=[ag*w_mid_scale]*cH;row_sm=[[cO.randrange(1,Q_HX)for _ in range(s_sm)]for _ in range(cH)];G=0.58;ak=1.0/q_step
 while True:
  q=max(cH,int(math.ceil(cH/G)));aM=q/cH;av=[0.0]*q;au=[0.0]*q;at=[0.0]*q;ar=[0.0]*q;ai=[0]*q;ah=[0]*q;aq=[]
  cl=math.exp;b8=math.sqrt;ci=cO.gauss;bK=cO.sample;bG=cO.getrandbits;bF=q.bit_length();b9=range(q);ck=math.floor;bH=0.90*q
  for c in range(n_small,n_cols):
   lm=C[c]*aM
   if lm>bH:lm=bH
   if lm<=0.0:continue
   if lm<25.0:
    Lm=cl(-lm);pm=a2()
    if pm<=Lm:continue
    k=1
    while True:
     pm*=a2()
     if pm<=Lm:break
     k+=1
   else:
    k=round(ci(lm,b8(lm)))
    if k<=0:continue
   if k>q:k=q
   sd,a9,bY=L[c];aA=(bY>0.0);bR=0 if aA else int(ck(a9*ak+0.5));bz=av if sd==0 else au;bx=at if sd==0 else ar;bs=ai if sd==0 else ah
   if k==1:
    r_id=bG(bF)
    while r_id>=q:r_id=bG(bF)
    if aA:bz[r_id]+=a9
    else:bx[r_id]+=a9;bs[r_id]+=bR
    aq.append((r_id,c))
   else:
    for r_id in bK(b9,k):
     if aA:bz[r_id]+=a9
     else:bx[r_id]+=a9;bs[r_id]+=bR
     aq.append((r_id,c))
  bb=[];bN=math.floor;ba=math.sqrt;bM=math.log;bP=math.cos;bL=math.sin;bq=2.0*math.pi;al=1.0/504.0;cD=bb.append;cj=cO.gauss_next
  for r_id in range(q):
   bE=av[r_id];bD=au[r_id]
   if bE>sbf or bD>sbg:continue
   if cj is None:t1=a2()*bq;r1=ba(-2.0*bM(1.0-a2()));z1=bP(t1)*r1;z2=bL(t1)*r1;t2=a2()*bq;r2=ba(-2.0*bM(1.0-a2()));z3=bP(t2)*r2;z4=bL(t2)*r2;t3=a2()*bq;r3=ba(-2.0*bM(1.0-a2()));z5=bP(t3)*r3;z6=bL(t3)*r3
   else:bf=cO.gauss;z1=bf(0.0,1.0);z2=bf(0.0,1.0);z3=bf(0.0,1.0);z4=bf(0.0,1.0);z5=bf(0.0,1.0);z6=bf(0.0,1.0);cj=cO.gauss_next
   bB=ng+12.34*z1;bX=nf+16.64*(-0.237*z1+0.97150965*z2);bd=int(bN((bB-sl_g_tgt)*ak+0.5))
   if bd<30:bd=30
   elif bd>115:bd=115
   a4=bX-bE-at[r_id];a4=0.0 if a4<0.0 else a4;a3=bB-bD-ar[r_id];a3=0.0 if a3<0.0 else a3;bT=ba(a4);bS=ba(a3);ab=(-1.2768+4.7144*bT-0.000751*a4)+(4.4677+2.3744*bT-0.024565*a4)*z3;ab=0.0 if ab<0.0 else(a4 if ab>a4 else ab);aa=(-1.2768+4.7144*bS-0.000751*a3)+(4.4677+2.3744*bS-0.024565*a3)*z4;aa=0.0 if aa<0.0 else(a3 if aa>a3 else aa);bv=a4-ab;bu=a3-aa;aS=ai[r_id]+int(bN(bv*ak+ba(bv*al)*z5+0.5));aF=ah[r_id]+int(bN(bu*ak+ba(bu*al)*z6+0.5))
   if aF>=bd and(aS+aF)>=(bd+delta_jw):
    cD(r_id)
    if len(bb)==cH:break
  if len(bb)>=cH:
   N=[-1]*q
   for aW,r_id in enumerate(bb[:cH]):N[r_id]=aW
   a6=cO.getrandbits;bp=U12
   for aT,c in aq:
    sr=N[aT]
    if sr<0:continue
    r_=a6(4)
    while r_>=12:r_=a6(4)
    u=bp[r_];rs=rows[sr];a1=rs.get(c)
    if a1 is None:rs[c]=u
    else:
     nv=(a1[0]+u[0],a1[1]+u[1],a1[2]+u[2],a1[3]+u[3])
     if nv==(0,0,0,0):del rs[c]
     else:rs[c]=nv
   break
  G*=0.5;assert G>1e-4
 a6=cO.getrandbits;bp=U12
 for c in range(n_small):
  k=_poisson(cO,C[c])
  if k==0:continue
  if k>cH:k=cH
  for r_id in cO.sample(range(cH),k):
   r_=a6(4)
   while r_>=12:r_=a6(4)
   u=bp[r_];rs=rows[r_id];a1=rs.get(c)
   if a1 is None:rs[c]=u
   else:
    nv=(a1[0]+u[0],a1[1]+u[1],a1[2]+u[2],a1[3]+u[3])
    if nv==(0,0,0,0):del rs[c]
    else:rs[c]=nv
 alive_r=[bool(r)for r in rows];col_rows=[set()for _ in range(n_cols)]
 for r_id,r in enumerate(rows):
  if alive_r[r_id]:
   for c in r:col_rows[c].add(r_id)
 purge_stack_raw=[]
 def purge_singletons():
  a=[c for c in range(n_small,n_cols)if len(col_rows[c])==1]
  while a:
   c=a.pop()
   if len(col_rows[c])!=1:continue
   r_id=next(iter(col_rows[c]))
   if not alive_r[r_id]:continue
   alive_r[r_id]=False;purge_stack_raw.append((c,r_id))
   for c2 in list(rows[r_id].keys()):
    col_rows[c2].discard(r_id)
    if c2>=n_small and len(col_rows[c2])==1:a.append(c2)
 purge_singletons();m={c for c in range(n_cols)if col_rows[c]};E=set(m)
 for _,r_id in purge_stack_raw:E.update(rows[r_id].keys())
 cM=None
 if planted_kernel is not None:
  cL,cP,aJ=planted_kernel;gw=random.Random(aJ);cM={c:gw.randrange(1,Q_HX)for c in sorted(m)}
  for c in sorted(E-m):cM[c]=gw.randrange(1,Q_HX)
  aB=pow(cL[cP],-1,Q_HX)
  for r_id in range(cH):
   if alive_r[r_id]:a5=sum(z12_eval_mod(vv,CHI_HX,Q_HX)*cM[cc]for cc,vv in rows[r_id].items());a5+=sum(row_sm[r_id][s]*cL[s]for s in range(s_sm)if s!=cP);row_sm[r_id][cP]=(-aB*(a5%Q_HX))%Q_HX
  for _,r_id in purge_stack_raw:a5=sum(z12_eval_mod(vv,CHI_HX,Q_HX)*cM[cc]for cc,vv in rows[r_id].items());a5+=sum(row_sm[r_id][s]*cL[s]for s in range(s_sm)if s!=cP);row_sm[r_id][cP]=(-aB*(a5%Q_HX))%Q_HX
 O=[(c,list(rows[r_id].items()),list(row_sm[r_id]))for c,r_id in purge_stack_raw];ac=[(list(rows[i].items()),list(row_sm[i]))for i in range(cH)if alive_r[i]];K=len(m);a8=max(6,int(round(0.0001*I)));repurge_stack=[];active_cols=set(m);y=sum(alive_r)
 def try_drop_row(r_id,na):
  if not alive_r[r_id]or any(len(col_rows[cc])<2 for cc in rows[r_id]):return False,na
  alive_r[r_id]=False;a=[r_id];q1=[]
  for cc in rows[r_id]:
   col_rows[cc].discard(r_id)
   if len(col_rows[cc])==1:q1.append(cc)
  b=[];bad=False
  while q1:
   c1=q1.pop()
   if len(col_rows[c1])==0:bad=True;break
   if len(col_rows[c1])!=1:continue
   r0=next(iter(col_rows[c1]))
   if not alive_r[r0]:bad=True;break
   d0=rows[r0]
   if any(len(col_rows[cc])<2 for cc in d0 if cc!=c1)or z12_eval_mod(d0[c1],CHI_HX,Q_HX)==0:bad=True;break
   alive_r[r0]=False;a.append(r0);b.append((c1,list(d0.items()),list(row_sm[r0])))
   for cc in d0:
    col_rows[cc].discard(r0)
    if cc!=c1 and len(col_rows[cc])==1:q1.append(cc)
  if bad:
   for rr in reversed(a):
    alive_r[rr]=True
    for cc in rows[rr]:col_rows[cc].add(rr)
   return False,na
  repurge_stack.extend(b)
  for c1,_,_ in b:active_cols.discard(c1)
  return True,na-len(a)
 while y-len(active_cols)>a8:
  par=list(range(cH))
  def _find(x):
   while par[x]!=x:par[x]=par[par[x]];x=par[x]
   return x
  for c in active_cols:
   cr=col_rows[c]
   if len(cr)==2:
    r1,r2=cr;a,b=_find(r1),_find(r2)
    if a!=b:par[a]=b
  af={}
  for i in range(cH):
   if alive_r[i]:rt=_find(i);af[rt]=af.get(rt,0)+len(rows[i])+cI[i]
  aI=sorted(af.items(),key=lambda kv:-kv[1]);cU=y-len(active_cols)-a8;b3={rt for rt,_ in aI[:max(1,min(cU//2+1,max(1,len(aI)//100)))]};A=False
  for i in range(cH):
   if alive_r[i]and _find(i)in b3:
    bk,y=try_drop_row(i,y)
    if bk:
     A=True
     if y-len(active_cols)<=a8:break
  if not A:
   bw=sorted([(len(rows[i])+cI[i],i)for i in range(cH)if alive_r[i]and all(len(col_rows[cc])>=2 for cc in rows[i])],reverse=True)
   if not bw:break
   for _,i in bw[:max(1,cU)]:
    bk,y=try_drop_row(i,y)
    if bk:
     A=True
     if y-len(active_cols)<=a8:break
   if not A:break
 w=len(m-(active_cols|{c for c,_,_ in repurge_stack}));W=y-len(active_cols);assert w==0;f=0
 if planted_kernel is not None:
  cL,_,_=planted_kernel;bt={c:cM[c]for c in active_cols}
  for c1,ents,cR in reversed(repurge_stack):
   R=0;a5=sum(cR[s]*cL[s]for s in range(s_sm))
   for cc,vv in ents:
    vq=z12_eval_mod(vv,CHI_HX,Q_HX)
    if cc==c1:R=vq
    else:a5+=vq*bt[cc]
   vc=(-pow(R,-1,Q_HX)*(a5%Q_HX))%Q_HX;bt[c1]=vc
   if vc!=cM[c1]:f+=1
  assert f==0
 cJ=[];B=sum(alive_r);cS=_vinfo;aY=U12_SET;aZ=U12_INV;bm=z12_mul;_zs=z12_sub;cN=[sum(cS(vv)[0]for vv in rows[i].values())if alive_r[i]else 0 for i in range(cH)];Y=sum(cN[i]+cI[i]for i in range(cH)if alive_r[i]);pq=[]
 for c in range(n_small,n_cols):
  be=len(col_rows[c])
  if 2<=be<=24:heapq.heappush(pq,(be,c))
 assert all((len(rows[i])+cI[i])<=w_max for i in range(cH)if alive_r[i])
 while pq and B>24 and(Y/B)<W_target:
  b6,c=heapq.heappop(pq);be=len(col_rows[c])
  if be<2 or be!=b6 or be>24:continue
  cQ=None;aG=1e18
  for r_id in col_rows[c]:
   if rows[r_id][c]in aY:
    rw=len(rows[r_id])+cI[r_id]
    if rw<aG:cQ=r_id;aG=rw
  if cQ is None:continue
  F=rows[cQ];X=cI[cQ];aw=row_sm[cQ];aV=aZ[F[c]];aO=[r_id for r_id in col_rows[c]if r_id!=cQ];ok=True;S=[];ce=_U12_MP;cd=_U12_NMP;Fi=tuple(F.items())
  for r_id in aO:
   by=rows[r_id][c];b4=ce.get(by);a7=b4[aV]if b4 is not None else bm(by,aV);bC=cS(a7)[0];nr=dict(rows[r_id]);P=cN[r_id];bW=nr.get;fm=ce.get(a7);cz=cd.get(a7)
   if fm is not None:
    cA=fm.get;b5=cz.get
    for cc,vv in Fi:
     ov=bW(cc)
     if ov is None:
      nv=b5(vv)
      if nv is not None:nr[cc]=nv;P+=1;continue
      mv=bm(a7,vv);nv=(-mv[0],-mv[1],-mv[2],-mv[3])
      if nv[0]>255 or nv[0]<-255 or nv[1]>255 or nv[1]<-255 or nv[2]>255 or nv[2]<-255 or nv[3]>255 or nv[3]<-255:ok=False;break
      nr[cc]=nv;P+=cS(nv)[0]
     else:
      mv=cA(vv)
      if mv is None:mv=bm(a7,vv)
      nv=(ov[0]-mv[0],ov[1]-mv[1],ov[2]-mv[2],ov[3]-mv[3]);P-=cS(ov)[0]
      if not(nv[0]or nv[1]or nv[2]or nv[3]):del nr[cc]
      else:
       if nv[0]>255 or nv[0]<-255 or nv[1]>255 or nv[1]<-255 or nv[2]>255 or nv[2]<-255 or nv[3]>255 or nv[3]<-255:ok=False;break
       nr[cc]=nv;P+=cS(nv)[0]
   else:
    for cc,vv in Fi:
     ov=bW(cc)
     if ov is None:
      mv=bm(a7,vv);nv=(-mv[0],-mv[1],-mv[2],-mv[3])
      if nv[0]>255 or nv[0]<-255 or nv[1]>255 or nv[1]<-255 or nv[2]>255 or nv[2]<-255 or nv[3]>255 or nv[3]<-255:ok=False;break
      nr[cc]=nv;P+=cS(nv)[0]
     else:
      mv=bm(a7,vv);nv=(ov[0]-mv[0],ov[1]-mv[1],ov[2]-mv[2],ov[3]-mv[3]);P-=cS(ov)[0]
      if not(nv[0]or nv[1]or nv[2]or nv[3]):del nr[cc]
      else:
       if nv[0]>255 or nv[0]<-255 or nv[1]>255 or nv[1]<-255 or nv[2]>255 or nv[2]<-255 or nv[3]>255 or nv[3]<-255:ok=False;break
       nr[cc]=nv;P+=cS(nv)[0]
   V=X if bC==1 else bC*X
   if not ok or(P+cI[r_id]+V)>w_max:ok=False;break
   S.append((r_id,nr,a7,V,P))
  if not ok:continue
  cT={}
  for cc in F:
   if cc!=c:cT[cc]=cT.get(cc,0)+1
  for r_id,nr,_,_,_ in S:
   for cc in rows[r_id]:
    if cc!=c and cc not in nr:cT[cc]=cT.get(cc,0)+1
   for cc in nr:
    if cc not in rows[r_id]:cT[cc]=cT.get(cc,0)-1
  if any(len(col_rows[cc])<=d0 for cc,d0 in cT.items()if d0>0):continue
  cJ.append((c,list(F.items()),list(aw),X));alive_r[cQ]=False;B-=1;Y-=(cN[cQ]+X)
  for cc in list(F.keys()):col_rows[cc].discard(cQ)
  J=set()
  for r_id,nr,a7,V,P in S:
   aH=rows[r_id];Y+=(P-cN[r_id])+V;cN[r_id]=P;cI[r_id]+=V;aX=z12_eval_mod(a7);bV=row_sm[r_id]
   for j in range(s_sm):bV[j]=(bV[j]-aX*aw[j])%Q_HX
   for cc in aH:
    if cc not in nr:col_rows[cc].discard(r_id);J.add(cc)
   for cc in nr:
    if cc not in aH:col_rows[cc].add(r_id);J.add(cc)
   rows[r_id]=nr
   if not nr:alive_r[r_id]=False;B-=1;Y-=cI[r_id]
  bj=[cc for cc in(J|set(F.keys()))if len(col_rows[cc])==1]
  while bj:
   c1=bj.pop()
   if len(col_rows[c1])!=1:continue
   rc=next(iter(col_rows[c1]))
   if not alive_r[rc]or any(len(col_rows[cc])<2 for cc in rows[rc]if cc!=c1):continue
   if z12_eval_mod(rows[rc][c1],CHI_HX,Q_HX)==0:continue
   cJ.append((c1,list(rows[rc].items()),list(row_sm[rc]),cI[rc]));alive_r[rc]=False;B-=1;Y-=(cN[rc]+cI[rc])
   for cc in list(rows[rc].keys()):
    col_rows[cc].discard(rc);J.add(cc)
    if cc!=c1 and len(col_rows[cc])==1:bj.append(cc)
  for cc in J:
   if cc>=n_small:
    d=len(col_rows[cc])
    if 2<=d<=24:heapq.heappush(pq,(d,cc))
 cK=[i for i in range(cH)if alive_r[i]];assert all((sum(_vinfo(vv)[0]for vv in rows[i].values())+cI[i])<=w_max for i in cK);bc=len(cK);_c2r={c:[]for c in range(n_small,n_cols)};_rem={}
 for r in cK:
  k=0
  for cc in rows[r]:
   if cc>=n_small:_c2r[cc].append(r);k+=1
  _rem[r]=k
 _cd={c:len(v)for c,v in _c2r.items()};_rd=set();_dn=set();_i2={c:0 for c in _cd};_q1=[]
 for r in cK:
  if _rem[r]==1:_q1.append(r)
  elif _rem[r]==2:
   for cc in rows[r]:
    if cc>=n_small:_i2[cc]+=3
 _fh=[(-(_cd[c]+_i2[c]),c)for c in _cd if _cd[c]>0];heapq.heapify(_fh);rec_order=[];rec_piv_row={};rec_piv_lbl={}
 def _dec(c0):
  for r2 in _c2r[c0]:
   if r2 in _rd:continue
   o=_rem[r2];_rem[r2]=o-1
   if o==2:
    _q1.append(r2)
    for c2 in rows[r2]:
     if c2>=n_small and c2 not in _dn:_i2[c2]-=3
   elif o==3:
    for c2 in rows[r2]:
     if c2>=n_small and c2 not in _dn:_i2[c2]+=3;heapq.heappush(_fh,(-(_cd[c2]+_i2[c2]),c2))
 def _pl():
  h=0
  while h<len(_q1):
   r=_q1[h];h+=1
   if r in _rd or _rem[r]!=1:continue
   uc=next((cc for cc in rows[r]if cc>=n_small and cc not in _dn),-1)
   if uc<0 or rows[r][uc]not in U12_SET:continue
   _rd.add(r);_dn.add(uc);rec_piv_row[uc]=r;rec_piv_lbl[r]=len(rec_order);rec_order.append(uc);_dec(uc)
  _q1.clear()
 _pl()
 while _fh:
  k0,c=heapq.heappop(_fh)
  if c in _dn or _cd[c]<=0:continue
  sc=_cd[c]+_i2[c]
  if-sc>k0:heapq.heappush(_fh,(-sc,c));continue
  _dn.add(c);_dec(c);_pl()
 D={c:k for k,c in enumerate(rec_order)};n=[]
 for k,c in enumerate(rec_order):
  r_id=rec_piv_row[c];ad=rows[r_id]
  for cc in ad:
   if cc in D:assert D[cc]<=k
  n.append((c,ad[c],[(cc,vv)for cc,vv in ad.items()if cc!=c],list(row_sm[r_id]),))
 M=[r_id for r_id in cK if r_id not in rec_piv_lbl];aC=sum(_vinfo(v)[0]for r_id in cK for v in rows[r_id].values());ap=sum(1 for r_id in cK for v in rows[r_id].values()for tv in _vinfo(v)[3]if abs(tv)==1);U=ap/max(aC,1);aD=U*7.65+(1.0-U)*22.0;aP=sum(sum(_vinfo(vv)[0]for vv in rows[r_id].values())+cI[r_id]for r_id in cK)/max(bc,1);ae=sum(sum(_vinfo(vv)[0]for vv in rows[r_id].values())+cI[r_id]for r_id in cK);an=sum(sum(_vinfo(vv)[0]for _,vv in ents)+pw for _,ents,_,pw in cJ);H=(ae+an)/max(bc+len(cJ),1);z=sorted({c for r_id in cK for c in rows[r_id]if c not in D});T=[(list(rows[r_id].items()),list(row_sm[r_id]))for r_id in M];ao=set(z)|set(rec_order)|{c for c,_,_,_ in cJ}|{c for c,_,_ in repurge_stack};g=len(m-ao);l=0
 if planted_kernel is not None:
  cL,_,_=planted_kernel;br={c:cM[c]for c in z}
  for c1,pv,cw,cR in n:
   R=z12_eval_mod(pv,CHI_HX,Q_HX);a5=sum(cR[s]*cL[s]for s in range(s_sm))
   for cc,vv in cw:a5+=z12_eval_mod(vv,CHI_HX,Q_HX)*br[cc]
   vc=(-pow(R,-1,Q_HX)*(a5%Q_HX))%Q_HX;br[c1]=vc
   if vc!=cM[c1]:l+=1
  for c1,ents,cR,_ in reversed(cJ):
   R=0;a5=sum(cR[s]*cL[s]for s in range(s_sm))
   for cc,vv in ents:
    vq=z12_eval_mod(vv,CHI_HX,Q_HX)
    if cc==c1:R=vq
    else:a5+=vq*br[cc]
   vc=(-pow(R,-1,Q_HX)*(a5%Q_HX))%Q_HX;br[c1]=vc
   if vc!=cM[c1]:l+=1
  assert l==0
 return dict(log2U=log2U,U=I,seed=seed,n_rels=cH,n_cols_2core=K,texc=a8,final_surplus=W,n_merge=len(cJ),repurge_stack_len=len(repurge_stack),purge_stack_len=len(O),post_peel_cols_lost=w,post_merge_cols_lost=g,repurge_backsub_errors=f,n_reconstruct_unit=0,cols_unrecovered_tri=g,unrecovered_frac=round(g/max(1,K),6),N_sw=bc,N_l=len(M),N_rec=len(n),N_sw_U=round(bc/I,6),N_l_U=round(len(M)/I,6),mean_w=round(aP,2),merge_stack_mean_w=round(H,4),exp_unit=round(U,5),k5_meas=round(aD,4),n_live_cols=len(z),live_col_set=z,rec_order=rec_order,recorded_pivots=n,live_rows_full=T,merge_stack=[(c,e,s)for c,e,s,_ in cJ],repurge_stack=repurge_stack,purge_stack=O,cols_2core=m,rows_2core=ac,w_all=cM,)
def main():
 e=sys.stdin.read().strip();c=json.loads(e)if e else{};a=int(c.get("log2U",13));d=int(c.get("seed",2));wt=int(c.get("W_target",200))
 if not(10<=a<=15):raise ValueError("log2U must be in [10, 15]")
 if not(100<=wt<=300):raise ValueError("W_target must be in [100, 300]")
 b=run_filtsim_z12(log2U=a,seed=d,W_target=wt)
 for k in("live_col_set","rec_order","recorded_pivots","live_rows_full","merge_stack","repurge_stack","purge_stack","cols_2core","rows_2core","w_all"):b.pop(k,None)
 b["checks_ok"]=(b["N_l"]>0 and b["N_rec"]>0 and b["exp_unit"]>0.50 and b["post_peel_cols_lost"]==0 and b["post_merge_cols_lost"]==0 and b["cols_unrecovered_tri"]==0);print(json.dumps(b,separators=(",",":")))
 if not b["checks_ok"]:raise SystemExit(1)
import base64 as _b64,cmath as _cm,lzma as _lz;_M64=(1<<64)-1;_M47=(1<<47)-1;_M19=(1<<19)-1;_R9=tuple((i&127)*9 for i in range(640));_INV2P53=1.0/9007199254740992.0;_VCACHE={}
def _vinfo(v):
 r=_VCACHE.get(v)
 if r is not None:return r
 a0,a1,a2,a3=v
 if(a0>=0 and a2>=0)or(a0<=0 and a2<=0):t0,t2,t4=a0,a2,0
 elif abs(a0)<=abs(a2):t0,t2,t4=0,a0+a2,-a0
 else:t0,t2,t4=a0+a2,0,a2
 if(a1>=0 and a3>=0)or(a1<=0 and a3<=0):t1,t3,t5=a1,a3,0
 elif abs(a1)<=abs(a3):t1,t3,t5=0,a1+a3,-a1
 else:t1,t3,t5=a1+a3,0,a3
 t6=(t0,t1,t2,t3,t4,t5);a=n1=mx=0
 for x in t6:
  if x:
   ax=-x if x<0 else x;a+=1;n1+=ax
   if ax>mx:mx=ax
 r=(a,n1,mx,t6);_VCACHE[v]=r;return r
for _u0 in U12:_vinfo(_u0)
def _z12_canon(v):
 a=v
 for u in U12:
  w=z12_mul(v,u)
  if w<a:a=w
 return w if False else a
class _Xo256SS:
 __slots__=("s0","s1","s2","s3")
 def __init__(self,seed):
  x=((seed*0x9E3779B97F4A7C15)+0x123456789ABCDEF0)&_M64;st=[]
  for _ in range(4):x=(x+0x9E3779B97F4A7C15)&_M64;z=((x^(x>>30))*0xBF58476D1CE4E5B9)&_M64;z=((z^(z>>27))*0x94D049BB133111EB)&_M64;st.append((z^(z>>31))&_M64)
  self.s0,self.s1,self.s2,self.s3=st
 def u64(self):s0,s1,s2,s3=self.s0,self.s1,self.s2,self.s3;u=s1*5;a=(u*1152+_R9[u>>57])&_M64;t=(s1&_M47)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&_M19)<<45)+(s3>>19);self.s0,self.s1,self.s2,self.s3=s0,s1,s2,s3;return a
 def dbl(self):return(self.u64()>>11)*_INV2P53
 def gauss2(self):
  u1=self.dbl()
  if u1<1e-15:u1=1e-15
  u2=self.dbl();a=math.sqrt(-2.0*math.log(u1));b=6.283185307179586476925286766559*u2;return a*math.cos(b),a*math.sin(b)
 def poisson(self,lam):
  if lam<=0.0:return 0
  s0,s1,s2,s3=self.s0,self.s1,self.s2,self.s3;_M=_M64;b=_M47;c=_M19;e=_R9;d=_INV2P53
  if lam<30.0:
   L=math.exp(-lam);p=1.0;k=0
   while True:
    u=s1*5;a=(u*1152+e[u>>57])&_M;t=(s1&b)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&c)<<45)+(s3>>19);p*=(a>>11)*d
    if p<=L:self.s0,self.s1,self.s2,self.s3=s0,s1,s2,s3;return k
    k+=1
  u=s1*5;a=(u*1152+e[u>>57])&_M;t=(s1&b)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&c)<<45)+(s3>>19);u1=(a>>11)*d
  if u1<1e-15:u1=1e-15
  u=s1*5;a=(u*1152+e[u>>57])&_M;t=(s1&b)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&c)<<45)+(s3>>19);u2=(a>>11)*d;self.s0,self.s1,self.s2,self.s3=s0,s1,s2,s3;xv=lam+math.sqrt(lam)*math.sqrt(-2.0*math.log(u1))*math.cos(6.28318530717958647692*u2);k=int(math.floor(xv+0.5))if xv>=0.0 else-int(math.floor(-xv+0.5));return 0 if k<0 else k
import base64 as _b64,json as _js,lzma as _lz;globals().update({k:tuple(tuple(x)for x in v)for k,v in _js.loads(_lz.decompress(_b64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;04hFU0nb@h==4Nz;*Z$6nRjNWcy<r=ewW#PyL_YbixB?8L1=?KD2}+nGPx(UH0lzXH>5gSSqgh_MCWwvEmU7`p*;~8F|5@4=DRZf_>nAn2_bCsGT1kqz;B?4DSNe*z9{pmmUyk-Yx@Z?URX0S+qewJC@}vg4{sW>-@#5{RtE#g3A>I)ls7XT#~+y04*Mk{1DA}0)^d@z=Bg%0=xTdGk}YWiA<HIkLkEK0|5@^5+X8e&a9%P<;pPod#&-GfG?5JBI$Bx_LRZ203EZ8Cw;20MmQP4hKghb;whdXj*Ci-Y%0aYD)bBDIbrzc?y+Y*A&(ySM42Ka1t~1=TrJj@!$G=RF^dFx$E4-Hs*Fnfu&-vb?s&}lvz<Zm{9ra@xMKoIw_X%6USm=h@GElVl9V*${3kh&y#wvy{677NspmBpc4a|)Tdk0E>ZTmdR)5Fd`JQ=kOP&~u%smkDY@N_**Kqh*$BoF6-;7a%&lh(E#>H?Lb80qsFG{e$NLYS&=~g}O3}#nEr3?O5WK0triOkYpAY-&_H0A)*ropV{g&uu3NPW)yH$)`vpTCy;zldB(KV2+0yj()ytO{_sUe2wLKDC6CZX6qqFci{Fih*DN3oz~>aVr#C6K6hUDb`U4y(T8Y6!?#j3dg~m>cz8`2@%%O9c7f*r<`X+0z7sr>JF8)zYg)j0&XQ>xK5w-SY^rxOw-RON$c*BQ8}P(#CP<d-4NofRMqmx@w8^=WJKFKRXGyLg~cH2@ZS~D!G)<$;V+p2goqI0Knr0200000izVl!tfh$~00H>~(hC3pKcql}vBYQl0ssI200dcD")).decode()).items()})
_FILT_P1_CACHE={};_FILT_P2_CACHE={};_CDF_NB_CACHE={}
def _get_cdf_nb(Lf,Lg,t_dense):
 k=(Lf,Lg,t_dense);v=_CDF_NB_CACHE.get(k)
 if v is not None:return v
 nt=1000;ts=[0.0]*nt;b=[0.0]*nt;a=[0.0]*nt;d=c=0.0;g=math.exp
 for i in range(nt):t=t_dense+(1.0-t_dense)*(i+0.5)/nt;ts[i]=t;d+=g(Lf*(t-1.0)*LN2)/t;c+=g(Lg*(t-1.0)*LN2)/t;b[i]=d;a[i]=c
 b=[x/d for x in b];a=[x/c for x in a];p=bisect.bisect_left;m=4096;f=[]
 for l in(b,a):n=[p(l,i/m)for i in range(m)];o=[p(l,(i+1)/m)for i in range(m)];e=[nt if h+1>nt else h+1 for h in o];j=[lo if lo==hi else-1 for lo,hi in zip(n,o)];f.append((l,n,e,j))
 v=(ts,f[0],f[1]);_CDF_NB_CACHE[k]=v;return v
def _shift_rho_c(cs,x_lo,x_hi,kk,deg=13):
 if x_hi-x_lo<=0.25 and kk>=4 and len(cs)>deg+1:
  x0=0.5*(x_lo+x_hi);a=list(cs);m=len(a)
  for j in range(deg+1):
   for i in range(1,m-j):a[i]+=a[i-1]*x0
  q=a[m-1-deg:]
  if len(q)==14:return(kk-x0,*q)
 return None
def run_filtsim_z12_ladder(log2U=15,seed=0,Lf=77.00,Lg=78.00,Nf=535.22,Ng=660.87,excess=0.270,pexc=0.0,t_dense=0.80,t_mid_lo=0.70,targets=(200,250),kmax=64,cmax=255,w_max=4096,pf_s=60.3,pg_s=61.1,ret_f=1.0,ret_g=1.0,sbf=420.0,sbg=470.0,sl_g_tgt=496.0,delta_jw=42,q_step=4.0,gate_mode="coupled_2d_np_row_rejection",p_min_f=29,p_min_g=27,k_cap=2.20,use_p1_cache=False,return_2core=False):
 cg=(log2U,seed,Lf,Lg,Nf,Ng,excess,t_dense,t_mid_lo,pf_s,pg_s,ret_f,ret_g,q_step,gate_mode)if(use_p1_cache and gate_mode=="coupled_2d_np_row_rejection")else None
 cu=_FILT_P1_CACHE.get(cg)if cg is not None else None
 cz=(cg,sbf,sbg,p_min_f,p_min_g)if cg is not None else None
 cA=_FILT_P2_CACHE.get(cz)if cz is not None else None
 if cu is not None:
  Up,ch,Rp,ci,cv,W,V,K,J,U_sparse,U,D,col_log2p,bf,C,f,w_mid,w_mid_28,z,d,Y,X,G,F,y,s,au,R,Q,I,H,a9,aI=cu
  cB=Up-ch;bC=_Xo256SS(0);bC.s0,bC.s1,bC.s2,bC.s3=aI;_M=_M64;bE=bC.poisson
 else:
  bC=_Xo256SS(seed);uf,ug=Nf/Lf,Ng/Lg;cT,cS=rho_exact(uf),rho_exact(ug);ci=math.exp(Lf*LN2)/(Lf*LN2);cv=math.exp(Lg*LN2)/(Lg*LN2);aR=ci+cv;Up=1<<log2U;ch=int(math.floor(Up*(ci/aR)+0.5));cB=Up-ch;Rp=int(math.floor(excess*Up+0.5));ah=min(t_dense*min(Lf,Lg),max(8.0,math.log(Rp/25.0)/LN2+math.log(6.0)/LN2));ps=primes_upto(int(math.floor(math.exp(ah*LN2))));be=len(ps);aW=(be+11)//12;W=(ah/Lf)if t_mid_lo<=0.0 else max(t_mid_lo,ah/Lf);V=(ah/Lg)if t_mid_lo<=0.0 else max(t_mid_lo,ah/Lg);K=int(math.floor(ch*max(0.0,math.exp(t_dense*Lf*LN2)/(t_dense*Lf*LN2)-math.exp(W*Lf*LN2)/(W*Lf*LN2))/ci+0.5))if W<t_dense-1e-9 else 0;J=int(math.floor(cB*max(0.0,math.exp(t_dense*Lg*LN2)/(t_dense*Lg*LN2)-math.exp(V*Lg*LN2)/(V*Lg*LN2))/cv+0.5))if V<t_dense-1e-9 else 0;U_sparse=Up+K+J;U=U_sparse+2*aW;nt=1000;ts,bL,bK=_get_cdf_nb(Lf,Lg,t_dense);bB=[0.0]*nt;aM=[0.0]*nt;bP=(t_dense-W)/nt
  if K>0:
   tf=0.0
   for i in range(nt):t=W+(t_dense-W)*(i+0.5)/nt;bB[i]=t;tf+=math.exp(Lf*(t-t_dense)*LN2)/t;aM[i]=tf
   aM=[x/tf for x in aM]
  bA=[0.0]*nt;aL=[0.0]*nt;bO=(t_dense-V)/nt
  if J>0:
   tg=0.0
   for i in range(nt):t=V+(t_dense-V)*(i+0.5)/nt;bA[i]=t;tg+=math.exp(Lg*(t-t_dense)*LN2)/t;aL[i]=tg
   aL=[x/tg for x in aL]
  D=[0.0]*U;col_log2p=[0.0]*U;bf=[0]*U;C=[0]*U;f=[0.0]*U;bw=(1.0-t_dense)/nt;b0=0;ef=bisect.bisect_left;dY=math.exp;import cm_models as _CM;bx=_CM._RHO_C_REV;by=_CM._RHO_C_LEN;ee=getattr(rho_exact,"__wrapped__",rho_exact);_M=_M64;bV=_R9;bT=_M47;bU=_M19;c8=_INV2P53;s0,s1,s2,s3=bC.s0,bC.s1,bC.s2,bC.s3;df=4096
  for ac,d7,(dA,ds,bN,du),ca,cm,bY,cI,c9 in((0,ch,bL,uf,Lf,cT,pf_s,ret_f),(1,cB,bK,ug,Lg,cS,pg_s,ret_g)):
   dU=(excess*aR/bY)if bY>0.0 else 0.0;c7=0.90*Rp;dS=int(ca-1.0);dT=int(ca-t_dense)+1;bF={}
   for cP in range(max(1,dS),min(by,dT+2)):
    eb=max(0.0,cP-(ca-t_dense));ed=min(1.0,cP-(ca-1.0));dK=_shift_rho_c(bx[cP],eb,ed,cP)
    if dK is not None:bF[cP]=dK
   bH=-cm*LN2
   for _ in range(d7):
    u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);rv=(bS>>11)*c8;bi=int(rv*df)
    if bi>=df:bi=df-1
    idx=du[bi]
    if idx<0:idx=ef(dA,rv,ds[bi],bN[bi])
    if idx>=nt:idx=nt-1
    u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);tv=ts[idx]+((bS>>11)*c8-0.5)*bw;lb=cm*tv;ut=ca-tv
    if ut<=1.0:cG=1.0
    else:
     ku=int(ut)
     if ut>ku:ku+=1
     ce=bF.get(ku)
     if ce is not None:
      ea,q0,q1,q2,q3,q4,q5,q6,q7,q8,q9,d5,d4,d3,d2=ce;x=ea-ut;v=(((((((((((((q0*x+q1)*x+q2)*x+q3)*x+q4)*x+q5)*x+q6)*x+q7)*x+q8)*x+q9)*x+d5)*x+d4)*x+d3)*x+d2);cG=v if v>0.0 else 0.0
     else:cG=ee(ut)
    rm=c9 if lb>cI else 1.0;cV=dU*cG*rm*dY(tv*bH);D[b0]=c7 if cV>c7 else cV;col_log2p[b0]=lb;C[b0]=ac;f[b0]=lb if lb>cI else 0.0;b0+=1
  bC.s0,bC.s1,bC.s2,bC.s3=s0,s1,s2,s3
  for ac,d8,dB,dj,dz,ca,cm,bY,cI,c9 in((0,K,aM,bB,bP,uf,Lf,cT,pf_s,ret_f),(1,J,aL,bA,bO,ug,Lg,cS,pg_s,ret_g)):
   for _ in range(d8):idx=min(nt-1,bisect.bisect_left(dB,bC.dbl()));t=dj[idx]+(bC.dbl()-0.5)*dz;lb=cm*t;rm=c9 if lb>cI else 1.0;da=(rho_exact(ca-t)/bY)if bY>0.0 else 0.0;cV=min(0.90*Rp,excess*aR*da*rm/math.exp(lb*LN2));D[b0]=cV;col_log2p[b0]=lb;C[b0]=ac;f[b0]=lb if lb>cI else 0.0;b0+=1
  for ac,(ca,cm,bY)in enumerate(((uf,Lf,cT),(ug,Lg,cS))):
   for i in range(0,be,12):q=ps[i];lp=math.log(float(q))/LN2;da=(rho_exact(ca-lp/cm)/bY)if bY>0.0 else 0.0;D[b0]=Rp*min(0.90,12.0*da/q);col_log2p[b0]=lp;bf[b0]=q;C[b0]=ac;f[b0]=0.0;b0+=1
  w_mid=w_mid_28=0.0
  for ca,cm,bY,bl in((uf,Lf,cT,W if K>0 else t_dense),(ug,Lg,cS,V if J>0 else t_dense)):
   cF=ah/cm
   if bl>cF+1e-12:
    dt=(bl-cF)/256.0
    for i in range(256):
     t=cF+dt*(i+0.5);dw=((rho_exact(ca-t)/bY)if bY>0.0 else 0.0)*dt/t;w_mid+=dw
     if cm*t<=28.0:w_mid_28+=dw
 d=Rp;P=Rp;B=0.0;A=0.0;h=1.0;M=1.0;L=1.0;n=1.0;l=1.0;ag=Nf;af=Ng;row_e=[[]for _ in range(Rp)]
 if gate_mode=="coupled_2d_np_row_rejection":
  if cu is None:z=0.29 if log2U<=14 else(0.50 if log2U==15 else 0.58);a9=(bC.s0,bC.s1,bC.s2,bC.s3)
  ay=1.0/q_step;aj=True
  while True:
   if cu is not None and aj:
    aj=False;d=cu[19]
   else:
    aj=False;bC.s0,bC.s1,bC.s2,bC.s3=a9;d=max(Rp,int(math.ceil(Rp/z)));bk=d/Rp;Y=[0.0]*d;X=[0.0]*d;G=[0.0]*d;F=[0.0]*d;y=[0]*d;s=[0]*d;aV=[0]*d;au=[];ap=au.append;R=Q=I=H=0;_M=_M64;bV=_R9;bT=_M47;bU=_M19;ba=_INV2P53;bI=math.exp;bg=math.sqrt;bG=math.log;bJ=math.cos;bu=math.floor;s0,s1,s2,s3=bC.s0,bC.s1,bC.s2,bC.s3;bs=0.90*d
    for c in range(U_sparse):
     ax=D[c]*bk
     if ax>bs:ax=bs
     if ax<=0.0:continue
     if ax<30.0:
      Lm=bI(-ax);u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);pm=(bS>>11)*ba
      if pm<=Lm:continue
      k=1
      while True:
       u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);pm*=(bS>>11)*ba
       if pm<=Lm:break
       k+=1
     else:
      u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);u1=(bS>>11)*ba
      if u1<1e-15:u1=1e-15
      u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);u2=(bS>>11)*ba;xv=ax+bg(ax)*bg(-2.0*bG(u1))*bJ(6.28318530717958647692*u2);k=int(bu(xv+0.5))if xv>=0.0 else-int(bu(-xv+0.5))
      if k<0:k=0
     if k<=0:continue
     if k>d:k=d
     cj=c+1;sd=C[c];cq=col_log2p[c];bo=(f[c]>0.0);dg=0 if bo else int(bu(cq*ay+0.5))
     if bo:
      if sd==0:R+=k;a_=Y
      else:Q+=k;a_=X
      if k==1:
       u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);r=bS%d;a_[r]+=cq;ap((c,sd,r))
      else:
       b2=[];ra=b2.append
       for _ in range(k):
        while True:
         u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);r=bS%d
         if aV[r]!=cj:break
        aV[r]=cj;a_[r]+=cq;ra(r)
       ap((c,sd,b2))
     else:
      if sd==0:I+=k;a8=G;a5=y
      else:H+=k;a8=F;a5=s
      if k==1:
       u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);r=bS%d;a8[r]+=cq;a5[r]+=dg;ap((c,2+sd,r))
      else:
       b2=[];ra=b2.append
       for _ in range(k):
        while True:
         u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);r=bS%d
         if aV[r]!=cj:break
        aV[r]=cj;a8[r]+=cq;a5[r]+=dg;ra(r)
       ap((c,2+sd,b2))
    bC.s0,bC.s1,bC.s2,bC.s3=s0,s1,s2,s3;del aV
    if cg is not None:_FILT_P1_CACHE.clear();_FILT_P1_CACHE[cg]=(Up,ch,Rp,ci,cv,W,V,K,J,U_sparse,U,D,col_log2p,bf,C,f,w_mid,w_mid_28,z,d,Y,X,G,F,y,s,au,R,Q,I,H,a9,(bC.s0,bC.s1,bC.s2,bC.s3))
   aK=[0]*d;P=0;a7=0.0;a6=0.0;ai=math.floor;ao=24 if q_step>4.0 else 30;bh=(sl_g_tgt>=550.0);a4=(delta_jw<0);bv=float(delta_jw)
   if cA is not None and cA[0]==d:
    _,a3,aQ,aP,aO,aN,bz=cA;bC.s0,bC.s1,bC.s2,bC.s3=bz
    for cs in range(len(a3)):
     r=a3[cs];cd=aQ[cs];b5=aP[cs];bc=aO[cs];aD=aN[cs]
     if bh:bX=0
     else:
      bX=int(ai((b5-sl_g_tgt)*ay+0.5))
      if bX<ao:bX=ao
      elif bX>115:bX=115
     ab=int(ai((cd+b5+bv)*ay+0.5))if a4 else(bX+delta_jw)
     if ab<bX:ab=bX
     if aD>=bX and(bc+aD)>=ab:aK[r]=1;P+=1;a7+=cd;a6+=b5
   else:
    aA=math.sqrt;cO=math.log;cQ=math.cos;cN=math.sin;b7=1.0/9007199254740992.0;cR=6.283185307179586476925286766559;bV=_R9;bT=_M47;bU=_M19;s0,s1,s2,s3=bC.s0,bC.s1,bC.s2,bC.s3;dX=min(13,max(0,p_min_f-22));dW=min(13,max(0,p_min_g-22));dR,dQ,dP=_BSM_M535[dX];dJ,dI,dH=_BSM_S535[dX];dO,dN,dM=_BSM_M542[dW];dG,dF,dE=_BSM_S542[dW];bj=1.0/504.0;a1=(cz is not None and cA is None);a3=[];aQ=[];aP=[];aO=[];aN=[]
    for r in range(d):
     c5=Y[r];c4=X[r]
     if c5>sbf or c4>sbg:continue
     u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);u1=(bS>>11)*b7
     if u1<1e-15:u1=1e-15
     u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);u2=(bS>>11)*b7;co=aA(-2.0*cO(u1));ct=cR*u2;z1=co*cQ(ct);z2=co*cN(ct);u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);u1=(bS>>11)*b7
     if u1<1e-15:u1=1e-15
     u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);u2=(bS>>11)*b7;co=aA(-2.0*cO(u1));ct=cR*u2;z3=co*cQ(ct);z4=co*cN(ct);u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);u1=(bS>>11)*b7
     if u1<1e-15:u1=1e-15
     u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);u2=(bS>>11)*b7;co=aA(-2.0*cO(u1));ct=cR*u2;z5=co*cQ(ct);z6=co*cN(ct);b5=Ng+12.34*z1;cd=Nf+16.64*(-0.237*z1+0.97150965*z2);b4=cd-c5-G[r];b4=0.0 if b4<0.0 else b4;b3=b5-c4-F[r];b3=0.0 if b3<0.0 else b3;dl=aA(b4);dk=aA(b3);aZ=(dR+dQ*dl+dP*b4)+(dJ+dI*dl+dH*b4)*z3;aZ=0.0 if aZ<0.0 else(b4 if aZ>b4 else aZ);aY=(dO+dN*dk+dM*b3)+(dG+dF*dk+dE*b3)*z4;aY=0.0 if aY<0.0 else(b3 if aY>b3 else aY);cZ=b4-aZ;cY=b3-aY;bc=y[r]+int(ai(cZ*ay+aA(cZ*bj)*z5+0.5));aD=s[r]+int(ai(cY*ay+aA(cY*bj)*z6+0.5))
     if a1:a3.append(r);aQ.append(cd);aP.append(b5);aO.append(bc);aN.append(aD)
     if bh:bX=0
     else:
      bX=int(ai((b5-sl_g_tgt)*ay+0.5))
      if bX<ao:bX=ao
      elif bX>115:bX=115
     ab=int(ai((cd+b5+bv)*ay+0.5))if a4 else(bX+delta_jw)
     if ab<bX:ab=bX
     if aD>=bX and(bc+aD)>=ab:aK[r]=1;P+=1;a7+=cd;a6+=b5
    bC.s0,bC.s1,bC.s2,bC.s3=s0,s1,s2,s3
    if a1:_FILT_P2_CACHE[cz]=(d,a3,aQ,aP,aO,aN,(s0,s1,s2,s3))
   if P>=Rp:
    N=[-1]*d;cy=0;B=0.0;A=0.0
    for r in range(d):
     if aK[r]and cy<Rp:
      N[r]=cy;cy+=1
      if Y[r]>B:B=Y[r]
      if X[r]>A:A=X[r]
    assert cy==Rp;ag=a7/P;af=a6/P;break
   z*=0.5;assert z>1e-6
  assert B<=sbf+1e-9 and A<=sbg+1e-9 and U<=0xFFFFFF;h=P/d;cM=[0,0,0,0];ei=U12;s0,s1,s2,s3=bC.s0,bC.s1,bC.s2,bC.s3;c6=N;de=row_e;_M=_M64;bV=_R9;bT=_M47;bU=_M19;b7=_INV2P53;dV=int;dD=type
  for c,dx,b2 in au:
   if dD(b2)is dV:
    sr=c6[b2]
    if sr<0:continue
    u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);de[sr].append(c|((bS%12)<<24));cM[dx]+=1
   else:
    aE=0
    for bM in b2:
     sr=c6[bM]
     if sr<0:continue
     aE+=1;u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);de[sr].append(c|((bS%12)<<24))
    if aE:cM[dx]+=aE
  ar,aq,al,ak=cM;bC.s0,bC.s1,bC.s2,bC.s3=s0,s1,s2,s3;del aK,N
  if cg is None:del au,Y,X,G,F,y,s
  at=[0]*Rp;ei=U12;bE=bC.poisson;re=de
  for c in range(U_sparse,U):
   k=bE(D[c])
   if k<=0:continue
   if k>Rp:k=Rp
   q=bf[c];cj=c+1;s0,s1,s2,s3=bC.s0,bC.s1,bC.s2,bC.s3
   if q>0:
    cK=1.0/q;cC=int(cK*9007199254740992.0)
    while cC*b7<cK:cC+=1
    while cC>0 and(cC-1)*b7>=cK:cC-=1
    cX=cC<<11
    for _ in range(k):
     while True:
      u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);sr=bS%Rp
      if at[sr]!=cj:break
     u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);at[sr]=cj;ui=bS%12;u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19)
     if bS<cX:
      v=2
      while True:
       u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19)
       if bS<cX:v+=1
       else:break
      re[sr].append(c|(ui<<24)|(v<<28))
     else:re[sr].append(c|(ui<<24))
   else:
    for _ in range(k):
     while True:
      u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);sr=bS%Rp
      if at[sr]!=cj:break
     u=s1*5;bS=(u*1152+bV[u>>57])&_M;t=(s1&bT)<<17;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3&bU)<<45)+(s3>>19);at[sr]=cj;re[sr].append(c|((bS%12)<<24))
   bC.s0,bC.s1,bC.s2,bC.s3=s0,s1,s2,s3
  aw=R/d;aU=ar/Rp;M=(aU/aw)if aw>0.0 else 1.0;av=Q/d;aT=aq/Rp;L=(aT/av)if av>0.0 else 1.0;an=I/d;aG=al/Rp;n=(aG/an)if an>0.0 else 1.0;am=H/d;aF=ak/Rp;l=(aF/am)if am>0.0 else 1.0
 else:raise ValueError(f"Unsupported gate_mode: {gate_mode}")
 row_alive=[bool(e)for e in row_e];aH=[0.0]*Rp;colw=[0]*U;cw=[0]*U;nalive=0;_CM=0xFFFFFF
 for i in range(Rp):
  cH=row_e[i]
  if not cH:continue
  nalive+=1;w=w_mid+len(cH)
  for pk in cH:c=pk&_CM;colw[c]+=1;cw[c]^=i
  assert w<=w_max;aH[i]=w
 sq=[c for c in range(U)if colw[c]==1];ncols=sum(1 for w in colw if w>0);qh=0
 while qh<len(sq):
  c=sq[qh];qh+=1
  if colw[c]!=1:continue
  ri=cw[c]
  if not row_alive[ri]:continue
  row_alive[ri]=False;nalive-=1
  for pk in row_e[ri]:
   cc=pk&_CM;d1=colw[cc]-1;colw[cc]=d1;cw[cc]^=ri
   if d1==0:ncols-=1
   elif d1==1:sq.append(cc)
 sq.clear();g=ncols;ae=nalive;n_repurge_pivs=0;br=W if K>0 else t_dense;bq=V if J>0 else t_dense;Z=int(math.ceil(ch*(math.exp(br*Lf*LN2)/(br*Lf*LN2))/ci+cB*(math.exp(bq*Lg*LN2)/(bq*Lg*LN2))/cv));aS=max(6,int(pexc*Up));cx=aS+Z
 if return_2core:return dict(rows=[dict((pk&_CM,ei[(pk>>24)&15])if pk<0x10000000 else(pk&_CM,tuple((pk>>28)*x for x in ei[(pk>>24)&15]))for pk in row_e[i])for i in range(Rp)if row_alive[i]],U=U,U_sparse=U_sparse,w_mid=w_mid,h_omit=Z,n_2c_rows=nalive,n_2c_cols=ncols)
 eg=[i for i in range(Rp)if row_alive[i]];crows=[None]*U
 for i in eg:
  for pk in row_e[i]:
   c=pk&_CM;cr=crows[c]
   if cr is None:crows[c]=[i]
   else:cr.append(i)
 del cw;par=list(range(Rp));S=[-1]*U;nd1=0
 def uf_find(x):
  while par[x]!=x:par[x]=par[par[x]];x=par[x]
  return x
 def safe_peel_bfs():
  nonlocal nalive,ncols,n_repurge_pivs,nd1;qh=0
  while qh<len(sq):
   c=sq[qh];qh+=1
   if colw[c]!=1:continue
   for ri in crows[c]:
    if row_alive[ri]:
     ok_r=True
     for pk in row_e[ri]:
      cc=pk&_CM
      if cc==c:
       if pk>=0x10000000:ok_r=False;break
      elif nd1>1 and colw[cc]<2:ok_r=False;break
     if not ok_r:break
     row_alive[ri]=False;nalive-=1;n_repurge_pivs+=1
     for pk in row_e[ri]:
      cc=pk&_CM;d1=colw[cc]-1;colw[cc]=d1
      if d1==0:ncols-=1;nd1-=1
      elif d1==1:nd1+=1;sq.append(cc)
     break
  sq.clear()
 while nalive-ncols>cx:
  eg=[i for i in eg if row_alive[i]]
  for i in eg:par[i]=i
  bb=[]
  for i in eg:
   for pk in row_e[i]:
    c=pk&_CM
    if colw[c]==2:
     cf=S[c]
     if cf<0:S[c]=i;bb.append(c)
     else:
      u0=cf
      while par[u0]!=u0:par[u0]=par[par[u0]];u0=par[u0]
      v0=i
      while par[v0]!=v0:par[v0]=par[par[v0]];v0=par[v0]
      if u0!=v0:par[u0]=v0
  for c in bb:S[c]=-1
  aa={};az={};dZ=aa.get;dC=az.get
  if nd1:
   for i in eg:
    cp=True
    for pk in row_e[i]:
     if colw[pk&_CM]<2:cp=False;break
    if not cp:continue
    rt=i
    while par[rt]!=rt:par[rt]=par[par[rt]];rt=par[rt]
    aa[rt]=dZ(rt,0.0)+aH[i];az[rt]=dC(rt,0)+1
  else:
   for i in eg:
    rt=i
    while par[rt]!=rt:par[rt]=par[par[rt]];rt=par[rt]
    aa[rt]=dZ(rt,0.0)+aH[i];az[rt]=dC(rt,0)+1
  if not aa:break
  if k_cap>0.0:
   for rt in aa:cnt=float(az[rt]);aa[rt]=(aa[rt]/cnt)*(cnt if cnt<k_cap else k_cap)
  dr=nalive-ncols-cx;nb=max(1,min(dr//2+1,max(1,len(aa)//100)));dv={rt for _,rt in heapq.nsmallest(nb,((-v,k)for k,v in aa.items()))};E=False
  for i in eg:
   if not row_alive[i]:continue
   rt=i
   while par[rt]!=rt:par[rt]=par[par[rt]];rt=par[rt]
   if rt not in dv:continue
   if nd1:
    cp=True
    for pk in row_e[i]:
     if colw[pk&_CM]<2:cp=False;break
    if not cp:continue
   row_alive[i]=False;nalive-=1;E=True
   for pk in row_e[i]:
    cc=pk&_CM;d1=colw[cc]-1;colw[cc]=d1
    if d1==1:nd1+=1;sq.append(cc)
   safe_peel_bfs()
   if nalive-ncols<=cx:break
  if not E:
   for i in eg:
    if not row_alive[i]:continue
    if nd1:
     cp=True
     for pk in row_e[i]:
      if colw[pk&_CM]<2:cp=False;break
     if not cp:continue
    row_alive[i]=False;nalive-=1;E=True
    for pk in row_e[i]:
     cc=pk&_CM;d1=colw[cc]-1;colw[cc]=d1
     if d1==1:nd1+=1;sq.append(cc)
    safe_peel_bfs()
    if nalive-ncols<=cx:break
   if not E:break
 T=g-(ncols+n_repurge_pivs);aB=nalive-(ncols+Z);n_merge_pivs=0;merge_piv_w_sum=0.0;r_e=[[(pk&_CM,ei[(pk>>24)&15])if pk<0x10000000 else(pk&_CM,tuple((pk>>28)*x for x in ei[(pk>>24)&15]))for pk in row_e[i]]for i in range(Rp)if row_alive[i]];nrows_tot=len(r_e);r_alive=[True]*nrows_tot;r_rw=[aH[i]for i in range(Rp)if row_alive[i]];del row_e,crows,colw,row_alive,aH,par,S,eg,at;ad=[w_mid]*nrows_tot;r_wmid_c=[w_mid]*nrows_tot;r_mid=[[]for _ in range(nrows_tot)];aJ=[1]*nrows_tot;cols=[[]for _ in range(U)]
 for i in range(nrows_tot):
  for c,v in r_e[i]:cols[c].append([i,v in U12_SET])
 def col_del(c,row):
  cl=cols[c]
  for idx in range(len(cl)):
   if cl[idx][0]==row:cl[idx]=cl[-1];cl.pop();return
 def col_upd(c,row,is_u):
  cl=cols[c]
  for idx in range(len(cl)):
   if cl[idx][0]==row:cl[idx][1]=is_u;return
 def col_key(c):
  cl=cols[c];wgt=len(cl)
  if wgt==1:return-2.0
  if wgt==2:_s=r_rw[cl[0][0]]+r_rw[cl[1][0]];return(-1.0+1e-4*_s)if _s<=256.0 else _s
  best=1e18
  for ri,is_u in cl:
   if is_u and r_rw[ri]<best:best=r_rw[ri]
  return float(wgt-2)*best
 def rfind(ents,col):
  lo,hi=0,len(ents)-1
  while lo<=hi:
   mid=(lo+hi)>>1;cc=ents[mid][0]
   if cc==col:return ents[mid][1]
   if cc<col:lo=mid+1
   else:hi=mid-1
  return None
 def mid_add(ml,ck,x):
  if x<=0.0:return
  for it in ml:
   if it[0]==ck:it[1]+=x;return
  ml.append([ck,x])
 def mid_combine(di,pi,m):
  mu=m in U12_SET;pm=r_mid[pi]
  if mu and not pm:return
  dm=r_mid[di];pnu=sum(it[1]for it in pm)
  if not mu:
   pu=r_wmid_c[pi]-pnu
   if pu>0.0:mid_add(dm,_z12_canon(m),pu)
  for pk,pc in pm:
   nk=pk if mu else _z12_canon(z12_mul(m,pk))
   if nk not in U12_SET:mid_add(dm,nk,pc)
 def eval_snap(W_tgt,maxc_cur,sseed):
  U5,G1=7.65,22.0;alive_idx=[i for i in range(nrows_tot)if r_alive[i]];N_sw=len(alive_idx);_vi=_vinfo;_U12S=U12_SET;e=sum(r_rw[i]for i in alive_idx);crs=[[]for _ in range(U_sparse)];rem_c=[0]*N_sw
  for a,ri in enumerate(alive_idx):
   cnt=0
   for c,_ in r_e[ri]:
    if c<U_sparse:crs[c].append(a);cnt+=1
   rem_c[a]=cnt
  cdeg=[len(crs[c])for c in range(U_sparse)];dc=[-1]*N_sw;col_done=[False]*U_sparse;peel_a=[];q1=[];inv2=[0]*U_sparse
  for a in range(N_sw):
   if rem_c[a]==1:q1.append(a)
   elif rem_c[a]==2:
    for c,_ in r_e[alive_idx[a]]:
     if c<U_sparse:inv2[c]+=3
  fheap=[]
  for c in range(U_sparse):
   if cdeg[c]>0:heapq.heappush(fheap,(-(cdeg[c]+inv2[c]),c))
  def _dec_l(c0):
   for a2 in crs[c0]:
    if dc[a2]>=0:continue
    o=rem_c[a2];rem_c[a2]=o-1
    if o==2:
     q1.append(a2)
     for c2,_ in r_e[alive_idx[a2]]:
      if c2<U_sparse and not col_done[c2]:inv2[c2]-=3
    elif o==3:
     for c2,_ in r_e[alive_idx[a2]]:
      if c2<U_sparse and not col_done[c2]:inv2[c2]+=3;heapq.heappush(fheap,(-(cdeg[c2]+inv2[c2]),c2))
  def _pl_l():
   qh=0
   while qh<len(q1):
    a=q1[qh];qh+=1
    if dc[a]>=0 or rem_c[a]!=1:continue
    uc=-1;uv=None
    for c,vv in r_e[alive_idx[a]]:
     if c<U_sparse and not col_done[c]:uc=c;uv=vv;break
    if uc<0 or uv not in _U12S:continue
    dc[a]=uc;col_done[uc]=True;peel_a.append(a);_dec_l(uc)
   q1.clear()
  _pl_l()
  while fheap:
   k0,c=heapq.heappop(fheap)
   if col_done[c]or cdeg[c]<=0:continue
   sc=cdeg[c]+inv2[c]
   if-sc>k0:heapq.heappush(fheap,(-sc,c));continue
   col_done[c]=True;_dec_l(c);_pl_l()
  nrec=len(peel_a);d=[0]*U;b=0
  for a in peel_a:
   c=dc[a];ri=alive_idx[a];mx=0
   for x,_ in r_e[ri]:
    if x!=c and d[x]>mx:mx=d[x]
   d[c]=mx+1
   if mx+1>b:b=mx+1
  et=eo=ec=es4=it=io=ic=is4=tp=tg=0.0;srng=_Xo256SS((sseed^0xABCDEF1234567890)&_M64);m28f=(w_mid_28/w_mid)if w_mid>0.0 else 0.0
  for a,ri in enumerate(alive_idx):
   pc=dc[a];nb4=nb3=nb2=0;rp=0.0
   for c,val in r_e[ri]:
    t6=_vi(val)[3];lp=col_log2p[c];ip=(c==pc)
    for tv in t6:
     if not tv:continue
     v=-tv if tv<0 else tv;et+=1.0
     if v==1:eo+=1.0
     elif v<=4:es4+=1.0
     tc=(U5*v)if v<=4 else G1;ec+=tc
     if not ip:
      rp+=tc
      if v<=4 and lp<=28.0:
       if lp<=14.0:nb4+=v
       elif lp<=18.25:nb3+=v
       else:nb2+=v
   nuc=sum(x[1]for x in r_mid[ri]);uc=max(0.0,r_wmid_c[ri]-nuc);io+=uc;it+=uc;ic+=uc*U5;rp+=uc*U5
   if m28f>0.0 and uc>0.0:nb2+=srng.poisson(uc*m28f)
   for mk,xc in r_mid[ri]:
    t6=_vi(mk)[3];npm=0;vc=0.0
    for tv in t6:
     if not tv:continue
     v=-tv if tv<0 else tv;npm+=1;vc+=(U5*v)if v<=4 else G1
     if 1<v<=4:is4+=xc
     if v<=4 and m28f>0.0:nb2+=v*srng.poisson(xc*m28f)
    it+=xc*npm;ic+=xc*vc;rp+=xc*vc
   g4,r4=divmod(nb4,4);g3,r3=divmod(nb3+r4,3);g2=(nb2+r3)//2;tp+=rp;tg+=rp-(3*g4+2*g3+g2)*U5
  tt=et+it;to=eo+io;g=ec+ic;f=max((r_rw[i]for i in alive_idx),default=0.0);assert tt<=e+1e-6;h=N_sw+n_merge_pivs;j=(e+merge_piv_w_sum)/max(h,1);l=(merge_piv_w_sum/n_merge_pivs)if n_merge_pivs>0 else 0.0;return dict(W_target=W_tgt,N_sw=N_sw,N_l=N_sw-nrec,depth=b,avg_w=tt/max(N_sw,1),max_row_w=f,merge_stack_mean_w=j,merge_piv_mean_w=l,unit_frac=(to/tt)if tt>0 else 1.0,exp_unit=(eo/et)if et>0 else 1.0,small4_nu_frac=((es4+is4)/max(tt-to,1e-9)),k5=(g/tt)if tt>0 else U5,tab_ratio=(tg/tp)if tp>0 else 1.0)
 bd=nrows_tot;b1=sum(r_rw);b8=[];p=heapq.heappush;bt=heapq.heappop;_vi=_vinfo;_U12S=U12_SET;bR=U12_INV;a0=z12_mul;bD=z12_sub
 for c in range(U):
  if 0<len(cols[c])<=kmax:p(b8,(col_key(c),c))
 aC=[];ti=0;cU=len(targets);b6=1
 while b8 and ti<cU:
  ik,c=bt(b8);cl=cols[c];wgt=len(cl)
  if wgt==0 or wgt>kmax:continue
  ck=col_key(c)
  if ck>ik+1e-9:p(b8,(ck,c));continue
  if wgt==1:
   if not cl[0][1]:continue
   ri=cl[0][0]
   if any(len(cols[cc])<2 for cc,_ in r_e[ri]if cc!=c):continue
   n_merge_pivs+=1;merge_piv_w_sum+=r_rw[ri];r_alive[ri]=False;bd-=1;b1-=r_rw[ri]
   for cc,_ in r_e[ri]:
    col_del(cc,ri)
    if 0<len(cols[cc])<=kmax:p(b8,(col_key(cc),cc))
   r_e[ri]=[];dd=b1/max(bd,1)
   while ti<cU and dd>=targets[ti]:assert max((r_rw[j]for j in range(nrows_tot)if r_alive[j]),default=0.0)<=w_max;aC.append(eval_snap(targets[ti],b6,seed+targets[ti]));ti+=1
   continue
  bZ=-1;db=1e18
  for ri,iu in cl:
   if iu and(r_rw[ri]<db or(r_rw[ri]==db and ri<bZ)):db=r_rw[ri];bZ=ri
  if bZ<0:continue
  eh=r_e[bZ];bm=bR[rfind(eh,c)];do=len(eh);dp=aJ[bZ];ok=True;ej={cb:1 for cb,_ in eh if cb!=c};cW=_U12_MP;dL=_U12_NMP
  for ri,_ in cl:
   if ri==bZ:continue
   b9=r_e[ri];cn=rfind(b9,c);cL=cW.get(cn);m=cL[bm]if cL is not None else a0(cn,bm);dh=_vi(m)
   if aJ[ri]+dh[1]*dp>cmax or r_rw[ri]+dh[0]*r_rw[bZ]>w_max:ok=False;break
   a=0;cD=len(b9);fm=cW.get(m);cE=fm.get if fm is not None else None
   for cb,pv in eh:
    while a<cD and b9[a][0]<cb:a+=1
    bp=(a<cD and b9[a][0]==cb)
    if not bp:
     if cE is not None and pv in _U12S:
      if cb!=c:ej[cb]=ej.get(cb,0)-1
      continue
     mv=a0(m,pv)
     if _vi(mv)[2]>cmax:ok=False;break
     if cb!=c:ej[cb]=ej.get(cb,0)-1
    else:
     ov=b9[a][1];mv=cE(pv)if cE is not None else None
     if mv is None:mv=a0(m,pv)
     nv=(ov[0]-mv[0],ov[1]-mv[1],ov[2]-mv[2],ov[3]-mv[3])
     if nv[0]>cmax or nv[0]<-cmax or nv[1]>cmax or nv[1]<-cmax or nv[2]>cmax or nv[2]<-cmax or nv[3]>cmax or nv[3]<-cmax:ok=False;break
     if cb!=c and not(nv[0]or nv[1]or nv[2]or nv[3]):ej[cb]=ej.get(cb,0)+1
   if not ok:break
  if ok and any(len(cols[cb])<=d0 for cb,d0 in ej.items()if d0>0):ok=False
  if not ok:continue
  n_merge_pivs+=1;merge_piv_w_sum+=r_rw[bZ];bQ=[x[0]for x in cl]
  for ri in bQ:
   if ri==bZ:continue
   b9=r_e[ri];d6=r_rw[ri];cn=rfind(b9,c);cL=cW.get(cn);m=cL[bm]if cL is not None else a0(cn,bm);c1,d9,_,_=_vi(m);aJ[ri]+=d9*dp;b6=max(b6,aJ[ri]);mid_combine(ri,bZ,m);dm=ad[bZ]if c1==1 else c1*ad[bZ];ad[ri]+=dm;r_wmid_c[ri]+=r_wmid_c[bZ];b1+=dm;oe=[];a=b=0;cD=len(b9);cJ=0;fm=cW.get(m);cE=fm.get if fm is not None else None;c3=dL[m].get if fm is not None else None
   while a<cD or b<do:
    if b==do or(a<cD and b9[a][0]<eh[b][0]):dy=b9[a];oe.append(dy);cJ+=_vi(dy[1])[0];a+=1
    elif a==cD or eh[b][0]<b9[a][0]:
     cc,pv=eh[b]
     if c3 is not None:
      nv=c3(pv)
      if nv is not None:oe.append((cc,nv));cols[cc].append([ri,True]);b1+=1;cJ+=1;b+=1;continue
     mv=a0(m,pv);nv=(-mv[0],-mv[1],-mv[2],-mv[3]);vi=_vi(nv);oe.append((cc,nv));cols[cc].append([ri,nv in _U12S]);b1+=vi[0];cJ+=vi[0];b6=max(b6,vi[2]);b+=1
    else:
     cc,ov=b9[a];_,pv=eh[b];mv=cE(pv)if cE is not None else None
     if mv is None:mv=a0(m,pv)
     nv=(ov[0]-mv[0],ov[1]-mv[1],ov[2]-mv[2],ov[3]-mv[3]);no=_vi(ov)[0]
     if not(nv[0]or nv[1]or nv[2]or nv[3]):
      b1-=no;col_del(cc,ri)
      if 0<len(cols[cc])<=kmax:p(b8,(col_key(cc),cc))
     else:vi=_vi(nv);b1+=vi[0]-no;cJ+=vi[0];oe.append((cc,nv));col_upd(cc,ri,nv in _U12S);b6=max(b6,vi[2])
     a+=1;b+=1
   r_e[ri]=oe;dq=ad[ri]+cJ;r_rw[ri]=dq
   if dq<d6:
    for cc,_ in oe:
     if len(cols[cc])<=kmax:p(b8,(col_key(cc),cc))
  r_alive[bZ]=False;bd-=1;b1-=r_rw[bZ]
  for cc,_ in eh:
   if cc==c:continue
   col_del(cc,bZ)
   if 0<len(cols[cc])<=kmax:p(b8,(col_key(cc),cc))
  cols[c].clear();r_e[bZ]=[];dd=b1/max(bd,1)
  while ti<cU and dd>=targets[ti]:assert max((r_rw[j]for j in range(nrows_tot)if r_alive[j]),default=0.0)<=w_max;aC.append(eval_snap(targets[ti],b6,seed+targets[ti]));ti+=1
 while ti<cU:assert max((r_rw[j]for j in range(nrows_tot)if r_alive[j]),default=0.0)<=w_max;aC.append(eval_snap(targets[ti],b6,seed+targets[ti]));ti+=1
 bW=aC[0];dn=aC[1]if len(aC)>1 else bW;bn=bW["max_row_w"];assert bn<=w_max;aX=sum(1 for cl0 in cols if cl0);O=g-(aX+n_repurge_pivs+n_merge_pivs);return dict(log2U=log2U,seed=seed,U=Up,U_tot=U,h_omit=Z,w_mid=round(w_mid,4),N_sw=bW["N_sw"]+Z,N_l=bW["N_l"]+Z,N_sw_250=dn["N_sw"]+Z,depth=bW["depth"],avg_w=round(bW["avg_w"],4),max_row_w=round(bn,2),w_max_guard=w_max,merge_stack_mean_w=round(bW["merge_stack_mean_w"],4),merge_piv_mean_w=round(bW["merge_piv_mean_w"],4),unit_frac=round(bW["unit_frac"],6),exp_unit=round(bW["exp_unit"],6),small4_nu_frac=round(bW["small4_nu_frac"],6),k5=round(bW["k5"],6),tab_ratio=round(bW["tab_ratio"],6),max_row_bf=round(B,2),max_row_bg=round(A,2),Rp_raw=d,n_surv=P,stageb_row_keep_frac=round(h,6),ret_f_realized=round(M,6),ret_g_realized=round(L,6),ret_f_siev_realized=round(n,6),ret_g_siev_realized=round(l,6),cond_nf_mean=round(ag,3),cond_ng_mean=round(af,3),n_2c_rows=ae,n_2c_cols=g,texc=aS,final_surplus=aB,gate_mode=gate_mode,post_peel_cols_lost=T,post_merge_cols_lost=O)
def verify_h3_ladder_and_fit(la,log2_Up,run_u12=False,op=None,nf_cond=None,ng_cond=None,coll=None,ret_f_s1=None,ret_g_s1=None,run_u16=True):
 q=la["ladder"];assert[x["log2U"]for x in q]==list(range(20,30))
 for i in range(1,len(q)):a,b=q[i-1],q[i];assert b["nl"]<a["nl"]and b["sw"]<a["sw"]
 assert all(1.0-(x["exp_unit"]-2.0*x["se_eu"])<=la["nonunit_ub"]for x in q if x["log2U"]>=22);assert all(x["tab_ratio"]<=0.85 for x in q);k=q[-1];assert all(x["post_peel_cols_lost_max"]==0 and x["post_merge_cols_lost_max"]==0 for x in q);assert all(x["max_row_w"]<=4096.0 for x in q);assert all(x["avg_w"]<201.0 for x in q if x["log2U"]>=21)and all(x["avg_w"]<203.0 for x in q if x["log2U"]>=20);assert all(x.get("merge_stack_mean_w_max",0.0)<=201.0 for x in q);assert all(abs(x.get("sbf",0.0)-420.0)<1e-9 and abs(x.get("sbg",0.0)-470.0)<1e-9 and abs(x.get("pf_s",0.0)-60.3)<1e-9 and abs(x.get("pg_s",0.0)-61.1)<1e-9 and abs(x.get("sl_g_tgt",0.0)-496.0)<1e-9 and int(x.get("delta_jw",0))==42 and abs(x.get("q_step",0.0)-4.0)<1e-9 and abs(x.get("k_cap",0.0)-2.20)<1e-9 and int(x.get("p_min_f",0))==29 and int(x.get("p_min_g",0))==27 and abs(x.get("ret_f",0.0)-1.0)<1e-9 and abs(x.get("ret_g",0.0)-1.0)<1e-9 and int(x.get("texc",0))==6 and abs(x.get("t_mid_lo",0.0)-0.70)<1e-9 and int(x.get("M_mid",0))>0 and int(x.get("h_omit",0))>0 and int(x.get("final_surplus_min",0))==6 and int(x.get("final_surplus_max",0))==6 and x.get("n_2c_surplus_min",0)>6 and x.get("stageb_mode")=="coupled_2d_np_row_rejection" and 0.50<x.get("stageb_row_keep_frac",0.0)<0.75 for x in q);assert all(x.get("max_row_bf_max",0.0)<=420.0+1e-9 and x.get("max_row_bg_max",0.0)<=470.0+1e-9 for x in q)
 if coll is not None:A=coll["det"];assert int(coll.get("p_min_f",29))==29 and int(coll.get("p_min_g",27))==27;assert all(abs(x["sbf"]-float(A["sbf"]))<1e-9 and abs(x["sbg"]-float(A["sbg"]))<1e-9 and abs(x["pf_s"]-float(coll["p_f"]))<1e-9 and abs(x["pg_s"]-float(coll["p_g"]))<1e-9 and abs(x["q_step"]-float(A["b1_q_g"]))<1e-9 and abs(x["q_step"]-float(A["b1_q_f"]))<1e-9 for x in q);z=float(ret_f_s1)if ret_f_s1 is not None else float(A["ret_f_ref"]);y=float(ret_g_s1)if ret_g_s1 is not None else float(A["ret_g_ref"]);assert all(x["ret_f_realized"]>=z and x["ret_g_realized"]>=y for x in q if x["log2U"]>=23)and all(x["ret_f_realized"]>=z-0.002 and x["ret_g_realized"]>=y for x in q)
 if op is not None:assert all(abs(x["excess"]-float(op["exc"]))<1e-9 and abs(x.get("lf_sim",0.0)-float(op["lf"]))<1e-9 and abs(x.get("lg_sim",0.0)-float(op["lg"]))<1e-9 for x in q)
 B=la.get("trim_pairs",[]);assert len(B)>=4 and all(p["lla_texc"]==6 and p["base_texc"]>6 and p["lla_nl"]<p["base_nl"]and p["lla_sw"]<p["base_sw"]and p["base_lost_max"]==0 and p["lla_lost_max"]==0 and len(p.get("seeds",[]))==p["n_seeds"]for p in B)
 if nf_cond is not None and ng_cond is not None:assert all(abs(x["nf_sim"]-nf_cond)<=2.0 and abs(x["ng_sim"]-ng_cond)<=2.0 for x in q)
 assert abs(la["eu_29"]-k["exp_unit"])<1e-9 and abs(la["se_eu_29"]-k["se_eu"])<1e-9;assert la["nl_cap"]>4.20*k["nl"]and la["sw_cap"]>5.20*k["sw"];assert la["nl_cap"]>(k["nl"]+2.0*k["se_l"])*3.80 and la["sw_cap"]>(k["sw"]+2.0*k["se_sw"])*4.60;assert all(la["nl_cap"]>x["nl"]and la["sw_cap"]>x["sw"]for x in q[7:]);assert k["unit_frac"]>=0.930 and k["exp_unit"]>=0.820 and la["tab_ratio_charged"]==1.0;j=la["eu_29"]-2.0*la["se_eu_29"];s=float(la.get("gen_ir",22.0))if la.get("k5_mode")=="hex6" else 116.0;u=float(la.get("unit_ir",7.65));g=j*u+(1.0-j)*s;assert la["k5_charged"]>=g+0.50 and all(la["k5_charged"]>(x["exp_unit"]*u+(1.0-x["exp_unit"])*s)for x in q[2:])
 d=k["h_omit"]/(2.0**29);assert 0.0<d<k["nl"]<la["nl_cap"]and la["nl_cap"]/d>35.0;l=dict(h_omit_29=k["h_omit"],h_omit_floor_29=round(d,10),nl_cap_over_h_omit_floor=round(la["nl_cap"]/d,2),sw_cap_over_h_omit_floor=round(la["sw_cap"]/d,2),nl_above_floor_29=round(k["nl"]-d,10),sw_above_floor_29=round(k["sw"]-d,10),nl_headroom_29_2se=math.floor((la["nl_cap"]/(k["nl"]+2.0*k["se_l"]))*1e4)/1e4,sw_headroom_29_2se=math.floor((la["sw_cap"]/(k["sw"]+2.0*k["se_sw"]))*1e4)/1e4,extrapolation_below_h_omit_floor=False,strictly_monotone_20_to_29=True)
 o=None;t=None;c=None
 if run_u12:
  import gc as _gc
  o=run_filtsim_z12_ladder(15,2,targets=(200,),use_p1_cache=True);assert o["U"]==32768 and o["h_omit"]==1 and o["gate_mode"]=="coupled_2d_np_row_rejection" and o["texc"]==6 and o["final_surplus"]==6 and o["n_2c_rows"]==618 and o["n_2c_cols"]==531 and o["N_sw"]==45 and o["N_l"]==25 and o["avg_w"]<=200.0+64.0*4096.0/o["N_sw"]and o["max_row_w"]<=4096 and o["merge_stack_mean_w"]<=201.0 and o["Rp_raw"]==17694 and o["n_surv"]==9505 and abs(o["stageb_row_keep_frac"]-0.537188)<1e-6 and abs(o["ret_f_realized"]-0.871706)<1e-6 and abs(o["ret_g_realized"]-0.764888)<1e-6 and o["max_row_bf"]<=420.0+1e-9 and o["max_row_bg"]<=470.0+1e-9 and o["post_peel_cols_lost"]==0 and o["post_merge_cols_lost"]==0 and o["small4_nu_frac"]>0.15;f=run_filtsim_z12_ladder(15,2,sl_g_tgt=492.0,targets=(200,),use_p1_cache=True);h=run_filtsim_z12_ladder(15,2,sbf=460.0,sbg=510.0,targets=(200,),use_p1_cache=True);_FILT_P1_CACHE.clear();_FILT_P2_CACHE.clear();w=run_filtsim_z12_ladder(14,3,targets=(200,),use_p1_cache=True);assert w["U"]==16384 and w["h_omit"]==1 and w["post_peel_cols_lost"]==0 and w["post_merge_cols_lost"]==0 and w["final_surplus"]==6;e=run_filtsim_z12_ladder(14,3,sl_g_tgt=456.0,delta_jw=-744,targets=(200,),use_p1_cache=True);_FILT_P1_CACHE.clear();_FILT_P2_CACHE.clear()
  for m in(f,h,e):assert m["post_peel_cols_lost"]==0 and m["post_merge_cols_lost"]==0 and m["final_surplus"]==6
  assert f["stageb_row_keep_frac"]<=o["stageb_row_keep_frac"]and f["N_l"]<=o["N_l"]+2 and f["N_sw"]<=o["N_sw"]+2 and e["N_l"]<=w["N_l"]and e["N_sw"]<=w["N_sw"];t={nm:dict(U=r["U"],ref_U=ref["U"],ref_N_l=ref["N_l"],ref_N_sw=ref["N_sw"],keep=r["stageb_row_keep_frac"],ret_f=r["ret_f_realized"],ret_g=r["ret_g_realized"],N_l=r["N_l"],N_sw=r["N_sw"],nl_ratio=round(r["N_l"]/ref["N_l"],4),sw_ratio=round(r["N_sw"]/ref["N_sw"],4),exp_unit=r["exp_unit"])for nm,r,ref in(("bgmax_plus4b",f,o),("hi_ret_460_510",h,o),("stage1_literal_gate",e,w))};assert all(v["U"]==v["ref_U"]for v in t.values())
  if run_u16:
   c=run_filtsim_z12_ladder(16,1,targets=(200,));_VCACHE.clear()
   for n in U12:_vinfo(n)
   _gc.collect();assert c["U"]==65536 and c["U_tot"]>65536 and c["h_omit"]==1 and c["texc"]==6 and c["final_surplus"]==6 and c["n_2c_rows"]>c["n_2c_cols"]>350 and c["N_sw"]>0 and c["N_l"]>0 and 0.65<=c["exp_unit"]<=0.90 and 0.75<=c["unit_frac"]<=0.95 and c["post_peel_cols_lost"]==0 and c["post_merge_cols_lost"]==0
  else:_VCACHE.clear()
 return dict(scales="20..29",n_seeds_29=k["n_seeds"],stage_b_capped=True,stage_b_mode="coupled_2d_np_row_rejection",texc=6,t_mid_lo=0.70,k_cap=2.20,sbf=420.0,sbg=470.0,pf_s=60.3,pg_s=61.1,sl_g_tgt=496.0,delta_jw=42,stage1_sl_g_tgt=456.0,stage1_delta_jw=-744,ret_f_dominates_s1=True,ret_g_dominates_s1=True,stageb_row_keep_frac_29=k["stageb_row_keep_frac"],ret_f_realized_29=k["ret_f_realized"],ret_g_realized_29=k["ret_g_realized"],all_active_monotonic=True,max_row_w_all_le_4096=True,avg_w_ge21_lt_201=True,merge_stack_mean_w_max=round(max(x.get("merge_stack_mean_w_max",0.0)for x in q),4),nl_29=k["nl"],se_l_29=k["se_l"],sw_29=k["sw"],se_sw_29=k["se_sw"],eu_29=k["exp_unit"],se_eu_29=k["se_eu"],nl_headroom_29=round(la["nl_cap"]/k["nl"],4),sw_headroom_29=round(la["sw_cap"]/k["sw"],4),trim_pairs=B,tab_ratio_charged=1.0,unit_ir=u,gen_ir=s,k5_live=math.ceil(g*1e4)/1e4,k5_live_exact=g,k5_charged=la["k5_charged"],ladder_scaling=l,live_u15_seed1=o,live_u16_midprime_seed1=c,h3_sensitivity_bridge_u15=t)
if __name__=="__main__":main()
