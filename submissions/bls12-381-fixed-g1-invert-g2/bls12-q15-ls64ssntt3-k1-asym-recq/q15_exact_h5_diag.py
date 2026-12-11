import base64;import json;import lzma;import math;import random;import time;from collections import defaultdict;from pathlib import Path;U_T=-5;P_T=7207;R_T=601;LB_T=10;NA_T=16;NB_T=26;KA_T=6;KB_T=1;T_G_BITS=40;T_F_BITS=88;MU_MESH=32;MU_IA=12;ALPHA_F_PROD=2.74;ALPHA_G_PROD=0.77;B_FB=1<<LB_T;B_NA=1<<NA_T;B_NB=1<<NB_T;B_SQ=B_NA*B_NA;B_NB2=B_NB*B_NB;T_G=1<<T_G_BITS;T_F=1<<T_F_BITS;_MAX_Q2W_BITS=KA_T*NA_T+KB_T*NB_T
def _primes(n):
 s=bytearray(b"\x01")*(n+1);s[0:2]=b"\x00\x00"
 for i in range(2,math.isqrt(n)+1):
  if s[i]:s[i*i::i]=b"\x00"*((n-i*i)//i+1)
 return[i for i in range(2,n+1)if s[i]]
def _prod(xs):
 xs=list(xs)
 while len(xs)>1:xs=[xs[i]*xs[i+1]if i+1<len(xs)else xs[i]for i in range(0,len(xs),2)]
 return xs[0]if xs else 1
_PS_NA=_primes(B_NA);_P_FB=_prod([p for p in _PS_NA if p<=B_FB]);_PW1=_prod([p for p in _PS_NA if B_FB<p<=8192]);_PW2=_prod([p for p in _PS_NA if 8192<p<=B_NA]);_B16_3=([((i,1),)for i in range(16)]+[((i,1),(j,s))for i in range(16)for j in range(i+1,16)for s in(1,-1)]+[((i,1),(j,sj),(k,sk))for i in range(16)for j in range(i+1,16)for k in range(j+1,16)for sj in(1,-1)for sk in(1,-1)])
def _brent(n):
 if n%2==0:return 2
 if n%3==0:return 3
 for c in(1,2,3,5,7,11):
  y,m,g,r,q=2,32,1,1,1
  while g==1 and r<=512:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(m,r-k)):
     y=(y*y+c)%n;q=(q*abs(x-y))%n
    g=math.gcd(q,n);k+=m
   r<<=1
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=math.gcd(abs(x-ys),n)
  if 1<g<n:return g
 return n
def _strip_fb(n):
 g=math.gcd(n,_P_FB)
 while g>1:
  n//=g;g=math.gcd(n,g)
 return n
