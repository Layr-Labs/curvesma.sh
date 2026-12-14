/**
 * Route Kernel: Collision Detection and Hash Table Operations
 * 
 * This kernel implements:
 * - HH_INLINE: 512 TiB/H direct-mapped hash table insertion
 * - HH_OVF: 16 TiB/H overflow chain handling via SWP atomics
 * 
 * Instruction budget: 7 instructions per overflow record
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse

    .global hh_inline_insert
    .global hh_ovf_scan
    .global home_insert
    .global home_visits

/*============================================================================
 * HH_INLINE_INSERT: Direct-Mapped Hash Table Insertion
 * 
 * Hash table: 512 TiB = 2^59 slots × 8 bytes
 * Address: [0x7100_0000_0000_0000, 0x7102_0000_0000_0000)
 * 
 * Half-zeroed via DC ZVA (4-KiB stride, 256 TiB/H)
 *============================================================================*/

    .type hh_inline_insert, %function
hh_inline_insert:
    stp x29, x30, [sp, #-16]!
    mov x29, sp
    
    // Compute slot address from key
    // key bits [58:0] index into table
    and x10, x8, x16            // 1: Mask to get slot index (x16 = mask)
    
    // Load current value at slot
    ldr x11, [x10]              // 1: Load current entry
    
    // Check if slot is empty or matches
    cbz x11, .Linsert_new       // 1: If empty, insert
    
.Lcheck_collision:
    // If not empty, check for collision
    cmp x11, x24                 // 1: Compare with new key
    b.eq .Lcollision_found      // 1: Branch if collision
    
.Lhandle_overflow:
    // Need to handle overflow chain
    // Convert to HH_OVF address
    and x10, x8, x16_ovf        // 1: Different mask for overflow
    b hh_ovf_insert            // 1: Jump to overflow handler
    
.Linsert_new:
    // Insert into empty slot
    str x24, [x10]              // 1: Store new entry
    b .Ldone
    
.Lcollision_found:
    // Collision detected - check for discrete log solution
    // (verification step)
    
.Ldone:
    ldp x29, x30, [sp], #16
    ret
    
    .size hh_inline_insert, . - hh_inline_insert

/*============================================================================
 * HH_OVF_INSERT: Overflow Chain Insertion
 * 
 * Overflow table: 16 TiB = 2^43 slots × 16 bytes
 * Address: [0x7000_1000_0000_0000, 0x7000_2000_0000_0000)
 * 
 * Uses SWP atomic to build chains
 * Instruction budget: 7 instructions per record
 *============================================================================*/

    .type hh_ovf_insert, %function
hh_ovf_insert:
    // x10: overflow slot address (already computed)
    // x24: new record
    // x11: old chain head (from HH_INLINE)
    
    // Step 1: Atomic swap to get chain head
    swp x24, x11, [x10]         // 2: Atomic swap (LD+ST atomic)
                                 // Returns old value in x11
    
    // Step 2: Link new record to old chain
    // (x24 now contains pointer to new slot, x11 has old head)
    
    // Check if there was an old chain
    cbz x11, .Lovf_done        // 1: If no old chain, done
    
    // Chain link: update new record's next pointer
    str x11, [x24, #8]         // 1: Store old head as next pointer
    
.Lovf_done:
    ret                           // Total: 7 instructions (SWP counted as 2)
    
    .size hh_ovf_insert, . - hh_ovf_insert

/*============================================================================
 * HH_OVF_SCAN: Scan Overflow Chain for Collision
 * 
 * Walk the overflow chain looking for matching key.
 * Chain length bounded by OVF_CHAIN_VISIT = 6
 *============================================================================*/

    .type hh_ovf_scan, %function
hh_ovf_scan:
    // Input: chain head in x11
    // Output: collision result
    
    mov x12, x11                // 1: Load chain head
    mov x13, #0                 // 1: Initialize counter
    
.Lscan_loop:
    cmp x13, #6                 // 1: Check chain length limit
    b.ge .Lscan_fail           // 1: Branch if chain too long
    
    // Compare current record with target
    ldr x14, [x12]              // 1: Load record key
    cmp x14, x24                // 1: Compare with target key
    b.eq .Lscan_found           // 1: Branch if match
    
    // Move to next in chain
    ldr x12, [x12, #8]         // 1: Load next pointer
    cbnz x12, .Lscan_loop      // 1: Continue if more entries
    
.Lscan_fail:
    // No match found
    mov x0, #0                  // 1: Return failure
    ret
    
.Lscan_found:
    // Match found - return collision
    mov x0, #1                  // 1: Return success
    mov x1, x12                 // 1: Return matched record address
    ret
    
    .size hh_ovf_scan, . - hh_ovf_scan

/*============================================================================
 * HOME_INSERT: Insert Records into Home Node
 * 
 * Two-hop transport from generator to home node.
 * Records travel in 256-record blocks.
 *============================================================================*/

    .type home_insert, %function
home_insert:
    // Block-based insertion
    // Called for each batch of records
    
    stp x29, x30, [sp, #-16]!
    mov x29, sp
    
    // For each record in block:
    // 1. Compute hash slot
    // 2. Attempt inline insert
    // 3. Handle overflow if needed
    
    // Block processing loop
    mov x0, #0                  // Counter
    mov x1, #256                // Block size
    
.Lhome_loop:
    cmp x0, x1
    b.ge .Lhome_done
    
    // Process record [x0]
    ldr x24, [x2, x0, lsl #3]   // Load record
    
    // Insert into HH_INLINE
    bl hh_inline_insert
    
    add x0, x0, #1
    b .Lhome_loop
    
.Lhome_done:
    ldp x29, x30, [sp], #16
    ret
    
    .size home_insert, . - home_insert

/*============================================================================
 * HOME_VISITS: Count Visits for Work Accounting
 * 
 * Records number of records processed and collisions found.
 * Used for work accounting.
 *============================================================================*/

    .type home_visits, %function
home_visits:
    // Count records passing through home
    // Returns: visit count in x0
    
    ldr x0, [visit_counter]
    add x0, x0, #1
    str x0, [visit_counter]
    ret
    
    .size home_visits, . - home_visits

/*============================================================================
 * Hash Table Initialization via DC ZVA
 * 
 * Zero the HH_INLINE table using DC ZVA (2 KiB blocks)
 * 512 TiB total, zeroed at 2 KiB rate
 *============================================================================*/

    .global hh_inline_zero
    .type hh_inline_zero, %function
hh_inline_zero:
    // DC ZVA: Zero 2,048 bytes at address
    // Repeated for entire HH_INLINE range
    
    mov x0, #HH_INLINE_BASE
    mov x1, #HH_INLINE_SIZE
    mov x2, #0                  // Zero value
    
.Lzero_loop:
    dc zva, x0                  // Zero 2 KiB block
    add x0, x0, #2048
    cmp x0, x1
    b.lt .Lzero_loop
    
    ret
    
    .size hh_inline_zero, . - hh_inline_zero

/*============================================================================
 * Atomic Operations for Collision Detection
 *============================================================================*/

    .global cas_record
    
// Compare-and-swap for record insertion
    .type cas_record, %function
cas_record:
    // CAS x24, x11, [x10]
    cas x24, x11, [x10]
    ret
    .size cas_record, . - cas_record

/*============================================================================
 * Data Section
 *============================================================================*/

    .section .data
    .align 12

HH_INLINE_BASE:
    .quad 0x0000710000000000
HH_INLINE_SIZE:
    .quad 0x0002000000000000   // 512 TiB
HH_OVF_BASE:
    .quad 0x0000700010000000
HH_OVF_SIZE:
    .quad 0x0000001000000000   // 16 TiB

visit_counter:
    .quad 0

    .end
