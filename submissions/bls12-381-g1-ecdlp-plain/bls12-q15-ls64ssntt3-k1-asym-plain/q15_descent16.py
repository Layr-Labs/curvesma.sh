import functools;import json;import math;from decimal import Decimal,localcontext;from math import exp,factorial,floor,log,log1p,log2;from pathlib import Path;LN2=log(2.0);UNIT=20000.0;KMAX=64;RSTEP=1.0/1024.0;MONT5=300.0
def _rho_coefficients(kmax=KMAX,nt=600):
 with localcontext()as g:
  g.prec=200;d,f=Decimal(0),Decimal(1);b=[None,[f]+[d]*(nt-1)]
  for k in range(2,kmax+1):
   a,c=b[k-1],[d]*nt
   for m in range(nt-1):c[m+1]=(a[m]+m*c[m])/(k*(m+1))
   c[0]=a[0]-sum(c[1:]);b.append(c)
  e=[None]
  for c in b[1:]:
   h=max(abs(x)for x in c)
   while len(c)>1 and abs(c[-1])<h*Decimal("1e-25"):c=c[:-1]
   e.append([float(x)for x in c])
  return e
K_TAB=32;RHO_COEFS=_rho_coefficients(KMAX);_RHO_COEFS_REV=tuple(tuple(reversed(c))if c is not None else None for c in RHO_COEFS);_RHO_REV4=tuple((tuple((c[i],c[i+1],c[i+2],c[i+3])for i in range(0,len(c)&~3,4)),c[len(c)&~3:])if c is not None else None for c in _RHO_COEFS_REV)
def _ensure_rho_k(k):
 global RHO_COEFS,_RHO_COEFS_REV,_RHO_REV4
 if k>=len(RHO_COEFS):RHO_COEFS=_rho_coefficients(KMAX);_RHO_COEFS_REV=tuple(tuple(reversed(c))if c is not None else None for c in RHO_COEFS);_RHO_REV4=tuple((tuple((c[i],c[i+1],c[i+2],c[i+3])for i in range(0,len(c)&~3,4)),c[len(c)&~3:])if c is not None else None for c in _RHO_COEFS_REV)
def rho_series(u):
 if u<=1.0:return 1.0
 k=math.ceil(u)
 if k>KMAX:return 0.0
 if k>=len(_RHO_COEFS_REV):_ensure_rho_k(k)
 x,a=k-u,0.0
 for c in _RHO_COEFS_REV[k]:a=a*x+c
 return a if a>0.0 else 0.0
import struct as _ST_ULP;_ONE_IDX=int(round(1.0/RSTEP))
def _build_rho_tabs():
 xs=[1.0-j*RSTEP for j in range(1,_ONE_IDX+1)];a=[1.0]*(_ONE_IDX+1);d=a.extend;g=_RHO_COEFS_REV
 for k in range(2,K_TAB+1):
  cs=g[k]
  if len(cs)==1:c0=cs[0];d([c0 if c0>0.0 else 0.0]*_ONE_IDX)
  else:
   b=[]
   for x in xs:
    v=0.0
    for c in cs:v=v*x+c
    b.append(v if v>0.0 else 0.0)
   d(b)
 a.append(rho_series((K_TAB*_ONE_IDX+1)*RSTEP));n=len(a);ua=_ST_ULP.unpack(f"<{n}Q",_ST_ULP.pack(f"<{n}d",*a));oi=_ONE_IDX;e=[ua[i]if i<=oi else (ua[i]-16 if ua[i]>=16 else 0)for i in range(n)];f=[ua[i]if i<=oi else ua[i]+16 for i in range(n)];return a,list(_ST_ULP.unpack(f"<{n}d",_ST_ULP.pack(f"<{n}Q",*e))),list(_ST_ULP.unpack(f"<{n}d",_ST_ULP.pack(f"<{n}Q",*f)))
RHO_TAB,RHO_TAB_LO,RHO_TAB_HI=_build_rho_tabs();import operator as _OP;_SUMPROD=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)))
def _step_ulp(v,target,steps=16):
 if v>=0.0 and math.isfinite(v):
  u=_ST_ULP.unpack("<Q",_ST_ULP.pack("<d",v))[0]
  if target>v:return _ST_ULP.unpack("<d",_ST_ULP.pack("<Q",u+steps))[0]
  if target<v:return _ST_ULP.unpack("<d",_ST_ULP.pack("<Q",u-steps))[0]if u>=steps else 0.0
 for _ in range(steps):v=math.nextafter(v,target)
 return v
def rho_lo(u):
 if u<=1.0:return 1.0
 i=math.ceil(u/RSTEP)
 if i<len(RHO_TAB_LO):return RHO_TAB_LO[i]
 v=rho_series(i*RSTEP);return _step_ulp(v,0.0,16)if v>0.0 else 0.0
def rho_hi(u):
 if u<=1.0:return 1.0
 i=floor(u/RSTEP)
 if i+1<len(RHO_TAB_HI):return RHO_TAB_HI[i]
 if i*RSTEP<KMAX:return _step_ulp(rho_series(i*RSTEP),math.inf,16)
 return 1.0/factorial(floor(u))
def kappa(u,t):ru=rho_series(u);return rho_series(u-t)/ru if ru>0 else 0.0
@functools.lru_cache(maxsize=8)
def _miss_side_tgrid(lx):
 a=100;h=1.0/a;b=int(round(40.0*a));c=int(math.ceil(lx*a-1e-12));return tuple(min(lx,(i+1)*h)/lx for i in range(b,c))+(40.0/lx,)
@functools.lru_cache(maxsize=256)
def _miss_side_rvec(u4,lx):
 u=u4/4.0;e=_RHO_REV4;cl=math.ceil;n=[];l=n.append;tg=_miss_side_tgrid(lx);o={}
 for t in tg:
  ut=u-t
  if ut<=1.0:l(1.0)
  else:
   k=cl(ut)
   if k>KMAX:l(0.0)
   else:
    ce=o.get(k)
    if ce is None:
     if k>=len(e):_ensure_rho_k(k);e=_RHO_REV4
     r,f=e[k];b=max(0.0,k-(u-40.0/lx));d=min(1.0,k-(u-1.0))
     if k>=4 and d-b<=0.50:
      a=[c for g in r for c in g]+list(f);m=len(a);h=15 if d-b>0.25 else 13
      if m>h+1:
       x0=0.5*(b+d)
       for j in range(h+1):
        for i in range(1,m-j):a[i]+=a[i-1]*x0
       q=a[m-1-h:];n4=len(q)&~3;ce=(k-x0,tuple((q[i],q[i+1],q[i+2],q[i+3])for i in range(0,n4,4)),tuple(q[n4:]))
      else:ce=(float(k),r,f)
     else:ce=(float(k),r,f)
     o[k]=ce
    p,r,f=ce;x=p-ut;v=0.0
    for c0,c1,c2,c3 in r:v=(((v*x+c0)*x+c1)*x+c2)*x+c3
    for c in f:v=v*x+c
    l(v if v>0.0 else 0.0)
 return tuple(n)
@functools.lru_cache(None)
def _miss_side_table(log2_rels,u_main,lx=68.50,main_lb=78.00,orbit=12,p_sieve=61.1,ret_mult=1.0):
 a=100;h=1.0/a;f=int(round(40.0*a));d=int(math.ceil(lx*a-1e-12));prev_lam=None;ws=[]
 for i in range(f,d):
  g=i*h;b_hi=min(lx,(i+1)*h);rm=ret_mult if b_hi>p_sieve else 1.0;lam=(2.0**(log2_rels-b_hi))*orbit*kappa(u_main,b_hi/main_lb)*rm
  if prev_lam is not None and lam>=prev_lam:raise ValueError(f"miss_side lam(b) not strictly decreasing at b={b_hi}: {lam} >= {prev_lam}")
  prev_lam=lam;lp=0.032*lam;b=exp(-lp)if lp<700.0 else 1e-290;e=exp(-lam)*(1.0+lam+0.5*lam*lam+(lam*lam*lam)/6.0)if lam<700.0 else 1e-290;c=max(e,b);ws.append(log(b_hi/g)*c)
 assert abs(min(lx,d*h)/lx-1.0)<1e-12;lam40=(2.0**(log2_rels-40.0))*orbit*kappa(u_main,40.0/main_lb)*(ret_mult if 40.0>p_sieve else 1.0)
 if lam40*0.032<700.0:raise ValueError(f"miss_side b<40 tail assumption violated: 0.032*lam(40)={0.032*lam40}")
 ws.append(log(40.0/2.0)*1e-290);return tuple(ws)
