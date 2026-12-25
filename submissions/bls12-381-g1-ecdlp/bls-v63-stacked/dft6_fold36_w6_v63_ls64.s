// Wave 4 Job A: Production P = 3 * 2^49 = 6 * 8^16 Fused Scalar ARMv8.7-A +ls64 Kernels.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | 100% 5x+6x 25-stage safe.
.text
.p2align 4
.globl _ntt60_w4_dft3_5x_bar_soa8_ls64_asm
_ntt60_w4_dft3_5x_bar_soa8_ls64_asm:
cbz x1,L__ntt60_w4_dft3_5x_bar_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#192
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
mov x20,x0
add x21,x0,x2
add x22,x21,x2
mov x27,x1
ldp x28,x19,[x3,#0]
ldp x23,x24,[x3,#16]
ldp x25,x26,[x3,#32]
L__ntt60_w4_dft3_5x_bar_soa8_ls64_asm_lp:
ld64b x0,[x21]
ld64b x8,[x22]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x24
mul x17,x8,x23
msub x8,x16,x28,x17
smulh x16,x9,x24
mul x17,x9,x23
msub x9,x16,x28,x17
smulh x16,x10,x24
mul x17,x10,x23
msub x10,x16,x28,x17
smulh x16,x11,x24
mul x17,x11,x23
msub x11,x16,x28,x17
smulh x16,x12,x24
mul x17,x12,x23
msub x12,x16,x28,x17
smulh x16,x13,x24
mul x17,x13,x23
msub x13,x16,x28,x17
smulh x16,x14,x24
mul x17,x14,x23
msub x14,x16,x28,x17
smulh x16,x15,x24
mul x17,x15,x23
msub x15,x16,x28,x17
st64b x8,[sp]
ld64b x8,[x20]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
st64b x8,[x20]
smulh x16,x0,x26
mul x17,x0,x25
msub x0,x16,x28,x17
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x3,x26
mul x17,x3,x25
msub x3,x16,x28,x17
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
msub x6,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ld64b x8,[sp]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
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
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
st64b x0,[x21]
st64b x8,[x22]
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
subs x27,x27,#1
b.ne L__ntt60_w4_dft3_5x_bar_soa8_ls64_asm_lp
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L__ntt60_w4_dft3_5x_bar_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w4_dft6_pruned_3in_soa8_ls64_asm
_ntt60_w4_dft6_pruned_3in_soa8_ls64_asm:
cbz x3,L__ntt60_w4_dft6_pruned_3in_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#320
and sp,x10,#-64
stp x19,x20,[sp,#192]
stp x21,x22,[sp,#208]
stp x23,x24,[sp,#224]
stp x25,x26,[sp,#240]
stp x27,x28,[sp,#256]
stp x29,x30,[sp,#272]
stp x9,x3,[sp,#288]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x25,x1
add x26,x1,x2
add x27,x26,x2
ldr x28,[x4,#0]
ldp x29,x30,[x4,#16]
L__ntt60_w4_dft6_pruned_3in_soa8_ls64_asm_lp:
ld64b x0,[x25]
ld64b x8,[x27]
st64b x0,[sp]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,sp,#64
st64b x0,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
add x16,sp,#128
st64b x0,[x16]
ld64b x0,[sp]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[sp]
ld64b x8,[x26]
add x16,sp,#64
ld64b x0,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x19]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
st64b x0,[x20]
neg x0,x8
neg x1,x9
neg x2,x10
neg x3,x11
neg x4,x12
neg x5,x13
neg x6,x14
neg x7,x15
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
add x16,sp,#64
st64b x8,[x16]
ld64b x8,[sp]
add x8,x8,x0
sub x0,x8,x0,lsl #1
add x9,x9,x1
sub x1,x9,x1,lsl #1
add x10,x10,x2
sub x2,x10,x2,lsl #1
add x11,x11,x3
sub x3,x11,x3,lsl #1
add x12,x12,x4
sub x4,x12,x4,lsl #1
add x13,x13,x5
sub x5,x13,x5,lsl #1
add x14,x14,x6
sub x6,x14,x6,lsl #1
add x15,x15,x7
sub x7,x15,x7,lsl #1
st64b x8,[x23]
st64b x0,[x24]
add x16,sp,#128
ld64b x0,[x16]
add x16,sp,#64
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x0,[x21]
st64b x8,[x22]
add x16,x27,#64
ld64b x0,[x16]
add x16,x25,#64
ld64b x8,[x16]
st64b x0,[sp]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,sp,#64
st64b x0,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
add x16,sp,#128
st64b x0,[x16]
ld64b x0,[sp]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[sp]
add x16,x26,#64
ld64b x8,[x16]
add x16,sp,#64
ld64b x0,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x19,#64
st64b x0,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
add x16,x20,#64
st64b x0,[x16]
neg x0,x8
neg x1,x9
neg x2,x10
neg x3,x11
neg x4,x12
neg x5,x13
neg x6,x14
neg x7,x15
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
add x16,sp,#64
st64b x8,[x16]
ld64b x8,[sp]
add x8,x8,x0
sub x0,x8,x0,lsl #1
add x9,x9,x1
sub x1,x9,x1,lsl #1
add x10,x10,x2
sub x2,x10,x2,lsl #1
add x11,x11,x3
sub x3,x11,x3,lsl #1
add x12,x12,x4
sub x4,x12,x4,lsl #1
add x13,x13,x5
sub x5,x13,x5,lsl #1
add x14,x14,x6
sub x6,x14,x6,lsl #1
add x15,x15,x7
sub x7,x15,x7,lsl #1
add x16,x21,#64
st64b x8,[x16]
add x16,x22,#64
st64b x0,[x16]
add x16,sp,#128
ld64b x0,[x16]
add x16,sp,#64
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,x23,#64
st64b x0,[x16]
add x16,x24,#64
st64b x8,[x16]
add x16,x25,#128
ld64b x0,[x16]
add x16,x27,#128
ld64b x8,[x16]
st64b x0,[sp]
add x16,sp,#64
st64b x8,[x16]
sub x8,x8,x0
add x0,x8,x0,lsl #1
sub x9,x9,x1
add x1,x9,x1,lsl #1
sub x10,x10,x2
add x2,x10,x2,lsl #1
sub x11,x11,x3
add x3,x11,x3,lsl #1
sub x12,x12,x4
add x4,x12,x4,lsl #1
sub x13,x13,x5
add x5,x13,x5,lsl #1
sub x14,x14,x6
add x6,x14,x6,lsl #1
sub x15,x15,x7
add x7,x15,x7,lsl #1
add x16,sp,#128
st64b x0,[x16]
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
ld64b x0,[sp]
sub x0,x8,x0
sub x1,x9,x1
sub x2,x10,x2
sub x3,x11,x3
sub x4,x12,x4
sub x5,x13,x5
sub x6,x14,x6
sub x7,x15,x7
st64b x0,[sp]
add x16,sp,#64
ld64b x0,[x16]
add x0,x0,x8
neg x0,x0
add x1,x1,x9
neg x1,x1
add x2,x2,x10
neg x2,x2
add x3,x3,x11
neg x3,x3
add x4,x4,x12
neg x4,x4
add x5,x5,x13
neg x5,x5
add x6,x6,x14
neg x6,x6
add x7,x7,x15
neg x7,x7
add x16,sp,#64
st64b x0,[x16]
add x16,x26,#128
ld64b x8,[x16]
add x16,sp,#128
ld64b x0,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x19,#128
st64b x0,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
add x16,x20,#128
st64b x0,[x16]
ld64b x0,[sp]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x21,#128
st64b x0,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
add x16,x22,#128
st64b x0,[x16]
add x16,sp,#64
ld64b x0,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x23,#128
st64b x0,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
add x16,x24,#128
st64b x0,[x16]
add x19,x19,#192
add x20,x20,#192
add x21,x21,#192
add x22,x22,#192
add x23,x23,#192
add x24,x24,#192
add x25,x25,#192
add x26,x26,#192
add x27,x27,#192
ldr x16,[sp,#296]
subs x16,x16,#1
str x16,[sp,#296]
b.ne L__ntt60_w4_dft6_pruned_3in_soa8_ls64_asm_lp
ldr x9,[sp,#288]
ldp x19,x20,[sp,#192]
ldp x21,x22,[sp,#208]
ldp x23,x24,[sp,#224]
ldp x25,x26,[sp,#240]
ldp x27,x28,[sp,#256]
ldp x29,x30,[sp,#272]
mov sp,x9
L__ntt60_w4_dft6_pruned_3in_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w4_dft6_pruned_4in_soa8_ls64_asm
_ntt60_w4_dft6_pruned_4in_soa8_ls64_asm:
cbz x3,L__ntt60_w4_dft6_pruned_4in_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#384
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x3,[sp,#352]
stp x4,x2,[sp,#368]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x25,x1
add x26,x1,x2
add x27,x26,x2
ldr x28,[x4,#0]
ldp x29,x30,[x4,#16]
L__ntt60_w4_dft6_pruned_4in_soa8_ls64_asm_lp:
ld64b x0,[x25]
ld64b x8,[x27]
st64b x0,[sp]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,sp,#64
st64b x0,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
add x16,sp,#128
st64b x0,[x16]
ld64b x0,[sp]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[sp]
ldr x16,[sp,#376]
add x16,x27,x16
ld64b x0,[x16]
ld64b x8,[x26]
add x16,sp,#192
st64b x0,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x19]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
st64b x8,[x21]
ld64b x8,[sp]
add x8,x8,x0
sub x0,x8,x0,lsl #1
add x9,x9,x1
sub x1,x9,x1,lsl #1
add x10,x10,x2
sub x2,x10,x2,lsl #1
add x11,x11,x3
sub x3,x11,x3,lsl #1
add x12,x12,x4
sub x4,x12,x4,lsl #1
add x13,x13,x5
sub x5,x13,x5,lsl #1
add x14,x14,x6
sub x6,x14,x6,lsl #1
add x15,x15,x7
sub x7,x15,x7,lsl #1
ldr x16,[sp,#368]
ldp x29,x30,[x16,#48]
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
st64b x8,[x23]
st64b x0,[x24]
add x16,sp,#192
ld64b x0,[x16]
ld64b x8,[x21]
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
add x16,sp,#128
ld64b x0,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
ldr x16,[sp,#368]
ldp x29,x30,[x16,#32]
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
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
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
st64b x0,[x21]
st64b x8,[x22]
add x16,sp,#64
ld64b x0,[x16]
ld64b x8,[x19]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x0,[x19]
st64b x8,[x20]
ldr x16,[sp,#368]
ldp x29,x30,[x16,#16]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
add x26,x26,#64
add x27,x27,#64
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne L__ntt60_w4_dft6_pruned_4in_soa8_ls64_asm_lp
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L__ntt60_w4_dft6_pruned_4in_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w4_idft6_cyc_soa8_ls64_asm
_ntt60_w4_idft6_cyc_soa8_ls64_asm:
cbz x1,L__ntt60_w4_idft6_cyc_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#384
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x1,[sp,#352]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
ldp x28,x27,[x3,#0]
ldp x25,x26,[x3,#16]
ldp x29,x30,[x3,#32]
L__ntt60_w4_idft6_cyc_soa8_ls64_asm_lp:
ld64b x0,[x21]
ld64b x8,[x23]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
add x16,sp,#192
st64b x8,[x16]
ld64b x8,[x19]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
smulh x16,x8,x27
msub x8,x16,x28,x8
smulh x16,x9,x27
msub x9,x16,x28,x9
smulh x16,x10,x27
msub x10,x16,x28,x10
smulh x16,x11,x27
msub x11,x16,x28,x11
smulh x16,x12,x27
msub x12,x16,x28,x12
smulh x16,x13,x27
msub x13,x16,x28,x13
smulh x16,x14,x27
msub x14,x16,x28,x14
smulh x16,x15,x27
msub x15,x16,x28,x15
st64b x8,[sp]
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
smulh x16,x0,x27
msub x0,x16,x28,x0
smulh x16,x1,x27
msub x1,x16,x28,x1
smulh x16,x2,x27
msub x2,x16,x28,x2
smulh x16,x3,x27
msub x3,x16,x28,x3
smulh x16,x4,x27
msub x4,x16,x28,x4
smulh x16,x5,x27
msub x5,x16,x28,x5
smulh x16,x6,x27
msub x6,x16,x28,x6
smulh x16,x7,x27
msub x7,x16,x28,x7
add x16,sp,#192
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ld64b x0,[x22]
ld64b x8,[x24]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
add x16,sp,#192
st64b x8,[x16]
ld64b x8,[x20]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
smulh x16,x8,x27
msub x8,x16,x28,x8
smulh x16,x9,x27
msub x9,x16,x28,x9
smulh x16,x10,x27
msub x10,x16,x28,x10
smulh x16,x11,x27
msub x11,x16,x28,x11
smulh x16,x12,x27
msub x12,x16,x28,x12
smulh x16,x13,x27
msub x13,x16,x28,x13
smulh x16,x14,x27
msub x14,x16,x28,x14
smulh x16,x15,x27
msub x15,x16,x28,x15
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
smulh x16,x0,x27
msub x0,x16,x28,x0
smulh x16,x1,x27
msub x1,x16,x28,x1
smulh x16,x2,x27
msub x2,x16,x28,x2
smulh x16,x3,x27
msub x3,x16,x28,x3
smulh x16,x4,x27
msub x4,x16,x28,x4
smulh x16,x5,x27
msub x5,x16,x28,x5
smulh x16,x6,x27
msub x6,x16,x28,x6
smulh x16,x7,x27
msub x7,x16,x28,x7
st64b x8,[x20]
add x16,sp,#192
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
add x16,sp,#192
st64b x8,[x16]
add x16,sp,#64
ld64b x8,[x16]
add x8,x8,x0
sub x0,x8,x0,lsl #1
add x9,x9,x1
sub x1,x9,x1,lsl #1
add x10,x10,x2
sub x2,x10,x2,lsl #1
add x11,x11,x3
sub x3,x11,x3,lsl #1
add x12,x12,x4
sub x4,x12,x4,lsl #1
add x13,x13,x5
sub x5,x13,x5,lsl #1
add x14,x14,x6
sub x6,x14,x6,lsl #1
add x15,x15,x7
sub x7,x15,x7,lsl #1
st64b x8,[x21]
st64b x0,[x22]
add x16,sp,#128
ld64b x0,[x16]
add x16,sp,#192
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x0,[x23]
st64b x8,[x24]
ld64b x0,[sp]
ld64b x8,[x20]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x0,[x19]
st64b x8,[x20]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne L__ntt60_w4_idft6_cyc_soa8_ls64_asm_lp
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L__ntt60_w4_idft6_cyc_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w4_r8_gs_twl_idft3_6x_24e_ls64_asm
_ntt60_w4_r8_gs_twl_idft3_6x_24e_ls64_asm:
cbz x1,L__ntt60_w4_r8_gs_twl_idft3_6x_24e_ls64_asm_ret
mov x9,sp
sub x10,x9,#320
and sp,x10,#-64
stp x19,x20,[sp,#192]
stp x21,x22,[sp,#208]
stp x23,x24,[sp,#224]
stp x25,x26,[sp,#240]
stp x27,x28,[sp,#256]
stp x29,x30,[sp,#272]
stp x9,x1,[sp,#288]
stp x3,x5,[sp,#304]
mov x20,x0
add x21,x0,x2
add x27,x21,x2
mov x22,x4
ldp x28,x19,[x3,#0]
ldp x29,x30,[x3,#16]
ldp x23,x24,[x3,#32]
ldp x25,x26,[x3,#48]
L__ntt60_w4_r8_gs_twl_idft3_6x_24e_ls64_asm_lp:
ld64b x0,[x21]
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
smulh x16,x0,x19
msub x0,x16,x28,x0
add x0,x0,x1
sub x8,x0,x1,lsl #1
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
mov x4,x8
mov x6,x9
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x16,x22,#64
ld64b x8,[x16]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
st64b x0,[sp]
ld64b x0,[x27]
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
smulh x16,x0,x19
msub x0,x16,x28,x0
add x0,x0,x1
sub x8,x0,x1,lsl #1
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
mov x4,x8
mov x6,x9
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x16,x22,#64
ld64b x8,[x16]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x16,sp,#64
st64b x0,[x16]
ld64b x0,[x20]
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
smulh x16,x0,x19
msub x0,x16,x28,x0
add x0,x0,x1
sub x8,x0,x1,lsl #1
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
mov x4,x8
mov x6,x9
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x16,x22,#64
ld64b x8,[x16]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x16,sp,#128
st64b x0,[x16]
ldr x16,[sp,#312]
ldp x23,x24,[x16,#16]
ldp x25,x26,[x16,#32]
ld64b x0,[sp]
add x16,sp,#64
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x24
mul x17,x8,x23
msub x8,x16,x28,x17
smulh x16,x9,x24
mul x17,x9,x23
msub x9,x16,x28,x17
smulh x16,x10,x24
mul x17,x10,x23
msub x10,x16,x28,x17
smulh x16,x11,x24
mul x17,x11,x23
msub x11,x16,x28,x17
smulh x16,x12,x24
mul x17,x12,x23
msub x12,x16,x28,x17
smulh x16,x13,x24
mul x17,x13,x23
msub x13,x16,x28,x17
smulh x16,x14,x24
mul x17,x14,x23
msub x14,x16,x28,x17
smulh x16,x15,x24
mul x17,x15,x23
msub x15,x16,x28,x17
st64b x8,[sp]
add x16,sp,#128
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
st64b x8,[x20]
smulh x16,x0,x26
mul x17,x0,x25
msub x0,x16,x28,x17
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x3,x26
mul x17,x3,x25
msub x3,x16,x28,x17
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
msub x6,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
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
ld64b x8,[sp]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
st64b x0,[x21]
st64b x8,[x27]
ldr x16,[sp,#304]
ldp x23,x24,[x16,#32]
ldp x25,x26,[x16,#48]
add x20,x20,#64
add x21,x21,#64
add x27,x27,#64
add x22,x22,#128
ldr x16,[sp,#296]
subs x16,x16,#1
str x16,[sp,#296]
b.ne L__ntt60_w4_r8_gs_twl_idft3_6x_24e_ls64_asm_lp
ldr x9,[sp,#288]
ldp x19,x20,[sp,#192]
ldp x21,x22,[sp,#208]
ldp x23,x24,[sp,#224]
ldp x25,x26,[sp,#240]
ldp x27,x28,[sp,#256]
ldp x29,x30,[sp,#272]
mov sp,x9
L__ntt60_w4_r8_gs_twl_idft3_6x_24e_ls64_asm_ret:
ret

// V63 L3 W6 bar8-elimination kernels: gstwl_sub4q & tr8_sub4q strictly on c <= 885 (5x excluded); idft6_cyc_7x strictly on c <= 748.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | 17/17 25-stage safe.
.p2align 4
.globl _ntt60_w6_r8_gs_twl_sub4q_ls64_asm
_ntt60_w6_r8_gs_twl_sub4q_ls64_asm:
cbz x1,L__ntt60_w6_r8_gs_twl_sub4q_ls64_asm_ret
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
L__ntt60_w6_r8_gs_twl_sub4q_ls64_asm_lp:
ld64b x0,[x20]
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
mov x4,x8
mov x6,x9
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne L__ntt60_w6_r8_gs_twl_sub4q_ls64_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w6_r8_gs_twl_sub4q_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w6_r8_gs_twl_tr8_sub4q_ls64_asm
_ntt60_w6_r8_gs_twl_tr8_sub4q_ls64_asm:
cbz x2,L__ntt60_w6_r8_gs_twl_tr8_sub4q_ls64_asm_ret
mov x9,sp
sub x10,x9,#192
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
stp x9,x5,[sp,#160]
mov x27,x0
mov x20,x1
mov x21,x2
mov x22,x4
ldp x28,x19,[x3,#0]
ldp x29,x30,[x3,#16]
ldp x23,x24,[x3,#32]
ldp x25,x26,[x3,#48]
L__ntt60_w6_r8_gs_twl_tr8_sub4q_ls64_asm_lp:
ld64b x0,[x20]
add x20,x20,#64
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
mov x4,x8
mov x6,x9
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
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
mov x4,x8
mov x6,x9
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x27
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x27,x27,#16
subs x21,x21,#1
b.ne L__ntt60_w6_r8_gs_twl_tr8_sub4q_ls64_asm_lp
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L__ntt60_w6_r8_gs_twl_tr8_sub4q_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w6_idft6_cyc_7x_soa8_ls64_asm
_ntt60_w6_idft6_cyc_7x_soa8_ls64_asm:
cbz x1,L__ntt60_w6_idft6_cyc_7x_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#384
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x1,[sp,#352]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
ldp x28,x27,[x3,#0]
ldp x25,x26,[x3,#16]
ldp x29,x30,[x3,#32]
L__ntt60_w6_idft6_cyc_7x_soa8_ls64_asm_lp:
ld64b x0,[x21]
ld64b x8,[x23]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
add x16,sp,#192
st64b x8,[x16]
ld64b x8,[x19]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x17,x8,x28,lsr #1
smulh x16,x17,x27
msub x8,x16,x28,x8
add x17,x9,x28,lsr #1
smulh x16,x17,x27
msub x9,x16,x28,x9
add x17,x10,x28,lsr #1
smulh x16,x17,x27
msub x10,x16,x28,x10
add x17,x11,x28,lsr #1
smulh x16,x17,x27
msub x11,x16,x28,x11
add x17,x12,x28,lsr #1
smulh x16,x17,x27
msub x12,x16,x28,x12
add x17,x13,x28,lsr #1
smulh x16,x17,x27
msub x13,x16,x28,x13
add x17,x14,x28,lsr #1
smulh x16,x17,x27
msub x14,x16,x28,x14
add x17,x15,x28,lsr #1
smulh x16,x17,x27
msub x15,x16,x28,x15
st64b x8,[sp]
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,sp,#192
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ld64b x0,[x22]
ld64b x8,[x24]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
add x16,sp,#192
st64b x8,[x16]
ld64b x8,[x20]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x17,x8,x28,lsr #1
smulh x16,x17,x27
msub x8,x16,x28,x8
add x17,x9,x28,lsr #1
smulh x16,x17,x27
msub x9,x16,x28,x9
add x17,x10,x28,lsr #1
smulh x16,x17,x27
msub x10,x16,x28,x10
add x17,x11,x28,lsr #1
smulh x16,x17,x27
msub x11,x16,x28,x11
add x17,x12,x28,lsr #1
smulh x16,x17,x27
msub x12,x16,x28,x12
add x17,x13,x28,lsr #1
smulh x16,x17,x27
msub x13,x16,x28,x13
add x17,x14,x28,lsr #1
smulh x16,x17,x27
msub x14,x16,x28,x14
add x17,x15,x28,lsr #1
smulh x16,x17,x27
msub x15,x16,x28,x15
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x8,[x20]
add x16,sp,#192
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
add x16,sp,#192
st64b x8,[x16]
add x16,sp,#64
ld64b x8,[x16]
add x8,x8,x0
sub x0,x8,x0,lsl #1
add x9,x9,x1
sub x1,x9,x1,lsl #1
add x10,x10,x2
sub x2,x10,x2,lsl #1
add x11,x11,x3
sub x3,x11,x3,lsl #1
add x12,x12,x4
sub x4,x12,x4,lsl #1
add x13,x13,x5
sub x5,x13,x5,lsl #1
add x14,x14,x6
sub x6,x14,x6,lsl #1
add x15,x15,x7
sub x7,x15,x7,lsl #1
st64b x8,[x21]
st64b x0,[x22]
add x16,sp,#128
ld64b x0,[x16]
add x16,sp,#192
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x0,[x23]
st64b x8,[x24]
ld64b x0,[sp]
ld64b x8,[x20]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x0,[x19]
st64b x8,[x20]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne L__ntt60_w6_idft6_cyc_7x_soa8_ls64_asm_lp
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L__ntt60_w6_idft6_cyc_7x_soa8_ls64_asm_ret:
ret

// --- L1 36/10 Ir/8e fold_mask_surv_v62 ---
// V62 Cyclic SoA8 fold_mask_surv (36 Ir/8e surviving, 10 Ir/8e skipped; 0 redundant root_ma mul).
.p2align 4
.globl _ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm
_ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm:
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x19,x0
mov x25,x0
mov x20,x1
mov x21,x2
cbz x3,L__ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm_done
ldp x23,x24,[x4,#0]
ldp x26,x27,[x4,#16]
ldp x29,x30,[x4,#32]
add x22,x26,x3
L__ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm_lp:
sub x16,x26,x27
cmp x16,x29
b.hs L__ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm_chk_bnd
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x24
msub x0,x16,x23,x0
add x1,x1,x9
smulh x16,x1,x24
msub x1,x16,x23,x1
add x2,x2,x10
smulh x16,x2,x24
msub x2,x16,x23,x2
add x3,x3,x11
smulh x16,x3,x24
msub x3,x16,x23,x3
add x4,x4,x12
smulh x16,x4,x24
msub x4,x16,x23,x4
add x5,x5,x13
smulh x16,x5,x24
msub x5,x16,x23,x5
add x6,x6,x14
smulh x16,x6,x24
msub x6,x16,x23,x6
add x7,x7,x15
smulh x16,x7,x24
msub x7,x16,x23,x7
st64b x0,[x19]
add x19,x19,#64
L__ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm_next:
add x20,x20,#64
add x21,x21,#64
add x26,x26,#1
cmp x26,x22
b.lo L__ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm_lp
L__ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm_done:
sub x0,x19,x25
lsr x0,x0,#6
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
ret
L__ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm_chk_bnd:
cmp x26,x30
b.ne L__ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm_next
ld64b x0,[x20]
smulh x16,x0,x24
msub x0,x16,x23,x0
smulh x16,x1,x24
msub x1,x16,x23,x1
smulh x16,x2,x24
msub x2,x16,x23,x2
smulh x16,x3,x24
msub x3,x16,x23,x3
smulh x16,x4,x24
msub x4,x16,x23,x4
smulh x16,x5,x24
msub x5,x16,x23,x5
smulh x16,x6,x24
msub x6,x16,x23,x6
smulh x16,x7,x24
msub x7,x16,x23,x7
st64b x0,[x19]
add x19,x19,#64
b L__ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm_next
