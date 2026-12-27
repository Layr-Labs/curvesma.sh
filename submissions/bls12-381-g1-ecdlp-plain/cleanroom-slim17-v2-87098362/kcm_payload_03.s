    ldp x12, x13, [x11, #0]
    sub x0, x0, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_0
.Lkcm16_wsd6_cmq_w48_bback_5_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_1
.Lkcm16_wsd6_cmq_w48_bback_5_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_2
.Lkcm16_wsd6_cmq_w48_bback_5_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_3
.Lkcm16_wsd6_cmq_w48_bback_5_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_4
.Lkcm16_wsd6_cmq_w48_bback_5_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_5
.Lkcm16_wsd6_cmq_w48_bback_5_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_6
.Lkcm16_wsd6_cmq_w48_bback_5_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_7
.Lkcm16_wsd6_cmq_w48_bback_5_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_8
.Lkcm16_wsd6_cmq_w48_bback_5_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_5_9
.Lkcm16_wsd6_cmq_w48_bback_5_9:
    add x11, x20, #400
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw6_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw6_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw6_1_keep:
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
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_0
.Lkcm16_wsd6_cmq_w48_bback_6_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_1
.Lkcm16_wsd6_cmq_w48_bback_6_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_2
.Lkcm16_wsd6_cmq_w48_bback_6_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_3
.Lkcm16_wsd6_cmq_w48_bback_6_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_4
.Lkcm16_wsd6_cmq_w48_bback_6_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_5
.Lkcm16_wsd6_cmq_w48_bback_6_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_6
.Lkcm16_wsd6_cmq_w48_bback_6_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_7
.Lkcm16_wsd6_cmq_w48_bback_6_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_8
.Lkcm16_wsd6_cmq_w48_bback_6_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_6_9
.Lkcm16_wsd6_cmq_w48_bback_6_9:
    add x11, x20, #480
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw7_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw7_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw7_1_keep:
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
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_0
.Lkcm16_wsd6_cmq_w48_bback_7_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_1
.Lkcm16_wsd6_cmq_w48_bback_7_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_2
.Lkcm16_wsd6_cmq_w48_bback_7_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_3
.Lkcm16_wsd6_cmq_w48_bback_7_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_4
.Lkcm16_wsd6_cmq_w48_bback_7_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_5
.Lkcm16_wsd6_cmq_w48_bback_7_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_6
.Lkcm16_wsd6_cmq_w48_bback_7_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_7
.Lkcm16_wsd6_cmq_w48_bback_7_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_8
.Lkcm16_wsd6_cmq_w48_bback_7_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_7_9
.Lkcm16_wsd6_cmq_w48_bback_7_9:
    add x11, x20, #560
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw8_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw8_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw8_1_keep:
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
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_0
.Lkcm16_wsd6_cmq_w48_bback_8_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_1
.Lkcm16_wsd6_cmq_w48_bback_8_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_2
.Lkcm16_wsd6_cmq_w48_bback_8_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_3
.Lkcm16_wsd6_cmq_w48_bback_8_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_4
.Lkcm16_wsd6_cmq_w48_bback_8_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_5
.Lkcm16_wsd6_cmq_w48_bback_8_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_6
.Lkcm16_wsd6_cmq_w48_bback_8_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_7
.Lkcm16_wsd6_cmq_w48_bback_8_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_8
.Lkcm16_wsd6_cmq_w48_bback_8_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_8_9
.Lkcm16_wsd6_cmq_w48_bback_8_9:
    add x11, x20, #640
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw9_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw9_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw9_1_keep:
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
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_0
.Lkcm16_wsd6_cmq_w48_bback_9_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_1
.Lkcm16_wsd6_cmq_w48_bback_9_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_2
.Lkcm16_wsd6_cmq_w48_bback_9_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_3
.Lkcm16_wsd6_cmq_w48_bback_9_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_4
.Lkcm16_wsd6_cmq_w48_bback_9_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_5
.Lkcm16_wsd6_cmq_w48_bback_9_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_6
.Lkcm16_wsd6_cmq_w48_bback_9_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_7
.Lkcm16_wsd6_cmq_w48_bback_9_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_8
.Lkcm16_wsd6_cmq_w48_bback_9_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_9_9
.Lkcm16_wsd6_cmq_w48_bback_9_9:
    add x11, x20, #720
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw10_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw10_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw10_1_keep:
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
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_0
.Lkcm16_wsd6_cmq_w48_bback_10_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_1
.Lkcm16_wsd6_cmq_w48_bback_10_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_2
.Lkcm16_wsd6_cmq_w48_bback_10_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_3
.Lkcm16_wsd6_cmq_w48_bback_10_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_4
.Lkcm16_wsd6_cmq_w48_bback_10_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_5
.Lkcm16_wsd6_cmq_w48_bback_10_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_6
.Lkcm16_wsd6_cmq_w48_bback_10_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_7
.Lkcm16_wsd6_cmq_w48_bback_10_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_8
.Lkcm16_wsd6_cmq_w48_bback_10_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_10_9
.Lkcm16_wsd6_cmq_w48_bback_10_9:
    add x11, x20, #800
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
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
    b.lo .Lkcm16_wsd6_cmq_w48_rw11_1_keep
    add x1, x23, #64
    ld64b x10, [x1]
    subs x4, x4, x10
    sbcs x5, x5, x11
    sbcs x6, x6, x12
    sbcs x7, x7, x13
    sbcs x8, x8, x14
    sbcs x9, x9, x15
    b.cs .Lkcm16_wsd6_cmq_w48_rw11_1_keep
    adds x4, x4, x10
    adcs x5, x5, x11
    adcs x6, x6, x12
    adcs x7, x7, x13
    adcs x8, x8, x14
    adcs x9, x9, x15
.Lkcm16_wsd6_cmq_w48_rw11_1_keep:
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
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_0
.Lkcm16_wsd6_cmq_w48_bback_11_0:
    lsr x11, x1, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #16]
    sub x1, x1, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_1
.Lkcm16_wsd6_cmq_w48_bback_11_1:
    lsr x11, x2, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #32]
    sub x2, x2, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_2
.Lkcm16_wsd6_cmq_w48_bback_11_2:
    lsr x11, x3, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #48]
    sub x3, x3, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_3
.Lkcm16_wsd6_cmq_w48_bback_11_3:
    lsr x11, x4, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #64]
    sub x4, x4, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_4
.Lkcm16_wsd6_cmq_w48_bback_11_4:
    lsr x11, x5, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #80]
    sub x5, x5, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_5
.Lkcm16_wsd6_cmq_w48_bback_11_5:
    lsr x11, x6, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #96]
    sub x6, x6, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_6
.Lkcm16_wsd6_cmq_w48_bback_11_6:
    lsr x11, x7, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #112]
    sub x7, x7, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_7
.Lkcm16_wsd6_cmq_w48_bback_11_7:
    lsr x11, x8, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #128]
    sub x8, x8, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_8
.Lkcm16_wsd6_cmq_w48_bback_11_8:
    lsr x11, x9, #52
    add x11, x25, x11, lsl #8
    ldp x12, x13, [x11, #144]
    sub x9, x9, x12
    tbnz x13, #63, .Lkcm16_wsd6_cmq_w48_bslow_11_9
.Lkcm16_wsd6_cmq_w48_bback_11_9:
    add x11, x20, #880
    stp x0, x1, [x11, #0]
    stp x2, x3, [x11, #16]
    stp x4, x5, [x11, #32]
    stp x6, x7, [x11, #48]
    stp x8, x9, [x11, #64]
    b .Lkcm16_wsd6_cmq_w48_skipslow
.Lkcm16_wsd6_cmq_w48_bslow_0_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_0
.Lkcm16_wsd6_cmq_w48_bslow_0_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_1
.Lkcm16_wsd6_cmq_w48_bslow_0_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_2
.Lkcm16_wsd6_cmq_w48_bslow_0_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_3
.Lkcm16_wsd6_cmq_w48_bslow_0_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_4
.Lkcm16_wsd6_cmq_w48_bslow_0_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_5
.Lkcm16_wsd6_cmq_w48_bslow_0_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_6
.Lkcm16_wsd6_cmq_w48_bslow_0_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_7
.Lkcm16_wsd6_cmq_w48_bslow_0_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_8
.Lkcm16_wsd6_cmq_w48_bslow_0_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_0_9
.Lkcm16_wsd6_cmq_w48_bslow_1_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_0
.Lkcm16_wsd6_cmq_w48_bslow_1_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_1
.Lkcm16_wsd6_cmq_w48_bslow_1_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_2
.Lkcm16_wsd6_cmq_w48_bslow_1_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_3
.Lkcm16_wsd6_cmq_w48_bslow_1_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_4
.Lkcm16_wsd6_cmq_w48_bslow_1_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_5
.Lkcm16_wsd6_cmq_w48_bslow_1_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_6
.Lkcm16_wsd6_cmq_w48_bslow_1_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_7
.Lkcm16_wsd6_cmq_w48_bslow_1_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_8
.Lkcm16_wsd6_cmq_w48_bslow_1_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_1_9
.Lkcm16_wsd6_cmq_w48_bslow_2_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_0
.Lkcm16_wsd6_cmq_w48_bslow_2_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_1
.Lkcm16_wsd6_cmq_w48_bslow_2_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_2
.Lkcm16_wsd6_cmq_w48_bslow_2_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_3
.Lkcm16_wsd6_cmq_w48_bslow_2_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_4
.Lkcm16_wsd6_cmq_w48_bslow_2_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_5
.Lkcm16_wsd6_cmq_w48_bslow_2_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_6
.Lkcm16_wsd6_cmq_w48_bslow_2_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_7
.Lkcm16_wsd6_cmq_w48_bslow_2_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_8
.Lkcm16_wsd6_cmq_w48_bslow_2_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_2_9
.Lkcm16_wsd6_cmq_w48_bslow_3_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_0
.Lkcm16_wsd6_cmq_w48_bslow_3_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_1
.Lkcm16_wsd6_cmq_w48_bslow_3_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_2
.Lkcm16_wsd6_cmq_w48_bslow_3_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_3
.Lkcm16_wsd6_cmq_w48_bslow_3_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_4
.Lkcm16_wsd6_cmq_w48_bslow_3_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_5
.Lkcm16_wsd6_cmq_w48_bslow_3_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_6
.Lkcm16_wsd6_cmq_w48_bslow_3_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_7
.Lkcm16_wsd6_cmq_w48_bslow_3_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_8
.Lkcm16_wsd6_cmq_w48_bslow_3_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_3_9
.Lkcm16_wsd6_cmq_w48_bslow_4_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_0
.Lkcm16_wsd6_cmq_w48_bslow_4_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_1
.Lkcm16_wsd6_cmq_w48_bslow_4_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_2
.Lkcm16_wsd6_cmq_w48_bslow_4_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_3
.Lkcm16_wsd6_cmq_w48_bslow_4_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_4
.Lkcm16_wsd6_cmq_w48_bslow_4_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_5
.Lkcm16_wsd6_cmq_w48_bslow_4_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_6
.Lkcm16_wsd6_cmq_w48_bslow_4_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_7
.Lkcm16_wsd6_cmq_w48_bslow_4_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_8
.Lkcm16_wsd6_cmq_w48_bslow_4_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_4_9
.Lkcm16_wsd6_cmq_w48_bslow_5_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_0
.Lkcm16_wsd6_cmq_w48_bslow_5_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_1
.Lkcm16_wsd6_cmq_w48_bslow_5_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_2
.Lkcm16_wsd6_cmq_w48_bslow_5_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_3
.Lkcm16_wsd6_cmq_w48_bslow_5_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_4
.Lkcm16_wsd6_cmq_w48_bslow_5_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_5
.Lkcm16_wsd6_cmq_w48_bslow_5_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_6
.Lkcm16_wsd6_cmq_w48_bslow_5_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_7
.Lkcm16_wsd6_cmq_w48_bslow_5_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_8
.Lkcm16_wsd6_cmq_w48_bslow_5_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_5_9
.Lkcm16_wsd6_cmq_w48_bslow_6_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_0
.Lkcm16_wsd6_cmq_w48_bslow_6_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_1
.Lkcm16_wsd6_cmq_w48_bslow_6_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_2
.Lkcm16_wsd6_cmq_w48_bslow_6_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_3
.Lkcm16_wsd6_cmq_w48_bslow_6_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_4
.Lkcm16_wsd6_cmq_w48_bslow_6_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_5
.Lkcm16_wsd6_cmq_w48_bslow_6_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_6
.Lkcm16_wsd6_cmq_w48_bslow_6_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_7
.Lkcm16_wsd6_cmq_w48_bslow_6_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_8
.Lkcm16_wsd6_cmq_w48_bslow_6_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_6_9
.Lkcm16_wsd6_cmq_w48_bslow_7_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_0
.Lkcm16_wsd6_cmq_w48_bslow_7_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_1
.Lkcm16_wsd6_cmq_w48_bslow_7_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_2
.Lkcm16_wsd6_cmq_w48_bslow_7_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_3
.Lkcm16_wsd6_cmq_w48_bslow_7_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_4
.Lkcm16_wsd6_cmq_w48_bslow_7_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_5
.Lkcm16_wsd6_cmq_w48_bslow_7_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_6
.Lkcm16_wsd6_cmq_w48_bslow_7_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_7
.Lkcm16_wsd6_cmq_w48_bslow_7_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_8
.Lkcm16_wsd6_cmq_w48_bslow_7_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_7_9
.Lkcm16_wsd6_cmq_w48_bslow_8_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_0
.Lkcm16_wsd6_cmq_w48_bslow_8_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_1
.Lkcm16_wsd6_cmq_w48_bslow_8_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_2
.Lkcm16_wsd6_cmq_w48_bslow_8_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_3
.Lkcm16_wsd6_cmq_w48_bslow_8_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_4
.Lkcm16_wsd6_cmq_w48_bslow_8_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_5
.Lkcm16_wsd6_cmq_w48_bslow_8_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_6
.Lkcm16_wsd6_cmq_w48_bslow_8_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_7
.Lkcm16_wsd6_cmq_w48_bslow_8_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_8
.Lkcm16_wsd6_cmq_w48_bslow_8_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_8_9
.Lkcm16_wsd6_cmq_w48_bslow_9_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_0
.Lkcm16_wsd6_cmq_w48_bslow_9_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_1
.Lkcm16_wsd6_cmq_w48_bslow_9_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_2
.Lkcm16_wsd6_cmq_w48_bslow_9_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_3
.Lkcm16_wsd6_cmq_w48_bslow_9_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_4
.Lkcm16_wsd6_cmq_w48_bslow_9_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_5
.Lkcm16_wsd6_cmq_w48_bslow_9_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_6
.Lkcm16_wsd6_cmq_w48_bslow_9_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_7
.Lkcm16_wsd6_cmq_w48_bslow_9_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_8
.Lkcm16_wsd6_cmq_w48_bslow_9_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_9_9
.Lkcm16_wsd6_cmq_w48_bslow_10_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_0
.Lkcm16_wsd6_cmq_w48_bslow_10_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_1
.Lkcm16_wsd6_cmq_w48_bslow_10_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_2
.Lkcm16_wsd6_cmq_w48_bslow_10_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_3
.Lkcm16_wsd6_cmq_w48_bslow_10_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_4
.Lkcm16_wsd6_cmq_w48_bslow_10_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_5
.Lkcm16_wsd6_cmq_w48_bslow_10_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_6
.Lkcm16_wsd6_cmq_w48_bslow_10_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_7
.Lkcm16_wsd6_cmq_w48_bslow_10_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_8
.Lkcm16_wsd6_cmq_w48_bslow_10_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_10_9
.Lkcm16_wsd6_cmq_w48_bslow_11_0:
    ubfx x13, x13, #0, #60
    cmp x0, x13, lsr #1
    sub x12, x0, x13
    csel x0, x12, x0, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_0
.Lkcm16_wsd6_cmq_w48_bslow_11_1:
    ubfx x13, x13, #0, #60
    cmp x1, x13, lsr #1
    sub x12, x1, x13
    csel x1, x12, x1, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_1
.Lkcm16_wsd6_cmq_w48_bslow_11_2:
    ubfx x13, x13, #0, #60
    cmp x2, x13, lsr #1
    sub x12, x2, x13
    csel x2, x12, x2, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_2
.Lkcm16_wsd6_cmq_w48_bslow_11_3:
    ubfx x13, x13, #0, #60
    cmp x3, x13, lsr #1
    sub x12, x3, x13
    csel x3, x12, x3, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_3
.Lkcm16_wsd6_cmq_w48_bslow_11_4:
    ubfx x13, x13, #0, #60
    cmp x4, x13, lsr #1
    sub x12, x4, x13
    csel x4, x12, x4, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_4
.Lkcm16_wsd6_cmq_w48_bslow_11_5:
    ubfx x13, x13, #0, #60
    cmp x5, x13, lsr #1
    sub x12, x5, x13
    csel x5, x12, x5, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_5
.Lkcm16_wsd6_cmq_w48_bslow_11_6:
    ubfx x13, x13, #0, #60
    cmp x6, x13, lsr #1
    sub x12, x6, x13
    csel x6, x12, x6, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_6
.Lkcm16_wsd6_cmq_w48_bslow_11_7:
    ubfx x13, x13, #0, #60
    cmp x7, x13, lsr #1
    sub x12, x7, x13
    csel x7, x12, x7, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_7
.Lkcm16_wsd6_cmq_w48_bslow_11_8:
    ubfx x13, x13, #0, #60
    cmp x8, x13, lsr #1
    sub x12, x8, x13
    csel x8, x12, x8, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_8
.Lkcm16_wsd6_cmq_w48_bslow_11_9:
    ubfx x13, x13, #0, #60
    cmp x9, x13, lsr #1
    sub x12, x9, x13
    csel x9, x12, x9, hi
    b .Lkcm16_wsd6_cmq_w48_bback_11_9
.Lkcm16_wsd6_cmq_w48_skipslow:
    ldr x9, [sp, #96]
    ldp x19, x20, [sp, #0]
    ldp x21, x22, [sp, #16]
    ldp x23, x24, [sp, #32]
    ldp x25, x26, [sp, #48]
    ldp x27, x28, [sp, #64]
    ldp x29, x30, [sp, #80]
    mov sp, x9
    ret
.size kcm16_wsd6_cmq_w48, .-kcm16_wsd6_cmq_w48
