"""Live ScalarArm64Emu & exact algebraic auditor for BLS12-381 bls-v115-eval22-comb (Author: odinfree)."""
from __future__ import annotations
from fractions import Fraction
import math
import os
import random
import sys
from typing import Dict,List,Tuple
_HERE=os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:sys.path.insert(0,_HERE)
from arm64_emu import ScalarArm64Emu,_U64,parse_and_audit_scalar_asm
from curves_bls12 import Fp2,Fp12
from ledger import PRIMARY_PROF,V80_PROF
from ledger_prob import(
BLS_P,HEADLINE_CRT_STEP,HEADLINE_D,LSH_B_KEY,LSH_GUARD_BITS_192,
LSH_GUARD_DEN,LSH_W_SHIFT_192,P_LSH_SURV,V76_CRT10_18X_C_LIST,
)
from v108_audit_leaf import(
L24_HSC_CAL_88CURVES,WSD6_CONSTS3,WSD6_SLOT_TO_C,_frob12,_solve_vpm_basis,
_verify_3scale_bls12_toy_blind_crt10,_verify_fp12_eval11_exact_integer_proof,
_verify_kummer_wsd6_algebra_cert,_verify_l24_frstar_uniformity_and_hsc_calibration,
_verify_wsd6_dc_shift_toy,eval11_1op_weight,eval11_witness_vecs,
verify_hypercube_transpose_proof,
)
from v108_audit_ntt import center_mod,exact_round_div,verify_v108_ntt_suite
MASK64=(1 << 64)-1
MASK48=(1 << 48)-1
MASK192=(1 << 192)-1
MASK256=(1 << 256)-1
VA_BASE=1 << 58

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
  self._flat_ram_read_ok=True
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
  if 0<=addr<=len(self.mem)-8:
   return _U64.unpack_from(self.mem,addr)[0]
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
def _load_all_syms()->Tuple[Dict[str,Tuple],Dict[str,int],Dict[str,int],Dict[str,int]]:
 syms:Dict[str,Tuple]={};sym_spans:Dict[str,int]={};v80_static_ls64:Dict[str,int]={}
 storage={"total_insns":0,"fast_insns":0,"slow_raw_insns":0,"ls64_insns":0}
 asm_dir=os.path.join(_HERE,"asm") if os.path.isdir(os.path.join(_HERE,"asm")) else _HERE
 for fn in sorted(os.listdir(asm_dir)):
  if not fn.endswith(".s"):continue
  ins,lbl=parse_and_audit_scalar_asm(os.path.join(asm_dir,fn))
  storage["total_insns"]+=len(ins);storage["slow_raw_insns"]+=len(ins.slow)
  storage["fast_insns"]+=sum(f is not None for f in ins.fast);storage["ls64_insns"]+=ins.ls64_count
  if "v80" in fn:v80_static_ls64[fn]=ins.ls64_count
  g_starts=sorted((idx,name) for name,idx in lbl.items() if name.startswith("_"))
  for gi,(st_idx,name) in enumerate(g_starts):
   en_idx=g_starts[gi+1][0] if gi+1<len(g_starts) else len(ins)
   syms[name]=(ins,lbl);sym_spans[name]=en_idx-st_idx
 return syms,sym_spans,v80_static_ls64,storage

