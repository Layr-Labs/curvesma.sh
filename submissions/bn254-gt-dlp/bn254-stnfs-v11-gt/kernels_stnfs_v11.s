// Pure base ARMv8-A (-march=armv8-a -mgeneral-regs-only) BN254 STNFS v11 kernels (bn254-stnfs-v11).
// Zero SIMD/NEON, zero FEAT_LSE/FEAT_LS64, zero x18 platform register usage.
//
// Kernels (13 verified base ARMv8-A kernels):
//   Stage-5 / Shared BN254 F_p, F_r & F_p12 Arithmetic (p, r < 2^254):
//     - fp_mul_unred                   : 4x64 * 4x64 -> 8x64 unreduced product (64 Ir)
//     - fp_mont_red_8                  : 8x64 -> 4x64 canonical Montgomery REDC (87 Ir; mod p or mod r)
//     - fp_mont_red_signed9            : 9x64 signed -> 4x64 canonical BN254 Montgomery REDC (123 Ir)
//     - fp_add_mod                     : 4x64 branchless (a + b) mod m (13 Ir; mod p or mod r)
//     - fp12_mul_kara_pre              : Pre-expanded lazy 2-3-2 Karatsuba F_p12 mul (9,687 Ir)
//   Stage-2 & Unified Stage-4 12D-to-7D Unclipped Skewed Minkowski Brick Sieve:
//     - sieve_line_add                 : Tiny-prime (p^k <= 2^8) direct 1D byte-sieve (6 Ir/hit)
//     - sieve_fp7_node_step            : Provably-complete Q16 integer 7D Fincke-Pohst node step with eps slack (14 Ir/step)
//     - sieve_fp7_brick_emit           : 7D leaf stepper + [16,16,16,16,8,8,1] brick pack + 16B zero-drop flushable-pool LUT pause/resume (42 Ir/hit)
//     - sieve_bucket_apply             : Bucket scatter-apply into 4 MiB biased byte-sieve brick buffer (8 Ir/hit)
//     - sieve_threshold_scan_dual_reinit : Dual f&g 16-byte MSB joint-survivor scan + biased non-wrapping stp reinit (0.75 Ir/cell fast path)
//   Stage-3 Z_6-Quotiented Coppersmith Block Wiedemann over F_r:
//     - fr_sub_mod                     : 4x64 branchless (a - b) mod r (15 Ir)
//     - fr_mul_mont                    : 4x64 Montgomery multiply mod r (156 Ir)
//     - spmv_fr_row_z6                 : Complete Z_6 3-bucket Horner SpMV row (63b u64 col_idx) + 5 dense SM terms
//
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
// 6. Stage-2 Textbook 12D-to-7D Unclipped Skewed Minkowski Brick Sieve Kernels
// ============================================================================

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

// ============================================================================
// 7. Stage-3 Z_6-Quotiented Block Wiedemann F_r Kernels (pinned x19..x22=r, x23=r_inv)
// ============================================================================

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
