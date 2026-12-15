// Pure base ARMv8-A (-march=armv8-a -mgeneral-regs-only) BN254 G_T Pure-Additive Pollard-rho kernels.
// Zero SIMD/NEON, zero FEAT_LSE/FEAT_LS64, zero x18 platform register usage.
//
// Kernels:
//   - fp_mul_unred         : 4x64 * 4x64 -> 8x64 unreduced product (64 Ir)
//   - fp_mont_red_8        : 8x64 -> 4x64 canonical BN254 Montgomery REDC (87 Ir)
//   - fp_mont_red_signed9  : 9x64 signed -> 4x64 canonical BN254 Montgomery REDC (123 Ir)
//   - fp12_mul_kara_pre    : Pre-expanded lazy 2-3-2 Karatsuba F_p12 mul (54 F_p muls, 12 REDCs, 9687 Ir)
//   - gt_add_trail_run     : Complete pure-additive Teske 64-offset DP trail loop
//                            (256b salted 128b SplitMix/ARX on c_{0,0} Montgomery limbs,
//                             88b DP check, 128b trail_len <= L_cap, M_j mul, (a+c_j, b+d_j) mod r)
//
// Pinned callee-saved registers throughout gt_add_trail_run and helpers:
//   x19..x22 : BN254 field modulus p[0..3] (little-endian 4x64 limbs, p < 2^254)
//   x23      : p_inv = -p^(-1) mod 2^64
//   x24      : const_ctx pointer:
//                [0..31]    p[0..3]
//                [32..39]   p_inv
//                [40..47]   mu64 = floor(2^314 / p)
//                [48..87]   128*p (5 limbs)
//                [96..127]  r[0..3] (subgroup order)
//                [128..159] salt[0..3] (fresh per-instance 256-bit XOR salt)
//                [160..167] MIX_C1 = 0xbf58476d1ce4e5b9
//                [168..175] MIX_C2 = 0x94d049bb133111eb
//                [176..183] M_table_ptr (64 pre-expanded entries x 1728 B)
//                [184..191] cd_table_ptr (64 scalar pairs (c_j, d_j) x 64 B)
//   x25      : state pointer (464B: R[0..11] 384B, a 32B, b 32B, trail_len 16B;
//                             outer host accumulates 192-bit total_steps across trails)

    .text
    .align 4

// ============================================================================
// 1. fp_mul_unred: 4x64 * 4x64 -> 8x64 unreduced product (64 Ir)
// ============================================================================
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

// ============================================================================
// 2. fp_mont_red_8: 8x64 -> 4x64 canonical BN254 Montgomery reduction (87 Ir)
// ============================================================================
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

// ============================================================================
// 3. fp_mont_red_signed9: 9-limb signed accumulator (|hi| < 128*p) -> [0, p) (123 Ir)
// ============================================================================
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

// ============================================================================
// 4. Compact 4-limb F_p & 9-limb signed accumulator helpers
// ============================================================================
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

// ============================================================================
// 5. Pre-Expanded Lazy 2-3-2 Karatsuba F_p12 Mul (54 F_p muls, 12 REDCs, 9687 Ir)
// ============================================================================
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

