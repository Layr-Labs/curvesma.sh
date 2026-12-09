.text
.p2align 2
.globl bwd_pair_neg_p256
bwd_pair_neg_p256:
 sub sp, sp, #384
 stp x19, x20, [sp, #64]
 stp x21, x22, [sp, #80]
 stp x23, x24, [sp, #96]
 stp x25, x26, [sp, #112]
 stp x27, x28, [sp, #128]
 stp x29, x30, [sp, #144]
 ldp x19, x28, [x0, #0]
 add x18, x19, #64
 mov x5, #384
 sub x3, x1, #1
 mul x5, x3, x5
 sub x5, x28, x5
 mov x3, x1
L_bpn_mod12:
 cmp x3, #12
 b.lo L_bpn_mod12_ok
 sub x3, x3, #12
 b L_bpn_mod12
L_bpn_mod12_ok:
 ldp x27, x26, [x0, #16]
 ldp x7, x8, [x0, #32]
 orr x7, x7, #0x7FFFFFFFF8
 ldr x10, [x0, #48]
 mov x11, #32
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 str x7, [sp, #0]
 str x11, [sp, #24]
 stp x24, x25, [sp, #32]
 stp x26, x27, [sp, #48]
 stp x8, x5, [sp, #160]
 stp x28, x3, [sp, #176]
 stp x10, x2, [sp, #208]
 mov x6, #12
 sub x6, x6, x3
 lsl x6, x6, #6
 stp x6, xzr, [sp, #192]
 cbnz x3, L_bpn_tail_init
.globl L_bpn_y_loop
L_bpn_y_loop:
 ldr x28, [sp, #176]
 ldp x9, x11, [x19, #176]
 orr x10, x10, x11
 stp x9, x10, [sp, #8]
.globl L_bpn_loop
L_bpn_loop:
.globl L_bpn_u0
L_bpn_u0:
 ld64b x8, [x26]
 ld64b x0, [x27]
 mul x14, x8, x4
 umulh x15, x8, x4
 umulh x16, x9, x4
 umulh x17, x10, x4
 umulh x20, x11, x4
 mul x12, x9, x4
 adds x15, x15, x12
 mul x12, x10, x4
 adcs x16, x16, x12
 mul x12, x11, x4
 adcs x17, x17, x12
 mul x12, x11, x5
 adcs x20, x20, x12
 adc x21, xzr, xzr
 mul x12, x8, x5
 adds x15, x15, x12
 mul x12, x9, x5
 adcs x16, x16, x12
 mul x12, x10, x5
 adcs x17, x17, x12
 umulh x12, x10, x5
 adcs x20, x20, x12
 umulh x12, x11, x5
 adc x21, x21, x12
 umulh x12, x8, x5
 adds x16, x16, x12
 umulh x12, x9, x5
 adcs x17, x17, x12
 mul x12, x10, x6
 adcs x20, x20, x12
 mul x12, x11, x6
 adcs x21, x21, x12
 adc x22, xzr, xzr
 mul x12, x8, x6
 adds x16, x16, x12
 mul x12, x9, x6
 adcs x17, x17, x12
 umulh x12, x9, x6
 adcs x20, x20, x12
 umulh x12, x10, x6
 adcs x21, x21, x12
 umulh x12, x11, x6
 adc x22, x22, x12
 umulh x12, x8, x6
 adds x17, x17, x12
 mul x12, x9, x7
 adcs x20, x20, x12
 mul x12, x10, x7
 adcs x21, x21, x12
 mul x12, x11, x7
 adcs x22, x22, x12
 adc x23, xzr, xzr
 mul x12, x8, x7
 adds x17, x17, x12
 umulh x12, x8, x7
 adcs x20, x20, x12
 umulh x12, x9, x7
 adcs x21, x21, x12
 umulh x12, x10, x7
 adcs x22, x22, x12
 umulh x12, x11, x7
 adc x23, x23, x12
 subs x12, x14, x14, lsl #32
 adds x15, x15, x14, lsl #32
 extr x13, x15, x14, #32
 adcs x16, x16, x13
 extr x30, x16, x15, #32
 adcs x17, x17, x30
 adcs x4, x14, x15
 adcs x5, x15, x16
 adcs x6, x16, xzr
 adc x7, xzr, xzr
 adds x17, x17, x12
 extr x29, x17, x16, #32
 lsr x12, x17, #32
 adcs x4, x4, x29
 adcs x5, x5, x12
 adcs x6, x6, x17
 adc x7, x7, x17
 cmp x14, x14, lsl #32
 sbcs x4, x4, x13
 sbcs x5, x5, x30
 sbcs x6, x6, x29
 sbc x7, x7, x12
 adds x4, x4, x20
 adcs x5, x5, x21
 adcs x6, x6, x22
 adcs x7, x7, x23
 b.cc L_bpn_bn_done_0
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_bpn_bn_done_0:
 st64b x4, [x26]
 mul x4, x0, x8
 umulh x5, x0, x8
 umulh x6, x1, x8
 umulh x7, x2, x8
 umulh x14, x3, x8
 mul x12, x1, x8
 adds x5, x5, x12
 mul x12, x2, x8
 adcs x6, x6, x12
 mul x12, x3, x8
 adcs x7, x7, x12
 mul x12, x3, x9
 adcs x14, x14, x12
 adc x15, xzr, xzr
 mul x12, x0, x9
 adds x5, x5, x12
 mul x12, x1, x9
 adcs x6, x6, x12
 mul x12, x2, x9
 adcs x7, x7, x12
 umulh x12, x2, x9
 adcs x14, x14, x12
 umulh x12, x3, x9
 adc x15, x15, x12
 umulh x12, x0, x9
 adds x6, x6, x12
 umulh x12, x1, x9
 adcs x7, x7, x12
 mul x12, x2, x10
 adcs x14, x14, x12
 mul x12, x3, x10
 adcs x15, x15, x12
 adc x16, xzr, xzr
 mul x12, x0, x10
 adds x6, x6, x12
 mul x12, x1, x10
 adcs x7, x7, x12
 umulh x12, x1, x10
 adcs x14, x14, x12
 umulh x12, x2, x10
 adcs x15, x15, x12
 umulh x12, x3, x10
 adc x16, x16, x12
 umulh x12, x0, x10
 adds x7, x7, x12
 mul x12, x1, x11
 adcs x14, x14, x12
 mul x12, x2, x11
 adcs x15, x15, x12
 mul x12, x3, x11
 adcs x16, x16, x12
 adc x17, xzr, xzr
 mul x12, x0, x11
 adds x7, x7, x12
 umulh x12, x0, x11
 adcs x14, x14, x12
 umulh x12, x1, x11
 adcs x15, x15, x12
 umulh x12, x2, x11
 adcs x16, x16, x12
 umulh x12, x3, x11
 adc x17, x17, x12
 subs x10, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x10
 extr x11, x7, x6, #32
 lsr x10, x7, #32
 adcs x2, x2, x11
 adcs x3, x3, x10
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x11
 sbc x13, x13, x10
 adds x20, x2, x14
 adcs x21, x3, x15
 adcs x22, x12, x16
 adcs x23, x13, x17
 b.cc L_bpn_i12_done_0
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bpn_i12_done_0:
 ld64b x0, [x18]
 add x4, x28, #256
 ld64b x10, [x4]
 adds x0, x0, x10
 adcs x1, x1, x11
 adcs x2, x2, x12
 adcs x3, x3, x13
 b.cc L_bpn_tmx2_ok_0
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bpn_tmx2_ok_0:
 mul x8, x20, x14
 umulh x16, x20, x14
 mul x10, x21, x14
 umulh x11, x21, x14
 adds x16, x16, x10
 mul x10, x22, x14
 umulh x12, x22, x14
 adcs x17, x10, x11
 mul x11, x23, x14
 umulh x13, x23, x14
 adcs x29, x11, x12
 adc x30, x13, xzr
 lsr x12, x8, #32
 subs x15, x8, x8, lsl #32
 sbc x13, x8, x12
 adds x16, x16, x8, lsl #32
 adcs x17, x17, x12
 adcs x29, x29, x15
 adcs x30, x30, x13
 b.cs L_bpn_i2_cred1_0
L_bpn_i2_m1ok_0:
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
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_bpn_i1_done_0
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_bpn_i1_done_0:
 subs x16, x4, x16
 sbcs x17, x5, x17
 sbcs x29, x6, x29
 sbcs x30, x7, x30
 b.cs L_bpn_i2_done_0
 subs x16, x16, #1
 adcs x17, x17, x24
 adcs x29, x29, xzr
 adcs x30, x30, x25
 b.cc L_bpn_i2_fold2_0
L_bpn_i2_done_0:
 st64b x0, [x27]
 add x0, x28, #128
 ld64b x8, [x0]
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x10, x10, x17, lsr #16
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bfi x11, x29, #6, #43
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x13, x13, x30, lsr #16
 ld64b x0, [x13]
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
 add x0, x28, #192
 ld64b x8, [x0]
 csel x15, x15, x13, cs
 bic x15, x15, x30, lsr #16
 ld64b x0, [x15]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bic x10, x10, x17, lsr #16
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bfi x11, x29, #6, #43
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x20, [x12]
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
 tbnz x14, #14, L_flnp_x2_0
L_flnp_ret_x2_0:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_flnm_x2_0
L_flnm_ret_x2_0:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ld64b x10, [x27]
 ld64b x0, [x28]
 bfi x0, x14, #6, #43
 ld64b x20, [x0]
 extr x29, x15, x14, #43
 bfi x1, x29, #6, #43
 ld64b x6, [x1]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bic x2, x2, x15, lsr #16
 ld64b x6, [x2]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bfi x3, x16, #6, #43
 ld64b x6, [x3]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 extr x29, x17, x16, #43
 bfi x4, x29, #6, #43
 ld64b x6, [x4]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bic x5, x5, x17, lsr #16
 ld64b x6, [x5]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 mul x5, x14, x15
 umulh x6, x14, x15
 umulh x7, x14, x16
 umulh x8, x14, x17
 umulh x9, x15, x17
 umulh x10, x16, x17
 mul x12, x15, x16
 umulh x13, x15, x16
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x14, x16
 adds x6, x6, x12
 mul x12, x14, x17
 adcs x7, x7, x12
 mul x12, x15, x17
 adcs x8, x8, x12
 mul x12, x16, x17
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x14, x14
 umulh x12, x14, x14
 mul x13, x15, x15
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x15, x15
 mul x13, x16, x16
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x16, x16
 mul x13, x17, x17
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x17, x17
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
 add x0, x28, #64
 ld64b x8, [x0]
 csel x15, x15, x13, cs
 bic x15, x15, x30, lsr #16
 ld64b x0, [x15]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bic x10, x10, x17, lsr #16
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bfi x11, x29, #6, #43
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x20, [x12]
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
 tbnz x14, #14, L_flnp_x1_0
L_flnp_ret_x1_0:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_flnm_x1_0
L_flnm_ret_x1_0:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 sub x28, x28, #384
.globl L_bpn_u1
L_bpn_u1:
 ld64b x8, [x26]
 sub x15, x27, #64
 ld64b x0, [x15]
 mul x14, x8, x4
 umulh x15, x8, x4
 umulh x16, x9, x4
 umulh x17, x10, x4
 umulh x20, x11, x4
 mul x12, x9, x4
 adds x15, x15, x12
 mul x12, x10, x4
 adcs x16, x16, x12
 mul x12, x11, x4
 adcs x17, x17, x12
 mul x12, x11, x5
 adcs x20, x20, x12
 adc x21, xzr, xzr
 mul x12, x8, x5
 adds x15, x15, x12
 mul x12, x9, x5
 adcs x16, x16, x12
 mul x12, x10, x5
 adcs x17, x17, x12
 umulh x12, x10, x5
 adcs x20, x20, x12
 umulh x12, x11, x5
 adc x21, x21, x12
 umulh x12, x8, x5
 adds x16, x16, x12
 umulh x12, x9, x5
 adcs x17, x17, x12
 mul x12, x10, x6
 adcs x20, x20, x12
 mul x12, x11, x6
 adcs x21, x21, x12
 adc x22, xzr, xzr
 mul x12, x8, x6
 adds x16, x16, x12
 mul x12, x9, x6
 adcs x17, x17, x12
 umulh x12, x9, x6
 adcs x20, x20, x12
 umulh x12, x10, x6
 adcs x21, x21, x12
 umulh x12, x11, x6
 adc x22, x22, x12
 umulh x12, x8, x6
 adds x17, x17, x12
 mul x12, x9, x7
 adcs x20, x20, x12
 mul x12, x10, x7
 adcs x21, x21, x12
 mul x12, x11, x7
 adcs x22, x22, x12
 adc x23, xzr, xzr
 mul x12, x8, x7
 adds x17, x17, x12
 umulh x12, x8, x7
 adcs x20, x20, x12
 umulh x12, x9, x7
 adcs x21, x21, x12
 umulh x12, x10, x7
 adcs x22, x22, x12
 umulh x12, x11, x7
 adc x23, x23, x12
 subs x12, x14, x14, lsl #32
 adds x15, x15, x14, lsl #32
 extr x13, x15, x14, #32
 adcs x16, x16, x13
 extr x30, x16, x15, #32
 adcs x17, x17, x30
 adcs x4, x14, x15
 adcs x5, x15, x16
 adcs x6, x16, xzr
 adc x7, xzr, xzr
 adds x17, x17, x12
 extr x29, x17, x16, #32
 lsr x12, x17, #32
 adcs x4, x4, x29
 adcs x5, x5, x12
 adcs x6, x6, x17
 adc x7, x7, x17
 cmp x14, x14, lsl #32
 sbcs x4, x4, x13
 sbcs x5, x5, x30
 sbcs x6, x6, x29
 sbc x7, x7, x12
 adds x4, x4, x20
 adcs x5, x5, x21
 adcs x6, x6, x22
 adcs x7, x7, x23
 b.cc L_bpn_bn_done_1
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_bpn_bn_done_1:
 st64b x4, [x26]
 mul x4, x0, x8
 umulh x5, x0, x8
 umulh x6, x1, x8
 umulh x7, x2, x8
 umulh x14, x3, x8
 mul x12, x1, x8
 adds x5, x5, x12
 mul x12, x2, x8
 adcs x6, x6, x12
 mul x12, x3, x8
 adcs x7, x7, x12
 mul x12, x3, x9
 adcs x14, x14, x12
 adc x15, xzr, xzr
 mul x12, x0, x9
 adds x5, x5, x12
 mul x12, x1, x9
 adcs x6, x6, x12
 mul x12, x2, x9
 adcs x7, x7, x12
 umulh x12, x2, x9
 adcs x14, x14, x12
 umulh x12, x3, x9
 adc x15, x15, x12
 umulh x12, x0, x9
 adds x6, x6, x12
 umulh x12, x1, x9
 adcs x7, x7, x12
 mul x12, x2, x10
 adcs x14, x14, x12
 mul x12, x3, x10
 adcs x15, x15, x12
 adc x16, xzr, xzr
 mul x12, x0, x10
 adds x6, x6, x12
 mul x12, x1, x10
 adcs x7, x7, x12
 umulh x12, x1, x10
 adcs x14, x14, x12
 umulh x12, x2, x10
 adcs x15, x15, x12
 umulh x12, x3, x10
 adc x16, x16, x12
 umulh x12, x0, x10
 adds x7, x7, x12
 mul x12, x1, x11
 adcs x14, x14, x12
 mul x12, x2, x11
 adcs x15, x15, x12
 mul x12, x3, x11
 adcs x16, x16, x12
 adc x17, xzr, xzr
 mul x12, x0, x11
 adds x7, x7, x12
 umulh x12, x0, x11
 adcs x14, x14, x12
 umulh x12, x1, x11
 adcs x15, x15, x12
 umulh x12, x2, x11
 adcs x16, x16, x12
 umulh x12, x3, x11
 adc x17, x17, x12
 subs x10, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x10
 extr x11, x7, x6, #32
 lsr x10, x7, #32
 adcs x2, x2, x11
 adcs x3, x3, x10
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x11
 sbc x13, x13, x10
 adds x20, x2, x14
 adcs x21, x3, x15
 adcs x22, x12, x16
 adcs x23, x13, x17
 b.cc L_bpn_i12_done_1
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bpn_i12_done_1:
 ld64b x0, [x18]
 add x4, x28, #256
 ld64b x10, [x4]
 adds x0, x0, x10
 adcs x1, x1, x11
 adcs x2, x2, x12
 adcs x3, x3, x13
 b.cc L_bpn_tmx2_ok_1
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bpn_tmx2_ok_1:
 mul x8, x20, x14
 umulh x16, x20, x14
 mul x10, x21, x14
 umulh x11, x21, x14
 adds x16, x16, x10
 mul x10, x22, x14
 umulh x12, x22, x14
 adcs x17, x10, x11
 mul x11, x23, x14
 umulh x13, x23, x14
 adcs x29, x11, x12
 adc x30, x13, xzr
 lsr x12, x8, #32
 subs x15, x8, x8, lsl #32
 sbc x13, x8, x12
 adds x16, x16, x8, lsl #32
 adcs x17, x17, x12
 adcs x29, x29, x15
 adcs x30, x30, x13
 b.cs L_bpn_i2_cred1_1
L_bpn_i2_m1ok_1:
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
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_bpn_i1_done_1
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_bpn_i1_done_1:
 subs x16, x4, x16
 sbcs x17, x5, x17
 sbcs x29, x6, x29
 sbcs x30, x7, x30
 b.cs L_bpn_i2_done_1
 subs x16, x16, #1
 adcs x17, x17, x24
 adcs x29, x29, xzr
 adcs x30, x30, x25
 b.cc L_bpn_i2_fold2_1
L_bpn_i2_done_1:
 st64b x0, [x27]
 add x0, x28, #128
 ld64b x8, [x0]
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x10, x10, x17, lsr #16
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bfi x11, x29, #6, #43
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x13, x13, x30, lsr #16
 ld64b x0, [x13]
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
 add x0, x28, #192
 ld64b x8, [x0]
 csel x15, x15, x13, cs
 bic x15, x15, x30, lsr #16
 ld64b x0, [x15]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bic x10, x10, x17, lsr #16
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bfi x11, x29, #6, #43
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x20, [x12]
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
 tbnz x14, #14, L_flnp_x2_1
L_flnp_ret_x2_1:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_flnm_x2_1
L_flnm_ret_x2_1:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ld64b x10, [x27]
 ld64b x0, [x28]
 bfi x0, x14, #6, #43
 ld64b x20, [x0]
 extr x29, x15, x14, #43
 bfi x1, x29, #6, #43
 ld64b x6, [x1]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bic x2, x2, x15, lsr #16
 ld64b x6, [x2]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bfi x3, x16, #6, #43
 ld64b x6, [x3]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 extr x29, x17, x16, #43
 bfi x4, x29, #6, #43
 ld64b x6, [x4]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bic x5, x5, x17, lsr #16
 ld64b x6, [x5]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 mul x5, x14, x15
 umulh x6, x14, x15
 umulh x7, x14, x16
 umulh x8, x14, x17
 umulh x9, x15, x17
 umulh x10, x16, x17
 mul x12, x15, x16
 umulh x13, x15, x16
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x14, x16
 adds x6, x6, x12
 mul x12, x14, x17
 adcs x7, x7, x12
 mul x12, x15, x17
 adcs x8, x8, x12
 mul x12, x16, x17
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x14, x14
 umulh x12, x14, x14
 mul x13, x15, x15
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x15, x15
 mul x13, x16, x16
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x16, x16
 mul x13, x17, x17
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x17, x17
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
 add x0, x28, #64
 ld64b x8, [x0]
 csel x15, x15, x13, cs
 bic x15, x15, x30, lsr #16
 ld64b x0, [x15]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bic x10, x10, x17, lsr #16
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bfi x11, x29, #6, #43
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x20, [x12]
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
 tbnz x14, #14, L_flnp_x1_1
L_flnp_ret_x1_1:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_flnm_x1_1
L_flnm_ret_x1_1:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 sub x28, x28, #384
.globl L_bpn_u2
L_bpn_u2:
 ld64b x8, [x26]
 sub x15, x27, #128
 ld64b x0, [x15]
 mul x14, x8, x4
 umulh x15, x8, x4
 umulh x16, x9, x4
 umulh x17, x10, x4
 umulh x20, x11, x4
 mul x12, x9, x4
 adds x15, x15, x12
 mul x12, x10, x4
 adcs x16, x16, x12
 mul x12, x11, x4
 adcs x17, x17, x12
 mul x12, x11, x5
 adcs x20, x20, x12
 adc x21, xzr, xzr
 mul x12, x8, x5
 adds x15, x15, x12
 mul x12, x9, x5
 adcs x16, x16, x12
 mul x12, x10, x5
 adcs x17, x17, x12
 umulh x12, x10, x5
 adcs x20, x20, x12
 umulh x12, x11, x5
 adc x21, x21, x12
 umulh x12, x8, x5
 adds x16, x16, x12
 umulh x12, x9, x5
 adcs x17, x17, x12
 mul x12, x10, x6
 adcs x20, x20, x12
 mul x12, x11, x6
 adcs x21, x21, x12
 adc x22, xzr, xzr
 mul x12, x8, x6
 adds x16, x16, x12
 mul x12, x9, x6
 adcs x17, x17, x12
 umulh x12, x9, x6
 adcs x20, x20, x12
 umulh x12, x10, x6
 adcs x21, x21, x12
 umulh x12, x11, x6
 adc x22, x22, x12
 umulh x12, x8, x6
 adds x17, x17, x12
 mul x12, x9, x7
 adcs x20, x20, x12
 mul x12, x10, x7
 adcs x21, x21, x12
 mul x12, x11, x7
 adcs x22, x22, x12
 adc x23, xzr, xzr
 mul x12, x8, x7
 adds x17, x17, x12
 umulh x12, x8, x7
 adcs x20, x20, x12
 umulh x12, x9, x7
 adcs x21, x21, x12
 umulh x12, x10, x7
 adcs x22, x22, x12
 umulh x12, x11, x7
 adc x23, x23, x12
 subs x12, x14, x14, lsl #32
 adds x15, x15, x14, lsl #32
 extr x13, x15, x14, #32
 adcs x16, x16, x13
 extr x30, x16, x15, #32
 adcs x17, x17, x30
 adcs x4, x14, x15
 adcs x5, x15, x16
 adcs x6, x16, xzr
 adc x7, xzr, xzr
 adds x17, x17, x12
 extr x29, x17, x16, #32
 lsr x12, x17, #32
 adcs x4, x4, x29
 adcs x5, x5, x12
 adcs x6, x6, x17
 adc x7, x7, x17
 cmp x14, x14, lsl #32
 sbcs x4, x4, x13
 sbcs x5, x5, x30
 sbcs x6, x6, x29
 sbc x7, x7, x12
 adds x4, x4, x20
 adcs x5, x5, x21
 adcs x6, x6, x22
 adcs x7, x7, x23
 b.cc L_bpn_bn_done_2
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_bpn_bn_done_2:
 st64b x4, [x26]
 mul x4, x0, x8
 umulh x5, x0, x8
 umulh x6, x1, x8
 umulh x7, x2, x8
 umulh x14, x3, x8
 mul x12, x1, x8
 adds x5, x5, x12
 mul x12, x2, x8
 adcs x6, x6, x12
 mul x12, x3, x8
 adcs x7, x7, x12
 mul x12, x3, x9
 adcs x14, x14, x12
 adc x15, xzr, xzr
 mul x12, x0, x9
 adds x5, x5, x12
 mul x12, x1, x9
 adcs x6, x6, x12
 mul x12, x2, x9
 adcs x7, x7, x12
 umulh x12, x2, x9
 adcs x14, x14, x12
 umulh x12, x3, x9
 adc x15, x15, x12
 umulh x12, x0, x9
 adds x6, x6, x12
 umulh x12, x1, x9
 adcs x7, x7, x12
 mul x12, x2, x10
 adcs x14, x14, x12
 mul x12, x3, x10
 adcs x15, x15, x12
 adc x16, xzr, xzr
 mul x12, x0, x10
 adds x6, x6, x12
 mul x12, x1, x10
 adcs x7, x7, x12
 umulh x12, x1, x10
 adcs x14, x14, x12
 umulh x12, x2, x10
 adcs x15, x15, x12
 umulh x12, x3, x10
 adc x16, x16, x12
 umulh x12, x0, x10
 adds x7, x7, x12
 mul x12, x1, x11
 adcs x14, x14, x12
 mul x12, x2, x11
 adcs x15, x15, x12
 mul x12, x3, x11
 adcs x16, x16, x12
 adc x17, xzr, xzr
 mul x12, x0, x11
 adds x7, x7, x12
 umulh x12, x0, x11
 adcs x14, x14, x12
 umulh x12, x1, x11
 adcs x15, x15, x12
 umulh x12, x2, x11
 adcs x16, x16, x12
 umulh x12, x3, x11
 adc x17, x17, x12
 subs x10, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x10
 extr x11, x7, x6, #32
 lsr x10, x7, #32
 adcs x2, x2, x11
 adcs x3, x3, x10
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x11
 sbc x13, x13, x10
 adds x20, x2, x14
 adcs x21, x3, x15
 adcs x22, x12, x16
 adcs x23, x13, x17
 b.cc L_bpn_i12_done_2
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bpn_i12_done_2:
 ld64b x0, [x18]
 add x4, x28, #256
 ld64b x10, [x4]
 adds x0, x0, x10
 adcs x1, x1, x11
 adcs x2, x2, x12
 adcs x3, x3, x13
 b.cc L_bpn_tmx2_ok_2
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bpn_tmx2_ok_2:
 mul x8, x20, x14
 umulh x16, x20, x14
 mul x10, x21, x14
 umulh x11, x21, x14
 adds x16, x16, x10
 mul x10, x22, x14
 umulh x12, x22, x14
 adcs x17, x10, x11
 mul x11, x23, x14
 umulh x13, x23, x14
 adcs x29, x11, x12
 adc x30, x13, xzr
 lsr x12, x8, #32
 subs x15, x8, x8, lsl #32
 sbc x13, x8, x12
 adds x16, x16, x8, lsl #32
 adcs x17, x17, x12
 adcs x29, x29, x15
 adcs x30, x30, x13
 b.cs L_bpn_i2_cred1_2
L_bpn_i2_m1ok_2:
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
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_bpn_i1_done_2
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_bpn_i1_done_2:
 subs x16, x4, x16
 sbcs x17, x5, x17
 sbcs x29, x6, x29
 sbcs x30, x7, x30
 b.cs L_bpn_i2_done_2
 subs x16, x16, #1
 adcs x17, x17, x24
 adcs x29, x29, xzr
 adcs x30, x30, x25
 b.cc L_bpn_i2_fold2_2
L_bpn_i2_done_2:
 st64b x0, [x27]
 add x0, x28, #128
 ld64b x8, [x0]
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x10, x10, x17, lsr #16
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bfi x11, x29, #6, #43
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x13, x13, x30, lsr #16
 ld64b x0, [x13]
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
 add x0, x28, #192
 ld64b x8, [x0]
 csel x15, x15, x13, cs
 bic x15, x15, x30, lsr #16
 ld64b x0, [x15]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bic x10, x10, x17, lsr #16
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bfi x11, x29, #6, #43
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x20, [x12]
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
 tbnz x14, #14, L_flnp_x2_2
L_flnp_ret_x2_2:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_flnm_x2_2
L_flnm_ret_x2_2:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ld64b x10, [x27]
 ld64b x0, [x28]
 bfi x0, x14, #6, #43
 ld64b x20, [x0]
 extr x29, x15, x14, #43
 bfi x1, x29, #6, #43
 ld64b x6, [x1]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bic x2, x2, x15, lsr #16
 ld64b x6, [x2]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bfi x3, x16, #6, #43
 ld64b x6, [x3]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 extr x29, x17, x16, #43
 bfi x4, x29, #6, #43
 ld64b x6, [x4]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bic x5, x5, x17, lsr #16
 ld64b x6, [x5]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 mul x5, x14, x15
 umulh x6, x14, x15
 umulh x7, x14, x16
 umulh x8, x14, x17
 umulh x9, x15, x17
 umulh x10, x16, x17
 mul x12, x15, x16
 umulh x13, x15, x16
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x14, x16
 adds x6, x6, x12
 mul x12, x14, x17
 adcs x7, x7, x12
 mul x12, x15, x17
 adcs x8, x8, x12
 mul x12, x16, x17
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x14, x14
 umulh x12, x14, x14
 mul x13, x15, x15
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x15, x15
 mul x13, x16, x16
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x16, x16
 mul x13, x17, x17
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x17, x17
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
 add x0, x28, #64
 ld64b x8, [x0]
 csel x15, x15, x13, cs
 bic x15, x15, x30, lsr #16
 ld64b x0, [x15]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bic x10, x10, x17, lsr #16
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bfi x11, x29, #6, #43
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x20, [x12]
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
 tbnz x14, #14, L_flnp_x1_2
L_flnp_ret_x1_2:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_flnm_x1_2
L_flnm_ret_x1_2:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 sub x28, x28, #384
.globl L_bpn_u3
L_bpn_u3:
 ld64b x8, [x26]
 sub x15, x27, #192
 ld64b x0, [x15]
 mul x14, x8, x4
 umulh x15, x8, x4
 umulh x16, x9, x4
 umulh x17, x10, x4
 umulh x20, x11, x4
 mul x12, x9, x4
 adds x15, x15, x12
 mul x12, x10, x4
 adcs x16, x16, x12
 mul x12, x11, x4
 adcs x17, x17, x12
 mul x12, x11, x5
 adcs x20, x20, x12
 adc x21, xzr, xzr
 mul x12, x8, x5
 adds x15, x15, x12
 mul x12, x9, x5
 adcs x16, x16, x12
 mul x12, x10, x5
 adcs x17, x17, x12
 umulh x12, x10, x5
 adcs x20, x20, x12
 umulh x12, x11, x5
 adc x21, x21, x12
 umulh x12, x8, x5
 adds x16, x16, x12
 umulh x12, x9, x5
 adcs x17, x17, x12
 mul x12, x10, x6
 adcs x20, x20, x12
 mul x12, x11, x6
 adcs x21, x21, x12
 adc x22, xzr, xzr
 mul x12, x8, x6
 adds x16, x16, x12
 mul x12, x9, x6
 adcs x17, x17, x12
 umulh x12, x9, x6
 adcs x20, x20, x12
 umulh x12, x10, x6
 adcs x21, x21, x12
 umulh x12, x11, x6
 adc x22, x22, x12
 umulh x12, x8, x6
 adds x17, x17, x12
 mul x12, x9, x7
 adcs x20, x20, x12
 mul x12, x10, x7
 adcs x21, x21, x12
 mul x12, x11, x7
 adcs x22, x22, x12
 adc x23, xzr, xzr
 mul x12, x8, x7
 adds x17, x17, x12
 umulh x12, x8, x7
 adcs x20, x20, x12
 umulh x12, x9, x7
 adcs x21, x21, x12
 umulh x12, x10, x7
 adcs x22, x22, x12
 umulh x12, x11, x7
 adc x23, x23, x12
 subs x12, x14, x14, lsl #32
 adds x15, x15, x14, lsl #32
 extr x13, x15, x14, #32
 adcs x16, x16, x13
 extr x30, x16, x15, #32
 adcs x17, x17, x30
 adcs x4, x14, x15
 adcs x5, x15, x16
 adcs x6, x16, xzr
 adc x7, xzr, xzr
 adds x17, x17, x12
 extr x29, x17, x16, #32
 lsr x12, x17, #32
 adcs x4, x4, x29
 adcs x5, x5, x12
 adcs x6, x6, x17
 adc x7, x7, x17
 cmp x14, x14, lsl #32
 sbcs x4, x4, x13
 sbcs x5, x5, x30
 sbcs x6, x6, x29
 sbc x7, x7, x12
 adds x4, x4, x20
 adcs x5, x5, x21
 adcs x6, x6, x22
 adcs x7, x7, x23
 b.cc L_bpn_bn_done_3
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_bpn_bn_done_3:
 st64b x4, [x26]
 mul x4, x0, x8
 umulh x5, x0, x8
 umulh x6, x1, x8
 umulh x7, x2, x8
 umulh x14, x3, x8
 mul x12, x1, x8
 adds x5, x5, x12
 mul x12, x2, x8
 adcs x6, x6, x12
 mul x12, x3, x8
 adcs x7, x7, x12
 mul x12, x3, x9
 adcs x14, x14, x12
 adc x15, xzr, xzr
 mul x12, x0, x9
 adds x5, x5, x12
 mul x12, x1, x9
 adcs x6, x6, x12
 mul x12, x2, x9
 adcs x7, x7, x12
 umulh x12, x2, x9
 adcs x14, x14, x12
 umulh x12, x3, x9
 adc x15, x15, x12
 umulh x12, x0, x9
 adds x6, x6, x12
 umulh x12, x1, x9
 adcs x7, x7, x12
 mul x12, x2, x10
 adcs x14, x14, x12
 mul x12, x3, x10
 adcs x15, x15, x12
 adc x16, xzr, xzr
 mul x12, x0, x10
 adds x6, x6, x12
 mul x12, x1, x10
 adcs x7, x7, x12
 umulh x12, x1, x10
 adcs x14, x14, x12
 umulh x12, x2, x10
 adcs x15, x15, x12
 umulh x12, x3, x10
 adc x16, x16, x12
 umulh x12, x0, x10
 adds x7, x7, x12
 mul x12, x1, x11
 adcs x14, x14, x12
 mul x12, x2, x11
 adcs x15, x15, x12
 mul x12, x3, x11
 adcs x16, x16, x12
 adc x17, xzr, xzr
 mul x12, x0, x11
 adds x7, x7, x12
 umulh x12, x0, x11
 adcs x14, x14, x12
 umulh x12, x1, x11
 adcs x15, x15, x12
 umulh x12, x2, x11
 adcs x16, x16, x12
 umulh x12, x3, x11
 adc x17, x17, x12
 subs x10, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x2, x4, x5
 adcs x3, x5, x6
 adcs x12, x6, xzr
 adc x13, xzr, xzr
 adds x7, x7, x10
 extr x11, x7, x6, #32
 lsr x10, x7, #32
 adcs x2, x2, x11
 adcs x3, x3, x10
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x11
 sbc x13, x13, x10
 adds x20, x2, x14
 adcs x21, x3, x15
 adcs x22, x12, x16
 adcs x23, x13, x17
 b.cc L_bpn_i12_done_3
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bpn_i12_done_3:
 ld64b x0, [x18]
 add x4, x28, #256
 ld64b x10, [x4]
 adds x0, x0, x10
 adcs x1, x1, x11
 adcs x2, x2, x12
 adcs x3, x3, x13
 b.cc L_bpn_tmx2_ok_3
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bpn_tmx2_ok_3:
 mul x8, x20, x14
 umulh x16, x20, x14
 mul x10, x21, x14
 umulh x11, x21, x14
 adds x16, x16, x10
 mul x10, x22, x14
 umulh x12, x22, x14
 adcs x17, x10, x11
 mul x11, x23, x14
 umulh x13, x23, x14
 adcs x29, x11, x12
 adc x30, x13, xzr
 lsr x12, x8, #32
 subs x15, x8, x8, lsl #32
 sbc x13, x8, x12
 adds x16, x16, x8, lsl #32
 adcs x17, x17, x12
 adcs x29, x29, x15
 adcs x30, x30, x13
 b.cs L_bpn_i2_cred1_3
L_bpn_i2_m1ok_3:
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
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_bpn_i1_done_3
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_bpn_i1_done_3:
 subs x16, x4, x16
 sbcs x17, x5, x17
 sbcs x29, x6, x29
 sbcs x30, x7, x30
 b.cs L_bpn_i2_done_3
 subs x16, x16, #1
 adcs x17, x17, x24
 adcs x29, x29, xzr
 adcs x30, x30, x25
 b.cc L_bpn_i2_fold2_3
L_bpn_i2_done_3:
 st64b x0, [x27]
 add x0, x28, #128
 ld64b x8, [x0]
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x0, [x9]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x10, x10, x17, lsr #16
 ld64b x0, [x10]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bfi x11, x29, #6, #43
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adc x22, x22, x2
 bic x13, x13, x30, lsr #16
 ld64b x0, [x13]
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
 add x0, x28, #192
 ld64b x8, [x0]
 csel x15, x15, x13, cs
 bic x15, x15, x30, lsr #16
 ld64b x0, [x15]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bic x10, x10, x17, lsr #16
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bfi x11, x29, #6, #43
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x20, [x12]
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
 tbnz x14, #14, L_flnp_x2_3
L_flnp_ret_x2_3:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_flnm_x2_3
L_flnm_ret_x2_3:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 ld64b x10, [x27]
 ld64b x0, [x28]
 bfi x0, x14, #6, #43
 ld64b x20, [x0]
 extr x29, x15, x14, #43
 bfi x1, x29, #6, #43
 ld64b x6, [x1]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bic x2, x2, x15, lsr #16
 ld64b x6, [x2]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bfi x3, x16, #6, #43
 ld64b x6, [x3]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 extr x29, x17, x16, #43
 bfi x4, x29, #6, #43
 ld64b x6, [x4]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 bic x5, x5, x17, lsr #16
 ld64b x6, [x5]
 adds x20, x20, x6
 adcs x21, x21, x7
 adc x22, x22, x8
 mul x5, x14, x15
 umulh x6, x14, x15
 umulh x7, x14, x16
 umulh x8, x14, x17
 umulh x9, x15, x17
 umulh x10, x16, x17
 mul x12, x15, x16
 umulh x13, x15, x16
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x14, x16
 adds x6, x6, x12
 mul x12, x14, x17
 adcs x7, x7, x12
 mul x12, x15, x17
 adcs x8, x8, x12
 mul x12, x16, x17
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x14, x14
 umulh x12, x14, x14
 mul x13, x15, x15
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x15, x15
 mul x13, x16, x16
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x16, x16
 mul x13, x17, x17
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x17, x17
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
 add x0, x28, #64
 ld64b x8, [x0]
 csel x15, x15, x13, cs
 bic x15, x15, x30, lsr #16
 ld64b x0, [x15]
 adds x4, x4, x20
 adcs x5, x5, x21
 adc x6, x6, x22
 bfi x8, x16, #6, #43
 ld64b x20, [x8]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x14, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x17, x16, #43
 bfi x9, x15, #6, #43
 ld64b x20, [x9]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bic x10, x10, x17, lsr #16
 ld64b x20, [x10]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 bfi x11, x29, #6, #43
 ld64b x20, [x11]
 adds x0, x0, x20
 adcs x1, x1, x21
 adcs x2, x2, x22
 adcs x3, x3, x23
 adc x13, x13, xzr
 adds x4, x4, x24
 adcs x5, x5, x25
 adc x6, x6, x26
 extr x15, x30, x29, #43
 bfi x12, x15, #6, #43
 ld64b x20, [x12]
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
 tbnz x14, #14, L_flnp_x1_3
L_flnp_ret_x1_3:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 add x1, x4, x8
 add x0, x5, x9
 add x2, x6, x10
 bfxil x0, x2, #14, #14
 bic x12, x20, x2, lsr #25
 ldadd x23, x14, [x12]
 tbnz x14, #14, L_flnm_x1_3
L_flnm_ret_x1_3:
 stp x0, x1, [x14, #0]
 stp x21, x22, [x14, #16]
 sub x28, x28, #384
 b L_bpn_u4
L_bpn_tail_init:
 str x2, [sp, #200]
.globl L_bpn_tail_loop
L_bpn_tail_loop:
 ldr x14, [sp, #200]
 sub x14, x14, #1
 str x14, [sp, #200]
 mov x6, #1
 str x6, [sp, #216]
 ldp x28, x14, [sp, #176]
 ldp x9, x11, [x19, #176]
 ldr x10, [sp, #208]
 orr x10, x10, x11
 stp x9, x10, [sp, #8]
L_bpn_dispatch:
 ldr x15, [sp, #192]
 add x27, x27, x15
 str x27, [sp, #56]
 cmp x14, #1
 b.eq L_bpn_u11
 cmp x14, #2
 b.eq L_bpn_u10
 cmp x14, #3
 b.eq L_bpn_u9
 cmp x14, #4
 b.eq L_bpn_u8
 cmp x14, #5
 b.eq L_bpn_u7
 cmp x14, #6
 b.eq L_bpn_u6
 cmp x14, #7
 b.eq L_bpn_u5
 cmp x14, #8
 b.eq L_bpn_u4
 cmp x14, #9
 b.eq L_bpn_u3
 cmp x14, #10
 b.eq L_bpn_u2
 b L_bpn_u1
.globl L_bpn_flush_common
L_bpn_flush_common:
 add x13, sp, #256
 st64b x0, [x13]
 stp x8, x9, [sp, #320]
 bic x2, x14, #0x7FFF
 stp x10, x2, [sp, #336]
 stp x18, x30, [sp, #352]
 add x8, x2, #32
 str x8, [x12]
 ubfx x1, x2, #15, #36
 ldr x0, [sp, #160]
 bl tx_col_sched_p256
 ldp x18, x30, [sp, #352]
 ldp x10, x14, [sp, #336]
 ldp x8, x9, [sp, #320]
 add x13, sp, #256
 ld64b x0, [x13]
 ret
L_bpn_i2_cred1_0:
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
 b L_bpn_i2_m1ok_0
L_bpn_i2_fold2_0:
 subs x16, x16, #1
 adcs x17, x17, x24
 adcs x29, x29, xzr
 adc x30, x30, x25
 b L_bpn_i2_done_0
L_flnp_x1_0:
 bl L_bpn_flush_common
 b L_flnp_ret_x1_0
L_flnm_x1_0:
 bl L_bpn_flush_common
 b L_flnm_ret_x1_0
L_flnp_x2_0:
 bl L_bpn_flush_common
 b L_flnp_ret_x2_0
L_flnm_x2_0:
 bl L_bpn_flush_common
 b L_flnm_ret_x2_0
L_bpn_i2_cred1_1:
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
 b L_bpn_i2_m1ok_1
L_bpn_i2_fold2_1:
 subs x16, x16, #1
 adcs x17, x17, x24
 adcs x29, x29, xzr
 adc x30, x30, x25
 b L_bpn_i2_done_1
L_flnp_x1_1:
 bl L_bpn_flush_common
 b L_flnp_ret_x1_1
L_flnm_x1_1:
 bl L_bpn_flush_common
 b L_flnm_ret_x1_1
L_flnp_x2_1:
 bl L_bpn_flush_common
 b L_flnp_ret_x2_1
L_flnm_x2_1:
 bl L_bpn_flush_common
 b L_flnm_ret_x2_1
L_bpn_i2_cred1_2:
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
 b L_bpn_i2_m1ok_2
L_bpn_i2_fold2_2:
 subs x16, x16, #1
 adcs x17, x17, x24
 adcs x29, x29, xzr
 adc x30, x30, x25
 b L_bpn_i2_done_2
L_flnp_x1_2:
 bl L_bpn_flush_common
 b L_flnp_ret_x1_2
L_flnm_x1_2:
 bl L_bpn_flush_common
 b L_flnm_ret_x1_2
L_flnp_x2_2:
 bl L_bpn_flush_common
 b L_flnp_ret_x2_2
L_flnm_x2_2:
 bl L_bpn_flush_common
 b L_flnm_ret_x2_2
L_bpn_i2_cred1_3:
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x29, x29, xzr
 sbc x30, x30, x25
 b L_bpn_i2_m1ok_3
L_bpn_i2_fold2_3:
 subs x16, x16, #1
 adcs x17, x17, x24
 adcs x29, x29, xzr
 adc x30, x30, x25
 b L_bpn_i2_done_3
L_flnp_x1_3:
 bl L_bpn_flush_common
 b L_flnp_ret_x1_3
L_flnm_x1_3:
 bl L_bpn_flush_common
 b L_flnm_ret_x1_3
L_flnp_x2_3:
 bl L_bpn_flush_common
 b L_flnp_ret_x2_3
L_flnm_x2_3:
 bl L_bpn_flush_common
 b L_flnm_ret_x2_3
