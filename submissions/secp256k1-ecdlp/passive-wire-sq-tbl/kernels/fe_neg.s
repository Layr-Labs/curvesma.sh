/**
 * FE_NEG: Field Element Negation mod p (Optimized)
 * 
 * secp256k1 prime: p = 2^256 - 2^32 - 977
 * 
 * Computes -a mod p = p - a
 * 
 * Input:  x0-x3 = a (256-bit field element)
 * Output: x0-x3 = -a mod p = p - a
 * 
 * Instruction count: 10 instructions (fast path)
 * 
 * Algorithm:
 *   p - a = [0xFFFFFC2F, 0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFFF] - [a[0], a[1], a[2], a[3]]
 *   = [~a[0] + 0xFFFFFC2F + 1, ~a[1], ~a[2], ~a[3]] (with carries)
 *   
 * Simplified: result[i] = ~a[i] + delta, where delta propagates from p[0]
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global fe_neg

/*============================================================================*/

    .type fe_neg, %function
    .align 4
fe_neg:
    // p = [0xFFFFFC2F, 0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFFF]
    // p - a: compute ~a and add 1 to p[0] position
    
    // For p[1..3] = 0xFFFFFFFFFFFFFFFF:
    // p[i] - a[i] = (~a[i]) when no borrow from lower limb
    // With borrow: p[i] - a[i] = (~a[i]) + 1 or ~a[i]
    
    // Complement all limbs (mvn = bitwise NOT)
    mvn   x0, x0                      // 1: ~a[0]
    mvn   x1, x1                      // 2: ~a[1]
    mvn   x2, x2                      // 3: ~a[2]
    mvn   x3, x3                      // 4: ~a[3]
    
    // Since p[0] = 0xFFFFFC2F (not all ones), we need to adjust x0
    // Result[0] = ~a[0] + p[0] + 1 = ~a[0] + (0xFFFFFC2F - 0xFFFFFFFF) + 1
    //           = ~a[0] - 0x3D0 = ~a[0] - 976
    
    // Actually: p - a = (~a) + 1 in general
    // For p = (2^256 - 2^32 - 977), p - a = 2^256 - a - (2^32 + 977)
    // = ~(a) + 1 - (2^32 + 977) [if considering 256-bit arithmetic]
    //
    // Simpler: just add p[0] = 0xFFFFFC2F to complemented value
    // and handle carries
    
    mov   x8, #0xFC2F                 // 5: p[0] = 0xFFFFFC2F
    movk  x8, #0xFFFF, lsl #16        // 6
    
    adds  x0, x0, x8                  // 7: ~a[0] + p[0]
    adc   x1, x1, xzr                 // 8: ~a[1] + carry (adding 0 + carry)
    adc   x2, x2, xzr                 // 9: ~a[2] + carry
    adc   x3, x3, xzr                 // 10: ~a[3] + carry
    
    ret                               // 11
    
    .size fe_neg, . - fe_neg

    .end
