// Track W28 Zero-Transpose ip2b pw_mont_ct_untw_tr8_u8 (697 Ir/64e) + x17-ld64b idft6_nolsl_fold_bar2_u2 (819 Ir/96e, +ls64).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_v94_18x_pw_mont_ct_untw_tr8_u8_ls64_asm
_ntt60_v94_18x_pw_mont_ct_untw_tr8_u8_ls64_asm:
cbz x3,L5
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
ldr x28,[x4,#0]
ldp x29,x30,[x4,#16]
ldp x19,x23,[x4,#32]
ldp x25,x26,[x4,#48]
cmp x6,#64
b.eq L0
str x3,[sp,#192]
b L2
L0:
and x16,x3,#7
str x16,[sp,#192]
lsr x16,x3,#3
cbz x16,L2
add x22,x20,x16,lsl #10
L1:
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
stp x8,x0,[x27],#464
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
mul x17,x5,x19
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
stp x8,x0,[x27],#464
cmp x20,x22
b.ne L1
L2:
ldr x22,[sp,#192]
cbz x22,L4
L3:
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
mul x17,x5,x19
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
mul x17,x5,x19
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
subs x22,x22,#1
b.ne L3
L4:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L5:
ret
.p2align 4
.globl _ntt60_v96_idft6_nolsl_fold_bar2_u2_ls64_asm
_ntt60_v96_idft6_nolsl_fold_bar2_u2_ls64_asm:
cbz x1,L96b_done
mov x9,sp
sub x10,x9,#512
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
mov x19,x0
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x27,x4
ldp x28,x29,[x3,#0]
ldp x25,x26,[x3,#16]
stp x25,x26,[sp,#368]
stp x20,x22,[sp,#384]
stp x23,x27,[sp,#400]
str x5,[sp,#432]
str x6,[sp,#456]
add x30,sp,#192
neg x17,x29
str x17,[sp,#448]
cbnz x6,L96b_edge_init
and x16,x1,#1
str x16,[sp,#360]
lsr x16,x1,#1
cbz x16,L96b_tail_chk
add x16,x27,x16,lsl #9
str x16,[sp,#440]
L96b_u2:
ld64b x0,[x21]
ld64b x8,[x23]
add x23,x23,#64
str x23,[sp,#400]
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
mul x8,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
msub x15,x16,x28,x15
st64b x8,[x30]
smulh x16,x0,x29
msub x0,x16,x28,x0
smulh x16,x1,x29
msub x1,x16,x28,x1
smulh x16,x2,x29
msub x2,x16,x28,x2
smulh x16,x3,x29
msub x3,x16,x28,x3
smulh x16,x4,x29
msub x4,x16,x28,x4
smulh x16,x5,x29
msub x5,x16,x28,x5
smulh x16,x6,x29
msub x6,x16,x28,x6
smulh x16,x7,x29
msub x7,x16,x28,x7
ld64b x8,[x19]
ldr x17,[sp,#448]
smulh x16,x8,x17
madd x8,x16,x28,x8
smulh x16,x9,x17
madd x9,x16,x28,x9
smulh x16,x10,x17
madd x10,x16,x28,x10
smulh x16,x11,x17
madd x11,x16,x28,x11
smulh x16,x12,x17
madd x12,x16,x28,x12
smulh x16,x13,x17
madd x13,x16,x28,x13
smulh x16,x14,x17
madd x14,x16,x28,x14
smulh x16,x15,x17
madd x15,x16,x28,x15
stp x21,x24,[sp,#416]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
st64b x20,[x19]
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
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldp x20,x22,[sp,#384]
ldr x17,[sp,#408]
ld64b x0,[x22]
ldr x24,[sp,#424]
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
st64b x0,[x22]
ld64b x0,[x17]
smulh x16,x8,x1
mul x8,x8,x0
msub x8,x16,x28,x8
smulh x16,x9,x3
mul x9,x9,x2
msub x9,x16,x28,x9
smulh x16,x10,x5
mul x10,x10,x4
msub x10,x16,x28,x10
smulh x16,x11,x7
mul x11,x11,x6
msub x11,x16,x28,x11
add x17,x17,#64
ld64b x0,[x17]
smulh x16,x12,x1
mul x12,x12,x0
msub x12,x16,x28,x12
smulh x16,x13,x3
mul x13,x13,x2
msub x13,x16,x28,x13
smulh x16,x14,x5
mul x14,x14,x4
msub x14,x16,x28,x14
smulh x16,x15,x7
mul x15,x15,x6
msub x15,x16,x28,x15
add x17,x17,#64
ld64b x0,[x22]
st64b x8,[x30]
ld64b x8,[x20]
add x20,x20,#64
add x22,x22,#64
stp x20,x22,[sp,#384]
ld64b x20,[x17]
smulh x16,x0,x21
mul x0,x0,x20
msub x0,x16,x28,x0
smulh x16,x8,x21
mul x8,x8,x20
msub x8,x16,x28,x8
smulh x16,x1,x23
mul x1,x1,x22
msub x1,x16,x28,x1
smulh x16,x9,x23
mul x9,x9,x22
msub x9,x16,x28,x9
smulh x16,x2,x25
mul x2,x2,x24
msub x2,x16,x28,x2
smulh x16,x10,x25
mul x10,x10,x24
msub x10,x16,x28,x10
smulh x16,x3,x27
mul x3,x3,x26
msub x3,x16,x28,x3
smulh x16,x11,x27
mul x11,x11,x26
msub x11,x16,x28,x11
add x17,x17,#64
ld64b x20,[x17]
smulh x16,x4,x21
mul x4,x4,x20
msub x4,x16,x28,x4
smulh x16,x12,x21
mul x12,x12,x20
msub x12,x16,x28,x12
smulh x16,x5,x23
mul x5,x5,x22
msub x5,x16,x28,x5
smulh x16,x13,x23
mul x13,x13,x22
msub x13,x16,x28,x13
smulh x16,x6,x25
mul x6,x6,x24
msub x6,x16,x28,x6
smulh x16,x14,x25
mul x14,x14,x24
msub x14,x16,x28,x14
smulh x16,x7,x27
mul x7,x7,x26
msub x7,x16,x28,x7
smulh x16,x15,x27
mul x15,x15,x26
msub x15,x16,x28,x15
add x17,x17,#64
str x17,[sp,#408]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
st64b x20,[sp]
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
st64b x8,[x30]
ldp x21,x24,[sp,#416]
ldr x25,[sp,#432]
add x16,sp,#64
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
st64b x0,[x24]
sub x17,x24,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
add x16,sp,#128
ld64b x0,[x16]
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
st64b x0,[x21]
sub x17,x21,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
ld64b x0,[x19]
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
st64b x0,[x19]
sub x17,x19,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
add x19,x19,#64
add x21,x21,#64
add x24,x24,#64
ldr x23,[sp,#400]
ldp x25,x26,[sp,#368]
ld64b x0,[x21]
ld64b x8,[x23]
add x23,x23,#64
str x23,[sp,#400]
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
mul x8,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
msub x15,x16,x28,x15
st64b x8,[x30]
smulh x16,x0,x29
msub x0,x16,x28,x0
smulh x16,x1,x29
msub x1,x16,x28,x1
smulh x16,x2,x29
msub x2,x16,x28,x2
smulh x16,x3,x29
msub x3,x16,x28,x3
smulh x16,x4,x29
msub x4,x16,x28,x4
smulh x16,x5,x29
msub x5,x16,x28,x5
smulh x16,x6,x29
msub x6,x16,x28,x6
smulh x16,x7,x29
msub x7,x16,x28,x7
ld64b x8,[x19]
ldr x17,[sp,#448]
smulh x16,x8,x17
madd x8,x16,x28,x8
smulh x16,x9,x17
madd x9,x16,x28,x9
smulh x16,x10,x17
madd x10,x16,x28,x10
smulh x16,x11,x17
madd x11,x16,x28,x11
smulh x16,x12,x17
madd x12,x16,x28,x12
smulh x16,x13,x17
madd x13,x16,x28,x13
smulh x16,x14,x17
madd x14,x16,x28,x14
smulh x16,x15,x17
madd x15,x16,x28,x15
stp x21,x24,[sp,#416]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
st64b x20,[x19]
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
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldp x20,x22,[sp,#384]
ldr x17,[sp,#408]
ld64b x0,[x22]
ldr x24,[sp,#424]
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
st64b x0,[x22]
ld64b x0,[x17]
smulh x16,x8,x1
mul x8,x8,x0
msub x8,x16,x28,x8
smulh x16,x9,x3
mul x9,x9,x2
msub x9,x16,x28,x9
smulh x16,x10,x5
mul x10,x10,x4
msub x10,x16,x28,x10
smulh x16,x11,x7
mul x11,x11,x6
msub x11,x16,x28,x11
add x17,x17,#64
ld64b x0,[x17]
smulh x16,x12,x1
mul x12,x12,x0
msub x12,x16,x28,x12
smulh x16,x13,x3
mul x13,x13,x2
msub x13,x16,x28,x13
smulh x16,x14,x5
mul x14,x14,x4
msub x14,x16,x28,x14
smulh x16,x15,x7
mul x15,x15,x6
msub x15,x16,x28,x15
add x17,x17,#64
ld64b x0,[x22]
st64b x8,[x30]
ld64b x8,[x20]
add x20,x20,#64
add x22,x22,#64
stp x20,x22,[sp,#384]
ld64b x20,[x17]
smulh x16,x0,x21
mul x0,x0,x20
msub x0,x16,x28,x0
smulh x16,x8,x21
mul x8,x8,x20
msub x8,x16,x28,x8
smulh x16,x1,x23
mul x1,x1,x22
msub x1,x16,x28,x1
smulh x16,x9,x23
mul x9,x9,x22
msub x9,x16,x28,x9
smulh x16,x2,x25
mul x2,x2,x24
msub x2,x16,x28,x2
smulh x16,x10,x25
mul x10,x10,x24
msub x10,x16,x28,x10
smulh x16,x3,x27
mul x3,x3,x26
msub x3,x16,x28,x3
smulh x16,x11,x27
mul x11,x11,x26
msub x11,x16,x28,x11
add x17,x17,#64
ld64b x20,[x17]
smulh x16,x4,x21
mul x4,x4,x20
msub x4,x16,x28,x4
smulh x16,x12,x21
mul x12,x12,x20
msub x12,x16,x28,x12
smulh x16,x5,x23
mul x5,x5,x22
msub x5,x16,x28,x5
smulh x16,x13,x23
mul x13,x13,x22
msub x13,x16,x28,x13
smulh x16,x6,x25
mul x6,x6,x24
msub x6,x16,x28,x6
smulh x16,x14,x25
mul x14,x14,x24
msub x14,x16,x28,x14
smulh x16,x7,x27
mul x7,x7,x26
msub x7,x16,x28,x7
smulh x16,x15,x27
mul x15,x15,x26
msub x15,x16,x28,x15
add x17,x17,#64
str x17,[sp,#408]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
st64b x20,[sp]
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
st64b x8,[x30]
ldp x21,x24,[sp,#416]
ldr x25,[sp,#432]
add x16,sp,#64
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
st64b x0,[x24]
sub x17,x24,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
add x16,sp,#128
ld64b x0,[x16]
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
st64b x0,[x21]
sub x17,x21,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
ld64b x0,[x19]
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
st64b x0,[x19]
sub x17,x19,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
add x19,x19,#64
add x21,x21,#64
add x24,x24,#64
ldp x23,x27,[sp,#400]
ldp x25,x26,[sp,#368]
ldr x16,[sp,#440]
cmp x27,x16
b.ne L96b_u2
L96b_tail_chk:
ldr x16,[sp,#360]
cbz x16,L96b_epilogue
str x16,[sp,#440]
ldp x20,x22,[sp,#384]
ldp x23,x27,[sp,#400]
b L96b_edge_loop
L96b_edge_init:
str x1,[sp,#440]
L96b_edge_loop:
stp x20,x22,[sp,#384]
stp x23,x27,[sp,#400]
ldp x25,x26,[sp,#368]
ld64b x0,[x21]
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
smulh x16,x8,x26
mul x8,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x26
mul x9,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x26
mul x10,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x26
mul x11,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x26
mul x12,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x26
mul x13,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x26
mul x14,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x26
mul x15,x15,x25
msub x15,x16,x28,x15
st64b x8,[x30]
smulh x16,x0,x29
msub x0,x16,x28,x0
smulh x16,x1,x29
msub x1,x16,x28,x1
smulh x16,x2,x29
msub x2,x16,x28,x2
smulh x16,x3,x29
msub x3,x16,x28,x3
smulh x16,x4,x29
msub x4,x16,x28,x4
smulh x16,x5,x29
msub x5,x16,x28,x5
smulh x16,x6,x29
msub x6,x16,x28,x6
smulh x16,x7,x29
msub x7,x16,x28,x7
ld64b x8,[x19]
ldr x17,[sp,#448]
smulh x16,x8,x17
madd x8,x16,x28,x8
smulh x16,x9,x17
madd x9,x16,x28,x9
smulh x16,x10,x17
madd x10,x16,x28,x10
smulh x16,x11,x17
madd x11,x16,x28,x11
smulh x16,x12,x17
madd x12,x16,x28,x12
smulh x16,x13,x17
madd x13,x16,x28,x13
smulh x16,x14,x17
madd x14,x16,x28,x14
smulh x16,x15,x17
madd x15,x16,x28,x15
stp x21,x24,[sp,#416]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
st64b x20,[sp]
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
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldp x20,x22,[sp,#384]
ldr x17,[sp,#408]
ld64b x0,[x22]
ldr x24,[sp,#424]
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
st64b x0,[x22]
ld64b x0,[x17]
smulh x16,x8,x1
mul x8,x8,x0
msub x8,x16,x28,x8
smulh x16,x9,x3
mul x9,x9,x2
msub x9,x16,x28,x9
smulh x16,x10,x5
mul x10,x10,x4
msub x10,x16,x28,x10
smulh x16,x11,x7
mul x11,x11,x6
msub x11,x16,x28,x11
add x17,x17,#64
ld64b x0,[x17]
smulh x16,x12,x1
mul x12,x12,x0
msub x12,x16,x28,x12
smulh x16,x13,x3
mul x13,x13,x2
msub x13,x16,x28,x13
smulh x16,x14,x5
mul x14,x14,x4
msub x14,x16,x28,x14
smulh x16,x15,x7
mul x15,x15,x6
msub x15,x16,x28,x15
add x17,x17,#64
ld64b x0,[x22]
st64b x8,[x30]
ld64b x8,[x20]
ld64b x20,[x17]
smulh x16,x0,x21
mul x0,x0,x20
msub x0,x16,x28,x0
smulh x16,x8,x21
mul x8,x8,x20
msub x8,x16,x28,x8
smulh x16,x1,x23
mul x1,x1,x22
msub x1,x16,x28,x1
smulh x16,x9,x23
mul x9,x9,x22
msub x9,x16,x28,x9
smulh x16,x2,x25
mul x2,x2,x24
msub x2,x16,x28,x2
smulh x16,x10,x25
mul x10,x10,x24
msub x10,x16,x28,x10
smulh x16,x3,x27
mul x3,x3,x26
msub x3,x16,x28,x3
smulh x16,x11,x27
mul x11,x11,x26
msub x11,x16,x28,x11
add x17,x17,#64
ld64b x20,[x17]
smulh x16,x4,x21
mul x4,x4,x20
msub x4,x16,x28,x4
smulh x16,x12,x21
mul x12,x12,x20
msub x12,x16,x28,x12
smulh x16,x5,x23
mul x5,x5,x22
msub x5,x16,x28,x5
smulh x16,x13,x23
mul x13,x13,x22
msub x13,x16,x28,x13
smulh x16,x6,x25
mul x6,x6,x24
msub x6,x16,x28,x6
smulh x16,x14,x25
mul x14,x14,x24
msub x14,x16,x28,x14
smulh x16,x7,x27
mul x7,x7,x26
msub x7,x16,x28,x7
smulh x16,x15,x27
mul x15,x15,x26
msub x15,x16,x28,x15
add x17,x17,#64
str x17,[sp,#408]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
ldr x17,[sp,#384]
st64b x20,[x17]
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
st64b x8,[x30]
ldp x21,x24,[sp,#416]
ldr x25,[sp,#432]
ldr x26,[sp,#456]
add x16,sp,#64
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
st64b x0,[x24]
tbnz x26,#3,L96b_e_raw_s4
sub x17,x24,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
b L96b_e_out2
L96b_e_raw_s4:
ldr x17,[sp,#400]
st64b x8,[x17]
L96b_e_out2:
add x16,sp,#128
ld64b x0,[x16]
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
tbnz x26,#1,L96b_e_skip_s2
st64b x0,[x21]
L96b_e_skip_s2:
tbnz x26,#3,L96b_e_raw_s5
sub x17,x21,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
b L96b_e_out3
L96b_e_raw_s5:
ldr x17,[sp,#392]
st64b x8,[x17]
L96b_e_out3:
tbz x26,#0,L96b_e_do_s03
tbnz x26,#2,L96b_e_adv
L96b_e_do_s03:
ld64b x0,[sp]
ldr x17,[sp,#384]
ld64b x8,[x17]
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
tbnz x26,#0,L96b_e_skip_s0
st64b x0,[x19]
L96b_e_skip_s0:
tbnz x26,#2,L96b_e_adv
sub x17,x19,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
L96b_e_adv:
ldp x20,x22,[sp,#384]
ldp x23,x27,[sp,#400]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
ldr x16,[sp,#440]
subs x16,x16,#1
str x16,[sp,#440]
b.ne L96b_edge_loop
L96b_epilogue:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L96b_done:
ret
