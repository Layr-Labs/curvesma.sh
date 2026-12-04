#!/usr/bin/env python3
"""Self-contained verification, ARMv8-A scalar simulator, and unconditional Chen-Stein + Bernstein + 3-limb y_Y pool + (1/4+2^-30)-carry ledger for grid-linlabel-v13."""
from __future__ import annotations
import hashlib
import json
import math
import random
import re
import sys
from fractions import Fraction as F
from pathlib import Path
P256_P=0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
P256_R=0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
P256_A=(P256_P-3)%P256_P
P256_B=0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
P256_GX=0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
P256_GY=0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
P256_G=(P256_GX,P256_GY)
P256_R256=(1<<256)%P256_P
P256_RINV=pow(1<<256,-1,P256_P)
P256_BARRETT_MP=(1<<512)//P256_P
MASK64=(1<<64)-1
EXPECTED_ASM_SHA256="ed2efebe43ec47484a9e8a76481363fe8c8aa070e981dc81157cffb929603ac1"
ALLOWED_OPCODES=frozenset({
 "mul","umulh","add","adds","adc","adcs","sub","subs","sbc","sbcs",
 "lsl","lsr","and","orr","eor","bfi","ubfx","extr","mov","movz","movk","cmp",
 "csel","csinv","ldr","ldp","str","stp","cbz","cbnz","tbnz",
 "b","b.ne","b.hs","b.cc","b.cs","bl","ret",
})
def _blk(s:str)->list[str]:
 return [x if x.endswith(":") or x.startswith((".","//"," ")) else "    "+x for x in s.splitlines() if x]
def _mul_rows(a0,rows,b0,b1,b2,b3):
 out = _blk(f"""
mul x8, {a0}, {b0}
mul x9, {a0}, {b1}
mul x10, {a0}, {b2}
mul x11, {a0}, {b3}
umulh x16, {a0}, {b0}
umulh x17, {a0}, {b1}
umulh x19, {a0}, {b2}
umulh x12, {a0}, {b3}
adds x9, x9, x16
adcs x10, x10, x17
adcs x11, x11, x19
adc x12, x12, xzr""")
 for rx,dst in rows:
  out += _blk(f"""
mul x16, {rx}, {b0}
mul x17, {rx}, {b1}
mul x19, {rx}, {b2}
mul x20, {rx}, {b3}
adds {dst[0]}, {dst[0]}, x16
adcs {dst[1]}, {dst[1]}, x17
adcs {dst[2]}, {dst[2]}, x19
adcs {dst[3]}, {dst[3]}, x20
adc {dst[4]}, xzr, xzr
umulh x16, {rx}, {b0}
umulh x17, {rx}, {b1}
umulh x19, {rx}, {b2}
umulh x20, {rx}, {b3}
adds {dst[1]}, {dst[1]}, x16
adcs {dst[2]}, {dst[2]}, x17
adcs {dst[3]}, {dst[3]}, x19
adc {dst[4]}, {dst[4]}, x20""")
 return out
def _mul_4x4():
 return _mul_rows("x0",[
  ("x1",("x9","x10","x11","x12","x13")),
  ("x2",("x10","x11","x12","x13","x14")),
  ("x3",("x11","x12","x13","x14","x15")),
 ],"x4","x5","x6","x7")
def _mul_3x4():
 return _mul_rows("x4",[
  ("x5",("x9","x10","x11","x12","x13")),
  ("x6",("x10","x11","x12","x13","x14")),
 ],"x0","x1","x2","x3")
def _sqr_4x4():
 return _blk("""
mul x9, x0, x1
mul x10, x0, x2
mul x11, x0, x3
umulh x16, x0, x1
umulh x17, x0, x2
umulh x12, x0, x3
adds x10, x10, x16
adcs x11, x11, x17
adc x12, x12, xzr
mul x16, x1, x2
mul x17, x1, x3
mul x13, x2, x3
adds x11, x11, x16
adcs x12, x12, x17
adcs x13, x13, xzr
adc x14, xzr, xzr
umulh x16, x1, x2
umulh x17, x1, x3
umulh x19, x2, x3
adds x12, x12, x16
adcs x13, x13, x17
adc x14, x14, x19
adds x9, x9, x9
adcs x10, x10, x10
adcs x11, x11, x11
adcs x12, x12, x12
adcs x13, x13, x13
adcs x14, x14, x14
adc x15, xzr, xzr
mul x8, x0, x0
umulh x16, x0, x0
mul x17, x1, x1
umulh x19, x1, x1
mul x20, x2, x2
umulh x6, x2, x2
mul x4, x3, x3
umulh x5, x3, x3
adds x9, x9, x16
adcs x10, x10, x17
adcs x11, x11, x19
adcs x12, x12, x20
adcs x13, x13, x6
adcs x14, x14, x4
adc x15, x15, x5""")
def _mont_red_extr_core():
 return _blk("""
adds x9, x9, x8, lsl #32
extr x16, x9, x8, #32
adcs x10, x10, x16
extr x17, x10, x9, #32
adcs x11, x11, x17
adcs x19, x8, x9
adcs x20, x9, x10
adcs x0, x10, xzr
adc x1, xzr, xzr
subs x11, x11, x8, lsl #32
sbcs x19, x19, x16
sbcs x20, x20, x17
sbcs x0, x0, xzr
sbc x1, x1, xzr
adds x11, x11, x8
extr x2, x11, x10, #32
lsr x3, x11, #32
adcs x19, x19, x2
adcs x20, x20, x3
adcs x0, x0, x11
adc x1, x1, x11
subs x16, x0, x2
sbc x17, x1, x3""")
def _mont_red_27_bcc(lbl:str):
 return _mont_red_extr_core() + _blk(f"""
adds x0, x19, x12
adcs x1, x20, x13
adcs x2, x16, x14
adcs x3, x17, x15
b.cc {lbl}
adds x0, x0, #1
sbcs x1, x1, x25
sbcs x2, x2, xzr
sbc x3, x3, x26
{lbl}:""")
def _mont_red_27_7limb():
 return _mont_red_extr_core() + _blk("""
adds x0, x19, x12
adcs x1, x20, x13
adcs x2, x16, x14
adc x3, x17, xzr""")
def _fp_sub_bcs(dst,a,b,lbl:str):
 return _blk(f"""
subs {dst[0]}, {a[0]}, {b[0]}
sbcs {dst[1]}, {a[1]}, {b[1]}
sbcs {dst[2]}, {a[2]}, {b[2]}
sbcs {dst[3]}, {a[3]}, {b[3]}
b.cs {lbl}
subs {dst[0]}, {dst[0]}, #1
adcs {dst[1]}, {dst[1]}, x25
adcs {dst[2]}, {dst[2]}, xzr
adc {dst[3]}, {dst[3]}, x26
{lbl}:""")
def _fp_mul_256(lbl:str):
 return _mul_4x4()+_mont_red_27_bcc(lbl)
def _fp_mul_3x4_256():
 return _mul_3x4()+_mont_red_27_7limb()
def _fp_sqr_256(lbl:str):
 return _sqr_4x4()+_mont_red_27_bcc(lbl)
def _lab_acc(k:int,uk:str,a0:str,a1:str,a2:str):
 out = _blk(f"""
umulh x8, {uk}, x4
mul x9, {uk}, x5
umulh x10, {uk}, x5
mul x11, {uk}, x6
umulh x12, {uk}, x6
mul x13, {uk}, x7""")
 if k==0:
  return out + _blk(f"""
adds {a0}, x8, x9
adcs {a1}, x10, x11
adc {a2}, x12, x13""")
 return out + _blk(f"""
adds {a0}, {a0}, x8
adcs {a1}, {a1}, x10
adc {a2}, {a2}, x12
adds {a0}, {a0}, x9
adcs {a1}, {a1}, x11
adc {a2}, {a2}, x13""")
def _lab_fused_inline(u_regs,acc_regs,ptr_y,off_y:int,ptr_x,off_x:int):
 a0,a1,a2=acc_regs
 out=[]
 for k,uk in enumerate(u_regs):
  oy,ox=off_y+32*k,off_x+32*k
  out += _blk(f"""
ldp x4, x5, [{ptr_y}, #{oy}]
ldp x6, x7, [{ptr_y}, #{oy + 16}]
ldp x8, x9, [{ptr_x}, #{ox}]
ldp x10, x11, [{ptr_x}, #{ox + 16}]
adds x4, x4, x8
adcs x5, x5, x9
adcs x6, x6, x10
adc x7, x7, x11""") + _lab_acc(k, uk, a0, a1, a2)
 return out
def _lab_single_xtable_inline(u_regs,acc_regs,ptr_x:str,post_dec:bool):
 a0,a1,a2=acc_regs
 out=[]
 for k,uk in enumerate(u_regs):
  if k < 3:
   off=192+32*k
   lds=[f"    ldp x4, x5, [{ptr_x}, #{off}]",f"    ldp x6, x7, [{ptr_x}, #{off + 16}]"]
  else:
   ld_lo=f"    ldp x4, x5, [{ptr_x}], #-320" if post_dec else f"    ldp x4, x5, [{ptr_x}, #0]"
   lds=[f"    ldp x6, x7, [{ptr_x}, #16]",ld_lo]
  out+=lds+_lab_acc(k,uk,a0,a1,a2)
 return out
def _emit_leaf_32_tbnz(l_regs,sign_bit:int,drop_lbl:str):
 l0,l1,l2=l_regs
 sg=f"\n    orr {l0}, {l0}, #0x100" if sign_bit==1 else ""
 return _blk(f"""
lsr x4, {l2}, #39
orr {l2}, x19, {l2}, lsl #25
bfi {l0}, x20, #0, #27{sg}
ldr x6, [x24, x4, lsl #3]
tbnz x6, #25, {drop_lbl}
stp {l2}, {l1}, [x6], #16
stp x29, {l0}, [x6], #16
str x6, [x24, x4, lsl #3]
{drop_lbl}:""")
def _bwd_label_body(tag:str,include_a_shift:bool,use_calls:bool):
 out=["    bl L_gfp_sqr_fn"] if use_calls else _fp_sqr_256(f"L_nr_sqr_{tag}")
 out+=_lab_fused_inline(("x0","x1","x2","x3"),("x14","x15","x16"),"x27",64,"x22",64)
 out += _blk("""
ldp x4, x5, [x22, #32]
ldr x6, [x22, #48]
adds x14, x14, x4
adcs x15, x15, x5
adc x16, x16, x6
ldp x4, x5, [x27, #32]
ldr x6, [x27, #48]
adds x14, x14, x4
adcs x15, x15, x5
adc x16, x16, x6
stp x14, x15, [sp, #32]
str x16, [sp, #48]
ldp x4, x5, [x27, #192]
ldr x6, [x27, #208]""")
 out+=["    bl L_gfp_mul3x4_fn"] if use_calls else _fp_mul_3x4_256()
 out+=_lab_single_xtable_inline(("x0","x1","x2","x3"),("x14","x15","x16"),"x22",post_dec=include_a_shift)
 out += _blk("""
ldp x11, x12, [sp, #32]
ldr x13, [sp, #48]
subs x0, x11, x14
sbcs x1, x12, x15
sbc x2, x13, x16
adds x8, x11, x14
adcs x9, x12, x15
adc x10, x13, x16
ldr x19, [sp, #128]""")
 if include_a_shift:
  if use_calls:
   out.append("    ldr x30, [sp, #56]")
  out += _blk("""
lsr x4, x30, #18
orr x19, x19, x4, lsl #15
orr x20, x21, x30, lsl #9""")
 else:
  out.append("    mov x20, x21")
 out+=_emit_leaf_32_tbnz(("x0","x1","x2"),0,f"L_dp_{tag}")
 out+=_emit_leaf_32_tbnz(("x8","x9","x10"),1,f"L_dm_{tag}")
 return out
def _gfwd_pass(sfx:str,is_neg:bool):
 lhs,rhs=(("x8","x9","x10","x11"),("x21","x24","x27","x29")) if is_neg else (("x21","x24","x27","x29"),("x8","x9","x10","x11"))
 out = _blk("""
ldp x8, x9, [x22], #320
ldp x10, x11, [x22, #-304]""") + _fp_sub_bcs(("x0", "x1", "x2", "x3"), lhs, rhs, f"L_fsub0_{sfx}")
 out += _blk(f"""
stp x0, x1, [x23], #16
stp x2, x3, [x23], #16
ldr x12, [sp, #96]
ldp x4, x5, [x12, #96]
ldp x6, x7, [x12, #112]
bl L_gfp_mul_fn
stp x0, x1, [x28], #16
stp x2, x3, [x28], #16
ldr x30, [sp, #104]
sub x30, x30, #1
L_gfwd_loop_{sfx}:
ldp x8, x9, [x22], #320
ldp x10, x11, [x22, #-304]""") + _fp_sub_bcs(("x4", "x5", "x6", "x7"), lhs, rhs, f"L_fsub_{sfx}")
 out += _blk("""
stp x4, x5, [x23], #16
stp x6, x7, [x23], #16""") + _fp_mul_256(f"L_nr_fwd_{sfx}")
 out += _blk(f"""
stp x0, x1, [x28], #16
stp x2, x3, [x28], #16
subs x30, x30, #1
b.ne L_gfwd_loop_{sfx}""")
 return out
