#!/usr/bin/env python3
"""Self-contained verification, ARMv8-A scalar simulator, and unconditional 2-stage (36,37) x-bucketed + K=7 T_z ledger for grid-hypercube-v17."""
from __future__ import annotations
import cmath,hashlib,json,math,random,re,sys
from fractions import Fraction as F
from pathlib import Path

P256_P=0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
P256_R=0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
P256_A=(P256_P-3)%P256_P
P256_B=0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
P256_G=(0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5)
P256_R256=(1<<256)%P256_P
P256_RINV=pow(1<<256,-1,P256_P)
P256_BMP=(1<<512)//P256_P
M64=(1<<64)-1
TZ_CHUNKS=(37,37,37,37,36,36,36)
TZ_OFFS=(0,37,74,111,148,184,220)
EXPECTED_ASM_SHA256="2455fcf863b662ddc5c583bb15eaaf27f58e18caa651696877637772f8b093a0"
ALLOWED_OPCODES=frozenset(("mul","umulh","add","adds","adc","adcs","sub","subs","sbc","sbcs","lsl","lsr","and","orr","eor","bfi","ubfx","extr","mov","movz","movk","cmp","csel","csinv","ldr","ldp","str","stp","cbz","cbnz","tbnz","b","b.ne","b.hs","b.cc","b.cs","bl","ret"))

def _blk(s):return [x if x.endswith(":") or x.startswith((".","//"," ")) else "  "+x for x in s.splitlines() if x]

def _mul_rows(a0,rows,b0,b1,b2,b3):
 o=_blk(f"mul x8, {a0}, {b0}\nmul x9, {a0}, {b1}\nmul x10, {a0}, {b2}\nmul x11, {a0}, {b3}\numulh x16, {a0}, {b0}\numulh x17, {a0}, {b1}\numulh x19, {a0}, {b2}\numulh x12, {a0}, {b3}\nadds x9, x9, x16\nadcs x10, x10, x17\nadcs x11, x11, x19\nadc x12, x12, xzr")
 for rx,d in rows:
  o+=_blk(f"mul x16, {rx}, {b0}\nmul x17, {rx}, {b1}\nmul x19, {rx}, {b2}\nmul x20, {rx}, {b3}\nadds {d[0]}, {d[0]}, x16\nadcs {d[1]}, {d[1]}, x17\nadcs {d[2]}, {d[2]}, x19\nadcs {d[3]}, {d[3]}, x20\nadc {d[4]}, xzr, xzr\numulh x16, {rx}, {b0}\numulh x17, {rx}, {b1}\numulh x19, {rx}, {b2}\numulh x20, {rx}, {b3}\nadds {d[1]}, {d[1]}, x16\nadcs {d[2]}, {d[2]}, x17\nadcs {d[3]}, {d[3]}, x19\nadc {d[4]}, {d[4]}, x20")
 return o

def _mul4():return _mul_rows("x0",[("x1",("x9","x10","x11","x12","x13")),("x2",("x10","x11","x12","x13","x14")),("x3",("x11","x12","x13","x14","x15"))],"x4","x5","x6","x7")
def _mul3():return _mul_rows("x4",[("x5",("x9","x10","x11","x12","x13")),("x6",("x10","x11","x12","x13","x14"))],"x0","x1","x2","x3")
def _sqr4():
 return _blk("mul x9, x0, x1\nmul x10, x0, x2\nmul x11, x0, x3\numulh x16, x0, x1\numulh x17, x0, x2\numulh x12, x0, x3\nadds x10, x10, x16\nadcs x11, x11, x17\nadc x12, x12, xzr\nmul x16, x1, x2\nmul x17, x1, x3\nmul x13, x2, x3\nadds x11, x11, x16\nadcs x12, x12, x17\nadcs x13, x13, xzr\nadc x14, xzr, xzr\numulh x16, x1, x2\numulh x17, x1, x3\numulh x19, x2, x3\nadds x12, x12, x16\nadcs x13, x13, x17\nadc x14, x14, x19\nadds x9, x9, x9\nadcs x10, x10, x10\nadcs x11, x11, x11\nadcs x12, x12, x12\nadcs x13, x13, x13\nadcs x14, x14, x14\nadc x15, xzr, xzr\nmul x8, x0, x0\numulh x16, x0, x0\nmul x17, x1, x1\numulh x19, x1, x1\nmul x20, x2, x2\numulh x6, x2, x2\nmul x4, x3, x3\numulh x5, x3, x3\nadds x9, x9, x16\nadcs x10, x10, x17\nadcs x11, x11, x19\nadcs x12, x12, x20\nadcs x13, x13, x6\nadcs x14, x14, x4\nadc x15, x15, x5")

def _mred():
 return _blk("adds x9, x9, x8, lsl #32\nextr x16, x9, x8, #32\nadcs x10, x10, x16\nextr x17, x10, x9, #32\nadcs x11, x11, x17\nadcs x19, x8, x9\nadcs x20, x9, x10\nadcs x0, x10, xzr\nadc x1, xzr, xzr\nsubs x11, x11, x8, lsl #32\nsbcs x19, x19, x16\nsbcs x20, x20, x17\nsbcs x0, x0, xzr\nsbc x1, x1, xzr\nadds x11, x11, x8\nextr x2, x11, x10, #32\nlsr x3, x11, #32\nadcs x19, x19, x2\nadcs x20, x20, x3\nadcs x0, x0, x11\nadc x1, x1, x11\nsubs x16, x0, x2\nsbc x17, x1, x3")

def _mred_bcc(l):return _mred()+_blk(f"adds x0, x19, x12\nadcs x1, x20, x13\nadcs x2, x16, x14\nadcs x3, x17, x15\nb.cc {l}\nadds x0, x0, #1\nsbcs x1, x1, x25\nsbcs x2, x2, xzr\nsbc x3, x3, x26\n{l}:")
def _mred_7l():return _mred()+_blk("adds x0, x19, x12\nadcs x1, x20, x13\nadcs x2, x16, x14\nadc x3, x17, xzr")
def _fpmul(l):return _mul4()+_mred_bcc(l)
def _fpmul3():return _mul3()+_mred_7l()
def _fpsqr(l):return _sqr4()+_mred_bcc(l)

def _lacc(k,uk,a0,a1,a2):
 o=_blk(f"umulh x8, {uk}, x4\nmul x9, {uk}, x5\numulh x10, {uk}, x5\nmul x11, {uk}, x6\numulh x12, {uk}, x6\nmul x13, {uk}, x7")
 if k==0:return o+_blk(f"adds {a0}, x8, x9\nadcs {a1}, x10, x11\nadc {a2}, x12, x13")
 return o+_blk(f"adds {a0}, {a0}, x8\nadcs {a1}, {a1}, x10\nadc {a2}, {a2}, x12\nadds {a0}, {a0}, x9\nadcs {a1}, {a1}, x11\nadc {a2}, {a2}, x13")

def _lfused(ur,ar,py,oy0,px,ox0):
 a0,a1,a2=ar;o=[]
 for k,uk in enumerate(ur):
  oy,ox=oy0+32*k,ox0+32*k
  o+=_blk(f"ldp x4, x5, [{py}, #{oy}]\nldp x6, x7, [{py}, #{oy+16}]\nldp x8, x9, [{px}, #{ox}]\nldp x10, x11, [{px}, #{ox+16}]\nadds x4, x4, x8\nadcs x5, x5, x9\nadcs x6, x6, x10\nadc x7, x7, x11")+_lacc(k,uk,a0,a1,a2)
 return o

def _lsingle(ur,ar,px,pd):
 a0,a1,a2=ar;o=[]
 for k,uk in enumerate(ur):
  if k<3:
   of=176+32*k;lds=[f"  ldp x4, x5, [{px}, #{of}]",f"  ldp x6, x7, [{px}, #{of+16}]"]
  else:
   lo=f"  ldp x4, x5, [{px}], #-304" if pd else f"  ldp x4, x5, [{px}, #0]"
   lds=[f"  ldp x6, x7, [{px}, #16]",lo]
  o+=lds+_lacc(k,uk,a0,a1,a2)
 return o

def _tz7(lbl):
 o=_blk("ldp x5, x6, [x27, #192]\nand x4, x0, #0x1fffffffff\nadd x4, x5, x4, lsl #5\nldp x12, x13, [x4, #0]\nldp x17, x19, [x4, #16]")
 steps=[
  ("","extr x4, x1, x0, #37\nand x4, x4, #0x1fffffffff","x6","xzr"),
  ("ldp x5, x6, [x27, #208]\n","ubfx x4, x1, #10, #37","x5","x20"),
  ("","extr x4, x2, x1, #47\nand x4, x4, #0x1fffffffff","x6","x20"),
  ("ldp x5, x6, [x27, #224]\n","ubfx x4, x2, #20, #36","x5","x20"),
  ("","extr x4, x3, x2, #56\nand x4, x4, #0xfffffffff","x6","x20"),
  ("ldr x5, [x27, #240]\n","lsr x4, x3, #28","x5","x20"),
 ]
 for pre,ext,br,cr in steps:
  o+=_blk(f"{pre}{ext}\nadd x4, {br}, x4, lsl #5\nldp x8, x9, [x4, #0]\nldp x10, x11, [x4, #16]\nadds x12, x12, x8\nadcs x13, x13, x9\nadcs x17, x17, x10\nadcs x19, x19, x11\nadc x20, {cr}, xzr")
 return o+_blk(f"add x4, x27, x20, lsl #5\nldp x8, x9, [x4, #256]\nldp x10, x11, [x4, #272]\nadds x0, x12, x8\nadcs x1, x13, x9\nadcs x2, x17, x10\nadcs x3, x19, x11\nb.cc {lbl}\nadds x0, x0, #1\nsbcs x1, x1, x25\nsbcs x2, x2, xzr\nsbc x3, x3, x26\n{lbl}:")

def _emit_lf(lr,sb,dl):
 l0,l1,l2=lr;sg=f"\n  orr {l0}, {l0}, #1" if sb else ""
 return _blk(f"lsr x4, {l2}, #28\nextr {l2}, {l2}, {l1}, #28\nbfi {l2}, x19, #0, #27\nbfi {l0}, x20, #0, #30{sg}\nldr x6, [x24, x4, lsl #3]\ntbnz x6, #21, {dl}\nstp {l2}, {l1}, [x6], #16\nstp x29, {l0}, [x6], #16\nstr x6, [x24, x4, lsl #3]\n{dl}:")

def _bwd(tag,inc,uc):
 o=["  bl L_gfp_sqr_fn"] if uc else _fpsqr(f"L_nr_sqr_{tag}")
 o+=_lfused(("x0","x1","x2","x3"),("x14","x15","x16"),"x27",64,"x22",48)
 o+=_blk("ldp x4, x5, [x22, #32]\nsubs x14, x14, x4\nsbcs x15, x15, x5\nsbc x16, x16, xzr\nldp x4, x5, [x27, #32]\nldr x6, [x27, #48]\nadds x14, x14, x4\nadcs x15, x15, x5\nadc x16, x16, x6")
 o+=(["  bl L_tz_lookup_fn"] if uc else _tz7(f"L_tz_ok_{tag}"))+_lsingle(("x0","x1","x2","x3"),("x17","x19","x20"),"x22",inc)
 o+=_blk("subs x0, x14, x17\nsbcs x1, x15, x19\nsbc x2, x16, x20\nadds x8, x14, x17\nadcs x9, x15, x19\nadc x10, x16, x20\nldr x19, [sp, #128]")
 o.append("  orr x20, x21, x30, lsl #1" if inc else "  mov x20, x21")
 return o+_emit_lf(("x0","x1","x2"),0,f"L_dp_{tag}")+_emit_lf(("x8","x9","x10"),1,f"L_dm_{tag}")

def _gfwd(sfx,t1):
 a,b=(("x8","x9","x10"),("x21","x24","x27")) if t1 else (("x21","x24","x27"),("x8","x9","x10"))
 sub=f"ldr x10, [x22, #16]\nldp x8, x9, [x22], #304\nsubs x4, {a[0]}, {b[0]}\nsbcs x5, {a[1]}, {b[1]}\nsbc x6, {a[2]}, {b[2]}\nstr x6, [x23, #16]\nstp x4, x5, [x23], #24"
 return (_blk(sub+"\nldr x12, [sp, #96]\nldp x0, x1, [x12, #80]\nldp x2, x3, [x12, #96]\nbl L_gfp_mul3x4_fn\nstp x0, x1, [x28], #16\nstp x2, x3, [x28], #16\nldr x30, [sp, #104]\nsub x30, x30, #1\nL_gfwd_loop_"+sfx+":\n"+sub)
  +_fpmul3()+_blk(f"stp x0, x1, [x28], #16\nstp x2, x3, [x28], #16\nsubs x30, x30, #1\nb.ne L_gfwd_loop_{sfx}"))

