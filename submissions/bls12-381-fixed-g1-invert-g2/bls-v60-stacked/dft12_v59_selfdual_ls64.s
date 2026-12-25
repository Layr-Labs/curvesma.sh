// Wave-7 V59 Self-Dual V+/V- FWD12_SD (+inline bar8) & Good-Thomas 3x4 INV12 (LS64 + v80).
.text
.p2align 4
.globl _ntt60_v59_fwd12_sd_soa8_ls64_asm
_ntt60_v59_fwd12_sd_soa8_ls64_asm:
cbz x1,L__ntt60_v59_fwd12_sd_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#960
and sp,x10,#-64
stp x19,x20,[sp,#320]
stp x21,x22,[sp,#336]
stp x23,x24,[sp,#352]
stp x25,x26,[sp,#368]
stp x27,x28,[sp,#384]
stp x29,x30,[sp,#400]
stp x9,x1,[sp,#416]
mov x20,x0
mov x27,x1
mov x29,x2
ldp x28,x16,[x29,#0]
str x16,[sp,#432]
add x21,sp,#64
add x22,sp,#128
add x23,sp,#192
add x24,sp,#256
add x19,sp,#448
add x30,sp,#512
L__ntt60_v59_fwd12_sd_soa8_ls64_asm_lp:
add x16,x20,#384
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
ldp x25,x26,[x29,#16]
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
add x16,x20,#640
ld64b x0,[x16]
add x16,x20,#448
ld64b x8,[x16]
ldp x25,x26,[x29,#16]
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
add x16,sp,#832
st64b x0,[x16]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#704
ld64b x8,[x16]
ldp x25,x26,[x29,#16]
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
neg x8,x8
neg x9,x9
neg x10,x10
neg x11,x11
neg x12,x12
neg x13,x13
neg x14,x14
neg x15,x15
add x16,sp,#704
st64b x8,[x16]
add x16,sp,#896
st64b x0,[x16]
mov x16,x20
ld64b x0,[x16]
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
st64b x0,[x21]
st64b x8,[x24]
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
st64b x0,[x22]
st64b x8,[x19]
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
st64b x0,[x23]
st64b x8,[x30]
ld64b x0,[x22]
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
ldp x25,x26,[x29,#48]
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
st64b x8,[sp]
ld64b x8,[x21]
ldr x25,[sp,#432]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
mov x16,x20
st64b x8,[x16]
ldp x25,x26,[x29,#32]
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
sub x0,x0,x28
add x1,x9,x1
sub x1,x1,x28
add x2,x10,x2
sub x2,x2,x28
add x3,x11,x3
sub x3,x3,x28
add x4,x12,x4
sub x4,x4,x28
add x5,x13,x5
sub x5,x5,x28
add x6,x14,x6
sub x6,x6,x28
add x7,x15,x7
sub x7,x7,x28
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
add x16,x20,#512
st64b x0,[x16]
add x16,x20,#256
st64b x8,[x16]
ld64b x0,[x19]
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
ldp x25,x26,[x29,#48]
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
st64b x8,[sp]
ld64b x8,[x24]
ldr x25,[sp,#432]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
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
ldp x25,x26,[x29,#32]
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
sub x0,x0,x28
add x1,x9,x1
sub x1,x1,x28
add x2,x10,x2
sub x2,x2,x28
add x3,x11,x3
sub x3,x3,x28
add x4,x12,x4
sub x4,x4,x28
add x5,x13,x5
sub x5,x5,x28
add x6,x14,x6
sub x6,x6,x28
add x7,x15,x7
sub x7,x7,x28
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
add x16,x20,#128
st64b x0,[x16]
add x16,x20,#640
st64b x8,[x16]
add x21,sp,#576
add x22,sp,#640
add x23,sp,#704
add x24,sp,#768
add x19,sp,#832
add x30,sp,#896
ld64b x0,[x22]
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
ldp x25,x26,[x29,#48]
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
st64b x8,[sp]
ld64b x8,[x21]
ldr x25,[sp,#432]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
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
ldp x25,x26,[x29,#32]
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
sub x0,x0,x28
add x1,x9,x1
sub x1,x1,x28
add x2,x10,x2
sub x2,x2,x28
add x3,x11,x3
sub x3,x3,x28
add x4,x12,x4
sub x4,x4,x28
add x5,x13,x5
sub x5,x5,x28
add x6,x14,x6
sub x6,x6,x28
add x7,x15,x7
sub x7,x7,x28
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
add x16,x20,#64
st64b x0,[x16]
add x16,x20,#320
st64b x8,[x16]
ld64b x0,[x19]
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
ldp x25,x26,[x29,#48]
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
st64b x8,[sp]
ld64b x8,[x24]
ldr x25,[sp,#432]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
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
ldp x25,x26,[x29,#32]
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
sub x0,x0,x28
add x1,x9,x1
sub x1,x1,x28
add x2,x10,x2
sub x2,x2,x28
add x3,x11,x3
sub x3,x3,x28
add x4,x12,x4
sub x4,x4,x28
add x5,x13,x5
sub x5,x5,x28
add x6,x14,x6
sub x6,x6,x28
add x7,x15,x7
sub x7,x7,x28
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
add x16,x20,#448
st64b x0,[x16]
add x16,x20,#704
st64b x8,[x16]
add x21,sp,#64
add x22,sp,#128
add x23,sp,#192
add x24,sp,#256
add x19,sp,#448
add x30,sp,#512
add x20,x20,#768
subs x27,x27,#1
b.ne L__ntt60_v59_fwd12_sd_soa8_ls64_asm_lp
ldr x9,[sp,#416]
ldp x19,x20,[sp,#320]
ldp x21,x22,[sp,#336]
ldp x23,x24,[sp,#352]
ldp x25,x26,[sp,#368]
ldp x27,x28,[sp,#384]
ldp x29,x30,[sp,#400]
mov sp,x9
L__ntt60_v59_fwd12_sd_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v59_fwd12_sd_bar_soa8_ls64_asm
_ntt60_v59_fwd12_sd_bar_soa8_ls64_asm:
cbz x1,L__ntt60_v59_fwd12_sd_bar_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#960
and sp,x10,#-64
stp x19,x20,[sp,#320]
stp x21,x22,[sp,#336]
stp x23,x24,[sp,#352]
stp x25,x26,[sp,#368]
stp x27,x28,[sp,#384]
stp x29,x30,[sp,#400]
stp x9,x1,[sp,#416]
mov x20,x0
mov x27,x1
mov x29,x2
ldp x28,x16,[x29,#0]
str x16,[sp,#432]
add x21,sp,#64
add x22,sp,#128
add x23,sp,#192
add x24,sp,#256
add x19,sp,#448
add x30,sp,#512
L__ntt60_v59_fwd12_sd_bar_soa8_ls64_asm_lp:
add x16,x20,#384
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
ldp x25,x26,[x29,#16]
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
add x16,x20,#640
ld64b x0,[x16]
add x16,x20,#448
ld64b x8,[x16]
ldp x25,x26,[x29,#16]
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
add x16,sp,#832
st64b x0,[x16]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#704
ld64b x8,[x16]
ldp x25,x26,[x29,#16]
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
neg x8,x8
neg x9,x9
neg x10,x10
neg x11,x11
neg x12,x12
neg x13,x13
neg x14,x14
neg x15,x15
add x16,sp,#704
st64b x8,[x16]
add x16,sp,#896
st64b x0,[x16]
mov x16,x20
ld64b x0,[x16]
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
st64b x0,[x21]
st64b x8,[x24]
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
st64b x0,[x22]
st64b x8,[x19]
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
st64b x0,[x23]
st64b x8,[x30]
ld64b x0,[x22]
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
ldp x25,x26,[x29,#48]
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
st64b x8,[sp]
ld64b x8,[x21]
ldr x25,[sp,#432]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
ldr x25,[x29,#8]
smulh x16,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x25
msub x15,x16,x28,x15
mov x16,x20
st64b x8,[x16]
ldp x25,x26,[x29,#32]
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
sub x0,x0,x28
add x1,x9,x1
sub x1,x1,x28
add x2,x10,x2
sub x2,x2,x28
add x3,x11,x3
sub x3,x3,x28
add x4,x12,x4
sub x4,x4,x28
add x5,x13,x5
sub x5,x5,x28
add x6,x14,x6
sub x6,x6,x28
add x7,x15,x7
sub x7,x7,x28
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
ldr x25,[x29,#8]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
add x16,x20,#512
st64b x0,[x16]
ldr x25,[x29,#8]
smulh x16,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x25
msub x15,x16,x28,x15
add x16,x20,#256
st64b x8,[x16]
ld64b x0,[x19]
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
ldp x25,x26,[x29,#48]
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
st64b x8,[sp]
ld64b x8,[x24]
ldr x25,[sp,#432]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
ldr x25,[x29,#8]
smulh x16,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x25
msub x15,x16,x28,x15
add x16,x20,#384
st64b x8,[x16]
ldp x25,x26,[x29,#32]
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
sub x0,x0,x28
add x1,x9,x1
sub x1,x1,x28
add x2,x10,x2
sub x2,x2,x28
add x3,x11,x3
sub x3,x3,x28
add x4,x12,x4
sub x4,x4,x28
add x5,x13,x5
sub x5,x5,x28
add x6,x14,x6
sub x6,x6,x28
add x7,x15,x7
sub x7,x7,x28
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
ldr x25,[x29,#8]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
add x16,x20,#128
st64b x0,[x16]
ldr x25,[x29,#8]
smulh x16,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x25
msub x15,x16,x28,x15
add x16,x20,#640
st64b x8,[x16]
add x21,sp,#576
add x22,sp,#640
add x23,sp,#704
add x24,sp,#768
add x19,sp,#832
add x30,sp,#896
ld64b x0,[x22]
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
ldp x25,x26,[x29,#48]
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
st64b x8,[sp]
ld64b x8,[x21]
ldr x25,[sp,#432]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
ldr x25,[x29,#8]
smulh x16,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x25
msub x15,x16,x28,x15
add x16,x20,#576
st64b x8,[x16]
ldp x25,x26,[x29,#32]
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
sub x0,x0,x28
add x1,x9,x1
sub x1,x1,x28
add x2,x10,x2
sub x2,x2,x28
add x3,x11,x3
sub x3,x3,x28
add x4,x12,x4
sub x4,x4,x28
add x5,x13,x5
sub x5,x5,x28
add x6,x14,x6
sub x6,x6,x28
add x7,x15,x7
sub x7,x7,x28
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
ldr x25,[x29,#8]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
add x16,x20,#64
st64b x0,[x16]
ldr x25,[x29,#8]
smulh x16,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x25
msub x15,x16,x28,x15
add x16,x20,#320
st64b x8,[x16]
ld64b x0,[x19]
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
ldp x25,x26,[x29,#48]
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
st64b x8,[sp]
ld64b x8,[x24]
ldr x25,[sp,#432]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
ldr x25,[x29,#8]
smulh x16,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x25
msub x15,x16,x28,x15
add x16,x20,#192
st64b x8,[x16]
ldp x25,x26,[x29,#32]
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
sub x0,x0,x28
add x1,x9,x1
sub x1,x1,x28
add x2,x10,x2
sub x2,x2,x28
add x3,x11,x3
sub x3,x3,x28
add x4,x12,x4
sub x4,x4,x28
add x5,x13,x5
sub x5,x5,x28
add x6,x14,x6
sub x6,x6,x28
add x7,x15,x7
sub x7,x7,x28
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
ldr x25,[x29,#8]
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
add x16,x20,#448
st64b x0,[x16]
ldr x25,[x29,#8]
smulh x16,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x25
msub x15,x16,x28,x15
add x16,x20,#704
st64b x8,[x16]
add x21,sp,#64
add x22,sp,#128
add x23,sp,#192
add x24,sp,#256
add x19,sp,#448
add x30,sp,#512
add x20,x20,#768
subs x27,x27,#1
b.ne L__ntt60_v59_fwd12_sd_bar_soa8_ls64_asm_lp
ldr x9,[sp,#416]
ldp x19,x20,[sp,#320]
ldp x21,x22,[sp,#336]
ldp x23,x24,[sp,#352]
ldp x25,x26,[sp,#368]
ldp x27,x28,[sp,#384]
ldp x29,x30,[sp,#400]
mov sp,x9
L__ntt60_v59_fwd12_sd_bar_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v59_inv12_gt_soa8_ls64_asm
_ntt60_v59_inv12_gt_soa8_ls64_asm:
cbz x1,L__ntt60_v59_inv12_gt_soa8_ls64_asm_ret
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
mov x29,x2
ldp x28,x19,[x29,#0]
ldp x21,x22,[x29,#16]
ldp x23,x24,[x29,#32]
ldp x25,x26,[x29,#48]
L__ntt60_v59_inv12_gt_soa8_ls64_asm_lp:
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
add x16,sp,#128
st64b x0,[x16]
add x16,sp,#320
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
add x16,sp,#704
st64b x8,[x16]
add x16,sp,#128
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
st64b x8,[x16]
add x16,sp,#512
st64b x0,[x16]
add x16,sp,#320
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
add x16,sp,#320
st64b x0,[x16]
add x16,sp,#704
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
add x16,sp,#192
st64b x0,[x16]
add x16,sp,#384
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
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#448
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
add x16,sp,#256
st64b x8,[x16]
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
add x16,x20,#256
st64b x0,[x16]
add x16,x20,#512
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
add x16,sp,#448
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
add x16,sp,#320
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
add x16,x20,#64
st64b x0,[x16]
add x16,x20,#320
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
add x16,sp,#640
st64b x8,[x16]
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
add x16,sp,#512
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
add x16,x20,#640
st64b x0,[x16]
add x16,x20,#128
st64b x8,[x16]
add x16,sp,#768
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
add x16,sp,#832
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
add x16,sp,#704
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
add x16,sp,#704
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
add x16,x20,#448
st64b x0,[x16]
add x16,x20,#704
st64b x8,[x16]
add x20,x20,#768
subs x27,x27,#1
b.ne L__ntt60_v59_inv12_gt_soa8_ls64_asm_lp
ldr x9,[sp,#96]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
mov sp,x9
L__ntt60_v59_inv12_gt_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v59_fwd12_sd_v80_asm
_ntt60_v59_fwd12_sd_v80_asm:
cbz x1,L__ntt60_v59_fwd12_sd_v80_asm_ret
sub sp,sp,#160
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x27,x1
mov x29,x2
ldp x28,x23,[x29,#0]
L__ntt60_v59_fwd12_sd_v80_asm_lp:
ldp x0,x1,[x20,#48]
stp x0,x1,[sp,#96]
ldp x0,x1,[x20,#64]
stp x0,x1,[sp,#112]
ldp x0,x1,[x20,#80]
stp x0,x1,[sp,#128]
ldp x0,x1,[x20,#0]
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
add x0,x0,x3
sub x3,x0,x3,lsl #1
add x2,x2,x5
sub x5,x2,x5,lsl #1
add x4,x4,x1
sub x1,x4,x1,lsl #1
add x2,x2,x4
sub x4,x2,x4,lsl #1
smulh x16,x2,x23
msub x2,x16,x28,x2
add x0,x0,x2
str x0,[x20,#0]
ldp x19,x24,[x29,#32]
smulh x16,x2,x24
mul x17,x2,x19
msub x2,x16,x28,x17
add x2,x0,x2
sub x2,x2,x28
ldp x19,x24,[x29,#48]
smulh x16,x4,x24
mul x17,x4,x19
msub x4,x16,x28,x17
add x2,x2,x4
sub x4,x2,x4,lsl #1
str x2,[x20,#64]
str x4,[x20,#32]
add x5,x5,x1
sub x1,x5,x1,lsl #1
smulh x16,x5,x23
msub x5,x16,x28,x5
add x3,x3,x5
str x3,[x20,#48]
ldp x19,x24,[x29,#32]
smulh x16,x5,x24
mul x17,x5,x19
msub x5,x16,x28,x17
add x5,x3,x5
sub x5,x5,x28
ldp x19,x24,[x29,#48]
smulh x16,x1,x24
mul x17,x1,x19
msub x1,x16,x28,x17
add x5,x5,x1
sub x1,x5,x1,lsl #1
str x5,[x20,#16]
str x1,[x20,#80]
ldp x0,x1,[sp,#96]
ldp x2,x3,[sp,#112]
ldp x4,x5,[sp,#128]
ldp x19,x24,[x29,#16]
smulh x16,x3,x24
mul x17,x3,x19
msub x3,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x19
msub x5,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x19
msub x1,x16,x28,x17
add x0,x0,x3
sub x3,x0,x3,lsl #1
add x4,x4,x1
sub x1,x4,x1,lsl #1
add x5,x5,x2
sub x2,x5,x2,lsl #1
neg x5,x5
add x1,x1,x5
sub x5,x1,x5,lsl #1
smulh x16,x1,x23
msub x1,x16,x28,x1
add x0,x0,x1
str x0,[x20,#72]
ldp x19,x24,[x29,#32]
smulh x16,x1,x24
mul x17,x1,x19
msub x1,x16,x28,x17
add x1,x0,x1
sub x1,x1,x28
ldp x19,x24,[x29,#48]
smulh x16,x5,x24
mul x17,x5,x19
msub x5,x16,x28,x17
add x1,x1,x5
sub x5,x1,x5,lsl #1
str x1,[x20,#8]
str x5,[x20,#40]
add x4,x4,x2
sub x2,x4,x2,lsl #1
smulh x16,x4,x23
msub x4,x16,x28,x4
add x3,x3,x4
str x3,[x20,#24]
ldp x19,x24,[x29,#32]
smulh x16,x4,x24
mul x17,x4,x19
msub x4,x16,x28,x17
add x4,x3,x4
sub x4,x4,x28
ldp x19,x24,[x29,#48]
smulh x16,x2,x24
mul x17,x2,x19
msub x2,x16,x28,x17
add x4,x4,x2
sub x2,x4,x2,lsl #1
str x4,[x20,#56]
str x2,[x20,#88]
add x20,x20,#96
subs x27,x27,#1
b.ne L__ntt60_v59_fwd12_sd_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#160
L__ntt60_v59_fwd12_sd_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_v59_inv12_gt_v80_asm
_ntt60_v59_inv12_gt_v80_asm:
cbz x1,L__ntt60_v59_inv12_gt_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x27,x1
ldp x28,x19,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_v59_inv12_gt_v80_asm_lp:
ldp x0,x1,[x20,#0]
ldp x2,x3,[x20,#16]
ldp x4,x5,[x20,#32]
ldp x6,x7,[x20,#48]
ldp x8,x9,[x20,#64]
ldp x10,x11,[x20,#80]
add x0,x0,x6
sub x6,x0,x6,lsl #1
add x3,x3,x9
sub x9,x3,x9,lsl #1
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
add x0,x0,x3
sub x3,x0,x3,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x3,x19
msub x3,x16,x28,x3
add x6,x6,x9
sub x9,x6,x9,lsl #1
smulh x16,x6,x19
msub x6,x16,x28,x6
smulh x16,x9,x19
msub x9,x16,x28,x9
add x4,x4,x10
sub x10,x4,x10,lsl #1
add x7,x7,x1
sub x1,x7,x1,lsl #1
smulh x16,x1,x22
mul x17,x1,x21
msub x1,x16,x28,x17
add x4,x4,x7
sub x7,x4,x7,lsl #1
smulh x16,x4,x19
msub x4,x16,x28,x4
smulh x16,x7,x19
msub x7,x16,x28,x7
add x10,x10,x1
sub x1,x10,x1,lsl #1
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x1,x19
msub x1,x16,x28,x1
add x8,x8,x2
sub x2,x8,x2,lsl #1
add x11,x11,x5
sub x5,x11,x5,lsl #1
smulh x16,x5,x22
mul x17,x5,x21
msub x5,x16,x28,x17
add x8,x8,x11
sub x11,x8,x11,lsl #1
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x11,x19
msub x11,x16,x28,x11
add x2,x2,x5
sub x5,x2,x5,lsl #1
smulh x16,x2,x19
msub x2,x16,x28,x2
smulh x16,x5,x19
msub x5,x16,x28,x5
add x4,x4,x8
sub x8,x4,x8,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
add x12,x0,x4
smulh x16,x12,x19
msub x12,x16,x28,x12
str x12,[x20,#0]
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
add x0,x0,x4
sub x0,x0,x28
add x0,x0,x8
sub x8,x0,x8,lsl #1
str x0,[x20,#32]
str x8,[x20,#64]
add x10,x10,x2
sub x2,x10,x2,lsl #1
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
add x12,x6,x10
smulh x16,x12,x19
msub x12,x16,x28,x12
str x12,[x20,#72]
smulh x16,x10,x24
mul x17,x10,x23
msub x10,x16,x28,x17
add x6,x6,x10
sub x6,x6,x28
add x6,x6,x2
sub x2,x6,x2,lsl #1
str x6,[x20,#8]
str x2,[x20,#40]
add x7,x7,x11
sub x11,x7,x11,lsl #1
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
add x12,x3,x7
smulh x16,x12,x19
msub x12,x16,x28,x12
str x12,[x20,#48]
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x3,x3,x7
sub x3,x3,x28
add x3,x3,x11
sub x11,x3,x11,lsl #1
str x3,[x20,#80]
str x11,[x20,#16]
add x1,x1,x5
sub x5,x1,x5,lsl #1
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
add x12,x9,x1
smulh x16,x12,x19
msub x12,x16,x28,x12
str x12,[x20,#24]
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
add x9,x9,x1
sub x9,x9,x28
add x9,x9,x5
sub x5,x9,x5,lsl #1
str x9,[x20,#56]
str x5,[x20,#88]
add x20,x20,#96
subs x27,x27,#1
b.ne L__ntt60_v59_inv12_gt_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_v59_inv12_gt_v80_asm_ret:
ret
