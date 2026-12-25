// Wave 10 Task 10B: Pure ARMv8.0-A (no-LS64, 0 ls64 ops, 0 loop spills) Port of W9A DFT_12/INV12_GT.
// Scope: fwd12_sd_out0bar ALL 17/17 primes (0 standalone shrink!); fwd12_sd_out0bar_7x c <= 805 (9/14 L2_CS, 6/14 L_inf);
//        inv12_gt_6x AoSoA8/SoA strictly c <= 885 (14/14 L2_CS, 11/14 L_inf); 5x c in {1010,997,961} EXCLUDED (KC-L3-W9-5X-INV12-Y2).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_w10_fwd12_sd_out0bar_v80_asm
_ntt60_w10_fwd12_sd_out0bar_v80_asm:
cbz x1,L__ntt60_w10_fwd12_sd_out0bar_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x27,x1
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_w10_fwd12_sd_out0bar_v80_asm_lp:
ldp x0,x1,[x20,#0]
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
ldp x6,x7,[x20,#48]
ldp x8,x9,[x20,#64]
ldp x10,x11,[x20,#80]
add x0,x0,x3
sub x3,x0,x3,lsl #1
add x2,x2,x5
sub x5,x2,x5,lsl #1
add x4,x4,x1
sub x1,x4,x1,lsl #1
add x2,x2,x4
sub x4,x2,x4,lsl #1
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
smulh x16,x2,x19
msub x2,x16,x28,x2
add x12,x0,x2
smulh x16,x12,x19
msub x12,x16,x28,x12
str x12,[x20,#0]
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
add x2,x0,x2
sub x2,x2,x28
add x2,x2,x4
sub x4,x2,x4,lsl #1
str x2,[x20,#64]
str x4,[x20,#32]
add x5,x5,x1
sub x1,x5,x1,lsl #1
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
add x12,x3,x5
str x12,[x20,#48]
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
add x5,x3,x5
sub x5,x5,x28
add x5,x5,x1
sub x1,x5,x1,lsl #1
str x5,[x20,#16]
str x1,[x20,#80]
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x7,x22
mul x17,x7,x21
msub x7,x16,x28,x17
add x6,x6,x9
sub x9,x6,x9,lsl #1
add x10,x10,x7
sub x7,x10,x7,lsl #1
add x11,x11,x8
sub x8,x11,x8,lsl #1
add x7,x7,x11
sub x11,x7,x11,lsl #1
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x12,x6,x11
str x12,[x20,#72]
smulh x16,x11,x24
mul x17,x11,x23
msub x11,x16,x28,x17
add x11,x6,x11
sub x11,x11,x28
add x11,x11,x7
sub x7,x11,x7,lsl #1
str x11,[x20,#8]
str x7,[x20,#40]
add x10,x10,x8
sub x8,x10,x8,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
add x12,x9,x10
str x12,[x20,#24]
smulh x16,x10,x24
mul x17,x10,x23
msub x10,x16,x28,x17
add x10,x9,x10
sub x10,x10,x28
add x10,x10,x8
sub x8,x10,x8,lsl #1
str x10,[x20,#56]
str x8,[x20,#88]
add x20,x20,#96
subs x27,x27,#1
b.ne L__ntt60_w10_fwd12_sd_out0bar_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w10_fwd12_sd_out0bar_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w10_fwd12_sd_out0bar_7x_v80_asm
_ntt60_w10_fwd12_sd_out0bar_7x_v80_asm:
cbz x1,L__ntt60_w10_fwd12_sd_out0bar_7x_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x27,x1
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_w10_fwd12_sd_out0bar_7x_v80_asm_lp:
ldp x0,x1,[x20,#0]
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
ldp x6,x7,[x20,#48]
ldp x8,x9,[x20,#64]
ldp x10,x11,[x20,#80]
add x0,x0,x3
sub x3,x0,x3,lsl #1
add x2,x2,x5
sub x5,x2,x5,lsl #1
add x4,x4,x1
sub x1,x4,x1,lsl #1
add x2,x2,x4
sub x4,x2,x4,lsl #1
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
add x12,x0,x2
smulh x16,x12,x19
msub x12,x16,x28,x12
str x12,[x20,#0]
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
add x2,x0,x2
sub x2,x2,x28
add x2,x2,x4
sub x4,x2,x4,lsl #1
str x2,[x20,#64]
str x4,[x20,#32]
add x5,x5,x1
sub x1,x5,x1,lsl #1
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
add x12,x3,x5
str x12,[x20,#48]
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
add x5,x3,x5
sub x5,x5,x28
add x5,x5,x1
sub x1,x5,x1,lsl #1
str x5,[x20,#16]
str x1,[x20,#80]
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x7,x22
mul x17,x7,x21
msub x7,x16,x28,x17
add x6,x6,x9
sub x9,x6,x9,lsl #1
add x10,x10,x7
sub x7,x10,x7,lsl #1
add x11,x11,x8
sub x8,x11,x8,lsl #1
add x7,x7,x11
sub x11,x7,x11,lsl #1
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x12,x6,x11
str x12,[x20,#72]
smulh x16,x11,x24
mul x17,x11,x23
msub x11,x16,x28,x17
add x11,x6,x11
sub x11,x11,x28
add x11,x11,x7
sub x7,x11,x7,lsl #1
str x11,[x20,#8]
str x7,[x20,#40]
add x10,x10,x8
sub x8,x10,x8,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
add x12,x9,x10
str x12,[x20,#24]
smulh x16,x10,x24
mul x17,x10,x23
msub x10,x16,x28,x17
add x10,x9,x10
sub x10,x10,x28
add x10,x10,x8
sub x8,x10,x8,lsl #1
str x10,[x20,#56]
str x8,[x20,#88]
add x20,x20,#96
subs x27,x27,#1
b.ne L__ntt60_w10_fwd12_sd_out0bar_7x_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w10_fwd12_sd_out0bar_7x_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w10_inv12_gt_6x_aosoa8_v80_asm
_ntt60_w10_inv12_gt_6x_aosoa8_v80_asm:
cbz x1,L__ntt60_w10_inv12_gt_6x_aosoa8_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x27,x1
mov x30,x3
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_w10_inv12_gt_6x_aosoa8_v80_asm_lp:
ldp x0,x1,[x20,#0]
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
ldp x6,x7,[x20,#48]
ldp x8,x9,[x20,#64]
ldp x10,x11,[x20,#80]
add x0,x0,x6
sub x6,x0,x6,lsl #1
add x3,x3,x9
sub x9,x3,x9,lsl #1
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
add x0,x0,x3
sub x3,x0,x3,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
add x6,x6,x9
sub x9,x6,x9,lsl #1
add x4,x4,x10
sub x10,x4,x10,lsl #1
add x7,x7,x1
sub x1,x7,x1,lsl #1
smulh x16,x1,x22
mul x17,x1,x21
msub x1,x16,x28,x17
add x4,x4,x7
sub x7,x4,x7,lsl #1
smulh x16,x4,x19
msub x4,x16,x28,x4
add x10,x10,x1
sub x1,x10,x1,lsl #1
add x8,x8,x2
sub x2,x8,x2,lsl #1
add x11,x11,x5
sub x5,x11,x5,lsl #1
smulh x16,x5,x22
mul x17,x5,x21
msub x5,x16,x28,x17
add x8,x8,x11
sub x11,x8,x11,lsl #1
smulh x16,x8,x19
msub x8,x16,x28,x8
add x2,x2,x5
sub x5,x2,x5,lsl #1
add x4,x4,x8
sub x8,x4,x8,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
add x12,x0,x4
sub x12,x12,x28
str x12,[x30,#0]
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
add x0,x0,x4
sub x0,x0,x28
add x0,x0,x8
sub x8,x0,x8,lsl #1
str x0,[x30,#3584]
str x8,[x30,#7168]
add x10,x10,x2
sub x2,x10,x2,lsl #1
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x6,x19
msub x6,x16,x28,x6
add x12,x6,x10
str x12,[x30,#8064]
smulh x16,x10,x24
mul x17,x10,x23
msub x10,x16,x28,x17
add x6,x6,x10
sub x6,x6,x28
add x6,x6,x2
sub x2,x6,x2,lsl #1
str x6,[x30,#896]
str x2,[x30,#4480]
add x7,x7,x11
sub x11,x7,x11,lsl #1
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x7,x19
msub x7,x16,x28,x7
smulh x16,x3,x19
msub x3,x16,x28,x3
add x12,x3,x7
str x12,[x30,#5376]
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x3,x3,x7
sub x3,x3,x28
add x3,x3,x11
sub x11,x3,x11,lsl #1
str x3,[x30,#8960]
str x11,[x30,#1792]
add x1,x1,x5
sub x5,x1,x5,lsl #1
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x1,x19
msub x1,x16,x28,x1
smulh x16,x9,x19
msub x9,x16,x28,x9
add x12,x9,x1
str x12,[x30,#2688]
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
add x9,x9,x1
sub x9,x9,x28
add x9,x9,x5
sub x5,x9,x5,lsl #1
str x9,[x30,#6272]
str x5,[x30,#9856]
add x20,x20,#96
add x30,x30,#8
subs x27,x27,#1
b.ne L__ntt60_w10_inv12_gt_6x_aosoa8_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w10_inv12_gt_6x_aosoa8_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w10_inv12_gt_6x_soa_v80_asm
_ntt60_w10_inv12_gt_6x_soa_v80_asm:
cbz x1,L__ntt60_w10_inv12_gt_6x_soa_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x27,x1
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_w10_inv12_gt_6x_soa_v80_asm_lp:
ldp x0,x1,[x20,#0]
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
ldp x6,x7,[x20,#48]
ldp x8,x9,[x20,#64]
ldp x10,x11,[x20,#80]
add x0,x0,x6
sub x6,x0,x6,lsl #1
add x3,x3,x9
sub x9,x3,x9,lsl #1
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
add x0,x0,x3
sub x3,x0,x3,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
add x6,x6,x9
sub x9,x6,x9,lsl #1
add x4,x4,x10
sub x10,x4,x10,lsl #1
add x7,x7,x1
sub x1,x7,x1,lsl #1
smulh x16,x1,x22
mul x17,x1,x21
msub x1,x16,x28,x17
add x4,x4,x7
sub x7,x4,x7,lsl #1
smulh x16,x4,x19
msub x4,x16,x28,x4
add x10,x10,x1
sub x1,x10,x1,lsl #1
add x8,x8,x2
sub x2,x8,x2,lsl #1
add x11,x11,x5
sub x5,x11,x5,lsl #1
smulh x16,x5,x22
mul x17,x5,x21
msub x5,x16,x28,x17
add x8,x8,x11
sub x11,x8,x11,lsl #1
smulh x16,x8,x19
msub x8,x16,x28,x8
add x2,x2,x5
sub x5,x2,x5,lsl #1
add x4,x4,x8
sub x8,x4,x8,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
add x12,x0,x4
sub x12,x12,x28
str x12,[x20,#0]
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
add x0,x0,x4
sub x0,x0,x28
add x0,x0,x8
sub x8,x0,x8,lsl #1
str x0,[x20,#32]
str x8,[x20,#64]
add x10,x10,x2
sub x2,x10,x2,lsl #1
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x6,x19
msub x6,x16,x28,x6
add x12,x6,x10
str x12,[x20,#72]
smulh x16,x10,x24
mul x17,x10,x23
msub x10,x16,x28,x17
add x6,x6,x10
sub x6,x6,x28
add x6,x6,x2
sub x2,x6,x2,lsl #1
str x6,[x20,#8]
str x2,[x20,#40]
add x7,x7,x11
sub x11,x7,x11,lsl #1
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x7,x19
msub x7,x16,x28,x7
smulh x16,x3,x19
msub x3,x16,x28,x3
add x12,x3,x7
str x12,[x20,#48]
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x3,x3,x7
sub x3,x3,x28
add x3,x3,x11
sub x11,x3,x11,lsl #1
str x3,[x20,#80]
str x11,[x20,#16]
add x1,x1,x5
sub x5,x1,x5,lsl #1
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x1,x19
msub x1,x16,x28,x1
smulh x16,x9,x19
msub x9,x16,x28,x9
add x12,x9,x1
str x12,[x20,#24]
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
add x9,x9,x1
sub x9,x9,x28
add x9,x9,x5
sub x5,x9,x5,lsl #1
str x9,[x20,#56]
str x5,[x20,#88]
add x20,x20,#96
subs x27,x27,#1
b.ne L__ntt60_w10_inv12_gt_6x_soa_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w10_inv12_gt_6x_soa_v80_asm_ret:
ret
