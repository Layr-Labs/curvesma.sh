"""Exact Z/2^64Z algebraic proof, single-source interval steps, and adversarial corner-vector
auditor for all Track W42 (bls-v103-w42) Hybrid Radix-4/Radix-8 Fused-Shoup CT, In-Reg Radix-4x4,
Sign-Absorbed 9-Fused F26O, 3-Fused untw/pw_mont, Both-D3 Fused idft6, 6-Fused fwd12, and Seams A/B/C.
Author:odinfree | Pure 7-bit ASCII.
"""
from __future__ import annotations
from fractions import Fraction
from typing import Callable,Dict,List,Tuple
import math
import random
from ledger_prob import BLS_P,HEADLINE_CRT_STEP,HEADLINE_D,V76_CRT10_18X_C_LIST,V103_18X_HYBRID_SCHEDS
MASK192=(1 << 192)-1
MASK256=(1 << 256)-1
MASK64=(1 << 64)-1
SIGN64=1 << 63
S_OUT=(1,1,1,1,-1,1,-1,1)
S_R4=(1,1,-1,-1)
S_BP2B_SA=(1,1,1,1,1,1,-1,1)
FWD12_SIGNS=(1,1,1,-1,1,-1,1,1,1,1,-1,-1)
def _s64(x:int) -> int:
 v=x & MASK64
 return v-(1 << 64) if v>=SIGN64 else v
def _exact_round_div(num:int,den:int) -> int:
 return (num+(den >> 1))//den
def _center_mod(x:int,q:int) -> int:
 r=x%q
 return r-q if r>(q >> 1) else r
def _shoup_pair(w:int,q:int,neg_sh:bool=False) -> Tuple[int,int]:
 wc=_center_mod(w,q)
 sh=_exact_round_div(wc << 64,q) if wc>=0 else -_exact_round_div((-wc) << 64,q)
 return wc,(-sh if neg_sh else sh)
