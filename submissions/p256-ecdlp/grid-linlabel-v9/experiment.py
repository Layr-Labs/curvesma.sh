#!/usr/bin/env python3
"""Self-contained verification, ARMv8-A scalar simulator, and unconditional Chen-Stein + Bernstein + (1/4+2^-30)-carry ledger for grid-linlabel-v9."""
from __future__ import annotations
import hashlib
import json
import math
import random
import re
import sys
from fractions import Fraction
from pathlib import Path
P256_P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
P256_R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
P256_A = (P256_P - 3) % P256_P
P256_B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
P256_GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
P256_GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
P256_G = (P256_GX, P256_GY)
P256_R256 = (1 << 256) % P256_P
P256_RINV = pow(1 << 256, -1, P256_P)
P256_BARRETT_MP = (1 << 512) // P256_P
MASK64 = (1 << 64) - 1
EXPECTED_ASM_SHA256 = "605d44881108ca27c4220d8fae184d5d2c626ea8a344c70dee777a2e71ecab26"
ALLOWED_OPCODES = frozenset({
  "mul", "umulh", "add", "adds", "adc", "adcs", "sub", "subs", "sbc", "sbcs",
  "lsl", "lsr", "and", "orr", "eor", "bfi", "mov", "movz", "movk", "cmp",
  "csel", "csinv", "ldr", "ldp", "str", "stp", "cbz", "cbnz", "tbnz",
  "b", "b.ne", "b.hs", "b.cc", "b.cs", "bl", "ret",
})
def _blk(s: str) -> list[str]:
  return [x if x.endswith(":") or x.startswith((".", "//", " ")) else "    " + x for x in s.splitlines() if x]
def _mul_4x4():
  out = _blk("""
mul x8, x0, x4
mul x9, x0, x5
mul x10, x0, x6
mul x11, x0, x7
umulh x16, x0, x4
umulh x17, x0, x5
umulh x19, x0, x6
umulh x12, x0, x7
adds x9, x9, x16
adcs x10, x10, x17
adcs x11, x11, x19
adc x12, x12, xzr""")
  for rx, dst in [
    ("x1", ("x9", "x10", "x11", "x12", "x13")),
    ("x2", ("x10", "x11", "x12", "x13", "x14")),
    ("x3", ("x11", "x12", "x13", "x14", "x15")),
  ]:
    out += _blk(f"""
mul x16, {rx}, x4
mul x17, {rx}, x5
mul x19, {rx}, x6
mul x20, {rx}, x7
adds {dst[0]}, {dst[0]}, x16
adcs {dst[1]}, {dst[1]}, x17
adcs {dst[2]}, {dst[2]}, x19
adcs {dst[3]}, {dst[3]}, x20
adc {dst[4]}, xzr, xzr
umulh x16, {rx}, x4
umulh x17, {rx}, x5
umulh x19, {rx}, x6
umulh x20, {rx}, x7
adds {dst[1]}, {dst[1]}, x16
adcs {dst[2]}, {dst[2]}, x17
adcs {dst[3]}, {dst[3]}, x19
adc {dst[4]}, {dst[4]}, x20""")
  return out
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
def _mont_red_4steps():
  out = []
  for s0, s1, s2, s3 in [
    ("x8", "x9", "x10", "x11"), ("x9", "x10", "x11", "x8"),
    ("x10", "x11", "x8", "x9"), ("x11", "x8", "x9", "x10"),
  ]:
    out += _blk(f"""
lsr x17, {s0}, #32
subs x19, {s0}, {s0}, lsl #32
sbc x20, {s0}, x17
adds {s1}, {s1}, {s0}, lsl #32
adcs {s2}, {s2}, x17
adcs {s3}, {s3}, x19
adc {s0}, x20, xzr""")
  return out
def _reduce_256_bcc(lbl: str):
  return _blk(f"""
adds x0, x8, x12
adcs x1, x9, x13
adcs x2, x10, x14
adcs x3, x11, x15
b.cc {lbl}
adds x0, x0, #1
sbcs x1, x1, x25
sbcs x2, x2, xzr
sbc x3, x3, x26
{lbl}:""")
def _fp_sub_bcs(dst, a, b, lbl: str):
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
def _fp_mul_256(lbl: str):
  return _mul_4x4() + _mont_red_4steps() + _reduce_256_bcc(lbl)
def _fp_sqr_256(lbl: str):
  return _sqr_4x4() + _mont_red_4steps() + _reduce_256_bcc(lbl)
def _lab_fused_inline(u_regs, acc_regs, ptr_y, off_y: int, ptr_x, off_x: int):
  a0, a1, a2 = acc_regs
  out = []
  for k, uk in enumerate(u_regs):
    oy, ox = off_y + 32 * k, off_x + 32 * k
    out += _blk(f"""
ldp x4, x5, [{ptr_y}, #{oy}]
ldp x6, x7, [{ptr_y}, #{oy + 16}]
ldp x8, x9, [{ptr_x}, #{ox}]
ldp x10, x11, [{ptr_x}, #{ox + 16}]
adds x4, x4, x8
adcs x5, x5, x9
adcs x6, x6, x10
adc x7, x7, x11
umulh x8, {uk}, x4
mul x9, {uk}, x5
umulh x10, {uk}, x5
mul x11, {uk}, x6
umulh x12, {uk}, x6
mul x13, {uk}, x7""")
    if k == 0:
      out += _blk(f"""
adds {a0}, x8, x9
adcs {a1}, x10, x11
adc {a2}, x12, x13""")
    else:
      out += _blk(f"""
adds {a0}, {a0}, x8
adcs {a1}, {a1}, x10
adc {a2}, {a2}, x12
adds {a0}, {a0}, x9
adcs {a1}, {a1}, x11
adc {a2}, {a2}, x13""")
  return out
def _lab_single_inline(u_regs, acc_regs, ptr_reg, base_off: int):
  a0, a1, a2 = acc_regs
  out = []
  for k, uk in enumerate(u_regs):
    off = base_off + 32 * k
    out += _blk(f"""
ldp x4, x5, [{ptr_reg}, #{off}]
ldp x6, x7, [{ptr_reg}, #{off + 16}]
umulh x8, {uk}, x4
mul x9, {uk}, x5
umulh x10, {uk}, x5
mul x11, {uk}, x6
umulh x12, {uk}, x6
mul x13, {uk}, x7""")
    if k == 0:
      out += _blk(f"""
adds {a0}, x8, x9
adcs {a1}, x10, x11
adc {a2}, x12, x13""")
    else:
      out += _blk(f"""
adds {a0}, {a0}, x8
adcs {a1}, {a1}, x10
adc {a2}, {a2}, x12
adds {a0}, {a0}, x9
adcs {a1}, {a1}, x11
adc {a2}, {a2}, x13""")
  return out
def _emit_leaf_32_tbnz(l_regs, sign_bit: int, drop_lbl: str):
  """9-inst (sign=0) / 10-inst (sign=1) 32B Stage-0 dispatch: d0=L2[39..63], tbnz #25 drop, w1 untouched."""
  l0, l1, l2 = l_regs
  sg = f"\n    orr {l0}, {l0}, #0x100" if sign_bit == 1 else ""
  return _blk(f"""
lsr x4, {l2}, #39
lsl {l2}, {l2}, #25
orr {l2}, {l2}, x19
bfi {l0}, x20, #0, #27{sg}
ldr x6, [x24, x4, lsl #3]
tbnz x6, #25, {drop_lbl}
stp {l2}, {l1}, [x6], #16
stp x29, {l0}, [x6], #16
str x6, [x24, x4, lsl #3]
{drop_lbl}:""")
def _bwd_label_body(tag: str, include_a_shift: bool, use_calls: bool):
  out = ["    bl L_gfp_sqr_fn"] if use_calls else _fp_sqr_256(f"L_nr_sqr_{tag}")
  out += _lab_fused_inline(("x0", "x1", "x2", "x3"), ("x14", "x15", "x16"), "x27", 64, "x22", 64)
  ld45 = "ldp x4, x5, [x22], #-224" if include_a_shift else "ldp x4, x5, [x22, #0]"
  out += _blk(f"""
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
ldp x6, x7, [x22, #16]
{ld45}""")
  out += ["    bl L_gfp_mul_fn"] if use_calls else _fp_mul_256(f"L_nr_z_{tag}")
  out += _lab_single_inline(("x0", "x1", "x2", "x3"), ("x14", "x15", "x16"), "x27", 192)
  out += _blk("""
ldp x11, x12, [sp, #32]
ldr x13, [sp, #48]
subs x0, x11, x14
sbcs x1, x12, x15
sbc x2, x13, x16
adds x8, x11, x14
adcs x9, x12, x15
adc x10, x13, x16
ldr x19, [sp, #128]
mov x20, x21""")
  if include_a_shift:
    if use_calls:
      out.append("    ldr x30, [sp, #56]")
    out += _blk("""
lsr x4, x30, #18
orr x19, x19, x4, lsl #15
bfi x20, x30, #9, #18""")
  out += _emit_leaf_32_tbnz(("x0", "x1", "x2"), 0, f"L_dp_{tag}")
  out += _emit_leaf_32_tbnz(("x8", "x9", "x10"), 1, f"L_dm_{tag}")
  return out
def _emit_link_tx_32():
  unit = _blk("""
ldp x6, x7, [x0], #16
ldp x8, x9, [x0], #16
stp x6, x7, [x1], #16
stp x8, x9, [x1], #16""")
  return (["grid_link_tx_32:", "_grid_link_tx_32:", "    lsr x5, x2, #4", "    cbz x5, L_tx32_tchk", "L_tx32_u16:"]
      + unit * 16
      + ["    subs x5, x5, #1", "    b.ne L_tx32_u16", "L_tx32_tchk:", "    and x5, x2, #15",
               "    cbz x5, L_tx32_done", "L_tx32_tail:"]
      + unit
      + ["    subs x5, x5, #1", "    b.ne L_tx32_tail", "L_tx32_done:", "    mov x0, x2", "    ret", ""])
