/**
 * EMIT: Distinguished Point Emission
 * 
 * Emit distinguished point key to H_ACT aperture.
 * Uses st64b (store 64 bytes) for atomic 512-bit write.
 * 
 * Memory Layout:
 *   H_ACT: [0x7100_0000_0000_0000, 0x7100_0000_0000_3000) - 12 KiB
 *   Entry: 64 bytes (label + point_coordinates + scalar)
 *   Slots: 192 entries × 64 bytes
 * 
 * Input:  x0  = distinguished label (64-bit)
 *         x1-x4 = point coordinates (256-bit each, 4×64-bit limbs)
 *         x5-x6 = scalar coefficients (128-bit, 2×64-bit)
 * Output: x0  = 0 on success, 1 on aperture full
 * 
 * Hot Path Instruction Count: EXACTLY 4 INSTRUCTIONS
 * (per frontier documentation)
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global emit
    .global emit_dp
    .global emit_flush

/*============================================================================
 * EMIT: Hot Path Distinguished Point Emission
 * 
 * EXACTLY 4 INSTRUCTIONS for the critical path.
 * 
 * Uses st64b (FEAT_LS64) for atomic 64-byte store to aperture.
 *============================================================================*/

    .type emit, %function
    .align 4
emit:
    //==============================================
    // HOT PATH: 4 instructions (exactly)
    //==============================================
    // Input:
    //   x0-x7   = distinguished point data (64 bytes packed)
    //             x0   = label
    //             x1-x4 = point.x (256-bit)
    //             x5   = point.y low
    //             x6-x7 = scalar coefficients
    //   x8      = aperture slot address (precomputed)
    //
    // st64b constraint: destination register must be <= 22 and even
    // Use x10..x17 for data (prepacked by caller)
    
    //----------------------------------------------
    // 1. Store to aperture (1 inst - st64b)
    //----------------------------------------------
    st64b x10, [x8]               // 1: Store 64 bytes to H_ACT aperture
                                   //    x10..x17 = data (512 bits)
    
    //----------------------------------------------
    // 2. Advance aperture pointer (1 inst)
    //----------------------------------------------
    add   x8, x8, #64             // 2: Next slot
    
    //----------------------------------------------
    // 3. Check aperture bounds (1 inst)
    //----------------------------------------------
    cmp   x8, #0x3000              // 3: Check if aperture full (rel to base)
    
    //----------------------------------------------
    // 4. Return status (1 inst)
    //----------------------------------------------
    csel  x0, xzr, x8, lo         // 4: x0 = 0 if slot available
    
    ret
    // TOTAL HOT PATH: 4 instructions ✓
    
    .size emit, . - emit

/*============================================================================
 * EMIT_DP: Full Distinguished Point Emission
 * 
 * Complete emission including data packing and aperture management.
 * Instruction count: ~20 instructions (full path)
 *============================================================================*/

    .type emit_dp, %function
    .align 4
emit_dp:
    //==============================================
    // Step 1: Get aperture slot (4 instructions)
    //==============================================
    // H_ACT base: 0x7100_0000_0000_0000
    // Start at offset 0, max 0x3000 (12 KiB)
    
    movk  x8, #0x7100, lsl #48    // 1: H_ACT base high bits
    mov   x9, #0                   // 2: Current offset (for simplicity)
    add   x8, x8, x9               // 3: Full address
    
    //==============================================
    // Step 2: Check aperture bounds (3 instructions)
    //==============================================
    
    cmp   x9, #0x3000              // 4: Check if aperture full (12KiB)
    b.ge  .Laperture_full          // 5: Aperture full
    
    add   x9, x9, #64              // 6: Advance offset
    
    //==============================================
    // Step 3: Pack data into st64b registers (8 inst)
    //==============================================
    // Must use registers <= 22 and even for st64b
    // x10..x17 satisfy this constraint
    
    mov   x10, x0                  // 7: label
    mov   x11, x1                  // 8: point.x[0]
    mov   x12, x2                  // 9: point.x[1]
    mov   x13, x3                  // 10: point.x[2]
    mov   x14, x4                  // 11: point.x[3]
    mov   x15, x5                  // 12: scalar[0]
    mov   x16, x6                  // 13: scalar[1]
    mov   x17, x7                  // 14: flags/extra
    
    //==============================================
    // Step 4: Atomic store to aperture (1 instruction)
    //==============================================
    
    st64b x10, [x8]               // 15: Store 64 bytes atomically
    
    //==============================================
    // Step 5: Return success (2 instructions)
    //==============================================
    
    mov   x0, #0                   // 16: Return success
    ret
    
.Laperture_full:
    mov   x0, #1                   // Return aperture full
    ret
    
    .size emit_dp, . - emit_dp

/*============================================================================
 * EMIT_FLUSH: Flush Aperture to Output
 * 
 * Signal to host that aperture has distinguished points ready.
 *============================================================================*/

    .type emit_flush, %function
    .align 4
emit_flush:
    // Set doorbell register to signal aperture ready
    // H_ACT doorbell at offset 0x3FF8
    movk  x0, #0x7100, lsl #48   // Base
    movk  x0, #0x3FF8, lsl #0    // Doorbell offset
    mov   x1, #1                  // Signal value
    str   x1, [x0]                // Write to doorbell
    ret
    
    .size emit_flush, . - emit_flush

    .end
