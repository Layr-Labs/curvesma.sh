/*
 * fraction_product.s - Fraction product computation for labels
 * Computes (x/y) products via lookup table for fast approximation
 *
 * Input:
 *   x0-x1: numerator x (128-bit)
 *   x2-x3: denominator y (128-bit)
 *   x4:    lookup table base address
 *
 * Output:
 *   x0-x1: result = x * y^(-1) approximated (128-bit)
 *
 * Clobbers: x5-x15
 * ~30-40 instructions
 */

.global fraction_product
fraction_product:
    /* Save frame */
    stp     x29, x30, [sp, #-16]!
    mov     x29, sp

    /* ========================================
     * Compute x/y using lookup table for y^(-1)
     * Table stores precomputed reciprocals
     * ======================================== */

    /* ========================================
     * Step 1: Get top 12 bits of y for table lookup
     * Table index = top 12 bits of y
     * ======================================== */

    /* Normalize y: shift so top bit is in position */
    clz     x5, x3                  /* count leading zeros in high limb */
    cmp     x5, #64
    b.ne    .Lnorm_y_high

    /* High limb is zero, use low limb */
    mov     x6, x3
    mov     x7, x2
    clz     x5, x7
    b       .Lnorm_y_low

.Lnorm_y_high:
    /* Shift y to normalize */
    /* Compute shift amount */
    mov     x7, #64
    sub     x7, x7, x5              /* shift amount */
    
    /* y_high << shift | y_low >> (64-shift) */
    neg     x8, x7
    lsl     x6, x3, x7              /* normalized high part */
    lsr     x9, x2, x8              /* normalized low contribution */
    orr     x6, x6, x9              /* combined */
    mov     x7, x6                  /* for indexing */

.Lnorm_y_low:
    /* Now y normalized in x7 */
    /* Extract top 12 bits for table index */
    lsr     x8, x7, #52             /* 64-12 = 52 */
    and     x8, x8, #0xfff          /* 12-bit mask */

    /* ========================================
     * Step 2: Load reciprocal approximation
     * Lookup table stores 1/y as 16.48 fixed point
     * ======================================== */

    /* Table entry size = 16 bytes (128-bit entry) */
    lsl     x9, x8, #4              /* index * 16 */
    add     x9, x4, x9              /* table address */

    /* Load reciprocal approximation */
    ldp     x10, x11, [x9]          /* y_inv = [x10:x11] */

    /* ========================================
     * Step 3: Multiply x by y^(-1)
     * x * y_inv (128-bit multiplication)
     * ======================================== */

    /* x = [x0:x1], y_inv = [x10:x11] */
    /* result = x * y_inv (top 128 bits of 256-bit product) */

    /* Low 64x64: x0 * x10 */
    mul     x12, x0, x10
    umulh   x13, x0, x10

    /* Cross terms: x0*x11 + x1*x10 */
    mul     x14, x0, x11
    umulh   x15, x0, x11
    mul     x5, x1, x10
    umulh   x6, x1, x10

    /* Sum cross terms */
    adds    x13, x13, x14
    adc     x15, x15, xzr
    adds    x13, x13, x5
    adc     x15, x15, x6

    /* High 64x64: x1 * x11 */
    mul     x5, x1, x11
    umulh   x6, x1, x11
    adds    x14, x15, x5
    adc     x1, x6, xzr             /* x1 = high result */

    /* For 16.48 fixed point, shift right by 48 bits */
    lsr     x0, x13, #16
    lsl     x9, x14, #48
    orr     x0, x0, x9

.Lfraction_done:
    /* Restore stack and return */
    ldp     x29, x30, [sp], #16
    ret

.size fraction_product, .-fraction_product
