    ldp x5, x6, [x28, #400]
    ldp x7, x8, [x28, #416]
    ldp x9, x10, [x28, #432]
    ldp x11, x12, [x28, #448]
    ldp x13, x14, [x28, #464]
    ldp x0, x1, [x27, #0]
    ldp x2, x19, [x27, #16]
    ldp x16, x17, [x27, #32]
    asr x21, x17, #63
    adds x3, x3, x0
    adcs x4, x4, x1
    adcs x5, x5, x2
    adcs x6, x6, x19
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, x21
    adcs x10, x10, x21
    adcs x11, x11, x21
    adcs x12, x12, x21
    adcs x13, x13, x21
    adcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x28, #384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    stp x3, x4, [x27, #0]
    stp x5, x6, [x27, #16]
    stp x7, x8, [x27, #32]
    stp x9, x10, [x27, #48]
    stp x11, x12, [x27, #64]
    stp x13, x14, [x27, #80]
    ldp x3, x4, [x28, #128]
    ldp x5, x6, [x28, #144]
    ldp x7, x8, [x28, #160]
    ldp x9, x10, [x28, #176]
    ldp x11, x12, [x28, #192]
    ldp x13, x14, [x28, #208]
    ldp x0, x1, [x27, #128]
    ldp x2, x19, [x27, #144]
    ldp x16, x17, [x27, #160]
    asr x21, x17, #63
    adds x3, x3, x0
    adcs x4, x4, x1
    adcs x5, x5, x2
    adcs x6, x6, x19
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, x21
    adcs x10, x10, x21
    adcs x11, x11, x21
    adcs x12, x12, x21
    adcs x13, x13, x21
    adcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x28, #128
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    stp x3, x4, [x27, #128]
    stp x5, x6, [x27, #144]
    stp x7, x8, [x27, #160]
    stp x9, x10, [x27, #176]
    stp x11, x12, [x27, #192]
    stp x13, x14, [x27, #208]
    ldp x3, x4, [x27, #-512]
    ldp x5, x6, [x27, #-496]
    ldp x7, x8, [x27, #-480]
    ldp x9, x10, [x27, #-464]
    ldp x11, x12, [x27, #-448]
    ldp x13, x14, [x27, #-432]
    add x0, x27, #-384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_161_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_161_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri7_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri7_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri7_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri7_neg
.Lcyclo16_sqr_w48_ri7_back:
    stp x3, x4, [x24, #384]
    stp x5, x6, [x24, #400]
    stp x7, x8, [x24, #416]
    ldp x3, x4, [x27, #-384]
    ldp x5, x6, [x27, #-368]
    ldp x7, x8, [x27, #-352]
    ldp x9, x10, [x27, #-336]
    ldp x11, x12, [x27, #-320]
    ldp x13, x14, [x27, #-304]
    add x0, x27, #-512
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_163_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_163_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri8_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri8_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri8_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri8_neg
.Lcyclo16_sqr_w48_ri8_back:
    stp x3, x4, [x24, #432]
    stp x5, x6, [x24, #448]
    stp x7, x8, [x24, #464]
    ldp x3, x4, [x27, #-256]
    ldp x5, x6, [x27, #-240]
    ldp x7, x8, [x27, #-224]
    ldp x9, x10, [x27, #-208]
    ldp x11, x12, [x27, #-192]
    ldp x13, x14, [x27, #-176]
    add x0, x27, #-128
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_165_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_165_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri9_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri9_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri9_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri9_neg
.Lcyclo16_sqr_w48_ri9_back:
    stp x3, x4, [x24, #192]
    stp x5, x6, [x24, #208]
    stp x7, x8, [x24, #224]
    ldp x3, x4, [x27, #-128]
    ldp x5, x6, [x27, #-112]
    ldp x7, x8, [x27, #-96]
    ldp x9, x10, [x27, #-80]
    ldp x11, x12, [x27, #-64]
    ldp x13, x14, [x27, #-48]
    add x0, x27, #-256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_167_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_167_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri10_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri10_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri10_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri10_neg
.Lcyclo16_sqr_w48_ri10_back:
    stp x3, x4, [x24, #240]
    stp x5, x6, [x24, #256]
    stp x7, x8, [x24, #272]
    ldp x3, x4, [x27, #0]
    ldp x5, x6, [x27, #16]
    ldp x7, x8, [x27, #32]
    ldp x9, x10, [x27, #48]
    ldp x11, x12, [x27, #64]
    ldp x13, x14, [x27, #80]
    add x0, x27, #128
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_169_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_169_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri11_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri11_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri11_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri11_neg
.Lcyclo16_sqr_w48_ri11_back:
    add x0, x24, #480
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    stp x7, x8, [x0, #32]
    ldp x3, x4, [x27, #128]
    ldp x5, x6, [x27, #144]
    ldp x7, x8, [x27, #160]
    ldp x9, x10, [x27, #176]
    ldp x11, x12, [x27, #192]
    ldp x13, x14, [x27, #208]
    ldp x16, x17, [x27, #0]
    ldp x19, x20, [x27, #16]
    ldp x21, x15, [x27, #32]
    ldp x23, x2, [x27, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x27, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x27, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_171_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_171_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri12_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri12_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri12_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri12_neg
.Lcyclo16_sqr_w48_ri12_back:
    add x0, x24, #528
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    stp x7, x8, [x0, #32]
    b .Lcyclo16_sqr_w48_redneg_done
    .Lcyclo16_sqr_w48_ri1_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri1_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri1_back
    .Lcyclo16_sqr_w48_ri2_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri2_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri2_back
    .Lcyclo16_sqr_w48_ri3_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri3_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri3_back
    .Lcyclo16_sqr_w48_ri4_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri4_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri4_back
    .Lcyclo16_sqr_w48_ri5_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri5_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri5_back
    .Lcyclo16_sqr_w48_ri6_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri6_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri6_back
    .Lcyclo16_sqr_w48_ri7_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri7_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri7_back
    .Lcyclo16_sqr_w48_ri8_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri8_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri8_back
    .Lcyclo16_sqr_w48_ri9_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri9_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri9_back
    .Lcyclo16_sqr_w48_ri10_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri10_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri10_back
    .Lcyclo16_sqr_w48_ri11_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri11_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri11_back
    .Lcyclo16_sqr_w48_ri12_neg:
        adr x1, .Lk16_r2p64
        ld64b x10, [x1]
        subs x3, x3, x10
        sbcs x4, x4, x11
        sbcs x5, x5, x12
        sbcs x6, x6, x13
        sbcs x7, x7, x14
        sbcs x8, x8, x15
        b.cs .Lcyclo16_sqr_w48_ri12_back
        adr x1, .Lk16_p64
        ld64b x10, [x1]
        adds x3, x3, x10
        adcs x4, x4, x11
        adcs x5, x5, x12
        adcs x6, x6, x13
        adcs x7, x7, x14
        adcs x8, x8, x15
        b .Lcyclo16_sqr_w48_ri12_back
.Lcyclo16_sqr_w48_redneg_done:
    ldp x19, x20, [sp, #0]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x29, x30, [sp, #48]
    ldp x25, x26, [sp, #64]
    ldp x27, x28, [sp, #80]
    ldr x10, [sp, #120]
    mov sp, x10
    ret
.size cyclo16_sqr_w48, .-cyclo16_sqr_w48
.global lz_l6_mul12_c17
.type lz_l6_mul12_c17, %function
lz_l6_mul12_c17:
    stp x24, x25, [sp, #-16]!
    str x26, [sp, #-16]!
    ldp x10, x11, [x2, #0]
    ldp x12, x13, [x2, #16]
    ldp x14, x15, [x2, #32]
    ldp x2, x3, [x1, #0]
    ldp x4, x5, [x1, #16]
    ldp x6, x7, [x1, #32]
    mul x8, x2, x10
    umulh x9, x2, x10
    mul x16, x2, x12
    umulh x17, x2, x12
    mul x19, x2, x14
    umulh x20, x2, x14
    mul x21, x3, x15
    umulh x22, x3, x15
    mul x23, x5, x15
    umulh x24, x5, x15
    mul x25, x7, x15
    umulh x26, x7, x15
    mul x1, x3, x11
    adds x16, x16, x1
    umulh x1, x3, x11
    adcs x17, x17, x1
    mul x1, x3, x13
    adcs x19, x19, x1
    umulh x1, x3, x13
    adcs x20, x20, x1
    mul x1, x4, x14
    adcs x21, x21, x1
    umulh x1, x4, x14
    adcs x22, x22, x1
    mul x1, x6, x14
    adcs x23, x23, x1
    umulh x1, x6, x14
    adcs x24, x24, x1
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x4, x10
    adds x16, x16, x1
    umulh x1, x4, x10
    adcs x17, x17, x1
    mul x1, x4, x12
    adcs x19, x19, x1
    umulh x1, x4, x12
    adcs x20, x20, x1
    mul x1, x5, x13
    adcs x21, x21, x1
    umulh x1, x5, x13
    adcs x22, x22, x1
    mul x1, x7, x13
    adcs x23, x23, x1
    umulh x1, x7, x13
    adcs x24, x24, x1
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x5, x11
    adds x19, x19, x1
    umulh x1, x5, x11
    adcs x20, x20, x1
    mul x1, x6, x12
    adcs x21, x21, x1
    umulh x1, x6, x12
    adcs x22, x22, x1
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x6, x10
    adds x19, x19, x1
    umulh x1, x6, x10
    adcs x20, x20, x1
    mul x1, x7, x11
    adcs x21, x21, x1
    umulh x1, x7, x11
    adcs x22, x22, x1
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x2, x11
    adds x9, x9, x1
    umulh x1, x2, x11
    adcs x16, x16, x1
    mul x1, x2, x13
    adcs x17, x17, x1
    umulh x1, x2, x13
    adcs x19, x19, x1
    mul x1, x2, x15
    adcs x20, x20, x1
    umulh x1, x2, x15
    adcs x21, x21, x1
    mul x1, x4, x15
    adcs x22, x22, x1
    umulh x1, x4, x15
    adcs x23, x23, x1
    mul x1, x6, x15
    adcs x24, x24, x1
    umulh x1, x6, x15
    adcs x25, x25, x1
    adc x26, x26, xzr
    mul x1, x3, x10
    adds x9, x9, x1
    umulh x1, x3, x10
    adcs x16, x16, x1
    mul x1, x3, x12
    adcs x17, x17, x1
    umulh x1, x3, x12
    adcs x19, x19, x1
    mul x1, x3, x14
    adcs x20, x20, x1
    umulh x1, x3, x14
    adcs x21, x21, x1
    mul x1, x5, x14
    adcs x22, x22, x1
    umulh x1, x5, x14
    adcs x23, x23, x1
    mul x1, x7, x14
    adcs x24, x24, x1
    umulh x1, x7, x14
    adcs x25, x25, x1
    adc x26, x26, xzr
    mul x1, x4, x11
    adds x17, x17, x1
    umulh x1, x4, x11
    adcs x19, x19, x1
    mul x1, x4, x13
    adcs x20, x20, x1
    umulh x1, x4, x13
    adcs x21, x21, x1
    mul x1, x6, x13
    adcs x22, x22, x1
    umulh x1, x6, x13
    adcs x23, x23, x1
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x5, x10
    adds x17, x17, x1
    umulh x1, x5, x10
    adcs x19, x19, x1
    mul x1, x5, x12
    adcs x20, x20, x1
    umulh x1, x5, x12
    adcs x21, x21, x1
    mul x1, x7, x12
    adcs x22, x22, x1
    umulh x1, x7, x12
    adcs x23, x23, x1
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x6, x11
    adds x20, x20, x1
    umulh x1, x6, x11
    adcs x21, x21, x1
    adcs x22, x22, xzr
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x7, x10
    adds x20, x20, x1
    umulh x1, x7, x10
    adcs x21, x21, x1
    adcs x22, x22, xzr
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    tbz x7, #63, .Llz_l6_mul12_c17_sa_done
    subs x21, x21, x10
    sbcs x22, x22, x11
    sbcs x23, x23, x12
    sbcs x24, x24, x13
    sbcs x25, x25, x14
    sbcs x26, x26, x15
.Llz_l6_mul12_c17_sa_done:
    tbz x15, #63, .Llz_l6_mul12_c17_sb_done
    subs x21, x21, x2
    sbcs x22, x22, x3
    sbcs x23, x23, x4
    sbcs x24, x24, x5
    sbcs x25, x25, x6
    sbcs x26, x26, x7
.Llz_l6_mul12_c17_sb_done:
    stp x8, x9, [x0, #0]
    stp x16, x17, [x0, #16]
    stp x19, x20, [x0, #32]
    stp x21, x22, [x0, #48]
    stp x23, x24, [x0, #64]
    stp x25, x26, [x0, #80]
    ldr x26, [sp], #16
    ldp x24, x25, [sp], #16
    ret
.size lz_l6_mul12_c17, .-lz_l6_mul12_c17
.global lz_l6_mul12_c17_ls64
.type lz_l6_mul12_c17_ls64, %function
lz_l6_mul12_c17_ls64:
    stp x24, x25, [sp, #-16]!
    str x26, [sp, #-16]!
    ld64b x10, [x2]
    ld64b x2, [x1]
    mul x8, x2, x10
    umulh x9, x2, x10
    mul x16, x2, x12
    umulh x17, x2, x12
    mul x19, x2, x14
    umulh x20, x2, x14
    mul x21, x3, x15
    umulh x22, x3, x15
    mul x23, x5, x15
    umulh x24, x5, x15
    mul x25, x7, x15
    umulh x26, x7, x15
    mul x1, x3, x11
    adds x16, x16, x1
    umulh x1, x3, x11
    adcs x17, x17, x1
    mul x1, x3, x13
    adcs x19, x19, x1
    umulh x1, x3, x13
    adcs x20, x20, x1
    mul x1, x4, x14
    adcs x21, x21, x1
    umulh x1, x4, x14
    adcs x22, x22, x1
    mul x1, x6, x14
    adcs x23, x23, x1
    umulh x1, x6, x14
    adcs x24, x24, x1
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x4, x10
    adds x16, x16, x1
    umulh x1, x4, x10
    adcs x17, x17, x1
    mul x1, x4, x12
    adcs x19, x19, x1
    umulh x1, x4, x12
    adcs x20, x20, x1
    mul x1, x5, x13
    adcs x21, x21, x1
    umulh x1, x5, x13
    adcs x22, x22, x1
    mul x1, x7, x13
    adcs x23, x23, x1
    umulh x1, x7, x13
    adcs x24, x24, x1
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x5, x11
    adds x19, x19, x1
    umulh x1, x5, x11
    adcs x20, x20, x1
    mul x1, x6, x12
    adcs x21, x21, x1
    umulh x1, x6, x12
    adcs x22, x22, x1
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x6, x10
    adds x19, x19, x1
    umulh x1, x6, x10
    adcs x20, x20, x1
    mul x1, x7, x11
    adcs x21, x21, x1
    umulh x1, x7, x11
    adcs x22, x22, x1
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x2, x11
    adds x9, x9, x1
    umulh x1, x2, x11
    adcs x16, x16, x1
    mul x1, x2, x13
    adcs x17, x17, x1
    umulh x1, x2, x13
    adcs x19, x19, x1
    mul x1, x2, x15
    adcs x20, x20, x1
    umulh x1, x2, x15
    adcs x21, x21, x1
    mul x1, x4, x15
    adcs x22, x22, x1
    umulh x1, x4, x15
    adcs x23, x23, x1
    mul x1, x6, x15
    adcs x24, x24, x1
    umulh x1, x6, x15
    adcs x25, x25, x1
    adc x26, x26, xzr
    mul x1, x3, x10
    adds x9, x9, x1
    umulh x1, x3, x10
    adcs x16, x16, x1
    mul x1, x3, x12
    adcs x17, x17, x1
    umulh x1, x3, x12
    adcs x19, x19, x1
    mul x1, x3, x14
    adcs x20, x20, x1
    umulh x1, x3, x14
    adcs x21, x21, x1
    mul x1, x5, x14
    adcs x22, x22, x1
    umulh x1, x5, x14
    adcs x23, x23, x1
    mul x1, x7, x14
    adcs x24, x24, x1
    umulh x1, x7, x14
    adcs x25, x25, x1
    adc x26, x26, xzr
    mul x1, x4, x11
    adds x17, x17, x1
    umulh x1, x4, x11
    adcs x19, x19, x1
    mul x1, x4, x13
    adcs x20, x20, x1
    umulh x1, x4, x13
    adcs x21, x21, x1
    mul x1, x6, x13
    adcs x22, x22, x1
    umulh x1, x6, x13
    adcs x23, x23, x1
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x5, x10
    adds x17, x17, x1
    umulh x1, x5, x10
    adcs x19, x19, x1
    mul x1, x5, x12
    adcs x20, x20, x1
    umulh x1, x5, x12
    adcs x21, x21, x1
    mul x1, x7, x12
    adcs x22, x22, x1
    umulh x1, x7, x12
    adcs x23, x23, x1
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x6, x11
    adds x20, x20, x1
    umulh x1, x6, x11
    adcs x21, x21, x1
    adcs x22, x22, xzr
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x7, x10
    adds x20, x20, x1
    umulh x1, x7, x10
    adcs x21, x21, x1
    adcs x22, x22, xzr
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    tbz x7, #63, .Llz_l6_mul12_c17_ls64_sa_done
    subs x21, x21, x10
    sbcs x22, x22, x11
    sbcs x23, x23, x12
    sbcs x24, x24, x13
    sbcs x25, x25, x14
    sbcs x26, x26, x15
.Llz_l6_mul12_c17_ls64_sa_done:
    tbz x15, #63, .Llz_l6_mul12_c17_ls64_sb_done
    subs x21, x21, x2
    sbcs x22, x22, x3
    sbcs x23, x23, x4
    sbcs x24, x24, x5
    sbcs x25, x25, x6
    sbcs x26, x26, x7
.Llz_l6_mul12_c17_ls64_sb_done:
    stp x8, x9, [x0, #0]
    stp x16, x17, [x0, #16]
    stp x19, x20, [x0, #32]
    stp x21, x22, [x0, #48]
    stp x23, x24, [x0, #64]
    stp x25, x26, [x0, #80]
    ldr x26, [sp], #16
    ldp x24, x25, [sp], #16
    ret
.size lz_l6_mul12_c17_ls64, .-lz_l6_mul12_c17_ls64
.global lz_l6_mul12_c17_sa
.type lz_l6_mul12_c17_sa, %function
lz_l6_mul12_c17_sa:
    stp x24, x25, [sp, #-16]!
    str x26, [sp, #-16]!
    ldp x10, x11, [x3, #0]
    ldp x12, x13, [x3, #16]
    ldp x14, x15, [x3, #32]
    ldp x8, x9, [x4, #0]
    adds x10, x10, x8
    adcs x11, x11, x9
    ldp x8, x9, [x4, #16]
    adcs x12, x12, x8
    adcs x13, x13, x9
    ldp x8, x9, [x4, #32]
    adcs x14, x14, x8
    adcs x15, x15, x9
    mov x16, x2
    ldp x2, x3, [x1, #0]
    ldp x4, x5, [x1, #16]
    ldp x6, x7, [x1, #32]
    ldp x8, x9, [x16, #0]
    subs x2, x2, x8
    sbcs x3, x3, x9
    ldp x8, x9, [x16, #16]
    sbcs x4, x4, x8
    sbcs x5, x5, x9
    ldp x8, x9, [x16, #32]
    sbcs x6, x6, x8
    sbcs x7, x7, x9
    mul x8, x2, x10
    umulh x9, x2, x10
    mul x16, x2, x12
    umulh x17, x2, x12
    mul x19, x2, x14
    umulh x20, x2, x14
    mul x21, x3, x15
    umulh x22, x3, x15
    mul x23, x5, x15
    umulh x24, x5, x15
    mul x25, x7, x15
    umulh x26, x7, x15
    mul x1, x3, x11
    adds x16, x16, x1
    umulh x1, x3, x11
    adcs x17, x17, x1
    mul x1, x3, x13
    adcs x19, x19, x1
    umulh x1, x3, x13
    adcs x20, x20, x1
    mul x1, x4, x14
    adcs x21, x21, x1
    umulh x1, x4, x14
    adcs x22, x22, x1
    mul x1, x6, x14
    adcs x23, x23, x1
    umulh x1, x6, x14
    adcs x24, x24, x1
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x4, x10
    adds x16, x16, x1
    umulh x1, x4, x10
    adcs x17, x17, x1
    mul x1, x4, x12
    adcs x19, x19, x1
    umulh x1, x4, x12
    adcs x20, x20, x1
    mul x1, x5, x13
    adcs x21, x21, x1
    umulh x1, x5, x13
    adcs x22, x22, x1
    mul x1, x7, x13
    adcs x23, x23, x1
    umulh x1, x7, x13
    adcs x24, x24, x1
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x5, x11
    adds x19, x19, x1
    umulh x1, x5, x11
    adcs x20, x20, x1
    mul x1, x6, x12
    adcs x21, x21, x1
    umulh x1, x6, x12
    adcs x22, x22, x1
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x6, x10
    adds x19, x19, x1
    umulh x1, x6, x10
    adcs x20, x20, x1
    mul x1, x7, x11
    adcs x21, x21, x1
    umulh x1, x7, x11
    adcs x22, x22, x1
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x2, x11
    adds x9, x9, x1
    umulh x1, x2, x11
    adcs x16, x16, x1
    mul x1, x2, x13
    adcs x17, x17, x1
    umulh x1, x2, x13
    adcs x19, x19, x1
    mul x1, x2, x15
    adcs x20, x20, x1
    umulh x1, x2, x15
    adcs x21, x21, x1
    mul x1, x4, x15
    adcs x22, x22, x1
    umulh x1, x4, x15
    adcs x23, x23, x1
    mul x1, x6, x15
    adcs x24, x24, x1
    umulh x1, x6, x15
    adcs x25, x25, x1
    adc x26, x26, xzr
    mul x1, x3, x10
    adds x9, x9, x1
    umulh x1, x3, x10
    adcs x16, x16, x1
    mul x1, x3, x12
    adcs x17, x17, x1
    umulh x1, x3, x12
    adcs x19, x19, x1
    mul x1, x3, x14
    adcs x20, x20, x1
    umulh x1, x3, x14
    adcs x21, x21, x1
    mul x1, x5, x14
    adcs x22, x22, x1
    umulh x1, x5, x14
    adcs x23, x23, x1
    mul x1, x7, x14
    adcs x24, x24, x1
    umulh x1, x7, x14
    adcs x25, x25, x1
    adc x26, x26, xzr
    mul x1, x4, x11
    adds x17, x17, x1
    umulh x1, x4, x11
    adcs x19, x19, x1
    mul x1, x4, x13
    adcs x20, x20, x1
    umulh x1, x4, x13
    adcs x21, x21, x1
    mul x1, x6, x13
    adcs x22, x22, x1
    umulh x1, x6, x13
    adcs x23, x23, x1
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x5, x10
    adds x17, x17, x1
    umulh x1, x5, x10
    adcs x19, x19, x1
    mul x1, x5, x12
    adcs x20, x20, x1
    umulh x1, x5, x12
    adcs x21, x21, x1
    mul x1, x7, x12
    adcs x22, x22, x1
    umulh x1, x7, x12
    adcs x23, x23, x1
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x6, x11
    adds x20, x20, x1
    umulh x1, x6, x11
    adcs x21, x21, x1
    adcs x22, x22, xzr
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x7, x10
    adds x20, x20, x1
    umulh x1, x7, x10
    adcs x21, x21, x1
    adcs x22, x22, xzr
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    tbz x7, #63, .Llz_l6_mul12_c17_sa_sa_done
    subs x21, x21, x10
    sbcs x22, x22, x11
    sbcs x23, x23, x12
    sbcs x24, x24, x13
    sbcs x25, x25, x14
    sbcs x26, x26, x15
.Llz_l6_mul12_c17_sa_sa_done:
    tbz x15, #63, .Llz_l6_mul12_c17_sa_sb_done
    subs x21, x21, x2
    sbcs x22, x22, x3
    sbcs x23, x23, x4
    sbcs x24, x24, x5
    sbcs x25, x25, x6
    sbcs x26, x26, x7
.Llz_l6_mul12_c17_sa_sb_done:
    stp x8, x9, [x0, #0]
    stp x16, x17, [x0, #16]
    stp x19, x20, [x0, #32]
    stp x21, x22, [x0, #48]
    stp x23, x24, [x0, #64]
    stp x25, x26, [x0, #80]
    ldr x26, [sp], #16
    ldp x24, x25, [sp], #16
    ret
.size lz_l6_mul12_c17_sa, .-lz_l6_mul12_c17_sa
.global lz_l6_mul12_c17_sa_ls64
.type lz_l6_mul12_c17_sa_ls64, %function
lz_l6_mul12_c17_sa_ls64:
    stp x24, x25, [sp, #-16]!
    str x26, [sp, #-16]!
    ld64b x10, [x3]
    ldp x8, x9, [x4, #0]
    adds x10, x10, x8
    adcs x11, x11, x9
    ldp x8, x9, [x4, #16]
    adcs x12, x12, x8
    adcs x13, x13, x9
    ldp x8, x9, [x4, #32]
    adcs x14, x14, x8
    adcs x15, x15, x9
    mov x16, x2
    ld64b x2, [x1]
    ldp x8, x9, [x16, #0]
    subs x2, x2, x8
    sbcs x3, x3, x9
    ldp x8, x9, [x16, #16]
    sbcs x4, x4, x8
    sbcs x5, x5, x9
    ldp x8, x9, [x16, #32]
    sbcs x6, x6, x8
    sbcs x7, x7, x9
    mul x8, x2, x10
    umulh x9, x2, x10
    mul x16, x2, x12
    umulh x17, x2, x12
    mul x19, x2, x14
    umulh x20, x2, x14
    mul x21, x3, x15
    umulh x22, x3, x15
    mul x23, x5, x15
    umulh x24, x5, x15
    mul x25, x7, x15
    umulh x26, x7, x15
    mul x1, x3, x11
    adds x16, x16, x1
    umulh x1, x3, x11
    adcs x17, x17, x1
    mul x1, x3, x13
    adcs x19, x19, x1
    umulh x1, x3, x13
    adcs x20, x20, x1
    mul x1, x4, x14
    adcs x21, x21, x1
    umulh x1, x4, x14
    adcs x22, x22, x1
    mul x1, x6, x14
    adcs x23, x23, x1
    umulh x1, x6, x14
    adcs x24, x24, x1
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x4, x10
    adds x16, x16, x1
    umulh x1, x4, x10
    adcs x17, x17, x1
    mul x1, x4, x12
    adcs x19, x19, x1
    umulh x1, x4, x12
    adcs x20, x20, x1
    mul x1, x5, x13
    adcs x21, x21, x1
    umulh x1, x5, x13
    adcs x22, x22, x1
    mul x1, x7, x13
    adcs x23, x23, x1
    umulh x1, x7, x13
    adcs x24, x24, x1
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x5, x11
    adds x19, x19, x1
    umulh x1, x5, x11
    adcs x20, x20, x1
    mul x1, x6, x12
    adcs x21, x21, x1
    umulh x1, x6, x12
    adcs x22, x22, x1
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x6, x10
    adds x19, x19, x1
    umulh x1, x6, x10
    adcs x20, x20, x1
    mul x1, x7, x11
    adcs x21, x21, x1
    umulh x1, x7, x11
    adcs x22, x22, x1
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x2, x11
    adds x9, x9, x1
    umulh x1, x2, x11
    adcs x16, x16, x1
    mul x1, x2, x13
    adcs x17, x17, x1
    umulh x1, x2, x13
    adcs x19, x19, x1
    mul x1, x2, x15
    adcs x20, x20, x1
    umulh x1, x2, x15
    adcs x21, x21, x1
    mul x1, x4, x15
    adcs x22, x22, x1
    umulh x1, x4, x15
    adcs x23, x23, x1
    mul x1, x6, x15
    adcs x24, x24, x1
    umulh x1, x6, x15
    adcs x25, x25, x1
    adc x26, x26, xzr
    mul x1, x3, x10
    adds x9, x9, x1
    umulh x1, x3, x10
    adcs x16, x16, x1
    mul x1, x3, x12
    adcs x17, x17, x1
    umulh x1, x3, x12
    adcs x19, x19, x1
    mul x1, x3, x14
    adcs x20, x20, x1
    umulh x1, x3, x14
    adcs x21, x21, x1
    mul x1, x5, x14
    adcs x22, x22, x1
    umulh x1, x5, x14
    adcs x23, x23, x1
    mul x1, x7, x14
    adcs x24, x24, x1
    umulh x1, x7, x14
    adcs x25, x25, x1
    adc x26, x26, xzr
    mul x1, x4, x11
    adds x17, x17, x1
    umulh x1, x4, x11
    adcs x19, x19, x1
    mul x1, x4, x13
    adcs x20, x20, x1
    umulh x1, x4, x13
    adcs x21, x21, x1
    mul x1, x6, x13
    adcs x22, x22, x1
    umulh x1, x6, x13
    adcs x23, x23, x1
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x5, x10
    adds x17, x17, x1
    umulh x1, x5, x10
    adcs x19, x19, x1
    mul x1, x5, x12
    adcs x20, x20, x1
    umulh x1, x5, x12
    adcs x21, x21, x1
    mul x1, x7, x12
    adcs x22, x22, x1
    umulh x1, x7, x12
    adcs x23, x23, x1
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x6, x11
    adds x20, x20, x1
    umulh x1, x6, x11
    adcs x21, x21, x1
    adcs x22, x22, xzr
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    mul x1, x7, x10
    adds x20, x20, x1
    umulh x1, x7, x10
    adcs x21, x21, x1
    adcs x22, x22, xzr
    adcs x23, x23, xzr
    adcs x24, x24, xzr
    adcs x25, x25, xzr
    adc x26, x26, xzr
    tbz x7, #63, .Llz_l6_mul12_c17_sa_ls64_sa_done
    subs x21, x21, x10
    sbcs x22, x22, x11
    sbcs x23, x23, x12
    sbcs x24, x24, x13
    sbcs x25, x25, x14
    sbcs x26, x26, x15
.Llz_l6_mul12_c17_sa_ls64_sa_done:
    tbz x15, #63, .Llz_l6_mul12_c17_sa_ls64_sb_done
    subs x21, x21, x2
    sbcs x22, x22, x3
    sbcs x23, x23, x4
    sbcs x24, x24, x5
    sbcs x25, x25, x6
    sbcs x26, x26, x7
.Llz_l6_mul12_c17_sa_ls64_sb_done:
    stp x8, x9, [x0, #0]
    stp x16, x17, [x0, #16]
    stp x19, x20, [x0, #32]
    stp x21, x22, [x0, #48]
    stp x23, x24, [x0, #64]
    stp x25, x26, [x0, #80]
    ldr x26, [sp], #16
    ldp x24, x25, [sp], #16
    ret
.size lz_l6_mul12_c17_sa_ls64, .-lz_l6_mul12_c17_sa_ls64
