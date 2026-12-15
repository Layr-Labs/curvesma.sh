// Pure base ARMv8-A (-march=armv8-a -mgeneral-regs-only) BN254 G_T Pollard-rho kernels.
// Zero SIMD/NEON, zero FEAT_LSE/FEAT_LS64, zero x18 platform register usage.
//
// Kernels:
//   - fp_mul_unred         : 4x64 * 4x64 -> 8x64 unreduced product (64 Ir)
//   - fp_mont_red_8        : 8x64 -> 4x64 canonical BN254 Montgomery REDC (87 Ir)
//   - fp_mont_red_signed9  : 9x64 signed -> 4x64 canonical BN254 Montgomery REDC (123 Ir)
//   - gt_sq_gs             : Granger-Scott cyclotomic squaring (18 F_p muls, 12 REDCs)
//   - fp12_mul_kara_pre    : Pre-expanded lazy 2-3-2 Karatsuba F_p12 mul (54 F_p muls, 12 REDCs)
//   - extract_z12_phase    : Exact Montgomery Z_12 phase extractor e(R) in {0..11}
//   - gt_rho_trail_run     : Complete inner loop (salted 128b hash on a0_mont, 88b DP test,
//                            L_cap check, GS squaring, (a,b) mod r, 50/50 branch, phase, F_p12 mul)
//
// Pinned callee-saved registers throughout gt_rho_trail_run and helpers:
//   x19..x22 : BN254 field modulus p[0..3] (little-endian 4x64 limbs, p < 2^254)
//   x23      : p_inv = -p^(-1) mod 2^64
//   x24      : const_ctx pointer
//   x25      : state pointer (R[0..11] 384B, a 32B, b 32B, trail_len 16B, total_steps 16B)

    .text
    .align 4

// ============================================================================
// 1. fp_mul_unred: 4x64 * 4x64 -> 8x64 unreduced product (64 Ir)
//    In:  x0..x3 = a[0..3], x4..x7 = b[0..3]
//    Out: x8..x15 = a * b (8 limbs)
//    Clobbers: x16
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
//    In:  x8..x15 = T (0 <= T < 2^256 * p), x19..x22 = p, x23 = p_inv
//    Out: x0..x3 = T * 2^(-256) mod p in [0, p)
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
// 3. fp_mont_red_signed9: 9-limb signed accumulator (|hi| < 128*p) -> [0, p)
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

// fp_mont_red_hi1: fast path for signed 9-limb with hi in [-p, p) (97 Ir total)
fp_mont_red_hi1:
    // If x16 != 0 (negative, x16 == -1), add p to x12..x15; else leave x12..x15 unchanged!
    cmp     x16, #0
    csel    x0,  x19, xzr, ne
    csel    x1,  x20, xzr, ne
    csel    x2,  x21, xzr, ne
    csel    x3,  x22, xzr, ne
    adds    x12, x12, x0
    adcs    x13, x13, x1
    adcs    x14, x14, x2
    adc     x15, x15, x3
    // Now hi in [0, p) strictly -> tail-branch straight to fp_mont_red_8!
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

fp_sub_mod:
    subs    x0,  x0,  x4
    sbcs    x1,  x1,  x5
    sbcs    x2,  x2,  x6
    sbcs    x3,  x3,  x7
    csel    x4,  x19, xzr, lo
    csel    x5,  x20, xzr, lo
    csel    x6,  x21, xzr, lo
    csel    x7,  x22, xzr, lo
    adds    x0,  x0,  x4
    adcs    x1,  x1,  x5
    adcs    x2,  x2,  x6
    adc     x3,  x3,  x7
    ret

// acc9_add_red: x8..x16 = [x0] + [x1], tail-calls fp_mont_red_signed9 -> x0..x3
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

// acc9_sub2_red: x8..x16 = [x0] - [x1] - [x2], tail-calls fp_mont_red_signed9 (or _hi1)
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

// acc9_sub2_red_hi1: same as above when result guaranteed hi in [-p, p) (used in GS A1!)
acc9_sub2_red_hi1:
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
    b       fp_mont_red_hi1

// acc9_sub2_mem: [x0] = [x1] - [x2] - [x3] (72B single 9-limb coord, in-register!)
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

// acc9_add_mem: [x0] = [x1] + [x2] (72B)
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

