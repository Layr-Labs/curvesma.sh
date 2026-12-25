// Wave-6 V58-DFT19: Barrett-Trimmed Rader 2x9 DFT_19 (LS64 SoA8 + 0-ls64 v8.0-A).
.text
.p2align 4
.globl _ntt60_v58_dft19_soa8_ls64_asm
_ntt60_v58_dft19_soa8_ls64_asm:
cbz x1,L__ntt60_v58_dft19_soa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#1600
and sp,x10,#-64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x9,x2,[sp,#96]
ldp x28,x16,[x2,#0]
str x16,[sp,#112]
mov x20,x0
mov x27,x1
add x23,sp,#128
add x24,sp,#192
add x19,sp,#256
add x21,sp,#320
add x22,sp,#896
L__ntt60_v58_dft19_soa8_ls64_asm_lp:
ld64b x0,[x20]
add x16,sp,#1472
st64b x0,[x16]
add x16,x20,#64
ld64b x0,[x16]
add x16,x20,#1152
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
mov x16,x21
st64b x0,[x16]
mov x16,x22
st64b x8,[x16]
add x16,x20,#576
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
add x16,x21,#64
st64b x0,[x16]
add x16,x22,#64
st64b x8,[x16]
add x16,x20,#320
ld64b x0,[x16]
add x16,x20,#896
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
add x16,x21,#128
st64b x0,[x16]
add x16,x22,#128
st64b x8,[x16]
add x16,x20,#448
ld64b x0,[x16]
add x16,x20,#768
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
add x16,x21,#192
st64b x0,[x16]
add x16,x22,#192
st64b x8,[x16]
add x16,x20,#384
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
add x16,x21,#256
st64b x0,[x16]
add x16,x22,#256
st64b x8,[x16]
add x16,x20,#1024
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
add x16,x21,#320
st64b x0,[x16]
add x16,x22,#320
st64b x8,[x16]
add x16,x20,#704
ld64b x0,[x16]
add x16,x20,#512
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
add x16,x21,#384
st64b x0,[x16]
add x16,x22,#384
st64b x8,[x16]
add x16,x20,#256
ld64b x0,[x16]
add x16,x20,#960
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
add x16,x21,#448
st64b x0,[x16]
add x16,x22,#448
st64b x8,[x16]
add x16,x20,#1088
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
add x16,x21,#512
st64b x0,[x16]
add x16,x22,#512
st64b x8,[x16]
mov x29,x21
ldr x30,[sp,#104]
add x30,x30,#64
mov x16,#2
str x16,[sp,#1536]
L__ntt60_v58_dft19_soa8_ls64_asm_half:
add x16,x29,#192
ld64b x0,[x16]
add x16,x29,#384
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
ldr x25,[sp,#112]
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
ldr x17,[sp,#104]
ldp x25,x26,[x17,#32]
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
st64b x8,[x23]
mov x16,x29
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
mov x16,x29
st64b x8,[x16]
ldr x17,[sp,#104]
ldp x25,x26,[x17,#16]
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
add x16,x29,#192
st64b x0,[x16]
add x16,x29,#384
st64b x8,[x16]
add x16,x29,#256
ld64b x0,[x16]
add x16,x29,#448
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
ldr x25,[sp,#112]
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
ldr x17,[sp,#104]
ldp x25,x26,[x17,#32]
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
st64b x8,[x23]
add x16,x29,#64
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x29,#64
st64b x8,[x16]
ldr x17,[sp,#104]
ldp x25,x26,[x17,#16]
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
add x16,x29,#256
st64b x0,[x16]
add x16,x29,#448
st64b x8,[x16]
add x16,x29,#320
ld64b x0,[x16]
add x16,x29,#512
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
ldr x25,[sp,#112]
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
ldr x17,[sp,#104]
ldp x25,x26,[x17,#32]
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
st64b x8,[x23]
add x16,x29,#128
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
add x16,x29,#128
st64b x8,[x16]
ldr x17,[sp,#104]
ldp x25,x26,[x17,#16]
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
add x16,x29,#320
st64b x0,[x16]
add x16,x29,#512
st64b x8,[x16]
ldr x16,[sp,#1536]
cmp x16,#2
b.ne L__ntt60_v58_dft19_soa8_ls64_asm_skip_y0
add x16,sp,#1472
ld64b x0,[x16]
ld64b x8,[x29]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldr x25,[sp,#112]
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
add x16,x29,#64
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldr x25,[sp,#112]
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
add x16,x29,#128
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldr x25,[sp,#112]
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
st64b x0,[x20]
L__ntt60_v58_dft19_soa8_ls64_asm_skip_y0:
mov x16,#3
str x16,[sp,#1544]
str x29,[sp,#1552]
L__ntt60_v58_dft19_soa8_ls64_asm_blk3:
ld64b x0,[x29]
ldp x25,x26,[x30,#0]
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
add x16,x29,#64
ld64b x8,[x16]
ldp x25,x26,[x30,#16]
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
add x16,x29,#128
ld64b x8,[x16]
ldp x25,x26,[x30,#32]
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
st64b x0,[x23]
ld64b x0,[x29]
ldp x25,x26,[x30,#48]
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
add x16,x29,#64
ld64b x8,[x16]
ldp x25,x26,[x30,#64]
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
add x16,x29,#128
ld64b x8,[x16]
ldp x25,x26,[x30,#80]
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
ld64b x0,[x29]
ldp x25,x26,[x30,#96]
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
add x16,x29,#64
ld64b x8,[x16]
ldp x25,x26,[x30,#112]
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
add x16,x29,#128
ld64b x8,[x16]
ldp x25,x26,[x30,#128]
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
st64b x0,[x19]
ld64b x0,[x23]
st64b x0,[x29]
ld64b x0,[x24]
add x16,x29,#64
st64b x0,[x16]
ld64b x0,[x19]
add x16,x29,#128
st64b x0,[x16]
add x29,x29,#192
add x30,x30,#144
ldr x16,[sp,#1544]
subs x16,x16,#1
str x16,[sp,#1544]
b.ne L__ntt60_v58_dft19_soa8_ls64_asm_blk3
ldr x29,[sp,#1552]
add x16,x29,#192
ld64b x0,[x16]
add x16,x29,#384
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
ldr x25,[sp,#112]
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
ldr x17,[sp,#104]
ldp x25,x26,[x17,#48]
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
st64b x8,[x23]
mov x16,x29
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
ldr x25,[sp,#112]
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
mov x16,x29
st64b x8,[x16]
ldr x17,[sp,#104]
ldp x25,x26,[x17,#16]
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
add x16,x29,#192
st64b x0,[x16]
add x16,x29,#384
st64b x8,[x16]
add x16,x29,#256
ld64b x0,[x16]
add x16,x29,#448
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
ldr x25,[sp,#112]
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
ldr x17,[sp,#104]
ldp x25,x26,[x17,#48]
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
st64b x8,[x23]
add x16,x29,#64
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
ldr x25,[sp,#112]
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
add x16,x29,#64
st64b x8,[x16]
ldr x17,[sp,#104]
ldp x25,x26,[x17,#16]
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
add x16,x29,#256
st64b x0,[x16]
add x16,x29,#448
st64b x8,[x16]
add x16,x29,#320
ld64b x0,[x16]
add x16,x29,#512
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
ldr x25,[sp,#112]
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
ldr x17,[sp,#104]
ldp x25,x26,[x17,#48]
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
st64b x8,[x23]
add x16,x29,#128
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
ldr x25,[sp,#112]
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
add x16,x29,#128
st64b x8,[x16]
ldr x17,[sp,#104]
ldp x25,x26,[x17,#16]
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
add x16,x29,#320
st64b x0,[x16]
add x16,x29,#512
st64b x8,[x16]
mov x29,x22
ldr x16,[sp,#1536]
subs x16,x16,#1
str x16,[sp,#1536]
b.ne L__ntt60_v58_dft19_soa8_ls64_asm_half
ldr x25,[sp,#112]
add x16,sp,#1472
ld64b x0,[x16]
mov x16,x21
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
mov x16,x22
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
add x16,x20,#64
st64b x0,[x16]
add x16,x20,#1152
st64b x8,[x16]
add x16,sp,#1472
ld64b x0,[x16]
add x16,x21,#64
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x22,#64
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
add x16,x20,#1088
st64b x0,[x16]
add x16,x20,#128
st64b x8,[x16]
add x16,sp,#1472
ld64b x0,[x16]
add x16,x21,#128
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x22,#128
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
st64b x0,[x16]
add x16,x20,#960
st64b x8,[x16]
add x16,sp,#1472
ld64b x0,[x16]
add x16,x21,#192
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
add x16,x22,#192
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
st64b x0,[x16]
add x16,x20,#512
st64b x8,[x16]
add x16,sp,#1472
ld64b x0,[x16]
add x16,x21,#256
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
add x16,x22,#256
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
add x16,x20,#1024
st64b x0,[x16]
add x16,x20,#192
st64b x8,[x16]
add x16,sp,#1472
ld64b x0,[x16]
add x16,x21,#320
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
add x16,x22,#320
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
st64b x0,[x16]
add x16,x20,#832
st64b x8,[x16]
add x16,sp,#1472
ld64b x0,[x16]
add x16,x21,#384
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x22,#384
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
add x16,x20,#448
st64b x0,[x16]
add x16,x20,#768
st64b x8,[x16]
add x16,sp,#1472
ld64b x0,[x16]
add x16,x21,#448
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x22,#448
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
st64b x0,[x16]
add x16,x20,#896
st64b x8,[x16]
add x16,sp,#1472
ld64b x0,[x16]
add x16,x21,#512
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,x22,#512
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
st64b x0,[x16]
add x16,x20,#640
st64b x8,[x16]
add x20,x20,#1216
subs x27,x27,#1
b.ne L__ntt60_v58_dft19_soa8_ls64_asm_lp
ldr x9,[sp,#96]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
mov sp,x9
L__ntt60_v58_dft19_soa8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v58_dft19_rader_v80_asm
_ntt60_v58_dft19_rader_v80_asm:
cbz x1,L__ntt60_v58_dft19_rader_v80_asm_ret
sub sp,sp,#320
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x27,x1
mov x22,x2
ldp x28,x25,[x22,#0]
L__ntt60_v58_dft19_rader_v80_asm_lp:
ldr x0,[x20,#0]
str x0,[sp,#96]
ldr x0,[x20,#8]
ldr x1,[x20,#144]
add x0,x0,x1
sub x1,x0,x1,lsl #1
str x0,[sp,#112]
str x1,[sp,#184]
ldr x0,[x20,#72]
ldr x1,[x20,#80]
add x0,x0,x1
sub x1,x0,x1,lsl #1
str x0,[sp,#120]
str x1,[sp,#192]
ldr x0,[x20,#40]
ldr x1,[x20,#112]
add x0,x0,x1
sub x1,x0,x1,lsl #1
str x0,[sp,#128]
str x1,[sp,#200]
ldr x0,[x20,#56]
ldr x1,[x20,#96]
add x0,x0,x1
sub x1,x0,x1,lsl #1
str x0,[sp,#136]
str x1,[sp,#208]
ldr x0,[x20,#48]
ldr x1,[x20,#104]
add x0,x0,x1
sub x1,x0,x1,lsl #1
str x0,[sp,#144]
str x1,[sp,#216]
ldr x0,[x20,#128]
ldr x1,[x20,#24]
add x0,x0,x1
sub x1,x0,x1,lsl #1
str x0,[sp,#152]
str x1,[sp,#224]
ldr x0,[x20,#88]
ldr x1,[x20,#64]
add x0,x0,x1
sub x1,x0,x1,lsl #1
str x0,[sp,#160]
str x1,[sp,#232]
ldr x0,[x20,#32]
ldr x1,[x20,#120]
add x0,x0,x1
sub x1,x0,x1,lsl #1
str x0,[sp,#168]
str x1,[sp,#240]
ldr x0,[x20,#136]
ldr x1,[x20,#16]
add x0,x0,x1
sub x1,x0,x1,lsl #1
str x0,[sp,#176]
str x1,[sp,#248]
add x29,sp,#112
add x30,x22,#64
mov x21,#2
L__ntt60_v58_dft19_rader_v80_asm_half:
ldp x19,x23,[x22,#16]
ldp x24,x26,[x22,#32]
ldr x0,[x29,#0]
ldr x1,[x29,#24]
ldr x2,[x29,#48]
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x17,x2,x24
msub x2,x16,x28,x17
add x0,x0,x1
str x0,[x29,#0]
smulh x16,x1,x23
mul x17,x1,x19
msub x1,x16,x28,x17
add x1,x0,x1
sub x1,x1,x28
add x1,x1,x2
sub x2,x1,x2,lsl #1
str x1,[x29,#24]
str x2,[x29,#48]
ldr x0,[x29,#8]
ldr x1,[x29,#32]
ldr x2,[x29,#56]
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x17,x2,x24
msub x2,x16,x28,x17
add x0,x0,x1
str x0,[x29,#8]
smulh x16,x1,x23
mul x17,x1,x19
msub x1,x16,x28,x17
add x1,x0,x1
sub x1,x1,x28
add x1,x1,x2
sub x2,x1,x2,lsl #1
str x1,[x29,#32]
str x2,[x29,#56]
ldr x0,[x29,#16]
ldr x1,[x29,#40]
ldr x2,[x29,#64]
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x17,x2,x24
msub x2,x16,x28,x17
add x0,x0,x1
str x0,[x29,#16]
smulh x16,x1,x23
mul x17,x1,x19
msub x1,x16,x28,x17
add x1,x0,x1
sub x1,x1,x28
add x1,x1,x2
sub x2,x1,x2,lsl #1
str x1,[x29,#40]
str x2,[x29,#64]
cmp x21,#2
b.ne L__ntt60_v58_dft19_rader_v80_asm_sy0
ldr x0,[sp,#96]
ldr x1,[x29,#0]
ldr x2,[x29,#8]
ldr x3,[x29,#16]
add x0,x0,x1
smulh x16,x0,x25
msub x0,x16,x28,x0
add x0,x0,x2
smulh x16,x0,x25
msub x0,x16,x28,x0
add x0,x0,x3
smulh x16,x0,x25
msub x0,x16,x28,x0
str x0,[x20,#0]
L__ntt60_v58_dft19_rader_v80_asm_sy0:
ldr x0,[x29,#0]
ldr x1,[x29,#8]
ldr x2,[x29,#16]
mov x3,x0
ldp x19,x23,[x30,#0]
smulh x16,x3,x23
mul x17,x3,x19
msub x3,x16,x28,x17
mov x4,x1
ldp x19,x23,[x30,#16]
smulh x16,x4,x23
mul x17,x4,x19
msub x4,x16,x28,x17
mov x5,x2
ldp x19,x23,[x30,#32]
smulh x16,x5,x23
mul x17,x5,x19
msub x5,x16,x28,x17
add x3,x3,x4
add x3,x3,x5
sub x3,x3,x28
str x3,[x29,#0]
mov x3,x0
ldp x19,x23,[x30,#48]
smulh x16,x3,x23
mul x17,x3,x19
msub x3,x16,x28,x17
mov x4,x1
ldp x19,x23,[x30,#64]
smulh x16,x4,x23
mul x17,x4,x19
msub x4,x16,x28,x17
mov x5,x2
ldp x19,x23,[x30,#80]
smulh x16,x5,x23
mul x17,x5,x19
msub x5,x16,x28,x17
add x3,x3,x4
add x3,x3,x5
sub x3,x3,x28
str x3,[x29,#8]
mov x3,x0
ldp x19,x23,[x30,#96]
smulh x16,x3,x23
mul x17,x3,x19
msub x3,x16,x28,x17
mov x4,x1
ldp x19,x23,[x30,#112]
smulh x16,x4,x23
mul x17,x4,x19
msub x4,x16,x28,x17
mov x5,x2
ldp x19,x23,[x30,#128]
smulh x16,x5,x23
mul x17,x5,x19
msub x5,x16,x28,x17
add x3,x3,x4
add x3,x3,x5
sub x3,x3,x28
str x3,[x29,#16]
ldr x0,[x29,#24]
ldr x1,[x29,#32]
ldr x2,[x29,#40]
mov x3,x0
ldp x19,x23,[x30,#144]
smulh x16,x3,x23
mul x17,x3,x19
msub x3,x16,x28,x17
mov x4,x1
ldp x19,x23,[x30,#160]
smulh x16,x4,x23
mul x17,x4,x19
msub x4,x16,x28,x17
mov x5,x2
ldp x19,x23,[x30,#176]
smulh x16,x5,x23
mul x17,x5,x19
msub x5,x16,x28,x17
add x3,x3,x4
add x3,x3,x5
sub x3,x3,x28
str x3,[x29,#24]
mov x3,x0
ldp x19,x23,[x30,#192]
smulh x16,x3,x23
mul x17,x3,x19
msub x3,x16,x28,x17
mov x4,x1
ldp x19,x23,[x30,#208]
smulh x16,x4,x23
mul x17,x4,x19
msub x4,x16,x28,x17
mov x5,x2
ldp x19,x23,[x30,#224]
smulh x16,x5,x23
mul x17,x5,x19
msub x5,x16,x28,x17
add x3,x3,x4
add x3,x3,x5
sub x3,x3,x28
str x3,[x29,#32]
mov x3,x0
ldp x19,x23,[x30,#240]
smulh x16,x3,x23
mul x17,x3,x19
msub x3,x16,x28,x17
mov x4,x1
ldp x19,x23,[x30,#256]
smulh x16,x4,x23
mul x17,x4,x19
msub x4,x16,x28,x17
mov x5,x2
ldp x19,x23,[x30,#272]
smulh x16,x5,x23
mul x17,x5,x19
msub x5,x16,x28,x17
add x3,x3,x4
add x3,x3,x5
sub x3,x3,x28
str x3,[x29,#40]
ldr x0,[x29,#48]
ldr x1,[x29,#56]
ldr x2,[x29,#64]
mov x3,x0
ldp x19,x23,[x30,#288]
smulh x16,x3,x23
mul x17,x3,x19
msub x3,x16,x28,x17
mov x4,x1
ldp x19,x23,[x30,#304]
smulh x16,x4,x23
mul x17,x4,x19
msub x4,x16,x28,x17
mov x5,x2
ldp x19,x23,[x30,#320]
smulh x16,x5,x23
mul x17,x5,x19
msub x5,x16,x28,x17
add x3,x3,x4
add x3,x3,x5
sub x3,x3,x28
str x3,[x29,#48]
mov x3,x0
ldp x19,x23,[x30,#336]
smulh x16,x3,x23
mul x17,x3,x19
msub x3,x16,x28,x17
mov x4,x1
ldp x19,x23,[x30,#352]
smulh x16,x4,x23
mul x17,x4,x19
msub x4,x16,x28,x17
mov x5,x2
ldp x19,x23,[x30,#368]
smulh x16,x5,x23
mul x17,x5,x19
msub x5,x16,x28,x17
add x3,x3,x4
add x3,x3,x5
sub x3,x3,x28
str x3,[x29,#56]
mov x3,x0
ldp x19,x23,[x30,#384]
smulh x16,x3,x23
mul x17,x3,x19
msub x3,x16,x28,x17
mov x4,x1
ldp x19,x23,[x30,#400]
smulh x16,x4,x23
mul x17,x4,x19
msub x4,x16,x28,x17
mov x5,x2
ldp x19,x23,[x30,#416]
smulh x16,x5,x23
mul x17,x5,x19
msub x5,x16,x28,x17
add x3,x3,x4
add x3,x3,x5
sub x3,x3,x28
str x3,[x29,#64]
ldp x19,x23,[x22,#16]
ldp x24,x26,[x22,#48]
ldr x0,[x29,#0]
ldr x1,[x29,#24]
ldr x2,[x29,#48]
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x17,x2,x24
msub x2,x16,x28,x17
add x0,x0,x1
smulh x16,x0,x25
msub x0,x16,x28,x0
str x0,[x29,#0]
smulh x16,x1,x23
mul x17,x1,x19
msub x1,x16,x28,x17
add x1,x0,x1
sub x1,x1,x28
add x1,x1,x2
sub x2,x1,x2,lsl #1
str x1,[x29,#24]
str x2,[x29,#48]
ldr x0,[x29,#8]
ldr x1,[x29,#32]
ldr x2,[x29,#56]
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x17,x2,x24
msub x2,x16,x28,x17
add x0,x0,x1
smulh x16,x0,x25
msub x0,x16,x28,x0
str x0,[x29,#8]
smulh x16,x1,x23
mul x17,x1,x19
msub x1,x16,x28,x17
add x1,x0,x1
sub x1,x1,x28
add x1,x1,x2
sub x2,x1,x2,lsl #1
str x1,[x29,#32]
str x2,[x29,#56]
ldr x0,[x29,#16]
ldr x1,[x29,#40]
ldr x2,[x29,#64]
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x26
mul x17,x2,x24
msub x2,x16,x28,x17
add x0,x0,x1
smulh x16,x0,x25
msub x0,x16,x28,x0
str x0,[x29,#16]
smulh x16,x1,x23
mul x17,x1,x19
msub x1,x16,x28,x17
add x1,x0,x1
sub x1,x1,x28
add x1,x1,x2
sub x2,x1,x2,lsl #1
str x1,[x29,#40]
str x2,[x29,#64]
add x29,x29,#72
add x30,x30,#432
subs x21,x21,#1
b.ne L__ntt60_v58_dft19_rader_v80_asm_half
ldr x0,[sp,#96]
ldr x1,[sp,#112]
ldr x2,[sp,#184]
add x1,x0,x1
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
str x1,[x20,#8]
str x2,[x20,#144]
ldr x1,[sp,#120]
ldr x2,[sp,#192]
add x1,x0,x1
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
str x1,[x20,#136]
str x2,[x20,#16]
ldr x1,[sp,#128]
ldr x2,[sp,#200]
add x1,x0,x1
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
str x1,[x20,#32]
str x2,[x20,#120]
ldr x1,[sp,#136]
ldr x2,[sp,#208]
add x1,x0,x1
sub x1,x1,x28
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
str x1,[x20,#88]
str x2,[x20,#64]
ldr x1,[sp,#144]
ldr x2,[sp,#216]
add x1,x0,x1
sub x1,x1,x28
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
str x1,[x20,#128]
str x2,[x20,#24]
ldr x1,[sp,#152]
ldr x2,[sp,#224]
add x1,x0,x1
sub x1,x1,x28
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
str x1,[x20,#48]
str x2,[x20,#104]
ldr x1,[sp,#160]
ldr x2,[sp,#232]
add x1,x0,x1
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
str x1,[x20,#56]
str x2,[x20,#96]
ldr x1,[sp,#168]
ldr x2,[sp,#240]
add x1,x0,x1
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
str x1,[x20,#40]
str x2,[x20,#112]
ldr x1,[sp,#176]
ldr x2,[sp,#248]
add x1,x0,x1
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
str x1,[x20,#72]
str x2,[x20,#80]
add x20,x20,#152
subs x27,x27,#1
b.ne L__ntt60_v58_dft19_rader_v80_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#320
L__ntt60_v58_dft19_rader_v80_asm_ret:
ret
