import base64
import cmath
import json
import lzma
import math
import random
import time
from collections import defaultdict
from pathlib import Path
U_T=- 5
P_T=7207
R_T=601
LB_T=10
NA_T=16
NB_T=26
KA_T=6
KB_T=1
T_G_BITS=40
T_F_BITS=88
MU_MESH=32
MU_IA=12
ALPHA_F_PROD=2.74
ALPHA_G_PROD=0.77
B_FB=1<<LB_T
B_NA=1<<NA_T
B_NB=1<<NB_T
B_SQ=B_NA*B_NA
B_NB2=B_NB*B_NB
T_G=1<<T_G_BITS
T_F=1<<T_F_BITS
_MAX_Q2W_BITS=KA_T*NA_T+KB_T*NB_T
def _primes(n):
 s=bytearray(b"\x01")*(n+1)
 s[0:2]=b"\x00\x00"
 for i in range(2,math.isqrt(n)+1):
  if s[i]:
   s[i*i::i]=b"\x00"*((n-i*i)//i+1)
 return [i for i in range(2,n+1) if s[i]]
def _prod(xs):
 xs=list(xs)
 while len(xs)>1:
  xs=[xs[i]*xs[i+1] if i+1<len(xs) else xs[i] for i in range(0,len(xs),2)]
 return xs[0] if xs else 1
_PS_NA=_primes(B_NA)
_P_FB=_prod([p for p in _PS_NA if p<=B_FB])
_PW1=_prod([p for p in _PS_NA if B_FB<p<=8192])
_PW2=_prod([p for p in _PS_NA if 8192<p<=B_NA])
_B16_3=([((i,1),) for i in range(16)]+[((i,1),(j,s)) for i in range(16) for j in range(i+1,16) for s in (1,- 1)]+[((i,1),(j,sj),(k,sk)) for i in range(16) for j in range(i+1,16) for k in range(j+1,16) for sj in (1,- 1) for sk in (1,- 1)])
def _brent(n):
 if n%2==0: return 2
 if n%3==0: return 3
 for c in (1,2,3,5,7,11):
  y,m,g,r,q=2,32,1,1,1
  while g==1 and r<=512:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(m,r-k)):y=(y*y+c)%n;q=(q*abs(x-y))%n
    g=math.gcd(q,n);k+=m
   r<<=1
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=math.gcd(abs(x-ys),n)
  if 1<g<n: return g
 return n
def _brent_sm(n):
 for c in range(1,24):
  y,m,g,r,q=2,64,1,1,1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(m,r-k)):y=(y*y+c)%n;q=(q*abs(x-y))%n
    g=math.gcd(q,n);k+=m
   r<<=1
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=math.gcd(abs(x-ys),n)
  if 1<g<n: return g
 return n
def _strip_fb(n):
 g=math.gcd(n,_P_FB)
 while g>1:
  n//=g
  g=math.gcd(n,g)
 return n
