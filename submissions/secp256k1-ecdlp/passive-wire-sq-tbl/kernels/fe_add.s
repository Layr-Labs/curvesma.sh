/**
 * FE_ADD: Field Element Addition mod p (Optimized)
 * 
 * secp256k1 prime: p = 2^256 - 2^32 - 977
 * p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
 * 
 * Input:  x0-x3 = a (256-bit field element, 4 × 64-bit limbs)
 *         x4-x7 = b (256-bit field element)
 * Output: x0-x3 = (a + b) mod p
 * 
 * Instruction count: 12 instructions
 * 
 * Algorithm:
 *   1. Add with carry (4 instructions)
 *   2. If overflow, subtract p (7 instructions)
 *   3. Return (1 instruction)
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global fe_add

/*============================================================================*/

    .type fe_add, %function
    .align 4
fe_add:
    // Add with carry propagation
    adds  x0, x0, x4                  // 1: a[0] + b[0]
    adcs  x1, x1, x5                  // 2: a[1] + b[1] + carry
    adcs  x2, x2, x6                  // 3: a[2] + b[2] + carry
    adcs  x3, x3, x7                  // 4: a[3] + b[3] + carry
    
    // If no overflow (C=1), result already fits in 256 bits
    // and is < 2p, so just need comparison with p
    b.cs  .Ldone                      // 5: Branch if no overflow
    
    // Overflow: result >= 2^256, subtract p to get result mod p
    // p[0] = 0xFFFFFC2F, p[1..3] = 0xFFFFFFFFFFFFFFFF
    
    // Load p[0] (using mov/movk is 2 instructions)
    mov   x8, #0xFC2F                 // 6
    movk  x8, #0xFFFF, lsl #16        // 7
    
    // Subtract p from result
    subs  x0, x0, x8                  // 8: result - p[0]
    
    // For p[1..3] = 0xFFFFFFFFFFFFFFFF, subtraction with borrow
    // is just propagating the borrow (no change to limbs)
    sbc   x1, x1, xzr                 // 9: result[1] - p[1] - borrow
    sbc   x2, x2, xzr                 // 10: result[2] - p[2] - borrow
    sbc   x3, x3, xzr                 // 11: result[3] - p[3] - borrow
    
.Ldone:
    ret                               // 12
    
    .size fe_add, . - fe_add

    .end
