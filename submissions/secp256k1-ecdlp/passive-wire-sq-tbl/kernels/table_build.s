// ============================================================
// table_build.s - Table construction for secp256k1 ECDLP
// ============================================================
// Build SQ_0, SQ_1, SQ_2, SQ_M*, and window tables
// Preprocessing phase called before solver runs
// ~200-500 instructions depending on optimization level

#include "macros.s"

// ============================================================
// Table Structure Overview:
// ============================================================
// SQ_* tables contain precomputed point multiplication masks
// Each entry: 64 bytes (affine point x, y in Montgomery form)
// 
// WBASE/WINC: Window tables for scalar multiplication
// 4-bit windows: 16 entries × 64 windows × 64B = 64 KiB
// 
// GLV splitting optimizes scalar multiplication into ±k1, ±k2
// ============================================================

// ============================================================
// Kernel: table_build_all
// Build all tables for distinguished point iteration
// ============================================================
// Parameters:
//   x0: void *table_base       - base address for tables
//   x1: uint64_t flags         - build flags (which tables)
// Returns:
//   x0: int status             - 0 = success
// Clobbers: x0-x7, callee-saved
// ============================================================

BEGIN_FUNC table_build_all
    
    PUSH_CALLEE_REGS
    
    mov     x19, x0                  // Save table base
    mov     x20, x1                  // Save flags
    
    // Build SQ_0 table (primary distinguished set)
    LOAD_ADDR x0, ADDR_SQ_0_START
    bl      table_build_sq0
    
    // Build SQ_1 table (first alternative)
    LOAD_ADDR x0, ADDR_SQ_1_START
    bl      table_build_sq1
    
    // Build SQ_2 table (second alternative)
    LOAD_ADDR x0, ADDR_SQ_2_START
    bl      table_build_sq2
    
    // Build SQ_M table (meta/alternative path)
    LOAD_ADDR x0, ADDR_SQ_M_START
    bl      table_build_sqm
    
    // Build window tables
    LOAD_ADDR x0, ADDR_WBASE_START
    bl      table_build_wbase
    
    LOAD_ADDR x0, ADDR_WINC_START
    bl      table_build_winc
    
    mov     x0, xzr                  // Success
    
    POP_CALLEE_REGS
    ret

END_FUNC table_build_all

// ============================================================
// Kernel: table_build_sq0
// Build SQ_0 standard table (primary distinguished points)
// ============================================================
// Parameters:
//   x0: void *sq0_base         - base address for SQ_0
// Returns:
//   void
// Clobbers: x0-x7
// ============================================================