def _q2w_precheck(n,isp):
 if n==1:
  return True,1,[]
 if n.bit_length()>_MAX_Q2W_BITS:
  return False,0,[]
 cA=0
 lps=[]
 for PW in (_PW1,_PW2):
  g=math.gcd(n,PW)
  while g>1:
   n//=g
   stk=[g]
   while stk:
    x=stk.pop()
    if x<(1<<20) or isp(x):
     cA+=1
     if cA>KA_T:
      return False,0,[]
     lps.append(x)
    else:
     d=_brent(x)
     stk.append(d)
     stk.append(x//d)
   g=math.gcd(n,g)
  if n==1:
   return True,1,lps
  if n.bit_length()>(KA_T-cA)*NA_T+KB_T*NB_T:
   return False,0,[]
 if n<B_SQ:
  if n<=B_NB:
   lps.append(n)
   return True,1,lps
  return False,0,[]
 if n>B_NB2 or isp(n):
  return False,0,[]
 return True,n,lps
def _q2w_finish(rem,lps,isp):
 if rem==1:
  return True,lps
 stk=[rem]
 cB=0
 out=list(lps)
 while stk:
  m=stk.pop()
  if m==1:
   continue
  if m<B_SQ or isp(m):
   if m>B_NB:
    return False,[]
   cB+=1
   if cB>KB_T:
    return False,[]
   out.append(m)
   continue
  d=_brent(m)
  if d==m:
   return False,[]
  stk.append(d)
  stk.append(m//d)
 return True,out
def _phi15_roots(q):
 gp=2
 while True:
  r=pow(gp,(q- 1)//15,q)
  if pow(r,3,q)!=1 and pow(r,5,q)!=1:
   break
  gp+=1
 return sorted(pow(r,e,q) for e in (1,2,4,7,8,11,13,14))
def _is_oh_coprime(a,b,mul_z,norm_q15):
 if math.gcd(*a,*b)>1:
  return False
 na=abs(norm_q15(a))
 nb=abs(norm_q15(b))
 if na==0 or nb==0:
  return False
 g=math.gcd(na,nb)
 if g==1:
  return True
 rows=[]
 for vec in (a,b):
  cur=[x%g for x in vec]
  for k in range(8):
   rows.append(cur)
   if k<7:
    t=cur[7]
    cur=[(-t)%g,(cur[0]+t)%g,cur[1],(cur[2]-t)%g,(cur[3]+t)%g,(cur[4]-t)%g,cur[5],(cur[6]+t)%g]
 for i in range(8):
  r=[0]*8
  r[i]=g
  rows.append(r)
 piv=[None]*8
 for r in rows:
  for c in range(8):
   x=r[c]%g
   if x==0:
    continue
   if piv[c] is None:
    piv[c]=[v%g for v in r]
    break
   p=piv[c]
   a0,b0=p[c],x
   u0,v0,u1,v1=1,0,0,1
   while b0:
    q0=a0//b0
    a0,b0=b0,a0-q0*b0
    u0,u1=u1,u0-q0*u1
    v0,v1=v1,v0-q0*v1
   piv[c]=[(u0*p[j]+v0*r[j])%g for j in range(8)]
   r=[(u1*p[j]+v1*r[j])%g for j in range(8)]
 return all(piv[c] is not None and math.gcd(piv[c][c],g)==1 for c in range(8))
def _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
 for p,bad_st in miss_g_by_p.items():
  if ng%p==0:
   for s,t in bad_st:
    av=bv=0
    sp=1
    for c in range(8):
     av=(av+aa[c]*sp)%p
     bv=(bv+bb[c]*sp)%p
     sp=(sp*s)%p
    if bv!=0 and (av-t*bv)%p==0:
     return True
 for p,bad_st in miss_f_by_p.items():
  if nf%p==0:
   for s,t in bad_st:
    av=bv=0
    sp=1
    for c in range(8):
     av=(av+aa[c]*sp)%p
     bv=(bv+bb[c]*sp)%p
     sp=(sp*s)%p
    if bv!=0 and (av-t*bv)%p==0:
     return True
 return False
def _verify_ideal(side_int,q,s,t,isp):
 assert q>0 and q%15==1 and isp(q),f"invalid q={q}"
 assert pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1,f"invalid Phi15 root s={s} mod {q}"
 w=pow(s,5,q)
 if side_int==0:
  assert (pow(t,3,q)-U_T*w*w)%q==0,f"invalid g root ({q},{s},{t})"
 else:
  t3=pow(t,3,q)
  assert (pow(t3,3,q)+(w+1)*pow(t3,2,q)+t3-w)%q==0,f"invalid f root ({q},{s},{t})"
def _find_deg1_child(cside,cq,av,bv,isp):
 if cq%15!=1 or not isp(cq):
  return None
 for s in _phi15_roots(cq):
  a0=b0=0
  sp=1
  for c in range(8):
   a0=(a0+av[c]*sp)%cq
   b0=(b0+bv[c]*sp)%cq
   sp=(sp*s)%cq
  if b0==0:
   continue
  t=(a0*pow(b0,- 1,cq))%cq
  if t==0:
   continue
  w=pow(s,5,cq)
  if cside==0:
   if (pow(t,3,cq)-U_T*w*w)%cq==0:
    return (0,cq,s,t)
  else:
   t3=pow(t,3,cq)
   if (pow(t3,3,cq)+(w+1)*pow(t3,2,cq)+t3-w)%cq==0:
    return (1,cq,s,t)
 return None
def _sqr_z(a):
 a0,a1,a2,a3,a4,a5,a6,a7=a
 c0=a0*a0
 c1=2*a0*a1
 c2=2*a0*a2+a1*a1
 c3=2*(a0*a3+a1*a2)
 c4=2*(a0*a4+a1*a3)+a2*a2
 c5=2*(a0*a5+a1*a4+a2*a3)
 c6=2*(a0*a6+a1*a5+a2*a4)+a3*a3
 c7=2*(a0*a7+a1*a6+a2*a5+a3*a4)
 c8=2*(a1*a7+a2*a6+a3*a5)+a4*a4
 c9=2*(a2*a7+a3*a6+a4*a5)
 c10=2*(a3*a7+a4*a6)+a5*a5
 c11=2*(a4*a7+a5*a6)
 c12=2*a5*a7+a6*a6
 c13=2*a6*a7
 c14=a7*a7
 c13+=c14;c11-=c14;c10+=c14;c9-=c14;c7+=c14;c6-=c14
 c12+=c13;c10-=c13;c9+=c13;c8-=c13;c6+=c13;c5-=c13
 c11+=c12;c9-=c12;c8+=c12;c7-=c12;c5+=c12;c4-=c12
 c10+=c11;c8-=c11;c7+=c11;c6-=c11;c4+=c11;c3-=c11
 c9+=c10;c7-=c10;c6+=c10;c5-=c10;c3+=c10;c2-=c10
 c8+=c9;c6-=c9;c5+=c9;c4-=c9;c2+=c9;c1-=c9
 c7+=c8;c5-=c8;c4+=c8;c3-=c8;c1+=c8;c0-=c8
 return [c0,c1,c2,c3,c4,c5,c6,c7]
def _fast_norm_q15(a,mul_z):
 v0,v1,v2,v3,v4,v5,v6,v7=a
 if not (v0 or v1 or v2 or v3 or v4 or v5 or v6 or v7):
  return 0
 p1=mul_z(a,(v0-v2-v6+v7,v2+v4-v7,-v3+v6,-v2-v6,v1+v2-v7,-v2+v5+v7,-v6,v2-v3+v6-v7))
 v0,v1,v2,v3,v4,v5,v6,v7=p1
 q=mul_z(p1,(v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6))
 c0,c1=q[0],q[5]
 return c0*c0-c0*c1+c1*c1
def _miss_kappa_tables(DS,miss_f_by_p,miss_g_by_p):
 mf_items=[(len(sts)/p,math.log2(p)/float(NB_T)) for p,sts in sorted(miss_f_by_p.items())]
 mg_items=[(len(sts)/p,math.log2(p)/float(NB_T)) for p,sts in sorted(miss_g_by_p.items())]
 mf_cache,mg_cache={},{}
 def get_mf(bf):
  v=mf_cache.get(bf)
  if v is None:
   u=bf/float(NB_T)
   v=sum(w*DS.kappa(u,t) for w,t in mf_items)
   mf_cache[bf]=v
  return v
 def get_mg(bg):
  v=mg_cache.get(bg)
  if v is None:
   u=bg/float(NB_T)
   v=sum(w*DS.kappa(u,t) for w,t in mg_items)
   mg_cache[bg]=v
  return v
 return get_mf,get_mg
def _scan_ideal(V,DS,side_int,q0,s0,t0,miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=None,quotas=None):
 mul_z,isp=V._mul_z,V._is_prime
 _fnq=_fast_norm_q15;_sqr=_sqr_z;_gcd=math.gcd;_l2=math.log2;_ceil=math.ceil;_sfb=_strip_fb
 norm_q15= lambda v:_fnq(v,mul_z)
 R_mat=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0]
 Ra=[r[:8] for r in R_mat]+[[-x for x in r[:8]] for r in R_mat]
 Rb=[r[8:] for r in R_mat]+[[-x for x in r[8:]] for r in R_mat]
 seen_all=set()
 seen_raw=set()
 m_raw=m_2core=surv=0
 mu_raw=mu_2c=0.0
 first_rel=None
 sec4=[0,0,0,0]
 sc=[0,0,0,0,0,0]
 qh=[0,0,0,0,0,0]
 qcap=quotas if quotas is not None else (10**9,)*6
 get_mf,get_mg=miss_fns if (miss_fns is not None and not first_only) else (None,None)
 ss_tau=DS.ss_lower2_tau if get_mf is not None else None
 ssf_c={};ssg_c={}
 _lb_f=float(LB_T);_nb_f=float(NB_T);_tf_f=float(T_F_BITS);_tg_f=float(T_G_BITS)
 for _isp,sp in enumerate(_B16_3):
  if sc[0]>=qcap[0]:
   qh[0]+=1
   break
  lsp=len(sp)
  if lsp==1:
   i0=sp[0][0];aa,bb=Ra[i0],Rb[i0]
  elif lsp==2:
   i0,i1=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16);a0,a1,b0,b1=Ra[i0],Ra[i1],Rb[i0],Rb[i1]
   aa=(a0[0]+a1[0],a0[1]+a1[1],a0[2]+a1[2],a0[3]+a1[3],a0[4]+a1[4],a0[5]+a1[5],a0[6]+a1[6],a0[7]+a1[7])
   bb=(b0[0]+b1[0],b0[1]+b1[1],b0[2]+b1[2],b0[3]+b1[3],b0[4]+b1[4],b0[5]+b1[5],b0[6]+b1[6],b0[7]+b1[7])
  else:
   i0,i1,i2=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16),sp[2][0]+(0 if sp[2][1]==1 else 16)
   a0,a1,a2,b0,b1,b2=Ra[i0],Ra[i1],Ra[i2],Rb[i0],Rb[i1],Rb[i2]
   aa=(a0[0]+a1[0]+a2[0],a0[1]+a1[1]+a2[1],a0[2]+a1[2]+a2[2],a0[3]+a1[3]+a2[3],a0[4]+a1[4]+a2[4],a0[5]+a1[5]+a2[5],a0[6]+a1[6]+a2[6],a0[7]+a1[7]+a2[7])
   bb=(b0[0]+b1[0]+b2[0],b0[1]+b1[1]+b2[1],b0[2]+b1[2]+b2[2],b0[3]+b1[3]+b2[3],b0[4]+b1[4]+b2[4],b0[5]+b1[5]+b2[5],b0[6]+b1[6]+b2[6],b0[7]+b1[7]+b2[7])
  if not (aa[0] or aa[1] or aa[2] or aa[3] or aa[4] or aa[5] or aa[6] or aa[7]) or not (bb[0] or bb[1] or bb[2] or bb[3] or bb[4] or bb[5] or bb[6] or bb[7]):
   continue
  sc[0]+=1
  a3,b3=mul_z(_sqr(aa),aa),mul_z(_sqr(bb),bb)
  x0,x1,x2,x3,x4,x5,x6,x7=b3
  ngr=abs(_fnq((a3[0]-U_T*(-x0+x3+x4+x5),a3[1]-U_T*(-x1-x3+x6),a3[2]-U_T*(-x2-x4+x7),a3[3]-U_T*x4,a3[4]-U_T*(-x3-x4),a3[5]-U_T*(-x0+x3),a3[6]-U_T*(-x1+x4),a3[7]-U_T*(-x2-x3-x4)),mul_z))
  if side_int==0:
   if ngr%q0!=0:
    continue
   ng=ngr//q0
  else:
   ng=ngr
  if ng<=0:
   continue
  ng_rem=_sfb(ng)
  ng_ok_ea=(ng_rem<=T_G)
  if first_only and not ng_ok_ea:
   continue
  if get_mf is None and not ng_ok_ea:
   continue
  if ng_ok_ea:
   if sc[1]>=qcap[1]:
    qh[1]+=1
    if get_mf is None:
     continue
    ng_ok_ea=False
   else:
    sc[1]+=1
  u0,u1,u2,u3,u4,u5,u6,u7=_sqr(a3);y0,y1,y2,y3,y4,y5,y6,y7=_sqr(b3)
  m1=mul_z(a3,(u0+y0,u1+y1,u2+y2,u3+y3,u4+y4,u5+y5,u6+y6,u7+y7))
  m2=mul_z(b3,(u0-u3-u4-u5+y3+y4+y5,u1+u3-u6-y3+y6,u2+u4-u7-y4+y7,-u4+y3+y4,u3+u4-y3,u0-u3-y0+y3+y5,u1-u4-y1+y4+y6,u2+u3+u4-y2-y3-y4+y7))
  nfr=abs(_fnq((m1[0]+m2[0],m1[1]+m2[1],m1[2]+m2[2],m1[3]+m2[3],m1[4]+m2[4],m1[5]+m2[5],m1[6]+m2[6],m1[7]+m2[7]),mul_z))
  if side_int==1:
   if nfr%q0!=0:
    continue
   nf=nfr//q0
  else:
   nf=nfr
  if nf<=0:
   continue
  is_coprime=None
  if get_mf is not None and (nf,ng) not in seen_all:
   seen_all.add((nf,ng))
   is_coprime=True if _gcd(nfr,ngr)==1 else _is_oh_coprime(aa,bb,mul_z,norm_q15)
   if is_coprime:
    bf=_ceil(2.0*_l2(nf))*0.5
    bg=_ceil(2.0*_l2(ng))*0.5
    pf_s=ssf_c.get(bf)
    if pf_s is None:
     pf_s=ss_tau(bf,_lb_f,_nb_f,MU_IA,KA_T,KB_T,MU_MESH,ALPHA_F_PROD,_tf_f);ssf_c[bf]=pf_s
    pg_s=ssg_c.get(bg)
    if pg_s is None:
     pg_s=ss_tau(bg,_lb_f,_nb_f,MU_IA,KA_T,KB_T,MU_MESH,ALPHA_G_PROD,_tg_f);ssg_c[bg]=pg_s
    p_pt=pf_s*pg_s
    mu_raw+=p_pt
    mu_2c+=p_pt*max(0.0,1.0-get_mf(bf)-get_mg(bg))
  if not ng_ok_ea:
   continue
  if sc[2]>=qcap[2]:
   qh[2]+=1
   continue
  sc[2]+=1
  nf_rem=_sfb(nf)
  if nf_rem>T_F:
   continue
  if sc[3]>=qcap[3]:
   qh[3]+=1
   continue
  sc[3]+=1
  surv+=1
  if (nf,ng) in seen_raw:
   continue
  ok_g,rem_g,lpg_a=_q2w_precheck(ng_rem,isp)
  if not ok_g:
   continue
  if sc[4]>=qcap[4]:
   qh[4]+=1
   continue
  sc[4]+=1
  ok_f,rem_f,lpf_a=_q2w_precheck(nf_rem,isp)
  if not ok_f:
   continue
  if sc[5]>=qcap[5]:
   qh[5]+=1
   continue
  sc[5]+=1
  ok_g2,lpg=_q2w_finish(rem_g,lpg_a,isp)
  if not ok_g2:
   continue
  ok_f2,lpf=_q2w_finish(rem_f,lpf_a,isp)
  if not ok_f2:
   continue
  if is_coprime is None:
   is_coprime=True if _gcd(nfr,ngr)==1 else _is_oh_coprime(aa,bb,mul_z,norm_q15)
  if not is_coprime:
   continue
  seen_raw.add((nf,ng))
  m_raw+=1
  if not _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
   m_2core+=1
   sec4[_isp&3]+=1
   if first_rel is None:
    first_rel=(aa,bb,nf,ng,lpf,lpg)
    if first_only:
     return m_raw,m_2core,surv,mu_raw,mu_2c,first_rel,sec4,sc,qh
 assert 0<=m_2core<=m_raw<=surv
 return m_raw,m_2core,surv,mu_raw,mu_2c,first_rel,sec4,sc,qh
