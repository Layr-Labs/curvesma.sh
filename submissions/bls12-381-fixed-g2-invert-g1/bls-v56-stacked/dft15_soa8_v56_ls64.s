// bls-v56-stacked: 8-lane SoA8 Good-Thomas 3x5 Size-15 DFT/IDFT (5x/8x centered & 20x m0-Barretted, 120 elems/blk).
.text
.p2align 4
.globl _ntt60_v56_dft15_soa8_5x_ls64_asm
_ntt60_v56_dft15_soa8_5x_ls64_asm:
cbz x1,L_d15s5_ret
mov x9,sp
sub x10,x9,#1472
and sp,x10,#-64
stp x19,x20,[sp,#320]
stp x21,x22,[sp,#336]
stp x23,x24,[sp,#352]
stp x25,x26,[sp,#368]
stp x27,x28,[sp,#384]
stp x29,x30,[sp,#400]
str x9,[sp,#416]
mov x20,x0
mov x27,x1
mov x22,x2
ldp x28,x19,[x22,#0]
add x24,sp,#64
add x23,sp,#128
add x21,sp,#448
L_d15s5_lp:
ldp x25,x26,[x22,#16]
ldp x29,x30,[x22,#32]
add x16,x20,#320
ld64b x0,[x16]
add x16,x20,#640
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
st64b x8,[x24]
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
st64b x8,[x21]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#320
st64b x0,[x16]
add x16,x21,#640
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#832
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
st64b x8,[x24]
add x16,x20,#192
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
add x16,x21,#192
st64b x8,[x16]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#512
st64b x0,[x16]
add x16,x21,#832
st64b x8,[x16]
add x16,x20,#704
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
st64b x8,[x24]
add x16,x20,#384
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
add x16,x21,#384
st64b x8,[x16]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#704
st64b x0,[x16]
add x16,x21,#64
st64b x8,[x16]
add x16,x20,#896
ld64b x0,[x16]
add x16,x20,#256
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
st64b x8,[x24]
add x16,x20,#576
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
add x16,x21,#576
st64b x8,[x16]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#896
st64b x0,[x16]
add x16,x21,#256
st64b x8,[x16]
add x16,x20,#128
ld64b x0,[x16]
add x16,x20,#448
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
st64b x8,[x24]
add x16,x20,#768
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
add x16,x21,#768
st64b x8,[x16]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#128
st64b x0,[x16]
add x16,x21,#448
st64b x8,[x16]
add x16,x21,#192
ld64b x0,[x16]
add x16,x21,#768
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
st64b x8,[x24]
add x16,x21,#384
ld64b x0,[x16]
add x16,x21,#576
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
st64b x8,[x23]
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
ldp x25,x26,[x22,#64]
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
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x21]
sub x8,x8,x28,lsl #1
sub x9,x9,x28,lsl #1
sub x10,x10,x28,lsl #1
sub x11,x11,x28,lsl #1
sub x12,x12,x28,lsl #1
sub x13,x13,x28,lsl #1
sub x14,x14,x28,lsl #1
sub x15,x15,x28,lsl #1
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
st64b x0,[x20]
sub x0,x0,x28,lsl #1
sub x1,x1,x28,lsl #1
sub x2,x2,x28,lsl #1
sub x3,x3,x28,lsl #1
sub x4,x4,x28,lsl #1
sub x5,x5,x28,lsl #1
sub x6,x6,x28,lsl #1
sub x7,x7,x28,lsl #1
ldp x25,x26,[x22,#48]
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
st64b x0,[sp]
add x16,sp,#192
st64b x8,[x16]
ld64b x0,[x24]
ld64b x8,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x25,x26,[x22,#80]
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
ldp x25,x26,[x22,#112]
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
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
add x16,sp,#256
st64b x8,[x16]
ld64b x8,[x24]
ldp x25,x26,[x22,#96]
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
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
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
add x16,x20,#384
st64b x0,[x16]
add x16,x20,#576
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#256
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
add x16,x20,#768
st64b x0,[x16]
add x16,x20,#192
st64b x8,[x16]
add x16,x21,#512
ld64b x0,[x16]
add x16,x21,#128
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
st64b x8,[x24]
add x16,x21,#704
ld64b x0,[x16]
add x16,x21,#896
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
st64b x8,[x23]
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
ldp x25,x26,[x22,#64]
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
add x16,sp,#192
st64b x0,[x16]
add x16,x21,#320
ld64b x0,[x16]
sub x8,x8,x28,lsl #1
sub x9,x9,x28,lsl #1
sub x10,x10,x28,lsl #1
sub x11,x11,x28,lsl #1
sub x12,x12,x28,lsl #1
sub x13,x13,x28,lsl #1
sub x14,x14,x28,lsl #1
sub x15,x15,x28,lsl #1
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
add x16,x20,#640
st64b x0,[x16]
sub x0,x0,x28,lsl #1
sub x1,x1,x28,lsl #1
sub x2,x2,x28,lsl #1
sub x3,x3,x28,lsl #1
sub x4,x4,x28,lsl #1
sub x5,x5,x28,lsl #1
sub x6,x6,x28,lsl #1
sub x7,x7,x28,lsl #1
ldp x25,x26,[x22,#48]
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
st64b x0,[sp]
add x16,sp,#192
st64b x8,[x16]
ld64b x0,[x24]
ld64b x8,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x25,x26,[x22,#80]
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
ldp x25,x26,[x22,#112]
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
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
add x16,sp,#256
st64b x8,[x16]
ld64b x8,[x24]
ldp x25,x26,[x22,#96]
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
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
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
add x16,x20,#64
st64b x0,[x16]
add x16,x20,#256
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#256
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
add x16,x20,#448
st64b x0,[x16]
add x16,x20,#832
st64b x8,[x16]
add x16,x21,#832
ld64b x0,[x16]
add x16,x21,#448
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
st64b x8,[x24]
add x16,x21,#64
ld64b x0,[x16]
add x16,x21,#256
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
st64b x8,[x23]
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
ldp x25,x26,[x22,#64]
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
add x16,sp,#192
st64b x0,[x16]
add x16,x21,#640
ld64b x0,[x16]
sub x8,x8,x28,lsl #1
sub x9,x9,x28,lsl #1
sub x10,x10,x28,lsl #1
sub x11,x11,x28,lsl #1
sub x12,x12,x28,lsl #1
sub x13,x13,x28,lsl #1
sub x14,x14,x28,lsl #1
sub x15,x15,x28,lsl #1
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
add x16,x20,#320
st64b x0,[x16]
sub x0,x0,x28,lsl #1
sub x1,x1,x28,lsl #1
sub x2,x2,x28,lsl #1
sub x3,x3,x28,lsl #1
sub x4,x4,x28,lsl #1
sub x5,x5,x28,lsl #1
sub x6,x6,x28,lsl #1
sub x7,x7,x28,lsl #1
ldp x25,x26,[x22,#48]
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
st64b x0,[sp]
add x16,sp,#192
st64b x8,[x16]
ld64b x0,[x24]
ld64b x8,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x25,x26,[x22,#80]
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
ldp x25,x26,[x22,#112]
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
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
add x16,sp,#256
st64b x8,[x16]
ld64b x8,[x24]
ldp x25,x26,[x22,#96]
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
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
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
add x16,x20,#704
st64b x0,[x16]
add x16,x20,#896
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#256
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
add x16,x20,#128
st64b x0,[x16]
add x16,x20,#512
st64b x8,[x16]
add x20,x20,#960
subs x27,x27,#1
b.ne L_d15s5_lp
ldr x9,[sp,#416]
ldp x19,x20,[sp,#320]
ldp x21,x22,[sp,#336]
ldp x23,x24,[sp,#352]
ldp x25,x26,[sp,#368]
ldp x27,x28,[sp,#384]
ldp x29,x30,[sp,#400]
mov sp,x9
L_d15s5_ret:
ret
.p2align 4
.globl _ntt60_v56_dft15_soa8_20x_ls64_asm
_ntt60_v56_dft15_soa8_20x_ls64_asm:
cbz x1,L_d15s20_ret
mov x9,sp
sub x10,x9,#1472
and sp,x10,#-64
stp x19,x20,[sp,#320]
stp x21,x22,[sp,#336]
stp x23,x24,[sp,#352]
stp x25,x26,[sp,#368]
stp x27,x28,[sp,#384]
stp x29,x30,[sp,#400]
str x9,[sp,#416]
mov x20,x0
mov x27,x1
mov x22,x2
ldp x28,x19,[x22,#0]
add x24,sp,#64
add x23,sp,#128
add x21,sp,#448
L_d15s20_lp:
ldp x25,x26,[x22,#16]
ldp x29,x30,[x22,#32]
add x16,x20,#320
ld64b x0,[x16]
add x16,x20,#640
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
st64b x8,[x24]
ld64b x8,[x20]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
st64b x8,[x21]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#320
st64b x0,[x16]
add x16,x21,#640
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#832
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
st64b x8,[x24]
add x16,x20,#192
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x21,#192
st64b x8,[x16]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#512
st64b x0,[x16]
add x16,x21,#832
st64b x8,[x16]
add x16,x20,#704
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
st64b x8,[x24]
add x16,x20,#384
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x21,#384
st64b x8,[x16]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#704
st64b x0,[x16]
add x16,x21,#64
st64b x8,[x16]
add x16,x20,#896
ld64b x0,[x16]
add x16,x20,#256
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
st64b x8,[x24]
add x16,x20,#576
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x21,#576
st64b x8,[x16]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#896
st64b x0,[x16]
add x16,x21,#256
st64b x8,[x16]
add x16,x20,#128
ld64b x0,[x16]
add x16,x20,#448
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
st64b x8,[x24]
add x16,x20,#768
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x21,#768
st64b x8,[x16]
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
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
add x16,x21,#128
st64b x0,[x16]
add x16,x21,#448
st64b x8,[x16]
add x16,x21,#192
ld64b x0,[x16]
add x16,x21,#768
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
st64b x8,[x24]
add x16,x21,#384
ld64b x0,[x16]
add x16,x21,#576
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
st64b x8,[x23]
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
ldp x25,x26,[x22,#64]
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
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x21]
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
st64b x0,[x20]
ldp x25,x26,[x22,#48]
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
st64b x0,[sp]
add x16,sp,#192
st64b x8,[x16]
ld64b x0,[x24]
ld64b x8,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x25,x26,[x22,#80]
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
ldp x25,x26,[x22,#112]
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
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
add x16,sp,#256
st64b x8,[x16]
ld64b x8,[x24]
ldp x25,x26,[x22,#96]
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
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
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
add x16,x20,#384
st64b x0,[x16]
add x16,x20,#576
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#256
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
add x16,x20,#768
st64b x0,[x16]
add x16,x20,#192
st64b x8,[x16]
add x16,x21,#512
ld64b x0,[x16]
add x16,x21,#128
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
st64b x8,[x24]
add x16,x21,#704
ld64b x0,[x16]
add x16,x21,#896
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
st64b x8,[x23]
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
ldp x25,x26,[x22,#64]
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
add x16,sp,#192
st64b x0,[x16]
add x16,x21,#320
ld64b x0,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x20,#640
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
add x16,x20,#640
st64b x0,[x16]
ldp x25,x26,[x22,#48]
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
st64b x0,[sp]
add x16,sp,#192
st64b x8,[x16]
ld64b x0,[x24]
ld64b x8,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x25,x26,[x22,#80]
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
ldp x25,x26,[x22,#112]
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
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
add x16,sp,#256
st64b x8,[x16]
ld64b x8,[x24]
ldp x25,x26,[x22,#96]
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
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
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
add x16,x20,#64
st64b x0,[x16]
add x16,x20,#256
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#256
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
add x16,x20,#448
st64b x0,[x16]
add x16,x20,#832
st64b x8,[x16]
add x16,x21,#832
ld64b x0,[x16]
add x16,x21,#448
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
st64b x8,[x24]
add x16,x21,#64
ld64b x0,[x16]
add x16,x21,#256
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
st64b x8,[x23]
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
ldp x25,x26,[x22,#64]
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
add x16,sp,#192
st64b x0,[x16]
add x16,x21,#640
ld64b x0,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x20,#320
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
add x16,x20,#320
st64b x0,[x16]
ldp x25,x26,[x22,#48]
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
st64b x0,[sp]
add x16,sp,#192
st64b x8,[x16]
ld64b x0,[x24]
ld64b x8,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x25,x26,[x22,#80]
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
ldp x25,x26,[x22,#112]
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
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
add x16,sp,#256
st64b x8,[x16]
ld64b x8,[x24]
ldp x25,x26,[x22,#96]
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
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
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
add x16,x20,#704
st64b x0,[x16]
add x16,x20,#896
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#256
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
add x16,x20,#128
st64b x0,[x16]
add x16,x20,#512
st64b x8,[x16]
add x20,x20,#960
subs x27,x27,#1
b.ne L_d15s20_lp
ldr x9,[sp,#416]
ldp x19,x20,[sp,#320]
ldp x21,x22,[sp,#336]
ldp x23,x24,[sp,#352]
ldp x25,x26,[sp,#368]
ldp x27,x28,[sp,#384]
ldp x29,x30,[sp,#400]
mov sp,x9
L_d15s20_ret:
ret
