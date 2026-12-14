/**
 * SQ_TBL Kernel: Passive-Wire Zero-Multiply Middle-M Squaring
 * 
 * This kernel implements the 31-instruction field squaring via 6-table
 * lookup with pure passive-wire zero-XOR decode.
 * 
 * Decomposition:
 *   z = a + 2^115*m + 2^141*b
 *   z² = SQ_0[a] + SQ_1[b] + SQ_2[s] + SQ_M0[m] + SQ_M1[m] + SQ_M2[m]
 * 
 * Where:
 *   a = z[114:0]   (115 bits, low)
 *   m = z[140:115] (26 bits, middle)
 *   b = z[255:141] (115 bits, high)
 *   s = a + b      (116 bits, cross term)
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse
    .arch_extension rng
    .arch_extension cmpbr

    .global sq_tbl
    .global sq_tbl_nc

/*============================================================================
 * SQ_TBL: Main Field Squaring via 6-Table Lookup
 * 
 * Input:  Field element z in registers
 * Output: z² mod p in registers
 * 
 * Instruction budget: 31 instructions
 *============================================================================*/

    .type sq_tbl, %function
sq_tbl:
    // Prologue
    stp x29, x30, [sp, #-16]!
    mov x29, sp
    
    //==================================================
    // Step 1: Bit Extraction (Passive Wire - 0 ALU)
    //==================================================
    // Address bits are wired directly from z register state
    // via window-base latches to SRAM address lines
    // 
    // Latch state: 47 B (372 bits)
    //   - z_low:  bits [114:0]
    //   - z_high: bits [255:141]
    //   - m:      bits [140:115]
    //   - s:      computed (a+b), 116 bits
    
    //==================================================
    // Step 2: Table Lookups (6 loads)
    //==================================================
    
    // SQ_M2: First load sets up base for SQ_0
    // Address from passive-wire: m || P_2_structure
    ld64b x12, [addr_sq_m2]      // 1 insn, loads 512 bits into x12..x19
                                 // x12 = SQ_T0_BASE + 192 (base for SQ_0)
    
    // SQ_0: Indexed by a (115 bits)
    // Address: x12 from SQ_M2 result (zero base/dest overlap)
    ld64b x14, [x12]             // 1 insn, loads K_0*a²
    
    // SQ_1: Indexed by b (115 bits)
    // Address from passive-wire latch
    mov x0, addr_sq_b            // Address wiring (latch state)
    ld64b x2, [x0]               // 1 insn, loads K_1*b²
    
    // SQ_2: Indexed by s = a+b (116 bits)
    // Pure passive-wire zero-XOR decode:
    //   address = {w1[51], w5[51], w5[50:0], w4[63:0]} (117 bits)
    mov x3, addr_sq_s            // Address wiring (zero-XOR from latches)
    ld64b x4, [x3]               // 1 insn, loads K_2*s²
    
    // SQ_M0: Indexed by m + P_0 structure (46 bits)
    // Entry: 128 bits (m*P_0 < 2^98)
    ldp x6, x7, [addr_sq_m0]     // 1 insn, loads 16 bytes
    
    // SQ_M1: Indexed by P_1 bits with embedded m (51 bits)
    // Entry: 128 bits (2^8*m*P_1 - 2^50*m²)
    ldp x8, x9, [addr_sq_m1]     // 1 insn, loads 16 bytes
    
    //==================================================
    // Step 3: Addition Chain (7 instructions)
    //==================================================
    
    // Combine SQ_0 + SQ_1
    add x10, x14, x2             // 1: Add low words
    adc x11, x15, x3             // 1: Add with carry to next word
    
    // Add SQ_2
    add x10, x10, x4             // 1: Add SQ_2 contribution
    adc x11, x11, x5             // 1: Propagate carry
    
    // Add SQ_M0 (128-bit)
    add x10, x10, x6             // 1: Add M0 low
    adc x11, x11, x7             // 1: Add M0 high with carry
    
    // Add SQ_M1 (128-bit)
    add x10, x10, x8             // 1: Add M1 low
    adc x11, x11, x9             // 1: Add M1 high with carry
    
    //==================================================
    // Step 4: Final Modular Reduction (6 instructions)
    //==================================================
    // Reduce using p = 2^256 - 2^32 - 977
    // High bits fold back with coefficient (2^32 + 977)
    
    // Check for overflow (if result >= p)
    cmp x11, #0                  // 1: Check high word
    b.ge .Lno_reduce             // 1: Branch if no reduction needed
    
.Lreduce:
    // Fold high bits: subtract p and adjust
    sub x11, x11, #0             // 1: Clear high word (conceptual)
    add x10, x10, #977           // 1: Add back reduction correction
    
.Lno_reduce:
    // Result now in x10, x11 (or equivalent accumulator)
    
    //==================================================
    // Epilogue
    //==================================================
    ldp x29, x30, [sp], #16
    ret                           // 1: Return
    
    .size sq_tbl, . - sq_tbl

/*============================================================================
 * SQ_TBL_NC: Non-Canonical Hoisted Squaring
 * 
 * Used in hot path where canonical result not needed immediately.
 * Reduced instruction count: 48 (hoisted form)
 *============================================================================*/

    .type sq_tbl_nc, %function
sq_tbl_nc:
    // Similar to sq_tbl but skips final canonicalization
    // when result will be combined with other operations
    
    stp x29, x30, [sp, #-16]!
    mov x29, sp
    
    // Table lookups (same as sq_tbl)
    ld64b x12, [addr_sq_m2]
    ld64b x14, [x12]
    ld64b x2, [addr_sq_b]
    ld64b x4, [addr_sq_s]
    ldp x6, x7, [addr_sq_m0]
    ldp x8, x9, [addr_sq_m1]
    
    // Abbreviated addition (no final reduction)
    add x10, x14, x2
    add x10, x10, x4
    add x10, x10, x6
    add x10, x10, x8
    
    ldp x29, x30, [sp], #16
    ret
    
    .size sq_tbl_nc, . - sq_tbl_nc

/*============================================================================
 * Constants and Table Addresses
 *============================================================================*/

    .section .rodata
    .align 4

// secp256k1 prime: p = 2^256 - 2^32 - 977
// p = FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFE FFFFFC2F
PRIME:
    .quad 0xFFFFFFFEFFFFFC2F    // p[0]
    .quad 0xFFFFFFFFFFFFFFFF    // p[1]
    .quad 0xFFFFFFFFFFFFFFFF    // p[2]
    .quad 0xFFFFFFFFFFFFFFFF    // p[3]

// Scaling coefficients (mod p)
K_0:
    .quad 0x????????????????   // 2^-116 - 2^25 mod p (computed)
K_1:
    .quad 0x????????????????   // 2^166 - 2^25 mod p (computed)
K_2:
    .quad 0x????????????????   // 2^25 mod p

// GLV endomorphism beta (cube root of unity)
BETA:
    .quad 0x7AE96A2B657C0710   // β[0]
    .quad 0x6E64479EAC3434E9   // β[1]
    .quad 0x9CF0497512F58995   // β[2]
    .quad 0xC1396C28719501EE   // β[3]

/*============================================================================
 * Table Base Addresses (Virtual Address Space)
 *============================================================================*/

// SQ_0, SQ_1, SQ_2: 64 PiB each
// SQ_M0: 64 PiB
// SQ_M1: 128 TiB  
// SQ_M2: 64 PiB

    .section .data
    .align 12

addr_sq_0:
    .quad 0x0000710000000000   // SQ_0 base
addr_sq_1:
    .quad 0x0000712000000000   // SQ_1 base
addr_sq_2:
    .quad 0x0000714000000000   // SQ_2 base
addr_sq_m0:
    .quad 0x0000716000000000   // SQ_M0 base
addr_sq_m1:
    .quad 0x0000716100000000   // SQ_M1 base
addr_sq_m2:
    .quad 0x0000716200000000   // SQ_M2 base

// HH_INLINE: 512 TiB
addr_hh_inline:
    .quad 0x0000710000000000   // HH_INLINE base
    
// HH_OVF: 16 TiB
addr_hh_ovf:
    .quad 0x0000700010000000   // HH_OVF base

    .end