def verify_v110_kernels(quick:bool=True)->Dict:
 syms,sym_spans,v80_static_ls64,insn_storage=_load_all_syms()
 assert insn_storage=={"total_insns":7627146,"fast_insns":7408972,"slow_raw_insns":218174,"ls64_insns":669171},insn_storage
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
 n_el=256;col_base=(0x5A3C7 << 64)|((1 << 64)-17);tile_m=47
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
  if((a_c >> LSH_GUARD_BITS_192)&(LSH_GUARD_DEN-1))==(LSH_GUARD_DEN-1) and ((a_c >> 30)&1)==(len(v_e2s)&1) and (((a_c >> LSH_W_SHIFT_192)+1)>> 155)==1:v_e2s.append(cand_v)
 vecs=[]
 for i in range(n_el):
  v=([18*q for q in qs] if i==0 else([int(34.5*q) for q in qs] if i==1 else([int(1.2*q) for q in qs] if i==2 else(v_e2s[i-8] if 8<=i<16 else[rng.randint(int(1.2*q),int(34.5*q)) for q in qs]))))
  vecs.append(v);blk,ln=i >> 3,i&7
  for s in range(10):emu.write_u64(in_ao+640*blk+64*s+8*ln,v[s]);emu.write_u64(in_v80+80*i+8*s,v[s])
 mask_b=(1 << LSH_B_KEY)-1;g_mask=LSH_GUARD_DEN-1;exp_recs=[];nh_all=0;nh_64=0
 for i in range(n_el):
  a192=_a192(vecs[i]);b=a192 >> LSH_W_SHIFT_192;ci=(col_base+i)&((1 << 84)-1)
  exp_recs.append((b,ci))
  if((a192 >> LSH_GUARD_BITS_192)&g_mask)==g_mask:
   exp_recs.append(((b+1)&mask_b,ci));nh_all+=1
   if i<128:nh_64+=1
 _wp1_cache:Dict[Tuple[int,int],bytes]={}
 def _init_wptrs_p1(wp_b:int,ar_b:int)->None:
  k=(wp_b,ar_b)
  sn=_wp1_cache.get(k)
  if sn is None:
   for bb in range(32768):emu.write_u64(wp_b+16*bb,ar_b+bb*128);emu.write_u64(wp_b+16*bb+8,emu._tab_val(201,bb,0x7FFF8000))
   _wp1_cache[k]=bytes(emu.mem[wp_b:wp_b+32768*16])
  else:emu.mem[wp_b:wp_b+len(sn)]=sn
 _wp_cache:Dict[Tuple[int,int,int],bytes]={}
 def _init_wptrs(wp_b:int,ar_b:int,nb:int=65536)->None:
  k=(wp_b,ar_b,nb)
  sn=_wp_cache.get(k)
  if sn is None:
   for bb in range(nb):emu.write_u64(wp_b+8*bb,ar_b+bb*128)
   _wp_cache[k]=bytes(emu.mem[wp_b:wp_b+nb*8])
  else:emu.mem[wp_b:wp_b+len(sn)]=sn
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
 ir_f2=run("_crt10_tab3_b156_d32_h2_v109_ls64_asm",[wptrs_h0,in_ao,cst_a,n_el//8,0,col_base&MASK64,meta_hi,tptr_a])
 _init_wptrs_p1(wptrs_h0,arena_h0)
 _ir_f1=run("_crt10_tab3_b156_d32_h2_v109_ls64_asm",[wptrs_h0,in_ao,cst_a,16,0,col_base&MASK64,meta_hi,tptr_a])
 crt_tab3_4e=Fraction(ir_f2-_ir_f1-2*(nh_all-nh_64),(n_el-128)//4)
 _init_wptrs_p1(wptrs_h0,arena_h0)
 _ir_f1_nw=run("_crt10_tab3_b156_d32_h2_v109_ls64_asm",[wptrs_h0,in_ao,cst_a,16,0,0,meta_hi,tptr_a])
 assert crt_tab3_4e<=prof.ir_crt10_tab3_4e and _ir_f1_nw<=32*prof.ir_crt10_tab3_4e+2*nh_64+60
 _init_wptrs_p1(wptrs_h0,arena_h0)
 ir_fv2=run("_crt10_tab3_b156_d32_h2_v93_v80_asm",[wptrs_h0,in_v80,cst_a,n_el//4,0,col_base&MASK64,meta_hi,tptr_a]);assert emu.last_ls64_ops==0
 _init_wptrs_p1(wptrs_h0,arena_h0)
 _ir_fv1=run("_crt10_tab3_b156_d32_h2_v93_v80_asm",[wptrs_h0,in_v80,cst_a,2,0,col_base&MASK64,meta_hi,tptr_a])
 crt_tab3_v80_4e=(ir_fv2-_ir_fv1)/((n_el-8)/4.0);assert crt_tab3_v80_4e<=v80p.ir_crt10_tab3_4e
 _init_wptrs_p1(wptrs_h0,arena_h0)
 _ir_p1=run("_crt10_tab3_b156_d32_h2_v109_ls64_asm",[wptrs_h0,in_ao,cst_a,16,1,col_base&MASK64,meta_hi,tptr_a])
 _init_wptrs_p1(wptrs_h0,arena_h0)
 ir_p2=run("_crt10_tab3_b156_d32_h2_v109_ls64_asm",[wptrs_h0,in_ao,cst_a,n_el//8,1,col_base&MASK64,meta_hi,tptr_a])
 assert(ir_p2-_ir_p1)<=((n_el-128)//4)*prof.ir_crt10_tab3_4e+(nh_all-nh_64)*prof.ir_tab3_emit2_extra
 n_rec_em=emu.regs[0];in_recs=_drain_wptrs(wptrs_h0,arena_h0,0,0x7FFF,32768,stride_w=16)
 assert len(in_recs)==n_rec_em==len(exp_recs)
 _init_wptrs_p1(wptrs_h0,arena_h0)
 ir_pv2=run("_crt10_tab3_b156_d32_h2_v93_v80_asm",[wptrs_h0,in_v80,cst_a,n_el//4,1,col_base&MASK64,meta_hi,tptr_a])
 assert emu.last_ls64_ops==0 and emu.regs[0]==n_rec_em and(ir_pv2-_ir_fv1)<=((n_el-8)//4)*v80p.ir_crt10_tab3_4e+nh_all*v80p.ir_tab3_emit2_extra
 assert sorted(_drain_wptrs(wptrs_h0,arena_h0,0,0x7FFF,32768,stride_w=16))==sorted(in_recs)
 # Verify L_t1 tail AND hoisted L_u16 crossing odd 2^28 boundary bit-exact (MAJOR-1)
 for _nblk_w28,_off_w28 in ((2,5),(16,64)):
  _cb_w28=(0x1234 << 64)|((1 << 28)-_off_w28);_mh_w28=((_cb_w28 >> 64)&0xFFFFF)|((tile_m&0x3F)<< 20)
  _init_wptrs_p1(wptrs_h0,arena_h0)
  run("_crt10_tab3_b156_d32_h2_v109_ls64_asm",[wptrs_h0,in_ao,cst_a,_nblk_w28,1,_cb_w28&MASK64,_mh_w28,tptr_a])
  _got_w28=_drain_wptrs(wptrs_h0,arena_h0,0,0x7FFF,32768,stride_w=16);_exp_w28=[]
  for i in range(_nblk_w28*8):
   a192=_a192(vecs[i]);b=a192 >> LSH_W_SHIFT_192;ci=(_cb_w28+i)&((1 << 84)-1)
   for bk in ([b,(b+1)&mask_b] if ((a192 >> LSH_GUARD_BITS_192)&g_mask)==g_mask else [b]):
    ew0,ew1,ew2_lo=_py_tab3_p31(bk)
    _exp_w28.append((ew0,ew1,ew2_lo|((ci << 36)&MASK64),((ci >> 28)&((1 << 56)-1))|((tile_m&0x3F)<< 56)))
  assert sorted(_got_w28)==sorted(_exp_w28)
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
 _init_wptrs_p1(wptrs_h0,arena_h0);ir_h0=run("_crt10_tab3_b156_d32_h2_v109_ls64_asm",[wptrs_h0,in_hit,cst_a,1,0,0,meta_hi,tptr_a]);assert emu.regs[0]==8
 _init_wptrs_p1(wptrs_h0,arena_h0);ir_h1=run("_crt10_tab3_b156_d32_h2_v109_ls64_asm",[wptrs_h0,in_hit,cst_a,1,1,0,meta_hi,tptr_a]);assert emu.regs[0]==16
 emit2_extra_meas=(ir_h1-ir_h0)/8.0
 assert emit2_extra_meas+2<=prof.ir_tab3_emit2_extra and emit2_extra_meas+2<=v80p.ir_tab3_emit2_extra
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
 run("_part_31b_h2_1pass_h1_v108_asm",[out_crt,n_rec_em,wptrs_h1],sp_mod=16)
 assert sorted(_drain_wptrs(wptrs_h1,arena_h1,15,0xFFFF,65536))==sorted(exp_w4)
 h1_bench=0x18000
 for i in range(512):
  rc=exp_w4[i%len(exp_w4)]
  for k in range(4):emu.write_u64(h1_bench+32*i+8*k,rc[k])
 _init_wptrs(wptrs_h1,arena_h1);_ir_h1_128=run("_part_31b_h2_1pass_h1_v108_asm",[h1_bench,256,wptrs_h1]);_ls_h1_128=emu.last_ls64_ops
 _init_wptrs(wptrs_h1,arena_h1);ir_h1_256=run("_part_31b_h2_1pass_h1_v108_asm",[h1_bench,512,wptrs_h1]);ls_h1_256=emu.last_ls64_ops
 ir_h1_8e=Fraction(ir_h1_256-_ir_h1_128,32)
 assert ir_h1_8e<=prof.ir_part31_1pass_8e and(_ir_h1_128-32*ir_h1_8e)<=24 and ir_h1_8e+Fraction(3*(ls_h1_256-_ls_h1_128),32)<=v80p.ir_part31_1pass_8e
 ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg=0x20000,0x24000,0x28000,0x29000,0x29800,0x29900
 for _zi in(0,1,7,1023,2040,2047):emu.write_u64(ch_heads+8*_zi,0xCAFEBABE00000001+_zi)
 emu.write_u64(ch_heads+256*64,0xDEADBEEFCAFE1234)
 _ir_z128=run("_v108_ch_zero64_ls64_asm",[ch_heads,256]);_ls_z128=emu.last_ls64_ops
 assert emu.mem[ch_heads:ch_heads+256*64]==bytes(256*64) and emu.read_u64(ch_heads+256*64)==0xDEADBEEFCAFE1234
 ir_z256=run("_v108_ch_zero64_ls64_asm",[ch_heads,512]);ls_z256=emu.last_ls64_ops
 _z8=Fraction(ir_z256-_ir_z128,32)
 assert _z8<=prof.ir_ch_zero64_8b and(_ir_z128-32*_z8)<=18 and Fraction(ir_z256-_ir_z128+3*(ls_z256-_ls_z128),32)<=v80p.ir_ch_zero64_8b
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
 _ir_ch64=run("_chain_hash_probe_insert_v108_tracka_asm",[ch_in,128,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg],sp_mod=16);_ls_ch64=emu.last_ls64_ops
 for b in range(n_bkt_test):emu.write_u64(ch_heads+8*b,0)
 emu.write_u64(ch_cnt,1);emu.write_u64(ch_ccnt,0)
 ir_ch256=run("_chain_hash_probe_insert_v108_tracka_asm",[ch_in,256,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg],sp_mod=32);ls_ch256=emu.last_ls64_ops
 assert emu.read_u64(ch_cnt)==257 and emu.read_u64(ch_ccnt)==0
 for k,(_,_,_,_,exp_qt) in enumerate(ch_recs):assert emu.read_u64(ch_pool+16*k+8)==exp_qt
 ch_4e_meas=Fraction(ir_ch256-_ir_ch64,32)
 assert ch_4e_meas<=prof.ir_ch_base_4e and(_ir_ch64-32*ch_4e_meas)<=36 and Fraction(ir_ch256-_ir_ch64+3*(ls_ch256-_ls_ch64),32)<=v80p.ir_ch_base_4e
 emu.write_u64(ch_cfg,64)
 for b in range(4):emu.write_u64(ch_heads+8*b,0)
 emu.write_u64(ch_cnt,1);emu.write_u64(ch_ccnt,0)
 ir_w0=run("_chain_hash_probe_insert_v108_tracka_asm",[ch_in,1,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 ir_w1=run("_chain_hash_probe_insert_v108_tracka_asm",[ch_in+32,1,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 ir_w2=run("_chain_hash_probe_insert_v108_tracka_asm",[ch_in+64,1,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 ir_w3=run("_chain_hash_probe_insert_v108_tracka_asm",[ch_in+96,1,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 walk_l1,walk_l2,walk_l3=ir_w1-ir_w0,ir_w2-ir_w1,ir_w3-ir_w2
 assert 1<=walk_l1<=prof.ir_ch_walk and 1<=walk_l2<=prof.ir_ch_walk and 1<=walk_l3<=prof.ir_ch_walk and walk_l1<=v80p.ir_ch_walk and walk_l2<=v80p.ir_ch_walk and emu.read_u64(ch_ccnt)==0
 run("_chain_hash_probe_insert_v108_tracka_asm",[ch_in,3,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 assert emu.read_u64(ch_ccnt)==3 and[(emu.read_u64(ch_cand+16*i),emu.read_u64(ch_cand+16*i+8)) for i in range(3)]==[(1,5),(2,6),(3,7)]
 emu.write_u64(ch_cfg,ch_sh_r)
 for b in range(n_bkt_test):emu.write_u64(ch_heads+8*b,0)
 emu.write_u64(ch_cnt,1);emu.write_u64(ch_ccnt,0)
 run("_chain_hash_probe_insert_v108_tracka_asm",[ch_in,37,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 run("_chain_hash_probe_insert_v108_tracka_asm",[ch_in,37,ch_heads,ch_pool,ch_cnt,ch_cand,ch_ccnt,ch_cfg])
 assert emu.read_u64(ch_cnt)==75 and emu.read_u64(ch_ccnt)==37
 assert[(emu.read_u64(ch_cand+16*i),emu.read_u64(ch_cand+16*i+8)) for i in range(37)]==[(i+1,i+38) for i in range(37)]
 out_unp=0x2E000
 ir_cmp=run("_chain_hash_tag165_cmp_v65_asm",[out_crt,out_crt,out_unp])
 assert emu.regs[0]==1 and ir_cmp<=prof.ir_ch_tag165_cmp
 req_in=0x2F000;req_items=[(rng.randrange(1 << 64),i) for i in range(256)]
 for i,(rk,rv) in enumerate(req_items):emu.write_u64(req_in+16*i,rk);emu.write_u64(req_in+16*i+8,rv)
 _init_wptrs(wptrs_h1,arena_h1);_ir_cr_144=run("_part_comb_req16_1pass_v108_asm",[req_in,256,wptrs_h1]);_ls_cr_144=emu.last_ls64_ops
 cr_got=[]
 for bb in range(65536):
  ep=emu.read_u64(wptrs_h1+8*bb);bp=arena_h1+bb*128
  for pc in range(bp,ep,16):cr_got.append((emu.read_u64(pc),emu.read_u64(pc+8)))
 assert sorted(cr_got)==sorted(req_items)
 _init_wptrs(wptrs_h1,arena_h1);_ir_cr_16=run("_part_comb_req16_1pass_v108_asm",[req_in,128,wptrs_h1]);_ls_cr_16=emu.last_ls64_ops
 ir_cr_8e=Fraction(_ir_cr_144-_ir_cr_16,16)
 assert ir_cr_8e<=prof.ir_part_comb_req_1pass_8e and(_ir_cr_16-16*ir_cr_8e)<=16 and ir_cr_8e+Fraction(3*(_ls_cr_144-_ls_cr_16),16)<=v80p.ir_part_comb_req_1pass_8e
 dst_c=0x30000;emu.rows.clear();d_idx=(1 << 37)+99;base_loc=VA_BASE+(1 << 58)
 for blk in range(18):emu.rows[base_loc+d_idx*1152+blk*64]=[(blk << 32)|w for w in range(8)]
 ir_loc=run("_v69_comb_loc_load1152_unpack768_ls64_asm",[dst_c,base_loc,d_idx]);ls_loc=emu.last_ls64_ops
 assert ir_loc<=prof.ir_comb_loc_1152b and(ir_loc+3*ls_loc)<=v80p.ir_comb_loc_1152b and emu.read_u64(dst_c+23*64+40)==((17 << 32)|7)
 a_h,b_h,p_h,o_h=0x32000,0x32100,0x32200,0x32300
 va,vb=rng.randrange(p),rng.randrange(p)
 _w384(emu,a_h,va);_w384(emu,b_h,vb);_w384(emu,p_h,p);_w384(emu,p_h+64,2*p)
 ir_sub6=run("_fp381_sub6_modp_asm",[o_h,a_h,b_h,p_h])
 assert _r384(emu,o_h)==(va-vb)%p and 6*ir_sub6<=v80p.ir_fp12_conj
 cj_a=0x32400;lz_hi=p+(1 << 371)-1;p5_hi=(p >> 320)<< 320;ir_conj=0
 for _ci_idx,cj_vals in enumerate([
  [lz_hi]*12,[p+1]*12,[p]*12,[p-1]*12,[p5_hi]*12,[p5_hi-1]*12,[0]*12,[1]*12,
  [0 if i==2 else(lz_hi if i==3 else rng.randrange(lz_hi+1)) for i in range(12)],
 ]):
  for i,v in enumerate(cj_vals):_w384(emu,cj_a+64*i,v);emu.write_u64(cj_a+64*i+48,0);emu.write_u64(cj_a+64*i+56,0)
  _ir_cj=run("_fp381_fp12_conj_lazy_v109_ls64_asm",[cj_a,p_h],sp_mod=(_ci_idx%4)*16)
  ir_conj=max(ir_conj,_ir_cj)
  for i,v in enumerate(cj_vals):
   gv=_r384(emu,cj_a+64*i)
   if i in(2,3,6,7,10,11):assert 0<=gv<=lz_hi and(gv+v)%p==0,f"conj_lazy fail idx={_ci_idx} limb={i}"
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
 for sh_r16 in(0,16,32,48,8):
  for k in range(256):emu.write_u64(r16_in+16*k,((k&63)<< sh_r16)&MASK64);emu.write_u64(r16_in+16*k+8,k+100)
  if sh_r16 in(0,16,32,48):
   for b in range(64):emu.write_u64(r16_h+8*b,0);emu.write_u64(r16_o+8*b,r16_d+64*b)
   _r16_1=run("_radix16_pass_u128_v108_asm",[r16_in,128,r16_h,r16_o,sh_r16]);_ls_1=emu.last_ls64_ops
  for b in range(64):emu.write_u64(r16_h+8*b,0);emu.write_u64(r16_o+8*b,r16_d+64*b)
  _r16_2=run("_radix16_pass_u128_v108_asm",[r16_in,256,r16_h,r16_o,sh_r16]);_ls_2=emu.last_ls64_ops
  for b in range(64):assert emu.read_u64(r16_h+8*b)==4
  if sh_r16 in(0,16,32,48):
   _rt=Fraction(_r16_2-_r16_1,32)
   assert _rt<=prof.ir_radix16_pass_4e and(_r16_1-32*_rt)<=24 and _rt+Fraction(3*(_ls_2-_ls_1),32)<=v80p.ir_radix16_pass_4e
   if sh_r16==0:r16_4e=_rt
 for k in range(196):emu.write_u64(r16_d+16*k,k+1);emu.write_u64(r16_d+16*k+8,k+100)
 ir_co_v80=run("_coalesce_req16_dedup_asm",[r16_d,r16_o,r16_h,32]);assert emu.regs[0]==32 and emu.last_ls64_ops==0 and ir_co_v80/32.0<=v80p.ir_coalesce16_dedup
 _co1=run("_coalesce_req16_dedup_v108_ls64_asm",[r16_d,r16_o,r16_h,68]);assert emu.regs[0]==68
 _co2=run("_coalesce_req16_dedup_v108_ls64_asm",[r16_d,r16_o,r16_h,196]);assert emu.regs[0]==196
 ir_co_1e=Fraction(_co2-_co1,128)
 assert ir_co_1e<=prof.ir_coalesce16_dedup and(_co1-68*ir_co_1e)<=48
 for k in range(72):emu.write_u64(r16_d+16*k,k//3);emu.write_u64(r16_d+16*k+8,k+1000)
 run("_coalesce_req16_dedup_v108_ls64_asm",[r16_d,r16_o,r16_h,72]);assert emu.regs[0]==24
 for k in range(24):assert emu.read_u64(r16_o+16*k)==k and emu.read_u64(r16_o+16*k+8)==0
 for k in range(72):assert emu.read_u64(r16_h+16*k)==k//3 and emu.read_u64(r16_h+16*k+8)==k+1000
 ir_ck=run("_v69_ckpt_768b_copy_ls64_asm",[0x38000,0x38400]);ls_ck=emu.last_ls64_ops
 assert 2*ir_ck<=prof.ir_ckpt_io and 2*(ir_ck+3*ls_ck)<=v80p.ir_ckpt_io
 for b in range(64):emu.write_u64(r16_o+8*b,0x8A000+b*1152)
 for i in range(64):emu.write_u64(0x39000+8*i,i)
 for i in(0,1,30,31):
  for _off,_tag in((0,0x5A000001),(576,0x5B000001),(1144,0x5C000001)):
   emu.write_u64(0x38000+i*1152+_off,_tag+i);emu.write_u64(0x8A000+i*1152+_off,0)
 _ir_pr_8=run("_part_comb_resp1152_v108_ls64_asm",[0x38000,0x39000,r16_o,32]);_ls_pr_8=emu.last_ls64_ops
 for b in range(32):assert emu.read_u64(r16_o+8*b)==0x8A000+(b+1)*1152
 assert emu.read_u64(r16_o+8*32)==0x8A000+32*1152
 for i in(0,1,30,31):
  for _off,_tag in((0,0x5A000001),(576,0x5B000001),(1144,0x5C000001)):assert emu.read_u64(0x8A000+i*1152+_off)==_tag+i
 for b in range(64):emu.write_u64(r16_o+8*b,0x8A000+b*1152)
 ir_pr=run("_part_comb_resp1152_v108_ls64_asm",[0x38000,0x39000,r16_o,64]);ls_pr=emu.last_ls64_ops
 _pr1=Fraction(ir_pr-_ir_pr_8,32)
 assert _pr1<=prof.ir_part_comb_resp1152 and(_ir_pr_8-32*_pr1)<=24 and Fraction(ir_pr-_ir_pr_8+3*(ls_pr-_ls_pr_8),32)<=v80p.ir_part_comb_resp1152
 _r25_s,_r25_d=0x38000,0xA2000
 for b in range(48):emu.write_u64(r16_o+8*b,_r25_d+b*2560)
 for i in range(48):emu.write_u64(0x39000+8*i,i)
 for i in(0,1,7,39):
  for _off in(0,64,1280,2496,2552):
   emu.write_u64(_r25_s+i*2560+_off,0x7A000000+i*4096+_off);emu.write_u64(_r25_d+i*2560+_off,0)
 _ir_25_8=run("_part_comb_resp2560_v115_ls64_asm",[_r25_s,0x39000,r16_o,8])
 for b in range(48):emu.write_u64(r16_o+8*b,_r25_d+b*2560)
 _ir_25_40=run("_part_comb_resp2560_v115_ls64_asm",[_r25_s,0x39000,r16_o,40])
 for i in(0,1,7,39):
  for _off in(0,64,1280,2496,2552):assert emu.read_u64(_r25_d+i*2560+_off)==0x7A000000+i*4096+_off
 assert emu.read_u64(r16_o+8*40)==_r25_d+40*2560
 _r25_ss=Fraction(_ir_25_40-_ir_25_8,32);_r25_pro=_ir_25_8-8*_r25_ss
 assert _r25_ss+Fraction(_r25_pro,32)<=prof.ir_part_comb_resp2560 and _r25_pro<=24
 tc_out,tc_acc,tc_step,tc_qarr=0x80000,0x3D000,0x3D100,0x3D200
 for s,q in enumerate(qs):emu.write_u64(tc_qarr+8*s,q);emu.write_u64(tc_acc+8*s,(1 << 48)%q);emu.write_u64(tc_step+8*s,(1 << 48)%q)
 ir_tcmq32=run("_tbld_cmq10_128r_fill_v108_ls64_asm",[tc_out,64,tc_acc,tc_step,tc_qarr],sp_mod=16);ls_tcmq32=emu.last_ls64_ops
 for s,q in enumerate(qs):emu.write_u64(tc_acc+8*s,(1 << 48)%q)
 ir_tcmq=run("_tbld_cmq10_128r_fill_v108_ls64_asm",[tc_out,128,tc_acc,tc_step,tc_qarr],sp_mod=16);ls_tcmq=emu.last_ls64_ops
 for r_i in range(128):
  for s,q in enumerate(qs):assert emu.read_u64(tc_out+128*r_i+8*s)==((r_i+1)*(1 << 48))%q
 tcmq_per_row=Fraction(ir_tcmq-ir_tcmq32,64)
 assert tcmq_per_row<=prof.ir_tbld_cmq10 and(ir_tcmq32-64*tcmq_per_row)<=44 and Fraction(ir_tcmq-ir_tcmq32+3*(ls_tcmq-ls_tcmq32),64)<=v80p.ir_tbld_cmq10
 mp_out,mp_acc,mp_step=0x84000,0x3D400,0x3D440
 tmp6_wc=Fraction(0)
 for s_idx,(mva,mvb) in enumerate([(va,vb),(0,1),(p-1,1),(0,(23*p)//64-1),(0,(23*p)//64+1),(0,(3*p)//8-1),(0,p//2-1),(0,p//2+1),(0,p-1)]):
  _w384(emu,mp_step,mvb);emu.write_u64(mp_step+48,0);emu.write_u64(mp_step+56,0)
  if s_idx in(0,3,4,6,7,8):
   _w384(emu,mp_acc,mva);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
   _mp1=run("_tbld_modp6_fill_v108_ls64_asm",[mp_out,128,mp_acc,mp_step,p_h],sp_mod=(s_idx%4)*16)
  _w384(emu,mp_acc,mva);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
  _mp2=run("_tbld_modp6_fill_v108_ls64_asm",[mp_out,256,mp_acc,mp_step,p_h],sp_mod=(s_idx%4)*16);ls_mp=emu.last_ls64_ops
  cur_mp=mva
  for ri in range(256):assert _r384(emu,mp_out+64*ri)==cur_mp;cur_mp=(cur_mp+mvb)%p
  assert _r384(emu,mp_acc)==cur_mp
  if s_idx in(0,3,4,8):
   ss_mp=Fraction(_mp2-_mp1,128)
   tmp6_wc=max(tmp6_wc,ss_mp)
   assert ss_mp<=Fraction(193,16) and _mp1<=128*Fraction(193,16)+192 and(_mp2+3*ls_mp)/256.0<=v80p.ir_tbld_modp6,(s_idx,float(ss_mp),_mp1,float(128*Fraction(193,16)),(_mp2+3*ls_mp)/256.0)
  elif s_idx in(6,7):
   _w384(emu,mp_acc,mva);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
   _m5=run("_tbld_modp6_fill_v108_ls64_asm",[mp_out,512,mp_acc,mp_step,p_h],sp_mod=(s_idx%4)*16)
   _w384(emu,mp_acc,mva);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
   _m10=run("_tbld_modp6_fill_v108_ls64_asm",[mp_out,1024,mp_acc,mp_step,p_h],sp_mod=(s_idx%4)*16);_ls10=emu.last_ls64_ops
   assert _r384(emu,mp_acc)==(mva+1024*mvb)%p
   assert _r384(emu,mp_out+64*1023)==(mva+1023*mvb)%p
   ss_mp=Fraction(_m10-_m5,512);tmp6_wc=max(tmp6_wc,ss_mp)
   assert ss_mp<=Fraction(193,16) and(_m10+3*_ls10)/1024.0<=v80p.ir_tbld_modp6,(s_idx,float(ss_mp))
 _w384(emu,mp_step,1);emu.write_u64(mp_step+48,0);emu.write_u64(mp_step+56,0)
 for _tk in range(1,7):
  _w384(emu,mp_acc,p-_tk);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
  run("_tbld_modp6_fill_v108_ls64_asm",[mp_out,7,mp_acc,mp_step,p_h],sp_mod=(_tk%4)*16)
  for ri in range(7):assert _r384(emu,mp_out+64*ri)==(p-_tk+ri)%p
  assert _r384(emu,mp_acc)==(p-_tk+7)%p
 _w384(emu,mp_step,2);emu.write_u64(mp_step+48,0);emu.write_u64(mp_step+56,0)
 for _tk in range(1,7):
  _w384(emu,mp_acc,p-2*_tk+1);emu.write_u64(mp_acc+48,0);emu.write_u64(mp_acc+56,0)
  run("_tbld_modp6_fill_v108_ls64_asm",[mp_out,7,mp_acc,mp_step,p_h],sp_mod=(_tk%4)*16)
  for ri in range(7):assert _r384(emu,mp_out+64*ri)==(p-2*_tk+1+2*ri)%p
  assert _r384(emu,mp_acc)==(p-2*_tk+1+14)%p
 # W60 Dirichlet-1024 strided-sub audit (n >= 65536, live production path!)
 _emu_d=ScalarArm64Emu(mem_bytes=20 << 20);_emu_d.sp=0x080000
 _d_out,_d_x0,_d_st,_d_p=0x100000,0x010000,0x010100,0x010200
 _w384(_emu_d,_d_p,p);_emu_d.write_u64(_d_p+48,0);_emu_d.write_u64(_d_p+56,0)
 _d_ins,_d_lbl=syms["_tbld_modp6_fill_v108_ls64_asm"]
 _phi_st=(p*6180339887498948482)//(10**19)
 _dir_wc=Fraction(0);_dir_pro_max=0
 _dir_cases=[("zero",12345,0),("one",0,1),("p_m1",p-1,p-1),("half_m1",p-1,p//2-1),("half_p1",17,p//2+1),("wc_1025",p-1,p-(p//1025)),("wc_1040",p-1,p-(p//1040)),("wc_1500",p-1,p-(p//1500)),("phi",p//3,_phi_st)]
 _dir_2x=("wc_1025","wc_1040","wc_1500","phi","one","half_p1")
 if quick:
  _dir_cases=[c for c in _dir_cases if c[0] in("zero","half_p1","wc_1040","phi")]
  _dir_2x=("wc_1040",)
 for _dnm,_dx0,_dst in _dir_cases:
  _w384(_emu_d,_d_x0,_dx0);_emu_d.write_u64(_d_x0+48,0);_emu_d.write_u64(_d_x0+56,0)
  _w384(_emu_d,_d_st,_dst);_emu_d.write_u64(_d_st+48,0);_emu_d.write_u64(_d_st+56,0)
  _ir1=_emu_d.run(_d_ins,_d_lbl,"_tbld_modp6_fill_v108_ls64_asm",[_d_out,65536,_d_x0,_d_st,_d_p])
  assert _r384(_emu_d,_d_x0)==(_dx0+65536*_dst)%p
  if _dnm in _dir_2x:
   for _ix in(0,1,1023,1024,1025,32768,65534,65535):assert _r384(_emu_d,_d_out+64*_ix)==(_dx0+_ix*_dst)%p
   _w384(_emu_d,_d_x0,_dx0);_emu_d.write_u64(_d_x0+48,0);_emu_d.write_u64(_d_x0+56,0)
   _w384(_emu_d,_d_st,_dst);_emu_d.write_u64(_d_st+48,0);_emu_d.write_u64(_d_st+56,0)
   _ir2=_emu_d.run(_d_ins,_d_lbl,"_tbld_modp6_fill_v108_ls64_asm",[_d_out,131072,_d_x0,_d_st,_d_p]);_ls2=_emu_d.last_ls64_ops
   assert _r384(_emu_d,_d_x0)==(_dx0+131072*_dst)%p
   for _ix in(0,1,65535,65536,131071):assert _r384(_emu_d,_d_out+64*_ix)==(_dx0+_ix*_dst)%p
   _ss_d=Fraction(_ir2-_ir1,65536);_pro_d=_ir1-65536*_ss_d
   assert _ss_d<=prof.ir_tbld_modp6,f"Dirichlet {_dnm} ss={float(_ss_d)} > {float(prof.ir_tbld_modp6)}"
   assert _pro_d<=262144,f"Dirichlet {_dnm} pro={float(_pro_d)} > 262144"
   assert (_ir2+3*_ls2)/131072.0<=v80p.ir_tbld_modp6,f"Dirichlet {_dnm} no_ls64 exceeded"
   _dir_wc=max(_dir_wc,_ss_d);_dir_pro_max=max(_dir_pro_max,int(_pro_d))
  else:
   for _ix in(0,1,65534,65535):assert _r384(_emu_d,_d_out+64*_ix)==(_dx0+_ix*_dst)%p
 assert tmp6_wc<=Fraction(193,16)
 tmp6_row=_dir_wc
 t3_dst,t3_st=0x88000,0x3D540;sm_g,sm_m1,sm_m2=0x9E3779B97F4A7C15,0xBF58476D1CE4E5B9,0x94D049BB133111EB
 emu.write_u64(t3_st,0x123456789ABCDEF0)
 _ir_t3_32=run("_tbld_tab3_fill_v108_ls64_asm",[t3_dst,32,t3_st,sm_g,sm_m1,sm_m2]);_ls_t3_32=emu.last_ls64_ops
 emu.write_u64(t3_st,0x123456789ABCDEF0)
 ir_t3=run("_tbld_tab3_fill_v108_ls64_asm",[t3_dst,128,t3_st,sm_g,sm_m1,sm_m2]);ls_t3=emu.last_ls64_ops
 st_v=0x123456789ABCDEF0
 for i in range(128):
  st_v=(st_v+sm_g)&MASK64;z=((st_v^(st_v >> 30))*sm_m1)&MASK64;z=((z^(z >> 27))*sm_m2)&MASK64
  assert emu.read_u64(t3_dst+8*i)==(z^(z >> 31))
 assert emu.read_u64(t3_st)==st_v
 t3_8e=Fraction(ir_t3-_ir_t3_32,12)
 assert t3_8e<=prof.ir_tbld_tab3_8e and(_ir_t3_32-4*t3_8e)<=24 and Fraction(ir_t3-_ir_t3_32+3*(ls_t3-_ls_t3_32),12)<=v80p.ir_tbld_tab3_8e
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
 n_leaf_tr=7 if quick else 10;ir_mul_r7_max=ir_mul_r12_max=ir_pb_max=ir_pab_max=ir_e22_max=0
 _ae22_b,_be22_b=0x45000,0x45600
 A_cur=Fp12([Fp2(0,0,p,p-1) for _ in range(6)],xi);a_vec=[0]*12
 _v174,_vm0,_vp=eval11_witness_vecs(lz_hi,p)
 for ti in range(n_leaf_tr):
  if ti==0:b_vec=[0]*12
  elif ti==1:a_vec=[lz_hi]*12;b_vec=[lz_hi]*12
  elif ti==2:a_vec=list(_v174);b_vec=list(_v174)
  elif ti==3:a_vec=list(_vm0);b_vec=list(_vm0)
  elif ti==4:a_vec=list(_vp);b_vec=list(_vp)
  elif ti==5:a_vec=list(_v174);b_vec=list(_vp)
  else:
   B_cur=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,p-1) for _ in range(6)],xi)
   b_vec=[(v%p)+(p if(v%p)<(1 << 371) else 0) for v in B_cur.to_fp_vec()]
  A_cur=Fp12([Fp2(a_vec[2*k]%p,a_vec[2*k+1]%p,p,p-1) for k in range(6)],xi)
  B_cur=Fp12([Fp2(b_vec[2*k]%p,b_vec[2*k+1]%p,p,p-1) for k in range(6)],xi)
  for ci in range(12):_w384(emu,a_b+64*ci,a_vec[ci]);_w384(emu,b_b+64*ci,b_vec[ci])
  _ir_ea=run("_fp381_eval22_build_v115_ls64_asm",[_ae22_b,a_b],sp_mod=(ti%4)*16)
  _ir_eb=run("_fp381_eval22_build_v115_ls64_asm",[_be22_b,b_b],sp_mod=(ti%4)*16)
  ir_e22_max=max(ir_e22_max,_ir_ea,_ir_eb)
  ir_m7=run("_fp381_fp12_eval11_red7x50_v110_ls64_asm",[red_b,a_b,b_b,r_ptrs,e5_ctx],sp_mod=(ti%4)*16)
  _w_ab=eval11_1op_weight(a_vec)+eval11_1op_weight(b_vec)
  assert ir_m7==10232+_w_ab,f"eval11 red7 ir mismatch ti={ti}: {ir_m7} != {10232+_w_ab}"
  ir_mul_r7_max=max(ir_mul_r7_max,ir_m7);red_vals=[_r384(emu,red_b+64*ci) for ci in range(12)]
  assert all(0<=rv<=lz_hi for rv in red_vals);exp_ab=A_cur*B_cur
  assert Fp12([Fp2(red_vals[2*k]%p,red_vals[2*k+1]%p,p,p-1) for k in range(6)],xi)==exp_ab
  ir_pb=run("_fp381_fp12_eval11_preb_red7x50_v115_ls64_asm",[red_b2,a_b,_be22_b,r_ptrs,e5_ctx],sp_mod=(ti%4)*16)
  assert ir_pb==9806+_w_ab and all(0<=_r384(emu,red_b2+64*ci)<=lz_hi for ci in range(12))
  assert Fp12([Fp2(_r384(emu,red_b2+64*2*k)%p,_r384(emu,red_b2+64*(2*k+1))%p,p,p-1) for k in range(6)],xi)==exp_ab
  ir_pab=run("_fp381_fp12_eval11_preab_red7x50_v115_ls64_asm",[red_b2,_ae22_b,_be22_b,r_ptrs,e5_ctx],sp_mod=(ti%4)*16)
  assert ir_pab==9371+_w_ab and all(0<=_r384(emu,red_b2+64*ci)<=lz_hi for ci in range(12))
  assert Fp12([Fp2(_r384(emu,red_b2+64*2*k)%p,_r384(emu,red_b2+64*(2*k+1))%p,p,p-1) for k in range(6)],xi)==exp_ab
  ir_pb_max=max(ir_pb_max,ir_pb);ir_pab_max=max(ir_pab_max,ir_pab)
  if ti<5:
   ir_m12=run("_fp381_fp12_eval11_red12_v108_ls64_asm",[red_b2,a_b,b_b,r12_ptrs,e5_ctx_r12],sp_mod=(ti%4)*16)
   assert ir_m12==11336+_w_ab,f"eval11 red12 ir mismatch ti={ti}: {ir_m12} != {11336+_w_ab}"
   ir_mul_r12_max=max(ir_mul_r12_max,ir_m12)
   for ci in range(12):assert _r384(emu,red_b2+64*ci)%p==red_vals[ci]%p
  a_vec=red_vals;A_cur=exp_ab
 for _bi in range(12):
  _bv=[0]*12;_bv[_bi]=1
  for ci in range(12):_w384(emu,a_b+64*ci,_bv[ci]);emu.write_u64(a_b+64*ci+48,0);emu.write_u64(a_b+64*ci+56,0)
  run("_fp381_eval22_build_v115_ls64_asm",[_ae22_b,a_b])
  for _bj in ([_bi] if quick else range(12)):
   _bvv=[0]*12;_bvv[_bj]=1
   for ci in range(12):_w384(emu,b_b+64*ci,_bvv[ci]);emu.write_u64(b_b+64*ci+48,0);emu.write_u64(b_b+64*ci+56,0)
   run("_fp381_eval22_build_v115_ls64_asm",[_be22_b,b_b])
   _exp_b=Fp12([Fp2(_bv[2*k],_bv[2*k+1],p,p-1) for k in range(6)],xi)*Fp12([Fp2(_bvv[2*k],_bvv[2*k+1],p,p-1) for k in range(6)],xi)
   run("_fp381_fp12_eval11_preb_red7x50_v115_ls64_asm",[red_b2,a_b,_be22_b,r_ptrs,e5_ctx])
   assert Fp12([Fp2(_r384(emu,red_b2+64*2*k)%p,_r384(emu,red_b2+64*(2*k+1))%p,p,p-1) for k in range(6)],xi)==_exp_b
   run("_fp381_fp12_eval11_preab_red7x50_v115_ls64_asm",[red_b2,_ae22_b,_be22_b,r_ptrs,e5_ctx])
   assert Fp12([Fp2(_r384(emu,red_b2+64*2*k)%p,_r384(emu,red_b2+64*(2*k+1))%p,p,p-1) for k in range(6)],xi)==_exp_b
 _e11_gmax_r7=10232+eval5_proof["exact_global_2op_max"];_e11_gmax_r12=11336+eval5_proof["exact_global_2op_max"]
 _e11_gmax_pb=9806+eval5_proof["exact_global_2op_max"];_e11_gmax_pab=9371+eval5_proof["exact_global_2op_max"]
 assert ir_mul_r7_max==_e11_gmax_r7<=prof.ir_fp12_mul_red8 and ir_mul_r12_max==_e11_gmax_r12<=prof.ir_fp12_mul_red12
 assert ir_pb_max==_e11_gmax_pb<=prof.ir_eval11_preb_red8 and ir_pab_max==_e11_gmax_pab<=prof.ir_eval11_preab_red8 and ir_e22_max<=prof.ir_eval22_build
 # Zero-shim 16/16 live ScalarArm64Emu verification of Root 4-Sign 1-Conj (BLOCKER-1 + MAJOR-2):
 # Real plan (reading _v65_leaf_exp_recode_asm sign layout) + real 4x caller dispatch + real eval11_red7x50 + real conj_lazy
 _r1053=random.Random(1053)
 _adv_a=[_r1053.randrange(p) for _ in range(12)];_adv_b=[_r1053.randrange(p) for _ in range(12)]
 _one12=[1]+[0]*11
 _r4_rand2=[rng.randrange(p) for _ in range(12)];_r4_rand3=[rng.randrange(p) for _ in range(12)]
 def _fp12_from_v(vl:List[int])->Fp12:return Fp12([Fp2(vl[2*k]%p,vl[2*k+1]%p,p,p-1) for k in range(6)],xi)
 def _fp12_conj_py(el:Fp12)->Fp12:return Fp12([el.c[k] if k%2==0 else -el.c[k] for k in range(6)],xi)
 r4_ptrs=[0x48000+768*k for k in range(4)];r4_t0,r4_t1,r4_out=0x48C00,0x48F00,0x49200
 r4_plan,r4_args,r4_rec=0x49500,0x49580,0x49600
 ir_r4_plan_max=0;ir_r4_zshim_max=0;lazy_gt_p_stages=set()
 def _run_r4_zero_shim(m4:int,vecs4:List[List[int]],sp_m:int)->int:
  nonlocal ir_r4_plan_max,ir_r4_zshim_max
  for k in range(4):
   for ci in range(12):_w384(emu,r4_ptrs[k]+64*ci,vecs4[k][ci]);emu.write_u64(r4_ptrs[k]+64*ci+48,0);emu.write_u64(r4_ptrs[k]+64*ci+56,0)
  for k in range(4):emu.write_u64(r4_rec+24*k+16,(m4 >> k)&1)
  ir_pl=run("_fp381_root4_conj1_plan_v109_asm",[r4_plan,r4_ptrs[0],r4_ptrs[1],r4_ptrs[2],r4_ptrs[3],r4_rec,r4_t0,r4_t1],sp_mod=sp_m)
  ir_r4_plan_max=max(ir_r4_plan_max,ir_pl)
  st_m=emu.read_u64(r4_plan+56)
  assert st_m==emu.regs[0] and st_m in(0,1,2,4,8) and(st_m==0)==(m4==0)
  ir_d0=run("_fp381_root4_conj1_dispatch_v109_asm",[r4_args,r4_plan,pmult_b,0,r4_out],sp_mod=sp_m)
  run("_fp381_fp12_eval11_red7x50_v110_ls64_asm",[r4_t0,emu.read_u64(r4_args),emu.read_u64(r4_args+8),r_ptrs,e5_ctx],sp_mod=sp_m)
  if st_m==2 and any(_r384(emu,r4_t0+64*oi)>p for oi in(2,3,6,7,10,11)):lazy_gt_p_stages.add(2)
  ir_d1=run("_fp381_root4_conj1_dispatch_v109_asm",[r4_args,r4_plan,pmult_b,1,r4_out],sp_mod=sp_m)
  run("_fp381_fp12_eval11_red7x50_v110_ls64_asm",[r4_t1,emu.read_u64(r4_args),emu.read_u64(r4_args+8),r_ptrs,e5_ctx],sp_mod=sp_m)
  if st_m==4 and any(_r384(emu,r4_t1+64*oi)>p for oi in(2,3,6,7,10,11)):lazy_gt_p_stages.add(4)
  ir_d2=run("_fp381_root4_conj1_dispatch_v109_asm",[r4_args,r4_plan,pmult_b,2,r4_out],sp_mod=sp_m)
  run("_fp381_fp12_eval11_red7x50_v110_ls64_asm",[r4_out,emu.read_u64(r4_args),emu.read_u64(r4_args+8),r_ptrs,e5_ctx],sp_mod=sp_m)
  if st_m==8 and any(_r384(emu,r4_out+64*oi)>p for oi in(2,3,6,7,10,11)):lazy_gt_p_stages.add(8)
  ir_d3=run("_fp381_root4_conj1_dispatch_v109_asm",[r4_args,r4_plan,pmult_b,3,r4_out],sp_mod=sp_m)
  ir_tot=ir_pl+ir_d0+ir_d1+ir_d2+ir_d3
  ir_r4_zshim_max=max(ir_r4_zshim_max,ir_tot)
  assert ir_tot<=prof.ir_fp12_conj+prof.ir_root4_conj1_plan,f"root4_conj1 Ir {ir_tot} > {prof.ir_fp12_conj+prof.ir_root4_conj1_plan}"
  ov=[_r384(emu,r4_out+64*ci) for ci in range(12)]
  assert all(0<=rv<=lz_hi for rv in ov),f"root4_conj1 lazy range fail mask4={m4}"
  r4_exp=Fp12([Fp2(1 if k==0 else 0,0,p,p-1) for k in range(6)],xi)
  for k in range(4):
   gk=_fp12_from_v(vecs4[k])
   r4_exp=r4_exp*(_fp12_conj_py(gk) if (m4 >> k)&1 else gk)
  assert _fp12_from_v(ov)==r4_exp,f"root4_conj1_plan mismatch at mask4={m4}"
  return ir_tot
 for m4 in range(16):
  _run_r4_zero_shim(m4,[_adv_a,_adv_b,_r4_rand2,_r4_rand3],(m4%4)*16)
 # Forced adversarial lazy v in (p, lz_hi] before conj_lazy on stages 4 & 8 (stage 2 already hit at m4=3!)
 _run_r4_zero_shim(7,[_one12,_adv_a,_adv_b,_r4_rand3],16)
 _run_r4_zero_shim(15,[_adv_a,_one12,_adv_b,_one12],32)
 # Worst-case all-6-limbs >= p[5] live zero-shim check (exact 133 Ir == prof.ir_fp12_conj + prof.ir_root4_conj1_plan)
 _run_r4_zero_shim(1,[[lz_hi]*12,_adv_b,_r4_rand2,_r4_rand3],48)
 assert lazy_gt_p_stages=={2,4,8},f"Did not trigger real eval11 > p limbs before conj on all deferred stages: {lazy_gt_p_stages}"
 _r5_e22=[0x49800+1280*k for k in range(4)]
 ir_r5_plan_max=0;ir_r5_zshim_max=0;lazy_gt_p_v115=set()
 def _run_r5_zero_shim(m4:int,vecs4:List[List[int]],sp_m:int)->int:
  nonlocal ir_r5_plan_max,ir_r5_zshim_max
  for k in range(4):
   for ci in range(12):_w384(emu,r4_ptrs[k]+64*ci,vecs4[k][ci]);emu.write_u64(r4_ptrs[k]+64*ci+48,0);emu.write_u64(r4_ptrs[k]+64*ci+56,0)
   run("_fp381_eval22_build_v115_ls64_asm",[_r5_e22[k],r4_ptrs[k]],sp_mod=sp_m)
  for k in range(4):emu.write_u64(r4_rec+24*k+16,(m4 >> k)&1)
  ir_pl=run("_fp381_root4_conj1_plan_v115_asm",[r4_plan,_r5_e22[0],_r5_e22[1],_r5_e22[2],_r5_e22[3],r4_rec,r4_t0,r4_t1],sp_mod=sp_m)
  ir_r5_plan_max=max(ir_r5_plan_max,ir_pl)
  cm=emu.read_u64(r4_plan+56)
  assert cm==emu.regs[0] and cm in(0,2,4,8,12) and(cm==0)==(m4==0)
  ir_d0=run("_fp381_root4_conj1_dispatch_v109_asm",[r4_args,r4_plan,pmult_b,0,r4_out],sp_mod=sp_m)
  run("_fp381_fp12_eval11_preab_red7x50_v115_ls64_asm",[r4_t0,emu.read_u64(r4_args),emu.read_u64(r4_args+8),r_ptrs,e5_ctx],sp_mod=sp_m)
  if (cm&2) and any(_r384(emu,r4_t0+64*oi)>p for oi in(2,3,6,7,10,11)):lazy_gt_p_v115.add(2)
  ir_d1=run("_fp381_root4_conj1_dispatch_v109_asm",[r4_args,r4_plan,pmult_b,1,r4_out],sp_mod=sp_m)
  run("_fp381_fp12_eval11_preb_red7x50_v115_ls64_asm",[r4_t1,emu.read_u64(r4_args),emu.read_u64(r4_args+8),r_ptrs,e5_ctx],sp_mod=sp_m)
  if (cm&4) and any(_r384(emu,r4_t1+64*oi)>p for oi in(2,3,6,7,10,11)):lazy_gt_p_v115.add(4)
  ir_d2=run("_fp381_root4_conj1_dispatch_v109_asm",[r4_args,r4_plan,pmult_b,2,r4_out],sp_mod=sp_m)
  run("_fp381_fp12_eval11_preb_red7x50_v115_ls64_asm",[r4_out,emu.read_u64(r4_args),emu.read_u64(r4_args+8),r_ptrs,e5_ctx],sp_mod=sp_m)
  if (cm&8) and any(_r384(emu,r4_out+64*oi)>p for oi in(2,3,6,7,10,11)):lazy_gt_p_v115.add(8)
  ir_d3=run("_fp381_root4_conj1_dispatch_v109_asm",[r4_args,r4_plan,pmult_b,3,r4_out],sp_mod=sp_m)
  ir_tot=ir_pl+ir_d0+ir_d1+ir_d2+ir_d3
  ir_r5_zshim_max=max(ir_r5_zshim_max,ir_tot)
  assert ir_tot<=2*prof.ir_fp12_conj+prof.ir_root4_conj1_plan,f"plan_v115 Ir {ir_tot} > {2*prof.ir_fp12_conj+prof.ir_root4_conj1_plan}"
  ov=[_r384(emu,r4_out+64*ci) for ci in range(12)]
  assert all(0<=rv<=lz_hi for rv in ov)
  r4_exp=Fp12([Fp2(1 if k==0 else 0,0,p,p-1) for k in range(6)],xi)
  for k in range(4):
   gk=_fp12_from_v(vecs4[k])
   r4_exp=r4_exp*(_fp12_conj_py(gk) if (m4 >> k)&1 else gk)
  assert _fp12_from_v(ov)==r4_exp,f"plan_v115 mismatch mask4={m4}"
  return ir_tot
 for m4 in range(16):_run_r5_zero_shim(m4,[_adv_a,_adv_b,_r4_rand2,_r4_rand3],(m4%4)*16)
 _run_r5_zero_shim(7,[_one12,_adv_a,_adv_b,_r4_rand3],16)
 _run_r5_zero_shim(15,[_adv_a,_one12,_adv_b,_one12],32)
 _run_r5_zero_shim(1,[_adv_a,[lz_hi]*12,[lz_hi]*12,[lz_hi]*12],32)
 _run_r5_zero_shim(8,[[lz_hi]*12,[lz_hi]*12,[lz_hi]*12,[lz_hi]*12],48)
 assert lazy_gt_p_v115=={2,4,8},f"plan_v115 lazy_gt_p={lazy_gt_p_v115}"
 A=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,p-1) for _ in range(6)],xi)
 B=Fp12([Fp2(rng.randrange(p),rng.randrange(p),p,p-1) for _ in range(6)],xi)
 c1_f2=xi**((p*p-1)//6);f2_pows=[c1_f2**k for k in range(6)]
 A_conj=Fp12([A.c[k] if k%2==0 else -A.c[k] for k in range(6)],xi)
 hh=A_conj*A.inv();g_gt=Fp12([hh.c[k]*f2_pows[k] for k in range(6)],xi)*hh
 for i,v in enumerate(g_gt.to_fp_vec()):vv=v%p;_w384(emu,a_b+64*i,vv+p if vv<(1 << 371) else vv)
 ir_sq7=0
 for sp_m in(0,16,32,48):ir_sq7=max(ir_sq7,run("_fp381_cyclo_sqr_red8_v109_ls64_asm",[red_b,a_b,pmult_b+64,r_ptrs,VA_T49],sp_mod=sp_m))
 vals_sq2=[_r384(emu,red_b+64*ci) for ci in range(12)];g_gt2=g_gt*g_gt
 assert all(0<=rv<=lz_hi for rv in vals_sq2) and Fp12([Fp2(vals_sq2[2*k]%p,vals_sq2[2*k+1]%p,p,p-1) for k in range(6)],xi)==g_gt2
 ir_sq12=run("_fp381_cyclo_sqr_red12_v108_ls64_asm",[red_b2,a_b,pmult_b+64,r12_ptrs,emu.t_top_base])
 for ci in range(12):assert _r384(emu,red_b2+64*ci)%p==vals_sq2[ci]%p
 run("_fp381_cyclo_sqr_red8_v109_ls64_asm",[red_b2,red_b,pmult_b+64,r_ptrs,VA_T49])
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
 k_vecs=[[0]*12,[p-1]*12,[lz_hi]*12,[lz_hi,0]*6,[1]+[0]*11,[0]*6+[1]+[0]*5,[0,0,0x18a44b204d62870_2c9d691a00cfa7af4_d716fa7011cb71d1_eb7d6c2fcedb607d_a86132022baad357_b84dc4cefbcd5865]+[0]*9]+[[rng.randrange(lz_hi+1) for _ in range(12)] for _ in range(4 if quick else 16)]
 ir_kcm_fus_max=ir_kpre_max=ir_k28_max=ir_kpst_max=0;ir_kpre_v=ir_k43_v=ir_kpst_v=ir_cmq48_v=0
 _PI10_v=1
 for _qv in qs:_PI10_v*=_qv
 _crt_ms=[_PI10_v//_qv for _qv in qs];_crt_invs=[pow(_crt_ms[_s],-1,qs[_s]) for _s in range(10)];_xc_lim=half_p+(1 << 335)
 cmq_nobar_max_q=0.0
 for ti,xvec in enumerate(k_vecs):
  z_k=Fp12([Fp2(xvec[2*k]%p,xvec[2*k+1]%p,p,p-1) for k in range(6)],xi)
  exp_yk=[(z_k*tp_fr_b[u]).c[0].c0%p for u in range(6)]+[(z_k*tm_fr_b[u]).c[0].c0%p for u in range(6)]
  for j in range(12):_w384(emu,k_in+64*j,xvec[j]);emu.write_u64(k_in+64*j+48,0);emu.write_u64(k_in+64*j+56,0)
  ir_fk=run("_v108_kummer_wsd6_cmq10_48b_nobar_ls64_asm",[cmq_fus_out,k_in,fk_ctx],sp_mod=(ti%4)*16)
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
 dc_cert=_verify_wsd6_dc_shift_toy(qs)
 ntt_res=verify_v108_ntt_suite(emu,syms,qs,quick=quick)
 toy_cert=_verify_3scale_bls12_toy_blind_crt10(quick=quick)
 l24_cal=_verify_l24_frstar_uniformity_and_hsc_calibration(quick=quick)
 tx_cert=verify_hypercube_transpose_proof()
 out={
  "sparse_instruction_storage":insn_storage,
"all_ok":True,"call_inclusive_all_active_kernels":True,
"crt10_tab3_ls64_ir_4e":round(float(crt_tab3_4e),4),"crt10_tab3_v80_ir_4e":round(crt_tab3_v80_4e,2),
"tab3_emit2_extra_ir":round(emit2_extra_meas,2),"chain_hash_128b_2univ_ir_4e":round(float(ch_4e_meas),4),
"chain_hash_walk_l1_l2_l3_ir":[walk_l1,walk_l2,walk_l3],"chain_hash_f3_2univ_counterexample_hits_2000":[c_f3_a,c_f3_b],
"bls12_381_indep_q_pairs":f"{hits}/{n_pairs}","bls12_381_max_quant_err_ulps":max_ulp,
"fp12_mul_eval11_red8_ls64_ir":ir_mul_r7_max,"fp12_mul_eval11_red12_ls64_ir":ir_mul_r12_max,
"cyclo_sqr_red8_ls64_ir":ir_sq7,"cyclo_sqr_red12_ls64_ir":ir_sq12,"fp12_conj_v78_ls64_ir":ir_conj,
"root4_conj1_plan_v109_ir":ir_r4_plan_max,"root4_conj1_plan_v109_all16_ok":True,
"root4_conj1_zero_shim_total_ir":ir_r4_zshim_max,"root4_conj1_lazy_gt_p_stages_hit":len(lazy_gt_p_stages),
"root4_conj1_plan_v115_ir":ir_r5_plan_max,"root4_conj1_plan_v115_all16_ok":True,
"root4_conj1_v115_zero_shim_total_ir":ir_r5_zshim_max,"root4_conj1_v115_lazy_gt_p_stages_hit":len(lazy_gt_p_v115),
"eval22_build_ir":ir_e22_max,"eval11_preb_red8_ir":ir_pb_max,"eval11_preab_red8_ir":ir_pab_max,
"part_comb_resp2560_ir":round(float(_r25_ss+Fraction(_r25_pro,32)),4),
"fp12_eval11_exact_integer_proof":eval5_proof,"kummer_wsd6_selfdual_cert":wsd_cert,
"kummer_wsd6_cmq10_48b_nobar_ls64_ir":ir_kcm_fus_max,"cmq10_nobar_live_max_q":round(cmq_nobar_max_q,3),
"kummer_wsd6_cmq10_48b_v80_total_ir":ir_kpre_v+ir_k43_v+ir_kpst_v+ir_cmq48_v,
"kummer_wsd6_cmq10_32b_ls64_ir":ir_kpre_max+ir_k28_max+ir_kpst_max+ir_cmq32,
"part31_1pass_h1_ir_8e":round(float(ir_h1_8e),4),"comb_req16_1pass_ir_8e":round(float(ir_cr_8e),4),"coalesce_req16_dedup_ir":round(float(ir_co_1e),5),
"radix16_pass_ir_4e":round(float(r16_4e),4),"hash_p64_k18_ir":ir_hk18,
"tbld_cmq10_per_row_ir":round(float(tcmq_per_row),5),"tbld_modp6_per_row_ir":round(float(tmp6_row),5),
"red8_max_ttop_idx":emu.max_ttop_idx,"tbld_tab3_splitmix64_ir_8e":round(float(t3_8e),4),
"aapcs64_sp_mod64_all4_phases_ok":True,"callee_saved_x19_x30_canaries_ok":True,
"v80_static_ls64_zero_files":v80_static_ls64,"toy_3scale_blind_crt10":toy_cert,
"l24_frstar_and_88curve_hsc_cal":l24_cal,"transpose_proof":tx_cert,
"audited_sym_count":len(sym_spans),"wsd6_dc_shift_cert":dc_cert,
}
 out.update(ntt_res)
 return out
verify_v109_kernels=verify_v110_kernels
verify_v108_kernels=verify_v110_kernels
verify_v107_kernels=verify_v110_kernels
verify_v106_kernels=verify_v110_kernels
verify_v104_kernels=verify_v110_kernels
if __name__=="__main__":
 import json,sys
 _r=sys.stdin.read().strip()
 _i=json.loads(_r) if _r else{}
 print(json.dumps(verify_v110_kernels(quick=_i.get("quick",True)),indent=2,sort_keys=True))
