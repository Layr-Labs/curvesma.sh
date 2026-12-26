// V78-Stacked 18x fwd12 + pw_mont_ct_untw (u1+s64, gen-stride fallback) + r8_gs_bar8 (u1) (+ls64).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm
_ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm:
cbz x1,L_d12_0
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
ldp x25,x26,[x2,#32]
add x29,sp,#128
L_d12_1:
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
b.ne L_d12_1
ldr x9,[sp,#96]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
mov sp,x9
L_d12_0:
ret
.p2align 4
.globl _ntt60_v77_18x_pw_mont_ct_untw_tr8_u1_ls64_asm
_ntt60_v77_18x_pw_mont_ct_untw_tr8_u1_ls64_asm:
cbz x3,L_d12_3
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
stp x9,x6,[sp,#160]
mov x27,x0
mov x20,x1
mov x21,x2
mov x24,x5
mov x19,x3
ldr x28,[x4,#0]
ldp x29,x30,[x4,#16]
ldp x22,x23,[x4,#32]
ldp x25,x26,[x4,#48]
cmp x6,#64
b.ne L_d12_2
cmp x19,#4
b.lt L_pwu_rem
L_pwu_u4:
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
ld64b x8,[sp]
stp x12,x4,[x27,#64]
stp x10,x2,[x27,#128]
stp x14,x6,[x27,#192]
stp x9,x1,[x27,#256]
stp x13,x5,[x27,#320]
stp x11,x3,[x27,#384]
stp x15,x7,[x27,#448]
stp x8,x0,[x27],#16
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
ld64b x8,[sp]
stp x12,x4,[x27,#64]
stp x10,x2,[x27,#128]
stp x14,x6,[x27,#192]
stp x9,x1,[x27,#256]
stp x13,x5,[x27,#320]
stp x11,x3,[x27,#384]
stp x15,x7,[x27,#448]
stp x8,x0,[x27],#16
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
ld64b x8,[sp]
stp x12,x4,[x27,#64]
stp x10,x2,[x27,#128]
stp x14,x6,[x27,#192]
stp x9,x1,[x27,#256]
stp x13,x5,[x27,#320]
stp x11,x3,[x27,#384]
stp x15,x7,[x27,#448]
stp x8,x0,[x27],#16
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
ld64b x8,[sp]
stp x12,x4,[x27,#64]
stp x10,x2,[x27,#128]
stp x14,x6,[x27,#192]
stp x9,x1,[x27,#256]
stp x13,x5,[x27,#320]
stp x11,x3,[x27,#384]
stp x15,x7,[x27,#448]
stp x8,x0,[x27],#16
sub x19,x19,#4
cmp x19,#4
b.ge L_pwu_u4
L_pwu_rem:
cbz x19,L_pwu_dn
L_pwu_s64:
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
ld64b x8,[sp]
stp x12,x4,[x27,#64]
stp x10,x2,[x27,#128]
stp x14,x6,[x27,#192]
stp x9,x1,[x27,#256]
stp x13,x5,[x27,#320]
stp x11,x3,[x27,#384]
stp x15,x7,[x27,#448]
stp x8,x0,[x27],#16
subs x19,x19,#1
b.ne L_pwu_s64
b L_pwu_dn
L_d12_2:
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x23
mul x17,x5,x22
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
ldr x17,[sp,#168]
ld64b x8,[sp]
add x16,x27,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x15,x7,[x16]
stp x8,x0,[x27],#16
subs x19,x19,#1
b.ne L_d12_2
L_pwu_dn:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L_d12_3:
ret
.p2align 4
.globl _ntt60_v82_18x_r8_gs_bar2_nb_u1_ls64_asm
_ntt60_v82_18x_r8_gs_bar2_nb_u1_ls64_asm:
cbz x1,L_gb2_4
cbz x5,L_gb2_4
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x4,[sp,#352]
stp x1,x5,[sp,#368]
mov x20,x0
mov x22,x3
lsl x16,x2,#3
stp x16,x2,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#400]
ldp x16,x17,[x4,#16]
stp x16,x17,[sp,#448]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
L_gb2_3:
str x20,[sp,#408]
ldr x16,[sp,#392]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
lsl x17,x16,#2
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
ldr x16,[sp,#368]
add x17,x20,x16,lsl #6
stp x17,x17,[sp,#464]
L_gb2_0:
ldr x16,[sp,#472]
cmp x20,x16
b.eq L_gb2_1
L_gb2_2:
ld64b x0,[x20]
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
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[x24]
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
ldp x25,x26,[sp,#448]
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
st64b x8,[x30]
ld64b x8,[x20]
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
ldr x17,[sp,#400]
smulh x16,x8,x17
msub x8,x16,x28,x8
smulh x16,x9,x17
msub x9,x16,x28,x9
smulh x16,x10,x17
msub x10,x16,x28,x10
smulh x16,x11,x17
msub x11,x16,x28,x11
smulh x16,x12,x17
msub x12,x16,x28,x12
smulh x16,x13,x17
msub x13,x16,x28,x13
smulh x16,x14,x17
msub x14,x16,x28,x14
smulh x16,x15,x17
msub x15,x16,x28,x15
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x29]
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
st64b x0,[x29]
st64b x8,[sp]
ld64b x0,[x23]
ld64b x8,[x27]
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
st64b x8,[x27]
ld64b x0,[x19]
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
st64b x8,[x21]
ld64b x8,[x23]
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
smulh x16,x8,x17
msub x8,x16,x28,x8
smulh x16,x9,x17
msub x9,x16,x28,x9
smulh x16,x10,x17
msub x10,x16,x28,x10
smulh x16,x11,x17
msub x11,x16,x28,x11
smulh x16,x12,x17
msub x12,x16,x28,x12
smulh x16,x13,x17
msub x13,x16,x28,x13
smulh x16,x14,x17
msub x14,x16,x28,x14
smulh x16,x15,x17
msub x15,x16,x28,x15
st64b x8,[x19]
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
ldp x25,x26,[x22,#16]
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
ldp x25,x26,[x22,#32]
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
st64b x8,[x24]
st64b x0,[x30]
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
ldp x25,x26,[sp,#416]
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
ldp x25,x26,[sp,#432]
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
st64b x8,[x21]
ld64b x8,[x29]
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
st64b x8,[x23]
st64b x0,[x27]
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
ldp x25,x26,[x22,#0]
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
ldr x16,[sp,#472]
cmp x20,x16
b.ne L_gb2_2
L_gb2_1:
ldr x20,[sp,#408]
ldr x16,[sp,#384]
add x20,x20,x16
add x22,x22,#128
ldr x16,[sp,#376]
subs x16,x16,#1
str x16,[sp,#376]
b.ne L_gb2_3
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L_gb2_4:
ret
.p2align 4
.globl _ntt60_v82_18x_r8_gs_bar4_u1_ls64_asm
_ntt60_v82_18x_r8_gs_bar4_u1_ls64_asm:
cbz x1,L_gb4_4
cbz x5,L_gb4_4
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x4,[sp,#352]
stp x1,x5,[sp,#368]
mov x20,x0
mov x22,x3
lsl x16,x2,#3
stp x16,x2,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#400]
ldp x16,x17,[x4,#16]
stp x16,x17,[sp,#448]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
L_gb4_3:
str x20,[sp,#408]
ldr x16,[sp,#392]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
lsl x17,x16,#2
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
ldr x16,[sp,#368]
add x17,x20,x16,lsl #6
stp x17,x17,[sp,#464]
L_gb4_0:
ldr x16,[sp,#472]
cmp x20,x16
b.eq L_gb4_1
L_gb4_2:
ld64b x0,[x20]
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
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[x24]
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
ldp x25,x26,[sp,#448]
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
st64b x8,[x30]
ld64b x8,[x20]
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
ldr x17,[sp,#400]
smulh x16,x8,x17
msub x8,x16,x28,x8
smulh x16,x9,x17
msub x9,x16,x28,x9
smulh x16,x10,x17
msub x10,x16,x28,x10
smulh x16,x11,x17
msub x11,x16,x28,x11
smulh x16,x12,x17
msub x12,x16,x28,x12
smulh x16,x13,x17
msub x13,x16,x28,x13
smulh x16,x14,x17
msub x14,x16,x28,x14
smulh x16,x15,x17
msub x15,x16,x28,x15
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
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x29]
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
st64b x0,[x29]
st64b x8,[sp]
ld64b x0,[x23]
ld64b x8,[x27]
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
st64b x8,[x27]
ld64b x0,[x19]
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
st64b x8,[x21]
ld64b x8,[x23]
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
smulh x16,x8,x17
msub x8,x16,x28,x8
smulh x16,x9,x17
msub x9,x16,x28,x9
smulh x16,x10,x17
msub x10,x16,x28,x10
smulh x16,x11,x17
msub x11,x16,x28,x11
smulh x16,x12,x17
msub x12,x16,x28,x12
smulh x16,x13,x17
msub x13,x16,x28,x13
smulh x16,x14,x17
msub x14,x16,x28,x14
smulh x16,x15,x17
msub x15,x16,x28,x15
st64b x8,[x19]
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
ldp x25,x26,[x22,#16]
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
ldp x25,x26,[x22,#32]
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
st64b x8,[x24]
st64b x0,[x30]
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
ldp x25,x26,[sp,#416]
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
ldp x25,x26,[sp,#432]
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
st64b x8,[x21]
ld64b x8,[x29]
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
st64b x8,[x23]
st64b x0,[x27]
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
ldr x25,[sp,#400]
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
ldp x25,x26,[x22,#0]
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
ldr x16,[sp,#472]
cmp x20,x16
b.ne L_gb4_2
L_gb4_1:
ldr x20,[sp,#408]
ldr x16,[sp,#384]
add x20,x20,x16
add x22,x22,#128
ldr x16,[sp,#376]
subs x16,x16,#1
str x16,[sp,#376]
b.ne L_gb4_3
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L_gb4_4:
ret
