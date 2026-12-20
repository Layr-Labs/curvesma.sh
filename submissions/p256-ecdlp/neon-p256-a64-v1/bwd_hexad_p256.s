.text
.p2align 2
.globl bwd_hexad_p256
bwd_hexad_p256:
 sub sp, sp, #576
 stp x19, x20, [sp, #336]
 stp x21, x22, [sp, #352]
 stp x23, x24, [sp, #368]
 stp x25, x26, [sp, #384]
 stp x27, x28, [sp, #400]
 stp x29, x30, [sp, #416]
 ldp x19, x28, [x0, #0]
 ldp x26, x2, [x0, #16]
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
 stp x9, x10, [sp, #96]
 stp x8, x2, [sp, #112]
 ldp x3, x4, [x2, #0]
 ldp x5, x6, [x2, #16]
 stp x3, x4, [sp, #64]
 stp x5, x6, [sp, #80]
 ldp x3, x4, [x28, #-96]
 ldp x5, x6, [x28, #-80]
 stp x3, x4, [sp, #160]
 stp x5, x6, [sp, #176]
 ldp x3, x4, [x28, #-128]
 ldp x5, x6, [x28, #-112]
 stp x3, x4, [sp, #224]
 stp x5, x6, [sp, #240]
 mov x27, x1
 cbz x27, L_bh_done
.globl L_bh_y_loop
L_bh_y_loop:
 add x8, sp, #64
 ld64b x10, [x8]
 ldp x8, x9, [x19, #176]
 orr x8, x8, x14
 orr x9, x9, x15
 stp x8, x9, [sp, #8]
 ld64b x0, [x26]
 mul x8, x10, x0
 umulh x9, x10, x0
 umulh x14, x11, x0
 umulh x15, x12, x0
 umulh x16, x13, x0
 mul x18, x11, x0
 adds x9, x9, x18
 mul x18, x12, x0
 adcs x14, x14, x18
 mul x18, x13, x0
 adcs x15, x15, x18
 mul x18, x13, x1
 adcs x16, x16, x18
 adc x17, xzr, xzr
 mul x18, x10, x1
 adds x9, x9, x18
 mul x18, x11, x1
 adcs x14, x14, x18
 mul x18, x12, x1
 adcs x15, x15, x18
 umulh x18, x12, x1
 adcs x16, x16, x18
 umulh x18, x13, x1
 adc x17, x17, x18
 umulh x18, x10, x1
 adds x14, x14, x18
 umulh x18, x11, x1
 adcs x15, x15, x18
 mul x18, x12, x2
 adcs x16, x16, x18
 mul x18, x13, x2
 adcs x17, x17, x18
 adc x20, xzr, xzr
 mul x18, x10, x2
 adds x14, x14, x18
 mul x18, x11, x2
 adcs x15, x15, x18
 umulh x18, x11, x2
 adcs x16, x16, x18
 umulh x18, x12, x2
 adcs x17, x17, x18
 umulh x18, x13, x2
 adc x20, x20, x18
 umulh x18, x10, x2
 adds x15, x15, x18
 mul x18, x11, x3
 adcs x16, x16, x18
 mul x18, x12, x3
 adcs x17, x17, x18
 mul x18, x13, x3
 adcs x20, x20, x18
 adc x21, xzr, xzr
 mul x18, x10, x3
 adds x15, x15, x18
 umulh x18, x10, x3
 adcs x16, x16, x18
 umulh x18, x11, x3
 adcs x17, x17, x18
 umulh x18, x12, x3
 adcs x20, x20, x18
 umulh x18, x13, x3
 adc x21, x21, x18
 subs x29, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x14, x14, x0
 extr x1, x14, x9, #32
 adcs x15, x15, x1
 adcs x2, x8, x9
 adcs x3, x9, x14
 adcs x22, x14, xzr
 adc x23, xzr, xzr
 adds x15, x15, x29
 extr x30, x15, x14, #32
 lsr x29, x15, #32
 adcs x2, x2, x30
 adcs x3, x3, x29
 adcs x22, x22, x15
 adc x23, x23, x15
 cmp x8, x8, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x22, x22, x30
 sbc x23, x23, x29
 adds x14, x2, x16
 adcs x15, x3, x17
 adcs x16, x22, x20
 adcs x17, x23, x21
 b.cc L_bh_bn_ok
 adds x14, x14, #1
 sbcs x15, x15, x24
 sbcs x16, x16, xzr
 sbc x17, x17, x25
L_bh_bn_ok:
 stp x14, x15, [sp, #64]
 stp x16, x17, [sp, #80]
 mul x0, x10, x4
 umulh x1, x10, x4
 umulh x2, x11, x4
 umulh x3, x12, x4
 umulh x8, x13, x4
 mul x18, x11, x4
 adds x1, x1, x18
 mul x18, x12, x4
 adcs x2, x2, x18
 mul x18, x13, x4
 adcs x3, x3, x18
 mul x18, x13, x5
 adcs x8, x8, x18
 adc x9, xzr, xzr
 mul x18, x10, x5
 adds x1, x1, x18
 mul x18, x11, x5
 adcs x2, x2, x18
 mul x18, x12, x5
 adcs x3, x3, x18
 umulh x18, x12, x5
 adcs x8, x8, x18
 umulh x18, x13, x5
 adc x9, x9, x18
 umulh x18, x10, x5
 adds x2, x2, x18
 umulh x18, x11, x5
 adcs x3, x3, x18
 mul x18, x12, x6
 adcs x8, x8, x18
 mul x18, x13, x6
 adcs x9, x9, x18
 adc x14, xzr, xzr
 mul x18, x10, x6
 adds x2, x2, x18
 mul x18, x11, x6
 adcs x3, x3, x18
 umulh x18, x11, x6
 adcs x8, x8, x18
 umulh x18, x12, x6
 adcs x9, x9, x18
 umulh x18, x13, x6
 adc x14, x14, x18
 umulh x18, x10, x6
 adds x3, x3, x18
 mul x18, x11, x7
 adcs x8, x8, x18
 mul x18, x12, x7
 adcs x9, x9, x18
 mul x18, x13, x7
 adcs x14, x14, x18
 adc x15, xzr, xzr
 mul x18, x10, x7
 adds x3, x3, x18
 umulh x18, x10, x7
 adcs x8, x8, x18
 umulh x18, x11, x7
 adcs x9, x9, x18
 umulh x18, x12, x7
 adcs x14, x14, x18
 umulh x18, x13, x7
 adc x15, x15, x18
 subs x12, x0, x0, lsl #32
 adds x1, x1, x0, lsl #32
 extr x4, x1, x0, #32
 adcs x2, x2, x4
 extr x5, x2, x1, #32
 adcs x3, x3, x5
 adcs x6, x0, x1
 adcs x7, x1, x2
 adcs x10, x2, xzr
 adc x11, xzr, xzr
 adds x3, x3, x12
 extr x13, x3, x2, #32
 lsr x12, x3, #32
 adcs x6, x6, x13
 adcs x7, x7, x12
 adcs x10, x10, x3
 adc x11, x11, x3
 cmp x0, x0, lsl #32
 sbcs x6, x6, x4
 sbcs x7, x7, x5
 sbcs x10, x10, x13
 sbc x11, x11, x12
 adds x20, x6, x8
 adcs x21, x7, x9
 adcs x22, x10, x14
 adcs x23, x11, x15
 b.cc L_bh_j3_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bh_j3_ok:
 stp x20, x21, [sp, #256]
 stp x22, x23, [sp, #272]
 ldp x0, x1, [x26, #64]
 ldp x2, x3, [x26, #80]
 mul x4, x20, x0
 umulh x5, x20, x0
 umulh x6, x21, x0
 umulh x7, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x5, x5, x12
 mul x12, x22, x0
 adcs x6, x6, x12
 mul x12, x23, x0
 adcs x7, x7, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x5, x5, x12
 mul x12, x21, x1
 adcs x6, x6, x12
 mul x12, x22, x1
 adcs x7, x7, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x6, x6, x12
 umulh x12, x21, x1
 adcs x7, x7, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x6, x6, x12
 mul x12, x21, x2
 adcs x7, x7, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x7, x7, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x7, x7, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 subs x18, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x14, x5, x4, #32
 adcs x6, x6, x14
 extr x15, x6, x5, #32
 adcs x7, x7, x15
 adcs x16, x4, x5
 adcs x17, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x18
 extr x30, x7, x6, #32
 lsr x18, x7, #32
 adcs x16, x16, x30
 adcs x17, x17, x18
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x16, x16, x14
 sbcs x17, x17, x15
 sbcs x12, x12, x30
 sbc x13, x13, x18
 adds x20, x16, x8
 adcs x21, x17, x9
 adcs x22, x12, x10
 adcs x23, x13, x11
 b.cc L_bh_j2_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bh_j2_ok:
 ldp x4, x5, [x28, #-32]
 ldp x6, x7, [x28, #-16]
 adds x0, x0, x4
 adcs x1, x1, x5
 adcs x2, x2, x6
 adcs x3, x3, x7
 b.cc L_bh_uc1_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bh_uc1_ok:
 mul x4, x20, x0
 umulh x5, x20, x0
 umulh x6, x21, x0
 umulh x7, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x5, x5, x12
 mul x12, x22, x0
 adcs x6, x6, x12
 mul x12, x23, x0
 adcs x7, x7, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x5, x5, x12
 mul x12, x21, x1
 adcs x6, x6, x12
 mul x12, x22, x1
 adcs x7, x7, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x6, x6, x12
 umulh x12, x21, x1
 adcs x7, x7, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x6, x6, x12
 mul x12, x21, x2
 adcs x7, x7, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x7, x7, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x7, x7, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 subs x18, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x18
 extr x15, x7, x6, #32
 lsr x18, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x18
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x18
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 b.cc L_bh_ip0_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_ip0_ok:
 stp x16, x17, [sp, #192]
 stp x29, x30, [sp, #208]
 add x7, x28, #768
 ld64b x8, [x7]
 bfi x8, x20, #6, #52
 ld64b x0, [x8]
 adds x14, x16, x4
 adcs x15, x17, x5
 adcs x26, x29, x6
 adcs x27, x30, x7
 adc x18, xzr, xzr
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x8, xzr, xzr
 extr x13, x21, x20, #52
 bfi x9, x13, #6, #51
 ld64b x0, [x9]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x8, x8, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x26, x26, x6
 adcs x27, x27, x7
 adc x18, x18, xzr
 extr x13, x22, x21, #39
 bfi x10, x13, #6, #51
 ld64b x0, [x10]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x8, x8, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x26, x26, x6
 adcs x27, x27, x7
 adc x18, x18, xzr
 extr x13, x23, x22, #26
 bfi x11, x13, #6, #51
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x8, x8, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x26, x26, x6
 adcs x27, x27, x7
 adc x18, x18, xzr
 bic x12, x12, x23, lsr #7
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x8, x8, xzr
 adds x20, x14, x4
 adcs x21, x15, x5
 adcs x22, x26, x6
 adcs x23, x27, x7
 adc x18, x18, xzr
 add x13, x28, x8, lsl #6
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 b.cc L_bh_ip1_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_ip1_ok:
 stp x16, x17, [sp, #128]
 stp x29, x30, [sp, #144]
 ldp x16, x17, [sp, #256]
 ldp x29, x30, [sp, #272]
 add x7, x28, #832
 ld64b x8, [x7]
 bfi x8, x16, #6, #52
 ld64b x0, [x8]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 extr x13, x17, x16, #52
 bfi x9, x13, #6, #51
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 extr x13, x29, x17, #39
 bfi x10, x13, #6, #51
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 extr x13, x30, x29, #26
 bfi x11, x13, #6, #51
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 add x13, x28, x18, lsl #6
 ld64b x0, [x13]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 b.cc L_bh_ip2_efok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bh_ip2_efok:
 ldp x0, x1, [x19, #64]
 ldp x2, x3, [x19, #80]
 ldp x4, x5, [x28, #-64]
 ldp x6, x7, [x28, #-48]
 adds x0, x0, x4
 adcs x1, x1, x5
 adcs x2, x2, x6
 adcs x3, x3, x7
 b.cc L_bh_p2_td_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bh_p2_td_ok:
 mul x4, x20, x0
 umulh x5, x20, x0
 umulh x6, x21, x0
 umulh x7, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x5, x5, x12
 mul x12, x22, x0
 adcs x6, x6, x12
 mul x12, x23, x0
 adcs x7, x7, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x5, x5, x12
 mul x12, x21, x1
 adcs x6, x6, x12
 mul x12, x22, x1
 adcs x7, x7, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x6, x6, x12
 umulh x12, x21, x1
 adcs x7, x7, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x6, x6, x12
 mul x12, x21, x2
 adcs x7, x7, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x7, x7, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x7, x7, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 subs x18, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x18
 extr x15, x7, x6, #32
 lsr x18, x7, #32
 adcs x2, x2, x15
 adcs x3, x3, x18
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x15
 sbc x13, x13, x18
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x12, x10
 adcs x30, x13, x11
 b.cc L_bh_p2_ie_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_p2_ie_ok:
 stp x16, x17, [sp, #288]
 stp x29, x30, [sp, #304]
 add x7, x28, #1024
 ld64b x8, [x7]
 bfi x8, x20, #6, #52
 ld64b x0, [x8]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, xzr, xzr
 extr x13, x21, x20, #52
 bfi x9, x13, #6, #51
 ld64b x0, [x9]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 extr x13, x22, x21, #39
 bfi x10, x13, #6, #51
 ld64b x0, [x10]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 extr x13, x23, x22, #26
 bfi x11, x13, #6, #51
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 bic x12, x12, x23, lsr #7
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 add x13, x28, x18, lsl #6
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 b.cc L_bh_p2_io_efok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_p2_io_efok:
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
 tbnz x14, #14, L_bh_flp_x5
L_bh_flp_ret_x5:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bh_flm_x5
L_bh_flm_ret_x5:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ldp x16, x17, [sp, #288]
 ldp x29, x30, [sp, #304]
 add x7, x28, #1344
 ld64b x8, [x7]
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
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
 tbnz x14, #14, L_bh_flp_x4
L_bh_flp_ret_x4:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bh_flm_x4
L_bh_flm_ret_x4:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x0, sp, #128
 ld64b x10, [x0]
 ldp x0, x1, [x19, #64]
 ldp x2, x3, [x19, #80]
 adds x0, x0, x14
 adcs x1, x1, x15
 adcs x2, x2, x16
 adcs x3, x3, x17
 b.cc L_bh_p1_td_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bh_p1_td_ok:
 mul x4, x10, x0
 umulh x5, x10, x0
 umulh x6, x11, x0
 umulh x7, x12, x0
 umulh x8, x13, x0
 mul x14, x11, x0
 adds x5, x5, x14
 mul x14, x12, x0
 adcs x6, x6, x14
 mul x14, x13, x0
 adcs x7, x7, x14
 mul x14, x13, x1
 adcs x8, x8, x14
 adc x9, xzr, xzr
 mul x14, x10, x1
 adds x5, x5, x14
 mul x14, x11, x1
 adcs x6, x6, x14
 mul x14, x12, x1
 adcs x7, x7, x14
 umulh x14, x12, x1
 adcs x8, x8, x14
 umulh x14, x13, x1
 adc x9, x9, x14
 umulh x14, x10, x1
 adds x6, x6, x14
 umulh x14, x11, x1
 adcs x7, x7, x14
 mul x14, x12, x2
 adcs x8, x8, x14
 mul x14, x13, x2
 adcs x9, x9, x14
 adc x20, xzr, xzr
 mul x14, x10, x2
 adds x6, x6, x14
 mul x14, x11, x2
 adcs x7, x7, x14
 umulh x14, x11, x2
 adcs x8, x8, x14
 umulh x14, x12, x2
 adcs x9, x9, x14
 umulh x14, x13, x2
 adc x20, x20, x14
 umulh x14, x10, x2
 adds x7, x7, x14
 mul x14, x11, x3
 adcs x8, x8, x14
 mul x14, x12, x3
 adcs x9, x9, x14
 mul x14, x13, x3
 adcs x20, x20, x14
 adc x21, xzr, xzr
 mul x14, x10, x3
 adds x7, x7, x14
 umulh x14, x10, x3
 adcs x8, x8, x14
 umulh x14, x11, x3
 adcs x9, x9, x14
 umulh x14, x12, x3
 adcs x20, x20, x14
 umulh x14, x13, x3
 adc x21, x21, x14
 subs x18, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x18
 extr x22, x7, x6, #32
 lsr x18, x7, #32
 adcs x2, x2, x22
 adcs x3, x3, x18
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x14, x14, x22
 sbc x15, x15, x18
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x14, x20
 adcs x30, x15, x21
 b.cc L_bh_p1_ie_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_p1_ie_ok:
 stp x16, x17, [sp, #288]
 stp x29, x30, [sp, #304]
 add x14, x28, #960
 ld64b x0, [x14]
 bfi x0, x10, #6, #52
 ld64b x20, [x0]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, xzr, xzr
 extr x15, x11, x10, #52
 bfi x1, x15, #6, #51
 ld64b x20, [x1]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, x18, xzr
 extr x15, x12, x11, #39
 bfi x2, x15, #6, #51
 ld64b x20, [x2]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, x18, xzr
 extr x15, x13, x12, #26
 bfi x3, x15, #6, #51
 ld64b x20, [x3]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, x18, xzr
 bic x4, x4, x13, lsr #7
 ld64b x20, [x4]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, x18, xzr
 add x14, x28, x18, lsl #6
 ld64b x20, [x14]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 b.cc L_bh_p1_io_efok
 ldp x0, x1, [sp, #32]
 adds x16, x16, #1
 sbcs x17, x17, x0
 sbcs x29, x29, xzr
 sbc x30, x30, x1
L_bh_p1_io_efok:
 ld64b x8, [x6]
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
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
 tbnz x14, #14, L_bh_flp_x3
L_bh_flp_ret_x3:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bh_flm_x3
L_bh_flm_ret_x3:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ldp x16, x17, [sp, #288]
 ldp x29, x30, [sp, #304]
 add x7, x28, #1216
 ld64b x8, [x7]
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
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
 tbnz x14, #14, L_bh_flp_x2
L_bh_flp_ret_x2:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bh_flm_x2
L_bh_flm_ret_x2:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x0, sp, #192
 ld64b x10, [x0]
 ldp x0, x1, [x19, #64]
 ldp x2, x3, [x19, #80]
 adds x0, x0, x14
 adcs x1, x1, x15
 adcs x2, x2, x16
 adcs x3, x3, x17
 b.cc L_bh_p0_td_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bh_p0_td_ok:
 mul x4, x10, x0
 umulh x5, x10, x0
 umulh x6, x11, x0
 umulh x7, x12, x0
 umulh x8, x13, x0
 mul x14, x11, x0
 adds x5, x5, x14
 mul x14, x12, x0
 adcs x6, x6, x14
 mul x14, x13, x0
 adcs x7, x7, x14
 mul x14, x13, x1
 adcs x8, x8, x14
 adc x9, xzr, xzr
 mul x14, x10, x1
 adds x5, x5, x14
 mul x14, x11, x1
 adcs x6, x6, x14
 mul x14, x12, x1
 adcs x7, x7, x14
 umulh x14, x12, x1
 adcs x8, x8, x14
 umulh x14, x13, x1
 adc x9, x9, x14
 umulh x14, x10, x1
 adds x6, x6, x14
 umulh x14, x11, x1
 adcs x7, x7, x14
 mul x14, x12, x2
 adcs x8, x8, x14
 mul x14, x13, x2
 adcs x9, x9, x14
 adc x20, xzr, xzr
 mul x14, x10, x2
 adds x6, x6, x14
 mul x14, x11, x2
 adcs x7, x7, x14
 umulh x14, x11, x2
 adcs x8, x8, x14
 umulh x14, x12, x2
 adcs x9, x9, x14
 umulh x14, x13, x2
 adc x20, x20, x14
 umulh x14, x10, x2
 adds x7, x7, x14
 mul x14, x11, x3
 adcs x8, x8, x14
 mul x14, x12, x3
 adcs x9, x9, x14
 mul x14, x13, x3
 adcs x20, x20, x14
 adc x21, xzr, xzr
 mul x14, x10, x3
 adds x7, x7, x14
 umulh x14, x10, x3
 adcs x8, x8, x14
 umulh x14, x11, x3
 adcs x9, x9, x14
 umulh x14, x12, x3
 adcs x20, x20, x14
 umulh x14, x13, x3
 adc x21, x21, x14
 subs x18, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x18
 extr x22, x7, x6, #32
 lsr x18, x7, #32
 adcs x2, x2, x22
 adcs x3, x3, x18
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x14, x14, x22
 sbc x15, x15, x18
 adds x16, x2, x8
 adcs x17, x3, x9
 adcs x29, x14, x20
 adcs x30, x15, x21
 b.cc L_bh_p0_ie_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_p0_ie_ok:
 stp x16, x17, [sp, #288]
 stp x29, x30, [sp, #304]
 add x14, x28, #896
 ld64b x0, [x14]
 bfi x0, x10, #6, #52
 ld64b x20, [x0]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, xzr, xzr
 extr x15, x11, x10, #52
 bfi x1, x15, #6, #51
 ld64b x20, [x1]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, x18, xzr
 extr x15, x12, x11, #39
 bfi x2, x15, #6, #51
 ld64b x20, [x2]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, x18, xzr
 extr x15, x13, x12, #26
 bfi x3, x15, #6, #51
 ld64b x20, [x3]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, x18, xzr
 bic x4, x4, x13, lsr #7
 ld64b x20, [x4]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 adc x18, x18, xzr
 add x14, x28, x18, lsl #6
 ld64b x20, [x14]
 adds x16, x16, x20
 adcs x17, x17, x21
 adcs x29, x29, x22
 adcs x30, x30, x23
 b.cc L_bh_p0_io_efok
 ldp x0, x1, [sp, #32]
 adds x16, x16, #1
 sbcs x17, x17, x0
 sbcs x29, x29, xzr
 sbc x30, x30, x1
L_bh_p0_io_efok:
 ld64b x8, [x6]
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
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
 tbnz x14, #14, L_bh_flp_x1
L_bh_flp_ret_x1:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bh_flm_x1
L_bh_flm_ret_x1:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ldp x16, x17, [sp, #288]
 ldp x29, x30, [sp, #304]
 add x7, x28, #1088
 ld64b x8, [x7]
 bfi x8, x16, #6, #52
 ld64b x20, [x8]
 extr x15, x17, x16, #52
 bfi x9, x15, #6, #51
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x29, x17, #39
 bfi x10, x15, #6, #51
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x30, x29, #26
 bfi x11, x15, #6, #51
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x12, x12, x30, lsr #7
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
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
 tbnz x14, #14, L_bh_flp_x0
L_bh_flp_ret_x0:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_bh_flm_x0
L_bh_flm_ret_x0:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 sub x19, x19, #512
 sub x26, x26, #128
 subs x27, x27, #1
 stp x26, x27, [sp, #48]
 b.ne L_bh_y_loop
.globl L_bh_done
L_bh_done:
 ldr x2, [sp, #120]
 ldp x3, x4, [sp, #64]
 ldp x5, x6, [sp, #80]
 stp x3, x4, [x2, #0]
 stp x5, x6, [x2, #16]
 ldp x29, x30, [sp, #416]
 ldp x27, x28, [sp, #400]
 ldp x25, x26, [sp, #384]
 ldp x23, x24, [sp, #368]
 ldp x21, x22, [sp, #352]
 ldp x19, x20, [sp, #336]
 add sp, sp, #576
 ret
.globl L_bh_flush_common
L_bh_flush_common:
 add x15, sp, #512
 st64b x0, [x15]
 stp x8, x9, [sp, #432]
 stp x10, x12, [sp, #448]
 stp x18, x30, [sp, #320]
 sub x2, x14, #16384
 str x2, [x12]
 ubfx x1, x2, #15, #36
 ldr x0, [sp, #112]
 bl tx_col_sched_p256
 ldp x18, x30, [sp, #320]
 ldp x10, x12, [sp, #448]
 ldp x8, x9, [sp, #432]
 add x15, sp, #512
 ld64b x0, [x15]
 ldadd x23, x14, [x12]
 ret
L_bh_flp_x5:
 bl L_bh_flush_common
 b L_bh_flp_ret_x5
L_bh_flm_x5:
 bl L_bh_flush_common
 b L_bh_flm_ret_x5
L_bh_flp_x4:
 bl L_bh_flush_common
 b L_bh_flp_ret_x4
L_bh_flm_x4:
 bl L_bh_flush_common
 b L_bh_flm_ret_x4
L_bh_flp_x3:
 bl L_bh_flush_common
 b L_bh_flp_ret_x3
L_bh_flm_x3:
 bl L_bh_flush_common
 b L_bh_flm_ret_x3
L_bh_flp_x2:
 bl L_bh_flush_common
 b L_bh_flp_ret_x2
L_bh_flm_x2:
 bl L_bh_flush_common
 b L_bh_flm_ret_x2
L_bh_flp_x1:
 bl L_bh_flush_common
 b L_bh_flp_ret_x1
L_bh_flm_x1:
 bl L_bh_flush_common
 b L_bh_flm_ret_x1
L_bh_flp_x0:
 bl L_bh_flush_common
 b L_bh_flp_ret_x0
L_bh_flm_x0:
 bl L_bh_flush_common
 b L_bh_flm_ret_x0
