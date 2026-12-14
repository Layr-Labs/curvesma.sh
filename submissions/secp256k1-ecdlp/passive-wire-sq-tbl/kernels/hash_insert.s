/**
 * HASH_INSERT: HH_INLINE Hash Table Insertion
 * 
 * Insert (label, scalar_data) into HH_INLINE direct-mapped hash table.
 * Uses CAS (Compare-and-Swap) atomic for lock-free insertion.
 * 
 * Memory Layout:
 *   HH_INLINE: [0x7100_0000_0000_0000, 0x7102_0000_0000_0000) - 512 TiB
 *   Entry size: 8 bytes (label) + 8 bytes (scalar_data) = 16 bytes
 *   Slots: 2^46 entries × 16 bytes
 * 
 * Input:  x0  = label (64-bit hash key)
 *         x1  = scalar_data (scalar coefficient)
 *         x2  = hash_mask (slot mask)
 * Output: x0  = 0 on success, 1 on collision (caller handles via HH_OVF)
 *         x1  = existing label on collision
 * 
 * Instruction count: ~10-15 (calls HH_OVF on collision)
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global hash_insert
    .global hh_inline_insert

/*============================================================================
 * HASH_INSERT: Main Insertion Routine
 *============================================================================*/

    .type hash_insert, %function
    .align 4
hash_insert:
    // Prologue
    stp   x29, x30, [sp, #-32]!
    stp   x19, x20, [sp, #16]
    mov   x29, sp
    
    //==============================================
    // Step 1: Compute slot address (4 instructions)
    //==============================================
    // x0 = label (key)
    // x2 = hash_mask (slot mask)
    
    and   x3, x0, x2              // 1: Hash label to slot index
    lsl   x3, x3, #4              // 2: Multiply by 16 (entry size)
    
    // Add HH_INLINE base: 0x7100_0000_0000_0000
    movk  x4, #0x7100, lsl #48    // 3: Base high bits
    add   x3, x3, x4              // 4: Full address
    
    //==============================================
    // Step 2: Prepare entry for insertion (2 instructions)
    //==============================================
    
    mov   x19, x0                 // 5: Save original label
    mov   x20, x1                 // 6: Save scalar data
    
    //==============================================
    // Step 3: Atomic CAS insertion
    //==============================================
    // CASP: 128-bit atomic compare-and-swap
    // Constraint: first register pair must be even (x4, x5)
    
    // Load current entry
    ldp   x5, x6, [x3]            // 7-8: Load current [label, scalar]
    
    // Check if slot is empty (label = 0)
    cbnz  x5, .Lcollision_check   // 9: If not empty, check collision
    
    // Slot empty - attempt CAS insertion
    // CASPA: CASP acquire-release version
    // Constraint: (x4,x5) must be even/odd pair for expected
    //             (x6,x7) must be even/odd pair for desired
    mov   x4, xzr                  // 10: Expected label = 0
    mov   x5, xzr                  // 11: Expected scalar = 0
    mov   x6, x19                  // 12: Desired label
    mov   x7, x20                  // 13: Desired scalar
    caspa x4, x5, x6, x7, [x3]    // 14: Atomic 128-bit CAS acquire-release
    
    // Check if CAS succeeded (x4 == 0 and x5 == 0)
    cmp   x4, xzr                  // 15: Check if we won the race
    ccmp  x5, xzr, #0, eq         // 16: Check second word too
    b.ne  .Lcollision_check       // 17: Lost race, check what's there
    
    //==============================================
    // Success: Slot inserted (2 instructions)
    //==============================================
    mov   x0, #0                   // 18: Return success
    b     .Linsert_done
    
.Lcollision_check:
    //==============================================
    // Step 4: Collision detection (3 instructions)
    //==============================================
    // x4 = existing label in slot (after CAS) or x5 = loaded before
    
    cmp   x5, x19                 // 16: Compare existing with our label
    b.eq  .Lduplicate             // 17: Same label = duplicate
    
    //==============================================
    // Collision: Different label in same slot
    //==============================================
    // Call HH_OVF to handle overflow chain
    mov   x0, x5                  // 18: Pass existing label
    mov   x1, x19                 // 19: Pass our label
    mov   x2, x20                 // 20: Pass our scalar
    bl    hh_ovf                   // 21: Call overflow handler
    
    mov   x0, #1                  // 22: Return collision code
    b     .Linsert_done
    
.Lduplicate:
    //==============================================
    // Duplicate: Same label already inserted
    //==============================================
    mov   x0, #2                  // 23: Return duplicate code
    
.Linsert_done:
    // Epilogue
    ldp   x19, x20, [sp, #16]
    ldp   x29, x30, [sp], #32
    ret
    
    .size hash_insert, . - hash_insert

/*============================================================================
 * HH_INLINE_INSERT: Fast-path inline insertion (no overflow)
 * 
 * Called when hash table has empty slot guaranteed.
 * Instruction count: 10 instructions (fast path)
 *============================================================================*/

    .type hh_inline_insert, %function
    .align 4
hh_inline_insert:
    // Input: x0 = label, x1 = scalar, x2 = hash_mask
    // Output: x0 = 0 on success, x1 = existing on collision
    
    and   x3, x0, x2              // 1: Hash to slot
    lsl   x3, x3, #4              // 2: × 16 bytes
    movk  x4, #0x7100, lsl #48    // 3: HH_INLINE base
    add   x3, x3, x4              // 4: Full address
    
    ldp   x5, x6, [x3]            // 5-6: Load current entry
    
    cbz   x5, .Lfast_insert       // 7: If empty, insert
    mov   x0, #1                  // 8: Return collision
    mov   x1, x5                  // 9: Return existing label
    ret
    
.Lfast_insert:
    stp   x0, x1, [x3]            // 10: Store new entry
    mov   x0, #0                  // 11: Return success
    ret
    
    .size hh_inline_insert, . - hh_inline_insert

/*============================================================================
 * Constants
 *============================================================================*/

    .section .rodata
    .align 4

HH_INLINE_BASE:
    .quad 0x0000710000000000
    
HH_INLINE_MASK:
    .quad 0x00003FFFFFFFFFFF    // 2^46 - 1 (slot mask)
    
    .end
