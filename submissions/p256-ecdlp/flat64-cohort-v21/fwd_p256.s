.text
.p2align 2
.globl fwd_pair_p256
fwd_pair_p256:
 sub sp, sp, #256
 stp x19, x20, [sp, #160]
 stp x21, x22, [sp, #176]
 stp x23, x24, [sp, #192]
 stp x25, x26, [sp, #208]
 stp x27, x28, [sp, #224]
 stp x29, x30, [sp, #240]
 stp x3, x5, [sp, #96]
 stp x1, x0, [sp, #80]
 lsr x7, x4, #1
 add x6, x1, x7, lsl #6
L_fp_mod6:
 cmp x7, #6
 b.lo L_fp_mod6_ok
 sub x7, x7, #6
 b L_fp_mod6
L_fp_mod6_ok:
 stp x6, x7, [sp, #64]
 mov x23, x2
 ldp x0, x1, [x3, #0]
 ldp x2, x3, [x3, #16]
 stp x0, x1, [x23, #0]
 stp x2, x3, [x23, #16]
 orr x22, xzr, #0xFFFFFFFF
 orr x30, xzr, #0xFFFFFFFF00000001
L_fp_y_loop:
 ldp x19, x14, [sp, #80]
 ldp x0, x1, [x14, #96]
 ldp x2, x3, [x14, #112]
 stp x0, x1, [sp, #32]
 stp x2, x3, [sp, #48]
 ldp x24, x25, [x14, #128]
 ldp x0, x1, [x14, #144]
 ldp x2, x3, [x14, #160]
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 add x14, x14, #576
 str x14, [sp, #88]
 ldr x14, [sp, #72]
 cbnz x14, L_fp_dispatch
L_fp_loop6:
L_fp_u0:
 ld64b x8, [x19]
 add x19, x19, #64
 add x15, x8, x24
 ld64b x0, [x15]
 add x15, x9, x25
 ldp x16, x17, [sp, #32]
 ldp x20, x21, [sp, #48]
 adds x26, x16, x4
 adcs x27, x17, x5
 adcs x28, x20, x6
 adcs x29, x21, x7
 adc x9, xzr, xzr
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, xzr, xzr
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [sp]
 add x10, x10, x0
 add x11, x11, x1
 add x12, x12, x2
 add x13, x13, x3
 ld64b x0, [x10]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 add x15, x9, x8, lsl #3
 add x15, x14, x15, lsl #6
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 b.cc L_fp_efoldA_ok_0
 adds x16, x16, #1
 sbcs x17, x17, x22
 sbcs x20, x20, xzr
 sbc x21, x21, x30
L_fp_efoldA_ok_0:
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 b.cc L_fp_efoldB_ok_0
 adds x26, x26, #1
 sbcs x27, x27, x22
 sbcs x28, x28, xzr
 sbc x29, x29, x30
L_fp_efoldB_ok_0:
 stp x16, x17, [x23, #32]
 stp x20, x21, [x23, #48]
 ld64b x0, [x23]
 mul x4, x0, x16
 umulh x5, x0, x16
 umulh x6, x1, x16
 umulh x7, x2, x16
 umulh x8, x3, x16
 mul x12, x1, x16
 adds x5, x5, x12
 mul x12, x2, x16
 adcs x6, x6, x12
 mul x12, x3, x16
 adcs x7, x7, x12
 mul x12, x3, x17
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x17
 adds x5, x5, x12
 mul x12, x1, x17
 adcs x6, x6, x12
 mul x12, x2, x17
 adcs x7, x7, x12
 umulh x12, x2, x17
 adcs x8, x8, x12
 umulh x12, x3, x17
 adc x9, x9, x12
 umulh x12, x0, x17
 adds x6, x6, x12
 umulh x12, x1, x17
 adcs x7, x7, x12
 mul x12, x2, x20
 adcs x8, x8, x12
 mul x12, x3, x20
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x20
 adds x6, x6, x12
 mul x12, x1, x20
 adcs x7, x7, x12
 umulh x12, x1, x20
 adcs x8, x8, x12
 umulh x12, x2, x20
 adcs x9, x9, x12
 umulh x12, x3, x20
 adc x10, x10, x12
 umulh x12, x0, x20
 adds x7, x7, x12
 mul x12, x1, x21
 adcs x8, x8, x12
 mul x12, x2, x21
 adcs x9, x9, x12
 mul x12, x3, x21
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x21
 adds x7, x7, x12
 umulh x12, x0, x21
 adcs x8, x8, x12
 umulh x12, x1, x21
 adcs x9, x9, x12
 umulh x12, x2, x21
 adcs x10, x10, x12
 umulh x12, x3, x21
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
 adds x0, x2, x8
 adcs x1, x3, x9
 adcs x2, x12, x10
 adcs x3, x13, x11
 b.cc L_fp_mmA_done_0
 adds x0, x0, #1
 sbcs x1, x1, x22
 sbcs x2, x2, xzr
 sbc x3, x3, x30
L_fp_mmA_done_0:
 add x23, x23, #64
 st64b x0, [x23]
 stp x26, x27, [x23, #32]
 stp x28, x29, [x23, #48]
 mul x4, x0, x26
 umulh x5, x0, x26
 umulh x6, x1, x26
 umulh x7, x2, x26
 umulh x8, x3, x26
 mul x12, x1, x26
 adds x5, x5, x12
 mul x12, x2, x26
 adcs x6, x6, x12
 mul x12, x3, x26
 adcs x7, x7, x12
 mul x12, x3, x27
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x27
 adds x5, x5, x12
 mul x12, x1, x27
 adcs x6, x6, x12
 mul x12, x2, x27
 adcs x7, x7, x12
 umulh x12, x2, x27
 adcs x8, x8, x12
 umulh x12, x3, x27
 adc x9, x9, x12
 umulh x12, x0, x27
 adds x6, x6, x12
 umulh x12, x1, x27
 adcs x7, x7, x12
 mul x12, x2, x28
 adcs x8, x8, x12
 mul x12, x3, x28
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x28
 adds x6, x6, x12
 mul x12, x1, x28
 adcs x7, x7, x12
 umulh x12, x1, x28
 adcs x8, x8, x12
 umulh x12, x2, x28
 adcs x9, x9, x12
 umulh x12, x3, x28
 adc x10, x10, x12
 umulh x12, x0, x28
 adds x7, x7, x12
 mul x12, x1, x29
 adcs x8, x8, x12
 mul x12, x2, x29
 adcs x9, x9, x12
 mul x12, x3, x29
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x29
 adds x7, x7, x12
 umulh x12, x0, x29
 adcs x8, x8, x12
 umulh x12, x1, x29
 adcs x9, x9, x12
 umulh x12, x2, x29
 adcs x10, x10, x12
 umulh x12, x3, x29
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
 b.cc L_fp_mmB_done_0
 adds x4, x4, #1
 sbcs x5, x5, x22
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_0:
 add x23, x23, #64
 st64b x4, [x23]
L_fp_u1:
 ld64b x8, [x19]
 add x19, x19, #64
 add x15, x8, x24
 ld64b x0, [x15]
 add x15, x9, x25
 ldp x16, x17, [sp, #32]
 ldp x20, x21, [sp, #48]
 adds x26, x16, x4
 adcs x27, x17, x5
 adcs x28, x20, x6
 adcs x29, x21, x7
 adc x9, xzr, xzr
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, xzr, xzr
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [sp]
 add x10, x10, x0
 add x11, x11, x1
 add x12, x12, x2
 add x13, x13, x3
 ld64b x0, [x10]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 add x15, x9, x8, lsl #3
 add x15, x14, x15, lsl #6
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 b.cc L_fp_efoldA_ok_1
 adds x16, x16, #1
 sbcs x17, x17, x22
 sbcs x20, x20, xzr
 sbc x21, x21, x30
L_fp_efoldA_ok_1:
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 b.cc L_fp_efoldB_ok_1
 adds x26, x26, #1
 sbcs x27, x27, x22
 sbcs x28, x28, xzr
 sbc x29, x29, x30
L_fp_efoldB_ok_1:
 stp x16, x17, [x23, #32]
 stp x20, x21, [x23, #48]
 ld64b x0, [x23]
 mul x4, x0, x16
 umulh x5, x0, x16
 umulh x6, x1, x16
 umulh x7, x2, x16
 umulh x8, x3, x16
 mul x12, x1, x16
 adds x5, x5, x12
 mul x12, x2, x16
 adcs x6, x6, x12
 mul x12, x3, x16
 adcs x7, x7, x12
 mul x12, x3, x17
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x17
 adds x5, x5, x12
 mul x12, x1, x17
 adcs x6, x6, x12
 mul x12, x2, x17
 adcs x7, x7, x12
 umulh x12, x2, x17
 adcs x8, x8, x12
 umulh x12, x3, x17
 adc x9, x9, x12
 umulh x12, x0, x17
 adds x6, x6, x12
 umulh x12, x1, x17
 adcs x7, x7, x12
 mul x12, x2, x20
 adcs x8, x8, x12
 mul x12, x3, x20
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x20
 adds x6, x6, x12
 mul x12, x1, x20
 adcs x7, x7, x12
 umulh x12, x1, x20
 adcs x8, x8, x12
 umulh x12, x2, x20
 adcs x9, x9, x12
 umulh x12, x3, x20
 adc x10, x10, x12
 umulh x12, x0, x20
 adds x7, x7, x12
 mul x12, x1, x21
 adcs x8, x8, x12
 mul x12, x2, x21
 adcs x9, x9, x12
 mul x12, x3, x21
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x21
 adds x7, x7, x12
 umulh x12, x0, x21
 adcs x8, x8, x12
 umulh x12, x1, x21
 adcs x9, x9, x12
 umulh x12, x2, x21
 adcs x10, x10, x12
 umulh x12, x3, x21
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
 adds x0, x2, x8
 adcs x1, x3, x9
 adcs x2, x12, x10
 adcs x3, x13, x11
 b.cc L_fp_mmA_done_1
 adds x0, x0, #1
 sbcs x1, x1, x22
 sbcs x2, x2, xzr
 sbc x3, x3, x30
L_fp_mmA_done_1:
 add x23, x23, #64
 st64b x0, [x23]
 stp x26, x27, [x23, #32]
 stp x28, x29, [x23, #48]
 mul x4, x0, x26
 umulh x5, x0, x26
 umulh x6, x1, x26
 umulh x7, x2, x26
 umulh x8, x3, x26
 mul x12, x1, x26
 adds x5, x5, x12
 mul x12, x2, x26
 adcs x6, x6, x12
 mul x12, x3, x26
 adcs x7, x7, x12
 mul x12, x3, x27
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x27
 adds x5, x5, x12
 mul x12, x1, x27
 adcs x6, x6, x12
 mul x12, x2, x27
 adcs x7, x7, x12
 umulh x12, x2, x27
 adcs x8, x8, x12
 umulh x12, x3, x27
 adc x9, x9, x12
 umulh x12, x0, x27
 adds x6, x6, x12
 umulh x12, x1, x27
 adcs x7, x7, x12
 mul x12, x2, x28
 adcs x8, x8, x12
 mul x12, x3, x28
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x28
 adds x6, x6, x12
 mul x12, x1, x28
 adcs x7, x7, x12
 umulh x12, x1, x28
 adcs x8, x8, x12
 umulh x12, x2, x28
 adcs x9, x9, x12
 umulh x12, x3, x28
 adc x10, x10, x12
 umulh x12, x0, x28
 adds x7, x7, x12
 mul x12, x1, x29
 adcs x8, x8, x12
 mul x12, x2, x29
 adcs x9, x9, x12
 mul x12, x3, x29
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x29
 adds x7, x7, x12
 umulh x12, x0, x29
 adcs x8, x8, x12
 umulh x12, x1, x29
 adcs x9, x9, x12
 umulh x12, x2, x29
 adcs x10, x10, x12
 umulh x12, x3, x29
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
 b.cc L_fp_mmB_done_1
 adds x4, x4, #1
 sbcs x5, x5, x22
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_1:
 add x23, x23, #64
 st64b x4, [x23]
L_fp_u2:
 ld64b x8, [x19]
 add x19, x19, #64
 add x15, x8, x24
 ld64b x0, [x15]
 add x15, x9, x25
 ldp x16, x17, [sp, #32]
 ldp x20, x21, [sp, #48]
 adds x26, x16, x4
 adcs x27, x17, x5
 adcs x28, x20, x6
 adcs x29, x21, x7
 adc x9, xzr, xzr
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, xzr, xzr
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [sp]
 add x10, x10, x0
 add x11, x11, x1
 add x12, x12, x2
 add x13, x13, x3
 ld64b x0, [x10]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 add x15, x9, x8, lsl #3
 add x15, x14, x15, lsl #6
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 b.cc L_fp_efoldA_ok_2
 adds x16, x16, #1
 sbcs x17, x17, x22
 sbcs x20, x20, xzr
 sbc x21, x21, x30
L_fp_efoldA_ok_2:
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 b.cc L_fp_efoldB_ok_2
 adds x26, x26, #1
 sbcs x27, x27, x22
 sbcs x28, x28, xzr
 sbc x29, x29, x30
L_fp_efoldB_ok_2:
 stp x16, x17, [x23, #32]
 stp x20, x21, [x23, #48]
 ld64b x0, [x23]
 mul x4, x0, x16
 umulh x5, x0, x16
 umulh x6, x1, x16
 umulh x7, x2, x16
 umulh x8, x3, x16
 mul x12, x1, x16
 adds x5, x5, x12
 mul x12, x2, x16
 adcs x6, x6, x12
 mul x12, x3, x16
 adcs x7, x7, x12
 mul x12, x3, x17
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x17
 adds x5, x5, x12
 mul x12, x1, x17
 adcs x6, x6, x12
 mul x12, x2, x17
 adcs x7, x7, x12
 umulh x12, x2, x17
 adcs x8, x8, x12
 umulh x12, x3, x17
 adc x9, x9, x12
 umulh x12, x0, x17
 adds x6, x6, x12
 umulh x12, x1, x17
 adcs x7, x7, x12
 mul x12, x2, x20
 adcs x8, x8, x12
 mul x12, x3, x20
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x20
 adds x6, x6, x12
 mul x12, x1, x20
 adcs x7, x7, x12
 umulh x12, x1, x20
 adcs x8, x8, x12
 umulh x12, x2, x20
 adcs x9, x9, x12
 umulh x12, x3, x20
 adc x10, x10, x12
 umulh x12, x0, x20
 adds x7, x7, x12
 mul x12, x1, x21
 adcs x8, x8, x12
 mul x12, x2, x21
 adcs x9, x9, x12
 mul x12, x3, x21
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x21
 adds x7, x7, x12
 umulh x12, x0, x21
 adcs x8, x8, x12
 umulh x12, x1, x21
 adcs x9, x9, x12
 umulh x12, x2, x21
 adcs x10, x10, x12
 umulh x12, x3, x21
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
 adds x0, x2, x8
 adcs x1, x3, x9
 adcs x2, x12, x10
 adcs x3, x13, x11
 b.cc L_fp_mmA_done_2
 adds x0, x0, #1
 sbcs x1, x1, x22
 sbcs x2, x2, xzr
 sbc x3, x3, x30
L_fp_mmA_done_2:
 add x23, x23, #64
 st64b x0, [x23]
 stp x26, x27, [x23, #32]
 stp x28, x29, [x23, #48]
 mul x4, x0, x26
 umulh x5, x0, x26
 umulh x6, x1, x26
 umulh x7, x2, x26
 umulh x8, x3, x26
 mul x12, x1, x26
 adds x5, x5, x12
 mul x12, x2, x26
 adcs x6, x6, x12
 mul x12, x3, x26
 adcs x7, x7, x12
 mul x12, x3, x27
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x27
 adds x5, x5, x12
 mul x12, x1, x27
 adcs x6, x6, x12
 mul x12, x2, x27
 adcs x7, x7, x12
 umulh x12, x2, x27
 adcs x8, x8, x12
 umulh x12, x3, x27
 adc x9, x9, x12
 umulh x12, x0, x27
 adds x6, x6, x12
 umulh x12, x1, x27
 adcs x7, x7, x12
 mul x12, x2, x28
 adcs x8, x8, x12
 mul x12, x3, x28
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x28
 adds x6, x6, x12
 mul x12, x1, x28
 adcs x7, x7, x12
 umulh x12, x1, x28
 adcs x8, x8, x12
 umulh x12, x2, x28
 adcs x9, x9, x12
 umulh x12, x3, x28
 adc x10, x10, x12
 umulh x12, x0, x28
 adds x7, x7, x12
 mul x12, x1, x29
 adcs x8, x8, x12
 mul x12, x2, x29
 adcs x9, x9, x12
 mul x12, x3, x29
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x29
 adds x7, x7, x12
 umulh x12, x0, x29
 adcs x8, x8, x12
 umulh x12, x1, x29
 adcs x9, x9, x12
 umulh x12, x2, x29
 adcs x10, x10, x12
 umulh x12, x3, x29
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
 b.cc L_fp_mmB_done_2
 adds x4, x4, #1
 sbcs x5, x5, x22
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_2:
 add x23, x23, #64
 st64b x4, [x23]
L_fp_u3:
 ld64b x8, [x19]
 add x19, x19, #64
 add x15, x8, x24
 ld64b x0, [x15]
 add x15, x9, x25
 ldp x16, x17, [sp, #32]
 ldp x20, x21, [sp, #48]
 adds x26, x16, x4
 adcs x27, x17, x5
 adcs x28, x20, x6
 adcs x29, x21, x7
 adc x9, xzr, xzr
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, xzr, xzr
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [sp]
 add x10, x10, x0
 add x11, x11, x1
 add x12, x12, x2
 add x13, x13, x3
 ld64b x0, [x10]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 add x15, x9, x8, lsl #3
 add x15, x14, x15, lsl #6
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 b.cc L_fp_efoldA_ok_3
 adds x16, x16, #1
 sbcs x17, x17, x22
 sbcs x20, x20, xzr
 sbc x21, x21, x30
L_fp_efoldA_ok_3:
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 b.cc L_fp_efoldB_ok_3
 adds x26, x26, #1
 sbcs x27, x27, x22
 sbcs x28, x28, xzr
 sbc x29, x29, x30
L_fp_efoldB_ok_3:
 stp x16, x17, [x23, #32]
 stp x20, x21, [x23, #48]
 ld64b x0, [x23]
 mul x4, x0, x16
 umulh x5, x0, x16
 umulh x6, x1, x16
 umulh x7, x2, x16
 umulh x8, x3, x16
 mul x12, x1, x16
 adds x5, x5, x12
 mul x12, x2, x16
 adcs x6, x6, x12
 mul x12, x3, x16
 adcs x7, x7, x12
 mul x12, x3, x17
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x17
 adds x5, x5, x12
 mul x12, x1, x17
 adcs x6, x6, x12
 mul x12, x2, x17
 adcs x7, x7, x12
 umulh x12, x2, x17
 adcs x8, x8, x12
 umulh x12, x3, x17
 adc x9, x9, x12
 umulh x12, x0, x17
 adds x6, x6, x12
 umulh x12, x1, x17
 adcs x7, x7, x12
 mul x12, x2, x20
 adcs x8, x8, x12
 mul x12, x3, x20
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x20
 adds x6, x6, x12
 mul x12, x1, x20
 adcs x7, x7, x12
 umulh x12, x1, x20
 adcs x8, x8, x12
 umulh x12, x2, x20
 adcs x9, x9, x12
 umulh x12, x3, x20
 adc x10, x10, x12
 umulh x12, x0, x20
 adds x7, x7, x12
 mul x12, x1, x21
 adcs x8, x8, x12
 mul x12, x2, x21
 adcs x9, x9, x12
 mul x12, x3, x21
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x21
 adds x7, x7, x12
 umulh x12, x0, x21
 adcs x8, x8, x12
 umulh x12, x1, x21
 adcs x9, x9, x12
 umulh x12, x2, x21
 adcs x10, x10, x12
 umulh x12, x3, x21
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
 adds x0, x2, x8
 adcs x1, x3, x9
 adcs x2, x12, x10
 adcs x3, x13, x11
 b.cc L_fp_mmA_done_3
 adds x0, x0, #1
 sbcs x1, x1, x22
 sbcs x2, x2, xzr
 sbc x3, x3, x30
L_fp_mmA_done_3:
 add x23, x23, #64
 st64b x0, [x23]
 stp x26, x27, [x23, #32]
 stp x28, x29, [x23, #48]
 mul x4, x0, x26
 umulh x5, x0, x26
 umulh x6, x1, x26
 umulh x7, x2, x26
 umulh x8, x3, x26
 mul x12, x1, x26
 adds x5, x5, x12
 mul x12, x2, x26
 adcs x6, x6, x12
 mul x12, x3, x26
 adcs x7, x7, x12
 mul x12, x3, x27
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x27
 adds x5, x5, x12
 mul x12, x1, x27
 adcs x6, x6, x12
 mul x12, x2, x27
 adcs x7, x7, x12
 umulh x12, x2, x27
 adcs x8, x8, x12
 umulh x12, x3, x27
 adc x9, x9, x12
 umulh x12, x0, x27
 adds x6, x6, x12
 umulh x12, x1, x27
 adcs x7, x7, x12
 mul x12, x2, x28
 adcs x8, x8, x12
 mul x12, x3, x28
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x28
 adds x6, x6, x12
 mul x12, x1, x28
 adcs x7, x7, x12
 umulh x12, x1, x28
 adcs x8, x8, x12
 umulh x12, x2, x28
 adcs x9, x9, x12
 umulh x12, x3, x28
 adc x10, x10, x12
 umulh x12, x0, x28
 adds x7, x7, x12
 mul x12, x1, x29
 adcs x8, x8, x12
 mul x12, x2, x29
 adcs x9, x9, x12
 mul x12, x3, x29
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x29
 adds x7, x7, x12
 umulh x12, x0, x29
 adcs x8, x8, x12
 umulh x12, x1, x29
 adcs x9, x9, x12
 umulh x12, x2, x29
 adcs x10, x10, x12
 umulh x12, x3, x29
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
 b.cc L_fp_mmB_done_3
 adds x4, x4, #1
 sbcs x5, x5, x22
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_3:
 add x23, x23, #64
 st64b x4, [x23]
L_fp_u4:
 ld64b x8, [x19]
 add x19, x19, #64
 add x15, x8, x24
 ld64b x0, [x15]
 add x15, x9, x25
 ldp x16, x17, [sp, #32]
 ldp x20, x21, [sp, #48]
 adds x26, x16, x4
 adcs x27, x17, x5
 adcs x28, x20, x6
 adcs x29, x21, x7
 adc x9, xzr, xzr
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, xzr, xzr
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [sp]
 add x10, x10, x0
 add x11, x11, x1
 add x12, x12, x2
 add x13, x13, x3
 ld64b x0, [x10]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 add x15, x9, x8, lsl #3
 add x15, x14, x15, lsl #6
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 b.cc L_fp_efoldA_ok_4
 adds x16, x16, #1
 sbcs x17, x17, x22
 sbcs x20, x20, xzr
 sbc x21, x21, x30
L_fp_efoldA_ok_4:
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 b.cc L_fp_efoldB_ok_4
 adds x26, x26, #1
 sbcs x27, x27, x22
 sbcs x28, x28, xzr
 sbc x29, x29, x30
L_fp_efoldB_ok_4:
 stp x16, x17, [x23, #32]
 stp x20, x21, [x23, #48]
 ld64b x0, [x23]
 mul x4, x0, x16
 umulh x5, x0, x16
 umulh x6, x1, x16
 umulh x7, x2, x16
 umulh x8, x3, x16
 mul x12, x1, x16
 adds x5, x5, x12
 mul x12, x2, x16
 adcs x6, x6, x12
 mul x12, x3, x16
 adcs x7, x7, x12
 mul x12, x3, x17
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x17
 adds x5, x5, x12
 mul x12, x1, x17
 adcs x6, x6, x12
 mul x12, x2, x17
 adcs x7, x7, x12
 umulh x12, x2, x17
 adcs x8, x8, x12
 umulh x12, x3, x17
 adc x9, x9, x12
 umulh x12, x0, x17
 adds x6, x6, x12
 umulh x12, x1, x17
 adcs x7, x7, x12
 mul x12, x2, x20
 adcs x8, x8, x12
 mul x12, x3, x20
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x20
 adds x6, x6, x12
 mul x12, x1, x20
 adcs x7, x7, x12
 umulh x12, x1, x20
 adcs x8, x8, x12
 umulh x12, x2, x20
 adcs x9, x9, x12
 umulh x12, x3, x20
 adc x10, x10, x12
 umulh x12, x0, x20
 adds x7, x7, x12
 mul x12, x1, x21
 adcs x8, x8, x12
 mul x12, x2, x21
 adcs x9, x9, x12
 mul x12, x3, x21
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x21
 adds x7, x7, x12
 umulh x12, x0, x21
 adcs x8, x8, x12
 umulh x12, x1, x21
 adcs x9, x9, x12
 umulh x12, x2, x21
 adcs x10, x10, x12
 umulh x12, x3, x21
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
 adds x0, x2, x8
 adcs x1, x3, x9
 adcs x2, x12, x10
 adcs x3, x13, x11
 b.cc L_fp_mmA_done_4
 adds x0, x0, #1
 sbcs x1, x1, x22
 sbcs x2, x2, xzr
 sbc x3, x3, x30
L_fp_mmA_done_4:
 add x23, x23, #64
 st64b x0, [x23]
 stp x26, x27, [x23, #32]
 stp x28, x29, [x23, #48]
 mul x4, x0, x26
 umulh x5, x0, x26
 umulh x6, x1, x26
 umulh x7, x2, x26
 umulh x8, x3, x26
 mul x12, x1, x26
 adds x5, x5, x12
 mul x12, x2, x26
 adcs x6, x6, x12
 mul x12, x3, x26
 adcs x7, x7, x12
 mul x12, x3, x27
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x27
 adds x5, x5, x12
 mul x12, x1, x27
 adcs x6, x6, x12
 mul x12, x2, x27
 adcs x7, x7, x12
 umulh x12, x2, x27
 adcs x8, x8, x12
 umulh x12, x3, x27
 adc x9, x9, x12
 umulh x12, x0, x27
 adds x6, x6, x12
 umulh x12, x1, x27
 adcs x7, x7, x12
 mul x12, x2, x28
 adcs x8, x8, x12
 mul x12, x3, x28
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x28
 adds x6, x6, x12
 mul x12, x1, x28
 adcs x7, x7, x12
 umulh x12, x1, x28
 adcs x8, x8, x12
 umulh x12, x2, x28
 adcs x9, x9, x12
 umulh x12, x3, x28
 adc x10, x10, x12
 umulh x12, x0, x28
 adds x7, x7, x12
 mul x12, x1, x29
 adcs x8, x8, x12
 mul x12, x2, x29
 adcs x9, x9, x12
 mul x12, x3, x29
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x29
 adds x7, x7, x12
 umulh x12, x0, x29
 adcs x8, x8, x12
 umulh x12, x1, x29
 adcs x9, x9, x12
 umulh x12, x2, x29
 adcs x10, x10, x12
 umulh x12, x3, x29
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
 b.cc L_fp_mmB_done_4
 adds x4, x4, #1
 sbcs x5, x5, x22
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_4:
 add x23, x23, #64
 st64b x4, [x23]
L_fp_u5:
 ld64b x8, [x19]
 add x19, x19, #64
 add x15, x8, x24
 ld64b x0, [x15]
 add x15, x9, x25
 ldp x16, x17, [sp, #32]
 ldp x20, x21, [sp, #48]
 adds x26, x16, x4
 adcs x27, x17, x5
 adcs x28, x20, x6
 adcs x29, x21, x7
 adc x9, xzr, xzr
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, xzr, xzr
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [sp]
 add x10, x10, x0
 add x11, x11, x1
 add x12, x12, x2
 add x13, x13, x3
 ld64b x0, [x10]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 adc x8, x8, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 adc x9, x9, xzr
 add x15, x9, x8, lsl #3
 add x15, x14, x15, lsl #6
 ld64b x0, [x15]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x20, x20, x2
 adcs x21, x21, x3
 b.cc L_fp_efoldA_ok_5
 adds x16, x16, #1
 sbcs x17, x17, x22
 sbcs x20, x20, xzr
 sbc x21, x21, x30
L_fp_efoldA_ok_5:
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x28, x28, x6
 adcs x29, x29, x7
 b.cc L_fp_efoldB_ok_5
 adds x26, x26, #1
 sbcs x27, x27, x22
 sbcs x28, x28, xzr
 sbc x29, x29, x30
L_fp_efoldB_ok_5:
 stp x16, x17, [x23, #32]
 stp x20, x21, [x23, #48]
 ld64b x0, [x23]
 mul x4, x0, x16
 umulh x5, x0, x16
 umulh x6, x1, x16
 umulh x7, x2, x16
 umulh x8, x3, x16
 mul x12, x1, x16
 adds x5, x5, x12
 mul x12, x2, x16
 adcs x6, x6, x12
 mul x12, x3, x16
 adcs x7, x7, x12
 mul x12, x3, x17
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x17
 adds x5, x5, x12
 mul x12, x1, x17
 adcs x6, x6, x12
 mul x12, x2, x17
 adcs x7, x7, x12
 umulh x12, x2, x17
 adcs x8, x8, x12
 umulh x12, x3, x17
 adc x9, x9, x12
 umulh x12, x0, x17
 adds x6, x6, x12
 umulh x12, x1, x17
 adcs x7, x7, x12
 mul x12, x2, x20
 adcs x8, x8, x12
 mul x12, x3, x20
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x20
 adds x6, x6, x12
 mul x12, x1, x20
 adcs x7, x7, x12
 umulh x12, x1, x20
 adcs x8, x8, x12
 umulh x12, x2, x20
 adcs x9, x9, x12
 umulh x12, x3, x20
 adc x10, x10, x12
 umulh x12, x0, x20
 adds x7, x7, x12
 mul x12, x1, x21
 adcs x8, x8, x12
 mul x12, x2, x21
 adcs x9, x9, x12
 mul x12, x3, x21
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x21
 adds x7, x7, x12
 umulh x12, x0, x21
 adcs x8, x8, x12
 umulh x12, x1, x21
 adcs x9, x9, x12
 umulh x12, x2, x21
 adcs x10, x10, x12
 umulh x12, x3, x21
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
 adds x0, x2, x8
 adcs x1, x3, x9
 adcs x2, x12, x10
 adcs x3, x13, x11
 b.cc L_fp_mmA_done_5
 adds x0, x0, #1
 sbcs x1, x1, x22
 sbcs x2, x2, xzr
 sbc x3, x3, x30
L_fp_mmA_done_5:
 add x23, x23, #64
 st64b x0, [x23]
 stp x26, x27, [x23, #32]
 stp x28, x29, [x23, #48]
 mul x4, x0, x26
 umulh x5, x0, x26
 umulh x6, x1, x26
 umulh x7, x2, x26
 umulh x8, x3, x26
 mul x12, x1, x26
 adds x5, x5, x12
 mul x12, x2, x26
 adcs x6, x6, x12
 mul x12, x3, x26
 adcs x7, x7, x12
 mul x12, x3, x27
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x27
 adds x5, x5, x12
 mul x12, x1, x27
 adcs x6, x6, x12
 mul x12, x2, x27
 adcs x7, x7, x12
 umulh x12, x2, x27
 adcs x8, x8, x12
 umulh x12, x3, x27
 adc x9, x9, x12
 umulh x12, x0, x27
 adds x6, x6, x12
 umulh x12, x1, x27
 adcs x7, x7, x12
 mul x12, x2, x28
 adcs x8, x8, x12
 mul x12, x3, x28
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x28
 adds x6, x6, x12
 mul x12, x1, x28
 adcs x7, x7, x12
 umulh x12, x1, x28
 adcs x8, x8, x12
 umulh x12, x2, x28
 adcs x9, x9, x12
 umulh x12, x3, x28
 adc x10, x10, x12
 umulh x12, x0, x28
 adds x7, x7, x12
 mul x12, x1, x29
 adcs x8, x8, x12
 mul x12, x2, x29
 adcs x9, x9, x12
 mul x12, x3, x29
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x29
 adds x7, x7, x12
 umulh x12, x0, x29
 adcs x8, x8, x12
 umulh x12, x1, x29
 adcs x9, x9, x12
 umulh x12, x2, x29
 adcs x10, x10, x12
 umulh x12, x3, x29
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
 b.cc L_fp_mmB_done_5
 adds x4, x4, #1
 sbcs x5, x5, x22
 sbcs x6, x6, xzr
 sbc x7, x7, x30
L_fp_mmB_done_5:
 add x23, x23, #64
 st64b x4, [x23]
 ldr x14, [sp, #64]
 cmp x19, x14
 b.lo L_fp_loop6
L_fp_y_next:
 ldr x14, [sp, #104]
 subs x14, x14, #1
 str x14, [sp, #104]
 b.ne L_fp_y_loop
L_fp_done:
 ldr x14, [sp, #96]
 stp x4, x5, [x14, #0]
 stp x6, x7, [x14, #16]
 ldp x29, x30, [sp, #240]
 ldp x27, x28, [sp, #224]
 ldp x25, x26, [sp, #208]
 ldp x23, x24, [sp, #192]
 ldp x21, x22, [sp, #176]
 ldp x19, x20, [sp, #160]
 add sp, sp, #256
 ret
L_fp_dispatch:
 cmp x14, #1
 b.eq L_fp_u5
 cmp x14, #2
 b.eq L_fp_u4
 cmp x14, #3
 b.eq L_fp_u3
 cmp x14, #4
 b.eq L_fp_u2
 cmp x14, #5
 b.eq L_fp_u1
 b L_fp_loop6
