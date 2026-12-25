.text
.p2align 2
.globl tbld_u_p256
tbld_u_p256:
 stp x19, x20, [sp, #-64]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 mov x19, x4
 ldp x8, x9, [x2, #0]
 ldp x10, x11, [x2, #16]
 mov x12, #0
 mov x13, #0
 mov x14, #0
 mov x15, #0
 ldp x4, x5, [x1, #0]
 ldp x6, x7, [x1, #16]
 orr x23, xzr, #0xFFFFFFFF
 orr x24, xzr, #0xFFFFFFFF00000001
 lsl x16, x4, #6
 extr x17, x5, x4, #58
 extr x20, x6, x5, #58
 extr x21, x7, x6, #58
 lsr x2, x7, #58
 cbz x2, L_tu_d64_ok
 movn x16, #0
 movn x17, #0
 movn x20, #0
 movn x21, #0
L_tu_d64_ok:
 lsr x1, x3, #6
 and x2, x3, #63
 cbz x1, L_tu_tail_chk
L_tu_loop:
 subs xzr, x8, x16
 sbcs xzr, x9, x17
 sbcs xzr, x10, x20
 sbcs xzr, x11, x21
 b.lo L_tu_slow64
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbc x11, x11, x7
L_tu_next:
 subs x1, x1, #1
 b.ne L_tu_loop
L_tu_tail_chk:
 cbz x2, L_tu_done
L_tu_tail:
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbcs x11, x11, x7
 b.cs L_tu_tok
 subs x8, x8, #1
 adcs x9, x9, x23
 adcs x10, x10, xzr
 adc x11, x11, x24
L_tu_tok:
 subs x2, x2, #1
 b.ne L_tu_tail
L_tu_done:
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #64
 ret
L_tu_slow64:
 mov x22, #64
L_tu_s64_iter:
 st64b x8, [x0]
 add x0, x0, x19
 subs x8, x8, x4
 sbcs x9, x9, x5
 sbcs x10, x10, x6
 sbcs x11, x11, x7
 b.cs L_tu_s64_ok
 subs x8, x8, #1
 adcs x9, x9, x23
 adcs x10, x10, xzr
 adc x11, x11, x24
L_tu_s64_ok:
 subs x22, x22, #1
 b.ne L_tu_s64_iter
 b L_tu_next
.globl tbld_u_dual_p256
tbld_u_dual_p256:
 stp x19, x20, [sp, #-64]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 str x25, [sp, #48]
 mov x23, x6
 ldp x8, x9, [x2, #0]
 ldp x10, x11, [x2, #16]
 ldp x12, x13, [x4, #0]
 ldp x14, x15, [x4, #16]
 ldp x19, x20, [x3, #0]
 ldp x21, x22, [x3, #16]
 ldp x4, x6, [x1, #0]
 ldp x7, x16, [x1, #16]
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 cbz x5, L_tud_done
L_tud_loop:
 st64b x8, [x0]
 add x0, x0, x23
 subs x8, x8, x4
 sbcs x9, x9, x6
 sbcs x10, x10, x7
 sbcs x11, x11, x16
 b.cs L_tud_a_ok
 subs x8, x8, #1
 adcs x9, x9, x24
 adcs x10, x10, xzr
 adc x11, x11, x25
L_tud_a_ok:
 subs x12, x12, x19
 sbcs x13, x13, x20
 sbcs x14, x14, x21
 sbcs x15, x15, x22
 b.cs L_tud_b_ok
 subs x12, x12, #1
 adcs x13, x13, x24
 adcs x14, x14, xzr
 adc x15, x15, x25
L_tud_b_ok:
 subs x5, x5, #1
 b.ne L_tud_loop
L_tud_done:
 ldr x25, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #64
 ret
.globl tbld_c1_p256
tbld_c1_p256:
 stp x19, x20, [sp, #-64]!
 mov x19, x4
 ldp x16, x8, [x2, #0]
 ldp x9, x10, [x2, #16]
 mov x11, x5
 mov x12, #0
 mov x13, #0
 mov x14, #0
 mov x15, #0
 ldp x4, x5, [x1, #0]
 ldp x6, x7, [x1, #16]
 cbz x3, L_tc1_done
L_tc1_loop:
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 st64b x8, [x0]
 add x0, x0, x19
 adds x16, x16, x4
 adcs x8, x8, x5
 adcs x9, x9, x6
 adc x10, x10, x7
 subs x3, x3, #32
 b.ne L_tc1_loop
L_tc1_done:
 ldp x19, x20, [sp], #64
 ret
.globl tbld_comb_p256
tbld_comb_p256:
 stp x19, x20, [sp, #-128]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 mov x26, x6
 ldp x8, x9, [x2, #0]
 ldp x10, x11, [x2, #16]
 ldp x23, x12, [x4, #0]
 ldp x13, x14, [x4, #16]
 mov x15, x7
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
 ldp x19, x20, [sp], #128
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
.globl tbld_c1_modp_p256
tbld_c1_modp_p256:
 stp x19, x20, [sp, #-128]!
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 mov x26, x6
 mov x11, x7
 ldp x12, x13, [x2, #0]
 ldp x14, x15, [x2, #16]
 ldp x23, x8, [x4, #0]
 ldp x9, x10, [x4, #16]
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
 cbz x3, L_tcm_d64_ok
 movn x16, #0
 movn x17, #0
 movn x27, #0
 movn x28, #0
L_tcm_d64_ok:
 lsr x1, x2, #6
 and x2, x2, #63
 cbz x1, L_tcm_tail_chk
L_tcm_loop:
 subs xzr, x12, x16
 sbcs xzr, x13, x17
 sbcs xzr, x14, x27
 sbcs xzr, x15, x28
 b.lo L_tcm_slow64
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbc x15, x15, x7
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
L_tcm_next:
 subs x1, x1, #1
 b.ne L_tcm_loop
L_tcm_tail_chk:
 cbz x2, L_tcm_done
L_tcm_tail:
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbcs x15, x15, x7
 b.cs L_tcm_tail_ok
 subs x12, x12, #1
 adcs x13, x13, x24
 adcs x14, x14, xzr
 adc x15, x15, x25
L_tcm_tail_ok:
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 subs x2, x2, #1
 b.ne L_tcm_tail
L_tcm_done:
 ldp x27, x28, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp], #128
 ret
L_tcm_slow64:
 mov x3, #64
L_tcm_s64_iter:
 st64b x8, [x0]
 add x0, x0, x26
 subs x12, x12, x4
 sbcs x13, x13, x5
 sbcs x14, x14, x6
 sbcs x15, x15, x7
 b.cs L_tcm_s64_ok
 subs x12, x12, #1
 adcs x13, x13, x24
 adcs x14, x14, xzr
 adc x15, x15, x25
L_tcm_s64_ok:
 adds x23, x23, x19
 adcs x8, x8, x20
 adcs x9, x9, x21
 adc x10, x10, x22
 subs x3, x3, #1
 b.ne L_tcm_s64_iter
 b L_tcm_next
.globl batch_y_driver_octad_p256
batch_y_driver_octad_p256:
 sub sp, sp, #256
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x30, [sp, #64]
 mov x25, x1
 ldp x19, x20, [x0, #0]
 ldp x21, x22, [x0, #16]
 ldp x26, x24, [x0, #32]
 mov x0, x19
 mov x1, x20
 mov x2, x21
 mov x3, x22
 mov x4, x25
 cbnz x24, L_byd_fwd_neg
 bl fwd_octad_pos_p256
 b L_byd_fwd_done
L_byd_fwd_neg:
 bl fwd_octad_neg_p256
L_byd_fwd_done:
 add x0, sp, #96
 mov x1, x22
 add x2, x22, #32
 bl gfp_mul_p256
 add x0, sp, #128
 add x1, sp, #96
 bl gfp_inv_p256
 add x0, sp, #160
 add x1, sp, #128
 add x2, x22, #32
 bl gfp_mul_p256
 add x0, sp, #192
 add x1, sp, #128
 mov x2, x22
 bl gfp_mul_p256
 ldr x27, [x26, #24]
 mov x0, x27
 add x1, sp, #160
 add x2, x20, #2944
 bl gfp_mul_p256
 add x0, x27, #32
 add x1, sp, #192
 add x2, x20, #2976
 bl gfp_mul_p256
 sub x23, x25, #1
 add x19, x19, x23, lsl #9
 add x19, x19, x23, lsl #6
 add x21, x21, x23, lsl #7
 add x21, x21, x23, lsl #6
 str x19, [x26, #0]
 str x21, [x26, #16]
 mov x0, x26
 mov x1, x25
 bl bwd_octad_p256
 ldp x27, x30, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #256
 ret
.globl tbld_toom6_p256
tbld_toom6_p256:
 sub sp, sp, #128
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 stp x29, x30, [sp, #80]
 mov x28, x0
 mov x27, x1
 mov x30, x2
 mov x29, x3
 ldp x0, x1, [x27, #0]
 ldp x2, x3, [x27, #16]
 ldp x10, x11, [x27, #32]
 ldp x12, x13, [x27, #48]
 ldp x8, x9, [x27, #96]
 ldp x4, x5, [x27, #112]
 ldr x6, [x27, #128]
 ldr x7, [x27, #224]
 ldp x14, x15, [x27, #136]
 ldp x16, x17, [x27, #152]
 ldr x19, [x27, #168]
 orr x20, xzr, #0xFFFFFFFF
 orr x21, xzr, #0xFFFFFFFF00000001
 cbz x30, L_tt6_done
 lsr x26, x30, #3
 and x30, x30, #7
 cbz x26, L_tt6_tail_chk
 str x30, [sp, #96]
 mov x30, x26
L_tt6_loop:
 st64b x0, [x28]
 add x28, x28, x29
 subs x0, x0, x10
 sbcs x1, x1, x11
 sbcs x2, x2, x12
 sbcs x3, x3, x13
 b.cs L_tt6_uok_u0
 subs x0, x0, #1
 adcs x1, x1, x20
 adcs x2, x2, xzr
 adc x3, x3, x21
L_tt6_uok_u0:
 ldp x22, x23, [x27, #64]
 ldp x24, x25, [x27, #80]
 subs x10, x10, x22
 sbcs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 b.cs L_tt6_dok_u0
 subs x10, x10, #1
 adcs x11, x11, x20
 adcs x12, x12, xzr
 adc x13, x13, x21
L_tt6_dok_u0:
 adds x8, x8, x14
 adcs x9, x9, x15
 adcs x4, x4, x16
 adcs x5, x5, x17
 adc x6, x6, x19
 ldp x22, x23, [x27, #176]
 ldp x24, x25, [x27, #192]
 ldr x26, [x27, #208]
 adds x14, x14, x22
 adcs x15, x15, x23
 adcs x16, x16, x24
 adcs x17, x17, x25
 adc x19, x19, x26
 st64b x0, [x28]
 add x28, x28, x29
 subs x0, x0, x10
 sbcs x1, x1, x11
 sbcs x2, x2, x12
 sbcs x3, x3, x13
 b.cs L_tt6_uok_u1
 subs x0, x0, #1
 adcs x1, x1, x20
 adcs x2, x2, xzr
 adc x3, x3, x21
L_tt6_uok_u1:
 ldp x22, x23, [x27, #64]
 ldp x24, x25, [x27, #80]
 subs x10, x10, x22
 sbcs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 b.cs L_tt6_dok_u1
 subs x10, x10, #1
 adcs x11, x11, x20
 adcs x12, x12, xzr
 adc x13, x13, x21
L_tt6_dok_u1:
 adds x8, x8, x14
 adcs x9, x9, x15
 adcs x4, x4, x16
 adcs x5, x5, x17
 adc x6, x6, x19
 ldp x22, x23, [x27, #176]
 ldp x24, x25, [x27, #192]
 ldr x26, [x27, #208]
 adds x14, x14, x22
 adcs x15, x15, x23
 adcs x16, x16, x24
 adcs x17, x17, x25
 adc x19, x19, x26
 st64b x0, [x28]
 add x28, x28, x29
 subs x0, x0, x10
 sbcs x1, x1, x11
 sbcs x2, x2, x12
 sbcs x3, x3, x13
 b.cs L_tt6_uok_u2
 subs x0, x0, #1
 adcs x1, x1, x20
 adcs x2, x2, xzr
 adc x3, x3, x21
L_tt6_uok_u2:
 ldp x22, x23, [x27, #64]
 ldp x24, x25, [x27, #80]
 subs x10, x10, x22
 sbcs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 b.cs L_tt6_dok_u2
 subs x10, x10, #1
 adcs x11, x11, x20
 adcs x12, x12, xzr
 adc x13, x13, x21
L_tt6_dok_u2:
 adds x8, x8, x14
 adcs x9, x9, x15
 adcs x4, x4, x16
 adcs x5, x5, x17
 adc x6, x6, x19
 ldp x22, x23, [x27, #176]
 ldp x24, x25, [x27, #192]
 ldr x26, [x27, #208]
 adds x14, x14, x22
 adcs x15, x15, x23
 adcs x16, x16, x24
 adcs x17, x17, x25
 adc x19, x19, x26
 st64b x0, [x28]
 add x28, x28, x29
 subs x0, x0, x10
 sbcs x1, x1, x11
 sbcs x2, x2, x12
 sbcs x3, x3, x13
 b.cs L_tt6_uok_u3
 subs x0, x0, #1
 adcs x1, x1, x20
 adcs x2, x2, xzr
 adc x3, x3, x21
L_tt6_uok_u3:
 ldp x22, x23, [x27, #64]
 ldp x24, x25, [x27, #80]
 subs x10, x10, x22
 sbcs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 b.cs L_tt6_dok_u3
 subs x10, x10, #1
 adcs x11, x11, x20
 adcs x12, x12, xzr
 adc x13, x13, x21
L_tt6_dok_u3:
 adds x8, x8, x14
 adcs x9, x9, x15
 adcs x4, x4, x16
 adcs x5, x5, x17
 adc x6, x6, x19
 ldp x22, x23, [x27, #176]
 ldp x24, x25, [x27, #192]
 ldr x26, [x27, #208]
 adds x14, x14, x22
 adcs x15, x15, x23
 adcs x16, x16, x24
 adcs x17, x17, x25
 adc x19, x19, x26
 st64b x0, [x28]
 add x28, x28, x29
 subs x0, x0, x10
 sbcs x1, x1, x11
 sbcs x2, x2, x12
 sbcs x3, x3, x13
 b.cs L_tt6_uok_u4
 subs x0, x0, #1
 adcs x1, x1, x20
 adcs x2, x2, xzr
 adc x3, x3, x21
L_tt6_uok_u4:
 ldp x22, x23, [x27, #64]
 ldp x24, x25, [x27, #80]
 subs x10, x10, x22
 sbcs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 b.cs L_tt6_dok_u4
 subs x10, x10, #1
 adcs x11, x11, x20
 adcs x12, x12, xzr
 adc x13, x13, x21
L_tt6_dok_u4:
 adds x8, x8, x14
 adcs x9, x9, x15
 adcs x4, x4, x16
 adcs x5, x5, x17
 adc x6, x6, x19
 ldp x22, x23, [x27, #176]
 ldp x24, x25, [x27, #192]
 ldr x26, [x27, #208]
 adds x14, x14, x22
 adcs x15, x15, x23
 adcs x16, x16, x24
 adcs x17, x17, x25
 adc x19, x19, x26
 st64b x0, [x28]
 add x28, x28, x29
 subs x0, x0, x10
 sbcs x1, x1, x11
 sbcs x2, x2, x12
 sbcs x3, x3, x13
 b.cs L_tt6_uok_u5
 subs x0, x0, #1
 adcs x1, x1, x20
 adcs x2, x2, xzr
 adc x3, x3, x21
L_tt6_uok_u5:
 ldp x22, x23, [x27, #64]
 ldp x24, x25, [x27, #80]
 subs x10, x10, x22
 sbcs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 b.cs L_tt6_dok_u5
 subs x10, x10, #1
 adcs x11, x11, x20
 adcs x12, x12, xzr
 adc x13, x13, x21
L_tt6_dok_u5:
 adds x8, x8, x14
 adcs x9, x9, x15
 adcs x4, x4, x16
 adcs x5, x5, x17
 adc x6, x6, x19
 ldp x22, x23, [x27, #176]
 ldp x24, x25, [x27, #192]
 ldr x26, [x27, #208]
 adds x14, x14, x22
 adcs x15, x15, x23
 adcs x16, x16, x24
 adcs x17, x17, x25
 adc x19, x19, x26
 st64b x0, [x28]
 add x28, x28, x29
 subs x0, x0, x10
 sbcs x1, x1, x11
 sbcs x2, x2, x12
 sbcs x3, x3, x13
 b.cs L_tt6_uok_u6
 subs x0, x0, #1
 adcs x1, x1, x20
 adcs x2, x2, xzr
 adc x3, x3, x21
L_tt6_uok_u6:
 ldp x22, x23, [x27, #64]
 ldp x24, x25, [x27, #80]
 subs x10, x10, x22
 sbcs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 b.cs L_tt6_dok_u6
 subs x10, x10, #1
 adcs x11, x11, x20
 adcs x12, x12, xzr
 adc x13, x13, x21
L_tt6_dok_u6:
 adds x8, x8, x14
 adcs x9, x9, x15
 adcs x4, x4, x16
 adcs x5, x5, x17
 adc x6, x6, x19
 ldp x22, x23, [x27, #176]
 ldp x24, x25, [x27, #192]
 ldr x26, [x27, #208]
 adds x14, x14, x22
 adcs x15, x15, x23
 adcs x16, x16, x24
 adcs x17, x17, x25
 adc x19, x19, x26
 st64b x0, [x28]
 add x28, x28, x29
 subs x0, x0, x10
 sbcs x1, x1, x11
 sbcs x2, x2, x12
 sbcs x3, x3, x13
 b.cs L_tt6_uok_u7
 subs x0, x0, #1
 adcs x1, x1, x20
 adcs x2, x2, xzr
 adc x3, x3, x21
L_tt6_uok_u7:
 ldp x22, x23, [x27, #64]
 ldp x24, x25, [x27, #80]
 subs x10, x10, x22
 sbcs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 b.cs L_tt6_dok_u7
 subs x10, x10, #1
 adcs x11, x11, x20
 adcs x12, x12, xzr
 adc x13, x13, x21
L_tt6_dok_u7:
 adds x8, x8, x14
 adcs x9, x9, x15
 adcs x4, x4, x16
 adcs x5, x5, x17
 adc x6, x6, x19
 ldp x22, x23, [x27, #176]
 ldp x24, x25, [x27, #192]
 ldr x26, [x27, #208]
 adds x14, x14, x22
 adcs x15, x15, x23
 adcs x16, x16, x24
 adcs x17, x17, x25
 adc x19, x19, x26
 subs x30, x30, #1
 b.ne L_tt6_loop
 ldr x30, [sp, #96]
L_tt6_tail_chk:
 cbz x30, L_tt6_done
L_tt6_tail:
 st64b x0, [x28]
 add x28, x28, x29
 subs x0, x0, x10
 sbcs x1, x1, x11
 sbcs x2, x2, x12
 sbcs x3, x3, x13
 b.cs L_tt6_uok_t
 subs x0, x0, #1
 adcs x1, x1, x20
 adcs x2, x2, xzr
 adc x3, x3, x21
L_tt6_uok_t:
 ldp x22, x23, [x27, #64]
 ldp x24, x25, [x27, #80]
 subs x10, x10, x22
 sbcs x11, x11, x23
 sbcs x12, x12, x24
 sbcs x13, x13, x25
 b.cs L_tt6_dok_t
 subs x10, x10, #1
 adcs x11, x11, x20
 adcs x12, x12, xzr
 adc x13, x13, x21
L_tt6_dok_t:
 adds x8, x8, x14
 adcs x9, x9, x15
 adcs x4, x4, x16
 adcs x5, x5, x17
 adc x6, x6, x19
 ldp x22, x23, [x27, #176]
 ldp x24, x25, [x27, #192]
 ldr x26, [x27, #208]
 adds x14, x14, x22
 adcs x15, x15, x23
 adcs x16, x16, x24
 adcs x17, x17, x25
 adc x19, x19, x26
 subs x30, x30, #1
 b.ne L_tt6_tail
L_tt6_done:
 stp x0, x1, [x27, #0]
 stp x2, x3, [x27, #16]
 stp x10, x11, [x27, #32]
 stp x12, x13, [x27, #48]
 stp x8, x9, [x27, #96]
 stp x4, x5, [x27, #112]
 str x6, [x27, #128]
 stp x14, x15, [x27, #136]
 stp x16, x17, [x27, #152]
 str x19, [x27, #168]
 ldp x29, x30, [sp, #80]
 ldp x27, x28, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #128
 ret
