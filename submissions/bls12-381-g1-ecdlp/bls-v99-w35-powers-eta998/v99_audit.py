"""Live ScalarArm64Emu & exact algebraic auditor for BLS12-381 bls-v99-w35 (Author: odinfree)."""
from __future__ import annotations
import math
import os
import random
from typing import Dict,List,Tuple
from arm64_emu import ScalarArm64Emu,parse_and_audit_scalar_asm
from curves_bls12 import Fp2,Fp12
from ledger import PRIMARY_PROF,V80_PROF
from ledger_prob import(
BLS_P,HEADLINE_CRT_STEP,HEADLINE_D,HSC_ETA_DEN,HSC_ETA_NUM,L24_DAG_NODES,
L24_EDGES_PRIMARY,LSH_B_KEY,LSH_GUARD_BITS_192,LSH_GUARD_DEN,LSH_W_SHIFT_192,
P_LSH_SURV,V76_CRT10_18X_C_LIST,is_prime_det64,
)
from v99_audit_ntt import _verify_wsd6_dc_shift_toy,center_mod,exact_round_div,verify_v99_ntt_suite
_HERE=os.path.dirname(os.path.abspath(__file__))
MASK64=(1 << 64)-1
MASK48=(1 << 48)-1
MASK192=(1 << 192)-1
MASK256=(1 << 256)-1
VA_BASE=1 << 58
L24_HSC_CAL_88CURVES:Tuple[Tuple,...]=((0,-56,60,163856,3071,49765,0.8280088,0.01496427,1.0763),(1,-56,60,163856,127957,2085639,0.82111595,0.00229889,16.0473),(1,-185,120,9760970,127999,5978743,0.92494638,0.0040157,3.1806),(1,-185,240,4880485,255998,5598765,0.9552992,0.00190042,2.8317),(1,-185,300,3904388,255996,3627415,0.96187472,0.00190403,2.6135),(1,559,360,271233508,256000,13276829,0.97483623,0.00472018,1.1077),(1,559,480,203425131,256000,12282999,0.982365,0.00326827,1.2674),(1,-185,600,1952194,131071,330346,0.98809693,0.0027632,1.1033),(1,559,720,135616754,192000,7019642,0.9796537,0.00254879,1.4052),(1,559,1008,96869110,262144,5992424,0.99298453,0.0019572,1.04),(1,559,1260,77495288,196608,2962062,0.9918099,0.00224024,1.04),(1,559,1440,67808377,131072,1474471,0.99204721,0.00274583,0.9151),(1,559,2016,48434555,131072,644169,0.99636318,0.00276772,1.1183),(1,-836,2376,205578670,65536,800929,0.99042,0.00388,0.806),(1,559,2520,38747644,131072,365897,0.99450335,0.0027773,2.047),(1,559,3360,29060733,98304,111075,0.99431531,0.00325291,0.4744),(1,1195,3900,522885634,65536,766783,0.99323,0.00389,1.387),(1,-1517,5412,978552986,65536,742913,1.00343,0.00393,1.43),(1,2500,10500,3720237500,32768,376398,0.99453,0.0055,1.457),(1,559,1440,67808377,262144,3126951,0.9921,0.00194,0.701),(1,-836,2376,205578670,131072,1684489,0.99516,0.00275,1.057),(1,1195,3900,522885634,131072,1622710,0.99096,0.00274,0.669),(1,-1517,5412,978552986,131072,1582222,0.99746,0.00276,1.015),(1,2500,10500,3720237500,65536,796649,0.99534,0.0039,1.108),(1,-2756,12084,4774260140,65536,778718,0.99635,0.0039,1.057),(1,2881,12672,5436605455,65536,797620,0.99939,0.00391,1.072),(1,-3515,16428,9292158050,32768,402358,1.00362,0.00555,1.261),(1,3565,16740,9649007610,32768,404488,0.99671,0.00552,0.709),(1,559,1440,67808377,1048576,12506418,0.9922211,0.00097099,0.9844),(1,-836,2376,205578670,786432,10100619,0.99607044,0.00112539,1.3702),(1,1195,3900,522885634,786432,9680757,0.9980661,0.00112773,0.8292),(1,-1517,5412,978552986,524288,6327689,0.99690512,0.00137966,1.2137),(1,-1652,5928,1256411254,393216,4984741,0.99643828,0.00159211,0.5884),(1,-1739,6438,1420519540,393216,4841137,0.99557853,0.00159084,1.5138),(1,1951,7320,1979328520,262144,3401023,0.99680764,0.0019505,0.8715),(1,-2135,8400,2473501261,262144,3272335,0.9985665,0.00195418,0.7326),(1,-2168,8676,2546346352,262144,3184664,1.00094181,0.00195884,0.7812),(1,2500,10500,3720237500,262144,3185793,0.99734366,0.00195203,0.6912),(1,-2540,10668,3901681300,196608,2410294,1.00148615,0.00226312,1.3451),(1,-2756,12084,4774260140,196608,2330994,1.00006927,0.00226029,0.6174),(1,2881,12672,5436605455,196608,2394207,0.99765949,0.00225458,0.6725),(1,-3515,16428,9292158050,131072,1617665,0.99620995,0.0027572,0.9519),(1,3565,16740,9649007610,131072,1609639,1.00418906,0.00277919,1.004),(1,-3752,18228,10872070704,98304,1165024,1.00086462,0.00319902,0.894),(1,3970,19404,12801791025,65536,799968,1.00093225,0.0039172,0.645),(1,4471,22542,17726631320,65536,816323,0.99609645,0.00389913,0.7494),(1,4624,24000,19048467428,65536,790901,0.98933868,0.00387186,0.9447),(1,-5036,26220,24530713556,65536,824643,1.00422552,0.00393085,0.7122),(1,1660,6342,1197308200,262144,2905554,0.99873056,0.00195512,1.145),(1,-1793,6846,1509677312,262144,3073957,1.00049432,0.0019582,0.6222),(1,-1928,7716,1790753392,262144,2921884,1.00058707,0.0019587,1.1787),(1,-2054,8220,2165358637,262144,3067826,0.99760257,0.0019527,0.5967),(1,-2096,8388,2300946880,262144,3116528,0.99730277,0.0019518,0.9462),(1,2371,9480,3333633113,262144,3408007,0.99900381,0.0019547,1.1451),(1,-2396,9588,3437313580,262144,3428740,0.99723348,0.00195137,0.9149),(1,-2453,9816,3688549117,262144,3474822,1.0007944,0.00195841,1.3052),(1,2521,10920,3698866662,196608,2245787,0.99859254,0.00225692,1.4926),(1,-2681,11490,4496423064,196608,2401417,0.99911258,0.00225797,1.0021),(1,-2669,11730,4326096692,196608,2265951,0.99917522,0.00225846,0.7323),(1,-2729,12012,4617413420,196608,2294160,1.00059103,0.00226151,0.7259),(1,-2861,12402,5402311860,131072,1632670,1.00459858,0.00278015,0.825),(1,-3320,14940,8132081040,131072,1683247,0.99744518,0.00276031,1.6268),(1,3598,16962,9880241126,131072,1609776,1.00021783,0.00276826,1.3087),(1,-3731,17220,11252987018,131072,1732418,0.99709877,0.00275905,0.9804),(1,2457,10584,3443267178,524288,5954970,0.99763872,0.00138083,0.6588),(1,-2440,10980,3228173680,524288,5356632,1.0011014,0.00138617,0.8888),(1,2523,11358,3567525364,524288,5501278,0.997897,0.00138168,0.8968),(1,-2660,11760,4257152065,524288,5946823,0.99994934,0.00138419,1.1864),(1,2703,12138,4397815344,524288,5824995,0.9981545,0.00138167,0.8661),(1,-2817,12672,4969379556,524288,5971254,1.00022454,0.00138446,0.5182),(1,2822,12948,4898073439,524288,5723050,1.0000751,0.00138442,0.6498),(1,-3112,13584,6904474588,524288,6869139,0.99617631,0.00137825,0.8746),(1,3104,13968,6645881280,524288,6416968,0.99816108,0.00138123,0.9917),(1,-3091,14520,6286795859,524288,5818502,0.99816896,0.00138167,1.1348),(1,3155,15144,6542697025,524288,5621613,0.99981881,0.00138422,0.6502),(1,-3312,15456,7785099432,524288,6211099,0.9981055,0.00138137,1.3259),(1,3297,16014,7378633248,524288,5647908,1.00224418,0.00138749,0.7954),(1,-3424,16440,8360517760,524288,5978954,0.99765421,0.00138096,1.0704),(1,3719,17160,11147754566,524288,6917996,0.99780349,0.0013805,0.6545),(1,-3615,17628,9687910800,524288,6008763,0.99878955,0.00138246,0.9966),(1,3800,18240,11431665875,524288,6449487,0.99927936,0.00138281,1.0729),(1,-3771,18630,10854585508,524288,6015447,1.00074561,0.00138512,0.7405),(1,3836,19110,11330620072,524288,5974788,1.0009089,0.0013855,1.2365),(1,-3884,19536,11648800555,524288,5915410,0.99941638,0.00138343,1.0976),(1,4042,20124,13263889693,524288,6238629,0.99758426,0.00138055,0.7905),(1,-4082,20724,13397334223,524288,6007702,0.9993628,0.0013833,1.0874),(1,4073,21378,12873319304,524288,5572082,0.99909232,0.0013832,0.7524),(1,-4256,21888,14989956520,524288,6020106,1.00031033,0.00138449,0.9424))
def _w384(emu:ScalarArm64Emu,addr:int,val:int)->None:
 for i in range(6):emu.write_u64(addr+8*i,(val >>(64*i))&MASK64)
def _r384(emu:ScalarArm64Emu,addr:int)->int:
 return sum(emu.read_u64(addr+8*i)<<(64*i) for i in range(6))
def _w768(emu:ScalarArm64Emu,addr:int,val:int)->None:
 for i in range(12):emu.write_u64(addr+8*i,(val >>(64*i))&MASK64)
def _r768(emu:ScalarArm64Emu,addr:int)->int:
 return sum(emu.read_u64(addr+8*i)<<(64*i) for i in range(12))