def _btz():
 def sb(l,bw):
  st="stp x10, x11, [x0, #16]\nstp x8, x9, [x0], #-32" if bw else "stp x8, x9, [x0], #16\nstp x10, x11, [x0], #16"
  return _blk(f"adds x8, x8, x12\nadcs x9, x9, x13\nadcs x10, x10, x14\nadcs x11, x11, x15\nb.cc {l}\nadds x8, x8, #1\nsbcs x9, x9, x16\nsbcs x10, x10, xzr\nsbc x11, x11, x17\n{l}:\n{st}")
 ls=["grid_build_tz_p256:","_grid_build_tz_p256:"]+_blk("cbz x3, L_btz_done\nmovz x16, #0xffff\nmovk x16, #0xffff, lsl #16\nmovz x17, #0x0001\nmovk x17, #0xffff, lsl #32\nmovk x17, #0xffff, lsl #48\nldp x8, x9, [x1, #0]\nldp x10, x11, [x1, #16]\nldp x12, x13, [x2, #0]\nldp x14, x15, [x2, #16]\nsub x3, x3, #1\ncbnz x4, L_btz_bwd_entry\nstp x8, x9, [x0], #16\nstp x10, x11, [x0], #16\nlsr x5, x3, #4\ncbz x5, L_btz_f_tchk\nL_btz_f_u16:")
 for k in range(16):ls+=sb(f"L_bf_{k}",False)
 ls+=_blk("subs x5, x5, #1\nb.ne L_btz_f_u16\nL_btz_f_tchk:\nand x5, x3, #15\ncbz x5, L_btz_done\nL_btz_f_tail:")+sb("L_bf_t",False)+_blk("subs x5, x5, #1\nb.ne L_btz_f_tail\nb L_btz_done\nL_btz_bwd_entry:\nstp x10, x11, [x0, #16]\nstp x8, x9, [x0], #-32\nlsr x5, x3, #4\ncbz x5, L_btz_b_tchk\nL_btz_b_u16:")
 for k in range(16):ls+=sb(f"L_bb_{k}",True)
 return ls+_blk("subs x5, x5, #1\nb.ne L_btz_b_u16\nL_btz_b_tchk:\nand x5, x3, #15\ncbz x5, L_btz_done\nL_btz_b_tail:")+sb("L_bb_t",True)+_blk("subs x5, x5, #1\nb.ne L_btz_b_tail\nL_btz_done:\nret")+[""]

def _sv(op,base,rev=False):
 ps=[(19+2*i,20+2*i,base+16*i) for i in range(6)]
 return [f"  {op} x{a}, x{b}, [sp, #{o}]" for a,b,o in (reversed(ps) if rev else ps)]

def build_grid_kernels_p256_asm()->str:
 syms=("grid_pair_step_p256","grid_build_tz_p256","grid_link_tx_32","grid_route_rx_st1","grid_home_step","grid_zero_heads","grid_peer_scan","grid_chunk_epilogue")
 ls=["// Baseline ARMv8-A scalar assembly for P-256 2-stage (36,37) x-bucketed + K=7 T_z hypercube.","// Pure 64-bit integer scalar subset (x0-x17, x19-x30, sp); zero SIMD, LS64, LSE, or DC ZVA.",".text",".p2align 4"]
 for s in syms:ls+=[f".global {s}",f".global _{s}"]
 ls+=[""]+_blk("grid_pair_step_p256:\n_grid_pair_step_p256:\nsub sp, sp, #240")+_sv("stp",144)+_blk("str x0, [sp, #96]\nmovz x25, #0xffff\nmovk x25, #0xffff, lsl #16\nmovz x26, #0x0001\nmovk x26, #0xffff, lsl #32\nmovk x26, #0xffff, lsl #48\nldr x1, [x0, #0]\nstr x1, [sp, #104]\nldr x22, [x0, #8]\nadd x22, x22, #272\nldr x12, [x0, #16]\nstr x12, [sp, #112]\nldr x23, [x0, #24]\nldr x28, [x0, #32]\nldp x21, x24, [x12, #0]\nldr x27, [x12, #16]\nldr x13, [x0, #120]\ncbnz x13, L_gfwd_t1_entry")
 ls+=_gfwd("t0",False)+["  b L_gfwd_post","L_gfwd_t1_entry:"]+_gfwd("t1",True)
 ls+=_blk("L_gfwd_post:\nbl L_gfp_inv_p256\nmovz x4, #1\nmov x5, xzr\nmov x6, xzr\nmov x7, xzr\nbl L_gfp_mul_fn\nbl L_gfp_canon_eps2\nsub x22, x22, #576\nsub x23, x23, #24\nsub x28, x28, #64\nldr x12, [sp, #96]\nldr x24, [x12, #40]\nldr x29, [x12, #56]\nldr x15, [x12, #64]\nstr x15, [sp, #128]\nldr x21, [x12, #72]\nldr x27, [sp, #112]\nldr x30, [sp, #104]\nsub x30, x30, #1\nL_gbwd_loop:\nstp x0, x1, [sp, #0]\nstp x2, x3, [sp, #16]\nldp x6, x7, [x28, #16]\nldp x4, x5, [x28], #-32")
 ls+=_fpmul("L_nr_inv_i")+_bwd("m",True,False)+_blk("ldp x0, x1, [sp, #0]\nldp x2, x3, [sp, #16]\nldr x6, [x23, #16]\nldp x4, x5, [x23], #-24")+_fpmul3()+_blk("subs x30, x30, #1\nb.ne L_gbwd_loop\nldr x12, [sp, #96]\nldp x4, x5, [x12, #80]\nldp x6, x7, [x12, #96]\nbl L_gfp_mul_fn")+_bwd("e",False,True)
 ls+=_blk("ldr x12, [sp, #96]\nldr x13, [x12, #0]\nlsl x13, x13, #1\nstr x13, [x12, #48]")+_sv("ldp",144)+_blk("add sp, sp, #240\nret\nL_gfp_canon_eps2:\nadds x4, x0, #1\nsbcs x5, x1, x25\nsbcs x6, x2, xzr\nsbcs x7, x3, x26\ncsel x0, x4, x0, cs\ncsel x1, x5, x1, cs\ncsel x2, x6, x2, cs\ncsel x3, x7, x3, cs\nldr x12, [sp, #96]\nldr x13, [x12, #112]\ncbz x13, L_eps2_done\nmov x4, #-1\nsubs x0, x4, x0\nsbcs x1, x25, x1\nsbcs x2, xzr, x2\nsbc x3, x26, x3\nL_eps2_done:\nret\nL_gfp_inv_p256:\nsub sp, sp, #176\nstp x22, x30, [sp, #160]\nstp x0, x1, [sp, #0]\nstp x2, x3, [sp, #16]")
 for sn,mo,so in ((1,0,32),(1,0,64),(3,64,128),(6,128,None),(3,64,128),(15,128,96),(2,32,128),(32,0,None),(128,128,None),(32,128,None),(30,96,None),(2,0,None)):
  ls+=_blk(f"movz x22, #{sn}\nbl L_gfp_sqr_n\nldp x4, x5, [sp, #{mo}]\nldp x6, x7, [sp, #{mo+16}]\nbl L_gfp_mul_fn")
  if so is not None:ls+=[f"  stp x0, x1, [sp, #{so}]",f"  stp x2, x3, [sp, #{so+16}]"]
 ls+=["  ldp x22, x30, [sp, #160]","  add sp, sp, #176","  ret","L_gfp_sqr_n:"]+_fpsqr("L_nr_sqrn")+["  subs x22, x22, #1","  b.ne L_gfp_sqr_n","  ret","L_gfp_mul_fn:"]+_fpmul("L_nr_mulfn")+["  ret","","L_gfp_mul3x4_fn:"]+_fpmul3()+["  ret","","L_gfp_sqr_fn:"]+_fpsqr("L_nr_sqrfn")+["  ret","","L_tz_lookup_fn:"]+_tz7("L_tz_ok_fn")+["  ret",""]+_btz()
 tu=_blk("ldp x6, x7, [x0], #16\nldp x8, x9, [x0], #16\nstp x6, x7, [x1], #16\nstp x8, x9, [x1], #16")
 ls+=["grid_link_tx_32:","_grid_link_tx_32:","  lsr x5, x2, #5","  cbz x5, L_tx32_tchk","L_tx32_u32:"]+tu*32+["  subs x5, x5, #1","  b.ne L_tx32_u32","L_tx32_tchk:","  and x5, x2, #31","  cbz x5, L_tx32_done","L_tx32_tail:"]+tu+["  subs x5, x5, #1","  b.ne L_tx32_tail","L_tx32_done:","  mov x0, x2","  ret",""]
 rb=lambda dl:_blk(f"ldp x6, x7, [x0], #16\nldp x8, x9, [x0], #16\nlsr x11, x6, #27\nldr x12, [x1, x11, lsl #3]\ntbnz x12, #21, {dl}\nstp x6, x7, [x12], #16\nstp x8, x9, [x12], #16\nstr x12, [x1, x11, lsl #3]\n{dl}:")
 ls+=["grid_route_rx_st1:","_grid_route_rx_st1:","  lsr x5, x2, #5","  cbz x5, L_rx1_tchk","L_rx1_u32:"]
 for k in range(32):ls+=rb(f"L_rx1_d{k}")
 ls+=["  subs x5, x5, #1","  b.ne L_rx1_u32","L_rx1_tchk:","  and x5, x2, #31","  cbz x5, L_rx1_done","L_rx1_tail:"]+rb("L_rx1_dt")+["  subs x5, x5, #1","  b.ne L_rx1_tail","L_rx1_done:","  mov x0, x2","  ret",""]
 ls+=_blk("grid_home_step:\n_grid_home_step:\nsub sp, sp, #96")+_sv("stp",0)+_blk("ldr x1, [x0, #0]\nldr x2, [x0, #8]\nldr x21, [x0, #32]\nldr x22, [x0, #40]\ncmp x21, x22\nb.hs L_home_done\nsub x22, x22, x21\ncmp x2, x22\ncsel x2, x22, x2, hi\ncbz x2, L_home_done\nldr x19, [x0, #16]\nldr x26, [x0, #24]\nadd x20, x26, x21, lsl #5\nldr x23, [x0, #48]\nldr x24, [x0, #56]\nldr x25, [x0, #64]\nmovz x28, #0x07fc, lsl #16\nlsr x29, x2, #5\ncbz x29, L_home_tail_chk\nL_home_u32:")
 hu="ldp x4, x5, [x1], #16\nldp x6, x7, [x1], #16\nlsr x8, x7, #62\nbfi x8, x5, #2, #55\nldr x9, [x19, x8, lsl #3]\nstp x9, x7, [x20], #16\nstp x6, x4, [x20], #16\nstr x20, [x19, x8, lsl #3]\ncbz x9, {l}\nbl L_home_walk_fn\n{l}:"
 for k in range(32):ls+=_blk(hu.format(l=f"L_hu32_{k}"))
 ls+=_blk("subs x29, x29, #1\nb.ne L_home_u32\nL_home_tail_chk:\nand x29, x2, #31\ncbz x29, L_home_store\nL_home_tail:")+_blk(hu.format(l="L_htail_ok"))+_blk("subs x29, x29, #1\nb.ne L_home_tail\nL_home_store:\nsub x21, x20, x26\nlsr x21, x21, #5\nstr x21, [x0, #32]\nstr x24, [x0, #56]\nL_home_done:")+_sv("ldp",0,True)+_blk("add sp, sp, #96\nret\nL_home_walk_fn:\nlsr x13, x7, #30\nand x14, x4, x28\nmovz x3, #64\nL_home_walk:\nldp x16, x17, [x9, #-32]\neor x17, x13, x17, lsr #30\ncbnz x17, L_home_walk_cont\nldp x11, x12, [x9, #-16]\neor x11, x11, x6\nand x12, x12, x28\neor x12, x12, x14\norr x11, x11, x12\ncbz x11, L_home_walk_cont\ncmp x24, x25\nb.hs L_home_walk_cont\nadd x12, x23, x24, lsl #4\nstp x20, x9, [x12, #0]\nadd x24, x24, #1\nL_home_walk_cont:\nsubs x3, x3, #1\ncsel x9, x16, xzr, ne\ncbnz x9, L_home_walk\nret")
 ls+=["","grid_zero_heads:","_grid_zero_heads:","  lsr x2, x1, #8","  cbz x2, L_zh_tail_chk","L_zh_u256:"]+["  stp xzr, xzr, [x0], #16"]*128+_blk("subs x2, x2, #1\nb.ne L_zh_u256\nL_zh_tail_chk:\nand x2, x1, #255\ncbz x2, L_zh_done\nL_zh_tail:\nstr xzr, [x0], #8\nsubs x2, x2, #1\nb.ne L_zh_tail\nL_zh_done:\nret")
 # Counted loops, not unrolled: file-size cap is 65536 bytes. The taken path is the non-empty slot control; packet bytes stay in TX/RX.
 ls+=["","grid_peer_scan:","_grid_peer_scan:","  cbz x2, L_ps_done","L_ps_loop:","  ldr x6, [x1, x3, lsl #3]","  ldr x7, [x0, x3, lsl #3]","  cmp x6, x7","  csel x8, x6, x7, hi","  add x4, x4, x8","  add x3, x3, #1","  subs x2, x2, #1","  b.ne L_ps_loop","L_ps_done:","  mov x0, x4","  ret",""]
 ls+=["grid_chunk_epilogue:","_grid_chunk_epilogue:","  cbz x8, L_ce_done","L_ce_loop:","  ldr x5, [x0]","  str x5, [x1]","  ldr x6, [x2]","  cmp x5, x6","  csel x5, x5, x6, hi","  str x5, [x3]","  ldr x6, [x0, #8]","  str x6, [x1, #8]","  add x4, x4, #1","  str xzr, [x0]","  add x7, x7, #1","  subs x8, x8, #1","  b.ne L_ce_loop","L_ce_done:","  mov x0, x4","  ret",""]
 return "\n".join(ls)+"\n"

