"""filtsim_z12.py: Pure-Python-stdlib Z[zeta_12] filtering & product-form simulator for BLS12-381 CM-STNFS...""";import bisect;import collections;import heapq;import json;import math;import random;import sys;from pathlib import Path;HERE=Path(__file__).resolve().parent;ROOT=HERE/"files" if(HERE/"files").is_dir()else HERE
for _p in(str(ROOT),str(HERE)):
 if _p not in sys.path:sys.path.insert(0,_p)
from cm_models import LN2,primes_upto,rho_exact;Q_HX=1000033;CHI_HX=385966;U12=((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(-1,0,1,0),(0,-1,0,1),(-1,0,0,0),(0,-1,0,0),(0,0,-1,0),(0,0,0,-1),(1,0,-1,0),(0,1,0,-1),);U12_SET=set(U12);U12_INV={U12[k]:U12[(-k)%12]for k in range(12)}
def z12_mul(a,b):a0,a1,a2,a3=a;b0,b1,b2,b3=b;c0=a0*b0;c1=a0*b1+a1*b0;c2=a0*b2+a1*b1+a2*b0;c3=a0*b3+a1*b2+a2*b1+a3*b0;c4=a1*b3+a2*b2+a3*b1;c5=a2*b3+a3*b2;c6=a3*b3;return(c0-c4-c6,c1-c5,c2+c4,c3+c5)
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
 rng=random.Random(seed);I=1<<log2U;uf,ug=nf/lf,ng/lg;LiBf=(2.0**lf)/(lf*LN2);LiBg=(2.0**lg)/(lg*LN2);am=LiBf+LiBg;Up_f=int(round(I*LiBf/am));Up_g=I-Up_f;n_rels=int(round(excess*I));Q=0.80;ax=min(Q*min(lf,lg),max(8.0,math.log2(max(16.0,n_rels/25.0))+math.log2(6.0)));aN=primes_upto(int(math.floor(2.0**ax)));aj=aN[::12];Z=2*len(aj);rf0,rg0=rho_exact(uf),rho_exact(ug);az=lambda t:rho_exact(uf-t)/rf0 if rf0>0 else 0.0;ay=lambda t:rho_exact(ug-t)/rg0 if rg0>0 else 0.0;nt=1000;ts,aR,aQ=_get_cdf_nb(lf,lg,Q);C=[];L=[]
 for p in aj:C.append(n_rels*min(0.99,12.0*az(math.log2(p)/lf)/p));L.append((0,math.log2(p),0.0));C.append(n_rels*min(0.99,12.0*ay(math.log2(p)/lg)/p));L.append((1,math.log2(p),0.0))
 aE=(1.0-Q)/nt;_bl=bisect.bisect_left;_rnd=rng.random;_NB=4096
 for sd_i,n_s,(cm_s,l_lo,aU,l_eq),L_s,kp_s,p_s in((0,Up_f,aR,lf,az,pf_s),(1,Up_g,aQ,lg,ay,pg_s)):
  for _ in range(n_s):
   rv=_rnd();bi=int(rv*_NB)
   if bi>=_NB:bi=_NB-1
   idx=l_eq[bi]
   if idx<0:idx=_bl(cm_s,rv,l_lo[bi],aU[bi])
   if idx>=nt:idx=nt-1
   t=ts[idx]+(_rnd()-0.5)*aE;lb=L_s*t;lam=excess*am*kp_s(t)/(2.0**lb);C.append(float(n_rels)if lam>n_rels else lam);L.append((sd_i,lb,lb if lb>p_s else 0.0))
 n_small=Z;n_cols=len(C);ag=0.0
 for aL,aK in((lf,az),(lg,ay)):
  a0,b0=ax/aL,Q
  if b0>a0:
   for i in range(64):t0=a0+(b0-a0)*i/64.0;t1=a0+(b0-a0)*(i+1)/64.0;ag+=aK(0.5*(t0+t1))*math.log(t1/t0)
 rows=[dict()for _ in range(n_rels)];row_wmid=[ag*w_mid_scale]*n_rels;row_sm=[[rng.randrange(1,Q_HX)for _ in range(s_sm)]for _ in range(n_rels)];G=0.58;ak=1.0/q_step
 while True:
  q=max(n_rels,int(math.ceil(n_rels/G)));aM=q/n_rels;av=[0.0]*q;au=[0.0]*q;at=[0.0]*q;ar=[0.0]*q;ai=[0]*q;ah=[0]*q;aq=[]
  _exp=math.exp;_sq0=math.sqrt;_gs0=rng.gauss;_smp0=rng.sample;_rb0=rng._randbelow;_rq0=range(q);_fl0=math.floor;_g90=0.90*q
  for c in range(n_small,n_cols):
   lm=C[c]*aM
   if lm>_g90:lm=_g90
   if lm<=0.0:continue
   if lm<25.0:
    Lm=_exp(-lm);pm=_rnd()
    if pm<=Lm:continue
    k=1
    while True:
     pm*=_rnd()
     if pm<=Lm:break
     k+=1
   else:
    k=round(_gs0(lm,_sq0(lm)))
    if k<=0:continue
   if k>q:k=q
   sd,lb_c,lb_u=L[c];aA=(lb_u>0.0);w_q=0 if aA else int(_fl0(lb_c*ak+0.5));rb_a=av if sd==0 else au;rs_a=at if sd==0 else ar;ws_a=ai if sd==0 else ah
   if k==1:
    r_id=_rb0(q)
    if aA:rb_a[r_id]+=lb_c
    else:rs_a[r_id]+=lb_c;ws_a[r_id]+=w_q
    aq.append((r_id,c))
   else:
    for r_id in _smp0(_rq0,k):
     if aA:rb_a[r_id]+=lb_c
     else:rs_a[r_id]+=lb_c;ws_a[r_id]+=w_q
     aq.append((r_id,c))
  surv=[];_gs=rng.gauss;_fl=math.floor;_sq=math.sqrt;al=1.0/504.0;_sa=surv.append
  for r_id in range(q):
   bf_r=av[r_id];bg_r=au[r_id]
   if bf_r>sbf or bg_r>sbg:continue
   z1=_gs(0.0,1.0);z2=_gs(0.0,1.0);z3=_gs(0.0,1.0);z4=_gs(0.0,1.0);z5=_gs(0.0,1.0);z6=_gs(0.0,1.0);ng_r=ng+12.34*z1;nf_r=nf+16.64*(-0.237*z1+0.97150965*z2);tgu=int(_fl((ng_r-sl_g_tgt)*ak+0.5))
   if tgu<30:tgu=30
   elif tgu>115:tgu=115
   rf_m=nf_r-bf_r-at[r_id];rf_m=0.0 if rf_m<0.0 else rf_m;rg_m=ng_r-bg_r-ar[r_id];rg_m=0.0 if rg_m<0.0 else rg_m;srf=_sq(rf_m);srg=_sq(rg_m);ab=(-1.2768+4.7144*srf-0.000751*rf_m)+(4.4677+2.3744*srf-0.024565*rf_m)*z3;ab=0.0 if ab<0.0 else(rf_m if ab>rf_m else ab);aa=(-1.2768+4.7144*srg-0.000751*rg_m)+(4.4677+2.3744*srg-0.024565*rg_m)*z4;aa=0.0 if aa<0.0 else(rg_m if aa>rg_m else aa);sv_f=rf_m-ab;sv_g=rg_m-aa;aS=ai[r_id]+int(_fl(sv_f*ak+_sq(sv_f*al)*z5+0.5));aF=ah[r_id]+int(_fl(sv_g*ak+_sq(sv_g*al)*z6+0.5))
   if aF>=tgu and(aS+aF)>=(tgu+delta_jw):
    _sa(r_id)
    if len(surv)==n_rels:break
  if len(surv)>=n_rels:
   N=[-1]*q
   for aW,r_id in enumerate(surv[:n_rels]):N[r_id]=aW
   for aT,c in aq:
    sr=N[aT]
    if sr<0:continue
    u=U12[rng.randrange(12)];prev=rows[sr].get(c)
    if prev is None:rows[sr][c]=u
    else:
     nv=z12_add(prev,u)
     if z12_is_zero(nv):del rows[sr][c]
     else:rows[sr][c]=nv
   break
  G*=0.5;assert G>1e-4
 for c in range(n_small):
  k=_poisson(rng,C[c])
  if k==0:continue
  if k>n_rels:k=n_rels
  for r_id in rng.sample(range(n_rels),k):
   u=U12[rng.randrange(12)];prev=rows[r_id].get(c)
   if prev is None:rows[r_id][c]=u
   else:
    nv=z12_add(prev,u)
    if z12_is_zero(nv):del rows[r_id][c]
    else:rows[r_id][c]=nv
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
 w_all=None
 if planted_kernel is not None:
  c_true,j_piv,aJ=planted_kernel;gw=random.Random(aJ);w_all={c:gw.randrange(1,Q_HX)for c in sorted(m)}
  for c in sorted(E-m):w_all[c]=gw.randrange(1,Q_HX)
  aB=pow(c_true[j_piv],-1,Q_HX)
  for r_id in range(n_rels):
   if alive_r[r_id]:acc=sum(z12_eval_mod(vv,CHI_HX,Q_HX)*w_all[cc]for cc,vv in rows[r_id].items());acc+=sum(row_sm[r_id][s]*c_true[s]for s in range(s_sm)if s!=j_piv);row_sm[r_id][j_piv]=(-aB*(acc%Q_HX))%Q_HX
  for _,r_id in purge_stack_raw:acc=sum(z12_eval_mod(vv,CHI_HX,Q_HX)*w_all[cc]for cc,vv in rows[r_id].items());acc+=sum(row_sm[r_id][s]*c_true[s]for s in range(s_sm)if s!=j_piv);row_sm[r_id][j_piv]=(-aB*(acc%Q_HX))%Q_HX
 O=[(c,list(rows[r_id].items()),list(row_sm[r_id]))for c,r_id in purge_stack_raw];ac=[(list(rows[i].items()),list(row_sm[i]))for i in range(n_rels)if alive_r[i]];K=len(m);pexc=max(6,int(round(0.0001*I)));repurge_stack=[];active_cols=set(m);y=sum(alive_r)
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
 while y-len(active_cols)>pexc:
  par=list(range(n_rels))
  def _find(x):
   while par[x]!=x:par[x]=par[par[x]];x=par[x]
   return x
  for c in active_cols:
   cr=col_rows[c]
   if len(cr)==2:
    r1,r2=cr;a,b=_find(r1),_find(r2)
    if a!=b:par[a]=b
  af={}
  for i in range(n_rels):
   if alive_r[i]:rt=_find(i);af[rt]=af.get(rt,0)+len(rows[i])+row_wmid[i]
  aI=sorted(af.items(),key=lambda kv:-kv[1]);need=y-len(active_cols)-pexc;kill={rt for rt,_ in aI[:max(1,min(need//2+1,max(1,len(aI)//100)))]};A=False
  for i in range(n_rels):
   if alive_r[i]and _find(i)in kill:
    ok_d,y=try_drop_row(i,y)
    if ok_d:
     A=True
     if y-len(active_cols)<=pexc:break
  if not A:
   safe=sorted([(len(rows[i])+row_wmid[i],i)for i in range(n_rels)if alive_r[i]and all(len(col_rows[cc])>=2 for cc in rows[i])],reverse=True)
   if not safe:break
   for _,i in safe[:max(1,need)]:
    ok_d,y=try_drop_row(i,y)
    if ok_d:
     A=True
     if y-len(active_cols)<=pexc:break
   if not A:break
 w=len(m-(active_cols|{c for c,_,_ in repurge_stack}));W=y-len(active_cols);assert w==0;f=0
 if planted_kernel is not None:
  c_true,_,_=planted_kernel;v_rp={c:w_all[c]for c in active_cols}
  for c1,ents,sm_v in reversed(repurge_stack):
   R=0;acc=sum(sm_v[s]*c_true[s]for s in range(s_sm))
   for cc,vv in ents:
    vq=z12_eval_mod(vv,CHI_HX,Q_HX)
    if cc==c1:R=vq
    else:acc+=vq*v_rp[cc]
   vc=(-pow(R,-1,Q_HX)*(acc%Q_HX))%Q_HX;v_rp[c1]=vc
   if vc!=w_all[c1]:f+=1
  assert f==0
 merge_stack=[];B=sum(alive_r);_vi=_vinfo;aY=U12_SET;aZ=U12_INV;_zm=z12_mul;_zs=z12_sub;row_ew=[sum(_vi(vv)[0]for vv in rows[i].values())if alive_r[i]else 0 for i in range(n_rels)];Y=sum(row_ew[i]+row_wmid[i]for i in range(n_rels)if alive_r[i]);pq=[]
 for c in range(n_small,n_cols):
  deg=len(col_rows[c])
  if 2<=deg<=24:heapq.heappush(pq,(deg,c))
 assert all((len(rows[i])+row_wmid[i])<=w_max for i in range(n_rels)if alive_r[i])
 while pq and B>24 and(Y/B)<W_target:
  deg0,c=heapq.heappop(pq);deg=len(col_rows[c])
  if deg<2 or deg!=deg0 or deg>24:continue
  piv=None;aG=1e18
  for r_id in col_rows[c]:
   if rows[r_id][c]in aY:
    rw=len(rows[r_id])+row_wmid[r_id]
    if rw<aG:piv=r_id;aG=rw
  if piv is None:continue
  F=rows[piv];X=row_wmid[piv];aw=row_sm[piv];aV=aZ[F[c]];aO=[r_id for r_id in col_rows[c]if r_id!=piv];ok=True;S=[]
  for r_id in aO:
   fac=_zm(rows[r_id][c],aV);mnpt=_vi(fac)[0];nr=dict(rows[r_id]);P=row_ew[r_id]
   for cc,vv in F.items():
    ov=nr.get(cc)
    if ov is None:
     mv=_zm(fac,vv);nv=(-mv[0],-mv[1],-mv[2],-mv[3])
     if nv[0]>255 or nv[0]<-255 or nv[1]>255 or nv[1]<-255 or nv[2]>255 or nv[2]<-255 or nv[3]>255 or nv[3]<-255:ok=False;break
     nr[cc]=nv;P+=_vi(nv)[0]
    else:
     nv=_zs(ov,_zm(fac,vv));P-=_vi(ov)[0]
     if nv==(0,0,0,0):del nr[cc]
     else:
      if nv[0]>255 or nv[0]<-255 or nv[1]>255 or nv[1]<-255 or nv[2]>255 or nv[2]<-255 or nv[3]>255 or nv[3]<-255:ok=False;break
      nr[cc]=nv;P+=_vi(nv)[0]
   V=X if mnpt==1 else mnpt*X
   if not ok or(P+row_wmid[r_id]+V)>w_max:ok=False;break
   S.append((r_id,nr,fac,V,P))
  if not ok:continue
  _dc={}
  for cc in F:
   if cc!=c:_dc[cc]=_dc.get(cc,0)+1
  for r_id,nr,_,_,_ in S:
   for cc in rows[r_id]:
    if cc!=c and cc not in nr:_dc[cc]=_dc.get(cc,0)+1
   for cc in nr:
    if cc not in rows[r_id]:_dc[cc]=_dc.get(cc,0)-1
  if any(len(col_rows[cc])<=d0 for cc,d0 in _dc.items()if d0>0):continue
  merge_stack.append((c,list(F.items()),list(aw),X));alive_r[piv]=False;B-=1;Y-=(row_ew[piv]+X)
  for cc in list(F.keys()):col_rows[cc].discard(piv)
  J=set()
  for r_id,nr,fac,V,P in S:
   aH=rows[r_id];Y+=(P-row_ew[r_id])+V;row_ew[r_id]=P;row_wmid[r_id]+=V;aX=z12_eval_mod(fac);rsm=row_sm[r_id]
   for j in range(s_sm):rsm[j]=(rsm[j]-aX*aw[j])%Q_HX
   for cc in aH:
    if cc not in nr:col_rows[cc].discard(r_id);J.add(cc)
   for cc in nr:
    if cc not in aH:col_rows[cc].add(r_id);J.add(cc)
   rows[r_id]=nr
   if not nr:alive_r[r_id]=False;B-=1;Y-=row_wmid[r_id]
  q_ms=[cc for cc in(J|set(F.keys()))if len(col_rows[cc])==1]
  while q_ms:
   c1=q_ms.pop()
   if len(col_rows[c1])!=1:continue
   rc=next(iter(col_rows[c1]))
   if not alive_r[rc]or any(len(col_rows[cc])<2 for cc in rows[rc]if cc!=c1):continue
   if z12_eval_mod(rows[rc][c1],CHI_HX,Q_HX)==0:continue
   merge_stack.append((c1,list(rows[rc].items()),list(row_sm[rc]),row_wmid[rc]));alive_r[rc]=False;B-=1;Y-=(row_ew[rc]+row_wmid[rc])
   for cc in list(rows[rc].keys()):
    col_rows[cc].discard(rc);J.add(cc)
    if cc!=c1 and len(col_rows[cc])==1:q_ms.append(cc)
  for cc in J:
   if cc>=n_small:
    d=len(col_rows[cc])
    if 2<=d<=24:heapq.heappush(pq,(d,cc))
 active_r=[i for i in range(n_rels)if alive_r[i]];assert all((sum(_vinfo(vv)[0]for vv in rows[i].values())+row_wmid[i])<=w_max for i in active_r);N_sw=len(active_r);_c2r={c:[]for c in range(n_small,n_cols)};_rem={}
 for r in active_r:
  k=0
  for cc in rows[r]:
   if cc>=n_small:_c2r[cc].append(r);k+=1
  _rem[r]=k
 _cd={c:len(v)for c,v in _c2r.items()};_rd=set();_dn=set();_i2={c:0 for c in _cd};_q1=[]
 for r in active_r:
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
 M=[r_id for r_id in active_r if r_id not in rec_piv_lbl];aC=sum(_vinfo(v)[0]for r_id in active_r for v in rows[r_id].values());ap=sum(1 for r_id in active_r for v in rows[r_id].values()for tv in _vinfo(v)[3]if abs(tv)==1);U=ap/max(aC,1);aD=U*7.65+(1.0-U)*22.0;aP=sum(sum(_vinfo(vv)[0]for vv in rows[r_id].values())+row_wmid[r_id]for r_id in active_r)/max(N_sw,1);ae=sum(sum(_vinfo(vv)[0]for vv in rows[r_id].values())+row_wmid[r_id]for r_id in active_r);an=sum(sum(_vinfo(vv)[0]for _,vv in ents)+pw for _,ents,_,pw in merge_stack);H=(ae+an)/max(N_sw+len(merge_stack),1);z=sorted({c for r_id in active_r for c in rows[r_id]if c not in D});T=[(list(rows[r_id].items()),list(row_sm[r_id]))for r_id in M];ao=set(z)|set(rec_order)|{c for c,_,_,_ in merge_stack}|{c for c,_,_ in repurge_stack};g=len(m-ao);l=0
 if planted_kernel is not None:
  c_true,_,_=planted_kernel;v_m={c:w_all[c]for c in z}
  for c1,pv,oth,sm_v in n:
   R=z12_eval_mod(pv,CHI_HX,Q_HX);acc=sum(sm_v[s]*c_true[s]for s in range(s_sm))
   for cc,vv in oth:acc+=z12_eval_mod(vv,CHI_HX,Q_HX)*v_m[cc]
   vc=(-pow(R,-1,Q_HX)*(acc%Q_HX))%Q_HX;v_m[c1]=vc
   if vc!=w_all[c1]:l+=1
  for c1,ents,sm_v,_ in reversed(merge_stack):
   R=0;acc=sum(sm_v[s]*c_true[s]for s in range(s_sm))
   for cc,vv in ents:
    vq=z12_eval_mod(vv,CHI_HX,Q_HX)
    if cc==c1:R=vq
    else:acc+=vq*v_m[cc]
   vc=(-pow(R,-1,Q_HX)*(acc%Q_HX))%Q_HX;v_m[c1]=vc
   if vc!=w_all[c1]:l+=1
  assert l==0
 return dict(log2U=log2U,U=I,seed=seed,n_rels=n_rels,n_cols_2core=K,texc=pexc,final_surplus=W,n_merge=len(merge_stack),repurge_stack_len=len(repurge_stack),purge_stack_len=len(O),post_peel_cols_lost=w,post_merge_cols_lost=g,repurge_backsub_errors=f,n_reconstruct_unit=0,cols_unrecovered_tri=g,unrecovered_frac=round(g/max(1,K),6),N_sw=N_sw,N_l=len(M),N_rec=len(n),N_sw_U=round(N_sw/I,6),N_l_U=round(len(M)/I,6),mean_w=round(aP,2),merge_stack_mean_w=round(H,4),exp_unit=round(U,5),k5_meas=round(aD,4),n_live_cols=len(z),live_col_set=z,rec_order=rec_order,recorded_pivots=n,live_rows_full=T,merge_stack=[(c,e,s)for c,e,s,_ in merge_stack],repurge_stack=repurge_stack,purge_stack=O,cols_2core=m,rows_2core=ac,w_all=w_all,)
def main():
 raw=sys.stdin.read().strip();req=json.loads(raw)if raw else{};a=int(req.get("log2U",13));seed=int(req.get("seed",2));wt=int(req.get("W_target",200))
 if not(10<=a<=15):raise ValueError("log2U must be in [10, 15]")
 if not(100<=wt<=300):raise ValueError("W_target must be in [100, 300]")
 res=run_filtsim_z12(log2U=a,seed=seed,W_target=wt)
 for k in("live_col_set","rec_order","recorded_pivots","live_rows_full","merge_stack","repurge_stack","purge_stack","cols_2core","rows_2core","w_all"):res.pop(k,None)
 res["checks_ok"]=(res["N_l"]>0 and res["N_rec"]>0 and res["exp_unit"]>0.50 and res["post_peel_cols_lost"]==0 and res["post_merge_cols_lost"]==0 and res["cols_unrecovered_tri"]==0);print(json.dumps(res,separators=(",",":")))
 if not res["checks_ok"]:raise SystemExit(1)
import base64 as _b64,cmath as _cm,lzma as _lz;_M64=(1<<64)-1;_INV2P53=1.0/9007199254740992.0;_VCACHE={}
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
 t6=(t0,t1,t2,t3,t4,t5);npt=n1=mx=0
 for x in t6:
  if x:
   ax=-x if x<0 else x;npt+=1;n1+=ax
   if ax>mx:mx=ax
 r=(npt,n1,mx,t6);_VCACHE[v]=r;return r
for _u0 in U12:_vinfo(_u0)
def _z12_canon(v):
 best=v
 for u in U12:
  w=z12_mul(v,u)
  if w<best:best=w
 return w if False else best
class _Xo256SS:
 __slots__=("s0","s1","s2","s3")
 def __init__(self,seed):
  x=((seed*0x9E3779B97F4A7C15)+0x123456789ABCDEF0)&_M64;st=[]
  for _ in range(4):x=(x+0x9E3779B97F4A7C15)&_M64;z=((x^(x>>30))*0xBF58476D1CE4E5B9)&_M64;z=((z^(z>>27))*0x94D049BB133111EB)&_M64;st.append((z^(z>>31))&_M64)
  self.s0,self.s1,self.s2,self.s3=st
 def u64(self):s0,s1,s2,s3=self.s0,self.s1,self.s2,self.s3;t5=(s1*5)&_M64;res=((((t5<<7)|(t5>>57))&_M64)*9)&_M64;t=(s1<<17)&_M64;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M64;self.s0,self.s1,self.s2,self.s3=s0,s1,s2,s3;return res
 def dbl(self):return(self.u64()>>11)*_INV2P53
 def gauss2(self):
  u1=self.dbl()
  if u1<1e-15:u1=1e-15
  u2=self.dbl();rad=math.sqrt(-2.0*math.log(u1));ang=6.283185307179586476925286766559*u2;return rad*math.cos(ang),rad*math.sin(ang)
 def poisson(self,lam):
  if lam<=0.0:return 0
  s0,s1,s2,s3=self.s0,self.s1,self.s2,self.s3;_M=_M64;_inv=_INV2P53
  if lam<30.0:
   L=math.exp(-lam);p=1.0;k=0
   while True:
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;p*=(res>>11)*_inv
    if p<=L:self.s0,self.s1,self.s2,self.s3=s0,s1,s2,s3;return k
    k+=1
  t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u1=(res>>11)*_inv
  if u1<1e-15:u1=1e-15
  t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u2=(res>>11)*_inv;self.s0,self.s1,self.s2,self.s3=s0,s1,s2,s3;xv=lam+math.sqrt(lam)*math.sqrt(-2.0*math.log(u1))*math.cos(6.28318530717958647692*u2);k=int(math.floor(xv+0.5))if xv>=0.0 else-int(math.floor(-xv+0.5));return 0 if k<0 else k
import base64 as _b64,json as _js,lzma as _lz;globals().update({k:tuple(tuple(x)for x in v)for k,v in _js.loads(_lz.decompress(_b64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;04hFU0nb@h==4Nz;*Z$6nRjNWcy<r=ewW#PyL_YbixB?8L1=?KD2}+nGPx(UH0lzXH>5gSSqgh_MCWwvEmU7`p*;~8F|5@4=DRZf_>nAn2_bCsGT1kqz;B?4DSNe*z9{pmmUyk-Yx@Z?URX0S+qewJC@}vg4{sW>-@#5{RtE#g3A>I)ls7XT#~+y04*Mk{1DA}0)^d@z=Bg%0=xTdGk}YWiA<HIkLkEK0|5@^5+X8e&a9%P<;pPod#&-GfG?5JBI$Bx_LRZ203EZ8Cw;20MmQP4hKghb;whdXj*Ci-Y%0aYD)bBDIbrzc?y+Y*A&(ySM42Ka1t~1=TrJj@!$G=RF^dFx$E4-Hs*Fnfu&-vb?s&}lvz<Zm{9ra@xMKoIw_X%6USm=h@GElVl9V*${3kh&y#wvy{677NspmBpc4a|)Tdk0E>ZTmdR)5Fd`JQ=kOP&~u%smkDY@N_**Kqh*$BoF6-;7a%&lh(E#>H?Lb80qsFG{e$NLYS&=~g}O3}#nEr3?O5WK0triOkYpAY-&_H0A)*ropV{g&uu3NPW)yH$)`vpTCy;zldB(KV2+0yj()ytO{_sUe2wLKDC6CZX6qqFci{Fih*DN3oz~>aVr#C6K6hUDb`U4y(T8Y6!?#j3dg~m>cz8`2@%%O9c7f*r<`X+0z7sr>JF8)zYg)j0&XQ>xK5w-SY^rxOw-RON$c*BQ8}P(#CP<d-4NofRMqmx@w8^=WJKFKRXGyLg~cH2@ZS~D!G)<$;V+p2goqI0Knr0200000izVl!tfh$~00H>~(hC3pKcql}vBYQl0ssI200dcD")).decode()).items()})
_FILT_P1_CACHE={};_FILT_P2_CACHE={};_CDF_NB_CACHE={}
def _get_cdf_nb(Lf,Lg,t_dense):
 k=(Lf,Lg,t_dense);v=_CDF_NB_CACHE.get(k)
 if v is not None:return v
 nt=1000;ts=[0.0]*nt;b=[0.0]*nt;a=[0.0]*nt;d=c=0.0;_exp=math.exp
 for i in range(nt):t=t_dense+(1.0-t_dense)*(i+0.5)/nt;ts[i]=t;d+=_exp(Lf*(t-1.0)*LN2)/t;c+=_exp(Lg*(t-1.0)*LN2)/t;b[i]=d;a[i]=c
 b=[x/d for x in b];a=[x/c for x in a];_bl=bisect.bisect_left;_NB=4096;tabs=[]
 for cm_s in(b,a):l_lo=[_bl(cm_s,i/_NB)for i in range(_NB)];l_hi=[_bl(cm_s,(i+1)/_NB)for i in range(_NB)];e=[nt if h+1>nt else h+1 for h in l_hi];l_eq=[lo if lo==hi else-1 for lo,hi in zip(l_lo,l_hi)];tabs.append((cm_s,l_lo,e,l_eq))
 v=(ts,tabs[0],tabs[1]);_CDF_NB_CACHE[k]=v;return v
def run_filtsim_z12_ladder(log2U=15,seed=0,Lf=77.00,Lg=78.00,Nf=535.22,Ng=660.87,excess=0.270,pexc=0.0,t_dense=0.80,t_mid_lo=0.70,targets=(200,250),kmax=64,cmax=255,w_max=4096,pf_s=60.3,pg_s=61.1,ret_f=1.0,ret_g=1.0,sbf=420.0,sbg=470.0,sl_g_tgt=496.0,delta_jw=42,q_step=4.0,gate_mode="coupled_2d_np_row_rejection",p_min_f=29,p_min_g=27,k_cap=2.20,use_p1_cache=False,return_2core=False):
 _p1k=(log2U,seed,Lf,Lg,Nf,Ng,excess,t_dense,t_mid_lo,pf_s,pg_s,ret_f,ret_g,q_step,gate_mode)if(use_p1_cache and gate_mode=="coupled_2d_np_row_rejection")else None
 _p1c=_FILT_P1_CACHE.get(_p1k)if _p1k is not None else None
 _p2k=(_p1k,sbf,sbg,p_min_f,p_min_g)if _p1k is not None else None
 _p2c=_FILT_P2_CACHE.get(_p2k)if _p2k is not None else None
 if _p1c is not None:
  Up,Up_f,Rp,LiBf,LiBg,W,V,K,J,U_sparse,U,D,col_log2p,bf,C,f,w_mid,w_mid_28,z,d,Y,X,G,F,y,s,au,R,Q,I,H,a9,aI=_p1c
  Up_g=Up-Up_f;rng=_Xo256SS(0);rng.s0,rng.s1,rng.s2,rng.s3=aI;_M=_M64;bE=rng.poisson
 else:
  rng=_Xo256SS(seed);uf,ug=Nf/Lf,Ng/Lg;rf0,rg0=rho_exact(uf),rho_exact(ug);LiBf=math.exp(Lf*LN2)/(Lf*LN2);LiBg=math.exp(Lg*LN2)/(Lg*LN2);aR=LiBf+LiBg;Up=1<<log2U;Up_f=int(math.floor(Up*(LiBf/aR)+0.5));Up_g=Up-Up_f;Rp=int(math.floor(excess*Up+0.5));ah=min(t_dense*min(Lf,Lg),max(8.0,math.log(Rp/25.0)/LN2+math.log(6.0)/LN2));ps=primes_upto(int(math.floor(math.exp(ah*LN2))));be=len(ps);aW=(be+11)//12;W=(ah/Lf)if t_mid_lo<=0.0 else max(t_mid_lo,ah/Lf);V=(ah/Lg)if t_mid_lo<=0.0 else max(t_mid_lo,ah/Lg);K=int(math.floor(Up_f*max(0.0,math.exp(t_dense*Lf*LN2)/(t_dense*Lf*LN2)-math.exp(W*Lf*LN2)/(W*Lf*LN2))/LiBf+0.5))if W<t_dense-1e-9 else 0;J=int(math.floor(Up_g*max(0.0,math.exp(t_dense*Lg*LN2)/(t_dense*Lg*LN2)-math.exp(V*Lg*LN2)/(V*Lg*LN2))/LiBg+0.5))if V<t_dense-1e-9 else 0;U_sparse=Up+K+J;U=U_sparse+2*aW;nt=1000;ts,bL,bK=_get_cdf_nb(Lf,Lg,t_dense);bB=[0.0]*nt;aM=[0.0]*nt;bP=(t_dense-W)/nt
  if K>0:
   tf=0.0
   for i in range(nt):t=W+(t_dense-W)*(i+0.5)/nt;bB[i]=t;tf+=math.exp(Lf*(t-t_dense)*LN2)/t;aM[i]=tf
   aM=[x/tf for x in aM]
  bA=[0.0]*nt;aL=[0.0]*nt;bO=(t_dense-V)/nt
  if J>0:
   tg=0.0
   for i in range(nt):t=V+(t_dense-V)*(i+0.5)/nt;bA[i]=t;tg+=math.exp(Lg*(t-t_dense)*LN2)/t;aL[i]=tg
   aL=[x/tg for x in aL]
  D=[0.0]*U;col_log2p=[0.0]*U;bf=[0]*U;C=[0]*U;f=[0.0]*U;bw=(1.0-t_dense)/nt;cid=0;_bl=bisect.bisect_left;_exp=math.exp;import cm_models as _CM;bx=_CM._RHO_C_REV;by=_CM._RHO_C_LEN;_rx=getattr(rho_exact,"__wrapped__",rho_exact);_M=_M64;_inv=_INV2P53;s0,s1,s2,s3=rng.s0,rng.s1,rng.s2,rng.s3;_NB=4096
  for ac,n_s,(cm_s,l_lo,bN,l_eq),u_s,L_s,r0_s,p_s,r_m in((0,Up_f,bL,uf,Lf,rf0,pf_s,ret_f),(1,Up_g,bK,ug,Lg,rg0,pg_s,ret_g)):
   _ir0=(excess*aR/r0_s)if r0_s>0.0 else 0.0;_mrp=0.90*Rp;_klo=int(u_s-1.0);_khi=int(u_s-t_dense)+1;bF={}
   for _kk in range(max(1,_klo),min(by,_khi+2)):
    _cs=bx[_kk];_n4=len(_cs)&~3;bF[_kk]=(tuple((_cs[i],_cs[i+1],_cs[i+2],_cs[i+3])for i in range(0,_n4,4)),_cs[_n4:])
   bH=-L_s*LN2
   for _ in range(n_s):
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;rv=(res>>11)*_inv;bi=int(rv*_NB)
    if bi>=_NB:bi=_NB-1
    idx=l_eq[bi]
    if idx<0:idx=_bl(cm_s,rv,l_lo[bi],bN[bi])
    if idx>=nt:idx=nt-1
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;tv=ts[idx]+((res>>11)*_inv-0.5)*bw;lb=L_s*tv;ut=u_s-tv
    if ut<=1.0:rv_u=1.0
    else:
     ku=int(ut)
     if ut>ku:ku+=1
     ce=bF.get(ku)
     if ce is not None:
      x=ku-ut;v=0.0;c0a,c1a=ce
      for c0,c1,c2,c3 in c0a:v=(((v*x+c0)*x+c1)*x+c2)*x+c3
      for c in c1a:v=v*x+c
      rv_u=v if v>0.0 else 0.0
     else:rv_u=_rx(ut)
    rm=r_m if lb>p_s else 1.0;lam=_ir0*rv_u*rm*_exp(tv*bH);D[cid]=_mrp if lam>_mrp else lam;col_log2p[cid]=lb;C[cid]=ac;f[cid]=lb if lb>p_s else 0.0;cid+=1
  rng.s0,rng.s1,rng.s2,rng.s3=s0,s1,s2,s3
  for ac,n_m,cm_m,ts_m,dt_m,u_s,L_s,r0_s,p_s,r_m in((0,K,aM,bB,bP,uf,Lf,rf0,pf_s,ret_f),(1,J,aL,bA,bO,ug,Lg,rg0,pg_s,ret_g)):
   for _ in range(n_m):idx=min(nt-1,bisect.bisect_left(cm_m,rng.dbl()));t=ts_m[idx]+(rng.dbl()-0.5)*dt_m;lb=L_s*t;rm=r_m if lb>p_s else 1.0;kap=(rho_exact(u_s-t)/r0_s)if r0_s>0.0 else 0.0;lam=min(0.90*Rp,excess*aR*kap*rm/math.exp(lb*LN2));D[cid]=lam;col_log2p[cid]=lb;C[cid]=ac;f[cid]=lb if lb>p_s else 0.0;cid+=1
  for ac,(u_s,L_s,r0_s)in enumerate(((uf,Lf,rf0),(ug,Lg,rg0))):
   for i in range(0,be,12):q=ps[i];lp=math.log(float(q))/LN2;kap=(rho_exact(u_s-lp/L_s)/r0_s)if r0_s>0.0 else 0.0;D[cid]=Rp*min(0.90,12.0*kap/q);col_log2p[cid]=lp;bf[cid]=q;C[cid]=ac;f[cid]=0.0;cid+=1
  w_mid=w_mid_28=0.0
  for u_s,L_s,r0_s,bl in((uf,Lf,rf0,W if K>0 else t_dense),(ug,Lg,rg0,V if J>0 else t_dense)):
   tmin=ah/L_s
   if bl>tmin+1e-12:
    dt=(bl-tmin)/256.0
    for i in range(256):
     t=tmin+dt*(i+0.5);dw=((rho_exact(u_s-t)/r0_s)if r0_s>0.0 else 0.0)*dt/t;w_mid+=dw
     if L_s*t<=28.0:w_mid_28+=dw
 d=Rp;P=Rp;B=0.0;A=0.0;h=1.0;M=1.0;L=1.0;n=1.0;l=1.0;ag=Nf;af=Ng;row_e=[[]for _ in range(Rp)]
 if gate_mode=="coupled_2d_np_row_rejection":
  if _p1c is None:z=0.29 if log2U<=14 else(0.50 if log2U==15 else 0.58);a9=(rng.s0,rng.s1,rng.s2,rng.s3)
  ay=1.0/q_step;aj=True
  while True:
   if _p1c is not None and aj:
    aj=False;d=_p1c[19]
   else:
    aj=False;rng.s0,rng.s1,rng.s2,rng.s3=a9;d=max(Rp,int(math.ceil(Rp/z)));bk=d/Rp;Y=[0.0]*d;X=[0.0]*d;G=[0.0]*d;F=[0.0]*d;y=[0]*d;s=[0]*d;aV=[0]*d;au=[];ap=au.append;R=Q=I=H=0;_M=_M64;ba=_INV2P53;bI=math.exp;bg=math.sqrt;bG=math.log;bJ=math.cos;bu=math.floor;s0,s1,s2,s3=rng.s0,rng.s1,rng.s2,rng.s3;bs=0.90*d
    for c in range(U_sparse):
     ax=D[c]*bk
     if ax>bs:ax=bs
     if ax<=0.0:continue
     if ax<30.0:
      Lm=bI(-ax);t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;pm=(res>>11)*ba
      if pm<=Lm:continue
      k=1
      while True:
       t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;pm*=(res>>11)*ba
       if pm<=Lm:break
       k+=1
     else:
      t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u1=(res>>11)*ba
      if u1<1e-15:u1=1e-15
      t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u2=(res>>11)*ba;xv=ax+bg(ax)*bg(-2.0*bG(u1))*bJ(6.28318530717958647692*u2);k=int(bu(xv+0.5))if xv>=0.0 else-int(bu(-xv+0.5))
      if k<0:k=0
     if k<=0:continue
     if k>d:k=d
     tag=c+1;sd=C[c];lb_c=col_log2p[c];bo=(f[c]>0.0);w_q=0 if bo else int(bu(lb_c*ay+0.5))
     if bo:
      if sd==0:R+=k;a_=Y
      else:Q+=k;a_=X
      if k==1:
       t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;r=res%d;a_[r]+=lb_c;ap((c,True,sd,(r,)))
      else:
       rs_c=[];ra=rs_c.append
       for _ in range(k):
        while True:
         t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;r=res%d
         if aV[r]!=tag:break
        aV[r]=tag;a_[r]+=lb_c;ra(r)
       ap((c,True,sd,rs_c))
     else:
      if sd==0:I+=k;a8=G;a5=y
      else:H+=k;a8=F;a5=s
      if k==1:
       t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;r=res%d;a8[r]+=lb_c;a5[r]+=w_q;ap((c,False,sd,(r,)))
      else:
       rs_c=[];ra=rs_c.append
       for _ in range(k):
        while True:
         t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;r=res%d
         if aV[r]!=tag:break
        aV[r]=tag;a8[r]+=lb_c;a5[r]+=w_q;ra(r)
       ap((c,False,sd,rs_c))
    rng.s0,rng.s1,rng.s2,rng.s3=s0,s1,s2,s3;del aV
    if _p1k is not None:_FILT_P1_CACHE.clear();_FILT_P1_CACHE[_p1k]=(Up,Up_f,Rp,LiBf,LiBg,W,V,K,J,U_sparse,U,D,col_log2p,bf,C,f,w_mid,w_mid_28,z,d,Y,X,G,F,y,s,au,R,Q,I,H,a9,(rng.s0,rng.s1,rng.s2,rng.s3))
   aK=[0]*d;P=0;a7=0.0;a6=0.0;ai=math.floor;ao=24 if q_step>4.0 else 30;bh=(sl_g_tgt>=550.0);a4=(delta_jw<0);bv=float(delta_jw)
   if _p2c is not None and _p2c[0]==d:
    _,a3,aQ,aP,aO,aN,bz=_p2c;rng.s0,rng.s1,rng.s2,rng.s3=bz
    for idx2 in range(len(a3)):
     r=a3[idx2];nf_r=aQ[idx2];ng_r=aP[idx2];bc=aO[idx2];aD=aN[idx2]
     if bh:tgu=0
     else:
      tgu=int(ai((ng_r-sl_g_tgt)*ay+0.5))
      if tgu<ao:tgu=ao
      elif tgu>115:tgu=115
     ab=int(ai((nf_r+ng_r+bv)*ay+0.5))if a4 else(tgu+delta_jw)
     if ab<tgu:ab=tgu
     if aD>=tgu and(bc+aD)>=ab:aK[r]=1;P+=1;a7+=nf_r;a6+=ng_r
   else:
    aA=math.sqrt;_log=math.log;_cos=math.cos;_sin=math.sin;_s53=1.0/9007199254740992.0;_2pi=6.283185307179586476925286766559;s0,s1,s2,s3=rng.s0,rng.s1,rng.s2,rng.s3;_if=min(13,max(0,p_min_f-22));_ig=min(13,max(0,p_min_g-22));_mf0,_mf1,_mf2=_BSM_M535[_if];_sf0,_sf1,_sf2=_BSM_S535[_if];_mg0,_mg1,_mg2=_BSM_M542[_ig];_sg0,_sg1,_sg2=_BSM_S542[_ig];bj=1.0/504.0;a1=(_p2k is not None and _p2c is None);a3=[];aQ=[];aP=[];aO=[];aN=[]
    for r in range(d):
     bf_r=Y[r];bg_r=X[r]
     if bf_r>sbf or bg_r>sbg:continue
     t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u1=(res>>11)*_s53
     if u1<1e-15:u1=1e-15
     t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u2=(res>>11)*_s53;rad=aA(-2.0*_log(u1));ang=_2pi*u2;z1=rad*_cos(ang);z2=rad*_sin(ang);t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u1=(res>>11)*_s53
     if u1<1e-15:u1=1e-15
     t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u2=(res>>11)*_s53;rad=aA(-2.0*_log(u1));ang=_2pi*u2;z3=rad*_cos(ang);z4=rad*_sin(ang);t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u1=(res>>11)*_s53
     if u1<1e-15:u1=1e-15
     t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;u2=(res>>11)*_s53;rad=aA(-2.0*_log(u1));ang=_2pi*u2;z5=rad*_cos(ang);z6=rad*_sin(ang);ng_r=Ng+12.34*z1;nf_r=Nf+16.64*(-0.237*z1+0.97150965*z2);rf_m=nf_r-bf_r-G[r];rf_m=0.0 if rf_m<0.0 else rf_m;rg_m=ng_r-bg_r-F[r];rg_m=0.0 if rg_m<0.0 else rg_m;srf=aA(rf_m);srg=aA(rg_m);aZ=(_mf0+_mf1*srf+_mf2*rf_m)+(_sf0+_sf1*srf+_sf2*rf_m)*z3;aZ=0.0 if aZ<0.0 else(rf_m if aZ>rf_m else aZ);aY=(_mg0+_mg1*srg+_mg2*rg_m)+(_sg0+_sg1*srg+_sg2*rg_m)*z4;aY=0.0 if aY<0.0 else(rg_m if aY>rg_m else aY);sv_f=rf_m-aZ;sv_g=rg_m-aY;bc=y[r]+int(ai(sv_f*ay+aA(sv_f*bj)*z5+0.5));aD=s[r]+int(ai(sv_g*ay+aA(sv_g*bj)*z6+0.5))
     if a1:a3.append(r);aQ.append(nf_r);aP.append(ng_r);aO.append(bc);aN.append(aD)
     if bh:tgu=0
     else:
      tgu=int(ai((ng_r-sl_g_tgt)*ay+0.5))
      if tgu<ao:tgu=ao
      elif tgu>115:tgu=115
     ab=int(ai((nf_r+ng_r+bv)*ay+0.5))if a4 else(tgu+delta_jw)
     if ab<tgu:ab=tgu
     if aD>=tgu and(bc+aD)>=ab:aK[r]=1;P+=1;a7+=nf_r;a6+=ng_r
    rng.s0,rng.s1,rng.s2,rng.s3=s0,s1,s2,s3
    if a1:_FILT_P2_CACHE[_p2k]=(d,a3,aQ,aP,aO,aN,(s0,s1,s2,s3))
   if P>=Rp:
    N=[-1]*d;kept=0;B=0.0;A=0.0
    for r in range(d):
     if aK[r]and kept<Rp:
      N[r]=kept;kept+=1
      if Y[r]>B:B=Y[r]
      if X[r]>A:A=X[r]
    assert kept==Rp;ag=a7/P;af=a6/P;break
   z*=0.5;assert z>1e-6
  assert B<=sbf+1e-9 and A<=sbg+1e-9;h=P/d;ar=aq=al=ak=0;_U12=U12;s0,s1,s2,s3=rng.s0,rng.s1,rng.s2,rng.s3;_cs=C;_cu=f;_rts=N;_re=row_e;_M=_M64;_s53=_INV2P53
  for c,is_u,sd,rs_c in au:
   if len(rs_c)==1:
    sr=_rts[rs_c[0]]
    if sr<0:continue
    t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;_re[sr].append((c,_U12[res%12]))
    if is_u:
     if sd==0:ar+=1
     else:aq+=1
    else:
     if sd==0:al+=1
     else:ak+=1
    continue
   aE=0
   for bM in rs_c:
    sr=_rts[bM]
    if sr<0:continue
    aE+=1;t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;_re[sr].append((c,_U12[res%12]))
   if aE:
    if is_u:
     if sd==0:ar+=aE
     else:aq+=aE
    else:
     if sd==0:al+=aE
     else:ak+=aE
  rng.s0,rng.s1,rng.s2,rng.s3=s0,s1,s2,s3;del aK,N
  if _p1k is None:del au,Y,X,G,F,y,s
  at=[0]*Rp;_U12=U12;bE=rng.poisson;re=_re;_nuw=[0]*Rp;_vi=_vinfo
  for c in range(U_sparse,U):
   k=bE(D[c])
   if k<=0:continue
   if k>Rp:k=Rp
   q=bf[c];tag=c+1;s0,s1,s2,s3=rng.s0,rng.s1,rng.s2,rng.s3
   if q>0:
    invq=1.0/q;t53=int(invq*9007199254740992.0)
    while t53*_s53<invq:t53+=1
    while t53>0 and(t53-1)*_s53>=invq:t53-=1
    th64=t53<<11
    for _ in range(k):
     while True:
      t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;sr=res%Rp
      if at[sr]!=tag:break
     t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;at[sr]=tag;u=_U12[res%12];t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M
     if res<th64:
      v=2
      while True:
       t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M
       if res<th64:v+=1
       else:break
      u=(v*u[0],v*u[1],v*u[2],v*u[3]);_nuw[sr]+=_vi(u)[0]-1
     re[sr].append((c,u))
   else:
    for _ in range(k):
     while True:
      t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;sr=res%Rp
      if at[sr]!=tag:break
     t5=(s1*5)&_M;res=((((t5<<7)|(t5>>57))&_M)*9)&_M;t=(s1<<17)&_M;s2^=s0;s3^=s1;s1^=s2;s0^=s3;s2^=t;s3=((s3<<45)|(s3>>19))&_M;at[sr]=tag;re[sr].append((c,_U12[res%12]))
   rng.s0,rng.s1,rng.s2,rng.s3=s0,s1,s2,s3
  aw=R/d;aU=ar/Rp;M=(aU/aw)if aw>0.0 else 1.0;av=Q/d;aT=aq/Rp;L=(aT/av)if av>0.0 else 1.0;an=I/d;aG=al/Rp;n=(aG/an)if an>0.0 else 1.0;am=H/d;aF=ak/Rp;l=(aF/am)if am>0.0 else 1.0
 else:raise ValueError(f"Unsupported gate_mode: {gate_mode}")
 row_alive=[bool(e)for e in row_e];aH=[0.0]*Rp;colw=[0]*U;xsum=[0]*U;nalive=0
 for i in range(Rp):
  re_i=row_e[i]
  if not re_i:continue
  nalive+=1;w=w_mid+len(re_i)+_nuw[i]
  for c,_ in re_i:colw[c]+=1;xsum[c]^=i
  assert w<=w_max;aH[i]=w
 sq=[c for c in range(U)if colw[c]==1];ncols=sum(1 for w in colw if w>0);qh=0
 while qh<len(sq):
  c=sq[qh];qh+=1
  if colw[c]!=1:continue
  ri=xsum[c]
  if not row_alive[ri]:continue
  row_alive[ri]=False;nalive-=1
  for cc,_ in row_e[ri]:
   d1=colw[cc]-1;colw[cc]=d1;xsum[cc]^=ri
   if d1==0:ncols-=1
   elif d1==1:sq.append(cc)
 sq.clear();g=ncols;ae=nalive;n_repurge_pivs=0;br=W if K>0 else t_dense;bq=V if J>0 else t_dense;Z=int(math.ceil(Up_f*(math.exp(br*Lf*LN2)/(br*Lf*LN2))/LiBf+Up_g*(math.exp(bq*Lg*LN2)/(bq*Lg*LN2))/LiBg));aS=max(6,int(pexc*Up));texc=aS+Z
 if return_2core:return dict(rows=[dict(row_e[i])for i in range(Rp)if row_alive[i]],U=U,U_sparse=U_sparse,w_mid=w_mid,h_omit=Z,n_2c_rows=nalive,n_2c_cols=ncols)
 act=[i for i in range(Rp)if row_alive[i]];crows=[None]*U
 for i in act:
  for c,_ in row_e[i]:
   cr=crows[c]
   if cr is None:crows[c]=[i]
   else:cr.append(i)
 del xsum;par=list(range(Rp));S=[-1]*U
 def uf_find(x):
  while par[x]!=x:par[x]=par[par[x]];x=par[x]
  return x
 def safe_peel_bfs():
  nonlocal nalive,ncols,n_repurge_pivs
  qh=0
  while qh<len(sq):
   c=sq[qh];qh+=1
   if colw[c]!=1:continue
   for ri in crows[c]:
    if row_alive[ri]:
     ok_r=True
     for cc,cv in row_e[ri]:
      if cc==c:
       if cv not in U12_SET:ok_r=False;break
      elif colw[cc]<2:ok_r=False;break
     if not ok_r:break
     row_alive[ri]=False;nalive-=1;n_repurge_pivs+=1
     for cc,_ in row_e[ri]:
      colw[cc]-=1
      if colw[cc]==0:ncols-=1
      elif colw[cc]==1:sq.append(cc)
     break
  sq.clear()
 while nalive-ncols>texc:
  act=[i for i in act if row_alive[i]]
  for i in act:par[i]=i
  bb=[]
  for i in act:
   for c,_ in row_e[i]:
    if colw[c]==2:
     cf=S[c]
     if cf<0:S[c]=i;bb.append(c)
     else:
      u0,v0=uf_find(cf),uf_find(i)
      if u0!=v0:par[u0]=v0
  for c in bb:S[c]=-1
  aa={};az={}
  for i in act:
   ok2=True
   for c,_ in row_e[i]:
    if colw[c]<2:ok2=False;break
   if not ok2:continue
   rt=uf_find(i);aa[rt]=aa.get(rt,0.0)+aH[i];az[rt]=az.get(rt,0)+1
  if not aa:break
  if k_cap>0.0:
   for rt in aa:cnt=float(az[rt]);aa[rt]=(aa[rt]/cnt)*(cnt if cnt<k_cap else k_cap)
  bC=sorted(aa.items(),key=lambda kv:(-kv[1],kv[0]));need=nalive-ncols-texc;nb=max(1,min(need//2+1,max(1,len(bC)//100)));kill={rt for rt,_ in bC[:nb]};E=False
  for i in act:
   if not row_alive[i]or uf_find(i)not in kill:continue
   ok2=True
   for c,_ in row_e[i]:
    if colw[c]<2:ok2=False;break
   if not ok2:continue
   row_alive[i]=False;nalive-=1;E=True
   for cc,_ in row_e[i]:
    colw[cc]-=1
    if colw[cc]==1:sq.append(cc)
   safe_peel_bfs()
   if nalive-ncols<=texc:break
  if not E:
   for i in act:
    if not row_alive[i]:continue
    ok2=True
    for c,_ in row_e[i]:
     if colw[c]<2:ok2=False;break
    if not ok2:continue
    row_alive[i]=False;nalive-=1;E=True
    for cc,_ in row_e[i]:
     colw[cc]-=1
     if colw[cc]==1:sq.append(cc)
    safe_peel_bfs()
    if nalive-ncols<=texc:break
   if not E:break
 T=g-(ncols+n_repurge_pivs);aB=nalive-(ncols+Z);n_merge_pivs=0;merge_piv_w_sum=0.0;r_e=[row_e[i]for i in range(Rp)if row_alive[i]];nrows_tot=len(r_e);r_alive=[True]*nrows_tot;r_rw=[aH[i]for i in range(Rp)if row_alive[i]];del row_e,crows,colw,row_alive,aH,par,S,act,at;ad=[w_mid]*nrows_tot;r_wmid_c=[w_mid]*nrows_tot;r_mid=[[]for _ in range(nrows_tot)];aJ=[1]*nrows_tot;cols=[[]for _ in range(U)]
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
 bd=nrows_tot;totw=sum(r_rw);heap=[];p=heapq.heappush;bt=heapq.heappop;_vi=_vinfo;_U12S=U12_SET;bR=U12_INV;a0=z12_mul;bD=z12_sub
 for c in range(U):
  if 0<len(cols[c])<=kmax:p(heap,(col_key(c),c))
 aC=[];ti=0;ntg=len(targets);maxc=1
 while heap and ti<ntg:
  ik,c=bt(heap);cl=cols[c];wgt=len(cl)
  if wgt==0 or wgt>kmax:continue
  ck=col_key(c)
  if ck>ik+1e-9:p(heap,(ck,c));continue
  if wgt==1:
   if not cl[0][1]:continue
   ri=cl[0][0]
   if any(len(cols[cc])<2 for cc,_ in r_e[ri]if cc!=c):continue
   n_merge_pivs+=1;merge_piv_w_sum+=r_rw[ri];r_alive[ri]=False;bd-=1;totw-=r_rw[ri]
   for cc,_ in r_e[ri]:
    col_del(cc,ri)
    if 0<len(cols[cc])<=kmax:p(heap,(col_key(cc),cc))
   r_e[ri]=[];avg=totw/max(bd,1)
   while ti<ntg and avg>=targets[ti]:assert max((r_rw[j]for j in range(nrows_tot)if r_alive[j]),default=0.0)<=w_max;aC.append(eval_snap(targets[ti],maxc,seed+targets[ti]));ti+=1
   continue
  piv=-1;brw=1e18
  for ri,iu in cl:
   if iu and(r_rw[ri]<brw or(r_rw[ri]==brw and ri<piv)):brw=r_rw[ri];piv=ri
  if piv<0:continue
  pre=r_e[piv];bm=bR[rfind(pre,c)];prl=len(pre);pri=aJ[piv];ok=True;_dc={cb:1 for cb,_ in pre if cb!=c}
  for ri,_ in cl:
   if ri==piv:continue
   rei=r_e[ri];m=a0(rfind(rei,c),bm);vim=_vi(m)
   if aJ[ri]+vim[1]*pri>cmax or r_rw[ri]+vim[0]*r_rw[piv]>w_max:ok=False;break
   a=0;rel=len(rei)
   for cb,pv in pre:
    while a<rel and rei[a][0]<cb:a+=1
    bp=(a<rel and rei[a][0]==cb);ov=rei[a][1]if bp else(0,0,0,0);nv=bD(ov,a0(m,pv))
    if _vi(nv)[2]>cmax:ok=False;break
    if cb!=c:
     if bp and nv==(0,0,0,0):_dc[cb]=_dc.get(cb,0)+1
     elif not bp:_dc[cb]=_dc.get(cb,0)-1
   if not ok:break
  if ok and any(len(cols[cb])<=d0 for cb,d0 in _dc.items()if d0>0):ok=False
  if not ok:continue
  n_merge_pivs+=1;merge_piv_w_sum+=r_rw[piv];bQ=[x[0]for x in cl]
  for ri in bQ:
   if ri==piv:continue
   rei=r_e[ri];orw=r_rw[ri];m=a0(rfind(rei,c),bm);mnpt,mn1,_,_=_vi(m);aJ[ri]+=mn1*pri;maxc=max(maxc,aJ[ri]);mid_combine(ri,piv,m);dm=ad[piv]if mnpt==1 else mnpt*ad[piv];ad[ri]+=dm;r_wmid_c[ri]+=r_wmid_c[piv];totw+=dm;oe=[];a=b=0;rel=len(rei);ntm=0
   while a<rel or b<prl:
    if b==prl or(a<rel and rei[a][0]<pre[b][0]):ent=rei[a];oe.append(ent);ntm+=_vi(ent[1])[0];a+=1
    elif a==rel or pre[b][0]<rei[a][0]:cc,pv=pre[b];mv=a0(m,pv);nv=(-mv[0],-mv[1],-mv[2],-mv[3]);vi=_vi(nv);oe.append((cc,nv));cols[cc].append([ri,nv in _U12S]);totw+=vi[0];ntm+=vi[0];maxc=max(maxc,vi[2]);b+=1
    else:
     cc,ov=rei[a];_,pv=pre[b];nv=bD(ov,a0(m,pv));no=_vi(ov)[0]
     if nv==(0,0,0,0):
      totw-=no;col_del(cc,ri)
      if 0<len(cols[cc])<=kmax:p(heap,(col_key(cc),cc))
     else:vi=_vi(nv);totw+=vi[0]-no;ntm+=vi[0];oe.append((cc,nv));col_upd(cc,ri,nv in _U12S);maxc=max(maxc,vi[2])
     a+=1;b+=1
   r_e[ri]=oe;nrw=ad[ri]+ntm;r_rw[ri]=nrw
   if nrw<orw:
    for cc,_ in oe:
     if len(cols[cc])<=kmax:p(heap,(col_key(cc),cc))
  r_alive[piv]=False;bd-=1;totw-=r_rw[piv]
  for cc,_ in pre:
   if cc==c:continue
   col_del(cc,piv)
   if 0<len(cols[cc])<=kmax:p(heap,(col_key(cc),cc))
  cols[c].clear();r_e[piv]=[];avg=totw/max(bd,1)
  while ti<ntg and avg>=targets[ti]:assert max((r_rw[j]for j in range(nrows_tot)if r_alive[j]),default=0.0)<=w_max;aC.append(eval_snap(targets[ti],maxc,seed+targets[ti]));ti+=1
 while ti<ntg:assert max((r_rw[j]for j in range(nrows_tot)if r_alive[j]),default=0.0)<=w_max;aC.append(eval_snap(targets[ti],maxc,seed+targets[ti]));ti+=1
 s200=aC[0];s250=aC[1]if len(aC)>1 else s200;bn=s200["max_row_w"];assert bn<=w_max;aX=sum(1 for cl0 in cols if cl0);O=g-(aX+n_repurge_pivs+n_merge_pivs);return dict(log2U=log2U,seed=seed,U=Up,U_tot=U,h_omit=Z,w_mid=round(w_mid,4),N_sw=s200["N_sw"]+Z,N_l=s200["N_l"]+Z,N_sw_250=s250["N_sw"]+Z,depth=s200["depth"],avg_w=round(s200["avg_w"],4),max_row_w=round(bn,2),w_max_guard=w_max,merge_stack_mean_w=round(s200["merge_stack_mean_w"],4),merge_piv_mean_w=round(s200["merge_piv_mean_w"],4),unit_frac=round(s200["unit_frac"],6),exp_unit=round(s200["exp_unit"],6),small4_nu_frac=round(s200["small4_nu_frac"],6),k5=round(s200["k5"],6),tab_ratio=round(s200["tab_ratio"],6),max_row_bf=round(B,2),max_row_bg=round(A,2),Rp_raw=d,n_surv=P,stageb_row_keep_frac=round(h,6),ret_f_realized=round(M,6),ret_g_realized=round(L,6),ret_f_siev_realized=round(n,6),ret_g_siev_realized=round(l,6),cond_nf_mean=round(ag,3),cond_ng_mean=round(af,3),n_2c_rows=ae,n_2c_cols=g,texc=aS,final_surplus=aB,gate_mode=gate_mode,post_peel_cols_lost=T,post_merge_cols_lost=O)
def verify_h3_ladder_and_fit(la,log2_Up,run_u12=False,op=None,nf_cond=None,ng_cond=None,coll=None,ret_f_s1=None,ret_g_s1=None,run_u16=True):
 lad=la["ladder"];assert[x["log2U"]for x in lad]==list(range(20,30))
 for i in range(1,len(lad)):a,b=lad[i-1],lad[i];assert b["nl"]<a["nl"]and b["sw"]<a["sw"]
 assert all(1.0-(x["exp_unit"]-2.0*x["se_eu"])<=la["nonunit_ub"]for x in lad if x["log2U"]>=22);assert all(x["tab_ratio"]<=0.85 for x in lad);r29=lad[-1];assert all(x["post_peel_cols_lost_max"]==0 and x["post_merge_cols_lost_max"]==0 for x in lad);assert all(x["max_row_w"]<=4096.0 for x in lad);assert all(x["avg_w"]<201.0 for x in lad if x["log2U"]>=21)and all(x["avg_w"]<203.0 for x in lad if x["log2U"]>=20);assert all(x.get("merge_stack_mean_w_max",0.0)<=201.0 for x in lad);assert all(abs(x.get("sbf",0.0)-420.0)<1e-9 and abs(x.get("sbg",0.0)-470.0)<1e-9 and abs(x.get("pf_s",0.0)-60.3)<1e-9 and abs(x.get("pg_s",0.0)-61.1)<1e-9 and abs(x.get("sl_g_tgt",0.0)-496.0)<1e-9 and int(x.get("delta_jw",0))==42 and abs(x.get("q_step",0.0)-4.0)<1e-9 and abs(x.get("k_cap",0.0)-2.20)<1e-9 and int(x.get("p_min_f",0))==29 and int(x.get("p_min_g",0))==27 and abs(x.get("ret_f",0.0)-1.0)<1e-9 and abs(x.get("ret_g",0.0)-1.0)<1e-9 and int(x.get("texc",0))==6 and abs(x.get("t_mid_lo",0.0)-0.70)<1e-9 and int(x.get("M_mid",0))>0 and int(x.get("h_omit",0))>0 and int(x.get("final_surplus_min",0))==6 and int(x.get("final_surplus_max",0))==6 and x.get("n_2c_surplus_min",0)>6 and x.get("stageb_mode")=="coupled_2d_np_row_rejection" and 0.50<x.get("stageb_row_keep_frac",0.0)<0.75 for x in lad);assert all(x.get("max_row_bf_max",0.0)<=420.0+1e-9 and x.get("max_row_bg_max",0.0)<=470.0+1e-9 for x in lad)
 if coll is not None:det=coll["det"];assert int(coll.get("p_min_f",29))==29 and int(coll.get("p_min_g",27))==27;assert all(abs(x["sbf"]-float(det["sbf"]))<1e-9 and abs(x["sbg"]-float(det["sbg"]))<1e-9 and abs(x["pf_s"]-float(coll["p_f"]))<1e-9 and abs(x["pg_s"]-float(coll["p_g"]))<1e-9 and abs(x["q_step"]-float(det["b1_q_g"]))<1e-9 and abs(x["q_step"]-float(det["b1_q_f"]))<1e-9 for x in lad);_rf_req=float(ret_f_s1)if ret_f_s1 is not None else float(det["ret_f_ref"]);_rg_req=float(ret_g_s1)if ret_g_s1 is not None else float(det["ret_g_ref"]);assert all(x["ret_f_realized"]>=_rf_req and x["ret_g_realized"]>=_rg_req for x in lad if x["log2U"]>=23)and all(x["ret_f_realized"]>=_rf_req-0.002 and x["ret_g_realized"]>=_rg_req for x in lad)
 if op is not None:assert all(abs(x["excess"]-float(op["exc"]))<1e-9 and abs(x.get("lf_sim",0.0)-float(op["lf"]))<1e-9 and abs(x.get("lg_sim",0.0)-float(op["lg"]))<1e-9 for x in lad)
 _tp=la.get("trim_pairs",[]);assert len(_tp)>=4 and all(p["lla_texc"]==6 and p["base_texc"]>6 and p["lla_nl"]<p["base_nl"]and p["lla_sw"]<p["base_sw"]and p["base_lost_max"]==0 and p["lla_lost_max"]==0 and len(p.get("seeds",[]))==p["n_seeds"]for p in _tp)
 if nf_cond is not None and ng_cond is not None:assert all(abs(x["nf_sim"]-nf_cond)<=2.0 and abs(x["ng_sim"]-ng_cond)<=2.0 for x in lad)
 assert abs(la["eu_29"]-r29["exp_unit"])<1e-9 and abs(la["se_eu_29"]-r29["se_eu"])<1e-9;assert la["nl_cap"]>4.20*r29["nl"]and la["sw_cap"]>5.20*r29["sw"];assert la["nl_cap"]>(r29["nl"]+2.0*r29["se_l"])*3.80 and la["sw_cap"]>(r29["sw"]+2.0*r29["se_sw"])*4.60;assert all(la["nl_cap"]>x["nl"]and la["sw_cap"]>x["sw"]for x in lad[7:]);assert r29["unit_frac"]>=0.930 and r29["exp_unit"]>=0.820 and la["tab_ratio_charged"]==1.0;j=la["eu_29"]-2.0*la["se_eu_29"];_nonunit_ir=float(la.get("gen_ir",22.0))if la.get("k5_mode")=="hex6" else 116.0;_unit_ir=float(la.get("unit_ir",7.65));g=j*_unit_ir+(1.0-j)*_nonunit_ir;assert la["k5_charged"]>=g+0.50 and all(la["k5_charged"]>(x["exp_unit"]*_unit_ir+(1.0-x["exp_unit"])*_nonunit_ir)for x in lad[2:])
 d=r29["h_omit"]/(2.0**29);assert 0.0<d<r29["nl"]<la["nl_cap"]and la["nl_cap"]/d>35.0;l=dict(h_omit_29=r29["h_omit"],h_omit_floor_29=round(d,10),nl_cap_over_h_omit_floor=round(la["nl_cap"]/d,2),sw_cap_over_h_omit_floor=round(la["sw_cap"]/d,2),nl_above_floor_29=round(r29["nl"]-d,10),sw_above_floor_29=round(r29["sw"]-d,10),nl_headroom_29_2se=math.floor((la["nl_cap"]/(r29["nl"]+2.0*r29["se_l"]))*1e4)/1e4,sw_headroom_29_2se=math.floor((la["sw_cap"]/(r29["sw"]+2.0*r29["se_sw"]))*1e4)/1e4,extrapolation_below_h_omit_floor=False,strictly_monotone_20_to_29=True)
 u15=None;sens_u15=None;c=None
 if run_u12:
  import gc as _gc
  u15=run_filtsim_z12_ladder(15,2,targets=(200,),use_p1_cache=True);assert u15["U"]==32768 and u15["h_omit"]==1 and u15["gate_mode"]=="coupled_2d_np_row_rejection" and u15["texc"]==6 and u15["final_surplus"]==6 and u15["n_2c_rows"]==618 and u15["n_2c_cols"]==531 and u15["N_sw"]==45 and u15["N_l"]==25 and u15["avg_w"]<=200.0+64.0*4096.0/u15["N_sw"]and u15["max_row_w"]<=4096 and u15["merge_stack_mean_w"]<=201.0 and u15["Rp_raw"]==17694 and u15["n_surv"]==9505 and abs(u15["stageb_row_keep_frac"]-0.537188)<1e-6 and abs(u15["ret_f_realized"]-0.871706)<1e-6 and abs(u15["ret_g_realized"]-0.764888)<1e-6 and u15["max_row_bf"]<=420.0+1e-9 and u15["max_row_bg"]<=470.0+1e-9 and u15["post_peel_cols_lost"]==0 and u15["post_merge_cols_lost"]==0 and u15["small4_nu_frac"]>0.15;f=run_filtsim_z12_ladder(15,2,sl_g_tgt=492.0,targets=(200,),use_p1_cache=True);h=run_filtsim_z12_ladder(15,2,sbf=460.0,sbg=510.0,targets=(200,),use_p1_cache=True);_FILT_P1_CACHE.clear();_FILT_P2_CACHE.clear();u14=run_filtsim_z12_ladder(14,3,targets=(200,),use_p1_cache=True);assert u14["U"]==16384 and u14["h_omit"]==1 and u14["post_peel_cols_lost"]==0 and u14["post_merge_cols_lost"]==0 and u14["final_surplus"]==6;e=run_filtsim_z12_ladder(14,3,sl_g_tgt=456.0,delta_jw=-744,targets=(200,),use_p1_cache=True);_FILT_P1_CACHE.clear();_FILT_P2_CACHE.clear()
  for _sr in(f,h,e):assert _sr["post_peel_cols_lost"]==0 and _sr["post_merge_cols_lost"]==0 and _sr["final_surplus"]==6
  assert f["stageb_row_keep_frac"]<=u15["stageb_row_keep_frac"]and f["N_l"]<=u15["N_l"]+2 and f["N_sw"]<=u15["N_sw"]+2 and e["N_l"]<=u14["N_l"]and e["N_sw"]<=u14["N_sw"];sens_u15={nm:dict(U=r["U"],ref_U=ref["U"],ref_N_l=ref["N_l"],ref_N_sw=ref["N_sw"],keep=r["stageb_row_keep_frac"],ret_f=r["ret_f_realized"],ret_g=r["ret_g_realized"],N_l=r["N_l"],N_sw=r["N_sw"],nl_ratio=round(r["N_l"]/ref["N_l"],4),sw_ratio=round(r["N_sw"]/ref["N_sw"],4),exp_unit=r["exp_unit"])for nm,r,ref in(("bgmax_plus4b",f,u15),("hi_ret_460_510",h,u15),("stage1_literal_gate",e,u14))};assert all(v["U"]==v["ref_U"]for v in sens_u15.values())
  if run_u16:
   c=run_filtsim_z12_ladder(16,1,targets=(200,));_VCACHE.clear()
   for _u0 in U12:_vinfo(_u0)
   _gc.collect();assert c["U"]==65536 and c["U_tot"]>65536 and c["h_omit"]==1 and c["texc"]==6 and c["final_surplus"]==6 and c["n_2c_rows"]>c["n_2c_cols"]>350 and c["N_sw"]>0 and c["N_l"]>0 and 0.65<=c["exp_unit"]<=0.90 and 0.75<=c["unit_frac"]<=0.95 and c["post_peel_cols_lost"]==0 and c["post_merge_cols_lost"]==0
  else:_VCACHE.clear()
 return dict(scales="20..29",n_seeds_29=r29["n_seeds"],stage_b_capped=True,stage_b_mode="coupled_2d_np_row_rejection",texc=6,t_mid_lo=0.70,k_cap=2.20,sbf=420.0,sbg=470.0,pf_s=60.3,pg_s=61.1,sl_g_tgt=496.0,delta_jw=42,stage1_sl_g_tgt=456.0,stage1_delta_jw=-744,ret_f_dominates_s1=True,ret_g_dominates_s1=True,stageb_row_keep_frac_29=r29["stageb_row_keep_frac"],ret_f_realized_29=r29["ret_f_realized"],ret_g_realized_29=r29["ret_g_realized"],all_active_monotonic=True,max_row_w_all_le_4096=True,avg_w_ge21_lt_201=True,merge_stack_mean_w_max=round(max(x.get("merge_stack_mean_w_max",0.0)for x in lad),4),nl_29=r29["nl"],se_l_29=r29["se_l"],sw_29=r29["sw"],se_sw_29=r29["se_sw"],eu_29=r29["exp_unit"],se_eu_29=r29["se_eu"],nl_headroom_29=round(la["nl_cap"]/r29["nl"],4),sw_headroom_29=round(la["sw_cap"]/r29["sw"],4),trim_pairs=_tp,tab_ratio_charged=1.0,unit_ir=_unit_ir,gen_ir=_nonunit_ir,k5_live=math.ceil(g*1e4)/1e4,k5_live_exact=g,k5_charged=la["k5_charged"],ladder_scaling=l,live_u15_seed1=u15,live_u16_midprime_seed1=c,h3_sensitivity_bridge_u15=sens_u15)
if __name__=="__main__":main()
