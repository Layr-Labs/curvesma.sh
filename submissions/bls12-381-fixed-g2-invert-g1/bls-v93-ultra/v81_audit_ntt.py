"""18x NTT/DFT live emulator, zero-F2 seams & 26-stage smulh-floor prover for bls-v93-ultra (Author: odinfree)."""
from __future__ import annotations
import math
import random
from typing import Dict,List,Tuple
from arm64_emu import ScalarArm64Emu
from ledger import PRIMARY_PROF,V80_PROF
from ledger_prob import HEADLINE_CRT_STEP,V76_18X_PRIME_SCHEDS,V76_CRT10_18X_C_LIST
MASK64=(1 << 64)-1
def exact_round_div(num:int,den:int)->int:
 return(num+(den >> 1))//den
def center_mod(x:int,q:int)->int:
 r=x%q
 return r-q if r>(q >> 1) else r
def _shoup_pair(w:int,q:int,neg_sh:bool=False)->Tuple[int,int]:
 wc=center_mod(w,q)
 sh=exact_round_div(wc << 64,q) if wc>=0 else -exact_round_div((-wc)<< 64,q)
 return wc,(-sh if neg_sh else sh)
def _find_g(c:int,q:int)->int:
 pf=sorted({2,3}|{df for df in range(2,550) if c%df==0})
 return next(x for x in range(2,500) if all(pow(x,(q-1)//f,q)!=1 for f in pf))
def _py_r8_ct_ref(vec8:List[int],tw7:List[int],w8:int,q:int)->List[int]:
 tw_nat=[1,tw7[3],tw7[1],tw7[5],tw7[0],tw7[4],tw7[2],tw7[6]]
 r=[(vec8[k]*tw_nat[k])%q for k in range(8)]
 return[sum(r[k]*pow(w8,(j*k)%8,q) for k in range(8))%q for j in range(8)]
def _py_r8_gs_ref(vec8:List[int],tw7:List[int],w8i:int,q:int)->List[int]:
 y=[sum(vec8[k]*pow(w8i,(j*k)%8,q) for k in range(8))%q for j in range(8)]
 tw_nat=[1,tw7[3],tw7[1],tw7[5],tw7[0],tw7[4],tw7[2],tw7[6]]
 return[(y[j]*tw_nat[j])%q for j in range(8)]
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
     Vd[(256*c3+513*(o2+8*o1+64*c4))%Ld]=(
2*sum(A4[k3][c4]*pow(W3i,(c3*k3)%3,q) for k3 in range(3))*inv2Ld
)%q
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
 def _r8_gs_st(arr,m,ws,w8_tab):
  M_l=len(arr);out=[0]*M_l
  tw_m=[1]*m
  for j in range(1,m):tw_m[j]=(tw_m[j-1]*ws)%q
  for blk in range(0,M_l,8*m):
   for j in range(m):
    v0,v1,v2,v3,v4,v5,v6,v7=(arr[blk+j+k*m] for k in range(8))
    b_tw=tw_m[j];bp=1
    for u in range(8):
     w_r=w8_tab[u]
     yv=(v0+v1*w_r[1]+v2*w_r[2]+v3*w_r[3]+v4*w_r[4]+v5*w_r[5]+v6*w_r[6]+v7*w_r[7])%q
     out[blk+j+u*m]=(yv*bp)%q
     bp=(bp*b_tw)%q
  return out
 for M_chk,nd_chk,n_spot in((64,2,64),(4096,4,16)):
  wMc=pow(g,(q-1)//M_chk,q);wMci=pow(wMc,-1,q);w8c=pow(wMc,M_chk//8,q);w8ci=pow(wMci,M_chk//8,q)
  w8c_tab=[[pow(w8c,(u*k)%8,q) for k in range(8)] for u in range(8)]
  w8ci_tab=[[pow(w8ci,(u*k)%8,q) for k in range(8)] for u in range(8)]
  a_c=pow(g,(q-1)//(64*M_chk)*13,q)
  a_pows=[1]*(2*M_chk)
  for e_i in range(1,2*M_chk):a_pows[e_i]=(a_pows[e_i-1]*a_c)%q
  xc=[rng.randrange(q) for _ in range(M_chk)];yc=[rng.randrange(q) for _ in range(M_chk)]
  def _ct_f(v):
   cur=[v[br8(i,nd_chk)] for i in range(M_chk)]
   for s in range(nd_chk):
    m=1 <<(3*s);ast=pow(a_c,1 <<(3*(nd_chk-1-s)),q);ws=pow(wMc,M_chk//(8*m),q)
    tw_m=[ast]*m
    for j in range(1,m):tw_m[j]=(tw_m[j-1]*ws)%q
    out=[0]*M_chk
    for blk in range(0,M_chk,8*m):
     for j in range(m):
      bt=tw_m[j];bp=1;rr=[0]*8
      for k in range(8):
       rr[k]=(cur[blk+j+k*m]*bp)%q
       bp=(bp*bt)%q
      r0,r1,r2,r3,r4,r5,r6,r7=rr
      for u in range(8):
       w_r=w8c_tab[u]
       out[blk+j+u*m]=(r0+r1*w_r[1]+r2*w_r[2]+r3*w_r[3]+r4*w_r[4]+r5*w_r[5]+r6*w_r[6]+r7*w_r[7])%q
    cur=out
   return cur
  XA_c,XB_c=_ct_f(xc),_ct_f(yc)
  cur_g=[(XA_c[i]*XB_c[i])%q for i in range(M_chk)]
  for s in range(nd_chk-1,-1,-1):
   m=1 <<(3*s)
   cur_g=_r8_gs_st(cur_g,m,1 if s==0 else pow(wMci,M_chk//(8*m),q),w8ci_tab)
  Z_c=[cur_g[br8(i,nd_chk)] for i in range(M_chk)]
  invMc=pow(M_chk,-1,q)
  step_sp=max(1,M_chk//n_spot)
  for idx in range(0,M_chk,step_sp):
   ref=sum(xc[j]*yc[(idx-j)%M_chk]*a_pows[j+((idx-j)%M_chk)] for j in range(M_chk))%q
   assert(Z_c[idx]*invMc)%q==ref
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
 _br=[br8(i,3) for i in range(512)]
 _p512_cnt=0
 for _c512 in V76_CRT10_18X_C_LIST:
  _q512=_c512*HEADLINE_CRT_STEP+1;_g512=_find_g(_c512,_q512)
  _w512=pow(_g512,(_q512-1)//512,_q512);_wi512=pow(_w512,-1,_q512);_w8f=pow(_w512,64,_q512);_w8i=pow(_wi512,64,_q512)
  _wf=[[pow(_w8f,r*cc,_q512) for cc in range(8)] for r in range(8)]
  _wi=[[pow(_w8i,r*cc,_q512) for cc in range(8)] for r in range(8)]
  _u5=[rng.randrange(_q512) for _ in range(512)];_t5=[rng.randrange(_q512) for _ in range(512)]
  _U5=[_u5[_br[i]] for i in range(512)];_T5=[_t5[_br[i]] for i in range(512)]
  for _k in range(3):
   _st=1<<(3*_k);_m=_st*8;_wm=pow(_w512,512//_m,_q512)
   _tws=[[pow(_wm,_j*r,_q512) for r in range(8)] for _j in range(_st)]
   for _arr in (_U5,_T5):
    for _i in range(0,512,_m):
     for _j in range(_st):
      _tw=_tws[_j];_v=[(_arr[_i+_j+r*_st]*_tw[r])%_q512 for r in range(8)]
      for r in range(8):
       _row=_wf[r];_arr[_i+_j+r*_st]=sum(_v[cc]*_row[cc] for cc in range(8))%_q512
  _P5=[(_U5[i]*_T5[i])%_q512 for i in range(512)]
  for _k in range(3):
   _st=1<<(3*_k);_m=_st*8;_wm=pow(_wi512,512//_m,_q512)
   _tws=[[pow(_wm,_j*r,_q512) for r in range(8)] for _j in range(_st)]
   for _i in range(0,512,_m):
    for _j in range(_st):
     _tw=_tws[_j];_ix=[_br[_i+_j+r*_st] for r in range(8)];_v=[(_P5[_ix[r]]*_tw[r])%_q512 for r in range(8)]
     for r in range(8):
      _row=_wi[r];_P5[_ix[r]]=sum(_v[cc]*_row[cc] for cc in range(8))%_q512
  _inv512=pow(512,-1,_q512)
  for _idx in range(0,512,64):
   _ref=sum(_u5[j]*_t5[(_idx-j)%512] for j in range(512))%_q512
   assert (_P5[_br[_idx]]*_inv512)%_q512==_ref,f"ALL-CT ip2b 512-pt cyclic conv mismatch c={_c512}!"
  _p512_cnt+=1
 assert _p512_cnt==len(V76_CRT10_18X_C_LIST)==10
 return{"ct_inv_768_bitexact":True,"allct_3072_bitexact":True,"allct_ip2b_512pt_conv_ok":True,"allct_ip2b_512pt_primes_checked":_p512_cnt,"tab3_boxnorm_4th_moment_ok":True}
_AUDIT_IDFT6_ODD_UNREDUCED=False
_AUDIT_GS_Y0_NOBAR_B0=False
_AUDIT_DC_PAD_Q=0.5
def _verify_26stage_18x_intervals(qs:List[int])->Dict:
 assert len(qs)==len(V76_18X_PRIME_SCHEDS)==10
 def add_iv(a,b):return(a[0]+b[0],a[1]+b[1])
 def sub_iv(a,b):return(a[0]-b[1],a[1]-b[0])
 def neg_iv(a):return(-a[1],-a[0])
 def mul2_iv(a):return(2.0*a[0],2.0*a[1])
 def union_iv(*ivs):return(min(x[0] for x in ivs),max(x[1] for x in ivs))
 def mx_iv(*ivs):return max(max(abs(x[0]),abs(x[1])) for x in ivs)
 def bar_pos(a,qv):
  mu=exact_round_div(1 << 64,qv)
  e=mx_iv(a)*(abs(mu*qv-(1 << 64))/(1 << 64))
  return(-e,1.0+e)
 def bar_neg(a,qv):
  mu=exact_round_div(1 << 64,qv)
  e=mx_iv(a)*(abs(mu*qv-(1 << 64))/(1 << 64))
  return(-1.0-e,e)
 def shoup_iv(a,H,is_madd:bool):
  e=mx_iv(a)/(4.0*H)
  return(-1.0-e,e) if is_madd else(-e,1.0+e)
 def _r8_bf(H,r0,r1,r2,r3,r4,r5,r6,r7,mb2,mv1,mtp,mtm):
  a0,b0=add_iv(r0,r4),sub_iv(r0,r4);a2,b2=add_iv(r2,r6),sub_iv(r2,r6)
  b2w=shoup_iv(b2,H,mb2);u0,u1=add_iv(a0,a2),sub_iv(a0,a2)
  a1,b1=add_iv(r1,r5),sub_iv(r1,r5);a3,b3=add_iv(r3,r7),sub_iv(r3,r7)
  v0,v1=add_iv(a1,a3),sub_iv(a1,a3);v1w=shoup_iv(v1,H,mv1)
  y0,y4=add_iv(u0,v0),sub_iv(u0,v0);y2,y6=add_iv(u1,v1w),sub_iv(u1,v1w)
  e0,e1=add_iv(b0,b2w),sub_iv(b0,b2w);dp,dm=add_iv(b1,b3),sub_iv(b1,b3)
  tp,tm=shoup_iv(dp,H,mtp),shoup_iv(dm,H,mtm);d2,d3=add_iv(tp,tm),sub_iv(tp,tm)
  y1,y5=add_iv(e0,d2),sub_iv(e0,d2);y3,y7=add_iv(e1,d3),sub_iv(e1,d3)
  return mx_iv(r0,a0,b0,a2,b2,b2w,u0,u1,a1,b1,a3,b3,v0,v1,v1w,y0,y4,y2,y6,e0,e1,dp,dm,tp,tm,d2,d3,y1,y5,y3,y7),(y0,y1,y2,y3,y4,y5,y6,y7)
 def step_ct_lanes(qv,H,in_iv,bar_r0:bool,pol:int):
  r0=bar_pos(in_iv,qv) if bar_r0 else in_iv
  sp,sn=shoup_iv(in_iv,H,False),shoup_iv(in_iv,H,True)
  if pol==1:
   pk,ys=_r8_bf(H,r0,sp,sp,sp,sn,sn,sn,sn,True,True,False,False)
  else:
   pk,ys=_r8_bf(H,r0,sn,sn,sn,sp,sp,sp,sp,False,False,True,True)
  return max(mx_iv(in_iv),pk),ys
 def step_ct_f26_lanes(qv,H,in_iv,bar_r0:bool,pol:int):
  r0=bar_pos(in_iv,qv) if bar_r0 else in_iv
  sp,sn=shoup_iv(in_iv,H,False),shoup_iv(in_iv,H,True)
  if pol==1:
   r4=sn;t6=sn;s26,d26=add_iv(in_iv,t6),sub_iv(in_iv,t6)
   a2=shoup_iv(s26,H,False);b2w=shoup_iv(d26,H,True)
   r1,r3,r5,r7=sp,sp,sn,sn;mv1,mtp,mtm=True,False,False
  else:
   r4=sp;t6=sp;s26,d26=add_iv(in_iv,t6),sub_iv(in_iv,t6)
   a2=shoup_iv(s26,H,True);b2w=shoup_iv(d26,H,False)
   r1,r3,r5,r7=sn,sn,sp,sp;mv1,mtp,mtm=False,True,True
  a0,b0=add_iv(r0,r4),sub_iv(r0,r4);u0,u1=add_iv(a0,a2),sub_iv(a0,a2)
  a1,b1=add_iv(r1,r5),sub_iv(r1,r5);a3,b3=add_iv(r3,r7),sub_iv(r3,r7)
  v0,v1=add_iv(a1,a3),sub_iv(a1,a3);v1w=shoup_iv(v1,H,mv1)
  y0,y4=add_iv(u0,v0),sub_iv(u0,v0);y2,y6=add_iv(u1,v1w),sub_iv(u1,v1w)
  e0,e1=add_iv(b0,b2w),sub_iv(b0,b2w);dp,dm=add_iv(b1,b3),sub_iv(b1,b3)
  tp,tm=shoup_iv(dp,H,mtp),shoup_iv(dm,H,mtm);d2,d3=add_iv(tp,tm),sub_iv(tp,tm)
  y1,y5=add_iv(e0,d2),sub_iv(e0,d2);y3,y7=add_iv(e1,d3),sub_iv(e1,d3)
  pk=mx_iv(in_iv,r0,r4,t6,s26,d26,a0,b0,a2,b2w,u0,u1,a1,b1,a3,b3,v0,v1,v1w,y0,y4,y2,y6,e0,e1,dp,dm,tp,tm,d2,d3,y1,y5,y3,y7)
  return pk,(y0,y1,y2,y3,y4,y5,y6,y7)
 def step_ct_f26(qv,H,in_iv,bar_r0:bool,pol:int):
  pk,ys=step_ct_f26_lanes(qv,H,in_iv,bar_r0,pol)
  return pk,union_iv(*ys)
 def step_ct_f26o(qv,H,in_iv,bar_r0:bool):
  m_w4,m_w2,m_jw2,m_w6,m_w1,m_jw1,m_c1,m_c2=(1,0,1,0,1,0,0,0) if bar_r0 else (0,0,0,1,1,0,0,0)
  r0=bar_pos(in_iv,qv) if bar_r0 else in_iv
  t4=shoup_iv(in_iv,H,bool(m_w4));t6=shoup_iv(in_iv,H,bool(m_w4));u5=shoup_iv(in_iv,H,bool(m_w4))
  u3=shoup_iv(in_iv,H,bool(m_w2));u7=shoup_iv(in_iv,H,bool(m_w6))
  s26,d26=add_iv(in_iv,t6),sub_iv(in_iv,t6)
  a2=shoup_iv(s26,H,bool(m_w2));b2w=shoup_iv(d26,H,bool(m_jw2))
  a0,b0=add_iv(r0,t4),sub_iv(r0,t4);u0,u1=add_iv(a0,a2),sub_iv(a0,a2);e0,e1=add_iv(b0,b2w),sub_iv(b0,b2w)
  a1p,b1p=add_iv(in_iv,u5),sub_iv(in_iv,u5);a3p,b3p=add_iv(u3,u7),sub_iv(u3,u7)
  v0p,v1p=add_iv(a1p,a3p),sub_iv(a1p,a3p);dpp,dmp=add_iv(b1p,b3p),sub_iv(b1p,b3p)
  v0=shoup_iv(v0p,H,bool(m_w1));v1w=shoup_iv(v1p,H,bool(m_jw1))
  tp=shoup_iv(dpp,H,bool(m_c1));tm=shoup_iv(dmp,H,bool(m_c2))
  d2,d3=add_iv(tp,tm),sub_iv(tp,tm)
  y0,y4=add_iv(u0,v0),sub_iv(u0,v0);y2,y6=add_iv(u1,v1w),sub_iv(u1,v1w)
  y1,y5=add_iv(e0,d2),sub_iv(e0,d2);y3,y7=add_iv(e1,d3),sub_iv(e1,d3)
  pk=mx_iv(in_iv,r0,t4,t6,u5,u3,u7,s26,d26,a0,b0,a2,b2w,u0,u1,e0,e1,a1p,b1p,a3p,b3p,v0p,v1p,dpp,dmp,v0,v1w,tp,tm,d2,d3,y0,y4,y2,y6,y1,y5,y3,y7)
  return pk,union_iv(y0,y1,y2,y3,y4,y5,y6,y7)
 def step_ct(qv,H,in_iv,bar_r0:bool,pol:int):
  return step_ct_f26(qv,H,in_iv,bar_r0,pol)
 def step_bo2_3in(qv,H,in_iv):
  return step_ct_f26_lanes(qv,H,in_iv,True,1)
 def step_bo2_4in(qv,H,in_iv):
  pk,ys=step_ct_f26_lanes(qv,H,in_iv,True,1)
  y0,y1,y2,y3,y4,y5,y6,y7=ys
  ys_out=(
bar_pos(y0,qv),(y1[0]-1.0,y1[1]-1.0),y2,(y3[0]-1.0,y3[1]-1.0),
bar_pos(y4,qv),y5,y6,(y7[0]-1.0,y7[1]-1.0),
)
  return max(pk,mx_iv(*ys_out)),ys_out
 def step_dft6_3in_bar024(qv,H,a_iv):
  s02=add_iv(a_iv,a_iv);d02=sub_iv(a_iv,a_iv)
  t2=shoup_iv(a_iv,H,False);e2=sub_iv(d02,t2);e1=add_iv(a_iv,t2)
  y0_raw=add_iv(s02,a_iv);y0=bar_pos(y0_raw,qv);y1=sub_iv(y0,mul2_iv(a_iv))
  neg_a1=neg_iv(a_iv);t1=shoup_iv(a_iv,H,False);o1=sub_iv(neg_a1,t1)
  u4=add_iv(e1,o1);u5=sub_iv(e1,o1);y4=bar_pos(u4,qv);y5=u5
  u2=add_iv(e2,t1);u3=sub_iv(e2,t1);y2=bar_pos(u2,qv);y3=u3
  tw_c2=shoup_iv(d02,H,False);e1_c2=sub_iv(tw_c2,a_iv)
  e2_tmp=add_iv(a_iv,tw_c2);e2_c2=neg_iv(e2_tmp)
  u2_c2=add_iv(e1_c2,a_iv);y2_c2=bar_pos(u2_c2,qv);y3_c2=sub_iv(y2_c2,mul2_iv(a_iv))
  u4_c2=add_iv(e2_c2,a_iv);y4_c2=bar_pos(u4_c2,qv);y5_c2=sub_iv(y4_c2,mul2_iv(a_iv))
  pk=mx_iv(
a_iv,mul2_iv(a_iv),s02,d02,t2,e2,e1,y0_raw,y0,y1,
neg_a1,t1,mul2_iv(t1),o1,mul2_iv(o1),u4,u5,y4,y5,u2,u3,y2,y3,
tw_c2,e1_c2,e2_tmp,e2_c2,u2_c2,y2_c2,y3_c2,u4_c2,y4_c2,y5_c2,
)
  return pk,union_iv(y0,y2,y4,y2_c2,y4_c2),union_iv(y1,y3,y5,y3_c2,y5_c2)
 def step_dft6_4in_bar024(qv,H,a_iv):
  s02=add_iv(a_iv,a_iv);d02=sub_iv(a_iv,a_iv)
  t2=shoup_iv(a_iv,H,False);e2=sub_iv(d02,t2);e1=add_iv(a_iv,t2)
  s13=add_iv(a_iv,a_iv);d31=sub_iv(a_iv,a_iv)
  t1=shoup_iv(a_iv,H,False);o1=sub_iv(d31,t1)
  u4=add_iv(e1,o1);u5=sub_iv(e1,o1)
  u4w=shoup_iv(u4,H,False);u5w=shoup_iv(u5,H,False)
  y4=bar_pos(u4w,qv);y5=u5w
  o2=add_iv(a_iv,t1);u2=add_iv(e2,o2);u3=sub_iv(e2,o2)
  u2w=shoup_iv(u2,H,False);u3w=shoup_iv(u3,H,False)
  y2=bar_pos(u2w,qv);y3=u3w
  u0=add_iv(s02,s13);y1=sub_iv(s02,s13);y0=bar_pos(u0,qv)
  pk=mx_iv(
a_iv,mul2_iv(a_iv),s02,d02,t2,e2,e1,s13,mul2_iv(s13),d31,t1,o1,mul2_iv(o1),
u4,u5,u4w,u5w,y4,y5,o2,mul2_iv(o2),u2,u3,u2w,u3w,y2,y3,u0,y1,y0,
)
  return pk,union_iv(y0,y2,y4),union_iv(y1,y3,y5)
 def _r8_untw_body(H,r):
  pk,ys=_r8_bf(H,r,r,r,r,r,r,r,r,False,False,False,False)
  return max(mx_iv(r),pk),ys
 def step_ct_untw(qv,H,in_iv):
  pk,ys=_r8_untw_body(H,in_iv)
  return pk,union_iv(*ys)
 def step_gs(qv,H,in_iv):
  pk,ys=_r8_untw_body(H,in_iv)
  y0o=ys[0] if _AUDIT_GS_Y0_NOBAR_B0 else bar_pos(ys[0],qv)
  return pk,union_iv(y0o,shoup_iv(union_iv(*ys[1:]),H,False))
 def run_tags(qv,H,iv,tags,wp_cur):
  for tag in tags:
   if tag=="ct_untw":
    pk,iv=step_ct_untw(qv,H,iv)
   elif tag in("ct_bar","r8_ct_bar","r8_m32_b"):
    pk,iv=step_ct_f26o(qv,H,iv,True)
   elif tag in("ct_nb_p","r8_ct_nobar","r8_m32_p"):
    pk,iv=step_ct_f26o(qv,H,iv,False)
   elif tag in("bp2b","bo2_bar"):
    pk,iv=step_ct_f26(qv,H,iv,True,1)
   elif tag in("bp2b_nobar","ct_tr8_nobar"):
    pk,iv=step_ct_f26(qv,H,iv,False,1)
   elif tag in("ct_nb_m","bp2b_nobar_m","r8_ct_nobar_m","r8_m32_m"):
    pk,iv=step_ct_f26(qv,H,iv,False,-1)
   else:
    raise AssertionError(f"Unknown stage tag: {tag!r}")
   wp_cur=max(wp_cur,pk)
  return wp_cur,iv
 min_margin=1e9
 worst_pk=worst_f12_pk=worst_d6_od_pk=worst_pw_pk=worst_id6_pk=worst_fold_pk=0.0
 inv12_lo_min=1e9
 inv12_hi_max=0.0
 inv12_hi_margin_min=1e9
 for idx,(c,qv,sc) in enumerate(zip(V76_CRT10_18X_C_LIST,qs,V76_18X_PRIME_SCHEDS)):
  assert sc["c"]==c and qv==c*HEADLINE_CRT_STEP+1
  H=((1 << 63)-1)/qv
  wp=0.0
  iv_cmq=bar_pos((0.0,8.0),qv)
  c0=add_iv(iv_cmq,iv_cmq);c2=sub_iv(iv_cmq,iv_cmq)
  sw4=shoup_iv((0.0,8.0),H,False)
  c1_p,c1_m=add_iv(iv_cmq,sw4),sub_iv(iv_cmq,sw4)
  c13=union_iv(c1_p,c1_m)
  pk_f12=mx_iv((0.0,8.0),iv_cmq,c0,c2,sw4,c1_p,c1_m)
  s0=add_iv(c0,c0);d0=sub_iv(c0,c0);w0=shoup_iv(d0,H,False)
  r0_2=add_iv(c0,c0);s0_2=add_iv(s0,s0);y0_0=add_iv(r0_2,s0_2)
  m0=sub_iv(r0_2,s0);y1_0,y2_0=add_iv(m0,w0),sub_iv(m0,w0)
  pk_f12=max(pk_f12,mx_iv(s0,d0,w0,r0_2,s0_2,y0_0,m0,y1_0,y2_0))
  iv_u=union_iv(bar_pos(y0_0,qv),bar_pos(y1_0,qv),bar_pos(y2_0,qv))
  t_outs=[]
  for ci in(c2,c13):
   si=add_iv(ci,ci);di=sub_iv(ci,ci);wi=shoup_iv(di,H,False)
   r0i_2=add_iv(ci,ci);si_2=add_iv(si,si);y0i=add_iv(r0i_2,si_2)
   mi=sub_iv(r0i_2,si);y1i,y2i=add_iv(mi,wi),sub_iv(mi,wi)
   pk_f12=max(pk_f12,mx_iv(si,di,wi,r0i_2,si_2,y0i,mi,y1i,y2i))
   t_outs.extend([y0i,y1i,y2i])
  iv_t=union_iv(*t_outs)
  wp=max(wp,pk_f12);worst_f12_pk=max(worst_f12_pk,pk_f12)
  wp,iv_u=run_tags(qv,H,iv_u,sc["bo1_u"]+(sc["bo1_u_bot"],)+sc["bo2_u"],wp)
  wp,iv_t=run_tags(qv,H,iv_t,sc["bo1_t"]+(sc["bo1_t_bot"],)+sc["bo2_t"],wp)
  iv_bo2_in=union_iv(iv_u,iv_t)
  pk_b3,ys3=step_bo2_3in(qv,H,iv_bo2_in)
  pk_b4,ys4=step_bo2_4in(qv,H,iv_bo2_in)
  pk_d3,ev3,od3=step_dft6_3in_bar024(qv,H,union_iv(*ys3))
  pk_d4,ev4,od4=step_dft6_4in_bar024(qv,H,union_iv(*ys4))
  wp=max(wp,pk_b3,pk_b4,pk_d3,pk_d4)
  iv_pu=union_iv(ev3,ev4);iv_pt=union_iv(od3,od4)
  worst_d6_od_pk=max(worst_d6_od_pk,mx_iv(iv_pt))
  wp,iv_pu=run_tags(qv,H,iv_pu,sc["bp1_u"]+(sc["bp1_u_bot"],)+sc["bp2a_u"]+(sc["bp2a_u_bot"],)+sc["bp2b_u"]+(sc["bp2b_u_bot"],),wp)
  wp,iv_pt=run_tags(qv,H,iv_pt,sc["bp1_t"]+(sc["bp1_t_bot"],)+sc["bp2a_t"]+(sc["bp2a_t_bot"],)+sc["bp2b_t"]+(sc["bp2b_t_bot"],),wp)
  ex_mx=max(mx_iv(iv_pu),mx_iv(iv_pt))
  pw_out=(ex_mx*ex_mx)/(2.0*H)+0.5
  pw_in=max(pw_out,_AUDIT_DC_PAD_Q)
  pk_pw,iv_g=step_ct_untw(qv,H,(-pw_in,pw_in))
  worst_pw_pk=max(worst_pw_pk,pk_pw);wp=max(wp,pk_pw)
  wp,iv_g=run_tags(qv,H,iv_g,sc["ip2b"]+(sc["ip2b_bot"],),wp)
  wp,iv_ct=run_tags(qv,H,iv_g,sc["ip2a_ct"]+(sc["ip2a_ct_bot"],)+sc["ip1_ct"]+(sc["ip1_ct_bot"],),wp)
  s_e=add_iv(iv_ct,iv_ct);d_e=sub_iv(iv_ct,iv_ct)
  sb_e=bar_pos(s_e,qv);x0b_e=bar_neg(iv_ct,qv)
  dw_e=shoup_iv(d_e,H,False)
  e0=add_iv(x0b_e,sb_e)
  t0_e=sub_iv(sb_e,add_iv(x0b_e,x0b_e))
  e1,e2=add_iv(t0_e,dw_e),sub_iv(t0_e,dw_e)
  pk_i0=mx_iv(s_e,d_e,sb_e,x0b_e,dw_e,e0,t0_e,e1,e2)
  s_o=add_iv(iv_ct,iv_ct);d_o=sub_iv(iv_ct,iv_ct)
  if _AUDIT_IDFT6_ODD_UNREDUCED:
   sb_o,x0b_o,dw_o=s_o,iv_ct,d_o
  else:
   sb_o=shoup_iv(s_o,H,False);x0b_o=shoup_iv(iv_ct,H,False)
   dw_o=shoup_iv(d_o,H,False)
  o0=add_iv(x0b_o,sb_o)
  t0_o=sub_iv(sb_o,add_iv(x0b_o,x0b_o))
  o1,o2=add_iv(t0_o,dw_o),sub_iv(t0_o,dw_o)
  pk_i1=mx_iv(s_o,d_o,sb_o,x0b_o,dw_o,o0,t0_o,o1,o2)
  y_id6=[add_iv(e0,o0),sub_iv(e0,o0),add_iv(e1,o1),sub_iv(e1,o1),add_iv(e2,o2),sub_iv(e2,o2)]
  pk_id6=max(pk_i0,pk_i1,mx_iv(*y_id6))
  iv_fold=add_iv(union_iv(*y_id6),union_iv(*y_id6))
  pk_fold=mx_iv(iv_fold)
  worst_id6_pk=max(worst_id6_pk,pk_id6);worst_fold_pk=max(worst_fold_pk,pk_fold)
  wp=max(wp,pk_id6,pk_fold)
  wp,iv_o=run_tags(qv,H,bar_pos(iv_fold,qv),sc["io2"]+(sc["io2_bot"],)+sc["io1"]+(sc["io1_bot"],),wp)
  x_k4_0=bar_pos(iv_o,qv)
  x_k4_1=shoup_iv(iv_o,H,False)
  x_k4_2=shoup_iv(iv_o,H,True)
  x_k4_3=shoup_iv(iv_o,H,True)
  lo_p,hi_p=1e9,-1e9
  r_rows=[]
  for k3 in range(3):
   x0s=(x_k4_0[0]+8.0,x_k4_0[1]+8.0) if k3 in(1,2) else x_k4_0
   x2s=x_k4_2
   tt0,tt1=add_iv(x0s,x2s),sub_iv(x0s,x2s)
   tt2,d13=add_iv(x_k4_1,x_k4_3),sub_iv(x_k4_1,x_k4_3)
   tt3=shoup_iv(d13,H,False)
   c4=[add_iv(tt0,tt2),add_iv(tt1,tt3),sub_iv(tt0,tt2),sub_iv(tt1,tt3)]
   wp=max(wp,mx_iv(x0s,x2s,tt0,tt1,tt2,d13,tt3,*c4))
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
  assert wp<H and lo_p>=2.0 and hi_p<=2.0*H-2.0,f"p{idx} failed: wp={wp:.3f} H={H:.3f} inv12=[{lo_p:.2f},{hi_p:.2f}]"
  worst_pk=max(worst_pk,wp)
  min_margin=min(min_margin,H-wp)
  inv12_lo_min=min(inv12_lo_min,lo_p)
  inv12_hi_max=max(inv12_hi_max,hi_p)
  inv12_hi_margin_min=min(inv12_hi_margin_min,2.0*H-hi_p)
 mm_floor4=math.floor(min_margin*10000.0)/10000.0
 assert mm_floor4>=0.40,f"Tight signed margin: {mm_floor4}"
 return{
"primes_checked":len(qs),
"barrett_model":"exact_arm64_smulh_floor_0_1q_unsigned_cmq10_8q",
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
"dc_pad_q":_AUDIT_DC_PAD_Q,
"bug_a_idft6_odd_bar_verified":(not _AUDIT_IDFT6_ODD_UNREDUCED),
"bug_b_gs_b0_y0_bar_verified":(not _AUDIT_GS_Y0_NOBAR_B0),
"v92_f26_zero_m_stages":all("m" not in str(v).lower() and "M" not in str(v) for sc in V76_18X_PRIME_SCHEDS for k,v in sc.items() if k!="c"),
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
   _ac=(_ac+((_u[_s]*_cs[0])>>64)+_u[_s]*_cs[1]+(_u[_s]*_cs[2]<<64)+(_u[_s]*_cs[3]<<128))&_m192
  return _ac
 def _sd(_x,_y):
  _d=(_x-_y)&_m192;return _d-(1 << 192) if _d>=(1 << 191) else _d
 _rg=random.Random(20269210);_mx=0
 for _ in range(32):
  _c1=_rg.randrange(_pi);_c2=_rg.randrange(_pi//_p)*_p+(_c1%_p)
  _t1=[_rg.randint(2,34) for _ in _qs];_t2=[_rg.randint(2,34) for _ in _qs]
  _r=_ca([((4*_c1*_m)%_q)+_t*_q for _q,_m,_t in zip(_qs,_mi,_t1)],_a1)
  _q4=_ca([((_c2*_m)%_q)+_t*_q for _q,_m,_t in zip(_qs,_mi,_t2)],_a4)
  _q2=_ca([((-2*_c2*_m)%_q)+_t*_q for _q,_m,_t in zip(_qs,_mi,_t2)],_am2)
  _mx=max(_mx,abs(_sd(_q4,_r)),abs(_sd(_q2,_r)))
 assert _mx<=18,f"v92 3-alpha CRT10 err={_mx} > 18"
 return _mx
def _verify_live_zero_f2_seams(emu:ScalarArm64Emu,run,q:int,g:int)->Dict:
 rng=random.Random(20268102)
 mu=exact_round_div(1 << 64,q)
 inv2=(q+1)//2
 Ld=768
 Wd=pow(g,(q-1)//Ld,q)
 Wid=pow(Wd,-1,q)
 W3i=pow(Wid,256,q)
 W3p=pow(W3i,-1,q)
 W256i=pow(Wid,3,q)
 W4i=pow(W256i,64,q)
 w8i=pow(W256i,32,q)
 w4i_8=pow(w8i,2,q)
 w8ip=((w8i+pow(w8i,3,q))*inv2)%q
 w8im=((w8i-pow(w8i,3,q))*inv2)%q
 ct_neg_p=[True,False,True,False,True,False,True]
 tw_exp_map=[4,2,6,1,5,3,7]
 seam_spec=0xA0000
 seam_tw=0xA0400
 seam_buf=0xA4000
 seam_out=0xB4000
 s12_a=0xA0200
 tw12_a=0xA0300
 spec_ct_i=[q,mu,*_shoup_pair(w4i_8,q,True),*_shoup_pair(w8ip,q,False),*_shoup_pair(w8im,q,False)]
 for i,sv in enumerate(spec_ct_i):
  emu.write_s64(seam_spec+8*i,sv)
 for i,sv in enumerate([q,mu,*_shoup_pair(W4i,q,False),*_shoup_pair((W3i-W3p)%q,q,False)]):
  emu.write_s64(s12_a+8*i,sv)
 inp=[[[[rng.randint(-q,q) for _ in range(8)] for _ in range(12)] for _ in range(8)] for _ in range(8)]
 for ko1 in range(8):
  for ko2 in range(8):
   base_cell=seam_buf+(ko1*8+ko2)*768
   for k12 in range(12):
    for ln in range(8):
     emu.write_s64(base_cell+64*k12+8*ln,inp[ko1][ko2][k12][ln])
 _nb_neg=[False,False,False,True,True,False,False,False]
 _br_neg=[True,False,True,False,True,False,False,False]
 _tw_id=[1,1,w4i_8,1,1,w4i_8,w8ip,w8im]
 for k in range(8):
  wc,sh=_shoup_pair(_tw_id[k],q,neg_sh=_nb_neg[k])
  for gi in range(8):
   emu.write_s64(seam_tw+gi*128+16*k,wc)
   emu.write_s64(seam_tw+gi*128+16*k+8,sh)
 run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm",[seam_buf,12,768,seam_tw,seam_spec,8])
 for o2 in range(8):
  ai=pow(W256i,4*o2,q)
  _w4=pow(ai,4,q);_w2=pow(ai,2,q);_w6=pow(ai,6,q)
  tw_f26o_a=[_w4,_w2,(w4i_8*_w2)%q,_w6,ai,(w4i_8*ai)%q,(w8ip*ai)%q,(w8im*ai)%q]
  for k in range(8):
   wc,sh=_shoup_pair(tw_f26o_a[k],q,neg_sh=_br_neg[k])
   emu.write_s64(seam_tw+16*k,wc)
   emu.write_s64(seam_tw+16*k+8,sh)
  run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm",[seam_buf+o2*768,12,6144,seam_tw,seam_spec,1])
 for o1 in range(8):
  for o2 in range(8):
   twb=pow(W256i,o2+8*o1,q)
   for k4,is_neg in((1,False),(2,True),(3,True)):
    wc,sh=_shoup_pair(pow(twb,k4,q),q,neg_sh=is_neg)
    emu.write_s64(tw12_a+16*(k4-1),wc)
    emu.write_s64(tw12_a+16*(k4-1)+8,sh)
   cell_in=seam_buf+(o1*8+o2)*768
   cell_out=seam_out+(o1*8+o2)*12*640
   run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[cell_in,1,s12_a,cell_out,tw12_a])
 for ln in range(8):
  T2=[[[[sum((inp[ko1][ko2][k12][ln]%q)*pow(w8i,(o2*ko2)%8,q) for ko2 in range(8))%q
for o2 in range(8)] for ko1 in range(8)] for k12 in range(12)]]
  T2=T2[0]
  for o1 in range(8):
   for o2 in range(8):
    ai=pow(W256i,4*o2,q)
    T1_cell=[
sum(((T2[k12][ko1][o2]*pow(ai,ko1,q))%q)*pow(w8i,(o1*ko1)%8,q) for ko1 in range(8))%q
for k12 in range(12)
]
    twb=pow(W256i,o2+8*o1,q)
    M12=[[(T1_cell[(4*k3+3*k4)%12]*pow(twb,k4,q))%q for k4 in range(4)] for k3 in range(3)]
    A4=[[sum(M12[k3][k4]*pow(W4i,(c4*k4)%4,q) for k4 in range(4))%q for c4 in range(4)] for k3 in range(3)]
    cell_out=seam_out+(o1*8+o2)*12*640
    for c3 in range(3):
     for c4 in range(4):
      got=emu.read_u64(cell_out+640*((8*c3+9*c4)%12)+8*ln)
      s_inv=(1 if c3==0 else -2)
      exp=(s_inv*sum(A4[k3][c4]*pow(W3i,(c3*k3)%3,q) for k3 in range(3)))%q
      assert got%q==exp,f"Seam A io2->io1->inv12 mismatch o1={o1} o2={o2} c3={c3} c4={c4} ln={ln}"
 s3_a=0xA0500;tw8_a=0xA0600;bp_tw=0xA1000;b_buf=0xA2000
 w6=pow(g,(q-1)//6,q);w6i=pow(w6,-1,q)
 w8f=pow(g,(q-1)//8,q)
 w4f=pow(w8f,2,q);w8fp=((w8f+pow(w8f,3,q))*inv2)%q;w8fm=((w8f-pow(w8f,3,q))*inv2)%q
 for i,sv in enumerate([q,mu,*_shoup_pair(w4f,q,True),*_shoup_pair(w8fp,q,False),*_shoup_pair(w8fm,q,False)]):
  emu.write_s64(seam_spec+8*i,sv)
 bp_tw_raw=[
[pow(g,(q-1)//64*tw_exp_map[k]*(1+gi),q) for k in range(7)]
for gi in range(2)
]
 for gi in range(2):
  bp_f26=list(bp_tw_raw[gi]);bp_f26[2]=(w4f*bp_f26[1])%q
  for k in range(7):
   wc,sh=_shoup_pair(bp_f26[k],q,neg_sh=ct_neg_p[k])
   emu.write_s64(bp_tw+gi*112+16*k,wc)
   emu.write_s64(bp_tw+gi*112+16*k+8,sh)
 d3_id6=(W3i-W3p)%q
 for i,sv in enumerate([q,mu,*_shoup_pair(d3_id6,q,False)]):
  emu.write_s64(s3_a+8*i,sv)
 w_lanes=[pow(g,(q-1)//1024*(17+13*l),q) for l in range(16)]
 assert len(set(w_lanes))==16
 for v_i in range(2):
  for l in range(8):
   wl=w_lanes[8*v_i+l]
   wd3l=(wl*d3_id6)%q
   wc_d,sh_d=_shoup_pair(wd3l,q,False)
   wc_w,sh_w=_shoup_pair(wl,q,False)
   emu.write_s64(tw8_a+v_i*256+16*l,wc_d)
   emu.write_s64(tw8_a+v_i*256+16*l+8,sh_d)
   emu.write_s64(tw8_a+v_i*256+128+16*l,wc_w)
   emu.write_s64(tw8_a+v_i*256+128+16*l+8,sh_w)
 in_perm,out_perm=[0,3,4,1,2,5],[0,3,2,5,4,1]
 for ip1_sym in("_ntt60_v69_16x_bp2b_nomov_bar_u8_ls64_asm","_ntt60_v76_18x_bp2b_nomov_nobar_u8_ls64_asm"):
  raw_in=[[rng.randint(-2*q,2*q) for _ in range(16)] for _ in range(6)]
  for sl in range(6):
   for l in range(16):
    emu.write_s64(b_buf+sl*128+8*l,raw_in[sl][l])
   run(ip1_sym,[b_buf+sl*128,2,seam_spec,bp_tw])
  run("_ntt60_v94_idft6_nolsl_fold_u2_ls64_asm",[b_buf,2,128,s3_a,tw8_a,0,12])
  post_ip1=[
_py_r8_ct_ref(raw_in[sl][:8],bp_tw_raw[0],w8f,q)+_py_r8_ct_ref(raw_in[sl][8:],bp_tw_raw[1],w8f,q)
for sl in range(6)
]
  for l in range(16):
   X_nat=[0]*6
   for sl,k_nat in enumerate(in_perm):
    v_s=post_ip1[sl][l]
    X_nat[k_nat]=(v_s*w_lanes[l])%q if(k_nat&1) else v_s
   y_exp=[(2*sum(X_nat[k]*pow(w6i,(j*k)%6,q) for k in range(6)))%q for j in range(6)]
   for sl,j_nat in enumerate(out_perm):
    if j_nat==3:continue
    got=emu.read_s64(b_buf+sl*128+8*l)
    _sc_ok=((2*got)%q==y_exp[j_nat]) if j_nat==0 else((-got)%q==y_exp[j_nat])
    assert _sc_ok,f"Seam B {ip1_sym}->idft6_v94 mismatch sl={sl} j={j_nat} l={l}"
 return{
"seam_a_io2_io1_inv12_zero_shim_6144e_ok":True,
"seam_b_ip1_idft6_tw8_zero_shim_96e_ok":True,
"v92_crt10_3alpha_max_da_ulp":_verify_v94_crt10_3alpha(),
}
def verify_v81_ntt_suite(
emu:ScalarArm64Emu,
syms:Dict[str,Tuple],
qs:List[int],
quick:bool=True,
)->Dict:
 prof=PRIMARY_PROF
 v80p=V80_PROF
 rng=random.Random(20268118)
 def run(sym:str,args:List[int],sp_mod:int=48)->int:
  ins,lbl=syms[sym]
  init_sp=(len(emu.mem)-4096)+sp_mod
  emu.sp=init_sp
  ir=emu.run(ins,lbl,sym,args)
  assert emu.sp==init_sp,f"SP mismatch after {sym}: {hex(emu.sp)} != {hex(init_sp)}"
  return ir
 spec_a,tw_a,buf_a,out_a=0x70000,0x71000,0x140000,0x200000
 max_ct_bar_q=max_ct_nb_p_q=max_ct_nb_m_q=max_gs_q=0.0
 ir_r8_gs=ir_r8_ct_bar=ir_r8_ct_nb_p=ir_r8_ct_nb_m=ir_ct_untw=0.0
 ir_r8_gs_nv8=ir_r8_ct_bar_nv8=ir_r8_ct_nb_p_nv8=ir_r8_ct_nb_m_nv8=0.0
 ir_bp2b_bar=ir_bp2b_nobar=ir_bp2b_nobar_m=ir_pw_ct=ir_idft6=ir_d6_3=ir_d6_4=ir_fwd12=ir_inv12=0.0
 ir_fold_surv=0.0
 id6_max_q=0.0
 i12_min_q=1e9
 i12_max_q=0.0
 ctinv_cert=None
 seam_cert=None
 for p_idx,(c,q) in enumerate(zip(V76_CRT10_18X_C_LIST,qs)):
  mu=exact_round_div(1 << 64,q)
  g=_find_g(c,q)
  w8=pow(g,(q-1)//8,q);w8i=pow(w8,-1,q)
  inv2=(q+1)//2
  w4=pow(w8,2,q);w8p=((w8+pow(w8,3,q))*inv2)%q;w8m=((w8-pow(w8,3,q))*inv2)%q
  w4i=pow(w8i,2,q);w8ip=((w8i+pow(w8i,3,q))*inv2)%q;w8im=((w8i-pow(w8i,3,q))*inv2)%q
  w6=pow(g,(q-1)//6,q);w6i=pow(w6,-1,q)
  w3p=pow(g,(q-1)//3,q);w3i_p=pow(w3p,-1,q)
  w4p=pow(g,(q-1)//4,q);w4i_p=pow(w4p,-1,q)
  _tw_exp=[4,2,6,1,5,3,7]
  tw_ct_raw=[pow(g,(q-1)//64*e,q) for e in _tw_exp]
  tw_ct_f26=list(tw_ct_raw);tw_ct_f26[2]=(w4*tw_ct_raw[1])%q
  ct_neg_p=[True,False,True,False,True,False,True]
  ct_neg_m=[not x for x in ct_neg_p]
  def _run_r8(sym,vec,tw_r,is_gs,lim,lim_nv8):
   for i,v in enumerate(vec):emu.write_s64(buf_a+8*i,v)
   run(sym,[buf_a,4,256,tw_a,spec_a,1])
   mq=0.0;ref_fn=_py_r8_gs_ref if is_gs else _py_r8_ct_ref;w_ref=w8i if is_gs else w8
   for blk in range(32):
    got8=[emu.read_s64(buf_a+8*(blk+32*l)) for l in range(8)]
    exp8=ref_fn([vec[blk+32*l] for l in range(8)],tw_r,w_ref,q)
    for g_v,e_v in zip(got8,exp8):
     assert g_v%q==e_v
     mq=max(mq,abs(g_v)/q)
   if p_idx==0:
    for i in range(512):emu.write_s64(buf_a+8*i,vec[i&255])
    _rc4=run(sym,[buf_a,4,256,tw_a,spec_a,1])
    _rc8=run(sym,[buf_a,8,512,tw_a,spec_a,1])
    _dss=_rc8-_rc4;_pro=_rc4-_dss
    r1=_dss+_pro/512.0
    assert _pro<=62 and r1<=lim
    if not is_gs:
     _m32_1=run(sym,[buf_a,256,16384,tw_a,spec_a,1])
     _m32_2=run(sym,[buf_a,256,16384,tw_a,spec_a,2])
     _m32_lim=prof.ir_r8_ct_bar_m32_256e if "ct_bar" in sym else(prof.ir_r8_ct_nobar_m_256e if "nobar_m" in sym else prof.ir_r8_ct_nobar_m32_256e)
     assert(_m32_2-_m32_1)<=64*_m32_lim,f"{sym} m256: {(_m32_2-_m32_1)/64.0} > {_m32_lim}"
    for i in range(16384):emu.write_s64(buf_a+8*i,vec[i&255])
    r2=run(sym,[buf_a,8,512,tw_a,spec_a,32])/64.0
    assert r2<=lim_nv8
    return mq,r1,r2
   return mq,0.0,0.0
  def _load_tw(tw_r,neg_l):
   n_s=len(tw_r)
   for gi in range(32):
    for k in range(n_s):
     wc,sh=_shoup_pair(tw_r[k],q,neg_sh=neg_l[k])
     emu.write_s64(tw_a+gi*128+16*k,wc);emu.write_s64(tw_a+gi*128+16*k+8,sh)
  def _load_sp(sp):
   for i,sv in enumerate(sp):emu.write_s64(spec_a+8*i,sv)
  _w1=tw_ct_raw[3]
  tw_ct_f26o=[tw_ct_raw[0],tw_ct_raw[1],(w4*tw_ct_raw[1])%q,tw_ct_raw[2],_w1,(w4*_w1)%q,(w8p*_w1)%q,(w8m*_w1)%q]
  spec_ct_p=[q,mu,*_shoup_pair(w4,q,True),*_shoup_pair(w8p,q,False),*_shoup_pair(w8m,q,False)]
  _load_sp(spec_ct_p)
  in256=[rng.randint(-3*q,3*q) for _ in range(256)]
  _load_tw(tw_ct_f26o,[True,False,True,False,True,False,False,False])
  mq,r1,r2=_run_r8("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm",in256,tw_ct_raw,False,prof.ir_r8_ct_bar_256e,prof.ir_r8_ct_bar_nv8_256e)
  max_ct_bar_q=max(max_ct_bar_q,mq)
  if p_idx==0:ir_r8_ct_bar,ir_r8_ct_bar_nv8=r1,r2
  _load_tw(tw_ct_f26o,[False,False,False,True,True,False,False,False])
  mq,r1,r2=_run_r8("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm",in256,tw_ct_raw,False,prof.ir_r8_ct_nobar_p_256e,prof.ir_r8_ct_nobar_p_nv8_256e)
  max_ct_nb_p_q=max(max_ct_nb_p_q,mq)
  if p_idx==0:ir_r8_ct_nb_p,ir_r8_ct_nb_p_nv8=r1,r2
  _load_tw(tw_ct_f26,ct_neg_m)
  _load_sp([q,mu,*_shoup_pair(w4,q,False),*_shoup_pair(w8p,q,True),*_shoup_pair(w8m,q,True)])
  mq,r1,r2=_run_r8("_ntt60_v69_16x_r8_ct_nobar_m_u4_ls64_asm",in256,tw_ct_raw,False,prof.ir_r8_ct_nobar_m_256e,prof.ir_r8_ct_nobar_m_nv8_256e)
  max_ct_nb_m_q=max(max_ct_nb_m_q,mq)
  if p_idx==0:ir_r8_ct_nb_m,ir_r8_ct_nb_m_nv8=r1,r2
  tw_gs_raw=[pow(tw_ct_raw[k],-1,q) for k in range(7)]
  _load_tw(tw_gs_raw,[False]*7)
  spec_gs=[q,mu,*_shoup_pair(w4i,q,False),*_shoup_pair(w8ip,q,False),*_shoup_pair(w8im,q,False)]
  _load_sp(spec_gs)
  in_gs=[rng.randint(-q,q) for _ in range(256)]
  mq,r1,r2=_run_r8("_ntt60_v65_16x_r8_gs_u4_ls64_asm",in_gs,tw_gs_raw,True,prof.ir_r8_gs_256e,prof.ir_r8_gs_nv8_256e)
  max_gs_q=max(max_gs_q,mq)
  if p_idx==0:ir_r8_gs,ir_r8_gs_nv8=r1,r2
  s3_a=0x7E000;tw8_a=0x80000
  d3_id6=(w3i_p-w3p)%q
  for i,sv in enumerate([q,mu,*_shoup_pair(d3_id6,q,False)]):
   emu.write_s64(s3_a+8*i,sv)
  n_id6_v=5
  w_id6_lanes=[pow(g,rng.randrange(1,q-1),q) for _ in range(n_id6_v*8)]
  for v_i in range(n_id6_v):
   for l in range(8):
    wl=w_id6_lanes[8*v_i+l]
    wd3l=(wl*d3_id6)%q
    wc_d,sh_d=_shoup_pair(wd3l,q,False)
    wc_w,sh_w=_shoup_pair(wl,q,False)
    emu.write_s64(tw8_a+v_i*256+16*l,wc_d);emu.write_s64(tw8_a+v_i*256+16*l+8,sh_d)
    emu.write_s64(tw8_a+v_i*256+128+16*l,wc_w);emu.write_s64(tw8_a+v_i*256+128+16*l+8,sh_w)
  id6_in=[
[8*q-1-slot if l==0 else(-8*q+1+slot if l==1 else rng.randint(-int(8.0*q),int(8.0*q))) for l in range(n_id6_v*8)]
for slot in range(6)
]
  row_str=n_id6_v*64
  for lane in range(6):
   for l in range(n_id6_v*8):emu.write_s64(buf_a+lane*row_str+8*l,id6_in[lane][l])
  run("_ntt60_v94_idft6_nolsl_fold_u2_ls64_asm",[buf_a,n_id6_v,row_str,s3_a,tw8_a,0,12],sp_mod=(p_idx%4)*16)
  in_perm,out_perm=[0,3,4,1,2,5],[0,3,2,5,4,1]
  for l in range(n_id6_v*8):
   X_nat=[0]*6
   for slot,k_nat in enumerate(in_perm):
    v_s=id6_in[slot][l]%q
    X_nat[k_nat]=(v_s*w_id6_lanes[l])%q if(k_nat&1) else v_s
   y_exp=[(2*sum(X_nat[k]*pow(w6i,(j*k)%6,q) for k in range(6)))%q for j in range(6)]
   for slot,j_nat in enumerate(out_perm):
    if j_nat==3:continue
    gv=emu.read_s64(buf_a+slot*row_str+8*l)
    assert (((2*gv)%q==y_exp[j_nat]) if j_nat==0 else((-gv)%q==y_exp[j_nat])),f"idft6_v94 mismatch p={p_idx} l={l} j={j_nat}"
    id6_max_q=max(id6_max_q,abs(gv)/q)
  if p_idx==0 or(not quick and p_idx==9):
   _b_f=0x260000;_nf=4;_rsf=4096;_offf=256
   _pf_in=[[rng.randint(-3*q,3*q) for _ in range(_nf*8)] for _ in range(6)]
   for _sl in range(6):
    for _l in range(_nf*8):
     emu.write_s64(_b_f+_sl*_rsf-_offf+8*_l,_pf_in[_sl][_l])
     emu.write_s64(_b_f+_sl*_rsf+8*_l,id6_in[_sl][_l])
   run("_ntt60_v94_idft6_nolsl_fold_u2_ls64_asm",[_b_f,_nf,_rsf,s3_a,tw8_a,_offf,0])
   for _l in range(_nf*8):
    _X=[0]*6
    for _sl,_kn in enumerate(in_perm):
     _vs=id6_in[_sl][_l]%q
     _X[_kn]=(_vs*w_id6_lanes[_l])%q if(_kn&1) else _vs
    _ye=[(2*sum(_X[_k]*pow(w6i,(_j*_k)%6,q) for _k in range(6)))%q for _j in range(6)]
    for _sl,_jr,_jf,_sc in((0,0,3,2),(2,2,5,-1),(5,1,4,-1)):
     _gr=emu.read_s64(_b_f+_sl*_rsf+8*_l)
     _gf=emu.read_s64(_b_f+_sl*_rsf-_offf+8*_l)
     assert (_sc*_gr)%q==_ye[_jr],f"L94_u2 md=0 raw mismatch p={p_idx} l={_l} sl={_sl}"
     assert (_sc*(_gf-_pf_in[_sl][_l]))%q==_ye[_jf] and abs(_gf)<1.25*q,f"L94_u2 md=0 fold mismatch p={p_idx} l={_l} sl={_sl}"
   _fs_a=[rng.randint(-4*q,4*q) for _ in range(32)]
   _fs_b=[rng.randint(-4*q,4*q) for _ in range(32)]
   for _l in range(32):
    emu.write_s64(_b_f+8*_l,_fs_a[_l]);emu.write_s64(_b_f+_rsf+8*_l,_fs_b[_l])
   run("_ntt60_v94_fold_sub2_surv_ls64_asm",[_b_f,_b_f+_rsf,4,s3_a])
   for _l in range(32):
    _gf=emu.read_s64(_b_f+8*_l)
    assert _gf%q==(_fs_b[_l]-2*_fs_a[_l])%q and abs(_gf)<1.25*q,f"fold_sub2_surv mismatch p={p_idx} l={_l}"
  if p_idx==0:
   for v_i in range(32):
    for l in range(8):
     wl=w_id6_lanes[l];wd3l=(wl*d3_id6)%q
     wc_d,sh_d=_shoup_pair(wd3l,q,False);wc_w,sh_w=_shoup_pair(wl,q,False)
     emu.write_s64(tw8_a+v_i*256+16*l,wc_d);emu.write_s64(tw8_a+v_i*256+16*l+8,sh_d)
     emu.write_s64(tw8_a+v_i*256+128+16*l,wc_w);emu.write_s64(tw8_a+v_i*256+128+16*l+8,sh_w)
   _b_m=0x260000;_n32=32;_rs32=_n32*64;_off_b=256
   _m2=run("_ntt60_v94_idft6_nolsl_fold_u2_ls64_asm",[_b_m,_n32,_rs32,s3_a,tw8_a,_off_b,0])
   _m1=run("_ntt60_v94_idft6_nolsl_fold_u2_ls64_asm",[_b_m,2,_rs32,s3_a,tw8_a,_off_b,0])
   _ir_s4_96e=(_m2-_m1)/15.0
   ir_idft6=_ir_s4_96e/2.0
   assert _ir_s4_96e<=prof.ir_idft6_v94_s4_96e,f"s4={_ir_s4_96e}>{prof.ir_idft6_v94_s4_96e}"
   for _md,_lim in((13,prof.ir_idft6_v94_s1_48e),(5,prof.ir_idft6_v94_s2_48e),(4,prof.ir_idft6_v94_s3_48e),(2,prof.ir_idft6_v94_s5_48e)):
    _e2=run("_ntt60_v94_idft6_nolsl_fold_u2_ls64_asm",[_b_m,_n32,_rs32,s3_a,tw8_a,_off_b,_md])
    _e1=run("_ntt60_v94_idft6_nolsl_fold_u2_ls64_asm",[_b_m,2,_rs32,s3_a,tw8_a,_off_b,_md])
    assert (_e2-_e1)/30.0<=_lim,f"idft6_v94 md={_md}: {(_e2-_e1)/30.0}>{_lim}"
   _fs2=run("_ntt60_v94_fold_sub2_surv_ls64_asm",[_b_m,_b_m+_rs32,_n32,s3_a])
   _fs1=run("_ntt60_v94_fold_sub2_surv_ls64_asm",[_b_m,_b_m+_rs32,4,s3_a])
   assert (_fs2-_fs1)/28.0<=prof.ir_fold_sub2_8e,f"fold_sub2={(_fs2-_fs1)/28.0}>{prof.ir_fold_sub2_8e}"
  tw12_a=0x7EA00
  tw_b12=pow(g,rng.randrange(1,q-1),q)
  for k4,is_neg in((1,False),(2,True),(3,True)):
   wc,sh=_shoup_pair(pow(tw_b12,k4,q),q,neg_sh=is_neg)
   emu.write_s64(tw12_a+16*(k4-1),wc);emu.write_s64(tw12_a+16*(k4-1)+8,sh)
  s12_a=0x7E800
  for i,sv in enumerate([q,mu,*_shoup_pair(w4i_p,q,False),*_shoup_pair((w3i_p-w3p)%q,q,False)]):
   emu.write_s64(s12_a+8*i,sv)
  i12_in=[
[int(14.5*q) if l==0 else(-int(14.5*q) if l==1 else rng.randint(-int(14.5*q),int(14.5*q))) for l in range(8)]
for _ in range(12)
]
  for k in range(12):
   for l in range(8):emu.write_s64(buf_a+64*k+8*l,i12_in[k][l])
  run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[buf_a,1,s12_a,out_a,tw12_a])
  for l in range(8):
   M12=[[(i12_in[(4*k3+3*k4)%12][l]*pow(tw_b12,k4,q))%q for k4 in range(4)] for k3 in range(3)]
   A4=[[sum(M12[k3][k4]*pow(w4i_p,(c4*k4)%4,q) for k4 in range(4))%q for c4 in range(4)] for k3 in range(3)]
   got12=[emu.read_u64(out_a+640*k+8*l) for k in range(12)]
   for uv in got12:
    i12_min_q=min(i12_min_q,uv/q);i12_max_q=max(i12_max_q,uv/q)
    assert 0.8*q<uv<35.5*q
   for c3 in range(3):
    for c4 in range(4):
     _sc12=1 if c3==0 else -2
     assert got12[(8*c3+9*c4)%12]%q==(_sc12*sum(A4[k3][c4]*pow(w3i_p,(c3*k3)%3,q) for k3 in range(3)))%q
  if p_idx==0:
   _i12_1=run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[buf_a,1,s12_a,out_a,tw12_a])
   _i12_3=run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[buf_a,3,s12_a,out_a,tw12_a])
   ir_inv12=(_i12_3-_i12_1)/2.0
   assert ir_inv12<=prof.ir_inv12_crt10_96e and(_i12_1-ir_inv12)<=31
   for k in range(12):
    for l in range(8):emu.write_s64(buf_a+64*k+8*l,0)
   run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[buf_a,1,s12_a,out_a,tw12_a])
   for c3 in range(3):
    for c4 in range(4):
     exp_sh=16*q
     for l in range(8):
      assert emu.read_u64(out_a+640*((8*c3+9*c4)%12)+8*l)==exp_sh
  for i,sv in enumerate([q,mu,*_shoup_pair(w4p,q,False),*_shoup_pair((w3i_p-w3p)%q,q,False)]):
   emu.write_s64(s12_a+8*i,sv)
  f12_in=[(4*q) if(k&7)==0 else((-4*q) if(k&7)==1 else rng.randint(-4*q,4*q)) for k in range(192)]
  for k,v in enumerate(f12_in):emu.write_s64(buf_a+8*k,v)
  run("_ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm",[buf_a,1,s12_a])
  for sl in(0,4,8):
   assert max(abs(emu.read_s64(buf_a+64*sl+8*l))/q for l in range(8))<1.25
  for l in range(8):
   xe=[f12_in[8*j+l]%q for j in range(6)]
   xo=[f12_in[8*(6+j)+l]%q for j in range(6)]
   for k6 in range(6):
    r_ev=pow((q-w3p)%q,k6,q)
    assert emu.read_s64(buf_a+64*(2*k6)+8*l)%q==(2*sum(xe[j]*pow(r_ev,j,q) for j in range(6)))%q
    r_od=(w3i_p*w4i_p*r_ev)%q
    assert emu.read_s64(buf_a+64*(2*k6+1)+8*l)%q==(2*sum(xo[j]*pow(r_od,j,q) for j in range(6)))%q
  if p_idx==0:
   _f12_1=run("_ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm",[buf_a,1,s12_a])
   _f12_3=run("_ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm",[buf_a,3,s12_a])
   ir_fwd12=(_f12_3-_f12_1)/2.0
   assert ir_fwd12<=prof.ir_fwd12_96e and(_f12_1-ir_fwd12)<=29
  if p_idx==0 or(not quick and p_idx==9):
   spec_u4=[q,mu,*_shoup_pair(w4,q,False),*_shoup_pair(w8p,q,False),*_shoup_pair(w8m,q,False)]
   for i,sv in enumerate(spec_u4):emu.write_s64(spec_a+8*i,sv)
   in_u4=[rng.randint(-q,q) for _ in range(512)]
   for i,v in enumerate(in_u4):emu.write_s64(buf_a+8*i,v)
   run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm",[buf_a,4,512,tw_a,spec_a,1])
   for blk in range(32):
    got8=[emu.read_s64(buf_a+8*(blk+64*l)) for l in range(8)]
    assert[v%q for v in got8]==_py_r8_ct_ref([in_u4[blk+64*l] for l in range(8)],[1]*7,w8,q)
   _u4_1=run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm",[buf_a,4,512,tw_a,spec_a,1])
   _u4_2=run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm",[buf_a,8,512,tw_a,spec_a,1])
   ir_ct_untw=(_u4_2-_u4_1)/2.0
   assert ir_ct_untw<=prof.ir_r8_ct_untw_128e
   assert(_u4_1-2*ir_ct_untw)<=62
   _load_sp(spec_gs)
   for i,v in enumerate(in_u4[:256]):emu.write_s64(buf_a+8*i,v)
   iu1=run("_ntt60_v80_18x_r8_untw_m1_u8_ls64_asm",[buf_a,16,spec_a])
   for blk in range(16):
    ab=[emu.read_s64(buf_a+64*blk+8*l) for l in range(8)]
    r8m=_py_r8_gs_ref(in_u4[8*blk:8*blk+8],[1]*7,w8i,q)
    assert[v%q for v in ab]==[r8m[0],r8m[4],r8m[2],r8m[6],r8m[1],r8m[5],r8m[3],r8m[7]]
   for i,v in enumerate(in_u4[:256]):emu.write_s64(buf_a+8*i,v)
   iu2=run("_ntt60_v80_18x_r8_untw_m1_u8_ls64_asm",[buf_a,32,spec_a])
   assert(iu2-iu1)<=prof.ir_r8_untw_m1_128e and(iu1-(iu2-iu1))<=48
   out_b=0x240000
   for i,sv in enumerate(spec_ct_p):emu.write_s64(spec_a+8*i,sv)
   for r_i in range(256):
    for k in range(7):
     wc,sh=_shoup_pair(tw_ct_f26[k],q,neg_sh=ct_neg_p[k])
     emu.write_s64(tw_a+r_i*112+16*k,wc);emu.write_s64(tw_a+r_i*112+16*k+8,sh)
   in_tr=[rng.randint(-3*q,3*q) for _ in range(512)]
   for i,v in enumerate(in_tr):emu.write_s64(buf_a+8*i,v)
   for sym_tr,lim_tr in(
("_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm",prof.ir_ct_tr8_nobar_64e),
("_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm",prof.ir_bo2_3in_tr8_64e),
("_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm",prof.ir_bo2_4in_tr8_64e),
):
    _tr1=run(sym_tr,[out_a,buf_a,16,spec_a,tw_a,64])
    _tr2=run(sym_tr,[out_a,buf_a,32,spec_a,tw_a,64])
    assert(_tr2-_tr1)/4.0<=lim_tr and(_tr1-(_tr2-_tr1))<=47
    run(sym_tr,[out_a,buf_a,4,spec_a,tw_a,64]);run(sym_tr,[out_b,buf_a,4,spec_a,tw_a,128])
    for r_i in range(8):
     _ref_tr=_py_r8_ct_ref(in_tr[8*r_i:8*r_i+8],tw_ct_raw,w8,q)
     for c_i in range(8):
      _va=emu.read_s64(out_a+c_i*64+r_i*8)
      assert _va==emu.read_s64(out_b+c_i*128+r_i*8) and _va%q==_ref_tr[c_i]
   bp_in=[[rng.randint(-4*q,4*q) for _ in range(8)] for _ in range(16)]
   for gi in range(9):
    for k in range(8):emu.write_s64(buf_a+gi*64+8*k,bp_in[gi][k])
   for r_i in range(32):
    for k in range(7):
     wc,sh=_shoup_pair(tw_ct_f26[k],q,neg_sh=ct_neg_p[k])
     emu.write_s64(tw_a+r_i*112+16*k,wc);emu.write_s64(tw_a+r_i*112+16*k+8,sh)
   run("_ntt60_v69_16x_bp2b_nomov_bar_u8_ls64_asm",[buf_a,9,spec_a,tw_a])
   for gi in range(9):
    ref8=_py_r8_ct_ref(bp_in[gi],tw_ct_raw,w8,q)
    for k in range(8):
     gv=emu.read_s64(buf_a+gi*64+8*k)
     assert gv%q==ref8[k] and abs(gv)<5.8*q
   _bb1=run("_ntt60_v69_16x_bp2b_nomov_bar_u8_ls64_asm",[buf_a,16,spec_a,tw_a])
   _bb2=run("_ntt60_v69_16x_bp2b_nomov_bar_u8_ls64_asm",[buf_a,32,spec_a,tw_a])
   ir_bp2b_bar=(_bb2-_bb1)/2.0
   assert ir_bp2b_bar<=prof.ir_bp2b_bar_64e and(_bb1-2*ir_bp2b_bar)<=26
   for gi in range(9):
    for k in range(8):emu.write_s64(buf_a+gi*64+8*k,bp_in[gi][k])
   run("_ntt60_v76_18x_bp2b_nomov_nobar_u8_ls64_asm",[buf_a,9,spec_a,tw_a])
   for gi in range(9):
    ref8=_py_r8_ct_ref(bp_in[gi],tw_ct_raw,w8,q)
    for k in range(8):
     assert emu.read_s64(buf_a+gi*64+8*k)%q==ref8[k]
   _bn1=run("_ntt60_v76_18x_bp2b_nomov_nobar_u8_ls64_asm",[buf_a,16,spec_a,tw_a])
   _bn2=run("_ntt60_v76_18x_bp2b_nomov_nobar_u8_ls64_asm",[buf_a,32,spec_a,tw_a])
   ir_bp2b_nobar=(_bn2-_bn1)/2.0
   assert ir_bp2b_nobar<=prof.ir_bp2b_nobar_64e and(_bn1-2*ir_bp2b_nobar)<=26
   for gi in range(9):
    for k in range(8):emu.write_s64(buf_a+gi*64+8*k,bp_in[gi][k])
   for r_i in range(32):
    for k in range(7):
     wc,sh=_shoup_pair(tw_ct_f26[k],q,neg_sh=ct_neg_m[k])
     emu.write_s64(tw_a+r_i*112+16*k,wc);emu.write_s64(tw_a+r_i*112+16*k+8,sh)
   for i,sv in enumerate([q,mu,*_shoup_pair(w4,q,False),*_shoup_pair(w8p,q,True),*_shoup_pair(w8m,q,True)]):emu.write_s64(spec_a+8*i,sv)
   run("_ntt60_v90_20x_bp2b_nomov_nobar_m_u8_ls64_asm",[buf_a,9,spec_a,tw_a])
   for gi in range(9):
    ref8=_py_r8_ct_ref(bp_in[gi],tw_ct_raw,w8,q)
    for k in range(8):
     assert emu.read_s64(buf_a+gi*64+8*k)%q==ref8[k]
   _bm1=run("_ntt60_v90_20x_bp2b_nomov_nobar_m_u8_ls64_asm",[buf_a,8,spec_a,tw_a])
   _bm2=run("_ntt60_v90_20x_bp2b_nomov_nobar_m_u8_ls64_asm",[buf_a,24,spec_a,tw_a])
   ir_bp2b_nobar_m=(_bm2-_bm1)/2.0
   assert ir_bp2b_nobar_m<=prof.ir_bp2b_nobar_m_64e and(_bm1-ir_bp2b_nobar_m)<=26
   for i,sv in enumerate(spec_ct_p):emu.write_s64(spec_a+8*i,sv)
   for i,sv in enumerate(spec_gs):emu.write_s64(spec_a+8*i,sv)
   for r_i in range(256):
    for k in range(7):
     wc,sh=_shoup_pair(tw_gs_raw[k],q,neg_sh=False)
     emu.write_s64(tw_a+r_i*128+16*k,wc);emu.write_s64(tw_a+r_i*128+16*k+8,sh)
   q_inv_pos=pow(q,-1,1 << 64)
   pw_a_buf,pw_b_buf=buf_a,buf_a+16384
   pw_A=[rng.randint(-4*q,4*q) for _ in range(128)]
   pw_B=[rng.randint(-4*q,4*q) for _ in range(128)]
   for idx_pw in range(128):
    emu.write_s64(pw_a_buf+8*idx_pw,pw_A[idx_pw])
    emu.write_s64(pw_b_buf+8*idx_pw,pw_B[idx_pw])
   _pw1=run("_ntt60_v90_20x_pw_mont_ct_untw_tr8_u4_ls64_asm",[out_a,pw_a_buf,pw_b_buf,16,spec_a,q_inv_pos,64])
   _pw2=run("_ntt60_v90_20x_pw_mont_ct_untw_tr8_u4_ls64_asm",[out_a,pw_a_buf,pw_b_buf,32,spec_a,q_inv_pos,64])
   ir_pw_ct=(_pw2-_pw1)/4.0
   assert ir_pw_ct<=prof.ir_pw_mont_tr8_64e and(_pw1-(_pw2-_pw1))<=37
   r_inv_q=pow(1 << 64,-1,q)
   for sgn_pw in(1,-1):
    for idx_pw in range(128):emu.write_s64(pw_b_buf+8*idx_pw,sgn_pw*pw_B[idx_pw])
    run("_ntt60_v90_20x_pw_mont_ct_untw_tr8_u4_ls64_asm",[out_a,pw_a_buf,pw_b_buf,4,spec_a,q_inv_pos,64])
    run("_ntt60_v90_20x_pw_mont_ct_untw_tr8_u4_ls64_asm",[out_b,pw_a_buf,pw_b_buf,4,spec_a,q_inv_pos,128])
    for r_pw in range(8):
     vec_r=[(sgn_pw*pw_A[8*r_pw+k]*pw_B[8*r_pw+k]*r_inv_q)%q for k in range(8)]
     exp_r=_py_r8_gs_ref(vec_r,[1]*7,w8i,q)
     for k in range(8):
      v64=emu.read_s64(out_a+k*64+r_pw*8)
      assert v64==emu.read_s64(out_b+k*128+r_pw*8),f"pw_mont_ct s64!=s128 sgn={sgn_pw}"
      assert v64%q==exp_r[k],f"pw_mont_ct bit-exact mismatch r={r_pw} sgn={sgn_pw}"
      assert abs(v64)<4.0*q
   for idx_pw in range(128):emu.write_s64(pw_b_buf+8*idx_pw,pw_B[idx_pw])
   meta_f=0x7E400
   emu.write_u64(meta_f,q);emu.write_u64(meta_f+8,mu)
   va=[rng.randint(-7*q,7*q) for _ in range(64)]
   vb=[rng.randint(-7*q,7*q) for _ in range(64)]
   for k in range(64):
    emu.write_s64(buf_a+8*k,va[k]);emu.write_s64(buf_a+16384+8*k,vb[k])
   run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm",[out_a,buf_a,buf_a+16384,4,meta_f])
   for k in range(32):
    gv=emu.read_s64(out_a+8*k)
    assert gv%q==(va[k]+vb[k])%q and abs(gv)<1.25*q
   _fl1=run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm",[buf_a,buf_a,buf_a+16384,32,meta_f])
   _fl2=run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm",[buf_a,buf_a,buf_a+16384,96,meta_f])
   ir_fold_32e=(_fl2-_fl1)/16.0
   ir_fold_surv=ir_fold_32e/4.0
   assert ir_fold_32e<=prof.ir_fold_surv_32e
   ir_fk0=run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm",[out_a,buf_a,buf_a+16384,0,meta_f])
   assert ir_fk0==2 and prof.ir_fold_skip_8e==0
   s6_a=0x7E100
   w3_d6=pow(w6,2,q);tw2_d6,tw4_d6=pow(w6,2,q),pow(w6,4,q)
   for i,sv in enumerate([q,mu,*_shoup_pair(w3_d6,q,False),*_shoup_pair(tw2_d6,q,False),*_shoup_pair(tw4_d6,q,False)]):
    emu.write_s64(s6_a+8*i,sv)
   d6_perm=[0,3,2,5,4,1]
   d3_in=[4*q-(k+1) if(k&7)==0 else(-4*q+(k+1) if(k&7)==1 else rng.randint(-4*q,4*q)) for k in range(3*48)]
   for k,v in enumerate(d3_in):emu.write_s64(buf_a+8*k,v)
   run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm",[out_a,buf_a,192,1,s6_a])
   for sl in(0,2,4):assert max(abs(emu.read_s64(out_a+sl*192+8*k))/q for k in range(24))<1.18
   for sl in(1,3,5):assert max(abs(emu.read_s64(out_a+sl*192+8*k))/q for k in range(24))<11.25
   d3_jmaps=((0,1,2),(4,5,0),(2,3,4))
   for k in range(24):
    x3=[d3_in[s*24+k]%q for s in range(3)]
    j0,j1,j2=d3_jmaps[k >> 3]
    for sl,kk in enumerate(d6_perm):
     exp_d3=(x3[0]*pow(w6,(kk*j0)%6,q)+x3[1]*pow(w6,(kk*j1)%6,q)+x3[2]*pow(w6,(kk*j2)%6,q))%q
     assert emu.read_s64(out_a+sl*192+8*k)%q==exp_d3
   _d31=run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm",[out_a,buf_a,192,1,s6_a])
   _d32=run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm",[out_a,buf_a,192*17,17,s6_a])
   ir_d6_3=(_d32-_d31)/16.0
   assert ir_d6_3<=prof.ir_dft6_3in_144e and(_d31-ir_d6_3)<=33
   d4_in=[3*q-(k+1) if(k&7)==0 else(-3*q+(k+1) if(k&7)==1 else rng.randint(-3*q,3*q)) for k in range(4*16)]
   for k,v in enumerate(d4_in):emu.write_s64(buf_a+8*k,v)
   run("_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm",[out_a,buf_a,64,1,s6_a])
   for sl in(0,2,4):assert max(abs(emu.read_s64(out_a+sl*64+8*k))/q for k in range(8))<1.18
   for sl in(1,3,5):assert max(abs(emu.read_s64(out_a+sl*64+8*k))/q for k in range(8))<13.20
   d4_scales=[1,1,tw2_d6,tw2_d6,tw4_d6,tw4_d6]
   for k in range(8):
    x4=[d4_in[s*8+k]%q for s in range(4)]
    for sl,kk in enumerate(d6_perm):
     exp_d4=(d4_scales[sl]*sum(x4[j]*pow(w6,(kk*j)%6,q) for j in range(4)))%q
     assert emu.read_s64(out_a+sl*64+8*k)%q==exp_d4
   _d41=run("_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm",[out_a,buf_a,64,1,s6_a])
   _d42=run("_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm",[out_a,buf_a,64*17,17,s6_a])
   ir_d6_4=(_d42-_d41)/16.0
   assert ir_d6_4<=prof.ir_dft6_4in_48e and(_d41-ir_d6_4)<=38
   if p_idx==0:
    ctinv_cert=_verify_ct_inv_3d_and_tab3_moment(q,g)
    seam_cert=_verify_live_zero_f2_seams(emu,run,q,g)
    def _v80ci(sym:str,args:List[int],div:float)->float:
     r=run(sym,args);assert emu.last_ls64_ops==0
     return r/div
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
("_ntt60_w14_16x_bp2b_0bar_madd_v80_asm",[buf_a,64,spec_a,tw_a],8.0,(v80p.ir_bp2b_bar_64e,v80p.ir_bp2b_nobar_64e,v80p.ir_bp2b_nobar_m_64e)),
("_ntt60_w14_16x_idft6_cyc_0bar_sub2q_v80_asm",[buf_a,32,256,spec_a],8.0,(v80p.ir_idft6_48e,)),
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
    for i,sv in enumerate([q,mu,*_shoup_pair(w4p,q,False),*_shoup_pair(mhalf,q,True),*_shoup_pair((w3p-w3i_p)*mhalf,q,False)]):
     emu.write_s64(s12_a+8*i,sv)
    assert _v80ci("_ntt60_w10_fwd12_sd_out0bar_7x_v80_asm",[buf_a,64,s12_a],8.0)<=v80p.ir_fwd12_96e
    for i,sv in enumerate([q,mu,*_shoup_pair(w4i_p,q,False),*_shoup_pair(mhalf,q,True),*_shoup_pair((w3i_p-w3p)*mhalf,q,False)]):
     emu.write_s64(s12_a+8*i,sv)
    assert _v80ci("_ntt60_w15_16x_inv12_gt_crt10_aos80_v80_asm",[buf_a,64,s12_a,out_a],8.0)<=v80p.ir_inv12_crt10_96e
 assert max_ct_bar_q<4.5 and max_ct_nb_p_q<7.5 and max_ct_nb_m_q<7.5 and max_gs_q<1.2 and id6_max_q<7.0
 iv_cert=_verify_26stage_18x_intervals(qs)
 return{
"bp2b_nomov_bar_u8_64e_ir":round(ir_bp2b_bar,2),
"bp2b_nomov_nobar_u8_64e_ir":round(ir_bp2b_nobar,2),
"bp2b_nomov_nobar_m_u8_64e_ir":round(ir_bp2b_nobar_m,2),
"pw_mont_ct_untw_64e_ir":round(ir_pw_ct,2),
"idft6_tw8_48e_ir":round(ir_idft6,2),
"idft6_tw8_live_max_q":round(id6_max_q,3),
"dft6_3in_bar024_144e_ir":round(ir_d6_3,2),
"dft6_4in_bar024_48e_ir":round(ir_d6_4,2),
"fold_mask_surv_8e_ir":round(ir_fold_surv,2),
"fwd12_1mul_bar048_96e_ir":round(ir_fwd12,2),
"inv12_1mul_tw_96e_ir":round(ir_inv12,2),
"inv12_1mul_live_u64_q":[round(i12_min_q,2),round(i12_max_q,2)],
"ct_inv_and_tab3_proof":ctinv_cert,
"zero_f2_live_seams":seam_cert,
"r8_gs_64e_ir":round(ir_r8_gs/4.0,2),
"r8_gs_nv8_64e_ir":round(ir_r8_gs_nv8/4.0,2),
"r8_ct_bar_64e_ir":round(ir_r8_ct_bar/4.0,2),
"r8_ct_bar_nv8_64e_ir":round(ir_r8_ct_bar_nv8/4.0,2),
"r8_ct_nobar_p_64e_ir":round(ir_r8_ct_nb_p/4.0,2),
"r8_ct_nobar_p_nv8_64e_ir":round(ir_r8_ct_nb_p_nv8/4.0,2),
"r8_ct_nobar_m_64e_ir":round(ir_r8_ct_nb_m/4.0,2),
"r8_ct_nobar_m_nv8_64e_ir":round(ir_r8_ct_nb_m_nv8/4.0,2),
"r8_ct_untw_128e_ir":round(ir_ct_untw,2),
"r8_max_q":{
"ct_bar":round(max_ct_bar_q,3),
"ct_nobar_p":round(max_ct_nb_p_q,3),
"ct_nobar_m":round(max_ct_nb_m_q,3),
"gs":round(max_gs_q,3),
},
"interval_proof_26stage_18x":iv_cert,
}
verify_v76_ntt_suite=verify_v81_ntt_suite
from ledger_prob import BLS_P,HEADLINE_D
MASK192=(1 << 192)-1
MASK256=(1 << 256)-1
def _verify_wsd6_dc_shift_toy(qs:List[int])->Dict:
 p=BLS_P
 PI_10=1
 for q in qs:PI_10*=q
 assert math.gcd(PI_10,p)==1
 m_inv=[pow(PI_10//q,-1,q) for q in qs]
 inv8=[pow(8,-1,q) for q in qs]
 pi10_inv_p=pow(PI_10,-1,p)
 alphas=[exact_round_div((1 << 256)*pow(q,-1,p),p)&MASK256 for q in qs]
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
 N1,N2,Pl=8,13,24
 Wov=2*N2-1-Pl
 q0=qs[0]
 rng=random.Random(2026089)
 pf=sorted({2,3}|{df for df in range(2,550) if(q0//HEADLINE_CRT_STEP)%df==0})
 g0=next(x for x in range(2,500) if all(pow(x,(q0-1)//f,q0)!=1 for f in pf))
 z12=pow(g0,(q0-1)//12,q0)
 r_ev=(q0-pow(z12,4,q0))%q0
 z_od=(pow(z12,8,q0)*pow(z12,9,q0))%q0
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
     src=arr[n1*N2+n2]
     nn1=(-n1)%N1 if is_B else n1
     nn2=(N2-1-n2) if is_B else n2
     pi=-1 if is_B else 1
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
 b0,s0=run3(0),run3(123456789)
 invK=pow(96*N1*Pl,-1,q0)
 mism=0
 for n1 in range(N1):
  for j2 in range(Wov+1,N2-Wov):
   for s in range(12):
    cp=cm=0
    for o1 in range(N1):
     for o2 in range(N2):
      A,B=va[o1*N2+o2],vb[((o1-n1)%N1)*N2+((o2+j2)%N2)]
      for j in range(6):
       cp+=A[j]*B[(j-s+3)%6]
       ix=(j-s)%12
       cm+=A[6+j]*(B[6+ix] if ix<6 else -B[6+ix-6])
    if(b0[(s,n1,j2)]*invK)%q0!=(cp+cm)%q0:mism+=1
 diffs={(s0[k]-b0[k])%q0 for k in b0}
 assert mism==0 and diffs=={(8*123456789)%q0}
 c0=rng.randrange(p)
 tau_e=(((c0*pi10_inv_p)%p)<< 192)//p
 lsq=0.5*math.log2(HEADLINE_D)+math.log2(p)-math.log2(12.0)
 def gbig():return int(round(rng.gauss(0.0,1.0)*(2.0**(lsq-int(lsq)))*(2.0**40)))<<(int(lsq)-40)
 md=mt=0
 for ti in range(200):
  rt=0 if ti<20 else(p-1 if ti<40 else rng.randrange(p))
  c1,c2=rt+p*gbig(),rt+p*gbig()
  def rc(ci,cv):
   return[((ci*m_inv[s])%q+8*((cv*m_inv[s]*inv8[s])%q))%q+rng.randint(4,32)*q for s,q in enumerate(qs)]
  a1,a2,a1p,a2p=crt_a(rc(c1,0)),crt_a(rc(c2,0)),crt_a(rc(c1,c0)),crt_a(rc(c2,c0))
  md=max(md,abs(sdist((a2p-a1p)&MASK192,(a2-a1)&MASK192)))
  mt=max(mt,abs(sdist((a1p-a1)&MASK192,tau_e)))
 assert md<=18 and mt<=18
 return{"toy_outputs":len(b0),"mismatches":mism,"unique_shifts":len(diffs),"max_d_ulp":md,"max_tau_ulp":mt,"gcd_pi10_p":1,"tv_ub_log2":-156,"dc_pad_q":0.5,"all_pass":True}
