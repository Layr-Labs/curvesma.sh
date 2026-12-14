/*
 * label_reduce.s - Label reduction for secp256k1 ECDLP solver
 *
 * Input:
 *   x0-x3: 256-bit label L
 *   x4:    table size (number of slots)
 *   x5:    bits per hash slot
 *
 * Output:
 *   x0:    reduced label value (fits in hash slot)
 *
 * Clobbers: x6-x15
 * ~15-20 instructions
 */

.global label_reduce
label_reduce:
    /* Save frame */
    stp     x29, x30, [sp, #-16]!
    mov     x29, sp

    /* ========================================
     * Reduce 256-bit label to fit in table slot
     * Method: XOR folding + modular reduction
     * ======================================== */

    /* Step 1: XOR fold 256-bit label to 64-bit */
    eor     x6, x0, x2              /* x6 = low XOR high */
    eor     x7, x1, x3              /* x7 = mid-low XOR mid-high */
    eor     x6, x6, x7              /* fold to single 64-bit */

    /* Step 2: Mix bits using multiplication and rotation */
    ldr     x7, =0x5851f42d4c957f2d  /* golden ratio constant */
    mul     x6, x6, x7              /* multiply-mix */

    /* Step 3: Additional XOR with right-rotated value */
    ror     x7, x6, #33
    eor     x6, x6, x7

    /* Step 4: Reduce modulo table size */
    /* Compute hash = (folded_label mod table_size) */
    /* Use 64-bit modular reduction via multiplication */

    cmp     x4, #0
    b.eq    .Lreduce_by_zero        /* avoid div by zero */

    /* Load divisor */
    mov     x8, x4

    /* Compute n mod d using multiplication trick
     * For power-of-2 sizes, use AND
     * For non-power-of-2, use UDIV */
    
    /* Check if power of two */
    sub     x9, x8, #1
    and     x9, x9, x8
    cmp     x9, #0
    b.ne    .Lnot_power_of_two

    /* Power of two: use AND mask */
    sub     x0, x8, #1
    and     x0, x6, x0
    b       .Lreduce_done

.Lnot_power_of_two:
    /* Non-power-of-two: use UDIV */
    udiv    x9, x6, x8              /* quotient */
    msub    x0, x9, x8, x6          /* remainder = n - q*d */
    b       .Lreduce_done

.Lreduce_by_zero:
    mov     x0, x6                  /* return folded value as-is */

.Lreduce_done:
    /* Restore stack and return */
    ldp     x29, x30, [sp], #16
    ret

.size label_reduce, .-label_reduce
