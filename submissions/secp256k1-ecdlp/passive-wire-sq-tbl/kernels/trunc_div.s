/*
 * trunc_div.s - Truncated division for fast label computation
 * Computes floor(2^k * x / y) mod 2^k approximately
 *
 * Input:
 *   x0-x3: numerator x (256-bit, little-endian)
 *   x4-x7: denominator y (256-bit, little-endian)
 *   x8:    k (number of bits for truncation, typically 64-128)
 *
 * Output:
 *   x0-x3: result = floor(2^k * x / y) mod 2^k
 *
 * Clobsters: x9-x23
 * ~25-35 instructions
 */

.global trunc_div
trunc_div:
    /* Save frame */
    stp     x29, x30, [sp, #-16]!
    mov     x29, sp
    stp     x8, x8, [sp, #-16]!

    /* ========================================
     * Fast approximate division using:
     * q ≈ floor(x * y^(-1))
     *
     * For truncation: compute floor(2^k * x / y)
     * Method: multiply numerator by 2^k, then divide
     * ======================================== */

    /* ========================================
     * Step 1: Handle edge cases
     * ======================================== */

    /* Check if y = 0 */
    orr     x9, x4, x5
    orr     x9, x9, x6
    orr     x9, x9, x7
    cbz     x9, .Ldiv_by_zero

    /* Check if y = 1 */
    orr     x9, x5, x6
    orr     x9, x9, x7
    cmp     x9, #0
    b.ne    .Lcompute_inverse
    cmp     x4, #1
    b.ne    .Lcompute_inverse

    /* y = 1: result = floor(2^k * x) mod 2^k = 0 */
    mov     x0, xzr
    mov     x1, xzr
    mov     x2, xzr
    mov     x3, xzr
    b       .Ltrunc_div_done

.Lcompute_inverse:
    /* ========================================
     * Step 2: Compute approximate 1/y
     * Use Newton-Raphson or lookup table
     * ======================================== */

    /* Get leading 64 bits of y for approximation */
    cmp     x7, #0
    b.ne    .Ly_norm_high

    cmp     x6, #0
    b.ne    .Ly_norm_mid

    cmp     x5, #0
    b.ne    .Ly_norm_low

    /* y fits in x4 (64-bit) */
    mov     x9, x4
    b       .Lapprox_invert

.Ly_norm_high:
    mov     x9, x7
    b       .Lapprox_invert

.Ly_norm_mid:
    mov     x9, x6
    b       .Lapprox_invert

.Ly_norm_low:
    mov     x9, x5

.Lapprox_invert:
    /* Approximate 1/y using Newton-Raphson initial guess */
    /* Normalize d: shift so MSB is in bit 63 */
    clz     x10, x9
    lsl     x9, x9, x10             /* normalized */

    /* Initial approximation: r0 ≈ 2.91 - 1.88 * d */
    /* For fixed-point: use lookup or approximate */
    mov     x11, #0x3fd             /* 1.0 in Q.10 */
    lsl     x11, x11, #54           /* scale up */
    
    /* Better: use urecip if available, otherwise compute */
    /* Approximate: 2^64 / y */
    mov     x12, #1
    lsl     x12, x12, #63           /* 2^63 */
    udiv    x11, x12, x9            /* rough approximation */
    lsl     x11, x11, #1            /* double it */

    /* ========================================
     * Step 3: Newton-Raphson refinement
     * r_new = r * (2 - d * r)
     * ======================================== */

    /* First refinement */
    mul     x12, x9, x11            /* d * r (high bits) */
    lsr     x12, x12, #32
    neg     x12, x12
    /* 2.0 in Q.32 = 0x200000000, but immediate too large */
    mov     x13, #2
    lsl     x13, x13, #32           /* 2.0 in Q.32 */
    add     x12, x12, x13
    mul     x11, x11, x12
    lsr     x11, x11, #32

    /* Store y_inv approximation in x11 */
    /* x11 ≈ 1/y (scaled) */

    /* ========================================
     * Step 4: Compute x * y_inv
     * result ≈ floor(x / y)
     * ======================================== */

    /* For 256-bit / 256-bit, use the top bits */
    /* Multiply top 64 bits of x by y_inv */
    
    /* Get top bits of x */
    cmp     x7, #0
    b.ne    .Lx_top

    cmp     x6, #0
    b.ne    .Lx_high
    
    cmp     x5, #0
    b.ne    .Lx_mid

    /* x fits in x0-x4 */
    mov     x12, x4
    b       .Ldo_mult

.Lx_top:
    mov     x12, x7
    b       .Ldo_mult

.Lx_high:
    mov     x12, x6
    b       .Ldo_mult

.Lx_mid:
    mov     x12, x5

.Ldo_mult:
    /* Compute x * y_inv */
    mul     x13, x12, x11
    lsr     x13, x13, #8            /* scale */

    /* ========================================
     * Step 5: Multiply by 2^k and mask
     * L = floor(2^k * x / y) mod 2^k
     * ======================================== */

    /* Load k */
    ldr     x8, [sp, #16]

    /* q ≈ x/y, now compute 2^k * q */
    cmp     x8, #64
    b.lt    .Lsmall_k
    
    /* Shift left by k */
    sub     x14, x8, #64
    lsl     x0, x13, x14
    mov     x1, xzr
    mov     x2, xzr
    mov     x3, xzr

    /* Mask to k bits: AND with (2^k - 1) */
    mov     x9, #1
    lsl     x9, x9, x8
    sub     x9, x9, #1
    and     x0, x0, x9
    b       .Ltrunc_div_done

.Lsmall_k:
    /* k < 64: simple mask */
    mov     x0, x13
    mov     x9, #1
    lsl     x9, x9, x8
    sub     x9, x9, #1
    and     x0, x0, x9
    mov     x1, xzr
    mov     x2, xzr
    mov     x3, xzr
    b       .Ltrunc_div_done

.Ldiv_by_zero:
    /* Division by zero: return max value */
    mov     x0, #0xffffffffffffffff
    mov     x1, #0xffffffffffffffff
    mov     x2, #0xffffffffffffffff
    mov     x3, #0xffffffffffffffff

.Ltrunc_div_done:
    /* Restore stack and return */
    add     sp, sp, #16
    ldp     x29, x30, [sp], #16
    ret

.size trunc_div, .-trunc_div