def _emit_link_tx_32():
 unit = _blk("""
ldp x6, x7, [x0], #16
ldp x8, x9, [x0], #16
stp x6, x7, [x1], #16
stp x8, x9, [x1], #16""")
 return (["grid_link_tx_32:","_grid_link_tx_32:","    lsr x5, x2, #4","    cbz x5, L_tx32_tchk","L_tx32_u16:"]
   + unit*16
   + ["    subs x5, x5, #1","    b.ne L_tx32_u16","L_tx32_tchk:","    and x5, x2, #15",
               "    cbz x5, L_tx32_done","L_tx32_tail:"]
   + unit
   + ["    subs x5, x5, #1","    b.ne L_tx32_tail","L_tx32_done:","    mov x0, x2","    ret",""])
def _emit_route_rx_32(name:str,is_st2:bool):
 ext="    lsr x11, x7, #40" if is_st2 else "    lsr x11, x6, #39"
 sbit=26 if is_st2 else 25
 def body(dlbl:str):
  return _blk(f"""
ldp x6, x7, [x0], #16
ldp x8, x9, [x0], #16
{ext}
ldr x12, [x1, x11, lsl #3]
tbnz x12, #{sbit}, {dlbl}
stp x6, x7, [x12], #16
stp x8, x9, [x12], #16
str x12, [x1, x11, lsl #3]
{dlbl}:""")
 lines=[f"{name}:",f"_{name}:","    lsr x5, x2, #4",f"    cbz x5, L_{name}_tchk",f"L_{name}_u16:"]
 for k in range(16):
  lines+=body(f"L_{name}_d{k}")
 lines+=["    subs x5, x5, #1",f"    b.ne L_{name}_u16",f"L_{name}_tchk:","    and x5, x2, #15",
              f"    cbz x5, L_{name}_done",f"L_{name}_tail:"]
 lines+=body(f"L_{name}_dt")
 lines+=["    subs x5, x5, #1",f"    b.ne L_{name}_tail",f"L_{name}_done:","    mov x0, x2","    ret",""]
 return lines
def _sv(op:str,base:int,rev:bool=False)->list[str]:
 ps=[(19+2*i,20+2*i,base+16*i) for i in range(6)]
 return [f"    {op} x{a}, x{b}, [sp, #{o}]" for a,b,o in (reversed(ps) if rev else ps)]
def _bwd_prep()->list[str]:
 return _blk("""
sub x22, x22, #288
sub x23, x23, #32
sub x28, x28, #64
ldr x12, [sp, #96]
ldr x24, [x12, #48]
ldr x29, [x12, #64]
ldr x15, [x12, #72]
str x15, [sp, #128]
ldr x21, [x12, #80]
ldr x27, [sp, #112]
ldr x30, [sp, #104]
sub x30, x30, #1""")
def build_grid_kernels_p256_asm()->str:
 syms=[
  "grid_pair_step_p256","grid_link_tx_32","grid_route_rx_st1",
  "grid_route_rx_st2","grid_home_step","grid_zero_heads",
 ]
 lines=[
  "// Baseline ARMv8-A scalar assembly for P-256 3-stage 32B hypercube (extr MontRed, 3-limb y_Y).",
  "// Pure 64-bit integer scalar subset (x0-x17, x19-x30, sp); zero SIMD, LS64, LSE, or DC ZVA.",
  ".text",".p2align 4",
 ]
 for s in syms:
  lines+=[f".global {s}",f".global _{s}"]
 lines += [""] + _blk("""
grid_pair_step_p256:
_grid_pair_step_p256:
sub sp, sp, #240""") + _sv("stp", 144)
 lines += _blk("""
str x0, [sp, #96]
str xzr, [x0, #56]
str xzr, [x0, #88]
movz x25, #0xffff
movk x25, #0xffff, lsl #16
movz x26, #0x0001
movk x26, #0xffff, lsl #32
movk x26, #0xffff, lsl #48
ldr x1, [x0, #0]
str x1, [sp, #104]
ldr x22, [x0, #8]
ldr x12, [x0, #16]
str x12, [sp, #112]
ldr x23, [x0, #24]
ldr x28, [x0, #32]
ldp x21, x24, [x12, #0]
ldp x27, x29, [x12, #16]
ldr x13, [x0, #136]
cbnz x13, L_gfwd_neg_entry""")
 lines+=_gfwd_pass("p",False)+["    b L_gfwd_post","L_gfwd_neg_entry:"]+_gfwd_pass("n",True)
 lines += _blk("""
L_gfwd_post:
orr x12, x0, x1
orr x13, x2, x3
orr x12, x12, x13
cbz x12, L_exc_rerun
add x12, x0, #1
eor x13, x1, x25
orr x12, x12, x13
orr x12, x12, x2
eor x13, x3, x26
orr x12, x12, x13
cbz x12, L_exc_rerun
bl L_gfp_inv_p256
bl L_gfp_canon_eps2""") + _bwd_prep()
 lines += _blk("""
L_gbwd_loop:
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]
ldp x4, x5, [x28], #-32
ldp x6, x7, [x28, #48]""")
 lines+=_fp_mul_256("L_nr_inv_i")+_bwd_label_body("m",include_a_shift=True,use_calls=False)
 lines += _blk("""
ldp x0, x1, [sp, #0]
ldp x2, x3, [sp, #16]
ldp x4, x5, [x23], #-32
ldp x6, x7, [x23, #48]""")
 lines+=_fp_mul_256("L_nr_inv_n")
 lines += _blk("""
subs x30, x30, #1
b.ne L_gbwd_loop
ldr x12, [sp, #96]
ldp x4, x5, [x12, #96]
ldp x6, x7, [x12, #112]
bl L_gfp_mul_fn""") + _bwd_label_body("e", include_a_shift=False, use_calls=True)
 lines += _blk("""
L_gbwd_done:
ldr x12, [sp, #96]
ldr x13, [x12, #0]
ldr x14, [x12, #88]
sub x13, x13, x14
lsl x13, x13, #1
str x13, [x12, #56]""") + _sv("ldp", 144)
 lines += _blk("""
add sp, sp, #240
ret
L_exc_rerun:
ldr x12, [sp, #96]
ldr x22, [x12, #8]
ldr x23, [x12, #24]
ldr x28, [x12, #32]
ldp x8, x9, [x22], #320
ldp x10, x11, [x22, #-304]""") + _fp_sub_bcs(("x0", "x1", "x2", "x3"), ("x21", "x24", "x27", "x29"), ("x8", "x9", "x10", "x11"), "L_esub0_ok")
 lines += _blk("""
orr x12, x0, x1
orr x13, x2, x3
orr x12, x12, x13
cbz x12, L_gfwd0_exc
L_gfwd0_res:
stp x0, x1, [x23], #16
stp x2, x3, [x23], #16
stp x0, x1, [x28], #16
stp x2, x3, [x28], #16
ldr x30, [sp, #104]
sub x30, x30, #1
L_efwd_loop:
ldp x8, x9, [x22], #320
ldp x10, x11, [x22, #-304]""") + _fp_sub_bcs(("x4", "x5", "x6", "x7"), ("x21", "x24", "x27", "x29"), ("x8", "x9", "x10", "x11"), "L_esub_ok")
 lines += _blk("""
orr x12, x4, x5
orr x13, x6, x7
orr x12, x12, x13
cbz x12, L_gfwd_exc
L_gfwd_res:
stp x4, x5, [x23], #16
stp x6, x7, [x23], #16
str x30, [sp, #56]
bl L_gfp_mul_fn
ldr x30, [sp, #56]
stp x0, x1, [x28], #16
stp x2, x3, [x28], #16
subs x30, x30, #1
b.ne L_efwd_loop
bl L_gfp_inv_p256""") + _bwd_prep()
 lines += _blk("""
L_gbwd_exc_loop:
str x30, [sp, #56]
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]
ldp x4, x5, [x28], #-32
ldp x6, x7, [x28, #48]
bl L_gfp_mul_fn
ldr x30, [sp, #56]
ldr x12, [sp, #96]
ldr x13, [x12, #40]
ldr x16, [x13, x30, lsl #3]
cbnz x16, L_gbwd_exc_skip""") + _bwd_label_body("x", include_a_shift=True, use_calls=True)
 lines += _blk("""
b L_gbwd_exc_next
L_gbwd_exc_skip:
str xzr, [x13, x30, lsl #3]
sub x22, x22, #320
L_gbwd_exc_next:
ldp x0, x1, [sp, #0]
ldp x2, x3, [sp, #16]
ldp x4, x5, [x23], #-32
ldp x6, x7, [x23, #48]
bl L_gfp_mul_fn
ldr x30, [sp, #56]
subs x30, x30, #1
b.ne L_gbwd_exc_loop
ldr x12, [sp, #96]
ldr x13, [x12, #40]
ldr x16, [x13, #0]
cbz x16, L_gbwd_exc0_emit
str xzr, [x13, #0]
b L_gbwd_done
L_gbwd_exc0_emit:""") + _bwd_label_body("x0", include_a_shift=False, use_calls=True)
 for lbl,idx_s,regs,ret_l in [
  ("L_gfwd0_exc","    movz x12, #1\n    str x12, [x14, #0]",("x0","x1","x2","x3"),"L_gfwd0_res"),
  ("L_gfwd_exc","    ldr x15, [sp, #104]\n    sub x15, x15, x30\n    movz x12, #1\n    str x12, [x14, x15, lsl #3]",("x4","x5","x6","x7"),"L_gfwd_res"),
 ]:
  if lbl=="L_gfwd0_exc":
   lines.append("    b L_gbwd_done")
  lines += _blk(f"""
{lbl}:
ldr x13, [sp, #96]
ldr x14, [x13, #40]
{idx_s}
ldr x15, [x13, #88]
add x15, x15, #1
str x15, [x13, #88]
movz {regs[0]}, #1
movz {regs[1]}, #0xffff, lsl #32
movk {regs[1]}, #0xffff, lsl #48
mov {regs[2]}, #-1
movz {regs[3]}, #0xfffe
movk {regs[3]}, #0xffff, lsl #16
b {ret_l}""")
 lines += _blk("""
L_gfp_canon_eps2:
adds x4, x0, #1
sbcs x5, x1, x25
sbcs x6, x2, xzr
sbcs x7, x3, x26
csel x0, x4, x0, cs
csel x1, x5, x1, cs
csel x2, x6, x2, cs
csel x3, x7, x3, cs
ldr x12, [sp, #96]
ldr x13, [x12, #128]
cbz x13, L_eps2_done
mov x4, #-1
subs x0, x4, x0
sbcs x1, x25, x1
sbcs x2, xzr, x2
sbc x3, x26, x3
L_eps2_done:
ret
L_gfp_inv_p256:
sub sp, sp, #176
stp x22, x30, [sp, #160]
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]""")
 for sq_n,mul_off,save_off in [
  (1,0,32),(1,0,64),(3,64,128),(6,128,None),(3,64,128),
  (15,128,96),(2,32,128),(32,0,None),(128,128,None),
  (32,128,None),(30,96,None),(2,0,None),
 ]:
  lines += _blk(f"""
movz x22, #{sq_n}
bl L_gfp_sqr_n
ldp x4, x5, [sp, #{mul_off}]
ldp x6, x7, [sp, #{mul_off + 16}]
bl L_gfp_mul_fn""")
  if save_off is not None:
   lines+=[f"    stp x0, x1, [sp, #{save_off}]",f"    stp x2, x3, [sp, #{save_off + 16}]"]
 lines+=["    ldp x22, x30, [sp, #160]","    add sp, sp, #176","    ret","L_gfp_sqr_n:"]
 lines+=_fp_sqr_256("L_nr_sqrn")
 lines+=["    subs x22, x22, #1","    b.ne L_gfp_sqr_n","    ret","L_gfp_mul_fn:"]
 lines+=_fp_mul_256("L_nr_mulfn")
 lines+=["    ret","","L_gfp_mul3x4_fn:"]
 lines+=_fp_mul_3x4_256()
 lines+=["    ret","","L_gfp_sqr_fn:"]
 lines+=_fp_sqr_256("L_nr_sqrfn")
 lines+=["    ret",""]
 lines+=_emit_link_tx_32()+_emit_route_rx_32("grid_route_rx_st1",False)+_emit_route_rx_32("grid_route_rx_st2",True)
 lines += _blk("""
grid_home_step:
_grid_home_step:
sub sp, sp, #96""") + _sv("stp", 0)
 lines += _blk("""
ldr x1, [x0, #0]
ldr x2, [x0, #8]
ldr x21, [x0, #32]
ldr x22, [x0, #40]
cmp x21, x22
b.hs L_home_done
sub x22, x22, x21
cmp x2, x22
csel x2, x22, x2, hi
cbz x2, L_home_done
ldr x19, [x0, #16]
ldr x26, [x0, #24]
add x20, x26, x21, lsl #5
ldr x23, [x0, #48]
ldr x24, [x0, #56]
ldr x25, [x0, #64]
movz x28, #0x7fe0
lsr x29, x2, #4
cbz x29, L_home_tail_chk
L_home_u16:""")
 h_unit = """
ldp x4, x5, [x1], #16
ldp x6, x7, [x1], #16
lsr x8, x7, #48
bfi x8, x5, #16, #40
ldr x9, [x19, x8, lsl #3]
stp x9, x7, [x20], #16
stp x6, x4, [x20], #16
add x21, x21, #1
str x21, [x19, x8, lsl #3]
cbz x9, {lbl}
bl L_home_walk_fn
{lbl}:"""
 for k in range(16):
  lines+=_blk(h_unit.format(lbl=f"L_hu16_{k}"))
 lines += _blk("""
subs x29, x29, #1
b.ne L_home_u16
L_home_tail_chk:
and x29, x2, #15
cbz x29, L_home_store
L_home_tail:""") + _blk(h_unit.format(lbl="L_htail_ok"))
 lines += _blk("""
subs x29, x29, #1
b.ne L_home_tail
L_home_store:
str x21, [x0, #32]
str x24, [x0, #56]
L_home_done:""") + _sv("ldp", 0, True)
 lines += _blk("""
add sp, sp, #96
ret
L_home_walk_fn:
lsr x13, x7, #27
and x14, x4, x28
movz x3, #64
L_home_walk:
sub x15, x9, #1
add x15, x26, x15, lsl #5
ldp x16, x17, [x15, #0]
eor x17, x13, x17, lsr #27
cbnz x17, L_home_walk_cont
ldp x11, x12, [x15, #16]
eor x10, x12, x4
ubfx x10, x10, #25, #14
cbnz x10, L_home_walk_cont
eor x11, x11, x6
and x12, x12, x28
eor x12, x12, x14
orr x11, x11, x12
cbz x11, L_home_walk_cont
cmp x24, x25
b.hs L_home_walk_cont
add x12, x23, x24, lsl #4
stp x21, x9, [x12, #0]
add x24, x24, #1
L_home_walk_cont:
subs x3, x3, #1
csel x9, x16, xzr, ne
cbnz x9, L_home_walk
ret""")
 lines+=["","grid_zero_heads:","_grid_zero_heads:","    lsr x2, x1, #6","    cbz x2, L_zh_tail_chk","L_zh_u64:"]
 lines+=["    stp xzr, xzr, [x0], #16"]*32
 lines += _blk("""
subs x2, x2, #1
b.ne L_zh_u64
L_zh_tail_chk:
and x2, x1, #63
cbz x2, L_zh_done
L_zh_tail:
str xzr, [x0], #8
subs x2, x2, #1
b.ne L_zh_tail
L_zh_done:
ret""")
 return "\n".join(lines)+"\n"
