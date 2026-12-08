"""Self-contained verification harness for flat64-cohort-v42 (p256-ecdlp)."""
from __future__ import annotations
from fractions import Fraction
import hashlib,json,os,random,sys
_HERE=os.path.dirname(os.path.abspath(__file__));BASE_DIR=os.path.join(_HERE,"files") if os.path.isdir(os.path.join(_HERE,"files")) else _HERE
if BASE_DIR not in sys.path: sys.path.insert(0,BASE_DIR)
import a64_sim,ledger
FM,PB,HHB=a64_sim.FlatMemory,a64_sim.PortBank,ledger.HH_BKTS;_PC,_PR,_PY,_PBC,_PBR=a64_sim.PORT_COL_BASE,a64_sim.PORT_ROW_BASE,a64_sim.PORT_YPIPE_BASE,a64_sim.PORT_BAR_COL_BASE,a64_sim.PORT_BAR_ROW_BASE;P,R,R256,EPS,D_BITS=ledger.P,ledger.R,ledger.R256,ledger.EPS,ledger.D_STAR_BITS;MASK64=(1<<64)-1;HH_MUL=ledger.K_HH<<48;A_CURVE=P-3
B_CURVE=0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B;GX=0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296;GY=0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5;G_PT=(GX,GY);WIN_SHIFTS=(0,43,86,128,171,214);TAU0_W_BASES=(0xFB42<<48,0xFB5A<<48,0xFB72<<48,0xFB7E<<48,0xFB96<<48,0xFBAE<<48);_S0,_C0=0xFFC9_0000_0000_0000,0xFFD0_0000_0000_0000
_H1S,_H2S=0xFFB0_0000_0000_0000,0xFFB8_0000_0000_0000;_H1P,_H2P,_T0=0xFFC8_0000_0000_0000,0xFFC8_0080_0000_0000,0xFB42_0000_0000_0000;_INV42_MASK=(1<<42)-1;_INV42_OR=_INV42_MASK<<6;IR256,I64,M36=pow(R256,-1,P),pow(1<<64,-1,P),(1<<36)-1
def bkt_of(w0): return (w0*HH_MUL)>>64
def w0_for_bkt(bkt):
 w0=((bkt<<64)+HH_MUL-1)//HH_MUL;assert w0<(1<<64) and bkt_of(w0)==bkt
 return w0
def inv_slot(base,d): return base+((((~d)&M36)<<3))
def tm(x): return (x*R256)%P
def fm(x): return (x*IR256)%P
def mmr(a,b): return (a*b*IR256)%P
def f256(v): return ((v%P)*R256)//P
def ec_add(p1: object,p2: object):
 if p1 is None: return p2
 if p2 is None: return p1
 x1,y1=p1;x2,y2=p2
 if x1==x2:
  if (y1+y2)%P==0: return None
  lam=((3*x1*x1+A_CURVE)*pow((2*y1)%P,-1,P))%P
 else:
  lam=((y2-y1)*pow((x2-x1)%P,-1,P))%P
 x3=(lam*lam-x1-x2)%P
 return (x3,(lam*(x1-x3)-y1)%P)
def ec_neg(pt: object):
 return None if pt is None else (pt[0],(-pt[1])%P)
def ec_mul(k,pt):
 k%=R
 if k==0 or pt is None: return None
 acc,cur=(0,1,0),(pt[0],pt[1],1)
 while k>0:
  if k&1: acc=rcb_add_proj(acc,cur)
  cur=rcb_dbl_proj(cur);k>>=1
 return from_proj(acc)
def rcb_add_proj(p1: tuple,p2: tuple):
 X1,Y1,Z1=p1;X2,Y2,Z2=p2;t0=(X1*X2)%P;t1=(Y1*Y2)%P;t2=(Z1*Z2)%P;t3=(((X1+Y1)%P)*((X2+Y2)%P)-(t0+t1))%P;t4=(((Y1+Z1)%P)*((Y2+Z2)%P)-(t1+t2))%P;Y3=(((X1+Z1)%P)*((X2+Z2)%P)-(t0+t2))%P;X3=(Y3-(B_CURVE*t2)%P)%P;X3=(3*X3)%P;Z3=(t1-X3)%P;X3=(t1+X3)%P;Y3=(3*((B_CURVE*Y3)%P-3*t2-t0))%P;t0=(3*t0-3*t2)%P
 return ((t3*X3-t4*Y3)%P,(X3*Z3+t0*Y3)%P,(t4*Z3+t3*t0)%P)
def rcb_dbl_proj(p1: tuple):
 X,Y,Z=p1;t0=(X*X)%P;t1=(Y*Y)%P;t2=(Z*Z)%P;t3=(2*X*Y)%P;Z3=(2*X*Z)%P;Y3=(3*((B_CURVE*t2)%P-Z3))%P;X3=(t1-Y3)%P;Y3=(t1+Y3)%P;Y3=(X3*Y3)%P;X3=(X3*t3)%P;Z3=(3*((B_CURVE*Z3)%P-3*t2-t0))%P;t0=((3*t0-3*t2)*Z3)%P;Y3=(Y3+t0)%P;t0=(2*Y*Z)%P
 return ((X3-t0*Z3)%P,Y3,(4*t0*t1)%P)
def to_proj(pt: object):
 return (0,1,0) if pt is None else (pt[0],pt[1],1)
def from_proj(p: tuple):
 X,Y,Z=p
 if Z%P==0: return None
 iz=pow(Z,-1,P)
 return ((X*iz)%P,(Y*iz)%P)
def u2s(mem,addr,val):
 for i in range(4): mem.store64(addr+8*i,(val>>(64*i))&MASK64)
def u2l(m,a): return sum(m.load64(a+8*i)<<(64*i) for i in range(4))
def _sr(s,fn,m,*a): return s.run(fn,{f"x{i}":v for i,v in enumerate(a)},m)
def u3l(m,a): return sum(m.load64(a+8*i)<<(64*i) for i in range(3))
def put_rec(m,a,w0,w1,w2,w3):
 m.store64(a,w0);m.store64(a+8,w1);m.store64(a+16,w2);m.store64(a+24,w3)
