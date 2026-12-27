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
    b.lo .Lkcm16_wsd6_cmq_w48_fm1_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_fm1_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_fm1_1_keep:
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
    b.lo .Lkcm16_wsd6_cmq_w48_fm2_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_fm2_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_fm2_1_keep:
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
    b.lo .Lkcm16_wsd6_cmq_w48_fm3_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_fm3_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_fm3_1_keep:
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
    b.lo .Lkcm16_wsd6_cmq_w48_fm4_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_fm4_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_fm4_1_keep:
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
    b.lo .Lkcm16_wsd6_cmq_w48_fm5_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_fm5_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_fm5_1_keep:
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
    adr x24, .Ll8_cmq_stride_48
    ldr x24, [x24]
    adr x25, .Lfinal_cmq_bqtab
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw0_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw0_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw0_1_keep:
    mov x21, x4
    mov x26, x5
    mov x27, x6
    mov x28, x7
    mov x29, x8
    mov x30, x9
    ldr x22, [sp, #104]
    ubfx x11, x21, #0, #48
    add x11, x22, x11, lsl #7
    ld64b x0, [x11]
    ldp x8, x9, [x11, #64]
    add x22, x22, x24
    extr x11, x26, x21, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x27, x26, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x27, #16, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x28, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x29, x28, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x30, x29, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x30, #16, #45
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    lsr x11, x0, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #0]
    sub x0, x0, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_0
.Lkcm16_wsd6_cmq_w48_bback_0_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_1
.Lkcm16_wsd6_cmq_w48_bback_0_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_2
.Lkcm16_wsd6_cmq_w48_bback_0_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_3
.Lkcm16_wsd6_cmq_w48_bback_0_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_4
.Lkcm16_wsd6_cmq_w48_bback_0_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_5
.Lkcm16_wsd6_cmq_w48_bback_0_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_6
.Lkcm16_wsd6_cmq_w48_bback_0_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_7
.Lkcm16_wsd6_cmq_w48_bback_0_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_8
.Lkcm16_wsd6_cmq_w48_bback_0_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_0_9
.Lkcm16_wsd6_cmq_w48_bback_0_9:
    add x11, x20, #0
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw1_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw1_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw1_1_keep:
    mov x21, x4
    mov x26, x5
    mov x27, x6
    mov x28, x7
    mov x29, x8
    mov x30, x9
    ldr x22, [sp, #104]
    ubfx x11, x21, #0, #48
    add x11, x22, x11, lsl #7
    ld64b x0, [x11]
    ldp x8, x9, [x11, #64]
    add x22, x22, x24
    extr x11, x26, x21, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x27, x26, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x27, #16, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x28, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x29, x28, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x30, x29, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x30, #16, #45
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    lsr x11, x0, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #0]
    sub x0, x0, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_0
.Lkcm16_wsd6_cmq_w48_bback_1_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_1
.Lkcm16_wsd6_cmq_w48_bback_1_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_2
.Lkcm16_wsd6_cmq_w48_bback_1_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_3
.Lkcm16_wsd6_cmq_w48_bback_1_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_4
.Lkcm16_wsd6_cmq_w48_bback_1_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_5
.Lkcm16_wsd6_cmq_w48_bback_1_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_6
.Lkcm16_wsd6_cmq_w48_bback_1_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_7
.Lkcm16_wsd6_cmq_w48_bback_1_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_8
.Lkcm16_wsd6_cmq_w48_bback_1_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_1_9
.Lkcm16_wsd6_cmq_w48_bback_1_9:
    add x11, x20, #80
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw2_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw2_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw2_1_keep:
    mov x21, x4
    mov x26, x5
    mov x27, x6
    mov x28, x7
    mov x29, x8
    mov x30, x9
    ldr x22, [sp, #104]
    ubfx x11, x21, #0, #48
    add x11, x22, x11, lsl #7
    ld64b x0, [x11]
    ldp x8, x9, [x11, #64]
    add x22, x22, x24
    extr x11, x26, x21, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x27, x26, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x27, #16, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x28, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x29, x28, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x30, x29, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x30, #16, #45
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    lsr x11, x0, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #0]
    sub x0, x0, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_0
.Lkcm16_wsd6_cmq_w48_bback_2_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_1
.Lkcm16_wsd6_cmq_w48_bback_2_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_2
.Lkcm16_wsd6_cmq_w48_bback_2_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_3
.Lkcm16_wsd6_cmq_w48_bback_2_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_4
.Lkcm16_wsd6_cmq_w48_bback_2_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_5
.Lkcm16_wsd6_cmq_w48_bback_2_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_6
.Lkcm16_wsd6_cmq_w48_bback_2_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_7
.Lkcm16_wsd6_cmq_w48_bback_2_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_8
.Lkcm16_wsd6_cmq_w48_bback_2_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_2_9
.Lkcm16_wsd6_cmq_w48_bback_2_9:
    add x11, x20, #160
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw3_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw3_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw3_1_keep:
    mov x21, x4
    mov x26, x5
    mov x27, x6
    mov x28, x7
    mov x29, x8
    mov x30, x9
    ldr x22, [sp, #104]
    ubfx x11, x21, #0, #48
    add x11, x22, x11, lsl #7
    ld64b x0, [x11]
    ldp x8, x9, [x11, #64]
    add x22, x22, x24
    extr x11, x26, x21, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x27, x26, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x27, #16, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x28, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x29, x28, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x30, x29, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x30, #16, #45
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    lsr x11, x0, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #0]
    sub x0, x0, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_0
.Lkcm16_wsd6_cmq_w48_bback_3_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_1
.Lkcm16_wsd6_cmq_w48_bback_3_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_2
.Lkcm16_wsd6_cmq_w48_bback_3_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_3
.Lkcm16_wsd6_cmq_w48_bback_3_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_4
.Lkcm16_wsd6_cmq_w48_bback_3_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_5
.Lkcm16_wsd6_cmq_w48_bback_3_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_6
.Lkcm16_wsd6_cmq_w48_bback_3_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_7
.Lkcm16_wsd6_cmq_w48_bback_3_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_8
.Lkcm16_wsd6_cmq_w48_bback_3_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_3_9
.Lkcm16_wsd6_cmq_w48_bback_3_9:
    add x11, x20, #240
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw4_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw4_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw4_1_keep:
    mov x21, x4
    mov x26, x5
    mov x27, x6
    mov x28, x7
    mov x29, x8
    mov x30, x9
    ldr x22, [sp, #104]
    ubfx x11, x21, #0, #48
    add x11, x22, x11, lsl #7
    ld64b x0, [x11]
    ldp x8, x9, [x11, #64]
    add x22, x22, x24
    extr x11, x26, x21, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x27, x26, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x27, #16, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x28, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x29, x28, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x30, x29, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x30, #16, #45
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    lsr x11, x0, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #0]
    sub x0, x0, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_0
.Lkcm16_wsd6_cmq_w48_bback_4_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_1
.Lkcm16_wsd6_cmq_w48_bback_4_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_2
.Lkcm16_wsd6_cmq_w48_bback_4_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_3
.Lkcm16_wsd6_cmq_w48_bback_4_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_4
.Lkcm16_wsd6_cmq_w48_bback_4_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_5
.Lkcm16_wsd6_cmq_w48_bback_4_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_6
.Lkcm16_wsd6_cmq_w48_bback_4_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_7
.Lkcm16_wsd6_cmq_w48_bback_4_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_8
.Lkcm16_wsd6_cmq_w48_bback_4_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_4_9
.Lkcm16_wsd6_cmq_w48_bback_4_9:
    add x11, x20, #320
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw5_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw5_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw5_1_keep:
    mov x21, x4
    mov x26, x5
    mov x27, x6
    mov x28, x7
    mov x29, x8
    mov x30, x9
    ldr x22, [sp, #104]
    ubfx x11, x21, #0, #48
    add x11, x22, x11, lsl #7
    ld64b x0, [x11]
    ldp x8, x9, [x11, #64]
    add x22, x22, x24
    extr x11, x26, x21, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x27, x26, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x27, #16, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x28, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x29, x28, #48
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    extr x11, x30, x29, #32
    ubfx x11, x11, #0, #48
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    add x22, x22, x24
    ubfx x11, x30, #16, #45
    add x19, x22, x11, lsl #7
    ld64b x10, [x19]
    add x0, x0, x10
    add x1, x1, x11
    add x2, x2, x12
    add x3, x3, x13
    add x4, x4, x14
    add x5, x5, x15
    add x6, x6, x16
    add x7, x7, x17
    ldp x10, x11, [x19, #64]
    add x8, x8, x10
    add x9, x9, x11
    lsr x11, x0, #52
    add x11, x25, x11, lsl #8