def _roots_q(RT,poly,q):
 P=[c%q for c in poly]
 while P and P[- 1]==0:P.pop()
 if len(P)<=1: return []
 xq=RT.ppowmod([0,1],q,P,q)
 if len(xq)<2:xq+=[0]*(2-len(xq))
 xq[1]=(xq[1]- 1)%q;G=RT.pgcd(P,xq,q);out=[]
 def sp(F):
  if len(F)<=1: return
  if len(F)==2:out.append((-F[0]*pow(F[1],q- 2,q))%q); return
  for c in range(1,80):
   H=RT.ppowmod([c%q,1],(q- 1)//2,F,q) or [0];H[0]=(H[0]- 1)%q;D=RT.pgcd(F,H,q)
   if 1<len(D)<len(F):
    sp(D);Q=list(F);dD=len(D)- 1;iD=pow(D[- 1],q- 2,q);qt=[0]*(len(F)-len(D)+1)
    for i in range(len(qt)- 1,- 1,- 1):
     ck=(Q[i+dD]*iD)%q;qt[i]=ck
     for j in range(dD+1):Q[i+j]=(Q[i+j]-ck*D[j])%q
    sp(qt); return
 sp(G); return sorted(set(out))
def _verify_strict_c3_deg48_and_deg72_barrier(V_mod,DS_mod,seed=20261207,n_pf=8,n_pg=6,qb=18):
 t0=time.perf_counter();RT=V_mod.RT;isp,mul_z=V_mod._is_prime,V_mod._mul_z;nq= lambda v:_fast_norm_q15(v,mul_z)
 _Z15=[[cmath.exp(2j*math.pi*k*j/15.0) for j in range(8)] for k in (1,2,4,7)]
 _WC=[cmath.exp(2j*math.pi*k*5/15.0) for k in (1,2,4,7)];_W2C=[w*w for w in _WC];_WP1C=[w+1.0 for w in _WC]
 n2= lambda z:z.real*z.real+z.imag*z.imag
 def _emb(B): return [tuple(sum(r[j]*_Z15[m][j] for j in range(8)) for m in range(4))+tuple(sum(r[8+j]*_Z15[m][j] for j in range(8)) for m in range(4)) for r in B]
 def _ept(E,sp):
  if len(sp)==1: return E[sp[0][0]]
  if len(sp)==2:e0,e1=E[sp[0][0]],E[sp[1][0]];s1=sp[1][1]; return tuple(e0[k]+s1*e1[k] for k in range(8))
  e0,e1,e2=E[sp[0][0]],E[sp[1][0]],E[sp[2][0]];s1,s2=sp[1][1],sp[2][1]; return tuple(e0[k]+s1*e1[k]+s2*e2[k] for k in range(8))
 rho_t=[DS_mod.rho_lo(1.0+i*0.01) for i in range(601)]
 rlo= lambda u:1.0 if u<=1.0 else (rho_t[int(math.ceil((u- 1.0)*100.0))] if u<=7.0 else DS_mod.rho_lo(u))
 def _malpha(mode,uv):
  af=ag=0.0
  for p in _primes(500):
   lp=math.log2(p);af+=lp/(p- 1);ag+=lp/(p- 1)
   if p%15==1:
    w1=pow(_phi15_roots(p)[0],5,p);nf_t=ng_t=0
    for w in (w1,(w1*w1)%p):
     zp=[(-w)%p,1,1] if mode=="f6" else [(-w)%p,1,(w+1)%p,1]
     nf_t+=4*sum(3 for z in _roots_q(RT,zp,p) if z and pow(z,(p- 1)//3,p)==1)
     rhs=(uv*w*w)%p;ng_t+=12 if (rhs and pow(rhs,(p- 1)//3,p)==1) else 0
    af-=(nf_t*p/(p*p- 1))*lp;ag-=(ng_t*p/(p*p- 1))*lp
  return af,ag
 u2=- 2;p2=37;r2=13;w2p=10;x3p=(u2*w2p*w2p)%p2
 assert ((u2- 1)**2*(u2**4-u2**2+1))//3+u2==p2 and u2**4-u2**2+1==r2 and isp(p2) and isp(r2)
 assert (w2p*w2p+w2p+1)%p2==0 and (pow(x3p,3,p2)+(w2p+1)*pow(x3p,2,p2)+x3p-w2p)%p2==0 and pow(x3p,(p2- 1)//3,p2)!=1
 af9,ag3=_malpha("f9",u2);rng2=random.Random(seed^0x7224);phase=[];T2=[-u2*w for w in _W2C]
 for qbi,sd in ((24,1),(24,0),(48,1),(64,1)):
  lo,hi=1<<(qbi- 1),(1<<qbi)- 1
  while True:
   q=rng2.randrange(lo|1,hi,2);q-=(q- 1)%15
   if q<lo or not isp(q): continue
   s=_phi15_roots(q)[0];w=pow(s,5,q);t=None
   if sd==0:
    rhs=(u2*w*w)%q
    if rhs and pow(rhs,(q- 1)//3,q)==1:
     rts=_roots_q(RT,[(-rhs)%q,0,0,1],q)
     if rts:t=rts[0]
   else:
    for z in _roots_q(RT,[(-w)%q,1,(w+1)%q,1],q):
     if z and pow(z,(q- 1)//3,q)==1:
      rts=_roots_q(RT,[(-z)%q,0,0,1],q)
      if rts:t=rts[0]; break
   if t is not None: break
  E=_emb(V_mod._lll_16d_qcm(V_mod._sq_hnf(q,s,t))[0]);qbf=math.log2(q);seen=set();mu3=0.0
  W0,W1,W2,W3=_WC;WP0,WP1,WP2,WP3=_WP1C;T20,T21,T22,T23=T2
  def _ev2(a0,a1,a2,a3,b0,b1,b2,b3):
   nonlocal mu3
   a03,b03=a0*a0*a0,b0*b0*b0;a13,b13=a1*a1*a1,b1*b1*b1;a23,b23=a2*a2*a2,b2*b2*b2;a33,b33=a3*a3*a3,b3*b3*b3
   f0=a03*(a03*a03+WP0*a03*b03+b03*b03)-W0*b03*b03*b03;g0=a03+T20*b03
   f1=a13*(a13*a13+WP1*a13*b13+b13*b13)-W1*b13*b13*b13;g1=a13+T21*b13
   f2=a23*(a23*a23+WP2*a23*b23+b23*b23)-W2*b23*b23*b23;g2=a23+T22*b23
   f3=a33*(a33*a33+WP3*a33*b33+b33*b33)-W3*b33*b33*b33;g3=a33+T23*b33
   pf=(f0.real*f0.real+f0.imag*f0.imag)*(f1.real*f1.real+f1.imag*f1.imag)*(f2.real*f2.real+f2.imag*f2.imag)*(f3.real*f3.real+f3.imag*f3.imag)
   pg=(g0.real*g0.real+g0.imag*g0.imag)*(g1.real*g1.real+g1.imag*g1.imag)*(g2.real*g2.real+g2.imag*g2.imag)*(g3.real*g3.real+g3.imag*g3.imag)
   if pf>0.5 and pg>0.5:
    bf=math.log2(pf)-(qbf if sd else 0.0);bg=math.log2(pg)-(0.0 if sd else qbf);kk=(round(bf,5),round(bg,5))
    if kk not in seen:seen.add(kk);mu3+=rlo(max(1.0,(bf+af9)/qbf))*rlo(max(1.0,(bg+ag3)/qbf))
  for i in range(16):
   ei=E[i];_ev2(*ei)
   for j in range(i+1,16):
    ej=E[j]
    for s1 in (1,- 1):
     v0=ei[0]+s1*ej[0];v1=ei[1]+s1*ej[1];v2=ei[2]+s1*ej[2];v3=ei[3]+s1*ej[3];v4=ei[4]+s1*ej[4];v5=ei[5]+s1*ej[5];v6=ei[6]+s1*ej[6];v7=ei[7]+s1*ej[7];_ev2(v0,v1,v2,v3,v4,v5,v6,v7)
     for k in range(j+1,16):
      ek=E[k]
      for s2 in (1,- 1):_ev2(v0+s2*ek[0],v1+s2*ek[1],v2+s2*ek[2],v3+s2*ek[3],v4+s2*ek[4],v5+s2*ek[5],v6+s2*ek[6],v7+s2*ek[7])
  phase.append(dict(q_bits=qbi,side="f" if sd else "g",mu_b16_sqrt3=round(mu3,4)))
 u3=- 3;p3=97;r3=2521;w3p=35;x3_3=(u3*w3p*w3p)%p3
 assert p3%15==7 and isp(p3) and isp(r3) and (w3p*w3p+w3p+1)%p3==0 and (x3_3*x3_3+x3_3-w3p)%p3==0 and pow(x3_3,(p3- 1)//3,p3)!=1
 w61=pow(_phi15_roots(61)[0],5,61);f61=[(-w61)%61,0,0,1,0,0,1];xd=[0,1]
 for k in range(1,7):
  xd=RT.ppowmod(xd,61,f61,61);t=list(xd)+[0]*max(0,2-len(xd));t[1]=(t[1]- 1)%61
  if k in (2,3): assert len(RT.pgcd(t,f61,61))==1
 assert len(RT.pgcd(t,f61,61))==len(f61)
 af6,ag6=_malpha("f6",u3);bmax=1<<qb;sv=bytearray(b"\x01")*bmax;sv[0]=sv[1]=0
 for i in range(2,math.isqrt(bmax)+1):
  if sv[i]:sv[i*i::i]=bytearray(len(sv[i*i::i]))
 ps_all=[i for i,v in enumerate(sv) if v];ps_1k=[p for p in ps_all if p<1024];P_hi=_prod([p for p in ps_all if p>B_NA])*_PW1*_PW2
 def _batch_sm(nums):
  n_len=len(nums)
  if not n_len: return []
  out=[False]*n_len;c_idx=[];c_val=[];_gcd=math.gcd;_sfb=_strip_fb
  for idx,x in enumerate(nums):
   x=_sfb(x)
   if x<bmax:out[idx]=True; continue
   if x<1048576: continue
   c_idx.append(idx);c_val.append(x)
  if not c_val: return out
  trs=[c_val];cur=c_val
  while len(cur)>1:
   nx=[cur[i]*cur[i+1] for i in range(0,len(cur)- 1,2)]
   if len(cur)&1:nx.append(cur[- 1])
   trs.append(nx);cur=nx
  rems=[P_hi%trs[- 1][0]]
  for lv in range(len(trs)- 2,- 1,- 1):rems=[rems[i>>1]%nd for i,nd in enumerate(trs[lv])]
  for idx,x,r in zip(c_idx,c_val,rems):
   g=_gcd(x,r)
   while g>1:x//=g;g=_gcd(x,g)
   if x==1:out[idx]=True
  return out
 def _strict_lps(n,qlim):
  if n<=1: return True,[]
  for p in ps_1k:
   if p>=qlim: break
   if n%p==0:
    while n%p==0:n//=p
    if n==1: return True,[]
  lps=[];stk=[n]
  while stk:
   x=stk.pop()
   if x<=1: continue
   if (x<bmax and sv[x]) or isp(x):
    if x>=qlim: return False,[]
    if x>1024:lps.append(x)
    continue
   d=_brent_sm(x)
   if d==x: return False,[]
   stk.append(d);stk.append(x//d)
  return True,sorted(set(lps))
 def _v_f6(sd,p,s,t):
  if p%15!=1 or not isp(p) or pow(s,15,p)!=1 or pow(s,3,p)==1 or pow(s,5,p)==1: return False
  w=pow(s,5,p); return ((pow(t,6,p)+pow(t,3,p)-w)%p==0) if sd==1 else ((pow(t,3,p)-u3*w*w)%p==0)
 def _f6_ch(sd,p,aa,bb):
  if p%15!=1: return None
  for s in _phi15_roots(p):
   av=bv=0;sp=1
   for c in range(8):av=(av+aa[c]*sp)%p;bv=(bv+bb[c]*sp)%p;sp=(sp*s)%p
   if bv and _v_f6(sd,p,s,(av*pow(bv,p- 2,p))%p): return s,(av*pow(bv,p- 2,p))%p
  return None
 def _samp_f6(sd,lo,hi,rng):
  while True:
   q=rng.randrange(lo|1,hi,2);q-=(q- 1)%15
   if q<lo or not isp(q): continue
   rs=_phi15_roots(q)
   if not rs: continue
   s=rs[rng.randrange(8)];w=pow(s,5,q)
   if sd==0:
    rhs=(u3*w*w)%q
    if rhs and pow(rhs,(q- 1)//3,q)==1:
     rts=_roots_q(RT,[(-rhs)%q,0,0,1],q)
     if rts: return q,s,rts[rng.randrange(len(rts))]
   else:
    zr=_roots_q(RT,[(-w)%q,1,1],q);rng.shuffle(zr)
    for z in zr:
     if z and pow(z,(q- 1)//3,q)==1:
      rts=_roots_q(RT,[(-z)%q,0,0,1],q)
      if rts: return q,s,rts[rng.randrange(len(rts))]
 T30,T31,T32,T33=(-u3*w for w in _W2C);W0,W1,W2,W3=_WC
 def _scan_f6(ideals,qcap):
  nid=len(ideals);mu_p=[0.0]*nid;flat=[];sc_a=[[0]*6 for _ in range(nid)];qh_a=[[0]*6 for _ in range(nid)];l2=math.log2
  for ii,(sd,q,s,t) in enumerate(ideals):
   assert q<bmax and _v_f6(sd,q,s,t)
   B=V_mod._lll_16d_qcm(V_mod._sq_hnf(q,s,t))[0];E=_emb(B);qbf=l2(q)
   pfm=2.0**((qbf if sd else 0.0)+(3.60 if sd else 4.00)*qbf);pgm=2.0**((0.0 if sd else qbf)+2.55*qbf)
   cands=[];sap=set();sc=sc_a[ii];qh=qh_a[ii];q0c,q1c,q2c=qcap[0],qcap[1],qcap[2]
   def _chk(a0,a1,a2,a3,b0,b1,b2,b3,sec,sp):
    if sc[0]>=q0c:qh[0]+=1; return
    sc[0]+=1
    a03,b03=a0*a0*a0,b0*b0*b0;g0=a03+T30*b03;a13,b13=a1*a1*a1,b1*b1*b1;g1=a13+T31*b13
    a23,b23=a2*a2*a2,b2*b2*b2;g2=a23+T32*b23;a33,b33=a3*a3*a3,b3*b3*b3;g3=a33+T33*b33
    pg=(g0.real*g0.real+g0.imag*g0.imag)*(g1.real*g1.real+g1.imag*g1.imag)*(g2.real*g2.real+g2.imag*g2.imag)*(g3.real*g3.real+g3.imag*g3.imag)
    if 0.5<pg<=pgm:
     if sc[1]>=q1c:qh[1]+=1; return
     sc[1]+=1
     f0=a03*(a03+b03)-W0*b03*b03;f1=a13*(a13+b13)-W1*b13*b13;f2=a23*(a23+b23)-W2*b23*b23;f3=a33*(a33+b33)-W3*b33*b33
     pf=(f0.real*f0.real+f0.imag*f0.imag)*(f1.real*f1.real+f1.imag*f1.imag)*(f2.real*f2.real+f2.imag*f2.imag)*(f3.real*f3.real+f3.imag*f3.imag)
     if 0.5<pf<=pfm:
      if sc[2]>=q2c:qh[2]+=1; return
      sc[2]+=1;kk=(round(l2(pf),6),round(l2(pg),6))
      if kk not in sap:sap.add(kk);cands.append((sec,sp))
   for i in range(16):
    ei=E[i];_chk(*ei,i&3,((i,1),))
    for j in range(i+1,16):
     ej=E[j]
     for s1 in (1,- 1):
      v0=ei[0]+s1*ej[0];v1=ei[1]+s1*ej[1];v2=ei[2]+s1*ej[2];v3=ei[3]+s1*ej[3];v4=ei[4]+s1*ej[4];v5=ei[5]+s1*ej[5];v6=ei[6]+s1*ej[6];v7=ei[7]+s1*ej[7]
      _chk(v0,v1,v2,v3,v4,v5,v6,v7,(i+j)&3,((i,1),(j,s1)))
      for k in range(j+1,16):
       ek=E[k]
       for s2 in (1,- 1):
        if sc[0]>=q0c:qh[0]+=1; continue
        sc[0]+=1
        a0=v0+s2*ek[0];a1=v1+s2*ek[1];a2=v2+s2*ek[2];a3=v3+s2*ek[3];b0=v4+s2*ek[4];b1=v5+s2*ek[5];b2=v6+s2*ek[6];b3=v7+s2*ek[7]
        a03,b03=a0*a0*a0,b0*b0*b0;g0=a03+T30*b03;a13,b13=a1*a1*a1,b1*b1*b1;g1=a13+T31*b13
        a23,b23=a2*a2*a2,b2*b2*b2;g2=a23+T32*b23;a33,b33=a3*a3*a3,b3*b3*b3;g3=a33+T33*b33
        pg=(g0.real*g0.real+g0.imag*g0.imag)*(g1.real*g1.real+g1.imag*g1.imag)*(g2.real*g2.real+g2.imag*g2.imag)*(g3.real*g3.real+g3.imag*g3.imag)
        if 0.5<pg<=pgm:
         if sc[1]>=q1c:qh[1]+=1; continue
         sc[1]+=1
         f0=a03*(a03+b03)-W0*b03*b03;f1=a13*(a13+b13)-W1*b13*b13;f2=a23*(a23+b23)-W2*b23*b23;f3=a33*(a33+b33)-W3*b33*b33
         pf=(f0.real*f0.real+f0.imag*f0.imag)*(f1.real*f1.real+f1.imag*f1.imag)*(f2.real*f2.real+f2.imag*f2.imag)*(f3.real*f3.real+f3.imag*f3.imag)
         if 0.5<pf<=pfm:
          if sc[2]>=q2c:qh[2]+=1; continue
          sc[2]+=1;kk=(round(l2(pf),6),round(l2(pg),6))
          if kk not in sap:sap.add(kk);cands.append(((i+j+k)&3,((i,1),(j,s1),(k,s2))))
   sex=set()
   for sec,sp in cands:
    if sc[3]>=qcap[3]:qh[3]+=1; continue
    v=[0]*16
    for ri,sg in sp:
     row=B[ri]
     for c in range(16):v[c]+=row[c] if sg==1 else -row[c]
    aa,bb=tuple(v[:8]),tuple(v[8:]);a3,b3=mul_z(_sqr_z(aa),aa),mul_z(_sqr_z(bb),bb)
    x0,x1,x2,x3,x4,x5,x6,x7=b3;w2b3=(-x0+x3+x4+x5,-x1-x3+x6,-x2-x4+x7,x4,-x3-x4,-x0+x3,-x1+x4,-x2-x3-x4)
    ngr=nq([a3[i]-u3*w2b3[i] for i in range(8)]);a6,b6,ab3=_sqr_z(a3),_sqr_z(b3),mul_z(a3,b3)
    y0,y1,y2,y3,y4,y5,y6,y7=b6;wb6=(-y3-y4-y5,y3-y6,y4-y7,-y3-y4,y3,y0-y3-y5,y1-y4-y6,y2+y3+y4-y7)
    nfr=nq([a6[i]+ab3[i]-wb6[i] for i in range(8)]);nf,ng=(nfr//q,ngr) if sd==1 else (nfr,ngr//q)
    if nf<=0 or ng<=0 or (nf,ng) in sex: continue
    sex.add((nf,ng))
    if math.gcd(nfr,ngr)!=1 and not _is_oh_coprime(aa,bb,mul_z,nq): continue
    sc[3]+=1;mu_p[ii]+=rlo(max(1.0,(math.log2(nf)+af6)/qbf))*rlo(max(1.0,(math.log2(ng)+ag6)/qbf))
    flat.append((ii,sec,q,nf,ng,aa,bb))
  gp=[]
  for r,ok in zip(flat,_batch_sm([r[4] for r in flat])):
   if ok:
    ii=r[0]
    if sc_a[ii][4]>=qcap[4]:qh_a[ii][4]+=1
    else:sc_a[ii][4]+=1;gp.append(r)
  bp=[]
  for r,ok in zip(gp,_batch_sm([r[3] for r in gp])):
   if ok:
    ii=r[0]
    if sc_a[ii][5]>=qcap[5]:qh_a[ii][5]+=1
    else:sc_a[ii][5]+=1;bp.append(r)
  res=[dict(side=ideals[i][0],q=ideals[i][1],mu=mu_p[i],m=0,first_ch=None,sc=sc_a[i],qh=qh_a[i]) for i in range(nid)]
  for ii,sec,q,nf,ng,aa,bb in bp:
   okg,lpg=_strict_lps(ng,q)
   if not okg: continue
   okf,lpf=_strict_lps(nf,q)
   if not okf: continue
   assert all(p<q for p in lpf) and all(p<q for p in lpg)
   chs=[];ok1=True
   for sdc,lps in ((1,lpf),(0,lpg)):
    for p in lps:
     st=_f6_ch(sdc,p,aa,bb)
     if st is None:ok1=False; break
     chs.append((sdc,p,st[0],st[1]))
    if not ok1: break
   if not ok1: continue
   res[ii]["m"]+=1
   if res[ii]["first_ch"] is None:res[ii]["first_ch"]=sorted(chs,key= lambda c:-c[1])
  return res
 rng=random.Random(seed);used_q=set();pars=[]
 for sd,cnt in ((1,n_pf),(0,n_pg)):
  while sum(1 for x in pars if x[0]==sd)<cnt:
   q,s,t=_samp_f6(sd,1<<(qb- 1),bmax- 1,rng)
   if q not in used_q:used_q.add(q);pars.append((sd,q,s,t))
 Q4_48=(2496,2496,2496,1600,400,64);Q2_48=(2496,2496,2496,800,200,32)
 r_par=_scan_f6(pars,Q4_48);d1_ids=[];d1_par=[]
 for r in r_par:
  if r["first_ch"]:
   ch=r["first_ch"][0]
   if ch[1]>1024 and ch[1] not in used_q:used_q.add(ch[1]);d1_ids.append(ch);d1_par.append(r["q"])
 ctrl_ids=[]
 for sd,qt,_,_ in d1_ids:
  got=None
  for fr in (0.03,0.08,0.15):
   lo=max(1051,int(qt*(1.0-fr)));hi=int(qt*(1.0+fr))+60
   for _ in range(200):
    q,s,t=_samp_f6(sd,lo,hi,rng)
    if q!=qt and q not in used_q:used_q.add(q);got=(sd,q,s,t); break
   if got: break
  ctrl_ids.append(got or (sd,*_samp_f6(sd,max(1051,qt- 5000),qt+5000,rng)))
 r_dc=_scan_f6(d1_ids+ctrl_ids,Q4_48);r_d1,r_ct=r_dc[:len(d1_ids)],r_dc[len(d1_ids):];d2_ids=[];d2_ch=[]
 for r,pq in zip(r_d1,d1_par):
  if r["first_ch"]:
   ch=r["first_ch"][0]
   if ch[1]>1024 and ch[1] not in used_q:used_q.add(ch[1]);d2_ids.append(ch);d2_ch.append((pq,r["q"],ch[1]))
 r_d2=_scan_f6(d2_ids,Q4_48)
 ok_ge,_=_strict_lps(pars[0][1]*31,pars[0][1]);neg_q=_scan_f6(pars[:1],(2496,2496,2496,2496,2,2))
 neg=dict(reject_lp_ge_q=(not ok_ge),reject_non_coprime=(not _is_oh_coprime((2,0,- 2,0,0,0,0,0),(0,2,0,0,0,0,0,0),mul_z,nq)),reject_corrupt_root=(not _v_f6(pars[0][0],pars[0][1],pars[0][2],(pars[0][3]+1)%pars[0][1])),quota_neg_ctrl_fired=(sum(neg_q[0]["qh"])>0))
 assert all(neg.values())
 all_r=r_par+r_d1+r_ct+r_d2;qh_tot=[sum(r["qh"][k] for r in all_r) for k in range(6)];max_sc=[max(r["sc"][k] for r in all_r) for k in range(6)]
 qh_2x_48=[sum(1 for r in all_r if r["sc"][k]>=Q2_48[k] and k>=3) for k in range(6)]
 assert sum(qh_tot)==0 and sum(qh_2x_48)==0 and max_sc[3]<Q2_48[3] and max_sc[4]<Q2_48[4] and max_sc[5]<Q2_48[5]
 _na=float(getattr(DS_mod,"NB_ALPHA",0.25))
 def _cs(rs):
  n=len(rs);ms=[r["m"] for r in rs];mus=[r["mu"] for r in rs];mn=sum(ms)/n;mm=sum(mus)/n
  vr=sum((x-m)**2 for x,m in zip(ms,mus))/n;nz=ms.count(0);p0s=sum(1.0/(1.0+_na*m) for m in mus)
  zs=(0.1,0.25,0.5,0.75,0.9);ep={str(z):round(sum(z**x for x in ms)/n,5) for z in zs};ev={str(z):round(sum(1.0/(1.0+(1.0-z)*_na*m) for m in mus)/n,5) for z in zs}
  dom=all(ep[str(z)]<=ev[str(z)]+1e-12 for z in zs); assert nz<p0s and dom and sum(ms)>0
  return dict(n=n,sum_obs=sum(ms),mean_obs=round(mn,3),mean_mu_pred=round(mm,3),obs_over_mu_pred=round(mn/mm,4),n_zero=nz,h5_p0_a025_sum=round(p0s,2),fano_mu_adj=round(vr/max(mn,1e-12),3),pgf_dom_a025_ok=dom)
 cs_p,cs_d1,cs_ct,cs_d2,cs_all=_cs(r_par),_cs(r_d1),_cs(r_ct),_cs(r_d2),_cs(all_r)
 d1_ct=round(cs_d1["mean_obs"]/max(cs_ct["mean_obs"],1e-12),4); assert len(d2_ch)>=3 and d1_ct>=0.75
 return dict(ok=True,tests_strict_decreasing_max_lp_lt_q=True,quotas_enforced_live=True,quotas_4x=list(Q4_48),quotas_2x=list(Q2_48),quota_hits_4x=qh_tot,quota_hits_2x=qh_2x_48,max_stage_cnts=max_sc,literal_deg72_u2_barrier=dict(u_t=u2,p_t=p2,r_t=r2,minimax_qb_crit=28.0,alpha_p500=[round(af9,3),round(ag3,3)],mu_sweep=phase,u_f_formula="(3.5*log2(q)+72*log2(R)+c0+alpha_f)/log2(q)"),strict_c3_deg48_24=dict(tower=dict(u_t=u3,p_t=p3,r_t=r3,deg_f=48,deg_g=24,c12_x3_sym=True,irred_mod_61=True),seed=seed,qb=qb,parents=cs_p,reached_d1=cs_d1,fresh_ctrl=cs_ct,reached_d2=cs_d2,pooled=cs_all,d1_over_ctrl=d1_ct,d2_chains=d2_ch,negative_controls=neg),wall_s=round(time.perf_counter()-t0,3))
def verify_q15_exact_deg72_h5(b85_path,V_mod,DS_mod=None,full_replays=False):
 t0=time.perf_counter()
 if DS_mod is None:
  DS_mod=getattr(V_mod,"DS",None)
 if DS_mod is None:
  import q15_descent16 as DS_mod
 isp=V_mod._is_prime
 mul_z,norm_q15=V_mod._mul_z,V_mod._norm_q15
 p_calc=((U_T- 1)**2*(U_T**4-U_T**2+1))//3+U_T
 r_calc=U_T**4-U_T**2+1
 assert p_calc==P_T==7207 and r_calc==R_T==601 and isp(P_T) and isp(R_T)
 assert P_T%15==7 and pow(P_T,4,15)==1 and pow(P_T,2,15)!=1
 w_pi=((U_T**3-U_T**2-U_T)*pow(U_T+1,- 1,P_T))%P_T
 x3=(U_T*w_pi*w_pi)%P_T
 assert (w_pi*w_pi+w_pi+1)%P_T==0
 assert (pow(x3,3,P_T)+(w_pi+1)*pow(x3,2,P_T)+x3-w_pi)%P_T==0
 assert pow(x3,(P_T- 1)//3,P_T)!=1
 assert math.gcd(R_T,(P_T**12- 1)//R_T)==1
 assert math.gcd(R_T,math.lcm(P_T**4- 1,P_T**6- 1))==1
 a_t,b_t=[2,- 1,1,0,- 1,1,0,1],[1,0,- 1,1,0,- 1,1,0]
 assert _fast_norm_q15(a_t,mul_z)==norm_q15(a_t) and _fast_norm_q15(b_t,mul_z)==norm_q15(b_t)
 def _nfg(aa,bb):
  a3=mul_z(mul_z(aa,aa),aa)
  b3=mul_z(mul_z(bb,bb),bb)
  w2b3=mul_z(V_mod._W2,b3)
  ng=abs(norm_q15([a3[i]-U_T*w2b3[i] for i in range(8)]))
  a6,b6=mul_z(a3,a3),mul_z(b3,b3)
  a9,b9=mul_z(a6,a3),mul_z(b6,b3)
  t1=mul_z(V_mod._WP1,mul_z(a6,b3))
  t2=mul_z(a3,b6)
  t3=mul_z(V_mod._W,b9)
  nf=abs(norm_q15([a9[i]+t1[i]+t2[i]-t3[i] for i in range(8)]))
  return nf,ng
 nf0,ng0=_nfg(a_t,b_t)
 assert nf0>0 and ng0>0
 for e_sig in (1,7,4,13):
  sa,sb=[0]*8,[0]*8
  for j in range(8):
   pw=V_mod._YPOW[(e_sig*j)%15]
   for i in range(8):
    sa[i]+=a_t[j]*pw[i]
    sb[i]+=b_t[j]*pw[i]
  cb=sb
  for _ in range(3):
   assert _nfg(sa,cb)==(nf0,ng0),"C_12 norm invariance failed!"
   cb=mul_z(cb,V_mod._W)
 raw_txt=Path(b85_path).read_text() if b85_path is not None else _EMBEDDED_H5_DATA_B85
 data=json.loads(lzma.decompress(base64.b85decode("".join(raw_txt.split()))).decode())
 tw=data["tower"]
 assert tw["u_t"]==U_T and tw["p_t"]==P_T and tw["r_t"]==R_T
 assert tw["deg_f"]==72 and tw["deg_g"]==24 and tw["ball_pts"]==2496
 assert tw["kA"]==KA_T and tw["kB"]==KB_T and tw["T_g_bits"]==T_G_BITS and tw["T_f_bits"]==T_F_BITS
 fb=data["real_2core_fb"]
 assert fb["b_fb"]==B_FB and fb["rels_2core"]<=fb["rels_collected"]
 assert fb["f_retained"]+fb["miss_f_count"]==fb["f_total"]
 assert fb["g_retained"]+fb["miss_g_count"]==fb["g_total"]
 miss_f_by_p=defaultdict(set)
 for p,s,t in data["miss_f_ideals"]:
  assert p<=B_FB
  _verify_ideal(1,p,s,t,isp)
  miss_f_by_p[p].add((s,t))
 miss_g_by_p=defaultdict(set)
 for p,s,t in data["miss_g_ideals"]:
  assert p<=B_FB
  _verify_ideal(0,p,s,t,isp)
  miss_g_by_p[p].add((s,t))
 assert sum(len(v) for v in miss_f_by_p.values())==fb["miss_f_count"]
 assert sum(len(v) for v in miss_g_by_p.values())==fb["miss_g_count"]
 miss_fns=_miss_kappa_tables(DS_mod,miss_f_by_p,miss_g_by_p)
 recs=[]
 for row in data["compact_recs"].split(";"):
  ps=row.split()
  assert len(ps)==10
  recs.append([int(ps[0]),int(ps[1]),int(ps[2]),int(ps[3]),int(ps[4]),int(ps[5]),int(ps[6]),int(ps[7]),float(ps[8]),float(ps[9])])
 assert len(recs)==100
 rec_by_ideal={}
 seen_orbs=set()
 for r in recs:
  side_i,q,s,t,is_d1,m_r,m_2,sv,mu_r,mu_2=r
  assert q>B_FB and is_d1 in (0,1) and 0<=m_2<=m_r<=sv and mu_r>=mu_2>0.0
  _verify_ideal(side_i,q,s,t,isp)
  orb=min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q) for e in (1,7,4,13) for k in range(3))
  seen_orbs.add((side_i,orb))
  rec_by_ideal[(side_i,q,s,t)]=(is_d1,m_r,m_2,sv,mu_r,mu_2)
 assert len(seen_orbs)==100,f"expected 100 disjoint C_12 orbits, got {len(seen_orbs)}"
 assert len(data["live_ctrl"])==2 and len(data["live_d2"])==2
 for cside,cq,cs,ct,er,e2,esv,emr,em2 in data["live_ctrl"]:
  assert rec_by_ideal.get((cside,cq,cs,ct))==(0,er,e2,esv,emr,em2)
 for rec in data["live_d2"]:
  c1s,c1q,c1s0,c1t0,m1r,m12,sv1,mu1r,mu12=rec[1:10]
  assert rec_by_ideal.get((c1s,c1q,c1s0,c1t0))==(1,m1r,m12,sv1,mu1r,mu12)
 Q4_U5=(2496,2496,2496,2496,2496,592)
 Q2_U5=(2496,2496,2496,2197,1383,296)
 qh_4x=[0]*6;qh_2x=[0]*6;sc_max=[0]*6
 def _upd_sc(sc,qh):
  for k in range(6):
   qh_4x[k]+=qh[k]
   if sc[k]>sc_max[k]:sc_max[k]=sc[k]
   if sc[k]>=Q2_U5[k] and k>=3:qh_2x[k]+=1
 n_replayed=0
 if full_replays:
  for cside,cq,cs,ct,er,e2,esv,emr,em2 in data["live_ctrl"][:1]:
   mr,m2,sv,mur,mu2,fr,_,sc_,qh_=_scan_ideal(V_mod,DS_mod,cside,cq,cs,ct,miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=miss_fns,quotas=Q2_U5)
   assert (mr,m2,sv)==(er,e2,esv) and abs(mur-emr)<=2e-4 and abs(mu2-em2)<=2e-4 and sum(qh_)==0
   assert 0<m2<=mr<=sv and fr is not None and _strip_fb(fr[3])<=T_G and _strip_fb(fr[2])<=T_F
   _upd_sc(sc_,qh_);n_replayed+=1
 d2_chain_summary=[]
 chains_to_run=data["live_d2"][:1]
 for rec in chains_to_run:
  par,c1s,c1q,c1s0,c1t0,m1r,m12,sv1,mu1r,mu12,c2s,c2q,c2s0,c2t0,m2r,m22,sv2,mu2r,mu22=rec
  ps,pq,ps0,pt0=par
  assert B_FB<c2q<c1q<pq
  _verify_ideal(ps,pq,ps0,pt0,isp)
  _,_,_,_,_,fr0,_,_,qh0=_scan_ideal(V_mod,DS_mod,ps,pq,ps0,pt0,miss_f_by_p,miss_g_by_p,first_only=True,quotas=Q2_U5)
  assert fr0 is not None and sum(qh0)==0
  aa0,bb0,nf0_r,ng0_r,lpf0,lpg0=fr0
  assert _strip_fb(ng0_r)<=T_G and _strip_fb(nf0_r)<=T_F and not _hits_missing_fb(aa0,bb0,nf0_r,ng0_r,miss_f_by_p,miss_g_by_p)
  n1_val=nf0_r if c1s==1 else ng0_r
  assert c1q in (lpf0 if c1s==1 else lpg0) and n1_val%c1q==0 and (n1_val//c1q)%c1q!=0
  ch1=_find_deg1_child(c1s,c1q,aa0,bb0,isp)
  assert ch1==(c1s,c1q,c1s0,c1t0)
  r1r,r12,rsv1,rmu1r,rmu12,fr1,_,sc1_,qh1_=_scan_ideal(V_mod,DS_mod,ch1[0],ch1[1],ch1[2],ch1[3],miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=miss_fns,quotas=Q2_U5)
  assert (r1r,r12,rsv1)==(m1r,m12,sv1) and abs(rmu1r-mu1r)<=2e-4 and abs(rmu12-mu12)<=2e-4 and sum(qh1_)==0
  assert 0<r12<=r1r<=rsv1 and fr1 is not None
  _upd_sc(sc1_,qh1_);n_replayed+=1
  aa1,bb1,nf1_r,ng1_r,lpf1,lpg1=fr1
  assert _strip_fb(ng1_r)<=T_G and _strip_fb(nf1_r)<=T_F and not _hits_missing_fb(aa1,bb1,nf1_r,ng1_r,miss_f_by_p,miss_g_by_p)
  n2_val=nf1_r if c2s==1 else ng1_r
  assert c2q in (lpf1 if c2s==1 else lpg1) and n2_val%c2q==0 and (n2_val//c2q)%c2q!=0
  ch2=_find_deg1_child(c2s,c2q,aa1,bb1,isp)
  assert ch2==(c2s,c2q,c2s0,c2t0)
  r2r,r22,rsv2,rmu2r,rmu22,fr2,_,sc2_,qh2_=_scan_ideal(V_mod,DS_mod,ch2[0],ch2[1],ch2[2],ch2[3],miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=miss_fns,quotas=Q2_U5)
  assert (r2r,r22,rsv2)==(m2r,m22,sv2) and abs(rmu2r-mu2r)<=2e-4 and abs(rmu22-mu22)<=2e-4 and sum(qh2_)==0
  assert 0<r22<=r2r<=rsv2 and fr2 is not None and _strip_fb(fr2[3])<=T_G and _strip_fb(fr2[2])<=T_F
  _upd_sc(sc2_,qh2_);n_replayed+=1
  d2_chain_summary.append((pq,c1q,c2q,r12,r22))
 _c0=data["live_ctrl"][0]
 _,_,_,_,_,_,_,_sc_neg,_qh_neg=_scan_ideal(V_mod,DS_mod,_c0[0],_c0[1],_c0[2],_c0[3],miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=None,quotas=(250,250,250,250,250,2))
 assert _sc_neg[5]==2 and _qh_neg[5]>0 and sum(qh_4x)==0 and sum(qh_2x)==0
 assert n_replayed==(3 if full_replays else 2)
 strict_c3=_verify_strict_c3_deg48_and_deg72_barrier(V_mod,DS_mod) if full_replays else None
 arms={"f_ctrl":[r for r in recs if r[0]==1 and r[4]==0],"f_d1":[r for r in recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in recs if r[0]==0 and r[4]==0],"g_d1":[r for r in recs if r[0]==0 and r[4]==1],}
 for nm,rs in arms.items():
  assert len(rs)==25,f"arm {nm} count {len(rs)} != 25"
 _nb_a=float(getattr(DS_mod,"NB_ALPHA",0.25))
 _p0_fl=float(getattr(DS_mod,"P0_FLOOR",0.001))
 def _stats(rows,idx,mu_idx):
  xs=[r[idx] for r in rows]
  mus=[r[mu_idx] for r in rows]
  lqs=[math.log2(r[1]) for r in rows]
  n=len(xs)
  mn=sum(xs)/n
  mu_mn=sum(mus)/n
  vr=sum((x-mn)**2 for x in xs)/(n- 1)
  res_vr=sum((x-(mn/mu_mn)*m)**2 for x,m in zip(xs,mus))/(n- 1)
  mlq=sum(lqs)/n
  slope=sum((a-mlq)*(b-mn) for a,b in zip(lqs,xs))/max(1e-12,sum((a-mlq)**2 for a in lqs))
  q_vr=sum((b-(mn+slope*(a-mlq)))**2 for a,b in zip(lqs,xs))/(n- 2)
  ind_p0=sum(max(_p0_fl,1.0/(1.0+_nb_a*m)) for m in mus)
  return dict(n=n,min=min(xs),max=max(xs),mean=round(mn,2),mu_pred_mean=round(mu_mn,2),obs_over_mu_pred=round(mn/mu_mn,4),ind_p0_sum=round(ind_p0,2),fano=round(vr/mn,3),k_hat=round(max(0.0,(vr-mn)/(mn*mn)),4),fano_mu_adj=round(res_vr/mn,3),k_hat_mu_adj=round(max(0.0,(res_vr-mn)/(mn*mn)),4),fano_qadj=round(q_vr/mn,3),k_hat_qadj=round(max(0.0,(q_vr-mn)/(mn*mn)),4),n_zero=sum(1 for x in xs if x==0),)
 raw_s={k:_stats(v,5,8) for k,v in arms.items()}
 c2_s={k:_stats(v,6,9) for k,v in arms.items()}
 n_zero_raw=sum(s["n_zero"] for s in raw_s.values())
 n_zero_2c=sum(s["n_zero"] for s in c2_s.values())
 ind_p0_raw=sum(max(_p0_fl,1.0/(1.0+_nb_a*r[8])) for r in recs)
 ind_p0_2c=sum(max(_p0_fl,1.0/(1.0+_nb_a*r[9])) for r in recs)
 pooled_cal_raw=sum(r[5] for r in recs)/sum(r[8] for r in recs)
 pooled_cal_2c=sum(r[6] for r in recs)/sum(r[9] for r in recs)
 assert all(s["obs_over_mu_pred"]>=0.90 and s["n_zero"]<s["ind_p0_sum"] and s["fano_mu_adj"]<=1.60 for s in raw_s.values())
 assert all(s["obs_over_mu_pred"]>=0.90 and s["n_zero"]<s["ind_p0_sum"] and s["fano_mu_adj"]<=1.60 for s in c2_s.values())
 assert pooled_cal_raw>=1.00 and pooled_cal_2c>=1.00
 assert n_zero_raw*3.0<ind_p0_raw and n_zero_2c*3.0<ind_p0_2c
 f_raw_tot=sum(r[5] for r in arms["f_ctrl"]+arms["f_d1"])
 g_raw_tot=sum(r[5] for r in arms["g_ctrl"]+arms["g_d1"])
 f_2c_tot=sum(r[6] for r in arms["f_ctrl"]+arms["f_d1"])
 g_2c_tot=sum(r[6] for r in arms["g_ctrl"]+arms["g_d1"])
 surv_ctrl=sum(r[7] for r in recs if r[4]==0)/50.0
 surv_d1=sum(r[7] for r in recs if r[4]==1)/50.0
 surv_ratio=surv_d1/surv_ctrl
 surv_max_ctrl=max(r[7] for r in recs if r[4]==0)
 surv_max_d1=max(r[7] for r in recs if r[4]==1)
 surv_exceed_2x=sum(1 for r in recs if r[7]>2.0*surv_ctrl)
 assert surv_ratio<=1.08 and surv_exceed_2x==0,f"H5-W survivor ratio {surv_ratio:.4f} > 1.08 or exceed_2x={surv_exceed_2x}"
 hi_data=data["highmu_narrow100"]
 assert hi_data["ball_pts"]==17056 and hi_data["lb"]==10 and hi_data["nA"]==20 and hi_data["nB"]==32 and hi_data["kA"]==6 and hi_data["kB"]==1 and hi_data["T_g_bits"]==56 and hi_data["T_f_bits"]==120
 hi_recs=[];hi_orbs=set()
 for row in hi_data["compact_recs"].split(";"):
  ps=row.split()
  assert len(ps)==10
  r=[int(ps[0]),int(ps[1]),int(ps[2]),int(ps[3]),int(ps[4]),int(ps[5]),int(ps[6]),int(ps[7]),float(ps[8]),float(ps[9])]
  assert r[1]>B_FB and r[4] in (0,1) and 0<=r[6]<=r[5]<=r[7] and r[8]>=r[9]>0.0
  _verify_ideal(r[0],r[1],r[2],r[3],isp)
  orb=min((r[1],pow(r[2],e,r[1]),(r[3]*pow(pow(r[2],e,r[1]),5*k,r[1]))%r[1]) for e in (1,7,4,13) for k in range(3))
  hi_orbs.add((r[0],orb));hi_recs.append(r)
 assert len(hi_recs)==100 and len(hi_orbs)==100
 hi_arms={"f_ctrl":[r for r in hi_recs if r[0]==1 and r[4]==0],"f_d1":[r for r in hi_recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in hi_recs if r[0]==0 and r[4]==0],"g_d1":[r for r in hi_recs if r[0]==0 and r[4]==1]}
 assert all(len(v)==25 for v in hi_arms.values())
 hi_2c={k:_stats(v,6,9) for k,v in hi_arms.items()}
 hi_n_zero=sum(s["n_zero"] for s in hi_2c.values())
 hi_ind_p0=sum(max(_p0_fl,1.0/(1.0+_nb_a*r[9])) for r in hi_recs)
 hi_cal=sum(r[6] for r in hi_recs)/sum(r[9] for r in hi_recs)
 hi_sv_c=sum(r[7] for r in hi_recs if r[4]==0)/50.0;hi_sv_d=sum(r[7] for r in hi_recs if r[4]==1)/50.0;hi_sv_r=hi_sv_d/hi_sv_c
 assert hi_n_zero==0 and hi_cal>=1.05 and hi_sv_r<=1.05 and all(s["obs_over_mu_pred"]>=1.03 and s["fano"]<2.0 and s["fano_qadj"]<=1.05 and s["fano_mu_adj"]<=1.05 and s["k_hat_mu_adj"]==0.0 for s in hi_2c.values())
 return dict(protocol="fixed_2window_ea_gated_kB1_deg72_24",highmu_narrow100=dict(ball_pts=17056,n_orbits=100,n_zero_2core=hi_n_zero,independent_h5_p0_2core=round(hi_ind_p0,2),pooled_obs_over_mu_2core=round(hi_cal,4),surv_d1_over_ctrl=round(hi_sv_r,4),arms_2core=hi_2c),usable_implies_surv=True,quotas_enforced_live=True,quotas_4x=list(Q4_U5),quotas_2x=list(Q2_U5),quota_hits_4x=qh_4x,quota_hits_2x=qh_2x,quota_neg_ctrl_fired=True,max_stage_cnts_live=sc_max,max_util_4x=[round(sc_max[k]/Q4_U5[k],4) for k in range(6)],max_util_2x=[round(sc_max[k]/Q2_U5[k],4) for k in range(6)],strict_c3_deg48_24_h5=strict_c3,full_replays=bool(full_replays),tower=tw,real_2core_fb=fb,disjoint_c12_orbits=len(seen_orbs),live_replays=n_replayed,d2_chains=d2_chain_summary,q_match=dict(f_ctrl_q_mean=round(sum(r[1] for r in arms["f_ctrl"])/25.0,1),f_d1_q_mean=round(sum(r[1] for r in arms["f_d1"])/25.0,1),g_ctrl_q_mean=round(sum(r[1] for r in arms["g_ctrl"])/25.0,1),g_d1_q_mean=round(sum(r[1] for r in arms["g_d1"])/25.0,1),),raw=raw_s,post_2core_fb=c2_s,n_zero_raw=n_zero_raw,n_zero_2core=n_zero_2c,independent_h5_p0_raw=round(ind_p0_raw,2),independent_h5_p0_2core=round(ind_p0_2c,2),pooled_obs_over_mu_pred_raw=round(pooled_cal_raw,4),pooled_obs_over_mu_pred_2core=round(pooled_cal_2c,4),fb_retention_f=round(f_2c_tot/f_raw_tot,4),fb_retention_g=round(g_2c_tot/g_raw_tot,4),f_d1_over_ctrl_raw=round(raw_s["f_d1"]["mean"]/raw_s["f_ctrl"]["mean"],4),g_d1_over_ctrl_raw=round(raw_s["g_d1"]["mean"]/raw_s["g_ctrl"]["mean"],4),f_d1_over_ctrl_2core=round(c2_s["f_d1"]["mean"]/c2_s["f_ctrl"]["mean"],4),g_d1_over_ctrl_2core=round(c2_s["g_d1"]["mean"]/c2_s["g_ctrl"]["mean"],4),surv_ctrl_mean=round(surv_ctrl,2),surv_d1_mean=round(surv_d1,2),surv_d1_over_ctrl=round(surv_ratio,4),surv_max_ctrl=surv_max_ctrl,surv_max_d1=surv_max_d1,surv_d1_max_over_ctrl_mean=round(surv_max_d1/surv_ctrl,4),surv_exceed_2x_ctrl=surv_exceed_2x,wall_s=round(time.perf_counter()-t0,4),)
_EMBEDDED_H5_DATA_B85="""
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;3~Qg`&|G%h>C|aR|CXjM(rJQe>eg`*kK;RKW%*(W%qB0Xo8;8WNkJFpzI&K>@_KILs)IB
eIObNpxy|5jjQHCEa23+Qv25+Ae$tcA%{b@{1-I8r?ru~$y#ia<qC9oK}euYA<*uEe_w+F2Qh9Y1bgy@eU8*ep}J*ijOUV-m9njn
biGrSA@;WbhXSM+&2Y1O+);K4M;2jm6TP&zSFY>CR$;80$yC0w_nB2t?@jj;B)VC6b78`FPsi+6aPZ0`;6s6K5Y<oh>rHe+bOM0w
7^rk$<P1^|i!KL8<n@Uss#87zIlrt++M47Y@}nFWz%N`*sio<r-$o^;4XB`57lJe-zxWgADUP_Tlbeohb!~618S~f~3Fu<zLVOur
MY2DA1YI$T7CkgCv1J=28K&sxzn~G9PT_(2L;qaOgNBNK8z^?G+!c?N(1TRl%JGD3(v}hxC8%UNRJ^B;;Tkd?z#!(&dSyo(l$6(p
lvChws{yJ`pOM9%aw|SK!VeAqzTQU>dbjw#M014Dy7GWZ#*Q^iE%W5l#rtqGv^q{oV;KKE!0~e;s~t4#z%kr{*d@CiS&d;w!wGlU
zSqmIE7zNC6rPrce<w)mcMHKhdmU|Tq==`MN5jC^PTeGy8nqB96Q}7d>fcDmLxP=GHXrc9N|LDpVziQ=%$KDp=fc!Y>QaRs&||PB
Qm>kkw9AdyRz6|r$I6kX1RVH(e?MQYu(RE6p?d+9k^sahK^UdCh+RXe+aH#&^m@-!rHz@}!Ticb*;3Gkcd5`OheFfJahFE|D;2)s
8;&c|0q8}Yo6JDnvbg6a+vu3o=}K9hKzP4K;Z~`<!SCB;f}4C`E!<&l++ik!ki7WDT3)*G2${9kWw@rlKDV7%=lmvF5W_)w0bHq(
KC}D+X3sR}dFyKd1u7P{Fo7rf1NP^-5qYYMuHp`!ri0UO9RqdbIM$i(SisL0uI0(0TY|;vX~P16Pd6wa3J^`h)%Zsu4GgHQxe&(a
U)~Hsk?-bVDyLgdH@&=MNV2IkIU^R)wIKS%wgyk3^sf!>5+pDOY<_Q(EY)O>mGjE+ATOeEl3yN(iamE8-)-|cJZi_O8lT;F+S)z>
InAize&ON+gn+7%&RY&Dl)p=KktZXL{Uof2glfNZLm*TvNm}`7iw{JK-S<@xZ&!+5@xcVVbsWWBGFD;EgG#mvVG1cF-o$w1)59Gi
==rpvS9Y$nxeWmCqK_L|U&#tRv6mG`I=AdhBFRbv1tVk*jGfJvmI5?AqsI%E54R8j=-#S>LrKY@L^a6PCax+JKSNYF?~N4szObF9
?=C^Ie-LBBj0Z_wnXZv>nv%5ZGstLAY=pnMa}Ny_lU;2V%W;@WNl#GXQ#Tqjm<B?Fu5~cW&e5TJmx-E;Y)?sZ*#L?by!PM~*(Sx<
2|k*e=5)}QJ?{0zmy@j@gWlL)i%&WU&8Hw2a=IswEQGZPLz!4~qS=-><Df@aLr^5cccf29{Fcdu{>wKtXH6#=W-B?)>rer?P<h|F
h#IKrQJ1X*x;J4T9Q)`|Eo@rAF;DmkZ!}rVZ|u4APQGT@^if?l+u`d!$qb2zUczs*%PkQ_Zav+#UJUiZR!MedvTlYAGKq$qOd3$*
oolf+M7?ibg1@)=xZz8nKAq#2kq7Bcn^7Y}m!}84LB?t^p6$|#-3`_w+KXtlL8l6^-|@4c7FrDFTmN<!Y6CS-XBr-SZVjz3Hiw46
4OAKEi|_cC{cauwV%;n`G-Bx)V5c~kQYVb*UxQ;Uet{ks=KG7ea{BgV(a6vQk>0%v{_0NhW6g3&3NwBiZ!}CxgA6Uh3*kRmIf*dp
{7KwAgEk^Csf*Z2k?!JW15-@4X{N(g7N(6f3M#EBf$m_96#B0nK*rW9nW$SPRtGN!(u!koLO8wr!iU=uK4{}|Mw{LW51u=dh7-m4
&3m17#3@q9o1W~T!yzj(jggWNVRAkUf@npFrzXLX8|)2Vi2rP8Dz!$1wHd1&3gcXEzi{s{Pg1O(7HJ<j7E+QlkO3w!_MR9L*9g%q
ft|K5B1&?^+-788oGQbBYQ|{+7M9%R0sgEl3x=%$=6pM7$x!l1nU<=R8KW7Mj%sYE+P2e-7C-ueA6rGrkc=^QZ)-en);L9MiE2@X
U*nf7elqOO^O@VJo3P%RN=qP%1)W_(h9qjhh{Oz6)s-i@l%f(8r`z}Hi@MB*00lT=><#@JVu0o!<h1c*Xq`mJ&k7l+OSeR$15#Qm
QMQ|1coK9l6G`LTjqx;^YN<|48P0nN(BBlR*;ljiS+TuISjgM<1JO%7ALe}j)e)d9$FtTF(N($(cDHs*^7~E68rz=l%o_<%-hMj%
`R{vfj%}oDJG26R*sN~0iOz`3=n?c4uKoY8i=_4sE`+K#)c`rP46p~ZUXNEjD;bMV0$(1D@t>@5cS|+15z&5YA+|kAqd(mK3;u<0
t$FH11H7Ez!XX{>b2vs4L%*W&Rth6h<fv`d&~-~Fh{J9@TP4Q79-|9u$9dkJ&R44Xrq4i|6*O1!X41M?+Bb*bg4c41oP8CJgJiR5
XKsU^nso_X-?>(&Y{%k%C}9`(@?LE{%E)eWtqdH)h{R6(<d1ndY>F0|ss|tNFEOOmH>%J=tD6bFAH1UBX|3>T43~xz#@gB}WPM<Y
>a4B~2ID{TNF%(kgYTfm#O@U|qYQqy8x~EZBXH$`I76j_5=LRk23>P%J2#{z=nVwsj9Wl-=LvST9H7I|n(1ZBw-L&wWF>%tqj|*4
IC3|}<{VtEMTgKr@xa#iKsoKRUj}k)TIEL%1uJ(2X0L**U%E`lmRk;;za8ITAC1hNcTo$0{@@0rcqE-eBkXzct0f6;vcuoA-bbo-
xIgJ&&;<TT!WxK3WtW2_!s%sj1<xZy^sBY|kkyb_8r2(@b?3&CmE7wXa5LyP5ucLbNWzbNrxt-Lr77e(zX@tZco9{j35RE5%vlR?
Y{ohPC3+e2Rf&;3pJL9rur}rD!CQDPH)apw-4Z<m=k@{Ni+_5pkcmfY+!CWV{y1?ckXW(1e!-~H+;3i*e*RNDPe8!WU9&|9k9Lx0
C)2xwKR{yCz{=j&u+!rVDL%&3x4@oOV&r#oJI=cqbc8wa==W3~b1#rLWmv_k!n#B&6=T190!x6Iuy^(v%0i|V88uJCAOjV^2t{AS
^T(YMrGP-u^fDe%Z07p(e*CU*+tr)M@9os)O~WJbFP><Y$b0R#QQ>0?aLqv^fA*=(LEVgDPa)twl3bzBk&;xYkADHDp0He$$@YyA
LJql<Npc4<QqcIp0X3zT)_q^XThgMK3`BAwWZ}Y{0}NsR1A6#2sEEQBBO@bU$xj+~^3kqJIXwC0NSyFQRw43<a?v^@8?rw_oXPEg
UOes*>ZRgsU#3vtS!^<P>6h0nRztP3U<OD^+=nHTg>|~5M)aFnkxaC16u<C{ARuFLmmBH6LF)}9)si)>>_5wyW6rg%hzfj!qFWVO
g0PZ&G^tjT(f+Cffgv+TyYEw8Hvg<Sc}XN{F~nZNxeW5og1DB?%2ztF8dDGP^TLb-3TxO<{cmocUP@Gc4G$HiB`PINd`!^zc!%u_
QZ50WkdLfLG7~~<E0a4sfoWJ~)Tt-mJsWC$PjH(8o5~$uvmtsVqd7G;q5m{PC_m_R#kfsXTD`)l$a7|qrZrWifJfg}u53!7ED*p(
R)X*DCHG?)(%~uY#e=CaW5KgaaRi92n|VKb+4|J8IvM_sItsu1>IvQR%@^&YCFl0(rrK#KpqPt^O<{r2$1+#3ssp1#9r8G9Rr+yZ
qBeid=*3K1-gSw+OmpMcqE;X$fJ)fVB>Qkv%W6dNnc%%V6H$~+PMCL~N?65))9BQ70I-UD;H|_xzHWd(E#jQj7nLpt(>VYTeHvMO
=lb;d3mq~!=n<_~!{@dtB+|SfHw7T?!^)o?3g5401wOqqM*sEXF;G8*-(vSvWrI^MVfrP>@GZc*{&7Ase7}wcKzJ@#;y@!`rT?pg
N6hb!j5!UDsJ!3d7q1GqaGH7+U5JjH85D7y{-ft<5My3%NT2KM`2TUS_eK8$_4;U!E@S1?tICf~0<9CuU9ecm!5LUB(}L9GvR5M{
o4L%@Rhj84?7{lsbYh@M^g)v^7$$X@?};BnQ~vu_j#BiS@SV(Df}a|@sQb22sZ2u)_djefTo(@Wi1WNLuv^~`IlUsV{-kfzQvKuW
=C5fVYQ?&ND`o)2Y4vvHr>N>CR?vt*jfWApz}}ZCy#TDHETOy%6Mshm>GqAk(*a|U(P4h-=$ZlTpuPFtN%Tn78P>GMUE06mJUg2X
26zp2<F_jWKOD}qnw}w}_NgtFaf{^X6@ZOXjQ>o|6?SKlZ5?|6ww$MkdZd~CH@dBMVmP?HPFpcA`vNMUgc1mrqvhqC+1=OGp2olt
By@auMR5=wXu~fNrxpiN0Oat|KBQw~T!DZ~A&jXtz9F5YBLd)Jkcq#_yad88qc;Ub@SC&V!s$?`c!Q~*9f9@>oy<W6BVr$!#iE^@
^J?RJ9lPEWw}N4)Z}-RqqJ}JeTPgT!@2%meEqOt23q^O7vnTF|<v@KPz!)Tb4=3-IviYQ;;-QB<AQA=GlPv*2^8?SipP$F&T3(=v
Y7CBAT5X?lp+Y&ML-U21^Y;M-F_Xnt=w&@NQCn4oP`FFoF_8%rD!`PiGM4SPeV2i8F#!vP{Z5*u0M_Tt@j=t4OcTc5C1skiq)l}v
NPm!uOf+=_W(<8yX@O3^hc~wFTeT;a{O*)N7t_TSjtGp4-GkE~Mdqk#QTrV$oT-ZmS?jlqW?MW(<#9|q3I^3i0IwjnI#)ApJ@Z(L
d~sLjx~(N&oz^u!CgAcA3P>}WlhYud5=gJM!{!&GSkW@gd1S&3kV2OAikQ|BX~RBk`IfipRdit){i30GRg4203+RjGg0e${B-aJ_
=oyqj`k?2luKB&S$BTiqm6HJw!50|URN9GT)iAK6uY>_RZL8TN9`eT?+jPD&3fswxjf}o8Pw&*G?<%5ptBOo3OyD67A7mhro=$om
s)30>8Bs3Hh4-4ZC+o|!X|OAREgC+h1XmB=0t#{pZKB~r4>pgK9kfCgU@|^OFL1bvcbEws^p<B@r@{3jv-89|I=!eOrWuVxK?Dvk
((T7WA&*UVi%2rr+A%(9Jxpk+K~J<TNrNx23C<0gQ7NzkOXfqw8<&z8@}$MF*qvm(TbY9>gQG(QE9vgYpAM8MLlwL$M0U;T+?W{?
`0oAx97k0k%>mK7gND_?O@$3fAGd;WsW7cU#l!vP(>B9lWbjsmr~m)}u8|yj<{=@+00EaEyHx-H;`sBTvBYQl0ssI200dcD
"""
if __name__=="__main__":
 import sys
 here=Path(__file__).resolve().parent
 args=[a for a in sys.argv[1:] if a!="--full"]
 full="--full" in sys.argv[1:]
 pkg_dir=Path(args[0]) if args else here
 sys.path.insert(0,str(pkg_dir))
 import q15_descent16 as DS
 import verify_q15_descent as V
 out=verify_q15_exact_deg72_h5(None,V,DS,full_replays=full)
 print(json.dumps(out,indent=2))