def _q2w_precheck(n,isp):
 if n==1:return True,1,[]
 if n.bit_length()>_MAX_Q2W_BITS:return False,0,[]
 cA=0;lps=[]
 for PW in(_PW1,_PW2):
  g=math.gcd(n,PW)
  while g>1:
   n//=g;stk=[g]
   while stk:
    x=stk.pop()
    if x<(1<<20)or isp(x):
     cA+=1
     if cA>KA_T:return False,0,[]
     lps.append(x)
    else:
     d=_brent(x);stk.append(d);stk.append(x//d)
   g=math.gcd(n,g)
  if n==1:return True,1,lps
  if n.bit_length()>(KA_T-cA)*NA_T+KB_T*NB_T:return False,0,[]
 if n<B_SQ:
  if n<=B_NB:
   lps.append(n);return True,1,lps
  return False,0,[]
 if n>B_NB2 or isp(n):return False,0,[]
 return True,n,lps
def _q2w_finish(rem,lps,isp):
 if rem==1:return True,lps
 stk=[rem];cB=0;out=list(lps)
 while stk:
  m=stk.pop()
  if m==1:continue
  if m<B_SQ or isp(m):
   if m>B_NB:return False,[]
   cB+=1
   if cB>KB_T:return False,[]
   out.append(m);continue
  d=_brent(m)
  if d==m:return False,[]
  stk.append(d);stk.append(m//d)
 return True,out
def _phi15_roots(q):
 gp=2
 while True:
  r=pow(gp,(q-1)//15,q)
  if pow(r,3,q)!=1 and pow(r,5,q)!=1:break
  gp+=1
 return sorted(pow(r,e,q)for e in(1,2,4,7,8,11,13,14))
def _is_oh_coprime(a,b,mul_z,norm_q15,g0=0):
 na=abs(norm_q15(a))
 if na==0:return False
 if g0:
  g1=math.gcd(na,g0)
  if g1==1:return True
  nb=abs(norm_q15(b))
  if nb==0:return False
  g=math.gcd(g1,nb)
 else:
  nb=abs(norm_q15(b))
  if nb==0:return False
  g=math.gcd(na,nb)
 if g==1:return True
 rows=[]
 for vec in(a,b):
  cur=[x%g for x in vec]
  for k in range(8):
   rows.append(cur)
   if k<7:cur=[x%g for x in mul_z(cur,[0,1,0,0,0,0,0,0])]
 for i in range(8):
  r=[0]*8;r[i]=g;rows.append(r)
 piv=[None]*8
 for r in rows:
  for c in range(8):
   x=r[c]%g
   if x==0:continue
   if piv[c]is None:
    piv[c]=[v%g for v in r];break
   p=piv[c];a0,b0=p[c],x;u0,v0,u1,v1=1,0,0,1
   while b0:
    q0=a0//b0;a0,b0=b0,a0-q0*b0;u0,u1=u1,u0-q0*u1;v0,v1=v1,v0-q0*v1
   piv[c]=[(u0*p[j]+v0*r[j])%g for j in range(8)];r=[(u1*p[j]+v1*r[j])%g for j in range(8)]
 return all(piv[c]is not None and math.gcd(piv[c][c],g)==1 for c in range(8))
def _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
 for p,bad_st in miss_g_by_p.items():
  if ng%p==0:
   for s,t in bad_st:
    av=bv=0;sp=1
    for c in range(8):
     av=(av+aa[c]*sp)%p;bv=(bv+bb[c]*sp)%p;sp=(sp*s)%p
    if bv!=0 and(av-t*bv)%p==0:return True
 for p,bad_st in miss_f_by_p.items():
  if nf%p==0:
   for s,t in bad_st:
    av=bv=0;sp=1
    for c in range(8):
     av=(av+aa[c]*sp)%p;bv=(bv+bb[c]*sp)%p;sp=(sp*s)%p
    if bv!=0 and(av-t*bv)%p==0:return True
 return False
def _verify_ideal(side_int,q,s,t,isp):
 assert q>0 and q%15==1 and isp(q);assert pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1;w=pow(s,5,q)
 if side_int==0:assert(pow(t,3,q)-U_T*w*w)%q==0
 else:
  t3=pow(t,3,q);assert(pow(t3,3,q)+(w+1)*pow(t3,2,q)+t3-w)%q==0
def _find_deg1_child(cside,cq,av,bv,isp):
 if cq%15!=1 or not isp(cq):return None
 for s in _phi15_roots(cq):
  a0=b0=0;sp=1
  for c in range(8):
   a0=(a0+av[c]*sp)%cq;b0=(b0+bv[c]*sp)%cq;sp=(sp*s)%cq
  if b0==0:continue
  t=(a0*pow(b0,-1,cq))%cq
  if t==0:continue
  w=pow(s,5,cq)
  if cside==0:
   if(pow(t,3,cq)-U_T*w*w)%cq==0:return(0,cq,s,t)
  else:
   t3=pow(t,3,cq)
   if(pow(t3,3,cq)+(w+1)*pow(t3,2,cq)+t3-w)%cq==0:return(1,cq,s,t)
 return None
def _miss_kappa_tables(DS,miss_f_by_p,miss_g_by_p):
 mf_items=[(len(sts)/p,math.log2(p)/float(NB_T))for p,sts in sorted(miss_f_by_p.items())];mg_items=[(len(sts)/p,math.log2(p)/float(NB_T))for p,sts in sorted(miss_g_by_p.items())];mf_cache,mg_cache={},{}
 def get_mf(bf):
  v=mf_cache.get(bf)
  if v is None:
   u=bf/float(NB_T);v=sum(w*DS.kappa(u,t)for w,t in mf_items);mf_cache[bf]=v
  return v
 def get_mg(bg):
  v=mg_cache.get(bg)
  if v is None:
   u=bg/float(NB_T);v=sum(w*DS.kappa(u,t)for w,t in mg_items);mg_cache[bg]=v
  return v
 return get_mf,get_mg
def _sqr_z(a):
 a0,a1,a2,a3,a4,a5,a6,a7=a;c0=a0*a0;c1=2*a0*a1;c2=2*a0*a2+a1*a1;c3=2*(a0*a3+a1*a2);c4=2*(a0*a4+a1*a3)+a2*a2;c5=2*(a0*a5+a1*a4+a2*a3);c6=2*(a0*a6+a1*a5+a2*a4)+a3*a3;c7=2*(a0*a7+a1*a6+a2*a5+a3*a4);c8=2*(a1*a7+a2*a6+a3*a5)+a4*a4;c9=2*(a2*a7+a3*a6+a4*a5);c10=2*(a3*a7+a4*a6)+a5*a5;c11=2*(a4*a7+a5*a6);c12=2*a5*a7+a6*a6;c13=2*a6*a7;c14=a7*a7;c13+=c14;c11-=c14;c10+=c14;c9-=c14;c7+=c14;c6-=c14;c12+=c13;c10-=c13;c9+=c13;c8-=c13;c6+=c13;c5-=c13;c11+=c12;c9-=c12;c8+=c12;c7-=c12;c5+=c12;c4-=c12;c10+=c11;c8-=c11;c7+=c11;c6-=c11;c4+=c11;c3-=c11;c9+=c10;c7-=c10;c6+=c10;c5-=c10;c3+=c10;c2-=c10;c8+=c9;c6-=c9;c5+=c9;c4-=c9;c2+=c9;c1-=c9;c7+=c8;c5-=c8;c4+=c8;c3-=c8;c1+=c8;c0-=c8;return[c0,c1,c2,c3,c4,c5,c6,c7]
def _fast_norm_q15(a,mul_z):
 v0,v1,v2,v3,v4,v5,v6,v7=a
 if not(v0 or v1 or v2 or v3 or v4 or v5 or v6 or v7):return 0
 v0,v1,v2,v3,v4,v5,v6,v7=mul_z(a,(v0-v2-v6+v7,v2+v4-v7,-v3+v6,-v2-v6,v1+v2-v7,-v2+v5+v7,-v6,v2-v3+v6-v7));b0,b1,b2,b3,b4,b5,b6,b7=v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6;c8=v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1;c10=v3*b7+v4*b6+v5*b5+v6*b4+v7*b3;c13=v6*b7+v7*b6;q0=v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c10+c13+v7*b7;q5=v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c10+c13;return q0*q0-q0*q5+q5*q5
def _deg72_ng(aa,bb,mul_z):
 a3,b3=mul_z(_sqr_z(aa),aa),mul_z(_sqr_z(bb),bb);x0,x1,x2,x3,x4,x5,x6,x7=b3;return a3,b3,abs(_fast_norm_q15((a3[0]-U_T*(-x0+x3+x4+x5),a3[1]-U_T*(-x1-x3+x6),a3[2]-U_T*(-x2-x4+x7),a3[3]-U_T*x4,a3[4]-U_T*(-x3-x4),a3[5]-U_T*(-x0+x3),a3[6]-U_T*(-x1+x4),a3[7]-U_T*(-x2-x3-x4)),mul_z))
def _deg72_nf(a3,b3,mul_z):
 u0,u1,u2,u3,u4,u5,u6,u7=_sqr_z(a3);y0,y1,y2,y3,y4,y5,y6,y7=_sqr_z(b3);m1=mul_z(a3,(u0+y0,u1+y1,u2+y2,u3+y3,u4+y4,u5+y5,u6+y6,u7+y7));m2=mul_z(b3,(u0-u3-u4-u5+y3+y4+y5,u1+u3-u6-y3+y6,u2+u4-u7-y4+y7,-u4+y3+y4,u3+u4-y3,u0-u3-y0+y3+y5,u1-u4-y1+y4+y6,u2+u3+u4-y2-y3-y4+y7));return abs(_fast_norm_q15((m1[0]+m2[0],m1[1]+m2[1],m1[2]+m2[2],m1[3]+m2[3],m1[4]+m2[4],m1[5]+m2[5],m1[6]+m2[6],m1[7]+m2[7]),mul_z))
def _q2w_precheck_g(n,g1,g2,isp):
 if n==1:return True,1,[]
 if n.bit_length()>_MAX_Q2W_BITS:return False,0,[]
 cA=0;lps=[]
 for g in(g1,g2):
  while g>1:
   n//=g;stk=[g]
   while stk:
    x=stk.pop()
    if x<(1<<20)or isp(x):
     cA+=1
     if cA>KA_T:return False,0,[]
     lps.append(x)
    else:d=_brent(x);stk.append(d);stk.append(x//d)
   g=math.gcd(n,g)
  if n==1:return True,1,lps
  if n.bit_length()>(KA_T-cA)*NA_T+KB_T*NB_T:return False,0,[]
 if n<B_SQ:
  if n<=B_NB:lps.append(n);return True,1,lps
  return False,0,[]
 if n>B_NB2 or isp(n):return False,0,[]
 return True,n,lps
def _scan_ideal(V,DS,side_int,q0,s0,t0,miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=None,ss_c=None):
 mul_z,isp=V._mul_z,V._is_prime;_fnq=_fast_norm_q15;_sqr=_sqr_z;_gcd=math.gcd;_l2=math.log2;_ceil=math.ceil;_sfb=_strip_fb;norm_q15=lambda v:_fnq(v,mul_z);R_mat=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];Ra=[r[:8]for r in R_mat]+[[-x for x in r[:8]]for r in R_mat];Rb=[r[8:]for r in R_mat]+[[-x for x in r[8:]]for r in R_mat];seen_all=set();seen_raw=set();m_raw=m_2core=surv=0;mu_raw=mu_2c=0.0;first_rel=None;get_mf,get_mg=miss_fns if(miss_fns is not None and not first_only)else(None,None);ss_tau=DS.ss_lower2_tau if get_mf is not None else None;ssf_c,ssg_c=ss_c if ss_c is not None else({},{});_lb_f=float(LB_T);_nb_f=float(NB_T);_tf_f=float(T_F_BITS);_tg_f=float(T_G_BITS);cands=[]
 for sp in _B16_3:
  lsp=len(sp)
  if lsp==1:i0=sp[0][0];aa,bb=Ra[i0],Rb[i0]
  elif lsp==2:
   i0,i1=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16);a0,a1,b0,b1=Ra[i0],Ra[i1],Rb[i0],Rb[i1];aa=(a0[0]+a1[0],a0[1]+a1[1],a0[2]+a1[2],a0[3]+a1[3],a0[4]+a1[4],a0[5]+a1[5],a0[6]+a1[6],a0[7]+a1[7]);bb=(b0[0]+b1[0],b0[1]+b1[1],b0[2]+b1[2],b0[3]+b1[3],b0[4]+b1[4],b0[5]+b1[5],b0[6]+b1[6],b0[7]+b1[7])
  else:
   i0,i1,i2=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16),sp[2][0]+(0 if sp[2][1]==1 else 16);a0,a1,a2,b0,b1,b2=Ra[i0],Ra[i1],Ra[i2],Rb[i0],Rb[i1],Rb[i2];aa=(a0[0]+a1[0]+a2[0],a0[1]+a1[1]+a2[1],a0[2]+a1[2]+a2[2],a0[3]+a1[3]+a2[3],a0[4]+a1[4]+a2[4],a0[5]+a1[5]+a2[5],a0[6]+a1[6]+a2[6],a0[7]+a1[7]+a2[7]);bb=(b0[0]+b1[0]+b2[0],b0[1]+b1[1]+b2[1],b0[2]+b1[2]+b2[2],b0[3]+b1[3]+b2[3],b0[4]+b1[4]+b2[4],b0[5]+b1[5]+b2[5],b0[6]+b1[6]+b2[6],b0[7]+b1[7]+b2[7])
  if not(aa[0]or aa[1]or aa[2]or aa[3]or aa[4]or aa[5]or aa[6]or aa[7])or not(bb[0]or bb[1]or bb[2]or bb[3]or bb[4]or bb[5]or bb[6]or bb[7]):continue
  a3,b3,ngr=_deg72_ng(aa,bb,mul_z)
  if side_int==0:
   if ngr%q0!=0:continue
   ng=ngr//q0
  else:ng=ngr
  if ng<=0:continue
  ng_rem=_sfb(ng);ng_ok_ea=(ng_rem<=T_G)
  if(first_only or get_mf is None)and not ng_ok_ea:continue
  nfr=_deg72_nf(a3,b3,mul_z)
  if side_int==1:
   if nfr%q0!=0:continue
   nf=nfr//q0
  else:nf=nfr
  if nf<=0:continue
  is_coprime=None
  if get_mf is not None and(nf,ng)not in seen_all:
   seen_all.add((nf,ng));g0=_gcd(nfr,ngr);is_coprime=True if g0==1 else _is_oh_coprime(aa,bb,mul_z,norm_q15,g0)
   if is_coprime:
    bf=_ceil(2.0*_l2(nf))*0.5;bg=_ceil(2.0*_l2(ng))*0.5;pf_s=ssf_c.get(bf)
    if pf_s is None:pf_s=ss_tau(bf,_lb_f,_nb_f,MU_IA,KA_T,KB_T,MU_MESH,ALPHA_F_PROD,_tf_f);ssf_c[bf]=pf_s
    pg_s=ssg_c.get(bg)
    if pg_s is None:pg_s=ss_tau(bg,_lb_f,_nb_f,MU_IA,KA_T,KB_T,MU_MESH,ALPHA_G_PROD,_tg_f);ssg_c[bg]=pg_s
    p_pt=pf_s*pg_s;mu_raw+=p_pt;mu_2c+=p_pt*max(0.0,1.0-get_mf(bf)-get_mg(bg))
  if not ng_ok_ea:continue
  nf_rem=_sfb(nf)
  if nf_rem>T_F:continue
  surv+=1
  if first_only:
   if(nf,ng)in seen_raw:continue
   ok_g,rem_g,lpg_a=_q2w_precheck(ng_rem,isp)
   if not ok_g:continue
   ok_f,rem_f,lpf_a=_q2w_precheck(nf_rem,isp)
   if not ok_f:continue
   ok_g2,lpg=_q2w_finish(rem_g,lpg_a,isp)
   if not ok_g2:continue
   ok_f2,lpf=_q2w_finish(rem_f,lpf_a,isp)
   if not ok_f2:continue
   if is_coprime is None:g0=_gcd(nfr,ngr);is_coprime=True if g0==1 else _is_oh_coprime(aa,bb,mul_z,norm_q15,g0)
   if not is_coprime:continue
   seen_raw.add((nf,ng));m_raw+=1
   if not _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
    m_2core+=1
    if first_rel is None:return m_raw,m_2core,surv,mu_raw,mu_2c,(aa,bb,nf,ng,lpf,lpg)
  else:
   if is_coprime is False:continue
   cands.append((aa,bb,nf,ng,nf_rem,ng_rem,nfr,ngr,is_coprime))
 if cands:
  g_nums=[c[5]for c in cands];gg1=_batch_gcd_pa(g_nums,_PW1);gg2=_batch_gcd_pa(g_nums,_PW2);g_ok=[]
  for cd,g1,g2 in zip(cands,gg1,gg2):
   ok_g,rem_g,lpg_a=_q2w_precheck_g(cd[5],g1,g2,isp)
   if ok_g:g_ok.append((cd,rem_g,lpg_a))
  if g_ok:
   f_nums=[x[0][4]for x in g_ok];gf1=_batch_gcd_pa(f_nums,_PW1);gf2=_batch_gcd_pa(f_nums,_PW2)
   for(cd,rem_g,lpg_a),f1,f2 in zip(g_ok,gf1,gf2):
    aa,bb,nf,ng,nf_rem,ng_rem,nfr,ngr,is_coprime=cd
    if(nf,ng)in seen_raw:continue
    ok_f,rem_f,lpf_a=_q2w_precheck_g(nf_rem,f1,f2,isp)
    if not ok_f:continue
    ok_g2,lpg=_q2w_finish(rem_g,lpg_a,isp)
    if not ok_g2:continue
    ok_f2,lpf=_q2w_finish(rem_f,lpf_a,isp)
    if not ok_f2:continue
    if is_coprime is None:g0=_gcd(nfr,ngr);is_coprime=True if g0==1 else _is_oh_coprime(aa,bb,mul_z,norm_q15,g0)
    if not is_coprime:continue
    seen_raw.add((nf,ng));m_raw+=1
    if not _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
     m_2core+=1
     if first_rel is None:first_rel=(aa,bb,nf,ng,lpf,lpg)
 assert 0<=m_2core<=m_raw<=surv;return m_raw,m_2core,surv,mu_raw,mu_2c,first_rel
def _batch_gcd_pa(nums,PA):
 if not nums:return[]
 uniq=list(dict.fromkeys(nums));ch=512 if PA.bit_length()<100000 else len(uniq);mp={}
 for s in range(0,len(uniq),ch):
  sub=uniq[s:s+ch];tree=[sub]
  while len(tree[-1])>1:
   lvl=tree[-1];tree.append([lvl[i]*lvl[i+1]for i in range(0,len(lvl)-1,2)]+(lvl[-1:]if len(lvl)&1 else[]))
  rem=[PA%tree[-1][0]]
  for lvl in reversed(tree[:-1]):
   nrem=[]
   for idx,r in enumerate(rem):
    j=2*idx;nrem.append(r%lvl[j])
    if j+1<len(lvl):nrem.append(r%lvl[j+1])
   rem=nrem
  for x,r in zip(sub,rem):mp[x]=math.gcd(x,r)
 return[mp[x]for x in nums]
def _verify_mini_ideal(side_i,q,s,t,isp):
 assert q>0 and q%30==1 and isp(q);assert pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1;w=pow(s,5,q)
 if side_i==1:assert(pow(t,4,q)+3*t+w-2)%q==0
 else:assert(pow(t,3,q)-w*w)%q==0
def _mini_canon_orb(side_i,q,s,t):
 if side_i==1:return(1,min((q,pow(s,e,q),t)for e in(1,7,4,13)))
 return(0,min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3)))
