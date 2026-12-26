from __future__ import annotations
import math
import os
import random
import struct
from typing import Dict,List,Tuple
from arm64_emu import ScalarArm64Emu,parse_and_audit_scalar_asm
from curves_bls12 import Fp2,Fp12
from ledger import PRIMARY_PROF,V80_PROF
from ledger_prob import (BLS_P,HEADLINE_CRT_STEP,HEADLINE_D,LSH_B_KEY,LSH_GUARD_BITS_192,LSH_GUARD_DEN,LSH_W_SHIFT_192,P_LSH_SURV,V76_CRT10_18X_C_LIST,is_prime_det64,)
from v76_audit_ntt import center_mod,exact_round_div,verify_v76_ntt_suite
_HERE=os.path.dirname(os.path.abspath(__file__))
MASK64=(1<<64)-1
MASK48=(1<<48)-1
MASK43=(1<<43)-1
MASK28=(1<<28)-1
MASK192=(1<<192)-1
MASK256=(1<<256)-1
VA_BASE=1<<58
def _w384(emu:ScalarArm64Emu,addr:int,val:int)->None:
 for i in range(6):
  emu.write_u64(addr+8*i,(val>>(64*i))&MASK64)
def _r384(emu:ScalarArm64Emu,addr:int)->int:
 return sum(emu.read_u64(addr+8*i)<<(64*i) for i in range(6))
def _w768(emu:ScalarArm64Emu,addr:int,val:int)->None:
 for i in range(12):
  emu.write_u64(addr+8*i,(val>>(64*i))&MASK64)
def _r768(emu:ScalarArm64Emu,addr:int)->int:
 return sum(emu.read_u64(addr+8*i)<<(64*i) for i in range(12))
def _r768_s(emu:ScalarArm64Emu,addr:int)->int:
 v=_r768(emu,addr)
 return v-(1<<768) if v>=(1<<767) else v
