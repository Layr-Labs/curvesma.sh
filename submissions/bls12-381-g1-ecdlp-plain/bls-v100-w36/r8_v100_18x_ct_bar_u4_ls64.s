// Track W36 9-fused F26O r8_ct_bar_u4 Sign-Absorbed Pair with bar_neg (1895.5 avg / 256e, -59.5 vs W35).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_v100_18x_r8_ct_bar_u4_ls64_asm
_ntt60_v100_18x_r8_ct_bar_u4_ls64_asm:
mov x12,#0
b Lbr_st
.globl _ntt60_v100_18x_r8_ct_bar_start1_u4_ls64_asm
_ntt60_v100_18x_r8_ct_bar_start1_u4_ls64_asm:
mov x12,#1
b Lbr_st
.globl _ntt60_v100_18x_r8_ct_bar_neg1_u4_ls64_asm
_ntt60_v100_18x_r8_ct_bar_neg1_u4_ls64_asm:
mov x12,#4
Lbr_st:
cbz x1,L5
cbz x5,L5
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
str x12,[sp,#424]
mov x20,x0
mov x22,x3
add x16,x3,x5,lsl #7
stp x1,x16,[sp,#368]
lsl x16,x2,#2
stp x2,x16,[sp,#384]
ldp x28,x17,[x4,#0]
and x16,x1,#3
cbnz x16,L0
cmp x2,x1,lsl #6
b.ne L0
L0f:
ldp x16,x9,[sp,#384]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x20,x9
add x27,x23,x9
add x30,x24,x9
add x21,x19,x9
str x23,[sp,#464]
ldr x16,[sp,#424]
add x15,x16,#1
str x15,[sp,#424]
tbz x16,#2,L1
tbz x16,#0,L1n_en
L1:
ld64b x0,[x20]
ld64b x8,[x29]
smulh x16,x0,x17
msub x0,x16,x28,x0
smulh x16,x1,x17
msub x1,x16,x28,x1
smulh x16,x2,x17
msub x2,x16,x28,x2
smulh x16,x3,x17
msub x3,x16,x28,x3
smulh x16,x4,x17
msub x4,x16,x28,x4
smulh x16,x5,x17
msub x5,x16,x28,x5
smulh x16,x6,x17
msub x6,x16,x28,x6
smulh x16,x7,x17
msub x7,x16,x28,x7
ldp x25,x26,[x22,#0]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[x23]
ld64b x8,[x27]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x24]
ld64b x8,[x30]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ldp x25,x26,[x22,#16]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x19]
ld64b x8,[x21]
smulh x16,x0,x26
mul x0,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
msub x7,x16,x28,x7
ldp x25,x26,[x22,#48]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x23]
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
ld64b x0,[x24]
ldp x25,x26,[x22,#80]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[x29]
ld64b x8,[sp]
ldp x25,x26,[x22,#32]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x29]
st64b x0,[sp]
ld64b x0,[x27]
ld64b x8,[x21]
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
ldp x25,x26,[x22,#96]
smulh x16,x0,x26
mul x0,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
msub x7,x16,x28,x7
ldp x25,x26,[x22,#112]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x29]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[x22,#64]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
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
st64b x8,[x19]
st64b x0,[x21]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x19,x19,#64
add x29,x29,#64
add x27,x27,#64
add x30,x30,#64
add x21,x21,#64
ld64b x0,[x20]
ld64b x8,[x29]
smulh x16,x0,x17
msub x0,x16,x28,x0
smulh x16,x1,x17
msub x1,x16,x28,x1
smulh x16,x2,x17
msub x2,x16,x28,x2
smulh x16,x3,x17
msub x3,x16,x28,x3
smulh x16,x4,x17
msub x4,x16,x28,x4
smulh x16,x5,x17
msub x5,x16,x28,x5
smulh x16,x6,x17
msub x6,x16,x28,x6
smulh x16,x7,x17
msub x7,x16,x28,x7
ldp x25,x26,[x22,#0]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[x23]
ld64b x8,[x27]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x24]
ld64b x8,[x30]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ldp x25,x26,[x22,#16]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x19]
ld64b x8,[x21]
smulh x16,x0,x26
mul x0,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
msub x7,x16,x28,x7
ldp x25,x26,[x22,#48]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x23]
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
ld64b x0,[x24]
ldp x25,x26,[x22,#80]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[x29]
ld64b x8,[sp]
ldp x25,x26,[x22,#32]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x29]
st64b x0,[sp]
ld64b x0,[x27]
ld64b x8,[x21]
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
ldp x25,x26,[x22,#96]
smulh x16,x0,x26
mul x0,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
msub x7,x16,x28,x7
ldp x25,x26,[x22,#112]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x29]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[x22,#64]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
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
st64b x8,[x19]
st64b x0,[x21]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x19,x19,#64
add x29,x29,#64
add x27,x27,#64
add x30,x30,#64
add x21,x21,#64
ldr x16,[sp,#464]
cmp x20,x16
b.ne L1
L1d:
mov x20,x21
add x22,x22,#128
ldr x16,[sp,#376]
cmp x22,x16
b.ne L0f
b L4e
L1n_en:
neg x17,x17
mov x15,#1
str x15,[sp,#440]
b Lneg_lp
L0:
lsl x9,x2,#3
str x9,[sp,#480]
L0g:
str x20,[sp,#408]
ldp x16,x9,[sp,#384]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x20,x9
add x27,x23,x9
add x30,x24,x9
add x21,x19,x9
ldr x16,[sp,#368]
add x9,x20,x16,lsl #6
str x9,[sp,#464]
ldr x16,[sp,#424]
add x15,x16,#1
str x15,[sp,#424]
tbz x16,#2,L3
tbz x16,#0,L3n_en
L3:
ld64b x0,[x20]
ld64b x8,[x29]
smulh x16,x0,x17
msub x0,x16,x28,x0
smulh x16,x1,x17
msub x1,x16,x28,x1
smulh x16,x2,x17
msub x2,x16,x28,x2
smulh x16,x3,x17
msub x3,x16,x28,x3
smulh x16,x4,x17
msub x4,x16,x28,x4
smulh x16,x5,x17
msub x5,x16,x28,x5
smulh x16,x6,x17
msub x6,x16,x28,x6
smulh x16,x7,x17
msub x7,x16,x28,x7
ldp x25,x26,[x22,#0]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[x23]
ld64b x8,[x27]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x24]
ld64b x8,[x30]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ldp x25,x26,[x22,#16]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x19]
ld64b x8,[x21]
smulh x16,x0,x26
mul x0,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
msub x7,x16,x28,x7
ldp x25,x26,[x22,#48]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x23]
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
ld64b x0,[x24]
ldp x25,x26,[x22,#80]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[x29]
ld64b x8,[sp]
ldp x25,x26,[x22,#32]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x29]
st64b x0,[sp]
ld64b x0,[x27]
ld64b x8,[x21]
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
ldp x25,x26,[x22,#96]
smulh x16,x0,x26
mul x0,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
msub x7,x16,x28,x7
ldp x25,x26,[x22,#112]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x29]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[x22,#64]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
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
st64b x8,[x19]
st64b x0,[x21]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x19,x19,#64
add x29,x29,#64
add x27,x27,#64
add x30,x30,#64
add x21,x21,#64
ldr x16,[sp,#464]
cmp x20,x16
b.ne L3
L3d:
ldr x20,[sp,#408]
ldr x16,[sp,#480]
add x20,x20,x16
add x22,x22,#128
ldr x16,[sp,#376]
cmp x22,x16
b.ne L0g
b L4e
L3n_en:
neg x17,x17
str xzr,[sp,#440]
Lneg_lp:
ld64b x0,[x20]
ld64b x8,[x29]
smulh x16,x0,x17
madd x0,x16,x28,x0
smulh x16,x1,x17
madd x1,x16,x28,x1
smulh x16,x2,x17
madd x2,x16,x28,x2
smulh x16,x3,x17
madd x3,x16,x28,x3
smulh x16,x4,x17
madd x4,x16,x28,x4
smulh x16,x5,x17
madd x5,x16,x28,x5
smulh x16,x6,x17
madd x6,x16,x28,x6
smulh x16,x7,x17
madd x7,x16,x28,x7
ldp x25,x26,[x22,#0]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[x23]
ld64b x8,[x27]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x24]
ld64b x8,[x30]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ldp x25,x26,[x22,#16]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x19]
ld64b x8,[x21]
smulh x16,x0,x26
mul x0,x0,x25
madd x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
madd x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
madd x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
madd x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
madd x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
madd x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
madd x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
madd x7,x16,x28,x7
ldp x25,x26,[x22,#48]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x23]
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
ld64b x0,[x24]
ldp x25,x26,[x22,#80]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[x29]
ld64b x8,[sp]
ldp x25,x26,[x22,#32]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x29]
st64b x0,[sp]
ld64b x0,[x27]
ld64b x8,[x21]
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
ldp x25,x26,[x22,#96]
smulh x16,x0,x26
mul x0,x0,x25
madd x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
madd x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
madd x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
madd x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
madd x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
madd x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
madd x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
madd x7,x16,x28,x7
ldp x25,x26,[x22,#112]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x29]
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
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[x22,#64]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x0,[x19]
st64b x8,[x21]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x19,x19,#64
add x29,x29,#64
add x27,x27,#64
add x30,x30,#64
add x21,x21,#64
ldr x16,[sp,#464]
cmp x20,x16
b.ne Lneg_lp
neg x17,x17
ldr x16,[sp,#440]
cbnz x16,L1d
b L3d
L4e:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L5:
ret

.p2align 4
.globl _ntt60_v100_18x_r8_ct_bar_exit_u1_ls64_asm
_ntt60_v100_18x_r8_ct_bar_exit_u1_ls64_asm:
mov x12,#0
b Lxb_st
.globl _ntt60_v100_18x_r8_ct_bar_exit_neg1_u1_ls64_asm
_ntt60_v100_18x_r8_ct_bar_exit_neg1_u1_ls64_asm:
mov x12,#4
Lxb_st:
cbz x1,Lxb_5
cbz x5,Lxb_5
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
str x12,[sp,#424]
mov x20,x0
mov x22,x3
add x16,x3,x5,lsl #7
stp x1,x16,[sp,#368]
lsl x16,x2,#2
stp x2,x16,[sp,#384]
lsl x9,x2,#3
str x9,[sp,#480]
ldp x28,x17,[x4,#0]
Lxb_g:
str x20,[sp,#408]
ldp x16,x9,[sp,#384]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x20,x9
add x27,x23,x9
add x30,x24,x9
add x21,x19,x9
ldr x16,[sp,#368]
add x9,x20,x16,lsl #6
str x9,[sp,#464]
ldr x16,[sp,#424]
add x15,x16,#1
str x15,[sp,#424]
tbz x16,#2,Lxb_p
tbz x16,#0,Lxb_ne
Lxb_p:
ld64b x0,[x20]
ld64b x8,[x29]
smulh x16,x0,x17
msub x0,x16,x28,x0
smulh x16,x1,x17
msub x1,x16,x28,x1
smulh x16,x2,x17
msub x2,x16,x28,x2
smulh x16,x3,x17
msub x3,x16,x28,x3
smulh x16,x4,x17
msub x4,x16,x28,x4
smulh x16,x5,x17
msub x5,x16,x28,x5
smulh x16,x6,x17
msub x6,x16,x28,x6
smulh x16,x7,x17
msub x7,x16,x28,x7
ldp x25,x26,[x22,#0]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[x23]
ld64b x8,[x27]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x24]
ld64b x8,[x30]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ldp x25,x26,[x22,#16]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x19]
ld64b x8,[x21]
smulh x16,x0,x26
mul x0,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
msub x7,x16,x28,x7
ldp x25,x26,[x22,#48]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x23]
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
ldp x25,x26,[x22,#64]
smulh x16,x0,x26
mul x0,x0,x25
madd x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
madd x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
madd x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
madd x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
madd x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
madd x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
madd x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
madd x7,x16,x28,x7
st64b x0,[x19]
ldp x25,x26,[x22,#80]
smulh x16,x8,x26
mul x8,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
msub x15,x16,x28,x15
ld64b x0,[x24]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[x29]
ld64b x8,[sp]
ldp x25,x26,[x22,#32]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x29]
st64b x0,[sp]
ld64b x0,[x27]
ld64b x8,[x21]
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
ldp x25,x26,[x22,#96]
smulh x16,x0,x26
mul x0,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
msub x7,x16,x28,x7
ldp x25,x26,[x22,#112]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x29]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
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
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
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
st64b x8,[x19]
st64b x0,[x21]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x19,x19,#64
add x29,x29,#64
add x27,x27,#64
add x30,x30,#64
add x21,x21,#64
ldr x16,[sp,#464]
cmp x20,x16
b.ne Lxb_p
Lxb_d:
ldr x20,[sp,#408]
ldr x16,[sp,#480]
add x20,x20,x16
add x22,x22,#128
ldr x16,[sp,#376]
cmp x22,x16
b.ne Lxb_g
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
Lxb_5:
ret
Lxb_ne:
neg x17,x17
Lxb_n:
ld64b x0,[x20]
ld64b x8,[x29]
smulh x16,x0,x17
madd x0,x16,x28,x0
smulh x16,x1,x17
madd x1,x16,x28,x1
smulh x16,x2,x17
madd x2,x16,x28,x2
smulh x16,x3,x17
madd x3,x16,x28,x3
smulh x16,x4,x17
madd x4,x16,x28,x4
smulh x16,x5,x17
madd x5,x16,x28,x5
smulh x16,x6,x17
madd x6,x16,x28,x6
smulh x16,x7,x17
madd x7,x16,x28,x7
ldp x25,x26,[x22,#0]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[x23]
ld64b x8,[x27]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x24]
ld64b x8,[x30]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ldp x25,x26,[x22,#16]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x19]
ld64b x8,[x21]
smulh x16,x0,x26
mul x0,x0,x25
madd x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
madd x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
madd x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
madd x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
madd x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
madd x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
madd x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
madd x7,x16,x28,x7
ldp x25,x26,[x22,#48]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x23]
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
ldp x25,x26,[x22,#64]
smulh x16,x0,x26
mul x0,x0,x25
madd x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
madd x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
madd x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
madd x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
madd x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
madd x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
madd x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
madd x7,x16,x28,x7
st64b x0,[x19]
ldp x25,x26,[x22,#80]
smulh x16,x8,x26
mul x8,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
msub x15,x16,x28,x15
ld64b x0,[x24]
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
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[x29]
ld64b x8,[sp]
ldp x25,x26,[x22,#32]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x8,[x29]
st64b x0,[sp]
ld64b x0,[x27]
ld64b x8,[x21]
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
ldp x25,x26,[x22,#96]
smulh x16,x0,x26
mul x0,x0,x25
madd x0,x16,x28,x0
smulh x16,x1,x26
mul x1,x1,x25
madd x1,x16,x28,x1
smulh x16,x2,x26
mul x2,x2,x25
madd x2,x16,x28,x2
smulh x16,x3,x26
mul x3,x3,x25
madd x3,x16,x28,x3
smulh x16,x4,x26
mul x4,x4,x25
madd x4,x16,x28,x4
smulh x16,x5,x26
mul x5,x5,x25
madd x5,x16,x28,x5
smulh x16,x6,x26
mul x6,x6,x25
madd x6,x16,x28,x6
smulh x16,x7,x26
mul x7,x7,x25
madd x7,x16,x28,x7
ldp x25,x26,[x22,#112]
smulh x16,x8,x26
madd x8,x8,x25,x0
madd x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
madd x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
madd x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
madd x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
madd x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
madd x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
madd x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
madd x15,x16,x28,x15
sub x7,x15,x7,lsl #1
st64b x0,[x21]
ld64b x0,[x29]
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
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x0,[x19]
st64b x8,[x21]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x19,x19,#64
add x29,x29,#64
add x27,x27,#64
add x30,x30,#64
add x21,x21,#64
ldr x16,[sp,#464]
cmp x20,x16
b.ne Lxb_n
neg x17,x17
b Lxb_d
