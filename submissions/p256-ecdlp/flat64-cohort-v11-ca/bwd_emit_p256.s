.text
.p2align 2
.globl mont1_delta_add_p256
mont1_delta_add_p256:
    ldp x4, x5, [x2, #0]
    ldp x6, x7, [x2, #16]
    mul x8, x4, x3
    umulh x9, x4, x3
    mul x10, x5, x3
    umulh x11, x5, x3
    adds x9, x9, x10
    mul x10, x6, x3
    umulh x12, x6, x3
    adcs x10, x10, x11
    mul x11, x7, x3
    umulh x13, x7, x3
    adcs x11, x11, x12
    adc x12, x13, xzr
    lsl x13, x8, #32
    lsr x14, x8, #32
    adds x9, x9, x13
    adcs x10, x10, x14
    adcs x11, x11, x8
    adcs x12, x12, x8
    adc x15, xzr, xzr
    subs x11, x11, x13
    sbcs x12, x12, x14
    sbc x15, x15, xzr
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    adds x9, x9, x4
    adcs x10, x10, x5
    adcs x11, x11, x6
    adcs x12, x12, x7
    adc x15, x15, xzr
    cbz x15, L_m1d_done
    orr x13, xzr, #0xFFFFFFFF
    orr x14, xzr, #0xFFFFFFFF00000001
L_m1d_fold:
    adds x9, x9, #1
    sbcs x10, x10, x13
    sbcs x11, x11, xzr
    sbcs x12, x12, x14
    b.cs L_m1d_fold
    subs x15, x15, #1
    b.ne L_m1d_fold
L_m1d_done:
    stp x9, x10, [x0, #0]
    stp x11, x12, [x0, #16]
    ret
.globl bwd_pair_p256
bwd_pair_p256:
    stp x19, x20, [sp, #-320]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    ldp x19, x20, [x0, #0]
    mov x5, #384
    sub x1, x1, #1
    mul x5, x1, x5
    sub x5, x20, x5
    str x5, [sp, #112]
    ldp x4, x6, [x0, #16]
    stp x4, x6, [sp, #96]
    ldp x7, x8, [x0, #32]
    str x8, [sp, #128]
    ldr x9, [x19, #240]
    stp x7, x9, [sp, #136]
    ldr x10, [x0, #48]
    lsr x11, x9, #36
    orr x10, x10, x11
    str x10, [sp, #152]
L_bp_loop:
    ldp x21, x14, [sp, #96]
    ld64b x0, [x14]
    ldp x24, x25, [x21, #0]
    ldp x26, x27, [x21, #16]
    mul x4, x0, x24
    umulh x5, x0, x24
    mul x12, x1, x24
    umulh x6, x1, x24
    adds x5, x5, x12
    mul x12, x2, x24
    umulh x7, x2, x24
    adcs x6, x6, x12
    mul x12, x3, x24
    umulh x8, x3, x24
    adcs x7, x7, x12
    adc x8, x8, xzr
    mul x12, x0, x25
    adds x5, x5, x12
    mul x12, x1, x25
    adcs x6, x6, x12
    mul x12, x2, x25
    adcs x7, x7, x12
    mul x12, x3, x25
    adcs x8, x8, x12
    adc x9, xzr, xzr
    umulh x12, x0, x25
    adds x6, x6, x12
    umulh x12, x1, x25
    adcs x7, x7, x12
    umulh x12, x2, x25
    adcs x8, x8, x12
    umulh x12, x3, x25
    adc x9, x9, x12
    mul x12, x0, x26
    adds x6, x6, x12
    mul x12, x1, x26
    adcs x7, x7, x12
    mul x12, x2, x26
    adcs x8, x8, x12
    mul x12, x3, x26
    adcs x9, x9, x12
    adc x10, xzr, xzr
    umulh x12, x0, x26
    adds x7, x7, x12
    umulh x12, x1, x26
    adcs x8, x8, x12
    umulh x12, x2, x26
    adcs x9, x9, x12
    umulh x12, x3, x26
    adc x10, x10, x12
    mul x12, x0, x27
    adds x7, x7, x12
    mul x12, x1, x27
    adcs x8, x8, x12
    mul x12, x2, x27
    adcs x9, x9, x12
    mul x12, x3, x27
    adcs x10, x10, x12
    adc x11, xzr, xzr
    umulh x12, x0, x27
    adds x8, x8, x12
    umulh x12, x1, x27
    adcs x9, x9, x12
    umulh x12, x2, x27
    adcs x10, x10, x12
    umulh x12, x3, x27
    adc x11, x11, x12
    adds x5, x5, x4, lsl #32
    extr x0, x5, x4, #32
    adcs x6, x6, x0
    extr x1, x6, x5, #32
    adcs x7, x7, x1
    adcs x2, x4, x5
    adcs x3, x5, x6
    adcs x12, x6, xzr
    adc x13, xzr, xzr
    subs x7, x7, x4, lsl #32
    sbcs x2, x2, x0
    sbcs x3, x3, x1
    sbcs x12, x12, xzr
    sbc x13, x13, xzr
    adds x7, x7, x4
    extr x15, x7, x6, #32
    lsr x16, x7, #32
    adcs x2, x2, x15
    adcs x3, x3, x16
    adcs x12, x12, x7
    adc x13, x13, x7
    subs x0, x12, x15
    sbc x1, x13, x16
    adds x24, x2, x8
    adcs x25, x3, x9
    adcs x26, x0, x10
    adcs x27, x1, x11
    b.cc L_bp_i12_done
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x24, x24, #1
    sbcs x25, x25, x4
    sbcs x26, x26, xzr
    sbc x27, x27, x5
L_bp_i12_done:
    ld64b x0, [x14]
    ldp x28, x29, [x21, #32]
    ldp x16, x17, [x21, #48]
    mul x4, x0, x28
    umulh x5, x0, x28
    mul x12, x1, x28
    umulh x6, x1, x28
    adds x5, x5, x12
    mul x12, x2, x28
    umulh x7, x2, x28
    adcs x6, x6, x12
    mul x12, x3, x28
    umulh x8, x3, x28
    adcs x7, x7, x12
    adc x8, x8, xzr
    mul x12, x0, x29
    adds x5, x5, x12
    mul x12, x1, x29
    adcs x6, x6, x12
    mul x12, x2, x29
    adcs x7, x7, x12
    mul x12, x3, x29
    adcs x8, x8, x12
    adc x9, xzr, xzr
    umulh x12, x0, x29
    adds x6, x6, x12
    umulh x12, x1, x29
    adcs x7, x7, x12
    umulh x12, x2, x29
    adcs x8, x8, x12
    umulh x12, x3, x29
    adc x9, x9, x12
    mul x12, x0, x16
    adds x6, x6, x12
    mul x12, x1, x16
    adcs x7, x7, x12
    mul x12, x2, x16
    adcs x8, x8, x12
    mul x12, x3, x16
    adcs x9, x9, x12
    adc x10, xzr, xzr
    umulh x12, x0, x16
    adds x7, x7, x12
    umulh x12, x1, x16
    adcs x8, x8, x12
    umulh x12, x2, x16
    adcs x9, x9, x12
    umulh x12, x3, x16
    adc x10, x10, x12
    mul x12, x0, x17
    adds x7, x7, x12
    mul x12, x1, x17
    adcs x8, x8, x12
    mul x12, x2, x17
    adcs x9, x9, x12
    mul x12, x3, x17
    adcs x10, x10, x12
    adc x11, xzr, xzr
    umulh x12, x0, x17
    adds x8, x8, x12
    umulh x12, x1, x17
    adcs x9, x9, x12
    umulh x12, x2, x17
    adcs x10, x10, x12
    umulh x12, x3, x17
    adc x11, x11, x12
    adds x5, x5, x4, lsl #32
    extr x0, x5, x4, #32
    adcs x6, x6, x0
    extr x1, x6, x5, #32
    adcs x7, x7, x1
    adcs x2, x4, x5
    adcs x3, x5, x6
    adcs x12, x6, xzr
    adc x13, xzr, xzr
    subs x7, x7, x4, lsl #32
    sbcs x2, x2, x0
    sbcs x3, x3, x1
    sbcs x12, x12, xzr
    sbc x13, x13, xzr
    adds x7, x7, x4
    extr x15, x7, x6, #32
    lsr x23, x7, #32
    adcs x2, x2, x15
    adcs x3, x3, x23
    adcs x12, x12, x7
    adc x13, x13, x7
    subs x0, x12, x15
    sbc x1, x13, x23
    adds x28, x2, x8
    adcs x29, x3, x9
    adcs x16, x0, x10
    adcs x17, x1, x11
    b.cc L_bp_bn_done
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x28, x28, #1
    sbcs x29, x29, x4
    sbcs x16, x16, xzr
    sbc x17, x17, x5
L_bp_bn_done:
    stp x28, x29, [x14, #0]
    stp x16, x17, [x14, #16]
    sub x21, x21, #64
    str x21, [sp, #96]
    ldp x0, x1, [x19, #128]
    ldp x2, x3, [x19, #144]
    ldp x4, x5, [x20, #256]
    ldp x6, x7, [x20, #272]
    adds x0, x0, x4
    adcs x1, x1, x5
    adcs x2, x2, x6
    adcs x3, x3, x7
    b.cc L_bp_tmx2_ok
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x0, x0, #1
    sbcs x1, x1, x4
    sbcs x2, x2, xzr
    sbc x3, x3, x5
L_bp_tmx2_ok:
    mul x4, x24, x0
    umulh x5, x24, x0
    mul x12, x25, x0
    umulh x6, x25, x0
    adds x5, x5, x12
    mul x12, x26, x0
    umulh x7, x26, x0
    adcs x6, x6, x12
    mul x12, x27, x0
    umulh x8, x27, x0
    adcs x7, x7, x12
    adc x8, x8, xzr
    mul x12, x24, x1
    adds x5, x5, x12
    mul x12, x25, x1
    adcs x6, x6, x12
    mul x12, x26, x1
    adcs x7, x7, x12
    mul x12, x27, x1
    adcs x8, x8, x12
    adc x9, xzr, xzr
    umulh x12, x24, x1
    adds x6, x6, x12
    umulh x12, x25, x1
    adcs x7, x7, x12
    umulh x12, x26, x1
    adcs x8, x8, x12
    umulh x12, x27, x1
    adc x9, x9, x12
    mul x12, x24, x2
    adds x6, x6, x12
    mul x12, x25, x2
    adcs x7, x7, x12
    mul x12, x26, x2
    adcs x8, x8, x12
    mul x12, x27, x2
    adcs x9, x9, x12
    adc x10, xzr, xzr
    umulh x12, x24, x2
    adds x7, x7, x12
    umulh x12, x25, x2
    adcs x8, x8, x12
    umulh x12, x26, x2
    adcs x9, x9, x12
    umulh x12, x27, x2
    adc x10, x10, x12
    mul x12, x24, x3
    adds x7, x7, x12
    mul x12, x25, x3
    adcs x8, x8, x12
    mul x12, x26, x3
    adcs x9, x9, x12
    mul x12, x27, x3
    adcs x10, x10, x12
    adc x11, xzr, xzr
    umulh x12, x24, x3
    adds x8, x8, x12
    umulh x12, x25, x3
    adcs x9, x9, x12
    umulh x12, x26, x3
    adcs x10, x10, x12
    umulh x12, x27, x3
    adc x11, x11, x12
    adds x5, x5, x4, lsl #32
    extr x0, x5, x4, #32
    adcs x6, x6, x0
    extr x1, x6, x5, #32
    adcs x7, x7, x1
    adcs x2, x4, x5
    adcs x3, x5, x6
    adcs x12, x6, xzr
    adc x13, xzr, xzr
    subs x7, x7, x4, lsl #32
    sbcs x2, x2, x0
    sbcs x3, x3, x1
    sbcs x12, x12, xzr
    sbc x13, x13, xzr
    adds x7, x7, x4
    extr x14, x7, x6, #32
    lsr x15, x7, #32
    adcs x2, x2, x14
    adcs x3, x3, x15
    adcs x12, x12, x7
    adc x13, x13, x7
    subs x0, x12, x14
    sbc x1, x13, x15
    adds x28, x2, x8
    adcs x29, x3, x9
    adcs x16, x0, x10
    adcs x17, x1, x11
    b.cc L_bp_i1_done
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x28, x28, #1
    sbcs x29, x29, x4
    sbcs x16, x16, xzr
    sbc x17, x17, x5
L_bp_i1_done:
    ldr x3, [x20, #288]
    mul x8, x24, x3
    umulh x9, x24, x3
    mul x10, x25, x3
    umulh x11, x25, x3
    adds x9, x9, x10
    mul x10, x26, x3
    umulh x12, x26, x3
    adcs x10, x10, x11
    mul x11, x27, x3
    umulh x13, x27, x3
    adcs x11, x11, x12
    adc x12, x13, xzr
    lsl x13, x8, #32
    lsr x14, x8, #32
    adds x9, x9, x13
    adcs x10, x10, x14
    adcs x11, x11, x8
    adcs x12, x12, x8
    adc x15, xzr, xzr
    subs x11, x11, x13
    sbcs x12, x12, x14
    sbc x15, x15, xzr
    adds x9, x9, x28
    adcs x10, x10, x29
    adcs x11, x11, x16
    adcs x12, x12, x17
    adc x15, x15, xzr
    cbz x15, L_bp_i2_done
    orr x13, xzr, #0xFFFFFFFF
    orr x14, xzr, #0xFFFFFFFF00000001
    adds x9, x9, #1
    sbcs x10, x10, x13
    sbcs x11, x11, xzr
    sbcs x12, x12, x14
    b.cs L_bp_i2_fold2
    subs x15, x15, #1
    cbnz x15, L_bp_i2_fold2
L_bp_i2_done:
    stp x9, x10, [sp, #176]
    stp x11, x12, [sp, #192]
    // === LDEC x1: zero-spill 6-window c1 lookup ===
    ld64b x8, [x20]
    and x15, x28, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ldp x24, x25, [x15, #0]
    ldr x26, [x15, #16]
    extr x15, x29, x28, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    lsr x15, x29, #22
    add x15, x10, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    lsr x15, x17, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    // === LDEC x1: branchless zero-spill w = MontSqr(i), carry -> x30 ===
    mul x5, x28, x29
    umulh x6, x28, x29
    mul x12, x28, x16
    umulh x7, x28, x16
    adds x6, x6, x12
    mul x12, x28, x17
    umulh x8, x28, x17
    adcs x7, x7, x12
    mul x12, x29, x17
    umulh x9, x29, x17
    adcs x8, x8, x12
    mul x12, x16, x17
    umulh x10, x16, x17
    adcs x9, x9, x12
    adc x10, x10, xzr
    mul x12, x29, x16
    umulh x13, x29, x16
    adds x7, x7, x12
    adcs x8, x8, x13
    adcs x9, x9, xzr
    adc x10, x10, xzr
    adds x5, x5, x5
    adcs x6, x6, x6
    adcs x7, x7, x7
    adcs x8, x8, x8
    adcs x9, x9, x9
    adcs x10, x10, x10
    adc x11, xzr, xzr
    mul x4, x28, x28
    umulh x12, x28, x28
    mul x13, x29, x29
    adds x5, x5, x12
    adcs x6, x6, x13
    umulh x12, x29, x29
    mul x13, x16, x16
    adcs x7, x7, x12
    adcs x8, x8, x13
    umulh x12, x16, x16
    mul x13, x17, x17
    adcs x9, x9, x12
    adcs x10, x10, x13
    umulh x12, x17, x17
    adc x11, x11, x12
    adds x5, x5, x4, lsl #32
    extr x0, x5, x4, #32
    adcs x6, x6, x0
    extr x1, x6, x5, #32
    adcs x7, x7, x1
    adcs x2, x4, x5
    adcs x3, x5, x6
    adcs x12, x6, xzr
    adc x13, xzr, xzr
    subs x7, x7, x4, lsl #32
    sbcs x2, x2, x0
    sbcs x3, x3, x1
    sbcs x12, x12, xzr
    sbc x13, x13, xzr
    adds x7, x7, x4
    extr x14, x7, x6, #32
    lsr x15, x7, #32
    adcs x2, x2, x14
    adcs x3, x3, x15
    adcs x12, x12, x7
    adc x13, x13, x7
    subs x0, x12, x14
    sbc x1, x13, x15
    adds x21, x2, x8
    adcs x22, x3, x9
    adcs x23, x0, x10
    adcs x27, x1, x11
    adc x30, xzr, xzr
    // === LDEC x1: zero-spill 6-window comb lookup (win5 FIRST absorbs carry x30!) ===
    add x0, x20, #64
    ld64b x8, [x0]
    extr x15, x30, x27, #22
    add x15, x13, x15, lsl #6
    ldp x28, x29, [x15, #0]
    ldp x16, x17, [x15, #16]
    ldp x0, x1, [x15, #32]
    ldr x2, [x15, #48]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    and x15, x21, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, xzr, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    extr x15, x22, x21, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, x30, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    lsr x15, x22, #22
    add x15, x10, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, x30, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    and x15, x23, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, x30, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    extr x15, x27, x23, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, x30, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    // === LDEC x1: 1-insn LD64B carry fold -> (x8,x9,x10) + LD64B TP(2*yY; yX*w) ===
    add x0, x19, #256
    add x0, x0, x30, lsl #6
    ld64b x8, [x0]
    ld64b x0, [x19]
    umulh x11, x28, x0
    mul x12, x28, x1
    umulh x13, x28, x1
    mul x14, x28, x2
    umulh x15, x28, x2
    mul x27, x28, x3
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x27
    umulh x11, x29, x4
    mul x12, x29, x5
    umulh x13, x29, x5
    mul x14, x29, x6
    umulh x15, x29, x6
    mul x27, x29, x7
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x27
    add x15, x19, #64
    ld64b x0, [x15]
    umulh x11, x16, x0
    mul x12, x16, x1
    umulh x13, x16, x1
    mul x14, x16, x2
    umulh x15, x16, x2
    mul x27, x16, x3
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x27
    umulh x11, x17, x4
    mul x12, x17, x5
    umulh x13, x17, x5
    mul x14, x17, x6
    umulh x15, x17, x6
    mul x27, x17, x7
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x27
    // === LDEC x1: Emit L+ and L- (GUARD_BITS=18, w0=L1 untouched!) ===
    ldp x21, x22, [sp, #136]
    ldr x23, [sp, #152]
    ldp x13, x7, [x20, #296]
    mov x15, #32
    subs x1, x24, x8
    sbcs x0, x25, x9
    sbc x2, x26, x10
    bfi x1, x13, #0, #18
    lsr x4, x2, #28
    bfi x2, x22, #28, #36
    add x5, x21, x4, lsl #3
    ldadd x15, x6, [x5]
    tbnz x6, #12, L_flp_x1
L_flp_ret_x1:
    stp x0, x1, [x6, #0]
    stp x2, x23, [x6, #16]
    adds x1, x24, x8
    adcs x0, x25, x9
    adc x2, x26, x10
    bfi x1, x7, #0, #18
    lsr x4, x2, #28
    bfi x2, x22, #28, #36
    add x5, x21, x4, lsl #3
    ldadd x15, x6, [x5]
    tbnz x6, #12, L_flm_x1
L_flm_ret_x1:
    stp x0, x1, [x6, #0]
    stp x2, x23, [x6, #16]
    ldp x28, x29, [sp, #176]
    ldp x16, x17, [sp, #192]
    // === LDEC x2: zero-spill 6-window c1 lookup ===
    add x0, x20, #128
    ld64b x8, [x0]
    and x15, x28, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ldp x24, x25, [x15, #0]
    ldr x26, [x15, #16]
    extr x15, x29, x28, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    lsr x15, x29, #22
    add x15, x10, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    lsr x15, x17, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    // === LDEC x2: branchless zero-spill w = MontSqr(i), carry -> x30 ===
    mul x5, x28, x29
    umulh x6, x28, x29
    mul x12, x28, x16
    umulh x7, x28, x16
    adds x6, x6, x12
    mul x12, x28, x17
    umulh x8, x28, x17
    adcs x7, x7, x12
    mul x12, x29, x17
    umulh x9, x29, x17
    adcs x8, x8, x12
    mul x12, x16, x17
    umulh x10, x16, x17
    adcs x9, x9, x12
    adc x10, x10, xzr
    mul x12, x29, x16
    umulh x13, x29, x16
    adds x7, x7, x12
    adcs x8, x8, x13
    adcs x9, x9, xzr
    adc x10, x10, xzr
    adds x5, x5, x5
    adcs x6, x6, x6
    adcs x7, x7, x7
    adcs x8, x8, x8
    adcs x9, x9, x9
    adcs x10, x10, x10
    adc x11, xzr, xzr
    mul x4, x28, x28
    umulh x12, x28, x28
    mul x13, x29, x29
    adds x5, x5, x12
    adcs x6, x6, x13
    umulh x12, x29, x29
    mul x13, x16, x16
    adcs x7, x7, x12
    adcs x8, x8, x13
    umulh x12, x16, x16
    mul x13, x17, x17
    adcs x9, x9, x12
    adcs x10, x10, x13
    umulh x12, x17, x17
    adc x11, x11, x12
    adds x5, x5, x4, lsl #32
    extr x0, x5, x4, #32
    adcs x6, x6, x0
    extr x1, x6, x5, #32
    adcs x7, x7, x1
    adcs x2, x4, x5
    adcs x3, x5, x6
    adcs x12, x6, xzr
    adc x13, xzr, xzr
    subs x7, x7, x4, lsl #32
    sbcs x2, x2, x0
    sbcs x3, x3, x1
    sbcs x12, x12, xzr
    sbc x13, x13, xzr
    adds x7, x7, x4
    extr x14, x7, x6, #32
    lsr x15, x7, #32
    adcs x2, x2, x14
    adcs x3, x3, x15
    adcs x12, x12, x7
    adc x13, x13, x7
    subs x0, x12, x14
    sbc x1, x13, x15
    adds x21, x2, x8
    adcs x22, x3, x9
    adcs x23, x0, x10
    adcs x27, x1, x11
    adc x30, xzr, xzr
    // === LDEC x2: zero-spill 6-window comb lookup (win5 FIRST absorbs carry x30!) ===
    add x0, x20, #192
    ld64b x8, [x0]
    extr x15, x30, x27, #22
    add x15, x13, x15, lsl #6
    ldp x28, x29, [x15, #0]
    ldp x16, x17, [x15, #16]
    ldp x0, x1, [x15, #32]
    ldr x2, [x15, #48]
    adds x24, x24, x0
    adcs x25, x25, x1
    adc x26, x26, x2
    and x15, x21, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, xzr, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    extr x15, x22, x21, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, x30, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    lsr x15, x22, #22
    add x15, x10, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, x30, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    and x15, x23, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, x30, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    extr x15, x27, x23, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x0, [x15]
    adds x28, x28, x0
    adcs x29, x29, x1
    adcs x16, x16, x2
    adcs x17, x17, x3
    adc x30, x30, xzr
    adds x24, x24, x4
    adcs x25, x25, x5
    adc x26, x26, x6
    // === LDEC x2: 1-insn LD64B carry fold -> (x8,x9,x10) + LD64B TP(2*yY; yX*w) ===
    add x0, x19, #256
    add x0, x0, x30, lsl #6
    ld64b x8, [x0]
    ld64b x0, [x19]
    umulh x11, x28, x0
    mul x12, x28, x1
    umulh x13, x28, x1
    mul x14, x28, x2
    umulh x15, x28, x2
    mul x27, x28, x3
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x27
    umulh x11, x29, x4
    mul x12, x29, x5
    umulh x13, x29, x5
    mul x14, x29, x6
    umulh x15, x29, x6
    mul x27, x29, x7
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x27
    add x15, x19, #64
    ld64b x0, [x15]
    umulh x11, x16, x0
    mul x12, x16, x1
    umulh x13, x16, x1
    mul x14, x16, x2
    umulh x15, x16, x2
    mul x27, x16, x3
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x27
    umulh x11, x17, x4
    mul x12, x17, x5
    umulh x13, x17, x5
    mul x14, x17, x6
    umulh x15, x17, x6
    mul x27, x17, x7
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x27
    // === LDEC x2: Emit L+ and L- (GUARD_BITS=18, w0=L1 untouched!) ===
    ldp x21, x22, [sp, #136]
    ldr x23, [sp, #152]
    ldp x13, x7, [x20, #312]
    mov x15, #32
    subs x1, x24, x8
    sbcs x0, x25, x9
    sbc x2, x26, x10
    bfi x1, x13, #0, #18
    lsr x4, x2, #28
    bfi x2, x22, #28, #36
    add x5, x21, x4, lsl #3
    ldadd x15, x6, [x5]
    tbnz x6, #12, L_flp_x2
L_flp_ret_x2:
    stp x0, x1, [x6, #0]
    stp x2, x23, [x6, #16]
    adds x1, x24, x8
    adcs x0, x25, x9
    adc x2, x26, x10
    bfi x1, x7, #0, #18
    lsr x4, x2, #28
    bfi x2, x22, #28, #36
    add x5, x21, x4, lsl #3
    ldadd x15, x6, [x5]
    tbnz x6, #12, L_flm_x2
L_flm_ret_x2:
    stp x0, x1, [x6, #0]
    stp x2, x23, [x6, #16]
    sub x20, x20, #384
    ldr x6, [sp, #112]
    cmp x20, x6
    b.hs L_bp_loop
    ldp x29, x30, [sp, #80]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #320
    ret
L_bp_i2_fold2:
    adds x9, x9, #1
    sbcs x10, x10, x13
    sbcs x11, x11, xzr
    sbcs x12, x12, x14
    b.cs L_bp_i2_fold2
    subs x15, x15, #1
    b.gt L_bp_i2_fold2
    b L_bp_i2_done
L_flp_x1:
    stp x0, x1, [sp, #208]
    stp x2, x4, [sp, #224]
    stp x5, x6, [sp, #240]
    stp x7, x8, [sp, #256]
    stp x9, x10, [sp, #272]
    stp x13, x15, [sp, #288]
    bic x2, x6, #0x1FFF
    add x8, x2, #32
    str x8, [x5]
    mov x1, x4
    ldr x0, [sp, #128]
    bl tx_col_sched_p256
    ldp x13, x15, [sp, #288]
    ldp x9, x10, [sp, #272]
    ldp x7, x8, [sp, #256]
    ldp x5, x6, [sp, #240]
    bic x6, x6, #0x1FFF
    ldp x2, x4, [sp, #224]
    ldp x0, x1, [sp, #208]
    b L_flp_ret_x1
L_flm_x1:
    stp x0, x1, [sp, #208]
    stp x2, x4, [sp, #224]
    stp x5, x6, [sp, #240]
    stp x7, x8, [sp, #256]
    stp x9, x10, [sp, #272]
    stp x13, x15, [sp, #288]
    bic x2, x6, #0x1FFF
    add x8, x2, #32
    str x8, [x5]
    mov x1, x4
    ldr x0, [sp, #128]
    bl tx_col_sched_p256
    ldp x13, x15, [sp, #288]
    ldp x9, x10, [sp, #272]
    ldp x7, x8, [sp, #256]
    ldp x5, x6, [sp, #240]
    bic x6, x6, #0x1FFF
    ldp x2, x4, [sp, #224]
    ldp x0, x1, [sp, #208]
    b L_flm_ret_x1
L_flp_x2:
    stp x0, x1, [sp, #208]
    stp x2, x4, [sp, #224]
    stp x5, x6, [sp, #240]
    stp x7, x8, [sp, #256]
    stp x9, x10, [sp, #272]
    stp x13, x15, [sp, #288]
    bic x2, x6, #0x1FFF
    add x8, x2, #32
    str x8, [x5]
    mov x1, x4
    ldr x0, [sp, #128]
    bl tx_col_sched_p256
    ldp x13, x15, [sp, #288]
    ldp x9, x10, [sp, #272]
    ldp x7, x8, [sp, #256]
    ldp x5, x6, [sp, #240]
    bic x6, x6, #0x1FFF
    ldp x2, x4, [sp, #224]
    ldp x0, x1, [sp, #208]
    b L_flp_ret_x2
L_flm_x2:
    stp x0, x1, [sp, #208]
    stp x2, x4, [sp, #224]
    stp x5, x6, [sp, #240]
    stp x7, x8, [sp, #256]
    stp x9, x10, [sp, #272]
    stp x13, x15, [sp, #288]
    bic x2, x6, #0x1FFF
    add x8, x2, #32
    str x8, [x5]
    mov x1, x4
    ldr x0, [sp, #128]
    bl tx_col_sched_p256
    ldp x13, x15, [sp, #288]
    ldp x9, x10, [sp, #272]
    ldp x7, x8, [sp, #256]
    ldp x5, x6, [sp, #240]
    bic x6, x6, #0x1FFF
    ldp x2, x4, [sp, #224]
    ldp x0, x1, [sp, #208]
    b L_flm_ret_x2
