.text
.arch armv8.7-a+ls64
// production x18-free KCM17/WSD17 W48 entrypoints
.global wsd16_kummer_w48
.type wsd16_kummer_w48, %function
wsd16_kummer_w48:
    mov x9, sp
    sub sp, sp, #3072
    mov x10, sp
    and x10, x10, #-64
    mov sp, x10
    str x9, [sp, #96]
    stp x19, x20, [sp, #0]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    mov x20, x0
    mov x29, x1
    mov x21, x2
    adr x23, .Lk16_qtab
    add x1, x29, #0
    add x2, x29, #48
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lwsd16_kummer_w48_xp0_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lwsd16_kummer_w48_xp0_1:
    add x0, sp, #128
    st64b x4, [x0]
    add x1, x29, #96
    add x2, x29, #144
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lwsd16_kummer_w48_xp1_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lwsd16_kummer_w48_xp1_1:
    add x0, sp, #192
    st64b x4, [x0]
    add x1, x29, #192
    add x2, x29, #240
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lwsd16_kummer_w48_xp2_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lwsd16_kummer_w48_xp2_1:
    add x0, sp, #256
    st64b x4, [x0]
    add x1, x29, #288
    add x2, x29, #336
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lwsd16_kummer_w48_xp3_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lwsd16_kummer_w48_xp3_1:
    add x0, sp, #320
    st64b x4, [x0]
    add x1, x29, #384
    add x2, x29, #432
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lwsd16_kummer_w48_xp4_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lwsd16_kummer_w48_xp4_1:
    add x0, sp, #384
    st64b x4, [x0]
    add x1, x29, #480
    add x2, x29, #528
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lwsd16_kummer_w48_xp5_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lwsd16_kummer_w48_xp5_1:
    add x0, sp, #448
    st64b x4, [x0]
    add x1, x29, #48
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #512
    st64b x4, [x0]
    add x1, x29, #144
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #576
    st64b x4, [x0]
    add x1, x29, #240
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #640
    st64b x4, [x0]
    add x1, x29, #336
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #704
    st64b x4, [x0]
    add x1, x29, #432
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #768
    st64b x4, [x0]
    add x1, x29, #528
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #832
    st64b x4, [x0]
    adr x0, .Ll8_wsd_cbytes_43
    ldr x0, [x0]
    add x27, x21, x0
    add x28, x27, x0
    adr x3, .Ll8_wsd_stride_43
    ldr x3, [x3]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #384
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #640
    ld64b x10, [x1]
    lsl x17, x10, #1
    subs x4, x4, x17
    extr x17, x11, x10, #63
    sbcs x5, x5, x17
    extr x17, x12, x11, #63
    sbcs x6, x6, x17
    extr x17, x13, x12, #63
    sbcs x7, x7, x17
    extr x17, x14, x13, #63
    sbcs x8, x8, x17
    extr x17, x15, x14, #63
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_fm0_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_fm0_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_fm0_1_keep:
    mov x22, x4
    mov x24, x5
    mov x25, x6
    mov x26, x7
    mov x29, x8
    mov x30, x9
    mov x2, x21
    ubfx x11, x22, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x4, [x11]
    add x2, x2, x3
    extr x11, x24, x22, #43
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x25, x24, #22
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x25, #1, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x26, x25, #44
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x29, x26, #23
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x29, #2, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x30, x29, #45
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x30, #24, #40
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    mov x10, x19
    add x0, sp, #1280
    st64b x4, [x0]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #256
    ld64b x10, [x1]
    lsl x17, x10, #1
    adds x4, x4, x17
    extr x17, x11, x10, #63
    adcs x5, x5, x17
    extr x17, x12, x11, #63
    adcs x6, x6, x17
    extr x17, x13, x12, #63
    adcs x7, x7, x17
    extr x17, x14, x13, #63
    adcs x8, x8, x17
    extr x17, x15, x14, #63
    adcs x9, x9, x17
    adc x19, x19, xzr
    add x1, sp, #384
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #640
    ld64b x10, [x1]
    lsl x17, x10, #1
    adds x4, x4, x17
    extr x17, x11, x10, #63
    adcs x5, x5, x17
    extr x17, x12, x11, #63
    adcs x6, x6, x17
    extr x17, x13, x12, #63
    adcs x7, x7, x17
    extr x17, x14, x13, #63
    adcs x8, x8, x17
    extr x17, x15, x14, #63
    adcs x9, x9, x17
    adc x19, x19, xzr
    add x1, sp, #768
    ld64b x10, [x1]
    lsl x17, x10, #1
    adds x4, x4, x17
    extr x17, x11, x10, #63
    adcs x5, x5, x17
    extr x17, x12, x11, #63
    adcs x6, x6, x17
    extr x17, x13, x12, #63
    adcs x7, x7, x17
    extr x17, x14, x13, #63
    adcs x8, x8, x17
    extr x17, x15, x14, #63
    adcs x9, x9, x17
    adc x19, x19, xzr
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_fm1_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_fm1_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_fm1_1_keep:
    mov x22, x4
    mov x24, x5
    mov x25, x6
    mov x26, x7
    mov x29, x8
    mov x30, x9
    mov x2, x21
    ubfx x11, x22, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x4, [x11]
    add x2, x2, x3
    extr x11, x24, x22, #43
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x25, x24, #22
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x25, #1, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x26, x25, #44
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x29, x26, #23
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x29, #2, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x30, x29, #45
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x30, #24, #40
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    mov x10, x19
    add x0, sp, #1344
    st64b x4, [x0]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #448
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #576
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #832
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_fm2_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_fm2_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_fm2_1_keep:
    mov x22, x4
    mov x24, x5
    mov x25, x6
    mov x26, x7
    mov x29, x8
    mov x30, x9
    mov x2, x21
    ubfx x11, x22, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x4, [x11]
    add x2, x2, x3
    extr x11, x24, x22, #43
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x25, x24, #22
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x25, #1, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x26, x25, #44
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x29, x26, #23
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x29, #2, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x30, x29, #45
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x30, #24, #40
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    mov x10, x19
    add x0, sp, #1408
    st64b x4, [x0]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #192
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #448
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #576
    ld64b x10, [x1]
    lsl x17, x10, #1
    adds x4, x4, x17
    extr x17, x11, x10, #63
    adcs x5, x5, x17
    extr x17, x12, x11, #63
    adcs x6, x6, x17
    extr x17, x13, x12, #63
    adcs x7, x7, x17
    extr x17, x14, x13, #63
    adcs x8, x8, x17
    extr x17, x15, x14, #63
    adcs x9, x9, x17
    adc x19, x19, xzr
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_fm3_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_fm3_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_fm3_1_keep:
    mov x22, x4
    mov x24, x5
    mov x25, x6
    mov x26, x7
    mov x29, x8
    mov x30, x9
    mov x2, x27
    ubfx x11, x22, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x4, [x11]
    add x2, x2, x3
    extr x11, x24, x22, #43
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x25, x24, #22
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x25, #1, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x26, x25, #44
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x29, x26, #23
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x29, #2, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x30, x29, #45
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x30, #24, #40
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    mov x10, x19
    add x0, sp, #1472
    st64b x4, [x0]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #192
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #320
    ld64b x10, [x1]
    lsl x17, x10, #1
    subs x4, x4, x17
    extr x17, x11, x10, #63
    sbcs x5, x5, x17
    extr x17, x12, x11, #63
    sbcs x6, x6, x17
    extr x17, x13, x12, #63
    sbcs x7, x7, x17
    extr x17, x14, x13, #63
    sbcs x8, x8, x17
    extr x17, x15, x14, #63
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    add x1, sp, #448
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, xzr
    add x1, sp, #576
    ld64b x10, [x1]
    lsl x17, x10, #1
    adds x4, x4, x17
    extr x17, x11, x10, #63
    adcs x5, x5, x17
    extr x17, x12, x11, #63
    adcs x6, x6, x17
    extr x17, x13, x12, #63
    adcs x7, x7, x17
    extr x17, x14, x13, #63
    adcs x8, x8, x17
    extr x17, x15, x14, #63
    adcs x9, x9, x17
    adc x19, x19, xzr
    add x1, sp, #704
    ld64b x10, [x1]
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_fm4_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_fm4_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_fm4_1_keep:
    mov x22, x4
    mov x24, x5
    mov x25, x6
    mov x26, x7
    mov x29, x8
    mov x30, x9
    mov x2, x28
    ubfx x11, x22, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x4, [x11]
    add x2, x2, x3
    extr x11, x24, x22, #43
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x25, x24, #22
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x25, #1, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x26, x25, #44
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x29, x26, #23
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x29, #2, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x30, x29, #45
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x30, #24, #40
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    mov x10, x19
    add x0, sp, #1536
    st64b x4, [x0]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #192
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #320
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #448
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, xzr
    add x1, sp, #576
    ld64b x10, [x1]
    lsl x17, x10, #1
    adds x4, x4, x17
    extr x17, x11, x10, #63
    adcs x5, x5, x17
    extr x17, x12, x11, #63
    adcs x6, x6, x17
    extr x17, x13, x12, #63
    adcs x7, x7, x17
    extr x17, x14, x13, #63
    adcs x8, x8, x17
    extr x17, x15, x14, #63
    adcs x9, x9, x17
    adc x19, x19, xzr
    add x1, sp, #704
    ld64b x10, [x1]
    lsl x17, x10, #1
    adds x4, x4, x17
    extr x17, x11, x10, #63
    adcs x5, x5, x17
    extr x17, x12, x11, #63
    adcs x6, x6, x17
    extr x17, x13, x12, #63
    adcs x7, x7, x17
    extr x17, x14, x13, #63
    adcs x8, x8, x17
    extr x17, x15, x14, #63
    adcs x9, x9, x17
    adc x19, x19, xzr
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_fm5_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_fm5_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_fm5_1_keep:
    mov x22, x4
    mov x24, x5
    mov x25, x6
    mov x26, x7
    mov x29, x8
    mov x30, x9
    mov x2, x28
    ubfx x11, x22, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x4, [x11]
    add x2, x2, x3
    extr x11, x24, x22, #43
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x25, x24, #22
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x25, #1, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x26, x25, #44
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x29, x26, #23
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x29, #2, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x30, x29, #45
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x30, #24, #40
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    mov x10, x19
    add x0, sp, #1600
    st64b x4, [x0]
    add x1, sp, #128
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #1664
    st64b x4, [x0]
    add x1, sp, #256
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #1728
    st64b x4, [x0]
    extr x19, x19, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    lsl x4, x4, #1
    mov x10, x19
    add x0, sp, #2368
    st64b x4, [x0]
    add x1, sp, #320
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #1792
    st64b x4, [x0]
    extr x19, x19, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    lsl x4, x4, #1
    mov x10, x19
    add x0, sp, #2432
    st64b x4, [x0]
    add x1, sp, #384
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #1856
    st64b x4, [x0]
    add x1, sp, #448
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #1920
    st64b x4, [x0]
    extr x19, x19, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    lsl x4, x4, #1
    mov x10, x19
    add x0, sp, #2496
    st64b x4, [x0]
    add x1, sp, #512
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #1984
    st64b x4, [x0]
    extr x19, x19, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    lsl x4, x4, #1
    mov x10, x19
    add x0, sp, #2560
    st64b x4, [x0]
    add x1, sp, #576
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #2048
    st64b x4, [x0]
    extr x19, x19, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    lsl x4, x4, #1
    mov x10, x19
    add x0, sp, #2624
    st64b x4, [x0]
    add x1, sp, #640
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #2112
    st64b x4, [x0]
    extr x19, x19, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    lsl x4, x4, #1
    mov x10, x19
    add x0, sp, #2688
    st64b x4, [x0]
    add x1, sp, #704
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #2176
    st64b x4, [x0]
    extr x19, x19, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    lsl x4, x4, #1
    mov x10, x19
    add x0, sp, #2752
    st64b x4, [x0]
    add x1, sp, #768
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #2240
    st64b x4, [x0]
    extr x19, x19, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    lsl x4, x4, #1
    mov x10, x19
    add x0, sp, #2816
    st64b x4, [x0]
    add x1, sp, #832
    ld64b x10, [x1]
    lsl x4, x10, #4
    extr x5, x11, x10, #60
    extr x6, x12, x11, #60
    extr x7, x13, x12, #60
    extr x8, x14, x13, #60
    extr x9, x15, x14, #60
    lsr x19, x15, #60
    lsl x17, x10, #2
    subs x4, x4, x17
    extr x17, x11, x10, #62
    sbcs x5, x5, x17
    extr x17, x12, x11, #62
    sbcs x6, x6, x17
    extr x17, x13, x12, #62
    sbcs x7, x7, x17
    extr x17, x14, x13, #62
    sbcs x8, x8, x17
    extr x17, x15, x14, #62
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    mov x10, x19
    add x0, sp, #2304
    st64b x4, [x0]
    extr x19, x19, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    lsl x4, x4, #1
    mov x10, x19
    add x0, sp, #2880
    st64b x4, [x0]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1664
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    mov x10, x19
    add x0, sp, #2944
    st64b x4, [x0]
    add x1, sp, #2944
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #2368
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #1856
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #2560
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2688
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2816
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw0_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw0_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw0_1_keep:
    add x0, x20, #0
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    add x1, sp, #2944
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1280
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #1856
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw1_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw1_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw1_1_keep:
    add x0, x20, #48
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    add x1, sp, #2944
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1344
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2368
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #2560
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2688
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw2_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw2_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw2_1_keep:
    add x0, x20, #96
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    add x1, sp, #2944
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1856
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2688
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw3_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw3_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw3_1_keep:
    add x0, x20, #144
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    add x1, sp, #2944
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1344
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #1856
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2560
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2816
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw4_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw4_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw4_1_keep:
    add x0, x20, #192
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    add x1, sp, #2944
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1280
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #2688
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw5_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw5_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw5_1_keep:
    add x0, x20, #240
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #2432
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2496
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2624
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #2752
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2880
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw6_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw6_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw6_1_keep:
    add x0, x20, #288
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1472
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #1536
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw7_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw7_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw7_1_keep:
    add x0, x20, #336
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1408
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #1408
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #2432
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #2496
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2752
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #2880
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw8_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw8_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw8_1_keep:
    add x0, x20, #384
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1600
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #1600
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw9_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw9_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw9_1_keep:
    add x0, x20, #432
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1408
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #1408
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbc x19, x19, x16
    add x1, sp, #2432
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2624
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #2752
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw10_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw10_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw10_1_keep:
    add x0, x20, #480
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #1472
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x1, sp, #1536
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lwsd16_kummer_w48_rw11_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lwsd16_kummer_w48_rw11_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lwsd16_kummer_w48_rw11_1_keep:
    add x0, x20, #528
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    stp x8, x9, [x0, #32]
    b .Lwsd16_kummer_w48_skipslow
.Lwsd16_kummer_w48_skipslow:
    ldr x9, [sp, #96]
    ldp x19, x20, [sp, #0]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x29, x30, [sp, #80]
    mov sp, x9
    ret
.size wsd16_kummer_w48, .-wsd16_kummer_w48
.global kcm16_wsd6_cmq_w48
.type kcm16_wsd6_cmq_w48, %function
kcm16_wsd6_cmq_w48:
    mov x9, sp
    sub sp, sp, #3072
    mov x10, sp
    and x10, x10, #-64
    mov sp, x10
    str x9, [sp, #96]
    stp x19, x20, [sp, #0]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    mov x20, x0
    mov x29, x1
    mov x21, x2
    mov x22, x3
    str x22, [sp, #104]
    adr x23, .Lk16_qtab
    add x1, x29, #0
    add x2, x29, #48
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lkcm16_wsd6_cmq_w48_xp0_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lkcm16_wsd6_cmq_w48_xp0_1:
    add x0, sp, #128
    st64b x4, [x0]
    add x1, x29, #96
    add x2, x29, #144
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lkcm16_wsd6_cmq_w48_xp1_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lkcm16_wsd6_cmq_w48_xp1_1:
    add x0, sp, #192
    st64b x4, [x0]
    add x1, x29, #192
    add x2, x29, #240
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lkcm16_wsd6_cmq_w48_xp2_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lkcm16_wsd6_cmq_w48_xp2_1:
    add x0, sp, #256
    st64b x4, [x0]
    add x1, x29, #288
    add x2, x29, #336
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lkcm16_wsd6_cmq_w48_xp3_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lkcm16_wsd6_cmq_w48_xp3_1:
    add x0, sp, #320
    st64b x4, [x0]
    add x1, x29, #384
    add x2, x29, #432
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lkcm16_wsd6_cmq_w48_xp4_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lkcm16_wsd6_cmq_w48_xp4_1:
    add x0, sp, #384
    st64b x4, [x0]
    add x1, x29, #480
    add x2, x29, #528
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    ldp x12, x13, [x2, #0]
    ldp x14, x15, [x2, #16]
    ldp x16, x17, [x2, #32]
    subs x4, x4, x12
    sbcs x5, x5, x13
    sbcs x6, x6, x14
    sbcs x7, x7, x15
    sbcs x8, x8, x16
    sbcs x9, x9, x17
    b.cs .Lkcm16_wsd6_cmq_w48_xp5_1
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #0]
    ldp x14, x15, [x15, #16]
    adds x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    adr x15, .Llz_p64
    ldp x12, x13, [x15, #32]
    adcs x8, x8, x12
    adcs x9, x9, x13
.Lkcm16_wsd6_cmq_w48_xp5_1:
    add x0, sp, #448
    st64b x4, [x0]
    add x1, x29, #48
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #512
    st64b x4, [x0]
    add x1, x29, #144
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #576
    st64b x4, [x0]
    add x1, x29, #240
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #640
    st64b x4, [x0]
    add x1, x29, #336
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #704
    st64b x4, [x0]
    add x1, x29, #432
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #768
    st64b x4, [x0]
    add x1, x29, #528
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x8, x9, [x1, #32]
    add x0, sp, #832
    st64b x4, [x0]
    adr x0, .Ll8_wsd_cbytes_43
    ldr x0, [x0]
    add x27, x21, x0
    add x28, x27, x0
    adr x3, .Ll8_wsd_stride_43
    ldr x3, [x3]
    adr x1, .Lmono_bias64
    ld64b x4, [x1]
    mov x19, x10
    add x1, sp, #384
    ld64b x10, [x1]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, xzr
    add x1, sp, #640
    ld64b x10, [x1]
    lsl x17, x10, #1
    subs x4, x4, x17
    extr x17, x11, x10, #63
    sbcs x5, x5, x17
    extr x17, x12, x11, #63
    sbcs x6, x6, x17
    extr x17, x13, x12, #63
    sbcs x7, x7, x17
    extr x17, x14, x13, #63
    sbcs x8, x8, x17
    extr x17, x15, x14, #63
    sbcs x9, x9, x17
    sbc x19, x19, xzr
    ldr x1, [x23, #-8]
    umulh x12, x9, x1
    madd x11, x19, x1, x12
    lsr x11, x11, #32
    add x1, x23, x11, lsl #6
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    sbcs x19, x19, x16
    ldr x1, [x23, #104]
    cmp x9, x1
    b.lo .Lkcm16_wsd6_cmq_w48_fm0_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_fm0_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_fm0_1_keep:
    mov x22, x4
    mov x24, x5
    mov x25, x6
    mov x26, x7
    mov x29, x8
    mov x30, x9
    mov x2, x21
    ubfx x11, x22, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x4, [x11]
    add x2, x2, x3
    extr x11, x24, x22, #43
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    extr x11, x25, x24, #22
    ubfx x11, x11, #0, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
    adc x19, x19, x16
    add x2, x2, x3
    ubfx x11, x25, #1, #43
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
