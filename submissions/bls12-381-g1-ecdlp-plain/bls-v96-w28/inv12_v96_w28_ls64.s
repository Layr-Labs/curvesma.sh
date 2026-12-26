// Track W28 x17 +9q/end-ptr INV12_TW (999 Ir/96e) + Zero-Bar bp2b_nomov_nobar_{p,m}_u16 (525.0 Ir/64e, +ls64).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_v94_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm
_ntt60_v94_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm:
cbz x1,L1
mov x9,sp
sub x10,x9,#1088
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
str x2,[sp,#168]
mov x20,x0
add x16,x1,x1,lsl #1
add x16,x0,x16,lsl #8
str x16,[sp,#176]
add x27,sp,#960
mov x30,x3
add x29,x30,#1,lsl #12
add x29,x29,#384
ldp x28,x24,[x2,#0]
add x17,x28,x28,lsl #3
add x19,sp,#192
ldp x21,x22,[x2,#16]
mov x23,x4
L0:
ld64b x0,[x20]
smulh x16,x0,x24
msub x0,x16,x28,x0
smulh x16,x1,x24
msub x1,x16,x28,x1
smulh x16,x2,x24
msub x2,x16,x28,x2
smulh x16,x3,x24
msub x3,x16,x28,x3
smulh x16,x4,x24
msub x4,x16,x28,x4
smulh x16,x5,x24
msub x5,x16,x28,x5
smulh x16,x6,x24
msub x6,x16,x28,x6
smulh x16,x7,x24
msub x7,x16,x28,x7
add x0,x0,x17
add x1,x1,x17
add x2,x2,x17
add x3,x3,x17
add x4,x4,x17
add x5,x5,x17
add x6,x6,x17
add x7,x7,x17
add x16,x20,#384
ld64b x8,[x16]
ldp x25,x26,[x23,#16]
smulh x16,x8,x26
mul x8,x8,x25
madd x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
madd x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
madd x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
madd x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
madd x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
madd x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
madd x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
madd x15,x16,x28,x15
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
st64b x0,[x27]
add x16,sp,#320
st64b x8,[x16]
add x16,x20,#192
ld64b x0,[x16]
ldp x25,x26,[x23,#0]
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
add x16,x20,#576
ld64b x8,[x16]
ldp x25,x26,[x23,#32]
smulh x16,x8,x26
mul x8,x8,x25
madd x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
madd x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
madd x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
madd x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
madd x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
madd x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
madd x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
madd x15,x16,x28,x15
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
smulh x16,x8,x22
mul x8,x8,x21
msub x8,x16,x28,x8
smulh x16,x9,x22
mul x9,x9,x21
msub x9,x16,x28,x9
smulh x16,x10,x22
mul x10,x10,x21
msub x10,x16,x28,x10
smulh x16,x11,x22
mul x11,x11,x21
msub x11,x16,x28,x11
smulh x16,x12,x22
mul x12,x12,x21
msub x12,x16,x28,x12
smulh x16,x13,x22
mul x13,x13,x21
msub x13,x16,x28,x13
smulh x16,x14,x22
mul x14,x14,x21
msub x14,x16,x28,x14
smulh x16,x15,x22
mul x15,x15,x21
msub x15,x16,x28,x15
add x16,sp,#640
st64b x8,[x16]
ld64b x8,[x27]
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
st64b x8,[x27]
add x16,sp,#448
st64b x0,[x16]
add x16,sp,#320
ld64b x0,[x16]
add x16,sp,#640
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
add x16,sp,#320
st64b x0,[x16]
add x16,sp,#640
st64b x8,[x16]
add x16,x20,#256
ld64b x0,[x16]
smulh x16,x0,x24
msub x0,x16,x28,x0
smulh x16,x1,x24
msub x1,x16,x28,x1
smulh x16,x2,x24
msub x2,x16,x28,x2
smulh x16,x3,x24
msub x3,x16,x28,x3
smulh x16,x4,x24
msub x4,x16,x28,x4
smulh x16,x5,x24
msub x5,x16,x28,x5
smulh x16,x6,x24
msub x6,x16,x28,x6
smulh x16,x7,x24
msub x7,x16,x28,x7
add x16,x20,#640
ld64b x8,[x16]
ldp x25,x26,[x23,#16]
smulh x16,x8,x26
mul x8,x8,x25
madd x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
madd x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
madd x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
madd x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
madd x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
madd x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
madd x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
madd x15,x16,x28,x15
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
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#384
st64b x8,[x16]
add x16,x20,#448
ld64b x0,[x16]
ldp x25,x26,[x23,#0]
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
add x16,x20,#64
ld64b x8,[x16]
ldp x25,x26,[x23,#32]
smulh x16,x8,x26
mul x8,x8,x25
madd x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
madd x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
madd x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
madd x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
madd x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
madd x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
madd x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
madd x15,x16,x28,x15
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
smulh x16,x8,x22
mul x8,x8,x21
msub x8,x16,x28,x8
smulh x16,x9,x22
mul x9,x9,x21
msub x9,x16,x28,x9
smulh x16,x10,x22
mul x10,x10,x21
msub x10,x16,x28,x10
smulh x16,x11,x22
mul x11,x11,x21
msub x11,x16,x28,x11
smulh x16,x12,x22
mul x12,x12,x21
msub x12,x16,x28,x12
smulh x16,x13,x22
mul x13,x13,x21
msub x13,x16,x28,x13
smulh x16,x14,x22
mul x14,x14,x21
msub x14,x16,x28,x14
smulh x16,x15,x22
mul x15,x15,x21
msub x15,x16,x28,x15
add x16,sp,#704
st64b x8,[x16]
add x16,sp,#256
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
add x16,sp,#256
st64b x8,[x16]
add x16,sp,#512
st64b x0,[x16]
add x16,sp,#384
ld64b x0,[x16]
add x16,sp,#704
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
add x16,sp,#384
st64b x0,[x16]
add x16,sp,#704
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
smulh x16,x0,x24
msub x0,x16,x28,x0
smulh x16,x1,x24
msub x1,x16,x28,x1
smulh x16,x2,x24
msub x2,x16,x28,x2
smulh x16,x3,x24
msub x3,x16,x28,x3
smulh x16,x4,x24
msub x4,x16,x28,x4
smulh x16,x5,x24
msub x5,x16,x28,x5
smulh x16,x6,x24
msub x6,x16,x28,x6
smulh x16,x7,x24
msub x7,x16,x28,x7
add x16,x20,#128
ld64b x8,[x16]
ldp x25,x26,[x23,#16]
smulh x16,x8,x26
mul x8,x8,x25
madd x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
madd x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
madd x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
madd x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
madd x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
madd x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
madd x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
madd x15,x16,x28,x15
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
st64b x8,[sp]
add x16,x20,#704
ld64b x0,[x16]
ldp x25,x26,[x23,#0]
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
add x16,x20,#320
ld64b x8,[x16]
ldp x25,x26,[x23,#32]
smulh x16,x8,x26
mul x8,x8,x25
madd x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
madd x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
madd x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
madd x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
madd x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
madd x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
madd x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
madd x15,x16,x28,x15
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
smulh x16,x8,x22
mul x8,x8,x21
msub x8,x16,x28,x8
smulh x16,x9,x22
mul x9,x9,x21
msub x9,x16,x28,x9
smulh x16,x10,x22
mul x10,x10,x21
msub x10,x16,x28,x10
smulh x16,x11,x22
mul x11,x11,x21
msub x11,x16,x28,x11
smulh x16,x12,x22
mul x12,x12,x21
msub x12,x16,x28,x12
smulh x16,x13,x22
mul x13,x13,x21
msub x13,x16,x28,x13
smulh x16,x14,x22
mul x14,x14,x21
msub x14,x16,x28,x14
smulh x16,x15,x22
mul x15,x15,x21
msub x15,x16,x28,x15
add x16,sp,#768
st64b x8,[x16]
ld64b x8,[x19]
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
st64b x8,[x19]
add x16,sp,#576
st64b x0,[x16]
ld64b x0,[sp]
add x16,sp,#768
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
st64b x0,[sp]
ldr x16,[sp,#168]
ldp x25,x26,[x16,#32]
add x16,sp,#704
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
add x16,sp,#768
st64b x8,[x16]
add x16,sp,#640
ld64b x8,[x16]
lsl x16,x8,#1
add x8,x16,x0,lsl #1
sub x0,x16,x0
lsl x16,x9,#1
add x9,x16,x1,lsl #1
sub x1,x16,x1
lsl x16,x10,#1
add x10,x16,x2,lsl #1
sub x2,x16,x2
lsl x16,x11,#1
add x11,x16,x3,lsl #1
sub x3,x16,x3
lsl x16,x12,#1
add x12,x16,x4,lsl #1
sub x4,x16,x4
lsl x16,x13,#1
add x13,x16,x5,lsl #1
sub x5,x16,x5
lsl x16,x14,#1
add x14,x16,x6,lsl #1
sub x6,x16,x6
lsl x16,x15,#1
add x15,x16,x7,lsl #1
sub x7,x16,x7
add x16,x30,#1920
st64b x8,[x16]
add x16,sp,#768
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
add x16,x29,#2560
st64b x0,[x16]
st64b x8,[x29]
add x16,sp,#384
ld64b x0,[x16]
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
st64b x8,[sp]
add x16,sp,#320
ld64b x8,[x16]
lsl x16,x8,#1
add x8,x16,x0,lsl #1
sub x0,x16,x0
lsl x16,x9,#1
add x9,x16,x1,lsl #1
sub x1,x16,x1
lsl x16,x10,#1
add x10,x16,x2,lsl #1
sub x2,x16,x2
lsl x16,x11,#1
add x11,x16,x3,lsl #1
sub x3,x16,x3
lsl x16,x12,#1
add x12,x16,x4,lsl #1
sub x4,x16,x4
lsl x16,x13,#1
add x13,x16,x5,lsl #1
sub x5,x16,x5
lsl x16,x14,#1
add x14,x16,x6,lsl #1
sub x6,x16,x6
lsl x16,x15,#1
add x15,x16,x7,lsl #1
sub x7,x16,x7
add x16,x29,#1280
st64b x8,[x16]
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
add x16,x30,#3200
st64b x0,[x16]
add x16,x30,#640
st64b x8,[x16]
add x16,sp,#512
ld64b x0,[x16]
add x16,sp,#576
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
add x16,sp,#576
st64b x8,[x16]
add x16,sp,#448
ld64b x8,[x16]
lsl x16,x8,#1
add x8,x16,x0,lsl #1
sub x0,x16,x0
lsl x16,x9,#1
add x9,x16,x1,lsl #1
sub x1,x16,x1
lsl x16,x10,#1
add x10,x16,x2,lsl #1
sub x2,x16,x2
lsl x16,x11,#1
add x11,x16,x3,lsl #1
sub x3,x16,x3
lsl x16,x12,#1
add x12,x16,x4,lsl #1
sub x4,x16,x4
lsl x16,x13,#1
add x13,x16,x5,lsl #1
sub x5,x16,x5
lsl x16,x14,#1
add x14,x16,x6,lsl #1
sub x6,x16,x6
lsl x16,x15,#1
add x15,x16,x7,lsl #1
sub x7,x16,x7
add x16,x30,#3840
st64b x8,[x16]
add x16,sp,#576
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
add x16,x30,#1280
st64b x0,[x16]
add x16,x29,#1920
st64b x8,[x16]
add x16,sp,#256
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
st64b x8,[x19]
ld64b x8,[x27]
lsl x16,x8,#1
add x8,x16,x0,lsl #1
sub x0,x16,x0
lsl x16,x9,#1
add x9,x16,x1,lsl #1
sub x1,x16,x1
lsl x16,x10,#1
add x10,x16,x2,lsl #1
sub x2,x16,x2
lsl x16,x11,#1
add x11,x16,x3,lsl #1
sub x3,x16,x3
lsl x16,x12,#1
add x12,x16,x4,lsl #1
sub x4,x16,x4
lsl x16,x13,#1
add x13,x16,x5,lsl #1
sub x5,x16,x5
lsl x16,x14,#1
add x14,x16,x6,lsl #1
sub x6,x16,x6
lsl x16,x15,#1
add x15,x16,x7,lsl #1
sub x7,x16,x7
st64b x8,[x30]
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
add x16,x29,#640
st64b x0,[x16]
add x16,x30,#2560
st64b x8,[x16]
add x20,x20,#768
mov x16,#7680
add x30,x30,x16
add x29,x29,x16
ldr x16,[sp,#176]
cmp x20,x16
b.ne L0
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L1:
ret
.p2align 4
.globl _ntt60_v95_18x_bp2b_nomov_nobar_u16_ls64_asm
_ntt60_v95_18x_bp2b_nomov_nobar_u16_ls64_asm:
cbz x1,L6
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x22,x3
ldp x28,x19,[x2,#0]
ldp x29,x30,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
and x27,x1,#15
lsr x21,x1,#4
cbz x21,L3
L2:
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
madd x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x17,x2,x8
msub x2,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
smulh x16,x1,x13
mul x17,x1,x12
msub x1,x16,x28,x17
smulh x16,x5,x15
mul x17,x5,x14
madd x5,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x17,x3,x8
msub x3,x16,x28,x17
smulh x16,x7,x11
mul x17,x7,x10
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
mul x17,x4,x12
madd x4,x16,x28,x17
smulh x16,x2,x15
mul x17,x2,x14
msub x2,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
smulh x16,x1,x11
mul x17,x1,x10
msub x1,x16,x28,x17
smulh x16,x5,x13
mul x17,x5,x12
madd x5,x16,x28,x17
smulh x16,x3,x15
mul x17,x3,x14
msub x3,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x5,x11
mul x17,x5,x10
madd x5,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x7,x15
mul x17,x7,x14
madd x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
madd x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x17,x2,x8
msub x2,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
smulh x16,x1,x13
mul x17,x1,x12
msub x1,x16,x28,x17
smulh x16,x5,x15
mul x17,x5,x14
madd x5,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x17,x3,x8
msub x3,x16,x28,x17
smulh x16,x7,x11
mul x17,x7,x10
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
mul x17,x4,x12
madd x4,x16,x28,x17
smulh x16,x2,x15
mul x17,x2,x14
msub x2,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
smulh x16,x1,x11
mul x17,x1,x10
msub x1,x16,x28,x17
smulh x16,x5,x13
mul x17,x5,x12
madd x5,x16,x28,x17
smulh x16,x3,x15
mul x17,x3,x14
msub x3,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x5,x11
mul x17,x5,x10
madd x5,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x7,x15
mul x17,x7,x14
madd x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
madd x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x17,x2,x8
msub x2,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
smulh x16,x1,x13
mul x17,x1,x12
msub x1,x16,x28,x17
smulh x16,x5,x15
mul x17,x5,x14
madd x5,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x17,x3,x8
msub x3,x16,x28,x17
smulh x16,x7,x11
mul x17,x7,x10
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
mul x17,x4,x12
madd x4,x16,x28,x17
smulh x16,x2,x15
mul x17,x2,x14
msub x2,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
smulh x16,x1,x11
mul x17,x1,x10
msub x1,x16,x28,x17
smulh x16,x5,x13
mul x17,x5,x12
madd x5,x16,x28,x17
smulh x16,x3,x15
mul x17,x3,x14
msub x3,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x5,x11
mul x17,x5,x10
madd x5,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x7,x15
mul x17,x7,x14
madd x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
madd x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x17,x2,x8
msub x2,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
smulh x16,x1,x13
mul x17,x1,x12
msub x1,x16,x28,x17
smulh x16,x5,x15
mul x17,x5,x14
madd x5,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x17,x3,x8
msub x3,x16,x28,x17
smulh x16,x7,x11
mul x17,x7,x10
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
mul x17,x4,x12
madd x4,x16,x28,x17
smulh x16,x2,x15
mul x17,x2,x14
msub x2,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
smulh x16,x1,x11
mul x17,x1,x10
msub x1,x16,x28,x17
smulh x16,x5,x13
mul x17,x5,x12
madd x5,x16,x28,x17
smulh x16,x3,x15
mul x17,x3,x14
msub x3,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x5,x11
mul x17,x5,x10
madd x5,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x7,x15
mul x17,x7,x14
madd x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne L2
L3:
cbz x27,L5
L4:
ld64b x0,[x20]
ldp x10,x11,[x22,#0]
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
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
add x22,x22,#112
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
smulh x16,x6,x30
mul x17,x6,x29
madd x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
subs x27,x27,#1
b.ne L4
L5:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L6:
ret
.p2align 4
.globl _ntt60_v95_18x_bp2b_nomov_nobar_m_u16_ls64_asm
_ntt60_v95_18x_bp2b_nomov_nobar_m_u16_ls64_asm:
cbz x1,L11
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x22,x3
ldp x28,x19,[x2,#0]
ldp x29,x30,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
and x27,x1,#15
lsr x21,x1,#4
cbz x21,L8
L7:
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
madd x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
madd x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
madd x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x17,x2,x8
madd x2,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x1,x13
mul x17,x1,x12
madd x1,x16,x28,x17
smulh x16,x5,x15
mul x17,x5,x14
msub x5,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x17,x3,x8
madd x3,x16,x28,x17
smulh x16,x7,x11
mul x17,x7,x10
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
mul x17,x4,x12
msub x4,x16,x28,x17
smulh x16,x2,x15
mul x17,x2,x14
madd x2,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
mul x17,x6,x8
msub x6,x16,x28,x17
smulh x16,x1,x11
mul x17,x1,x10
madd x1,x16,x28,x17
smulh x16,x5,x13
mul x17,x5,x12
msub x5,x16,x28,x17
smulh x16,x3,x15
mul x17,x3,x14
madd x3,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
mul x17,x7,x8
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
mul x17,x4,x10
msub x4,x16,x28,x17
smulh x16,x2,x13
mul x17,x2,x12
madd x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
msub x6,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
madd x1,x16,x28,x17
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
madd x3,x16,x28,x17
smulh x16,x7,x15
mul x17,x7,x14
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
madd x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
madd x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
madd x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x17,x2,x8
madd x2,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x1,x13
mul x17,x1,x12
madd x1,x16,x28,x17
smulh x16,x5,x15
mul x17,x5,x14
msub x5,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x17,x3,x8
madd x3,x16,x28,x17
smulh x16,x7,x11
mul x17,x7,x10
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
mul x17,x4,x12
msub x4,x16,x28,x17
smulh x16,x2,x15
mul x17,x2,x14
madd x2,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
mul x17,x6,x8
msub x6,x16,x28,x17
smulh x16,x1,x11
mul x17,x1,x10
madd x1,x16,x28,x17
smulh x16,x5,x13
mul x17,x5,x12
msub x5,x16,x28,x17
smulh x16,x3,x15
mul x17,x3,x14
madd x3,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
mul x17,x7,x8
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
mul x17,x4,x10
msub x4,x16,x28,x17
smulh x16,x2,x13
mul x17,x2,x12
madd x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
msub x6,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
madd x1,x16,x28,x17
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
madd x3,x16,x28,x17
smulh x16,x7,x15
mul x17,x7,x14
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
madd x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
madd x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
madd x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x17,x2,x8
madd x2,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x1,x13
mul x17,x1,x12
madd x1,x16,x28,x17
smulh x16,x5,x15
mul x17,x5,x14
msub x5,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x17,x3,x8
madd x3,x16,x28,x17
smulh x16,x7,x11
mul x17,x7,x10
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
mul x17,x4,x12
msub x4,x16,x28,x17
smulh x16,x2,x15
mul x17,x2,x14
madd x2,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
mul x17,x6,x8
msub x6,x16,x28,x17
smulh x16,x1,x11
mul x17,x1,x10
madd x1,x16,x28,x17
smulh x16,x5,x13
mul x17,x5,x12
msub x5,x16,x28,x17
smulh x16,x3,x15
mul x17,x3,x14
madd x3,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
mul x17,x7,x8
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
mul x17,x4,x10
msub x4,x16,x28,x17
smulh x16,x2,x13
mul x17,x2,x12
madd x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
msub x6,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
madd x1,x16,x28,x17
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
madd x3,x16,x28,x17
smulh x16,x7,x15
mul x17,x7,x14
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
madd x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
madd x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
madd x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x17,x2,x8
madd x2,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x1,x13
mul x17,x1,x12
madd x1,x16,x28,x17
smulh x16,x5,x15
mul x17,x5,x14
msub x5,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x17,x3,x8
madd x3,x16,x28,x17
smulh x16,x7,x11
mul x17,x7,x10
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
mul x17,x4,x12
msub x4,x16,x28,x17
smulh x16,x2,x15
mul x17,x2,x14
madd x2,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
mul x17,x6,x8
msub x6,x16,x28,x17
smulh x16,x1,x11
mul x17,x1,x10
madd x1,x16,x28,x17
smulh x16,x5,x13
mul x17,x5,x12
msub x5,x16,x28,x17
smulh x16,x3,x15
mul x17,x3,x14
madd x3,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
mul x17,x7,x8
msub x7,x16,x28,x17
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
mul x17,x4,x10
msub x4,x16,x28,x17
smulh x16,x2,x13
mul x17,x2,x12
madd x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
msub x6,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
madd x1,x16,x28,x17
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
madd x3,x16,x28,x17
smulh x16,x7,x15
mul x17,x7,x14
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne L7
L8:
cbz x27,L10
L9:
ld64b x0,[x20]
ldp x10,x11,[x22,#0]
smulh x16,x4,x11
mul x17,x4,x10
msub x4,x16,x28,x17
ldp x10,x11,[x22,#16]
smulh x16,x2,x11
mul x17,x2,x10
madd x2,x16,x28,x17
ldp x10,x11,[x22,#32]
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
ldp x10,x11,[x22,#48]
smulh x16,x1,x11
mul x17,x1,x10
madd x1,x16,x28,x17
ldp x10,x11,[x22,#64]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
ldp x10,x11,[x22,#80]
smulh x16,x3,x11
mul x17,x3,x10
madd x3,x16,x28,x17
ldp x10,x11,[x22,#96]
smulh x16,x7,x11
mul x17,x7,x10
msub x7,x16,x28,x17
add x22,x22,#112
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
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x8,x4,x6
sub x9,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
madd x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
madd x7,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x8,x5
sub x5,x8,x5
add x3,x9,x7
sub x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
subs x27,x27,#1
b.ne L9
L10:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L11:
ret
