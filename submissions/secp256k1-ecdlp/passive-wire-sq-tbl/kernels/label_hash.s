/*
 * label_hash.s - Label hashing for secp256k1 ECDLP table lookup
 *
 * Input:
 *   x0-x3: 256-bit label L
 *   x4:    hash table size (number of buckets)
 *
 * Output:
 *   x0:    hash value (index into table, 0 <= x0 < x4)
 *
 * Clobbers: x5-x15
 * ~20-30 instructions
 */

.global label_hash
label_hash:
    /* Save frame */
    stp     x29, x30, [sp, #-16]!
    mov     x29, sp

    /* ========================================
     * FNV-1a style hash on 256-bit label
     * Good distribution for hash table lookups
     * ======================================== */

    /* FNV offset basis: 14695981039346656037 */
    mov     x5, #0x8c5f
    movk    x5, #0x5f2, lsl #16
    movk    x5, #0x2dd8, lsl #32
    movk    x5, #0xcbf2, lsl #48

    /* FNV prime: 1099511628211 */
    mov     x6, #0x93
    movk    x6, #0x1b3, lsl #16

    /* ========================================
     * Hash each 64-bit limb
     * hash = (hash ^ limb) * prime
     * ======================================== */

    /* Process limb 0 */
    eor     x5, x5, x0
    mul     x5, x5, x6

    /* Process limb 1 */
    eor     x5, x5, x1
    mul     x5, x5, x6

    /* Process limb 2 */
    eor     x5, x5, x2
    mul     x5, x5, x6

    /* Process limb 3 */
    eor     x5, x5, x3
    mul     x5, x5, x6

    /* ========================================
     * Final avalanche: mix high/low bits
     * Ensures good distribution
     * ======================================== */

    /* Murmur-style finalizer */
    lsr     x6, x5, #33
    /* Load 0xff51afd7ed558ccd using movk sequence */
    mov     x7, #0xafd7
    movk    x7, #0xed55, lsl #16
    movk    x7, #0xafd7, lsl #32
    movk    x7, #0xff51, lsl #48
    mul     x6, x6, x7
    eor     x5, x5, x6

    lsr     x6, x5, #33
    /* Load 0xc4ceb9fe1a85ec53 using movk sequence */
    mov     x7, #0xb9fe
    movk    x7, #0x1a85, lsl #16
    movk    x7, #0xb9fe, lsl #32
    movk    x7, #0xc4ce, lsl #48
    mul     x6, x6, x7
    eor     x5, x5, x6

    /* ========================================
     * Reduce to table index
     * Use fast modulo via multiplication
     * ======================================== */

    /* Check for power-of-two table size */
    cmp     x4, #0
    b.eq    .Lhash_zero_size

    /* Check if power of two */
    sub     x7, x4, #1
    and     x7, x7, x4
    cmp     x7, #0
    b.ne    .Lhash_mod_div

    /* Power of two: use AND mask */
    sub     x0, x4, #1
    and     x0, x5, x0
    b       .Lhash_done

.Lhash_mod_div:
    /* Non-power-of-two: use UDIV for modular reduction */
    udiv    x7, x5, x4              /* quotient */
    msub    x0, x7, x4, x5          /* remainder */

    /* Final mix: XOR with bit-reversed value for better distribution */
    rbit    x8, x5
    lsr     x8, x8, #58             /* keep top 6 bits */
    eor     x0, x0, x8
    b       .Lhash_done

.Lhash_zero_size:
    mov     x0, #0

.Lhash_done:
    /* Restore stack and return */
    ldp     x29, x30, [sp], #16
    ret

.size label_hash, .-label_hash
