.text
.p2align 2
.globl fwd_octad_neg_p256
fwd_octad_neg_p256:
 sub sp, sp, #192
 stp x19, x20, [sp, #64]
 stp x21, x22, [sp, #80]
 stp x23, x24, [sp, #96]
 stp x25, x26, [sp, #112]
 stp x27, x28, [sp, #128]
 stp x29, x30, [sp, #144]
 add x19, x0, #64
 mov x30, x1
 mov x28, x2
 str x3, [sp, #160]
 orr x16, xzr, #0xFFFFFFFF
 orr x17, xzr, #0xFFFFFFFF00000001
 cbz x4, L_fon_zero
 add x8, x19, x4, lsl #9
 str x8, [sp, #168]
 add x29, x30, #3072
 orr x8, xzr, #0xAAAAAAAAAAAAAAAA
 lsr x8, x8, #2
 add x8, x8, #1
 umulh x9, x4, x8
 add x10, x9, x9, lsl #1
 sub x12, x4, x10, lsl #1
 ldp x24, x25, [x3, #0]
 ldp x26, x27, [x3, #16]
 ldp x8, x9, [x3, #32]
 ldp x10, x11, [x3, #48]
 stp x8, x9, [x28, #64]
 stp x10, x11, [x28, #80]
 cbz x12, L_fon_i0
 cmp x12, #5
 b.eq L_fon_i1
 cmp x12, #4
 b.eq L_fon_i2
 cmp x12, #3
 b.eq L_fon_i3
 cmp x12, #2
 b.eq L_fon_i4
 b L_fon_i5
L_fon_i0:
 stp x24, x25, [x28, #0]
 stp x26, x27, [x28, #16]
 ld64b x0, [x19]
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ldr x0, [x19, #120]
 adds x20, x20, x5
 adcs x21, x21, x6
 adcs x22, x22, x7
 adcs x23, x23, x0
 adc x24, x24, xzr
 add x12, x30, x24, lsl #6
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 b.cc L_fon_v01_ok_0
 adds x20, x20, #1
 sbcs x21, x21, x16
 sbcs x22, x22, xzr
 sbc x23, x23, x17
L_fon_v01_ok_0:
 sub x12, x30, #128
 ld64b x0, [x12]
 adds x0, x20, x0
 adcs x1, x21, x1
 adcs x2, x22, x2
 adcs x3, x23, x3
 b.cc L_fon_uc1_ok_0
 adds x0, x0, #1
 sbcs x1, x1, x16
 sbcs x2, x2, xzr
 sbc x3, x3, x17
L_fon_uc1_ok_0:
 adds x4, x20, x4
 adcs x5, x21, x5
 adcs x6, x22, x6
 adcs x7, x23, x7
 b.cc L_fon_uc3_ok_0
 adds x4, x4, #1
 sbcs x5, x5, x16
 sbcs x6, x6, xzr
 sbc x7, x7, x17
L_fon_uc3_ok_0:
 add x8, x28, #128
 st64b x0, [x8]
 mul x5, x20, x21
 umulh x6, x20, x21
 umulh x7, x20, x22
 umulh x8, x20, x23
 umulh x9, x21, x23
 umulh x10, x22, x23
 mul x12, x21, x22
 umulh x13, x21, x22
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x20, x22
 adds x6, x6, x12
 mul x12, x20, x23
 adcs x7, x7, x12
 mul x12, x21, x23
 adcs x8, x8, x12
 mul x12, x22, x23
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x20, x20
 umulh x12, x20, x20
 mul x13, x21, x21
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x21, x21
 mul x13, x22, x22
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x22, x22
 mul x13, x23, x23
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x23, x23
 adc x11, x11, x12
 subs x15, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x15
 extr x14, x7, x6, #32
 lsr x15, x7, #32
 adcs x2, x2, x14
 adcs x3, x3, x15
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x14
 sbc x13, x13, x15
 adds x8, x2, x8
 adcs x9, x3, x9
 adcs x10, x12, x10
 adcs x11, x13, x11
 cset x12, cs
 add x12, x30, x12, lsl #6
 ld64b x0, [x12]
 subs x24, x4, x8
 sbcs x25, x5, x9
 sbcs x26, x6, x10
 sbcs x27, x7, x11
 b.cs L_fon_q01_ok_0
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adcs x27, x27, x17
 b.cs L_fon_q01_ok_0
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adc x27, x27, x17
L_fon_q01_ok_0:
 stp x24, x25, [x28, #32]
 stp x26, x27, [x28, #48]
 ld64b x0, [x29]
 bfi x0, x20, #6, #52
 ld64b x8, [x0]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, xzr, xzr
 extr x6, x21, x20, #52
 bfi x1, x6, #6, #51
 ld64b x8, [x1]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x22, x21, #39
 bfi x2, x6, #6, #51
 ld64b x8, [x2]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x23, x22, #26
 bfi x3, x6, #6, #51
 ld64b x8, [x3]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 bic x4, x4, x23, lsr #7
 ld64b x8, [x4]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 add x6, x30, x7, lsl #6
 ld64b x8, [x6]
 adds x24, x24, x8
 adcs x25, x25, x9
 adcs x26, x26, x10
 adcs x27, x27, x11
 b.cc L_fon_q23_ok_0
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_q23_ok_0:
 stp x24, x25, [x28, #96]
 stp x26, x27, [x28, #112]
 ldp x0, x1, [x28, #64]
 ldp x2, x3, [x28, #80]
 mul x4, x24, x0
 umulh x5, x24, x0
 umulh x6, x25, x0
 umulh x7, x26, x0
 umulh x8, x27, x0
 mul x22, x25, x0
 adds x5, x5, x22
 mul x22, x26, x0
 adcs x6, x6, x22
 mul x22, x27, x0
 adcs x7, x7, x22
 mul x22, x27, x1
 adcs x8, x8, x22
 adc x9, xzr, xzr
 mul x22, x24, x1
 adds x5, x5, x22
 mul x22, x25, x1
 adcs x6, x6, x22
 mul x22, x26, x1
 adcs x7, x7, x22
 umulh x22, x26, x1
 adcs x8, x8, x22
 umulh x22, x27, x1
 adc x9, x9, x22
 umulh x22, x24, x1
 adds x6, x6, x22
 umulh x22, x25, x1
 adcs x7, x7, x22
 mul x22, x26, x2
 adcs x8, x8, x22
 mul x22, x27, x2
 adcs x9, x9, x22
 adc x10, xzr, xzr
 mul x22, x24, x2
 adds x6, x6, x22
 mul x22, x25, x2
 adcs x7, x7, x22
 umulh x22, x25, x2
 adcs x8, x8, x22
 umulh x22, x26, x2
 adcs x9, x9, x22
 umulh x22, x27, x2
 adc x10, x10, x22
 umulh x22, x24, x2
 adds x7, x7, x22
 mul x22, x25, x3
 adcs x8, x8, x22
 mul x22, x26, x3
 adcs x9, x9, x22
 mul x22, x27, x3
 adcs x10, x10, x22
 adc x11, xzr, xzr
 mul x22, x24, x3
 adds x7, x7, x22
 umulh x22, x24, x3
 adcs x8, x8, x22
 umulh x22, x25, x3
 adcs x9, x9, x22
 umulh x22, x26, x3
 adcs x10, x10, x22
 umulh x22, x27, x3
 adc x11, x11, x22
 subs x20, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x20
 extr x21, x7, x6, #32
 lsr x20, x7, #32
 adcs x12, x12, x21
 adcs x13, x13, x20
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x21
 sbc x15, x15, x20
 adds x12, x12, x8
 adcs x13, x13, x9
 adcs x14, x14, x10
 adcs x15, x15, x11
 b.cc L_fon_pb_ok_0
 adds x12, x12, #1
 sbcs x13, x13, x16
 sbcs x14, x14, xzr
 sbc x15, x15, x17
L_fon_pb_ok_0:
 stp x12, x13, [x28, #256]
 stp x14, x15, [x28, #272]
 ld64b x0, [x28]
 mul x8, x4, x0
 umulh x9, x4, x0
 umulh x10, x5, x0
 umulh x11, x6, x0
 umulh x12, x7, x0
 mul x22, x5, x0
 adds x9, x9, x22
 mul x22, x6, x0
 adcs x10, x10, x22
 mul x22, x7, x0
 adcs x11, x11, x22
 mul x22, x7, x1
 adcs x12, x12, x22
 adc x13, xzr, xzr
 mul x22, x4, x1
 adds x9, x9, x22
 mul x22, x5, x1
 adcs x10, x10, x22
 mul x22, x6, x1
 adcs x11, x11, x22
 umulh x22, x6, x1
 adcs x12, x12, x22
 umulh x22, x7, x1
 adc x13, x13, x22
 umulh x22, x4, x1
 adds x10, x10, x22
 umulh x22, x5, x1
 adcs x11, x11, x22
 mul x22, x6, x2
 adcs x12, x12, x22
 mul x22, x7, x2
 adcs x13, x13, x22
 adc x14, xzr, xzr
 mul x22, x4, x2
 adds x10, x10, x22
 mul x22, x5, x2
 adcs x11, x11, x22
 umulh x22, x5, x2
 adcs x12, x12, x22
 umulh x22, x6, x2
 adcs x13, x13, x22
 umulh x22, x7, x2
 adc x14, x14, x22
 umulh x22, x4, x2
 adds x11, x11, x22
 mul x22, x5, x3
 adcs x12, x12, x22
 mul x22, x6, x3
 adcs x13, x13, x22
 mul x22, x7, x3
 adcs x14, x14, x22
 adc x15, xzr, xzr
 mul x22, x4, x3
 adds x11, x11, x22
 umulh x22, x4, x3
 adcs x12, x12, x22
 umulh x22, x5, x3
 adcs x13, x13, x22
 umulh x22, x6, x3
 adcs x14, x14, x22
 umulh x22, x7, x3
 adc x15, x15, x22
 subs x20, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x24, x8, x9
 adcs x25, x9, x10
 adcs x26, x10, xzr
 adc x27, xzr, xzr
 adds x11, x11, x20
 extr x21, x11, x10, #32
 lsr x20, x11, #32
 adcs x24, x24, x21
 adcs x25, x25, x20
 adcs x26, x26, x11
 adc x27, x27, x11
 cmp x8, x8, lsl #32
 sbcs x24, x24, x0
 sbcs x25, x25, x1
 sbcs x26, x26, x21
 sbc x27, x27, x20
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fon_pa_ok_0
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_pa_ok_0:
 add x19, x19, #512
 add x28, x28, #192
L_fon_i1:
 stp x24, x25, [x28, #0]
 stp x26, x27, [x28, #16]
 ld64b x0, [x19]
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ldr x0, [x19, #120]
 adds x20, x20, x5
 adcs x21, x21, x6
 adcs x22, x22, x7
 adcs x23, x23, x0
 adc x24, x24, xzr
 add x12, x30, x24, lsl #6
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 b.cc L_fon_v01_ok_1
 adds x20, x20, #1
 sbcs x21, x21, x16
 sbcs x22, x22, xzr
 sbc x23, x23, x17
L_fon_v01_ok_1:
 sub x12, x30, #128
 ld64b x0, [x12]
 adds x0, x20, x0
 adcs x1, x21, x1
 adcs x2, x22, x2
 adcs x3, x23, x3
 b.cc L_fon_uc1_ok_1
 adds x0, x0, #1
 sbcs x1, x1, x16
 sbcs x2, x2, xzr
 sbc x3, x3, x17
L_fon_uc1_ok_1:
 adds x4, x20, x4
 adcs x5, x21, x5
 adcs x6, x22, x6
 adcs x7, x23, x7
 b.cc L_fon_uc3_ok_1
 adds x4, x4, #1
 sbcs x5, x5, x16
 sbcs x6, x6, xzr
 sbc x7, x7, x17
L_fon_uc3_ok_1:
 add x8, x28, #128
 st64b x0, [x8]
 mul x5, x20, x21
 umulh x6, x20, x21
 umulh x7, x20, x22
 umulh x8, x20, x23
 umulh x9, x21, x23
 umulh x10, x22, x23
 mul x12, x21, x22
 umulh x13, x21, x22
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x20, x22
 adds x6, x6, x12
 mul x12, x20, x23
 adcs x7, x7, x12
 mul x12, x21, x23
 adcs x8, x8, x12
 mul x12, x22, x23
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x20, x20
 umulh x12, x20, x20
 mul x13, x21, x21
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x21, x21
 mul x13, x22, x22
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x22, x22
 mul x13, x23, x23
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x23, x23
 adc x11, x11, x12
 subs x15, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x15
 extr x14, x7, x6, #32
 lsr x15, x7, #32
 adcs x2, x2, x14
 adcs x3, x3, x15
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x14
 sbc x13, x13, x15
 adds x8, x2, x8
 adcs x9, x3, x9
 adcs x10, x12, x10
 adcs x11, x13, x11
 cset x12, cs
 add x12, x30, x12, lsl #6
 ld64b x0, [x12]
 subs x24, x4, x8
 sbcs x25, x5, x9
 sbcs x26, x6, x10
 sbcs x27, x7, x11
 b.cs L_fon_q01_ok_1
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adcs x27, x27, x17
 b.cs L_fon_q01_ok_1
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adc x27, x27, x17
L_fon_q01_ok_1:
 stp x24, x25, [x28, #32]
 stp x26, x27, [x28, #48]
 ld64b x0, [x29]
 bfi x0, x20, #6, #52
 ld64b x8, [x0]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, xzr, xzr
 extr x6, x21, x20, #52
 bfi x1, x6, #6, #51
 ld64b x8, [x1]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x22, x21, #39
 bfi x2, x6, #6, #51
 ld64b x8, [x2]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x23, x22, #26
 bfi x3, x6, #6, #51
 ld64b x8, [x3]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 bic x4, x4, x23, lsr #7
 ld64b x8, [x4]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 add x6, x30, x7, lsl #6
 ld64b x8, [x6]
 adds x24, x24, x8
 adcs x25, x25, x9
 adcs x26, x26, x10
 adcs x27, x27, x11
 b.cc L_fon_q23_ok_1
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_q23_ok_1:
 stp x24, x25, [x28, #96]
 stp x26, x27, [x28, #112]
 ldp x0, x1, [x28, #64]
 ldp x2, x3, [x28, #80]
 mul x4, x24, x0
 umulh x5, x24, x0
 umulh x6, x25, x0
 umulh x7, x26, x0
 umulh x8, x27, x0
 mul x22, x25, x0
 adds x5, x5, x22
 mul x22, x26, x0
 adcs x6, x6, x22
 mul x22, x27, x0
 adcs x7, x7, x22
 mul x22, x27, x1
 adcs x8, x8, x22
 adc x9, xzr, xzr
 mul x22, x24, x1
 adds x5, x5, x22
 mul x22, x25, x1
 adcs x6, x6, x22
 mul x22, x26, x1
 adcs x7, x7, x22
 umulh x22, x26, x1
 adcs x8, x8, x22
 umulh x22, x27, x1
 adc x9, x9, x22
 umulh x22, x24, x1
 adds x6, x6, x22
 umulh x22, x25, x1
 adcs x7, x7, x22
 mul x22, x26, x2
 adcs x8, x8, x22
 mul x22, x27, x2
 adcs x9, x9, x22
 adc x10, xzr, xzr
 mul x22, x24, x2
 adds x6, x6, x22
 mul x22, x25, x2
 adcs x7, x7, x22
 umulh x22, x25, x2
 adcs x8, x8, x22
 umulh x22, x26, x2
 adcs x9, x9, x22
 umulh x22, x27, x2
 adc x10, x10, x22
 umulh x22, x24, x2
 adds x7, x7, x22
 mul x22, x25, x3
 adcs x8, x8, x22
 mul x22, x26, x3
 adcs x9, x9, x22
 mul x22, x27, x3
 adcs x10, x10, x22
 adc x11, xzr, xzr
 mul x22, x24, x3
 adds x7, x7, x22
 umulh x22, x24, x3
 adcs x8, x8, x22
 umulh x22, x25, x3
 adcs x9, x9, x22
 umulh x22, x26, x3
 adcs x10, x10, x22
 umulh x22, x27, x3
 adc x11, x11, x22
 subs x20, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x20
 extr x21, x7, x6, #32
 lsr x20, x7, #32
 adcs x12, x12, x21
 adcs x13, x13, x20
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x21
 sbc x15, x15, x20
 adds x12, x12, x8
 adcs x13, x13, x9
 adcs x14, x14, x10
 adcs x15, x15, x11
 b.cc L_fon_pb_ok_1
 adds x12, x12, #1
 sbcs x13, x13, x16
 sbcs x14, x14, xzr
 sbc x15, x15, x17
L_fon_pb_ok_1:
 stp x12, x13, [x28, #256]
 stp x14, x15, [x28, #272]
 ld64b x0, [x28]
 mul x8, x4, x0
 umulh x9, x4, x0
 umulh x10, x5, x0
 umulh x11, x6, x0
 umulh x12, x7, x0
 mul x22, x5, x0
 adds x9, x9, x22
 mul x22, x6, x0
 adcs x10, x10, x22
 mul x22, x7, x0
 adcs x11, x11, x22
 mul x22, x7, x1
 adcs x12, x12, x22
 adc x13, xzr, xzr
 mul x22, x4, x1
 adds x9, x9, x22
 mul x22, x5, x1
 adcs x10, x10, x22
 mul x22, x6, x1
 adcs x11, x11, x22
 umulh x22, x6, x1
 adcs x12, x12, x22
 umulh x22, x7, x1
 adc x13, x13, x22
 umulh x22, x4, x1
 adds x10, x10, x22
 umulh x22, x5, x1
 adcs x11, x11, x22
 mul x22, x6, x2
 adcs x12, x12, x22
 mul x22, x7, x2
 adcs x13, x13, x22
 adc x14, xzr, xzr
 mul x22, x4, x2
 adds x10, x10, x22
 mul x22, x5, x2
 adcs x11, x11, x22
 umulh x22, x5, x2
 adcs x12, x12, x22
 umulh x22, x6, x2
 adcs x13, x13, x22
 umulh x22, x7, x2
 adc x14, x14, x22
 umulh x22, x4, x2
 adds x11, x11, x22
 mul x22, x5, x3
 adcs x12, x12, x22
 mul x22, x6, x3
 adcs x13, x13, x22
 mul x22, x7, x3
 adcs x14, x14, x22
 adc x15, xzr, xzr
 mul x22, x4, x3
 adds x11, x11, x22
 umulh x22, x4, x3
 adcs x12, x12, x22
 umulh x22, x5, x3
 adcs x13, x13, x22
 umulh x22, x6, x3
 adcs x14, x14, x22
 umulh x22, x7, x3
 adc x15, x15, x22
 subs x20, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x24, x8, x9
 adcs x25, x9, x10
 adcs x26, x10, xzr
 adc x27, xzr, xzr
 adds x11, x11, x20
 extr x21, x11, x10, #32
 lsr x20, x11, #32
 adcs x24, x24, x21
 adcs x25, x25, x20
 adcs x26, x26, x11
 adc x27, x27, x11
 cmp x8, x8, lsl #32
 sbcs x24, x24, x0
 sbcs x25, x25, x1
 sbcs x26, x26, x21
 sbc x27, x27, x20
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fon_pa_ok_1
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_pa_ok_1:
 add x19, x19, #512
 add x28, x28, #192
L_fon_i2:
 stp x24, x25, [x28, #0]
 stp x26, x27, [x28, #16]
 ld64b x0, [x19]
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ldr x0, [x19, #120]
 adds x20, x20, x5
 adcs x21, x21, x6
 adcs x22, x22, x7
 adcs x23, x23, x0
 adc x24, x24, xzr
 add x12, x30, x24, lsl #6
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 b.cc L_fon_v01_ok_2
 adds x20, x20, #1
 sbcs x21, x21, x16
 sbcs x22, x22, xzr
 sbc x23, x23, x17
L_fon_v01_ok_2:
 sub x12, x30, #128
 ld64b x0, [x12]
 adds x0, x20, x0
 adcs x1, x21, x1
 adcs x2, x22, x2
 adcs x3, x23, x3
 b.cc L_fon_uc1_ok_2
 adds x0, x0, #1
 sbcs x1, x1, x16
 sbcs x2, x2, xzr
 sbc x3, x3, x17
L_fon_uc1_ok_2:
 adds x4, x20, x4
 adcs x5, x21, x5
 adcs x6, x22, x6
 adcs x7, x23, x7
 b.cc L_fon_uc3_ok_2
 adds x4, x4, #1
 sbcs x5, x5, x16
 sbcs x6, x6, xzr
 sbc x7, x7, x17
L_fon_uc3_ok_2:
 add x8, x28, #128
 st64b x0, [x8]
 mul x5, x20, x21
 umulh x6, x20, x21
 umulh x7, x20, x22
 umulh x8, x20, x23
 umulh x9, x21, x23
 umulh x10, x22, x23
 mul x12, x21, x22
 umulh x13, x21, x22
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x20, x22
 adds x6, x6, x12
 mul x12, x20, x23
 adcs x7, x7, x12
 mul x12, x21, x23
 adcs x8, x8, x12
 mul x12, x22, x23
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x20, x20
 umulh x12, x20, x20
 mul x13, x21, x21
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x21, x21
 mul x13, x22, x22
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x22, x22
 mul x13, x23, x23
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x23, x23
 adc x11, x11, x12
 subs x15, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x15
 extr x14, x7, x6, #32
 lsr x15, x7, #32
 adcs x2, x2, x14
 adcs x3, x3, x15
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x14
 sbc x13, x13, x15
 adds x8, x2, x8
 adcs x9, x3, x9
 adcs x10, x12, x10
 adcs x11, x13, x11
 cset x12, cs
 add x12, x30, x12, lsl #6
 ld64b x0, [x12]
 subs x24, x4, x8
 sbcs x25, x5, x9
 sbcs x26, x6, x10
 sbcs x27, x7, x11
 b.cs L_fon_q01_ok_2
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adcs x27, x27, x17
 b.cs L_fon_q01_ok_2
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adc x27, x27, x17
L_fon_q01_ok_2:
 stp x24, x25, [x28, #32]
 stp x26, x27, [x28, #48]
 ld64b x0, [x29]
 bfi x0, x20, #6, #52
 ld64b x8, [x0]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, xzr, xzr
 extr x6, x21, x20, #52
 bfi x1, x6, #6, #51
 ld64b x8, [x1]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x22, x21, #39
 bfi x2, x6, #6, #51
 ld64b x8, [x2]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x23, x22, #26
 bfi x3, x6, #6, #51
 ld64b x8, [x3]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 bic x4, x4, x23, lsr #7
 ld64b x8, [x4]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 add x6, x30, x7, lsl #6
 ld64b x8, [x6]
 adds x24, x24, x8
 adcs x25, x25, x9
 adcs x26, x26, x10
 adcs x27, x27, x11
 b.cc L_fon_q23_ok_2
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_q23_ok_2:
 stp x24, x25, [x28, #96]
 stp x26, x27, [x28, #112]
 ldp x0, x1, [x28, #64]
 ldp x2, x3, [x28, #80]
 mul x4, x24, x0
 umulh x5, x24, x0
 umulh x6, x25, x0
 umulh x7, x26, x0
 umulh x8, x27, x0
 mul x22, x25, x0
 adds x5, x5, x22
 mul x22, x26, x0
 adcs x6, x6, x22
 mul x22, x27, x0
 adcs x7, x7, x22
 mul x22, x27, x1
 adcs x8, x8, x22
 adc x9, xzr, xzr
 mul x22, x24, x1
 adds x5, x5, x22
 mul x22, x25, x1
 adcs x6, x6, x22
 mul x22, x26, x1
 adcs x7, x7, x22
 umulh x22, x26, x1
 adcs x8, x8, x22
 umulh x22, x27, x1
 adc x9, x9, x22
 umulh x22, x24, x1
 adds x6, x6, x22
 umulh x22, x25, x1
 adcs x7, x7, x22
 mul x22, x26, x2
 adcs x8, x8, x22
 mul x22, x27, x2
 adcs x9, x9, x22
 adc x10, xzr, xzr
 mul x22, x24, x2
 adds x6, x6, x22
 mul x22, x25, x2
 adcs x7, x7, x22
 umulh x22, x25, x2
 adcs x8, x8, x22
 umulh x22, x26, x2
 adcs x9, x9, x22
 umulh x22, x27, x2
 adc x10, x10, x22
 umulh x22, x24, x2
 adds x7, x7, x22
 mul x22, x25, x3
 adcs x8, x8, x22
 mul x22, x26, x3
 adcs x9, x9, x22
 mul x22, x27, x3
 adcs x10, x10, x22
 adc x11, xzr, xzr
 mul x22, x24, x3
 adds x7, x7, x22
 umulh x22, x24, x3
 adcs x8, x8, x22
 umulh x22, x25, x3
 adcs x9, x9, x22
 umulh x22, x26, x3
 adcs x10, x10, x22
 umulh x22, x27, x3
 adc x11, x11, x22
 subs x20, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x20
 extr x21, x7, x6, #32
 lsr x20, x7, #32
 adcs x12, x12, x21
 adcs x13, x13, x20
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x21
 sbc x15, x15, x20
 adds x12, x12, x8
 adcs x13, x13, x9
 adcs x14, x14, x10
 adcs x15, x15, x11
 b.cc L_fon_pb_ok_2
 adds x12, x12, #1
 sbcs x13, x13, x16
 sbcs x14, x14, xzr
 sbc x15, x15, x17
L_fon_pb_ok_2:
 stp x12, x13, [x28, #256]
 stp x14, x15, [x28, #272]
 ld64b x0, [x28]
 mul x8, x4, x0
 umulh x9, x4, x0
 umulh x10, x5, x0
 umulh x11, x6, x0
 umulh x12, x7, x0
 mul x22, x5, x0
 adds x9, x9, x22
 mul x22, x6, x0
 adcs x10, x10, x22
 mul x22, x7, x0
 adcs x11, x11, x22
 mul x22, x7, x1
 adcs x12, x12, x22
 adc x13, xzr, xzr
 mul x22, x4, x1
 adds x9, x9, x22
 mul x22, x5, x1
 adcs x10, x10, x22
 mul x22, x6, x1
 adcs x11, x11, x22
 umulh x22, x6, x1
 adcs x12, x12, x22
 umulh x22, x7, x1
 adc x13, x13, x22
 umulh x22, x4, x1
 adds x10, x10, x22
 umulh x22, x5, x1
 adcs x11, x11, x22
 mul x22, x6, x2
 adcs x12, x12, x22
 mul x22, x7, x2
 adcs x13, x13, x22
 adc x14, xzr, xzr
 mul x22, x4, x2
 adds x10, x10, x22
 mul x22, x5, x2
 adcs x11, x11, x22
 umulh x22, x5, x2
 adcs x12, x12, x22
 umulh x22, x6, x2
 adcs x13, x13, x22
 umulh x22, x7, x2
 adc x14, x14, x22
 umulh x22, x4, x2
 adds x11, x11, x22
 mul x22, x5, x3
 adcs x12, x12, x22
 mul x22, x6, x3
 adcs x13, x13, x22
 mul x22, x7, x3
 adcs x14, x14, x22
 adc x15, xzr, xzr
 mul x22, x4, x3
 adds x11, x11, x22
 umulh x22, x4, x3
 adcs x12, x12, x22
 umulh x22, x5, x3
 adcs x13, x13, x22
 umulh x22, x6, x3
 adcs x14, x14, x22
 umulh x22, x7, x3
 adc x15, x15, x22
 subs x20, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x24, x8, x9
 adcs x25, x9, x10
 adcs x26, x10, xzr
 adc x27, xzr, xzr
 adds x11, x11, x20
 extr x21, x11, x10, #32
 lsr x20, x11, #32
 adcs x24, x24, x21
 adcs x25, x25, x20
 adcs x26, x26, x11
 adc x27, x27, x11
 cmp x8, x8, lsl #32
 sbcs x24, x24, x0
 sbcs x25, x25, x1
 sbcs x26, x26, x21
 sbc x27, x27, x20
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fon_pa_ok_2
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_pa_ok_2:
 add x19, x19, #512
 add x28, x28, #192
L_fon_i3:
 stp x24, x25, [x28, #0]
 stp x26, x27, [x28, #16]
 ld64b x0, [x19]
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ldr x0, [x19, #120]
 adds x20, x20, x5
 adcs x21, x21, x6
 adcs x22, x22, x7
 adcs x23, x23, x0
 adc x24, x24, xzr
 add x12, x30, x24, lsl #6
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 b.cc L_fon_v01_ok_3
 adds x20, x20, #1
 sbcs x21, x21, x16
 sbcs x22, x22, xzr
 sbc x23, x23, x17
L_fon_v01_ok_3:
 sub x12, x30, #128
 ld64b x0, [x12]
 adds x0, x20, x0
 adcs x1, x21, x1
 adcs x2, x22, x2
 adcs x3, x23, x3
 b.cc L_fon_uc1_ok_3
 adds x0, x0, #1
 sbcs x1, x1, x16
 sbcs x2, x2, xzr
 sbc x3, x3, x17
L_fon_uc1_ok_3:
 adds x4, x20, x4
 adcs x5, x21, x5
 adcs x6, x22, x6
 adcs x7, x23, x7
 b.cc L_fon_uc3_ok_3
 adds x4, x4, #1
 sbcs x5, x5, x16
 sbcs x6, x6, xzr
 sbc x7, x7, x17
L_fon_uc3_ok_3:
 add x8, x28, #128
 st64b x0, [x8]
 mul x5, x20, x21
 umulh x6, x20, x21
 umulh x7, x20, x22
 umulh x8, x20, x23
 umulh x9, x21, x23
 umulh x10, x22, x23
 mul x12, x21, x22
 umulh x13, x21, x22
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x20, x22
 adds x6, x6, x12
 mul x12, x20, x23
 adcs x7, x7, x12
 mul x12, x21, x23
 adcs x8, x8, x12
 mul x12, x22, x23
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x20, x20
 umulh x12, x20, x20
 mul x13, x21, x21
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x21, x21
 mul x13, x22, x22
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x22, x22
 mul x13, x23, x23
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x23, x23
 adc x11, x11, x12
 subs x15, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x15
 extr x14, x7, x6, #32
 lsr x15, x7, #32
 adcs x2, x2, x14
 adcs x3, x3, x15
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x14
 sbc x13, x13, x15
 adds x8, x2, x8
 adcs x9, x3, x9
 adcs x10, x12, x10
 adcs x11, x13, x11
 cset x12, cs
 add x12, x30, x12, lsl #6
 ld64b x0, [x12]
 subs x24, x4, x8
 sbcs x25, x5, x9
 sbcs x26, x6, x10
 sbcs x27, x7, x11
 b.cs L_fon_q01_ok_3
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adcs x27, x27, x17
 b.cs L_fon_q01_ok_3
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adc x27, x27, x17
L_fon_q01_ok_3:
 stp x24, x25, [x28, #32]
 stp x26, x27, [x28, #48]
 ld64b x0, [x29]
 bfi x0, x20, #6, #52
 ld64b x8, [x0]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, xzr, xzr
 extr x6, x21, x20, #52
 bfi x1, x6, #6, #51
 ld64b x8, [x1]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x22, x21, #39
 bfi x2, x6, #6, #51
 ld64b x8, [x2]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x23, x22, #26
 bfi x3, x6, #6, #51
 ld64b x8, [x3]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 bic x4, x4, x23, lsr #7
 ld64b x8, [x4]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 add x6, x30, x7, lsl #6
 ld64b x8, [x6]
 adds x24, x24, x8
 adcs x25, x25, x9
 adcs x26, x26, x10
 adcs x27, x27, x11
 b.cc L_fon_q23_ok_3
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_q23_ok_3:
 stp x24, x25, [x28, #96]
 stp x26, x27, [x28, #112]
 ldp x0, x1, [x28, #64]
 ldp x2, x3, [x28, #80]
 mul x4, x24, x0
 umulh x5, x24, x0
 umulh x6, x25, x0
 umulh x7, x26, x0
 umulh x8, x27, x0
 mul x22, x25, x0
 adds x5, x5, x22
 mul x22, x26, x0
 adcs x6, x6, x22
 mul x22, x27, x0
 adcs x7, x7, x22
 mul x22, x27, x1
 adcs x8, x8, x22
 adc x9, xzr, xzr
 mul x22, x24, x1
 adds x5, x5, x22
 mul x22, x25, x1
 adcs x6, x6, x22
 mul x22, x26, x1
 adcs x7, x7, x22
 umulh x22, x26, x1
 adcs x8, x8, x22
 umulh x22, x27, x1
 adc x9, x9, x22
 umulh x22, x24, x1
 adds x6, x6, x22
 umulh x22, x25, x1
 adcs x7, x7, x22
 mul x22, x26, x2
 adcs x8, x8, x22
 mul x22, x27, x2
 adcs x9, x9, x22
 adc x10, xzr, xzr
 mul x22, x24, x2
 adds x6, x6, x22
 mul x22, x25, x2
 adcs x7, x7, x22
 umulh x22, x25, x2
 adcs x8, x8, x22
 umulh x22, x26, x2
 adcs x9, x9, x22
 umulh x22, x27, x2
 adc x10, x10, x22
 umulh x22, x24, x2
 adds x7, x7, x22
 mul x22, x25, x3
 adcs x8, x8, x22
 mul x22, x26, x3
 adcs x9, x9, x22
 mul x22, x27, x3
 adcs x10, x10, x22
 adc x11, xzr, xzr
 mul x22, x24, x3
 adds x7, x7, x22
 umulh x22, x24, x3
 adcs x8, x8, x22
 umulh x22, x25, x3
 adcs x9, x9, x22
 umulh x22, x26, x3
 adcs x10, x10, x22
 umulh x22, x27, x3
 adc x11, x11, x22
 subs x20, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x20
 extr x21, x7, x6, #32
 lsr x20, x7, #32
 adcs x12, x12, x21
 adcs x13, x13, x20
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x21
 sbc x15, x15, x20
 adds x12, x12, x8
 adcs x13, x13, x9
 adcs x14, x14, x10
 adcs x15, x15, x11
 b.cc L_fon_pb_ok_3
 adds x12, x12, #1
 sbcs x13, x13, x16
 sbcs x14, x14, xzr
 sbc x15, x15, x17
L_fon_pb_ok_3:
 stp x12, x13, [x28, #256]
 stp x14, x15, [x28, #272]
 ld64b x0, [x28]
 mul x8, x4, x0
 umulh x9, x4, x0
 umulh x10, x5, x0
 umulh x11, x6, x0
 umulh x12, x7, x0
 mul x22, x5, x0
 adds x9, x9, x22
 mul x22, x6, x0
 adcs x10, x10, x22
 mul x22, x7, x0
 adcs x11, x11, x22
 mul x22, x7, x1
 adcs x12, x12, x22
 adc x13, xzr, xzr
 mul x22, x4, x1
 adds x9, x9, x22
 mul x22, x5, x1
 adcs x10, x10, x22
 mul x22, x6, x1
 adcs x11, x11, x22
 umulh x22, x6, x1
 adcs x12, x12, x22
 umulh x22, x7, x1
 adc x13, x13, x22
 umulh x22, x4, x1
 adds x10, x10, x22
 umulh x22, x5, x1
 adcs x11, x11, x22
 mul x22, x6, x2
 adcs x12, x12, x22
 mul x22, x7, x2
 adcs x13, x13, x22
 adc x14, xzr, xzr
 mul x22, x4, x2
 adds x10, x10, x22
 mul x22, x5, x2
 adcs x11, x11, x22
 umulh x22, x5, x2
 adcs x12, x12, x22
 umulh x22, x6, x2
 adcs x13, x13, x22
 umulh x22, x7, x2
 adc x14, x14, x22
 umulh x22, x4, x2
 adds x11, x11, x22
 mul x22, x5, x3
 adcs x12, x12, x22
 mul x22, x6, x3
 adcs x13, x13, x22
 mul x22, x7, x3
 adcs x14, x14, x22
 adc x15, xzr, xzr
 mul x22, x4, x3
 adds x11, x11, x22
 umulh x22, x4, x3
 adcs x12, x12, x22
 umulh x22, x5, x3
 adcs x13, x13, x22
 umulh x22, x6, x3
 adcs x14, x14, x22
 umulh x22, x7, x3
 adc x15, x15, x22
 subs x20, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x24, x8, x9
 adcs x25, x9, x10
 adcs x26, x10, xzr
 adc x27, xzr, xzr
 adds x11, x11, x20
 extr x21, x11, x10, #32
 lsr x20, x11, #32
 adcs x24, x24, x21
 adcs x25, x25, x20
 adcs x26, x26, x11
 adc x27, x27, x11
 cmp x8, x8, lsl #32
 sbcs x24, x24, x0
 sbcs x25, x25, x1
 sbcs x26, x26, x21
 sbc x27, x27, x20
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fon_pa_ok_3
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_pa_ok_3:
 add x19, x19, #512
 add x28, x28, #192
L_fon_i4:
 stp x24, x25, [x28, #0]
 stp x26, x27, [x28, #16]
 ld64b x0, [x19]
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ldr x0, [x19, #120]
 adds x20, x20, x5
 adcs x21, x21, x6
 adcs x22, x22, x7
 adcs x23, x23, x0
 adc x24, x24, xzr
 add x12, x30, x24, lsl #6
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 b.cc L_fon_v01_ok_4
 adds x20, x20, #1
 sbcs x21, x21, x16
 sbcs x22, x22, xzr
 sbc x23, x23, x17
L_fon_v01_ok_4:
 sub x12, x30, #128
 ld64b x0, [x12]
 adds x0, x20, x0
 adcs x1, x21, x1
 adcs x2, x22, x2
 adcs x3, x23, x3
 b.cc L_fon_uc1_ok_4
 adds x0, x0, #1
 sbcs x1, x1, x16
 sbcs x2, x2, xzr
 sbc x3, x3, x17
L_fon_uc1_ok_4:
 adds x4, x20, x4
 adcs x5, x21, x5
 adcs x6, x22, x6
 adcs x7, x23, x7
 b.cc L_fon_uc3_ok_4
 adds x4, x4, #1
 sbcs x5, x5, x16
 sbcs x6, x6, xzr
 sbc x7, x7, x17
L_fon_uc3_ok_4:
 add x8, x28, #128
 st64b x0, [x8]
 mul x5, x20, x21
 umulh x6, x20, x21
 umulh x7, x20, x22
 umulh x8, x20, x23
 umulh x9, x21, x23
 umulh x10, x22, x23
 mul x12, x21, x22
 umulh x13, x21, x22
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x20, x22
 adds x6, x6, x12
 mul x12, x20, x23
 adcs x7, x7, x12
 mul x12, x21, x23
 adcs x8, x8, x12
 mul x12, x22, x23
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x20, x20
 umulh x12, x20, x20
 mul x13, x21, x21
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x21, x21
 mul x13, x22, x22
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x22, x22
 mul x13, x23, x23
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x23, x23
 adc x11, x11, x12
 subs x15, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x15
 extr x14, x7, x6, #32
 lsr x15, x7, #32
 adcs x2, x2, x14
 adcs x3, x3, x15
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x14
 sbc x13, x13, x15
 adds x8, x2, x8
 adcs x9, x3, x9
 adcs x10, x12, x10
 adcs x11, x13, x11
 cset x12, cs
 add x12, x30, x12, lsl #6
 ld64b x0, [x12]
 subs x24, x4, x8
 sbcs x25, x5, x9
 sbcs x26, x6, x10
 sbcs x27, x7, x11
 b.cs L_fon_q01_ok_4
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adcs x27, x27, x17
 b.cs L_fon_q01_ok_4
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adc x27, x27, x17
L_fon_q01_ok_4:
 stp x24, x25, [x28, #32]
 stp x26, x27, [x28, #48]
 ld64b x0, [x29]
 bfi x0, x20, #6, #52
 ld64b x8, [x0]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, xzr, xzr
 extr x6, x21, x20, #52
 bfi x1, x6, #6, #51
 ld64b x8, [x1]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x22, x21, #39
 bfi x2, x6, #6, #51
 ld64b x8, [x2]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x23, x22, #26
 bfi x3, x6, #6, #51
 ld64b x8, [x3]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 bic x4, x4, x23, lsr #7
 ld64b x8, [x4]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 add x6, x30, x7, lsl #6
 ld64b x8, [x6]
 adds x24, x24, x8
 adcs x25, x25, x9
 adcs x26, x26, x10
 adcs x27, x27, x11
 b.cc L_fon_q23_ok_4
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_q23_ok_4:
 stp x24, x25, [x28, #96]
 stp x26, x27, [x28, #112]
 ldp x0, x1, [x28, #64]
 ldp x2, x3, [x28, #80]
 mul x4, x24, x0
 umulh x5, x24, x0
 umulh x6, x25, x0
 umulh x7, x26, x0
 umulh x8, x27, x0
 mul x22, x25, x0
 adds x5, x5, x22
 mul x22, x26, x0
 adcs x6, x6, x22
 mul x22, x27, x0
 adcs x7, x7, x22
 mul x22, x27, x1
 adcs x8, x8, x22
 adc x9, xzr, xzr
 mul x22, x24, x1
 adds x5, x5, x22
 mul x22, x25, x1
 adcs x6, x6, x22
 mul x22, x26, x1
 adcs x7, x7, x22
 umulh x22, x26, x1
 adcs x8, x8, x22
 umulh x22, x27, x1
 adc x9, x9, x22
 umulh x22, x24, x1
 adds x6, x6, x22
 umulh x22, x25, x1
 adcs x7, x7, x22
 mul x22, x26, x2
 adcs x8, x8, x22
 mul x22, x27, x2
 adcs x9, x9, x22
 adc x10, xzr, xzr
 mul x22, x24, x2
 adds x6, x6, x22
 mul x22, x25, x2
 adcs x7, x7, x22
 umulh x22, x25, x2
 adcs x8, x8, x22
 umulh x22, x26, x2
 adcs x9, x9, x22
 umulh x22, x27, x2
 adc x10, x10, x22
 umulh x22, x24, x2
 adds x7, x7, x22
 mul x22, x25, x3
 adcs x8, x8, x22
 mul x22, x26, x3
 adcs x9, x9, x22
 mul x22, x27, x3
 adcs x10, x10, x22
 adc x11, xzr, xzr
 mul x22, x24, x3
 adds x7, x7, x22
 umulh x22, x24, x3
 adcs x8, x8, x22
 umulh x22, x25, x3
 adcs x9, x9, x22
 umulh x22, x26, x3
 adcs x10, x10, x22
 umulh x22, x27, x3
 adc x11, x11, x22
 subs x20, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x20
 extr x21, x7, x6, #32
 lsr x20, x7, #32
 adcs x12, x12, x21
 adcs x13, x13, x20
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x21
 sbc x15, x15, x20
 adds x12, x12, x8
 adcs x13, x13, x9
 adcs x14, x14, x10
 adcs x15, x15, x11
 b.cc L_fon_pb_ok_4
 adds x12, x12, #1
 sbcs x13, x13, x16
 sbcs x14, x14, xzr
 sbc x15, x15, x17
L_fon_pb_ok_4:
 stp x12, x13, [x28, #256]
 stp x14, x15, [x28, #272]
 ld64b x0, [x28]
 mul x8, x4, x0
 umulh x9, x4, x0
 umulh x10, x5, x0
 umulh x11, x6, x0
 umulh x12, x7, x0
 mul x22, x5, x0
 adds x9, x9, x22
 mul x22, x6, x0
 adcs x10, x10, x22
 mul x22, x7, x0
 adcs x11, x11, x22
 mul x22, x7, x1
 adcs x12, x12, x22
 adc x13, xzr, xzr
 mul x22, x4, x1
 adds x9, x9, x22
 mul x22, x5, x1
 adcs x10, x10, x22
 mul x22, x6, x1
 adcs x11, x11, x22
 umulh x22, x6, x1
 adcs x12, x12, x22
 umulh x22, x7, x1
 adc x13, x13, x22
 umulh x22, x4, x1
 adds x10, x10, x22
 umulh x22, x5, x1
 adcs x11, x11, x22
 mul x22, x6, x2
 adcs x12, x12, x22
 mul x22, x7, x2
 adcs x13, x13, x22
 adc x14, xzr, xzr
 mul x22, x4, x2
 adds x10, x10, x22
 mul x22, x5, x2
 adcs x11, x11, x22
 umulh x22, x5, x2
 adcs x12, x12, x22
 umulh x22, x6, x2
 adcs x13, x13, x22
 umulh x22, x7, x2
 adc x14, x14, x22
 umulh x22, x4, x2
 adds x11, x11, x22
 mul x22, x5, x3
 adcs x12, x12, x22
 mul x22, x6, x3
 adcs x13, x13, x22
 mul x22, x7, x3
 adcs x14, x14, x22
 adc x15, xzr, xzr
 mul x22, x4, x3
 adds x11, x11, x22
 umulh x22, x4, x3
 adcs x12, x12, x22
 umulh x22, x5, x3
 adcs x13, x13, x22
 umulh x22, x6, x3
 adcs x14, x14, x22
 umulh x22, x7, x3
 adc x15, x15, x22
 subs x20, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x24, x8, x9
 adcs x25, x9, x10
 adcs x26, x10, xzr
 adc x27, xzr, xzr
 adds x11, x11, x20
 extr x21, x11, x10, #32
 lsr x20, x11, #32
 adcs x24, x24, x21
 adcs x25, x25, x20
 adcs x26, x26, x11
 adc x27, x27, x11
 cmp x8, x8, lsl #32
 sbcs x24, x24, x0
 sbcs x25, x25, x1
 sbcs x26, x26, x21
 sbc x27, x27, x20
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fon_pa_ok_4
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_pa_ok_4:
 add x19, x19, #512
 add x28, x28, #192
L_fon_i5:
 stp x24, x25, [x28, #0]
 stp x26, x27, [x28, #16]
 ld64b x0, [x19]
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x24, x24, xzr
 ldr x0, [x19, #120]
 adds x20, x20, x5
 adcs x21, x21, x6
 adcs x22, x22, x7
 adcs x23, x23, x0
 adc x24, x24, xzr
 add x12, x30, x24, lsl #6
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 b.cc L_fon_v01_ok_5
 adds x20, x20, #1
 sbcs x21, x21, x16
 sbcs x22, x22, xzr
 sbc x23, x23, x17
L_fon_v01_ok_5:
 sub x12, x30, #128
 ld64b x0, [x12]
 adds x0, x20, x0
 adcs x1, x21, x1
 adcs x2, x22, x2
 adcs x3, x23, x3
 b.cc L_fon_uc1_ok_5
 adds x0, x0, #1
 sbcs x1, x1, x16
 sbcs x2, x2, xzr
 sbc x3, x3, x17
L_fon_uc1_ok_5:
 adds x4, x20, x4
 adcs x5, x21, x5
 adcs x6, x22, x6
 adcs x7, x23, x7
 b.cc L_fon_uc3_ok_5
 adds x4, x4, #1
 sbcs x5, x5, x16
 sbcs x6, x6, xzr
 sbc x7, x7, x17
L_fon_uc3_ok_5:
 add x8, x28, #128
 st64b x0, [x8]
 mul x5, x20, x21
 umulh x6, x20, x21
 umulh x7, x20, x22
 umulh x8, x20, x23
 umulh x9, x21, x23
 umulh x10, x22, x23
 mul x12, x21, x22
 umulh x13, x21, x22
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x20, x22
 adds x6, x6, x12
 mul x12, x20, x23
 adcs x7, x7, x12
 mul x12, x21, x23
 adcs x8, x8, x12
 mul x12, x22, x23
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x20, x20
 umulh x12, x20, x20
 mul x13, x21, x21
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x21, x21
 mul x13, x22, x22
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x22, x22
 mul x13, x23, x23
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x23, x23
 adc x11, x11, x12
 subs x15, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x15
 extr x14, x7, x6, #32
 lsr x15, x7, #32
 adcs x2, x2, x14
 adcs x3, x3, x15
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x14
 sbc x13, x13, x15
 adds x8, x2, x8
 adcs x9, x3, x9
 adcs x10, x12, x10
 adcs x11, x13, x11
 cset x12, cs
 add x12, x30, x12, lsl #6
 ld64b x0, [x12]
 subs x24, x4, x8
 sbcs x25, x5, x9
 sbcs x26, x6, x10
 sbcs x27, x7, x11
 b.cs L_fon_q01_ok_5
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adcs x27, x27, x17
 b.cs L_fon_q01_ok_5
 subs x24, x24, #1
 adcs x25, x25, x16
 adcs x26, x26, xzr
 adc x27, x27, x17
L_fon_q01_ok_5:
 stp x24, x25, [x28, #32]
 stp x26, x27, [x28, #48]
 ld64b x0, [x29]
 bfi x0, x20, #6, #52
 ld64b x8, [x0]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, xzr, xzr
 extr x6, x21, x20, #52
 bfi x1, x6, #6, #51
 ld64b x8, [x1]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x22, x21, #39
 bfi x2, x6, #6, #51
 ld64b x8, [x2]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 extr x6, x23, x22, #26
 bfi x3, x6, #6, #51
 ld64b x8, [x3]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 bic x4, x4, x23, lsr #7
 ld64b x8, [x4]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x7, x7, xzr
 add x6, x30, x7, lsl #6
 ld64b x8, [x6]
 adds x24, x24, x8
 adcs x25, x25, x9
 adcs x26, x26, x10
 adcs x27, x27, x11
 b.cc L_fon_q23_ok_5
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_q23_ok_5:
 stp x24, x25, [x28, #96]
 stp x26, x27, [x28, #112]
 ldp x0, x1, [x28, #64]
 ldp x2, x3, [x28, #80]
 mul x4, x24, x0
 umulh x5, x24, x0
 umulh x6, x25, x0
 umulh x7, x26, x0
 umulh x8, x27, x0
 mul x22, x25, x0
 adds x5, x5, x22
 mul x22, x26, x0
 adcs x6, x6, x22
 mul x22, x27, x0
 adcs x7, x7, x22
 mul x22, x27, x1
 adcs x8, x8, x22
 adc x9, xzr, xzr
 mul x22, x24, x1
 adds x5, x5, x22
 mul x22, x25, x1
 adcs x6, x6, x22
 mul x22, x26, x1
 adcs x7, x7, x22
 umulh x22, x26, x1
 adcs x8, x8, x22
 umulh x22, x27, x1
 adc x9, x9, x22
 umulh x22, x24, x1
 adds x6, x6, x22
 umulh x22, x25, x1
 adcs x7, x7, x22
 mul x22, x26, x2
 adcs x8, x8, x22
 mul x22, x27, x2
 adcs x9, x9, x22
 adc x10, xzr, xzr
 mul x22, x24, x2
 adds x6, x6, x22
 mul x22, x25, x2
 adcs x7, x7, x22
 umulh x22, x25, x2
 adcs x8, x8, x22
 umulh x22, x26, x2
 adcs x9, x9, x22
 umulh x22, x27, x2
 adc x10, x10, x22
 umulh x22, x24, x2
 adds x7, x7, x22
 mul x22, x25, x3
 adcs x8, x8, x22
 mul x22, x26, x3
 adcs x9, x9, x22
 mul x22, x27, x3
 adcs x10, x10, x22
 adc x11, xzr, xzr
 mul x22, x24, x3
 adds x7, x7, x22
 umulh x22, x24, x3
 adcs x8, x8, x22
 umulh x22, x25, x3
 adcs x9, x9, x22
 umulh x22, x26, x3
 adcs x10, x10, x22
 umulh x22, x27, x3
 adc x11, x11, x22
 subs x20, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x20
 extr x21, x7, x6, #32
 lsr x20, x7, #32
 adcs x12, x12, x21
 adcs x13, x13, x20
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x21
 sbc x15, x15, x20
 adds x12, x12, x8
 adcs x13, x13, x9
 adcs x14, x14, x10
 adcs x15, x15, x11
 b.cc L_fon_pb_ok_5
 adds x12, x12, #1
 sbcs x13, x13, x16
 sbcs x14, x14, xzr
 sbc x15, x15, x17
L_fon_pb_ok_5:
 stp x12, x13, [x28, #256]
 stp x14, x15, [x28, #272]
 ld64b x0, [x28]
 mul x8, x4, x0
 umulh x9, x4, x0
 umulh x10, x5, x0
 umulh x11, x6, x0
 umulh x12, x7, x0
 mul x22, x5, x0
 adds x9, x9, x22
 mul x22, x6, x0
 adcs x10, x10, x22
 mul x22, x7, x0
 adcs x11, x11, x22
 mul x22, x7, x1
 adcs x12, x12, x22
 adc x13, xzr, xzr
 mul x22, x4, x1
 adds x9, x9, x22
 mul x22, x5, x1
 adcs x10, x10, x22
 mul x22, x6, x1
 adcs x11, x11, x22
 umulh x22, x6, x1
 adcs x12, x12, x22
 umulh x22, x7, x1
 adc x13, x13, x22
 umulh x22, x4, x1
 adds x10, x10, x22
 umulh x22, x5, x1
 adcs x11, x11, x22
 mul x22, x6, x2
 adcs x12, x12, x22
 mul x22, x7, x2
 adcs x13, x13, x22
 adc x14, xzr, xzr
 mul x22, x4, x2
 adds x10, x10, x22
 mul x22, x5, x2
 adcs x11, x11, x22
 umulh x22, x5, x2
 adcs x12, x12, x22
 umulh x22, x6, x2
 adcs x13, x13, x22
 umulh x22, x7, x2
 adc x14, x14, x22
 umulh x22, x4, x2
 adds x11, x11, x22
 mul x22, x5, x3
 adcs x12, x12, x22
 mul x22, x6, x3
 adcs x13, x13, x22
 mul x22, x7, x3
 adcs x14, x14, x22
 adc x15, xzr, xzr
 mul x22, x4, x3
 adds x11, x11, x22
 umulh x22, x4, x3
 adcs x12, x12, x22
 umulh x22, x5, x3
 adcs x13, x13, x22
 umulh x22, x6, x3
 adcs x14, x14, x22
 umulh x22, x7, x3
 adc x15, x15, x22
 subs x20, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x24, x8, x9
 adcs x25, x9, x10
 adcs x26, x10, xzr
 adc x27, xzr, xzr
 adds x11, x11, x20
 extr x21, x11, x10, #32
 lsr x20, x11, #32
 adcs x24, x24, x21
 adcs x25, x25, x20
 adcs x26, x26, x11
 adc x27, x27, x11
 cmp x8, x8, lsl #32
 sbcs x24, x24, x0
 sbcs x25, x25, x1
 sbcs x26, x26, x21
 sbc x27, x27, x20
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fon_pa_ok_5
 adds x24, x24, #1
 sbcs x25, x25, x16
 sbcs x26, x26, xzr
 sbc x27, x27, x17
L_fon_pa_ok_5:
 add x19, x19, #512
 add x28, x28, #192
L_fon_loop_chk:
 ldr x8, [sp, #168]
 cmp x19, x8
 b.ne L_fon_i0
L_fon_done:
 ldr x3, [sp, #160]
 stp x24, x25, [x3, #0]
 stp x26, x27, [x3, #16]
 ldp x8, x9, [x28, #64]
 ldp x10, x11, [x28, #80]
 stp x8, x9, [x3, #32]
 stp x10, x11, [x3, #48]
L_fon_zero:
 ldp x29, x30, [sp, #144]
 ldp x27, x28, [sp, #128]
 ldp x25, x26, [sp, #112]
 ldp x23, x24, [sp, #96]
 ldp x21, x22, [sp, #80]
 ldp x19, x20, [sp, #64]
 add sp, sp, #192
 ret
