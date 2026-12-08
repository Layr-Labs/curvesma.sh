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
 stp x19, x20, [sp, #-32]!
 stp x21, x30, [sp, #16]
 mov x19, x0
 mov x20, x1
 mov x21, x2
L_sqn_loop:
 mov x0, x19
 mov x1, x20
 bl gfp_sqr_p256
 mov x20, x19
 subs x21, x21, #1
 b.ne L_sqn_loop
 ldp x21, x30, [sp, #16]
 ldp x19, x20, [sp], #32
 ret
.globl gfp_inv_p256
gfp_inv_p256:
 stp x19, x20, [sp, #-288]!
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
 ldp x19, x20, [sp], #288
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
 b.cs L_gsub_ok
 orr x11, xzr, #0xFFFFFFFF
 orr x12, xzr, #0xFFFFFFFF00000001
 subs x3, x3, #1
 adcs x4, x4, x11
 adcs x5, x5, xzr
 adc x6, x6, x12
L_gsub_ok:
 stp x3, x4, [x0, #0]
 stp x5, x6, [x0, #16]
 ret
.globl ychain_batch_p256
ychain_batch_p256:
 stp x19, x20, [sp, #-80]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x29, x30, [sp, #64]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 mov x22, x3
 mov x23, #0
L_yc_fwd:
 lsl x24, x23, #6
 add x0, x21, x24
 add x1, x19, x24
 add x2, x20, x24
 bl gfp_sub_mod_p
 cbnz x23, L_yc_mul
L_yc_fwd_l0:
 ldp x4, x5, [x21, #0]
 ldp x6, x7, [x21, #16]
 stp x4, x5, [x21, #32]
 stp x6, x7, [x21, #48]
 b L_yc_fnext
L_yc_mul:
 add x0, x21, x24
 add x0, x0, #32
 sub x1, x0, #64
 add x2, x21, x24
 bl gfp_mul_p256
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
 cbz x23, L_yc_last
L_yc_bwd_mul:
 add x0, x25, #32
 mov x1, x25
 add x2, x21, x24
 sub x2, x2, #32
 bl gfp_mul_p256
 mov x0, x25
 mov x1, x25
 add x2, x21, x24
 bl gfp_mul_p256
 b L_yc_add
L_yc_last:
 ldp x4, x5, [x25, #0]
 ldp x6, x7, [x25, #16]
 stp x4, x5, [x25, #32]
 stp x6, x7, [x25, #48]
L_yc_add:
 add x26, x20, x24
 add x0, x25, #96
 add x1, x19, x24
 add x1, x1, #32
 add x2, x26, #32
 bl gfp_sub_mod_p
 add x0, x25, #64
 add x1, x25, #96
 add x2, x25, #32
 bl gfp_mul_p256
 add x0, x25, #96
 add x1, x25, #64
 bl gfp_sqr_p256
 add x0, x25, #96
 add x1, x25, #96
 add x2, x19, x24
 bl gfp_sub_mod_p
 add x0, x25, #96
 add x1, x25, #96
 mov x2, x26
 bl gfp_sub_mod_p
 add x0, x25, #32
 mov x1, x26
 add x2, x25, #96
 bl gfp_sub_mod_p
 add x0, x25, #32
 add x1, x25, #64
 add x2, x25, #32
 bl gfp_mul_p256
 add x0, x19, x24
 add x0, x0, #32
 add x1, x25, #32
 add x2, x26, #32
 bl gfp_sub_mod_p
 add x0, x19, x24
 ldp x4, x5, [x25, #96]
 ldp x6, x7, [x25, #112]
 stp x4, x5, [x0, #0]
 stp x6, x7, [x0, #16]
 subs x23, x23, #1
 b.pl L_yc_bwd
L_yc_epi:
 ldp x29, x30, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #80
 ret
.globl yprep_frac256_p256
yprep_frac256_p256:
 stp x19, x20, [sp, #-80]!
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
 mov x28, #9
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
 mov x12, x23
 mov x13, x24
 mov x14, x25
 mov x15, x26
 subs x28, x28, #1
 b.ne L_yf_loop
 orr x2, xzr, #0xFFFFFFFF
 orr x3, xzr, #0xFFFFFFFF00000001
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
 ldp x19, x20, [sp], #80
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
.globl yprep_p256
yprep_p256:
 stp x19, x20, [sp, #-224]!
 stp x21, x22, [sp, #16]
 stp x23, x30, [sp, #32]
 stp x4, x6, [sp, #48]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 mov x22, x3
 mov x23, x5
 ldp x4, x5, [x20, #0]
 ldp x6, x7, [x20, #16]
 stp x4, x5, [x19, #64]
 stp x6, x7, [x19, #80]
 orr x14, xzr, #0x7FFFFFFFFFF
 movz x15, #0xFB42, lsl #48
 movz x16, #0x0018, lsl #48
 movz x17, #0x000C, lsl #48
 and x8, x4, x14
 add x8, x8, x8, lsl #1
 add x8, x15, x8, lsl #8
 add x15, x15, x16
 extr x9, x5, x4, #43
 and x9, x9, x14
 add x9, x9, x9, lsl #1
 add x9, x15, x9, lsl #8
 add x15, x15, x16
 lsr x10, x5, #22
 add x10, x10, x10, lsl #1
 add x10, x15, x10, lsl #8
 add x15, x15, x17
 and x11, x6, x14
 add x11, x11, x11, lsl #1
 add x11, x15, x11, lsl #8
 add x15, x15, x16
 extr x12, x7, x6, #43
 and x12, x12, x14
 add x12, x12, x12, lsl #1
 add x12, x15, x12, lsl #8
 add x15, x15, x16
 lsr x13, x7, #22
 add x13, x13, x13, lsl #1
 add x13, x15, x13, lsl #8
 stp x8, x9, [x19, #128]
 stp x10, x11, [x19, #144]
 stp x12, x13, [x19, #160]
 stp x22, x23, [x19, #176]
 add x0, x19, #96
 mov x1, x20
 bl gfp_sqr_p256
 add x0, x19, #96
 add x1, x19, #96
 ldr x2, [sp, #48]
 bl gfp_mul_p256
 ldr x4, [sp, #56]
 tbz x4, #0, L_yp_t_ok
 stp xzr, xzr, [sp, #64]
 stp xzr, xzr, [sp, #80]
 add x0, x19, #64
 add x1, sp, #64
 add x2, x19, #64
 bl gfp_sub_mod_p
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
 stp x7, xzr, [x19, #48]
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
 stp xzr, xzr, [x19, #192]
 stp xzr, xzr, [x19, #208]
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
 add x7, x19, #192
 add x7, x7, x23, lsl #6
 stp x4, x5, [x7, #0]
 stp x6, xzr, [x7, #16]
 add x23, x23, #1
 cmp x23, #6
 b.lo L_yp_cf
L_yp_cf_done:
 ldp x8, x9, [x19, #96]
 ldp x10, x11, [x19, #112]
 stp x8, x9, [x19, #224]
 stp x10, x11, [x19, #240]
 orr x14, xzr, #0xFFFFFFFF
 orr x15, xzr, #0xFFFFFFFF00000001
 add x16, x19, #256
 mov x17, #5
L_yp_t2e:
 adds x8, x8, #1
 sbcs x9, x9, x14
 sbcs x10, x10, xzr
 sbc x11, x11, x15
 adds x4, x8, #1
 sbcs x5, x9, x14
 sbcs x6, x10, xzr
 sbcs x7, x11, x15
 csel x8, x4, x8, cs
 csel x9, x5, x9, cs
 csel x10, x6, x10, cs
 csel x11, x7, x11, cs
 stp x8, x9, [x16, #32]
 stp x10, x11, [x16, #48]
 add x16, x16, #64
 subs x17, x17, #1
 b.ne L_yp_t2e
L_yp_done:
 ldp x23, x30, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #224
 ret
.globl ypipe_tx_pkt64_p256
ypipe_tx_pkt64_p256:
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
 str x21, [x24, #0x00]
 add x25, x24, #0x40
 mov x16, #8
L_yptx_64:
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #128
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #128
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #128
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #128
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #128
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #128
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #128
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #128
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 ld64b x8, [x20]
 st64b x8, [x25]
 add x20, x20, #64
 subs x16, x16, #1
 b.ne L_yptx_64
L_yptx_done:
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
 mov x16, #8
L_ypipe_fwd64:
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 st64b x8, [x28]
 add x20, x20, #128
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
 subs x16, x16, #1
 b.ne L_ypipe_fwd64
L_ypipe_fwd64_end:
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
 mov x16, #8
L_ypipe_nf64:
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #128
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
 stp x12, x13, [x20, #160]
 stp x14, x15, [x20, #176]
 add x20, x20, #64
 ld64b x8, [x27]
 st64b x8, [x20]
 add x20, x20, #128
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
 b.ne L_ypipe_nf64
L_ypipe_nf64_end:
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
.globl ypipe_tx_seed_p256
ypipe_tx_seed_p256:
 stp x19, x20, [sp, #-64]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x30, [sp, #48]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 ldp x22, x23, [x19, #0]
 ldr x24, [x19, #16]
L_ypts_wait:
 ldr x7, [x23, #0x10]
 tbnz x7, #1, L_ypts_rx_row
 ldr x7, [x22, #0x10]
 tbnz x7, #1, L_ypts_rx_col
 ldr x7, [x24, #0x10]
 tbnz x7, #0, L_ypts_send
 wfe
 b L_ypts_wait
L_ypts_rx_row:
 mov x0, x19
 bl home_block_p256
 b L_ypts_wait
L_ypts_rx_col:
 mov x0, x19
 bl relay1_block_p256
 b L_ypts_wait
L_ypts_send:
 mov x6, #2
 bfi x21, x6, #48, #16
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
.globl ypipe_rx_seed_p256
ypipe_rx_seed_p256:
 sub sp, sp, #128
 stp x19, x20, [sp, #64]
 stp x21, x22, [sp, #80]
 stp x23, x24, [sp, #96]
 stp x25, x30, [sp, #112]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 mov x22, x3
 ldp x23, x24, [x19, #0]
 ldr x25, [x19, #16]
 cbz x21, L_yprs_wait_nf
L_yprs_wait_fwd:
 ldr x7, [x24, #0x10]
 tbnz x7, #1, L_yprs_rx_row
 ldr x7, [x23, #0x10]
 tbnz x7, #1, L_yprs_rx_col
 ldr x7, [x25, #0x10]
 cmp x7, #3
 b.eq L_yprs_xfer_fwd
 wfe
 b L_yprs_wait_fwd
L_yprs_rx_row:
 mov x0, x19
 bl home_block_p256
 b L_yprs_wait_fwd
L_yprs_rx_col:
 mov x0, x19
 bl relay1_block_p256
 b L_yprs_wait_fwd
L_yprs_xfer_fwd:
 mov x6, #2
 bfi x22, x6, #48, #16
 str x22, [x25, #0x00]
 add x4, x25, #0xC0
 add x5, x25, #0x40
 ld64b x8, [x4]
 st64b x8, [x5]
 st64b x8, [sp]
 ld64b x8, [x4]
 st64b x8, [x5]
 add x6, x20, x12, lsl #7
 add x7, x6, #64
 st64b x8, [x7]
 ld64b x8, [sp]
 st64b x8, [x6]
 b L_yprs_done
L_yprs_wait_nf:
 ldr x7, [x24, #0x10]
 tbnz x7, #1, L_yprs_rx_row_nf
 ldr x7, [x23, #0x10]
 tbnz x7, #1, L_yprs_rx_col_nf
 ldr x7, [x25, #0x10]
 tbnz x7, #1, L_yprs_xfer_nf
 wfe
 b L_yprs_wait_nf
L_yprs_rx_row_nf:
 mov x0, x19
 bl home_block_p256
 b L_yprs_wait_nf
L_yprs_rx_col_nf:
 mov x0, x19
 bl relay1_block_p256
 b L_yprs_wait_nf
L_yprs_xfer_nf:
 add x4, x25, #0xC0
 ld64b x8, [x4]
 st64b x8, [sp]
 ld64b x8, [x4]
 add x6, x20, x12, lsl #7
 add x7, x6, #64
 st64b x8, [x7]
 ld64b x8, [sp]
 st64b x8, [x6]
L_yprs_done:
 ldp x25, x30, [sp, #112]
 ldp x23, x24, [sp, #96]
 ldp x21, x22, [sp, #80]
 ldp x19, x20, [sp, #64]
 add sp, sp, #128
 ret
.globl mont1_delta_add_p256
mont1_delta_add_p256:
 ldp x4, x5, [x2, #0]
 ldp x6, x7, [x2, #16]
 mul x8, x4, x3
 umulh x9, x4, x3
 mul x10, x5, x3
 umulh x11, x5, x3
 adds x9, x9, x10
 mul x10, x6, x3
 umulh x12, x6, x3
 adcs x10, x10, x11
 mul x11, x7, x3
 umulh x13, x7, x3
 adcs x11, x11, x12
 adc x12, x13, xzr
 lsr x14, x8, #32
 subs x15, x8, x8, lsl #32
 sbc x13, x8, x14
 adds x9, x9, x8, lsl #32
 adcs x10, x10, x14
 adcs x11, x11, x15
 adcs x12, x12, x13
 adc x15, xzr, xzr
 ldp x4, x5, [x1, #0]
 ldp x6, x7, [x1, #16]
 adds x9, x9, x4
 adcs x10, x10, x5
 adcs x11, x11, x6
 adcs x12, x12, x7
 adc x15, x15, xzr
 cbz x15, L_m1d_done
 orr x13, xzr, #0xFFFFFFFF
 orr x14, xzr, #0xFFFFFFFF00000001
L_m1d_fold:
 adds x9, x9, #1
 sbcs x10, x10, x13
 sbcs x11, x11, xzr
 sbcs x12, x12, x14
 b.cs L_m1d_fold
 subs x15, x15, #1
 b.ne L_m1d_fold
L_m1d_done:
 stp x9, x10, [x0, #0]
 stp x11, x12, [x0, #16]
 ret
.globl tbld_tau0_dual_p256
tbld_tau0_dual_p256:
 stp x19, x20, [sp, #-112]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 stp x29, x30, [sp, #80]
 and x8, x5, #31
 stp x8, x7, [sp, #96]
 ldp x19, x20, [x3, #0]
 ldp x21, x22, [x3, #16]
 ldp x12, x13, [x4, #0]
 ldp x14, x15, [x4, #16]
 ldp x8, x9, [x2, #0]
 ldp x10, x11, [x2, #16]
 lsr x2, x5, #5
 mov x23, x6
 ldp x4, x5, [x1, #0]
 ldp x6, x7, [x1, #16]
 mov x1, x23
 orr x16, xzr, #0xFFFFFFFF
 orr x17, xzr, #0xFFFFFFFF00000001
 lsl x23, x4, #5
 extr x24, x5, x4, #59
 extr x25, x6, x5, #59
 extr x26, x7, x6, #59
 lsr x3, x7, #59
 cbz x3, L_ttd_da32_ok
 movn x23, #0
 movn x24, #0
 movn x25, #0
 movn x26, #0
L_ttd_da32_ok:
 lsl x27, x19, #5
 extr x28, x20, x19, #59
 extr x29, x21, x20, #59
 extr x30, x22, x21, #59
 ldr x3, [sp, #104]
 cbnz x3, L_ttd_opp_init
 lsr x3, x22, #59
 cbz x3, L_ttd_same_chk
 movn x27, #0
 movn x28, #0
 movn x29, #0
 movn x30, #0
L_ttd_same_chk:
 cbz x2, L_ttd_tail_same_chk
L_ttd_loop_same:
 subs xzr, x8, x23
 sbcs xzr, x9, x24
 sbcs xzr, x10, x25
 sbcs xzr, x11, x26
 b.lo L_ttd_slow_same
 subs xzr, x12, x27
 sbcs xzr, x13, x28
 sbcs xzr, x14, x29
 sbcs xzr, x15, x30
 b.lo L_ttd_slow_same
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbc x15, x15, x22
L_ttd_next_same:
 subs x2, x2, #1
 b.ne L_ttd_loop_same
L_ttd_tail_same_chk:
 ldr x3, [sp, #96]
 cbz x3, L_ttd_done
L_ttd_tail_same:
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbcs x11, x11, x7
 b.cs L_ttd_ts_aok
 subs x8, x8, #1
 adcs x9, x9, x16
 adcs x10, x10, xzr
 adc x11, x11, x17
L_ttd_ts_aok:
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbcs x15, x15, x22
 b.cs L_ttd_ts_bok
 subs x12, x12, #1
 adcs x13, x13, x16
 adcs x14, x14, xzr
 adc x15, x15, x17
L_ttd_ts_bok:
 subs x3, x3, #1
 b.ne L_ttd_tail_same
L_ttd_done:
 ldp x29, x30, [sp, #80]
 ldp x27, x28, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #112
 ret
L_ttd_slow_same:
 mov x3, #32
L_ttd_ss_iter:
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbcs x11, x11, x7
 b.cs L_ttd_ss_aok
 subs x8, x8, #1
 adcs x9, x9, x16
 adcs x10, x10, xzr
 adc x11, x11, x17
L_ttd_ss_aok:
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbcs x15, x15, x22
 b.cs L_ttd_ss_bok
 subs x12, x12, #1
 adcs x13, x13, x16
 adcs x14, x14, xzr
 adc x15, x15, x17
L_ttd_ss_bok:
 subs x3, x3, #1
 b.ne L_ttd_ss_iter
 b L_ttd_next_same
L_ttd_opp_init:
 lsr x3, x22, #59
 cbnz x3, L_ttd_opp_zero
 movn x3, #0
 subs x27, x3, x27
 sbcs x28, x16, x28
 sbcs x29, xzr, x29
 sbcs x30, x17, x30
 b.cs L_ttd_opp_chk
L_ttd_opp_zero:
 mov x27, #0
 mov x28, #0
 mov x29, #0
 mov x30, #0
L_ttd_opp_chk:
 cbz x2, L_ttd_tail_opp_chk
L_ttd_loop_opp:
 subs xzr, x8, x23
 sbcs xzr, x9, x24
 sbcs xzr, x10, x25
 sbcs xzr, x11, x26
 b.lo L_ttd_slow_opp
 subs xzr, x12, x27
 sbcs xzr, x13, x28
 sbcs xzr, x14, x29
 sbcs xzr, x15, x30
 b.hs L_ttd_slow_opp
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adc x15, x15, x22
L_ttd_next_opp:
 subs x2, x2, #1
 b.ne L_ttd_loop_opp
L_ttd_tail_opp_chk:
 ldr x3, [sp, #96]
 cbz x3, L_ttd_done
L_ttd_tail_opp:
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbcs x11, x11, x7
 b.cs L_ttd_to_aok
 subs x8, x8, #1
 adcs x9, x9, x16
 adcs x10, x10, xzr
 adc x11, x11, x17
L_ttd_to_aok:
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adcs x15, x15, x22
 b.cs L_ttd_to_bsub
 adds xzr, x12, #1
 sbcs xzr, x13, x16
 sbcs xzr, x14, xzr
 sbcs xzr, x15, x17
 b.cc L_ttd_to_bok
L_ttd_to_bsub:
 adds x12, x12, #1
 sbcs x13, x13, x16
 sbcs x14, x14, xzr
 sbc x15, x15, x17
L_ttd_to_bok:
 subs x3, x3, #1
 b.ne L_ttd_tail_opp
 b L_ttd_done
L_ttd_slow_opp:
 mov x3, #32
L_ttd_so_iter:
 st64b x8, [x0]
 add x0, x0, x1
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbcs x11, x11, x7
 b.cs L_ttd_so_aok
 subs x8, x8, #1
 adcs x9, x9, x16
 adcs x10, x10, xzr
 adc x11, x11, x17
L_ttd_so_aok:
 adds x12, x12, x19
 adcs x13, x13, x20
 adcs x14, x14, x21
 adcs x15, x15, x22
 b.cs L_ttd_so_bsub
 adds xzr, x12, #1
 sbcs xzr, x13, x16
 sbcs xzr, x14, xzr
 sbcs xzr, x15, x17
 b.cc L_ttd_so_bok
L_ttd_so_bsub:
 adds x12, x12, #1
 sbcs x13, x13, x16
 sbcs x14, x14, xzr
 sbc x15, x15, x17
L_ttd_so_bok:
 subs x3, x3, #1
 b.ne L_ttd_so_iter
 b L_ttd_next_opp
.globl tbld_c1_p256
tbld_c1_p256:
 ldp x16, x8, [x2, #0]
 ldp x9, x10, [x2, #16]
 ldp x4, x5, [x1, #0]
 ldp x6, x7, [x1, #16]
 cbz x3, L_tc1_done
L_tc1_loop:
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 str x10, [x0, #16]
 stp x8, x9, [x0], #64
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 subs x3, x3, #32
 b.ne L_tc1_loop
L_tc1_done:
 ret
.globl tbld_comb_p256
tbld_comb_p256:
 stp x19, x20, [sp, #-80]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 mov x26, x6
 ldp x8, x9, [x2, #0]
 ldp x10, x11, [x2, #16]
 ldp x23, x12, [x4, #0]
 ldp x13, x14, [x4, #16]
 mov x15, #0
 ldp x19, x20, [x3, #0]
 ldp x21, x22, [x3, #16]
 mov x2, x5
 ldp x4, x5, [x1, #0]
 ldp x6, x7, [x1, #16]
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 lsl x16, x4, #6
 extr x17, x5, x4, #58
 extr x27, x6, x5, #58
 extr x28, x7, x6, #58
 lsr x3, x7, #58
 cbz x3, L_tcb_d64_ok
 movn x16, #0
 movn x17, #0
 movn x27, #0
 movn x28, #0
L_tcb_d64_ok:
 lsr x1, x2, #6
 and x2, x2, #63
 cbz x1, L_tcb_tail_chk
L_tcb_loop:
 subs xzr, x8, x16
 sbcs xzr, x9, x17
 sbcs xzr, x10, x27
 sbcs xzr, x11, x28
 b.lo L_tcb_slow64
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
L_tcb_next:
 subs x1, x1, #1
 b.ne L_tcb_loop
L_tcb_tail_chk:
 cbz x2, L_tcb_done
L_tcb_tail:
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbcs x11, x11, x7
 b.cs L_tcb_tail_ok
 subs x8, x8, #1
 adcs x9, x9, x24
 adcs x10, x10, xzr
 adc x11, x11, x25
L_tcb_tail_ok:
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 subs x2, x2, #1
 b.ne L_tcb_tail
L_tcb_done:
 ldp x27, x28, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #80
 ret
L_tcb_slow64:
 mov x3, #64
L_tcb_s64_iter:
 st64b x8, [x0]
 add x0, x0, x26
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbcs x11, x11, x7
 b.cs L_tcb_s64_ok
 subs x8, x8, #1
 adcs x9, x9, x24
 adcs x10, x10, xzr
 adc x11, x11, x25
L_tcb_s64_ok:
 adds x23, x23, x19
 adcs x12, x12, x20
 adcs x13, x13, x21
 adc x14, x14, x22
 subs x3, x3, #1
 b.ne L_tcb_s64_iter
 b L_tcb_next
.globl batch_y_driver_p256
batch_y_driver_p256:
 stp x19, x20, [sp, #-128]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x30, [sp, #64]
 mov x25, x1
 mov x24, x2
 mov x27, x3
 ldp x19, x20, [x0, #0]
 ldp x21, x22, [x0, #16]
 ldr x26, [x0, #40]
 mov x0, x19
 mov x1, x20
 mov x2, x21
 mov x3, x22
 mov x4, x24
 mov x5, x25
 bl fwd_pair_p256
 ldr x0, [x26, #24]
 mov x1, x22
 bl gfp_inv_p256
 sub x23, x25, #1
 mov x7, #576
 mul x7, x23, x7
 add x19, x19, x7
 mul x7, x25, x24
 sub x7, x7, #1
 add x21, x21, x7, lsl #6
 str x19, [x26, #0]
 str x21, [x26, #16]
 mov x0, x26
 mov x1, x24
 mov x2, x25
 cbnz x27, L_byd_bwd_neg
 bl bwd_pair_p256
 b L_byd_done
L_byd_bwd_neg:
 bl bwd_pair_neg_p256
L_byd_done:
 ldp x27, x30, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #128
 ret
