// V79-WSD-NTT 18x Local Boundary R8 (stride==64 u4 pw_mont) & Palindromic All-CT Fused-Twiddle IDFT6 (+ls64).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm
_ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm:
cbz x3,L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
stp x9,x7,[sp,#160]
ldp x10,x11,[x4,#32]
stp x10,x11,[sp,#176]
mov x27,x0
mov x20,x1
mov x21,x2
mov x22,x5
mov x24,x6
ldp x28,x23,[x4,#0]
ldp x29,x30,[x4,#16]
ldp x25,x26,[x4,#48]
ldr x16,[sp,#168]
cmp x16,#64
b.eq L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_s64_setup
str x3,[sp,#192]
b L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_tail_chk
L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_s64_setup:
and x16,x3,#3
str x16,[sp,#192]
lsr x19,x3,#2
cbz x19,L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_tail_chk
L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_u:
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
b.ne L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_u
L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_tail_chk:
ldr x19,[sp,#192]
cbz x19,L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_done
L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_t1:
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
b.ne L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_t1
L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_done:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L__ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm
_ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm:
cbz x3,L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
stp x9,x7,[sp,#160]
ldp x10,x11,[x4,#32]
stp x10,x11,[sp,#176]
mov x27,x0
mov x20,x1
mov x21,x2
mov x22,x5
mov x24,x6
ldp x28,x23,[x4,#0]
ldp x29,x30,[x4,#16]
ldp x25,x26,[x4,#48]
ldr x16,[sp,#168]
cmp x16,#64
b.eq L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_s64_setup
str x3,[sp,#192]
b L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_tail_chk
L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_s64_setup:
and x16,x3,#3
str x16,[sp,#192]
lsr x19,x3,#2
cbz x19,L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_tail_chk
L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_u:
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
b.ne L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_u
L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_tail_chk:
ldr x19,[sp,#192]
cbz x19,L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_done
L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_t1:
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
st64b x0,[sp]
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x16,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x16,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x16,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x16,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x16,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x16,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x16,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x16,x17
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
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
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
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x1,x9
mul x17,x1,x8
msub x1,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x3,x13
mul x17,x3,x12
msub x3,x16,x28,x17
smulh x16,x4,x15
mul x17,x4,x14
msub x4,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x6,x11
mul x17,x6,x10
msub x6,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
b.ne L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_t1
L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_done:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L__ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm
_ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm:
cbz x1,L__ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm_ret
mov x9,sp
sub x10,x9,#448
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
ldp x28,x29,[x3,#0]
ldp x25,x26,[x3,#16]
stp x25,x26,[sp,#368]
ldp x10,x11,[x3,#32]
stp x10,x11,[sp,#384]
ldp x10,x11,[x3,#48]
stp x10,x11,[sp,#400]
add x27,sp,#64
add x30,sp,#192
and x16,x1,#1
str x16,[sp,#360]
lsr x16,x1,#1
str x16,[sp,#416]
cbz x16,L__ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm_tail_chk
L__ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm_u:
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
neg x17,x29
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
st64b x8,[sp]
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
st64b x0,[x27]
add x16,sp,#128
st64b x8,[x16]
ldp x25,x26,[sp,#400]
ld64b x0,[x22]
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
ldp x25,x26,[sp,#384]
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
ld64b x8,[x20]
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
st64b x8,[x20]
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
ld64b x8,[x27]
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
st64b x8,[x21]
st64b x0,[x22]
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
st64b x0,[x23]
st64b x8,[x24]
ld64b x0,[sp]
ld64b x8,[x20]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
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
st64b x8,[x20]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
ld64b x0,[x22]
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
st64b x8,[x30]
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
ld64b x8,[x20]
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
st64b x8,[sp]
ld64b x8,[x30]
ldp x25,x26,[sp,#400]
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
st64b x0,[x27]
add x16,sp,#128
st64b x8,[x16]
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
neg x17,x29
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
st64b x8,[x19]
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
st64b x0,[x21]
st64b x8,[x22]
ld64b x0,[x30]
add x16,sp,#128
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
st64b x8,[x24]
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
st64b x8,[x20]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
ldr x16,[sp,#416]
subs x16,x16,#1
str x16,[sp,#416]
b.ne L__ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm_u
L__ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm_tail_chk:
ldr x16,[sp,#360]
cbz x16,L__ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm_done
L__ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm_t1:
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
neg x17,x29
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
st64b x8,[sp]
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
st64b x0,[x27]
add x16,sp,#128
st64b x8,[x16]
ldp x25,x26,[sp,#400]
ld64b x0,[x22]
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
ldp x25,x26,[sp,#384]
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
ld64b x8,[x20]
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
st64b x8,[x20]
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
ld64b x8,[x27]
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
st64b x8,[x21]
st64b x0,[x22]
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
st64b x0,[x23]
st64b x8,[x24]
ld64b x0,[sp]
ld64b x8,[x20]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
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
st64b x8,[x20]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
L__ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm_done:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L__ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm_ret:
ret
