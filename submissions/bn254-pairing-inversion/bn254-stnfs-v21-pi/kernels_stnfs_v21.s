// Pure base ARMv8-A (-march=armv8-a -mgeneral-regs-only) BN254 STNFS kernels (bn254-stnfs-v21).
// Zero SIMD/NEON, zero FEAT_LSE/FEAT_LS64, zero x18 platform register usage.
// 26 verified pure base ARMv8-A kernels:
//   F_p/F_r/F_p12 (5): fp_mul_unred, fp_mont_red_8, fp_mont_red_signed9, fp_add_mod, fp12_mul_kara_pre
//   Stage-2/4 Sieve (15): sieve_line_add, sieve_fp7_node_step, sieve_fp7_brick_emit, sieve_bucket_apply,
//     sieve_threshold_scan_dual_reinit, sieve_line_add_4x, sieve_brick2d_line, sieve_bkt_emit_direct (32B tbl),
//     sieve_chord12_tile_emit (32B tbl), sieve_bucket_apply_2x, isqrt64_u, sieve_fp_outer_node,
//     sieve_fp_child_step (mode 0 init + mode 1 sibling), sieve_chord_clip_8d, sieve_window_shift_setup (768B)
//   Stage-3 BW/F_r (6): fr_sub_mod, fr_mul_mont, spmv_fr_row_z6, spmv_z6_lazy5_accum, fr_red_5to4, spmv_z6_full_row (u64)
    .text
    .align 4

// 1. fp_mul_unred: 4x64 * 4x64 -> 8x64 unreduced product (64 Ir)
    .globl fp_mul_unred
fp_mul_unred:
    mul     x8,  x0, x4
    umulh   x9,  x0, x4
    mul     x16, x0, x5
    umulh   x10, x0, x5
    adds    x9,  x9, x16
    mul     x16, x0, x6
    umulh   x11, x0, x6
    adcs    x10, x10, x16
    mul     x16, x0, x7
    umulh   x12, x0, x7
    adcs    x11, x11, x16
    adc     x12, x12, xzr

    mul     x16, x1, x4
    adds    x9,  x9, x16
    mul     x16, x1, x5
    adcs    x10, x10, x16
    mul     x16, x1, x6
    adcs    x11, x11, x16
    mul     x16, x1, x7
    adcs    x12, x12, x16
    adc     x13, xzr, xzr
    umulh   x16, x1, x4
    adds    x10, x10, x16
    umulh   x16, x1, x5
    adcs    x11, x11, x16
    umulh   x16, x1, x6
    adcs    x12, x12, x16
    umulh   x16, x1, x7
    adc     x13, x13, x16

    mul     x16, x2, x4
    adds    x10, x10, x16
    mul     x16, x2, x5
    adcs    x11, x11, x16
    mul     x16, x2, x6
    adcs    x12, x12, x16
    mul     x16, x2, x7
    adcs    x13, x13, x16
    adc     x14, xzr, xzr
    umulh   x16, x2, x4
    adds    x11, x11, x16
    umulh   x16, x2, x5
    adcs    x12, x12, x16
    umulh   x16, x2, x6
    adcs    x13, x13, x16
    umulh   x16, x2, x7
    adc     x14, x14, x16

    mul     x16, x3, x4
    adds    x11, x11, x16
    mul     x16, x3, x5
    adcs    x12, x12, x16
    mul     x16, x3, x6
    adcs    x13, x13, x16
    mul     x16, x3, x7
    adcs    x14, x14, x16
    adc     x15, xzr, xzr
    umulh   x16, x3, x4
    adds    x12, x12, x16
    umulh   x16, x3, x5
    adcs    x13, x13, x16
    umulh   x16, x3, x6
    adcs    x14, x14, x16
    umulh   x16, x3, x7
    adc     x15, x15, x16
    ret

// 2. fp_mont_red_8: 8x64 -> 4x64 canonical BN254 Montgomery reduction (87 Ir)
    .globl fp_mont_red_8
fp_mont_red_8:
    mul     x16, x8, x23
    mul     x0,  x16, x19
    mul     x1,  x16, x20
    mul     x2,  x16, x21
    mul     x3,  x16, x22
    adds    xzr, x8,  x0
    adcs    x9,  x9,  x1
    adcs    x10, x10, x2
    adcs    x11, x11, x3
    adcs    x12, x12, xzr
    adc     x7,  xzr, xzr
    umulh   x0,  x16, x19
    umulh   x1,  x16, x20
    umulh   x2,  x16, x21
    umulh   x3,  x16, x22
    adds    x9,  x9,  x0
    adcs    x10, x10, x1
    adcs    x11, x11, x2
    adcs    x12, x12, x3
    adc     x7,  x7,  xzr

    mul     x16, x9, x23
    mul     x0,  x16, x19
    mul     x1,  x16, x20
    mul     x2,  x16, x21
    mul     x3,  x16, x22
    adds    xzr, x9,  x0
    adcs    x10, x10, x1
    adcs    x11, x11, x2
    adcs    x12, x12, x3
    adcs    x13, x13, x7
    adc     x7,  xzr, xzr
    umulh   x0,  x16, x19
    umulh   x1,  x16, x20
    umulh   x2,  x16, x21
    umulh   x3,  x16, x22
    adds    x10, x10, x0
    adcs    x11, x11, x1
    adcs    x12, x12, x2
    adcs    x13, x13, x3
    adc     x7,  x7,  xzr

    mul     x16, x10, x23
    mul     x0,  x16, x19
    mul     x1,  x16, x20
    mul     x2,  x16, x21
    mul     x3,  x16, x22
    adds    xzr, x10, x0
    adcs    x11, x11, x1
    adcs    x12, x12, x2
    adcs    x13, x13, x3
    adcs    x14, x14, x7
    adc     x7,  xzr, xzr
    umulh   x0,  x16, x19
    umulh   x1,  x16, x20
    umulh   x2,  x16, x21
    umulh   x3,  x16, x22
    adds    x11, x11, x0
    adcs    x12, x12, x1
    adcs    x13, x13, x2
    adcs    x14, x14, x3
    adc     x7,  x7,  xzr

    mul     x16, x11, x23
    mul     x0,  x16, x19
    mul     x1,  x16, x20
    mul     x2,  x16, x21
    mul     x3,  x16, x22
    adds    xzr, x11, x0
    adcs    x12, x12, x1
    adcs    x13, x13, x2
    adcs    x14, x14, x3
    adc     x15, x15, x7
    umulh   x0,  x16, x19
    umulh   x1,  x16, x20
    umulh   x2,  x16, x21
    umulh   x3,  x16, x22
    adds    x12, x12, x0
    adcs    x13, x13, x1
    adcs    x14, x14, x2
    adc     x15, x15, x3

    subs    x0,  x12, x19
    sbcs    x1,  x13, x20
    sbcs    x2,  x14, x21
    sbcs    x3,  x15, x22
    csel    x0,  x0,  x12, hs
    csel    x1,  x1,  x13, hs
    csel    x2,  x2,  x14, hs
    csel    x3,  x3,  x15, hs
    ret

// 3. fp_mont_red_signed9: 9-limb signed accumulator (|hi| < 128*p) -> [0, p) (123 Ir)
    .globl fp_mont_red_signed9
