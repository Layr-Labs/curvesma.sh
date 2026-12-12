import base64
import json
import lzma
import math
import time
from collections import defaultdict
from pathlib import Path
U_T=-5
P_T=7207
R_T=601
P0_A=7
R0_A=181
LB_T=10
NA_T=15
NB_T=18
KA_T=4
KB_T=1
T_BITS=78
MU_MESH=32
MU_IA=20
B_FB=1<<LB_T
B_NA=1<<NA_T
B_NB=1<<NB_T
T_LIM=1<<T_BITS
Q_MIN=1<<19
_G8=(
(8,1,1,-2,1,-4,-2,1),(1,8,1,1,-2,1,-4,-2),(1,1,8,1,1,-2,1,-4),(-2,1,1,8,1,1,-2,1),
(1,-2,1,1,8,1,1,-2),(-4,1,-2,1,1,8,1,1),(-2,-4,1,-2,1,1,8,1),(1,-2,-4,1,-2,1,1,8),
)
def _primes(n):
 s=bytearray(b"\x01")*(n+1)
 s[0:2]=b"\x00\x00"
 for i in range(2,math.isqrt(n)+1):
  if s[i]:s[i*i::i]=b"\x00"*((n-i*i)//i+1)
 return[i for i in range(2,n+1)if s[i]]
def _prod(xs):
 xs=list(xs)
 while len(xs)>1:xs=[xs[i]*xs[i+1]if i+1<len(xs)else xs[i]for i in range(0,len(xs),2)]
 return xs[0]if xs else 1
_PS_NA=_primes(B_NA)
_P_FB=_prod([p for p in _PS_NA if p<=B_FB])
_PW1=_prod([p for p in _PS_NA if B_FB<p<=8192])
_PW2=_prod([p for p in _PS_NA if 8192<p<=B_NA])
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
def _ninv(M,ex):
 mb=M.bit_length()
 if ex<=2048:return(1<<(mb+ex))//M
 h=(ex+1)//2;x=_ninv(M,h);s=max(0,mb-(ex+32));Mt=M>>s;r=(1<<(mb-s+h))-Mt*x
 return(x<<(ex-h))+((x*r)>>(mb-s+2*h-ex))
def _fmod(A,M):
 ab=A.bit_length();mb=M.bit_length()
 if ab<mb:return A
 if mb<4096 or ab-mb<4096:return A%M
 ex=min(ab-mb+16,mb+16);inv=_ninv(M,ex)
 while A.bit_length()>=mb+4096:
  ab=A.bit_length();st=min(ab-mb,ex-8);sl=ab-mb-st;Ah=A>>sl;q=((Ah>>(mb-8))*(inv>>(ex-st-8)))>>(st+16);A-=(q*M)<<sl
  while A<0:A+=M<<sl
 return A%M
def _batch_gcd_pa(nums,PA):
 if not nums:return[]
 uniq=list(dict.fromkeys(nums));ch=512 if PA.bit_length()<100000 else len(uniq);mp={}
 for s in range(0,len(uniq),ch):
  sub=uniq[s:s+ch];tree=[sub]
  while len(tree[-1])>1:lvl=tree[-1];tree.append([lvl[i]*lvl[i+1]for i in range(0,len(lvl)-1,2)]+(lvl[-1:]if len(lvl)&1 else[]))
  rem=[_fmod(PA,tree[-1][0])]
  for lvl in reversed(tree[:-1]):
   nrem=[]
   for idx,r in enumerate(rem):
    j=2*idx;nrem.append(_fmod(r,lvl[j]))
    if j+1<len(lvl):nrem.append(_fmod(r,lvl[j+1]))
   rem=nrem
  for x,r in zip(sub,rem):mp[x]=math.gcd(x,r)
 return[mp[x]for x in nums]
def _sqr_z(a):
 a0,a1,a2,a3,a4,a5,a6,a7=a
 c0=a0*a0;c1=2*a0*a1;c2=2*a0*a2+a1*a1;c3=2*(a0*a3+a1*a2);c4=2*(a0*a4+a1*a3)+a2*a2
 c5=2*(a0*a5+a1*a4+a2*a3);c6=2*(a0*a6+a1*a5+a2*a4)+a3*a3;c7=2*(a0*a7+a1*a6+a2*a5+a3*a4)
 c8=2*(a1*a7+a2*a6+a3*a5)+a4*a4;c9=2*(a2*a7+a3*a6+a4*a5);c10=2*(a3*a7+a4*a6)+a5*a5
 c11=2*(a4*a7+a5*a6);c12=2*a5*a7+a6*a6;c13=2*a6*a7;c14=a7*a7
 c13+=c14;c11-=c14;c10+=c14;c9-=c14;c7+=c14;c6-=c14
 c12+=c13;c10-=c13;c9+=c13;c8-=c13;c6+=c13;c5-=c13
 c11+=c12;c9-=c12;c8+=c12;c7-=c12;c5+=c12;c4-=c12
 c10+=c11;c8-=c11;c7+=c11;c6-=c11;c4+=c11;c3-=c11
 c9+=c10;c7-=c10;c6+=c10;c5-=c10;c3+=c10;c2-=c10
 c8+=c9;c6-=c9;c5+=c9;c4-=c9;c2+=c9;c1-=c9
 c7+=c8;c5-=c8;c4+=c8;c3-=c8;c1+=c8;c0-=c8
 return[c0,c1,c2,c3,c4,c5,c6,c7]
def _fast_norm_q15(a,mul_z):
 v0,v1,v2,v3,v4,v5,v6,v7=a
 if not(v0 or v1 or v2 or v3 or v4 or v5 or v6 or v7):return 0
 v0,v1,v2,v3,v4,v5,v6,v7=mul_z(a,(v0-v2-v6+v7,v2+v4-v7,-v3+v6,-v2-v6,v1+v2-v7,-v2+v5+v7,-v6,v2-v3+v6-v7))
 b0,b1,b2,b3,b4,b5,b6,b7=v0+v2+v4,-v4,-v2-v6,v2,-v2-v4+v7,v4+v5,v2+v3,v1-v2-v4-v6
 c8=v1*b7+v2*b6+v3*b5+v4*b4+v5*b3+v6*b2+v7*b1;c10=v3*b7+v4*b6+v5*b5+v6*b4+v7*b3;c13=v6*b7+v7*b6
 c0=v0*b0-c8-(v2*b7+v3*b6+v4*b5+v5*b4+v6*b3+v7*b2)-c10+c13+v7*b7
 c1=v0*b5+v1*b4+v2*b3+v3*b2+v4*b1+v5*b0-c8-c10+c13
 return c0*c0-c0*c1+c1*c1
def _cm_ip16(a,b):
 s=0
 for i in range(8):
  gi=_G8[i]
  s+=a[i]*(gi[0]*b[0]+gi[1]*b[1]+gi[2]*b[2]+gi[3]*b[3]+gi[4]*b[4]+gi[5]*b[5]+gi[6]*b[6]+gi[7]*b[7])
  s+=a[i+8]*(gi[0]*b[8]+gi[1]*b[9]+gi[2]*b[10]+gi[3]*b[11]+gi[4]*b[12]+gi[5]*b[13]+gi[6]*b[14]+gi[7]*b[15])
 return s
def _strip_fb(n):
 g=math.gcd(n,_P_FB)
 while g>1:n//=g;g=math.gcd(n,g)
 return n
def _check_2win_strict(n,q0,isp,b_nb=B_NB):
 if n==1:return True,[]
 if n.bit_length()>T_BITS:return False,[]
 cA=0;lps=[]
 for PW in(_PW1,_PW2):
  g=math.gcd(n,PW)
  while g>1:
   n//=g;stk=[g]
   while stk:
    x=stk.pop()
    if x<=B_NA and isp(x):
     cA+=1
     if cA>KA_T or x>=q0:return False,[]
     lps.append(x)
    else:d=_brent(x);stk.append(d);stk.append(x//d)
   g=math.gcd(n,g)
  if n==1:return True,sorted(lps)
 if n<=b_nb and n<q0 and isp(n):lps.append(n);return True,sorted(lps)
 return False,[]
def _phi15_roots(q):
 gp=2
 while True:
  r=pow(gp,(q-1)//15,q)
  if pow(r,3,q)!=1 and pow(r,5,q)!=1:break
  gp+=1
 return sorted(pow(r,e,q)for e in(1,2,4,7,8,11,13,14))
def _verify_ideal24(side_int,q,s,t,isp):
 assert q>0 and q%15==1 and isp(q),f"invalid q={q}"
 assert pow(s,15,q)==1 and pow(s,3,q)!=1 and pow(s,5,q)!=1,f"invalid Phi15 root s={s} mod {q}"
 w=pow(s,5,q)
 if side_int==0:assert(pow(t,3,q)-w*w)%q==0,f"invalid g0 root ({q},{s},{t})"
 else:assert(pow(t,3,q)-(2+w))%q==0,f"invalid f0 root ({q},{s},{t})"
def _find_deg1_child24(cside,cq,av,bv,isp):
 if cq%15!=1 or not isp(cq):return None
 for s in _phi15_roots(cq):
  a0=b0=0;sp=1
  for c in range(8):a0=(a0+av[c]*sp)%cq;b0=(b0+bv[c]*sp)%cq;sp=(sp*s)%cq
  if b0==0:continue
  t=(a0*pow(b0,-1,cq))%cq
  if t==0:continue
  w=pow(s,5,cq)
  if cside==0:
   if(pow(t,3,cq)-w*w)%cq==0:return(0,cq,s,t)
  else:
   if(pow(t,3,cq)-(2+w))%cq==0:return(1,cq,s,t)
 return None
def _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
 for p,bad_st in miss_g_by_p.items():
  if ng%p==0:
   for s,t in bad_st:
    av=bv=0;sp=1
    for c in range(8):av=(av+aa[c]*sp)%p;bv=(bv+bb[c]*sp)%p;sp=(sp*s)%p
    if bv!=0 and(av-t*bv)%p==0:return True
 for p,bad_st in miss_f_by_p.items():
  if nf%p==0:
   for s,t in bad_st:
    av=bv=0;sp=1
    for c in range(8):av=(av+aa[c]*sp)%p;bv=(bv+bb[c]*sp)%p;sp=(sp*s)%p
    if bv!=0 and(av-t*bv)%p==0:return True
 return False
def _miss_kappa_tables(DS,miss_f_by_p,miss_g_by_p):
 mf_items=[(len(sts)/p,math.log2(p)/float(NB_T))for p,sts in sorted(miss_f_by_p.items())]
 mg_items=[(len(sts)/p,math.log2(p)/float(NB_T))for p,sts in sorted(miss_g_by_p.items())]
 mfc,mgc={},{}
 def get_mf(bf):
  v=mfc.get(bf)
  if v is None:v=sum(w*DS.kappa(bf/float(NB_T),t)for w,t in mf_items);mfc[bf]=v
  return v
 def get_mg(bg):
  v=mgc.get(bg)
  if v is None:v=sum(w*DS.kappa(bg/float(NB_T),t)for w,t in mg_items);mgc[bg]=v
  return v
 return get_mf,get_mg
def _scan_e16_strict(V,DS,side_int,q0,s0,t0,r2_lim,miss_f_by_p,miss_g_by_p,alpha_f,alpha_g,miss_fns=None,b_nb=B_NB,target_child=None):
 mul_z,isp=V._mul_z,V._is_prime
 _fnq=_fast_norm_q15;_sqr=_sqr_z;_gcd=math.gcd;_l2=math.log2;_ceil=math.ceil;_floor=math.floor;_sqrt=math.sqrt;_sfb=_strip_fb
 Bmat=V._lll_16d_qcm(V._sq_hnf(q0,s0,t0))[0]
 G=[[float(_cm_ip16(Bmat[i],Bmat[j]))for j in range(16)]for i in range(16)]
 Rchol=[[0.0]*16 for _ in range(16)]
 for i in range(16):
  for j in range(i,16):s=G[i][j]-sum(Rchol[k][i]*Rchol[k][j]for k in range(i));Rchol[i][j]=_sqrt(max(s,1e-18))if i==j else s/Rchol[i][i]
 rkk=[Rchol[k][k]for k in range(16)];inv_rkk=[1.0/rkk[k]for k in range(16)]
 get_mf,get_mg=miss_fns if miss_fns is not None else(None,None)
 ss_tau=DS.ss_lower2_tau if get_mf is not None else None
 ssf_c,ssg_c={},{}
 seen=set();m_raw=m_2c=surv=0;mu_raw=mu_2c=0.0;first_rel=None
 cc=[0]*16;vec=[0]*16
 def rec(k,rem,all_z):
  nonlocal m_raw,m_2c,surv,mu_raw,mu_2c,first_rel
  rk=Rchol[k];sh=0.0
  for j in range(k+1,16):
   cj=cc[j]
   if cj:sh+=rk[j]*cj
  rk0=rkk[k];irk=inv_rkk[k];lim=_sqrt(rem)*irk if rem>0.0 else 0.0;cen=-sh*irk
  lo=_ceil(cen-lim-1e-7);hi=_floor(cen+lim+1e-7)
  if all_z and lo<0:lo=0
  if lo>hi:return False
  Bk=Bmat[k]
  if k==0:
   for v in range(lo,hi+1):
    if all_z and v==0:continue
    d=rk0*v+sh
    if rem-d*d<-1e-6:continue
    vv=vec if v==0 else[vec[j]+v*Bk[j]for j in range(16)]
    if _cm_ip16(vv,vv)>r2_lim:continue
    aa=vv[:8];bb=vv[8:]
    if not(aa[0]or aa[1]or aa[2]or aa[3]or aa[4]or aa[5]or aa[6]or aa[7])or not(bb[0]or bb[1]or bb[2]or bb[3]or bb[4]or bb[5]or bb[6]or bb[7]):continue
    a3=mul_z(_sqr(aa),aa);b3=mul_z(_sqr(bb),bb);x0,x1,x2,x3,x4,x5,x6,x7=b3
    ngr=abs(_fnq((a3[0]-(-x0+x3+x4+x5),a3[1]-(-x1-x3+x6),a3[2]-(-x2-x4+x7),a3[3]-x4,a3[4]-(-x3-x4),a3[5]-(-x0+x3),a3[6]-(-x1+x4),a3[7]-(-x2-x3-x4)),mul_z))
    if side_int==0:
     if ngr%q0!=0:continue
     ng=ngr//q0
    else:ng=ngr
    if ng==0:continue
    nfr=abs(_fnq((a3[0]-(2*x0-x3-x4-x5),a3[1]-(2*x1+x3-x6),a3[2]-(2*x2+x4-x7),a3[3]-(x3-x4),a3[4]-(x3+2*x4),a3[5]-(x0-x3+x5),a3[6]-(x1-x4+x6),a3[7]-(x2+x3+x4+x7)),mul_z))
    if side_int==1:
     if nfr%q0!=0:continue
     nf=nfr//q0
    else:nf=nfr
    if nf==0 or(nf,ng)in seen:continue
    seen.add((nf,ng))
    na=abs(_fnq(aa,mul_z));nb=abs(_fnq(bb,mul_z))
    if na==0 or nb==0 or _gcd(na,nb)!=1:continue
    if target_child is not None:
     ts,tq,ts0,tt0=target_child
     if(nf if ts==1 else ng)%tq!=0:continue
     okg,lpg=_check_2win_strict(_sfb(ng),q0,isp,b_nb=q0-1)
     if not okg:continue
     okf,lpf=_check_2win_strict(_sfb(nf),q0,isp,b_nb=q0-1)
     if not okf:continue
     if _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):continue
     if _find_deg1_child24(ts,tq,aa,bb,isp)==(ts,tq,ts0,tt0):
      assert all(p<q0 for p in lpf)and all(p<q0 for p in lpg)
      first_rel=(list(aa),list(bb),nf,ng,lpf,lpg);return True
     continue
    if get_mf is not None:
     bf=_ceil(2.0*_l2(nf))*0.5;bg=_ceil(2.0*_l2(ng))*0.5
     pf_s=ssf_c.get(bf)
     if pf_s is None:pf_s=ss_tau(bf,float(LB_T),float(NB_T),MU_IA,KA_T,KB_T,MU_MESH,alpha_f,float(T_BITS));ssf_c[bf]=pf_s
     pg_s=ssg_c.get(bg)
     if pg_s is None:pg_s=ss_tau(bg,float(LB_T),float(NB_T),MU_IA,KA_T,KB_T,MU_MESH,alpha_g,float(T_BITS));ssg_c[bg]=pg_s
     pp=pf_s*pg_s;mu_raw+=pp;mu_2c+=pp*max(0.0,1.0-get_mf(bf)-get_mg(bg))
    ng_rem=_sfb(ng);nf_rem=_sfb(nf)
    if ng_rem>T_LIM or nf_rem>T_LIM:continue
    surv+=1
    okg,lpg=_check_2win_strict(ng_rem,q0,isp,b_nb=b_nb)
    if not okg:continue
    okf,lpf=_check_2win_strict(nf_rem,q0,isp,b_nb=b_nb)
    if not okf:continue
    assert all(p<q0 and p<=b_nb for p in lpf)and all(p<q0 and p<=b_nb for p in lpg)
    m_raw+=1
    if not _hits_missing_fb(aa,bb,nf,ng,miss_f_by_p,miss_g_by_p):
     m_2c+=1
     if first_rel is None:first_rel=(list(aa),list(bb),nf,ng,lpf,lpg)
   return False
  for v in range(lo,hi+1):
   d=rk0*v+sh;nrem=rem-d*d
   if nrem<-1e-6:continue
   cc[k]=v
   if v:
    for j in range(16):vec[j]+=v*Bk[j]
   if rec(k-1,nrem if nrem>0.0 else 0.0,all_z and v==0):
    if v:
     for j in range(16):vec[j]-=v*Bk[j]
    cc[k]=0;return True
   if v:
    for j in range(16):vec[j]-=v*Bk[j]
  cc[k]=0;return False
 rec(15,float(r2_lim)+0.5,True)
 return m_raw,m_2c,surv,mu_raw,mu_2c,first_rel
def verify_q15_exact_strict_h5(b85_path,V_mod,DS_mod=None,full_replays=False,hi_replays=0):
 t0=time.perf_counter()
 if DS_mod is None:DS_mod=getattr(V_mod,"DS",None)
 if DS_mod is None:import q15_descent16 as DS_mod
 isp=V_mod._is_prime;mul_z,norm_q15=V_mod._mul_z,V_mod._norm_q15
 assert((U_T-1)**2*(U_T**4-U_T**2+1))//3+U_T==P_T==7207 and U_T**4-U_T**2+1==R_T==601 and isp(P_T)and isp(R_T)
 assert P_T%15==7 and pow(P_T,4,15)==1 and pow(P_T,2,15)!=1 and math.gcd(R_T,math.lcm(P_T**4-1,P_T**6-1))==1
 assert P0_A%15==7 and pow(P0_A,4,15)==1 and pow(P0_A,2,15)!=1 and(P0_A**4-P0_A**2+1)%R0_A==0 and isp(R0_A)and math.gcd(R0_A,math.lcm(P0_A**4-1,P0_A**6-1))==1
 assert(2*2+2+1)%P0_A==0 and(4-(2+2))%P0_A==0 and pow(4,(P0_A-1)//3,P0_A)!=1
 a_t,b_t=[2,-1,1,0,-1,1,0,1],[1,0,-1,1,0,-1,1,0]
 assert _fast_norm_q15(a_t,mul_z)==norm_q15(a_t)and _fast_norm_q15(b_t,mul_z)==norm_q15(b_t)
 CF_A=[2+V_mod._W[i]if i==0 else V_mod._W[i]for i in range(8)]
 def _nfg24(aa,bb):
  a3=mul_z(_sqr_z(aa),aa);b3=mul_z(_sqr_z(bb),bb)
  cgb3=mul_z(V_mod._W2,b3);cfb3=mul_z(CF_A,b3)
  return abs(_fast_norm_q15([a3[i]-cfb3[i]for i in range(8)],mul_z)),abs(_fast_norm_q15([a3[i]-cgb3[i]for i in range(8)],mul_z))
 nf0,ng0=_nfg24(a_t,b_t);assert nf0>0 and ng0>0
 for e_sig in(1,7,4,13):
  sa,sb=[0]*8,[0]*8
  for j in range(8):
   pw=V_mod._YPOW[(e_sig*j)%15]
   for i in range(8):sa[i]+=a_t[j]*pw[i];sb[i]+=b_t[j]*pw[i]
  cb=sb
  for _ in range(3):assert _nfg24(sa,cb)==(nf0,ng0),"C_12 norm invariance failed!";cb=mul_z(cb,V_mod._W)
 raw_txt=Path(b85_path).read_text()if b85_path is not None else _EMBEDDED_H5_STRICT_B85
 data=json.loads(lzma.decompress(base64.b85decode("".join(raw_txt.split()))).decode())
 tw=data["tower"];assert tw["p0"]==P0_A and tw["r0"]==R0_A and tw["deg_f"]==24 and tw["deg_g"]==24 and tw["b_fb"]==B_FB and tw["nA"]==NA_T and tw["nB"]==NB_T and tw["kA"]==KA_T and tw["kB"]==KB_T and tw["q_min"]==Q_MIN and tw["all_factors_strictly_lt_q"]is True
 fb=data["real_2core_fb"];assert fb["b_fb"]==B_FB and fb["rels_2core"]<=fb["rels_collected"]and fb["f_retained"]+fb["miss_f_count"]==fb["f_total"]and fb["g_retained"]+fb["miss_g_count"]==fb["g_total"]
 alpha_f,alpha_g=float(fb["alpha_f"]),float(fb["alpha_g"])
 miss_f_by_p=defaultdict(set)
 for p,s,t in data["miss_f_ideals"]:assert p<=B_FB;_verify_ideal24(1,p,s,t,isp);miss_f_by_p[p].add((s,t))
 miss_g_by_p=defaultdict(set)
 for p,s,t in data["miss_g_ideals"]:assert p<=B_FB;_verify_ideal24(0,p,s,t,isp);miss_g_by_p[p].add((s,t))
 assert sum(len(v)for v in miss_f_by_p.values())==fb["miss_f_count"]and sum(len(v)for v in miss_g_by_p.values())==fb["miss_g_count"]
 miss_fns=_miss_kappa_tables(DS_mod,miss_f_by_p,miss_g_by_p)
 F0_c,KEX_c=float(DS_mod.P.CANTELLI_F0),float(DS_mod.P.CANTELLI_KEX)
 assert F0_c==2.5 and KEX_c==0.0002
 def _cantelli_p0(mu):v=F0_c/mu+KEX_c;return v/(1.0+v)
 def _arm_stats(rows,idx,mu_idx):
  xs=[r[idx]for r in rows];mus=[r[mu_idx]for r in rows];n=len(xs);mn=sum(xs)/n;mu_mn=sum(mus)/n
  vr=sum((x-mn)**2 for x in xs)/(n-1);rvr=sum((x-(mn/mu_mn)*m)**2 for x,m in zip(xs,mus))/(n-1)
  return dict(n=n,min=min(xs),max=max(xs),mean=round(mn,2),mu_pred_mean=round(mu_mn,2),obs_over_mu_pred=round(mn/mu_mn,4),cantelli_p0_sum=round(sum(_cantelli_p0(m)for m in mus),2),fano=round(vr/mn,3),fano_mu_adj=round(rvr/mn,3),k_hat_mu_adj=round(max(0.0,(rvr-mn)/(mn*mn)),5),var_over_cantelli_ub=round(rvr/(F0_c*mn+KEX_c*mn*mn),4),n_zero=sum(1 for x in xs if x==0))
 by_cr={};rec_lookup={};tot_balls=0;tot_zeros=0
 for cr in data["radii_cr"]:
  crs=str(cr);recs=[]
  seen_orbs=set()
  for row in data["compact_by_cr"][crs].split(";"):
   ps=row.split();assert len(ps)==11
   r=[int(ps[0]),int(ps[1]),int(ps[2]),int(ps[3]),int(ps[4]),int(ps[5]),int(ps[6]),int(ps[7]),int(ps[8]),float(ps[9]),float(ps[10])]
   side_i,q,s,t,is_d1,r2l,m_r,m_2,sv,mu_r,mu_2=r
   assert q>=Q_MIN>B_NB>B_FB and is_d1 in(0,1)and 0<=m_2<=m_r<=sv and mu_r>=mu_2>0.0
   _verify_ideal24(side_i,q,s,t,isp)
   orb=min((q,pow(s,e,q),(t*pow(pow(s,e,q),5*k,q))%q)for e in(1,7,4,13)for k in range(3))
   seen_orbs.add((side_i,orb));recs.append(r);rec_lookup[(cr,side_i,q,s,t)]=r
  assert len(recs)==100 and len(seen_orbs)==100
  arms={"f_ctrl":[r for r in recs if r[0]==1 and r[4]==0],"f_d1":[r for r in recs if r[0]==1 and r[4]==1],"g_ctrl":[r for r in recs if r[0]==0 and r[4]==0],"g_d1":[r for r in recs if r[0]==0 and r[4]==1]}
  assert all(len(v)==25 for v in arms.values())
  c2_s={k:_arm_stats(v,7,10)for k,v in arms.items()}
  n0=sum(s["n_zero"]for s in c2_s.values());cp0=sum(_cantelli_p0(r[10])for r in recs)
  pcal_r=sum(r[6]for r in recs)/sum(r[9]for r in recs);pcal_2=sum(r[7]for r in recs)/sum(r[10]for r in recs)
  surv_r=sum(r[8]for r in recs if r[4]==1)/sum(r[8]for r in recs if r[4]==0)
  max_fano=max(s["fano_mu_adj"]for s in c2_s.values());max_k=max(s["k_hat_mu_adj"]for s in c2_s.values());max_vc=max(s["var_over_cantelli_ub"]for s in c2_s.values())
  assert n0==0 and pcal_2>=1.07 and surv_r<=1.02 and max_fano<=1.25 and max_vc<=0.50 and all(s["obs_over_mu_pred"]>=1.01 for s in c2_s.values())
  tot_balls+=100;tot_zeros+=n0
  by_cr[crs]=dict(C_R=cr,n_orbits=100,q_band=[min(r[1]for r in recs),max(r[1]for r in recs)],n_zero_2core=n0,cantelli_p0_sum_2core=round(cp0,2),pooled_obs_over_mu_raw=round(pcal_r,4),pooled_obs_over_mu_2core=round(pcal_2,4),surv_d1_over_ctrl=round(surv_r,4),max_fano_mu_adj=max_fano,max_k_hat_mu_adj=max_k,max_var_over_cantelli_ub=max_vc,arms_2core=c2_s)
 assert by_cr["128"]["max_k_hat_mu_adj"]>by_cr["512"]["max_k_hat_mu_adj"]>by_cr["2048"]["max_k_hat_mu_adj"]
 assert by_cr["2048"]["max_fano_mu_adj"]<=1.01 and by_cr["2048"]["max_var_over_cantelli_ub"]<=0.42
 n_replayed=0;d2_summary=[];hi_summary=[]
 if full_replays:
  for r in data["live_ctrl"]:
   assert rec_lookup.get((128,r[0],r[1],r[2],r[3]))==r
   mr,m2,sv,mur,mu2,fr=_scan_e16_strict(V_mod,DS_mod,r[0],r[1],r[2],r[3],r[5],miss_f_by_p,miss_g_by_p,alpha_f,alpha_g,miss_fns=miss_fns)
   assert(mr,m2,sv)==tuple(r[6:9])and abs(mur-r[9])<=2e-4 and abs(mu2-r[10])<=2e-4 and fr is not None
   assert all(p<r[1]and p<=B_NB for p in fr[4]+fr[5])
   n_replayed+=1
 chains_to_run=data["live_d2"]if full_replays else data["live_d2"][:1]
 for ch in chains_to_run:
  ps,pq,ps0,pt0=ch["parent"];c1=ch["c1"];c1s,c1q,c1s0,c1t0=c1[:4];c2s,c2q,c2s0,c2t0=ch["c2"]
  assert B_FB<c2q<c1q<pq and rec_lookup.get((128,c1s,c1q,c1s0,c1t0))==c1
  _verify_ideal24(ps,pq,ps0,pt0,isp);_verify_ideal24(c2s,c2q,c2s0,c2t0,isp)
  _,_,_,_,_,fr0=_scan_e16_strict(V_mod,DS_mod,ps,pq,ps0,pt0,ch["parent_r2"],miss_f_by_p,miss_g_by_p,alpha_f,alpha_g,target_child=(c1s,c1q,c1s0,c1t0))
  assert fr0 is not None and all(p<pq for p in fr0[4]+fr0[5])
  r1r,r12,rsv1,rmu1r,rmu12,fr1=_scan_e16_strict(V_mod,DS_mod,c1s,c1q,c1s0,c1t0,c1[5],miss_f_by_p,miss_g_by_p,alpha_f,alpha_g,miss_fns=miss_fns)
  assert(r1r,r12,rsv1)==tuple(c1[6:9])and abs(rmu1r-c1[9])<=2e-4 and abs(rmu12-c1[10])<=2e-4 and fr1 is not None
  assert all(p<c1q and p<=B_NB for p in fr1[4]+fr1[5])
  assert c2q in(fr1[4]if c2s==1 else fr1[5])and _find_deg1_child24(c2s,c2q,fr1[0],fr1[1],isp)==(c2s,c2q,c2s0,c2t0)
  n_replayed+=1
  r2r,r22,rsv2,_,_,fr2=_scan_e16_strict(V_mod,DS_mod,c2s,c2q,c2s0,c2t0,ch["c2_r2"],miss_f_by_p,miss_g_by_p,alpha_f,alpha_g,b_nb=min(B_NB,c2q-1))
  assert(r2r,r22,rsv2)==tuple(ch["c2_exp"])and r22>0 and fr2 is not None and all(p<c2q for p in fr2[4]+fr2[5])
  n_replayed+=1
  d2_summary.append(dict(arm=ch["arm"],pq=pq,c1q=c1q,c2q=c2q,c1_m2c=r12,c2_m2c=r22,max_child_p_c2=max(fr2[4]+fr2[5],default=0)))
 for hitem in data["live_hi"][:int(hi_replays)]:
  cr_h,arm_h,rh=hitem["cr"],hitem["arm"],hitem["rec"]
  assert rec_lookup.get((cr_h,rh[0],rh[1],rh[2],rh[3]))==rh
  mr,m2,sv,mur,mu2,fr=_scan_e16_strict(V_mod,DS_mod,rh[0],rh[1],rh[2],rh[3],rh[5],miss_f_by_p,miss_g_by_p,alpha_f,alpha_g,miss_fns=miss_fns)
  assert(mr,m2,sv)==tuple(rh[6:9])and abs(mur-rh[9])<=2e-4 and abs(mu2-rh[10])<=2e-4 and fr is not None
  assert all(p<rh[1]and p<=B_NB for p in fr[4]+fr[5])
  n_replayed+=1
  hi_summary.append(dict(C_R=cr_h,arm=arm_h,q=rh[1],m_raw=mr,m_2c=m2,surv=sv,mu_raw=round(mur,4),mu_2c=round(mu2,4),max_lp=max(fr[4]+fr[5],default=0),bit_exact=True))
 assert n_replayed==(6 if full_replays else 2)+len(hi_summary)
 return dict(
 protocol="strict_decreasing_2window_e16_cantelli_3radii",
 all_factors_strictly_lt_q=True,
 deg72_24_algebra_verified=True,
 tower=tw,
 real_2core_fb=fb,
 cantelli_f0=F0_c,
 cantelli_kex=KEX_c,
 total_balls=tot_balls,
 total_zero_2core=tot_zeros,
 radii_summary=by_cr,
 live_replays=n_replayed,
 live_d2_chains=d2_summary,
 live_hi_replays=hi_summary,
 wall_s=round(time.perf_counter()-t0,4),
 )
_EMBEDDED_H5_STRICT_B85="""
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;6_gs3ta#`h>C|aR|CXjM(rJFY(;uO>2sgTLiJBL{2cb^0+1#bQJR@vMDlK!f-
Q0mqnx3sP#Iw-g+-
0?!>43B1TcEr2p>g5#oE3W4*#|5jz6KEhdhJ_5ns8)q$w{Ld>4cGQ^xgxsFqq(+9`HB4HS1`8~|qyn)V5Km!&prQ@&@y65=O>nfp
~6ymSB_v@vmocm>98;marCV=ZAjP?Zp$05G>B-WL$zjdE3tfWJbPS-Z%<QMV!47%K9eBXLmTvx#k-
$jy&GvR^JC6Ue+U5P=aviKw*0Re{=suh+PpmLi^DZ=^X?cm4d9bZS7^EOBu^n*hRi8RGfNU=@f*DX<JiYQ8<oW=CGC5(;P@oRuOz
nyXgyu#`_P7&GY07BTGXCHMPv^+ksbiWuk1&BQc`!bHUN#|Bz1B7flyix|xF8xD|t@TuGF1`+?t+@cYu<5ils^9yNxGy9h!dApUN
&z{sShSQd5u;+Vm=~AP;dwNnKhL;@O1a5r08y(rvz$V@hwKUN1MmOb}M$Dmcu)|PsNf;6hOCR5Vr}9o=%fv`z%c1eWspnWAAFSPt
QD$IqDyj@UyMm=MH+A51XJMXB-Y%_rQf2W1!q3E_dFKF3&EnR-sVXkX=l~iO=l8dcWeDh-wGHEoXTk$7U}wQ@yV|={up5J><v-
)(e-~0hjsnH9-;sC!#j_si>xF0{8%iFU)qmIiW^0r6;t8%;gZ%~Xg}LN!V`6^j-
mx8@aFHtgW$*g2gIE_x+qry;4H5l@JJoQv)6Z6`Z^h+`Y_(e%SgvivAqKpogD`uu1v5-
{rlobB%`LHOFgjI$S!tOBqxsQISp2a%J&&24hkYRDkWz?&TaP3b5)SowjyoU~(OAdh-
U!*HrQOBxDFaUqw6bqm;jr5l)k^h>0n1D;nwb++Hkw3pi#o3_M*<M>KjCKonKA3f;e{lxZ*?4H&#&hb?bDFNym3Y7^)V26<u9y$<
hbMYr(}4nY~Uto6kpBt_T>LuX%Cmr+ZBWCe+?a#d%e7kmC&3dyVUVx<D~CzfX`4%2ml_#^b%+*Gq^(D8tL=gJocQ!<YzC6_MJI!H
T^fuL(#zYbzwjt+UsD_B6)@ZjyngM4<KH(hShVUmxqptSJW4K#zLIxzWP%HE(-
*EW_Wf#X#%|c_=Hv9d74T7Z3kau1N%r;y<noFdGgGY98zqk9fFyMcbGR27I9!@!1SBKv_;DG)(f4EVy)_Tlf(|2BtD*8_V(MVZ(u
-d+dM-H11m$<n&@HqHJ+h)*y?o1vw)&^qO(aGeE-DB+@?p~6V~JEGH$ylA^6vGYhg+Z(j69NOpyD21m@#>pVC7dkD@JRuU<tj{kt
o6)4$TH^A9~=zj}`;yPh@JzJb!!hn$9=Yt4)_z@Kg-LJ$Y7JNw@cS_q^3^8j%nTgZ0p$taf*yK(GlBT*Szv|_L|VIs#BPQ`LkVYr
&2+dWpelU}~j4kk8oTw2Vo1^l^j&1NwZcq0Z@W{Wz99`=~c`t(Zv1d8DJibJ7QDTL@dNpXYo?kH(rj?Fl&^S>jV`A1R_E)X}^Nuo
~&7TltKa&VXHp_~k;9PH!oU@MyfN-Kn}yTO}UEI6oWi-0^&5Yh_Pa<9V=CvU5SMH9#E^gk)njh(Cyf%r0no2axPWhw#|LU^)-
C3!W7nf&)^^)pqW3T$_^)^z%voFVNBZO_u9cru4f#3_bg&z^9hIxQIyLA!9VDci)IJ<KQX90{SAMikV-
7)33(mH$0@p139Lwy?BO*YK&Y;dXCrJQcXo8Hs=fQ7X9g_%P#W9S)6<k`>3~R2ml{o}XDwmXvC7TTU_p;S3`^_q9OvAiuzxOCu1R
=N)wi6#{SPj6bH*C<n|I=)Av&ymf0ecZ0{oRryL(8Lpm)0y90J$mj}$0^4z&l^s6B#4vC<t&29%jr0$DeY4p`<OJw8-
~Hz^D`}!)>D*l>Qrj4OTc=V=;aStg%PwWZp5X#9vz5brPwpdes-igTd}E;Tr1cn1DRpUvj$x6PQ6^;R&Y(=XaodOZzhWV9UGUZ&&
|m?XT3}!a35D(!UbTt{oR=}9qS}mXvG|Y6t6$B(PAT@|rEmN!@Wur9R?EBw6zH3!(+;7oSjj#cvgSuvZPsWEWR~*Ue$F3Cr=A-
y?p??E1Ls1}-mMAIp!;swo`MlXW*fIeNsOMaf?`G9L6vGWdC>CijS*^hs~w`M7mtLLy|XZ+y~t%-
PoREExQHP{wV7%&im1POFU|!HJRYG)5Ewji?J05>hVoWi?jM<v5n8aMSSd5tF2fm}pV%y4#LjcPD?*5YWyqN!R*q(Wj3kvMJ^xQC
&%7-
WbP(f^u|vkvvApdlhbeTA%p4hhS;G1~rHaT4@4i&I_FW&_$yaNk>U64**l)8tYimwzd{@57ijAyG(V4#9v8*vQh<y&Np$SPpuFnn
3bk|xykMO==btq&znsuC!UPt6=YWI>Xf-
j=Ys<#7#i41;uTJ=*9=Q3o2V(^@%ZyaN87LkvN%No(N&a<Fwr$ls=G=`WU`d<AES3t=;+mg95F5pfKR;GpKNd_Omt$OJ`^kWin{9
a&SLFm6n<IPtwVw;Oo%qk$(CB@@TeHGSx2XfXnrbu9&-R&&2BO!{u^u{OkE2v@a;#jFa+6R*%v*(5xjK{Ys5d9i$!9SCW-
2CEs#OS(-
8h0b1<|5C;w{IC2hBC2Tbx(NMK1EPuJ?DdtCr7jq<UYE)OmA3yP<|kCXR*$sq5NIKDfT}`dA+{Y+6XVV<+hcrXy5}t1HY@$Dd34E
@(f!i0w5gnU-V4~`3nN+@pM@fxXY+N&a-GeUYHce9#TH-PW;YaHJyKvk;bl8k;xUwDL)dVLAB+jefUO!8SRPVX3o}pnRDp61V?TV
OqqacsP1!`L;{44O=WfMyB5%FL8<|kev^mGJP1${5~rb5mjnMcdb&abW-
|HGOMm|2YhpXa!?_2C0=`YM(b6~og=1CU4XvBwn^mDu9a(Z54l2m&I}V5QVkJ(^-
)$ofaBcOHkDz5QqIL7qF979shK<X<;gJI0T(YjTyl1#V2!jivI*`yCx639tX8K8D5$^1J9N#o2GN;sh)v>YIj_h7p%lX~6@QR5O6
1(**ajWQ@r)9CD1H&x=rhzP(jrG`|QM?%&o-5)k_%A9id;XUFe|h~pdF!2-
ThjCnmTF5kD~v+H(T(f+WMP$Yf*B#_aM!?=n`Cbd`S!6W!}4b%5h8G<lNYxCQ7ih9bM7MZ;xDO6`!?0foTbSVJ;uE6!h9(ILxNQE
IZkPvi)r{H>zRaX=MQqSmL$*)M0@KBnBMmrkwZ_cHPua<RV%N$4o8L4%49#lzjRY0z9Hr*_tk&e;#9QDaLP4{mK(7T2`IxQH=|WF
p+}m)-wh)HBL`9pRs0XCK^@0}2JFnTa|kasy__(<Ty*Ky8s>qS8f7I<*kp|n8EUazVQS4O_uWJB)$Ju{>E#DsJXU=-
JMnNTzMm7jhsj=c>6JdTK4W;INps~HNfIFaY`09Y-X3-ZeUZTRu-
7@(<!a?v>OX9i8GI3f9fj%P@6Dn5bV(vyiQ`fp_rt&dsiDp~{d#GY^+~|I-DdI$o|UW+4~^XF-
v`U{YJJ(U*z|783EL&W?21Ywu8me=<?{}!*B~oPAGVozRGJLhMM+jTgWy(uO(^-
NNJ?+yJ!O98)>9WO!n(BRnJSS~LsY*{FP8lcSOsL4@N1}}gd|*X>-
>&;b39UQAfxt<Lf^V>Lh(wPqUKl;5m)hURPRo7w6D>sI`gfJ@HFC>KI<)8=5;nU;afTQ&qM89667*j0rkLf42zrs|I@B|-
!j1VmP}!i#v@7&gED6Ip5Itd4VSyWZcj2<jbqUCG+MJ$MOcn?ApHHn4$01U;%zt?D!DJU!w%3jO}^Q65Pv*!5e|3NfRy=l6W-
Ib9f{!5>t|UO!~us%(tj*kbP0Mh?0YG<JN36LN?F@<`M8;UL}Cb;JOKy<mD=9LOq;NN2@<EuNF<U;;aeh|PmkW0hPhD+x~KH#kr2
&H;K^E49IUjfXiNlbKGLdTxe<4H8>`7AvWn8|!3;X|_d8MWk&vbA-fJh`je1o6HOU*{*k}Nio_`m^)z7<gt3Motg^u=aQ(@@;B0a
;W$t>20CNxd=P}ywthZ=31fVT$ttcBf*DV9=Mq4k}NZ@S}t9>`^g!a`hiAb&)=v2%pg(k1b$uLycKoCl5bh}n@__pcLAdTSbR1hf
|C!2~H<YfkY{Z%5Ao(N|6UP2q7OGC^jO;yqv9yY24pdx7k(CH|QyUE}ZYH(r%N-
B?=iP5oM#Dx4||)wDd8!!myD?ROCOSG_8FZA;rLksSY-
g;X@WWl;0w#;>+wvic#A0l8FjoW!B;NVXe_gqTku@oV{Ro^!E`evRU%9q100@!@|{dNQ7$Ls7qH@}k(h@o1<TM_FUa;4<Nwq#cmi
&e@v8QihbqLw<eBL;q`|i-
GP+JG7Jo9s2~TwNC+G0nq6+@O#)41s7v4@{Eyx`Z@UrII!ecwpF_cRxHPxxkt_SQJ4;|^@SVT;TO6RA?7(4uMx6;+n9e)`-
KZC^(%z)M`4in;d87hnB=LnKMMader0Qq`1%Da78A6BLjiS?T>6<;5j`UTfM$3m42wfc=ma5^04iYSlrV^=?OMJ#;?K6<uPjC{`C
NuO`~JkUU4rGiJ8BSR389CqZ-vMB9+Fd-
8&lXp=4QgXL|CCP%)WvOeJ&|WO3J|(b@h?s;c9+kCSki&Sef(m*)TlZm?_Q5;+9kAp+Q@uv`Fska4v~yO675lSDl!_B`qpEuOd+r
HeabKIMf?wZ>CqTaNh&dv)hLs=_(S+fBJB3%xTX3>|!RlqS=o_Vfsy`15^n8^_f6A%SnjmmWi%60@+B+*RlkZsc7xkiu=Q<PRe4t
B&BR?pXd`brgV7_l8~k@-i97b25bE%Hdnp5@xh5#!T>PU{fkmSe+a-
&j#hONen8@@*vXKxR3&cRj#W!;2AfMPZ9a{&vwSwt(nu#I&pTBCWW(m5k`+T5H9^)ixmDFyNmdl243)?iL)i?k5ziJW)AKlo%&pQ
fFesh{kr6OTvs5>$;~|@?d|UJ#l0P?^a-
a?fPRUH?m#Q1V0?41vc=ed2F$oo$zxF?;c4SWIf(^QKXr`}~bC?UE$vUdSN>X;S!~AO*2oD3WM$it}Qo@<wD36pvZ{8KLl!AsbfT
g3*1kj}CRtN~WI|LM)TG8?#mYJ}Wa#lZX(IP~xz+Nm)B)hTOH=c9GFd^}SN{HeFVw9=-
(?N6`FkU`soKjbZ0OZw#(qeRaPR3LAb4aY9Lx0myW>H?ax2~gt3GlG09{UXH6v5P3*1BdRY=NRnCAlZT1VL#U!|1u~*U|7M4%mCK
3RZ;LJQ)(FA@E1r$Okb+4nUw`2>eR4WLer@g#k1#GvxM`lo=3EoAXqu*d=i!;hSuZpq1@^p9J@K8SjQRywM0*t?CPgkp%BWc^L>(
*em=439X&dqFRG1q^c>^2@OER&Wm0VEsde_d=<K7|6#n~OY!u!MS2fWH@DK`z-
p6i$Lj5ibtB6M7}1lrIMJ(hIR|_pqJp_Ujh=@jYxwJ&$}6$Jc4X4%Pe=P@;f|Fvd?pWZ)TLSJi<XVTPiKRzPgL(bLUuvB${R5ZQh
jE0Zzfy)2;?7>28@V3bT0t0BOgc=ar0JByVBy5g<@>U!=1mqK1(%f;+e-Hpt=NTq~Q#<=cH7<^Cx8@P$N-iLr{4p<#`$s^=<u(-
|p>eCScjkmao-I9BmW5_XkmF!tRV!a&E;l^_$6R@dJEF^zSG4;ZW5hVRAvSNQBhtNcVA!ho9md#-+%D?pct-ffADAPOyV1(v-
!rsOCdjjSyR)Q9=|^iH>4k#%!RK#uI>HLFSkdG8#^AyS3MV3YJ@IuSrL7A7rD|)cuie%6zjR0}?1Q_OLZ6xoE<PHZf)7-
4k(g2aPbVE*Tqd!rMLB@U9pV1%F8g#K!x-?1fp^J6t0{u}qUGP)NNQp?YDlYjY9E7Q1a9Az&p&a?6d(-@)58d>-
bH;z$yCiFCOjk#>b9mtKs){B$iL1C&&BVQ<JVR@qHI^k$Qhc$jMB8WV+I*#^sk>a{Lc{J@A?$+Et2w?F+VFcyw|gE=;0h{6R7x;6
(FRNfa~^Zj006H*A;`hR+gFN7DtYmC^6$Eh(%?4==Mh8_@mmLtGl{uW=YnXK=*7<*ju{@ce};UqTmDKUl=d>gyjOnq37wr16IlWE
IUkXd);^>~Em!U`TVad0MlxRMQwmFe8vu!j-
V8n&#yVR71Q+aS)?lp1lm>rT<0^Mo)01xkcln#Jo%MyL++rLe~+bOPpmS9gL0P@37HVah-
(OSUG1fdaidK4Cz*;Y^~GaMe(&XD<XTsLo*vj3t#ZbcNFeCwmBmJa1`IQv*Yf@nQz4^%-c3zhmR#?J+%b8#c%^M?jv3-
`}1V{$^T&wQ?TuMeD*p^$f8=|C#t2Rm)wM<3b2jPXD&;grG;eqO<l%Bo0v~K_l^>3E0GNR|V_bkzCXkWOQ703VGUOH&zKgkiZJHO
4dHI^EclZH<dXAIiY-6YbT{*X~hI&)ZL4F^!VXQSGYB44P(t=flggt_LF-Z-
^3<&PAR0V#pcjsFwz!xMmN}8)PIy^T0|!)=<4e^SP)Ivv9e7wxlU$lw4|<&*ID!tZk^a!egx=<epERN9>owryyA0LxeCJ9p9%f0(
1WF*)7|pYvGGlqeU_`e0<WV)c0-56yfyz!iOZ-lARW5!<gm(|68*aa?W7I52EoOP$3t4+dinJ^;lJF(!5|k-
CnP{YI`lLpRr9K6j_C9+Fkmp(oX)pB*)cSXz^W$ncCsOT1UP=?^Lj`KMuUkXr;BA~-
HEsE2|w$|ag8%CM`4FHVa7rm7*;0Q&*#7xV*v6TBW#diBkEUlV<Grg-TaHC0uU<ZU)ZBFt5<-AmOm_4%2N!^Y9astVx3IE-
kflY00E~e(2M~95~y99vBYQl0ssI200dcD
"""
if __name__=="__main__":
 import sys
 here=Path(__file__).resolve().parent
 full="--full" in sys.argv[1:]
 hi=2 if full else 1
 sys.path.insert(0,str(here))
 import q15_descent16 as DS,verify_q15_descent as V
 print(json.dumps(verify_q15_exact_strict_h5(None,V,DS,full_replays=full,hi_replays=hi),indent=2))
