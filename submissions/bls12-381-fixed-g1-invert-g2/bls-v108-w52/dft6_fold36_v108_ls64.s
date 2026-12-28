// Track W52 dft6_fold36_v108_ls64.s: GAS .macro u4 dft6_3in + dft6_4in + fold_surv + fold_sub2.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro d3_one144
ld64b x0,[x25]
ld64b x8,[x27]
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
mul x8,x8,x29
msub x8,x16,x28,x8
smulh x16,x9,x30
mul x9,x9,x29
msub x9,x16,x28,x9
smulh x16,x10,x30
mul x10,x10,x29
msub x10,x16,x28,x10
smulh x16,x11,x30
mul x11,x11,x29
msub x11,x16,x28,x11
smulh x16,x12,x30
mul x12,x12,x29
msub x12,x16,x28,x12
smulh x16,x13,x30
mul x13,x13,x29
msub x13,x16,x28,x13
smulh x16,x14,x30
mul x14,x14,x29
msub x14,x16,x28,x14
smulh x16,x15,x30
mul x15,x15,x29
msub x15,x16,x28,x15
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
st64b x0,[x21]
ld64b x0,[x25]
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
mul x0,x8,x29
msub x0,x16,x28,x0
smulh x16,x9,x30
mul x1,x9,x29
msub x1,x16,x28,x1
smulh x16,x10,x30
mul x2,x10,x29
msub x2,x16,x28,x2
smulh x16,x11,x30
mul x3,x11,x29
msub x3,x16,x28,x3
smulh x16,x12,x30
mul x4,x12,x29
msub x4,x16,x28,x4
smulh x16,x13,x30
mul x5,x13,x29
msub x5,x16,x28,x5
smulh x16,x14,x30
mul x6,x14,x29
msub x6,x16,x28,x6
smulh x16,x15,x30
mul x7,x15,x29
msub x7,x16,x28,x7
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
mul x8,x8,x29
msub x8,x16,x28,x8
smulh x16,x9,x30
mul x9,x9,x29
msub x9,x16,x28,x9
smulh x16,x10,x30
mul x10,x10,x29
msub x10,x16,x28,x10
smulh x16,x11,x30
mul x11,x11,x29
msub x11,x16,x28,x11
smulh x16,x12,x30
mul x12,x12,x29
msub x12,x16,x28,x12
smulh x16,x13,x30
mul x13,x13,x29
msub x13,x16,x28,x13
smulh x16,x14,x30
mul x14,x14,x29
msub x14,x16,x28,x14
smulh x16,x15,x30
mul x15,x15,x29
msub x15,x16,x28,x15
sub x0,x0,x8
sub x1,x1,x9
sub x2,x2,x10
sub x3,x3,x11
sub x4,x4,x12
sub x5,x5,x13
sub x6,x6,x14
sub x7,x7,x15
st64b x0,[x23]
ld64b x0,[x27]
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
mul x0,x8,x29
msub x0,x16,x28,x0
smulh x16,x9,x30
mul x1,x9,x29
msub x1,x16,x28,x1
smulh x16,x10,x30
mul x2,x10,x29
msub x2,x16,x28,x2
smulh x16,x11,x30
mul x3,x11,x29
msub x3,x16,x28,x3
smulh x16,x12,x30
mul x4,x12,x29
msub x4,x16,x28,x4
smulh x16,x13,x30
mul x5,x13,x29
msub x5,x16,x28,x5
smulh x16,x14,x30
mul x6,x14,x29
msub x6,x16,x28,x6
smulh x16,x15,x30
mul x7,x15,x29
msub x7,x16,x28,x7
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
mul x8,x8,x29
msub x8,x16,x28,x8
smulh x16,x9,x30
mul x9,x9,x29
msub x9,x16,x28,x9
smulh x16,x10,x30
mul x10,x10,x29
msub x10,x16,x28,x10
smulh x16,x11,x30
mul x11,x11,x29
msub x11,x16,x28,x11
smulh x16,x12,x30
mul x12,x12,x29
msub x12,x16,x28,x12
smulh x16,x13,x30
mul x13,x13,x29
msub x13,x16,x28,x13
smulh x16,x14,x30
mul x14,x14,x29
msub x14,x16,x28,x14
smulh x16,x15,x30
mul x15,x15,x29
msub x15,x16,x28,x15
ld64b x0,[x25]
sub x0,x8,x0
sub x1,x9,x1
sub x2,x10,x2
sub x3,x11,x3
sub x4,x12,x4
sub x5,x13,x5
sub x6,x14,x6
sub x7,x15,x7
st64b x0,[x21]
ld64b x0,[x27]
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
.endm
.macro d3_u4
d3_one144
d3_one144
d3_one144
d3_one144
.endm
.macro d3_u16
d3_u4
d3_u4
d3_u4
d3_u4
.endm
.macro d3_u32
d3_u16
d3_u16
.endm
.macro d3_u64
d3_u32
d3_u32
.endm
.p2align 4
.globl _ntt60_v108_dft6_pruned_3in_bar024_soa8_u64_ls64_asm
_ntt60_v108_dft6_pruned_3in_bar024_soa8_u64_ls64_asm:
cbz x3,Ld3_ret
sub sp,sp,#128
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x25,x1
add x26,x1,x2
add x27,x26,x2
ldp x28,x17,[x4,#0]
ldp x29,x30,[x4,#16]
and x16,x3,#63
str x16,[sp,#96]
lsr x16,x3,#6
cbz x16,Ld3_tail
add x16,x16,x16,lsl #1
add x16,x19,x16,lsl #12
str x16,[sp,#104]
Ld3_u64:
d3_u64
ldr x16,[sp,#104]
cmp x19,x16
b.ne Ld3_u64
Ld3_tail:
ldr x16,[sp,#96]
cbz x16,Ld3_exit
add x16,x16,x16,lsl #1
add x16,x19,x16,lsl #6
str x16,[sp,#104]
Ld3_t1:
d3_one144
ldr x16,[sp,#104]
cmp x19,x16
b.ne Ld3_t1
Ld3_exit:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#128
Ld3_ret:
ret
.p2align 4
.globl _ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm
_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm:
cbz x3,Ld61_1
mov x9,sp
sub x10,x9,#448
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x3,[sp,#352]
stp x4,x2,[sp,#368]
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
str x16,[sp,#384]
ldp x29,x30,[x4,#16]
Ld61_0:
ld64b x0,[x25]
ld64b x8,[x27]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x16,sp,#64
st64b x0,[x16]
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
add x16,sp,#128
st64b x0,[x16]
ld64b x0,[x25]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
st64b x0,[sp]
ldr x16,[sp,#376]
add x16,x27,x16
ld64b x0,[x16]
ld64b x8,[x26]
add x16,sp,#192
st64b x0,[x16]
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
ld64b x8,[sp]
ldr x16,[sp,#368]
ldp x29,x30,[x16,#48]
add x17,x8,x0
sub x0,x8,x0
smulh x16,x17,x30
mul x17,x17,x29
msub x8,x16,x28,x17
add x17,x9,x1
sub x1,x9,x1
smulh x16,x17,x30
mul x17,x17,x29
msub x9,x16,x28,x17
add x17,x10,x2
sub x2,x10,x2
smulh x16,x17,x30
mul x17,x17,x29
msub x10,x16,x28,x17
add x17,x11,x3
sub x3,x11,x3
smulh x16,x17,x30
mul x17,x17,x29
msub x11,x16,x28,x17
add x17,x12,x4
sub x4,x12,x4
smulh x16,x17,x30
mul x17,x17,x29
msub x12,x16,x28,x17
add x17,x13,x5
sub x5,x13,x5
smulh x16,x17,x30
mul x17,x17,x29
msub x13,x16,x28,x17
add x17,x14,x6
sub x6,x14,x6
smulh x16,x17,x30
mul x17,x17,x29
msub x14,x16,x28,x17
add x17,x15,x7
sub x7,x15,x7
smulh x16,x17,x30
mul x17,x17,x29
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
st64b x8,[x23]
st64b x0,[x24]
add x16,sp,#192
ld64b x0,[x16]
ld64b x8,[x21]
add x8,x0,x8
add x9,x1,x9
add x10,x2,x10
add x11,x3,x11
add x12,x4,x12
add x13,x5,x13
add x14,x6,x14
add x15,x7,x15
add x16,sp,#128
ld64b x0,[x16]
ldr x16,[sp,#368]
ldp x29,x30,[x16,#32]
add x17,x0,x8
sub x8,x0,x8
smulh x16,x17,x30
mul x17,x17,x29
msub x0,x16,x28,x17
add x17,x1,x9
sub x9,x1,x9
smulh x16,x17,x30
mul x17,x17,x29
msub x1,x16,x28,x17
add x17,x2,x10
sub x10,x2,x10
smulh x16,x17,x30
mul x17,x17,x29
msub x2,x16,x28,x17
add x17,x3,x11
sub x11,x3,x11
smulh x16,x17,x30
mul x17,x17,x29
msub x3,x16,x28,x17
add x17,x4,x12
sub x12,x4,x12
smulh x16,x17,x30
mul x17,x17,x29
msub x4,x16,x28,x17
add x17,x5,x13
sub x13,x5,x13
smulh x16,x17,x30
mul x17,x17,x29
msub x5,x16,x28,x17
add x17,x6,x14
sub x14,x6,x14
smulh x16,x17,x30
mul x17,x17,x29
msub x6,x16,x28,x17
add x17,x7,x15
sub x15,x7,x15
smulh x16,x17,x30
mul x17,x17,x29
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
st64b x0,[x21]
st64b x8,[x22]
add x16,sp,#64
ld64b x0,[x16]
ld64b x8,[x19]
ldr x29,[sp,#384]
add x17,x0,x8
sub x8,x0,x8
smulh x16,x17,x29
msub x0,x16,x28,x17
add x17,x1,x9
sub x9,x1,x9
smulh x16,x17,x29
msub x1,x16,x28,x17
add x17,x2,x10
sub x10,x2,x10
smulh x16,x17,x29
msub x2,x16,x28,x17
add x17,x3,x11
sub x11,x3,x11
smulh x16,x17,x29
msub x3,x16,x28,x17
add x17,x4,x12
sub x12,x4,x12
smulh x16,x17,x29
msub x4,x16,x28,x17
add x17,x5,x13
sub x13,x5,x13
smulh x16,x17,x29
msub x5,x16,x28,x17
add x17,x6,x14
sub x14,x6,x14
smulh x16,x17,x29
msub x6,x16,x28,x17
add x17,x7,x15
sub x15,x7,x15
smulh x16,x17,x29
msub x7,x16,x28,x17
st64b x0,[x19]
st64b x8,[x20]
ldr x16,[sp,#368]
ldp x29,x30,[x16,#16]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
add x26,x26,#64
add x27,x27,#64
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne Ld61_0
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
Ld61_1:
ret
.p2align 4
.p2align 4
.globl _ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm
_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm:
cbz x3,Ld62_4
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
b.ne Ld62_2
lsr x23,x24,#4
cbz x23,Ld62_1
Ld62_0:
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
b.ne Ld62_0
mov x19,x20
Ld62_1:
and x24,x24,#15
cbz x24,Ld62_3
Ld62_2:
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
b.ne Ld62_2
Ld62_3:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
Ld62_4:
ret
.p2align 4
.p2align 4
.macro fs2_step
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
.endm
.macro fs2_u4
fs2_step
fs2_step
fs2_step
fs2_step
.endm
.macro fs2_u16
fs2_u4
fs2_u4
fs2_u4
fs2_u4
.endm
.macro fs2_u64
fs2_u16
fs2_u16
fs2_u16
fs2_u16
.endm
.macro fs2_o3_step
ld64b x0,[x19]
sub x0,x11,x0,lsl #1
smulh x16,x0,x17
msub x0,x16,x22,x0
add x1,x12,x1,lsl #1
neg x1,x1
smulh x16,x1,x17
msub x1,x16,x22,x1
add x2,x13,x2,lsl #1
neg x2,x2
smulh x16,x2,x17
msub x2,x16,x22,x2
add x3,x14,x3,lsl #1
neg x3,x3
smulh x16,x3,x17
msub x3,x16,x22,x3
sub x4,x15,x4,lsl #1
smulh x16,x4,x17
msub x4,x16,x22,x4
ld64b x8,[x20]
add x5,x8,x5,lsl #1
neg x5,x5
smulh x16,x5,x17
msub x5,x16,x22,x5
add x6,x9,x6,lsl #1
neg x6,x6
smulh x16,x6,x17
msub x6,x16,x22,x6
add x7,x10,x7,lsl #1
neg x7,x7
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x19]
add x19,x19,#64
add x20,x20,#64
.endm
.macro fs2_o3_u4
fs2_o3_step
fs2_o3_step
fs2_o3_step
fs2_o3_step
.endm
.macro fs2_o3_u16
fs2_o3_u4
fs2_o3_u4
fs2_o3_u4
fs2_o3_u4
.endm
.macro fs2_o3_u64
fs2_o3_u16
fs2_o3_u16
fs2_o3_u16
fs2_o3_u16
.endm
.globl _ntt60_v108_fold_sub2_surv_u64_ls64_asm
_ntt60_v108_fold_sub2_surv_u64_ls64_asm:
cbz x2,Lfs107_done
sub sp,sp,#48
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
str x23,[sp,#32]
mov x19,x0
mov x20,x1
ldp x22,x17,[x3,#0]
and x23,x2,#63
lsr x21,x2,#6
cbz x21,Lfs107_tchk
Lfs107_u64:
fs2_u64
subs x21,x21,#1
b.ne Lfs107_u64
Lfs107_tchk:
cbz x23,Lfs107_epi
Lfs107_u1:
fs2_step
subs x23,x23,#1
b.ne Lfs107_u1
Lfs107_epi:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldr x23,[sp,#32]
add sp,sp,#48
Lfs107_done:
ret
.p2align 4
.globl _ntt60_v108_fold_sub2_surv_off3_u64_ls64_asm
_ntt60_v108_fold_sub2_surv_off3_u64_ls64_asm:
cbz x2,Lfso3_done
sub sp,sp,#48
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
str x23,[sp,#32]
mov x19,x0
sub x20,x1,#24
ld64b x8,[x20]
add x20,x20,#64
ldp x22,x17,[x3,#0]
and x23,x2,#63
lsr x21,x2,#6
cbz x21,Lfso3_tchk
Lfso3_u64:
fs2_o3_u64
subs x21,x21,#1
b.ne Lfso3_u64
Lfso3_tchk:
cbz x23,Lfso3_epi
Lfso3_u1:
fs2_o3_step
subs x23,x23,#1
b.ne Lfso3_u1
Lfso3_epi:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldr x23,[sp,#32]
add sp,sp,#48
Lfso3_done:
ret
.macro fms_ip_o3
ld64b x0,[x20]
add x0,x0,x11
smulh x16,x0,x17
msub x0,x16,x22,x0
sub x1,x1,x12
smulh x16,x1,x17
msub x1,x16,x22,x1
sub x2,x2,x13
smulh x16,x2,x17
msub x2,x16,x22,x2
sub x3,x3,x14
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x15
smulh x16,x4,x17
msub x4,x16,x22,x4
ld64b x8,[x21]
sub x5,x5,x8
smulh x16,x5,x17
msub x5,x16,x22,x5
sub x6,x6,x9
smulh x16,x6,x17
msub x6,x16,x22,x6
sub x7,x7,x10
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x20]
add x20,x20,#64
add x21,x21,#64
.endm
.macro fms_ip_u4
fms_ip_o3
fms_ip_o3
fms_ip_o3
fms_ip_o3
.endm
.macro fms_ip_u16
fms_ip_u4
fms_ip_u4
fms_ip_u4
fms_ip_u4
.endm
.macro fms_ip_u64
fms_ip_u16
fms_ip_u16
fms_ip_u16
fms_ip_u16
.endm
.macro fms_step_o3
ld64b x0,[x20]
add x0,x0,x11
smulh x16,x0,x17
msub x0,x16,x22,x0
sub x1,x1,x12
smulh x16,x1,x17
msub x1,x16,x22,x1
sub x2,x2,x13
smulh x16,x2,x17
msub x2,x16,x22,x2
sub x3,x3,x14
smulh x16,x3,x17
msub x3,x16,x22,x3
add x4,x4,x15
smulh x16,x4,x17
msub x4,x16,x22,x4
ld64b x8,[x21]
sub x5,x5,x8
smulh x16,x5,x17
msub x5,x16,x22,x5
sub x6,x6,x9
smulh x16,x6,x17
msub x6,x16,x22,x6
sub x7,x7,x10
smulh x16,x7,x17
msub x7,x16,x22,x7
st64b x0,[x19]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
.endm
.macro fms_o3_u4
fms_step_o3
fms_step_o3
fms_step_o3
fms_step_o3
.endm
.macro fms_o3_u16
fms_o3_u4
fms_o3_u4
fms_o3_u4
fms_o3_u4
.endm
.macro fms_o3_u64
fms_o3_u16
fms_o3_u16
fms_o3_u16
fms_o3_u16
.endm
.p2align 4
.globl _ntt60_v108_18x_fold_mask_surv_off3_u64_soa8_ls64_asm
_ntt60_v108_18x_fold_mask_surv_off3_u64_soa8_ls64_asm:
cbz x3,Lfmo3_done
sub sp,sp,#48
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
sub x21,x2,#24
ld64b x8,[x21]
add x21,x21,#64
ldp x22,x17,[x4,#0]
and x24,x3,#63
lsr x23,x3,#6
cmp x19,x20
b.ne Lfmo3_oop
cbz x23,Lfmo3_tchk
Lfmo3_ip_u64:
fms_ip_u64
subs x23,x23,#1
b.ne Lfmo3_ip_u64
mov x19,x20
b Lfmo3_tchk
Lfmo3_oop:
cbz x23,Lfmo3_tchk
Lfmo3_u64:
fms_o3_u64
subs x23,x23,#1
b.ne Lfmo3_u64
Lfmo3_tchk:
cbz x24,Lfmo3_epi
Lfmo3_u1:
fms_step_o3
subs x24,x24,#1
b.ne Lfmo3_u1
Lfmo3_epi:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
Lfmo3_done:
ret