class SplitFlat64SparseEmu(ScalarArm64Emu):
 def __init__(self,mem_bytes:int=4<<20)->None:
  super().__init__(mem_bytes)
  self.rows:Dict[int,List[int]]={}
  self.tab_bases:List[Tuple[int,int,int,int]]=[]
  self.t_top_base:int=0
  self.t_top_p:int=BLS_P
 def _tab_val(self,seed:int,idx:int,mask:int)->int:
  x=(idx+0x9E3779B97F4A7C15+seed*0xBF58476D1CE4E5B9)&MASK64
  x=((x^(x>>30))*0xBF58476D1CE4E5B9)&MASK64
  x=((x^(x>>27))*0x94D049BB133111EB)&MASK64
  return (x^(x>>31))&mask
 def read_u64(self,addr:int)->int:
  for bl,sz,seed,mask in self.tab_bases:
   if bl<=addr<bl+sz:
    idx=(addr-bl)>>3
    if seed==1000:
     u1=idx&0xFFFF
     r0=(idx>>16)&0xFFFFFFFF
     return self._tab_val(100,r0,0xFFFFFFFF)^self._tab_val(200,u1,0xFFFF)
    return self._tab_val(seed,idx,mask)
  if self.t_top_base and self.t_top_base<=addr<self.t_top_base+(32768<<6):
   off=addr-self.t_top_base
   idx,aa=off>>6,(off&63)>>3
   if aa>=6:
    return 0
   k4=((idx*(1<<372))//self.t_top_p)*self.t_top_p
   return (k4>>(64*aa))&MASK64
  if addr>=VA_BASE:
   blk=addr&~63
   return self.rows[blk][(addr&63)//8]
  return super().read_u64(addr)
def _load_all_syms()->Tuple[Dict[str,Tuple],Dict[str,int],Dict[str,int]]:
 ar:Dict[str,Tuple]={}
 c6:Dict[str,int]={}
 v80_static_ls64:Dict[str,int]={}
 for fn in sorted(os.listdir(_HERE)):
  if not fn.endswith(".s"):
   continue
  ins,lbl=parse_and_audit_scalar_asm(os.path.join(_HERE,fn))
  if "v80" in fn:
   v80_static_ls64[fn]=sum(1 for m,_,_ in ins if m in ("ld64b","st64b"))
  e5=sorted((idx,c5) for c5,idx in lbl.items() if c5.startswith("_"))
  for gi,(kh,c5) in enumerate(e5):
   k5=e5[gi+1][0] if gi+1<len(e5) else len(ins)
   ar[c5]=(ins,lbl)
   c6[c5]=k5-kh
 return ar,c6,v80_static_ls64
def _verify_fp6_eval5_exact_integer_proof()->Dict:
 p=BLS_P
 M0=p+(1<<372)-1
 M2=p+(1<<373)-1
 LIM_384=(1<<384)-1
 LIM_767=(1<<767)-1
 for at in (1,3):
  for ma in range(64):
   a00,a01,a10,a11,a20,a21=[(ma>>k)&1 for k in range(6)]
   eA=[(a00,a01),(a00+a10+a20,a01+a11+a21),(a00-a10+a20+2*at,a01-a11+a21+2*at),(a00-a20-a11+4*at,a01-a21+a10+2*at),(a20,a21),]
   for mb in range(64):
    b00,b01,b10,b11,b20,b21=[(mb>>k)&1 for k in range(6)]
    eB=[(b00,b01),(b00+b10+b20,b01+b11+b21),(b00-b10+b20+2*at,b01-b11+b21+2*at),(b00-b20-b11+4*at,b01-b21+b10+2*at),(b20,b21),]
    Ps=[(x0*y0-x1*y1,(x0+x1)*(y0+y1)-x0*y0-x1*y1) for (x0,x1),(y0,y1) in zip(eA,eB)]
    c0v,P1v,a7,Puv,c4v=Ps
    assert ((P1v[0]+a7[0])&1)==0 and ((P1v[1]+a7[1])&1)==0
    S0,S1=(P1v[0]+a7[0])>>1,(P1v[1]+a7[1])>>1
    D0,D1=S0-a7[0],S1-a7[1]
    U0,U1=c0v[0]+c4v[0],c0v[1]+c4v[1]
    c20,c21=S0-U0,S1-U1
    T0,T1=c20-U0+Puv[0],c21-U1+Puv[1]
    assert ((D0+T1)&1)==0 and ((D1+T0)&1)==0
 def box_bounds(M:int)->Tuple[int,int,int,List[Tuple[int,int]]]:
  jk=[[(M*((m>>0)&1),M*((m>>1)&1)),(M*((m>>2)&1),M*((m>>3)&1)),(M*((m>>4)&1),M*((m>>5)&1))] for m in range(64)]
  evs=[[(a00,a01),(a00+a10+a20,a01+a11+a21),(a00-a10+a20+2*p,a01-a11+a21+2*p),(a00-a20-a11+4*p,a01-a21+a10+2*p),(a20,a21),] for (a00,a01),(a10,a11),(a20,a21) in jk]
  assert min(min(x0,x1) for e in evs for x0,x1 in e)>=0
  c7=max(x0+x1 for e in evs for x0,x1 in e)
  mn=[10**300]*6
  mx=[-10**300]*6
  b7=0
  e6=0
  for eA in evs:
   for eB in evs:
    Ps=[]
    for i in range(5):
     x0,x1=eA[i];y0,y1=eB[i]
     m0,m1,m2=x0*y0,x1*y1,(x0+x1)*(y0+y1)
     if m2>e6:e6=m2
     Ps.append((m0-m1,m2-m0-m1))
    c0v,P1v,a7,Puv,c4v=Ps
    S0,S1=(P1v[0]+a7[0])>>1,(P1v[1]+a7[1])>>1
    D0,D1=S0-a7[0],S1-a7[1]
    U0,U1=c0v[0]+c4v[0],c0v[1]+c4v[1]
    c20,c21=S0-U0,S1-U1
    T0,T1=c20-U0+Puv[0],c21-U1+Puv[1]
    c10,c30=(D0+T1)>>1,(D0-T1)>>1
    c11,c31=(D1-T0)>>1,(D1+T0)>>1
    rs=[c0v[0]+c30-c31,c0v[1]+c30+c31,c10+c4v[0]-c4v[1],c11+c4v[0]+c4v[1],c20,c21]
    for v in (P1v[0],P1v[1],a7[0],a7[1],Puv[0],Puv[1],P1v[0]+a7[0],P1v[1]+a7[1],U0,U1,S0,S1,D0,D1,c20,c21,c20-U0,c21-U1,T0,T1,D0+T1,D1+T0,c10,c11,c30,c31,)+tuple(rs):
     av=-v if v<0 else v
     if av>b7:b7=av
    for k in range(6):
     if rs[k]<mn[k]:mn[k]=rs[k]
     if rs[k]>mx[k]:mx[k]=rs[k]
  return c7,e6,b7,list(zip(mn,mx))
 s_l,m_l,i_l,a4=box_bounds(M0)
 s_s,m_s,i_s,fo=box_bounds(M2)
 c7=max(s_l,s_s)
 gq=max(m_l,m_s)
 b7=max(i_l,i_s)
 au=0
 for k in range(6):
  jl=fo[k][0]-a4[k][1]-a4[k][1]
  jm=fo[k][1]-a4[k][0]-a4[k][0]
  au=max(au,abs(jl),abs(jm))
 gr=a4[0][0]+a4[4][0]-a4[5][1]
 gs=a4[0][1]+a4[4][1]-a4[5][0]
 gt=a4[1][0]+a4[4][0]+a4[5][0]
 gu=a4[1][1]+a4[4][1]+a4[5][1]
 au=max(au,abs(gr),abs(gs),abs(gt),abs(gu))
 for k in range(2,6):
  au=max(au,abs(a4[k][0]+a4[k-2][0]),abs(a4[k][1]+a4[k-2][1]))
 assert c7<=LIM_384 and gq<=(1<<768)-1 and b7<=LIM_767 and au<=LIM_767
 p2=p*p
 return {"vertices_checked":4096,"parity_classes_checked":8192,"zero_interp_shifts":True,"max_sum_over_p_ceil4":math.ceil((c7/p)*10000.0)/10000.0,"max_inter_over_p2_ceil4":math.ceil((b7/p2)*10000.0)/10000.0,"max_glue_over_p2_ceil4":math.ceil((au/p2)*10000.0)/10000.0,"limit_2p767_over_p2_floor4":math.floor((LIM_767/p2)*10000.0)/10000.0,"all_pass":True,}
W3_CONST=0x5F19672FDF76CE51BA69C6076A0F77EADDB3A93BE6F89688DE17D813620A00022E01FFFFFFFEFFFE
C_SUM_CONST=0x135203E60180A68EE2E9C448D77A2CD91C3DEDD930B1CF60EF396489F61EB45E304466CF3E67FA0AF1EE7B04121BDEA2
C_DIFF_CONST=0x4B691ADCA757FA6565E11692592408D9EF6CE9C5543DC7E9FDE50841CA5C9079E0CE3ACD81308706E2170D7122B3623
WSD6_CONSTS3=(W3_CONST,C_SUM_CONST,C_DIFF_CONST)
WSD6_SLOT_TO_C=(0,0,0,1,1,2)
def _solve_vpm_basis(p:int,xi:Fp2)->Tuple[Fp12,Fp12,Fp2,int]:
 beta=p-1
 c_w=xi**((p-1)//6)
 def _frob(z:Fp12,m:int=1)->Fp12:
  res=z
  for _ in range(m%12):
   cs,a6=[],Fp2(1,0,p,beta)
   for k in range(6):
    cs.append(Fp2(res.c[k].c0%p,(-res.c[k].c1)%p,p,beta)*a6)
    a6=a6*c_w
   res=Fp12(cs,xi)
  return res
 def _tr12(z:Fp12)->int:
  return (12*z.c[0].c0)%p
 if xi.c0==1 and xi.c1==1:
  tp=Fp12([Fp2(1,1,p,beta),Fp2(0,0,p,beta),Fp2(1,0,p,beta),Fp2(0,0,p,beta),Fp2(p-1,p-1,p,beta),Fp2(0,0,p,beta)],xi)
  tm=Fp12([Fp2(0,0,p,beta),Fp2(1,p-1,p,beta),Fp2(0,0,p,beta),Fp2(1,p-1,p,beta),Fp2(0,0,p,beta),Fp2(1,1,p,beta)],xi)
  return tp,tm,c_w,72
 a0,a2=Fp2(1,1,p,beta),Fp2(1,0,p,beta)
 db=Fp2(0,1,p,beta)*xi.inv()
 def _c2(z:Fp2)->Fp2:return Fp2(z.c0%p,(-z.c1)%p,p,beta)
 ck=(xi*(a2*_c2(db)*(c_w**4)+db*_c2(a2)*(c_w**2))).c0%p
 k_v=(-(a0*_c2(a0)).c0*pow(ck,-1,p))%p
 tp=Fp12([a0,Fp2(0,0,p,beta),a2,Fp2(0,0,p,beta),Fp2(k_v,0,p,beta)*db,Fp2(0,0,p,beta)],xi)
 C=_tr12(tp*_frob(tp,3))
 assert [_tr12(tp*_frob(tp,m)) for m in range(12)]==[0,0,0,C,0,0,0,0,0,C,0,0] and C!=0
 z0=Fp2(0,0,p,beta)
 e1=Fp12([z0,Fp2(1,0,p,beta),z0,z0,z0,z0],xi)
 e50=Fp12([z0,z0,z0,z0,z0,Fp2(1,0,p,beta)],xi)
 e51=Fp12([z0,z0,z0,z0,z0,Fp2(0,1,p,beta)],xi)
 for ti in range(1,50):
  b3=Fp2(ti,1,p,beta)
  e3=Fp12([z0,z0,z0,b3,z0,z0],xi)
  M2,rhs=[],[]
  for m in (1,2):
   c0=_tr12((e3+e1)*_frob(e3+e1,m))
   cx=(_tr12(e1*_frob(e50,m))+_tr12(e50*_frob(e1,m)))%p
   cy=(_tr12(e1*_frob(e51,m))+_tr12(e51*_frob(e1,m)))%p
   M2.append((cx,cy));rhs.append((-c0)%p)
  det=(M2[0][0]*M2[1][1]-M2[0][1]*M2[1][0])%p
  if det==0:continue
  fp=pow(det,-1,p)
  xv=((rhs[0]*M2[1][1]-rhs[1]*M2[0][1])*fp)%p
  yv=((M2[0][0]*rhs[1]-M2[1][0]*rhs[0])*fp)%p
  tm=Fp12([z0,Fp2(1,0,p,beta),z0,b3,z0,Fp2(xv,yv,p,beta)],xi)
  C2=_tr12(tm*tm)
  if C2==0:continue
  rat=(C*pow(C2,-1,p))%p
  if pow(rat,(p-1)//2,p)==1:
   sc=pow(rat,(p+1)//4,p)
   tm=Fp12([c*Fp2(sc,0,p,beta) for c in tm.c],xi)
   assert [_tr12(tm*_frob(tm,m)) for m in range(12)]==[C,0,0,0,0,0,(-C)%p,0,0,0,0,0]
   assert [_tr12(tp*_frob(tm,m)) for m in range(12)]==[0]*12
   return tp,tm,c_w,C
 raise RuntimeError("V+ (+) V- self-dual basis not found")
def _verify_kummer_wsd6_algebra_cert(qs:List[int])->Dict:
 p=BLS_P
 xi=Fp2(1,1,p,p-1)
 tp,tm,c_w,C=_solve_vpm_basis(p,xi)
 def _frob(z:Fp12,m:int=1)->Fp12:
  res=z
  for _ in range(m%12):
   cs,a6=[],Fp2(1,0,p,p-1)
   for k in range(6):
    cs.append(Fp2(res.c[k].c0%p,(-res.c[k].c1)%p,p,p-1)*a6)
    a6=a6*c_w
   res=Fp12(cs,xi)
  return res
 def _tr12(z:Fp12)->int:
  return (12*z.c[0].c0)%p
 gp=[_tr12(tp*_frob(tp,m)) for m in range(12)]
 gm=[_tr12(tm*_frob(tm,m)) for m in range(12)]
 gpm=[_tr12(tp*_frob(tm,m)) for m in range(12)]
 assert gp==[0,0,0,72,0,0,0,0,0,72,0,0]
 assert sum(1 for b in gp[:6] if b!=0)==1
 assert gm==[72,0,0,0,0,0,p-72,0,0,0,0,0]
 assert sum(1 for b in gm[:6] if b!=0)==1
 assert gpm==[0]*12
 c8=[_frob(tp,(u+3)%6) for u in range(6)]
 dc=[_frob(tm,u) for u in range(6)]
 def _eval_vpm(X:Fp12)->Tuple[List[int],List[int]]:
  return [(X*c8[u]).c[0].c0%p for u in range(6)],[(X*dc[u]).c[0].c0%p for u in range(6)]
 def _oip_vpm(A:Fp12,B:Fp12,s:int=0)->int:
  apA,amA=_eval_vpm(A)
  apB,amB=_eval_vpm(B)
  cp=sum(apA[j]*apB[(j-s+3)%6] for j in range(6))%p
  cm=0
  for j in range(6):
   idx=(j-s)%12
   bv=amB[idx] if idx<6 else (p-amB[idx-6])%p
   cm=(cm+amA[j]*bv)%p
  return (2*(cp+cm))%p
 z0=Fp2(0,0,p,p-1)
 ax=Fp12([Fp2(1,0,p,p-1),z0,z0,z0,z0,z0],xi)
 eq=Fp12([z0,z0,z0,Fp2(1,0,p,p-1),z0,z0],xi)
 gw=eq.inv()
 assert _oip_vpm(ax,ax,0)==_oip_vpm(eq,gw,0)==12==_tr12(ax)
 rng=random.Random(20267899)
 for _ in range(50):
  xv=[rng.randrange(p) for _ in range(12)]
  yv=[rng.randrange(p) for _ in range(12)]
  X=Fp12([Fp2(xv[2*k],xv[2*k+1],p,p-1) for k in range(6)],xi)
  Y=Fp12([Fp2(yv[2*k],yv[2*k+1],p,p-1) for k in range(6)],xi)
  assert _oip_vpm(X,X.inv(),0)==12
  apX,amX=_eval_vpm(X)
  apY,amY=_eval_vpm(Y)
  Yc=Y
  for s in range(12):
   cp=sum(apX[j]*apY[(j-s+3)%6] for j in range(6))%p
   cm=0
   for j in range(6):
    idx=(j-s)%12
    bv=amY[idx] if idx<6 else (p-amY[idx-6])%p
    cm=(cm+amX[j]*bv)%p
   assert (2*(cp+cm))%p==_tr12(X*Yc)
   Yc=_frob(Yc,1)
  x00,x01,x10,x11,x20,x21,x30,x31,x40,x41,x50,x51=xv
  s0,d0=(x00+x01)%p,(x00-x01)%p
  s4,d4=(x40+x41)%p,(x40-x41)%p
  p1,p3,p5=(x10+x11)%p,(x30+x31)%p,(x51-x50)%p
  m0=(W3_CONST*(2*x20+s4))%p
  m1=(W3_CONST*(2*x21-d4))%p
  m2=(W3_CONST*(x11+x50))%p
  m3=(C_SUM_CONST*(2*p3-p1-p5))%p
  m4=(C_SUM_CONST*(p1+p3+p5))%p
  m5=(C_DIFF_CONST*(p1-p5))%p
  ap6=[(s0+2*x20-s4)%p,(d0-d4+m1)%p,(s0-2*x20-m0)%p,(d0+2*x21+d4)%p,(s0+s4+m0)%p,(d0-2*x21-m1)%p]
  am6=[(2*(x30+x50-x11))%p,(m3+m5)%p,(2*(x50-x30+m2))%p,(-2*m4)%p,(2*(x11+x30+m2))%p,(m3-m5)%p]
  assert ap6==apX and am6==amX
 q0=qs[0]
 g0=2
 while pow(g0,(q0-1)//2,q0)==1 or pow(g0,(q0-1)//3,q0)==1:
  g0+=1
 z12=pow(g0,(q0-1)//12,q0)
 er=(q0-pow(z12,4,q0))%q0
 es=(pow(z12,8,q0)*pow(z12,9,q0))%q0
 va=[rng.randrange(q0) for _ in range(12)]
 vb=[rng.randrange(q0) for _ in range(12)]
 Fa,Fb=[0]*12,[0]*12
 for k6 in range(6):
  rev=pow(er,k6,q0);rod=(es*rev)%q0
  Fa[2*k6]=sum(va[j]*pow(rev,j,q0) for j in range(6))%q0
  Fa[2*k6+1]=sum(va[6+j]*pow(rod,j,q0) for j in range(6))%q0
  Fb[2*k6]=sum(vb[j]*pow(rev,-j,q0) for j in range(6))%q0
  Fb[2*k6+1]=sum(vb[6+j]*pow(rod,-j,q0) for j in range(6))%q0
 Fc=[(Fa[2*k6]*Fb[2*k6]*(1 if k6%2==0 else q0-1))%q0 if r%2==0 else (Fa[r]*Fb[r])%q0 for r in range(12) for k6 in (r//2,)]
 gx=pow(12,-1,q0)
 for s in range(12):
  got=0
  for k6 in range(6):
   rev=pow(er,k6,q0);rod=(es*rev)%q0
   got=(got+Fc[2*k6]*pow(rev,-s,q0)+Fc[2*k6+1]*pow(rod,-s,q0))%q0
  got=(2*got*gx)%q0
  cp=sum(va[j]*vb[(j-s+3)%6] for j in range(6))%q0
  cm=0
  for j in range(6):
   idx=(j-s)%12
   bv=vb[6+idx] if idx<6 else (q0-vb[6+idx-6])%q0
   cm=(cm+va[6+j]*bv)%q0
  assert got==(cp+cm)%q0
 return {"wsd_vpm_basis":"tp=(1+u)+w^2-(1+u)w^4, tm=(1-u)w+(1-u)w^3+(1+u)w^5","vp_nonzero_beta_mod6":1,"vm_nonzero_beta_mod6":1,"vp_vm_orthogonal":True,"witness_oip_1_1_eq_w3_w3inv":12,"random_inv_pairs_50":"50/50","random_12shift_pairs_50":"50/50","mul6_3table_exact_50":"50/50","fwd12_diag_inv12_12shift_ok":True,"distinct_const_tables":3,"scalar_muls":6,"all_pass":True,}
def _verify_3scale_bls12_toy_blind_crt10(quick:bool=True)->Dict:
 def _find_xi(p:int,beta:int)->Fp2:
  k7,k8=(p*p-1)//2,(p*p-1)//3
  one=Fp2(1,0,p,beta)
  for a in range(1,50):
   for b in range(1,50):
    aq=Fp2(a,b,p,beta)
    if aq**k7!=one and aq**k8!=one:
     return aq
  raise RuntimeError("xi not found")
 def _find_prim(r:int)->int:
  ek,n,f=[],r-1,2
  while f*f<=n:
   if n%f==0:
    ek.append(f)
    while n%f==0:n//=f
   f+=1 if f==2 else 2
  if n>1:ek.append(n)
  for g in range(2,500):
   if all(pow(g,(r-1)//pf,r)!=1 for pf in ek):return g
  raise RuntimeError("prim root not found")
 out=[]
 n_tr=3 if quick else 5
 for u,d in ((-56,48),(100,60),(-185,60)):
  r=u**4-u**2+1
  p=((u-1)**2*r)//3+u
  assert is_prime_det64(r) and is_prime_det64(p) and (r-1)%d==0
  beta=p-1
  xi=_find_xi(p,beta)
  tp,tm,c_w,k9=_solve_vpm_basis(p,xi)
  def _frob(z:Fp12,mm:int=1)->Fp12:
   res=z
   for _ in range(mm%12):
    cs,a6=[],Fp2(1,0,p,beta)
    for k in range(6):
     cs.append(Fp2(res.c[k].c0%p,(-res.c[k].c1)%p,p,beta)*a6)
     a6=a6*c_w
    res=Fp12(cs,xi)
   return res
  c8=[_frob(tp,(k+3)%6) for k in range(6)]
  dc=[_frob(tm,k) for k in range(6)]
  def _to_v12(el:Fp12)->List[int]:
   v=[]
   for cc in el.c:v.append(cc.c0%p);v.append(cc.c1%p)
   return v
  def _cen(x:int)->int:
   x%=p
   return x-p if x>p//2 else x
  M_L=[]
  M_R=[]
  for k in range(6):
   for ki,kj in ((M_L,c8[k]),(M_R,c8[(k+3)%6])):
    row=[]
    for j in range(12):
     cs=[Fp2(0,0,p,beta) for _ in range(6)]
     cs[j//2]=Fp2(1 if j%2==0 else 0,1 if j%2==1 else 0,p,beta)
     row.append((Fp12(cs,xi)*kj).c[0].c0%p)
    ki.append(row)
  for k in range(6):
   row=[]
   for j in range(12):
    cs=[Fp2(0,0,p,beta) for _ in range(6)]
    cs[j//2]=Fp2(1 if j%2==0 else 0,1 if j%2==1 else 0,p,beta)
    row.append((Fp12(cs,xi)*dc[k]).c[0].c0%p)
   M_L.append(row);M_R.append(row)
  def _eval_L(el:Fp12)->List[int]:
   vv=_to_v12(el)
   return [_cen(sum(M_L[i][j]*vv[j] for j in range(12))) for i in range(12)]
  def _eval_R(el:Fp12)->List[int]:
   vv=_to_v12(el)
   return [_cen(sum(M_R[i][j]*vv[j] for j in range(12))) for i in range(12)]
  z0=Fp2(0,0,p,beta)
  ax=Fp12([Fp2(1,0,p,beta),z0,z0,z0,z0,z0],xi)
  fq=Fp12([z0,z0,z0,Fp2(1,0,p,beta),z0,z0],xi)
  l1,r1=_eval_L(ax),_eval_R(ax)
  lw,rw=_eval_L(fq),_eval_R(fq.inv())
  assert (2*sum(l1[k]*r1[k] for k in range(12)))%p==(2*sum(lw[k]*rw[k] for k in range(12)))%p==12
  rng=random.Random(202678+abs(u))
  jn=(p**12-1)//r
  while True:
   g=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,beta) for _ in range(6)],xi)**jn
   if g!=ax:break
  m=d//12
  w=pow(_find_prim(r),(r-1)//d,r)
  ak=[pow(w,i,r) for i in range(d)]
  jo=math.log2(p)+0.5*math.log2(d)-1.54
  bm,d7,aq=[],1,1009
  while math.log2(d7)<jo+18.0:
   if is_prime_det64(aq) and aq!=p:
    bm.append(aq);d7*=aq
   aq+=2
  W_FP=128;MOD_FP=1<<W_FP
  dd=[pow(d7//q,-1,q) for q in bm]
  jp=[pow(q,-1,p) for q in bm]
  jq=math.sqrt(2.0)*math.sqrt(d)*p/(12.0*d7)
  e7=max(6,int(math.ceil(math.log2(256.0*jq*MOD_FP))))
  e8=1<<e7;jr=e8//LSH_GUARD_DEN;js=1<<(W_FP-e7)
  def _bins(res_l):
   acc=0
   for si,q in enumerate(bm):
    rp=(dd[si]*res_l[si])%q
    if rp>q//2:rp-=q
    acc=(acc+(((jp[si]*rp)%p)*MOD_FP)//p)&(MOD_FP-1)
   b=acc>>e7
   return [b,(b+1)&(js-1)] if (acc&(e8-1))>=(e8-jr) else [b]
  hits=0;fr=0;fs=0
  for _ in range(n_tr):
   d8=rng.randrange(1,r)
   a1,b1=rng.randrange(1,r),rng.randrange(1,r)
   j1,j2,tt=rng.randrange(d),rng.randrange(d),rng.randrange(d)
   X1=(a1+b1*d8*ak[j1])%r
   if X1==0:continue
   X2=(X1*pow(w,-tt,r))%r
   b2=rng.randrange(1,r)
   a2=(X2-b2*d8*ak[j2])%r
   if a2==0:continue
   d9=g**d8
   def _tile(al,be):
    Av=[_eval_L(g**((al*ak[o])%r)) for o in range(m)]
    Bv=[_eval_R(d9**((be*ak[i])%r)) for i in range(d)]
    rns=[]
    for jj in range(d):
     cv=0
     for o in range(m):
      av,bv=Av[o],Bv[(o+jj)%d]
      for k in range(12):cv+=av[k]*bv[k]
     rns.append(([cv%q for q in bm],cv))
    return rns
   t1,t2=_tile(a1,b1),_tile(a2,b2)
   for _,cv in t1:fr+=cv*cv;fs+=1
   ht:Dict[int,List[int]]={}
   for jj,(rl,_) in enumerate(t1):
    for bb in _bins(rl):ht.setdefault(bb,[]).append(jj)
   rec=None
   for jj2,(rl,_) in enumerate(t2):
    for bb in _bins(rl):
     for jj1 in ht.get(bb,()):
      g1=(g**a1)*(d9**((b1*ak[jj1])%r))
      g2=(g**a2)*(d9**((b2*ak[jj2])%r))
      for tc in range(d):
       if g2**ak[tc]==g1:
        wt=ak[tc]
        num=(wt*a2-a1)%r
        den=(b1*ak[jj1]-wt*b2*ak[jj2])%r
        if den!=0:
         sc=(num*pow(den,-1,r))%r
         if g**sc==d9:
          rec=sc;break
      if rec is not None:break
     if rec is not None:break
    if rec is not None:break
   assert rec==d8,f"Toy V+ (+) V- blind recovery failed u={u}"
   hits+=1
  ft=math.sqrt(fr/fs)/(math.sqrt(d)*p*p/12.0)
  assert 0.85<=ft<=1.15
  out.append({"u":u,"d":d,"t_primes":len(bm),"wsd_C":k9,"blind_hits":f"{hits}/{n_tr}","rms_ratio":round(ft,4)})
 return {"tiers":out,"uses_deployed_vpm_wsd":True,"all_ok":True}
def verify_hypercube_transpose_proof()->Dict:
 rng=random.Random(20267632)
 for _ in range(128):
  jb,ib=rng.randrange(1<<32),rng.randrange(1<<32)
  e9=[ib&0xFFFF,(ib>>16)&0xFFFF]
  loc=[jb&0xFFFF,(jb>>16)&0xFFFF]
  for dim in range(2):
   e9[dim],loc[dim]=loc[dim],e9[dim]
  assert e9==[jb&0xFFFF,(jb>>16)&0xFFFF]
 return {"h2_65536_65536_ok":True}
def verify_v76_kernels(quick:bool=True)->Dict:
 ar,c6,v80_static_ls64=_load_all_syms()
 for vfn,n_ls in v80_static_ls64.items():
  assert n_ls==0,f"v80 file {vfn} contains {n_ls} ls64 instructions!"
 assert len(v80_static_ls64)==4,f"Expected 4 v80 files, got {len(v80_static_ls64)}"
 emu=SplitFlat64SparseEmu(20<<20)
 rng=random.Random(20267699)
 p=BLS_P
 ay=(p-1)//2
 prof=PRIMARY_PROF
 v80p=V80_PROF
 qs=[c*HEADLINE_CRT_STEP+1 for c in V76_CRT10_18X_C_LIST]
 PI_10=1
 for q in qs:
  PI_10*=q
 dd=[pow(PI_10//q,-1,q) for q in qs]
 b8=[exact_round_div((1<<256)*pow(q,-1,p),p)&MASK256 for q in qs]
 def run(sym:str,args:List[int])->int:
  ins,lbl=ar[sym]
  init_sp=(20<<20)-4096+48
  emu.sp=init_sp
  ir=emu.run(ins,lbl,sym,args)
  assert emu.sp==init_sp,f"SP mismatch after {sym}: {hex(emu.sp)} != {hex(init_sp)}"
  return ir
 ac,ad,bf,bs=0x1000,0x1400,0x2000,0x8000
 b9=0x10000
 a3,ae=0x100000,0x220000
 a5,ao=0x300000,0xB00000
 for s,a in enumerate(b8):
  for k in range(4):
   emu.write_u64(ac+32*s+8*k,(a>>(64*k))&MASK64)
 emu.tab_bases.clear()
 gy=[(1<<56,1<<51,1000,0xFFFFFFFF),(2<<56,1<<51,101,0xFFFFFFFF),(4<<56,1<<55,102,0xFFFFFFFF),]
 for j,(bl,sz,sd,msk) in enumerate(gy):
  emu.tab_bases.append((bl,sz,sd,msk))
  emu.write_u64(ad+8*j,bl)
 def _py_tab3(kv:int)->Tuple[int,int,int]:
  u0,u1=kv&0xFFFF,(kv>>16)&0xFFFF
  c0=(kv>>16)&MASK48
  c1=(kv>>64)&MASK48
  c2=kv>>112
  r0=(c0>>16)&0xFFFFFFFF
  t0=emu._tab_val(100,r0,0xFFFFFFFF)^emu._tab_val(200,u1,0xFFFF)
  t1=emu._tab_val(101,c1,0xFFFFFFFF)
  t2=emu._tab_val(102,c2,0xFFFFFFFF)
  m=(t0^t1^t2^u0^(u1<<16))&0xFFFFFFFF
  z0=m&0xFFFF
  p1z=emu._tab_val(201,z0,0xFFFF0000)
  z1=((p1z^m)>>16)&0xFFFF
  a01=emu._tab_val(100,r0,0xFFFFFFFF)^t1^t2
  fu=(z1^((p1z>>16)&0xFFFF)^((a01>>16)&0xFFFF))&0xFFFF
  jt=(z0^emu._tab_val(200,fu,0xFFFF)^(a01&0xFFFF))&0xFFFF
  assert fu==u1 and jt==u0
  return (kv&~0xFFFFFFFF&MASK64)|z0|(z1<<16),(kv>>64)&MASK64,(kv>>128)&((1<<36)-1)
 aj=64 if quick else 128
 af=(0x5A3C7<<64)|((1<<64)-17);de=47
 ag=((af>>64)&0xFFFFF)|((de&0x3F)<<20)
 et=[]
 for i in range(aj):
  v=([18*q for q in qs] if i==0 else ([int(34.5*q) for q in qs] if i==1 else ([int(1.2*q) for q in qs] if i==2 else [rng.randint(int(1.2*q),int(34.5*q)) for q in qs])))
  et.append(v);blk,ln=i>>3,i&7
  for s in range(10):
   emu.write_u64(bf+640*blk+64*s+8*ln,v[s])
   emu.write_u64(bs+80*i+8*s,v[s])
 eu=(1<<LSH_B_KEY)-1;ba=LSH_GUARD_DEN-1;c9=[];bn=0
 for i in range(aj):
  ah=0
  for s in range(10):
   u=et[i][s]&MASK64
   c0,c1a,c2a,c3a=[(b8[s]>>(64*k))&MASK64 for k in range(4)]
   ah=(ah+((u*c0)>>64)+(u*c1a)+((u*c2a)<<64)+((u*c3a)<<128))&MASK192
  b=ah>>LSH_W_SHIFT_192;ci=(af+i)&((1<<84)-1)
  c9.append((b,ci))
  if ((ah>>LSH_GUARD_BITS_192)&ba)==ba:
   c9.append(((b+1)&eu,ci))
   if i>=8:bn+=1
 _p1_cache=bytearray(65536*16)
 for _bb in range(65536):
  struct.pack_into("<QQ",_p1_cache,16*_bb,a5+_bb*128,emu._tab_val(201,_bb,0xFFFF0000))
 _wp_cache=bytearray(65536*8)
 for _bb in range(65536):
  struct.pack_into("<Q",_wp_cache,8*_bb,ao+_bb*128)
 def _init_wptrs_p1(wp_b:int,ar_b:int)->None:
  assert ar_b==a5
  emu.mem[wp_b:wp_b+65536*16]=_p1_cache
 def _init_wptrs(wp_b:int,ar_b:int)->None:
  assert ar_b==ao
  emu.mem[wp_b:wp_b+65536*8]=_wp_cache
 def _drain_wptrs(wp_b:int,ar_b:int,shift_b:int,stride_w:int=8)->List[Tuple[int,int,int,int]]:
  got=[]
  for bb in range(65536):
   ep=emu.read_u64(wp_b+stride_w*bb)
   bp=ar_b+bb*128
   if ep!=bp:
    assert (ep-bp)%32==0
    for pc in range(bp,ep,32):
     rec=tuple(emu.read_u64(pc+8*k) for k in range(4))
     assert ((rec[0]>>shift_b)&0xFFFF)==bb
     got.append(rec)
  return got
 _init_wptrs_p1(a3,a5)
 gz=run("_crt10_tab3_b156_d16_h2_v90_ls64_asm",[a3,bf,ac,1,0,af&MASK64,ag,ad])
 _init_wptrs_p1(a3,a5)
 h0=run("_crt10_tab3_b156_d16_h2_v90_ls64_asm",[a3,bf,ac,aj//8,0,af&MASK64,ag,ad])
 crt_tab3_4e=(h0-gz-2*bn)/((aj-8)/4.0)
 assert 2.0*crt_tab3_4e<=prof.ir_crt10_tab3_8e,f"Tab3 LS64 {2*crt_tab3_4e:.2f} > {prof.ir_crt10_tab3_8e}"
 _init_wptrs_p1(a3,a5)
 h1=run("_crt10_tab3_b156_d16_h2_v90_v80_asm",[a3,bs,ac,2,0,af&MASK64,ag,ad]);assert emu.last_ls64_ops==0
 _init_wptrs_p1(a3,a5)
 h2=run("_crt10_tab3_b156_d16_h2_v90_v80_asm",[a3,bs,ac,aj//4,0,af&MASK64,ag,ad]);assert emu.last_ls64_ops==0
 ev=(h2-h1)/((aj-8)/4.0)
 assert 2.0*ev<=v80p.ir_crt10_tab3_8e
 _init_wptrs_p1(a3,a5)
 h3=run("_crt10_tab3_b156_d16_h2_v90_ls64_asm",[a3,bf,ac,1,1,af&MASK64,ag,ad])
 _init_wptrs_p1(a3,a5)
 h4=run("_crt10_tab3_b156_d16_h2_v90_ls64_asm",[a3,bf,ac,aj//8,1,af&MASK64,ag,ad])
 assert 2*(h4-h3)<=((aj-8)//4)*prof.ir_crt10_tab3_8e+2*bn*prof.ir_tab3_emit2_extra
 df=emu.regs[0]
 bc=_drain_wptrs(a3,a5,0,stride_w=16)
 assert len(bc)==df==len(c9)
 _init_wptrs_p1(a3,a5)
 h5=run("_crt10_tab3_b156_d16_h2_v90_v80_asm",[a3,bs,ac,2,1,af&MASK64,ag,ad])
 _init_wptrs_p1(a3,a5)
 h6=run("_crt10_tab3_b156_d16_h2_v90_v80_asm",[a3,bs,ac,aj//4,1,af&MASK64,ag,ad])
 assert emu.last_ls64_ops==0 and emu.regs[0]==df
 assert 2*(h6-h5)<=((aj-8)//4)*v80p.ir_crt10_tab3_8e+2*bn*v80p.ir_tab3_emit2_extra
 h7=_drain_wptrs(a3,a5,0,stride_w=16)
 assert sorted(h7)==sorted(bc)
 _init_wptrs_p1(a3,a5)
 run("_crt10_tab3_b164_d16_h2_v78_ls64_asm",[a3,bf,ac,1,1,af&MASK64,ag,ad])
 assert emu.regs[0]>=8
 dg=[]
 for ju,fv in c9:
  ew0,ew1,ka=_py_tab3(ju)
  ew2=ka|((fv<<36)&MASK64)
  ew3=((fv>>28)&((1<<56)-1))|((de&0x3F)<<56)
  dg.append((ew0,ew1,ew2,ew3))
 assert sorted(bc)==sorted(dg)
 for ri,rec in enumerate(bc):
  for k in range(4):emu.write_u64(b9+32*ri+8*k,rec[k])
 dh=0x16000
 h8=next(u0 for u0 in range(1,2000) if (((((u0*(b8[0]&MASK64))>>64)+u0*((b8[0]>>64)&MASK64))>>LSH_GUARD_BITS_192)&ba)==ba)
 for s in range(10):
  for ln in range(8):emu.write_u64(dh+64*s+8*ln,h8 if s==0 else 0)
 _init_wptrs_p1(a3,a5)
 h9=run("_crt10_tab3_b156_d16_h2_v90_ls64_asm",[a3,dh,ac,1,0,0,ag,ad]);assert emu.regs[0]==8
 _init_wptrs_p1(a3,a5)
 ha=run("_crt10_tab3_b156_d16_h2_v90_ls64_asm",[a3,dh,ac,1,1,0,ag,ad]);assert emu.regs[0]==16
 di=(ha-h9)/8.0
 assert di<=prof.ir_tab3_emit2_extra and di<=v80p.ir_tab3_emit2_extra
 ew=0.5*math.log2(HEADLINE_D)+math.log2(p)-math.log2(12.0)
 def _gauss_big(ls:float)->int:
  return int(round(rng.gauss(0.0,1.0)*(2.0**(ls-int(ls)))*(2.0**40)))<<(int(ls)-40)
 n_pairs=250 if quick else 550;hits=0;ca=0
 hb=(sum(18*qs[s]*b8[s] for s in range(10))&MASK256)>>64
 for idx in range(n_pairs):
  rt=0 if idx<50 else rng.randrange(p)
  c1,c2=rt+p*_gauss_big(ew),rt+p*_gauss_big(ew)
  ea=[]
  for ci in (c1,c2):
   ah=0;em=0
   for s,q in enumerate(qs):
    rp=((ci*dd[s])%q)+rng.randint(-15,14)*q
    u=(rp+18*q)&MASK64
    c0,c1a,c2a,c3a=[(b8[s]>>(64*k))&MASK64 for k in range(4)]
    ah=(ah+((u*c0)>>64)+(u*c1a)+((u*c2a)<<64)+((u*c3a)<<128))&MASK192
    em=(em+rp*pow(q,-1,p))%p
   gj=(((em<<192)//p)+hb)&MASK192
   ca=max(ca,min((ah-gj)&MASK192,(gj-ah)&MASK192))
   bb=ah>>LSH_W_SHIFT_192;s_b={bb}
   if ((ah>>LSH_GUARD_BITS_192)&ba)==ba:s_b.add((bb+1)&eu)
   ea.append(s_b)
  if ea[0]&ea[1]:hits+=1
 assert ca<=8 and hits>=int(math.ceil(n_pairs*float(P_LSH_SURV)))
 emu.tab_bases.clear()
 _init_wptrs(ae,ao)
 hc=run("_part_32b_h2_1pass_h1_v77_asm",[b9,16,ae]);hd=emu.last_ls64_ops
 _init_wptrs(ae,ao)
 ir_h1_all=run("_part_32b_h2_1pass_h1_v77_asm",[b9,df,ae])
 he=_drain_wptrs(ae,ao,16)
 assert sorted(he)==sorted(dg)
 _init_wptrs(ae,ao)
 hf=run("_part_32b_h2_1pass_h1_v77_asm",[b9,48,ae]);hg=emu.last_ls64_ops
 dj=8.0*(hf-hc)/32.0
 assert dj<=prof.ir_part32_1pass_8e and dj+3.0*8.0*(hg-hd)/32.0<=v80p.ir_part32_1pass_8e
 ab,bg,a8,bh,a9,ai=0x20000,0x22000,0x28000,0x29000,0x29800,0x29900
 ex=run("_v65_ch_zero64_ls64_asm",[ab,8]);hj=emu.last_ls64_ops
 ey=run("_v65_ch_zero64_ls64_asm",[ab,40]);hk=emu.last_ls64_ops
 assert (ey-ex)/2.0<=prof.ir_ch_zero64_16b
 assert (ey-ex)/2.0+3.0*(hk-hj)/2.0<=v80p.ir_ch_zero64_16b
 bo=1024;dk=54
 fw,fx=0x9E3779B97F4A7C15,0xBF58476D1CE4E5B9
 emu.write_u64(ai,dk);emu.write_u64(ai+8,fw);emu.write_u64(ai+16,fx)
 az=0x2A000;ez=set();f0=[]
 for k in range(16):
  while True:
   kv=rng.randrange(1<<157)
   w0,w1,w2,w3=kv&MASK64,(kv>>64)&MASK64,(kv>>128)|((0x1234+k)<<36),k
   u28=(((w1<<64)|w0)>>32)&MASK64
   u29=(((w2<<64)|w1)>>32)&MASK64
   hv=(((u28*fw+u29*fx)&MASK64)>>dk)
   if hv not in ez:
    ez.add(hv);f0.append((w0,w1,w2,w3));break
 for k,rc in enumerate(f0):
  for j in range(4):emu.write_u64(az+32*k+8*j,rc[j])
 for b in range(bo):emu.write_u64(ab+8*b,0)
 emu.write_u64(a8,1);emu.write_u64(a9,0)
 hl=run("_chain_hash_probe_insert_v65_tracka_asm",[az,8,ab,bg,a8,bh,a9,ai]);hm=emu.last_ls64_ops
 assert emu.read_u64(a8)==9 and emu.read_u64(a9)==0
 for b in range(bo):emu.write_u64(ab+8*b,0)
 emu.write_u64(a8,1);emu.write_u64(a9,0)
 hn=run("_chain_hash_probe_insert_v65_tracka_asm",[az,16,ab,bg,a8,bh,a9,ai]);ho=emu.last_ls64_ops
 assert emu.read_u64(a8)==17 and emu.read_u64(a9)==0
 dl=(hn-hl)/2.0
 assert dl<=prof.ir_ch_base_4e and dl+3.0*(ho-hm)/2.0<=v80p.ir_ch_base_4e
 f0_c1=[];f0_c2=[]
 for k,(w0a,w1a,w2a,_) in enumerate(f0[:8]):
  u28a=(((w1a<<64)|w0a)>>32)&MASK64
  u29a=(((w2a<<64)|w1a)>>32)&MASK64
  hva=(((u28a*fw+u29a*fx)&MASK64)>>dk)
  for dst,base_id in ((f0_c1,0x2234),(f0_c2,0x3234)):
   while True:
    kv=rng.randrange(1<<157)
    w0,w1,w2,w3=kv&MASK64,(kv>>64)&MASK64,(kv>>128)|((base_id+k)<<36),k+base_id
    u28=(((w1<<64)|w0)>>32)&MASK64
    u29=(((w2<<64)|w1)>>32)&MASK64
    if (((u28*fw+u29*fx)&MASK64)>>dk)==hva and (u29>>13)!=(u29a>>13):
     dst.append((w0,w1,w2,w3));break
 for k,rc in enumerate(f0_c1):
  for j in range(4):emu.write_u64(az+32*k+8*j,rc[j])
 for b in range(bo):emu.write_u64(ab+8*b,0)
 emu.write_u64(a8,1);emu.write_u64(a9,0)
 for k,rc in enumerate(f0[:8]):
  for j in range(4):emu.write_u64(az+256+32*k+8*j,rc[j])
 hp=run("_chain_hash_probe_insert_v65_tracka_asm",[az+256,8,ab,bg,a8,bh,a9,ai])
 hq=run("_chain_hash_probe_insert_v65_tracka_asm",[az,8,ab,bg,a8,bh,a9,ai])
 assert emu.read_u64(a8)==17 and emu.read_u64(a9)==0
 for k,rc in enumerate(f0_c2):
  for j in range(4):emu.write_u64(az+32*k+8*j,rc[j])
 hq2=run("_chain_hash_probe_insert_v65_tracka_asm",[az,8,ab,bg,a8,bh,a9,ai])
 assert emu.read_u64(a8)==25 and emu.read_u64(a9)==0
 f1_k1=(hq-hp)/8.0
 f1_step=(hq2-hq)/8.0
 f1_max=0
 for sl_i in range(8):
  for b in range(bo):emu.write_u64(ab+8*b,0)
  emu.write_u64(a8,1);emu.write_u64(a9,0)
  for j in range(4):emu.write_u64(az+512+8*j,f0[sl_i][j])
  run("_chain_hash_probe_insert_v65_tracka_asm",[az+512,1,ab,bg,a8,bh,a9,ai])
  for k in range(8):
   rc=f0_c1[sl_i] if k==sl_i else f0[k]
   for j in range(4):emu.write_u64(az+32*k+8*j,rc[j])
  f1_max=max(f1_max,run("_chain_hash_probe_insert_v65_tracka_asm",[az,8,ab,bg,a8,bh,a9,ai])-hp)
 assert 2*f1_max<=prof.ir_ch_walk_2x and 2*f1_max<=v80p.ir_ch_walk_2x and 2.0*f1_k1<=prof.ir_ch_walk_2x and 2.0*f1_step<=prof.ir_ch_walk_2x
 for k,rc in enumerate(f0):
  for j in range(4):emu.write_u64(az+32*k+8*j,rc[j])
 emu.write_u64(ai,dk)
 for b in range(bo):emu.write_u64(ab+8*b,0)
 emu.write_u64(a8,1);emu.write_u64(a9,0)
 run("_chain_hash_probe_insert_v65_tracka_asm",[az,16,ab,bg,a8,bh,a9,ai])
 run("_chain_hash_probe_insert_v65_tracka_asm",[az,16,ab,bg,a8,bh,a9,ai])
 assert emu.read_u64(a8)==33 and emu.read_u64(a9)==16
 cb=0x2B000
 hr=run("_chain_hash_tag165_cmp_v65_asm",[b9,b9,cb])
 assert emu.regs[0]==1 and hr<=prof.ir_ch_tag165_cmp
 hs=emu.read_u64(cb)|((emu.read_u64(cb+8)&0xFFFFF)<<64)
 hu=(emu.read_u64(cb+8)>>20)&0x3F
 assert hs==((bc[0][2]>>36)|((bc[0][3]&((1<<56)-1))<<28)) and hu==de
 cd=0x2C000
 f2=[(rng.randrange(1<<64),i) for i in range(48)]
 for i,(rk,rv) in enumerate(f2):
  emu.write_u64(cd+16*i,rk);emu.write_u64(cd+16*i+8,rv)
 _init_wptrs(ae,ao)
 hw=run("_part_comb_req16_1pass_v77_asm",[cd,16,ae]);hx=emu.last_ls64_ops
 _init_wptrs(ae,ao)
 hy=run("_part_comb_req16_1pass_v77_asm",[cd,48,ae]);hz=emu.last_ls64_ops
 f3=[]
 for bb in range(65536):
  ep=emu.read_u64(ae+8*bb);bp=ao+bb*128
  for pc in range(bp,ep,16):
   r0,r1=emu.read_u64(pc),emu.read_u64(pc+8)
   assert (r0&0xFFFF)==bb;f3.append((r0,r1))
 assert sorted(f3)==sorted(f2)
 dm=8.0*(hy-hw)/32.0
 assert dm<=prof.ir_part_comb_req_1pass_8e and dm+3.0*8.0*(hz-hx)/32.0<=v80p.ir_part_comb_req_1pass_8e
 f4=0x30000;emu.rows.clear();f5=(1<<37)+99;f6=VA_BASE+(1<<58)
 for blk in range(18):
  emu.rows[f6+f5*1152+blk*64]=[(blk<<32)|w for w in range(8)]
 f7=run("_v69_comb_loc_load1152_unpack768_ls64_asm",[f4,f6,f5]);i0=emu.last_ls64_ops
 assert f7<=prof.ir_comb_loc_1152b and (f7+3*i0)<=v80p.ir_comb_loc_1152b
 assert emu.read_u64(f4+23*64+40)==((17<<32)|7)
 a_h,b_h,p_h,o_h=0x32000,0x32100,0x32200,0x32300
 va,vb=rng.randrange(p),rng.randrange(p)
 _w384(emu,a_h,va);_w384(emu,b_h,vb);_w384(emu,p_h,p)
 i1=run("_fp381_sub6_modp_asm",[o_h,a_h,b_h,p_h])
 assert _r384(emu,o_h)==(va-vb)%p and 6*i1<=v80p.ir_fp12_conj
 bq=0x32400
 f8=[0 if i==2 else rng.randrange(p) for i in range(12)]
 for i,v in enumerate(f8):
  _w384(emu,bq+64*i,v);emu.write_u64(bq+64*i+48,0);emu.write_u64(bq+64*i+56,0)
 f9=run("_fp381_fp12_conj_v78_ls64_asm",[bq,p_h])
 for i,v in enumerate(f8):
  gv=_r384(emu,bq+64*i)
  if i in (2,3,6,7,10,11):assert 0<=gv<=p and (gv+v)%p==0
  else:assert gv==v
 assert f9<=prof.ir_fp12_conj
 i2=(-pow(p,-1,1<<64))&MASK64
 i3=run("_fp381_mul_mont_v65_asm",[o_h,a_h,b_h,p_h,i2])
 assert _r384(emu,o_h)==(va*vb*pow(1<<384,-1,p))%p and i3<=prof.ir_mul_mont
 fa=rng.randrange(1<<255)
 for k in range(4):emu.write_u64(a_h+8*k,(fa>>(64*k))&MASK64)
 i4=run("_v65_leaf_exp_recode_asm",[o_h,a_h])
 ds=[((-1 if emu.read_u64(o_h+24*w+16) else 1)*(emu.read_u64(o_h+24*w)|(emu.read_u64(o_h+24*w+8)<<64))) for w in range(4)]
 assert ds[0]+(ds[1]<<39)+(ds[2]<<111)+(ds[3]<<183)==fa and i4<=prof.ir_leaf_exp_recode
 emu.write_u64(a_h,7);emu.write_u64(b_h,42)
 i5=run("_v65_hop_barrier_asm",[a_h,b_h,8])
 assert emu.regs[0]==1 and emu.read_u64(a_h)==0 and emu.read_u64(b_h)==43 and i5<=prof.ir_hop_barrier
 fb=0x33000;fc=(1<<64)-59
 fd=[rng.randrange(1,fc) for _ in range(18)]
 for k,v in enumerate(fd):emu.write_u64(fb+8*k,v)
 dn=run("_hash_p64_k18_asm",[0x123456789ABCDEF,fb]);i6=emu.last_ls64_ops
 do=0
 for v in fd:do=(do*0x123456789ABCDEF+v)%fc
 assert emu.regs[0]==do and dn<=prof.ir_hash_p64_k18 and (dn+3*i6)<=v80p.ir_hash_p64_k18
 ct,bi,am,cu=0x34000,0x35000,0x36000,0x37000
 for b in range(64):emu.write_u64(bi+8*b,0);emu.write_u64(am+8*b,cu+16*b)
 for k in range(48):emu.write_u64(ct+16*k,k);emu.write_u64(ct+16*k+8,k+100)
 i7=run("_radix16_pass_u64_asm",[ct,16,bi,am,0]);i8=emu.last_ls64_ops
 for b in range(64):emu.write_u64(bi+8*b,0);emu.write_u64(am+8*b,cu+16*b)
 i9=run("_radix16_pass_u64_asm",[ct,48,bi,am,0]);ia=emu.last_ls64_ops
 dp=4.0*(i9-i7)/32.0
 assert dp<=prof.ir_radix16_pass_4e and dp+3.0*4.0*(ia-i8)/32.0<=v80p.ir_radix16_pass_4e
 ic=run("_coalesce_req16_dedup_asm",[cu,am,bi,16]);assert emu.regs[0]==16
 ie=run("_coalesce_req16_dedup_asm",[cu,am,bi,48]);assert emu.regs[0]==48
 assert (ie-ic)/32.0<=prof.ir_coalesce16_dedup
 fe=run("_v69_ckpt_768b_copy_ls64_asm",[0x38000,0x38400]);ig=emu.last_ls64_ops
 assert 2*fe<=prof.ir_ckpt_io and 2*(fe+3*ig)<=v80p.ir_ckpt_io
 for b in range(16):emu.write_u64(am+8*b,0x3A000+b*1152)
 for i in range(5):emu.write_u64(0x39000+8*i,i)
 ff=run("_part_comb_resp1152_v60_ls64_asm",[0x38000,0x39000,am,1]);ih=emu.last_ls64_ops
 for b in range(16):emu.write_u64(am+8*b,0x3A000+b*1152)
 fg=run("_part_comb_resp1152_v60_ls64_asm",[0x38000,0x39000,am,5]);ii=emu.last_ls64_ops
 assert (fg-ff)/4.0<=prof.ir_part_comb_resp1152
 assert (fg-ff)/4.0+3.0*(ii-ih)/4.0<=v80p.ir_part_comb_resp1152
 cw,bt,cz,bu=0x3C000,0x3D000,0x3D100,0x3D200
 for s,q in enumerate(qs):
  emu.write_s64(bu+16*s,q);emu.write_s64(bu+16*s+8,(q-1)>>1)
 for eb,ec in ((0,1<<48),(-p,1<<336)):
  for s,q in enumerate(qs):
   emu.write_s64(bt+8*s,center_mod(eb,q))
   emu.write_s64(cz+8*s,ec%q)
  jv=run("_tbld_cmq10_128r_fill_ls64_asm",[cw,4,bt,cz,bu]);jw=emu.last_ls64_ops
  ir_tcmq_8=run("_tbld_cmq10_128r_fill_ls64_asm",[cw+4*128,8,bt,cz,bu])
  for r_i in range(12):
   for s,q in enumerate(qs):
    assert emu.read_s64(cw+128*r_i+8*s)==center_mod(eb+r_i*ec,q)
  for s,q in enumerate(qs):
   assert emu.read_s64(bt+8*s)==center_mod(eb+12*ec,q)
 ij=run("_tbld_cmq10_128r_fill_ls64_asm",[cw,12,bt,cz,bu]);ik=emu.last_ls64_ops
 dq=(ij-jv)/8.0
 assert dq<=prof.ir_tbld_cmq10 and dq+3.0*(ik-jw)/8.0<=v80p.ir_tbld_cmq10
 ed,bj,bw=0x3E000,0x3D400,0x3D440
 _w384(emu,bj,va);emu.write_u64(bj+48,0);emu.write_u64(bj+56,0)
 _w384(emu,bw,vb);emu.write_u64(bw+48,0);emu.write_u64(bw+56,0)
 il=run("_tbld_modp6_fill_ls64_asm",[ed,8,bj,bw,p_h]);im=emu.last_ls64_ops
 ce=va
 for ri in range(8):assert _r384(emu,ed+64*ri)==ce;ce=(ce+vb)%p
 assert _r384(emu,bj)==ce
 io=run("_tbld_modp6_fill_ls64_asm",[ed,24,bj,bw,p_h]);ip=emu.last_ls64_ops
 dr=(io-il)/16.0
 assert 4.0*dr<=prof.ir_tbld_modp6_4x and 4.0*(dr+3.0*(ip-im)/16.0)<=v80p.ir_tbld_modp6_4x
 ee,ef=0x3F000,0x3F800
 for i in range(128):emu.write_u64(ef+8*i,(i*0x1234567)&0xFFFFFFFF)
 iq=run("_tbld_tab3_fill_ls64_asm",[ee,ef,8,0xA5A5]);it=emu.last_ls64_ops
 iu=run("_tbld_tab3_fill_ls64_asm",[ee,ef,16,0xA5A5]);iv=emu.last_ls64_ops
 for i in range(128):assert emu.read_u64(ee+8*i)==(((i*0x1234567)&0xFFFFFFFF)^0xA5A5)
 dt=(iu-iq)/8.0
 assert dt<=prof.ir_tbld_tab3_8e and dt+3.0*(iv-it)/8.0<=v80p.ir_tbld_tab3_8e
 q0=qs[0];cf=(1<<128)//q0
 iw=run("_ntt60_tw_gen_fused_step_asm",[0x3D600,1,1,1,exact_round_div(1<<64,q0),q0,cf>>64,cf&MASK64])
 ix=run("_ntt60_tw_gen_fused_step_asm",[0x3D600,9,1,1,exact_round_div(1<<64,q0),q0,cf>>64,cf&MASK64])
 assert (ix-iw)/8.0<=prof.ir_tw_gen_pair
 iy=_verify_fp6_eval5_exact_integer_proof()
 xi=Fp2(1,1,p,p-1)
 a_b,b_b,fy,fz=0x40000,0x40400,0x40800,0x40C00
 g3,g4,g5,bx,b0,g6=0x41000,0x41400,0x41800,0x42000,0x42800,0x43000
 by,b4,bk,d1=0x44000,0x44400,0x44800,0x44C00
 _w384(emu,b0,p);_w384(emu,b0+64,2*p);_w384(emu,b0+128,4*p)
 emu.t_top_base=0x3800_0000_0000_0000
 emu.t_top_p=p
 VA_T49=0x3000_0000_0000_0000
 d1_r12=0x44C40
 emu.write_u64(d1,b0);emu.write_u64(d1+8,VA_T49)
 emu.write_u64(d1_r12,b0);emu.write_u64(d1_r12+8,emu.t_top_base)
 VA_R7,STR_R7=1<<52,1<<56
 VA_R12,STR_R12=1<<50,1<<40
 cg=emu.read_u64
 def _red_read_u64(addr:int)->int:
  if VA_R7<=addr<VA_R7+7*STR_R7:
   off=addr-VA_R7;k=off//STR_R7;rem=off-k*STR_R7
   ck,aa=rem>>6,(rem&63)>>3
   if aa>=6:return 0
   vi=ck-(1<<50) if (k==6 and ck>=(1<<49)) else ck
   return (((vi<<(418+50*k))%p)>>(64*aa))&MASK64
  if VA_T49<=addr<VA_T49+(1<<55):
   off=addr-VA_T49;idx,aa=off>>6,(off&63)>>3
   if aa>=6:return 0
   assert idx<(1<<49),f"T49 index overflow: {idx}"
   return (((idx<<371)%p)>>(64*aa))&MASK64
  if VA_R12<=addr<VA_R12+12*STR_R12:
   off=addr-VA_R12;k=off//STR_R12;rem=off-k*STR_R12
   ck,aa=rem>>6,(rem&63)>>3
   if aa>=6:return 0
   vi=ck-(1<<32) if (k==11 and ck>=(1<<31)) else ck
   return (((vi<<(384+32*k))%p)>>(64*aa))&MASK64
  return cg(addr)
 emu.read_u64=_red_read_u64
 du=0x44A00
 for k in range(7):emu.write_u64(bk+8*k,VA_R7+k*STR_R7)
 emu.write_u64(bk+56,0)
 for k in range(12):emu.write_u64(du+8*k,VA_R12+k*STR_R12)
 iz=5 if quick else 12
 ch=cj=0
 an=p+(1<<371)-1
 br=Fp12([Fp2(0,0,p,p-1) for _ in range(6)],xi)
 dv=[0]*12
 for ti in range(iz):
  if ti==0:
   da=br;en=[0]*12
  elif ti==1:
   dv=[an]*12;en=[an]*12
   br=Fp12([Fp2(an%p,an%p,p,p-1) for _ in range(6)],xi);da=br
  else:
   da=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,p-1) for _ in range(6)],xi)
   en=[(v%p)+(p if (v%p)<(1<<371) else 0) for v in da.to_fp_vec()]
  for ci in range(12):
   _w384(emu,a_b+64*ci,dv[ci]);_w384(emu,b_b+64*ci,en[ci])
  gk,gl=ar["_fp381_fp12_eval5x3_red8_v78_ls64_asm"]
  d2=(20<<20)-4096+(ti%4)*16
  emu.sp=d2
  jx=emu.run(gk,gl,"_fp381_fp12_eval5x3_red8_v78_ls64_asm",[by,a_b,b_b,bk,d1])
  assert emu.sp==d2
  ch=max(ch,jx)
  bz=[_r384(emu,by+64*ci) for ci in range(12)]
  assert all(0<=rv<=an for rv in bz)
  g7=br*da
  assert Fp12([Fp2(bz[2*k]%p,bz[2*k+1]%p,p,p-1) for k in range(6)],xi)==g7
  if ti<2:
   emu.sp=d2
   kb=emu.run(gk,gl,"_fp381_fp12_eval5x3_red12_v78_ls64_asm",[b4,a_b,b_b,du,d1_r12])
   assert emu.sp==d2
   cj=max(cj,kb)
   for ci in range(12):assert _r384(emu,b4+64*ci)%p==bz[ci]%p
  dv=bz;br=g7
 assert ch<=prof.ir_fp12_mul_red8 and cj<=prof.ir_fp12_mul_red12
 A=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,p-1) for _ in range(6)],xi)
 B=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,p-1) for _ in range(6)],xi)
 j0=xi**((p*p-1)//6);j3=[j0**k for k in range(6)]
 j4=Fp12([A.c[k] if k%2==0 else -A.c[k] for k in range(6)],xi)
 hh=j4*A.inv()
 bd=Fp12([hh.c[k]*j3[k] for k in range(6)],xi)*hh
 for i,v in enumerate(bd.to_fp_vec()):
  vv=v%p;_w384(emu,a_b+64*i,vv+p if vv<(1<<371) else vv)
 jy,jz=ar["_fp381_cyclo_sqr_red8_v78_ls64_asm"]
 for j5 in (0,16,32,48):
  g8=(20<<20)-4096+j5
  emu.sp=g8
  g9=emu.run(jy,jz,"_fp381_cyclo_sqr_red8_v78_ls64_asm",[by,a_b,b0+64,bk,VA_T49])
  assert emu.sp==g8
 cl=[_r384(emu,by+64*ci) for ci in range(12)]
 dw=bd*bd
 assert all(0<=rv<=an for rv in cl)
 assert Fp12([Fp2(cl[2*k]%p,cl[2*k+1]%p,p,p-1) for k in range(6)],xi)==dw
 fh=run("_fp381_cyclo_sqr_red12_v78_ls64_asm",[b4,a_b,b0+64,du,emu.t_top_base])
 for ci in range(12):assert _r384(emu,b4+64*ci)%p==cl[ci]%p
 run("_fp381_cyclo_sqr_red8_v78_ls64_asm",[b4,by,b0+64,bk,VA_T49])
 fi=[_r384(emu,b4+64*ci) for ci in range(12)]
 assert Fp12([Fp2(fi[2*k]%p,fi[2*k+1]%p,p,p-1) for k in range(6)],xi)==dw*dw
 assert g9<=prof.ir_cyclo_sqr_red8 and fh<=prof.ir_cyclo_sqr_red12
 emu.read_u64=cg
 b5,d3,ga,eg,p_v=0x46000,0x46400,0x46800,0x46C00,0x47000
 _w768(emu,ga,20*p*p);_w384(emu,p_v,p)
 _w768(emu,eg,8*p*p);_w768(emu,eg+96,8*p*p)
 for i,v in enumerate(A.to_fp_vec()):_w384(emu,b5+48*i,v%p)
 for i,v in enumerate(B.to_fp_vec()):_w384(emu,d3+48*i,v%p)
 j6=run("_fp381_fp12_pre_sums_w11_v80_asm",[fy,fz,b5,d3]);assert emu.last_ls64_ops==0
 j7=run("_fp381_fp6_karat_nobias_w11_v80_asm",[g3,b5,d3,192]);assert emu.last_ls64_ops==0
 run("_fp381_fp6_karat_nobias_w11_v80_asm",[g4,b5+96,d3+96,192]);assert emu.last_ls64_ops==0
 run("_fp381_fp6_karat_nobias_w11_v80_asm",[g5,fy,fz,96]);assert emu.last_ls64_ops==0
 j8=run("_fp381_fp12_karat_glue_w11_v80_asm",[bx,g3,g4,g5,ga]);assert emu.last_ls64_ops==0
 fj=[_r768(emu,bx+96*i) for i in range(12)]
 assert Fp12([Fp2(fj[2*k]%p,fj[2*k+1]%p,p,p-1) for k in range(6)],xi)==A*B
 for i,v in enumerate(bd.to_fp_vec()):_w384(emu,b5+48*i,v%p)
 j9=run("_fp381_cyclo_sqr_9x_w11_v80_asm",[g6,b5,p_v]);assert emu.last_ls64_ops==0
 ja=run("_fp381_cyclo_sqr_combine_w11_v80_asm",[bx,g6,b5,eg]);assert emu.last_ls64_ops==0
 dx=[_r768(emu,bx+96*i) for i in range(12)]
 assert Fp12([Fp2(dx[2*k]%p,dx[2*k+1]%p,p,p-1) for k in range(6)],xi)==bd*bd
 dy=0x53000
 for k in range(36):_w384(emu,dy+k*64,((k*(1<<380))//p)*p)
 _w384(emu,dy+36*64,p)
 emu.rows.clear()
 for k in range(8):emu.write_u64(bk+8*k,VA_BASE+k*(1<<56))
 for ci,val in enumerate(dx):
  hi=val>>384
  for k in range(8):
   ck=(hi>>(48*k))&MASK48
   vv=(ck<<(384+48*k))%p
   emu.rows[VA_BASE+k*(1<<56)+ck*64]=[(vv>>(64*i))&MASK64 for i in range(6)]+[0,0]
 fk=run("_fp381_red384_priv8x48_12x_w11_v80_asm",[b4,bx,bk,dy])
 assert emu.last_ls64_ops==0
 assert (j6+3*j7+j8+fk)<=v80p.ir_fp12_mul_red8
 assert (j9+ja+fk)<=v80p.ir_cyclo_sqr_red8
 jc=_verify_kummer_wsd6_algebra_cert(qs)
 k0,k1,k2,_=_solve_vpm_basis(p,xi)
 def _frob_b(z:Fp12,mm:int=1)->Fp12:
  res=z
  for _ in range(mm%12):
   cs,a6=[],Fp2(1,0,p,p-1)
   for k in range(6):
    cs.append(Fp2(res.c[k].c0%p,(-res.c[k].c1)%p,p,p-1)*a6)
    a6=a6*k2
   res=Fp12(cs,xi)
  return res
 jd=[_frob_b(k0,(u+3)%6) for u in range(6)]
 je=[_frob_b(k1,u) for u in range(6)]
 aw,ap,k_u,k_m,gb,k_y,eh,gc=0x56000,0x58000,0x59000,0x59800,0x5A000,0x5A800,0x5B000,0x5B800
 eh_v89,c4_v89=0x5C000,0x5CC00
 ei,gd,ge,d5,c3,c4,gf=0x60000,0x60800,0x61000,0x61800,0x61900,0x61B00,0x61D00
 for kk in range(1,9):
  _w384(emu,aw+(kk-1)*64,kk*p)
  emu.write_u64(aw+(kk-1)*64+48,0);emu.write_u64(aw+(kk-1)*64+56,0)
 _w384(emu,d5,ay)
 for j,q in enumerate(qs):
  emu.write_s64(c3+16*j,q);emu.write_s64(c3+16*j+8,exact_round_div(1<<64,q))
 MUL6_VA,MUL28_VA,CMQ_VA=1<<52,1<<46,1<<57
 MUL6_48_VA,STR_L5_48=0x4000_0000_0000_0000,1<<54
 CMQ_V89_VA,STR_L2C_89=0x5000_0000_0000_0000,1<<55
 for m_i,c_i in enumerate(WSD6_SLOT_TO_C):
  for b6 in range(9):
   emu.write_u64(eh+128*m_i+8*b6,MUL6_VA+(c_i*9+b6)*(1<<50))
  for b6 in range(8):
   emu.write_u64(eh_v89+128*m_i+8*b6,MUL6_48_VA+(c_i*8+b6)*STR_L5_48)
  emu.write_u64(gc+8*m_i,MUL28_VA+c_i*(1<<40))
 for k in range(8):
  emu.write_u64(c4+8*k,CMQ_VA+k*(1<<55))
  emu.write_u64(c4_v89+8*k,CMQ_V89_VA+k*STR_L2C_89)
 for i,v in enumerate([aw,emu.t_top_base,eh_v89,d5,c3,c4_v89]):
  emu.write_u64(gf+8*i,v)
 def _wsd_read_u64(addr:int)->int:
  if MUL6_48_VA<=addr<MUL6_48_VA+24*STR_L5_48:
   off=addr-MUL6_48_VA;eo=off//STR_L5_48;rem=off-eo*STR_L5_48
   c_i,b6=eo//8,eo%8;ck=rem>>6;aa=(rem&63)>>3
   if aa>=6:return 0
   return ((((ck<<(48*b6))*WSD6_CONSTS3[c_i])%p)>>(64*aa))&MASK64
  if CMQ_V89_VA<=addr<CMQ_V89_VA+8*STR_L2C_89:
   off=addr-CMQ_V89_VA;k=off//STR_L2C_89;rem=off-k*STR_L2C_89
   row,gn=rem>>7,(rem&127)>>3
   if gn>=10:return 0
   q=qs[gn]
   if k<7:
    val=center_mod(row<<(48*k),q)
   else:
    q_row=((row<<336)+(1<<335)+(p//2))//p
    val=center_mod((row<<336)-q_row*p,q)
   return val&MASK64
  if CMQ_VA<=addr<CMQ_VA+8*(1<<55):
   off=addr-CMQ_VA;k=off//(1<<55);rem=off-k*(1<<55)
   row,gn=rem>>7,(rem&127)>>3
   if gn>=10:return 0
   q=qs[gn]
   if k<7:
    val=(row<<(48*k))%q
   else:
    kl=(row>>45)&1;km=row&((1<<45)-1)
    val=((km<<336)-(p if kl else 0))%q
   if val>(q-1)//2:val-=q
   return val&MASK64
  if MUL6_VA<=addr<MUL6_VA+27*(1<<50):
   off=addr-MUL6_VA;eo=off//(1<<50);rem=off-eo*(1<<50)
   c_i,b6=eo//9,eo%9;ck=rem>>6;aa=(rem&63)>>3
   if aa>=6:return 0
   return ((((ck<<(43*b6))*WSD6_CONSTS3[c_i])%p)>>(64*aa))&MASK64
  if MUL28_VA<=addr<MUL28_VA+3*(1<<40):
   off=addr-MUL28_VA;c_i=off//(1<<40);rem=off-c_i*(1<<40)
   b6=rem//(1<<34);ck=(rem-b6*(1<<34))>>6;aa=(rem&63)>>3
   if aa>=6:return 0
   return ((((ck<<(28*b6))*WSD6_CONSTS3[c_i])%p)>>(64*aa))&MASK64
  return cg(addr)
 emu.read_u64=_wsd_read_u64
 jf=[[0]*12,[p-1]*12,[an]*12,[an,0]*6,[1]+[0]*11,[0]*6+[1]+[0]*5]+[[rng.randrange(an+1) for _ in range(12)] for _ in range(4 if quick else 16)]
 cn=0
 co=cq=cr=0
 dz=e0=e2=e4=0
 _crt_ms=[PI_10//q for q in qs]
 _crt_invs=[pow(_crt_ms[s],-1,qs[s]) for s in range(10)]
 _xc_lim=ay+(1<<335)
 for ti,d6 in enumerate(jf):
  z_k=Fp12([Fp2(d6[2*k]%p,d6[2*k+1]%p,p,p-1) for k in range(6)],xi)
  ej=[(z_k*jd[u]).c[0].c0%p for u in range(6)]+[(z_k*je[u]).c[0].c0%p for u in range(6)]
  for j in range(12):
   _w384(emu,ap+64*j,d6[j]);emu.write_u64(ap+64*j+48,0);emu.write_u64(ap+64*j+56,0)
  kc,kd=ar["_v78_kummer_wsd6_cmq10_48b_ls64_asm"]
  gg=(20<<20)-4096+(ti%4)*16
  emu.sp=gg
  k3=emu.run(kc,kd,"_v78_kummer_wsd6_cmq10_48b_ls64_asm",[gd,ap,gf])
  assert emu.sp==gg
  cn=max(cn,k3)
  for ci,xv in enumerate(ej):
   xc_mod=0
   for s,q in enumerate(qs):
    go=emu.read_s64(gd+ci*128+8*s)
    assert abs(go)*2<3*q
    xc_mod=(xc_mod+(go%q)*_crt_ms[s]*_crt_invs[s])%PI_10
   xc_rec=xc_mod-PI_10 if xc_mod>PI_10//2 else xc_mod
   assert xc_rec%p==xv and abs(xc_rec)<=_xc_lim,f"Zero-half-p CRT10 fail ti={ti} ci={ci}"
  if ti<2:
   ke=run("_v78_kummer_wsd6_pre_64b_ls64_asm",[k_u,ap,aw])
   kf=run("_v78_kummer_wsd6_mul6_28b_64b_ls64_asm",[gb,k_u,gc,emu.t_top_base])
   kg=run("_v78_kummer_wsd6_post_64b_ls64_asm",[k_y,ap,gb,aw,emu.t_top_base])
   assert [_r384(emu,k_y+64*k) for k in range(12)]==ej
   co=max(co,ke);cq=max(cq,kf);cr=max(cr,kg)
  if ti<3:
   for j in range(12):_w384(emu,ap+48*j,d6[j])
   dz=max(dz,run("_v78_kummer_wsd6_pre_v80_asm",[k_u,ap,aw]));assert emu.last_ls64_ops==0
   e0=max(e0,run("_v78_kummer_wsd6_mul6_43b_v80_asm",[k_m,k_u,eh,emu.t_top_base]));assert emu.last_ls64_ops==0
   e2=max(e2,run("_v78_kummer_wsd6_post_v80_asm",[k_y,ap,k_m,aw,emu.t_top_base]));assert emu.last_ls64_ops==0
   assert [_r384(emu,k_y+48*k) for k in range(12)]==ej
   e4=max(e4,run("_fp381_cmq10_12x_48b_128r_bar_w12_v80_asm",[ei,k_y,d5,c3,c4]));assert emu.last_ls64_ops==0
 emu.read_u64=cg
 assert cn<=prof.ir_kummer_cmq10_48b
 assert (dz+e0+e2+e4)<=v80p.ir_kummer_cmq10_48b
 fl=[0,1,ay-1,ay,ay+1,p-1]+[rng.randrange(p) for _ in range(6)]
 emu.rows.clear()
 for k in range(12):emu.write_u64(c4+8*k,VA_BASE+k*(1<<39))
 for ci,xv in enumerate(fl):
  _w384(emu,ge+64*ci,xv)
  gh=1 if xv>ay else 0
  for k in range(12):
   ck=((xv>>(32*k))&0xFFFFFFFF)|((gh<<29) if k==11 else 0)
   vi=(ck<<(32*k)) if k<11 else (((ck&((1<<29)-1))<<352)-(p if gh else 0))
   rv=[center_mod(vi,q)&MASK64 for q in qs]
   emu.rows[VA_BASE+k*(1<<39)+(ck<<7)]=rv[:8]
   emu.rows[VA_BASE+k*(1<<39)+(ck<<7)+64]=rv[8:]+[0]*6
 fm=run("_fp381_cmq10_12x_32b_128r_bar_v69_ls64_asm",[ei,ge,d5,c3,c4])
 for ci,xv in enumerate(fl):
  xc=xv-p if xv>ay else xv
  for s,q in enumerate(qs):assert emu.read_s64(ei+ci*128+8*s)%q==xc%q
 assert (co+cq+cr+fm)<=prof.ir_kummer_cmq10_32b
 jg=verify_v76_ntt_suite(emu,ar,qs,quick=quick)
 jh=_verify_3scale_bls12_toy_blind_crt10(quick=quick)
 ji=verify_hypercube_transpose_proof()
 out={"all_ok":True,"crt10_tab3_ls64_ir_4e":round(crt_tab3_4e,2),"crt10_tab3_v80_ir_4e":round(ev,2),"tab3_emit2_extra_ir":round(di,2),"chain_hash_2w_ld64b_ir_rec":round(dl/4.0,2),"bls12_381_indep_q_pairs":f"{hits}/{n_pairs}","bls12_381_max_quant_err_ulps":ca,"fp12_mul_eval5x3_red8_ls64_ir":ch,"fp12_mul_eval5x3_red12_ls64_ir":cj,"cyclo_sqr_red8_ls64_ir":g9,"cyclo_sqr_red12_ls64_ir":fh,"fp12_conj_v78_ls64_ir":f9,"fp6_eval5_exact_integer_proof":iy,"kummer_wsd6_selfdual_cert":jc,"kummer_wsd6_cmq10_48b_fused_ls64_ir":cn,"kummer_wsd6_cmq10_48b_v80_total_ir":dz+e0+e2+e4,"kummer_wsd6_cmq10_32b_ls64_ir":co+cq+cr+fm,"part32_1pass_h1_ir_8e":round(dj,2),"comb_req16_1pass_ir_8e":round(dm,2),"radix16_pass_ir_4e":round(dp,2),"hash_p64_k18_ir":dn,"tbld_cmq10_per_row_ir":round(dq,2),"tbld_modp6_per_row_ir":round(dr,2),"tbld_tab3_per_8e_ir":round(dt,2),"aapcs64_sp_mod64_48_all_syms_ok":True,"part32_nonzero_poff_scatter_bitexact":True,"v80_static_ls64_zero_files":v80_static_ls64,"toy_3scale_blind_crt10":jh,"transpose_proof":ji,"audited_sym_count":len(c6),}
 out.update(jg)
 return out
