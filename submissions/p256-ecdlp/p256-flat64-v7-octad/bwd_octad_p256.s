.text
.p2align 2
.globl bwd_octad_p256
bwd_octad_p256:
 sub sp, sp, #640
 stp x19, x20, [sp, #336]
 stp x21, x22, [sp, #352]
 stp x23, x24, [sp, #368]
 stp x25, x26, [sp, #384]
 stp x27, x28, [sp, #400]
 stp x29, x30, [sp, #416]
 ldp x19, x28, [x0, #0]
 ldp x26, x12, [x0, #16]
 ldp x7, x8, [x0, #32]
 ldp x9, x10, [x0, #48]
 orr x7, x7, #0x7FFFFFFFF8
 mov x11, #32
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 str x7, [sp, #0]
 str x11, [sp, #24]
 stp x24, x25, [sp, #32]
 stp x26, x1, [sp, #48]
 stp x9, x12, [sp, #128]
 stp x8, x10, [sp, #144]
 ld64b x0, [x12]
 add x11, sp, #64
 st64b x0, [x11]
 mov x27, x1
 cbz x27, L_bo_done
.globl L_bo_y_loop
L_bo_y_loop:
 ldp x8, x9, [x19, #176]
 ldp x10, x11, [sp, #144]
 orr x8, x8, x10
 orr x9, x9, x11
 stp x8, x9, [sp, #8]
 ld64b x0, [x26]
 ldp x20, x21, [sp, #64]
 ldp x22, x23, [sp, #80]
 mul x8, x20, x4
 umulh x9, x20, x4
 umulh x10, x21, x4
 umulh x11, x22, x4
 umulh x12, x23, x4
 mul x18, x21, x4
 adds x9, x9, x18
 mul x18, x22, x4
 adcs x10, x10, x18
 mul x18, x23, x4
 adcs x11, x11, x18
 mul x18, x23, x5
 adcs x12, x12, x18
 adc x13, xzr, xzr
 mul x18, x20, x5
 adds x9, x9, x18
 mul x18, x21, x5
 adcs x10, x10, x18
 mul x18, x22, x5
 adcs x11, x11, x18
 umulh x18, x22, x5
 adcs x12, x12, x18
 umulh x18, x23, x5
 adc x13, x13, x18
 umulh x18, x20, x5
 adds x10, x10, x18
 umulh x18, x21, x5
 adcs x11, x11, x18
 mul x18, x22, x6
 adcs x12, x12, x18
 mul x18, x23, x6
 adcs x13, x13, x18
 adc x14, xzr, xzr
 mul x18, x20, x6
 adds x10, x10, x18
 mul x18, x21, x6
 adcs x11, x11, x18
 umulh x18, x21, x6
 adcs x12, x12, x18
 umulh x18, x22, x6
 adcs x13, x13, x18
 umulh x18, x23, x6
 adc x14, x14, x18
 umulh x18, x20, x6
 adds x11, x11, x18
 mul x18, x21, x7
 adcs x12, x12, x18
 mul x18, x22, x7
 adcs x13, x13, x18
 mul x18, x23, x7
 adcs x14, x14, x18
 adc x15, xzr, xzr
 mul x18, x20, x7
 adds x11, x11, x18
 umulh x18, x20, x7
 adcs x12, x12, x18
 umulh x18, x21, x7
 adcs x13, x13, x18
 umulh x18, x22, x7
 adcs x14, x14, x18
 umulh x18, x23, x7
 adc x15, x15, x18
 subs x29, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x4, x9, x8, #32
 adcs x10, x10, x4
 extr x5, x10, x9, #32
 adcs x11, x11, x5
 adcs x0, x8, x9
 adcs x1, x9, x10
 adcs x2, x10, xzr
 adc x3, xzr, xzr
 adds x11, x11, x29
 extr x30, x11, x10, #32
 lsr x29, x11, #32
 adcs x0, x0, x30
 adcs x1, x1, x29
 adcs x2, x2, x11
 adc x3, x3, x11
 cmp x8, x8, lsl #32
 sbcs x0, x0, x4
 sbcs x1, x1, x5
 sbcs x2, x2, x30
 sbc x3, x3, x29
 adds x12, x0, x12
 adcs x13, x1, x13
 adcs x14, x2, x14
 adcs x15, x3, x15
 b.cc L_bo_a_bp_ok
 adds x12, x12, #1
 sbcs x13, x13, x24
 sbcs x14, x14, xzr
 sbc x15, x15, x25
L_bo_a_bp_ok:
 stp x12, x13, [sp, #64]
 stp x14, x15, [sp, #80]
 ldp x0, x1, [x26, #0]
 ldp x2, x3, [x26, #16]
 mul x4, x20, x0
 umulh x5, x20, x0
 umulh x6, x21, x0
 umulh x7, x22, x0
 umulh x8, x23, x0
 mul x18, x21, x0
 adds x5, x5, x18
 mul x18, x22, x0
 adcs x6, x6, x18
 mul x18, x23, x0
 adcs x7, x7, x18
 mul x18, x23, x1
 adcs x8, x8, x18
 adc x9, xzr, xzr
 mul x18, x20, x1
 adds x5, x5, x18
 mul x18, x21, x1
 adcs x6, x6, x18
 mul x18, x22, x1
 adcs x7, x7, x18
 umulh x18, x22, x1
 adcs x8, x8, x18
 umulh x18, x23, x1
 adc x9, x9, x18
 umulh x18, x20, x1
 adds x6, x6, x18
 umulh x18, x21, x1
 adcs x7, x7, x18
 mul x18, x22, x2
 adcs x8, x8, x18
 mul x18, x23, x2
 adcs x9, x9, x18
 adc x10, xzr, xzr
 mul x18, x20, x2
 adds x6, x6, x18
 mul x18, x21, x2
 adcs x7, x7, x18
 umulh x18, x21, x2
 adcs x8, x8, x18
 umulh x18, x22, x2
 adcs x9, x9, x18
 umulh x18, x23, x2
 adc x10, x10, x18
 umulh x18, x20, x2
 adds x7, x7, x18
 mul x18, x21, x3
 adcs x8, x8, x18
 mul x18, x22, x3
 adcs x9, x9, x18
 mul x18, x23, x3
 adcs x10, x10, x18
 adc x11, xzr, xzr
 mul x18, x20, x3
 adds x7, x7, x18
 umulh x18, x20, x3
 adcs x8, x8, x18
 umulh x18, x21, x3
 adcs x9, x9, x18
 umulh x18, x22, x3
 adcs x10, x10, x18
 umulh x18, x23, x3
 adc x11, x11, x18
 subs x29, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x29
 extr x30, x7, x6, #32
 lsr x29, x7, #32
 adcs x12, x12, x30
 adcs x13, x13, x29
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x30
 sbc x15, x15, x29
 adds x20, x12, x8
 adcs x21, x13, x9
 adcs x22, x14, x10
 adcs x23, x15, x11
 b.cc L_bo_a_ip2_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bo_a_ip2_ok:
 ldp x0, x1, [x26, #128]
 ldp x2, x3, [x26, #144]
 mul x4, x20, x0
 umulh x5, x20, x0
 umulh x6, x21, x0
 umulh x7, x22, x0
 umulh x8, x23, x0
 mul x18, x21, x0
 adds x5, x5, x18
 mul x18, x22, x0
 adcs x6, x6, x18
 mul x18, x23, x0
 adcs x7, x7, x18
 mul x18, x23, x1
 adcs x8, x8, x18
 adc x9, xzr, xzr
 mul x18, x20, x1
 adds x5, x5, x18
 mul x18, x21, x1
 adcs x6, x6, x18
 mul x18, x22, x1
 adcs x7, x7, x18
 umulh x18, x22, x1
 adcs x8, x8, x18
 umulh x18, x23, x1
 adc x9, x9, x18
 umulh x18, x20, x1
 adds x6, x6, x18
 umulh x18, x21, x1
 adcs x7, x7, x18
 mul x18, x22, x2
 adcs x8, x8, x18
 mul x18, x23, x2
 adcs x9, x9, x18
 adc x10, xzr, xzr
 mul x18, x20, x2
 adds x6, x6, x18
 mul x18, x21, x2
 adcs x7, x7, x18
 umulh x18, x21, x2
 adcs x8, x8, x18
 umulh x18, x22, x2
 adcs x9, x9, x18
 umulh x18, x23, x2
 adc x10, x10, x18
 umulh x18, x20, x2
 adds x7, x7, x18
 mul x18, x21, x3
 adcs x8, x8, x18
 mul x18, x22, x3
 adcs x9, x9, x18
 mul x18, x23, x3
 adcs x10, x10, x18
 adc x11, xzr, xzr
 mul x18, x20, x3
 adds x7, x7, x18
 umulh x18, x20, x3
 adcs x8, x8, x18
 umulh x18, x21, x3
 adcs x9, x9, x18
 umulh x18, x22, x3
 adcs x10, x10, x18
 umulh x18, x23, x3
 adc x11, x11, x18
 subs x29, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x29
 extr x30, x7, x6, #32
 lsr x29, x7, #32
 adcs x12, x12, x30
 adcs x13, x13, x29
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x30
 sbc x15, x15, x29
 adds x16, x12, x8
 adcs x17, x13, x9
 adcs x29, x14, x10
 adcs x30, x15, x11
 b.cc L_bo_a_ipe_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bo_a_ipe_ok:
 stp x16, x17, [sp, #160]
 stp x29, x30, [sp, #176]
 add x8, x28, #576
 ld64b x0, [x8]
 bfi x0, x20, #6, #43
 ld64b x8, [x0]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 extr x6, x21, x20, #43
 bfi x1, x6, #6, #43
 ld64b x8, [x1]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 extr x6, x22, x21, #22
 bfi x2, x6, #6, #43
 ld64b x8, [x2]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 ubfx x6, x22, #1, #43
 bfi x3, x6, #6, #43
 ld64b x8, [x3]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 extr x6, x23, x22, #44
 bfi x4, x6, #6, #43
 ld64b x8, [x4]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 bic x5, x5, x23, lsr #17
 ld64b x8, [x5]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 add x6, x28, x18, lsl #6
 ld64b x8, [x6]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 b.cc L_bo_a_ipo_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bo_a_ipo_ok:
 stp x16, x17, [sp, #192]
 stp x29, x30, [sp, #208]
 add x18, x19, #64
 ld64b x20, [x18]
 ld64b x8, [x20]
 ld64b x0, [x21]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, xzr, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x17, xzr, xzr
 ld64b x0, [x22]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, x16, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x17, x17, xzr
 ld64b x0, [x23]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, x16, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x17, x17, xzr
 ld64b x0, [x24]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, x16, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x17, x17, xzr
 ldp x24, x25, [sp, #32]
 add x18, x28, x16, lsl #6
 ld64b x0, [x18]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 b.cc L_bo_a_L_a_ok
 adds x8, x8, #1
 sbcs x9, x9, x24
 sbcs x10, x10, xzr
 sbc x11, x11, x25
L_bo_a_L_a_ok:
 add x18, x28, x17, lsl #6
 ld64b x0, [x18]
 adds x12, x12, x0
 adcs x13, x13, x1
 adcs x14, x14, x2
 adcs x15, x15, x3
 b.cc L_bo_a_L_b_ok
 adds x12, x12, #1
 sbcs x13, x13, x24
 sbcs x14, x14, xzr
 sbc x15, x15, x25
L_bo_a_L_b_ok:
 stp x12, x13, [sp, #224]
 stp x14, x15, [sp, #240]
 ldp x20, x21, [sp, #160]
 ldp x22, x23, [sp, #176]
 mul x0, x20, x8
 umulh x1, x20, x8
 umulh x2, x21, x8
 umulh x3, x22, x8
 umulh x4, x23, x8
 mul x18, x21, x8
 adds x1, x1, x18
 mul x18, x22, x8
 adcs x2, x2, x18
 mul x18, x23, x8
 adcs x3, x3, x18
 mul x18, x23, x9
 adcs x4, x4, x18
 adc x5, xzr, xzr
 mul x18, x20, x9
 adds x1, x1, x18
 mul x18, x21, x9
 adcs x2, x2, x18
 mul x18, x22, x9
 adcs x3, x3, x18
 umulh x18, x22, x9
 adcs x4, x4, x18
 umulh x18, x23, x9
 adc x5, x5, x18
 umulh x18, x20, x9
 adds x2, x2, x18
 umulh x18, x21, x9
 adcs x3, x3, x18
 mul x18, x22, x10
 adcs x4, x4, x18
 mul x18, x23, x10
 adcs x5, x5, x18
 adc x6, xzr, xzr
 mul x18, x20, x10
 adds x2, x2, x18
 mul x18, x21, x10
 adcs x3, x3, x18
 umulh x18, x21, x10
 adcs x4, x4, x18
 umulh x18, x22, x10
 adcs x5, x5, x18
 umulh x18, x23, x10
 adc x6, x6, x18
 umulh x18, x20, x10
 adds x3, x3, x18
 mul x18, x21, x11
 adcs x4, x4, x18
 mul x18, x22, x11
 adcs x5, x5, x18
 mul x18, x23, x11
 adcs x6, x6, x18
 adc x7, xzr, xzr
 mul x18, x20, x11
 adds x3, x3, x18
 umulh x18, x20, x11
 adcs x4, x4, x18
 umulh x18, x21, x11
 adcs x5, x5, x18
 umulh x18, x22, x11
 adcs x6, x6, x18
 umulh x18, x23, x11
 adc x7, x7, x18
 subs x29, x0, x0, lsl #32
 adds x1, x1, x0, lsl #32
 extr x8, x1, x0, #32
 adcs x2, x2, x8
 extr x9, x2, x1, #32
 adcs x3, x3, x9
 adcs x12, x0, x1
 adcs x13, x1, x2
 adcs x14, x2, xzr
 adc x15, xzr, xzr
 adds x3, x3, x29
 extr x30, x3, x2, #32
 lsr x29, x3, #32
 adcs x12, x12, x30
 adcs x13, x13, x29
 adcs x14, x14, x3
 adc x15, x15, x3
 cmp x0, x0, lsl #32
 sbcs x12, x12, x8
 sbcs x13, x13, x9
 sbcs x14, x14, x30
 sbc x15, x15, x29
 adds x16, x12, x4
 adcs x17, x13, x5
 adcs x29, x14, x6
 adcs x30, x15, x7
 b.cc L_bo_a_ze0_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bo_a_ze0_ok:
 subs x0, x16, x20
 sbcs x1, x17, x21
 sbcs x2, x29, x22
 sbcs x3, x30, x23
 b.cs L_bo_a_zo0_ok
 subs x0, x0, #1
 adcs x1, x1, x24
 adcs x2, x2, xzr
 adcs x3, x3, x25
 b.cs L_bo_a_zo0_ok
 subs x0, x0, #1
 adcs x1, x1, x24
 adcs x2, x2, xzr
 adc x3, x3, x25
L_bo_a_zo0_ok:
 stp x0, x1, [sp, #256]
 stp x2, x3, [sp, #272]
 add x14, x28, #768
 ld64b x0, [x14]
 bfi x0, x16, #6, #52
 ld64b x20, [x0]
 extr x15, x17, x16, #52
 bfi x1, x15, #6, #51
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x29, x17, #39
 bfi x2, x15, #6, #51
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x30, x29, #26
 bfi x3, x15, #6, #51
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 bic x4, x4, x30, lsr #7
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x29
 umulh x8, x16, x30
 umulh x9, x17, x30
 umulh x10, x29, x30
 mul x12, x17, x29
 umulh x13, x17, x29
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x29
 adds x6, x6, x12
 mul x12, x16, x30
 adcs x7, x7, x12
 mul x12, x17, x30
 adcs x8, x8, x12
 mul x12, x29, x30
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x16, x16
 umulh x12, x16, x16
 mul x13, x17, x17
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x17, x17
 mul x13, x29, x29
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x29, x29
 mul x13, x30, x30
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x30, x30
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
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 ld64b x8, [x23]
 csel x12, x13, x12, cs
 adc x13, x14, xzr
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x20, [x9]
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x20, [x10]
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x20, [x11]
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 add x7, x19, x13, lsl #6
 ld64b x8, [x7]
 ld64b x20, [x19]
 umulh x11, x16, x23
 madd x8, x16, x24, x8
 add x8, x8, x11
 umulh x13, x16, x24
 madd x9, x16, x25, x9
 add x9, x9, x13
 umulh x15, x16, x25
 madd x10, x16, x26, x10
 add x10, x10, x15
 umulh x11, x17, x22
 madd x8, x17, x23, x8
 add x8, x8, x11
 umulh x13, x17, x23
 madd x9, x17, x24, x9
 add x9, x9, x13
 umulh x15, x17, x24
 madd x10, x17, x25, x10
 add x10, x10, x15
 umulh x11, x29, x21
 madd x8, x29, x22, x8
 add x8, x8, x11
 umulh x13, x29, x22
 madd x9, x29, x23, x9
 add x9, x9, x13
 umulh x15, x29, x23
 madd x10, x29, x24, x10
 add x10, x10, x15
 umulh x11, x30, x20
 madd x8, x30, x21, x8
 add x8, x8, x11
 umulh x13, x30, x21
 madd x9, x30, x22, x9
 add x9, x9, x13
 umulh x15, x30, x22
 madd x10, x30, x23, x10
 add x10, x10, x15
 ld64b x20, [sp]
 sub x1, x4, x8
 sub x0, x5, x9
 sub x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flp_x0
L_bo_flp_ret_x0:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flm_x0
L_bo_flm_ret_x0:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ldp x16, x17, [sp, #256]
 ldp x29, x30, [sp, #272]
 add x14, x28, #832
 ld64b x0, [x14]
 bfi x0, x16, #6, #52
 ld64b x20, [x0]
 extr x15, x17, x16, #52
 bfi x1, x15, #6, #51
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x29, x17, #39
 bfi x2, x15, #6, #51
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x30, x29, #26
 bfi x3, x15, #6, #51
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 bic x4, x4, x30, lsr #7
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x29
 umulh x8, x16, x30
 umulh x9, x17, x30
 umulh x10, x29, x30
 mul x12, x17, x29
 umulh x13, x17, x29
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x29
 adds x6, x6, x12
 mul x12, x16, x30
 adcs x7, x7, x12
 mul x12, x17, x30
 adcs x8, x8, x12
 mul x12, x29, x30
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x16, x16
 umulh x12, x16, x16
 mul x13, x17, x17
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x17, x17
 mul x13, x29, x29
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x29, x29
 mul x13, x30, x30
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x30, x30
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
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 ld64b x8, [x23]
 csel x12, x13, x12, cs
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 add x7, x19, x13, lsl #6
 ld64b x8, [x7]
 ld64b x20, [x19]
 umulh x11, x0, x23
 madd x8, x0, x24, x8
 add x8, x8, x11
 umulh x13, x0, x24
 madd x9, x0, x25, x9
 add x9, x9, x13
 umulh x15, x0, x25
 madd x10, x0, x26, x10
 add x10, x10, x15
 umulh x11, x1, x22
 madd x8, x1, x23, x8
 add x8, x8, x11
 umulh x13, x1, x23
 madd x9, x1, x24, x9
 add x9, x9, x13
 umulh x15, x1, x24
 madd x10, x1, x25, x10
 add x10, x10, x15
 umulh x11, x2, x21
 madd x8, x2, x22, x8
 add x8, x8, x11
 umulh x13, x2, x22
 madd x9, x2, x23, x9
 add x9, x9, x13
 umulh x15, x2, x23
 madd x10, x2, x24, x10
 add x10, x10, x15
 umulh x11, x3, x20
 madd x8, x3, x21, x8
 add x8, x8, x11
 umulh x13, x3, x21
 madd x9, x3, x22, x9
 add x9, x9, x13
 umulh x15, x3, x22
 madd x10, x3, x23, x10
 add x10, x10, x15
 ld64b x20, [sp]
 sub x1, x4, x8
 sub x0, x5, x9
 sub x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flp_x1
L_bo_flp_ret_x1:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flm_x1
L_bo_flm_ret_x1:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x0, sp, #192
 ld64b x8, [x0]
 mul x0, x8, x12
 umulh x1, x8, x12
 umulh x2, x9, x12
 umulh x3, x10, x12
 umulh x4, x11, x12
 mul x18, x9, x12
 adds x1, x1, x18
 mul x18, x10, x12
 adcs x2, x2, x18
 mul x18, x11, x12
 adcs x3, x3, x18
 mul x18, x11, x13
 adcs x4, x4, x18
 adc x5, xzr, xzr
 mul x18, x8, x13
 adds x1, x1, x18
 mul x18, x9, x13
 adcs x2, x2, x18
 mul x18, x10, x13
 adcs x3, x3, x18
 umulh x18, x10, x13
 adcs x4, x4, x18
 umulh x18, x11, x13
 adc x5, x5, x18
 umulh x18, x8, x13
 adds x2, x2, x18
 umulh x18, x9, x13
 adcs x3, x3, x18
 mul x18, x10, x14
 adcs x4, x4, x18
 mul x18, x11, x14
 adcs x5, x5, x18
 adc x6, xzr, xzr
 mul x18, x8, x14
 adds x2, x2, x18
 mul x18, x9, x14
 adcs x3, x3, x18
 umulh x18, x9, x14
 adcs x4, x4, x18
 umulh x18, x10, x14
 adcs x5, x5, x18
 umulh x18, x11, x14
 adc x6, x6, x18
 umulh x18, x8, x14
 adds x3, x3, x18
 mul x18, x9, x15
 adcs x4, x4, x18
 mul x18, x10, x15
 adcs x5, x5, x18
 mul x18, x11, x15
 adcs x6, x6, x18
 adc x7, xzr, xzr
 mul x18, x8, x15
 adds x3, x3, x18
 umulh x18, x8, x15
 adcs x4, x4, x18
 umulh x18, x9, x15
 adcs x5, x5, x18
 umulh x18, x10, x15
 adcs x6, x6, x18
 umulh x18, x11, x15
 adc x7, x7, x18
 subs x29, x0, x0, lsl #32
 adds x1, x1, x0, lsl #32
 extr x12, x1, x0, #32
 adcs x2, x2, x12
 extr x13, x2, x1, #32
 adcs x3, x3, x13
 adcs x20, x0, x1
 adcs x21, x1, x2
 adcs x22, x2, xzr
 adc x23, xzr, xzr
 adds x3, x3, x29
 extr x30, x3, x2, #32
 lsr x29, x3, #32
 adcs x20, x20, x30
 adcs x21, x21, x29
 adcs x22, x22, x3
 adc x23, x23, x3
 cmp x0, x0, lsl #32
 sbcs x20, x20, x12
 sbcs x21, x21, x13
 sbcs x22, x22, x30
 sbc x23, x23, x29
 adds x16, x20, x4
 adcs x17, x21, x5
 adcs x29, x22, x6
 adcs x30, x23, x7
 b.cc L_bo_a_ze1_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bo_a_ze1_ok:
 subs x0, x16, x8
 sbcs x1, x17, x9
 sbcs x2, x29, x10
 sbcs x3, x30, x11
 b.cs L_bo_a_zo1_ok
 subs x0, x0, #1
 adcs x1, x1, x24
 adcs x2, x2, xzr
 adcs x3, x3, x25
 b.cs L_bo_a_zo1_ok
 subs x0, x0, #1
 adcs x1, x1, x24
 adcs x2, x2, xzr
 adc x3, x3, x25
L_bo_a_zo1_ok:
 stp x0, x1, [sp, #256]
 stp x2, x3, [sp, #272]
 add x14, x28, #896
 ld64b x0, [x14]
 bfi x0, x16, #6, #52
 ld64b x20, [x0]
 extr x15, x17, x16, #52
 bfi x1, x15, #6, #51
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x29, x17, #39
 bfi x2, x15, #6, #51
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x30, x29, #26
 bfi x3, x15, #6, #51
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 bic x4, x4, x30, lsr #7
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x29
 umulh x8, x16, x30
 umulh x9, x17, x30
 umulh x10, x29, x30
 mul x12, x17, x29
 umulh x13, x17, x29
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x29
 adds x6, x6, x12
 mul x12, x16, x30
 adcs x7, x7, x12
 mul x12, x17, x30
 adcs x8, x8, x12
 mul x12, x29, x30
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x16, x16
 umulh x12, x16, x16
 mul x13, x17, x17
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x17, x17
 mul x13, x29, x29
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x29, x29
 mul x13, x30, x30
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x30, x30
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
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 ld64b x8, [x23]
 csel x12, x13, x12, cs
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 add x7, x19, x13, lsl #6
 ld64b x8, [x7]
 ld64b x20, [x19]
 umulh x11, x0, x23
 madd x8, x0, x24, x8
 add x8, x8, x11
 umulh x13, x0, x24
 madd x9, x0, x25, x9
 add x9, x9, x13
 umulh x15, x0, x25
 madd x10, x0, x26, x10
 add x10, x10, x15
 umulh x11, x1, x22
 madd x8, x1, x23, x8
 add x8, x8, x11
 umulh x13, x1, x23
 madd x9, x1, x24, x9
 add x9, x9, x13
 umulh x15, x1, x24
 madd x10, x1, x25, x10
 add x10, x10, x15
 umulh x11, x2, x21
 madd x8, x2, x22, x8
 add x8, x8, x11
 umulh x13, x2, x22
 madd x9, x2, x23, x9
 add x9, x9, x13
 umulh x15, x2, x23
 madd x10, x2, x24, x10
 add x10, x10, x15
 umulh x11, x3, x20
 madd x8, x3, x21, x8
 add x8, x8, x11
 umulh x13, x3, x21
 madd x9, x3, x22, x9
 add x9, x9, x13
 umulh x15, x3, x22
 madd x10, x3, x23, x10
 add x10, x10, x15
 ld64b x20, [sp]
 sub x1, x4, x8
 sub x0, x5, x9
 sub x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flp_x2
L_bo_flp_ret_x2:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flm_x2
L_bo_flm_ret_x2:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ldp x16, x17, [sp, #256]
 ldp x29, x30, [sp, #272]
 add x14, x28, #960
 ld64b x0, [x14]
 bfi x0, x16, #6, #52
 ld64b x20, [x0]
 extr x15, x17, x16, #52
 bfi x1, x15, #6, #51
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x29, x17, #39
 bfi x2, x15, #6, #51
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x30, x29, #26
 bfi x3, x15, #6, #51
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 bic x4, x4, x30, lsr #7
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x29
 umulh x8, x16, x30
 umulh x9, x17, x30
 umulh x10, x29, x30
 mul x12, x17, x29
 umulh x13, x17, x29
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x29
 adds x6, x6, x12
 mul x12, x16, x30
 adcs x7, x7, x12
 mul x12, x17, x30
 adcs x8, x8, x12
 mul x12, x29, x30
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x16, x16
 umulh x12, x16, x16
 mul x13, x17, x17
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x17, x17
 mul x13, x29, x29
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x29, x29
 mul x13, x30, x30
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x30, x30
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
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 ld64b x8, [x23]
 csel x12, x13, x12, cs
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 add x7, x19, x13, lsl #6
 ld64b x8, [x7]
 ld64b x20, [x19]
 umulh x11, x0, x23
 madd x8, x0, x24, x8
 add x8, x8, x11
 umulh x13, x0, x24
 madd x9, x0, x25, x9
 add x9, x9, x13
 umulh x15, x0, x25
 madd x10, x0, x26, x10
 add x10, x10, x15
 umulh x11, x1, x22
 madd x8, x1, x23, x8
 add x8, x8, x11
 umulh x13, x1, x23
 madd x9, x1, x24, x9
 add x9, x9, x13
 umulh x15, x1, x24
 madd x10, x1, x25, x10
 add x10, x10, x15
 umulh x11, x2, x21
 madd x8, x2, x22, x8
 add x8, x8, x11
 umulh x13, x2, x22
 madd x9, x2, x23, x9
 add x9, x9, x13
 umulh x15, x2, x23
 madd x10, x2, x24, x10
 add x10, x10, x15
 umulh x11, x3, x20
 madd x8, x3, x21, x8
 add x8, x8, x11
 umulh x13, x3, x21
 madd x9, x3, x22, x9
 add x9, x9, x13
 umulh x15, x3, x22
 madd x10, x3, x23, x10
 add x10, x10, x15
 ld64b x20, [sp]
 sub x1, x4, x8
 sub x0, x5, x9
 sub x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flp_x3
L_bo_flp_ret_x3:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flm_x3
L_bo_flm_ret_x3:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x18, x26, #64
 ld64b x0, [x18]
 ldp x20, x21, [sp, #96]
 ldp x22, x23, [sp, #112]
 mul x8, x20, x4
 umulh x9, x20, x4
 umulh x10, x21, x4
 umulh x11, x22, x4
 umulh x12, x23, x4
 mul x18, x21, x4
 adds x9, x9, x18
 mul x18, x22, x4
 adcs x10, x10, x18
 mul x18, x23, x4
 adcs x11, x11, x18
 mul x18, x23, x5
 adcs x12, x12, x18
 adc x13, xzr, xzr
 mul x18, x20, x5
 adds x9, x9, x18
 mul x18, x21, x5
 adcs x10, x10, x18
 mul x18, x22, x5
 adcs x11, x11, x18
 umulh x18, x22, x5
 adcs x12, x12, x18
 umulh x18, x23, x5
 adc x13, x13, x18
 umulh x18, x20, x5
 adds x10, x10, x18
 umulh x18, x21, x5
 adcs x11, x11, x18
 mul x18, x22, x6
 adcs x12, x12, x18
 mul x18, x23, x6
 adcs x13, x13, x18
 adc x14, xzr, xzr
 mul x18, x20, x6
 adds x10, x10, x18
 mul x18, x21, x6
 adcs x11, x11, x18
 umulh x18, x21, x6
 adcs x12, x12, x18
 umulh x18, x22, x6
 adcs x13, x13, x18
 umulh x18, x23, x6
 adc x14, x14, x18
 umulh x18, x20, x6
 adds x11, x11, x18
 mul x18, x21, x7
 adcs x12, x12, x18
 mul x18, x22, x7
 adcs x13, x13, x18
 mul x18, x23, x7
 adcs x14, x14, x18
 adc x15, xzr, xzr
 mul x18, x20, x7
 adds x11, x11, x18
 umulh x18, x20, x7
 adcs x12, x12, x18
 umulh x18, x21, x7
 adcs x13, x13, x18
 umulh x18, x22, x7
 adcs x14, x14, x18
 umulh x18, x23, x7
 adc x15, x15, x18
 subs x29, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x4, x9, x8, #32
 adcs x10, x10, x4
 extr x5, x10, x9, #32
 adcs x11, x11, x5
 adcs x0, x8, x9
 adcs x1, x9, x10
 adcs x2, x10, xzr
 adc x3, xzr, xzr
 adds x11, x11, x29
 extr x30, x11, x10, #32
 lsr x29, x11, #32
 adcs x0, x0, x30
 adcs x1, x1, x29
 adcs x2, x2, x11
 adc x3, x3, x11
 cmp x8, x8, lsl #32
 sbcs x0, x0, x4
 sbcs x1, x1, x5
 sbcs x2, x2, x30
 sbc x3, x3, x29
 adds x12, x0, x12
 adcs x13, x1, x13
 adcs x14, x2, x14
 adcs x15, x3, x15
 b.cc L_bo_b_bp_ok
 adds x12, x12, #1
 sbcs x13, x13, x24
 sbcs x14, x14, xzr
 sbc x15, x15, x25
L_bo_b_bp_ok:
 stp x12, x13, [sp, #96]
 stp x14, x15, [sp, #112]
 ldp x0, x1, [x26, #64]
 ldp x2, x3, [x26, #80]
 mul x4, x20, x0
 umulh x5, x20, x0
 umulh x6, x21, x0
 umulh x7, x22, x0
 umulh x8, x23, x0
 mul x18, x21, x0
 adds x5, x5, x18
 mul x18, x22, x0
 adcs x6, x6, x18
 mul x18, x23, x0
 adcs x7, x7, x18
 mul x18, x23, x1
 adcs x8, x8, x18
 adc x9, xzr, xzr
 mul x18, x20, x1
 adds x5, x5, x18
 mul x18, x21, x1
 adcs x6, x6, x18
 mul x18, x22, x1
 adcs x7, x7, x18
 umulh x18, x22, x1
 adcs x8, x8, x18
 umulh x18, x23, x1
 adc x9, x9, x18
 umulh x18, x20, x1
 adds x6, x6, x18
 umulh x18, x21, x1
 adcs x7, x7, x18
 mul x18, x22, x2
 adcs x8, x8, x18
 mul x18, x23, x2
 adcs x9, x9, x18
 adc x10, xzr, xzr
 mul x18, x20, x2
 adds x6, x6, x18
 mul x18, x21, x2
 adcs x7, x7, x18
 umulh x18, x21, x2
 adcs x8, x8, x18
 umulh x18, x22, x2
 adcs x9, x9, x18
 umulh x18, x23, x2
 adc x10, x10, x18
 umulh x18, x20, x2
 adds x7, x7, x18
 mul x18, x21, x3
 adcs x8, x8, x18
 mul x18, x22, x3
 adcs x9, x9, x18
 mul x18, x23, x3
 adcs x10, x10, x18
 adc x11, xzr, xzr
 mul x18, x20, x3
 adds x7, x7, x18
 umulh x18, x20, x3
 adcs x8, x8, x18
 umulh x18, x21, x3
 adcs x9, x9, x18
 umulh x18, x22, x3
 adcs x10, x10, x18
 umulh x18, x23, x3
 adc x11, x11, x18
 subs x29, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x29
 extr x30, x7, x6, #32
 lsr x29, x7, #32
 adcs x12, x12, x30
 adcs x13, x13, x29
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x30
 sbc x15, x15, x29
 adds x20, x12, x8
 adcs x21, x13, x9
 adcs x22, x14, x10
 adcs x23, x15, x11
 b.cc L_bo_b_ip2_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bo_b_ip2_ok:
 ldp x0, x1, [x26, #160]
 ldp x2, x3, [x26, #176]
 mul x4, x20, x0
 umulh x5, x20, x0
 umulh x6, x21, x0
 umulh x7, x22, x0
 umulh x8, x23, x0
 mul x18, x21, x0
 adds x5, x5, x18
 mul x18, x22, x0
 adcs x6, x6, x18
 mul x18, x23, x0
 adcs x7, x7, x18
 mul x18, x23, x1
 adcs x8, x8, x18
 adc x9, xzr, xzr
 mul x18, x20, x1
 adds x5, x5, x18
 mul x18, x21, x1
 adcs x6, x6, x18
 mul x18, x22, x1
 adcs x7, x7, x18
 umulh x18, x22, x1
 adcs x8, x8, x18
 umulh x18, x23, x1
 adc x9, x9, x18
 umulh x18, x20, x1
 adds x6, x6, x18
 umulh x18, x21, x1
 adcs x7, x7, x18
 mul x18, x22, x2
 adcs x8, x8, x18
 mul x18, x23, x2
 adcs x9, x9, x18
 adc x10, xzr, xzr
 mul x18, x20, x2
 adds x6, x6, x18
 mul x18, x21, x2
 adcs x7, x7, x18
 umulh x18, x21, x2
 adcs x8, x8, x18
 umulh x18, x22, x2
 adcs x9, x9, x18
 umulh x18, x23, x2
 adc x10, x10, x18
 umulh x18, x20, x2
 adds x7, x7, x18
 mul x18, x21, x3
 adcs x8, x8, x18
 mul x18, x22, x3
 adcs x9, x9, x18
 mul x18, x23, x3
 adcs x10, x10, x18
 adc x11, xzr, xzr
 mul x18, x20, x3
 adds x7, x7, x18
 umulh x18, x20, x3
 adcs x8, x8, x18
 umulh x18, x21, x3
 adcs x9, x9, x18
 umulh x18, x22, x3
 adcs x10, x10, x18
 umulh x18, x23, x3
 adc x11, x11, x18
 subs x29, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x29
 extr x30, x7, x6, #32
 lsr x29, x7, #32
 adcs x12, x12, x30
 adcs x13, x13, x29
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x30
 sbc x15, x15, x29
 adds x16, x12, x8
 adcs x17, x13, x9
 adcs x29, x14, x10
 adcs x30, x15, x11
 b.cc L_bo_b_ipe_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bo_b_ipe_ok:
 stp x16, x17, [sp, #160]
 stp x29, x30, [sp, #176]
 add x8, x28, #640
 ld64b x0, [x8]
 bfi x0, x20, #6, #43
 ld64b x8, [x0]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 extr x6, x21, x20, #43
 bfi x1, x6, #6, #43
 ld64b x8, [x1]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 extr x6, x22, x21, #22
 bfi x2, x6, #6, #43
 ld64b x8, [x2]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 ubfx x6, x22, #1, #43
 bfi x3, x6, #6, #43
 ld64b x8, [x3]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 extr x6, x23, x22, #44
 bfi x4, x6, #6, #43
 ld64b x8, [x4]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 bic x5, x5, x23, lsr #17
 ld64b x8, [x5]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, x18, xzr
 add x6, x28, x18, lsl #6
 ld64b x8, [x6]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 b.cc L_bo_b_ipo_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bo_b_ipo_ok:
 stp x16, x17, [sp, #192]
 stp x29, x30, [sp, #208]
 add x18, x19, #128
 ld64b x20, [x18]
 orr x20, x20, #0x2000000000000000
 orr x21, x21, #0x2000000000000000
 orr x22, x22, #0x2000000000000000
 orr x23, x23, #0x2000000000000000
 orr x24, x24, #0x2000000000000000
 ld64b x8, [x20]
 ld64b x0, [x21]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, xzr, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x17, xzr, xzr
 ld64b x0, [x22]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, x16, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x17, x17, xzr
 ld64b x0, [x23]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, x16, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x17, x17, xzr
 ld64b x0, [x24]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, x16, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x17, x17, xzr
 ldp x24, x25, [sp, #32]
 add x18, x28, x16, lsl #6
 ld64b x0, [x18]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 b.cc L_bo_b_L_a_ok
 adds x8, x8, #1
 sbcs x9, x9, x24
 sbcs x10, x10, xzr
 sbc x11, x11, x25
L_bo_b_L_a_ok:
 add x18, x28, x17, lsl #6
 ld64b x0, [x18]
 adds x12, x12, x0
 adcs x13, x13, x1
 adcs x14, x14, x2
 adcs x15, x15, x3
 b.cc L_bo_b_L_b_ok
 adds x12, x12, #1
 sbcs x13, x13, x24
 sbcs x14, x14, xzr
 sbc x15, x15, x25
L_bo_b_L_b_ok:
 stp x12, x13, [sp, #224]
 stp x14, x15, [sp, #240]
 ldp x20, x21, [sp, #160]
 ldp x22, x23, [sp, #176]
 mul x0, x20, x8
 umulh x1, x20, x8
 umulh x2, x21, x8
 umulh x3, x22, x8
 umulh x4, x23, x8
 mul x18, x21, x8
 adds x1, x1, x18
 mul x18, x22, x8
 adcs x2, x2, x18
 mul x18, x23, x8
 adcs x3, x3, x18
 mul x18, x23, x9
 adcs x4, x4, x18
 adc x5, xzr, xzr
 mul x18, x20, x9
 adds x1, x1, x18
 mul x18, x21, x9
 adcs x2, x2, x18
 mul x18, x22, x9
 adcs x3, x3, x18
 umulh x18, x22, x9
 adcs x4, x4, x18
 umulh x18, x23, x9
 adc x5, x5, x18
 umulh x18, x20, x9
 adds x2, x2, x18
 umulh x18, x21, x9
 adcs x3, x3, x18
 mul x18, x22, x10
 adcs x4, x4, x18
 mul x18, x23, x10
 adcs x5, x5, x18
 adc x6, xzr, xzr
 mul x18, x20, x10
 adds x2, x2, x18
 mul x18, x21, x10
 adcs x3, x3, x18
 umulh x18, x21, x10
 adcs x4, x4, x18
 umulh x18, x22, x10
 adcs x5, x5, x18
 umulh x18, x23, x10
 adc x6, x6, x18
 umulh x18, x20, x10
 adds x3, x3, x18
 mul x18, x21, x11
 adcs x4, x4, x18
 mul x18, x22, x11
 adcs x5, x5, x18
 mul x18, x23, x11
 adcs x6, x6, x18
 adc x7, xzr, xzr
 mul x18, x20, x11
 adds x3, x3, x18
 umulh x18, x20, x11
 adcs x4, x4, x18
 umulh x18, x21, x11
 adcs x5, x5, x18
 umulh x18, x22, x11
 adcs x6, x6, x18
 umulh x18, x23, x11
 adc x7, x7, x18
 subs x29, x0, x0, lsl #32
 adds x1, x1, x0, lsl #32
 extr x8, x1, x0, #32
 adcs x2, x2, x8
 extr x9, x2, x1, #32
 adcs x3, x3, x9
 adcs x12, x0, x1
 adcs x13, x1, x2
 adcs x14, x2, xzr
 adc x15, xzr, xzr
 adds x3, x3, x29
 extr x30, x3, x2, #32
 lsr x29, x3, #32
 adcs x12, x12, x30
 adcs x13, x13, x29
 adcs x14, x14, x3
 adc x15, x15, x3
 cmp x0, x0, lsl #32
 sbcs x12, x12, x8
 sbcs x13, x13, x9
 sbcs x14, x14, x30
 sbc x15, x15, x29
 adds x16, x12, x4
 adcs x17, x13, x5
 adcs x29, x14, x6
 adcs x30, x15, x7
 b.cc L_bo_b_ze0_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bo_b_ze0_ok:
 subs x0, x16, x20
 sbcs x1, x17, x21
 sbcs x2, x29, x22
 sbcs x3, x30, x23
 b.cs L_bo_b_zo0_ok
 subs x0, x0, #1
 adcs x1, x1, x24
 adcs x2, x2, xzr
 adcs x3, x3, x25
 b.cs L_bo_b_zo0_ok
 subs x0, x0, #1
 adcs x1, x1, x24
 adcs x2, x2, xzr
 adc x3, x3, x25
L_bo_b_zo0_ok:
 stp x0, x1, [sp, #256]
 stp x2, x3, [sp, #272]
 add x14, x28, #1024
 ld64b x0, [x14]
 bfi x0, x16, #6, #52
 ld64b x20, [x0]
 extr x15, x17, x16, #52
 bfi x1, x15, #6, #51
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x29, x17, #39
 bfi x2, x15, #6, #51
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x30, x29, #26
 bfi x3, x15, #6, #51
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 bic x4, x4, x30, lsr #7
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x29
 umulh x8, x16, x30
 umulh x9, x17, x30
 umulh x10, x29, x30
 mul x12, x17, x29
 umulh x13, x17, x29
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x29
 adds x6, x6, x12
 mul x12, x16, x30
 adcs x7, x7, x12
 mul x12, x17, x30
 adcs x8, x8, x12
 mul x12, x29, x30
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x16, x16
 umulh x12, x16, x16
 mul x13, x17, x17
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x17, x17
 mul x13, x29, x29
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x29, x29
 mul x13, x30, x30
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x30, x30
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
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 ld64b x8, [x23]
 csel x12, x13, x12, cs
 adc x13, x14, xzr
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x20, [x9]
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x20, [x10]
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x20, [x11]
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 add x7, x19, x13, lsl #6
 ld64b x8, [x7]
 ld64b x20, [x19]
 umulh x11, x16, x23
 madd x8, x16, x24, x8
 add x8, x8, x11
 umulh x13, x16, x24
 madd x9, x16, x25, x9
 add x9, x9, x13
 umulh x15, x16, x25
 madd x10, x16, x26, x10
 add x10, x10, x15
 umulh x11, x17, x22
 madd x8, x17, x23, x8
 add x8, x8, x11
 umulh x13, x17, x23
 madd x9, x17, x24, x9
 add x9, x9, x13
 umulh x15, x17, x24
 madd x10, x17, x25, x10
 add x10, x10, x15
 umulh x11, x29, x21
 madd x8, x29, x22, x8
 add x8, x8, x11
 umulh x13, x29, x22
 madd x9, x29, x23, x9
 add x9, x9, x13
 umulh x15, x29, x23
 madd x10, x29, x24, x10
 add x10, x10, x15
 umulh x11, x30, x20
 madd x8, x30, x21, x8
 add x8, x8, x11
 umulh x13, x30, x21
 madd x9, x30, x22, x9
 add x9, x9, x13
 umulh x15, x30, x22
 madd x10, x30, x23, x10
 add x10, x10, x15
 ld64b x20, [sp]
 sub x1, x4, x8
 sub x0, x5, x9
 sub x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flp_x4
L_bo_flp_ret_x4:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flm_x4
L_bo_flm_ret_x4:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ldp x16, x17, [sp, #256]
 ldp x29, x30, [sp, #272]
 add x14, x28, #1088
 ld64b x0, [x14]
 bfi x0, x16, #6, #52
 ld64b x20, [x0]
 extr x15, x17, x16, #52
 bfi x1, x15, #6, #51
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x29, x17, #39
 bfi x2, x15, #6, #51
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x30, x29, #26
 bfi x3, x15, #6, #51
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 bic x4, x4, x30, lsr #7
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x29
 umulh x8, x16, x30
 umulh x9, x17, x30
 umulh x10, x29, x30
 mul x12, x17, x29
 umulh x13, x17, x29
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x29
 adds x6, x6, x12
 mul x12, x16, x30
 adcs x7, x7, x12
 mul x12, x17, x30
 adcs x8, x8, x12
 mul x12, x29, x30
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x16, x16
 umulh x12, x16, x16
 mul x13, x17, x17
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x17, x17
 mul x13, x29, x29
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x29, x29
 mul x13, x30, x30
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x30, x30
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
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 ld64b x8, [x23]
 csel x12, x13, x12, cs
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 add x7, x19, x13, lsl #6
 ld64b x8, [x7]
 ld64b x20, [x19]
 umulh x11, x0, x23
 madd x8, x0, x24, x8
 add x8, x8, x11
 umulh x13, x0, x24
 madd x9, x0, x25, x9
 add x9, x9, x13
 umulh x15, x0, x25
 madd x10, x0, x26, x10
 add x10, x10, x15
 umulh x11, x1, x22
 madd x8, x1, x23, x8
 add x8, x8, x11
 umulh x13, x1, x23
 madd x9, x1, x24, x9
 add x9, x9, x13
 umulh x15, x1, x24
 madd x10, x1, x25, x10
 add x10, x10, x15
 umulh x11, x2, x21
 madd x8, x2, x22, x8
 add x8, x8, x11
 umulh x13, x2, x22
 madd x9, x2, x23, x9
 add x9, x9, x13
 umulh x15, x2, x23
 madd x10, x2, x24, x10
 add x10, x10, x15
 umulh x11, x3, x20
 madd x8, x3, x21, x8
 add x8, x8, x11
 umulh x13, x3, x21
 madd x9, x3, x22, x9
 add x9, x9, x13
 umulh x15, x3, x22
 madd x10, x3, x23, x10
 add x10, x10, x15
 ld64b x20, [sp]
 sub x1, x4, x8
 sub x0, x5, x9
 sub x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flp_x5
L_bo_flp_ret_x5:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flm_x5
L_bo_flm_ret_x5:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x0, sp, #192
 ld64b x8, [x0]
 mul x0, x8, x12
 umulh x1, x8, x12
 umulh x2, x9, x12
 umulh x3, x10, x12
 umulh x4, x11, x12
 mul x18, x9, x12
 adds x1, x1, x18
 mul x18, x10, x12
 adcs x2, x2, x18
 mul x18, x11, x12
 adcs x3, x3, x18
 mul x18, x11, x13
 adcs x4, x4, x18
 adc x5, xzr, xzr
 mul x18, x8, x13
 adds x1, x1, x18
 mul x18, x9, x13
 adcs x2, x2, x18
 mul x18, x10, x13
 adcs x3, x3, x18
 umulh x18, x10, x13
 adcs x4, x4, x18
 umulh x18, x11, x13
 adc x5, x5, x18
 umulh x18, x8, x13
 adds x2, x2, x18
 umulh x18, x9, x13
 adcs x3, x3, x18
 mul x18, x10, x14
 adcs x4, x4, x18
 mul x18, x11, x14
 adcs x5, x5, x18
 adc x6, xzr, xzr
 mul x18, x8, x14
 adds x2, x2, x18
 mul x18, x9, x14
 adcs x3, x3, x18
 umulh x18, x9, x14
 adcs x4, x4, x18
 umulh x18, x10, x14
 adcs x5, x5, x18
 umulh x18, x11, x14
 adc x6, x6, x18
 umulh x18, x8, x14
 adds x3, x3, x18
 mul x18, x9, x15
 adcs x4, x4, x18
 mul x18, x10, x15
 adcs x5, x5, x18
 mul x18, x11, x15
 adcs x6, x6, x18
 adc x7, xzr, xzr
 mul x18, x8, x15
 adds x3, x3, x18
 umulh x18, x8, x15
 adcs x4, x4, x18
 umulh x18, x9, x15
 adcs x5, x5, x18
 umulh x18, x10, x15
 adcs x6, x6, x18
 umulh x18, x11, x15
 adc x7, x7, x18
 subs x29, x0, x0, lsl #32
 adds x1, x1, x0, lsl #32
 extr x12, x1, x0, #32
 adcs x2, x2, x12
 extr x13, x2, x1, #32
 adcs x3, x3, x13
 adcs x20, x0, x1
 adcs x21, x1, x2
 adcs x22, x2, xzr
 adc x23, xzr, xzr
 adds x3, x3, x29
 extr x30, x3, x2, #32
 lsr x29, x3, #32
 adcs x20, x20, x30
 adcs x21, x21, x29
 adcs x22, x22, x3
 adc x23, x23, x3
 cmp x0, x0, lsl #32
 sbcs x20, x20, x12
 sbcs x21, x21, x13
 sbcs x22, x22, x30
 sbc x23, x23, x29
 adds x16, x20, x4
 adcs x17, x21, x5
 adcs x29, x22, x6
 adcs x30, x23, x7
 b.cc L_bo_b_ze1_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bo_b_ze1_ok:
 subs x0, x16, x8
 sbcs x1, x17, x9
 sbcs x2, x29, x10
 sbcs x3, x30, x11
 b.cs L_bo_b_zo1_ok
 subs x0, x0, #1
 adcs x1, x1, x24
 adcs x2, x2, xzr
 adcs x3, x3, x25
 b.cs L_bo_b_zo1_ok
 subs x0, x0, #1
 adcs x1, x1, x24
 adcs x2, x2, xzr
 adc x3, x3, x25
L_bo_b_zo1_ok:
 stp x0, x1, [sp, #256]
 stp x2, x3, [sp, #272]
 add x14, x28, #1152
 ld64b x0, [x14]
 bfi x0, x16, #6, #52
 ld64b x20, [x0]
 extr x15, x17, x16, #52
 bfi x1, x15, #6, #51
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x29, x17, #39
 bfi x2, x15, #6, #51
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x30, x29, #26
 bfi x3, x15, #6, #51
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 bic x4, x4, x30, lsr #7
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x29
 umulh x8, x16, x30
 umulh x9, x17, x30
 umulh x10, x29, x30
 mul x12, x17, x29
 umulh x13, x17, x29
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x29
 adds x6, x6, x12
 mul x12, x16, x30
 adcs x7, x7, x12
 mul x12, x17, x30
 adcs x8, x8, x12
 mul x12, x29, x30
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x16, x16
 umulh x12, x16, x16
 mul x13, x17, x17
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x17, x17
 mul x13, x29, x29
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x29, x29
 mul x13, x30, x30
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x30, x30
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
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 ld64b x8, [x23]
 csel x12, x13, x12, cs
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 add x7, x19, x13, lsl #6
 ld64b x8, [x7]
 ld64b x20, [x19]
 umulh x11, x0, x23
 madd x8, x0, x24, x8
 add x8, x8, x11
 umulh x13, x0, x24
 madd x9, x0, x25, x9
 add x9, x9, x13
 umulh x15, x0, x25
 madd x10, x0, x26, x10
 add x10, x10, x15
 umulh x11, x1, x22
 madd x8, x1, x23, x8
 add x8, x8, x11
 umulh x13, x1, x23
 madd x9, x1, x24, x9
 add x9, x9, x13
 umulh x15, x1, x24
 madd x10, x1, x25, x10
 add x10, x10, x15
 umulh x11, x2, x21
 madd x8, x2, x22, x8
 add x8, x8, x11
 umulh x13, x2, x22
 madd x9, x2, x23, x9
 add x9, x9, x13
 umulh x15, x2, x23
 madd x10, x2, x24, x10
 add x10, x10, x15
 umulh x11, x3, x20
 madd x8, x3, x21, x8
 add x8, x8, x11
 umulh x13, x3, x21
 madd x9, x3, x22, x9
 add x9, x9, x13
 umulh x15, x3, x22
 madd x10, x3, x23, x10
 add x10, x10, x15
 ld64b x20, [sp]
 sub x1, x4, x8
 sub x0, x5, x9
 sub x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flp_x6
L_bo_flp_ret_x6:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flm_x6
L_bo_flm_ret_x6:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ldp x16, x17, [sp, #256]
 ldp x29, x30, [sp, #272]
 add x14, x28, #1216
 ld64b x0, [x14]
 bfi x0, x16, #6, #52
 ld64b x20, [x0]
 extr x15, x17, x16, #52
 bfi x1, x15, #6, #51
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x29, x17, #39
 bfi x2, x15, #6, #51
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 extr x15, x30, x29, #26
 bfi x3, x15, #6, #51
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 bic x4, x4, x30, lsr #7
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adc x22, x22, x10
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x29
 umulh x8, x16, x30
 umulh x9, x17, x30
 umulh x10, x29, x30
 mul x12, x17, x29
 umulh x13, x17, x29
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x29
 adds x6, x6, x12
 mul x12, x16, x30
 adcs x7, x7, x12
 mul x12, x17, x30
 adcs x8, x8, x12
 mul x12, x29, x30
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x16, x16
 umulh x12, x16, x16
 mul x13, x17, x17
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x17, x17
 mul x13, x29, x29
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x29, x29
 mul x13, x30, x30
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x30, x30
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
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 ld64b x8, [x23]
 csel x12, x13, x12, cs
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 add x7, x19, x13, lsl #6
 ld64b x8, [x7]
 ld64b x20, [x19]
 umulh x11, x0, x23
 madd x8, x0, x24, x8
 add x8, x8, x11
 umulh x13, x0, x24
 madd x9, x0, x25, x9
 add x9, x9, x13
 umulh x15, x0, x25
 madd x10, x0, x26, x10
 add x10, x10, x15
 umulh x11, x1, x22
 madd x8, x1, x23, x8
 add x8, x8, x11
 umulh x13, x1, x23
 madd x9, x1, x24, x9
 add x9, x9, x13
 umulh x15, x1, x24
 madd x10, x1, x25, x10
 add x10, x10, x15
 umulh x11, x2, x21
 madd x8, x2, x22, x8
 add x8, x8, x11
 umulh x13, x2, x22
 madd x9, x2, x23, x9
 add x9, x9, x13
 umulh x15, x2, x23
 madd x10, x2, x24, x10
 add x10, x10, x15
 umulh x11, x3, x20
 madd x8, x3, x21, x8
 add x8, x8, x11
 umulh x13, x3, x21
 madd x9, x3, x22, x9
 add x9, x9, x13
 umulh x15, x3, x22
 madd x10, x3, x23, x10
 add x10, x10, x15
 ld64b x20, [sp]
 sub x1, x4, x8
 sub x0, x5, x9
 sub x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flp_x7
L_bo_flp_ret_x7:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bo_flm_x7
L_bo_flm_ret_x7:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 sub x19, x19, #512
 sub x26, x26, #192
 subs x27, x27, #1
 stp x26, x27, [sp, #48]
 b.ne L_bo_y_loop
.globl L_bo_done
L_bo_done:
 ldr x12, [sp, #136]
 add x11, sp, #64
 ld64b x0, [x11]
 st64b x0, [x12]
 ldp x29, x30, [sp, #416]
 ldp x27, x28, [sp, #400]
 ldp x25, x26, [sp, #384]
 ldp x23, x24, [sp, #368]
 ldp x21, x22, [sp, #352]
 ldp x19, x20, [sp, #336]
 add sp, sp, #640
 ret
.globl L_bo_flush_common
L_bo_flush_common:
 add x15, sp, #512
 st64b x0, [x15]
 stp x8, x9, [sp, #432]
 stp x10, x12, [sp, #448]
 stp x18, x30, [sp, #320]
 sub x2, x14, #16384
 str x2, [x12]
 ubfx x1, x2, #15, #36
 ldr x0, [sp, #128]
 bl tx_col_sched_p256
 ldp x18, x30, [sp, #320]
 ldp x10, x12, [sp, #448]
 ldp x8, x9, [sp, #432]
 add x15, sp, #512
 ld64b x0, [x15]
 ldadd x23, x14, [x12]
 ret
L_bo_flp_x0:
 bl L_bo_flush_common
 b L_bo_flp_ret_x0
L_bo_flm_x0:
 bl L_bo_flush_common
 b L_bo_flm_ret_x0
L_bo_flp_x1:
 bl L_bo_flush_common
 b L_bo_flp_ret_x1
L_bo_flm_x1:
 bl L_bo_flush_common
 b L_bo_flm_ret_x1
L_bo_flp_x2:
 bl L_bo_flush_common
 b L_bo_flp_ret_x2
L_bo_flm_x2:
 bl L_bo_flush_common
 b L_bo_flm_ret_x2
L_bo_flp_x3:
 bl L_bo_flush_common
 b L_bo_flp_ret_x3
L_bo_flm_x3:
 bl L_bo_flush_common
 b L_bo_flm_ret_x3
L_bo_flp_x4:
 bl L_bo_flush_common
 b L_bo_flp_ret_x4
L_bo_flm_x4:
 bl L_bo_flush_common
 b L_bo_flm_ret_x4
L_bo_flp_x5:
 bl L_bo_flush_common
 b L_bo_flp_ret_x5
L_bo_flm_x5:
 bl L_bo_flush_common
 b L_bo_flm_ret_x5
L_bo_flp_x6:
 bl L_bo_flush_common
 b L_bo_flp_ret_x6
L_bo_flm_x6:
 bl L_bo_flush_common
 b L_bo_flm_ret_x6
L_bo_flp_x7:
 bl L_bo_flush_common
 b L_bo_flp_ret_x7
L_bo_flm_x7:
 bl L_bo_flush_common
 b L_bo_flm_ret_x7
