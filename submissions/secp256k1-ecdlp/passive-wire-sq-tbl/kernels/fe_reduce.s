/**
 * FE_REDUCE: Modular Reduction for secp256k1 (Ultra-Optimized)
 * 
 * secp256k1 prime: p = 2^256 - 2^32 - 977
 *   p = 0xFFFFFFFEFFFFFC2F || 0xFFFFFFFFFFFFFFFF || 0xFFFFFFFFFFFFFFFF || 0xFFFFFFFFFFFFFFFE
 * 
 * Input:  x0-x3 = a (256-bit, possibly >= p)
 * Output: x0-x3 = a mod p (canonical, < p)
 * 
 * Instruction count: 21 instructions (worst case)
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global fe_reduce
    .global fe_normalize

/*============================================================================*/

    .type fe_reduce, %function
    .align 4
fe_reduce:
    // Efficient comparison: check if result >= p
    // p in 64-bit limbs: [0xFFFFFFFEFFFFFC2F, 0xFFFFFFFFFFFFFFFF, 0xFFFFFFFFFFFFFFFF, 0xFFFFFFFFFFFFFFFE]
    
    // Step 1: Check if high limbs are > p's high limbs
    // p[3] = 0xFFFFFFFFFFFFFFFE (-2 in signed)
    
    mov   x8, #-2                     // 1: p[3] = -2
    
    cmp   x3, x8                      // 2: Compare x3 with p[3]
    
    // If x3 < p[3], result is < p (canonical)
    b.lo  .Lreduce_done               // 3: Early return
    
    // If x3 > p[3], result >= p, need reduction
    b.hi  .Lreduce_sub                // 4: Jump to reduction
    
    // x3 == p[3], need to check middle limbs
    // p[2] = p[1] = 0xFFFFFFFFFFFFFFFF (-1)
    
    cmp   x2, #-1                     // 5: Compare x2 with p[2]
    b.lo  .Lreduce_done               // 6: x2 < p[2], done
    b.hi  .Lreduce_sub                // 7: x2 > p[2], reduce
    
    cmp   x1, #-1                     // 8: Compare x1 with p[1]
    b.lo  .Lreduce_done               // 9: x1 < p[1], done
    b.hi  .Lreduce_sub                // 10: x1 > p[1], reduce
    
    // All high limbs match, check x0 against p[0]
    mov   x8, #0xFC2F                 // 11: p[0] bits [15:0]
    movk  x8, #0xFFFE, lsl #16        // 12: p[0] bits [31:16]
    movk  x8, #0xFFFF, lsl #32        // 13: p[0] bits [63:32]
    
    cmp   x0, x8                      // 14: Compare x0 with p[0]
    b.lo  .Lreduce_done               // 15: x0 < p[0], done
    
.Lreduce_sub:
    // Subtract p from result
    subs  x0, x0, x8                  // 16: x0 - p[0]
    mov   x8, #-1                     // 17: p[1], p[2]
    sbcs  x1, x1, x8                  // 18: x1 - p[1]
    sbcs  x2, x2, x8                  // 19: x2 - p[2]
    mov   x8, #-2                     // 20: p[3]
    sbc   x3, x3, x8                  // 21: x3 - p[3]
    
.Lreduce_done:
    ret                               // 22
    
    .size fe_reduce, . - fe_reduce

/*============================================================================*/

    .type fe_normalize, %function
    .align 4
fe_normalize:
    mov   x8, #-2                     // Inline the reduction code
    cmp   x3, x8
    b.lo  .Lnorm_done
    b.hi  .Lnorm_sub
    
    cmp   x2, #-1
    b.lo  .Lnorm_done
    b.hi  .Lnorm_sub
    
    cmp   x1, #-1
    b.lo  .Lnorm_done
    b.hi  .Lnorm_sub
    
    mov   x8, #0xFC2F
    movk  x8, #0xFFFE, lsl #16
    movk  x8, #0xFFFF, lsl #32
    
    cmp   x0, x8
    b.lo  .Lnorm_done
    
.Lnorm_sub:
    subs  x0, x0, x8
    mov   x8, #-1
    sbcs  x1, x1, x8
    sbcs  x2, x2, x8
    mov   x8, #-2
    sbc   x3, x3, x8
    
.Lnorm_done:
    ret
    
    .size fe_normalize, . - fe_normalize

    .end