def write_tree_cfg(m,addr,bar_port,idx,size):
 ch=[k for k in (2*idx+1,2*idx+2) if k<size];parent=((idx-1)//2) if idx>0 else MASK64;m.store64(addr,bar_port);m.store64(addr+8,len(ch));m.store64(addr+16,parent);m.store64(addr+24,ch[0] if len(ch)>0 else 0);m.store64(addr+32,ch[1] if len(ch)>1 else 0)
def ex6(val,carry=0):
 return [val&((1<<43)-1),(val>>43)&((1<<43)-1),(val>>86)&((1<<42)-1),(val>>128)&((1<<43)-1),(val>>171)&((1<<43)-1),((val>>214)&((1<<42)-1))|(carry<<42),]
def load_sim() -> a64_sim.AArch64Sim:
 txt="\n".join(open(os.path.join(BASE_DIR,fn),encoding="utf-8").read() for fn in ("field_fwd_p256.s","fwd_a_p256.s","fwd_b_p256.s","bwd_pos_a_p256.s","bwd_pos_b_p256.s","bwd_pos_c_p256.s","bwd_pos_d_p256.s","bwd_neg_a_p256.s","bwd_neg_b_p256.s","bwd_neg_c_p256.s","bwd_neg_d_p256.s","relay1_p256.s","route_p256.s","home_a_p256.s","home_b_p256.s"))
 return a64_sim.AArch64Sim(txt)
def _run_pair_batch(sim,mem,scr,tbl_base,h1_ptrs,node_ctx,x1_pt: tuple,x2_pt: tuple,y_pt: tuple,d_star,m_hash,a_hash,lam1,r_blind,ytag_w2,ytag_w3_lo,tag_w3,sigma2_neg=0,use_driver=False,):
 y_entry=scr+0x1000;lam1p=(-lam1)%P if sigma2_neg else lam1;u2s(mem,scr+0x100,tm(y_pt[0]));u2s(mem,scr+0x120,tm(y_pt[1]));u2s(mem,scr+0x140,tm(lam1p));_sr(sim,"yprep_p256",mem,y_entry,scr+0x100,scr+0x120,ytag_w2,scr+0x140,ytag_w3_lo,sigma2_neg);tau_b,c1_1,cb_1,c1_2,cb_2=_pop_tbl(mem,tbl_base,x1_pt,x2_pt,y_pt,m_hash,a_hash,lam1,lam1p,half_off=0)
 _pop_tbl(mem,tbl_base,x1_pt,x2_pt,y_pt,m_hash,a_hash,lam1,lam1p,half_off=32,tau_only=True)
 for k in range(6): mem.store64(scr+0x2000+8*k,tau_b[k])
 mem.store64(scr+0x2000+48,scr+0x2400);u2s(mem,scr+0x2200,tm(r_blind));pmeta=scr+0x4000
 for k in range(6):
  mem.store64(pmeta+8*k,c1_1[k]);mem.store64(pmeta+64+8*k,cb_1[k]);mem.store64(pmeta+128+8*k,c1_2[k]);mem.store64(pmeta+192+8*k,cb_2[k])
 mem.store64(pmeta+64+48,3);mem.store64(pmeta+64+56,cb_1[6]);mem.store64(pmeta+192+48,3);mem.store64(pmeta+192+56,cb_2[6]);u2s(mem,pmeta+256,tm(x2_pt[0]) if sigma2_neg else (-tm(x2_pt[0]))%P);mem.store64(pmeta+288,d_star)
 for j in range(4): mem.store64(pmeta+296+8*j,j)
 for q in range(48): mem.store64(pmeta+384+8*q,mem.load64(pmeta+8*q))
 for j in range(4): mem.store64(pmeta+384+296+8*j,j+4)
 bctx=scr+0x4400
 for i,v in enumerate((y_entry,pmeta+384,scr+0x3000+(0 if use_driver else 64),scr+0x2300,h1_ptrs,node_ctx,tag_w3)):
  mem.store64(bctx+8*i,v)
 if use_driver:
  dctx=scr+0x4500
  for i,v in enumerate((y_entry,scr+0x2000,scr+0x3000,scr+0x2200,scr+0x2400,bctx)):
   mem.store64(dctx+8*i,v)
  _,drv_st=_sr(sim,"batch_y_driver_p256",mem,dctx,1,2,sigma2_neg)
  return drv_st,drv_st
 _,fwd_st=_sr(sim,"fwd_pair_p256",mem,y_entry,scr+0x2000,scr+0x3000,scr+0x2200,2,1);_sr(sim,"gfp_inv_p256",mem,scr+0x2300,scr+0x2200);bwd_fn="bwd_pair_neg_p256" if sigma2_neg else "bwd_pair_p256";_,bwd_st=_sr(sim,bwd_fn,mem,bctx,2,1)
 return fwd_st,bwd_st
def chk_audit():
 audit=json.load(open(os.path.join(BASE_DIR,"encoding_audit.json"),encoding="utf-8"));tot=0
 for u in audit["units"]:
  raw=open(os.path.join(BASE_DIR,u["file"]),"rb").read();assert len(raw)==u["bytes"] and hashlib.sha256(raw).hexdigest()==u["sha256"];assert u["clang_rc"]==0 and u["text_bytes"]==4*u["static_insns"];tot+=u["static_insns"]
 assert tot==audit["total_static_insns"];cert=ledger.compute_certificate(BASE_DIR);sub_path=os.path.join(BASE_DIR,"submission.json");sub_ok=False
 if os.path.exists(sub_path):
  sc=json.load(open(sub_path,encoding="utf-8"))["claims"][0]["score"];assert isinstance(sc["numerator"],str) and isinstance(sc["denominator"],str);assert sc["numerator"]==str(cert["claim_frac"].numerator) and sc["denominator"]==str(cert["claim_frac"].denominator);sub_ok=True
 return {"static_insns":tot,"claim_decimal":ledger.fmt_frac_ceil(cert["claim_frac"],15),"claim_rational":f"{cert['claim_frac'].numerator}/{cert['claim_frac'].denominator}","nols64_decimal":ledger.fmt_frac_ceil(cert["nols64"]["claim_frac"],15),"sw8_decimal":ledger.fmt_frac_ceil(cert["sw8"]["claim_frac"],15),"lo_run_floor":ledger.fmt_frac_floor(cert["lo_run"],12),
  "per_node_log2_hi":ledger.fmt_frac_ceil(cert["layout"]["per_node_log2_hi"],6),"hw_fifo_bytes_per_node":PB().total_fifo_bytes(),"submission_json_checked":sub_ok,"cert":cert,}
def chk_arith(sim,rng,cnt):
 rr=rng.randrange;mem,base=FM(),_S0;mul_steps,sqr_steps=[],[];adv_vals=[0,1,P-(1<<128),P-(1<<192),P-(1<<224),P-1,(1<<96)-1,P-(1<<64),0xFFFFFFFF00000000FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF]
 for a in adv_vals+[rr(1,P) for _ in range(8)]:
  b=P-(1<<64) if a==(1<<96)-1 else rr(1,P);u2s(mem,base,a);u2s(mem,base+32,b);_,st=_sr(sim,"gfp_mul_p256",mem,base+64,base,base+32);mul_steps.append(st);got_m=u2l(mem,base+64);assert st==cnt["gfp_mul_wc"] and got_m<P and got_m==mmr(a,b);_,st=_sr(sim,"gfp_sqr_p256",mem,base+96,base);sqr_steps.append(st);got_s=u2l(mem,base+96)
  assert st==cnt["gfp_sqr_wc"] and got_s<P and got_s==mmr(a,a);_sr(sim,"yprep_frac256_p256",mem,base+160,base);exp_q,exp_r=divmod((a%P)*R256,P);assert u2l(mem,base+160)==exp_q and u2l(mem,base+192)==exp_r
 u2s(mem,base,P-(1<<128));_sr(sim,"gfp_sqr_p256",mem,base+96,base);assert u2l(mem,base+96)==1;u2s(mem,base,5);u2s(mem,base+32,12);_,sub_wc_st=_sr(sim,"gfp_sub_mod_p",mem,base+64,base,base+32);assert u2l(mem,base+64)==(5-12)%P and sub_wc_st==cnt["gfp_sub_wc"];a_inv,inv_st=rr(1,P),0
 for iv in [tm(a_inv),0,P,R256-1]:
  u2s(mem,base,iv);_,st_i=_sr(sim,"gfp_inv_p256",mem,base+64,base);assert st_i<=cnt["gfp_inv_wc"] and u2l(mem,base)==iv;got_raw=u2l(mem,base+64);exp_raw=0 if (iv%P==0) else (pow(iv%P,-1,P)*(R256*R256%P))%P;assert got_raw<P and got_raw==exp_raw
  if iv==tm(a_inv): inv_st=st_i
  else: assert st_i==inv_st
 u2s(mem,base,R256-1);_sr(sim,"gfp_inv_p256",mem,base,base);assert u2l(mem,base)==(pow((R256-1)%P,-1,P)*(R256*R256%P))%P;pts_addr,step_addr,scr_addr=base+0x1000,base+0x4000,base+0x8000;yc_steps={}
 for B_lanes in (1,4,32):
  ym=FM();lanes,steps_pts=[],[]
  for i in range(B_lanes):
   pt,sp=ec_mul(rr(1,R),G_PT),ec_mul(rr(1,R),G_PT);assert pt is not None and sp is not None and pt[0]!=sp[0];lanes.append(pt);steps_pts.append(sp);u2s(ym,pts_addr+64*i,tm(pt[0]));u2s(ym,pts_addr+64*i+32,tm(pt[1]));u2s(ym,step_addr+64*i,tm(sp[0]));u2s(ym,step_addr+64*i+32,tm(sp[1]))
  _,st_b=_sr(sim,"ychain_batch_p256",ym,pts_addr,step_addr,scr_addr,B_lanes);assert st_b<=cnt["ychain_const_wc"]+B_lanes*cnt["ychain_per_lane_wc"];assert max(a for a in ym.words if scr_addr<=a<scr_addr+0x100000)+8-scr_addr==64*B_lanes+128;yc_steps[B_lanes]=st_b
  for i,(pt,sp) in enumerate(zip(lanes,steps_pts)):
   exp=ec_add(pt,sp);assert exp is not None;ux_m,uy_m=u2l(ym,pts_addr+64*i),u2l(ym,pts_addr+64*i+32);assert ux_m<P and uy_m<P and (fm(ux_m),fm(uy_m))==exp
 assert 3*64*ledger.B_Y+128==25_165_952;slope_28=(yc_steps[32]-yc_steps[4]) / 28.0;assert 730.0<=slope_28<=float(cnt["ychain_per_lane_wc"]);bc,cc,sc_s=rr(1,R),rr(1,R),rr(1,R);Q_seg=ec_mul(rr(1,R),G_PT);y0_seg=ec_add(ec_mul(bc,G_PT),ec_mul(cc,Q_seg));s_ch=[ec_mul(sc_s,G_PT)]
 for _ in range(4): s_ch.append(from_proj(rcb_dbl_proj(to_proj(s_ch[-1]))))
 u2s(mem,pts_addr,tm(y0_seg[0]));u2s(mem,pts_addr+32,tm(y0_seg[1]))
 for k_r in range(4):
  mk=1<<k_r
  for j in range(mk):
   for w in range(8): mem.store64(pts_addr+64*(mk+j)+8*w,mem.load64(pts_addr+64*j+8*w))
   u2s(mem,step_addr+64*j,tm(s_ch[k_r][0]));u2s(mem,step_addr+64*j+32,tm(s_ch[k_r][1]))
  _,st_r=_sr(sim,"ychain_batch_p256",mem,pts_addr+64*mk,step_addr,scr_addr,mk);assert st_r<=cnt["ychain_const_wc"]+mk*cnt["ychain_per_lane_wc"]
 for j in range(16):
  u2s(mem,step_addr+64*j,tm(s_ch[4][0]));u2s(mem,step_addr+64*j+32,tm(s_ch[4][1]))
 for b_idx in range(3):
  if b_idx>0:
   _,st_sb=_sr(sim,"ychain_batch_p256",mem,pts_addr,step_addr,scr_addr,16);assert st_sb<=cnt["ychain_const_wc"]+16*cnt["ychain_per_lane_wc"]
  for j in range(16):
   exp_u=ec_add(ec_mul((bc+(16*b_idx+j)*sc_s)%R,G_PT),ec_mul(cc,Q_seg));assert (fm(u2l(mem,pts_addr+64*j)),fm(u2l(mem,pts_addr+64*j+32)))==exp_u
 y_pt=ec_mul(rr(1,R),G_PT);assert y_pt is not None;yprep_steps={};lam_rand=rr(1,P)
 for case_i,(tx_m,ty_std) in enumerate([(tm(y_pt[0]),y_pt[1]),(P-(1<<128),y_pt[1])]):
  u2s(mem,base+0x400,tx_m);u2s(mem,base+0x420,tm(ty_std))
  for ci_m,(lam_v,s2_n) in enumerate([(1,0),(P-1,1),(lam_rand,0),(lam_rand,1)]):
   lam1p_v=(-lam_v)%P if s2_n else lam_v;lam1p_m=tm(lam1p_v);u2s(mem,base+0x440,lam1p_m);yp_addr=base+0x18000+ci_m*0x400;yw2,yw3=0x1234567890AB,0x0555AAAA;_,yp_st=_sr(sim,"yprep_p256",mem,yp_addr,base+0x400,base+0x420,yw2,base+0x440,yw3,s2_n);assert yp_st<=cnt["yprep_wc"]
   if case_i==0: yprep_steps[ci_m]=yp_st
   t_exp=(-tx_m)%P if s2_n else tx_m;t2_exp=mmr(mmr(tx_m,tx_m),lam1p_m);t_got,t2_got=u2l(mem,yp_addr+64),u2l(mem,yp_addr+96);assert t_got<P and t_got==t_exp and t2_got<P and t2_got==t2_exp;assert mem.load64(yp_addr+176)==yw2 and mem.load64(yp_addr+184)==yw3;f448_got=sum(mem.load64(yp_addr+8*k)<<(64*k) for k in range(7));assert f448_got==(((2*ty_std)%P)*(1<<448))//P and mem.load64(yp_addr+56)==0
   for k_w,wv in enumerate(ex6(tx_m)): assert mem.load64(yp_addr+128+8*k_w)==TAU0_W_BASES[k_w]+wv*768
   for c in range(6):
    cf=u3l(mem,yp_addr+192+64*c);assert cf==(f256((c*2*ty_std*R256)%P)>>64)
    t2e=u2l(mem,yp_addr+192+64*c+32);assert t2e<P and t2e==(t2_exp+c*EPS)%P
 for tv,xv in [(0,0),(0,1),(1,0),(P-1,1),(1,P-1),(P-1,P-1)]+[(rr(P),rr(P)) for _ in range(64)]:
  ov_p=int((tv+((P-xv)%P))>=R256);ov_n=int((((P-tv)%P)+xv)>=R256);assert ov_p+ov_n<=1
 m1_cases=[(rr(1,P),rr(1,P),rr(1,1<<D_BITS)) for _ in range(8)]+[(P-1,P-1,(1<<D_BITS)-1),(R256-1,R256-1,(1<<D_BITS)-1),(P+1,R256-1,(1<<D_BITS)-1),(P-1,(1<<255)|((1<<64)-1),(1<<D_BITS)-1),]
 for i1,i12,ds in m1_cases:
  u2s(mem,base,i1);u2s(mem,base+32,i12);_sr(sim,"mont1_delta_add_p256",mem,base+64,base,base+32,ds);got=u2l(mem,base+64);assert got<R256 and got%P==(i1+i12*ds*I64)%P
 zva_addr=base+0x80000;mem.store64(zva_addr,0xDEADBEEF);mem.store64(zva_addr+524280,0xCAFEBABE);mem.store64(zva_addr+524288,0x12345678);_,zva_st=_sr(sim,"zero_zva_2048",mem,zva_addr,1);assert mem.load64(zva_addr)==0 and mem.load64(zva_addr+524280)==0 and mem.load64(zva_addr+524288)==0x12345678
 return {"gfp_mul_exact_steps":max(mul_steps),"gfp_sqr_exact_steps":max(sqr_steps),"gfp_sub_borrow_wc_steps":sub_wc_st,"gfp_inv_exact_steps":inv_st,"canonical_yprep_lam1_4modes_ok":True,"lazy_gfp_inv_p_p1_r1_ok":True,"ychain_steps_B1":yc_steps[1],"ychain_steps_B4":yc_steps[4],"ychain_steps_B32":yc_steps[32],
  "ychain_emp_slope_per_lane":round(slope_28,2),"strided_lane_48_consecutive_ok":True,"yprep_max_steps":max(yprep_steps.values()),"zva_512kib_steps":zva_st,}
def chk_tbl_yp(sim,rng,cnt):
 rr=rng.randrange;mem,base=FM(),_S0
 def _dirichlet(step_s,K=16):
  pts=sorted(((k*step_s)%P,k) for k in range(K+1));bd,bm,bp=P,1,True
  for i in range(len(pts)):
   d=(pts[i+1][0]-pts[i][0]) if i+1<len(pts) else (P-pts[-1][0]+pts[0][0]);a,b=pts[i][1],pts[(i+1) % len(pts)][1]
   if d<bd: bd,bm,bp=d,(b-a if b>a else a-b),(b>a)
  assert bd<=P//K and 1<=bm<=K
  return bm,bd,bp
 def _dir2d(sA,sB,K=8):
  bk={}
  for k in range(K*K+1):
   x,y=(k*sA)%P,(k*sB)%P;key=((x*K)//P,(y*K)//P)
   if key in bk:
    x0,y0,k0=bk[key];m=k-k0;da,db=(x-x0)%P,(y-y0)%P;posA=da<=P//2
    if not posA: da,db=(P-da)%P,(P-db)%P
    oppB=1 if db>P//2 else 0
    if oppB: db=(P-db)%P
    assert da<=P//K+1 and db<=P//K+1 and 1<=m<=K*K
    return m,da,db,posA,oppB
   bk[key]=(x,y,k)
 N_DIR=70
 for sA,bA,sB,bB in [(P//3+17,P-1-rr(1,1000),2*(P//5)+9,rr(0,P)),(2*(P//3)-19,rr(0,P),P//7+23,P-5)]:
  m_d,dA,dB,posA,oppB=_dir2d(sA,sB,8);u2s(mem,base,dA);u2s(mem,base+64,dB)
  for r_d in range(m_d):
   n_r=(N_DIR-1-r_d)//m_d+1;k0=(r_d+(n_r-1)*m_d) if posA else r_d;st_b=(-768*m_d if posA else 768*m_d)&MASK64;u2s(mem,base+32,(bA+k0*sA)%P);u2s(mem,base+96,(bB+k0*sB)%P);_sr(sim,"tbld_tau0_dual_p256",mem,base+0x1000+768*k0,base,base+32,base+64,base+96,n_r,st_b,oppB)
  for k in range(N_DIR): assert u2l(mem,base+0x1000+768*k)==(bA+k*sA)%P and u2l(mem,base+0x1000+768*k+32)==(bB+k*sB)%P
 for oppB in (0,1):
  for dA,uA0,dB,uB0,n_t in [(P//1000+7,13*(P//1000+7)+5,P//1000+13,P-10*(P//1000+13)-3,69),(P//2+17,P-9,P-5,P-3,37)]:
   u2s(mem,base,dA);u2s(mem,base+32,uA0);u2s(mem,base+64,dB);u2s(mem,base+96,uB0);_,st_tt=_sr(sim,"tbld_tau0_dual_p256",mem,base+0x18000,base,base+32,base+64,base+96,n_t,768,oppB)
   for k in range(n_t): assert u2l(mem,base+0x18000+768*k)==(uA0-k*dA)%P and u2l(mem,base+0x18000+768*k+32)==((uB0+k*dB)%P if oppB else (uB0-k*dB)%P)
   if dA<(1<<250) and dB<(1<<250): assert st_tt<=cnt["ttd_pro_epi"]+2*cnt["ttd_loop_32_fast"]+2*cnt["ttd_slow32_extra"]+5*cnt["ttd_tail_wc"]
 s_c1,b_c1=rr(0,R256),rr(0,R256);u2s(mem,base,s_c1);u2s(mem,base+32,b_c1);_sr(sim,"tbld_c1_p256",mem,base+0x8000,base,base+32,64)
 for k in range(64):
  g=u3l(mem,base+0x8000+64*k);assert g==(((b_c1+k*s_c1)&(R256-1))>>64)
 for s_u,s_f in [(P//3+23,R256-1-rr(1,1000)),(2*(P//3)-31,rr(0,R256))]:
  m_d,d_sm,pos_d=_dirichlet(s_u,16);u2s(mem,base,d_sm);u2s(mem,base+64,((-m_d*s_f) if pos_d else (m_d*s_f))%R256)
  for r_d in range(m_d):
   n_r=(N_DIR-1-r_d)//m_d+1;k0=(r_d+(n_r-1)*m_d) if pos_d else r_d;st_b=(-64*m_d if pos_d else 64*m_d)&MASK64;u2s(mem,base+32,(k0*s_u)%P);u2s(mem,base+96,(k0*s_f)%R256);_sr(sim,"tbld_comb_p256",mem,base+0x10000+64*k0,base,base+32,base+64,base+96,n_r,st_b)
  for k in range(N_DIR):
   assert u2l(mem,base+0x10000+64*k)==(k*s_u)%P;g=u3l(mem,base+0x10000+64*k+32);assert g==(((k*s_f)&(R256-1))>>64)
 for d_sm,u0_t,n_t in [(P//1000+11,17*(P//1000+11)+3,133),(P//2+29,P-5,67)]:
  s_f2,v0_t=rr(0,R256),rr(0,R256);u2s(mem,base,d_sm);u2s(mem,base+32,u0_t);u2s(mem,base+64,s_f2);u2s(mem,base+96,v0_t);_,st_tc=_sr(sim,"tbld_comb_p256",mem,base+0x28000,base,base+32,base+64,base+96,n_t,64)
  for k in range(n_t):
   assert u2l(mem,base+0x28000+64*k)==(u0_t-k*d_sm)%P;assert u3l(mem,base+0x28000+64*k+32)==(((v0_t+k*s_f2)&(R256-1))>>64)
  if d_sm<(1<<250): assert st_tc<=cnt["tcb_pro_epi"]+2*cnt["tcb_loop_64_fast"]+cnt["tcb_slow64_extra"]+5*cnt["tcb_tail_wc"]
 mesh=a64_sim.MeshClusterSim(sim,rows=1,cols=3);HH0,H2S,H2P=0x0,_H2S,_H2P;CBASE,CNTA,CTXA,RTREE=_C0,base+0x100,base+0x200,base+0x280;SEED_B=0xFFC8_0100_0000_0000;seg_yp=ledger.G_GRP*ledger.SEGS_PER_GRP-1;bc_yp,cc_yp,sc_yp=rr(1,R),rr(1,R),rr(1,R);slot_yp=SEED_B+(seg_yp<<7)
 for c in range(3):
  m=mesh.mems[(0,c)];m.write_node_ctx(CTXA,H2P,HH0,CBASE,CNTA,64);write_tree_cfg(m,RTREE,_PBR,c,3)
  for d1 in range(3): m.store64(inv_slot(H2P,d1),H2S+(d1<<15))
  for w in range(16): assert m.load64(slot_yp+8*w)==0
 m0=mesh.mems[(0,0)];u2s(m0,slot_yp,bc_yp);u2s(m0,slot_yp+32,cc_yp);u2s(m0,slot_yp+64,sc_yp);m0.store64(slot_yp+96,seg_yp);u2s(m0,base+0x440,tm(rr(1,P)))
 for i in range(64):
  if i<3:
   pt=ec_mul(rr(1,R),G_PT) if i==0 else (ec_add(G_PT,G_PT) if i==1 else (0,0));u2s(m0,base+0x400,tm(pt[0]));u2s(m0,base+0x420,tm(pt[1]));_,yps=_sr(sim,"yprep_p256",m0,base+0x5000+576*i,base+0x400,base+0x420,100+i,base+0x440,200+i,0);assert yps<=cnt["yprep_wc"]
  else:
   for w in range(72): m0.store64(base+0x5000+576*i+8*w,0 if 24<=w<28 else (((i<<32)|(w-16)) if 28<=w<32 else ((i<<32)|w)))
 mesh.queue_call((0,0),"ypipe_tx_seed_p256",{"x0":CTXA,"x1":slot_yp,"x2":1});mesh.queue_call((0,1),"ypipe_rx_seed_p256",{"x0":CTXA,"x1":SEED_B,"x2":1,"x3":2});mesh.queue_call((0,2),"ypipe_rx_seed_p256",{"x0":CTXA,"x1":SEED_B,"x2":0,"x3":0})
 mesh.queue_call((0,0),"ypipe_tx_pkt64_p256",{"x0":CTXA,"x1":base+0x5000,"x2":1});mesh.queue_call((0,1),"y_pipe_step_p256",{"x0":CTXA,"x1":base+0x15000,"x2":1,"x3":1,"x4":2});mesh.queue_call((0,2),"y_pipe_step_p256",{"x0":CTXA,"x1":base+0x25000,"x2":1,"x3":0,"x4":0})
 for c in range(3): mesh.queue_call((0,c),"bar_quiesce_axis_p256",{"x0":CTXA,"x1":2,"x2":RTREE})
 cross_l1_row,cross_l1_col=0x2222_3333_4444_5555,0x1666_7777_8888_9999;mesh.ports[(0,1)].row.deliver_rx(2,[(cross_l1_row if i==0 else (0x1000_0000_0000_0000+2*i),0,0,1<<63,0x1000_0000_0000_0000+2*i+1,0,0,1<<63) for i in range(256)]);mesh.cores[(0,1)].signal_event()
 mesh.ports[(0,1)].col.deliver_rx(0,[(cross_l1_col if i==0 else (0x2000_0000_0000_0000+2*i),2<<28,0,1<<63,0x2000_0000_0000_0000+2*i+1,2<<28,0,1<<63) for i in range(256)]);mesh.cores[(0,1)].signal_event();tot_st=mesh.run_until_all_halted(quantum=31);assert not mesh.has_pending_packets();wfe_stats=mesh.verify_wfe_wakeup_bound()
 for c in (1,2):
  mc=mesh.mems[(0,c)];assert u2l(mc,slot_yp)==bc_yp and u2l(mc,slot_yp+32)==cc_yp and u2l(mc,slot_yp+64)==sc_yp and mc.load64(slot_yp+96)==seg_yp
 for i in range(64):
  for off in range(0,576,8):
   if 192<=off<224: continue
   v0=m0.load64(base+0x5000+576*i+off);assert mesh.mems[(0,1)].load64(base+0x15000+576*i+off)==v0 and mesh.mems[(0,2)].load64(base+0x25000+576*i+off)==v0
 assert mesh.mems[(0,1)].load64(HH0+(bkt_of(cross_l1_row)<<6))==cross_l1_row;assert mesh.mems[(0,1)].load64(inv_slot(H2P,2))==H2S+(2<<15)+16384
 yp_s=[];pb_ys=PB(tx_sinks={"yp":yp_s});m_ys=FM(ports=pb_ys);m_ys.write_node_ctx(CTXA,H2P,HH0,CBASE,CNTA,16);u2s(m_ys,slot_yp,bc_yp);u2s(m_ys,slot_yp+32,cc_yp);u2s(m_ys,slot_yp+64,sc_yp);m_ys.store64(slot_yp+96,seg_yp);_,st_yt=_sr(sim,"ypipe_tx_seed_p256",m_ys,CTXA,slot_yp,1);assert st_yt<=cnt["ypipe_tx_seed_wc"] and len(yp_s)==1 and len(yp_s[0][1])==2;st_yrs=[]
 for fwd_f in (1,0):
  yp_f=[];pb_yr=PB(tx_sinks={"yp":yp_f});pb_yr.yp.deliver_rx(0,yp_s[0][1]);m_yr=FM(ports=pb_yr);m_yr.write_node_ctx(CTXA,H2P,HH0,CBASE,CNTA,16);_,st_yr=_sr(sim,"ypipe_rx_seed_p256",m_yr,CTXA,SEED_B,fwd_f,2);assert st_yr<=cnt["ypipe_rx_seed_wc"] and u2l(m_yr,slot_yp)==bc_yp and u2l(m_yr,slot_yp+32)==cc_yp and u2l(m_yr,slot_yp+64)==sc_yp and m_yr.load64(slot_yp+96)==seg_yp and len(yp_f)==fwd_f;st_yrs.append(st_yr)
 return {"concurrent_3node_ypipe_entries":64,"ypipe_seed_header_archive_ok":True,"ypipe_seed_tx_rx_steps":[st_yt,st_yrs[0],st_yrs[1]],"ypipe_cross_traffic_preempted_ok":True,"ypipe_fallback_and_zero_entry_ok":True,"ypipe_nchildren2_quiesce_ok":True,"ypipe_mesh_total_steps":tot_st,"ypipe_wfe_vs_transitions":{f"{k}":list(v) for k,v in wfe_stats.items()},}
def chk_mesh(sim,rng,cnt):
 rr=rng.randrange;HH0,H1S,H2S=0x0,_H1S,_H2S;H1P,H2P=_H1P,_H2P;CBASE,SCR=_C0,_S0;CTXA,CNTA,CTREE,RTREE=SCR+0x100,SCR+0x180,SCR+0x200,SCR+0x280;p_L1,p_w2,p_w3=0x1EAD_BEEF_CAFE_BABE,0x0123_4567,(1<<63)|0x5555;coll_L1,coll_w1_lo,coll_w2=0x3777_8888_9999_AAAA,(0x55<<20)|(0x042<<7)|0x12,0x0000_4321;q_reps={}
 for quantum in (7,23):
  mesh=a64_sim.MeshClusterSim(sim,rows=2,cols=2);drain_l1_check=[]
  for r in range(2):
   for c in range(2):
    m=mesh.mems[(r,c)];assert mesh.ports[(r,c)].total_fifo_bytes()==131_584;m.write_node_ctx(CTXA,H2P,HH0,CBASE,CNTA,128);write_tree_cfg(m,CTREE,_PBC,r,2);write_tree_cfg(m,RTREE,_PBR,c,2);m.store64(CNTA,0)
    for d in range(2): m.store64(inv_slot(H2P,d),H2S+(d<<15))
    for blk in range(3):
     dst_r=(r+blk) % 2;src_buf=SCR+0x10000+blk*0x8000
     for s in range(512):
      dst_c=(c+s) % 2
      if (r,c,blk,s)==(0,0,0,5):
       l1,w1,w2,w3=coll_L1,(1<<28)|coll_w1_lo,coll_w2,(1<<63)|(c<<27)|1
      elif (r,c,blk,s)==(1,1,1,7):
       l1,w1,w2,w3=coll_L1,(1<<28)|coll_w1_lo,coll_w2,(1<<63)|(c<<27)|2
      else:
       tag=(r<<13)|(c<<11)|(blk<<9)|s;l1=((tag+1)*0x0013_579B_DF24_68AC)&MASK64;w1=(dst_c<<28)|((tag&0xFF)<<20)|((tag&0x1FFF)<<7)|(tag&0x7F);w2,w3=(tag*31)&0x3FFF,(1<<63)|(c<<27)|tag
      put_rec(m,src_buf+32*s,l1,w1,w2,w3)
     mesh.queue_call((r,c),"tx_col_sched_p256",{"x0":CTXA,"x1":dst_r,"x2":src_buf})
    mesh.queue_call((r,c),"bar_quiesce_axis_p256",{"x0":CTXA,"x1":0,"x2":CTREE})
    for dst_r in range(2):
     buf1=H1S+(dst_r<<15)
     for s in range(512): put_rec(m,buf1+32*s,p_L1,(1<<28)|0x123,p_w2,p_w3)
     k_v=(r+2*c+dst_r) % 4
     if k_v==2: k_v=3
     for s in range(k_v):
      dst_c=(dst_r+s) % 2;l1=0x1500_0000_0000_0000|(r<<40)|(c<<32)|(dst_r<<24)|(s<<8)|1;put_rec(m,buf1+32*s,l1,(dst_c<<28)|s,7,(1<<63)|(c<<27)|s);drain_l1_check.append(((dst_r,dst_c),l1))
     m.store64(inv_slot(H1P,dst_r),buf1+32*k_v);mesh.queue_call((r,c),"drain_tx_col_sched_p256",{"x0":CTXA,"x1":dst_r,"x2":inv_slot(H1P,dst_r)})
    mesh.queue_call((r,c),"bar_quiesce_axis_p256",{"x0":CTXA,"x1":1,"x2":CTREE});mesh.queue_call((r,c),"bar_quiesce_axis_p256",{"x0":CTXA,"x1":2,"x2":RTREE})
    for dst_c in range(2):
     mesh.queue_call((r,c),"drain_tx_row_sched_p256",{"x0":CTXA,"x1":dst_c,"x2":inv_slot(H2P,dst_c)})
    mesh.queue_call((r,c),"bar_quiesce_axis_p256",{"x0":CTXA,"x1":3,"x2":RTREE})
  st_grp=mesh.run_until_all_halted(quantum=quantum);assert not mesh.has_pending_packets();assert mesh.mems[(0,1)].load64(CNTA)>=1
  for r in range(2):
   for c in range(2):
    loc=1 if mesh.mems[(r,c)].load64(CNTA)>=1 else 0;mesh.queue_call((r,c),"bar_tree_pass_p256",{"x0":CTXA,"x1":4,"x2":RTREE,"x3":loc})
  st_3b1=mesh.run_until_all_halted(quantum=quantum)
  for r in range(2):
   for c in range(2):
    rf=mesh.cores[(r,c)].regs[0];assert rf==(1 if r==0 else 0);mesh.queue_call((r,c),"bar_tree_pass_p256",{"x0":CTXA,"x1":4,"x2":CTREE,"x3":rf})
  st_3b2=mesh.run_until_all_halted(quantum=quantum);assert not mesh.has_pending_packets();assert all(mesh.cores[coord].regs[0]==1 for coord in mesh.cores);mesh.verify_wfe_wakeup_bound();p_bkt=bkt_of(p_L1)
  for coord in mesh.mems:
   assert mesh.mems[coord].load64(HH0+(p_bkt<<6))!=p_L1;assert mesh.mems[coord].load64(HH0+(p_bkt<<6)+32)!=p_L1
  for home_c,l1 in drain_l1_check:
   b=bkt_of(l1);hm=mesh.mems[home_c];assert any(hm.load64(HH0+(((b+off)%HHB)<<6)+sl)==l1 for off in range(4) for sl in (0,32))
  tot_wfe_sleeps=sum(c.wfe_sleeps for c in mesh.cores.values());assert tot_wfe_sleeps>0;q_reps[f"q{quantum}"]={"steps":st_grp+st_3b1+st_3b2,"wfe_sleeps":tot_wfe_sleeps,"packets_delivered":dict(mesh.delivered_counts),"global_stop_all_1":True,}
 nols64_sim=a64_sim.AArch64Sim("tx1:\n str x1, [x0, #0x00]\n add x2, x0, #0x40\n stp x8, x9, [x2, #0]\n stp x10, x11, [x2, #16]\n" " stp x12, x13, [x2, #32]\n stp x14, x15, [x2, #48]\n ret\n" "rx1:\n ldr x1, [x0, #0x80]\n add x2, x0, #0xC0\n ldp x8, x9, [x2, #0]\n ldp x10, x11, [x2, #16]\n" " ldp x12, x13, [x2, #32]\n ldp x14, x15, [x2, #48]\n ret\n")
 for pname,pbase in (("col",_PC),("row",_PR),("yp",_PY),("bar_col",_PBC),("bar_row",_PBR)):
  sink_s=[];pb_s=PB(tx_sinks={pname: sink_s});m_s=FM(ports=pb_s);words=tuple(rng.getrandbits(64) for _ in range(8));init_r={"x0":pbase,"x1":(1<<48)|0x123456789}
  for wi,wv in enumerate(words): init_r[f"x{8 + wi}"]=wv
  _,st_txs=nols64_sim.run("tx1",init_r,m_s);assert st_txs==7 and sink_s==[(0x123456789,[words])];getattr(pb_s,pname).deliver_rx(0x987654321,[words]);rg_rxs,st_rxs=_sr(nols64_sim,"rx1",m_s,pbase);assert st_rxs==7 and rg_rxs["x1"]==0x987654321 and tuple(rg_rxs[f"x{8 + wi}"] for wi in range(8))==words and not getattr(pb_s,pname).rx_ready
 sink_y2=[];pb_y2=PB(tx_sinks={"yp":sink_y2});m_y2=FM(ports=pb_y2);l2a,l2b=tuple(rng.getrandbits(64) for _ in range(8)),tuple(rng.getrandbits(64) for _ in range(8));m_y2.store64(_PY,(2<<48)|7)
 for ln in (l2a,l2b):
  for wi,wv in enumerate(ln): m_y2.store64(_PY+0x40+8*wi,wv)
 assert sink_y2==[(7,[l2a,l2b])];pb_y2.yp.deliver_rx(6,[l2a,l2b])
 assert [tuple(m_y2.load64(_PY+0xC0+8*wi) for wi in range(8)) for _ in range(2)]==[l2a,l2b] and not pb_y2.yp.rx_ready
 p0_recs=[(100,1000+(499-i),i,5000+i) for i in range(500)]+[(200,20,11,2),(200,10,10,1),(300,30,12,3),(300,40,12,4),(400,50,13,5),(400,60,14,6),(450,55,17,9),(450,55,18,9),(500,95,16,8),(500,70,15,7),];p0_recs.sort(key=lambda r: r[0]);assert p0_recs[500][1]==20 and p0_recs[501][1]==10;emitted_p0,scan_steps,i_p0,n_p0=[],0,0,len(p0_recs)
 while i_p0<n_p0:
  j_p0=i_p0+1;scan_steps+=1
  while j_p0<n_p0 and p0_recs[j_p0][0]==p0_recs[i_p0][0]:
   j_p0+=1;scan_steps+=1
  if j_p0-i_p0==2:
   r0,r1=p0_recs[i_p0],p0_recs[i_p0+1]
   if r0[1]!=r1[1]:
    r_lo,r_hi=(r0,r1) if r0[1]<r1[1] else (r1,r0)
    if r_lo[2]!=r_hi[2] and r_lo[3]!=r_hi[3] and 0<r_hi[1]-r_lo[1]<(1<<D_BITS):
     emitted_p0.append((r_lo,r_hi))
  i_p0=j_p0
 assert scan_steps==n_p0 and len(emitted_p0)==3 and [e[0][0] for e in emitted_p0]==[200,400,500];assert all(0<e[1][1]-e[0][1]<(1<<D_BITS) for e in emitted_p0);r_small,sid=67,[1,3,9,24]
 for c0 in (-1,0,1):
  for c1 in (-1,0,1):
   for c2 in (-1,0,1):
    for c3 in (-1,0,1):
     if (c0,c1,c2,c3)!=(0,0,0,0):
      assert (c0*sid[0]+c1*sid[1]+c2*sid[2]+c3*sid[3])%r_small!=0
 X1,X1p,X2,X2p=sid
 for a1,a1p,a2,a2p,s1,s2,s1p,s2p in [(X1,X1p,X2,X2p,1,1,1,-1),(X1,X1,X2,X2p,1,1,1,1),(X1,X1,X2,X2,1,1,1,-1)]:
  rank1_tot,rank2_tot=0,0
  for tau in (1,-1):
   for taup in (1,-1):
    det=-s1*taup*s2p+s1p*tau*s2;sols=0
    for y1 in range(r_small):
     for y2 in range(r_small):
      if (a1+s1*y1-tau*(a2+s2*y2))%r_small==0 and (a1p+s1p*y1-taup*(a2p+s2p*y2))%r_small==0: sols+=1
    if det==0: assert sols==0;rank1_tot+=sols
    else: assert abs(det)==2 and sols==1;rank2_tot+=sols
  assert rank1_tot==0 and rank2_tot==2
 for k1 in range(4):
  for k2 in range(k1+1,4):
   for k1p in range(4):
    for k2p in range(k1p+1,4):
     for s1 in (1,-1):
      for s2 in (1,-1):
       for s1p in (1,-1):
        for s2p in (1,-1):
         if (k1,k2,s1,s2)==(k1p,k2p,s1p,s2p): continue
         for tau in (1,-1):
          for taup in (1,-1):
           if -s1*taup*s2p+s1p*tau*s2==0:
            assert (s1*(tau*sid[k2]-sid[k1])-s1p*(taup*sid[k2p]-sid[k1p]))%r_small!=0
 assert ledger.L_SEG==ledger.BATCHES_PER_SEG*ledger.B_Y;m_h,a_h=rr(1,P),rr(0,P);X1_p=ec_mul(rr(1,R),G_PT);assert X1_p is not None;d_p=rr(1,1<<D_BITS)
 while True:
  x2c=(X1_p[0]+d_p*pow(1<<64,-1,P))%P;rhs=(pow(x2c,3,P)-3*x2c+B_CURVE)%P
  if pow(rhs,(P-1)//2,P)==1:
   X2_p=(x2c,pow(rhs,(P+1)//4,P));break
  d_p=rr(1,1<<D_BITS)
 Y_seg1=ec_mul(rr(1,R),G_PT);assert Y_seg1 is not None;r1_seg1,lam1_seg=rr(1,P),rr(1,P)
 def _r_seg(y_pt,r_blind):
  pb=PB(tx_sinks={"col":[]});m=FM(ports=pb);m.write_node_ctx(CTXA,H2P,HH0,CBASE,CNTA,16);d0s={((f256((m_h*ec_add(xpt,y_pt if sgn==1 else ec_neg(y_pt))[0]+a_h)%P)>>64)>>156)&M36 for xpt in (X1_p,X2_p) for sgn in (1,-1)}
  for d0v in d0s: m.store64(inv_slot(H1P,d0v),H1S+(d0v<<15))
  _run_pair_batch(sim,m,SCR,_T0,H1P,CTXA,X1_p,X2_p,y_pt,d_p,m_h,a_h,lam1_seg,r_blind,42,0,1<<63)
  return sorted((d0v,tuple(m.load64(H1S+(d0v<<15)+8*w) for w in range(4))) for d0v in d0s)
 _=_r_seg(ec_mul(rr(1,R),G_PT),rr(1,P));out_seg1_A=_r_seg(Y_seg1,r1_seg1);_=_r_seg(ec_mul(rr(1,R),G_PT),rr(1,P));out_seg1_B=_r_seg(Y_seg1,r1_seg1);assert out_seg1_A==out_seg1_B;sw_pb=a64_sim.SwitchPortBank();sw_m=FM(ports=sw_pb);sw_cfg=_S0+0x9000
 for i_sw in range(8):
  sw_m.store64(sw_cfg+8*i_sw,a64_sim.PORT_BASE+(i_sw<<8));sw_m.store64(sw_cfg+64+8*i_sw,a64_sim.PORT_BASE+((8+i_sw)<<8))
 sw_m.store64(sw_cfg+128,0);sw_m.store64(sw_cfg+136,256);l256=[tuple((i_l<<8)|w for w in range(8)) for i_l in range(256)];l1=[(0xA1,0xA2,0xA3,0xA4,0xA5,0xA6,0xA7,0xA8)];l2=[(0xB1,0xB2,0xB3,0xB4,0xB5,0xB6,0xB7,0xB8),(0xC1,0xC2,0xC3,0xC4,0xC5,0xC6,0xC7,0xC8)];sw_pb.in_ports[0].deliver_rx((256<<48)|3,l256,preserve_hdr=True)
 sw_pb.in_ports[2].deliver_rx((1<<48)|1,l1,preserve_hdr=True);sw_pb.in_ports[5].deliver_rx((2<<48)|3,l2,preserve_hdr=True);rg_sw1,st_sw1=_sr(sim,"sw8_step_p256",sw_m,sw_cfg);assert rg_sw1["x0"]==2 and sw_pb.out_ports[3].tx_committed and sw_pb.out_ports[1].tx_committed and sw_pb.in_ports[5].rx_ready;assert sw_pb.out_ports[1].take_committed_tx()==(1,l1)
 sw_c=sim.init_core("sw8_step_p256",{"x0":sw_cfg},sw_m)
 while not sw_c.halted and not sw_c.waiting_wfe: sim.step_core(sw_c)
 assert sw_c.waiting_wfe and sw_c.steps<=cnt["sw8_scan_wc"];assert sw_pb.out_ports[3].take_committed_tx()==(3,l256);sw_c.signal_event()
 while not sw_c.halted: sim.step_core(sw_c)
 assert sw_c.regs[0]==0 and sw_c.wfe_count==1;rg_sw3,st_sw3=_sr(sim,"sw8_step_p256",sw_m,sw_cfg);assert rg_sw3["x0"]==1 and sw_pb.out_ports[3].take_committed_tx()==(3,l2);sw_tot_st=st_sw1+sw_c.steps+st_sw3;assert sw_tot_st<=cnt["sw8_pkt256_stage_wc"]+cnt["sw8_pkt1_stage_wc"]+cnt["sw8_pkt2_stage_wc"]
 ms_sw8=a64_sim.run_multistage_sw8_quiesce_test(sim,cnt)
 return {"distributed_2x2_full_protocol_runs":q_reps,"nols64_scalar_fifo_all_5_ports_ok":True,"sw8_contention_wfe_steps":sw_tot_st,"sw8_multistage_96core_quiesce":ms_sw8,"phase0_heavy_bin_linear_scan_steps_eq_n":True,"lemma3_rank1_zero_rank2_exact_2_on_Z67":True,"segment_local_batching_invariant":True,}
def _pop_tbl(mem,tbl_base,x1_pt: tuple,x2_pt: tuple,y_pt: tuple,m_hash,a_hash,lam1,lam1p,half_off: int=0,tau_only: bool=False,dp_idx: int=0):
 t_mont=tm(y_pt[0]);x1_m,x2_m=tm(x1_pt[0]),tm(x2_pt[0]);e_sum=(lam1p*(x1_m+x2_m))%P;e_prod=(lam1p*mmr(x1_m,x2_m))%P;tau_bases=list(TAU0_W_BASES)
 for k,wv in enumerate(ex6(t_mont)):
  term=((-e_sum)*(wv<<WIN_SHIFTS[k])*IR256)%P
  if k==0: term=(term+e_prod)%P
  u2s(mem,tau_bases[k]+wv*768+dp_idx*64+half_off,term)
 if tau_only: return tau_bases
 lam1_inv=pow(lam1,-1,P);lam1_sq=(lam1*lam1)%P;c1_bases_pair,cb_bases_pair=[],[]
 for idx_x,(xx,yx) in enumerate((x1_pt,x2_pt)):
  i_mont=tm((lam1_inv*pow((y_pt[0]-xx)%P,-1,P))%P);w_raw_sq=i_mont*i_mont;m_red=(w_raw_sq*pow(-P,-1,R256))&(R256-1);w_full=(w_raw_sq+m_red*P)>>256;w_lo,w_carry=w_full&(R256-1),w_full>>256;assert w_carry in (0,1);c1_raw=[tbl_base+(64+16*idx_x+k)*(1<<49) for k in range(6)]
  cb_raw=[tbl_base+(70+16*idx_x+k)*(1<<49) for k in range(6)];cb_w5_c1_raw=tbl_base+(76+16*idx_x)*(1<<49);c1_b=[c1_raw[k]|(_INV42_OR if k in (2,5) else 0) for k in range(6)];cb_b=[cb_raw[k]|(_INV42_OR if k in (2,5) else 0) for k in range(6)]+[cb_w5_c1_raw|_INV42_OR];c1_bases_pair.append(c1_b);cb_bases_pair.append(cb_b)
  c1_coef=(lam1*m_hash*(3*xx*xx+A_CURVE)*IR256)%P;c1_const_f=f256((m_hash*xx+a_hash)%P);c1_steps_f=[f256((c1_coef<<WIN_SHIFTS[k])%P) for k in range(6)]
  for i_cand in ((i_mont,i_mont+P) if i_mont<EPS else (i_mont,)):
   for k,wv in enumerate(ex6(i_cand)):
    f192=(((c1_const_f if k==0 else 0)+wv*c1_steps_f[k])&(R256-1))>>64;idx_w=(_INV42_MASK^wv) if k in (2,5) else wv;addr=c1_raw[k]+(idx_w<<6);mem.store64(addr,f192&MASK64);mem.store64(addr+8,(f192>>64)&MASK64);mem.store64(addr+16,(f192>>128)&MASK64)
  u_coef=(lam1_sq*m_hash*yx*IR256)%P;f_coef=(lam1_sq*m_hash*2*yx*yx*IR256)%P;cb_steps_f=[f256((f_coef<<WIN_SHIFTS[k])%P) for k in range(6)]
  for (wc_lo,wc_c) in ((w_lo,w_carry),(w_lo,1-w_carry)):
   for k,wv in enumerate(ex6(wc_lo,wc_c)):
    u_val=(u_coef*(wv<<WIN_SHIFTS[k]))%P;f192=((wv*cb_steps_f[k])&(R256-1))>>64
    if k==5:
     raw_b=cb_w5_c1_raw if (wv>>42) else cb_raw[5];addr=raw_b+((_INV42_MASK^(wv&_INV42_MASK))<<6)
    elif k==2:
     addr=cb_raw[2]+((_INV42_MASK^wv)<<6)
    else:
     addr=cb_raw[k]+(wv<<6)
    u2s(mem,addr,u_val);mem.store64(addr+32,f192&MASK64);mem.store64(addr+40,(f192>>64)&MASK64);mem.store64(addr+48,(f192>>128)&MASK64)
 return tau_bases,c1_bases_pair[0],cb_bases_pair[0],c1_bases_pair[1],cb_bases_pair[1]
def chk_e2e(sim,rng,cnt):
 rr=rng.randrange;results={};HH0,TB0=0x0,_T0;H1S,H2S=_H1S,_H2S;H1P,H2P=_H1P,_H2P;CBASE,SCR=_C0,_S0;NCTX=SCR+0x5100;modes=[("rand_p",rr(2,P-1),0),("rand_n",rr(2,P-1),1),("one_p",1,0),("neg1_n",P-1,1)]
 for mname,lam1_val,sigma2_neg in modes:
  secret_x=rr(1,R);Q_pt=ec_mul(secret_x,G_PT);assert Q_pt is not None;m_hash,a_hash=rr(1,P),rr(0,P)
  while True:
   a1,b1=rr(1,R),rr(1,R);X1_A,X1_B=ec_mul(a1,G_PT),ec_mul(b1,G_PT);d_A=rr(1,1<<D_BITS);x2A=(X1_A[0]+d_A*I64)%P;rhsA=(pow(x2A,3,P)-3*x2A+B_CURVE)%P
   if pow(rhsA,(P-1)//2,P)!=1: continue
   X2_A=(x2A,pow(rhsA,(P+1)//4,P));d_B=rr(1,1<<D_BITS);x2B=(X1_B[0]+d_B*I64)%P;rhsB=(pow(x2B,3,P)-3*x2B+B_CURVE)%P
   if pow(rhsB,(P-1)//2,P)!=1: continue
   X2_B=(x2B,pow(rhsB,(P+1)//4,P));yA_p,yA_q=rr(1,R),rr(1,R);Y_A=ec_add(ec_mul(yA_p,G_PT),ec_mul(yA_q,Q_pt));Z_star=ec_add(X1_A,Y_A)
   if Z_star is None or Y_A is None: continue
   k_diff=rr(1,R);yB_q=(k_diff-yA_q)%R;yB_p=(b1-a1-yA_p-k_diff*secret_x)%R;Y_B=ec_add(ec_mul(yB_p,G_PT),ec_mul(yB_q,Q_pt))
   if Y_B is None: continue
   assert ec_add(X1_B,ec_neg(Y_B))==Z_star;L_star=f256((m_hash*Z_star[0]+a_hash)%P)>>64;g0_r=L_star&((1<<20)-1);g1_r=(L_star>>64)&((1<<14)-1);g2_r=(L_star>>128)&((1<<14)-1)
   if 128<=g0_r<(1<<20)-128 and 128<=g1_r<(1<<14)-128 and 128<=g2_r<(1<<14)-128: break
  d0_star=(L_star>>156)&M36;d1_star=(L_star>>28)&M36;w0_star=(((L_star>>64)&(MASK64^0x3FFF))|((L_star>>142)&0x3FFF));bkt_star=bkt_of(w0_star)
  if mname=="rand_p":r_A,c_A,seg_A,uhi_A,r_B,c_B,seg_B,uhi_B,hx,hy=1,2,ledger.G_GRP*ledger.SEGS_PER_GRP-1,0xFF,0,1,0x80004321,0xAA,2,1
  elif mname=="rand_n":r_A,c_A,seg_A,uhi_A,r_B,c_B,seg_B,uhi_B,hx,hy=2,1,ledger.G_GRP*ledger.SEGS_PER_GRP-1,0xFF,0,2,0x80004321,0xAA,1,2
  else: r_A,c_A,seg_A,uhi_A,r_B,c_B,seg_B,uhi_B,hx,hy=0x123456789,0x23456789A,ledger.G_GRP*ledger.SEGS_PER_GRP-1,0xFF,0x3456789AB,0x456789ABC,0x80004321,0xAA,0,0
  assert (1<<31)<=seg_A<(1<<32) and seg_B>=(1<<31)
  def pack_ytags(r_s,seg_i,uhi_i): return ((r_s<<13)|(seg_i&0x1FFF)),((uhi_i<<19)|(seg_i>>13))
  def run_source(x1_pt,x2_pt,y_pt,d_star,r_src,c_src,seg_i,uhi_i,pf_c):
   col_sink=[];pb=PB(tx_sinks={"col":col_sink});mem=FM(ports=pb);mem.write_node_ctx(NCTX,H2P,HH0,CBASE,SCR+0x5000,1024);d0s={((f256((m_hash*ec_add(xpt,y_pt if sgn==1 else ec_neg(y_pt))[0]+a_hash)%P)>>64)>>156)&M36 for xpt in (x1_pt,x2_pt) for sgn in (1,-1)}
   for d0_v in d0s:
    mem.store64(inv_slot(H1P,d0_v),H1S+(d0_v<<15)+((pf_c*32) if d0_v==d0_star else 0))
   yw2,yw3=pack_ytags(r_src,seg_i,uhi_i);fwd_st,bwd_st=_run_pair_batch(sim,mem,SCR,TB0,H1P,NCTX,x1_pt,x2_pt,y_pt,d_star,m_hash,a_hash,lam1_val,rr(1,P),yw2,yw3,(1<<63)|(c_src<<27),sigma2_neg,use_driver=(pf_c==512),)
   if pf_c==512: assert len(col_sink)==1
   _,tx_st=_sr(sim,"block_tx_512_p256",mem,_PC,d0_star,H1S+(d0_star<<15));dst,lines=col_sink[-1];assert dst==d0_star and len(lines)==256
   return lines,fwd_st,bwd_st,tx_st
  lines_A,fwd_stA,bwd_stA,tx_stA=run_source(X1_A,X2_A,Y_A,d_A,r_A,c_A,seg_A,uhi_A,512);lines_B,fwd_stB,bwd_stB,tx_stB=run_source(X1_B,X2_B,Y_B,d_B,r_B,c_B,seg_B,uhi_B,0)
  def run_relay(lines_in,r_src):
   row_sink=[];pb=PB(tx_sinks={"row":row_sink});pb.col.deliver_rx(r_src,lines_in);mem=FM(ports=pb);mem.write_node_ctx(NCTX,H2P,HH0,CBASE,SCR+0x5000,1024);mem.store64(inv_slot(H2P,0),H2S);mem.store64(inv_slot(H2P,d1_star),H2S+(d1_star<<15));_,r1_st=_sr(sim,"relay1_block_p256",mem,NCTX)
   _sr(sim,"block_tx_512_p256",mem,_PR,d1_star,H2S+(d1_star<<15));dst,lines_out=row_sink[-1];assert dst==d1_star and len(lines_out)==256
   return lines_out,r1_st
  h2_lines_A,r1_stA=run_relay(lines_A,r_A);h2_lines_B,r1_stB=run_relay(lines_B,r_B);pb_H=PB();mem_H=FM(ports=pb_H);cand_cnt_addr=SCR+0x5000;mem_H.store64(cand_cnt_addr,0);mem_H.write_node_ctx(NCTX,H2P,HH0,CBASE,cand_cnt_addr,1024);pb_H.row.deliver_rx(c_A,h2_lines_A);regs_H1,hb_st1=_sr(sim,"home_block_p256",mem_H,NCTX);assert regs_H1["x0"]==0;pb_H.row.deliver_rx(c_B,h2_lines_B)
  regs_H2,hb_st2=_sr(sim,"home_block_p256",mem_H,NCTX);assert regs_H2["x0"]==0;n_cands=mem_H.load64(cand_cnt_addr);assert n_cands>=1;rec_x=None;br_st=0
  for ci in range(n_cands):
   def dec(off):
    w0,w1,w2,w3=[mem_H.load64(CBASE+128*ci+off+8*k) for k in range(4)];assert (w1>>28)==d1_star and w0<(1<<64);r_dec=(w2>>28)&M36;c_dec=(w3>>27)&M36;seg_dec=((w3&0x7FFFF)<<13)|((w2>>15)&0x1FFF);uhi_dec=(w3>>19)&0xFF
    return r_dec,c_dec,seg_dec,uhi_dec,(w0,(w1>>20)&0xFF,w1&0xFFFFF,w2&0x3FFF)
   da,db=dec(0),dec(32)
   if {da[:4],db[:4]}=={(r_A,c_A,seg_A,uhi_A),(r_B,c_B,seg_B,uhi_B)}:
    if mname in ("rand_p","rand_n"):
     assert (hx,hy)!=(0,0) and c_A>0 and c_B>0;sc_A,sc_B=rr(1,R),rr(1,R);ulo_A,ulo_B=rr(16),rr(16);bc_A=(yA_p-(16*uhi_A+ulo_A)*sc_A)%R;bc_B=(yB_p-(16*uhi_B+ulo_B)*sc_B)%R;cl=a64_sim.MeshClusterSim(sim,rows=3,cols=3);REQ_B,RCNT_A,SEED_B,XMEM_A=0xFFE0_0000_0000_0000,SCR+0x5200,0xFFC8_0100_0000_0000,SCR+0x6400;CT_A,RT_A,ANS_B,TX_B=SCR+0x5300,SCR+0x5380,SCR+0x5400,SCR+0x7000
     for (rr_n,cc_n),mm in cl.mems.items():
      mm.write_node_ctx(NCTX,H2P,HH0,CBASE,cand_cnt_addr,1024,REQ_B,RCNT_A,16);write_tree_cfg(mm,CT_A,_PBC,rr_n,3);write_tree_cfg(mm,RT_A,_PBR,cc_n,3)
      for w in range(8): assert mm.load64(ANS_B+8*w)==0
     for r_coh,seg_v,bc_v,cq_v,sc_v in [(r_A,seg_A,bc_A,yA_q,sc_A),(r_B,seg_B,bc_B,yB_q,sc_B)]:
      s_slot=SEED_B+(seg_v<<7)
      for c_f in (1,2):
       for w in range(16): assert cl.mems[(r_coh,c_f)].load64(s_slot+8*w)==0
      lm=cl.mems[(r_coh,0)];u2s(lm,s_slot,bc_v);u2s(lm,s_slot+32,cq_v);u2s(lm,s_slot+64,sc_v);lm.store64(s_slot+96,seg_v)
      cl.queue_call((r_coh,0),"ypipe_tx_seed_p256",{"x0":NCTX,"x1":s_slot,"x2":r_coh*3+1})
      cl.queue_call((r_coh,1),"ypipe_rx_seed_p256",{"x0":NCTX,"x1":SEED_B,"x2":1,"x3":r_coh*3+2})
      cl.queue_call((r_coh,2),"ypipe_rx_seed_p256",{"x0":NCTX,"x1":SEED_B,"x2":0,"x3":0})
     yp_st_cl=cl.run_until_all_halted(quantum=19);assert not cl.has_pending_packets() and cl.verify_wfe_wakeup_bound();br_st+=yp_st_cl
     for coord,xl in [((r_A,c_A),[(0,X2_A),(a1,X1_A)]),((r_B,c_B),[(0,X2_B),(b1,X1_B)])]:
      sm=cl.mems[coord]
      for xi,(ax_v,xp_v) in enumerate(xl):
       u2s(sm,XMEM_A+96*xi,ax_v);u2s(sm,XMEM_A+96*xi+32,xp_v[0]);u2s(sm,XMEM_A+96*xi+64,xp_v[1])
     hm_d=cl.mems[(hx,hy)]
     for ep_i in (0,1):
      ws=[mem_H.load64(CBASE+128*ci+32*ep_i+8*k) for k in range(4)]
      for k in range(4): hm_d.store64(TX_B+64*ep_i+8*k,ws[k])
      hm_d.store64(TX_B+64*ep_i+32,hx);hm_d.store64(TX_B+64*ep_i+40,hy);hm_d.store64(TX_B+64*ep_i+48,0);hm_d.store64(TX_B+64*ep_i+56,ep_i);cl.queue_call((hx,hy),"res_tx_col_sched_p256",{"x0":NCTX,"x1":(ws[2]>>28)&M36,"x2":TX_B+64*ep_i,"x3":0})
     for coord in cl.mems:
      cl.queue_call(coord,"res_quiesce_axis_p256",{"x0":NCTX,"x1":0,"x2":CT_A});cl.queue_call(coord,"res_quiesce_axis_p256",{"x0":NCTX,"x1":2,"x2":RT_A})
     r1_st_cl=cl.run_until_all_halted(quantum=19);assert not cl.has_pending_packets() and cl.verify_wfe_wakeup_bound()
     for coord,mm in cl.mems.items(): assert mm.load64(RCNT_A)==(1 if coord in ((r_A,c_A),(r_B,c_B)) else 0)
     for coord in ((r_A,c_A),(r_B,c_B)):
      sm=cl.mems[coord];w0_t,w1_t,w2_t,w3_t=[sm.load64(REQ_B+8*k) for k in range(4)];uh,l0t_t,g0_t,g2_t=(w3_t>>19)&0xFF,(w1_t>>20)&0xFF,w1_t&0xFFFFF,w2_t&0x3FFF;seg_d=((w3_t&0x7FFFF)<<13)|((w2_t>>15)&0x1FFF);s_slot=SEED_B+(seg_d<<7);assert sm.load64(s_slot+96)==seg_d;bc_e,cq_e,sc_e=u2l(sm,s_slot),u2l(sm,s_slot+32),u2l(sm,s_slot+64);xlist=[(u2l(sm,XMEM_A+96*xi),(u2l(sm,XMEM_A+96*xi+32),u2l(sm,XMEM_A+96*xi+64))) for xi in (0,1)]
      rm=FM();rb=_S0;u2s(rm,rb+0x100,tm(m_hash));y0_e=ec_add(ec_mul((bc_e+16*uh*sc_e)%R,G_PT),ec_mul(cq_e,Q_pt));s1_e,s4_e=ec_mul(sc_e,G_PT),ec_mul((4*sc_e)%R,G_PT);pts_a,stp_a,scr_a=rb+0x1000,rb+0x2000,rb+0x3000;cur_p=y0_e
      for l in range(4):
       u2s(rm,pts_a+64*l,tm(cur_p[0]));u2s(rm,pts_a+64*l+32,tm(cur_p[1]));u2s(rm,stp_a+64*l,tm(s4_e[0]));u2s(rm,stp_a+64*l+32,tm(s4_e[1]));cur_p=ec_add(cur_p,s1_e)
      found_ep=None
      for bi in range(4):
       for l in range(4):
        yx=fm(u2l(rm,pts_a+64*l));yy=fm(u2l(rm,pts_a+64*l+32))
        for ax_e,xpt_e in xlist:
         for sb in (0,1):
          zpt=ec_add(xpt_e,(yx,(-yy)%P) if sb else (yx,yy))
          if zpt is None: continue
          u2s(rm,rb+0x120,tm(zpt[0]));_,st_m=_sr(sim,"gfp_mul_p256",rm,rb+0x140,rb+0x100,rb+0x120);u2s(rm,rb+0x160,(fm(u2l(rm,rb+0x140))+a_hash)%P);_,st_f=_sr(sim,"yprep_frac256_p256",rm,rb+0x180,rb+0x160);br_st+=st_m+st_f;l192_c=u2l(rm,rb+0x180)>>64;w0_c=(((l192_c>>64)&(MASK64^0x3FFF))|((l192_c>>142)&0x3FFF))
          if (((l192_c>>156)&M36)==d0_star and ((l192_c>>28)&M36)==d1_star and w0_c==w0_t and ((l192_c>>20)&0xFF)==l0t_t and (((g0_t-(l192_c&0xFFFFF)+21)&0xFFFFF)<=30) and (((g2_t-((l192_c>>128)&0x3FFF)+10)&0x3FFF)<=19)):
           u_hit=16*uh+4*bi+l;sg_v=-1 if sb else 1;found_ep=((ax_e+sg_v*(bc_e+u_hit*sc_e))%R,(sg_v*cq_e)%R);break
         if found_ep: break
        if found_ep: break
       if found_ep: break
       if bi<3:
        _,st_y=_sr(sim,"ychain_batch_p256",rm,pts_a,stp_a,scr_a,4);br_st+=st_y
      assert found_ep is not None and sm.load64(REQ_B+32)==hx and sm.load64(REQ_B+40)==hy;u2s(sm,REQ_B+64,found_ep[0]);u2s(sm,REQ_B+96,found_ep[1]);cl.queue_call(coord,"res_tx_col_sched_p256",{"x0":NCTX,"x1":sm.load64(REQ_B+32),"x2":REQ_B,"x3":1})
     for coord in cl.mems:
      cl.queue_call(coord,"res_quiesce_axis_p256",{"x0":NCTX,"x1":1,"x2":CT_A});cl.queue_call(coord,"res_quiesce_axis_p256",{"x0":NCTX,"x1":3,"x2":RT_A})
     r3_st_cl=cl.run_until_all_halted(quantum=19);assert not cl.has_pending_packets() and cl.verify_wfe_wakeup_bound();assert u2l(cl.mems[(0,0)],CBASE)==0;ep1=(u2l(hm_d,CBASE),u2l(hm_d,CBASE+32));ep2=(u2l(hm_d,CBASE+64),u2l(hm_d,CBASE+96));home_x=None
     for es in (1,-1):
      lp,rq=(ep1[0]-es*ep2[0])%R,(es*ep2[1]-ep1[1])%R
      if rq!=0:
       xc=(lp*pow(rq,-1,R))%R
       if ec_mul(xc,G_PT)==Q_pt: home_x=xc;break
     assert home_x is not None;hm_d.store64(ANS_B,1);u2s(hm_d,ANS_B+8,home_x);hm_d.store64(ANS_B+40,hx);hm_d.store64(ANS_B+48,hy);assert cl.mems[(0,0)].load64(ANS_B)==0 and u2l(cl.mems[(0,0)],ANS_B+8)==0
     for coord in cl.mems: cl.queue_call(coord,"ans_tree_pass_p256",{"x0":RT_A,"x1":ANS_B})
     r4_row_st=cl.run_until_all_halted(quantum=19);assert cl.cores[(0,0)].regs[0]==0 and u2l(cl.mems[(0,0)],ANS_B+8)==0 and cl.cores[(hx,0)].regs[0]==1 and u2l(cl.mems[(hx,0)],ANS_B+8)==home_x
     for coord in cl.mems: cl.queue_call(coord,"ans_tree_pass_p256",{"x0":CT_A,"x1":ANS_B})
     r4_col_st=cl.run_until_all_halted(quantum=19);assert not cl.has_pending_packets() and cl.verify_wfe_wakeup_bound();assert all(cl.cores[k].regs[0]==1 for k in cl.cores);br_st+=r1_st_cl+r3_st_cl+r4_row_st+r4_col_st;m00=cl.mems[(0,0)];assert m00.load64(ANS_B)==1 and m00.load64(ANS_B+40)==hx and m00.load64(ANS_B+48)==hy;rec_x=u2l(m00,ANS_B+8);assert ec_mul(rec_x,G_PT)==Q_pt
     pb_rc=PB();pb_rc.row.deliver_rx(0,[(0,)*8]);m_rc=FM(ports=pb_rc);m_rc.store64(RCNT_A,1);m_rc.write_node_ctx(NCTX,H2P,HH0,CBASE,cand_cnt_addr,1,REQ_B,RCNT_A,1);_sr(sim,"res_rx_row_p256",m_rc,NCTX,0);assert m_rc.load64(RCNT_A)==1 and not pb_rc.row.rx_ready
    else:
     for es in (1,-1):
      lhs_p=(a1+yA_p-es*(b1-yB_p))%R;rhs_q=(es*(-yB_q)-yA_q)%R
      if rhs_q!=0:
       xc=(lhs_p*pow(rhs_q,-1,R))%R
       if ec_mul(xc,G_PT)==Q_pt: rec_x=xc;break
  assert rec_x==secret_x
  results[mname]={"rec_x_exact_256bit_secret":True,**({"home_coord":[hx,hy],"follower_ypipe_seed_zero_prepop":True,"r4_ans_delivered_to_00":True} if mname in ("rand_p","rand_n") else {"full_36bit_src_tag_roundtrip":True}),"live_br_st":br_st,"bkt_star_in_15_52EiB":bkt_star<HHB,"fwd_pair_steps":fwd_stB,"bwd_pair_steps":bwd_stB,"btx_steps":tx_stB,"relay1_steps":r1_stB,"home_steps_block1":hb_st1,"home_steps_block2":hb_st2,}
 CT3,RT3,ANS3=SCR+0x5300,SCR+0x5380,SCR+0x5400;max_atp_st=0
 for case_tag,winners in [("zero",[])]+[(f"h_{r}_{c}",[(r,c,rr(1,R))]) for r in range(3) for c in range(3) if (r,c)!=(0,0)]+[("dual",[(1,2,rr(1,R)),(2,1,rr(1,R))])]:
  m3=a64_sim.MeshClusterSim(sim,rows=3,cols=3)
  for (rn,cn),mm in m3.mems.items(): write_tree_cfg(mm,CT3,_PBC,rn,3);write_tree_cfg(mm,RT3,_PBR,cn,3)
  for wr,wc,wx in winners: mm=m3.mems[(wr,wc)];mm.store64(ANS3,1);u2s(mm,ANS3+8,wx);mm.store64(ANS3+40,wr);mm.store64(ANS3+48,wc)
  for pass_t in (RT3,CT3):
   pre={k:c.steps for k,c in m3.cores.items()}
   for k in m3.mems: m3.queue_call(k,"ans_tree_pass_p256",{"x0":pass_t,"x1":ANS3})
   m3.run_until_all_halted(quantum=13)
   for k,c in m3.cores.items(): st_p=c.steps-pre[k];assert st_p<=cnt["ans_tree_pass_wc"];max_atp_st=max(max_atp_st,st_p)
  assert not m3.has_pending_packets() and m3.verify_wfe_wakeup_bound();m00=m3.mems[(0,0)]
  if not winners: assert all(m3.cores[k].regs[0]==0 for k in m3.cores) and m00.load64(ANS3)==0 and u2l(m00,ANS3+8)==0
  else:
   assert all(m3.cores[k].regs[0]==1 for k in m3.cores) and m00.load64(ANS3)==1
   got_t=(m00.load64(ANS3+40),m00.load64(ANS3+48),u2l(m00,ANS3+8));assert got_t in winners
 results["ans_tree_all_8_nonorigin_zero_dual_ok"]=True;results["ans_tree_max_pass_steps"]=max_atp_st
 lam_drv=rr(2,P-1);p4=SCR+0x4000
 for s2_n in (0,1):
  pb2=PB(tx_sinks={"col":[]});m2=FM(ports=pb2);st2,ld2=m2.store64,m2.load64;m2.write_node_ctx(NCTX,H2P,HH0,CBASE,SCR+0x5000,1024);Y2s=[ec_mul(rr(1,R),G_PT),ec_mul(rr(1,R),G_PT)];lam1p_d=(-lam_drv)%P if s2_n else lam_drv;u2s(m2,SCR+0x140,tm(lam1p_d));d0_set=set()
  for yi,ypt in enumerate(Y2s):
   u2s(m2,SCR+0x100,tm(ypt[0]));u2s(m2,SCR+0x120,tm(ypt[1]));_sr(sim,"yprep_p256",m2,SCR+0x1000+576*yi,SCR+0x100,SCR+0x120,77+yi,SCR+0x140,yi,s2_n);tb,c1a,cba,c1b,cbb=_pop_tbl(m2,TB0,X1_A,X2_A,ypt,m_hash,a_hash,lam_drv,lam1p_d,0,False,0)
   for dp_i in range(12):
    for ho in ((32,) if dp_i==0 else (0,32)): _pop_tbl(m2,TB0,X1_A,X2_A,ypt,m_hash,a_hash,lam_drv,lam1p_d,ho,True,dp_i)
   for xpt in (X1_A,X2_A):
    for sgn in (1,-1): d0_set.add(((f256((m_hash*ec_add(xpt,ypt if sgn==1 else ec_neg(ypt))[0]+a_hash)%P)>>64)>>156)&M36)
  for k in range(6): st2(SCR+0x2000+8*k,tb[k]);st2(p4+8*k,c1a[k]);st2(p4+64+8*k,cba[k]);st2(p4+128+8*k,c1b[k]);st2(p4+192+8*k,cbb[k])
  for off,val in ((p4+112,3),(p4+120,cba[6]),(p4+240,3),(p4+248,cbb[6]),(SCR+0x2030,SCR+0x2400),(p4+288,d_A)): st2(off,val)
  u2s(m2,SCR+0x2200,tm(rr(1,P)));u2s(m2,p4+256,tm(X2_A[0]) if s2_n else (-tm(X2_A[0]))%P)
  for j in range(4): st2(p4+296+8*j,j)
  for q in range(48): st2(p4+384+8*q,ld2(p4+8*q))
  for d0v in d0_set: st2(inv_slot(H1P,d0v),H1S+(d0v<<15))
  for i,v in enumerate((SCR+0x1000,p4+384,SCR+0x3000,SCR+0x2300,H1P,NCTX,1<<63)): st2(SCR+0x4400+8*i,v)
  for i,v in enumerate((SCR+0x1000,SCR+0x2000,SCR+0x3000,SCR+0x2200,SCR+0x2400,SCR+0x4400)): st2(SCR+0x4500+8*i,v)
  _sr(sim,"batch_y_driver_p256",m2,SCR+0x4500,2,2,s2_n);assert sum((ld2(inv_slot(H1P,d0v))-(H1S+(d0v<<15)))//32 for d0v in d0_set)==16
  for p_i in range(12):
   for q in range(8): st2(SCR+0x7000+64*p_i+8*q,ld2(SCR+0x2000+8*q))
  for p_i in range(24):
   for q in range(48): st2(SCR+0x8000+384*p_i+8*q,ld2(p4+8*q))
  for d0v in d0_set: st2(inv_slot(H1P,d0v),H1S+(d0v<<15))
  for off,val in ((SCR+0x4408,SCR+0x8000+23*384),(SCR+0x4410,SCR+0x6000),(SCR+0x4508,SCR+0x7000),(SCR+0x4510,SCR+0x6000),(SCR+0x5FC0,0xA5A5_1111),(SCR+0x6C40,0x5A5A_2222)): st2(off,val)
  _sr(sim,"batch_y_driver_p256",m2,SCR+0x4500,2,24,s2_n);assert ld2(SCR+0x5FC0)==0xA5A5_1111 and ld2(SCR+0x6C40)==0x5A5A_2222 and sum((ld2(inv_slot(H1P,d0v))-(H1S+(d0v<<15)))//32 for d0v in d0_set)==192
 for t2_adv in (P-1,P-5*EPS,(0xFFFFFFF800000008<<192),(0xFFFFFFF800000008<<192)-1):
  u2s(m2,SCR+0x1000+96,t2_adv)
  for c in range(6): u2s(m2,SCR+0x1000+192+64*c+32,(t2_adv+c*EPS)%P)
  r_adv=rr(1,P);u2s(m2,SCR+0x2200,tm(r_adv));_,st_adv=_sr(sim,"fwd_pair_p256",m2,SCR+0x1000,SCR+0x2000,SCR+0x3000,SCR+0x2200,2,1)
  q_exp=(t2_adv+sum(u2l(m2,tb[k]+w*768) for k,w in enumerate(ex6(tm(Y2s[0][0])))))%P;q_gotA=u2l(m2,SCR+0x3000+32);q_gotB=u2l(m2,SCR+0x3000+96);assert q_gotA%P==q_exp and q_gotA<R256 and q_gotB%P==q_exp and q_gotB<R256;assert u2l(m2,SCR+0x2200)%P==mmr(mmr(tm(r_adv),q_exp),q_exp) and st_adv<=360
  u2s(m2,SCR+0x2200,tm(r_adv));_,st_adv24=_sr(sim,"fwd_pair_p256",m2,SCR+0x1000,SCR+0x7000,SCR+0x6000,SCR+0x2200,24,1)
  assert u2l(m2,SCR+0x6000+32)%P==q_exp and u2l(m2,SCR+0x6000+96)%P==q_exp and st_adv24<=3400
 for _ in range(64):
  ts=[rr(1,P) for _ in range(6)];t2p=rr(1,P-6*EPS);t2m=P-t2p;v_s=sum(ts)%P
  if v_s<6*EPS or v_s>=P-5*EPS or t2m>=P-5*EPS: continue
  ts_m=[(-x)%P for x in ts];cp,lo_p=divmod(sum(ts),R256);cm,lo_m=divmod(sum(ts_m),R256);assert ((lo_p+(t2p+cp*EPS)%P)>>256)+((lo_m+(t2m+cm*EPS)%P)>>256)<=1
 mz=FM(ports=PB(tx_sinks={"col":[]}));sz=mz.store64;z0,pmz,y0z=SCR+0x20000,SCR+0x8000,SCR+0x1000
 for yi in (0,1):
  for k in range(6): sz(y0z+576*yi+128+8*k,z0)
 sf=[_sr(sim,"fwd_pair_p256",mz,y0z,SCR+0x2000,SCR+0x3000,SCR+0x2200,24,ny)[1] for ny in (1,2)];assert sf[1]-sf[0]==3144==cnt["fwd_dp_hot_sum"]+cnt["fwd_y_ovh"] and sf[0]-3144==cnt["fwd_pro_epi"]
 for p in range(24):
  for o in (0,64,128,192):
   for k in range(6): sz(pmz+384*p+o+8*k,z0)
  sz(pmz+384*p+120,z0);sz(pmz+384*p+248,z0)
 for fn in ("bwd_pair_p256","bwd_pair_neg_p256"):
  bs=[]
  for ny in (1,2):
   sz(inv_slot(H1P,0),H1S)
   for i,v in enumerate((y0z,pmz+23*384,SCR+0x3000,SCR+0x2300,H1P,NCTX,1<<63)): sz(SCR+0x4400+8*i,v)
   bs.append(_sr(sim,fn,mz,SCR+0x4400,24,ny)[1])
  assert bs[1]-bs[0]==17903==cnt["bwd_24_hot"]+cnt["bwd_y_ovh"] and bs[0]-17903<=cnt["bwd_pro_epi"]
 results["fused_BY2_and_24pair_driver_ok"]=results["t2_efold_slow_and_lam1_pair_ok"]=results["hot_slopes_3144_17903_exact"]=True
 return results
def chk_probe_gate(sim,cert):
 HH0,CBASE,CNTA,NCTX=0x0,_C0,_S0,_S0+0x100;bkt_0=HHB-5;w0_t=w0_for_bkt(bkt_0);rec_t=[w0_t,(0x123<<28)|(0x55<<20)|(0x0ABC<<7)|5,(0x456<<15)|0x4321,(1<<63)|(0x789<<27)|1];lines=[(rec_t if i==0 else [w0_for_bkt(500+2*i),0,0,1<<63])+[w0_for_bkt(500+2*i+1),0,0,1<<63] for i in range(256)]
 def _mk(): pb=PB();pb.row.deliver_rx(1,lines);m=FM(ports=pb);m.store64(CNTA,0);m.write_node_ctx(NCTX,0,HH0,CBASE,CNTA,16);return m
 m=_mk();put_rec(m,HH0+(bkt_0<<6),0x1AAA_0000,0,0,1<<63);rg,st=_sr(sim,"home_block_p256",m,NCTX);assert rg["x0"]==0 and st==2844 and m.load64(HH0+(bkt_0<<6))==w0_t and m.load64(HH0+(bkt_0<<6)+32)==0x1AAA_0000
 m=_mk();put_rec(m,HH0+(bkt_0<<6),w0_t,(0x123<<28)|(0xAA<<20),0,1<<63);rg,st=_sr(sim,"home_block_p256",m,NCTX);assert rg["x0"]==0 and st==2847 and m.load64(CNTA)==0
 for dg0,dw2,exp_hit in [(0,19,1),(0,-19,1),(0,20,0),(0,-20,0),(30,0,1),(-30,0,1),(31,0,0),(-31,0,0),(30,-19,1),(-30,19,1),(31,19,0),(30,20,0)]:
  m=_mk();put_rec(m,HH0+(bkt_0<<6),w0_t,(rec_t[1]&~0xFFFFF)|((rec_t[1]+dg0)&0xFFFFF),(0x999<<15)|((rec_t[2]+dw2)&0x3FFF),1<<63);rg,_=_sr(sim,"home_block_p256",m,NCTX);assert rg["x0"]==0 and m.load64(CNTA)==exp_hit
 for fill_n,exp_drops,exp_st in ((1,0,2852),(48,0,3228),(49,1,3233)):
  m=_mk()
  for k in range(fill_n): b=bkt_0+k;put_rec(m,HH0+(b<<6),0x1AAA_0000+k,0,0,1<<63);put_rec(m,HH0+(b<<6)+32,0x1BBB_0000+k,0,0,1<<63)
  rg,st_p=_sr(sim,"home_block_p256",m,NCTX);assert rg["x0"]==exp_drops and st_p==exp_st and (fill_n!=48 or m.load64(HH0+((bkt_0+48)<<6))==w0_t)
 m=_mk()
 for k in range(6): b=bkt_0+k;put_rec(m,HH0+(b<<6),w0_t if k==5 else (0x1AAA_0000+k),rec_t[1] if k==5 else 0,rec_t[2] if k==5 else 0,1<<63);put_rec(m,HH0+(b<<6)+32,w0_t if k==3 else (0x1BBB_0000+k),(0x123<<28)|(0xAA<<20) if k==3 else 0,0,1<<63)
 rg,st_h5=_sr(sim,"home_block_p256",m,NCTX);assert rg["x0"]==0 and m.load64(CNTA)==1 and m.load64(HH0+((bkt_0+6)<<6))==w0_t and st_h5<=2841+3+3+6*8+33+8
 K_gate=cert["K_gate"];k_lo,k_hi=K_gate&MASK64,(K_gate>>64)&MASK64;mem_g=FM()
 for val_u,exp_open in [(0,1),(K_gate-1,1),(K_gate,0),((1<<128)-1,0)]:
  it=iter([val_u&MASK64,(val_u>>64)&MASK64]);rg,st=sim.run("gate_p256",{"x0":k_lo,"x1":k_hi},mem_g,rndr_fn=lambda: next(it));assert rg["x0"]==exp_open and st==6
 return {"slot1_exact_2844":True,"l1_s1_3insn_exact_2847":True,"dual_guard_s2_boundaries_ok":True,"probe_1_48_49_exact_steps":True,"unrolled_step5_cand_hit_ok":True,"gate_exact_constant_steps":6}
def ldec_eval_ref(X: tuple,Y: tuple,m_h,a_h,lam1):
 lam1_inv=pow(lam1,-1,P);lam1_sq=(lam1*lam1)%P;i_m=tm((lam1_inv*pow((Y[0]-X[0])%P,-1,P))%P);w_sq=i_m*i_m;m_r=(w_sq*pow(-P,-1,R256))&(R256-1);w_f=(w_sq+m_r*P)>>256;w_lo,w_c=w_f&(R256-1),w_f>>256;c1_coef=(lam1*m_h*(3*X[0]*X[0]+A_CURVE)*IR256)%P;c1_const_f=f256((m_h*X[0]+a_h)%P);c1_sum=0
 for k,wv in enumerate(ex6(i_m)):
  step_f=f256((c1_coef<<WIN_SHIFTS[k])%P);c1_sum=(c1_sum+((((c1_const_f if k==0 else 0)+wv*step_f)&(R256-1))>>64))&((1<<192)-1)
 u_coef=(lam1_sq*m_h*X[1]*IR256)%P;f_coef=(lam1_sq*m_h*2*X[1]*X[1]*IR256)%P;u_sum,c2_sum=0,0
 for k,wv in enumerate(ex6(w_lo,w_c)):
  u_sum+=(u_coef*(wv<<WIN_SHIFTS[k]))%P;step_f=f256((f_coef<<WIN_SHIFTS[k])%P);c2_sum=(c2_sum+(((wv*step_f)&(R256-1))>>64))&((1<<192)-1)
 u_lo,u_carry=u_sum&(R256-1),u_sum>>256;assert u_carry<=5;c_tot=(c1_sum+c2_sum)&((1<<192)-1);c0,c1,c2=c_tot&MASK64,(c_tot>>64)&MASK64,(c_tot>>128)&MASK64;cf=f256((u_carry*2*Y[1]*R256)%P)>>64;tp0,tp1,tp2=cf&MASK64,(cf>>64)&MASK64,(cf>>128)&MASK64;f448=(((2*Y[1])%P)*(1<<448))//P;Fw=[(f448>>(64*i))&MASK64 for i in range(7)]
 for k in range(4):
  uk=(u_lo>>(64*k))&MASK64;f_a,f_b,f_c,f_d=Fw[3-k],Fw[4-k],Fw[5-k],Fw[6-k];tp0=(tp0+((uk*f_a)>>64)+((uk*f_b)&MASK64))&MASK64;tp1=(tp1+((uk*f_b)>>64)+((uk*f_c)&MASK64))&MASK64;tp2=(tp2+((uk*f_c)>>64)+((uk*f_d)&MASK64))&MASK64
 lp=(((c2-tp2)&MASK64)<<128)|(((c1-tp1)&MASK64)<<64)|((c0-tp0)&MASK64);lm=(((c2+tp2)&MASK64)<<128)|(((c1+tp1)&MASK64)<<64)|((c0+tp0)&MASK64)
 return lp,lm
def chk_drain_ebad(sim,rng,cnt):
 rr=rng.randrange;HH0,H1S,H2S=0x0,_H1S,_H2S;H1P,H2P=_H1P,_H2P;CBASE,CNTA,NCTX=_C0,_S0,_S0+0x100;d0_t,d1_t,r_src_t=0x12345,0x23456,0x34567;buf1,buf2=H1S+(d0_t<<15),H2S+(d1_t<<15);ptr1_slot,ptr2_slot=inv_slot(H1P,d0_t),inv_slot(H2P,d1_t)
 p_L1,p_w1=0x1EAD_BEEF_1234_5678,(d1_t<<28)|(0xAA<<20)|(0x123<<7)|5;p_w2,p_w3=(0x1234<<15)|0x5555,(1<<63)|0x7777;p_w1_r,p_bkt=p_w1,bkt_of(p_L1);max_dtx_st,max_dr1_st,max_dhb_st=0,0,0
 for k_val in (0,1,5,6,512):
  col_sink=[];pb1=PB(tx_sinks={"col":col_sink});sm1=FM(ports=pb1)
  for s in range(512): put_rec(sm1,buf1+32*s,p_L1,p_w1,p_w2,p_w3)
  valid_L1s=[]
  for s in range(k_val):
   l1_v=((s+1)*0x0123_4567_89AB_CDEF+k_val*0x1000_0001)&MASK64;valid_L1s.append(l1_v);put_rec(sm1,buf1+32*s,l1_v,(d1_t<<28)|((s&0xFF)<<20)|((s&0x1FFF)<<7)|(s&0x7F),(s*17)&0x3FFF,(1<<63)|s)
  sm1.store64(ptr1_slot,buf1+32*k_val);r_tx1,st_tx1=_sr(sim,"drain_tx_var_p256",sm1,_PC,d0_t,ptr1_slot);assert r_tx1["x0"]==k_val and sm1.load64(ptr1_slot)==buf1 and st_tx1<=cnt["dtx_var_wc"];max_dtx_st=max(max_dtx_st,st_tx1);peer1,pkt1=col_sink[0];assert peer1==d0_t and len(pkt1)==1+(k_val+1)//2 and pkt1[0][0]==k_val;assert k_val % 2==0 or pkt1[-1][4:]==(0,0,0,0);row_sink=[]
  pb2=PB(tx_sinks={"row":row_sink});pb2.col.deliver_rx(r_src_t,pkt1);rm=FM(ports=pb2);rm.write_node_ctx(NCTX,H2P,HH0,CBASE,CNTA,16)
  for s in range(512): put_rec(rm,buf2+32*s,p_L1,p_w1_r,p_w2,p_w3)
  rm.store64(ptr2_slot,buf2);r_r1,st_r1=_sr(sim,"drain_relay1_var_p256",rm,NCTX);assert r_r1["x0"]==k_val and st_r1<=cnt["dr1_var_wc"] and rm.load64(ptr2_slot)==buf2+32*k_val;max_dr1_st=max(max_dr1_st,st_r1);r_tx2,st_tx2=_sr(sim,"drain_tx_var_p256",rm,_PR,d1_t,ptr2_slot);assert r_tx2["x0"]==k_val and rm.load64(ptr2_slot)==buf2 and st_tx2<=cnt["dtx_var_wc"];peer2,pkt2=row_sink[0]
  assert peer2==d1_t and len(pkt2)==1+(k_val+1)//2 and (k_val % 2==0 or pkt2[-1][4:]==(0,0,0,0));pb3=PB();pb3.row.deliver_rx(0,pkt2);hm=FM(ports=pb3);hm.write_node_ctx(NCTX,H2P,HH0,CBASE,CNTA,16);put_rec(hm,HH0+(p_bkt<<6),p_L1,p_w1_r,p_w2,p_w3);hm.store64(CNTA,0)
  r_h,st_h=_sr(sim,"drain_home_var_p256",hm,NCTX);assert r_h["x0"]==0 and hm.load64(CNTA)==0 and (hm.load64(HH0+(p_bkt<<6)+56)>>63)==0
  for l1_v in valid_L1s:
   assert hm.load64(HH0+(bkt_of(l1_v)<<6))==l1_v
  assert st_h<=cnt["dhb_var_hot_wc"]+16;max_dhb_st=max(max_dhb_st,st_h)
 c_s3,r_s3=[],[];pb_s3=PB(tx_sinks={"col":c_s3});sm3=FM(ports=pb_s3)
 for s in range(256): put_rec(sm3,buf1+32*s,0x1AAA_0000+s,d1_t<<28,0,(1<<63)|s)
 for s in range(2): put_rec(sm3,buf1+32*s,0x1111_2222_3333_4444+s*0x1000_0000_0000,d1_t<<28,1,(1<<63)|s)
 put_rec(sm3,buf1+64,p_L1,p_w1,p_w2,(1<<63)|0x999);sm3.store64(ptr1_slot,buf1+96);_sr(sim,"drain_tx_var_p256",sm3,_PC,d0_t,ptr1_slot);pb_r3=PB(tx_sinks={"row":r_s3});pb_r3.col.deliver_rx(r_src_t,c_s3[0][1]);rm3=FM(ports=pb_r3);rm3.write_node_ctx(NCTX,H2P,HH0,CBASE,CNTA,16)
 rm3.store64(ptr2_slot,buf2);_sr(sim,"drain_relay1_var_p256",rm3,NCTX);_sr(sim,"drain_tx_var_p256",rm3,_PR,d1_t,ptr2_slot);pb_h3=PB();pb_h3.row.deliver_rx(0,r_s3[0][1]);hm3=FM(ports=pb_h3);hm3.write_node_ctx(NCTX,H2P,HH0,CBASE,CNTA,16)
 put_rec(hm3,HH0+(p_bkt<<6),p_L1,p_w1_r,p_w2,p_w3);hm3.store64(CNTA,0);b0_s3=bkt_of(0x1111_2222_3333_4444);put_rec(hm3,HH0+(b0_s3<<6),0x1777_0001,0,0,1<<63);put_rec(hm3,HH0+(b0_s3<<6)+32,0x1777_0002,0,0,1<<63);_sr(sim,"drain_home_var_p256",hm3,NCTX)
 assert hm3.load64(CNTA)==1 and hm3.load64(HH0+(((b0_s3+1)%HHB)<<6))==0x1111_2222_3333_4444;b_cross,eb_chk=0,0
 for word_idx,target_res in [(0,0),(0,1),(0,(1<<20)-1),(1,0),(1,(1<<14)-1),(2,0),(2,(1<<14)-1)]:
  for _ in range(8):
   X,Y=ec_mul(rr(1,R),G_PT),ec_mul(rr(1,R),G_PT)
   if X is None or Y is None or X[0]==Y[0]: continue
   Zp,Zm=ec_add(X,Y),ec_add(X,ec_neg(Y))
   if Zp is None or Zm is None: continue
   m_h,lam_e=rr(1,P),rr(1,P)
   if word_idx==0: L_goal=(rr(1,(1<<172)-1)<<20)|target_res
   elif word_idx==1: L_goal=(rr(1,(1<<114)-1)<<78)|(target_res<<64)|rr(1<<64)
   else: L_goal=(rr(1,(1<<50)-1)<<142)|(target_res<<128)|rr(1<<128)
   v_goal=(L_goal*P+(1<<192)-1)//(1<<192)
   if (v_goal*(1<<192))//P!=L_goal: continue
   a_h=(v_goal-m_h*Zp[0])%P;Lp,Lm=ldec_eval_ref(X,Y,m_h,a_h,lam_e)
   for Zpt,L_hat in [(Zp,Lp),(Zm,Lm)]:
    L_ex=(((m_h*Zpt[0]+a_h)%P)*(1<<192))//P;h0,h1,h2=[(L_hat>>(64*k))&MASK64 for k in range(3)];e0,e1,e2=[(L_ex>>(64*k))&MASK64 for k in range(3)];d0,d1,d2=[((h-e)&MASK64)-(1<<64) if ((h-e)&MASK64)>=(1<<63) else ((h-e)&MASK64) for h,e in ((h0,e0),(h1,e1),(h2,e2))];assert -21<=d0<=9 and -10<=d1<=9 and -10<=d2<=9
    if (h0>>20)!=(e0>>20) or (h1>>14)!=(e1>>14) or (h2>>14)!=(e2>>14): b_cross+=1
    assert ((e0-((h0>>20)<<20)+9)&MASK64)<(1<<20)+30;assert ((e0-((h0>>28)<<28)+9)&MASK64)<(1<<28)+30;assert ((e1-((h1>>14)<<14)+9)&MASK64)<(1<<14)+19;assert ((e2-((h2>>14)<<14)+9)&MASK64)<(1<<14)+19;assert ((e2-((h2>>28)<<28)+9)&MASK64)<(1<<28)+19;g0_v=h0&0xFFFFF
    if g0_v>=30: assert ((e0-(((h0>>20)<<20)|(g0_v-30))+9)&MASK64)<61+30
    eb_chk+=1
 assert b_cross>=1
 return {"poisoned_stale_tail_k_0_1_5_6_512_clean":True,"odd_k3_true_collision_detected":True,"max_dtx_steps":max_dtx_st,"max_dr1_steps":max_dr1_st,"max_dhb_steps":max_dhb_st,"ebad_points_checked":eb_chk,"ebad_genuine_3word_boundary_crossings":b_cross,}
def chk_sidon_lp(rng):
 rr=rng.randrange;pairs=[[rr(1,R),rr(1,R)] for _ in range(29)];pairs[8][0]=0;pairs[9][1]=(2*pairs[9][0])%R;pairs[11][0]=(-pairs[10][0])%R;pairs[13][0]=((pairs[12][0]+pairs[12][1])*pow(2,-1,R))%R;pairs[16][0]=((pairs[14][0]+pairs[15][0])*pow(2,-1,R))%R;pairs[18][1]=(pairs[17][0]+pairs[17][1]-pairs[18][0])%R
 pairs[21][0]=(pairs[19][0]+pairs[19][1]+pairs[20][0])%R;pairs[25][0]=(pairs[22][0]+pairs[23][0]-pairs[24][0])%R;pairs[26][1]=(-3*pairs[26][0])%R;pairs[28][0]=(3*pairs[27][0])%R;scalars=[v for pr in pairs for v in pr];M=len(scalars);canon=lambda val: min(val%R,(R-(val%R))%R);bad=[False]*len(pairs);p1=sorted((canon(scalars[u]),u) for u in range(M))
 for idx,(k,u) in enumerate(p1):
  if k==0: bad[u//2]=True
  if idx>0 and p1[idx-1][0]==k: bad[u//2]=bad[p1[idx-1][1]//2]=True
 active_u=[u for u in range(M) if not bad[u//2]];recs=[]
 for i_idx,u in enumerate(active_u):
  recs.append((canon(scalars[u]),u,u));recs.append((canon(2*scalars[u]),u,u))
  for v in active_u[i_idx+1:]:
   recs.append((canon(scalars[u]+scalars[v]),u,v));recs.append((canon(scalars[u]-scalars[v]),u,v))
 recs.sort(key=lambda t: t[0])
 for idx,(k,u,v) in enumerate(recs):
  if k==0: bad[u//2]=bad[v//2]=True
  if idx>0 and recs[idx-1][0]==k:
   _,pu,pv=recs[idx-1];bad[u//2]=bad[v//2]=bad[pu//2]=bad[pv//2]=True
 assert [pid for pid in range(len(pairs)) if not bad[pid]]==list(range(8))
 import math as _m
 _ks=[(0,0,0,0)]+[tuple(c if t==i else 0 for t in range(4)) for i in range(4) for c in (1,2)]+[tuple(1 if t==i else (s if t==j else 0) for t in range(4)) for i in range(4) for j in range(i+1,4) for s in (1,-1)];_eq={1: set(),2: set(),3: set(),4: set()}
 for _a in range(len(_ks)):
  for _b in range(_a+1,len(_ks)):
   for _sg in (1,-1):
    _v=tuple(_ks[_a][t]+_sg*_ks[_b][t] for t in range(4));_nz=[abs(x) for x in _v if x]
    if not _nz: continue
    _g=_m.gcd(*_nz);_v=tuple(x//_g for x in _v)
    if next(x for x in _v if x)<0: _v=tuple(-y for y in _v)
    _sp=tuple(t for t in range(4) if _v[t])
    if _sp==tuple(range(len(_sp))): _eq[len(_sp)].add(_v[:len(_sp)])
 assert tuple(len(_eq[m]) for m in (1,2,3,4))==(1,10,16,8);H,cap_t=32,4;items=[rr(0,H) for _ in range(45)];M_lp=H+len(items)+2
 def lp_unc_rec(seq):
  cnt_b=[0]*M_lp
  for b0 in seq: cnt_b[b0]+=1
  occ,fl=[],0
  for c_b in cnt_b:
   t=c_b+fl;occ.append(2 if t>=2 else t);fl=t-2 if t>2 else 0
  return occ
 def lp_unc_sim(seq):
  occ=[0]*M_lp
  for b0 in seq:
   b=b0
   while occ[b]>=2: b+=1
   occ[b]+=1
  return occ
 def probe_cost(occ,b0):
  s0=1 if occ[b0]>=1 else 0;fl1=1 if occ[b0]==2 else 0;k=0
  while k<cap_t and occ[b0+k]==2: k+=1
  return (s0,fl1,k,3*s0+3*fl1+8*k)
 ref_occ=lp_unc_rec(items);assert lp_unc_sim(items)==ref_occ
 for _ in range(25):
  perm=list(items);rng.shuffle(perm);assert lp_unc_sim(perm)==ref_occ;occ_c=[0]*M_lp
  for idx,b0 in enumerate(perm):
   u_minus=lp_unc_rec(perm[:idx]+perm[idx+1:]);assert all(occ_c[j]<=u_minus[j] for j in range(M_lp));a0,a1,ak,ac=probe_cost(occ_c,b0);u0,u1,uk,uc=probe_cost(u_minus,b0);assert a0<=u0 and a1<=u1 and ak<=uk and ac<=uc
   if ak<cap_t: occ_c[b0+ak]+=1
  for _j in range(10):
   base_s=items[:40];o0=lp_unc_rec(base_s);o1=lp_unc_rec(base_s+[rr(0,H)]);assert sum(abs(a-b) for a,b in zip(o0,o1))==1
 mod_items=list(items);mod_items[0]=(mod_items[0]+7) % H;assert sum(abs(a-b) for a,b in zip(ref_occ,lp_unc_rec(mod_items)))<=2
 return {"sidon_all_8_topologies_caught":True,"sidon_eq_counts_1_10_16_8_exact":True,"lp_2slot_rec_order_inv_and_3_3_8_dom_ok":True,"lp_1key_1bucket_hamming_exact":True}
def chk_misc(sim,cert,rng,small_trials):
 rr=rng.randrange;e0,e1,e2=[0,0],[0,0],[0,0]
 for _ in range(64):
  X,Y=ec_mul(rr(1,R),G_PT),ec_mul(rr(1,R),G_PT);m_h,a_h,lam_v=rr(1,P),rr(0,P),rr(1,P);assert X and Y and X[0]!=Y[0];Lp,Lm=ldec_eval_ref(X,Y,m_h,a_h,lam_v)
  for ip,La,pr in [(True,Lp,ec_add(X,Y)),(False,Lm,ec_add(X,ec_neg(Y)))]:
   assert pr is not None;Le=f256((m_h*pr[0]+a_h)%P)>>64;ds=[(((La>>(64*k))-(Le>>(64*k)))&MASK64) for k in range(3)];ds=[d-(1<<64) if d>=(1<<63) else d for d in ds];d0,d1,d2=ds;assert ((-12<=d0<=9) if ip else (-21<=d0<=0)) and ((-1<=d1<=9) if ip else (-10<=d1<=0)) and ((-1<=d2<=9) if ip else (-10<=d2<=0))
   for b,v in ((e0,d0),(e1,d1),(e2,d2)): b[0],b[1]=min(b[0],v),max(b[1],v)
 inv_neg_p=pow(-P,-1,R256);thm1_pairs=[(rr(1,P),1),(rr(1,P),P-1)]+[(rr(1,P),rr(1,P)) for _ in range(126)]
 for a,b in thm1_pairs:
  m1=((a*b)*inv_neg_p)&(R256-1);m2=(((P-a)*b)*inv_neg_p)&(R256-1);s1=(a*b+m1*P)>>256;s2=((P-a)*b+m2*P)>>256
  if m1<=R256-b: assert s1<R256 and s2<R256
  else: assert m2>R256-b and (s1+s2)==2*P and (1 if s1>=R256 else 0)+(1 if s2>=R256 else 0)<=1
 p_t,R_t=509,512;pinv_t=pow(-p_t,-1,R_t);N_b=[0]*p_t;tot_c_t=0
 for b_t in range(1,p_t):
  cb=0
  for a_t in range(1,p_t):
   m_t=(a_t*b_t*pinv_t)&(R_t-1);s_t=(a_t*b_t+m_t*p_t)>>9
   if s_t>=R_t: assert m_t>R_t-b_t;cb+=1
  v2_b=b_t&-b_t;assert cb<=(b_t-v2_b)//2;N_b[b_t]=cb;tot_c_t+=cb
 for b_t in range(1,p_t): assert N_b[b_t]+N_b[p_t-b_t]<=(p_t-2)//2
 assert 0.23<tot_c_t/((p_t-1)*(p_t-1))<0.25;c_prod,c_j,j_idx=137,293,5;seen_ab=set()
 for r1_t in range(1,p_t):
  for l1_t in range(1,p_t):
   a_v=(r1_t*pow(l1_t,j_idx,p_t)*c_prod) % p_t;b_v=pow((a_v*l1_t*c_j) % p_t,-1,p_t);seen_ab.add((a_v,b_v))
 assert len(seen_ab)==(p_t-1)*(p_t-1);P1,P2=ec_mul(rr(1,R),G_PT),ec_mul(rr(1,R),G_PT)
 for a_pt,b_pt in [(None,None),(None,P1),(P1,None),(P1,ec_neg(P1)),(P1,P1),(P1,P2)]:
  assert from_proj(rcb_add_proj(to_proj(a_pt),to_proj(b_pt)))==ec_add(a_pt,b_pt)
 assert from_proj(rcb_dbl_proj(to_proj(None))) is None;assert from_proj(rcb_dbl_proj(to_proj(P1)))==ec_add(P1,P1);ps,as_,bs_=2003,2000,1
 def s_add(u,v):
  if u is None: return v
  if v is None: return u
  if u[0]==v[0]:
   if (u[1]+v[1])%ps==0: return None
   lm=((3*u[0]*u[0]+as_)*pow((2*u[1])%ps,-1,ps))%ps
  else:
   lm=((v[1]-u[1])*pow((v[0]-u[0])%ps,-1,ps))%ps
  x3=(lm*lm-u[0]-v[0])%ps
  return (x3,(lm*(u[0]-x3)-u[1])%ps)
 def s_mul(k,pt):
  acc,cur=None,pt
  while k>0:
   if k&1: acc=s_add(acc,cur)
   cur=s_add(cur,cur);k>>=1
  return acc
 pts_s=[]
 for x in range(ps):
  rhs=(x*x*x+as_*x+bs_)%ps
  if rhs==0: pts_s.append((x,0))
  elif pow(rhs,(ps-1)//2,ps)==1:
   y=pow(rhs,(ps+1)//4,ps);pts_s.extend([(x,y),(x,ps-y)])
 ord_s=len(pts_s)+1;assert ord_s==2039;Gs=pts_s[0];assert s_mul(ord_s,Gs) is None;solved_small=0
 for _ in range(small_trials):
  xs=rr(1,ord_s);Qs=s_mul(xs,Gs);mh,ah=rr(1,ps),rr(0,ps);XA=[(a,s_mul(a,Gs)) for a in (rr(1,ord_s) for _ in range(4))];XB=[(b,s_mul(b,Gs)) for b in (rr(1,ord_s) for _ in range(4))];tbl={};found=False
  for _step in range(ord_s):
   for pool_id,Xlist in ((0,XA),(1,XB)):
    yp,yq=rr(1,ord_s),rr(1,ord_s);Y=s_add(s_mul(yp,Gs),s_mul(yq,Qs))
    for a_sc,Xpt in Xlist:
     for sgn in (1,-1):
      Z=s_add(Xpt,Y if sgn==1 else (None if Y is None else (Y[0],(-Y[1])%ps)))
      if Z is None: continue
      key=(mh*Z[0]+ah)%ps;pc,qc=(a_sc+sgn*yp)%ord_s,(sgn*yq)%ord_s
      if key in tbl:
       op_id,op_c,oq_c=tbl[key]
       if op_id!=pool_id:
        for es in (1,-1):
         den=(qc-es*oq_c)%ord_s
         if den!=0:
          xc=((es*op_c-pc)*pow(den,-1,ord_s))%ord_s
          if s_mul(xc,Gs)==Qs: assert xc==xs;found=True;break
      else: tbl[key]=(pool_id,pc,qc)
      if found: break
     if found: break
    if found: break
   if found: break
  assert found;solved_small+=1
 neg_controls={}
 for code,reg_k,reg_v,kw,name in [("bad:\n ld64b x8, [x15]\n ret\n","x15",_S0,"overlap","ld64b_overlap_rejected"),("bad:\n st64b x8, [x15]\n ret\n","x15",_S0,"overlap","st64b_overlap_rejected"),("bad:\n ld64b x12, [x0]\n ret\n","x0",_S0,"x18","ld64b_x18_rejected"),("bad:\n ld64b x8, [x0]\n ret\n","x0",0xFFF9_0000_0000_0008,"aligned","ld64b_unaligned_rejected"),]:
  try:
   a64_sim.AArch64Sim(code).run("bad",{reg_k: reg_v},FM());raise AssertionError("missed")
  except AssertionError as e:
   assert kw in str(e).lower();neg_controls[name]=True
 assert Fraction(cert["K_gate"]-1,1<<128)*cert["lo_run"]<ledger.SUCCESS_TARGET;neg_controls["k_gate_minus_1_fails_039"]=True;assert cert["claim_frac"]-Fraction(1,10**15)<cert["log2_hi"];neg_controls["claim_minus_1e15_below_log2_hi"]=True;x_true=rr(1,R);assert ec_mul((x_true+1)%R,G_PT)!=ec_mul(x_true,G_PT);neg_controls["wrong_scalar_rejected"]=True
 try:
  bad_mesh=a64_sim.MeshClusterSim(sim,rows=1,cols=2)
  for c in range(2):
   for _ in range(2): bad_mesh.queue_call((0,c),"block_tx_512_p256",{"x0":_PR,"x1":1-c,"x2":_S0})
  bad_mesh.run_until_all_halted(quantum=10);raise AssertionError("missed overflow")
 except (AssertionError,RuntimeError) as e:
  assert "overflow" in str(e).lower() or "deadlock" in str(e).lower();neg_controls["unscheduled_1pkt_fifo_overflow_rejected"]=True
 try:
  pb_oo=PB();m_oo=FM(ports=pb_oo);m_oo.store64(_PC,(1<<48)|1);m_oo.store64(_PC+0x50,0x1234)
  raise AssertionError("missed ooo")
 except AssertionError as e:
  assert "out-of-order" in str(e).lower();neg_controls["out_of_order_scalar_fifo_rejected"]=True
 return {"ldec_observed_err_0_1_2_ranges":[e0,e1,e2],"theorem1c_elementary_p509_and_i12_bijection_ok":True,"thm1c_p509_exact_carry_rate":round(tot_c_t/((p_t-1)*(p_t-1)),5),"rcb_all_8_cases_ok":True,"small_curve_f2003_solved":solved_small,"negative_controls":neg_controls,}
def main():
 raw="" if sys.stdin.isatty() else sys.stdin.read().strip();cfg=json.loads(raw) if raw else {};seed=int(cfg.get("seed",20261207));small_trials=int(cfg.get("small_trials",4));assert 0<=seed<=2147483647 and 1<=small_trials<=50;rng=random.Random(seed);audit_res=chk_audit();cnt=audit_res["cert"]["counts"];sim=load_sim()
 arith_res=chk_arith(sim,rng,cnt);tbl_res=chk_tbl_yp(sim,rng,cnt);mesh_res=chk_mesh(sim,rng,cnt);sidon_lp_res=chk_sidon_lp(rng);drain_ebad_res=chk_drain_ebad(sim,rng,cnt);e2e_res=chk_e2e(sim,rng,cnt)
 probe_res=chk_probe_gate(sim,audit_res["cert"]);misc_res=chk_misc(sim,audit_res["cert"],rng,small_trials)
 out={"submission":"flat64-cohort-v42","seed":seed,"small_trials":small_trials,"all_checks_pass":True,"audit":{k: v for k,v in audit_res.items() if k!="cert"},"core_arithmetic":arith_res,"builders_and_concurrent_ypipe":tbl_res,"concurrent_mesh_and_proofs":mesh_res,"sidon_and_lp_invariants":sidon_lp_res,"partial_drain_and_ebad":drain_ebad_res,"e2e_zero_synthesis_dlog":e2e_res,
  "home_probing_and_gate":probe_res,"ldec_rcb_thm1_small_neg":misc_res,}
 print(json.dumps(out,indent=2))
if __name__=="__main__":
 main()
