/**
 * FE_SUB: Field Element Subtraction mod p (Optimized)
 * 
 * secp256k1 prime: p = 2^256 - 2^32 - 977
 * 
 * Input:  x0-x3 = a (256-bit field element)
 *         x4-x7 = b (256-bit field element)
 * Output: x0-x3 = (a - b) mod p
 * 
 * Instruction count: 11 instructions
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global fe_sub

/*============================================================================*/

    .type fe_sub, %function
    .align 4
fe_sub:
    // Subtract with borrow propagation
    subs  x0, x0, x4                  // 1: a[0] - b[0]
    sbcs  x1, x1, x5                  // 2: a[1] - b[1] - borrow
    sbcs  x2, x2, x6                  // 3: a[2] - b[2] - borrow
    sbcs  x3, x3, x7                  // 4: a[3] - b[3] - borrow
    
    // If no borrow (C=1), result is already positive
    b.cs  .Ldone                      // 5: Branch if no borrow
    
    // Borrow occurred: add p to correct
    // p[0] = 0xFFFFFC2F, p[1..3] = 0xFFFFFFFFFFFFFFFF
    
    mov   x8, #0xFC2F                 // 6
    movk  x8, #0xFFFF, lsl #16        // 7
    
    // Add p to result
    adds  x0, x0, x8                  // 8: result + p[0]
    
    // For p[1..3] = 0xFFFFFFFFFFFFFFFF, we add -1 (which is all ones)
    // adc x, x, -1 is: adc x, x, xzr (adds 0xFFFFFFFFFFFFFFFF with carry)
    adc   x1, x1, xzr                 // 9: result[1] + p[1] + carry
    adc   x2, x2, xzr                 // 10: result[2] + p[2] + carry
    adc   x3, x3, xzr                 // 11: result[3] + p[3] + carry
    
.Ldone:
    ret                               // 12
    
    .size fe_sub, . - fe_sub

    .end
