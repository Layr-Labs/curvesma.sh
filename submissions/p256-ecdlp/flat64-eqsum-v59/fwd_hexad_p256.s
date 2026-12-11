.text
.p2align 2
.globl fwd_hexad_pos_p256
fwd_hexad_pos_p256:
 sub sp, sp, #192
 stp x19, x20, [sp, #64]
 stp x21, x22, [sp, #80]
 stp x23, x24, [sp, #96]
 stp x25, x26, [sp, #112]
 stp x27, x28, [sp, #128]
 stp x29, x30, [sp, #144]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 mov x22, x3
 mov x23, x4
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 ldp x0, x1, [x22, #0]
 ldp x2, x3, [x22, #16]
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 cbz x23, L_fh_pos_done
.globl L_fh_pos_loop
L_fh_pos_loop:
 add x7, x19, #128
 ld64b x8, [x7]
 ldp x14, x15, [x8, #0]
 ldp x16, x17, [x8, #16]
 ld64b x0, [x9]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, xzr, xzr
 ld64b x0, [x10]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 ld64b x0, [x11]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 add x13, x19, #192
 add x13, x13, x18, lsl #6
 ld64b x0, [x13]
 adds x26, x14, x4
 adcs x27, x15, x5
 adcs x28, x16, x6
 adcs x29, x17, x7
 b.cc L_fh_pos_v01_ok
 adds x26, x26, #1
 sbcs x27, x27, x24
 sbcs x28, x28, xzr
 sbc x29, x29, x25
L_fh_pos_v01_ok:
 mul x5, x26, x27
 umulh x6, x26, x27
 umulh x7, x26, x28
 umulh x8, x26, x29
 umulh x9, x27, x29
 umulh x10, x28, x29
 mul x12, x27, x28
 umulh x13, x27, x28
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x26, x28
 adds x6, x6, x12
 mul x12, x26, x29
 adcs x7, x7, x12
 mul x12, x27, x29
 adcs x8, x8, x12
 mul x12, x28, x29
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x26, x26
 umulh x12, x26, x26
 mul x13, x27, x27
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x27, x27
 mul x13, x28, x28
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x28, x28
 mul x13, x29, x29
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x29, x29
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
 adds x14, x2, x8
 adcs x15, x3, x9
 adcs x16, x12, x10
 adcs x17, x13, x11
 cset x7, cs
 add x7, x20, x7, lsl #5
 ldp x0, x1, [x7, #-256]
 ldp x2, x3, [x7, #-240]
 subs x14, x14, x0
 sbcs x15, x15, x1
 sbcs x16, x16, x2
 sbcs x17, x17, x3
 b.cs L_fh_pos_q01_ok
 subs x14, x14, #1
 adcs x15, x15, x24
 adcs x16, x16, xzr
 adc x17, x17, x25
L_fh_pos_q01_ok:
 ldp x0, x1, [x20, #-192]
 ldp x2, x3, [x20, #-176]
 adds x26, x26, x0
 adcs x27, x27, x1
 adcs x28, x28, x2
 adcs x29, x29, x3
 b.cc L_fh_pos_uc2_ok
 adds x26, x26, #1
 sbcs x27, x27, x24
 sbcs x28, x28, xzr
 sbc x29, x29, x25
L_fh_pos_uc2_ok:
 stp x26, x27, [x21, #64]
 stp x28, x29, [x21, #80]
 mul x4, x14, x26
 umulh x5, x14, x26
 umulh x6, x15, x26
 umulh x7, x16, x26
 umulh x8, x17, x26
 mul x12, x15, x26
 adds x5, x5, x12
 mul x12, x16, x26
 adcs x6, x6, x12
 mul x12, x17, x26
 adcs x7, x7, x12
 mul x12, x17, x27
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x14, x27
 adds x5, x5, x12
 mul x12, x15, x27
 adcs x6, x6, x12
 mul x12, x16, x27
 adcs x7, x7, x12
 umulh x12, x16, x27
 adcs x8, x8, x12
 umulh x12, x17, x27
 adc x9, x9, x12
 umulh x12, x14, x27
 adds x6, x6, x12
 umulh x12, x15, x27
 adcs x7, x7, x12
 mul x12, x16, x28
 adcs x8, x8, x12
 mul x12, x17, x28
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x14, x28
 adds x6, x6, x12
 mul x12, x15, x28
 adcs x7, x7, x12
 umulh x12, x15, x28
 adcs x8, x8, x12
 umulh x12, x16, x28
 adcs x9, x9, x12
 umulh x12, x17, x28
 adc x10, x10, x12
 umulh x12, x14, x28
 adds x7, x7, x12
 mul x12, x15, x29
 adcs x8, x8, x12
 mul x12, x16, x29
 adcs x9, x9, x12
 mul x12, x17, x29
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x14, x29
 adds x7, x7, x12
 umulh x12, x14, x29
 adcs x8, x8, x12
 umulh x12, x15, x29
 adcs x9, x9, x12
 umulh x12, x16, x29
 adcs x10, x10, x12
 umulh x12, x17, x29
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
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_fh_pos_q6_ok
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_fh_pos_q6_ok:
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 st64b x0, [x21]
 mul x14, x0, x4
 umulh x15, x0, x4
 umulh x16, x1, x4
 umulh x17, x2, x4
 umulh x8, x3, x4
 mul x12, x1, x4
 adds x15, x15, x12
 mul x12, x2, x4
 adcs x16, x16, x12
 mul x12, x3, x4
 adcs x17, x17, x12
 mul x12, x3, x5
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x5
 adds x15, x15, x12
 mul x12, x1, x5
 adcs x16, x16, x12
 mul x12, x2, x5
 adcs x17, x17, x12
 umulh x12, x2, x5
 adcs x8, x8, x12
 umulh x12, x3, x5
 adc x9, x9, x12
 umulh x12, x0, x5
 adds x16, x16, x12
 umulh x12, x1, x5
 adcs x17, x17, x12
 mul x12, x2, x6
 adcs x8, x8, x12
 mul x12, x3, x6
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x6
 adds x16, x16, x12
 mul x12, x1, x6
 adcs x17, x17, x12
 umulh x12, x1, x6
 adcs x8, x8, x12
 umulh x12, x2, x6
 adcs x9, x9, x12
 umulh x12, x3, x6
 adc x10, x10, x12
 umulh x12, x0, x6
 adds x17, x17, x12
 mul x12, x1, x7
 adcs x8, x8, x12
 mul x12, x2, x7
 adcs x9, x9, x12
 mul x12, x3, x7
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x7
 adds x17, x17, x12
 umulh x12, x0, x7
 adcs x8, x8, x12
 umulh x12, x1, x7
 adcs x9, x9, x12
 umulh x12, x2, x7
 adcs x10, x10, x12
 umulh x12, x3, x7
 adc x11, x11, x12
 subs x18, x14, x14, lsl #32
 adds x15, x15, x14, lsl #32
 extr x0, x15, x14, #32
 adcs x16, x16, x0
 extr x1, x16, x15, #32
 adcs x17, x17, x1
 adcs x2, x14, x15
 adcs x3, x15, x16
 adcs x12, x16, xzr
 adc x13, xzr, xzr
 adds x17, x17, x18
 extr x30, x17, x16, #32
 lsr x18, x17, #32
 adcs x2, x2, x30
 adcs x3, x3, x18
 adcs x12, x12, x17
 adc x13, x13, x17
 cmp x14, x14, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x30
 sbc x13, x13, x18
 adds x14, x2, x8
 adcs x15, x3, x9
 adcs x16, x12, x10
 adcs x17, x13, x11
 b.cc L_fh_pos_py_ok
 adds x14, x14, #1
 sbcs x15, x15, x24
 sbcs x16, x16, xzr
 sbc x17, x17, x25
L_fh_pos_py_ok:
 stp x14, x15, [sp, #0]
 stp x16, x17, [sp, #16]
 add x19, x19, #512
 add x21, x21, #128
 subs x23, x23, #1
 b.ne L_fh_pos_loop
.globl L_fh_pos_done
L_fh_pos_done:
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 stp x0, x1, [x22, #0]
 stp x2, x3, [x22, #16]
 ldp x29, x30, [sp, #144]
 ldp x27, x28, [sp, #128]
 ldp x25, x26, [sp, #112]
 ldp x23, x24, [sp, #96]
 ldp x21, x22, [sp, #80]
 ldp x19, x20, [sp, #64]
 add sp, sp, #192
 ret
.globl fwd_hexad_neg_p256
fwd_hexad_neg_p256:
 sub sp, sp, #192
 stp x19, x20, [sp, #64]
 stp x21, x22, [sp, #80]
 stp x23, x24, [sp, #96]
 stp x25, x26, [sp, #112]
 stp x27, x28, [sp, #128]
 stp x29, x30, [sp, #144]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 mov x22, x3
 mov x23, x4
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 ldp x0, x1, [x22, #0]
 ldp x2, x3, [x22, #16]
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 cbz x23, L_fh_neg_done
.globl L_fh_neg_loop
L_fh_neg_loop:
 add x7, x19, #128
 ld64b x8, [x7]
 ldp x14, x15, [x8, #0]
 ldp x16, x17, [x8, #16]
 ld64b x0, [x9]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, xzr, xzr
 ld64b x0, [x10]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 ld64b x0, [x11]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 add x13, x19, #192
 add x13, x13, x18, lsl #6
 ld64b x0, [x13]
 adds x26, x14, x4
 adcs x27, x15, x5
 adcs x28, x16, x6
 adcs x29, x17, x7
 b.cc L_fh_neg_v01_ok
 adds x26, x26, #1
 sbcs x27, x27, x24
 sbcs x28, x28, xzr
 sbc x29, x29, x25
L_fh_neg_v01_ok:
 mul x5, x26, x27
 umulh x6, x26, x27
 umulh x7, x26, x28
 umulh x8, x26, x29
 umulh x9, x27, x29
 umulh x10, x28, x29
 mul x12, x27, x28
 umulh x13, x27, x28
 adds x7, x7, x12
 adcs x8, x8, x13
 adc x9, x9, xzr
 mul x12, x26, x28
 adds x6, x6, x12
 mul x12, x26, x29
 adcs x7, x7, x12
 mul x12, x27, x29
 adcs x8, x8, x12
 mul x12, x28, x29
 adcs x9, x9, x12
 adc x10, x10, xzr
 adds x5, x5, x5
 adcs x6, x6, x6
 adcs x7, x7, x7
 adcs x8, x8, x8
 adcs x9, x9, x9
 adcs x10, x10, x10
 adc x11, xzr, xzr
 mul x4, x26, x26
 umulh x12, x26, x26
 mul x13, x27, x27
 adds x5, x5, x12
 adcs x6, x6, x13
 umulh x12, x27, x27
 mul x13, x28, x28
 adcs x7, x7, x12
 adcs x8, x8, x13
 umulh x12, x28, x28
 mul x13, x29, x29
 adcs x9, x9, x12
 adcs x10, x10, x13
 umulh x12, x29, x29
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
 adds x14, x2, x8
 adcs x15, x3, x9
 adcs x16, x12, x10
 adcs x17, x13, x11
 cset x7, cs
 add x7, x20, x7, lsl #5
 ldp x0, x1, [x7, #-256]
 ldp x2, x3, [x7, #-240]
 subs x14, x0, x14
 sbcs x15, x1, x15
 sbcs x16, x2, x16
 sbcs x17, x3, x17
 b.cs L_fh_neg_q01_ok
 subs x14, x14, #1
 adcs x15, x15, x24
 adcs x16, x16, xzr
 adcs x17, x17, x25
 b.cs L_fh_neg_q01_ok
 subs x14, x14, #1
 adcs x15, x15, x24
 adcs x16, x16, xzr
 adc x17, x17, x25
L_fh_neg_q01_ok:
 ldp x0, x1, [x20, #-192]
 ldp x2, x3, [x20, #-176]
 adds x26, x26, x0
 adcs x27, x27, x1
 adcs x28, x28, x2
 adcs x29, x29, x3
 b.cc L_fh_neg_uc2_ok
 adds x26, x26, #1
 sbcs x27, x27, x24
 sbcs x28, x28, xzr
 sbc x29, x29, x25
L_fh_neg_uc2_ok:
 stp x26, x27, [x21, #64]
 stp x28, x29, [x21, #80]
 mul x4, x14, x26
 umulh x5, x14, x26
 umulh x6, x15, x26
 umulh x7, x16, x26
 umulh x8, x17, x26
 mul x12, x15, x26
 adds x5, x5, x12
 mul x12, x16, x26
 adcs x6, x6, x12
 mul x12, x17, x26
 adcs x7, x7, x12
 mul x12, x17, x27
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x14, x27
 adds x5, x5, x12
 mul x12, x15, x27
 adcs x6, x6, x12
 mul x12, x16, x27
 adcs x7, x7, x12
 umulh x12, x16, x27
 adcs x8, x8, x12
 umulh x12, x17, x27
 adc x9, x9, x12
 umulh x12, x14, x27
 adds x6, x6, x12
 umulh x12, x15, x27
 adcs x7, x7, x12
 mul x12, x16, x28
 adcs x8, x8, x12
 mul x12, x17, x28
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x14, x28
 adds x6, x6, x12
 mul x12, x15, x28
 adcs x7, x7, x12
 umulh x12, x15, x28
 adcs x8, x8, x12
 umulh x12, x16, x28
 adcs x9, x9, x12
 umulh x12, x17, x28
 adc x10, x10, x12
 umulh x12, x14, x28
 adds x7, x7, x12
 mul x12, x15, x29
 adcs x8, x8, x12
 mul x12, x16, x29
 adcs x9, x9, x12
 mul x12, x17, x29
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x14, x29
 adds x7, x7, x12
 umulh x12, x14, x29
 adcs x8, x8, x12
 umulh x12, x15, x29
 adcs x9, x9, x12
 umulh x12, x16, x29
 adcs x10, x10, x12
 umulh x12, x17, x29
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
 adds x4, x2, x8
 adcs x5, x3, x9
 adcs x6, x12, x10
 adcs x7, x13, x11
 b.cc L_fh_neg_q6_ok
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_fh_neg_q6_ok:
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 st64b x0, [x21]
 mul x14, x0, x4
 umulh x15, x0, x4
 umulh x16, x1, x4
 umulh x17, x2, x4
 umulh x8, x3, x4
 mul x12, x1, x4
 adds x15, x15, x12
 mul x12, x2, x4
 adcs x16, x16, x12
 mul x12, x3, x4
 adcs x17, x17, x12
 mul x12, x3, x5
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x0, x5
 adds x15, x15, x12
 mul x12, x1, x5
 adcs x16, x16, x12
 mul x12, x2, x5
 adcs x17, x17, x12
 umulh x12, x2, x5
 adcs x8, x8, x12
 umulh x12, x3, x5
 adc x9, x9, x12
 umulh x12, x0, x5
 adds x16, x16, x12
 umulh x12, x1, x5
 adcs x17, x17, x12
 mul x12, x2, x6
 adcs x8, x8, x12
 mul x12, x3, x6
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x0, x6
 adds x16, x16, x12
 mul x12, x1, x6
 adcs x17, x17, x12
 umulh x12, x1, x6
 adcs x8, x8, x12
 umulh x12, x2, x6
 adcs x9, x9, x12
 umulh x12, x3, x6
 adc x10, x10, x12
 umulh x12, x0, x6
 adds x17, x17, x12
 mul x12, x1, x7
 adcs x8, x8, x12
 mul x12, x2, x7
 adcs x9, x9, x12
 mul x12, x3, x7
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x0, x7
 adds x17, x17, x12
 umulh x12, x0, x7
 adcs x8, x8, x12
 umulh x12, x1, x7
 adcs x9, x9, x12
 umulh x12, x2, x7
 adcs x10, x10, x12
 umulh x12, x3, x7
 adc x11, x11, x12
 subs x18, x14, x14, lsl #32
 adds x15, x15, x14, lsl #32
 extr x0, x15, x14, #32
 adcs x16, x16, x0
 extr x1, x16, x15, #32
 adcs x17, x17, x1
 adcs x2, x14, x15
 adcs x3, x15, x16
 adcs x12, x16, xzr
 adc x13, xzr, xzr
 adds x17, x17, x18
 extr x30, x17, x16, #32
 lsr x18, x17, #32
 adcs x2, x2, x30
 adcs x3, x3, x18
 adcs x12, x12, x17
 adc x13, x13, x17
 cmp x14, x14, lsl #32
 sbcs x2, x2, x0
 sbcs x3, x3, x1
 sbcs x12, x12, x30
 sbc x13, x13, x18
 adds x14, x2, x8
 adcs x15, x3, x9
 adcs x16, x12, x10
 adcs x17, x13, x11
 b.cc L_fh_neg_py_ok
 adds x14, x14, #1
 sbcs x15, x15, x24
 sbcs x16, x16, xzr
 sbc x17, x17, x25
L_fh_neg_py_ok:
 stp x14, x15, [sp, #0]
 stp x16, x17, [sp, #16]
 add x19, x19, #512
 add x21, x21, #128
 subs x23, x23, #1
 b.ne L_fh_neg_loop
.globl L_fh_neg_done
L_fh_neg_done:
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 stp x0, x1, [x22, #0]
 stp x2, x3, [x22, #16]
 ldp x29, x30, [sp, #144]
 ldp x27, x28, [sp, #128]
 ldp x25, x26, [sp, #112]
 ldp x23, x24, [sp, #96]
 ldp x21, x22, [sp, #80]
 ldp x19, x20, [sp, #64]
 add sp, sp, #192
 ret
