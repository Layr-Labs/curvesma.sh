// Wave 10 Task 10A: Interface-Level bp2b_bar04_sub1 (-11 Ir/8e) + ip2b_barv0 (+2 Ir/8e) Kernels.
// Scope: strictly for c <= 805 (H >= 6.784x: 9/14 L2_CS, 6/14 L_inf); universal all-40320-perm safe.
// Primes c > 805 (5x + c in {885, 858, 843, 823, 815}) retain V60 bp2b_bar + ip2b.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm
_ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm:
cbz x1,L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x21,x1
mov x22,x3
ldp x28,x19,[x2,#0]
ldp x29,x30,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
cmp x21,#8
b.lo L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_tchk
L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_u8:
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x5,x24
mul x17,x5,x23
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
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x4,x4,x28
smulh x16,x1,x19
msub x1,x16,x28,x1
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x5,x24
mul x17,x5,x23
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
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x4,x4,x28
smulh x16,x1,x19
msub x1,x16,x28,x1
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x5,x24
mul x17,x5,x23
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
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x4,x4,x28
smulh x16,x1,x19
msub x1,x16,x28,x1
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x5,x24
mul x17,x5,x23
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
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x4,x4,x28
smulh x16,x1,x19
msub x1,x16,x28,x1
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x5,x24
mul x17,x5,x23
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
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x4,x4,x28
smulh x16,x1,x19
msub x1,x16,x28,x1
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x5,x24
mul x17,x5,x23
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
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x4,x4,x28
smulh x16,x1,x19
msub x1,x16,x28,x1
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x5,x24
mul x17,x5,x23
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
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x4,x4,x28
smulh x16,x1,x19
msub x1,x16,x28,x1
st64b x0,[x20]
add x20,x20,#64
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x5,x24
mul x17,x5,x23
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
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x4,x4,x28
smulh x16,x1,x19
msub x1,x16,x28,x1
st64b x0,[x20]
add x20,x20,#64
sub x21,x21,#8
cmp x21,#8
b.hs L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_u8
L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_tchk:
cbz x21,L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_done
L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_lp:
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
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
smulh x16,x5,x24
mul x17,x5,x23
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
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x4,x4,x28
smulh x16,x1,x19
msub x1,x16,x28,x1
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_lp
L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_done:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_w10_6x_r8_ct_twl_bar04_sub1_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm
_ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm:
cbz x3,L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_ret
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
mov x19,x0
mov x20,x1
mov x21,x2
mov x22,x5
mov x24,x6
ldp x28,x23,[x4,#0]
ldp x29,x30,[x4,#16]
ldp x25,x26,[x4,#48]
mov x27,x3
cmp x27,#4
b.lo L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_tchk
L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_u4:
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
sub x27,x27,#4
cmp x27,#4
b.hs L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_u4
L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_tchk:
cbz x27,L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_done
L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_lp:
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
subs x27,x27,#1
b.ne L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_lp
L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_done:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L__ntt60_w10_pw_mont_barv0_gs_twl_tr8_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm
_ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm:
cbz x3,L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_ret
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
mov x19,x0
mov x20,x1
mov x21,x2
mov x22,x5
mov x24,x6
ldp x28,x23,[x4,#0]
ldp x29,x30,[x4,#16]
ldp x25,x26,[x4,#48]
mov x27,x3
cmp x27,#4
b.lo L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_tchk
L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_u4:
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
sub x27,x27,#4
cmp x27,#4
b.hs L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_u4
L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_tchk:
cbz x27,L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_done
L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_lp:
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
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
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x4,x4,x5
sub x5,x4,x5,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x4,x4,x6
sub x6,x4,x6,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
ldp x10,x11,[sp,#176]
smulh x16,x5,x11
mul x17,x5,x10
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x1,x1,x3
sub x3,x1,x3,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
ld64b x8,[sp]
ldr x17,[sp,#168]
mov x16,x19
stp x8,x0,[x16]
add x16,x16,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x10,x2,[x16]
add x16,x16,x17
stp x11,x3,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x19,x19,#16
subs x27,x27,#1
b.ne L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_lp
L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_done:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L__ntt60_w10_pw_mont_neg_barv0_gs_twl_tr8_ls64_asm_ret:
ret