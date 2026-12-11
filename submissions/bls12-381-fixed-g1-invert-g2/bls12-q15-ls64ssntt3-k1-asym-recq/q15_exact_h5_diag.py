import base64;import json;import lzma;import math;import time;from collections import defaultdict;from pathlib import Path;U_T=-5;P_T=7207;R_T=601;LB_T=10;NA_T=16;NB_T=26;KA_T=6;KB_T=1;T_G_BITS=40;T_F_BITS=88;MU_MESH=32;MU_IA=12;ALPHA_F_PROD=2.74;ALPHA_G_PROD=0.77;B_FB=1<<LB_T;B_NA=1<<NA_T;B_NB=1<<NB_T;B_SQ=B_NA*B_NA;B_NB2=B_NB*B_NB;T_G=1<<T_G_BITS;T_F=1<<T_F_BITS;_MAX_Q2W_BITS=KA_T*NA_T+KB_T*NB_T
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
def _scan_ideal(V,DS,side_int,q0,s0,t0,miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=None):
 mul_z,isp=V._mul_z,V._is_prime;_fnq=_fast_norm_q15;_sqr=_sqr_z;_gcd=math.gcd;_l2=math.log2;_ceil=math.ceil;_sfb=_strip_fb;norm_q15=lambda v:_fnq(v,mul_z);R_mat=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];Ra=[r[:8]for r in R_mat]+[[-x for x in r[:8]]for r in R_mat];Rb=[r[8:]for r in R_mat]+[[-x for x in r[8:]]for r in R_mat];seen_all=set();seen_raw=set();m_raw=m_2core=surv=0;mu_raw=mu_2c=0.0;first_rel=None;get_mf,get_mg=miss_fns if(miss_fns is not None and not first_only)else(None,None);ss_tau=DS.ss_lower2_tau if get_mf is not None else None;ssf_c={};ssg_c={};_lb_f=float(LB_T);_nb_f=float(NB_T);_tf_f=float(T_F_BITS);_tg_f=float(T_G_BITS);cands=[]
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
 mul15,isp=V._mul_z,V._is_prime;_fnq=_fast_norm_q15;_sqr=_sqr_z;W1=V._YPOW[5];W2=V._YPOW[10];mini=json.loads(lzma.decompress(base64.b85decode("".join((Path(root_dir)/"q15_mini_adaptive.b85").read_text().split()))).decode());fb=mini["fb"];B_FB_M=int(fb["b_fb"]);NS_MAX=int(fb["ns_max"]);ret_f_sp={(int(p),int(oi),int(rt))for p,oi,rt in fb["ret_f_split"]};ret_g_sp={(int(p),int(oi),int(rt))for p,oi,rt in fb["ret_g_split"]};ret_f_ns={(int(p),int(k))for p,k in fb["ret_f_ns"]};ret_g_ns={(int(p),int(k))for p,k in fb["ret_g_ns"]};ns_ps=[p for p in range(2,NS_MAX+1)if isp(p)and p%15!=1];sp_ps=[p for p in range(2,B_FB_M+1)if isp(p)and p%15==1];ns_w={p:V._mini_w_roots(p)for p in ns_ps if p%3==1};sp_w={p:V._mini_w_roots(p)for p in sp_ps};sp_ry={(p,oi):V._mini_canon_ry(p,oi)for p in sp_ps for oi in(0,1)};LB_S,NA_S,NB_S,KA_S,KB_S,IA_S=params["lb"],params["nA"],params["nB"],params["kA"],params["kB"],params["iA"];TF_S,TG_S,B_B_S,B_B_P=params["T_f"],params["T_g"],params["B_B"],params["B_B_par"];AF_S,AG_S=params["alpha_f"],params["alpha_g"];T_F_M,T_G_M=1<<TF_S,1<<TG_S;P_FB_M=_prod([p for p in _primes(B_FB_M)]);P_A_M=_prod([p for p in _primes(1<<NA_S)if p>B_FB_M]);P_A_P=_prod([p for p in _primes(1<<18)if p>B_FB_M])
 def sfb(n):
  g=math.gcd(n,P_FB_M)
  while g>1:n//=g;g=math.gcd(n,g)
  return n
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
 def scan_m(side_i,q0,s0,t0,bb_lim,pa_prod,tf_lim,tg_lim,first_only=False,do_mu=False):
  R_mat=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];Ra=[r[:8]for r in R_mat]+[[-x for x in r[:8]]for r in R_mat];Rb=[r[8:]for r in R_mat]+[[-x for x in r[8:]]for r in R_mat];seen=set();surv=[];mu_r=mu_2=0.0;ssf={};ssg={};mfc={};mgc={}
  for sp in _B16_3:
   lsp=len(sp)
   if lsp==1:i0=sp[0][0];aa,bb=Ra[i0],Rb[i0]
   elif lsp==2:
    i0,i1=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16);a0,a1,b0,b1=Ra[i0],Ra[i1],Rb[i0],Rb[i1];aa=(a0[0]+a1[0],a0[1]+a1[1],a0[2]+a1[2],a0[3]+a1[3],a0[4]+a1[4],a0[5]+a1[5],a0[6]+a1[6],a0[7]+a1[7]);bb=(b0[0]+b1[0],b0[1]+b1[1],b0[2]+b1[2],b0[3]+b1[3],b0[4]+b1[4],b0[5]+b1[5],b0[6]+b1[6],b0[7]+b1[7])
   else:
    i0,i1,i2=sp[0][0],sp[1][0]+(0 if sp[1][1]==1 else 16),sp[2][0]+(0 if sp[2][1]==1 else 16);a0,a1,a2,b0,b1,b2=Ra[i0],Ra[i1],Ra[i2],Rb[i0],Rb[i1],Rb[i2];aa=(a0[0]+a1[0]+a2[0],a0[1]+a1[1]+a2[1],a0[2]+a1[2]+a2[2],a0[3]+a1[3]+a2[3],a0[4]+a1[4]+a2[4],a0[5]+a1[5]+a2[5],a0[6]+a1[6]+a2[6],a0[7]+a1[7]+a2[7]);bb=(b0[0]+b1[0]+b2[0],b0[1]+b1[1]+b2[1],b0[2]+b1[2]+b2[2],b0[3]+b1[3]+b2[3],b0[4]+b1[4]+b2[4],b0[5]+b1[5]+b2[5],b0[6]+b1[6]+b2[6],b0[7]+b1[7]+b2[7])
   if not(aa[0]or aa[1]or aa[2]or aa[3]or aa[4]or aa[5]or aa[6]or aa[7])or not(bb[0]or bb[1]or bb[2]or bb[3]or bb[4]or bb[5]or bb[6]or bb[7]):continue
   a2=_sqr(aa);a3=mul15(a2,aa);b2=_sqr(bb);b3=mul15(b2,bb);x0,x1,x2,x3,x4,x5,x6,x7=b3;cg0,cg1,ngr=_norm_zw_mini((a3[0]+x0-x3-x4-x5,a3[1]+x1+x3-x6,a3[2]+x2+x4-x7,a3[3]-x4,a3[4]+x3+x4,a3[5]+x0-x3,a3[6]+x1-x4,a3[7]+x2+x3+x4),mul15)
   if side_i==0:
    if ngr%q0!=0:continue
    ng=ngr//q0
   else:ng=ngr
   if ng<=0:continue
   ng_r=sfb(ng)
   if(first_only or not do_mu)and ng_r>tg_lim:continue
   if first_only:
    if ng_r==1:ok_g,lpg=True,[]
    elif ng_r<=bb_lim and isp(ng_r):ok_g,lpg=True,[ng_r]
    else:ok_g,lpg=chk_2w(ng_r,math.gcd(ng_r,pa_prod),bb_lim)
    if not ok_g:continue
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
    if pfs is None:pfs=DS.ss_lower2_tau(bf,float(LB_S),float(NB_S),IA_S,KA_S,KB_S,32,AF_S,float(TF_S));ssf[bf]=pfs
    pgs=ssg.get(bg)
    if pgs is None:pgs=DS.ss_lower2_tau(bg,float(LB_S),float(NB_S),IA_S,KA_S,KB_S,32,AG_S,float(TG_S));ssg[bg]=pgs
    pp=pfs*pgs;mu_r+=pp;mfv=mfc.get(bf)
    if mfv is None:mfv=sum(w*DS.kappa(bf/NB_S,t)for w,t in mf_i);mfc[bf]=mfv
    mgv=mgc.get(bg)
    if mgv is None:mgv=sum(w*DS.kappa(bg/NB_S,t)for w,t in mg_i);mgc[bg]=mgv
    mu_2+=pp*max(0.0,1.0-mfv-mgv)
   if ng_r>tg_lim:continue
   nf_r=sfb(nf)
   if nf_r>tf_lim:continue
   if first_only:
    if nf_r==1:ok_f,lpf=True,[]
    elif nf_r<=bb_lim and isp(nf_r):ok_f,lpf=True,[nf_r]
    else:ok_f,lpf=chk_2w(nf_r,math.gcd(nf_r,pa_prod),bb_lim)
    if not ok_f:continue
    if math.gcd(nfr,ngr)!=1 and not _is_oh_coprime(aa,bb,mul15,lambda v:_fnq(v,mul15)):continue
    if not chk_fb(nf//nf_r,cf0,cf1,1,aa,bb)or not chk_fb(ng//ng_r,cg0,cg1,0,aa,bb):continue
    assert all(p<=bb_lim<q0 for p in lpf)and all(p<=bb_lim<q0 for p in lpg);return 1,1,1,0.0,0.0,(aa,bb,nf,ng,lpf,lpg),max(lpf+lpg+[0])
   surv.append((aa,bb,nf,ng,nf_r,ng_r,cf0,cf1,cg0,cg1,nfr,ngr))
  gAs=_batch_gcd_pa([x[5]for x in surv],pa_prod);g_ok=[]
  for it,gA in zip(surv,gAs):
   ok,lpg=chk_2w(it[5],gA,bb_lim)
   if ok and all(p<q0 for p in lpg):g_ok.append((it,lpg))
  fAs=_batch_gcd_pa([it[0][4]for it in g_ok],pa_prod);mr=m2=0;fr=None;mlp=0
  for(it,lpg),fA in zip(g_ok,fAs):
   ok,lpf=chk_2w(it[4],fA,bb_lim)
   if not ok or any(p>=q0 for p in lpf):continue
   aa,bb,nf,ng,nf_r,ng_r,cf0,cf1,cg0,cg1,nfr,ngr=it
   if not do_mu and math.gcd(nfr,ngr)!=1 and not _is_oh_coprime(aa,bb,mul15,lambda v:_fnq(v,mul15)):continue
   mr+=1
   if not chk_fb(nf//nf_r,cf0,cf1,1,aa,bb)or not chk_fb(ng//ng_r,cg0,cg1,0,aa,bb):continue
   m2+=1
   if lpf or lpg:mlp=max(mlp,max(lpf+lpg))
   if fr is None:fr=(aa,bb,nf,ng,lpf,lpg)
  return mr,m2,len(surv),mu_r,mu_2,fr,mlp
 out=[]
 for ch in chains:
  ps,pq,ps0,pt0=ch["par"];q1s,q1q,q1s0,q1t0,e1r,e12,es1,em1r,em12=ch["q1"];q2s,q2q,q2s0,q2t0,e2r,e22,e2lp=ch["q2"];assert B_FB_M<q2q<q1q<pq;_verify_mini_ideal(ps,pq,ps0,pt0,isp);_verify_mini_ideal(q1s,q1q,q1s0,q1t0,isp);_verify_mini_ideal(q2s,q2q,q2s0,q2t0,isp);_,_,_,_,_,fr0,_=scan_m(ps,pq,ps0,pt0,B_B_P,P_A_P,1<<72,1<<56,first_only=True);assert fr0 is not None;aa0,bb0,nf0,ng0,lpf0,lpg0=fr0;assert all(p<pq for p in lpf0+lpg0)and q1q in(lpf0 if q1s==1 else lpg0);v1=nf0 if q1s==1 else ng0;assert v1%q1q==0 and(v1//q1q)%q1q!=0 and find_ch(q1s,q1q,aa0,bb0)==(q1s,q1q,q1s0,q1t0);r1r,r12,rs1,rm1r,rm12,fr1,_=scan_m(q1s,q1q,q1s0,q1t0,B_B_S,P_A_M,T_F_M,T_G_M,first_only=False,do_mu=True);assert(r1r,r12,rs1)==(e1r,e12,es1)and abs(rm1r-em1r)<=2e-4 and abs(rm12-em12)<=2e-4 and fr1 is not None;aa1,bb1,nf1,ng1,lpf1,lpg1=fr1;assert all(p<=B_B_S<q1q for p in lpf1+lpg1)and q2q in(lpf1 if q2s==1 else lpg1);v2=nf1 if q2s==1 else ng1;assert v2%q2q==0 and(v2//q2q)%q2q!=0 and find_ch(q2s,q2q,aa1,bb1)==(q2s,q2q,q2s0,q2t0);r2r,r22,_,_,_,_,mlp2=scan_m(q2s,q2q,q2s0,q2t0,q2q-1,P_A_M,T_F_M,T_G_M,first_only=False,do_mu=False);assert(r2r,r22,mlp2)==(e2r,e22,e2lp)and r22>0 and mlp2<q2q;out.append(dict(arm=ch["arm"],chain_q=[pq,q1q,q2q],q1_raw=r1r,q1_2c=r12,q1_surv=rs1,q1_mu_2c=round(rm12,4),q2_2c=r22,q2_max_lp=mlp2,strictly_decreasing_all_hops=True,bit_exact=True))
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
 n_replayed=0
 if full_replays:
  for cside,cq,cs,ct,er,e2,esv,emr,em2 in data["live_ctrl"]:
   mr,m2,sv,mur,mu2,fr=_scan_ideal(V_mod,DS_mod,cside,cq,cs,ct,miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=miss_fns);assert(mr,m2,sv)==(er,e2,esv)and abs(mur-emr)<=2e-4 and abs(mu2-em2)<=2e-4;assert 0<m2<=mr<=sv and fr is not None and _strip_fb(fr[3])<=T_G and _strip_fb(fr[2])<=T_F;n_replayed+=1
 d2_chain_summary=[];chains_to_run=data["live_d2"]if full_replays else data["live_d2"][:1]
 for rec in chains_to_run:
  par,c1s,c1q,c1s0,c1t0,m1r,m12,sv1,mu1r,mu12,c2s,c2q,c2s0,c2t0,m2r,m22,sv2,mu2r,mu22=rec;ps,pq,ps0,pt0=par;assert B_FB<c2q<c1q<pq;_verify_ideal(ps,pq,ps0,pt0,isp);_,_,_,_,_,fr0=_scan_ideal(V_mod,DS_mod,ps,pq,ps0,pt0,miss_f_by_p,miss_g_by_p,first_only=True);assert fr0 is not None;aa0,bb0,nf0_r,ng0_r,lpf0,lpg0=fr0;assert _strip_fb(ng0_r)<=T_G and _strip_fb(nf0_r)<=T_F and not _hits_missing_fb(aa0,bb0,nf0_r,ng0_r,miss_f_by_p,miss_g_by_p);n1_val=nf0_r if c1s==1 else ng0_r;assert c1q in(lpf0 if c1s==1 else lpg0)and n1_val%c1q==0 and(n1_val//c1q)%c1q!=0;ch1=_find_deg1_child(c1s,c1q,aa0,bb0,isp);assert ch1==(c1s,c1q,c1s0,c1t0);r1r,r12,rsv1,rmu1r,rmu12,fr1=_scan_ideal(V_mod,DS_mod,ch1[0],ch1[1],ch1[2],ch1[3],miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=miss_fns);assert(r1r,r12,rsv1)==(m1r,m12,sv1)and abs(rmu1r-mu1r)<=2e-4 and abs(rmu12-mu12)<=2e-4;assert 0<r12<=r1r<=rsv1 and fr1 is not None;n_replayed+=1
  aa1,bb1,nf1_r,ng1_r,lpf1,lpg1=fr1;assert _strip_fb(ng1_r)<=T_G and _strip_fb(nf1_r)<=T_F and not _hits_missing_fb(aa1,bb1,nf1_r,ng1_r,miss_f_by_p,miss_g_by_p);n2_val=nf1_r if c2s==1 else ng1_r;assert c2q in(lpf1 if c2s==1 else lpg1)and n2_val%c2q==0 and(n2_val//c2q)%c2q!=0;ch2=_find_deg1_child(c2s,c2q,aa1,bb1,isp);assert ch2==(c2s,c2q,c2s0,c2t0);r2r,r22,rsv2,rmu2r,rmu22,fr2=_scan_ideal(V_mod,DS_mod,ch2[0],ch2[1],ch2[2],ch2[3],miss_f_by_p,miss_g_by_p,first_only=False,miss_fns=miss_fns);assert(r2r,r22,rsv2)==(m2r,m22,sv2)and abs(rmu2r-mu2r)<=2e-4 and abs(rmu22-mu22)<=2e-4;assert 0<r22<=r2r<=rsv2 and fr2 is not None and _strip_fb(fr2[3])<=T_G and _strip_fb(fr2[2])<=T_F;n_replayed+=1;d2_chain_summary.append((pq,c1q,c2q,r12,r22))
 assert n_replayed==(6 if full_replays else 2);arms={"f_ctrl":[r for r in recs if r[0]==1 and r[4]==0],"f_d1":[r for r in recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in recs if r[0]==0 and r[4]==0],"g_d1":[r for r in recs if r[0]==0 and r[4]==1],}
 for nm,rs in arms.items():assert len(rs)==25
 def _stats(rows,idx,mu_idx):
  xs=[r[idx]for r in rows];mus=[r[mu_idx]for r in rows];lqs=[math.log2(r[1])for r in rows];n=len(xs);mn=sum(xs)/n;mu_mn=sum(mus)/n;vr=sum((x-mn)**2 for x in xs)/(n-1);res_vr=sum((x-(mn/mu_mn)*m)**2 for x,m in zip(xs,mus))/(n-1);mlq=sum(lqs)/n;slope=sum((a-mlq)*(b-mn)for a,b in zip(lqs,xs))/max(1e-12,sum((a-mlq)**2 for a in lqs));q_vr=sum((b-(mn+slope*(a-mlq)))**2 for a,b in zip(lqs,xs))/(n-2);pois_p0=sum(math.exp(-m)for m in mus);return dict(n=n,min=min(xs),max=max(xs),mean=round(mn,2),mu_pred_mean=round(mu_mn,2),obs_over_mu_pred=round(mn/mu_mn,4),pois_p0_sum=round(pois_p0,3),fano=round(vr/mn,3),fano_mu_adj=round(res_vr/mn,3),fano_qadj=round(q_vr/mn,3),n_zero=sum(1 for x in xs if x==0),)
 raw_s={k:_stats(v,5,8)for k,v in arms.items()};c2_s={k:_stats(v,6,9)for k,v in arms.items()};n_zero_raw=sum(s["n_zero"]for s in raw_s.values());n_zero_2c=sum(s["n_zero"]for s in c2_s.values());pois_p0_raw=sum(math.exp(-r[8])for r in recs);pois_p0_2c=sum(math.exp(-r[9])for r in recs);pooled_cal_raw=sum(r[5]for r in recs)/sum(r[8]for r in recs);pooled_cal_2c=sum(r[6]for r in recs)/sum(r[9]for r in recs);assert all(s["obs_over_mu_pred"]>=0.90 and s["fano_mu_adj"]<=1.60 for s in raw_s.values());assert all(s["obs_over_mu_pred"]>=0.90 and s["fano_mu_adj"]<=1.60 for s in c2_s.values());assert pooled_cal_raw>=1.00 and pooled_cal_2c>=1.00;assert n_zero_raw<=12 and n_zero_2c<=18;f_raw_tot=sum(r[5]for r in arms["f_ctrl"]+arms["f_d1"]);g_raw_tot=sum(r[5]for r in arms["g_ctrl"]+arms["g_d1"]);f_2c_tot=sum(r[6]for r in arms["f_ctrl"]+arms["f_d1"]);g_2c_tot=sum(r[6]for r in arms["g_ctrl"]+arms["g_d1"]);surv_ctrl=sum(r[7]for r in recs if r[4]==0)/50.0;surv_d1=sum(r[7]for r in recs if r[4]==1)/50.0;surv_ratio=surv_d1/surv_ctrl
 assert surv_ratio<=1.08;sd_data=_all_h5["f"];sd_p=sd_data["params"];assert sd_p["ball_pts"]==2496 and sd_p["lb"]==14 and sd_p["nA"]==17 and sd_p["nB"]==22 and sd_p["kB"]==1;assert sd_p["B_B"]<sd_p["q_lo"]<sd_p["q_hi"]==sd_p["B_B_par"]<(1<<23);sd_recs=[];sd_orbs=set()
 for row in sd_data["compact_recs"].split(";"):
  ps=row.split();assert len(ps)==14;r=[int(ps[0]),int(ps[1]),int(ps[2]),int(ps[3]),int(ps[4]),int(ps[5]),int(ps[6]),int(ps[7]),float(ps[8]),float(ps[9]),int(ps[10]),int(ps[11]),int(ps[12]),int(ps[13])];assert sd_p["B_B"]<sd_p["q_lo"]<=r[1]<=sd_p["q_hi"]and r[4]in(0,1)and 0<=r[6]<=r[5]<=r[7]and r[8]>=r[9]>0.0
  if r[4]==1:assert r[11]>(1<<23)>sd_p["B_B_par"]>=r[1]and r[12]in(24,25,26)and r[13]>=0
  _verify_mini_ideal(r[0],r[1],r[2],r[3],isp);sd_orbs.add(_mini_canon_orb(r[0],r[1],r[2],r[3]));sd_recs.append(r)
 assert len(sd_recs)==100 and len(sd_orbs)==100;sd_arms={"f_ctrl":[r for r in sd_recs if r[0]==1 and r[4]==0],"f_d1":[r for r in sd_recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in sd_recs if r[0]==0 and r[4]==0],"g_d1":[r for r in sd_recs if r[0]==0 and r[4]==1],};assert all(len(v)==25 for v in sd_arms.values());sd_2c={k:_stats(v,6,9)for k,v in sd_arms.items()};sd_n_zero=sum(s["n_zero"]for s in sd_2c.values());sd_pois_p0=sum(math.exp(-r[9])for r in sd_recs);sd_cal_raw=sum(r[5]for r in sd_recs)/sum(r[8]for r in sd_recs);sd_cal_2c=sum(r[6]for r in sd_recs)/sum(r[9]for r in sd_recs);sd_surv_ratio=sum(r[7]for r in sd_recs if r[4]==1)/sum(r[7]for r in sd_recs if r[4]==0);max_fano_raw=max(s["fano"]for s in sd_2c.values());max_fano_mu=max(s["fano_mu_adj"]for s in sd_2c.values());max_fano_q=max(s["fano_qadj"]for s in sd_2c.values());assert sd_n_zero==0 and sd_cal_2c>=0.94 and sd_surv_ratio<=1.02 and max_fano_raw<=2.00 and max_fano_mu<=2.00;strata={};worst_stratum_z=0.0
 for sl,ca,da in(("f",sd_arms["f_ctrl"],sd_arms["f_d1"]),("g",sd_arms["g_ctrl"],sd_arms["g_d1"])):
  cmn=round(sum(r[6]for r in ca)/25.0,2);pb_d={}
  for pb in(24,25,26):
   sub=[r[6]for r in da if r[12]==pb];zr=sum(1 for x in sub if x==0)/len(sub);worst_stratum_z=max(worst_stratum_z,zr);pb_d[str(pb)]=dict(n=len(sub),mean=round(sum(sub)/len(sub),2),ctrl_mean=cmn,min=min(sub),n_zero=sum(1 for x in sub if x==0))
  fbs=sorted(r[13]for r in da);med_fb=fbs[len(fbs)//2];lo_f=[r[6]for r in da if r[13]<=med_fb];hi_f=[r[6]for r in da if r[13]>med_fb]
  for sub in(lo_f,hi_f):worst_stratum_z=max(worst_stratum_z,sum(1 for x in sub if x==0)/len(sub))
  strata[sl]=dict(parent_bits=pb_d,fb_overlap=dict(med=med_fb,le_med=dict(n=len(lo_f),mean=round(sum(lo_f)/len(lo_f),2),min=min(lo_f),n_zero=sum(1 for x in lo_f if x==0)),gt_med=dict(n=len(hi_f),mean=round(sum(hi_f)/len(hi_f),2),min=min(hi_f),n_zero=sum(1 for x in hi_f if x==0))))
 assert worst_stratum_z==0.0;assert mu_prod is not None and float(mu_prod)>=1200.0;mu_prod=float(mu_prod);rdir_use=Path(root_dir)if root_dir is not None else Path(__file__).resolve().parent;sd_live=_replay_strict_d2_chains(V_mod,DS_mod,rdir_use,sd_data["live_d2"][:int(hi_replays)],sd_p)if int(hi_replays)>0 else[];deg72_w=_verify_deg72_strict_witness(V_mod,miss_f_by_p,miss_g_by_p,sd_data["deg72_strict_witness"])
 return dict(protocol="fixed_2window_ea_gated_kB1_deg72_24",strict_dec_q15_100=dict(tower="Q(zeta_15)_deg32_24_real_2core_fb_B14",strictly_decreasing=True,ball_pts=2496,n_orbits=100,q_band=[sd_p["q_lo"],sd_p["q_hi"]],B_B_lt_q=sd_p["B_B"],B_B_parent_lt_qp=sd_p["B_B_par"],surv_d1_over_ctrl=round(sd_surv_ratio,4),n_zero_2core=sd_n_zero,worst_stratum_zero_rate=worst_stratum_z,pois_p0_2core=round(sd_pois_p0,4),p0_h5_floor=0.001,mu_prod_min=round(mu_prod,2),pooled_obs_over_mu_raw=round(sd_cal_raw,4),pooled_obs_over_mu_2core=round(sd_cal_2c,4),max_fano_raw=max_fano_raw,max_fano_mu_adj=max_fano_mu,max_fano_qadj=max_fano_q,arms_2core=sd_2c,strata=strata,live_d2_chains_replayed=len(sd_live),live_d2_chains_verified=sd_live,),deg72_strict_witness=deg72_w,usable_implies_surv=True,full_replays=bool(full_replays),tower=tw,real_2core_fb=fb,disjoint_c12_orbits=len(seen_orbs),live_replays=n_replayed,d2_chains=d2_chain_summary,q_match=dict(
 f_ctrl_q_mean=round(sum(r[1]for r in arms["f_ctrl"])/25.0,1),f_d1_q_mean=round(sum(r[1]for r in arms["f_d1"])/25.0,1),g_ctrl_q_mean=round(sum(r[1]for r in arms["g_ctrl"])/25.0,1),g_d1_q_mean=round(sum(r[1]for r in arms["g_d1"])/25.0,1),),raw=raw_s,post_2core_fb=c2_s,n_zero_raw=n_zero_raw,n_zero_2core=n_zero_2c,pois_p0_raw=round(pois_p0_raw,3),pois_p0_2core=round(pois_p0_2c,3),pooled_obs_over_mu_pred_raw=round(pooled_cal_raw,4),pooled_obs_over_mu_pred_2core=round(pooled_cal_2c,4),fb_retention_f=round(f_2c_tot/f_raw_tot,4),fb_retention_g=round(g_2c_tot/g_raw_tot,4),f_d1_over_ctrl_raw=round(raw_s["f_d1"]["mean"]/raw_s["f_ctrl"]["mean"],4),g_d1_over_ctrl_raw=round(raw_s["g_d1"]["mean"]/raw_s["g_ctrl"]["mean"],4),f_d1_over_ctrl_2core=round(c2_s["f_d1"]["mean"]/c2_s["f_ctrl"]["mean"],4),g_d1_over_ctrl_2core=round(c2_s["g_d1"]["mean"]/c2_s["g_ctrl"]["mean"],4),surv_ctrl_mean=round(surv_ctrl,2),surv_d1_mean=round(surv_d1,2),surv_d1_over_ctrl=round(surv_ratio,4),wall_s=round(time.perf_counter()-t0,4),)
_EMBEDDED_H5_ALL_B85="""{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;56qG+FbxWh=`&$EdM$yVj&j4>T~M5!-(3NMP*SyR{9;Ge_J~kamxPfeUE7S7byd+V3nY4nlPL%8vp<QwLllI_xm|(>D4=UiMHOmkd#0$wSJxd^gruiz1vd6`-w-DfpOq5E<`2b@7yelqj>HO!vGJ4hLXG{-5A?!b!4D;F#4mlRNPAdD@-&QMF6o`0T%@XC!4vAyQu-(K6YS#T%L12cBA>sW4;U<yG3aRcg~Y>@%K)PEZPMt)h|BnclHb?+olS2^d@LvK^#Ts?7rbfb#aZfQ{c_2zjvPxr)!vqrpti2syca5{x@1Z?AsPe?sPL4qqI={p-eK80)DT}*r}MYc~yNgUjo1wentj`@GzY&*FH>NGn8v)t4Cu{GRD}9p&kAK#Y!6qN^)p9`j7zPn5?bbaXbyx;JFR6bfK|iOE}MihUZvN08sHLMStCnhJ1T~=(H;L6!JbbfT~hK94V;(JFj25e(+!!9tFSmW1*z<8|Ja>jpy31mK{MkKh|9#O<()QALa<7t?Z4^Zf1$8get-!vt8Httf$)hf7g^}MByJ{2L<D5_c@A7OtIY@)_FHiK72tND~dxG`eX|F)r(bW#bD?O2zZW*4Utvu$2aJ(2X^1eeqeLCvGX<m|E-aUwiHhYEUCIX)FN-y%PXv-nNh*{e6u?O8hMO*yr&oso&s1!gBa&{Jj9=1N_zw61Gs!vuWfX>>5C1Sbk+;xz;&z~xK>R)4<$t?CCGW~9Odk-i>A`m^GuWN$j20UNR#nI1)XhgL0g~e%&y)aMv=!elkz#sKyX0iO;49QQL~$bF^SPo6RG*p+-p&|^=xf!4Vz$cPA#ynC+v6cCQW^rEsH9(42sa4LdwQHK-&eC*semTHm9IWQAK+f$rqf@T91XnZ2QmEW*=kdo2oj52hY_Ne=$_uNr{nb=oEWiK~+`Iv21}BQT!I}=6fv5E;*IjG%JR&mq1^`=P4A+y#+^NW}Lu8w$sna2`AvNHOzqi6<?xe^csn+P}P4QF^KGfS3Y|JzgY(PXtI#obOiLV1U$MdGmmFEjx0#^q~Hf)c2Bk#r?{-MU(@3u1KY|?zOe=~)fFN}N(jmTqHI4aA!SQ&MaFtqXcK0MbQDZK<bwdj{Kt0UvvjyjKX@F?SmqJF==ZMB*OB$jD>>v$m5!=aeTZiQqb5o25@|$zwe^bzjSz!=_bLAof*_g~+=B4%vc~i!b?SPk7bO|Bw16DPs9W=C^9?vN)T1YNwc(2(=>V{dK{2_MhG`k87y#jV>SJyX((Bd+S-2JO*bw|eoNRd`kgUf~X>}rC<5vC(j0=bFhdwA#<i%JdDc*I4>Apg;P}IShb09gaAYs<XkK<iWk9aQ#9DHuq_cUS~ePkV=<&)s)yL>hu@z;z*eGi56ofW%nC!=}*JJyILUhSBIK6kmYj!|x<T`h{LAtqVmgMskrjm%VcRh!Zyym);lJ+ufv5`cwTXytghp*q_eGJ}<u8Z68Q&tiFU5^!NhjNOKKbG(l-@C=!Pu6Q8_!|5<Ga?1qEoqk<;;+%V;<U!Q7TJOQbM5K3tN{e&zSc)tD7oQ+s(b&IY0mgU(?&Na}D@h;voD{cp&n7pOOezEfa`=I5Wr+een&&?1>Q;4K@B5Md7!iwDLqD;T?CGX|ZMe8iqi0N^knv8vLN2_}c-E0O^#J*Hw<#0v8)GmzgYbkksk)1~dd;{D@98G35L;^c3M($DM>oZW#7^NmWvY3$Sz?8SS9QU`EK#ks3hSo7xZokZT<`!+Q^QB-`T{wu<9Q=sZz>gwGu`IaU!8s?ne-MqCuDVC!J6hNxHQb^<b$YP7J|g$0b1!vIi)MRqMq3h{5^aCs>bj5;MISSYt?T{#<5fRUp6aQQvo=C7}aFkk6mov$0LT-H^(MO?O5an?mrTlDOvbP^UtVlEw)S#lwbdNRAW*^gcfAigR}SzO#xoNW@`Oik`_T{c{<xyeH{K<le;dwWseGX1_u6#VdQ6|@xbNQXh#?7;uC6K>B!cswhW27GS^13EWOg11`CW}hw+FKtk7S{TdZsXJVNtPi3vZL5o*f89h;Y+OvR@ha@-uDW_wU($<T^<AX%`AJ9O*m+We?nH86_*89TXYV{Pl9J}#cl{7`4Z2|u%HqTyaJxBTlj$8VVT6lAMAggG}+!i92H`w0u`2wwBz=l67_aMp1fOItmd@;EcD<$kl7PlJ7#EYq+xXU3G%%myLYRT-<_+9{e56f0+lyLBcOr?5fWKAZbtG#Rvv@3Cr0bIiV{QvyiET0oS)B+)Pz^%tM4W+pvRFB^0fA)kJnGa~$QIM^sbfpW6p1fM5}I&*5{7}5Mue)2Tc@`cX8&9+#Rt|l-}v-`@z1suCR^ugj%0_PbOk_-cm)}l0q2GnY=`>+XhP)Isay`X~WOs-DRWdlo6E8>~j0lGmiOnudC+X26Vs8As7wN{&npsA<Yuld%g+5KucsY1*(_&qXHShU_#|JyujzlJH?q%s*aMzGn1t!_i92=mn+3G-feUL(b>M0~pJR7?^Z=M~x{lN_A{3={h1?m|+D{n$apI}^ReZz7M|pxrOBT~Om5-2!Y!np>!wm@*ez-tyeqQXuBgq>>H(-=djCe_p+=`Vnx6LnR!2=Ply&5t}6iF~O$Y^FqyFg`Z01+LC2E)ks!KQA@@fU;rW)hCV<eWT(5j6*X4B&LP$qX$~z0Xh^b=x)=-oo0UpOSa#udk2qRtOX{1m5`Nh5CeooMyF`NBd9_>koH*Bj0A57(T~&fobdlhPHPd{3kdZeZmwad1`oZq!=ZNqt(Bww;RRP8{9Q;fTrT&uZAupYjZXH<aa*(GT)+O`8C%Vhg2W3any>ybvN>Pf5=TK(k>S76ZW|xvj?FM4z-Lm>YPU$5Ct(}h$WbEV0!0rMtz9}|rOPA)&Zf2pJ;SpU0<}1X<=lH9%Yb`6htq_o1uzTKv)@Q@Ot{t|JAH-CSA~f;6IIbXDorL&n4Qo;Mzz^)ggijSW_r~vQdzzQQ4O*bxPoO_{&{xuI`X{g3VIUM{Vl^{y;GmJlF~GdUnz_0&u7!nS_wc8LX46L53cSz;w;CYb4q<~JLha=rQfvF_e!gOK=f0pV13|0t?I~~gv)B70a(iiLmpW486@>k_EDbv3ljSu6Fy(M1743PCwDnOl4{EL~JiC%T5kvYT(%kx1V>%I=L5$TxL3Kv!)!F#%HtkI1@e!f_C+^0RpTg^Jgo;*^f3^~YrdWO2?r#DY#|VBx*?mHyY$INyT)tc4at3;{yLK23#)tB3AJ=k9u-YO90C+ppgzG$9#kj<OJ*d6Ova;A5Jf42ni#BC3N`g0fdHjzjCgMRQw<wN)NOo@#+T=kU1XkWjn<B#4_SNQPPj8gsPs>awONyp$i5f(jqHVw%U27tqN^bhXL848So&!SOC+`RUiYK%Ar$jqw+U3H_3-Ny-JgA!sMH)SighArX`wU-Q$NuA@vT&HtW=%XfN~BK?bw8Y%19D-ppkHyJM2KLbIT-0R41MX<U?>w8(wMqPRQh19A|CPF{*5<TQqG)_CFN^<bPYU7#2fDB56qt8dpVu#ei6hMOh!Hec`yaM<1#IV%1NduT;ZWCW*r-PZi&0<e`0Tl*06KdlQwTMGQl|KBbO%ckHky8L~nM|PuOaEDPv4NKT^$s***B=UQvK;y8W4an5sCahocEk$=1SeR9djc+g@hwD+i5k(@g|=?;x3>YO>VFy+y8qVn~kC2|@0B6By-y45o5pqrAXiM3!EsRX;avq_SQ3Vms~O-W_nPz0zsVo7~bwiYn3_Xm(I~fDUOBW64iJm3tu!<F_Stw?kA89C=TZi*IRbKh#Ng3MylYQLQ9beWcfO6as2%^|Cl#V4rYuoog)ui9-!6-@koVN_Z)MCVeD6t8|i1gPwp$xS>-=tO-~Nv~-0W3r+%eT+o)i<}tk4ub|c=T7x?sZdNZdEb)lo_$}O&mJ5SIH6oK}1Hr9{+YL2m417tWw{IpdAQ%Pray#^$8d~<L!G_J&_6#JvZrRCm2Gkq}ww*g@Lhr|1;_I;g5;H{W?aOX9yw4iHVq1)yEFTTU>!wHrcTuA~%rGz*?u$CF6R=0<cNt#u%@1V<{$u=yO_nQSHMtL%o8lst$ML?+Q5%hXj}+z)NB(na!96vuHiySzwbP}{c#wMmrgK~{lbA;V9-EIEZ!H$h*bQTMI@dEbl6RGW3Q<@rQ8C+Aq<!x0mto$y4?q@&T7TTX(btaAg59lkO2$s|yy$D3-T}8X`vJ+ox;Eq@yCC9Ks#knG`x=q>U#UlYApyi(WP;I&OLI^UP&Kd@(TXx|Ov3CtrQK@9K9j3+Q}o}p6x|XR%aSG{#V{+6c^9xX=Z~ovq8)ZhI7gsk52WC>bSTftbe2}@bWA!e1I`F*KjGE$V?+DEA&xSEYH(X>e)-A(1eRNdR5FV&_02Y|dbn*I;!}IPVoZn|UBOstwJ)?BSfxh=T!$SEs3?BW7k|rr^4}QFN`B|sz0%8(4iC%w_ydkYRm&VB&+5d$E+5&~yI;sv#jz?g&=8J{GvNtusIEW4W5j!)?NcVMol*MaA4KC~FHgkK#g{mXDo+-{wS6lMVguyQ{ZKgtDZ68w9nDvV*=)C}5m<mEvo`<Os~%@BU%8|;WavDMgpvOhx5dIZ#PEH5?bFNMJMJF2%{4F!B%fO3N}zkT-txnyz-EwBZ%q83`JlwWp0Q8lX%8RAZRzF;ux<;nwni`^;qq@Fr~LnGVZWOrVUj0&I{lal@O&IN>MR;n-muZENeYb5wA}Z!5L=T#g2~tX%$vg0pB+LoD1$uqPp}q^0hlpK7XBXtc`pz<;MLgsQNZ*-3Jy3wr(AiB(WY1mJdT{#UUvRcG<pdyZv%sDU1GtS)|e-;6FiBVw`0F$nqW|A*NV&t=#qqWg4*NTtCBGc8GRO_{DjSj<upr!Q&F{aQqONq+;P*VwM3zNs*8-q0xTvOl;7|$8)eHg+3!(Hyh9cyKK!HE>?73`wGRPwMa?%x`3KqS*A-cl(U2(tRJVOnJ5@O^8yn~^MHXi<q{-s2;=K48wQVyUAM}-jW_I^cXI`c4V;OG~`aN)t_EyL*3j8_&#&IvVr9`~6tu<>Ur|A{Nf8Fj^k04(7Y~KY=mh>V9w{m73r?xgO@#JL`4HF=DDevQuF~46m&1J_1o~UZT0)UyDirBq|Ec=&xf)HVTD>*3cFP);AA;rPV4ZwNm>IBD7m7XI~^1EQtgSn8@;+HmTca@mf1pqkxC(}LYjDpB?{y+&|AtEiV)WyDN|9ONco@+f)HSK4njM=SV2=$<@r5k*kJP~xpm9RzpjPXL9{?>zZlCU?5tMU0wv4qQG5h7Fb`MhO#a#a@WLbSR*U9k>5rI2XH_ovukF`PCO3VBB8U#O-ipSk|ZtvsnCuz>@g&XP-8ykS>joF;|2(5?mhVi$%Of_hlooKmWg>1^^j4e~It@*{7!c1R%X4BrxcW^Gd|IATI_G1-oN=3r_aqen$C@rlMj#2~I_C&2bo19sLA;CWh=-^xcC%H;i)MrIbvncHCH-|s?7ZM`1aPhYXtNjaOp1JMh%+Mon6wgBio{Rz_L6~IN*b^0H*l3^k-8V(Lsr6R#%emO|0U`yNlC&E05KvSnZ%^`hDe@N(!xh>J9@FP{$Kk>LDBvxxg`oS@88Bi4$J_vtYf1pwq=LRIZ>!Bdaa3nS{K-#wX85*|P#l%M{w9ap3+qoRm+s{Ned)>#c&;c4}b(rq)(@hPYe$|3~*F#6P#AM3y&Db6sY-C#QI;%b)txGTs#`dfb)<|x`mNiW#LmyBDLtD}9>rI&QkT41_*`OW<qDfI`epy2g^agc7GGTa~5a*I)0!3$&kTYx`?fY<eifH)eIQv}pm!tGXq_~fp`fpZ?;T!sl_y4bf*}@-G@8bxWd&>vETc|7A*DYKSqW>kk_Tk$e-v>&BW}-OUBkWD_YPR)*|5FKV*_fI~i<`7F_-V5Y^>4PlT&tsi+P&Qqr-4qFW^61tOSh;y;KM~V>^>n^uH76J%9}|ByxT3Nva}SVh$xUA$dkT#@91*KPnf!4ZSB90wf-pKhfbLZu9G{mLn}AGk^x2$!NqyoSn)#@J|6nrUuzC@8?>~|enYRdCPeMUuFr5hzjr=w@IS15JeFqGA@gG_e3}d@79D)2A43BMp7AuO3GIygw8pYiEi<9Mt{*Gq2ZCsniG;;W__)w(H+4c*L^qOBPPx14SB99V%$d>WPlNlW;Z(rUeP|PnuH!Ly=d!;4;{{s69wgO+o#4PkLg<J(s65<WHXuU{Dr+Smh{jsYiC3KswKg)K66A#lBzfJ$=?BysiKj0{dY;31V}_}wx|WuqVZ#_CB`RHOqlA$gd!r_rco$MM&0oHs2~nkUp+rNl*h&(z|M_xP<d%4T*rApk9J&!3brPvqtnc8;^u)CJX;&rrRkIQ@KP9D9(sh+Zhy(lj%*GJ+<anVsPsylxS1rx0zx1=QVZ2JyBNK3QDT{%=xd<2|F^mSTW$or2VgLXDN=r7-sYE>i00H(V=xG1|wM4QfvBYQl0ssI200dcD"""
if __name__=="__main__":
 import sys;here=Path(__file__).resolve().parent;args=[a for a in sys.argv[1:]if a!="--full"];full="--full" in sys.argv[1:];pkg_dir=Path(args[0])if args else here;sys.path.insert(0,str(pkg_dir));import q15_descent16 as DS;import verify_q15_descent as V;out=verify_q15_exact_deg72_h5(None,V,DS,full_replays=full,hi_replays=(2 if full else 0),root_dir=pkg_dir,mu_prod=DS.P.MU_MIN);print(json.dumps(out,indent=2))
