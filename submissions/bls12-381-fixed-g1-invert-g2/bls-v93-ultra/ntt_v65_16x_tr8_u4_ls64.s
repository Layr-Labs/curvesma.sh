.text
.p2align 4
.globl _ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm
_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm:
cbz x2,Lt0_done
mov x9,sp
sub x10,x9,#192
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
stp x9,x5,[sp,#160]
mov x27,x0
mov x20,x1
mov x21,x2
mov x22,x4
ldp x28,x19,[x3,#0]
ldp x29,x30,[x3,#16]
ldp x23,x24,[x3,#32]
ldp x25,x26,[x3,#48]
cmp x5,#64
b.eq Lt0_f0
str x21,[sp,#176]
b Lt0_g0
Lt0_f0:
and x16,x21,#3
str x16,[sp,#176]
lsr x21,x21,#2
cbz x21,Lt0_g0
Lt0_fl:
ld64b x0,[x20]
add x20,x20,#64
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
ld64b x8,[x22]
add x22,x22,#64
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
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x20,x20,#64
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x20,x20,#64
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
ld64b x8,[x22]
add x22,x22,#64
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
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x20,x20,#64
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
subs x21,x21,#1
b.ne Lt0_fl
Lt0_g0:
ldr x21,[sp,#176]
cbz x21,Lt0_ep
Lt0_gl:
ld64b x0,[x20]
add x20,x20,#64
ldp x8,x9,[x22,#0]
ldp x10,x11,[x22,#16]
ldp x12,x13,[x22,#32]
ldp x14,x15,[x22,#48]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ldp x8,x9,[x22,#64]
ldp x10,x11,[x22,#80]
ldp x12,x13,[x22,#96]
add x22,x22,#112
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
ldp x8,x9,[x22,#0]
ldp x10,x11,[x22,#16]
ldp x12,x13,[x22,#32]
ldp x14,x15,[x22,#48]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ldp x8,x9,[x22,#64]
ldp x10,x11,[x22,#80]
ldp x12,x13,[x22,#96]
add x22,x22,#112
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
subs x21,x21,#1
b.ne Lt0_gl
Lt0_ep:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
Lt0_done:
ret
.p2align 4
.globl _ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm
_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm:
cbz x2,Lt1_done
mov x9,sp
sub x10,x9,#192
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
stp x9,x5,[sp,#160]
mov x27,x0
mov x20,x1
mov x21,x2
mov x22,x4
ldp x28,x19,[x3,#0]
ldp x29,x30,[x3,#16]
ldp x23,x24,[x3,#32]
ldp x25,x26,[x3,#48]
cmp x5,#64
b.eq Lt1_f0
str x21,[sp,#176]
b Lt1_g0
Lt1_f0:
and x16,x21,#3
str x16,[sp,#176]
lsr x21,x21,#2
cbz x21,Lt1_g0
Lt1_fl:
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
ld64b x8,[x22]
add x22,x22,#64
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
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
ld64b x8,[x22]
add x22,x22,#64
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
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
subs x21,x21,#1
b.ne Lt1_fl
Lt1_g0:
ldr x21,[sp,#176]
cbz x21,Lt1_ep
Lt1_gl:
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x8,x9,[x22,#0]
ldp x10,x11,[x22,#16]
ldp x12,x13,[x22,#32]
ldp x14,x15,[x22,#48]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ldp x8,x9,[x22,#64]
ldp x10,x11,[x22,#80]
ldp x12,x13,[x22,#96]
add x22,x22,#112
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x8,x9,[x22,#0]
ldp x10,x11,[x22,#16]
ldp x12,x13,[x22,#32]
ldp x14,x15,[x22,#48]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ldp x8,x9,[x22,#64]
ldp x10,x11,[x22,#80]
ldp x12,x13,[x22,#96]
add x22,x22,#112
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
subs x21,x21,#1
b.ne Lt1_gl
Lt1_ep:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
Lt1_done:
ret
.p2align 4
.globl _ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm
_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm:
cbz x2,Lt2_done
mov x9,sp
sub x10,x9,#192
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
stp x9,x5,[sp,#160]
mov x27,x0
mov x20,x1
mov x21,x2
mov x22,x4
ldp x28,x19,[x3,#0]
ldp x29,x30,[x3,#16]
ldp x23,x24,[x3,#32]
ldp x25,x26,[x3,#48]
cmp x5,#64
b.eq Lt2_f0
str x21,[sp,#176]
b Lt2_g0
Lt2_f0:
and x16,x21,#3
str x16,[sp,#176]
lsr x21,x21,#2
cbz x21,Lt2_g0
Lt2_fl:
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
ld64b x8,[x22]
add x22,x22,#64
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
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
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
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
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
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x4,x15
mul x17,x4,x14
madd x4,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
ld64b x8,[x22]
add x22,x22,#64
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
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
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
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x10,x11,[x22,#16]
ldp x8,x9,[x22],#32
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
ld64b x8,[x22]
add x22,x22,#64
smulh x16,x7,x9
mul x17,x7,x8
madd x7,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x4,x11
mul x17,x4,x10
madd x4,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x13
mul x17,x2,x12
msub x2,x16,x28,x17
smulh x16,x6,x15
mul x17,x6,x14
madd x6,x16,x28,x17
ld64b x8,[x22]
add x22,x22,#64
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
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
ld64b x8,[sp]
stp x12,x4,[x27,#64]
stp x10,x2,[x27,#128]
stp x14,x6,[x27,#192]
stp x9,x1,[x27,#256]
stp x13,x5,[x27,#320]
stp x11,x3,[x27,#384]
stp x15,x7,[x27,#448]
stp x8,x0,[x27],#16
subs x21,x21,#1
b.ne Lt2_fl
Lt2_g0:
ldr x21,[sp,#176]
cbz x21,Lt2_ep
Lt2_gl:
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x8,x9,[x22,#0]
ldp x10,x11,[x22,#16]
ldp x12,x13,[x22,#32]
ldp x14,x15,[x22,#48]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ldp x8,x9,[x22,#64]
ldp x10,x11,[x22,#80]
ldp x12,x13,[x22,#96]
add x22,x22,#112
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
st64b x0,[sp]
ld64b x0,[x20]
add x20,x20,#64
smulh x16,x0,x19
msub x0,x16,x28,x0
ldp x8,x9,[x22,#0]
ldp x10,x11,[x22,#16]
ldp x12,x13,[x22,#32]
ldp x14,x15,[x22,#48]
smulh x16,x4,x9
mul x17,x4,x8
madd x4,x16,x28,x17
smulh x16,x6,x9
mul x17,x6,x8
madd x6,x16,x28,x17
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
madd x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
ldp x8,x9,[x22,#64]
ldp x10,x11,[x22,#80]
ldp x12,x13,[x22,#96]
add x22,x22,#112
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
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
madd x3,x16,x28,x17
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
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
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
sub x4,x4,x28
sub x6,x6,x28
sub x7,x7,x28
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
subs x21,x21,#1
b.ne Lt2_gl
Lt2_ep:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
Lt2_done:
ret