def ec_neg(pt,p):return None if pt is None else (pt[0],(-pt[1])%p)
def ec_add(p1,p2,p,a):
 if p1 is None:return p2
 if p2 is None:return p1
 x1,y1=p1;x2,y2=p2
 if x1==x2:
  if (y1+y2)%p==0:return None
  lm=((3*x1*x1+a)*pow(2*y1,p-2,p))%p
 else:lm=((y2-y1)*pow(x2-x1,p-2,p))%p
 x3=(lm*lm-x1-x2)%p
 return (x3,(lm*(x1-x3)-y1)%p)
def ec_mul(k,pt,p,a):
 r,ad=None,pt
 while k>0:
  if k&1:r=ec_add(r,ad,p,a)
  ad=ec_add(ad,ad,p,a);k>>=1
 return r

def smp_half(rng,c,h):
 base=(c<<192)|(h<<191)
 while True:
  x=base+rng.randrange(0,1<<191)
  rhs=(pow(x,3,P256_P)+P256_A*x+P256_B)%P256_P
  if pow(rhs,(P256_P-1)//2,P256_P)==1:
   y=pow(rhs,(P256_P+1)//4,P256_P)
   if rng.randrange(2):y=P256_P-y
   assert (y*y-rhs)%P256_P==0;return (x,y)

def brej(rng,lo,hi,cap=16):
 sp=hi-lo
 for _ in range(cap):
  w=rng.getrandbits(256)
  if w<sp:return lo+w
 return None

def to_m(v):return (v*P256_R256)%P256_P
def to_l(v,n=4):return [(v>>(64*i))&M64 for i in range(n)]
def preg(c):
 ws=[]
 for k in range(4):ws.extend(to_l((((c*(1<<(64*k)))%P256_P)<<256)//P256_P,4))
 return ws

def _bsearch_round(end_ptrs,ptr,g_cur,bits):
 lo,hi=0,g_cur
 for _ in range(bits):
  mid=(lo+hi)>>1
  if ptr<=end_ptrs[mid]:hi=mid
  else:lo=mid+1
 assert lo==hi and ptr<=end_ptrs[lo] and (lo==0 or ptr>end_ptrs[lo-1])
 return lo

def _pack_query(d1_src,home_nid,cand_idx,slot,g,u_step,sb,a_sub,sign):
 w0=(d1_src<<27)|((home_nid>>46)&((1<<27)-1))
 w1=((home_nid&((1<<46)-1))<<18)|((cand_idx>>12)&((1<<18)-1))
 w2=((cand_idx&0xFFF)<<52)|((slot&1)<<51)|((g&0x1FF)<<42)|((u_step&63)<<36)|((sb&0x1FFF)<<23)|((sign&1)<<22)
 w3=a_sub&((1<<28)-1)
 return (w0,w1,w2,w3)

def _unpack_query(pkt):
 w0,w1,w2,w3=pkt
 d1_src=w0>>27
 home_nid=((w0&((1<<27)-1))<<46)|(w1>>18)
 cand_idx=((w1&((1<<18)-1))<<12)|(w2>>52)
 return d1_src,home_nid,cand_idx,(w2>>51)&1,(w2>>42)&0x1FF,(w2>>36)&63,(w2>>23)&0x1FFF,w3&((1<<28)-1),(w2>>22)&1

class Sim:
 def __init__(self,txt):
  self.ins=[];self.lbl={}
  for rl in txt.splitlines():
   ln=rl.split("//",1)[0].strip()
   if not ln or ln.startswith("."):continue
   if ln.endswith(":"):self.lbl[ln[:-1].strip()]=len(self.ins);continue
   ps=ln.split(None,1);op=ps[0].lower()
   if op not in ALLOWED_OPCODES:raise ValueError(op)
   ops=[];d=0;cur=[]
   for ch in (ps[1] if len(ps)>1 else ""):
    if ch=="[":d+=1;cur.append(ch)
    elif ch=="]":d-=1;cur.append(ch)
    elif ch=="," and d==0:ops.append("".join(cur).strip());cur=[]
    else:cur.append(ch)
   if cur:ops.append("".join(cur).strip())
   ops=[o for o in ops if o]
   for t in ops:
    if re.search(r"\b(x18|v\d+|q\d+|d\d+|s\d+|z\d+)\b",t):raise ValueError(t)
   self.ins.append((op,ops))
 @staticmethod
 def _im(t):return int(t.lstrip("#").strip(),0)
 def run(self,ent,ri,mem,ms=2_000_000):
  RS=M64;rg={f"x{i}":0 for i in range(31)};rg["sp"]=0x7FFF_0000_0000;rg["x30"]=RS;rg.update(ri)
  fz=fc=sk=0
  gr=lambda n:0 if n=="xzr" else (rg[n]&M64)
  def sr(n,v):
   if n!="xzr":rg[n]=v&M64
  def ld(a):assert 0<=a<(1<<64) and (a&7)==0;return mem.get(a,0)&M64
  def st(a,v):assert 0<=a<(1<<64) and (a&7)==0;mem[a]=v&M64
  def pa(ae,pi=None):
   m=re.fullmatch(r"\[(\w+)\]",ae)
   if m and pi is not None:return gr(m.group(1)),m.group(1),self._im(pi)
   m=re.fullmatch(r"\[(\w+)(?:,\s*(#-?0x[0-9a-fA-F]+|#-?\d+))?\]",ae)
   if m:return (gr(m.group(1))+(self._im(m.group(2)) if m.group(2) else 0))&M64,None,0
   m=re.fullmatch(r"\[(\w+),\s*(\w+),\s*lsl\s*#(\d+)\]",ae)
   if m:return (gr(m.group(1))+(gr(m.group(2))<<int(m.group(3))))&M64,None,0
   raise ValueError(ae)
  def rs(ops,ix=2):
   if len(ops)==ix+2 and ops[ix+1].startswith("lsl"):return (gr(ops[ix])<<self._im(ops[ix+1].split()[1]))&M64
   if len(ops)==ix+2 and ops[ix+1].startswith("lsr"):return gr(ops[ix])>>self._im(ops[ix+1].split()[1])
   return self._im(ops[ix]) if ops[ix].startswith("#") else gr(ops[ix])
  def ch(c):
   c=c.lower()
   return fc==1 if c in("cs","hs") else (fc==0 if c in("cc","lo") else (fz==1 if c=="eq" else (fz==0 if c=="ne" else (fc==1 and fz==0))))
  pc,ex=self.lbl[ent],0
  while pc!=RS:
   if ex>=ms:raise RuntimeError("steps")
   op,ops=self.ins[pc];ex+=1;np=pc+1
   if op=="mul":sr(ops[0],gr(ops[1])*gr(ops[2]))
   elif op=="umulh":sr(ops[0],(gr(ops[1])*gr(ops[2]))>>64)
   elif op=="add":sr(ops[0],gr(ops[1])+rs(ops))
   elif op=="adds":r=gr(ops[1])+rs(ops);fc,fz=int(r>M64),int((r&M64)==0);sr(ops[0],r)
   elif op=="adc":sr(ops[0],gr(ops[1])+gr(ops[2])+fc)
   elif op=="adcs":r=gr(ops[1])+gr(ops[2])+fc;fc,fz=int(r>M64),int((r&M64)==0);sr(ops[0],r)
   elif op=="sub":sr(ops[0],gr(ops[1])-rs(ops))
   elif op=="subs":r=gr(ops[1])+((~rs(ops))&M64)+1;fc,fz=int(r>M64),int((r&M64)==0);sr(ops[0],r)
   elif op=="cmp":r=gr(ops[0])+((~rs(ops,1))&M64)+1;fc,fz=int(r>M64),int((r&M64)==0)
   elif op=="sbc":sr(ops[0],gr(ops[1])+((~gr(ops[2]))&M64)+fc)
   elif op=="sbcs":r=gr(ops[1])+((~gr(ops[2]))&M64)+fc;fc,fz=int(r>M64),int((r&M64)==0);sr(ops[0],r)
   elif op=="lsl":sr(ops[0],gr(ops[1])<<(self._im(ops[2]) if ops[2].startswith("#") else (gr(ops[2])&63)))
   elif op=="lsr":sr(ops[0],gr(ops[1])>>(self._im(ops[2]) if ops[2].startswith("#") else (gr(ops[2])&63)))
   elif op=="and":sr(ops[0],gr(ops[1])&rs(ops))
   elif op=="orr":sr(ops[0],gr(ops[1])|rs(ops))
   elif op=="eor":sr(ops[0],gr(ops[1])^rs(ops))
   elif op=="bfi":lb,wm=self._im(ops[2]),(1<<self._im(ops[3]))-1;sr(ops[0],(gr(ops[0])&~(wm<<lb))|((gr(ops[1])&wm)<<lb))
   elif op=="ubfx":sr(ops[0],(gr(ops[1])>>self._im(ops[2]))&((1<<self._im(ops[3]))-1))
   elif op=="extr":lb=self._im(ops[3]);sr(ops[0],((gr(ops[1])<<(64-lb))|(gr(ops[2])>>lb)) if lb else gr(ops[2]))
   elif op=="mov":sr(ops[0],self._im(ops[1]) if ops[1].startswith("#") else gr(ops[1]))
   elif op=="movz":sr(ops[0],self._im(ops[1])<<(self._im(ops[2].split()[1]) if len(ops)==3 else 0))
   elif op=="movk":sh=self._im(ops[2].split()[1]) if len(ops)==3 else 0;sr(ops[0],(gr(ops[0])&~(0xFFFF<<sh))|(self._im(ops[1])<<sh))
   elif op=="csel":sr(ops[0],gr(ops[1]) if ch(ops[3]) else gr(ops[2]))
   elif op=="ldr":
    a,b,po=pa(ops[1],ops[2] if len(ops)==3 else None);sr(ops[0],ld(a))
    if b:sr(b,gr(b)+po)
   elif op=="ldp":
    a,b,po=pa(ops[2],ops[3] if len(ops)==4 else None);sr(ops[0],ld(a));sr(ops[1],ld(a+8))
    if b:sr(b,gr(b)+po)
   elif op=="str":
    a,b,po=pa(ops[1],ops[2] if len(ops)==3 else None);st(a,gr(ops[0]))
    if b:sr(b,gr(b)+po)
   elif op=="stp":
    a,b,po=pa(ops[2],ops[3] if len(ops)==4 else None);st(a,gr(ops[0]));st(a+8,gr(ops[1]))
    if b:sr(b,gr(b)+po)
   elif op=="cbz":
    if gr(ops[0])==0:np=self.lbl[ops[1]]
   elif op=="cbnz":
    if gr(ops[0])!=0:np=self.lbl[ops[1]]
   elif op=="tbnz":
    if (gr(ops[0])>>self._im(ops[1]))&1:np=self.lbl[ops[2]]
   elif op=="b":np=self.lbl[ops[0]]
   elif op=="b.ne":
    if fz==0:np=self.lbl[ops[0]]
   elif op=="b.hs":
    if fc==1:np=self.lbl[ops[0]]
   elif op=="b.cc":
    if fc==0:np=self.lbl[ops[0]];sk+=1
   elif op=="b.cs":
    if fc==1:np=self.lbl[ops[0]];sk+=1
   elif op=="bl":rg["x30"]=np;np=self.lbl[ops[0]]
   elif op=="ret":np=rg["x30"]
   else:raise ValueError(op)
   pc=np
  return ex,rg,sk

def run_asm_and_transport_verification(seed:int):
 txt=build_grid_kernels_p256_asm();sha=hashlib.sha256(txt.encode()).hexdigest();assert sha==EXPECTED_ASM_SHA256
 sib=Path(__file__).resolve().parent/"grid_kernels_p256.s";sm=None
 if sib.exists():assert hashlib.sha256(sib.read_text(encoding="utf-8").encode()).hexdigest()==sha;sm=True
 sim=Sim(txt);rng=random.Random(seed);can=0xDEADBEEFCAFEBABE;Mc=(1<<64)-(1<<32);cb=rng.randrange(0,Mc)
 stp=ec_mul(rng.randrange(2,P256_R-1),P256_G,P256_P,P256_A)
 def rps(Gs,Xs,Yp,nt,sn,uv,sbv,ss,r1,e2,ff=False):
  m={};ca,xa,ya,da,pa_,pt,bb=0x1000_0000,0x2000_0000,0x3000_0000,0x4000_0000,0x5000_0000,0x100_0000_0000,0x400_0000_0000
  tzb=[0x1000_0000_0000+j*(1<<43) for j in range(7)];ad0={};sk_=0;xY,yY=Yp;cY=(yY*P256_RINV)%P256_P
  for Xp in Xs:
   dx=(xY-Xp[0]) if nt==0 else (Xp[0]-xY);assert 1<=dx<(1<<192)
   wc=(pow(dx,-2,P256_P)*P256_R256)%P256_P
   for wv in ([wc]+([wc+P256_P] if wc+P256_P<(1<<256) else [])):
    for j,(wb,of) in enumerate(zip(TZ_CHUNKS,TZ_OFFS)):
     ch=(wv>>of)&((1<<wb)-1);vl=(cY*ch*(1<<of))%P256_P;ad=tzb[j]+(ch<<5)
     for li,lv in enumerate(to_l(vl)):m[ad+8*li]=lv
   for Ys in (Yp,ec_neg(Yp,P256_P)):
    pt_=ec_add(Xp,Ys,P256_P,P256_A);Er=(((pt_[0]+ss)%P256_P)<<192)//P256_P
    for of in (-20,0,9):
     d0=(((Er+of)%(1<<192))>>156)&((1<<36)-1)
     if d0 not in ad0:
      ba=bb+sk_*(1<<22);ip=ba+(1<<21) if ff else ba;ad0[d0]=ip;m[pt+8*d0]=ip
      if ff:m[ip]=can
      sk_+=1
  cw=[Gs,xa,ya,da,pa_,pt,0,sn&M64,(((sn>>64)&0x1FF)<<18)|((uv&63)<<12)|((sbv>>1)&0xFFF),(sbv&1)<<29]+to_l(to_m(r1))+[e2,nt]
  for k,v in enumerate(cw):m[ca+8*k]=v
  bX=(cb<<192)|(nt<<191)
  for a,(xX,yX) in enumerate(Xs):
   lo=xX-bX;assert 0<=lo<(1<<191);Tl=(lo<<192)//P256_P;assert Tl<(1<<128);g2=preg((2*yX)%P256_P)
   ws=g2[12:16]+to_l(Tl,2)+preg((yX*yX*P256_RINV)%P256_P)+g2[0:12]+to_l(xX&((1<<192)-1),3)+[0]
   for k,w in enumerate(ws):m[xa+a*304+8*k]=w
  TY=(((ss-bX-xY)%P256_P)<<192)//P256_P;rt=[]
  for zc in range(7):rt.extend(to_l((zc*((1<<256)-P256_P))%P256_P))
  yw=to_l(xY&((1<<192)-1),3)+[0]+to_l(TY,3)+[0]+preg((yY*yY*P256_RINV)%P256_P)+tzb+[0]+rt
  for k,w in enumerate(yw):m[ya+8*k]=w
  id_, _, sk=sim.run("grid_pair_step_p256",{"x0":ca},m);iw=id_+4*sk;em=m[ca+48];bd={}
  for d0,bp in ad0.items():
   cp=m[pt+8*d0]
   if ff:assert cp==bp and m[bp]==can
   else:
    assert bp<=cp<bp+(1<<21) and (cp-bp)%32==0;cn=(cp-bp)//32
    if cn:bd[d0]=[tuple(m[bp+32*i+8*w] for w in range(4)) for i in range(cn)]
  return id_,iw,em,bd
 cwc,cdy,spk={},{},[]
 Y0,Y1=smp_half(rng,cb,1),smp_half(rng,cb,0)
 for Gs in (4,8,12):
  X0=[smp_half(rng,cb,0) for _ in range(Gs)];X1=[smp_half(rng,cb,1) for _ in range(Gs)]
  ss=brej(rng,0,P256_P);r1=brej(rng,1,P256_P);assert ss is not None and r1 is not None
  sn,uv,sbv=rng.randrange(0,1<<73),rng.randrange(0,50),rng.randrange(0,1<<13)
  id0,iw0,e0,bd0=rps(Gs,X0,Y0,0,sn,uv,sbv,ss,r1,1);id1,iw1,e1,bd1=rps(Gs,X1,Y1,1,sn,uv,sbv,ss,r1,1)
  assert e0==2*Gs and e1==2*Gs and iw1==iw0-1;cwc[Gs],cdy[Gs]=iw0,id0
  if Gs==12:
   r1b=brej(rng,1,P256_P);assert r1b is not None
   _,iwb,eb,bd0b=rps(Gs,X0,Y0,0,sn,uv,sbv,ss,r1b,0);assert eb==2*Gs and bd0b==bd0 and iwb==iw0-5
  for nt,Xs,Yp,bd in ((0,X0,Y0,bd0),(1,X1,Y1,bd1)):
   seen=set()
   for d0,pks in bd.items():
    for w0,w1,w2,w3 in pks:
     asb=(w3>>1)&((1<<28)-1);sbr=((w0&0xFFF)<<1)|((w3>>29)&1);sg=w3&1;assert sbr==sbv and asb<Gs;seen.add((asb,sg))
     pt_=ec_add(Xs[asb],ec_neg(Yp,P256_P) if sg else Yp,P256_P,P256_A);Er=(((pt_[0]+ss)%P256_P)<<192)//P256_P
     d1=w0>>27;assert (d1&0x1FF)==(w1>>55);hi=((w1&((1<<55)-1))<<2)|(w3>>62);kr=(w3>>30)&((1<<32)-1)
     g162=(d0<<126)|(d1<<89)|(hi<<32)|kr;assert g162 in (((Er-20)%(1<<192))>>30,Er>>30,((Er+9)%(1<<192))>>30)
     assert w2==(sn&M64) and ((w0>>18)&0x1FF)==(sn>>64) and ((w0>>12)&63)==uv
     if Gs==12 and nt==0:spk.append((d0,d1,hi,kr,w0,w1,w2,w3))
   assert len(seen)==2*Gs
 rps(4,X0[:4],Y0,0,sn,uv,sbv,ss,r1,1,ff=True)
 assert cwc[8]-cwc[4]==cwc[12]-cwc[8];cpi=(cwc[8]-cwc[4])//4;cpc=cwc[4]-4*cpi
 x25c,x26c=0xFFFFFFFF,0xFFFFFFFF00000001;fl4=lambda r_:sum(r_[f"x{k}"]<<(64*k) for k in range(4))
 mt={};yt=0x3000_0000;tbt=[0x1000_0000_0000+j*(1<<43) for j in range(7)]
 for j in range(7):mt[yt+192+8*j]=tbt[j]
 for zc in range(7):
  for li,lv in enumerate(to_l((zc*((1<<256)-P256_P))%P256_P)):mt[yt+256+32*zc+8*li]=lv
 rs_=4*(1<<256)-100;v7=[P256_P-10]*4+[0,0,rs_-4*(P256_P-10)];assert all(0<=v<(1<<256) for v in v7) and (sum(v7)>>256)==3
 for j,v in enumerate(v7):
  for li,lv in enumerate(to_l(v)):mt[tbt[j]+32+8*li]=lv
 lw=to_l(sum(1<<of for of in TZ_OFFS))
 _,rtz,sktz=sim.run("L_tz_lookup_fn",{"x0":lw[0],"x1":lw[1],"x2":lw[2],"x3":lw[3],"x25":x25c,"x26":x26c,"x27":yt},mt)
 assert sktz==0 and fl4(rtz)==(rs_%P256_P)
 def tbtz(cnt,sr_):
  mb={};oa,ia,sa=0x100000,0x1000,0x2000
  if sr_<=(P256_P-1)//2:df,su,iv,sta=0,sr_,0,oa
  else:df,su,iv,sta=1,P256_P-sr_,((cnt-1)*sr_)%P256_P,oa+32*(cnt-1)
  for li,lv in enumerate(to_l(iv)):mb[ia+8*li]=lv
  for li,lv in enumerate(to_l(su)):mb[sa+8*li]=lv
  irb,_,skb=sim.run("grid_build_tz_p256",{"x0":sta,"x1":ia,"x2":sa,"x3":cnt,"x4":df},mb)
  cr=(cnt-1)-skb;assert cr<=cnt//2+2
  for i in range(cnt):
   g=sum(mb[oa+32*i+8*li]<<(64*li) for li in range(4));assert 0<=g<(1<<256) and (g%P256_P)==(i*sr_)%P256_P
  return irb,cr
 bf32,cf32=tbtz(33,(P256_P-1)//2);bf48,cf48=tbtz(49,(P256_P-1)//2)
 bb32,cb32=tbtz(33,P256_P-17);bb48,cb48=tbtz(49,P256_P-17)
 ctz16=(bf48-4*cf48)-(bf32-4*cf32);assert ctz16==(bb48-4*cb48)-(bb32-4*cb32)
 txc,rxc={},{};s21=1<<22
 for n in (32,64):
  m={0x10000+8*i:0x200+i for i in range(4*n)}
  ir,r_,_=sim.run("grid_link_tx_32",{"x0":0x10000,"x1":0x20000,"x2":n},m)
  assert r_["x0"]==n and all(m[0x20000+8*i]==0x200+i for i in range(4*n));txc[n]=ir
  m={0x30000+8*d:0x1_0000_0000+d*s21 for d in range(8)}
  for i in range(n):
   for k,v in enumerate(((i&7)<<27,0,i+1,i+2)):m[0x10000+32*i+8*k]=v
  ir,r_,_=sim.run("grid_route_rx_st1",{"x0":0x10000,"x1":0x30000,"x2":n},m)
  assert r_["x0"]==n and sum((m[0x30000+8*d]-(0x1_0000_0000+d*s21))//32 for d in range(8))==n;rxc[n]=ir
 ct32,ctc=txc[64]-txc[32],txc[32]-(txc[64]-txc[32]);cr32,crc=rxc[64]-rxc[32],rxc[32]-(rxc[64]-rxc[32])
 psc,cec={},{}
 for n in (16,32):
  m={};acc=0
  for i in range(n):
   loc,rem=5+i,1+(i*3)
   m[0x10000+8*i]=loc;m[0x20000+8*i]=rem;acc+=max(loc,rem)
  ir,r_,_=sim.run("grid_peer_scan",{"x0":0x20000,"x1":0x10000,"x2":n,"x3":0,"x4":0},m)
  assert r_["x0"]==acc;psc[n]=ir
  m={0x10000:9,0x10008:4,0x30000:6}
  ir,r_,_=sim.run("grid_chunk_epilogue",{"x0":0x10000,"x1":0x20000,"x2":0x30000,"x3":0x40000,"x4":0,"x7":0,"x8":n},m)
  assert r_["x0"]==n;cec[n]=ir
 m={0x10000:9,0x10008:4,0x30000:6}
 ir,r_,_=sim.run("grid_chunk_epilogue",{"x0":0x10000,"x1":0x20000,"x2":0x30000,"x3":0x40000,"x4":0,"x7":0,"x8":1},m)
 assert r_["x0"]==1 and m[0x20000]==9 and m[0x40000]==9 and m[0x20008]==4 and m[0x10000]==0
 cps,cce=(psc[32]-psc[16])//16,(cec[32]-cec[16])//16
 assert cps==8 and cce==13
 md={0x30000:0x1_0000_0000+(1<<21)-32,0x1_0000_0000+(1<<21):can}
 for i in range(12):md[0x10000+8*i]=0
 sim.run("grid_route_rx_st1",{"x0":0x10000,"x1":0x30000,"x2":3},md)
 assert md[0x30000]==0x1_0000_0000+(1<<21) and md[0x1_0000_0000+(1<<21)]==can
 tr=0
 for d0,d1,hi,kr,w0,w1,w2,w3 in spk[:6]:
  m={0x10000+8*k:(w0,w1,w2,w3)[k] for k in range(4)};sim.run("grid_link_tx_32",{"x0":0x10000,"x1":0x20000,"x2":1},m)
  pt_,sb_=0x10_0000_0000,0x40_0000_0000;m[pt_+8*d1]=sb_;sim.run("grid_route_rx_st1",{"x0":0x20000,"x1":pt_,"x2":1},m)
  assert m[pt_+8*d1]==sb_+32 and tuple(m[sb_+8*k] for k in range(4))==(w0,w1,w2,w3);tr+=1
 assert tr==6
 def rh(pks,rm=1024,cc=64):
  m={};hc,ia,ha,ra,cb_=0x1000,0x10000,0x100000,0x200000,0x300000
  for i,pk in enumerate(pks):
   for k,v in enumerate(pk):m[ia+32*i+8*k]=v
  for k,v in enumerate((ia,len(pks),ha,ra,0,rm,cb_,0,cc)):m[hc+8*k]=v
  ir,_,_=sim.run("grid_home_step",{"x0":hc},m)
  return ir,m[hc+32],[((m[cb_+16*i]-ra)//32,(m[cb_+16*i+8]-ra)//32) for i in range(m[hc+56])]
 h32,r32,c32=rh([(0,i,i+1,0) for i in range(32)]);h64,r64,c64=rh([(0,i,i+1,0) for i in range(64)])
 assert r32==32 and r64==64 and not c32 and not c64;che,chc=h64-h32,h32-(h64-h32)
 assert rh([(0,i,i+1,0) for i in range(20)],rm=10)[1]==10
 ib=rh([(0,i,i+1,(i+1)<<30) for i in range(4)])[0]
 iw1=rh([(0,0 if i<2 else i,i+1,(i+1)<<30) for i in range(4)])[0]
 iw2=rh([(0,0 if i<3 else i,i+1,(i+1)<<30) for i in range(4)])[0]
 chst=(iw2-iw1)-(iw1-ib);chws=(iw1-ib)-chst
 _,rc,cc_=rh([(1<<18,5,10,7<<30),(1<<18,5,20,8<<30),(1<<18,5,10,7<<30),(2<<18,5,10,7<<30)])
 assert rc==4 and cc_==[(4,3),(4,1)]
 _,r70,c70=rh([(0,0,100+i,(i+1)<<30) for i in range(69)]+[(0,0,999,1<<30)]);assert r70==70 and c70==[]
 z256,_,_=sim.run("grid_zero_heads",{"x0":0x10000,"x1":256},{0x10000:99})
 z512,_,_=sim.run("grid_zero_heads",{"x0":0x10000,"x1":512},{0x10000:99});cz256=z512-z256
 def ms_(a_,b_):
  T=a_*b_;v=T&((1<<256)-1)
  for _ in range(4):v=(v+(v&M64)*P256_P)>>64
  return v+(T>>256)
 for it in range(100):
  cv=brej(rng,1,P256_P);bv=brej(rng,1,P256_P);assert cv and bv
  qe=(cv*P256_BMP)>>256;rm_=(cv<<256)-qe*P256_P
  while rm_>=P256_P:qe+=1;rm_-=P256_P
  assert qe==((cv<<256)//P256_P)
  d3=((1<<192)-1) if it==0 else rng.randrange(1,1<<192);wa=((1<<256)-1) if it==0 else rng.randrange(1,1<<256)
  S3=ms_(d3,wa);assert S3<(1<<256) and (S3%P256_P)==((d3*wa*P256_RINV)%P256_P)
  s0_,s1_=ms_(cv,wa),ms_(P256_P-cv,wa);assert (s0_+s1_) in (P256_P,2*P256_P) and ((s0_>=(1<<256))+(s1_>=(1<<256)))<=1
 # Verify Solinas L1-Fourier bound on small Solinas prime p=971=15*64+11
 ps_,Dl,q1s=971,64,15;Mcs,Ls=q1s-1,Dl//2
 f0=[abs(sum(cmath.exp(2j*math.pi*xi*x/ps_) for x in range(Ls))) for xi in range(ps_)]
 eCA=sum((Mcs if (eta*Dl)%ps_==0 else abs(cmath.sin(math.pi*Mcs*((eta*Dl)%ps_)/ps_)/cmath.sin(math.pi*((eta*Dl)%ps_)/ps_)))*sum(f0[x1]*f0[(eta-x1)%ps_] for x1 in range(ps_)) for eta in range(ps_))/(ps_*ps_)
 Hp=1.0+math.log(ps_);Rm=(q1s-1)//2;Km=((ps_-1)//2+Rm)//q1s
 ubCA=Mcs*Ls/ps_+0.5*(1+math.log(Rm))+4*(1+Hp)/q1s*(q1s+2*(q1s+1)*(1+math.log(Rm+1)))*(1+math.log(Km))
 assert eCA<ubCA
 am,bm=to_m(cv),to_m(bv);la,lb=to_l(am),to_l(bm)
 irm,rm_,skm=sim.run("L_gfp_mul_fn",{"x0":la[0],"x1":la[1],"x2":la[2],"x3":la[3],"x4":lb[0],"x5":lb[1],"x6":lb[2],"x7":lb[3],"x25":x25c,"x26":x26c},{})
 assert fl4(rm_)%P256_P==(am*bm*P256_RINV)%P256_P;cmw=irm+4*skm
 irs,rs_,sks=sim.run("L_gfp_sqr_fn",{"x0":la[0],"x1":la[1],"x2":la[2],"x3":la[3],"x25":x25c,"x26":x26c},{})
 assert fl4(rs_)%P256_P==(am*am*P256_RINV)%P256_P;csw=irs+4*sks
 iri,ri_,ski=sim.run("L_gfp_inv_p256",{"x0":la[0],"x1":la[1],"x2":la[2],"x3":la[3],"x25":x25c,"x26":x26c},{})
 assert (fl4(ri_)*am*P256_RINV)%P256_P==P256_R256;ciw=iri+4*ski
 def ra(P1,P2):
  X1,Y1,Z1=P1;X2,Y2,Z2=P2;o=[0,0,0]
  M=lambda u,v:(o.__setitem__(0,o[0]+1),(u*v)%P256_P)[1];A=lambda u,v:(o.__setitem__(2,o[2]+1),(u+v)%P256_P)[1];S=lambda u,v:(o.__setitem__(2,o[2]+1),(u-v)%P256_P)[1]
  t0=M(X1,X2);t1=M(Y1,Y2);t2=M(Z1,Z2);t3=S(M(A(X1,Y1),A(X2,Y2)),A(t0,t1));t4=S(M(A(Y1,Z1),A(Y2,Z2)),A(t1,t2));Y3=S(M(A(X1,Z1),A(X2,Z2)),A(t0,t2))
  X3=S(Y3,M(P256_B,t2));X3=A(X3,A(X3,X3));Z3=S(t1,X3);X3=A(t1,X3);t2=A(A(t2,t2),t2);Y3=S(S(M(P256_B,Y3),t2),t0);Y3=A(A(Y3,Y3),Y3)
  t0=S(A(A(t0,t0),t0),t2);t1=M(t4,Y3);t2=M(t0,Y3);return (S(M(t3,X3),t1),A(M(X3,Z3),t2),A(M(t4,Z3),M(t3,t0))),tuple(o)
 def rd_(P1):
  X1,Y1,Z1=P1;o=[0,0,0]
  M=lambda u,v:(o.__setitem__(0,o[0]+1),(u*v)%P256_P)[1];Q=lambda u:(o.__setitem__(1,o[1]+1),(u*u)%P256_P)[1];A=lambda u,v:(o.__setitem__(2,o[2]+1),(u+v)%P256_P)[1];S=lambda u,v:(o.__setitem__(2,o[2]+1),(u-v)%P256_P)[1]
  t0=Q(X1);t1=Q(Y1);t2=Q(Z1);t3=M(X1,Y1);t3=A(t3,t3);Z3=M(X1,Z1);Z3=A(Z3,Z3);Y3=S(M(P256_B,t2),Z3);Y3=A(A(Y3,Y3),Y3);X3=S(t1,Y3);Y3=M(X3,A(t1,Y3));X3=M(X3,t3)
  t2=A(t2,A(t2,t2));Z3=S(S(M(P256_B,Z3),t2),t0);Z3=A(Z3,A(Z3,Z3));t0=S(A(t0,A(t0,t0)),t2);Y3=A(Y3,M(t0,Z3));t0=M(Y1,Z1);t0=A(t0,t0);X3=S(X3,M(t0,Z3));Z3=M(t0,t1);Z3=A(Z3,Z3);Z3=A(Z3,Z3)
  return (X3,Y3,Z3),tuple(o)
 p2a=lambda P:None if P[2]==0 else ((P[0]*pow(P[2],P256_P-2,P256_P))%P256_P,(P[1]*pow(P[2],P256_P-2,P256_P))%P256_P)
 Op,Pp,nP,Qp=(0,1,0),(P256_G[0],P256_G[1],1),(P256_G[0],(-P256_G[1])%P256_P,1),(stp[0],stp[1],1)
 for Ap,Bp,w in ((Pp,Qp,ec_add(P256_G,stp,P256_P,P256_A)),(Pp,Pp,ec_add(P256_G,P256_G,P256_P,P256_A)),(Pp,nP,None),(Op,Pp,P256_G),(Pp,Op,P256_G),(Op,Op,None)):
  rp,rao=ra(Ap,Bp);assert p2a(rp)==w and rao==(14,0,29)
 for Ap,w in ((Pp,ec_add(P256_G,P256_G,P256_P,P256_A)),(Op,None)):
  rp,rdo=rd_(Ap);assert p2a(rp)==w and rdo==(10,3,21)
 def batch_add_4mode(lanes,adds):
  mds,dns,nms,prs=[],[],[],[];pwm=[0,0,0]
  for il,(Ql,Sl) in enumerate(zip(lanes,adds)):
   o=[0,0,0]
   if Sl is None:mds.append(4);dns.append(1);nms.append(0)
   elif Ql is None:mds.append(1);dns.append(1);nms.append(0)
   else:
    dxl,dyl=(Sl[0]-Ql[0])%P256_P,(Sl[1]-Ql[1])%P256_P;o[2]+=2
    if dxl==0:
     if dyl==0:mds.append(2);dns.append((2*Ql[1])%P256_P);nms.append((3*Ql[0]*Ql[0]-3)%P256_P);o[1]+=1;o[2]+=6
     else:mds.append(3);dns.append(1);nms.append(0)
    else:mds.append(0);dns.append(dxl);nms.append(dyl)
   prs.append(dns[-1] if il==0 else (prs[-1]*dns[-1])%P256_P);o[0]+=1;pwm=[max(pwm[k],o[k]) for k in range(3)]
  ipw=pow(prs[-1],P256_P-2,P256_P);out=[None]*len(lanes)
  for il in range(len(lanes)-1,-1,-1):
   id_=ipw if il==0 else (ipw*prs[il-1])%P256_P;ipw=(ipw*dns[il])%P256_P;md_,Ql,Sl=mds[il],lanes[il],adds[il]
   if md_==4:out[il]=Ql
   elif md_==1:out[il]=Sl
   elif md_==3:out[il]=None
   else:lp=(nms[il]*id_)%P256_P;x2p=(lp*lp-Ql[0]-(Ql[0] if md_==2 else Sl[0]))%P256_P;out[il]=(x2p,(lp*(Ql[0]-x2p)-Ql[1])%P256_P)
  return out,tuple(pwm)
 bl=[None,stp,ec_neg(stp,P256_P),P256_G,Y0];bo,pwm=batch_add_4mode(bl,[stp]*5)
 for Ql,gq in zip(bl,bo):assert gq==ec_add(Ql,stp,P256_P,P256_A)
 assert pwm==(1,1,8);bao=(pwm[0]+5,pwm[1]+1,pwm[2]+5)
 # Directly execute seed-and-advance comb construction (seeds [l*S]B_j, unit stride +[1]B_j for S steps -> exact bijection [0..K*S-1])
 def build_comb_seed_advance(base_pt,k_lanes,s_steps):
  tbl=[None]*(k_lanes*s_steps);lanes=[None if l==0 else ec_mul(l*s_steps,base_pt,P256_P,P256_A) for l in range(k_lanes)]
  step_vec=[base_pt]*k_lanes
  for t in range(s_steps):
   for l in range(k_lanes):tbl[l*s_steps+t]=lanes[l]
   if t+1<s_steps:lanes,_=batch_add_4mode(lanes,step_vec)
  return tbl
 xp=brej(rng,2,P256_R-2);assert xp;Qp_=ec_mul(xp,P256_G,P256_P,P256_A)
 # Build 2-digit 8-bit comb tables (K=16 lanes x S=16 steps = 256 entries each) for P and Q via exact seed-and-advance
 TP0=build_comb_seed_advance(P256_G,16,16);TP1=build_comb_seed_advance(ec_mul(256,P256_G,P256_P,P256_A),16,16)
 TQ0=build_comb_seed_advance(Qp_,16,16);TQ1=build_comb_seed_advance(ec_mul(256,Qp_,P256_P,P256_A),16,16)
 assert TP0[0] is None and TP0[1]==P256_G and TQ0[0] is None and TQ0[1]==Qp_
 for k in range(256):
  assert TP0[k]==(None if k==0 else ec_mul(k,P256_G,P256_P,P256_A)) and TQ0[k]==(None if k==0 else ec_mul(k,Qp_,P256_P,P256_A))
 # Evaluate [u]P+[v]Q strictly from constructed comb tables via 4-mode batch affine addition (incl. zero-digit case)
 u_vec=[rng.randrange(1,1<<16),0x0042,0x3700,rng.randrange(1,1<<16)];v_vec=[rng.randrange(1,1<<16),0x1900,0x0055,0]
 acc=[TP0[u&255] for u in u_vec]
 for addv in ([TP1[u>>8] for u in u_vec],[TQ0[v&255] for v in v_vec],[TQ1[v>>8] for v in v_vec]):acc,_=batch_add_4mode(acc,addv)
 for u_,v_,got in zip(u_vec,v_vec,acc):assert got==ec_add(ec_mul(u_,P256_G,P256_P,P256_A),ec_mul(v_,Qp_,P256_P,P256_A),P256_P,P256_A)
 # Verify 7-add complete RCB verification [x]P==Q (including forced zero 32-bit digit!)
 x_zero_dig=xp&~(0xFFFFFFFF<<64);Q_zd=ec_mul(x_zero_dig,P256_G,P256_P,P256_A);rcb=None
 for j in range(8):
  xj=(x_zero_dig>>(32*j))&0xFFFFFFFF;pj=ec_mul(xj<<(32*j),P256_G,P256_P,P256_A) if xj else None
  pj=(0,1,0) if pj is None else (pj[0],pj[1],1);rcb=pj if rcb is None else ra(rcb,pj)[0]
 assert p2a(rcb)==Q_zd
 # Verify round_end_ptr[0..511] 9-step binary-search epoch recovery + full Query pack/unpack + disjoint 4-stage Q0/Q1+R0/R0/R1 + scalar recovery
 rp_base=0x2000_0000;end_ptrs=[0]*512;cur_p=rp_base;rec_truth=[]
 for g_i in range(512):
  cnt_g=0 if g_i in (1,17,255) else (3 if g_i in (0,511) else 1)
  for _ in range(cnt_g):cur_p+=32;rec_truth.append((cur_p,g_i))
  end_ptrs[g_i]=cur_p
 for rp_i,g_exp in (rec_truth[0],rec_truth[2],rec_truth[3],rec_truth[-4],rec_truth[-1]):assert _bsearch_round(end_ptrs,rp_i,511,9)==g_exp
 g_old,u_old,sb_old,a_old,sg_old=0,17,42,12345,1;g_new,u_new,sb_new,a_new,sg_new=511,33,7,67890,0
 qd,rd=rng.randrange(0,1<<73),rng.randrange(0,1<<73);q1=qd&((1<<37)-1);r0,r1_=rd>>37,rd&((1<<37)-1)
 qp1=_pack_query(q1,rd,777,0,g_old,u_old,sb_old,a_old,sg_old);qp2=_pack_query(q1,rd^1,778,1,g_new,u_new,sb_new,a_new,sg_new)
 mq={};pA,pB,bA,bB,tF=0x10_0000_0000,0x20_0000_0000,0x40_0000_0000,0x80_0000_0000,0x10000
 def hop(src,dp,sl,db,n):
  mq[dp+8*sl]=db;sim.run("grid_link_tx_32",{"x0":src,"x1":tF,"x2":n},mq);sim.run("grid_route_rx_st1",{"x0":tF,"x1":dp,"x2":n},mq)
  assert mq[dp+8*sl]==db+32*n
 for k in range(4):mq[bA+8*k]=qp1[k]
 hop(bA,pB,q1,bB,1);got_q=tuple(mq[bB+8*k] for k in range(4));assert got_q==qp1
 assert _unpack_query(got_q)==(q1,rd,777,0,g_old,u_old,sb_old,a_old,sg_old)
 # Stage Q1 send from buf_B + simultaneous streaming R0 append into freed buf_A with local (x_scalars, y_scalars) lookup
 so=q1^1
 for k in range(4):mq[bB+0x2000+8*k]=qp2[k]
 mq[pB+8*so],mq[pA+8*r0]=bB+0x2020,bA+0x4000;sim.run("grid_link_tx_32",{"x0":bB,"x1":tF+0x1000,"x2":1},mq)
 dq1,hn1,ci1,sl1,gq1,uq1,sbq1,aq1,sgq1=_unpack_query(tuple(mq[tF+0x1000+8*k] for k in range(4)))
 y_idx_q=50*gq1+uq1;x_idx_q=(sbq1<<28)|aq1;assert y_idx_q==17 and x_idx_q==(42<<28)|12345
 ux1,vx1,uy1,vy1=rng.randrange(1,P256_R),rng.randrange(1,P256_R),rng.randrange(1,P256_R),rng.randrange(1,P256_R)
 u_lf1=(ux1-uy1)%P256_R if sgq1 else (ux1+uy1)%P256_R;v_lf1=(vx1-vy1)%P256_R if sgq1 else (vx1+vy1)%P256_R
 rpk=[((r1_<<27)|(ci1&((1<<25)-1))<<2|sb_,sl1,u_lf1&M64,v_lf1&M64) for sb_ in range(4)]
 for rp in rpk:
  pw=mq[pA+8*r0];assert (pw&(1<<21))==0
  for k in range(4):mq[pw+8*k]=rp[k]
  mq[pA+8*r0]=pw+32
 assert mq[pB+8*so]==bB+0x2020 and tuple(mq[bB+0x2000+8*k] for k in range(4))==qp2
 hop(bA+0x4000,pB,r1_,bB+0x8000,4);assert [tuple(mq[bB+0x8000+32*sb_+8*k] for k in range(4)) for sb_ in range(4)]==rpk
 v2=rng.randrange(1,P256_R);u2n=(-u_lf1-(v_lf1+v2)*xp)%P256_R
 assert ((-(u_lf1+u2n))*pow((v_lf1+v2)%P256_R,P256_R-2,P256_R))%P256_R==xp
 return {
  "asm_sha256":sha,"sibling_file_matched":sm,"static_instruction_count":len(sim.ins),"baseline_armv8a_scalar_only":True,
  "clean_pair_ir_wc":cwc,"clean_pair_ir_dyn":cdy,"c_pair_per_incidence_wc":cpi,"c_pair_const_per_y_wc":cpc,
  "c_tz_base_per16":ctz16,"tz_carry_path_verified":True,"c_tx32_per32":ct32,"c_tx32_const":ctc,"c_peer_scan":cps,"c_chunk_epilogue":cce,
  "c_rx_st1_per32":cr32,"c_rx_st1_const":crc,"c_home_empty_per32":che,"c_home_const":chc,
  "c_home_walk_setup":chws,"c_home_walk_step":chst,"c_zero_per_256":cz256,"c_mul_fn_wc":cmw,"c_sqr_fn_wc":csw,"c_inv_p256_wc":ciw,
  "rcb_add_ops":list(rao),"rcb_dbl_ops":list(rdo),"batch_add_ops_wc":list(bao),
  "solinas_l1_small_prime_check":{"p":ps_,"exact_CA":round(eCA,4),"closed_form_ub":round(ubCA,4),"verified":True},
  "comb_seed_advance_verified":True,"round_epoch_recovery_verified":True,
  "dual_half_xbucket_verified":True,"blinding_invariance_verified":True,"all_stage_tbnz_drops_verified":True,
  "end_to_end_2stage_trace_count":tr,"home_162bit_filter_verified":True,"chain_cap_truncation_verified":True,
  "comb_rcb_and_4stage_qr_verified":True,"barrett_7limb_and_carry_identities_verified":True,"prod_recovery_verified":True,"bit_exact_p256_match":True,
 }

def _ip(n):
 if n<2:return False
 d=2
 while d*d<=n:
  if n%d==0:return False
  d+=1
 return True

def _scurve(p):
 a=(p-3)%p
 for b in range(1,200):
  if (4*a*a*a+27*b*b)%p==0:continue
  pts=[]
  for x in range(p):
   rhs=(x*x*x+a*x+b)%p
   if rhs==0:pts.append((x,0))
   elif pow(rhs,(p-1)//2,p)==1:y=pow(rhs,(p+1)//4,p);pts.extend(((x,y),(x,p-y)))
  if _ip(len(pts)+1):return p,a,b,len(pts)+1,pts[0]
 raise RuntimeError("curve")

def run_small_curve_hypercube_trials(seed:int,num_trials:int):
 p,a,_,r,Gp=_scurve(10007);rng=random.Random(seed+5);Nn,Mb,Gx,Rg,Lg,SC=16,4,2,4,2,128;Lt=Rg*Lg;bw=p//Mb;hw=bw//2
 suc=wr=tr=cc=dr=dxe=xrr=0
 def route2(in_pkts):
  nonlocal dr
  o0=[[[] for _ in range(4)] for _ in range(Nn)]
  for u in range(Nn):
   for pk in in_pkts[u]:
    b_=o0[u][pk[0]&3]
    if len(b_)<SC:b_.append(pk)
    else:dr+=1
  o1=[[[] for _ in range(4)] for _ in range(Nn)]
  for u in range(Nn):
   for d0 in range(4):
    pr=(u&~3)|d0
    for pk in o0[u][d0]:
     b_=o1[pr][(pk[0]>>2)&3]
     if len(b_)<SC:b_.append(pk)
     else:dr+=1
  out=[[] for _ in range(Nn)]
  for u in range(Nn):
   for d1 in range(4):
    hn=(u&3)|(d1<<2)
    for pk in o1[u][d1]:assert hn==pk[0];out[hn].append(pk)
  return out
 for _ in range(num_trials):
  xt=rng.randrange(0,r);Q=ec_mul(xt,Gp,p,a);rec=None
  if Q is None:rec=0
  elif Q==Gp:rec=1
  elif Q==ec_neg(Gp,p):rec=r-1
  else:
   bk=[[[] for _ in range(2)] for _ in range(Mb)]
   while any(len(bk[c][h])<2*(Gx+Lt) for c in range(Mb) for h in range(2)):
    u,v=rng.randrange(0,r),rng.randrange(0,r);pt=ec_add(ec_mul(u,Gp,p,a),ec_mul(v,Q,p,a),p,a)
    if pt is None:
     if v:
      cd=((-u)*pow(v,r-2,r))%r
      if ec_mul(cd,Gp,p,a)==Q:rec=cd;break
     continue
    c=pt[0]//bw
    if c<Mb:
     lo=pt[0]-c*bw;h=0 if lo<hw else (1 if lo<2*hw else -1)
     if h>=0 and len(bk[c][h])<2*(Gx+Lt):bk[c][h].append((pt,u,v))
   if rec is None:
    nx,ny=[[] for _ in range(Nn)],[[] for _ in range(Nn)]
    for c in range(Mb):
     for h in range(2):
      for sub in range(2):
       nid=(c<<2)|(h<<1)|sub;bs=sub*(Gx+Lt);nx[nid]=bk[c][h][bs:bs+Gx];ny[nid^2]=bk[c][h][bs+Gx:bs+Gx+Lt]
    # Production-faithful home state: ZERO scalars in home table! Append-only rec_pool + round_end_rec[0..3]
    rpool=[[] for _ in range(Nn)];ht=[{} for _ in range(Nn)];rend=[[0]*Rg for _ in range(Nn)]
    def rr():
     nonlocal tr,cc,dxe,xrr
     for g in range(Rg):
      tr+=1;leaf_in=[[] for _ in range(Nn)]
      for nid in range(Nn):
       for us in range(Lg):
        Yp,_,_=ny[nid][Lg*g+us]
        for a_i,(Xp,_,_) in enumerate(nx[nid]):
         if Xp[0]==Yp[0]:dxe+=1;continue
         for sg,Ys in ((0,Yp),(1,ec_neg(Yp,p))):
          lx=ec_add(Xp,Ys,p,a)[0];leaf_in[nid].append((lx&15,lx,nid,us,a_i,sg))
      arrived=route2(leaf_in);cands=[[] for _ in range(Nn)]
      for hn in range(Nn):
       for _,lx,sn,us,ai,sg in arrived[hn]:
        ridx=len(rpool[hn]);rpool[hn].append((sn,us,ai,sg));b_=ht[hn].setdefault(lx,[])
        for oidx in b_:
         if rpool[hn][oidx][0]!=sn:cands[hn].append((ridx,oidx))
        b_.append(ridx)
       rend[hn][g]=len(rpool[hn])
      # 4-stage resolution: binary-search round_end_rec -> Q0/Q1 to src -> local scalar lookup (Lg*gq+us) -> R0/R1 to home
      q_in=[[] for _ in range(Nn)]
      for hn in range(Nn):
       for cid,(rnew,rold) in enumerate(cands[hn]):
        g_old=_bsearch_round(rend[hn],rold+1,g,2)
        sn_n,us_n,ai_n,sg_n=rpool[hn][rnew];sn_o,us_o,ai_o,sg_o=rpool[hn][rold]
        q_in[hn].append((sn_n,hn,cid,0,g,us_n,ai_n,sg_n));q_in[hn].append((sn_o,hn,cid,1,g_old,us_o,ai_o,sg_o))
      q_arr=route2(q_in);r_in=[[] for _ in range(Nn)]
      for src in range(Nn):
       for _,hn,cid,sl,gq,us,ai,sg in q_arr[src]:
        _,ux,vx=nx[src][ai];_,uy,vy=ny[src][Lg*gq+us]
        ul=(ux-uy)%r if sg else (ux+uy)%r;vl=(vx-vy)%r if sg else (vx+vy)%r
        r_in[src].append((hn,cid,sl,gq,ul,vl))
      r_arr=route2(r_in)
      for hn in range(Nn):
       by_c={}
       for _,cid,sl,gq,ul,vl in r_arr[hn]:by_c.setdefault(cid,{})[sl]=(gq,ul,vl)
       for cid,mp in by_c.items():
        if 0 in mp and 1 in mp:
         cc+=1;(g0,u0,v0),(g1,u1,v1)=mp[0],mp[1]
         for nc,dc in ((u1-u0,v0-v1),(-(u1+u0),v1+v0)):
          dc%=r
          if dc:
           cd=(nc*pow(dc,r-2,r))%r
           if ec_mul(cd,Gp,p,a)==Q:
            if g0!=g1:xrr+=1
            return cd
     return None
    rec=rr()
  if rec is not None:
   if rec==xt:suc+=1
   else:wr+=1
 assert dxe==0 and xrr>0
 return {"curve_p":p,"curve_r":r,"topology":"2-stage radix-(4,4) dual-half x-bucketed hypercube (R=4, L_grp=2) with round_end_rec Q0/Q1/R0/R1 resolution (16 nodes)","trials":num_trials,"successes":suc,"opened_success_rate":suc/num_trials,"avg_rounds_of_4":tr/num_trials,"cross_node_cands_checked":cc,"cross_round_recoveries":xrr,"capacity_drops":dr,"dx_exceptions":dxe,"wrong_recoveries":wr}

def _enu(zn,zd,sb=64,tm=40):
 S=1<<sb;zi=(zn*S)//zd
 if zi==0:return S
 dn=tr=S
 for k in range(1,tm):
  tr=(tr*zi)//(k*S)
  if tr==0:break
  dn+=tr
 return (S*S+dn-1)//dn

def _enl(z,sb=320):
 k,zc=0,z
 while zc>1:zc/=2;k+=1
 S=1<<sb;rs=F(_enu(zc.numerator,zc.denominator,sb,56),S)
 for _ in range(k):rs=rs*rs;rs=F((rs.numerator*S+rs.denominator-1)//rs.denominator,S)
 return rs

def _c6(x):n=math.ceil(x*10**6);f=F(n,10**6);assert float(f)>x+1e-12;return f,f"{n/10**6:.6f}"
def _f6(x):n=math.floor(x*10**6);assert n/10**6<=x;return f"{n/10**6:.6f}"

def compute_exact_unconditional_grid_ledger(am:dict):
 p,r,C=P256_P,P256_R,1000;Nn=1<<73;Mc=(1<<64)-(1<<32);Na=512*Mc;assert Mc*(1<<192)<p and Na<Nn
 G=1<<41;Bi=1<<28;Ns=G//Bi;Rg=512;Lg=50;HB=57;RM=1<<57;CC=64;CP=1<<29;TR=16;CK=16384
 SB=(36,37);SR=tuple(1<<b for b in SB);SC=(1<<16,1<<16);Lt=Rg*Lg;assert sum(SB)==73 and Lg<64 and Ns==(1<<13)
 lnr,lnm=2*G*Lg,2*G*Lt;dN,Nm=Na*lnr,Na*lnm;tb=Nn*(1<<HB)
 Q1f,Df=(1<<64)-(1<<32)+1,(1<<96)-1;assert p==Q1f*(1<<192)+Df and Q1f==Mc+1
 M0=(1<<36)-16;Q1b,Db=divmod(p,1<<220);assert Q1b==M0 and M0*(1<<28)==Mc and Db<(1<<193)
 Shl=((1<<191)*(r-1))//p-534*(1<<128);Shu=((1<<191)*(r-1))//p+1+534*(1<<128)
 Npu=(r*Mc*(1<<382))//(p*p)+1+6*18_100_000*(1<<128);pbu=F(Npu,Mc*Shl*Shl);assert pbu*(r-1)<F(1000001,1000000)
 Nfu=(r*M0*(1<<382))//(p*p)+1+6*12_000_000*(1<<128);pfu=F(Nfu,M0*Shl*Shl);assert pfu*(r-1)<F(1005,1000)
 gb,lb_=30,162;bpu=60*(p//(1<<gb)+1)+60*(1<<lb_);eg=F(61,1<<gb);assert F(bpu,r-1)<eg
 gml=F(1,1)-bpu*pbu;spg=F(Na*Na,2)*(gml*gml)/(r-1)-F(Na,2*Shl);llo=2*lnm*lnm*spg
 spe=F(Na*Na,2*(r-1))-F(Na,2*Shl);lel=2*lnm*lnm*spe;lem=lel*F((Na-2)*(Na-3),Na*(Na-1))
 lhi=F(Na*Na,1)*(lnm*lnm)*pbu;assert llo<lel<lhi
 b1=4*lhi*lhi/Na;b2_disj=F(2*Na*Na,Shl)*(lnm**4)*pbu
 b2_fresh=lhi*F(8*(G+Lt)*lnm,Shl);b2_sign=F(2*Na*Na*(lnm*lnm),Shl*Shl)
 ecs=b1+b1+b2_disj+b2_fresh+b2_sign
 assert b2_disj==F(Na*Na,2)*(lnm**4)*F(4,Shl)*pbu and ecs<F(8086,10**23)
 Gm=1<<26;Gg=G+Lt+Gm;ml=F(Nn*Gg*Shl,256*r);ds=ml-F(G+Lt,1);assert ds>F(1<<25,1)
 dsu=Na*_enl((ds*ds)/(2*ml))
 ms0=F(4*Gg*(1<<28)*2*Shu,r-1);ts0=F(SC[0],1)-ms0;ms1=F(4*(1<<36)*Gg*Shu,256*(r-1));ts1=F(SC[1],1)-ms1
 dsr=Nn*(SR[0]*_enl((ts0*ts0/2)/(4*ms0+4*ts0/3))+SR[1]*_enl((ts1*ts1/2)/(4*ms1+4*ts1/3)))
 rpm=F((1<<256)-(r-1),1<<256);assert rpm<F(1,1<<31);tdr=Nn*(2*Gg+Rg*Lg*Ns)+1
 dgl=dsu+dsr+tdr*(rpm**TR)+F(Nn*Gg,r*r);assert dgl<F(1,1<<200)
 ptz=F((6*(1<<224)*Shu)//p+1+9*178*178*(1<<128),Shl);assert ptz<F(1,1<<29)
 W0=(((1<<(192-36))+29)*p)//(1<<192)+1;p0d=F((2*W0*Shu)//p+1+6*178*178*(1<<128),Shl)
 Wh=(((1<<(192-73))+29)*p)//(1<<192)+1;Nhu=(Wh*(r-1))//p+1+534*(1<<128)
 phd=F((2*Wh*Shu)//p+1+6*178*178*(1<<128),Shl);Ml=2*Lg;MYh=F(2*G,1)*phd
 mu0=lnr*p0d;mu1=F(M0,1)*lnr*Nhu*pfu;t0=F(SC[0],1)-mu0-F(4*Lg,1);t1=F(SC[1],1)-2*mu1-F(4*Lg,1)
 e0=(t0*t0/2)/(Ml*mu0+Ml*t0/3);e1y=(mu1*mu1/2)/(MYh*mu1+MYh*mu1/3);e1x=(t1*t1/2)/(Ml*2*mu1+Ml*t1/3)
 drt=2*_enl(e0)+2*(_enl(e1y)+_enl(e1x))
 mh=Nm*Nhu*pbu;thy=F(1,50)*mh;ehy=(thy*thy/2)/(MYh*mh+MYh*thy/3)
 eh=F(RM,1)-F(51,50)*mh-F(4*Lt,1);Mlt=2*Lt;ehx=(eh*eh/2)/(Mlt*F(51,50)*mh+Mlt*eh/3);dhm=_enl(ehy)+_enl(ehx)
 Wb=(((1<<(192-130))+29)*p)//(1<<192)+1;q1b=F(2*Wb,Shl);mbf=Nm*(2*Wb*pbu)
 ch18=(F(2718281829,10**9)*mbf/18)**18
 fwa=Na*G*2*Lt*Lt*(2*Wb*pbu)*q1b+Na*G*Lt*F((2*Wb)**2,Mc*Shl*Shl);fk4=(mbf/24)*((F(lnm,1)*q1b)**3)
 wwa=2*(G*2*Lt*Lt*q1b*q1b+G*Lt*F((2*Wb)**2,Shl*Shl));wk4=2*((F(lnm,1)*q1b)**4)/24;wsy=2*((F(2*G,1)*q1b)**2)/2;wsx=2*(F(2*Lt,1)*q1b)
 dch=ch18+fwa+fk4+wwa+wk4+wsy+wsx
 Wl=(((1<<gb)+29)*p)//(1<<192)+1;plm=pbu*(2*Wl);phm=pbu*Nhu;ph2=F((4*Wh*Shu)//p+1+6*178*178*(1<<128),Shl)
 mcf=Nm*dN*phm*plm;pls=F(2*Wl,Shl)
 s_code=4+2*(2*Lt*Nm*plm+2*Lg*dN*plm+2*G*Nm*plm+2*G*dN*plm+lnr*lnm*pls+4*Lg)
 s_proved=5+2*Lg*Nm*plm+4*G*Nm*plm+2*Lt*dN*plm+2*G*dN*plm+lnr*lnm*pls+(2*(G+Lt))**2*pls*pls+8*Lg
 assert s_proved<=s_code
 vcf=mcf*s_code
 ewh=4*(Nm+dN)*plm+4*(G+Lt)*(Nm+dN)*ph2*plm+4*(G+Lt)*(2*G+2*Lt+4)*pls
 ecd=F(CP,1)-mcf-F(1<<20,1)-4;dcd=vcf/(ecd*ecd)+ewh/F(1<<20,1)
 dq,dr_=8,32;ewr=4*(Nm+dN)*plm+4*(G+Lt)*(Nm+dN)*p0d*plm+4*(G+Lt)*(2*G+2*Lt+4)*pls;qwf,rwf=2*ewh,8*ewr
 drd=2*((2*F(1<<37,Na)*mcf+qwf)/(SC[0]-dq)+(2*F(1<<36,Na)*mcf+qwf)/(SC[1]-dq)+(8*F(1<<37,Na)*mcf+rwf)/(SC[0]-dr_)+(8*F(1<<36,Na)*mcf+rwf)/(SC[1]-dr_))
 assert drd<F(2988,10**10) and dhm<F(9364,10**100) and dch<F(1493,10**11) and drt<F(281,10**98) and ptz<F(1398,10**12) and dcd<F(1647,10**12) and fk4<F(1481,10**11) and ch18<F(5143,10**15)
 dp_=drt+dhm+dch+dcd+drd+F(6,r);db_=ecs+lhi*dp_+dgl;dba=ecs+lhi*(eg+dp_)+dgl;S64=1<<64
 dbi=(db_.numerator*S64+db_.denominator-1)//db_.denominator;dbai=(dba.numerator*S64+dba.denominator-1)//dba.denominator
 ecsi=(ecs.numerator*S64+ecs.denominator-1)//ecs.denominator;dbau=F(dbai,S64)
 prl=F(S64-_enu(llo.numerator,llo.denominator)-dbi,S64);assert prl>F(9998,10000)
 tgt=F(390001,1000000);req=tgt*S64/prl;Kg=req.numerator//req.denominator
 if F(Kg,S64)*prl<tgt:Kg+=1
 assert F(Kg,S64)*prl>=tgt and F(Kg-1,S64)*prl<tgt;pg=F(Kg,S64);pol=pg*prl
 bos=F(dN,1)*tb*(pbu*pbu)*(F(Wb*Wb*(r-1)*(r-1),p*p)+9*Wb);slo=(2*G+2*Lt)*F(tb*2*Wb*Wb,p*Shl)
 Eei=Eri_=Erii=0;Ene=F(0);ln_,ldr=lem.numerator,lem.denominator*Rg*Rg
 for g in range(Rg):
  if g==0:pm2=prg=S64
  else:eb=_enu(ln_*g*g,ldr);pm2=min(S64,eb+ecsi);prg=min(S64,eb+dbai)
  Eei+=pm2;Eri_+=prg;Erii+=(g+1)*pm2;og=F(g+1,1)*bos;Ene+=(og*F(pm2,S64)+dbau) if og<1 else F(pm2+dbai,S64)
 Ee,Er,Eri=F(Eei,S64),F(Eri_,S64),F(Erii,S64)
 cpi,cpc=am["c_pair_per_incidence_wc"],am["c_pair_const_per_y_wc"];irsw=cpc+Bi*cpi
 ctb=F(am["c_tz_base_per16"],16);tze=sum(1<<w for w in TZ_CHUNKS);itz=(ctb+2)*tze+7*2000;iyo=20_000
 iyb=Ns*(irsw-8*(Bi-1))+itz+iyo;iyw=Ns*irsw+itz+iyo;assert F(2*((1<<256)-p),p-1)<F(1,1<<30)
 icb=Na*Lg*iyb;icw=Na*Lg*iyw;Ecb=Na*Lg*Ns*(Bi-1)*((F(2,1)+F(1,1<<28)+4*ptz)*Ee+8*Rg*dbau)
 ctx,crx,che,chws,chst,czh=F(am["c_tx32_per32"],32),F(am["c_rx_st1_per32"],32),F(am["c_home_empty_per32"],32),am["c_home_walk_setup"],am["c_home_walk_step"],F(am["c_zero_per_256"],256)
 rpi=ctx+crx+ctx;srd=sum(SR);Cpr,Cce,Cpt,Bb=am["c_peer_scan"],am["c_chunk_epilogue"],100,73*2*16
 irc=Nn*srd*Cpr+F(2*len(SB)*dN,CK)*Cce+Nn*len(SB)*Bb;ird=dN*rpi+irc
 ihb=dN*che+Nn*SR[-1]*Cpt;iwu=dN*chws;iws=dN*(chst*bos+11*dN*plm)
 Cm,Cs,Ci,Ca,Cb=am["c_mul_fn_wc"],am["c_sqr_fn_wc"],am["c_inv_p256_wc"],24,300
 rm_,rs_,ra_=am["rcb_add_ops"];dm_,ds_,da_=am["rcb_dbl_ops"];pm_,ps_,pa_=am["batch_add_ops_wc"]
 Crd=dm_*Cm+ds_*Cs+da_*Ca+150;Cra=rm_*Cm+rs_*Cs+ra_*Ca+250;Csh=256*(Crd+Cra);Kb=1024
 Cba=pm_*Cm+ps_*Cs+pa_*Ca+(Ci+Kb-1)//Kb+200
 IS1=16*(1<<32)*Cba+16*(Kb+1)*Csh+100_000_000
 Ccp=2*TR*32+15*Cba+500;Cxt=Cs+Cm+Ca+9*Cb+250
 IS2r=4*Gg*(rpi+5)+srd*Cpr+F(2*2*4*Gg,CK)*Cce+2*Bb;IS2s=4*Lt*12+(1+(4*Lt+CK-1)//CK)*Cce+Bb
 IS2=Gg*Ccp+G*Cxt+IS2r+IS2s+2_000_000;isn=IS1+IS2+1_000_000;is_all=Nn*isn
 Cir=512*400+1200;Cec=7*Cra+Ci+2000;Ccu=200+500+1000+204+2*(Cir+Cec)+10*rpi+F(40,CK)*Cce
 ircr=2*(Nn*srd*Cpr+Nn*SR[-1]*Cpt+Nn*len(SB)*Bb)+Nn*16
 Ewb=Rg*dbau*dN*CC*(chst+11);Ecdb=Rg*dbau*Nn*CP*Ccu;Esl=Rg*dN*(chws+chst+11)*slo
 ibr=Nn*Bb+ircr+(Nm*dN*plm)*Ccu;ifr=icb+ird+ihb+ibr;ihz=Nn*((1<<HB)*czh+256);ipr=ihz+is_all
 Eir=ipr+Er*ifr+Ecb+Ene*iwu+Eri*iws+Esl+Ewb+Ecdb+Ccu
 Eit=F(64*Nn,1)+pg*Eir;Eitc=(Eit.numerator+Eit.denominator-1)//Eit.denominator
 irw=ipr+Rg*(icw+ird+ihb+iwu+Nn*Bb+ircr)+Nm*CC*(chst+11)+Rg*Nn*CP*Ccu+Ccu
 Wt,Wr,Ww,Wp=F(Eitc,C),Eir/C,irw/C,ipr/C
 ppb=2*SR[1]*(SC[1]*64)
 mpn=(1<<(HB+3))+RM*32+ppb+G*368+tze*32+16*(1<<32)*64+2*SR[1]*8+CP*144+(256<<30);assert mpn<(1<<63);pbc=Nn*mpn
 tf,td=_c6(math.log2(float(Wt)));_,od=_c6(math.log2(float(Wr)));_,wd=_c6(math.log2(float(Ww)));_,pd=_c6(math.log2(float(Wp)))
 _,mnd=_c6(math.log2(float(mpn)));_,mcd=_c6(math.log2(float(pbc)))
 assert 2.0**float(mnd)>float(mpn) and 2.0**float(mcd)>float(pbc) and 2.0**float(od)>float(Wr) and 2.0**float(wd)>float(Ww) and 2.0**float(pd)>float(Wp)
 return {
  "N_nodes":Nn,"N_active":Na,"M_c":Mc,"G":G,"B_inv":Bi,"N_sub":Ns,"R_grp":Rg,"L_grp":Lg,"HB":HB,"STAGE_BITS":list(SB),
  "STAGE_RADICES":list(SR),"SLOT_CAP":SC[0],"CHUNK":CK,"REC_MAX":RM,"CHAIN_CAP":CC,"CAND_CAP":CP,"T_REJ":TR,"TZ_CHUNKS":list(TZ_CHUNKS),"N_max":Nm,
  "p_bar_ratio_ub":float(pbu*(r-1)),"p_fiber_ratio_ub":float(pfu*(r-1)),"p_tz_carry_ub":float(ptz),
  "lam_lo_float":float(llo),"lam_exact_lo_float":float(lel),"lam_hi_float":float(lhi),"eps_cs_float":float(ecs),
  "stage_bernstein_exponents":[round(float(e0),2),round(float(e1y),2),round(float(e1x),2)],
  "delta_route_float":float(drt),"delta_home_float":float(dhm),"delta_chain_float":float(dch),"delta_cand_float":float(dcd),
  "delta_res_drop_float":float(drd),"delta_global_float":float(dgl),"delta_bad_float":float(F(dbi,S64)),"delta_bad_all_float":float(dbau),
  "p_run_lb_floor":_f6(float(prl)),"K_gate":Kg,"p_gate_float":float(pg),"p_overall_lb_floor":_f6(float(pol)),"E_rounds_float":float(Er),
  "ir_sub_wc":irsw,"inst_tz_build_y_float":float(itz),"I_S1":IS1,"I_S2":int(IS2),"inst_setup_per_node":int(isn),
  "C_cand_unit_float":float(Ccu),"route_insts_per_leaf":float(ird/dN),"walk_insts_per_leaf":float((Ene*iwu+Eri*iws)/(Er*dN)),
  "preproc_insts_per_leaf":float(ipr/(Er*dN)),"eff_insts_per_leaf_open":float(Eir/(Er*dN)),
  "E_inst_total_ceil":Eitc,"W_total_expected_float":float(Wt),"time_log2_exact_float":math.log2(float(Wt)),
  "time_log2_claim_numerator":str(tf.numerator),"time_log2_claim_denominator":str(tf.denominator),"time_log2_claim_decimal":td,
  "opened_run_E_log2_upper":od,"per_run_worst_log2_upper":wd,"preprocessing_log2_upper":pd,"mem_per_node_bytes":mpn,
  "mem_per_node_log2_upper":mnd,"memory_cluster_log2_upper":mcd,"success_ge_0_39":pol>=F(39,100),
 }

def main():
 raw="" if sys.stdin.isatty() else sys.stdin.read().strip()
 ps=json.loads(raw) if raw else {}
 sd,nt=int(ps.get("seed",20261202)),int(ps.get("small_grid_trials",40))
 ar=run_asm_and_transport_verification(sd);gr=run_small_curve_hypercube_trials(sd,nt);lr=compute_exact_unconditional_grid_ledger(ar)
 fl=("bit_exact_p256_match","baseline_armv8a_scalar_only","comb_seed_advance_verified","round_epoch_recovery_verified","dual_half_xbucket_verified","blinding_invariance_verified","all_stage_tbnz_drops_verified","tz_carry_path_verified","home_162bit_filter_verified","chain_cap_truncation_verified","comb_rcb_and_4stage_qr_verified","barrett_7limb_and_carry_identities_verified","prod_recovery_verified")
 out={"asm_and_transport":ar,"small_curve_hypercube":gr,"unconditional_ledger":lr,"all_checks":bool(all(ar[k] for k in fl) and ar["solinas_l1_small_prime_check"]["verified"] and ar["end_to_end_2stage_trace_count"]==6 and gr["wrong_recoveries"]==0 and gr["dx_exceptions"]==0 and gr["cross_round_recoveries"]>0 and lr["success_ge_0_39"])}
 print(json.dumps(out,indent=2))

if __name__=="__main__":main()
