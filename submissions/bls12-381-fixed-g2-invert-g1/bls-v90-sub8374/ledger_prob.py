from __future__ import annotations
from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict,List,Optional,Tuple
BLS_P=0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
BLS_R=0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
BLS_U=-0xd201000000010000
BLS_U_ABS=0xd201000000010000
RELEASE_MODE="track_a"
RELEASE_NAME="bls-v90-sub8374"
TRACK_ID='bls12-381-fixed-g2-invert-g1'
C_REF=20000
SCORING_N=0
IR_STREAM_SCAN_PER_ENTRY=20000
BLS_R_MINUS_1_FACS:Dict[int,int]={2:32,3:1,11:1,19:1,10177:1,125527:1,859267:1,906349:2,2508409:1,2529403:1,52437899:1,254760293:2,}
HEADLINE_K=12
HEADLINE_N1=1<<30
HEADLINE_N2=856104967040627
HEADLINE_D=HEADLINE_K*HEADLINE_N1*HEADLINE_N2
HEADLINE_P_LEN=3*(1<<49)
HEADLINE_N=HEADLINE_K*HEADLINE_N1*HEADLINE_P_LEN
HEADLINE_CRT_STEP=3*(1<<49)
HEADLINE_T_CRT=10
HEADLINE_VERIFY_CAP=10*(1<<28)
HEADLINE_BSGS_MBABY_LOG2=40
HFP_K_MAX=1<<150
SURV_COLS=2*HEADLINE_P_LEN-3*HEADLINE_N2+2
D_SURV=HEADLINE_K*HEADLINE_N1*SURV_COLS
SURV_FRAC=Fraction(SURV_COLS,HEADLINE_N2)
EPS_WRAP=Fraction(1)-SURV_FRAC
LSH_B_KEY=156
LSH_W_SHIFT_192=192-LSH_B_KEY
LSH_GUARD_DEN=16
LSH_GUARD_BITS_192=LSH_W_SHIFT_192-4
LSH_INS_NUM=17
LSH_INS_DEN=16
D_INS=(D_SURV*LSH_INS_NUM+LSH_INS_DEN-1)//LSH_INS_DEN
P_LSH_SURV=Fraction(880,881)
P1_SURV=SURV_FRAC*SURV_FRAC
P2_TWIN=Fraction(1)-4*(EPS_WRAP**2)+Fraction(10,3)*(EPS_WRAP**3)
P3_TRIPLE=P2_TWIN
P1_SURV_EFF=P1_SURV*P_LSH_SURV
P2_TWIN_EFF=P2_TWIN*P_LSH_SURV
P3_TRIPLE_EFF=P3_TRIPLE*P_LSH_SURV
V76_CRT10_18X_C_LIST:Tuple[int,...]=(272,271,251,248,238,226,222,220,180,166)
V65_CRT10_16X_C_LIST:Tuple[int,...]=(335,326,318,310,298,292,272,271,251,248)
V65_CRT10_105X_C_LIST:Tuple[int,...]=(510,508,497,482,446,441,426,417,412,367)
V65_CRT10_6X_C_LIST:Tuple[int,...]=(885,858,843,823,815,805,748,746,738,737)
V65_CRT10_C_LIST=V76_CRT10_18X_C_LIST
_ST_MAP={"U":"ct_untw","P":"ct_nb_p","M":"ct_nb_m","B":"ct_bar"}
_BOT_MAP={"b":"bp2b","n":"bp2b_nobar","m":"bp2b_nobar_m"}
_V76_18X_SCHED_ROWS=((272, 'UPPBP', 'MPBP', 'PBPMP', 'BPMP', 'UPPBPM', 'PBPMP', 'BPMB', 'b', 'BPMPBP', 'MPBPM', 'PBPM', 'b', 'PMB', 'n', 'MPBPM', 'PBPMMB', 'UPPBP', 'MPBP', 'm'),(271, 'UPPBP', 'MPBP', 'PBPMP', 'BPMP', 'UPPBPM', 'PBPMP', 'BPMB', 'b', 'BPMPBP', 'MPBPM', 'PBPM', 'b', 'PMB', 'n', 'MPBPM', 'PBPMPB', 'UPPBP', 'MPBP', 'm'),(251, 'UPPPB', 'PMPB', 'PPBPM', 'PBPM', 'UPPBPM', 'PBPMP', 'BPMP', 'b', 'PBPMPB', 'PMPBP', 'MPBP', 'b', 'PMB', 'n', 'MPBPM', 'PBPMPB', 'UPPBP', 'MPBP', 'm'),(248, 'UPPPB', 'PMPB', 'PPBPM', 'PBPM', 'UPPPBP', 'MPBPM', 'PBPM', 'b', 'PBPMPB', 'PMPBP', 'MPBP', 'b', 'PMB', 'n', 'MPBPM', 'PBPMPB', 'UPPPB', 'PMPB', 'n'),(238, 'UPPPB', 'PMPB', 'PPBPM', 'PBPM', 'UPPPBP', 'MPBPM', 'PBPM', 'b', 'PBPMPB', 'PMPBP', 'MPBP', 'b', 'PMP', 'b', 'PMPBP', 'MPBPMB', 'UPPPB', 'PMPB', 'n'),(226, 'UPPPB', 'PMPM', 'PPBPM', 'PMBP', 'UPPPBP', 'MPMBM', 'PMPB', 'b', 'PBPMPM', 'BPMPM', 'BPMP', 'b', 'PMP', 'b', 'PMPMB', 'PMPMBP', 'UPPPB', 'PMPM', 'b'),(222, 'UPPPB', 'PMPM', 'PPBPM', 'PMBP', 'UPPPBP', 'MPMBP', 'MPMB', 'b', 'PBPMPM', 'BPMMP', 'BPMP', 'b', 'PMP', 'b', 'PMPMB', 'PMPMBP', 'UPPPB', 'PMPM', 'b'),(220, 'UPPPB', 'PMPM', 'PPBPM', 'PMBP', 'UPPPBP', 'MPMBP', 'MPMB', 'b', 'PBPMPM', 'BPMPM', 'BPMP', 'b', 'PMP', 'b', 'PMPMB', 'PMMPBP', 'UPPPB', 'PMPM', 'b'),(180, 'UPPPP', 'PBPM', 'PPPPB', 'PMPM', 'UPPPPP', 'BPMPM', 'PBPM', 'b', 'PMPBPM', 'PMPBP', 'MPMP', 'b', 'PMP', 'b', 'PMPMP', 'BPMPMB', 'UPPPP', 'PBPM', 'n'),(166, 'UPPPP', 'PBPM', 'PPPPP', 'BPMP', 'UPPPPP', 'BPMPM', 'PMBP', 'b', 'PMPBPM', 'PMPMB', 'PMPM', 'b', 'PMP', 'm', 'PBPMP', 'MPMBPM', 'UPPPP', 'PBPM', 'n'),)
_SCHED_KEYS=("bo1_u","bo2_u","bo1_t","bo2_t","bp1_u","bp2a_u","bp2b_u","bp2b_u_bot","bp1_t","bp2a_t","bp2b_t","bp2b_t_bot","ip2b","ip2b_bot","ip2a_ct","ip1_ct","io2","io1","io1_bot",)
V76_18X_PRIME_SCHEDS:Tuple[Dict,...]=tuple({"c":row[0],**{k:(_BOT_MAP[v] if k.endswith("_bot") else tuple(_ST_MAP[ch] for ch in v)) for k,v in zip(_SCHED_KEYS,row[1:])}} for row in _V76_18X_SCHED_ROWS)
M127_PRIME=(1<<127)-1
FEISTEL_T2_GLOB=1<<62
FEISTEL_T2_SLICE=1<<46
FEISTEL_T2_NODE=1<<30
COMB_P64_PRIME=(1<<64)-59
COMB_HASH_K_WISE=18
CAP_NODE_PCT=105
CAP_EDGE_PCT=500
TAB3_C_R=3
TAB5_C_R=5
TAB5_CHAR_BITS=25
CLAIM_RESERVE_NUM=0
CAP_EDGE_FLOOR=100_663_296
COMB_BATCHES_PER_VERT=1<<5
COMB_STAGE_GROWTH_PCT=150
COMB_TBL_NODE_PCT=125
HSC_ETA_NUM=497
HSC_ETA_DEN=500
IR_GATE=16
P_SUCC_TARGET_NUM=390000001
P_SUCC_TARGET_DEN=1000000000
CLAIM_SCORE_NUM=83742323
CLAIM_SCORE_DEN=1000000
CLAIM_SCORE=CLAIM_SCORE_NUM/CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM=95364780
DECLARED_NODE_RAM_CEIL6_NUM=63364780
DECLARED_PREPROC_CEIL6_NUM=76540082
DECLARED_PROB_FLOOR6_NUM=390000
DECLARED_PRUN_FLOOR6_NUM=999328781
N_PT_COLL_EXACT=13
N_PT_COLL_UB=4*N_PT_COLL_EXACT
V65_DAG_NODES=[[0,[1,0],"root",[]],[1,[0,1],"root",[]],[2,[2,0],"sqr",[0]],[3,[4,0],"sqr",[2]],[4,[8,0],"sqr",[3]],[5,[0,2],"sqr",[1]],[6,[0,4],"sqr",[5]],[7,[0,8],"sqr",[6]],[8,[2,1],"mul",[2,1]],[9,[4,2],"sqr",[8]],[10,[8,4],"sqr",[9]],[11,[16,8],"sqr",[10]],[12,[1,2],"mul",[0,5]],[13,[2,4],"sqr",[12]],[14,[4,8],"sqr",[13]],[15,[8,16],"sqr",[14]],]
V65_EDGES_PRIMARY=[[0,1],[9,1],[9,0],[2,1],[2,8],[5,8],[5,0],[9,2],[12,8],[5,12],[12,2],[9,12],[13,8],[13,0],[13,1],[13,2],[5,11],[0,11],[13,11],[11,1],[5,4],[12,4],[4,8],[9,4],[4,1],[2,11],[14,8],[14,0],[14,1],[7,12],[7,11],[7,0],[9,7],[6,12],]
V65_N_FB_BLOCKS=2
def ceil_div(a:int,b:int)->int:
 return (a+b-1)//b
