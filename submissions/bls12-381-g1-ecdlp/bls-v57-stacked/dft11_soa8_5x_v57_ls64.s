// bls-v57-stacked (R2): ARM64 smulh-floor-safe centered 8-lane SoA8 Rader 2x5 DFT-11 (2,311 Ir/88e + 27 pro, exits [-1.02q, +1.04q]).
.text
.p2align 4
.globl _ntt60_v57_dft11_soa8_5x_ls64_asm
_ntt60_v57_dft11_soa8_5x_ls64_asm:
cbz x1,L__ntt60_v57_dft11_soa8_5x_ls64_asm_ret
mov x9,sp
sub x10,x9,#1024
and sp,x10,#-64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
str x9,[sp,#96]
mov x20,x0
mov x22,x1
mov x21,x2
mov x23,x3
ldp x28,x19,[x23,#0]
add x24,sp,#832
add x25,sp,#896
L__ntt60_v57_dft11_soa8_5x_ls64_asm_lp:
ld64b x0,[x20]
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
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
add x16,sp,#768
st64b x0,[x16]
add x16,x20,x21
ld64b x0,[x16]
add x17,x21,x21,lsl #2
add x16,x20,x17,lsl #1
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
add x16,sp,#128
st64b x0,[x16]
add x16,sp,#448
st64b x8,[x16]
add x17,x21,x21,lsl #3
add x16,x20,x17
ld64b x0,[x16]
add x16,x20,x21,lsl #1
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
add x16,sp,#192
st64b x0,[x16]
add x16,sp,#512
st64b x8,[x16]
add x16,x20,x21,lsl #2
ld64b x0,[x16]
sub x17,x21,x21,lsl #3
sub x16,x20,x17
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
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#576
st64b x8,[x16]
add x17,x21,x21,lsl #1
add x16,x20,x17
ld64b x0,[x16]
add x16,x20,x21,lsl #3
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
add x16,sp,#320
st64b x0,[x16]
add x16,sp,#640
st64b x8,[x16]
add x17,x21,x21,lsl #2
add x16,x20,x17
ld64b x0,[x16]
add x17,x21,x21,lsl #1
add x16,x20,x17,lsl #1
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
add x16,sp,#384
st64b x0,[x16]
add x16,sp,#704
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#384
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
add x16,sp,#192
st64b x8,[x16]
add x16,sp,#256
ld64b x0,[x16]
add x16,sp,#320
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
st64b x8,[x16]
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
sub x8,x8,x28,lsl #1
sub x9,x9,x28,lsl #1
sub x10,x10,x28,lsl #1
sub x11,x11,x28,lsl #1
sub x12,x12,x28,lsl #1
sub x13,x13,x28,lsl #1
sub x14,x14,x28,lsl #1
sub x15,x15,x28,lsl #1
add x16,sp,#384
st64b x0,[x16]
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
add x16,sp,#128
st64b x0,[x16]
st64b x0,[x24]
ldp x26,x27,[x23,#16]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
ld64b x0,[x24]
add x0,x0,x8
sub x0,x0,x28
add x1,x1,x9
sub x1,x1,x28
add x2,x2,x10
sub x2,x2,x28
add x3,x3,x11
sub x3,x3,x28
add x4,x4,x12
sub x4,x4,x28
add x5,x5,x13
sub x5,x5,x28
add x6,x6,x14
sub x6,x6,x28
add x7,x7,x15
sub x7,x7,x28
st64b x0,[x24]
add x16,sp,#384
ld64b x8,[x16]
ldp x26,x27,[x23,#32]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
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
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#384
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#320
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x26,x27,[x23,#48]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
st64b x0,[x24]
ldp x26,x27,[x23,#80]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
ld64b x0,[x24]
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
st64b x8,[x25]
add x16,sp,#192
ld64b x8,[x16]
ldp x26,x27,[x23,#64]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
add x16,sp,#256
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
add x16,sp,#192
st64b x0,[x16]
st64b x8,[x24]
add x16,sp,#384
ld64b x0,[x16]
ld64b x8,[x25]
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
add x16,sp,#320
st64b x8,[x16]
ld64b x0,[x24]
add x16,sp,#384
st64b x0,[x16]
add x16,sp,#128
ld64b x0,[x16]
add x16,sp,#768
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x20]
add x16,sp,#128
ld64b x0,[x16]
ldp x26,x27,[x23,#176]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#768
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,sp,#128
st64b x0,[x16]
add x16,sp,#192
ld64b x0,[x16]
ldp x26,x27,[x23,#192]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#192
st64b x0,[x16]
add x16,sp,#256
ld64b x0,[x16]
ldp x26,x27,[x23,#208]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#320
ld64b x0,[x16]
ldp x26,x27,[x23,#224]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#320
st64b x0,[x16]
add x16,sp,#384
ld64b x0,[x16]
ldp x26,x27,[x23,#240]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#384
st64b x0,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#384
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
add x16,sp,#192
st64b x8,[x16]
add x16,sp,#256
ld64b x0,[x16]
add x16,sp,#320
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
st64b x8,[x16]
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
sub x8,x8,x28,lsl #1
sub x9,x9,x28,lsl #1
sub x10,x10,x28,lsl #1
sub x11,x11,x28,lsl #1
sub x12,x12,x28,lsl #1
sub x13,x13,x28,lsl #1
sub x14,x14,x28,lsl #1
sub x15,x15,x28,lsl #1
add x16,sp,#384
st64b x0,[x16]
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
add x16,sp,#128
st64b x0,[x16]
st64b x0,[x24]
ldp x26,x27,[x23,#96]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
ld64b x0,[x24]
add x0,x0,x8
sub x0,x0,x28
add x1,x1,x9
sub x1,x1,x28
add x2,x2,x10
sub x2,x2,x28
add x3,x3,x11
sub x3,x3,x28
add x4,x4,x12
sub x4,x4,x28
add x5,x5,x13
sub x5,x5,x28
add x6,x6,x14
sub x6,x6,x28
add x7,x7,x15
sub x7,x7,x28
st64b x0,[x24]
add x16,sp,#384
ld64b x8,[x16]
ldp x26,x27,[x23,#112]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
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
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#384
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#320
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x26,x27,[x23,#128]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
st64b x0,[x24]
ldp x26,x27,[x23,#160]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
ld64b x0,[x24]
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
st64b x8,[x25]
add x16,sp,#192
ld64b x8,[x16]
ldp x26,x27,[x23,#144]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
add x16,sp,#256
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
add x16,sp,#192
st64b x0,[x16]
st64b x8,[x24]
add x16,sp,#384
ld64b x0,[x16]
ld64b x8,[x25]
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
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#320
st64b x8,[x16]
ld64b x0,[x24]
add x16,sp,#384
st64b x0,[x16]
add x16,sp,#512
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
st64b x0,[x24]
add x16,sp,#512
st64b x8,[x16]
add x16,sp,#576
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
add x16,sp,#640
st64b x8,[x16]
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
sub x8,x8,x28,lsl #1
sub x9,x9,x28,lsl #1
sub x10,x10,x28,lsl #1
sub x11,x11,x28,lsl #1
sub x12,x12,x28,lsl #1
sub x13,x13,x28,lsl #1
sub x14,x14,x28,lsl #1
sub x15,x15,x28,lsl #1
add x16,sp,#704
st64b x0,[x16]
add x16,sp,#448
ld64b x0,[x16]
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
add x16,sp,#448
st64b x0,[x16]
st64b x0,[x24]
ldp x26,x27,[x23,#16]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
ld64b x0,[x24]
add x0,x0,x8
sub x0,x0,x28
add x1,x1,x9
sub x1,x1,x28
add x2,x2,x10
sub x2,x2,x28
add x3,x3,x11
sub x3,x3,x28
add x4,x4,x12
sub x4,x4,x28
add x5,x5,x13
sub x5,x5,x28
add x6,x6,x14
sub x6,x6,x28
add x7,x7,x15
sub x7,x7,x28
st64b x0,[x24]
add x16,sp,#704
ld64b x8,[x16]
ldp x26,x27,[x23,#32]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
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
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#704
st64b x8,[x16]
add x16,sp,#512
ld64b x0,[x16]
add x16,sp,#640
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x26,x27,[x23,#48]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
st64b x0,[x24]
ldp x26,x27,[x23,#80]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
ld64b x0,[x24]
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
st64b x8,[x25]
add x16,sp,#512
ld64b x8,[x16]
ldp x26,x27,[x23,#64]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
add x16,sp,#576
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
add x16,sp,#512
st64b x0,[x16]
st64b x8,[x24]
add x16,sp,#704
ld64b x0,[x16]
ld64b x8,[x25]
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
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#640
st64b x8,[x16]
ld64b x0,[x24]
add x16,sp,#704
st64b x0,[x16]
add x16,sp,#448
ld64b x0,[x16]
ldp x26,x27,[x23,#256]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#448
st64b x0,[x16]
add x16,sp,#512
ld64b x0,[x16]
ldp x26,x27,[x23,#272]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#512
st64b x0,[x16]
add x16,sp,#576
ld64b x0,[x16]
ldp x26,x27,[x23,#288]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#640
ld64b x0,[x16]
ldp x26,x27,[x23,#304]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#640
st64b x0,[x16]
add x16,sp,#704
ld64b x0,[x16]
ldp x26,x27,[x23,#320]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
add x16,sp,#704
st64b x0,[x16]
add x16,sp,#512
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
st64b x0,[x24]
add x16,sp,#512
st64b x8,[x16]
add x16,sp,#576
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
add x16,sp,#640
st64b x8,[x16]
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
sub x8,x8,x28,lsl #1
sub x9,x9,x28,lsl #1
sub x10,x10,x28,lsl #1
sub x11,x11,x28,lsl #1
sub x12,x12,x28,lsl #1
sub x13,x13,x28,lsl #1
sub x14,x14,x28,lsl #1
sub x15,x15,x28,lsl #1
add x16,sp,#704
st64b x0,[x16]
add x16,sp,#448
ld64b x0,[x16]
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
add x16,sp,#448
st64b x0,[x16]
st64b x0,[x24]
ldp x26,x27,[x23,#96]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
ld64b x0,[x24]
add x0,x0,x8
sub x0,x0,x28
add x1,x1,x9
sub x1,x1,x28
add x2,x2,x10
sub x2,x2,x28
add x3,x3,x11
sub x3,x3,x28
add x4,x4,x12
sub x4,x4,x28
add x5,x5,x13
sub x5,x5,x28
add x6,x6,x14
sub x6,x6,x28
add x7,x7,x15
sub x7,x7,x28
st64b x0,[x24]
add x16,sp,#704
ld64b x8,[x16]
ldp x26,x27,[x23,#112]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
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
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#704
st64b x8,[x16]
add x16,sp,#512
ld64b x0,[x16]
add x16,sp,#640
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x26,x27,[x23,#128]
smulh x16,x0,x27
mul x17,x0,x26
msub x0,x16,x28,x17
smulh x16,x1,x27
mul x17,x1,x26
msub x1,x16,x28,x17
smulh x16,x2,x27
mul x17,x2,x26
msub x2,x16,x28,x17
smulh x16,x3,x27
mul x17,x3,x26
msub x3,x16,x28,x17
smulh x16,x4,x27
mul x17,x4,x26
msub x4,x16,x28,x17
smulh x16,x5,x27
mul x17,x5,x26
msub x5,x16,x28,x17
smulh x16,x6,x27
mul x17,x6,x26
msub x6,x16,x28,x17
smulh x16,x7,x27
mul x17,x7,x26
msub x7,x16,x28,x17
st64b x0,[x24]
ldp x26,x27,[x23,#160]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
ld64b x0,[x24]
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
st64b x8,[x25]
add x16,sp,#512
ld64b x8,[x16]
ldp x26,x27,[x23,#144]
smulh x16,x8,x27
mul x17,x8,x26
msub x8,x16,x28,x17
smulh x16,x9,x27
mul x17,x9,x26
msub x9,x16,x28,x17
smulh x16,x10,x27
mul x17,x10,x26
msub x10,x16,x28,x17
smulh x16,x11,x27
mul x17,x11,x26
msub x11,x16,x28,x17
smulh x16,x12,x27
mul x17,x12,x26
msub x12,x16,x28,x17
smulh x16,x13,x27
mul x17,x13,x26
msub x13,x16,x28,x17
smulh x16,x14,x27
mul x17,x14,x26
msub x14,x16,x28,x17
smulh x16,x15,x27
mul x17,x15,x26
msub x15,x16,x28,x17
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
add x16,sp,#576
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
add x16,sp,#512
st64b x0,[x16]
st64b x8,[x24]
add x16,sp,#704
ld64b x0,[x16]
ld64b x8,[x25]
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
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#640
st64b x8,[x16]
ld64b x0,[x24]
add x16,sp,#704
st64b x0,[x16]
add x16,sp,#128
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
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
add x16,x20,x21
st64b x0,[x16]
add x17,x21,x21,lsl #2
add x16,x20,x17,lsl #1
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#512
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
add x17,x21,x21,lsl #2
add x16,x20,x17
st64b x0,[x16]
add x17,x21,x21,lsl #1
add x16,x20,x17,lsl #1
st64b x8,[x16]
add x16,sp,#256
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
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
add x17,x21,x21,lsl #1
add x16,x20,x17
st64b x0,[x16]
add x16,x20,x21,lsl #3
st64b x8,[x16]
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
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
add x16,x20,x21,lsl #2
st64b x0,[x16]
sub x17,x21,x21,lsl #3
sub x16,x20,x17
st64b x8,[x16]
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
sub x0,x0,x28
sub x1,x1,x28
sub x2,x2,x28
sub x3,x3,x28
sub x4,x4,x28
sub x5,x5,x28
sub x6,x6,x28
sub x7,x7,x28
add x17,x21,x21,lsl #3
add x16,x20,x17
st64b x0,[x16]
add x16,x20,x21,lsl #1
st64b x8,[x16]
add x20,x20,#64
subs x22,x22,#1
b.ne L__ntt60_v57_dft11_soa8_5x_ls64_asm_lp
ldr x9,[sp,#96]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
mov sp,x9
L__ntt60_v57_dft11_soa8_5x_ls64_asm_ret:
ret
