/**
 * HASH_LOOKUP: HH_INLINE Hash Table Lookup
 * 
 * Find entry by label in HH_INLINE direct-mapped hash table.
 * 
 * Memory Layout:
 *   HH_INLINE: [0x7100_0000_0000_0000, 0x7102_0000_0000_0000) - 512 TiB
 *   Entry size: 16 bytes (label + scalar_data)
 * 
 * Input:  x0  = label (64-bit hash key)
 *         x1  = hash_mask (slot mask)
 * Output: x0  = scalar_data if found, 0 if not found
 *         x1  = entry address if found, 0 if not found
 * 
 * Instruction count: ~8-12 (fast path)
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global hash_lookup
    .global hh_inline_lookup
    .global hh_ovf_lookup

/*============================================================================
 * HASH_LOOKUP: Main Lookup Routine
 *============================================================================*/

    .type hash_lookup, %function
    .align 4
hash_lookup:
    //==============================================
    // Step 1: Compute slot address (4 instructions)
    //==============================================
    // x0 = label (key)
    // x1 = hash_mask (slot mask)
    
    and   x2, x0, x1              // 1: Hash label to slot index
    lsl   x2, x2, #4              // 2: Multiply by 16 (entry size)
    
    // Add HH_INLINE base: 0x7100_0000_0000_0000
    movk  x3, #0x7100, lsl #48   // 3: Base high bits
    add   x2, x2, x3              // 4: Full address
    
    //==============================================
    // Step 2: Load and compare (3 instructions)
    //==============================================
    
    ldp   x3, x4, [x2]            // 5-6: Load [label, scalar] from slot
    
    // Check if slot is empty (label = 0)
    cbz   x3, .Lnot_found         // 7: Empty slot = not found
    
    //==============================================
    // Step 3: Compare labels (2 instructions)
    //==============================================
    
    cmp   x3, x0                  // 8: Compare slot label with target
    b.ne  .Lcheck_overflow        // 9: Not match, check overflow
    
    //==============================================
    // Found: Return scalar data (3 instructions)
    //==============================================
    
    mov   x0, x4                  // 10: Return scalar_data
    mov   x1, x2                  // 11: Return entry address
    ret                            // 12: Return (fast path: 12 inst)
    
.Lnot_found:
    //==============================================
    // Not in table, return failure (2 instructions)
    //==============================================
    mov   x0, #0                  // 13: Return 0 (not found)
    mov   x1, #0                  // 14: Return 0 address
    ret
    
.Lcheck_overflow:
    //==============================================
    // Check overflow chain (HH_OVF)
    //==============================================
    // x0 = target label (still in place)
    // x2 = slot address
    // x3 = existing label at slot
    
    // Call overflow chain scanner
    mov   x5, x2                  // 15: Save slot address
    mov   x2, x3                  // 16: Pass existing label (chain head)
    bl    hh_ovf_lookup           // 17: Scan overflow chain
    
    // Result already in x0, x1
    ret
    
    .size hash_lookup, . - hash_lookup

/*============================================================================
 * HH_INLINE_LOOKUP: Fast inline lookup (no overflow check)
 * 
 * Instruction count: 8 instructions (fastest path)
 *============================================================================*/

    .type hh_inline_lookup, %function
    .align 4
hh_inline_lookup:
    // Input: x0 = label, x1 = hash_mask
    // Output: x0 = scalar, x1 = address (or 0 if not found)
    
    and   x2, x0, x1              // 1: Hash to slot
    lsl   x2, x2, #4              // 2: × 16 bytes
    movk  x3, #0x7100, lsl #48   // 3: HH_INLINE base
    add   x2, x2, x3              // 4: Full address
    
    ldp   x3, x4, [x2]            // 5-6: Load entry
    
    cmp   x3, x0                  // 7: Compare labels
    csel  x0, x4, xzr, eq         // 8: x0 = scalar if match, else 0
    csel  x1, x2, xzr, eq         // 9: x1 = addr if match, else 0
    ret
    
    .size hh_inline_lookup, . - hh_inline_lookup

/*============================================================================
 * HH_OVF_LOOKUP: Overflow Chain Lookup
 * 
 * Scan overflow chain for matching label.
 * Chain length bounded by OVF_CHAIN_VISIT = 6.
 * 
 * Input:  x0 = target label
 *         x2 = chain head pointer
 * Output: x0 = scalar if found, 0 if not
 *         x1 = entry address if found, 0 if not
 *============================================================================*/

    .type hh_ovf_lookup, %function
    .align 4
hh_ovf_lookup:
    // x0 = target label
    // x2 = chain head (pointer to first overflow entry)
    
    mov   x3, x2                  // 1: Current node = chain head
    mov   x4, #0                  // 2: Initialize counter
    
.Lovf_scan_loop:
    cmp   x4, #6                  // 3: Check chain length limit
    b.ge  .Lovf_not_found         // 4: Chain too long = not found
    
    // Load entry from current node
    ldp   x5, x6, [x3]            // 5-6: Load [label, scalar]
    
    cmp   x5, x0                  // 7: Compare label
    b.eq  .Lovf_found             // 8: Match found
    
    // Move to next node in chain
    ldr   x3, [x3, #16]           // 9: Load next pointer (offset +16)
    cbnz  x3, .Lovf_scan_loop     // 10: Continue if more entries
    b     .Lovf_not_found
    
.Lovf_found:
    mov   x0, x6                  // 11: Return scalar
    mov   x1, x3                  // 12: Return address
    ret
    
.Lovf_not_found:
    mov   x0, #0                  // 13: Return 0
    mov   x1, #0                  // 14: Return 0
    ret
    
    .size hh_ovf_lookup, . - hh_ovf_lookup

    .end