// ============================================================================
// 6. Scalar mod r update & Complete Pure-Additive Teske 64-Offset Trail Loop
// ============================================================================
fr_add_mod:
    ldp     x4,  x5,  [x0, #0]
    ldp     x6,  x7,  [x0, #16]
    ldp     x8,  x9,  [x1, #0]
    ldp     x10, x11, [x1, #16]
    adds    x4,  x4,  x8
    adcs    x5,  x5,  x9
    adcs    x6,  x6,  x10
    adc     x7,  x7,  x11
    ldp     x8,  x9,  [x24, #96]
    ldp     x10, x11, [x24, #112]
    subs    x12, x4,  x8
    sbcs    x13, x5,  x9
    sbcs    x14, x6,  x10
    sbcs    x15, x7,  x11
    csel    x4,  x12, x4,  hs
    csel    x5,  x13, x5,  hs
    csel    x6,  x14, x6,  hs
    csel    x7,  x15, x7,  hs
    stp     x4,  x5,  [x0, #0]
    stp     x6,  x7,  [x0, #16]
    ret

// gt_add_trail_run: Pure-additive Teske 64-offset DP Pollard-rho trail loop (u = 1 always).
//   In:  x0 = state ptr (464B: R[384], a[32], b[32], trail_len[16])
//        x1 = const_ctx ptr
//        x2 = trail_limit_lo (min(L_cap, T_cap - total_steps) low 64 bits; <= L_cap = 20*2^88 < 2^93)
//        x3 = trail_limit_hi (high 64 bits; outer host tracks 192-bit total_steps up to T_cap ~ 2^129.1)
//   Out: x0 = 0 (trail_limit reached), 1 (88-bit DP hit)
    .globl gt_add_trail_run
gt_add_trail_run:
    stp     x29, x30, [sp, #-80]!
    stp     x19, x20, [sp, #16]
    stp     x21, x22, [sp, #32]
    stp     x23, x24, [sp, #48]
    stp     x25, x26, [sp, #64]
    stp     x27, x28, [sp, #-16]!

    mov     x25, x0             // state
    mov     x24, x1             // const_ctx
    mov     x27, x2             // trail_limit_lo
    mov     x28, x3             // trail_limit_hi
    ldp     x19, x20, [x24, #0] // p[0..1]
    ldp     x21, x22, [x24, #16]// p[2..3]
    ldr     x23,      [x24, #32]// p_inv

.Ltrail_loop:
    // 1. Fold all 4 Montgomery limbs of c_{0,0} with 256-bit salt + bijective 128-bit ARX mixer
    ldp     x0,  x1,  [x25, #0]
    ldp     x2,  x3,  [x25, #16]
    ldp     x4,  x5,  [x24, #128]
    ldp     x6,  x7,  [x24, #144]
    eor     x0,  x0,  x4
    eor     x1,  x1,  x5
    eor     x2,  x2,  x6
    eor     x3,  x3,  x7
    eor     x0,  x0,  x2
    eor     x1,  x1,  x3
    ldp     x4,  x5,  [x24, #160]
    eor     x0,  x0,  x0, lsr #30
    eor     x1,  x1,  x1, lsr #30
    mul     x0,  x0,  x4
    mul     x1,  x1,  x5
    eor     x0,  x0,  x1
    eor     x1,  x1,  x0, lsr #27
    eor     x0,  x0,  x0, lsr #27
    eor     x1,  x1,  x1, lsr #31
    mul     x0,  x0,  x5
    mul     x1,  x1,  x4
    eor     x0,  x0,  x0, lsr #31
    eor     x1,  x1,  x1, lsr #31

    // 2. Test 88-bit DP predicate: h0 == 0 && (h1 & 0xffffff) == 0
    ubfx    x2,  x1,  #0,  #24
    orr     x2,  x0,  x2
    cbz     x2,  .Ltrail_dp_hit

    // 3. Check 128-bit trail_len < (x27, x28) & increment 128-bit trail_len
    ldp     x0,  x2,  [x25, #448]
    subs    xzr, x0,  x27
    sbcs    xzr, x2,  x28
    b.hs    .Ltrail_cap_hit
    adds    x0,  x0,  #1
    adc     x2,  x2,  xzr
    stp     x0,  x2,  [x25, #448]

    // 4. Disjoint 6-bit multiplier index j = (h1 >> 24) & 63 (zero bit overlap with 88b DP)
    ubfx    x26, x1,  #24, #6

    // 5. Multiply R <- R * M_j in-place (M_ptr = M_table_ptr + j * 1728)
    ldr     x2,  [x24, #176]
    mov     x3,  #1728
    madd    x0,  x26, x3,  x2
    bl      fp12_mul_kara_pre

    // 6. Pure-additive scalar update: a <- (a + c_j) mod r, b <- (b + d_j) mod r
    ldr     x2,  [x24, #184]
    add     x1,  x2,  x26, lsl #6
    add     x0,  x25, #384
    bl      fr_add_mod
    ldr     x2,  [x24, #184]
    add     x1,  x2,  x26, lsl #6
    add     x1,  x1,  #32
    add     x0,  x25, #416
    bl      fr_add_mod
    b       .Ltrail_loop

.Ltrail_cap_hit:
    mov     x0,  #0
    b       .Ltrail_epilogue
.Ltrail_dp_hit:
    mov     x0,  #1
.Ltrail_epilogue:
    ldp     x27, x28, [sp], #16
    ldp     x25, x26, [sp, #64]
    ldp     x23, x24, [sp, #48]
    ldp     x21, x22, [sp, #32]
    ldp     x19, x20, [sp, #16]
    ldp     x29, x30, [sp], #80
    ret