def ec_neg(pt,p):return None if pt is None else (pt[0],(-pt[1])%p)
def ec_add(pt1,pt2,p,a):
 if pt1 is None:return pt2
 if pt2 is None:return pt1
 x1,y1=pt1;x2,y2=pt2
 if x1==x2:
  if (y1+y2)%p==0:return None
  lam=((3*x1*x1+a)*pow(2*y1,p-2,p))%p
 else:lam=((y2-y1)*pow(x2-x1,p-2,p))%p
 x3=(lam*lam-x1-x2)%p
 return (x3,(lam*(x1-x3)-y1)%p)
def ec_mul(k,pt,p,a):
 res,addend=None,pt
 while k > 0:
  if k&1:res=ec_add(res,addend,p,a)
  addend=ec_add(addend,addend,p,a);k >>= 1
 return res
def ec_shamir_mul(u,v,P_pt,Q_pt,PQ_pt,p,a,bits):
 res=None
 for bit in range(bits-1,-1,-1):
  res=ec_add(res,res,p,a)
  ub,vb=(u>>bit)&1,(v>>bit)&1
  if ub and vb:res=ec_add(res,PQ_pt,p,a)
  elif ub:res=ec_add(res,P_pt,p,a)
  elif vb:res=ec_add(res,Q_pt,p,a)
 return res
def _poly_mul(a,b,p):
 r=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%p
 while len(r) > 1 and r[-1]==0:r.pop()
 return r
def _poly_mod(a,m,p):
 a,dm,inv=list(a),len(m)-1,pow(m[-1],p-2,p)
 while len(a)-1>=dm:
  c=a.pop()
  if c:
   c=(c*inv)%p
   sh=len(a)-dm
   for i in range(dm):a[sh+i]=(a[sh+i]-c*m[i])%p
 while len(a) > 1 and a[-1]==0:a.pop()
 return a or [0]
def _poly_gcd(a,b,p):
 while b!=[0]:a,b=b,_poly_mod(a,b,p)
 inv=pow(a[-1],p-2,p)
 return [(c*inv)%p for c in a]
def _poly_powmod(base,exp,m,p):
 res,b=[1],_poly_mod(base,m,p)
 while exp > 0:
  if exp&1:res=_poly_mod(_poly_mul(res,b,p),m,p)
  b=_poly_mod(_poly_mul(b,b,p),m,p)
  exp >>= 1
 return res
def sample_p256_pt_3limb_y(rng:random.Random):
 p=P256_P
 while True:
  y=rng.randrange(1,1<<192)
  f=[(P256_B-y*y)%p,P256_A,0,1]
  xp=_poly_powmod([0,1],p,f,p)
  if len(xp) < 2:
   xp.extend([0]*(2-len(xp)))
  xp[1]=(xp[1]-1)%p
  while len(xp) > 1 and xp[-1]==0:
   xp.pop()
  if xp==[0]:
   continue
  g=_poly_gcd(f,xp,p)
  if len(g)==2:
   x=(-g[0])%p
   assert (y*y-(x*x*x+P256_A*x+P256_B))%p==0
   return (x,y)
def bounded_rej_sample(rng:random.Random,lo:int,hi_excl:int,cap:int=16)->int|None:
 span=hi_excl-lo
 for _ in range(cap):
  w=rng.getrandbits(256)
  if w < span:
   return lo+w
 return None
def to_mont_p256(v:int)->int:
 return (v*P256_R256)%P256_P
def to_limbs(v:int,n:int=4)->list[int]:
 return [(v>>(64*i))&MASK64 for i in range(n)]
def precomp_g_p256(coeff:int)->list[int]:
 ws=[]
 for k in range(4):
  g=(((coeff*(1<<(64*k)))%P256_P)<<256)//P256_P
  ws.extend(to_limbs(g,4))
 return ws
class ScalarAArch64Sim:
 def __init__(self,asm_text:str):
  self.insns:list[tuple[str,list[str]]]=[]
  self.labels:dict[str,int]={}
  self._parse(asm_text)
 @staticmethod
 def _split_operands(rest:str)->list[str]:
  ops,depth,cur=[],0,[]
  for ch in rest:
   if ch=="[":depth+=1;cur.append(ch)
   elif ch=="]":depth-=1;cur.append(ch)
   elif ch=="," and depth==0:ops.append("".join(cur).strip());cur=[]
   else:cur.append(ch)
  if cur:ops.append("".join(cur).strip())
  return [o for o in ops if o]
 def _parse(self,asm_text:str):
  for raw_line in asm_text.splitlines():
   line=raw_line.split("//",1)[0].strip()
   if not line or line.startswith("."):continue
   if line.endswith(":"):self.labels[line[:-1].strip()]=len(self.insns);continue
   parts=line.split(None,1);op=parts[0].lower()
   if op not in ALLOWED_OPCODES:raise ValueError(f"Disallowed opcode: {op}")
   ops=self._split_operands(parts[1]) if len(parts) > 1 else []
   for tok in ops:
    if re.search(r"\b(x18|v\d+|q\d+|d\d+|s\d+|z\d+)\b",tok):raise ValueError(f"Disallowed register: {tok}")
   self.insns.append((op,ops))
 @staticmethod
 def _imm(tok:str)->int:return int(tok.lstrip("#").strip(),0)
 def run(self,entry:str,regs_init:dict[str,int],mem:dict[int,int],max_steps:int=2_000_000):
  RET_SENTINEL=MASK64
  regs={f"x{i}":0 for i in range(31)};regs["sp"]=0x7FFF_0000_0000;regs["x30"]=RET_SENTINEL;regs.update(regs_init)
  flag_z=flag_c=skipped_red=0
  def get_r(n:str)->int:return 0 if n=="xzr" else (regs[n]&MASK64)
  def set_r(n:str,v:int):
   if n!="xzr":regs[n]=v&MASK64
  def load64(a:int)->int:assert 0<=a < (1<<64) and (a&7)==0;return mem.get(a,0)&MASK64
  def store64(a:int,v:int):assert 0<=a < (1<<64) and (a&7)==0;mem[a]=v&MASK64
  def parse_addr(ae:str,pi:str|None=None):
   m=re.fullmatch(r"\[(\w+)\]",ae)
   if m and pi is not None:return get_r(m.group(1)),m.group(1),self._imm(pi)
   m=re.fullmatch(r"\[(\w+)(?:,\s*(#-?0x[0-9a-fA-F]+|#-?\d+))?\]",ae)
   if m:return (get_r(m.group(1))+(self._imm(m.group(2)) if m.group(2) else 0))&MASK64,None,0
   m=re.fullmatch(r"\[(\w+),\s*(\w+),\s*lsl\s*#(\d+)\]",ae)
   if m:return (get_r(m.group(1))+(get_r(m.group(2))<<int(m.group(3))))&MASK64,None,0
   raise ValueError(f"Unsupported addressing: {ae} / {pi}")
  def rhs_shifted(ops:list[str],idx:int=2)->int:
   if len(ops)==idx+2 and ops[idx+1].startswith("lsl"):return (get_r(ops[idx])<<self._imm(ops[idx+1].split()[1]))&MASK64
   if len(ops)==idx+2 and ops[idx+1].startswith("lsr"):return get_r(ops[idx])>>self._imm(ops[idx+1].split()[1])
   return self._imm(ops[idx]) if ops[idx].startswith("#") else get_r(ops[idx])
  def cond_holds(cond:str)->bool:
   c=cond.lower()
   if c in ("cs","hs"):return flag_c==1
   if c in ("cc","lo"):return flag_c==0
   if c=="eq":return flag_z==1
   if c=="ne":return flag_z==0
   if c=="hi":return flag_c==1 and flag_z==0
   raise ValueError(f"Unsupported cond: {cond}")
  pc,executed=self.labels[entry],0
  while pc!=RET_SENTINEL:
   if executed>=max_steps:
    raise RuntimeError("Simulator step limit exceeded")
   op,ops=self.insns[pc]
   executed+=1
   next_pc=pc+1
   if op=="mul":set_r(ops[0],get_r(ops[1])*get_r(ops[2]))
   elif op=="umulh":set_r(ops[0],(get_r(ops[1])*get_r(ops[2]))>>64)
   elif op=="add":set_r(ops[0],get_r(ops[1])+rhs_shifted(ops))
   elif op=="adds":
    res=get_r(ops[1])+rhs_shifted(ops)
    flag_c,flag_z=(1 if res > MASK64 else 0),(1 if (res&MASK64)==0 else 0)
    set_r(ops[0],res)
   elif op=="adc":set_r(ops[0],get_r(ops[1])+get_r(ops[2])+flag_c)
   elif op=="adcs":
    res=get_r(ops[1])+get_r(ops[2])+flag_c
    flag_c,flag_z=(1 if res > MASK64 else 0),(1 if (res&MASK64)==0 else 0)
    set_r(ops[0],res)
   elif op=="sub":set_r(ops[0],get_r(ops[1])-rhs_shifted(ops))
   elif op=="subs":
    res=get_r(ops[1])+((~rhs_shifted(ops))&MASK64)+1
    flag_c,flag_z=(1 if res > MASK64 else 0),(1 if (res&MASK64)==0 else 0)
    set_r(ops[0],res)
   elif op=="cmp":
    res=get_r(ops[0])+((~rhs_shifted(ops,1))&MASK64)+1
    flag_c,flag_z=(1 if res > MASK64 else 0),(1 if (res&MASK64)==0 else 0)
   elif op=="sbc":set_r(ops[0],get_r(ops[1])+((~get_r(ops[2]))&MASK64)+flag_c)
   elif op=="sbcs":
    res=get_r(ops[1])+((~get_r(ops[2]))&MASK64)+flag_c
    flag_c,flag_z=(1 if res > MASK64 else 0),(1 if (res&MASK64)==0 else 0)
    set_r(ops[0],res)
   elif op=="lsl":set_r(ops[0],get_r(ops[1])<<(self._imm(ops[2]) if ops[2].startswith("#") else (get_r(ops[2])&63)))
   elif op=="lsr":set_r(ops[0],get_r(ops[1])>>(self._imm(ops[2]) if ops[2].startswith("#") else (get_r(ops[2])&63)))
   elif op=="and":set_r(ops[0],get_r(ops[1])&rhs_shifted(ops))
   elif op=="orr":set_r(ops[0],get_r(ops[1])|rhs_shifted(ops))
   elif op=="eor":set_r(ops[0],get_r(ops[1])^rhs_shifted(ops))
   elif op=="bfi":
    lsb,wmask=self._imm(ops[2]),(1<<self._imm(ops[3]))-1
    set_r(ops[0],(get_r(ops[0])&~(wmask<<lsb))|((get_r(ops[1])&wmask)<<lsb))
   elif op=="ubfx":set_r(ops[0],(get_r(ops[1])>>self._imm(ops[2]))&((1<<self._imm(ops[3]))-1))
   elif op=="extr":
    lsb=self._imm(ops[3])
    set_r(ops[0],((get_r(ops[1])<<(64-lsb))|(get_r(ops[2])>>lsb)) if lsb else get_r(ops[2]))
   elif op=="mov":set_r(ops[0],self._imm(ops[1]) if ops[1].startswith("#") else get_r(ops[1]))
   elif op=="movz":set_r(ops[0],self._imm(ops[1])<<(self._imm(ops[2].split()[1]) if len(ops)==3 else 0))
   elif op=="movk":
    sh=self._imm(ops[2].split()[1]) if len(ops)==3 else 0
    set_r(ops[0],(get_r(ops[0])&~(0xFFFF<<sh))|(self._imm(ops[1])<<sh))
   elif op=="csel":set_r(ops[0],get_r(ops[1]) if cond_holds(ops[3]) else get_r(ops[2]))
   elif op=="ldr":
    addr,base,post=parse_addr(ops[1],ops[2] if len(ops)==3 else None)
    set_r(ops[0],load64(addr))
    if base is not None:set_r(base,get_r(base)+post)
   elif op=="ldp":
    addr,base,post=parse_addr(ops[2],ops[3] if len(ops)==4 else None)
    set_r(ops[0],load64(addr));set_r(ops[1],load64(addr+8))
    if base is not None:set_r(base,get_r(base)+post)
   elif op=="str":
    addr,base,post=parse_addr(ops[1],ops[2] if len(ops)==3 else None)
    store64(addr,get_r(ops[0]))
    if base is not None:set_r(base,get_r(base)+post)
   elif op=="stp":
    addr,base,post=parse_addr(ops[2],ops[3] if len(ops)==4 else None)
    store64(addr,get_r(ops[0]));store64(addr+8,get_r(ops[1]))
    if base is not None:set_r(base,get_r(base)+post)
   elif op=="cbz":
    if get_r(ops[0])==0:next_pc=self.labels[ops[1]]
   elif op=="cbnz":
    if get_r(ops[0])!=0:next_pc=self.labels[ops[1]]
   elif op=="tbnz":
    if (get_r(ops[0])>>self._imm(ops[1]))&1:next_pc=self.labels[ops[2]]
   elif op=="b":next_pc=self.labels[ops[0]]
   elif op=="b.ne":
    if flag_z==0:next_pc=self.labels[ops[0]]
   elif op=="b.hs":
    if flag_c==1:next_pc=self.labels[ops[0]]
   elif op=="b.cc":
    if flag_c==0:next_pc=self.labels[ops[0]];skipped_red+=1
   elif op=="b.cs":
    if flag_c==1:next_pc=self.labels[ops[0]];skipped_red+=1
   elif op=="bl":regs["x30"]=next_pc;next_pc=self.labels[ops[0]]
   elif op=="ret":next_pc=regs["x30"]
   else:raise ValueError(f"Unhandled opcode: {op}")
   pc=next_pc
  return executed,regs,skipped_red
