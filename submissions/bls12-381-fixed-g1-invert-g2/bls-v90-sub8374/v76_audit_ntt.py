from __future__ import annotations
import math
import random
from typing import Dict,List,Tuple
from arm64_emu import ScalarArm64Emu
from ledger import PRIMARY_PROF,V80_PROF
from ledger_prob import HEADLINE_CRT_STEP,V76_18X_PRIME_SCHEDS,V76_CRT10_18X_C_LIST
MASK64=(1<<64)-1
def exact_round_div(num:int,den:int)->int:
 return (num+(den>>1))//den
def center_mod(x:int,q:int)->int:
 r=x%q
 return r-q if r>(q>>1) else r
def _shoup_pair(w:int,q:int,neg_sh:bool=False)->Tuple[int,int]:
 wc=center_mod(w,q)
 sh=exact_round_div(wc<<64,q) if wc>=0 else -exact_round_div((-wc)<<64,q)
 return wc,(-sh if neg_sh else sh)
def _find_g(c:int,q:int)->int:
 pf=sorted({2,3}|{df for df in range(2,550) if c%df==0})
 return next(x for x in range(2,500) if all(pow(x,(q-1)//f,q)!=1 for f in pf))
def _py_r8_ct_ref(vec8:List[int],tw7:List[int],w8:int,q:int)->List[int]:
 bo=[1,tw7[3],tw7[1],tw7[5],tw7[0],tw7[4],tw7[2],tw7[6]]
 r=[(vec8[k]*bo[k])%q for k in range(8)]
 return [sum(r[k]*pow(w8,(j*k)%8,q) for k in range(8))%q for j in range(8)]
def _py_r8_gs_ref(vec8:List[int],tw7:List[int],w8i:int,q:int)->List[int]:
 y=[sum(vec8[k]*pow(w8i,(j*k)%8,q) for k in range(8))%q for j in range(8)]
 bo=[1,tw7[3],tw7[1],tw7[5],tw7[0],tw7[4],tw7[2],tw7[6]]
 return [(y[j]*bo[j])%q for j in range(8)]
def _verify_ct_inv_3d_and_tab5_moment(q:int,g:int)->Dict:
 def br8(x:int,nd:int)->int:
  r=0
  for _ in range(nd):
   r=(r<<3)|(x&7)
   x>>=3
  return r
 def ct_inv(Xb:List[int],M:int,wMi:int,a_in:int,chk_u:bool=False)->List[int]:
  nd=(M.bit_length()-1)//3
  w8i=pow(wMi,M//8,q)
  arr=list(Xb)
  for s in range(nd):
   m=1<<(3*s)
   ast=pow(a_in,1<<(3*(nd-1-s)),q)
   ws=pow(wMi,M//(8*m),q)
   if s==0 and chk_u:
    assert ast==1
   out=list(arr)
   fz=8*m
   for blk in range(0,M,fz):
    for j in range(m):
     ha=(ast*pow(ws,j,q))%q
     r=[(arr[blk+j+k*m]*pow(ha,k,q))%q for k in range(8)]
     for u in range(8):
      out[blk+j+u*m]=sum(r[k]*pow(w8i,(u*k)%8,q) for k in range(8))%q
   arr=out
  return arr
 rng=random.Random(7676)
 Ld=768
 Wd=pow(g,(q-1)//Ld,q)
 Wid=pow(Wd,-1,q)
 W3i=pow(Wid,256,q)
 ax=pow(Wid,3,q)
 W4i=pow(ax,64,q)
 a=[rng.randrange(q) for _ in range(Ld)]
 b=[rng.randrange(q) for _ in range(Ld)]
 def dft768(x:List[int])->List[int]:
  W3=pow(Wd,256,q)
  W256=pow(Wd,3,q)
  T=[[sum(x[(256*n3+513*hb)%Ld]*pow(W3,(n3*k3)%3,q) for n3 in range(3))%q for hb in range(256)] for k3 in range(3)]
  Y=[0]*Ld
  for k3 in range(3):
   R=[[sum(T[k3][16*r+c]*pow(W256,(16*r*kr)%256,q) for r in range(16))%q for c in range(16)] for kr in range(16)]
   for kr in range(16):
    for kc in range(16):
     fa=kr+16*kc
     Y[(256*k3+513*fa)%Ld]=sum(R[kr][c]*pow(W256,(c*fa)%256,q) for c in range(16))%q
  return Y
 YA,YB=dft768(a),dft768(b)
 C=[(YA[k]*YB[k])%q for k in range(Ld)]
 Ca=[[[[C[(256*k3+513*(k4+4*ko1+32*ko2))%Ld] for ko2 in range(8)] for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
 T2=[[[ct_inv(Ca[k3][k4][ko1],8,pow(ax,32,q),1,True) for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
 T1=[[[[0]*8 for _ in range(8)] for _ in range(4)] for _ in range(3)]
 for o2 in range(8):
  ai=pow(ax,4*o2,q)
  for k3 in range(3):
   for k4 in range(4):
    res=ct_inv([T2[k3][k4][ko1][o2] for ko1 in range(8)],8,pow(ax,32,q),ai)
    for o1 in range(8):
     T1[k3][k4][o1][o2]=res[o1]
 Vd=[0]*Ld
 fc=pow(2*Ld,-1,q)
 for o1 in range(8):
  for o2 in range(8):
   twb=pow(ax,o2+8*o1,q)
   M12=[[(T1[k3][k4][o1][o2]*pow(twb,k4,q))%q for k4 in range(4)] for k3 in range(3)]
   A4=[[sum(M12[k3][k4]*pow(W4i,(c4*k4)%4,q) for k4 in range(4))%q for c4 in range(4)] for k3 in range(3)]
   for c3 in range(3):
    for c4 in range(4):
     Vd[(256*c3+513*(o2+8*o1+64*c4))%Ld]=(2*sum(A4[k3][c4]*pow(W3i,(c3*k3)%3,q) for k3 in range(3))*fc)%q
 for idx in range(0,Ld,37):
  assert Vd[idx]==sum(a[j]*b[(idx-j)%Ld] for j in range(Ld))%q
 L3=3072
 W3k=pow(g,(q-1)//L3,q)
 dl=pow(W3k,-1,q)
 W6i=pow(dl,512,q)
 dn=pow(dl,3,q)
 a3=[rng.randrange(q) for _ in range(L3)]
 b3=[rng.randrange(q) for _ in range(L3)]
 def dft3072(x:List[int])->List[int]:
  W3f=pow(W3k,1024,q)
  W1024=pow(W3k,3,q)
  W64=pow(W1024,16,q)
  pw3=[1,W3f,(W3f*W3f)%q]
  ck=[1]*64
  for i in range(1,64):ck[i]=(ck[i-1]*W64)%q
  cl=[1]*1024
  for i in range(1,1024):cl[i]=(cl[i-1]*W1024)%q
  T=[[(x[(2049*dk)%L3]+x[(1024+2049*dk)%L3]*pw3[k3]+x[(2048+2049*dk)%L3]*pw3[(2*k3)%3])%q for dk in range(1024)] for k3 in range(3)]
  Y=[0]*L3
  for k3 in range(3):
   tk=T[k3]
   R=[[sum(tk[16*r+c]*ck[(r*kr)&63] for r in range(64))%q for c in range(16)] for kr in range(64)]
   for kr in range(64):
    rk=R[kr]
    for kc in range(16):
     fb=kr+64*kc
     Y[(1024*k3+2049*fb)%L3]=sum(rk[c]*cl[(c*fb)&1023] for c in range(16))%q
  return Y
 Y3A,Y3B=dft3072(a3),dft3072(b3)
 C3=[(Y3A[k]*Y3B[k])%q for k in range(L3)]
 bq=pow(dn,2,q)
 W8i=pow(bq,64,q)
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
     hc=ct_inv([U2b[n1][p2a][p1] for p2a in range(8)],8,W8i,pow(bq,8*n1,q))
     for n2a in range(8):
      U2b[n1][n2a][p1]=hc[n2a]
    for n2a in range(8):
     hd=ct_inv([U2b[n1][n2a][p1] for p1 in range(8)],8,W8i,pow(bq,n1+8*n2a,q))
     for n2b in range(8):
      Z6[k3][k2][n2b][n2a][n1]=hd[n2b]
 V3=[0]*L3
 do=pow(2*L3,-1,q)
 W3p=pow(W3i,-1,q)
 dq=(W3i-W3p)%q
 for n2b in range(8):
  for n2a in range(8):
   for n1 in range(8):
    dd=n1+8*n2a+64*n2b
    w_n=pow(dn,dd,q)
    xe0,xe1,xe2=Z6[0][0][n2b][n2a][n1],Z6[1][0][n2b][n2a][n1],Z6[2][0][n2b][n2a][n1]
    se,de=(xe1+xe2)%q,(xe1-xe2)%q
    dwe=(de*dq)%q
    e0,t0e=(2*(xe0+se))%q,(2*xe0-se)%q
    ev=[e0,(t0e+dwe)%q,(t0e-dwe)%q]
    xo0,xo1,xo2=Z6[0][1][n2b][n2a][n1],Z6[1][1][n2b][n2a][n1],Z6[2][1][n2b][n2a][n1]
    x0w,sow,dwo=(xo0*w_n)%q,((xo1+xo2)*w_n)%q,((xo1-xo2)*((dq*w_n)%q))%q
    o0,t0o=(2*(x0w+sow))%q,(2*x0w-sow)%q
    od=[o0,(t0o+dwo)%q,(t0o-dwo)%q]
    for c3 in range(3):
     V3[(1024*c3+2049*dd)%L3]=((ev[c3]+od[c3])*do)%q
     V3[(1024*c3+2049*(dd+512))%L3]=((ev[c3]-od[c3])*do)%q
 for idx in range(0,L3,193):
  assert V3[idx]==sum(a3[j]*b3[(idx-j)%L3] for j in range(L3))%q
 def _r8_gs_st(arr,m,ws,w8_tab):
  M_l=len(arr);out=[0]*M_l
  an=[1]*m
  for j in range(1,m):an[j]=(an[j-1]*ws)%q
  for blk in range(0,M_l,8*m):
   for j in range(m):
    v0,v1,v2,v3,v4,v5,v6,v7=(arr[blk+j+k*m] for k in range(8))
    h3=an[j]
    bp=1
    for u in range(8):
     w_r=w8_tab[u]
     yv=(v0+v1*w_r[1]+v2*w_r[2]+v3*w_r[3]+v4*w_r[4]+v5*w_r[5]+v6*w_r[6]+v7*w_r[7])%q
     out[blk+j+u*m]=(yv*bp)%q
     bp=(bp*h3)%q
  return out
 for a8,ay,fe in ((64,2,64),(4096,4,16)):
  wMc=pow(g,(q-1)//a8,q);dv=pow(wMc,-1,q);w8c=pow(wMc,a8//8,q);ff=pow(dv,a8//8,q)
  fg=[[pow(w8c,(u*k)%8,q) for k in range(8)] for u in range(8)]
  fh=[[pow(ff,(u*k)%8,q) for k in range(8)] for u in range(8)]
  a_c=pow(g,(q-1)//(64*a8)*13,q)
  cm=[1]*(2*a8)
  for e_i in range(1,2*a8):cm[e_i]=(cm[e_i-1]*a_c)%q
  xc=[rng.randrange(q) for _ in range(a8)];yc=[rng.randrange(q) for _ in range(a8)]
  def _ct_f(v):
   cur=[v[br8(i,ay)] for i in range(a8)]
   for s in range(ay):
    m=1<<(3*s);ast=pow(a_c,1<<(3*(ay-1-s)),q);ws=pow(wMc,a8//(8*m),q)
    an=[ast]*m
    for j in range(1,m):an[j]=(an[j-1]*ws)%q
    out=[0]*a8
    for blk in range(0,a8,8*m):
     for j in range(m):
      bt=an[j]
      bp=1;rr=[0]*8
      for k in range(8):
       rr[k]=(cur[blk+j+k*m]*bp)%q
       bp=(bp*bt)%q
      r0,r1,r2,r3,r4,r5,r6,r7=rr
      for u in range(8):
       w_r=fg[u]
       out[blk+j+u*m]=(r0+r1*w_r[1]+r2*w_r[2]+r3*w_r[3]+r4*w_r[4]+r5*w_r[5]+r6*w_r[6]+r7*w_r[7])%q
    cur=out
   return cur
  g0,g1=_ct_f(xc),_ct_f(yc)
  cn=[(g0[i]*g1[i])%q for i in range(a8)]
  for s in range(ay-1,-1,-1):
   m=1<<(3*s)
   cn=_r8_gs_st(cn,m,1 if s==0 else pow(dv,a8//(8*m),q),fh)
  Z_c=[cn[br8(i,ay)] for i in range(a8)]
  fi=pow(a8,-1,q)
  fj=max(1,a8//fe)
  for idx in range(0,a8,fj):
   ref=sum(xc[j]*yc[(idx-j)%a8]*cm[j+((idx-j)%a8)] for j in range(a8))%q
   assert (Z_c[idx]*fi)%q==ref
 ks=[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]
 dr=[]
 for i1,r1 in enumerate(ks):
  for i2,r2 in enumerate(ks):
   if i2==i1:continue
   for i3,r3 in enumerate(ks):
    if i3==i1 or i3==i2:continue
    for i4,r4 in enumerate(ks):
     if i4==i1 or i4==i2 or i4==i3:continue
     if (((r1[0]==r2[0] and r3[0]==r4[0]) or (r1[0]==r3[0] and r2[0]==r4[0]) or (r1[0]==r4[0] and r2[0]==r3[0])) and ((r1[1]==r2[1] and r3[1]==r4[1]) or (r1[1]==r3[1] and r2[1]==r4[1]) or (r1[1]==r4[1] and r2[1]==r3[1])) and ((r1[2]==r2[2] and r3[2]==r4[2]) or (r1[2]==r3[2] and r2[2]==r4[2]) or (r1[2]==r4[2] and r2[2]==r3[2]))):
      dr.append((i1,i2,i3,i4))
 for t_i in range(8):
  qv=[0.5 if t_i==0 else rng.random() for _ in range(27)]
  mu=sum(qv)
  lhs=sum((qv[a]*qv[b]*qv[c]*qv[d])**0.75 for a,b,c,d in dr)
  assert lhs<=(3**3-3)*mu*mu+1e-9
 # 512-pt (8^3) bit-exact proof: Forward DIT (on rev8) -> pw -> In-place ALL-CT Inverse DIT (on natural order) == exact cyclic conv!
 _q512=272*HEADLINE_CRT_STEP+1;_g512=next(g for g in range(2,200) if all(pow(g,(_q512-1)//pf,_q512)!=1 for pf in (2,3,17)))
 _w512=pow(_g512,(_q512-1)//512,_q512);_wi512=pow(_w512,-1,_q512);_w8f=pow(_w512,64,_q512);_w8i=pow(_wi512,64,_q512)
 _wf=[[pow(_w8f,r*c,_q512) for c in range(8)] for r in range(8)]
 _wi=[[pow(_w8i,r*c,_q512) for c in range(8)] for r in range(8)]
 _br=[br8(i,3) for i in range(512)]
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
      _row=_wf[r];_arr[_i+_j+r*_st]=(_v[0]*_row[0]+_v[1]*_row[1]+_v[2]*_row[2]+_v[3]*_row[3]+_v[4]*_row[4]+_v[5]*_row[5]+_v[6]*_row[6]+_v[7]*_row[7])%_q512
 _P5=[(_U5[i]*_T5[i])%_q512 for i in range(512)]
 for _k in range(3):
  _st=1<<(3*_k);_m=_st*8;_wm=pow(_wi512,512//_m,_q512)
  _tws=[[pow(_wm,_j*r,_q512) for r in range(8)] for _j in range(_st)]
  for _i in range(0,512,_m):
   for _j in range(_st):
    _tw=_tws[_j];_ix=[_br[_i+_j+r*_st] for r in range(8)];_v=[(_P5[_ix[r]]*_tw[r])%_q512 for r in range(8)]
    for r in range(8):
     _row=_wi[r];_P5[_ix[r]]=(_v[0]*_row[0]+_v[1]*_row[1]+_v[2]*_row[2]+_v[3]*_row[3]+_v[4]*_row[4]+_v[5]*_row[5]+_v[6]*_row[6]+_v[7]*_row[7])%_q512
 _inv512=pow(512,-1,_q512)
 for _idx in range(0,512,32):
  _ref=sum(_u5[j]*_t5[(_idx-j)%512] for j in range(512))%_q512
  assert (_P5[_br[_idx]]*_inv512)%_q512==_ref,"ALL-CT ip2b 512-pt cyclic conv mismatch!"
 return {"ct_inv_768_bitexact":True,"hybrid_ct_3072_bitexact":True,"allct_ip2b_512_bitexact":True,"tab5_boxnorm_4th_moment_ok":True}
def _verify_26stage_18x_intervals(qs:List[int])->Dict:
 assert len(qs)==len(V76_18X_PRIME_SCHEDS)==10
 def add_iv(a,b):return (a[0]+b[0],a[1]+b[1])
 def sub_iv(a,b):return (a[0]-b[1],a[1]-b[0])
 def neg_iv(a):return (-a[1],-a[0])
 def mul2_iv(a):return (2.0*a[0],2.0*a[1])
 def union_iv(*ivs):return (min(x[0] for x in ivs),max(x[1] for x in ivs))
 def mx_iv(*ivs):return max(max(abs(x[0]),abs(x[1])) for x in ivs)
 def bar_pos(a,qv):
  mu=exact_round_div(1<<64,qv)
  e=mx_iv(a)*(abs(mu*qv-(1<<64))/(1<<64))
  return (-e,1.0+e)
 def bar_neg(a,qv):
  mu=exact_round_div(1<<64,qv)
  e=mx_iv(a)*(abs(mu*qv-(1<<64))/(1<<64))
  return (-1.0-e,e)
 def shoup_iv(a,H,is_madd:bool):
  e=mx_iv(a)/(4.0*H)
  return (-1.0-e,e) if is_madd else (-e,1.0+e)
 def step_ct_lanes(qv,H,in_iv,bar_r0:bool,pol:int):
  r0=bar_pos(in_iv,qv) if bar_r0 else in_iv
  sp,sn=shoup_iv(in_iv,H,False),shoup_iv(in_iv,H,True)
  if pol==1:
   r4,r2,r6,r1,r5,r3,r7=sn,sp,sn,sp,sn,sp,sn
   eo,ep,f6,f7=True,True,False,False
  else:
   r4,r2,r6,r1,r5,r3,r7=sp,sn,sp,sn,sp,sn,sp
   eo,ep,f6,f7=False,False,True,True
  a0,b0=add_iv(r0,r4),sub_iv(r0,r4)
  a2,b2=add_iv(r2,r6),sub_iv(r2,r6)
  b2w=shoup_iv(b2,H,eo)
  u0,u1=add_iv(a0,a2),sub_iv(a0,a2)
  a1,b1=add_iv(r1,r5),sub_iv(r1,r5)
  a3,b3=add_iv(r3,r7),sub_iv(r3,r7)
  v0,v1=add_iv(a1,a3),sub_iv(a1,a3)
  v1w=shoup_iv(v1,H,ep)
  y0,y4=add_iv(u0,v0),sub_iv(u0,v0)
  y2,y6=add_iv(u1,v1w),sub_iv(u1,v1w)
  e0,e1=add_iv(b0,b2w),sub_iv(b0,b2w)
  dp,dm=add_iv(b1,b3),sub_iv(b1,b3)
  tp,tm=shoup_iv(dp,H,f6),shoup_iv(dm,H,f7)
  d2,d3=add_iv(tp,tm),sub_iv(tp,tm)
  y1,y5=add_iv(e0,d2),sub_iv(e0,d2)
  y3,y7=add_iv(e1,d3),sub_iv(e1,d3)
  co=(r0,a0,b0,a2,b2,b2w,u0,u1,a1,b1,a3,b3,v0,v1,v1w,y0,y4,y2,y6,e0,e1,dp,dm,tp,tm,d2,d3,y1,y5,y3,y7)
  return max(mx_iv(in_iv),mx_iv(*co)),(y0,y1,y2,y3,y4,y5,y6,y7)
 def step_ct(qv,H,in_iv,bar_r0:bool,pol:int):
  pk,ys=step_ct_lanes(qv,H,in_iv,bar_r0,pol)
  return pk,union_iv(*ys)
 def step_bo2_3in(qv,H,in_iv):
  return step_ct_lanes(qv,H,in_iv,True,1)
 def step_bo2_4in(qv,H,in_iv):
  pk,ys=step_ct_lanes(qv,H,in_iv,True,1)
  y0,y1,y2,y3,y4,y5,y6,y7=ys
  dw=(bar_pos(y0,qv),(y1[0]-1.0,y1[1]-1.0),y2,(y3[0]-1.0,y3[1]-1.0),bar_pos(y4,qv),y5,y6,(y7[0]-1.0,y7[1]-1.0),)
  return max(pk,mx_iv(*dw)),dw
 def step_dft6_3in_bar024(qv,H,a_iv):
  s02=add_iv(a_iv,a_iv)
  d02=sub_iv(a_iv,a_iv)
  t2=shoup_iv(a_iv,H,False)
  e2=sub_iv(d02,t2)
  e1=add_iv(a_iv,t2)
  dx=add_iv(s02,a_iv)
  y0=bar_pos(dx,qv)
  y1=sub_iv(y0,mul2_iv(a_iv))
  dy=neg_iv(a_iv)
  t1=shoup_iv(a_iv,H,False)
  o1=sub_iv(dy,t1)
  u4=add_iv(e1,o1)
  u5=sub_iv(e1,o1)
  y4=bar_pos(u4,qv)
  y5=u5
  u2=add_iv(e2,t1)
  u3=sub_iv(e2,t1)
  y2=bar_pos(u2,qv)
  y3=u3
  cp=shoup_iv(d02,H,False)
  dz=sub_iv(cp,a_iv)
  e3=add_iv(a_iv,cp)
  e4=neg_iv(e3)
  e5=add_iv(dz,a_iv);cq=bar_pos(e5,qv);e6=sub_iv(cq,mul2_iv(a_iv))
  e7=add_iv(e4,a_iv);cr=bar_pos(e7,qv);e8=sub_iv(cr,mul2_iv(a_iv))
  pk=mx_iv(a_iv,mul2_iv(a_iv),s02,d02,t2,e2,e1,dx,y0,y1,dy,t1,mul2_iv(t1),o1,mul2_iv(o1),u4,u5,y4,y5,u2,u3,y2,y3,cp,dz,e3,e4,e5,cq,e6,e7,cr,e8,)
  return pk,union_iv(y0,y2,y4,cq,cr),union_iv(y1,y3,y5,e6,e8)
 def step_dft6_4in_bar024(qv,H,a_iv):
  s02=add_iv(a_iv,a_iv)
  d02=sub_iv(a_iv,a_iv)
  t2=shoup_iv(a_iv,H,False)
  e2=sub_iv(d02,t2)
  e1=add_iv(a_iv,t2)
  s13=add_iv(a_iv,a_iv)
  d31=sub_iv(a_iv,a_iv)
  t1=shoup_iv(a_iv,H,False)
  o1=sub_iv(d31,t1)
  u4=add_iv(e1,o1)
  u5=sub_iv(e1,o1)
  u4w=shoup_iv(u4,H,False)
  u5w=shoup_iv(u5,H,False)
  y4=bar_pos(u4w,qv)
  y5=u5w
  o2=add_iv(a_iv,t1)
  u2=add_iv(e2,o2)
  u3=sub_iv(e2,o2)
  u2w=shoup_iv(u2,H,False)
  u3w=shoup_iv(u3,H,False)
  y2=bar_pos(u2w,qv)
  y3=u3w
  u0=add_iv(s02,s13)
  y1=sub_iv(s02,s13)
  y0=bar_pos(u0,qv)
  pk=mx_iv(a_iv,mul2_iv(a_iv),s02,d02,t2,e2,e1,s13,mul2_iv(s13),d31,t1,o1,mul2_iv(o1),u4,u5,u4w,u5w,y4,y5,o2,mul2_iv(o2),u2,u3,u2w,u3w,y2,y3,u0,y1,y0,)
  return pk,union_iv(y0,y2,y4),union_iv(y1,y3,y5)
 def _r8_untw_body(H,r):
  a0,b0=add_iv(r,r),sub_iv(r,r)
  a2,b2=add_iv(r,r),sub_iv(r,r)
  b2w=shoup_iv(b2,H,False)
  u0,u1=add_iv(a0,a2),sub_iv(a0,a2)
  a1,b1=add_iv(r,r),sub_iv(r,r)
  a3,b3=add_iv(r,r),sub_iv(r,r)
  v0,v1=add_iv(a1,a3),sub_iv(a1,a3)
  v1w=shoup_iv(v1,H,False)
  y0,y4=add_iv(u0,v0),sub_iv(u0,v0)
  y2,y6=add_iv(u1,v1w),sub_iv(u1,v1w)
  e0,e1=add_iv(b0,b2w),sub_iv(b0,b2w)
  dp,dm=add_iv(b1,b3),sub_iv(b1,b3)
  tp,tm=shoup_iv(dp,H,False),shoup_iv(dm,H,False)
  d2,d3=add_iv(tp,tm),sub_iv(tp,tm)
  y1,y5=add_iv(e0,d2),sub_iv(e0,d2)
  y3,y7=add_iv(e1,d3),sub_iv(e1,d3)
  co=(a0,b0,a2,b2,b2w,u0,u1,a1,b1,a3,b3,v0,v1,v1w,y0,y4,y2,y6,e0,e1,dp,dm,tp,tm,d2,d3,y1,y5,y3,y7)
  return max(mx_iv(r),mx_iv(*co)),(y0,y1,y2,y3,y4,y5,y6,y7)
 def step_ct_untw(qv,H,in_iv):
  pk,ys=_r8_untw_body(H,in_iv)
  return pk,union_iv(*ys)
 def step_gs(qv,H,in_iv):
  pk,ys=_r8_untw_body(H,in_iv)
  return pk,union_iv(bar_pos(ys[0],qv),shoup_iv(union_iv(*ys[1:]),H,False))
 def run_tags(qv,H,iv,tags,wp_cur):
  for tag in tags:
   if tag=="ct_untw":
    pk,iv=step_ct_untw(qv,H,iv)
   elif tag in ("ct_bar","bp2b","bo2_bar"):
    pk,iv=step_ct(qv,H,iv,True,1)
   elif tag in ("ct_nb_p","bp2b_nobar","ct_tr8_nobar"):
    pk,iv=step_ct(qv,H,iv,False,1)
   elif tag in ("ct_nb_m","bp2b_nobar_m"):
    pk,iv=step_ct(qv,H,iv,False,-1)
   else:
    raise AssertionError(f"Unknown stage tag: {tag!r}")
   wp_cur=max(wp_cur,pk)
  return wp_cur,iv
 br=1e9
 bs=0.0
 bu=0.0
 bv=0.0
 bw=0.0
 bx=0.0
 by=0.0
 bz=1e9
 c1=0.0
 c5=1e9
 for idx,(c,qv,sc) in enumerate(zip(V76_CRT10_18X_C_LIST,qs,V76_18X_PRIME_SCHEDS)):
  assert sc["c"]==c and qv==c*HEADLINE_CRT_STEP+1
  H=((1<<63)-1)/qv
  wp=0.0
  ao=bar_pos((-4.0,4.0),qv)
  c0=add_iv(ao,ao)
  c2=sub_iv(ao,ao)
  sw4=shoup_iv(ao,H,False)
  eq,er=add_iv(ao,sw4),sub_iv(ao,sw4)
  c13=union_iv(eq,er)
  ar=mx_iv(c0,c2,sw4,eq,er)
  s0=add_iv(c0,c0);d0=sub_iv(c0,c0);w0=shoup_iv(d0,H,False)
  cs=add_iv(c0,c0);e9=add_iv(s0,s0)
  ea=add_iv(cs,e9)
  m0=sub_iv(cs,s0);es,et=add_iv(m0,w0),sub_iv(m0,w0)
  ar=max(ar,mx_iv(s0,d0,w0,cs,e9,ea,m0,es,et))
  ct=union_iv(bar_pos(ea,qv),bar_pos(es,qv),bar_pos(et,qv))
  eb=[]
  for ci in (c2,c13):
   si=add_iv(ci,ci);di=sub_iv(ci,ci);wi=shoup_iv(di,H,False)
   dc=add_iv(ci,ci);eu=add_iv(si,si)
   y0i=add_iv(dc,eu)
   mi=sub_iv(dc,si);y1i,y2i=add_iv(mi,wi),sub_iv(mi,wi)
   ar=max(ar,mx_iv(si,di,wi,dc,eu,y0i,mi,y1i,y2i))
   eb.extend([y0i,y1i,y2i])
  cu=union_iv(*eb)
  wp=max(wp,ar);bu=max(bu,ar)
  wp,ct=run_tags(qv,H,ct,sc["bo1_u"]+sc["bo2_u"],wp)
  wp,cu=run_tags(qv,H,cu,sc["bo1_t"]+sc["bo2_t"],wp)
  ec=union_iv(ct,cu)
  g2,ys3=step_bo2_3in(qv,H,ec)
  g3,ys4=step_bo2_4in(qv,H,ec)
  g4,ev3,od3=step_dft6_3in_bar024(qv,H,union_iv(*ys3))
  g5,ev4,od4=step_dft6_4in_bar024(qv,H,union_iv(*ys4))
  wp=max(wp,g2,g3,g4,g5)
  cv=union_iv(ev3,ev4)
  bd=union_iv(od3,od4)
  bv=max(bv,mx_iv(bd))
  wp,cv=run_tags(qv,H,cv,sc["bp1_u"]+sc["bp2a_u"]+sc["bp2b_u"]+(sc["bp2b_u_bot"],),wp)
  wp,bd=run_tags(qv,H,bd,sc["bp1_t"]+sc["bp2a_t"]+sc["bp2b_t"]+(sc["bp2b_t_bot"],),wp)
  ed=max(mx_iv(cv),mx_iv(bd))
  ee=(ed*ed)/(2.0*H)+0.5
  ew,b7=step_ct_untw(qv,H,(-ee,ee))
  bw=max(bw,ew);wp=max(wp,ew)
  wp,ad=run_tags(qv,H,b7,sc["ip2b"]+(sc["ip2b_bot"],)+sc["ip2a_ct"]+sc["ip1_ct"],wp)
  s_e=add_iv(ad,ad);d_e=sub_iv(ad,ad)
  be=bar_pos(s_e,qv);az=bar_neg(ad,qv)
  cw=shoup_iv(d_e,H,False)
  e0=add_iv(add_iv(az,be),add_iv(az,be))
  cx=sub_iv(add_iv(az,az),be)
  e1,e2=add_iv(cx,cw),sub_iv(cx,cw)
  fk=mx_iv(s_e,d_e,be,az,cw,e0,cx,e1,e2)
  s_o=add_iv(ad,ad);d_o=sub_iv(ad,ad)
  bf=shoup_iv(s_o,H,False);b4=shoup_iv(ad,H,False)
  cy=shoup_iv(d_o,H,False)
  o0=add_iv(add_iv(b4,bf),add_iv(b4,bf))
  cz=sub_iv(add_iv(b4,b4),bf)
  o1,o2=add_iv(cz,cy),sub_iv(cz,cy)
  fl=mx_iv(s_o,d_o,bf,b4,cy,o0,cz,o1,o2)
  d1=[add_iv(e0,o0),sub_iv(e0,o0),add_iv(e1,o1),sub_iv(e1,o1),add_iv(e2,o2),sub_iv(e2,o2)]
  ef=max(fk,fl,mx_iv(*d1))
  eg=add_iv(union_iv(*d1),union_iv(*d1))
  eh=mx_iv(eg)
  bx=max(bx,ef)
  by=max(by,eh)
  wp=max(wp,ef,eh)
  wp,bl=run_tags(qv,H,bar_pos(eg,qv),sc["io2"]+sc["io1"]+(sc["io1_bot"],),wp)
  d4=bar_pos(bl,qv)
  ei=shoup_iv(bl,H,False)
  d5=shoup_iv(bl,H,True)
  ej=shoup_iv(bl,H,True)
  lo_p,hi_p=1e9,-1e9
  ae=[]
  for k3 in range(3):
   x0s=(d4[0]+8.0,d4[1]+8.0) if k3==0 else d4
   x2s=(d5[0]+1.0,d5[1]+1.0) if k3==0 else d5
   tt0,tt1=add_iv(x0s,x2s),sub_iv(x0s,x2s)
   tt2,d13=add_iv(ei,ej),sub_iv(ei,ej)
   tt3=shoup_iv(d13,H,False)
   c4=[add_iv(tt0,tt2),add_iv(tt1,tt3),sub_iv(tt0,tt2),sub_iv(tt1,tt3)]
   wp=max(wp,mx_iv(x0s,x2s,tt0,tt1,tt2,d13,tt3,*c4))
   ae.append(c4)
  for c4i in range(4):
   s3=add_iv(ae[1][c4i],ae[2][c4i])
   d3=shoup_iv(sub_iv(ae[1][c4i],ae[2][c4i]),H,False)
   y0=add_iv(add_iv(ae[0][c4i],s3),add_iv(ae[0][c4i],s3))
   mt=sub_iv(add_iv(ae[0][c4i],ae[0][c4i]),s3)
   y1,y2=add_iv(mt,d3),sub_iv(mt,d3)
   lo_p=min(lo_p,y0[0],y1[0],y2[0])
   hi_p=max(hi_p,y0[1],y1[1],y2[1])
  assert wp<H and lo_p>=2.0 and hi_p<=2.0*H-2.0,f"p{idx} failed: wp={wp:.3f} H={H:.3f} inv12=[{lo_p:.2f},{hi_p:.2f}]"
  bs=max(bs,wp)
  br=min(br,H-wp)
  bz=min(bz,lo_p)
  c1=max(c1,hi_p)
  c5=min(c5,2.0*H-hi_p)
 mm_floor4=math.floor(br*10000.0)/10000.0
 assert mm_floor4>=0.45,f"Tight signed margin: {mm_floor4}"
 return {"primes_checked":len(qs),"barrett_model":"exact_arm64_smulh_floor_0_1q","worst_peak_q_ceil4":math.ceil(bs*10000.0)/10000.0,"min_margin_q_floor4":mm_floor4,"fwd12_1mul_peak_q_ceil4":math.ceil(bu*10000.0)/10000.0,"dft6_odd_hull_peak_q_ceil4":math.ceil(bv*10000.0)/10000.0,"pw_mont_peak_q_ceil4":math.ceil(bw*10000.0)/10000.0,"idft6_1mul_hybrid_peak_q_ceil4":math.ceil(bx*10000.0)/10000.0,"fold_mask_prebar_peak_q_ceil4":math.ceil(by*10000.0)/10000.0,"inv12_1mul_u64_lo_q_floor4":math.floor(bz*10000.0)/10000.0,"inv12_1mul_u64_hi_q_ceil4":math.ceil(c1*10000.0)/10000.0,"inv12_1mul_u64_hi_margin_q_floor4":math.floor(c5*10000.0)/10000.0,"all_pass":True,}
def verify_v76_ntt_suite(emu:ScalarArm64Emu,syms:Dict[str,Tuple],qs:List[int],quick:bool=True,)->Dict:
 prof=PRIMARY_PROF
 v80p=V80_PROF
 rng=random.Random(20267618)
 def run(sym:str,args:List[int])->int:
  ins,lbl=syms[sym]
  init_sp=(4<<20)-4096+48
  emu.sp=init_sp
  ir=emu.run(ins,lbl,sym,args)
  assert emu.sp==init_sp,f"SP mismatch after {sym}: {hex(emu.sp)} != {hex(init_sp)}"
  return ir
 a5,a6,a4,a7=0x70000,0x71000,0x72000,0x78000
 b8=b9=ba=bb=0.0
 c6=c7=c8=c9=ca=ir_gs_untw=0
 cb=cc=ds=cd=ce=cf=cg=0
 dt=0.0
 bc=0.0
 ch=1e9
 cj=0.0
 du=None
 for af,(c,q) in enumerate(zip(V76_CRT10_18X_C_LIST,qs)):
  mu=exact_round_div(1<<64,q)
  g=_find_g(c,q)
  w8=pow(g,(q-1)//8,q);w8i=pow(w8,-1,q)
  bg=(q+1)//2
  w4=pow(w8,2,q);w8p=((w8+pow(w8,3,q))*bg)%q;w8m=((w8-pow(w8,3,q))*bg)%q
  w4i=pow(w8i,2,q);fm=((w8i+pow(w8i,3,q))*bg)%q;fn=((w8i-pow(w8i,3,q))*bg)%q
  w6=pow(g,(q-1)//6,q);w6i=pow(w6,-1,q)
  w3p=pow(g,(q-1)//3,q);ap=pow(w3p,-1,q)
  w4p=pow(g,(q-1)//4,q);bh=pow(w4p,-1,q)
  ac=[pow(g,(q-1)//64*(k+1),q) for k in range(7)]
  bi=[True,False,True,False,True,False,True]
  fo=[not x for x in bi]
  for k in range(7):
   wc,sh=_shoup_pair(ac[k],q,neg_sh=bi[k])
   emu.write_s64(a6+16*k,wc);emu.write_s64(a6+16*k+8,sh)
  ek=[q,mu,*_shoup_pair(w4,q,True),*_shoup_pair(w8p,q,False),*_shoup_pair(w8m,q,False)]
  for i,sv in enumerate(ek):
   emu.write_s64(a5+8*i,sv)
  ag=[rng.randint(-3*q,3*q) for _ in range(256)]
  for i,v in enumerate(ag):
   emu.write_s64(a4+8*i,v)
  fp=run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm",[a4,4,256,a6,a5,1])
  for blk in range(32):
   ab=[emu.read_s64(a4+8*(blk+32*l)) for l in range(8)]
   aq=_py_r8_ct_ref([ag[blk+32*l] for l in range(8)],ac,w8,q)
   for g_v,e_v in zip(ab,aq):
    assert g_v%q==e_v
    b8=max(b8,abs(g_v)/q)
  if af==0:
   for i in range(512):emu.write_s64(a4+8*i,ag[i&255])
   c7=run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm",[a4,8,512,a6,a5,1])-fp
   _b32_1=run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm",[a4,32,2048,a6,a5,1])
   _b32_2=run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm",[a4,32,2048,a6,a5,2])
   assert (_b32_2-_b32_1)<=8*prof.ir_r8_ct_bar_m32_256e
  for i,v in enumerate(ag):emu.write_s64(a4+8*i,v)
  fq=run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm",[a4,4,256,a6,a5,1])
  for blk in range(32):
   ab=[emu.read_s64(a4+8*(blk+32*l)) for l in range(8)]
   aq=_py_r8_ct_ref([ag[blk+32*l] for l in range(8)],ac,w8,q)
   for g_v,e_v in zip(ab,aq):
    assert g_v%q==e_v
    b9=max(b9,abs(g_v)/q)
  if af==0:
   for i in range(512):emu.write_s64(a4+8*i,ag[i&255])
   c8=run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm",[a4,8,512,a6,a5,1])-fq
   _n32_1=run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm",[a4,32,2048,a6,a5,1])
   _n32_2=run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm",[a4,32,2048,a6,a5,2])
   assert (_n32_2-_n32_1)<=8*prof.ir_r8_ct_nobar_m32_256e
  for k in range(7):
   wc,sh=_shoup_pair(ac[k],q,neg_sh=fo[k])
   emu.write_s64(a6+16*k,wc);emu.write_s64(a6+16*k+8,sh)
  fr=[q,mu,*_shoup_pair(w4,q,False),*_shoup_pair(w8p,q,True),*_shoup_pair(w8m,q,True)]
  for i,sv in enumerate(fr):emu.write_s64(a5+8*i,sv)
  for i,v in enumerate(ag):emu.write_s64(a4+8*i,v)
  fs=run("_ntt60_v69_16x_r8_ct_nobar_m_u4_ls64_asm",[a4,4,256,a6,a5,1])
  for blk in range(32):
   ab=[emu.read_s64(a4+8*(blk+32*l)) for l in range(8)]
   aq=_py_r8_ct_ref([ag[blk+32*l] for l in range(8)],ac,w8,q)
   for g_v,e_v in zip(ab,aq):
    assert g_v%q==e_v
    ba=max(ba,abs(g_v)/q)
  if af==0:
   for i in range(512):emu.write_s64(a4+8*i,ag[i&255])
   c9=run("_ntt60_v69_16x_r8_ct_nobar_m_u4_ls64_asm",[a4,8,512,a6,a5,1])-fs
   _m32_1=run("_ntt60_v69_16x_r8_ct_nobar_m_u4_ls64_asm",[a4,32,2048,a6,a5,1])
   _m32_2=run("_ntt60_v69_16x_r8_ct_nobar_m_u4_ls64_asm",[a4,32,2048,a6,a5,2])
   assert (_m32_2-_m32_1)<=8*prof.ir_r8_ct_nobar_m32_256e
  bj=[pow(ac[k],-1,q) for k in range(7)]
  for k in range(7):
   wc,sh=_shoup_pair(bj[k],q,neg_sh=False)
   emu.write_s64(a6+16*k,wc);emu.write_s64(a6+16*k+8,sh)
  d6=[q,mu,*_shoup_pair(w4i,q,False),*_shoup_pair(fm,q,False),*_shoup_pair(fn,q,False)]
  for i,sv in enumerate(d6):emu.write_s64(a5+8*i,sv)
  d7=[rng.randint(-q,q) for _ in range(256)]
  for i,v in enumerate(d7):emu.write_s64(a4+8*i,v)
  ft=run("_ntt60_v65_16x_r8_gs_u4_ls64_asm",[a4,4,256,a6,a5,1])
  for blk in range(32):
   ab=[emu.read_s64(a4+8*(blk+32*l)) for l in range(8)]
   aq=_py_r8_gs_ref([d7[blk+32*l] for l in range(8)],bj,w8i,q)
   for g_v,e_v in zip(ab,aq):
    assert g_v%q==e_v
    bb=max(bb,abs(g_v)/q)
  if af==0:
   for i in range(512):emu.write_s64(a4+8*i,d7[i&255])
   c6=run("_ntt60_v65_16x_r8_gs_u4_ls64_asm",[a4,8,512,a6,a5,1])-ft
  d8=0x7E000
  el=(ap-w3p)%q
  d9=pow(g,rng.randrange(1,q-1),q)
  fu=(d9*el)%q
  for i,sv in enumerate([q,mu,*_shoup_pair(el,q,False),*_shoup_pair(d9,q,False),*_shoup_pair(fu,q,False)]):
   emu.write_s64(d8+8*i,sv)
  da=[[8*q-1-aw if l==0 else (-8*q+1+aw if l==1 else rng.randint(-int(8.0*q),int(8.0*q))) for l in range(32)] for aw in range(6)]
  for b5 in range(6):
   for l in range(32):emu.write_s64(a4+b5*256+8*l,da[b5][l])
  fv=run("_ntt60_v79_18x_idft6_1mul_ct_tw_u2_ls64_asm",[a4,2,256,d8])
  for b5 in range(6):
   for l in range(32):emu.write_s64(a4+b5*256+8*l,da[b5][l])
  fw=run("_ntt60_v79_18x_idft6_1mul_ct_tw_u2_ls64_asm",[a4,4,256,d8])
  em=fw-fv
  ds=em/2.0
  assert em<=prof.ir_idft6_96e
  g7,g8=[0,3,4,1,2,5],[0,3,2,5,4,1]
  for l in range(32):
   ex=[0]*6
   for aw,f8 in enumerate(g7):
    v_s=da[aw][l]%q
    ex[f8]=(v_s*d9)%q if (f8&1) else v_s
   g9=[(2*sum(ex[k]*pow(w6i,(j*k)%6,q) for k in range(6)))%q for j in range(6)]
   for aw,h4 in enumerate(g8):
    gv=emu.read_s64(a4+aw*256+8*l)
    assert gv%q==g9[h4]
    bc=max(bc,abs(gv)/q)
  b6=0x7EA00
  en=pow(g,rng.randrange(1,q-1),q)
  for k4,ga in ((1,False),(2,True),(3,True)):
   wc,sh=_shoup_pair(pow(en,k4,q),q,neg_sh=ga)
   emu.write_s64(b6+16*(k4-1),wc);emu.write_s64(b6+16*(k4-1)+8,sh)
  a9=0x7E800
  for i,sv in enumerate([q,mu,*_shoup_pair(bh,q,False),*_shoup_pair((ap-w3p)%q,q,False)]):
   emu.write_s64(a9+8*i,sv)
  db=[[int(14.5*q) if l==0 else (-int(14.5*q) if l==1 else rng.randint(-int(14.5*q),int(14.5*q))) for l in range(8)] for _ in range(12)]
  for k in range(12):
   for l in range(8):
    emu.write_s64(a4+64*k+8*l,db[k][l])
    emu.write_s64(a4+768+64*k+8*l,db[k][l])
  fx=run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[a4,1,a9,a7,b6])
  for l in range(8):
   M12=[[(db[(4*k3+3*k4)%12][l]*pow(en,k4,q))%q for k4 in range(4)] for k3 in range(3)]
   A4=[[sum(M12[k3][k4]*pow(bh,(c4*k4)%4,q) for k4 in range(4))%q for c4 in range(4)] for k3 in range(3)]
   ey=[emu.read_u64(a7+640*k+8*l) for k in range(12)]
   for uv in ey:
    ch=min(ch,uv/q)
    cj=max(cj,uv/q)
    assert 0.8*q<uv<35.5*q
   for c3 in range(3):
    for c4 in range(4):
     assert ey[(8*c3+9*c4)%12]%q==(2*sum(A4[k3][c4]*pow(ap,(c3*k3)%3,q) for k3 in range(3)))%q
  if af==0:
   cg=run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[a4,2,a9,a7,b6])-fx
   assert cg<=prof.ir_inv12_crt10_96e
   for k in range(12):
    for l in range(8):emu.write_s64(a4+64*k+8*l,0)
   run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm",[a4,1,a9,a7,b6])
   for c3 in range(3):
    for c4 in range(4):
     he=(18 if (c4%2)==0 else 14)*q
     for l in range(8):
      assert emu.read_u64(a7+640*((8*c3+9*c4)%12)+8*l)==he
  for i,sv in enumerate([q,mu,*_shoup_pair(w4p,q,False),*_shoup_pair((ap-w3p)%q,q,False)]):
   emu.write_s64(a9+8*i,sv)
  bk=[int(1.02*q) if (k&7)==0 else (-int(0.02*q) if (k&7)==1 else rng.randint(-int(0.02*q),int(1.02*q))) for k in range(192)]
  for k,v in enumerate(bk):emu.write_s64(a4+8*k,v)
  fy=run("_ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm",[a4,1,a9])
  for sl in (0,4,8):
   assert max(abs(emu.read_s64(a4+64*sl+8*l))/q for l in range(8))<1.18
  for l in range(8):
   xe=[bk[8*j+l]%q for j in range(6)]
   xo=[bk[8*(6+j)+l]%q for j in range(6)]
   for k6 in range(6):
    f9=pow((q-w3p)%q,k6,q)
    h5=(2*sum(xe[j]*pow(f9,j,q) for j in range(6)))%q
    assert emu.read_s64(a4+64*(2*k6)+8*l)%q==h5
    h6=(ap*bh*f9)%q
    h7=(2*sum(xo[j]*pow(h6,j,q) for j in range(6)))%q
    assert emu.read_s64(a4+64*(2*k6+1)+8*l)%q==h7
  if af==0:
   for k,v in enumerate(bk):emu.write_s64(a4+8*k,v)
   cf=run("_ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm",[a4,2,a9])-fy
   assert cf<=prof.ir_fwd12_96e
  if af==0 or (not quick and af==9):
   gb=[q,mu,*_shoup_pair(w4,q,False),*_shoup_pair(w8p,q,False),*_shoup_pair(w8m,q,False)]
   for i,sv in enumerate(gb):emu.write_s64(a5+8*i,sv)
   at=[rng.randint(-q,q) for _ in range(512)]
   for i,v in enumerate(at):emu.write_s64(a4+8*i,v)
   gc=run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm",[a4,4,512,a6,a5,1])
   for blk in range(32):
    ab=[emu.read_s64(a4+8*(blk+64*l)) for l in range(8)]
    assert [v%q for v in ab]==_py_r8_ct_ref([at[blk+64*l] for l in range(8)],[1]*7,w8,q)
   for i,v in enumerate(at):emu.write_s64(a4+8*i,v)
   gd=run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm",[a4,8,512,a6,a5,1])
   ca=(gd-gc)//2
   assert ca<=prof.ir_r8_ct_untw_128e
   for i,sv in enumerate(d6):emu.write_s64(a5+8*i,sv)
   for i,v in enumerate(at[:256]):emu.write_s64(a4+8*i,v)
   ge=run("_ntt60_v80_18x_r8_untw_m1_u8_ls64_asm",[a4,16,a5])
   for blk in range(16):
    ab=[emu.read_s64(a4+64*blk+8*l) for l in range(8)]
    r8m=_py_r8_gs_ref(at[8*blk:8*blk+8],[1]*7,w8i,q)
    assert [v%q for v in ab]==[r8m[0],r8m[4],r8m[2],r8m[6],r8m[1],r8m[5],r8m[3],r8m[7]]
   for i,v in enumerate(at[:256]):emu.write_s64(a4+8*i,v)
   gf=run("_ntt60_v80_18x_r8_untw_m1_u8_ls64_asm",[a4,32,a5])
   gg=gf-ge
   assert gg<=prof.ir_r8_untw_m1_128e
   al=0x82000
   for i,sv in enumerate(ek):emu.write_s64(a5+8*i,sv)
   for r_i in range(64):
    for k in range(7):
     wc,sh=_shoup_pair(ac[k],q,neg_sh=bi[k])
     emu.write_s64(a6+r_i*128+16*k,wc);emu.write_s64(a6+r_i*128+16*k+8,sh)
   gh=[rng.randint(-3*q,3*q) for _ in range(512)]
   for i,v in enumerate(gh):emu.write_s64(a4+8*i,v)
   gj=run("_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm",[a7,a4,16,a5,a6,64])
   gk=run("_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm",[a7,a4,32,a5,a6,64])
   assert (gk-gj)<=prof.ir_ct_tr8_nobar_256e
   run("_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm",[a7,a4,4,a5,a6,64])
   run("_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm",[al,a4,4,a5,a6,128])
   for r_i in range(8):
    for c_i in range(8):
     assert emu.read_s64(a7+c_i*64+r_i*8)==emu.read_s64(al+c_i*128+r_i*8)
   gl=run("_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm",[a7,a4,1,a5,a6,64])
   gm=run("_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm",[a7,a4,5,a5,a6,64])
   assert (gm-gl)<=prof.ir_bo2_3in_tr8_64e
   run("_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm",[a7,a4,4,a5,a6,64])
   run("_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm",[al,a4,4,a5,a6,128])
   for r_i in range(8):
    for c_i in range(8):
     assert emu.read_s64(a7+c_i*64+r_i*8)==emu.read_s64(al+c_i*128+r_i*8)
   gn=run("_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm",[a7,a4,1,a5,a6,64])
   go=run("_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm",[a7,a4,5,a5,a6,64])
   assert (go-gn)<=prof.ir_bo2_4in_tr8_64e
   run("_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm",[a7,a4,4,a5,a6,64])
   run("_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm",[al,a4,4,a5,a6,128])
   for r_i in range(8):
    for c_i in range(8):
     assert emu.read_s64(a7+c_i*64+r_i*8)==emu.read_s64(al+c_i*128+r_i*8)
   au=0x79000
   for r_i in range(32):
    for k in range(7):
     wc,sh=_shoup_pair(ac[k],q,neg_sh=bi[k])
     emu.write_s64(au+r_i*112+16*k,wc);emu.write_s64(au+r_i*112+16*k+8,sh)
   av=[[rng.randint(-4*q,4*q) for _ in range(8)] for _ in range(32)]
   for gi in range(32):
    for k in range(8):emu.write_s64(a4+gi*64+8*k,av[gi][k])
   gp=run("_ntt60_v69_16x_bp2b_nomov_bar_u8_ls64_asm",[a4,16,a5,au])
   for gi in range(16):
    dg=_py_r8_ct_ref(av[gi],ac,w8,q)
    for k in range(8):
     gv=emu.read_s64(a4+gi*64+8*k)
     assert gv%q==dg[k] and abs(gv)<5.8*q
   for gi in range(32):
    for k in range(8):emu.write_s64(a4+gi*64+8*k,av[gi][k])
   cb=(run("_ntt60_v69_16x_bp2b_nomov_bar_u8_ls64_asm",[a4,32,a5,au])-gp)//2
   assert cb<=prof.ir_bp2b_bar_64e
   for gi in range(16):
    for k in range(8):emu.write_s64(a4+gi*64+8*k,av[gi][k])
   gq=run("_ntt60_v76_18x_bp2b_nomov_nobar_u8_ls64_asm",[a4,8,a5,au])
   for gi in range(8):
    dg=_py_r8_ct_ref(av[gi],ac,w8,q)
    for k in range(8):
     assert emu.read_s64(a4+gi*64+8*k)%q==dg[k]
   for gi in range(16):
    for k in range(8):emu.write_s64(a4+gi*64+8*k,av[gi][k])
   cc=run("_ntt60_v76_18x_bp2b_nomov_nobar_u8_ls64_asm",[a4,16,a5,au])-gq
   assert cc<=prof.ir_bp2b_nobar_64e
   _bi_m=(False,True,False,True,False,True,False)
   _inv2=(q+1)//2
   _wp_f=(w8+pow(w8,3,q))*_inv2%q;_wm_f=(w8-pow(w8,3,q))*_inv2%q
   for i,sv in enumerate([q,mu,*_shoup_pair(pow(w8,2,q),q,False),*_shoup_pair(_wp_f,q,True),*_shoup_pair(_wm_f,q,True)]):emu.write_s64(a5+8*i,sv)
   for r_i in range(32):
    for k in range(7):
     wc,sh=_shoup_pair(ac[k],q,neg_sh=_bi_m[k])
     emu.write_s64(au+r_i*112+16*k,wc);emu.write_s64(au+r_i*112+16*k+8,sh)
   for gi in range(16):
    for k in range(8):emu.write_s64(a4+gi*64+8*k,av[gi][k])
   _gqm=run("_ntt60_v90_20x_bp2b_nomov_nobar_m_u8_ls64_asm",[a4,8,a5,au])
   for gi in range(8):
    dg=_py_r8_ct_ref(av[gi],ac,w8,q)
    for k in range(8):assert emu.read_s64(a4+gi*64+8*k)%q==dg[k]
   for gi in range(16):
    for k in range(8):emu.write_s64(a4+gi*64+8*k,av[gi][k])
   _ccm=run("_ntt60_v90_20x_bp2b_nomov_nobar_m_u8_ls64_asm",[a4,16,a5,au])-_gqm
   assert _ccm<=prof.ir_bp2b_nobar_m_64e
   for i,sv in enumerate(d6):emu.write_s64(a5+8*i,sv)
   am=pow(q,-1,1<<64)
   aj,ak=a4,a4+2048
   ez=[rng.randint(-4*q,4*q) for _ in range(128)]
   f0=[rng.randint(-4*q,4*q) for _ in range(128)]
   for bm in range(128):
    emu.write_s64(aj+8*bm,ez[bm])
    emu.write_s64(ak+8*bm,f0[bm])
   gr=run("_ntt60_v90_20x_pw_mont_ct_untw_tr8_u4_ls64_asm",[a7,aj,ak,4,a5,am,64])
   gs=run("_ntt60_v90_20x_pw_mont_ct_untw_tr8_u4_ls64_asm",[a7,aj,ak,8,a5,am,64])
   assert (gs-gr)<=prof.ir_pw_mont_tr8_64e
   gw=pow(1<<64,-1,q)
   for sym_pw,h8 in (("_ntt60_v90_20x_pw_mont_ct_untw_tr8_u4_ls64_asm",1),):
    run(sym_pw,[a7,aj,ak,4,a5,am,64])
    run(sym_pw,[al,aj,ak,4,a5,am,128])
    for r_pw in range(8):
     hf=[(h8*ez[8*r_pw+k]*f0[8*r_pw+k]*gw)%q for k in range(8)]
     hg=_py_r8_gs_ref(hf,[1]*7,w8i,q)
     for k in range(8):
      v64=emu.read_s64(a7+k*64+r_pw*8)
      assert v64==emu.read_s64(al+k*128+r_pw*8),f"{sym_pw} s64!=s128"
      assert v64%q==hg[k],f"{sym_pw} bit-exact mismatch r={r_pw}"
   aa=0x7E400
   emu.write_u64(aa,q);emu.write_u64(aa+8,mu)
   va=[rng.randint(-7*q,7*q) for _ in range(128)]
   vb=[rng.randint(-7*q,7*q) for _ in range(128)]
   for k in range(128):
    emu.write_s64(a4+8*k,va[k]);emu.write_s64(a4+1024+8*k,vb[k])
   run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm",[a7,a4,a4+1024,4,aa])
   for k in range(32):
    gv=emu.read_s64(a7+8*k)
    assert gv%q==(va[k]+vb[k])%q and abs(gv)<1.25*q
   f1=run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm",[a4,a4,a4+1024,8,aa])
   for k in range(64):
    gv=emu.read_s64(a4+8*k)
    assert gv%q==(va[k]+vb[k])%q and abs(gv)<1.25*q
   for k in range(128):emu.write_s64(a4+8*k,va[k])
   f2=run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm",[a4,a4,a4+1024,16,aa])
   dt=(f2-f1)/8.0
   assert (f2-f1)//2<=prof.ir_fold_surv_32e
   gx=run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm",[a7,a4,a4+512,0,aa])
   assert gx==2 and prof.ir_fold_skip_8e==0
   ah=0x7E100
   gy=pow(w6,2,q)
   dh,dj=pow(w6,2,q),pow(w6,4,q)
   for i,sv in enumerate([q,mu,*_shoup_pair(gy,q,False),*_shoup_pair(dh,q,False),*_shoup_pair(dj,q,False)]):
    emu.write_s64(ah+8*i,sv)
   f3=[0,3,2,5,4,1]
   f4=[4*q-(k+1) if (k&7)==0 else (-4*q+(k+1) if (k&7)==1 else rng.randint(-4*q,4*q)) for k in range(3*48)]
   for k,v in enumerate(f4):emu.write_s64(a4+8*k,v)
   gz=run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm",[a7,a4,192,1,ah])
   for sl in (0,2,4):assert max(abs(emu.read_s64(a7+sl*192+8*k))/q for k in range(24))<1.18
   for sl in (1,3,5):assert max(abs(emu.read_s64(a7+sl*192+8*k))/q for k in range(24))<11.25
   h0=((0,1,2),(4,5,0),(2,3,4))
   for k in range(24):
    x3=[f4[s*24+k]%q for s in range(3)]
    j0,j1,j2=h0[k>>3]
    for sl,kk in enumerate(f3):
     hh=(x3[0]*pow(w6,(kk*j0)%6,q)+x3[1]*pow(w6,(kk*j1)%6,q)+x3[2]*pow(w6,(kk*j2)%6,q))%q
     assert emu.read_s64(a7+sl*192+8*k)%q==hh
   cd=run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm",[a7,a4,384,2,ah])-gz
   assert cd<=prof.ir_dft6_3in_144e
   f5=[3*q-(k+1) if (k&7)==0 else (-3*q+(k+1) if (k&7)==1 else rng.randint(-3*q,3*q)) for k in range(4*16)]
   for k,v in enumerate(f5):emu.write_s64(a4+8*k,v)
   h1=run("_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm",[a7,a4,64,1,ah])
   for sl in (0,2,4):assert max(abs(emu.read_s64(a7+sl*64+8*k))/q for k in range(8))<1.18
   for sl in (1,3,5):assert max(abs(emu.read_s64(a7+sl*64+8*k))/q for k in range(8))<13.20
   h2=[1,1,dh,dh,dj,dj]
   for k in range(8):
    x4=[f5[s*8+k]%q for s in range(4)]
    for sl,kk in enumerate(f3):
     hi=(h2[sl]*sum(x4[j]*pow(w6,(kk*j)%6,q) for j in range(4)))%q
     assert emu.read_s64(a7+sl*64+8*k)%q==hi
   ce=run("_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm",[a7,a4,128,2,ah])-h1
   assert ce<=prof.ir_dft6_4in_48e
   if af==0:
    du=_verify_ct_inv_3d_and_tab5_moment(q,g)
    def _v80d(sym:str,a1:List[int],a2:List[int],div:float=1.0)->float:
     r1=run(sym,a1);assert emu.last_ls64_ops==0
     r2=run(sym,a2);assert emu.last_ls64_ops==0
     return (r2-r1)/div
    h9=[("_ntt60_w14_16x_r8_ct_nobar_madd_v80_asm",[a4,64,a6,a5,1],[a4,64,a6,a5,17],1.0,(v80p.ir_r8_ct_nobar_p_256e,v80p.ir_r8_ct_nobar_m_256e)),("_ntt60_w13_6x_r8_ct_madd_v80_asm",[a4,64,a6,a5,1],[a4,64,a6,a5,17],1.0,(v80p.ir_r8_ct_bar_256e,)),("_ntt60_w13_6x_r8_gs_madd_v80_asm",[a4,64,a6,a5,1,0],[a4,64,a6,a5,17,0],1.0,(v80p.ir_r8_gs_256e,)),("_ntt60_w14_16x_r8_ct_untw_nosub4_v80_asm",[a4,64,a6,a5,1],[a4,64,a6,a5,9],1.0,(v80p.ir_r8_ct_untw_128e,)),("_ntt60_w14_16x_r8_gs_untw_bar_madd_v80_asm",[a4,64,a6,a5,1],[a4,64,a6,a5,9],1.0,(v80p.ir_r8_gs_untw_bar_128e,)),("_ntt60_w14_16x_r8_ct_twl_tr8_nobar_madd_v80_asm",[a7,a4,1,a5,a6,64],[a7,a4,5,a5,a6,64],1.0,((v80p.ir_ct_tr8_nobar_256e//4),)),("_ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm",[a7,a4,1,a5,a6,64],[a7,a4,5,a5,a6,64],1.0,(v80p.ir_bo2_3in_tr8_64e,)),("_ntt60_w13_6x_bo2_bar_madd_v80_asm",[a7,a4,1,a5,a6,64],[a7,a4,5,a5,a6,64],1.0,(v80p.ir_bo2_3in_tr8_64e,v80p.ir_bo2_4in_tr8_64e)),("_ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm",[a7,a4,1,a5,a6,64],[a7,a4,5,a5,a6,64],1.0,(v80p.ir_gs_tr8_64e,)),("_ntt60_w11_pw_mont_gs_twl_tr8_v80_asm",[a7,aj,ak,1,a5,a6,am,64],[a7,aj,ak,5,a5,a6,am,64],1.0,(v80p.ir_pw_mont_tr8_64e,)),("_ntt60_w9_r8_gs_twl_sub4q_v80_asm",[a4,4,a5,a6],[a4,8,a5,a6],1.0,(v80p.ir_gs_twl_32e,)),("_ntt60_w14_16x_bp2b_0bar_madd_v80_asm",[a4,8,a5,a6],[a4,16,a5,a6],1.0,(v80p.ir_bp2b_bar_64e,v80p.ir_bp2b_nobar_64e)),("_ntt60_w14_16x_idft6_cyc_0bar_sub2q_v80_asm",[a4,4,256,a5],[a4,8,256,a5],1.0,((v80p.ir_idft6_96e//2),)),("_ntt60_w5_dft6_pruned_3in_v80_asm",[a7,a4,192,1,ah],[a7,a4,384,5,ah],1.0,(v80p.ir_dft6_3in_144e,)),("_ntt60_w5_dft6_pruned_4in_v80_asm",[a7,a4,64,1,ah],[a7,a4,128,5,ah],1.0,(v80p.ir_dft6_4in_48e,)),]
    for sym,a1,a2,div,hj in h9:
     d_ir=_v80d(sym,a1,a2,div)
     for lim in hj:assert d_ir<=lim,f"{sym}: {d_ir} > {lim}"
    for i,mv in enumerate([q,mu,10,0,1000,2000]):emu.write_u64(aa+8*i,mv)
    assert _v80d("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm",[a7,a4,a4+512,1,aa],[a7,a4,a4+512,5,aa],1.0)<=v80p.ir_fold_surv_32e
    for i,mv in enumerate([q,mu,0,100,1000,2000]):emu.write_u64(aa+8*i,mv)
    assert _v80d("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm",[a7,a4,a4+512,1,aa],[a7,a4,a4+512,5,aa],4.0)<=v80p.ir_fold_skip_8e
    bn=(q-1)//2
    for i,sv in enumerate([q,mu,*_shoup_pair(w4p,q,False),*_shoup_pair(bn,q,True),*_shoup_pair((w3p-ap)*bn,q,False)]):
     emu.write_s64(a9+8*i,sv)
    assert _v80d("_ntt60_w10_fwd12_sd_out0bar_7x_v80_asm",[a4,1,a9],[a4,9,a9])<=v80p.ir_fwd12_96e
    for i,sv in enumerate([q,mu,*_shoup_pair(bh,q,False),*_shoup_pair(bn,q,True),*_shoup_pair((ap-w3p)*bn,q,False)]):
     emu.write_s64(a9+8*i,sv)
    assert _v80d("_ntt60_w15_16x_inv12_gt_crt10_aos80_v80_asm",[a4,1,a9,a7],[a4,9,a9,a7])<=v80p.ir_inv12_crt10_96e
 assert b8<4.5 and b9<7.5 and ba<7.5 and bb<1.2 and bc<7.0
 assert c6<=prof.ir_r8_gs_256e
 assert c7<=prof.ir_r8_ct_bar_256e
 assert c8<=prof.ir_r8_ct_nobar_p_256e
 assert c9<=prof.ir_r8_ct_nobar_m_256e
 assert ca<=prof.ir_r8_ct_untw_128e
 fd=_verify_26stage_18x_intervals(qs)
 return {"bp2b_nomov_bar_u8_64e_ir":cb,"bp2b_nomov_nobar_u8_64e_ir":cc,"idft6_1mul_hybrid_48e_ir":ds,"idft6_1mul_live_max_q":round(bc,3),"dft6_3in_bar024_144e_ir":cd,"dft6_4in_bar024_48e_ir":ce,"fold_mask_surv_8e_ir":round(dt,2),"fwd12_1mul_bar048_96e_ir":cf,"inv12_1mul_tw_96e_ir":cg,"inv12_1mul_live_u64_q":[round(ch,2),round(cj,2)],"ct_inv_and_tab5_proof":du,"r8_gs_64e_ir":round(c6/4.0,2),"r8_ct_bar_64e_ir":round(c7/4.0,2),"r8_ct_nobar_p_64e_ir":round(c8/4.0,2),"r8_ct_nobar_m_64e_ir":round(c9/4.0,2),"r8_max_q":{"ct_bar":round(b8,3),"ct_nobar_p":round(b9,3),"ct_nobar_m":round(ba,3),"gs":round(bb,3),},"interval_proof_26stage_18x":fd,}
