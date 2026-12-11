.text
.p2align 2
.globl bwd_hexad_p256
bwd_hexad_p256:
 sub sp, sp, #512
 stp x19, x20, [sp, #320]
 stp x21, x22, [sp, #336]
 stp x23, x24, [sp, #352]
 stp x25, x26, [sp, #368]
 stp x27, x28, [sp, #384]
 stp x29, x30, [sp, #400]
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
 stp x8, x9, [sp, #256]
 stp x10, x2, [sp, #272]
 ldp x3, x4, [x2, #0]
 ldp x5, x6, [x2, #16]
 stp x3, x4, [sp, #64]
 stp x5, x6, [sp, #80]
 mov x27, x1
 cbz x27, L_bh_done
.globl L_bh_y_loop
L_bh_y_loop:
 ldp x9, x11, [x19, #176]
 ldp x10, x12, [sp, #264]
 orr x9, x9, x10
 orr x11, x11, x12
 stp x9, x11, [sp, #8]
 ld64b x0, [x26]
 ldp x20, x21, [sp, #64]
 ldp x22, x23, [sp, #80]
 mul x8, x20, x4
 umulh x9, x20, x4
 umulh x10, x21, x4
 umulh x11, x22, x4
 umulh x14, x23, x4
 mul x12, x21, x4
 adds x9, x9, x12
 mul x12, x22, x4
 adcs x10, x10, x12
 mul x12, x23, x4
 adcs x11, x11, x12
 mul x12, x23, x5
 adcs x14, x14, x12
 adc x15, xzr, xzr
 mul x12, x20, x5
 adds x9, x9, x12
 mul x12, x21, x5
 adcs x10, x10, x12
 mul x12, x22, x5
 adcs x11, x11, x12
 umulh x12, x22, x5
 adcs x14, x14, x12
 umulh x12, x23, x5
 adc x15, x15, x12
 umulh x12, x20, x5
 adds x10, x10, x12
 umulh x12, x21, x5
 adcs x11, x11, x12
 mul x12, x22, x6
 adcs x14, x14, x12
 mul x12, x23, x6
 adcs x15, x15, x12
 adc x16, xzr, xzr
 mul x12, x20, x6
 adds x10, x10, x12
 mul x12, x21, x6
 adcs x11, x11, x12
 umulh x12, x21, x6
 adcs x14, x14, x12
 umulh x12, x22, x6
 adcs x15, x15, x12
 umulh x12, x23, x6
 adc x16, x16, x12
 umulh x12, x20, x6
 adds x11, x11, x12
 mul x12, x21, x7
 adcs x14, x14, x12
 mul x12, x22, x7
 adcs x15, x15, x12
 mul x12, x23, x7
 adcs x16, x16, x12
 adc x17, xzr, xzr
 mul x12, x20, x7
 adds x11, x11, x12
 umulh x12, x20, x7
 adcs x14, x14, x12
 umulh x12, x21, x7
 adcs x15, x15, x12
 umulh x12, x22, x7
 adcs x16, x16, x12
 umulh x12, x23, x7
 adc x17, x17, x12
 subs x18, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x6, x9, x8, #32
 adcs x10, x10, x6
 extr x7, x10, x9, #32
 adcs x11, x11, x7
 adcs x4, x8, x9
 adcs x5, x9, x10
 adcs x12, x10, xzr
 adc x13, xzr, xzr
 adds x11, x11, x18
 extr x30, x11, x10, #32
 lsr x18, x11, #32
 adcs x4, x4, x30
 adcs x5, x5, x18
 adcs x12, x12, x11
 adc x13, x13, x11
 cmp x8, x8, lsl #32
 sbcs x4, x4, x6
 sbcs x5, x5, x7
 sbcs x12, x12, x30
 sbc x13, x13, x18
 adds x14, x4, x14
 adcs x15, x5, x15
 adcs x16, x12, x16
 adcs x17, x13, x17
 b.cc L_bh_bn_ok
 adds x14, x14, #1
 sbcs x15, x15, x24
 sbcs x16, x16, xzr
 sbc x17, x17, x25
L_bh_bn_ok:
 stp x14, x15, [sp, #64]
 stp x16, x17, [sp, #80]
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
 extr x30, x7, x6, #32
 lsr x18, x7, #32
 adcs x2, x2, x30
 adcs x3, x3, x18
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x30
 sbc x13, x13, x18
 adds x20, x2, x8
 adcs x21, x3, x9
 adcs x22, x12, x10
 adcs x23, x13, x11
 b.cc L_bh_j3_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bh_j3_ok:
 stp x20, x21, [sp, #96]
 stp x22, x23, [sp, #112]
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
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x18
 extr x30, x7, x6, #32
 lsr x18, x7, #32
 adcs x2, x2, x30
 adcs x3, x3, x18
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x30
 sbc x13, x13, x18
 adds x20, x2, x8
 adcs x21, x3, x9
 adcs x22, x12, x10
 adcs x23, x13, x11
 b.cc L_bh_j2_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bh_j2_ok:
 ldp x0, x1, [x26, #64]
 ldp x2, x3, [x26, #80]
 ldp x4, x5, [x28, #-160]
 ldp x6, x7, [x28, #-144]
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
 stp x16, x17, [sp, #160]
 stp x29, x30, [sp, #176]
 add x7, x28, #768
 ld64b x8, [x7]
 bfi x8, x20, #6, #52
 ld64b x0, [x8]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, xzr, xzr
 mov x14, x4
 mov x15, x5
 mov x26, x6
 mov x27, x7
 extr x13, x21, x20, #52
 bfi x9, x13, #6, #51
 ld64b x0, [x9]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x26, x26, x6
 adcs x27, x27, x7
 adc x24, xzr, xzr
 extr x13, x22, x21, #39
 bfi x10, x13, #6, #51
 ld64b x0, [x10]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x26, x26, x6
 adcs x27, x27, x7
 adc x24, x24, xzr
 extr x13, x23, x22, #26
 bfi x11, x13, #6, #51
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x26, x26, x6
 adcs x27, x27, x7
 adc x24, x24, xzr
 bic x12, x12, x23, lsr #7
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x26, x26, x6
 adcs x27, x27, x7
 adc x24, x24, xzr
 add x13, x28, x18, lsl #6
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 b.cc L_bh_ip1_ok
 ldr x0, [sp, #32]
 adds x16, x16, #1
 sbcs x17, x17, x0
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_ip1_ok:
 stp x16, x17, [sp, #128]
 stp x29, x30, [sp, #144]
 ldp x0, x1, [sp, #160]
 ldp x2, x3, [sp, #176]
 adds x20, x14, x0
 adcs x21, x15, x1
 adcs x22, x26, x2
 adcs x23, x27, x3
 adc x18, x24, xzr
 ldr x24, [sp, #32]
 ldp x16, x17, [sp, #96]
 ldp x29, x30, [sp, #112]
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
 stp x16, x17, [sp, #192]
 stp x29, x30, [sp, #208]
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
 add x7, x28, #1408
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
 add x0, x28, #1792
 ld64b x8, [x0]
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
 ldp x16, x17, [sp, #192]
 ldp x29, x30, [sp, #208]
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
 add x0, x28, #1728
 ld64b x8, [x0]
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
 ldp x20, x21, [sp, #128]
 ldp x22, x23, [sp, #144]
 ldp x0, x1, [x19, #64]
 ldp x2, x3, [x19, #80]
 ldp x4, x5, [x28, #-96]
 ldp x6, x7, [x28, #-80]
 adds x0, x0, x4
 adcs x1, x1, x5
 adcs x2, x2, x6
 adcs x3, x3, x7
 b.cc L_bh_p1_td_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bh_p1_td_ok:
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
 b.cc L_bh_p1_ie_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_p1_ie_ok:
 stp x16, x17, [sp, #192]
 stp x29, x30, [sp, #208]
 add x7, x28, #960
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
 b.cc L_bh_p1_io_efok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_p1_io_efok:
 add x7, x28, #1280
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
 add x0, x28, #1664
 ld64b x8, [x0]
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
 ldp x16, x17, [sp, #192]
 ldp x29, x30, [sp, #208]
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
 add x0, x28, #1600
 ld64b x8, [x0]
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
 ldp x20, x21, [sp, #160]
 ldp x22, x23, [sp, #176]
 ldp x0, x1, [x19, #64]
 ldp x2, x3, [x19, #80]
 ldp x4, x5, [x28, #-128]
 ldp x6, x7, [x28, #-112]
 adds x0, x0, x4
 adcs x1, x1, x5
 adcs x2, x2, x6
 adcs x3, x3, x7
 b.cc L_bh_p0_td_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bh_p0_td_ok:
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
 b.cc L_bh_p0_ie_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_p0_ie_ok:
 stp x16, x17, [sp, #192]
 stp x29, x30, [sp, #208]
 add x7, x28, #896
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
 b.cc L_bh_p0_io_efok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
L_bh_p0_io_efok:
 add x7, x28, #1152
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
 add x0, x28, #1536
 ld64b x8, [x0]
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
 ldp x16, x17, [sp, #192]
 ldp x29, x30, [sp, #208]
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
 add x0, x28, #1472
 ld64b x8, [x0]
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
 ldr x2, [sp, #280]
 ldp x3, x4, [sp, #64]
 ldp x5, x6, [sp, #80]
 stp x3, x4, [x2, #0]
 stp x5, x6, [x2, #16]
 ldp x29, x30, [sp, #400]
 ldp x27, x28, [sp, #384]
 ldp x25, x26, [sp, #368]
 ldp x23, x24, [sp, #352]
 ldp x21, x22, [sp, #336]
 ldp x19, x20, [sp, #320]
 add sp, sp, #512
 ret
.globl L_bh_flush_common
L_bh_flush_common:
 add x15, sp, #448
 st64b x0, [x15]
 stp x8, x9, [sp, #416]
 stp x10, x12, [sp, #432]
 stp x18, x30, [sp, #288]
 sub x2, x14, #16384
 str x2, [x12]
 ubfx x1, x2, #15, #36
 ldr x0, [sp, #256]
 bl tx_col_sched_p256
 ldp x18, x30, [sp, #288]
 ldp x10, x12, [sp, #432]
 ldp x8, x9, [sp, #416]
 add x15, sp, #448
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
