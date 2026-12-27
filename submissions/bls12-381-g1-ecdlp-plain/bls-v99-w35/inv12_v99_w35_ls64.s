// Track W35 6-fused inv12_crt10 (919 Ir/96e) + 6-fused bp2b_nobar{,_m}_u16 (477 Ir/64e).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_v99_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm
_ntt60_v99_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm:
cbz x1,Li12_1
mov x9,sp
sub x10,x9,#1024
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
ldp x16,x17,[x2,#32]
stp x16,x17,[sp,#176]
mov x20,x0
mov x27,x1
mov x30,x3
add x29,x30,#1,lsl #12
add x29,x29,#384
ldp x28,x24,[x2,#0]
add x19,sp,#256
ldp x21,x22,[x2,#16]
mov x23,x4
add x17,sp,#896
Li12_0:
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
smulh x16,x0,x22
mul x0,x0,x21
msub x0,x16,x28,x0
smulh x16,x1,x22
mul x1,x1,x21
msub x1,x16,x28,x1
smulh x16,x2,x22
mul x2,x2,x21
msub x2,x16,x28,x2
smulh x16,x3,x22
mul x3,x3,x21
msub x3,x16,x28,x3
smulh x16,x4,x22
mul x4,x4,x21
msub x4,x16,x28,x4
smulh x16,x5,x22
mul x5,x5,x21
msub x5,x16,x28,x5
smulh x16,x6,x22
mul x6,x6,x21
msub x6,x16,x28,x6
smulh x16,x7,x22
mul x7,x7,x21
msub x7,x16,x28,x7
st64b x8,[sp]
st64b x0,[x19]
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
add x16,x20,#384
ld64b x8,[x16]
ldp x25,x26,[x23,#16]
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
add x16,sp,#512
st64b x0,[x16]
ld64b x0,[sp]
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
add x16,sp,#320
st64b x8,[x16]
add x16,sp,#640
st64b x0,[x16]
add x16,sp,#512
ld64b x0,[x16]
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
add x16,sp,#512
st64b x0,[x16]
add x16,sp,#832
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
add x0,x0,x28,lsl #3
add x1,x1,x28,lsl #3
add x2,x2,x28,lsl #3
add x3,x3,x28,lsl #3
add x4,x4,x28,lsl #3
add x5,x5,x28,lsl #3
add x6,x6,x28,lsl #3
add x7,x7,x28,lsl #3
add x16,x20,#640
ld64b x8,[x16]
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
st64b x8,[sp]
st64b x0,[x19]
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
smulh x16,x0,x22
mul x0,x0,x21
msub x0,x16,x28,x0
smulh x16,x1,x22
mul x1,x1,x21
msub x1,x16,x28,x1
smulh x16,x2,x22
mul x2,x2,x21
msub x2,x16,x28,x2
smulh x16,x3,x22
mul x3,x3,x21
msub x3,x16,x28,x3
smulh x16,x4,x22
mul x4,x4,x21
msub x4,x16,x28,x4
smulh x16,x5,x22
mul x5,x5,x21
msub x5,x16,x28,x5
smulh x16,x6,x22
mul x6,x6,x21
msub x6,x16,x28,x6
smulh x16,x7,x22
mul x7,x7,x21
msub x7,x16,x28,x7
st64b x0,[x17]
ld64b x0,[sp]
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
ld64b x0,[x19]
ld64b x8,[x17]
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
add x16,sp,#576
st64b x0,[x16]
st64b x8,[x17]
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
add x0,x0,x28,lsl #3
add x1,x1,x28,lsl #3
add x2,x2,x28,lsl #3
add x3,x3,x28,lsl #3
add x4,x4,x28,lsl #3
add x5,x5,x28,lsl #3
add x6,x6,x28,lsl #3
add x7,x7,x28,lsl #3
add x16,x20,#128
ld64b x8,[x16]
ldp x25,x26,[x23,#16]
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
st64b x8,[sp]
add x16,sp,#768
st64b x0,[x16]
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
smulh x16,x0,x22
mul x0,x0,x21
msub x0,x16,x28,x0
smulh x16,x1,x22
mul x1,x1,x21
msub x1,x16,x28,x1
smulh x16,x2,x22
mul x2,x2,x21
msub x2,x16,x28,x2
smulh x16,x3,x22
mul x3,x3,x21
msub x3,x16,x28,x3
smulh x16,x4,x22
mul x4,x4,x21
msub x4,x16,x28,x4
smulh x16,x5,x22
mul x5,x5,x21
msub x5,x16,x28,x5
smulh x16,x6,x22
mul x6,x6,x21
msub x6,x16,x28,x6
smulh x16,x7,x22
mul x7,x7,x21
msub x7,x16,x28,x7
st64b x0,[x19]
ld64b x0,[sp]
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
add x16,sp,#448
st64b x0,[x16]
st64b x8,[sp]
add x16,sp,#768
ld64b x0,[x16]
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
st64b x0,[x19]
ldp x25,x26,[sp,#176]
ld64b x0,[x17]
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
st64b x8,[x17]
add x16,sp,#832
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x30,#1920
st64b x8,[x16]
add x16,sp,#832
ld64b x8,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
ld64b x8,[x17]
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
st64b x0,[x29]
add x16,x29,#2560
st64b x8,[x16]
add x16,sp,#704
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
add x16,sp,#640
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x30,#3840
st64b x8,[x16]
add x16,sp,#640
ld64b x8,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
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
add x16,x29,#1920
st64b x0,[x16]
add x16,x30,#1280
st64b x8,[x16]
add x16,sp,#576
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
st64b x8,[sp]
add x16,sp,#512
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x29,#1280
st64b x8,[x16]
add x16,sp,#512
ld64b x8,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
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
add x16,x30,#640
st64b x0,[x16]
add x16,x30,#3200
st64b x8,[x16]
add x16,sp,#384
ld64b x0,[x16]
add x16,sp,#448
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
st64b x8,[sp]
add x16,sp,#320
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
st64b x8,[x30]
ld64b x8,[x16]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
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
add x16,x30,#2560
st64b x0,[x16]
add x16,x29,#640
st64b x8,[x16]
add x20,x20,#768
mov x16,#7680
add x30,x30,x16
add x29,x29,x16
subs x27,x27,#1
b.ne Li12_0
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
Li12_1:
ret
.p2align 4

.p2align 4

.p2align 4
.globl _ntt60_v99_18x_bp2b_nomov_nobar_u16_ls64_asm
_ntt60_v99_18x_bp2b_nomov_nobar_u16_ls64_asm:
cbz x1,Lbn_6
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
cbz x21,Lbn_3
Lbn_2:
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
madd x4,x4,x8,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x11
mul x2,x2,x10
msub x2,x16,x28,x2
smulh x16,x6,x13
madd x6,x6,x12,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x15
mul x1,x1,x14
msub x1,x16,x28,x1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
madd x5,x5,x8,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x11
mul x3,x3,x10
msub x3,x16,x28,x3
smulh x16,x7,x13
madd x7,x7,x12,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
madd x4,x4,x14,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x2,x2,x8
msub x2,x16,x28,x2
smulh x16,x6,x11
madd x6,x6,x10,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x13
mul x1,x1,x12
msub x1,x16,x28,x1
smulh x16,x5,x15
madd x5,x5,x14,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x3,x3,x8
msub x3,x16,x28,x3
smulh x16,x7,x11
madd x7,x7,x10,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
madd x4,x4,x12,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x15
mul x2,x2,x14
msub x2,x16,x28,x2
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
madd x6,x6,x8,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
smulh x16,x5,x13
madd x5,x5,x12,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x15
mul x3,x3,x14
msub x3,x16,x28,x3
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
madd x7,x7,x8,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
madd x4,x4,x10,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x13
mul x2,x2,x12
msub x2,x16,x28,x2
smulh x16,x6,x15
madd x6,x6,x14,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x1,x1,x8
msub x1,x16,x28,x1
smulh x16,x5,x11
madd x5,x5,x10,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x13
mul x3,x3,x12
msub x3,x16,x28,x3
smulh x16,x7,x15
madd x7,x7,x14,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#64
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
madd x4,x4,x8,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x11
mul x2,x2,x10
msub x2,x16,x28,x2
smulh x16,x6,x13
madd x6,x6,x12,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x15
mul x1,x1,x14
msub x1,x16,x28,x1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
madd x5,x5,x8,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x11
mul x3,x3,x10
msub x3,x16,x28,x3
smulh x16,x7,x13
madd x7,x7,x12,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
madd x4,x4,x14,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x2,x2,x8
msub x2,x16,x28,x2
smulh x16,x6,x11
madd x6,x6,x10,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x13
mul x1,x1,x12
msub x1,x16,x28,x1
smulh x16,x5,x15
madd x5,x5,x14,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x3,x3,x8
msub x3,x16,x28,x3
smulh x16,x7,x11
madd x7,x7,x10,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
madd x4,x4,x12,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x15
mul x2,x2,x14
msub x2,x16,x28,x2
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
madd x6,x6,x8,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
smulh x16,x5,x13
madd x5,x5,x12,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x15
mul x3,x3,x14
msub x3,x16,x28,x3
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
madd x7,x7,x8,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
madd x4,x4,x10,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x13
mul x2,x2,x12
msub x2,x16,x28,x2
smulh x16,x6,x15
madd x6,x6,x14,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x1,x1,x8
msub x1,x16,x28,x1
smulh x16,x5,x11
madd x5,x5,x10,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x13
mul x3,x3,x12
msub x3,x16,x28,x3
smulh x16,x7,x15
madd x7,x7,x14,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#64
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
madd x4,x4,x8,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x11
mul x2,x2,x10
msub x2,x16,x28,x2
smulh x16,x6,x13
madd x6,x6,x12,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x15
mul x1,x1,x14
msub x1,x16,x28,x1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
madd x5,x5,x8,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x11
mul x3,x3,x10
msub x3,x16,x28,x3
smulh x16,x7,x13
madd x7,x7,x12,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
madd x4,x4,x14,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x2,x2,x8
msub x2,x16,x28,x2
smulh x16,x6,x11
madd x6,x6,x10,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x13
mul x1,x1,x12
msub x1,x16,x28,x1
smulh x16,x5,x15
madd x5,x5,x14,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x3,x3,x8
msub x3,x16,x28,x3
smulh x16,x7,x11
madd x7,x7,x10,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
madd x4,x4,x12,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x15
mul x2,x2,x14
msub x2,x16,x28,x2
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
madd x6,x6,x8,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
smulh x16,x5,x13
madd x5,x5,x12,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x15
mul x3,x3,x14
msub x3,x16,x28,x3
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
madd x7,x7,x8,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
madd x4,x4,x10,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x13
mul x2,x2,x12
msub x2,x16,x28,x2
smulh x16,x6,x15
madd x6,x6,x14,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x1,x1,x8
msub x1,x16,x28,x1
smulh x16,x5,x11
madd x5,x5,x10,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x13
mul x3,x3,x12
msub x3,x16,x28,x3
smulh x16,x7,x15
madd x7,x7,x14,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#64
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
madd x4,x4,x8,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x11
mul x2,x2,x10
msub x2,x16,x28,x2
smulh x16,x6,x13
madd x6,x6,x12,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x15
mul x1,x1,x14
msub x1,x16,x28,x1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
madd x5,x5,x8,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x11
mul x3,x3,x10
msub x3,x16,x28,x3
smulh x16,x7,x13
madd x7,x7,x12,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
madd x4,x4,x14,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x2,x2,x8
msub x2,x16,x28,x2
smulh x16,x6,x11
madd x6,x6,x10,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x13
mul x1,x1,x12
msub x1,x16,x28,x1
smulh x16,x5,x15
madd x5,x5,x14,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x3,x3,x8
msub x3,x16,x28,x3
smulh x16,x7,x11
madd x7,x7,x10,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
madd x4,x4,x12,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x15
mul x2,x2,x14
msub x2,x16,x28,x2
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
madd x6,x6,x8,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
smulh x16,x5,x13
madd x5,x5,x12,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x15
mul x3,x3,x14
msub x3,x16,x28,x3
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
madd x7,x7,x8,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
madd x4,x4,x10,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x13
mul x2,x2,x12
msub x2,x16,x28,x2
smulh x16,x6,x15
madd x6,x6,x14,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x1,x1,x8
msub x1,x16,x28,x1
smulh x16,x5,x11
madd x5,x5,x10,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x13
mul x3,x3,x12
msub x3,x16,x28,x3
smulh x16,x7,x15
madd x7,x7,x14,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#64
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne Lbn_2
Lbn_3:
cbz x27,Lbn_5
Lbn_4:
ld64b x0,[x20]
ldp x10,x11,[x22,#0]
smulh x16,x4,x11
madd x4,x4,x10,x0
madd x4,x16,x28,x4
sub x0,x4,x0,lsl #1
ldp x10,x11,[x22,#16]
smulh x16,x2,x11
mul x2,x2,x10
msub x2,x16,x28,x2
ldp x10,x11,[x22,#32]
smulh x16,x6,x11
madd x6,x6,x10,x2
madd x6,x16,x28,x6
sub x2,x6,x2,lsl #1
ldp x10,x11,[x22,#48]
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
ldp x10,x11,[x22,#64]
smulh x16,x5,x11
madd x5,x5,x10,x1
madd x5,x16,x28,x5
sub x1,x5,x1,lsl #1
ldp x10,x11,[x22,#80]
smulh x16,x3,x11
mul x3,x3,x10
msub x3,x16,x28,x3
ldp x10,x11,[x22,#96]
smulh x16,x7,x11
madd x7,x7,x10,x3
madd x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#112
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
msub x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
msub x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
msub x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
msub x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
subs x27,x27,#1
b.ne Lbn_4
Lbn_5:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
Lbn_6:
ret

.p2align 4
.globl _ntt60_v99_18x_bp2b_nomov_nobar_m_u16_ls64_asm
_ntt60_v99_18x_bp2b_nomov_nobar_m_u16_ls64_asm:
cbz x1,Lbm_6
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
cbz x21,Lbm_3
Lbm_2:
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
madd x4,x4,x8,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x11
mul x2,x2,x10
madd x2,x16,x28,x2
smulh x16,x6,x13
madd x6,x6,x12,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x15
mul x1,x1,x14
madd x1,x16,x28,x1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
madd x5,x5,x8,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x11
mul x3,x3,x10
madd x3,x16,x28,x3
smulh x16,x7,x13
madd x7,x7,x12,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
madd x4,x4,x14,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x2,x2,x8
madd x2,x16,x28,x2
smulh x16,x6,x11
madd x6,x6,x10,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x13
mul x1,x1,x12
madd x1,x16,x28,x1
smulh x16,x5,x15
madd x5,x5,x14,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x3,x3,x8
madd x3,x16,x28,x3
smulh x16,x7,x11
madd x7,x7,x10,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
madd x4,x4,x12,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x15
mul x2,x2,x14
madd x2,x16,x28,x2
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
madd x6,x6,x8,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x11
mul x1,x1,x10
madd x1,x16,x28,x1
smulh x16,x5,x13
madd x5,x5,x12,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x15
mul x3,x3,x14
madd x3,x16,x28,x3
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
madd x7,x7,x8,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
madd x4,x4,x10,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x13
mul x2,x2,x12
madd x2,x16,x28,x2
smulh x16,x6,x15
madd x6,x6,x14,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x1,x1,x8
madd x1,x16,x28,x1
smulh x16,x5,x11
madd x5,x5,x10,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x13
mul x3,x3,x12
madd x3,x16,x28,x3
smulh x16,x7,x15
madd x7,x7,x14,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#64
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
madd x4,x4,x8,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x11
mul x2,x2,x10
madd x2,x16,x28,x2
smulh x16,x6,x13
madd x6,x6,x12,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x15
mul x1,x1,x14
madd x1,x16,x28,x1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
madd x5,x5,x8,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x11
mul x3,x3,x10
madd x3,x16,x28,x3
smulh x16,x7,x13
madd x7,x7,x12,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
madd x4,x4,x14,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x2,x2,x8
madd x2,x16,x28,x2
smulh x16,x6,x11
madd x6,x6,x10,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x13
mul x1,x1,x12
madd x1,x16,x28,x1
smulh x16,x5,x15
madd x5,x5,x14,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x3,x3,x8
madd x3,x16,x28,x3
smulh x16,x7,x11
madd x7,x7,x10,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
madd x4,x4,x12,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x15
mul x2,x2,x14
madd x2,x16,x28,x2
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
madd x6,x6,x8,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x11
mul x1,x1,x10
madd x1,x16,x28,x1
smulh x16,x5,x13
madd x5,x5,x12,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x15
mul x3,x3,x14
madd x3,x16,x28,x3
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
madd x7,x7,x8,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
madd x4,x4,x10,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x13
mul x2,x2,x12
madd x2,x16,x28,x2
smulh x16,x6,x15
madd x6,x6,x14,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x1,x1,x8
madd x1,x16,x28,x1
smulh x16,x5,x11
madd x5,x5,x10,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x13
mul x3,x3,x12
madd x3,x16,x28,x3
smulh x16,x7,x15
madd x7,x7,x14,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#64
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
madd x4,x4,x8,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x11
mul x2,x2,x10
madd x2,x16,x28,x2
smulh x16,x6,x13
madd x6,x6,x12,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x15
mul x1,x1,x14
madd x1,x16,x28,x1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
madd x5,x5,x8,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x11
mul x3,x3,x10
madd x3,x16,x28,x3
smulh x16,x7,x13
madd x7,x7,x12,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
madd x4,x4,x14,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x2,x2,x8
madd x2,x16,x28,x2
smulh x16,x6,x11
madd x6,x6,x10,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x13
mul x1,x1,x12
madd x1,x16,x28,x1
smulh x16,x5,x15
madd x5,x5,x14,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x3,x3,x8
madd x3,x16,x28,x3
smulh x16,x7,x11
madd x7,x7,x10,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
madd x4,x4,x12,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x15
mul x2,x2,x14
madd x2,x16,x28,x2
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
madd x6,x6,x8,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x11
mul x1,x1,x10
madd x1,x16,x28,x1
smulh x16,x5,x13
madd x5,x5,x12,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x15
mul x3,x3,x14
madd x3,x16,x28,x3
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
madd x7,x7,x8,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
madd x4,x4,x10,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x13
mul x2,x2,x12
madd x2,x16,x28,x2
smulh x16,x6,x15
madd x6,x6,x14,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x1,x1,x8
madd x1,x16,x28,x1
smulh x16,x5,x11
madd x5,x5,x10,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x13
mul x3,x3,x12
madd x3,x16,x28,x3
smulh x16,x7,x15
madd x7,x7,x14,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#64
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x4,x9
madd x4,x4,x8,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x11
mul x2,x2,x10
madd x2,x16,x28,x2
smulh x16,x6,x13
madd x6,x6,x12,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x15
mul x1,x1,x14
madd x1,x16,x28,x1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
madd x5,x5,x8,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x11
mul x3,x3,x10
madd x3,x16,x28,x3
smulh x16,x7,x13
madd x7,x7,x12,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x15
madd x4,x4,x14,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x2,x9
mul x2,x2,x8
madd x2,x16,x28,x2
smulh x16,x6,x11
madd x6,x6,x10,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x13
mul x1,x1,x12
madd x1,x16,x28,x1
smulh x16,x5,x15
madd x5,x5,x14,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x3,x9
mul x3,x3,x8
madd x3,x16,x28,x3
smulh x16,x7,x11
madd x7,x7,x10,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x13
madd x4,x4,x12,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x15
mul x2,x2,x14
madd x2,x16,x28,x2
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x6,x9
madd x6,x6,x8,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
smulh x16,x1,x11
mul x1,x1,x10
madd x1,x16,x28,x1
smulh x16,x5,x13
madd x5,x5,x12,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x15
mul x3,x3,x14
madd x3,x16,x28,x3
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x7,x9
madd x7,x7,x8,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x4,x11
madd x4,x4,x10,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
smulh x16,x2,x13
mul x2,x2,x12
madd x2,x16,x28,x2
smulh x16,x6,x15
madd x6,x6,x14,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x1,x9
mul x1,x1,x8
madd x1,x16,x28,x1
smulh x16,x5,x11
madd x5,x5,x10,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
smulh x16,x3,x13
mul x3,x3,x12
madd x3,x16,x28,x3
smulh x16,x7,x15
madd x7,x7,x14,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#64
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne Lbm_2
Lbm_3:
cbz x27,Lbm_5
Lbm_4:
ld64b x0,[x20]
ldp x10,x11,[x22,#0]
smulh x16,x4,x11
madd x4,x4,x10,x0
msub x4,x16,x28,x4
sub x0,x4,x0,lsl #1
ldp x10,x11,[x22,#16]
smulh x16,x2,x11
mul x2,x2,x10
madd x2,x16,x28,x2
ldp x10,x11,[x22,#32]
smulh x16,x6,x11
madd x6,x6,x10,x2
msub x6,x16,x28,x6
sub x2,x6,x2,lsl #1
ldp x10,x11,[x22,#48]
smulh x16,x1,x11
mul x1,x1,x10
madd x1,x16,x28,x1
ldp x10,x11,[x22,#64]
smulh x16,x5,x11
madd x5,x5,x10,x1
msub x5,x16,x28,x5
sub x1,x5,x1,lsl #1
ldp x10,x11,[x22,#80]
smulh x16,x3,x11
mul x3,x3,x10
madd x3,x16,x28,x3
ldp x10,x11,[x22,#96]
smulh x16,x7,x11
madd x7,x7,x10,x3
msub x7,x16,x28,x7
sub x3,x7,x3,lsl #1
add x22,x22,#112
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x7,x30
mul x7,x7,x29
madd x7,x16,x28,x7
smulh x16,x2,x30
madd x17,x2,x29,x0
madd x8,x16,x28,x17
sub x9,x8,x0,lsl #1
add x0,x4,x5
sub x4,x0,x5,lsl #1
add x2,x6,x7
sub x6,x2,x7,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x1,x24
mul x1,x1,x23
madd x1,x16,x28,x1
smulh x16,x3,x26
madd x17,x3,x25,x1
madd x5,x16,x28,x17
sub x7,x5,x1,lsl #1
sub x1,x5,x8
sub x5,x1,x5,lsl #1
sub x3,x9,x7
add x7,x9,x7
st64b x0,[x20]
add x20,x20,#64
subs x27,x27,#1
b.ne Lbm_4
Lbm_5:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
Lbm_6:
ret