def _find_g(c:int,q:int) -> int:
 pf=sorted({2,3} | {df for df in range(2,550) if c%df==0})
 return next(x for x in range(2,500) if all(pow(x,(q-1)//f,q)!=1 for f in pf))
def _py_r8_ct_ref(vec8:List[int],tw7:List[int],w8:int,q:int) -> List[int]:
 tw_nat=[1,tw7[3],tw7[1],tw7[5],tw7[0],tw7[4],tw7[2],tw7[6]]
 r=[(vec8[k]*tw_nat[k])%q for k in range(8)]
 return [sum(r[k]*pow(w8,(j*k)%8,q) for k in range(8))%q for j in range(8)]
def _py_r8_gs_ref(vec8:List[int],tw7:List[int],w8i:int,q:int) -> List[int]:
 y=[sum(vec8[k]*pow(w8i,(j*k)%8,q) for k in range(8))%q for j in range(8)]
 tw_nat=[1,tw7[3],tw7[1],tw7[5],tw7[0],tw7[4],tw7[2],tw7[6]]
 return [(y[j]*tw_nat[j])%q for j in range(8)]
def _py_r4_ct_ref(vec4:List[int],w1:int,w4:int,q:int) -> List[int]:
 w2=(w1*w1)%q
 w3=(w2*w1)%q
 r=[vec4[0]%q,(vec4[1]*w1)%q,(vec4[2]*w2)%q,(vec4[3]*w3)%q]
 return [sum(r[k]*pow(w4,(j*k)%4,q) for k in range(4))%q for j in range(4)]
def _pack_r4_tw_grp(emu,addr:int,w1:int,w4:int,q:int,is_neg:bool) -> None:
 w2=(w1*w1)%q
 if not is_neg:
  pairs=[_shoup_pair(w2,q,False),_shoup_pair(w1,q,False),_shoup_pair((-w4*w1)%q,q,False)]
 else:
  pairs=[_shoup_pair(w2,q,True),_shoup_pair((-w1)%q,q,True),_shoup_pair((w4*w1)%q,q,True)]
 for k,(wc,sh) in enumerate(pairs):
  emu.write_s64(addr+16*k,wc)
  emu.write_s64(addr+16*k+8,sh)
def _pack_r4x4_tile_tw(emu,addr:int,wA:int,wBs:List[int],w4:int,q:int,is_neg_a:bool) -> None:
 _pack_r4_tw_grp(emu,addr,wA,w4,q,is_neg_a)
 emu.write_s64(addr+48,0);emu.write_s64(addr+56,0)
 def _p3(w,neg):
  w2=(w*w)%q
  if not neg:
   return [_shoup_pair(w2,q,False),_shoup_pair(w,q,False),_shoup_pair((-w4*w)%q,q,False)]
  return [_shoup_pair(w2,q,True),_shoup_pair((-w)%q,q,True),_shoup_pair((w4*w)%q,q,True)]
 g0,g1,g2,g3=_p3(wBs[0],False),_p3(wBs[1],False),_p3(wBs[2],True),_p3(wBs[3],True)
 seq=[g0[0],g0[1],g0[2],g1[0], g1[1],g1[2],g2[0],g2[2], g2[1],g3[0],g3[1],g3[2]]
 for k,(wc,sh) in enumerate(seq):
  emu.write_s64(addr+64+16*k,wc)
  emu.write_s64(addr+64+16*k+8,sh)
def step_r4_f26o(qv:int,H:float,in_iv,bar_r0:bool):
 """Single-source exact interval step for W42 Radix-4 Fused-Shoup CT (S_R4=(+1,+1,-1,-1), pos & bar_neg neg)."""
 pk_all=0.0
 outs=[]
 for neg_in,masks in ((False,(0,0,0)),(True,(1,1,1))):
  m0,m1,m2=masks
  iv=neg_iv(in_iv) if neg_in else in_iv
  r0=(bar_neg(iv,qv) if neg_in else bar_pos(iv,qv)) if bar_r0 else iv
  t2=shoup_iv(iv,H,bool(m0))
  t3=shoup_iv(iv,H,bool(m0))
  a0,nb0=add_iv(r0,t2),sub_iv(t2,r0)
  a1,nb1=add_iv(iv,t3),sub_iv(t3,iv)
  v0=shoup_iv(a1,H,bool(m1))
  v1=shoup_iv(nb1,H,bool(m2))
  if not neg_in:
   y0,ny2=add_iv(a0,v0),sub_iv(v0,a0)
   ny3,y1=add_iv(nb0,v1),sub_iv(v1,nb0)
  else:
   ny2,y0=add_iv(a0,v0),sub_iv(v0,a0)
   y1,ny3=add_iv(nb0,v1),sub_iv(v1,nb0)
  pk=mx_iv(iv,r0,t2,t3,a0,nb0,a1,nb1,v0,v1,y0,y1,ny2,ny3)
  pk_all=max(pk_all,pk)
  outs.extend([y0,y1,neg_iv(ny2),neg_iv(ny3)])
 return pk_all,union_iv(*outs)
def step_r4_untw_bar3(qv:int,H:float,r):
 """Single-source exact interval step for W42 r4_ct_untw_bar3 (bars on a0, a1, b0; S_R4 output)."""
 a0,b0=add_iv(r,r),sub_iv(r,r)
 pk=mx_iv(r,a0,b0)
 a0b=bar_pos(a0,qv)
 b0b=bar_pos(b0,qv)
 v1=shoup_iv(b0,H,False)
 y0,y2=add_iv(a0b,a0b),sub_iv(a0b,a0b)
 ny3,y1=add_iv(b0b,v1),sub_iv(v1,b0b)
 pk=max(pk,mx_iv(a0b,b0b,v1,y0,y2,ny3,y1))
 return pk,union_iv(y0,y1,y2,neg_iv(ny3))
def add_iv(a,b):
 return (a[0]+b[0],a[1]+b[1])
def sub_iv(a,b):
 return (a[0]-b[1],a[1]-b[0])
def neg_iv(a):
 return (-a[1],-a[0])
def mul2_iv(a):
 return (2.0*a[0],2.0*a[1])
def union_iv(*ivs):
 return (min(x[0] for x in ivs),max(x[1] for x in ivs))
def mx_iv(*ivs):
 return max(max(abs(x[0]),abs(x[1])) for x in ivs)
def bar_pos(a,qv):
 mu=_exact_round_div(1 << 64,qv)
 e=mx_iv(a)*(abs(mu*qv-(1 << 64)) / (1 << 64))
 return (-e,1.0+e)
def bar_neg(a,qv):
 mu=_exact_round_div(1 << 64,qv)
 e=mx_iv(a)*(abs(mu*qv-(1 << 64)) / (1 << 64))
 return (-1.0-e,e)
def shoup_iv(a,H,is_madd:bool):
 e=mx_iv(a) / (4.0*H)
 return (-1.0-e,e) if is_madd else (-e,1.0+e)
def step_ct_f26o_w36(qv:int,H:float,in_iv,bar_r0:bool):
 """Single-source exact interval step for W36 9-fused F26O Sign-Absorbed Pair (pos & exact-symmetry bar_neg neg)."""
 m_pos=(1,0,0,0,1,0,0,0) if bar_r0 else (0,0,1,1,1,0,0,0)
 m_neg=(1-m_pos[0],1-m_pos[1],1-m_pos[2],1-m_pos[3],m_pos[4],m_pos[5],1-m_pos[6],1-m_pos[7])
 pk_all=0.0
 outs=[]
 for neg_in,masks in ((False,m_pos),(True,m_neg)):
  m_w4,m_w2,m_jw2,m_w6,m_w1,m_jw1,m_c1,m_c2=masks
  iv=neg_iv(in_iv) if neg_in else in_iv
  r0=(bar_neg(iv,qv) if neg_in else bar_pos(iv,qv)) if bar_r0 else iv
  t4=shoup_iv(iv,H,bool(m_w4))
  t6=shoup_iv(iv,H,bool(m_w4))
  u5=shoup_iv(iv,H,bool(m_w4))
  u3=shoup_iv(iv,H,bool(m_w2))
  u7=shoup_iv(iv,H,bool(m_w6))
  s26,nd26=add_iv(iv,t6),sub_iv(t6,iv)
  a2=shoup_iv(s26,H,bool(m_w2))
  b2w=shoup_iv(nd26,H,bool(m_jw2))
  a0,nb0=add_iv(r0,t4),sub_iv(t4,r0)
  u0,nu1=add_iv(a0,a2),sub_iv(a2,a0)
  ne0,e1=add_iv(nb0,b2w),sub_iv(b2w,nb0)
  a1p,nb1p=add_iv(iv,u5),sub_iv(u5,iv)
  a3p,nb3p=add_iv(u3,u7),sub_iv(u7,u3)
  v0p,v1p=add_iv(a1p,a3p),sub_iv(a1p,a3p)
  ndpp,ndmp=add_iv(nb1p,nb3p),sub_iv(nb1p,nb3p)
  v0=shoup_iv(v0p,H,bool(m_w1))
  v1w=shoup_iv(v1p,H,bool(m_jw1))
  tp=shoup_iv(ndpp,H,bool(m_c1))
  tm=shoup_iv(ndmp,H,bool(m_c2))
  d2,nd3=add_iv(tp,tm),sub_iv(tm,tp)
  if not neg_in:
   y0,ny4=add_iv(u0,v0),sub_iv(v0,u0)
   ny6,y2=add_iv(nu1,v1w),sub_iv(v1w,nu1)
   y1,y5=sub_iv(d2,ne0),neg_iv(add_iv(ne0,d2))
   y7,y3=add_iv(e1,nd3),sub_iv(e1,nd3)
  else:
   ny4,y0=add_iv(u0,v0),sub_iv(v0,u0)
   y2,ny6=add_iv(nu1,v1w),sub_iv(v1w,nu1)
   y5,y1=add_iv(ne0,d2),sub_iv(ne0,d2)
   y3,y7=sub_iv(nd3,e1),neg_iv(add_iv(e1,nd3))
  pk=mx_iv(
   iv,r0,t4,t6,u5,u3,u7,s26,nd26,a0,nb0,a2,b2w,u0,nu1,ne0,e1,
   a1p,nb1p,a3p,nb3p,v0p,v1p,ndpp,ndmp,v0,v1w,tp,tm,d2,nd3,
   y0,y1,y2,y3,ny4,y5,ny6,y7,
  )
  pk_all=max(pk_all,pk)
  outs.extend([y0,y1,y2,y3,neg_iv(ny4),y5,neg_iv(ny6),y7])
 return pk_all,union_iv(*outs)
def step_fwd12_iv(qv:int,H:float,iv_cmq=(-4.0,4.0)):
 """Single-source exact interval step for W36 6-fused fwd12_1mul_bar4_bar048."""
 c0_r,c2_r=add_iv(iv_cmq,iv_cmq),sub_iv(iv_cmq,iv_cmq)
 sw4=shoup_iv(iv_cmq,H,False)
 c13_r=union_iv(add_iv(iv_cmq,sw4),sub_iv(sw4,iv_cmq))
 s0_r,d0=add_iv(c0_r,c0_r),sub_iv(c0_r,c0_r)
 s0=bar_pos(s0_r,qv)
 w0=shoup_iv(d0,H,False)
 r0_2,s0_2=mul2_iv(c0_r),mul2_iv(s0)
 y0_0,m0=add_iv(r0_2,s0_2),sub_iv(r0_2,s0)
 pk_f12=mx_iv(c0_r,c2_r,sw4,c13_r,s0_r,s0,d0,w0,r0_2,s0_2,y0_0,m0,add_iv(m0,w0),sub_iv(m0,w0))
 iv_u=union_iv(bar_pos(y0_0,qv),bar_pos(add_iv(m0,w0),qv),bar_pos(sub_iv(m0,w0),qv))
 t_outs=[]
 for ci in (c2_r,c13_r):
  si_r,di=add_iv(ci,ci),sub_iv(ci,ci)
  si=bar_pos(si_r,qv)
  wi=shoup_iv(di,H,False)
  r0i_2,si_2=mul2_iv(ci),mul2_iv(si)
  y0i,mi=add_iv(r0i_2,si_2),sub_iv(r0i_2,si)
  ny0i=sub_iv(neg_iv(r0i_2),si_2)
  nmi=add_iv(neg_iv(r0i_2),si)
  pk_f12=max(
   pk_f12,
   mx_iv(ci,si_r,si,di,wi,r0i_2,si_2,y0i,mi,ny0i,nmi,
    add_iv(mi,wi),sub_iv(wi,mi),add_iv(nmi,wi),sub_iv(wi,nmi)),
  )
  t_outs.extend([y0i,neg_iv(ny0i),add_iv(mi,wi),neg_iv(sub_iv(wi,mi)),
     sub_iv(wi,nmi),neg_iv(add_iv(nmi,wi))])
 return pk_f12,iv_u,union_iv(*t_outs)
def step_idft6_fold_iv(qv:int,H:float,iv_ct,id6_nb:int,odd_unreduced:bool=False):
 """Single-source exact interval step for W36 Both-D3 Fused idft6_tw8 + fold (-D3 even, +w*D3 odd)."""
 s_e,d_e=add_iv(iv_ct,iv_ct),sub_iv(iv_ct,iv_ct)
 sb_e=bar_pos(s_e,qv)
 x0b_e=iv_ct if id6_nb>=1 else bar_neg(iv_ct,qv)
 ndw_e=shoup_iv(d_e,H,False)
 e0=add_iv(x0b_e,sb_e)
 t0_e=sub_iv(sb_e,mul2_iv(x0b_e))
 e2,ne1=add_iv(t0_e,ndw_e),sub_iv(ndw_e,t0_e)
 pk_i0=mx_iv(s_e,d_e,sb_e,x0b_e,ndw_e,e0,t0_e,e2,ne1)
 s_o,d_o=add_iv(iv_ct,iv_ct),sub_iv(iv_ct,iv_ct)
 so_sum,so_t0=add_iv(iv_ct,s_o),sub_iv(s_o,mul2_iv(iv_ct))
 if odd_unreduced:
  o0,t0_o,dw_o=so_sum,so_t0,d_o
 else:
  o0,t0_o,dw_o=shoup_iv(so_sum,H,False),shoup_iv(so_t0,H,False),shoup_iv(d_o,H,False)
 o1,no2=add_iv(t0_o,dw_o),sub_iv(dw_o,t0_o)
 pk_i1=mx_iv(s_o,d_o,so_sum,so_t0,o0,t0_o,dw_o,o1,no2)
 y0,y3=add_iv(e0,o0),sub_iv(e0,o0)
 y1,y4=sub_iv(o1,ne1),neg_iv(add_iv(ne1,o1))
 y5,y2=add_iv(e2,no2),sub_iv(e2,no2)
 pk_id6=max(pk_i0,pk_i1,mx_iv(y0,y3,y1,y4,y2,y5))
 iv_sub2=sub_iv(y2,mul2_iv(y3))
 iv_fold=union_iv(add_iv(y0,y3),add_iv(y1,y4),add_iv(y2,y5),iv_sub2)
 return pk_id6,mx_iv(iv_fold),iv_fold
def step_inv12_crt10_iv(qv:int,H:float,iv_o):
 """Single-source exact interval step for 6-fused zero-lsl +8q/+8q inv12_crt10."""
 x_k4_0=bar_pos(iv_o,qv)
 x_k4_1=shoup_iv(iv_o,H,False)
 x_k4_2=shoup_iv(iv_o,H,True)
 x_k4_3=shoup_iv(iv_o,H,True)
 lo_p,hi_p,wp=1e9,-1e9,0.0
 r_rows=[]
 for k3 in range(3):
  x0s=(x_k4_0[0]+8.0,x_k4_0[1]+8.0) if k3 in (1,2) else x_k4_0
  x2s=x_k4_2
  tt0,ntt1=add_iv(x0s,x2s),sub_iv(x2s,x0s)
  tt2,nd13=add_iv(x_k4_1,x_k4_3),sub_iv(x_k4_3,x_k4_1)
  tt3=shoup_iv(nd13,H,False)
  c4=[add_iv(tt0,tt2),sub_iv(tt3,ntt1),sub_iv(tt0,tt2),neg_iv(add_iv(ntt1,tt3))]
  wp=max(wp,mx_iv(x0s,x2s,tt0,ntt1,tt2,nd13,tt3,*c4))
  r_rows.append(c4)
 for c4i in range(4):
  s3=add_iv(r_rows[1][c4i],r_rows[2][c4i])
  d3_in=sub_iv(r_rows[1][c4i],r_rows[2][c4i])
  d3=shoup_iv(d3_in,H,False)
  a2=add_iv(r_rows[0][c4i],r_rows[0][c4i])
  y0=add_iv(r_rows[0][c4i],s3)
  mt=sub_iv(s3,a2)
  y1,y2=add_iv(mt,d3),sub_iv(mt,d3)
  wp=max(wp,mx_iv(d3_in,d3,a2))
  lo_p=min(lo_p,y0[0],y1[0],y2[0])
  hi_p=max(hi_p,y0[1],y1[1],y2[1],s3[1])
 return wp,lo_p,hi_p
def _prove_fused_shoup_bf_z64(c_list:Tuple[int,...],qs:List[int]) -> Dict:
 """Prove exact bit-identity over Z/2^64Z and exact integers across all 10 CRT primes:
 1. 4-insn Fused Shoup-Butterfly (both msub and madd)
 2. 2-insn negated-a butterfly
 3. Exact-symmetry bar_neg(-x)+sign-absorbed 9-fused F26O pos/neg pair!
 """
 n_cases=0
 for c,q in zip(c_list,qs):
  g=_find_g(c,q)
  mu=_exact_round_div(1 << 64,q)
  w8=pow(g,(q-1)//8,q)
  inv2=(q+1)//2
  w4=pow(w8,2,q)
  w8p=((w8+pow(w8,3,q))*inv2)%q
  w8m=((w8-pow(w8,3,q))*inv2)%q
  tws=[1,q-1,(q-1)//2,(q+1)//2,w4,(-w4)%q,w8p,(-w8p)%q,w8m,(-w8m)%q]
  vals=[0,1,-1,q,-q,2*q,-2*q,3*q,-3*q,3*q-1,-3*q+1,4*q,-4*q,7*q,-7*q]
  for x in vals:
   nx=_s64(-x)
   qh_p=(x*mu) >> 64
   bp=_s64(x-qh_p*q)
   qh_n=(nx*(-mu)) >> 64
   bn=_s64(nx+qh_n*q)
   assert bp%q==x%q and bn%q==(-x)%q
   assert -1.1*q<=bn<=0.1*q and -0.1*q<=bp<=1.1*q
  for w in tws:
   for neg_sh in (False,True):
    wc,sh=_shoup_pair(w,q,neg_sh=neg_sh)
    for a in vals:
     for x in vals:
      qh=(x*sh) >> 64
      r_ex=x*wc+qh*q if neg_sh else x*wc-qh*q
      r_5=_s64(_s64(x*wc)+qh*q) if neg_sh else _s64(_s64(x*wc)-qh*q)
      assert r_5==r_ex and r_5%q==(x*w)%q
      sum_ref=_s64(a+r_5)
      diff_ref=_s64(a-r_5)
      t_f=_s64(x*wc+a)
      x_out=_s64(t_f+qh*q) if neg_sh else _s64(t_f-qh*q)
      a_out=_s64(x_out-_s64(a << 1))
      assert x_out==sum_ref==a+r_ex
      assert a_out==-diff_ref==-(a-r_ex)
      na=_s64(-a)
      y_pos=_s64(r_5-na)
      y_neg=_s64(y_pos-_s64(r_5 << 1))
      assert y_pos==sum_ref and y_neg==diff_ref
      n_cases += 1
 return {
  "z64_exact_cases": n_cases,
  "bar_neg_exact_symmetry_ok": True,
  "all_10_primes_both_polarities_exact": True,
 }
def _corner_vec(q:int,n:int,b:int=3,shift:int=0) -> List[int]:
 pat=[0,b*q,-b*q,b*q-1,-b*q+1,q,-q,2*q,-2*q,3*q,-3*q,1,-1,q-1,-(q-1),(b*q)//2]
 return [pat[(i+shift+(i >> 3))%len(pat)] for i in range(n)]
def verify_v100_fused_corners(emu,run:Callable,c_list:Tuple[int,...],qs:List[int]) -> Dict:
 """Run adversarial corner-vector audits across ALL W36 _v100_ kernels + neg1 entries + Seams A/B + distinct n_grp=8."""
 alg=_prove_fused_shoup_bf_z64(c_list,qs)
 spec_a,tw_a,buf_a,out_a=0x70000,0x71000,0x140000,0x200000
 s3_a,tw8_a,s12_a,tw12_a=0x7E000,0x80000,0x7E800,0x7EA00
 ct_neg_p=[True,False,True,False,True,False,True]
 ct_neg_m=[not x for x in ct_neg_p]
 tw_exp=[4,2,6,1,5,3,7]
 kernels_checked=0
 for p_idx in (0,9):
  c,q=c_list[p_idx],qs[p_idx]
  H=((1 << 63)-1) / q
  mu=_exact_round_div(1 << 64,q)
  g=_find_g(c,q)
  inv2=(q+1)//2
  w8=pow(g,(q-1)//8,q)
  w8i=pow(w8,-1,q)
  w4=pow(w8,2,q)
  w8p,w8m=((w8+pow(w8,3,q))*inv2)%q,((w8-pow(w8,3,q))*inv2)%q
  w4i=pow(w8i,2,q)
  w8ip,w8im=((w8i+pow(w8i,3,q))*inv2)%q,((w8i-pow(w8i,3,q))*inv2)%q
  w6=pow(g,(q-1)//6,q)
  w6i=pow(w6,-1,q)
  w3p=pow(g,(q-1)//3,q)
  w3i_p=pow(w3p,-1,q)
  w4p=pow(g,(q-1)//4,q)
  w4i_p=pow(w4p,-1,q)
  def _load_sp(sp):
   for i,sv in enumerate(sp):
    emu.write_s64(spec_a+8*i,sv)
  spec_p=[q,mu,*_shoup_pair(w4,q,False),*_shoup_pair((-w8p)%q,q,False),*_shoup_pair((-w8m)%q,q,False)]
  _load_sp(spec_p)
  def _load_tw_w36(bar_r0:bool,n_grp:int,start_gi:int=0):
   m_pos=(1,0,0,0,1,0,0,0) if bar_r0 else (0,0,1,1,1,0,0,0)
   m_neg=(1-m_pos[0],1-m_pos[1],1-m_pos[2],1-m_pos[3],m_pos[4],m_pos[5],1-m_pos[6],1-m_pos[7])
   tw_g=[]
   for gi in range(n_grp):
    is_neg=((gi+start_gi) & 5)==4
    masks=m_neg if is_neg else m_pos
    s_w1=-1 if is_neg else 1
    bt=pow(g,(q-1)//64*((5*gi+3)%63+1),q)
    tref=[pow(bt,e,q) for e in tw_exp]
    tw_g.append((tref,is_neg))
    t8=[tref[0],tref[1],(w4*tref[1])%q,tref[2],(s_w1*bt)%q,(s_w1*w4*bt)%q,((-w8p)*bt)%q,((-w8m)*bt)%q]
    for k in range(8):
     wc,sh=_shoup_pair(t8[k],q,neg_sh=bool(masks[k]))
     emu.write_s64(tw_a+gi*128+16*k,wc)
     emu.write_s64(tw_a+gi*128+16*k+8,sh)
   return tw_g
  for bar_r0,sym,sym_n,is_exit in (
   (False, "_ntt60_v100_18x_r8_ct_nobar_u4_ls64_asm", "_ntt60_v100_18x_r8_ct_nobar_neg1_u4_ls64_asm", False),
   (True, "_ntt60_v100_18x_r8_ct_bar_u4_ls64_asm", "_ntt60_v100_18x_r8_ct_bar_neg1_u4_ls64_asm", False),
   (False, "_ntt60_v100_18x_r8_ct_nobar_exit_u1_ls64_asm", "_ntt60_v100_18x_r8_ct_nobar_exit_neg1_u1_ls64_asm", True),
   (True, "_ntt60_v100_18x_r8_ct_bar_exit_u1_ls64_asm", "_ntt60_v100_18x_r8_ct_bar_exit_neg1_u1_ls64_asm", True),
  ):
   tw_g=_load_tw_w36(bar_r0,8,0)
   v_pos=[]
   for gi in range(8):
    v_pos.extend(_corner_vec(q,320,3,gi*3))
   for gi in range(8):
    _,is_neg=tw_g[gi]
    for j in range(320):
     v=-v_pos[gi*320+j] if is_neg else v_pos[gi*320+j]
     emu.write_s64(buf_a+8*(gi*320+j),v)
   run(sym,[buf_a,5,320,tw_a,spec_a,8],sp_mod=16)
   for gi in range(8):
    tref,_=tw_g[gi]
    for blk in range(40):
     g8=[emu.read_s64(buf_a+8*(gi*320+blk+40*l)) for l in range(8)]
     e8=_py_r8_ct_ref([v_pos[gi*320+blk+40*l] for l in range(8)],tref,w8,q)
     for l,(gv,ev) in enumerate(zip(g8,e8)):
      sg=1 if is_exit else S_OUT[l]
      assert (sg*gv)%q==ev and abs(gv)<H*q
   tw1=_load_tw_w36(bar_r0,1,4)
   v1=_corner_vec(q,256,3,5)
   for j,v in enumerate(v1):
    emu.write_s64(buf_a+8*j,-v)
   run(sym_n,[buf_a,4,256,tw_a,spec_a,1],sp_mod=32)
   for blk in range(32):
    g8=[emu.read_s64(buf_a+8*(blk+32*l)) for l in range(8)]
    e8=_py_r8_ct_ref([v1[blk+32*l] for l in range(8)],tw1[0][0],w8,q)
    for l,(gv,ev) in enumerate(zip(g8,e8)):
     sg=1 if is_exit else S_OUT[l]
     assert (sg*gv)%q==ev and abs(gv)<H*q
   kernels_checked += 1
  bp_tws=[[pow(g,(q-1)//64*((gi*7+k+1)%63+1),q) for k in range(7)] for gi in range(23)]
  for sym,pol,is_sa in (
   ("_ntt60_v100_18x_bp2b_nomov_bar_u16_ls64_asm", 1, False),
   ("_ntt60_v102_18x_bp2b_sa_bar_u16_ls64_asm", 1, True),
   ("_ntt60_v100_18x_bp2b_nomov_nobar_u16_ls64_asm", 1, True),
   ("_ntt60_v100_18x_bp2b_nomov_nobar_m_u16_ls64_asm", -1, True),
  ):
   _load_sp([q,mu,*_shoup_pair(w4,q,pol<0),*_shoup_pair((-w8p)%q,q,pol<0),*_shoup_pair((-w8m)%q,q,pol<0)])
   negs_p=ct_neg_p if pol==1 else ct_neg_m
   negs_n=[not negs_p[0],not negs_p[1],not negs_p[2],*negs_p[3:]]
   bp_in=[_corner_vec(q,8,3,gi) for gi in range(23)]
   for gi in range(23):
    is_neg=(gi & 5)==4
    negs=negs_n if is_neg else negs_p
    for k in range(8):
     emu.write_s64(buf_a+gi*64+8*k,-bp_in[gi][k] if is_neg else bp_in[gi][k])
    for k in range(7):
     w_u=(-bp_tws[gi][k])%q if (is_neg and k>=3) else bp_tws[gi][k]
     wc,sh=_shoup_pair(w_u,q,neg_sh=negs[k])
     emu.write_s64(tw_a+gi*112+16*k,wc)
     emu.write_s64(tw_a+gi*112+16*k+8,sh)
   run(sym,[buf_a,23,spec_a,tw_a],sp_mod=32)
   for gi in range(23):
    ref8=_py_r8_ct_ref(bp_in[gi],bp_tws[gi],w8,q)
    for k in range(8):
     gv=emu.read_s64(buf_a+gi*64+8*k)
     sg=S_BP2B_SA[k] if is_sa else 1
     assert (sg*gv)%q==ref8[k] and abs(gv)<H*q
   kernels_checked += 1
  _load_sp(spec_p)
  for sym,n_v,b_in in (
   ("_ntt60_v100_18x_r8_ct_untw_u4_ls64_asm", 5, 1),
   ("_ntt60_v100_18x_r8_ct_untw_bar5_u1_ls64_asm", 4, 3),
   ("_ntt60_v100_18x_r8_ct_untw_bar7_u1_ls64_asm", 4, 3),
  ):
   grp_e=n_v*64
   u_in=_corner_vec(q,grp_e,b_in,1)+_corner_vec(q,grp_e,b_in,9)
   for i,v in enumerate(u_in):
    emu.write_s64(buf_a+8*i,v)
   run(sym,[buf_a,n_v,grp_e,tw_a,spec_a,2],sp_mod=48)
   for gi in (0,1):
    for blk in range(n_v*8):
     g8=[emu.read_s64(buf_a+8*(gi*grp_e+blk+(n_v*8)*l)) for l in range(8)]
     e8=_py_r8_ct_ref([u_in[gi*grp_e+blk+(n_v*8)*l] for l in range(8)],[1]*7,w8,q)
     for l,(gv,ev) in enumerate(zip(g8,e8)):
      assert (S_OUT[l]*gv)%q==ev and abs(gv)<H*q
   kernels_checked += 1
  _load_sp([q,mu,*_shoup_pair(w4i,q,False),*_shoup_pair((-w8ip)%q,q,False),*_shoup_pair((-w8im)%q,q,False)])
  q_inv_pos=pow(q,-1,1 << 64)
  r_inv_q=pow(1 << 64,-1,q)
  pwA=_corner_vec(q,192,3,2)
  pwB=_corner_vec(q,192,3,11)
  for i in range(192):
   emu.write_s64(buf_a+8*i,pwA[i])
   emu.write_s64(buf_a+16384+8*i,pwB[i])
  run("_ntt60_v100_18x_pw_mont_ct_untw_tr8_u8_ls64_asm", [out_a, buf_a, buf_a + 16384, 12, spec_a, q_inv_pos, 64], sp_mod=16)
  for t_pw in range(3):
   for r_loc in range(8):
    rp=8*t_pw+r_loc
    vr=[(pwA[8*rp+k]*pwB[8*rp+k]*r_inv_q)%q for k in range(8)]
    er=_py_r8_gs_ref(vr,[1]*7,w8i,q)
    for k in range(8):
     gv=emu.read_s64(out_a+t_pw*512+k*64+r_loc*8)
     assert (S_OUT[k]*gv)%q==er[k] and abs(gv)<H*q
  kernels_checked += 1
  for i,sv in enumerate([q,mu,*_shoup_pair(w4p,q,False),*_shoup_pair((w3i_p-w3p)%q,q,False)]):
   emu.write_s64(s12_a+8*i,sv)
  f12_in=[_corner_vec(q,8,4,k) for k in range(12)]
  for k in range(12):
   for l in range(8):
    emu.write_s64(buf_a+64*k+8*l,f12_in[k][l])
  run("_ntt60_v100_18x_fwd12_1mul_bar4_bar048_soa8_ls64_asm", [buf_a, 1, s12_a], sp_mod=16)
  for l in range(8):
   xe=[f12_in[j][l]%q for j in range(6)]
   xo=[f12_in[6+j][l]%q for j in range(6)]
   for k6 in range(6):
    r_ev=pow((q-w3p)%q,k6,q)
    sl_e=2*k6
    gve=emu.read_s64(buf_a+64*sl_e+8*l)
    assert (FWD12_SIGNS[sl_e]*gve)%q==(2*sum(xe[j]*pow(r_ev,j,q) for j in range(6)))%q and abs(gve)<H*q
    r_od=(w3i_p*w4i_p*r_ev)%q
    sl_o=2*k6+1
    gvo=emu.read_s64(buf_a+64*sl_o+8*l)
    assert (FWD12_SIGNS[sl_o]*gvo)%q==(2*sum(xo[j]*pow(r_od,j,q) for j in range(6)))%q and abs(gvo)<H*q
  kernels_checked += 1
  tw_b12=pow(g,(q-1)//256*19,q)
  for k4,is_neg in ((1,False),(2,True),(3,True)):
   wc,sh=_shoup_pair(pow(tw_b12,k4,q),q,neg_sh=is_neg)
   emu.write_s64(tw12_a+16*(k4-1),wc)
   emu.write_s64(tw12_a+16*(k4-1)+8,sh)
  for i,sv in enumerate([q,mu,*_shoup_pair((-w4i_p)%q,q,False),*_shoup_pair((w3i_p-w3p)%q,q,False)]):
   emu.write_s64(s12_a+8*i,sv)
  i12_in=[_corner_vec(q,8,14,k) for k in range(12)]
  for k in range(12):
   for l in range(8):
    emu.write_s64(buf_a+64*k+8*l,i12_in[k][l])
  run("_ntt60_v99_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm", [buf_a, 1, s12_a, out_a, tw12_a], sp_mod=32)
  for l in range(8):
   M12=[[(i12_in[(4*k3+3*k4)%12][l]*pow(tw_b12,k4,q))%q for k4 in range(4)] for k3 in range(3)]
   A4=[[sum(M12[k3][k4]*pow(w4i_p,(c4*k4)%4,q) for k4 in range(4))%q for c4 in range(4)] for k3 in range(3)]
   for c3 in range(3):
    for c4 in range(4):
     uv=emu.read_u64(out_a+640*((8*c3+9*c4)%12)+8*l)
     ev=(2*sum(A4[k3][c4]*pow(w3i_p,(c3*k3)%3,q) for k3 in range(3)))%q
     assert 0.8*q<uv<35.5*q and (((2*uv)%q==ev) if c3==0 else ((-uv)%q==ev))
  kernels_checked += 1
  d3_id6=(w3i_p-w3p)%q
  for i,sv in enumerate([q,mu,*_shoup_pair((-d3_id6)%q,q,False)]):
   emu.write_s64(s3_a+8*i,sv)
  wl=[pow(g,(q-1)//1024*(11+17*l),q) for l in range(24)]
  for v_i in range(3):
   for l in range(8):
    w_v=wl[8*v_i+l]
    wc_w,sh_w=_shoup_pair(w_v,q,False)
    wc_d,sh_d=_shoup_pair((w_v*d3_id6)%q,q,False)
    emu.write_s64(tw8_a+v_i*256+16*l,wc_w)
    emu.write_s64(tw8_a+v_i*256+16*l+8,sh_w)
    emu.write_s64(tw8_a+v_i*256+128+16*l,wc_d)
    emu.write_s64(tw8_a+v_i*256+128+16*l+8,sh_d)
  in_perm,out_perm=[0,3,4,1,2,5],[0,3,2,5,4,1]
  for sym in ("_ntt60_v100_idft6_nolsl_fold_bar2_u2_ls64_asm", "_ntt60_v100_idft6_nolsl_fold_nobar_x0_u2_ls64_asm"):
   c_id6=[_corner_vec(q,24,3,sl*3) for sl in range(6)]
   for sl in range(6):
    for l in range(24):
     emu.write_s64(buf_a+sl*192+8*l,c_id6[sl][l])
   run(sym,[buf_a,3,192,s3_a,tw8_a,0,12],sp_mod=48)
   for l in range(24):
    Xn=[0]*6
    for sl,kn in enumerate(in_perm):
     vs=c_id6[sl][l]%q
     Xn[kn]=(vs*wl[l])%q if (kn & 1) else vs
    ye=[(2*sum(Xn[k]*pow(w6i,(j*k)%6,q) for k in range(6)))%q for j in range(6)]
    for sl,jn in enumerate(out_perm):
     if jn==3:
      continue
     gv=emu.read_s64(buf_a+sl*192+8*l)
     assert abs(gv)<H*q and (((2*gv)%q==ye[jn]) if jn==0 else ((-gv)%q==ye[jn]))
   kernels_checked += 1
  bp2_tw=[[pow(g,(q-1)//64*(k+1)*(1+(gi%7)),q) for k in range(7)] for gi in range(8)]
  _load_sp(spec_p)
  negs_n=[not ct_neg_p[0],not ct_neg_p[1],not ct_neg_p[2],*ct_neg_p[3:]]
  for gi in range(8):
   is_neg=(gi & 5)==4
   negs=negs_n if is_neg else ct_neg_p
   for k in range(7):
    w_u=(-bp2_tw[gi][k])%q if (is_neg and k>=3) else bp2_tw[gi][k]
    wc,sh=_shoup_pair(w_u,q,neg_sh=negs[k])
    emu.write_s64(tw_a+gi*112+16*k,wc)
    emu.write_s64(tw_a+gi*112+16*k+8,sh)
  for ip1_s,id6_s in (
   ("_ntt60_v100_18x_bp2b_nomov_bar_u16_ls64_asm", "_ntt60_v100_idft6_nolsl_fold_bar2_u2_ls64_asm"),
   ("_ntt60_v100_18x_bp2b_nomov_bar_u16_ls64_asm", "_ntt60_v100_idft6_nolsl_fold_nobar_x0_u2_ls64_asm"),
  ):
   raw_in=[_corner_vec(q,64,2,sl*5) for sl in range(6)]
   for sl in range(6):
    for gi in range(8):
     sg=-1 if (gi & 5)==4 else 1
     for k in range(8):
      emu.write_s64(buf_a+sl*512+gi*64+8*k,sg*raw_in[sl][gi*8+k])
    run(ip1_s,[buf_a+sl*512,8,spec_a,tw_a])
   for sl in range(6):
    for gi in range(8):
     ref8=_py_r8_ct_ref(raw_in[sl][gi*8:(gi+1)*8],bp2_tw[gi],w8,q)
     for k in range(8):
      assert emu.read_s64(buf_a+sl*512+gi*64+8*k)%q==ref8[k]
   run(id6_s,[buf_a,3,512,s3_a,tw8_a,0,12])
   p1=[sum((_py_r8_ct_ref(raw_in[sl][gi*8:(gi+1)*8],bp2_tw[gi],w8,q) for gi in range(3)),[]) for sl in range(6)]
   for l in range(24):
    Xn=[0]*6
    for sl,kn in enumerate(in_perm):
     vs=p1[sl][l]
     Xn[kn]=(vs*wl[l])%q if (kn & 1) else vs
    ye=[(2*sum(Xn[k]*pow(w6i,(j*k)%6,q) for k in range(6)))%q for j in range(6)]
    for sl,jn in enumerate(out_perm):
     if jn==3:
      continue
     gv=emu.read_s64(buf_a+sl*512+8*l)
     assert abs(gv)<H*q and (((2*gv)%q==ye[jn]) if jn==0 else ((-gv)%q==ye[jn]))
  # Seam C: bp2b_sa_bar -> pw_mont_tr8 ((-A)*(-B) = +A*B on lane 6)
  _load_sp(spec_p)
  sc_A=[_corner_vec(q,8,2,gi) for gi in range(8)]
  sc_B=[_corner_vec(q,8,2,gi+17) for gi in range(8)]
  for gi in range(8):
   sg=-1 if (gi & 5)==4 else 1
   for k in range(8):
    emu.write_s64(buf_a+gi*64+8*k,sg*sc_A[gi][k])
    emu.write_s64(buf_a+16384+gi*64+8*k,sg*sc_B[gi][k])
  run("_ntt60_v102_18x_bp2b_sa_bar_u16_ls64_asm",[buf_a,8,spec_a,tw_a],sp_mod=16)
  run("_ntt60_v102_18x_bp2b_sa_bar_u16_ls64_asm",[buf_a+16384,8,spec_a,tw_a],sp_mod=32)
  _load_sp([q,mu,*_shoup_pair(w4i,q,False),*_shoup_pair((-w8ip)%q,q,False),*_shoup_pair((-w8im)%q,q,False)])
  run("_ntt60_v100_18x_pw_mont_ct_untw_tr8_u8_ls64_asm",[out_a,buf_a,buf_a+16384,4,spec_a,q_inv_pos,64],sp_mod=48)
  for r_loc in range(8):
   refA=_py_r8_ct_ref(sc_A[r_loc],bp2_tw[r_loc],w8,q)
   refB=_py_r8_ct_ref(sc_B[r_loc],bp2_tw[r_loc],w8,q)
   vr=[(refA[k]*refB[k]*r_inv_q)%q for k in range(8)]
   er=_py_r8_gs_ref(vr,[1]*7,w8i,q)
   for k in range(8):
    gv=emu.read_s64(out_a+k*64+r_loc*8)
    assert (S_OUT[k]*gv)%q==er[k] and abs(gv)<H*q
  # W42 corner vectors: R4 CT (all 12 symbols), R4 untw_bar3, R4x4 bot (all 5 symbols), R8 r4in (all 4 symbols) + W42 Seams B/C!
  _load_sp([q,mu,*_shoup_pair(w4,q,False)])
  r4_masks={"r4in":0xCCCC,"r8in":0x5050,"pos":0x0000,"neg1":0xFFFF,"s1_r8in":0x2828,"s1_r4in":0x6666}
  for is_bar,nm in ((False,"nobar"),(True,"bar")):
   for var,msk in r4_masks.items():
    sym=f"_ntt60_v103_18x_r4_ct_{nm}_{var}_u16_ls64_asm"
    ng=8 if not var.startswith("s1_") else 7
    nvs=(16,8,2,3) if var=="r4in" else((8,2) if var=="r8in" else (2,))
    b_in=8 if is_bar else 3
    lim_q=4.6 if is_bar else H
    for nv_c in nvs:
     st_b=nv_c*64;ge=nv_c*32;nl=nv_c*8
     w1s=[pow(g,(q-1)//64*((3*gi+5)%63+1),q) for gi in range(ng)]
     vp=[]
     for gi in range(ng):
      isn=bool((msk >> (gi & 15)) & 1)
      _pack_r4_tw_grp(emu,tw_a+gi*48,w1s[gi],w4,q,isn)
      cv=_corner_vec(q,ge,b_in,gi*5+nv_c)
      vp.append(cv)
      for j,v in enumerate(cv):emu.write_s64(buf_a+8*(gi*ge+j),-v if isn else v)
     run(sym,[buf_a,nv_c,st_b,tw_a,spec_a,ng],sp_mod=(nv_c%4)*16)
     for gi in range(ng):
      for l in range(nl):
       g4=[emu.read_s64(buf_a+8*(gi*ge+l+nl*k)) for k in range(4)]
       e4=_py_r4_ct_ref([vp[gi][l+nl*k] for k in range(4)],w1s[gi],w4,q)
       for k,(gv,ev) in enumerate(zip(g4,e4)):
        assert (S_R4[k]*gv)%q==ev and abs(gv)<lim_q*q
    kernels_checked += 1
  u4_in=_corner_vec(q,9*32,4,7)
  for j,v in enumerate(u4_in):emu.write_s64(buf_a+8*j,v)
  run("_ntt60_v103_18x_r4_ct_untw_bar3_u8_ls64_asm",[buf_a,9,9*64,tw_a,spec_a,1],sp_mod=32)
  for l in range(72):
   g4=[emu.read_s64(buf_a+8*(l+72*k)) for k in range(4)]
   e4=_py_r4_ct_ref([u4_in[l+72*k] for k in range(4)],1,w4,q)
   for k,(gv,ev) in enumerate(zip(g4,e4)):assert (S_R4[k]*gv)%q==ev and abs(gv)<4.6*q
  kernels_checked += 1
  for var,pos_o,b_in,lim_q in (("nn",False,3,H),("bn",False,8,8.5),("nb",False,5,4.6),("bn_pos",True,8,8.5),("nb_pos",True,5,4.6)):
   sym=f"_ntt60_v103_18x_r4x4_bot_{var}_u4_ls64_asm"
   nt=15
   t_in=[_corner_vec(q,16,b_in,1+(t&1)) for t in range(nt)]
   t_wA=[pow(g,(q-1)//64*((t*5+1)%63+1),q) for t in range(nt)]
   t_wB=[[pow(g,(q-1)//64*((t*7+k*3+2)%63+1),q) for k in range(4)] for t in range(nt)]
   for t in range(nt):
    isn=bool((t & 2)==2)
    _pack_r4x4_tile_tw(emu,tw_a+t*256,t_wA[t],t_wB[t],w4,q,isn)
    for k in range(16):emu.write_s64(buf_a+t*128+8*k,-t_in[t][k] if isn else t_in[t][k])
   run(sym,[buf_a,nt,spec_a,tw_a],sp_mod=(nt%4)*16)
   for t in range(nt):
    stA=[0]*16
    for l in range(4):
     r4=_py_r4_ct_ref([t_in[t][l+4*k] for k in range(4)],t_wA[t],w4,q)
     for k in range(4):stA[l+4*k]=r4[k]
    for g4i in range(4):
     e4=_py_r4_ct_ref(stA[4*g4i:4*g4i+4],t_wB[t][g4i],w4,q)
     for k in range(4):
      gv=emu.read_s64(buf_a+t*128+8*(4*g4i+k))
      sg=1 if pos_o else S_R4[k]
      assert (sg*gv)%q==e4[k] and abs(gv)<lim_q*q
   kernels_checked += 1
  # W42 R8 r4in_u16 corner checks (0xCCCC polarity mask)
  _load_sp(spec_p)
  for bar_r0,sym,is_exit in (
   (False,"_ntt60_v103_18x_r8_ct_nobar_r4in_u16_ls64_asm",False),
   (True,"_ntt60_v103_18x_r8_ct_bar_r4in_u16_ls64_asm",False),
   (False,"_ntt60_v103_18x_r8_ct_nobar_exit_r4in_u16_ls64_asm",True),
   (True,"_ntt60_v103_18x_r8_ct_bar_exit_r4in_u16_ls64_asm",True),
  ):
   m_pos=(1,0,0,0,1,0,0,0) if bar_r0 else (0,0,1,1,1,0,0,0)
   m_neg=(1-m_pos[0],1-m_pos[1],1-m_pos[2],1-m_pos[3],m_pos[4],m_pos[5],1-m_pos[6],1-m_pos[7])
   tw_r4g=[]
   for gi in range(8):
    isn=bool((gi & 2)==2);ms=m_neg if isn else m_pos;sw1=-1 if isn else 1
    bt=pow(g,(q-1)//64*((5*gi+7)%63+1),q);tr=[pow(bt,e,q) for e in tw_exp];tw_r4g.append((tr,isn))
    t8=[tr[0],tr[1],(w4*tr[1])%q,tr[2],(sw1*bt)%q,(sw1*w4*bt)%q,((-w8p)*bt)%q,((-w8m)*bt)%q]
    for k in range(8):
     wc,sh=_shoup_pair(t8[k],q,neg_sh=bool(ms[k]))
     emu.write_s64(tw_a+gi*128+16*k,wc);emu.write_s64(tw_a+gi*128+16*k+8,sh)
   vp=[_corner_vec(q,320,3,gi*5) for gi in range(8)]
   for gi in range(8):
    isn=tw_r4g[gi][1]
    for j,v in enumerate(vp[gi]):emu.write_s64(buf_a+8*(gi*320+j),-v if isn else v)
   run(sym,[buf_a,5,320,tw_a,spec_a,8],sp_mod=32)
   for gi in range(8):
    tr,_=tw_r4g[gi]
    for blk in range(40):
     g8=[emu.read_s64(buf_a+8*(gi*320+blk+40*l)) for l in range(8)]
     e8=_py_r8_ct_ref([vp[gi][blk+40*l] for l in range(8)],tr,w8,q)
     for l,(gv,ev) in enumerate(zip(g8,e8)):
      sg=1 if is_exit else S_OUT[l]
      assert (sg*gv)%q==ev and abs(gv)<H*q
   kernels_checked += 1
  # W42 Corner Seam C: r4x4_bot_nb -> pw_mont_ct_untw_tr8 (S_R4 (-A)*(-B) = +A*B cancellation!)
  _load_sp([q,mu,*_shoup_pair(w4,q,False)])
  s4A=[_corner_vec(q,16,2,t) for t in range(4)]
  s4B=[_corner_vec(q,16,2,t+13) for t in range(4)]
  s4wA=[pow(g,(q-1)//64*(t*3+5),q) for t in range(4)]
  s4wB=[[pow(g,(q-1)//64*(t*5+k*2+3),q) for k in range(4)] for t in range(4)]
  for t in range(4):
   isn=bool((t & 2)==2)
   _pack_r4x4_tile_tw(emu,tw_a+t*256,s4wA[t],s4wB[t],w4,q,isn)
   for k in range(16):
    emu.write_s64(buf_a+t*128+8*k,-s4A[t][k] if isn else s4A[t][k])
    emu.write_s64(buf_a+16384+t*128+8*k,-s4B[t][k] if isn else s4B[t][k])
  run("_ntt60_v103_18x_r4x4_bot_nb_u4_ls64_asm",[buf_a,4,spec_a,tw_a],sp_mod=16)
  run("_ntt60_v103_18x_r4x4_bot_nb_u4_ls64_asm",[buf_a+16384,4,spec_a,tw_a],sp_mod=32)
  _load_sp([q,mu,*_shoup_pair(w4i,q,False),*_shoup_pair((-w8ip)%q,q,False),*_shoup_pair((-w8im)%q,q,False)])
  run("_ntt60_v100_18x_pw_mont_ct_untw_tr8_u8_ls64_asm",[out_a,buf_a,buf_a+16384,4,spec_a,q_inv_pos,64],sp_mod=48)
  def _r4x4_ref(t_v,wA,wBs):
   st=[0]*16
   for l in range(4):
    r4=_py_r4_ct_ref([t_v[l+4*k] for k in range(4)],wA,w4,q)
    for k in range(4):st[l+4*k]=r4[k]
   out16=[]
   for g4i in range(4):out16.extend(_py_r4_ct_ref(st[4*g4i:4*g4i+4],wBs[g4i],w4,q))
   return out16
  fA=sum((_r4x4_ref(s4A[t],s4wA[t],s4wB[t]) for t in range(4)),[])
  fB=sum((_r4x4_ref(s4B[t],s4wA[t],s4wB[t]) for t in range(4)),[])
  for r_loc in range(8):
   vr=[(fA[8*r_loc+k]*fB[8*r_loc+k]*r_inv_q)%q for k in range(8)]
   er=_py_r8_gs_ref(vr,[1]*7,w8i,q)
   for k in range(8):
    gv=emu.read_s64(out_a+k*64+r_loc*8)
    assert (S_OUT[k]*gv)%q==er[k] and abs(gv)<H*q
 return {
  "algebraic_z64_proof": alg,
  "corner_kernels_verified": kernels_checked,
  "corner_primes_tested": [c_list[0], c_list[9]],
  "corner_seam_b_ok": True,
  "corner_seam_c_ok": True,
  "corner_w42_r4x4_pw_seam_ok": True,
  "all_corners_pass": True,
 }

def _verify_wsd6_dc_shift_toy(qs:List[int])->Dict:
 p=BLS_P;PI_10=1
 for q in qs:PI_10*=q
 assert math.gcd(PI_10,p)==1
 m_inv=[pow(PI_10//q,-1,q) for q in qs]
 inv8=[pow(8,-1,q) for q in qs]
 pi10_inv_p=pow(PI_10,-1,p)
 alphas=[_exact_round_div((1 << 256)*pow(q,-1,p),p)&MASK256 for q in qs]
 def crt_a(rv):
  a=0
  for s in range(10):
   u=rv[s]&MASK64
   c0,c1a,c2a,c3a=[(alphas[s]>>(64*k))&MASK64 for k in range(4)]
   a=(a+((u*c0)>> 64)+(u*c1a)+((u*c2a)<< 64)+((u*c3a)<< 128))&MASK192
  return a
 def sdist(x,y):
  d=(x-y)&MASK192
  return d-(1 << 192) if d>=(1 << 191) else d
 N1,N2,Pl=8,13,24;Wov=2*N2-1-Pl;q0=qs[0];rng=random.Random(2026094)
 pf=sorted({2,3}|{df for df in range(2,550) if(q0//HEADLINE_CRT_STEP)%df==0})
 g0=next(x for x in range(2,500) if all(pow(x,(q0-1)//f,q0)!=1 for f in pf))
 z12=pow(g0,(q0-1)//12,q0);r_ev=(q0-pow(z12,4,q0))%q0;z_od=(pow(z12,8,q0)*pow(z12,9,q0))%q0
 wN,wNi=pow(g0,(q0-1)//N1,q0),pow(g0,-(q0-1)//N1,q0)
 wP,wPi=pow(g0,(q0-1)//Pl,q0),pow(g0,-(q0-1)//Pl,q0)
 def dft1(arr,w):
  n=len(arr);wp=[pow(w,i,q0) for i in range(n)]
  return[sum(arr[j]*wp[(i*j)%n] for j in range(n))%q0 for i in range(n)]
 va=[[rng.randint(-p//2,p//2) for _ in range(12)] for _ in range(N1*N2)]
 vb=[[rng.randint(-p//2,p//2) for _ in range(12)] for _ in range(N1*N2)]
 def run3(dc_d):
  def fwd(arr,is_B):
   F=[[[0]*Pl for _ in range(N1)] for _ in range(12)]
   for n1 in range(N1):
    for n2 in range(N2):
     src=arr[n1*N2+n2];nn1=(-n1)%N1 if is_B else n1;nn2=(N2-1-n2) if is_B else n2;pi=-1 if is_B else 1
     for k6 in range(6):
      rv=pow(r_ev,k6,q0);rd=(z_od*rv)%q0
      F[2*k6][nn1][nn2]=(2*sum(src[j]*pow(rv,pi*j,q0) for j in range(6)))%q0
      F[2*k6+1][nn1][nn2]=(2*sum(src[6+j]*pow(rd,pi*j,q0) for j in range(6)))%q0
   for r in range(12):
    for n1 in range(N1):F[r][n1]=dft1(F[r][n1],wP)
    for p2 in range(Pl):
     col=dft1([F[r][n1][p2] for n1 in range(N1)],wN)
     for n1 in range(N1):F[r][n1][p2]=col[n1]
   return F
  FA,FB=fwd(va,False),fwd(vb,True)
  Fc=[[[(FA[r][n1][p2]*FB[r][n1][p2]*((1 if(r//2)%2==0 else q0-1) if r%2==0 else 1))%q0 for p2 in range(Pl)] for n1 in range(N1)] for r in range(12)]
  Fc[0][0][0]=(Fc[0][0][0]+dc_d)%q0
  G=[[[0]*Pl for _ in range(N1)] for _ in range(12)]
  for r in range(12):
   for n1 in range(N1):G[r][n1]=dft1(Fc[r][n1],wPi)
   for p2 in range(Pl):
    col=dft1([G[r][n1][p2] for n1 in range(N1)],wNi)
    for n1 in range(N1):G[r][n1][p2]=col[n1]
  out={}
  for n1 in range(N1):
   for j2 in range(Wov+1,N2-Wov):
    m1,m2=(N2-1-j2)%Pl,(2*N2-1-j2)%Pl
    fv=[(2*(G[r][n1][m1]+G[r][n1][m2]))%q0 for r in range(12)]
    for s in range(12):
     v=0
     for k6 in range(6):
      rv=pow(r_ev,k6,q0);rd=(z_od*rv)%q0
      v=(v+fv[2*k6]*pow(rv,-s,q0)+fv[2*k6+1]*pow(rd,-s,q0))%q0
     out[(s,n1,j2)]=(2*v)%q0
  return out
 b0,s0=run3(0),run3(123456789);invK=pow(96*N1*Pl,-1,q0);mism=0
 for n1 in range(N1):
  for j2 in range(Wov+1,N2-Wov):
   for s in range(12):
    cp=cm=0
    for o1 in range(N1):
     for o2 in range(N2):
      A,B=va[o1*N2+o2],vb[((o1-n1)%N1)*N2+((o2+j2)%N2)]
      for j in range(6):
       cp+=A[j]*B[(j-s+3)%6];ix=(j-s)%12
       cm+=A[6+j]*(B[6+ix] if ix<6 else -B[6+ix-6])
    if(b0[(s,n1,j2)]*invK)%q0!=(cp+cm)%q0:mism+=1
 diffs={(s0[k]-b0[k])%q0 for k in b0}
 assert mism==0 and diffs=={(8*123456789)%q0}
 c0=rng.randrange(p);tau_e=(((c0*pi10_inv_p)%p)<< 192)//p
 lsq=0.5*math.log2(HEADLINE_D)+math.log2(p)-math.log2(12.0)
 def gbig():return int(round(rng.gauss(0.0,1.0)*(2.0**(lsq-int(lsq)))*(2.0**40)))<<(int(lsq)-40)
 md=mt=0
 for ti in range(200):
  rt=0 if ti<20 else(p-1 if ti<40 else rng.randrange(p))
  c1,c2=rt+p*gbig(),rt+p*gbig()
  def rc(ci,cv):return[((ci*m_inv[s])%q+8*((cv*m_inv[s]*inv8[s])%q))%q+rng.randint(4,32)*q for s,q in enumerate(qs)]
  a1,a2,a1p,a2p=crt_a(rc(c1,0)),crt_a(rc(c2,0)),crt_a(rc(c1,c0)),crt_a(rc(c2,c0))
  md=max(md,abs(sdist((a2p-a1p)&MASK192,(a2-a1)&MASK192)))
  mt=max(mt,abs(sdist((a1p-a1)&MASK192,tau_e)))
 assert md<=18 and mt<=18
 return{"toy_outputs":len(b0),"mismatches":mism,"unique_shifts":len(diffs),"max_d_ulp":md,"max_tau_ulp":mt,"gcd_pi10_p":1,"tv_ub_log2":-156,"dc_pad_q":0.5,"all_pass":True}

def _eval11_linear_forms()->List[Tuple[List[int],bool]]:
 Z=range(12)
 def L(a,b,s=1):return[x+s*y for x,y in zip(a,b)]
 a=[([1 if j==2*k else 0 for j in Z],[1 if j==2*k+1 else 0 for j in Z]) for k in range(6)]
 e1,o1,eu,ou=[[L(L(a[i][t],a[i+4][t]),a[i+2][t],sg) for t in(0,1)] for sg in(1,-1) for i in(0,1)]
 p1,pm1=[[L(e1[t],o1[t],sg) for t in(0,1)] for sg in(1,-1)]
 pu,pmu=[L(eu[0],ou[1],-1),L(eu[1],ou[0])],[L(eu[0],ou[1]),L(eu[1],ou[0],-1)]
 e2,o2=[[L(a[i][t],a[i+4][t],-4) for t in(0,1)] for i in(0,1)]
 e2a,o2a=[[[2*x for x in a[i][t]] for t in(0,1)] for i in(2,3)]
 e1p,e1m=[L(e2[0],e2a[1],-1),L(e2[1],e2a[0])],[L(e2[0],e2a[1]),L(e2[1],e2a[0],-1)]
 u0,u1,v0,v1=L(o2[0],o2a[1],-1),L(o2[1],o2a[0]),L(o2[0],o2a[1]),L(o2[1],o2a[0],-1)
 o1p,o1m=[L(u0,u1,-1),L(u0,u1)],[L(v0,v1),L(v1,v0,-1)]
 out=[(c,False) for x0,x1 in(p1,pm1,pu,pmu) for c in(x0,x1,L(x0,x1,-1))]
 for sg,ep,op,op_s in((-1,e1p,o1p,1),(1,e1p,o1p,-1),(-1,e1m,o1m,1),(-1,e1m,o1m,-1)):
  s0,s1=[[sg*x for x in L(ep[t],op[t],op_s)] for t in(0,1)]
  out+=[(s0,True),(s1,True),(L(s1,s0,-1),True)]
 return out

_EVAL11_FORMS=_eval11_linear_forms()

def eval11_1op_weight(v:List[int])->int:
 return sum(((2 if s==0 else(17 if s==-2 else 9)) if is13 else(7 if s==-1 else 1)) for c,is13 in _EVAL11_FORMS for s in(sum(ci*vi for ci,vi in zip(c,v))>>384,))

def eval11_witness_vecs(M0:int,p:int)->Tuple[List[int],List[int],List[int]]:
 return(
  [M0*k//10000 for k in(8,164,9868,9712,10000,10000,10000,10000,9628,9668,136,128)],
  [0,0,M0,M0//2,M0,7*M0//8,M0,M0,M0//8,M0//2,0,M0//3],
  [0,0,p-1,(p-1)//2,p-1,7*(p-1)//8,p-1,p-1,(p-1)//8,(p-1)//2,0,(p-1)//3],
 )

def verify_eval11_global_exact_farkas(M0:int,p:int)->Dict:
 B=1<<384;R=M0/B;forms=[]
 for c,is13 in _EVAL11_FORMS:
  slo,shi=(sum(x for x in c if x<0)*M0)>>384,(sum(x for x in c if x>0)*M0)>>384
  assert(slo>=-2 and shi<=1) if is13 else(slo>=-1 and shi<=0)
  forms.append((c,sorted([((2 if s==0 else(17 if s==-2 else 9)) if is13 else(7 if s==-1 else 1),s) for s in range(slo,shi+1)],reverse=True)))
 def _lp(rows):
  mr=len(rows);m=mr+12;T=[[float(x) for x in c]+[-1.0,float(b)] for c,b in rows]
  mi=min((i for i,(_,b) in enumerate(rows) if b<0.0),key=lambda i:rows[i][1],default=-1)
  if mi==-1:return None
  for j in range(12):r=[0.0]*13+[R];r[j]=1.0;T.append(r)
  Bi=list(range(13,13+m));Ni=list(range(13));obj=[0.0]*14;obj[12]=-1.0
  def piv(r,c):
   iv=1.0/T[r][c];Tr=T[r]
   for j in range(14):Tr[j]*=iv
   Tr[c]=iv
   for i in range(m):
    if i!=r and T[i][c]:
     f=T[i][c]
     for j in range(14):T[i][j]-=f*Tr[j]
     T[i][c]=-f*iv
   if obj[c]:
    f=obj[c]
    for j in range(13):obj[j]-=f*Tr[j]
    obj[c]=-f*iv;obj[13]+=f*Tr[13]
   Bi[r],Ni[c]=Ni[c],Bi[r]
  piv(mi,12)
  for _ in range(2000):
   ent=min((c for c in range(13) if obj[c]>1e-11),key=lambda c:Ni[c],default=-1)
   if ent==-1:break
   lv=min((i for i in range(m) if T[i][ent]>1e-11),key=lambda i:(round(T[i][13]/T[i][ent],11),Bi[i]),default=-1)
   if lv==-1:break
   piv(lv,ent)
  if -obj[13]<=1e-9:return None
  return[next((-obj[col] for col,nid in enumerate(Ni) if nid==13+i and -obj[col]>1e-12),0.0) for i in range(mr)]
 def _cert(ir,yf):
  if yf is None:return False
  for sc in(1,4,12,60,1000,1000000):
   y=[max(0,int(round(v*sc))) for v in yf]
   if not any(y):continue
   c=[sum(yi*ci[j] for yi,(ci,_) in zip(y,ir) if yi) for j in range(12)]
   if M0*sum(x for x in c if x<0)>sum(yi*bi for yi,(_,bi) in zip(y,ir) if yi):return True
  return False
 order=sorted(range(24),key=lambda i:forms[i][1][0][0]-forms[i][1][-1][0],reverse=True)
 rmax=[0]*25
 for k in range(23,-1,-1):rmax[k]=rmax[k+1]+forms[order[k]][1][0][0]
 target=174;pruned=0;uncert=0
 def dfs(k,cw,fr,ir):
  nonlocal pruned,uncert
  if cw+rmax[k]<=target:return
  if k==24:
   if _cert(ir,_lp(fr)):pruned+=1
   else:uncert+=1
   return
  c,opts=forms[order[k]]
  if len(opts)==1:dfs(k+1,cw+opts[0][0],fr,ir);return
  for w,s in opts:
   if cw+w+rmax[k+1]<=target:continue
   nf=fr+[([-x for x in c],-float(s)),(c,float(s+1)-1e-6)]
   ni=ir+[([-x for x in c],-s*B),(c,(s+1)*B-1)]
   if _cert(ni,_lp(nf)):pruned+=1;continue
   dfs(k+1,cw+w,nf,ni)
 dfs(0,0,[],[])
 assert uncert==0 and pruned>0,f"Eval11 exact Farkas proof failed: uncert={uncert}"
 v174,vm0,vp=eval11_witness_vecs(M0,p)
 assert eval11_1op_weight(v174)==target and eval11_1op_weight(vm0)==173 and eval11_1op_weight(vp)==166
 return{"exact_global_1op_max":target,"exact_global_2op_max":2*target,"exact_farkas_pruned":pruned,"uncertified":0}

def verify_w42_hybrid_18x_intervals(qs:List[int],step_ct_untw_lanes,step_dft6_3in_bar024,step_dft6_4in_bar0,audit_id6_odd:bool,audit_gs_y0:bool,audit_dc_pad:float)->Dict:
 assert len(qs)==len(V103_18X_HYBRID_SCHEDS)==10
 _RAD_BO_U=(8,)+(4,)*12+(8,)
 _RAD_BO_T=(8,)+(4,)*12+(8,)
 _RAD_BP_U=(8,)+(4,)*6+(8,)+(8,)+(4,)*6+(8,)+(4,)*6
 _RAD_BP_T=(4,)*9+(8,)+(4,)*6+(8,)+(4,)*6
 _RAD_IP=(4,)*6+(8,)+(4,)*6+(4,)*9
 def run_hyb(qv,H,iv,rads,sched,wp_cur,j0_map=None,iv_y0_init=None):
  assert len(rads)==len(sched)
  iv_y0=iv if iv_y0_init is None else iv_y0_init
  for si,(rad,ch) in enumerate(zip(rads,sched)):
   if ch=="U":
    assert rad==8
    pk,ys=step_ct_untw_lanes(qv,H,iv);iv=union_iv(*ys);iv_y0=ys[0]
   else:
    bar=(ch=="B")
    assert ch in("P","B"),f"Invalid hybrid stage {ch!r}"
    pk,iv2=step_ct_f26o_w36(qv,H,iv,bar) if rad==8 else step_r4_f26o(qv,H,iv,bar)
    if j0_map and si in j0_map and j0_map[si]==3:
     assert rad==4
     r_in=iv_y0 if((si==1 and sched[0]=="U") or(si==0 and iv_y0_init is not None)) else iv
     pj,oj=step_r4_untw_bar3(qv,H,r_in)
     pk=max(pk,pj);iv2=union_iv(iv2,oj)
    iv=iv2;iv_y0=iv2
   wp_cur=max(wp_cur,pk)
  return wp_cur,iv
 min_margin=1e9
 worst_pk=worst_f12_pk=worst_d6_od_pk=worst_pw_pk=worst_id6_pk=worst_fold_pk=0.0
 inv12_lo_min=1e9;inv12_hi_max=0.0;inv12_hi_margin_min=1e9
 assert not audit_gs_y0,"Bug B guard triggered!"
 id6_nb_cnt=0;b_tot=0
 for idx,(c,qv,sc) in enumerate(zip(V76_CRT10_18X_C_LIST,qs,V103_18X_HYBRID_SCHEDS)):
  assert sc["c"]==c and qv==c*HEADLINE_CRT_STEP+1
  id6_nb_cnt+=int(sc["id6_nb"]>=1)
  b_tot+=sum(sc[k].count("B") for k in("bo_u","bo_t","bp_u","bp_t","ip","io"))
  H=((1 << 63)-1)/qv;wp=0.0
  pk_f12,iv_u,iv_t=step_fwd12_iv(qv,H,(-4.0,4.0))
  wp=max(wp,pk_f12);worst_f12_pk=max(worst_f12_pk,pk_f12)
  jm=sc["j0_modes"]
  wp,iv_u=run_hyb(qv,H,iv_u,_RAD_BO_U,sc["bo_u"],wp,{1:jm["bo1_u"][0],2:jm["bo1_u"][1]})
  wp,iv_t=run_hyb(qv,H,iv_t,_RAD_BO_T,sc["bo_t"],wp)
  iv_bo=union_iv(iv_u,iv_t)
  pk_d4,ev4,od4=step_dft6_4in_bar0(qv,H,iv_bo)
  pk_d3,ev3,od3=step_dft6_3in_bar024(qv,H,iv_bo)
  wp=max(wp,pk_d3,pk_d4)
  wp,iv_pu=run_hyb(qv,H,union_iv(ev3,ev4),_RAD_BP_U,sc["bp_u"],wp,{1:jm["bp1_u"][0],2:jm["bp1_u"][1]})
  iv_pt=union_iv(od3,od4)
  worst_d6_od_pk=max(worst_d6_od_pk,mx_iv(iv_pt))
  wp,iv_pt=run_hyb(qv,H,iv_pt,_RAD_BP_T,sc["bp_t"],wp)
  ex_mx=max(mx_iv(iv_pu),mx_iv(iv_pt))
  pw_in=max((ex_mx*ex_mx)/(2.0*H)+0.5,audit_dc_pad)
  pk_pw,ys_pw=step_ct_untw_lanes(qv,H,(-pw_in,pw_in))
  worst_pw_pk=max(worst_pw_pk,pk_pw);wp=max(wp,pk_pw)
  wp,iv_ct=run_hyb(qv,H,union_iv(*ys_pw),_RAD_IP,sc["ip"],wp,{0:jm["ip2b"][0],1:jm["ip2b"][1]},iv_y0_init=ys_pw[0])
  pk_id6,pk_fold,iv_fold=step_idft6_fold_iv(qv,H,iv_ct,sc["id6_nb"],audit_id6_odd)
  worst_id6_pk=max(worst_id6_pk,pk_id6);worst_fold_pk=max(worst_fold_pk,pk_fold)
  wp=max(wp,pk_id6,pk_fold)
  wp,iv_o=run_hyb(qv,H,bar_pos(iv_fold,qv),_RAD_BO_U,sc["io"],wp,{1:jm["io2"][0],2:jm["io2"][1]})
  wp_i12,lo_p,hi_p=step_inv12_crt10_iv(qv,H,iv_o)
  wp=max(wp,wp_i12)
  assert wp<H and lo_p>=2.0 and hi_p<=2.0*H-2.0,f"W42 p{idx} failed: wp={wp:.3f} H={H:.3f} inv12=[{lo_p:.2f},{hi_p:.2f}]"
  worst_pk=max(worst_pk,wp);min_margin=min(min_margin,H-wp)
  inv12_lo_min=min(inv12_lo_min,lo_p);inv12_hi_max=max(inv12_hi_max,hi_p)
  inv12_hi_margin_min=min(inv12_hi_margin_min,2.0*H-hi_p)
 mm_floor4=math.floor(min_margin*10000.0)/10000.0
 assert mm_floor4>=0.40 and id6_nb_cnt==10 and b_tot==143,f"W42 hybrid interval check failed: mm={mm_floor4} id6={id6_nb_cnt} B={b_tot}"
 return{
"primes_checked":len(qs),"id6_nb_primes":id6_nb_cnt,"B_total":b_tot,
"barrett_model":"exact_arm64_smulh_floor_0_1q_signed_cmq10_4q_w42_hybrid_r4_r8_j0_bar3",
"worst_peak_q_ceil4":math.ceil(worst_pk*10000.0)/10000.0,
"min_margin_q_floor4":mm_floor4,
"fwd12_1mul_peak_q_ceil4":math.ceil(worst_f12_pk*10000.0)/10000.0,
"dft6_odd_hull_peak_q_ceil4":math.ceil(worst_d6_od_pk*10000.0)/10000.0,
"pw_mont_peak_q_ceil4":math.ceil(worst_pw_pk*10000.0)/10000.0,
"idft6_tw8_peak_q_ceil4":math.ceil(worst_id6_pk*10000.0)/10000.0,
"fold_mask_prebar_peak_q_ceil4":math.ceil(worst_fold_pk*10000.0)/10000.0,
"inv12_1mul_u64_lo_q_floor4":math.floor(inv12_lo_min*10000.0)/10000.0,
"inv12_1mul_u64_hi_q_ceil4":math.ceil(inv12_hi_max*10000.0)/10000.0,
"inv12_1mul_u64_hi_margin_q_floor4":math.floor(inv12_hi_margin_min*10000.0)/10000.0,
"all_pass":True,"v95_nolsl_fold_sub2_peak_q_ceil4":math.ceil(worst_fold_pk*10000.0)/10000.0,
"dc_pad_q":audit_dc_pad,"bug_a_idft6_odd_bar_verified":(not audit_id6_odd),
"bug_b_gs_b0_y0_bar_verified":(not audit_gs_y0),
}

def verify_w42_seam_d_2048pt(emu,run:Callable,q:int,g:int,mu:int,seam_spec:int)->bool:
 rng=random.Random(20269442)
 inv2=(q+1)//2;N2k=2048
 w2k=pow(g,(q-1)//N2k,q);w8_2k=pow(w2k,N2k//8,q);w4_2k=pow(w2k,N2k//4,q)
 w8p2=((w8_2k+pow(w8_2k,3,q))*inv2)%q;w8m2=((w8_2k-pow(w8_2k,3,q))*inv2)%q
 for i,sv in enumerate([q,mu,*_shoup_pair(w4_2k,q,False),*_shoup_pair((-w8p2)%q,q,False),*_shoup_pair((-w8m2)%q,q,False)]):
  emu.write_s64(seam_spec+8*i,sv)
 x_nat=[rng.randint(-q//2,q//2) for _ in range(N2k)]
 def _mr_out_k(idx:int)->int:
  k4=idx&3;k3=(idx>>2)&3;k2=(idx>>4)&3;k1=(idx>>6)&3;k0=(idx>>8)&7
  return k0+8*k1+32*k2+128*k3+512*k4
 d_buf=0x160000;d_tw=0x180000
 for i in range(N2k):emu.write_s64(d_buf+8*i,x_nat[i])
 run("_ntt60_v100_18x_r8_ct_untw_u4_ls64_asm",[d_buf,32,2048,d_tw,seam_spec,1],sp_mod=16)
 for k0 in range(8):
  _pack_r4_tw_grp(emu,d_tw+k0*48,pow(w2k,(N2k//32)*k0,q),w4_2k,q,bool((k0&5)==4))
 run("_ntt60_v103_18x_r4_ct_nobar_r8in_u16_ls64_asm",[d_buf,8,512,d_tw,seam_spec,8],sp_mod=32)
 for gi in range(32):
  k0,k1=gi>>2,gi&3
  _pack_r4_tw_grp(emu,d_tw+gi*48,pow(w2k,(N2k//128)*(k0+8*k1),q),w4_2k,q,bool((gi&2)==2))
 run("_ntt60_v103_18x_r4_ct_nobar_r4in_u16_ls64_asm",[d_buf,2,128,d_tw,seam_spec,32],sp_mod=48)
 for t in range(128):
  k0,k1,k2=t>>4,(t>>2)&3,t&3;idx512=k0+8*k1+32*k2
  _pack_r4x4_tile_tw(emu,d_tw+t*256,pow(w2k,4*idx512,q),[pow(w2k,idx512+128*k3,q) for k3 in range(4)],w4_2k,q,bool((t&2)==2))
 run("_ntt60_v103_18x_r4x4_bot_bn_pos_u4_ls64_asm",[d_buf,128,seam_spec,d_tw],sp_mod=16)
 for idx_o in range(0,N2k,37):
  k_nat=_mr_out_k(idx_o)
  exp_k=sum((x_nat[n]%q)*pow(w2k,(n*k_nat)%N2k,q) for n in range(N2k))%q
  assert emu.read_s64(d_buf+8*idx_o)%q==exp_k,f"W42 Seam D 2048-pt hybrid DFT mismatch at idx={idx_o} k={k_nat}"
 return True

def verify_w42_r4_ir_and_pro(emu,run:Callable,prof,q:int,mu:int,w4:int,spec_ct_p:List[int],buf_a:int,tw_a:int,spec_a:int)->Dict:
 for i,sv in enumerate([q,mu,*_shoup_pair(w4,q,False)]):emu.write_s64(spec_a+8*i,sv)
 w42_r4_ir={}
 for nm,lim128,lim32,lim8,lim2,plim,slist in(
  ("nobar",prof.ir_r4_ct_nobar_256e,prof.ir_r4_ct_nobar_nv32_256e,prof.ir_r4_ct_nobar_nv8_256e,prof.ir_r4_ct_nobar_nv2_64e,prof.pro_r4_ct_nobar,(
   ("r4in","_ntt60_v103_18x_r4_ct_nobar_r4in_u16_ls64_asm"),("r8in","_ntt60_v103_18x_r4_ct_nobar_r8in_u16_ls64_asm"),
   ("pos","_ntt60_v103_18x_r4_ct_nobar_pos_u16_ls64_asm"),("neg1","_ntt60_v103_18x_r4_ct_nobar_neg1_u16_ls64_asm"),
   ("s1_r8in","_ntt60_v103_18x_r4_ct_nobar_s1_r8in_u16_ls64_asm"),("s1_r4in","_ntt60_v103_18x_r4_ct_nobar_s1_r4in_u16_ls64_asm"),
  )),
  ("bar",prof.ir_r4_ct_bar_256e,prof.ir_r4_ct_bar_nv32_256e,prof.ir_r4_ct_bar_nv8_256e,prof.ir_r4_ct_bar_nv2_64e,prof.pro_r4_ct_bar,(
   ("r4in","_ntt60_v103_18x_r4_ct_bar_r4in_u16_ls64_asm"),("r8in","_ntt60_v103_18x_r4_ct_bar_r8in_u16_ls64_asm"),
   ("pos","_ntt60_v103_18x_r4_ct_bar_pos_u16_ls64_asm"),("neg1","_ntt60_v103_18x_r4_ct_bar_neg1_u16_ls64_asm"),
   ("s1_r8in","_ntt60_v103_18x_r4_ct_bar_s1_r8in_u16_ls64_asm"),("s1_r4in","_ntt60_v103_18x_r4_ct_bar_s1_r4in_u16_ls64_asm"),
  )),
 ):
  u1_ref=pc_ref=None
  for var,sym in slist:
   ng=7 if var.startswith("s1_") else(1 if var in("pos","neg1") else(4 if var=="r4in" else 8))
   if var=="r4in":
    c16_1=run(sym,[buf_a,16,1024,tw_a,spec_a,1]);c32_1=run(sym,[buf_a,32,2048,tw_a,spec_a,1]);u1_ref=c32_1-c16_1
    c16_2=run(sym,[buf_a,16,1024,tw_a,spec_a,2]);c32_2=run(sym,[buf_a,32,2048,tw_a,spec_a,2]);u2=c32_2-c16_2
    assert u2==2*u1_ref
    pc_ref=(c16_1-u1_ref)-((c16_2-u2)-(c16_1-u1_ref))
    assert(c16_1-u1_ref)<=plim,f"{sym} pro={c16_1-u1_ref}>{plim}"
    c16_g=run(sym,[buf_a,16,1024,tw_a,spec_a,ng]);c32_g=run(sym,[buf_a,32,2048,tw_a,spec_a,ng])
    u16_g=c32_g-c16_g;hdr_g=(c16_g-pc_ref)-u16_g
    r32=Fraction(c32_g-pc_ref,4*ng);r128=Fraction(8*u16_g+hdr_g,16*ng)
    assert r128<=lim128 and r32<=lim32,f"{sym}: r128={r128}>{lim128} r32={r32}>{lim32}"
    r8=Fraction(run(sym,[buf_a,8,512,tw_a,spec_a,8])-pc_ref,8)
    r2=Fraction(run(sym,[buf_a,2,128,tw_a,spec_a,8])-pc_ref,8)
    assert r8<=lim8 and r2<=lim2,f"{sym}: r8={r8}>{lim8} r2={r2}>{lim2}"
    w42_r4_ir[f"r4_{nm}_nv128_256e"]=round(float(r128),4);w42_r4_ir[f"r4_{nm}_nv32_256e"]=round(float(r32),4)
    w42_r4_ir[f"r4_{nm}_nv8_256e"]=round(float(r8),4);w42_r4_ir[f"r4_{nm}_nv2_64e"]=round(float(r2),4)
   else:
    c16_1=run(sym,[buf_a,16,1024,tw_a,spec_a,1])
    assert(c16_1-u1_ref)<=plim,f"{sym} pro={c16_1-u1_ref}>{plim}"
    c16_g=c16_1 if ng==1 else run(sym,[buf_a,16,1024,tw_a,spec_a,ng])
    u16_g=ng*u1_ref;hdr_g=(c16_g-pc_ref)-u16_g
    r32=Fraction(2*u16_g+hdr_g,4*ng);r128=Fraction(8*u16_g+hdr_g,16*ng)
    assert r128<=lim128 and r32<=lim32,f"{sym}: r128={r128}>{lim128} r32={r32}>{lim32}"
 _u8_1=run("_ntt60_v103_18x_r4_ct_untw_bar3_u8_ls64_asm",[buf_a,8,512,tw_a,spec_a,1])
 _u8_2=run("_ntt60_v103_18x_r4_ct_untw_bar3_u8_ls64_asm",[buf_a,16,1024,tw_a,spec_a,1])
 _r4ub=_u8_2-_u8_1;_p4ub=_u8_1-_r4ub
 assert _r4ub<=prof.ir_r4_ct_untw_bar3_256e and _p4ub<=prof.pro_r4_ct_untw_bar3
 w42_r4_ir["r4_untw_bar3_256e"]=_r4ub
 for var,sym,lim64 in(
  ("nn","_ntt60_v103_18x_r4x4_bot_nn_u4_ls64_asm",prof.ir_r4x4_bot_nn_64e),
  ("bn","_ntt60_v103_18x_r4x4_bot_bn_u4_ls64_asm",prof.ir_r4x4_bot_bn_64e),
  ("nb","_ntt60_v103_18x_r4x4_bot_nb_u4_ls64_asm",prof.ir_r4x4_bot_nb_64e),
  ("bn_pos","_ntt60_v103_18x_r4x4_bot_bn_pos_u4_ls64_asm",prof.ir_r4x4_bot_bn_pos_64e),
  ("nb_pos","_ntt60_v103_18x_r4x4_bot_nb_pos_u4_ls64_asm",prof.ir_r4x4_bot_nb_pos_64e),
 ):
  _q1=run(sym,[buf_a,8,spec_a,tw_a]);_q2=run(sym,[buf_a,16,spec_a,tw_a])
  _r64=Fraction(_q2-_q1,2);_pq=_q1-(_q2-_q1)
  assert _r64<=lim64 and _pq<=prof.pro_r4x4_bot,f"{sym}: r64={_r64}>{lim64} pro={_pq}>{prof.pro_r4x4_bot}"
  w42_r4_ir[f"r4x4_{var}_64e"]=int(_r64)
 for i,sv in enumerate(spec_ct_p):emu.write_s64(spec_a+8*i,sv)
 for sym,lim256,lim32,plim in(
  ("_ntt60_v103_18x_r8_ct_nobar_r4in_u16_ls64_asm",prof.ir_r8_ct_nobar_p_256e,prof.ir_r8_ct_nobar_m32_256e,prof.pro_r8_ct_nobar),
  ("_ntt60_v103_18x_r8_ct_bar_r4in_u16_ls64_asm",prof.ir_r8_ct_bar_256e,prof.ir_r8_ct_bar_m32_256e,prof.pro_r8_ct_bar),
  ("_ntt60_v103_18x_r8_ct_nobar_exit_r4in_u16_ls64_asm",prof.ir_r8_ct_nobar_exit_256e,None,prof.pro_r8_ct_nobar_exit),
  ("_ntt60_v103_18x_r8_ct_bar_exit_r4in_u16_ls64_asm",prof.ir_r8_ct_bar_exit_256e,None,prof.pro_r8_ct_bar_exit),
 ):
  c16_1=run(sym,[buf_a,16,1024,tw_a,spec_a,1]);c32_1=run(sym,[buf_a,32,2048,tw_a,spec_a,1]);u1=c32_1-c16_1
  c16_2=run(sym,[buf_a,16,1024,tw_a,spec_a,2]);hdr2=(c16_2-2*u1)-(c16_1-u1);pc=(c16_1-u1)-hdr2
  assert(c16_1-u1)<=plim
  c16_4=run(sym,[buf_a,16,1024,tw_a,spec_a,4])
  dss=Fraction(u1,4);hdr4=Fraction(c16_4-pc-16*dss,4)
  assert dss+hdr4/64<=lim256,f"{sym}: {dss+hdr4/64}>{lim256}"
  if lim32 is not None:
   assert dss+hdr4/8<=lim32,f"{sym} m32: {dss+hdr4/8}>{lim32}"
 return w42_r4_ir
