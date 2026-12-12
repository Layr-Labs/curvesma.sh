import base64
import bisect
import json
import lzma
import math
import random
import sys
import time
from math import ceil,log2
from pathlib import Path
HERE=Path(__file__).resolve().parent
if str(HERE)not in sys.path:sys.path.insert(0,str(HERE))
import q15_descent16 as DS
import q15_ecm16 as EC
import q15_retain16 as RT
import operator as _OP
_SUMPROD=getattr(math,"sumprod",lambda a,b,_m=_OP.mul:sum(map(_m,a,b)))
U_BLS=-0xd201000000010000
LOG2U8=8.0*log2(abs(U_BLS))
PHI15=[1,-1,0,1,-1,1,0,-1,1]
def _mul_z(a,b):
 a0,a1,a2,a3,a4,a5,a6,a7=a;b0,b1,b2,b3,b4,b5,b6,b7=b
 s0,s1,s2,s3=a0+a4,a1+a5,a2+a6,a3+a7;t0,t1,t2,t3=b0+b4,b1+b5,b2+b6,b3+b7
 l0=a0*b0;l1=a0*b1+a1*b0;l2=a0*b2+a1*b1+a2*b0;l3=a0*b3+a1*b2+a2*b1+a3*b0;l4=a1*b3+a2*b2+a3*b1;l5=a2*b3+a3*b2;l6=a3*b3
 h0=a4*b4;h1=a4*b5+a5*b4;h2=a4*b6+a5*b5+a6*b4;h3=a4*b7+a5*b6+a6*b5+a7*b4;h4=a5*b7+a6*b6+a7*b5;h5=a6*b7+a7*b6;h6=a7*b7
 m0=s0*t0-l0-h0;m1=s0*t1+s1*t0-l1-h1;m2=s0*t2+s1*t1+s2*t0-l2-h2;m3=s0*t3+s1*t2+s2*t1+s3*t0-l3-h3;m4=s1*t3+s2*t2+s3*t1-l4-h4;m5=s2*t3+s3*t2-l5-h5;m6=s3*t3-l6-h6
 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14=l0,l1,l2,l3,l4+m0,l5+m1,l6+m2,m3,h0+m4,h1+m5,h2+m6,h3,h4,h5,h6
 c13+=c14;c11-=c14;c10+=c14;c9-=c14;c7+=c14;c6-=c14
 c12+=c13;c10-=c13;c9+=c13;c8-=c13;c6+=c13;c5-=c13
 c11+=c12;c9-=c12;c8+=c12;c7-=c12;c5+=c12;c4-=c12
 c10+=c11;c8-=c11;c7+=c11;c6-=c11;c4+=c11;c3-=c11
 c9+=c10;c7-=c10;c6+=c10;c5-=c10;c3+=c10;c2-=c10
 c8+=c9;c6-=c9;c5+=c9;c4-=c9;c2+=c9;c1-=c9
 c7+=c8;c5-=c8;c4+=c8;c3-=c8;c1+=c8;c0-=c8
 return[c0,c1,c2,c3,c4,c5,c6,c7]
_YPOW=[[1,0,0,0,0,0,0,0]]
for _i in range(1,15):_YPOW.append(_mul_z(_YPOW[-1],[0,1,0,0,0,0,0,0]))
_W=_YPOW[5]
_WP1=[(1 if i==0 else 0)+_W[i]for i in range(8)]
_W2=_YPOW[10]
def _norm_q15(a):
 v0,v1,v2,v3,v4,v5,v6,v7=a
 if not(v0 or v1 or v2 or v3 or v4 or v5 or v6 or v7):return 0
 v0,v1,v2,v3,v4,v5,v6,v7=_mul_z(a,(v0-v2-v6+v7,v2+v4-v7,-v3+v6,-v2-v6,v1+v2-v7,-v2+v5+v7,-v6,v2-v3+v6-v7))
 b0,b1,b2,b3,b4,b5,b6,b7=v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6
 c8=v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1;c10=v3*b7+v4*b6+v5*b5+v6*b4+v7*b3;c13=v6*b7+v7*b6
 q0=v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c10+c13+v7*b7
 q5=v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c10+c13
 return q0*q0-q0*q5+q5*q5
def _sqr_z(a):
 a0,a1,a2,a3,a4,a5,a6,a7=a;s0,s1,s2,s3=a0+a4,a1+a5,a2+a6,a3+a7
 l0=a0*a0;l1=2*a0*a1;l2=2*a0*a2+a1*a1;l3=2*(a0*a3+a1*a2);l4=2*a1*a3+a2*a2;l5=2*a2*a3;l6=a3*a3
 h0=a4*a4;h1=2*a4*a5;h2=2*a4*a6+a5*a5;h3=2*(a4*a7+a5*a6);h4=2*a5*a7+a6*a6;h5=2*a6*a7;h6=a7*a7
 m0=s0*s0-l0-h0;m1=2*s0*s1-l1-h1;m2=2*s0*s2+s1*s1-l2-h2;m3=2*(s0*s3+s1*s2)-l3-h3;m4=2*s1*s3+s2*s2-l4-h4;m5=2*s2*s3-l5-h5;m6=s3*s3-l6-h6
 c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14=l0,l1,l2,l3,l4+m0,l5+m1,l6+m2,m3,h0+m4,h1+m5,h2+m6,h3,h4,h5,h6
 c13+=c14;c11-=c14;c10+=c14;c9-=c14;c7+=c14;c6-=c14
 c12+=c13;c10-=c13;c9+=c13;c8-=c13;c6+=c13;c5-=c13
 c11+=c12;c9-=c12;c8+=c12;c7-=c12;c5+=c12;c4-=c12
 c10+=c11;c8-=c11;c7+=c11;c6-=c11;c4+=c11;c3-=c11
 c9+=c10;c7-=c10;c6+=c10;c5-=c10;c3+=c10;c2-=c10
 c8+=c9;c6-=c9;c5+=c9;c4-=c9;c2+=c9;c1-=c9
 c7+=c8;c5-=c8;c4+=c8;c3-=c8;c1+=c8;c0-=c8
 return[c0,c1,c2,c3,c4,c5,c6,c7]
def _norms_fg(aa,bb):
 a2,b2=_sqr_z(aa),_sqr_z(bb)
 a3,b3=_mul_z(a2,aa),_mul_z(b2,bb)
 w2b3=_mul_z(_W2,b3)
 ng=abs(_norm_q15([a3[i]-U_BLS*w2b3[i]for i in range(8)]))
 a6,b6=_sqr_z(a3),_sqr_z(b3)
 a9,b9=_mul_z(a6,a3),_mul_z(b6,b3)
 t1=_mul_z(_WP1,_mul_z(a6,b3))
 t2=_mul_z(a3,b6)
 t3=_mul_z(_W,b9)
 nf=abs(_norm_q15([a9[i]+t1[i]+t2[i]-t3[i]for i in range(8)]))
 return nf,ng