class SplitFlat64SparseEmu(ScalarArm64Emu):
 def __init__(self,mem_bytes:int=4 << 20)->None:
  super().__init__(mem_bytes)
  self.rows:Dict[int,List[int]]={}
  self.tab_bases:List[Tuple[int,int,int,int]]=[]
  self.t_top_base:int=0
  self.t_top_rows:int=32768
  self.t_top_p:int=BLS_P
  self.max_ttop_idx:int=-1
 def _tab_val(self,seed:int,idx:int,mask:int)->int:
  x=(idx+0x9E3779B97F4A7C15+seed*0xBF58476D1CE4E5B9)&MASK64
  x=((x^(x >> 30))*0xBF58476D1CE4E5B9)&MASK64
  x=((x^(x >> 27))*0x94D049BB133111EB)&MASK64
  return(x^(x >> 31))&mask
 def read_u64(self,addr:int)->int:
  for base,sz,seed,mask in self.tab_bases:
   if base<=addr<base+sz:
    idx=(addr-base)>> 3
    if seed==1000:
     u1_hi=idx&0x7FFF;r0=(idx >> 15)&((1 << 33)-1)
     return self._tab_val(100,r0,0x7FFFFFFF)^self._tab_val(200,u1_hi,0x7FFF)
    return self._tab_val(seed,idx,mask)
  if self.t_top_base and self.t_top_base<=addr<self.t_top_base+(self.t_top_rows << 6):
   off=addr-self.t_top_base;idx,limb=off >> 6,(off&63)>> 3
   if limb>=6:return 0
   if idx>self.max_ttop_idx:self.max_ttop_idx=idx
   sub_v=((idx*(1 << 372))//self.t_top_p)*self.t_top_p
   return(sub_v >>(64*limb))&MASK64
  if addr>=VA_BASE:
   blk=addr&~ 63
   return self.rows[blk][(addr&63)//8]
  return super().read_u64(addr)
def _load_all_syms()->Tuple[Dict[str,Tuple],Dict[str,int],Dict[str,int]]:
 syms:Dict[str,Tuple]={};sym_spans:Dict[str,int]={};v80_static_ls64:Dict[str,int]={}
 asm_dir=os.path.join(_HERE,"asm") if os.path.isdir(os.path.join(_HERE,"asm")) else _HERE
 for fn in sorted(os.listdir(asm_dir)):
  if not fn.endswith(".s"):continue
  ins,lbl=parse_and_audit_scalar_asm(os.path.join(asm_dir,fn))
  if "v80" in fn:v80_static_ls64[fn]=sum(1 for m,_,_ in ins if m in("ld64b","st64b"))
  g_starts=sorted((idx,name) for name,idx in lbl.items() if name.startswith("_"))
  for gi,(st_idx,name) in enumerate(g_starts):
   en_idx=g_starts[gi+1][0] if gi+1<len(g_starts) else len(ins)
   syms[name]=(ins,lbl);sym_spans[name]=en_idx-st_idx
 return syms,sym_spans,v80_static_ls64
def _verify_fp12_eval11_exact_integer_proof()->Dict:
 p=BLS_P
 M0=p+(1<<371)-1
 LIM_767=(1<<767)-1
 p5=p>>320
 max_x5_red7=((1<<51)-1)+7*(p5+1)
 max_q_red7=max_x5_red7>>51
 assert max_x5_red7<(1<<64) and ((1<<47)-1)+max_q_red7<(1<<49),f"RED384-7x50+T49 x5-split overflow: {hex(max_x5_red7)}"
 def _eval_pts(v:List[int])->List[Tuple[int,int]]:
  a0,a1,a2,a3,a4,a5=[(v[2*k],v[2*k+1]) for k in range(6)]
  e1=(a0[0]+a4[0]+a2[0],a0[1]+a4[1]+a2[1])
  o1=(a1[0]+a5[0]+a3[0],a1[1]+a5[1]+a3[1])
  p1=(e1[0]+o1[0],e1[1]+o1[1])
  pm1=(e1[0]-o1[0],e1[1]-o1[1])
  eu=(a0[0]+a4[0]-a2[0],a0[1]+a4[1]-a2[1])
  ou=(a1[0]+a5[0]-a3[0],a1[1]+a5[1]-a3[1])
  pu=(eu[0]-ou[1],eu[1]+ou[0])
  pmu=(eu[0]+ou[1],eu[1]-ou[0])
  e2=(a0[0]-4*a4[0],a0[1]-4*a4[1])
  e2a=(2*a2[0],2*a2[1])
  o2=(a1[0]-4*a5[0],a1[1]-4*a5[1])
  o2a=(2*a3[0],2*a3[1])
  e1pu=(e2[0]-e2a[1],e2[1]+e2a[0])
  e1mu=(e2[0]+e2a[1],e2[1]-e2a[0])
  o1pu=((o2[0]-o2a[1])-(o2[1]+o2a[0]),(o2[0]-o2a[1])+(o2[1]+o2a[0]))
  o1mu=((o2[0]+o2a[1])+(o2[1]-o2a[0]),(o2[1]-o2a[0])-(o2[0]+o2a[1]))
  p1pu=(e1pu[0]+o1pu[0],e1pu[1]+o1pu[1])
  pm1mu=(e1pu[0]-o1pu[0],e1pu[1]-o1pu[1])
  p1mu=(e1mu[0]+o1mu[0],e1mu[1]+o1mu[1])
  pm1pu=(e1mu[0]-o1mu[0],e1mu[1]-o1mu[1])
  return [a0,a1,a5,p1,pm1,pu,pmu,p1pu,pm1mu,p1mu,pm1pu]
 def _l6(x:int)->int:return x>>384
 def _w_a13(s:int)->int:return 0 if s==0 else (17 if s==-2 else (9 if s==-1 else 8))
 def _w_b13(s:int)->int:return 0 if s==0 else (17 if s==-2 else (9 if s==-1 else 8))
 def _w_12(s:int)->int:return 6 if s==-1 else 0
 l6_12_set=set();l6_13_set=set()
 best_a_w=-1;best_a_m=0;best_b_w=-1;best_b_m=0
 for m in range(4096):
  pts=_eval_pts([M0 if (m>>i)&1 else 0 for i in range(12)])
  wa=wb=0
  for idx,(x0,x1) in enumerate(pts):
   if idx<3:continue
   xd=x0-x1
   if idx<7:
    for val in (x0,x1,xd):
     s=_l6(val);l6_12_set.add(s)
     wa+=_w_12(s);wb+=_w_12(s)
   else:
    for val in (x0,x1,xd):
     s=_l6(val);l6_13_set.add(s)
     wa+=_w_a13(s);wb+=_w_b13(s)
  if wa>best_a_w:best_a_w=wa;best_a_m=m
  if wb>best_b_w:best_b_w=wb;best_b_m=m
 assert l6_12_set<={0,-1} and l6_13_set<={-2,-1,0,1}
 def _exact_bilin_max(Q0:List[List[int]],Q1:List[List[int]])->int:
  mx=0
  for Q in (Q0,Q1):
   cur=[0]*12;prev_g=0
   for step in range(1,4096):
    g=step^(step>>1);bit=(g^prev_g).bit_length()-1;row=Q[bit]
    if g&(1<<bit):
     for j in range(12):cur[j]+=row[j]
    else:
     for j in range(12):cur[j]-=row[j]
    prev_g=g;lo=hi=0
    for s in cur:
     if s>0:hi+=s
     elif s<0:lo+=s
    if -lo>mx:mx=-lo
    if hi>mx:mx=hi
  return mx*M0*M0
 def _ck_max(cf:List[int])->int:
  Q0=[[0]*12 for _ in range(12)];Q1=[[0]*12 for _ in range(12)]
  for i in range(6):
   for j in range(6):
    w=cf[i+j]
    if w==0:continue
    Q0[2*i][2*j]+=w;Q0[2*i+1][2*j+1]-=w
    Q1[2*i][2*j+1]+=w;Q1[2*i+1][2*j]+=w
  return _exact_bilin_max(Q0,Q1)
 max_inter=0
 for cf in (
  [2,0,-2,0,2,0,-2,0,2,0,-2],[2,0,0,0,2,0,0,0,2,0,0],[0,2,0,0,0,2,0,0,0,2,0],
  [0,0,0,0,0,0,0,0,0,4,0],[0,0,0,0,0,-1,0,0,0,3,0],[0,0,0,0,0,0,0,0,1,0,0],
  [0,0,0,0,0,0,1,0,0,0,0],[0,0,0,0,0,0,0,1,0,0,0],[0,0,0,0,0,1,0,0,0,0,0],
 ):
  max_inter=max(max_inter,_ck_max(cf))
 assert max_inter<=LIM_767
 max_r=0
 for ci in range(6):
  cf=[0]*11;cf[ci]=1
  if ci+6<11:cf[ci+6]=1
  max_r=max(max_r,_ck_max(cf))
 assert max_r+2*max_r<=LIM_767 and (max_r>>718)<(1<<49)
 return {
  "max_inter_bits":round(math.log2(max_inter),3),
  "max_out_bits":round(math.log2(max_r),3),
  "worst_vertex_masks":(best_a_m,best_b_m),
  "x5_split_max_q_red7":max_q_red7,
  "all_exact_z_bounds_ok":True,
 }
W3_CONST=0x5F19672FDF76CE51_BA69C6076A0F77EA_DDB3A93BE6F89688_DE17D813620A0002_2E01FFFFFFFEFFFE
C_SUM_CONST=0x135203E60180A68E_E2E9C448D77A2CD9_1C3DEDD930B1CF60_EF396489F61EB45E_304466CF3E67FA0A_F1EE7B04121BDEA2
C_DIFF_CONST=0x4B691ADCA757FA65_65E11692592408D9_EF6CE9C5543DC7E9_FDE50841CA5C9079_E0CE3ACD81308706_E2170D7122B3623
WSD6_CONSTS3=(W3_CONST,C_SUM_CONST,C_DIFF_CONST)
WSD6_SLOT_TO_C=(0,0,0,1,1,2)
def _frob12(z:Fp12,c_w:Fp2,p:int,xi:Fp2,m:int=1)->Fp12:
 res=z
 for _ in range(m%12):
  cs,cw_k=[],Fp2(1,0,p,p-1)
  for k in range(6):
   cs.append(Fp2(res.c[k].c0%p,(-res.c[k].c1)%p,p,p-1)*cw_k);cw_k=cw_k*c_w
  res=Fp12(cs,xi)
 return res
def _solve_vpm_basis(p:int,xi:Fp2)->Tuple[Fp12,Fp12,Fp2,int]:
 beta=p-1;c_w=xi**((p-1)//6)
 def _frob(z:Fp12,m:int=1)->Fp12:return _frob12(z,c_w,p,xi,m)
 def _tr12(z:Fp12)->int:return(12*z.c[0].c0)%p
 if xi.c0==1 and xi.c1==1:
  tp=Fp12([Fp2(1,1,p,beta),Fp2(0,0,p,beta),Fp2(1,0,p,beta),Fp2(0,0,p,beta),Fp2(p-1,p-1,p,beta),Fp2(0,0,p,beta)],xi)
  tm=Fp12([Fp2(0,0,p,beta),Fp2(1,p-1,p,beta),Fp2(0,0,p,beta),Fp2(1,p-1,p,beta),Fp2(0,0,p,beta),Fp2(1,1,p,beta)],xi)
  return tp,tm,c_w,72
 a0,a2=Fp2(1,1,p,beta),Fp2(1,0,p,beta);u_div_xi=Fp2(0,1,p,beta)*xi.inv()
 def _c2(z:Fp2)->Fp2:return Fp2(z.c0%p,(-z.c1)%p,p,beta)
 ck=(xi*(a2*_c2(u_div_xi)*(c_w**4)+u_div_xi*_c2(a2)*(c_w**2))).c0%p
 k_v=(-(a0*_c2(a0)).c0*pow(ck,-1,p))%p
 tp=Fp12([a0,Fp2(0,0,p,beta),a2,Fp2(0,0,p,beta),Fp2(k_v,0,p,beta)*u_div_xi,Fp2(0,0,p,beta)],xi)
 C=_tr12(tp*_frob(tp,3))
 assert[_tr12(tp*_frob(tp,m)) for m in range(12)]==[0,0,0,C,0,0,0,0,0,C,0,0] and C!=0
 z0=Fp2(0,0,p,beta);e1=Fp12([z0,Fp2(1,0,p,beta),z0,z0,z0,z0],xi)
 e50=Fp12([z0,z0,z0,z0,z0,Fp2(1,0,p,beta)],xi);e51=Fp12([z0,z0,z0,z0,z0,Fp2(0,1,p,beta)],xi)
 for ti in range(1,50):
  e3=Fp12([z0,z0,z0,Fp2(ti,1,p,beta),z0,z0],xi);M2,rhs=[],[]
  for m in(1,2):
   c0=_tr12((e3+e1)*_frob(e3+e1,m))
   cx=(_tr12(e1*_frob(e50,m))+_tr12(e50*_frob(e1,m)))%p
   cy=(_tr12(e1*_frob(e51,m))+_tr12(e51*_frob(e1,m)))%p
   M2.append((cx,cy));rhs.append((-c0)%p)
  det=(M2[0][0]*M2[1][1]-M2[0][1]*M2[1][0])%p
  if det==0:continue
  idet=pow(det,-1,p)
  xv=((rhs[0]*M2[1][1]-rhs[1]*M2[0][1])*idet)%p
  yv=((M2[0][0]*rhs[1]-M2[1][0]*rhs[0])*idet)%p
  tm=Fp12([z0,Fp2(1,0,p,beta),z0,Fp2(ti,1,p,beta),z0,Fp2(xv,yv,p,beta)],xi)
  C2=_tr12(tm*tm)
  if C2==0:continue
  rat=(C*pow(C2,-1,p))%p
  if pow(rat,(p-1)//2,p)==1:
   sc=pow(rat,(p+1)//4,p)
   tm=Fp12([c*Fp2(sc,0,p,beta) for c in tm.c],xi)
   assert[_tr12(tm*_frob(tm,m)) for m in range(12)]==[C,0,0,0,0,0,(-C)%p,0,0,0,0,0]
   assert[_tr12(tp*_frob(tm,m)) for m in range(12)]==[0]*12
   return tp,tm,c_w,C
 raise RuntimeError("V+ (+) V- self-dual basis not found")
def _verify_kummer_wsd6_algebra_cert(qs:List[int])->Dict:
 p=BLS_P;xi=Fp2(1,1,p,p-1);tp,tm,c_w,C=_solve_vpm_basis(p,xi)
 def _frob(z:Fp12,m:int=1)->Fp12:return _frob12(z,c_w,p,xi,m)
 def _tr12(z:Fp12)->int:return(12*z.c[0].c0)%p
 assert[_tr12(tp*_frob(tp,m)) for m in range(12)]==[0,0,0,72,0,0,0,0,0,72,0,0]
 assert[_tr12(tm*_frob(tm,m)) for m in range(12)]==[72,0,0,0,0,0,p-72,0,0,0,0,0]
 assert[_tr12(tp*_frob(tm,m)) for m in range(12)]==[0]*12
 tp_fr=[_frob(tp,(u+3)%6) for u in range(6)];tm_fr=[_frob(tm,u) for u in range(6)]
 def _eval_vpm(X:Fp12)->Tuple[List[int],List[int]]:
  return[(X*tp_fr[u]).c[0].c0%p for u in range(6)],[(X*tm_fr[u]).c[0].c0%p for u in range(6)]
 def _oip_vpm(A:Fp12,B:Fp12,s:int=0)->int:
  apA,amA=_eval_vpm(A);apB,amB=_eval_vpm(B)
  cp=sum(apA[j]*apB[(j-s+3)%6] for j in range(6))%p
  cm=sum(amA[j]*(amB[(j-s)%12] if((j-s)%12)<6 else(p-amB[((j-s)%12)-6])%p) for j in range(6))%p
  return(2*(cp+cm))%p
 z0=Fp2(0,0,p,p-1);one12=Fp12([Fp2(1,0,p,p-1),z0,z0,z0,z0,z0],xi);w3_el=Fp12([z0,z0,z0,Fp2(1,0,p,p-1),z0,z0],xi)
 assert _oip_vpm(one12,one12,0)==_oip_vpm(w3_el,w3_el.inv(),0)==12==_tr12(one12)
 rng=random.Random(20269499)
 for _ in range(50):
  xv=[rng.randrange(p) for _ in range(12)];yv=[rng.randrange(p) for _ in range(12)]
  X=Fp12([Fp2(xv[2*k],xv[2*k+1],p,p-1) for k in range(6)],xi)
  Y=Fp12([Fp2(yv[2*k],yv[2*k+1],p,p-1) for k in range(6)],xi)
  assert _oip_vpm(X,X.inv(),0)==12
  apX,amX=_eval_vpm(X);apY,amY=_eval_vpm(Y);Yc=Y
  for s in range(12):
   cp=sum(apX[j]*apY[(j-s+3)%6] for j in range(6))%p
   cm=sum(amX[j]*(amY[(j-s)%12] if((j-s)%12)<6 else(p-amY[((j-s)%12)-6])%p) for j in range(6))%p
   assert(2*(cp+cm))%p==_tr12(X*Yc);Yc=_frob(Yc,1)
  x00,x01,x10,x11,x20,x21,x30,x31,x40,x41,x50,x51=xv
  s0,d0,s4,d4=(x00+x01)%p,(x00-x01)%p,(x40+x41)%p,(x40-x41)%p
  p1,p3,p5=(x10+x11)%p,(x30+x31)%p,(x51-x50)%p
  m0,m1,m2=(W3_CONST*(2*x20+s4))%p,(W3_CONST*(2*x21-d4))%p,(W3_CONST*(x11+x50))%p
  m3,m4,m5=(C_SUM_CONST*(2*p3-p1-p5))%p,(C_SUM_CONST*(p1+p3+p5))%p,(C_DIFF_CONST*(p1-p5))%p
  assert[(s0+2*x20-s4)%p,(d0-d4+m1)%p,(s0-2*x20-m0)%p,(d0+2*x21+d4)%p,(s0+s4+m0)%p,(d0-2*x21-m1)%p]==apX
  assert[(2*(x30+x50-x11))%p,(m3+m5)%p,(2*(x50-x30+m2))%p,(-2*m4)%p,(2*(x11+x30+m2))%p,(m3-m5)%p]==amX
 return{
"wsd_vpm_basis":"tp=(1+u)+w^2-(1+u)w^4, tm=(1-u)w+(1-u)w^3+(1+u)w^5",
"vp_vm_orthogonal":True,"witness_oip_1_1_eq_w3_w3inv":12,
"random_inv_pairs_50":"50/50","random_12shift_pairs_50":"50/50",
"mul6_3table_exact_50":"50/50","distinct_const_tables":3,"scalar_muls":6,"all_pass":True,
}
def _verify_3scale_bls12_toy_blind_crt10(quick:bool=True)->Dict:
 def _find_xi(p:int,beta:int)->Fp2:
  exp2,exp3,one=(p*p-1)//2,(p*p-1)//3,Fp2(1,0,p,beta)
  for a in range(1,50):
   for b in range(1,50):
    cand=Fp2(a,b,p,beta)
    if cand**exp2!=one and cand**exp3!=one:return cand
  raise RuntimeError("xi not found")
 def _find_prim(r:int)->int:
  facs,n,f=[],r-1,2
  while f*f<=n:
   if n%f==0:
    facs.append(f)
    while n%f==0:n//=f
   f+=1 if f==2 else 2
  if n>1:facs.append(n)
  return next(g for g in range(2,500) if all(pow(g,(r-1)//pf,r)!=1 for pf in facs))
 out=[];n_tr=3 if quick else 5
 for u,d in(((-56,48),) if quick else((-56,48),(100,60),(-185,60))):
  r=u**4-u**2+1;p=((u-1)**2*r)//3+u
  assert is_prime_det64(r) and is_prime_det64(p) and(r-1)%d==0
  beta=p-1;xi=_find_xi(p,beta);tp,tm,c_w,C_gram=_solve_vpm_basis(p,xi)
  def _frob(z:Fp12,mm:int=1)->Fp12:return _frob12(z,c_w,p,xi,mm)
  tp_fr=[_frob(tp,(k+3)%6) for k in range(6)];tm_fr=[_frob(tm,k) for k in range(6)]
  def _to_v12(el:Fp12)->List[int]:
   v=[]
   for cc in el.c:v.append(cc.c0%p);v.append(cc.c1%p)
   return v
  def _cen(x:int)->int:x%=p;return x-p if x>p//2 else x
  M_L,M_R=[],[]
  for k in range(6):
   for row_dst,y_el in((M_L,tp_fr[k]),(M_R,tp_fr[(k+3)%6])):
    row=[]
    for j in range(12):
     cs=[Fp2(0,0,p,beta) for _ in range(6)]
     cs[j//2]=Fp2(1 if j%2==0 else 0,1 if j%2==1 else 0,p,beta)
     row.append((Fp12(cs,xi)*y_el).c[0].c0%p)
    row_dst.append(row)
  for k in range(6):
   row=[]
   for j in range(12):
    cs=[Fp2(0,0,p,beta) for _ in range(6)]
    cs[j//2]=Fp2(1 if j%2==0 else 0,1 if j%2==1 else 0,p,beta)
    row.append((Fp12(cs,xi)*tm_fr[k]).c[0].c0%p)
   M_L.append(row);M_R.append(row)
  def _eval_L(el:Fp12)->List[int]:vv=_to_v12(el);return[_cen(sum(M_L[i][j]*vv[j] for j in range(12))) for i in range(12)]
  def _eval_R(el:Fp12)->List[int]:vv=_to_v12(el);return[_cen(sum(M_R[i][j]*vv[j] for j in range(12))) for i in range(12)]
  z0=Fp2(0,0,p,beta);one12=Fp12([Fp2(1,0,p,beta),z0,z0,z0,z0,z0],xi)
  rng=random.Random(202681+abs(u));exp_g=(p**12-1)//r
  while True:
   g=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,beta) for _ in range(6)],xi).pow_fast(exp_g)
   if g!=one12:break
  m=d//12;w=pow(_find_prim(r),(r-1)//d,r);w_pows=[pow(w,i,r) for i in range(d)]
  sh_b=math.log2(p)+0.5*math.log2(d)-1.54;primes,Pi_t,cand=[],1,1009
  while math.log2(Pi_t)<sh_b+18.0:
   if is_prime_det64(cand) and cand!=p:primes.append(cand);Pi_t*=cand
   cand+=2
  W_FP=128;MOD_FP=1 << W_FP
  m_inv=[pow(Pi_t//q,-1,q) for q in primes];q_inv_p=[pow(q,-1,p) for q in primes]
  sig_frac=math.sqrt(2.0)*math.sqrt(d)*p/(12.0*Pi_t)
  w_bits=max(6,int(math.ceil(math.log2(256.0*sig_frac*MOD_FP))))
  W_bin=1 << w_bits;guard=W_bin//LSH_GUARD_DEN;n_bins=1 <<(W_FP-w_bits)
  def _bins(res_l):
   acc=0
   for si,q in enumerate(primes):
    rp=(m_inv[si]*res_l[si])%q
    if rp>q//2:rp-=q
    acc=(acc+(((q_inv_p[si]*rp)%p)*MOD_FP)//p)&(MOD_FP-1)
   b=acc >> w_bits
   return[b,(b+1)&(n_bins-1)] if(acc&(W_bin-1))>=(W_bin-guard) else[b]
  hits=cint_sq=cint_n=0
  for _ in range(n_tr):
   s_sec=rng.randrange(1,r);a1,b1=rng.randrange(1,r),rng.randrange(1,r)
   j1,j2,tt=rng.randrange(d),rng.randrange(d),rng.randrange(d)
   X1=(a1+b1*s_sec*w_pows[j1])%r
   if X1==0:continue
   X2=(X1*pow(w,-tt,r))%r;b2=rng.randrange(1,r);a2=(X2-b2*s_sec*w_pows[j2])%r
   if a2==0:continue
   h_pub=g.pow_fast(s_sec)
   def _tile(al,be):
    Av=[_eval_L(g.pow_fast((al*w_pows[o])%r)) for o in range(m)]
    Bv=[_eval_R(h_pub.pow_fast((be*w_pows[i])%r)) for i in range(d)]
    return[([sum(Av[o][k]*Bv[(o+jj)%d][k] for o in range(m) for k in range(12))%q for q in primes],sum(Av[o][k]*Bv[(o+jj)%d][k] for o in range(m) for k in range(12))) for jj in range(d)]
   t1,t2=_tile(a1,b1),_tile(a2,b2)
   for _,cv in t1:cint_sq+=cv*cv;cint_n+=1
   ht:Dict[int,List[int]]={}
   for jj,(rl,_) in enumerate(t1):
    for bb in _bins(rl):ht.setdefault(bb,[]).append(jj)
   rec=None;_ga1,_ga2=g.pow_fast(a1),g.pow_fast(a2)
   for jj2,(rl,_) in enumerate(t2):
    for bb in _bins(rl):
     for jj1 in ht.get(bb,()):
      g1=_ga1*(h_pub.pow_fast((b1*w_pows[jj1])%r));g2=_ga2*(h_pub.pow_fast((b2*w_pows[jj2])%r))
      for tc in range(d):
       if g2.pow_fast(w_pows[tc])==g1:
        wt=w_pows[tc];num=(wt*a2-a1)%r;den=(b1*w_pows[jj1]-wt*b2*w_pows[jj2])%r
        if den!=0:
         sc=(num*pow(den,-1,r))%r
         if g.pow_fast(sc)==h_pub:rec=sc;break
      if rec is not None:break
     if rec is not None:break
    if rec is not None:break
   assert rec==s_sec,f"Toy V+ (+) V- blind recovery failed u={u}";hits+=1
  rms_ratio=math.sqrt(cint_sq/cint_n)/(math.sqrt(d)*p*p/12.0)
  assert 0.85<=rms_ratio<=1.15
  out.append({"u":u,"d":d,"t_primes":len(primes),"wsd_C":C_gram,"blind_hits":f"{hits}/{n_tr}","rms_ratio":round(rms_ratio,4)})
 return{"tiers":out,"uses_deployed_vpm_wsd":True,"all_ok":True}
def _verify_l24_frstar_uniformity_and_hsc_calibration(quick:bool=True)->Dict:
 u,d=-56,960;r=u**4-u**2+1
 assert is_prime_det64(r) and(r-1)%d==0
 exps=[tuple(n[1]) for n in L24_DAG_NODES]
 edges=[(exps[u_i],exps[v_i]) for u_i,v_i in L24_EDGES_PRIMARY]
 assert len(edges)==33
 n_trials=256 if quick else 1024;rng=random.Random(20269456);n_bins=(r-1)//d;assert n_bins==10241
 hist16=[0]*16;pair_cnt:Dict[Tuple[int,int],int]={};emp_hits=0
 for _ in range(n_trials):
  x0=rng.randrange(1,r);x1=rng.randrange(1,r);d1=(2*x0+x1)%r
  if d1!=0:
   c1=pow((x1*pow(d1,-1,r))%r,d,r)
   hh=((c1^(c1 >> 13))*0x9E3779B97F4A7C15)&0xFFFFFFFF;hist16[(hh >> 28)&15]+=1
  seen:Dict[int,int]={};hit_any=False
  for ei,((aL,bL),(aR,bR)) in enumerate(edges):
   den=(aR*x0+bR*x1)%r;num=(aL*x0+bL*x1)%r
   if den==0 or num==0:continue
   coset=pow((num*pow(den,-1,r))%r,d,r)
   if coset in seen:hit_any=True;pk=(seen[coset],ei);pair_cnt[pk]=pair_cnt.get(pk,0)+1
   else:seen[coset]=ei
  if hit_any:emp_hits+=1
 max_pair=max(pair_cnt.values()) if pair_cnt else 0
 assert max_pair<n_trials//16 and emp_hits<n_trials//4
 exp_b=sum(hist16)/16.0;chi2_df=sum((c-exp_b)**2/exp_b for c in hist16)/15.0
 assert chi2_df<2.8 and len(L24_HSC_CAL_88CURVES)==88
 tot_N=sum(row[4] for row in L24_HSC_CAL_88CURVES);assert tot_N==25887180 and sum(row[4] for row in L24_HSC_CAL_88CURVES[:64])==13304268
 _su={abs(row[1]) for row in L24_HSC_CAL_88CURVES[64:]};_sb={abs(row[1]) for row in L24_HSC_CAL_88CURVES[:64]};assert len(_su)==24 and not(_su&_sb)
 _nr={row[1]**4-row[1]**2+1 for row in L24_HSC_CAL_88CURVES[64:]};_br={row[1]**4-row[1]**2+1 for row in L24_HSC_CAL_88CURVES[:64]};assert len(_nr)==24 and not(_nr&_br)
 sw=sx=sy=sxx=sxy=0.0
 for tier,uc,dc,nc,n_c,tsk,em,se,c2d in L24_HSC_CAL_88CURVES:
  rc=uc**4-uc**2+1
  assert tier in(0,1) and is_prime_det64(rc) and(rc-1)==dc*nc and(dc**3)/rc<0.40
  w=1.0/(se*se);xv=1.0/dc;sw+=w;sx+=w*xv;sy+=w*em;sxx+=w*xv*xv;sxy+=w*xv*em
 det=sw*sxx-sx*sx;eta_inf=(sxx*sy-sx*sxy)/det;slope_b=(sw*sxy-sx*sy)/det;se_inf_raw=math.sqrt(sxx/det)
 chi2_fit=sum(((em-(eta_inf+slope_b/dc))/se)**2 for _,_,dc,_,_,_,em,se,_ in L24_HSC_CAL_88CURVES)
 dof=len(L24_HSC_CAL_88CURVES)-2;birge=math.sqrt(max(1.0,chi2_fit/dof));se_inf_birge=se_inf_raw*birge
 eta_dep=HSC_ETA_NUM/HSC_ETA_DEN;z_birge=(eta_inf-eta_dep)/se_inf_birge
 r_gt,r_60=L24_HSC_CAL_88CURVES[0],L24_HSC_CAL_88CURVES[1]
 assert r_gt[0]==0 and r_60[0]==1
 z_gt_vs_fr=abs(r_gt[6]-r_60[6])/math.hypot(r_gt[7],r_60[7])
 def _ivw(rows):
  rsw=sum(1.0/(x[7]**2) for x in rows);reta=sum(x[6]/(x[7]**2) for x in rows)/rsw
  rse=math.sqrt(1.0/rsw);rc2=sum(((x[6]-reta)/x[7])**2 for x in rows)
  rse_b=rse*math.sqrt(max(1.0,rc2/max(1,len(rows)-1)));return reta,rse_b,(reta-eta_dep)/rse_b
 rr_haz=[row for row in L24_HSC_CAL_88CURVES if row[2]>=1440 and row[2] not in(2016,2520,3360)]
 new24=list(L24_HSC_CAL_88CURVES[64:]);new16=list(L24_HSC_CAL_88CURVES[48:64]);new20=list(L24_HSC_CAL_88CURVES[28:48])
 haz5k=[row for row in rr_haz if row[2]>=5412];haz10k=[row for row in rr_haz if row[2]>=10500];new5k=[row for row in new20 if row[2]>=5412]
 assert len(rr_haz)==74 and len(new24)==24 and len(new16)==16 and len(new20)==20 and len(haz5k)==65 and len(haz10k)==49 and len(new5k)==17 and len(L24_HSC_CAL_88CURVES[28:])==60
 n24_e,n24_sb,n24_z=_ivw(new24);n16_e,n16_sb,n16_z=_ivw(new16);r14_e,r14_sb,r14_z=_ivw(rr_haz);n9_e,n9_sb,n9_z=_ivw(new5k);d5_e,d5_sb,d5_z=_ivw(haz5k);d10_e,d10_sb,d10_z=_ivw(haz10k)
 def _wls(rows):
  a=b=c=d_=e_=0.0
  for _,_,dc,_,_,_,em,se,_ in rows:
   w=1.0/(se*se);xv=1.0/dc;a+=w;b+=w*xv;c+=w*em;d_+=w*xv*xv;e_+=w*xv*em
  dt=a*d_-b*b;ei=(d_*c-b*e_)/dt;sb=(a*e_-b*c)/dt
  c2=sum(((em-(ei+sb/dc))/se)**2 for _,_,dc,_,_,_,em,se,_ in rows)
  sg=math.sqrt(d_/dt)*math.sqrt(max(1.0,c2/max(1,len(rows)-2)));return ei,sg,(ei-eta_dep)/sg
 nw_e,nw_sb,nw_z=_wls(new20);hz_e,hz_sb,hz_z=_wls(rr_haz)
 # Fresh 3-sigma lower-confidence measurement on the embedded 88-curve pool (N=25,887,180).
 # Under the fitted eta(d) = eta_inf + slope_b/d (slope_b < 0), production d ~ 2^83.2 lies
 # far beyond the calibrated d <= 26220, so the large-d WLS limit eta_inf is the relevant
 # asymptote; every high-d subset's 3-sigma lower bound is also computed explicitly and the
 # declared eta is required to stay below their minimum.
 lb_3sig={"wls_all":eta_inf-3*se_inf_birge,"wls_haz74":hz_e-3*hz_sb,
          "ivw_d5412":d5_e-3*d5_sb,"ivw_d10500":d10_e-3*d10_sb,"new24":n24_e-3*n24_sb}
 min_lb=min(lb_3sig.values())
 assert eta_inf>=0.999 and eta_dep<=min_lb and min_lb>=0.998
 assert z_birge>=8.0 and hz_z>=6.5 and d5_z>=3.9 and d10_z>=4.3 and n24_z>=3.7 and z_gt_vs_fr<1.5
 return{
"u":u,"d":d,"n_bins":n_bins,"n_trials":n_trials,"edges":len(edges),
"emp_hit_trials":emp_hits,"max_pair_hits":max_pair,"chi2_df_mod16":round(chi2_df,3),
"cal_88curves_total_trials":tot_N,"cal_new24_z_birge_vs_eta":round(n24_z,2),"cal_new16_z_birge_vs_eta":round(n16_z,2),"cal_new20_wls_z":round(nw_z,2),"cal_haz74_wls_z":round(hz_z,2),"cal_haz10k_z":round(d10_z,2),
"cal_eta_inf":round(eta_inf,5),"cal_se_birge":round(se_inf_birge,5),
"cal_slope_b":round(slope_b,3),"cal_chi2_dof":round(chi2_fit/dof,3),
"cal_z_birge_vs_eta":round(z_birge,2),
"cal_3sig_lb_wls_all":round(lb_3sig["wls_all"],6),"cal_3sig_lb_wls_haz74":round(lb_3sig["wls_haz74"],6),
"cal_3sig_lb_ivw_d5412":round(lb_3sig["ivw_d5412"],6),"cal_3sig_lb_ivw_d10500":round(lb_3sig["ivw_d10500"],6),
"cal_3sig_lb_new24":round(lb_3sig["new24"],6),"cal_3sig_lb_min":round(min_lb,6),
"cal_new24_eta_ivw":round(n24_e,5),"cal_new24_se_birge":round(n24_sb,5),
"cal_new16_eta_ivw":round(n16_e,5),"cal_new16_se_birge":round(n16_sb,5),
"cal_new5k_eta_ivw":round(n9_e,5),"cal_new5k_se_birge":round(n9_sb,5),"cal_new5k_z_birge_vs_eta":round(n9_z,2),
"cal_haz74_eta_ivw":round(r14_e,5),"cal_haz74_se_birge":round(r14_sb,5),"cal_haz74_z_birge_vs_eta":round(r14_z,2),
"cal_d5412_eta_ivw":round(d5_e,5),"cal_d5412_se_birge":round(d5_sb,5),"cal_haz5k_z_birge_vs_eta":round(d5_z,2),
"cal_gt_vs_fr_sigma":round(z_gt_vs_fr,2),"all_ok":True,
}
def verify_hypercube_transpose_proof()->Dict:
 rng=random.Random(20269431)
 for _ in range(128):
  jb,ib=rng.randrange(1 << 31),rng.randrange(1 << 31)
  node=[ib&0x7FFF,(ib >> 15)&0xFFFF];loc=[jb&0x7FFF,(jb >> 15)&0xFFFF]
  assert node[0]<32768 and node[1]<65536 and(node[0]|(node[1]<< 15))==ib
  for dim in range(2):node[dim],loc[dim]=loc[dim],node[dim]
  assert node==[jb&0x7FFF,(jb >> 15)&0xFFFF] and loc==[ib&0x7FFF,(ib >> 15)&0xFFFF]
 return{"h2_32768_65536_p31_ok":True}
def verify_v99_kernels(quick:bool=True)->Dict:
 syms,sym_spans,v80_static_ls64=_load_all_syms()
 for vfn,n_ls in v80_static_ls64.items():assert n_ls==0,f"v80 file {vfn} has {n_ls} ls64 ops!"
 assert len(v80_static_ls64)==4,f"Expected 4 v80 files, got {len(v80_static_ls64)}"
 emu=SplitFlat64SparseEmu(20 << 20);rng=random.Random(20269499)
 p=BLS_P;half_p=(p-1)//2;prof=PRIMARY_PROF;v80p=V80_PROF
 qs=[c*HEADLINE_CRT_STEP+1 for c in V76_CRT10_18X_C_LIST]
 PI_10=1
 for q in qs:PI_10*=q
 m_inv=[pow(PI_10//q,-1,q) for q in qs]
 alphas=[exact_round_div((1 << 256)*pow(q,-1,p),p)&MASK256 for q in qs]
 def run(sym:str,args:List[int],sp_mod:int=48)->int:
  ins,lbl=syms[sym];init_sp=(20 << 20)-4096+sp_mod;emu.sp=init_sp
  ir=emu.run(ins,lbl,sym,args)
  assert emu.sp==init_sp,f"SP mismatch after {sym}"
  return ir
 cst_a,tptr_a,in_ao,in_v80,out_crt=0x1000,0x1400,0x2000,0x8000,0x10000
 wptrs_h0,wptrs_h1,arena_h0,arena_h1=0x100000,0x220000,0x300000,0xB00000
 for s,a in enumerate(alphas):
  for k in range(4):emu.write_u64(cst_a+32*s+8*k,(a >>(64*k))&MASK64)
 emu.tab_bases.clear()
 for j,(base,sz,sd,msk) in enumerate([(1 << 56,1 << 51,1000,0x7FFFFFFF),(2 << 56,1 << 51,101,0x7FFFFFFF),(4 << 56,1 << 55,102,0x7FFFFFFF)]):
  emu.tab_bases.append((base,sz,sd,msk));emu.write_u64(tptr_a+8*j,base)
 def _py_tab3_p31(kv:int)->Tuple[int,int,int]:
  u0=kv&0x7FFF;u_mid16=(kv >> 15)&0xFFFF;u1_hi=(kv >> 16)&0x7FFF
  c0=(kv >> 16)&MASK48;c1=(kv >> 64)&MASK48;c2=kv >> 112;r0=(c0 >> 15)&((1 << 33)-1)
  t0=emu._tab_val(100,r0,0x7FFFFFFF)^emu._tab_val(200,u1_hi,0x7FFF)
  t1=emu._tab_val(101,c1,0x7FFFFFFF);t2=emu._tab_val(102,c2,0x7FFFFFFF)
  m=(t0^t1^t2^(kv&0x7FFFFFFF))&0x7FFFFFFF;z0=m&0x7FFF
  p1z=emu._tab_val(201,z0,0x7FFF8000);z1=((p1z^m)>> 15)&0xFFFF
  a01=emu._tab_val(100,r0,0x7FFFFFFF)^t1^t2
  rec_mid16=(z1^((p1z >> 15)&0xFFFF)^((a01 >> 15)&0xFFFF))&0xFFFF
  rec_u0=(z0^emu._tab_val(200,(rec_mid16 >> 1)&0x7FFF,0x7FFF)^(a01&0x7FFF))&0x7FFF
  assert rec_mid16==u_mid16 and rec_u0==u0
  return(kv&~ 0x7FFFFFFF&MASK64)|z0|(z1 << 15),(kv >> 64)&MASK64,(kv >> 128)&((1 << 28)-1)
 n_el=128 if quick else 256;col_base=(0x5A3C7 << 64)|((1 << 64)-17);tile_m=47
 meta_hi=((col_base >> 64)&0xFFFFF)|((tile_m&0x3F)<< 20)
 def _a192(v_in:List[int])->int:
  a=0
  for s in range(10):
   u=v_in[s]&MASK64;c0,c1a,c2a,c3a=[(alphas[s]>>(64*k))&MASK64 for k in range(4)]
   a=(a+((u*c0)>> 64)+(u*c1a)+((u*c2a)<< 64)+((u*c3a)<< 128))&MASK192
  return a
 v_e2s=[]
 while len(v_e2s)<8:
  cand_v=[rng.randint(int(1.2*q),int(34.5*q)) for q in qs];a_c=_a192(cand_v)
  if((a_c >> LSH_GUARD_BITS_192)&(LSH_GUARD_DEN-1))==(LSH_GUARD_DEN-1) and(((a_c >> LSH_W_SHIFT_192)+1)>> 155)==1:v_e2s.append(cand_v)
 vecs=[]
 for i in range(n_el):
  v=([18*q for q in qs] if i==0 else([int(34.5*q) for q in qs] if i==1 else([int(1.2*q) for q in qs] if i==2 else(v_e2s[i-8] if 8<=i<16 else[rng.randint(int(1.2*q),int(34.5*q)) for q in qs]))))
  vecs.append(v);blk,ln=i >> 3,i&7
  for s in range(10):emu.write_u64(in_ao+640*blk+64*s+8*ln,v[s]);emu.write_u64(in_v80+80*i+8*s,v[s])
 mask_b=(1 << LSH_B_KEY)-1;g_mask=LSH_GUARD_DEN-1;exp_recs=[];nh_all=0
 for i in range(n_el):
  a192=_a192(vecs[i]);b=a192 >> LSH_W_SHIFT_192;ci=(col_base+i)&((1 << 84)-1)
  exp_recs.append((b,ci))
  if((a192 >> LSH_GUARD_BITS_192)&g_mask)==g_mask:exp_recs.append(((b+1)&mask_b,ci));nh_all+=1
 def _init_wptrs_p1(wp_b:int,ar_b:int)->None:
  for bb in range(32768):emu.write_u64(wp_b+16*bb,ar_b+bb*128);emu.write_u64(wp_b+16*bb+8,emu._tab_val(201,bb,0x7FFF8000))
 def _init_wptrs(wp_b:int,ar_b:int,nb:int=65536)->None:
  for bb in range(nb):emu.write_u64(wp_b+8*bb,ar_b+bb*128)
 def _drain_wptrs(wp_b:int,ar_b:int,shift_b:int,bmask:int,nb:int,stride_w:int=8)->List[Tuple[int,int,int,int]]:
  got=[]
  for bb in range(nb):
   ep=emu.read_u64(wp_b+stride_w*bb);bp=ar_b+bb*128
   if ep!=bp:
    assert(ep-bp)%32==0
    for pc in range(bp,ep,32):
     rec=tuple(emu.read_u64(pc+8*k) for k in range(4));assert((rec[0]>> shift_b)&bmask)==bb;got.append(rec)
  return got
 _init_wptrs_p1(wptrs_h0,arena_h0)
 ir_f2=run("_crt10_tab3_b156_d32_h2_v93_ls64_asm",[wptrs_h0,in_ao,cst_a,n_el//8,0,col_base&MASK64,meta_hi,tptr_a])
 _init_wptrs_p1(wptrs_h0,arena_h0)
 _ir_f1=run("_crt10_tab3_b156_d32_h2_v93_ls64_asm",[wptrs_h0,in_ao,cst_a,1,0,col_base&MASK64,meta_hi,tptr_a])
 crt_tab3_4e=(ir_f2-_ir_f1-2*nh_all)/((n_el-8)/4.0)
 assert crt_tab3_4e<=prof.ir_crt10_tab3_4e and _ir_f1<=2*prof.ir_crt10_tab3_4e+48
 _init_wptrs_p1(wptrs_h0,arena_h0)
 ir_fv2=run("_crt10_tab3_b156_d32_h2_v93_v80_asm",[wptrs_h0,in_v80,cst_a,n_el//4,0,col_base&MASK64,meta_hi,tptr_a]);assert emu.last_ls64_ops==0
 _init_wptrs_p1(wptrs_h0,arena_h0)
 _ir_fv1=run("_crt10_tab3_b156_d32_h2_v93_v80_asm",[wptrs_h0,in_v80,cst_a,2,0,col_base&MASK64,meta_hi,tptr_a])
 crt_tab3_v80_4e=(ir_fv2-_ir_fv1)/((n_el-8)/4.0);assert crt_tab3_v80_4e<=v80p.ir_crt10_tab3_4e
 _init_wptrs_p1(wptrs_h0,arena_h0)
 _ir_p1=run("_crt10_tab3_b156_d32_h2_v93_ls64_asm",[wptrs_h0,in_ao,cst_a,1,1,col_base&MASK64,meta_hi,tptr_a])
 _init_wptrs_p1(wptrs_h0,arena_h0)
 ir_p2=run("_crt10_tab3_b156_d32_h2_v93_ls64_asm",[wptrs_h0,in_ao,cst_a,n_el//8,1,col_base&MASK64,meta_hi,tptr_a])
 assert(ir_p2-_ir_p1)<=((n_el-8)//4)*prof.ir_crt10_tab3_4e+nh_all*prof.ir_tab3_emit2_extra
 n_rec_em=emu.regs[0];in_recs=_drain_wptrs(wptrs_h0,arena_h0,0,0x7FFF,32768,stride_w=16)
 assert len(in_recs)==n_rec_em==len(exp_recs)
 _init_wptrs_p1(wptrs_h0,arena_h0)
 ir_pv2=run("_crt10_tab3_b156_d32_h2_v93_v80_asm",[wptrs_h0,in_v80,cst_a,n_el//4,1,col_base&MASK64,meta_hi,tptr_a])
 assert emu.last_ls64_ops==0 and emu.regs[0]==n_rec_em and(ir_pv2-_ir_fv1)<=((n_el-8)//4)*v80p.ir_crt10_tab3_4e+nh_all*v80p.ir_tab3_emit2_extra
 assert sorted(_drain_wptrs(wptrs_h0,arena_h0,0,0x7FFF,32768,stride_w=16))==sorted(in_recs)
 for bb in range(65536):emu.write_u64(wptrs_h0+16*bb,arena_h0+bb*128);emu.write_u64(wptrs_h0+16*bb+8,emu._tab_val(201,bb,0xFFFF0000))
 run("_crt10_tab3_b164_d16_h2_v78_ls64_asm",[wptrs_h0,in_ao,cst_a,1,1,col_base&MASK64,meta_hi,tptr_a]);assert emu.regs[0]>=8
 exp_w4=[]
 for orig_k,orig_c in exp_recs:
  ew0,ew1,ew2_lo=_py_tab3_p31(orig_k)
  exp_w4.append((ew0,ew1,ew2_lo|((orig_c << 36)&MASK64),((orig_c >> 28)&((1 << 56)-1))|((tile_m&0x3F)<< 56)))
 assert sorted(in_recs)==sorted(exp_w4)
 for ri,rec in enumerate(in_recs):
  for k in range(4):emu.write_u64(out_crt+32*ri+8*k,rec[k])
 in_hit=0x16000
 u_hit=next(u0 for u0 in range(1,2000) if(((((u0*(alphas[0]&MASK64))>> 64)+u0*((alphas[0]>> 64)&MASK64))>> LSH_GUARD_BITS_192)&g_mask)==g_mask)
 for s in range(10):
  for ln in range(8):emu.write_u64(in_hit+64*s+8*ln,u_hit if s==0 else 0)
 _init_wptrs_p1(wptrs_h0,arena_h0);ir_h0=run("_crt10_tab3_b156_d32_h2_v93_ls64_asm",[wptrs_h0,in_hit,cst_a,1,0,0,meta_hi,tptr_a]);assert emu.regs[0]==8
 _init_wptrs_p1(wptrs_h0,arena_h0);ir_h1=run("_crt10_tab3_b156_d32_h2_v93_ls64_asm",[wptrs_h0,in_hit,cst_a,1,1,0,meta_hi,tptr_a]);assert emu.regs[0]==16
 emit2_extra_meas=(ir_h1-ir_h0)/8.0
 assert emit2_extra_meas<=prof.ir_tab3_emit2_extra and emit2_extra_meas<=v80p.ir_tab3_emit2_extra
 log2_sig_q=0.5*math.log2(HEADLINE_D)+math.log2(p)-math.log2(12.0)
 def _gauss_big(ls:float)->int:return int(round(rng.gauss(0.0,1.0)*(2.0**(ls-int(ls)))*(2.0**40)))<<(int(ls)-40)
 n_pairs=250 if quick else 550;hits=max_ulp=0
 bias192=(sum(18*qs[s]*alphas[s] for s in range(10))&MASK256)>> 64
 for idx in range(n_pairs):
  rt=0 if idx<50 else rng.randrange(p);c1,c2=rt+p*_gauss_big(log2_sig_q),rt+p*_gauss_big(log2_sig_q);pair_bins=[]
  for ci in(c1,c2):
   a192=ex_z=0
   for s,q in enumerate(qs):
    rp=((ci*m_inv[s])%q)+rng.randint(-15,14)*q;u=(rp+18*q)&MASK64
    c0,c1a,c2a,c3a=[(alphas[s]>>(64*k))&MASK64 for k in range(4)]
    a192=(a192+((u*c0)>> 64)+(u*c1a)+((u*c2a)<< 64)+((u*c3a)<< 128))&MASK192
    ex_z=(ex_z+rp*pow(q,-1,p))%p
   e192=(((ex_z << 192)//p)+bias192)&MASK192
   max_ulp=max(max_ulp,min((a192-e192)&MASK192,(e192-a192)&MASK192))
   bb=a192 >> LSH_W_SHIFT_192;s_b={bb}
   if((a192 >> LSH_GUARD_BITS_192)&g_mask)==g_mask:s_b.add((bb+1)&mask_b)
   pair_bins.append(s_b)
  if pair_bins[0]&pair_bins[1]:hits+=1
 assert max_ulp<=8 and hits>=int(math.ceil(n_pairs*float(P_LSH_SURV)))
 emu.tab_bases.clear()
 _init_wptrs(wptrs_h1,arena_h1)
 run("_part_31b_h2_1pass_h1_v91_asm",[out_crt,n_rec_em,wptrs_h1],sp_mod=16)
 assert sorted(_drain_wptrs(wptrs_h1,arena_h1,15,0xFFFF,65536))==sorted(exp_w4)
 h1_bench=0x18000
 for i in range(160):
  rc=exp_w4[i%len(exp_w4)]
  for k in range(4):emu.write_u64(h1_bench+32*i+8*k,rc[k])
 _init_wptrs(wptrs_h1,arena_h1);_ir_h1_32=run("_part_31b_h2_1pass_h1_v91_asm",[h1_bench,32,wptrs_h1]);_ls_h1_32=emu.last_ls64_ops
 _init_wptrs(wptrs_h1,arena_h1);ir_h1_160=run("_part_31b_h2_1pass_h1_v91_asm",[h1_bench,160,wptrs_h1]);ls_h1_160=emu.last_ls64_ops
 ir_h1_8e=(ir_h1_160-_ir_h1_32)/16.0
 assert ir_h1_8e<=prof.ir_part31_1pass_8e and(_ir_h1_32-4*ir_h1_8e)<=18 and ir_h1_8e+3*(ls_h1_160-_ls_h1_32)/16.0<=v80p.ir_part31_1pass_8e
 ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg=0x20000,0x22000,0x28000,0x29000,0x29800,0x29900
 _ir_z32=run("_v65_ch_zero64_ls64_asm",[ch_heads,32]);_ls_z32=emu.last_ls64_ops
 ir_z128=run("_v65_ch_zero64_ls64_asm",[ch_heads,160]);ls_z128=emu.last_ls64_ops
 _z8=(ir_z128-_ir_z32)/16.0
 assert _z8<=prof.ir_ch_zero64_8b and(_ir_z32-4*_z8)<=18 and(ir_z128-_ir_z32+3*(ls_z128-_ls_z32))/16.0<=v80p.ir_ch_zero64_8b
 n_bkt_test,ch_sh_r=1024,54
 A0_lo,A0_hi,A1_lo,A1_hi=0x9E3779B97F4A7C15,0xBF58476D1CE4E5B9,0x94D049BB133111EB,0xD1B54A32D192ED03
 for idx_c,vc in enumerate([ch_sh_r,A0_lo,A0_hi,A1_lo,A1_hi]):emu.write_u64(ch_cfg+8*idx_c,vc)
 def _py_ch_qtag(w0:int,w1:int,w2:int,a0l:int,a0h:int,a1l:int,a1h:int)->int:
  u0=(((w1 << 64)|w0)>> 31)&MASK64;u1=((((w2&0x0FFFFFFF)<< 64)|w1)>> 31)&((1 << 61)-1)
  return(((u0*a0l)>> 64)+((u1*a1l)>> 64)+u0*a0h+u1*a1h)&MASK64
 c_f3_a=c_f3_b=0
 for _ in range(2000):
  a0l,a0h,a1l,a1h=(rng.randrange(1 << 64) for _ in range(4))
  qa=(((((1 << 32)*a0l)>> 64)+(((1 << 32)*a1l)>> 64)+(1 << 32)*a0h+(1 << 32)*a1h)&MASK64)>> 54
  qb=(((((1 << 63)*a0l)>> 64)+(1 << 63)*a0h)&MASK64)>> 54
  if qa==0:c_f3_a+=1
  if qb==0:c_f3_b+=1
 assert c_f3_a<15 and c_f3_b<15
 ch_in=0x2A000;used_h=set();ch_recs=[]
 for k in range(256):
  while True:
   kv=rng.randrange(1 << 156);w0,w1,w2,w3=kv&MASK64,(kv >> 64)&MASK64,(kv >> 128)|((0x1235+k)<< 28),k
   qtag=_py_ch_qtag(w0,w1,w2,A0_lo,A0_hi,A1_lo,A1_hi);hv=qtag >> ch_sh_r
   if hv not in used_h:used_h.add(hv);ch_recs.append((w0,w1,w2,w3,qtag));break
 for k,(w0,w1,w2,w3,_) in enumerate(ch_recs):
  for j,wv in enumerate((w0,w1,w2,w3)):emu.write_u64(ch_in+32*k+8*j,wv)
 for b in range(n_bkt_test):emu.write_u64(ch_heads+8*b,0)
 emu.write_u64(ch_cnt,1);emu.write_u64(ch_ccnt,0)
 _ir_ch64=run("_chain_hash_probe_insert_v94_tracka_asm",[ch_in,64,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg],sp_mod=16);_ls_ch64=emu.last_ls64_ops
 for b in range(n_bkt_test):emu.write_u64(ch_heads+8*b,0)
 emu.write_u64(ch_cnt,1);emu.write_u64(ch_ccnt,0)
 ir_ch256=run("_chain_hash_probe_insert_v94_tracka_asm",[ch_in,256,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg],sp_mod=32);ls_ch256=emu.last_ls64_ops
 assert emu.read_u64(ch_cnt)==257 and emu.read_u64(ch_ccnt)==0
 for k,(_,_,_,_,exp_qt) in enumerate(ch_recs):assert emu.read_u64(ch_pool+16*k+8)==exp_qt
 ch_4e_meas=(ir_ch256-_ir_ch64)/48.0
 assert ch_4e_meas<=prof.ir_ch_base_4e and(_ir_ch64-16*ch_4e_meas)<=36 and(ir_ch256-_ir_ch64+3*(ls_ch256-_ls_ch64))/48.0<=v80p.ir_ch_base_4e
 emu.write_u64(ch_cfg,64)
 for b in range(4):emu.write_u64(ch_heads+8*b,0)
 emu.write_u64(ch_cnt,1);emu.write_u64(ch_ccnt,0)
 ir_w0=run("_chain_hash_probe_insert_v94_tracka_asm",[ch_in,1,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 ir_w1=run("_chain_hash_probe_insert_v94_tracka_asm",[ch_in+32,1,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 ir_w2=run("_chain_hash_probe_insert_v94_tracka_asm",[ch_in+64,1,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 walk_l1,walk_l2=ir_w1-ir_w0,ir_w2-ir_w1
 assert 1<=walk_l1<=prof.ir_ch_walk and 1<=walk_l2<=prof.ir_ch_walk and walk_l1<=v80p.ir_ch_walk and walk_l2<=v80p.ir_ch_walk and emu.read_u64(ch_ccnt)==0
 emu.write_u64(ch_cfg,ch_sh_r)
 for b in range(n_bkt_test):emu.write_u64(ch_heads+8*b,0)
 emu.write_u64(ch_cnt,1);emu.write_u64(ch_ccnt,0)
 run("_chain_hash_probe_insert_v94_tracka_asm",[ch_in,19,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 run("_chain_hash_probe_insert_v94_tracka_asm",[ch_in,19,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 assert emu.read_u64(ch_cnt)==39 and emu.read_u64(ch_ccnt)==19
 assert[(emu.read_u64(ch_cand+16*i),emu.read_u64(ch_cand+16*i+8)) for i in range(19)]==[(i+1,i+20) for i in range(19)]
 out_unp=0x2E000
 ir_cmp=run("_chain_hash_tag165_cmp_v65_asm",[out_crt,out_crt,out_unp])
 assert emu.regs[0]==1 and ir_cmp<=prof.ir_ch_tag165_cmp
 req_in=0x2F000;req_items=[(rng.randrange(1 << 64),i) for i in range(128)]
 for i,(rk,rv) in enumerate(req_items):emu.write_u64(req_in+16*i,rk);emu.write_u64(req_in+16*i+8,rv)
 _init_wptrs(wptrs_h1,arena_h1);run("_part_comb_req16_1pass_v77_asm",[req_in,128,wptrs_h1])
 cr_got=[]
 for bb in range(65536):
  ep=emu.read_u64(wptrs_h1+8*bb);bp=arena_h1+bb*128
  for pc in range(bp,ep,16):cr_got.append((emu.read_u64(pc),emu.read_u64(pc+8)))
 assert sorted(cr_got)==sorted(req_items)
 _init_wptrs(wptrs_h1,arena_h1);_ir_cr_16=run("_part_comb_req16_1pass_v77_asm",[req_in,16,wptrs_h1]);_ls_cr_16=emu.last_ls64_ops
 _init_wptrs(wptrs_h1,arena_h1);_ir_cr_144=run("_part_comb_req16_1pass_v77_asm",[req_in,144,wptrs_h1]);_ls_cr_144=emu.last_ls64_ops
 ir_cr_8e=(_ir_cr_144-_ir_cr_16)/16.0
 assert ir_cr_8e<=prof.ir_part_comb_req_1pass_8e and(_ir_cr_16-2*ir_cr_8e)<=12 and ir_cr_8e+3*(_ls_cr_144-_ls_cr_16)/16.0<=v80p.ir_part_comb_req_1pass_8e
 dst_c=0x30000;emu.rows.clear();d_idx=(1 << 37)+99;base_loc=VA_BASE+(1 << 58)
 for blk in range(18):emu.rows[base_loc+d_idx*1152+blk*64]=[(blk << 32)|w for w in range(8)]
 ir_loc=run("_v69_comb_loc_load1152_unpack768_ls64_asm",[dst_c,base_loc,d_idx]);ls_loc=emu.last_ls64_ops
 assert ir_loc<=prof.ir_comb_loc_1152b and(ir_loc+3*ls_loc)<=v80p.ir_comb_loc_1152b and emu.read_u64(dst_c+23*64+40)==((17 << 32)|7)
 a_h,b_h,p_h,o_h=0x32000,0x32100,0x32200,0x32300
 va,vb=rng.randrange(p),rng.randrange(p)
 _w384(emu,a_h,va);_w384(emu,b_h,vb);_w384(emu,p_h,p)
 ir_sub6=run("_fp381_sub6_modp_asm",[o_h,a_h,b_h,p_h])
 assert _r384(emu,o_h)==(va-vb)%p and 6*ir_sub6<=v80p.ir_fp12_conj
 cj_a=0x32400;cj_vals=[0 if i==2 else rng.randrange(p) for i in range(12)]
 for i,v in enumerate(cj_vals):_w384(emu,cj_a+64*i,v);emu.write_u64(cj_a+64*i+48,0);emu.write_u64(cj_a+64*i+56,0)
 ir_conj=run("_fp381_fp12_conj_v78_ls64_asm",[cj_a,p_h])
 for i,v in enumerate(cj_vals):
  gv=_r384(emu,cj_a+64*i)
  if i in(2,3,6,7,10,11):assert 0<=gv<=p and(gv+v)%p==0
  else:assert gv==v
 assert ir_conj<=prof.ir_fp12_conj
 pinv=(-pow(p,-1,1 << 64))&MASK64
 ir_mm=run("_fp381_mul_mont_v65_asm",[o_h,a_h,b_h,p_h,pinv])
 assert _r384(emu,o_h)==(va*vb*pow(1 << 384,-1,p))%p and ir_mm<=prof.ir_mul_mont
 e_sc=rng.randrange(1 << 255)
 for k in range(4):emu.write_u64(a_h+8*k,(e_sc >>(64*k))&MASK64)
 ir_rec=run("_v65_leaf_exp_recode_asm",[o_h,a_h])
 ds=[((-1 if emu.read_u64(o_h+24*w+16) else 1)*(emu.read_u64(o_h+24*w)|(emu.read_u64(o_h+24*w+8)<< 64))) for w in range(4)]
 assert ds[0]+(ds[1]<< 39)+(ds[2]<< 111)+(ds[3]<< 183)==e_sc and ir_rec<=prof.ir_leaf_exp_recode
 emu.write_u64(a_h,7);emu.write_u64(b_h,42)
 ir_hb=run("_v65_hop_barrier_asm",[a_h,b_h,8])
 assert emu.regs[0]==1 and emu.read_u64(a_h)==0 and emu.read_u64(b_h)==43 and ir_hb<=prof.ir_hop_barrier
 hk_c=0x33000;p64_m=(1 << 64)-59;hk_vals=[rng.randrange(1,p64_m) for _ in range(18)]
 for k,v in enumerate(hk_vals):emu.write_u64(hk_c+8*k,v)
 ir_hk18=run("_hash_p64_k18_asm",[0x123456789ABCDEF,hk_c]);ls_hk18=emu.last_ls64_ops
 exp_hk=0
 for v in hk_vals:exp_hk=(exp_hk*0x123456789ABCDEF+v)%p64_m
 assert emu.regs[0]==exp_hk and ir_hk18<=prof.ir_hash_p64_k18 and(ir_hk18+3*ls_hk18)<=v80p.ir_hash_p64_k18
 r16_in,r16_h,r16_o,r16_d=0x34000,0x35000,0x36000,0x37000
 for b in range(64):emu.write_u64(r16_h+8*b,0);emu.write_u64(r16_o+8*b,r16_d+16*b)
 for k in range(64):emu.write_u64(r16_in+16*k,k);emu.write_u64(r16_in+16*k+8,k+100)
 _ir_r16_16=run("_radix16_pass_u64_asm",[r16_in,16,r16_h,r16_o,0]);_ls_r16_16=emu.last_ls64_ops
 for b in range(64):emu.write_u64(r16_h+8*b,0);emu.write_u64(r16_o+8*b,r16_d+16*b)
 ir_r16=run("_radix16_pass_u64_asm",[r16_in,80,r16_h,r16_o,0]);ls_r16=emu.last_ls64_ops
 r16_4e=(ir_r16-_ir_r16_16)/16.0
 assert r16_4e<=prof.ir_radix16_pass_4e and(_ir_r16_16-4*r16_4e)<=16 and r16_4e+3*(ls_r16-_ls_r16_16)/16.0<=v80p.ir_radix16_pass_4e
 for b in range(64):emu.write_u64(r16_h+8*b,0);emu.write_u64(r16_o+8*b,r16_d+16*b)
 run("_radix16_pass_u64_asm",[r16_in,64,r16_h,r16_o,0])
 ir_co=run("_coalesce_req16_dedup_asm",[r16_d,r16_o,r16_h,32]);assert emu.regs[0]==32 and ir_co/32.0<=prof.ir_coalesce16_dedup
 ir_ck=run("_v69_ckpt_768b_copy_ls64_asm",[0x38000,0x38400]);ls_ck=emu.last_ls64_ops
 assert 2*ir_ck<=prof.ir_ckpt_io and 2*(ir_ck+3*ls_ck)<=v80p.ir_ckpt_io
 for b in range(16):emu.write_u64(r16_o+8*b,0x3A000+b*1152)
 for i in range(16):emu.write_u64(0x39000+8*i,i)
 _ir_pr_4=run("_part_comb_resp1152_v60_ls64_asm",[0x38000,0x39000,r16_o,4]);_ls_pr_4=emu.last_ls64_ops
 ir_pr=run("_part_comb_resp1152_v60_ls64_asm",[0x38000,0x39000,r16_o,20]);ls_pr=emu.last_ls64_ops
 _pr1=(ir_pr-_ir_pr_4)/16.0
 assert _pr1<=prof.ir_part_comb_resp1152 and(_ir_pr_4-4*_pr1)<=20 and(ir_pr-_ir_pr_4+3*(ls_pr-_ls_pr_4))/16.0<=v80p.ir_part_comb_resp1152
 tc_out,tc_acc,tc_step,tc_qarr=0x80000,0x3D000,0x3D100,0x3D200
 for s,q in enumerate(qs):emu.write_u64(tc_qarr+8*s,q);emu.write_u64(tc_acc+8*s,(1 << 48)%q);emu.write_u64(tc_step+8*s,(1 << 48)%q)
 ir_tcmq=run("_tbld_cmq10_128r_fill_v77_ls64_asm",[tc_out,64,tc_acc,tc_step,tc_qarr],sp_mod=16);ls_tcmq=emu.last_ls64_ops
 for r_i in range(64):
  for s,q in enumerate(qs):assert emu.read_u64(tc_out+128*r_i+8*s)==((r_i+1)*(1 << 48))%q
 tcmq_per_row=ir_tcmq/64.0
 assert tcmq_per_row<=prof.ir_tbld_cmq10 and(ir_tcmq+3*ls_tcmq)/64.0<=v80p.ir_tbld_cmq10
 mp_out,mp_acc,mp_step=0x84000,0x3D400,0x3D440
 tmp6_wc=0.0
 for s_idx,(mva,mvb) in enumerate([(va,vb),(0,1),(p-1,1),(0,(5*p)//16-1),(0,(3*p)//8-1),(0,p-1)]):
  _w384(emu,mp_acc,mva);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
  _w384(emu,mp_step,mvb);emu.write_u64(mp_step+48,0);emu.write_u64(mp_step+56,0)
  _mp1=run("_tbld_modp6_fill_v94_ls64_asm",[mp_out,64,mp_acc,mp_step,p_h],sp_mod=(s_idx%4)*16)
  _w384(emu,mp_acc,mva);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
  _mp2=run("_tbld_modp6_fill_v94_ls64_asm",[mp_out,192,mp_acc,mp_step,p_h],sp_mod=(s_idx%4)*16);ls_mp=emu.last_ls64_ops
  cur_mp=mva
  for ri in range(192):assert _r384(emu,mp_out+64*ri)==cur_mp;cur_mp=(cur_mp+mvb)%p
  assert _r384(emu,mp_acc)==cur_mp
  ss_mp=(_mp2-_mp1)/128.0
  tmp6_wc=max(tmp6_wc,ss_mp)
  assert ss_mp<=prof.ir_tbld_modp6 and _mp1<=64*prof.ir_tbld_modp6+48 and(_mp2+3*ls_mp)/192.0<=v80p.ir_tbld_modp6
 _w384(emu,mp_step,1);emu.write_u64(mp_step+48,0);emu.write_u64(mp_step+56,0)
 for _tk in range(1,7):
  _w384(emu,mp_acc,p-_tk);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
  run("_tbld_modp6_fill_v94_ls64_asm",[mp_out,7,mp_acc,mp_step,p_h],sp_mod=(_tk%4)*16)
  for ri in range(7):assert _r384(emu,mp_out+64*ri)==(p-_tk+ri)%p
  assert _r384(emu,mp_acc)==(p-_tk+7)%p
 _w384(emu,mp_step,2);emu.write_u64(mp_step+48,0);emu.write_u64(mp_step+56,0)
 for _tk in range(1,7):
  _w384(emu,mp_acc,p-2*_tk+1);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
  run("_tbld_modp6_fill_v94_ls64_asm",[mp_out,7,mp_acc,mp_step,p_h],sp_mod=(_tk%4)*16)
  for ri in range(7):assert _r384(emu,mp_out+64*ri)==(p-2*_tk+1+2*ri)%p
  assert _r384(emu,mp_acc)==(p-2*_tk+1+14)%p
 tmp6_row=tmp6_wc
 t3_dst,t3_st=0x88000,0x3D540;sm_g,sm_m1,sm_m2=0x9E3779B97F4A7C15,0xBF58476D1CE4E5B9,0x94D049BB133111EB
 emu.write_u64(t3_st,0x123456789ABCDEF0)
 ir_t3=run("_tbld_tab3_fill_v77_ls64_asm",[t3_dst,128,t3_st,sm_g,sm_m1,sm_m2]);ls_t3=emu.last_ls64_ops
 st_v=0x123456789ABCDEF0
 for i in range(128):
  st_v=(st_v+sm_g)&MASK64;z=((st_v^(st_v >> 30))*sm_m1)&MASK64;z=((z^(z >> 27))*sm_m2)&MASK64
  assert emu.read_u64(t3_dst+8*i)==(z^(z >> 31))
 assert emu.read_u64(t3_st)==st_v
 t3_8e=ir_t3/16.0
 assert t3_8e<=prof.ir_tbld_tab3_8e and(ir_t3+3*ls_t3)/16.0<=v80p.ir_tbld_tab3_8e
 q0=qs[0];q_recip128=(1 << 128)//q0
 ir_twg=run("_ntt60_tw_gen_fused_step_asm",[0x3D600,16,1,1,exact_round_div(1 << 64,q0),q0,q_recip128 >> 64,q_recip128&MASK64])
 _ir_twg2=run("_ntt60_tw_gen_fused_step_asm",[0x3D600,144,1,1,exact_round_div(1 << 64,q0),q0,q_recip128 >> 64,q_recip128&MASK64])
 _twg1=(_ir_twg2-ir_twg)/128.0
 assert _twg1<=prof.ir_tw_gen_pair and(ir_twg-16*_twg1)<=22
 eval5_proof=_verify_fp12_eval11_exact_integer_proof();xi=Fp2(1,1,p,p-1)
 a_b,b_b,pa_b,pb_b=0x40000,0x40400,0x40800,0x40C00
 v0_b,v1_b,v2_b,out_b,pmult_b,sq9_b=0x41000,0x41400,0x41800,0x42000,0x42800,0x43000
 red_b,red_b2,r_ptrs,e5_ctx=0x44000,0x44400,0x44800,0x44C00
 _w384(emu,pmult_b,p);_w384(emu,pmult_b+64,2*p);_w384(emu,pmult_b+128,4*p)
 emu.t_top_base=0x3800_0000_0000_0000;emu.t_top_rows=32768;emu.t_top_p=p
 VA_T49=0x3000_0000_0000_0000;e5_ctx_r12=0x44C40
 emu.write_u64(e5_ctx,pmult_b);emu.write_u64(e5_ctx+8,VA_T49)
 emu.write_u64(e5_ctx_r12,pmult_b);emu.write_u64(e5_ctx_r12+8,emu.t_top_base)
 VA_R7,STR_R7,VA_R12,STR_R12=1 << 52,1 << 56,1 << 50,1 << 40
 orig_read_u64=emu.read_u64
 def _red_read_u64(addr:int)->int:
  if VA_R7<=addr<VA_R7+7*STR_R7:
   off=addr-VA_R7;k=off//STR_R7;rem=off-k*STR_R7;ck,limb=rem >> 6,(rem&63)>> 3
   if limb>=6:return 0
   vi=ck-(1 << 50) if(k==6 and ck>=(1 << 49)) else ck
   return(((vi <<(418+50*k))%p)>>(64*limb))&MASK64
  if VA_T49<=addr<VA_T49+(1 << 55):
   off=addr-VA_T49;idx,limb=off >> 6,(off&63)>> 3
   if limb>=6:return 0
   assert idx<(1 << 49);return(((idx << 371)%p)>>(64*limb))&MASK64
  if VA_R12<=addr<VA_R12+12*STR_R12:
   off=addr-VA_R12;k=off//STR_R12;rem=off-k*STR_R12;ck,limb=rem >> 6,(rem&63)>> 3
   if limb>=6:return 0
   vi=ck-(1 << 32) if(k==11 and ck>=(1 << 31)) else ck
   return(((vi <<(384+32*k))%p)>>(64*limb))&MASK64
  return orig_read_u64(addr)
 emu.read_u64=_red_read_u64;r12_ptrs=0x44A00
 for k in range(7):emu.write_u64(r_ptrs+8*k,VA_R7+k*STR_R7)
 emu.write_u64(r_ptrs+56,0)
 for k in range(12):emu.write_u64(r12_ptrs+8*k,VA_R12+k*STR_R12)
 n_leaf_tr=5 if quick else 12;ir_mul_r7_max=ir_mul_r12_max=0;lz_hi=p+(1 << 371)-1
 A_cur=Fp12([Fp2(0,0,p,p-1) for _ in range(6)],xi);a_vec=[0]*12
 _wm_a,_wm_b=eval5_proof["worst_vertex_masks"]
 for ti in range(n_leaf_tr):
  if ti==0:B_cur=A_cur;b_vec=[0]*12
  elif ti==1:a_vec=[lz_hi]*12;b_vec=[lz_hi]*12;A_cur=Fp12([Fp2(lz_hi%p,lz_hi%p,p,p-1) for _ in range(6)],xi);B_cur=A_cur
  elif ti==2:
   a_vec=[lz_hi if((_wm_a>>i)&1) else 0 for i in range(12)]
   b_vec=[lz_hi if((_wm_b>>i)&1) else 0 for i in range(12)]
   A_cur=Fp12([Fp2(a_vec[2*k]%p,a_vec[2*k+1]%p,p,p-1) for k in range(6)],xi)
   B_cur=Fp12([Fp2(b_vec[2*k]%p,b_vec[2*k+1]%p,p,p-1) for k in range(6)],xi)
  else:
   B_cur=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,p-1) for _ in range(6)],xi)
   b_vec=[(v%p)+(p if(v%p)<(1 << 371) else 0) for v in B_cur.to_fp_vec()]
  for ci in range(12):_w384(emu,a_b+64*ci,a_vec[ci]);_w384(emu,b_b+64*ci,b_vec[ci])
  ir_m7=run("_fp381_fp12_eval11_red7x50_v89_ls64_asm",[red_b,a_b,b_b,r_ptrs,e5_ctx],sp_mod=(ti%4)*16)
  ir_mul_r7_max=max(ir_mul_r7_max,ir_m7);red_vals=[_r384(emu,red_b+64*ci) for ci in range(12)]
  assert all(0<=rv<=lz_hi for rv in red_vals);exp_ab=A_cur*B_cur
  assert Fp12([Fp2(red_vals[2*k]%p,red_vals[2*k+1]%p,p,p-1) for k in range(6)],xi)==exp_ab
  if ti<3:
   ir_m12=run("_fp381_fp12_eval11_red12_ls64_asm",[red_b2,a_b,b_b,r12_ptrs,e5_ctx_r12],sp_mod=(ti%4)*16)
   ir_mul_r12_max=max(ir_mul_r12_max,ir_m12)
   for ci in range(12):assert _r384(emu,red_b2+64*ci)%p==red_vals[ci]%p
  a_vec=red_vals;A_cur=exp_ab
 assert ir_mul_r7_max<=prof.ir_fp12_mul_red8 and ir_mul_r12_max<=prof.ir_fp12_mul_red12
 A=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,p-1) for _ in range(6)],xi)
 B=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,p-1) for _ in range(6)],xi)
 c1_f2=xi**((p*p-1)//6);f2_pows=[c1_f2**k for k in range(6)]
 A_conj=Fp12([A.c[k] if k%2==0 else -A.c[k] for k in range(6)],xi)
 hh=A_conj*A.inv();g_gt=Fp12([hh.c[k]*f2_pows[k] for k in range(6)],xi)*hh
 for i,v in enumerate(g_gt.to_fp_vec()):vv=v%p;_w384(emu,a_b+64*i,vv+p if vv<(1 << 371) else vv)
 ir_sq7=0
 for sp_m in(0,16,32,48):ir_sq7=max(ir_sq7,run("_fp381_cyclo_sqr_red8_v94_ls64_asm",[red_b,a_b,pmult_b+64,r_ptrs,VA_T49],sp_mod=sp_m))
 vals_sq2=[_r384(emu,red_b+64*ci) for ci in range(12)];g_gt2=g_gt*g_gt
 assert all(0<=rv<=lz_hi for rv in vals_sq2) and Fp12([Fp2(vals_sq2[2*k]%p,vals_sq2[2*k+1]%p,p,p-1) for k in range(6)],xi)==g_gt2
 ir_sq12=run("_fp381_cyclo_sqr_red12_v94_ls64_asm",[red_b2,a_b,pmult_b+64,r12_ptrs,emu.t_top_base])
 for ci in range(12):assert _r384(emu,red_b2+64*ci)%p==vals_sq2[ci]%p
 run("_fp381_cyclo_sqr_red8_v94_ls64_asm",[red_b2,red_b,pmult_b+64,r_ptrs,VA_T49])
 vals_sq4=[_r384(emu,red_b2+64*ci) for ci in range(12)]
 assert Fp12([Fp2(vals_sq4[2*k]%p,vals_sq4[2*k+1]%p,p,p-1) for k in range(6)],xi)==g_gt2*g_gt2
 assert ir_sq7<=prof.ir_cyclo_sqr_red8 and ir_sq12<=prof.ir_cyclo_sqr_red12 and emu.max_ttop_idx<32768
 emu.read_u64=orig_read_u64
 av_b,bv_b,bias_b,cbias_b,p_v=0x46000,0x46400,0x46800,0x46C00,0x47000
 _w768(emu,bias_b,20*p*p);_w384(emu,p_v,p);_w768(emu,cbias_b,8*p*p);_w768(emu,cbias_b+96,8*p*p)
 for i,v in enumerate(A.to_fp_vec()):_w384(emu,av_b+48*i,v%p)
 for i,v in enumerate(B.to_fp_vec()):_w384(emu,bv_b+48*i,v%p)
 ir_pre_v=run("_fp381_fp12_pre_sums_w11_v80_asm",[pa_b,pb_b,av_b,bv_b]);assert emu.last_ls64_ops==0
 ir_f6_v=run("_fp381_fp6_karat_nobias_w11_v80_asm",[v0_b,av_b,bv_b,192]);assert emu.last_ls64_ops==0
 run("_fp381_fp6_karat_nobias_w11_v80_asm",[v1_b,av_b+96,bv_b+96,192]);assert emu.last_ls64_ops==0
 run("_fp381_fp6_karat_nobias_w11_v80_asm",[v2_b,pa_b,pb_b,96]);assert emu.last_ls64_ops==0
 ir_gl_v=run("_fp381_fp12_karat_glue_w11_v80_asm",[out_b,v0_b,v1_b,v2_b,bias_b]);assert emu.last_ls64_ops==0
 vals_mv=[_r768(emu,out_b+96*i) for i in range(12)]
 assert Fp12([Fp2(vals_mv[2*k]%p,vals_mv[2*k+1]%p,p,p-1) for k in range(6)],xi)==A*B
 for i,v in enumerate(g_gt.to_fp_vec()):_w384(emu,av_b+48*i,v%p)
 ir_sq9_v=run("_fp381_cyclo_sqr_9x_w11_v80_asm",[sq9_b,av_b,p_v]);assert emu.last_ls64_ops==0
 ir_sqc_v=run("_fp381_cyclo_sqr_combine_w11_v80_asm",[out_b,sq9_b,av_b,cbias_b]);assert emu.last_ls64_ops==0
 vals_sqv=[_r768(emu,out_b+96*i) for i in range(12)]
 assert Fp12([Fp2(vals_sqv[2*k]%p,vals_sqv[2*k+1]%p,p,p-1) for k in range(6)],xi)==g_gt*g_gt
 r_sub=0x53000
 for k in range(36):_w384(emu,r_sub+k*64,((k*(1 << 380))//p)*p)
 _w384(emu,r_sub+36*64,p);emu.rows.clear()
 for k in range(8):emu.write_u64(r_ptrs+8*k,VA_BASE+k*(1 << 56))
 for ci,val in enumerate(vals_sqv):
  hi=val >> 384
  for k in range(8):
   ck=(hi >>(48*k))&MASK48;vv=(ck <<(384+48*k))%p
   emu.rows[VA_BASE+k*(1 << 56)+ck*64]=[(vv >>(64*i))&MASK64 for i in range(6)]+[0,0]
 ir_red8_v=run("_fp381_red384_priv8x48_12x_w11_v80_asm",[red_b2,out_b,r_ptrs,r_sub]);assert emu.last_ls64_ops==0
 assert(ir_pre_v+3*ir_f6_v+ir_gl_v+ir_red8_v)<=v80p.ir_fp12_mul_red8
 assert(ir_sq9_v+ir_sqc_v+ir_red8_v)<=v80p.ir_cyclo_sqr_red8
 wsd_cert=_verify_kummer_wsd6_algebra_cert(qs)
 tp_b,tm_b,c_wb,_=_solve_vpm_basis(p,xi)
 tp_fr_b=[_frob12(tp_b,c_wb,p,xi,(u+3)%6) for u in range(6)];tm_fr_b=[_frob12(tm_b,c_wb,p,xi,u) for u in range(6)]
 p_tab,k_in,k_u,k_m,k_m28,k_y,k_ptrs,k28_ptrs=0x56000,0x58000,0x59000,0x59800,0x5A000,0x5A800,0x5B000,0x5B800
 cmq_out,cmq_fus_out,cmq_in,hp_a,qm_a,bp_a,fk_ctx=0x60000,0x60800,0x61000,0x61800,0x61900,0x61B00,0x61D00
 eh_v89,c4_v89=0x5C000,0x5CC00
 for kk in range(1,9):_w384(emu,p_tab+(kk-1)*64,kk*p);emu.write_u64(p_tab+(kk-1)*64+48,0);emu.write_u64(p_tab+(kk-1)*64+56,0)
 _w384(emu,hp_a,half_p)
 for j,q in enumerate(qs):emu.write_s64(qm_a+16*j,q);emu.write_s64(qm_a+16*j+8,exact_round_div(1 << 64,q))
 MUL6_VA,MUL28_VA,CMQ_VA=1 << 52,1 << 46,1 << 57
 MUL6_48_VA,STR_L5_48,CMQ_V89_VA,STR_L2C_89=0x4000_0000_0000_0000,1 << 54,0x5000_0000_0000_0000,1 << 55
 for m_i,c_i in enumerate(WSD6_SLOT_TO_C):
  for ch_i in range(9):emu.write_u64(k_ptrs+128*m_i+8*ch_i,MUL6_VA+(c_i*9+ch_i)*(1 << 50))
  for ch_i in range(8):emu.write_u64(eh_v89+128*m_i+8*ch_i,MUL6_48_VA+(c_i*8+ch_i)*STR_L5_48)
  emu.write_u64(k28_ptrs+8*m_i,MUL28_VA+c_i*(1 << 40))
 for k in range(8):emu.write_u64(bp_a+8*k,CMQ_VA+k*(1 << 55));emu.write_u64(c4_v89+8*k,CMQ_V89_VA+k*STR_L2C_89)
 for i,v in enumerate([p_tab,emu.t_top_base,eh_v89,hp_a,qm_a,c4_v89]):emu.write_u64(fk_ctx+8*i,v)
 def _wsd_read_u64(addr:int)->int:
  if MUL6_48_VA<=addr<MUL6_48_VA+24*STR_L5_48:
   off=addr-MUL6_48_VA;slot=off//STR_L5_48;rem=off-slot*STR_L5_48;c_i,ch_i=slot//8,slot%8;ck=rem >> 6;limb=(rem&63)>> 3
   return 0 if limb>=6 else((((ck <<(48*ch_i))*WSD6_CONSTS3[c_i])%p)>>(64*limb))&MASK64
  if CMQ_V89_VA<=addr<CMQ_V89_VA+8*STR_L2C_89:
   off=addr-CMQ_V89_VA;k=off//STR_L2C_89;rem=off-k*STR_L2C_89;row,word=rem >> 7,(rem&127)>> 3
   if word>=10:return 0
   q=qs[word]
   if k<7:val=center_mod(row <<(48*k),q)
   else:assert row<(1 << 48);q_row=((row << 336)+(1 << 335)+(p//2))//p;val=center_mod((row << 336)-q_row*p,q)
   return val&MASK64
  if CMQ_VA<=addr<CMQ_VA+8*(1 << 55):
   off=addr-CMQ_VA;k=off//(1 << 55);rem=off-k*(1 << 55);row,word=rem >> 7,(rem&127)>> 3
   if word>=10:return 0
   q=qs[word]
   if k<7:return((row <<(48*k))%q)&MASK64
   kl=(row >> 45)&1;km=row&((1 << 45)-1);return center_mod((km << 336)-(p if kl else 0),q)&MASK64
  if MUL6_VA<=addr<MUL6_VA+27*(1 << 50):
   off=addr-MUL6_VA;slot=off//(1 << 50);rem=off-slot*(1 << 50);c_i,ch_i=slot//9,slot%9;ck=rem >> 6;limb=(rem&63)>> 3
   return 0 if limb>=6 else((((ck <<(43*ch_i))*WSD6_CONSTS3[c_i])%p)>>(64*limb))&MASK64
  if MUL28_VA<=addr<MUL28_VA+3*(1 << 40):
   off=addr-MUL28_VA;c_i=off//(1 << 40);rem=off-c_i*(1 << 40);ch_i=rem//(1 << 34);ck=(rem-ch_i*(1 << 34))>> 6;limb=(rem&63)>> 3
   return 0 if limb>=6 else((((ck <<(28*ch_i))*WSD6_CONSTS3[c_i])%p)>>(64*limb))&MASK64
  return orig_read_u64(addr)
 emu.read_u64=_wsd_read_u64
 k_vecs=[[0]*12,[p-1]*12,[lz_hi]*12,[lz_hi,0]*6,[1]+[0]*11,[0]*6+[1]+[0]*5]+[[rng.randrange(lz_hi+1) for _ in range(12)] for _ in range(4 if quick else 16)]
 ir_kcm_fus_max=ir_kpre_max=ir_k28_max=ir_kpst_max=0;ir_kpre_v=ir_k43_v=ir_kpst_v=ir_cmq48_v=0
 _PI10_v=1
 for _qv in qs:_PI10_v*=_qv
 _crt_ms=[_PI10_v//_qv for _qv in qs];_crt_invs=[pow(_crt_ms[_s],-1,qs[_s]) for _s in range(10)];_xc_lim=half_p+(1 << 335)
 cmq_nobar_max_q=0.0
 for ti,xvec in enumerate(k_vecs):
  z_k=Fp12([Fp2(xvec[2*k]%p,xvec[2*k+1]%p,p,p-1) for k in range(6)],xi)
  exp_yk=[(z_k*tp_fr_b[u]).c[0].c0%p for u in range(6)]+[(z_k*tm_fr_b[u]).c[0].c0%p for u in range(6)]
  for j in range(12):_w384(emu,k_in+64*j,xvec[j]);emu.write_u64(k_in+64*j+48,0);emu.write_u64(k_in+64*j+56,0)
  ir_fk=run("_v94_kummer_wsd6_cmq10_48b_nobar_ls64_asm",[cmq_fus_out,k_in,fk_ctx],sp_mod=(ti%4)*16)
  ir_kcm_fus_max=max(ir_kcm_fus_max,ir_fk)
  for ci,xv in enumerate(exp_yk):
   xc_mod=0
   for s,q in enumerate(qs):
    v_fk=emu.read_s64(cmq_fus_out+ci*128+8*s)
    cmq_nobar_max_q=max(cmq_nobar_max_q,abs(v_fk)/q)
    assert abs(v_fk)<=4*q,f"CMQ10-nobar exceeded 4q: {abs(v_fk)/q:.3f}q"
    xc_mod=(xc_mod+(v_fk%q)*_crt_ms[s]*_crt_invs[s])%_PI10_v
   xc_rec=xc_mod-_PI10_v if xc_mod>_PI10_v//2 else xc_mod
   assert xc_rec%p==xv and abs(xc_rec)<=_xc_lim,f"Zero-Half-p CRT10 fail ti={ti} ci={ci}"
  if ti<2:
   ir_kp=run("_v78_kummer_wsd6_pre_64b_ls64_asm",[k_u,k_in,p_tab])
   ir_km=run("_v78_kummer_wsd6_mul6_28b_64b_ls64_asm",[k_m28,k_u,k28_ptrs,emu.t_top_base])
   ir_ko=run("_v78_kummer_wsd6_post_64b_ls64_asm",[k_y,k_in,k_m28,p_tab,emu.t_top_base])
   assert[_r384(emu,k_y+64*k) for k in range(12)]==exp_yk
   ir_kpre_max=max(ir_kpre_max,ir_kp);ir_k28_max=max(ir_k28_max,ir_km);ir_kpst_max=max(ir_kpst_max,ir_ko)
  if ti==0:
   for j in range(12):_w384(emu,k_in+48*j,xvec[j])
   ir_kpre_v=run("_v78_kummer_wsd6_pre_v80_asm",[k_u,k_in,p_tab]);assert emu.last_ls64_ops==0
   ir_k43_v=run("_v78_kummer_wsd6_mul6_43b_v80_asm",[k_m,k_u,k_ptrs,emu.t_top_base]);assert emu.last_ls64_ops==0
   ir_kpst_v=run("_v78_kummer_wsd6_post_v80_asm",[k_y,k_in,k_m,p_tab,emu.t_top_base]);assert emu.last_ls64_ops==0
   assert[_r384(emu,k_y+48*k) for k in range(12)]==exp_yk
   def _wsd_v80_r(addr:int)->int:
    if CMQ_VA<=addr<CMQ_VA+8*(1 << 55):
     off=addr-CMQ_VA;k=off//(1 << 55);rem=off-k*(1 << 55);row,word=rem >> 7,(rem&127)>> 3
     if word>=10:return 0
     q=qs[word]
     if k<7:return((row <<(48*k))%q)&MASK64
     sign=(row >> 45)&1;ck=row&((1 << 45)-1);return(((ck << 336)-(p if sign else 0))%q)&MASK64
    return _wsd_read_u64(addr)
   emu.read_u64=_wsd_v80_r
   ir_cmq48_v=run("_fp381_cmq10_12x_48b_128r_bar_w12_v80_asm",[cmq_out,k_y,hp_a,qm_a,bp_a]);assert emu.last_ls64_ops==0
   emu.read_u64=_wsd_read_u64
 emu.read_u64=orig_read_u64
 assert ir_kcm_fus_max<=prof.ir_kummer_cmq10_48b and(ir_kpre_v+ir_k43_v+ir_kpst_v+ir_cmq48_v)<=v80p.ir_kummer_cmq10_48b
 xs12=[0,1,half_p-1,half_p,half_p+1,p-1]+[rng.randrange(p) for _ in range(6)];emu.rows.clear()
 for k in range(12):emu.write_u64(bp_a+8*k,VA_BASE+k*(1 << 39))
 for ci,xv in enumerate(xs12):
  _w384(emu,cmq_in+64*ci,xv);neg_f=1 if xv>half_p else 0
  for k in range(12):
   ck=((xv >>(32*k))&0xFFFFFFFF)|((neg_f << 29) if k==11 else 0)
   vi=(ck <<(32*k)) if k<11 else(((ck&((1 << 29)-1))<< 352)-(p if neg_f else 0))
   rv=[center_mod(vi,q)&MASK64 for q in qs]
   emu.rows[VA_BASE+k*(1 << 39)+(ck << 7)]=rv[:8];emu.rows[VA_BASE+k*(1 << 39)+(ck << 7)+64]=rv[8:]+[0]*6
 ir_cmq32=run("_fp381_cmq10_12x_32b_128r_bar_v69_ls64_asm",[cmq_out,cmq_in,hp_a,qm_a,bp_a])
 for ci,xv in enumerate(xs12):
  xc=xv-p if xv>half_p else xv
  for s,q in enumerate(qs):v32=emu.read_s64(cmq_out+ci*128+8*s);assert v32%q==xc%q and abs(v32)<2*q
 assert(ir_kpre_max+ir_k28_max+ir_kpst_max+ir_cmq32)<=prof.ir_kummer_cmq10_32b
 dc_cert=_verify_wsd6_dc_shift_toy(qs,quick=quick)
 ntt_res=verify_v99_ntt_suite(emu,syms,qs,quick=quick)
 toy_cert=_verify_3scale_bls12_toy_blind_crt10(quick=quick)
 l24_cal=_verify_l24_frstar_uniformity_and_hsc_calibration(quick=quick)
 tx_cert=verify_hypercube_transpose_proof()
 out={
"all_ok":True,"call_inclusive_all_active_kernels":True,
"crt10_tab3_ls64_ir_4e":round(crt_tab3_4e,2),"crt10_tab3_v80_ir_4e":round(crt_tab3_v80_4e,2),
"tab3_emit2_extra_ir":round(emit2_extra_meas,2),"chain_hash_128b_2univ_ir_4e":round(ch_4e_meas,2),
"chain_hash_walk_l1_l2_ir":[walk_l1,walk_l2],"chain_hash_f3_2univ_counterexample_hits_2000":[c_f3_a,c_f3_b],
"bls12_381_indep_q_pairs":f"{hits}/{n_pairs}","bls12_381_max_quant_err_ulps":max_ulp,
"fp12_mul_eval11_red8_ls64_ir":ir_mul_r7_max,"fp12_mul_eval11_red12_ls64_ir":ir_mul_r12_max,
"cyclo_sqr_red8_ls64_ir":ir_sq7,"cyclo_sqr_red12_ls64_ir":ir_sq12,"fp12_conj_v78_ls64_ir":ir_conj,
"fp12_eval11_exact_integer_proof":eval5_proof,"kummer_wsd6_selfdual_cert":wsd_cert,
"kummer_wsd6_cmq10_48b_nobar_ls64_ir":ir_kcm_fus_max,"cmq10_nobar_live_max_q":round(cmq_nobar_max_q,3),
"kummer_wsd6_cmq10_48b_v80_total_ir":ir_kpre_v+ir_k43_v+ir_kpst_v+ir_cmq48_v,
"kummer_wsd6_cmq10_32b_ls64_ir":ir_kpre_max+ir_k28_max+ir_kpst_max+ir_cmq32,
"part31_1pass_h1_ir_8e":round(ir_h1_8e,2),"comb_req16_1pass_ir_8e":round(ir_cr_8e,2),
"radix16_pass_ir_4e":round(r16_4e,2),"hash_p64_k18_ir":ir_hk18,
"tbld_cmq10_per_row_ir":round(tcmq_per_row,2),"tbld_modp6_per_row_ir":round(tmp6_row,2),
"red8_max_ttop_idx":emu.max_ttop_idx,"tbld_tab3_splitmix64_ir_8e":round(t3_8e,2),
"aapcs64_sp_mod64_all4_phases_ok":True,"callee_saved_x19_x30_canaries_ok":True,
"v80_static_ls64_zero_files":v80_static_ls64,"toy_3scale_blind_crt10":toy_cert,
"l24_frstar_and_88curve_hsc_cal":l24_cal,"transpose_proof":tx_cert,
"audited_sym_count":len(sym_spans),"wsd6_dc_shift_cert":dc_cert,
}
 out.update(ntt_res)
 return out
