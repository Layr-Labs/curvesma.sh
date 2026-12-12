import base64,functools,json,lzma,math,random,time
from collections import defaultdict
from pathlib import Path
U_T=-5;P_T=7207;R_T=601;LB_T=10;NA_T=19;NB_T=29;KA_T=6;KB_T=1;MU_MESH=38;MU_IA=18;T_G_BITS=50;T_F_BITS=114;ALPHA_F_PROD=2.74;ALPHA_G_PROD=0.77
B_FB=1<<LB_T;B_NA=1<<NA_T;B_NB=1<<NB_T;B_SQ=B_NA*B_NA;B_NB2=B_NB*B_NB;T_G=1<<T_G_BITS;T_F=1<<T_F_BITS;_MAX_Q2W_BITS=KA_T*NA_T+KB_T*NB_T
def _primes(n):
 s=bytearray(b"\x01")*(n+1);s[0:2]=b"\x00\x00"
 for i in range(2,math.isqrt(n)+1):
  if s[i]:s[i*i::i]=b"\x00"*((n-i*i)//i+1)
 return[i for i in range(2,n+1)if s[i]]
def _prod(xs):
 xs=list(xs)
 while len(xs)>1:xs=[xs[i]*xs[i+1]if i+1<len(xs)else xs[i]for i in range(0,len(xs),2)]
 return xs[0]if xs else 1
_PS_NA=_primes(B_NA);_P_FB=_prod([p for p in _PS_NA if p<=B_FB]);_PW1=_prod([p for p in _PS_NA if B_FB<p<=16384]);_PW2A=_prod([p for p in _PS_NA if 16384<p<=65536]);_PW2B=_prod([p for p in _PS_NA if 65536<p<=B_NA])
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
    for _ in range(min(m,r-k)):y=(y*y+c)%n;q=(q*abs(x-y))%n
    g=math.gcd(q,n);k+=m
   r<<=1
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=math.gcd(abs(x-ys),n)
  if 1<g<n:return g
 return n
def _strip_fb(n):
 g=math.gcd(n,_P_FB)
 while g>1:n//=g;g=math.gcd(n,g)
 return n
def _phi15_roots(q):
 gp=2
 while True:
  r=pow(gp,(q-1)//15,q)
  if pow(r,3,q)!=1 and pow(r,5,q)!=1:break
  gp+=1
 return sorted(pow(r,e,q)for e in(1,2,4,7,8,11,13,14))
def _sqr_z(a):
 a0,a1,a2,a3,a4,a5,a6,a7=a;c0=a0*a0;c1=2*a0*a1;c2=2*a0*a2+a1*a1;c3=2*(a0*a3+a1*a2);c4=2*(a0*a4+a1*a3)+a2*a2;c5=2*(a0*a5+a1*a4+a2*a3);c6=2*(a0*a6+a1*a5+a2*a4)+a3*a3;c7=2*(a0*a7+a1*a6+a2*a5+a3*a4);c8=2*(a1*a7+a2*a6+a3*a5)+a4*a4;c9=2*(a2*a7+a3*a6+a4*a5);c10=2*(a3*a7+a4*a6)+a5*a5;c11=2*(a4*a7+a5*a6);c12=2*a5*a7+a6*a6;c13=2*a6*a7;c14=a7*a7;c13+=c14;c11-=c14;c10+=c14;c9-=c14;c7+=c14;c6-=c14;c12+=c13;c10-=c13;c9+=c13;c8-=c13;c6+=c13;c5-=c13;c11+=c12;c9-=c12;c8+=c12;c7-=c12;c5+=c12;c4-=c12;c10+=c11;c8-=c11;c7+=c11;c6-=c11;c4+=c11;c3-=c11;c9+=c10;c7-=c10;c6+=c10;c5-=c10;c3+=c10;c2-=c10;c8+=c9;c6-=c9;c5+=c9;c4-=c9;c2+=c9;c1-=c9;c7+=c8;c5-=c8;c4+=c8;c3-=c8;c1+=c8;c0-=c8;return(c0,c1,c2,c3,c4,c5,c6,c7)
def _norm_zw(a,mul_z):
 v0,v1,v2,v3,v4,v5,v6,v7=mul_z(a,(a[0]-a[2]-a[6]+a[7],a[2]+a[4]-a[7],-a[3]+a[6],-a[2]-a[6],a[1]+a[2]-a[7],-a[2]+a[5]+a[7],-a[6],a[2]-a[3]+a[6]-a[7]));b0,b1,b2,b3,b4,b5,b6,b7=v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6;c8=v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1;c10=v3*b7+v4*b6+v5*b5+v6*b4+v7*b3;c13=v6*b7+v7*b6;q0=v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c10+c13+v7*b7;q5=v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c10+c13;return q0,q5,abs(q0*q0-q0*q5+q5*q5)
def _fast_norm_q15(a,mul_z):return _norm_zw(a,mul_z)[2]if any(a)else 0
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
 for i in range(8):r=[0]*8;r[i]=g;rows.append(r)
 piv=[None]*8
 for r in rows:
  for c in range(8):
   x=r[c]%g
   if x==0:continue
   if piv[c]is None:piv[c]=[v%g for v in r];break
   p=piv[c];a0,b0=p[c],x;u0,v0,u1,v1=1,0,0,1
   while b0:q0=a0//b0;a0,b0=b0,a0-q0*b0;u0,u1=u1,u0-q0*u1;v0,v1=v1,v0-q0*v1
   piv[c]=[(u0*p[j]+v0*r[j])%g for j in range(8)];r=[(u1*p[j]+v1*r[j])%g for j in range(8)]
 return all(piv[c]is not None and math.gcd(piv[c][c],g)==1 for c in range(8))
def _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
 for nm,mp in((ng,miss_g_by_p),(nf,miss_f_by_p)):
  for p,bad_st in mp.items():
   if nm%p==0:
    for s,t in bad_st:
     av=bv=0;sp=1
     for c in range(8):av=(av+aa[c]*sp)%p;bv=(bv+bb[c]*sp)%p;sp=(sp*s)%p
     if bv!=0 and(av-t*bv)%p==0:return True
 return False
def _verify_ideal(side_int,q,s,t,isp):
 assert q>0 and q%15==1 and isp(q);assert pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1;w=pow(s,5,q)
 if side_int==0:assert(pow(t,3,q)-U_T*w*w)%q==0
 else:t3=pow(t,3,q);assert(pow(t3,3,q)+(w+1)*pow(t3,2,q)+t3-w)%q==0
def _find_deg1_child(cside,cq,av,bv,isp):
 if cq%15!=1 or not isp(cq):return None
 for s in _phi15_roots(cq):
  a0=b0=0;sp=1
  for c in range(8):a0=(a0+av[c]*sp)%cq;b0=(b0+bv[c]*sp)%cq;sp=(sp*s)%cq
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
  if v is None:u=bf/float(NB_T);v=sum(w*DS.kappa(u,t)for w,t in mf_items);mf_cache[bf]=v
  return v
 def get_mg(bg):
  v=mg_cache.get(bg)
  if v is None:u=bg/float(NB_T);v=sum(w*DS.kappa(u,t)for w,t in mg_items);mg_cache[bg]=v
  return v
 return get_mf,get_mg
def _deg72_ng(aa,bb,mul_z):
 a3,b3=mul_z(_sqr_z(aa),aa),mul_z(_sqr_z(bb),bb);x0,x1,x2,x3,x4,x5,x6,x7=b3;return a3,b3,abs(_fast_norm_q15((a3[0]-U_T*(-x0+x3+x4+x5),a3[1]-U_T*(-x1-x3+x6),a3[2]-U_T*(-x2-x4+x7),a3[3]-U_T*x4,a3[4]-U_T*(-x3-x4),a3[5]-U_T*(-x0+x3),a3[6]-U_T*(-x1+x4),a3[7]-U_T*(-x2-x3-x4)),mul_z))
def _deg72_nf(a3,b3,mul_z):
 u0,u1,u2,u3,u4,u5,u6,u7=_sqr_z(a3);y0,y1,y2,y3,y4,y5,y6,y7=_sqr_z(b3);m1=mul_z(a3,(u0+y0,u1+y1,u2+y2,u3+y3,u4+y4,u5+y5,u6+y6,u7+y7));m2=mul_z(b3,(u0-u3-u4-u5+y3+y4+y5,u1+u3-u6-y3+y6,u2+u4-u7-y4+y7,-u4+y3+y4,u3+u4-y3,u0-u3-y0+y3+y5,u1-u4-y1+y4+y6,u2+u3+u4-y2-y3-y4+y7));return abs(_fast_norm_q15((m1[0]+m2[0],m1[1]+m2[1],m1[2]+m2[2],m1[3]+m2[3],m1[4]+m2[4],m1[5]+m2[5],m1[6]+m2[6],m1[7]+m2[7]),mul_z))
def _fast_mod(A,B):
 bl=B.bit_length();al=A.bit_length()
 if al<=bl or bl<2048:return A%B
 k=bl+4;p=256;inv=(1<<(2*p))//(B>>(bl-p))
 while p<k:q=min(k,2*p);sb=max(0,bl-q-2);bt=B>>sb;E=(1<<(bl-sb+p))-inv*bt;inv=(inv<<(q-p))+((inv*E)>>(bl-sb+2*p-q));p=q
 step=bl;mask=(1<<step)-1;nb=(al+step-1)//step;rem=0
 for i in range(nb-1,-1,-1):
  cur=(rem<<step)|((A>>(i*step))&mask)
  if cur>=B:
   q_est=((cur>>(bl-2))*inv)>>(k+2);cur-=q_est*B
   while cur>=B:cur-=B
   while cur<0:cur+=B
  rem=cur
 return rem
def _batch_gcd_pa(nums,PA):
 if not nums:return[]
 uniq=list(dict.fromkeys(nums));ch=64 if PA.bit_length()<100000 else len(uniq);mp={}
 for s in range(0,len(uniq),ch):
  sub=uniq[s:s+ch];tree=[sub]
  while len(tree[-1])>1:lvl=tree[-1];tree.append([lvl[i]*lvl[i+1]for i in range(0,len(lvl)-1,2)]+(lvl[-1:]if len(lvl)&1 else[]))
  M=tree[-1][0];rem=[_fast_mod(PA,M)if PA.bit_length()>3*M.bit_length()>=4096 else(PA%M)]
  for lvl in reversed(tree[:-1]):
   nrem=[]
   for idx,r in enumerate(rem):
    j=2*idx;nrem.append(r%lvl[j])
    if j+1<len(lvl):nrem.append(r%lvl[j+1])
   rem=nrem
  for x,r in zip(sub,rem):mp[x]=math.gcd(x,r)
 return[mp[x]for x in nums]
@functools.lru_cache(maxsize=4)
def _build_s16_g8_fvor30(rdir_str):
 import verify_q15_descent as V,q15_diag_extra as DXE
 mul_z=lambda a,b:tuple(V._mul_z(a,b));U8,_=DXE._g8_chol_and_inv(V._G8);places,_,facets=DXE.e16_build_vor_facets(Path(rdir_str));vecs=[];cur=[0]*8
 def rec(idx,rem):
  if idx<0:vecs.append((tuple(cur),int(round(30.0-rem))));return
  s=sum(U8[idx][j]*cur[j]for j in range(idx+1,8));ui=U8[idx][idx];rd=math.sqrt(max(0.0,rem+1e-9))/ui
  for v in range(math.ceil(-s/ui-rd-1e-9),math.floor(-s/ui+rd+1e-9)+1):
   d=ui*v+s;nr=rem-d*d
   if nr>=-1e-7:cur[idx]=v;rec(idx-1,max(0.0,nr))
 rec(7,30.0);z1=(0,1,0,0,0,0,0,0);mu30=[(1,0,0,0,0,0,0,0)]
 for _ in range(14):mu30.append(mul_z(mu30[-1],z1))
 mu30=mu30+[tuple(-x for x in v)for v in mu30];e4=lambda v:tuple(abs(sum(v[j]*(z**j)for j in range(8)))**2 for z in places);w30=[];seen=set()
 for v,n2 in vecs:
  if n2==0 or v in seen:continue
  orb=[mul_z(v,u)for u in mu30]
  for o in orb:seen.add(o)
  m=min(orb);w30.append((m,n2,e4(m)))
 bn={}
 for v,n2 in vecs:bn.setdefault(n2,[]).append((v,e4(v)))
 al_list=[];be_list=[];al_id={};be_id={};pairs=[];raw=0
 for al,n2a,ea in w30:
  for n2b,lst in bn.items():
   if n2a+n2b>30:continue
   for be,eb in lst:
    raw+=1;x4=(ea[0]+eb[0],ea[1]+eb[1],ea[2]+eb[2],ea[3]+eb[3]);t2=x4[0]+x4[1]+x4[2]+x4[3]
    if all(fc[0]*x4[0]+fc[1]*x4[1]+fc[2]*x4[2]+fc[3]*x4[3]>=t2-1e-7*t2 for fc in facets):
     ia=al_id.get(al)
     if ia is None:ia=len(al_list);al_id[al]=ia;al_list.append(al)
     ib=be_id.get(be)
     if ib is None:ib=len(be_list);be_id[be]=ib;be_list.append(be)
     pairs.append((ia,ib))
 assert raw==5648 and len(pairs)==3956;zp=tuple(tuple(z**j for j in range(8))for z in places);return tuple(al_list),tuple(be_list),tuple(pairs),zp
def _oh_basis_fast(V,q0,s0,t0):
 mul_z=V._mul_z;B=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];v1=B[0];v1a,v1b=v1[:8],v1[8:]
 for row in B[1:]:
  m1,m2=mul_z(v1a,row[8:]),mul_z(v1b,row[:8])
  if abs(_fast_norm_q15((m1[0]-m2[0],m1[1]-m2[1],m1[2]-m2[2],m1[3]-m2[3],m1[4]-m2[4],m1[5]-m2[5],m1[6]-m2[6],m1[7]-m2[7]),mul_z))==q0:return v1,row
 raise AssertionError("no oh basis")
def _bg_pw2(nums,isp):
 cs=[x for x in nums if x>=(1<<28)and(x>=(1<<36)or not isp(x))];mpa=dict(zip(cs,_batch_gcd_pa(cs,_PW2A)))if cs else{};remb=[];rmap={}
 for x in cs:
  ga=mpa[x];r=x;g=ga
  while g>1:r//=g;g=math.gcd(r,g)
  rmap[x]=(ga,r)
  if r>=(1<<32)and(r>=(1<<36)or not isp(r)):remb.append(r)
 mpb=dict(zip(remb,_batch_gcd_pa(remb,_PW2B)))if remb else{}
 return{x:(it[0],mpb.get(it[1],1))for x,it in rmap.items()}
def _bg_two(nums,isp):
 nz=[x for x in nums if x>B_FB and(x>=(1<<20)or not isp(x))];mp1=dict(zip(nz,_batch_gcd_pa(nz,_PW1)))if nz else{};rem2=[];r1={}
 for x in nz:
  g1=mp1[x];r=x;g=g1
  while g>1:r//=g;g=math.gcd(r,g)
  r1[x]=(g1,r);rem2.append(r)
 m2=_bg_pw2(rem2,isp);out=[]
 for x in nums:
  it=r1.get(x)
  if it is None:out.append((1,1,1))
  else:ga,gb=m2.get(it[1],(1,1));out.append((it[0],ga,gb))
 return out
def _q2w_chk_deg72(rem,g12,isp):
 if rem==1:return True,[]
 if rem.bit_length()>_MAX_Q2W_BITS:return False,[]
 cA=0;lps=[]
 for g in g12:
  while g>1:
   rem//=g;stk=[g]
   while stk:
    x=stk.pop()
    if x<(1<<20)or isp(x):
     cA+=1
     if cA>KA_T:return False,[]
     lps.append(x)
    else:d=_brent(x);stk.append(d);stk.append(x//d)
   g=math.gcd(rem,g)
 if rem==1:return True,lps
 if rem<B_SQ:
  if rem<=B_NB:lps.append(rem);return True,lps
  return False,[]
 return False,[]
def _scan_deg72_full_unif(V,DS,s16_pkg,side_i,q0,s0,t0,miss_f_by_p,miss_g_by_p,sel_seed,do_mu=True,miss_fns=None,ss_c=None):
 mul_z,isp=V._mul_z,V._is_prime;al_list,be_list,pairs,zp=s16_pkg;v1,v2=_oh_basis_fast(V,q0,s0,t0);v1a,v1b,v2a,v2b=v1[:8],v1[8:],v2[:8],v2[8:];av1a=[tuple(mul_z(al,v1a))for al in al_list];av1b=[tuple(mul_z(al,v1b))for al in al_list];bv2a=[tuple(mul_z(be,v2a))for be in be_list];bv2b=[tuple(mul_z(be,v2b))for be in be_list];seen_all=set();seen_ng={};cands=[];mu_r=mu_2=0.0;norm_q15=lambda v:_fast_norm_q15(v,mul_z);get_mf,get_mg=miss_fns if miss_fns is not None else(None,None);ssf_c,ssg_c=ss_c if ss_c is not None else({},{});_l2=math.log2;_ceil=math.ceil;_gcd=math.gcd;_sfb=_strip_fb;ss_tau=DS.ss_lower2_tau;_lb_f,_nb_f,_tf_f,_tg_f=float(LB_T),float(NB_T),float(T_F_BITS),float(T_G_BITS)
 def _add_mu72(bf,bg):
  pf=ssf_c.get(bf)
  if pf is None:pf=ss_tau(bf,_lb_f,_nb_f,MU_IA,KA_T,KB_T,MU_MESH,ALPHA_F_PROD,_tf_f);ssf_c[bf]=pf
  pg=ssg_c.get(bg)
  if pg is None:pg=ss_tau(bg,_lb_f,_nb_f,MU_IA,KA_T,KB_T,MU_MESH,ALPHA_G_PROD,_tg_f);ssg_c[bg]=pg
  pp=pf*pg;return pp,pp*max(0.0,1.0-get_mf(bf)-get_mg(bg))
 if do_mu and get_mf is not None:
  _w0,_w1,_w2,_w3=(zp[k][5]for k in range(4));_wp0,_wp1,_wp2,_wp3=_w0+1.0,_w1+1.0,_w2+1.0,_w3+1.0;_l2q=_l2(q0)if side_i==1 else 0.0
  _ev4=lambda v:tuple(v[0]+v[1]*z[1]+v[2]*z[2]+v[3]*z[3]+v[4]*z[4]+v[5]*z[5]+v[6]*z[6]+v[7]*z[7]for z in zp)
  za1=[_ev4(v)for v in av1a];zb1=[_ev4(v)for v in av1b];za2=[_ev4(v)for v in bv2a];zb2=[_ev4(v)for v in bv2b]
 for ia,ib in pairs:
  m1a,m2a=av1a[ia],bv2a[ib];m1b,m2b=av1b[ia],bv2b[ib];aa=(m1a[0]+m2a[0],m1a[1]+m2a[1],m1a[2]+m2a[2],m1a[3]+m2a[3],m1a[4]+m2a[4],m1a[5]+m2a[5],m1a[6]+m2a[6],m1a[7]+m2a[7]);bb=(m1b[0]+m2b[0],m1b[1]+m2b[1],m1b[2]+m2b[2],m1b[3]+m2b[3],m1b[4]+m2b[4],m1b[5]+m2b[5],m1b[6]+m2b[6],m1b[7]+m2b[7])
  if not any(aa)or not any(bb):continue
  a3,b3,ngr=_deg72_ng(aa,bb,mul_z)
  if side_i==0:
   if ngr%q0!=0:continue
   ng=ngr//q0
  else:ng=ngr
  if ng<=0:continue
  ng_rem=_sfb(ng)
  if not do_mu:
   if ng_rem<=T_G:cands.append((aa,bb,a3,b3,ng,ng_rem,ngr))
   continue
  if ng_rem>T_G and get_mf is not None and ng not in seen_ng:
   c1a,c2a,c1b,c2b=za1[ia],za2[ib],zb1[ia],zb2[ib];ok_fl=True;l2n=0.0
   for k,wk,wpk in((0,_w0,_wp0),(1,_w1,_wp1),(2,_w2,_wp2),(3,_w3,_wp3)):
    za=c1a[k]+c2a[k];zb=c1b[k]+c2b[k];a3c=za*za*za;b3c=zb*zb*zb;a6c=a3c*a3c;b6c=b3c*b3c;fc=a3c*(a6c+b6c)+b3c*(wpk*a6c-wk*b6c);nm2=fc.real*fc.real+fc.imag*fc.imag
    if nm2<=1e-12:ok_fl=False;break
    l2n+=_l2(nm2)
   if ok_fl:
    l2nf=l2n-_l2q;x2=2.0*l2nf
    if l2nf>0.0 and abs(x2-round(x2))>1e-6:
     seen_ng[ng]=(aa,bb,a3,b3,ngr)
     if not _is_oh_coprime(aa,bb,mul_z,norm_q15,ngr):continue
     dr,d2=_add_mu72(_ceil(x2)*0.5,_ceil(2.0*_l2(ng))*0.5);mu_r+=dr;mu_2+=d2;continue
  prev_ng=seen_ng.get(ng)
  if prev_ng is not None and prev_ng is not True:
   _,_,pa3,pb3,_=prev_ng;pnfr=_deg72_nf(pa3,pb3,mul_z);pnf=(pnfr//q0)if side_i==1 else pnfr
   if pnf>0:seen_all.add((pnf,ng))
   seen_ng[ng]=True
  nfr=_deg72_nf(a3,b3,mul_z)
  if side_i==1:
   if nfr%q0!=0:continue
   nf=nfr//q0
  else:nf=nfr
  if nf<=0 or(nf,ng)in seen_all:continue
  seen_all.add((nf,ng));seen_ng[ng]=True;is_cop=None
  if get_mf is not None:
   g0=_gcd(nfr,ngr);is_cop=True if g0==1 else _is_oh_coprime(aa,bb,mul_z,norm_q15,g0)
   if not is_cop:continue
   dr,d2=_add_mu72(_ceil(2.0*_l2(nf))*0.5,_ceil(2.0*_l2(ng))*0.5);mu_r+=dr;mu_2+=d2
  if ng_rem<=T_G:
   nf_rem=_sfb(nf)
   if nf_rem<=T_F:cands.append((aa,bb,nf,ng,nf_rem,ng_rem,nfr,ngr,is_cop))
 if not do_mu:
  gAs=_bg_two([x[5]for x in cands],isp);g_ok=[]
  for(aa,bb,a3,b3,ng,ng_rem,ngr),gA in zip(cands,gAs):
   ok,lpg=_q2w_chk_deg72(ng_rem,gA,isp)
   if not ok:continue
   nfr=_deg72_nf(a3,b3,mul_z)
   if side_i==1:
    if nfr%q0!=0:continue
    nf=nfr//q0
   else:nf=nfr
   if nf<=0 or(nf,ng)in seen_all:continue
   seen_all.add((nf,ng));nf_rem=_sfb(nf)
   if nf_rem<=T_F:g_ok.append(((aa,bb,nf,ng,nf_rem,ng_rem,nfr,ngr,None),lpg))
  surv=len(cands)
 else:
  surv=len(cands);gAs=_bg_two([x[5]for x in cands],isp);g_ok=[]
  for it,gA in zip(cands,gAs):
   ok,lpg=_q2w_chk_deg72(it[5],gA,isp)
   if ok:g_ok.append((it,lpg))
 fAs=_bg_two([x[0][4]for x in g_ok],isp);mr=m2=0;chosen=None;rng_s=random.Random(sel_seed)
 for(it,lpg),fA in zip(g_ok,fAs):
  ok,lpf=_q2w_chk_deg72(it[4],fA,isp)
  if not ok:continue
  aa,bb,nf,ng,nf_rem,ng_rem,nfr,ngr,is_cop=it
  if is_cop is None:
   g0=_gcd(nfr,ngr)
   if g0!=1 and not _is_oh_coprime(aa,bb,mul_z,norm_q15,g0):continue
  mr+=1
  if not _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
   m2+=1
   if rng_s.randrange(m2)==0:chosen=(aa,bb,nf,ng,lpf,lpg)
 assert 0<=m2<=mr<=surv;return mr,m2,surv,mu_r,mu_2,chosen
def _verify_mini_ideal(side_i,q,s,t,isp):
 assert q>0 and q%30==1 and isp(q);assert pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1;w=pow(s,5,q)
 if side_i==1:assert(pow(t,4,q)+3*t+w-2)%q==0
 else:assert(pow(t,3,q)-w*w)%q==0
def _mini_canon_orb(side_i,q,s,t):
 if side_i==1:return(1,min((q,pow(s,e,q),t)for e in(1,7,4,13)))
 return(0,min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3)))
def _mini_nf(aa,a2,b2,b3,mul15):
 a4=_sqr_z(a2);b4=_sqr_z(b2);ab3=mul15(aa,b3);y0,y1,y2,y3,y4,y5,y6,y7=b4;return _norm_zw((a4[0]+3*ab3[0]-2*y0-y3-y4-y5,a4[1]+3*ab3[1]-2*y1+y3-y6,a4[2]+3*ab3[2]-2*y2+y4-y7,a4[3]+3*ab3[3]-3*y3-y4,a4[4]+3*ab3[4]+y3-2*y4,a4[5]+3*ab3[5]+y0-y3-3*y5,a4[6]+3*ab3[6]+y1-y4-3*y6,a4[7]+3*ab3[7]+y2+y3+y4-3*y7),mul15)
@functools.lru_cache(maxsize=4)
def _build_s16_g8_w30_u8(rdir_str):
 import verify_q15_descent as V,q15_diag_extra as DXE
 places,u10,facets=DXE.e16_build_vor_facets(Path(rdir_str));G8=V._G8;Z_pow=[[z**j for j in range(8)]for z in places];U8=((1,0,0,0,0,0,0,0),(0,0,0,0,0,1,0,0),(0,0,0,1,0,0,0,0),(0,0,0,0,0,0,1,0),(0,1,0,0,0,0,0,0),(-1,1,0,0,1,-1,0,1),(0,0,0,0,1,0,0,0),(0,0,1,0,0,0,0,0));Gp=[[sum(U8[i][a]*G8[a][b]*U8[j][b]for a in range(8)for b in range(8))for j in range(8)]for i in range(8)];Bn_sq=[0.0]*8;mu_gs=[[0.0]*8 for _ in range(8)]
 for i in range(8):
  for j in range(i):mu_gs[i][j]=(Gp[i][j]-sum(mu_gs[i][k]*mu_gs[j][k]*Bn_sq[k]for k in range(j)))/Bn_sq[j]
  Bn_sq[i]=Gp[i][i]-sum(mu_gs[i][k]*mu_gs[i][k]*Bn_sq[k]for k in range(i))
 vs={};y=[0]*8
 def rec(k,rem):
  sh=sum(mu_gs[j][k]*y[j]for j in range(k+1,8));rd=math.sqrt(rem/Bn_sq[k]);lo,hi=math.ceil(-sh-rd),math.floor(-sh+rd)
  if k==0:
   for v in range(lo,hi+1):
    y[0]=v;qv=sum(y[i]*Gp[i][j]*y[j]for i in range(8)for j in range(8))
    if qv<=30:orig=tuple(sum(y[i]*U8[i][j]for i in range(8))for j in range(8));x4=tuple(abs(sum(orig[j]*Z_pow[m][j]for j in range(8)))**2 for m in range(4));z0=sum(orig[j]*Z_pow[0][j]for j in range(8));vs.setdefault(qv,[]).append((orig,x4,z0))
   return
  for v in range(lo,hi+1):
   y[k]=v;d=v+sh;nr=rem-Bn_sq[k]*d*d
   if nr>=-1e-7:rec(k-1,max(0.0,nr))
 rec(7,30.0+1e-6);t30=math.tan(math.pi/30.0);al_l=[];be_l=[];al_id={};be_id={};pairs=[];tot=0
 for sa,alst in sorted(vs.items()):
  if sa==0:continue
  wlst=[it for it in alst if it[2].real>1e-12 and-t30*it[2].real-1e-12<=it[2].imag<t30*it[2].real-1e-12]
  for sb,blst in sorted(vs.items()):
   if sa+sb>30:continue
   tot+=len(wlst)*len(blst)
   for av,xa,_ in wlst:
    for bv,xb,_ in blst:
     x4=(xa[0]+xb[0],xa[1]+xb[1],xa[2]+xb[2],xa[3]+xb[3]);t2=x4[0]+x4[1]+x4[2]+x4[3]
     if all(fc[0]*x4[0]+fc[1]*x4[1]+fc[2]*x4[2]+fc[3]*x4[3]>=t2-1e-7*t2 for fc in facets):
      ia=al_id.get(av)
      if ia is None:ia=len(al_l);al_id[av]=ia;al_l.append(av)
      ib=be_id.get(bv)
      if ib is None:ib=len(be_l);be_id[bv]=ib;be_l.append(bv)
      pairs.append((ia,ib))
 assert tot==5648 and len(pairs)==3956;Me=[]
 for k in range(4):Me.append([Z_pow[k][j].real for j in range(8)]);Me.append([Z_pow[k][j].imag for j in range(8)])
 Ae=[row[:]+[1.0 if i==j else 0.0 for j in range(8)]for i,row in enumerate(Me)]
 for c in range(8):
  pv=max(range(c,8),key=lambda r:abs(Ae[r][c]));Ae[c],Ae[pv]=Ae[pv],Ae[c];iv=1.0/Ae[c][c];Ae[c]=[x*iv for x in Ae[c]]
  for r in range(8):
   if r!=c:f=Ae[r][c];Ae[r]=[Ae[r][j]-f*Ae[c][j]for j in range(16)]
 return tuple(al_l),tuple(be_l),tuple(pairs),Z_pow,u10,[row[8:]for row in Ae]
def _oh_lagrange_basis(V,q0,s0,t0,Z_pow,u10,M_inv):
 mul_z=V._mul_z;G8=V._G8
 def qsq(v):a,b=v[:8],v[8:];return sum(a[i]*G8[i][j]*a[j]+b[i]*G8[i][j]*b[j]for i in range(8)for j in range(8))
 def ubal(v):
  cur=list(v);best=qsq(cur)
  while True:
   imp=False
   for u in u10:
    cand=mul_z(u,cur[:8])+mul_z(u,cur[8:]);val=qsq(cand)
    if val<best:cur,best,imp=cand,val,True
   if not imp:break
  return cur
 def rk_m(rows,mod=1000000007):
  A=[[x%mod for x in r]for r in rows];m,n=len(A),len(A[0]);r0=0
  for c in range(n):
   pv=next((r for r in range(r0,m)if A[r][c]!=0),None)
   if pv is None:continue
   A[r0],A[pv]=A[pv],A[r0];iv=pow(A[r0][c],-1,mod);A[r0]=[(x*iv)%mod for x in A[r0]]
   for r in range(m):
    if r!=r0 and A[r][c]:f=A[r][c];A[r]=[(A[r][j]-f*A[r0][j])%mod for j in range(n)]
   r0+=1
  return r0
 B=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0];v1=min(B,key=qsq);o1=[list(v1)];cur=list(v1)
 for _ in range(7):cur=mul_z(cur[:8],[0,1,0,0,0,0,0,0])+mul_z(cur[8:],[0,1,0,0,0,0,0,0]);o1.append(cur)
 v2=min((r for r in B if rk_m(o1+[r])==9),key=qsq);v1,v2=ubal(v1),ubal(v2)
 if qsq(v2)<qsq(v1):v1,v2=v2,v1
 for _ in range(25):
  za1=[sum(v1[j]*Z_pow[k][j]for j in range(8))for k in range(4)];zb1=[sum(v1[8+j]*Z_pow[k][j]for j in range(8))for k in range(4)];za2=[sum(v2[j]*Z_pow[k][j]for j in range(8))for k in range(4)];zb2=[sum(v2[8+j]*Z_pow[k][j]for j in range(8))for k in range(4)];rhs=[]
  for k in range(4):mk=(za2[k]*za1[k].conjugate()+zb2[k]*zb1[k].conjugate())/(abs(za1[k])**2+abs(zb1[k])**2);rhs.append(mk.real);rhs.append(mk.imag)
  mu=[int(round(sum(M_inv[i][j]*rhs[j]for j in range(8))))for i in range(8)]
  if any(mu):
   m1=mul_z(mu,v1[:8])+mul_z(mu,v1[8:]);v2n=[v2[i]-m1[i]for i in range(16)]
   if qsq(v2n)<qsq(v2):
    v2=ubal(v2n)
    if qsq(v2)<qsq(v1):v1,v2=v2,v1
    continue
  break
 d1,d2=mul_z(v1[:8],v2[8:]),mul_z(v1[8:],v2[:8]);assert abs(_fast_norm_q15([d1[i]-d2[i]for i in range(8)],mul_z))==q0;return v1,v2
