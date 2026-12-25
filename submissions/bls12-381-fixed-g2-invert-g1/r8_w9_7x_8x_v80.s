// Wave 9 Task 9B: Pure ARMv8.0-A (no-LS64, 0 ls64 ops, 0 loop spills) 7x/8x Algebraic Cuts.
// Scope: gs_twl_sub4q & gs_twl_tr8_sub4q strictly for 6x/7x/8x primes c <= 885 (14/14 L2_CS, 11/14 L_inf);
//        5x primes c in {1010,997,961} STRICTLY EXCLUDED (KC-L3-W6-5X-GSTWL-SUB4Q; asymmetric R8_GS lower bound).
//        idft6_cyc_7x strictly for 7x/8x primes c <= 748 (H >= 7.301x: 8/14 L2_CS, 5/14 L_inf).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_w9_r8_gs_twl_sub4q_v80_asm
_ntt60_w9_r8_gs_twl_sub4q_v80_asm:
cbz x1,L__ntt60_w9_r8_gs_twl_sub4q_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x21,x1
mov x22,x3
ldp x28,x19,[x2,#0]
ldp x29,x30,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_w9_r8_gs_twl_sub4q_v80_asm_lp:
ldp x0,x1,[x20,#0]
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
ldp x6,x7,[x20,#48]
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
sub x16,x0,x28,lsl #2
sub x8,x0,x1
add x0,x16,x1
add x2,x2,x3
sub x9,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x4,x5
sub x5,x4,x5
add x3,x6,x7
sub x7,x6,x7
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x10,x11,[x22,#16]
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ldp x10,x11,[x22,#32]
smulh x16,x9,x11
mul x17,x9,x10
msub x9,x16,x28,x17
ldp x10,x11,[x22,#48]
smulh x16,x1,x11
mul x17,x1,x10
msub x1,x16,x28,x17
ldp x10,x11,[x22,#64]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
ldp x10,x11,[x22,#80]
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
ldp x10,x11,[x22,#96]
smulh x16,x7,x11
mul x17,x7,x10
msub x7,x16,x28,x17
ldp x10,x11,[x22],#128
smulh x16,x8,x11
mul x17,x8,x10
msub x8,x16,x28,x17
stp x2,x3,[x20,#16]
stp x8,x5,[x20,#32]
stp x9,x7,[x20,#48]
stp x0,x1,[x20],#64
subs x21,x21,#1
b.ne L__ntt60_w9_r8_gs_twl_sub4q_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w9_r8_gs_twl_sub4q_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w9_r8_gs_twl_tr8_sub4q_v80_asm
_ntt60_w9_r8_gs_twl_tr8_sub4q_v80_asm:
cbz x2,L__ntt60_w9_r8_gs_twl_tr8_sub4q_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x27,x0
mov x20,x1
lsl x21,x2,#1
mov x22,x4
mov x12,x5
ldp x28,x19,[x3,#0]
ldp x29,x30,[x3,#16]
ldp x23,x24,[x3,#32]
ldp x25,x26,[x3,#48]
L__ntt60_w9_r8_gs_twl_tr8_sub4q_v80_asm_lp:
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
ldp x6,x7,[x20,#48]
ldp x0,x1,[x20],#64
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
sub x16,x0,x28,lsl #2
sub x8,x0,x1
add x0,x16,x1
add x2,x2,x3
sub x9,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x4,x5
sub x5,x4,x5
add x3,x6,x7
sub x7,x6,x7
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x10,x11,[x22,#16]
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ldp x10,x11,[x22,#32]
smulh x16,x9,x11
mul x17,x9,x10
msub x9,x16,x28,x17
ldp x10,x11,[x22,#48]
smulh x16,x1,x11
mul x17,x1,x10
msub x1,x16,x28,x17
ldp x10,x11,[x22,#64]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
ldp x10,x11,[x22,#80]
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
ldp x10,x11,[x22,#96]
smulh x16,x7,x11
mul x17,x7,x10
msub x7,x16,x28,x17
ldp x10,x11,[x22],#128
smulh x16,x8,x11
mul x17,x8,x10
msub x8,x16,x28,x17
mov x16,x27
str x0,[x16]
add x16,x16,x12
str x1,[x16]
add x16,x16,x12
str x2,[x16]
add x16,x16,x12
str x3,[x16]
add x16,x16,x12
str x8,[x16]
add x16,x16,x12
str x5,[x16]
add x16,x16,x12
str x9,[x16]
add x16,x16,x12
str x7,[x16]
add x27,x27,#8
subs x21,x21,#1
b.ne L__ntt60_w9_r8_gs_twl_tr8_sub4q_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w9_r8_gs_twl_tr8_sub4q_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w9_idft6_cyc_7x_v80_asm
_ntt60_w9_idft6_cyc_7x_v80_asm:
cbz x1,L__ntt60_w9_idft6_cyc_7x_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x9,x0
add x10,x0,x2
add x11,x10,x2
add x12,x11,x2
add x13,x12,x2
add x14,x13,x2
mov x15,x1
ldp x28,x27,[x3,#0]
ldp x25,x26,[x3,#16]
ldp x29,x30,[x3,#32]
L__ntt60_w9_idft6_cyc_7x_v80_asm_lp:
ldp x21,x22,[x11]
ldp x23,x24,[x13]
add x21,x21,x23
sub x23,x21,x23,lsl #1
add x22,x22,x24
sub x24,x22,x24,lsl #1
smulh x16,x23,x26
mul x17,x23,x25
msub x23,x16,x28,x17
smulh x16,x24,x26
mul x17,x24,x25
msub x24,x16,x28,x17
ldp x19,x20,[x9]
add x19,x19,x21
add x20,x20,x22
add x17,x19,x28,lsr #1
smulh x16,x17,x27
msub x19,x16,x28,x19
add x17,x20,x28,lsr #1
smulh x16,x17,x27
msub x20,x16,x28,x20
smulh x16,x21,x30
mul x17,x21,x29
msub x21,x16,x28,x17
smulh x16,x22,x30
mul x17,x22,x29
msub x22,x16,x28,x17
add x21,x21,x19
add x22,x22,x20
add x21,x21,x23
sub x23,x21,x23,lsl #1
add x22,x22,x24
sub x24,x22,x24,lsl #1
sub x21,x21,x28
sub x22,x22,x28
ldp x0,x1,[x12]
ldp x2,x3,[x14]
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x3,x26
mul x17,x3,x25
msub x3,x16,x28,x17
ldp x4,x5,[x10]
add x4,x4,x0
add x5,x5,x1
add x17,x4,x28,lsr #1
smulh x16,x17,x27
msub x4,x16,x28,x4
add x17,x5,x28,lsr #1
smulh x16,x17,x27
msub x5,x16,x28,x5
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
add x0,x0,x4
add x1,x1,x5
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
sub x0,x0,x28
sub x1,x1,x28
add x19,x19,x4
sub x4,x19,x4,lsl #1
add x20,x20,x5
sub x5,x20,x5,lsl #1
stp x19,x20,[x9],#16
stp x4,x5,[x10],#16
add x21,x21,x0
sub x0,x21,x0,lsl #1
add x22,x22,x1
sub x1,x22,x1,lsl #1
stp x21,x22,[x11],#16
stp x0,x1,[x12],#16
add x23,x23,x2
sub x2,x23,x2,lsl #1
add x24,x24,x3
sub x3,x24,x3,lsl #1
stp x23,x24,[x13],#16
stp x2,x3,[x14],#16
subs x15,x15,#1
b.ne L__ntt60_w9_idft6_cyc_7x_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w9_idft6_cyc_7x_v80_asm_ret:
ret
