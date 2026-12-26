.text
.p2align 4
.globl _ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm
_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm:
cbz x3,L1
sub sp,sp,#128
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
add x16,x3,x3,lsl #1
add x16,x0,x16,lsl #6
str x16,[sp,#104]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x25,x1
add x26,x1,x2
add x27,x26,x2
ldp x28,x16,[x4,#0]
str x16,[sp,#112]
ldp x29,x30,[x4,#16]
L0:
ld64b x0,[x25]
ld64b x8,[x27]
st64b x0,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x19]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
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
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
st64b x0,[x21]
ld64b x0,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x23]
ld64b x8,[x26]
ld64b x0,[x19]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldr x17,[sp,#112]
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
st64b x0,[x19]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
st64b x0,[x20]
smulh x16,x8,x30
mul x17,x8,x29
msub x0,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x1,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x2,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x3,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x4,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x5,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x6,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x7,x16,x28,x17
st64b x0,[x22]
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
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
ldr x17,[sp,#112]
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
st64b x0,[x23]
st64b x8,[x24]
ld64b x0,[x21]
ld64b x8,[x22]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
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
st64b x0,[x21]
st64b x8,[x22]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
add x26,x26,#64
add x27,x27,#64
ld64b x0,[x27]
ld64b x8,[x25]
st64b x0,[x21]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x19]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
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
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
st64b x0,[x23]
ld64b x0,[x21]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x21]
ld64b x8,[x26]
ld64b x0,[x19]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldr x17,[sp,#112]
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
st64b x0,[x19]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
st64b x0,[x20]
smulh x16,x8,x30
mul x17,x8,x29
msub x0,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x1,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x2,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x3,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x4,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x5,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x6,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x7,x16,x28,x17
st64b x0,[x24]
add x0,x8,x0
add x1,x9,x1
add x2,x10,x2
add x3,x11,x3
add x4,x12,x4
add x5,x13,x5
add x6,x14,x6
add x7,x15,x7
ld64b x8,[x21]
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
ldr x17,[sp,#112]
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
st64b x0,[x21]
st64b x8,[x22]
ld64b x0,[x23]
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
st64b x0,[x23]
st64b x8,[x24]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
add x26,x26,#64
add x27,x27,#64
ld64b x0,[x25]
ld64b x8,[x27]
st64b x0,[x21]
st64b x8,[x23]
sub x8,x8,x0
add x0,x8,x0,lsl #1
sub x9,x9,x1
add x1,x9,x1,lsl #1
sub x10,x10,x2
add x2,x10,x2,lsl #1
sub x11,x11,x3
add x3,x11,x3,lsl #1
sub x12,x12,x4
add x4,x12,x4,lsl #1
sub x13,x13,x5
add x5,x13,x5,lsl #1
sub x14,x14,x6
add x6,x14,x6,lsl #1
sub x15,x15,x7
add x7,x15,x7,lsl #1
st64b x0,[x19]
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
ld64b x0,[x21]
sub x0,x8,x0
sub x1,x9,x1
sub x2,x10,x2
sub x3,x11,x3
sub x4,x12,x4
sub x5,x13,x5
sub x6,x14,x6
sub x7,x15,x7
st64b x0,[x21]
ld64b x0,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ld64b x8,[x26]
sub x0,x8,x0
sub x1,x9,x1
sub x2,x10,x2
sub x3,x11,x3
sub x4,x12,x4
sub x5,x13,x5
sub x6,x14,x6
sub x7,x15,x7
ldr x17,[sp,#112]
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
st64b x0,[x23]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
st64b x0,[x24]
ld64b x0,[x19]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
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
st64b x0,[x19]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
st64b x0,[x20]
ld64b x0,[x21]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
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
st64b x0,[x21]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
st64b x0,[x22]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
add x26,x26,#64
add x27,x27,#64
ldr x16,[sp,#104]
cmp x19,x16
b.ne L0
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#128
L1:
ret
.p2align 4
.globl _ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm
_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm:
cbz x3,L3
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
stp x9,x3,[sp,#160]
str x2,[sp,#176]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x25,x1
add x26,x1,x2
add x27,x26,x2
ldp x28,x16,[x4,#0]
str x16,[sp,#184]
ldp x29,x30,[x4,#16]
stp x29,x30,[sp,#192]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#208]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#224]
L2:
ld64b x0,[x25]
ld64b x8,[x27]
st64b x0,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x20]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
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
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
st64b x0,[x22]
ld64b x0,[x23]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x23]
ldr x16,[sp,#176]
add x16,x27,x16
ld64b x0,[x16]
ld64b x8,[x26]
st64b x0,[sp]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[x19]
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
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
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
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
ldp x29,x30,[sp,#224]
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
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
ldr x17,[sp,#184]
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
st64b x8,[x23]
st64b x0,[x24]
ld64b x0,[sp]
ld64b x8,[x21]
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
ld64b x0,[x22]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
ldp x29,x30,[sp,#208]
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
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
ldr x17,[sp,#184]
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
st64b x0,[x21]
st64b x8,[x22]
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
st64b x0,[x19]
st64b x8,[x20]
ldp x29,x30,[sp,#192]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
add x26,x26,#64
add x27,x27,#64
ldr x16,[sp,#168]
subs x16,x16,#1
str x16,[sp,#168]
b.ne L2
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L3:
ret
.p2align 4
.globl _ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm
_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm:
cbz x3,L8
sub sp,sp,#48
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
mov x24,x3
ldp x22,x17,[x4,#0]
cmp x19,x20
b.ne L6
lsr x23,x24,#3
cbz x23,L5
L4:
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x1,x9
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x2,x10
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x3,x11
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x12
smulh x16,x4,x17
msub x4,x16,x22,x4
add x5,x5,x13
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x6,x14
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x7,x15
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x20]
add x20,x20,#64
add x21,x21,#64
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x1,x9
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x2,x10
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x3,x11
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x12
smulh x16,x4,x17
msub x4,x16,x22,x4
add x5,x5,x13
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x6,x14
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x7,x15
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x20]
add x20,x20,#64
add x21,x21,#64
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x1,x9
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x2,x10
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x3,x11
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x12
smulh x16,x4,x17
msub x4,x16,x22,x4
add x5,x5,x13
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x6,x14
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x7,x15
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x20]
add x20,x20,#64
add x21,x21,#64
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x1,x9
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x2,x10
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x3,x11
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x12
smulh x16,x4,x17
msub x4,x16,x22,x4
add x5,x5,x13
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x6,x14
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x7,x15
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x20]
add x20,x20,#64
add x21,x21,#64
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x1,x9
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x2,x10
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x3,x11
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x12
smulh x16,x4,x17
msub x4,x16,x22,x4
add x5,x5,x13
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x6,x14
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x7,x15
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x20]
add x20,x20,#64
add x21,x21,#64
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x1,x9
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x2,x10
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x3,x11
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x12
smulh x16,x4,x17
msub x4,x16,x22,x4
add x5,x5,x13
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x6,x14
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x7,x15
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x20]
add x20,x20,#64
add x21,x21,#64
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x1,x9
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x2,x10
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x3,x11
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x12
smulh x16,x4,x17
msub x4,x16,x22,x4
add x5,x5,x13
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x6,x14
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x7,x15
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x20]
add x20,x20,#64
add x21,x21,#64
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x1,x9
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x2,x10
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x3,x11
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x12
smulh x16,x4,x17
msub x4,x16,x22,x4
add x5,x5,x13
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x6,x14
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x7,x15
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x20]
add x20,x20,#64
add x21,x21,#64
subs x23,x23,#1
b.ne L4
mov x19,x20
L5:
and x24,x24,#7
cbz x24,L7
L6:
ld64b x0,[x20]
ld64b x8,[x21]
add x0,x0,x8
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x1,x9
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x2,x10
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x3,x11
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x12
smulh x16,x4,x17
msub x4,x16,x22,x4
add x5,x5,x13
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x6,x14
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x7,x15
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x19]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
subs x24,x24,#1
b.ne L6
L7:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
L8:
ret
.p2align 4
.globl _ntt60_v94_fold_sub2_surv_ls64_asm
_ntt60_v94_fold_sub2_surv_ls64_asm:
cbz x2,Lfs_done
sub sp,sp,#48
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
str x23,[sp,#32]
mov x19,x0
mov x20,x1
lsr x21,x2,#2
and x23,x2,#3
ldp x22,x17,[x3,#0]
cbz x21,Lfs_tail_chk
Lfs_u4:
ld64b x0,[x19]
ld64b x8,[x20]
sub x0,x8,x0,lsl #1
smulh x16,x0,x17
msub x0,x16,x22,x0
sub x1,x9,x1,lsl #1
smulh x16,x1,x17
msub x1,x16,x22,x1
sub x2,x10,x2,lsl #1
smulh x16,x2,x17
msub x2,x16,x22,x2
sub x3,x11,x3,lsl #1
smulh x16,x3,x17
msub x3,x16,x22,x3
sub x4,x12,x4,lsl #1
smulh x16,x4,x17
msub x4,x16,x22,x4
sub x5,x13,x5,lsl #1
smulh x16,x5,x17
msub x5,x16,x22,x5
sub x6,x14,x6,lsl #1
smulh x16,x6,x17
msub x6,x16,x22,x6
sub x7,x15,x7,lsl #1
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x19]
add x19,x19,#64
add x20,x20,#64
ld64b x0,[x19]
ld64b x8,[x20]
sub x0,x8,x0,lsl #1
smulh x16,x0,x17
msub x0,x16,x22,x0
sub x1,x9,x1,lsl #1
smulh x16,x1,x17
msub x1,x16,x22,x1
sub x2,x10,x2,lsl #1
smulh x16,x2,x17
msub x2,x16,x22,x2
sub x3,x11,x3,lsl #1
smulh x16,x3,x17
msub x3,x16,x22,x3
sub x4,x12,x4,lsl #1
smulh x16,x4,x17
msub x4,x16,x22,x4
sub x5,x13,x5,lsl #1
smulh x16,x5,x17
msub x5,x16,x22,x5
sub x6,x14,x6,lsl #1
smulh x16,x6,x17
msub x6,x16,x22,x6
sub x7,x15,x7,lsl #1
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x19]
add x19,x19,#64
add x20,x20,#64
ld64b x0,[x19]
ld64b x8,[x20]
sub x0,x8,x0,lsl #1
smulh x16,x0,x17
msub x0,x16,x22,x0
sub x1,x9,x1,lsl #1
smulh x16,x1,x17
msub x1,x16,x22,x1
sub x2,x10,x2,lsl #1
smulh x16,x2,x17
msub x2,x16,x22,x2
sub x3,x11,x3,lsl #1
smulh x16,x3,x17
msub x3,x16,x22,x3
sub x4,x12,x4,lsl #1
smulh x16,x4,x17
msub x4,x16,x22,x4
sub x5,x13,x5,lsl #1
smulh x16,x5,x17
msub x5,x16,x22,x5
sub x6,x14,x6,lsl #1
smulh x16,x6,x17
msub x6,x16,x22,x6
sub x7,x15,x7,lsl #1
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x19]
add x19,x19,#64
add x20,x20,#64
ld64b x0,[x19]
ld64b x8,[x20]
sub x0,x8,x0,lsl #1
smulh x16,x0,x17
msub x0,x16,x22,x0
sub x1,x9,x1,lsl #1
smulh x16,x1,x17
msub x1,x16,x22,x1
sub x2,x10,x2,lsl #1
smulh x16,x2,x17
msub x2,x16,x22,x2
sub x3,x11,x3,lsl #1
smulh x16,x3,x17
msub x3,x16,x22,x3
sub x4,x12,x4,lsl #1
smulh x16,x4,x17
msub x4,x16,x22,x4
sub x5,x13,x5,lsl #1
smulh x16,x5,x17
msub x5,x16,x22,x5
sub x6,x14,x6,lsl #1
smulh x16,x6,x17
msub x6,x16,x22,x6
sub x7,x15,x7,lsl #1
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x19]
add x19,x19,#64
add x20,x20,#64
subs x21,x21,#1
b.ne Lfs_u4
Lfs_tail_chk:
cbz x23,Lfs_ep
Lfs_tail:
ld64b x0,[x19]
ld64b x8,[x20]
sub x0,x8,x0,lsl #1
smulh x16,x0,x17
msub x0,x16,x22,x0
sub x1,x9,x1,lsl #1
smulh x16,x1,x17
msub x1,x16,x22,x1
sub x2,x10,x2,lsl #1
smulh x16,x2,x17
msub x2,x16,x22,x2
sub x3,x11,x3,lsl #1
smulh x16,x3,x17
msub x3,x16,x22,x3
sub x4,x12,x4,lsl #1
smulh x16,x4,x17
msub x4,x16,x22,x4
sub x5,x13,x5,lsl #1
smulh x16,x5,x17
msub x5,x16,x22,x5
sub x6,x14,x6,lsl #1
smulh x16,x6,x17
msub x6,x16,x22,x6
sub x7,x15,x7,lsl #1
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x19]
add x19,x19,#64
add x20,x20,#64
subs x23,x23,#1
b.ne Lfs_tail
Lfs_ep:
ldr x23,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp,#0]
add sp,sp,#48
Lfs_done:
ret
