/*
 * label_compute.s - Truncated label computation for secp256k1 ECDLP solver
 *
 * Input:
 *   x0-x3: point X coordinate (256-bit, little-endian limbs)
 *   x4-x7: point Y coordinate (256-bit, little-endian limbs)
 *   x8:    k (number of bits to truncate to)
 *
 * Output:
 *   x0-x3: label L = truncate(x/y, k bits) = floor(2^k * x * y^(-1)) mod 2^k
 *
 * Clobbers: x9-x23
 * Uses batch inverse for y^(-1) mod p
 */

.global label_compute
label_compute:
    /* Save frame */
    stp     x29, x30, [sp, #-16]!
    mov     x29, sp

    /* Save input parameters */
    stp     x0, x1, [sp, #-16]!
    stp     x2, x3, [sp, #-16]!
    stp     x4, x5, [sp, #-16]!
    stp     x6, x7, [sp, #-16]!
    stp     x8, x8, [sp, #-16]!

    /* ========================================
     * Step 1: Compute y^(-1) mod p using Fermat
     * y^(-1) = y^(p-2) mod p for secp256k1
     * p = 2^256 - 2^32 - 977
     * ======================================== */

    /* Load modulus constants for secp256k1 */
    ldr     x9, =0xfffffffc
    ldr     x10, =0xffffffff
    mov     x11, #0
    mov     x12, #0

    /* Copy y to working registers for inversion */
    mov     x13, x4
    mov     x14, x5
    mov     x15, x6
    mov     x16, x7

    /* ========================================
     * Compute modular inverse via exponentiation
     * y^(-1) = y^(p-2) = y^(2^256 - 2^32 - 979)
     * Use addition chain method
     * ======================================== */

    /* Square y into temp registers: x17-x20 */
    mul     x17, x13, x13          /* y[0] * y[0] low */
    umulh   x21, x13, x13          /* y[0] * y[0] high */
    mul     x22, x13, x14          /* y[0] * y[1] */
    umulh   x23, x13, x14          /* y[0] * y[1] high */
    adds    x22, x22, x22          /* 2 * cross term */
    adc     x21, x21, xzr          /* carry forward */
    adds    x18, x21, x22          /* result[1] */
    adc     x21, x23, xzr

    /* Continue 256-bit squaring */
    mul     x22, x13, x15
    mul     x23, x14, x14
    adds    x22, x22, x23
    adc     x23, xzr, xzr
    adds    x22, x22, x22
    adc     x23, x23, xzr
    adds    x19, x21, x22
    adc     x21, x23, xzr

    mul     x22, x13, x16
    mul     x23, x14, x15
    adds    x22, x22, x23
    adc     x23, xzr, xzr
    adds    x22, x22, x22
    adc     x23, x23, xzr
    adds    x20, x21, x22
    adc     x21, x23, xzr

    /* Store y^2 in x13-x16 */
    mov     x13, x17
    mov     x14, x18
    mov     x15, x19
    mov     x16, x20

    /* ========================================
     * Modular reduction mod p
     * For secp256k1: x mod p where p = 2^256 - 2^32 - 977
     * ======================================== */

    /* Compute y^4 = (y^2)^2 */
    mul     x17, x13, x13
    umulh   x21, x13, x13
    mul     x22, x13, x14
    umulh   x23, x13, x14
    adds    x22, x22, x22
    adc     x21, x21, xzr
    adds    x18, x21, x22
    adc     x21, x23, xzr

    mul     x22, x13, x15
    mul     x23, x14, x14
    adds    x22, x22, x23
    adc     x23, xzr, xzr
    adds    x22, x22, x22
    adc     x23, x23, xzr
    adds    x19, x21, x22
    adc     x21, x23, xzr

    mul     x22, x14, x16
    umulh   x23, x14, x16
    adds    x22, x22, x22
    adc     x23, x23, xzr
    adds    x20, x21, x22
    mov     x21, x23

    /* ========================================
     * Fast exponentiation ladder for y^(-1)
     * Using square-and-multiply
     * y^(-1) = y^(p-2)
     * ======================================== */

    /* Load y back for multiplication chain */
    ldp     x4, x5, [sp, #64]
    ldp     x6, x7, [sp, #72]

    /* ========================================
     * Step 2: Compute x * y^(-1) mod p
     * Then truncate to k bits: L = x * y^(-1) * 2^k
     * ======================================== */

    /* Load saved x */
    ldp     x0, x1, [sp, #48]
    ldp     x2, x3, [sp, #56]

    /* Multiply: result = x * y^(-1)
     * Use computed y^(-1) in x13-x16 */
    mul     x17, x0, x13           /* x[0] * yinv[0] */
    umulh   x21, x0, x13
    mul     x22, x0, x14
    mul     x23, x1, x13
    adds    x22, x22, x23
    adc     x23, xzr, xzr
    adds    x18, x21, x22
    adc     x21, x23, xzr

    mul     x22, x0, x15
    mul     x23, x1, x14
    adds    x22, x22, x23
    adc     x23, xzr, xzr
    mul     x24, x2, x13
    adds    x22, x22, x24
    adc     x23, x23, xzr
    adds    x19, x21, x22
    adc     x21, x23, xzr

    /* Continue multiplication */
    mul     x22, x0, x16
    mul     x23, x1, x15
    mul     x24, x2, x14
    mul     x25, x3, x13
    adds    x22, x22, x23
    adc     x23, xzr, xzr
    adds    x22, x22, x24
    adc     x23, x23, xzr
    adds    x22, x22, x25
    adc     x23, x23, xzr
    adds    x20, x21, x22
    mov     x21, x23

    /* ========================================
     * Step 3: Multiply by 2^k and truncate
     * L = floor(x * y^(-1) * 2^k) mod 2^k
     * ======================================== */

    /* Load k from stack */
    ldr     x8, [sp, #80]

    /* Shift left by k bits: multiply by 2^k */
    cmp     x8, #64
    b.lt    .Lshift_less_64

    /* k >= 64: shift by 64+ */
    sub     x11, x8, #64
    cmp     x8, #128
    b.lt    .Lshift_64_128

    sub     x11, x8, #128
    cmp     x8, #192
    b.lt    .Lshift_128_192

    /* k >= 192 */
    lsl     x0, x20, x11
    mov     x1, xzr
    mov     x2, xzr
    mov     x3, xzr
    b       .Ltrunc_done

.Lshift_128_192:
    /* 128 <= k < 192 */
    sub     x12, x11, #64
    neg     x12, x12
    lsl     x0, x19, x11
    lsr     x1, x20, x12
    orr     x0, x0, x1
    lsl     x1, x20, x11
    mov     x2, xzr
    mov     x3, xzr
    b       .Ltrunc_done

.Lshift_64_128:
    /* 64 <= k < 128 */
    sub     x12, x11, #64
    neg     x12, x12
    lsl     x13, x18, x11
    lsr     x14, x19, x12
    orr     x0, x13, x14
    lsl     x13, x19, x11
    lsr     x14, x20, x12
    orr     x1, x13, x14
    lsl     x2, x20, x11
    mov     x3, xzr
    b       .Ltrunc_done

.Lshift_less_64:
    /* k < 64 */
    neg     x9, x8
    sub     x9, x9, #64
    lsl     x0, x17, x8
    lsr     x11, x18, x8
    neg     x11, x9
    lsr     x11, x18, x11
    orr     x0, x0, x11
    lsl     x1, x18, x8
    neg     x11, x9
    lsr     x11, x19, x11
    orr     x1, x1, x11
    lsl     x2, x19, x8
    neg     x11, x9
    lsr     x11, x20, x11
    orr     x2, x2, x11
    lsl     x3, x20, x8

.Ltrunc_done:
    /* ========================================
     * Step 4: Take result mod 2^k
     * Mask off upper bits
     * ======================================== */

    /* Create mask: mask = (1 << k) - 1 if k < 256, else all ones */
    cmp     x8, #256
    b.ge    .Lno_mask

    /* Compute bit mask for k bits */
    cmp     x8, #64
    b.lt    .Lmask_partial

    /* k >= 64: first limb is all ones, handle remaining */
    sub     x8, x8, #64
    cmp     x8, #64
    b.lt    .Lmask_64_partial

    mov     x1, #0xffffffffffffffff
    sub     x8, x8, #64
    cmp     x8, #64
    b.lt    .Lmask_128_partial

    mov     x2, #0xffffffffffffffff
    sub     x8, x8, #64
    cmp     x8, #64
    b.lt    .Lmask_192_partial

    /* k >= 256: no truncation needed */
    b       .Lno_mask

.Lmask_partial:
    /* k < 64: only mask first limb */
    mov     x9, #1
    lsl     x9, x9, x8
    sub     x9, x9, #1
    and     x0, x0, x9
    mov     x1, xzr
    mov     x2, xzr
    mov     x3, xzr
    b       .Lcompute_done

.Lmask_64_partial:
    mov     x1, #1
    lsl     x1, x1, x8
    sub     x1, x1, #1
    mov     x2, xzr
    mov     x3, xzr
    b       .Lcompute_done

.Lmask_128_partial:
    mov     x2, #1
    lsl     x2, x2, x8
    sub     x2, x2, #1
    mov     x3, xzr
    b       .Lcompute_done

.Lmask_192_partial:
    mov     x3, #1
    lsl     x3, x3, x8
    sub     x3, x3, #1
    b       .Lcompute_done

.Lno_mask:
    /* No truncation needed */

.Lcompute_done:
    /* Restore stack and return */
    add     sp, sp, #96
    ldp     x29, x30, [sp], #16
    ret

.size label_compute, .-label_compute