@functools.lru_cache(None)
def miss_side(u4,log2_rels,u_main,lx=68.25,main_lb=74.76,orbit=12,p_sieve=68.25,ret_mult=1.0):
 u=u4/4.0;ru=rho_series(u)
 if ru<=0.0:return 0.0
 return _SUMPROD(_miss_side_rvec(u4,lx),_miss_side_table(log2_rels,u_main,lx,main_lb,orbit,p_sieve,ret_mult))/ru
def missing(Pm,nf,ng):f=lambda m,um,lb,ps,rm:miss_side(math.ceil(4.0*m/Pm.LX),Pm.LOG2_RELS,um,Pm.LX,lb,Pm.ORBIT,ps,rm);return((f(nf,Pm.MAIN_UF,Pm.MAIN_LB_F,Pm.P_SIEVE_F,Pm.RET_MULT_F)if nf else 0.0)+(f(ng,Pm.MAIN_UG,Pm.MAIN_LB,Pm.P_SIEVE_G,Pm.RET_MULT_G)if ng else 0.0))
KA_MAX=20
def _conv(a,b):
 la,lb=len(a),len(b);d=[0.0]*(la+lb-1);a0=next((i for i,x in enumerate(a)if x),-1)
 if a0<0:return d
 b0=next((i for i,x in enumerate(b)if x),-1)
 if b0<0:return d
 a1=la-next(i for i,x in enumerate(reversed(a))if x);b1=lb-next(i for i,x in enumerate(reversed(b))if x);aa=a[a0:a1];c=b[b0:b1][::-1];La,Lb=a1-a0,b1-b0;f=[0.0]*(Lb-1);ap=f+aa+f;sp=_SUMPROD;e=a0+b0;g=La+Lb-1;d[e:e+g]=[sp(ap[k:k+Lb],c)for k in range(g)];return d
_WR_STATE={}
def _get_wr_state(n,base,iA,mesh):
 b=(n,base,iA,mesh);st=_WR_STATE.get(b)
 if st is None:
  if len(_WR_STATE)>=8:_WR_STATE.clear()
  h=(n-base)/mesh;wA=[log1p(h/(base+i*h))if i<iA else 0.0 for i in range(mesh)];wB=[log1p(h/(base+i*h))if i>=iA else 0.0 for i in range(mesh)];PA=[[1.0]];a={(0,0):([1.0],0,1)};st=[h,wA,wB,PA,a];_WR_STATE[b]=st
 return st
def window_rows(n,base,iA,mesh,kmax=KA_MAX,need_b=1):
 h,wA,wB,PA,a=_get_wr_state(n,base,iA,mesh)
 while len(PA)<=kmax:j=len(PA);r=[x/j for x in _conv(PA[-1],wA)];i0=next((idx for idx,v in enumerate(r)if v),len(r));i1=len(r)-next((idx for idx,v in enumerate(reversed(r))if v),len(r))if i0<len(r)else i0;PA.append(r);a[j,0]=(r,i0,i1)
 if need_b:
  for jA in range(kmax+1):
   if(jA,1)not in a:r=_conv(PA[jA],wB);i0=next((idx for idx,v in enumerate(r)if v),len(r));i1=len(r)-next((idx for idx,v in enumerate(reversed(r))if v),len(r))if i0<len(r)else i0;a[jA,1]=(r,i0,i1)
 return a,h
_TAB_LO_J={};_TAB_HI_J={}
def _tab_lo_j(j):
 t=_TAB_LO_J.get(j)
 if t is None:t=[1.0]*(j*_ONE_IDX)+RHO_TAB_LO+[0.0]*16384;_TAB_LO_J[j]=t
 return t
def _tab_hi_j(j):
 t=_TAB_HI_J.get(j)
 if t is None:t=[1.0]*(j*_ONE_IDX)+RHO_TAB_HI;_TAB_HI_J[j]=t
 return t
@functools.lru_cache(maxsize=256)
def _window_merged(n,base,iA,mesh,kmax,need_b):
 g,h=window_rows(n,base,iA,mesh,kmax,need_b);f=[];d=kmax+(2 if need_b else 1);c=0
 for j in range(d):
  r0=g[j,0]if j<=kmax else None;r1=g[j-1,1]if(need_b and 1<=j<=kmax+1)else None
  if r0 is not None and r0[1]<r0[2]and r1 is not None and r1[1]<r1[2]:
   lo=r0[1]if r0[1]<r1[1]else r1[1];hi=r0[2]if r0[2]>r1[2]else r1[2];a,b=r0[0],r1[0];la,lb=len(a),len(b);rr=[0.0]*hi
   for e in range(lo,hi):rr[e]=(a[e]if e<la else 0.0)+(b[e]if e<lb else 0.0)
   f.append((j,rr,lo,hi));c=hi if hi>c else c
  elif r0 is not None and r0[1]<r0[2]:f.append((j,r0[0],r0[1],r0[2]));c=r0[2]if r0[2]>c else c
  elif r1 is not None and r1[1]<r1[2]:f.append((j,r1[0],r1[1],r1[2]));c=r1[2]if r1[2]>c else c
 hk=h/(base*RSTEP);k=[i*hk for i in range(c+d+2)];return tuple(f),h,hk,k
@functools.lru_cache(maxsize=8192)
def _ss_lower2_core(m,base,n,iA,kA,nb,mesh,alpha,cap):
 e,h,hk,t=_window_merged(n,base,iA,mesh,kA,nb);y,s=len(RHO_TAB_LO),math.ceil;sp=_SUMPROD;f=1.0/(base*RSTEP);c=_ONE_IDX;q=(m+alpha)*f;g=[];v,o=10**9,-1
 for j,i,l,p in e:
  b=int(floor((cap-j*h-j*base)/h))if h>0 else 10**9;a=p-1 if(p-1)<b else b
  if a<l:continue
  k0=q-j*c;d=int((k0-(y-1))/hk)if hk>0.0 else 0;u=l if l>d else d
  if u>a:continue
  if u<v:v=u
  if a>o:o=a
  g.append((j,u,a,i))
 r=0.0
 if g:
  w=list(map(s,map(q.__sub__,t[v:o+1])))
  if w[-1]>=0 and w[0]<y+16380:
   for j,u,a,i in g:r+=sp(i[u:a+1],map(_tab_lo_j(j).__getitem__,w[u-v:a-v+1]))
  else:
   z=RHO_TAB_LO
   for j,u,a,i in g:sh=j*c;r+=sp(i[u:a+1],[1.0 if(k:=x-sh)<=0 else (z[k]if k<y else 0.0)for x in w[u-v:a-v+1]])
 return r
