.text
.p2align 2
.globl mul_red256_v5_fn
mul_red256_v5_fn:
 sub sp, sp, #128
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x28, [sp, #32]
 stp x29, x30, [sp, #48]
 str x2, [sp, #64]
 mov x28, x3
 mov x19, x4
 ldp x20, x21, [x0, #0]
 ldp x22, x23, [x0, #16]
 ldp x2, x3, [x1, #16]
 ldp x0, x1, [x1, #0]
.globl L_mr5_body
L_mr5_body:
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 add x0, x28, x18, lsl #6
 ld64b x8, [x0]
 adds x14, x16, x8
 adcs x15, x17, x9
 adcs x16, x29, x10
 adc x17, x30, x11
.globl L_mr5_epi
L_mr5_epi:
 ldr x2, [sp, #64]
 stp x14, x15, [x2, #0]
 stp x16, x17, [x2, #16]
 ldp x29, x30, [sp, #48]
 ldp x23, x28, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #128
 ret
.globl q_tbl_toom3_p256_fn
q_tbl_toom3_p256_fn:
 sub sp, sp, #64
 stp x29, x30, [sp, #0]
 str x1, [sp, #16]
 mov x16, x2
 ldp x8, x9, [x0, #0]
 ldp x10, x11, [x0, #16]
 ldr x15, [x0, #32]
.globl L_qt3_body
L_qt3_body:
 and x12, x9, #0xffffffff
 extr x13, x10, x9, #32
 lsr x14, x10, #32
 adds x0, x8, x11
 adc x1, x12, x15
 adds x2, x0, x13
 adc x3, x1, x14
 subs x4, x0, x13
 sbc x5, x1, x14
 adds x6, x2, x11
 adc x7, x3, x15
 adds x6, x6, x6
 adc x7, x7, x7
 subs x6, x6, x8
 sbc x7, x7, x12
 st64b x8, [x16]
 add x17, x16, #64
 st64b x0, [x17]
 ld64b x0, [x16]
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, xzr, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x29, x15
 ld64b x8, [x7]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x17, x15
 ld64b x8, [x29]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
.globl L_qt3_epi
L_qt3_epi:
 ldr x8, [sp, #16]
 stp x0, x1, [x8, #0]
 stp x2, x3, [x8, #16]
 stp x4, x5, [x8, #32]
 stp x6, x18, [x8, #48]
 ldp x29, x30, [sp, #0]
 add sp, sp, #64
 ret
.globl fwd_k8_v5_r4_cas
fwd_k8_v5_r4_cas:
 sub sp, sp, #192
 stp x19, x20, [sp, #64]
 stp x21, x22, [sp, #80]
 stp x23, x24, [sp, #96]
 stp x25, x26, [sp, #112]
 stp x27, x28, [sp, #128]
 stp x29, x30, [sp, #144]
 add x20, x0, #320
 mov x28, x1
 mov x21, x2
 mov x22, x3
 mov x23, x4
 ldr x19, [x28, #1392]
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 ldp x6, x7, [x28, #-256]
 ldp x8, x9, [x28, #-240]
 stp x6, x7, [sp, #0]
 stp x8, x9, [sp, #16]
 cbz x23, L_fk5_done
.globl L_fk5_loop
L_fk5_loop:
 ldr x12, [x28, #1416]
 ld64b x0, [x20]
 st64b x0, [x12]
 add x16, x20, #64
 ld64b x0, [x16]
 add x16, x12, #64
 st64b x0, [x16]
 add x16, x20, #128
 ld64b x0, [x16]
 add x16, x12, #128
 st64b x0, [x16]
 add x16, x20, #192
 ld64b x0, [x16]
 add x16, x12, #192
 st64b x0, [x16]
 add x6, x20, #224
 ldp x14, x15, [x6, #0]
 ldp x16, x17, [x6, #16]
 ld64b x0, [x12]
 adds x26, x14, x4
 adcs x27, x15, x5
 adcs x29, x16, x6
 adcs x30, x17, x7
 adc x13, xzr, xzr
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, xzr, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adcs x17, x17, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x8, x28, x18, lsl #6
 ld64b x0, [x8]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x16, x16, x2
 adc x17, x17, x3
 add x8, x28, x13, lsl #6
 ld64b x0, [x8]
 adds x26, x26, x0
 adcs x27, x27, x1
 adcs x29, x29, x2
 adc x30, x30, x3
 stp x14, x15, [x21, #32]
 stp x16, x17, [x21, #48]
 stp x26, x27, [x22, #32]
 stp x29, x30, [x22, #48]
 str x12, [sp, #32]
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 stp x0, x1, [x21, #0]
 stp x2, x3, [x21, #16]
 mul x4, x14, x0
 umulh x5, x14, x0
 umulh x6, x15, x0
 umulh x7, x16, x0
 umulh x8, x17, x0
 mul x12, x15, x0
 adds x5, x5, x12
 mul x12, x16, x0
 adcs x6, x6, x12
 mul x12, x17, x0
 adcs x7, x7, x12
 mul x12, x17, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x14, x1
 adds x5, x5, x12
 mul x12, x15, x1
 adcs x6, x6, x12
 mul x12, x16, x1
 adcs x7, x7, x12
 umulh x12, x16, x1
 adcs x8, x8, x12
 umulh x12, x17, x1
 adc x9, x9, x12
 umulh x12, x14, x1
 adds x6, x6, x12
 umulh x12, x15, x1
 adcs x7, x7, x12
 mul x12, x16, x2
 adcs x8, x8, x12
 mul x12, x17, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x14, x2
 adds x6, x6, x12
 mul x12, x15, x2
 adcs x7, x7, x12
 umulh x12, x15, x2
 adcs x8, x8, x12
 umulh x12, x16, x2
 adcs x9, x9, x12
 umulh x12, x17, x2
 adc x10, x10, x12
 umulh x12, x14, x2
 adds x7, x7, x12
 mul x12, x15, x3
 adcs x8, x8, x12
 mul x12, x16, x3
 adcs x9, x9, x12
 mul x12, x17, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x14, x3
 adds x7, x7, x12
 umulh x12, x14, x3
 adcs x8, x8, x12
 umulh x12, x15, x3
 adcs x9, x9, x12
 umulh x12, x16, x3
 adcs x10, x10, x12
 umulh x12, x17, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x18, xzr, xzr
 ldp x8, x9, [x12, #0]
 ldp x10, x11, [x12, #16]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x18, x18, xzr
 ldp x8, x9, [x13, #0]
 ldp x10, x11, [x13, #16]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x18, x18, xzr
 add x0, x28, x18, lsl #6
 ld64b x8, [x0]
 adds x14, x4, x8
 adcs x15, x5, x9
 adcs x16, x6, x10
 adcs x17, x7, x11
 b.cc L_fk5_pa_ok
 adds x14, x14, #1
 sbcs x15, x15, x24
 sbcs x16, x16, xzr
 sbc x17, x17, x25
L_fk5_pa_ok:
 stp x14, x15, [sp, #0]
 stp x16, x17, [sp, #16]
 ldp x0, x1, [x28, #-224]
 ldp x2, x3, [x28, #-208]
 stp x0, x1, [x22, #0]
 stp x2, x3, [x22, #16]
 mul x4, x26, x0
 umulh x5, x26, x0
 umulh x6, x27, x0
 umulh x7, x29, x0
 umulh x8, x30, x0
 mul x12, x27, x0
 adds x5, x5, x12
 mul x12, x29, x0
 adcs x6, x6, x12
 mul x12, x30, x0
 adcs x7, x7, x12
 mul x12, x30, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x26, x1
 adds x5, x5, x12
 mul x12, x27, x1
 adcs x6, x6, x12
 mul x12, x29, x1
 adcs x7, x7, x12
 umulh x12, x29, x1
 adcs x8, x8, x12
 umulh x12, x30, x1
 adc x9, x9, x12
 umulh x12, x26, x1
 adds x6, x6, x12
 umulh x12, x27, x1
 adcs x7, x7, x12
 mul x12, x29, x2
 adcs x8, x8, x12
 mul x12, x30, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x26, x2
 adds x6, x6, x12
 mul x12, x27, x2
 adcs x7, x7, x12
 umulh x12, x27, x2
 adcs x8, x8, x12
 umulh x12, x29, x2
 adcs x9, x9, x12
 umulh x12, x30, x2
 adc x10, x10, x12
 umulh x12, x26, x2
 adds x7, x7, x12
 mul x12, x27, x3
 adcs x8, x8, x12
 mul x12, x29, x3
 adcs x9, x9, x12
 mul x12, x30, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x26, x3
 adds x7, x7, x12
 umulh x12, x26, x3
 adcs x8, x8, x12
 umulh x12, x27, x3
 adcs x9, x9, x12
 umulh x12, x29, x3
 adcs x10, x10, x12
 umulh x12, x30, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x18, xzr, xzr
 ldp x8, x9, [x12, #0]
 ldp x10, x11, [x12, #16]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x18, x18, xzr
 ldp x8, x9, [x13, #0]
 ldp x10, x11, [x13, #16]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x18, x18, xzr
 add x0, x28, x18, lsl #6
 ld64b x8, [x0]
 adds x14, x4, x8
 adcs x15, x5, x9
 adcs x16, x6, x10
 adcs x17, x7, x11
 b.cc L_fk5_pb_ok
 adds x14, x14, #1
 sbcs x15, x15, x24
 sbcs x16, x16, xzr
 sbc x17, x17, x25
L_fk5_pb_ok:
 stp x14, x15, [x28, #-224]
 stp x16, x17, [x28, #-208]
 ldr x12, [sp, #32]
 add x12, x12, #64
 ld64b x0, [x12]
 ldp x26, x27, [x20, #32]
 ldp x29, x30, [x20, #48]
 adds x8, x26, x0
 adcs x9, x27, x1
 adcs x10, x29, x2
 adcs x11, x30, x3
 adc x18, xzr, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, xzr, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x12, x12, #64
 ld64b x0, [x12]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x18, x18, xzr
 adds x26, x26, x4
 adcs x27, x27, x5
 adcs x29, x29, x6
 adcs x30, x30, x7
 adc x13, x13, xzr
 add x14, x28, x18, lsl #6
 ld64b x0, [x14]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adc x11, x11, x3
 stp x8, x9, [x21, #64]
 stp x10, x11, [x21, #80]
 add x14, x28, x13, lsl #6
 ld64b x0, [x14]
 adds x26, x26, x0
 adcs x27, x27, x1
 adcs x29, x29, x2
 adc x30, x30, x3
 stp x26, x27, [x22, #64]
 stp x29, x30, [x22, #80]
 add x20, x20, #1024
 add x21, x21, #128
 add x22, x22, #128
 subs x23, x23, #1
 b.ne L_fk5_loop
.globl L_fk5_done
L_fk5_done:
 ldp x6, x7, [sp, #0]
 ldp x8, x9, [sp, #16]
 stp x6, x7, [x28, #-256]
 stp x8, x9, [x28, #-240]
 ldp x29, x30, [sp, #144]
 ldp x27, x28, [sp, #128]
 ldp x25, x26, [sp, #112]
 ldp x23, x24, [sp, #96]
 ldp x21, x22, [sp, #80]
 ldp x19, x20, [sp, #64]
 add sp, sp, #192
 ret
.globl bwd_k8_v5_r4_cas
bwd_k8_v5_r4_cas:
 sub sp, sp, #512
 stp x19, x20, [sp, #384]
 stp x21, x22, [sp, #400]
 stp x23, x24, [sp, #416]
 stp x25, x26, [sp, #432]
 stp x27, x28, [sp, #448]
 stp x29, x30, [sp, #464]
 mov x28, x0
 mov x27, x4
 mov x26, x3
 ldr x19, [x28, #1392]
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 stp x24, x25, [sp, #480]
 str x19, [sp, #56]
 ldr x11, [x28, #1296]
 str x11, [sp, #0]
 str xzr, [sp, #24]
 add x12, x11, #0x1000
 str x12, [sp, #32]
 ldr x8, [x28, #1280]
 orr x8, x8, #1
 ldr x9, [x28, #1288]
 str x26, [sp, #352]
 stp x8, x9, [sp, #320]
 ldp x3, x4, [x2, #0]
 ldp x5, x6, [x2, #16]
 stp x3, x4, [sp, #64]
 stp x5, x6, [sp, #80]
 str x1, [sp, #360]
 cbz x1, L_bv5_done
.globl L_bv5_y_loop
L_bv5_y_loop:
 ldp x9, x11, [x27, #48]
 ldp x10, x12, [sp, #320]
 orr x9, x9, x10
 orr x11, x11, x12
 stp x9, x11, [sp, #8]
 ldr x26, [sp, #352]
 ldp x24, x25, [sp, #480]
 ldp x0, x1, [x26, #32]
 ldp x2, x3, [x26, #48]
 ldp x20, x21, [sp, #64]
 ldp x22, x23, [sp, #80]
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 add x0, x28, x18, lsl #6
 ld64b x8, [x0]
 adds x4, x16, x8
 adcs x5, x17, x9
 adcs x6, x29, x10
 adcs x7, x30, x11
 b.cc L_bv5_bn_ok
 adds x4, x4, #1
 sbcs x5, x5, x24
 sbcs x6, x6, xzr
 sbc x7, x7, x25
L_bv5_bn_ok:
 stp x4, x5, [sp, #64]
 stp x6, x7, [sp, #80]
 ldp x0, x1, [x26, #0]
 ldp x2, x3, [x26, #16]
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 add x0, x28, x18, lsl #6
 ld64b x8, [x0]
 adds x20, x16, x8
 adcs x21, x17, x9
 adcs x22, x29, x10
 adcs x23, x30, x11
 b.cc L_bv5_j4_ok
 adds x20, x20, #1
 sbcs x21, x21, x24
 sbcs x22, x22, xzr
 sbc x23, x23, x25
L_bv5_j4_ok:
 stp x20, x21, [sp, #128]
 stp x22, x23, [sp, #144]
 ldp x0, x1, [x26, #64]
 ldp x2, x3, [x26, #80]
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 add x0, x28, x18, lsl #6
 ld64b x8, [x0]
 adds x20, x16, x8
 adcs x21, x17, x9
 adcs x22, x29, x10
 adc x23, x30, x11
 stp x20, x21, [sp, #160]
 stp x22, x23, [sp, #176]
 ldp x0, x1, [x26, #64]
 ldp x2, x3, [x26, #80]
 ldp x4, x5, [x28, #-192]
 ldp x6, x7, [x28, #-176]
 adds x0, x0, x4
 adcs x1, x1, x5
 adcs x2, x2, x6
 adcs x3, x3, x7
 b.cc L_bv5_uc2_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bv5_uc2_ok:
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 add x0, x28, x18, lsl #6
 ld64b x8, [x0]
 adds x20, x16, x8
 adcs x21, x17, x9
 adcs x22, x29, x10
 adc x23, x30, x11
 ldp x0, x1, [x26, #64]
 ldp x2, x3, [x26, #80]
 ldp x4, x5, [x28, #-160]
 ldp x6, x7, [x28, #-144]
 adds x0, x0, x4
 adcs x1, x1, x5
 adcs x2, x2, x6
 adcs x3, x3, x7
 b.cc L_bv5_uc1_ok
 adds x0, x0, #1
 sbcs x1, x1, x24
 sbcs x2, x2, xzr
 sbc x3, x3, x25
L_bv5_uc1_ok:
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 add x0, x28, x18, lsl #6
 ld64b x8, [x0]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adc x30, x30, x11
 stp x16, x17, [sp, #224]
 stp x29, x30, [sp, #240]
 ldr x12, [x28, #1368]
 st64b x20, [x12]
 ld64b x0, [x12]
 adds x14, x16, x4
 adcs x15, x17, x5
 adcs x24, x29, x6
 adcs x25, x30, x7
 adc x13, xzr, xzr
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, xzr, xzr
 add x11, x12, #64
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x24, x24, x6
 adcs x25, x25, x7
 adc x13, x13, xzr
 add x11, x12, #128
 ld64b x0, [x11]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x24, x24, x6
 adcs x25, x25, x7
 adc x13, x13, xzr
 add x8, x28, x18, lsl #6
 ld64b x0, [x8]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adc x30, x30, x3
 stp x16, x17, [sp, #256]
 stp x29, x30, [sp, #272]
 ldp x20, x21, [sp, #224]
 ldp x22, x23, [sp, #240]
 add x12, x12, #192
 ld64b x0, [x12]
 mov x16, x5
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, xzr, xzr
 mov x17, x4
 ld64b x0, [x17]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 ld64b x0, [x16]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 ldp x0, x1, [sp, #160]
 ldp x2, x3, [sp, #176]
 ldr x12, [x28, #1376]
 st64b x0, [x12]
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x24, x24, x6
 adcs x25, x25, x7
 adc x13, x13, xzr
 add x11, x12, #64
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x24, x24, x6
 adcs x25, x25, x7
 adc x13, x13, xzr
 add x11, x12, #128
 ld64b x0, [x11]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 adds x14, x14, x4
 adcs x15, x15, x5
 adcs x24, x24, x6
 adcs x25, x25, x7
 adc x13, x13, xzr
 add x8, x28, x13, lsl #6
 ld64b x0, [x8]
 adds x14, x14, x0
 adcs x15, x15, x1
 adcs x24, x24, x2
 adc x25, x25, x3
 stp x14, x15, [sp, #288]
 stp x24, x25, [sp, #304]
 ldp x0, x1, [sp, #128]
 ldp x2, x3, [sp, #144]
 ldr x12, [x28, #1384]
 st64b x0, [x12]
 ld64b x0, [x12]
 adds x20, x20, x0
 adcs x21, x21, x1
 adcs x22, x22, x2
 adcs x23, x23, x3
 adc x18, x18, xzr
 ld64b x8, [x4]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x18, x18, xzr
 ld64b x8, [x5]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adcs x23, x23, x11
 adc x18, x18, xzr
 add x7, x28, x18, lsl #6
 ld64b x8, [x7]
 adds x20, x20, x8
 adcs x21, x21, x9
 adcs x22, x22, x10
 adc x23, x23, x11
 ldp x0, x1, [x27, #320]
 ldp x2, x3, [x27, #336]
 ldr x26, [x28, #1400]
 st64b x0, [x26]
 ld64b x8, [x26]
 add x17, x26, #64
 ld64b x0, [x17]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, xzr, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x18, xzr, xzr
 add x17, x26, #128
 ld64b x0, [x17]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, x16, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x18, x18, xzr
 add x17, x28, x16, lsl #6
 ld64b x0, [x17]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adc x11, x11, x3
 add x17, x28, x18, lsl #6
 ld64b x0, [x17]
 adds x12, x12, x0
 adcs x13, x13, x1
 adcs x14, x14, x2
 adc x15, x15, x3
 stp x8, x9, [sp, #128]
 stp x10, x11, [sp, #144]
 stp x12, x13, [sp, #160]
 stp x14, x15, [sp, #176]
 add x17, x26, #192
 ld64b x8, [x17]
 add x17, x26, #256
 ld64b x0, [x17]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, xzr, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x18, xzr, xzr
 add x17, x26, #320
 ld64b x0, [x17]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adcs x11, x11, x3
 adc x16, x16, xzr
 adds x12, x12, x4
 adcs x13, x13, x5
 adcs x14, x14, x6
 adcs x15, x15, x7
 adc x18, x18, xzr
 add x17, x28, x16, lsl #6
 ld64b x0, [x17]
 adds x8, x8, x0
 adcs x9, x9, x1
 adcs x10, x10, x2
 adc x11, x11, x3
 stp x8, x9, [sp, #192]
 stp x10, x11, [sp, #208]
 add x17, x28, x18, lsl #6
 ld64b x0, [x17]
 adds x0, x12, x0
 adcs x1, x13, x1
 adcs x2, x14, x2
 adc x3, x15, x3
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x8, x16, x0
 adcs x9, x17, x1
 adcs x10, x29, x2
 adcs x11, x30, x3
 adc x15, x18, xzr
 subs x0, x8, x20
 sbcs x1, x9, x21
 sbcs x2, x10, x22
 sbcs x3, x11, x23
 sbc x30, x15, xzr
L_bv5_p3_sub_ok:
 stp x0, x1, [sp, #96]
 stp x2, x3, [sp, #112]
 add x7, x27, #576
 ld64b x20, [x7]
 and x12, x9, #0xffffffff
 extr x13, x10, x9, #32
 lsr x14, x10, #32
 adds x0, x8, x11
 adc x1, x12, x15
 adds x2, x0, x13
 adc x3, x1, x14
 subs x4, x0, x13
 sbc x5, x1, x14
 adds x6, x2, x11
 adc x7, x3, x15
 adds x6, x6, x6
 adc x7, x7, x7
 subs x6, x6, x8
 sbc x7, x7, x12
 ldr x16, [x28, #1352]
 st64b x8, [x16]
 add x17, x16, #64
 st64b x0, [x17]
 ld64b x0, [x16]
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, xzr, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x29, x15
 ld64b x8, [x7]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x17, x15
 ld64b x8, [x29]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 add x7, x27, x18, lsl #6
 ld64b x8, [x7]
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
 ld64b x12, [sp]
 sub x0, x4, x8
 sub x1, x5, x9
 sub x2, x6, x10
 st64b x0, [x12]
 cas x15, x13, [x12]
 cbnz x15, L_v5_hhp_x6
 stp x14, x0, [x12, #8]
L_v5_hhp_ret_x6:
 add x0, x4, x8
 add x1, x5, x9
 add x2, x6, x10
 st64b x0, [x16]
 cas x15, x13, [x16]
 cbnz x15, L_v5_hhm_x6
 stp x14, x0, [x16, #8]
L_v5_hhm_ret_x6:
 ldp x8, x9, [sp, #96]
 ldp x10, x11, [sp, #112]
 mov x15, x30
 and x12, x9, #0xffffffff
 extr x13, x10, x9, #32
 lsr x14, x10, #32
 adds x0, x8, x11
 adc x1, x12, x15
 adds x2, x0, x13
 adc x3, x1, x14
 subs x4, x0, x13
 sbc x5, x1, x14
 adds x6, x2, x11
 adc x7, x3, x15
 adds x6, x6, x6
 adc x7, x7, x7
 subs x6, x6, x8
 sbc x7, x7, x12
 ldr x16, [x28, #1360]
 st64b x8, [x16]
 add x17, x16, #64
 st64b x0, [x17]
 ld64b x0, [x16]
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, xzr, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x29, x15
 ld64b x8, [x7]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x17, x15
 ld64b x8, [x29]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 add x7, x27, x18, lsl #6
 ld64b x8, [x7]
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
 ld64b x12, [sp]
 sub x0, x4, x8
 sub x1, x5, x9
 sub x2, x6, x10
 st64b x0, [x12]
 cas x15, x13, [x12]
 cbnz x15, L_v5_hhp_x7
 stp x14, x0, [x12, #8]
L_v5_hhp_ret_x7:
 add x0, x4, x8
 add x1, x5, x9
 add x2, x6, x10
 st64b x0, [x16]
 cas x15, x13, [x16]
 cbnz x15, L_v5_hhm_x7
 stp x14, x0, [x16, #8]
L_v5_hhm_ret_x7:
 ldp x20, x21, [sp, #288]
 ldp x22, x23, [sp, #304]
 ldp x0, x1, [sp, #192]
 ldp x2, x3, [sp, #208]
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x8, x16, x0
 adcs x9, x17, x1
 adcs x10, x29, x2
 adcs x11, x30, x3
 adc x15, x18, xzr
 subs x0, x8, x20
 sbcs x1, x9, x21
 sbcs x2, x10, x22
 sbcs x3, x11, x23
 sbc x30, x15, xzr
L_bv5_p2_sub_ok:
 stp x0, x1, [sp, #96]
 stp x2, x3, [sp, #112]
 add x7, x27, #576
 ld64b x20, [x7]
 and x12, x9, #0xffffffff
 extr x13, x10, x9, #32
 lsr x14, x10, #32
 adds x0, x8, x11
 adc x1, x12, x15
 adds x2, x0, x13
 adc x3, x1, x14
 subs x4, x0, x13
 sbc x5, x1, x14
 adds x6, x2, x11
 adc x7, x3, x15
 adds x6, x6, x6
 adc x7, x7, x7
 subs x6, x6, x8
 sbc x7, x7, x12
 ldr x16, [x28, #1336]
 st64b x8, [x16]
 add x17, x16, #64
 st64b x0, [x17]
 ld64b x0, [x16]
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, xzr, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x29, x15
 ld64b x8, [x7]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x17, x15
 ld64b x8, [x29]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 add x7, x27, x18, lsl #6
 ld64b x8, [x7]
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
 ld64b x12, [sp]
 sub x0, x4, x8
 sub x1, x5, x9
 sub x2, x6, x10
 st64b x0, [x12]
 cas x15, x13, [x12]
 cbnz x15, L_v5_hhp_x4
 stp x14, x0, [x12, #8]
L_v5_hhp_ret_x4:
 add x0, x4, x8
 add x1, x5, x9
 add x2, x6, x10
 st64b x0, [x16]
 cas x15, x13, [x16]
 cbnz x15, L_v5_hhm_x4
 stp x14, x0, [x16, #8]
L_v5_hhm_ret_x4:
 ldp x8, x9, [sp, #96]
 ldp x10, x11, [sp, #112]
 mov x15, x30
 and x12, x9, #0xffffffff
 extr x13, x10, x9, #32
 lsr x14, x10, #32
 adds x0, x8, x11
 adc x1, x12, x15
 adds x2, x0, x13
 adc x3, x1, x14
 subs x4, x0, x13
 sbc x5, x1, x14
 adds x6, x2, x11
 adc x7, x3, x15
 adds x6, x6, x6
 adc x7, x7, x7
 subs x6, x6, x8
 sbc x7, x7, x12
 ldr x16, [x28, #1344]
 st64b x8, [x16]
 add x17, x16, #64
 st64b x0, [x17]
 ld64b x0, [x16]
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, xzr, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x29, x15
 ld64b x8, [x7]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x17, x15
 ld64b x8, [x29]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 add x7, x27, x18, lsl #6
 ld64b x8, [x7]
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
 ld64b x12, [sp]
 sub x0, x4, x8
 sub x1, x5, x9
 sub x2, x6, x10
 st64b x0, [x12]
 cas x15, x13, [x12]
 cbnz x15, L_v5_hhp_x5
 stp x14, x0, [x12, #8]
L_v5_hhp_ret_x5:
 add x0, x4, x8
 add x1, x5, x9
 add x2, x6, x10
 st64b x0, [x16]
 cas x15, x13, [x16]
 cbnz x15, L_v5_hhm_x5
 stp x14, x0, [x16, #8]
L_v5_hhm_ret_x5:
 ldp x20, x21, [sp, #256]
 ldp x22, x23, [sp, #272]
 ldp x0, x1, [sp, #160]
 ldp x2, x3, [sp, #176]
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x8, x16, x0
 adcs x9, x17, x1
 adcs x10, x29, x2
 adcs x11, x30, x3
 adc x15, x18, xzr
 subs x0, x8, x20
 sbcs x1, x9, x21
 sbcs x2, x10, x22
 sbcs x3, x11, x23
 sbc x30, x15, xzr
L_bv5_p1_sub_ok:
 stp x0, x1, [sp, #96]
 stp x2, x3, [sp, #112]
 add x7, x27, #576
 ld64b x20, [x7]
 and x12, x9, #0xffffffff
 extr x13, x10, x9, #32
 lsr x14, x10, #32
 adds x0, x8, x11
 adc x1, x12, x15
 adds x2, x0, x13
 adc x3, x1, x14
 subs x4, x0, x13
 sbc x5, x1, x14
 adds x6, x2, x11
 adc x7, x3, x15
 adds x6, x6, x6
 adc x7, x7, x7
 subs x6, x6, x8
 sbc x7, x7, x12
 ldr x16, [x28, #1320]
 st64b x8, [x16]
 add x17, x16, #64
 st64b x0, [x17]
 ld64b x0, [x16]
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, xzr, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x29, x15
 ld64b x8, [x7]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x17, x15
 ld64b x8, [x29]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 add x7, x27, x18, lsl #6
 ld64b x8, [x7]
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
 ld64b x12, [sp]
 sub x0, x4, x8
 sub x1, x5, x9
 sub x2, x6, x10
 st64b x0, [x12]
 cas x15, x13, [x12]
 cbnz x15, L_v5_hhp_x2
 stp x14, x0, [x12, #8]
L_v5_hhp_ret_x2:
 add x0, x4, x8
 add x1, x5, x9
 add x2, x6, x10
 st64b x0, [x16]
 cas x15, x13, [x16]
 cbnz x15, L_v5_hhm_x2
 stp x14, x0, [x16, #8]
L_v5_hhm_ret_x2:
 ldp x8, x9, [sp, #96]
 ldp x10, x11, [sp, #112]
 mov x15, x30
 and x12, x9, #0xffffffff
 extr x13, x10, x9, #32
 lsr x14, x10, #32
 adds x0, x8, x11
 adc x1, x12, x15
 adds x2, x0, x13
 adc x3, x1, x14
 subs x4, x0, x13
 sbc x5, x1, x14
 adds x6, x2, x11
 adc x7, x3, x15
 adds x6, x6, x6
 adc x7, x7, x7
 subs x6, x6, x8
 sbc x7, x7, x12
 ldr x16, [x28, #1328]
 st64b x8, [x16]
 add x17, x16, #64
 st64b x0, [x17]
 ld64b x0, [x16]
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, xzr, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x29, x15
 ld64b x8, [x7]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x17, x15
 ld64b x8, [x29]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 add x7, x27, x18, lsl #6
 ld64b x8, [x7]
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
 ld64b x12, [sp]
 sub x0, x4, x8
 sub x1, x5, x9
 sub x2, x6, x10
 st64b x0, [x12]
 cas x15, x13, [x12]
 cbnz x15, L_v5_hhp_x3
 stp x14, x0, [x12, #8]
L_v5_hhp_ret_x3:
 add x0, x4, x8
 add x1, x5, x9
 add x2, x6, x10
 st64b x0, [x16]
 cas x15, x13, [x16]
 cbnz x15, L_v5_hhm_x3
 stp x14, x0, [x16, #8]
L_v5_hhm_ret_x3:
 ldp x20, x21, [sp, #224]
 ldp x22, x23, [sp, #240]
 ldp x0, x1, [sp, #128]
 ldp x2, x3, [sp, #144]
 mul x16, x20, x0
 umulh x17, x20, x0
 umulh x29, x21, x0
 umulh x30, x22, x0
 umulh x8, x23, x0
 mul x12, x21, x0
 adds x17, x17, x12
 mul x12, x22, x0
 adcs x29, x29, x12
 mul x12, x23, x0
 adcs x30, x30, x12
 mul x12, x23, x1
 adcs x8, x8, x12
 adc x9, xzr, xzr
 mul x12, x20, x1
 adds x17, x17, x12
 mul x12, x21, x1
 adcs x29, x29, x12
 mul x12, x22, x1
 adcs x30, x30, x12
 umulh x12, x22, x1
 adcs x8, x8, x12
 umulh x12, x23, x1
 adc x9, x9, x12
 umulh x12, x20, x1
 adds x29, x29, x12
 umulh x12, x21, x1
 adcs x30, x30, x12
 mul x12, x22, x2
 adcs x8, x8, x12
 mul x12, x23, x2
 adcs x9, x9, x12
 adc x10, xzr, xzr
 mul x12, x20, x2
 adds x29, x29, x12
 mul x12, x21, x2
 adcs x30, x30, x12
 umulh x12, x21, x2
 adcs x8, x8, x12
 umulh x12, x22, x2
 adcs x9, x9, x12
 umulh x12, x23, x2
 adc x10, x10, x12
 umulh x12, x20, x2
 adds x30, x30, x12
 mul x12, x21, x3
 adcs x8, x8, x12
 mul x12, x22, x3
 adcs x9, x9, x12
 mul x12, x23, x3
 adcs x10, x10, x12
 adc x11, xzr, xzr
 mul x12, x20, x3
 adds x30, x30, x12
 umulh x12, x20, x3
 adcs x8, x8, x12
 umulh x12, x21, x3
 adcs x9, x9, x12
 umulh x12, x22, x3
 adcs x10, x10, x12
 umulh x12, x23, x3
 adc x11, x11, x12
 st64b x8, [x19]
 ld64b x8, [x19]
 adds x16, x16, x8
 adcs x17, x17, x9
 adcs x29, x29, x10
 adcs x30, x30, x11
 adc x18, xzr, xzr
 ld64b x0, [x12]
 adds x16, x16, x0
 adcs x17, x17, x1
 adcs x29, x29, x2
 adcs x30, x30, x3
 adc x18, x18, xzr
 ld64b x0, [x13]
 adds x8, x16, x0
 adcs x9, x17, x1
 adcs x10, x29, x2
 adcs x11, x30, x3
 adc x15, x18, xzr
 subs x0, x8, x20
 sbcs x1, x9, x21
 sbcs x2, x10, x22
 sbcs x3, x11, x23
 sbc x30, x15, xzr
L_bv5_p0_sub_ok:
 stp x0, x1, [sp, #96]
 stp x2, x3, [sp, #112]
 add x7, x27, #576
 ld64b x20, [x7]
 and x12, x9, #0xffffffff
 extr x13, x10, x9, #32
 lsr x14, x10, #32
 adds x0, x8, x11
 adc x1, x12, x15
 adds x2, x0, x13
 adc x3, x1, x14
 subs x4, x0, x13
 sbc x5, x1, x14
 adds x6, x2, x11
 adc x7, x3, x15
 adds x6, x6, x6
 adc x7, x7, x7
 subs x6, x6, x8
 sbc x7, x7, x12
 ldr x16, [x28, #1304]
 st64b x8, [x16]
 add x17, x16, #64
 st64b x0, [x17]
 ld64b x0, [x16]
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, xzr, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x29, x15
 ld64b x8, [x7]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x17, x15
 ld64b x8, [x29]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 add x7, x27, x18, lsl #6
 ld64b x8, [x7]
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
 ld64b x12, [sp]
 sub x0, x4, x8
 sub x1, x5, x9
 sub x2, x6, x10
 st64b x0, [x12]
 cas x15, x13, [x12]
 cbnz x15, L_v5_hhp_x0
 stp x14, x0, [x12, #8]
L_v5_hhp_ret_x0:
 add x0, x4, x8
 add x1, x5, x9
 add x2, x6, x10
 st64b x0, [x16]
 cas x15, x13, [x16]
 cbnz x15, L_v5_hhm_x0
 stp x14, x0, [x16, #8]
L_v5_hhm_ret_x0:
 ldp x8, x9, [sp, #96]
 ldp x10, x11, [sp, #112]
 mov x15, x30
 and x12, x9, #0xffffffff
 extr x13, x10, x9, #32
 lsr x14, x10, #32
 adds x0, x8, x11
 adc x1, x12, x15
 adds x2, x0, x13
 adc x3, x1, x14
 subs x4, x0, x13
 sbc x5, x1, x14
 adds x6, x2, x11
 adc x7, x3, x15
 adds x6, x6, x6
 adc x7, x7, x7
 subs x6, x6, x8
 sbc x7, x7, x12
 ldr x16, [x28, #1312]
 st64b x8, [x16]
 add x17, x16, #64
 st64b x0, [x17]
 ld64b x0, [x16]
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, xzr, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x29, x15
 ld64b x8, [x7]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 mov x17, x15
 ld64b x8, [x29]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 ld64b x8, [x17]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x18, x18, xzr
 add x4, x4, x12
 add x5, x5, x13
 add x6, x6, x14
 add x7, x27, x18, lsl #6
 ld64b x8, [x7]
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
 ld64b x12, [sp]
 sub x0, x4, x8
 sub x1, x5, x9
 sub x2, x6, x10
 st64b x0, [x12]
 cas x15, x13, [x12]
 cbnz x15, L_v5_hhp_x1
 stp x14, x0, [x12, #8]
L_v5_hhp_ret_x1:
 add x0, x4, x8
 add x1, x5, x9
 add x2, x6, x10
 st64b x0, [x16]
 cas x15, x13, [x16]
 cbnz x15, L_v5_hhm_x1
 stp x14, x0, [x16, #8]
L_v5_hhm_ret_x1:
 ldr x26, [sp, #352]
 sub x26, x26, #128
 str x26, [sp, #352]
 sub x27, x27, #1024
 ldr x1, [sp, #360]
 subs x1, x1, #1
 str x1, [sp, #360]
 b.ne L_bv5_y_loop
.globl L_bv5_done
L_bv5_done:
 dsb sy
 ldp x29, x30, [sp, #464]
 ldp x27, x28, [sp, #448]
 ldp x25, x26, [sp, #432]
 ldp x23, x24, [sp, #416]
 ldp x21, x22, [sp, #400]
 ldp x19, x20, [sp, #384]
 add sp, sp, #512
 ret
.globl L_v5_hh_common
L_v5_hh_common:
 lsr x11, x1, #20
 mov x15, #32
 ldadd x15, x18, [x17]
 tbz x18, #63, L_v5_cas_sink
 stp x0, x11, [x18, #0]
 stp x13, x14, [x18, #16]
 mov x15, #0
 ret
.globl L_v5_cas_sink
L_v5_cas_sink:
 str xzr, [x17]
 dsb sy
 mov x15, #0
 ret
L_v5_hhp_x0:
 str x30, [sp, #336]
 add x17, x12, #24
 bl L_v5_hh_common
 ldr x30, [sp, #336]
 b L_v5_hhp_ret_x0
L_v5_hhm_x0:
 str x30, [sp, #336]
 add x17, x16, #24
 bl L_v5_hh_common
 ldr x30, [sp, #336]
 b L_v5_hhm_ret_x0
L_v5_hhp_x1:
 add x17, x12, #24
 bl L_v5_hh_common
 b L_v5_hhp_ret_x1
L_v5_hhm_x1:
 add x17, x16, #24
 bl L_v5_hh_common
 b L_v5_hhm_ret_x1
L_v5_hhp_x2:
 str x30, [sp, #336]
 add x17, x12, #24
 bl L_v5_hh_common
 ldr x30, [sp, #336]
 b L_v5_hhp_ret_x2
L_v5_hhm_x2:
 str x30, [sp, #336]
 add x17, x16, #24
 bl L_v5_hh_common
 ldr x30, [sp, #336]
 b L_v5_hhm_ret_x2
L_v5_hhp_x3:
 add x17, x12, #24
 bl L_v5_hh_common
 b L_v5_hhp_ret_x3
L_v5_hhm_x3:
 add x17, x16, #24
 bl L_v5_hh_common
 b L_v5_hhm_ret_x3
L_v5_hhp_x4:
 str x30, [sp, #336]
 add x17, x12, #24
 bl L_v5_hh_common
 ldr x30, [sp, #336]
 b L_v5_hhp_ret_x4
L_v5_hhm_x4:
 str x30, [sp, #336]
 add x17, x16, #24
 bl L_v5_hh_common
 ldr x30, [sp, #336]
 b L_v5_hhm_ret_x4
L_v5_hhp_x5:
 add x17, x12, #24
 bl L_v5_hh_common
 b L_v5_hhp_ret_x5
L_v5_hhm_x5:
 add x17, x16, #24
 bl L_v5_hh_common
 b L_v5_hhm_ret_x5
L_v5_hhp_x6:
 str x30, [sp, #336]
 add x17, x12, #24
 bl L_v5_hh_common
 ldr x30, [sp, #336]
 b L_v5_hhp_ret_x6
L_v5_hhm_x6:
 str x30, [sp, #336]
 add x17, x16, #24
 bl L_v5_hh_common
 ldr x30, [sp, #336]
 b L_v5_hhm_ret_x6
L_v5_hhp_x7:
 add x17, x12, #24
 bl L_v5_hh_common
 b L_v5_hhp_ret_x7
L_v5_hhm_x7:
 add x17, x16, #24
 bl L_v5_hh_common
 b L_v5_hhm_ret_x7
.globl batch_y_driver_stb_v5_p256
batch_y_driver_stb_v5_p256:
 sub sp, sp, #192
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x30, [sp, #128]
 mov x19, x0
 mov x20, x1
 mov x21, x2
 mov x22, x3
 mov x23, x4
 mov x24, x5
 mov x25, x6
 mov x26, x7
 cbz x24, L_drv5_done
 mov x0, x19
 mov x1, x20
 mov x2, x22
 mov x3, x23
 mov x4, x24
 bl fwd_k8_v5_r4_cas
 add x0, sp, #64
 sub x1, x20, #256
 mov x2, x25
 bl gfp_mul_p256
 add x0, sp, #64
 add x1, sp, #64
 bl gfp_inv_p256
 add x0, sp, #64
 add x1, sp, #64
 mov x2, x26
 bl gfp_mul_p256
 add x0, sp, #96
 sub x1, x20, #224
 mov x2, x25
 bl gfp_mul_p256
 add x0, sp, #96
 add x1, sp, #96
 bl gfp_inv_p256
 add x0, sp, #96
 add x1, sp, #96
 mov x2, x26
 bl gfp_mul_p256
 sub x27, x24, #1
 mov x0, x20
 mov x1, x24
 add x2, sp, #64
 add x3, x22, x27, lsl #7
 add x4, x19, x27, lsl #10
 bl bwd_k8_v5_r4_cas
 mov x0, x21
 mov x1, x24
 add x2, sp, #96
 add x3, x23, x27, lsl #7
 add x4, x19, x27, lsl #10
 bl bwd_k8_v5_r4_cas
.globl L_drv5_done
L_drv5_done:
 ldp x27, x30, [sp, #128]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #192
 ret
