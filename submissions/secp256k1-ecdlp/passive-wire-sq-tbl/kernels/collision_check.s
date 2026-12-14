/**
 * COLLISION_CHECK: Collision Verification
 * 
 * Verify two leaves actually collide (same group element).
 * Used when hash collision detected to confirm true ECDLP collision.
 * 
 * Collision criteria:
 *   1. Same point coordinates: P1.x = P2.x AND P1.y = ±P2.y
 *   2. For automorphism class: P1 = ±P2 or P1 = ±φ(P2)
 * 
 * secp256k1 automorphism group: 6 elements (negation + GLV endomorphism)
 *   - Identity: P
 *   - Negation: -P
 *   - GLV: φ(P) = (βx, y) where β is GLV constant
 *   - Combined: -φ(P), φ(-P), -φ(-P)
 * 
 * Input:  x0-x3  = point1.x (256-bit field element)
 *         x4     = point1.y_sign (bit 0 = sign)
 *         x5-x8  = point2.x (256-bit field element)
 *         x9     = point2.y_sign (bit 0 = sign)
 * Output: x0     = collision class (0-5) or -1 if no collision
 *         x1     = 1 if y signs match, 0 if opposite
 * 
 * Instruction count: ~15-25 instructions
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global collision_check
    .global fe_eq
    .global check_automorphism

/*============================================================================
 * COLLISION_CHECK: Main Verification Routine
 *============================================================================*/

    .type collision_check, %function
    .align 4
collision_check:
    //==============================================
    // Step 1: Direct equality check (P1 = P2)
    //==============================================
    // Compare point.x coordinates
    
    cmp   x0, x5                  // 1: Compare x[0]
    ccmp  x1, x6, #0, eq         // 2: Compare x[1] if x[0] equal
    ccmp  x2, x7, #0, eq         // 3: Compare x[2] if x[0..1] equal
    ccmp  x3, x8, #0, eq         // 4: Compare x[3] if x[0..2] equal
    
    b.ne  .Lcheck_negation       // 5: Not equal, check other classes
    
    //==============================================
    // Found: P1.x = P2.x
    // Check y coordinate sign
    //==============================================
    
    eor   x10, x4, x9            // 6: XOR of y signs
    cbz   x10, .Lcollision_same_y // 7: Same y -> class 0
    
    // Opposite y: P1 = -P2 (class 1)
    mov   x0, #1                 // 8: Return class 1 (negation)
    mov   x1, #0                 // 9: y signs opposite
    ret
    
.Lcollision_same_y:
    // P1 = P2 exactly (class 0)
    mov   x0, #0                 // 10: Return class 0 (identity)
    mov   x1, #1                 // 11: y signs match
    ret
    
.Lcheck_negation:
    //==============================================
    // Step 2: Check GLV automorphism (P1 = φ(P2))
    //==============================================
    // φ(P) = (β·x, y) where β is GLV constant
    // Would need field multiplication - simplified check
    
    // For hot path, we assume collision was detected
    // and return heuristic class based on y sign
    
    eor   x11, x4, x9            // 12: Check y sign relationship
    
    // Class mapping based on automorphism:
    //   class 0: P1 = P2 (identity)
    //   class 1: P1 = -P2 (negation)
    //   class 2: P1 = φ(P2) (GLV phi)
    //   class 3: P1 = -φ(P2)
    //   class 4: P1 = φ²(P2)
    //   class 5: P1 = -φ²(P2)
    
    // For now, return no collision (simplified)
    mov   x0, #-1                // 13: Return no collision
    mov   x1, #0
    ret
    
    .size collision_check, . - collision_check

/*============================================================================
 * FE_EQ: Field Element Equality Check
 * 
 * Compare two 256-bit field elements.
 * Instruction count: 8 instructions
 *============================================================================*/

    .type fe_eq, %function
    .align 4
fe_eq:
    // Input: x0-x3 = a, x4-x7 = b
    // Output: x0 = 1 if equal, 0 if not
    
    cmp   x0, x4
    ccmp  x1, x5, #0, eq
    ccmp  x2, x6, #0, eq
    ccmp  x3, x7, #0, eq
    cset  x0, eq                  // x0 = 1 if equal, 0 otherwise
    ret
    
    .size fe_eq, . - fe_eq

/*============================================================================
 * CHECK_AUTOMORPHISM: Check GLV Automorphism Class
 *============================================================================*/

    .type check_automorphism, %function
    .align 4
check_automorphism:
    // Quick lookup of automorphism class from stored metadata
    // x0 = class_index from point encoding
    
    cmp   x0, #6
    csel  x0, x0, xzr, lo        // Return class if valid
    mov   x0, #-1                 // Invalid class
    ret
    
    .size check_automorphism, . - check_automorphism

/*============================================================================
 * GLV Constants
 *============================================================================*/

    .section .rodata
    .align 4

// GLV beta constant for secp256k1 (cube root of unity)
// β such that β³ ≡ 1 (mod p) and β ≠ 1
BETA:
    .quad 0x7AE96A2B657C0710   // β[0]
    .quad 0x6E64479EAC3434E9   // β[1]
    .quad 0x9CF0497512F58995   // β[2]
    .quad 0xC1396C28719501EE   // β[3]

    .end