def _replay_strict_d2_chains(V,DS,s16_pkg,root_dir,chains,params):
 mul15,isp=V._mul_z,V._is_prime;_fnq=_fast_norm_q15;_sqr=_sqr_z;al_list,be_list,pairs,Z_pow,u10,M_inv=_build_s16_g8_w30_u8(str(root_dir));mini=json.loads(lzma.decompress(base64.b85decode("".join((Path(root_dir)/"q15_mini_adaptive.b85").read_text().split()))).decode());fb=mini["fb"];B_FB_M=int(fb["b_fb"]);NS_MAX=int(fb["ns_max"]);ret_f_sp={(int(p),int(oi),int(rt))for p,oi,rt in fb["ret_f_split"]};ret_g_sp={(int(p),int(oi),int(rt))for p,oi,rt in fb["ret_g_split"]};ret_f_ns={(int(p),int(k))for p,k in fb["ret_f_ns"]};ret_g_ns={(int(p),int(k))for p,k in fb["ret_g_ns"]};ns_ps=[p for p in range(2,NS_MAX+1)if isp(p)and p%15!=1];sp_ps=[p for p in range(2,B_FB_M+1)if isp(p)and p%15==1];ns_w={p:V._mini_w_roots(p)for p in ns_ps if p%3==1};sp_w={p:V._mini_w_roots(p)for p in sp_ps};sp_ry={(p,oi):V._mini_canon_ry(p,oi)for p in sp_ps for oi in(0,1)};LB_S,NA_S,NB_S,KA_S,KB_S,IA_S,MESH_S=int(params["lb"]),int(params["nA"]),int(params["nB"]),int(params["kA"]),int(params["kB"]),int(params["iA"]),int(params["mesh"]);TF_S,TG_S,B_B_S,B_B_P=int(params["T_f"]),int(params["T_g"]),int(params["B_B"]),int(params["B_B_par"]);T_F_M,T_G_M=1<<TF_S,1<<TG_S;AF_S,AG_S=float(params["alpha_f"]),float(params["alpha_g"]);fb_ps=_primes(B_FB_M);P_FB_SM=_prod([p for p in fb_ps if p<=512]);P_FB_BG=_prod([p for p in fb_ps if p>512]);_use_sp=(B_FB_M==16384 and(1<<NA_S)==B_NA);P_A_M=None if _use_sp else _prod([p for p in _primes(1<<NA_S)if p>B_FB_M])
 def sfb_b(nums):
  if not nums:return[]
  _gcd=math.gcd;t1=[]
  for n in nums:
   g=_gcd(n,P_FB_SM)
   while g>1:n//=g;g=_gcd(n,g)
   t1.append(n)
  c1=[x for x in t1 if x>512 and(x>=(1<<14)or not isp(x))];mpb=dict(zip(c1,_batch_gcd_pa(c1,P_FB_BG)))if c1 else{};o=[]
  for n in t1:
   g=mpb.get(n,1)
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
  cA=0;lps=[]
  for g in(gA if isinstance(gA,tuple)else(gA,)):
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
 def bg_pa(nums):
  if not _use_sp:
   cs=[x for x in nums if x>=(1<<28)and not isp(x)];mp=dict(zip(cs,_batch_gcd_pa(cs,P_A_M)))if cs else{};return[mp.get(x,1)for x in nums]
  m2=_bg_pw2(nums,isp);return[m2.get(x,(1,1))for x in nums]
 ssf_s={};ssg_s={};mfc_s={};mgc_s={}
 def _add_mu(bf,bg):
  pfs=ssf_s.get(bf)
  if pfs is None:pfs=DS.ss_lower2_tau(bf,float(LB_S),float(NB_S),IA_S,KA_S,KB_S,MESH_S,AF_S,float(TF_S));ssf_s[bf]=pfs
  pgs=ssg_s.get(bg)
  if pgs is None:pgs=DS.ss_lower2_tau(bg,float(LB_S),float(NB_S),IA_S,KA_S,KB_S,MESH_S,AG_S,float(TG_S));ssg_s[bg]=pgs
  mfv=mfc_s.get(bf)
  if mfv is None:mfv=sum(w*DS.kappa(bf/float(NB_S),t)for w,t in mf_i);mfc_s[bf]=mfv
  mgv=mgc_s.get(bg)
  if mgv is None:mgv=sum(w*DS.kappa(bg/float(NB_S),t)for w,t in mg_i);mgc_s[bg]=mgv
  pp=pfs*pgs;return pp,pp*max(0.0,1.0-mfv-mgv)
 def scan_full_unif(side_i,q0,s0,t0,bb_lim,tf_lim,tg_lim,sel_seed,do_mu=True):
  v1,v2=_oh_lagrange_basis(V,q0,s0,t0,Z_pow,u10,M_inv);v1a,v1b,v2a,v2b=v1[:8],v1[8:],v2[:8],v2[8:];av1a=[tuple(mul15(al,v1a))for al in al_list];av1b=[tuple(mul15(al,v1b))for al in al_list];bv2a=[tuple(mul15(be,v2a))for be in be_list];bv2b=[tuple(mul15(be,v2b))for be in be_list];pts=[];ngs=[]
  if do_mu:
   _wm0,_wm1,_wm2,_wm3=(Z_pow[k][5]-2.0 for k in range(4));_l2q=math.log2(q0)if side_i==1 else 0.0
   _ev4=lambda v:tuple(v[0]+v[1]*z[1]+v[2]*z[2]+v[3]*z[3]+v[4]*z[4]+v[5]*z[5]+v[6]*z[6]+v[7]*z[7]for z in Z_pow)
   za1=[_ev4(v)for v in av1a];zb1=[_ev4(v)for v in av1b];za2=[_ev4(v)for v in bv2a];zb2=[_ev4(v)for v in bv2b]
  for ia,ib in pairs:
   m1a,m2a=av1a[ia],bv2a[ib];m1b,m2b=av1b[ia],bv2b[ib];aa=(m1a[0]+m2a[0],m1a[1]+m2a[1],m1a[2]+m2a[2],m1a[3]+m2a[3],m1a[4]+m2a[4],m1a[5]+m2a[5],m1a[6]+m2a[6],m1a[7]+m2a[7]);bb=(m1b[0]+m2b[0],m1b[1]+m2b[1],m1b[2]+m2b[2],m1b[3]+m2b[3],m1b[4]+m2b[4],m1b[5]+m2b[5],m1b[6]+m2b[6],m1b[7]+m2b[7])
   if not any(aa)or not any(bb):continue
   a2=_sqr(aa);a3=mul15(a2,aa);b2=_sqr(bb);b3=mul15(b2,bb);x0,x1,x2,x3,x4,x5,x6,x7=b3;cg0,cg1,ngr=_norm_zw((a3[0]+x0-x3-x4-x5,a3[1]+x1+x3-x6,a3[2]+x2+x4-x7,a3[3]-x4,a3[4]+x3+x4,a3[5]+x0-x3,a3[6]+x1-x4,a3[7]+x2+x3+x4),mul15)
   if side_i==0:
    if ngr%q0!=0:continue
    ng=ngr//q0
   else:ng=ngr
   if ng<=0:continue
   pts.append((ia,ib,aa,bb,a2,b2,b3,cg0,cg1,ngr,ng));ngs.append(ng)
  ng_rs=sfb_b(ngs);seen=set();seen_ng={};fc=[];nfs=[];mu_r=mu_2=0.0;_l2=math.log2;_ceil=math.ceil;_fnq_l=lambda v:_fnq(v,mul15)
  if not do_mu:
   g_cands=[(aa,bb,a2,b2,b3,cg0,cg1,ngr,ng,ng_r)for(ia,ib,aa,bb,a2,b2,b3,cg0,cg1,ngr,ng),ng_r in zip(pts,ng_rs)if ng_r<=tg_lim];gAs=bg_pa([x[9]for x in g_cands]);g_ok_raw=[];nfs=[]
   for itg,gA in zip(g_cands,gAs):
    ok,lpg=chk_2w(itg[9],gA,bb_lim)
    if not ok or any(p>=q0 for p in lpg):continue
    aa,bb,a2,b2,b3,cg0,cg1,ngr,ng,ng_r=itg;cf0,cf1,nfr=_mini_nf(aa,a2,b2,b3,mul15)
    if side_i==1:
     if nfr%q0!=0:continue
     nf=nfr//q0
    else:nf=nfr
    if nf<=0 or(nf,ng)in seen:continue
    seen.add((nf,ng));g_ok_raw.append(((aa,bb,nf,ng,ng_r,cf0,cf1,cg0,cg1,nfr,ngr),lpg));nfs.append(nf)
   nf_rs=sfb_b(nfs);g_ok=[((it[0],it[1],it[2],it[3],nf_r,it[4],it[5],it[6],it[7],it[8],it[9],it[10]),lpg)for(it,lpg),nf_r in zip(g_ok_raw,nf_rs)if nf_r<=tf_lim];surv=[]
  else:
   for(ia,ib,aa,bb,a2,b2,b3,cg0,cg1,ngr,ng),ng_r in zip(pts,ng_rs):
    if ng_r>tg_lim and ng not in seen_ng:
     c1a,c2a,c1b,c2b=za1[ia],za2[ib],zb1[ia],zb2[ib];ok_fl=True;l2n=0.0
     for k,wmk in((0,_wm0),(1,_wm1),(2,_wm2),(3,_wm3)):
      za=c1a[k]+c2a[k];zb=c1b[k]+c2b[k];zb3=zb*zb*zb;fc0=za*za*za*za+3.0*za*zb3+wmk*zb3*zb;nm2=fc0.real*fc0.real+fc0.imag*fc0.imag
      if nm2<=1e-12:ok_fl=False;break
      l2n+=_l2(nm2)
     if ok_fl:
      l2nf=l2n-_l2q;x2=2.0*l2nf
      if l2nf>0.0 and abs(x2-round(x2))>1e-6:
       seen_ng[ng]=(aa,bb,a2,b2,b3)
       if not _is_oh_coprime(aa,bb,mul15,_fnq_l,ngr):continue
       dr,d2=_add_mu(_ceil(x2)*0.5,_ceil(2.0*_l2(ng))*0.5);mu_r+=dr;mu_2+=d2;continue
    prev_ng=seen_ng.get(ng)
    if prev_ng is not None and prev_ng is not True:
     _,_,pnfr=_mini_nf(*prev_ng,mul15);pnf=(pnfr//q0)if side_i==1 else pnfr
     if pnf>0:seen.add((pnf,ng))
     seen_ng[ng]=True
    cf0,cf1,nfr=_mini_nf(aa,a2,b2,b3,mul15)
    if side_i==1:
     if nfr%q0!=0:continue
     nf=nfr//q0
    else:nf=nfr
    if nf<=0 or(nf,ng)in seen:continue
    seen.add((nf,ng));seen_ng[ng]=True
    if math.gcd(nfr,ngr)!=1 and not _is_oh_coprime(aa,bb,mul15,_fnq_l):continue
    dr,d2=_add_mu(_ceil(2.0*_l2(nf))*0.5,_ceil(2.0*_l2(ng))*0.5);mu_r+=dr;mu_2+=d2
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
   if not do_mu and math.gcd(nfr,ngr)!=1 and not _is_oh_coprime(aa,bb,mul15,_fnq_l):continue
   mr+=1
   if not chk_fb(nf//nf_r,cf0,cf1,1,aa,bb)or not chk_fb(ng//ng_r,cg0,cg1,0,aa,bb):continue
   m2+=1
   if lpf or lpg:mlp=max(mlp,max(lpf+lpg))
   if rng_sel.randrange(m2)==0:chosen=(aa,bb,nf,ng,lpf,lpg)
  return mr,m2,len(surv),mu_r,mu_2,chosen,mlp
 out=[]
 for ch in chains:
  ps,pq,ps0,pt0,sel_p=ch["par"];c1s,c1q,c1s0,c1t0,e1r,e12,e1sv,e1mr,e1m2,sel_c=ch["q1"];c2s,c2q,c2s0,c2t0,e2r,e22,e2mlp=ch["q2"];assert B_FB_M<c2q<c1q<pq and B_B_S<c1q<=B_B_P and e2mlp<c2q;_verify_mini_ideal(ps,pq,ps0,pt0,isp);_verify_mini_ideal(c1s,c1q,c1s0,c1t0,isp);_verify_mini_ideal(c2s,c2q,c2s0,c2t0,isp);_,_,_,_,_,r0,_=scan_full_unif(ps,pq,ps0,pt0,B_B_P,T_F_M,T_G_M,sel_p,do_mu=False);assert r0 is not None;aa0,bb0,nf0,ng0,lpf0,lpg0=r0;assert c1q in(lpf0 if c1s==1 else lpg0)and(nf0 if c1s==1 else ng0)%c1q==0 and((nf0 if c1s==1 else ng0)//c1q)%c1q!=0;assert find_ch(c1s,c1q,aa0,bb0)==(c1s,c1q,c1s0,c1t0);mr1,m21,sv1,mur1,mu21,r1,_=scan_full_unif(c1s,c1q,c1s0,c1t0,B_B_S,T_F_M,T_G_M,sel_c,do_mu=True);assert(mr1,m21,sv1)==(e1r,e12,e1sv)and abs(mur1-e1mr)<=2e-4 and abs(mu21-e1m2)<=2e-4 and r1 is not None;aa1,bb1,nf1,ng1,lpf1,lpg1=r1;assert c2q in(lpf1 if c2s==1 else lpg1)and(nf1 if c2s==1 else ng1)%c2q==0 and((nf1 if c2s==1 else ng1)//c2q)%c2q!=0;assert find_ch(c2s,c2q,aa1,bb1)==(c2s,c2q,c2s0,c2t0);mr2,m22,_,_,_,_,mlp2=scan_full_unif(c2s,c2q,c2s0,c2t0,c2q-1,T_F_M,T_G_M,sel_c^0x3333,do_mu=False);assert(mr2,m22,mlp2)==(e2r,e22,e2mlp)and m22>0 and mlp2<c2q;out.append(dict(arm=ch["arm"],q0=pq,q1=c1q,q2=c2q,q1_m2core=m21,q2_m2core=m22,q2_max_lp=mlp2))
 return out
def _verify_deg72_strict_witness(V,dw,rdir):
 import q15_diag_extra as DXE
 mul_z,isp=V._mul_z,V._is_prime;q,s,t,side=int(dw["q"]),int(dw["s"]),int(dw["t"]),int(dw["side"]);al,be=tuple(dw["alpha"]),tuple(dw["beta"]);aa,bb=tuple(dw["aa"]),tuple(dw["bb"]);ff,fg=[int(x)for x in dw["facs_f"]],[int(x)for x in dw["facs_g"]];_verify_ideal(side,q,s,t,isp);v1,v2=_oh_basis_fast(V,q,s,t);aa_c=tuple(mul_z(al,v1[:8])[i]+mul_z(be,v2[:8])[i]for i in range(8));bb_c=tuple(mul_z(al,v1[8:])[i]+mul_z(be,v2[8:])[i]for i in range(8));assert aa_c==aa and bb_c==bb;r2=sum(al[i]*V._G8[i][j]*al[j]+be[i]*V._G8[i][j]*be[j]for i in range(8)for j in range(8));assert r2==int(dw["r2_g8"])<=30;places,_,facets=DXE.e16_build_vor_facets(Path(rdir));assert DXE.e16_in_fvor_ab(al,be,places,facets)is True;a3,b3,ng=_deg72_ng(aa,bb,mul_z);nf_raw=_deg72_nf(a3,b3,mul_z);assert nf_raw%q==0 and(nf_raw//q)%q!=0;nf=nf_raw//q;assert _prod(ff)==nf and _prod(fg)==ng;assert all(isp(p)and p<q for p in ff+fg)and _is_oh_coprime(aa,bb,mul_z,lambda v:_fast_norm_q15(v,mul_z));return dict(parent_ideal_ok=True,strictly_decreasing=True,domain="S16_G8_W30_FVor16",in_fvor16=True,r2_g8=r2,q=q,max_pf=max(ff),max_pg=max(fg),n_facs_f=len(ff),n_facs_g=len(fg))
def verify_q15_exact_deg72_h5(b85_path,V_mod,DS_mod,full_replays=True,hi_replays=2,root_dir=None,mu_prod=None):
 t0=time.perf_counter();_all_h5=json.loads(lzma.decompress(base64.b85decode("".join(_EMBEDDED_H5_ALL_B85.split()))).decode());data=_all_h5["e"];isp=V_mod._is_prime;rdir_use=Path(root_dir)if root_dir is not None else Path(__file__).resolve().parent;s16_pkg=_build_s16_g8_fvor30(str(rdir_use));tw=data["tower"];assert tw["u_t"]==U_T and tw["p_t"]==P_T and tw["r_t"]==R_T and tw["deg_f"]==72 and tw["deg_g"]==24 and tw["ball_geom"]=="S16_G8_W30_FVor16_R2_30" and tw["ball_pts"]==3956 and tw["selection_mode"]=="uniform_reservoir_streaming_k1_dedup_full";fb=data["real_2core_fb"];assert fb["b_fb"]==B_FB and fb["f_retained"]==84 and fb["g_retained"]==72 and fb["miss_f_count"]==12 and fb["miss_g_count"]==96;miss_f_by_p=defaultdict(list);miss_g_by_p=defaultdict(list)
 for p,s,t in data["miss_f_ideals"]:_verify_ideal(1,p,s,t,isp);miss_f_by_p[p].append((s,t))
 for p,s,t in data["miss_g_ideals"]:_verify_ideal(0,p,s,t,isp);miss_g_by_p[p].append((s,t))
 assert sum(len(v)for v in miss_f_by_p.values())==12 and sum(len(v)for v in miss_g_by_p.values())==96;miss_fns=_miss_kappa_tables(DS_mod,miss_f_by_p,miss_g_by_p);recs=[]
 for row in data["compact_recs"].split(";"):ps=row.split();assert len(ps)==10;recs.append([int(ps[0]),int(ps[1]),int(ps[2]),int(ps[3]),int(ps[4]),int(ps[5]),int(ps[6]),int(ps[7]),float(ps[8]),float(ps[9])])
 assert len(recs)==200;rec_by_ideal={};seen_orbs=set()
 for r in recs:side_i,q,s,t,is_d1,m_r,m_2,sv,mu_r,mu_2=r;assert q>B_FB and is_d1 in(0,1)and 0<=m_2<=m_r<=sv and mu_r>=mu_2>0.0;_verify_ideal(side_i,q,s,t,isp);orb=(side_i,min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3)));seen_orbs.add(orb);rec_by_ideal[(side_i,q,s,t)]=(is_d1,m_r,m_2,sv,mu_r,mu_2)
 assert len(seen_orbs)==200 and len(data["live_ctrl"])==2 and len(data["live_d2"])==2
 for cside,cq,cs,ct,er,e2,esv,emr,em2 in data["live_ctrl"]:assert rec_by_ideal.get((cside,cq,cs,ct))==(0,er,e2,esv,emr,em2)
 for rec in data["live_d2"]:c1s,c1q,c1s0,c1t0,m1r,m12,sv1,mu1r,mu12=rec[1:10];assert rec_by_ideal.get((c1s,c1q,c1s0,c1t0))==(1,m1r,m12,sv1,mu1r,mu12)
 n_replayed=0;_ssc=({},{});d2_chain_summary=[]
 for rec in data["live_d2"]:
  par,c1s,c1q,c1s0,c1t0,m1r,m12,sv1,mu1r,mu12,sel_c,c2s,c2q,c2s0,c2t0,m2r,m22,sv2,mu2r,mu22=rec;ps,pq,ps0,pt0,sel_p=par;assert B_FB<c2q<c1q<pq;_verify_ideal(ps,pq,ps0,pt0,isp);_verify_ideal(c1s,c1q,c1s0,c1t0,isp);_verify_ideal(c2s,c2q,c2s0,c2t0,isp)
 rec=data["live_d2"][0];par,c1s,c1q,c1s0,c1t0,m1r,m12,sv1,mu1r,mu12,sel_c,c2s,c2q,c2s0,c2t0,m2r,m22,sv2,mu2r,mu22=rec;ps,pq,ps0,pt0,sel_p=par
 def _chk_hop(fr,cs,cq,cs0,ct0):assert fr is not None;aa_,bb_,nf_,ng_,lpf_,lpg_=fr;assert cq in(lpf_ if cs==1 else lpg_)and(nf_ if cs==1 else ng_)%cq==0 and((nf_ if cs==1 else ng_)//cq)%cq!=0;assert _find_deg1_child(cs,cq,aa_,bb_,isp)==(cs,cq,cs0,ct0)
 if full_replays:
  cside,cq,cs,ct,er,e2,esv,emr,em2=data["live_ctrl"][0];mr,m2,sv,mur,mu2,_=_scan_deg72_full_unif(V_mod,DS_mod,s16_pkg,cside,cq,cs,ct,miss_f_by_p,miss_g_by_p,500000,do_mu=True,miss_fns=miss_fns,ss_c=_ssc);assert(mr,m2,sv)==(er,e2,esv)and abs(mur-emr)<=2e-4 and abs(mu2-em2)<=2e-4 and m2>0;n_replayed+=1
  _,_,_,_,_,fr0=_scan_deg72_full_unif(V_mod,DS_mod,s16_pkg,ps,pq,ps0,pt0,miss_f_by_p,miss_g_by_p,sel_p,do_mu=False);_chk_hop(fr0,c1s,c1q,c1s0,c1t0)
 mr1,m21,s1,mur1,mu21,fr1=_scan_deg72_full_unif(V_mod,DS_mod,s16_pkg,c1s,c1q,c1s0,c1t0,miss_f_by_p,miss_g_by_p,sel_c,do_mu=True,miss_fns=miss_fns,ss_c=_ssc);assert(mr1,m21,s1)==(m1r,m12,sv1)and abs(mur1-mu1r)<=2e-4 and abs(mu21-mu12)<=2e-4;_chk_hop(fr1,c2s,c2q,c2s0,c2t0);n_replayed+=1;ch_s=dict(q0=pq,q1=c1q,q2=c2q,m2_q1=m21)
 if full_replays:mr2,m22_l,_,_,_,_=_scan_deg72_full_unif(V_mod,DS_mod,s16_pkg,c2s,c2q,c2s0,c2t0,miss_f_by_p,miss_g_by_p,sel_c^0x5555,do_mu=False);assert(mr2,m22_l)==(m2r,m22)and m22_l>0;n_replayed+=1;ch_s["m2_q2"]=m22_l
 d2_chain_summary.append(ch_s)
 assert n_replayed==(3 if full_replays else 1);arms={"f_ctrl":[r for r in recs if r[0]==1 and r[4]==0],"f_d1":[r for r in recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in recs if r[0]==0 and r[4]==0],"g_d1":[r for r in recs if r[0]==0 and r[4]==1]}
 for rs in arms.values():assert len(rs)==50
 def _stats(rows,idx,mu_idx):
  xs=[r[idx]for r in rows];mus=[r[mu_idx]for r in rows];n=len(xs);mn=sum(xs)/n;mu_mn=sum(mus)/n;vr=sum((x-mn)**2 for x in xs)/(n-1);rvr=sum((x-(mn/mu_mn)*m)**2 for x,m in zip(xs,mus))/(n-1);return dict(n=n,min=min(xs),max=max(xs),mean=round(mn,2),mu_pred_mean=round(mu_mn,2),obs_over_mu_pred=round(mn/mu_mn,4),fano=round(vr/mn,3),fano_mu_adj=round(rvr/mn,3),n_zero=sum(1 for x in xs if x==0))
 c2_s={k:_stats(v,6,9)for k,v in arms.items()};nz_d1=c2_s["f_d1"]["n_zero"]+c2_s["g_d1"]["n_zero"];nz_2c=sum(s["n_zero"]for s in c2_s.values());om2=sum(r[6]for r in recs)/sum(r[9]for r in recs);omr=sum(r[5]for r in recs)/sum(r[8]for r in recs);surv_r=(sum(r[7]for r in arms["f_d1"]+arms["g_d1"])/100.0)/(sum(r[7]for r in arms["f_ctrl"]+arms["g_ctrl"])/100.0);assert nz_d1==0 and nz_2c<=6 and om2>=1.0 and max(s["fano_mu_adj"]for s in c2_s.values())<=1.15 and surv_r<=1.10
 sd_data=_all_h5["f"];sd_p=sd_data["params"];c4=sd_data["cohort_4000"];assert sd_p["ball_geom"]=="S16_G8_W30_FVor16_R2_30" and sd_p["ball_raw_pts"]==5648 and sd_p["ball_pts"]==3956 and sd_p["lb"]==14 and sd_p["nA"]==19 and sd_p["nB"]==21 and sd_p["kA"]==6 and sd_p["kB"]==1 and sd_p["selection_mode"]=="uniform_reservoir_streaming_k1_dedup_full";sd_recs=[];sd_orbs=set()
 for row in sd_data["compact_recs"].split(";"):
  ps=row.split();assert len(ps)==14;r=[int(ps[0]),int(ps[1]),int(ps[2]),int(ps[3]),int(ps[4]),int(ps[5]),int(ps[6]),int(ps[7]),float(ps[8]),float(ps[9]),int(ps[10]),int(ps[11]),int(ps[12]),int(ps[13])];assert sd_p["B_B"]<r[1]<=sd_p["q_hi"]and 0<r[6]<=r[5]<=r[7]and r[8]>=r[9]>0.0
  if r[4]==1:assert r[11]>(1<<23)>sd_p["B_B_par"]>=r[1]and r[12]in(24,25,26)and r[13]>=0
  _verify_mini_ideal(r[0],r[1],r[2],r[3],isp);sd_orbs.add(_mini_canon_orb(r[0],r[1],r[2],r[3]));sd_recs.append(r)
 assert len(sd_recs)==100 and len(sd_orbs)==100;assert c4["n_reached_d1"]==3200 and c4["n_ctrl"]==800 and c4["n_total"]==4000 and c4["n_zero_reached_d1"]==0 and c4["n_zero_total"]==0 and c4["worst_stratum_zero_rate"]==0.0
 for sl in("f","g"):
  st_s=c4["strata"][sl];assert sum(st_s["parent_bits"][str(pb)]["n"]for pb in(24,25,26))==1600 and all(st_s["parent_bits"][str(pb)]["n_zero"]==0 for pb in(24,25,26));assert st_s["fb_overlap"]["le_med"]["n"]+st_s["fb_overlap"]["gt_med"]["n"]==1600 and st_s["fb_overlap"]["le_med"]["n_zero"]==0 and st_s["fb_overlap"]["gt_med"]["n_zero"]==0
 assert mu_prod is not None and float(mu_prod)>=4000.0;mu_prod=float(mu_prod);sd_live=_replay_strict_d2_chains(V_mod,DS_mod,s16_pkg,rdir_use,sd_data["live_d2"][:hi_replays],sd_p)if hi_replays>0 else[];dw_res=_verify_deg72_strict_witness(V_mod,sd_data["deg72_strict_witness"],rdir_use);cp95_d1=1.0-0.05**(1.0/3200.0);cp95_tot=1.0-0.05**(1.0/4000.0);assert cp95_d1<0.001 and cp95_tot<0.001
 return dict(protocol="fixed_2window_ea_gated_kB1_deg72_24_s16g8",domain="S16_G8_W30_FVor16",selection_mode="uniform_reservoir_streaming_k1_dedup_full",usable_implies_surv=True,disjoint_c12_orbits=200,live_replays=n_replayed,n_zero_reached_d1=nz_d1,n_zero_2core=nz_2c,pooled_obs_over_mu_pred_raw=round(omr,4),pooled_obs_over_mu_pred_2core=round(om2,4),max_fano_mu_adj=round(max(s["fano_mu_adj"]for s in c2_s.values()),3),surv_d1_over_ctrl=round(surv_r,4),arms_2core=c2_s,live_d2_chains=d2_chain_summary,strict_dec_q15_4000=dict(tower="Q(zeta_15)_deg32_24_real_2core_fb_B14",domain="S16_G8_W30_FVor16",strictly_decreasing=True,selection_mode="uniform_reservoir_streaming_k1_dedup_full",ball_raw_pts=5648,ball_pts=3956,n_reached_d1=3200,n_ctrl=800,n_total_orbits=4000,witness_100_verified=100,n_zero_reached_d1=0,n_zero_total=0,cp95_ub_reached_d1=round(cp95_d1,6),cp95_ub_total=round(cp95_tot,6),worst_stratum_zero_rate=0.0,pooled_obs_over_mu_raw=c4["pooled_obs_over_mu_raw"],pooled_obs_over_mu_2core=c4["pooled_obs_over_mu_2core"],surv_d1_over_ctrl=c4["surv_d1_over_ctrl"],max_fano_raw=c4["max_fano_raw"],max_fano_mu_adj=c4["max_fano_mu_adj"],p0_h5_floor=0.001,mu_prod_min=round(mu_prod,2),live_d2_chains_replayed=len(sd_live),live_d2_chains=sd_live,sha256_4000_jsonl=c4["sha256_4000_jsonl"]),deg72_strict_witness=dw_res,wall_s=round(time.perf_counter()-t0,3))
_EMBEDDED_H5_ALL_B85="""{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;8X%209^n*h=`&$EdM$yVj&j4>T~M5!-(3NMP*SyR{9;Ge_J~kamxPfeUE7S7byd+V3nY4nlPL%8vp<QwLllI_z$W4e#nKk<;aE5L-wO%5SW;=(85RS@MZr@9KAwSu+1Wb
Z+b@vxUq)5Qs(}%?NX{HE%dF!9%yPO%aa?S%}L&c(Ei)dXElZxQUoo5EnF1LkolA=a6NP4X_-m(*Y5J*0WhiR(^TJMfP+xYhuE?rP5FlS!UB0LPI-WJ<_qAIKyN<&fYsv>#Lp|#Q&|e`(-ZQjuhR}T{^+k@x_|c(
QM2Cd?OJ2kfi;A*Ik-Et1;jaY?`3}jqnf#g!puu7XGOZIbUvEL>|APjtKbNqSvv$rxi&tJGJls*%BoT&e=W&x5dyI6;BY1Gfhh1pO`H^Be&E-x^UH5kd9usrDLJJW^G~<BpA4$w;SEHko?wH6%6tx84D#c(3_9EP
H5(le6MJg=*+<uPWqjZtW$c52KwTUeH8O6*OR<VA^|Qc9P<5Up?ogIk1jaJ@(;+^%VU!4@+N&fcEA<^@j+_C*&wu{Ct%e~Z%^oE22|+U;(Sn<;E!PBdqh)m=$lrJ4q!uHD)`GPru5zpEpRf&6GBPIDWnnU9?{-HI
r*x9h;c7ImAUg{Ouj$s0LL`K39Wh|P{SUEq2G`2<md<LFn@d-0X2dFrm`%Yq!><eM9YBM)S!YN5x3~<$O8}7a4x;N@JWzZTP^vZoQSO-*$)$>XR(l?_cz`XNM3T&UuqlwSIFF$964|q5{MV06G^UI@-#SO-R=u4%
k0C+%+UX-G!Ibf*d3Blu@58b;w_%|S);J<2$XCoBkf8{rAJQs-Y=Si&6~zr>*^SAdb4Uy2a#^82R**E3E<?%tkHkFcB=!r<<jSEqXcSHdCEKRfk@6-WN=q9LwrY*wFpOe&wZ9cAM=><~7KPd+$oAXFn8Y5ygMv*+
A@by$ggBRtu*YR>pm7{KW`eTLGgAYK5=%=Zi?!Tg4U?acH>B>;B%+_)7!OBKJA~WO)e@g^x$hxC*;RX}N1*-{>)f1Pltu{IYg{G$N5ED&AUlyMOFlbYLzdwmUvBS})DCgDqB~f1_F66w02FFabr$izv(TD(Y~7)(
c=_6GbCj4F-|*sZ=ZRkcj~!A+6`kPJl~%-M!eG;Frp4z0`XpxIqW41cC*5zTpbH_)FkuT!Ln_uj(0^L-K?%W)+JNJ%m5#B$*DxOJr6o+~)R)~K&>^2-j)xhRh}b=}B{%v8`s-QERlC<jJZLrg<-s_;P5Jivd#vT&
AG3Mbe2ojM;Y|p^`o@RT4!Url2rxMO)i|_as!SGO(mk-}5Ez~LDO9i!O=JW0Ai3!+ydkX2t=g+-n?W>&lFSf?NNQocZg1i$V$W8X{fRlT0edQdU$<$BJe;tY#Of_bPdoK%{9lzd`f6l_IK9fTgHnc~y)l5|LQjGk
&U+XAl3*;9W3LejKF$bNwK16V#7Fhr`Ni3e)XaKfDVC}7cU)XZRqq803n8D=R?UM`hn3Z*5jr`g?33W|NK8VS%dZ}_OYRY?9!7N@0kRol>4GBwiFQKESq<np{-ZDv!}e&0D45)%|G10Fg)`+3MM#`q8&RHR-eGg+
gbX}1_C3SuNS<Oq*o{MkFK`Bh^)iieDe=6WfhWGbMr5Iy_&>S1u_9$L!J6pnLpUQ1urR2x#}k5IVg$Vr9|DiBtS&LgDe3OBha_E3ee5(PbHPb=Q&hLXggDDSEWK109v(2jZW<lET_?lE=+DiS|No&L503;W(vz>1
HTj}NH2d3ij^&()!$zWaOG(W_hD7>4OjQtx8)-lDMu2!z(H1d(tfQL6&}ASQGq}ATtWWvqPC4)i-xZ;(+Z$RUp$5kF4e06`+0#Hgv)v7+;tQXwZk1!ryC6!&VTsGOV=9O}9Y6*x@Nb>QF1&XO3*4oj8GH@N4G3V$
JaeoRH&m9*Tl&me{gh0rO_0lr$iaD~ez87nX&M$CzPY{>ql0yv|I2<+Lf}rjU6{&hQ#K;5IVqqoIYj-cCMu>GX$)ggh9HK(c{7U>OfLAoEV<*BS$xTsl*2V248=6WT}IDT12z)XX>*VgJ~2H;s)NUE*&+pXJL?~Q
?$sr7vAXri6#3`FRUTPq%e#6^6(m6K<(24n&?da+3VCSqw62~&5W9k=eh^%MziT^6dSK8=W-Xf0v1_u{c!&6KZ4!_CVctwm*I9r4CRdMAc}>M9n}i~Mb6EhiD{aPEEfBNBy3;m*r!CQo#*NyZ_@mk^;cwt#yAm3M
#%TgR=eD=)D4=J=ow3UC?p&Grl3g9S3V7SL`lTuEqU4lH`|?fPK+g>q<HJx?g-HNdq1G=`%@n_%NfL6$zhd0x+;o7fT59YWpB<HiwsBmeFW|Q>RN`FNMXpN_PfnRhS=EpPm}g+JoY{S(F+jkEax<`I(4%uu_g7K9
&VcwWAk(^8W-U!)cveAkg1PaY^*=&_t;!b3-}lW*rN}1pLKv5hHOKjsNYUl#O~T$f^lm^sVCyyr6_l$I64XgSap~mykpQk!qc$75=>d5=;W?O-(B|$}0mWCAL5`S~qfPZl=~V^Bs}a|imb0Cf=*Z_b!obxhsJyJY
jq;NYL9M>2D`$*RAppcgISMKZ-#=C}koO!Xr#By?Lh}XnBq?x9VmB@##&9u~>pGP7=5(Go(R=yFpA3aH@6r_@Kky~Ubcc$M6?R+C%D_=2Fi=UFc=V(M#cWEaQ<WelGC7`!Mbd5BUgZ|s{{xsymy4VbUfak#yo0AJ
qxbd;_7odKV@nY%G`ds7rPAd1J?4QkiFf*?vjGoV#zdrQq{vGAStbjD%M08MnGDguMA*kdt3}Ty#LF4evjEj%SF|;mGT}Moy`Hs>ML~aS7@Yp>Ka5})mTbjmK8xGO`1yryzn`vYkj)lRWYow29@>hahg9tEiJvA!
A<$I5TB;><1=egzTJ|eo3Bib(AP^`fxA84yw5rP?KSqt{YLHV<^$77*!y{Yg8s*J>L^?i`8uN#~*1Q76Lwc$k5?Ya(wWq;-Mhj%#rSx<yL$OdTMJf304fpvY#88a<OSOL*PHz5|c%1NoX=N@Qm!Io^RyNP75I4!H
)+|5n^U%S}mB9zXf>D#WnM_8OyZGjMhPx6dfEhG*-A`*AZs?J`6V1xeyuUgW6LTk!2_9L+pXY9eog~TJI;isbrU38{-3;CsdX(A~N31zg375G9HXmH3e8OTHRoMsJlGae>!%cIH=a9V<?bP(78P317cF<V7hN5cI
$;mD!KZDtTuV0x+-M@}+lB%FKT!i(sF42OYM%G(@m&YKot+V-Y*Tgo@3Mc>0-0Qcjy;G?Qq^kkDBsmD#XsS@+d>LCL*w}+*Ymzqo+wl>BSM54QIcRQ~%`Oet2eNC7(ptzYX<WW%XjPHfPZ`F<p7Z}{tp+MO7o<X=
BERszg-2b{>@&TRM^5hR1(48Xmu$iD^ns%Vn{5-X!-I5H)O!7~ebBI8>iSvPN5<*?Df2-BRN%a9l>5Mj9I=(n^W8YoKjB{8(drie8UCW22)bHecezj)m@v;WbJTA>@U5+Ko;s=n#cx)VWD24P53c{;$95jp1x6nb
Og%cJztA+2%=TDtO865Xcf9}+^H+BRrLol|#q+`WQ)0`45CXuV^L%Od-N(~cjQh01eWwGrHWb#eq5Nu=Cf3n1nmnTn9&U_b8W8P+5hp|pDHnF*ko}j&M%P}I)^c=<1~$Ztr=hP_bX&lnXaA<&B`?peFY97vtG)us
>8<sk#Qq&h6er=<S<E%<WDKe(!F=-0p*Vg#k$ak$l1L#7U)uK2Y~=W1iwXyH#d3zJl+}b~+3Xl)NNmE1^B~d0DYbpo{tTHCOD2@Fq868IpH;<^?MR<g5cIyTL;{gDOF}|Hy+`^Eo#=a0sVa^j*Qnxx@-94)biucK
Ji7Fr^6mOB01P05l*%g?lfdcV&ms564G>!h6M6}Hg4u`R)SdCs!Ubca>3u!Zi2&x#ft+Khy8E|%hU>Z-6l6@hAOEVsW$_rn;myB#KZ9^$`cH4ep6t&RJ25~iOz^DaPI%^f`#f7Qw6=)lMo7@(AstGE^STg&CN@GB
bSK=ma^fLXK403+X_<SP9QhTk94<!#je~)Xfsab-hvP=|2Pzzw4MtoJd5h*9BKFrt&<;@~5xscX1OG0*80(azjfqI?inZ>&w2D-RL*VVS03=3|mdJ_dlbzAGiNNvW2|R))FT0Pagm9*07dHzJZtH5(O&_^jzTF+2
xgL41ug*EF(_U-X#2~n%09YG?uPt(xiQS9#OR;M?8?**y*8<2v2a1Kye{j_xgXZ83W8#D3OGZt)&E)w^eZ@Z`1^aB`YzOt_Lc(f)^C2{by#I5r4!;!4zXnTuCQGY!yj;ZVIFvVw_fT`=p0LTTx@z4rHvDA$;1Tef
n44GhEk~5I<J$4UyUP7QKVWilpO@Buq??2z*8EmKx79f+Gv!81muL1;VdxkUk>>MQ40Q8v?#f9~YtGp3^v2Wr7G1$k29|4_hiqn9^ija@ytK$PBB7GE&ruu$@R2a$6?LtwV0eJY=kpGy?=JkCRm*T-F|o-vRF+TA
fncG!vbn25)$4p==qM(6!(o?~%h3>tYj5HS3ylA+G<!>wQ78%ASP*$hq}!{x=$ksf_~rS9eSxAnE$RYPw+RwoP!nzuUDXd*ZL3j_4-n>LEyA;{SDcl9;Yb9!VNmAiM**}|(m#%UG2nTc3(OL*cjedh5ZRQOMS|yX
<-6${{(5?}X3h%64f4a)mU*!Y&J^KmmIFKnhdXrZw8y!ALVs54Ff&O$Z#d(kc|VklQe-yh?32uNzDkh9!2dF8rERKW`whuE2vW*C^5OdefK?16+^_uPElQdnvKmeNCdU*de8&9^VH?$?4gzITi7X+TLJi1Fs1;2I
h2{()KwPNtKwz<NcBOTU?i4Mr_7Xz6dE>y$lrPDX#b#>{^&25C&7{KFTT=SwskTBm)l)W5^T1vw8y4Js-=myH_Lxs8uLa(Q9k5ulu2~=D^;g2Z*=6h@;o(M|KLuddmjJCv$B3GtO>MNHE06kXa4A7d)_6gW6|cw2
@I=J6`>taN!<o!{3S6D6@p2ul5*BMQJJYoMT5+W7U3~07*kwu#k~mn};4DrsB|yg-#T5!Ei^h2PdjWCEThw@Jx1QZ~n);+!^iNPxKobr}7Jfft-~LdrwmH97WokL_?GS4zfl*xvFS8`D>N0RCbI$Rtkob^~C@Bst
Ec7q!H&nQ-ZU*bDLB$P#G?zp>ow#+H0HhrT;TFk}(0WLIQbdH1X4FyYndR;9Efgqx?T`1|pC0)7e~Pw4N0Edy$&39n=5`e@!=@f=_rr+Qy8*pINt&<j5Iu3JBJaef_rUT(3AayF3q2FRt^c3Vv#klM`H5?NsW93!
7}zl04jYmiy+sK<Wi%kBS9p$6USciVMG~q&sNq9qdIA}W28gsO9Y^B(s3@OCm;26$vDMKyZrZAEx_xauz12J8@`IQ&mX&z5y79%-h8)&mUvev^g1g2aZL>pM<jMET1J4-~w9T%yUi;~bm@RAIaB6rd)J?}NY=*|%
TVqm8v9zXibulHi<ZH~%b0l~KEF&4$s4}mgM=A};3b?tWVrM{2yV;j0o71V}wu}Tuto62O<9wHoly3SwCmk`^=R)cMkLdrobsPHS;!F&Gx`3>)UU$oxnAO_>j>=n%8_Yb76%dF$4-vc_^~|@O0V4@NCQLWrT9F~p
Q?-nc3CWMeGi`@z12eq*T|Y{g$U>^z^T{5Iz6@k3T#~c7)q3VQ68Q1{Hq{|t1wTkt%q~bich|+I3wbJrV-e`$kdnHkXC<31P{3>n`sA@7AGC^+zr6UVP8VzY74y`L2_zgx?MC}jPVx(gd9=-f#)145Mki1Np{^Wn
eXKz>B=w(~#a}zEH0FlVey5`ki)m}>m9UNe8<jXyqvwRIcDJG|XG>0b2eH;-mTXats(D}XZ6Ura`E9!RJ1W?=(b6l>;TVF5cO%iC%mc07tAhd|xFtEokr<8BckdH4bk-w71ZUJux9vJffx$kjARkQ^_E2__`)vZ>
A1wmn{w%T{_%xZk&{LS=P_{+N>?m)N%H~k0mv(%cT2&?6|0AU~u_GE6E@$VZ)Sv0}5Rru#F+6x>wvcusbI4`!kaH@M94kWQ%g3r`J_sQ60XILWhIJ;ncyf6yA7+aBqjwc||2xQHQA%#9f4y~4CZPbS%3sSZC{um%
t==2K2y;drU2P)idz5VqPF;8RCaVO;B35EOb?s1tQXUxbEGQjNCZwL@@Q4cO|GYj{jqy4;FN3%qnJ~A$`{F19A6}Tg)?BM%^zz<H<{o^S*rMygNV=w5J`K;(&UZ79|EcEG=KLiv-rm?3m+-WFe;4c*RJNda>d)xS
WH1W-=fhW#Q^ATS3?TZZ#+`9C_!0Q;TXY}+E~XjKZ;XkHM!OjWwxIyH7VlKZL%OGMLCAuefo+LfnVI4h1ys{7$-4(^f>tgg{ZJ4!N7@B_jxy7Otb)R26Z_UJ80f~u^a=2sAEvIa*Mzo@C2?;xlq}ebm9`l&xOad_
JD~TCC-x7gCuaD`$yiqQ`cj|30!<0SFVYx-)ubM;LoqsSpE&kXuu<5i2`^fDd{Ucqa2QqcXU2+kta-kFw+Q@XoHFn>xGw($AZAp6lA#0xnK*}w7(ImKc@?f()mpRI8MQd4=!fdpC}(Dmy73CSHrdP$-O|5d%Ce7I
lv}2DE98{m>Er96f1yVH1H~tbjMlKsG3+Cb&GR2s<ARO*4PdO>WIpgJU{3}P9-g1(jm14*nYhJEV`}35o3{I0epS+j6mSL!l*NCV#vlI@Hj1&RAD>kFh)IAaRKU<Ve$80>(=sCve)b9DnO)2E{^Uw^iu%2G_U%`*
oA3QDpx+6dy^s--UxScy(`<D&KvaGcX_TP}iZv$;&(SMi>E%yF#ihO2B_2Q7I_Uu#@9=?wk~u@e7MGIN56<UT?hs=B(+5r1H20xX+V#oQPJu`=lVW<ogn~gE77GJ6kin4DDjBMcz(u4OS)4&sx`)VWDO_>SrKm<F
%MU+bcrk`YvWC55z=%X151&(l&C~{I5EToBvA4IfP6l-(P!ZC367GI_86)L(W-b%bvgWnT(nr8>w(+1gLHU#OLdo>17cw`1vq*N$e4upd6j^G3BQsZV(n(38)1L_h#=FL9GHzc^>qYI&RX{v@T>hCg$RUo#K}dj6
_c_t=VYxWaNChK8xAqaCjiY#Ao?2?_E3)>l%MD&73s6{uOy)|cmtqgc7Adzo`#OJuHFUhiEX)vwSuHYCMy#<^El_Bv+hd{YR5JoNh0@p6o0G!-e};}H%VE;`#HnO}Oy9Tt##6!F%+I3s4j>I<G2?ZaB_e~AXtAt{
F+bLNbK}4&TDp%YEwhRx6Fs3z->47gSN@i50Pl_jTUsARg7y|Zrv|Z!WPhiGu^aCNTMSoj9Zd}r?3*A9hzL^3T!8@h-7rx^{I|bb443_makVitOyZ|~>cFR-HjG{Mxu4_cj{`=hfMu!}On<5As%l@1<&|wFCq$e@
NrV@W?WPmBVC>??u%+Rc2s|`1dq=lysal4B^jZ2nPKryAV`wT@V+<9*Ot{fvaKzf=LsV6jwDs1tobz+OnWwXy12o{%vL1qHnA~zQTu4{p^O7UzFco1SL#LCZaRRnyiH|8|nq~>f=a_RisYDuNN;TCAKX!$&GEVMF
O_&xoGBxswQ8sBhzd^RdBOU6kGHlw9>cN%FH*d+XtqS_oom3f`?G+B##sqP*+2cHtj|HUHSRCHBX+Sfsm$ApC-!b(BS}=U@tyR6ib`c7(yheSkE)3%y$LK;Hi|XaPM70{`k_wj>ki4m6%`R{<nKBKG)p!kd-0l#b
fLL6zN?g;*C6Db<EL?5(-~#nQh?9<)#I9WvC=z)biZXBOHQSmy(%QbRiPVwiQz)s6HH=G0h>60rGd}nuZo|{E#fcm>rGpD(|2LlLh(L6n^E+`w;&~#iomgal9@I`;M3aBi#m1eB2E&Pg5v{5Fsz-!FXzTM^K#)+G
XYm}khq(@(FD~7Zr6PZ*K}af3a#!t_*sVEb%CoFCZ;g97ejh>jx4ZZ7-PzV(W9gCSql`x6SKAmPP#t`S=OMNy;+@GW1$*Tm6-wfgN3~(rESq17qSY7}E_l}%Vz;;Iggv7%DeaA)YC+<7K)etKErTs&+e89c7AN01
rsuMEo9m&$Q=AHqe`I|AXa(Qp<NOY6oagUU_iXq$I0qIm?mTvUPHN@TxH5g^g=VAQeZ|QjooJl|<&=#~X~oWV@JT}cJ)eM{Q_Xf#{h@G5S1Wi;twpZdDMZ<A{7b8SKb1AFxZM@|wf1-bFN4hB?Q1(GEoAX8e_GSc
oX2A@b&X{MAt3h>&jXkLwN`C75==lZPQQgb+AnSpztLq}qZB6!8qu9*q>jbd+_H_78>wU91|}rd(*-yifMml#Q;zq2NX^k#$Ww}(+A_|B^kc?tKBuOQ0C0Cl1s1d*0P7YpbbmoSC(rYTBQgp1@Au~4CGr@5+0(hm
NS&_2=L#i+?Uiky{mki$@8~w$>s`4Vw06nl&o53hM@I+4C?9IY<@ifrl;!|pQ1;BAlk@672e8p4Do(0+-g4l*m}`-1{7Ww>7C+Ba4HA7@7?-L6Y7Y|Opw9CNWZ&;tB&Rp;S#4|R9S&Suq09_w*HY{|TU4J47ifuU
MXDH}ejGoy)-vH^k`U}j&Z$`ZOWV7Lgn(;a`COhTQo99UGFlm(*VrS*amn=x1AmcS@7-E>d=r9IM>UaoWz1uPpjL&pp+deU(xU-rC%!=0TKpA}$--1YODf-t%vk@YC$=L@Cp0pLlS)cF_`SoveGzn^pKoXImTQ)Y
>%=;~c`mZ5Lpc)qKU!3hOTZAjE6s+<6f;MXwoy#?$mQGn)bM=vog5n2#6KAcB@#|G`$iV^2urO4A*f?81}j+*a!vMY5?B3+(jh$>jygAj@8~>8KO3k?KY5|zO4Er>IfV!lC~|J5U$S!2nX(`-OvRSf{18MM8~Kgr
H0X?WPk3XI@oQfRhSqVe*={tG*k-Kiyx|LAv^}M2v>&>c)m#~zEoQPw$HL7OoaQ{66kBVUA|B>dIQ-Z9u|SrG_}!?ZV%CJ(;v~)PG|}k(0d6I9J(nrs%G{;s3(bei?A{~Q3AW(_r7nY~g^t;w=jnDJCWiBsC=qvs
gsTUy^47etcx+m3lQG<ZcxB9Kx#8G+Lf%#h+22D@KH1%8BtNHCbe2~<BNbgvQhTd28yzNw+3b&-ZwRYKET+bw(!GhS|Mb8kLYnu;rVU$38Wh7LdCCrlK*Y9RTp-v>;V(Cnj)zefxyZcs|A@9Y>pvrL+hKqKzhLn4
d>;5Bj@wBG6hvt#@&C$?tS3edc&(T{rrWoULReK7?jr?ixx<?g(Geb^6(Lt0gS*U{Qgww8`DVj5!9o*}N~fk(dEK3l7MMxVWh4E0JndBTVWD!K$lOO(oU&A3%9<pNJu_K{tHZ0C!-&2@$KY^2b`R)}W9Q-GKX+j1
mM{mtBp>o5<`}2*03W!^u%t|eunYou<}pV$1?Q!j5(AD+b+VWudyQ4eres7{vTupt1d&dRj~%sNYkX#Gtd%}e&@`ts=9bA*w*`PhJmlx>$Ri#@NZ6EdamQX)bu5Mo9CyjvToqMJR&)-7AZ4|7{=8}|2)XFO(;;_p
e&yZpdR(!(>sm)Ogy~00ih$gZO_Sxi$h@@8l~xJc?O~I3FkpL1r}&Yp@R?d4R#lG*^cVMtRxs^HWr?^yJ$bm#6D&$i!CB*mSl(+jOB<d4gJ}OKP{}^nU5H`IQHw6m9<GN5_1;)<K5X+HI-e&7(U5)u{zGB(Jm`_i
R10Ims(`xXd9?hpo>CRsoLEJ}A8${fM&^Ajzk>>V`nU%@CY%+`z7WU{YBDu6f-Eo@G_3c<f3bWA);H6U!l<YlA3cq1%qP&X+ssOPGrGl!o;i|2W|-&69ZkYpiC00ZXiyiS%}Khaj!cR&zdv%2U^)6Py#v9aQn4!L
xfz6S{FPTF=jaWnr!4G50G1TXBk@82obyiJIuPqr0|X%Fo~)XhmtU2$UB&R<hmV`3Hr)uT{HK_*1JaD2!@hWt4_S_VozD<7YJS@}QZSVm;reZdnnf1)zaXgasb`@osN3X7$dGmkZfr{qj@q}^TR(OFV^-T$RHRq2
(ud@0|M${%FQM$S4CSuEP6LsEFQ>hx?s#*JRxcNuG3F>SE2AW@eDDQ`{q0(smO*7zF{%p#&d)~uk(O`Ma$;<5h$a@k6V#bP4$9ir$(U8345EQ#qk&Yj@US@`SAvM)tOCT`B$0+_|LqjmtNtUdDKF<I43GUbmmRgL
3paomNawq$g=TbQf4<L+p1F7grzJ}e<SAGHE*PCJtwEExET}1q@~rSvI)CR2QZWSJ>Kr6J(}Cal4p8n$w^){TM=U@16A?0_*u%LLDNk)w2;@3*CP|OGzC9u6u$#N*(5*_DLOk$h$b$kg>8k?6x0xUSM=3D95nXT*
6xijtLM5W;>OSux$Rosq54VHhOzpzR&eU4E*b80&BWK6ZKIHDe00EppgQx)j;C`OKvBYQl0ssI200dcD"""
if __name__=="__main__":
 import sys;here=Path(__file__).resolve().parent;sys.path.insert(0,str(here));import q15_descent16 as DS,verify_q15_descent as V
 print(json.dumps(verify_q15_exact_deg72_h5(None,V,DS,full_replays="--full" in sys.argv,hi_replays=2 if "--full" in sys.argv else 0,root_dir=here,mu_prod=4004.26),indent=2))