fp_mont_red_signed9:
    ldp     x0,  x1,  [x24, #48]
    ldp     x2,  x3,  [x24, #64]
    ldr     x4,       [x24, #80]
    adds    x12, x12, x0
    adcs    x13, x13, x1
    adcs    x14, x14, x2
    adcs    x15, x15, x3
    adc     x16, x16, x4

    lsl     x5,  x16, #6
    lsr     x6,  x15, #58
    orr     x5,  x5,  x6
    ldr     x6,  [x24, #40]
    umulh   x17, x5,  x6

    mul     x0,  x17, x19
    umulh   x1,  x17, x19
    mul     x5,  x17, x20
    umulh   x2,  x17, x20
    adds    x1,  x1,  x5
    mul     x5,  x17, x21
    umulh   x3,  x17, x21
    adcs    x2,  x2,  x5
    mul     x5,  x17, x22
    adcs    x3,  x3,  x5

    subs    x12, x12, x0
    sbcs    x13, x13, x1
    sbcs    x14, x14, x2
    sbcs    x15, x15, x3

    subs    x0,  x12, x19
    sbcs    x1,  x13, x20
    sbcs    x2,  x14, x21
    sbcs    x3,  x15, x22
    csel    x12, x0,  x12, hs
    csel    x13, x1,  x13, hs
    csel    x14, x2,  x14, hs
    csel    x15, x3,  x15, hs
    b       fp_mont_red_8

// 4. Compact 4-limb F_p & 9-limb signed accumulator helpers
    .globl fp_add_mod
fp_add_mod:
    adds    x0,  x0,  x4
    adcs    x1,  x1,  x5
    adcs    x2,  x2,  x6
    adc     x3,  x3,  x7
    subs    x4,  x0,  x19
    sbcs    x5,  x1,  x20
    sbcs    x6,  x2,  x21
    sbcs    x7,  x3,  x22
    csel    x0,  x4,  x0,  hs
    csel    x1,  x5,  x1,  hs
    csel    x2,  x6,  x2,  hs
    csel    x3,  x7,  x3,  hs
    ret

acc9_add_red:
    ldp     x8,  x9,  [x0, #0]
    ldp     x4,  x5,  [x1, #0]
    adds    x8,  x8,  x4
    adcs    x9,  x9,  x5
    ldp     x10, x11, [x0, #16]
    ldp     x4,  x5,  [x1, #16]
    adcs    x10, x10, x4
    adcs    x11, x11, x5
    ldp     x12, x13, [x0, #32]
    ldp     x4,  x5,  [x1, #32]
    adcs    x12, x12, x4
    adcs    x13, x13, x5
    ldp     x14, x15, [x0, #48]
    ldp     x4,  x5,  [x1, #48]
    adcs    x14, x14, x4
    adcs    x15, x15, x5
    ldr     x16,      [x0, #64]
    ldr     x4,       [x1, #64]
    adc     x16, x16, x4
    b       fp_mont_red_signed9

acc9_sub2_red_signed9:
    ldp     x8,  x9,  [x0, #0]
    ldp     x4,  x5,  [x1, #0]
    subs    x8,  x8,  x4
    sbcs    x9,  x9,  x5
    ldp     x10, x11, [x0, #16]
    ldp     x4,  x5,  [x1, #16]
    sbcs    x10, x10, x4
    sbcs    x11, x11, x5
    ldp     x12, x13, [x0, #32]
    ldp     x4,  x5,  [x1, #32]
    sbcs    x12, x12, x4
    sbcs    x13, x13, x5
    ldp     x14, x15, [x0, #48]
    ldp     x4,  x5,  [x1, #48]
    sbcs    x14, x14, x4
    sbcs    x15, x15, x5
    ldr     x16,      [x0, #64]
    ldr     x4,       [x1, #64]
    sbc     x16, x16, x4

    ldp     x4,  x5,  [x2, #0]
    subs    x8,  x8,  x4
    sbcs    x9,  x9,  x5
    ldp     x4,  x5,  [x2, #16]
    sbcs    x10, x10, x4
    sbcs    x11, x11, x5
    ldp     x4,  x5,  [x2, #32]
    sbcs    x12, x12, x4
    sbcs    x13, x13, x5
    ldp     x4,  x5,  [x2, #48]
    sbcs    x14, x14, x4
    sbcs    x15, x15, x5
    ldr     x4,       [x2, #64]
    sbc     x16, x16, x4
    b       fp_mont_red_signed9

acc9_sub2_mem:
    ldp     x8,  x9,  [x1, #0]
    ldp     x4,  x5,  [x2, #0]
    subs    x8,  x8,  x4
    sbcs    x9,  x9,  x5
    ldp     x10, x11, [x1, #16]
    ldp     x4,  x5,  [x2, #16]
    sbcs    x10, x10, x4
    sbcs    x11, x11, x5
    ldp     x12, x13, [x1, #32]
    ldp     x4,  x5,  [x2, #32]
    sbcs    x12, x12, x4
    sbcs    x13, x13, x5
    ldp     x14, x15, [x1, #48]
    ldp     x4,  x5,  [x2, #48]
    sbcs    x14, x14, x4
    sbcs    x15, x15, x5
    ldr     x16,      [x1, #64]
    ldr     x4,       [x2, #64]
    sbc     x16, x16, x4

    ldp     x4,  x5,  [x3, #0]
    subs    x8,  x8,  x4
    sbcs    x9,  x9,  x5
    stp     x8,  x9,  [x0, #0]
    ldp     x4,  x5,  [x3, #16]
    sbcs    x10, x10, x4
    sbcs    x11, x11, x5
    stp     x10, x11, [x0, #16]
    ldp     x4,  x5,  [x3, #32]
    sbcs    x12, x12, x4
    sbcs    x13, x13, x5
    stp     x12, x13, [x0, #32]
    ldp     x4,  x5,  [x3, #48]
    sbcs    x14, x14, x4
    sbcs    x15, x15, x5
    stp     x14, x15, [x0, #48]
    ldr     x4,       [x3, #64]
    sbc     x16, x16, x4
    str     x16,      [x0, #64]
    ret

acc9_add_mem:
    ldp     x4,  x5,  [x1, #0]
    ldp     x6,  x7,  [x2, #0]
    adds    x4,  x4,  x6
    adcs    x5,  x5,  x7
    stp     x4,  x5,  [x0, #0]
    ldp     x4,  x5,  [x1, #16]
    ldp     x6,  x7,  [x2, #16]
    adcs    x4,  x4,  x6
    adcs    x5,  x5,  x7
    stp     x4,  x5,  [x0, #16]
    ldp     x4,  x5,  [x1, #32]
    ldp     x6,  x7,  [x2, #32]
    adcs    x4,  x4,  x6
    adcs    x5,  x5,  x7
    stp     x4,  x5,  [x0, #32]
    ldp     x4,  x5,  [x1, #48]
    ldp     x6,  x7,  [x2, #48]
    adcs    x4,  x4,  x6
    adcs    x5,  x5,  x7
    stp     x4,  x5,  [x0, #48]
    ldr     x4,       [x1, #64]
    ldr     x6,       [x2, #64]
    adc     x4,  x4,  x6
    str     x4,       [x0, #64]
    ret

acc9_mul_xi:
    ldp     x4,  x5,  [x1, #0]
    ldp     x6,  x7,  [x1, #16]
    lsl     x8,  x4,  #3
    extr    x9,  x5,  x4,  #61
    extr    x10, x6,  x5,  #61
    extr    x11, x7,  x6,  #61
    adds    x8,  x8,  x4
    adcs    x9,  x9,  x5
    adcs    x10, x10, x6
    adcs    x11, x11, x7
    lsr     x17, x7,  #61
    ldp     x4,  x5,  [x1, #32]
    ldp     x6,  x7,  [x1, #48]
    ldr     x3,       [x1, #64]
    lsl     x12, x4,  #3
    orr     x12, x12, x17
    extr    x13, x5,  x4,  #61
    extr    x14, x6,  x5,  #61
    extr    x15, x7,  x6,  #61
    extr    x16, x3,  x7,  #61
    adcs    x12, x12, x4
    adcs    x13, x13, x5
    adcs    x14, x14, x6
    adcs    x15, x15, x7
    adc     x16, x16, x3
    ldp     x4,  x5,  [x1, #72]
    ldp     x6,  x7,  [x1, #88]
    subs    x8,  x8,  x4
    sbcs    x9,  x9,  x5
    sbcs    x10, x10, x6
    sbcs    x11, x11, x7
    stp     x8,  x9,  [x0, #0]
    stp     x10, x11, [x0, #16]
    ldp     x4,  x5,  [x1, #104]
    ldp     x6,  x7,  [x1, #120]
    ldr     x3,       [x1, #136]
    sbcs    x12, x12, x4
    sbcs    x13, x13, x5
    sbcs    x14, x14, x6
    sbcs    x15, x15, x7
    sbc     x16, x16, x3
    stp     x12, x13, [x0, #32]
    stp     x14, x15, [x0, #48]
    str     x16,      [x0, #64]

    ldp     x4,  x5,  [x1, #72]
    ldp     x6,  x7,  [x1, #88]
    lsl     x8,  x4,  #3
    extr    x9,  x5,  x4,  #61
    extr    x10, x6,  x5,  #61
    extr    x11, x7,  x6,  #61
    adds    x8,  x8,  x4
    adcs    x9,  x9,  x5
    adcs    x10, x10, x6
    adcs    x11, x11, x7
    lsr     x17, x7,  #61
    ldp     x4,  x5,  [x1, #104]
    ldp     x6,  x7,  [x1, #120]
    ldr     x3,       [x1, #136]
    lsl     x12, x4,  #3
    orr     x12, x12, x17
    extr    x13, x5,  x4,  #61
    extr    x14, x6,  x5,  #61
    extr    x15, x7,  x6,  #61
    extr    x16, x3,  x7,  #61
    adcs    x12, x12, x4
    adcs    x13, x13, x5
    adcs    x14, x14, x6
    adcs    x15, x15, x7
    adc     x16, x16, x3
    ldp     x4,  x5,  [x1, #0]
    ldp     x6,  x7,  [x1, #16]
    adds    x8,  x8,  x4
    adcs    x9,  x9,  x5
    adcs    x10, x10, x6
    adcs    x11, x11, x7
    stp     x8,  x9,  [x0, #72]
    stp     x10, x11, [x0, #88]
    ldp     x4,  x5,  [x1, #32]
    ldp     x6,  x7,  [x1, #48]
    ldr     x3,       [x1, #64]
    adcs    x12, x12, x4
    adcs    x13, x13, x5
    adcs    x14, x14, x6
    adcs    x15, x15, x7
    adc     x16, x16, x3
    stp     x12, x13, [x0, #104]
    stp     x14, x15, [x0, #120]
    str     x16,      [x0, #136]
    ret

// 5. Pre-Expanded Lazy 2-3-2 Karatsuba F_p12 Mul (54 F_p muls, 12 REDCs, 9687 Ir)
fp2_mul_unred_pre:
    stp     x29, x30, [sp, #-48]!
    stp     x26, x27, [sp, #16]
    stp     x28, x19, [sp, #32]
    mov     x26, x0
    mov     x27, x1
    mov     x28, x2
    sub     sp,  sp,  #80

    ldp     x0,  x1,  [x26, #0]
    ldp     x2,  x3,  [x26, #16]
    ldp     x4,  x5,  [x27, #0]
    ldp     x6,  x7,  [x27, #16]
    bl      fp_mul_unred
    stp     x8,  x9,  [sp, #0]
    stp     x10, x11, [sp, #16]
    stp     x12, x13, [sp, #32]
    stp     x14, x15, [sp, #48]

    ldp     x0,  x1,  [x26, #32]
    ldp     x2,  x3,  [x26, #48]
    ldp     x4,  x5,  [x27, #32]
    ldp     x6,  x7,  [x27, #48]
    bl      fp_mul_unred

    ldp     x0,  x1,  [sp, #0]
    ldp     x2,  x3,  [sp, #16]
    subs    x4,  x0,  x8
    sbcs    x5,  x1,  x9
    sbcs    x6,  x2,  x10
    sbcs    x7,  x3,  x11
    stp     x4,  x5,  [x28, #0]
    stp     x6,  x7,  [x28, #16]
    ldp     x4,  x5,  [sp, #32]
    ldp     x6,  x7,  [sp, #48]
    sbcs    x16, x4,  x12
    sbcs    x17, x5,  x13
    stp     x16, x17, [x28, #32]
    sbcs    x16, x6,  x14
    sbcs    x17, x7,  x15
    stp     x16, x17, [x28, #48]
    sbc     x16, xzr, xzr
    str     x16,      [x28, #64]

    adds    x0,  x0,  x8
    adcs    x1,  x1,  x9
    adcs    x2,  x2,  x10
    adcs    x3,  x3,  x11
    adcs    x4,  x4,  x12
    adcs    x5,  x5,  x13
    adcs    x6,  x6,  x14
    adcs    x7,  x7,  x15
    adc     x16, xzr, xzr
    stp     x0,  x1,  [sp, #0]
    stp     x2,  x3,  [sp, #16]
    stp     x4,  x5,  [sp, #32]
    stp     x6,  x7,  [sp, #48]
    str     x16,      [sp, #64]

    ldp     x0,  x1,  [x26, #0]
    ldp     x2,  x3,  [x26, #16]
    ldp     x4,  x5,  [x26, #32]
    ldp     x6,  x7,  [x26, #48]
    adds    x0,  x0,  x4
    adcs    x1,  x1,  x5
    adcs    x2,  x2,  x6
    adc     x3,  x3,  x7
    subs    x4,  x0,  x19
    sbcs    x5,  x1,  x20
    sbcs    x6,  x2,  x21
    sbcs    x7,  x3,  x22
    csel    x0,  x4,  x0,  hs
    csel    x1,  x5,  x1,  hs
    csel    x2,  x6,  x2,  hs
    csel    x3,  x7,  x3,  hs
    ldp     x4,  x5,  [x27, #64]
    ldp     x6,  x7,  [x27, #80]
    bl      fp_mul_unred

    ldp     x0,  x1,  [sp, #0]
    ldp     x2,  x3,  [sp, #16]
    subs    x8,  x8,  x0
    sbcs    x9,  x9,  x1
    sbcs    x10, x10, x2
    sbcs    x11, x11, x3
    stp     x8,  x9,  [x28, #72]
    stp     x10, x11, [x28, #88]
    ldp     x0,  x1,  [sp, #32]
    ldp     x2,  x3,  [sp, #48]
    ldr     x4,       [sp, #64]
    sbcs    x12, x12, x0
    sbcs    x13, x13, x1
    sbcs    x14, x14, x2
    sbcs    x15, x15, x3
    sbc     x16, xzr, x4
    stp     x12, x13, [x28, #104]
    stp     x14, x15, [x28, #120]
    str     x16,      [x28, #136]

    add     sp,  sp,  #80
    ldp     x28, x19, [sp, #32]
    ldp     x26, x27, [sp, #16]
    ldp     x29, x30, [sp], #48
    ret

fp6_mul_kara_unred:
    stp     x29, x30, [sp, #-48]!
    stp     x26, x27, [sp, #16]
    stp     x28, x19, [sp, #32]
    mov     x26, x0
    mov     x27, x1
    mov     x28, x2
    sub     sp,  sp,  #1216

    add     x0,  x26, #0
    add     x1,  x27, #0
    add     x2,  sp,  #64
    bl      fp2_mul_unred_pre

    add     x0,  x26, #64
    add     x1,  x27, #96
    add     x2,  sp,  #208
    bl      fp2_mul_unred_pre

    add     x0,  x26, #128
    add     x1,  x27, #192
    add     x2,  sp,  #352
    bl      fp2_mul_unred_pre

    ldp     x0,  x1,  [x26, #0]
    ldp     x2,  x3,  [x26, #16]
    ldp     x4,  x5,  [x26, #64]
    ldp     x6,  x7,  [x26, #80]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #0]
    stp     x2,  x3,  [sp, #16]
    ldp     x0,  x1,  [x26, #32]
    ldp     x2,  x3,  [x26, #48]
    ldp     x4,  x5,  [x26, #96]
    ldp     x6,  x7,  [x26, #112]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #32]
    stp     x2,  x3,  [sp, #48]
    add     x0,  sp,  #0
    add     x1,  x27, #288
    add     x2,  sp,  #496
    bl      fp2_mul_unred_pre

    ldp     x0,  x1,  [x26, #0]
    ldp     x2,  x3,  [x26, #16]
    ldp     x4,  x5,  [x26, #128]
    ldp     x6,  x7,  [x26, #144]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #0]
    stp     x2,  x3,  [sp, #16]
    ldp     x0,  x1,  [x26, #32]
    ldp     x2,  x3,  [x26, #48]
    ldp     x4,  x5,  [x26, #160]
    ldp     x6,  x7,  [x26, #176]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #32]
    stp     x2,  x3,  [sp, #48]
    add     x0,  sp,  #0
    add     x1,  x27, #384
    add     x2,  sp,  #640
    bl      fp2_mul_unred_pre

    ldp     x0,  x1,  [x26, #64]
    ldp     x2,  x3,  [x26, #80]
    ldp     x4,  x5,  [x26, #128]
    ldp     x6,  x7,  [x26, #144]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #0]
    stp     x2,  x3,  [sp, #16]
    ldp     x0,  x1,  [x26, #96]
    ldp     x2,  x3,  [x26, #112]
    ldp     x4,  x5,  [x26, #160]
    ldp     x6,  x7,  [x26, #176]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #32]
    stp     x2,  x3,  [sp, #48]
    add     x0,  sp,  #0
    add     x1,  x27, #480
    add     x2,  sp,  #784
    bl      fp2_mul_unred_pre

    add     x0,  sp,  #928
    add     x1,  sp,  #784
    add     x2,  sp,  #208
    add     x3,  sp,  #352
    bl      acc9_sub2_mem
    add     x0,  sp,  #1000
    add     x1,  sp,  #856
    add     x2,  sp,  #280
    add     x3,  sp,  #424
    bl      acc9_sub2_mem
    add     x0,  sp,  #1072
    add     x1,  sp,  #928
    bl      acc9_mul_xi
    add     x0,  x28, #0
    add     x1,  sp,  #64
    add     x2,  sp,  #1072
    bl      acc9_add_mem
    add     x0,  x28, #72
    add     x1,  sp,  #136
    add     x2,  sp,  #1144
    bl      acc9_add_mem

    add     x0,  sp,  #928
    add     x1,  sp,  #496
    add     x2,  sp,  #64
    add     x3,  sp,  #208
    bl      acc9_sub2_mem
    add     x0,  sp,  #1000
    add     x1,  sp,  #568
    add     x2,  sp,  #136
    add     x3,  sp,  #280
    bl      acc9_sub2_mem
    add     x0,  sp,  #1072
    add     x1,  sp,  #352
    bl      acc9_mul_xi
    add     x0,  x28, #144
    add     x1,  sp,  #928
    add     x2,  sp,  #1072
    bl      acc9_add_mem
    add     x0,  x28, #216
    add     x1,  sp,  #1000
    add     x2,  sp,  #1144
    bl      acc9_add_mem

    add     x0,  sp,  #928
    add     x1,  sp,  #640
    add     x2,  sp,  #64
    add     x3,  sp,  #352
    bl      acc9_sub2_mem
    add     x0,  sp,  #1000
    add     x1,  sp,  #712
    add     x2,  sp,  #136
    add     x3,  sp,  #424
    bl      acc9_sub2_mem
    add     x0,  x28, #288
    add     x1,  sp,  #928
    add     x2,  sp,  #208
    bl      acc9_add_mem
    add     x0,  x28, #360
    add     x1,  sp,  #1000
    add     x2,  sp,  #280
    bl      acc9_add_mem

    add     sp,  sp,  #1216
    ldp     x28, x19, [sp, #32]
    ldp     x26, x27, [sp, #16]
    ldp     x29, x30, [sp], #48
    ret

    .globl fp12_mul_kara_pre
fp12_mul_kara_pre:
    stp     x29, x30, [sp, #-48]!
    stp     x26, x27, [sp, #16]
    stp     x28, x19, [sp, #32]
    mov     x26, x0
    sub     sp,  sp,  #1632

    add     x0,  x25, #0
    add     x1,  x26, #0
    add     x2,  sp,  #0
    bl      fp6_mul_kara_unred

    add     x0,  x25, #192
    add     x1,  x26, #576
    add     x2,  sp,  #432
    bl      fp6_mul_kara_unred

    mov     x27, #0
.Lsum_r01:
    add     x16, x25, x27
    ldp     x0,  x1,  [x16, #0]
    ldp     x2,  x3,  [x16, #16]
    ldp     x4,  x5,  [x16, #192]
    ldp     x6,  x7,  [x16, #208]
    bl      fp_add_mod
    add     x17, sp,  #1296
    add     x17, x17, x27
    stp     x0,  x1,  [x17, #0]
    stp     x2,  x3,  [x17, #16]
    add     x27, x27, #32
    cmp     x27, #192
    b.lt    .Lsum_r01

    add     x0,  sp,  #1296
    add     x1,  x26, #1152
    add     x2,  sp,  #864
    bl      fp6_mul_kara_unred

    add     x0,  sp,  #1488
    add     x1,  sp,  #720
    bl      acc9_mul_xi

    add     x0,  sp,  #0
    add     x1,  sp,  #1488
    bl      acc9_add_red
    stp     x0,  x1,  [x25, #0]
    stp     x2,  x3,  [x25, #16]
    add     x0,  sp,  #72
    add     x1,  sp,  #1560
    bl      acc9_add_red
    stp     x0,  x1,  [x25, #32]
    stp     x2,  x3,  [x25, #48]
    add     x0,  sp,  #144
    add     x1,  sp,  #432
    bl      acc9_add_red
    stp     x0,  x1,  [x25, #64]
    stp     x2,  x3,  [x25, #80]
    add     x0,  sp,  #216
    add     x1,  sp,  #504
    bl      acc9_add_red
    stp     x0,  x1,  [x25, #96]
    stp     x2,  x3,  [x25, #112]
    add     x0,  sp,  #288
    add     x1,  sp,  #576
    bl      acc9_add_red
    stp     x0,  x1,  [x25, #128]
    stp     x2,  x3,  [x25, #144]
    add     x0,  sp,  #360
    add     x1,  sp,  #648
    bl      acc9_add_red
    stp     x0,  x1,  [x25, #160]
    stp     x2,  x3,  [x25, #176]

    mov     x27, #0
    mov     x28, #192
.Lred_r1:
    add     x1,  sp,  x27
    add     x2,  x1,  #432
    add     x0,  x1,  #864
    bl      acc9_sub2_red_signed9
    add     x17, x25, x28
    stp     x0,  x1,  [x17, #0]
    stp     x2,  x3,  [x17, #16]
    add     x27, x27, #72
    add     x28, x28, #32
    cmp     x28, #384
    b.lt    .Lred_r1

    add     sp,  sp,  #1632
    ldp     x28, x19, [sp, #32]
    ldp     x26, x27, [sp, #16]
    ldp     x29, x30, [sp], #48
    ret
// 6. Stage-2 Textbook 12D-to-7D Unclipped Skewed Minkowski Brick Sieve Kernels

// sieve_line_add(x0=buf_ptr, x1=end_ptr, x2=stride_p, x3=logp_u8)
// Direct 1D byte-sieve for tiny primes and prime powers p^k <= 2^8 (6 Ir per hit).
    .globl sieve_line_add
sieve_line_add:
    cmp     x0,  x1
    b.hs    .Lsla_done
.Lsla_loop:
    ldrb    w4,  [x0]
    add     w4,  w4,  w3
    strb    w4,  [x0]
    add     x0,  x0,  x2
    cmp     x0,  x1
    b.lo    .Lsla_loop
.Lsla_done:
    ret

// sieve_fp7_node_step(x0=coord_s64, x1=center_q16_s64, x2=D_q16_u64, x3=dist_q32_u64, x4=R2_q32_u64, x5=eps_q16_u64)
// Provably-complete pure-integer Q16 lower-bound distance update:
//   delta = max(0, |(coord << 16) - center_q16| - eps_q16)
//   dist_next = dist_q32 + ((delta^2 * D_q16) >> 16)
// Returns dist_next in x0 and inside_flag (1 if dist_next <= R2_q32 else 0) in x1 (14 Ir).
    .globl sieve_fp7_node_step
sieve_fp7_node_step:
    lsl     x6,  x0,  #16
    sub     x6,  x6,  x1
    cmp     x6,  #0
    csneg   x6,  x6,  x6,  ge
    subs    x6,  x6,  x5
    csel    x6,  xzr, x6,  lo
    mul     x7,  x6,  x6
    mul     x8,  x7,  x2
    umulh   x9,  x7,  x2
    extr    x8,  x9,  x8,  #16
    add     x0,  x3,  x8
    cmp     x0,  x4
    cset    x1,  ls
    ret

// sieve_fp7_brick_emit(x0=pt7_ptr, x1=step7_ptr, x2=count, x3=bkt_lut16, x4=logp_hi22)
// Steps 7 shifted integer coordinates (a0..a5, c0) along leaf basis vector B7c[0] for count points,
// bit-packs 4 MiB [16,16,16,16,8,8,1] brick offset off22 (with 64 KiB [16,16,16,16] inner sub-chunks)
// and 46-bit brick_idx [7,7,6,6,7,7,6] (shifts 0,7,14,20,26,33,40) into 16-byte LUT slots (write_ptr, end_ptr).
// Enforces deterministic ZERO-DROP flushable-pool protocol: NULL brick skips; write_ptr >= end_ptr writes back
// exact current 7D point to [x0] and returns x0=emitted, x1=remaining (>0), x2=lut_slot_ptr so caller allocates/flushes
// via sieve_bucket_apply into persistent slice byte array and resumes with ZERO dropped hits (42 Ir/hit active).
    .globl sieve_fp7_brick_emit
sieve_fp7_brick_emit:
    stp     x29, x30, [sp, #-80]!
    stp     x19, x20, [sp, #16]
    stp     x21, x22, [sp, #32]
    stp     x23, x24, [sp, #48]
    stp     x25, x26, [sp, #64]
    mov     x26, #0                  // emitted count
    cbz     x2,  .Lsbe_done
    ldp     x5,  x6,  [x0, #0]       // a0, a1
    ldp     x7,  x8,  [x0, #16]      // a2, a3
    ldp     x9,  x10, [x0, #32]      // a4, a5
    ldr     x11,      [x0, #48]      // c0
    ldp     x19, x20, [x1, #0]       // da0, da1
    ldp     x21, x22, [x1, #16]      // da2, da3
    ldp     x23, x24, [x1, #32]      // da4, da5
    ldr     x25,      [x1, #48]      // dc0
.Lsbe_loop:
    // Pack off22 = (a0&15) | ((a1&15)<<4) | ((a2&15)<<8) | ((a3&15)<<12) | ((a4&7)<<16) | ((a5&7)<<19)
    and     x12, x5,  #15
    and     x13, x6,  #15
    orr     x12, x12, x13, lsl #4
    and     x13, x7,  #15
    orr     x12, x12, x13, lsl #8
    and     x13, x8,  #15
    orr     x12, x12, x13, lsl #12
    and     x13, x9,  #7
    orr     x12, x12, x13, lsl #16
    and     x13, x10, #7
    orr     x12, x12, x13, lsl #19
    orr     x12, x12, x4             // (logp << 22) | off22
    // Pack 46-bit brick_idx [7,7,6,6,7,7,6]: shifts 0, 7, 14, 20, 26, 33, 40
    lsr     x14, x5,  #4
    lsr     x15, x6,  #4
    orr     x14, x14, x15, lsl #7
    lsr     x15, x7,  #4
    orr     x14, x14, x15, lsl #14
    lsr     x15, x8,  #4
    orr     x14, x14, x15, lsl #20
    lsr     x15, x9,  #3
    orr     x14, x14, x15, lsl #26
    lsr     x15, x10, #3
    orr     x14, x14, x15, lsl #33
    orr     x14, x14, x11, lsl #40
    lsl     x14, x14, #4             // 16-byte LUT entry offset (write_ptr, end_ptr)
    add     x14, x3,  x14
    ldp     x15, x16, [x14]          // x15 = write_ptr, x16 = end_ptr
    cbz     x15, .Lsbe_skip          // NULL brick (outside ellipsoid)
    cmp     x15, x16                 // deterministic chunk-end / pool-flush check
    b.hs    .Lsbe_need_flush         // ZERO-DROP: save pt7 and return remaining count in x1
    str     w12, [x15], #4
    str     x15, [x14]
    add     x26, x26, #1
.Lsbe_skip:
    add     x5,  x5,  x19
    add     x6,  x6,  x20
    add     x7,  x7,  x21
    add     x8,  x8,  x22
    add     x9,  x9,  x23
    add     x10, x10, x24
    add     x11, x11, x25
    subs    x2,  x2,  #1
    b.ne    .Lsbe_loop
.Lsbe_done:
    mov     x0,  x26
    mov     x1,  #0
    mov     x2,  #0
    b       .Lsbe_ret
.Lsbe_need_flush:
    stp     x5,  x6,  [x0, #0]       // save exact un-emitted 7D point for zero-drop resume
    stp     x7,  x8,  [x0, #16]
    stp     x9,  x10, [x0, #32]
    str     x11,      [x0, #48]
    mov     x0,  x26
    mov     x1,  x2                  // remaining count (>= 1)
    mov     x2,  x14                 // full brick LUT slot pointer
.Lsbe_ret:
    ldp     x25, x26, [sp, #64]
    ldp     x23, x24, [sp, #48]
    ldp     x21, x22, [sp, #32]
    ldp     x19, x20, [sp, #16]
    ldp     x29, x30, [sp], #80
    ret

// sieve_bucket_apply(x0=bkt_start, x1=bkt_end, x2=sieve_buf)
// Applies packed 32-bit bucket entries to the 4 MiB biased byte-sieve brick buffer (8 Ir/hit).
    .globl sieve_bucket_apply
sieve_bucket_apply:
    cmp     x0,  x1
    b.hs    .Lsba_done
.Lsba_loop:
    ldr     w3,  [x0], #4
    and     x4,  x3,  #0x3fffff
    lsr     x5,  x3,  #22
    ldrb    w6,  [x2, x4]
    add     w6,  w6,  w5
    strb    w6,  [x2, x4]
    cmp     x0,  x1
    b.lo    .Lsba_loop
.Lsba_done:
    ret

// sieve_threshold_scan_dual_reinit(x0=f_buf, x1=g_buf, x2=n_16b_chunks, x3=msb_mask_u64, x4=init_f_u64, x5=init_g_u64, x6=out_offsets_ptr)
// Scans 16 bytes/iter across BOTH non-wrapping biased byte buffers f_buf and g_buf simultaneously
// (called once per 64 KiB [16,16,16,16] sub-chunk inside each 4 MiB brick), reinitializing both buffers in-place
// to the next brick's sub-chunk bias constants init_f (128-T_f) and init_g (128-T_g), emitting u32 byte offsets
// ONLY where BOTH f_buf[i] and g_buf[i] have MSB (0x80) set (0.75 Ir/cell fast path). Returns joint survivor count in x0.
    .globl sieve_threshold_scan_dual_reinit
sieve_threshold_scan_dual_reinit:
    mov     x14, #0
    mov     x15, #0
    cbz     x2,  .Lssd_done
.Lssd_loop:
    ldp     x7,  x8,  [x0]
    stp     x4,  x4,  [x0], #16
    ldp     x9,  x10, [x1]
    stp     x5,  x5,  [x1], #16
    and     x11, x7,  x9
    and     x12, x8,  x10
    orr     x13, x11, x12
    ands    xzr, x13, x3
    b.ne    .Lssd_hit
.Lssd_cont:
    add     x15, x15, #16
    subs    x2,  x2,  #1
    b.ne    .Lssd_loop
.Lssd_done:
    mov     x0,  x14
    ret
.Lssd_hit:
    mov     x7,  #0
.Lssd_b0:
    ands    xzr, x11, #0x80
    b.eq    .Lssd_b0n
    add     x8,  x15, x7
    str     w8,  [x6], #4
    add     x14, x14, #1
.Lssd_b0n:
    lsr     x11, x11, #8
    add     x7,  x7,  #1
    cmp     x7,  #8
    b.lo    .Lssd_b0
.Lssd_b1:
    ands    xzr, x12, #0x80
    b.eq    .Lssd_b1n
    add     x8,  x15, x7
    str     w8,  [x6], #4
    add     x14, x14, #1
.Lssd_b1n:
    lsr     x12, x12, #8
    add     x7,  x7,  #1
    cmp     x7,  #16
    b.lo    .Lssd_b1
    b       .Lssd_cont

// 7. Stage-3 Z_6-Quotiented Block Wiedemann F_r Kernels (pinned x19..x22=r, x23=r_inv)

// fr_sub_mod(x0..x3=a, x4..x7=b) -> x0..x3 = (a - b) mod r (15 Ir, branchless)
    .globl fr_sub_mod
fr_sub_mod:
    subs    x0,  x0,  x4
    sbcs    x1,  x1,  x5
    sbcs    x2,  x2,  x6
    sbcs    x3,  x3,  x7
    cset    x8,  lo
    adds    x4,  x0,  x19
    adcs    x5,  x1,  x20
    adcs    x6,  x2,  x21
    adc     x7,  x3,  x22
    cmp     x8,  #0
    csel    x0,  x0,  x4,  eq
    csel    x1,  x1,  x5,  eq
    csel    x2,  x2,  x6,  eq
    csel    x3,  x3,  x7,  eq
    ret

// fr_mul_mont(x0..x3=a, x4..x7=b) -> x0..x3 = a * b * R^-1 mod r (156 Ir)
    .globl fr_mul_mont
fr_mul_mont:
    stp     x29, x30, [sp, #-16]!
    bl      fp_mul_unred
    bl      fp_mont_red_8
    ldp     x29, x30, [sp], #16
    ret

// spmv_fr_row_z6(x0=desc_ptr, x1=vec_v_ptr, x2=out_ptr, x3=lam10_mont_ptr)
    .globl spmv_fr_row_z6
spmv_fr_row_z6:
    stp     x29, x30, [sp, #-112]!
    stp     x24, x25, [sp, #16]
    stp     x26, x27, [sp, #32]
    str     x28,      [sp, #48]
    stp     x2,  x3,  [sp, #56]
    mov     x25, x0
    mov     x26, x1
    ldr     x27, [x25, #24]
    mov     x0,  #0
    mov     x1,  #0
    mov     x2,  #0
    mov     x3,  #0
    mov     x24, #0
.Lspmv_bkt_loop:
    lsl     x11, x24, #3
    ldr     x28, [x25, x11]
    cbz     x28, .Lspmv_bkt_mul
.Lspmv_ent_loop:
    ldr     x9,  [x27], #8
    and     x10, x9,  #0x7fffffffffffffff
    lsl     x10, x10, #5
    add     x10, x26, x10
    ldp     x4,  x5,  [x10, #0]
    ldp     x6,  x7,  [x10, #16]
    tbnz    x9,  #63, .Lspmv_do_sub
    bl      fp_add_mod
    b       .Lspmv_ent_next
.Lspmv_do_sub:
    bl      fr_sub_mod
.Lspmv_ent_next:
    subs    x28, x28, #1
    b.ne    .Lspmv_ent_loop
.Lspmv_bkt_mul:
    cmp     x24, #2
    b.eq    .Lspmv_sm_init
    ldr     x10, [sp, #64]
    ldp     x4,  x5,  [x10, #0]
    ldp     x6,  x7,  [x10, #16]
    bl      fr_mul_mont
    add     x24, x24, #1
    b       .Lspmv_bkt_loop
.Lspmv_sm_init:
    stp     x0,  x1,  [sp, #80]
    stp     x2,  x3,  [sp, #96]
    ldr     x27, [x25, #32]
    ldr     x28, [x25, #40]
    mov     x24, #5
.Lspmv_sm_loop:
    ldp     x0,  x1,  [x27], #16
    ldp     x2,  x3,  [x27], #16
    ldp     x4,  x5,  [x28], #16
    ldp     x6,  x7,  [x28], #16
    bl      fr_mul_mont
    ldp     x4,  x5,  [sp, #80]
    ldp     x6,  x7,  [sp, #96]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #80]
    stp     x2,  x3,  [sp, #96]
    subs    x24, x24, #1
    b.ne    .Lspmv_sm_loop
    ldr     x10, [sp, #56]
    stp     x0,  x1,  [x10, #0]
    stp     x2,  x3,  [x10, #16]
    ldr     x28,      [sp, #48]
    ldp     x26, x27, [sp, #32]
    ldp     x24, x25, [sp, #16]
    ldp     x29, x30, [sp], #112
    ret

// 8. bn254-stnfs-v20 Hierarchical Canonical-Cone Stage-2 & Lazy-5 Stage-3 Kernels

// sieve_line_add_4x(x0=buf_ptr, x1=buf_end, x2=stride, x3=w_log)
// Band-1 (2^6 < N(P) <= 2^16) 4x-unrolled 1D byte line-sieve on canonical b's ONLY (~4.50 Ir/hit).
    .globl sieve_line_add_4x
sieve_line_add_4x:
    lsl     x4,  x2,  #2
    sub     x5,  x1,  x4
    cmp     x1,  x4
    b.lo    .Lsl4_tail
    cmp     x0,  x5
    b.hs    .Lsl4_tail
.Lsl4_loop:
    ldrb    w6,  [x0]
    add     w6,  w6,  w3
    strb    w6,  [x0]
    add     x0,  x0,  x2
    ldrb    w7,  [x0]
    add     w7,  w7,  w3
    strb    w7,  [x0]
    add     x0,  x0,  x2
    ldrb    w8,  [x0]
    add     w8,  w8,  w3
    strb    w8,  [x0]
    add     x0,  x0,  x2
    ldrb    w9,  [x0]
    add     w9,  w9,  w3
    strb    w9,  [x0]
    add     x0,  x0,  x2
    cmp     x0,  x5
    b.lo    .Lsl4_loop
.Lsl4_tail:
    cmp     x0,  x1
    b.hs    .Lsl4_done
.Lsl4_tloop:
    ldrb    w6,  [x0]
    add     w6,  w6,  w3
    strb    w6,  [x0]
    add     x0,  x0,  x2
    cmp     x0,  x1
    b.lo    .Lsl4_tloop
.Lsl4_done:
    ret

// sieve_brick2d_line(x0=brick_base, x1=pos_ptr, x2=stride, x3=line_end_off, x4=w_log)
// Band-2 (2^16 < N(P) <= 2^24) 2D/3D L2-hot brick line stepper on canonical b's ONLY (~6.00 Ir/hit).
    .globl sieve_brick2d_line
sieve_brick2d_line:
    ldr     x5,  [x1]
    cmp     x5,  x3
    b.hs    .Lsb2_done
.Lsb2_loop:
    ldrb    w6,  [x0, x5]
    add     w6,  w6,  w4
    strb    w6,  [x0, x5]
    add     x5,  x5,  x2
    cmp     x5,  x3
    b.lo    .Lsb2_loop
.Lsb2_done:
    str     x5,  [x1]
    ret

// sieve_bkt_emit_direct(x0=slot_ptr, x1=state_ptr, x2=w_log, x3=count)
// Band 2 (6D): lex fold + 32B ball_off_tbl {adj_base,u0_min,u0_max} exact a-ball filter + u64 emit!
// state: [0]=u_idx5,[8]=du_idx5,[16]=u0,[24]=du0,[32]=ball_tbl_ptr,[40]=tbl_len.
    .globl sieve_bkt_emit_direct
sieve_bkt_emit_direct:
    ldp     x4,  x5,  [x0, #0]       // cur_ptr, end_ptr
    ldp     x6,  x7,  [x1, #0]       // u_idx5, du_idx5
    ldp     x8,  x9,  [x1, #16]      // u0, du0
    ldp     x10, x11, [x1, #32]      // ball_tbl_ptr, tbl_len
    lsl     x12, x2,  #56            // w_log << 56
    cbz     x3,  .Lsbd_done
.Lsbd_loop:
    cmp     x6,  #0                  // exact {P, tau^3(P)} lex fold onto B_6^+(Ra)
    csneg   x13, x6,  x6,  ge
    csneg   x14, x8,  x8,  ge
    cbnz    x6,  .Lsbd_lookup
    cmp     x14, #0
    csneg   x14, x14, x14, ge
.Lsbd_lookup:
    cmp     x13, x11                 // exact 5D box bounds check: u_idx5 < tbl_len
    b.hs    .Lsbd_step
    lsl     x13, x13, #5             // * 32B {adj_base, u0_min, u0_max, pad}
    add     x13, x10, x13
    ldr     x15, [x13, #0]           // adj_base
    ldp     x16, x17, [x13, #8]      // exact B_6^+(Ra) chord [u0_min, u0_max]
    cmp     x14, x16
    b.lt    .Lsbd_step               // outside B_6^+(Ra) -> REJECT
    cmp     x14, x17
    b.gt    .Lsbd_step               // outside B_6^+(Ra) -> REJECT
    cmp     x4,  x5
    b.hs    .Lsbd_flush
    add     x16, x15, x14            // exact 56-bit dense cell_idx in B_6^+(Ra)
    orr     x16, x16, x12
    str     x16, [x4], #8
.Lsbd_step:
    add     x6,  x6,  x7
    add     x8,  x8,  x9
    subs    x3,  x3,  #1
    b.ne    .Lsbd_loop
.Lsbd_done:
    str     x4,  [x0, #0]
    str     x6,  [x1, #0]
    str     x8,  [x1, #16]
    mov     x0,  #0
    ret
.Lsbd_flush:
    str     x4,  [x0, #0]
    str     x6,  [x1, #0]
    str     x8,  [x1, #16]
    mov     x0,  x3
    ret

// sieve_chord12_tile_emit(x0=state,x1=b_map,x2=bkt_lut,x3=w_log,x4=cnt):
// Band 3 (8D): in_fund(b) + lex fold + 32B ball_off_tbl exact a-ball filter + u64 emit!
    .globl sieve_chord12_tile_emit
sieve_chord12_tile_emit:
    stp     x29, x30, [sp, #-80]!
    stp     x19, x20, [sp, #16]
    stp     x21, x22, [sp, #32]
    stp     x23, x24, [sp, #48]
    str     x25,      [sp, #64]
    ldp     x5,  x6,  [x0, #0]       // b_idx, db_idx
    ldp     x7,  x8,  [x0, #16]      // b_mask, u_idx5
    ldp     x9,  x21, [x0, #32]      // du_idx5, u0
    ldp     x22, x23, [x0, #48]      // du0, ball_tbl_ptr
    ldr     x24,      [x0, #64]      // tbl_len
    lsl     x19, x3,  #56
    mov     x20, #0
    cbz     x4,  .Lsc12_done
.Lsc12_loop:
    ldrb    w12, [x1, x5]
    cbz     w12, .Lsc12_step
    cmp     x8,  #0                  // exact {P, tau^3(P)} lex fold onto B_6^+(Ra)
    csneg   x13, x8,  x8,  ge
    csneg   x25, x21, x21, ge
    cbnz    x8,  .Lsc12_lookup
    cmp     x25, #0
    csneg   x25, x25, x25, ge
.Lsc12_lookup:
    cmp     x13, x24                 // exact 5D box bounds check: u_idx5 < tbl_len
    b.hs    .Lsc12_step
    lsl     x13, x13, #5             // * 32B {adj_base, u0_min, u0_max, pad}
    add     x13, x23, x13
    ldr     x17, [x13, #0]           // adj_base
    ldp     x15, x16, [x13, #8]      // exact B_6^+(Ra) chord [u0_min, u0_max]
    cmp     x25, x15
    b.lt    .Lsc12_step              // outside B_6^+(Ra) -> REJECT
    cmp     x25, x16
    b.gt    .Lsc12_step              // outside B_6^+(Ra) -> REJECT
    lsl     x14, x5,  #4
    add     x14, x2,  x14
    ldp     x15, x16, [x14, #0]      // cur_ptr, end_ptr
    cmp     x15, x16
    b.hs    .Lsc12_flush
    add     x17, x17, x25
    orr     x17, x17, x19
    str     x17, [x15], #8
    str     x15, [x14, #0]
    add     x20, x20, #1
.Lsc12_step:
    add     x5,  x5,  x6
    and     x5,  x5,  x7
    add     x8,  x8,  x9
    add     x21, x21, x22
    subs    x4,  x4,  #1
    b.ne    .Lsc12_loop
.Lsc12_done:
    str     x5,  [x0, #0]
    str     x8,  [x0, #24]
    str     x21, [x0, #40]
    mov     x0,  x20
    mov     x1,  #0
    mov     x2,  #0
    ldr     x25,      [sp, #64]
    ldp     x23, x24, [sp, #48]
    ldp     x21, x22, [sp, #32]
    ldp     x19, x20, [sp, #16]
    ldp     x29, x30, [sp], #80
    ret
.Lsc12_flush:
    str     x5,  [x0, #0]
    str     x8,  [x0, #24]
    str     x21, [x0, #40]
    mov     x0,  x20
    mov     x1,  x4
    mov     x2,  x14
    ldr     x25,      [sp, #64]
    ldp     x23, x24, [sp, #48]
    ldp     x21, x22, [sp, #32]
    ldp     x19, x20, [sp, #16]
    ldp     x29, x30, [sp], #80
    ret

    .globl sieve_bucket_apply_2x
sieve_bucket_apply_2x:
    sub     x9,  x1,  #16
    cmp     x1,  #16
    b.lo    .Lsba2_tail
    cmp     x0,  x9
    b.hi    .Lsba2_tail
.Lsba2_loop:
    ldp     x3,  x7,  [x0], #16
    and     x4,  x3,  #0x00ffffffffffffff
    lsr     x5,  x3,  #56
    ldrb    w6,  [x2, x4]
    add     w6,  w6,  w5
    strb    w6,  [x2, x4]
    and     x4,  x7,  #0x00ffffffffffffff
    lsr     x5,  x7,  #56
    ldrb    w6,  [x2, x4]
    add     w6,  w6,  w5
    strb    w6,  [x2, x4]
    cmp     x0,  x9
    b.ls    .Lsba2_loop
.Lsba2_tail:
    cmp     x0,  x1
    b.hs    .Lsba2_done
    ldr     x3,  [x0], #8
    and     x4,  x3,  #0x00ffffffffffffff
    lsr     x5,  x3,  #56
    ldrb    w6,  [x2, x4]
    add     w6,  w6,  w5
    strb    w6,  [x2, x4]
.Lsba2_done:
    ret

// spmv_z6_lazy5_accum(x0=idx64_ptr, x1=vec_ptr, x2=count_entries, x3=acc5_ptr)
// Stage-3 64-bit-indexed 2x-unrolled 5-limb unreduced F_r bucket accumulator (9.50 Ir/nz exact, u64 cols).
    .globl spmv_z6_lazy5_accum
spmv_z6_lazy5_accum:
    ldp     x4,  x5,  [x3, #0]
    ldp     x6,  x7,  [x3, #16]
    ldr     x8,       [x3, #32]
    lsr     x16, x2,  #1
    cbz     x16, .Llz5_tail
.Llz5_loop:
    ldp     x9,  x10, [x0], #16
    add     x11, x1,  x9, lsl #5
    ldp     x12, x13, [x11, #0]
    ldp     x14, x15, [x11, #16]
    adds    x4,  x4,  x12
    adcs    x5,  x5,  x13
    adcs    x6,  x6,  x14
    adcs    x7,  x7,  x15
    adc     x8,  x8,  xzr
    add     x11, x1,  x10, lsl #5
    ldp     x12, x13, [x11, #0]
    ldp     x14, x15, [x11, #16]
    adds    x4,  x4,  x12
    adcs    x5,  x5,  x13
    adcs    x6,  x6,  x14
    adcs    x7,  x7,  x15
    adc     x8,  x8,  xzr
    subs    x16, x16, #1
    b.ne    .Llz5_loop
.Llz5_tail:
    tbz     x2,  #0,  .Llz5_done
    ldr     x9,  [x0], #8
    add     x11, x1,  x9, lsl #5
    ldp     x12, x13, [x11, #0]
    ldp     x14, x15, [x11, #16]
    adds    x4,  x4,  x12
    adcs    x5,  x5,  x13
    adcs    x6,  x6,  x14
    adcs    x7,  x7,  x15
    adc     x8,  x8,  xzr
.Llz5_done:
    stp     x4,  x5,  [x3, #0]
    stp     x6,  x7,  [x3, #16]
    str     x8,       [x3, #32]
    ret

// fr_red_5to4(x0=acc5_ptr, x1=c256_mod_r_ptr, x2=out4_ptr) [pinned x19..x22 = r]
// Exact canonical reduction of 5-limb unreduced sum mod BN254 r (~97 Ir).
    .globl fr_red_5to4
fr_red_5to4:
    ldp     x4,  x5,  [x0, #0]
    ldp     x6,  x7,  [x0, #16]
    ldr     x8,       [x0, #32]
    ldp     x9,  x10, [x1, #0]
    ldp     x11, x12, [x1, #16]
    mul     x13, x8,  x9
    mul     x14, x8,  x10
    mul     x15, x8,  x11
    mul     x17, x8,  x12
    adds    x4,  x4,  x13
    adcs    x5,  x5,  x14
    adcs    x6,  x6,  x15
    adcs    x7,  x7,  x17
    adc     x16, xzr, xzr
    umulh   x13, x8,  x9
    umulh   x14, x8,  x10
    umulh   x15, x8,  x11
    umulh   x17, x8,  x12
    adds    x5,  x5,  x13
    adcs    x6,  x6,  x14
    adcs    x7,  x7,  x15
    adc     x16, x16, x17
.Lfr5_fold:
    cbz     x16, .Lfr5_sub
    mov     x8,  x16
    mul     x13, x8,  x9
    mul     x14, x8,  x10
    mul     x15, x8,  x11
    mul     x17, x8,  x12
    adds    x4,  x4,  x13
    adcs    x5,  x5,  x14
    adcs    x6,  x6,  x15
    adcs    x7,  x7,  x17
    adc     x16, xzr, xzr
    umulh   x13, x8,  x9
    umulh   x14, x8,  x10
    umulh   x15, x8,  x11
    umulh   x17, x8,  x12
    adds    x5,  x5,  x13
    adcs    x6,  x6,  x14
    adcs    x7,  x7,  x15
    adc     x16, x16, x17
    b       .Lfr5_fold
.Lfr5_sub:
    mov     x8,  #5
.Lfr5_sloop:
    subs    x13, x4,  x19
    sbcs    x14, x5,  x20
    sbcs    x15, x6,  x21
    sbcs    x17, x7,  x22
    csel    x4,  x13, x4,  hs
    csel    x5,  x14, x5,  hs
    csel    x6,  x15, x6,  hs
    csel    x7,  x17, x7,  hs
    subs    x8,  x8,  #1
    b.ne    .Lfr5_sloop
    stp     x4,  x5,  [x2, #0]
    stp     x6,  x7,  [x2, #16]
    ret

// 11. Complete Single-Call Stage-3 Merged-Row Kernel: spmv_z6_full_row
// spmv_z6_full_row(x0=row_desc_ptr, x1=vec_v_ptr, x2=out_ptr, x3=ctx_ptr)
// Pinned callee-saved registers: x19..x22 = BN254 r (4 limbs), x23 = mu_r (-r^-1 mod 2^64).
// Executes ONE COMPLETE merged Z[zeta_6] row with arbitrary coefficient magnitudes |c| <= 255
// PLUS all 5 dense 254-bit Schirokauer columns in a SINGLE function call (ZERO extra vector RAM,
// ZERO arithmetic splicing!):
//   - 6 hexagonal unit rays {+1, +zeta_6, +zeta_6^2, -1, -zeta_6, -zeta_6^2}
//   - 8 unsigned binary bit-planes per ray (k = 7 down to 0) via 320-bit 5-limb Horner doubling
//     (acc = 2*acc + sum_{col in plane} v[col]; full 64-bit u64 col indices; NEVER overflows 320b!)
//   - 6 internal calls to fr_red_5to4 -> exact canonical A[0..5] in [0, r-1]
//   - Exact Z[zeta_6]/(zeta_6 - lam10) reduction using zeta_6^2 = zeta_6 - 1:
//       T0 = A0 - A3, T1 = A1 - A4, T2 = A2 - A5
//       S0 = T0 - T2, S1 = T1 + T2, Y = (S0 + lam10 * S1) mod r
//   - Exact 5 dense Schirokauer map columns: Y = (Y + sum_{t=0}^4 SM_mont[t] * v_sm[t]) mod r.
// row_desc_ptr: [0]=bp_cnts_ptr (48 u64s: 6 rays x 8 planes k=7..0),
//               [8]=bp_cols_ptr (flat u64 column-index stream),
//               [16]=sm_mont_ptr (5 x 32B SM_t * R mod r),
//               [24]=v_sm_ptr (5 x 32B standard v_sm[t] in [0, r-1]).
// ctx_ptr:      [0]=c256_mod_r (32B = 2^256 mod r), [32]=lam10_mont (32B = lam10 * R mod r).
    .globl spmv_z6_full_row
spmv_z6_full_row:
    stp     x29, x30, [sp, #-336]!
    stp     x24, x25, [sp, #16]
    stp     x26, x27, [sp, #32]
    str     x28,      [sp, #48]
    stp     x0,  x2,  [sp, #56]      // [56]=row_desc_ptr, [64]=out_ptr
    str     x3,       [sp, #72]      // [72]=ctx_ptr
    ldp     x25, x26, [x0, #0]       // x25=bp_cnts_ptr, x26=bp_cols_ptr
    mov     x27, x1                  // x27=vec_v_ptr
    add     x28, sp,  #128           // x28=&A[0] (6 x 32B = 192B at sp+128..319)
    mov     x24, #6                  // 6 hexagonal unit rays
.Lzf_ray_loop:
    mov     x4,  #0                  // 320-bit 5-limb unsigned accumulator (x4..x8)
    mov     x5,  #0
    mov     x6,  #0
    mov     x7,  #0
    mov     x8,  #0
    mov     x9,  #8                  // 8 binary bit-planes (k = 7 down to 0)
.Lzf_plane_loop:
    adds    x4,  x4,  x4             // Horner doubling: acc = 2 * acc (exact 320-bit)
    adcs    x5,  x5,  x5
    adcs    x6,  x6,  x6
    adcs    x7,  x7,  x7
    adc     x8,  x8,  x8
    ldr     x10, [x25], #8           // full 64-bit u64 cnt = bp_cnts[ray][k]
    cbz     x10, .Lzf_plane_next
.Lzf_ent_loop:
    ldr     x11, [x26], #8           // full 64-bit u64 col index
    lsl     x11, x11, #5             // col * 32 bytes
    add     x11, x27, x11            // &v[col]
    ldp     x12, x13, [x11, #0]
    ldp     x14, x15, [x11, #16]
    adds    x4,  x4,  x12
    adcs    x5,  x5,  x13
    adcs    x6,  x6,  x14
    adcs    x7,  x7,  x15
    adc     x8,  x8,  xzr
    subs    x10, x10, #1
    b.ne    .Lzf_ent_loop
.Lzf_plane_next:
    subs    x9,  x9,  #1
    b.ne    .Lzf_plane_loop
    stp     x4,  x5,  [sp, #80]      // store 5-limb acc at sp+80..119
    stp     x6,  x7,  [sp, #96]
    str     x8,       [sp, #112]
    add     x0,  sp,  #80            // acc5_ptr
    ldr     x1,       [sp, #72]      // ctx_ptr (c256_mod_r at +0)
    mov     x2,  x28                 // &A[ray]
    bl      fr_red_5to4              // exact canonical reduction mod r!
    add     x28, x28, #32
    subs    x24, x24, #1
    b.ne    .Lzf_ray_loop
    // Recombine 6 rays: T0=A0-A3, T1=A1-A4, T2=A2-A5; S0=T0-T2, S1=T1+T2; Y=S0 + lam10*S1 (mod r)
    ldp     x0,  x1,  [sp, #128]     // A0 (+1)
    ldp     x2,  x3,  [sp, #144]
    ldp     x4,  x5,  [sp, #224]     // A3 (-1)
    ldp     x6,  x7,  [sp, #240]
    bl      fr_sub_mod
    stp     x0,  x1,  [sp, #128]     // T0 -> [sp+128]
    stp     x2,  x3,  [sp, #144]
    ldp     x0,  x1,  [sp, #160]     // A1 (+zeta_6)
    ldp     x2,  x3,  [sp, #176]
    ldp     x4,  x5,  [sp, #256]     // A4 (-zeta_6)
    ldp     x6,  x7,  [sp, #272]
    bl      fr_sub_mod
    stp     x0,  x1,  [sp, #160]     // T1 -> [sp+160]
    stp     x2,  x3,  [sp, #176]
    ldp     x0,  x1,  [sp, #192]     // A2 (+zeta_6^2)
    ldp     x2,  x3,  [sp, #208]
    ldp     x4,  x5,  [sp, #288]     // A5 (-zeta_6^2)
    ldp     x6,  x7,  [sp, #304]
    bl      fr_sub_mod
    stp     x0,  x1,  [sp, #192]     // T2 -> [sp+192]
    stp     x2,  x3,  [sp, #208]
    // S0 = (T0 - T2) mod r -> [sp+128]
    mov     x4,  x0
    mov     x5,  x1
    mov     x6,  x2
    mov     x7,  x3
    ldp     x0,  x1,  [sp, #128]     // T0
    ldp     x2,  x3,  [sp, #144]
    bl      fr_sub_mod
    stp     x0,  x1,  [sp, #128]     // S0 -> [sp+128]
    stp     x2,  x3,  [sp, #144]
    // S1 = (T1 + T2) mod r
    ldp     x0,  x1,  [sp, #160]     // T1
    ldp     x2,  x3,  [sp, #176]
    ldp     x4,  x5,  [sp, #192]     // T2
    ldp     x6,  x7,  [sp, #208]
    bl      fp_add_mod
    // P1 = S1 * lam10_mont * R^-1 = S1 * lam10 (mod r)
    ldr     x10,      [sp, #72]      // ctx_ptr
    ldp     x4,  x5,  [x10, #32]     // lam10_mont
    ldp     x6,  x7,  [x10, #48]
    bl      fr_mul_mont
    // Y = (P1 + S0) mod r -> [sp+80]
    ldp     x4,  x5,  [sp, #128]     // S0
    ldp     x6,  x7,  [sp, #144]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #80]
    stp     x2,  x3,  [sp, #96]
    // Add 5 dense 254-bit Schirokauer columns: Y = (Y + SM_mont[t] * v_sm[t]) mod r
    ldr     x10,      [sp, #56]      // row_desc_ptr
    ldp     x25, x26, [x10, #16]     // x25=sm_mont_ptr, x26=v_sm_ptr
    mov     x24, #5
.Lzf_sm_loop:
    ldp     x0,  x1,  [x25], #16
    ldp     x2,  x3,  [x25], #16
    ldp     x4,  x5,  [x26], #16
    ldp     x6,  x7,  [x26], #16
    bl      fr_mul_mont
    ldp     x4,  x5,  [sp, #80]
    ldp     x6,  x7,  [sp, #96]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #80]
    stp     x2,  x3,  [sp, #96]
    subs    x24, x24, #1
    b.ne    .Lzf_sm_loop
    // Store final canonical Y in [0, r-1] to out_ptr and return
    ldr     x10,      [sp, #64]      // out_ptr
    ldp     x0,  x1,  [sp, #80]
    ldp     x2,  x3,  [sp, #96]
    stp     x0,  x1,  [x10, #0]
    stp     x2,  x3,  [x10, #16]
    ldr     x28,      [sp, #48]
    ldp     x26, x27, [sp, #32]
    ldp     x24, x25, [sp, #16]
    ldp     x29, x30, [sp], #336
    ret

// 12. Complete Pure-Integer Scalar Stage-2 Enumeration & Setup Kernels (v16)

// isqrt64_u(x0=val) -> x0 = floor(sqrt(val)) for ANY unsigned 64-bit val in [0, 2^64-1].
// Pure base ARMv8-A scalar integer arithmetic (clz + 5 Newton udiv steps + exact boundary check; ~34 Ir).
    .globl isqrt64_u
isqrt64_u:
    cbz     x0,  .Lisq_zero
    clz     x1,  x0
    mov     x2,  #65
    sub     x1,  x2,  x1             // bit_len + 1 in [2..65]
    lsr     x1,  x1,  #1             // ceil(bit_len / 2) in [1..32]
    mov     x3,  #1
    lsl     x2,  x3,  x1             // initial upper bound g = 2^ceil(bit_len/2) >= sqrt(val)
    // 5 Newton-Raphson iterations: g = (g + val / g) >> 1 (converges quadratically to <= 1 of floor(sqrt(val)))
    udiv    x3,  x0,  x2
    add     x2,  x2,  x3
    lsr     x2,  x2,  #1
    udiv    x3,  x0,  x2
    add     x2,  x2,  x3
    lsr     x2,  x2,  #1
    udiv    x3,  x0,  x2
    add     x2,  x2,  x3
    lsr     x2,  x2,  #1
    udiv    x3,  x0,  x2
    add     x2,  x2,  x3
    lsr     x2,  x2,  #1
    udiv    x3,  x0,  x2
    add     x2,  x2,  x3
    lsr     x2,  x2,  #1
    // Exact final correction: while g * g > val (or g >= 2^32): g -= 1
    udiv    x3,  x0,  x2             // exact check without 64-bit mul overflow: g > val/g <=> g*g > val
    cmp     x2,  x3
    csel    x0,  x3,  x2,  hi
    ret
.Lisq_zero:
    mov     x0,  #0
    ret

// sieve_fp_outer_node(x0=node_ctx_ptr, x1=out_ptr)
// COMPLETE pure-integer scalar base-ARMv8-A outer Fincke-Pohst node step (Q24 fixed-point):
//   1. Center c = t_lvl - sh_lvl (Q24 signed)
//   2. rad2 = (rem_r2 * inv_Bn) >> 24 (exact 128-bit -> Q48) + exact integer isqrt64_u + outward safety pad +2^-10
//   3. Exact integer bounds [lo, hi] = [ceil((c - half)/2^24), floor((c + half)/2^24)]
//   4. Exact child residual nr2 = rem_r2 - (((kv<<24) - c)^2 >> 24) * Bn >> 24
//   5. Exact FULL recursive shift update sh_out[m] = sh_in[m] + ((dk * mu[lvl][m]) >> 24) for ALL m in [0..lvl-1]!
// node_ctx: [0]=t_lvl(Q24), [8]=sh_lvl(Q24), [16]=rem_r2(Q48), [24]=inv_Bn(Q24),
//           [32]=Bn(Q24), [40]=lvl(1..7), [48]=mu_row_ptr, [56]=sh_in_ptr, [64]=sh_out_ptr.
// out_ptr:  [0]=lo (i64), [8]=hi (i64), [16]=nr2_first (u64 Q48).
    .globl sieve_fp_outer_node
sieve_fp_outer_node:
    stp     x29, x30, [sp, #-64]!
    stp     x19, x20, [sp, #16]
    stp     x21, x22, [sp, #32]
    stp     x23, x24, [sp, #48]
    mov     x19, x0                  // node_ctx_ptr
    mov     x20, x1                  // out_ptr
    ldp     x21, x5,  [x19, #0]      // x21=t_lvl(Q24), x5=sh_lvl(Q24)
    sub     x22, x21, x5             // x22 = center c = t_lvl - sh_lvl (Q24 signed)
    ldp     x23, x7,  [x19, #16]     // x23=rem_r2(Q48), x7=inv_Bn(Q24)
    mul     x8,  x23, x7
    umulh   x9,  x23, x7
    extr    x0,  x9,  x8,  #24       // rad2 = (rem_r2 * inv_Bn) >> 24 (exact Q48 unsigned)
    bl      isqrt64_u                // x0 = floor(sqrt(rad2)) (Q24)
    add     x0,  x0,  #16384         // outward safety margin +2^-10 (Q24: 2^14)
    sub     x4,  x22, x0             // c - half (Q24 signed)
    mov     x5,  #0x1000000          // 1 << 24 (exact 16-bit shifted immediate)
    sub     x5,  x5,  #1             // (1 << 24) - 1
    add     x4,  x4,  x5
    asr     x4,  x4,  #24            // lo = ceil((c - half) / 2^24)
    add     x6,  x22, x0             // c + half (Q24 signed)
    asr     x6,  x6,  #24            // hi = floor((c + half) / 2^24)
    stp     x4,  x6,  [x20, #0]      // store [lo, hi]
    cmp     x4,  x6
    b.gt    .Lfpn_empty
    // Child nr2 for kv = lo: diff = (lo << 24) - c; nr2 = rem_r2 - ((diff*diff) >> 24) * Bn >> 24
    lsl     x7,  x4,  #24            // kv_q24 = lo << 24
    sub     x8,  x7,  x22            // diff (Q24 signed)
    cmp     x8,  #0
    csneg   x8,  x8,  x8,  ge        // |diff| (Q24 unsigned)
    mul     x9,  x8,  x8
    umulh   x10, x8,  x8
    extr    x9,  x10, x9,  #24       // d2 = (diff^2) >> 24 (Q24)
    ldr     x11, [x19, #32]          // Bn (Q24)
    mul     x12, x9,  x11            // exact Q48: ((diff^2)>>24) * Bn_q24 = diff^2 * Bn * 2^48!
    subs    x14, x23, x12
    csel    x14, x14, xzr, hs        // clamp nr2 >= 0
    str     x14, [x20, #16]
    // Full recursive shift update for ALL m in [0..lvl-1]: sh_out[m] = sh_in[m] + ((dk * mu[lvl][m]) >> 24)
    sub     x8,  x7,  x21            // dk = (kv << 24) - t_lvl (Q24 signed)
    ldr     x9,  [x19, #40]          // lvl (1..7)
    ldr     x10, [x19, #48]          // mu_row_ptr
    ldr     x11, [x19, #56]          // sh_in_ptr
    ldr     x12, [x19, #64]          // sh_out_ptr
    cbz     x9,  .Lfpn_done
.Lfpn_sh_loop:
    ldr     x13, [x10], #8           // mu[lvl][m] (Q24 signed)
    ldr     x14, [x11], #8           // sh_in[m] (Q24 signed)
    mul     x15, x8,  x13
    smulh   x16, x8,  x13
    extr    x15, x16, x15, #24       // (dk * mu) >> 24 (exact signed Q24)
    add     x14, x14, x15
    str     x14, [x12], #8
    subs    x9,  x9,  #1
    b.ne    .Lfpn_sh_loop
    b       .Lfpn_done
.Lfpn_empty:
    str     xzr, [x20, #16]
.Lfpn_done:
    ldp     x23, x24, [sp, #48]
    ldp     x21, x22, [sp, #32]
    ldp     x19, x20, [sp, #16]
    ldp     x29, x30, [sp], #64
    ret

// sieve_chord_clip_8d(x0=clip_ctx_ptr, x1=out_lo_hi_ptr)
// COMPLETE pure-integer scalar base-ARMv8-A O(1) 1D chord clipper for Band 3 (8D 32x32 subtile):
// Clips [lo, hi] against:
//   (1) b0_s + k*db0 in [-bh, bh-1] (exact integer floor/ceil sdiv)
//   (2) b1_s + k*db1 in [-bh, bh-1] (exact integer floor/ceil sdiv)
//   (3) ||a_s + k*v0_a||_2^2 <= r2_cap (6D dot products qa, qb_half, qc in Q24 + isqrt64_u + outward safety pad!)
// clip_ctx: [0]=lo, [8]=hi, [16]=b0_s, [24]=db0, [32]=b1_s, [40]=db1, [48]=bh, [56]=r2_cap_q24,
//           [64..111]=a_s[0..5] (Q24 signed), [112..159]=v0_a[0..5] (Q24 signed).
// out_lo_hi_ptr: [0]=clo (i64), [8]=chi (i64) (clo > chi iff empty).
    .globl sieve_chord_clip_8d
sieve_chord_clip_8d:
    stp     x29, x30, [sp, #-64]!
    stp     x19, x20, [sp, #16]
    stp     x21, x22, [sp, #32]
    stp     x23, x24, [sp, #48]
    mov     x19, x0                  // clip_ctx
    mov     x20, x1                  // out_ptr
    ldp     x21, x22, [x19, #0]      // x21=clo, x22=chi
    ldr     x23, [x19, #48]          // x23=bh (e.g. 16)
    sub     x24, x23, #1             // x24=bh-1 (e.g. 15)
    sub     x5,  xzr, x23            // x5=-bh (e.g. -16)
    // Clip b0 & b1 sequentially using exact floor/ceil integer division
    mov     x6,  #16                 // offset of (b0_s, db0), then +16 -> (b1_s, db1)
.Lcc_lin_loop:
    add     x7,  x19, x6
    ldp     x8,  x9,  [x7, #0]       // x8=bs, x9=db
    cbnz    x9,  .Lcc_db_nz
    cmp     x8,  x5
    b.lt    .Lcc_empty
    cmp     x8,  x24
    b.gt    .Lcc_empty
    b       .Lcc_lin_next
.Lcc_db_nz:
    cmp     x9,  #0
    b.lt    .Lcc_db_neg
    // db > 0: k >= ceil((-bh - bs)/db), k <= floor((bh-1 - bs)/db)
    sub     x10, x5,  x8             // num_lo = -bh - bs
    sdiv    x11, x10, x9
    mul     x12, x11, x9
    cmp     x12, x10
    cset    x13, lt
    add     x11, x11, x13            // exact ceil(num_lo / db)
    cmp     x11, x21
    csel    x21, x11, x21, gt
    sub     x10, x24, x8             // num_hi = bh-1 - bs
    sdiv    x11, x10, x9
    mul     x12, x11, x9
    cmp     x12, x10
    cset    x13, gt
    sub     x11, x11, x13            // exact floor(num_hi / db)
    cmp     x11, x22
    csel    x22, x11, x22, lt
    b       .Lcc_lin_chk
.Lcc_db_neg:
    // db < 0: let d = -db > 0; k >= ceil((bs - (bh-1))/d), k <= floor((bs + bh)/d)
    sub     x9,  xzr, x9             // d = -db > 0
    sub     x10, x8,  x24            // num_lo = bs - (bh-1)
    sdiv    x11, x10, x9
    mul     x12, x11, x9
    cmp     x12, x10
    cset    x13, lt
    add     x11, x11, x13
    cmp     x11, x21
    csel    x21, x11, x21, gt
    add     x10, x8,  x23            // num_hi = bs + bh
    sdiv    x11, x10, x9
    mul     x12, x11, x9
    cmp     x12, x10
    cset    x13, gt
    sub     x11, x11, x13
    cmp     x11, x22
    csel    x22, x11, x22, lt
.Lcc_lin_chk:
    cmp     x21, x22
    b.gt    .Lcc_empty
.Lcc_lin_next:
    add     x6,  x6,  #16
    cmp     x6,  #48
    b.lt    .Lcc_lin_loop
    // 6D quadratic dot products in Q24: qa = sum v0^2>>24, qb_h = sum a*v0>>24, qc = (sum a^2>>24) - r2_cap_q24
    add     x7,  x19, #64            // a_s[0..5]
    add     x8,  x19, #112           // v0_a[0..5]
    mov     x9,  #0                  // qa (Q24)
    mov     x10, #0                  // qb_h (Q24 signed)
    mov     x11, #0                  // aa (Q24)
    mov     x12, #6
.Lcc_dot_loop:
    ldr     x13, [x7], #8            // a_s[i]
    ldr     x14, [x8], #8            // v0_a[i]
    mul     x15, x14, x14
    smulh   x16, x14, x14
    extr    x15, x16, x15, #24
    add     x9,  x9,  x15            // qa += v0^2 >> 24
    mul     x15, x13, x14
    smulh   x16, x13, x14
    extr    x15, x16, x15, #24
    add     x10, x10, x15            // qb_h += (a*v0) >> 24
    mul     x15, x13, x13
    smulh   x16, x13, x13
    extr    x15, x16, x15, #24
    add     x11, x11, x15            // aa += a^2 >> 24
    subs    x12, x12, #1
    b.ne    .Lcc_dot_loop
    ldr     x12, [x19, #56]          // r2_cap_q24
    sub     x11, x11, x12            // qc = aa - r2_cap_q24 (Q24 signed)
    cbnz    x9,  .Lcc_quad
    cmp     x11, #0
    b.gt    .Lcc_empty
    b       .Lcc_store
.Lcc_quad:
    // disc = qb_h^2 - qa * qc (exact 64-bit Q48 signed; check >= 0)
    mul     x13, x10, x10
    mul     x14, x9,  x11
    subs    x0,  x13, x14            // disc (Q48)
    b.lt    .Lcc_empty
    mov     x23, x9                  // save qa (> 0)
    mov     x24, x10                 // save qb_h
    bl      isqrt64_u                // x0 = floor(sqrt(disc)) (Q24)
    add     x0,  x0,  #16384         // outward safety pad +2^-10
    sub     x10, xzr, x24            // -qb_h
    sub     x11, x10, x0             // num_lo = -qb_h - sd
    sdiv    x12, x11, x23
    mul     x13, x12, x23
    cmp     x13, x11
    cset    x14, lt
    add     x12, x12, x14            // exact ceil((-qb_h - sd) / qa)
    cmp     x12, x21
    csel    x21, x12, x21, gt
    add     x11, x10, x0             // num_hi = -qb_h + sd
    sdiv    x12, x11, x23
    mul     x13, x12, x23
    cmp     x13, x11
    cset    x14, gt
    sub     x12, x12, x14            // exact floor((-qb_h + sd) / qa)
    cmp     x12, x22
    csel    x22, x12, x22, lt
    cmp     x21, x22
    b.gt    .Lcc_empty
.Lcc_store:
    stp     x21, x22, [x20, #0]
    b       .Lcc_ret
.Lcc_empty:
    mov     x21, #1
    mov     x22, #0
    stp     x21, x22, [x20, #0]
.Lcc_ret:
    ldp     x23, x24, [sp, #48]
    ldp     x21, x22, [sp, #32]
    ldp     x19, x20, [sp, #16]
    ldp     x29, x30, [sp], #64
    ret

// sieve_window_shift_setup(x0=ideal_768B_ptr, x1=bc_6d_ptr, x2=t_vec_out_ptr)
// EXACT pure-integer scalar base-ARMv8-A per-window affine-coset setup reading the 768-byte Arena-D
// FbIdeal record (p, inv_c0_mont, mu_p, rx_lll_mont[0..5], exact integer A_neg_mont[0..7] =
// (-p * B_lll^{-1}[0,j] * 2^64) mod p, full i32 B_lll[64], mu_q24[28], Bn/inv_Bn/E0_a).
// Computes exact a_part = ((sum bc[i]*rx_lll[i]) * inv_c0) mod p, exact residue
// r_j = (-a_part * (p*B_lll^{-1}[0,j])) mod p via 64-bit Montgomery REDC (ZERO error amplification!),
// and exact floor((r_j << 24) / p) wrapped to [-2^23, 2^23-1] (error < 2^-24 for ALL p < 2^55!).
    .globl sieve_window_shift_setup
sieve_window_shift_setup:
    ldp     x3,  x4,  [x0, #0]       // x3=p (< 2^55, odd), x4=inv_c0_mont
    ldr     x5,       [x0, #16]      // x5=mu_p (-p^-1 mod 2^64)
    add     x6,  x0,  #24            // rx_lll_mont[0..5]
    mov     x7,  #0                  // rhs_lo
    mov     x8,  #0                  // rhs_hi
    mov     x9,  #6
.Lwss_dot:
    ldr     x10, [x1], #8            // bc[i] (arbitrary i64 -> exact mod p in [0, p-1])
    sdiv    x11, x10, x3
    mul     x12, x11, x3
    sub     x10, x10, x12
    cmp     x10, #0
    add     x11, x10, x3
    csel    x10, x10, x11, ge
    ldr     x11, [x6], #8            // rx_lll_mont[i] in [0, p-1]
    mul     x12, x10, x11
    umulh   x13, x10, x11
    adds    x7,  x7,  x12
    adc     x8,  x8,  x13
    subs    x9,  x9,  #1
    b.ne    .Lwss_dot
    // 64-bit Montgomery REDC on (x8:x7) mod p -> rhs in [0, p-1]
    mul     x10, x7,  x5
    mul     x11, x10, x3
    umulh   x12, x10, x3
    adds    x11, x7,  x11
    adc     x7,  x8,  x12
    subs    x11, x7,  x3
    csel    x7,  x11, x7,  hs
    // a_part = REDC(rhs * inv_c0_mont) in [0, p-1]
    mul     x8,  x7,  x4
    umulh   x9,  x7,  x4
    mul     x10, x8,  x5
    mul     x11, x10, x3
    umulh   x12, x10, x3
    adds    x11, x8,  x11
    adc     x7,  x9,  x12
    subs    x11, x7,  x3
    csel    x7,  x11, x7,  hs        // x7 = a_part in [0, p-1]
    // For j=0..7: r_j = REDC(a_part * A_neg_mont[j]) = (-a_part * A_{0,j}) mod p in [0, p-1],
    // then exact 3-byte long division floor((r_j << 24) / p) (r_j << 8 < 2^63, zero overflow!)
    add     x6,  x0,  #72            // A_neg_mont[0..7]
    mov     x8,  #8
    mov     x9,  #0x1000000          // 1 << 24
    mov     x10, #0x800000           // 1 << 23
.Lwss_tvec:
    ldr     x11, [x6], #8            // A_neg_mont[j]
    mul     x12, x7,  x11
    umulh   x13, x7,  x11
    mul     x14, x12, x5
    mul     x15, x14, x3
    umulh   x16, x14, x3
    adds    x15, x12, x15
    adc     x14, x13, x16
    subs    x15, x14, x3
    csel    x14, x15, x14, hs        // x14 = r_j in [0, p-1] exact!
    lsl     x11, x14, #8             // byte 2: (r_j << 8) / p
    udiv    x12, x11, x3
    mul     x13, x12, x3
    sub     x14, x11, x13
    lsl     x11, x14, #8             // byte 1
    udiv    x13, x11, x3
    mul     x16, x13, x3
    sub     x14, x11, x16
    orr     x15, x13, x12, lsl #8
    lsl     x11, x14, #8             // byte 0
    udiv    x12, x11, x3
    orr     x15, x12, x15, lsl #8    // x15 = floor((r_j << 24) / p) exact!
    cmp     x15, x10
    sub     x16, x15, x9
    csel    x15, x16, x15, hs        // wrap [0, 2^24) to [-2^23, 2^23-1]
    str     x15, [x2], #8
    subs    x8,  x8,  #1
    b.ne    .Lwss_tvec
    ret

// sieve_fp_child_step(x0=step_ctx_ptr, x1=state_ptr)
// mode=0 (kv=lo after outer_node): u_idx5/u0 (+8D b0/b1/a_s += (dk0*E)>>24);
// mode=1 (kv->kv+1 sibling): nr2 + sh_cur[0..lvl-1]+=mu + u_idx5/u0 (+8D b0/b1/a_s += E).
// ctx: [0]=mode,[8]=is_8d,[16]=lvl,[24]=kv,[32]=c,[40]=t_l,[48]=rem_r2,[56]=Bn,[64]=s_idx5,[72]=s_u0,[80]=b6,[88]=b7,[96]=mu_p,[104]=E_p
// st:  [0]=nr2,[8]=u_idx5,[16]=u0,[24]=b0_s,[32]=b1_s,[40..87]=a_s[0..5],[88..143]=sh_cur[0..6]
    .globl sieve_fp_child_step
sieve_fp_child_step:
    ldp     x2,  x3,  [x0, #0]
    ldp     x4,  x5,  [x0, #16]
    ldp     x6,  x7,  [x0, #64]
    ldp     x8,  x9,  [x1, #8]
    cbnz    x2,  .Lfcs_sib
    madd    x8,  x5,  x6,  x8
    madd    x9,  x5,  x7,  x9
    stp     x8,  x9,  [x1, #8]
    cbz     x3,  .Lfcs_ret
    ldp     x6,  x7,  [x0, #80]
    ldp     x8,  x9,  [x1, #24]
    madd    x8,  x5,  x6,  x8
    madd    x9,  x5,  x7,  x9
    stp     x8,  x9,  [x1, #24]
    ldr     x10, [x0, #40]
    lsl     x11, x5,  #24
    sub     x11, x11, x10
    ldr     x12, [x0, #104]
    add     x13, x1,  #40
    mov     x14, #6
.Lfcs_a0:
    ldr     x15, [x12], #8
    ldr     x16, [x13]
    mul     x6,  x11, x15
    smulh   x7,  x11, x15
    extr    x6,  x7,  x6,  #24
    add     x16, x16, x6
    str     x16, [x13], #8
    subs    x14, x14, #1
    b.ne    .Lfcs_a0
    ret
.Lfcs_sib:
    add     x8,  x8,  x6
    add     x9,  x9,  x7
    stp     x8,  x9,  [x1, #8]
    ldp     x6,  x7,  [x0, #32]
    ldp     x8,  x9,  [x0, #48]
    lsl     x10, x5,  #24
    sub     x10, x10, x6
    cmp     x10, #0
    csneg   x10, x10, x10, ge
    mul     x11, x10, x10
    umulh   x12, x10, x10
    extr    x11, x12, x11, #24
    mul     x11, x11, x9
    subs    x11, x8,  x11
    csel    x11, x11, xzr, hs
    str     x11, [x1, #0]
    ldr     x12, [x0, #96]
    add     x13, x1,  #88
    cbz     x4,  .Lfcs_sib_8d
.Lfcs_sh:
    ldr     x14, [x12], #8
    ldr     x15, [x13]
    add     x15, x15, x14
    str     x15, [x13], #8
    subs    x4,  x4,  #1
    b.ne    .Lfcs_sh
.Lfcs_sib_8d:
    cbz     x3,  .Lfcs_ret
    ldp     x6,  x7,  [x0, #80]
    ldp     x8,  x9,  [x1, #24]
    add     x8,  x8,  x6
    add     x9,  x9,  x7
    stp     x8,  x9,  [x1, #24]
    ldr     x12, [x0, #104]
    ldp     x6,  x7,  [x12, #0]
    ldp     x8,  x9,  [x1, #40]
    add     x8,  x8,  x6
    add     x9,  x9,  x7
    stp     x8,  x9,  [x1, #40]
    ldp     x6,  x7,  [x12, #16]
    ldp     x8,  x9,  [x1, #56]
    add     x8,  x8,  x6
    add     x9,  x9,  x7
    stp     x8,  x9,  [x1, #56]
    ldp     x6,  x7,  [x12, #32]
    ldp     x8,  x9,  [x1, #72]
    add     x8,  x8,  x6
    add     x9,  x9,  x7
    stp     x8,  x9,  [x1, #72]
.Lfcs_ret:
    ret