def run_asm_and_transport_verification(seed:int):
 asm_text=build_grid_kernels_p256_asm()
 asm_sha256=hashlib.sha256(asm_text.encode("utf-8")).hexdigest()
 assert asm_sha256==EXPECTED_ASM_SHA256
 sibling=Path(__file__).resolve().parent/"grid_kernels_p256.s"
 sibling_matched=None
 if sibling.exists():
  assert hashlib.sha256(sibling.read_text(encoding="utf-8").encode("utf-8")).hexdigest()==asm_sha256
  sibling_matched=True
 sim=ScalarAArch64Sim(asm_text)
 rng=random.Random(seed)
 step_pt=ec_mul(rng.randrange(2,P256_R-1),P256_G,P256_P,P256_A)
 canary=0xDEADBEEFCAFEBABE
 def run_pair_step(G_sz:int,X_pts,Y_pt,src_nid:int,u_val:int,s_shift:int,r1_val:int,eps1:int,eps2:int,force_full:bool=False):
  assert 1<=Y_pt[1] < (1<<192)
  mem:dict[int,int]={}
  ctx_a,xt_a,ye_a=0x1000_0000,0x2000_0000,0x3000_0000
  dx_a,pr_a,ex_a=0x4000_0000,0x5000_0000,0x6000_0000
  ptr_tbl_a,buf_base=0x1_0000_0000,0x4_0000_0000
  active_d0s:dict[int,int]={}
  slot_k=0
  for X_pt in X_pts:
   if X_pt[0]==Y_pt[0]:
    continue
   for Y_s in (Y_pt,ec_neg(Y_pt,P256_P)):
    pt=ec_add(X_pt,Y_s,P256_P,P256_A)
    E_ref=(((pt[0]+s_shift)%P256_P)<<192)//P256_P
    for off in (-21,0,8):
     d0=(((E_ref+off)%(1<<192))>>(192-25))&((1<<25)-1)
     if d0 not in active_d0s:
      base_addr=buf_base+slot_k*(1<<26)
      init_ptr=base_addr+(1<<25) if force_full else base_addr
      active_d0s[d0]=init_ptr
      mem[ptr_tbl_a+8*d0]=init_ptr
      if force_full:
       mem[init_ptr]=canary
      slot_k+=1
  src_lo,src_hi=src_nid&MASK64,(src_nid>>64)&0x3FF
  meta_w0=(src_hi<<5)|((u_val>>8)&0x1F)
  u_lo8=u_val&0xFF
  r1_limbs=to_limbs(to_mont_p256(r1_val))
  ctx_words=[G_sz,xt_a,ye_a,dx_a,pr_a,ex_a,ptr_tbl_a,0,src_lo,meta_w0,u_lo8,0]+r1_limbs+[eps2,eps1]
  for k,v in enumerate(ctx_words):
   mem[ctx_a+8*k]=v
  for a,(xX,yX) in enumerate(X_pts):
   Tnx=(((-xX)%P256_P)<<192)//P256_P
   g2yX=precomp_g_p256((2*yX)%P256_P)
   ws=(
    to_limbs(to_mont_p256(xX))+g2yX[12:16]
    + to_limbs(Tnx,3)+[0]
    + precomp_g_p256((yX*yX*P256_RINV)%P256_P)
    + g2yX[0:12]
   )
   assert len(ws)==40
   for k,w in enumerate(ws):
    mem[xt_a+a*320+8*k]=w
  xY,yY=Y_pt
  Tny=(((s_shift-xY)%P256_P)<<192)//P256_P
  y_ws=(
   to_limbs(to_mont_p256(xY))+to_limbs(Tny,3)+[0]
   + precomp_g_p256((yY*yY*P256_RINV)%P256_P)
   + to_limbs(yY,3)+[0]
  )
  for k,w in enumerate(y_ws):
   mem[ye_a+8*k]=w
  ir_dyn,_,sk=sim.run("grid_pair_step_p256",{"x0":ctx_a},mem)
  ir_wc=ir_dyn+4*sk
  emitted,exc_c=mem[ctx_a+56],mem[ctx_a+88]
  exc_clr=all(mem.get(ex_a+8*a,0)==0 for a in range(G_sz))
  by_d0={}
  for d0,base_p in active_d0s.items():
   cur_p=mem[ptr_tbl_a+8*d0]
   if force_full:
    assert cur_p==base_p and mem[base_p]==canary
   else:
    assert base_p<=cur_p < base_p+(1<<25) and (cur_p-base_p)%32==0
    cnt=(cur_p-base_p)//32
    if cnt:
     by_d0[d0]=[tuple(mem[base_p+32*i+8*w] for w in range(4)) for i in range(cnt)]
  return ir_dyn,ir_wc,emitted,exc_c,exc_clr,by_d0
 clean_wc,clean_dyn,exc0_wc,exc0_dyn={},{},{},{}
 sample_pkts=[]
 Y_pt_3limb=sample_p256_pt_3limb_y(rng)
 for G_sz in (4,8,12):
  pts,cur=[],ec_mul(rng.randrange(2,P256_R-1),P256_G,P256_P,P256_A)
  for _ in range(G_sz):
   pts.append(cur)
   cur=ec_add(cur,step_pt,P256_P,P256_A)
  X_pts,Y_pt=pts,Y_pt_3limb
  s_shift=bounded_rej_sample(rng,0,P256_P,16)
  r1_val=bounded_rej_sample(rng,1,P256_P,16)
  assert s_shift is not None and r1_val is not None
  src_nid=rng.randrange(0,1<<74)
  u_val=rng.randrange(0,1<<13)
  ir_d,ir_w,em,ex_c,ex_clr,by_d0=run_pair_step(G_sz,X_pts,Y_pt,src_nid,u_val,s_shift,r1_val,0,1)
  assert em==2*G_sz and ex_c==0 and ex_clr
  _,ir_w_n,em_n,ex_n,_,by_d0_n=run_pair_step(G_sz,X_pts,Y_pt,src_nid,u_val,s_shift,r1_val,1,1)
  assert em_n==2*G_sz and ex_n==0 and by_d0_n==by_d0 and ir_w_n==ir_w-1
  clean_wc[G_sz],clean_dyn[G_sz]=ir_w,ir_d
  if G_sz==12:
   r1_val2=bounded_rej_sample(rng,1,P256_P,16)
   assert r1_val2 is not None
   _,ir_w0,em_b,ex_b,_,by_d0_b=run_pair_step(G_sz,X_pts,Y_pt,src_nid,u_val,s_shift,r1_val2,1,0)
   assert em_b==2*G_sz and ex_b==0 and by_d0_b==by_d0 and ir_w0==ir_w-6
  seen=set()
  for d0,pkts in by_d0.items():
   for w0,w1,w2,w3 in pkts:
    a=(((w0>>15)&0x3FF)<<18)|((w3>>9)&0x3FFFF)
    sg=(w3>>8)&1
    seen.add((a,sg))
    pt=ec_add(X_pts[a],ec_neg(Y_pt,P256_P) if sg else Y_pt,P256_P,P256_A)
    E_ref=(((pt[0]+s_shift)%P256_P)<<192)//P256_P
    L2_rec=(d0<<39)|(w0>>25)
    got165=(L2_rec<<101)|(w1<<37)|(w3>>27)
    lo_ref=((E_ref-21)%(1<<192))>>27
    hi_ref=((E_ref+8)%(1<<192))>>27
    assert got165 in (lo_ref,E_ref>>27,hi_ref)
    assert w2==(src_nid&MASK64) and ((w0>>5)&0x3FF)==(src_nid>>64)
    assert (((w0&0x1F)<<8)|(w3&0xFF))==u_val
    if G_sz==12:
     sample_pkts.append((L2_rec,d0,w0,w1,w2,w3))
  assert len(seen)==2*G_sz
  X_e0=list(X_pts);X_e0[0]=ec_neg(Y_pt,P256_P)
  ed0,ew0,em0,ec0,clr0,_=run_pair_step(G_sz,X_e0,Y_pt,src_nid,u_val,s_shift,r1_val,0,1)
  assert ec0==1 and em0==2*(G_sz-1) and clr0
  _,ew0n,em0n,ec0n,clr0n,_=run_pair_step(G_sz,X_e0,Y_pt,src_nid,u_val,s_shift,r1_val,1,1)
  assert ec0n==1 and em0n==2*(G_sz-1) and clr0n and ew0n==ew0-1
  exc0_wc[G_sz],exc0_dyn[G_sz]=ew0,ed0
  X_e1=list(X_pts);X_e1[G_sz-1]=Y_pt
  _,ew1,em1,ec1,clr1,_=run_pair_step(G_sz,X_e1,Y_pt,src_nid,u_val,s_shift,r1_val,0,1)
  assert ec1==1 and em1==2*(G_sz-1) and clr1 and ew1<=ew0
  X_em=list(X_pts);X_em[1]=Y_pt
  _,ewm,emm,ecm,clrm,_=run_pair_step(G_sz,X_em,Y_pt,src_nid,u_val,s_shift,r1_val,0,1)
  assert ecm==1 and emm==2*(G_sz-1) and clrm and ewm==ew1
  X_e2=list(X_pts);X_e2[0]=Y_pt;X_e2[G_sz-1]=ec_neg(Y_pt,P256_P)
  _,ew2,em2,ec2,clr2,_=run_pair_step(G_sz,X_e2,Y_pt,src_nid,u_val,s_shift,r1_val,0,1)
  assert ec2==2 and em2==2*(G_sz-2) and clr2 and ew2 < ew0
  X_eall=[Y_pt for _ in range(G_sz)]
  _,ewa,ema,eca,clra,_=run_pair_step(G_sz,X_eall,Y_pt,src_nid,u_val,s_shift,r1_val,0,1)
  assert eca==G_sz and ema==0 and clra and ewa < ew0
 run_pair_step(4,X_pts[:4],Y_pt,src_nid,u_val,s_shift,r1_val,0,1,force_full=True)
 assert clean_wc[8]-clean_wc[4]==clean_wc[12]-clean_wc[8]
 cp_i=(clean_wc[8]-clean_wc[4])//4
 cp_c=clean_wc[4]-4*cp_i
 assert exc0_wc[8]-exc0_wc[4]==exc0_wc[12]-exc0_wc[8]
 ce_i=(exc0_wc[8]-exc0_wc[4])//4
 ce_c=exc0_wc[4]-4*ce_i
 tx_cnts={}
 for n in (16,32):
  m={0x10000+8*i:0x200+i for i in range(4*n)}
  ir,regs,_=sim.run("grid_link_tx_32",{"x0":0x10000,"x1":0x20000,"x2":n},m)
  assert regs["x0"]==n and all(m[0x20000+8*i]==0x200+i for i in range(4*n))
  tx_cnts[n]=ir
 ct_16,c_tx32_const=tx_cnts[32]-tx_cnts[16],tx_cnts[16]-(tx_cnts[32]-tx_cnts[16])
 def measure_rx32(entry:str,sbit:int,is_st2:bool):
  cnts={}
  stride=1<<(sbit+1)
  for n in (16,32):
   m={}
   for d in range(8):
    m[0x30000+8*d]=0x1_0000_0000+d*stride
   for i in range(n):
    d=i&7
    w0=0 if is_st2 else (d<<39)
    w1=(d<<40) if is_st2 else 0
    for k,v in enumerate((w0,w1,i+1,i+2)):
     m[0x10000+32*i+8*k]=v
   ir,regs,_=sim.run(entry,{"x0":0x10000,"x1":0x30000,"x2":n},m)
   assert regs["x0"]==n
   tot_w=sum((m[0x30000+8*d]-(0x1_0000_0000+d*stride))//32 for d in range(8))
   assert tot_w==n
   cnts[n]=ir
  m={}
  b0=0x1_0000_0000
  m[0x30000]=b0+(1<<sbit)-32
  m[b0+(1<<sbit)]=canary
  for i in range(3):
   for k in range(4):
    m[0x10000+32*i+8*k]=0
  sim.run(entry,{"x0":0x10000,"x1":0x30000,"x2":3},m)
  assert m[0x30000]==b0+(1<<sbit) and m[b0+(1<<sbit)]==canary
  return cnts[32]-cnts[16],cnts[16]-(cnts[32]-cnts[16])
 cr1_16,c_rx_st1_const=measure_rx32("grid_route_rx_st1",25,False)
 cr2_16,c_rx_st2_const=measure_rx32("grid_route_rx_st2",26,True)
 assert cr1_16==cr2_16
 traced=0
 for L2_rec,d0,w0,w1,w2,w3 in sample_pkts[:6]:
  exp_d0=(L2_rec>>39)&((1<<25)-1)
  exp_d1=(L2_rec>>14)&((1<<25)-1)
  exp_d2=(w1>>40)&((1<<24)-1)
  assert d0==exp_d0
  cur_p=(w0,w1,w2,w3)
  for rx_fn,exp_d,sbit in (("grid_route_rx_st1",exp_d1,25),("grid_route_rx_st2",exp_d2,26)):
   m={0x10000+8*k:cur_p[k] for k in range(4)}
   sim.run("grid_link_tx_32",{"x0":0x10000,"x1":0x20000,"x2":1},m)
   ptr_tbl,slot_b=0x1_0000_0000,0x4_0000_0000
   m[ptr_tbl+8*exp_d]=slot_b
   sim.run(rx_fn,{"x0":0x20000,"x1":ptr_tbl,"x2":1},m)
   assert m[ptr_tbl+8*exp_d]==slot_b+32
   cur_p=tuple(m[slot_b+8*k] for k in range(4))
  assert cur_p==(w0,w1,w2,w3)
  traced+=1
 assert traced==6
 def run_home(pkts,rec_max=1024,cand_cap=64):
  m={}
  hctx,in_a,ht_a,rp_a,cb_a=0x1000,0x10000,0x100000,0x200000,0x300000
  for i,(w0,w1,w2,w3) in enumerate(pkts):
   for k,v in enumerate((w0,w1,w2,w3)):
    m[in_a+32*i+8*k]=v
  for k,v in enumerate([in_a,len(pkts),ht_a,rp_a,0,rec_max,cb_a,0,cand_cap]):
   m[hctx+8*k]=v
  ir,_,_=sim.run("grid_home_step",{"x0":hctx},m)
  cands=[(m[cb_a+16*i],m[cb_a+16*i+8]) for i in range(m[hctx+56])]
  return ir,m[hctx+32],cands
 h16,r16,c16=run_home([(0,0,i+1,i<<48) for i in range(16)])
 h32,r32,c32=run_home([(0,0,i+1,i<<48) for i in range(32)])
 assert r16==16 and r32==32 and not c16 and not c32
 ch_e16=h32-h16
 c_home_const=h16-ch_e16
 _,r_cl,_=run_home([(0,0,i+1,i<<48) for i in range(20)],rec_max=10)
 assert r_cl==10
 ir_b=run_home([(0,0,i+1,(i<<48)|((i+1)<<27)) for i in range(4)])[0]
 ir_w1=run_home([(0,0,i+1,((0 if i < 2 else i)<<48)|((i+1)<<27)) for i in range(4)])[0]
 ir_w2=run_home([(0,0,i+1,((0 if i < 3 else i)<<48)|((i+1)<<27)) for i in range(4)])[0]
 ch_st=(ir_w2-ir_w1)-(ir_w1-ir_b)
 ch_ws=(ir_w1-ir_b)-ch_st
 _,r_col,cands_c=run_home([(3<<25,0,10,(5<<48)|(7<<27)),(4<<25,0,20,(5<<48)|(7<<27)),(3<<25,0,10,(5<<48)|(7<<27)),(3<<25,0,30,(5<<48)|(7<<27))])
 assert r_col==4 and cands_c==[(4,3),(4,1)]
 _,r70,c70=run_home([(0,0,100+i,(i+1)<<27) for i in range(69)]+[(0,0,999,1<<27)])
 assert r70==70 and c70==[]
 z64,_,_=sim.run("grid_zero_heads",{"x0":0x10000,"x1":64},{0x10000:99})
 z128,_,_=sim.run("grid_zero_heads",{"x0":0x10000,"x1":128},{0x10000:99})
 c_zero_per_64=z128-z64
 def _mont_s(a_in:int,b_in:int)->int:
  T=a_in*b_in
  v=T&((1<<256)-1)
  for _s in range(4):
   v=(v+(v&MASK64)*P256_P)>>64
  return v+(T>>256)
 carry_hits=0
 for idx_t in range(200):
  c_val=bounded_rej_sample(rng,1,P256_P,16)
  b_val=bounded_rej_sample(rng,1,P256_P,16)
  assert c_val is not None and b_val is not None
  q_est=(c_val*P256_BARRETT_MP)>>256
  rem=(c_val<<256)-q_est*P256_P
  while rem>=P256_P:
   q_est+=1
   rem-=P256_P
  assert q_est==((c_val<<256)//P256_P) and 0<=rem < P256_P
  y_3l=((1<<192)-1) if idx_t==0 else rng.randrange(1,1<<192)
  w_any=((1<<256)-1) if idx_t==0 else rng.randrange(1,1<<256)
  S3=_mont_s(y_3l,w_any)
  assert S3 < (1<<256) and (S3%P256_P)==((y_3l*w_any*P256_RINV)%P256_P)
  s0,s1=_mont_s(c_val,w_any),_mont_s(P256_P-c_val,w_any)
  assert (s0+s1) in (P256_P,2*P256_P) and ((s0>=(1<<256))+(s1>=(1<<256)))<=1
  S2=_mont_s(c_val,b_val)
  R0=(c_val*b_val*P256_RINV)%P256_P
  assert S2==R0+(P256_P if S2>=P256_P else 0)
  if S2>=(1<<256):
   carry_hits+=1
 x25_c,x26_c=0xFFFFFFFF,0xFFFFFFFF00000001
 am,bm=to_mont_p256(c_val),to_mont_p256(b_val)
 la,lb=to_limbs(am),to_limbs(bm)
 fl4=lambda rg:sum(rg[f"x{k}"]<<(64*k) for k in range(4))
 ir_m,rm,sk_m=sim.run("L_gfp_mul_fn",{"x0":la[0],"x1":la[1],"x2":la[2],"x3":la[3],"x4":lb[0],"x5":lb[1],"x6":lb[2],"x7":lb[3],"x25":x25_c,"x26":x26_c},{})
 assert fl4(rm)%P256_P==(am*bm*P256_RINV)%P256_P
 c_mul_fn_wc=ir_m+4*sk_m
 ir_s,rs,sk_s=sim.run("L_gfp_sqr_fn",{"x0":la[0],"x1":la[1],"x2":la[2],"x3":la[3],"x25":x25_c,"x26":x26_c},{})
 assert fl4(rs)%P256_P==(am*am*P256_RINV)%P256_P
 c_sqr_fn_wc=ir_s+4*sk_s
 ir_i,ri,sk_i=sim.run("L_gfp_inv_p256",{"x0":la[0],"x1":la[1],"x2":la[2],"x3":la[3],"x25":x25_c,"x26":x26_c},{})
 assert (fl4(ri)*am*P256_RINV)%P256_P==P256_R256
 c_inv_p256_wc=ir_i+4*sk_i
 def _rcb_add(P1,P2):
  X1,Y1,Z1=P1;X2,Y2,Z2=P2;op=[0,0,0]
  M=lambda u,v:(op.__setitem__(0,op[0]+1),(u*v)%P256_P)[1]
  A=lambda u,v:(op.__setitem__(2,op[2]+1),(u+v)%P256_P)[1]
  S=lambda u,v:(op.__setitem__(2,op[2]+1),(u-v)%P256_P)[1]
  t0=M(X1,X2);t1=M(Y1,Y2);t2=M(Z1,Z2);t3=M(A(X1,Y1),A(X2,Y2))
  t3=S(t3,A(t0,t1));t4=S(M(A(Y1,Z1),A(Y2,Z2)),A(t1,t2))
  Y3=S(M(A(X1,Z1),A(X2,Z2)),A(t0,t2));X3=S(Y3,M(P256_B,t2))
  X3=A(X3,A(X3,X3));Z3=S(t1,X3);X3=A(t1,X3)
  t2=A(A(t2,t2),t2);Y3=S(S(M(P256_B,Y3),t2),t0);Y3=A(A(Y3,Y3),Y3)
  t0=S(A(A(t0,t0),t0),t2);t1=M(t4,Y3);t2=M(t0,Y3)
  Y3=A(M(X3,Z3),t2);X3=S(M(t3,X3),t1);Z3=A(M(t4,Z3),M(t3,t0))
  return (X3,Y3,Z3),tuple(op)
 def _rcb_dbl(P1):
  X1,Y1,Z1=P1;op=[0,0,0]
  M=lambda u,v:(op.__setitem__(0,op[0]+1),(u*v)%P256_P)[1]
  Q=lambda u:(op.__setitem__(1,op[1]+1),(u*u)%P256_P)[1]
  A=lambda u,v:(op.__setitem__(2,op[2]+1),(u+v)%P256_P)[1]
  S=lambda u,v:(op.__setitem__(2,op[2]+1),(u-v)%P256_P)[1]
  t0=Q(X1);t1=Q(Y1);t2=Q(Z1);t3=M(X1,Y1);t3=A(t3,t3)
  Z3=M(X1,Z1);Z3=A(Z3,Z3);Y3=S(M(P256_B,t2),Z3)
  Y3=A(A(Y3,Y3),Y3);X3=S(t1,Y3);Y3=M(X3,A(t1,Y3));X3=M(X3,t3)
  t2=A(t2,A(t2,t2));Z3=S(S(M(P256_B,Z3),t2),t0);Z3=A(Z3,A(Z3,Z3))
  t0=S(A(t0,A(t0,t0)),t2);Y3=A(Y3,M(t0,Z3))
  t0=M(Y1,Z1);t0=A(t0,t0);X3=S(X3,M(t0,Z3))
  Z3=M(t0,t1);Z3=A(Z3,Z3);Z3=A(Z3,Z3)
  return (X3,Y3,Z3),tuple(op)
 _p2a=lambda P:None if P[2]==0 else ((P[0]*pow(P[2],P256_P-2,P256_P))%P256_P,(P[1]*pow(P[2],P256_P-2,P256_P))%P256_P)
 Op,Pp,nPp,Qp=(0,1,0),(P256_G[0],P256_G[1],1),(P256_G[0],(-P256_G[1])%P256_P,1),(step_pt[0],step_pt[1],1)
 for A_p,B_p,want in ((Pp,Qp,ec_add(P256_G,step_pt,P256_P,P256_A)),(Pp,Pp,ec_add(P256_G,P256_G,P256_P,P256_A)),(Pp,nPp,None),(Op,Pp,P256_G),(Pp,Op,P256_G),(Op,Op,None)):
  res_p,rcb_add_ops=_rcb_add(A_p,B_p)
  assert _p2a(res_p)==want and rcb_add_ops==(14,0,29)
 for A_p,want in ((Pp,ec_add(P256_G,P256_G,P256_P,P256_A)),(Op,None)):
  res_p,rcb_dbl_ops=_rcb_dbl(A_p)
  assert _p2a(res_p)==want and rcb_dbl_ops==(10,3,21)
 S_pw=step_pt
 pool_lanes=[None,S_pw,ec_neg(S_pw,P256_P),ec_add(Y_pt_3limb,ec_neg(S_pw,P256_P),P256_P,P256_A),P256_G]
 modes,dens,nums,prods=[],[],[],[]
 pw_max_ops=[0,0,0]
 for idx_l,Ql in enumerate(pool_lanes):
  op=[0,0,0]
  if Ql is None:modes.append(1);dens.append(1);nums.append(0)
  else:
   dx_l=(S_pw[0]-Ql[0])%P256_P;dy_l=(S_pw[1]-Ql[1])%P256_P;op[2]+=2
   if dx_l==0:
    if dy_l==0:modes.append(2);dens.append((2*Ql[1])%P256_P);nums.append((3*Ql[0]*Ql[0]-3)%P256_P);op[1]+=1;op[2]+=6
    else:modes.append(3);dens.append(1);nums.append(0)
   else:modes.append(0);dens.append(dx_l);nums.append(dy_l)
  prods.append(dens[-1] if idx_l==0 else (prods[-1]*dens[-1])%P256_P);op[0]+=1
  pw_max_ops=[max(pw_max_ops[k],op[k]) for k in range(3)]
 inv_pw=pow(prods[-1],P256_P-2,P256_P)
 pw_hits=0
 for idx_l in range(len(pool_lanes)-1,-1,-1):
  inv_d=inv_pw if idx_l==0 else (inv_pw*prods[idx_l-1])%P256_P
  inv_pw=(inv_pw*dens[idx_l])%P256_P
  md,Ql=modes[idx_l],pool_lanes[idx_l]
  if md==1:got_q=S_pw
  elif md==3:got_q=None
  else:
   lam_p=(nums[idx_l]*inv_d)%P256_P
   x2_p=(lam_p*lam_p-Ql[0]-(Ql[0] if md==2 else S_pw[0]))%P256_P
   y2_p=(lam_p*(Ql[0]-x2_p)-Ql[1])%P256_P
   got_q=(x2_p,y2_p)
   if 1<=y2_p < (1<<192):pw_hits+=1
  assert got_q==ec_add(Ql,S_pw,P256_P,P256_A)
 assert pw_hits==1 and tuple(pw_max_ops)==(1,1,8)
 pool_step_ops_wc=(pw_max_ops[0]+5,pw_max_ops[1]+1,pw_max_ops[2]+5)
 qd,rd=rng.randrange(0,1<<74),rng.randrange(0,1<<74)
 q1,q2=(qd>>24)&((1<<25)-1),qd&((1<<24)-1)
 r0,r1,r2=(rd>>49)&((1<<25)-1),(rd>>24)&((1<<25)-1),rd&((1<<24)-1)
 qp1=((q1<<39)|(rd&((1<<39)-1)),(q2<<40)|(((rd>>39)&((1<<35)-1))<<5),0xCAFEBABE,7)
 qp2=((q1<<39)|0x555,(q2<<40)|0xAAA,0xFEEDFACE,9)
 mq={}
 pA,pB,bA,bB,tF=0x1_0000_0000,0x2_0000_0000,0x4_0000_0000,0x8_0000_0000,0x10000
 def _hop(src,dst_p,slot,dst_b,rx,n):
  mq[dst_p+8*slot]=dst_b
  sim.run("grid_link_tx_32",{"x0":src,"x1":tF,"x2":n},mq)
  sim.run(rx,{"x0":tF,"x1":dst_p,"x2":n},mq)
  assert mq[dst_p+8*slot]==dst_b+32*n
 for k in range(4):mq[bA+8*k]=qp1[k]
 _hop(bA,pB,q1,bB,"grid_route_rx_st1",1)
 _hop(bB,pA,q2,bA+0x1000,"grid_route_rx_st2",1)
 assert tuple(mq[bA+0x1000+8*k] for k in range(4))==qp1
 so=q2^1
 for k in range(4):mq[bA+0x2000+8*k]=qp2[k]
 mq[pA+8*so],mq[pB+8*r0]=bA+0x2020,bB+0x4000
 sim.run("grid_link_tx_32",{"x0":bA+0x1000,"x1":tF+0x1000,"x2":1},mq)
 rpk=[((r1<<39)|(7<<2)|sb,r2<<40,0x1111+sb,0x2222+sb) for sb in range(4)]
 for rp in rpk:
  pw=mq[pB+8*r0];assert (pw&(1<<25))==0
  for k in range(4):mq[pw+8*k]=rp[k]
  mq[pB+8*r0]=pw+32
 assert mq[pA+8*so]==bA+0x2020 and tuple(mq[bA+0x2000+8*k] for k in range(4))==qp2
 _hop(bB+0x4000,pA,r1,bA+0x8000,"grid_route_rx_st1",4)
 _hop(bA+0x8000,pB,r2,bB+0xC000,"grid_route_rx_st2",4)
 assert [tuple(mq[bB+0xC000+32*sb+8*k] for k in range(4)) for sb in range(4)]==rpk
 x_prod=bounded_rej_sample(rng,2,P256_R-2,16)
 assert x_prod is not None
 Q_prod=ec_mul(x_prod,P256_G,P256_P,P256_A)
 PQ_prod=ec_add(P256_G,Q_prod,P256_P,P256_A)
 v_hit=rng.randrange(1,P256_R-1)
 u_hit=(-v_hit*x_prod)%P256_R
 assert ec_shamir_mul(u_hit,v_hit,P256_G,Q_prod,PQ_prod,P256_P,P256_A,256) is None
 assert ((-u_hit)*pow(v_hit,P256_R-2,P256_R))%P256_R==x_prod
 assert ec_shamir_mul(0,0,P256_G,Q_prod,PQ_prod,P256_P,P256_A,256) is None
 u1,v1,v2=rng.randrange(1,P256_R),rng.randrange(1,P256_R),rng.randrange(1,P256_R)
 u2_neg=(-u1-(v1+v2)*x_prod)%P256_R
 assert ((-(u1+u2_neg))*pow((v1+v2)%P256_R,P256_R-2,P256_R))%P256_R==x_prod
 return {
  "asm_sha256":asm_sha256,"sibling_file_matched":sibling_matched,"static_instruction_count":len(sim.insns),
  "baseline_armv8a_scalar_only":True,"clean_pair_ir_wc":clean_wc,"clean_pair_ir_dyn":clean_dyn,
  "exc0_pair_ir_wc":exc0_wc,"exc0_pair_ir_dyn":exc0_dyn,"c_pair_per_incidence_wc":cp_i,
  "c_pair_const_per_y_wc":cp_c,"c_exc0_per_incidence_wc":ce_i,"c_exc0_const_per_y_wc":ce_c,
  "c_tx32_per16":ct_16,"c_tx32_const":c_tx32_const,"c_rx_st1_per16":cr1_16,"c_rx_st1_const":c_rx_st1_const,
  "c_rx_st2_per16":cr2_16,"c_rx_st2_const":c_rx_st2_const,"c_home_empty_per_16":ch_e16,
  "c_home_const":c_home_const,"c_home_walk_setup":ch_ws,"c_home_walk_step":ch_st,
  "c_zero_per_64":c_zero_per_64,"sampled_mul_carry_rate":carry_hits/200.0,"real_3limb_y_p256_verified":True,
  "blinding_invariance_verified":True,"all_stage_tbnz_drops_verified":True,"end_to_end_3stage_trace_count":traced,
  "all_path_exception_bounds_verified":True,"home_ubfx_165bit_filter_verified":True,"chain_cap_truncation_verified":True,
  "c_mul_fn_wc":c_mul_fn_wc,"c_sqr_fn_wc":c_sqr_fn_wc,"c_inv_p256_wc":c_inv_p256_wc,
  "rcb_add_ops":list(rcb_add_ops),"rcb_dbl_ops":list(rcb_dbl_ops),"pool_step_ops_wc":list(pool_step_ops_wc),
  "rcb_pool_and_qr_routing_verified":True,
  "barrett_7limb_and_carry_identities_verified":True,"prod_zero_retry_and_recovery_verified":True,"bit_exact_p256_match":True,
 }
def _is_prime(n:int)->bool:
 if n < 2:return False
 d=2
 while d*d<=n:
  if n%d==0:return False
  d+=1
 return True
def _find_small_a_minus_3_curve(p:int):
 a=(p-3)%p
 for b in range(1,200):
  if (4*a*a*a+27*b*b)%p==0:continue
  pts=[]
  for x in range(p):
   rhs=(x*x*x+a*x+b)%p
   if rhs==0:pts.append((x,0))
   elif pow(rhs,(p-1)//2,p)==1:
    y=pow(rhs,(p+1)//4,p);pts.append((x,y));pts.append((x,p-y))
  if _is_prime(len(pts)+1):return p,a,b,len(pts)+1,pts[0]
 raise RuntimeError("No curve found")
def run_small_curve_hypercube_trials(seed:int,num_trials:int):
 p,a,_,r,G_pt=_find_small_a_minus_3_curve(10007)
 bits_r=r.bit_length()
 rng=random.Random(seed+5)
 N_nodes,G_x,R_grp,SLOT_CAP,P_pool=16,2,8,128,101
 pool_U=[]
 seen_x=set()
 while len(pool_U) < P_pool:
  k=rng.randrange(1,r)
  pt=ec_mul(k,G_pt,p,a)
  if pt is not None and 1<=pt[1] < (p//2) and pt[0] not in seen_x:
   seen_x.add(pt[0])
   pool_U.append((pt,k))
 successes=w_rec=tr_run=cc_tot=dr_tot=0
 for _ in range(num_trials):
  x_true=rng.randrange(0,r)
  Q=ec_mul(x_true,G_pt,p,a)
  recovered,aborted=None,False
  if Q is None:
   recovered=0
  elif Q==G_pt:
   recovered=1
  elif Q==ec_neg(G_pt,p):
   recovered=r-1
  else:
   PQ=ec_add(G_pt,Q,p,a)
   def sample_pt():
    nonlocal recovered,aborted
    u,v=rng.randrange(0,r),rng.randrange(0,r)
    pt=ec_shamir_mul(u,v,G_pt,Q,PQ,p,a,bits_r)
    if pt is None:
     if v!=0:
      cand=((-u)*pow(v,r-2,r))%r
      if ec_mul(cand,G_pt,p,a)==Q:
       recovered=cand
     else:
      aborted=True
     return None
    return pt,u,v
   n_x,n_ys=[],[]
   for _nid in range(N_nodes):
    xs=[]
    for _gx in range(G_x):
     res=sample_pt()
     if res is None:
      break
     xs.append(res)
    if recovered is not None or aborted:
     break
    n_x.append(xs)
    n_ys.append([rng.randrange(0,P_pool),rng.randrange(1,P_pool)])
   homes:list[dict[int,list[tuple[int,int,int]]]]=[{} for _ in range(N_nodes)]
   def _run_rounds():
    nonlocal tr_run,cc_tot,dr_tot
    for _g in range(R_grp):
     tr_run+=1
     ob0=[[[],[]] for _ in range(N_nodes)]
     for nid in range(N_nodes):
      idx_y,s_y=n_ys[nid]
      Y_cur,y_c=pool_U[idx_y]
      for X_pt,u_x,v_x in n_x[nid]:
       if X_pt[0]!=Y_cur[0]:
        for Y_s,y_sc in ((Y_cur,y_c),(ec_neg(Y_cur,p),(-y_c)%r)):
         lx=ec_add(X_pt,Y_s,p,a)[0]
         dst=lx&15
         b=ob0[nid][dst&1]
         if len(b) < SLOT_CAP:b.append((dst,lx,nid,(u_x+y_sc)%r,v_x))
         else:dr_tot+=1
      n_ys[nid][0]=(idx_y+s_y)%P_pool
     ob1=[[[],[]] for _ in range(N_nodes)]
     for u in range(N_nodes):
      for b0 in (0,1):
       peer=(u&~1)|b0
       for pkt in ob0[u][b0]:
        b=ob1[peer][(pkt[0]>>1)&1]
        if len(b) < SLOT_CAP:b.append(pkt)
        else:dr_tot+=1
     ob2=[[[] for _ in range(4)] for _ in range(N_nodes)]
     for u in range(N_nodes):
      for b1 in (0,1):
       peer=(u&~2)|(b1<<1)
       for pkt in ob1[u][b1]:
        b=ob2[peer][(pkt[0]>>2)&3]
        if len(b) < SLOT_CAP:b.append(pkt)
        else:dr_tot+=1
     for u in range(N_nodes):
      for b2 in range(4):
       h_nid=(u&3)|(b2<<2)
       for dst,lx,src_nid,u_leaf,v_leaf in ob2[u][b2]:
        assert h_nid==dst
        bucket=homes[h_nid].setdefault(lx,[])
        for o_nid,o_u,o_v in bucket:
         if o_nid!=src_nid:
          cc_tot+=1
          cands=[]
          if o_v!=v_leaf:
           cands.append(((o_u-u_leaf)*pow((v_leaf-o_v)%r,r-2,r))%r)
          if (o_v+v_leaf)%r!=0:
           cands.append(((-(o_u+u_leaf))*pow((o_v+v_leaf)%r,r-2,r))%r)
          for cand in cands:
           if ec_mul(cand,G_pt,p,a)==Q:
            return cand
        bucket.append((src_nid,u_leaf,v_leaf))
    return None
   if recovered is None and not aborted:
    recovered=_run_rounds()
  if recovered is not None:
   if recovered==x_true:
    successes+=1
   else:
    w_rec+=1
 return {
  "curve_p":p,"curve_r":r,"pool_size_prime":P_pool,
  "topology":"3-stage radix-(2,2,4) hypercube + small-y pool U (16 nodes)",
  "trials":num_trials,"successes":successes,
  "opened_success_rate":successes/num_trials,
  "avg_rounds_of_8":tr_run/num_trials,
  "cross_node_cands_checked":cc_tot,
  "capacity_drops":dr_tot,
  "wrong_recoveries":w_rec,
 }
def _exp_neg_upper_num(z_num:int,z_den:int,scale_bits:int=64,terms:int=40)->int:
 S=1<<scale_bits
 z_int=(z_num*S)//z_den
 if z_int==0:
  return S
 denom=S
 term=S
 for k in range(1,terms):
  term=(term*z_int)//(k*S)
  if term==0:
   break
  denom+=term
 return (S*S+denom-1)//denom
def _exp_neg_upper_large(z:Fraction,scale_bits:int=200)->Fraction:
 k=0
 z_cur=z
 while z_cur > 1:
  z_cur /= 2
  k+=1
 q=_exp_neg_upper_num(z_cur.numerator,z_cur.denominator,scale_bits=scale_bits,terms=48)
 S=1<<scale_bits
 res=F(q,S)
 for _ in range(k):
  res=res*res
  num=(res.numerator*S+res.denominator-1)//res.denominator
  res=F(num,S)
 return res
def _ceil_6(x:float)->tuple[Fraction,str]:
 num=math.ceil(x*10**6)
 f=F(num,10**6)
 assert float(f) > x+1e-12
 return f,f"{num / 10**6:.6f}"
def _floor_6(x:float)->str:
 num=math.floor(x*10**6)
 assert num/10**6<=x
 return f"{num / 10**6:.6f}"
def compute_exact_unconditional_grid_ledger(asm_m:dict):
 p,r,C=P256_P,P256_R,1000
 N_nodes=1<<74
 G=1<<28
 R_grp=16384
 L_grp=6313
 HB=56
 REC_MAX=1<<57
 CHAIN_CAP=64
 CAND_CAP=1<<28
 T_REJ=16
 CHUNK=16384
 SBITS=(25,25,24)
 SRADS=tuple(1<<b for b in SBITS)
 SCAPS=(1<<20,1<<20,1<<21)
 P_Y=(1<<40)-87
 M_grp=1<<34
 W_pool=1<<37
 assert P_Y*M_grp < N_nodes and sum(SBITS)==74 and L_grp < (1<<13)
 for a_mr in (2,3,5,7,11,13,17,19,23,29,31,37):
  d_mr,s_mr=P_Y-1,0
  while d_mr%2==0:
   d_mr //= 2
   s_mr+=1
  x_mr=pow(a_mr,d_mr,P_Y)
  if x_mr not in (1,P_Y-1):
   for _ in range(s_mr-1):
    x_mr=(x_mr*x_mr)%P_Y
    if x_mr==P_Y-1:
     break
   else:
    raise AssertionError("P_Y not prime")
 L_total=R_grp*L_grp
 assert L_total < P_Y
 lnr=2*G*L_grp
 lnm=2*G*L_total
 delta_N=N_nodes*lnr
 N_max=N_nodes*lnm
 tbkt=N_nodes*(1<<HB)
 S_Y_lb=((1<<192)-1)*(r-1)//p-712*(1<<128)
 S_Y_ub=((1<<192)-1)*(r-1)//p+1+712*(1<<128)
 p_Y_lb=F(S_Y_lb,r)
 p_Y_ub=F(S_Y_ub,r)
 assert p_Y_lb > F(1,1<<64)*(1-F(1,1<<50))
 p_node_lb=W_pool*p_Y_lb-F(W_pool*(W_pool-1),2)*p_Y_ub*p_Y_ub*F(r,r-1)
 assert p_node_lb > F(1,1<<27)*(1-F(1,1<<26))
 delta_pool_fail=P_Y*_exp_neg_upper_large(M_grp*p_node_lb,scale_bits=200)
 p_max_pool=F(M_grp*W_pool,r)
 c4_PY=P_Y*(P_Y-1)*(P_Y-2)*(P_Y-3)//24
 delta_pool_sidon=(3*P_Y*(P_Y-1)+4*P_Y*P_Y*P_Y+8*c4_PY)*p_max_pool
 delta_pool=delta_pool_fail+delta_pool_sidon
 assert delta_pool_fail < F(1,1<<140) and delta_pool < F(1,5*10**7)
 bad_pts_upper=60*(p//(1<<27)+1)+60*(1<<165)
 eta_guard=F(61,1<<27)
 assert F(bad_pts_upper,r-1) < eta_guard
 assert (r-1-bad_pts_upper-6) > F(r-1,1)*(1-eta_guard)-6
 M_pairs=(N_nodes*(N_nodes-1)//2)*(lnm*lnm)
 lam_lo=F(M_pairs*2,(r-1)*(r-1))*(F(r-1,1)*(1-eta_guard)-6)
 lam_exact_lo=F(M_pairs*2*(r-7),(r-1)*(r-1))
 lam_exact_m2nodes_lo=lam_exact_lo*F((N_nodes-2)*(N_nodes-3),N_nodes*(N_nodes-1))
 lam_hi=F(M_pairs*2,r-1)
 assert lam_lo < lam_exact_lo < lam_hi
 L_home_max=(1<<14)*((((1<<104)+29)*p)//(1<<192)+1)
 L_bkt_max=(1<<14)*((((1<<48)+29)*p)//(1<<192)+1)
 L_151_max=(1<<14)*((((1<<27)+29)*p)//(1<<192)+1)
 p_home_hi=F(2*L_home_max,r-1)
 p_bkt_hi=F(2*L_bkt_max,r-1)
 q_151_hi=F(2*L_151_max,r-1)
 p_151_pair_hi=q_151_hi*(1+eta_guard)
 q_lab_hi=F(2*((((1<<27)+29)*p)//(1<<192)+1),r-1)
 p_lab_pair_hi=q_lab_hi*(1+eta_guard)
 assert F(L_bkt_max*L_bkt_max*(1+F(4,1<<127))+9*L_bkt_max,(r-1)*(r-1))*tbkt < F((1<<40)+1,(1<<40)*tbkt)
 eps_cs_base=8*lam_hi*lam_hi/N_nodes*F(r,r-1)
 eps_cs_pool=lam_hi*(F(1,P_Y)+F(8*L_total*L_total,P_Y*(P_Y-1)))
 eps_cs=eps_cs_base+eps_cs_pool
 delta_route=F(0)
 stage_bern_exps=[]
 stage_p_his=[
  F(2*((((1<<167)+29)*p)//(1<<192)+1),r-1),
  F(2*((((1<<142)+29)*p)//(1<<192)+1),r-1),
  p_home_hi,
 ]
 cum_bits=0
 M_lane=2*L_grp
 for bj,cap_j,p_j_hi in zip(SBITS,SCAPS,stage_p_his):
  M_src=1<<cum_bits
  cum_bits+=bj
  mu_j_hi=M_src*lnr*p_j_hi
  t_j=F(cap_j,1)-mu_j_hi-F(4*L_grp,1)
  assert t_j > 0
  exp_j=(t_j*t_j/2)/(M_lane*mu_j_hi+M_lane*t_j/3)
  stage_bern_exps.append(float(exp_j))
  delta_route+=2*_exp_neg_upper_large(exp_j,scale_bits=200)
 assert cum_bits==74 and delta_route < F(1,10**23)
 mu_home_u=N_nodes*lnm*p_home_hi
 var_home=F(2*L_total,1)*mu_home_u
 ex_home=F(REC_MAX,1)-mu_home_u-F(4*L_total,1)
 assert ex_home > 0
 delta_home=var_home/(ex_home*ex_home)
 mu_bkt_free=N_max*p_bkt_hi
 chernoff_56=(F(2718281829,10**9)*mu_bkt_free/56) ** 56
 b_size_hi=2*L_bkt_max
 p_dbl_diff=F(b_size_hi*b_size_hi,r-1)*p_max_pool+F(2,P_Y*(P_Y-1))*p_bkt_hi
 p_dbl_same=F(b_size_hi*b_size_hi,r-1)*p_max_pool+F(2,P_Y)*p_bkt_hi
 free_double_hit=N_nodes*G*(2*L_total*(L_total-1)*p_dbl_diff+L_total*p_dbl_same)
 witness_nonlane_extra=2*(G-1)*(2*L_total)*p_bkt_hi
 witness_lane_extra=4*L_total*b_size_hi*p_max_pool
 delta_chain=chernoff_56+free_double_hit+witness_nonlane_extra+witness_lane_extra
 M_cell_hi=2*((((1<<27)+58)*p)//(1<<192)+1)
 p_ww_same=M_cell_hi*p_max_pool
 sum_q_home_hi=(1<<91)*q_lab_hi
 exp_cands_round=(
  N_nodes*N_nodes*lnm*lnr*q_lab_hi*sum_q_home_hi
  + (4*L_grp*N_max+4*L_total*delta_N)*q_lab_hi
  + 16*L_grp*L_total*(q_lab_hi+p_ww_same+F(1,P_Y-1))
  + F(16,1)
 )
 delta_cand=exp_cands_round/CAND_CAP
 rej_prob_max=F((1<<256)-(r-1),1<<256)
 assert rej_prob_max < F(1,1<<31) and F((1<<40)-P_Y,1<<40) < rej_prob_max
 delta_rej=(N_nodes*(2*G+4+L_total)+1)*(rej_prob_max ** T_REJ)
 delta_v0=F(N_nodes*G,r*r)
 delta_global=delta_rej+delta_v0+delta_pool
 det_q,det_r=16*L_grp+32,64*L_grp+128
 q_wf=2*(4*L_grp*N_max+4*L_total*delta_N)*q_lab_hi+32*L_grp*L_total*(q_lab_hi+p_ww_same)
 ff_base=2*N_nodes*lnm*lnr*q_lab_hi*q_lab_hi
 delta_res_drop=2*sum(
  (m_s*ff_base*(1<<lb_b)+mult*q_wf)/(cap-det)
  for m_s,lb_b,mult,cap,det in (
   (N_nodes>>25,91,1,SCAPS[0],det_q),(N_nodes>>50,116,1,SCAPS[1],det_q),
   (1,141,1,SCAPS[2],det_q),(4,140,4,SCAPS[0],det_r),
   (4<<25,115,4,SCAPS[1],det_r),(4<<50,91,4,SCAPS[2],det_r),
  )
 )
 assert delta_res_drop < F(1,10**9)
 delta_pair=delta_route+delta_home+delta_chain+delta_cand+delta_res_drop+F(6,r)
 delta_bad=eps_cs+lam_hi*delta_pair+delta_global
 delta_bad_all=eps_cs+lam_hi*(eta_guard+delta_pair)+delta_global
 S64=1<<64
 delta_bad_i=(delta_bad.numerator*S64+delta_bad.denominator-1)//delta_bad.denominator
 db_ai=(delta_bad_all.numerator*S64+delta_bad_all.denominator-1)//delta_bad_all.denominator
 eps_cs_i=(eps_cs.numerator*S64+eps_cs.denominator-1)//eps_cs.denominator
 delta_bad_u=F(delta_bad_i,S64)
 db_au=F(db_ai,S64)
 exp_neg_lam_lo_i=_exp_neg_upper_num(lam_lo.numerator,lam_lo.denominator)
 p_run_lb=F(S64-exp_neg_lam_lo_i-delta_bad_i,S64)
 assert p_run_lb > F(9999,10000)
 target_overall=F(390001,1000000)
 gate_den=S64
 req=target_overall*gate_den/p_run_lb
 K_gate=req.numerator//req.denominator
 if F(K_gate,gate_den)*p_run_lb < target_overall:
  K_gate+=1
 assert F(K_gate,gate_den)*p_run_lb>=target_overall
 assert F(K_gate-1,gate_den)*p_run_lb < target_overall
 p_gate=F(K_gate,gate_den)
 p_overall_lb=p_gate*p_run_lb
 sl_occ=2*L_total*tbkt*(F(b_size_hi*b_size_hi,r-1)*p_max_pool)
 assert sl_occ < F(1,1<<28)
 bkt_occ_step=F(delta_N,tbkt)*F((1<<16)+1,1<<16)
 E_exact_i=E_rounds_i=E_round_idx_i=0
 E_nonempty_num=F(0)
 l_num=lam_exact_m2nodes_lo.numerator
 l_den_r2=lam_exact_m2nodes_lo.denominator*R_grp*R_grp
 for g in range(R_grp):
  if g==0:
   pr_m2_i=pr_g_i=S64
  else:
   eb_i=_exp_neg_upper_num(l_num*g*g,l_den_r2)
   pr_m2_i=min(S64,eb_i+eps_cs_i)
   pr_g_i=min(S64,eb_i+db_ai)
  E_exact_i+=pr_m2_i
  E_rounds_i+=pr_g_i
  E_round_idx_i+=(g+1)*pr_m2_i
  occ_g=F(g+1,1)*bkt_occ_step
  if occ_g < 1:
   E_nonempty_num+=occ_g*F(pr_m2_i,S64)+db_au
  else:
   E_nonempty_num+=F(pr_m2_i+db_ai,S64)
 E_exact=F(E_exact_i,S64)
 E_rounds=F(E_rounds_i,S64)
 E_ri=F(E_round_idx_i,S64)
 E_ne=E_nonempty_num
 c_pair_per_wc=asm_m["c_pair_per_incidence_wc"]
 c_pair_const_wc=asm_m["c_pair_const_per_y_wc"]
 ir_clean_G_wc=c_pair_const_wc+G*c_pair_per_wc
 ir_allpath_G_wc=asm_m["c_exc0_const_per_y_wc"]+G*asm_m["c_exc0_per_incidence_wc"]
 c_tx32=F(asm_m["c_tx32_per16"],16)
 c_rx_st1=F(asm_m["c_rx_st1_per16"],16)
 c_rx_st2=F(asm_m["c_rx_st2_per16"],16)
 c_home_empty=F(asm_m["c_home_empty_per_16"],16)
 c_home_walk_setup=asm_m["c_home_walk_setup"]
 c_home_walk_step=asm_m["c_home_walk_step"]
 c_zero_per_head=F(asm_m["c_zero_per_64"],64)
 assert F(3*((1<<256)-p)+1,2*(p-1)) < F(1,1<<30)
 assert F(2*((1<<256)-p),p-1) < F(1,1<<30)
 inst_y_overhead=5_000
 ic_br=N_nodes*L_grp*(ir_clean_G_wc-16*(G-1)+inst_y_overhead)
 inst_compute_allpath_wc_round=N_nodes*L_grp*(ir_allpath_G_wc+inst_y_overhead)
 E_inst_cond_branches=N_nodes*L_grp*(G-1)*((F(6,1)+F(4,1<<28))*E_exact+16*R_grp*db_au)
 E_inst_exc=N_nodes*L_total*F(2*G,r-1)*(ir_allpath_G_wc-(ir_clean_G_wc-16*(G-1)))
 route_pkt_insts=(c_tx32+c_rx_st1)+(c_tx32+c_rx_st2)+c_tx32
 sum_radices=sum(SRADS)
 inst_route_ctrl_round=(
  N_nodes*sum_radices*812
  + F(2*len(SBITS)*delta_N,CHUNK)*300
  + N_nodes*len(SBITS)*2368
 )
 ir_rd=delta_N*route_pkt_insts+inst_route_ctrl_round
 ih_br=delta_N*c_home_empty+N_nodes*SRADS[-1]*500
 iw_su=delta_N*c_home_walk_setup
 iw_st=delta_N*(c_home_walk_step*bkt_occ_step+5*delta_N*p_151_pair_hi+16*delta_N*p_lab_pair_hi)
 C_mul,C_sqr,C_inv,C_add,C_bar=asm_m["c_mul_fn_wc"],asm_m["c_sqr_fn_wc"],asm_m["c_inv_p256_wc"],24,300
 ra_m,ra_s,ra_a=asm_m["rcb_add_ops"]
 rd_m,rd_s,rd_a=asm_m["rcb_dbl_ops"]
 pm,ps,pa=asm_m["pool_step_ops_wc"]
 C_rcb_dbl=rd_m*C_mul+rd_s*C_sqr+rd_a*C_add+150
 C_rcb_add=ra_m*C_mul+ra_s*C_sqr+ra_a*C_add+250
 C_shamir_pt=256*(C_rcb_dbl+C_rcb_add)
 C_znorm_lane=(C_mul+25)+(4*C_mul+C_sqr+4*C_add+9*C_bar+250)
 I_S1=G*(C_shamir_pt+2*T_REJ*32+C_znorm_lane)+C_inv+2_000_000
 K_pool=1024
 C_pool_step=pm*C_mul+ps*C_sqr+pa*C_add+(C_inv+K_pool-1)//K_pool+200
 I_S2=W_pool*C_pool_step+(K_pool+1)*C_shamir_pt+10_000_000
 pkts_S3=9*(1<<40)
 I_S3=pkts_S3*12+(108+(pkts_S3+CHUNK-1)//CHUNK)*300+108*2368
 inst_setup_per_node=I_S1+I_S2+I_S3+G+1_000_000
 inst_setup_nodes=N_nodes*inst_setup_per_node
 C_inv_r=512*400+1200
 C_ec_chk=C_shamir_pt+C_inv+2000
 C_cand_local=500+1000+204+2*(C_inv_r+C_ec_chk)
 C_cand_unit=C_cand_local+10*route_pkt_insts+F(60,CHUNK)*300
 irc_r=2*(N_nodes*sum_radices*812+N_nodes*SRADS[-1]*500+N_nodes*len(SBITS)*2368)
 E_inst_walk_bad=R_grp*db_au*delta_N*CHAIN_CAP*(c_home_walk_step+16)
 E_inst_cand_bad=R_grp*db_au*N_nodes*CAND_CAP*C_cand_unit
 E_inst_same_lane=R_grp*delta_N*(c_home_walk_setup+c_home_walk_step+5+16)*sl_occ
 exp_cands_cluster_round=N_max*delta_N*p_lab_pair_hi
 ib_rr=N_nodes*2368+irc_r+exp_cands_cluster_round*C_cand_unit
 inst_fixed_per_round=ic_br+ir_rd+ih_br+ib_rr
 inst_head_zero=N_nodes*((1<<HB)*c_zero_per_head+64)
 inst_preproc=inst_head_zero+inst_setup_nodes
 E_inst_run=(
  inst_preproc+E_rounds*inst_fixed_per_round+E_inst_cond_branches+E_inst_exc
  + E_ne*iw_su+E_ri*iw_st
  + E_inst_same_lane+E_inst_walk_bad+E_inst_cand_bad+C_cand_unit
 )
 inst_gate=64*N_nodes
 E_inst_total=F(inst_gate,1)+p_gate*E_inst_run
 E_inst_total_ceil=(E_inst_total.numerator+E_inst_total.denominator-1)//E_inst_total.denominator
 inst_run_worst=(
  inst_preproc
  + R_grp*(inst_compute_allpath_wc_round+ir_rd+ih_br+iw_su+N_nodes*2368+irc_r)
  + N_max*CHAIN_CAP*(c_home_walk_step+16)+R_grp*N_nodes*CAND_CAP*C_cand_unit+C_cand_unit
 )
 W_total_expected,W_run_expected,W_run_worst,W_preproc=F(E_inst_total_ceil,C),E_inst_run/C,inst_run_worst/C,inst_preproc/C
 ping_pong_bytes=2*(1<<25)*(1<<26)
 assert ping_pong_bytes==2*(1<<24)*(1<<27)
 mem_per_node=(1<<(HB+3))+REC_MAX*32+ping_pong_bytes+P_Y*96+CAND_CAP*16+(256<<30)
 assert mem_per_node < (1<<63)
 peak_bytes_cluster=N_nodes*mem_per_node
 t_frac,t_dec=_ceil_6(math.log2(float(W_total_expected)))
 _,open_dec=_ceil_6(math.log2(float(W_run_expected)))
 _,worst_dec=_ceil_6(math.log2(float(W_run_worst)))
 _,pre_dec=_ceil_6(math.log2(float(W_preproc)))
 _,mem_node_dec=_ceil_6(math.log2(float(mem_per_node)))
 _,mem_cluster_dec=_ceil_6(math.log2(float(peak_bytes_cluster)))
 assert 2.0 ** float(mem_node_dec) > float(mem_per_node)
 assert 2.0 ** float(mem_cluster_dec) > float(peak_bytes_cluster)
 assert 2.0 ** float(open_dec) > float(W_run_expected)
 assert 2.0 ** float(worst_dec) > float(W_run_worst)
 assert 2.0 ** float(pre_dec) > float(W_preproc)
 return {
  "N_nodes":N_nodes,"G":G,"R_grp":R_grp,"L_grp":L_grp,"HB":HB,"STAGE_BITS":list(SBITS),
  "STAGE_RADICES":list(SRADS),"SLOT_CAP_25":1<<20,"SLOT_CAP_24":1<<21,"CHUNK":CHUNK,
  "P_Y":P_Y,"M_grp":M_grp,"W_pool":W_pool,"REC_MAX":REC_MAX,"CHAIN_CAP":CHAIN_CAP,
  "CAND_CAP":CAND_CAP,"T_REJ":T_REJ,"N_max":N_max,
  "lam_lo_float":float(lam_lo),"lam_exact_lo_float":float(lam_exact_lo),"lam_hi_float":float(lam_hi),
  "eps_cs_float":float(eps_cs),"delta_pool_fail_float":float(delta_pool_fail),
  "delta_pool_sidon_float":float(delta_pool_sidon),"stage_bernstein_exponents":[round(x,2) for x in stage_bern_exps],
  "delta_route_float":float(delta_route),"delta_home_float":float(delta_home),"delta_chain_float":float(delta_chain),
  "delta_cand_float":float(delta_cand),"delta_res_drop_float":float(delta_res_drop),"delta_global_float":float(delta_global),
  "delta_bad_float":float(delta_bad_u),"delta_bad_all_float":float(db_au),
  "p_run_lb_floor":_floor_6(float(p_run_lb)),"K_gate":K_gate,"p_gate_float":float(p_gate),
  "p_overall_lb_floor":_floor_6(float(p_overall_lb)),"E_rounds_float":float(E_rounds),
  "ir_clean_G_wc":ir_clean_G_wc,"ir_allpath_G_wc":ir_allpath_G_wc,
  "I_S1":I_S1,"I_S2":I_S2,"I_S3":I_S3,"inst_setup_per_node":inst_setup_per_node,"C_cand_unit_float":float(C_cand_unit),"route_insts_per_leaf":float(ir_rd/delta_N),"eff_insts_per_leaf_open":float(E_inst_run/(E_rounds*delta_N)),
  "E_inst_total_ceil":E_inst_total_ceil,"W_total_expected_float":float(W_total_expected),
  "time_log2_exact_float":math.log2(float(W_total_expected)),"time_log2_claim_numerator":str(t_frac.numerator),
  "time_log2_claim_denominator":str(t_frac.denominator),"time_log2_claim_decimal":t_dec,
  "opened_run_E_log2_upper":open_dec,"per_run_worst_log2_upper":worst_dec,
  "preprocessing_log2_upper":pre_dec,"mem_per_node_bytes":mem_per_node,
  "mem_per_node_log2_upper":mem_node_dec,"memory_cluster_log2_upper":mem_cluster_dec,
  "success_ge_0_39":p_overall_lb>=F(39,100),
 }
def main():
 raw=sys.stdin.read().strip()
 params=json.loads(raw) if raw else {}
 seed,small_trials=int(params.get("seed",20261201)),int(params.get("small_grid_trials",40))
 asm_res=run_asm_and_transport_verification(seed)
 grid_res=run_small_curve_hypercube_trials(seed,small_trials)
 ledger_res=compute_exact_unconditional_grid_ledger(asm_res)
 flags=("bit_exact_p256_match","baseline_armv8a_scalar_only","real_3limb_y_p256_verified","blinding_invariance_verified",
             "all_stage_tbnz_drops_verified","all_path_exception_bounds_verified","home_ubfx_165bit_filter_verified",
             "chain_cap_truncation_verified","rcb_pool_and_qr_routing_verified","barrett_7limb_and_carry_identities_verified","prod_zero_retry_and_recovery_verified")
 out={
  "asm_and_transport":asm_res,"small_curve_hypercube":grid_res,"unconditional_ledger":ledger_res,
  "all_checks":bool(all(asm_res[k] for k in flags) and asm_res["end_to_end_3stage_trace_count"]==6 and grid_res["wrong_recoveries"]==0 and ledger_res["success_ge_0_39"]),
 }
 print(json.dumps(out,indent=2))
if __name__=="__main__":
 main()
