// V65-CRT10-Ultra Pure ARMv8.0-A (0 ls64) R8_CT/GS_madd & Boundary Companion Suite.
// Author: odinfree | Pure 7-bit ASCII | Zero ls64/SIMD/NEON/FP/platform-reg/GOT.
.text
.p2align 4
.globl _ntt60_w13_6x_r8_ct_madd_v80_asm
_ntt60_w13_6x_r8_ct_madd_v80_asm:
cbz x4,L__ntt60_w13_6x_r8_ct_madd_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x19,x3
mov x26,x2
mov x27,x4
mov x17,x0
add x20,x17,x1
add x21,x20,x1
add x22,x21,x1
add x23,x22,x1
add x24,x23,x1
add x25,x24,x1
add x30,x25,x1
L__ntt60_w13_6x_r8_ct_madd_v80_asm_lp:
ldp x0,x8,[x17]
ldr x28,[x26,#160]
smulh x16,x0,x28
msub x0,x16,x19,x0
smulh x16,x8,x28
msub x8,x16,x19,x8
ldp x28,x29,[x26,#0]
ldp x1,x9,[x20]
smulh x16,x1,x29
mul x1,x1,x28
msub x1,x16,x19,x1
smulh x16,x9,x29
mul x9,x9,x28
msub x9,x16,x19,x9
ldp x28,x29,[x26,#16]
ldp x2,x10,[x21]
smulh x16,x2,x29
mul x2,x2,x28
msub x2,x16,x19,x2
smulh x16,x10,x29
mul x10,x10,x28
msub x10,x16,x19,x10
ldp x28,x29,[x26,#32]
ldp x3,x11,[x22]
smulh x16,x3,x29
mul x3,x3,x28
msub x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
msub x11,x16,x19,x11
ldp x28,x29,[x26,#48]
ldp x4,x12,[x23]
smulh x16,x4,x29
mul x4,x4,x28
madd x4,x16,x19,x4
smulh x16,x12,x29
mul x12,x12,x28
madd x12,x16,x19,x12
ldp x28,x29,[x26,#64]
ldp x5,x13,[x24]
smulh x16,x5,x29
mul x5,x5,x28
madd x5,x16,x19,x5
smulh x16,x13,x29
mul x13,x13,x28
madd x13,x16,x19,x13
ldp x28,x29,[x26,#80]
ldp x6,x14,[x25]
smulh x16,x6,x29
mul x6,x6,x28
madd x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
madd x14,x16,x19,x14
ldp x28,x29,[x26,#96]
ldp x7,x15,[x30]
smulh x16,x7,x29
mul x7,x7,x28
madd x7,x16,x19,x7
smulh x16,x15,x29
mul x15,x15,x28
madd x15,x16,x19,x15
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x8,x8,x12
sub x12,x8,x12,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x9,x9,x13
sub x13,x9,x13,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
add x10,x10,x14
sub x14,x10,x14,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x11,x11,x15
sub x15,x11,x15,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x8,x8,x10
sub x10,x8,x10,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x9,x9,x11
sub x11,x9,x11,lsl #1
ldp x28,x29,[x26,#112]
smulh x16,x3,x29
mul x3,x3,x28
madd x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
madd x11,x16,x19,x11
smulh x16,x6,x29
mul x6,x6,x28
madd x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
madd x14,x16,x19,x14
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x8,x8,x9
sub x9,x8,x9,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x10,x10,x11
sub x11,x10,x11,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x12,x12,x14
sub x14,x12,x14,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x13,x13,x15
sub x15,x13,x15,lsl #1
ldp x28,x29,[x26,#128]
smulh x16,x5,x29
mul x5,x5,x28
msub x5,x16,x19,x5
smulh x16,x13,x29
mul x13,x13,x28
msub x13,x16,x19,x13
ldp x28,x29,[x26,#144]
smulh x16,x7,x29
mul x7,x7,x28
msub x7,x16,x19,x7
smulh x16,x15,x29
mul x15,x15,x28
msub x15,x16,x19,x15
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x13,x13,x15
sub x15,x13,x15,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x12,x12,x13
sub x13,x12,x13,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x14,x14,x15
sub x15,x14,x15,lsl #1
stp x0,x8,[x17],#16
stp x4,x12,[x20],#16
stp x2,x10,[x21],#16
stp x6,x14,[x22],#16
stp x1,x9,[x23],#16
stp x5,x13,[x24],#16
stp x3,x11,[x25],#16
stp x7,x15,[x30],#16
subs x27,x27,#1
b.ne L__ntt60_w13_6x_r8_ct_madd_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w13_6x_r8_ct_madd_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w13_6x_r8_gs_madd_v80_asm
_ntt60_w13_6x_r8_gs_madd_v80_asm:
cbz x4,L__ntt60_w13_6x_r8_gs_madd_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x19,x3
mov x26,x2
mov x17,x0
add x20,x17,x1
add x21,x20,x1
add x22,x21,x1
add x23,x22,x1
add x24,x23,x1
add x25,x24,x1
add x30,x25,x1
sub sp,sp,#16
lsr x16,x4,#1
cmp x5,#0
csel x27,x4,x16,eq
csel x16,xzr,x16,eq
str x16,[sp,#0]
L__ntt60_w13_6x_r8_gs_madd_v80_asm_pos:
ldp x0,x8,[x17]
ldp x1,x9,[x20]
ldp x2,x10,[x21]
ldp x3,x11,[x22]
ldp x4,x12,[x23]
ldp x5,x13,[x24]
ldp x6,x14,[x25]
ldp x7,x15,[x30]
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x8,x8,x12
sub x12,x8,x12,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x9,x9,x13
sub x13,x9,x13,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
add x10,x10,x14
sub x14,x10,x14,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x11,x11,x15
sub x15,x11,x15,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x8,x8,x10
sub x10,x8,x10,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x9,x9,x11
sub x11,x9,x11,lsl #1
ldp x28,x29,[x26,#112]
smulh x16,x3,x29
mul x3,x3,x28
madd x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
madd x11,x16,x19,x11
smulh x16,x6,x29
mul x6,x6,x28
madd x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
madd x14,x16,x19,x14
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x8,x8,x9
sub x9,x8,x9,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x10,x10,x11
sub x11,x10,x11,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x12,x12,x14
sub x14,x12,x14,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x13,x13,x15
sub x15,x13,x15,lsl #1
ldp x28,x29,[x26,#128]
smulh x16,x5,x29
mul x5,x5,x28
msub x5,x16,x19,x5
smulh x16,x13,x29
mul x13,x13,x28
msub x13,x16,x19,x13
ldp x28,x29,[x26,#144]
smulh x16,x7,x29
mul x7,x7,x28
msub x7,x16,x19,x7
smulh x16,x15,x29
mul x15,x15,x28
msub x15,x16,x19,x15
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x13,x13,x15
sub x15,x13,x15,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x12,x12,x13
sub x13,x12,x13,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x14,x14,x15
sub x15,x14,x15,lsl #1
ldr x28,[x26,#160]
smulh x16,x0,x28
msub x0,x16,x19,x0
smulh x16,x8,x28
msub x8,x16,x19,x8
stp x0,x8,[x17],#16
ldp x28,x29,[x26,#0]
smulh x16,x4,x29
mul x4,x4,x28
msub x4,x16,x19,x4
smulh x16,x12,x29
mul x12,x12,x28
msub x12,x16,x19,x12
stp x4,x12,[x20],#16
ldp x28,x29,[x26,#16]
smulh x16,x2,x29
mul x2,x2,x28
msub x2,x16,x19,x2
smulh x16,x10,x29
mul x10,x10,x28
msub x10,x16,x19,x10
stp x2,x10,[x21],#16
ldp x28,x29,[x26,#32]
smulh x16,x6,x29
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
msub x14,x16,x19,x14
stp x6,x14,[x22],#16
ldp x28,x29,[x26,#48]
smulh x16,x1,x29
mul x1,x1,x28
msub x1,x16,x19,x1
smulh x16,x9,x29
mul x9,x9,x28
msub x9,x16,x19,x9
stp x1,x9,[x23],#16
ldp x28,x29,[x26,#64]
smulh x16,x5,x29
mul x5,x5,x28
msub x5,x16,x19,x5
smulh x16,x13,x29
mul x13,x13,x28
msub x13,x16,x19,x13
stp x5,x13,[x24],#16
ldp x28,x29,[x26,#80]
smulh x16,x3,x29
mul x3,x3,x28
msub x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
msub x11,x16,x19,x11
stp x3,x11,[x25],#16
ldp x28,x29,[x26,#96]
smulh x16,x7,x29
mul x7,x7,x28
msub x7,x16,x19,x7
smulh x16,x15,x29
mul x15,x15,x28
msub x15,x16,x19,x15
stp x7,x15,[x30],#16
subs x27,x27,#1
b.ne L__ntt60_w13_6x_r8_gs_madd_v80_asm_pos
ldr x27,[sp,#0]
cbz x27,L__ntt60_w13_6x_r8_gs_madd_v80_asm_done
L__ntt60_w13_6x_r8_gs_madd_v80_asm_neg:
ldp x0,x8,[x17]
ldp x1,x9,[x20]
ldp x2,x10,[x21]
ldp x3,x11,[x22]
ldp x4,x12,[x23]
ldp x5,x13,[x24]
ldp x6,x14,[x25]
ldp x7,x15,[x30]
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x8,x8,x12
sub x12,x8,x12,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x9,x9,x13
sub x13,x9,x13,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
add x10,x10,x14
sub x14,x10,x14,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x11,x11,x15
sub x15,x11,x15,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x8,x8,x10
sub x10,x8,x10,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x9,x9,x11
sub x11,x9,x11,lsl #1
ldp x28,x29,[x26,#112]
smulh x16,x3,x29
mul x3,x3,x28
madd x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
madd x11,x16,x19,x11
smulh x16,x6,x29
mul x6,x6,x28
madd x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
madd x14,x16,x19,x14
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x8,x8,x9
sub x9,x8,x9,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x10,x10,x11
sub x11,x10,x11,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x12,x12,x14
sub x14,x12,x14,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x13,x13,x15
sub x15,x13,x15,lsl #1
ldp x28,x29,[x26,#128]
smulh x16,x5,x29
mul x5,x5,x28
msub x5,x16,x19,x5
smulh x16,x13,x29
mul x13,x13,x28
msub x13,x16,x19,x13
ldp x28,x29,[x26,#144]
smulh x16,x7,x29
mul x7,x7,x28
msub x7,x16,x19,x7
smulh x16,x15,x29
mul x15,x15,x28
msub x15,x16,x19,x15
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x13,x13,x15
sub x15,x13,x15,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x12,x12,x13
sub x13,x12,x13,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x14,x14,x15
sub x15,x14,x15,lsl #1
ldr x28,[x26,#336]
smulh x16,x0,x28
madd x0,x16,x19,x0
smulh x16,x8,x28
madd x8,x16,x19,x8
stp x0,x8,[x17],#16
ldp x28,x29,[x26,#176]
smulh x16,x4,x29
mul x4,x4,x28
madd x4,x16,x19,x4
smulh x16,x12,x29
mul x12,x12,x28
madd x12,x16,x19,x12
stp x4,x12,[x20],#16
ldp x28,x29,[x26,#192]
smulh x16,x2,x29
mul x2,x2,x28
madd x2,x16,x19,x2
smulh x16,x10,x29
mul x10,x10,x28
madd x10,x16,x19,x10
stp x2,x10,[x21],#16
ldp x28,x29,[x26,#208]
smulh x16,x6,x29
mul x6,x6,x28
madd x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
madd x14,x16,x19,x14
stp x6,x14,[x22],#16
ldp x28,x29,[x26,#224]
smulh x16,x1,x29
mul x1,x1,x28
madd x1,x16,x19,x1
smulh x16,x9,x29
mul x9,x9,x28
madd x9,x16,x19,x9
stp x1,x9,[x23],#16
ldp x28,x29,[x26,#240]
smulh x16,x5,x29
mul x5,x5,x28
madd x5,x16,x19,x5
smulh x16,x13,x29
mul x13,x13,x28
madd x13,x16,x19,x13
stp x5,x13,[x24],#16
ldp x28,x29,[x26,#256]
smulh x16,x3,x29
mul x3,x3,x28
madd x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
madd x11,x16,x19,x11
stp x3,x11,[x25],#16
ldp x28,x29,[x26,#272]
smulh x16,x7,x29
mul x7,x7,x28
madd x7,x16,x19,x7
smulh x16,x15,x29
mul x15,x15,x28
madd x15,x16,x19,x15
stp x7,x15,[x30],#16
subs x27,x27,#1
b.ne L__ntt60_w13_6x_r8_gs_madd_v80_asm_neg
L__ntt60_w13_6x_r8_gs_madd_v80_asm_done:
add sp,sp,#16
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w13_6x_r8_gs_madd_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm
_ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm:
cbz x2,L__ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm_ret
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
L__ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm_lp:
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
ldp x6,x7,[x20,#48]
ldp x0,x1,[x20],#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x10,x11,[x22,#16]
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ldp x10,x11,[x22,#32]
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
ldp x10,x11,[x22,#48]
smulh x16,x1,x11
mul x17,x1,x10
msub x1,x16,x28,x17
ldp x10,x11,[x22,#64]
smulh x16,x5,x11
mul x17,x5,x10
madd x5,x16,x28,x17
ldp x10,x11,[x22,#80]
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
ldp x10,x11,[x22,#96]
smulh x16,x7,x11
mul x17,x7,x10
madd x7,x16,x28,x17
ldp x10,x11,[x22],#128
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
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
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
str x4,[x27,x12]
add x16,x27,x12,lsl #1
str x2,[x16]
str x6,[x16,x12]
add x16,x16,x12,lsl #1
str x1,[x16]
str x5,[x16,x12]
add x16,x16,x12,lsl #1
str x3,[x16]
str x7,[x16,x12]
str x0,[x27],#8
subs x21,x21,#1
b.ne L__ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w13_6x_bo2_bar_madd_v80_asm
_ntt60_w13_6x_bo2_bar_madd_v80_asm:
cbz x2,L__ntt60_w13_6x_bo2_bar_madd_v80_asm_ret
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
L__ntt60_w13_6x_bo2_bar_madd_v80_asm_lp:
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
ldp x6,x7,[x20,#48]
ldp x0,x1,[x20],#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x10,x11,[x22,#16]
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ldp x10,x11,[x22,#32]
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
ldp x10,x11,[x22,#48]
smulh x16,x1,x11
mul x17,x1,x10
msub x1,x16,x28,x17
ldp x10,x11,[x22,#64]
smulh x16,x5,x11
mul x17,x5,x10
madd x5,x16,x28,x17
ldp x10,x11,[x22,#80]
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
ldp x10,x11,[x22,#96]
smulh x16,x7,x11
mul x17,x7,x10
madd x7,x16,x28,x17
ldp x10,x11,[x22],#128
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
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
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
smulh x16,x2,x19
msub x2,x16,x28,x2
smulh x16,x3,x19
msub x3,x16,x28,x3
smulh x16,x4,x19
msub x4,x16,x28,x4
smulh x16,x5,x19
msub x5,x16,x28,x5
smulh x16,x6,x19
msub x6,x16,x28,x6
smulh x16,x7,x19
msub x7,x16,x28,x7
str x4,[x27,x12]
add x16,x27,x12,lsl #1
str x2,[x16]
str x6,[x16,x12]
add x16,x16,x12,lsl #1
str x1,[x16]
str x5,[x16,x12]
add x16,x16,x12,lsl #1
str x3,[x16]
str x7,[x16,x12]
str x0,[x27],#8
subs x21,x21,#1
b.ne L__ntt60_w13_6x_bo2_bar_madd_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w13_6x_bo2_bar_madd_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm
_ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm:
cbz x2,L__ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm_ret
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
L__ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm_lp:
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
sub x17,x0,x28,lsl #2
add x17,x17,x1
sub x1,x0,x1
smulh x16,x17,x19
msub x0,x16,x28,x17
add x2,x2,x3
sub x3,x2,x3,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
ldp x10,x11,[x22,#16]
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ldp x10,x11,[x22,#32]
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
ldp x10,x11,[x22,#48]
smulh x16,x4,x11
mul x17,x4,x10
msub x4,x16,x28,x17
ldp x10,x11,[x22,#64]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
ldp x10,x11,[x22,#80]
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
ldp x10,x11,[x22,#96]
smulh x16,x7,x11
mul x17,x7,x10
msub x7,x16,x28,x17
ldp x10,x11,[x22],#128
smulh x16,x1,x11
mul x17,x1,x10
msub x1,x16,x28,x17
str x4,[x27,x12]
add x16,x27,x12,lsl #1
str x2,[x16]
str x6,[x16,x12]
add x16,x16,x12,lsl #1
str x1,[x16]
str x5,[x16,x12]
add x16,x16,x12,lsl #1
str x3,[x16]
str x7,[x16,x12]
str x0,[x27],#8
subs x21,x21,#1
b.ne L__ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm_ret:
ret