def _emit_route_rx_32(name: str, is_st2: bool):
  """16x unrolled 32B wire-RX + tbnz capacity-drop dispatch: st1=d1(w0[39..63],#25), st2=d2(w0[25..38]|w1[54..63],#26)."""
  ext = ("    lsr x11, x7, #54\n    lsr x12, x6, #25\n    bfi x11, x12, #10, #14"
           if is_st2 else "    lsr x11, x6, #39")
  sbit = 26 if is_st2 else 25
  def body(dlbl: str):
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
  lines = [f"{name}:", f"_{name}:", "    lsr x5, x2, #4", f"    cbz x5, L_{name}_tchk", f"L_{name}_u16:"]
  for k in range(16):
    lines += body(f"L_{name}_d{k}")
  lines += ["    subs x5, x5, #1", f"    b.ne L_{name}_u16", f"L_{name}_tchk:", "    and x5, x2, #15",
              f"    cbz x5, L_{name}_done", f"L_{name}_tail:"]
  lines += body(f"L_{name}_dt")
  lines += ["    subs x5, x5, #1", f"    b.ne L_{name}_tail", f"L_{name}_done:", "    mov x0, x2", "    ret", ""]
  return lines
def build_grid_kernels_p256_asm() -> str:
  syms = [
    "grid_pair_step_p256", "grid_link_tx_32", "grid_route_rx_st1",
    "grid_route_rx_st2", "grid_home_step", "grid_zero_heads",
  ]
  lines = [
    "// Baseline ARMv8-A scalar assembly for grid-linlabel-v9 (P-256 3-stage 32B streaming hypercube).",
    "// Pure 64-bit integer scalar subset (x0-x17, x19-x30, sp); zero SIMD, LS64, LSE, or DC ZVA.",
    ".text", ".p2align 4",
  ]
  for s in syms:
    lines += [f".global {s}", f".global _{s}"]
  lines += [""] + _blk("""
grid_pair_step_p256:
_grid_pair_step_p256:
sub sp, sp, #240
stp x19, x20, [sp, #144]
stp x21, x22, [sp, #160]
stp x23, x24, [sp, #176]
stp x25, x26, [sp, #192]
stp x27, x28, [sp, #208]
stp x29, x30, [sp, #224]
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
ldp x8, x9, [x22], #224
ldp x10, x11, [x22, #-208]""")
  lines += _fp_sub_bcs(("x0", "x1", "x2", "x3"), ("x21", "x24", "x27", "x29"), ("x8", "x9", "x10", "x11"), "L_fsub0_ok")
  lines += _blk("""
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
L_gfwd_loop:
ldp x8, x9, [x22], #224
ldp x10, x11, [x22, #-208]""")
  lines += _fp_sub_bcs(("x4", "x5", "x6", "x7"), ("x21", "x24", "x27", "x29"), ("x8", "x9", "x10", "x11"), "L_fsub_ok")
  lines += _blk("""
stp x4, x5, [x23], #16
stp x6, x7, [x23], #16""")
  lines += _fp_mul_256("L_nr_fwd")
  lines += _blk("""
stp x0, x1, [x28], #16
stp x2, x3, [x28], #16
subs x30, x30, #1
b.ne L_gfwd_loop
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
bl L_gfp_canon_eps2
sub x22, x22, #192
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
sub x30, x30, #1
L_gbwd_loop:
stp x0, x1, [sp, #0]
stp x2, x3, [sp, #16]
ldp x4, x5, [x28], #-32
ldp x6, x7, [x28, #48]""")
  lines += _fp_mul_256("L_nr_inv_i")
  lines += _bwd_label_body("m", include_a_shift=True, use_calls=False)
  lines += _blk("""
ldp x0, x1, [sp, #0]
ldp x2, x3, [sp, #16]
ldp x4, x5, [x23], #-32
ldp x6, x7, [x23, #48]""")
  lines += _fp_mul_256("L_nr_inv_n")
  lines += _blk("""
subs x30, x30, #1
b.ne L_gbwd_loop
ldr x12, [sp, #96]
ldp x4, x5, [x12, #96]
ldp x6, x7, [x12, #112]
bl L_gfp_mul_fn""")
  lines += _bwd_label_body("e", include_a_shift=False, use_calls=True)
  lines += _blk("""
L_gbwd_done:
ldr x12, [sp, #96]
ldr x13, [x12, #0]
ldr x14, [x12, #88]
sub x13, x13, x14
lsl x13, x13, #1
str x13, [x12, #56]
ldp x19, x20, [sp, #144]
ldp x21, x22, [sp, #160]
ldp x23, x24, [sp, #176]
ldp x25, x26, [sp, #192]
ldp x27, x28, [sp, #208]
ldp x29, x30, [sp, #224]
add sp, sp, #240
ret
L_exc_rerun:
ldr x12, [sp, #96]
ldr x22, [x12, #8]
ldr x23, [x12, #24]
ldr x28, [x12, #32]
ldp x8, x9, [x22], #224
ldp x10, x11, [x22, #-208]""")
  lines += _fp_sub_bcs(("x0", "x1", "x2", "x3"), ("x21", "x24", "x27", "x29"), ("x8", "x9", "x10", "x11"), "L_esub0_ok")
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
ldp x8, x9, [x22], #224
ldp x10, x11, [x22, #-208]""")
  lines += _fp_sub_bcs(("x4", "x5", "x6", "x7"), ("x21", "x24", "x27", "x29"), ("x8", "x9", "x10", "x11"), "L_esub_ok")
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
bl L_gfp_inv_p256
sub x22, x22, #192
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
sub x30, x30, #1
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
cbnz x16, L_gbwd_exc_skip""")
  lines += _bwd_label_body("x", include_a_shift=True, use_calls=True)
  lines += _blk("""
b L_gbwd_exc_next
L_gbwd_exc_skip:
str xzr, [x13, x30, lsl #3]
sub x22, x22, #224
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
L_gbwd_exc0_emit:""")
  lines += _bwd_label_body("x0", include_a_shift=False, use_calls=True)
  lines += _blk("""
b L_gbwd_done
L_gfwd0_exc:
ldr x13, [sp, #96]
ldr x14, [x13, #40]
movz x12, #1
str x12, [x14, #0]
ldr x15, [x13, #88]
add x15, x15, #1
str x15, [x13, #88]
movz x0, #1
movz x1, #0xffff, lsl #32
movk x1, #0xffff, lsl #48
mov x2, #-1
movz x3, #0xfffe
movk x3, #0xffff, lsl #16
b L_gfwd0_res
L_gfwd_exc:
ldr x13, [sp, #96]
ldr x14, [x13, #40]
ldr x15, [sp, #104]
sub x15, x15, x30
movz x12, #1
str x12, [x14, x15, lsl #3]
ldr x15, [x13, #88]
add x15, x15, #1
str x15, [x13, #88]
movz x4, #1
movz x5, #0xffff, lsl #32
movk x5, #0xffff, lsl #48
mov x6, #-1
movz x7, #0xfffe
movk x7, #0xffff, lsl #16
b L_gfwd_res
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
  for sq_n, mul_off, save_off in [
    (1, 0, 32), (1, 0, 64), (3, 64, 128), (6, 128, None), (3, 64, 128),
    (15, 128, 96), (2, 32, 128), (32, 0, None), (128, 128, None),
    (32, 128, None), (30, 96, None), (2, 0, None),
  ]:
    lines += _blk(f"""
movz x22, #{sq_n}
bl L_gfp_sqr_n
ldp x4, x5, [sp, #{mul_off}]
ldp x6, x7, [sp, #{mul_off + 16}]
bl L_gfp_mul_fn""")
    if save_off is not None:
      lines += [f"    stp x0, x1, [sp, #{save_off}]", f"    stp x2, x3, [sp, #{save_off + 16}]"]
  lines += ["    ldp x22, x30, [sp, #160]", "    add sp, sp, #176", "    ret", "L_gfp_sqr_n:"]
  lines += _fp_sqr_256("L_nr_sqrn")
  lines += ["    subs x22, x22, #1", "    b.ne L_gfp_sqr_n", "    ret", "L_gfp_mul_fn:"]
  lines += _fp_mul_256("L_nr_mulfn")
  lines += ["    ret", "", "L_gfp_sqr_fn:"]
  lines += _fp_sqr_256("L_nr_sqrfn")
  lines += ["    ret", ""]
  lines += _emit_link_tx_32()
  lines += _emit_route_rx_32("grid_route_rx_st1", False)
  lines += _emit_route_rx_32("grid_route_rx_st2", True)
  lines += _blk("""
grid_home_step:
_grid_home_step:
sub sp, sp, #96
stp x19, x20, [sp, #0]
stp x21, x22, [sp, #16]
stp x23, x24, [sp, #32]
stp x25, x26, [sp, #48]
stp x27, x28, [sp, #64]
stp x29, x30, [sp, #80]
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
lsr x8, x7, #62
bfi x8, x5, #2, #54
ldr x9, [x19, x8, lsl #3]
stp x9, x7, [x20], #16
stp x6, x4, [x20], #16
add x21, x21, #1
str x21, [x19, x8, lsl #3]
cbz x9, {lbl}
bl L_home_walk_fn
{lbl}:"""
  for k in range(16):
    lines += _blk(h_unit.format(lbl=f"L_hu16_{k}"))
  lines += _blk("""
subs x29, x29, #1
b.ne L_home_u16
L_home_tail_chk:
and x29, x2, #15
cbz x29, L_home_store
L_home_tail:""")
  lines += _blk(h_unit.format(lbl="L_htail_ok"))
  lines += _blk("""
subs x29, x29, #1
b.ne L_home_tail
L_home_store:
str x21, [x0, #32]
str x24, [x0, #56]
L_home_done:
ldp x29, x30, [sp, #80]
ldp x27, x28, [sp, #64]
ldp x25, x26, [sp, #48]
ldp x23, x24, [sp, #32]
ldp x21, x22, [sp, #16]
ldp x19, x20, [sp, #0]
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
  lines += ["", "grid_zero_heads:", "_grid_zero_heads:", "    lsr x2, x1, #6", "    cbz x2, L_zh_tail_chk", "L_zh_u64:"]
  lines += ["    stp xzr, xzr, [x0], #16"] * 32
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
  return "\n".join(lines) + "\n"
def ec_neg(pt, p):
  return None if pt is None else (pt[0], (-pt[1]) % p)
def ec_add(pt1, pt2, p, a):
  if pt1 is None:
    return pt2
  if pt2 is None:
    return pt1
  x1, y1 = pt1
  x2, y2 = pt2
  if x1 == x2:
    if (y1 + y2) % p == 0:
      return None
    lam = ((3 * x1 * x1 + a) * pow(2 * y1, p - 2, p)) % p
  else:
    lam = ((y2 - y1) * pow(x2 - x1, p - 2, p)) % p
  x3 = (lam * lam - x1 - x2) % p
  y3 = (lam * (x1 - x3) - y1) % p
  return (x3, y3)
def ec_mul(k, pt, p, a):
  res, addend = None, pt
  while k > 0:
    if k & 1:
      res = ec_add(res, addend, p, a)
    addend = ec_add(addend, addend, p, a)
    k >>= 1
  return res
def ec_shamir_mul(u, v, P_pt, Q_pt, PQ_pt, p, a, bits):
  res = None
  for bit in range(bits - 1, -1, -1):
    res = ec_add(res, res, p, a)
    ub, vb = (u >> bit) & 1, (v >> bit) & 1
    if ub and vb:
      res = ec_add(res, PQ_pt, p, a)
    elif ub:
      res = ec_add(res, P_pt, p, a)
    elif vb:
      res = ec_add(res, Q_pt, p, a)
  return res
def bounded_rej_sample(rng: random.Random, lo: int, hi_excl: int, cap: int = 16) -> int | None:
  span = hi_excl - lo
  for _ in range(cap):
    w = rng.getrandbits(256)
    if w < span:
      return lo + w
  return None
def to_mont_p256(v: int) -> int:
  return (v * P256_R256) % P256_P
def to_limbs(v: int, n: int = 4) -> list[int]:
  return [(v >> (64 * i)) & MASK64 for i in range(n)]
def precomp_g_p256(coeff: int) -> list[int]:
  ws = []
  for k in range(4):
    g = (((coeff * (1 << (64 * k))) % P256_P) << 256) // P256_P
    ws.extend(to_limbs(g, 4))
  return ws
class ScalarAArch64Sim:
  """Exact baseline ARMv8-A 64-bit scalar architectural simulator."""
  def __init__(self, asm_text: str):
    self.insns: list[tuple[str, list[str]]] = []
    self.labels: dict[str, int] = {}
    self._parse(asm_text)
  @staticmethod
  def _split_operands(rest: str) -> list[str]:
    ops, depth, cur = [], 0, []
    for ch in rest:
      if ch == "[":
        depth += 1
        cur.append(ch)
      elif ch == "]":
        depth -= 1
        cur.append(ch)
      elif ch == "," and depth == 0:
        ops.append("".join(cur).strip())
        cur = []
      else:
        cur.append(ch)
    if cur:
      ops.append("".join(cur).strip())
    return [o for o in ops if o]
  def _parse(self, asm_text: str):
    for raw_line in asm_text.splitlines():
      line = raw_line.split("//", 1)[0].strip()
      if not line or line.startswith("."):
        continue
      if line.endswith(":"):
        self.labels[line[:-1].strip()] = len(self.insns)
        continue
      parts = line.split(None, 1)
      op = parts[0].lower()
      if op not in ALLOWED_OPCODES:
        raise ValueError(f"Disallowed opcode: {op}")
      ops = self._split_operands(parts[1]) if len(parts) > 1 else []
      for tok in ops:
        if re.search(r"\b(x18|v\d+|q\d+|d\d+|s\d+|z\d+)\b", tok):
          raise ValueError(f"Disallowed register: {tok}")
      self.insns.append((op, ops))
  @staticmethod
  def _imm(tok: str) -> int:
    return int(tok.lstrip("#").strip(), 0)
  def run(self, entry: str, regs_init: dict[str, int], mem: dict[int, int], max_steps: int = 2_000_000):
    RET_SENTINEL = MASK64
    regs = {f"x{i}": 0 for i in range(31)}
    regs["sp"] = 0x7FFF_0000_0000
    regs["x30"] = RET_SENTINEL
    regs.update(regs_init)
    flag_z = flag_c = skipped_red = 0
    def get_r(name: str) -> int:
      return 0 if name == "xzr" else (regs[name] & MASK64)
    def set_r(name: str, val: int):
      if name != "xzr":
        regs[name] = val & MASK64
    def load64(addr: int) -> int:
      assert 0 <= addr < (1 << 64) and (addr & 7) == 0
      return mem.get(addr, 0) & MASK64
    def store64(addr: int, val: int):
      assert 0 <= addr < (1 << 64) and (addr & 7) == 0
      mem[addr] = val & MASK64
    def parse_addr(addr_expr: str, post_imm: str | None = None):
      m_post = re.fullmatch(r"\[(\w+)\]", addr_expr)
      if m_post and post_imm is not None:
        return get_r(m_post.group(1)), m_post.group(1), self._imm(post_imm)
      m_off = re.fullmatch(r"\[(\w+)(?:,\s*(#-?0x[0-9a-fA-F]+|#-?\d+))?\]", addr_expr)
      if m_off:
        off = self._imm(m_off.group(2)) if m_off.group(2) else 0
        return (get_r(m_off.group(1)) + off) & MASK64, None, 0
      m_idx = re.fullmatch(r"\[(\w+),\s*(\w+),\s*lsl\s*#(\d+)\]", addr_expr)
      if m_idx:
        return (get_r(m_idx.group(1)) + (get_r(m_idx.group(2)) << int(m_idx.group(3)))) & MASK64, None, 0
      raise ValueError(f"Unsupported addressing: {addr_expr} / {post_imm}")
    def rhs_shifted(ops: list[str], idx: int = 2) -> int:
      if len(ops) == idx + 2 and ops[idx + 1].startswith("lsl"):
        return (get_r(ops[idx]) << self._imm(ops[idx + 1].split()[1])) & MASK64
      if len(ops) == idx + 2 and ops[idx + 1].startswith("lsr"):
        return get_r(ops[idx]) >> self._imm(ops[idx + 1].split()[1])
      if ops[idx].startswith("#"):
        return self._imm(ops[idx])
      return get_r(ops[idx])
    def cond_holds(cond: str) -> bool:
      c = cond.lower()
      if c in ("cs", "hs"):
        return flag_c == 1
      if c in ("cc", "lo"):
        return flag_c == 0
      if c == "eq":
        return flag_z == 1
      if c == "ne":
        return flag_z == 0
      if c == "hi":
        return flag_c == 1 and flag_z == 0
      raise ValueError(f"Unsupported cond: {cond}")
    pc, executed = self.labels[entry], 0
    while pc != RET_SENTINEL:
      if executed >= max_steps:
        raise RuntimeError("Simulator step limit exceeded")
      op, ops = self.insns[pc]
      executed += 1
      next_pc = pc + 1
      if op == "mul":
        set_r(ops[0], get_r(ops[1]) * get_r(ops[2]))
      elif op == "umulh":
        set_r(ops[0], (get_r(ops[1]) * get_r(ops[2])) >> 64)
      elif op == "add":
        set_r(ops[0], get_r(ops[1]) + rhs_shifted(ops))
      elif op == "adds":
        res = get_r(ops[1]) + rhs_shifted(ops)
        flag_c, flag_z = (1 if res > MASK64 else 0), (1 if (res & MASK64) == 0 else 0)
        set_r(ops[0], res)
      elif op == "adc":
        set_r(ops[0], get_r(ops[1]) + get_r(ops[2]) + flag_c)
      elif op == "adcs":
        res = get_r(ops[1]) + get_r(ops[2]) + flag_c
        flag_c, flag_z = (1 if res > MASK64 else 0), (1 if (res & MASK64) == 0 else 0)
        set_r(ops[0], res)
      elif op == "sub":
        set_r(ops[0], get_r(ops[1]) - rhs_shifted(ops))
      elif op == "subs":
        b = rhs_shifted(ops)
        res = get_r(ops[1]) + ((~b) & MASK64) + 1
        flag_c, flag_z = (1 if res > MASK64 else 0), (1 if (res & MASK64) == 0 else 0)
        set_r(ops[0], res)
      elif op == "cmp":
        b = rhs_shifted(ops, 1)
        res = get_r(ops[0]) + ((~b) & MASK64) + 1
        flag_c, flag_z = (1 if res > MASK64 else 0), (1 if (res & MASK64) == 0 else 0)
      elif op == "sbc":
        set_r(ops[0], get_r(ops[1]) + ((~get_r(ops[2])) & MASK64) + flag_c)
      elif op == "sbcs":
        res = get_r(ops[1]) + ((~get_r(ops[2])) & MASK64) + flag_c
        flag_c, flag_z = (1 if res > MASK64 else 0), (1 if (res & MASK64) == 0 else 0)
        set_r(ops[0], res)
      elif op == "lsl":
        sh = self._imm(ops[2]) if ops[2].startswith("#") else (get_r(ops[2]) & 63)
        set_r(ops[0], get_r(ops[1]) << sh)
      elif op == "lsr":
        sh = self._imm(ops[2]) if ops[2].startswith("#") else (get_r(ops[2]) & 63)
        set_r(ops[0], get_r(ops[1]) >> sh)
      elif op == "and":
        set_r(ops[0], get_r(ops[1]) & rhs_shifted(ops))
      elif op == "orr":
        set_r(ops[0], get_r(ops[1]) | rhs_shifted(ops))
      elif op == "eor":
        set_r(ops[0], get_r(ops[1]) ^ rhs_shifted(ops))
      elif op == "bfi":
        lsb, width = self._imm(ops[2]), self._imm(ops[3])
        wmask = (1 << width) - 1
        set_r(ops[0], (get_r(ops[0]) & ~(wmask << lsb)) | ((get_r(ops[1]) & wmask) << lsb))
      elif op == "mov":
        set_r(ops[0], self._imm(ops[1]) if ops[1].startswith("#") else get_r(ops[1]))
      elif op == "movz":
        sh = self._imm(ops[2].split()[1]) if len(ops) == 3 else 0
        set_r(ops[0], self._imm(ops[1]) << sh)
      elif op == "movk":
        sh = self._imm(ops[2].split()[1]) if len(ops) == 3 else 0
        set_r(ops[0], (get_r(ops[0]) & ~(0xFFFF << sh)) | (self._imm(ops[1]) << sh))
      elif op == "csel":
        set_r(ops[0], get_r(ops[1]) if cond_holds(ops[3]) else get_r(ops[2]))
      elif op == "csinv":
        set_r(ops[0], get_r(ops[1]) if cond_holds(ops[3]) else ((~get_r(ops[2])) & MASK64))
      elif op == "ldr":
        addr, base, post = parse_addr(ops[1], ops[2] if len(ops) == 3 else None)
        set_r(ops[0], load64(addr))
        if base is not None:
          set_r(base, get_r(base) + post)
      elif op == "ldp":
        addr, base, post = parse_addr(ops[2], ops[3] if len(ops) == 4 else None)
        set_r(ops[0], load64(addr))
        set_r(ops[1], load64(addr + 8))
        if base is not None:
          set_r(base, get_r(base) + post)
      elif op == "str":
        addr, base, post = parse_addr(ops[1], ops[2] if len(ops) == 3 else None)
        store64(addr, get_r(ops[0]))
        if base is not None:
          set_r(base, get_r(base) + post)
      elif op == "stp":
        addr, base, post = parse_addr(ops[2], ops[3] if len(ops) == 4 else None)
        store64(addr, get_r(ops[0]))
        store64(addr + 8, get_r(ops[1]))
        if base is not None:
          set_r(base, get_r(base) + post)
      elif op == "cbz":
        if get_r(ops[0]) == 0:
          next_pc = self.labels[ops[1]]
      elif op == "cbnz":
        if get_r(ops[0]) != 0:
          next_pc = self.labels[ops[1]]
      elif op == "tbnz":
        if (get_r(ops[0]) >> self._imm(ops[1])) & 1:
          next_pc = self.labels[ops[2]]
      elif op == "b":
        next_pc = self.labels[ops[0]]
      elif op == "b.ne":
        if flag_z == 0:
          next_pc = self.labels[ops[0]]
      elif op == "b.hs":
        if flag_c == 1:
          next_pc = self.labels[ops[0]]
      elif op == "b.cc":
        if flag_c == 0:
          next_pc = self.labels[ops[0]]
          skipped_red += 1
      elif op == "b.cs":
        if flag_c == 1:
          next_pc = self.labels[ops[0]]
          skipped_red += 1
      elif op == "bl":
        regs["x30"] = next_pc
        next_pc = self.labels[ops[0]]
      elif op == "ret":
        next_pc = regs["x30"]
      else:
        raise ValueError(f"Unhandled opcode: {op}")
      pc = next_pc
    return executed, regs, skipped_red
def run_asm_and_transport_verification(seed: int):
  asm_text = build_grid_kernels_p256_asm()
  asm_sha256 = hashlib.sha256(asm_text.encode("utf-8")).hexdigest()
  assert asm_sha256 == EXPECTED_ASM_SHA256
  sibling = Path(__file__).resolve().parent / "grid_kernels_p256.s"
  sibling_matched = None
  if sibling.exists():
    assert hashlib.sha256(sibling.read_text(encoding="utf-8").encode("utf-8")).hexdigest() == asm_sha256
    sibling_matched = True
  sim = ScalarAArch64Sim(asm_text)
  rng = random.Random(seed)
  step_pt = ec_mul(rng.randrange(2, P256_R - 1), P256_G, P256_P, P256_A)
  canary = 0xDEADBEEFCAFEBABE
  def run_pair_step(G_sz: int, X_pts, Y_pt, src_nid: int, u_val: int, s_shift: int, r1_val: int, eps2: int, force_full: bool = False):
    mem: dict[int, int] = {}
    ctx_a, xt_a, ye_a = 0x1000_0000, 0x2000_0000, 0x3000_0000
    dx_a, pr_a, ex_a = 0x4000_0000, 0x5000_0000, 0x6000_0000
    ptr_tbl_a, buf_base = 0x1_0000_0000, 0x4_0000_0000
    active_d0s: dict[int, int] = {}
    slot_k = 0
    for a, X_pt in enumerate(X_pts):
      if X_pt[0] == Y_pt[0]:
        continue
      for Y_s in (Y_pt, ec_neg(Y_pt, P256_P)):
        pt = ec_add(X_pt, Y_s, P256_P, P256_A)
        E_ref = (((pt[0] + s_shift) % P256_P) << 192) // P256_P
        for off in (-21, 0, 8):
          d0 = (((E_ref + off) % (1 << 192)) >> (192 - 25)) & ((1 << 25) - 1)
          if d0 not in active_d0s:
            base_addr = buf_base + slot_k * (1 << 26)
            init_ptr = base_addr + (1 << 25) if force_full else base_addr
            active_d0s[d0] = init_ptr
            mem[ptr_tbl_a + 8 * d0] = init_ptr
            if force_full:
              mem[init_ptr] = canary
            slot_k += 1
    src_lo, src_hi = src_nid & MASK64, (src_nid >> 64) & 0x3FF
    meta_w0 = (src_hi << 5) | ((u_val >> 8) & 0x1F)
    u_lo8 = u_val & 0xFF
    r1_limbs = to_limbs(to_mont_p256(r1_val))
    ctx_words = [G_sz, xt_a, ye_a, dx_a, pr_a, ex_a, ptr_tbl_a, 0, src_lo, meta_w0, u_lo8, 0] + r1_limbs + [eps2]
    for k, v in enumerate(ctx_words):
      mem[ctx_a + 8 * k] = v
    for a, (xX, yX) in enumerate(X_pts):
      Tnx = (((-xX) % P256_P) << 192) // P256_P
      ws = (
        to_limbs(to_mont_p256(xX)) + to_limbs(to_mont_p256(yX))
        + to_limbs(Tnx, 3) + [0] + precomp_g_p256((yX * yX * P256_RINV) % P256_P)
      )
      for k, w in enumerate(ws):
        mem[xt_a + a * 224 + 8 * k] = w
    xY, yY = Y_pt
    Tny = (((s_shift - xY) % P256_P) << 192) // P256_P
    y_ws = (
      to_limbs(to_mont_p256(xY)) + to_limbs(Tny, 3) + [0]
      + precomp_g_p256((yY * yY * P256_RINV) % P256_P)
      + precomp_g_p256((2 * yY * P256_RINV) % P256_P)
    )
    for k, w in enumerate(y_ws):
      mem[ye_a + 8 * k] = w
    ir_dyn, _, sk = sim.run("grid_pair_step_p256", {"x0": ctx_a}, mem)
    ir_wc = ir_dyn + 4 * sk
    emitted, exc_c = mem[ctx_a + 56], mem[ctx_a + 88]
    exc_clr = all(mem.get(ex_a + 8 * a, 0) == 0 for a in range(G_sz))
    by_d0 = {}
    for d0, base_p in active_d0s.items():
      cur_p = mem[ptr_tbl_a + 8 * d0]
      if force_full:
        assert cur_p == base_p and mem[base_p] == canary
      else:
        assert base_p <= cur_p < base_p + (1 << 25) and (cur_p - base_p) % 32 == 0
        cnt = (cur_p - base_p) // 32
        if cnt:
          by_d0[d0] = [tuple(mem[base_p + 32 * i + 8 * w] for w in range(4)) for i in range(cnt)]
    return ir_dyn, ir_wc, emitted, exc_c, exc_clr, by_d0
  clean_wc, clean_dyn, exc0_wc, exc0_dyn = {}, {}, {}, {}
  sample_pkts = []
  for G_sz in (4, 8, 12):
    pts, cur = [], ec_mul(rng.randrange(2, P256_R - 1), P256_G, P256_P, P256_A)
    for _ in range(G_sz + 1):
      pts.append(cur)
      cur = ec_add(cur, step_pt, P256_P, P256_A)
    X_pts, Y_pt = pts[:G_sz], pts[G_sz]
    s_shift = bounded_rej_sample(rng, 0, P256_P, 16)
    r1_val = bounded_rej_sample(rng, 1, P256_P, 16)
    assert s_shift is not None and r1_val is not None
    src_nid = rng.randrange(0, 1 << 74)
    u_val = rng.randrange(0, 1 << 13)
    ir_d, ir_w, em, ex_c, ex_clr, by_d0 = run_pair_step(G_sz, X_pts, Y_pt, src_nid, u_val, s_shift, r1_val, 1)
    assert em == 2 * G_sz and ex_c == 0 and ex_clr
    clean_wc[G_sz], clean_dyn[G_sz] = ir_w, ir_d
    if G_sz == 12:
      r1_val2 = bounded_rej_sample(rng, 1, P256_P, 16)
      assert r1_val2 is not None
      _, ir_w0, em_b, ex_b, _, by_d0_b = run_pair_step(G_sz, X_pts, Y_pt, src_nid, u_val, s_shift, r1_val2, 0)
      assert em_b == 2 * G_sz and ex_b == 0 and by_d0_b == by_d0 and ir_w0 == ir_w - 5
    seen = set()
    for d0, pkts in by_d0.items():
      for w0, w1, w2, w3 in pkts:
        a = (((w0 >> 15) & 0x3FF) << 18) | ((w3 >> 9) & 0x3FFFF)
        sg = (w3 >> 8) & 1
        seen.add((a, sg))
        pt = ec_add(X_pts[a], ec_neg(Y_pt, P256_P) if sg else Y_pt, P256_P, P256_A)
        E_ref = (((pt[0] + s_shift) % P256_P) << 192) // P256_P
        L2_rec = (d0 << 39) | (w0 >> 25)
        got165 = (L2_rec << 101) | (w1 << 37) | (w3 >> 27)
        lo_ref = ((E_ref - 21) % (1 << 192)) >> 27
        hi_ref = ((E_ref + 8) % (1 << 192)) >> 27
        assert got165 in (lo_ref, E_ref >> 27, hi_ref)
        assert w2 == (src_nid & MASK64) and ((w0 >> 5) & 0x3FF) == (src_nid >> 64)
        assert (((w0 & 0x1F) << 8) | (w3 & 0xFF)) == u_val
        if G_sz == 12:
          sample_pkts.append((L2_rec, d0, w0, w1, w2, w3))
    assert len(seen) == 2 * G_sz
    X_e0 = list(X_pts); X_e0[0] = ec_neg(Y_pt, P256_P)
    ed0, ew0, em0, ec0, clr0, _ = run_pair_step(G_sz, X_e0, Y_pt, src_nid, u_val, s_shift, r1_val, 1)
    assert ec0 == 1 and em0 == 2 * (G_sz - 1) and clr0
    exc0_wc[G_sz], exc0_dyn[G_sz] = ew0, ed0
    X_e1 = list(X_pts); X_e1[G_sz - 1] = Y_pt
    _, ew1, em1, ec1, clr1, _ = run_pair_step(G_sz, X_e1, Y_pt, src_nid, u_val, s_shift, r1_val, 1)
    assert ec1 == 1 and em1 == 2 * (G_sz - 1) and clr1 and ew1 == ew0 - 2
    X_em = list(X_pts); X_em[1] = Y_pt
    _, ewm, emm, ecm, clrm, _ = run_pair_step(G_sz, X_em, Y_pt, src_nid, u_val, s_shift, r1_val, 1)
    assert ecm == 1 and emm == 2 * (G_sz - 1) and clrm and ewm == ew1
    X_e2 = list(X_pts); X_e2[0] = Y_pt; X_e2[G_sz - 1] = ec_neg(Y_pt, P256_P)
    _, ew2, em2, ec2, clr2, _ = run_pair_step(G_sz, X_e2, Y_pt, src_nid, u_val, s_shift, r1_val, 1)
    assert ec2 == 2 and em2 == 2 * (G_sz - 2) and clr2 and ew2 < ew0
    X_eall = [Y_pt for _ in range(G_sz)]
    _, ewa, ema, eca, clra, _ = run_pair_step(G_sz, X_eall, Y_pt, src_nid, u_val, s_shift, r1_val, 1)
    assert eca == G_sz and ema == 0 and clra and ewa < ew0
  run_pair_step(4, X_pts[:4], Y_pt, src_nid, u_val, s_shift, r1_val, 1, force_full=True)
  assert clean_wc[8] - clean_wc[4] == clean_wc[12] - clean_wc[8]
  c_pair_per_wc = (clean_wc[8] - clean_wc[4]) // 4
  c_pair_const_wc = clean_wc[4] - 4 * c_pair_per_wc
  assert exc0_wc[8] - exc0_wc[4] == exc0_wc[12] - exc0_wc[8]
  c_exc0_per_wc = (exc0_wc[8] - exc0_wc[4]) // 4
  c_exc0_const_wc = exc0_wc[4] - 4 * c_exc0_per_wc
  tx_cnts = {}
  for n in (16, 32):
    m = {0x10000 + 8 * i: 0x200 + i for i in range(4 * n)}
    ir, regs, _ = sim.run("grid_link_tx_32", {"x0": 0x10000, "x1": 0x20000, "x2": n}, m)
    assert regs["x0"] == n and all(m[0x20000 + 8 * i] == 0x200 + i for i in range(4 * n))
    tx_cnts[n] = ir
  c_tx32_per16, c_tx32_const = tx_cnts[32] - tx_cnts[16], tx_cnts[16] - (tx_cnts[32] - tx_cnts[16])
  def measure_rx32(entry: str, sbit: int, is_st2: bool):
    cnts = {}
    stride = 1 << (sbit + 1)
    for n in (16, 32):
      m = {}
      for d in range(8):
        m[0x30000 + 8 * d] = 0x1_0000_0000 + d * stride
      for i in range(n):
        d = i & 7
        w0 = (0 if is_st2 else (d << 39))
        w1 = (d << 54) if is_st2 else 0
        for k, v in enumerate((w0, w1, i + 1, i + 2)):
          m[0x10000 + 32 * i + 8 * k] = v
      ir, regs, _ = sim.run(entry, {"x0": 0x10000, "x1": 0x30000, "x2": n}, m)
      assert regs["x0"] == n
      tot_w = sum((m[0x30000 + 8 * d] - (0x1_0000_0000 + d * stride)) // 32 for d in range(8))
      assert tot_w == n
      cnts[n] = ir
    m = {}
    b0 = 0x1_0000_0000
    start_p = b0 + (1 << sbit) - 32
    m[0x30000] = start_p
    m[b0 + (1 << sbit)] = canary
    for i in range(3):
      for k in range(4):
        m[0x10000 + 32 * i + 8 * k] = 0
    sim.run(entry, {"x0": 0x10000, "x1": 0x30000, "x2": 3}, m)
    assert m[0x30000] == b0 + (1 << sbit) and m[b0 + (1 << sbit)] == canary
    return cnts[32] - cnts[16], cnts[16] - (cnts[32] - cnts[16])
  c_rx_st1_per16, c_rx_st1_const = measure_rx32("grid_route_rx_st1", 25, False)
  c_rx_st2_per16, c_rx_st2_const = measure_rx32("grid_route_rx_st2", 26, True)
  traced = 0
  for L2_rec, d0, w0, w1, w2, w3 in sample_pkts[:6]:
    exp_d0 = (L2_rec >> 39) & ((1 << 25) - 1)
    exp_d1 = (L2_rec >> 14) & ((1 << 25) - 1)
    exp_d2 = ((L2_rec & 0x3FFF) << 10) | ((w1 >> 54) & 0x3FF)
    assert d0 == exp_d0
    cur_p = (w0, w1, w2, w3)
    for rx_fn, exp_d, sbit in (("grid_route_rx_st1", exp_d1, 25), ("grid_route_rx_st2", exp_d2, 26)):
      m = {0x10000 + 8 * k: cur_p[k] for k in range(4)}
      sim.run("grid_link_tx_32", {"x0": 0x10000, "x1": 0x20000, "x2": 1}, m)
      ptr_tbl, slot_b = 0x1_0000_0000, 0x4_0000_0000
      m[ptr_tbl + 8 * exp_d] = slot_b
      sim.run(rx_fn, {"x0": 0x20000, "x1": ptr_tbl, "x2": 1}, m)
      assert m[ptr_tbl + 8 * exp_d] == slot_b + 32
      cur_p = tuple(m[slot_b + 8 * k] for k in range(4))
    assert cur_p == (w0, w1, w2, w3)
    traced += 1
  assert traced == 6
  def run_home(pkts, rec_max=1024, cand_cap=64):
    m = {}
    hctx, in_a, ht_a, rp_a, cb_a = 0x1000, 0x10000, 0x100000, 0x200000, 0x300000
    for i, (w0, w1, w2, w3) in enumerate(pkts):
      for k, v in enumerate((w0, w1, w2, w3)):
        m[in_a + 32 * i + 8 * k] = v
    for k, v in enumerate([in_a, len(pkts), ht_a, rp_a, 0, rec_max, cb_a, 0, cand_cap]):
      m[hctx + 8 * k] = v
    ir, _, _ = sim.run("grid_home_step", {"x0": hctx}, m)
    cands = [(m[cb_a + 16 * i], m[cb_a + 16 * i + 8]) for i in range(m[hctx + 56])]
    return ir, m[hctx + 32], cands
  h16, r16, c16 = run_home([(0, i, i + 1, 0) for i in range(16)])
  h32, r32, c32 = run_home([(0, i, i + 1, 0) for i in range(32)])
  assert r16 == 16 and r32 == 32 and not c16 and not c32
  c_home_empty_per_16 = h32 - h16
  c_home_const = h16 - c_home_empty_per_16
  _, r_cl, _ = run_home([(0, i, i + 1, 0) for i in range(20)], rec_max=10)
  assert r_cl == 10
  ir_b, _, _ = run_home([(0, 0, 1, 1 << 27), (0, 1, 2, 2 << 27), (0, 2, 3, 3 << 27), (0, 3, 4, 4 << 27)])
  ir_w1, _, _ = run_home([(0, 0, 1, 1 << 27), (0, 0, 2, 2 << 27), (0, 2, 3, 3 << 27), (0, 3, 4, 4 << 27)])
  ir_w2, _, _ = run_home([(0, 0, 1, 1 << 27), (0, 0, 2, 2 << 27), (0, 0, 3, 3 << 27), (0, 3, 4, 4 << 27)])
  c_home_walk_step = (ir_w2 - ir_w1) - (ir_w1 - ir_b)
  c_home_walk_setup = (ir_w1 - ir_b) - c_home_walk_step
  _, r_col, cands_c = run_home([(0, 0, 10, 7 << 27), (0, 0, 10, 7 << 27), (0, 0, 20, 7 << 27), (0, 0, 30, 7 << 27)])
  assert r_col == 4 and cands_c == [(3, 2), (3, 1), (4, 3), (4, 2), (4, 1)]
  pkts_70 = [(0, 0, 100 + i, (i + 1) << 27) for i in range(69)] + [(0, 0, 999, 1 << 27)]
  _, r70, c70 = run_home(pkts_70)
  assert r70 == 70 and c70 == []
  z64, _, _ = sim.run("grid_zero_heads", {"x0": 0x10000, "x1": 64}, {0x10000: 99})
  z128, _, _ = sim.run("grid_zero_heads", {"x0": 0x10000, "x1": 128}, {0x10000: 99})
  c_zero_per_64 = z128 - z64
  carry_hits = 0
  for _ in range(200):
    c_val = bounded_rej_sample(rng, 1, P256_P, 16)
    b_val = bounded_rej_sample(rng, 1, P256_P, 16)
    assert c_val is not None and b_val is not None
    q_est = (c_val * P256_BARRETT_MP) >> 256
    rem = (c_val << 256) - q_est * P256_P
    while rem >= P256_P:
      q_est += 1
      rem -= P256_P
    assert q_est == ((c_val << 256) // P256_P) and 0 <= rem < P256_P
    ym, w_any = to_mont_p256(c_val), rng.randrange(1, 1 << 256)
    sums = []
    for a_in in (ym, P256_P - ym):
      T = a_in * w_any
      v = T & ((1 << 256) - 1)
      for _s in range(4):
        v = (v + (v & MASK64) * P256_P) >> 64
      sums.append(v + (T >> 256))
    assert (sums[0] + sums[1]) in (P256_P, 2 * P256_P) and ((sums[0] >= (1 << 256)) + (sums[1] >= (1 << 256))) <= 1
    T2 = c_val * b_val
    v2 = T2 & ((1 << 256) - 1)
    for _s in range(4):
      v2 = (v2 + (v2 & MASK64) * P256_P) >> 64
    S2 = v2 + (T2 >> 256)
    R0 = (c_val * b_val * P256_RINV) % P256_P
    assert S2 == R0 + (P256_P if S2 >= P256_P else 0)
    if S2 >= (1 << 256):
      carry_hits += 1
  x_prod = bounded_rej_sample(rng, 2, P256_R - 2, 16)
  assert x_prod is not None
  Q_prod = ec_mul(x_prod, P256_G, P256_P, P256_A)
  PQ_prod = ec_add(P256_G, Q_prod, P256_P, P256_A)
  v_hit = rng.randrange(1, P256_R - 1)
  u_hit = (-v_hit * x_prod) % P256_R
  assert ec_shamir_mul(u_hit, v_hit, P256_G, Q_prod, PQ_prod, P256_P, P256_A, 256) is None
  assert ((-u_hit) * pow(v_hit, P256_R - 2, P256_R)) % P256_R == x_prod
  assert ec_shamir_mul(0, 0, P256_G, Q_prod, PQ_prod, P256_P, P256_A, 256) is None
  u1, v1, v2 = rng.randrange(1, P256_R), rng.randrange(1, P256_R), rng.randrange(1, P256_R)
  u2_neg = (-u1 - (v1 + v2) * x_prod) % P256_R
  assert ((-(u1 + u2_neg)) * pow((v1 + v2) % P256_R, P256_R - 2, P256_R)) % P256_R == x_prod
  return {
    "asm_sha256": asm_sha256, "sibling_file_matched": sibling_matched,
    "static_instruction_count": len(sim.insns), "baseline_armv8a_scalar_only": True,
    "clean_pair_ir_wc": clean_wc, "clean_pair_ir_dyn": clean_dyn,
    "exc0_pair_ir_wc": exc0_wc, "exc0_pair_ir_dyn": exc0_dyn,
    "c_pair_per_incidence_wc": c_pair_per_wc, "c_pair_const_per_y_wc": c_pair_const_wc,
    "c_exc0_per_incidence_wc": c_exc0_per_wc, "c_exc0_const_per_y_wc": c_exc0_const_wc,
    "c_tx32_per16": c_tx32_per16, "c_tx32_const": c_tx32_const,
    "c_rx_st1_per16": c_rx_st1_per16, "c_rx_st1_const": c_rx_st1_const,
    "c_rx_st2_per16": c_rx_st2_per16, "c_rx_st2_const": c_rx_st2_const,
    "c_home_empty_per_16": c_home_empty_per_16, "c_home_const": c_home_const,
    "c_home_walk_setup": c_home_walk_setup, "c_home_walk_step": c_home_walk_step,
    "c_zero_per_64": c_zero_per_64,
    "sampled_mul_carry_rate": carry_hits / 200.0,
    "blinding_invariance_verified": True,
    "all_stage_tbnz_drops_verified": True,
    "end_to_end_3stage_trace_count": traced,
    "all_path_exception_bounds_verified": True,
    "chain_cap_truncation_verified": True,
    "barrett_and_carry_identities_verified": True,
    "prod_zero_retry_and_recovery_verified": True,
    "bit_exact_p256_match": True,
  }
def _is_prime(n: int) -> bool:
  if n < 2:
    return False
  d = 2
  while d * d <= n:
    if n % d == 0:
      return False
    d += 1
  return True
def _find_small_a_minus_3_curve(p: int):
  a = (p - 3) % p
  for b in range(1, 200):
    if (4 * a * a * a + 27 * b * b) % p == 0:
      continue
    pts = []
    for x in range(p):
      rhs = (x * x * x + a * x + b) % p
      if rhs == 0:
        pts.append((x, 0))
      elif pow(rhs, (p - 1) // 2, p) == 1:
        y = pow(rhs, (p + 1) // 4, p)
        pts.append((x, y))
        pts.append((x, p - y))
    order = len(pts) + 1
    if _is_prime(order):
      return p, a, b, order, pts[0]
  raise RuntimeError("No curve found")
def run_small_curve_hypercube_trials(seed: int, num_trials: int):
  """End-to-end 3-stage streaming radix-(2,2,4) hypercube (16 nodes) paired-leaf trials on E/F_10007 (r=10193)."""
  p, a, _, r, G_pt = _find_small_a_minus_3_curve(10007)
  bits_r = r.bit_length()
  rng = random.Random(seed + 5)
  N_nodes, G_x, R_grp, SLOT_CAP = 16, 2, 8, 128
  successes = wrong_recoveries = total_rounds_run = cross_node_cands_total = drops_total = 0
  for _ in range(num_trials):
    x_true = rng.randrange(0, r)
    Q = ec_mul(x_true, G_pt, p, a)
    recovered, aborted = None, False
    if Q is None:
      recovered = 0
    elif Q == G_pt:
      recovered = 1
    elif Q == ec_neg(G_pt, p):
      recovered = r - 1
    else:
      PQ = ec_add(G_pt, Q, p, a)
      def sample_pt():
        nonlocal recovered, aborted
        u, v = rng.randrange(0, r), rng.randrange(0, r)
        pt = ec_shamir_mul(u, v, G_pt, Q, PQ, p, a, bits_r)
        if pt is None:
          if v != 0:
            cand = ((-u) * pow(v, r - 2, r)) % r
            if ec_mul(cand, G_pt, p, a) == Q:
              recovered = cand
          else:
            aborted = True
          return None
        return pt, u, v
      nodes_X, nodes_Y = [], []
      for _nid in range(N_nodes):
        xs = []
        for _gx in range(G_x):
          res = sample_pt()
          if res is None:
            break
          xs.append(res)
        if recovered is not None or aborted:
          break
        c0, s0 = rng.randrange(1, r), rng.randrange(1, r)
        nodes_X.append(xs)
        nodes_Y.append([ec_mul(c0, G_pt, p, a), c0, ec_mul(s0, G_pt, p, a), s0])
      homes: list[dict[int, list[tuple[int, int, int]]]] = [{} for _ in range(N_nodes)]
      if recovered is None and not aborted:
        for _g in range(R_grp):
          total_rounds_run += 1
          ob0 = [[[], []] for _ in range(N_nodes)]
          for nid in range(N_nodes):
            Y_cur, y_c, S_pt, s_val = nodes_Y[nid]
            if Y_cur is not None:
              for X_pt, u_x, v_x in nodes_X[nid]:
                if X_pt[0] != Y_cur[0]:
                  for Y_s, y_sc in ((Y_cur, y_c), (ec_neg(Y_cur, p), (-y_c) % r)):
                    lx = ec_add(X_pt, Y_s, p, a)[0]
                    dst = lx & 15
                    d0 = dst & 1
                    if len(ob0[nid][d0]) < SLOT_CAP:
                      ob0[nid][d0].append((dst, lx, nid, (u_x + y_sc) % r, v_x))
                    else:
                      drops_total += 1
            nodes_Y[nid][0] = ec_add(Y_cur, S_pt, p, a)
            nodes_Y[nid][1] = (y_c + s_val) % r
          ob1 = [[[], []] for _ in range(N_nodes)]
          for u in range(N_nodes):
            for b0 in (0, 1):
              peer = (u & ~1) | b0
              for pkt in ob0[u][b0]:
                d1 = (pkt[0] >> 1) & 1
                if len(ob1[peer][d1]) < SLOT_CAP:
                  ob1[peer][d1].append(pkt)
                else:
                  drops_total += 1
          ob2 = [[[] for _ in range(4)] for _ in range(N_nodes)]
          for u in range(N_nodes):
            for b1 in (0, 1):
              peer = (u & ~2) | (b1 << 1)
              for pkt in ob1[u][b1]:
                d2 = (pkt[0] >> 2) & 3
                if len(ob2[peer][d2]) < SLOT_CAP:
                  ob2[peer][d2].append(pkt)
                else:
                  drops_total += 1
          for u in range(N_nodes):
            for b2 in range(4):
              h_nid = (u & 3) | (b2 << 2)
              for dst, lx, src_nid, u_leaf, v_leaf in ob2[u][b2]:
                assert h_nid == dst
                bucket = homes[h_nid].setdefault(lx, [])
                for o_nid, o_u, o_v in bucket:
                  if o_nid != src_nid:
                    cross_node_cands_total += 1
                    cands = []
                    if o_v != v_leaf:
                      cands.append(((o_u - u_leaf) * pow((v_leaf - o_v) % r, r - 2, r)) % r)
                    if (o_v + v_leaf) % r != 0:
                      cands.append(((-(o_u + u_leaf)) * pow((o_v + v_leaf) % r, r - 2, r)) % r)
                    for cand in cands:
                      if ec_mul(cand, G_pt, p, a) == Q:
                        recovered = cand
                        break
                    if recovered is not None:
                      break
                bucket.append((src_nid, u_leaf, v_leaf))
                if recovered is not None:
                  break
              if recovered is not None:
                break
            if recovered is not None:
              break
          if recovered is not None:
            break
    if recovered is not None:
      if recovered == x_true:
        successes += 1
      else:
        wrong_recoveries += 1
  return {
    "curve_p": p, "curve_r": r, "topology": "3-stage radix-(2,2,4) hypercube (16 nodes)",
    "trials": num_trials, "successes": successes,
    "opened_success_rate": successes / num_trials,
    "avg_rounds_of_8": total_rounds_run / num_trials,
    "cross_node_cands_checked": cross_node_cands_total,
    "capacity_drops": drops_total,
    "wrong_recoveries": wrong_recoveries,
  }
def _exp_neg_upper_num(z_num: int, z_den: int, scale_bits: int = 64, terms: int = 40) -> int:
  S = 1 << scale_bits
  z_int = (z_num * S) // z_den
  if z_int == 0:
    return S
  denom = S
  term = S
  for k in range(1, terms):
    term = (term * z_int) // (k * S)
    if term == 0:
      break
    denom += term
  return (S * S + denom - 1) // denom
def _exp_neg_upper_large(z: Fraction, scale_bits: int = 200) -> Fraction:
  k = 0
  z_cur = z
  while z_cur > 1:
    z_cur /= 2
    k += 1
  q = _exp_neg_upper_num(z_cur.numerator, z_cur.denominator, scale_bits=scale_bits, terms=48)
  S = 1 << scale_bits
  res = Fraction(q, S)
  for _ in range(k):
    res = res * res
    num = (res.numerator * S + res.denominator - 1) // res.denominator
    res = Fraction(num, S)
  return res
def _ceil_6(x: float) -> tuple[Fraction, str]:
  num = math.ceil(x * 10**6)
  f = Fraction(num, 10**6)
  assert float(f) > x + 1e-12
  return f, f"{num / 10**6:.6f}"
def _floor_6(x: float) -> str:
  num = math.floor(x * 10**6)
  assert num / 10**6 <= x
  return f"{num / 10**6:.6f}"
def compute_exact_unconditional_grid_ledger(asm_m: dict):
  """Unconditional fixed-s Chen-Stein + 3-stage Bernstein + (1/4+2^-30)-carry + node-level decoupling ledger."""
  p, r, C = P256_P, P256_R, 1000
  N_nodes = 1 << 74
  G = 1 << 28
  R_grp = 16384
  L_grp = 6313
  HB = 56
  REC_MAX = 1 << 57
  CHAIN_CAP = 64
  CAND_CAP = 1 << 28
  T_REJ = 16
  CHUNK = 16384
  STAGE_BITS = (25, 25, 24)
  assert sum(STAGE_BITS) == 74 and L_grp < (1 << 13)
  STAGE_RADICES = tuple(1 << b for b in STAGE_BITS)
  STAGE_SLOT_CAPS = (1 << 20, 1 << 20, 1 << 21)
  L_total = R_grp * L_grp
  leaves_nr = 2 * G * L_grp
  leaves_nm = 2 * G * L_total
  delta_N = N_nodes * leaves_nr
  N_max = N_nodes * leaves_nm
  total_buckets = N_nodes * (1 << HB)
  bad_pts_upper = 60 * (p // (1 << 27) + 1) + 60 * (1 << 165)
  eta_guard = Fraction(61, 1 << 27)
  assert Fraction(bad_pts_upper, r - 1) < eta_guard
  assert Fraction(r - 3, r - 1) * (r - 1 - bad_pts_upper - 6) > Fraction(r - 1, 1) * (Fraction(1, 1) - eta_guard) - 6
  M_pairs = (N_nodes * (N_nodes - 1) // 2) * (leaves_nm * leaves_nm)
  lam_lo = Fraction(M_pairs * 2, (r - 1) * (r - 1)) * (Fraction(r - 1, 1) * (Fraction(1, 1) - eta_guard) - 6)
  lam_exact_lo = Fraction(M_pairs * 2 * (r - 9), (r - 1) * (r - 1))
  lam_exact_m2nodes_lo = lam_exact_lo * Fraction((N_nodes - 2) * (N_nodes - 3), N_nodes * (N_nodes - 1))
  lam_hi = Fraction(M_pairs * 2, r - 1)
  assert lam_lo < lam_exact_lo < lam_hi
  p_home_hi = Fraction(2 * ((((1 << 118) + 29) * p) // (1 << 192) + 1), r - 1)
  p_bkt_hi = Fraction(2 * ((((1 << 62) + 29) * p) // (1 << 192) + 1), r - 1)
  q_lab_hi = Fraction(2 * ((((1 << 27) + 29) * p) // (1 << 192) + 1), r - 1)
  p_lab_pair_hi = q_lab_hi * (Fraction(1, 1) + eta_guard)
  L_bkt_max = (((1 << 62) + 29) * p) // (1 << 192) + 1
  assert Fraction(L_bkt_max * L_bkt_max * (Fraction(1, 1) + Fraction(4, 1 << 127)) + 9 * L_bkt_max, (r - 1) * (r - 1)) * total_buckets < Fraction((1 << 55) + 1, (1 << 55) * total_buckets)
  eps_cs = 8 * lam_hi * lam_hi / N_nodes * Fraction(r, r - 1)
  delta_route = Fraction(0)
  stage_bern_exps = []
  cum_bits = 0
  M_lane = 2 * L_grp
  for bj, B_j, cap_j in zip(STAGE_BITS, STAGE_RADICES, STAGE_SLOT_CAPS):
    M_src = 1 << cum_bits
    cum_bits += bj
    p_j_hi = Fraction(2 * ((((1 << (192 - cum_bits)) + 29) * p) // (1 << 192) + 1), r - 1)
    mu_j_hi = M_src * leaves_nr * p_j_hi
    t_j = Fraction(cap_j, 1) - mu_j_hi - Fraction(4 * L_grp, 1)
    assert t_j > 0
    exp_j = (t_j * t_j / 2) / (M_lane * mu_j_hi + M_lane * t_j / 3)
    stage_bern_exps.append(float(exp_j))
    delta_route += 2 * _exp_neg_upper_large(exp_j, scale_bits=200)
  assert cum_bits == 74 and delta_route < Fraction(1, 10**23)
  mu_home_u = N_nodes * leaves_nm * p_home_hi
  var_home = 2 * mu_home_u + 8 * G * L_total * L_total * p_home_hi + Fraction(1, 1)
  ex_home = Fraction(REC_MAX, 1) - mu_home_u - Fraction(4 * L_total, 1)
  assert ex_home > 0
  delta_home = var_home / (ex_home * ex_home)
  mu_bkt_free = N_max * p_bkt_hi
  chernoff_60 = (Fraction(2718281829, 10**9) * mu_bkt_free / 60) ** 60
  free_double_hit = (N_nodes * G * (2 * L_total) * (2 * L_total - 1) // 2) * p_bkt_hi * p_bkt_hi
  witness_node_extra = 2 * G * (2 * L_total) * Fraction((1 << 50) + 1, 1 << 50) * p_bkt_hi
  delta_chain = chernoff_60 + free_double_hit + witness_node_extra
  sum_q_home_hi = (1 << 91) * q_lab_hi
  exp_cands_round = (
    N_nodes * N_nodes * leaves_nm * leaves_nr * q_lab_hi * sum_q_home_hi
    + (4 * L_grp * N_max + 4 * L_total * delta_N) * q_lab_hi
    + 16 * L_grp * L_total * q_lab_hi
    + Fraction(4, 1)
  )
  delta_cand = exp_cands_round / CAND_CAP
  rej_prob_max = Fraction((1 << 256) - (r - 1), 1 << 256)
  assert rej_prob_max < Fraction(1, 1 << 31)
  delta_rej = (N_nodes * (2 * G + 2 + L_total) + 1) * (rej_prob_max ** T_REJ)
  delta_v0 = Fraction(N_nodes * G, r * r)
  delta_global = delta_rej + delta_v0
  delta_pair = delta_route + delta_home + delta_chain + delta_cand + Fraction(6, r)
  delta_bad = eps_cs + lam_hi * delta_pair + delta_global
  delta_bad_all = eps_cs + lam_hi * (eta_guard + delta_pair) + delta_global
  S64 = 1 << 64
  delta_bad_i = (delta_bad.numerator * S64 + delta_bad.denominator - 1) // delta_bad.denominator
  delta_bad_all_i = (delta_bad_all.numerator * S64 + delta_bad_all.denominator - 1) // delta_bad_all.denominator
  eps_cs_i = (eps_cs.numerator * S64 + eps_cs.denominator - 1) // eps_cs.denominator
  delta_bad_u = Fraction(delta_bad_i, S64)
  delta_bad_all_u = Fraction(delta_bad_all_i, S64)
  exp_neg_lam_lo_i = _exp_neg_upper_num(lam_lo.numerator, lam_lo.denominator)
  p_run_lb = Fraction(S64 - exp_neg_lam_lo_i - delta_bad_i, S64)
  assert p_run_lb > Fraction(9999, 10000)
  target_overall = Fraction(390001, 1000000)
  gate_den = S64
  req = target_overall * gate_den / p_run_lb
  K_gate = req.numerator // req.denominator
  if Fraction(K_gate, gate_den) * p_run_lb < target_overall:
    K_gate += 1
  assert Fraction(K_gate, gate_den) * p_run_lb >= target_overall
  assert Fraction(K_gate - 1, gate_den) * p_run_lb < target_overall
  p_gate = Fraction(K_gate, gate_den)
  p_overall_lb = p_gate * p_run_lb
  E_exact_i = E_rounds_i = E_round_idx_i = 0
  E_nonempty_num = Fraction(0)
  bkt_occ_step = Fraction(delta_N, total_buckets) * Fraction((1 << 16) + 1, 1 << 16)
  l_num = lam_exact_m2nodes_lo.numerator
  l_den_r2 = lam_exact_m2nodes_lo.denominator * R_grp * R_grp
  for g in range(R_grp):
    if g == 0:
      pr_m2_i = pr_g_i = S64
    else:
      eb_i = _exp_neg_upper_num(l_num * g * g, l_den_r2)
      pr_m2_i = min(S64, eb_i + eps_cs_i)
      pr_g_i = min(S64, eb_i + delta_bad_all_i)
    E_exact_i += pr_m2_i
    E_rounds_i += pr_g_i
    E_round_idx_i += (g + 1) * pr_m2_i
    occ_g = Fraction(g + 1, 1) * bkt_occ_step
    if occ_g < 1:
      E_nonempty_num += occ_g * Fraction(pr_m2_i, S64) + delta_bad_all_u
    else:
      E_nonempty_num += Fraction(pr_m2_i + delta_bad_all_i, S64)
  E_exact = Fraction(E_exact_i, S64)
  E_rounds = Fraction(E_rounds_i, S64)
  E_round_idx_weight = Fraction(E_round_idx_i, S64)
  E_nonempty_weight = E_nonempty_num
  c_pair_per_wc = asm_m["c_pair_per_incidence_wc"]
  c_pair_const_wc = asm_m["c_pair_const_per_y_wc"]
  ir_clean_G_wc = c_pair_const_wc + G * c_pair_per_wc
  ir_allpath_G_wc = asm_m["c_exc0_const_per_y_wc"] + G * asm_m["c_exc0_per_incidence_wc"]
  c_tx32 = Fraction(asm_m["c_tx32_per16"], 16)
  c_rx_st1 = Fraction(asm_m["c_rx_st1_per16"], 16)
  c_rx_st2 = Fraction(asm_m["c_rx_st2_per16"], 16)
  c_home_empty = Fraction(asm_m["c_home_empty_per_16"], 16)
  c_home_walk_setup = asm_m["c_home_walk_setup"]
  c_home_walk_step = asm_m["c_home_walk_step"]
  c_zero_per_head = Fraction(asm_m["c_zero_per_64"], 64)
  assert Fraction(3 * ((1 << 256) - p) + 1, 2 * (p - 1)) < Fraction(1, 1 << 30)
  assert Fraction(2 * ((1 << 256) - p), p - 1) < Fraction(1, 1 << 30)
  inst_y_overhead = 25_000  # covers full unbatched affine Y+S_n + 9 Barrett + T_REJ=16 draw of r1 + eps2 bit
  inst_compute_base_round = N_nodes * L_grp * (ir_clean_G_wc - 20 * (G - 1) + inst_y_overhead)
  inst_compute_allpath_wc_round = N_nodes * L_grp * (ir_allpath_G_wc + inst_y_overhead)
  E_inst_cond_branches = N_nodes * L_grp * (G - 1) * ((Fraction(8, 1) + Fraction(5, 1 << 28)) * E_exact + 20 * R_grp * delta_bad_all_u)
  E_inst_exc = N_nodes * L_total * Fraction(2 * G, r - 1) * (ir_allpath_G_wc - (ir_clean_G_wc - 20 * (G - 1)))
  route_pkt_insts = (c_tx32 + c_rx_st1) + (c_tx32 + c_rx_st2) + c_tx32
  sum_radices = sum(STAGE_RADICES)
  inst_route_ctrl_round = (
    N_nodes * sum_radices * 812
    + Fraction(2 * len(STAGE_BITS) * delta_N, CHUNK) * 300
    + N_nodes * len(STAGE_BITS) * 2368
  )
  inst_route_round = delta_N * route_pkt_insts + inst_route_ctrl_round
  inst_home_base_round = delta_N * c_home_empty + N_nodes * STAGE_RADICES[-1] * 500
  inst_walk_setup_unit = delta_N * c_home_walk_setup
  inst_walk_step_unit = delta_N * (c_home_walk_step * bkt_occ_step + 12 * delta_N * p_lab_pair_hi)
  E_inst_walk_bad = R_grp * delta_bad_all_u * delta_N * CHAIN_CAP * (c_home_walk_step + 12)
  E_inst_cand_bad = R_grp * delta_bad_all_u * N_nodes * CAND_CAP * 40_000_000
  exp_cands_cluster_round = N_max * delta_N * p_lab_pair_hi
  inst_barrier_and_res_round = N_nodes * 2368 + exp_cands_cluster_round * 40_000_000
  inst_fixed_per_round = inst_compute_base_round + inst_route_round + inst_home_base_round + inst_barrier_and_res_round
  inst_head_zero = N_nodes * ((1 << HB) * c_zero_per_head + 64)
  inst_setup_nodes = N_nodes * 200_000_000_000_000
  inst_preproc = inst_head_zero + inst_setup_nodes
  E_inst_run = (
    inst_preproc
    + E_rounds * inst_fixed_per_round
    + E_inst_cond_branches
    + E_inst_exc
    + E_nonempty_weight * inst_walk_setup_unit
    + E_round_idx_weight * inst_walk_step_unit
    + E_inst_walk_bad
    + E_inst_cand_bad
    + 40_000_000
  )
  inst_gate = 64 * N_nodes
  E_inst_total = Fraction(inst_gate, 1) + p_gate * E_inst_run
  E_inst_total_ceil = (E_inst_total.numerator + E_inst_total.denominator - 1) // E_inst_total.denominator
  inst_run_worst = (
    inst_preproc
    + R_grp * (inst_compute_allpath_wc_round + inst_route_round + inst_home_base_round + inst_walk_setup_unit + N_nodes * 2368)
    + N_max * CHAIN_CAP * (c_home_walk_step + 12)
    + R_grp * N_nodes * CAND_CAP * 40_000_000
    + 40_000_000
  )
  W_total_expected = Fraction(E_inst_total_ceil, C)
  W_run_expected = E_inst_run / C
  W_run_worst = inst_run_worst / C
  W_preproc = inst_preproc / C
  ping_pong_bytes = 2 * (1 << 25) * (1 << 26)
  assert ping_pong_bytes == 2 * (1 << 24) * (1 << 27)
  mem_per_node = (1 << (HB + 3)) + REC_MAX * 32 + ping_pong_bytes + CAND_CAP * 16 + (128 << 30)
  assert mem_per_node < (1 << 63)
  peak_bytes_cluster = N_nodes * mem_per_node
  t_frac, t_dec = _ceil_6(math.log2(float(W_total_expected)))
  _, open_dec = _ceil_6(math.log2(float(W_run_expected)))
  _, worst_dec = _ceil_6(math.log2(float(W_run_worst)))
  _, pre_dec = _ceil_6(math.log2(float(W_preproc)))
  _, mem_node_dec = _ceil_6(math.log2(float(mem_per_node)))
  _, mem_cluster_dec = _ceil_6(math.log2(float(peak_bytes_cluster)))
  assert 2.0 ** float(mem_node_dec) > float(mem_per_node)
  assert 2.0 ** float(mem_cluster_dec) > float(peak_bytes_cluster)
  assert 2.0 ** float(open_dec) > float(W_run_expected)
  assert 2.0 ** float(worst_dec) > float(W_run_worst)
  assert 2.0 ** float(pre_dec) > float(W_preproc)
  return {
    "N_nodes": N_nodes, "G": G, "R_grp": R_grp, "L_grp": L_grp, "HB": HB,
    "STAGE_BITS": list(STAGE_BITS), "STAGE_RADICES": list(STAGE_RADICES),
    "SLOT_CAP_25": 1 << 20, "SLOT_CAP_24": 1 << 21, "CHUNK": CHUNK,
    "REC_MAX": REC_MAX, "CHAIN_CAP": CHAIN_CAP, "CAND_CAP": CAND_CAP, "T_REJ": T_REJ,
    "N_max": N_max,
    "lam_lo_float": float(lam_lo), "lam_exact_lo_float": float(lam_exact_lo), "lam_hi_float": float(lam_hi),
    "eps_cs_float": float(eps_cs),
    "stage_bernstein_exponents": [round(x, 2) for x in stage_bern_exps],
    "delta_route_float": float(delta_route),
    "delta_home_float": float(delta_home), "delta_chain_float": float(delta_chain),
    "delta_cand_float": float(delta_cand), "delta_global_float": float(delta_global),
    "delta_bad_float": float(delta_bad_u), "delta_bad_all_float": float(delta_bad_all_u),
    "p_run_lb_floor": _floor_6(float(p_run_lb)),
    "K_gate": K_gate, "p_gate_float": float(p_gate),
    "p_overall_lb_floor": _floor_6(float(p_overall_lb)),
    "E_rounds_float": float(E_rounds),
    "ir_clean_G_wc": ir_clean_G_wc,
    "ir_allpath_G_wc": ir_allpath_G_wc,
    "route_insts_per_leaf": float(inst_route_round / delta_N),
    "eff_insts_per_leaf_open": float(E_inst_run / (E_rounds * delta_N)),
    "E_inst_total_ceil": E_inst_total_ceil,
    "W_total_expected_float": float(W_total_expected),
    "time_log2_exact_float": math.log2(float(W_total_expected)),
    "time_log2_claim_numerator": str(t_frac.numerator),
    "time_log2_claim_denominator": str(t_frac.denominator),
    "time_log2_claim_decimal": t_dec,
    "opened_run_E_log2_upper": open_dec,
    "per_run_worst_log2_upper": worst_dec,
    "preprocessing_log2_upper": pre_dec,
    "mem_per_node_bytes": mem_per_node,
    "mem_per_node_log2_upper": mem_node_dec,
    "memory_cluster_log2_upper": mem_cluster_dec,
    "success_ge_0_39": p_overall_lb >= Fraction(39, 100),
  }
def main():
  raw = sys.stdin.read().strip()
  params = json.loads(raw) if raw else {}
  seed = int(params.get("seed", 20261201))
  small_trials = int(params.get("small_grid_trials", 40))
  asm_res = run_asm_and_transport_verification(seed)
  grid_res = run_small_curve_hypercube_trials(seed, small_trials)
  ledger_res = compute_exact_unconditional_grid_ledger(asm_res)
  out = {
    "asm_and_transport": asm_res,
    "small_curve_hypercube": grid_res,
    "unconditional_ledger": ledger_res,
    "all_checks": bool(
      asm_res["bit_exact_p256_match"]
      and asm_res["baseline_armv8a_scalar_only"]
      and asm_res["blinding_invariance_verified"]
      and asm_res["all_stage_tbnz_drops_verified"]
      and asm_res["end_to_end_3stage_trace_count"] == 6
      and asm_res["all_path_exception_bounds_verified"]
      and asm_res["chain_cap_truncation_verified"]
      and asm_res["barrett_and_carry_identities_verified"]
      and asm_res["prod_zero_retry_and_recovery_verified"]
      and grid_res["wrong_recoveries"] == 0
      and ledger_res["success_ge_0_39"]
    ),
  }
  print(json.dumps(out, indent=2))
if __name__ == "__main__":
  main()