// acc9_mul_xi: [x0] (144B F_p2) = (9+u) * [x1] (144B F_p2)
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
// 5. Optimized Granger-Scott Cyclotomic Squaring (18 F_p muls, 12 REDCs)
// ============================================================================
// fp2_sq_unred: [x1] (144B) = ([x0] 64B)^2 unreduced (inlined add/sub, 1 load of a!)
fp2_sq_unred:
    stp     x29, x30, [sp, #-32]!
    stp     x26, x27, [sp, #16]
    mov     x26, x0
    mov     x27, x1

    // Load a0 -> x0..x3, a1 -> x4..x7; compute im = 2*(a0*a1) FIRST!
    ldp     x0,  x1,  [x26, #0]
    ldp     x2,  x3,  [x26, #16]
    ldp     x4,  x5,  [x26, #32]
    ldp     x6,  x7,  [x26, #48]
    bl      fp_mul_unred
    adds    x8,  x8,  x8
    adcs    x9,  x9,  x9
    adcs    x10, x10, x10
    adcs    x11, x11, x11
    adcs    x12, x12, x12
    adcs    x13, x13, x13
    adcs    x14, x14, x14
    adcs    x15, x15, x15
    adc     x16, xzr, xzr
    stp     x8,  x9,  [x27, #72]
    stp     x10, x11, [x27, #88]
    stp     x12, x13, [x27, #104]
    stp     x14, x15, [x27, #120]
    str     x16,      [x27, #136]

    // a0 STILL in x0..x3, a1 STILL in x4..x7 (fp_mul_unred never clobbers x0..x7!)
    // Compute s = (a0 + a1) mod p -> x8..x11, d = (a0 - a1) mod p -> x0..x3 (ZERO stack!)
    adds    x8,  x0,  x4
    adcs    x9,  x1,  x5
    adcs    x10, x2,  x6
    adc     x11, x3,  x7
    subs    x12, x8,  x19
    sbcs    x13, x9,  x20
    sbcs    x14, x10, x21
    sbcs    x15, x11, x22
    csel    x8,  x12, x8,  hs
    csel    x9,  x13, x9,  hs
    csel    x10, x14, x10, hs
    csel    x11, x15, x11, hs

    subs    x0,  x0,  x4
    sbcs    x1,  x1,  x5
    sbcs    x2,  x2,  x6
    sbcs    x3,  x3,  x7
    csel    x12, x19, xzr, lo
    csel    x13, x20, xzr, lo
    csel    x14, x21, xzr, lo
    csel    x15, x22, xzr, lo
    adds    x0,  x0,  x12
    adcs    x1,  x1,  x13
    adcs    x2,  x2,  x14
    adc     x3,  x3,  x15

    mov     x4,  x8
    mov     x5,  x9
    mov     x6,  x10
    mov     x7,  x11
    bl      fp_mul_unred
    stp     x8,  x9,  [x27, #0]
    stp     x10, x11, [x27, #16]
    stp     x12, x13, [x27, #32]
    stp     x14, x15, [x27, #48]
    str     xzr,      [x27, #64]

    ldp     x26, x27, [sp, #16]
    ldp     x29, x30, [sp], #32
    ret

// fp4_sq_red: (a=[x0], b=[x1]) -> (A0=[x2], A1=[x3]) (6 F_p muls, 4 REDCs)
fp4_sq_red:
    stp     x29, x30, [sp, #-48]!
    stp     x26, x27, [sp, #16]
    stp     x28, x19, [sp, #32]
    mov     x26, x0
    mov     x27, x1
    sub     sp,  sp,  #656
    stp     x2,  x3,  [sp, #0]

    // a2 = a^2, b2 = b^2
    mov     x0,  x26
    add     x1,  sp,  #80
    bl      fp2_sq_unred
    mov     x0,  x27
    add     x1,  sp,  #224
    bl      fp2_sq_unred

    // ab = a + b mod p -> [sp+16..79]
    ldp     x0,  x1,  [x26, #0]
    ldp     x2,  x3,  [x26, #16]
    ldp     x4,  x5,  [x27, #0]
    ldp     x6,  x7,  [x27, #16]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #16]
    stp     x2,  x3,  [sp, #32]
    ldp     x0,  x1,  [x26, #32]
    ldp     x2,  x3,  [x26, #48]
    ldp     x4,  x5,  [x27, #32]
    ldp     x6,  x7,  [x27, #48]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #48]
    stp     x2,  x3,  [sp, #64]

    // ab2 = (a+b)^2
    add     x0,  sp,  #16
    add     x1,  sp,  #368
    bl      fp2_sq_unred

    // tmp = xi * b2 -> [sp+512..655]
    add     x0,  sp,  #512
    add     x1,  sp,  #224
    bl      acc9_mul_xi

    // A0 = reduce(a2 + tmp) directly via acc9_add_red!
    ldr     x28, [sp, #0]
    add     x0,  sp,  #80
    add     x1,  sp,  #512
    bl      acc9_add_red
    stp     x0,  x1,  [x28, #0]
    stp     x2,  x3,  [x28, #16]
    add     x0,  sp,  #152
    add     x1,  sp,  #584
    bl      acc9_add_red
    stp     x0,  x1,  [x28, #32]
    stp     x2,  x3,  [x28, #48]

    // A1 = reduce(ab2 - a2 - b2) directly via acc9_sub2_red_hi1 (|hi| < p)!
    ldr     x28, [sp, #8]
    add     x0,  sp,  #368
    add     x1,  sp,  #80
    add     x2,  sp,  #224
    bl      acc9_sub2_red_hi1
    stp     x0,  x1,  [x28, #0]
    stp     x2,  x3,  [x28, #16]
    add     x0,  sp,  #440
    add     x1,  sp,  #152
    add     x2,  sp,  #296
    bl      acc9_sub2_red_hi1
    stp     x0,  x1,  [x28, #32]
    stp     x2,  x3,  [x28, #48]

    add     sp,  sp,  #656
    ldp     x28, x19, [sp, #32]
    ldp     x26, x27, [sp, #16]
    ldp     x29, x30, [sp], #48
    ret

// fp_3x_sub_2y_fast: [x0] = (3*[x1] - 2*[x0]) mod p (55 Ir, leaf, ZERO stack!)
fp_3x_sub_2y_fast:
    ldp     x4,  x5,  [x1, #0]
    ldp     x6,  x7,  [x1, #16]
    // 2*x mod p -> x8..x11
    adds    x8,  x4,  x4
    adcs    x9,  x5,  x5
    adcs    x10, x6,  x6
    adc     x11, x7,  x7
    subs    x12, x8,  x19
    sbcs    x13, x9,  x20
    sbcs    x14, x10, x21
    sbcs    x15, x11, x22
    csel    x8,  x12, x8,  hs
    csel    x9,  x13, x9,  hs
    csel    x10, x14, x10, hs
    csel    x11, x15, x11, hs
    // 3*x mod p -> x8..x11
    adds    x8,  x8,  x4
    adcs    x9,  x9,  x5
    adcs    x10, x10, x6
    adc     x11, x11, x7
    subs    x12, x8,  x19
    sbcs    x13, x9,  x20
    sbcs    x14, x10, x21
    sbcs    x15, x11, x22
    csel    x8,  x12, x8,  hs
    csel    x9,  x13, x9,  hs
    csel    x10, x14, x10, hs
    csel    x11, x15, x11, hs
    // 2*y mod p -> x4..x7
    ldp     x4,  x5,  [x0, #0]
    ldp     x6,  x7,  [x0, #16]
    adds    x4,  x4,  x4
    adcs    x5,  x5,  x5
    adcs    x6,  x6,  x6
    adc     x7,  x7,  x7
    subs    x12, x4,  x19
    sbcs    x13, x5,  x20
    sbcs    x14, x6,  x21
    sbcs    x15, x7,  x22
    csel    x4,  x12, x4,  hs
    csel    x5,  x13, x5,  hs
    csel    x6,  x14, x6,  hs
    csel    x7,  x15, x7,  hs
    // 3*x - 2*y mod p -> store [x0]
    subs    x8,  x8,  x4
    sbcs    x9,  x9,  x5
    sbcs    x10, x10, x6
    sbcs    x11, x11, x7
    csel    x12, x19, xzr, lo
    csel    x13, x20, xzr, lo
    csel    x14, x21, xzr, lo
    csel    x15, x22, xzr, lo
    adds    x8,  x8,  x12
    adcs    x9,  x9,  x13
    adcs    x10, x10, x14
    adc     x11, x11, x15
    stp     x8,  x9,  [x0, #0]
    stp     x10, x11, [x0, #16]
    ret

// fp_3x_add_2y_fast: [x0] = (3*[x1] + 2*[x0]) mod p (55 Ir, leaf, ZERO stack!)
fp_3x_add_2y_fast:
    ldp     x4,  x5,  [x1, #0]
    ldp     x6,  x7,  [x1, #16]
    adds    x8,  x4,  x4
    adcs    x9,  x5,  x5
    adcs    x10, x6,  x6
    adc     x11, x7,  x7
    subs    x12, x8,  x19
    sbcs    x13, x9,  x20
    sbcs    x14, x10, x21
    sbcs    x15, x11, x22
    csel    x8,  x12, x8,  hs
    csel    x9,  x13, x9,  hs
    csel    x10, x14, x10, hs
    csel    x11, x15, x11, hs
    adds    x8,  x8,  x4
    adcs    x9,  x9,  x5
    adcs    x10, x10, x6
    adc     x11, x11, x7
    subs    x12, x8,  x19
    sbcs    x13, x9,  x20
    sbcs    x14, x10, x21
    sbcs    x15, x11, x22
    csel    x8,  x12, x8,  hs
    csel    x9,  x13, x9,  hs
    csel    x10, x14, x10, hs
    csel    x11, x15, x11, hs
    ldp     x4,  x5,  [x0, #0]
    ldp     x6,  x7,  [x0, #16]
    adds    x4,  x4,  x4
    adcs    x5,  x5,  x5
    adcs    x6,  x6,  x6
    adc     x7,  x7,  x7
    subs    x12, x4,  x19
    sbcs    x13, x5,  x20
    sbcs    x14, x6,  x21
    sbcs    x15, x7,  x22
    csel    x4,  x12, x4,  hs
    csel    x5,  x13, x5,  hs
    csel    x6,  x14, x6,  hs
    csel    x7,  x15, x7,  hs
    adds    x8,  x8,  x4
    adcs    x9,  x9,  x5
    adcs    x10, x10, x6
    adc     x11, x11, x7
    subs    x12, x8,  x19
    sbcs    x13, x9,  x20
    sbcs    x14, x10, x21
    sbcs    x15, x11, x22
    csel    x8,  x12, x8,  hs
    csel    x9,  x13, x9,  hs
    csel    x10, x14, x10, hs
    csel    x11, x15, x11, hs
    stp     x8,  x9,  [x0, #0]
    stp     x10, x11, [x0, #16]
    ret

    .globl gt_sq_gs
gt_sq_gs:
    stp     x29, x30, [sp, #-16]!
    sub     sp,  sp,  #448

    add     x0,  x25, #0
    add     x1,  x25, #256
    add     x2,  sp,  #0
    add     x3,  sp,  #64
    bl      fp4_sq_red

    add     x0,  x25, #192
    add     x1,  x25, #128
    add     x2,  sp,  #128
    add     x3,  sp,  #192
    bl      fp4_sq_red

    add     x0,  x25, #64
    add     x1,  x25, #320
    add     x2,  sp,  #256
    add     x3,  sp,  #320
    bl      fp4_sq_red

    // xiC1 = (9+u) * C1 mod p -> [sp+384..447]
    ldp     x0,  x1,  [sp, #320]
    ldp     x2,  x3,  [sp, #336]
    mov     x4,  x0
    mov     x5,  x1
    mov     x6,  x2
    mov     x7,  x3
    bl      fp_add_mod
    mov     x4,  x0
    mov     x5,  x1
    mov     x6,  x2
    mov     x7,  x3
    bl      fp_add_mod
    mov     x4,  x0
    mov     x5,  x1
    mov     x6,  x2
    mov     x7,  x3
    bl      fp_add_mod
    ldp     x4,  x5,  [sp, #320]
    ldp     x6,  x7,  [sp, #336]
    bl      fp_add_mod
    ldp     x4,  x5,  [sp, #352]
    ldp     x6,  x7,  [sp, #368]
    bl      fp_sub_mod
    stp     x0,  x1,  [sp, #384]
    stp     x2,  x3,  [sp, #400]

    ldp     x0,  x1,  [sp, #352]
    ldp     x2,  x3,  [sp, #368]
    mov     x4,  x0
    mov     x5,  x1
    mov     x6,  x2
    mov     x7,  x3
    bl      fp_add_mod
    mov     x4,  x0
    mov     x5,  x1
    mov     x6,  x2
    mov     x7,  x3
    bl      fp_add_mod
    mov     x4,  x0
    mov     x5,  x1
    mov     x6,  x2
    mov     x7,  x3
    bl      fp_add_mod
    ldp     x4,  x5,  [sp, #352]
    ldp     x6,  x7,  [sp, #368]
    bl      fp_add_mod
    ldp     x4,  x5,  [sp, #320]
    ldp     x6,  x7,  [sp, #336]
    bl      fp_add_mod
    stp     x0,  x1,  [sp, #416]
    stp     x2,  x3,  [sp, #432]

    add     x0,  x25, #0
    add     x1,  sp,  #0
    bl      fp_3x_sub_2y_fast
    add     x0,  x25, #32
    add     x1,  sp,  #32
    bl      fp_3x_sub_2y_fast
    add     x0,  x25, #64
    add     x1,  sp,  #128
    bl      fp_3x_sub_2y_fast
    add     x0,  x25, #96
    add     x1,  sp,  #160
    bl      fp_3x_sub_2y_fast
    add     x0,  x25, #128
    add     x1,  sp,  #256
    bl      fp_3x_sub_2y_fast
    add     x0,  x25, #160
    add     x1,  sp,  #288
    bl      fp_3x_sub_2y_fast
    add     x0,  x25, #192
    add     x1,  sp,  #384
    bl      fp_3x_add_2y_fast
    add     x0,  x25, #224
    add     x1,  sp,  #416
    bl      fp_3x_add_2y_fast
    add     x0,  x25, #256
    add     x1,  sp,  #64
    bl      fp_3x_add_2y_fast
    add     x0,  x25, #288
    add     x1,  sp,  #96
    bl      fp_3x_add_2y_fast
    add     x0,  x25, #320
    add     x1,  sp,  #192
    bl      fp_3x_add_2y_fast
    add     x0,  x25, #352
    add     x1,  sp,  #224
    bl      fp_3x_add_2y_fast

    add     sp,  sp,  #448
    ldp     x29, x30, [sp], #16
    ret

// ============================================================================
// 6. Optimized Pre-Expanded Lazy 2-3-2 Karatsuba F_p12 Mul (54 F_p muls, 12 REDCs)
//    M_entry layout: 1728B = 3 F_p6 blocks x 6 F_p2 Karatsuba slots x 96B
//    Block slots: [b0, b1, b2, b0+b1, b0+b2, b1+b2], each 96B = (re, im, re+im)
// ============================================================================
// fp2_mul_unred_pre: [x2] (144B) = [x0] (64B) * [x1] (96B precomp)
// Fully fused in-register m0-m1 and m2-(m0+m1) (288 Ir)!
fp2_mul_unred_pre:
    stp     x29, x30, [sp, #-48]!
    stp     x26, x27, [sp, #16]
    stp     x28, x19, [sp, #32]
    mov     x26, x0
    mov     x27, x1
    mov     x28, x2
    sub     sp,  sp,  #80       // [sp+0..71] holds m0, then s01 = m0 + m1

    // 1. m0 = a0 * b0 -> store [sp+0..63]
    ldp     x0,  x1,  [x26, #0]
    ldp     x2,  x3,  [x26, #16]
    ldp     x4,  x5,  [x27, #0]
    ldp     x6,  x7,  [x27, #16]
    bl      fp_mul_unred
    stp     x8,  x9,  [sp, #0]
    stp     x10, x11, [sp, #16]
    stp     x12, x13, [sp, #32]
    stp     x14, x15, [sp, #48]

    // 2. m1 = a1 * b1 -> x8..x15
    ldp     x0,  x1,  [x26, #32]
    ldp     x2,  x3,  [x26, #48]
    ldp     x4,  x5,  [x27, #32]
    ldp     x6,  x7,  [x27, #48]
    bl      fp_mul_unred

    // 3. Fused re = m0 - m1 -> [x28+0..71] AND s01 = m0 + m1 -> [sp+0..71]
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

    // Now s01 = m0 + m1 (m0 still in x0..x3, x4..x7; m1 still in x8..x15!)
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

    // 4. a01 = (a0 + a1) mod p (inlined!), m2 = a01 * b01 -> x8..x15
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

    // 5. im = m2 - s01 directly -> [x28+72..143]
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

// fp6_mul_kara_unred: [x2] (432B) = A ([x0] 192B) * B_blk ([x1] 576B = 6x96B)
fp6_mul_kara_unred:
    stp     x29, x30, [sp, #-48]!
    stp     x26, x27, [sp, #16]
    stp     x28, x19, [sp, #32]
    mov     x26, x0
    mov     x27, x1
    mov     x28, x2
    // Workspace (1216B):
    //   [sp+0..63]    : a_sum (64B)
    //   [sp+64..207]  : v0 (144B)
    //   [sp+208..351] : v1 (144B)
    //   [sp+352..495] : v2 (144B)
    //   [sp+496..639] : v01 (144B)
    //   [sp+640..783] : v02 (144B)
    //   [sp+784..927] : v12 (144B)
    //   [sp+928..1071]: tmp1 (144B)
    //   [sp+1072..1215]: tmp2 (144B)
    sub     sp,  sp,  #1216

    // v0 = a0 * b0, v1 = a1 * b1, v2 = a2 * b2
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

    // v01 = (a0+a1) * b01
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

    // v02 = (a0+a2) * b02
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

    // v12 = (a1+a2) * b12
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

    // out0 = v0 + xi*(v12 - v1 - v2)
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

    // out1 = (v01 - v0 - v1) + xi*v2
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

    // out2 = (v02 - v0 - v2) + v1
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

// fp12_mul_kara_pre: in-place R ([x25+0..383]) = R * M_entry ([x0] 1728B)
    .globl fp12_mul_kara_pre
fp12_mul_kara_pre:
    stp     x29, x30, [sp, #-48]!
    stp     x26, x27, [sp, #16]
    stp     x28, x19, [sp, #32]
    mov     x26, x0
    // Workspace (1632B): V0(0), V1(432), V01(864), R01(1296, 192B), xiV12(1488, 144B)
    sub     sp,  sp,  #1632

    // V0 = R0 * M0
    add     x0,  x25, #0
    add     x1,  x26, #0
    add     x2,  sp,  #0
    bl      fp6_mul_kara_unred

    // V1 = R1 * M1
    add     x0,  x25, #192
    add     x1,  x26, #576
    add     x2,  sp,  #432
    bl      fp6_mul_kara_unred

    // R01 = R0 + R1 mod p (6 F_p coords)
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

    // V01 = R01 * M01
    add     x0,  sp,  #1296
    add     x1,  x26, #1152
    add     x2,  sp,  #864
    bl      fp6_mul_kara_unred

    // xiV12 = xi * V1[2] -> [sp+1488..1631]
    add     x0,  sp,  #1488
    add     x1,  sp,  #720
    bl      acc9_mul_xi

    // Fused reduce R'_0 directly into [x25+0..191]:
    //   g0' = red(V0[0] + xiV12)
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
    //   g1' = red(V0[1] + V1[0])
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
    //   g2' = red(V0[2] + V1[1])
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

    // Fused reduce R'_1 = red(V01 - V0 - V1) directly into [x25+192..383]!
    mov     x27, #0
    mov     x28, #192
.Lred_r1:
    add     x1,  sp,  x27       // V0 + off
    add     x2,  x1,  #432      // V1 + off
    add     x0,  x1,  #864      // V01 + off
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
// 7. extract_z12_phase: Exact Montgomery Z_12 phase e(R) in {0..11}, or -1 on 1/p
// ============================================================================
    .globl extract_z12_phase
extract_z12_phase:
    stp     x29, x30, [sp, #-48]!
    stp     x26, x27, [sp, #16]
    stp     x28, x19, [sp, #32]
    sub     sp,  sp,  #272

    ldp     x0,  x1,  [x25, #32]
    ldp     x2,  x3,  [x25, #48]
    orr     x4,  x0,  x1
    orr     x5,  x2,  x3
    orr     x4,  x4,  x5
    cbz     x4,  .Lphase_fallback

    ldp     x4,  x5,  [x24, #128]
    ldp     x6,  x7,  [x24, #144]
    subs    xzr, x4,  x0
    sbcs    xzr, x5,  x1
    sbcs    xzr, x6,  x2
    sbcs    xzr, x7,  x3
    cset    x26, lo

    cbnz    x26, .Lphase_odd
    ldp     x0,  x1,  [x25, #192]
    ldp     x2,  x3,  [x25, #208]
    b       .Lphase_have_b0

.Lphase_odd:
    ldp     x0,  x1,  [x25, #192]
    ldp     x2,  x3,  [x25, #208]
    ldp     x4,  x5,  [x24, #192]
    ldp     x6,  x7,  [x24, #208]
    bl      fp_mul_unred
    stp     x8,  x9,  [sp, #192]
    stp     x10, x11, [sp, #208]
    stp     x12, x13, [sp, #224]
    stp     x14, x15, [sp, #240]

    ldp     x0,  x1,  [x25, #224]
    ldp     x2,  x3,  [x25, #240]
    ldp     x4,  x5,  [x24, #224]
    ldp     x6,  x7,  [x24, #240]
    bl      fp_mul_unred
    ldp     x0,  x1,  [sp, #192]
    ldp     x2,  x3,  [sp, #208]
    adds    x8,  x8,  x0
    adcs    x9,  x9,  x1
    adcs    x10, x10, x2
    adcs    x11, x11, x3
    ldp     x0,  x1,  [sp, #224]
    ldp     x2,  x3,  [sp, #240]
    adcs    x12, x12, x0
    adcs    x13, x13, x1
    adcs    x14, x14, x2
    adc     x15, x15, x3
    bl      fp_mont_red_8

.Lphase_have_b0:
    orr     x4,  x0,  x1
    orr     x5,  x2,  x3
    orr     x4,  x4,  x5
    cbz     x4,  .Lphase_fallback

    stp     x0,  x1,  [sp, #0]
    stp     x2,  x3,  [sp, #16]
    subs    x4,  x19, x0
    sbcs    x5,  x20, x1
    sbcs    x6,  x21, x2
    sbc     x7,  x22, x3
    stp     x4,  x5,  [sp, #96]
    stp     x6,  x7,  [sp, #112]

    ldp     x4,  x5,  [x24, #160]
    ldp     x6,  x7,  [x24, #176]
    bl      fp_mul_unred
    bl      fp_mont_red_8
    stp     x0,  x1,  [sp, #160]
    stp     x2,  x3,  [sp, #176]
    subs    x4,  x19, x0
    sbcs    x5,  x20, x1
    sbcs    x6,  x21, x2
    sbc     x7,  x22, x3
    stp     x4,  x5,  [sp, #64]
    stp     x6,  x7,  [sp, #80]

    ldp     x4,  x5,  [sp, #0]
    ldp     x6,  x7,  [sp, #16]
    bl      fp_sub_mod
    stp     x0,  x1,  [sp, #128]
    stp     x2,  x3,  [sp, #144]
    subs    x4,  x19, x0
    sbcs    x5,  x20, x1
    sbcs    x6,  x21, x2
    sbc     x7,  x22, x3
    stp     x4,  x5,  [sp, #32]
    stp     x6,  x7,  [sp, #48]

    ldp     x0,  x1,  [sp, #0]
    ldp     x2,  x3,  [sp, #16]
    mov     x27, #0
    mov     x28, #1
.Lmin_loop:
    lsl     x16, x28, #5
    add     x16, sp,  x16
    ldp     x4,  x5,  [x16, #0]
    ldp     x6,  x7,  [x16, #16]
    subs    xzr, x4,  x0
    sbcs    xzr, x5,  x1
    sbcs    xzr, x6,  x2
    sbcs    xzr, x7,  x3
    csel    x0,  x4,  x0,  lo
    csel    x1,  x5,  x1,  lo
    csel    x2,  x6,  x2,  lo
    csel    x3,  x7,  x3,  lo
    csel    x27, x28, x27, lo
    add     x28, x28, #1
    cmp     x28, #6
    b.lt    .Lmin_loop

    lsl     x27, x27, #1
    add     x0,  x26, x27
    add     sp,  sp,  #272
    ldp     x28, x19, [sp, #32]
    ldp     x26, x27, [sp, #16]
    ldp     x29, x30, [sp], #48
    ret

.Lphase_fallback:
    mov     x0,  #-1
    add     sp,  sp,  #272
    ldp     x28, x19, [sp, #32]
    ldp     x26, x27, [sp, #16]
    ldp     x29, x30, [sp], #48
    ret

// ============================================================================
// 8. Scalar mod r update helper & Complete Trail Loop (gt_rho_trail_run)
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

// gt_rho_trail_run: Runs up to (x2, x3) (128-bit limit) steps of the Z_12 DP Pollard-rho trail loop.
//   In:  x0 = state ptr (480B: R[384], a[32], b[32], trail_len[16], total_steps[16])
//        x1 = const_ctx ptr
//        x2 = trail_limit_lo (min(L_cap, T_cap - total_steps) low 64 bits)
//        x3 = trail_limit_hi (high 64 bits; supports L_cap = 20*2^88 and T_cap < 2^128)
//   Out: x0 = 0 (trail_limit reached), 1 (DP hit), 2 (rare 1/p phase fallback; x1 = j in 0..63)
    .globl gt_rho_trail_run
gt_rho_trail_run:
    stp     x29, x30, [sp, #-80]!
    stp     x19, x20, [sp, #16]
    stp     x21, x22, [sp, #32]
    stp     x23, x24, [sp, #48]
    stp     x25, x26, [sp, #64]
    stp     x27, x28, [sp, #-16]!

    mov     x25, x0             // state
    mov     x24, x1             // const_ctx
    mov     x27, x2             // trail_limit_lo (128-bit unsigned)
    mov     x28, x3             // trail_limit_hi
    ldp     x19, x20, [x24, #0] // p[0..1]
    ldp     x21, x22, [x24, #16]// p[2..3]
    ldr     x23,      [x24, #32]// p_inv

.Ltrail_loop:
    // 1. Salted 128-bit ARX/SplitMix hash of Z_12-invariant a0_mont = [x25+0..31]
    ldp     x0,  x1,  [x25, #0]
    ldp     x2,  x3,  [x25, #16]
    ldp     x4,  x5,  [x24, #256]
    ldp     x6,  x7,  [x24, #272]
    eor     x0,  x0,  x4
    eor     x1,  x1,  x5
    eor     x2,  x2,  x6
    eor     x3,  x3,  x7
    eor     x0,  x0,  x2
    eor     x1,  x1,  x3
    ldp     x4,  x5,  [x24, #288]
    eor     x0,  x0,  x0,  lsr #30
    mul     x0,  x0,  x4
    eor     x1,  x1,  x1,  lsr #30
    mul     x1,  x1,  x5
    eor     x0,  x0,  x1
    eor     x1,  x1,  x0,  lsr #27
    eor     x0,  x0,  x0,  lsr #27
    mul     x0,  x0,  x5
    eor     x1,  x1,  x1,  lsr #31
    mul     x1,  x1,  x4
    eor     x0,  x0,  x0,  lsr #31
    eor     x26, x1,  x1,  lsr #31

    // 2. Test 88-bit DP predicate: h0 == 0 && (h1 & 0xffffff) == 0
    ubfx    x2,  x26, #0,  #24
    orr     x2,  x0,  x2
    cbz     x2,  .Ltrail_dp_hit

    // 3. Check 128-bit trail_len < (x27, x28) & increment 128-bit trail_len and total_steps
    ldp     x0,  x1,  [x25, #448]
    subs    xzr, x0,  x27
    sbcs    xzr, x1,  x28
    b.hs    .Ltrail_cap_hit
    adds    x0,  x0,  #1
    adc     x1,  x1,  xzr
    stp     x0,  x1,  [x25, #448]
    ldp     x0,  x1,  [x25, #464]
    adds    x0,  x0,  #1
    adc     x1,  x1,  xzr
    stp     x0,  x1,  [x25, #464]

    // 4. Granger-Scott cyclotomic squaring: R <- R^2
    bl      gt_sq_gs

    // 5. Double scalars mod r: a <- 2a mod r, b <- 2b mod r
    add     x0,  x25, #384
    add     x1,  x25, #384
    bl      fr_add_mod
    add     x0,  x25, #416
    add     x1,  x25, #416
    bl      fr_add_mod

    // 6. 50/50 branch on bit 24 of h1: 0 => pure squaring, 1 => R^2 * M[e][j]
    tbz     x26, #24, .Ltrail_loop

    // 7. Extract Z_12 Montgomery phase e(R^2) in {0..11}
    bl      extract_z12_phase
    tbnz    x0,  #63, .Ltrail_phase_fb

    // 8. Index M[e][j] (1728B each) and (c[e][j], d[e][j]) (64B each)
    ubfx    x1,  x26, #25, #6
    lsl     x0,  x0,  #6
    orr     x26, x0,  x1

    ldr     x2,  [x24, #304]
    mov     x3,  #1728
    madd    x0,  x26, x3,  x2
    bl      fp12_mul_kara_pre

    ldr     x2,  [x24, #312]
    add     x1,  x2,  x26, lsl #6
    add     x0,  x25, #384
    bl      fr_add_mod
    ldr     x2,  [x24, #312]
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
    b       .Ltrail_epilogue
.Ltrail_phase_fb:
    ubfx    x1,  x26, #25, #6   // return multiplier index j in x1 (AAPCS64 pair (x0=2, x1=j))
    mov     x0,  #2
.Ltrail_epilogue:
    ldp     x27, x28, [sp], #16
    ldp     x25, x26, [sp, #64]
    ldp     x23, x24, [sp, #48]
    ldp     x21, x22, [sp, #32]
    ldp     x19, x20, [sp, #16]
    ldp     x29, x30, [sp], #80
    ret