def is_prime_det64(n:int)->bool:
 if n<2:
  return False
 for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
  if n==p:
   return True
  if n%p==0:
   return False
 d,s=n-1,0
 while (d&1)==0:
  d>>=1
  s+=1
 for a in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
  if a>=n:
   break
  x=pow(a,d,n)
  if x==1 or x==n-1:
   continue
  for _ in range(s-1):
   x=(x*x)%n
   if x==n-1:
    break
  else:
   return False
 return True
def _factor_small(n:int)->List[int]:
 out:List[int]=[]
 f=2
 while f*f<=n:
  if n%f==0:
   out.append(f)
   while n%f==0:
    n//=f
  f+=1 if f==2 else 2
 if n>1:
  out.append(n)
 return out
def log2_upper_frac(num:int,den:int,prec_bits:int=48,scale_bits:int=160)->Fraction:
 assert num>0 and den>0
 k=num.bit_length()-den.bit_length()
 if k>=0:
  if num<(den<<k):
   k-=1
  a,b=num,den<<k
 else:
  if (num<<(-k))<den:
   k-=1
  a,b=num<<(-k),den
 a8=0
 S=1<<scale_bits
 for _ in range(prec_bits):
  a2,b2=a*a,b*b
  a8<<=1
  if a2>=2*b2:
   a8|=1
   a,b=a2,2*b2
  else:
   a,b=a2,b2
  if b.bit_length()>scale_bits:
   a=ceil_div(a*S,b)
   b=S
 return Fraction(k)+Fraction(a8+1,1<<prec_bits)
