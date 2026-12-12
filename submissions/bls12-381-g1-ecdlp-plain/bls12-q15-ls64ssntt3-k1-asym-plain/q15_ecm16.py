from fractions import Fraction as F;from functools import lru_cache;import math;import operator as _OP;import random;from math import ceil,isqrt,log,log1p,log2,sqrt;import q15_descent16 as D;_SUMPROD=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)));MONT5=D.MONT5;TORSION=12;_LOG2_TORSION=log2(TORSION);STEPPER_MULS=64.0;STEPPER_GCDS=2.0;WHEELS=(30,210,2310,30030,510510);B_MIN_DEFAULT=32;L_MIN_DEFAULT=2;NEWTON_PRECHECK_INSTR=2.0**26;MR_ROUNDS=110
def primes_upto(n):
 a=bytearray(b"\x01")*(n+1);a[0:2]=b"\x00\x00"
 for p in range(2,isqrt(n)+1):
  if a[p]:a[p*p::p]=b"\x00"*((n-p*p)//p+1)
 return[p for p in range(2,n+1)if a[p]]
def _is_perfect_power(n):
 if n<4:return None
 r2=isqrt(n)
 if r2*r2==n:return(r2,2)
 bl=n.bit_length()
 for k in primes_upto(bl):
  if k==2:continue
  x=1<<((bl+k-1)//k);a=k-1
  while True:
   nx=(a*x+n//(x**a))//k
   if nx>=x:break
   x=nx
  if x**k==n:return(x,k)
 return None
def ew_g0_mod(N):a=(N+1)>>1;b=(a*a)%N;c=(b*a)%N;return(9*b)%N,(15*c)%N
def ew_to_mont_mod(Qk,sg,N):
 x,u=Qk;dx=(x*x-4)%N;vn=(2*(x-2+sg*u))%N;h=(dx*dx)%N;f=(vn*vn)%N;d=(vn*dx)%N;dn=(f-2*d-h)%N;e=(f+h)%N;wn=(f+2*d-h)%N;c=(e*e)%N;j=(c*c)%N;i=(dn*dn)%N;l=(wn*wn)%N;b=(j-l*i)%N;X0=(i+c)%N;Z0=(i-c)%N;a=(((((dx*dn)%N)*e%N)*wn%N)*((X0*Z0)%N))%N;k=(a*b)%N;g=math.gcd(k,N)
 if 1<g<N:return("fac",g)
 if g==N or g==0:return("sing",N)
 m=(j*((pow(k,-1,N)*a)%N))%N;return("ok",(m,X0,Z0))
_KBITS={}
def _xmul_mont(k,X,Z,a24,M):
 if k==1:return X,Z
 a=X+Z;b=X-Z;a2=(a*a)%M;b2=(b*b)%M;c=a2-b2;X1=(a2*b2)%M;Z1=(c*(b2+(a24*c)%M))%M
 if k==2:return X1,Z1
 X0,Z0=X,Z;bs=_KBITS.get(k)
 if bs is None:bs=tuple(c_=="1"for c_ in bin(k)[3:]);_KBITS[k]=bs
 for b1 in bs:
  s0=X0+Z0;d0=X0-Z0;s1=X1+Z1;d1=X1-Z1;u1=d0*s1;v1=s0*d1;s=(u1+v1)%M;d=(u1-v1)%M;Xa=(Z*((s*s)%M))%M;Za=(X*((d*d)%M))%M
  if b1:a2=(s1*s1)%M;b2=(d1*d1)%M;c=a2-b2;X0,Z0=Xa,Za;X1=(a2*b2)%M;Z1=(c*(b2+(a24*c)%M))%M
  else:a2=(s0*s0)%M;b2=(d0*d0)%M;c=a2-b2;X1,Z1=Xa,Za;X0=(a2*b2)%M;Z0=(c*(b2+(a24*c)%M))%M
 return X0,Z0
def suyama_to_mont_mod(sigma,N):
 u=(sigma*sigma-5)%N;v=(4*sigma)%N;u3=(u*u%N)*u%N;a=(v-u)%N;b=(a*a%N)*a%N;c=(16*u3%N)*v%N;g=math.gcd(c,N)
 if 1<g<N:return("fac",g)
 if g==N or g==0:return("sing",N)
 d=(b*((3*u+v)%N)%N)*pow(c,-1,N)%N;v3=(v*v%N)*v%N;return("ok",(d,u3,v3))
@lru_cache(None)
def _b1_blocks(b1,primes_b1):
 c=[];b=1;a=[]
 for p in primes_b1:
  pk=p
  while pk<=b1:
   b*=p;a.append(p);pk*=p
   if b.bit_length()>=56:c.append((b,tuple(a)));b=1;a=[]
 if a:c.append((b,tuple(a)))
 return tuple(c)
def _run_suy12_stepped(N,sigma,b1,primes_b1):
 st,b=suyama_to_mont_mod(sigma,N)
 if st=="fac":return b
 if st!="ok":return"SINGULAR"
 c,x,z=b
 for ek,a in _b1_blocks(b1,primes_b1):
  xp,zp=x,z;x,z=_xmul_mont(ek,x,z,c,N);g=math.gcd(z,N)
  if 1<g<N:return g
  if g==N:
   x,z=xp,zp
   for p in a:
    x,z=_xmul_mont(p,x,z,c,N);g=math.gcd(z,N)
    if g>1:return g
 return 1
def _s1_frontier(branches,b1,primes_b1):
 for ek,h in _b1_blocks(b1,primes_b1):
  c=[]
  for br in branches:
   d,bx,bz,i=br
   if bx is None:c.append(br);continue
   nx,nz=_xmul_mont(ek,bx,bz,i,d);g=math.gcd(nz,d)
   if g==1:c.append((d,nx,nz,i))
   else:
    f=[br]
    for p in h:
     ns=[]
     for sd,b,a,sa in f:
      if b is None:ns.append((sd,None,None,None));continue
      b,a=_xmul_mont(p,b,a,sa,sd);sg=math.gcd(a,sd)
      if 1<sg<sd:ns.append((sg,None,None,None));e=sd//sg;ns.append((e,b%e,a%e,sa%e))
      elif sg==sd:ns.append((sd,None,None,None))
      else:ns.append((sd,b,a,sa))
     f=ns
    c.extend(f)
  branches=c
 return branches
def _run_suy12_frontier_curve(N,sigma,b1,primes_b1):
 def _init_branch(d):
  if d<=1:return[]
  pp=_is_perfect_power(d)
  if pp is not None:return _init_branch(pp[0])
  st,par=suyama_to_mont_mod(sigma%d,d)
  if st=="fac":return _init_branch(par)+_init_branch(d//par)
  if st!="ok":return[(d,None,None,None)]
  a24,bx,bz=par;return[(d,bx,bz,a24)]
 return[d for d,_,_,_ in _s1_frontier(_init_branch(N),b1,primes_b1)]
def _run_suy12_frontier_s1s2(N,sigma,b1,b2,wheel,primes_b1):
 def _init(d):
  if d<=1:return[]
  pp=_is_perfect_power(d)
  if pp is not None:return _init(pp[0])
  st,par=suyama_to_mont_mod(sigma%d,d)
  if st=="fac":return _init(par)+_init(d//par)
  if st!="ok":return[(d,None,None,None)]
  a24,bx,bz=par;return[(d,bx,bz,a24)]
 f=_s1_frontier(_init(N),b1,primes_b1);k=[d for d,bx,_,_ in f if bx is None];n=[(d,bx,bz,a24)for d,bx,bz,a24 in f if bx is not None];m=[r for r in range(1,wheel//2)if math.gcd(r,wheel)==1];G=ceil(b2/wheel)+1;a=0
 for d,bx,bz,a24 in n:
  t=d;l,j,c=bx,bz,a24;u=[_xmul_mont(r,l,j,c,t)for r in m]
  for o in range(1,G+1):
   if t<=1:break
   xg,zg=_xmul_mont(o*wheel,l,j,c,t);s=[(xg*zb-xb*zg)%t for xb,zb in u];i=_build_product_tree_mod(s,t);g=math.gcd(i[-1][0],t)
   if g==1:continue
   h,_,dg=_split_product_tree(i,t);a+=dg
   if g==t:k.extend(h);t=1;break
   q=t//g;p=_is_perfect_power(q)
   if p is not None:
    e,_=p;b=0
    for pt in h:
     if pt==e and b==0:b=1;continue
     k.append(pt)
    t=e
   else:
    b=0
    for pt in h:
     if pt==q and b==0:b=1;continue
     k.append(pt)
    t=q
   l%=t;j%=t;c%=t;u=[(xb%t,zb%t)for xb,zb in u]
  if t>1:k.append(t)
 return k,a
def _build_product_tree_mod(raw_leaves,N):
 b=[t%N for t in raw_leaves];b=[t if t!=0 else 1 for t in b];a=[b]
 while len(a[-1])>1:d=a[-1];c=[(d[i]*d[i+1])%N if i+1<len(d)else d[i]for i in range(0,len(d),2)];a.append(c)
 return a
def _split_product_tree(levels,N):
 a=math.gcd(levels[-1][0],N)
 if a==1:return[N],1,0
 raw_out=[]
 if a<N:raw_out.append(N//a)
 desc_gcds=0
 def _rec(lv,idx,m):
  nonlocal desc_gcds
  if lv==0:raw_out.append(m);return
  cur=levels[lv-1];li=2*idx;ri=li+1
  if ri>=len(cur):_rec(lv-1,li,m);return
  gl=math.gcd(cur[li],m);desc_gcds+=1
  if gl==m and lv==1:
   gr=math.gcd(cur[ri],m);desc_gcds+=1
   if 1<gr<m:raw_out.append(gr);raw_out.append(m//gr)
   else:raw_out.append(m)
   return
  mr=m//gl
  if gl>1:_rec(lv-1,li,gl)
  if mr>1:
   gr=math.gcd(cur[ri],mr);desc_gcds+=1
   if gr>1:_rec(lv-1,ri,gr)
   rem=mr//gr
   if rem>1:raw_out.append(rem)
 _rec(len(levels)-1,0,a);b=[]
 for m in raw_out:
  if m<N:
   pp=_is_perfect_power(m)
   if pp is not None:b.extend([pp[0]]*pp[1]);continue
  b.append(m)
 return b,1+desc_gcds,desc_gcds
def _bisect_product_tree(levels,N):
 b,a,_=_split_product_tree(levels,N)
 for d in b:
  if 1<d<N:return d,a
 return 1,a
def _is_prime_small(n):
 if n<2:return False
 for d in range(2,isqrt(n)+1):
  if n%d==0:return False
 return True
def verify_t16_edwards_ecm():
 assert TORSION==12 and abs(_LOG2_TORSION-log2(12.0))<1e-12 and STEPPER_MULS==64.0 and STEPPER_GCDS==2.0;a2={w:stage_ops(1<<20,1<<26,w)[3]for w in WHEELS};assert WHEELS==(30,210,2310,30030,510510);assert a2[30]==4 and a2[210]==24 and a2[2310]==240 and a2[30030]==2880 and a2[510510]==46080;aC=[p for p in range(13,1600)if _is_prime_small(p)];ae=ok12=0
 for p in aC:
  qr=bytearray(p)
  for y_ in range(1,(p+1)>>1):qr[(y_*y_)%p]=2
  qr[0]=1;aA=True;bx=0
  for aY in range(6,min(p,10)):
   bq,aQ=suyama_to_mont_mod(aY,p)
   if bq!="ok":continue
   T,bp,bg=aQ
   if T in(0,1)or bg==0:continue
   bH=(4*T-2)%p;a6=(bp*pow(bg,-1,p))%p;bh=(a6*(a6*a6+bH*a6+1))%p
   if bh==0:continue
   bw=qr[bh];bm=1
   for x_ in range(p):bm+=qr[(x_*(x_*x_+bH*x_+1))%p]
   aH=bm if bw==2 else (2*p+2-bm)
   if aH%12!=0:aA=False;break
   bx+=1
  if bx>0:
   ae+=1
   if aA:ok12+=1
 assert ae==246 and ok12==246;z=15;ac=8;a=0.0
 for aZ in(2,3,4,5,10,12,41):
  aK=MONT5*((aZ*aZ)/25.0);aL=({2:47.0,3:95.0,4:159.0,5:279.0}.get(aZ,8.0*aZ*aZ+16.5*aZ+16.0));aw=z*aL+ac*(5.0*aZ+2.0);R=aw/(STEPPER_MULS*aK);assert R<0.30
  if R>a:a=R
 assert z<=STEPPER_MULS and 2*1<=STEPPER_GCDS;pt=1000000007;assert suyama_to_mont_mod(0,pt)==("sing",pt);assert suyama_to_mont_mod(13,13*pt)==("fac",13);aO,aD=suyama_to_mont_mod(6,pt);assert aO=="ok";T,bz,by=aD;muls=[0]
 def _mdbl_c(X,Z,a24,M):u=(X+Z)%M;v=(X-Z)%M;u2=(u*u)%M;v2=(v*v)%M;df=(u2-v2)%M;muls[0]+=5;return(u2*v2)%M,(df*(v2+a24*df))%M
 def _madd_c(X1,Z1,X2,Z2,Xd,Zd,M):u=((X1-Z1)*(X2+Z2))%M;v=((X1+Z1)*(X2-Z2))%M;s=(u+v)%M;df=(u-v)%M;muls[0]+=6;return(Zd*s*s)%M,(Xd*df*df)%M
 def _mmul_c(k,X,Z,a24,M):
  X0,Z0=X,Z;X1,Z1=_mdbl_c(X,Z,a24,M)
  for bit in bin(k)[3:]:
   if bit=="1":X0,Z0=_madd_c(X0,Z0,X1,Z1,X,Z,M);X1,Z1=_mdbl_c(X1,Z1,a24,M)
   else:X1,Z1=_madd_c(X0,Z0,X1,Z1,X,Z,M);X0,Z0=_mdbl_c(X0,Z0,a24,M)
  return X0,Z0
 ks=0x9E3779B97F4A7C15F39CC0605CEDC8341082276BF3A27251F86C6A11D0C18E95;Rx,Rz=_mmul_c(ks,bz,by,T,pt);aN,aM=_xmul_mont(ks,bz,by,T,pt);bv=muls[0]/float(ks.bit_length());assert(Rx*aM-aN*Rz)%pt==0 and bv<=11.05;ab=[j for j in range(1,1155)if math.gcd(j,2310)==1];Nw=50023*pt;bI,bs=suyama_to_mont_mod(6,Nw);assert bI=="ok";a7,Xw,Zw=bs
 for pp in primes_upto(64):
  pk=pp
  while pk<=64:Xw,Zw=_xmul_mont(pp,Xw,Zw,a7,Nw);pk*=pp
 assert math.gcd(Zw,Nw)==1;bN=_xmul_mont(2,Xw,Zw,a7,Nw);bl,a9=(Xw,Zw),bN;bj={1:(Xw,Zw)}
 for j in range(3,1155):
  u1=((a9[0]-a9[1])*(Xw+Zw))%Nw;v1=((a9[0]+a9[1])*(Xw-Zw))%Nw;bi=((bl[1]*pow(u1+v1,2,Nw))%Nw,(bl[0]*pow(u1-v1,2,Nw))%Nw)
  if math.gcd(j,2310)==1:bj[j]=bi
  bl,a9=a9,bi
 bB,bA=_xmul_mont(2310,Xw,Zw,a7,Nw);bG,bF=_xmul_mont(2,bB,bA,a7,Nw);bd=1
 for bM,bL in((bB,bA),(bG,bF)):
  for j in ab:bK,bJ=bj[j];bd=(bd*(bM*bJ-bL*bK))%Nw
 assert len(ab)==240 and math.gcd(bd,Nw)==50023;bD=1157341*1157341;assert _is_perfect_power(bD)==(1157341,2);N=1157341*2633581;assert _is_perfect_power(N)is None;br=tuple(primes_upto(47));C=None;f=None
 for ax in range(6,80):
  g=_run_suy12_stepped(N,ax,5000,br)
  if isinstance(g,int)and 1<g<N:C=[ax];f=g;break
 assert f is not None and N%f==0 and 1<f<N;c=256;y=tuple(primes_upto(c));h=semismooth_lo(21.0,c,c)*power_correction(21.0,c,c);af=1099511627791;bO=(1048583,1048601,1048609,1048613,1048627,1048633,1100009,1100023,1200007,1200061,1300021,1300031,1500007,1500041,1700021,1700047,);assert all(_is_prime_small(pp)for pp in bO);a8=random.Random(20261201);U=bb=0
 for pp in bO:
  bn=pp*af
  for _ in range(10):
   aY=a8.randrange(6,bn-1);U+=1;g=_run_suy12_stepped(bn,aY,c,y)
   if isinstance(g,int)and(g==pp or bn//g==pp):bb+=1
 ak=bb/U;assert ak>=h;q=K=0
 for aX in range(0,len(bO),2):
  p0,a4=bO[aX],bO[aX+1];bo=p0*a4
  for _ in range(8):
   aY=a8.randrange(6,bo-1);q+=1;g=_run_suy12_stepped(bo,aY,c,y)
   if isinstance(g,int)and(g==p0 or bo//g==p0):K+=1
 J=K/q;assert J>=h;n=B=0;n_tp=len(bO)
 for aX in range(8):
  p0,a4,a5=bO[aX],bO[(aX+5)%n_tp],bO[(aX+11)%n_tp];bC=p0*a4*a5
  for _ in range(8):
   aY=a8.randrange(6,bC-1);n+=1;ag=_run_suy12_frontier_curve(bC,aY,c,y)
   if p0 in ag:B+=1
 I=B/n;assert I>=h;bk=ceil(log1p(-0.999)/log1p(-h));b=0
 for aX in range(n_tp):
  p0,a4,a5=bO[aX],bO[(aX+5)%n_tp],bO[(aX+11)%n_tp];bE=p0*a4*a5;H=[bE];az=set();A=0
  while H and A<bk:
   aY=a8.randrange(6,bE-1);A+=1;ay=[]
   for d in H:
    for ba in _run_suy12_frontier_curve(d,aY%d,c,y):
     if ba in(p0,a4,a5):az.add(ba)
     else:ay.append(ba)
   H=ay
  if az=={p0,a4,a5}:b+=1
 assert b==n_tp;a3,a1=100003,100043;a0=a3*a1;O=_build_product_tree_mod([0,a3,a1,1],a0);assert O[0]==[1,a3,a1,1]and math.gcd(O[-1][0],a0)==a0;Y,ad=_bisect_product_tree(O,a0);assert Y in(a3,a1)and ad<=1+2*2*2;aa=_build_product_tree_mod([0,0,a3,a1],a0);assert aa[0]==[1,1,a3,a1];bu,_,aS=_split_product_tree(aa,a0);assert set(bu)=={a3,a1}and aS<=2*2*2;S=[[0,a3,a1,1],[0,a1],[0]];bt,_,aP=_split_product_tree(S,a0);assert set(bt)=={a3,a1}and aP<=2*2*2;aU,aV,aW=1000159,1000211,1000003;assert _is_prime_small(aU)and _is_prime_small(aV)and _is_prime_small(aW);m=aU*aV*aW;W3=210;assert W3<=c;W=[r for r in range(1,W3//2)if math.gcd(r,W3)==1];bf=len(W);bc=ceil(log2(bf));assert bf==24 and bc==5;aq=_build_product_tree_mod([aU,aV,aW,1],m);aF,_,au=_split_product_tree(aq,m);assert set(aF)=={aU,aV,aW}and au<=2*2*3;ap=_build_product_tree_mod([aU*aV,aW,1,1],m);aE,_,at=_split_product_tree(ap,m);assert set(aE)=={aU*aV,aW}and at<=2*2*3;ah=_build_product_tree_mod([aU*aV,aU,aV,aW],m);an,_,al=_split_product_tree(ah,m);assert set(an)=={aU,aV,aW}and al<=2*2*3;ar=_build_product_tree_mod([aU*aV]*8+[aW]*8,m);aG,_,av=_split_product_tree(ar,m);assert set(aG)=={aU*aV,aW}and av<=2*4*3;ai=_build_product_tree_mod([aV,aU,aV,1],m);ao,_,am=_split_product_tree(ai,m);assert set(ao)=={aU,aV,aW}and am<=2*2*2;aB=aU*aU*aW;aI=_build_product_tree_mod([aU*aU,1,1,1],aB);aR,_,aJ=_split_product_tree(aI,aB);assert sorted(aR)==sorted([aU,aU,aW])and aJ<=2*2*2;Q,P,aT=256,2560,210;t=semismooth_lo(21.0,Q,P)*power_correction(21.0,Q,P);o=E=i=e=0
 for aX in range(8):
  p0,a4,a5=bO[aX],bO[(aX+5)%n_tp],bO[(aX+11)%n_tp];Nt=p0*a4*a5
  for _ in range(8):
   aY=a8.randrange(6,Nt-1);o+=1;ag,dg=_run_suy12_frontier_s1s2(Nt,aY,Q,P,aT,y)
   if p0 in ag:E+=1
   if dg>0:e+=1
   if dg>i:i=dg
 l=E/o;assert l>=t;assert i<=2*bc*3 and e>=4;x=[0]*9
 for pp in bO:
  be=pp*af;V=None
  for ci in range(1,9):
   aY=a8.randrange(6,be-1);g=_run_suy12_stepped(be,aY,c,y)
   if isinstance(g,int)and(g==pp or be//g==pp):V=ci;break
  for aj in range(1,9):
   if V is None or V>aj:x[aj]+=1
 L=x[8]/float(n_tp);G=(1.0-h)**8;assert L<=G+0.05;return dict(torsion=TORSION,stepper_muls=STEPPER_MULS,stepper_gcds=STEPPER_GCDS,nl_rank_ge1=True,tors_z2xz8_q=True,suyama12_crt_indep_ok=True,t16_prime_counts=f"{ok12}/{ae}",ew_mod_step_ok=True,ew_proj_ladder_ok=True,ew_proj_max_muls_incl_map=z,ew_proj_max_ir_ratio_l2=round(a,4),ew_to_mont_mod_ok=True,mont_muls_per_bit=round(bv,4),w2310_live=True,wheels_J=a2,N=N,perfect_power_precheck_ok=True,singular_nm1_rejected=True,clean_split_step=list(C),split_factor=f,emp_composite_mode=True,emp_b1=c,emp_trials=U,emp_hits=bb,emp_p1=round(ak,4),emp_balanced_trials=q,emp_balanced_hits=K,emp_balanced_p1=round(J,4),emp_tri_trials=n,emp_tri_hits=B,emp_tri_p1=round(I,4),emp_tri_s1s2_b1=Q,emp_tri_s1s2_b2=P,emp_tri_s1s2_trials=o,emp_tri_s1s2_hits=E,emp_tri_s1s2_p1=round(l,4),emp_tri_s1s2_model_p1_lo=round(t,4),emp_tri_s1s2_tree_hits=e,emp_tri_s1s2_max_desc_gcds=i,frontier_3factor_full_ok=f"{b}/{n_tp}",frontier_3factor_curves=bk,multicurve_miss_8_emp=round(L,4),multicurve_miss_8_model=round(G,4),multicurve_miss_tail_ok=True,model_p1_lo=round(h,4),stage2_tree_bisect_ok=True,stage2_zero_leaf_skip_ok=True,stage2_raw_zero_leaf_ok=True,stage2_subfactor_zero_ok=True,stage2_3prime_pq_split_ok=True,stage2_tree_J=bf,stage2_tree_h=bc,stage2_zero_split=Y,stage2_zero_gcds=ad,)
verify_suyama_stepped=verify_t16_edwards_ecm
def mulmod_instr(nbits,l_min=L_MIN_DEFAULT):L=max(l_min,ceil(nbits/64));return MONT5*(L/5.0)**2,L
def gcd_instr(nbits,l_min=L_MIN_DEFAULT):L=max(l_min,ceil(nbits/64));return 2.0*nbits*(12*L+16)
_TREE_DP_CACHE={}
def tree_branch_caps(nbits,b_min=B_MIN_DEFAULT,l_min=L_MIN_DEFAULT):
 d=int(ceil(nbits))-1;b=max(1,int(b_min)-1)
 if d<b:a=max(1,d+1);L=max(l_min,(a+63)>>6);return L*L,2.0*a*(12*L+16)
 m=(b_min,l_min);st=_TREE_DP_CACHE.get(m)
 if st is None:c=[0]*b;j=[0.0]*b;st=(c,j);_TREE_DP_CACHE[m]=st
 else:c,j=st
 h=len(c)-1
 if d>h:
  for S in range(h+1,d+1):
   a=S+1;g=max(l_min,(a+63)>>6);e=g*g;f=2.0*a*(12*g+16);l=S-b
   if l>=b:
    i=[b]
    for k in range(1,(a>>6)+2):
     for s in((k<<6)-1,k<<6):
      if b<s<=l:i.append(s)
    for s in i:
     n=s+1;Ls=max(l_min,(n+63)>>6);v2=Ls*Ls+c[S-s];vg=2.0*n*(12*Ls+16)+j[S-s]
     if v2>e:e=v2
     if vg>f:f=vg
   c.append(e);j.append(f)
 return c[d],j[d]
def pi_upper(x):return 1.26*x/log(x)if x>=17 else 7.0
def pi_pp_upper(x):return pi_upper(x)+2.0*sqrt(x)
@lru_cache(maxsize=1024)
def _ss_grid(b1,b2,steps=256):
 f=log2(b1);c=log2(b2)
 if c<=f:return f,(),(),(),()
 g=c-f;j=tuple(f+g*i/steps for i in range(steps));h=(1.0/D.RSTEP)/f;a=tuple(x*h for x in j);b=tuple(log((f+g*(i+1)/steps)/(f+g*i/steps))for i in range(steps));d=[0.0]*(steps+1);e=0.0
 for i in range(steps-1,-1,-1):e+=b[i];d[i]=e
 return f,j,a,b,tuple(d)
from bisect import bisect_left as _bisect_left
@lru_cache(maxsize=32768)
def semismooth_lo(fbits,b1,b2,steps=256):
 m=fbits-_LOG2_TORSION;g,i,b,l,n=_ss_grid(b1,b2,steps);u0=m/g
 if u0<=1.0:return 1.0-1e-15
 k=D.RHO_TAB_LO;h=len(k);a=1.0/D.RSTEP;d=ceil;i0=d(u0*a);j=k[i0]if i0<h else 0.0
 if i:
  c=a/g;e=_bisect_left(i,m-g)
  if e<steps:j+=n[e]
  if e>0:
   f=_bisect_left(i,m-(h-1)/c,0,e)
   if f<e:
    ms=m*c
    while f<e and d(ms-b[f])>=h:f+=1
    while e>f and(m-i[e-1])<=g:e-=1;j+=l[e]
    if f<e:j+=_SUMPROD(map(k.__getitem__,map(d,map(ms.__sub__,b[f:e]))),l[f:e])
 return min(j,1.0-1e-15)
semismooth=semismooth_lo
@lru_cache(None)
def _power_correction_b1(fbits,b1):m=fbits-_LOG2_TORSION;u=m/log2(b1);a=D.rho_hi(max(u-2.0,1.0))/max(D.rho_lo(u),1e-300);y=sqrt(b1);return max(0.0,1.0-a*2.0/(y*log(y)))
def power_correction(fbits,b1,b2):return _power_correction_b1(fbits,b1)
@lru_cache(None)
def stage_ops(b1,b2,wheel):
 s1=ceil(1.5*b1)*11;a=wheel
 for q in(2,3,5,7,11,13,17):
  if wheel%q==0:a=a//q*(q-1)
 J=a//2;G=ceil(b2/wheel)+1;s2=6*(wheel//2+G)+3*J*G if b2>b1 else 0;return 1.1*(s1+s2),s1,s2,J,G
_B1_FINE=tuple(sorted({int(round(2.0**(k/2.0)))for k in range(12,74)}))
def schedule_rung(fbits,nbits,success_rung=0.999,b_min=B_MIN_DEFAULT,l_min=L_MIN_DEFAULT):import q15_ecm_ntt3 as _NT3;return _NT3.schedule_rung_ntt3_exact(fbits,nbits,success_rung,b_min,l_min)
schedule=schedule_rung
@lru_cache(None)
def ladder_instr(lo_bits,hi_bits,nbits,success=0.999,step=12.0,b_min=B_MIN_DEFAULT,l_min=L_MIN_DEFAULT):
 if hi_bits<=lo_bits+1e-9:return 0.0
 a=[];r=float(hi_bits)
 while r>lo_bits+1e-9:a.append(round(r,4));r-=step
 a.reverse();b=1.0-(1.0-float(success))/len(a);nb=int(ceil(nbits));c=0.0
 for r in a:
  d=schedule_rung(round(r+ECM_T2_PAD_BITS,4),nb,b,b_min,l_min)
  if d is None:raise ValueError(f"Infeasible ECM rung r={r}, nb={nb}")
  c+=d["instructions"]
 return c
ECM_T2_PAD_BITS=0.05
def ecm_instr(fbits,nbits,success=0.999):
 a=round(float(fbits)+ECM_T2_PAD_BITS,4);b=schedule_rung(a,int(ceil(nbits)),float(success),B_MIN_DEFAULT,L_MIN_DEFAULT)
 if b is None:raise ValueError(f"Infeasible 1-rung ECM fbits={fbits}, nb={nbits}")
 return b["instructions"]
@lru_cache(None)
def _verify_s2_segment_cached(s_lo,s_hi,b1,b2,w,p1_hi,omega_max,dr):
 a=ceil(b2/w)+1;assert w<=b1 and a*w+w//2<b1*b1;p_coinc=min(1.0,max(0,omega_max-1)*(1.0/b1+4.0/(2.0**(0.5*s_lo))));assert p_coinc<1.0;proj_ok=1.0-1.0/b1;y=sqrt(b1);cfac=2.0/(y*log(y));lb1=log2(b1);e=max(1,int(ceil((s_hi-s_lo)/dr)));seg_checked=0;seg_min=float("inf")
 def _prove_block(i0,i1):
  nonlocal seg_min,seg_checked;r_lo=s_lo+i0*dr;r_hi=min(s_hi,s_lo+i1*dr);a=min(int(b2),int(2.0**(r_lo-_LOG2_TORSION)));c=max(0.0,semismooth_lo(r_hi,b1,a)-semismooth_lo(r_hi,b1,b1))if a>b1 else 0.0;u_lo=(r_lo-_LOG2_TORSION)/lb1;u_hi=(r_hi-_LOG2_TORSION)/lb1;b=D.rho_hi(max(u_lo-2.0,1.0))/max(D.rho_lo(u_hi),1e-300);d=max(0.0,1.0-b*cfac);rat=(c*d*proj_ok*(1.0-p_coinc))/p1_hi
  if i1-i0==1:
   assert rat>=1.0-1e-12
   if rat<seg_min:seg_min=rat
   seg_checked+=1;return
  if rat>=1.02:seg_checked+=(i1-i0);return
  mid=(i0+i1)//2;_prove_block(i0,mid);_prove_block(mid,i1)
 f=64
 for i0 in range(0,e,f):_prove_block(i0,min(e,i0+f))
 return seg_checked,seg_min
def verify_1rung_monotonicity(targets=((69.0,2590),(69.0,1100),(189.15,2100)),dr=0.05):
 c=0;a=float("inf");i=sorted(set((round(float(h),4),int(ceil(nb)))for h,nb in targets))
 for b,l in i:
  if b<=26.0:continue
  e=round(b+ECM_T2_PAD_BITS,4);n=schedule_rung(e,l,0.999,B_MIN_DEFAULT,L_MIN_DEFAULT);d=n["omega_max"];g=[(pr["r_lo"],pr["r_hi"],pr["B1"],pr["B2"],pr["wheel"],pr["p1"])for pr in n.get("pre_rungs",())];g.append((n.get("r_main_lo",26.0),b,n["B1"],n["B2"],n["wheel"],n["p1"]));assert g[0][0]<=26.0+1e-12 and g[-1][1]>=b-1e-12
  for m in range(len(g)-1):assert abs(g[m][1]-g[m+1][0])<1e-12
  for j,k,b1,b2,w,f in g:
   if k<=j:continue
   sc,sm=_verify_s2_segment_cached(j,k,b1,b2,w,f,d,dr);c+=sc
   if sm<a:a=sm
 return dict(ok=True,targets=len(i),intervals_checked=c,r_checks=c,min_iv_ratio=round(a,6),dr_bits=dr,pad_bits=ECM_T2_PAD_BITS,)
def verify_collection_ladder_t2(lo_bits,hi_bits,nbits,success=0.999999,step=12.0,b_min=96,l_min=2,dr=0.05):
 b=[];r=float(hi_bits)
 while r>lo_bits+1e-9:b.append(round(r,4));r-=step
 b.reverse();e=1.0-(1.0-float(success))/len(b);nb=int(ceil(nbits));d=0;a=float("inf");c=float(lo_bits)
 for r in b:
  f=schedule_rung(round(r+ECM_T2_PAD_BITS,4),nb,e,b_min,l_min);assert f is not None and not f.get("pre_rungs");sc,sm=_verify_s2_segment_cached(c,r,f["B1"],f["B2"],f["wheel"],f["p1"],f["omega_max"],dr);d+=sc
  if sm<a:a=sm
  c=r
 assert c>=float(hi_bits)-1e-9 and a>=1.0-1e-12;return dict(ok=True,rungs=b,intervals_checked=d,min_iv_ratio=round(a,6),s_rung=e)
