.text
.p2align 2
.globl fwd_octad_pos_p256
fwd_octad_pos_p256:
 sub sp, sp, #192
 stp x19, x20, [sp, #64]
 stp x21, x22, [sp, #80]
 stp x23, x24, [sp, #96]
 stp x25, x26, [sp, #112]
 stp x27, x28, [sp, #128]
 stp x29, x30, [sp, #144]
 add x26, x0, #128
 mov x27, x1
 mov x28, x2
 str x3, [sp, #160]
 mov x29, x4
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 cbz x29, L_fop_zero
 ldp x20, x21, [x3, #0]
 ldp x22, x23, [x3, #16]
 ldp x8, x9, [x3, #32]
 ldp x10, x11, [x3, #48]
 stp x8, x9, [x28, #64]
 stp x10, x11, [x28, #80]
.globl L_fop_loop
L_fop_loop:
 ld64b x0, [x26]
 ld64b x8, [x0]
 ld64b x12, [x1]
 adds x8, x8, x12
 adcs x9, x9, x13
 adcs x10, x10, x14
 adcs x11, x11, x15
 adc x6, x5, xzr
 ld64b x12, [x2]
 adds x8, x8, x12
 adcs x9, x9, x13
 adcs x10, x10, x14
 adcs x11, x11, x15
 adc x6, x6, xzr
 ld64b x12, [x3]
 adds x8, x8, x12
 adcs x9, x9, x13
 adcs x10, x10, x14
 adcs x11, x11, x15
 adc x6, x6, xzr
 ld64b x12, [x4]
 adds x8, x8, x12
 adcs x9, x9, x13
 adcs x10, x10, x14
 adcs x11, x11, x15
 adc x6, x6, xzr
 add x12, x26, x6, lsl #6
 ld64b x0, [x12]
 adds x16, x8, x4
 adcs x17, x9, x5
 adcs x18, x10, x6
 adcs x19, x11, x7
 b.cc L_fop_v01_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x18, x18, xzr
 sbc x19, x19, x25
L_fop_v01_ok:
 sub x8, x27, #128
 ld64b x0, [x8]
 adds x0, x16, x0
 adcs x1, x17, x1
 adcs x2, x18, x2
 adcs x3, x19, x3
 b.cc L_fop_uc1_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_fop_uc1_ok:
 adds x4, x16, x4
 adcs x5, x17, x5
 adcs x6, x18, x6
 adcs x7, x19, x7
 b.cc L_fop_uc3_ok
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_fop_uc3_ok:
 add x8, x28, #128
 st64b x0, [x8]
 stp x20, x21, [x28, #0]
 stp x22, x23, [x28, #16]
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x18
 umulh x8, x16, x19
 umulh x9, x17, x19
 umulh x10, x18, x19
 mul x12, x17, x18
 umulh x13, x17, x18
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x18
 adds x6, x6, x12
 mul x12, x16, x19
 adcs x7, x7, x12
 mul x12, x17, x19
 adcs x8, x8, x12
 mul x12, x18, x19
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
 mul x13, x18, x18
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x18, x18
 mul x13, x19, x19
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x19, x19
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
 add x12, x27, x12, lsl #6
 ld64b x0, [x12]
 subs x20, x8, x4
 sbcs x21, x9, x5
 sbcs x22, x10, x6
 sbcs x23, x11, x7
 b.cs L_fop_q01_ok
 subs x20, x20, #1
 adcs x21, x21, x24
 adcs x22, x22, xzr
 adc x23, x23, x25
L_fop_q01_ok:
 stp x20, x21, [x28, #32]
 stp x22, x23, [x28, #48]
 add x8, x27, #512
 ld64b x0, [x8]
 bfi x0, x16, #6, #43
 ld64b x8, [x0]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, xzr, xzr
 extr x6, x17, x16, #43
 bfi x1, x6, #6, #43
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 extr x6, x18, x17, #22
 bfi x2, x6, #6, #43
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 ubfx x6, x18, #1, #43
 bfi x3, x6, #6, #43
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 extr x6, x19, x18, #44
 bfi x4, x6, #6, #43
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 bic x5, x5, x19, lsr #17
 ld64b x8, [x5]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 add x6, x27, x30, lsl #6
 ld64b x8, [x6]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 b.cc L_fop_q23_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_fop_q23_ok:
 stp x20, x21, [x28, #96]
 stp x22, x23, [x28, #112]
 ldp x0, x1, [x28, #64]
 ldp x2, x3, [x28, #80]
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
 subs x16, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x16
 extr x17, x7, x6, #32
 lsr x16, x7, #32
 adcs x12, x12, x17
 adcs x13, x13, x16
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x17
 sbc x15, x15, x16
 adds x12, x12, x8
 adcs x13, x13, x9
 adcs x14, x14, x10
 adcs x15, x15, x11
 b.cc L_fop_pb_ok
 adds x12, x12, #1
 sbcs x13, x13, x24
 sbcs x14, x14, xzr
 sbc x15, x15, x25
L_fop_pb_ok:
 stp x12, x13, [x28, #256]
 stp x14, x15, [x28, #272]
 ld64b x0, [x28]
 mul x8, x4, x0
 umulh x9, x4, x0
 umulh x10, x5, x0
 umulh x11, x6, x0
 umulh x12, x7, x0
 mul x18, x5, x0
 adds x9, x9, x18
 mul x18, x6, x0
 adcs x10, x10, x18
 mul x18, x7, x0
 adcs x11, x11, x18
 mul x18, x7, x1
 adcs x12, x12, x18
 adc x13, xzr, xzr
 mul x18, x4, x1
 adds x9, x9, x18
 mul x18, x5, x1
 adcs x10, x10, x18
 mul x18, x6, x1
 adcs x11, x11, x18
 umulh x18, x6, x1
 adcs x12, x12, x18
 umulh x18, x7, x1
 adc x13, x13, x18
 umulh x18, x4, x1
 adds x10, x10, x18
 umulh x18, x5, x1
 adcs x11, x11, x18
 mul x18, x6, x2
 adcs x12, x12, x18
 mul x18, x7, x2
 adcs x13, x13, x18
 adc x14, xzr, xzr
 mul x18, x4, x2
 adds x10, x10, x18
 mul x18, x5, x2
 adcs x11, x11, x18
 umulh x18, x5, x2
 adcs x12, x12, x18
 umulh x18, x6, x2
 adcs x13, x13, x18
 umulh x18, x7, x2
 adc x14, x14, x18
 umulh x18, x4, x2
 adds x11, x11, x18
 mul x18, x5, x3
 adcs x12, x12, x18
 mul x18, x6, x3
 adcs x13, x13, x18
 mul x18, x7, x3
 adcs x14, x14, x18
 adc x15, xzr, xzr
 mul x18, x4, x3
 adds x11, x11, x18
 umulh x18, x4, x3
 adcs x12, x12, x18
 umulh x18, x5, x3
 adcs x13, x13, x18
 umulh x18, x6, x3
 adcs x14, x14, x18
 umulh x18, x7, x3
 adc x15, x15, x18
 subs x16, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x20, x8, x9
 adcs x21, x9, x10
 adcs x22, x10, xzr
 adc x23, xzr, xzr
 adds x11, x11, x16
 extr x17, x11, x10, #32
 lsr x16, x11, #32
 adcs x20, x20, x17
 adcs x21, x21, x16
 adcs x22, x22, x11
 adc x23, x23, x11
 cmp x8, x8, lsl #32
 sbcs x20, x20, x0
 sbcs x21, x21, x1
 sbcs x22, x22, x17
 sbc x23, x23, x16
 adds x20, x20, x12
 adcs x21, x21, x13
 adcs x22, x22, x14
 adcs x23, x23, x15
 b.cc L_fop_pa_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_fop_pa_ok:
 add x26, x26, #512
 add x28, x28, #192
 subs x29, x29, #1
 b.ne L_fop_loop
.globl L_fop_done
L_fop_done:
 ldr x3, [sp, #160]
 stp x20, x21, [x3, #0]
 stp x22, x23, [x3, #16]
 ldp x8, x9, [x28, #64]
 ldp x10, x11, [x28, #80]
 stp x8, x9, [x3, #32]
 stp x10, x11, [x3, #48]
L_fop_zero:
 ldp x29, x30, [sp, #144]
 ldp x27, x28, [sp, #128]
 ldp x25, x26, [sp, #112]
 ldp x23, x24, [sp, #96]
 ldp x21, x22, [sp, #80]
 ldp x19, x20, [sp, #64]
 add sp, sp, #192
 ret
.globl fwd_octad_neg_p256
fwd_octad_neg_p256:
 sub sp, sp, #192
 stp x19, x20, [sp, #64]
 stp x21, x22, [sp, #80]
 stp x23, x24, [sp, #96]
 stp x25, x26, [sp, #112]
 stp x27, x28, [sp, #128]
 stp x29, x30, [sp, #144]
 add x26, x0, #128
 mov x27, x1
 mov x28, x2
 str x3, [sp, #160]
 mov x29, x4
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 cbz x29, L_fon_zero
 ldp x20, x21, [x3, #0]
 ldp x22, x23, [x3, #16]
 ldp x8, x9, [x3, #32]
 ldp x10, x11, [x3, #48]
 stp x8, x9, [x28, #64]
 stp x10, x11, [x28, #80]
.globl L_fon_loop
L_fon_loop:
 ld64b x0, [x26]
 ld64b x8, [x0]
 ld64b x12, [x1]
 adds x8, x8, x12
 adcs x9, x9, x13
 adcs x10, x10, x14
 adcs x11, x11, x15
 adc x6, x5, xzr
 ld64b x12, [x2]
 adds x8, x8, x12
 adcs x9, x9, x13
 adcs x10, x10, x14
 adcs x11, x11, x15
 adc x6, x6, xzr
 ld64b x12, [x3]
 adds x8, x8, x12
 adcs x9, x9, x13
 adcs x10, x10, x14
 adcs x11, x11, x15
 adc x6, x6, xzr
 ld64b x12, [x4]
 adds x8, x8, x12
 adcs x9, x9, x13
 adcs x10, x10, x14
 adcs x11, x11, x15
 adc x6, x6, xzr
 add x12, x26, x6, lsl #6
 ld64b x0, [x12]
 adds x16, x8, x4
 adcs x17, x9, x5
 adcs x18, x10, x6
 adcs x19, x11, x7
 b.cc L_fon_v01_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x18, x18, xzr
 sbc x19, x19, x25
L_fon_v01_ok:
 sub x8, x27, #128
 ld64b x0, [x8]
 adds x0, x16, x0
 adcs x1, x17, x1
 adcs x2, x18, x2
 adcs x3, x19, x3
 b.cc L_fon_uc1_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_fon_uc1_ok:
 adds x4, x16, x4
 adcs x5, x17, x5
 adcs x6, x18, x6
 adcs x7, x19, x7
 b.cc L_fon_uc3_ok
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_fon_uc3_ok:
 add x8, x28, #128
 st64b x0, [x8]
 stp x20, x21, [x28, #0]
 stp x22, x23, [x28, #16]
 mul x5, x16, x17
 umulh x6, x16, x17
 umulh x7, x16, x18
 umulh x8, x16, x19
 umulh x9, x17, x19
 umulh x10, x18, x19
 mul x12, x17, x18
 umulh x13, x17, x18
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x16, x18
 adds x6, x6, x12
 mul x12, x16, x19
 adcs x7, x7, x12
 mul x12, x17, x19
 adcs x8, x8, x12
 mul x12, x18, x19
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
 mul x13, x18, x18
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x18, x18
 mul x13, x19, x19
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x19, x19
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
 add x12, x27, x12, lsl #6
 ld64b x0, [x12]
 subs x20, x4, x8
 sbcs x21, x5, x9
 sbcs x22, x6, x10
 sbcs x23, x7, x11
 b.cs L_fon_q01_ok
 subs x20, x20, #1
 adcs x21, x21, x24
 adcs x22, x22, xzr
 adcs x23, x23, x25
 b.cs L_fon_q01_ok
 subs x20, x20, #1
 adcs x21, x21, x24
 adcs x22, x22, xzr
 adc x23, x23, x25
L_fon_q01_ok:
 stp x20, x21, [x28, #32]
 stp x22, x23, [x28, #48]
 add x8, x27, #512
 ld64b x0, [x8]
 bfi x0, x16, #6, #43
 ld64b x8, [x0]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, xzr, xzr
 extr x6, x17, x16, #43
 bfi x1, x6, #6, #43
 ld64b x8, [x1]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 extr x6, x18, x17, #22
 bfi x2, x6, #6, #43
 ld64b x8, [x2]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 ubfx x6, x18, #1, #43
 bfi x3, x6, #6, #43
 ld64b x8, [x3]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 extr x6, x19, x18, #44
 bfi x4, x6, #6, #43
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 bic x5, x5, x19, lsr #17
 ld64b x8, [x5]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x30, x30, xzr
 add x6, x27, x30, lsl #6
 ld64b x8, [x6]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 b.cc L_fon_q23_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_fon_q23_ok:
 stp x20, x21, [x28, #96]
 stp x22, x23, [x28, #112]
 ldp x0, x1, [x28, #64]
 ldp x2, x3, [x28, #80]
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
 subs x16, x4, x4, lsl #32
 adds x5, x5, x4, lsl #32
 extr x0, x5, x4, #32
 adcs x6, x6, x0
 extr x1, x6, x5, #32
 adcs x7, x7, x1
 adcs x12, x4, x5
 adcs x13, x5, x6
 adcs x14, x6, xzr
 adc x15, xzr, xzr
 adds x7, x7, x16
 extr x17, x7, x6, #32
 lsr x16, x7, #32
 adcs x12, x12, x17
 adcs x13, x13, x16
 adcs x14, x14, x7
 adc x15, x15, x7
 cmp x4, x4, lsl #32
 sbcs x12, x12, x0
 sbcs x13, x13, x1
 sbcs x14, x14, x17
 sbc x15, x15, x16
 adds x12, x12, x8
 adcs x13, x13, x9
 adcs x14, x14, x10
 adcs x15, x15, x11
 b.cc L_fon_pb_ok
 adds x12, x12, #1
 sbcs x13, x13, x24
 sbcs x14, x14, xzr
 sbc x15, x15, x25
L_fon_pb_ok:
 stp x12, x13, [x28, #256]
 stp x14, x15, [x28, #272]
 ld64b x0, [x28]
 mul x8, x4, x0
 umulh x9, x4, x0
 umulh x10, x5, x0
 umulh x11, x6, x0
 umulh x12, x7, x0
 mul x18, x5, x0
 adds x9, x9, x18
 mul x18, x6, x0
 adcs x10, x10, x18
 mul x18, x7, x0
 adcs x11, x11, x18
 mul x18, x7, x1
 adcs x12, x12, x18
 adc x13, xzr, xzr
 mul x18, x4, x1
 adds x9, x9, x18
 mul x18, x5, x1
 adcs x10, x10, x18
 mul x18, x6, x1
 adcs x11, x11, x18
 umulh x18, x6, x1
 adcs x12, x12, x18
 umulh x18, x7, x1
 adc x13, x13, x18
 umulh x18, x4, x1
 adds x10, x10, x18
 umulh x18, x5, x1
 adcs x11, x11, x18
 mul x18, x6, x2
 adcs x12, x12, x18
 mul x18, x7, x2
 adcs x13, x13, x18
 adc x14, xzr, xzr
 mul x18, x4, x2
 adds x10, x10, x18
 mul x18, x5, x2
 adcs x11, x11, x18
 umulh x18, x5, x2
 adcs x12, x12, x18
 umulh x18, x6, x2
 adcs x13, x13, x18
 umulh x18, x7, x2
 adc x14, x14, x18
 umulh x18, x4, x2
 adds x11, x11, x18
 mul x18, x5, x3
 adcs x12, x12, x18
 mul x18, x6, x3
 adcs x13, x13, x18
 mul x18, x7, x3
 adcs x14, x14, x18
 adc x15, xzr, xzr
 mul x18, x4, x3
 adds x11, x11, x18
 umulh x18, x4, x3
 adcs x12, x12, x18
 umulh x18, x5, x3
 adcs x13, x13, x18
 umulh x18, x6, x3
 adcs x14, x14, x18
 umulh x18, x7, x3
 adc x15, x15, x18
 subs x16, x8, x8, lsl #32
 adds x9, x9, x8, lsl #32
 extr x0, x9, x8, #32
 adcs x10, x10, x0
 extr x1, x10, x9, #32
 adcs x11, x11, x1
 adcs x20, x8, x9
 adcs x21, x9, x10
 adcs x22, x10, xzr
 adc x23, xzr, xzr
 adds x11, x11, x16
 extr x17, x11, x10, #32
 lsr x16, x11, #32
 adcs x20, x20, x17
 adcs x21, x21, x16
 adcs x22, x22, x11
 adc x23, x23, x11
 cmp x8, x8, lsl #32
 sbcs x20, x20, x0
 sbcs x21, x21, x1
 sbcs x22, x22, x17
 sbc x23, x23, x16
 adds x20, x20, x12
 adcs x21, x21, x13
 adcs x22, x22, x14
 adcs x23, x23, x15
 b.cc L_fon_pa_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_fon_pa_ok:
 add x26, x26, #512
 add x28, x28, #192
 subs x29, x29, #1
 b.ne L_fon_loop
.globl L_fon_done
L_fon_done:
 ldr x3, [sp, #160]
 stp x20, x21, [x3, #0]
 stp x22, x23, [x3, #16]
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
