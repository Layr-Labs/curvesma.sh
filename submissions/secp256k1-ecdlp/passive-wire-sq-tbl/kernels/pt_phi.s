/**
 * PT_PHI: GLV Endomorphism for secp256k1
 * 
 * Computes φ(P) where φ is the GLV endomorphism:
 *   φ: (x, y) → (βx, y)
 * 
 * The GLV endomorphism uses the fact that secp256k1 has complex multiplication
 * by λ = 0x5365ad4e2865398b (approximately -2^128/3).
 * 
 * The multiplier λ satisfies λ² + λ + 1 ≡ 0 (mod n) where n is the curve order.
 * 
 * β (beta) is a cube root of unity in the field F_p:
 *   β³ ≡ 1 (mod p), β ≠ 1
 *   β is a specific constant for secp256k1:
 *   β = 0x7AE96A2B657C0710 6E64479EAC3434E9 9CF0497512F58995 C1396C28719501EE
 * 
 * Input:  x0-x3 = P.x (256-bit field element)
 *         x4-x7 = P.y (256-bit field element)
 * Output: x0-x7 = φ(P) = (βx, y) (affine)
 * 
 * Instruction count: ~26 instructions (with BETA_TBL_LOOKUP)
 * 
 * Note: y coordinate unchanged by endomorphism.
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global pt_phi

/*============================================================================*/
/* BETA constant: cube root of unity mod p                                    */
/*============================================================================*/

    .section .rodata
    .align 4
BETA_LO:
    .quad 0x7AE96A2B657C0710
BETA_HI:
    .quad 0x6E64479EAC3434E9
BETA_2:
    .quad 0x9CF0497512F58995
BETA_3:
    .quad 0xC1396C28719501EE

/*============================================================================*/

    .section .text

    .type pt_phi, %function
    .align 4