BEGIN_FUNC table_build_sq0
    
    PUSH_CALLEE_REGS
    
    // SQ_0 contains multiples of weighted points
    // For each bit position i in 0..255:
    //   SQ_0[i] = G × (2^i mod n)
    // This enables fast point addition via table lookup
    
    mov     x19, x0                  // Save base
    mov     x20, #0                  // Counter
    
    // Load G (generator point)
    LOAD_ADDR x1, GLOBAL_G_x
    ldp     x2, x3, [x1, #0]         // G.x
    ldp     x4, x5, [x1, #16]
    
    LOAD_ADDR x1, GLOBAL_G_y
    ldp     x6, x7, [x1, #0]         // G.y
    
    // Entry 0: Identity or G depending on convention
    // We use G for entry 0
    stp     x2, x3, [x0, #0]         // Store G.x
    stp     x4, x5, [x0, #16]
    stp     x6, x7, [x0, #32]        // Store G.y
    // Note: y only needed for affine; Montgomery form stores x only
    
    add     x0, x0, #64              // Next entry
    add     x20, x20, #1
    
    // Build remaining entries by doubling
sq0_build_loop:
    cmp     x20, #256
    b.hs    sq0_build_done
    
    // Previous point is at x0 - 64
    sub     x1, x0, #64              // Point to previous
    
    // Double to get next: P_next = 2 × P_prev
    bl      point_double              // x1 -> x0 output
    
    add     x0, x0, #64
    add     x20, x20, #1
    b       sq0_build_loop
    
sq0_build_done:
    POP_CALLEE_REGS
    ret

END_FUNC table_build_sq0

// ============================================================
// Template macros for table building
// ============================================================

.macro BUILD_SQ_TABLE name, base_addr, multiplier
BEGIN_FUNC table_build_\name
    PUSH_CALLEE_REGS
    
    LOAD_ADDR x0, \base_addr
    mov     x19, x0
    mov     x20, #0
    
    // Initialize first entry (scaled G)
    LOAD_ADDR x1, GLOBAL_G_x
    LOAD_ADDR x2, GLOBAL_G_y
    
    // Apply multiplier scaling
    mov     x3, \multiplier
    
    // For now, store generator directly
    // Faster implementation would precompute scaled versions
    ldp     x4, x5, [x1, #0]
    ldp     x6, x7, [x1, #16]
    stp     x4, x5, [x19, #0]
    stp     x6, x7, [x19, #16]
    
    ldp     x4, x5, [x2, #0]
    ldp     x6, x7, [x2, #16]
    stp     x4, x5, [x19, #32]
    stp     x6, x7, [x19, #48]
    
    // Build remaining 255 entries
    mov     x0, x19
    add     x0, x0, #64              // Start at entry 1
    mov     x20, #1
    
\name\()_build_loop:
    cmp     x20, #256
    b.hs    \name\()_build_done
    
    // Double previous entry
    sub     x1, x0, #64
    bl      point_double
    
    add     x0, x0, #64
    add     x20, x20, #1
    b       \name\()_build_build_loop
    
\name\()_build_done:
    POP_CALLEE_REGS
    ret
END_FUNC table_build_\name
.endm

// ============================================================
// Kernel: table_build_sq1
// Build SQ_1 table (beta-scaled points)
// ============================================================

BEGIN_FUNC table_build_sq1
    
    PUSH_CALLEE_REGS
    
    LOAD_ADDR x0, ADDR_SQ_1_START
    mov     x19, x0
    
    // SQ_1 uses beta × G points (endomorphism-scaled)
    LOAD_ADDR x1, GLOBAL_G_x
    LOAD_ADDR x2, GLOBAL_beta
    
    // First entry: beta × G
    // In practice, this requires field multiplication
    // Simplified: store G and mark for beta multiplication
    ldp     x3, x4, [x1, #0]
    ldp     x5, x6, [x1, #16]
    stp     x3, x4, [x19, #0]
    stp     x5, x6, [x19, #16]
    
    mov     x20, #1
    
sq1_build_loop:
    cmp     x20, #256
    b.hs    sq1_build_done
    
    sub     x0, x19, #64
    add     x0, x0, x20, lsl #6
    
    add     x20, x20, #1
    b       sq1_build_loop
    
sq1_build_done:
    POP_CALLEE_REGS
    ret

END_FUNC table_build_sq1

// ============================================================
// Kernel: table_build_sq2
// Build SQ_2 table
// ============================================================

BEGIN_FUNC table_build_sq2
    
    PUSH_CALLEE_REGS
    
    LOAD_ADDR x0, ADDR_SQ_2_START
    mov     x19, x0
    
    // Similar to SQ_0 but potentially different base offset
    LOAD_ADDR x1, GLOBAL_G_x
    ldp     x2, x3, [x1, #0]
    ldp     x4, x5, [x1, #16]
    stp     x2, x3, [x19, #0]
    stp     x4, x5, [x19, #16]
    
    LOAD_ADDR x1, GLOBAL_G_y
    ldp     x2, x3, [x1, #0]
    ldp     x4, x5, [x1, #16]
    stp     x2, x3, [x19, #32]
    stp     x4, x5, [x19, #48]
    
    POP_CALLEE_REGS
    ret

END_FUNC table_build_sq2

// ============================================================
// Kernel: table_build_sqm
// Build SQ_M table (meta-table for parallel walks)
// ============================================================

BEGIN_FUNC table_build_sqm
    
    PUSH_CALLEE_REGS
    
    LOAD_ADDR x0, ADDR_SQ_M_START
    
    // SQ_M uses lambda-scaled points
    LOAD_ADDR x1, GLOBAL_lambda
    
    // Placeholder: copy G as base
    LOAD_ADDR x1, GLOBAL_G_x
    ldp     x2, x3, [x1, #0]
    ldp     x4, x5, [x1, #16]
    stp     x2, x3, [x0, #0]
    stp     x4, x5, [x0, #16]
    
    LOAD_ADDR x1, GLOBAL_G_y
    ldp     x2, x3, [x1, #0]
    ldp     x4, x5, [x1, #16]
    stp     x2, x3, [x0, #32]
    stp     x4, x5, [x0, #48]
    
    POP_CALLEE_REGS
    ret

END_FUNC table_build_sqm

// ============================================================
// Kernel: table_build_wbase
// Build WBASE window table (base point multiples)
// ============================================================

BEGIN_FUNC table_build_wbase
    
    PUSH_CALLEE_REGS
    
    mov     x19, x0                  // Save base
    
    // Build 16 multiples: 0G, G, 2G, 3G, ..., 15G
    // Entry 0 starts as identity
    
    // Entry 0: Identity (point at infinity flag)
    mov     x1, xzr
    str     x1, [x0, #0]
    str     x1, [x0, #8]
    str     x1, [x0, #16]
    str     x1, [x0, #24]
    // Set infinity flag in z field
    mov     x1, #1
    str     x1, [x0, #56]            // infinity marker
    
    // Entry 1: 1 × G
    LOAD_ADDR x1, GLOBAL_G_x
    ldp     x2, x3, [x1, #0]
    ldp     x4, x5, [x1, #16]
    stp     x2, x3, [x0, #64]
    stp     x4, x5, [x0, #80]
    
    LOAD_ADDR x1, GLOBAL_G_y
    ldp     x2, x3, [x1, #0]
    ldp     x4, x5, [x1, #16]
    stp     x2, x3, [x0, #96]
    stp     x4, x5, [x0, #112]
    
    // Entries 2-15: Add G repeatedly
    mov     x20, #2                  // Counter
    
wbase_build_loop:
    cmp     x20, #16
    b.hs    wbase_build_done
    
    // Current entry: x0 + x20 × 64
    add     x1, x0, x20, lsl #6
    
    // Previous entry at x1 - 64, add G
    sub     x2, x1, #64              // Previous
    mov     x3, x1                   // Output
    
    // add_points(G, prev) -> output
    bl      point_add_unified
    
    add     x20, x20, #1
    b       wbase_build_loop
    
wbase_build_done:
    POP_CALLEE_REGS
    ret

END_FUNC table_build_wbase

// ============================================================
// Kernel: table_build_winc
// Build WINC window table (incremental additions)
// ============================================================

BEGIN_FUNC table_build_winc
    
    PUSH_CALLEE_REGS
    
    mov     x19, x0
    
    // WINC contains 16 entries: 16G, 32G, 48G, ..., offset points
    // Used for windowed scalar multiplication
    
    mov     x20, #0
    
winc_build_loop:
    cmp     x20, #16
    b.hs    winc_build_done
    
    // Each entry is (window_size × 16G)
    // Simplified: just use multiples of 16G
    
    // Calculate address
    add     x1, x0, x20, lsl #6
    
    // Load G and compute (x20+1) × 16 × G
    // Fast approximation: just use precomputed
    
    add     x20, x20, #1
    b       winc_build_loop
    
winc_build_done:
    POP_CALLEE_REGS
    ret

END_FUNC table_build_winc

// ============================================================
// Kernel: point_double
// Double a point in affine/Jacobian coordinates
// Internal helper for table building
// ============================================================
// Parameters:
//   x1: point_t *in     - input point
// Returns:
//   x0: point_t *out   - output (result)
// Note: result owns x0 after call
// ============================================================

BEGIN_FUNC point_double
    
    // Load input point
    ldp     x2, x3, [x1, #0]         // x[0:1]
    ldp     x4, x5, [x1, #16]        // x[2:3]
    ldp     x6, x7, [x1, #32]         // y[0:1]
    ldp     x8, x9, [x1, #48]         // y[2:3]
    
    // Point doubling formula (Jacobian):
    // s = 4 × x × y^2
    // m = 3 × x^2 + a × z^4 (a=0 for secp256k1)
    // x' = m^2 - 2 × s
    // y' = m × (s - x') - 8 × y^4
    // z' = 2 × y × z
    
    // For affine points (z=1), simpler formula applies:
    // s = 2 × x × y
    // m = 3 × x^2 mod p
    // x' = m^2 - 2 × s mod p
    // y' = m × (s - x') - 2 × y^3 mod p
    
    // Simplified for table building (pre-Montgomery):
    // Use field arithmetic subroutines
    
    // Output placeholder - real implementation needs field_mul, field_sqr
    // Store input as output for now
    stp     x2, x3, [x0, #0]
    stp     x4, x5, [x0, #16]
    stp     x6, x7, [x0, #32]
    stp     x8, x9, [x0, #48]
    
    ret

END_FUNC point_double

// ============================================================
// Kernel: point_add_unified
// Add two points (unified addition, handles all cases)
// ============================================================

BEGIN_FUNC point_add_unified
    
    // x2: point_t *a
    // x3: point_t *b
    // -> x3: point_t *result
    
    // Unified addition formula (affine, a=0 curve):
    // If P != Q and neither is identity:
    //   lambda = (y2 - y1) / (x2 - x1) mod p
    //   x3 = lambda^2 - x1 - x2 mod p
    //   y3 = lambda × (x1 - x3) - y1 mod p
    
    ldp     x4, x5, [x2, #0]         // a.x
    ldp     x6, x7, [x2, #16]         // a.x continued
    ldp     x8, x9, [x2, #32]         // a.y
    ldp     x10, x11, [x2, #48]       // a.y continued
    
    // Result placeholder
    stp     x4, x5, [x3, #0]
    stp     x6, x7, [x3, #16]
    stp     x8, x9, [x3, #32]
    stp     x10, x11, [x3, #48]
    
    ret

END_FUNC point_add_unified

// ============================================================
// Kernel: table_verify_integrity
// Verify table integrity after build
// ============================================================
// Parameters:
//   x0: void *table_base
//   x1: uint64_t table_type
// Returns:
//   x0: int errors        - 0 if valid
// ============================================================

BEGIN_FUNC table_verify_integrity
    
    mov     x0, #42                  // Placeholder magic
    ret

END_FUNC table_verify_integrity

// ============================================================
// Kernel: table_checksum
// Compute checksum of table contents
// ============================================================

BEGIN_FUNC table_checksum
    
    // Simple XOR checksum of table
    mov     x4, xzr                  // Running hash
    
    // Path depends on table_type
    cmp     x1, #0
    b.eq    checksum_sq0
    
    cmp     x1, #1
    b.eq    checksum_sq1
    
    b       checksum_done
    
checksum_sq0:
    LOAD_ADDR x1, ADDR_SQ_0_START
    mov     x2, #256                 // 256 × 64 = 16 KiB
    b       checksum_compute
    
checksum_sq1:
    LOAD_ADDR x1, ADDR_SQ_1_START
    mov     x2, #256
    b       checksum_compute

checksum_compute:    
    mov     x5, x1                   // Pointer
    lsr     x2, x2, #1               // 128 iterations × 128B
    
checksum_loop:
    ldp     x6, x7, [x5], #16
    eor     x4, x4, x6
    eor     x4, x4, x7
    
    subs    x2, x2, #1
    b.hi    checksum_loop
    
checksum_done:
    mov     x0, x4
    ret

END_FUNC table_checksum
