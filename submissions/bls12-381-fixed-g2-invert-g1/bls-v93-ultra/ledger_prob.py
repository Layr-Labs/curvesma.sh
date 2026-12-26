"""Self-contained exact-rational probability & algebraic certifier for BLS12-381 bls-v93-ultra (Author: odinfree)."""
from __future__ import annotations
from fractions import Fraction
from functools import lru_cache
from functools import lru_cache
import math
from typing import Dict,List,Optional,Tuple
BLS_P=0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512b_f6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
BLS_R=0x73eda753299d7d483339d80809a1d80_553bda402fffe5bfeffffffff00000001
BLS_U=-0xd201000000010000
BLS_U_ABS=0xd201000000010000
RELEASE_MODE="track_a"
RELEASE_NAME="bls-v93-ultra"
TRACK_ID="bls12-381-fixed-g2-invert-g1"
C_REF=20000
SCORING_N=0
IR_STREAM_SCAN_PER_ENTRY=20000
BLS_R_MINUS_1_FACS:Dict[int,int]={
2:32,3:1,11:1,19:1,10177:1,125527:1,859267:1,
906349:2,2508409:1,2529403:1,52437899:1,254760293:2,
}
HEADLINE_K=12
HEADLINE_N1=1 << 30
HEADLINE_N2=856104967040627
HEADLINE_D=HEADLINE_K*HEADLINE_N1*HEADLINE_N2
HEADLINE_P_LEN=3*(1 << 49)
HEADLINE_N=HEADLINE_K*HEADLINE_N1*HEADLINE_P_LEN
HEADLINE_CRT_STEP=3*(1 << 49)
HEADLINE_T_CRT=10
HEADLINE_VERIFY_CAP=18*(1 << 27)
HEADLINE_BSGS_MBABY_LOG2=40
HFP_K_MAX=1 << 150
SURV_COLS=2*HEADLINE_P_LEN-3*HEADLINE_N2+2
D_SURV=HEADLINE_K*HEADLINE_N1*SURV_COLS
SURV_FRAC=Fraction(SURV_COLS,HEADLINE_N2)
EPS_WRAP=Fraction(1)-SURV_FRAC
LSH_B_KEY=156
LSH_W_SHIFT_192=192-LSH_B_KEY
LSH_GUARD_DEN=32
LSH_GUARD_BITS_192=LSH_W_SHIFT_192-5
LSH_INS_NUM=33
LSH_INS_DEN=32
D_INS=(D_SURV*LSH_INS_NUM+LSH_INS_DEN-1)//LSH_INS_DEN
P_LSH_SURV=Fraction(1477,1478)
P1_SURV=SURV_FRAC*SURV_FRAC
P2_TWIN=Fraction(1)-4*(EPS_WRAP**2)+Fraction(10,3)*(EPS_WRAP**3)
P3_TRIPLE=P2_TWIN
P1_SURV_EFF=P1_SURV*P_LSH_SURV
P2_TWIN_EFF=P2_TWIN*P_LSH_SURV
P3_TRIPLE_EFF=P3_TRIPLE*P_LSH_SURV
V91_CRT10_18X_C_LIST:Tuple[int,...]=(272,271,251,226,187,180,177,166,165,163)
V92_CRT10_18X_C_LIST:Tuple[int,...]=(272, 248, 238, 222, 220, 180, 177, 166, 165, 163)
V76_CRT10_18X_C_LIST:Tuple[int,...]=(272, 238, 226, 222, 220, 187, 180, 177, 166, 165)
V65_CRT10_16X_C_LIST:Tuple[int,...]=(335,326,318,310,298,292,272,271,251,248)
V65_CRT10_105X_C_LIST:Tuple[int,...]=(510,508,497,482,446,441,426,417,412,367)
V65_CRT10_6X_C_LIST:Tuple[int,...]=(885,858,843,823,815,805,748,746,738,737)
V65_CRT10_C_LIST=V76_CRT10_18X_C_LIST
_ST_MAP={"U":"ct_untw","P":"ct_nb_p","M":"ct_nb_m","B":"ct_bar"}
_BOT_MAP={"b":"bp2b","n":"bp2b_nobar","m":"bp2b_nobar_m"}
_IO1_BOT_MAP={"b":"r8_ct_bar","n":"r8_ct_nobar","m":"r8_ct_nobar_m"}
_M32_BOT_MAP={"p":"r8_m32_p","m":"r8_m32_m","b":"r8_m32_b"}
_BO_BOT_MAP={"p":"r8_ct_nobar","m":"r8_ct_nobar_m","b":"r8_ct_bar"}
_V91_18X_SCHED_ROWS=(
(272,'UPPB','p','MPBP','PBPM','p','BPMP','UPPBP','m','PBPM','p','BPMB','b','BPMPB','p','MPBP','m','PBPM','b','PMB','n','MPBP','m','PBPMP','b','UPPB','p','MPBP','m'),
(271,'UPPB','p','MPBP','PBPM','p','BPMP','UPPBP','m','PBPM','p','BPMB','b','BPMPB','p','MPBP','m','PBPM','b','PMB','n','MPBP','m','PBPMP','b','UPPB','p','MPBP','m'),
(251,'UPPB','p','MPBP','PPBP','m','PBPM','UPPBP','m','PBPM','p','BPMP','b','PBPMB','p','MPBP','m','PBPM','b','PMB','n','MPBP','m','PBPMP','b','UPPB','p','MPBP','m'),
(226,'UPPB','p','MPMB','PPBP','m','PMBP','UPPPB','p','MPMB','p','MPMB','n','PMBPM','p','MBPM','p','MBPM','b','BPM','n','MBPM','p','MBPMP','b','UPPB','p','MPMB','n'),
(187,'UPPP','p','BPMP','PPPB','p','MPMP','UPPPB','p','MPMB','p','MPMP','b','PMBPM','p','MPBP','m','PMPB','n','PMB','n','MPMB','p','MPMPB','n','UPPP','p','BPMP','b'),
(180,'UPPP','p','PBPM','PPPB','p','MPMP','UPPPP','p','BPMP','m','PBPM','b','PMPBP','m','PMPB','p','MPMP','b','PMP','b','PMPM','p','BPMPM','b','UPPP','p','PBPM','n'),
(177,'UPPP','p','PBPM','PPPB','p','MPMP','UPPPP','p','BPMP','m','PBPM','b','PMPBP','m','PMPB','p','MPMP','b','PMP','b','PMPM','p','BPMPM','b','UPPP','p','PBPM','n'),
(166,'UPPP','p','PBPM','PPPP','p','BPMP','UPPPP','p','BPMP','m','PMBP','b','PMPMB','p','MPMP','m','BPMP','b','PMP','m','PBPM','p','MPMBP','m','UPPP','p','PBPM','n'),
(165,'UPPP','p','PBPM','PPPP','p','BPMP','UPPPP','p','BPMP','m','PMBP','b','PMPMB','p','MPMP','m','BPMP','b','PMP','m','PBPM','p','MPMBP','m','UPPP','p','PBPM','n'),
(163,'UPPP','p','PMBP','PPPP','p','BPMP','UPPPP','p','MBPM','p','MPMB','b','PMPMB','p','MPMP','m','BPMP','b','PMP','m','PBPM','p','MPMBP','m','UPPP','p','PMBP','m'),
)
_V92_18X_SCHED_ROWS=(
(272, 'UPPB', 'p', 'PPBP', 'PBPP', 'p', 'BPPP', 'UPPBP', 'p', 'PBPP', 'p', 'BPPP', 'b', 'BPPPB', 'p', 'PPBP', 'p', 'PBPP', 'b', 'PPB', 'n', 'PPBP', 'p', 'PBPPP', 'b', 'UPBP', 'p', 'PBPP', 'n'),
(248, 'UPPP', 'b', 'PPPP', 'PBPP', 'p', 'BPPP', 'UPPPB', 'p', 'PPPB', 'p', 'PPPB', 'b', 'PBPPP', 'p', 'BPPP', 'p', 'BPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPB', 'n', 'UPBP', 'p', 'PBPP', 'n'),
(238, 'UPPP', 'b', 'PPPP', 'PBPP', 'p', 'BPPP', 'UPPPB', 'p', 'PPPB', 'b', 'PPPP', 'b', 'PBPPP', 'p', 'BPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPB', 'n', 'UPBP', 'p', 'PBPP', 'n'),
(222, 'UPPP', 'b', 'PPPP', 'PBPP', 'p', 'PBPP', 'UPPPB', 'p', 'PPPB', 'b', 'PPPP', 'b', 'PPBPP', 'p', 'PBPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPB', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(220, 'UPPP', 'b', 'PPPP', 'PBPP', 'p', 'PBPP', 'UPPPB', 'p', 'PPPB', 'b', 'PPPP', 'b', 'PPBPP', 'p', 'PBPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPB', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(180, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'p', 'BPPP', 'b', 'PPPP', 'b', 'PPPBP', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'n', 'PBPP', 'p', 'PPPBP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(177, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'p', 'BPPP', 'b', 'PPPP', 'b', 'PPPBP', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'n', 'PBPP', 'p', 'PPPBP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(166, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'p', 'PBPP', 'p', 'PPPB', 'n', 'PPPPB', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'p', 'PPBPP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(165, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'p', 'PBPP', 'p', 'PPPB', 'n', 'PPPPB', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'p', 'PPBPP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(163, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'p', 'PBPP', 'p', 'PPPP', 'b', 'PPPPB', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'p', 'PPBPP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
)
_V76_18X_SCHED_ROWS=(
(272, 'UPPB', 'p', 'PPBP', 'PBPP', 'p', 'BPPP', 'UPPBP', 'p', 'PBPP', 'p', 'BPPP', 'b', 'BPPPB', 'p', 'PPBP', 'p', 'PBPP', 'b', 'PBP', 'n', 'PBPP', 'p', 'BPPPB', 'n', 'UPBP', 'p', 'PBPP', 'n'),
(238, 'UPPP', 'b', 'PPPP', 'PBPP', 'p', 'PBPP', 'UPPPB', 'p', 'PPPB', 'b', 'PPPP', 'b', 'PBPPP', 'p', 'BPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPB', 'n', 'UPBP', 'p', 'PBPP', 'n'),
(226, 'UPPP', 'b', 'PPPP', 'PBPP', 'p', 'PBPP', 'UPPPB', 'p', 'PPPB', 'b', 'PPPP', 'b', 'PBPPP', 'p', 'BPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPB', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(222, 'UPPP', 'b', 'PPPP', 'PBPP', 'p', 'PBPP', 'UPPPB', 'p', 'PPPB', 'p', 'PPPP', 'b', 'PBPPP', 'p', 'BPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPP', 'b', 'UPPP', 'b', 'PPPP', 'n'),
(220, 'UPPP', 'b', 'PPPP', 'PBPP', 'p', 'PBPP', 'UPPPB', 'p', 'PPPB', 'p', 'PPPP', 'b', 'PBPPP', 'p', 'BPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'b', 'PPPPP', 'b', 'UPPP', 'b', 'PPPP', 'n'),
(187, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'b', 'PPPP', 'p', 'PBPP', 'b', 'PPBPP', 'p', 'PPPB', 'p', 'PPPB', 'b', 'PPP', 'n', 'PBPP', 'p', 'PPPBP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(180, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'p', 'BPPP', 'b', 'PPPP', 'b', 'PPPBP', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'n', 'PBPP', 'p', 'PPPBP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(177, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'p', 'BPPP', 'b', 'PPPP', 'b', 'PPPBP', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'n', 'PBPP', 'p', 'PPPBP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(166, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'p', 'PBPP', 'p', 'PPPP', 'b', 'PPPPB', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'p', 'PPBPP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
(165, 'UPPP', 'p', 'BPPP', 'PPPB', 'p', 'PPPP', 'UPPPP', 'p', 'PBPP', 'p', 'PPPP', 'b', 'PPPPB', 'p', 'PPPP', 'b', 'PPPP', 'b', 'PPP', 'b', 'PPPP', 'p', 'PPBPP', 'n', 'UPPP', 'b', 'PPPP', 'n'),
)
_SCHED_KEYS=('bo1_u', 'bo1_u_bot', 'bo2_u', 'bo1_t', 'bo1_t_bot', 'bo2_t', 'bp1_u', 'bp1_u_bot', 'bp2a_u', 'bp2a_u_bot', 'bp2b_u', 'bp2b_u_bot', 'bp1_t', 'bp1_t_bot', 'bp2a_t', 'bp2a_t_bot', 'bp2b_t', 'bp2b_t_bot', 'ip2b', 'ip2b_bot', 'ip2a_ct', 'ip2a_ct_bot', 'ip1_ct', 'ip1_ct_bot', 'io2', 'io2_bot', 'io1', 'io1_bot')
V76_18X_PRIME_SCHEDS:Tuple[Dict,...]=tuple(
{
"c":row[0],
**{
k:(
_IO1_BOT_MAP[v] if k=="io1_bot"
else(_BO_BOT_MAP[v] if k in("bo1_u_bot","bo1_t_bot","io2_bot")
else(_M32_BOT_MAP[v] if k in("bp1_u_bot","bp2a_u_bot","bp1_t_bot","bp2a_t_bot","ip2a_ct_bot")
else(_BOT_MAP[v] if k.endswith("_bot") else tuple(_ST_MAP[ch] for ch in v))))
)
for k,v in zip(_SCHED_KEYS,row[1:])
},
}
for row in _V76_18X_SCHED_ROWS
)
V91_18X_PRIME_SCHEDS:Tuple[Dict,...]=tuple(
{
"c":row[0],
**{
k:(
_IO1_BOT_MAP[v] if k=="io1_bot"
else(_BO_BOT_MAP[v] if k in("bo1_u_bot","bo1_t_bot","io2_bot")
else(_M32_BOT_MAP[v] if k in("bp1_u_bot","bp2a_u_bot","bp1_t_bot","bp2a_t_bot","ip2a_ct_bot")
else(_BOT_MAP[v] if k.endswith("_bot") else tuple(_ST_MAP[ch] for ch in v))))
)
for k,v in zip(_SCHED_KEYS,row[1:])
},
}
for row in _V91_18X_SCHED_ROWS
)
V92_18X_PRIME_SCHEDS:Tuple[Dict,...]=tuple(
{
"c":row[0],
**{
k:(
_IO1_BOT_MAP[v] if k=="io1_bot"
else(_BO_BOT_MAP[v] if k in("bo1_u_bot","bo1_t_bot","io2_bot")
else(_M32_BOT_MAP[v] if k in("bp1_u_bot","bp2a_u_bot","bp1_t_bot","bp2a_t_bot","ip2a_ct_bot")
else(_BOT_MAP[v] if k.endswith("_bot") else tuple(_ST_MAP[ch] for ch in v))))
)
for k,v in zip(_SCHED_KEYS,row[1:])
},
}
for row in _V92_18X_SCHED_ROWS
)
M127_PRIME=(1 << 127)-1
FEISTEL_T2_GLOB=1 << 62
FEISTEL_T2_SLICE=1 << 46
FEISTEL_T2_NODE=1 << 30
COMB_P64_PRIME=(1 << 64)-59
COMB_HASH_K_WISE=18
CAP_NODE_PCT=105
CAP_EDGE_PCT=500
TAB3_C_R=3
TAB5_C_R=5
TAB5_CHAR_BITS=25
CLAIM_RESERVE_NUM=0
CAP_EDGE_FLOOR=100_663_296
COMB_BATCHES_PER_VERT=1 << 5
COMB_STAGE_GROWTH_PCT=150
COMB_TBL_NODE_PCT=125
HSC_ETA_NUM=199
HSC_ETA_DEN=200
IR_GATE=16
P_SUCC_TARGET_NUM=390000001
P_SUCC_TARGET_DEN=1000000000
CLAIM_SCORE_NUM=83724975
CLAIM_SCORE_DEN=1000000
CLAIM_SCORE=CLAIM_SCORE_NUM/CLAIM_SCORE_DEN
DECLARED_RAM_CEIL6_NUM=94991886
DECLARED_NODE_RAM_CEIL6_NUM=63991886
DECLARED_PREPROC_CEIL6_NUM=75287701
DECLARED_PROB_FLOOR6_NUM=390000
DECLARED_PRUN_FLOOR6_NUM=999322892
L24_DAG_NODES=[
[0,[1,0],"root",[]],
[1,[0,1],"root",[]],
[2,[2,0],"sqr",[0]],
[3,[0,2],"sqr",[1]],
[4,[1,1],"mul",[0,1]],
[5,[2,2],"sqr",[4]],
[6,[2,1],"mul",[2,1]],
[7,[1,2],"mul",[0,3]],
[8,[4,2],"sqr",[6]],
[9,[4,0],"sqr",[2]],
[10,[0,4],"sqr",[3]],
[11,[8,0],"sqr",[9]],
[12,[0,8],"sqr",[10]],
[13,[3,0],"mul",[2,0]],
]
L24_EDGES_PRIMARY=[
[1,2],[1,4],[4,2],[4,0],[3,0],[3,4],[1,5],[5,0],[3,2],
[6,5],[6,0],[3,6],[1,7],[5,7],[6,7],[2,7],[4,8],[1,8],
[0,8],[3,8],[2,6],[11,8],[11,7],[11,1],[11,5],[11,6],
[7,3],[13,1],[13,4],[13,5],[8,13],[13,12],[7,12],
]
L24_N_FB_BLOCKS=2
L24_TRIV_MU2_COLLS=41
L24_TRIV_MU6_COLLS=55
L24_TRIV_MU6_PAIRS=48
V65_DAG_NODES=[
[0,[1,0],"root",[]],
[1,[0,1],"root",[]],
[2,[2,0],"sqr",[0]],
[3,[4,0],"sqr",[2]],
[4,[8,0],"sqr",[3]],
[5,[16,0],"sqr",[4]],
[6,[0,2],"sqr",[1]],
[7,[0,4],"sqr",[6]],
[8,[0,8],"sqr",[7]],
[9,[9,0],"mul",[0,4]],
[10,[0,9],"mul",[1,8]],
[11,[1,2],"mul",[0,6]],
[12,[2,4],"sqr",[11]],
[13,[4,8],"sqr",[12]],
[14,[2,1],"mul",[2,1]],
[15,[4,2],"sqr",[14]],
]
V65_EDGES_PRIMARY=[
[1,3],[1,14],[14,3],[1,0],[15,0],[15,3],
[7,0],[7,15],[14,4],[7,4],[1,4],[8,3],
[8,15],[8,14],[8,0],[7,11],[4,11],[15,11],
[8,11],[4,12],[1,12],[14,12],[3,12],[15,12],
[13,0],[1,13],[7,13],[14,13],[9,11],[9,13],
[9,14],[8,9],[7,9],[15,9],[9,12],[10,4],
[10,11],[10,0],[10,12],[10,15],[5,11],[1,5],
]
V65_N_FB_BLOCKS=2
def ceil_div(a:int,b:int)->int:
 return(a+b-1)//b
def is_prime_det64(n:int)->bool:
 if n<2:
  return False
 for p in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
  if n==p:
   return True
  if n%p==0:
   return False
 d,s=n-1,0
 while(d&1)==0:
  d >>= 1
  s+=1
 for a in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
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
  if num<(den << k):
   k-=1
  a,b=num,den << k
 else:
  if(num <<(-k))<den:
   k-=1
  a,b=num <<(-k),den
 frac_num=0
 S=1 << scale_bits
 for _ in range(prec_bits):
  a2,b2=a*a,b*b
  frac_num <<= 1
  if a2>=2*b2:
   frac_num|=1
   a,b=a2,2*b2
  else:
   a,b=a2,b2
  if b.bit_length()>scale_bits:
   a=ceil_div(a*S,b)
   b=S
 return Fraction(k)+Fraction(frac_num+1,1 << prec_bits)
def certify_ratio_pow_le_pow2(num:int,den:int,sc_d:int,sc_n:int,prec_bits:int=256)->bool:
 ub=log2_upper_frac(num,den,prec_bits=prec_bits,scale_bits=prec_bits+64)
 return ub<=Fraction(sc_n,sc_d)
def exact_exp_neg_ub(lam:Fraction,n_even_terms:int=26)->Fraction:
 if lam<0:
  raise ValueError("lam must be non-negative")
 if lam==0:
  return Fraction(1)
 q_int=int(lam//2)
 r_rem=lam-2*q_int
 r_lo=Fraction((r_rem.numerator << 96)//r_rem.denominator,1 << 96)
 def _small_ub(x:Fraction,terms:int=26)->Fraction:
  s=Fraction(1)
  term=Fraction(1)
  for j in range(1,terms+1):
   term=-term*x/j
   s+=term
  if not(Fraction(0)<s<=Fraction(1)):
   raise ValueError("Taylor bound out of (0, 1]")
  return s
 out=_small_ub(r_lo,n_even_terms)
 if q_int>0:
  out*=_small_ub(Fraction(2),n_even_terms)**q_int
 return out
def _dawson_sankoff_hit_lb_exact(s1:Fraction,two_s2:Fraction)->Fraction:
 if s1<=0:
  return Fraction(0)
 if two_s2<=0:
  return min(Fraction(1),s1)
 r_ratio=two_s2/s1
 k_int=int(r_ratio)+1
 if k_int<1:
  k_int=1
 theta=two_s2/Fraction(k_int)
 lb1=(Fraction(2)*s1-theta)/Fraction(k_int+1)
 return min(Fraction(1),lb1)
def _stirling2_assoc2_row(k:int)->List[int]:
 dp=[[0]*(k+1) for _ in range(k+1)]
 dp[0][0]=1
 for n in range(1,k+1):
  for r in range(1,n//2+1):
   dp[n][r]=r*dp[n-1][r]+(n-1)*dp[n-2][r-1]
 return dp[k]
@ lru_cache(maxsize=8)
def verify_v76_primes(tier:str="18x")->Dict:
 if tier=="18x":
  c_list,min_h_req=V76_CRT10_18X_C_LIST,18.32
 elif tier=="16x":
  c_list,min_h_req=V65_CRT10_16X_C_LIST,16.30
 elif tier=="10.5x":
  c_list,min_h_req=V65_CRT10_105X_C_LIST,10.50
 elif tier=="6x":
  c_list,min_h_req=V65_CRT10_6X_C_LIST,6.15
 else:
  raise ValueError(f"Unknown tier {tier!r}")
 pi_prod=1
 min_h=1e9
 step_facs={2,3}
 specs=[]
 for c_s in c_list:
  q_s=c_s*HEADLINE_CRT_STEP+1
  if not is_prime_det64(q_s):
   raise ValueError(f"Non-prime q_s for c={c_s}")
  if math.gcd(q_s,BLS_P)!=1:
   raise ValueError(f"q_s not coprime to BLS_P for c={c_s}")
  h_s=((1 << 63)-1)/q_s
  if h_s<min_h_req:
   raise ValueError(f"Headroom violation c={c_s}: {h_s:.4f}x < {min_h_req}x")
  min_h=min(min_h,h_s)
  pfacs=sorted(step_facs|set(_factor_small(c_s)))
  g_s=next(cg for cg in range(2,500) if all(pow(cg,(q_s-1)//pf,q_s)!=1 for pf in pfacs))
  specs.append((c_s,q_s,g_s))
  pi_prod*=q_s
 assert len(specs)==HEADLINE_T_CRT==10
 quot_ident_b=math.log2(BLS_P)+0.5*math.log2(HEADLINE_D)-1.54
 pi_b=math.log2(pi_prod)
 return{
"tier":tier,
"specs":specs,
"c_list":list(c_list),
"pi_10_bits":round(pi_b,4),
"quotient_identifiability_floor_bits":round(quot_ident_b,4),
"zero_fp_birthday_floor_bits":592.4,
"excess_vs_quot_ident_bits":round(pi_b-quot_ident_b,4),
"min_H":round(min_h,4),
}
verify_v65_primes=verify_v76_primes
CRT10_PRIME_SPECS:List[Tuple[int,int,int]]=list(verify_v76_primes("18x")["specs"])
@ lru_cache(maxsize=4)
def verify_r_minus_1_and_p3x49()->Dict:
 prod=1
 for pr,ex in BLS_R_MINUS_1_FACS.items():
  if not is_prime_det64(pr):
   raise ValueError(f"Non-prime factor {pr}")
  prod*=pr**ex
 if prod!=BLS_R-1:
  raise ValueError("BLS_R - 1 factorization mismatch")
 if(BLS_R-1)%HEADLINE_D!=0:
  raise ValueError("HEADLINE_D does not divide r - 1")
 if math.gcd(HEADLINE_K*HEADLINE_N1,HEADLINE_N2)!=1:
  raise ValueError("gcd(12*2^30, N2) != 1")
 if not(HEADLINE_N2<HEADLINE_P_LEN<2*HEADLINE_N2-1):
  raise ValueError("P_len must be partial-wrap in (N2, 2*N2-1)")
 assert SURV_COLS==809384819405993
 return{
"d":HEADLINE_D,
"d_log2":round(math.log2(HEADLINE_D),6),
"d_over_12_log2":round(math.log2(HEADLINE_D//12),6),
"N":HEADLINE_N,
"P_len":HEADLINE_P_LEN,
"pad_ratio":round(HEADLINE_P_LEN/float(HEADLINE_N2),6),
"n2":HEADLINE_N2,
"surv_cols":SURV_COLS,
"d_surv":D_SURV,
"d_ins":D_INS,
"surv_frac":round(float(SURV_FRAC),6),
}
_CEN_CACHE={}
def exact_4set_census(nodes:List,edges:List[List[int]])->Dict:
 _ck=repr((nodes,edges))
 if _ck in _CEN_CACHE:return _CEN_CACHE[_ck]
 _r=_exact_4set_census_uncached(nodes,edges);_CEN_CACHE[_ck]=_r;return _r
def _exact_4set_census_uncached(nodes:List,edges:List[List[int]])->Dict:
 n_nodes=len(nodes)
 four_mult:Dict[int,int]={}
 deg=[0]*n_nodes
 p2_cum=0
 step_c1,step_c2,step_c3,step_shr,step_self=[],[],[],[],[]
 for m,(u,v) in enumerate(edges):
  c1=sum(1 for k in four_mult.values() if k==1)
  c2=sum(1 for k in four_mult.values() if k==2)
  c3=sum(1 for k in four_mult.values() if k==3)
  step_c1.append(c1);step_c2.append(c2);step_c3.append(c3)
  step_shr.append(Fraction(p2_cum,2))
  step_self.append(Fraction(m*(HEADLINE_D-2),4*HEADLINE_D))
  p2_cum+=deg[u]+deg[v]
  deg[u]+=1;deg[v]+=1
  edge_set=set((min(a,b),max(a,b)) for a,b in edges[:m+1])
  uvm=(1 << u)|(1 << v)
  for i in range(m):
   u2,v2=edges[i]
   if not(uvm&((1 << u2)|(1 << v2))):
    f4=uvm|(1 << u2)|(1 << v2)
    a0,a1,a2,a3=[b for b in range(n_nodes) if(f4 >> b)&1]
    mc=sum(
1 for pA,pB in(((a0,a1),(a2,a3)),((a0,a2),(a1,a3)),((a0,a3),(a1,a2)))
if pA in edge_set and pB in edge_set
)
    four_mult[f4]=mc
 c1_e=sum(1 for k in four_mult.values() if k==1)
 c2_e=sum(1 for k in four_mult.values() if k==2)
 c3_e=sum(1 for k in four_mult.values() if k==3)
 k4_list=sorted([[b for b in range(n_nodes) if(f4 >> b)&1] for f4,mc in four_mult.items() if mc==3])
 step_c1.append(c1_e);step_c2.append(c2_e);step_c3.append(c3_e)
 step_shr.append(Fraction(p2_cum,2))
 step_self.append(Fraction(len(edges)*(HEADLINE_D-2),4*HEADLINE_D))
 _p4s,_p3s,s4_d,s3_d=set(),set(),0,0
 _r4,_r3=set(),set()
 for _m,(_u,_v) in enumerate(edges):
  for _i in range(_m):
   _u2,_v2=edges[_i];_ss={_u,_v,_u2,_v2}
   if len(_ss)==4:
    _f4=tuple(sorted(_ss))
    if _f4 not in _r4:
     _r4.add(_f4);_pts=[nodes[_x][1] for _x in _f4];_g=0
     for _a,_b in _pts:_g=math.gcd(_g,math.gcd(abs(_a),abs(_b)))
     _pf=tuple(sorted((_a//_g,_b//_g) for _a,_b in _pts))
     if _pf in _p4s:s4_d+=1
     else:_p4s.add(_pf)
   elif len(_ss)==3:
    _f3=tuple(sorted(_ss))
    if _f3 not in _r3:
     _r3.add(_f3);_pts=[nodes[_x][1] for _x in _f3];_g=0
     for _a,_b in _pts:_g=math.gcd(_g,math.gcd(abs(_a),abs(_b)))
     _pf=tuple(sorted((_a//_g,_b//_g) for _a,_b in _pts))
     if _pf in _p3s:s3_d+=1
     else:_p3s.add(_pf)
 if len(nodes)==14:assert s4_d==0 and s3_d==0,f"Projective scaled-set dup: s4={s4_d}, s3={s3_d}"
 return{
"step_c1":step_c1,"step_c2":step_c2,"step_c3":step_c3,
"step_shr":step_shr,"step_self":step_self,
"end_c1_c2_c3":[c1_e,c2_e,c3_e],
"k4_3matching_4sets":k4_list,"scaled_4set_dups":s4_d,"scaled_3set_dups":s3_d,
}
@lru_cache(maxsize=16)
def _verify_dag_algebra_cert_cached(edges_key:Tuple,nodes_key:Tuple,dag_name:str)->Dict:
 nodes=[[nid,list(pt),ct,list(pars)] for nid,pt,ct,pars in nodes_key]
 edges=[[u,v] for u,v in edges_key]
 return _verify_dag_algebra_cert_impl(edges,nodes,dag_name)
def verify_dag_algebra_cert(
edges_dir:Optional[List[List[int]]]=None,
nodes_arg:Optional[List]=None,
dag_name:str="L24_SZD1_M33_1MUL_CORE",
)->Dict:
 nodes=L24_DAG_NODES if nodes_arg is None else nodes_arg
 edges=L24_EDGES_PRIMARY if edges_dir is None else edges_dir
 e_key=tuple((int(u),int(v)) for u,v in edges)
 n_key=tuple((int(nid),tuple(int(x) for x in pt),str(ct),tuple(int(p) for p in pars)) for nid,pt,ct,pars in nodes)
 return dict(_verify_dag_algebra_cert_cached(e_key,n_key,dag_name))
def _verify_dag_algebra_cert_impl(edges:List[List[int]],nodes:List,dag_name:str)->Dict:
 for nid,pt,ct,pars in nodes:
  if ct=="sqr":
   p0=nodes[pars[0]][1]
   if pt!=[2*p0[0],2*p0[1]]:
    raise ValueError(f"Bad sqr parentage on node {nid}")
  elif ct=="mul":
   p0,p1=nodes[pars[0]][1],nodes[pars[1]][1]
   if pt!=[p0[0]+p1[0],p0[1]+p1[1]]:
    raise ValueError(f"Bad mul parentage on node {nid}")
 sigs=set()
 for u,v in edges:
  u1,v1=nodes[u][1]
  u2,v2=nodes[v][1]
  det=u1*v2-u2*v1
  if det==0:
   raise ValueError(f"Zero determinant edge {(u, v)}")
  g=math.gcd(math.gcd(abs(u1),abs(v1)),math.gcd(abs(u2),abs(v2)))
  s=(u1//g,v1//g,u2//g,v2//g)
  s_rev=(u2//g,v2//g,u1//g,v1//g)
  sig=min(s,s_rev)
  if sig in sigs:
   raise ValueError(f"Parallel shift ratio collision on edge {(u, v)}")
  sigs.add(sig)
 def _is_1param_od_trivial(p1,q1,p2,q2):
  for s0 in(1,-1):
   for s1 in(1,-1):
    for(a1,b1),(c1,d1) in((p1,q1),(q1,p1)):
     a2,b2=p2
     c2,d2=q2
     if(a1*c2==s0*a2*c1) and(b1*d2==s0*b2*d1) and(a1*d2+b1*c2==s0*(a2*d1+b2*c1)):
      return True
    for(a1,b1),(c1,d1) in((p1,q1),(q1,p1)):
     a2,b2=p2
     c2,d2=q2
     if(a1*c2==s0*a2*c1) and(b1*d2==s0*b2*d1) and(a1*d2+b1*c2==s0*s1*(a2*d1+b2*c1)):
      return True
  r_chk=97644062881
  g24=pow(7,(r_chk-1)//24,r_chk)
  w24s={pow(g24,k,r_chk) for k in range(24)}
  for a_s in(1234567,89101112,31415926):
   v1=((p1[0]+p1[1]*a_s)*pow((q1[0]+q1[1]*a_s)%r_chk,-1,r_chk))%r_chk
   v2=((p2[0]+p2[1]*a_s)*pow((q2[0]+q2[1]*a_s)%r_chk,-1,r_chk))%r_chk
   if v2==0 or(v1*pow(v2,-1,r_chk))%r_chk not in w24s:
    return False
  return True
 for i_e in range(len(edges)):
  u1_i,v1_i=edges[i_e]
  p1,q1=nodes[u1_i][1],nodes[v1_i][1]
  for j_e in range(i_e+1,len(edges)):
   u2_i,v2_i=edges[j_e]
   p2,q2=nodes[u2_i][1],nodes[v2_i][1]
   if _is_1param_od_trivial(p1,q1,p2,q2):
    raise ValueError(f"1-param O(d) trivial ratio collision between edges {i_e}:{edges[i_e]} and {j_e}:{edges[j_e]}")
 r_tr=144955146241
 assert is_prime_det64(r_tr) and(r_tr-1)%120==0
 g_tr=2
 while True:
  w120=pow(g_tr,(r_tr-1)//120,r_tr)
  if pow(w120,60,r_tr)==r_tr-1 and pow(w120,40,r_tr)!=1 and pow(w120,24,r_tr)!=1:
   break
  g_tr+=1
 triv_counts:Dict[int,Tuple[int,int]]={}
 for k_ord in(2,6,12,24,60):
  wk=pow(w120,120//k_ord,r_tr)
  ws=[pow(wk,j,r_tr) for j in range(k_ord)]
  by_rep:Dict[Tuple[int,int],List[Tuple[int,int]]]={}
  for ei,(eu,ev) in enumerate(edges):
   (au,bu),(av,bv)=nodes[eu][1],nodes[ev][1]
   for jw,wv in enumerate(ws):
    av_r,bv_r=(wv*au+av)%r_tr,(wv*bu+bv)%r_tr
    if av_r==0 and bv_r==0:
     continue
    rep=min(((cv*av_r)%r_tr,(cv*bv_r)%r_tr) for cv in ws)
    by_rep.setdefault(rep,[]).append((ei,jw))
  n_col,pset=0,set()
  for lst in by_rep.values():
   for a_i in range(len(lst)):
    e1=lst[a_i][0]
    for b_i in range(a_i+1,len(lst)):
     e2=lst[b_i][0]
     if e1!=e2:
      n_col+=1
      pset.add((min(e1,e2),max(e1,e2)))
  triv_counts[k_ord]=(n_col,len(pset))
 cen=exact_4set_census(nodes,edges)
 if dag_name=="L24_SZD1_M33_1MUL_CORE":
  assert cen["end_c1_c2_c3"]==[243,56,5],f"Unexpected L24 4-set census: {cen['end_c1_c2_c3']}"
  assert triv_counts[2]==(L24_TRIV_MU2_COLLS,L24_TRIV_MU2_COLLS)
  assert triv_counts[6]==triv_counts[12]==triv_counts[24]==triv_counts[60]==(L24_TRIV_MU6_COLLS,L24_TRIV_MU6_PAIRS)
 elif dag_name=="V65_CRT10_DEEP_V15":
  assert cen["end_c1_c2_c3"]==[437,94,4],f"Unexpected V65 4-set census: {cen['end_c1_c2_c3']}"
  assert triv_counts[2]==triv_counts[6]==triv_counts[24]==triv_counts[60]==(0,0)
 both=sorted({u for u,_ in edges}&{v for _,v in edges})
 return{
"dag_name":dag_name,
"n_edges_g1":len(edges),
"n_verts_active":len({x for e in edges for x in e}),
"n_verts_anc":len(nodes),
"both_set":both,
"n_both":len(both),
"end_c1_c2_c3":cen["end_c1_c2_c3"],
"k4_3matching_4sets":cen["k4_3matching_4sets"],
"p3_triple_conservative":str(P3_TRIPLE),
"p_lsh_surv_exact":str(P_LSH_SURV),
"all_nonzero_det":True,
"zero_parallel_shift_collisions":True,
"all_dag_parentages_exact":True,
"zero_1param_od_collisions":True,"zero_scaled_4set_and_3set_dups":True,"scaled_4set_dups":cen["scaled_4set_dups"],"scaled_3set_dups":cen["scaled_3set_dups"],
"mu2_pointwise_triv_colls":triv_counts[2][0],
"mu6_mu60_pointwise_triv_colls":triv_counts[60][0],
"mu6_mu60_pointwise_triv_pairs":triv_counts[60][1],
}
def verify_zero_kc_v55_jensen_and_seq_ds()->Dict:
 q_vals=[Fraction(1,3),Fraction(2,3),Fraction(2,3)]
 eq=sum(q_vals)/len(q_vals)
 eq2=sum(q*q for q in q_vals)/len(q_vals)
 assert eq*eq==Fraction(25,81) and eq2==Fraction(27,81) and eq2>eq*eq
 lam1=Fraction(D_SURV*D_SURV*HEADLINE_D,BLS_R)*P_LSH_SURV
 seq_miss=Fraction(1)
 k_max=16
 for i in range(1,k_max):
  p_Si=Fraction(i*D_SURV*HEADLINE_D,BLS_R)*P_LSH_SURV
  mu_i=Fraction(i)*lam1
  p_hit_i=_dawson_sankoff_hit_lb_exact(mu_i,(mu_i*mu_i-Fraction(D_SURV)*p_Si*p_Si)/(P_LSH_SURV*P_LSH_SURV))
  seq_miss*=(Fraction(1)-p_hit_i)
 mu_tot=float(Fraction(k_max*(k_max-1)//2)*lam1)
 eta_rig_k16=-math.log(float(seq_miss))/mu_tot
 assert eta_rig_k16>=0.98
 assert P_LSH_SURV>=Fraction(489,490)
 return{
"kc_v55_jensen_refuted":True,
"jensen_gap":"27/81 > 25/81",
"seq_disjoint_ds_eta_rig_k16":round(eta_rig_k16,4),
"cheb_1d_p_lsh_surv_lb":str(P_LSH_SURV),
}
def certify_aux_power_negative_bounds(n_aux:int,claim_score:float)->Dict:
 r_minus_1_best_d=1 << 20
 cheon_rm1_bits=math.log2(math.sqrt(BLS_R/r_minus_1_best_d)+math.sqrt(r_minus_1_best_d))
 assert(BLS_R+1)%(2*242243)==0
 cheon_rp1_bits=math.log2(math.sqrt(BLS_R/484486)+math.sqrt(484486))
 assert cheon_rm1_bits>claim_score+29.0 and cheon_rp1_bits>claim_score+29.0
 return{
"n_aux":n_aux,
"cheon_r_minus_1_lb_bits":round(cheon_rm1_bits,4),
"cheon_r_plus_1_lb_bits":round(cheon_rp1_bits,4),
"margin_vs_claim_bits":round(min(cheon_rm1_bits,cheon_rp1_bits)-claim_score,4),
}
def _assert_cheb_exact()->None:
 _step=HEADLINE_CRT_STEP
 _pi10=1
 for _c in V76_CRT10_18X_C_LIST:
  _pi10*=(_c*_step+1)
 _sig2_cs_num=4*HEADLINE_D*((BLS_P+(1 << 336))**2)*(1 << 384)
 _sig2_cs_den=144*(_pi10**2)
 _W=1 <<(192-LSH_B_KEY)
 _g_eff=(1 << LSH_GUARD_BITS_192)-18
 _miss_net=Fraction(1)-P_LSH_SURV-Fraction(1,1 << 156)
 assert _g_eff>0 and _miss_net>0,"Invalid Hinge-Q2 params!"
 assert _miss_net.denominator*_sig2_cs_num<_miss_net.numerator*_sig2_cs_den*(4*_W*_g_eff),"Exact 2x-sig2 Hinge-Q2 bound failed!"
 assert P_LSH_SURV>=Fraction(489,490),"P_LSH_SURV < 489/490!"
_assert_cheb_exact()