def _norm_zw_mini(el,mul15):
 v0,v1,v2,v3,v4,v5,v6,v7=el;v0,v1,v2,v3,v4,v5,v6,v7=mul15(el,(v0-v2-v6+v7,v2+v4-v7,-v3+v6,-v2-v6,v1+v2-v7,-v2+v5+v7,-v6,v2-v3+v6-v7));b0,b1,b2,b3,b4,b5,b6,b7=v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6;c8=v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1;c10=v3*b7+v4*b6+v5*b5+v6*b4+v7*b3;c13=v6*b7+v7*b6;c0=v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c10+c13+v7*b7;c1=v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c10+c13;return c0,c1,abs(c0*c0-c0*c1+c1*c1)
def _replay_strict_d2_chains(V,DS,root_dir,chains,params):
 mul15,isp=V._mul_z,V._is_prime;_fnq=_fast_norm_q15;_sqr=_sqr_z;mini=json.loads(lzma.decompress(base64.b85decode("".join((Path(root_dir)/"q15_mini_adaptive.b85").read_text().split()))).decode());fb=mini["fb"];B_FB_M=int(fb["b_fb"]);NS_MAX=int(fb["ns_max"]);ret_f_sp={(int(p),int(oi),int(rt))for p,oi,rt in fb["ret_f_split"]};ret_g_sp={(int(p),int(oi),int(rt))for p,oi,rt in fb["ret_g_split"]};ret_f_ns={(int(p),int(k))for p,k in fb["ret_f_ns"]};ret_g_ns={(int(p),int(k))for p,k in fb["ret_g_ns"]};ns_ps=[p for p in range(2,NS_MAX+1)if isp(p)and p%15!=1];sp_ps=[p for p in range(2,B_FB_M+1)if isp(p)and p%15==1];ns_w={p:V._mini_w_roots(p)for p in ns_ps if p%3==1};sp_w={p:V._mini_w_roots(p)for p in sp_ps};sp_ry={(p,oi):V._mini_canon_ry(p,oi)for p in sp_ps for oi in(0,1)};LB_S,NA_S,NB_S,KA_S,KB_S,IA_S,MESH_S=params["lb"],params["nA"],params["nB"],params["kA"],params["kB"],params["iA"],params["mesh"];TF_S,TG_S,B_B_S,B_B_P=params["T_f"],params["T_g"],params["B_B"],params["B_B_par"];AF_S,AG_S=params["alpha_f"],params["alpha_g"];T_F_M,T_G_M=1<<TF_S,1<<TG_S;fb_ps=_primes(B_FB_M);P_FB_SM=_prod([p for p in fb_ps if p<=512]);P_FB_BG=_prod([p for p in fb_ps if p>512]);P_A_M=_prod([p for p in _primes(1<<NA_S)if p>B_FB_M])
 def sfb_b(nums):
  if not nums:return[]
  _gcd=math.gcd;t1=[]
  for n in nums:
   g=_gcd(n,P_FB_SM)
   while g>1:n//=g;g=_gcd(n,g)
   t1.append(n)
  gb=_batch_gcd_pa(t1,P_FB_BG);o=[]
  for n,g in zip(t1,gb):
   while g>1:n//=g;g=_gcd(n,g)
   o.append(n)
  return o
 def chk_fb(sm,c0,c1,sd,aa,bb):
  r_ns=ret_f_ns if sd==1 else ret_g_ns;r_sp=ret_f_sp if sd==1 else ret_g_sp;rem=sm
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
    w0,w1=sp_w[p];h=0
    for oi,w in((0,w0),(1,w1)):
     if(c0+c1*w)%p==0:
      ry0=sp_ry[(p,oi)];rts=[]
      for e in(1,7,4,13):
       rym=ry0 if e==1 else pow(ry0,e,p);av=bv=0;ryp=1
       for i in range(8):av=(av+aa[i]*ryp)%p;bv=(bv+bb[i]*ryp)%p;ryp=(ryp*rym)%p
       if bv==0:continue
       rt=(av*pow(bv,-1,p))%p
       if((pow(rt,4,p)+3*rt+w-2)%p==0 if sd==1 else(pow(rt,3,p)-w*w)%p==0)and rt not in rts:rts.append(rt)
      if not rts:return False
      for rt in rts:
       if(p,oi,rt)not in r_sp:return False
       h+=1
    if not h:return False
  return rem==1
 def chk_2w(rem,gA,bb_lim):
  cA=0;lps=[];g=gA
  while g>1:
   rem//=g;stk=[g]
   while stk:
    x=stk.pop()
    if x<(1<<28)or isp(x):
     cA+=1
     if cA>KA_S:return False,[]
     lps.append(x)
    else:d=_brent(x);stk.append(d);stk.append(x//d)
   g=math.gcd(rem,g)
  if rem==1:return True,lps
  if rem<=bb_lim and isp(rem):lps.append(rem);return True,lps
  return False,[]
 def find_ch(cside,cq,aa,bb):
  if cq%15!=1 or not isp(cq):return None
  ws=V._mini_w_roots(cq)
  for oi,w in enumerate(ws):
   ry0=V._mini_canon_ry(cq,oi)
   for e in(1,7,4,13):
    s=ry0 if e==1 else pow(ry0,e,cq);a0=b0=0;sp=1
    for c in range(8):a0=(a0+aa[c]*sp)%cq;b0=(b0+bb[c]*sp)%cq;sp=(sp*s)%cq
    if b0==0:continue
    t=(a0*pow(b0,-1,cq))%cq
    if t==0:continue
    if(pow(t,4,cq)+3*t+w-2)%cq==0 if cside==1 else(pow(t,3,cq)-w*w)%cq==0:return(cside,cq,ry0,t)
  return None
 mf_i=[];mg_i=[];_rfp=V.RT.roots_Fp;rf_c={};rg_c={}
 for p_,oi_,_ in ret_f_sp:rf_c[(p_,oi_)]=rf_c.get((p_,oi_),0)+1
 for p_,oi_,_ in ret_g_sp:rg_c[(p_,oi_)]=rg_c.get((p_,oi_),0)+1
 for p in sp_ps:
  ws=sp_w[p];cf_m=cg_m=0;e3p=(p-1)//3
  for oi,w in enumerate(ws):
   if rf_c.get((p,oi),0)<4:cf_m+=sum(1 for rt in _rfp([(w-2)%p,3,0,0,1],p)if(p,oi,rt)not in ret_f_sp)
   if pow((w*w)%p,e3p,p)==1:cg_m+=3-rg_c.get((p,oi),0)
  if cf_m:mf_i.append((4*cf_m/p,math.log2(p)/float(NB_S)))
  if cg_m:mg_i.append((4*cg_m/p,math.log2(p)/float(NB_S)))
 def ev_pts(Ra,Rb,sps,side_i,q0):
  pts=[];ngs=[]
  for sp in sps:
   lsp=len(sp)
   if lsp==1:i0=sp[0][0];aa,bb=Ra[i0],Rb[i0]
   elif lsp==2:i0,i1=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16);a0,a1,b0,b1=Ra[i0],Ra[i1],Rb[i0],Rb[i1];aa=(a0[0]+a1[0],a0[1]+a1[1],a0[2]+a1[2],a0[3]+a1[3],a0[4]+a1[4],a0[5]+a1[5],a0[6]+a1[6],a0[7]+a1[7]);bb=(b0[0]+b1[0],b0[1]+b1[1],b0[2]+b1[2],b0[3]+b1[3],b0[4]+b1[4],b0[5]+b1[5],b0[6]+b1[6],b0[7]+b1[7])
   else:i0,i1,i2=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16),sp[2][0]+(0 if sp[2][1]==1 else 16);a0,a1,a2,b0,b1,b2=Ra[i0],Ra[i1],Ra[i2],Rb[i0],Rb[i1],Rb[i2];aa=(a0[0]+a1[0]+a2[0],a0[1]+a1[1]+a2[1],a0[2]+a1[2]+a2[2],a0[3]+a1[3]+a2[3],a0[4]+a1[4]+a2[4],a0[5]+a1[5]+a2[5],a0[6]+a1[6]+a2[6],a0[7]+a1[7]+a2[7]);bb=(b0[0]+b1[0]+b2[0],b0[1]+b1[1]+b2[1],b0[2]+b1[2]+b2[2],b0[3]+b1[3]+b2[3],b0[4]+b1[4]+b2[4],b0[5]+b1[5]+b2[5],b0[6]+b1[6]+b2[6],b0[7]+b1[7]+b2[7])
   if not(aa[0]or aa[1]or aa[2]or aa[3]or aa[4]or aa[5]or aa[6]or aa[7])or not(bb[0]or bb[1]or bb[2]or bb[3]or bb[4]or bb[5]or bb[6]or bb[7]):continue
   a2=_sqr(aa);a3=mul15(a2,aa);b2=_sqr(bb);b3=mul15(b2,bb);x0,x1,x2,x3,x4,x5,x6,x7=b3;cg0,cg1,ngr=_norm_zw_mini((a3[0]+x0-x3-x4-x5,a3[1]+x1+x3-x6,a3[2]+x2+x4-x7,a3[3]-x4,a3[4]+x3+x4,a3[5]+x0-x3,a3[6]+x1-x4,a3[7]+x2+x3+x4),mul15)
   if side_i==0:
    if ngr%q0!=0:continue
    ng=ngr//q0
   else:ng=ngr
   if ng<=0:continue
   pts.append((aa,bb,a2,b2,b3,cg0,cg1,ngr,ng));ngs.append(ng)
  return pts,ngs
 def bg_pa(nums):
  cs=[x for x in nums if x>=(1<<28)and not isp(x)];mp=dict(zip(cs,_batch_gcd_pa(cs,P_A_M)))if cs else{};return[mp.get(x,1)for x in nums]
 def scan_par_unif(side_i,q0,s0,t0,bb_lim,tf_lim,tg_lim,sel_seed):
  R_mat=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];Ra=[r[:8]for r in R_mat]+[[-x for x in r[:8]]for r in R_mat];Rb=[r[8:]for r in R_mat]+[[-x for x in r[8:]]for r in R_mat];order=list(_B16_3);random.Random(sel_seed).shuffle(order);seen=set();CH=192
  for off in range(0,len(order),CH):
   pts,ngs=ev_pts(Ra,Rb,order[off:off+CH],side_i,q0)
   if not pts:continue
   ng_rs=sfb_b(ngs);fc=[];nfs=[]
   for(aa,bb,a2,b2,b3,cg0,cg1,ngr,ng),ng_r in zip(pts,ng_rs):
    if ng_r>tg_lim:continue
    a4=_sqr(a2);b4=_sqr(b2);ab3=mul15(aa,b3);y0,y1,y2,y3,y4,y5,y6,y7=b4;cf0,cf1,nfr=_norm_zw_mini((a4[0]+3*ab3[0]-2*y0-y3-y4-y5,a4[1]+3*ab3[1]-2*y1+y3-y6,a4[2]+3*ab3[2]-2*y2+y4-y7,a4[3]+3*ab3[3]-3*y3-y4,a4[4]+3*ab3[4]+y3-2*y4,a4[5]+3*ab3[5]+y0-y3-3*y5,a4[6]+3*ab3[6]+y1-y4-3*y6,a4[7]+3*ab3[7]+y2+y3+y4-3*y7),mul15)
    if side_i==1:
     if nfr%q0!=0:continue
     nf=nfr//q0
    else:nf=nfr
    if nf<=0 or(nf,ng)in seen:continue
    seen.add((nf,ng));fc.append((aa,bb,nf,ng,ng_r,cf0,cf1,cg0,cg1,nfr,ngr));nfs.append(nf)
   if not fc:continue
   nf_rs=sfb_b(nfs);surv=[(aa,bb,nf,ng,nf_r,ng_r,cf0,cf1,cg0,cg1,nfr,ngr)for(aa,bb,nf,ng,ng_r,cf0,cf1,cg0,cg1,nfr,ngr),nf_r in zip(fc,nf_rs)if nf_r<=tf_lim]
   if not surv:continue
   gAs=bg_pa([x[5]for x in surv]);g_ok=[]
   for it,gA in zip(surv,gAs):
    ok,lpg=chk_2w(it[5],gA,bb_lim)
    if ok and all(p<q0 for p in lpg):g_ok.append((it,lpg))
   if not g_ok:continue
   fAs=bg_pa([it[0][4]for it in g_ok])
   for(it,lpg),fA in zip(g_ok,fAs):
    ok,lpf=chk_2w(it[4],fA,bb_lim)
    if not ok or any(p>=q0 for p in lpf):continue
    aa,bb,nf,ng,nf_r,ng_r,cf0,cf1,cg0,cg1,nfr,ngr=it
    if math.gcd(nfr,ngr)!=1 and not _is_oh_coprime(aa,bb,mul15,lambda v:_fnq(v,mul15)):continue
    if not chk_fb(nf//nf_r,cf0,cf1,1,aa,bb)or not chk_fb(ng//ng_r,cg0,cg1,0,aa,bb):continue
    assert all(p<=bb_lim<q0 for p in lpf+lpg);return(aa,bb,nf,ng,lpf,lpg)
  return None
 ssf_s={};ssg_s={};mfc_s={};mgc_s={}
 def scan_full_unif(side_i,q0,s0,t0,bb_lim,tf_lim,tg_lim,sel_seed,do_mu=True):
  R_mat=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];Ra=[r[:8]for r in R_mat]+[[-x for x in r[:8]]for r in R_mat];Rb=[r[8:]for r in R_mat]+[[-x for x in r[8:]]for r in R_mat];pts,ngs=ev_pts(Ra,Rb,_B16_3,side_i,q0);ng_rs=sfb_b(ngs);seen=set();fc=[];nfs=[];mu_r=mu_2=0.0;ssf,ssg,mfc,mgc=ssf_s,ssg_s,mfc_s,mgc_s
  for(aa,bb,a2,b2,b3,cg0,cg1,ngr,ng),ng_r in zip(pts,ng_rs):
   if not do_mu and ng_r>tg_lim:continue
   a4=_sqr(a2);b4=_sqr(b2);ab3=mul15(aa,b3);y0,y1,y2,y3,y4,y5,y6,y7=b4;cf0,cf1,nfr=_norm_zw_mini((a4[0]+3*ab3[0]-2*y0-y3-y4-y5,a4[1]+3*ab3[1]-2*y1+y3-y6,a4[2]+3*ab3[2]-2*y2+y4-y7,a4[3]+3*ab3[3]-3*y3-y4,a4[4]+3*ab3[4]+y3-2*y4,a4[5]+3*ab3[5]+y0-y3-3*y5,a4[6]+3*ab3[6]+y1-y4-3*y6,a4[7]+3*ab3[7]+y2+y3+y4-3*y7),mul15)
   if side_i==1:
    if nfr%q0!=0:continue
    nf=nfr//q0
   else:nf=nfr
   if nf<=0 or(nf,ng)in seen:continue
   seen.add((nf,ng))
   if do_mu:
    if math.gcd(nfr,ngr)!=1 and not _is_oh_coprime(aa,bb,mul15,lambda v:_fnq(v,mul15)):continue
    bf=math.ceil(2.0*math.log2(nf))*0.5;bg=math.ceil(2.0*math.log2(ng))*0.5;pfs=ssf.get(bf)
    if pfs is None:pfs=DS.ss_lower2_tau(bf,float(LB_S),float(NB_S),IA_S,KA_S,KB_S,MESH_S,AF_S,float(TF_S));ssf[bf]=pfs
    pgs=ssg.get(bg)
    if pgs is None:pgs=DS.ss_lower2_tau(bg,float(LB_S),float(NB_S),IA_S,KA_S,KB_S,MESH_S,AG_S,float(TG_S));ssg[bg]=pgs
    pp=pfs*pgs;mu_r+=pp;mfv=mfc.get(bf)
    if mfv is None:mfv=sum(w*DS.kappa(bf/float(NB_S),t)for w,t in mf_i);mfc[bf]=mfv
    mgv=mgc.get(bg)
    if mgv is None:mgv=sum(w*DS.kappa(bg/float(NB_S),t)for w,t in mg_i);mgc[bg]=mgv
    mu_2+=pp*max(0.0,1.0-mfv-mgv)
   if ng_r>tg_lim:continue
   fc.append((aa,bb,nf,ng,ng_r,cf0,cf1,cg0,cg1,nfr,ngr));nfs.append(nf)
  nf_rs=sfb_b(nfs);surv=[(aa,bb,nf,ng,nf_r,ng_r,cf0,cf1,cg0,cg1,nfr,ngr)for(aa,bb,nf,ng,ng_r,cf0,cf1,cg0,cg1,nfr,ngr),nf_r in zip(fc,nf_rs)if nf_r<=tf_lim];gAs=bg_pa([x[5]for x in surv]);g_ok=[]
  for it,gA in zip(surv,gAs):
   ok,lpg=chk_2w(it[5],gA,bb_lim)
   if ok and all(p<q0 for p in lpg):g_ok.append((it,lpg))
  fAs=bg_pa([it[0][4]for it in g_ok]);mr=m2=0;chosen=None;mlp=0;rng_sel=random.Random(sel_seed)
  for(it,lpg),fA in zip(g_ok,fAs):
   ok,lpf=chk_2w(it[4],fA,bb_lim)
   if not ok or any(p>=q0 for p in lpf):continue
   aa,bb,nf,ng,nf_r,ng_r,cf0,cf1,cg0,cg1,nfr,ngr=it
   if not do_mu and math.gcd(nfr,ngr)!=1 and not _is_oh_coprime(aa,bb,mul15,lambda v:_fnq(v,mul15)):continue
   mr+=1
   if not chk_fb(nf//nf_r,cf0,cf1,1,aa,bb)or not chk_fb(ng//ng_r,cg0,cg1,0,aa,bb):continue
   m2+=1
   if lpf or lpg:mlp=max(mlp,max(lpf+lpg))
   if rng_sel.randrange(m2)==0:chosen=(aa,bb,nf,ng,lpf,lpg)
  return mr,m2,len(surv),mu_r,mu_2,chosen,mlp
 out=[]
 for ch in chains:
  ps,pq,ps0,pt0,sel_p=ch["par"];q1s,q1q,q1s0,q1t0,e1r,e12,es1,em1r,em12,sel_c1=ch["q1"];q2s,q2q,q2s0,q2t0,e2r,e22,e2lp=ch["q2"];assert B_FB_M<q2q<q1q<pq;_verify_mini_ideal(ps,pq,ps0,pt0,isp);_verify_mini_ideal(q1s,q1q,q1s0,q1t0,isp);_verify_mini_ideal(q2s,q2q,q2s0,q2t0,isp);fr0=scan_par_unif(ps,pq,ps0,pt0,B_B_P,T_F_M,T_G_M,sel_p);assert fr0 is not None;aa0,bb0,nf0,ng0,lpf0,lpg0=fr0;assert all(p<pq for p in lpf0+lpg0)and q1q in(lpf0 if q1s==1 else lpg0);v1=nf0 if q1s==1 else ng0;assert v1%q1q==0 and(v1//q1q)%q1q!=0 and find_ch(q1s,q1q,aa0,bb0)==(q1s,q1q,q1s0,q1t0);r1r,r12,rs1,rm1r,rm12,fr1,_=scan_full_unif(q1s,q1q,q1s0,q1t0,B_B_S,T_F_M,T_G_M,sel_c1,do_mu=True);assert(r1r,r12,rs1)==(e1r,e12,es1)and abs(rm1r-em1r)<=2e-4 and abs(rm12-em12)<=2e-4 and fr1 is not None;aa1,bb1,nf1,ng1,lpf1,lpg1=fr1;assert all(p<=B_B_S<q1q for p in lpf1+lpg1)and q2q in(lpf1 if q2s==1 else lpg1);v2=nf1 if q2s==1 else ng1;assert v2%q2q==0 and(v2//q2q)%q2q!=0 and find_ch(q2s,q2q,aa1,bb1)==(q2s,q2q,q2s0,q2t0);r2r,r22,_,_,_,_,mlp2=scan_full_unif(q2s,q2q,q2s0,q2t0,q2q-1,T_F_M,T_G_M,sel_c1^0x3333,do_mu=False);assert(r2r,r22,mlp2)==(e2r,e22,e2lp)and r22>0 and mlp2<q2q;out.append(dict(arm=ch["arm"],chain_q=[pq,q1q,q2q],q1_raw=r1r,q1_2c=r12,q1_surv=rs1,q1_mu_2c=round(rm12,4),q2_2c=r22,q2_max_lp=mlp2,selection_mode="uniform_reservoir_streaming_k1",strictly_decreasing_all_hops=True,bit_exact=True))
 return out
def _verify_deg72_strict_witness(V,miss_f_by_p,miss_g_by_p,w):
 mul_z,isp=V._mul_z,V._is_prime;q,s,t,sd=int(w["q"]),int(w["s"]),int(w["t"]),int(w["side"]);aa,bb=tuple(w["aa"]),tuple(w["bb"]);_verify_ideal(sd,q,s,t,isp);av=sum(aa[c]*pow(s,c,q)for c in range(8))%q;bv=sum(bb[c]*pow(s,c,q)for c in range(8))%q;assert sd==1 and bv!=0 and(av-t*bv)%q==0;a3,b3,ng=_deg72_ng(aa,bb,mul_z);nfr=_deg72_nf(a3,b3,mul_z);assert nfr%q==0 and(nfr//q)%q!=0;nf=nfr//q;assert _is_oh_coprime(aa,bb,mul_z,lambda v:_fast_norm_q15(v,mul_z))and not _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p);ff=[int(p)for p in w["facs_f"]];fg=[int(p)for p in w["facs_g"]];assert math.prod(ff)==nf and math.prod(fg)==ng and all(isp(p)and p<q for p in ff+fg);ch1=_find_deg1_child(1,max(ff),aa,bb,isp);assert ch1 is not None and ch1[1]==max(ff)<q;_verify_ideal(*ch1,isp);return dict(q=q,q_bits=q.bit_length(),max_pf=max(ff),max_pg=max(fg),drop_factor=round(q/max(ff),2),nf_bits=nf.bit_length(),ng_bits=ng.bit_length(),parent_ideal_ok=True,v_q_eq_1=True,oh_coprime=True,real_2core_fb_retained=True,strictly_decreasing=True,largest_child_ideal=list(ch1),scan_orbits=int(w["scan_orbits"]))
def verify_q15_exact_deg72_h5(b85_path,V_mod,DS_mod=None,full_replays=False,hi_replays=0,root_dir=None,mu_prod=None):
 t0=time.perf_counter()
 if DS_mod is None:DS_mod=getattr(V_mod,"DS",None)
 if DS_mod is None:import q15_descent16 as DS_mod
 isp=V_mod._is_prime;mul_z,norm_q15=V_mod._mul_z,V_mod._norm_q15;p_calc=((U_T-1)**2*(U_T**4-U_T**2+1))//3+U_T;r_calc=U_T**4-U_T**2+1;assert p_calc==P_T==7207 and r_calc==R_T==601 and isp(P_T)and isp(R_T);assert P_T%15==7 and pow(P_T,4,15)==1 and pow(P_T,2,15)!=1;w_pi=((U_T**3-U_T**2-U_T)*pow(U_T+1,-1,P_T))%P_T;x3=(U_T*w_pi*w_pi)%P_T;assert(w_pi*w_pi+w_pi+1)%P_T==0;assert(pow(x3,3,P_T)+(w_pi+1)*pow(x3,2,P_T)+x3-w_pi)%P_T==0;assert pow(x3,(P_T-1)//3,P_T)!=1;assert math.gcd(R_T,(P_T**12-1)//R_T)==1;assert math.gcd(R_T,math.lcm(P_T**4-1,P_T**6-1))==1;a_t,b_t=[2,-1,1,0,-1,1,0,1],[1,0,-1,1,0,-1,1,0];assert _fast_norm_q15(a_t,mul_z)==norm_q15(a_t)and _fast_norm_q15(b_t,mul_z)==norm_q15(b_t)
 def _nfg(aa,bb):
  a3=mul_z(mul_z(aa,aa),aa);b3=mul_z(mul_z(bb,bb),bb);w2b3=mul_z(V_mod._W2,b3);ng=abs(norm_q15([a3[i]-U_T*w2b3[i]for i in range(8)]));a6,b6=mul_z(a3,a3),mul_z(b3,b3);a9,b9=mul_z(a6,a3),mul_z(b6,b3);t1=mul_z(V_mod._WP1,mul_z(a6,b3));t2=mul_z(a3,b6);t3=mul_z(V_mod._W,b9);nf=abs(norm_q15([a9[i]+t1[i]+t2[i]-t3[i]for i in range(8)]));return nf,ng
 nf0,ng0=_nfg(a_t,b_t);assert nf0>0 and ng0>0
 for e_sig in(1,7,4,13):
  sa,sb=[0]*8,[0]*8
  for j in range(8):
   pw=V_mod._YPOW[(e_sig*j)%15]
   for i in range(8):
    sa[i]+=a_t[j]*pw[i];sb[i]+=b_t[j]*pw[i]
  cb=sb
  for _ in range(3):
   assert _nfg(sa,cb)==(nf0,ng0);cb=mul_z(cb,V_mod._W)
 _all_h5=json.loads(lzma.decompress(base64.b85decode("".join(_EMBEDDED_H5_ALL_B85.split()))).decode());data=json.loads(lzma.decompress(base64.b85decode("".join(Path(b85_path).read_text().split()))).decode())if b85_path is not None else _all_h5["e"];tw=data["tower"];assert tw["u_t"]==U_T and tw["p_t"]==P_T and tw["r_t"]==R_T;assert tw["deg_f"]==72 and tw["deg_g"]==24 and tw["ball_pts"]==2496;assert tw["kA"]==KA_T and tw["kB"]==KB_T and tw["T_g_bits"]==T_G_BITS and tw["T_f_bits"]==T_F_BITS;fb=data["real_2core_fb"];assert fb["b_fb"]==B_FB and fb["rels_2core"]<=fb["rels_collected"];assert fb["f_retained"]+fb["miss_f_count"]==fb["f_total"];assert fb["g_retained"]+fb["miss_g_count"]==fb["g_total"];miss_f_by_p=defaultdict(set)
 for p,s,t in data["miss_f_ideals"]:
  assert p<=B_FB;_verify_ideal(1,p,s,t,isp);miss_f_by_p[p].add((s,t))
 miss_g_by_p=defaultdict(set)
 for p,s,t in data["miss_g_ideals"]:
  assert p<=B_FB;_verify_ideal(0,p,s,t,isp);miss_g_by_p[p].add((s,t))
 assert sum(len(v)for v in miss_f_by_p.values())==fb["miss_f_count"];assert sum(len(v)for v in miss_g_by_p.values())==fb["miss_g_count"];miss_fns=_miss_kappa_tables(DS_mod,miss_f_by_p,miss_g_by_p);recs=[]
 for row in data["compact_recs"].split(";"):
  ps=row.split();assert len(ps)==10;recs.append([int(ps[0]),int(ps[1]),int(ps[2]),int(ps[3]),int(ps[4]),int(ps[5]),int(ps[6]),int(ps[7]),float(ps[8]),float(ps[9])])
 assert len(recs)==100;rec_by_ideal={};seen_orbs=set()
 for r in recs:
  side_i,q,s,t,is_d1,m_r,m_2,sv,mu_r,mu_2=r;assert q>B_FB and is_d1 in(0,1)and 0<=m_2<=m_r<=sv and mu_r>=mu_2>0.0;_verify_ideal(side_i,q,s,t,isp);orb=min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3));seen_orbs.add((side_i,orb));rec_by_ideal[(side_i,q,s,t)]=(is_d1,m_r,m_2,sv,mu_r,mu_2)
 assert len(seen_orbs)==100;assert len(data["live_ctrl"])==2 and len(data["live_d2"])==2
 for cside,cq,cs,ct,er,e2,esv,emr,em2 in data["live_ctrl"]:assert rec_by_ideal.get((cside,cq,cs,ct))==(0,er,e2,esv,emr,em2)
 for rec in data["live_d2"]:
  c1s,c1q,c1s0,c1t0,m1r,m12,sv1,mu1r,mu12=rec[1:10];assert rec_by_ideal.get((c1s,c1q,c1s0,c1t0))==(1,m1r,m12,sv1,mu1r,mu12)
 n_replayed=0;_ssc=({},{})
 if full_replays:
  for cside,cq,cs,ct,er,e2,esv,emr,em2 in data["live_ctrl"]:
   mr,m2,sv,mur,mu2,fr=_scan_ideal(V_mod,DS_mod,cside,cq,cs,ct,miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=miss_fns,ss_c=_ssc);assert(mr,m2,sv)==(er,e2,esv)and abs(mur-emr)<=2e-4 and abs(mu2-em2)<=2e-4;assert 0<m2<=mr<=sv and fr is not None and _strip_fb(fr[3])<=T_G and _strip_fb(fr[2])<=T_F;n_replayed+=1
 d2_chain_summary=[];chains_to_run=data["live_d2"]if full_replays else data["live_d2"][:1]
 for rec in chains_to_run:
  par,c1s,c1q,c1s0,c1t0,m1r,m12,sv1,mu1r,mu12,c2s,c2q,c2s0,c2t0,m2r,m22,sv2,mu2r,mu22=rec;ps,pq,ps0,pt0=par;assert B_FB<c2q<c1q<pq;_verify_ideal(ps,pq,ps0,pt0,isp);_,_,_,_,_,fr0=_scan_ideal(V_mod,DS_mod,ps,pq,ps0,pt0,miss_f_by_p,miss_g_by_p,first_only=True);assert fr0 is not None;aa0,bb0,nf0_r,ng0_r,lpf0,lpg0=fr0;assert _strip_fb(ng0_r)<=T_G and _strip_fb(nf0_r)<=T_F and not _hits_missing_fb(aa0,bb0,nf0_r,ng0_r,miss_f_by_p,miss_g_by_p);n1_val=nf0_r if c1s==1 else ng0_r;assert c1q in(lpf0 if c1s==1 else lpg0)and n1_val%c1q==0 and(n1_val//c1q)%c1q!=0;ch1=_find_deg1_child(c1s,c1q,aa0,bb0,isp);assert ch1==(c1s,c1q,c1s0,c1t0);r1r,r12,rsv1,rmu1r,rmu12,fr1=_scan_ideal(V_mod,DS_mod,ch1[0],ch1[1],ch1[2],ch1[3],miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=miss_fns,ss_c=_ssc);assert(r1r,r12,rsv1)==(m1r,m12,sv1)and abs(rmu1r-mu1r)<=2e-4 and abs(rmu12-mu12)<=2e-4;assert 0<r12<=r1r<=rsv1 and fr1 is not None;n_replayed+=1
  aa1,bb1,nf1_r,ng1_r,lpf1,lpg1=fr1;assert _strip_fb(ng1_r)<=T_G and _strip_fb(nf1_r)<=T_F and not _hits_missing_fb(aa1,bb1,nf1_r,ng1_r,miss_f_by_p,miss_g_by_p);n2_val=nf1_r if c2s==1 else ng1_r;assert c2q in(lpf1 if c2s==1 else lpg1)and n2_val%c2q==0 and(n2_val//c2q)%c2q!=0;ch2=_find_deg1_child(c2s,c2q,aa1,bb1,isp);assert ch2==(c2s,c2q,c2s0,c2t0);r2r,r22,rsv2,rmu2r,rmu22,fr2=_scan_ideal(V_mod,DS_mod,ch2[0],ch2[1],ch2[2],ch2[3],miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=miss_fns,ss_c=_ssc);assert(r2r,r22,rsv2)==(m2r,m22,sv2)and abs(rmu2r-mu2r)<=2e-4 and abs(rmu22-mu22)<=2e-4;assert 0<r22<=r2r<=rsv2 and fr2 is not None and _strip_fb(fr2[3])<=T_G and _strip_fb(fr2[2])<=T_F;n_replayed+=1;d2_chain_summary.append((pq,c1q,c2q,r12,r22))
 assert n_replayed==(6 if full_replays else 2);arms={"f_ctrl":[r for r in recs if r[0]==1 and r[4]==0],"f_d1":[r for r in recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in recs if r[0]==0 and r[4]==0],"g_d1":[r for r in recs if r[0]==0 and r[4]==1],}
 for nm,rs in arms.items():assert len(rs)==25
 def _stats(rows,idx,mu_idx):
  xs=[r[idx]for r in rows];mus=[r[mu_idx]for r in rows];lqs=[math.log2(r[1])for r in rows];n=len(xs);mn=sum(xs)/n;mu_mn=sum(mus)/n;vr=sum((x-mn)**2 for x in xs)/(n-1);res_vr=sum((x-(mn/mu_mn)*m)**2 for x,m in zip(xs,mus))/(n-1);mlq=sum(lqs)/n;slope=sum((a-mlq)*(b-mn)for a,b in zip(lqs,xs))/max(1e-12,sum((a-mlq)**2 for a in lqs));q_vr=sum((b-(mn+slope*(a-mlq)))**2 for a,b in zip(lqs,xs))/(n-2);pois_p0=sum(math.exp(-m)for m in mus);return dict(n=n,min=min(xs),max=max(xs),mean=round(mn,2),mu_pred_mean=round(mu_mn,2),obs_over_mu_pred=round(mn/mu_mn,4),pois_p0_sum=round(pois_p0,3),fano=round(vr/mn,3),fano_mu_adj=round(res_vr/mn,3),fano_qadj=round(q_vr/mn,3),n_zero=sum(1 for x in xs if x==0),)
 raw_s={k:_stats(v,5,8)for k,v in arms.items()};c2_s={k:_stats(v,6,9)for k,v in arms.items()};n_zero_raw=sum(s["n_zero"]for s in raw_s.values());n_zero_2c=sum(s["n_zero"]for s in c2_s.values());pois_p0_raw=sum(math.exp(-r[8])for r in recs);pois_p0_2c=sum(math.exp(-r[9])for r in recs);pooled_cal_raw=sum(r[5]for r in recs)/sum(r[8]for r in recs);pooled_cal_2c=sum(r[6]for r in recs)/sum(r[9]for r in recs);assert all(s["obs_over_mu_pred"]>=0.90 and s["fano_mu_adj"]<=1.60 for s in raw_s.values());assert all(s["obs_over_mu_pred"]>=0.90 and s["fano_mu_adj"]<=1.60 for s in c2_s.values());assert pooled_cal_raw>=1.00 and pooled_cal_2c>=1.00;assert n_zero_raw<=12 and n_zero_2c<=18;f_raw_tot=sum(r[5]for r in arms["f_ctrl"]+arms["f_d1"]);g_raw_tot=sum(r[5]for r in arms["g_ctrl"]+arms["g_d1"]);f_2c_tot=sum(r[6]for r in arms["f_ctrl"]+arms["f_d1"]);g_2c_tot=sum(r[6]for r in arms["g_ctrl"]+arms["g_d1"]);surv_ctrl=sum(r[7]for r in recs if r[4]==0)/50.0;surv_d1=sum(r[7]for r in recs if r[4]==1)/50.0;surv_ratio=surv_d1/surv_ctrl
 assert surv_ratio<=1.08;sd_data=_all_h5["f"];sd_p=sd_data["params"];c4=sd_data["cohort_4000"];assert sd_p["ball_pts"]==2496 and sd_p["lb"]==14 and sd_p["nA"]==19 and sd_p["nB"]==21 and sd_p["kA"]==6 and sd_p["kB"]==1 and sd_p["iA"]==20 and sd_p["mesh"]==28 and sd_p["selection_mode"]=="uniform_reservoir_streaming_k1";assert sd_p["B_B"]<sd_p["q_lo"]<sd_p["q_hi"]==sd_p["B_B_par"]<(1<<23);sd_recs=[];sd_orbs=set()
 for row in sd_data["compact_recs"].split(";"):
  ps=row.split();assert len(ps)==14;r=[int(ps[0]),int(ps[1]),int(ps[2]),int(ps[3]),int(ps[4]),int(ps[5]),int(ps[6]),int(ps[7]),float(ps[8]),float(ps[9]),int(ps[10]),int(ps[11]),int(ps[12]),int(ps[13])];assert sd_p["B_B"]<sd_p["q_lo"]<=r[1]<=sd_p["q_hi"]and r[4]in(0,1)and 0<r[6]<=r[5]<=r[7]and r[8]>=r[9]>0.0
  if r[4]==1:assert r[11]>(1<<23)>sd_p["B_B_par"]>=r[1]and r[12]in(24,25,26)and r[13]>=0
  _verify_mini_ideal(r[0],r[1],r[2],r[3],isp);sd_orbs.add(_mini_canon_orb(r[0],r[1],r[2],r[3]));sd_recs.append(r)
 assert len(sd_recs)==100 and len(sd_orbs)==100;sd_w_arms={"f_ctrl":[r for r in sd_recs if r[0]==1 and r[4]==0],"f_d1":[r for r in sd_recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in sd_recs if r[0]==0 and r[4]==0],"g_d1":[r for r in sd_recs if r[0]==0 and r[4]==1]};assert all(len(v)==25 for v in sd_w_arms.values());assert c4["n_reached_d1"]==3200 and c4["n_ctrl"]==800 and c4["n_total"]==4000 and c4["n_zero_reached_d1"]==0 and c4["n_zero_total"]==0 and c4["worst_stratum_zero_rate"]==0.0;a4=c4["arms_2core"];assert a4["f_d1"]["n"]==1600 and a4["g_d1"]["n"]==1600 and a4["f_ctrl"]["n"]==400 and a4["g_ctrl"]["n"]==400 and all(v["n_zero"]==0 for v in a4.values());cp95_d1_live=1.0-(0.05**(1.0/3200.0));cp95_tot_live=1.0-(0.05**(1.0/4000.0));cp95_d1_ub=math.ceil(cp95_d1_live*1e6)/1e6;cp95_tot_ub=math.ceil(cp95_tot_live*1e6)/1e6;assert cp95_d1_live<cp95_d1_ub<0.001 and cp95_tot_live<cp95_tot_ub<0.001 and c4["pooled_obs_over_mu_2core"]>=0.94 and c4["surv_d1_over_ctrl"]<=1.02 and c4["max_fano_raw"]<=1.50 and c4["max_fano_mu_adj"]<=1.20
 for sl in("f","g"):
  st_s=c4["strata"][sl];assert sum(st_s["parent_bits"][str(pb)]["n"]for pb in(24,25,26))==1600 and all(st_s["parent_bits"][str(pb)]["n_zero"]==0 for pb in(24,25,26));assert st_s["fb_overlap"]["le_med"]["n"]+st_s["fb_overlap"]["gt_med"]["n"]==1600 and st_s["fb_overlap"]["le_med"]["n_zero"]==0 and st_s["fb_overlap"]["gt_med"]["n_zero"]==0
 assert mu_prod is not None and float(mu_prod)>=1200.0;mu_prod=float(mu_prod);rdir_use=Path(root_dir)if root_dir is not None else Path(__file__).resolve().parent;sd_live=_replay_strict_d2_chains(V_mod,DS_mod,rdir_use,sd_data["live_d2"][:int(hi_replays)],sd_p)if int(hi_replays)>0 else[];deg72_w=_verify_deg72_strict_witness(V_mod,miss_f_by_p,miss_g_by_p,sd_data["deg72_strict_witness"])
 return dict(protocol="fixed_2window_ea_gated_kB1_deg72_24",strict_dec_q15_4000=dict(tower="Q(zeta_15)_deg32_24_real_2core_fb_B14",strictly_decreasing=True,selection_mode="uniform_reservoir_streaming_k1",ball_pts=2496,n_reached_d1=3200,n_ctrl=800,n_total_orbits=4000,witness_100_verified=100,q_band=[sd_p["q_lo"],sd_p["q_hi"]],B_B_lt_q=sd_p["B_B"],B_B_parent_lt_qp=sd_p["B_B_par"],surv_d1_over_ctrl=c4["surv_d1_over_ctrl"],n_zero_reached_d1=0,n_zero_total=0,cp95_ub_reached_d1=cp95_d1_ub,cp95_ub_total=cp95_tot_ub,worst_stratum_zero_rate=0.0,pois_p0_2core=c4["pois_p0_2core"],p0_h5_floor=0.001,mu_prod_min=round(mu_prod,2),pooled_obs_over_mu_raw=c4["pooled_obs_over_mu_raw"],pooled_obs_over_mu_2core=c4["pooled_obs_over_mu_2core"],max_fano_raw=c4["max_fano_raw"],max_fano_mu_adj=c4["max_fano_mu_adj"],max_fano_qadj=c4["max_fano_qadj"],arms_2core=a4,strata=c4["strata"],sha256_4000_jsonl=c4["sha256_4000_jsonl"],live_d2_chains_replayed=len(sd_live),live_d2_chains_verified=sd_live,),deg72_strict_witness=deg72_w,usable_implies_surv=True,full_replays=bool(full_replays),tower=tw,real_2core_fb=fb,disjoint_c12_orbits=len(seen_orbs),live_replays=n_replayed,d2_chains=d2_chain_summary,q_match=dict(
 f_ctrl_q_mean=round(sum(r[1]for r in arms["f_ctrl"])/25.0,1),f_d1_q_mean=round(sum(r[1]for r in arms["f_d1"])/25.0,1),g_ctrl_q_mean=round(sum(r[1]for r in arms["g_ctrl"])/25.0,1),g_d1_q_mean=round(sum(r[1]for r in arms["g_d1"])/25.0,1),),raw=raw_s,post_2core_fb=c2_s,n_zero_raw=n_zero_raw,n_zero_2core=n_zero_2c,pois_p0_raw=round(pois_p0_raw,3),pois_p0_2core=round(pois_p0_2c,3),pooled_obs_over_mu_pred_raw=round(pooled_cal_raw,4),pooled_obs_over_mu_pred_2core=round(pooled_cal_2c,4),fb_retention_f=round(f_2c_tot/f_raw_tot,4),fb_retention_g=round(g_2c_tot/g_raw_tot,4),f_d1_over_ctrl_raw=round(raw_s["f_d1"]["mean"]/raw_s["f_ctrl"]["mean"],4),g_d1_over_ctrl_raw=round(raw_s["g_d1"]["mean"]/raw_s["g_ctrl"]["mean"],4),f_d1_over_ctrl_2core=round(c2_s["f_d1"]["mean"]/c2_s["f_ctrl"]["mean"],4),g_d1_over_ctrl_2core=round(c2_s["g_d1"]["mean"]/c2_s["g_ctrl"]["mean"],4),surv_ctrl_mean=round(surv_ctrl,2),surv_d1_mean=round(surv_d1,2),surv_d1_over_ctrl=round(surv_ratio,4),wall_s=round(time.perf_counter()-t0,4),)
_EMBEDDED_H5_ALL_B85="""{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;5_vfpj`kxh=`&$EdM$yVj&j4>T~M5!-(3NMP*SyR{9;Ge_J~kamxPfeUE7S7byd+V3nY4nlPL%8vp<QwLllI_xm|(>D4=UiMHOmkd#0$wSJxd^gruiz1vd6`-w-DfpOq5E<`2b@7yelqj>HO!vGJ4hLXG{-5A?!b!4D;F#4mlRNPAdD@-&QMF6o`0T%@XC!4vAyQu-(K6YS#T%L12cBA>sW4;U<yG3aRcg~Y>@%K)PEZPMt)h|BnclHb?+olS2^d@LvK^#Ts?7rbfb#aZfQ{c_2zjvPxr)!vqrpti2syca5{x@1Z?AsPe?sPL4qqI={p-eK80)DT}*r}MYc~yNgUjo1wentj`@GzY&*FH>NGn8v)t4Cu{GRD}9p&kAK#Y!6qN^)p9`j7zPn5?bbaXbyx;JFR6bfK|iOE}MihUZvN08sHLMStCnhJ1T~=(H;L6!JbbfT~hK94V;(JFj25e(+!!9tFSmW1*z<8|Ja>jpy31mK{MkKh|9#O<()QALa<7t?Z4^Zf1$8get-!vt8Httf$)hf7g^}MByJ{2L<D5_c@A7OtIY@)_FHiK72tND~dxG`eX|F)r(bW#bD?O2zZW*4Utvu$2aJ(2X^1eeqeLCvGX<m|E-aUwiHhYEUCIX)FN-y%PXv-nNh*{e6u?O8hMO*yr&oso&s1!gBa&{Jj9=1N_zw61Gs!vuWfX>>5C1Sbk+;xz;&z~xK>R)4<$t?CCGW~9Odk-i>A`m^GuWN$j20UNR#nI1)XhgL0g~e%&y)aMv=!elkz#sKyX0iO;49QQL~$bF^SPo6RG*p+-p&|^=xf!4Vz$cPA#ynC+v6cCQW^rEsH9(42sa4LdwQHK-&eC*semTHm9IWQAK+f$rqf@T91XnZ2QmEW*=kdo2oj52hY_Ne=$_uNr{nb=oEWiK~+`Iv21}BQT!I}=6fv5E;*IjG%JR&mq1^`=P4A+y#+^NW}Lu8w$sna2`AvNHOzqi6<?xe^csn+P}P4QF^KGfS3Y|JzgY(PXtI#obOiLV1U$MdGmmFEjx0#^q~Hf)c2Bk#r?{-MU(@3u1KY|?zOe=~)fFN}N(jmTqHI4aA!SQ&MaFtqXcK0MbQDZK<bwdj{Kt0UvvjyjKX@F?SmqJF==ZMB*OB$jD>>v$m5!=aeTZiQqb5o25@|$zwe^bzjSz!=_bLAof*_g~+=B4%vc~i!b?SPk7bO|Bw16DPs9W=C^9?vN)T1YNwc(2(=>V{dK{2_MhG`k87y#jV>SJyX((Bd+S-2JO*bw|eoNRd`kgUf~X>}rC<5vC(j0=bFhdwA#<i%JdDc*I4>Apg;P}IShb09gaAYs<XkK<iWk9aQ#9DHuq_cUS~ePkV=<&)s)yL>hu@z;z*eGi56ofW%nC!=}*JJyILUhSBIK6kmYj!|x<T`h{LAtqVmgMskrjmzd)W|4)PM8CK5ogH-USdFMCnG;a6pl4ljxLGS7=oB^ze#@`6<>bHGW4E*UZq^AhJWEBjLOFCV7Sd26PyFwY96A^kU1us{23s}$bY0Y}>9G&_s(!N>+(|@yJmdrsfBs@x<EuB;c*99k)k`X#kVHz)%O(&Cr$RX;y|k&ZlVD0Ke<6>4s^|Co|7RFJGl>aP`)}rscJYjPtGa+S<u!?Is>8#uH8O@%w_=J1{S_e?ibC~Yc~LU7wF@#VK&Nr__RogNAF)4{+FiZLJ<ON0i=I7$11B3zV-zO`K--@rBdS4mPnCduoHW;CzZX)PZ>x3Xd(ohz{=Dix0F)|D)OQ-{OnJ0-X^!&!xM##*_i?_wO?=fLm;ovZy-YZj{W<;bx0*zbAh|-=M3AYG(3i&e&x7Nb9Mp<qL#^K}@G{Pt!->N6c{Roa5Xj91@Ww!H)>$sdHcKuH<q4%$RKv(pdY%fQM;E3f>EO}SlWUujzA6G<zbj;AK1K<oVymcff++*2jtUspE<Z|;(Kmx4Vw^djGj^cWWf4<GgDvT-PP1{OV3L*hD<OfL<0Pk#i#g}pk}Z%ynpzvzGz1_1X2#KQE<$48G|$r36vrR9tfVyy-^V8pa3ka|O{Cc8DQUVe$Q|^LT8$g*=Mq=pAaa0b!s&X6&usP*e$*yrCL*WTL`SD)p{~7-`H&{2UAIm{817Dl;{uc5A`NF}9Ou(uRE$UqUI`TPij)Zoyr*K7BOxr+UNEaJPR0vG{1>zWxtNXDu)Iz-LwlzGI1r@*ulr2N5AGOpcX<_i%u=m^`nn>hKL2WzNr(8oq}2~KUETQ_)Q>+CF8^#Aoj7H=$0fAxD-oH?{Iz#%GqXn%Y3yV#oS-pNJw#c#%f}O_hI9p7AWs2>|GjxIi*BIy&cLT+F9Ta}cfr4Gq4`NmufQn^-wvEbE+1ZY72gqb3#P&63ZCn-tfA=urkr0`sRSJaGxLCeSl|cSCDl;3J9WvRJq-7+dP$wxZG)9{<Lc{%-63Hq8dB6e?}~pINeCf=cH;JXOD}r-NoH9tu55!DgEzb_Po;I>{)IDU`aIlpaFp$|I=I%gg?N0~ZUj|`e*aX7H<hN+2AJIX0O?PD|1Y2P$Jbn5xbsI@OO2s}#+6kc^1r&;#fSG<BH8$hmt+{b5&8HpFW*oE>j03#hpiv4REaf8`e9TXup+oNr}(+ah-Ig$c&&Dc_q7x`SV%m%P%`!#YWp^>0CAJQ7$Q#|@;6Mj*lj2Z8L8$MWzo^p1A~$5#k|4RbF^aPsq$7gN;N9yyZ$(lqdcZme3{44!QX%Hj>xYs{I$z-li!0Ci*TUA+s=OsjV`xu(0cMQ6@)ceL9?W#qRRTqfnqG?U-JhTh+}#`xVzC0L!zu<iyzkM2G$t#kO9!mq&4xFO3O_Q%XKoW*mSemF}vkAgmoJ<y7VXh*bLUZCF;}}(v6pTKx$YPK9udPqRPN>sPLy6jCEmmrCK$O>zdXvwZOJ1yjYm2?O~F>p#1GJe`%eh?CM{sOtzBLEd3bSyg)OvrAhMBXpxE$n1r8U$pCa}uN5*AEel;Vu@jc1v5J6kAzj9Rigb{f-DRk#K4oa0YzeX^Iw<{%wG-zwnRO}318Tq+MO6=>8_%EotAP27VP7%?T2I7vibvO0v5d?-a*N}2wxpt5rCg98GsAOH0WjI6#q^*B&Fl?%5G|Sy23B(A<^P?{_4r6};I8#cWvmstz)J)<PNyhuKLq_!Vd+04-&*-?tDJf8b~2-sacOPor6SC5=Vty%C`zdMDYHQp!|HFRGdfy?{pR6Gn@VE8woqyfW{B3IrSF20Nmca=6I5PC7O+gV0yH`;_%_BoAIMhIFua3}PT<nx?Qm|G8-C{cZDms@tVd@h>g(sI9h_?eho*8h*Iu}_uBQI2PLdHd@j%8ajG*Eu)2M-+{zPQK9viV`s)Uj-y~|W?rBuESA7$X3x{$D^<xI?zdJ#~I+@~VXzd`m`l9W8kS40e;#=(2Wvvi5bix2u_bj((4Ju91M#Aj$0JplTEg+r(w5w!Bt8P=@I7PH{2f4BZ5g`JMg>M<_i%}>~%QO(HxR3XUjZ*e}%J^AxX0K-lboA*rP7IlWKBW@Goe(gfcpCr?r^8p1Pr_3k_$qFPY5LsP$oDQlQNRpGzhHK2vd_YpI%y21pjD-M@>F&mVx)`bmLvt`FW*2duiC@~SY&@9rwYZkt7%FI5xLl?gCz-9&X5aT@`Sgv9xezHNcM9NA;foFAYj3@imybpE^+}Xf0+FgFNH<JuV&mxYK*smc&^;^Y;SraAm@01AdHbN&f1u&|v_dk_5bWN62UOo3s&CtBb-5piSv{MgNh4<8;tb+woISzA$BAAk5+zW=lq%TUS7Q-J?oI;6Zx3(um$VJ<$Z}_f{WSVXNo>jrOD!b_*icy#Mwp&zj409P)heYW({n)r>MiWoxzO^D?Qht>m7UCiDJy7APNf;#M{_GvLaCq8L_I6MQnlv!kWbdP{-oBO4jGp`){>9pypTlH2_ak-24KsMc>d5DFG|}DS{lecsHTpj8i>XV<ph!mPqaYr(L78(eQ!y!7;kHvUTzDe#kAs14>$&c25~mx6qYedV5RRsSOXrzlYoG#tz-ykAlC=-G1m02A^A<V6)+sQ+;oQjUVt%33bGo#0t3}JAZf|q-vtnc-$5=@c=#oruLXSvf6+VQf{Ak;!*#~xo^;j4yW)O?>qBcvmNMnMykKeYMFn^l$xdblHb2$kU=#8EZO^ppKPOeim6dRSoCn7kx$P3gBg^Q{wzfl<q&jo5<&+pEB^CGdeCsjzf2GBLX$+l#vGDMSjzp$yDf0CB;G%uZ@ER~h44cI2N&Obngo)W|8{jyDFRSkjq%BHx??3|~^JGTfHFt;RmrQfW!{e<$c-+MxrmRC%c13Lv@lzJ(WSW0E;XO2;96Sw2=c34`b=elLE6*lU=+ifMcrc(Yz`z$2cm${t<#pTNhTt%)V3}BV4y>UiLV<88oy!%|kTAgijW2~OKugwGrD7~F?9$IE6Y0EK!akPzW#tm)7;I9HID#$RGZB)Te%c|3=&JsCZ9zrjT;5TUKTrlIpow=1cinh4efA~iKp`RqE_3=oPf<ybiieWLHJR9Ug9<o$Q<!J7V?jH|_g5NLdOcF|UvPVQz99iR`F@#Mb6zr7Mr_>m{ARa4C5<mH^|7?FKb3_3&Q{Xuj+@Q2x+UriLI3f5jNu$Zlzb$z|DaJoO{`vAvje*nfs5b4aGIR_Z%mgSFfe@g%bEg~mXKjc<f91dkZCXpSeLuV_=+Ya(ziPwsQOj(Ao<6gx?Y-}Fh=;Inua8#c$#nD_~pNXQNt6f`so#E*7tuhq_(K<;WWjp36`fzXB-__@Q6>AK88sv{Mu(*<agbT$Y~b0F>E39=zNZM$xyHm65+D6LF3zQo;ZV3(eScZBA58*mxRWY-YArr`IrI{2)E-7)_C;95uTlPAn10V(=HeZ%^BQyfxkq<^ff8Ui>*FHL~z<C&_KNE3EyAPT_Uyz$trPBpwPq>p6hCnsRWhLZ#-=j1#0i=UYxQOr{`hqCr_Q*Q$49e!E50iaA1wfu=-hNw8qla+@x|t=hXj6Ge*>e8RPLzmPIwPge^`MJrPk&`G|$86V(0Et=!yLTl=xbE8h0l+Ns*mKZIbiA;=wAT$@6$4*MHk2}_;^0g>IDPk8D1(0<r#)xDQz@^(iDc{)^-7Uo%R>~?WDm8(^e1tzbAR?r9*%X}j9ft3Da&M&$vJXy~HWK{Rnis!Vn?pBNWL%#GWWhAKfo3Z8(M`sxta(H7j(6S86q5EH2wI~#nsVk%2I8o1yn$Q~xm`LcsS#|+FLwA`Fvau&?BQ1tEqWOn6`ZEoK|4k{GW(FS{7mkoVIP>gH=bv5i>SIq6cR<13mN=aX*8+OFu^_?a>Zh&Tn3D|_npYf}sUO<%2#mZin!JRdQzR}@q9tpztXLVmcx=Qm`oRx2cb4Z$$-h1O#wj=RY?*D+TLZv@xI|{F_VEX1R6rg(iqY!1y#}kfab+b!z%kKeis&eBv6`rgND0Ps<_ZaRX35N2DmD$|?p`yOvOn#4x9vW<TE^~>2#`%fw_n^NG_=x>x)K5Tdy*27p1nu8(6QaREM5>JRx49b4d5n$?|WE*<Ed)fZXX?#mJ-{Qdv(!CocRZJY8x8k{$5~FX^}J9up8e(B!*J()U=>4?|RL4pWX+k&zT4xC?b0kIZniBs|65};BE%-(AZl_k0S2-OWL;Pk=R39L92G;V%XlFVnK_+5DFR416KBJ`9e1O&_^!!n~}O@JL4U=Dx7$H8d1aR$H)1VC~@~>u6QLeEYafmr|O}yADAV1xAKWfFJl6cediEradcc%_3bcU;XeFlP%Ye~?O_l(z(GIW;II&r?q6kbzciE#?KVY#010Yr1URd$yq}EutLw;#K;M|!hsHjH#;l}9`VRX9Pw|!M_}hkIhl14N{yy?HH-d$A6d^4uVpjf)xx2N%=h7+`%4Iua?tZ&ioxl>{<|*DJvOx^3-O&0H!KN0NIy!W{dUnnB`<V^IvoYsAH4QK)K}ggoUG((x1RyGgR+7`x6$*i8+-PeAujJkW$+DUKqe~rH0TO$X^glB-E`nluhs)PB{OqHL{!Nj5^SAdOmDP?7BnZ3G2x*(it-M-rrBJS&7bv&VPad*`Cau&?Af9KV0<}9=vs9gKeaeeWk9v<vteJL24~dtssbpC~4vz<qQ+fY<7<FF}HT7U~c$00(=_XVDONyL@ez!J`%$I9Ilus%MpmO8}c7*Z5_#FP-ar=)d=M1n6<I6_Zc=?3KOHTl5PC0jXZ+TL+N6;}N$)RO}g-W#X8<s*GLXY6!F75eQXkL-^LPV+~puLTh0>N7v)>nQrc&2(LLcUUqz<C@tx&tT)YWPdx1LjI;=Qxh2#9Q#Cvd!NxIHqvT^ls_NU?<$d+|e^VL?69qbnM(g7WNN8PBjuCWYE#RWn#S<wN+XTkWPrmS?fdUak<}K?3P3%SFSZg<v}2kByQ&M_$}D5Y}?HZE&Fasfs~q)bEq*uz_f{1Jy&DT!}ZXwgSp;Zz`b>mkU3~JR2RM&08p{vh4^YvcH!c~oYaoxi0>VQbQ*N>rw27E#Xx>>h9Ol~3fO+voA~zqv<(nvz5n>d#&wayP?xlZ4Z(l;?9+FNoILa7lyk?Ty*6hAXT04FvT&h#p{AM>*KFUo;&h1%EcMxQx=Wo`8AW|27<oYixx(SZ(|ElZM+8&$9G7}LK4Qmt5gq^Yg#DAh&;EJZkJNH3E*)UBxmQH42)lM(R5_q=Hh|4m20%VJ47cwQ)|<n(%xiTKB^^P<O83zBa+U8O+9IQ}a~X&CjhAR(rDR|@0{!@Ohnc$bJMjVj4gS9TizMc>CM{=U(q2hoE<pDOkp~vhrit8=VZkE%LAO_&c$JW{oND@eIY93rZ9kWY`ZyeGJMJuweZ{O4TxG`2o-hEz`(H=2dqCB0<8a$#=eQm2IeQpi6~OvR4KQ(pLX7RxklqlfX)T!L`pC}J_2|X+o;-xvjwDf<qNqq=()hRHazw}7EKu#pQw;7tLp3*j+L^@_!C9o+;(<q0F89m7B0KbO^sFQCG#lMJQj>THH71Tw)O7Mar=$>;T=->GAN)J2lM4X}qKhAk7x{UK_maJN$llGG*CXAN(ScTf4qe<N>u7FkxiMhHYBEGR^B6BxOW6H#0KoS9oMT&C4)%?~PbeWhI;DelTHf^bzd@&K?>dmAL51g5W&oD`_QyomyMKa|Di&Zm?OsY&5`&tl!*b*Iw8o-ieSb@u<oLt!-IH%y0#0+8o^$Zj7at=u^#A~hM&8ujeF2lE2w?Z4orWgpFJt;n4hoT|TI56~KJ8KY`WTuIt?~ru+g^Iusvb^^bpIUXMxqAc$^YOpPt~h8*;kt)Z^xEQB55U0(d$SO)PI5fB#kxtb8Ua{X8|X5B|%<-I*e_spH+2lZ<6-w2gb<U`u?$*i)D!b_x<tv=CONF00F!$_IUsR!uBC=vBYQl0ssI200dcD"""
if __name__=="__main__":
 import sys;here=Path(__file__).resolve().parent;args=[a for a in sys.argv[1:]if a!="--full"];full="--full" in sys.argv[1:];pkg_dir=Path(args[0])if args else here;sys.path.insert(0,str(pkg_dir));import q15_descent16 as DS;import verify_q15_descent as V;out=verify_q15_exact_deg72_h5(None,V,DS,full_replays=full,hi_replays=(2 if full else 0),root_dir=pkg_dir,mu_prod=DS.P.MU_MIN);print(json.dumps(out,indent=2))
