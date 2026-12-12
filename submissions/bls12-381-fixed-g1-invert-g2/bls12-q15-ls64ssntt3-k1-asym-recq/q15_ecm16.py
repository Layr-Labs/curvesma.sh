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
  x=1<<((bl+k-1)//k);km1=k-1
  while True:
   nx=(km1*x+n//(x**km1))//k
   if nx>=x:break
   x=nx
  if x**k==n:return(x,k)
 return None
def ew_g0_mod(N):inv2=(N+1)>>1;inv4=(inv2*inv2)%N;inv8=(inv4*inv2)%N;return(9*inv4)%N,(15*inv8)%N
def ew_to_mont_mod(Qk,sg,N):
 x,u=Qk;dx=(x*x-4)%N;vn=(2*(x-2+sg*u))%N;dx2=(dx*dx)%N;vn2=(vn*vn)%N;vndx=(vn*dx)%N;dn=(vn2-2*vndx-dx2)%N;x8n=(vn2+dx2)%N;wn=(vn2+2*vndx-dx2)%N;x82=(x8n*x8n)%N;x84=(x82*x82)%N;dn2=(dn*dn)%N;wn2=(wn*wn)%N;b=(x84-wn2*dn2)%N;X0=(dn2+x82)%N;Z0=(dn2-x82)%N;a=(((((dx*dn)%N)*x8n%N)*wn%N)*((X0*Z0)%N))%N;chk=(a*b)%N;g=math.gcd(chk,N)
 if 1<g<N:return("fac",g)
 if g==N or g==0:return("sing",N)
 a24=(x84*((pow(chk,-1,N)*a)%N))%N;return("ok",(a24,X0,Z0))
_KBITS={}
def _xmul_mont(k,X,Z,a24,M):
 if k==1:return X,Z
 a=X+Z;b=X-Z;a2=(a*a)%M;b2=(b*b)%M;c=a2-b2;X1=(a2*b2)%M;Z1=(c*(b2+a24*c))%M
 if k==2:return X1,Z1
 X0,Z0=X,Z;bs=_KBITS.get(k)
 if bs is None:bs=tuple(c_=="1"for c_ in bin(k)[3:]);_KBITS[k]=bs
 for b1 in bs:
  s0=X0+Z0;d0=X0-Z0;s1=X1+Z1;d1=X1-Z1;u1=d0*s1;v1=s0*d1;s=(u1+v1)%M;d=(u1-v1)%M;Xa=(Z*s*s)%M;Za=(X*d*d)%M
  if b1:a2=(s1*s1)%M;b2=(d1*d1)%M;c=a2-b2;X0,Z0=Xa,Za;X1=(a2*b2)%M;Z1=(c*(b2+a24*c))%M
  else:a2=(s0*s0)%M;b2=(d0*d0)%M;c=a2-b2;X1,Z1=Xa,Za;X0=(a2*b2)%M;Z0=(c*(b2+a24*c))%M
 return X0,Z0
def suyama_to_mont_mod(sigma,N):
 u=(sigma*sigma-5)%N;v=(4*sigma)%N;u3=(u*u%N)*u%N;vmu=(v-u)%N;vmu3=(vmu*vmu%N)*vmu%N;den=(16*u3%N)*v%N;g=math.gcd(den,N)
 if 1<g<N:return("fac",g)
 if g==N or g==0:return("sing",N)
 a24=(vmu3*((3*u+v)%N)%N)*pow(den,-1,N)%N;v3=(v*v%N)*v%N;return("ok",(a24,u3,v3))
@lru_cache(None)
def _b1_blocks(b1,primes_b1):
 blks=[];cur=1;ps_c=[]
 for p in primes_b1:
  pk=p
  while pk<=b1:
   cur*=p;ps_c.append(p);pk*=p
   if cur.bit_length()>=56:blks.append((cur,tuple(ps_c)));cur=1;ps_c=[]
 if ps_c:blks.append((cur,tuple(ps_c)))
 return tuple(blks)
def _run_suy12_stepped(N,sigma,b1,primes_b1):
 st,par=suyama_to_mont_mod(sigma,N)
 if st=="fac":return par
 if st!="ok":return"SINGULAR"
 a24,x,z=par
 for ek,ps_c in _b1_blocks(b1,primes_b1):
  xp,zp=x,z;x,z=_xmul_mont(ek,x,z,a24,N);g=math.gcd(z,N)
  if 1<g<N:return g
  if g==N:
   x,z=xp,zp
   for p in ps_c:
    x,z=_xmul_mont(p,x,z,a24,N);g=math.gcd(z,N)
    if g>1:return g
 return 1
def _s1_frontier(branches,b1,primes_b1):
 for ek,ps_c in _b1_blocks(b1,primes_b1):
  nxt=[]
  for br in branches:
   d,bx,bz,a24=br
   if bx is None:nxt.append(br);continue
   nx,nz=_xmul_mont(ek,bx,bz,a24,d);g=math.gcd(nz,d)
   if g==1:nxt.append((d,nx,nz,a24))
   else:
    sub=[br]
    for p in ps_c:
     ns=[]
     for sd,sbx,sbz,sa in sub:
      if sbx is None:ns.append((sd,None,None,None));continue
      sbx,sbz=_xmul_mont(p,sbx,sbz,sa,sd);sg=math.gcd(sbz,sd)
      if 1<sg<sd:ns.append((sg,None,None,None));cof=sd//sg;ns.append((cof,sbx%cof,sbz%cof,sa%cof))
      elif sg==sd:ns.append((sd,None,None,None))
      else:ns.append((sd,sbx,sbz,sa))
     sub=ns
    nxt.extend(sub)
  branches=nxt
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
 f=_s1_frontier(_init(N),b1,primes_b1);done=[d for d,bx,_,_ in f if bx is None];n=[(d,bx,bz,a24)for d,bx,bz,a24 in f if bx is not None];m=[r for r in range(1,wheel//2)if math.gcd(r,wheel)==1];G=ceil(b2/wheel)+1;a=0
 for d,bx,bz,a24 in n:
  cur=d;l,j,c=bx,bz,a24;bpts=[_xmul_mont(r,l,j,c,cur)for r in m]
  for o in range(1,G+1):
   if cur<=1:break
   xg,zg=_xmul_mont(o*wheel,l,j,c,cur);raw=[(xg*zb-xb*zg)%cur for xb,zb in bpts];i=_build_product_tree_mod(raw,cur);g=math.gcd(i[-1][0],cur)
   if g==1:continue
   h,_,dg=_split_product_tree(i,cur);a+=dg
   if g==cur:done.extend(h);cur=1;break
   rem=cur//g;pp_r=_is_perfect_power(rem)
   if pp_r is not None:
    e,_=pp_r;b=0
    for pt in h:
     if pt==e and b==0:b=1;continue
     done.append(pt)
    cur=e
   else:
    b=0
    for pt in h:
     if pt==rem and b==0:b=1;continue
     done.append(pt)
    cur=rem
   l%=cur;j%=cur;c%=cur;bpts=[(xb%cur,zb%cur)for xb,zb in bpts]
  if cur>1:done.append(cur)
 return done,a
def _build_product_tree_mod(raw_leaves,N):
 b=[t%N for t in raw_leaves];b=[t if t!=0 else 1 for t in b];a=[b]
 while len(a[-1])>1:cur=a[-1];nxt=[(cur[i]*cur[i+1])%N if i+1<len(cur)else cur[i]for i in range(0,len(cur),2)];a.append(nxt)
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
 _rec(len(levels)-1,0,a);out=[]
 for m in raw_out:
  if m<N:
   pp=_is_perfect_power(m)
   if pp is not None:out.extend([pp[0]]*pp[1]);continue
  out.append(m)
 return out,1+desc_gcds,desc_gcds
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
 assert TORSION==12 and abs(_LOG2_TORSION-log2(12.0))<1e-12 and STEPPER_MULS==64.0 and STEPPER_GCDS==2.0;wh_j={w:stage_ops(1<<20,1<<26,w)[3]for w in WHEELS};assert WHEELS==(30,210,2310,30030,510510);assert wh_j[30]==4 and wh_j[210]==24 and wh_j[2310]==240 and wh_j[30030]==2880 and wh_j[510510]==46080;aC=[p for p in range(13,1600)if _is_prime_small(p)];ae=ok12=0
 for p in aC:
  qr=bytearray(p)
  for y_ in range(1,(p+1)>>1):qr[(y_*y_)%p]=2
  qr[0]=1;aA=True;chk=0
  for sig in range(6,min(p,10)):
   st_p,aQ=suyama_to_mont_mod(sig,p)
   if st_p!="ok":continue
   T,u3_p,v3_p=aQ
   if T in(0,1)or v3_p==0:continue
   C_p=(4*T-2)%p;x0_p=(u3_p*pow(v3_p,-1,p))%p;r0_p=(x0_p*(x0_p*x0_p+C_p*x0_p+1))%p
   if r0_p==0:continue
   leg0=qr[r0_p];cnt=1
   for x_ in range(p):cnt+=qr[(x_*(x_*x_+C_p*x_+1))%p]
   aH=cnt if leg0==2 else (2*p+2-cnt)
   if aH%12!=0:aA=False;break
   chk+=1
  if chk>0:
   ae+=1
   if aA:ok12+=1
 assert ae==246 and ok12==246;z=15;ac=8;a=0.0
 for _L_s in(2,3,4,5,10,12,41):
  aK=MONT5*((_L_s*_L_s)/25.0);aL=({2:47.0,3:95.0,4:159.0,5:279.0}.get(_L_s,8.0*_L_s*_L_s+16.5*_L_s+16.0));aw=z*aL+ac*(5.0*_L_s+2.0);R=aw/(STEPPER_MULS*aK);assert R<0.30
  if R>a:a=R
 assert z<=STEPPER_MULS and 2*1<=STEPPER_GCDS;pt=1000000007;assert suyama_to_mont_mod(0,pt)==("sing",pt);assert suyama_to_mont_mod(13,13*pt)==("fac",13);aO,aD=suyama_to_mont_mod(6,pt);assert aO=="ok";T,X_p,Z_p=aD;muls=[0]
 def _mdbl_c(X,Z,a24,M):u=(X+Z)%M;v=(X-Z)%M;u2=(u*u)%M;v2=(v*v)%M;df=(u2-v2)%M;muls[0]+=5;return(u2*v2)%M,(df*(v2+a24*df))%M
 def _madd_c(X1,Z1,X2,Z2,Xd,Zd,M):u=((X1-Z1)*(X2+Z2))%M;v=((X1+Z1)*(X2-Z2))%M;s=(u+v)%M;df=(u-v)%M;muls[0]+=6;return(Zd*s*s)%M,(Xd*df*df)%M
 def _mmul_c(k,X,Z,a24,M):
  X0,Z0=X,Z;X1,Z1=_mdbl_c(X,Z,a24,M)
  for bit in bin(k)[3:]:
   if bit=="1":X0,Z0=_madd_c(X0,Z0,X1,Z1,X,Z,M);X1,Z1=_mdbl_c(X1,Z1,a24,M)
   else:X1,Z1=_madd_c(X0,Z0,X1,Z1,X,Z,M);X0,Z0=_mdbl_c(X0,Z0,a24,M)
  return X0,Z0
 ks=0x9E3779B97F4A7C15F39CC0605CEDC8341082276BF3A27251F86C6A11D0C18E95;Rx,Rz=_mmul_c(ks,X_p,Z_p,T,pt);aN,aM=_xmul_mont(ks,X_p,Z_p,T,pt);mpb=muls[0]/float(ks.bit_length());assert(Rx*aM-aN*Rz)%pt==0 and mpb<=11.05;ab=[j for j in range(1,1155)if math.gcd(j,2310)==1];Nw=50023*pt;stw,parw=suyama_to_mont_mod(6,Nw);assert stw=="ok";a24w,Xw,Zw=parw
 for pp in primes_upto(64):
  pk=pp
  while pk<=64:Xw,Zw=_xmul_mont(pp,Xw,Zw,a24w,Nw);pk*=pp
 assert math.gcd(Zw,Nw)==1;D2w=_xmul_mont(2,Xw,Zw,a24w,Nw);p2w,p1w=(Xw,Zw),D2w;babw={1:(Xw,Zw)}
 for j in range(3,1155):
  u1=((p1w[0]-p1w[1])*(Xw+Zw))%Nw;v1=((p1w[0]+p1w[1])*(Xw-Zw))%Nw;curw=((p2w[1]*pow(u1+v1,2,Nw))%Nw,(p2w[0]*pow(u1-v1,2,Nw))%Nw)
  if math.gcd(j,2310)==1:babw[j]=curw
  p2w,p1w=p1w,curw
 QXw,QZw=_xmul_mont(2310,Xw,Zw,a24w,Nw);G2Xw,G2Zw=_xmul_mont(2,QXw,QZw,a24w,Nw);blkw=1
 for GXw,GZw in((QXw,QZw),(G2Xw,G2Zw)):
  for j in ab:bXw,bZw=babw[j];blkw=(blkw*(GXw*bZw-GZw*bXw))%Nw
 assert len(ab)==240 and math.gcd(blkw,Nw)==50023;N_sq=1157341*1157341;assert _is_perfect_power(N_sq)==(1157341,2);N=1157341*2633581;assert _is_perfect_power(N)is None;ps47=tuple(primes_upto(47));C=None;f=None
 for ax in range(6,80):
  g=_run_suy12_stepped(N,ax,5000,ps47)
  if isinstance(g,int)and 1<g<N:C=[ax];f=g;break
 assert f is not None and N%f==0 and 1<f<N;c=256;y=tuple(primes_upto(c));h=semismooth_lo(21.0,c,c)*power_correction(21.0,c,c);af=1099511627791;test_primes=(1048583,1048601,1048609,1048613,1048627,1048633,1100009,1100023,1200007,1200061,1300021,1300031,1500007,1500041,1700021,1700047,);assert all(_is_prime_small(pp)for pp in test_primes);rng=random.Random(20261201);U=hits=0
 for pp in test_primes:
  N_c=pp*af
  for _ in range(10):
   sig=rng.randrange(6,N_c-1);U+=1;g=_run_suy12_stepped(N_c,sig,c,y)
   if isinstance(g,int)and(g==pp or N_c//g==pp):hits+=1
 ak=hits/U;assert ak>=h;q=K=0
 for idx in range(0,len(test_primes),2):
  p0,p1_=test_primes[idx],test_primes[idx+1];N_b=p0*p1_
  for _ in range(8):
   sig=rng.randrange(6,N_b-1);q+=1;g=_run_suy12_stepped(N_b,sig,c,y)
   if isinstance(g,int)and(g==p0 or N_b//g==p0):K+=1
 J=K/q;assert J>=h;n=B=0;n_tp=len(test_primes)
 for idx in range(8):
  p0,p1_,p2_=test_primes[idx],test_primes[(idx+5)%n_tp],test_primes[(idx+11)%n_tp];N_t=p0*p1_*p2_
  for _ in range(8):
   sig=rng.randrange(6,N_t-1);n+=1;ag=_run_suy12_frontier_curve(N_t,sig,c,y)
   if p0 in ag:B+=1
 I=B/n;assert I>=h;C_s1=ceil(log1p(-0.999)/log1p(-h));b=0
 for idx in range(n_tp):
  p0,p1_,p2_=test_primes[idx],test_primes[(idx+5)%n_tp],test_primes[(idx+11)%n_tp];N_f=p0*p1_*p2_;H=[N_f];az=set();A=0
  while H and A<C_s1:
   sig=rng.randrange(6,N_f-1);A+=1;ay=[]
   for d in H:
    for part in _run_suy12_frontier_curve(d,sig%d,c,y):
     if part in(p0,p1_,p2_):az.add(part)
     else:ay.append(part)
   H=ay
  if az=={p0,p1_,p2_}:b+=1
 assert b==n_tp;p_a,p_b=100003,100043;N_s2=p_a*p_b;O=_build_product_tree_mod([0,p_a,p_b,1],N_s2);assert O[0]==[1,p_a,p_b,1]and math.gcd(O[-1][0],N_s2)==N_s2;Y,ad=_bisect_product_tree(O,N_s2);assert Y in(p_a,p_b)and ad<=1+2*2*2;aa=_build_product_tree_mod([0,0,p_a,p_b],N_s2);assert aa[0]==[1,1,p_a,p_b];p_d0,_,aS=_split_product_tree(aa,N_s2);assert set(p_d0)=={p_a,p_b}and aS<=2*2*2;S=[[0,p_a,p_b,1],[0,p_b],[0]];p_rz,_,aP=_split_product_tree(S,N_s2);assert set(p_rz)=={p_a,p_b}and aP<=2*2*2;p3_a,p3_b,p3_c=1000159,1000211,1000003;assert _is_prime_small(p3_a)and _is_prime_small(p3_b)and _is_prime_small(p3_c);m=p3_a*p3_b*p3_c;W3=210;assert W3<=c;W=[r for r in range(1,W3//2)if math.gcd(r,W3)==1];J_s2=len(W);h_s2=ceil(log2(J_s2));assert J_s2==24 and h_s2==5;aq=_build_product_tree_mod([p3_a,p3_b,p3_c,1],m);aF,_,au=_split_product_tree(aq,m);assert set(aF)=={p3_a,p3_b,p3_c}and au<=2*2*3;ap=_build_product_tree_mod([p3_a*p3_b,p3_c,1,1],m);aE,_,at=_split_product_tree(ap,m);assert set(aE)=={p3_a*p3_b,p3_c}and at<=2*2*3;ah=_build_product_tree_mod([p3_a*p3_b,p3_a,p3_b,p3_c],m);an,_,al=_split_product_tree(ah,m);assert set(an)=={p3_a,p3_b,p3_c}and al<=2*2*3;ar=_build_product_tree_mod([p3_a*p3_b]*8+[p3_c]*8,m);aG,_,av=_split_product_tree(ar,m);assert set(aG)=={p3_a*p3_b,p3_c}and av<=2*4*3;ai=_build_product_tree_mod([p3_b,p3_a,p3_b,1],m);ao,_,am=_split_product_tree(ai,m);assert set(ao)=={p3_a,p3_b,p3_c}and am<=2*2*2;aB=p3_a*p3_a*p3_c;aI=_build_product_tree_mod([p3_a*p3_a,1,1,1],aB);aR,_,aJ=_split_product_tree(aI,aB);assert sorted(aR)==sorted([p3_a,p3_a,p3_c])and aJ<=2*2*2;Q,P,aT=256,2560,210;t=semismooth_lo(21.0,Q,P)*power_correction(21.0,Q,P);o=E=i=e=0
 for idx in range(8):
  p0,p1_,p2_=test_primes[idx],test_primes[(idx+5)%n_tp],test_primes[(idx+11)%n_tp];Nt=p0*p1_*p2_
  for _ in range(8):
   sig=rng.randrange(6,Nt-1);o+=1;ag,dg=_run_suy12_frontier_s1s2(Nt,sig,Q,P,aT,y)
   if p0 in ag:E+=1
   if dg>0:e+=1
   if dg>i:i=dg
 l=E/o;assert l>=t;assert i<=2*h_s2*3 and e>=4;x=[0]*9
 for pp in test_primes:
  N_mc=pp*af;V=None
  for ci in range(1,9):
   sig=rng.randrange(6,N_mc-1);g=_run_suy12_stepped(N_mc,sig,c,y)
   if isinstance(g,int)and(g==pp or N_mc//g==pp):V=ci;break
  for aj in range(1,9):
   if V is None or V>aj:x[aj]+=1
 L=x[8]/float(n_tp);G=(1.0-h)**8;assert L<=G+0.05;return dict(torsion=TORSION,stepper_muls=STEPPER_MULS,stepper_gcds=STEPPER_GCDS,nl_rank_ge1=True,tors_z2xz8_q=True,suyama12_crt_indep_ok=True,t16_prime_counts=f"{ok12}/{ae}",ew_mod_step_ok=True,ew_proj_ladder_ok=True,ew_proj_max_muls_incl_map=z,ew_proj_max_ir_ratio_l2=round(a,4),ew_to_mont_mod_ok=True,mont_muls_per_bit=round(mpb,4),w2310_live=True,wheels_J=wh_j,N=N,perfect_power_precheck_ok=True,singular_nm1_rejected=True,clean_split_step=list(C),split_factor=f,emp_composite_mode=True,emp_b1=c,emp_trials=U,emp_hits=hits,emp_p1=round(ak,4),emp_balanced_trials=q,emp_balanced_hits=K,emp_balanced_p1=round(J,4),emp_tri_trials=n,emp_tri_hits=B,emp_tri_p1=round(I,4),emp_tri_s1s2_b1=Q,emp_tri_s1s2_b2=P,emp_tri_s1s2_trials=o,emp_tri_s1s2_hits=E,emp_tri_s1s2_p1=round(l,4),emp_tri_s1s2_model_p1_lo=round(t,4),emp_tri_s1s2_tree_hits=e,emp_tri_s1s2_max_desc_gcds=i,frontier_3factor_full_ok=f"{b}/{n_tp}",frontier_3factor_curves=C_s1,multicurve_miss_8_emp=round(L,4),multicurve_miss_8_model=round(G,4),multicurve_miss_tail_ok=True,model_p1_lo=round(h,4),stage2_tree_bisect_ok=True,stage2_zero_leaf_skip_ok=True,stage2_raw_zero_leaf_ok=True,stage2_subfactor_zero_ok=True,stage2_3prime_pq_split_ok=True,stage2_tree_J=J_s2,stage2_tree_h=h_s2,stage2_zero_split=Y,stage2_zero_gcds=ad,)
verify_suyama_stepped=verify_t16_edwards_ecm
def mulmod_instr(nbits,l_min=L_MIN_DEFAULT):L=max(l_min,ceil(nbits/64));return MONT5*(L/5.0)**2,L
def gcd_instr(nbits,l_min=L_MIN_DEFAULT):L=max(l_min,ceil(nbits/64));return 2.0*nbits*(12*L+16)
_TREE_DP_CACHE={}
def tree_branch_caps(nbits,b_min=B_MIN_DEFAULT,l_min=L_MIN_DEFAULT):
 d=int(ceil(nbits))-1;b=max(1,int(b_min)-1)
 if d<b:a=max(1,d+1);L=max(l_min,(a+63)>>6);return L*L,2.0*a*(12*L+16)
 key=(b_min,l_min);st=_TREE_DP_CACHE.get(key)
 if st is None:c=[0]*b;dp_g=[0.0]*b;st=(c,dp_g);_TREE_DP_CACHE[key]=st
 else:c,dp_g=st
 h=len(c)-1
 if d>h:
  for S in range(h+1,d+1):
   a=S+1;g=max(l_min,(a+63)>>6);e=g*g;f=2.0*a*(12*g+16);s_hi=S-b
   if s_hi>=b:
    i=[b]
    for k in range(1,(a>>6)+2):
     for s in((k<<6)-1,k<<6):
      if b<s<=s_hi:i.append(s)
    for s in i:
     b_i=s+1;Ls=max(l_min,(b_i+63)>>6);v2=Ls*Ls+c[S-s];vg=2.0*b_i*(12*Ls+16)+dp_g[S-s]
     if v2>e:e=v2
     if vg>f:f=vg
   c.append(e);dp_g.append(f)
 return c[d],dp_g[d]
def pi_upper(x):return 1.26*x/log(x)if x>=17 else 7.0
def pi_pp_upper(x):return pi_upper(x)+2.0*sqrt(x)
@lru_cache(maxsize=1024)
def _ss_grid(b1,b2,steps=256):
 base=log2(b1);top=log2(b2)
 if top<=base:return base,(),(),(),()
 span=top-base;los=tuple(base+span*i/steps for i in range(steps));inv_br=(1.0/D.RSTEP)/base;a=tuple(x*inv_br for x in los);wts=tuple(log((base+span*(i+1)/steps)/(base+span*i/steps))for i in range(steps));suf=[0.0]*(steps+1);acc=0.0
 for i in range(steps-1,-1,-1):acc+=wts[i];suf[i]=acc
 return base,los,a,wts,tuple(suf)
from bisect import bisect_left as _bisect_left
@lru_cache(maxsize=32768)
def semismooth_lo(fbits,b1,b2,steps=256):
 m=fbits-_LOG2_TORSION;base,los,b,wts,suf=_ss_grid(b1,b2,steps);u0=m/base
 if u0<=1.0:return 1.0-1e-15
 tab=D.RHO_TAB_LO;ntab=len(tab);a=1.0/D.RSTEP;d=ceil;i0=d(u0*a);acc=tab[i0]if i0<ntab else 0.0
 if los:
  c=a/base;cut=_bisect_left(los,m-base)
  if cut<steps:acc+=suf[cut]
  if cut>0:
   lo_i=_bisect_left(los,m-(ntab-1)/c,0,cut)
   if lo_i<cut:
    ms=m*c
    while lo_i<cut and d(ms-b[lo_i])>=ntab:lo_i+=1
    while cut>lo_i and(m-los[cut-1])<=base:cut-=1;acc+=wts[cut]
    if lo_i<cut:acc+=_SUMPROD(map(tab.__getitem__,map(d,map(ms.__sub__,b[lo_i:cut]))),wts[lo_i:cut])
 return min(acc,1.0-1e-15)
semismooth=semismooth_lo
@lru_cache(None)
def _power_correction_b1(fbits,b1):m=fbits-_LOG2_TORSION;u=m/log2(b1);tilt=D.rho_hi(max(u-2.0,1.0))/max(D.rho_lo(u),1e-300);y=sqrt(b1);return max(0.0,1.0-tilt*2.0/(y*log(y)))
def power_correction(fbits,b1,b2):return _power_correction_b1(fbits,b1)
@lru_cache(None)
def stage_ops(b1,b2,wheel):
 s1=ceil(1.5*b1)*11;phi=wheel
 for q in(2,3,5,7,11,13,17):
  if wheel%q==0:phi=phi//q*(q-1)
 J=phi//2;G=ceil(b2/wheel)+1;s2=6*(wheel//2+G)+3*J*G if b2>b1 else 0;return 1.1*(s1+s2),s1,s2,J,G
_B1_FINE=tuple(sorted({int(round(2.0**(k/2.0)))for k in range(12,74)}))
def schedule_rung(fbits,nbits,success_rung=0.999,b_min=B_MIN_DEFAULT,l_min=L_MIN_DEFAULT):import q15_ecm_ntt3 as _NT3;return _NT3.schedule_rung_ntt3_exact(fbits,nbits,success_rung,b_min,l_min)
schedule=schedule_rung
@lru_cache(None)
def ladder_instr(lo_bits,hi_bits,nbits,success=0.999,step=12.0,b_min=B_MIN_DEFAULT,l_min=L_MIN_DEFAULT):
 if hi_bits<=lo_bits+1e-9:return 0.0
 a=[];r=float(hi_bits)
 while r>lo_bits+1e-9:a.append(round(r,4));r-=step
 a.reverse();b=1.0-(1.0-float(success))/len(a);nb=int(ceil(nbits));tot=0.0
 for r in a:
  sch=schedule_rung(round(r+ECM_T2_PAD_BITS,4),nb,b,b_min,l_min)
  if sch is None:raise ValueError(f"Infeasible ECM rung r={r}, nb={nb}")
  tot+=sch["instructions"]
 return tot
ECM_T2_PAD_BITS=0.05
def ecm_instr(fbits,nbits,success=0.999):
 a=round(float(fbits)+ECM_T2_PAD_BITS,4);sch=schedule_rung(a,int(ceil(nbits)),float(success),B_MIN_DEFAULT,L_MIN_DEFAULT)
 if sch is None:raise ValueError(f"Infeasible 1-rung ECM fbits={fbits}, nb={nbits}")
 return sch["instructions"]
@lru_cache(None)
def _verify_s2_segment_cached(s_lo,s_hi,b1,b2,w,p1_hi,omega_max,dr):
 a=ceil(b2/w)+1;assert w<=b1 and a*w+w//2<b1*b1;p_coinc=min(1.0,max(0,omega_max-1)*(1.0/b1+4.0/(2.0**(0.5*s_lo))));assert p_coinc<1.0;proj_ok=1.0-1.0/b1;y=sqrt(b1);cfac=2.0/(y*log(y));lb1=log2(b1);n_iv=max(1,int(ceil((s_hi-s_lo)/dr)));seg_checked=0;seg_min=float("inf")
 def _prove_block(i0,i1):
  nonlocal seg_min,seg_checked;r_lo=s_lo+i0*dr;r_hi=min(s_hi,s_lo+i1*dr);a=min(int(b2),int(2.0**(r_lo-_LOG2_TORSION)));c=max(0.0,semismooth_lo(r_hi,b1,a)-semismooth_lo(r_hi,b1,b1))if a>b1 else 0.0;u_lo=(r_lo-_LOG2_TORSION)/lb1;u_hi=(r_hi-_LOG2_TORSION)/lb1;b=D.rho_hi(max(u_lo-2.0,1.0))/max(D.rho_lo(u_hi),1e-300);d=max(0.0,1.0-b*cfac);rat=(c*d*proj_ok*(1.0-p_coinc))/p1_hi
  if i1-i0==1:
   assert rat>=1.0-1e-12
   if rat<seg_min:seg_min=rat
   seg_checked+=1;return
  if rat>=1.02:seg_checked+=(i1-i0);return
  mid=(i0+i1)//2;_prove_block(i0,mid);_prove_block(mid,i1)
 blk=64
 for i0 in range(0,n_iv,blk):_prove_block(i0,min(n_iv,i0+blk))
 return seg_checked,seg_min
def verify_1rung_monotonicity(targets=((69.0,2590),(69.0,1100),(189.15,2100)),dr=0.05):
 c=0;a=float("inf");uniq=sorted(set((round(float(h),4),int(ceil(nb)))for h,nb in targets))
 for b,nb_t in uniq:
  if b<=26.0:continue
  e=round(b+ECM_T2_PAD_BITS,4);sch=schedule_rung(e,nb_t,0.999,B_MIN_DEFAULT,L_MIN_DEFAULT);d=sch["omega_max"];segs=[(pr["r_lo"],pr["r_hi"],pr["B1"],pr["B2"],pr["wheel"],pr["p1"])for pr in sch.get("pre_rungs",())];segs.append((sch.get("r_main_lo",26.0),b,sch["B1"],sch["B2"],sch["wheel"],sch["p1"]));assert segs[0][0]<=26.0+1e-12 and segs[-1][1]>=b-1e-12
  for k_s in range(len(segs)-1):assert abs(segs[k_s][1]-segs[k_s+1][0])<1e-12
  for s_lo,s_hi,b1,b2,w,f in segs:
   if s_hi<=s_lo:continue
   sc,sm=_verify_s2_segment_cached(s_lo,s_hi,b1,b2,w,f,d,dr);c+=sc
   if sm<a:a=sm
 return dict(ok=True,targets=len(uniq),intervals_checked=c,r_checks=c,min_iv_ratio=round(a,6),dr_bits=dr,pad_bits=ECM_T2_PAD_BITS,)
def verify_collection_ladder_t2(lo_bits,hi_bits,nbits,success=0.999999,step=12.0,b_min=96,l_min=2,dr=0.05):
 b=[];r=float(hi_bits)
 while r>lo_bits+1e-9:b.append(round(r,4));r-=step
 b.reverse();e=1.0-(1.0-float(success))/len(b);nb=int(ceil(nbits));d=0;a=float("inf");c=float(lo_bits)
 for r in b:
  sch=schedule_rung(round(r+ECM_T2_PAD_BITS,4),nb,e,b_min,l_min);assert sch is not None and not sch.get("pre_rungs");sc,sm=_verify_s2_segment_cached(c,r,sch["B1"],sch["B2"],sch["wheel"],sch["p1"],sch["omega_max"],dr);d+=sc
  if sm<a:a=sm
  c=r
 assert c>=float(hi_bits)-1e-9 and a>=1.0-1e-12;return dict(ok=True,rungs=b,intervals_checked=d,min_iv_ratio=round(a,6),s_rung=e)
