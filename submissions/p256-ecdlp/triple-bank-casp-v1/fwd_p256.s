// P-256 Forward Triple Cascade + Field Primitives + Y-Prep Reciprocal Row Kernel.
// Scalar ARMv8.7-A + FEAT_LS64 + FEAT_LSE (no SIMD/NEON/SVE).
.text
.p2align 4
.global fwd_triple_p256
.global _fwd_triple_p256
.global gfp_mul_p256
.global gfp_sqr_p256
.global gfp_inv_p256
.global yprep_frac256_p256
.global yprep_p256
.global ychain_batch_p256
fwd_triple_p256:
_fwd_triple_p256:
 sub sp, sp, #224
 stp x19, x20, [sp, #128]
 stp x21, x22, [sp, #144]
 stp x23, x24, [sp, #160]
 stp x25, x26, [sp, #176]
 stp x27, x28, [sp, #192]
 stp x29, x30, [sp, #208]
 str x0, [sp, #112]
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
 ldr x30, [x0, #0]
 ldr x28, [x0, #8]
 ldp x8, x9, [x0, #16]
 ldp x10, x11, [x0, #32]
 stp x8, x9, [sp, #32]
 stp x10, x11, [sp, #48]
 ldp x4, x5, [x0, #48]
 ldp x6, x7, [x0, #64]
 stp x4, x5, [sp, #0]
 stp x6, x7, [sp, #16]
 ldr x19, [x0, #88]
 ldr x20, [x0, #144]
 stp x19, x20, [sp, #96]
 ldp x21, x22, [x0, #96]
 ldp x23, x24, [x0, #112]
 ldp x27, x29, [x0, #128]
L_fp:
 ldp x19, x20, [sp, #96]
 ld64b x0, [x21]
 add x21, x21, x20
 ld64b x8, [x22]
 add x22, x22, x20
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 cset x16, cs
 adds x4, x4, x12
 adcs x5, x5, x13
 adcs x6, x6, x14
 adcs x7, x7, x15
 cset x17, cs
 ld64b x8, [x23]
 add x23, x23, x20
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x16, x16, xzr
 adds x4, x4, x12
 adcs x5, x5, x13
 adcs x6, x6, x14
 adcs x7, x7, x15
 adc x17, x17, xzr
 ld64b x8, [x24]
 add x24, x24, x20
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x16, x16, xzr
 adds x4, x4, x12
 adcs x5, x5, x13
 adcs x6, x6, x14
 adcs x7, x7, x15
 adc x17, x17, xzr
 ld64b x8, [x27]
 add x27, x27, x20
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x16, x16, xzr
 adds x4, x4, x12
 adcs x5, x5, x13
 adcs x6, x6, x14
 adcs x7, x7, x15
 adc x17, x17, xzr
 ld64b x8, [x29]
 add x29, x29, x20
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x16, x16, xzr
 adds x4, x4, x12
 adcs x5, x5, x13
 adcs x6, x6, x14
 adcs x7, x7, x15
 adc x17, x17, xzr
 ldp x8, x9, [sp, #32]
 ldp x10, x11, [sp, #48]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 adc x16, x16, xzr
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 adc x17, x17, xzr
 add x20, x19, x17, lsl #6
 ld64b x8, [x20]
 adds x4, x4, x8
 adcs x5, x5, x9
 adcs x6, x6, x10
 adcs x7, x7, x11
 b.cc L_ffb
 adds x4, x4, #1
 sbcs x5, x5, x25
 sbcs x6, x6, xzr
 sbc x7, x7, x26
L_ffb:
 stp x4, x5, [sp, #64]
 stp x6, x7, [sp, #80]
 add x20, x19, x16, lsl #6
 ld64b x8, [x20]
 adds x0, x0, x8
 adcs x1, x1, x9
 adcs x2, x2, x10
 adcs x3, x3, x11
 b.cc L_ffa
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_ffa:
 ldp x4, x5, [sp, #0]
 ldp x6, x7, [sp, #16]
 st64b x0, [x28]
 add x28, x28, #64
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
 adds x4, x19, x12
 adcs x5, x20, x13
 adcs x6, x16, x14
 adcs x7, x17, x15
 b.cc L_fma
 adds x4, x4, #1
 sbcs x5, x5, x25
 sbcs x6, x6, xzr
 sbc x7, x7, x26
L_fma:
 ldp x0, x1, [sp, #64]
 ldp x2, x3, [sp, #80]
 st64b x0, [x28]
 add x28, x28, #64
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
 b.cc L_fmb
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_fmb:
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 subs x30, x30, #1
 b.ne L_fp
L_fdone:
 ldr x12, [sp, #112]
 stp x0, x1, [x12, #48]
 stp x2, x3, [x12, #64]
 orr x8, x0, x1
 orr x9, x2, x3
 orr x8, x8, x9
 cbz x8, L_fz
 add x8, x0, #1
 eor x9, x1, x25
 orr x8, x8, x9
 orr x8, x8, x2
 eor x9, x3, x26
 orr x8, x8, x9
 cbz x8, L_fz
 str xzr, [x12, #152]
 b L_fret
L_fz:
 movz x8, #1
 str x8, [x12, #152]
L_fret:
 ldp x19, x20, [sp, #128]
 ldp x21, x22, [sp, #144]
 ldp x23, x24, [sp, #160]
 ldp x25, x26, [sp, #176]
 ldp x27, x28, [sp, #192]
 ldp x29, x30, [sp, #208]
 add sp, sp, #224
 ret
gfp_mul_p256:
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
L_gm:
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
 b.cc L_gmr
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_gmr:
 ret
gfp_sqr_p256:
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
L_gs:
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
 b.cc L_gsr
 adds x0, x0, #1
 sbcs x1, x1, x25
 sbcs x2, x2, xzr
 sbc x3, x3, x26
L_gsr:
 ret
L_sn:
 sub sp, sp, #16
 str x30, [sp, #0]
L_snl:
 bl L_gs
 subs x24, x24, #1
 b.ne L_snl
 ldr x30, [sp, #0]
 add sp, sp, #16
 ret
gfp_inv_p256:
 sub sp, sp, #256
 stp x19, x20, [sp, #192]
 stp x24, x25, [sp, #208]
 stp x26, x30, [sp, #224]
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 bl L_gs
 ldp x4, x5, [sp, #0]
 ldp x6, x7, [sp, #16]
 bl L_gm
 stp x0, x1, [sp, #32]
 stp x2, x3, [sp, #48]
 movz x24, #2
 bl L_sn
 ldp x4, x5, [sp, #32]
 ldp x6, x7, [sp, #48]
 bl L_gm
 stp x0, x1, [sp, #64]
 stp x2, x3, [sp, #80]
 movz x24, #4
 bl L_sn
 ldp x4, x5, [sp, #64]
 ldp x6, x7, [sp, #80]
 bl L_gm
 stp x0, x1, [sp, #96]
 stp x2, x3, [sp, #112]
 movz x24, #8
 bl L_sn
 ldp x4, x5, [sp, #96]
 ldp x6, x7, [sp, #112]
 bl L_gm
 stp x0, x1, [sp, #128]
 stp x2, x3, [sp, #144]
 movz x24, #16
 bl L_sn
 ldp x4, x5, [sp, #128]
 ldp x6, x7, [sp, #144]
 bl L_gm
 stp x0, x1, [sp, #160]
 stp x2, x3, [sp, #176]
 movz x24, #32
 bl L_sn
 ldp x4, x5, [sp, #0]
 ldp x6, x7, [sp, #16]
 bl L_gm
 movz x24, #128
 bl L_sn
 ldp x4, x5, [sp, #160]
 ldp x6, x7, [sp, #176]
 bl L_gm
 movz x24, #32
 bl L_sn
 ldp x4, x5, [sp, #160]
 ldp x6, x7, [sp, #176]
 bl L_gm
 movz x24, #16
 bl L_sn
 ldp x4, x5, [sp, #128]
 ldp x6, x7, [sp, #144]
 bl L_gm
 movz x24, #8
 bl L_sn
 ldp x4, x5, [sp, #96]
 ldp x6, x7, [sp, #112]
 bl L_gm
 movz x24, #4
 bl L_sn
 ldp x4, x5, [sp, #64]
 ldp x6, x7, [sp, #80]
 bl L_gm
 movz x24, #2
 bl L_sn
 ldp x4, x5, [sp, #32]
 ldp x6, x7, [sp, #48]
 bl L_gm
 movz x24, #2
 bl L_sn
 ldp x4, x5, [sp, #0]
 ldp x6, x7, [sp, #16]
 bl L_gm
 ldp x19, x20, [sp, #192]
 ldp x24, x25, [sp, #208]
 ldp x26, x30, [sp, #224]
 add sp, sp, #256
 ret
yprep_frac256_p256:
 sub sp, sp, #112
 stp x19, x20, [sp, #80]
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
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
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 adds x0, x0, x12
 adcs x1, x1, x13
 adcs x2, x2, x14
 adc x3, x3, x15
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 adds x0, x0, #1
 adcs x1, x1, xzr
 adcs x2, x2, xzr
 adcs x3, x3, xzr
 b.cs L_yp_done
 adds x12, x12, #1
 adcs x13, x13, xzr
 adcs x14, x14, xzr
 adc x15, x15, xzr
 stp x12, x13, [sp, #32]
 stp x14, x15, [sp, #48]
 movz x4, #1
 movz x5, #0xffff, lsl #32
 movk x5, #0xffff, lsl #48
 movn x6, #0
 movz x7, #0xfffe
 movk x7, #0xffff, lsl #16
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
 ldp x4, x5, [sp, #32]
 ldp x6, x7, [sp, #48]
 subs xzr, x12, x4
 sbcs xzr, x13, x5
 sbcs xzr, x14, x6
 sbcs xzr, x15, x7
 b.cc L_yp_done
 ldp x19, x20, [sp, #80]
 add sp, sp, #112
 ret
L_yp_done:
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 ldp x19, x20, [sp, #80]
 add sp, sp, #112
 ret
L_canon_x0:
 adds x8, x0, #1
 sbcs x9, x1, x25
 sbcs x10, x2, xzr
 sbcs x11, x3, x26
 b.cc L_cx0_ok
 mov x0, x8
 mov x1, x9
 mov x2, x10
 mov x3, x11
L_cx0_ok:
 ret
L_dbl_p:
 adds x0, x0, x0
 adcs x1, x1, x1
 adcs x2, x2, x2
 adcs x3, x3, x3
 cset x12, cs
 adds x8, x0, #1
 sbcs x9, x1, x25
 sbcs x10, x2, xzr
 sbcs x11, x3, x26
 adc x12, x12, xzr
 cbz x12, L_dblp_ok
 mov x0, x8
 mov x1, x9
 mov x2, x10
 mov x3, x11
L_dblp_ok:
 ret
L_sub_p:
 subs x0, x0, x4
 sbcs x1, x1, x5
 sbcs x2, x2, x6
 sbcs x3, x3, x7
 b.cs L_subp_ok
 subs x0, x0, #1
 adcs x1, x1, x25
 adcs x2, x2, xzr
 adc x3, x3, x26
L_subp_ok:
 ret
yprep_p256:
 sub sp, sp, #176
 stp x19, x20, [sp, #64]
 stp x21, x22, [sp, #80]
 stp x23, x24, [sp, #96]
 stp x25, x26, [sp, #112]
 stp x27, x28, [sp, #128]
 stp x29, x30, [sp, #144]
 mov x21, x0
 mov x22, x1
 mov x23, x2
 mov x27, x3
 mov x28, x4
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
 ldp x0, x1, [x21, #0]
 ldp x2, x3, [x21, #16]
 stp x0, x1, [x22, #320]
 stp x2, x3, [x22, #336]
 bl L_gs
 bl L_canon_x0
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 ldp x4, x5, [x22, #320]
 ldp x6, x7, [x22, #336]
 bl L_gm
 bl L_canon_x0
 stp x0, x1, [x22, #352]
 stp x2, x3, [x22, #368]
 ldp x0, x1, [x22, #320]
 ldp x2, x3, [x22, #336]
 movz x4, #1
 mov x5, xzr
 mov x6, xzr
 mov x7, xzr
 bl L_gm
 bl L_canon_x0
 stp x0, x1, [x23, #0]
 str x3, [x23, #16]
 movz x8, #0x4000, lsl #48
 bfi x8, x0, #6, #32
 str x8, [x27, #0]
 movz x8, #0x4100, lsl #48
 bfi x8, x2, #6, #32
 str x8, [x27, #8]
 lsr x9, x2, #32
 movz x8, #0x4200, lsl #48
 bfi x8, x9, #6, #32
 str x8, [x27, #16]
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 movz x4, #1
 mov x5, xzr
 mov x6, xzr
 mov x7, xzr
 bl L_gm
 bl L_canon_x0
 stp x0, x1, [x23, #24]
 str x3, [x23, #40]
 movz x8, #0x4300, lsl #48
 bfi x8, x0, #6, #32
 str x8, [x27, #24]
 movz x8, #0x4400, lsl #48
 bfi x8, x2, #6, #32
 str x8, [x27, #32]
 lsr x9, x2, #32
 movz x8, #0x4500, lsl #48
 bfi x8, x9, #6, #32
 str x8, [x27, #40]
 ldp x0, x1, [x21, #32]
 ldp x2, x3, [x21, #48]
 movz x4, #1
 mov x5, xzr
 mov x6, xzr
 mov x7, xzr
 bl L_gm
 bl L_canon_x0
 bl L_dbl_p
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 mov x24, xzr
L_ypr_lp:
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 ldp x4, x5, [x28, #0]
 ldp x6, x7, [x28, #16]
 bl yprep_frac256_p256
 add x8, x22, x24, lsl #5
 stp x0, x1, [x8, #0]
 stp x2, x3, [x8, #16]
 add x24, x24, #1
 cmp x24, #4
 b.eq L_ypr_pre
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 ldp x4, x5, [x28, #32]
 ldp x6, x7, [x28, #48]
 bl L_gm
 bl L_canon_x0
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 b L_ypr_lp
L_ypr_pre:
 stp xzr, xzr, [x22, #128]
 str xzr, [x22, #144]
 ldp x0, x1, [x21, #32]
 ldp x2, x3, [x21, #48]
 bl L_dbl_p
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 ldp x4, x5, [x28, #0]
 ldp x6, x7, [x28, #16]
 bl yprep_frac256_p256
 stp x1, x2, [x22, #192]
 str x3, [x22, #208]
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 bl L_dbl_p
 ldp x4, x5, [x28, #0]
 ldp x6, x7, [x28, #16]
 bl yprep_frac256_p256
 stp x1, x2, [x22, #256]
 str x3, [x22, #272]
 ldp x19, x20, [sp, #64]
 ldp x21, x22, [sp, #80]
 ldp x23, x24, [sp, #96]
 ldp x25, x26, [sp, #112]
 ldp x27, x28, [sp, #128]
 ldp x29, x30, [sp, #144]
 add sp, sp, #176
 ret
ychain_batch_p256:
 sub sp, sp, #240
 stp x19, x20, [sp, #128]
 stp x21, x22, [sp, #144]
 stp x23, x24, [sp, #160]
 stp x25, x26, [sp, #176]
 stp x27, x28, [sp, #192]
 stp x29, x30, [sp, #208]
 str x0, [sp, #112]
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
 ldr x21, [x0, #0]
 ldr x22, [x0, #8]
 ldr x23, [x0, #16]
 ldr x24, [x0, #24]
 mov x27, xzr
L_yc_fwd:
 add x8, x22, x27, lsl #6
 add x9, x23, x27, lsl #6
 ldp x0, x1, [x8, #0]
 ldp x2, x3, [x8, #16]
 ldp x4, x5, [x9, #0]
 ldp x6, x7, [x9, #16]
 bl L_sub_p
 cbz x27, L_yc_f0
 ldp x4, x5, [sp, #0]
 ldp x6, x7, [sp, #16]
 bl L_gm
 bl L_canon_x0
L_yc_f0:
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 add x8, x24, x27, lsl #5
 stp x0, x1, [x8, #0]
 stp x2, x3, [x8, #16]
 add x27, x27, #1
 cmp x27, x21
 b.lo L_yc_fwd
 orr x8, x0, x1
 orr x9, x2, x3
 orr x8, x8, x9
 cbz x8, L_yc_zero
 bl gfp_inv_p256
 bl L_canon_x0
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 sub x27, x21, #1
L_yc_bwd:
 add x28, x22, x27, lsl #6
 add x29, x23, x27, lsl #6
 cbz x27, L_yc_b0
 sub x8, x27, #1
 add x8, x24, x8, lsl #5
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 ldp x4, x5, [x8, #0]
 ldp x6, x7, [x8, #16]
 bl L_gm
 bl L_canon_x0
 stp x0, x1, [sp, #32]
 stp x2, x3, [sp, #48]
 ldp x0, x1, [x28, #0]
 ldp x2, x3, [x28, #16]
 ldp x4, x5, [x29, #0]
 ldp x6, x7, [x29, #16]
 bl L_sub_p
 ldp x4, x5, [sp, #0]
 ldp x6, x7, [sp, #16]
 bl L_gm
 bl L_canon_x0
 stp x0, x1, [sp, #0]
 stp x2, x3, [sp, #16]
 b L_yc_add
L_yc_b0:
 ldp x0, x1, [sp, #0]
 ldp x2, x3, [sp, #16]
 stp x0, x1, [sp, #32]
 stp x2, x3, [sp, #48]
L_yc_add:
 ldp x0, x1, [x28, #32]
 ldp x2, x3, [x28, #48]
 ldp x4, x5, [x29, #32]
 ldp x6, x7, [x29, #48]
 bl L_sub_p
 ldp x4, x5, [sp, #32]
 ldp x6, x7, [sp, #48]
 bl L_gm
 bl L_canon_x0
 stp x0, x1, [sp, #64]
 stp x2, x3, [sp, #80]
 bl L_gs
 bl L_canon_x0
 ldp x4, x5, [x28, #0]
 ldp x6, x7, [x28, #16]
 bl L_sub_p
 ldp x4, x5, [x29, #0]
 ldp x6, x7, [x29, #16]
 bl L_sub_p
 stp x0, x1, [sp, #32]
 stp x2, x3, [sp, #48]
 mov x4, x0
 mov x5, x1
 mov x6, x2
 mov x7, x3
 ldp x0, x1, [x28, #0]
 ldp x2, x3, [x28, #16]
 bl L_sub_p
 ldp x4, x5, [sp, #64]
 ldp x6, x7, [sp, #80]
 bl L_gm
 bl L_canon_x0
 ldp x4, x5, [x28, #32]
 ldp x6, x7, [x28, #48]
 bl L_sub_p
 stp x0, x1, [x28, #32]
 stp x2, x3, [x28, #48]
 ldp x0, x1, [sp, #32]
 ldp x2, x3, [sp, #48]
 stp x0, x1, [x28, #0]
 stp x2, x3, [x28, #16]
 cbz x27, L_yc_ok
 sub x27, x27, #1
 b L_yc_bwd
L_yc_ok:
 ldr x8, [sp, #112]
 str xzr, [x8, #32]
 b L_yc_ret
L_yc_zero:
 ldr x8, [sp, #112]
 movz x9, #1
 str x9, [x8, #32]
L_yc_ret:
 ldp x19, x20, [sp, #128]
 ldp x21, x22, [sp, #144]
 ldp x23, x24, [sp, #160]
 ldp x25, x26, [sp, #176]
 ldp x27, x28, [sp, #192]
 ldp x29, x30, [sp, #208]
 add sp, sp, #240
 ret