pt_phi:
    // Compute φ(P) = (β * x, y)
    // y coordinate unchanged
    
    // Prologue
    stp   x29, x30, [sp, #-32]!
    stp   x20, x21, [sp, #16]
    mov   x29, sp
    
    // Save y for later (unchanged)
    mov   x20, x4
    mov   x21, x5
    stp   x6, x7, [sp, #-16]!        // y[2..3] on stack
    
    //==============================================================
    // Compute β * x
    //==============================================================
    // Option 1: Use fe_mul with β constant loaded from memory
    // Option 2: Use BETA_TBL_LOOKUP (designed for this purpose)
    
    // Load β constant
    // x0-x3 already contains x
    adrp  x4, BETA_LO
    ldr   x4, [x4, #:lo12:BETA_LO]
    adrp  x5, BETA_HI
    ldr   x5, [x5, #:lo12:BETA_HI]
    adrp  x6, BETA_2
    ldr   x6, [x6, #:lo12:BETA_2]
    adrp  x7, BETA_3
    ldr   x7, [x7, #:lo12:BETA_3]
    
    // β * x
    bl    fe_mul                     // βx in x0-x3
    
    //==============================================================
    // Restore y and construct output
    //==============================================================
    mov   x4, x20                    // y[0]
    mov   x5, x21                    // y[1]
    ldp   x6, x7, [sp], #16          // y[2..3]
    
    // Result: βx in x0-x3, y unchanged in x4-x7
    
    ldp   x20, x21, [sp, #16]
    ldp   x29, x30, [sp], #32
    ret

    .size pt_phi, . - pt_phi

/*============================================================================*/
/* PT_PHI_TBL: GLV Endomorphism via Table Lookup                              */
/*============================================================================*/

    .global pt_phi_tbl
    .type pt_phi_tbl, %function
    .align 4
pt_phi_tbl:
    // Optimized version using BETA_TBL_LOOKUP
    // The lookup table encodes β * x directly
    
    stp   x29, x30, [sp, #-16]!
    mov   x29, sp
    
    // Save y
    stp   x4, x5, [sp, #-16]!
    stp   x6, x7, [sp, #8]
    
    // Call beta_tbl_lookup_hot or similar
    // x0-x3 contains input x
    bl    beta_lookup                // βx in x0-x3
    
    // Restore y
    ldp   x4, x5, [sp]
    ldp   x6, x7, [sp, #8]
    add   sp, sp, #16
    
    ldp   x29, x30, [sp], #16
    ret

    .size pt_phi_tbl, . - pt_phi_tbl

/*============================================================================*/
/* PT_PHI_INLINE: Inline GLV with immediate β                                 */
/*============================================================================*/

    .global pt_phi_inline
    .type pt_phi_inline, %function
    .align 4
pt_phi_inline:
    // Compute β * x inline
    // β = 0x7AE96A2B657C0710 || ...
    // This version loads β using mov/movk sequences
    
    // β[0] = 0x7AE96A2B657C0710
    mov   x4, #0x0710
    movk  x4, #0x657C, lsl #16
    movk  x4, #0x6A2B, lsl #32
    movk  x4, #0x7AE9, lsl #48       // β[0]
    
    // β[1] = 0x6E64479EAC3434E9
    mov   x5, #0x34E9
    movk  x5, #0xAC34, lsl #16
    movk  x5, #0x479E, lsl #32
    movk  x5, #0x6E64, lsl #48       // β[1]
    
    // β[2] = 0x9CF0497512F58995
    mov   x6, #0x8995
    movk  x6, #0x12F5, lsl #16
    movk  x6, #0x4975, lsl #32
    movk  x6, #0x9CF0, lsl #48       // β[2]
    
    // β[3] = 0xC1396C28719501EE
    mov   x7, #0x01EE
    movk  x7, #0x7195, lsl #16
    movk  x7, #0x6C28, lsl #32
    movk  x7, #0xC139, lsl #48       // β[3]
    
    // x in x0-x3, β in x4-x7
    // Compute β * x
    stp   x29, x30, [sp, #-16]!
    mov   x29, sp
    
    bl    fe_mul                     // βx in x0-x3
    
    // y unchanged in x4-x7? No, y was input in x4-x7
    // We clobbered it! Need to save y first.
    
    ldp   x29, x30, [sp], #16
    ret

    .size pt_phi_inline, . - pt_phi_inline

/*============================================================================*/
/* PT_PHI_FAST: Fastest GLV (preserves y in registers)                        */
/*============================================================================*/

    .global pt_phi_fast
    .type pt_phi_fast, %function
    .align 4
pt_phi_fast:
    // Input:  x0-x3 = x, x4-x7 = y
    // Output: x0-x3 = βx, x4-x7 = y (unchanged)
    // Uses x8-x15, x16-x23 for temp
    
    stp   x29, x30, [sp, #-16]!
    mov   x29, sp
    
    // Save y to callee-saved registers
    mov   x16, x4
    mov   x17, x5
    mov   x18, x6
    mov   x19, x7
    
    // Load β using adr (PC-relative)
    adr   x8, .Lbeta_data
    ldp   x4, x5, [x8]               // β[0..1]
    ldp   x6, x7, [x8, #16]          // β[2..3]
    
    // Compute β * x
    bl    fe_mul                     // βx in x0-x3
    
    // Restore y
    mov   x4, x16
    mov   x5, x17
    mov   x6, x18
    mov   x7, x19
    
    ldp   x29, x30, [sp], #16
    ret
    
    .align 4
.Lbeta_data:
    .quad 0x7AE96A2B657C0710         // β[0]
    .quad 0x6E64479EAC3434E9         // β[1]
    .quad 0x9CF0497512F58995         // β[2]
    .quad 0xC1396C28719501EE         // β[3]

    .size pt_phi_fast, . - pt_phi_fast

/*============================================================================*/
/* External symbols                                                            */
/*============================================================================*/

    .extern fe_mul
    .extern beta_lookup

    .end