@functools.lru_cache(maxsize=1024)
def ss_cum2(m,base,n,iA,mesh,alpha,trunc,kmax=KA_MAX,need_b=1):
 r=min(kmax,max(0,int(m//base)));t,h=window_rows(n,base,iA,mesh,r,need_b);u=[[0.0,0.0]for _ in range(kmax+1)];F,C,H=RHO_TAB_LO,len(RHO_TAB_LO),math.ceil;sp=_SUMPROD;e=1.0/(base*RSTEP);hk=h*e;b=int(trunc*base/h)+1 if(trunc and h>0)else 0;v=(0,1)if need_b else (0,);g=r+(2 if need_b else 1);d=int(round(1.0/RSTEP));E=(m+alpha)*e;q=[];B,D=10**9,-1
 for j in range(g):
  A=[];c=int(floor((m-j*h-j*base)/h))if h>0 else 10**9;k0=E-j*d;f=int((k0-(C-1))/hk)if hk>0.0 else 0
  for jB in v:
   jA=j-jB
   if not(0<=jA<=r):continue
   s,o,p=t[jA,jB]
   if o>=p:continue
   a=p-1 if(p-1)<c else c
   if a<o:continue
   l=o if not trunc else (o if o>a-b else a-b)
   if f>l:l=f
   if l<=a:A.append((jA,jB,s,l,a))
  if not A:continue
  t0=min(it[3]for it in A);t1=max(it[4]for it in A)
  if t0<B:B=t0
  if t1>D:D=t1
  q.append((j,k0,t0,t1,A))
 if q:
  w=[H(E-i*hk)for i in range(B,D+1)]
  for j,k0,t0,t1,A in q:
   sh=j*d;sl=w[t0-B:t1-B+1]
   if k0-t1*hk<=0.0 or k0-t0*hk>=C:y=[1.0 if(k:=x-sh)<=0 else (F[k]if k<C else 0.0)for x in sl]
   else:y=[F[x-sh]for x in sl]
   for jA,jB,s,l,a in A:u[jA][jB]=sp(s[l:a+1],y[l-t0:a-t0+1])
 G=[[0.0,0.0]for _ in range(kmax+1)]
 for jB in v:
  z=0.0
  for jA in range(kmax+1):z+=u[jA][jB];G[jA][jB]=z
 return tuple(tuple(x)for x in G)
def ss_lower2(m,base,n,iA,kA,kB,mesh,alpha,trunc=0.0):
 m=math.ceil(m)
 if n<=base:return rho_lo((m+alpha)/base)
 nb=1 if kB else 0
 if not trunc:return _ss_lower2_core(m,base,n,iA,kA,nb,mesh,alpha,m)
 a=ss_cum2(m,base,n,iA,mesh,alpha,trunc,kA,nb);return a[kA][0]+(a[kA][1]if nb else 0.0)
def ss_lower2_tau(m,base,n,iA,kA,kB,mesh,alpha,tau):
 m=math.ceil(m)
 if n<=base:return rho_lo((m+alpha)/base)
 return _ss_lower2_core(m,base,n,iA,kA,1 if kB else 0,mesh,alpha,m if m<tau else tau)
def surv_upper(m,base,T):
 if T<0.0:return 0.0
 if T>=m:return 1.0
 return min(1.0,2.0*psurv(m,base,T))
def smooth_part_upper(c_bits,base,mesh=512):
 if c_bits<=0.0:return 1.0
 b=math.nextafter(c_bits/base,0.0);um=44.0 if math.ceil(b)+2.0<=44.0 else (64.0 if math.ceil(b)+2.0<=64.0 else math.ceil(b)+2.0);m,_,_,c,_,_,_,a=psurv_iv_tab(um,mesh);d=max(0,int(floor(b*m)));ub=math.nextafter(c[d]+a[d],math.inf);return min(1.0,math.nextafter(2.0*ub,math.inf))
@functools.lru_cache(None)
def psurv_iv_tab(u_max=44.0,m=512):
 na=math.nextafter;N=int(math.ceil(u_max*m))+2;l=na(1.0/m,math.inf);p=na(1.0/m,0.0);r_hi=[1.0]*(m+1);r_lo=[1.0]*(m+1);B=32;assert m%B==0;blk_hi=[];blk_lo=[];suf_hi=[0.0]*(N+1);suf_lo=[0.0]*(N+1);s=1.0+4e-15;t=1.0-4e-15;q=1.0+1.1e-15;r=1.0-1.1e-15;i=math.fsum
 def _close_blk(bi):
  s0=bi*B;s1=s0+B;ah=0.0;al=0.0
  for idx in range(s1-1,s0-1,-1):ah=na(ah+r_hi[idx],math.inf);al=na(al+r_lo[idx],0.0);suf_hi[idx]=ah;suf_lo[idx]=al
  blk_hi.append(ah);blk_lo.append(al)
 for bi in range(m//B):_close_blk(bi)
 b=r_hi[m];a=r_lo[m]
 for k in range(m+1,N+1):
  u=k/m
  if k<=2*m:v=1.0-log(u);vh=na(na(v,math.inf),math.inf);vl=max(0.0,na(na(v,0.0),0.0))
  else:
   b1=k//B;b0=(k-m)//B
   if k==b1*B:sh=i(blk_hi[b0:b1]);sl=i(blk_lo[b0+1:b1])+suf_lo[k-m+1]
   else:sh=b+suf_hi[k-m]+i(blk_hi[b0+1:b1]);f=k-m+1;sl=(a+i(blk_lo[b0+1:b1]))if f==(b0+1)*B else (a+suf_lo[f]+i(blk_lo[b0+1:b1]))
   vh=(sh/k)*s;vl=(sl/(k-1))*t
   if vl<0.0:vl=0.0
  r_hi.append(vh);r_lo.append(vl)
  if(k+1)%B==0:_close_blk((k+1)//B-1);b=0.0;a=0.0
  else:b=na(b+vh,math.inf);a=na(a+vl,0.0)
 h=[0.0]*N;g=[0.0]*N;o=[1.0]*(N+1);n=[1.0]*(N+1)
 for j in range(m,N):
  if j<2*m:vh=m/float(j);vl=m/float(j+1)
  else:vh=o[j+1-m]*m/float(j);vl=n[j-m]*m/float(j+1)
  vh*=q;vl*=r;h[j]=vh;g[j]=vl;o[j+1]=(o[j]+l*vh)*q;n[j+1]=(n[j]+p*vl)*r
 c=[0.0]*(N+1);d=int(u_max);e=math.nextafter(2.0*math.exp(-math.lgamma(d+1)),math.inf)if d>170 else (2.0/factorial(d));c[N]=e
 for j in range(N-1,-1,-1):e=na(e+l*r_hi[j],math.inf);c[j]=e
 return m,l,p,tuple(r_hi),tuple(r_lo),tuple(h),tuple(g),tuple(c)
@functools.lru_cache(None)
def _psurv_iv_rev(u_max=44.0,m=512):_,_,_,b,a,_,_,_=psurv_iv_tab(u_max,m);return b[::-1],a[::-1]
@functools.lru_cache(None)
def psurv_iv(m_bits,B,T,mesh=512):
 if T<0.0:return 0.0,0.0
 if m_bits<=T:return 1.0,1.0
 u=m_bits/B;v=T/B;um=44.0 if math.ceil(u)+2.0<=44.0 else (64.0 if math.ceil(u)+2.0<=64.0 else math.ceil(u)+2.0);m,x,w,q,t,n,l,_=psurv_iv_tab(um,mesh);i,h=_psurv_iv_rev(um,mesh);g=int(floor(u*m));d=int(math.ceil(u*m));hi=min(u,v);nr=len(q);k=q[g];j=t[d]if d<nr else 0.0
 if hi<=1.0:return min(1.0,j),min(1.0,k)
 f=int(math.ceil(hi*m));e=int(floor(hi*m));sp=_SUMPROD;c=g-1 if(g-1)<f else f;p=0.0
 if c>m:p+=sp(i[nr-g+m:nr-g+c],n[m:c])
 if f>(c if c>m else m):p+=math.fsum(n[max(m,c):f])
 a=m if(d-m)<nr else (d-nr+1);b=d if d<e else e;o=0.0
 if b>a:o+=sp(h[nr-1-d+a:nr-1-d+b],l[a:b])
 if e>(b if b>a else a):o+=math.fsum(l[max(a,b):e])
 na=math.nextafter
 for _ in range(8):p=na(p,math.inf);o=na(o,0.0)
 s=min(1.0,na(k+na(x*p,math.inf),math.inf));r=min(1.0,max(0.0,na(j+na(w*max(0.0,o),0.0),0.0)));return r,s
def psurv(m_bits,B,T,mesh=512):return psurv_iv(m_bits,B,T,mesh)[1]
def ecm_instr(fbits,nbits,success):import q15_ecm16;return q15_ecm16.ecm_instr(fbits,nbits,success)
def log2li_upper(l):x=l*LN2;return l-log2(x)+log2(1.01*(1.0+1.0/x+2.334/(x*x)))
CELLS={}
def load_cells():
 global CELLS
 if CELLS_16D:
  for k,v in CELLS_16D.items():
   if k in CELLS:assert CELLS[k]==v,f"CELLS mismatch at R={k}"
   else:CELLS[k]=v
 elif not CELLS:
  a,_,_=compute_cells_16d(RADII_16D)
  CELLS.update(a)
 return CELLS
class P:
 LB=69.25;LX=69.25;CANTELLI_F0=2.5;CANTELLI_KEX=0.009;K_BACKTRACK=2;C_CORR=2.0;P_BDAY_OVERLAP=2.0**-48;K_EXTRACT_IR=2.0**28;MU_MIN=1100.0;MAX_PHI_TREE=0.65;PMIN=8.0;SLACK=96.0;ALPHA_F=2.74;ALPHA_G=0.77
 LOG2U8=8.0*log2(0xd201000000010000)
 LOG2P4=4.0*380.99700
 QBINS=[(1.0/6.0,33.37,46.5),(1.0/6.0,47.14,46.5),(1.0/6.0,57.50,46.5),(1.0/6.0,67.20,46.5),(1.0/6.0,79.76,46.5),(1.0/6.0,131.91,46.5),]
 QBINS_LO=[(-64.83,-67.35),(-4.63,-67.35),(9.14,-67.35),(19.50,-67.35),(29.20,-67.35),(41.76,-67.35),]
 QBINS_SUB=[]
 BOOT_BINS=[(0.5,-260.0),(0.4,-250.0),(0.1,-225.22)]
 BOOT_SUB=[]
 BOOT_KEEP_FRAC=0.90;TAU_BOOT=2095;BOOT_LO_OFF=-300.0;BOOT_SURV_X=2.0;PRCAP_NODE=4.0;PRCAP_BOOT=1.5;LOG2_RELS=67.30;MAIN_LB_F=77.00;MAIN_LB=78.00;MAIN_UF=535.6/MAIN_LB_F;MAIN_UG=661.3/MAIN_LB;P_SIEVE_F=60.3;P_SIEVE_G=61.1;RET_MULT_F=0.844;RET_MULT_G=0.786;ORBIT=12;UDUP=0.40;UDUP_BOOT=0.40;UDUP_NODE=0.55;E16_COUNT_LO=0.95;E16_COUNT_HI=1.05;BALL_PAIR=0.0;BOUND_CELL=2600.0;SIEVE_HIT=1150.0;SCAN=10.0;ZERO=2.0;PAIR_SETUP=2.0**35.2;LLL_NODE=2.0**40.0;LLL_BOOT=2.0**47.0;NORMS=2.0**27.0;TDIV=2.0**25.0;IDEAL=2.0**35.0;PRIME=2.0**24.0;ECM_SUCCESS=0.999;MESH=384;TRUNC=0.0;LMAX=260;BIN=5;FALLBACK_RET=None
def p0_modeA(mu,Pm=P):
 K=int(Pm.K_BACKTRACK);d=mu-(K-1)
 if d<=0.0:return 1.0
 a=Pm.CANTELLI_F0*mu+Pm.CANTELLI_KEX*mu*mu
 return min(1.0,a/(a+d*d)+Pm.P_BDAY_OVERLAP)
def load_stats(stats_or_path,Pm=None):
 st=json.loads(Path(stats_or_path).read_text())if isinstance(stats_or_path,(str,Path))else stats_or_path
 a=Pm if Pm is not None else P
 if"cells_16d"in st:CELLS.update({int(k):int(v)for k,v in st["cells_16d"].items()})
 load_cells()
 tw=st.get("tower",{})
 if"log2_U8"in tw:a.LOG2U8=float(tw["log2_U8"])
 if"log2_P4"in tw:a.LOG2P4=float(tw["log2_P4"])
 if"alpha_f"in tw:a.ALPHA_F=float(tw["alpha_f"])
 if"alpha_g"in tw:a.ALPHA_G=float(tw["alpha_g"])
 d=st.get("ball_norm_pool",st)
 for c in("QBINS","QBINS_LO","QBINS_SUB"):
  if c in d:setattr(a,c,[tuple(x)for x in d[c]])
 b=st.get("boot_norm_pool",st)
 if"BOOT_BINS"in b:a.BOOT_BINS=[tuple(x)for x in b["BOOT_BINS"]]
 if"BOOT_SUB"in b:a.BOOT_SUB=list(b["BOOT_SUB"])
 if"BOOT_KEEP_FRAC"in b:a.BOOT_KEEP_FRAC=float(b["BOOT_KEEP_FRAC"])
 ud=st.get("unit_orbit_udup",{})
 if"recommended_UDUP"in ud:a.UDUP=float(ud["recommended_UDUP"])
 if"udup_boot_charged"in ud:a.UDUP_BOOT=float(ud["udup_boot_charged"])
 if"udup_node_charged"in ud:a.UDUP_NODE=float(ud["udup_node_charged"])
 if"e16_count_lo"in ud:a.E16_COUNT_LO=float(ud["e16_count_lo"])
 if"e16_count_hi"in ud:a.E16_COUNT_HI=float(ud["e16_count_hi"])
 if"prime_structure"in st and"omitted_law"in st:
  try:
   import q15_retain16
   q15_retain16.load_table(st)
  except ImportError:
   pass
 return st
def pairs_count(Pm):
 return 2.0*(2.0**log2li_upper(Pm.LX))
def _get_retention(Pm,nf_max,ng_max,n,iA,kA,kB):
 if Pm.FALLBACK_RET is not None:return Pm.FALLBACK_RET,0.0,0.0
 import q15_retain16
 return q15_retain16.retention(nf_max,ng_max,n,iA,kA,kB,slack=Pm.SLACK,lx=Pm.LX,mesh=Pm.MESH,alpha_f=Pm.ALPHA_F,alpha_g=Pm.ALPHA_G,)
def _get_counted_fraction(Pm):
 if Pm.FALLBACK_RET is not None:return Pm.FALLBACK_RET
 import q15_retain16
 return q15_retain16.counted_fraction()
def bins_of(Pm):
 a=75.0 if Pm.LX<75.0 else float(int(Pm.LX//Pm.BIN)*Pm.BIN+Pm.BIN)
 b=[(float(Pm.LX),a)]
 l=a
 while l<Pm.LMAX-1e-9:
  b.append((float(l),float(min(Pm.LMAX,l+Pm.BIN))))
  l+=Pm.BIN
 return b
def node_cost(Pm,l_lo,l_hi,side,n,iA,kA,kB,R,eval_cost=True):
 v=load_cells()
 L=pairs_count(Pm)
 N=max(b[1]for b in Pm.QBINS)
 M=max(b[2]for b in Pm.QBINS)
 ac=v[R]
 S=log2(ac)
 ah=(l_hi+S)/16.0
 Z=(l_lo+S)/16.0
 aj=l_lo if side=="f"else 0.0;ai=l_lo if side=="g"else 0.0;J=l_hi if side=="f"else 0.0;I=l_hi if side=="g"else 0.0
 h=(n-Pm.LX)/Pm.MESH if n>Pm.LX else 0.0
 nA=Pm.LX+iA*h if n>Pm.LX else Pm.LX;T=kA*nA+kB*n+Pm.SLACK;T0=kA*nA+kB*n
 c=72.0*Z+min(x[0]for x in Pm.QBINS_LO)-J
 a=24.0*Z+Pm.LOG2U8+min(x[1]for x in Pm.QBINS_LO)-I
 i=72.0*ah+N-aj;g=24.0*ah+Pm.LOG2U8+M-ai
 if not eval_cost:
  d=1.0
  if l_lo in(69.25,75.0,80.0,85.0,90.0,95.0,100.0,135.0,180.0,230.0):
   d=0.0
   for w,cf,cg in Pm.QBINS:
    d+=w*ss_lower2(72.0*ah+cf-aj,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_F,Pm.TRUNC)*ss_lower2(24.0*ah+Pm.LOG2U8+cg-ai,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC)
   if Pm.QBINS_SUB:
    ag=sum(ss_lower2(72.0*ah+cf-aj,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_F,Pm.TRUNC)*ss_lower2(24.0*ah+Pm.LOG2U8+cg-ai,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC)for cf,cg in Pm.QBINS_SUB)
    d=min(ag/len(Pm.QBINS_SUB),Pm.PRCAP_NODE*d)
  return dict(own_1=1.0,own_1_log2=0.0,n=n,iA=iA,nA=nA,kA=kA,kB=kB,R=R,S=S,mu=Pm.MU_MIN,p0=p0_modeA(Pm.MU_MIN,Pm),how="sieve",miss=0.0,lin_keep=1.0,ret=1.0,loss_f=0.0,loss_g=0.0,pr_log2=log2(d),surv_log2=0.0,sieve_log2=0.0,survcost_log2=0.0,nf=i,ng=g,nf_floor=c,ng_floor=a,det=1.0,T=T,T0=T0,sv0=0.0,sv_s1=0.0,sv_norms=0.0,sv_fT_g0=0.0,sv_f0_gT=0.0,global_floor_s1=True,cofac_frac=1.0,eager=True,)
 pr=0.0
 for w,cf,cg in Pm.QBINS:
  nf=72.0*ah+cf-aj;ng=24.0*ah+Pm.LOG2U8+cg-ai
  pf=ss_lower2(nf,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_F,Pm.TRUNC)
  pg=ss_lower2(ng,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC)
  pr+=w*pf*pg
 if Pm.QBINS_SUB:
  ad=0.0
  for cf,cg in Pm.QBINS_SUB:
   nf=72.0*ah+cf-aj;ng=24.0*ah+Pm.LOG2U8+cg-ai
   ad+=(ss_lower2(nf,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_F,Pm.TRUNC)*ss_lower2(ng,Pm.LX,n,iA,kA,kB,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC))
  pr=min(ad/len(Pm.QBINS_SUB),Pm.PRCAP_NODE*pr)
 if pr<=0.0:return None
 H=surv_upper(c,Pm.LX,T0)
 F=surv_upper(a,Pm.LX,T0)
 V=H*F
 G=surv_upper(c,Pm.LX,T)
 E=surv_upper(a,Pm.LX,T)
 sv=G*E;q=G*F;r=H*E
 p=smooth_part_upper(c-T,Pm.LX)*smooth_part_upper(a-T,Pm.LX)
 Q=math.ceil(i/16.0+kA+kB)
 O=math.ceil(g/16.0+kA+kB)
 af=1.0-(1.0-Pm.ECM_SUCCESS)*((i+g)/16.0+2.0*(kA+kB))
 X=missing(Pm,i,g)
 l=max(0.0,1.0-X)
 if l<=0.0:return None
 K=ac*Pm.E16_COUNT_LO;e=ac*Pm.E16_COUNT_HI;mu=K*pr*Pm.UDUP_NODE*af*l
 s=2*(kA+kB)
 nt=Pm.NORMS+Pm.TDIV
 ab=ecm_instr(Pm.LX,i,Pm.ECM_SUCCESS)
 aa=ecm_instr(Pm.LX,g,Pm.ECM_SUCCESS)
 Y=nt+ab+aa
 if kA+kB==0:U=0.0
 else:
  U=(2.0*ecm_instr(nA,T0,Pm.ECM_SUCCESS)+max(2,s)*Pm.PRIME+max(1,s)*Pm.IDEAL)
 y=e*(V+pr)*U
 t=e*(p+pr)*Pm.NORMS
 u=t+e*min((sv+pr)*(Pm.TDIV+aa)+(q+pr)*ab,(sv+pr)*(Pm.TDIV+ab)+(r+pr)*aa,)
 C=2.0*log(Pm.LX/Pm.PMIN)
 D=e*(C*Pm.SIEVE_HIT+Pm.SCAN+Pm.ZERO+Pm.BOUND_CELL)+L*Pm.PAIR_SETUP
 j=Pm.LLL_NODE+D+u+y
 m=e*(Pm.BOUND_CELL+Y+(V+pr)*U)
 k=Pm.LLL_NODE+m
 if k<j:
  z=k;ae="ecm";o=e
  f=e*(Y+(V+pr)*U)
  W,B,A=_get_counted_fraction(Pm),0.0,0.0
  mu*=W
 else:
  z=j;ae="sieve"
  o=e*(sv+pr)
  f=u+y
  W,B,A=_get_retention(Pm,i,g,n,iA,kA,kB)
  mu*=W
 if mu<Pm.MU_MIN:return None
 p0=p0_modeA(mu,Pm)
 return dict(own_1=z,own_1_log2=log2(z),n=n,iA=iA,nA=nA,kA=kA,kB=kB,R=R,S=S,mu=mu,p0=p0,how=ae,miss=X,lin_keep=l,ret=W,loss_f=B,loss_g=A,pr_log2=log2(pr),surv_log2=log2(o),sieve_log2=log2(D),survcost_log2=log2(max(1.0,f)),nf=i,ng=g,nf_floor=c,ng_floor=a,det=af,T=T,T0=T0,sv0=V,sv_s1=sv,sv_norms=p,sv_fT_g0=q,sv_f0_gT=r,global_floor_s1=True,cofac_frac=1.0,eager=True,)
def evaluate(Pm,PLAN,BOOT,eval_cost=True):
 s=load_cells()
 bins=bins_of(Pm)
 W_NODE,PHI_NODE,C_DET,V={},{},{},{}
 def w_max(side,lim):
  return max([W_NODE[b,side]for b in bins if(b,side)in W_NODE and b[0]<lim-1e-9]+[0.0])
 def phi_max(side,lim):
  return max([PHI_NODE[b,side]for b in bins if(b,side)in PHI_NODE and b[0]<lim-1e-9]+[0.0])
 def cdet_max(side,lim):
  return max([C_DET[b,side]for b in bins if(b,side)in C_DET and b[0]<lim-1e-9]+[0])
 p={69.25,75.0,80.0,85.0,90.0,95.0,100.0,135.0,180.0,230.0}
 for b in bins:
  if not eval_cost and b[0]not in p:continue
  for side in("f","g"):
   n,iA,kA,kB,R=PLAN[b[0],side]
   G=(n-Pm.LX)/Pm.MESH if n>Pm.LX else 0.0
   nA_tmp=Pm.LX+iA*G if n>Pm.LX else Pm.LX
   if not((kA==0 or nA_tmp<b[0]-1e-9)and(kB==0 or n<b[0]-1e-9)):raise ValueError(f"non-decreasing plan at {b} {side}: n={n}, nA={nA_tmp}")
   d=node_cost(Pm,b[0],b[1],side,float(n),iA,kA,kB,R,eval_cost=eval_cost)
   if d is None:raise ValueError(f"infeasible plan entry {b} {side}")
   nA=d["nA"]
   J=int(Pm.K_BACKTRACK);assert J==2;L=2*(kA+kB)
   q=12.0*(J*(J-1)//2)*(L*L)/((2.0**Pm.LX)/(Pm.LX*LN2))if L>0 else 0.0
   if q>=Pm.P_BDAY_OVERLAP:raise ValueError(f"birthday overlap {q} >= {Pm.P_BDAY_OVERLAP}")
   z=((kA*(phi_max("f",nA)+phi_max("g",nA))if kA else 0.0)+(kB*(phi_max("f",float(n))+phi_max("g",float(n)))if kB else 0.0))
   q_eff=min(1.0,float(Pm.C_CORR)*z)
   if q_eff>=0.85:raise ValueError(f"q_eff={q_eff:.4f} >= 0.85 at {b} {side}")
   l=1.0+float(Pm.C_CORR)*z
   B=(1.0+l*((kA*(cdet_max("f",nA)+cdet_max("g",nA))if kA else 0.0)+(kB*(cdet_max("f",float(n))+cdet_max("g",float(n)))if kB else 0.0)))
   A=min(1.0,d["p0"]+z*q_eff)
   O=((kA*(w_max("f",nA)+w_max("g",nA))if kA else 0.0)+(kB*(w_max("f",float(n))+w_max("g",float(n)))if kB else 0.0))
   N=(d["own_1"]+J*Pm.K_EXTRACT_IR)+O*l
   C_DET[b,side]=B
   PHI_NODE[b,side]=A
   W_NODE[b,side]=N
   V[b,side]=dict(d,q_rel=z,q_eff=q_eff,e_tries=l,c_det=B,phi_node=A,w_node_log2=log2(N/UNIT),)
 n1,U,T,Rb=BOOT
 if n1>Pm.LMAX:raise ValueError(f"boot window n1={n1} above LMAX={Pm.LMAX}")
 Q=s[Rb]
 Sb=log2(Q)
 cb=(Pm.LOG2P4+Sb)/16.0
 hb=(n1-Pm.LX)/Pm.MESH
 I=Pm.LX+U*hb
 h=24.0*cb+Pm.LOG2U8+max(x[1]for x in Pm.BOOT_BINS)
 S=getattr(Pm,"TAU_BOOT",None)
 e=getattr(Pm,"BOOT_LO_OFF",-300.0)
 y=24.0*cb+Pm.LOG2U8+e
 if not eval_cost:
  M=dict(n1=n1,nA=I,kA=T,R=Rb,S=Sb,m=h,m_min=y,tau_boot=S,boot_lo_off=e,surv_b=0.0,boot_psurv_raw=0.0,boot_keep_frac=Pm.BOOT_KEEP_FRAC,boot_n_factors=0,pr_log2=0.0,trials_1run_log2=0.0,trial_log2=0.0,e_trials_log=1.0,miss=0.0,lin_keep=1.0,own_log2=0.0,sub_log2=0.0,boot_u=0.0,sub_u=0.0,phi_tree=0.0,c_det_one=1,e_boot_runs=1.0,p0_max=p0_modeA(Pm.MU_MIN,Pm),mu_min=Pm.MU_MIN,phi=0.0,one_log_log2=0.0)
  return dict(W_NODE=W_NODE,PHI_NODE=PHI_NODE,C_DET=C_DET,DET=V,bins=bins,boot=M,two_log_units=0.0,one_log_instr=1.0)
 if S is None:
  t=sum(w*ss_lower2(24.0*cb+Pm.LOG2U8+cg,Pm.LX,float(n1),U,T,1,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC)for w,cg in Pm.BOOT_BINS)
  if Pm.BOOT_SUB:
   v=sum(ss_lower2(24.0*cb+Pm.LOG2U8+cg,Pm.LX,float(n1),U,T,1,Pm.MESH,Pm.ALPHA_G,Pm.TRUNC)for cg in Pm.BOOT_SUB)
   t=min(v/len(Pm.BOOT_SUB),Pm.PRCAP_BOOT*t)
 else:
  t=sum(w*ss_lower2_tau(24.0*cb+Pm.LOG2U8+cg,Pm.LX,float(n1),U,T,1,Pm.MESH,Pm.ALPHA_G,S)for w,cg in Pm.BOOT_BINS)
  if Pm.BOOT_SUB:
   v=sum(ss_lower2_tau(24.0*cb+Pm.LOG2U8+cg,Pm.LX,float(n1),U,T,1,Pm.MESH,Pm.ALPHA_G,S)for cg in Pm.BOOT_SUB)
   t=min(v/len(Pm.BOOT_SUB),Pm.PRCAP_BOOT*t)
 if t<=0.0:raise ValueError("infeasible boot pr_b <= 0")
 i=math.ceil(h/16.0+T+1.0)
 H=1.0-(1.0-Pm.ECM_SUCCESS)*(h/16.0+T+1.0)
 mb=missing(Pm,0.0,h)
 f=max(0.0,1.0-mb)
 if f<=0.0:raise ValueError("infeasible boot lin_keep_b <= 0")
 o=t*Pm.BOOT_KEEP_FRAC*H*Pm.UDUP_BOOT*_get_counted_fraction(Pm)*f
 if S is None:
  K=1.0
  j=(Pm.LLL_BOOT+Pm.NORMS+Pm.TDIV+ecm_instr(I,h,Pm.ECM_SUCCESS)+(T+1)*(Pm.PRIME+Pm.IDEAL))
 else:
  m=psurv(y,Pm.LX,S)
  K=min(1.0,float(getattr(Pm,"BOOT_SURV_X",2.0))*m)
  D=ecm_instr(Pm.LX,h,Pm.ECM_SUCCESS)
  C=ecm_instr(I,S,Pm.ECM_SUCCESS)
  j=(Pm.LLL_BOOT+Pm.NORMS+Pm.TDIV+D+(K+t)*(C+(T+1)*(Pm.PRIME+Pm.IDEAL)))
 c=j/o
 g=T*w_max("g",I)+w_max("g",float(n1))
 phi_tree=T*phi_max("g",I)+phi_max("g",float(n1))
 u=T*cdet_max("g",I)+cdet_max("g",float(n1))
 if phi_tree>Pm.MAX_PHI_TREE+1e-12:raise ValueError(f"Phi_tree={phi_tree:.6f} exceeds MAX_PHI_TREE={Pm.MAX_PHI_TREE}")
 a=1.0/(1.0-phi_tree)
 k=a*(c+g)
 r=log2(2.0*k/UNIT)
 E=log2(2.0*a*c/UNIT)
 F=log2(2.0*a*g/UNIT)if g>0 else 0.0
 M=dict(n1=n1,nA=I,kA=T,R=Rb,S=Sb,m=h,m_min=y,tau_boot=S,boot_lo_off=e if S is not None else None,surv_b=K,boot_psurv_raw=m if S is not None else 1.0,boot_keep_frac=Pm.BOOT_KEEP_FRAC,boot_n_factors=i,pr_log2=log2(t),trials_1run_log2=log2(1.0/o),trial_log2=log2(j),e_trials_log=a/o,miss=mb,lin_keep=f,own_log2=log2(a*c),sub_log2=log2(a*g),boot_u=E,sub_u=F,phi_tree=phi_tree,c_det_one=u,e_boot_runs=a,p0_max=max(d["p0"]for d in V.values()),max_q_eff=max(d["q_eff"]for d in V.values()),max_phi_node=max(d["phi_node"]for d in V.values()),mu_min=min(d["mu"]for d in V.values()),phi=0.0,one_log_log2=log2(k),)
 return dict(W_NODE=W_NODE,PHI_NODE=PHI_NODE,C_DET=C_DET,DET=V,bins=bins,boot=M,two_log_units=r,one_log_instr=k,)
def report(res):
 c=[]
 for b in res["bins"]:
  for a in("f","g"):
   d=res["DET"][b,a]
   c.append(dict(bin=b[0],side=a,n=d["n"],nA=round(d["nA"],2),kA=d["kA"],kB=d["kB"],R=d["R"],ret=round(d["ret"],4),loss_f=d["loss_f"],loss_g=d["loss_g"],how=d["how"],mu=round(d["mu"],2),p0=round(d["p0"],6),c_det=d["c_det"],phi_node=round(d["phi_node"],6),lin_keep=round(d["lin_keep"],4),own_1_log2=round(d["own_1_log2"],3),w_node_log2=round(d["w_node_log2"],3),nf=round(d["nf"],1),ng=round(d["ng"],1),T=round(d["T"],1),))
 return c
PLAN_TAG="MODEA_B7700_7800_LX6925_CE032_E16_NTT3_CANTELLI_F25_K9E3_KBT2_CCORR20_MU1100"
_PLAN={69.25:((69.25,0,0,0,40),(69.25,0,0,0,40)),75.0:((69.25,0,0,0,44),(69.25,0,0,0,44)),80.0:((69.25,0,0,0,50),(69.25,0,0,0,50)),85.0:((75.0,0,0,1,44),(75.0,0,0,1,44)),90.0:((80.0,0,0,1,44),(80.0,0,0,1,44)),95.0:((80.0,0,0,1,48),(80.0,0,0,1,49)),100.0:((85.0,262,2,0,44),(85.0,262,2,0,44)),105.0:((95.0,0,0,1,50),(95.0,0,0,1,52)),110.0:((85.0,262,2,0,54),(85.0,246,1,1,52)),115.0:((90.0,291,2,0,52),(90.0,291,2,0,54)),120.0:((95.0,160,1,1,53),(85.0,242,2,1,53)),125.0:((90.0,278,2,1,46),(90.0,262,2,1,49)),130.0:((100.0,134,2,1,48),(100.0,134,2,1,51)),135.0:((100.0,196,2,1,47),(100.0,196,2,1,51)),140.0:((100.0,196,2,1,55),(105.0,212,2,1,50)),145.0:((105.0,169,2,1,58),(115.0,169,2,1,49)),150.0:((115.0,148,2,1,55),(115.0,185,2,1,55)),155.0:((105.0,212,3,1,49),(115.0,132,3,1,56)),160.0:((125.0,148,2,1,59),(105.0,300,3,1,52)),165.0:((125.0,300,3,0,55),(105.0,314,3,1,60)),170.0:((115.0,384,3,0,60),(115.0,258,3,1,53)),175.0:((115.0,258,3,1,52),(120.0,258,3,1,52)),180.0:((125.0,242,3,1,45),(125.0,227,3,1,59)),185.0:((125.0,211,3,1,60),(135.0,230,3,1,49)),190.0:((125.0,246,3,1,59),(135.0,241,3,1,55)),195.0:((135.0,241,3,1,50),(135.0,262,3,1,59)),200.0:((140.0,210,3,1,59),(140.0,241,3,1,65)),205.0:((150.0,197,3,1,55),(140.0,224,4,1,50)),210.0:((145.0,231,3,1,61),(150.0,197,4,1,52)),215.0:((145.0,275,3,1,56),(145.0,231,4,1,56)),220.0:((145.0,282,3,1,63),(145.0,248,4,1,57)),225.0:((155.0,249,3,1,63),(145.0,273,4,1,57)),230.0:((155.0,288,3,1,58),(155.0,266,4,1,50)),235.0:((165.0,262,3,1,57),(165.0,219,4,1,61)),240.0:((165.0,278,3,1,59),(165.0,256,4,1,51)),245.0:((180.0,234,3,1,60),(165.0,262,4,1,58)),250.0:((170.0,287,3,1,65),(175.0,239,4,1,60)),255.0:((190.0,224,3,1,66),(190.0,209,4,1,60)),}
PLAN16={}
for _b0,(_pf,_pg)in _PLAN.items():
 PLAN16[float(_b0),"f"]=_pf
 PLAN16[float(_b0),"g"]=_pg
BOOT16=(250,288,12,2)
def expected_nodes(Pm,dres):
 bt=dres['boot']
 return 2.0*bt['e_boot_runs']*bt['c_det_one'],dres['C_DET']
RADII_16D=[2,3,4,5,6,8,10,12,14,16,20,24,28,32,40,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,104,112,128,160,192,224,256,]
def _poly_sqr_kronecker(coeffs,max_deg):
 n=min(len(coeffs),max_deg+1)
 c=coeffs[:n]
 mx=max(c)if c else 0
 if mx==0:return[0]*(max_deg+1)
 bits=(n*mx*mx).bit_length()+4
 def pack(arr):
  m=len(arr)
  if m==1:return arr[0]
  h=m//2
  return pack(arr[:h])|(pack(arr[h:])<<(h*bits))
 P=pack(c)
 P2=P*P
 out=[0]*(max_deg+1)
 def unpack(val,lo,hi):
  m=hi-lo
  if m==1:
   out[lo]=val
   return
  h=m//2;sh=h*bits
  mask=(1<<sh)-1
  unpack(val&mask,lo,lo+h)
  unpack(val>>sh,lo+h,hi)
 a=(1<<((max_deg+1)*bits))-1
 unpack(P2&a,0,max_deg+1)
 return out
def compute_cells_16d(radii=RADII_16D):
 c=max(radii)
 b=c*c
 t1=[0]*(b+1)
 t1[0]=1
 k=1
 while k*k<=b:
  t1[k*k]=2
  k+=1
 t2=_poly_sqr_kronecker(t1,b)
 t4=_poly_sqr_kronecker(t2,b)
 t8=_poly_sqr_kronecker(t4,b)
 e=_poly_sqr_kronecker(t8,b)
 f={}
 d=0
 a={r*r:r for r in radii}
 for n,g in enumerate(e):
  d+=g
  if n in a:
   assert(d-1)%2==0
   f[a[n]]=(d-1)//2
 return f,t8,e
CELLS_16D={2:17072,3:7610768,4:642328192,5:20983317024,6:370380040992,8:35245626789232,10:1224659017256368,12:22368828372683552,14:261572690513523664,16:2204885775774351824,20:77892709501111553824,24:1435703378669541869120,28:16881378095768665289072,32:142809330198162449751264,40:5066430304652070286222016,44:23269941169404213064198608,45:33335978184921058854566528,46:47380626373836043862806816,47:66835388445263268301947808,48:93598338771342552134554192,49:130171139947638217131397584,50:179832662152985340438430416,51:246856409932819017251941136,52:336782308453559835527614784,53:456757285178657459704636224,54:615955018736661825271247424,55:826095266149915577867513520,56:1102084932864321560794312816,57:1462800356008087947444783536,58:1932042325232195220017376624,59:2539706340907815842931956864,60:3323187630288119357324959904,61:4329086373471401391716596448,62:5615272264880597345250781936,63:7253346400709206862581807216,64:9331585100118065448589077424,65:11958494099092118238763422272,66:15266988354513029968737665600,67:19419375543081442133396096288,68:24613288501933780179515846688,69:31088638942526637085060714512,70:39135809669454454203068585456,71:49105406324342637387321483120,72:61419488442265210044703617280,73:76584824527332961951020493696,74:95208479101175351992739707904,75:118015754739057731370033840000,76:145871021853259038435964024976,77:179802333609094776550937275632,78:221029325394756883118369094096,79:270995717319705887250635226656,80:331407089644239582815695476352,81:404273867108651477775029192608,82:491960716062717087460259314928,83:597244362800894441818385164048,84:723377881979613983521413539504,85:874165336126779543442006244784,86:1054047930076009515411124285408,87:1268200336846180102996640758816,88:1522640172260996956164628542368,89:1824355987131552241003996067760,90:2181447619495065257460434538256,91:2603287600764568839049745195600,92:3100705632070257969313444986160,93:3686193354248248506731826264256,94:4374135475387317443402687358432,95:5181078015351411277917626479008,96:6126017222460374568589259782640,104:22046708351612438386783201872208,112:72156655045774710398864896025072,128:611103589253768021332109984071136,160:21708837938222727070858553213329808,192:401342941836214191182349314922514608,224:4727718937138462024086156615685585216,256:40041895073292555867202006947082587760,}
U_BLS=-0xd201000000010000;LIM60=1<<60
def _norm_ball(re,im,err,sh,_lim=LIM60):
 ar=-re if re<0 else re;ai=-im if im<0 else im;mx=ar if ar>=ai else ai
 if err>mx:mx=err
 if mx==0:return 0,0,0,sh
 bl=mx.bit_length()
 if bl>=60:
  a=bl-59;c=re>>a if re>=0 else -((-re)>>a);d=im>>a if im>=0 else -((-im)>>a);b=((err+(1<<a)-1)>>a)+2
  if b>=_lim:c=c>>1 if c>=0 else -((-c)>>1);d=d>>1 if d>=0 else -((-d)>>1);b=((b+1)>>1)+2;a+=1
  return c,d,b,sh+a
 e=60-bl;return re<<e,im<<e,err<<e,sh-e
def bmul_6(a,b,_lim=LIM60):
 x0,x1,x2,s1=a;x3,x4,x5,s2=b;re=((x0*x3)>>64)-((x1*x4)>>64);im=((x0*x4)>>64)+((x1*x3)>>64);j=(-x0 if x0<0 else x0)+(-x1 if x1<0 else x1);i=(-x3 if x3<0 else x3)+(-x4 if x4<0 else x4);h=((j*x5)>>64)+((i*x2)>>64)+((x2*x5)>>64)+6;sh=s1+s2+64
 ar=-re if re<0 else re;ai=-im if im<0 else im;mx=ar if ar>=ai else ai
 if h>mx:mx=h
 if mx==0:return 0,0,0,sh
 bl=mx.bit_length()
 if bl>=60:
  c=bl-59;e=re>>c if re>=0 else -((-re)>>c);f=im>>c if im>=0 else -((-im)>>c);d=((h+(1<<c)-1)>>c)+2
  if d>=_lim:e=e>>1 if e>=0 else -((-e)>>1);f=f>>1 if f>=0 else -((-f)>>1);d=((d+1)>>1)+2;c+=1
  return e,f,d,sh+c
 g=60-bl;return re<<g,im<<g,h<<g,sh-g
def bsqr_6(a,_lim=LIM60):
 x0,x1,x2,s1=a;re=((x0*x0)>>64)-((x1*x1)>>64);im=((x0*x1)>>64)<<1;h=(-x0 if x0<0 else x0)+(-x1 if x1<0 else x1);g=(((h*x2)>>64)<<1)+((x2*x2)>>64)+6;sh=s1+s1+64
 ar=-re if re<0 else re;ai=-im if im<0 else im;mx=ar if ar>=ai else ai
 if g>mx:mx=g
 if mx==0:return 0,0,0,sh
 bl=mx.bit_length()
 if bl>=60:
  b=bl-59;d=re>>b if re>=0 else -((-re)>>b);e=im>>b if im>=0 else -((-im)>>b);c=((g+(1<<b)-1)>>b)+2
  if c>=_lim:d=d>>1 if d>=0 else -((-d)>>1);e=e>>1 if e>=0 else -((-e)>>1);c=((c+1)>>1)+2;b+=1
  return d,e,c,sh+b
 f=60-bl;return re<<f,im<<f,g<<f,sh-f
def badd(a,b):
 x0,x1,x2,s1=a;x3,x4,x5,s2=b
 if x0==0 and x1==0 and x2==0:return b
 if x3==0 and x4==0 and x5==0:return a
 if s1<s2:x0,x1,x2,s1,x3,x4,x5,s2=x3,x4,x5,s2,x0,x1,x2,s1
 d=s1-s2
 if d>=120:return _norm_ball(x0,x1,x2+1,s1)
 e=x3>>d if x3>=0 else -((-x3)>>d)
 f=x4>>d if x4>=0 else -((-x4)>>d)
 c=((x5+(1<<d)-1)>>d)+(2 if d>0 else 0)
 return _norm_ball(x0+e,x1+f,x2+c,s1)
def bsub(a,b):
 return badd(a,(-b[0],-b[1],b[2],b[3]))
def _precompute_q15_balls():
 with localcontext()as h:
  h.prec=50
  def atan_dec(inv_x):
   x2=Decimal(inv_x*inv_x)
   term=Decimal(1)/Decimal(inv_x)
   s=term;k=1
   while True:
    term=-term/x2
    add=term/Decimal(2*k+1)
    if abs(add)<Decimal("1e-48"):break
    s+=add;k+=1
   return s
  pi=Decimal(16)*atan_dec(5)-Decimal(4)*atan_dec(239)
  def cos_sin(theta):
   t2=theta*theta
   c=Decimal(1);term=Decimal(1);k=1
   while True:
    term=-term*t2/Decimal((2*k-1)*(2*k))
    if abs(term)<Decimal("1e-48"):break
    c+=term;k+=1
   s=theta;term=theta;k=1
   while True:
    term=-term*t2/Decimal((2*k)*(2*k+1))
    if abs(term)<Decimal("1e-48"):break
    s+=term;k+=1
   return c,s
  a=Decimal(1<<58)
  e=[]
  for k in(1,2,4,7):
   d=[]
   for j in range(15):
    i=Decimal(2)*pi*Decimal((k*j)%15)/Decimal(15)
    cs,sn=cos_sin(i)
    re=int((cs*a).to_integral_value())
    im=int((sn*a).to_integral_value())
    d.append((re,im,1,-58))
   w=d[5]
   f=badd(w,(1<<58,0,0,-58))
   w2=d[10]
   b=_norm_ball(U_BLS,0,0,0)
   g=bmul_6(b,w2)
   e.append((d[:8],w,f,g))
  return e
_EMB4=_precompute_q15_balls()
def _ball_abs_ub(b):
 re,im,a,sh=b
 if re==0 and im==0 and a==0:return 0,sh
 m2=re*re+im*im
 sr=math.isqrt(m2)
 if sr*sr<m2:sr+=1
 return sr+a,sh
def _eval_lin_ball(vec8,pows):
 c0,c1,c2,c3,c4,c5,c6,c7=vec8
 if not(c0 or c1 or c2 or c3 or c4 or c5 or c6 or c7):return(0,0,0,0)
 p0,p1,p2,p3,p4,p5,p6,p7=pows
 re=c0*p0[0]+c1*p1[0]+c2*p2[0]+c3*p3[0]+c4*p4[0]+c5*p5[0]+c6*p6[0]+c7*p7[0]
 im=c0*p0[1]+c1*p1[1]+c2*p2[1]+c3*p3[1]+c4*p4[1]+c5*p5[1]+c6*p6[1]+c7*p7[1]
 a=(c0 if c0>=0 else -c0)+(c1 if c1>=0 else -c1)+(c2 if c2>=0 else -c2)+(c3 if c3>=0 else -c3)+(c4 if c4>=0 else -c4)+(c5 if c5>=0 else -c5)+(c6 if c6>=0 else -c6)+(c7 if c7>=0 else -c7)
 return _norm_ball(re,im,a,-58)
def bound_cell_int_fg(aa,bb):
 b=1;h=0;a=1;g=0
 for i,w,j,k in _EMB4:
  A=_eval_lin_ball(aa,i)
  B=_eval_lin_ball(bb,i)
  A3=bmul_6(bsqr_6(A),A)
  B3=bmul_6(bsqr_6(B),B)
  G=bsub(A3,bmul_6(k,B3))
  rg,sg=_ball_abs_ub(G)
  if rg==0:a=0
  else:
   a*=rg*rg;g+=2*sg
  A6=bsqr_6(A3)
  B6=bsqr_6(B3)
  A9=bmul_6(A6,A3)
  B9=bmul_6(B6,B3)
  t1=bmul_6(j,bmul_6(A6,B3))
  t2=bmul_6(A3,B6)
  t3=bmul_6(w,B9)
  F=bsub(badd(badd(A9,t1),t2),t3)
  rf,sf=_ball_abs_ub(F)
  if rf==0:b=0
  else:
   b*=rf*rf;h+=2*sf
 def _ub_bits(P,sh):
  if P==0:return-1.0,0
  bl=P.bit_length()
  a=(bl-1 if(P&(P-1))==0 else bl)+sh
  f_ub=math.log2(P)+sh+1e-12
  return f_ub,a
 f,d=_ub_bits(b,h)
 e,c=_ub_bits(a,g)
 return f,e,d,c
def bound_cell_check_and_cap(aa,bb,nf_max,ng_max,lq=0.0,side=None,hw_env=0.625,nf_floor=None,ng_floor=None,fast_reject=False):
 if fast_reject:
  a=1;e=0;st=[]
  for g,w,h,i in _EMB4:
   A=_eval_lin_ball(aa,g);B=_eval_lin_ball(bb,g);A3=bmul_6(bsqr_6(A),A);B3=bmul_6(bsqr_6(B),B);rg,sg=_ball_abs_ub(bsub(A3,bmul_6(i,B3)))
   if rg==0:return False,-1.0,-1.0,-1.0,-1.0
   a*=rg*rg;e+=2*sg;st.append((A3,B3,w,h))
  c=math.log2(a)+e+1e-12;ag=(c+hw_env)-(lq if side=="g"else 0.0)
  if ag>ng_max or(ng_floor is not None and ag<ng_floor):return False,-1.0,ag,-1.0,c
  b=1;f=0
  for A3,B3,w,h in st:
   A6=bsqr_6(A3);B6=bsqr_6(B3);F=bsub(badd(badd(bmul_6(A6,A3),bmul_6(h,bmul_6(A6,B3))),bmul_6(A3,B6)),bmul_6(w,bmul_6(B6,B3)));rf,sf=_ball_abs_ub(F)
   if rf==0:return False,-1.0,ag,-1.0,c
   b*=rf*rf;f+=2*sf
  d=math.log2(b)+f+1e-12;bf=(d+hw_env)-(lq if side=="f"else 0.0)
  if bf>nf_max or(nf_floor is not None and bf<nf_floor):return False,bf,ag,d,c
  return True,bf,ag,d,c
 d,c,_,_=bound_cell_int_fg(aa,bb)
 if d<0.0 or c<0.0:return False,-1.0,-1.0,d,c
 b=(d+hw_env)-(lq if side=="f"else 0.0)
 a=(c+hw_env)-(lq if side=="g"else 0.0)
 if b>nf_max or a>ng_max:return False,b,a,d,c
 if(nf_floor is not None and b<nf_floor)or(ng_floor is not None and a<ng_floor):return False,b,a,d,c
 return True,b,a,d,c
def screen_special_q_basis(B_red,q,side,norms_fn):
 q2=q*q
 for a in B_red:
  nf,ng=norms_fn(a[:8],a[8:])
  ns=nf if side=="f"else ng
  if ns==0 or(ns%q)!=0 or(ns%q2)==0:return False
 return True