def certify_ratio_pow_le_pow2(num:int,den:int,sc_d:int,sc_n:int,prec_bits:int=256)->bool:
 ub=log2_upper_frac(num,den,prec_bits=prec_bits,scale_bits=prec_bits+64)
 return ub<=Fraction(sc_n,sc_d)
@lru_cache(maxsize=512)
def exact_exp_neg_ub(lam:Fraction,n_even_terms:int=26)->Fraction:
 if lam<0:
  raise ValueError("lam must be non-negative")
 if lam==0:
  return Fraction(1)
 a9=int(lam//2)
 ap=lam-2*a9
 b4=Fraction((ap.numerator<<96)//ap.denominator,1<<96)
 def _small_ub(x:Fraction,terms:int=26)->Fraction:
  s=Fraction(1)
  ah=Fraction(1)
  for j in range(1,terms+1):
   ah=-ah*x/j
   s+=ah
  if not (Fraction(0)<s<=Fraction(1)):
   raise ValueError("Taylor bound out of (0, 1]")
  return s
 out=_small_ub(b4,n_even_terms)
 if a9>0:
  out*=_small_ub(Fraction(2),n_even_terms)**a9
 return out
def _dawson_sankoff_hit_lb_exact(s1:Fraction,two_s2:Fraction)->Fraction:
 if s1<=0:
  return Fraction(0)
 if two_s2<=0:
  return min(Fraction(1),s1)
 b5=two_s2/s1
 a6=int(b5)+1
 if a6<1:
  a6=1
 b6=two_s2/Fraction(a6)
 lb1=(Fraction(2)*s1-b6)/Fraction(a6+1)
 return min(Fraction(1),lb1)
def _stirling2_assoc2_row(k:int)->List[int]:
 dp=[[0]*(k+1) for _ in range(k+1)]
 dp[0][0]=1
 for n in range(1,k+1):
  for r in range(1,n//2+1):
   dp[n][r]=r*dp[n-1][r]+(n-1)*dp[n-2][r-1]
 return dp[k]
@lru_cache(maxsize=8)
def verify_v76_primes(tier:str="18x")->Dict:
 if tier=="18x":
  a5,min_h_req=V76_CRT10_18X_C_LIST,20.07
 elif tier=="16x":
  a5,min_h_req=V65_CRT10_16X_C_LIST,16.30
 elif tier=="10.5x":
  a5,min_h_req=V65_CRT10_105X_C_LIST,10.50
 elif tier=="6x":
  a5,min_h_req=V65_CRT10_6X_C_LIST,6.15
 else:
  raise ValueError(f"Unknown tier {tier!r}")
 aq=1
 aa=1e9
 b7={2,3}
 ab=[]
 for c_s in a5:
  q_s=c_s*HEADLINE_CRT_STEP+1
  if not is_prime_det64(q_s):
   raise ValueError(f"Non-prime q_s for c={c_s}")
  if math.gcd(q_s,BLS_P)!=1:
   raise ValueError(f"q_s not coprime to BLS_P for c={c_s}")
  h_s=((1<<63)-1)/q_s
  if h_s<min_h_req:
   raise ValueError(f"Headroom violation c={c_s}: {h_s:.4f}x < {min_h_req}x")
  aa=min(aa,h_s)
  ba=sorted(b7|set(_factor_small(c_s)))
  g_s=next(cg for cg in range(2,500) if all(pow(cg,(q_s-1)//pf,q_s)!=1 for pf in ba))
  ab.append((c_s,q_s,g_s))
  aq*=q_s
 assert len(ab)==HEADLINE_T_CRT==10
 ar=math.log2(BLS_P)+0.5*math.log2(HEADLINE_D)-1.54
 at=math.log2(aq)
 return {"tier":tier,"specs":ab,"c_list":list(a5),"pi_10_bits":round(at,4),"quotient_identifiability_floor_bits":round(ar,4),"zero_fp_birthday_floor_bits":592.4,"excess_vs_quot_ident_bits":round(at-ar,4),"min_H":round(aa,4),}
verify_v65_primes=verify_v76_primes
CRT10_PRIME_SPECS:List[Tuple[int,int,int]]=list(verify_v76_primes("18x")["specs"])
@lru_cache(maxsize=4)
def verify_r_minus_1_and_p3x49()->Dict:
 au=1
 for pr,ex in BLS_R_MINUS_1_FACS.items():
  if not is_prime_det64(pr):
   raise ValueError(f"Non-prime factor {pr}")
  au*=pr**ex
 if au!=BLS_R-1:
  raise ValueError("BLS_R - 1 factorization mismatch")
 if (BLS_R-1)%HEADLINE_D!=0:
  raise ValueError("HEADLINE_D does not divide r - 1")
 if math.gcd(HEADLINE_K*HEADLINE_N1,HEADLINE_N2)!=1:
  raise ValueError("gcd(12*2^30, N2) != 1")
 if not (HEADLINE_N2<HEADLINE_P_LEN<2*HEADLINE_N2-1):
  raise ValueError("P_len must be partial-wrap in (N2, 2*N2-1)")
 assert SURV_COLS==809384819405993
 return {"d":HEADLINE_D,"d_log2":round(math.log2(HEADLINE_D),6),"d_over_12_log2":round(math.log2(HEADLINE_D//12),6),"N":HEADLINE_N,"P_len":HEADLINE_P_LEN,"pad_ratio":round(HEADLINE_P_LEN/float(HEADLINE_N2),6),"n2":HEADLINE_N2,"surv_cols":SURV_COLS,"d_surv":D_SURV,"d_ins":D_INS,"surv_frac":round(float(SURV_FRAC),6),}
_CC:Dict[Tuple,Dict]={}
def exact_4set_census(nodes:List,edges:List[List[int]])->Dict:
 _ck=(len(nodes),tuple((u,v) for u,v in edges))
 if _ck in _CC:return _CC[_ck]
 ac=len(nodes)
 a4:Dict[int,int]={}
 deg=[0]*ac
 ad=0
 ai,aj,ak,al,am=[],[],[],[],[]
 for m,(u,v) in enumerate(edges):
  c1=sum(1 for k in a4.values() if k==1)
  c2=sum(1 for k in a4.values() if k==2)
  c3=sum(1 for k in a4.values() if k==3)
  ai.append(c1);aj.append(c2);ak.append(c3)
  al.append(Fraction(ad,2))
  am.append(Fraction(m*(HEADLINE_D-2),4*HEADLINE_D))
  ad+=deg[u]+deg[v]
  deg[u]+=1;deg[v]+=1
  b1=set((min(a,b),max(a,b)) for a,b in edges[:m+1])
  uvm=(1<<u)|(1<<v)
  for i in range(m):
   u2,v2=edges[i]
   if not (uvm&((1<<u2)|(1<<v2))):
    f4=uvm|(1<<u2)|(1<<v2)
    a0,a1,a2,a3=[b for b in range(ac) if (f4>>b)&1]
    mc=sum(1 for pA,pB in (((a0,a1),(a2,a3)),((a0,a2),(a1,a3)),((a0,a3),(a1,a2))) if pA in b1 and pB in b1)
    a4[f4]=mc
 c1_e=sum(1 for k in a4.values() if k==1)
 c2_e=sum(1 for k in a4.values() if k==2)
 c3_e=sum(1 for k in a4.values() if k==3)
 b8=sorted([[b for b in range(ac) if (f4>>b)&1] for f4,mc in a4.items() if mc==3])
 ai.append(c1_e);aj.append(c2_e);ak.append(c3_e)
 al.append(Fraction(ad,2))
 am.append(Fraction(len(edges)*(HEADLINE_D-2),4*HEADLINE_D))
 assert [c1_e,c2_e,c3_e]==[274,58,3],f"Unexpected 4-set census: {[c1_e,c2_e,c3_e]}"
 _p4s,_p3s,s4_d,s3_d=set(),set(),0,0
 _r4,_r3=set(),set()
 for m,(u,v) in enumerate(edges):
  for i in range(m):
   u2,v2=edges[i];ss={u,v,u2,v2}
   if len(ss)==4:
    f4=tuple(sorted(ss))
    if f4 not in _r4:
     _r4.add(f4);pts=[nodes[x][1] for x in f4];g=0
     for a_,b_ in pts:g=math.gcd(g,math.gcd(abs(a_),abs(b_)))
     pf=tuple(sorted((a_//g,b_//g) for a_,b_ in pts))
     if pf in _p4s:s4_d+=1
     else:_p4s.add(pf)
   elif len(ss)==3:
    f3=tuple(sorted(ss))
    if f3 not in _r3:
     _r3.add(f3);pts=[nodes[x][1] for x in f3];g=0
     for a_,b_ in pts:g=math.gcd(g,math.gcd(abs(a_),abs(b_)))
     pf=tuple(sorted((a_//g,b_//g) for a_,b_ in pts))
     if pf in _p3s:s3_d+=1
     else:_p3s.add(pf)
 assert s4_d==0 and s3_d==0,f"Projective scaled-set duplicates detected: s4={s4_d}, s3={s3_d}"
 _CC[_ck]={"step_c1":ai,"step_c2":aj,"step_c3":ak,"step_shr":al,"step_self":am,"end_c1_c2_c3":[c1_e,c2_e,c3_e],"k4_3matching_4sets":b8,"scaled_4set_dups":s4_d,"scaled_3set_dups":s3_d,}
 return _CC[_ck]
def _audit_mu24_collisions(nodes:List,edges:List[List[int]],r_chk:int=1000000043281,base:int=11,check_mu_d:bool=False)->Tuple[bool,int,int]:
 assert (r_chk-1)%24==0
 w24=pow(base,(r_chk-1)//24,r_chk)
 w24s={pow(w24,k,r_chk) for k in range(24)}
 assert len(w24s)==24,f"base={base} failed to generate full mu_24 mod {r_chk} (len={len(w24s)})"
 s_t=0x31415926535897932384626433832795%r_chk
 if s_t<=1:s_t=137
 vals=[]
 for u,v in edges:
  a1,b1=nodes[u][1];c1,d1=nodes[v][1]
  n1=(a1+b1*s_t)%r_chk;e1=(c1+d1*s_t)%r_chk
  if n1==0 or e1==0:return True,0,0
  vals.append((n1*pow(e1,-1,r_chk))%r_chk)
 for i in range(len(edges)):
  v1=vals[i]
  for j in range(i+1,len(edges)):
   v2=vals[j]
   rat=(v1*pow(v2,-1,r_chk))%r_chk
   prod=(v1*v2)%r_chk
   if rat in w24s or prod in w24s:return True,0,0
   if check_mu_d and (pow(rat,HEADLINE_D,r_chk)==1 or pow(prod,HEADLINE_D,r_chk)==1):return True,0,0
 dm:Dict[Tuple,List[Tuple[int,int,int]]]={}
 for ei,(u,v) in enumerate(edges):
  a1,b1=nodes[u][1];c1,d1=nodes[v][1]
  for h in w24s:
   x=(a1+h*c1)%r_chk;y=(b1+h*d1)%r_chk
   if x==0 and y==0:return True,0,0
   ky=("INF",0) if x==0 else (1,(y*pow(x,-1,r_chk))%r_chk)
   sc=y if x==0 else x
   dm.setdefault(ky,[]).append((ei,sc,h))
 pt_hits=0;ord1_hits=0
 for lst in dm.values():
  if len(lst)<2:continue
  for i in range(len(lst)):
   ei1,s1,h1=lst[i]
   for j in range(i+1,len(lst)):
    ei2,s2,h2=lst[j]
    if ei1>=ei2:continue
    rat=(s1*pow(s2,-1,r_chk))%r_chk
    if rat in w24s or (check_mu_d and pow(rat,HEADLINE_D,r_chk)==1):
     pt_hits+=1
     if h1==1 and h2==1 and rat==1:ord1_hits+=1
 return False,pt_hits,ord1_hits
def _is_mu24_trivial(nodes:List,edges:List[List[int]],r_chk:int=1000000043281,base:int=11,check_mu_d:bool=False)->bool:
 has_1p,pt_h,ord1=_audit_mu24_collisions(nodes,edges,r_chk=r_chk,base=base,check_mu_d=check_mu_d)
 return has_1p or ord1>0 or pt_h>N_PT_COLL_EXACT
_DC:Dict[Tuple,Dict]={}
def verify_dag_algebra_cert(edges_dir:Optional[List[List[int]]]=None)->Dict:
 edges=V65_EDGES_PRIMARY if edges_dir is None else edges_dir
 _dk=tuple((u,v) for u,v in edges)
 if _dk in _DC:return _DC[_dk]
 nodes=V65_DAG_NODES
 for nid,pt,ct,an in nodes:
  if ct=="sqr":
   p0=nodes[an[0]][1]
   if pt!=[2*p0[0],2*p0[1]]:
    raise ValueError(f"Bad sqr parentage on node {nid}")
  elif ct=="mul":
   p0,p1=nodes[an[0]][1],nodes[an[1]][1]
   if pt!=[p0[0]+p1[0],p0[1]+p1[1]]:
    raise ValueError(f"Bad mul parentage on node {nid}")
 av=set()
 for u,v in edges:
  u1,v1=nodes[u][1]
  u2,v2=nodes[v][1]
  det=u1*v2-u2*v1
  if det==0:
   raise ValueError(f"Zero determinant edge {(u,v)}")
  g=math.gcd(math.gcd(abs(u1),abs(v1)),math.gcd(abs(u2),abs(v2)))
  s=(u1//g,v1//g,u2//g,v2//g)
  bb=(u2//g,v2//g,u1//g,v1//g)
  sig=min(s,bb)
  if sig in av:
   raise ValueError(f"Parallel shift ratio collision on edge {(u,v)}")
  av.add(sig)
 h1p_a,pt_a,o1_a=_audit_mu24_collisions(nodes,edges,r_chk=1000000043281,base=11,check_mu_d=False)
 if h1p_a or o1_a>0 or pt_a>N_PT_COLL_EXACT:
  raise ValueError(f"mu_24 collision violation on r_5040: 1p={h1p_a} ord1={o1_a} pt={pt_a}>{N_PT_COLL_EXACT}")
 h1p_b,pt_b,o1_b=_audit_mu24_collisions(nodes,edges,r_chk=BLS_R,base=7,check_mu_d=True)
 if h1p_b or o1_b>0 or pt_b>N_PT_COLL_EXACT or pt_a!=pt_b:
  raise ValueError(f"mu_24/mu_d collision violation on BLS_R: 1p={h1p_b} ord1={o1_b} pt={pt_b} (r_5040={pt_a})")
 cen=exact_4set_census(nodes,edges)
 aw=sorted({u for u,_ in edges}&{v for _,v in edges})
 _DC[_dk]={"dag_name":"V89_2MUL_NS16_P34","n_edges_g1":len(edges),"n_verts_active":len({x for e in edges for x in e}),"n_verts_anc":len(nodes),"both_set":aw,"n_both":len(aw),"end_c1_c2_c3":cen["end_c1_c2_c3"],"k4_3matching_4sets":cen["k4_3matching_4sets"],"scaled_4set_dups":cen["scaled_4set_dups"],"scaled_3set_dups":cen["scaled_3set_dups"],"n_pt_coll_exact":pt_b,"n_pt_coll_billed_ub":N_PT_COLL_UB,"p3_triple_conservative":str(P3_TRIPLE),"p_lsh_surv_exact":str(P_LSH_SURV),"all_nonzero_det":True,"zero_parallel_shift_collisions":True,"zero_1param_and_ord1_collisions":True,"zero_scaled_4set_and_3set_dups":True,"all_dag_parentages_exact":True,}
 return _DC[_dk]
def verify_zero_kc_v55_jensen_and_seq_ds()->Dict:
 a7=[Fraction(1,3),Fraction(2,3),Fraction(2,3)]
 eq=sum(a7)/len(a7)
 eq2=sum(q*q for q in a7)/len(a7)
 assert eq*eq==Fraction(25,81) and eq2==Fraction(27,81) and eq2>eq*eq
 ax=Fraction(D_SURV*D_SURV*HEADLINE_D,BLS_R)*P_LSH_SURV
 ay=Fraction(1)
 ae=16
 for i in range(1,ae):
  b3=Fraction(i*D_SURV*HEADLINE_D,BLS_R)*P_LSH_SURV
  ao=Fraction(i)*ax
  bc=_dawson_sankoff_hit_lb_exact(ao,(ao*ao-Fraction(D_SURV)*b3*b3)/(P_LSH_SURV*P_LSH_SURV))
  ay*=(Fraction(1)-bc)
 b9=float(Fraction(ae*(ae-1)//2)*ax)
 az=-math.log(float(ay))/b9
 assert az>=0.98
 assert P_LSH_SURV>=Fraction(489,490)
 return {"kc_v55_jensen_refuted":True,"jensen_gap":"27/81 > 25/81","seq_disjoint_ds_eta_rig_k16":round(az,4),"cheb_1d_p_lsh_surv_lb":str(P_LSH_SURV),}
def certify_aux_power_negative_bounds(n_aux:int,claim_score:float)->Dict:
 b0=1<<20
 af=math.log2(math.sqrt(BLS_R/b0)+math.sqrt(b0))
 assert (BLS_R+1)%(2*242243)==0
 ag=math.log2(math.sqrt(BLS_R/484486)+math.sqrt(484486))
 assert af>claim_score+29.0 and ag>claim_score+29.0
 return {"n_aux":n_aux,"cheon_r_minus_1_lb_bits":round(af,4),"cheon_r_plus_1_lb_bits":round(ag,4),"margin_vs_claim_bits":round(min(af,ag)-claim_score,4),}
def _assert_cheb_exact()->None:
 _step=HEADLINE_CRT_STEP
 _pi10=1
 for _c in V76_CRT10_18X_C_LIST:
  _pi10*=(_c*_step+1)
 _sig2_num=2*HEADLINE_D*((BLS_P+(1<<336))**2)*(1<<384)
 _sig2_den=144*(_pi10**2)
 _g_eff=(1<<LSH_GUARD_BITS_192)-16
 _miss=Fraction(1)-P_LSH_SURV
 assert _miss.denominator*_sig2_num<_miss.numerator*_sig2_den*(_g_eff**2),"Exact Chebyshev bound failed!"
_assert_cheb_exact()
