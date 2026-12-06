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
    subs x15, x8, x13
    sbc x8, x8, x14
    adds x9, x9, x13
    adcs x10, x10, x14
    adcs x11, x11, x15
    adcs x12, x12, x8
    adc x15, xzr, xzr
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
    ldp x19, x28, [x0, #0]
    mov x5, #384
    sub x1, x1, #1
    mul x5, x1, x5
    sub x5, x28, x5
    ldp x4, x6, [x0, #16]
    stp x4, x6, [sp, #96]
    stp x28, x5, [sp, #112]
    ldp x7, x8, [x0, #32]
    stp x7, x8, [sp, #128]
    ldr x10, [x0, #48]
    stp x10, x2, [sp, #144]
L_bp_y_loop:
    ldp x28, x5, [sp, #112]
    ldp x7, x8, [sp, #128]
    ldr x9, [x19, #176]
    ldr x10, [sp, #144]
    lsr x11, x9, #36
    orr x10, x10, x11
    mov x11, #32
    stp x7, x9, [x19, #128]
    stp x10, x11, [x19, #144]
    stp x8, x5, [x19, #160]
L_bp_loop:
    ldp x15, x14, [sp, #96]
    ld64b x0, [x14]
    ld64b x20, [x15]
    sub x15, x15, #64
    str x15, [sp, #96]
    mul x4, x0, x20
    umulh x5, x0, x20
    mul x12, x1, x20
    umulh x6, x1, x20
    adds x5, x5, x12
    mul x12, x2, x20
    umulh x7, x2, x20
    adcs x6, x6, x12
    mul x12, x3, x20
    umulh x8, x3, x20
    adcs x7, x7, x12
    adc x8, x8, xzr
    mul x12, x0, x21
    adds x5, x5, x12
    mul x12, x1, x21
    adcs x6, x6, x12
    mul x12, x2, x21
    adcs x7, x7, x12
    mul x12, x3, x21
    adcs x8, x8, x12
    adc x9, xzr, xzr
    umulh x12, x0, x21
    adds x6, x6, x12
    umulh x12, x1, x21
    adcs x7, x7, x12
    umulh x12, x2, x21
    adcs x8, x8, x12
    umulh x12, x3, x21
    adc x9, x9, x12
    mul x12, x0, x22
    adds x6, x6, x12
    mul x12, x1, x22
    adcs x7, x7, x12
    mul x12, x2, x22
    adcs x8, x8, x12
    mul x12, x3, x22
    adcs x9, x9, x12
    adc x10, xzr, xzr
    umulh x12, x0, x22
    adds x7, x7, x12
    umulh x12, x1, x22
    adcs x8, x8, x12
    umulh x12, x2, x22
    adcs x9, x9, x12
    umulh x12, x3, x22
    adc x10, x10, x12
    mul x12, x0, x23
    adds x7, x7, x12
    mul x12, x1, x23
    adcs x8, x8, x12
    mul x12, x2, x23
    adcs x9, x9, x12
    mul x12, x3, x23
    adcs x10, x10, x12
    adc x11, xzr, xzr
    umulh x12, x0, x23
    adds x8, x8, x12
    umulh x12, x1, x23
    adcs x9, x9, x12
    umulh x12, x2, x23
    adcs x10, x10, x12
    umulh x12, x3, x23
    adc x11, x11, x12
    adds x5, x5, x4, lsl #32
    extr x17, x5, x4, #32
    adcs x6, x6, x17
    extr x29, x6, x5, #32
    adcs x7, x7, x29
    adcs x20, x4, x5
    adcs x21, x5, x6
    adcs x12, x6, xzr
    adc x13, xzr, xzr
    subs x7, x7, x4, lsl #32
    sbcs x20, x20, x17
    sbcs x21, x21, x29
    sbcs x12, x12, xzr
    sbc x13, x13, xzr
    adds x7, x7, x4
    extr x15, x7, x6, #32
    lsr x16, x7, #32
    adcs x20, x20, x15
    adcs x21, x21, x16
    adcs x12, x12, x7
    adc x13, x13, x7
    subs x22, x12, x15
    sbc x23, x13, x16
    adds x20, x20, x8
    adcs x21, x21, x9
    adcs x22, x22, x10
    adcs x23, x23, x11
    b.cc L_bp_i12_done
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x20, x20, #1
    sbcs x21, x21, x4
    sbcs x22, x22, xzr
    sbc x23, x23, x5
L_bp_i12_done:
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
    adds x4, x2, x8
    adcs x5, x3, x9
    adcs x6, x0, x10
    adcs x7, x1, x11
    b.cc L_bp_bn_done
    orr x0, xzr, #0xFFFFFFFF
    orr x1, xzr, #0xFFFFFFFF00000001
    adds x4, x4, #1
    sbcs x5, x5, x0
    sbcs x6, x6, xzr
    sbc x7, x7, x1
L_bp_bn_done:
    st64b x4, [x14]
    ldp x0, x1, [x19, #64]
    ldp x2, x3, [x19, #80]
    ldp x4, x5, [x28, #256]
    ldp x6, x7, [x28, #272]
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
    mul x4, x20, x0
    umulh x5, x20, x0
    mul x12, x21, x0
    umulh x6, x21, x0
    adds x5, x5, x12
    mul x12, x22, x0
    umulh x7, x22, x0
    adcs x6, x6, x12
    mul x12, x23, x0
    umulh x8, x23, x0
    adcs x7, x7, x12
    adc x8, x8, xzr
    mul x12, x20, x1
    adds x5, x5, x12
    mul x12, x21, x1
    adcs x6, x6, x12
    mul x12, x22, x1
    adcs x7, x7, x12
    mul x12, x23, x1
    adcs x8, x8, x12
    adc x9, xzr, xzr
    umulh x12, x20, x1
    adds x6, x6, x12
    umulh x12, x21, x1
    adcs x7, x7, x12
    umulh x12, x22, x1
    adcs x8, x8, x12
    umulh x12, x23, x1
    adc x9, x9, x12
    mul x12, x20, x2
    adds x6, x6, x12
    mul x12, x21, x2
    adcs x7, x7, x12
    mul x12, x22, x2
    adcs x8, x8, x12
    mul x12, x23, x2
    adcs x9, x9, x12
    adc x10, xzr, xzr
    umulh x12, x20, x2
    adds x7, x7, x12
    umulh x12, x21, x2
    adcs x8, x8, x12
    umulh x12, x22, x2
    adcs x9, x9, x12
    umulh x12, x23, x2
    adc x10, x10, x12
    mul x12, x20, x3
    adds x7, x7, x12
    mul x12, x21, x3
    adcs x8, x8, x12
    mul x12, x22, x3
    adcs x9, x9, x12
    mul x12, x23, x3
    adcs x10, x10, x12
    adc x11, xzr, xzr
    umulh x12, x20, x3
    adds x8, x8, x12
    umulh x12, x21, x3
    adcs x9, x9, x12
    umulh x12, x22, x3
    adcs x10, x10, x12
    umulh x12, x23, x3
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
    adds x16, x2, x8
    adcs x17, x3, x9
    adcs x29, x0, x10
    adcs x30, x1, x11
    b.cc L_bp_i1_done
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x16, x16, #1
    sbcs x17, x17, x4
    sbcs x29, x29, xzr
    sbc x30, x30, x5
L_bp_i1_done:
    ldr x3, [x28, #288]
    mul x8, x20, x3
    umulh x9, x20, x3
    mul x10, x21, x3
    umulh x11, x21, x3
    adds x9, x9, x10
    mul x10, x22, x3
    umulh x12, x22, x3
    adcs x10, x10, x11
    mul x11, x23, x3
    umulh x13, x23, x3
    adcs x11, x11, x12
    adc x12, x13, xzr
    lsl x13, x8, #32
    lsr x14, x8, #32
    subs x15, x8, x13
    sbc x8, x8, x14
    adds x9, x9, x13
    adcs x10, x10, x14
    adcs x11, x11, x15
    adcs x12, x12, x8
    b.cs L_bp_i2_cred1
L_bp_i2_add:
    adds x9, x9, x16
    adcs x10, x10, x17
    adcs x11, x11, x29
    adcs x12, x12, x30
    b.cc L_bp_i2_done
    orr x13, xzr, #0xFFFFFFFF
    orr x14, xzr, #0xFFFFFFFF00000001
    adds x9, x9, #1
    sbcs x10, x10, x13
    sbcs x11, x11, xzr
    sbcs x12, x12, x14
    b.cs L_bp_i2_fold2
L_bp_i2_done:
    stp x9, x10, [sp, #176]
    stp x11, x12, [sp, #192]
    // === LDEC x1: zero-spill 6-window c1 lookup (win0 via ld64b x20!) ===
    ld64b x8, [x28]
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x20, [x15]
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    lsr x15, x17, #22
    add x15, x10, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    and x15, x29, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    extr x15, x30, x29, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    lsr x15, x30, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    // === LDEC x1: branchless zero-spill w = MontSqr(i), carry -> x7 ===
    mul x5, x16, x17
    umulh x6, x16, x17
    mul x12, x16, x29
    umulh x7, x16, x29
    adds x6, x6, x12
    mul x12, x16, x30
    umulh x8, x16, x30
    adcs x7, x7, x12
    mul x12, x17, x30
    umulh x9, x17, x30
    adcs x8, x8, x12
    mul x12, x29, x30
    umulh x10, x29, x30
    adcs x9, x9, x12
    adc x10, x10, xzr
    mul x12, x17, x29
    umulh x13, x17, x29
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
    mul x4, x16, x16
    umulh x12, x16, x16
    mul x13, x17, x17
    adds x5, x5, x12
    adcs x6, x6, x13
    umulh x12, x17, x17
    mul x13, x29, x29
    adcs x7, x7, x12
    adcs x8, x8, x13
    umulh x12, x29, x29
    mul x13, x30, x30
    adcs x9, x9, x12
    adcs x10, x10, x13
    umulh x12, x30, x30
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
    adds x16, x2, x8
    adcs x17, x3, x9
    adcs x29, x0, x10
    adcs x30, x1, x11
    adc x7, xzr, xzr
    // === LDEC x1: zero-spill 6-window comb lookup (win5 via ld64b x0, win0..4 via ld64b x20!) ===
    add x0, x28, #64
    ld64b x8, [x0]
    extr x15, x7, x30, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x4, x4, x20
    adcs x5, x5, x21
    adc x6, x6, x22
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, xzr, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    lsr x15, x17, #22
    add x15, x10, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    and x15, x29, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    extr x15, x30, x29, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    // === LDEC x1: 1-insn LD64B carry fold -> (x8,x9,x10) + LD64B TP(2*yY; yX*w) ===
    add x7, x19, #192
    add x7, x7, x13, lsl #6
    ld64b x8, [x7]
    ld64b x20, [x19]
    umulh x11, x0, x23
    mul x12, x0, x24
    umulh x13, x0, x24
    mul x14, x0, x25
    umulh x15, x0, x25
    mul x16, x0, x26
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x1, x22
    mul x12, x1, x23
    umulh x13, x1, x23
    mul x14, x1, x24
    umulh x15, x1, x24
    mul x16, x1, x25
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x2, x21
    mul x12, x2, x22
    umulh x13, x2, x22
    mul x14, x2, x23
    umulh x15, x2, x23
    mul x16, x2, x24
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x3, x20
    mul x12, x3, x21
    umulh x13, x3, x21
    mul x14, x3, x22
    umulh x15, x3, x22
    mul x16, x3, x23
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    // === LDEC x1: Emit L+ and L- (GUARD_BITS=20, w0=L1 untouched!) ===
    add x7, x19, #128
    ld64b x20, [x7]
    ldp x13, x7, [x28, #296]
    subs x1, x4, x8
    sbcs x0, x5, x9
    sbc x2, x6, x10
    bfi x1, x13, #0, #20
    lsr x11, x2, #28
    bfi x2, x21, #28, #36
    add x12, x20, x11, lsl #3
    ldadd x23, x14, [x12]
    tbnz x14, #13, L_flp_x1
L_flp_ret_x1:
    stp x0, x1, [x14, #0]
    stp x2, x22, [x14, #16]
    adds x1, x4, x8
    adcs x0, x5, x9
    adc x2, x6, x10
    bfi x1, x7, #0, #20
    lsr x11, x2, #28
    bfi x2, x21, #28, #36
    add x12, x20, x11, lsl #3
    ldadd x23, x14, [x12]
    tbnz x14, #13, L_flm_x1
L_flm_ret_x1:
    stp x0, x1, [x14, #0]
    stp x2, x22, [x14, #16]
    ldp x16, x17, [sp, #176]
    ldp x29, x30, [sp, #192]
    // === LDEC x2: zero-spill 6-window c1 lookup (win0 via ld64b x20!) ===
    add x0, x28, #128
    ld64b x8, [x0]
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x20, [x15]
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    lsr x15, x17, #22
    add x15, x10, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    and x15, x29, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    extr x15, x30, x29, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    lsr x15, x30, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    // === LDEC x2: branchless zero-spill w = MontSqr(i), carry -> x7 ===
    mul x5, x16, x17
    umulh x6, x16, x17
    mul x12, x16, x29
    umulh x7, x16, x29
    adds x6, x6, x12
    mul x12, x16, x30
    umulh x8, x16, x30
    adcs x7, x7, x12
    mul x12, x17, x30
    umulh x9, x17, x30
    adcs x8, x8, x12
    mul x12, x29, x30
    umulh x10, x29, x30
    adcs x9, x9, x12
    adc x10, x10, xzr
    mul x12, x17, x29
    umulh x13, x17, x29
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
    mul x4, x16, x16
    umulh x12, x16, x16
    mul x13, x17, x17
    adds x5, x5, x12
    adcs x6, x6, x13
    umulh x12, x17, x17
    mul x13, x29, x29
    adcs x7, x7, x12
    adcs x8, x8, x13
    umulh x12, x29, x29
    mul x13, x30, x30
    adcs x9, x9, x12
    adcs x10, x10, x13
    umulh x12, x30, x30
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
    adds x16, x2, x8
    adcs x17, x3, x9
    adcs x29, x0, x10
    adcs x30, x1, x11
    adc x7, xzr, xzr
    // === LDEC x2: zero-spill 6-window comb lookup (win5 via ld64b x0, win0..4 via ld64b x20!) ===
    add x0, x28, #192
    ld64b x8, [x0]
    extr x15, x7, x30, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x4, x4, x20
    adcs x5, x5, x21
    adc x6, x6, x22
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, xzr, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    lsr x15, x17, #22
    add x15, x10, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    and x15, x29, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    extr x15, x30, x29, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    // === LDEC x2: 1-insn LD64B carry fold -> (x8,x9,x10) + LD64B TP(2*yY; yX*w) ===
    add x7, x19, #192
    add x7, x7, x13, lsl #6
    ld64b x8, [x7]
    ld64b x20, [x19]
    umulh x11, x0, x23
    mul x12, x0, x24
    umulh x13, x0, x24
    mul x14, x0, x25
    umulh x15, x0, x25
    mul x16, x0, x26
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x1, x22
    mul x12, x1, x23
    umulh x13, x1, x23
    mul x14, x1, x24
    umulh x15, x1, x24
    mul x16, x1, x25
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x2, x21
    mul x12, x2, x22
    umulh x13, x2, x22
    mul x14, x2, x23
    umulh x15, x2, x23
    mul x16, x2, x24
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x3, x20
    mul x12, x3, x21
    umulh x13, x3, x21
    mul x14, x3, x22
    umulh x15, x3, x22
    mul x16, x3, x23
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    // === LDEC x2: Emit L+ and L- (GUARD_BITS=20, w0=L1 untouched!) ===
    add x7, x19, #128
    ld64b x20, [x7]
    ldp x13, x7, [x28, #312]
    subs x1, x4, x8
    sbcs x0, x5, x9
    sbc x2, x6, x10
    bfi x1, x13, #0, #20
    lsr x11, x2, #28
    bfi x2, x21, #28, #36
    add x12, x20, x11, lsl #3
    ldadd x23, x14, [x12]
    tbnz x14, #13, L_flp_x2
L_flp_ret_x2:
    stp x0, x1, [x14, #0]
    stp x2, x22, [x14, #16]
    adds x1, x4, x8
    adcs x0, x5, x9
    adc x2, x6, x10
    bfi x1, x7, #0, #20
    lsr x11, x2, #28
    bfi x2, x21, #28, #36
    add x12, x20, x11, lsl #3
    ldadd x23, x14, [x12]
    tbnz x14, #13, L_flm_x2
L_flm_ret_x2:
    stp x0, x1, [x14, #0]
    stp x2, x22, [x14, #16]
    sub x28, x28, #384
    cmp x28, x25
    b.hs L_bp_loop
L_bp_y_next:
    sub x19, x19, #576
    ldr x14, [sp, #152]
    subs x14, x14, #1
    str x14, [sp, #152]
    b.ne L_bp_y_loop
L_bp_done:
    ldp x29, x30, [sp, #80]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #320
    ret
L_bp_i2_cred1:
    orr x13, xzr, #0xFFFFFFFF
    orr x14, xzr, #0xFFFFFFFF00000001
    adds x9, x9, #1
    sbcs x10, x10, x13
    sbcs x11, x11, xzr
    sbc x12, x12, x14
    b L_bp_i2_add
L_bp_i2_fold2:
    adds x9, x9, #1
    sbcs x10, x10, x13
    sbcs x11, x11, xzr
    sbc x12, x12, x14
    b L_bp_i2_done
L_flp_x1:
    stp x0, x1, [sp, #208]
    stp x2, x14, [sp, #224]
    stp x4, x5, [sp, #240]
    stp x6, x7, [sp, #256]
    stp x8, x9, [sp, #272]
    stp x10, x15, [sp, #288]
    bic x2, x14, #0x3FFF
    add x8, x2, #32
    str x8, [x12]
    mov x1, x11
    mov x0, x24
    bl tx_col_sched_p256
    ldp x10, x15, [sp, #288]
    ldp x8, x9, [sp, #272]
    ldp x6, x7, [sp, #256]
    ldp x4, x5, [sp, #240]
    ldp x2, x14, [sp, #224]
    bic x14, x14, #0x3FFF
    ldp x0, x1, [sp, #208]
    b L_flp_ret_x1
L_flm_x1:
    stp x0, x1, [sp, #208]
    stp x2, x14, [sp, #224]
    stp x4, x5, [sp, #240]
    stp x6, x7, [sp, #256]
    stp x8, x9, [sp, #272]
    stp x10, x15, [sp, #288]
    bic x2, x14, #0x3FFF
    add x8, x2, #32
    str x8, [x12]
    mov x1, x11
    mov x0, x24
    bl tx_col_sched_p256
    ldp x10, x15, [sp, #288]
    ldp x8, x9, [sp, #272]
    ldp x6, x7, [sp, #256]
    ldp x4, x5, [sp, #240]
    ldp x2, x14, [sp, #224]
    bic x14, x14, #0x3FFF
    ldp x0, x1, [sp, #208]
    b L_flm_ret_x1
L_flp_x2:
    stp x0, x1, [sp, #208]
    stp x2, x14, [sp, #224]
    stp x4, x5, [sp, #240]
    stp x6, x7, [sp, #256]
    stp x8, x9, [sp, #272]
    stp x10, x15, [sp, #288]
    bic x2, x14, #0x3FFF
    add x8, x2, #32
    str x8, [x12]
    mov x1, x11
    mov x0, x24
    bl tx_col_sched_p256
    ldp x10, x15, [sp, #288]
    ldp x8, x9, [sp, #272]
    ldp x6, x7, [sp, #256]
    ldp x4, x5, [sp, #240]
    ldp x2, x14, [sp, #224]
    bic x14, x14, #0x3FFF
    ldp x0, x1, [sp, #208]
    b L_flp_ret_x2
L_flm_x2:
    stp x0, x1, [sp, #208]
    stp x2, x14, [sp, #224]
    stp x4, x5, [sp, #240]
    stp x6, x7, [sp, #256]
    stp x8, x9, [sp, #272]
    stp x10, x15, [sp, #288]
    bic x2, x14, #0x3FFF
    add x8, x2, #32
    str x8, [x12]
    mov x1, x11
    mov x0, x24
    bl tx_col_sched_p256
    ldp x10, x15, [sp, #288]
    ldp x8, x9, [sp, #272]
    ldp x6, x7, [sp, #256]
    ldp x4, x5, [sp, #240]
    ldp x2, x14, [sp, #224]
    bic x14, x14, #0x3FFF
    ldp x0, x1, [sp, #208]
    b L_flm_ret_x2
.globl bwd_pair_neg_p256
bwd_pair_neg_p256:
    stp x19, x20, [sp, #-320]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    ldp x19, x28, [x0, #0]
    mov x5, #384
    sub x1, x1, #1
    mul x5, x1, x5
    sub x5, x28, x5
    ldp x4, x6, [x0, #16]
    stp x4, x6, [sp, #96]
    stp x28, x5, [sp, #112]
    ldp x7, x8, [x0, #32]
    stp x7, x8, [sp, #128]
    ldr x10, [x0, #48]
    stp x10, x2, [sp, #144]
L_bpn_y_loop:
    ldp x28, x5, [sp, #112]
    ldp x7, x8, [sp, #128]
    ldr x9, [x19, #176]
    ldr x10, [sp, #144]
    lsr x11, x9, #36
    orr x10, x10, x11
    mov x11, #32
    stp x7, x9, [x19, #128]
    stp x10, x11, [x19, #144]
    stp x8, x5, [x19, #160]
L_bpn_loop:
    ldp x15, x14, [sp, #96]
    ld64b x0, [x14]
    ld64b x20, [x15]
    sub x15, x15, #64
    str x15, [sp, #96]
    mul x4, x0, x20
    umulh x5, x0, x20
    mul x12, x1, x20
    umulh x6, x1, x20
    adds x5, x5, x12
    mul x12, x2, x20
    umulh x7, x2, x20
    adcs x6, x6, x12
    mul x12, x3, x20
    umulh x8, x3, x20
    adcs x7, x7, x12
    adc x8, x8, xzr
    mul x12, x0, x21
    adds x5, x5, x12
    mul x12, x1, x21
    adcs x6, x6, x12
    mul x12, x2, x21
    adcs x7, x7, x12
    mul x12, x3, x21
    adcs x8, x8, x12
    adc x9, xzr, xzr
    umulh x12, x0, x21
    adds x6, x6, x12
    umulh x12, x1, x21
    adcs x7, x7, x12
    umulh x12, x2, x21
    adcs x8, x8, x12
    umulh x12, x3, x21
    adc x9, x9, x12
    mul x12, x0, x22
    adds x6, x6, x12
    mul x12, x1, x22
    adcs x7, x7, x12
    mul x12, x2, x22
    adcs x8, x8, x12
    mul x12, x3, x22
    adcs x9, x9, x12
    adc x10, xzr, xzr
    umulh x12, x0, x22
    adds x7, x7, x12
    umulh x12, x1, x22
    adcs x8, x8, x12
    umulh x12, x2, x22
    adcs x9, x9, x12
    umulh x12, x3, x22
    adc x10, x10, x12
    mul x12, x0, x23
    adds x7, x7, x12
    mul x12, x1, x23
    adcs x8, x8, x12
    mul x12, x2, x23
    adcs x9, x9, x12
    mul x12, x3, x23
    adcs x10, x10, x12
    adc x11, xzr, xzr
    umulh x12, x0, x23
    adds x8, x8, x12
    umulh x12, x1, x23
    adcs x9, x9, x12
    umulh x12, x2, x23
    adcs x10, x10, x12
    umulh x12, x3, x23
    adc x11, x11, x12
    adds x5, x5, x4, lsl #32
    extr x17, x5, x4, #32
    adcs x6, x6, x17
    extr x29, x6, x5, #32
    adcs x7, x7, x29
    adcs x20, x4, x5
    adcs x21, x5, x6
    adcs x12, x6, xzr
    adc x13, xzr, xzr
    subs x7, x7, x4, lsl #32
    sbcs x20, x20, x17
    sbcs x21, x21, x29
    sbcs x12, x12, xzr
    sbc x13, x13, xzr
    adds x7, x7, x4
    extr x15, x7, x6, #32
    lsr x16, x7, #32
    adcs x20, x20, x15
    adcs x21, x21, x16
    adcs x12, x12, x7
    adc x13, x13, x7
    subs x22, x12, x15
    sbc x23, x13, x16
    adds x20, x20, x8
    adcs x21, x21, x9
    adcs x22, x22, x10
    adcs x23, x23, x11
    b.cc L_bpn_i12_done
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x20, x20, #1
    sbcs x21, x21, x4
    sbcs x22, x22, xzr
    sbc x23, x23, x5
L_bpn_i12_done:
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
    adds x4, x2, x8
    adcs x5, x3, x9
    adcs x6, x0, x10
    adcs x7, x1, x11
    b.cc L_bpn_bn_done
    orr x0, xzr, #0xFFFFFFFF
    orr x1, xzr, #0xFFFFFFFF00000001
    adds x4, x4, #1
    sbcs x5, x5, x0
    sbcs x6, x6, xzr
    sbc x7, x7, x1
L_bpn_bn_done:
    st64b x4, [x14]
    ldp x0, x1, [x19, #64]
    ldp x2, x3, [x19, #80]
    ldp x4, x5, [x28, #256]
    ldp x6, x7, [x28, #272]
    adds x0, x0, x4
    adcs x1, x1, x5
    adcs x2, x2, x6
    adcs x3, x3, x7
    b.cc L_bpn_tmx2_ok
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x0, x0, #1
    sbcs x1, x1, x4
    sbcs x2, x2, xzr
    sbc x3, x3, x5
L_bpn_tmx2_ok:
    mul x4, x20, x0
    umulh x5, x20, x0
    mul x12, x21, x0
    umulh x6, x21, x0
    adds x5, x5, x12
    mul x12, x22, x0
    umulh x7, x22, x0
    adcs x6, x6, x12
    mul x12, x23, x0
    umulh x8, x23, x0
    adcs x7, x7, x12
    adc x8, x8, xzr
    mul x12, x20, x1
    adds x5, x5, x12
    mul x12, x21, x1
    adcs x6, x6, x12
    mul x12, x22, x1
    adcs x7, x7, x12
    mul x12, x23, x1
    adcs x8, x8, x12
    adc x9, xzr, xzr
    umulh x12, x20, x1
    adds x6, x6, x12
    umulh x12, x21, x1
    adcs x7, x7, x12
    umulh x12, x22, x1
    adcs x8, x8, x12
    umulh x12, x23, x1
    adc x9, x9, x12
    mul x12, x20, x2
    adds x6, x6, x12
    mul x12, x21, x2
    adcs x7, x7, x12
    mul x12, x22, x2
    adcs x8, x8, x12
    mul x12, x23, x2
    adcs x9, x9, x12
    adc x10, xzr, xzr
    umulh x12, x20, x2
    adds x7, x7, x12
    umulh x12, x21, x2
    adcs x8, x8, x12
    umulh x12, x22, x2
    adcs x9, x9, x12
    umulh x12, x23, x2
    adc x10, x10, x12
    mul x12, x20, x3
    adds x7, x7, x12
    mul x12, x21, x3
    adcs x8, x8, x12
    mul x12, x22, x3
    adcs x9, x9, x12
    mul x12, x23, x3
    adcs x10, x10, x12
    adc x11, xzr, xzr
    umulh x12, x20, x3
    adds x8, x8, x12
    umulh x12, x21, x3
    adcs x9, x9, x12
    umulh x12, x22, x3
    adcs x10, x10, x12
    umulh x12, x23, x3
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
    adds x16, x2, x8
    adcs x17, x3, x9
    adcs x29, x0, x10
    adcs x30, x1, x11
    b.cc L_bpn_i1_done
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x16, x16, #1
    sbcs x17, x17, x4
    sbcs x29, x29, xzr
    sbc x30, x30, x5
L_bpn_i1_done:
    ldr x3, [x28, #288]
    mul x8, x20, x3
    umulh x9, x20, x3
    mul x10, x21, x3
    umulh x11, x21, x3
    adds x9, x9, x10
    mul x10, x22, x3
    umulh x12, x22, x3
    adcs x10, x10, x11
    mul x11, x23, x3
    umulh x13, x23, x3
    adcs x11, x11, x12
    adc x12, x13, xzr
    lsl x13, x8, #32
    lsr x14, x8, #32
    subs x15, x8, x13
    sbc x8, x8, x14
    adds x9, x9, x13
    adcs x10, x10, x14
    adcs x11, x11, x15
    adcs x12, x12, x8
    b.cs L_bpn_i2_cred1
L_bpn_i2_sub:
    subs x9, x16, x9
    sbcs x10, x17, x10
    sbcs x11, x29, x11
    sbcs x12, x30, x12
    b.cs L_bpn_i2_done
    orr x13, xzr, #0xFFFFFFFF
    orr x14, xzr, #0xFFFFFFFF00000001
    subs x9, x9, #1
    adcs x10, x10, x13
    adcs x11, x11, xzr
    adcs x12, x12, x14
    b.cc L_bpn_i2_fold2
L_bpn_i2_done:
    stp x9, x10, [sp, #176]
    stp x11, x12, [sp, #192]
    ld64b x8, [x28]
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x20, [x15]
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    lsr x15, x17, #22
    add x15, x10, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    and x15, x29, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    extr x15, x30, x29, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    lsr x15, x30, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    mul x5, x16, x17
    umulh x6, x16, x17
    mul x12, x16, x29
    umulh x7, x16, x29
    adds x6, x6, x12
    mul x12, x16, x30
    umulh x8, x16, x30
    adcs x7, x7, x12
    mul x12, x17, x30
    umulh x9, x17, x30
    adcs x8, x8, x12
    mul x12, x29, x30
    umulh x10, x29, x30
    adcs x9, x9, x12
    adc x10, x10, xzr
    mul x12, x17, x29
    umulh x13, x17, x29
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
    mul x4, x16, x16
    umulh x12, x16, x16
    mul x13, x17, x17
    adds x5, x5, x12
    adcs x6, x6, x13
    umulh x12, x17, x17
    mul x13, x29, x29
    adcs x7, x7, x12
    adcs x8, x8, x13
    umulh x12, x29, x29
    mul x13, x30, x30
    adcs x9, x9, x12
    adcs x10, x10, x13
    umulh x12, x30, x30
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
    adds x16, x2, x8
    adcs x17, x3, x9
    adcs x29, x0, x10
    adcs x30, x1, x11
    adc x7, xzr, xzr
    add x0, x28, #64
    ld64b x8, [x0]
    extr x15, x7, x30, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x4, x4, x20
    adcs x5, x5, x21
    adc x6, x6, x22
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, xzr, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    lsr x15, x17, #22
    add x15, x10, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    and x15, x29, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    extr x15, x30, x29, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    add x7, x19, #192
    add x7, x7, x13, lsl #6
    ld64b x8, [x7]
    ld64b x20, [x19]
    umulh x11, x0, x23
    mul x12, x0, x24
    umulh x13, x0, x24
    mul x14, x0, x25
    umulh x15, x0, x25
    mul x16, x0, x26
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x1, x22
    mul x12, x1, x23
    umulh x13, x1, x23
    mul x14, x1, x24
    umulh x15, x1, x24
    mul x16, x1, x25
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x2, x21
    mul x12, x2, x22
    umulh x13, x2, x22
    mul x14, x2, x23
    umulh x15, x2, x23
    mul x16, x2, x24
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x3, x20
    mul x12, x3, x21
    umulh x13, x3, x21
    mul x14, x3, x22
    umulh x15, x3, x22
    mul x16, x3, x23
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    add x7, x19, #128
    ld64b x20, [x7]
    ldp x13, x7, [x28, #296]
    subs x1, x4, x8
    sbcs x0, x5, x9
    sbc x2, x6, x10
    bfi x1, x13, #0, #20
    lsr x11, x2, #28
    bfi x2, x21, #28, #36
    add x12, x20, x11, lsl #3
    ldadd x23, x14, [x12]
    tbnz x14, #13, L_flnp_x1
L_flnp_ret_x1:
    stp x0, x1, [x14, #0]
    stp x2, x22, [x14, #16]
    adds x1, x4, x8
    adcs x0, x5, x9
    adc x2, x6, x10
    bfi x1, x7, #0, #20
    lsr x11, x2, #28
    bfi x2, x21, #28, #36
    add x12, x20, x11, lsl #3
    ldadd x23, x14, [x12]
    tbnz x14, #13, L_flnm_x1
L_flnm_ret_x1:
    stp x0, x1, [x14, #0]
    stp x2, x22, [x14, #16]
    ldp x16, x17, [sp, #176]
    ldp x29, x30, [sp, #192]
    add x0, x28, #128
    ld64b x8, [x0]
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x20, [x15]
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    lsr x15, x17, #22
    add x15, x10, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    and x15, x29, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    extr x15, x30, x29, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    lsr x15, x30, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x20, x20, x0
    adcs x21, x21, x1
    adc x22, x22, x2
    mul x5, x16, x17
    umulh x6, x16, x17
    mul x12, x16, x29
    umulh x7, x16, x29
    adds x6, x6, x12
    mul x12, x16, x30
    umulh x8, x16, x30
    adcs x7, x7, x12
    mul x12, x17, x30
    umulh x9, x17, x30
    adcs x8, x8, x12
    mul x12, x29, x30
    umulh x10, x29, x30
    adcs x9, x9, x12
    adc x10, x10, xzr
    mul x12, x17, x29
    umulh x13, x17, x29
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
    mul x4, x16, x16
    umulh x12, x16, x16
    mul x13, x17, x17
    adds x5, x5, x12
    adcs x6, x6, x13
    umulh x12, x17, x17
    mul x13, x29, x29
    adcs x7, x7, x12
    adcs x8, x8, x13
    umulh x12, x29, x29
    mul x13, x30, x30
    adcs x9, x9, x12
    adcs x10, x10, x13
    umulh x12, x30, x30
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
    adds x16, x2, x8
    adcs x17, x3, x9
    adcs x29, x0, x10
    adcs x30, x1, x11
    adc x7, xzr, xzr
    add x0, x28, #192
    ld64b x8, [x0]
    extr x15, x7, x30, #22
    add x15, x13, x15, lsl #6
    ld64b x0, [x15]
    adds x4, x4, x20
    adcs x5, x5, x21
    adc x6, x6, x22
    and x15, x16, #0x7FFFFFFFFFF
    add x15, x8, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, xzr, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    extr x15, x17, x16, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x9, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    lsr x15, x17, #22
    add x15, x10, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    and x15, x29, #0x7FFFFFFFFFF
    add x15, x11, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    extr x15, x30, x29, #43
    and x15, x15, #0x7FFFFFFFFFF
    add x15, x12, x15, lsl #6
    ld64b x20, [x15]
    adds x0, x0, x20
    adcs x1, x1, x21
    adcs x2, x2, x22
    adcs x3, x3, x23
    adc x13, x13, xzr
    adds x4, x4, x24
    adcs x5, x5, x25
    adc x6, x6, x26
    add x7, x19, #192
    add x7, x7, x13, lsl #6
    ld64b x8, [x7]
    ld64b x20, [x19]
    umulh x11, x0, x23
    mul x12, x0, x24
    umulh x13, x0, x24
    mul x14, x0, x25
    umulh x15, x0, x25
    mul x16, x0, x26
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x1, x22
    mul x12, x1, x23
    umulh x13, x1, x23
    mul x14, x1, x24
    umulh x15, x1, x24
    mul x16, x1, x25
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x2, x21
    mul x12, x2, x22
    umulh x13, x2, x22
    mul x14, x2, x23
    umulh x15, x2, x23
    mul x16, x2, x24
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    umulh x11, x3, x20
    mul x12, x3, x21
    umulh x13, x3, x21
    mul x14, x3, x22
    umulh x15, x3, x22
    mul x16, x3, x23
    adds x8, x8, x11
    adcs x9, x9, x13
    adc x10, x10, x15
    adds x8, x8, x12
    adcs x9, x9, x14
    adc x10, x10, x16
    add x7, x19, #128
    ld64b x20, [x7]
    ldp x13, x7, [x28, #312]
    subs x1, x4, x8
    sbcs x0, x5, x9
    sbc x2, x6, x10
    bfi x1, x13, #0, #20
    lsr x11, x2, #28
    bfi x2, x21, #28, #36
    add x12, x20, x11, lsl #3
    ldadd x23, x14, [x12]
    tbnz x14, #13, L_flnp_x2
L_flnp_ret_x2:
    stp x0, x1, [x14, #0]
    stp x2, x22, [x14, #16]
    adds x1, x4, x8
    adcs x0, x5, x9
    adc x2, x6, x10
    bfi x1, x7, #0, #20
    lsr x11, x2, #28
    bfi x2, x21, #28, #36
    add x12, x20, x11, lsl #3
    ldadd x23, x14, [x12]
    tbnz x14, #13, L_flnm_x2
L_flnm_ret_x2:
    stp x0, x1, [x14, #0]
    stp x2, x22, [x14, #16]
    sub x28, x28, #384
    cmp x28, x25
    b.hs L_bpn_loop
L_bpn_y_next:
    sub x19, x19, #576
    ldr x14, [sp, #152]
    subs x14, x14, #1
    str x14, [sp, #152]
    b.ne L_bpn_y_loop
L_bpn_done:
    ldp x29, x30, [sp, #80]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #320
    ret
L_bpn_i2_cred1:
    orr x13, xzr, #0xFFFFFFFF
    orr x14, xzr, #0xFFFFFFFF00000001
    adds x9, x9, #1
    sbcs x10, x10, x13
    sbcs x11, x11, xzr
    sbc x12, x12, x14
    b L_bpn_i2_sub
L_bpn_i2_fold2:
    subs x9, x9, #1
    adcs x10, x10, x13
    adcs x11, x11, xzr
    adc x12, x12, x14
    b L_bpn_i2_done
L_flnp_x1:
    stp x0, x1, [sp, #208]
    stp x2, x14, [sp, #224]
    stp x4, x5, [sp, #240]
    stp x6, x7, [sp, #256]
    stp x8, x9, [sp, #272]
    stp x10, x15, [sp, #288]
    bic x2, x14, #0x3FFF
    add x8, x2, #32
    str x8, [x12]
    mov x1, x11
    mov x0, x24
    bl tx_col_sched_p256
    ldp x10, x15, [sp, #288]
    ldp x8, x9, [sp, #272]
    ldp x6, x7, [sp, #256]
    ldp x4, x5, [sp, #240]
    ldp x2, x14, [sp, #224]
    bic x14, x14, #0x3FFF
    ldp x0, x1, [sp, #208]
    b L_flnp_ret_x1
L_flnm_x1:
    stp x0, x1, [sp, #208]
    stp x2, x14, [sp, #224]
    stp x4, x5, [sp, #240]
    stp x6, x7, [sp, #256]
    stp x8, x9, [sp, #272]
    stp x10, x15, [sp, #288]
    bic x2, x14, #0x3FFF
    add x8, x2, #32
    str x8, [x12]
    mov x1, x11
    mov x0, x24
    bl tx_col_sched_p256
    ldp x10, x15, [sp, #288]
    ldp x8, x9, [sp, #272]
    ldp x6, x7, [sp, #256]
    ldp x4, x5, [sp, #240]
    ldp x2, x14, [sp, #224]
    bic x14, x14, #0x3FFF
    ldp x0, x1, [sp, #208]
    b L_flnm_ret_x1
L_flnp_x2:
    stp x0, x1, [sp, #208]
    stp x2, x14, [sp, #224]
    stp x4, x5, [sp, #240]
    stp x6, x7, [sp, #256]
    stp x8, x9, [sp, #272]
    stp x10, x15, [sp, #288]
    bic x2, x14, #0x3FFF
    add x8, x2, #32
    str x8, [x12]
    mov x1, x11
    mov x0, x24
    bl tx_col_sched_p256
    ldp x10, x15, [sp, #288]
    ldp x8, x9, [sp, #272]
    ldp x6, x7, [sp, #256]
    ldp x4, x5, [sp, #240]
    ldp x2, x14, [sp, #224]
    bic x14, x14, #0x3FFF
    ldp x0, x1, [sp, #208]
    b L_flnp_ret_x2
L_flnm_x2:
    stp x0, x1, [sp, #208]
    stp x2, x14, [sp, #224]
    stp x4, x5, [sp, #240]
    stp x6, x7, [sp, #256]
    stp x8, x9, [sp, #272]
    stp x10, x15, [sp, #288]
    bic x2, x14, #0x3FFF
    add x8, x2, #32
    str x8, [x12]
    mov x1, x11
    mov x0, x24
    bl tx_col_sched_p256
    ldp x10, x15, [sp, #288]
    ldp x8, x9, [sp, #272]
    ldp x6, x7, [sp, #256]
    ldp x4, x5, [sp, #240]
    ldp x2, x14, [sp, #224]
    bic x14, x14, #0x3FFF
    ldp x0, x1, [sp, #208]
    b L_flnm_ret_x2
.globl gate_p256
gate_p256:
  mrs x2, rndr
  mrs x3, rndr
  subs xzr, x2, x0
  sbcs xzr, x3, x1
  cset x0, lo
  ret
.globl block_tx_256_p256
block_tx_256_p256:
  str x1, [x0, #0x00]
  add x3, x0, #0x40
  mov x4, #2
L_btx_half:
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x3]
  add x2, x2, #64
  subs x4, x4, #1
  b.ne L_btx_half
L_btx_done:
  ret
.globl tx_row_sched_p256
tx_row_sched_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldr x22, [x19, #8]
L_txr_poll:
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_txr_rx
    tbnz x7, #0, L_txr_send
    wfe
    b L_txr_poll
L_txr_rx:
    mov x0, x19
    bl home_block_p256
    b L_txr_poll
L_txr_send:
    mov x0, x22
    mov x1, x20
    mov x2, x21
    bl block_tx_256_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl tx_col_sched_p256
tx_col_sched_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
L_txc_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_txc_rx_row
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_txc_rx_col
    tbnz x7, #0, L_txc_send
    wfe
    b L_txc_poll
L_txc_rx_row:
    mov x0, x19
    bl home_block_p256
    b L_txc_poll
L_txc_rx_col:
    mov x0, x19
    bl relay1_block_p256
    b L_txc_poll
L_txc_send:
    mov x0, x22
    mov x1, x20
    mov x2, x21
    bl block_tx_256_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl drain_tx_col_sched_p256
drain_tx_col_sched_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
L_dtxc_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_dtxc_rx_row
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_dtxc_rx_col
    tbnz x7, #0, L_dtxc_send
    wfe
    b L_dtxc_poll
L_dtxc_rx_row:
    mov x0, x19
    bl home_block_p256
    b L_dtxc_poll
L_dtxc_rx_col:
    mov x0, x19
    bl drain_relay1_var_p256
    b L_dtxc_poll
L_dtxc_send:
    mov x0, x22
    mov x1, x20
    mov x2, x21
    bl drain_tx_var_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl drain_tx_row_sched_p256
drain_tx_row_sched_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldr x22, [x19, #8]
L_dtxr_poll:
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_dtxr_rx
    tbnz x7, #0, L_dtxr_send
    wfe
    b L_dtxr_poll
L_dtxr_rx:
    mov x0, x19
    bl drain_home_var_p256
    b L_dtxr_poll
L_dtxr_send:
    mov x0, x22
    mov x1, x20
    mov x2, x21
    bl drain_tx_var_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl bar_drain_tx_p256
bar_drain_tx_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    ldp x22, x23, [x19, #0]
    tbnz x20, #1, L_bdt_row_poll
L_bdt_col_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_bdt_c_rxrow
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_bdt_c_rxcol
    tbnz x7, #0, L_bdt_done
    wfe
    b L_bdt_col_poll
L_bdt_c_rxrow:
    mov x0, x19
    bl home_block_p256
    b L_bdt_col_poll
L_bdt_c_rxcol:
    mov x0, x19
    tbnz x20, #0, L_bdt_c_rxcol_v
    bl relay1_block_p256
    b L_bdt_col_poll
L_bdt_c_rxcol_v:
    bl drain_relay1_var_p256
    b L_bdt_col_poll
L_bdt_row_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_bdt_r_rxrow
    tbnz x7, #0, L_bdt_done
    wfe
    b L_bdt_row_poll
L_bdt_r_rxrow:
    mov x0, x19
    cmp x20, #3
    b.eq L_bdt_r_rxrow_v
    bl home_block_p256
    b L_bdt_row_poll
L_bdt_r_rxrow_v:
    bl drain_home_var_p256
    b L_bdt_row_poll
L_bdt_done:
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl bar_send_p256
bar_send_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x30, [sp, #48]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    mov x24, x3
    mov x25, x4
    tbnz x20, #2, L_bs_m4
L_bs_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_bs_rxrow
    tbnz x20, #1, L_bs_chk_bar
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_bs_rxcol
L_bs_chk_bar:
    ldr x7, [x21, #0x10]
    tbnz x7, #0, L_bs_send
    wfe
    b L_bs_poll
L_bs_m4:
    ldr x7, [x21, #0x10]
    tbnz x7, #0, L_bs_send
    wfe
    b L_bs_m4
L_bs_rxrow:
    mov x0, x19
    cmp x20, #3
    b.eq L_bs_rxrow_v
    bl home_block_p256
    b L_bs_poll
L_bs_rxrow_v:
    bl drain_home_var_p256
    b L_bs_poll
L_bs_rxcol:
    mov x0, x19
    tbnz x20, #0, L_bs_rxcol_v
    bl relay1_block_p256
    b L_bs_poll
L_bs_rxcol_v:
    bl drain_relay1_var_p256
    b L_bs_poll
L_bs_send:
    str x24, [x21, #0x00]
    add x7, x21, #0x40
    mov x8, x25
    mov x9, #0
    mov x10, #0
    mov x11, #0
    mov x12, #0
    mov x13, #0
    mov x14, #0
    mov x15, #0
    st64b x8, [x7]
    ldp x25, x30, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl bar_recv_p256
bar_recv_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    tbnz x20, #2, L_br_m4
L_br_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_br_rxrow
    tbnz x20, #1, L_br_chk_bar
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_br_rxcol
L_br_chk_bar:
    ldr x7, [x21, #0x10]
    tbnz x7, #1, L_br_recv
    wfe
    b L_br_poll
L_br_m4:
    ldr x7, [x21, #0x10]
    tbnz x7, #1, L_br_recv
    wfe
    b L_br_m4
L_br_rxrow:
    mov x0, x19
    cmp x20, #3
    b.eq L_br_rxrow_v
    bl home_block_p256
    b L_br_poll
L_br_rxrow_v:
    bl drain_home_var_p256
    b L_br_poll
L_br_rxcol:
    mov x0, x19
    tbnz x20, #0, L_br_rxcol_v
    bl relay1_block_p256
    b L_br_poll
L_br_rxcol_v:
    bl drain_relay1_var_p256
    b L_br_poll
L_br_recv:
    ldr x7, [x21, #0x80]
    add x7, x21, #0xC0
    ld64b x8, [x7]
    mov x0, x8
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl bar_tree_pass_p256
bar_tree_pass_p256:
    stp x19, x20, [sp, #-80]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    str x30, [sp, #64]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    mov x22, x3
    ldp x23, x24, [x21, #0]
    ldr x25, [x21, #16]
    mov x26, x24
    cbz x26, L_bt_up_done
L_bt_up_loop:
    mov x0, x19
    mov x1, x20
    mov x2, x23
    bl bar_recv_p256
    orr x22, x22, x0
    subs x26, x26, #1
    b.ne L_bt_up_loop
L_bt_up_done:
    tbnz x25, #63, L_bt_bcast
    mov x0, x19
    mov x1, x20
    mov x2, x23
    mov x3, x25
    mov x4, x22
    bl bar_send_p256
    mov x0, x19
    mov x1, x20
    mov x2, x23
    bl bar_recv_p256
    mov x22, x0
L_bt_bcast:
    cbz x24, L_bt_done
    mov x0, x19
    mov x1, x20
    mov x2, x23
    ldr x3, [x21, #24]
    mov x4, x22
    bl bar_send_p256
    cmp x24, #2
    b.lo L_bt_done
    mov x0, x19
    mov x1, x20
    mov x2, x23
    ldr x3, [x21, #32]
    mov x4, x22
    bl bar_send_p256
L_bt_done:
    mov x0, x22
    ldr x30, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #80
    ret
.globl bar_quiesce_axis_p256
bar_quiesce_axis_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    bl bar_drain_tx_p256
    mov x0, x19
    mov x1, x20
    mov x2, x21
    mov x3, #1
    bl bar_tree_pass_p256
    tbnz x20, #1, L_bq_fin_row
    ldr x7, [x22, #0x10]
    tbz x7, #1, L_bq_pass2_col
    mov x0, x19
    tbnz x20, #0, L_bq_fin_col_v
    bl relay1_block_p256
    b L_bq_pass2_col
L_bq_fin_col_v:
    bl drain_relay1_var_p256
L_bq_pass2_col:
    mov x1, #2
    b L_bq_pass2
L_bq_fin_row:
    ldr x7, [x23, #0x10]
    tbz x7, #1, L_bq_pass2_row
    mov x0, x19
    cmp x20, #3
    b.eq L_bq_fin_row_v
    bl home_block_p256
    b L_bq_pass2_row
L_bq_fin_row_v:
    bl drain_home_var_p256
L_bq_pass2_row:
    mov x1, #4
L_bq_pass2:
    mov x0, x19
    mov x2, x21
    mov x3, #1
    bl bar_tree_pass_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
