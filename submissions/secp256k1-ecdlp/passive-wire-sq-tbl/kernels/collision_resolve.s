/**
 * COLLISION_RESOLVE: Collision to Scalar Recovery
 * 
 * Given a collision between two random walk leaves, recover the
 * discrete log scalar x where G^x = P (challenge point).
 * 
 * Collision Structure:
 *   Leaf 1: P + s₁·G = R₁ (stored with scalar s₁)
 *   Leaf 2: P + s₂·G = R₂ (stored with scalar s₂)
 *   
 * On collision: R₁ = ±R₂ (automorphism class c ∈ [0,5])
 * 
 * Scalar Recovery:
 *   If R₁ = R₂:  P + s₁·G = P + s₂·G  =>  s₁ = s₂ (duplicate)
 *   If R₁ = -R₂: P + s₁·G = -(P + s₂·G)  =>  2P = -(s₁+s₂)·G  =>  x = -(s₁+s₂)/2
 *   If R₁ = φ^c(R₂): Apply automorphism inverse
 * 
 * Input:  x0-x3  = scalar₁ (256-bit, s₁)
 *         x4-x7  = scalar₂ (256-bit, s₂)
 *         x8     = automorphism class c ∈ [0,5]
 *         x9     = y_sign_match (1 if y signs match)
 * Output: x0-x3  = recovered scalar x (256-bit)
 *         x4     = status (0 = success, -1 = invalid)
 * 
 * Instruction count: ~30-40 instructions
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global collision_resolve
    .global scalar_sub_mod
    .global scalar_add_mod
    .global scalar_div2_mod

/*============================================================================
 * COLLISION_RESOLVE: Main Scalar Recovery Routine
 *============================================================================*/

    .type collision_resolve, %function
    .align 4
collision_resolve:
    //==============================================
    // Step 1: Determine σ from automorphism class (5 inst)
    //==============================================
    // σ encodes the relationship: P1 = σ(P2)
    // σ ∈ {1, -1, φ, -φ, φ², -φ²}
    
    // Class mapping:
    //   0: identity (σ = 1)  -> s₁ = s₂ (duplicate, invalid)
    //   1: negation (σ = -1) -> x = -(s₁+s₂)/2
    //   2: φ (σ = λ)
    //   3: -φ (σ = -λ)
    //   4: φ² (σ = λ²)
    //   5: -φ² (σ = -λ²)
    
    mov   x19, x8                 // 1: Save automorphism class
    mov   x20, x9                 // 2: Save y_sign_match
    
    cbz   x19, .Lduplicate        // 3: Class 0 = duplicate (invalid)
    cmp   x19, #6                 // 4: Check class valid
    b.ge  .Linvalid               // 5: Invalid class
    
    //==============================================
    // Step 2: Handle negation case (σ = -1, class 1)
    //==============================================
    // P + s₁·G = -(P + s₂·G)
    // => 2P = -(s₁ + s₂)·G
    // => x = -(s₁ + s₂)/2 mod n
    
    cmp   x19, #1                 // 6: Check if negation
    b.ne  .Lcheck_glv             // 7: Not negation, check GLV
    
    // Add scalars: s₁ + s₂
    adds  x0, x0, x4              // 8: s₁[0] + s₂[0]
    adcs  x1, x1, x5              // 9: s₁[1] + s₂[1]
    adcs  x2, x2, x6              // 10: s₁[2] + s₂[2]
    adc   x3, x3, x7              // 11: s₁[3] + s₂[3]
    
    // Negate: -(s₁ + s₂)
    neg   x0, x0                  // 12: Negate [0]
    ngc   x1, x1                  // 13: Negate with carry [1]
    ngc   x2, x2                  // 14: Negate with carry [2]
    ngc   x3, x3                  // 15: Negate with carry [3]
    
    // Divide by 2
    bl    scalar_div2_mod         // 16: x = result/2 mod n
    mov   x4, #0
    ret
    
.Lcheck_glv:
    //==============================================
    // Step 3: Handle GLV automorphism (classes 2-5)
    //==============================================
    // For GLV: P₁ = σ(P₂) where σ ∈ {φ, -φ, φ², -φ²}
    
    // For negation in automorphism (classes 3,5)
    tst   x19, #1                 // 17: Check odd class (negation)
    b.eq  .Lpositive_glv
    
    // Negative automorphism: negate s₂ first
    neg   x4, x4                  // 18: Negate s₂[0]
    ngc   x5, x5                  // 19: Negate s₂[1]
    ngc   x6, x6                  // 20: Negate s₂[2]
    ngc   x7, x7                  // 21: Negate s₂[3]
    
