// Wave-3 Axis C: Pure ARMv8.0-A (no-LS64) Zero-Spill 2-Lane (16e) R8 CT & GS Kernels.
// All 8 row ptrs p0..p7 pinned, post-increment stp [p_k],#16 -> 0 spills, 0 addr ops!
// Author: odinfree. Strict cs_asm_audit clean: 0 ls64, 0 cset/csetm, 0 x18.
.text
.p2align 4
.globl _ntt60_w3_6x_r8_ct_v80_asm
_ntt60_w3_6x_r8_ct_v80_asm:
cbz x4,L__ntt60_w3_6x_r8_ct_v80_asm_ret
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
L__ntt60_w3_6x_r8_ct_v80_asm_loop:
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
msub x4,x16,x19,x4
smulh x16,x12,x29
mul x12,x12,x28
msub x12,x16,x19,x12
ldp x28,x29,[x26,#64]
ldp x5,x13,[x24]
smulh x16,x5,x29
mul x5,x5,x28
msub x5,x16,x19,x5
smulh x16,x13,x29
mul x13,x13,x28
msub x13,x16,x19,x13
ldp x28,x29,[x26,#80]
ldp x6,x14,[x25]
smulh x16,x6,x29
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
msub x14,x16,x19,x14
ldp x28,x29,[x26,#96]
ldp x7,x15,[x30]
smulh x16,x7,x29
mul x7,x7,x28
msub x7,x16,x19,x7
smulh x16,x15,x29
mul x15,x15,x28
msub x15,x16,x19,x15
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
msub x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
msub x11,x16,x19,x11
smulh x16,x6,x29
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
msub x14,x16,x19,x14
sub x0,x0,x19,lsl #1
sub x8,x8,x19,lsl #1
sub x1,x1,x19,lsl #1
sub x9,x9,x19,lsl #1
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
b.ne L__ntt60_w3_6x_r8_ct_v80_asm_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w3_6x_r8_ct_v80_asm_ret:
ret

.p2align 4
.globl _ntt60_w3_5x_r8_ct_v80_asm
_ntt60_w3_5x_r8_ct_v80_asm:
cbz x4,L__ntt60_w3_5x_r8_ct_v80_asm_ret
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
L__ntt60_w3_5x_r8_ct_v80_asm_loop:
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
msub x4,x16,x19,x4
smulh x16,x12,x29
mul x12,x12,x28
msub x12,x16,x19,x12
ldp x28,x29,[x26,#64]
ldp x5,x13,[x24]
smulh x16,x5,x29
mul x5,x5,x28
msub x5,x16,x19,x5
smulh x16,x13,x29
mul x13,x13,x28
msub x13,x16,x19,x13
ldp x28,x29,[x26,#80]
ldp x6,x14,[x25]
smulh x16,x6,x29
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
msub x14,x16,x19,x14
ldp x28,x29,[x26,#96]
ldp x7,x15,[x30]
smulh x16,x7,x29
mul x7,x7,x28
msub x7,x16,x19,x7
smulh x16,x15,x29
mul x15,x15,x28
msub x15,x16,x19,x15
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
msub x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
msub x11,x16,x19,x11
smulh x16,x6,x29
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
msub x14,x16,x19,x14
ldr x28,[x26,#160]
smulh x16,x0,x28
msub x0,x16,x19,x0
smulh x16,x8,x28
msub x8,x16,x19,x8
sub x1,x1,x19,lsl #1
sub x9,x9,x19,lsl #1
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
b.ne L__ntt60_w3_5x_r8_ct_v80_asm_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w3_5x_r8_ct_v80_asm_ret:
ret

.p2align 4
.globl _ntt60_w3_6x_r8_gs_v80_asm
_ntt60_w3_6x_r8_gs_v80_asm:
cbz x4,L__ntt60_w3_6x_r8_gs_v80_asm_ret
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
L__ntt60_w3_6x_r8_gs_v80_asm_loop:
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
msub x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
msub x11,x16,x19,x11
smulh x16,x6,x29
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
msub x14,x16,x19,x14
sub x0,x0,x19,lsl #1
sub x8,x8,x19,lsl #1
sub x1,x1,x19,lsl #1
sub x9,x9,x19,lsl #1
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
b.ne L__ntt60_w3_6x_r8_gs_v80_asm_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w3_6x_r8_gs_v80_asm_ret:
ret

.p2align 4
.globl _ntt60_w3_5x_r8_gs_v80_asm
_ntt60_w3_5x_r8_gs_v80_asm:
cbz x4,L__ntt60_w3_5x_r8_gs_v80_asm_ret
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
L__ntt60_w3_5x_r8_gs_v80_asm_loop:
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
msub x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
msub x11,x16,x19,x11
smulh x16,x6,x29
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
msub x14,x16,x19,x14
ldr x28,[x26,#160]
smulh x16,x0,x28
msub x0,x16,x19,x0
smulh x16,x8,x28
msub x8,x16,x19,x8
sub x1,x1,x19,lsl #1
sub x9,x9,x19,lsl #1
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
b.ne L__ntt60_w3_5x_r8_gs_v80_asm_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w3_5x_r8_gs_v80_asm_ret:
ret

.p2align 4
.globl _ntt60_w3_6x_r8_ct_untw_v80_asm
_ntt60_w3_6x_r8_ct_untw_v80_asm:
cbz x4,L__ntt60_w3_6x_r8_ct_untw_v80_asm_ret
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
L__ntt60_w3_6x_r8_ct_untw_v80_asm_loop:
ldp x0,x8,[x17]
ldr x28,[x26,#160]
smulh x16,x0,x28
msub x0,x16,x19,x0
smulh x16,x8,x28
msub x8,x16,x19,x8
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
msub x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
msub x11,x16,x19,x11
smulh x16,x6,x29
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
msub x14,x16,x19,x14
ldr x28,[x26,#160]
smulh x16,x0,x28
msub x0,x16,x19,x0
smulh x16,x8,x28
msub x8,x16,x19,x8
smulh x16,x1,x28
msub x1,x16,x19,x1
smulh x16,x9,x28
msub x9,x16,x19,x9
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
b.ne L__ntt60_w3_6x_r8_ct_untw_v80_asm_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w3_6x_r8_ct_untw_v80_asm_ret:
ret

.p2align 4
.globl _ntt60_w3_5x_r8_ct_untw_v80_asm
_ntt60_w3_5x_r8_ct_untw_v80_asm:
cbz x4,L__ntt60_w3_5x_r8_ct_untw_v80_asm_ret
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
L__ntt60_w3_5x_r8_ct_untw_v80_asm_loop:
ldp x0,x8,[x17]
ldr x28,[x26,#160]
smulh x16,x0,x28
msub x0,x16,x19,x0
smulh x16,x8,x28
msub x8,x16,x19,x8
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
msub x3,x16,x19,x3
smulh x16,x11,x29
mul x11,x11,x28
msub x11,x16,x19,x11
smulh x16,x6,x29
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x14,x29
mul x14,x14,x28
msub x14,x16,x19,x14
ldr x28,[x26,#160]
smulh x16,x0,x28
msub x0,x16,x19,x0
smulh x16,x8,x28
msub x8,x16,x19,x8
smulh x16,x1,x28
msub x1,x16,x19,x1
smulh x16,x9,x28
msub x9,x16,x19,x9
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
b.ne L__ntt60_w3_5x_r8_ct_untw_v80_asm_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w3_5x_r8_ct_untw_v80_asm_ret:
ret

// --- L3 W5 pure ARMv8.0-A (0 ls64) DFT_6/IDFT_6/fold ---
// Wave 5 Task B: Pure ARMv8.0-A (no-LS64, 0 ls64 ops, 0 loop stack spills) P = 3 * 2^49 Kernels.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | 17/17 5x+6x safe.
.p2align 4
.globl _ntt60_w5_dft3_5x_bar_v80_asm
_ntt60_w5_dft3_5x_bar_v80_asm:
cbz x1,L__ntt60_w5_dft3_5x_bar_v80_asm_ret
sub sp,sp,#80
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
mov x22,x1
ldp x28,x27,[x3,#0]
ldp x23,x24,[x3,#16]
ldp x25,x26,[x3,#32]
L__ntt60_w5_dft3_5x_bar_v80_asm_lp:
ldp x0,x1,[x20]
ldp x2,x3,[x21]
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
ldp x4,x5,[x19]
add x4,x4,x0
add x5,x5,x1
smulh x16,x4,x27
msub x4,x16,x28,x4
smulh x16,x5,x27
msub x5,x16,x28,x5
stp x4,x5,[x19]
smulh x16,x0,x26
mul x17,x0,x25
msub x0,x16,x28,x17
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
add x0,x0,x4
add x1,x1,x5
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x0,x27
msub x0,x16,x28,x0
smulh x16,x1,x27
msub x1,x16,x28,x1
smulh x16,x2,x27
msub x2,x16,x28,x2
smulh x16,x3,x27
msub x3,x16,x28,x3
stp x0,x1,[x20]
stp x2,x3,[x21]
add x19,x19,#16
add x20,x20,#16
add x21,x21,#16
subs x22,x22,#1
b.ne L__ntt60_w5_dft3_5x_bar_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
add sp,sp,#80
L__ntt60_w5_dft3_5x_bar_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w5_dft6_pruned_3in_v80_asm
_ntt60_w5_dft6_pruned_3in_v80_asm:
cbz x3,L__ntt60_w5_dft6_pruned_3in_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x25,x1
add x26,x1,x2
add x27,x26,x2
mov x15,x3
ldr x28,[x4,#0]
ldp x29,x30,[x4,#16]
L__ntt60_w5_dft6_pruned_3in_v80_asm_lp:
ldp x0,x1,[x25]
ldp x2,x3,[x27]
add x4,x0,x2
add x5,x1,x3
sub x6,x0,x2
sub x7,x1,x3
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x0,x0,x2
add x1,x1,x3
sub x6,x6,x2
sub x7,x7,x3
ldp x2,x3,[x26]
add x8,x4,x2
sub x9,x4,x2
add x10,x5,x3
sub x11,x5,x3
stp x8,x10,[x19]
stp x9,x11,[x20]
neg x4,x2
neg x5,x3
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
sub x4,x4,x2
sub x5,x5,x3
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
stp x0,x1,[x23]
stp x4,x5,[x24]
add x6,x6,x2
sub x2,x6,x2,lsl #1
add x7,x7,x3
sub x3,x7,x3,lsl #1
stp x6,x7,[x21]
stp x2,x3,[x22]
ldp x0,x1,[x27,#16]
ldp x2,x3,[x25,#16]
add x4,x0,x2
add x5,x1,x3
sub x6,x0,x2
sub x7,x1,x3
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x0,x0,x2
add x1,x1,x3
sub x6,x6,x2
sub x7,x7,x3
ldp x2,x3,[x26,#16]
add x8,x4,x2
sub x9,x4,x2
add x10,x5,x3
sub x11,x5,x3
stp x8,x10,[x19,#16]
stp x9,x11,[x20,#16]
neg x4,x2
neg x5,x3
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
sub x4,x4,x2
sub x5,x5,x3
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
stp x0,x1,[x21,#16]
stp x4,x5,[x22,#16]
add x6,x6,x2
sub x2,x6,x2,lsl #1
add x7,x7,x3
sub x3,x7,x3,lsl #1
stp x6,x7,[x23,#16]
stp x2,x3,[x24,#16]
ldp x0,x1,[x25,#32]
ldp x2,x3,[x27,#32]
add x4,x0,x2
add x5,x1,x3
sub x8,x2,x0
sub x9,x3,x1
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
sub x0,x8,x0
sub x1,x9,x1
add x2,x2,x8
add x3,x3,x9
neg x2,x2
neg x3,x3
ldp x8,x9,[x26,#32]
add x10,x4,x8
sub x11,x4,x8
add x12,x5,x9
sub x13,x5,x9
stp x10,x12,[x19,#32]
stp x11,x13,[x20,#32]
add x10,x0,x8
sub x11,x0,x8
add x12,x1,x9
sub x13,x1,x9
stp x10,x12,[x21,#32]
stp x11,x13,[x22,#32]
add x10,x2,x8
sub x11,x2,x8
add x12,x3,x9
sub x13,x3,x9
stp x10,x12,[x23,#32]
stp x11,x13,[x24,#32]
add x19,x19,#48
add x20,x20,#48
add x21,x21,#48
add x22,x22,#48
add x23,x23,#48
add x24,x24,#48
add x25,x25,#48
add x26,x26,#48
add x27,x27,#48
subs x15,x15,#1
b.ne L__ntt60_w5_dft6_pruned_3in_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w5_dft6_pruned_3in_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w5_dft6_pruned_4in_v80_asm
_ntt60_w5_dft6_pruned_4in_v80_asm:
cbz x3,L__ntt60_w5_dft6_pruned_4in_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x25,x1
add x26,x1,x2
add x27,x26,x2
add x14,x27,x2
mov x15,x3
mov x13,x4
ldr x28,[x13,#0]
ldp x29,x30,[x13,#16]
L__ntt60_w5_dft6_pruned_4in_v80_asm_lp:
ldp x0,x1,[x25]
ldp x2,x3,[x27]
add x4,x0,x2
add x5,x1,x3
sub x6,x0,x2
sub x7,x1,x3
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x0,x0,x2
add x1,x1,x3
sub x6,x6,x2
sub x7,x7,x3
ldp x10,x11,[x14]
ldp x2,x3,[x26]
add x8,x10,x2
add x8,x10,x2
add x9,x11,x3
add x4,x4,x8
sub x8,x4,x8,lsl #1
add x5,x5,x9
sub x9,x5,x9,lsl #1
stp x4,x5,[x19]
stp x8,x9,[x20]
sub x4,x10,x2
sub x5,x11,x3
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x8,x10,x2
add x9,x11,x3
sub x4,x4,x2
sub x5,x5,x3
add x6,x6,x8
sub x8,x6,x8,lsl #1
add x7,x7,x9
sub x9,x7,x9,lsl #1
ldp x29,x30,[x13,#32]
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
stp x6,x7,[x21]
stp x8,x9,[x22]
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
ldp x29,x30,[x13,#48]
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
stp x0,x1,[x23]
stp x4,x5,[x24]
ldp x29,x30,[x13,#16]
add x19,x19,#16
add x20,x20,#16
add x21,x21,#16
add x22,x22,#16
add x23,x23,#16
add x24,x24,#16
add x25,x25,#16
add x26,x26,#16
add x27,x27,#16
add x14,x14,#16
subs x15,x15,#1
b.ne L__ntt60_w5_dft6_pruned_4in_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w5_dft6_pruned_4in_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w5_idft6_cyc_v80_asm
_ntt60_w5_idft6_cyc_v80_asm:
cbz x1,L__ntt60_w5_idft6_cyc_v80_asm_ret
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
L__ntt60_w5_idft6_cyc_v80_asm_lp:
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
smulh x16,x19,x27
msub x19,x16,x28,x19
smulh x16,x20,x27
msub x20,x16,x28,x20
smulh x16,x21,x30
mul x17,x21,x29
msub x21,x16,x28,x17
smulh x16,x22,x30
mul x17,x22,x29
msub x22,x16,x28,x17
add x21,x21,x19
add x22,x22,x20
smulh x16,x21,x27
msub x21,x16,x28,x21
smulh x16,x22,x27
msub x22,x16,x28,x22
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
smulh x16,x4,x27
msub x4,x16,x28,x4
smulh x16,x5,x27
msub x5,x16,x28,x5
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
add x0,x0,x4
add x1,x1,x5
smulh x16,x0,x27
msub x0,x16,x28,x0
smulh x16,x1,x27
msub x1,x16,x28,x1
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
stp x19,x20,[x9]
stp x4,x5,[x10]
add x21,x21,x0
sub x0,x21,x0,lsl #1
add x22,x22,x1
sub x1,x22,x1,lsl #1
stp x21,x22,[x11]
stp x0,x1,[x12]
add x23,x23,x2
sub x2,x23,x2,lsl #1
add x24,x24,x3
sub x3,x24,x3,lsl #1
stp x23,x24,[x13]
stp x2,x3,[x14]
add x9,x9,#16
add x10,x10,#16
add x11,x11,#16
add x12,x12,#16
add x13,x13,#16
add x14,x14,#16
subs x15,x15,#1
b.ne L__ntt60_w5_idft6_cyc_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w5_idft6_cyc_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_w5_fold_cyc_mask_surv_v80_asm
_ntt60_w5_fold_cyc_mask_surv_v80_asm:
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x19,x0
mov x20,x1
mov x21,x2
mov x22,x3
mov x24,#0
cbz x22,L__ntt60_w5_fold_cyc_mask_surv_v80_asm_done
ldp x28,x23,[x4,#0]
ldp x26,x27,[x4,#16]
ldp x29,x30,[x4,#32]
L__ntt60_w5_fold_cyc_mask_surv_v80_asm_lp:
cmp x26,x27
b.lo L__ntt60_w5_fold_cyc_mask_surv_v80_asm_skip
cmp x26,x29
b.lo L__ntt60_w5_fold_cyc_mask_surv_v80_asm_fold
cmp x26,x30
b.ne L__ntt60_w5_fold_cyc_mask_surv_v80_asm_skip
ldp x0,x1,[x20]
ldp x2,x3,[x20,#16]
add x24,x24,#1
smulh x16,x0,x23
msub x0,x16,x28,x0
smulh x16,x1,x23
msub x1,x16,x28,x1
smulh x16,x2,x23
msub x2,x16,x28,x2
smulh x16,x3,x23
msub x3,x16,x28,x3
stp x0,x1,[x19]
stp x2,x3,[x19,#16]
add x19,x19,#32
b L__ntt60_w5_fold_cyc_mask_surv_v80_asm_next
L__ntt60_w5_fold_cyc_mask_surv_v80_asm_fold:
ldp x0,x1,[x20]
ldp x2,x3,[x20,#16]
ldp x4,x5,[x21]
ldp x6,x7,[x21,#16]
add x24,x24,#1
add x0,x0,x4
add x1,x1,x5
add x2,x2,x6
add x3,x3,x7
smulh x16,x0,x23
msub x0,x16,x28,x0
smulh x16,x1,x23
msub x1,x16,x28,x1
smulh x16,x2,x23
msub x2,x16,x28,x2
smulh x16,x3,x23
msub x3,x16,x28,x3
stp x0,x1,[x19]
stp x2,x3,[x19,#16]
add x19,x19,#32
L__ntt60_w5_fold_cyc_mask_surv_v80_asm_skip:
L__ntt60_w5_fold_cyc_mask_surv_v80_asm_next:
add x20,x20,#32
add x21,x21,#32
add x26,x26,#1
subs x22,x22,#1
b.ne L__ntt60_w5_fold_cyc_mask_surv_v80_asm_lp
L__ntt60_w5_fold_cyc_mask_surv_v80_asm_done:
mov x0,x24
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
ret
