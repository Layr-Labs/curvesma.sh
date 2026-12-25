.text
.p2align 2
.globl gfp_mul_p256
gfp_mul_p256:
 ldp x3, x4, [x1, #0]
 ldp x5, x6, [x1, #16]
 ldp x7, x8, [x2, #0]
 ldp x9, x10, [x2, #16]
 mul x11, x3, x7
 umulh x12, x3, x7
 umulh x13, x4, x7
 umulh x14, x5, x7
 umulh x15, x6, x7
 mul x1, x4, x7
 adds x12, x12, x1
 mul x1, x5, x7
 adcs x13, x13, x1
 mul x1, x6, x7
 adcs x14, x14, x1
 mul x1, x6, x8
 adcs x15, x15, x1
 adc x16, xzr, xzr
 mul x1, x3, x8
 adds x12, x12, x1
 mul x1, x4, x8
 adcs x13, x13, x1
 mul x1, x5, x8
 adcs x14, x14, x1
 umulh x1, x5, x8
 adcs x15, x15, x1
 umulh x1, x6, x8
 adc x16, x16, x1
 umulh x1, x3, x8
 adds x13, x13, x1
 umulh x1, x4, x8
 adcs x14, x14, x1
 mul x1, x5, x9
 adcs x15, x15, x1
 mul x1, x6, x9
 adcs x16, x16, x1
 adc x17, xzr, xzr
 mul x1, x3, x9
 adds x13, x13, x1
 mul x1, x4, x9
 adcs x14, x14, x1
 umulh x1, x4, x9
 adcs x15, x15, x1
 umulh x1, x5, x9
 adcs x16, x16, x1
 umulh x1, x6, x9
 adc x17, x17, x1
 umulh x1, x3, x9
 adds x14, x14, x1
 mul x1, x4, x10
 adcs x15, x15, x1
 mul x1, x5, x10
 adcs x16, x16, x1
 mul x1, x6, x10
 adcs x17, x17, x1
 adc x2, xzr, xzr
 mul x1, x3, x10
 adds x14, x14, x1
 umulh x1, x3, x10
 adcs x15, x15, x1
 umulh x1, x4, x10
 adcs x16, x16, x1
 umulh x1, x5, x10
 adcs x17, x17, x1
 umulh x1, x6, x10
 adc x2, x2, x1
 subs x1, x11, x11, lsl #32
 adds x12, x12, x11, lsl #32
 extr x3, x12, x11, #32
 adcs x13, x13, x3
 extr x4, x13, x12, #32
 adcs x14, x14, x4
 adcs x5, x11, x12
 adcs x6, x12, x13
 adcs x9, x13, xzr
 adc x10, xzr, xzr
 adds x14, x14, x1
 extr x7, x14, x13, #32
 lsr x1, x14, #32
 adcs x5, x5, x7
 adcs x6, x6, x1
 adcs x9, x9, x14
 adc x10, x10, x14
 cmp x11, x11, lsl #32
 sbcs x5, x5, x3
 sbcs x6, x6, x4
 sbcs x9, x9, x7
 sbc x10, x10, x1
 adds x7, x5, x15
 adcs x8, x6, x16
 adcs x9, x9, x17
 adcs x10, x10, x2
 adc x11, xzr, xzr
 orr x12, xzr, #0xFFFFFFFF
 orr x13, xzr, #0xFFFFFFFF00000001
 adds x3, x7, #1
 sbcs x4, x8, x12
 sbcs x5, x9, xzr
 sbcs x6, x10, x13
 sbcs x11, x11, xzr
 csel x7, x3, x7, cs
 csel x8, x4, x8, cs
 csel x9, x5, x9, cs
 csel x10, x6, x10, cs
 stp x7, x8, [x0, #0]
 stp x9, x10, [x0, #16]
 ret
.globl gfp_sqr_p256
gfp_sqr_p256:
 ldp x3, x4, [x1, #0]
 ldp x5, x6, [x1, #16]
 mul x12, x3, x4
 umulh x13, x3, x4
 umulh x14, x3, x5
 umulh x15, x3, x6
 umulh x16, x4, x6
 umulh x17, x5, x6
 mul x1, x4, x5
 umulh x8, x4, x5
 adds x14, x14, x1
 adcs x15, x15, x8
 adc x16, x16, xzr
 mul x1, x3, x5
 adds x13, x13, x1
 mul x1, x3, x6
 adcs x14, x14, x1
 mul x1, x4, x6
 adcs x15, x15, x1
 mul x1, x5, x6
 adcs x16, x16, x1
 adc x17, x17, xzr
 adds x12, x12, x12
 adcs x13, x13, x13
 adcs x14, x14, x14
 adcs x15, x15, x15
 adcs x16, x16, x16
 adcs x17, x17, x17
 adc x2, xzr, xzr
 mul x11, x3, x3
 umulh x1, x3, x3
 mul x8, x4, x4
 adds x12, x12, x1
 adcs x13, x13, x8
 umulh x1, x4, x4
 mul x8, x5, x5
 adcs x14, x14, x1
 adcs x15, x15, x8
 umulh x1, x5, x5
 mul x8, x6, x6
 adcs x16, x16, x1
 adcs x17, x17, x8
 umulh x1, x6, x6
 adc x2, x2, x1
 subs x1, x11, x11, lsl #32
 adds x12, x12, x11, lsl #32
 extr x3, x12, x11, #32
 adcs x13, x13, x3
 extr x4, x13, x12, #32
 adcs x14, x14, x4
 adcs x5, x11, x12
 adcs x6, x12, x13
 adcs x9, x13, xzr
 adc x10, xzr, xzr
 adds x14, x14, x1
 extr x7, x14, x13, #32
 lsr x1, x14, #32
 adcs x5, x5, x7
 adcs x6, x6, x1
 adcs x9, x9, x14
 adc x10, x10, x14
 cmp x11, x11, lsl #32
 sbcs x5, x5, x3
 sbcs x6, x6, x4
 sbcs x9, x9, x7
 sbc x10, x10, x1
 adds x7, x5, x15
 adcs x8, x6, x16
 adcs x9, x9, x17
 adcs x10, x10, x2
 adc x11, xzr, xzr
 orr x12, xzr, #0xFFFFFFFF
 orr x13, xzr, #0xFFFFFFFF00000001
 adds x3, x7, #1
 sbcs x4, x8, x12
 sbcs x5, x9, xzr
 sbcs x6, x10, x13
 sbcs x11, x11, xzr
 csel x7, x3, x7, cs
 csel x8, x4, x8, cs
 csel x9, x5, x9, cs
 csel x10, x6, x10, cs
 stp x7, x8, [x0, #0]
 stp x9, x10, [x0, #16]
 ret
gfp_sqr_n_p256:
 stp x19, x20, [sp, #-64]!
 str x0, [sp, #16]
 ldp x3, x4, [x1, #0]
 ldp x5, x6, [x1, #16]
 orr x19, xzr, #0xFFFFFFFF
 orr x20, xzr, #0xFFFFFFFF00000001
L_sqn_loop:
 mul x12, x3, x4
 umulh x13, x3, x4
 umulh x14, x3, x5
 umulh x15, x3, x6
 umulh x16, x4, x6
 umulh x17, x5, x6
 mul x1, x4, x5
 umulh x8, x4, x5
 adds x14, x14, x1
 adcs x15, x15, x8
 adc x16, x16, xzr
 mul x1, x3, x5
 adds x13, x13, x1
 mul x1, x3, x6
 adcs x14, x14, x1
 mul x1, x4, x6
 adcs x15, x15, x1
 mul x1, x5, x6
 adcs x16, x16, x1
 adc x17, x17, xzr
 adds x12, x12, x12
 adcs x13, x13, x13
 adcs x14, x14, x14
 adcs x15, x15, x15
 adcs x16, x16, x16
 adcs x17, x17, x17
 adc x0, xzr, xzr
 mul x11, x3, x3
 umulh x1, x3, x3
 mul x8, x4, x4
 adds x12, x12, x1
 adcs x13, x13, x8
 umulh x1, x4, x4
 mul x8, x5, x5
 adcs x14, x14, x1
 adcs x15, x15, x8
 umulh x1, x5, x5
 mul x8, x6, x6
 adcs x16, x16, x1
 adcs x17, x17, x8
 umulh x1, x6, x6
 adc x0, x0, x1
 subs x1, x11, x11, lsl #32
 adds x12, x12, x11, lsl #32
 extr x3, x12, x11, #32
 adcs x13, x13, x3
 extr x4, x13, x12, #32
 adcs x14, x14, x4
 adcs x5, x11, x12
 adcs x6, x12, x13
 adcs x9, x13, xzr
 adc x10, xzr, xzr
 adds x14, x14, x1
 extr x7, x14, x13, #32
 lsr x1, x14, #32
 adcs x5, x5, x7
 adcs x6, x6, x1
 adcs x9, x9, x14
 adc x10, x10, x14
 cmp x11, x11, lsl #32
 sbcs x5, x5, x3
 sbcs x6, x6, x4
 sbcs x9, x9, x7
 sbc x10, x10, x1
 adds x7, x5, x15
 adcs x8, x6, x16
 adcs x9, x9, x17
 adcs x10, x10, x0
 adc x11, xzr, xzr
 adds x3, x7, #1
 sbcs x4, x8, x19
 sbcs x5, x9, xzr
 sbcs x6, x10, x20
 sbcs x11, x11, xzr
 csel x3, x3, x7, cs
 csel x4, x4, x8, cs
 csel x5, x5, x9, cs
 csel x6, x6, x10, cs
 subs x2, x2, #1
 b.ne L_sqn_loop
L_sqn_done:
 ldr x0, [sp, #16]
 stp x3, x4, [x0, #0]
 stp x5, x6, [x0, #16]
 ldp x19, x20, [sp], #64
 ret
.globl gfp_inv_p256
gfp_inv_p256:
 stp x19, x20, [sp, #-320]!
 stp x21, x30, [sp, #16]
 mov x19, x0
 ldp x2, x3, [x1, #0]
 ldp x4, x5, [x1, #16]
 orr x6, xzr, #0xFFFFFFFF
 orr x7, xzr, #0xFFFFFFFF00000001
 adds x8, x2, #1
 sbcs x9, x3, x6
 sbcs x10, x4, xzr
 sbcs x11, x5, x7
 csel x2, x8, x2, cs
 csel x3, x9, x3, cs
 csel x4, x10, x4, cs
 csel x5, x11, x5, cs
 add x20, sp, #256
 stp x2, x3, [x20, #0]
 stp x4, x5, [x20, #16]
 add x0, sp, #224
 mov x1, x20
 bl gfp_sqr_p256
 add x0, sp, #32
 add x1, sp, #224
 mov x2, x20
 bl gfp_mul_p256
 add x0, sp, #224
 add x1, sp, #32
 mov x2, #2
 bl gfp_sqr_n_p256
 add x0, sp, #64
 add x1, sp, #224
 add x2, sp, #32
 bl gfp_mul_p256
 add x0, sp, #224
 add x1, sp, #64
 mov x2, #4
 bl gfp_sqr_n_p256
 add x0, sp, #96
 add x1, sp, #224
 add x2, sp, #64
 bl gfp_mul_p256
 add x0, sp, #224
 add x1, sp, #96
 mov x2, #8
 bl gfp_sqr_n_p256
 add x0, sp, #128
 add x1, sp, #224
 add x2, sp, #96
 bl gfp_mul_p256
 add x0, sp, #224
 add x1, sp, #128
 mov x2, #16
 bl gfp_sqr_n_p256
 add x0, sp, #160
 add x1, sp, #224
 add x2, sp, #128
 bl gfp_mul_p256
 add x0, sp, #192
 add x1, sp, #160
 mov x2, #32
 bl gfp_sqr_n_p256
 add x0, sp, #192
 add x1, sp, #192
 mov x2, x20
 bl gfp_mul_p256
 add x0, sp, #192
 add x1, sp, #192
 mov x2, #128
 bl gfp_sqr_n_p256
 add x0, sp, #192
 add x1, sp, #192
 add x2, sp, #160
 bl gfp_mul_p256
 add x0, sp, #192
 add x1, sp, #192
 mov x2, #32
 bl gfp_sqr_n_p256
 add x0, sp, #192
 add x1, sp, #192
 add x2, sp, #160
 bl gfp_mul_p256
 add x0, sp, #192
 add x1, sp, #192
 mov x2, #16
 bl gfp_sqr_n_p256
 add x0, sp, #192
 add x1, sp, #192
 add x2, sp, #128
 bl gfp_mul_p256
 add x0, sp, #192
 add x1, sp, #192
 mov x2, #8
 bl gfp_sqr_n_p256
 add x0, sp, #192
 add x1, sp, #192
 add x2, sp, #96
 bl gfp_mul_p256
 add x0, sp, #192
 add x1, sp, #192
 mov x2, #4
 bl gfp_sqr_n_p256
 add x0, sp, #192
 add x1, sp, #192
 add x2, sp, #64
 bl gfp_mul_p256
 add x0, sp, #192
 add x1, sp, #192
 mov x2, #2
 bl gfp_sqr_n_p256
 add x0, sp, #192
 add x1, sp, #192
 add x2, sp, #32
 bl gfp_mul_p256
 add x0, sp, #192
 add x1, sp, #192
 mov x2, #2
 bl gfp_sqr_n_p256
 mov x0, x19
 add x1, sp, #192
 mov x2, x20
 bl gfp_mul_p256
 ldp x21, x30, [sp, #16]
 ldp x19, x20, [sp], #320
 ret
gfp_sub_mod_p:
 ldp x3, x4, [x1, #0]
 ldp x5, x6, [x1, #16]
 ldp x7, x8, [x2, #0]
 ldp x9, x10, [x2, #16]
 subs x3, x3, x7
 sbcs x4, x4, x8
 sbcs x5, x5, x9
 sbcs x6, x6, x10
 sbc x11, xzr, xzr
 lsr x7, x11, #32
 and x12, x11, #0xFFFFFFFF00000001
 adds x3, x3, x11
 adcs x4, x4, x7
 adcs x5, x5, xzr
 adc x6, x6, x12
L_gsub_ok:
 stp x3, x4, [x0, #0]
 stp x5, x6, [x0, #16]
 ret
.globl fe_red_ct
fe_red_ct:
 ldp x6, x7, [x1, #0]
 ldp x8, x9, [x1, #16]
 orr x4, xzr, #0xFFFFFFFF
 orr x5, xzr, #0xFFFFFFFF00000001
 adds x10, x6, #1
 sbcs x11, x7, x4
 sbcs x12, x8, xzr
 sbcs x13, x9, x5
 csel x6, x10, x6, cs
 csel x7, x11, x7, cs
 csel x8, x12, x8, cs
 csel x9, x13, x9, cs
 stp x6, x7, [x0, #0]
 stp x8, x9, [x0, #16]
 ret
.globl fe_add_ct
fe_add_ct:
 ldp x6, x7, [x1, #0]
 ldp x8, x9, [x1, #16]
 ldp x10, x11, [x2, #0]
 ldp x12, x13, [x2, #16]
 adds x6, x6, x10
 adcs x7, x7, x11
 adcs x8, x8, x12
 adcs x9, x9, x13
 cset x5, cs
 orr x4, xzr, #0xFFFFFFFF
 adds x14, x6, #1
 sbcs x15, x7, x4
 sbcs x16, x8, xzr
 orr x4, xzr, #0xFFFFFFFF00000001
 sbcs x17, x9, x4
 sbcs x5, x5, xzr
 csel x6, x14, x6, cs
 csel x7, x15, x7, cs
 csel x8, x16, x8, cs
 csel x9, x17, x9, cs
 stp x6, x7, [x0, #0]
 stp x8, x9, [x0, #16]
 ret
.globl fe_sub_ct
fe_sub_ct:
 ldp x6, x7, [x1, #0]
 ldp x8, x9, [x1, #16]
 ldp x10, x11, [x2, #0]
 ldp x12, x13, [x2, #16]
 subs x6, x6, x10
 sbcs x7, x7, x11
 sbcs x8, x8, x12
 sbcs x9, x9, x13
 sbc x4, xzr, xzr
 lsr x10, x4, #32
 and x5, x4, #0xFFFFFFFF00000001
 adds x6, x6, x4
 adcs x7, x7, x10
 adcs x8, x8, xzr
 adc x9, x9, x5
 stp x6, x7, [x0, #0]
 stp x8, x9, [x0, #16]
 ret
.globl ychain_batch_p256
ychain_batch_p256:
 sub sp, sp, #128
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 stp x29, x30, [sp, #80]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 mov x22, x3
 orr x27, xzr, #0xFFFFFFFF
 orr x28, xzr, #0xFFFFFFFF00000001
 mov x23, #0
L_yc_fwd:
 lsl x24, x23, #6
 add x29, x19, x24
 add x26, x20, x24
 ldp x0, x1, [x29, #0]
 ldp x2, x3, [x29, #16]
 ldp x4, x5, [x26, #0]
 ldp x6, x7, [x26, #16]
 subs x0, x0, x4
 sbcs x1, x1, x5
 sbcs x2, x2, x6
 sbcs x3, x3, x7
 b.cs L_yc_sub0_ok
 subs x0, x0, #1
 adcs x1, x1, x27
 adcs x2, x2, xzr
 adc x3, x3, x28
L_yc_sub0_ok:
 add x26, x21, x24
 stp x0, x1, [x26, #0]
 stp x2, x3, [x26, #16]
 cbnz x23, L_yc_mul
L_yc_fwd_l0:
 stp x0, x1, [x21, #32]
 stp x2, x3, [x21, #48]
 b L_yc_fnext
L_yc_mul:
 ldp x4, x5, [x26, #-32]
 ldp x6, x7, [x26, #-16]
 mul x8, x0, x4
 umulh x9, x0, x4
 umulh x10, x1, x4
 umulh x11, x2, x4
 umulh x12, x3, x4
 mul x16, x1, x4
 adds x9, x9, x16
 mul x16, x2, x4
 adcs x10, x10, x16
 mul x16, x3, x4
 adcs x11, x11, x16
 mul x16, x3, x5
 adcs x12, x12, x16
 adc x13, xzr, xzr
 mul x16, x0, x5
 adds x9, x9, x16
 mul x16, x1, x5
 adcs x10, x10, x16
 mul x16, x2, x5
 adcs x11, x11, x16
 umulh x16, x2, x5
 adcs x12, x12, x16
 umulh x16, x3, x5
 adc x13, x13, x16
 umulh x16, x0, x5
 adds x10, x10, x16
 umulh x16, x1, x5
 adcs x11, x11, x16
 mul x16, x2, x6
 adcs x12, x12, x16
 mul x16, x3, x6
 adcs x13, x13, x16
 adc x14, xzr, xzr
 mul x16, x0, x6
 adds x10, x10, x16
 mul x16, x1, x6
 adcs x11, x11, x16
 umulh x16, x1, x6
 adcs x12, x12, x16
 umulh x16, x2, x6
 adcs x13, x13, x16
 umulh x16, x3, x6
 adc x14, x14, x16
 umulh x16, x0, x6
 adds x11, x11, x16
 mul x16, x1, x7
 adcs x12, x12, x16
 mul x16, x2, x7
 adcs x13, x13, x16
 mul x16, x3, x7
 adcs x14, x14, x16
 adc x15, xzr, xzr
 mul x16, x0, x7
 adds x11, x11, x16
 umulh x16, x0, x7
 adcs x12, x12, x16
 umulh x16, x1, x7
 adcs x13, x13, x16
 umulh x16, x2, x7
 adcs x14, x14, x16
 umulh x16, x3, x7
 adc x15, x15, x16
 subs x16, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x4, x8, x9
 adcs x5, x9, x10
 adcs x6, x10, xzr
 adc x7, xzr, xzr
 adds x11, x11, x16
 extr x2, x11, x10, #32
 lsr x16, x11, #32
 adcs x4, x4, x2
 adcs x5, x5, x16
 adcs x6, x6, x11
 adc x7, x7, x11
 cmp x8, x8, lsl #32
 sbcs x4, x4, x0
 sbcs x5, x5, x1
 sbcs x6, x6, x2
 sbc x7, x7, x16
 adds x0, x4, x12
 adcs x1, x5, x13
 adcs x2, x6, x14
 adcs x3, x7, x15
 b.cc L_yc_fmul_ok
 adds x0, x0, #1
 sbcs x1, x1, x27
 sbcs x2, x2, xzr
 sbc x3, x3, x28
L_yc_fmul_ok:
 stp x0, x1, [x26, #32]
 stp x2, x3, [x26, #48]
L_yc_fnext:
 add x23, x23, #1
 cmp x23, x22
 b.lo L_yc_fwd
L_yc_mid:
 lsl x25, x22, #6
 add x25, x21, x25
 sub x1, x25, #32
 mov x0, x25
 bl gfp_inv_p256
 sub x23, x22, #1
L_yc_bwd:
 lsl x24, x23, #6
 add x29, x21, x24
 ldp x0, x1, [x25, #0]
 ldp x2, x3, [x25, #16]
 cbz x23, L_yc_last
L_yc_bwd_mul:
 ldp x4, x5, [x29, #-32]
 ldp x6, x7, [x29, #-16]
 mul x8, x0, x4
 umulh x9, x0, x4
 umulh x10, x1, x4
 umulh x11, x2, x4
 umulh x12, x3, x4
 mul x16, x1, x4
 adds x9, x9, x16
 mul x16, x2, x4
 adcs x10, x10, x16
 mul x16, x3, x4
 adcs x11, x11, x16
 mul x16, x3, x5
 adcs x12, x12, x16
 adc x13, xzr, xzr
 mul x16, x0, x5
 adds x9, x9, x16
 mul x16, x1, x5
 adcs x10, x10, x16
 mul x16, x2, x5
 adcs x11, x11, x16
 umulh x16, x2, x5
 adcs x12, x12, x16
 umulh x16, x3, x5
 adc x13, x13, x16
 umulh x16, x0, x5
 adds x10, x10, x16
 umulh x16, x1, x5
 adcs x11, x11, x16
 mul x16, x2, x6
 adcs x12, x12, x16
 mul x16, x3, x6
 adcs x13, x13, x16
 adc x14, xzr, xzr
 mul x16, x0, x6
 adds x10, x10, x16
 mul x16, x1, x6
 adcs x11, x11, x16
 umulh x16, x1, x6
 adcs x12, x12, x16
 umulh x16, x2, x6
 adcs x13, x13, x16
 umulh x16, x3, x6
 adc x14, x14, x16
 umulh x16, x0, x6
 adds x11, x11, x16
 mul x16, x1, x7
 adcs x12, x12, x16
 mul x16, x2, x7
 adcs x13, x13, x16
 mul x16, x3, x7
 adcs x14, x14, x16
 adc x15, xzr, xzr
 mul x16, x0, x7
 adds x11, x11, x16
 umulh x16, x0, x7
 adcs x12, x12, x16
 umulh x16, x1, x7
 adcs x13, x13, x16
 umulh x16, x2, x7
 adcs x14, x14, x16
 umulh x16, x3, x7
 adc x15, x15, x16
 subs x16, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x4, x8, x9
 adcs x5, x9, x10
 adcs x6, x10, xzr
 adc x7, xzr, xzr
 adds x11, x11, x16
 extr x2, x11, x10, #32
 lsr x16, x11, #32
 adcs x4, x4, x2
 adcs x5, x5, x16
 adcs x6, x6, x11
 adc x7, x7, x11
 cmp x8, x8, lsl #32
 sbcs x4, x4, x0
 sbcs x5, x5, x1
 sbcs x6, x6, x2
 sbc x7, x7, x16
 adds x0, x4, x12
 adcs x1, x5, x13
 adcs x2, x6, x14
 adcs x3, x7, x15
 b.cc L_yc_bm1_ok
 adds x0, x0, #1
 sbcs x1, x1, x27
 sbcs x2, x2, xzr
 sbc x3, x3, x28
L_yc_bm1_ok:
 stp x0, x1, [x25, #32]
 stp x2, x3, [x25, #48]
 ldp x0, x1, [x25, #0]
 ldp x2, x3, [x25, #16]
 ldp x4, x5, [x29, #0]
 ldp x6, x7, [x29, #16]
 mul x8, x0, x4
 umulh x9, x0, x4
 umulh x10, x1, x4
 umulh x11, x2, x4
 umulh x12, x3, x4
 mul x16, x1, x4
 adds x9, x9, x16
 mul x16, x2, x4
 adcs x10, x10, x16
 mul x16, x3, x4
 adcs x11, x11, x16
 mul x16, x3, x5
 adcs x12, x12, x16
 adc x13, xzr, xzr
 mul x16, x0, x5
 adds x9, x9, x16
 mul x16, x1, x5
 adcs x10, x10, x16
 mul x16, x2, x5
 adcs x11, x11, x16
 umulh x16, x2, x5
 adcs x12, x12, x16
 umulh x16, x3, x5
 adc x13, x13, x16
 umulh x16, x0, x5
 adds x10, x10, x16
 umulh x16, x1, x5
 adcs x11, x11, x16
 mul x16, x2, x6
 adcs x12, x12, x16
 mul x16, x3, x6
 adcs x13, x13, x16
 adc x14, xzr, xzr
 mul x16, x0, x6
 adds x10, x10, x16
 mul x16, x1, x6
 adcs x11, x11, x16
 umulh x16, x1, x6
 adcs x12, x12, x16
 umulh x16, x2, x6
 adcs x13, x13, x16
 umulh x16, x3, x6
 adc x14, x14, x16
 umulh x16, x0, x6
 adds x11, x11, x16
 mul x16, x1, x7
 adcs x12, x12, x16
 mul x16, x2, x7
 adcs x13, x13, x16
 mul x16, x3, x7
 adcs x14, x14, x16
 adc x15, xzr, xzr
 mul x16, x0, x7
 adds x11, x11, x16
 umulh x16, x0, x7
 adcs x12, x12, x16
 umulh x16, x1, x7
 adcs x13, x13, x16
 umulh x16, x2, x7
 adcs x14, x14, x16
 umulh x16, x3, x7
 adc x15, x15, x16
 subs x16, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x4, x8, x9
 adcs x5, x9, x10
 adcs x6, x10, xzr
 adc x7, xzr, xzr
 adds x11, x11, x16
 extr x2, x11, x10, #32
 lsr x16, x11, #32
 adcs x4, x4, x2
 adcs x5, x5, x16
 adcs x6, x6, x11
 adc x7, x7, x11
 cmp x8, x8, lsl #32
 sbcs x4, x4, x0
 sbcs x5, x5, x1
 sbcs x6, x6, x2
 sbc x7, x7, x16
 adds x0, x4, x12
 adcs x1, x5, x13
 adcs x2, x6, x14
 adcs x3, x7, x15
 b.cc L_yc_bm2_ok
 adds x0, x0, #1
 sbcs x1, x1, x27
 sbcs x2, x2, xzr
 sbc x3, x3, x28
L_yc_bm2_ok:
 stp x0, x1, [x25, #0]
 stp x2, x3, [x25, #16]
 ldp x4, x5, [x25, #32]
 ldp x6, x7, [x25, #48]
 b L_yc_add
L_yc_last:
 mov x4, x0
 mov x5, x1
 mov x6, x2
 mov x7, x3
L_yc_add:
 add x29, x19, x24
 add x26, x20, x24
 ldp x0, x1, [x29, #32]
 ldp x2, x3, [x29, #48]
 ldp x8, x9, [x26, #32]
 ldp x10, x11, [x26, #48]
 subs x0, x0, x8
 sbcs x1, x1, x9
 sbcs x2, x2, x10
 sbcs x3, x3, x11
 b.cs L_yc_sub1_ok
 subs x0, x0, #1
 adcs x1, x1, x27
 adcs x2, x2, xzr
 adc x3, x3, x28
L_yc_sub1_ok:
 mul x8, x0, x4
 umulh x9, x0, x4
 umulh x10, x1, x4
 umulh x11, x2, x4
 umulh x12, x3, x4
 mul x16, x1, x4
 adds x9, x9, x16
 mul x16, x2, x4
 adcs x10, x10, x16
 mul x16, x3, x4
 adcs x11, x11, x16
 mul x16, x3, x5
 adcs x12, x12, x16
 adc x13, xzr, xzr
 mul x16, x0, x5
 adds x9, x9, x16
 mul x16, x1, x5
 adcs x10, x10, x16
 mul x16, x2, x5
 adcs x11, x11, x16
 umulh x16, x2, x5
 adcs x12, x12, x16
 umulh x16, x3, x5
 adc x13, x13, x16
 umulh x16, x0, x5
 adds x10, x10, x16
 umulh x16, x1, x5
 adcs x11, x11, x16
 mul x16, x2, x6
 adcs x12, x12, x16
 mul x16, x3, x6
 adcs x13, x13, x16
 adc x14, xzr, xzr
 mul x16, x0, x6
 adds x10, x10, x16
 mul x16, x1, x6
 adcs x11, x11, x16
 umulh x16, x1, x6
 adcs x12, x12, x16
 umulh x16, x2, x6
 adcs x13, x13, x16
 umulh x16, x3, x6
 adc x14, x14, x16
 umulh x16, x0, x6
 adds x11, x11, x16
 mul x16, x1, x7
 adcs x12, x12, x16
 mul x16, x2, x7
 adcs x13, x13, x16
 mul x16, x3, x7
 adcs x14, x14, x16
 adc x15, xzr, xzr
 mul x16, x0, x7
 adds x11, x11, x16
 umulh x16, x0, x7
 adcs x12, x12, x16
 umulh x16, x1, x7
 adcs x13, x13, x16
 umulh x16, x2, x7
 adcs x14, x14, x16
 umulh x16, x3, x7
 adc x15, x15, x16
 subs x16, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x4, x8, x9
 adcs x5, x9, x10
 adcs x6, x10, xzr
 adc x7, xzr, xzr
 adds x11, x11, x16
 extr x2, x11, x10, #32
 lsr x16, x11, #32
 adcs x4, x4, x2
 adcs x5, x5, x16
 adcs x6, x6, x11
 adc x7, x7, x11
 cmp x8, x8, lsl #32
 sbcs x4, x4, x0
 sbcs x5, x5, x1
 sbcs x6, x6, x2
 sbc x7, x7, x16
 adds x0, x4, x12
 adcs x1, x5, x13
 adcs x2, x6, x14
 adcs x3, x7, x15
 adc x8, xzr, xzr
 adds x4, x0, #1
 sbcs x5, x1, x27
 sbcs x6, x2, xzr
 sbcs x7, x3, x28
 sbcs x8, x8, xzr
 csel x0, x4, x0, cs
 csel x1, x5, x1, cs
 csel x2, x6, x2, cs
 csel x3, x7, x3, cs
 stp x0, x1, [x25, #64]
 stp x2, x3, [x25, #80]
 mul x9, x0, x1
 umulh x10, x0, x1
 umulh x11, x0, x2
 umulh x12, x0, x3
 umulh x13, x1, x3
 umulh x14, x2, x3
 mul x16, x1, x2
 umulh x17, x1, x2
 adds x11, x11, x16
 adcs x12, x12, x17
 adc x13, x13, xzr
 mul x16, x0, x2
 adds x10, x10, x16
 mul x16, x0, x3
 adcs x11, x11, x16
 mul x16, x1, x3
 adcs x12, x12, x16
 mul x16, x2, x3
 adcs x13, x13, x16
 adc x14, x14, xzr
 adds x9, x9, x9
 adcs x10, x10, x10
 adcs x11, x11, x11
 adcs x12, x12, x12
 adcs x13, x13, x13
 adcs x14, x14, x14
 adc x15, xzr, xzr
 mul x8, x0, x0
 umulh x16, x0, x0
 mul x17, x1, x1
 adds x9, x9, x16
 adcs x10, x10, x17
 umulh x16, x1, x1
 mul x17, x2, x2
 adcs x11, x11, x16
 adcs x12, x12, x17
 umulh x16, x2, x2
 mul x17, x3, x3
 adcs x13, x13, x16
 adcs x14, x14, x17
 umulh x16, x3, x3
 adc x15, x15, x16
 subs x16, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x4, x8, x9
 adcs x5, x9, x10
 adcs x6, x10, xzr
 adc x7, xzr, xzr
 adds x11, x11, x16
 extr x2, x11, x10, #32
 lsr x16, x11, #32
 adcs x4, x4, x2
 adcs x5, x5, x16
 adcs x6, x6, x11
 adc x7, x7, x11
 cmp x8, x8, lsl #32
 sbcs x4, x4, x0
 sbcs x5, x5, x1
 sbcs x6, x6, x2
 sbc x7, x7, x16
 adds x0, x4, x12
 adcs x1, x5, x13
 adcs x2, x6, x14
 adcs x3, x7, x15
 adc x8, xzr, xzr
 adds x4, x0, #1
 sbcs x5, x1, x27
 sbcs x6, x2, xzr
 sbcs x7, x3, x28
 sbcs x8, x8, xzr
 csel x0, x4, x0, cs
 csel x1, x5, x1, cs
 csel x2, x6, x2, cs
 csel x3, x7, x3, cs
 ldp x4, x5, [x29, #0]
 ldp x6, x7, [x29, #16]
 subs x0, x0, x4
 sbcs x1, x1, x5
 sbcs x2, x2, x6
 sbcs x3, x3, x7
 b.cs L_yc_sub2_ok
 subs x0, x0, #1
 adcs x1, x1, x27
 adcs x2, x2, xzr
 adc x3, x3, x28
L_yc_sub2_ok:
 ldp x4, x5, [x26, #0]
 ldp x6, x7, [x26, #16]
 subs x0, x0, x4
 sbcs x1, x1, x5
 sbcs x2, x2, x6
 sbcs x3, x3, x7
 b.cs L_yc_sub3_ok
 subs x0, x0, #1
 adcs x1, x1, x27
 adcs x2, x2, xzr
 adc x3, x3, x28
L_yc_sub3_ok:
 stp x0, x1, [x29, #0]
 stp x2, x3, [x29, #16]
 subs x0, x4, x0
 sbcs x1, x5, x1
 sbcs x2, x6, x2
 sbcs x3, x7, x3
 b.cs L_yc_sub4_ok
 subs x0, x0, #1
 adcs x1, x1, x27
 adcs x2, x2, xzr
 adc x3, x3, x28
L_yc_sub4_ok:
 ldp x4, x5, [x25, #64]
 ldp x6, x7, [x25, #80]
 mul x8, x0, x4
 umulh x9, x0, x4
 umulh x10, x1, x4
 umulh x11, x2, x4
 umulh x12, x3, x4
 mul x16, x1, x4
 adds x9, x9, x16
 mul x16, x2, x4
 adcs x10, x10, x16
 mul x16, x3, x4
 adcs x11, x11, x16
 mul x16, x3, x5
 adcs x12, x12, x16
 adc x13, xzr, xzr
 mul x16, x0, x5
 adds x9, x9, x16
 mul x16, x1, x5
 adcs x10, x10, x16
 mul x16, x2, x5
 adcs x11, x11, x16
 umulh x16, x2, x5
 adcs x12, x12, x16
 umulh x16, x3, x5
 adc x13, x13, x16
 umulh x16, x0, x5
 adds x10, x10, x16
 umulh x16, x1, x5
 adcs x11, x11, x16
 mul x16, x2, x6
 adcs x12, x12, x16
 mul x16, x3, x6
 adcs x13, x13, x16
 adc x14, xzr, xzr
 mul x16, x0, x6
 adds x10, x10, x16
 mul x16, x1, x6
 adcs x11, x11, x16
 umulh x16, x1, x6
 adcs x12, x12, x16
 umulh x16, x2, x6
 adcs x13, x13, x16
 umulh x16, x3, x6
 adc x14, x14, x16
 umulh x16, x0, x6
 adds x11, x11, x16
 mul x16, x1, x7
 adcs x12, x12, x16
 mul x16, x2, x7
 adcs x13, x13, x16
 mul x16, x3, x7
 adcs x14, x14, x16
 adc x15, xzr, xzr
 mul x16, x0, x7
 adds x11, x11, x16
 umulh x16, x0, x7
 adcs x12, x12, x16
 umulh x16, x1, x7
 adcs x13, x13, x16
 umulh x16, x2, x7
 adcs x14, x14, x16
 umulh x16, x3, x7
 adc x15, x15, x16
 subs x16, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x4, x8, x9
 adcs x5, x9, x10
 adcs x6, x10, xzr
 adc x7, xzr, xzr
 adds x11, x11, x16
 extr x2, x11, x10, #32
 lsr x16, x11, #32
 adcs x4, x4, x2
 adcs x5, x5, x16
 adcs x6, x6, x11
 adc x7, x7, x11
 cmp x8, x8, lsl #32
 sbcs x4, x4, x0
 sbcs x5, x5, x1
 sbcs x6, x6, x2
 sbc x7, x7, x16
 adds x0, x4, x12
 adcs x1, x5, x13
 adcs x2, x6, x14
 adcs x3, x7, x15
 adc x8, xzr, xzr
 adds x4, x0, #1
 sbcs x5, x1, x27
 sbcs x6, x2, xzr
 sbcs x7, x3, x28
 sbcs x8, x8, xzr
 csel x0, x4, x0, cs
 csel x1, x5, x1, cs
 csel x2, x6, x2, cs
 csel x3, x7, x3, cs
 ldp x4, x5, [x26, #32]
 ldp x6, x7, [x26, #48]
 subs x0, x0, x4
 sbcs x1, x1, x5
 sbcs x2, x2, x6
 sbcs x3, x3, x7
 b.cs L_yc_sub5_ok
 subs x0, x0, #1
 adcs x1, x1, x27
 adcs x2, x2, xzr
 adc x3, x3, x28
L_yc_sub5_ok:
 stp x0, x1, [x29, #32]
 stp x2, x3, [x29, #48]
 subs x23, x23, #1
 b.pl L_yc_bwd
L_yc_epi:
 ldp x29, x30, [sp, #80]
 ldp x27, x28, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #128
 ret
.globl yprep_frac256_p256
yprep_frac256_p256:
 stp x19, x20, [sp, #-128]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 ldp x4, x5, [x1, #0]
 ldp x6, x7, [x1, #16]
 mov x19, x4
 mov x20, x5
 mov x21, x6
 mov x22, x7
 mov x8, #0
 mov x9, #0
 mov x10, #0
 mov x11, #0
 mov x12, x4
 mov x13, x5
 mov x14, x6
 mov x15, x7
 mov x28, #4
L_yf_loop:
 adds x8, x8, x12
 adcs x9, x9, x13
 adcs x10, x10, x14
 adcs x11, x11, x15
 adc x23, xzr, xzr
 lsl x2, x12, #32
 extr x3, x13, x12, #32
 extr x4, x14, x13, #32
 extr x5, x15, x14, #32
 lsr x6, x15, #32
 adds x11, x11, x2
 adcs x23, x23, x3
 adcs x24, x4, xzr
 adcs x25, x5, xzr
 adc x26, x6, xzr
 subs x11, x11, x12
 sbcs x23, x23, x13
 sbcs x24, x24, x14
 sbcs x25, x25, x15
 sbc x26, x26, xzr
 subs x9, x9, x2
 sbcs x10, x10, x3
 sbcs x11, x11, x4
 sbcs x23, x23, x5
 sbcs x24, x24, x6
 sbcs x25, x25, xzr
 sbc x26, x26, xzr
 adds x19, x19, x23
 adcs x20, x20, x24
 adcs x21, x21, x25
 adc x22, x22, x26
 adds x8, x8, x23
 adcs x9, x9, x24
 adcs x10, x10, x25
 adcs x11, x11, x26
 adc x12, xzr, xzr
 lsl x2, x23, #32
 extr x3, x24, x23, #32
 extr x4, x25, x24, #32
 extr x5, x26, x25, #32
 lsr x6, x26, #32
 adds x11, x11, x2
 adcs x12, x12, x3
 adcs x13, x4, xzr
 adcs x14, x5, xzr
 adc x15, x6, xzr
 subs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 sbcs x14, x14, x26
 sbc x15, x15, xzr
 subs x9, x9, x2
 sbcs x10, x10, x3
 sbcs x11, x11, x4
 sbcs x12, x12, x5
 sbcs x13, x13, x6
 sbcs x14, x14, xzr
 sbc x15, x15, xzr
 adds x19, x19, x12
 adcs x20, x20, x13
 adcs x21, x21, x14
 adc x22, x22, x15
 subs x28, x28, #1
 b.ne L_yf_loop
L_yf_tail:
 neg x12, x12
 orr x2, xzr, #0xFFFFFFFF
 orr x3, xzr, #0xFFFFFFFF00000001
 and x4, x12, #1
 bic x5, x12, x2
 bic x6, x12, x3
 adds x8, x8, x4
 adcs x9, x9, x5
 adcs x10, x10, x12
 adc x11, x11, x6
 adds x4, x8, #1
 sbcs x5, x9, x2
 sbcs x6, x10, xzr
 sbcs x7, x11, x3
 b.cc L_yf_done
 mov x8, x4
 mov x9, x5
 mov x10, x6
 mov x11, x7
 adds x19, x19, #1
 adcs x20, x20, xzr
 adcs x21, x21, xzr
 adc x22, x22, xzr
L_yf_done:
 stp x19, x20, [x0, #0]
 stp x21, x22, [x0, #16]
 stp x8, x9, [x0, #32]
 stp x10, x11, [x0, #48]
 ldp x27, x28, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #128
 ret
gfp_add_mod_p_canon:
 ldp x3, x4, [x1, #0]
 ldp x5, x6, [x1, #16]
 ldp x7, x8, [x2, #0]
 ldp x9, x10, [x2, #16]
 adds x3, x3, x7
 adcs x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adc x13, xzr, xzr
 orr x11, xzr, #0xFFFFFFFF
 orr x12, xzr, #0xFFFFFFFF00000001
 adds x7, x3, #1
 sbcs x8, x4, x11
 sbcs x9, x5, xzr
 sbcs x10, x6, x12
 sbcs x13, x13, xzr
 csel x3, x7, x3, cs
 csel x4, x8, x4, cs
 csel x5, x9, x5, cs
 csel x6, x10, x6, cs
 stp x3, x4, [x0, #0]
 stp x5, x6, [x0, #16]
 ret
.globl yprep_octad_p256
yprep_octad_p256:
 sub sp, sp, #320
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x30, [sp, #32]
 stp x4, x6, [sp, #48]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 ldp x0, x1, [x20, #0]
 ldp x2, x3, [x20, #16]
 ldp x8, x9, [x7, #0]
 ldp x10, x11, [x7, #16]
 ldr x12, [x7, #32]
 bfi x8, x0, #6, #52
 extr x14, x1, x0, #52
 bfi x9, x14, #6, #51
 extr x14, x2, x1, #39
 bfi x10, x14, #6, #51
 extr x14, x3, x2, #26
 bfi x11, x14, #6, #51
 bic x12, x12, x3, lsr #7
 stp x8, x9, [x19, #64]
 stp x10, x11, [x19, #80]
 str x12, [x19, #96]
 add x0, sp, #224
 mov x1, x20
 bl gfp_sqr_p256
 add x0, sp, #224
 add x1, sp, #224
 ldr x2, [sp, #48]
 bl gfp_mul_p256
 ldp x8, x9, [sp, #224]
 ldr x10, [sp, #240]
 stp x8, x9, [x19, #104]
 str x10, [x19, #120]
L_yp_t_ok:
 mov x4, #1
 stp x4, xzr, [sp, #192]
 stp xzr, xzr, [sp, #208]
 add x0, sp, #64
 mov x1, x21
 add x2, sp, #192
 bl gfp_mul_p256
 add x0, sp, #64
 add x1, sp, #64
 add x2, sp, #64
 bl gfp_add_mod_p_canon
 add x0, sp, #96
 add x1, sp, #64
 bl yprep_frac256_p256
 ldp x4, x5, [sp, #96]
 ldp x6, x7, [sp, #112]
 str x4, [x19, #24]
 stp x5, x6, [x19, #32]
 str x7, [x19, #48]
 ldp x4, x5, [sp, #128]
 ldp x6, x7, [sp, #144]
 stp x4, x5, [sp, #64]
 stp x6, x7, [sp, #80]
 add x0, sp, #96
 add x1, sp, #64
 bl yprep_frac256_p256
 ldp x4, x5, [sp, #104]
 ldr x6, [sp, #120]
 stp x4, x5, [x19, #0]
 str x6, [x19, #16]
 mov x4, #4
 stp x4, x4, [x19, #160]
 stp x4, xzr, [x19, #176]
 stp xzr, xzr, [sp, #160]
 stp xzr, xzr, [sp, #176]
 mov x23, #1
L_yp_cf:
 add x0, sp, #160
 add x1, sp, #160
 add x2, sp, #64
 bl gfp_add_mod_p_canon
 add x0, sp, #96
 add x1, sp, #160
 bl yprep_frac256_p256
 ldp x4, x5, [sp, #104]
 ldr x6, [sp, #120]
 add x4, x4, #4
 add x5, x5, #4
 add x6, x6, #4
 add x7, x19, #160
 add x7, x7, x23, lsl #5
 stp x4, x5, [x7, #0]
 stp x6, xzr, [x7, #16]
 add x23, x23, #1
 cmp x23, #11
 b.lo L_yp_cf
L_yp_l_ptrs:
 ldr x11, [sp, #248]
 str x11, [x19, #184]
 ldp x8, x9, [x19, #64]
 ldp x10, x11, [x19, #80]
 ldr x12, [x19, #96]
 orr x8, x8, #0x1000000000000000
 orr x9, x9, #0x1000000000000000
 orr x10, x10, #0x1000000000000000
 orr x11, x11, #0x1000000000000000
 orr x12, x12, #0x1000000000000000
 stp x8, x9, [x19, #128]
 stp x10, x11, [x19, #144]
 str x12, [x19, #56]
 eor x8, x8, #0x3000000000000000
 eor x9, x9, #0x3000000000000000
 eor x10, x10, #0x3000000000000000
 eor x11, x11, #0x3000000000000000
 eor x12, x12, #0x3000000000000000
 str x8, [x19, #216]
 str x9, [x19, #248]
 str x10, [x19, #280]
 str x11, [x19, #312]
 str x12, [x19, #344]
 ldp x23, x30, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #320
 ret
.globl ypipe_tx_pkt32_p256
ypipe_tx_pkt32_p256:
 stp x19, x20, [sp, #-64]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x30, [sp, #48]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 ldp x22, x23, [x19, #0]
 ldr x24, [x19, #16]
L_yptx_wait:
 ldr x7, [x23, #0x10]
 tbnz x7, #1, L_yptx_rx_row
 ldr x7, [x22, #0x10]
 tbnz x7, #1, L_yptx_rx_col
 ldr x7, [x24, #0x10]
 tbnz x7, #0, L_yptx_send
 wfe
 b L_yptx_wait
L_yptx_rx_row:
 mov x0, x19
 bl home_block_p256
 b L_yptx_wait
L_yptx_rx_col:
 mov x0, x19
 bl relay1_block_p256
 b L_yptx_wait
L_yptx_send:
 movz x25, #256, lsl #48
 orr x25, x25, x20
 str x25, [x24, #0x00]
 add x25, x24, #0x40
 mov x16, #4
L_yptx_loop:
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 ld64b x8, [x21]
 st64b x8, [x25]
 add x21, x21, #64
 subs x16, x16, #1
 b.ne L_yptx_loop
 ldp x25, x30, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #64
 ret
.globl y_pipe_step_p256
y_pipe_step_p256:
 stp x19, x20, [sp, #-128]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 str x30, [sp, #80]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 mov x22, x3
 mov x23, x4
 ldp x25, x26, [x19, #0]
 ldr x24, [x19, #16]
 add x27, x24, #0xC0
 add x28, x24, #0x40
 movz x7, #256, lsl #48
 orr x23, x23, x7
 cbz x21, L_ypipe_done
 cbz x22, L_ypipe_wait_nf
L_ypipe_wait_fwd:
 ldr x7, [x26, #0x10]
 tbnz x7, #1, L_ypipe_rx_row
 ldr x7, [x25, #0x10]
 tbnz x7, #1, L_ypipe_rx_col
 ldr x7, [x24, #0x10]
 cmp x7, #3
 b.eq L_ypipe_xfer
 wfe
 b L_ypipe_wait_fwd
L_ypipe_rx_row:
 mov x0, x19
 bl home_block_p256
 b L_ypipe_wait_fwd
L_ypipe_rx_col:
 mov x0, x19
 bl relay1_block_p256
 b L_ypipe_wait_fwd
L_ypipe_xfer:
 str x23, [x24, #0x00]
L_ypipe_fwd32:
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
L_ypipe_fwd32_end:
 subs x21, x21, #1
 b.ne L_ypipe_wait_fwd
 b L_ypipe_done
L_ypipe_wait_nf:
 ldr x7, [x26, #0x10]
 tbnz x7, #1, L_ypipe_rx_row_nf
 ldr x7, [x25, #0x10]
 tbnz x7, #1, L_ypipe_rx_col_nf
 ldr x7, [x24, #0x10]
 tbnz x7, #1, L_ypipe_xfer_nofwd
 wfe
 b L_ypipe_wait_nf
L_ypipe_rx_row_nf:
 mov x0, x19
 bl home_block_p256
 b L_ypipe_wait_nf
L_ypipe_rx_col_nf:
 mov x0, x19
 bl relay1_block_p256
 b L_ypipe_wait_nf
L_ypipe_xfer_nofwd:
 mov x16, #32
L_ypipe_nf32:
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #64
 subs x16, x16, #1
 b.ne L_ypipe_nf32
L_ypipe_nf32_end:
 subs x21, x21, #1
 b.ne L_ypipe_wait_nf
L_ypipe_done:
 ldr x30, [sp, #80]
 ldp x27, x28, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #128
 ret
.globl seed_send_p256
seed_send_p256:
 stp x19, x20, [sp, #-64]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x30, [sp, #48]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 ldp x22, x23, [x19, #0]
 ldr x24, [x19, #16]
L_ss_wait:
 ldr x7, [x23, #0x10]
 tbnz x7, #1, L_ss_rx_row
 ldr x7, [x22, #0x10]
 tbnz x7, #1, L_ss_rx_col
 ldr x7, [x24, #0x10]
 tbnz x7, #0, L_ss_send
 wfe
 b L_ss_wait
L_ss_rx_row:
 mov x0, x19
 bl home_block_p256
 b L_ss_wait
L_ss_rx_col:
 mov x0, x19
 bl relay1_block_p256
 b L_ss_wait
L_ss_send:
 str x21, [x24, #0x00]
 add x25, x24, #0x40
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 ldp x25, x30, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #64
 ret
.globl seed_recv_p256
seed_recv_p256:
 stp x19, x20, [sp, #-128]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 str x30, [sp, #64]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 mov x22, x3
 ldp x25, x26, [x19, #0]
 ldr x24, [x19, #16]
 add x23, x24, #0xC0
 cbz x21, L_sr_wait_nf
L_sr_wait_fwd:
 ldr x7, [x26, #0x10]
 tbnz x7, #1, L_sr_rx_row
 ldr x7, [x25, #0x10]
 tbnz x7, #1, L_sr_rx_col
 ldr x7, [x24, #0x10]
 cmp x7, #3
 b.eq L_sr_xfer_fwd
 wfe
 b L_sr_wait_fwd
L_sr_rx_row:
 mov x0, x19
 bl home_block_p256
 b L_sr_wait_fwd
L_sr_rx_col:
 mov x0, x19
 bl relay1_block_p256
 b L_sr_wait_fwd
L_sr_xfer_fwd:
 str x22, [x24, #0x00]
 add x21, x24, #0x40
 ld64b x8, [x23]
 st64b x8, [x20]
 st64b x8, [x21]
 add x20, x20, #64
 ld64b x8, [x23]
 st64b x8, [x20]
 st64b x8, [x21]
 b L_sr_done
L_sr_wait_nf:
 ldr x7, [x26, #0x10]
 tbnz x7, #1, L_sr_rx_row_nf
 ldr x7, [x25, #0x10]
 tbnz x7, #1, L_sr_rx_col_nf
 ldr x7, [x24, #0x10]
 tbnz x7, #1, L_sr_xfer_nf
 wfe
 b L_sr_wait_nf
L_sr_rx_row_nf:
 mov x0, x19
 bl home_block_p256
 b L_sr_wait_nf
L_sr_rx_col_nf:
 mov x0, x19
 bl relay1_block_p256
 b L_sr_wait_nf
L_sr_xfer_nf:
 ld64b x8, [x23]
 st64b x8, [x20]
 add x20, x20, #64
 ld64b x8, [x23]
 st64b x8, [x20]
L_sr_done:
 ldr x30, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #128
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
