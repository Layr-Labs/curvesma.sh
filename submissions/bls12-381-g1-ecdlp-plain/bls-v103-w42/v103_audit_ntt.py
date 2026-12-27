"""18x Hybrid R4/R8 NTT/DFT live emulator, zero-F2 seams & smulh-floor prover for bls-v103-w42 (Author: odinfree)."""
from __future__ import annotations
from fractions import Fraction
import math
import random
from typing import Dict,List,Tuple
from arm64_emu import ScalarArm64Emu
from ledger import PRIMARY_PROF,V80_PROF
from ledger_prob import BLS_P,HEADLINE_CRT_STEP,HEADLINE_D,V76_18X_PRIME_SCHEDS,V76_CRT10_18X_C_LIST,V103_18X_HYBRID_SCHEDS
from v103_audit_fuse import(
FWD12_SIGNS,S_BP2B_SA,S_OUT,S_R4,_center_mod as center_mod,_exact_round_div as exact_round_div,
_find_g,_py_r8_ct_ref,_py_r8_gs_ref,_shoup_pair,
add_iv,bar_neg,bar_pos,mul2_iv,mx_iv,neg_iv,shoup_iv,
step_ct_f26o_w36 as step_ct_f26o,
step_fwd12_iv,step_idft6_fold_iv,step_inv12_crt10_iv,
sub_iv,union_iv,verify_v100_fused_corners,_verify_wsd6_dc_shift_toy,
verify_w42_hybrid_18x_intervals,verify_w42_r4_ir_and_pro,verify_w42_seam_d_2048pt,
)
MASK64=(1 << 64)-1
MASK192=(1 << 192)-1
MASK256=(1 << 256)-1
def _verify_ct_inv_3d_and_tab3_moment(q:int,g:int)->Dict:
 def br8(x:int,nd:int)->int:
  r=0
  for _ in range(nd):
   r=(r << 3)|(x&7)
   x >>= 3
  return r
 def ct_inv(Xb:List[int],M:int,wMi:int,a_in:int,chk_u:bool=False)->List[int]:
  nd=(M.bit_length()-1)//3
  w8i=pow(wMi,M//8,q)
  arr=list(Xb)
  for s in range(nd):
   m=1 <<(3*s)
   ast=pow(a_in,1 <<(3*(nd-1-s)),q)
   ws=pow(wMi,M//(8*m),q)
   if s==0 and chk_u:
    assert ast==1
   out=list(arr)
   step=8*m
   for blk in range(0,M,step):
    for j in range(m):
     base=(ast*pow(ws,j,q))%q
     r=[(arr[blk+j+k*m]*pow(base,k,q))%q for k in range(8)]
     for u in range(8):
      out[blk+j+u*m]=sum(r[k]*pow(w8i,(u*k)%8,q) for k in range(8))%q
   arr=out
  return arr
 rng=random.Random(7676)
 Ld=768
 Wd=pow(g,(q-1)//Ld,q)
 Wid=pow(Wd,-1,q)
 W3i=pow(Wid,256,q)
 W256i=pow(Wid,3,q)
 W4i=pow(W256i,64,q)
 a=[rng.randrange(q) for _ in range(Ld)]
 b=[rng.randrange(q) for _ in range(Ld)]
 def dft768(x:List[int])->List[int]:
  W3=pow(Wd,256,q)
  W256=pow(Wd,3,q)
  T=[[sum(x[(256*n3+513*n256)%Ld]*pow(W3,(n3*k3)%3,q) for n3 in range(3))%q for n256 in range(256)] for k3 in range(3)]
  Y=[0]*Ld
  for k3 in range(3):
   R=[[sum(T[k3][16*r+c]*pow(W256,(16*r*kr)%256,q) for r in range(16))%q for c in range(16)] for kr in range(16)]
   for kr in range(16):
    for kc in range(16):
     k256=kr+16*kc
     Y[(256*k3+513*k256)%Ld]=sum(R[kr][c]*pow(W256,(c*k256)%256,q) for c in range(16))%q
  return Y
 YA,YB=dft768(a),dft768(b)
 C=[(YA[k]*YB[k])%q for k in range(Ld)]
 Ca=[[[[C[(256*k3+513*(k4+4*ko1+32*ko2))%Ld] for ko2 in range(8)] for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
 T2=[[[ct_inv(Ca[k3][k4][ko1],8,pow(W256i,32,q),1,True) for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
 T1=[[[[0]*8 for _ in range(8)] for _ in range(4)] for _ in range(3)]
 for o2 in range(8):
  ai=pow(W256i,4*o2,q)
  for k3 in range(3):
   for k4 in range(4):
    res=ct_inv([T2[k3][k4][ko1][o2] for ko1 in range(8)],8,pow(W256i,32,q),ai)
    for o1 in range(8):
     T1[k3][k4][o1][o2]=res[o1]
 Vd=[0]*Ld
 inv2Ld=pow(2*Ld,-1,q)
 for o1 in range(8):
  for o2 in range(8):
   twb=pow(W256i,o2+8*o1,q)
   M12=[[(T1[k3][k4][o1][o2]*pow(twb,k4,q))%q for k4 in range(4)] for k3 in range(3)]
   A4=[[sum(M12[k3][k4]*pow(W4i,(c4*k4)%4,q) for k4 in range(4))%q for c4 in range(4)] for k3 in range(3)]
   for c3 in range(3):
    for c4 in range(4):
     Vd[(256*c3+513*(o2+8*o1+64*c4))%Ld]=(2*sum(A4[k3][c4]*pow(W3i,(c3*k3)%3,q) for k3 in range(3))*inv2Ld)%q
 for idx in range(0,Ld,37):
  assert Vd[idx]==sum(a[j]*b[(idx-j)%Ld] for j in range(Ld))%q
 L3=3072
 W3k=pow(g,(q-1)//L3,q)
 W3ki=pow(W3k,-1,q)
 W1024i=pow(W3ki,3,q)
 a3=[rng.randrange(q) for _ in range(L3)]
 b3=[rng.randrange(q) for _ in range(L3)]
 def dft3072(x:List[int])->List[int]:
  W3f=pow(W3k,1024,q)
  W1024=pow(W3k,3,q)
  W64=pow(W1024,16,q)
  T=[[sum(x[(1024*n3+2049*n1024)%L3]*pow(W3f,(n3*k3)%3,q) for n3 in range(3))%q for n1024 in range(1024)] for k3 in range(3)]
  Y=[0]*L3
  for k3 in range(3):
   R=[[sum(T[k3][16*r+c]*pow(W64,(r*kr)%64,q) for r in range(64))%q for c in range(16)] for kr in range(64)]
   for kr in range(64):
    for kc in range(16):
     k1024=kr+64*kc
     Y[(1024*k3+2049*k1024)%L3]=sum(R[kr][c]*pow(W1024,(c*k1024)%1024,q) for c in range(16))%q
  return Y
 Y3A,Y3B=dft3072(a3),dft3072(b3)
 C3=[(Y3A[k]*Y3B[k])%q for k in range(L3)]
 W512i=pow(W1024i,2,q)
 W8i=pow(W512i,64,q)
 Z6=[[[[[0]*8 for _ in range(8)] for _ in range(8)] for _ in range(2)] for _ in range(3)]
 for k3 in range(3):
  for k2 in range(2):
   U2b=[[[0]*8 for _ in range(8)] for _ in range(8)]
   for p1 in range(8):
    for p2a in range(8):
     vec=[C3[(1024*k3+2049*(k2+2*(p1+8*p2a+64*p2b)))%L3] for p2b in range(8)]
     for n1 in range(8):
      U2b[n1][p2a][p1]=sum(vec[p2b]*pow(W8i,(n1*p2b)%8,q) for p2b in range(8))%q
   for n1 in range(8):
    for p1 in range(8):
     res2a=ct_inv([U2b[n1][p2a][p1] for p2a in range(8)],8,W8i,pow(W512i,8*n1,q))
     for n2a in range(8):
      U2b[n1][n2a][p1]=res2a[n2a]
    for n2a in range(8):
     res1=ct_inv([U2b[n1][n2a][p1] for p1 in range(8)],8,W8i,pow(W512i,n1+8*n2a,q))
     for n2b in range(8):
      Z6[k3][k2][n2b][n2a][n1]=res1[n2b]
 V3=[0]*L3
 inv2L3=pow(2*L3,-1,q)
 W3p=pow(W3i,-1,q)
 D3_v81=(W3i-W3p)%q
 for n2b in range(8):
  for n2a in range(8):
   for n1 in range(8):
    n512=n1+8*n2a+64*n2b
    w_n=pow(W1024i,n512,q)
    xe0,xe1,xe2=Z6[0][0][n2b][n2a][n1],Z6[1][0][n2b][n2a][n1],Z6[2][0][n2b][n2a][n1]
    se,de=(xe1+xe2)%q,(xe1-xe2)%q
    dwe=(de*D3_v81)%q
    e0,t0e=(2*(xe0+se))%q,(2*xe0-se)%q
    ev=[e0,(t0e+dwe)%q,(t0e-dwe)%q]
    xo0,xo1,xo2=Z6[0][1][n2b][n2a][n1],Z6[1][1][n2b][n2a][n1],Z6[2][1][n2b][n2a][n1]
    x0w,sow,dwo=(xo0*w_n)%q,((xo1+xo2)*w_n)%q,((xo1-xo2)*((D3_v81*w_n)%q))%q
    o0,t0o=(2*(x0w+sow))%q,(2*x0w-sow)%q
    od=[o0,(t0o+dwo)%q,(t0o-dwo)%q]
    for c3 in range(3):
     V3[(1024*c3+2049*n512)%L3]=((ev[c3]+od[c3])*inv2L3)%q
     V3[(1024*c3+2049*(n512+512))%L3]=((ev[c3]-od[c3])*inv2L3)%q
 for idx in range(0,L3,193):
  assert V3[idx]==sum(a3[j]*b3[(idx-j)%L3] for j in range(L3))%q
 for t_i in range(8):
  qv={(x,y,z):(0.5 if t_i==0 else rng.random()) for x in range(3) for y in range(3) for z in range(3)}
  mu=sum(qv.values())
  ks=list(qv.keys())
  lhs=0.0
  q75={k:v**0.75 for k,v in qv.items()}
  for r1 in ks:
   a0,a1,a2=r1;qa=q75[r1]
   for r2 in ks:
    if r2==r1:continue
    b0,b1,b2=r2;qab=qa*q75[r2]
    for r3 in ks:
     if r3==r1 or r3==r2:continue
     c0,c1,c2=r3
     d0=c0 if a0==b0 else(b0 if a0==c0 else(a0 if b0==c0 else -1))
     if d0<0:continue
     d1=c1 if a1==b1 else(b1 if a1==c1 else(a1 if b1==c1 else -1))
     if d1<0:continue
     d2=c2 if a2==b2 else(b2 if a2==c2 else(a2 if b2==c2 else -1))
     if d2<0:continue
     r4=(d0,d1,d2)
     if r4!=r1 and r4!=r2 and r4!=r3:
      lhs+=qab*q75[r3]*q75[r4]
  assert lhs<=(3**3-3)*mu*mu+1e-9
 _q512=272*HEADLINE_CRT_STEP+1;_g512=next(gg for gg in range(2,200) if all(pow(gg,(_q512-1)//pf,_q512)!=1 for pf in(2,3,17)))
 _w512=pow(_g512,(_q512-1)//512,_q512);_wi512=pow(_w512,-1,_q512);_w8f=pow(_w512,64,_q512);_w8i=pow(_wi512,64,_q512)
 _wf=[[pow(_w8f,r*cc,_q512) for cc in range(8)] for r in range(8)]
 _wi=[[pow(_w8i,r*cc,_q512) for cc in range(8)] for r in range(8)]
 _br=[br8(i,3) for i in range(512)]
 _u5=[rng.randrange(_q512) for _ in range(512)];_t5=[rng.randrange(_q512) for _ in range(512)]
 _U5=[_u5[_br[i]] for i in range(512)];_T5=[_t5[_br[i]] for i in range(512)]
 for _k in range(3):
  _st=1 <<(3*_k);_m=_st*8;_wm=pow(_w512,512//_m,_q512)
  _tws=[[pow(_wm,_j*r,_q512) for r in range(8)] for _j in range(_st)]
  for _arr in(_U5,_T5):
   for _i in range(0,512,_m):
    for _j in range(_st):
     _tw=_tws[_j];_v=[(_arr[_i+_j+r*_st]*_tw[r])%_q512 for r in range(8)]
     for r in range(8):
      _row=_wf[r];_arr[_i+_j+r*_st]=sum(_v[cc]*_row[cc] for cc in range(8))%_q512
 _P5=[(_U5[i]*_T5[i])%_q512 for i in range(512)]
 for _k in range(3):
  _st=1 <<(3*_k);_m=_st*8;_wm=pow(_wi512,512//_m,_q512)
  _tws=[[pow(_wm,_j*r,_q512) for r in range(8)] for _j in range(_st)]
  for _i in range(0,512,_m):
   for _j in range(_st):
    _tw=_tws[_j];_ix=[_br[_i+_j+r*_st] for r in range(8)];_v=[(_P5[_ix[r]]*_tw[r])%_q512 for r in range(8)]
    for r in range(8):
     _row=_wi[r];_P5[_ix[r]]=sum(_v[cc]*_row[cc] for cc in range(8))%_q512
 _inv512=pow(512,-1,_q512)
 for _idx in range(0,512,32):
  _ref=sum(_u5[j]*_t5[(_idx-j)%512] for j in range(512))%_q512
  assert(_P5[_br[_idx]]*_inv512)%_q512==_ref,"ALL-CT ip2b 512-pt cyclic conv mismatch!"
 return{"ct_inv_768_bitexact":True,"allct_3072_bitexact":True,"allct_ip2b_512pt_conv_ok":True,"tab3_boxnorm_4th_moment_ok":True}
_AUDIT_IDFT6_ODD_UNREDUCED=False
_AUDIT_GS_Y0_NOBAR_B0=False
_AUDIT_DC_PAD_Q=0.5
def _r8_bf(H,r0,r1,r2,r3,r4,r5,r6,r7,mb2,mv1,mtp,mtm):
 a0,nb0=add_iv(r0,r4),sub_iv(r4,r0);a2,nb2=add_iv(r2,r6),sub_iv(r6,r2)
 nb2w=shoup_iv(nb2,H,mb2);u0,u1=add_iv(a0,a2),sub_iv(a0,a2)
 a1,nb1=add_iv(r1,r5),sub_iv(r5,r1);a3,nb3=add_iv(r3,r7),sub_iv(r7,r3)
 v0,v1=add_iv(a1,a3),sub_iv(a1,a3);v1w=shoup_iv(v1,H,mv1)
 y0,y4=add_iv(u0,v0),sub_iv(u0,v0);y2,y6=add_iv(u1,v1w),sub_iv(u1,v1w)
 ne0,e1=add_iv(nb0,nb2w),sub_iv(nb2w,nb0);ndp,ndm=add_iv(nb1,nb3),sub_iv(nb1,nb3)
 tp,tm=shoup_iv(ndp,H,mtp),shoup_iv(ndm,H,mtm);d2,nd3=add_iv(tp,tm),sub_iv(tm,tp)
 y1,y5=sub_iv(d2,ne0),neg_iv(add_iv(ne0,d2));y7,y3=add_iv(e1,nd3),sub_iv(e1,nd3)
 return mx_iv(r0,a0,nb0,a2,nb2,nb2w,u0,u1,a1,nb1,a3,nb3,v0,v1,v1w,y0,y4,y2,y6,ne0,e1,ndp,ndm,tp,tm,d2,nd3,y1,y5,y3,y7),(y0,y1,y2,y3,y4,y5,y6,y7)
def step_ct(qv,H,in_iv,bar_r0:bool,pol:int):
 r0=bar_pos(in_iv,qv) if bar_r0 else in_iv
 sp,sn=shoup_iv(in_iv,H,False),shoup_iv(in_iv,H,True)
 if pol==1:pk,ys=_r8_bf(H,r0,sp,sp,sp,sn,sn,sn,sn,False,False,False,False)
 else:pk,ys=_r8_bf(H,r0,sn,sn,sn,sp,sp,sp,sp,True,True,True,True)
 return max(mx_iv(in_iv),pk),union_iv(*ys)
def step_ct_untw_lanes(qv,H,r):
 pk,ys=_r8_bf(H,r,r,r,r,r,r,r,r,False,False,False,False)
 return max(mx_iv(r),pk),ys
def step_ct_untw_bar(qv,H,r,mode:int):
 a0,nb0=add_iv(r,r),sub_iv(r,r)
 pk=mx_iv(r,a0,nb0)
 a0=a2=a1=a3=bar_pos(a0,qv)
 nb0_b=bar_pos(nb0,qv)
 nb1_b=nb3_b=nb0_b if mode==7 else nb0
 nb2w=shoup_iv(nb0,H,False)
 u0,u1=add_iv(a0,a2),sub_iv(a0,a2)
 v0,v1=add_iv(a1,a3),sub_iv(a1,a3)
 v1w=shoup_iv(v1,H,False)
 y0,y4=add_iv(u0,v0),sub_iv(u0,v0);y2,y6=add_iv(u1,v1w),sub_iv(u1,v1w)
 ne0,e1=add_iv(nb0_b,nb2w),sub_iv(nb2w,nb0_b)
 ndp,ndm=add_iv(nb1_b,nb3_b),sub_iv(nb1_b,nb3_b)
 tp,tm=shoup_iv(ndp,H,False),shoup_iv(ndm,H,False)
 d2,nd3=add_iv(tp,tm),sub_iv(tm,tp)
 y1,y5=sub_iv(d2,ne0),neg_iv(add_iv(ne0,d2));y7,y3=add_iv(e1,nd3),sub_iv(e1,nd3)
 pk=max(pk,mx_iv(a0,nb0_b,nb1_b,nb2w,u0,u1,v0,v1,v1w,y0,y4,y2,y6,ne0,e1,ndp,ndm,tp,tm,d2,nd3,y1,y5,y3,y7))
 return pk,union_iv(y0,y1,y2,y3,y4,y5,y6,y7)
def step_dft6_3in_bar024(qv,H,a_iv):
 s02,d02=add_iv(a_iv,a_iv),sub_iv(a_iv,a_iv)
 t2=shoup_iv(a_iv,H,False);e2,e1=sub_iv(d02,t2),add_iv(a_iv,t2)
 y0_raw=add_iv(s02,a_iv);y0=bar_pos(y0_raw,qv);y1=sub_iv(y0,mul2_iv(a_iv))
 neg_a1=neg_iv(a_iv);t1=shoup_iv(a_iv,H,False);o1=sub_iv(neg_a1,t1)
 u4,u5=add_iv(e1,o1),sub_iv(e1,o1);y4,y5=bar_pos(u4,qv),u5
 u2,u3=add_iv(e2,t1),sub_iv(e2,t1);y2,y3=bar_pos(u2,qv),u3
 tw_c2=shoup_iv(d02,H,False);e1_c2=sub_iv(tw_c2,a_iv)
 e2_tmp=add_iv(a_iv,tw_c2);e2_c2=neg_iv(e2_tmp)
 u2_c2=add_iv(e1_c2,a_iv);y2_c2=bar_pos(u2_c2,qv);y3_c2=sub_iv(y2_c2,mul2_iv(a_iv))
 u4_c2=add_iv(e2_c2,a_iv);y4_c2=bar_pos(u4_c2,qv);y5_c2=sub_iv(y4_c2,mul2_iv(a_iv))
 pk=mx_iv(a_iv,mul2_iv(a_iv),s02,d02,t2,e2,e1,y0_raw,y0,y1,neg_a1,t1,mul2_iv(t1),o1,mul2_iv(o1),u4,u5,y4,y5,u2,u3,y2,y3,tw_c2,e1_c2,e2_tmp,e2_c2,u2_c2,y2_c2,y3_c2,u4_c2,y4_c2,y5_c2)
 return pk,union_iv(y0,y2,y4,y2_c2,y4_c2),union_iv(y1,y3,y5,y3_c2,y5_c2)
def step_dft6_4in_bar0(qv,H,a_iv):
 s02,d02=add_iv(a_iv,a_iv),sub_iv(a_iv,a_iv)
 t2=shoup_iv(a_iv,H,False);e2,e1=sub_iv(d02,t2),add_iv(a_iv,t2)
 s13,d31=add_iv(a_iv,a_iv),sub_iv(a_iv,a_iv)
 t1=shoup_iv(a_iv,H,False);o1=sub_iv(d31,t1)
 u4,u5=add_iv(e1,o1),sub_iv(e1,o1)
 y4,y5=shoup_iv(u4,H,False),shoup_iv(u5,H,False)
 o2=add_iv(a_iv,t1);u2,u3=add_iv(e2,o2),sub_iv(e2,o2)
 y2,y3=shoup_iv(u2,H,False),shoup_iv(u3,H,False)
 u0,y1=add_iv(s02,s13),sub_iv(s02,s13);y0=bar_pos(u0,qv)
 pk=mx_iv(a_iv,mul2_iv(a_iv),s02,d02,t2,e2,e1,s13,d31,t1,o1,u4,u5,y4,y5,o2,u2,u3,y2,y3,u0,y1,y0)
 return pk,union_iv(y0,y2,y4),union_iv(y1,y3,y5)
def _verify_26stage_18x_intervals(qs:List[int])->Dict:
 assert len(qs)==len(V76_18X_PRIME_SCHEDS)==10
 def run_tags(qv,H,iv,tags,wp_cur,j0_map=None,iv_y0_init=None):
  iv_y0=iv if iv_y0_init is None else iv_y0_init
  for si,tag in enumerate(tags):
   if tag=="ct_untw":
    pk,ys=step_ct_untw_lanes(qv,H,iv);iv=union_iv(*ys);iv_y0=ys[0]
   else:
    bar=tag in("ct_bar","bp2b","bo2_bar","r8_ct_bar","r8_m32_b")
    if tag in("bp2b","bp2b_nobar","bp2b_nobar_m"):
     pol=-1 if tag=="bp2b_nobar_m" else 1
     pk,iv2=step_ct(qv,H,iv,bar,pol)
    else:
     assert tag in("ct_bar","ct_nb_p","r8_ct_bar","r8_ct_nobar","r8_m32_b","r8_m32_p"),f"Non-F26O r8 tag {tag!r}"
     pk,iv2=step_ct_f26o(qv,H,iv,bar)
    if j0_map and si in j0_map and j0_map[si] in(5,7):
     r_in=iv_y0 if((si==1 and tags[0]=="ct_untw") or(si==0 and iv_y0_init is not None)) else iv
     pj,oj=step_ct_untw_bar(qv,H,r_in,j0_map[si])
     pk=max(pk,pj);iv2=union_iv(iv2,oj)
    iv=iv2;iv_y0=iv2
   wp_cur=max(wp_cur,pk)
  return wp_cur,iv
 min_margin=1e9
 worst_pk=worst_f12_pk=worst_d6_od_pk=worst_pw_pk=worst_id6_pk=worst_fold_pk=0.0
 inv12_lo_min=1e9;inv12_hi_max=0.0;inv12_hi_margin_min=1e9
 assert not _AUDIT_GS_Y0_NOBAR_B0,"Bug B guard triggered!"
 for idx,(c,qv,sc) in enumerate(zip(V76_CRT10_18X_C_LIST,qs,V76_18X_PRIME_SCHEDS)):
  assert sc["c"]==c and qv==c*HEADLINE_CRT_STEP+1 and sc["ip1_ct_bot"]=="bp2b"
  H=((1 << 63)-1)/qv;wp=0.0
  pk_f12,iv_u,iv_t=step_fwd12_iv(qv,H,(-4.0,4.0))
  wp=max(wp,pk_f12);worst_f12_pk=max(worst_f12_pk,pk_f12)
  jm=sc["j0_modes"]
  wp,iv_u=run_tags(qv,H,iv_u,sc["bo1_u"]+(sc["bo1_u_bot"],)+sc["bo2_u"]+(sc["bo2_u_bot"],),wp,{1:jm["bo1_u"][0],2:jm["bo1_u"][1]})
  wp,iv_t=run_tags(qv,H,iv_t,sc["bo1_t"]+(sc["bo1_t_bot"],)+sc["bo2_t"]+(sc["bo2_t_bot"],),wp)
  iv_bo=union_iv(iv_u,iv_t)
  pk_d4,ev4,od4=step_dft6_4in_bar0(qv,H,iv_bo)
  pk_d3,ev3,od3=step_dft6_3in_bar024(qv,H,iv_bo)
  wp=max(wp,pk_d3,pk_d4)
  wp,iv_pu=run_tags(qv,H,union_iv(ev3,ev4),sc["bp1_u"]+(sc["bp1_u_bot"],)+sc["bp2a_u"]+(sc["bp2a_u_bot"],)+sc["bp2b_u"]+(sc["bp2b_u_bot"],),wp,{1:jm["bp1_u"][0],2:jm["bp1_u"][1]})
  iv_pt=union_iv(od3,od4)
  worst_d6_od_pk=max(worst_d6_od_pk,mx_iv(iv_pt))
  wp,iv_pt=run_tags(qv,H,iv_pt,sc["bp1_t"]+(sc["bp1_t_bot"],)+sc["bp2a_t"]+(sc["bp2a_t_bot"],)+sc["bp2b_t"]+(sc["bp2b_t_bot"],),wp)
  ex_mx=max(mx_iv(iv_pu),mx_iv(iv_pt))
  pw_in=max((ex_mx*ex_mx)/(2.0*H)+0.5,_AUDIT_DC_PAD_Q)
  pk_pw,ys_pw=step_ct_untw_lanes(qv,H,(-pw_in,pw_in))
  worst_pw_pk=max(worst_pw_pk,pk_pw);wp=max(wp,pk_pw)
  wp,iv_ct=run_tags(qv,H,union_iv(*ys_pw),sc["ip2b"]+(sc["ip2b_bot"],)+sc["ip2a_ct"]+(sc["ip2a_ct_bot"],)+sc["ip1_ct"]+(sc["ip1_ct_bot"],),wp,{0:jm["ip2b"][0],1:jm["ip2b"][1]},iv_y0_init=ys_pw[0])
  pk_id6,pk_fold,iv_fold=step_idft6_fold_iv(qv,H,iv_ct,sc["id6_nb"],_AUDIT_IDFT6_ODD_UNREDUCED)
  worst_id6_pk=max(worst_id6_pk,pk_id6);worst_fold_pk=max(worst_fold_pk,pk_fold)
  wp=max(wp,pk_id6,pk_fold)
  wp,iv_o=run_tags(qv,H,bar_pos(iv_fold,qv),sc["io2"]+(sc["io2_bot"],)+sc["io1"]+(sc["io1_bot"],),wp,{1:jm["io2"][0],2:jm["io2"][1]})
  wp_i12,lo_p,hi_p=step_inv12_crt10_iv(qv,H,iv_o)
  wp=max(wp,wp_i12)
  assert wp<H and lo_p>=2.0 and hi_p<=2.0*H-2.0,f"p{idx} failed: wp={wp:.3f} H={H:.3f} inv12=[{lo_p:.2f},{hi_p:.2f}]"
  worst_pk=max(worst_pk,wp);min_margin=min(min_margin,H-wp)
  inv12_lo_min=min(inv12_lo_min,lo_p);inv12_hi_max=max(inv12_hi_max,hi_p)
  inv12_hi_margin_min=min(inv12_hi_margin_min,2.0*H-hi_p)
 mm_floor4=math.floor(min_margin*10000.0)/10000.0
 assert mm_floor4>=0.40,f"Tight signed margin: {mm_floor4}"
 return{
"primes_checked":len(qs),
"barrett_model":"exact_arm64_smulh_floor_0_1q_signed_cmq10_4q_j0_bar57",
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
"all_pass":True,
"v95_nolsl_fold_sub2_peak_q_ceil4":math.ceil(worst_fold_pk*10000.0)/10000.0,
"dc_pad_q":_AUDIT_DC_PAD_Q,
"bug_a_idft6_odd_bar_verified":(not _AUDIT_IDFT6_ODD_UNREDUCED),
"bug_b_gs_b0_y0_bar_verified":(not _AUDIT_GS_Y0_NOBAR_B0),
}
def _verify_v94_crt10_3alpha()->int:
 _p=BLS_P;_qs=[c*HEADLINE_CRT_STEP+1 for c in V76_CRT10_18X_C_LIST]
 _pi=1
 for _q in _qs:_pi*=_q
 _m256=(1 << 256)-1;_m192=(1 << 192)-1
 _mi=[pow(_pi//_q,-1,_q) for _q in _qs]
 _a1=[exact_round_div((1 << 256)*pow(_q,-1,_p),_p)&_m256 for _q in _qs]
 _a4=[exact_round_div((1 << 256)*((4*pow(_q,-1,_p))%_p),_p)&_m256 for _q in _qs]
 _am2=[exact_round_div((1 << 256)*((-2*pow(_q,-1,_p))%_p),_p)&_m256 for _q in _qs]
 def _ca(_u,_al):
  _ac=0
  for _s in range(10):
   _cs=[(_al[_s]>>(64*_k))&0xFFFFFFFFFFFFFFFF for _k in range(4)]
   _ac=(_ac+((_u[_s]*_cs[0])>> 64)+_u[_s]*_cs[1]+(_u[_s]*_cs[2]<< 64)+(_u[_s]*_cs[3]<< 128))&_m192
  return _ac
 def _sd(_x,_y):
  _d=(_x-_y)&_m192;return _d-(1 << 192) if _d>=(1 << 191) else _d
 _rg=random.Random(20269810);_mx=0
 for _ in range(32):
  _c1=_rg.randrange(_pi);_c2=_rg.randrange(_pi//_p)*_p+(_c1%_p)
  _t1=[_rg.randint(2,34) for _ in _qs];_t2=[_rg.randint(2,34) for _ in _qs]
  _r=_ca([((4*_c1*_m)%_q)+_t*_q for _q,_m,_t in zip(_qs,_mi,_t1)],_a1)
  _q4=_ca([((_c2*_m)%_q)+_t*_q for _q,_m,_t in zip(_qs,_mi,_t2)],_a4)
  _q2=_ca([((-2*_c2*_m)%_q)+_t*_q for _q,_m,_t in zip(_qs,_mi,_t2)],_am2)
  _mx=max(_mx,abs(_sd(_q4,_r)),abs(_sd(_q2,_r)))
 assert _mx<=18,f"v98 3alpha CRT10 err={_mx} > 18"
 return _mx
def _verify_live_zero_f2_seams(emu:ScalarArm64Emu,run,q:int,g:int)->Dict:
 rng=random.Random(20269402)
 mu=exact_round_div(1 << 64,q);inv2=(q+1)//2
 Ld=768;Wd=pow(g,(q-1)//Ld,q);Wid=pow(Wd,-1,q)
 W3i=pow(Wid,256,q);W3p=pow(W3i,-1,q);W256i=pow(Wid,3,q)
 W4i=pow(W256i,64,q);w8i=pow(W256i,32,q);w4i_8=pow(w8i,2,q)
 w8ip=((w8i+pow(w8i,3,q))*inv2)%q;w8im=((w8i-pow(w8i,3,q))*inv2)%q
 ct_neg_p=[True,False,True,False,True,False,True]
 tw_exp_map=[4,2,6,1,5,3,7]
 seam_spec,seam_tw,seam_buf,seam_out,s12_a,tw12_a=0xA0000,0xA0400,0xA4000,0xB4000,0xA0200,0xA0300
 spec_ct_i=[q,mu,*_shoup_pair(w4i_8,q,False),*_shoup_pair((-w8ip)%q,q,False),*_shoup_pair((-w8im)%q,q,False)]
 for i,sv in enumerate(spec_ct_i):emu.write_s64(seam_spec+8*i,sv)
 for i,sv in enumerate([q,mu,*_shoup_pair((-W4i)%q,q,False),*_shoup_pair((W3i-W3p)%q,q,False)]):emu.write_s64(s12_a+8*i,sv)
 inp=[[[[rng.randint(-q,q) for _ in range(8)] for _ in range(12)] for _ in range(8)] for _ in range(8)]
 for ko1 in range(8):
  _sg_in=-1 if(ko1&5)==4 else 1
  for ko2 in range(8):
   bc=seam_buf+(ko1*8+ko2)*768
   for k12 in range(12):
    for ln in range(8):emu.write_s64(bc+64*k12+8*ln,_sg_in*inp[ko1][ko2][k12][ln])
 _nb_pos=[False,False,True,True,True,False,False,False]
 _nb_neg=[True,True,False,False,True,False,True,True]
 for gi in range(8):
  _is_n=(gi&5)==4;_sw1=-1 if _is_n else 1;_ms=_nb_neg if _is_n else _nb_pos
  _tw_id=[1,1,w4i_8,1,_sw1%q,(_sw1*w4i_8)%q,(-w8ip)%q,(-w8im)%q]
  for k in range(8):
   wc,sh=_shoup_pair(_tw_id[k],q,neg_sh=_ms[k])
   emu.write_s64(seam_tw+gi*128+16*k,wc);emu.write_s64(seam_tw+gi*128+16*k+8,sh)
 run("_ntt60_v100_18x_r8_ct_nobar_u4_ls64_asm",[seam_buf,12,768,seam_tw,seam_spec,8])
 for o2 in range(8):
  _is_n=(o2&5)==4;_sw1=-1 if _is_n else 1;_ms=_nb_neg if _is_n else _nb_pos
  ai=pow(W256i,4*o2,q)
  _w4=pow(ai,4,q);_w2=pow(ai,2,q);_w6=pow(ai,6,q)
  _tw_f=[_w4,_w2,(w4i_8*_w2)%q,_w6,(_sw1*ai)%q,(_sw1*w4i_8*ai)%q,((-w8ip)*ai)%q,((-w8im)*ai)%q]
  for k in range(8):
   wc,sh=_shoup_pair(_tw_f[k],q,neg_sh=_ms[k])
   emu.write_s64(seam_tw+16*k,wc);emu.write_s64(seam_tw+16*k+8,sh)
  _io1_s="_ntt60_v100_18x_r8_ct_nobar_exit_neg1_u1_ls64_asm" if _is_n else "_ntt60_v100_18x_r8_ct_nobar_exit_u1_ls64_asm"
  run(_io1_s,[seam_buf+o2*768,12,6144,seam_tw,seam_spec,1])
 for o1 in range(8):
  for o2 in range(8):
   twb=pow(W256i,o2+8*o1,q)
   for k4,is_neg in((1,False),(2,True),(3,True)):
    wc,sh=_shoup_pair(pow(twb,k4,q),q,neg_sh=is_neg)
    emu.write_s64(tw12_a+16*(k4-1),wc);emu.write_s64(tw12_a+16*(k4-1)+8,sh)
   run("_ntt60_v99_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[seam_buf+(o1*8+o2)*768,1,s12_a,seam_out+(o1*8+o2)*12*640,tw12_a])
 for ln in range(8):
  T2=[[[sum((inp[ko1][ko2][k12][ln]%q)*pow(w8i,(o2*ko2)%8,q) for ko2 in range(8))%q for o2 in range(8)] for ko1 in range(8)] for k12 in range(12)]
  for o1 in range(8):
   for o2 in range(8):
    ai=pow(W256i,4*o2,q)
    T1_c=[sum(((T2[k12][ko1][o2]*pow(ai,ko1,q))%q)*pow(w8i,(o1*ko1)%8,q) for ko1 in range(8))%q for k12 in range(12)]
    twb=pow(W256i,o2+8*o1,q)
    M12=[[(T1_c[(4*k3+3*k4)%12]*pow(twb,k4,q))%q for k4 in range(4)] for k3 in range(3)]
    A4=[[sum(M12[k3][k4]*pow(W4i,(c4*k4)%4,q) for k4 in range(4))%q for c4 in range(4)] for k3 in range(3)]
    co=seam_out+(o1*8+o2)*12*640
    for c3 in range(3):
     for c4 in range(4):
      got=emu.read_u64(co+640*((8*c3+9*c4)%12)+8*ln)
      exp=(2*sum(A4[k3][c4]*pow(W3i,(c3*k3)%3,q) for k3 in range(3)))%q
      _ok=((2*got)%q==exp) if c3==0 else((-got)%q==exp)
      assert _ok,f"Seam A mismatch o1={o1} o2={o2} c3={c3} c4={c4} ln={ln}"
 s3_a,tw8_a,bp_tw,b_buf=0xA0500,0xA0600,0xA1000,0xA2000
 w6=pow(g,(q-1)//6,q);w6i=pow(w6,-1,q)
 w8f=pow(g,(q-1)//8,q);w4f=pow(w8f,2,q)
 w8fp=((w8f+pow(w8f,3,q))*inv2)%q;w8fm=((w8f-pow(w8f,3,q))*inv2)%q
 for i,sv in enumerate([q,mu,*_shoup_pair(w4f,q,False),*_shoup_pair((-w8fp)%q,q,False),*_shoup_pair((-w8fm)%q,q,False)]):emu.write_s64(seam_spec+8*i,sv)
 bp_tw_raw=[[pow(g,(q-1)//64*(k+1)*(1+(gi%7)),q) for k in range(7)] for gi in range(8)]
 ct_neg_pn=[not ct_neg_p[0],not ct_neg_p[1],not ct_neg_p[2],*ct_neg_p[3:]]
 for gi in range(8):
  _isn=(gi&5)==4;_ns=ct_neg_pn if _isn else ct_neg_p
  for k in range(7):
   _wu=(-bp_tw_raw[gi][k])%q if(_isn and k>=3) else bp_tw_raw[gi][k]
   wc,sh=_shoup_pair(_wu,q,neg_sh=_ns[k])
   emu.write_s64(bp_tw+gi*112+16*k,wc);emu.write_s64(bp_tw+gi*112+16*k+8,sh)
 d3_id6=(W3i-W3p)%q
 for i,sv in enumerate([q,mu,*_shoup_pair((-d3_id6)%q,q,False)]):emu.write_s64(s3_a+8*i,sv)
 w_lanes=[pow(g,(q-1)//1024*(17+13*l),q) for l in range(64)]
 assert len(set(w_lanes))==64
 for v_i in range(8):
  for l in range(8):
   wl=w_lanes[8*v_i+l];wd3l=(wl*d3_id6)%q
   wc_w,sh_w=_shoup_pair(wl,q,False);wc_d,sh_d=_shoup_pair(wd3l,q,False)
   emu.write_s64(tw8_a+v_i*256+16*l,wc_w);emu.write_s64(tw8_a+v_i*256+16*l+8,sh_w)
   emu.write_s64(tw8_a+v_i*256+128+16*l,wc_d);emu.write_s64(tw8_a+v_i*256+128+16*l+8,sh_d)
 in_perm,out_perm=[0,3,4,1,2,5],[0,3,2,5,4,1]
 for ip1_sym,id6_sym in(
("_ntt60_v100_18x_bp2b_nomov_bar_u16_ls64_asm","_ntt60_v100_idft6_nolsl_fold_bar2_u2_ls64_asm"),
("_ntt60_v100_18x_bp2b_nomov_bar_u16_ls64_asm","_ntt60_v100_idft6_nolsl_fold_nobar_x0_u2_ls64_asm"),
):
  raw_in=[[rng.randint(-2*q,2*q) for _ in range(64)] for _ in range(6)]
  for sl in range(6):
   for gi in range(8):
    _sg=-1 if(gi&5)==4 else 1
    for k in range(8):emu.write_s64(b_buf+sl*512+gi*64+8*k,_sg*raw_in[sl][gi*8+k])
   run(ip1_sym,[b_buf+sl*512,8,seam_spec,bp_tw])
  run(id6_sym,[b_buf,8,512,s3_a,tw8_a,0,12])
  post_ip1=[sum((_py_r8_ct_ref(raw_in[sl][gi*8:(gi+1)*8],bp_tw_raw[gi],w8f,q) for gi in range(8)),[]) for sl in range(6)]
  for l in range(64):
   X_nat=[0]*6
   for sl,k_nat in enumerate(in_perm):
    v_s=post_ip1[sl][l]
    X_nat[k_nat]=(v_s*w_lanes[l])%q if(k_nat&1) else v_s
   y_exp=[(2*sum(X_nat[k]*pow(w6i,(j*k)%6,q) for k in range(6)))%q for j in range(6)]
   for sl,j_nat in enumerate(out_perm):
    if j_nat==3:continue
    got=emu.read_s64(b_buf+sl*512+8*l)
    _sc_ok=((2*got)%q==y_exp[j_nat]) if j_nat==0 else((-got)%q==y_exp[j_nat])
    assert _sc_ok,f"Seam B {ip1_sym}->{id6_sym} mismatch sl={sl} j={j_nat} l={l}"
 # Seam C: bp2b_sa_bar/nobar -> ip2a_ct (W40) + W42 Hybrid Multi-Stage Seam D (2048-pt R8->R4->R4->R4x4 bit-exact DFT!)
 c_in=[[rng.randint(-2*q,2*q) for _ in range(8)] for _ in range(8)]
 for gi in range(8):
  _sg=-1 if(gi&5)==4 else 1
  for k in range(8):emu.write_s64(b_buf+gi*64+8*k,_sg*c_in[gi][k])
 run("_ntt60_v102_18x_bp2b_sa_bar_u16_ls64_asm",[b_buf,8,seam_spec,bp_tw])
 for gi in range(8):
  _ref=_py_r8_ct_ref(c_in[gi],bp_tw_raw[gi],w8f,q)
  for k in range(8):assert(S_BP2B_SA[k]*emu.read_s64(b_buf+gi*64+8*k))%q==_ref[k]
 seam_d_ok=verify_w42_seam_d_2048pt(emu,run,q,g,mu,seam_spec)
 return{
"seam_a_io2_io1_inv12_zero_shim_6144e_ok":True,
"seam_b_ip1_idft6_tw8_zero_shim_384e_ok":True,
"seam_c_bp2b_sa_pw_ip2a_ok":True,
"seam_d_w42_hybrid_2048pt_r8_r4_r4_r4x4_bitexact":seam_d_ok,
"v98_crt10_3alpha_max_da_ulp":_verify_v94_crt10_3alpha(),
}
def verify_v100_ntt_suite(emu:ScalarArm64Emu,syms:Dict[str,Tuple],qs:List[int],quick:bool=True)->Dict:
 prof=PRIMARY_PROF;v80p=V80_PROF
 rng=random.Random(20269418)
 def run(sym:str,args:List[int],sp_mod:int=48)->int:
  ins,lbl=syms[sym]
  init_sp=(len(emu.mem)-4096)+sp_mod
  emu.sp=init_sp
  ir=emu.run(ins,lbl,sym,args)
  assert emu.sp==init_sp,f"SP mismatch after {sym}"
  return ir
 spec_a,tw_a,buf_a,out_a=0x70000,0x71000,0x140000,0x200000
 max_ct_bar_q=max_ct_nb_p_q=max_ct_nb_m_q=max_ub5_q=max_ub7_q=0.0
 ir_r8_ct_bar=ir_r8_ct_nb_p=ir_r8_ct_nb_m=ir_r8_ct_nb_exit=ir_r8_ct_bar_exit=ir_ct_untw=ir_ub5=ir_ub7=0.0
 ir_r8_ct_bar_nv8=ir_r8_ct_nb_p_nv8=ir_r8_ct_nb_m_nv8=0.0
 ir_bp2b_bar=ir_bp2b_sa_bar=ir_bp2b_nobar=ir_bp2b_nobar_m=ir_pw_ct=ir_idft6=ir_idft6_nb=ir_fold_sub2=ir_d6_3=ir_d6_4=ir_fwd12=ir_inv12=0.0
 ir_fold_surv=id6_max_q=0.0
 i12_min_q=1e9;i12_max_q=0.0
 ctinv_cert=seam_cert=None
 for p_idx,(c,q) in enumerate(zip(V76_CRT10_18X_C_LIST,qs)):
  mu=exact_round_div(1 << 64,q);g=_find_g(c,q)
  w8=pow(g,(q-1)//8,q);w8i=pow(w8,-1,q);inv2=(q+1)//2
  w4=pow(w8,2,q);w8p=((w8+pow(w8,3,q))*inv2)%q;w8m=((w8-pow(w8,3,q))*inv2)%q
  w4i=pow(w8i,2,q);w8ip=((w8i+pow(w8i,3,q))*inv2)%q;w8im=((w8i-pow(w8i,3,q))*inv2)%q
  w6=pow(g,(q-1)//6,q);w6i=pow(w6,-1,q)
  w3p=pow(g,(q-1)//3,q);w3i_p=pow(w3p,-1,q)
  w4p=pow(g,(q-1)//4,q);w4i_p=pow(w4p,-1,q)
  _tw_exp=[4,2,6,1,5,3,7]
  tw_ct_raw=[pow(g,(q-1)//64*e,q) for e in _tw_exp]
  ct_neg_p=[True,False,True,False,True,False,True]
  ct_neg_m=[not x for x in ct_neg_p]
  def _run_r8(sym,sym_s1,sym_neg,vec,tw_g,lim,lim_nv8,lim_neg,is_exit:bool=False):
   tw_r=tw_g[0]
   _n4=4 if(not quick or p_idx in(0,9)) else 1
   _n4e=_n4*64;_n4b=_n4*8
   for i in range(_n4e):emu.write_s64(buf_a+8*i,vec[i])
   run(sym,[buf_a,_n4,_n4e,tw_a,spec_a,1],sp_mod=(p_idx%4)*16)
   mq=0.0
   for blk in range(_n4b):
    got8=[emu.read_s64(buf_a+8*(blk+_n4b*l)) for l in range(8)]
    exp8=_py_r8_ct_ref([vec[blk+_n4b*l] for l in range(8)],tw_r,w8,q)
    for l,(g_v,e_v) in enumerate(zip(got8,exp8)):
     _sg=1 if is_exit else S_OUT[l]
     assert(_sg*g_v)%q==e_v;mq=max(mq,abs(g_v)/q)
   _n5=5 if(not quick or p_idx in(0,9)) else 1
   _g_el=_n5*64;_nblk=_n5*8
   for gi in range(8):
    _sgn=-1 if(gi&5)==4 else 1
    for i in range(_g_el):
     _vv=vec[(i+gi*17)&255] if(i&1)==0 else -vec[(i*7+13+gi)&255]
     emu.write_s64(buf_a+8*(gi*_g_el+i),_sgn*_vv)
   run(sym,[buf_a,_n5,_g_el,tw_a,spec_a,8],sp_mod=((p_idx+1)%4)*16)
   _l3_lim=9 if "ct_bar" in sym else 15
   for gi in range(8):
    for blk in range(_nblk):
     g5=[emu.read_s64(buf_a+8*(gi*_g_el+blk+_nblk*l)) for l in range(8)]
     v_orig=[(vec[(blk+_nblk*l+gi*17)&255] if((blk+_nblk*l)&1)==0 else -vec[((blk+_nblk*l)*7+13+gi)&255]) for l in range(8)]
     e5=_py_r8_ct_ref(v_orig,tw_g[gi],w8,q)
     for l,(g_v,e_v) in enumerate(zip(g5,e5)):
      _sg=1 if is_exit else S_OUT[l]
      assert(_sg*g_v)%q==e_v and 2*abs(g_v)<_l3_lim*q;mq=max(mq,abs(g_v)/q)
   if p_idx==0 and not is_exit:
    for _nd in(2,3):
     _del=_nd*64;_dblk=_nd*8
     for _gi in(0,4):
      _sgn=-1 if _gi==4 else 1
      for i in range(_del):emu.write_s64(buf_a+8*i,_sgn*vec[(i+_gi*11)&255])
      run(sym if _gi==0 else sym_neg,[buf_a,_nd,_del,tw_a+_gi*128,spec_a,1])
      for blk in range(_dblk):
       gd=[emu.read_s64(buf_a+8*(blk+_dblk*l)) for l in range(8)]
       ed=_py_r8_ct_ref([vec[(blk+_dblk*l+_gi*11)&255] for l in range(8)],tw_g[_gi],w8,q)
       for l,(g_v,e_v) in enumerate(zip(gd,ed)):assert(S_OUT[l]*g_v)%q==e_v and 2*abs(g_v)<_l3_lim*q
   if sym_s1 is not None:
    _ns1=4 if(not quick or p_idx in(0,9)) else 1
    _s1_el=_ns1*64;_s1_blk=_ns1*8
    for idx_g,gi in enumerate(range(1,8)):
     _sgn=-1 if(gi&5)==4 else 1
     for i in range(_s1_el):emu.write_s64(buf_a+8*(idx_g*_s1_el+i),_sgn*vec[(i+gi*13)&255])
    run(sym_s1,[buf_a,_ns1,_s1_el,tw_a+128,spec_a,7],sp_mod=((p_idx+3)%4)*16)
    for idx_g,gi in enumerate(range(1,8)):
     for blk in range(_s1_blk):
      gs1=[emu.read_s64(buf_a+8*(idx_g*_s1_el+blk+_s1_blk*l)) for l in range(8)]
      es1=_py_r8_ct_ref([vec[(blk+_s1_blk*l+gi*13)&255] for l in range(8)],tw_g[gi],w8,q)
      for l,(g_v,e_v) in enumerate(zip(gs1,es1)):
       assert(S_OUT[l]*g_v)%q==e_v and 2*abs(g_v)<_l3_lim*q;mq=max(mq,abs(g_v)/q)
   for i in range(_n4e):emu.write_s64(buf_a+8*i,-vec[i])
   _rn4_p=run(sym_neg,[buf_a,_n4,_n4e,tw_a+4*128,spec_a,1],sp_mod=((p_idx+2)%4)*16)
   for blk in range(_n4b):
    gn=[emu.read_s64(buf_a+8*(blk+_n4b*l)) for l in range(8)]
    en=_py_r8_ct_ref([vec[blk+_n4b*l] for l in range(8)],tw_g[4],w8,q)
    for l,(g_v,e_v) in enumerate(zip(gn,en)):
     _sg=1 if is_exit else S_OUT[l]
     assert(_sg*g_v)%q==e_v and 2*abs(g_v)<_l3_lim*q;mq=max(mq,abs(g_v)/q)
   _pro_neg_lim=(prof.pro_r8_ct_bar_exit if "ct_bar" in sym else prof.pro_r8_ct_nobar_exit) if is_exit else(prof.pro_r8_ct_bar if "ct_bar" in sym else prof.pro_r8_ct_nobar)
   _dss_neg_lim=(1966 if "ct_bar" in sym else 1902) if is_exit else(1894 if "ct_bar" in sym else 1826)
   if _n4==4:assert _rn4_p<=_dss_neg_lim+_pro_neg_lim,f"{sym_neg} p{p_idx}: rn4={_rn4_p}>{_dss_neg_lim+_pro_neg_lim}"
   if p_idx==0:
    _rn16=run(sym_neg,[buf_a,16,1024,tw_a+4*128,spec_a,1])
    _rn32=run(sym_neg,[buf_a,32,2048,tw_a+4*128,spec_a,1])
    _dss_n=(_rn32-_rn16)/4.0;_pro_n=_rn16-4*_dss_n
    _rc16_1=run(sym,[buf_a,16,1024,tw_a,spec_a,1]);_rc32_1=run(sym,[buf_a,32,2048,tw_a,spec_a,1]);_u16_1=_rc32_1-_rc16_1
    _rc16_2=run(sym,[buf_a,16,1024,tw_a,spec_a,2]);_hdr=(_rc16_2-2*_u16_1)-(_rc16_1-_u16_1)
    _pro_call=(_rc16_1-_u16_1)-_hdr;_pro=_rc16_1-_u16_1;_dss=_u16_1/4.0
    _rc16=run(sym,[buf_a,16,1024,tw_a,spec_a,8])
    _hdr_avg8=(_rc16-_pro_call-32*_dss)/8.0
    r1=_dss+_hdr_avg8/64.0
    _rn1=_dss_n+(_pro_n-_pro_call)/64.0
    assert _pro_n<=_pro_neg_lim and _dss_n<=_dss_neg_lim and _rn1<=lim_neg+1e-9,f"{sym_neg}: pro={_pro_n}>{_pro_neg_lim} dss={_dss_n}>{_dss_neg_lim} r1={_rn1:.4f}>{lim_neg}"
    _pro_lim=_pro_neg_lim
    assert _pro<=_pro_lim and r1<=lim+1e-9,f"{sym}: pro={_pro}>{_pro_lim} r1={r1:.4f}>{lim}"
    if sym_s1 is not None:
     _rs16_1=run(sym_s1,[buf_a,16,1024,tw_a+128,spec_a,1])
     _pro_s1=_rs16_1-_u16_1
     _rs16_7=run(sym_s1,[buf_a,16,1024,tw_a+128,spec_a,7])
     assert _pro_s1<=_pro_lim and (_rs16_7-_pro_call-28*_dss)/7.0/64.0+_dss<=lim+1e-9,f"{sym_s1}: pro={_pro_s1}"
    if is_exit:
     return mq,max(r1,_rn1),0.0
    _m32_lim=prof.ir_r8_ct_bar_m32_256e if "ct_bar" in sym else prof.ir_r8_ct_nobar_m32_256e
    assert _dss+_hdr_avg8/8.0<=_m32_lim+1e-9,f"{sym} m32: {_dss+_hdr_avg8/8.0}>{_m32_lim}"
    _nv64_lim=prof.ir_r8_ct_bar_nv64_256e if "ct_bar" in sym else prof.ir_r8_ct_nobar_nv64_256e
    assert _dss+_hdr_avg8/16.0<=_nv64_lim+1e-9,f"{sym} nv64: {_dss+_hdr_avg8/16.0}>{_nv64_lim}"
    assert run(sym,[buf_a,64,4096,tw_a,spec_a,1])-_pro_call==4*_u16_1+_hdr
    for gi in range(8):
     _sgn=-1 if(gi&5)==4 else 1
     for i in range(512):emu.write_s64(buf_a+8*(gi*512+i),_sgn*vec[i&255])
    _nv8_8=run(sym,[buf_a,8,512,tw_a,spec_a,8])
    r2=(_nv8_8-_pro_call)/16.0
    assert(_nv8_8-_pro_call)<=16*lim_nv8,f"{sym} nv8: {r2:.4f}>{lim_nv8}"
    for _gi in(1,4,6,7):
     _g8=[emu.read_s64(buf_a+8*(_gi*512+64*l)) for l in range(8)]
     _e8=_py_r8_ct_ref([vec[(64*l)&255] for l in range(8)],tw_g[_gi],w8,q)
     for l,(_gv,_ev) in enumerate(zip(_g8,_e8)):assert(S_OUT[l]*_gv)%q==_ev,f"{sym} g{_gi} l={l}"
    return mq,r1,r2
   return mq,0.0,0.0
  def _load_tw_w36(neg_pos):
   neg_neg=[not neg_pos[0],not neg_pos[1],not neg_pos[2],not neg_pos[3],neg_pos[4],neg_pos[5],not neg_pos[6],not neg_pos[7]]
   tw_g=[]
   for gi in range(32):
    _is_n=(gi&5)==4;_sw1=-1 if _is_n else 1;_nl=neg_neg if _is_n else neg_pos
    bt=pow(g,(q-1)//64*(gi+1),q)
    tw_ref=[pow(bt,e,q) for e in _tw_exp]
    tw_g.append(tw_ref)
    _w4g,_w2g,_w6g=tw_ref[0],tw_ref[1],tw_ref[2]
    tw_8=[_w4g,_w2g,(w4*_w2g)%q,_w6g,(_sw1*bt)%q,(_sw1*w4*bt)%q,((-w8p)*bt)%q,((-w8m)*bt)%q]
    for k in range(8):
     wc,sh=_shoup_pair(tw_8[k],q,neg_sh=_nl[k])
     emu.write_s64(tw_a+gi*128+16*k,wc);emu.write_s64(tw_a+gi*128+16*k+8,sh)
   return tw_g
  def _load_sp(sp):
   for i,sv in enumerate(sp):emu.write_s64(spec_a+8*i,sv)
  spec_ct_p=[q,mu,*_shoup_pair(w4,q,False),*_shoup_pair((-w8p)%q,q,False),*_shoup_pair((-w8m)%q,q,False)]
  _load_sp(spec_ct_p)
  in256=[rng.randint(-3*q,3*q) for _ in range(256)]
  tw_g_bar=_load_tw_w36([True,False,False,False,True,False,False,False])
  mq,r1,r2=_run_r8("_ntt60_v100_18x_r8_ct_bar_u4_ls64_asm","_ntt60_v100_18x_r8_ct_bar_start1_u4_ls64_asm","_ntt60_v100_18x_r8_ct_bar_neg1_u4_ls64_asm",in256,tw_g_bar,prof.ir_r8_ct_bar_256e,prof.ir_r8_ct_bar_nv8_256e,prof.ir_r8_ct_bar_neg_256e)
  max_ct_bar_q=max(max_ct_bar_q,mq)
  if p_idx==0:ir_r8_ct_bar,ir_r8_ct_bar_nv8=r1,r2
  _,rb_x,_=_run_r8("_ntt60_v100_18x_r8_ct_bar_exit_u1_ls64_asm",None,"_ntt60_v100_18x_r8_ct_bar_exit_neg1_u1_ls64_asm",in256,tw_g_bar,prof.ir_r8_ct_bar_exit_256e,0.0,prof.ir_r8_ct_bar_exit_256e,is_exit=True)
  if p_idx==0:ir_r8_ct_bar_exit=rb_x
  tw_g_nb=_load_tw_w36([False,False,True,True,True,False,False,False])
  mq,r1,r2=_run_r8("_ntt60_v100_18x_r8_ct_nobar_u4_ls64_asm","_ntt60_v100_18x_r8_ct_nobar_start1_u4_ls64_asm","_ntt60_v100_18x_r8_ct_nobar_neg1_u4_ls64_asm",in256,tw_g_nb,prof.ir_r8_ct_nobar_p_256e,prof.ir_r8_ct_nobar_p_nv8_256e,prof.ir_r8_ct_nobar_neg_256e)
  max_ct_nb_p_q=max(max_ct_nb_p_q,mq);max_ct_nb_m_q=max_ct_nb_p_q
  if p_idx==0:ir_r8_ct_nb_p,ir_r8_ct_nb_p_nv8=r1,r2;ir_r8_ct_nb_m,ir_r8_ct_nb_m_nv8=r1,r2;assert r1<=prof.ir_r8_ct_nobar_m_256e and r2<=prof.ir_r8_ct_nobar_m_nv8_256e
  _,re_x,_=_run_r8("_ntt60_v100_18x_r8_ct_nobar_exit_u1_ls64_asm",None,"_ntt60_v100_18x_r8_ct_nobar_exit_neg1_u1_ls64_asm",in256,tw_g_nb,prof.ir_r8_ct_nobar_exit_256e,0.0,prof.ir_r8_ct_nobar_exit_256e,is_exit=True)
  if p_idx==0:ir_r8_ct_nb_exit=re_x
  spec_u4=spec_ct_p
  _load_sp(spec_u4)
  in_ub=[rng.randint(-4*q,4*q) for _ in range(512)]
  for sym_ub,lim_ub,is_b7 in(
("_ntt60_v100_18x_r8_ct_untw_bar5_u1_ls64_asm",prof.ir_r8_ct_untw_bar5_256e,False),
("_ntt60_v100_18x_r8_ct_untw_bar7_u1_ls64_asm",prof.ir_r8_ct_untw_bar7_256e,True),
):
   for i,v in enumerate(in_ub):emu.write_s64(buf_a+8*i,v)
   run(sym_ub,[buf_a,4,512,tw_a,spec_a,1],sp_mod=(p_idx%4)*16)
   mq_u=0.0
   for blk in range(32):
    got8=[emu.read_s64(buf_a+8*(blk+64*l)) for l in range(8)]
    exp8=_py_r8_ct_ref([in_ub[blk+64*l] for l in range(8)],[1]*7,w8,q)
    for l,(g_v,e_v) in enumerate(zip(got8,exp8)):
     assert(S_OUT[l]*g_v)%q==e_v;mq_u=max(mq_u,abs(g_v)/q)
   if is_b7:max_ub7_q=max(max_ub7_q,mq_u)
   else:max_ub5_q=max(max_ub5_q,mq_u)
   if p_idx==0:
    _u1=run(sym_ub,[buf_a,8,512,tw_a,spec_a,1])
    _u2=run(sym_ub,[buf_a,16,1024,tw_a,spec_a,1])
    _dss_u=(_u2-_u1)/2.0;_pro_u=_u1-(_u2-_u1);ru=_dss_u+_pro_u/256.0
    assert _pro_u<=prof.pro_r8_ct_untw_bar and ru<=lim_ub+1e-9,f"{sym_ub}: pro={_pro_u} ru={ru:.4f} > {lim_ub}"
    if is_b7:ir_ub7=ru
    else:ir_ub5=ru
    _ub2=[rng.randint(-4*q,4*q) for _ in range(512)]
    for i,v in enumerate(_ub2):emu.write_s64(buf_a+8*i,v)
    run(sym_ub,[buf_a,4,256,tw_a,spec_a,2],sp_mod=32 if is_b7 else 16)
    for gi in(0,1):
     for blk in range(32):
      assert[(S_OUT[l]*emu.read_s64(buf_a+8*(gi*256+blk+32*l)))%q for l in range(8)]==_py_r8_ct_ref([_ub2[gi*256+blk+32*l] for l in range(8)],[1]*7,w8,q)
  s3_a,tw8_a=0x7E000,0x80000
  d3_id6=(w3i_p-w3p)%q
  for i,sv in enumerate([q,mu,*_shoup_pair((-d3_id6)%q,q,False)]):emu.write_s64(s3_a+8*i,sv)
  n_id6_v=5
  w_id6_lanes=[pow(g,rng.randrange(1,q-1),q) for _ in range(n_id6_v*8)]
  for v_i in range(n_id6_v):
   for l in range(8):
    wl=w_id6_lanes[8*v_i+l];wd3l=(wl*d3_id6)%q
    wc_w,sh_w=_shoup_pair(wl,q,False);wc_d,sh_d=_shoup_pair(wd3l,q,False)
    emu.write_s64(tw8_a+v_i*256+16*l,wc_w);emu.write_s64(tw8_a+v_i*256+16*l+8,sh_w)
    emu.write_s64(tw8_a+v_i*256+128+16*l,wc_d);emu.write_s64(tw8_a+v_i*256+128+16*l+8,sh_d)
  in_perm,out_perm=[0,3,4,1,2,5],[0,3,2,5,4,1]
  for sym_id6,is_nb in(
("_ntt60_v100_idft6_nolsl_fold_bar2_u2_ls64_asm",False),
("_ntt60_v100_idft6_nolsl_fold_nobar_x0_u2_ls64_asm",True),
):
   if is_nb and V76_18X_PRIME_SCHEDS[p_idx]["id6_nb"]<1:continue
   b_lim=5
   id6_in=[[b_lim*q-1-slot if l==0 else(-b_lim*q+1+slot if l==1 else rng.randint(-b_lim*q,b_lim*q)) for l in range(n_id6_v*8)] for slot in range(6)]
   row_str=n_id6_v*64
   for lane in range(6):
    for l in range(n_id6_v*8):emu.write_s64(buf_a+lane*row_str+8*l,id6_in[lane][l])
   run(sym_id6,[buf_a,n_id6_v,row_str,s3_a,tw8_a,0,12],sp_mod=(p_idx%4)*16)
   for l in range(n_id6_v*8):
    X_nat=[0]*6
    for slot,k_nat in enumerate(in_perm):
     v_s=id6_in[slot][l]%q
     X_nat[k_nat]=(v_s*w_id6_lanes[l])%q if(k_nat&1) else v_s
    y_exp=[(2*sum(X_nat[k]*pow(w6i,(j*k)%6,q) for k in range(6)))%q for j in range(6)]
    for slot,j_nat in enumerate(out_perm):
     if j_nat==3:continue
     gv=emu.read_s64(buf_a+slot*row_str+8*l)
     assert(((2*gv)%q==y_exp[j_nat]) if j_nat==0 else((-gv)%q==y_exp[j_nat]))
     if not is_nb:id6_max_q=max(id6_max_q,abs(gv)/q)
   _first_nb=next(i for i,sc in enumerate(V76_18X_PRIME_SCHEDS) if sc["id6_nb"]>=1)
   if(not is_nb and p_idx==0) or(is_nb and p_idx==_first_nb):
    _bf=0x280000;_off_f=128;_rs_f=0x1000
    _pre=[[rng.randint(-4*q,4*q) for _ in range(7*8)] for _ in range(6)]
    for _sl in range(6):
     for _l in range(7*8):emu.write_s64(_bf+_sl*_rs_f+8*_l,_pre[_sl][_l])
    run(sym_id6,[_bf+_off_f,5,_rs_f,s3_a,tw8_a,_off_f,0],sp_mod=32 if is_nb else 16)
    _sim=[list(_r) for _r in _pre]
    for _vi in range(5):
     for _l in range(8):
      _ix=16+8*_vi+_l;_Xn=[0]*6
      for _sl,_kn in enumerate(in_perm):
       _vs=_sim[_sl][_ix]%q;_Xn[_kn]=(_vs*w_id6_lanes[8*_vi+_l])%q if(_kn&1) else _vs
      _ye=[(2*sum(_Xn[k]*pow(w6i,(j*k)%6,q) for k in range(6)))%q for j in range(6)]
      _yv=[(_ye[j]*inv2)%q if j in(0,3) else(-_ye[j])%q for j in range(6)]
      for _sl,_jw,_jf in((5,1,4),(2,2,5),(0,0,3)):
       _sim[_sl][_ix]=_yv[_jw];_sim[_sl][_ix-16]=(_sim[_sl][_ix-16]+_yv[_jf])%q
    for _sl in(0,2,5):
     for _l in range(7*8):
      _gv=emu.read_s64(_bf+_sl*_rs_f+8*_l)
      assert _gv%q==_sim[_sl][_l]%q,f"{sym_id6} mode=0 fused fold mismatch sl={_sl} l={_l}"
      if _l<5*8:assert abs(_gv)<1.25*q
    _can=0x13579BDF2468ACE0
    _ep=[[(_can if(_l<8 or _l>=88) else rng.randint(-4*q,4*q)) for _l in range(96)] for _ in range(6)]
    _ev_yv=[]
    for _l in range(40):
     _Xn=[0]*6
     for _sl,_kn in enumerate(in_perm):
      _vs=_ep[_sl][48+_l]%q;_Xn[_kn]=(_vs*w_id6_lanes[_l])%q if(_kn&1) else _vs
     _ye=[(2*sum(_Xn[k]*pow(w6i,(j*k)%6,q) for k in range(6)))%q for j in range(6)]
     _ev_yv.append([(_ye[j]*inv2)%q if j in(0,3) else(-_ye[j])%q for j in range(6)])
    for _md in(13,5,4,2):
     for _sp_m in(0,16,32,48):
      for _sl in range(6):
       for _l in range(96):emu.write_s64(_bf+_sl*_rs_f+8*_l,_ep[_sl][_l])
      run(sym_id6,[_bf+384,5,_rs_f,s3_a,tw8_a,320,_md],sp_mod=_sp_m)
      for _sl in range(6):
       for _l in(*range(8),*range(88,96)):
        assert emu.read_s64(_bf+_sl*_rs_f+8*_l)==_can,f"{sym_id6} mode={_md} sp={_sp_m} overrun sl={_sl} l={_l}"
      for _l in range(40):
       _yv=_ev_yv[_l];_em=f"{sym_id6} edge mode={_md} sp={_sp_m} l={_l}"
       assert emu.read_s64(_bf+5*_rs_f+8*(48+_l))%q==_yv[1],_em+" s5c"
       assert emu.read_s64(_bf+1*_rs_f+8*(8+_l))==_ep[1][8+_l],_em+" s1p"
       assert emu.read_s64(_bf+3*_rs_f+8*(8+_l))==_ep[3][8+_l],_em+" s3p"
       assert emu.read_s64(_bf+4*_rs_f+8*(8+_l))==_ep[4][8+_l],_em+" s4p"
       if _md&8:
        assert emu.read_s64(_bf+4*_rs_f+8*(48+_l))%q==_yv[4],_em+" s4r"
        assert emu.read_s64(_bf+3*_rs_f+8*(48+_l))%q==_yv[5],_em+" s3r"
        assert emu.read_s64(_bf+5*_rs_f+8*(8+_l))==_ep[5][8+_l],_em+" s5p"
        assert emu.read_s64(_bf+2*_rs_f+8*(8+_l))==_ep[2][8+_l],_em+" s2p"
       else:
        assert emu.read_s64(_bf+4*_rs_f+8*(48+_l))==_ep[4][48+_l],_em+" s4c"
        _g5=emu.read_s64(_bf+5*_rs_f+8*(8+_l));assert _g5%q==(_ep[5][8+_l]+_yv[4])%q and abs(_g5)<1.25*q,_em+" s5f"
        _g2=emu.read_s64(_bf+2*_rs_f+8*(8+_l));assert _g2%q==(_ep[2][8+_l]+_yv[5])%q and abs(_g2)<1.25*q,_em+" s2f"
       if _md&2:assert emu.read_s64(_bf+2*_rs_f+8*(48+_l))==_ep[2][48+_l],_em+" s2c"
       else:assert emu.read_s64(_bf+2*_rs_f+8*(48+_l))%q==_yv[2],_em+" s2w"
       if _md&1:assert emu.read_s64(_bf+8*(48+_l))==_ep[0][48+_l],_em+" s0c"
       else:assert emu.read_s64(_bf+8*(48+_l))%q==_yv[0],_em+" s0w"
       if _md&4:assert emu.read_s64(_bf+8*(8+_l))==_ep[0][8+_l],_em+" s0p"
       else:
        _g0=emu.read_s64(_bf+8*(8+_l));assert _g0%q==(_ep[0][8+_l]+_yv[3])%q and abs(_g0)<1.25*q,_em+" s0f"
    for v_i in range(32):
     for l in range(8):
      wl=w_id6_lanes[l];wd3l=(wl*d3_id6)%q
      wc_w,sh_w=_shoup_pair(wl,q,False);wc_d,sh_d=_shoup_pair(wd3l,q,False)
      emu.write_s64(tw8_a+v_i*256+16*l,wc_w);emu.write_s64(tw8_a+v_i*256+16*l+8,sh_w)
      emu.write_s64(tw8_a+v_i*256+128+16*l,wc_d);emu.write_s64(tw8_a+v_i*256+128+16*l+8,sh_d)
    _bm=0x2B0000;_offm=0x2000;_n32=6 if quick else 32;_rsm=0x10000;_d2=(_n32-2)/2.0;_d1=_n32-2
    _m2=run(sym_id6,[_bm+_offm,_n32,_rsm,s3_a,tw8_a,_offm,0])
    _m1=run(sym_id6,[_bm+_offm,2,_rsm,s3_a,tw8_a,_offm,0])
    _ir_s4=(_m2-_m1)/_d2;_pro_s4=_m1-_ir_s4
    _lim_s4=prof.ir_idft6_v95_nb_s4_96e if is_nb else prof.ir_idft6_v95_s4_96e
    assert _ir_s4<=_lim_s4 and _pro_s4<=prof.pro_idft6,f"{sym_id6}: s4={_ir_s4}>{_lim_s4} pro={_pro_s4}"
    _elims=((13,prof.ir_idft6_v95_nb_s1_48e),(5,prof.ir_idft6_v95_nb_s2_48e),(4,prof.ir_idft6_v95_nb_s3_48e),(2,prof.ir_idft6_v95_nb_s5_48e)) if is_nb else((13,prof.ir_idft6_v95_s1_48e),(5,prof.ir_idft6_v95_s2_48e),(4,prof.ir_idft6_v95_s3_48e),(2,prof.ir_idft6_v95_s5_48e))
    for _md,_lim in _elims:
     _e2=run(sym_id6,[_bm+_offm,_n32,_rsm,s3_a,tw8_a,_offm,_md])
     _e1=run(sym_id6,[_bm+_offm,2,_rsm,s3_a,tw8_a,_offm,_md])
     _re=(_e2-_e1)/_d1
     assert _re<=_lim and(_e1-2*_re)<=prof.pro_idft6,f"{sym_id6} mode={_md}: {_re}>{_lim}"
    if is_nb:ir_idft6_nb=_ir_s4
    else:
     ir_idft6=_ir_s4
     _f1=[rng.randint(-int(3.5*q),int(3.5*q)) for _ in range(40)]
     _f2=[rng.randint(-int(5.5*q),int(5.5*q)) for _ in range(40)]
     for _l in range(40):emu.write_s64(_bm+8*_l,_f1[_l]);emu.write_s64(_bm+0x1000+8*_l,_f2[_l])
     emu.write_s64(_bm+320,0x123456789ABCDEF)
     run("_ntt60_v95_fold_sub2_surv_u4_ls64_asm",[_bm,_bm+0x1000,5,s3_a],sp_mod=32)
     assert emu.read_s64(_bm+320)==0x123456789ABCDEF
     for _l in range(40):
      _gv=emu.read_s64(_bm+8*_l);assert _gv%q==(_f2[_l]-2*_f1[_l])%q and abs(_gv)<1.25*q
     _fs1=run("_ntt60_v95_fold_sub2_surv_u4_ls64_asm",[_bm,_bm+0x1000,4,s3_a])
     _fs2=run("_ntt60_v95_fold_sub2_surv_u4_ls64_asm",[_bm,_bm+0x1000,8,s3_a])
     ir_fold_sub2=(_fs2-_fs1)/4.0
     assert ir_fold_sub2<=prof.ir_fold_sub2_8e and(_fs1-4*ir_fold_sub2)<=prof.pro_fold_sub2
  tw12_a,s12_a=0x7EA00,0x7E800
  tw_b12=pow(g,rng.randrange(1,q-1),q)
  for k4,is_neg in((1,False),(2,True),(3,True)):
   wc,sh=_shoup_pair(pow(tw_b12,k4,q),q,neg_sh=is_neg)
   emu.write_s64(tw12_a+16*(k4-1),wc);emu.write_s64(tw12_a+16*(k4-1)+8,sh)
  for i,sv in enumerate([q,mu,*_shoup_pair((-w4i_p)%q,q,False),*_shoup_pair((w3i_p-w3p)%q,q,False)]):emu.write_s64(s12_a+8*i,sv)
  i12_in=[[int(14.5*q) if l==0 else(-int(14.5*q) if l==1 else rng.randint(-int(14.5*q),int(14.5*q))) for l in range(8)] for _ in range(12)]
  for k in range(12):
   for l in range(8):emu.write_s64(buf_a+64*k+8*l,i12_in[k][l])
  run("_ntt60_v99_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[buf_a,1,s12_a,out_a,tw12_a],sp_mod=(p_idx%4)*16)
  for l in range(8):
   M12=[[(i12_in[(4*k3+3*k4)%12][l]*pow(tw_b12,k4,q))%q for k4 in range(4)] for k3 in range(3)]
   A4=[[sum(M12[k3][k4]*pow(w4i_p,(c4*k4)%4,q) for k4 in range(4))%q for c4 in range(4)] for k3 in range(3)]
   got12=[emu.read_u64(out_a+640*k+8*l) for k in range(12)]
   for uv in got12:
    i12_min_q=min(i12_min_q,uv/q);i12_max_q=max(i12_max_q,uv/q)
    assert 0.8*q<uv<35.5*q
   for c3 in range(3):
    for c4 in range(4):
     _gv=got12[(8*c3+9*c4)%12];_ev=(2*sum(A4[k3][c4]*pow(w3i_p,(c3*k3)%3,q) for k3 in range(3)))%q
     assert(((2*_gv)%q==_ev) if c3==0 else((-_gv)%q==_ev))
  if p_idx==0:
   _i12_1=run("_ntt60_v99_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[buf_a,1,s12_a,out_a,tw12_a])
   _i12_3=run("_ntt60_v99_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[buf_a,3,s12_a,out_a,tw12_a])
   ir_inv12=(_i12_3-_i12_1)/2.0
   assert ir_inv12<=prof.ir_inv12_crt10_96e and(_i12_1-ir_inv12)<=prof.pro_inv12
   for k in range(12):
    for l in range(8):emu.write_s64(buf_a+64*k+8*l,0)
   run("_ntt60_v99_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[buf_a,1,s12_a,out_a,tw12_a])
   for c3 in range(3):
    for c4 in range(4):
     for l in range(8):assert emu.read_u64(out_a+640*((8*c3+9*c4)%12)+8*l)==16*q
  for i,sv in enumerate([q,mu,*_shoup_pair(w4p,q,False),*_shoup_pair((w3i_p-w3p)%q,q,False)]):emu.write_s64(s12_a+8*i,sv)
  f12_in=[4*q-1 if(k&7)==0 else(-4*q+1 if(k&7)==1 else rng.randint(-4*q,4*q)) for k in range(192)]
  for k,v in enumerate(f12_in):emu.write_s64(buf_a+8*k,v)
  run("_ntt60_v100_18x_fwd12_1mul_bar4_bar048_soa8_ls64_asm",[buf_a,1,s12_a],sp_mod=(p_idx%4)*16)
  for sl in(0,4,8):assert max(abs(emu.read_s64(buf_a+64*sl+8*l))/q for l in range(8))<1.25
  for l in range(8):
   xe=[f12_in[8*j+l]%q for j in range(6)];xo=[f12_in[8*(6+j)+l]%q for j in range(6)]
   for k6 in range(6):
    r_ev=pow((q-w3p)%q,k6,q)
    assert(FWD12_SIGNS[2*k6]*emu.read_s64(buf_a+64*(2*k6)+8*l))%q==(2*sum(xe[j]*pow(r_ev,j,q) for j in range(6)))%q
    r_od=(w3i_p*w4i_p*r_ev)%q
    assert(FWD12_SIGNS[2*k6+1]*emu.read_s64(buf_a+64*(2*k6+1)+8*l))%q==(2*sum(xo[j]*pow(r_od,j,q) for j in range(6)))%q
  if p_idx==0:
   _f12_1=run("_ntt60_v100_18x_fwd12_1mul_bar4_bar048_soa8_ls64_asm",[buf_a,1,s12_a])
   _f12_3=run("_ntt60_v100_18x_fwd12_1mul_bar4_bar048_soa8_ls64_asm",[buf_a,3,s12_a])
   ir_fwd12=(_f12_3-_f12_1)/2.0
   assert ir_fwd12<=prof.ir_fwd12_96e and(_f12_1-ir_fwd12)<=prof.pro_fwd12
   assert prof.bo1_t_stage0_neg_frac>=Fraction(sum(1 for _sl in range(12) if _sl not in(0,4,8) and FWD12_SIGNS[_sl]<0),9)
  if p_idx==0 or(not quick and p_idx==9):
   _load_sp(spec_u4)
   in_u4=[rng.randint(-q,q) for _ in range(512)]
   for _spm in(0,16,32,48):
    for i,v in enumerate(in_u4):emu.write_s64(buf_a+8*i,v)
    run("_ntt60_v100_18x_r8_ct_untw_u4_ls64_asm",[buf_a,5,512,tw_a,spec_a,1],sp_mod=_spm)
    for blk in range(40):
     got8=[emu.read_s64(buf_a+8*(blk+64*l)) for l in range(8)]
     assert[(S_OUT[l]*v)%q for l,v in enumerate(got8)]==_py_r8_ct_ref([in_u4[blk+64*l] for l in range(8)],[1]*7,w8,q)
   for _nd in(2,3):
    for i,v in enumerate(in_u4):emu.write_s64(buf_a+8*i,v)
    run("_ntt60_v100_18x_r8_ct_untw_u4_ls64_asm",[buf_a,_nd,512,tw_a,spec_a,1],sp_mod=16)
    for blk in range(_nd*8):
     got8=[emu.read_s64(buf_a+8*(blk+64*l)) for l in range(8)]
     assert[(S_OUT[l]*v)%q for l,v in enumerate(got8)]==_py_r8_ct_ref([in_u4[blk+64*l] for l in range(8)],[1]*7,w8,q)
   _u4g2=[rng.randint(-q,q) for _ in range(512)]
   for i,v in enumerate(_u4g2):emu.write_s64(buf_a+8*i,v)
   run("_ntt60_v100_18x_r8_ct_untw_u4_ls64_asm",[buf_a,4,256,tw_a,spec_a,2],sp_mod=16)
   for gi in(0,1):
    for blk in range(32):
     assert[(S_OUT[l]*emu.read_s64(buf_a+8*(gi*256+blk+32*l)))%q for l in range(8)]==_py_r8_ct_ref([_u4g2[gi*256+blk+32*l] for l in range(8)],[1]*7,w8,q)
   _u4_1=run("_ntt60_v100_18x_r8_ct_untw_u4_ls64_asm",[buf_a,16,1024,tw_a,spec_a,1])
   _u4_2=run("_ntt60_v100_18x_r8_ct_untw_u4_ls64_asm",[buf_a,32,2048,tw_a,spec_a,1])
   ir_ct_untw=(_u4_2-_u4_1)/8.0
   assert ir_ct_untw<=prof.ir_r8_ct_untw_128e and(_u4_1-(_u4_2-_u4_1))<=prof.pro_r8_ct_untw
   out_b=0x240000
   _load_sp(spec_ct_p)
   bp_in=[[rng.randint(-4*q,4*q) for _ in range(8)] for _ in range(33)]
   bp_in[0][0]=4*q-1
   bp_tws=[[pow(g,rng.randrange(1,q-1),q) for _ in range(7)] for _ in range(33)]
   ct_neg_pn=[not ct_neg_p[0],not ct_neg_p[1],not ct_neg_p[2],*ct_neg_p[3:]]
   ct_neg_mn=[not ct_neg_m[0],not ct_neg_m[1],not ct_neg_m[2],*ct_neg_m[3:]]
   for gi in range(33):
    _sg=-1 if(gi&5)==4 else 1
    for k in range(8):emu.write_s64(buf_a+gi*64+8*k,_sg*bp_in[gi][k])
   for r_i in range(64):
    tw_r=bp_tws[r_i%33];_isn=(r_i&5)==4;_ns=ct_neg_pn if _isn else ct_neg_p
    for k in range(7):
     _wu=(-tw_r[k])%q if(_isn and k>=3) else tw_r[k]
     wc,sh=_shoup_pair(_wu,q,neg_sh=_ns[k])
     emu.write_s64(tw_a+r_i*112+16*k,wc);emu.write_s64(tw_a+r_i*112+16*k+8,sh)
   run("_ntt60_v100_18x_bp2b_nomov_bar_u16_ls64_asm",[buf_a,33,spec_a,tw_a],sp_mod=16)
   for gi in range(33):
    ref8=_py_r8_ct_ref(bp_in[gi],bp_tws[gi],w8,q)
    for k in range(8):
     gv=emu.read_s64(buf_a+gi*64+8*k);assert gv%q==ref8[k] and abs(gv)<5.8*q
   _bb1=run("_ntt60_v100_18x_bp2b_nomov_bar_u16_ls64_asm",[buf_a,16,spec_a,tw_a])
   _bb2=run("_ntt60_v100_18x_bp2b_nomov_bar_u16_ls64_asm",[buf_a,32,spec_a,tw_a])
   ir_bp2b_bar=(_bb2-_bb1)/2.0
   assert ir_bp2b_bar<=prof.ir_bp2b_bar_64e and(_bb1-2*ir_bp2b_bar)<=prof.pro_bp2b_bar
   for gi in range(33):
    _sg=-1 if(gi&5)==4 else 1
    for k in range(8):emu.write_s64(buf_a+gi*64+8*k,_sg*bp_in[gi][k])
   run("_ntt60_v102_18x_bp2b_sa_bar_u16_ls64_asm",[buf_a,33,spec_a,tw_a],sp_mod=16)
   for gi in range(33):
    ref8=_py_r8_ct_ref(bp_in[gi],bp_tws[gi],w8,q)
    for k in range(8):
     gv=emu.read_s64(buf_a+gi*64+8*k);assert(S_BP2B_SA[k]*gv)%q==ref8[k] and abs(gv)<5.8*q
   _bs1=run("_ntt60_v102_18x_bp2b_sa_bar_u16_ls64_asm",[buf_a,32,spec_a,tw_a])
   _bs2=run("_ntt60_v102_18x_bp2b_sa_bar_u16_ls64_asm",[buf_a,64,spec_a,tw_a])
   ir_bp2b_sa_bar=(_bs2-_bs1)/4.0
   assert ir_bp2b_sa_bar<=prof.ir_bp2b_sa_bar_64e and(_bs1-4*ir_bp2b_sa_bar)<=prof.pro_bp2b_sa_bar
   assert prof.ip2a_ct_stage0_neg_frac>=Fraction(sum(1 for _sg in S_R4 if _sg<0),4)
   assert prof.ip2a_ct_stage0_neg_frac>=Fraction(sum(1 for _sg in S_BP2B_SA if _sg<0),8)
   for gi in range(33):
    _sg=-1 if(gi&5)==4 else 1
    for k in range(8):emu.write_s64(buf_a+gi*64+8*k,_sg*bp_in[gi][k])
   run("_ntt60_v100_18x_bp2b_nomov_nobar_u16_ls64_asm",[buf_a,33,spec_a,tw_a],sp_mod=32)
   for gi in range(33):
    ref8=_py_r8_ct_ref(bp_in[gi],bp_tws[gi],w8,q)
    for k in range(8):assert(S_BP2B_SA[k]*emu.read_s64(buf_a+gi*64+8*k))%q==ref8[k]
   _bn1=run("_ntt60_v100_18x_bp2b_nomov_nobar_u16_ls64_asm",[buf_a,16,spec_a,tw_a])
   _bn2=run("_ntt60_v100_18x_bp2b_nomov_nobar_u16_ls64_asm",[buf_a,32,spec_a,tw_a])
   ir_bp2b_nobar=(_bn2-_bn1)/2.0
   assert ir_bp2b_nobar<=prof.ir_bp2b_nobar_64e and(_bn1-2*ir_bp2b_nobar)<=prof.pro_bp2b_nobar
   for gi in range(33):
    _sg=-1 if(gi&5)==4 else 1
    for k in range(8):emu.write_s64(buf_a+gi*64+8*k,_sg*bp_in[gi][k])
   for r_i in range(64):
    tw_r=bp_tws[r_i%33];_isn=(r_i&5)==4;_ns=ct_neg_mn if _isn else ct_neg_m
    for k in range(7):
     _wu=(-tw_r[k])%q if(_isn and k>=3) else tw_r[k]
     wc,sh=_shoup_pair(_wu,q,neg_sh=_ns[k])
     emu.write_s64(tw_a+r_i*112+16*k,wc);emu.write_s64(tw_a+r_i*112+16*k+8,sh)
   _load_sp([q,mu,*_shoup_pair(w4,q,True),*_shoup_pair((-w8p)%q,q,True),*_shoup_pair((-w8m)%q,q,True)])
   run("_ntt60_v100_18x_bp2b_nomov_nobar_m_u16_ls64_asm",[buf_a,33,spec_a,tw_a],sp_mod=48)
   for gi in range(33):
    ref8=_py_r8_ct_ref(bp_in[gi],bp_tws[gi],w8,q)
    for k in range(8):assert(S_BP2B_SA[k]*emu.read_s64(buf_a+gi*64+8*k))%q==ref8[k]
   _bm1=run("_ntt60_v100_18x_bp2b_nomov_nobar_m_u16_ls64_asm",[buf_a,16,spec_a,tw_a])
   _bm2=run("_ntt60_v100_18x_bp2b_nomov_nobar_m_u16_ls64_asm",[buf_a,32,spec_a,tw_a])
   ir_bp2b_nobar_m=(_bm2-_bm1)/2.0
   assert ir_bp2b_nobar_m<=prof.ir_bp2b_nobar_m_64e and(_bm1-2*ir_bp2b_nobar_m)<=prof.pro_bp2b_nobar
   spec_gs=[q,mu,*_shoup_pair(w4i,q,False),*_shoup_pair((-w8ip)%q,q,False),*_shoup_pair((-w8im)%q,q,False)]
   _load_sp(spec_gs)
   tw_gs_raw=[pow(tw_ct_raw[k],-1,q) for k in range(7)]
   for r_i in range(256):
    for k in range(7):
     wc,sh=_shoup_pair(tw_gs_raw[k],q,neg_sh=False)
     emu.write_s64(tw_a+r_i*128+16*k,wc);emu.write_s64(tw_a+r_i*128+16*k+8,sh)
   q_inv_pos=pow(q,-1,1 << 64)
   pw_a_buf,pw_b_buf=buf_a,buf_a+16384
   pw_A=[rng.randint(-4*q,4*q) for _ in range(512)];pw_B=[rng.randint(-4*q,4*q) for _ in range(512)]
   for idx_pw in range(512):
    emu.write_s64(pw_a_buf+8*idx_pw,pw_A[idx_pw]);emu.write_s64(pw_b_buf+8*idx_pw,pw_B[idx_pw])
   _pw1=run("_ntt60_v100_18x_pw_mont_ct_untw_tr8_u8_ls64_asm",[out_a,pw_a_buf,pw_b_buf,16,spec_a,q_inv_pos,64])
   _pw2=run("_ntt60_v100_18x_pw_mont_ct_untw_tr8_u8_ls64_asm",[out_a,pw_a_buf,pw_b_buf,32,spec_a,q_inv_pos,64])
   ir_pw_ct=(_pw2-_pw1)/4.0
   assert ir_pw_ct<=prof.ir_pw_mont_tr8_64e and(_pw1-(_pw2-_pw1))<=prof.pro_pw_mont
   r_inv_q=pow(1 << 64,-1,q)
   for sgn_pw in(1,-1):
    for idx_pw in range(192):emu.write_s64(pw_b_buf+8*idx_pw,sgn_pw*pw_B[idx_pw])
    for idx_z in range(256):emu.write_u64(out_a+8*idx_z,0x55AA55AA55AA55AA);emu.write_u64(out_b+8*idx_z,0x55AA55AA55AA55AA)
    run("_ntt60_v100_18x_pw_mont_ct_untw_tr8_u8_ls64_asm",[out_a,pw_a_buf,pw_b_buf,12,spec_a,q_inv_pos,64],sp_mod=16)
    run("_ntt60_v100_18x_pw_mont_ct_untw_tr8_u8_ls64_asm",[out_b,pw_a_buf,pw_b_buf,12,spec_a,q_inv_pos,256],sp_mod=32)
    for t_pw in range(3):
     for r_loc in range(8):
      r_pw=8*t_pw+r_loc
      vec_r=[(sgn_pw*pw_A[8*r_pw+k]*pw_B[8*r_pw+k]*r_inv_q)%q for k in range(8)]
      exp_r=_py_r8_gs_ref(vec_r,[1]*7,w8i,q)
      for k in range(8):
       v64=emu.read_s64(out_a+t_pw*512+k*64+r_loc*8)
       assert v64==emu.read_s64(out_b+k*256+r_pw*8) and(S_OUT[k]*v64)%q==exp_r[k] and abs(v64)<4.0*q
    run("_ntt60_v100_18x_pw_mont_ct_untw_tr8_u8_ls64_asm",[out_a,pw_a_buf,pw_b_buf,4,spec_a,q_inv_pos,64])
    run("_ntt60_v100_18x_pw_mont_ct_untw_tr8_u8_ls64_asm",[out_b,pw_a_buf,pw_b_buf,4,spec_a,q_inv_pos,128])
    for r_pw in range(8):
     vec_r=[(sgn_pw*pw_A[8*r_pw+k]*pw_B[8*r_pw+k]*r_inv_q)%q for k in range(8)]
     exp_r=_py_r8_gs_ref(vec_r,[1]*7,w8i,q)
     for k in range(8):
      v64=emu.read_s64(out_a+k*64+r_pw*8)
      assert v64==emu.read_s64(out_b+k*128+r_pw*8) and(S_OUT[k]*v64)%q==exp_r[k] and abs(v64)<4.0*q
   for idx_pw in range(192):emu.write_s64(pw_b_buf+8*idx_pw,pw_B[idx_pw])
   meta_f=0x7E400
   emu.write_u64(meta_f,q);emu.write_u64(meta_f+8,mu)
   va=[rng.randint(-7*q,7*q) for _ in range(160)];vb=[rng.randint(-7*q,7*q) for _ in range(160)]
   for k in range(160):emu.write_s64(buf_a+8*k,va[k]);emu.write_s64(buf_a+16384+8*k,vb[k])
   run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm",[out_a,buf_a,buf_a+16384,19,meta_f],sp_mod=16)
   for k in range(152):
    gv=emu.read_s64(out_a+8*k);assert gv%q==(va[k]+vb[k])%q and abs(gv)<1.25*q
   _fl1=run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm",[buf_a,buf_a,buf_a+16384,32,meta_f])
   _fl2=run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm",[buf_a,buf_a,buf_a+16384,96,meta_f])
   ir_fold_32e=(_fl2-_fl1)/16.0;ir_fold_surv=ir_fold_32e/4.0
   assert ir_fold_32e<=prof.ir_fold_surv_32e and(_fl1-8*ir_fold_32e)<=prof.pro_fold_surv
   assert run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm",[out_a,buf_a,buf_a+16384,0,meta_f])==2 and prof.ir_fold_skip_8e==0
   s6_a=0x7E100
   w3_d6=pow(w6,2,q);tw2_d6,tw4_d6=pow(w6,2,q),pow(w6,4,q)
   for i,sv in enumerate([q,mu,*_shoup_pair(w3_d6,q,False),*_shoup_pair(tw2_d6,q,False),*_shoup_pair(tw4_d6,q,False)]):emu.write_s64(s6_a+8*i,sv)
   d6_perm=[0,3,2,5,4,1];d3_jmaps=((0,1,2),(4,5,0),(2,3,4))
   d3_in=[4*q-(k+1) if(k&7)==0 else(-4*q+(k+1) if(k&7)==1 else rng.randint(-4*q,4*q)) for k in range(3*48)]
   for k,v in enumerate(d3_in):emu.write_s64(buf_a+8*k,v)
   run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm",[out_a,buf_a,192,1,s6_a])
   for sl in(0,2,4):assert max(abs(emu.read_s64(out_a+sl*192+8*k))/q for k in range(24))<1.18
   for sl in(1,3,5):assert max(abs(emu.read_s64(out_a+sl*192+8*k))/q for k in range(24))<11.25
   for k in range(24):
    x3=[d3_in[s*24+k]%q for s in range(3)];j0,j1,j2=d3_jmaps[k >> 3]
    for sl,kk in enumerate(d6_perm):
     exp_d3=(x3[0]*pow(w6,(kk*j0)%6,q)+x3[1]*pow(w6,(kk*j1)%6,q)+x3[2]*pow(w6,(kk*j2)%6,q))%q
     assert emu.read_s64(out_a+sl*192+8*k)%q==exp_d3
   _d31=run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm",[out_a,buf_a,192,1,s6_a])
   _d32=run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm",[out_a,buf_a,192*17,17,s6_a])
   ir_d6_3=(_d32-_d31)/16.0
   assert ir_d6_3<=prof.ir_dft6_3in_144e and(_d31-ir_d6_3)<=prof.pro_dft6_3in
   d4_in=[3*q-(k+1) if(k&7)==0 else(-3*q+(k+1) if(k&7)==1 else rng.randint(-3*q,3*q)) for k in range(4*16)]
   for k,v in enumerate(d4_in):emu.write_s64(buf_a+8*k,v)
   run("_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm",[out_a,buf_a,64,1,s6_a],sp_mod=32)
   for sl in(0,2,4):assert max(abs(emu.read_s64(out_a+sl*64+8*k))/q for k in range(8))<1.25
   for sl in(1,3,5):assert max(abs(emu.read_s64(out_a+sl*64+8*k))/q for k in range(8))<13.20
   d4_scales=[1,1,tw2_d6,tw2_d6,tw4_d6,tw4_d6]
   for k in range(8):
    x4=[d4_in[s*8+k]%q for s in range(4)]
    for sl,kk in enumerate(d6_perm):
     exp_d4=(d4_scales[sl]*sum(x4[j]*pow(w6,(kk*j)%6,q) for j in range(4)))%q
     assert emu.read_s64(out_a+sl*64+8*k)%q==exp_d4
   _d41=run("_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm",[out_a,buf_a,64,1,s6_a])
   _d42=run("_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm",[out_a,buf_a,64*17,17,s6_a])
   ir_d6_4=(_d42-_d41)/16.0
   assert ir_d6_4<=prof.ir_dft6_4in_48e and(_d41-ir_d6_4)<=prof.pro_dft6_4in
   if p_idx==0:
    w42_r4_ir=verify_w42_r4_ir_and_pro(emu,run,prof,q,mu,w4,spec_ct_p,buf_a,tw_a,spec_a)
    ctinv_cert=_verify_ct_inv_3d_and_tab3_moment(q,g)
    seam_cert=_verify_live_zero_f2_seams(emu,run,q,g)
    def _v80ci(sym:str,args:List[int],div:float)->float:
     r=run(sym,args);assert emu.last_ls64_ops==0;return r/div
    v80_checks=[
("_ntt60_w14_16x_r8_ct_nobar_madd_v80_asm",[buf_a,64,tw_a,spec_a,128],8.0,(v80p.ir_r8_ct_nobar_p_256e,v80p.ir_r8_ct_nobar_m_256e,v80p.ir_r8_ct_nobar_p_nv8_256e,v80p.ir_r8_ct_nobar_m_nv8_256e)),
("_ntt60_w13_6x_r8_ct_madd_v80_asm",[buf_a,64,tw_a,spec_a,128],8.0,(v80p.ir_r8_ct_bar_256e,v80p.ir_r8_ct_bar_nv8_256e)),
("_ntt60_w13_6x_r8_gs_madd_v80_asm",[buf_a,64,tw_a,spec_a,128,0],8.0,(v80p.ir_r8_gs_256e,v80p.ir_r8_gs_nv8_256e)),
("_ntt60_w14_16x_r8_ct_untw_nosub4_v80_asm",[buf_a,64,tw_a,spec_a,64],8.0,(v80p.ir_r8_ct_untw_128e,)),
("_ntt60_w14_16x_r8_gs_untw_bar_madd_v80_asm",[buf_a,64,tw_a,spec_a,64],8.0,(v80p.ir_r8_gs_untw_bar_128e,)),
("_ntt60_w14_16x_r8_ct_twl_tr8_nobar_madd_v80_asm",[out_a,buf_a,32,spec_a,tw_a,64],8.0,(v80p.ir_ct_tr8_nobar_64e,)),
("_ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm",[out_a,buf_a,32,spec_a,tw_a,64],8.0,(v80p.ir_bo2_3in_tr8_64e,)),
("_ntt60_w13_6x_bo2_bar_madd_v80_asm",[out_a,buf_a,32,spec_a,tw_a,64],8.0,(v80p.ir_bo2_3in_tr8_64e,v80p.ir_bo2_4in_tr8_64e)),
("_ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm",[out_a,buf_a,32,spec_a,tw_a,64],8.0,(v80p.ir_gs_tr8_64e,)),
("_ntt60_w11_pw_mont_gs_twl_tr8_v80_asm",[out_a,pw_a_buf,pw_b_buf,32,spec_a,tw_a,q_inv_pos,64],8.0,(v80p.ir_pw_mont_tr8_64e,)),
("_ntt60_w9_r8_gs_twl_sub4q_v80_asm",[buf_a,32,spec_a,tw_a],8.0,(v80p.ir_gs_twl_32e,)),
("_ntt60_w14_16x_bp2b_0bar_madd_v80_asm",[buf_a,64,spec_a,tw_a],8.0,(v80p.ir_bp2b_bar_64e,v80p.ir_bp2b_sa_bar_64e,v80p.ir_bp2b_nobar_64e,v80p.ir_bp2b_nobar_m_64e)),
("_ntt60_w14_16x_idft6_cyc_0bar_sub2q_v80_asm",[buf_a,32,256,spec_a],8.0,(v80p.ir_idft6_48e,v80p.ir_idft6_nobar_x0_48e)),
("_ntt60_w5_dft6_pruned_3in_v80_asm",[out_a,buf_a,192*32,32,s6_a],8.0,(v80p.ir_dft6_3in_144e,)),
("_ntt60_w5_dft6_pruned_4in_v80_asm",[out_a,buf_a,64*32,32,s6_a],8.0,(v80p.ir_dft6_4in_48e,)),
]
    for sym,args,div,lims in v80_checks:
     ci_ir=_v80ci(sym,args,div)
     for lim in lims:assert ci_ir<=lim,f"{sym}: CI {ci_ir:.2f} > {lim}"
    for i,mv in enumerate([q,mu,64,0,1000,2000]):emu.write_u64(meta_f+8*i,mv)
    assert _v80ci("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm",[out_a,buf_a,buf_a+16384,32,meta_f],8.0)<=v80p.ir_fold_surv_32e
    for i,mv in enumerate([q,mu,0,100,1000,2000]):emu.write_u64(meta_f+8*i,mv)
    assert _v80ci("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm",[out_a,buf_a,buf_a+16384,32,meta_f],32.0)<=v80p.ir_fold_skip_8e
    mhalf=(q-1)//2
    for i,sv in enumerate([q,mu,*_shoup_pair(w4p,q,False),*_shoup_pair(mhalf,q,True),*_shoup_pair((w3p-w3i_p)*mhalf,q,False)]):emu.write_s64(s12_a+8*i,sv)
    assert _v80ci("_ntt60_w10_fwd12_sd_out0bar_7x_v80_asm",[buf_a,64,s12_a],8.0)<=v80p.ir_fwd12_96e
    for i,sv in enumerate([q,mu,*_shoup_pair(w4i_p,q,False),*_shoup_pair(mhalf,q,True),*_shoup_pair((w3i_p-w3p)*mhalf,q,False)]):emu.write_s64(s12_a+8*i,sv)
    assert _v80ci("_ntt60_w15_16x_inv12_gt_crt10_aos80_v80_asm",[buf_a,64,s12_a,out_a],8.0)<=v80p.ir_inv12_crt10_96e
 assert max_ct_bar_q<4.5 and max_ct_nb_p_q<7.5 and max_ct_nb_m_q<7.5 and max_ub5_q<4.6 and max_ub7_q<4.6 and id6_max_q<7.0
 fuse_cert=verify_v100_fused_corners(emu,run,V76_CRT10_18X_C_LIST,qs)
 iv_cert=_verify_26stage_18x_intervals(qs)
 w42_iv_cert=verify_w42_hybrid_18x_intervals(qs,step_ct_untw_lanes,step_dft6_3in_bar024,step_dft6_4in_bar0,_AUDIT_IDFT6_ODD_UNREDUCED,_AUDIT_GS_Y0_NOBAR_B0,_AUDIT_DC_PAD_Q)
 return{
"fused_shoup_bf_proof":fuse_cert,
"w42_r4_and_r4x4_ir":w42_r4_ir,
"bp2b_nomov_bar_u16_64e_ir":round(ir_bp2b_bar,2),
"bp2b_sa_bar_u16_64e_ir":round(ir_bp2b_sa_bar,2),
"bp2b_nomov_nobar_u16_64e_ir":round(ir_bp2b_nobar,2),
"bp2b_nomov_nobar_m_u16_64e_ir":round(ir_bp2b_nobar_m,2),
"pw_mont_ct_untw_u8_64e_ir":round(ir_pw_ct,2),
"idft6_v95_nolsl_bar2_s4_96e_ir":round(ir_idft6,2),
"idft6_v95_nolsl_nobar_x0_s4_96e_ir":round(ir_idft6_nb,2),
"fold_sub2_surv_u4_8e_ir":round(ir_fold_sub2,2),
"idft6_tw8_live_max_q":round(id6_max_q,3),
"dft6_3in_bar024_144e_ir":round(ir_d6_3,2),
"dft6_4in_bar0_48e_ir":round(ir_d6_4,2),
"fold_mask_surv_8e_ir":round(ir_fold_surv,2),
"fwd12_1mul_bar4_96e_ir":round(ir_fwd12,2),
"inv12_1mul_tw_96e_ir":round(ir_inv12,2),
"inv12_1mul_live_u64_q":[round(i12_min_q,2),round(i12_max_q,2)],
"ct_inv_and_tab3_proof":ctinv_cert,
"zero_f2_live_seams":seam_cert,
"r8_ct_bar_64e_ir":round(ir_r8_ct_bar/4.0,2),
"r8_ct_bar_nv8_64e_ir":round(ir_r8_ct_bar_nv8/4.0,2),
"r8_ct_nobar_p_64e_ir":round(ir_r8_ct_nb_p/4.0,2),
"r8_ct_nobar_p_nv8_64e_ir":round(ir_r8_ct_nb_p_nv8/4.0,2),
"r8_ct_nobar_m_64e_ir":round(ir_r8_ct_nb_m/4.0,2),
"r8_ct_nobar_m_nv8_64e_ir":round(ir_r8_ct_nb_m_nv8/4.0,2),
"r8_ct_nobar_exit_64e_ir":round(ir_r8_ct_nb_exit/4.0,2),
"r8_ct_bar_exit_64e_ir":round(ir_r8_ct_bar_exit/4.0,2),
"r8_ct_untw_128e_ir":round(ir_ct_untw,2),
"r8_ct_untw_bar5_256e_ir":round(ir_ub5,2),
"r8_ct_untw_bar7_256e_ir":round(ir_ub7,2),
"r8_max_q":{
"ct_bar":round(max_ct_bar_q,3),
"ct_nobar_p":round(max_ct_nb_p_q,3),
"ct_nobar_m":round(max_ct_nb_m_q,3),
"ct_untw_bar5":round(max_ub5_q,3),
"ct_untw_bar7":round(max_ub7_q,3),
},
"interval_proof_26stage_18x":iv_cert,
"interval_proof_w42_hybrid_18x":w42_iv_cert,
}
verify_v99_ntt_suite=verify_v100_ntt_suite
verify_v98_ntt_suite=verify_v100_ntt_suite
verify_v97_ntt_suite=verify_v100_ntt_suite
verify_v96_ntt_suite=verify_v100_ntt_suite
verify_v95_ntt_suite=verify_v100_ntt_suite
verify_v94_ntt_suite=verify_v100_ntt_suite
verify_v81_ntt_suite=verify_v100_ntt_suite
