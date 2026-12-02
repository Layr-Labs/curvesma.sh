// P-256 Backward Triple Cascade + (64,96,96) Shared Passive Banks + Direct G->H CASP.
// Scalar ARMv8.7-A + FEAT_LS64 + FEAT_LSE (no SIMD/NEON/SVE).
.text
.p2align 4
.global bwd_triple_p256
.global _bwd_triple_p256
bwd_triple_p256:
_bwd_triple_p256:
 sub sp, sp, #384
 stp x19, x20, [sp, #288]
 stp x21, x22, [sp, #304]
 stp x23, x24, [sp, #320]
 stp x25, x26, [sp, #336]
 stp x27, x28, [sp, #352]
 stp x29, x30, [sp, #368]
 str x0, [sp, #224]
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
 ldr x30, [x0, #0]
 ldr x28, [x0, #8]
 ldr x23, [x0, #16]
 ldr x21, [x0, #24]
 ldp x8, x9, [x0, #32]
 ldp x10, x11, [x0, #48]
 stp x8, x9, [sp, #0]
 stp x10, x11, [sp, #16]
 ldr x12, [x0, #72]
 str x12, [sp, #232]
 ldr x22, [x0, #80]
 ldr x27, [x0, #88]
 ldr x13, [x0, #96]
 ldr x14, [x0, #104]
 stp x13, x14, [sp, #256]
 ldr x15, [x0, #112]
 str x15, [sp, #240]
 ldr x29, [x0, #120]
 sub x16, x30, #1
 orr x29, x29, x16
 ldr x17, [x0, #128]
 str x17, [sp, #248]
 lsl x24, x16, #38
 ldr x12, [x0, #64]
 cbnz x12, L_bn
L_bp:
 ld64b x4, [x28]
 sub x28, x28, #64
 stp x8, x9, [sp, #32]
 stp x10, x11, [sp, #48]
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 mul x8, x0, x4
 mul x9, x0, x5
 mul x10, x0, x6
 mul x11, x0, x7
 umulh x16, x0, x4
 umulh x17, x0, x5
 umulh x19, x0, x6
 umulh x12, x0, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adc x12, x12, xzr
 mul x16, x1, x4
 mul x17, x1, x5
 mul x19, x1, x6
 mul x20, x1, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adc x13, xzr, xzr
 umulh x16, x1, x4
 umulh x17, x1, x5
 umulh x19, x1, x6
 umulh x20, x1, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adc x13, x13, x20
 mul x16, x2, x4
 mul x17, x2, x5
 mul x19, x2, x6
 mul x20, x2, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adcs x13, x13, x20
 adc x14, xzr, xzr
 umulh x16, x2, x4
 umulh x17, x2, x5
 umulh x19, x2, x6
 umulh x20, x2, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adc x14, x14, x20
 mul x16, x3, x4
 mul x17, x3, x5
 mul x19, x3, x6
 mul x20, x3, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adcs x14, x14, x20
 adc x15, xzr, xzr
 umulh x16, x3, x4
 umulh x17, x3, x5
 umulh x19, x3, x6
 umulh x20, x3, x7
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adc x15, x15, x20
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_bn_p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_bn_p:
 ldp x4, x5, [sp, #0]
 ldp x6, x7, [sp, #16]
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 ldp x0, x1, [sp, #32]
 ldp x2, x3, [sp, #48]
 mul x8, x0, x4
 mul x9, x0, x5
 mul x10, x0, x6
 mul x11, x0, x7
 umulh x16, x0, x4
 umulh x17, x0, x5
 umulh x19, x0, x6
 umulh x12, x0, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adc x12, x12, xzr
 mul x16, x1, x4
 mul x17, x1, x5
 mul x19, x1, x6
 mul x20, x1, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adc x13, xzr, xzr
 umulh x16, x1, x4
 umulh x17, x1, x5
 umulh x19, x1, x6
 umulh x20, x1, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adc x13, x13, x20
 mul x16, x2, x4
 mul x17, x2, x5
 mul x19, x2, x6
 mul x20, x2, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adcs x13, x13, x20
 adc x14, xzr, xzr
 umulh x16, x2, x4
 umulh x17, x2, x5
 umulh x19, x2, x6
 umulh x20, x2, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adc x14, x14, x20
 mul x16, x3, x4
 mul x17, x3, x5
 mul x19, x3, x6
 mul x20, x3, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adcs x14, x14, x20
 adc x15, xzr, xzr
 umulh x16, x3, x4
 umulh x17, x3, x5
 umulh x19, x3, x6
 umulh x20, x3, x7
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adc x15, x15, x20
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_bi_p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_bi_p:
 stp x0, x1, [sp, #32]
 stp x2, x3, [sp, #48]
 ld64b x8, [x23]
 sub x23, x23, #64
 ldp x16, x17, [x21, #320]
 ldp x19, x20, [x21, #336]
 subs x4, x16, x8
 sbcs x5, x17, x9
 sbcs x6, x19, x10
 sbcs x7, x20, x11
 b.cs L_d2_p
 subs x4, x4, #1
 adcs x5, x5, x25
 adcs x6, x6, xzr
 adc x7, x7, x26
L_d2_p:
 stp x4, x5, [sp, #64]
 stp x6, x7, [sp, #80]
 subs x4, x16, x12
 sbcs x5, x17, x13
 sbcs x6, x19, x14
 sbcs x7, x20, x15
 b.cs L_d3_p
 subs x4, x4, #1
 adcs x5, x5, x25
 adcs x6, x6, xzr
 adc x7, x7, x26
L_d3_p:
 mul x8, x0, x4
 mul x9, x0, x5
 mul x10, x0, x6
 mul x11, x0, x7
 umulh x16, x0, x4
 umulh x17, x0, x5
 umulh x19, x0, x6
 umulh x12, x0, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adc x12, x12, xzr
 mul x16, x1, x4
 mul x17, x1, x5
 mul x19, x1, x6
 mul x20, x1, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adc x13, xzr, xzr
 umulh x16, x1, x4
 umulh x17, x1, x5
 umulh x19, x1, x6
 umulh x20, x1, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adc x13, x13, x20
 mul x16, x2, x4
 mul x17, x2, x5
 mul x19, x2, x6
 mul x20, x2, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adcs x13, x13, x20
 adc x14, xzr, xzr
 umulh x16, x2, x4
 umulh x17, x2, x5
 umulh x19, x2, x6
 umulh x20, x2, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adc x14, x14, x20
 mul x16, x3, x4
 mul x17, x3, x5
 mul x19, x3, x6
 mul x20, x3, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adcs x14, x14, x20
 adc x15, xzr, xzr
 umulh x16, x3, x4
 umulh x17, x3, x5
 umulh x19, x3, x6
 umulh x20, x3, x7
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adc x15, x15, x20
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_b12_p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_b12_p:
 stp x0, x1, [sp, #96]
 stp x2, x3, [sp, #112]
 ldp x4, x5, [sp, #32]
 ldp x6, x7, [sp, #48]
 stp x4, x5, [x22, #0]
 str x7, [x22, #16]
 movk x24, #0x4600, lsl #48
 bfi x24, x4, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 cset x19, cs
 movk x24, #0x4700, lsl #48
 bfi x24, x6, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 lsr x16, x6, #32
 movk x24, #0x4800, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 ldr x20, [sp, #232]
 add x16, x20, x19, lsl #6
 ld64b x8, [x16]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 b.cc L_lk_32p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_lk_32p:
 stp x0, x1, [sp, #128]
 stp x2, x3, [sp, #144]
 ldp x0, x1, [sp, #96]
 ldp x2, x3, [sp, #112]
 ldp x4, x5, [sp, #64]
 ldp x6, x7, [sp, #80]
 mul x8, x0, x4
 mul x9, x0, x5
 mul x10, x0, x6
 mul x11, x0, x7
 umulh x16, x0, x4
 umulh x17, x0, x5
 umulh x19, x0, x6
 umulh x12, x0, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adc x12, x12, xzr
 mul x16, x1, x4
 mul x17, x1, x5
 mul x19, x1, x6
 mul x20, x1, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adc x13, xzr, xzr
 umulh x16, x1, x4
 umulh x17, x1, x5
 umulh x19, x1, x6
 umulh x20, x1, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adc x13, x13, x20
 mul x16, x2, x4
 mul x17, x2, x5
 mul x19, x2, x6
 mul x20, x2, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adcs x13, x13, x20
 adc x14, xzr, xzr
 umulh x16, x2, x4
 umulh x17, x2, x5
 umulh x19, x2, x6
 umulh x20, x2, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adc x14, x14, x20
 mul x16, x3, x4
 mul x17, x3, x5
 mul x19, x3, x6
 mul x20, x3, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adcs x14, x14, x20
 adc x15, xzr, xzr
 umulh x16, x3, x4
 umulh x17, x3, x5
 umulh x19, x3, x6
 umulh x20, x3, x7
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adc x15, x15, x20
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_bi1_p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_bi1_p:
 stp x0, x1, [sp, #160]
 stp x2, x3, [sp, #176]
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x4f00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 movk x24, #0x5000, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 lsr x16, x2, #32
 movk x24, #0x5100, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 stp x4, x5, [sp, #192]
 str x6, [sp, #208]
 mul x9, x0, x1
 mul x10, x0, x2
 mul x11, x0, x3
 umulh x16, x0, x1
 umulh x17, x0, x2
 umulh x12, x0, x3
 adds x10, x10, x16
 adcs x11, x11, x17
 adc x12, x12, xzr
 mul x16, x1, x2
 mul x17, x1, x3
 mul x13, x2, x3
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, xzr
 adc x14, xzr, xzr
 umulh x16, x1, x2
 umulh x17, x1, x3
 umulh x19, x2, x3
 adds x12, x12, x16
 adcs x13, x13, x17
 adc x14, x14, x19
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
 umulh x19, x1, x1
 mul x20, x2, x2
 umulh x6, x2, x2
 mul x4, x3, x3
 umulh x5, x3, x3
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adcs x13, x13, x6
 adcs x14, x14, x4
 adc x15, x15, x5
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_sq_0p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_sq_0p:
 ldp x17, x19, [sp, #192]
 ldr x20, [sp, #208]
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5800, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 adds x17, x17, x8
 adcs x19, x19, x9
 adc x20, x20, x10
 movk x24, #0x5900, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 cset x16, cs
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 lsr x0, x2, #32
 movk x24, #0x5a00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x16, x16, xzr
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 add x3, x21, x16, lsl #6
 ldp x0, x1, [x3, #128]
 ldr x2, [x3, #144]
 ld64b x8, [x21]
 mul x3, x4, x11
 umulh x11, x4, x10
 mul x16, x4, x10
 umulh x10, x4, x9
 mul x9, x4, x9
 umulh x8, x4, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x5, x15
 umulh x15, x5, x14
 mul x16, x5, x14
 umulh x14, x5, x13
 mul x13, x5, x13
 umulh x12, x5, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 add x3, x21, #64
 ld64b x8, [x3]
 mul x3, x6, x11
 umulh x11, x6, x10
 mul x16, x6, x10
 umulh x10, x6, x9
 mul x9, x6, x9
 umulh x8, x6, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x7, x15
 umulh x15, x7, x14
 mul x16, x7, x14
 umulh x14, x7, x13
 mul x13, x7, x13
 umulh x12, x7, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 subs x4, x17, x0
 sbcs x5, x19, x1
 sbc x6, x20, x2
 adds x7, x17, x0
 adcs x8, x19, x1
 adc x9, x20, x2
 ldr x12, [sp, #240]
 mov x13, x29
 stp x6, x5, [x22, #32]
 extr x10, x5, x4, #61
 bfi x27, x10, #5, #44
 mov x0, xzr
 mov x1, xzr
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cp_0p
 str x4, [x27, #16]
L_em_0p:
 stp x9, x8, [x22, #32]
 extr x10, x8, x7, #61
 bfi x27, x10, #5, #44
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cm_0p
 str x7, [x27, #16]
L_ed_0p:
 ldp x4, x5, [sp, #96]
 ldp x6, x7, [sp, #112]
 stp x4, x5, [x22, #0]
 str x7, [x22, #16]
 movk x24, #0x4900, lsl #48
 bfi x24, x4, #6, #32
 ld64b x8, [x24]
 ldp x16, x17, [sp, #160]
 ldp x19, x20, [sp, #176]
 adds x0, x8, x16
 adcs x1, x9, x17
 adcs x2, x10, x19
 adcs x3, x11, x20
 cset x19, cs
 movk x24, #0x4a00, lsl #48
 bfi x24, x6, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 lsr x16, x6, #32
 movk x24, #0x4b00, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 ldr x20, [sp, #232]
 add x16, x20, x19, lsl #6
 ld64b x8, [x16]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 b.cc L_lk_21p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_lk_21p:
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5200, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 movk x24, #0x5300, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 lsr x16, x2, #32
 movk x24, #0x5400, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 stp x4, x5, [sp, #192]
 str x6, [sp, #208]
 mul x9, x0, x1
 mul x10, x0, x2
 mul x11, x0, x3
 umulh x16, x0, x1
 umulh x17, x0, x2
 umulh x12, x0, x3
 adds x10, x10, x16
 adcs x11, x11, x17
 adc x12, x12, xzr
 mul x16, x1, x2
 mul x17, x1, x3
 mul x13, x2, x3
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, xzr
 adc x14, xzr, xzr
 umulh x16, x1, x2
 umulh x17, x1, x3
 umulh x19, x2, x3
 adds x12, x12, x16
 adcs x13, x13, x17
 adc x14, x14, x19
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
 umulh x19, x1, x1
 mul x20, x2, x2
 umulh x6, x2, x2
 mul x4, x3, x3
 umulh x5, x3, x3
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adcs x13, x13, x6
 adcs x14, x14, x4
 adc x15, x15, x5
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_sq_1p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_sq_1p:
 ldp x17, x19, [sp, #192]
 ldr x20, [sp, #208]
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5b00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 adds x17, x17, x8
 adcs x19, x19, x9
 adc x20, x20, x10
 movk x24, #0x5c00, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 cset x16, cs
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 lsr x0, x2, #32
 movk x24, #0x5d00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x16, x16, xzr
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 add x3, x21, x16, lsl #6
 ldp x0, x1, [x3, #128]
 ldr x2, [x3, #144]
 ld64b x8, [x21]
 mul x3, x4, x11
 umulh x11, x4, x10
 mul x16, x4, x10
 umulh x10, x4, x9
 mul x9, x4, x9
 umulh x8, x4, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x5, x15
 umulh x15, x5, x14
 mul x16, x5, x14
 umulh x14, x5, x13
 mul x13, x5, x13
 umulh x12, x5, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 add x3, x21, #64
 ld64b x8, [x3]
 mul x3, x6, x11
 umulh x11, x6, x10
 mul x16, x6, x10
 umulh x10, x6, x9
 mul x9, x6, x9
 umulh x8, x6, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x7, x15
 umulh x15, x7, x14
 mul x16, x7, x14
 umulh x14, x7, x13
 mul x13, x7, x13
 umulh x12, x7, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 subs x4, x17, x0
 sbcs x5, x19, x1
 sbc x6, x20, x2
 adds x7, x17, x0
 adcs x8, x19, x1
 adc x9, x20, x2
 ldr x12, [sp, #240]
 mov x13, x29
 stp x6, x5, [x22, #32]
 extr x10, x5, x4, #61
 bfi x27, x10, #5, #44
 mov x0, xzr
 mov x1, xzr
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cp_1p
 str x4, [x27, #16]
L_em_1p:
 stp x9, x8, [x22, #32]
 extr x10, x8, x7, #61
 bfi x27, x10, #5, #44
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cm_1p
 str x7, [x27, #16]
L_ed_1p:
 ldp x4, x5, [sp, #128]
 ldp x6, x7, [sp, #144]
 stp x4, x5, [x22, #0]
 str x7, [x22, #16]
 movk x24, #0x4c00, lsl #48
 bfi x24, x4, #6, #32
 ld64b x8, [x24]
 ldp x16, x17, [sp, #160]
 ldp x19, x20, [sp, #176]
 adds x0, x8, x16
 adcs x1, x9, x17
 adcs x2, x10, x19
 adcs x3, x11, x20
 cset x19, cs
 movk x24, #0x4d00, lsl #48
 bfi x24, x6, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 lsr x16, x6, #32
 movk x24, #0x4e00, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 ldr x20, [sp, #232]
 add x16, x20, x19, lsl #6
 ld64b x8, [x16]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 b.cc L_lk_31p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_lk_31p:
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5500, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 movk x24, #0x5600, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 lsr x16, x2, #32
 movk x24, #0x5700, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 stp x4, x5, [sp, #192]
 str x6, [sp, #208]
 mul x9, x0, x1
 mul x10, x0, x2
 mul x11, x0, x3
 umulh x16, x0, x1
 umulh x17, x0, x2
 umulh x12, x0, x3
 adds x10, x10, x16
 adcs x11, x11, x17
 adc x12, x12, xzr
 mul x16, x1, x2
 mul x17, x1, x3
 mul x13, x2, x3
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, xzr
 adc x14, xzr, xzr
 umulh x16, x1, x2
 umulh x17, x1, x3
 umulh x19, x2, x3
 adds x12, x12, x16
 adcs x13, x13, x17
 adc x14, x14, x19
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
 umulh x19, x1, x1
 mul x20, x2, x2
 umulh x6, x2, x2
 mul x4, x3, x3
 umulh x5, x3, x3
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adcs x13, x13, x6
 adcs x14, x14, x4
 adc x15, x15, x5
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_sq_2p
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_sq_2p:
 ldp x17, x19, [sp, #192]
 ldr x20, [sp, #208]
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5e00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 adds x17, x17, x8
 adcs x19, x19, x9
 adc x20, x20, x10
 movk x24, #0x5f00, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 cset x16, cs
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 lsr x0, x2, #32
 movk x24, #0x6000, lsl #48
 bfi x24, x0, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x16, x16, xzr
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 add x3, x21, x16, lsl #6
 ldp x0, x1, [x3, #128]
 ldr x2, [x3, #144]
 ld64b x8, [x21]
 mul x3, x4, x11
 umulh x11, x4, x10
 mul x16, x4, x10
 umulh x10, x4, x9
 mul x9, x4, x9
 umulh x8, x4, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x5, x15
 umulh x15, x5, x14
 mul x16, x5, x14
 umulh x14, x5, x13
 mul x13, x5, x13
 umulh x12, x5, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 add x3, x21, #64
 ld64b x8, [x3]
 mul x3, x6, x11
 umulh x11, x6, x10
 mul x16, x6, x10
 umulh x10, x6, x9
 mul x9, x6, x9
 umulh x8, x6, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x7, x15
 umulh x15, x7, x14
 mul x16, x7, x14
 umulh x14, x7, x13
 mul x13, x7, x13
 umulh x12, x7, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 subs x4, x17, x0
 sbcs x5, x19, x1
 sbc x6, x20, x2
 adds x7, x17, x0
 adcs x8, x19, x1
 adc x9, x20, x2
 ldr x12, [sp, #240]
 mov x13, x29
 stp x6, x5, [x22, #32]
 extr x10, x5, x4, #61
 bfi x27, x10, #5, #44
 mov x0, xzr
 mov x1, xzr
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cp_2p
 str x4, [x27, #16]
L_em_2p:
 stp x9, x8, [x22, #32]
 extr x10, x8, x7, #61
 bfi x27, x10, #5, #44
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cm_2p
 str x7, [x27, #16]
L_ed_2p:
 ldr x16, [sp, #248]
 sub x24, x24, x16
 sub x29, x29, #1
 subs x30, x30, #1
 b.ne L_bp
 b L_bdone
L_bn:
 ld64b x4, [x28]
 sub x28, x28, #64
 stp x8, x9, [sp, #32]
 stp x10, x11, [sp, #48]
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 mul x8, x0, x4
 mul x9, x0, x5
 mul x10, x0, x6
 mul x11, x0, x7
 umulh x16, x0, x4
 umulh x17, x0, x5
 umulh x19, x0, x6
 umulh x12, x0, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adc x12, x12, xzr
 mul x16, x1, x4
 mul x17, x1, x5
 mul x19, x1, x6
 mul x20, x1, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adc x13, xzr, xzr
 umulh x16, x1, x4
 umulh x17, x1, x5
 umulh x19, x1, x6
 umulh x20, x1, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adc x13, x13, x20
 mul x16, x2, x4
 mul x17, x2, x5
 mul x19, x2, x6
 mul x20, x2, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adcs x13, x13, x20
 adc x14, xzr, xzr
 umulh x16, x2, x4
 umulh x17, x2, x5
 umulh x19, x2, x6
 umulh x20, x2, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adc x14, x14, x20
 mul x16, x3, x4
 mul x17, x3, x5
 mul x19, x3, x6
 mul x20, x3, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adcs x14, x14, x20
 adc x15, xzr, xzr
 umulh x16, x3, x4
 umulh x17, x3, x5
 umulh x19, x3, x6
 umulh x20, x3, x7
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adc x15, x15, x20
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_bn_n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_bn_n:
 ldp x4, x5, [sp, #0]
 ldp x6, x7, [sp, #16]
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 ldp x0, x1, [sp, #32]
 ldp x2, x3, [sp, #48]
 mul x8, x0, x4
 mul x9, x0, x5
 mul x10, x0, x6
 mul x11, x0, x7
 umulh x16, x0, x4
 umulh x17, x0, x5
 umulh x19, x0, x6
 umulh x12, x0, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adc x12, x12, xzr
 mul x16, x1, x4
 mul x17, x1, x5
 mul x19, x1, x6
 mul x20, x1, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adc x13, xzr, xzr
 umulh x16, x1, x4
 umulh x17, x1, x5
 umulh x19, x1, x6
 umulh x20, x1, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adc x13, x13, x20
 mul x16, x2, x4
 mul x17, x2, x5
 mul x19, x2, x6
 mul x20, x2, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adcs x13, x13, x20
 adc x14, xzr, xzr
 umulh x16, x2, x4
 umulh x17, x2, x5
 umulh x19, x2, x6
 umulh x20, x2, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adc x14, x14, x20
 mul x16, x3, x4
 mul x17, x3, x5
 mul x19, x3, x6
 mul x20, x3, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adcs x14, x14, x20
 adc x15, xzr, xzr
 umulh x16, x3, x4
 umulh x17, x3, x5
 umulh x19, x3, x6
 umulh x20, x3, x7
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adc x15, x15, x20
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_bi_n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_bi_n:
 stp x0, x1, [sp, #32]
 stp x2, x3, [sp, #48]
 ld64b x8, [x23]
 sub x23, x23, #64
 ldp x16, x17, [x21, #320]
 ldp x19, x20, [x21, #336]
 subs x4, x16, x8
 sbcs x5, x17, x9
 sbcs x6, x19, x10
 sbcs x7, x20, x11
 b.cs L_d2_n
 subs x4, x4, #1
 adcs x5, x5, x25
 adcs x6, x6, xzr
 adc x7, x7, x26
L_d2_n:
 stp x4, x5, [sp, #64]
 stp x6, x7, [sp, #80]
 subs x4, x16, x12
 sbcs x5, x17, x13
 sbcs x6, x19, x14
 sbcs x7, x20, x15
 b.cs L_d3_n
 subs x4, x4, #1
 adcs x5, x5, x25
 adcs x6, x6, xzr
 adc x7, x7, x26
L_d3_n:
 mul x8, x0, x4
 mul x9, x0, x5
 mul x10, x0, x6
 mul x11, x0, x7
 umulh x16, x0, x4
 umulh x17, x0, x5
 umulh x19, x0, x6
 umulh x12, x0, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adc x12, x12, xzr
 mul x16, x1, x4
 mul x17, x1, x5
 mul x19, x1, x6
 mul x20, x1, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adc x13, xzr, xzr
 umulh x16, x1, x4
 umulh x17, x1, x5
 umulh x19, x1, x6
 umulh x20, x1, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adc x13, x13, x20
 mul x16, x2, x4
 mul x17, x2, x5
 mul x19, x2, x6
 mul x20, x2, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adcs x13, x13, x20
 adc x14, xzr, xzr
 umulh x16, x2, x4
 umulh x17, x2, x5
 umulh x19, x2, x6
 umulh x20, x2, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adc x14, x14, x20
 mul x16, x3, x4
 mul x17, x3, x5
 mul x19, x3, x6
 mul x20, x3, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adcs x14, x14, x20
 adc x15, xzr, xzr
 umulh x16, x3, x4
 umulh x17, x3, x5
 umulh x19, x3, x6
 umulh x20, x3, x7
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adc x15, x15, x20
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_b12_n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_b12_n:
 stp x0, x1, [sp, #96]
 stp x2, x3, [sp, #112]
 ldp x4, x5, [sp, #32]
 ldp x6, x7, [sp, #48]
 stp x4, x5, [x22, #0]
 str x7, [x22, #16]
 movk x24, #0x4600, lsl #48
 bfi x24, x4, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 cset x19, cs
 movk x24, #0x4700, lsl #48
 bfi x24, x6, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 lsr x16, x6, #32
 movk x24, #0x4800, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 ldr x20, [sp, #232]
 add x16, x20, x19, lsl #6
 ld64b x8, [x16]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 b.cc L_lk_32n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_lk_32n:
 stp x0, x1, [sp, #128]
 stp x2, x3, [sp, #144]
 ldp x0, x1, [sp, #96]
 ldp x2, x3, [sp, #112]
 ldp x4, x5, [sp, #64]
 ldp x6, x7, [sp, #80]
 mul x8, x0, x4
 mul x9, x0, x5
 mul x10, x0, x6
 mul x11, x0, x7
 umulh x16, x0, x4
 umulh x17, x0, x5
 umulh x19, x0, x6
 umulh x12, x0, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adc x12, x12, xzr
 mul x16, x1, x4
 mul x17, x1, x5
 mul x19, x1, x6
 mul x20, x1, x7
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adc x13, xzr, xzr
 umulh x16, x1, x4
 umulh x17, x1, x5
 umulh x19, x1, x6
 umulh x20, x1, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adc x13, x13, x20
 mul x16, x2, x4
 mul x17, x2, x5
 mul x19, x2, x6
 mul x20, x2, x7
 adds x10, x10, x16
 adcs x11, x11, x17
 adcs x12, x12, x19
 adcs x13, x13, x20
 adc x14, xzr, xzr
 umulh x16, x2, x4
 umulh x17, x2, x5
 umulh x19, x2, x6
 umulh x20, x2, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adc x14, x14, x20
 mul x16, x3, x4
 mul x17, x3, x5
 mul x19, x3, x6
 mul x20, x3, x7
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, x19
 adcs x14, x14, x20
 adc x15, xzr, xzr
 umulh x16, x3, x4
 umulh x17, x3, x5
 umulh x19, x3, x6
 umulh x20, x3, x7
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adc x15, x15, x20
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_bi1_n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_bi1_n:
 stp x0, x1, [sp, #160]
 stp x2, x3, [sp, #176]
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x4f00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 movk x24, #0x5000, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 lsr x16, x2, #32
 movk x24, #0x5100, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 stp x4, x5, [sp, #192]
 str x6, [sp, #208]
 mul x9, x0, x1
 mul x10, x0, x2
 mul x11, x0, x3
 umulh x16, x0, x1
 umulh x17, x0, x2
 umulh x12, x0, x3
 adds x10, x10, x16
 adcs x11, x11, x17
 adc x12, x12, xzr
 mul x16, x1, x2
 mul x17, x1, x3
 mul x13, x2, x3
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, xzr
 adc x14, xzr, xzr
 umulh x16, x1, x2
 umulh x17, x1, x3
 umulh x19, x2, x3
 adds x12, x12, x16
 adcs x13, x13, x17
 adc x14, x14, x19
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
 umulh x19, x1, x1
 mul x20, x2, x2
 umulh x6, x2, x2
 mul x4, x3, x3
 umulh x5, x3, x3
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adcs x13, x13, x6
 adcs x14, x14, x4
 adc x15, x15, x5
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_sq_0n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_sq_0n:
 ldp x17, x19, [sp, #192]
 ldr x20, [sp, #208]
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5800, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 subs x17, x8, x17
 sbcs x19, x9, x19
 sbc x20, x10, x20
 movk x24, #0x5900, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 cset x16, cs
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 lsr x0, x2, #32
 movk x24, #0x5a00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x16, x16, xzr
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 add x3, x21, x16, lsl #6
 ldp x0, x1, [x3, #128]
 ldr x2, [x3, #144]
 ld64b x8, [x21]
 mul x3, x4, x11
 umulh x11, x4, x10
 mul x16, x4, x10
 umulh x10, x4, x9
 mul x9, x4, x9
 umulh x8, x4, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x5, x15
 umulh x15, x5, x14
 mul x16, x5, x14
 umulh x14, x5, x13
 mul x13, x5, x13
 umulh x12, x5, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 add x3, x21, #64
 ld64b x8, [x3]
 mul x3, x6, x11
 umulh x11, x6, x10
 mul x16, x6, x10
 umulh x10, x6, x9
 mul x9, x6, x9
 umulh x8, x6, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x7, x15
 umulh x15, x7, x14
 mul x16, x7, x14
 umulh x14, x7, x13
 mul x13, x7, x13
 umulh x12, x7, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 subs x4, x17, x0
 sbcs x5, x19, x1
 sbc x6, x20, x2
 adds x7, x17, x0
 adcs x8, x19, x1
 adc x9, x20, x2
 ldr x12, [sp, #240]
 mov x13, x29
 stp x6, x5, [x22, #32]
 extr x10, x5, x4, #61
 bfi x27, x10, #5, #44
 mov x0, xzr
 mov x1, xzr
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cp_0n
 str x4, [x27, #16]
L_em_0n:
 stp x9, x8, [x22, #32]
 extr x10, x8, x7, #61
 bfi x27, x10, #5, #44
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cm_0n
 str x7, [x27, #16]
L_ed_0n:
 ldp x4, x5, [sp, #96]
 ldp x6, x7, [sp, #112]
 stp x4, x5, [x22, #0]
 str x7, [x22, #16]
 movk x24, #0x4900, lsl #48
 bfi x24, x4, #6, #32
 ld64b x8, [x24]
 ldp x16, x17, [sp, #160]
 ldp x19, x20, [sp, #176]
 adds x0, x8, x16
 adcs x1, x9, x17
 adcs x2, x10, x19
 adcs x3, x11, x20
 cset x19, cs
 movk x24, #0x4a00, lsl #48
 bfi x24, x6, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 lsr x16, x6, #32
 movk x24, #0x4b00, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 ldr x20, [sp, #232]
 add x16, x20, x19, lsl #6
 ld64b x8, [x16]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 b.cc L_lk_21n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_lk_21n:
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5200, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 movk x24, #0x5300, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 lsr x16, x2, #32
 movk x24, #0x5400, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 stp x4, x5, [sp, #192]
 str x6, [sp, #208]
 mul x9, x0, x1
 mul x10, x0, x2
 mul x11, x0, x3
 umulh x16, x0, x1
 umulh x17, x0, x2
 umulh x12, x0, x3
 adds x10, x10, x16
 adcs x11, x11, x17
 adc x12, x12, xzr
 mul x16, x1, x2
 mul x17, x1, x3
 mul x13, x2, x3
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, xzr
 adc x14, xzr, xzr
 umulh x16, x1, x2
 umulh x17, x1, x3
 umulh x19, x2, x3
 adds x12, x12, x16
 adcs x13, x13, x17
 adc x14, x14, x19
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
 umulh x19, x1, x1
 mul x20, x2, x2
 umulh x6, x2, x2
 mul x4, x3, x3
 umulh x5, x3, x3
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adcs x13, x13, x6
 adcs x14, x14, x4
 adc x15, x15, x5
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_sq_1n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_sq_1n:
 ldp x17, x19, [sp, #192]
 ldr x20, [sp, #208]
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5b00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 subs x17, x8, x17
 sbcs x19, x9, x19
 sbc x20, x10, x20
 movk x24, #0x5c00, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 cset x16, cs
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 lsr x0, x2, #32
 movk x24, #0x5d00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x16, x16, xzr
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 add x3, x21, x16, lsl #6
 ldp x0, x1, [x3, #128]
 ldr x2, [x3, #144]
 ld64b x8, [x21]
 mul x3, x4, x11
 umulh x11, x4, x10
 mul x16, x4, x10
 umulh x10, x4, x9
 mul x9, x4, x9
 umulh x8, x4, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x5, x15
 umulh x15, x5, x14
 mul x16, x5, x14
 umulh x14, x5, x13
 mul x13, x5, x13
 umulh x12, x5, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 add x3, x21, #64
 ld64b x8, [x3]
 mul x3, x6, x11
 umulh x11, x6, x10
 mul x16, x6, x10
 umulh x10, x6, x9
 mul x9, x6, x9
 umulh x8, x6, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x7, x15
 umulh x15, x7, x14
 mul x16, x7, x14
 umulh x14, x7, x13
 mul x13, x7, x13
 umulh x12, x7, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 subs x4, x17, x0
 sbcs x5, x19, x1
 sbc x6, x20, x2
 adds x7, x17, x0
 adcs x8, x19, x1
 adc x9, x20, x2
 ldr x12, [sp, #240]
 mov x13, x29
 stp x6, x5, [x22, #32]
 extr x10, x5, x4, #61
 bfi x27, x10, #5, #44
 mov x0, xzr
 mov x1, xzr
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cp_1n
 str x4, [x27, #16]
L_em_1n:
 stp x9, x8, [x22, #32]
 extr x10, x8, x7, #61
 bfi x27, x10, #5, #44
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cm_1n
 str x7, [x27, #16]
L_ed_1n:
 ldp x4, x5, [sp, #128]
 ldp x6, x7, [sp, #144]
 stp x4, x5, [x22, #0]
 str x7, [x22, #16]
 movk x24, #0x4c00, lsl #48
 bfi x24, x4, #6, #32
 ld64b x8, [x24]
 ldp x16, x17, [sp, #160]
 ldp x19, x20, [sp, #176]
 adds x0, x8, x16
 adcs x1, x9, x17
 adcs x2, x10, x19
 adcs x3, x11, x20
 cset x19, cs
 movk x24, #0x4d00, lsl #48
 bfi x24, x6, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 lsr x16, x6, #32
 movk x24, #0x4e00, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x19, x19, xzr
 ldr x20, [sp, #232]
 add x16, x20, x19, lsl #6
 ld64b x8, [x16]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 b.cc L_lk_31n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_lk_31n:
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5500, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 movk x24, #0x5600, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 lsr x16, x2, #32
 movk x24, #0x5700, lsl #48
 bfi x24, x16, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adc x6, x6, x10
 stp x4, x5, [sp, #192]
 str x6, [sp, #208]
 mul x9, x0, x1
 mul x10, x0, x2
 mul x11, x0, x3
 umulh x16, x0, x1
 umulh x17, x0, x2
 umulh x12, x0, x3
 adds x10, x10, x16
 adcs x11, x11, x17
 adc x12, x12, xzr
 mul x16, x1, x2
 mul x17, x1, x3
 mul x13, x2, x3
 adds x11, x11, x16
 adcs x12, x12, x17
 adcs x13, x13, xzr
 adc x14, xzr, xzr
 umulh x16, x1, x2
 umulh x17, x1, x3
 umulh x19, x2, x3
 adds x12, x12, x16
 adcs x13, x13, x17
 adc x14, x14, x19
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
 umulh x19, x1, x1
 mul x20, x2, x2
 umulh x6, x2, x2
 mul x4, x3, x3
 umulh x5, x3, x3
 adds x9, x9, x16
 adcs x10, x10, x17
 adcs x11, x11, x19
 adcs x12, x12, x20
 adcs x13, x13, x6
 adcs x14, x14, x4
 adc x15, x15, x5
 adds x9, x9, x8, lsl #32
 extr x16, x9, x8, #32
 adcs x10, x10, x16
 extr x17, x10, x9, #32
 adcs x11, x11, x17
 adcs x19, x8, x9
 adcs x20, x9, x10
 adcs x0, x10, xzr
 adc x1, xzr, xzr
 subs x11, x11, x8, lsl #32
 sbcs x19, x19, x16
 sbcs x20, x20, x17
 sbcs x0, x0, xzr
 sbc x1, x1, xzr
 adds x11, x11, x8
 extr x2, x11, x10, #32
 lsr x3, x11, #32
 adcs x19, x19, x2
 adcs x20, x20, x3
 adcs x0, x0, x11
 adc x1, x1, x11
 subs x16, x0, x2
 sbc x17, x1, x3
 adds x0, x19, x12
 adcs x1, x20, x13
 adcs x2, x16, x14
 adcs x3, x17, x15
 b.cc L_sq_2n
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_sq_2n:
 ldp x17, x19, [sp, #192]
 ldr x20, [sp, #208]
 stp x0, x1, [x22, #0]
 str x3, [x22, #16]
 movk x24, #0x5e00, lsl #48
 bfi x24, x0, #6, #32
 ld64b x4, [x24]
 subs x17, x8, x17
 sbcs x19, x9, x19
 sbc x20, x10, x20
 movk x24, #0x5f00, lsl #48
 bfi x24, x2, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 cset x16, cs
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 lsr x0, x2, #32
 movk x24, #0x6000, lsl #48
 bfi x24, x0, #6, #32
 ld64b x8, [x24]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x16, x16, xzr
 adds x17, x17, x12
 adcs x19, x19, x13
 adc x20, x20, x14
 add x3, x21, x16, lsl #6
 ldp x0, x1, [x3, #128]
 ldr x2, [x3, #144]
 ld64b x8, [x21]
 mul x3, x4, x11
 umulh x11, x4, x10
 mul x16, x4, x10
 umulh x10, x4, x9
 mul x9, x4, x9
 umulh x8, x4, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x5, x15
 umulh x15, x5, x14
 mul x16, x5, x14
 umulh x14, x5, x13
 mul x13, x5, x13
 umulh x12, x5, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 add x3, x21, #64
 ld64b x8, [x3]
 mul x3, x6, x11
 umulh x11, x6, x10
 mul x16, x6, x10
 umulh x10, x6, x9
 mul x9, x6, x9
 umulh x8, x6, x8
 adds x0, x0, x8
 adcs x1, x1, x10
 adc x2, x2, x11
 adds x0, x0, x9
 adcs x1, x1, x16
 adc x2, x2, x3
 mul x3, x7, x15
 umulh x15, x7, x14
 mul x16, x7, x14
 umulh x14, x7, x13
 mul x13, x7, x13
 umulh x12, x7, x12
 adds x0, x0, x12
 adcs x1, x1, x14
 adc x2, x2, x15
 adds x0, x0, x13
 adcs x1, x1, x16
 adc x2, x2, x3
 subs x4, x17, x0
 sbcs x5, x19, x1
 sbc x6, x20, x2
 adds x7, x17, x0
 adcs x8, x19, x1
 adc x9, x20, x2
 ldr x12, [sp, #240]
 mov x13, x29
 stp x6, x5, [x22, #32]
 extr x10, x5, x4, #61
 bfi x27, x10, #5, #44
 mov x0, xzr
 mov x1, xzr
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cp_2n
 str x4, [x27, #16]
L_em_2n:
 stp x9, x8, [x22, #32]
 extr x10, x8, x7, #61
 bfi x27, x10, #5, #44
 casp x0, x1, x12, x13, [x27]
 cbnz x0, L_cm_2n
 str x7, [x27, #16]
L_ed_2n:
 ldr x16, [sp, #248]
 sub x24, x24, x16
 sub x29, x29, #1
 subs x30, x30, #1
 b.ne L_bn
 b L_bdone
L_bdone:
 ldr x12, [sp, #224]
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 stp x0, x1, [x12, #32]
 stp x2, x3, [x12, #48]
 ldp x19, x20, [sp, #288]
 ldp x21, x22, [sp, #304]
 ldp x23, x24, [sp, #320]
 ldp x25, x26, [sp, #336]
 ldp x27, x28, [sp, #352]
 ldp x29, x30, [sp, #368]
 add sp, sp, #384
 ret
L_cp_0p:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocp_0p
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x4, x10, [x14, #16]
 mov x0, xzr
 mov x1, xzr
 b L_em_0p
L_ocp_0p:
 movn x19, #31
 stadd x19, [x16]
 mov x0, xzr
 mov x1, xzr
 b L_em_0p
L_cm_0p:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocm_0p
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x7, x10, [x14, #16]
 b L_ed_0p
L_ocm_0p:
 movn x19, #31
 stadd x19, [x16]
 b L_ed_0p
L_cp_1p:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocp_1p
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x4, x10, [x14, #16]
 mov x0, xzr
 mov x1, xzr
 b L_em_1p
L_ocp_1p:
 movn x19, #31
 stadd x19, [x16]
 mov x0, xzr
 mov x1, xzr
 b L_em_1p
L_cm_1p:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocm_1p
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x7, x10, [x14, #16]
 b L_ed_1p
L_ocm_1p:
 movn x19, #31
 stadd x19, [x16]
 b L_ed_1p
L_cp_2p:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocp_2p
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x4, x10, [x14, #16]
 mov x0, xzr
 mov x1, xzr
 b L_em_2p
L_ocp_2p:
 movn x19, #31
 stadd x19, [x16]
 mov x0, xzr
 mov x1, xzr
 b L_em_2p
L_cm_2p:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocm_2p
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x7, x10, [x14, #16]
 b L_ed_2p
L_ocm_2p:
 movn x19, #31
 stadd x19, [x16]
 b L_ed_2p
L_cp_0n:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocp_0n
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x4, x10, [x14, #16]
 mov x0, xzr
 mov x1, xzr
 b L_em_0n
L_ocp_0n:
 movn x19, #31
 stadd x19, [x16]
 mov x0, xzr
 mov x1, xzr
 b L_em_0n
L_cm_0n:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocm_0n
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x7, x10, [x14, #16]
 b L_ed_0n
L_ocm_0n:
 movn x19, #31
 stadd x19, [x16]
 b L_ed_0n
L_cp_1n:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocp_1n
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x4, x10, [x14, #16]
 mov x0, xzr
 mov x1, xzr
 b L_em_1n
L_ocp_1n:
 movn x19, #31
 stadd x19, [x16]
 mov x0, xzr
 mov x1, xzr
 b L_em_1n
L_cm_1n:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocm_1n
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x7, x10, [x14, #16]
 b L_ed_1n
L_ocm_1n:
 movn x19, #31
 stadd x19, [x16]
 b L_ed_1n
L_cp_2n:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocp_2n
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x4, x10, [x14, #16]
 mov x0, xzr
 mov x1, xzr
 b L_em_2n
L_ocp_2n:
 movn x19, #31
 stadd x19, [x16]
 mov x0, xzr
 mov x1, xzr
 b L_em_2n
L_cm_2n:
 ldp x16, x17, [sp, #256]
 movz x19, #32
 ldadd x19, x14, [x16]
 cmp x14, x17
 b.hs L_ocm_2n
 stp x12, x13, [x14, #0]
 ubfx x10, x10, #0, #44
 stp x7, x10, [x14, #16]
 b L_ed_2n
L_ocm_2n:
 movn x19, #31
 stadd x19, [x16]
 b L_ed_2n
