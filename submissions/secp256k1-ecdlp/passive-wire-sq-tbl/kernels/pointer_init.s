// ============================================================
// pointer_init.s - Pointer initialization for secp256k1 ECDLP
// ============================================================
// Initialize window-base pointers for xframe structure
// xframe_init: 731 dynamic / 85 static pointers
// ~50-100 instructions for pointer array initialization

#include "macros.s"

// ============================================================
// Data Layout:
// ============================================================
// Static frame: 85 entries (fixed addresses, compile-time known)
// Dynamic frame: 731 entries (runtime computed from base addresses)
// Each entry: 8-byte pointer to table entry or value

// Total pointer count:
.set XFRAME_STATIC_COUNT,   85
.set XFRAME_DYNAMIC_COUNT,  731
.set XFRAME_TOTAL_COUNT,    816

// ============================================================
// Kernel: xframe_init_static
// Initialize static frame pointers (85 entries)
// ============================================================
// Parameters:
//   x0: void **xframe_static  - pointer to static frame array
// Returns:
//   void
// Clobbers: x0-x5
// ============================================================

BEGIN_FUNC xframe_init_static
    
    // Save base pointer
    mov     x16, x0                  // x16 = xframe_output
    
    // --------------------------------------------------------
    // Static frame layout:
    // Entry 0-3:    Prime p (4 × 64-bit limbs)
    // Entry 4-7:    Prime minus 2
    // Entry 8-11:   Montgomery R^2
    // Entry 12:     Montgomery n0
    // Entry 13-16:  Order n
    // Entry 17-20:  Order n minus 1
    // Entry 21-24:  Beta (endomorphism)
    // Entry 25-28:  Lambda (GLV)
    // Entry 29-32:  G.x
    // Entry 33-36:  G.y
    // Entry 37-40:  H.x
    // Entry 41-44:  H.y
    // Entry 45-84:  Reserved / other constants
    // --------------------------------------------------------
    
    // Load constants base addresses
    LOAD_ADDR x1, GLOBAL_prime_p          // Entry 0
    LOAD_ADDR x2, GLOBAL_prime_p_minus2   // Entry 4
    LOAD_ADDR x3, GLOBAL_mont_R2          // Entry 8
    LOAD_ADDR x4, GLOBAL_mont_n0          // Entry 12
    
    // Store static entries 0-15 (constants)
    stp     x1, x2, [x0, #0]
    stp     x3, x3, [x0, #16]             // R2 at entry 8, repeated
    str     x4, [x0, #24]                  // n0 at entry 12
    
    // Load more constants
    LOAD_ADDR x1, GLOBAL_order_n          // Entry 13
    LOAD_ADDR x2, GLOBAL_order_n_minus1   // Entry 17
    LOAD_ADDR x3, GLOBAL_beta             // Entry 21
    LOAD_ADDR x4, GLOBAL_lambda           // Entry 25
    
    stp     x1, x1, [x0, #32]             // n at 13, repeated for alignment
    stp     x2, x2, [x0, #48]             // n-1 at 17
    stp     x3, x3, [x0, #64]             // beta at 21
    stp     x4, x4, [x0, #80]             // lambda at 25
    
    // G and H generators
    LOAD_ADDR x1, GLOBAL_G_x              // Entry 29
    LOAD_ADDR x2, GLOBAL_G_y              // Entry 33
    LOAD_ADDR x3, GLOBAL_H_x              // Entry 37
    LOAD_ADDR x4, GLOBAL_H_y              // Entry 41
    
    stp     x1, x2, [x0, #96]             // G.x, G.y
    stp     x3, x4, [x0, #112]            // H.x, H.y
    
    // Zero remaining entries 45-84 (40 entries × 8 bytes = 320 bytes)
    add     x5, x0, #45×8                 // Start at entry 45
    mov     x1, xzr
    mov     x2, #40                       // 40 entries
    
init_static_loop:
    stp     x1, x1, [x5], #16
    subs    x2, x2, #2
    b.gt    init_static_loop
    
    ret

END_FUNC xframe_init_static

// ============================================================
// Kernel: xframe_init_dynamic
// Initialize dynamic frame pointers (731 entries)
// ============================================================
// Parameters:
//   x0: void **xframe_dynamic  - pointer to dynamic frame array
//   x1: void *table_base       - base address of SQ tables
//   x2: void *window_base      - base address of window tables
// Returns:
//   void
// Clobbers: x0-x7
// ============================================================

BEGIN_FUNC xframe_init_dynamic
    
    // Save parameters
    mov     x16, x0                  // Output pointer array
    mov     x17, x1                  // SQ table base
    mov     x18, x2                  // Window table base
    
    // --------------------------------------------------------
    // Dynamic frame layout:
    // Entry 0-255:    SQ_0 table pointers (256 × 1 entry)
    // Entry 256-511:  SQ_1 table pointers
    // Entry 512-767:  SQ_2 table pointers
    // Entry 768-1023: SQ_M table pointers (if needed)
    // Entry 1024+:    Window table pointers
    // --------------------------------------------------------
    
    // SQ_0: entries 0-255
    mov     x0, x16                  // Output
    mov     x1, xzr                  // Offset counter
    mov     x2, #0                   // Table entry base offset = 0
    
init_sq0_loop:
    add     x3, x17, x2, lsl #6      // SQ_table_base + offset×64
    str     x3, [x0, x1, lsl #3]     // Store pointer at index
    add     x1, x1, #1
    cmp     x1, #256
    b.lo    init_sq0_loop
    
    // SQ_1: entries 256-511
    add     x0, x16, #256×8          // Move output pointer
    LOAD_ADDR x17, ADDR_SQ_1_START     // Reload SQ_1 base
    mov     x1, xzr
    mov     x2, #0
    
init_sq1_loop:
    add     x3, x17, x2, lsl #6
    str     x3, [x0, x1, lsl #3]
    add     x1, x1, #1
    cmp     x1, #256
    b.lo    init_sq1_loop
    
    // SQ_2: entries 512-767
    add     x0, x16, #512×8          // Move output pointer
    LOAD_ADDR x17, ADDR_SQ_2_START     // Reload SQ_2 base
    mov     x1, xzr
    mov     x2, #0
    
init_sq2_loop:
    add     x3, x17, x2, lsl #6
    str     x3, [x0, x1, lsl #3]
    add     x1, x1, #1
    cmp     x1, #256
    add     x2, x2, #1               // Increment table entry
    b.lo    init_sq2_loop
    
    // SQ_M (alternative): entries 768-1023 if applicable
    // Skip for now - only 731 dynamic pointers needed
    
    // Window table pointers
    add     x0, x16, #768×8          // Window section
    mov     x1, x18                  // Window base
    mov     x2, #0
    
init_window_loop:
    add     x3, x18, x2              // Window entry address
    str     x3, [x0, x2]             // Store pointer
    add     x2, x2, #8
    cmp     x2, #64×8                // 64 window entries
    b.lo    init_window_loop
    
    ret

END_FUNC xframe_init_dynamic

// ============================================================
// Kernel: xframe_init_full
// Initialize complete xframe (static + dynamic)
// ============================================================
// Parameters:
//   x0: void *xframe_base      - base address of xframe structure
//   x1: void *table_base       - base address of tables
// Returns:
//   void
// ============================================================

BEGIN_FUNC xframe_init_full
    
    // Save base
    mov     x19, x0
    mov     x20, x1
    
    // Init static (x0 = pointer to static section)
    bl      xframe_init_static
    
    // Init dynamic (x0 = pointer to dynamic section, x1 = table base)
    add     x0, x19, #85×8           // Offset to dynamic section
    mov     x1, x20
    LOAD_ADDR x2, ADDR_WBASE_START    // Window base
    bl      xframe_init_dynamic
    
    ret

END_FUNC xframe_init_full

// ============================================================
// Kernel: window_ptr_init
// Initialize window pointer tables for scalar multiplication
// ============================================================
// Parameters:
//   x0: void *wbase_base       - WBASE table base
//   x1: void *generator        - G point address
// Returns:
//   void
// Clobbers: x0-x7
// ============================================================

BEGIN_FUNC window_ptr_init
    
    // Save base for later
    mov     x16, x0
    mov     x17, x1
    
    // WBASE contains multiples of G
    // Entry[i] = i × G for i in 0..15 (4-bit window)
    // This should be populated during table_build
    
    // Just ensure指针 are set up
    // Actual point values filled by table_build
    
    ret

END_FUNC window_ptr_init

// ============================================================
// Kernel: frame_ptr_validate
// Validate frame pointers (debug/diagnostic)
// ============================================================
// Parameters:
//   x0: void **xframe          - pointer to frame array
//   x1: uint64_t count         - number of entries to validate
// Returns:
//   x0: uint64_t errors        - count of invalid pointers
// Clobbers: x0-x4
// ============================================================

BEGIN_FUNC frame_ptr_validate
    
    mov     x4, xzr                  // Error counter
    cbz     x1, 2f                    // Return if count = 0
    
    // Define valid address range for checking
    LOAD_ADDR x2, ADDR_ARENA_START
    LOAD_ADDR x3, ADDR_ARENA_END
    
validate_loop:
    ldr     x5, [x0], #8             // Load entry
    
    // Skip null pointers (some entries are intentionally null)
    cbz     x5, 1f
    
    // Check pointer is within valid arena
    cmp     x5, x2
    b.lo    validate_error
    
    cmp     x5, x3
    b.hs    validate_error
    
    // Check alignment (must be 8-byte aligned)
    tbnz    x5, #2, validate_error
    tbnz    x5, #1, validate_error
    tbnz    x5, #0, validate_error
    
1:
    subs    x1, x1, #1
    b.ne    validate_loop
    
    b       2f
    
validate_error:
    add     x4, x4, #1
    b       1b
    
2:
    mov     x0, x4                   // Return error count
    ret

END_FUNC frame_ptr_validate

// ============================================================
// Kernel: frame_ptr_dump
// Dump frame pointers to memory (for debugging)
// ============================================================
// Parameters:
//   x0: void **xframe          - pointer to frame array
//   x1: uint64_t count         - number of entries
//   x2: void *output          - output buffer
// Returns:
//   void
// ============================================================

BEGIN_FUNC frame_ptr_dump
    
    cbz     x1, 2f
    
dump_loop:
    ldr     x3, [x0], #8             // Load entry
    str     x3, [x2], #8              // Store to output
    subs    x1, x1, #1
    b.ne    dump_loop
    
2:
    ret

END_FUNC frame_ptr_dump

// ============================================================
// Multipurpose pointer setup for solver state
// ============================================================

BEGIN_FUNC solver_state_ptr_init
    
    // x0: solver_state pointer
    // Setup all internal pointers
    
    stp     x19, x20, [sp, #-16]!
    stp     x21, x22, [sp, #-16]!
    stp     x23, x24, [sp, #-16]!
    stp     x29, x30, [sp, #-16]!
    
    // Example state structure:
    // +0:   current_point (64 bytes)
    // +64:  point_prime (64 bytes)  
    // +128: point_double_prime (64 bytes)
    
    // Initialize current_point = G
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
    
    ldp     x29, x30, [sp], #16
    ldp     x23, x24, [sp], #16
    ldp     x21, x22, [sp], #16
    ldp     x19, x20, [sp], #16
    
    ret

END_FUNC solver_state_ptr_init

// ============================================================
// Initialize table pointers for distinguished point addition
// ============================================================

BEGIN_FUNC distinguished_ptr_init
    
    // x0: distinguished_point_buffer pointer
    
    LOAD_ADDR x1, ADDR_DISTINGUISHED_START
    
    // Set write pointer
    str     x1, [x0, #0]              // write_ptr
    
    // Set read pointer (same as write at start)
    str     x1, [x0, #8]              // read_ptr
    
    // Set limit pointer
    LOAD_ADDR x1, ADDR_DISTINGUISHED_END
    str     x1, [x0, #16]             // limit_ptr
    
    // Set count to zero
    mov     w1, wzr
    str     w1, [x0, #24]             // count = 0
    
    ret

END_FUNC distinguished_ptr_init
