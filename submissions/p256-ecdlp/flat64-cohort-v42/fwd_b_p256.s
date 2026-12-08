.text
.p2align 2
.globl L_fp_u6
L_fp_u6:
 ld64b x0, [sp]
 add x0, x0, #384
 add x1, x1, #384
 add x2, x2, #384
 add x3, x3, #384
 add x4, x4, #384
 add x5, x5, #384
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, xzr, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x5]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 add x7, x19, x0, lsl #6
 ld64b x8, [x7]
 adds x20, x20, x12
 adcs x21, x21, x13
 adcs x22, x22, x14
 adcs x23, x23, x15
 b.cc L_fp_efA_ok_6
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_efA_ok_6:
 add x7, x19, x1, lsl #6
 ld64b x8, [x7]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fp_efB_ok_6
 adds x24, x24, #1
 sbcs x25, x25, x28
 sbcs x26, x26, xzr
 sbc x27, x27, x30
L_fp_efB_ok_6:
 stp x20, x21, [x29, #32]
 stp x22, x23, [x29, #48]
 ld64b x0, [x29]
 mul x4, x0, x20
 umulh x5, x0, x20
 umulh x6, x1, x20
 umulh x7, x2, x20
 umulh x8, x3, x20
 mul x12, x1, x20
 adds x5, x5, x12
 mul x12, x2, x20
 adcs x6, x6, x12
 mul x12, x3, x20
 adcs x7, x7, x12
 mul x12, x3, x21
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x21
 adds x5, x5, x12
 mul x12, x1, x21
 adcs x6, x6, x12
 mul x12, x2, x21
 adcs x7, x7, x12
 umulh x12, x2, x21
 adcs x8, x8, x12
 umulh x12, x3, x21
 adc x9, x9, x12
 umulh x12, x0, x21
 adds x6, x6, x12
 umulh x12, x1, x21
 adcs x7, x7, x12
 mul x12, x2, x22
 adcs x8, x8, x12
 mul x12, x3, x22
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x22
 adds x6, x6, x12
 mul x12, x1, x22
 adcs x7, x7, x12
 umulh x12, x1, x22
 adcs x8, x8, x12
 umulh x12, x2, x22
 adcs x9, x9, x12
 umulh x12, x3, x22
 adc x10, x10, x12
 umulh x12, x0, x22
 adds x7, x7, x12
 mul x12, x1, x23
 adcs x8, x8, x12
 mul x12, x2, x23
 adcs x9, x9, x12
 mul x12, x3, x23
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x23
 adds x7, x7, x12
 umulh x12, x0, x23
 adcs x8, x8, x12
 umulh x12, x1, x23
 adcs x9, x9, x12
 umulh x12, x2, x23
 adcs x10, x10, x12
 umulh x12, x3, x23
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x20, x2, x8
 adcs x21, x3, x9
 adcs x22, x12, x10
 adcs x23, x13, x11
 b.cc L_fp_mmA_done_6
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_mmA_done_6:
 add x29, x29, #64
 st64b x20, [x29]
 mul x4, x20, x24
 umulh x5, x20, x24
 umulh x6, x21, x24
 umulh x7, x22, x24
 umulh x8, x23, x24
 mul x12, x21, x24
 adds x5, x5, x12
 mul x12, x22, x24
 adcs x6, x6, x12
 mul x12, x23, x24
 adcs x7, x7, x12
 mul x12, x23, x25
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x25
 adds x5, x5, x12
 mul x12, x21, x25
 adcs x6, x6, x12
 mul x12, x22, x25
 adcs x7, x7, x12
 umulh x12, x22, x25
 adcs x8, x8, x12
 umulh x12, x23, x25
 adc x9, x9, x12
 umulh x12, x20, x25
 adds x6, x6, x12
 umulh x12, x21, x25
 adcs x7, x7, x12
 mul x12, x22, x26
 adcs x8, x8, x12
 mul x12, x23, x26
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x26
 adds x6, x6, x12
 mul x12, x21, x26
 adcs x7, x7, x12
 umulh x12, x21, x26
 adcs x8, x8, x12
 umulh x12, x22, x26
 adcs x9, x9, x12
 umulh x12, x23, x26
 adc x10, x10, x12
 umulh x12, x20, x26
 adds x7, x7, x12
 mul x12, x21, x27
 adcs x8, x8, x12
 mul x12, x22, x27
 adcs x9, x9, x12
 mul x12, x23, x27
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x27
 adds x7, x7, x12
 umulh x12, x20, x27
 adcs x8, x8, x12
 umulh x12, x21, x27
 adcs x9, x9, x12
 umulh x12, x22, x27
 adcs x10, x10, x12
 umulh x12, x23, x27
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_fp_mmB_done_6
 adds x4, x4, #1
 sbcs x5, x5, x28
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_6:
 add x29, x29, #64
 st64b x4, [x29]
.globl L_fp_u7
L_fp_u7:
 ld64b x0, [sp]
 add x0, x0, #448
 add x1, x1, #448
 add x2, x2, #448
 add x3, x3, #448
 add x4, x4, #448
 add x5, x5, #448
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, xzr, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x5]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 add x7, x19, x0, lsl #6
 ld64b x8, [x7]
 adds x20, x20, x12
 adcs x21, x21, x13
 adcs x22, x22, x14
 adcs x23, x23, x15
 b.cc L_fp_efA_ok_7
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_efA_ok_7:
 add x7, x19, x1, lsl #6
 ld64b x8, [x7]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fp_efB_ok_7
 adds x24, x24, #1
 sbcs x25, x25, x28
 sbcs x26, x26, xzr
 sbc x27, x27, x30
L_fp_efB_ok_7:
 stp x20, x21, [x29, #32]
 stp x22, x23, [x29, #48]
 ld64b x0, [x29]
 mul x4, x0, x20
 umulh x5, x0, x20
 umulh x6, x1, x20
 umulh x7, x2, x20
 umulh x8, x3, x20
 mul x12, x1, x20
 adds x5, x5, x12
 mul x12, x2, x20
 adcs x6, x6, x12
 mul x12, x3, x20
 adcs x7, x7, x12
 mul x12, x3, x21
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x21
 adds x5, x5, x12
 mul x12, x1, x21
 adcs x6, x6, x12
 mul x12, x2, x21
 adcs x7, x7, x12
 umulh x12, x2, x21
 adcs x8, x8, x12
 umulh x12, x3, x21
 adc x9, x9, x12
 umulh x12, x0, x21
 adds x6, x6, x12
 umulh x12, x1, x21
 adcs x7, x7, x12
 mul x12, x2, x22
 adcs x8, x8, x12
 mul x12, x3, x22
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x22
 adds x6, x6, x12
 mul x12, x1, x22
 adcs x7, x7, x12
 umulh x12, x1, x22
 adcs x8, x8, x12
 umulh x12, x2, x22
 adcs x9, x9, x12
 umulh x12, x3, x22
 adc x10, x10, x12
 umulh x12, x0, x22
 adds x7, x7, x12
 mul x12, x1, x23
 adcs x8, x8, x12
 mul x12, x2, x23
 adcs x9, x9, x12
 mul x12, x3, x23
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x23
 adds x7, x7, x12
 umulh x12, x0, x23
 adcs x8, x8, x12
 umulh x12, x1, x23
 adcs x9, x9, x12
 umulh x12, x2, x23
 adcs x10, x10, x12
 umulh x12, x3, x23
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x20, x2, x8
 adcs x21, x3, x9
 adcs x22, x12, x10
 adcs x23, x13, x11
 b.cc L_fp_mmA_done_7
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_mmA_done_7:
 add x29, x29, #64
 st64b x20, [x29]
 mul x4, x20, x24
 umulh x5, x20, x24
 umulh x6, x21, x24
 umulh x7, x22, x24
 umulh x8, x23, x24
 mul x12, x21, x24
 adds x5, x5, x12
 mul x12, x22, x24
 adcs x6, x6, x12
 mul x12, x23, x24
 adcs x7, x7, x12
 mul x12, x23, x25
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x25
 adds x5, x5, x12
 mul x12, x21, x25
 adcs x6, x6, x12
 mul x12, x22, x25
 adcs x7, x7, x12
 umulh x12, x22, x25
 adcs x8, x8, x12
 umulh x12, x23, x25
 adc x9, x9, x12
 umulh x12, x20, x25
 adds x6, x6, x12
 umulh x12, x21, x25
 adcs x7, x7, x12
 mul x12, x22, x26
 adcs x8, x8, x12
 mul x12, x23, x26
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x26
 adds x6, x6, x12
 mul x12, x21, x26
 adcs x7, x7, x12
 umulh x12, x21, x26
 adcs x8, x8, x12
 umulh x12, x22, x26
 adcs x9, x9, x12
 umulh x12, x23, x26
 adc x10, x10, x12
 umulh x12, x20, x26
 adds x7, x7, x12
 mul x12, x21, x27
 adcs x8, x8, x12
 mul x12, x22, x27
 adcs x9, x9, x12
 mul x12, x23, x27
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x27
 adds x7, x7, x12
 umulh x12, x20, x27
 adcs x8, x8, x12
 umulh x12, x21, x27
 adcs x9, x9, x12
 umulh x12, x22, x27
 adcs x10, x10, x12
 umulh x12, x23, x27
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_fp_mmB_done_7
 adds x4, x4, #1
 sbcs x5, x5, x28
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_7:
 add x29, x29, #64
 st64b x4, [x29]
.globl L_fp_u8
L_fp_u8:
 ld64b x0, [sp]
 add x0, x0, #512
 add x1, x1, #512
 add x2, x2, #512
 add x3, x3, #512
 add x4, x4, #512
 add x5, x5, #512
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, xzr, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x5]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 add x7, x19, x0, lsl #6
 ld64b x8, [x7]
 adds x20, x20, x12
 adcs x21, x21, x13
 adcs x22, x22, x14
 adcs x23, x23, x15
 b.cc L_fp_efA_ok_8
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_efA_ok_8:
 add x7, x19, x1, lsl #6
 ld64b x8, [x7]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fp_efB_ok_8
 adds x24, x24, #1
 sbcs x25, x25, x28
 sbcs x26, x26, xzr
 sbc x27, x27, x30
L_fp_efB_ok_8:
 stp x20, x21, [x29, #32]
 stp x22, x23, [x29, #48]
 ld64b x0, [x29]
 mul x4, x0, x20
 umulh x5, x0, x20
 umulh x6, x1, x20
 umulh x7, x2, x20
 umulh x8, x3, x20
 mul x12, x1, x20
 adds x5, x5, x12
 mul x12, x2, x20
 adcs x6, x6, x12
 mul x12, x3, x20
 adcs x7, x7, x12
 mul x12, x3, x21
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x21
 adds x5, x5, x12
 mul x12, x1, x21
 adcs x6, x6, x12
 mul x12, x2, x21
 adcs x7, x7, x12
 umulh x12, x2, x21
 adcs x8, x8, x12
 umulh x12, x3, x21
 adc x9, x9, x12
 umulh x12, x0, x21
 adds x6, x6, x12
 umulh x12, x1, x21
 adcs x7, x7, x12
 mul x12, x2, x22
 adcs x8, x8, x12
 mul x12, x3, x22
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x22
 adds x6, x6, x12
 mul x12, x1, x22
 adcs x7, x7, x12
 umulh x12, x1, x22
 adcs x8, x8, x12
 umulh x12, x2, x22
 adcs x9, x9, x12
 umulh x12, x3, x22
 adc x10, x10, x12
 umulh x12, x0, x22
 adds x7, x7, x12
 mul x12, x1, x23
 adcs x8, x8, x12
 mul x12, x2, x23
 adcs x9, x9, x12
 mul x12, x3, x23
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x23
 adds x7, x7, x12
 umulh x12, x0, x23
 adcs x8, x8, x12
 umulh x12, x1, x23
 adcs x9, x9, x12
 umulh x12, x2, x23
 adcs x10, x10, x12
 umulh x12, x3, x23
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x20, x2, x8
 adcs x21, x3, x9
 adcs x22, x12, x10
 adcs x23, x13, x11
 b.cc L_fp_mmA_done_8
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_mmA_done_8:
 add x29, x29, #64
 st64b x20, [x29]
 mul x4, x20, x24
 umulh x5, x20, x24
 umulh x6, x21, x24
 umulh x7, x22, x24
 umulh x8, x23, x24
 mul x12, x21, x24
 adds x5, x5, x12
 mul x12, x22, x24
 adcs x6, x6, x12
 mul x12, x23, x24
 adcs x7, x7, x12
 mul x12, x23, x25
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x25
 adds x5, x5, x12
 mul x12, x21, x25
 adcs x6, x6, x12
 mul x12, x22, x25
 adcs x7, x7, x12
 umulh x12, x22, x25
 adcs x8, x8, x12
 umulh x12, x23, x25
 adc x9, x9, x12
 umulh x12, x20, x25
 adds x6, x6, x12
 umulh x12, x21, x25
 adcs x7, x7, x12
 mul x12, x22, x26
 adcs x8, x8, x12
 mul x12, x23, x26
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x26
 adds x6, x6, x12
 mul x12, x21, x26
 adcs x7, x7, x12
 umulh x12, x21, x26
 adcs x8, x8, x12
 umulh x12, x22, x26
 adcs x9, x9, x12
 umulh x12, x23, x26
 adc x10, x10, x12
 umulh x12, x20, x26
 adds x7, x7, x12
 mul x12, x21, x27
 adcs x8, x8, x12
 mul x12, x22, x27
 adcs x9, x9, x12
 mul x12, x23, x27
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x27
 adds x7, x7, x12
 umulh x12, x20, x27
 adcs x8, x8, x12
 umulh x12, x21, x27
 adcs x9, x9, x12
 umulh x12, x22, x27
 adcs x10, x10, x12
 umulh x12, x23, x27
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_fp_mmB_done_8
 adds x4, x4, #1
 sbcs x5, x5, x28
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_8:
 add x29, x29, #64
 st64b x4, [x29]
.globl L_fp_u9
L_fp_u9:
 ld64b x0, [sp]
 add x0, x0, #576
 add x1, x1, #576
 add x2, x2, #576
 add x3, x3, #576
 add x4, x4, #576
 add x5, x5, #576
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, xzr, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x5]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 add x7, x19, x0, lsl #6
 ld64b x8, [x7]
 adds x20, x20, x12
 adcs x21, x21, x13
 adcs x22, x22, x14
 adcs x23, x23, x15
 b.cc L_fp_efA_ok_9
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_efA_ok_9:
 add x7, x19, x1, lsl #6
 ld64b x8, [x7]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fp_efB_ok_9
 adds x24, x24, #1
 sbcs x25, x25, x28
 sbcs x26, x26, xzr
 sbc x27, x27, x30
L_fp_efB_ok_9:
 stp x20, x21, [x29, #32]
 stp x22, x23, [x29, #48]
 ld64b x0, [x29]
 mul x4, x0, x20
 umulh x5, x0, x20
 umulh x6, x1, x20
 umulh x7, x2, x20
 umulh x8, x3, x20
 mul x12, x1, x20
 adds x5, x5, x12
 mul x12, x2, x20
 adcs x6, x6, x12
 mul x12, x3, x20
 adcs x7, x7, x12
 mul x12, x3, x21
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x21
 adds x5, x5, x12
 mul x12, x1, x21
 adcs x6, x6, x12
 mul x12, x2, x21
 adcs x7, x7, x12
 umulh x12, x2, x21
 adcs x8, x8, x12
 umulh x12, x3, x21
 adc x9, x9, x12
 umulh x12, x0, x21
 adds x6, x6, x12
 umulh x12, x1, x21
 adcs x7, x7, x12
 mul x12, x2, x22
 adcs x8, x8, x12
 mul x12, x3, x22
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x22
 adds x6, x6, x12
 mul x12, x1, x22
 adcs x7, x7, x12
 umulh x12, x1, x22
 adcs x8, x8, x12
 umulh x12, x2, x22
 adcs x9, x9, x12
 umulh x12, x3, x22
 adc x10, x10, x12
 umulh x12, x0, x22
 adds x7, x7, x12
 mul x12, x1, x23
 adcs x8, x8, x12
 mul x12, x2, x23
 adcs x9, x9, x12
 mul x12, x3, x23
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x23
 adds x7, x7, x12
 umulh x12, x0, x23
 adcs x8, x8, x12
 umulh x12, x1, x23
 adcs x9, x9, x12
 umulh x12, x2, x23
 adcs x10, x10, x12
 umulh x12, x3, x23
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x20, x2, x8
 adcs x21, x3, x9
 adcs x22, x12, x10
 adcs x23, x13, x11
 b.cc L_fp_mmA_done_9
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_mmA_done_9:
 add x29, x29, #64
 st64b x20, [x29]
 mul x4, x20, x24
 umulh x5, x20, x24
 umulh x6, x21, x24
 umulh x7, x22, x24
 umulh x8, x23, x24
 mul x12, x21, x24
 adds x5, x5, x12
 mul x12, x22, x24
 adcs x6, x6, x12
 mul x12, x23, x24
 adcs x7, x7, x12
 mul x12, x23, x25
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x25
 adds x5, x5, x12
 mul x12, x21, x25
 adcs x6, x6, x12
 mul x12, x22, x25
 adcs x7, x7, x12
 umulh x12, x22, x25
 adcs x8, x8, x12
 umulh x12, x23, x25
 adc x9, x9, x12
 umulh x12, x20, x25
 adds x6, x6, x12
 umulh x12, x21, x25
 adcs x7, x7, x12
 mul x12, x22, x26
 adcs x8, x8, x12
 mul x12, x23, x26
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x26
 adds x6, x6, x12
 mul x12, x21, x26
 adcs x7, x7, x12
 umulh x12, x21, x26
 adcs x8, x8, x12
 umulh x12, x22, x26
 adcs x9, x9, x12
 umulh x12, x23, x26
 adc x10, x10, x12
 umulh x12, x20, x26
 adds x7, x7, x12
 mul x12, x21, x27
 adcs x8, x8, x12
 mul x12, x22, x27
 adcs x9, x9, x12
 mul x12, x23, x27
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x27
 adds x7, x7, x12
 umulh x12, x20, x27
 adcs x8, x8, x12
 umulh x12, x21, x27
 adcs x9, x9, x12
 umulh x12, x22, x27
 adcs x10, x10, x12
 umulh x12, x23, x27
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_fp_mmB_done_9
 adds x4, x4, #1
 sbcs x5, x5, x28
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_9:
 add x29, x29, #64
 st64b x4, [x29]
.globl L_fp_u10
L_fp_u10:
 ld64b x0, [sp]
 add x0, x0, #640
 add x1, x1, #640
 add x2, x2, #640
 add x3, x3, #640
 add x4, x4, #640
 add x5, x5, #640
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, xzr, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x5]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 add x7, x19, x0, lsl #6
 ld64b x8, [x7]
 adds x20, x20, x12
 adcs x21, x21, x13
 adcs x22, x22, x14
 adcs x23, x23, x15
 b.cc L_fp_efA_ok_10
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_efA_ok_10:
 add x7, x19, x1, lsl #6
 ld64b x8, [x7]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fp_efB_ok_10
 adds x24, x24, #1
 sbcs x25, x25, x28
 sbcs x26, x26, xzr
 sbc x27, x27, x30
L_fp_efB_ok_10:
 stp x20, x21, [x29, #32]
 stp x22, x23, [x29, #48]
 ld64b x0, [x29]
 mul x4, x0, x20
 umulh x5, x0, x20
 umulh x6, x1, x20
 umulh x7, x2, x20
 umulh x8, x3, x20
 mul x12, x1, x20
 adds x5, x5, x12
 mul x12, x2, x20
 adcs x6, x6, x12
 mul x12, x3, x20
 adcs x7, x7, x12
 mul x12, x3, x21
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x21
 adds x5, x5, x12
 mul x12, x1, x21
 adcs x6, x6, x12
 mul x12, x2, x21
 adcs x7, x7, x12
 umulh x12, x2, x21
 adcs x8, x8, x12
 umulh x12, x3, x21
 adc x9, x9, x12
 umulh x12, x0, x21
 adds x6, x6, x12
 umulh x12, x1, x21
 adcs x7, x7, x12
 mul x12, x2, x22
 adcs x8, x8, x12
 mul x12, x3, x22
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x22
 adds x6, x6, x12
 mul x12, x1, x22
 adcs x7, x7, x12
 umulh x12, x1, x22
 adcs x8, x8, x12
 umulh x12, x2, x22
 adcs x9, x9, x12
 umulh x12, x3, x22
 adc x10, x10, x12
 umulh x12, x0, x22
 adds x7, x7, x12
 mul x12, x1, x23
 adcs x8, x8, x12
 mul x12, x2, x23
 adcs x9, x9, x12
 mul x12, x3, x23
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x23
 adds x7, x7, x12
 umulh x12, x0, x23
 adcs x8, x8, x12
 umulh x12, x1, x23
 adcs x9, x9, x12
 umulh x12, x2, x23
 adcs x10, x10, x12
 umulh x12, x3, x23
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x20, x2, x8
 adcs x21, x3, x9
 adcs x22, x12, x10
 adcs x23, x13, x11
 b.cc L_fp_mmA_done_10
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_mmA_done_10:
 add x29, x29, #64
 st64b x20, [x29]
 mul x4, x20, x24
 umulh x5, x20, x24
 umulh x6, x21, x24
 umulh x7, x22, x24
 umulh x8, x23, x24
 mul x12, x21, x24
 adds x5, x5, x12
 mul x12, x22, x24
 adcs x6, x6, x12
 mul x12, x23, x24
 adcs x7, x7, x12
 mul x12, x23, x25
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x25
 adds x5, x5, x12
 mul x12, x21, x25
 adcs x6, x6, x12
 mul x12, x22, x25
 adcs x7, x7, x12
 umulh x12, x22, x25
 adcs x8, x8, x12
 umulh x12, x23, x25
 adc x9, x9, x12
 umulh x12, x20, x25
 adds x6, x6, x12
 umulh x12, x21, x25
 adcs x7, x7, x12
 mul x12, x22, x26
 adcs x8, x8, x12
 mul x12, x23, x26
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x26
 adds x6, x6, x12
 mul x12, x21, x26
 adcs x7, x7, x12
 umulh x12, x21, x26
 adcs x8, x8, x12
 umulh x12, x22, x26
 adcs x9, x9, x12
 umulh x12, x23, x26
 adc x10, x10, x12
 umulh x12, x20, x26
 adds x7, x7, x12
 mul x12, x21, x27
 adcs x8, x8, x12
 mul x12, x22, x27
 adcs x9, x9, x12
 mul x12, x23, x27
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x27
 adds x7, x7, x12
 umulh x12, x20, x27
 adcs x8, x8, x12
 umulh x12, x21, x27
 adcs x9, x9, x12
 umulh x12, x22, x27
 adcs x10, x10, x12
 umulh x12, x23, x27
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_fp_mmB_done_10
 adds x4, x4, #1
 sbcs x5, x5, x28
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_10:
 add x29, x29, #64
 st64b x4, [x29]
.globl L_fp_u11
L_fp_u11:
 ld64b x0, [sp]
 add x0, x0, #704
 add x1, x1, #704
 add x2, x2, #704
 add x3, x3, #704
 add x4, x4, #704
 add x5, x5, #704
 ld64b x20, [x0]
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, xzr, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, xzr, xzr
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 ld64b x8, [x5]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x0, x0, xzr
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 adc x1, x1, xzr
 add x7, x19, x0, lsl #6
 ld64b x8, [x7]
 adds x20, x20, x12
 adcs x21, x21, x13
 adcs x22, x22, x14
 adcs x23, x23, x15
 b.cc L_fp_efA_ok_11
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_efA_ok_11:
 add x7, x19, x1, lsl #6
 ld64b x8, [x7]
 adds x24, x24, x12
 adcs x25, x25, x13
 adcs x26, x26, x14
 adcs x27, x27, x15
 b.cc L_fp_efB_ok_11
 adds x24, x24, #1
 sbcs x25, x25, x28
 sbcs x26, x26, xzr
 sbc x27, x27, x30
L_fp_efB_ok_11:
 stp x20, x21, [x29, #32]
 stp x22, x23, [x29, #48]
 ld64b x0, [x29]
 mul x4, x0, x20
 umulh x5, x0, x20
 umulh x6, x1, x20
 umulh x7, x2, x20
 umulh x8, x3, x20
 mul x12, x1, x20
 adds x5, x5, x12
 mul x12, x2, x20
 adcs x6, x6, x12
 mul x12, x3, x20
 adcs x7, x7, x12
 mul x12, x3, x21
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x21
 adds x5, x5, x12
 mul x12, x1, x21
 adcs x6, x6, x12
 mul x12, x2, x21
 adcs x7, x7, x12
 umulh x12, x2, x21
 adcs x8, x8, x12
 umulh x12, x3, x21
 adc x9, x9, x12
 umulh x12, x0, x21
 adds x6, x6, x12
 umulh x12, x1, x21
 adcs x7, x7, x12
 mul x12, x2, x22
 adcs x8, x8, x12
 mul x12, x3, x22
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x22
 adds x6, x6, x12
 mul x12, x1, x22
 adcs x7, x7, x12
 umulh x12, x1, x22
 adcs x8, x8, x12
 umulh x12, x2, x22
 adcs x9, x9, x12
 umulh x12, x3, x22
 adc x10, x10, x12
 umulh x12, x0, x22
 adds x7, x7, x12
 mul x12, x1, x23
 adcs x8, x8, x12
 mul x12, x2, x23
 adcs x9, x9, x12
 mul x12, x3, x23
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x23
 adds x7, x7, x12
 umulh x12, x0, x23
 adcs x8, x8, x12
 umulh x12, x1, x23
 adcs x9, x9, x12
 umulh x12, x2, x23
 adcs x10, x10, x12
 umulh x12, x3, x23
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x20, x2, x8
 adcs x21, x3, x9
 adcs x22, x12, x10
 adcs x23, x13, x11
 b.cc L_fp_mmA_done_11
 adds x20, x20, #1
 sbcs x21, x21, x28
 sbcs x22, x22, xzr
 sbc x23, x23, x30
L_fp_mmA_done_11:
 add x29, x29, #64
 st64b x20, [x29]
 mul x4, x20, x24
 umulh x5, x20, x24
 umulh x6, x21, x24
 umulh x7, x22, x24
 umulh x8, x23, x24
 mul x12, x21, x24
 adds x5, x5, x12
 mul x12, x22, x24
 adcs x6, x6, x12
 mul x12, x23, x24
 adcs x7, x7, x12
 mul x12, x23, x25
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x25
 adds x5, x5, x12
 mul x12, x21, x25
 adcs x6, x6, x12
 mul x12, x22, x25
 adcs x7, x7, x12
 umulh x12, x22, x25
 adcs x8, x8, x12
 umulh x12, x23, x25
 adc x9, x9, x12
 umulh x12, x20, x25
 adds x6, x6, x12
 umulh x12, x21, x25
 adcs x7, x7, x12
 mul x12, x22, x26
 adcs x8, x8, x12
 mul x12, x23, x26
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x26
 adds x6, x6, x12
 mul x12, x21, x26
 adcs x7, x7, x12
 umulh x12, x21, x26
 adcs x8, x8, x12
 umulh x12, x22, x26
 adcs x9, x9, x12
 umulh x12, x23, x26
 adc x10, x10, x12
 umulh x12, x20, x26
 adds x7, x7, x12
 mul x12, x21, x27
 adcs x8, x8, x12
 mul x12, x22, x27
 adcs x9, x9, x12
 mul x12, x23, x27
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x27
 adds x7, x7, x12
 umulh x12, x20, x27
 adcs x8, x8, x12
 umulh x12, x21, x27
 adcs x9, x9, x12
 umulh x12, x22, x27
 adcs x10, x10, x12
 umulh x12, x23, x27
 adc x11, x11, x12
 subs x14, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x14
 extr x15, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_fp_mmB_done_11
 adds x4, x4, #1
 sbcs x5, x5, x28
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_11:
 add x29, x29, #64
 st64b x4, [x29]
L_fp_y_next:
 add x19, x19, #576
 subs x17, x17, #1
 b.ne L_fp_y_loop
L_fp_done:
 ldr x14, [sp, #64]
 cbnz x14, L_fp_tail_loop
 ldr x14, [sp, #96]
 stp x4, x5, [x14, #0]
 stp x6, x7, [x14, #16]
 ldp x29, x30, [sp, #192]
 ldp x27, x28, [sp, #176]
 ldp x25, x26, [sp, #160]
 ldp x23, x24, [sp, #144]
 ldp x21, x22, [sp, #128]
 ldp x19, x20, [sp, #112]
 add sp, sp, #256
 ret
.globl zero_zva_2048
zero_zva_2048:
 cbz x1, L_zva_done
L_zva_loop:
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 dc zva, x0
 add x0, x0, #2048
 subs x1, x1, #1
 b.ne L_zva_loop
L_zva_done:
 ret
