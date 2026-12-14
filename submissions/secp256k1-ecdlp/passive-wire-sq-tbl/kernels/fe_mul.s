/**
 * FE_MUL: Field Element Multiplication mod p (Karatsuba-inspired)
 * 
 * secp256k1 prime: p = 2^256 - 2^32 - 977
 * 
 * Input:  x0-x3 = a (256-bit field element)
 *         x4-x7 = b (256-bit field element)
 * Output: x0-x3 = a * b mod p
 * 
 * Instruction count: ~80 instructions (using efficient reduction)
 * 
 * Strategy:
 *   1. Use schoolbook multiplication (64 mul pairs)
 *   2. Use secp256k1 fast reduction: 2^256 ≡ 2^32 + 977 (mod p)
 *   3. Fold high 256 bits back into low 256 bits
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global fe_mul

/*============================================================================*/

    .type fe_mul, %function
    .align 4
fe_mul:
    // Use x16-x19 for low result, x20-x23 for high result
    // Initialize to zero
    mov   x16, xzr
    mov   x17, xzr
    mov   x18, xzr
    mov   x19, xzr
    mov   x20, xzr
    mov   x21, xzr
    mov   x22, xzr
    mov   x23, xzr
    
    //==============================================================
    // 4x4 Schoolbook Multiplication
    //==============================================================
    
    //--- a[0] * b ---
    mul   x8, x0, x4
    umulh x9, x0, x4
    adds  x16, x16, x8
    adc   x17, x17, x9
    
    mul   x8, x0, x5
    umulh x9, x0, x5
    adds  x17, x17, x8
    adc   x18, x18, x9
    
    mul   x8, x0, x6
    umulh x9, x0, x6
    adds  x18, x18, x8
    adc   x19, x19, x9
    
    mul   x8, x0, x7
    umulh x9, x0, x7
    adds  x19, x19, x8
    adc   x20, x20, x9
    
    //--- a[1] * b ---
    mul   x8, x1, x4
    umulh x9, x1, x4
    adds  x17, x17, x8
    adc   x18, x18, x9
    
    mul   x8, x1, x5
    umulh x9, x1, x5
    adds  x18, x18, x8
    adc   x19, x19, x9
    
    mul   x8, x1, x6
    umulh x9, x1, x6
    adds  x19, x19, x8
    adc   x20, x20, x9
    
    mul   x8, x1, x7
    umulh x9, x1, x7
    adds  x20, x20, x8
    adc   x21, x21, x9
    
    //--- a[2] * b ---
    mul   x8, x2, x4
    umulh x9, x2, x4
    adds  x18, x18, x8
    adc   x19, x19, x9
    
    mul   x8, x2, x5
    umulh x9, x2, x5
    adds  x19, x19, x8
    adc   x20, x20, x9
    
    mul   x8, x2, x6
    umulh x9, x2, x6
    adds  x20, x20, x8
    adc   x21, x21, x9
    
    mul   x8, x2, x7
    umulh x9, x2, x7
    adds  x21, x21, x8
    adc   x22, x22, x9
    
    //--- a[3] * b ---
    mul   x8, x3, x4
    umulh x9, x3, x4
    adds  x19, x19, x8
    adc   x20, x20, x9
    
    mul   x8, x3, x5
    umulh x9, x3, x5
    adds  x20, x20, x8
    adc   x21, x21, x9
    
    mul   x8, x3, x6
    umulh x9, x3, x6
    adds  x21, x21, x8
    adc   x22, x22, x9
    
    mul   x8, x3, x7
    umulh x9, x3, x7
    adds  x22, x22, x8
    adc   x23, x23, x9
    
    //==============================================================
    // Fast Reduction using p = 2^256 - 2^32 - 977
    // 
    // R = R_lo + R_hi * 2^256
    // R mod p = R_lo + R_hi * (2^32 + 977)
    //         = R_lo + (R_hi << 32) + (R_hi * 977)
    //==============================================================
    
    // Add R_hi * 977 to R_lo
    mov   x12, #977
    
    mul   x8, x20, x12
    umulh x9, x20, x12
    adds  x16, x16, x8
    adc   x17, x17, x9
    
    mul   x8, x21, x12
    umulh x9, x21, x12
    adds  x17, x17, x8
    adc   x18, x18, x9
    
    mul   x8, x22, x12
    umulh x9, x22, x12
    adds  x18, x18, x8
    adc   x19, x19, x9
    
    mul   x8, x23, x12
    umulh x9, x23, x12
    adds  x19, x19, x8
    adc   x20, x9, xzr
    
    // Add R_hi << 32
    // High part shifted left by 32 bits
    lsr   x10, x20, #32
    lsl   x11, x20, #32
    adds  x19, x19, x11
    mov   x11, xzr
    adc   x20, x10, x11
    
    // Final reduction: may need up to 3 subtractions of p
    // Check if result >= p
    
.Lreduce_loop:
    // Build p[0] for comparison/subtraction
    mov   x10, #0xFC2F
    movk  x10, #0xFFFE, lsl #16
    movk  x10, #0xFFFF, lsl #32
    
    // Check overflow first
    cmp   x20, #0
    bne   .Lsubtract
    
    // Check limb by limb
    mov   x11, #-2
    cmp   x19, x11
    b.lo  .Loutput
    b.hi  .Lsubtract
    
    mov   x11, #-1
    cmp   x18, x11
    b.lo  .Loutput
    b.hi  .Lsubtract
    
    cmp   x17, x11
    b.lo  .Loutput
    b.hi  .Lsubtract
    
    cmp   x16, x10
    b.lo  .Loutput
    
.Lsubtract:
    subs  x16, x16, x10
    mov   x10, #-1
    sbcs  x17, x17, x10
    sbcs  x18, x18, x10
    mov   x10, #-2
    sbcs  x19, x19, x10
    sbc   x20, x20, xzr
    b     .Lreduce_loop
    
.Loutput:
    mov   x0, x16
    mov   x1, x17
    mov   x2, x18
    mov   x3, x19
    ret
    
    .size fe_mul, . - fe_mul

    .end