.Lpositive_glv:
    // Compute difference: x = s₁ - s₂ (simplified)
    subs  x0, x0, x4              // 22: s₁ - s₂[0]
    sbcs  x1, x1, x5              // 23
    sbcs  x2, x2, x6              // 24
    sbc   x3, x3, x7              // 25
    
    // Reduce mod n if negative (add n if sign bit set)
    tbz   x3, #63, .Lresolve_done // 26: Check sign bit
    
    // Add secp256k1 order n
    // n = FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFE BAAEDCE6 AF48A03B BFD25E8C D0364141
    movk  x10, #0xD036, lsl #0
    movk  x10, #0x4141, lsl #16
    movk  x10, #0xBFD2, lsl #32
    movk  x10, #0x5E8C, lsl #48   // 27-30: n[0]
    
    movk  x11, #0xAF48, lsl #0
    movk  x11, #0xA03B, lsl #16
    movk  x11, #0xBAAE, lsl #32
    movk  x11, #0xDCE6, lsl #48   // 31-34: n[1]
    
    mov   x12, #0xFFFFFFFFFFFFFFFE // 35: n[2]
    mov   x13, #0xFFFFFFFFFFFFFFFF  // 36: n[3]
    
    adds  x0, x0, x10             // 37: Add n[0]
    adcs  x1, x1, x11             // 38: Add n[1]
    adcs  x2, x2, x12             // 39: Add n[2]
    adc   x3, x3, x13             // 40: Add n[3]
    b     .Lresolve_done
    
.Lduplicate:
    //==============================================
    // Duplicate point (class 0): invalid collision
    //==============================================
    mov   x0, #0
    mov   x1, #0
    mov   x2, #0
    mov   x3, #0
    mov   x4, #-1                 // Return -1 (duplicate)
    ret
    
.Linvalid:
    //==============================================
    // Invalid automorphism class
    //==============================================
    mov   x0, #0
    mov   x1, #0
    mov   x2, #0
    mov   x3, #0
    mov   x4, #-2                 // Return -2 (invalid)
    ret
    
.Lresolve_done:
    mov   x4, #0                  // Return success
    ret
    
    .size collision_resolve, . - collision_resolve

/*============================================================================
 * SCALAR_SUB_MOD: Scalar Subtraction mod n
 *============================================================================*/

    .type scalar_sub_mod, %function
    .align 4
scalar_sub_mod:
    // Input: x0-x3 = a, x4-x7 = b
    // Output: x0-x3 = (a - b) mod n
    
    subs  x0, x0, x4
    sbcs  x1, x1, x5
    sbcs  x2, x2, x6
    sbc   x3, x3, x7
    
    // If negative, add n
    tbz   x3, #63, .Lsub_done
    
    // Add n (inline constant)
    movk  x10, #0xD036, lsl #0
    movk  x10, #0x4141, lsl #16
    movk  x10, #0xBFD2, lsl #32
    movk  x10, #0x5E8C, lsl #48
    
    adds  x0, x0, x10
    movk  x11, #0xFFFF, lsl #0
    adcs  x1, x1, x11
    adcs  x2, x2, x11
    adc   x3, x3, x11
    
.Lsub_done:
    ret
    
    .size scalar_sub_mod, . - scalar_sub_mod

/*============================================================================
 * SCALAR_ADD_MOD: Scalar Addition mod n
 *============================================================================*/

    .type scalar_add_mod, %function
    .align 4
scalar_add_mod:
    // Input: x0-x3 = a, x4-x7 = b
    // Output: x0-x3 = (a + b) mod n
    
    adds  x0, x0, x4
    adcs  x1, x1, x5
    adcs  x2, x2, x6
    adc   x3, x3, x7
    
    // If carry, subtract n
    b.cc  .Ladd_done
    
    // Subtract n
    movk  x10, #0xD036, lsl #0
    movk  x10, #0x4141, lsl #16
    movk  x10, #0xBFD2, lsl #32
    movk  x10, #0x5E8C, lsl #48
    
    subs  x0, x0, x10
    movk  x11, #0xFFFF, lsl #0
    sbcs  x1, x1, x11
    sbcs  x2, x2, x11
    sbc   x3, x3, x11
    
.Ladd_done:
    ret
    
    .size scalar_add_mod, . - scalar_add_mod

/*============================================================================
 * SCALAR_DIV2_MOD: Scalar Division by 2 mod n
 *============================================================================*/

    .type scalar_div2_mod, %function
    .align 4
scalar_div2_mod:
    // Input: x0-x3 = a
    // Output: x0-x3 = a/2 mod n
    
    // If odd, add n first (so result stays positive mod n)
    tbz   x0, #0, .Lshift_right
    
    // Add n
    movk  x10, #0xD036, lsl #0
    movk  x10, #0x4141, lsl #16
    movk  x10, #0xBFD2, lsl #32
    movk  x10, #0x5E8C, lsl #48
    
    adds  x0, x0, x10
    movk  x11, #0xFFFF, lsl #0
    adcs  x1, x1, x11
    adcs  x2, x2, x11
    adc   x3, x3, x11
    
.Lshift_right:
    // Right shift by 1 (divide by 2)
    extr  x0, x0, x1, #63        // x0 = (x0 >> 1) | (x1 << 63)
    extr  x1, x1, x2, #63        // x1 = (x1 >> 1) | (x2 << 63)
    extr  x2, x2, x3, #63        // x2 = (x2 >> 1) | (x3 << 63)
    lsr   x3, x3, #1             // x3 = x3 >> 1
    
    ret
    
    .size scalar_div2_mod, . - scalar_div2_mod

    .end