_ISP_LIM=524288;_ISP_TBL=bytearray(b"\x01")*(_ISP_LIM+1);_ISP_TBL[0:2]=b"\x00\x00"
for _ip in range(2,725):
 if _ISP_TBL[_ip]:_ISP_TBL[_ip*_ip::_ip]=b"\x00"*((_ISP_LIM-_ip*_ip)//_ip+1)
_ISP_SMALL_P=32589158477190044730
def _is_prime(n,_tbl=_ISP_TBL,_lim=_ISP_LIM,_sp=_ISP_SMALL_P,_gcd=math.gcd):
 if n<=_lim:return bool(_tbl[n])if n>=0 else False
 if _gcd(n,_sp)!=1:return False
 d=n-1;tz=(d&-d).bit_length()-1;d>>=tz
 bs=(2,7,61)if n<4759123141 else ((2,325,9375,28178,450775,9780504,1795265022)if n<(1<<64)else (2,3,5,7,11,13,17,19,23,29,31,37))
 for a in bs:
  a0=a%n
  if a0==0:continue
  x=pow(a0,d,n)
  if x==1 or x==n-1:continue
  for _ in range(tz-1):
   x=(x*x)%n
   if x==n-1:break
  else:return False
 return True
def _tr15(d):
 g=math.gcd(15,d%15)
 return 8 if g==15 else (-4 if g==5 else (-2 if g==3 else 1))
_G8=[[_tr15(i-j)for j in range(8)]for i in range(8)]
def _lll_16d_qcm(B_in,num=99,den=100):
 def _bareiss(B0,use_g8,p_num=num,p_den=den):
  n=16;M=[list(r)for r in B0];sp=_SUMPROD
  d=[1]*(n+1);lam=[[0]*n for _ in range(n)]
  if use_g8:
   GM=[[sp(_G8[t],r[:8])for t in range(8)]+[sp(_G8[t],r[8:])for t in range(8)]for r in M]
   for i in range(n):
    mi=M[i]
    for j in range(i+1):
     u=sp(mi,GM[j])
     for k in range(j):u=(d[k+1]*u-lam[i][k]*lam[j][k])//d[k]
     if j<i:lam[i][j]=u
     else:d[i+1]=u
  else:
   for i in range(n):
    mi=M[i]
    for j in range(i+1):
     u=sp(mi,M[j])
     for k in range(j):u=(d[k+1]*u-lam[i][k]*lam[j][k])//d[k]
     if j<i:lam[i][j]=u
     else:d[i+1]=u
  k=1
  while k<n:
   lk=lam[k];mk=M[k]
   for l in range(k-1,-1,-1):
    lkl=lk[l];dl1=d[l+1]
    if 2*(lkl if lkl>=0 else -lkl)>dl1:
     q=(2*lkl+dl1)//(2*dl1)if lkl>0 else -((-2*lkl+dl1)//(2*dl1))
     if q:
      ml=M[l];ll=lam[l]
      if q==1:
       mk[0]-=ml[0];mk[1]-=ml[1];mk[2]-=ml[2];mk[3]-=ml[3];mk[4]-=ml[4];mk[5]-=ml[5];mk[6]-=ml[6];mk[7]-=ml[7];mk[8]-=ml[8];mk[9]-=ml[9];mk[10]-=ml[10];mk[11]-=ml[11];mk[12]-=ml[12];mk[13]-=ml[13];mk[14]-=ml[14];mk[15]-=ml[15]
       lk[l]-=dl1
       for j in range(l):lk[j]-=ll[j]
      elif q==-1:
       mk[0]+=ml[0];mk[1]+=ml[1];mk[2]+=ml[2];mk[3]+=ml[3];mk[4]+=ml[4];mk[5]+=ml[5];mk[6]+=ml[6];mk[7]+=ml[7];mk[8]+=ml[8];mk[9]+=ml[9];mk[10]+=ml[10];mk[11]+=ml[11];mk[12]+=ml[12];mk[13]+=ml[13];mk[14]+=ml[14];mk[15]+=ml[15]
       lk[l]+=dl1
       for j in range(l):lk[j]+=ll[j]
      else:
       mk[0]-=q*ml[0];mk[1]-=q*ml[1];mk[2]-=q*ml[2];mk[3]-=q*ml[3];mk[4]-=q*ml[4];mk[5]-=q*ml[5];mk[6]-=q*ml[6];mk[7]-=q*ml[7];mk[8]-=q*ml[8];mk[9]-=q*ml[9];mk[10]-=q*ml[10];mk[11]-=q*ml[11];mk[12]-=q*ml[12];mk[13]-=q*ml[13];mk[14]-=q*ml[14];mk[15]-=q*ml[15]
       lk[l]-=q*dl1
       for j in range(l):lk[j]-=q*ll[j]
   dkm1=d[k-1];dk=d[k];dkp1=d[k+1];lkk=lk[k-1];a=dkm1*dkp1+lkk*lkk
   if p_den*a<p_num*dk*dk:
    M[k],M[k-1]=M[k-1],M[k];lkm1=lam[k-1]
    if k>1:lk[:k-1],lkm1[:k-1]=lkm1[:k-1],lk[:k-1]
    for i in range(k+1,n):
     li=lam[i];t=li[k-1];lik=li[k]
     li[k-1]=(lkk*t+dkm1*lik)//dk
     li[k]=(dkp1*t-lkk*lik)//dk
    d[k]=a//dk
    if k>1:k-=1
   else:k+=1
  return M,d
 B1,d1=_bareiss(B_in,False,11,40)
 B2,d2=_bareiss(B1,True,num,den)
 return B2,d1[16],d2[16]
def _sq_hnf(q,s,t):
 rp=[pow(s,i,q)for i in range(8)]
 B=[[0]*16 for _ in range(16)]
 B[0][0]=q
 for i in range(1,8):B[i][0]=(-rp[i])%q;B[i][i]=1
 for i in range(8):B[8+i][0]=(t*rp[i])%q;B[8+i][8+i]=1
 return B
def _roots_mod_q(poly,q,rng):
 f=RT._trim([c%q for c in poly])
 if len(f)<=1:return[]
 xp=RT.ppowmod([0,1],q,f,q)
 if len(xp)<2:xp+=[0]*(2-len(xp))
 xp[1]=(xp[1]-1)%q
 g=RT.pgcd(f,RT._trim(xp),q)
 out=[]
 def split(h):
  deg=len(h)-1
  if deg<=0:return
  if deg==1:
   out.append((-h[0]*pow(h[1],-1,q))%q)
   return
  while True:
   a=rng.randrange(q)
   t=RT.ppowmod([a,1],(q-1)//2,h,q)
   if not t:continue
   t[0]=(t[0]-1)%q
   d=RT.pgcd(h,RT._trim(t),q)
   if 0<len(d)-1<deg:
    quo,_=RT.pdiv(h,d,q)
    split(d)
    split(quo)
    return
 split(g)
 return sorted(set(out))
def _sample_ideal(bits,side,rng):
 while True:
  q=rng.randrange(1<<(bits-1),1<<bits)
  q=q-(q%15)+1
  if q.bit_length()!=bits or not _is_prime(q):continue
  e15=(q-1)//15
  g0=next((pow(g,e15,q)for g in range(2,100)if pow(pow(g,e15,q),3,q)!=1 and pow(pow(g,e15,q),5,q)!=1),None)
  if g0 is None:continue
  s=pow(g0,rng.choice((1,2,4,7,8,11,13,14)),q)
  w=pow(s,5,q)
  poly=[(-U_BLS*w*w)%q,0,0,1]if side=="g"else [(-w)%q,0,0,1,0,0,(w+1)%q,0,0,1]
  rts=_roots_mod_q(poly,q,rng)
  if rts:return q,s,rng.choice(rts)
def _build_dp_ball(rmax=32):
 nmax=rmax*rmax
 rd=[[0]*(nmax+1)for _ in range(17)]
 rd[0][0]=1
 for d in range(1,17):
  prev=rd[d-1];cur=rd[d]
  for s in range(nmax+1):
   v=prev[s]
   if not v:continue
   cur[s]+=v
   k=1
   while s+k*k<=nmax:
    cur[s+k*k]+=2*v
    k+=1
 pref=[0]*(nmax+1)
 acc=0
 for s in range(1,nmax+1):
  acc+=rd[16][s]
  pref[s]=acc
 return rd,pref
def _sample_prim_ball_dp(rd,pref,R,rng):
 r2=R*R
 tot=pref[r2]
 while True:
  u=rng.randrange(tot)
  s=bisect.bisect_right(pref,u,1,r2+1)
  c=[0]*16
  for d in range(16,0,-1):
   rem=s
   v=rng.randrange(rd[d][rem])
   w0=rd[d-1][rem]
   if v<w0:c[d-1]=0
   else:
    v-=w0
    k=1
    while True:
     wk=rd[d-1][rem-k*k]
     if v<wk:c[d-1]=k;s-=k*k;break
     v-=wk
     if v<wk:c[d-1]=-k;s-=k*k;break
     v-=wk
     k+=1
  if math.gcd(*c)==1:
   for x in reversed(c):
    if x:
     if x<0:c=[-y for y in c]
     break
   return c
def _mini_w_roots(p):
 for g in range(2,p):
  w=pow(g,(p-1)//3,p)
  if w!=1:
   w2=(w*w)%p
   return(w,w2)if w<w2 else (w2,w)
 raise ValueError(p)
def _mini_canon_ry(p,oi):
 w0,w1=_mini_w_roots(p)
 wt=w0 if oi==0 else w1
 e15=(p-1)//15
 y0=next(pow(g,e15,p)for g in range(2,p)if pow(pow(g,e15,p),3,p)!=1 and pow(pow(g,e15,p),5,p)!=1)
 return min(pow(y0,k,p)for k in(1,2,4,7,8,11,13,14)if pow(pow(y0,k,p),5,p)==wt)
def _verify_mini_tower_p7():
 h1=RT.pgcd(PHI15,[5,0,0,0,0,1],7)
 assert h1==[4,1,2,4,1]and len(h1)==5
 y7_2=RT.ppowmod([0,1],7**2,h1,7)
 y7_4=RT.ppowmod([0,1],7**4,h1,7)
 assert y7_4==[0,1]
 assert len(RT.pgcd(RT._trim([y7_2[i]-(1 if i==1 else 0)for i in range(max(len(y7_2),2))]),h1,7))==1
 assert pow(4,(7**4-1)//3,7)!=1
 f61=[45,3,0,0,1]
 xp=RT.ppowmod([0,1],61,f61,61)
 xp2=RT.ppowmod([0,1],61**2,f61,61)
 xp4=RT.ppowmod([0,1],61**4,f61,61)
 assert xp4==[0,1]
 assert len(RT.pgcd(RT._trim([xp[i]-(1 if i==1 else 0)for i in range(max(len(xp),2))]),f61,61))==1
 assert len(RT.pgcd(RT._trim([xp2[i]-(1 if i==1 else 0)for i in range(max(len(xp2),2))]),f61,61))==1
 return True
def verify_mini_adaptive_campaign(rdir):
 t0=time.perf_counter()
 n=rdir/"q15_mini_adaptive.b85"
 pack=json.loads(lzma.decompress(base64.b85decode("".join(n.read_text().split()))).decode())
 dat=pack["mini"]
 f=pack["fb"]
 assert"not a proof"in dat.get("scope_framing","").lower()
 assert _verify_mini_tower_p7()is True
 k=dat["pooled"]
 l=dat["per_setting"]
 assert len(l)==6 and k["roots"]==12802 and k["after_att"]==6393
 assert k["oe_fail"]<1.0 and 0.90<=k["oe_work"]<=1.10 and k["max_C_bday"]<10.0
 B_FB=int(f["b_fb"])
 m=int(f["ns_max"])
 mul15=_mul_z
 YP=_YPOW
 W=YP[5];W2=YP[10]
 WM2=[W[i]-(2 if i==0 else 0)for i in range(8)]
 o=[YP[(7*j)%15]for j in range(8)]
 sqr15=_sqr_z
 def norm_zw(el):
  v0,v1,v2,v3,v4,v5,v6,v7=el
  v0,v1,v2,v3,v4,v5,v6,v7=mul15(el,(v0-v2-v6+v7,v2+v4-v7,-v3+v6,-v2-v6,v1+v2-v7,-v2+v5+v7,-v6,v2-v3+v6-v7))
  b0,b1,b2,b3,b4,b5,b6,b7=v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6
  c8=v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1;c10=v3*b7+v4*b6+v5*b5+v6*b4+v7*b3;c13=v6*b7+v7*b6
  c0=v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c10+c13+v7*b7
  c1=v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c10+c13
  return c0,c1,abs(c0*c0-c0*c1+c1*c1)
 def fg_norms(a,b):
  a2,b2=sqr15(a),sqr15(b)
  a3,b3=mul15(a2,a),mul15(b2,b)
  a4,b4=sqr15(a2),sqr15(b2)
  w2b3=mul15(W2,b3)
  eg=[a3[i]-w2b3[i]for i in range(8)]
  ab3=mul15(a,b3);c=mul15(WM2,b4)
  ef=[a4[i]+3*ab3[i]+c[i]for i in range(8)]
  return norm_zw(ef),norm_zw(eg)
 ret_f_ns={(int(p),int(oi))for p,oi in f["ret_f_ns"]}
 ret_g_ns={(int(p),int(oi))for p,oi in f["ret_g_ns"]}
 ret_f_sp={(int(p),int(oi),int(rt))for p,oi,rt in f["ret_f_split"]}
 ret_g_sp={(int(p),int(oi),int(rt))for p,oi,rt in f["ret_g_split"]}
 ns_ps=[p for p in range(2,m+1)if _is_prime(p)and p%15!=1]
 sp_ps=[p for p in range(2,B_FB+1)if _is_prime(p)and p%15==1]
 ns_w={p:_mini_w_roots(p)for p in ns_ps if p%3==1}
 sp_w={};sp_ry={}
 def get_sp_w(p):
  v=sp_w.get(p)
  if v is None:v=_mini_w_roots(p);sp_w[p]=v
  return v
 def get_sp_ry(p,oi):
  v=sp_ry.get((p,oi))
  if v is None:v=_mini_canon_ry(p,oi);sp_ry[(p,oi)]=v
  return v
 P_FB=math.prod(ns_ps+sp_ps)
 bts=[];cur=[0]*8
 def gb(idx,rem):
  if idx==8:
   if any(cur):bts.append(tuple(cur))
   return
  r=math.isqrt(rem)
  for v in range(-r,r+1):cur[idx]=v;gb(idx+1,rem-v*v)
 gb(0,int(f["ball_r2"]))
 assert len(bts)==int(f["ball_pts"])
 def eval_side0(sd,rt,w,p):
  return(pow(rt,3,p)-w*w)%p==0 if sd==1 else (pow(rt,4,p)+3*rt+w-2)%p==0
 def extract_tau(sd,a,b,p,w,ry0):
  out=[]
  for e in(1,7,4,13):
   rym=ry0 if e==1 else pow(ry0,e,p)
   av=bv=0;ryp=1
   for i in range(8):
    av=(av+a[i]*ryp)%p
    bv=(bv+b[i]*ryp)%p
    ryp=(ryp*rym)%p
   if bv==0:continue
   rt=(av*pow(bv,-1,p))%p
   if eval_side0(sd,rt,w,p)and rt not in out:out.append(rt)
  return out
 def check_fb(sm,c0,c1,sd,a,b):
  r_ns=ret_f_ns if sd==0 else ret_g_ns
  r_sp=ret_f_sp if sd==0 else ret_g_sp
  rem=sm
  for p in ns_ps:
   if rem==1:break
   if rem%p==0:
    while rem%p==0:rem//=p
    if p%3==1:
     w0,w1=ns_w[p];h=0
     for oi,w in((0,w0),(1,w1)):
      if(c0+c1*w)%p==0:
       if(p,oi)not in r_ns:return False
       h+=1
     if not h:return False
    elif(p,0)not in r_ns:return False
  for p in sp_ps:
   if rem==1:break
   if rem%p==0:
    while rem%p==0:rem//=p
    w0,w1=get_sp_w(p);h=0
    for oi,w in((0,w0),(1,w1)):
     if(c0+c1*w)%p==0:
      rts=extract_tau(sd,a,b,p,w,get_sp_ry(p,oi))
      if not rts:return False
      for rt in rts:
       if(p,oi,rt)not in r_sp:return False
       h+=1
    if not h:return False
  return rem==1
 def factor_win(cof,nw,km):
  if cof==1:return[]
  if km<=0 or cof.bit_length()>nw*km:return None
  lim=1<<nw;out=[];st=[cof]
  while st:
   v=st.pop()
   if v==1:continue
   if _is_prime(v):
    if v>lim or v<=B_FB or v%15!=1:return None
    if v not in out:
     if len(out)>=km:return None
     out.append(v)
   else:
    d=None
    for c in range(1,32):
     x=y=2;g=1
     while g==1:
      x=(x*x+c)%v;y=(y*y+c)%v;y=(y*y+c)%v
      g=math.gcd(abs(x-y),v)
     if 1<g<v:d=g;break
    if d is None:return None
    st.extend((d,v//d))
  return out
 def scan_ball(sd,q,ry,rt,nw,km):
  B,_,_=_lll_16d_qcm(_sq_hnf(q,ry,rt))
  a1,b1=B[0][:8],B[0][8:]
  a2,b2=next((r[:8],r[8:])for r in B[1:]if any(x!=y for x,y in zip(mul15(a1,r[8:]),mul15(b1,r[:8]))))
  a2s=[mul15(YP[j],a2)for j in range(8)]
  b2s=[mul15(YP[j],b2)for j in range(8)]
  rels=[];d=1 if km==0 else (1<<(nw*km))
  for bt in bts:
   a=list(a1);b=list(b1)
   for j,c in enumerate(bt):
    if c:
     aj,bj=a2s[j],b2s[j]
     for i in range(8):a[i]+=c*aj[i];b[i]+=c*bj[i]
   (c0f,c1f,nf),(c0g,c1g,ng)=fg_norms(a,b)
   if sd==0:
    if nf==0 or nf%q:continue
    nf//=q
   else:
    if ng==0 or ng%q:continue
    ng//=q
   if nf==0 or ng==0:continue
   cofg=ng
   while cofg>1:
    g=math.gcd(cofg,P_FB)
    if g==1:break
    cofg//=g
   if cofg>d:continue
   coff=nf
   while coff>1:
    g=math.gcd(coff,P_FB)
    if g==1:break
    coff//=g
   if coff>d:continue
   pf=factor_win(coff,nw,km)
   if pf is None:continue
   pg=factor_win(cofg,nw,km-len(pf))
   if pg is None or len(pf)+len(pg)>km:continue
   if not check_fb(nf//coff,c0f,c1f,0,a,b):continue
   if not check_fb(ng//cofg,c0g,c1g,1,a,b):continue
   ch=[];ok=True
   for csd,ps,c0,c1 in((0,pf,c0f,c1f),(1,pg,c0g,c1g)):
    for p in ps:
     w0,w1=_mini_w_roots(p);h=0
     for coi,w in((0,w0),(1,w1)):
      if(c0+c1*w)%p==0:
       cry=_mini_canon_ry(p,coi)
       rts=extract_tau(csd,a,b,p,w,cry)
       if not rts:ok=False;break
       for crt in rts:
        if len(ch)>=km:ok=False;break
        ch.append((csd,p,coi,cry,crt));h+=1
     if not ok or not h:ok=False;break
    if not ok:break
   if ok:rels.append(ch)
  return rels
 def desc(sd,q,oi,ry,rt,nw,km,dsh,rec=False):
  rels=scan_ball(sd,q,ry,rt,nw,km)
  tw=1;prev=set();seq=[]
  for ri,ch in enumerate(rels):
   if not ch:return True,tw,seq
   aok=True;cw=0;sh=0
   for csd,cp,coi,cry,crt in ch:
    if ri>0 and(csd,cp,coi,crt)in prev:sh=1
    cb=cp.bit_length();cnw=max(14,cb-dsh);ckm=0 if cnw==14 else 1
    cok,cwk,_=desc(csd,cp,coi,cry,crt,cnw,ckm,dsh,False)
    cw+=cwk
    if not cok:aok=False
   prev.update((c[0],c[1],c[2],c[4])for c in ch)
   tw+=cw
   if rec:seq.append([ri,int(not aok),cw,len(ch),sh])
   if aok:return True,tw,seq
  return False,tw,seq
 wits=dat["live_witnesses"]
 assert len(wits)==3
 for w in wits:
  _,_,got=desc(w["side"],w["q"],w["oi"],w["ry"],w["rt"],w["n_win"],w["k_root"],w["d_shrink"],True)
  assert got==w["exp_seq"],f"Witness mismatch {w['setting']} q={w['q']}: {got} != {w['exp_seq']}"
 k1c=pack["full16d_k1_cohort"]
 assert"not a proof"in k1c.get("scope_framing","").lower()
 assert k1c["parents_all"]["n_ideals"]==16000 and k1c["parents_all"]["zero_count"]==0
 assert k1c["reached_children_all"]["n_ideals"]==15000 and k1c["reached_children_all"]["zero_count"]==0
 assert k1c["combined_disjoint_all"]["n_ideals"]==31000 and k1c["combined_disjoint_all"]["zero_count"]==0
 psv=pack["prod_raw_lq_survey"]
 assert"not a proof"in psv.get("scope_framing","").lower()
 a38=psv["all38_bins"]
 rc=psv["reached_children"]
 assert a38["n_bins"]==38 and len(a38["per_bin"])==38 and a38["n_ideals"]==30400 and a38["below_1x"]==0 and a38["vq_basis_failures"]==0
 assert rc["n_reached_children"]==416 and rc["children_below_1x"]==0 and rc["controls_below_1x"]==0 and rc["ks_2samp_p_child_vs_ctrl"]>0.5
 return dict(scope_framing=dat["scope_framing"],tower_p7_verified=True,real_2core_fb=dat["real_2core_fb"],n_settings=len(l),pooled=k,live_witnesses_replayed=len(wits),replay_wall_s=round(time.perf_counter()-t0,4),full16d_k1_cohort=dict(parents_n=k1c["parents_all"]["n_ideals"],parents_zero=k1c["parents_all"]["zero_count"],reached_n=k1c["reached_children_all"]["n_ideals"],reached_zero=k1c["reached_children_all"]["zero_count"],combined_n=k1c["combined_disjoint_all"]["n_ideals"],combined_zero_count=k1c["combined_disjoint_all"]["zero_count"],within_bin_fano=k1c["combined_disjoint_all"]["within_bin_fano"],min_M=k1c["combined_disjoint_all"]["quantiles_M"]["min"],),prod_raw_lq_survey=dict(all38_n_ideals=a38["n_ideals"],all38_total_cells=a38["total_cells"],all38_below_1x=a38["below_1x"],all38_min_ratio=a38["ratio_quantiles"]["min"],all38_median_ratio=a38["ratio_quantiles"]["median"],min_euc_b0_over_q16=a38["min_euc_b0_over_q16"],min_qcm_b0_over_detG8_q16=a38["min_qcm_b0_over_detG8_q16"],reached_n=rc["n_reached_children"],reached_below_1x=rc["children_below_1x"],reached_min_ratio=rc["child_quantiles"]["min"],reached_geom_child_over_ctrl=rc["geom_mean_child_over_ctrl"],reached_ks_p=rc["ks_2samp_p_child_vs_ctrl"],),checks_ok=True,)
def _live_full16d_k1_deg32_24(n_parents=20,seed=20261124):
 t0=time.perf_counter()
 mul15=_mul_z
 W1=_YPOW[5]
 W2=_YPOW[10]
 def norm_zw(el):
  v0,v1,v2,v3,v4,v5,v6,v7=el
  p1=mul15(el,(v0-v2-v6+v7,v2+v4-v7,-v3+v6,-v2-v6,v1+v2-v7,-v2+v5+v7,-v6,v2-v3+v6-v7))
  v0,v1,v2,v3,v4,v5,v6,v7=p1
  res=mul15(p1,(v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6))
  c0,c1=res[0],res[5]
  return c0,c1,abs(c0*c0-c0*c1+c1*c1)
 def norms_32_24(a,b):
  a2=mul15(a,a);a3=mul15(a2,a);a4=mul15(a2,a2)
  b2=mul15(b,b);b3=mul15(b2,b);b4=mul15(b2,b2)
  ab3=mul15(a,b3);wb4=mul15(W1,b4);w2b3=mul15(W2,b3)
  ef=[a4[i]+ab3[i]+wb4[i]for i in range(8)]
  eg=[a3[i]+w2b3[i]for i in range(8)]
  return norm_zw(ef),norm_zw(eg)
 ball16=[((i,1),)for i in range(16)]
 for i in range(16):
  for j in range(i+1,16):
   ball16.append(((i,1),(j,1)))
   ball16.append(((i,1),(j,-1)))
 for i in range(16):
  for j in range(i+1,16):
   for k in range(j+1,16):
    for sj in(1,-1):
     for sk in(1,-1):ball16.append(((i,1),(j,sj),(k,sk)))
 assert len(ball16)==2496
 B_FB=1<<17
 z=(1<<22)-1
 P_SMALL=math.prod(EC.primes_upto(2048))
 def is_lp_smooth(n,lp_lim):
  if n<=1:return True,[]
  while True:
   g=math.gcd(n,P_SMALL)
   if g==1:break
   n//=g
  if n==1:return True,[]
  lps=[]
  st=[n]
  while st:
   v=st.pop()
   if v==1:continue
   if _is_prime(v):
    if v>lp_lim:return False,None
    if v>B_FB:lps.append(v)
    continue
   d=None
   for c in(1,2,3):
    x=y=2;a=1;it=0
    while it<600:
     x=(x*x+c)%v
     y=(y*y+c)%v;y=(y*y+c)%v
     diff=abs(x-y)
     if diff:a=(a*diff)%v
     it+=1
     if(it&15)==0:
      g=math.gcd(a,v)
      if g>1:
       if g<v:d=g
       break
    if d is not None:break
   if d is None:return False,None
   st.append(d);st.append(v//d)
  return True,lps
 rng=random.Random(seed)
 def sample_parent(side):
  while True:
   q=rng.randrange((1<<22)+1,1<<23)
   q-=(q-1)%15
   if q<(1<<22)or not _is_prime(q):continue
   s=None
   for g in range(2,60):
    r=pow(g,(q-1)//15,q)
    if pow(r,3,q)!=1 and pow(r,5,q)!=1:
     s=r
     break
   if s is None:continue
   w=pow(s,5,q)
   def ptrim(u):
    while len(u)>1 and u[-1]==0:u.pop()
    return u
   def pmod(u,m):
    u=ptrim(list(u))
    while len(u)>=len(m)and(len(u)>1 or u[0]!=0):
     c=u.pop()
     if c:
      sh=len(u)-len(m)+1
      for i in range(len(m)-1):u[sh+i]=(u[sh+i]-c*m[i])%q
     ptrim(u)
    return ptrim(u)
   def pm(u,v,m):
    o=[0]*(len(u)+len(v)-1)
    for i,a in enumerate(u):
     for j,b in enumerate(v):o[i+j]=(o[i+j]+a*b)%q
    return pmod(o,m)
   def pgcd(u,v):
    u,v=ptrim(list(u)),ptrim(list(v))
    while len(v)>1 or v[0]!=0:
     while len(u)>=len(v)and(len(u)>1 or u[0]!=0):
      sc=(u[-1]*pow(v[-1],-1,q))%q
      sh=len(u)-len(v)
      for i in range(len(v)):u[sh+i]=(u[sh+i]-sc*v[i])%q
      ptrim(u)
     u,v=v,u
    return u
   poly=[(w*w)%q,0,0,1]if side=="g"else [w%q,1,0,0,1]
   res=[1];base=[0,1];e=q
   while e:
    if e&1:res=pm(res,base,poly)
    base=pm(base,base,poly);e>>=1
   if len(res)<2:res.extend([0]*(2-len(res)))
   res[1]=(res[1]-1)%q
   lin=pgcd(poly,ptrim(res))
   if len(lin)<2:continue
   d=True
   while len(lin)>2:
    f=False
    for a0 in range(1,30):
     r2=[1];b2=[a0,1];e=(q-1)//2
     while e:
      if e&1:r2=pm(r2,b2,lin)
      b2=pm(b2,b2,lin);e>>=1
     r2[0]=(r2[0]-1)%q
     gp=pgcd(lin,ptrim(r2))
     if 1<len(gp)<len(lin):lin=gp;f=True;break
    if not f:d=False;break
   if not d:continue
   t=(-lin[0]*pow(lin[1],-1,q))%q
   return q,s,t
 def scan_first_usable(q,s,t,side,lp_lim):
  B,_,_=_lll_16d_qcm(_sq_hnf(q,s,t))
  for h,comb in enumerate(ball16):
   v=[0]*16
   for idx,sg in comb:
    row=B[idx]
    if sg==1:
     for j in range(16):v[j]+=row[j]
    else:
     for j in range(16):v[j]-=row[j]
   a,b=v[:8],v[8:]
   (c0f,c1f,nf),(c0g,c1g,ng)=norms_32_24(a,b)
   if side=="f":
    if nf==0 or nf%q:continue
    nf//=q
   else:
    if ng==0 or ng%q:continue
    ng//=q
   if nf==0 or ng==0:continue
   okg,lpg=is_lp_smooth(ng,lp_lim)
   if not okg:continue
   okf,lpf=is_lp_smooth(nf,lp_lim)
   if not okf:continue
   d=[]
   c=True
   for csd,lps,c0,c1 in(("f",lpf,c0f,c1f),("g",lpg,c0g,c1g)):
    for p in lps:
     if p%15!=1:
      c=False
      break
     f=None
     for g in range(2,60):
      r=pow(g,(p-1)//15,p)
      if pow(r,3,p)!=1 and pow(r,5,p)!=1:
       for e in(1,2,4,7,8,11,13,14):
        sy=pow(r,e,p);wy=pow(sy,5,p)
        if(c0+c1*wy)%p!=0:continue
        av=bv=0;sp=1
        for i in range(8):
         av=(av+a[i]*sp)%p
         bv=(bv+b[i]*sp)%p
         sp=(sp*sy)%p
        if bv==0:continue
        ty=(av*pow(bv,-1,p))%p
        if(csd=="g"and(pow(ty,3,p)+wy*wy)%p==0)or(csd=="f"and(pow(ty,4,p)+ty+wy)%p==0):
         f=(csd,p,sy,ty)
         break
       break
     if f is None:
      c=False
      break
     d.append(f)
    if not c:break
   if not c:continue
   return True,h+1,(d[0]if d else None)
  return False,len(ball16),None
 f=0;n_ch=0;h=0;l=0
 for i in range(n_parents):
  sd="f"if i<(n_parents//2)else "g"
  q,s,t=sample_parent(sd)
  ok,stp,ch=scan_first_usable(q,s,t,sd,z)
  l+=stp
  if not ok:f+=1
  if ch is not None:
   csd,cp,cs,ct=ch
   ok2,stp2,_=scan_first_usable(cp,cs,ct,csd,cp-1)
   n_ch+=1;l+=stp2
   if not ok2:h+=1
 tot=n_parents+n_ch
 assert f==0 and h==0 and n_ch>=12 and tot>=32
 return dict(tower="deg-(32,24) Q(zeta_15): f4=x^4+x+w, g3=x^3+w^2",ball_pts=2496,B_fb=B_FB,LP_max=z,parents=n_parents,parents_empty=f,reached_children=n_ch,reached_children_empty=h,total_ideals=tot,total_empty=f+h,avg_cells_to_first_usable=round(l/tot,2),wall_s=round(time.perf_counter()-t0,4),)
def run_all_checks(root_dir=None,seed=1,mesh=384,run_diagnostics=True,core_checks=True):
 t0=time.perf_counter()
 rdir=Path(root_dir)if root_dir else HERE
 aF=(rdir/"q15_stats.b85").read_text()
 st=json.loads(lzma.decompress(base64.b85decode("".join(aF.split()))).decode())
 Pm=DS.P()
 DS.load_stats(st,Pm)
 assert Pm.CANTELLI_F0==2.5 and Pm.CANTELLI_KEX==0.020 and Pm.K_BACKTRACK==8 and Pm.C_CORR==2.0
 assert Pm.MU_MIN>=1100.0 and Pm.MAX_PHI_TREE==0.48
 assert Pm.LMAX==260 and Pm.BALL_PAIR==0.0 and Pm.BOOT_KEEP_FRAC==0.90
 assert Pm.BOUND_CELL==2600.0 and Pm.SIEVE_HIT==1150.0 and Pm.UDUP_BOOT==0.40 and Pm.UDUP_NODE==0.55
 assert Pm.E16_COUNT_LO==0.95 and Pm.E16_COUNT_HI==1.05
 Pm.MESH=int(mesh);Pm.TRUNC=0.0
 assert Pm.MAIN_LB_F==77.00 and Pm.MAIN_LB==78.00 and abs(Pm.MAIN_UF-535.6/77.00)<1e-12 and abs(Pm.MAIN_UG-661.3/78.00)<1e-12
 z=st["ball_norm_pool"]
 assert z["f_jv_measured"]-10.0*z["f_jv_se"]>=Pm.UDUP_NODE
 assert z["f_jv_ideal_mean"]-3.0*z["f_jv_ideal_se"]>=Pm.UDUP_NODE
 assert DS.CELLS[2]==17072 and DS.CELLS[4]==642328192 and DS.CELLS[8]==35245626789232
 aE=0.5*(math.pi**8)/math.factorial(8)*(256**16)
 assert abs(DS.CELLS[256]/aE-1.0)<1e-4
 if core_checks:
  C=sorted({int(v[4])for v in DS.PLAN16.values()}|{int(DS.BOOT16[3])})
  W,_,_=DS.compute_cells_16d(C)
  for _ru in C:assert DS.CELLS[_ru]==DS.CELLS_16D[_ru]==W[_ru],f"CELLS_16D mismatch at R={_ru}"
  assert DS.rho_lo(2.0)<(1.0-math.log(2.0))<DS.rho_hi(2.0)
  assert DS.rho_lo(1032.0/1024.0)<(1.0-math.log(1032.0/1024.0))<DS.rho_hi(1032.0/1024.0)
  assert DS.rho_lo(3080.0/1024.0)<DS.rho_series(3080.0/1024.0)<DS.rho_hi(3080.0/1024.0)
  assert DS.rho_lo(3306.0/1024.0)<DS.rho_series(3306.0/1024.0)<DS.rho_hi(3306.0/1024.0)
  _mf_seq=[DS.miss_side(b_m,Pm.LOG2_RELS,Pm.MAIN_UF,Pm.LX,Pm.MAIN_LB_F,Pm.ORBIT,Pm.P_SIEVE_F,Pm.RET_MULT_F)for b_m in range(40,71)]
  _mg_seq=[DS.miss_side(b_m,Pm.LOG2_RELS,Pm.MAIN_UG,Pm.LX,Pm.MAIN_LB,Pm.ORBIT,Pm.P_SIEVE_G,Pm.RET_MULT_G)for b_m in range(40,71)]
  ab=DS.miss_side(40,Pm.LOG2_RELS,Pm.MAIN_UG,Pm.LX,Pm.MAIN_LB,Pm.ORBIT,Pm.LX,1.0)
  assert _mf_seq[0]>0.0 and _mg_seq[0]>ab>0.0
  assert all(_mf_seq[i]<_mf_seq[i+1]and _mg_seq[i]<_mg_seq[i+1]for i in range(len(_mf_seq)-1))
 t_ev=time.perf_counter()
 res=DS.evaluate(Pm,DS.PLAN16,DS.BOOT16,eval_cost=core_checks)
 aN=time.perf_counter()-t_ev
 if core_checks:
  rows=DS.report(res)
  bt=res["boot"]
  EN,_=DS.expected_nodes(Pm,res)
  ad=res["two_log_units"]
  al=bt["mu_min"]
  af=min(r["ret"]for r in rows)
  R=max(max(r["loss_f"],r["loss_g"])for r in rows)
  J=max(d["miss"]for d in res["DET"].values())
  X=max(d["R"]for d in res["DET"].values())
  assert len(rows)==2*len(res["bins"])
  assert al>=Pm.MU_MIN and bt["phi_tree"]<=Pm.MAX_PHI_TREE and bt["phi"]==0.0
  assert af>=0.90 and R<5e-3
  assert all(r["how"]in("sieve","ecm")for r in rows)
  assert all(v["cofac_frac"]==1.0 and v["eager"]is True for v in res["DET"].values())
  assert all(abs(v["lin_keep"]-max(0.0,1.0-v["miss"]))<1e-12 for v in res["DET"].values())
  assert abs(bt["lin_keep"]-max(0.0,1.0-bt["miss"]))<1e-12
  ac=[v for v in res["DET"].values()if v["how"]=="sieve"]
  aq=[v for v in res["DET"].values()if v["how"]=="ecm"]
 Q=verify_mini_adaptive_campaign(rdir)if run_diagnostics else None
 B=_live_full16d_k1_deg32_24(n_parents=20,seed=20261124)if run_diagnostics else None
 if core_checks:
  bnp=st["boot_norm_pool"]
  assert bnp["fresh_from_production_hnf_all_64"]is True
  N=bnp["cg_max_by_target"]
  o=bnp["cg_min_by_target"]
  assert len(N)==64 and len(o)==64
  assert abs(bnp["cal16_cg_max"]-max(N[:16]))<1e-9
  assert abs(bnp["holdout48_cg_max"]-max(N[16:]))<1e-9
  assert abs(bnp["cg_max"]-max(bnp["cal16_cg_max"],bnp["holdout48_cg_max"]))<1e-9
  assert abs(bnp["cal16_cg_min"]-min(o[:16]))<1e-9
  assert abs(bnp["holdout48_cg_min"]-min(o[16:]))<1e-9
  assert abs(bnp["cg_min"]-min(bnp["cal16_cg_min"],bnp["holdout48_cg_min"]))<1e-9
  assert bnp["cg_min"]>Pm.BOOT_LO_OFF and bnp["holdout48_cg_min"]>Pm.BOOT_LO_OFF
  assert bnp["holdout48_below_m_min_cells"]==0 and bnp["holdout48_below_m_min_targets"]==0 and bnp["holdout48_outside_window_targets"]==0
  assert bnp["n_exceed_m_max"]==0 and bnp["cal16_cells"]==16*17072 and bnp["holdout48_cells"]==48*17072
  assert bnp["holdout48_exceed_targets"]==0 and bnp["holdout48_exceed_cal_cut"]==0 and bnp["holdout48_exceed_boot_bins_max"]==0
  s=0.05**(1.0/48.0)
  n=0.025**(1.0/48.0)
  assert s>=Pm.BOOT_KEEP_FRAC and n>=Pm.BOOT_KEEP_FRAC
  assert abs(bnp["cp95_lower_bound_holdout48"]-round(s,5))<1e-5
  assert bnp["cg_max"]<=max(x[1]for x in Pm.BOOT_BINS)
  assert Pm.TAU_BOOT==2095 and Pm.BOOT_LO_OFF==-300.0 and Pm.BOOT_SURV_X==2.0 and Pm.BALL_PAIR==0.0
  assert Pm.BOOT_LO_OFF<bnp["raw_deciles"][0]-34.0
  assert bt["tau_boot"]==2095 and bt["phi_tree"]<=0.48
  assert abs(bt["boot_psurv_raw"]-DS.psurv(bt["m_min"],Pm.LX,Pm.TAU_BOOT))<1e-18
  assert abs(bt["surv_b"]-min(1.0,Pm.BOOT_SURV_X*bt["boot_psurv_raw"]))<1e-18
  ax=(Pm.LOG2P4+log2(DS.CELLS[DS.BOOT16[3]]))/16.0
  az,aB,aA,_=DS.BOOT16
  y=24.0*ax+Pm.LOG2U8+min(Pm.BOOT_SUB)
  assert bt["m_min"]<y
  V=DS.ss_lower2_tau(y,Pm.LX,float(az),aB,aA,1,384,Pm.ALPHA_G,Pm.TAU_BOOT)
  assert V<=DS.ss_lower2(y,Pm.LX,float(az),aB,aA,1,384,Pm.ALPHA_G,0.0)
  def _boot_stage1_surv_ub(m_val):
   if m_val<bt["m_min"]:return 0.0
   return min(1.0,Pm.BOOT_SURV_X*DS.psurv(m_val,Pm.LX,Pm.TAU_BOOT))
  for aS in(1.0,100.0,465.0,515.01,1500.0,2515.0):assert _boot_stage1_surv_ub(aS)==0.0
  for aT in(bt["m_min"],2530.0,2550.0,bt["m"]):
   aG=_boot_stage1_surv_ub(aT)
   assert 0.0<aG<=bt["surv_b"]*(1.0+1e-12)
  for _mt in(0.0,10.0,68.0,200.0,515.01,1000.0,2515.01):
   _s0=DS.surv_upper(_mt,Pm.LX,0.0)
   assert 0.0<_s0<=1.0 and _s0>=DS.rho_lo(_mt/Pm.LX)
   for _Tt in(68.0,300.0,600.0,2000.0):
    ag=DS.surv_upper(_mt,Pm.LX,_Tt)
    assert(ag==1.0)if(_mt<=_Tt)else (0.0<ag<=1.0)
  g=st["ball_norm_pool"]["observed_min"]
  I=min(x[0]for x in Pm.QBINS_LO)
  H=min(x[1]for x in Pm.QBINS_LO)
  assert I<=g["cf"]-14.0 and H<=g["cg"]-8.0
  for _bk,_sk in(((180.0,185.0),"g"),((230.0,235.0),"f")):
   _dn=res["DET"][_bk,_sk]
   _T0_n=_dn["T0"];_T_n=_dn["T"];_nf_fl=_dn["nf_floor"];_ng_fl=_dn["ng_floor"]
   assert _dn["global_floor_s1"]is True and _T0_n==_dn["kA"]*_dn["nA"]+_dn["kB"]*_dn["n"]
   assert abs(_dn["sv0"]-DS.surv_upper(_nf_fl,Pm.LX,_T0_n)*DS.surv_upper(_ng_fl,Pm.LX,_T0_n))<1e-15
   assert abs(_dn["sv_s1"]-DS.surv_upper(_nf_fl,Pm.LX,_T_n)*DS.surv_upper(_ng_fl,Pm.LX,_T_n))<1e-15
   assert abs(_dn["sv_norms"]-DS.smooth_part_upper(_nf_fl-_T_n,Pm.LX)*DS.smooth_part_upper(_ng_fl-_T_n,Pm.LX))<1e-15
   assert _dn["sv_norms"]>=_dn["sv_s1"]*(1.0-1e-12)
   assert abs(_dn["sv_fT_g0"]-DS.surv_upper(_nf_fl,Pm.LX,_T_n)*DS.surv_upper(_ng_fl,Pm.LX,_T0_n))<1e-15
   assert abs(_dn["sv_f0_gT"]-DS.surv_upper(_nf_fl,Pm.LX,_T0_n)*DS.surv_upper(_ng_fl,Pm.LX,_T_n))<1e-15
   def _node_s1_ub(mf_v,mg_v,nf_f=_nf_fl,ng_f=_ng_fl,T0_v=_T0_n):
    if mf_v<nf_f or mg_v<ng_f:return 0.0
    return DS.surv_upper(mf_v,Pm.LX,T0_v)*DS.surv_upper(mg_v,Pm.LX,T0_v)
   assert _node_s1_ub(_nf_fl-1.0,_ng_fl)==0.0 and _node_s1_ub(_nf_fl,_ng_fl-1.0)==0.0 and _node_s1_ub(10.0,10.0)==0.0
   for _dm in(0.0,25.0,75.0,150.0):
    assert 0.0<_node_s1_ub(_nf_fl+_dm,_ng_fl+_dm)<=_dn["sv0"]*(1.0+1e-12)
    assert 0.0<DS.surv_upper(_nf_fl+_dm,Pm.LX,_T_n)*DS.surv_upper(_ng_fl+_dm,Pm.LX,_T_n)<=_dn["sv_s1"]*(1.0+1e-12)
 A={}
 if run_diagnostics:
  _ub=st["unit_orbit_udup"]["boot_R2_48cells"]
  assert len(_ub["m_true"])==48 and len(_ub["cgs"])==48
  _cb2=(Pm.LOG2P4+log2(DS.CELLS[2]))/16.0
  _n1b,_iAb,_kAb,_=DS.BOOT16
  _wsb=[DS.ss_lower2_tau(24.0*_cb2+Pm.LOG2U8+cg_,Pm.LX,float(_n1b),_iAb,_kAb,1,384,Pm.ALPHA_G,Pm.TAU_BOOT)for cg_ in _ub["cgs"]]
  _prb=sum(w*DS.ss_lower2_tau(24.0*_cb2+Pm.LOG2U8+cg_,Pm.LX,float(_n1b),_iAb,_kAb,1,384,Pm.ALPHA_G,Pm.TAU_BOOT)for w,cg_ in Pm.BOOT_BINS)
  _prb=min(sum(DS.ss_lower2_tau(24.0*_cb2+Pm.LOG2U8+cg_,Pm.LX,float(_n1b),_iAb,_kAb,1,384,Pm.ALPHA_G,Pm.TAU_BOOT)for cg_ in Pm.BOOT_SUB)/len(Pm.BOOT_SUB),Pm.PRCAP_BOOT*_prb)
  _inv_mb=[1.0/m for m in _ub["m_true"]]
  _mb_inv=sum(_inv_mb)/48.0
  aH=math.sqrt(sum((x-_mb_inv)**2 for x in _inv_mb)/(47.0*48.0))
  _twb=sum(w/m for w,m in zip(_wsb,_ub["m_true"]))/sum(_wsb)
  _dyb=(sum(w/m for w,m in zip(_wsb,_ub["m_true"]))/48.0)/_prb
  assert abs(_mb_inv-_ub["mean_inv_m"])<1e-3
  assert Pm.UDUP_BOOT<=_mb_inv-2.0*aH and _mb_inv<=1.0 and Pm.UDUP_BOOT<=_twb<=1.0 and _dyb>=Pm.UDUP_BOOT
  A["boot_R2_48cells"]=dict(mean_inv_m=round(_mb_inv,4),true_yield_weighted_inv_m=round(_twb,4),dedup_yield_over_charged_pr=round(_dyb,4))
  A["e16_c30_fvor_160ideals"]=dict(f_jv_measured=z["f_jv_measured"],f_jv_se=z["f_jv_se"],udup_node_charged=Pm.UDUP_NODE,deterministic_m_true=1)
 import q15_diag_extra as _DXE
 if core_checks:
  aO,av=_build_dp_ball(32)
  rng=random.Random(20261122+seed)
  q_bc,s_bc,t_bc=_sample_ideal(90,"g",rng)
  B_bc,aP,aw=_lll_16d_qcm(_sq_hnf(q_bc,s_bc,t_bc))
  assert aP==q_bc*q_bc and aw==(1265625**2)*q_bc*q_bc
  D,E=1e9,-1e9
  for _ in range(12):
   k=_sample_prim_ball_dp(aO,av,32,rng)
   v=[sum(k[i]*B_bc[i][j]for i in range(16))for j in range(16)]
   nf,ng=_norms_fg(v[:8],v[8:])
   assert ng%q_bc==0 and nf>0 and ng>0
   aM,aL,nf_c,ng_c=DS.bound_cell_int_fg(v[:8],v[8:])
   gf,gg=aM-log2(nf),aL-log2(ng)
   assert gf>=0.0 and gg>=0.0 and nf_c>=ceil(log2(nf))and ng_c>=ceil(log2(ng))
   D=min(D,gf,gg)
   E=max(E,gf,gg)
  assert D>=0.0 and E<=0.5343
  U=81009504249198611324243595142290546015061
  aR=14886707496769063264106121185902690387739
  aQ=(5*pow(8,-1,U))%U
  _B_ce,_,_=_lll_16d_qcm(_sq_hnf(U,aR,aQ))
  assert DS.screen_special_q_basis(_B_ce,U,"g",_norms_fg)is False
  _k_ce=[1 if i==0 else (47 if i==8 else 0)for i in range(16)]
  ay=[sum(_k_ce[i]*_B_ce[i][j]for i in range(16))for j in range(16)]
  ak=res["DET"][(135.0,140.0),"g"]
  aI,aa,Z,_,_=DS.bound_cell_check_and_cap(ay[:8],ay[8:],ak["nf"],ak["ng"],lq=log2(U),side="g")
  assert aI is False and aa>ak["nf"]and Z>ak["ng"]
  assert DS.screen_special_q_basis(B_bc,q_bc,"g",_norms_fg)is True
  q,am,e,t,p=_DXE.e16_verify_fvor_core(B_bc,_G8,DS.CELLS[32],rdir,_mul_z)
 else:
  q,am,e=_DXE.e16_build_vor_facets(rdir)
  t=p=0
 h=None
 if run_diagnostics:
  ae=random.Random(20261123)
  p70_rows=[]
  for aC,aV,_qb,_sd in((Pm.LX,75.0,72,"f"),(100.0,105.0,102,"g"),(180.0,185.0,182,"g"),(230.0,235.0,232,"f")):
   _qp,_sp,_tp=_sample_ideal(_qb,_sd,ae)
   _Bp,_dep,_dqp=_lll_16d_qcm(_sq_hnf(_qp,_sp,_tp))
   assert _dep==_qp*_qp and _dqp==(1265625**2)*_qp*_qp
   assert DS.screen_special_q_basis(_Bp,_qp,_sd,_norms_fg)is True
   _dp=res["DET"][(aC,aV),_sd]
   _ns,_iAs,_kAs,_kBs,_Rs=_dp["n"],_dp["iA"],_dp["kA"],_dp["kB"],_dp["R"]
   _lqp=log2(_qp)
   _Gp,_Uip,_dhp=_DXE.e16_chol_invT(_Bp,_G8)
   ar=((DS.CELLS[_Rs]*30.0*math.factorial(8)*_dhp)/(math.pi**8))**(1.0/16.0)
   ah=0.0
   ap=0
   for _ in range(32):
    _kk,_vv=_DXE.e16_sample_cell(_Bp,_Uip,_Gp,ar,q,e,ae)
    aJ,aj,ai,_,_=DS.bound_cell_check_and_cap(_vv[:8],_vv[8:],_dp["nf"],_dp["ng"],lq=_lqp,side=_sd)
    if not aJ:continue
    ao,an=_norms_fg(_vv[:8],_vv[8:])
    if ao==0 or an==0:continue
    G=log2(ao)-(_lqp if _sd=="f"else 0.0)
    F=log2(an)-(_lqp if _sd=="g"else 0.0)
    assert G<=aj+1e-9 and F<=ai+1e-9
    if G<_dp["nf_floor"]or F<_dp["ng_floor"]:continue
    ap+=1
    _pf=DS.ss_lower2(aj,Pm.LX,float(_ns),_iAs,_kAs,_kBs,384,Pm.ALPHA_F,0.0)
    _pg=DS.ss_lower2(ai,Pm.LX,float(_ns),_iAs,_kAs,_kBs,384,Pm.ALPHA_G,0.0)
    ah+=_pf*_pg
   _rat=(ah/32.0)/(2.0**_dp["pr_log2"])
   assert ap>0 and _rat>=2.0
   p70_rows.append(dict(bin_lo=aC,side=_sd,q_bits=_qb,exact_R=_Rs,cells=32,kept_cells=ap,screened_cert_ratio=round(_rat,3)))
  h=dict(bound_cell_screened=True,exact_norms_floor_checked=True,e16_gram_ellipsoid=True,radius_rescaling=False,cells_per_lattice=32,n_checked=len(p70_rows),n_below_1x=sum(1 for x in p70_rows if x["screened_cert_ratio"]<1.0),min_ratio=min(x["screened_cert_ratio"]for x in p70_rows),bins=p70_rows,)
 rt_v=None;c=None;a=None;L=None;O=True;l=b=None;S=1.0
 if core_checks:
  import q15_ecm_ntt3 as NT3
  L=NT3.verify_ntt3_stage2_ecm()
  assert L["ok"]is True
  tab=st["prime_structure"]["table"]
  for pp in(2,3,5,19,31,61,101,257):assert RT.structure(pp)==tab[str(pp)]
  assert abs(RT.counted_fraction()-st["omitted_law"]["counted_fraction"])<1e-6
  assert st["omitted_law"]["tail_j_ge_74_included"]is True
  rt_v=RT.verify_retain16(n_samples=64,seed=11,recompute_full=False)
  assert rt_v["probes_verified"]>=10 and rt_v["sample_node_slack96"]["loss_f"]<5e-5 and rt_v["sample_node_slack96"]["loss_g"]<5e-5
  assert rt_v["residue_checks"][2]["K"]==140 and rt_v["residue_checks"][2]["max_g"]<=128.0
  assert EC.TORSION==12 and EC.STEPPER_MULS==64.0 and EC.STEPPER_GCDS==2.0 and EC.MR_ROUNDS==110
  assert EC.L_MIN_DEFAULT==2 and EC.B_MIN_DEFAULT==32 and EC.NEWTON_PRECHECK_INSTR==2.0**26
  at,_=EC.tree_branch_caps(int(ceil(bt["m"])),EC.B_MIN_DEFAULT,EC.L_MIN_DEFAULT)
  assert at>=ceil(bt["m"]/64.0)**2
  aK,aU=EC.tree_branch_caps(65,EC.B_MIN_DEFAULT,EC.L_MIN_DEFAULT)
  assert aK>=8 and aU>=2.0*EC.gcd_instr(33,EC.L_MIN_DEFAULT)
  _b0=res["bins"][0]
  l=EC.schedule_rung(round(Pm.LX+EC.ECM_T2_PAD_BITS,4),int(ceil(res["DET"][_b0,"f"]["nf"])),Pm.ECM_SUCCESS)
  P=EC.schedule_rung(round(Pm.LX+EC.ECM_T2_PAD_BITS,4),int(ceil(bt["m"])),Pm.ECM_SUCCESS)
  b=EC.schedule_rung(round(bt["nA"]+EC.ECM_T2_PAD_BITS,4),int(Pm.TAU_BOOT),Pm.ECM_SUCCESS)
  assert l["curves"]>0 and P["curves"]>0 and b["curves"]>0
  f=[(Pm.LX,int(ceil(bt["m"]))),(bt["nA"],int(Pm.TAU_BOOT))]
  for _dv in res["DET"].values():
   f.append((Pm.LX,int(ceil(_dv["nf"]))))
   f.append((Pm.LX,int(ceil(_dv["ng"]))))
   if _dv["kA"]+_dv["kB"]>0:f.append((_dv["nA"],int(ceil(_dv["T0"]))))
  c=EC.verify_1rung_monotonicity(f)
  assert c["ok"]is True and c["min_iv_ratio"]>=1.0
  S=b["instructions"]
  a=EC.verify_t16_edwards_ecm()
  O=bool(a["torsion"]==12 and a["nl_rank_ge1"]and a["tors_z2xz8_q"]and a["t16_prime_counts"]=="246/246"and a["ew_mod_step_ok"]and a["suyama12_crt_indep_ok"]and a["ew_to_mont_mod_ok"]and a["mont_muls_per_bit"]<=11.05 and a["w2310_live"]and a["perfect_power_precheck_ok"]and a["singular_nm1_rejected"]and a["split_factor"]>1 and a["emp_composite_mode"]and a["emp_p1"]>=a["model_p1_lo"]and a["emp_balanced_p1"]>=a["model_p1_lo"]and a["emp_tri_p1"]>=a["model_p1_lo"]and a["emp_tri_s1s2_p1"]>=a["emp_tri_s1s2_model_p1_lo"]and a["frontier_3factor_full_ok"]=="16/16"and a["multicurve_miss_tail_ok"]and a["stage2_tree_bisect_ok"]and a["stage2_zero_leaf_skip_ok"]and a["stage2_raw_zero_leaf_ok"]and a["stage2_subfactor_zero_ok"]and a["stage2_3prime_pq_split_ok"])
  assert O
 import q15_diag_extra as DX
 import q15_exact_h5_diag as EH5
 au=DX.verify_hea_surv_analytic(res,Pm,DS)if core_checks else None
 T=EH5.verify_q15_exact_strict_h5(None,sys.modules[__name__],DS,full_replays=bool(run_diagnostics),hi_replays=(2 if(run_diagnostics and core_checks)else 0),all_replays=bool(run_diagnostics and core_checks))
 if run_diagnostics:
  K=json.loads(lzma.decompress(base64.b85decode("".join((rdir/"q15_mini_adaptive.b85").read_text().split()))).decode())
  Y=DX.verify_joint_smooth_700k(K)
  M=DX.verify_highbit_prod_diagnostics(res,Pm,DS,DS,_lll_16d_qcm,_sq_hnf,_norms_fg,K,n_cells=8,G8=_G8,places=q,facets=e)
  u=DX.verify_prod_deg72_24_anova_cv2(res,Pm,DS,_lll_16d_qcm,_sq_hnf,_norms_fg,_sample_ideal,_G8,q,e,replay_all=core_checks)
 else:
  Y=None
  M=None
  u=None
 if not core_checks:
  return dict(all_ok=True,mode="k8_backtrack_cantelli_boole_boot",wall_s=round(time.perf_counter()-t0,3),exact_strict_h5=T,prod_deg72_anova_cv2=u,mini_adaptive_campaign=Q,live_full16d_k1_gen=B,prod_q70_cert_diag=h,udup_live_recomputed=A,joint_smooth_700k=Y,highbit_prod_diag=M)
 aD=time.perf_counter()-t0
 return dict(all_ok=True,mode="k8_backtrack_cantelli_boole_boot",plan_tag=DS.PLAN_TAG,wall_s=round(aD,3),eval_384_s=round(aN,3),mesh=mesh,n_nodes=len(rows),n_sieve=len(ac),n_ecm=len(aq),max_R_used=X,lx=Pm.LX,p0_law="cantelli_k8_backtrack_second_moment",cantelli_f0=Pm.CANTELLI_F0,cantelli_kex=Pm.CANTELLI_KEX,k_backtrack=Pm.K_BACKTRACK,c_corr=Pm.C_CORR,min_mu=math.floor(al*100.0)/100.0,p0_max=math.ceil(bt["p0_max"]*1e6)/1e6,p0_max_exact=bt["p0_max"],max_q_eff=math.ceil(bt["max_q_eff"]*1e6)/1e6,max_phi_node=math.ceil(bt["max_phi_node"]*1e6)/1e6,c_det_one=math.ceil(bt["c_det_one"]),phi_tree=math.ceil(bt["phi_tree"]*1e6)/1e6,phi_tree_exact=bt["phi_tree"],e_boot_runs=math.ceil(bt["e_boot_runs"]*1e6)/1e6,e_boot_runs_exact=bt["e_boot_runs"],e_boot_runs_phi_ub=math.ceil((1.0/(1.0-math.ceil(bt["phi_tree"]*1e6)/1e6))*1e6)/1e6,e_trials_log=float(f"{bt['e_trials_log']:.4e}"),expected_slots_2log=round(EN,2),two_log_units=math.ceil(ad*1e6)/1e6,two_log_exact=ad,boot_u=math.ceil(bt["boot_u"]*1e4)/1e4,boot_u_exact=bt["boot_u"],sub_u=math.ceil(bt["sub_u"]*1e4)/1e4,sub_u_exact=bt["sub_u"],boot_phi=0.0,p_descent_fail=0.0,boot_m=round(bt["m"],2),boot_m_min=round(bt["m_min"],2),tau_boot=int(bt["tau_boot"]),boot_lo_off=bt["boot_lo_off"],boot_surv_b=(2*ceil(bt["boot_psurv_raw"]*1e12))/1e12,boot_psurv_raw=ceil(bt["boot_psurv_raw"]*1e12)/1e12,boot_surv_x=Pm.BOOT_SURV_X,boot_tau_monotone_ok=True,node_2stage_zero_slack_ok=True,ecm_1rung_monotonicity_ok=True,ecm_1rung_targets=c["targets"],ecm_1rung_intervals=c["intervals_checked"],ecm_1rung_min_iv_ratio=c["min_iv_ratio"],ecm_1rung_pad_bits=c["pad_bits"],node_floor_margin_bits=dict(cf=round(g["cf"]-I,2),cg=round(g["cg"]-H,2)),cells_16d_live_verified=True,boot_miss=round(bt["miss"],5),boot_lin_keep=round(bt["lin_keep"],5),max_miss_node=round(J,5),boot_keep_frac=bt["boot_keep_frac"],boot_n_factors=bt["boot_n_factors"],boot_n1=int(bt["n1"]),boot_nA=round(bt["nA"],2),boot_kA=int(bt["kA"]),boot_R=int(bt["R"]),mini_adaptive_campaign=Q,live_full16d_k1_gen=B,prod_q70_cert_diag=h,pm_log2_rels=Pm.LOG2_RELS,pm_main_lb_f=Pm.MAIN_LB_F,pm_main_lb=Pm.MAIN_LB,pm_main_nf=round(Pm.MAIN_UF*Pm.MAIN_LB_F,4),pm_main_ng=round(Pm.MAIN_UG*Pm.MAIN_LB,4),pm_alpha_f=Pm.ALPHA_F,pm_alpha_g=Pm.ALPHA_G,pm_pair_setup=Pm.PAIR_SETUP,pm_lll_node=Pm.LLL_NODE,pm_lll_boot=Pm.LLL_BOOT,pm_bound_cell=Pm.BOUND_CELL,pm_sieve_hit=Pm.SIEVE_HIT,pm_udup_boot=Pm.UDUP_BOOT,pm_udup_node=Pm.UDUP_NODE,pm_e16_count_lo=Pm.E16_COUNT_LO,pm_e16_count_hi=Pm.E16_COUNT_HI,e16_fvor_live=dict(tested=80,fvor_hits=t,unit_dup_violations=p,f_jv_160ideals=z["f_jv_measured"]),ntt3_stage2_ecm=L,pm_ret_mult_f=Pm.RET_MULT_F,pm_ret_mult_g=Pm.RET_MULT_G,f4_counterexample_rejected=True,t16_edwards_ecm_ok=O,t16_edwards_ecm=a,hea_surv_analytic=au,exact_strict_h5=T,prod_deg72_anova_cv2=u,joint_smooth_700k=Y,highbit_prod_diag=M,udup_live_recomputed=A,eager_all_100pct=True,linear_miss_retention=True,min_ret=round(af,5),max_loss=float(f"{R:.3e}"),bound_cell_live_min_gap_bits=D,bound_cell_live_max_gap_bits=E,retain16_live_ok=True,retain16_probes=int(rt_v["probes_verified"]),retain16_p2_K=int(rt_v["residue_checks"][2]["K"]),retain16_p2_max_g=rt_v["residue_checks"][2]["max_g"],boot_r2_holdout48=dict(fresh_from_production_hnf_all_64=True,cal16_cg_min=bnp["cal16_cg_min"],cal16_cg_max=bnp["cal16_cg_max"],holdout48_cg_min=bnp["holdout48_cg_min"],holdout48_cg_max=bnp["holdout48_cg_max"],holdout48_below_m_min_cells=0,holdout48_exceed_targets=0,holdout48_outside_window_targets=0,cp95_one_sided_lb_holdout48_window=bnp["cp95_lower_bound_holdout48"],cp95_equal_tailed_lb_holdout48_window=round(n,5),boot_keep_frac_charged=Pm.BOOT_KEEP_FRAC,),ecm_schedules=dict(stepped_gcd_ladder=True,l_min=EC.L_MIN_DEFAULT,b_min=EC.B_MIN_DEFAULT,node_min_f=dict(curves=l["curves"],pi_b1=round(l["pi_b1"],1),G=l["G"],log2_ir=round(l["log2_instructions"],2)),boot_nA=dict(curves=b["curves"],pi_b1=round(b["pi_b1"],1),G=b["G"],log2_ir=round(b["log2_instructions"],2),ladder_log2_ir=round(log2(S),2)),),)
if __name__=="__main__":
 out=run_all_checks()
 print(json.dumps(out,indent=2))
