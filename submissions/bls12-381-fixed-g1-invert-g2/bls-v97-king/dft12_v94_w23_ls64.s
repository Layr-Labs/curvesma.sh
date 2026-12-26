// Track AQ v97 live-os2 + 7-ptr FWD12 + strided-pinned bp2b_bar_u16 (+ls64).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_v94_18x_fwd12_1mul_bar4_bar048_soa8_ls64_asm
_ntt60_v94_18x_fwd12_1mul_bar4_bar048_soa8_ls64_asm:
cbz x1,Lf12_ret
mov x9,sp
sub x10,x9,#896
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
mov x20,x0
add x16,x1,x1,lsl #1
add x16,x0,x16,lsl #8
str x16,[sp,#168]
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
stp x21,x22,[sp,#176]
ldp x16,x17,[x2,#32]
stp x16,x17,[sp,#192]
add x23,sp,#256
add x24,sp,#320
add x25,sp,#384
add x29,sp,#448
add x30,sp,#512
add x26,sp,#576
add x27,sp,#640
add x17,sp,#768
Lf12_L0:
ld64b x0,[x20]
add x16,x20,#192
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
st64b x8,[x23]
add x16,x20,#128
ld64b x0,[x16]
add x16,x20,#320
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
st64b x0,[x24]
st64b x8,[x25]
add x16,x20,#256
ld64b x0,[x16]
add x16,x20,#64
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
st64b x0,[x29]
st64b x8,[x30]
add x16,x20,#384
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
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
st64b x0,[x26]
st64b x8,[x27]
add x16,x20,#640
ld64b x0,[x16]
add x16,x20,#448
ld64b x8,[x16]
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
add x16,sp,#704
st64b x0,[x16]
st64b x8,[x17]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#704
ld64b x8,[x16]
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
add x16,sp,#832
st64b x0,[x16]
ldp x21,x22,[sp,#192]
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
st64b x0,[x17]
ld64b x0,[x26]
lsl x16,x0,#1
add x0,x16,x8,lsl #1
sub x8,x16,x8
lsl x16,x1,#1
add x1,x16,x9,lsl #1
sub x9,x16,x9
lsl x16,x2,#1
add x2,x16,x10,lsl #1
sub x10,x16,x10
lsl x16,x3,#1
add x3,x16,x11,lsl #1
sub x11,x16,x11
lsl x16,x4,#1
add x4,x16,x12,lsl #1
sub x12,x16,x12
lsl x16,x5,#1
add x5,x16,x13,lsl #1
sub x13,x16,x13
lsl x16,x6,#1
add x6,x16,x14,lsl #1
sub x14,x16,x14
lsl x16,x7,#1
add x7,x16,x15,lsl #1
sub x15,x16,x15
add x16,x20,#576
st64b x0,[x16]
ld64b x0,[x17]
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
add x16,x20,#64
st64b x8,[x16]
add x16,x20,#320
st64b x0,[x16]
add x16,sp,#704
ld64b x0,[x16]
add x16,sp,#832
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
st64b x8,[x26]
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
add x16,x20,#192
st64b x8,[x16]
ld64b x8,[x26]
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
add x16,x20,#448
st64b x0,[x16]
add x16,x20,#704
st64b x8,[x16]
ld64b x0,[x29]
ld64b x8,[x24]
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
st64b x0,[x26]
ld64b x0,[sp]
lsl x16,x0,#1
add x0,x16,x8,lsl #1
sub x8,x16,x8
lsl x16,x1,#1
add x1,x16,x9,lsl #1
sub x9,x16,x9
lsl x16,x2,#1
add x2,x16,x10,lsl #1
sub x10,x16,x10
lsl x16,x3,#1
add x3,x16,x11,lsl #1
sub x11,x16,x11
lsl x16,x4,#1
add x4,x16,x12,lsl #1
sub x12,x16,x12
lsl x16,x5,#1
add x5,x16,x13,lsl #1
sub x13,x16,x13
lsl x16,x6,#1
add x6,x16,x14,lsl #1
sub x14,x16,x14
lsl x16,x7,#1
add x7,x16,x15,lsl #1
sub x15,x16,x15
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
st64b x0,[x20]
ld64b x0,[x26]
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
add x16,x20,#512
st64b x8,[x16]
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
add x16,x20,#256
st64b x0,[x16]
ld64b x0,[x25]
ld64b x8,[x30]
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
st64b x8,[x26]
ld64b x8,[x23]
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
add x16,x20,#384
st64b x8,[x16]
ld64b x8,[x26]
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
add x16,x20,#128
st64b x0,[x16]
add x16,x20,#640
st64b x8,[x16]
add x20,x20,#768
ldp x21,x22,[sp,#176]
ldr x16,[sp,#168]
cmp x20,x16
b.ne Lf12_L0
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
Lf12_ret:
ret
.globl _ntt60_v94_18x_bp2b_nomov_bar_u16_ls64_asm
_ntt60_v94_18x_bp2b_nomov_bar_u16_ls64_asm:
cbz x1,Lbpb_ret
cbz x2,Lbpb_ret
sub sp,sp,#192
stp x19,x20,[sp,#80]
stp x21,x22,[sp,#96]
stp x23,x24,[sp,#112]
stp x25,x26,[sp,#128]
stp x27,x28,[sp,#144]
stp x29,x30,[sp,#160]
and x16,x2,#-16
mul x16,x16,x5
and x17,x2,#15
stp x16,x17,[sp,#32]
stp x0,x4,[sp,#48]
str x1,[sp,#64]
mov x30,x5
ldp x28,x27,[x3,#0]
ldp x25,x26,[x3,#16]
ldp x16,x17,[x3,#32]
stp x16,x17,[sp,#0]
ldp x16,x17,[x3,#48]
stp x16,x17,[sp,#16]
ldr x16,[sp,#40]
cbnz x16,Lbpb_g_gen
Lbpb_gf:
ldp x29,x16,[sp,#48]
ldp x8,x9,[x16,#0]
ldp x10,x11,[x16,#16]
ldp x12,x13,[x16,#32]
ldp x14,x15,[x16,#48]
ldp x19,x20,[x16,#64]
ldp x21,x22,[x16,#80]
ldp x23,x24,[x16,#96]
add x16,x16,#112
add x17,x29,#64
stp x17,x16,[sp,#48]
ldr x16,[sp,#32]
add x16,x29,x16
str x16,[sp,#72]
Lbpb_u16f:
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ldr x16,[sp,#72]
cmp x29,x16
b.ne Lbpb_u16f
ldr x16,[sp,#64]
subs x16,x16,#1
str x16,[sp,#64]
b.ne Lbpb_gf
Lbpb_done:
ldp x19,x20,[sp,#80]
ldp x21,x22,[sp,#96]
ldp x23,x24,[sp,#112]
ldp x25,x26,[sp,#128]
ldp x27,x28,[sp,#144]
ldp x29,x30,[sp,#160]
add sp,sp,#192
Lbpb_ret:
ret
Lbpb_g_gen:
ldp x29,x16,[sp,#48]
ldp x8,x9,[x16,#0]
ldp x10,x11,[x16,#16]
ldp x12,x13,[x16,#32]
ldp x14,x15,[x16,#48]
ldp x19,x20,[x16,#64]
ldp x21,x22,[x16,#80]
ldp x23,x24,[x16,#96]
add x16,x16,#112
add x17,x29,#64
stp x17,x16,[sp,#48]
ldp x16,x17,[sp,#32]
mul x17,x17,x30
add x16,x16,x17
add x16,x29,x16
str x16,[sp,#72]
Lbpb_u1:
ld64b x0,[x29]
smulh x16,x0,x27
msub x0,x16,x28,x0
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
smulh x16,x5,x20
mul x17,x5,x19
madd x5,x16,x28,x17
smulh x16,x3,x22
mul x17,x3,x21
msub x3,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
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
smulh x16,x3,x26
mul x17,x3,x25
madd x3,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
madd x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x16,x17,[sp,#0]
mul x16,x5,x16
smulh x17,x5,x17
msub x5,x17,x28,x16
ldp x16,x17,[sp,#16]
mul x16,x7,x16
smulh x17,x7,x17
msub x7,x17,x28,x16
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x16,x4,x6
sub x17,x4,x6
add x0,x0,x1
sub x4,x0,x1,lsl #1
add x2,x2,x3
sub x6,x2,x3,lsl #1
add x1,x16,x5
sub x5,x16,x5
add x3,x17,x7
sub x7,x17,x7
st64b x0,[x29]
add x29,x29,x30
ldr x16,[sp,#72]
cmp x29,x16
b.ne Lbpb_u1
ldr x16,[sp,#64]
subs x16,x16,#1
str x16,[sp,#64]
b.ne Lbpb_g_gen
b Lbpb_done
