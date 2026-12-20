.text
.p2align 2
.globl fwd_hexad_pos_p256
fwd_hexad_pos_p256:
 sub sp, sp, #128
 stp x19, x20, [sp, #16]
 stp x21, x22, [sp, #32]
 stp x23, x24, [sp, #48]
 stp x25, x26, [sp, #64]
 stp x27, x28, [sp, #80]
 stp x29, x30, [sp, #96]
 add x26, x0, #128
 sub x27, x1, #256
 mov x28, x2
 str x3, [sp, #0]
 mov x29, x4
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 ldp x20, x21, [x3, #0]
 ldp x22, x23, [x3, #16]
 cbz x29, L_fh_pos_done
.globl L_fh_pos_loop
L_fh_pos_loop:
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
 b.cc L_fh_pos_v01_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x18, x18, xzr
 sbc x19, x19, x25
L_fh_pos_v01_ok:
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
 extr x30, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x30
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x30
 sbc x13, x13, x14
 adds x8, x2, x8
 adcs x9, x3, x9
 adcs x10, x12, x10
 adcs x11, x13, x11
 cset x12, cs
 add x12, x27, x12, lsl #6
 ld64b x0, [x12]
 subs x12, x8, x0
 sbcs x13, x9, x1
 sbcs x14, x10, x2
 sbcs x15, x11, x3
 b.cs L_fh_pos_q01_ok
 subs x12, x12, #1
 adcs x13, x13, x24
 adcs x14, x14, xzr
 adc x15, x15, x25
L_fh_pos_q01_ok:
 adds x16, x16, x4
 adcs x17, x17, x5
 adcs x18, x18, x6
 adcs x19, x19, x7
 b.cc L_fh_pos_uc2_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x18, x18, xzr
 sbc x19, x19, x25
L_fh_pos_uc2_ok:
 stp x16, x17, [x28, #64]
 stp x18, x19, [x28, #80]
 mul x0, x12, x16
 umulh x1, x12, x16
 umulh x2, x13, x16
 umulh x3, x14, x16
 umulh x4, x15, x16
 mul x8, x13, x16
 adds x1, x1, x8
 mul x8, x14, x16
 adcs x2, x2, x8
 mul x8, x15, x16
 adcs x3, x3, x8
 mul x8, x15, x17
 adcs x4, x4, x8
 adc x5, xzr, xzr
 mul x8, x12, x17
 adds x1, x1, x8
 mul x8, x13, x17
 adcs x2, x2, x8
 mul x8, x14, x17
 adcs x3, x3, x8
 umulh x8, x14, x17
 adcs x4, x4, x8
 umulh x8, x15, x17
 adc x5, x5, x8
 umulh x8, x12, x17
 adds x2, x2, x8
 umulh x8, x13, x17
 adcs x3, x3, x8
 mul x8, x14, x18
 adcs x4, x4, x8
 mul x8, x15, x18
 adcs x5, x5, x8
 adc x6, xzr, xzr
 mul x8, x12, x18
 adds x2, x2, x8
 mul x8, x13, x18
 adcs x3, x3, x8
 umulh x8, x13, x18
 adcs x4, x4, x8
 umulh x8, x14, x18
 adcs x5, x5, x8
 umulh x8, x15, x18
 adc x6, x6, x8
 umulh x8, x12, x18
 adds x3, x3, x8
 mul x8, x13, x19
 adcs x4, x4, x8
 mul x8, x14, x19
 adcs x5, x5, x8
 mul x8, x15, x19
 adcs x6, x6, x8
 adc x7, xzr, xzr
 mul x8, x12, x19
 adds x3, x3, x8
 umulh x8, x12, x19
 adcs x4, x4, x8
 umulh x8, x13, x19
 adcs x5, x5, x8
 umulh x8, x14, x19
 adcs x6, x6, x8
 umulh x8, x15, x19
 adc x7, x7, x8
 subs x14, x0, x0, lsl #32
 adds x1, x1, x0, lsl #32
 extr x8, x1, x0, #32
 adcs x2, x2, x8
 extr x9, x2, x1, #32
 adcs x3, x3, x9
 adcs x10, x0, x1
 adcs x11, x1, x2
 adcs x12, x2, xzr
 adc x13, xzr, xzr
 adds x3, x3, x14
 extr x15, x3, x2, #32
 lsr x14, x3, #32
 adcs x10, x10, x15
 adcs x11, x11, x14
 adcs x12, x12, x3
 adc x13, x13, x3
 cmp x0, x0, lsl #32
 sbcs x10, x10, x8
 sbcs x11, x11, x9
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x16, x10, x4
 adcs x17, x11, x5
 adcs x18, x12, x6
 adcs x19, x13, x7
 b.cc L_fh_pos_q6_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x18, x18, xzr
 sbc x19, x19, x25
L_fh_pos_q6_ok:
 st64b x16, [x28]
 mul x0, x16, x20
 umulh x1, x16, x20
 umulh x2, x17, x20
 umulh x3, x18, x20
 umulh x4, x19, x20
 mul x8, x17, x20
 adds x1, x1, x8
 mul x8, x18, x20
 adcs x2, x2, x8
 mul x8, x19, x20
 adcs x3, x3, x8
 mul x8, x19, x21
 adcs x4, x4, x8
 adc x5, xzr, xzr
 mul x8, x16, x21
 adds x1, x1, x8
 mul x8, x17, x21
 adcs x2, x2, x8
 mul x8, x18, x21
 adcs x3, x3, x8
 umulh x8, x18, x21
 adcs x4, x4, x8
 umulh x8, x19, x21
 adc x5, x5, x8
 umulh x8, x16, x21
 adds x2, x2, x8
 umulh x8, x17, x21
 adcs x3, x3, x8
 mul x8, x18, x22
 adcs x4, x4, x8
 mul x8, x19, x22
 adcs x5, x5, x8
 adc x6, xzr, xzr
 mul x8, x16, x22
 adds x2, x2, x8
 mul x8, x17, x22
 adcs x3, x3, x8
 umulh x8, x17, x22
 adcs x4, x4, x8
 umulh x8, x18, x22
 adcs x5, x5, x8
 umulh x8, x19, x22
 adc x6, x6, x8
 umulh x8, x16, x22
 adds x3, x3, x8
 mul x8, x17, x23
 adcs x4, x4, x8
 mul x8, x18, x23
 adcs x5, x5, x8
 mul x8, x19, x23
 adcs x6, x6, x8
 adc x7, xzr, xzr
 mul x8, x16, x23
 adds x3, x3, x8
 umulh x8, x16, x23
 adcs x4, x4, x8
 umulh x8, x17, x23
 adcs x5, x5, x8
 umulh x8, x18, x23
 adcs x6, x6, x8
 umulh x8, x19, x23
 adc x7, x7, x8
 subs x14, x0, x0, lsl #32
 adds x1, x1, x0, lsl #32
 extr x8, x1, x0, #32
 adcs x2, x2, x8
 extr x9, x2, x1, #32
 adcs x3, x3, x9
 adcs x10, x0, x1
 adcs x11, x1, x2
 adcs x12, x2, xzr
 adc x13, xzr, xzr
 adds x3, x3, x14
 extr x15, x3, x2, #32
 lsr x14, x3, #32
 adcs x10, x10, x15
 adcs x11, x11, x14
 adcs x12, x12, x3
 adc x13, x13, x3
 cmp x0, x0, lsl #32
 sbcs x10, x10, x8
 sbcs x11, x11, x9
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x20, x10, x4
 adcs x21, x11, x5
 adcs x22, x12, x6
 adcs x23, x13, x7
 b.cc L_fh_pos_py_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_fh_pos_py_ok:
 add x26, x26, #512
 add x28, x28, #128
 subs x29, x29, #1
 b.ne L_fh_pos_loop
.globl L_fh_pos_done
L_fh_pos_done:
 ldr x0, [sp, #0]
 stp x20, x21, [x0, #0]
 stp x22, x23, [x0, #16]
 ldp x29, x30, [sp, #96]
 ldp x27, x28, [sp, #80]
 ldp x25, x26, [sp, #64]
 ldp x23, x24, [sp, #48]
 ldp x21, x22, [sp, #32]
 ldp x19, x20, [sp, #16]
 add sp, sp, #128
 ret
.globl fwd_hexad_neg_p256
fwd_hexad_neg_p256:
 sub sp, sp, #128
 stp x19, x20, [sp, #16]
 stp x21, x22, [sp, #32]
 stp x23, x24, [sp, #48]
 stp x25, x26, [sp, #64]
 stp x27, x28, [sp, #80]
 stp x29, x30, [sp, #96]
 add x26, x0, #128
 sub x27, x1, #256
 mov x28, x2
 str x3, [sp, #0]
 mov x29, x4
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 ldp x20, x21, [x3, #0]
 ldp x22, x23, [x3, #16]
 cbz x29, L_fh_neg_done
.globl L_fh_neg_loop
L_fh_neg_loop:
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
 b.cc L_fh_neg_v01_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x18, x18, xzr
 sbc x19, x19, x25
L_fh_neg_v01_ok:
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
 extr x30, x7, x6, #32
 lsr x14, x7, #32
 adcs x2, x2, x30
 adcs x3, x3, x14
 adcs x12, x12, x7
 adc x13, x13, x7
 cmp x4, x4, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x30
 sbc x13, x13, x14
 adds x8, x2, x8
 adcs x9, x3, x9
 adcs x10, x12, x10
 adcs x11, x13, x11
 cset x12, cs
 add x12, x27, x12, lsl #6
 ld64b x0, [x12]
 subs x12, x0, x8
 sbcs x13, x1, x9
 sbcs x14, x2, x10
 sbcs x15, x3, x11
 b.cs L_fh_neg_q01_ok
 subs x12, x12, #1
 adcs x13, x13, x24
 adcs x14, x14, xzr
 adcs x15, x15, x25
 b.cs L_fh_neg_q01_ok
 subs x12, x12, #1
 adcs x13, x13, x24
 adcs x14, x14, xzr
 adc x15, x15, x25
L_fh_neg_q01_ok:
 adds x16, x16, x4
 adcs x17, x17, x5
 adcs x18, x18, x6
 adcs x19, x19, x7
 b.cc L_fh_neg_uc2_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x18, x18, xzr
 sbc x19, x19, x25
L_fh_neg_uc2_ok:
 stp x16, x17, [x28, #64]
 stp x18, x19, [x28, #80]
 mul x0, x12, x16
 umulh x1, x12, x16
 umulh x2, x13, x16
 umulh x3, x14, x16
 umulh x4, x15, x16
 mul x8, x13, x16
 adds x1, x1, x8
 mul x8, x14, x16
 adcs x2, x2, x8
 mul x8, x15, x16
 adcs x3, x3, x8
 mul x8, x15, x17
 adcs x4, x4, x8
 adc x5, xzr, xzr
 mul x8, x12, x17
 adds x1, x1, x8
 mul x8, x13, x17
 adcs x2, x2, x8
 mul x8, x14, x17
 adcs x3, x3, x8
 umulh x8, x14, x17
 adcs x4, x4, x8
 umulh x8, x15, x17
 adc x5, x5, x8
 umulh x8, x12, x17
 adds x2, x2, x8
 umulh x8, x13, x17
 adcs x3, x3, x8
 mul x8, x14, x18
 adcs x4, x4, x8
 mul x8, x15, x18
 adcs x5, x5, x8
 adc x6, xzr, xzr
 mul x8, x12, x18
 adds x2, x2, x8
 mul x8, x13, x18
 adcs x3, x3, x8
 umulh x8, x13, x18
 adcs x4, x4, x8
 umulh x8, x14, x18
 adcs x5, x5, x8
 umulh x8, x15, x18
 adc x6, x6, x8
 umulh x8, x12, x18
 adds x3, x3, x8
 mul x8, x13, x19
 adcs x4, x4, x8
 mul x8, x14, x19
 adcs x5, x5, x8
 mul x8, x15, x19
 adcs x6, x6, x8
 adc x7, xzr, xzr
 mul x8, x12, x19
 adds x3, x3, x8
 umulh x8, x12, x19
 adcs x4, x4, x8
 umulh x8, x13, x19
 adcs x5, x5, x8
 umulh x8, x14, x19
 adcs x6, x6, x8
 umulh x8, x15, x19
 adc x7, x7, x8
 subs x14, x0, x0, lsl #32
 adds x1, x1, x0, lsl #32
 extr x8, x1, x0, #32
 adcs x2, x2, x8
 extr x9, x2, x1, #32
 adcs x3, x3, x9
 adcs x10, x0, x1
 adcs x11, x1, x2
 adcs x12, x2, xzr
 adc x13, xzr, xzr
 adds x3, x3, x14
 extr x15, x3, x2, #32
 lsr x14, x3, #32
 adcs x10, x10, x15
 adcs x11, x11, x14
 adcs x12, x12, x3
 adc x13, x13, x3
 cmp x0, x0, lsl #32
 sbcs x10, x10, x8
 sbcs x11, x11, x9
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x16, x10, x4
 adcs x17, x11, x5
 adcs x18, x12, x6
 adcs x19, x13, x7
 b.cc L_fh_neg_q6_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x18, x18, xzr
 sbc x19, x19, x25
L_fh_neg_q6_ok:
 st64b x16, [x28]
 mul x0, x16, x20
 umulh x1, x16, x20
 umulh x2, x17, x20
 umulh x3, x18, x20
 umulh x4, x19, x20
 mul x8, x17, x20
 adds x1, x1, x8
 mul x8, x18, x20
 adcs x2, x2, x8
 mul x8, x19, x20
 adcs x3, x3, x8
 mul x8, x19, x21
 adcs x4, x4, x8
 adc x5, xzr, xzr
 mul x8, x16, x21
 adds x1, x1, x8
 mul x8, x17, x21
 adcs x2, x2, x8
 mul x8, x18, x21
 adcs x3, x3, x8
 umulh x8, x18, x21
 adcs x4, x4, x8
 umulh x8, x19, x21
 adc x5, x5, x8
 umulh x8, x16, x21
 adds x2, x2, x8
 umulh x8, x17, x21
 adcs x3, x3, x8
 mul x8, x18, x22
 adcs x4, x4, x8
 mul x8, x19, x22
 adcs x5, x5, x8
 adc x6, xzr, xzr
 mul x8, x16, x22
 adds x2, x2, x8
 mul x8, x17, x22
 adcs x3, x3, x8
 umulh x8, x17, x22
 adcs x4, x4, x8
 umulh x8, x18, x22
 adcs x5, x5, x8
 umulh x8, x19, x22
 adc x6, x6, x8
 umulh x8, x16, x22
 adds x3, x3, x8
 mul x8, x17, x23
 adcs x4, x4, x8
 mul x8, x18, x23
 adcs x5, x5, x8
 mul x8, x19, x23
 adcs x6, x6, x8
 adc x7, xzr, xzr
 mul x8, x16, x23
 adds x3, x3, x8
 umulh x8, x16, x23
 adcs x4, x4, x8
 umulh x8, x17, x23
 adcs x5, x5, x8
 umulh x8, x18, x23
 adcs x6, x6, x8
 umulh x8, x19, x23
 adc x7, x7, x8
 subs x14, x0, x0, lsl #32
 adds x1, x1, x0, lsl #32
 extr x8, x1, x0, #32
 adcs x2, x2, x8
 extr x9, x2, x1, #32
 adcs x3, x3, x9
 adcs x10, x0, x1
 adcs x11, x1, x2
 adcs x12, x2, xzr
 adc x13, xzr, xzr
 adds x3, x3, x14
 extr x15, x3, x2, #32
 lsr x14, x3, #32
 adcs x10, x10, x15
 adcs x11, x11, x14
 adcs x12, x12, x3
 adc x13, x13, x3
 cmp x0, x0, lsl #32
 sbcs x10, x10, x8
 sbcs x11, x11, x9
 sbcs x12, x12, x15
 sbc x13, x13, x14
 adds x20, x10, x4
 adcs x21, x11, x5
 adcs x22, x12, x6
 adcs x23, x13, x7
 b.cc L_fh_neg_py_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_fh_neg_py_ok:
 add x26, x26, #512
 add x28, x28, #128
 subs x29, x29, #1
 b.ne L_fh_neg_loop
.globl L_fh_neg_done
L_fh_neg_done:
 ldr x0, [sp, #0]
 stp x20, x21, [x0, #0]
 stp x22, x23, [x0, #16]
 ldp x29, x30, [sp, #96]
 ldp x27, x28, [sp, #80]
 ldp x25, x26, [sp, #64]
 ldp x23, x24, [sp, #48]
 ldp x21, x22, [sp, #32]
 ldp x19, x20, [sp, #16]
 add sp, sp, #128
 ret
