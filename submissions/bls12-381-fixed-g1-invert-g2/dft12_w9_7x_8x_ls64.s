// Wave 9 Task 9A: Optimized DFT_12 / INV12_GT Kernels (ALL 17/17 fwd12_out0bar, c<=805 1-bar8 fwd12,
// and 6x/7x/8x ONLY c<=885 inv12_gt_6x AoSoA8/SoA8; 5x c in {1010,997,961} retain V59 inv12_gt).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_w9_fwd12_sd_out0bar_soa8_ls64_asm
_ntt60_w9_fwd12_sd_out0bar_soa8_ls64_asm:
cbz x1,L__ntt60_w9_fwd12_sd_out0bar_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#960
and sp,x10,#-64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
str x9,[sp,#96]
mov x20,x0
mov x27,x1
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
add x29,sp,#128
L__ntt60_w9_fwd12_sd_out0bar_soa8_ls64_asm_lp:
add x16,x20,#384
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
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
add x16,sp,#384
st64b x8,[x16]
add x16,x20,#640
ld64b x0,[x16]
add x16,x20,#448
ld64b x8,[x16]
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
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
st64b x8,[x16]
add x16,sp,#448
st64b x0,[x16]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#704
ld64b x8,[x16]
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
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
add x16,sp,#512
st64b x0,[x16]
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
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#768
st64b x8,[x16]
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
add x16,sp,#640
st64b x0,[x16]
add x16,sp,#832
st64b x8,[x16]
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
add x16,sp,#896
st64b x8,[x16]
add x16,sp,#640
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
st64b x0,[x29]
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
st64b x0,[x20]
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
add x16,sp,#576
ld64b x0,[x16]
add x8,x8,x0
sub x8,x8,x28
add x9,x9,x1
sub x9,x9,x28
add x10,x10,x2
sub x10,x10,x28
add x11,x11,x3
sub x11,x11,x28
add x12,x12,x4
sub x12,x12,x28
add x13,x13,x5
sub x13,x13,x28
add x14,x14,x6
sub x14,x14,x28
add x15,x15,x7
sub x15,x15,x28
ld64b x0,[x29]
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
add x16,x20,#512
st64b x8,[x16]
add x16,x20,#256
st64b x0,[x16]
add x16,sp,#832
ld64b x0,[x16]
add x16,sp,#896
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
st64b x8,[x29]
add x16,sp,#768
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x20,#384
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#768
ld64b x8,[x16]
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
ld64b x8,[x29]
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
st64b x0,[x29]
add x16,sp,#192
ld64b x0,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x20,#576
st64b x0,[x16]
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
add x16,sp,#192
ld64b x0,[x16]
add x8,x8,x0
sub x8,x8,x28
add x9,x9,x1
sub x9,x9,x28
add x10,x10,x2
sub x10,x10,x28
add x11,x11,x3
sub x11,x11,x28
add x12,x12,x4
sub x12,x12,x28
add x13,x13,x5
sub x13,x13,x28
add x14,x14,x6
sub x14,x14,x28
add x15,x15,x7
sub x15,x15,x28
ld64b x0,[x29]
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
add x16,sp,#448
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
st64b x8,[x29]
add x16,sp,#384
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x20,#192
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#384
ld64b x8,[x16]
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
ld64b x8,[x29]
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
add x20,x20,#768
subs x27,x27,#1
b.ne L__ntt60_w9_fwd12_sd_out0bar_soa8_ls64_asm_lp
ldr x9,[sp,#96]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
mov sp,x9
L__ntt60_w9_fwd12_sd_out0bar_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w9_fwd12_sd_out0bar_7x_soa8_ls64_asm
_ntt60_w9_fwd12_sd_out0bar_7x_soa8_ls64_asm:
cbz x1,L__ntt60_w9_fwd12_sd_out0bar_7x_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#960
and sp,x10,#-64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
str x9,[sp,#96]
mov x20,x0
mov x27,x1
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
add x29,sp,#128
L__ntt60_w9_fwd12_sd_out0bar_7x_soa8_ls64_asm_lp:
add x16,x20,#384
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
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
add x16,sp,#384
st64b x8,[x16]
add x16,x20,#640
ld64b x0,[x16]
add x16,x20,#448
ld64b x8,[x16]
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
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
st64b x8,[x16]
add x16,sp,#448
st64b x0,[x16]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#704
ld64b x8,[x16]
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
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
add x16,sp,#512
st64b x0,[x16]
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
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#768
st64b x8,[x16]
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
add x16,sp,#640
st64b x0,[x16]
add x16,sp,#832
st64b x8,[x16]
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
add x16,sp,#896
st64b x8,[x16]
add x16,sp,#640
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
st64b x0,[x29]
add x16,sp,#576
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
st64b x0,[x20]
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
add x16,sp,#576
ld64b x0,[x16]
add x8,x8,x0
sub x8,x8,x28
add x9,x9,x1
sub x9,x9,x28
add x10,x10,x2
sub x10,x10,x28
add x11,x11,x3
sub x11,x11,x28
add x12,x12,x4
sub x12,x12,x28
add x13,x13,x5
sub x13,x13,x28
add x14,x14,x6
sub x14,x14,x28
add x15,x15,x7
sub x15,x15,x28
ld64b x0,[x29]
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
add x16,x20,#512
st64b x8,[x16]
add x16,x20,#256
st64b x0,[x16]
add x16,sp,#832
ld64b x0,[x16]
add x16,sp,#896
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
st64b x8,[x29]
add x16,sp,#768
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x20,#384
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#768
ld64b x8,[x16]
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
ld64b x8,[x29]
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
st64b x0,[x29]
add x16,sp,#192
ld64b x0,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x20,#576
st64b x0,[x16]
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
add x16,sp,#192
ld64b x0,[x16]
add x8,x8,x0
sub x8,x8,x28
add x9,x9,x1
sub x9,x9,x28
add x10,x10,x2
sub x10,x10,x28
add x11,x11,x3
sub x11,x11,x28
add x12,x12,x4
sub x12,x12,x28
add x13,x13,x5
sub x13,x13,x28
add x14,x14,x6
sub x14,x14,x28
add x15,x15,x7
sub x15,x15,x28
ld64b x0,[x29]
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
add x16,sp,#448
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
st64b x8,[x29]
add x16,sp,#384
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x20,#192
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#384
ld64b x8,[x16]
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
ld64b x8,[x29]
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
add x20,x20,#768
subs x27,x27,#1
b.ne L__ntt60_w9_fwd12_sd_out0bar_7x_soa8_ls64_asm_lp
ldr x9,[sp,#96]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
mov sp,x9
L__ntt60_w9_fwd12_sd_out0bar_7x_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w9_inv12_gt_6x_aosoa8_ls64_asm
_ntt60_w9_inv12_gt_6x_aosoa8_ls64_asm:
cbz x1,L__ntt60_w9_inv12_gt_6x_aosoa8_ls64_asm_ret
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
mov x27,x1
mov x30,x3
add x29,x30,#1,lsl #12
add x29,x29,#384
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_w9_inv12_gt_6x_aosoa8_ls64_asm_lp:
ld64b x0,[x20]
add x16,x20,#384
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
add x16,sp,#192
st64b x0,[x16]
add x16,sp,#384
st64b x8,[x16]
add x16,x20,#192
ld64b x0,[x16]
add x16,x20,#576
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
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
add x16,sp,#768
st64b x8,[x16]
add x16,sp,#192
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
st64b x8,[x16]
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#384
ld64b x0,[x16]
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
add x16,sp,#384
st64b x0,[x16]
add x16,sp,#768
st64b x8,[x16]
add x16,x20,#256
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
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#448
st64b x8,[x16]
add x16,x20,#448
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
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
add x16,sp,#832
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
st64b x8,[x16]
add x16,sp,#640
st64b x0,[x16]
add x16,sp,#448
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
add x16,sp,#448
st64b x0,[x16]
add x16,sp,#832
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#128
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
add x16,sp,#512
st64b x8,[x16]
add x16,x20,#704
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
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
add x16,sp,#896
st64b x8,[x16]
add x16,sp,#320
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
st64b x8,[x16]
add x16,sp,#704
st64b x0,[x16]
add x16,sp,#512
ld64b x0,[x16]
add x16,sp,#896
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
add x16,sp,#512
st64b x0,[x16]
add x16,sp,#832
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
add x16,sp,#896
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
add x16,sp,#768
ld64b x8,[x16]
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
st64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x30,#2688
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#128
ld64b x8,[x16]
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
add x16,sp,#896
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
add x16,x29,#1792
st64b x0,[x16]
add x16,x29,#1,lsl #12
add x16,x16,#1280
st64b x8,[x16]
add x16,sp,#448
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
add x16,sp,#512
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
add x16,sp,#384
ld64b x8,[x16]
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
st64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x29,#3584
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#128
ld64b x8,[x16]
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
add x16,x30,#896
st64b x0,[x16]
st64b x8,[x29]
add x16,sp,#640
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
add x16,sp,#704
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
add x16,sp,#576
ld64b x8,[x16]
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
st64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x29,#896
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#128
ld64b x8,[x16]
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
add x16,x29,#1,lsl #12
add x16,x16,#384
st64b x0,[x16]
add x16,x30,#1792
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
add x16,sp,#320
st64b x8,[x16]
add x16,sp,#192
ld64b x8,[x16]
add x8,x8,x0
sub x8,x8,x28
add x9,x9,x1
sub x9,x9,x28
add x10,x10,x2
sub x10,x10,x28
add x11,x11,x3
sub x11,x11,x28
add x12,x12,x4
sub x12,x12,x28
add x13,x13,x5
sub x13,x13,x28
add x14,x14,x6
sub x14,x14,x28
add x15,x15,x7
sub x15,x15,x28
st64b x8,[x30]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#192
ld64b x8,[x16]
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
add x16,x30,#3584
st64b x0,[x16]
add x16,x29,#2688
st64b x8,[x16]
add x20,x20,#768
add x30,x30,#2,lsl #12
add x30,x30,#2560
add x29,x29,#2,lsl #12
add x29,x29,#2560
subs x27,x27,#1
b.ne L__ntt60_w9_inv12_gt_6x_aosoa8_ls64_asm_lp
ldr x9,[sp,#96]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
mov sp,x9
L__ntt60_w9_inv12_gt_6x_aosoa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w9_inv12_gt_6x_soa8_ls64_asm
_ntt60_w9_inv12_gt_6x_soa8_ls64_asm:
cbz x1,L__ntt60_w9_inv12_gt_6x_soa8_ls64_asm_ret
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
mov x27,x1
add x29,sp,#128
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_w9_inv12_gt_6x_soa8_ls64_asm_lp:
ld64b x0,[x20]
add x16,x20,#384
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
add x16,sp,#192
st64b x0,[x16]
add x16,sp,#384
st64b x8,[x16]
add x16,x20,#192
ld64b x0,[x16]
add x16,x20,#576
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
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
add x16,sp,#768
st64b x8,[x16]
add x16,sp,#192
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
st64b x8,[x16]
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#384
ld64b x0,[x16]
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
add x16,sp,#384
st64b x0,[x16]
add x16,sp,#768
st64b x8,[x16]
add x16,x20,#256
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
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#448
st64b x8,[x16]
add x16,x20,#448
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
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
add x16,sp,#832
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
st64b x8,[x16]
add x16,sp,#640
st64b x0,[x16]
add x16,sp,#448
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
add x16,sp,#448
st64b x0,[x16]
add x16,sp,#832
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#128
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
add x16,sp,#512
st64b x8,[x16]
add x16,x20,#704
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
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
add x16,sp,#896
st64b x8,[x16]
add x16,sp,#320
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
st64b x8,[x16]
add x16,sp,#704
st64b x0,[x16]
add x16,sp,#512
ld64b x0,[x16]
add x16,sp,#896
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
add x16,sp,#512
st64b x0,[x16]
add x16,sp,#832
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
add x16,sp,#896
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
add x16,sp,#768
ld64b x8,[x16]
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
st64b x8,[x29]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x20,#192
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
ld64b x8,[x29]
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
add x16,sp,#896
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
add x16,x20,#704
st64b x8,[x16]
add x16,sp,#448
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
add x16,sp,#512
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
add x16,sp,#384
ld64b x8,[x16]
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
st64b x8,[x29]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x20,#576
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
ld64b x8,[x29]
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
add x16,x20,#64
st64b x0,[x16]
add x16,x20,#320
st64b x8,[x16]
add x16,sp,#640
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
add x16,sp,#704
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
add x16,sp,#576
ld64b x8,[x16]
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
st64b x8,[x29]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x20,#384
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
ld64b x8,[x29]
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
add x16,x20,#640
st64b x0,[x16]
add x16,x20,#128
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
add x16,sp,#320
st64b x8,[x16]
add x16,sp,#192
ld64b x8,[x16]
add x8,x8,x0
sub x8,x8,x28
add x9,x9,x1
sub x9,x9,x28
add x10,x10,x2
sub x10,x10,x28
add x11,x11,x3
sub x11,x11,x28
add x12,x12,x4
sub x12,x12,x28
add x13,x13,x5
sub x13,x13,x28
add x14,x14,x6
sub x14,x14,x28
add x15,x15,x7
sub x15,x15,x28
st64b x8,[x20]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#192
ld64b x8,[x16]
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
add x16,x20,#256
st64b x0,[x16]
add x16,x20,#512
st64b x8,[x16]
add x20,x20,#768
subs x27,x27,#1
b.ne L__ntt60_w9_inv12_gt_6x_soa8_ls64_asm_lp
ldr x9,[sp,#96]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
mov sp,x9
L__ntt60_w9_inv12_gt_6x_soa8_ls64_asm_ret:
ret
