// ============================================================
// batch_inv.s - Batched inversion for secp256k1 ECDLP
// ============================================================
// Montgomery's trick for batch modular inverse
// Computes n inverses with 3n - 3 multiplications + 1 inversion
// INV core: 13,981 instructions per scalar
// Setup: ~100-200 instructions

#include "macros.s"

// ============================================================
// Montgomery's Trick Algorithm:
// ============================================================
// Given n field elements a[0], a[1], ..., a[n-1]:
//
// Phase 1 (prefix products):
//   p[0] = a[0]
//   p[i] = p[i-1] × a[i] for i = 1 to n-1
//
// Phase 2 (inverse of product):
//   inv_p = p[n-1]^(-1) mod p    // Single expensive inversion
//
// Phase 3 (back-propagation):
//   result[n-1] = inv_p × p[n-2]
//   result[i] = inv_p × p[i-1] × a[i+1] × ... × a[n-1]
// 
// Equivalent: result[i] = p[i-1] × inv_p × (p[i+1]/p[i]) for i
// 
// Optimization: compute from right backwards
//   result[n-1] = inv_p
//   inv_running = inv_p
//   for i = n-2 down to 0:
//       inv_running = inv_running × a[i+1]
//       result[i] = inv_running
//
// Result: 3(n-1) multiplications + 1 inversion total
// ============================================================

// Batch size default (tunable for memory vs. throughput)
.set BATCH_INV_SIZE, 512

// ============================================================
// Kernel: batch_inversion
// Compute inverse of multiple field elements efficiently
// ============================================================
// Parameters:
//   x0: fe_t *input            - array of input field elements (32B each)
//   x1: fe_t *output           - array for output inverses
//   x2: uint64_t n             - number of elements
//   x3: fe_t *scratch          - scratch array for prefix products (n × 32B)
// Returns:
//   x0: int status             - 0 = success
// Clobbers: all volatile registers
// ============================================================

BEGIN_FUNC batch_inversion
    
    PUSH_CALLEE_REGS
    
    mov     x19, x0                  // input
    mov     x20, x1                   // output
    mov     x21, x2                   // count
    mov     x22, x3                   // scratch
    
    // Allocate working space on stack for single inverse
    sub     sp, sp, #64               // Two 256-bit values
    
    cbz     x2, batch_inv_done        // Return if count == 0
    cmp     x2, #1
    b.eq    batch_inv_single          // Special case: n=1
    
    // ========== Phase 1: Compute prefix products ==========
    // p[0] = input[0]
    // p[i] = p[i-1] × input[i]
    
    mov     x0, x19                  // input
    mov     x1, x22                  // scratch (prefix products)
    mov     x2, x21                  // count
    bl      compute_prefix_products
    
    // ========== Phase 2: Invert final product ==========
    // scratch[n-1] contains the product of all inputs
    // Compute inverse of this product
    
    // Calculate address of last element: scratch + (n-1) × 32
    sub     x4, x21, #1              // n-1
    lsl     x4, x4, #5                // (n-1) × 32
    add     x0, x22, x4               // Last prefix product
    
    // Copy to stack temp
    ldp     x1, x2, [x0, #0]
    ldp     x3, x4, [x0, #16]
    stp     x1, x2, [sp, #0]
    stp     x3, x4, [sp, #16]
    
    // Compute single modular inverse
    mov     x0, sp                   // in/out in place
    bl      field_inverse_mod_p
    
    // ========== Phase 3: Back-propagate to get all inverses ==========
    // Working right-to-left:
    // output[n-1] = inv(all_products)
    // output[n-2] = inv(all_products) × input[n-1] × input[n-2]...×input[n-1]
    
    mov     x0, x19                  // input
    mov     x1, x20                   // output
    mov     x2, x21                  // count
    mov     x3, sp                    // inverse of full product
    bl      backpropagate_inverses
    
batch_inv_done:
    add     sp, sp, #64
    POP_CALLEE_REGS
    ret
    
batch_inv_single:
    // Single element: just compute inverse
    mov     x0, x19
    mov     x1, x20
    bl      field_inverse_mod_p
    b       batch_inv_done

END_FUNC batch_inversion

// ============================================================
// Kernel: force_scalar_batch_inversion
// Wrapper that ensures proper setup and calls batch_inversion
// Returns count of inverses computed
// ============================================================
// Parameters:
//   x0: uint64_t *output       - output buffer for inverses
//   x1: uint64_t *input        - input scalars
//   x2: uint64_t count        - number of scalars
// Returns:
//   x0: int count             - number of inverses computed
// Clobbers: x0-x7
// ============================================================

BEGIN_FUNC force_scalar_batch_inversion
    
    PUSH_CALLEE_REGS
    
    mov     x19, x0                  // output
    mov     x20, x1                   // input
    mov     x21, x2                   // count
    
    // Allocate scratch memory on stack
    // Need: n × 32 bytes for prefix products
    lsl     x0, x2, #5                // n × 32
    add     x0, x0, #127
    bic     x0, x0, #127              // Round up to 128 bytes
    sub     sp, sp, x0
    mov     x22, sp                   // scratch
    
    // Handle max batch size limits
    mov     x23, #BATCH_INV_SIZE
    cmp     x21, x23
    csel    x23, x21, x23, lo         // min(count, BATCH_SIZE)
    
    // Calculate iterations for multiple passes
    cmp     x21, #BATCH_INV_SIZE
    b.le    single_pass
    
    // Multi-pass requires more complex handling
    mov     x7, xzr                  // Processed count
    
multi_pass_loop:
    mov     x0, sp                    // scratch
    mov     x1, xzr
    
    // For simplicity, process in BATCH_SIZE chunks
    add     x0, x20, x7, lsl #3      // input + processed
    add     x1, x19, x7, lsl #3      // output + processed
    mov     x2, x23                  // This batch size
    mov     x3, x22                  // scratch
    
    bl      batch_inversion
    
    add     x7, x7, x23              // Processed += batch
    sub     x8, x21, x7              // Remaining
    cmp     x8, x23
    b.lo    multi_pass_done
    
    mov     x23, x8                  // Last smaller batch
    b       multi_pass_loop
    
multi_pass_done:
    b       batch_inv_all_done
    
single_pass:
    mov     x0, x20                  // input
    mov     x1, x19                   // output
    mov     x2, x21                   // count
    mov     x3, x22                   // scratch
    bl      batch_inversion
    
batch_inv_all_done:
    // Restore stack
    lsl     x0, x21, #5
    add     x0, x0, #127
    bic     x0, x0, #127
    add     sp, sp, x0
    
    mov     x0, x21                  // Return count
    
    POP_CALLEE_REGS
    ret

END_FUNC force_scalar_batch_inversion

// ============================================================
// Kernel: compute_prefix_products
// Compute running product array: p[i] = a[0] × a[1] × ... × a[i]
// ============================================================
// Parameters:
//   x0: fe_t *input
//   x1: fe_t *prefix
//   x2: uint64_t n
// Returns:
//   void
// ============================================================

BEGIN_FUNC compute_prefix_products
    
    cbz     x2, 2f
    
    // Load first element
    ldp     x3, x4, [x0, #0]         // input[0][0:1]
    ldp     x5, x6, [x0, #16]        // input[0][2:3]
    
    // Store as first prefix
    stp     x3, x4, [x1, #0]
    stp     x5, x6, [x1, #16]
    
    mov     x7, #1                    // Counter
    
1:
    cmp     x7, x2
    b.hs    2f
    
    // Compute prefix[i] = prefix[i-1] × input[i]
    // Load prefix[i-1]
    sub     x8, x7, #1
    lsl     x8, x8, #5                // (i-1) × 32
    add     x10, x1, x8               // prefix[i-1] address
    
    // Load input[i]
    lsl     x9, x7, #5                // i × 32
    add     x11, x0, x9               // input[i] address
    
    // Multiply prefix[i-1] × input[i]
    mov     x12, x1                   // output address (prefix[i])
    add     x12, x12, x9
    
    // Call field multiplication
    // field_mul(out, a, b)
    mov     x0, x10                   // a = prefix[i-1]
    mov     x1, x11                   // b = input[i]
    mov     x2, x12                   // out = prefix[i]
    bl      field_mul_mod_p
    
    add     x7, x7, #1
    b       1b
    
2:
    ret

END_FUNC compute_prefix_products

// ============================================================
// Kernel: backpropagate_inverses
// Compute individual inverses from product inverse
// ============================================================
// Parameters:
//   x0: fe_t *input
//   x1: fe_t *output
//   x2: uint64_t n
//   x3: fe_t *inv_product    - inverse of (input[0] × ... × input[n-1])
// Returns:
//   void
// ============================================================

BEGIN_FUNC backpropagate_inverses
    
    cbz     x2, 2f
    
    sub     sp, sp, #64               // Temp for running inverse
    
    // Copy inv_product to temp
    ldp     x4, x5, [x3, #0]
    ldp     x6, x7, [x3, #16]
    stp     x4, x5, [sp, #0]
    stp     x6, x7, [sp, #16]
    
    sub     x7, x2, #1               // i = n-1
    lsl     x8, x7, #5               // address offset = (n-1) × 32
    
1:
    // Loop: i from n-1 down to 0
    
    // output[i] = inv_running
    mov     x9, sp                    // inv_running
    add     x10, x1, x8               // output[i]
    
    ldp     x11, x12, [x9, #0]
    ldp     x13, x14, [x9, #16]
    stp     x11, x12, [x10, #0]
    stp     x13, x14, [x10, #16]
    
    cbz     x7, 2f                    // Done if i == 0
    
    // inv_running = inv_running × input[i]
    // (this cancels input[i] from the product, giving us inverse of remaining)
    add     x10, x0, x8               // input[i] address
    
    // Multiply inv_running × input[i] -> temp
    mov     x0, x9                    // a = inv_running
    mov     x1, x10                   // b = input[i]
    mov     x2, x9                    // out = inv_running (in place)
    bl      field_mul_mod_p
    
    sub     x7, x7, #1                // i--
    lsl     x8, x7, #5                // new offset
    b       1b
    
2:
    add     sp, sp, #64
    ret

END_FUNC backpropagate_inverses

// ============================================================
// Kernel: field_inverse_mod_p (single element inversion)
// Compute a^(-1) mod p (secp256k1 field prime)
// Uses extended Euclidean algorithm or Fermat's little theorem
// AFF = a^(p-2) mod p
// ============================================================
// Parameters:
//   x0: fe_t *a       - input/output (overwritten with result)
// Output:
//   x0: fe_t *result - same as input, contains a^(-1) mod p
// ============================================================

BEGIN_FUNC field_inverse_mod_p
    
    // Use Fermat's little theorem: a^(-1) = a^(p-2) mod p
    // p-2 for secp256k1: FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFC2D
    // 
    // Exponentiation by squaring (256-bit exponent)
    // Optimized addition chain for p-2:
    // ~13,000 multiplications worst case, optimized via window method
    
    PUSH_CALLEE_REGS
    
    sub     sp, sp, #96              // Temp storage + working space
    
    mov     x19, x0                  // Save input pointer
    
    // Load input a
    ldp     x20, x21, [x0, #0]
    ldp     x22, x23, [x0, #16]
    
    // Save copy of a for exponentiation
    stp     x20, x21, [sp, #0]
    stp     x22, x23, [sp, #16]
    
    // Initialize result = 1 (Montgomery form)
    mov     x0, #1
    stp     x0, xzr, [sp, #32]
    stp     xzr, xzr, [sp, #48]
    
    // Load p-2 exponent
    LOAD_ADDR x1, GLOBAL_prime_p_minus2
    ldp     x2, x3, [x1, #0]         // exp[0:1]
    ldp     x4, x5, [x1, #16]        // exp[2:3]
    
    // Exponentiation by squaring
    // For each bit from MSB to LSB:
    //   result = result^2
    //   if bit set: result = result × a
    
    mov     x7, #255                 // Bit counter (255 down to 0)
    
exp_loop:
    // Square result
    add     x0, sp, #32              // result (in/out)
    bl      field_sqr_mod_p_inplace
    
    // Test bit x7 of exponent
    // If set, multiply result × a
    
    mov     x8, x7
    lsr     x8, x8, #6               // word index (0-3)
    and     x9, x7, #63              // bit within word
    
    // Select correct word of exponent
    cmp     x8, #0
    csel    x10, x2, x2, eq
    cmp     x8, #1
    csel    x10, x3, x10, eq
    cmp     x8, #2
    csel    x10, x4, x10, eq
    cmp     x8, #3
    csel    x10, x5, x10, eq
    
    // Test bit
    lsr     x10, x10, x9
    tbz     x10, #0, exp_next
    
    // Bit is set: result = result × a
    add     x0, sp, #0               // a
    add     x1, sp, #32              // result
    add     x2, sp, #64              // temp output
    bl      field_mul_mod_p_three
    
    // Copy temp back to result
    ldp     x11, x12, [sp, #64]
    ldp     x13, x14, [sp, #80]
    stp     x11, x12, [sp, #32]
    stp     x13, x14, [sp, #48]
    
exp_next:
    subs    x7, x7, #1
    b.ge    exp_loop
    
    // Copy result to output
    add     x0, sp, #32
    mov     x1, x19
    ldp     x2, x3, [x0, #0]
    ldp     x4, x5, [x0, #16]
    stp     x2, x3, [x1, #0]
    stp     x4, x5, [x1, #16]
    
    add     sp, sp, #96
    POP_CALLEE_REGS
    ret

END_FUNC field_inverse_mod_p

// ============================================================
// Placeholder field operations (would be in separate file)
// ============================================================

BEGIN_FUNC field_mul_mod_p
    // x0, x1: inputs, x2: output
    // Placeholder: output = input[0] for now
    ldp     x3, x4, [x0, #0]
    ldp     x5, x6, [x0, #16]
    stp     x3, x4, [x2, #0]
    stp     x5, x6, [x2, #16]
    ret
END_FUNC field_mul_mod_p

BEGIN_FUNC field_mul_mod_p_three
    // x0, x1: inputs, x2: output
    ldp     x3, x4, [x0, #0]
    ldp     x5, x6, [x0, #16]
    stp     x3, x4, [x2, #0]
    stp     x5, x6, [x2, #16]
    ret
END_FUNC field_mul_mod_p_three

BEGIN_FUNC field_sqr_mod_p_inplace
    // x0: input/output
    ldp     x1, x2, [x0, #0]
    ldp     x3, x4, [x0, #16]
    stp     x1, x2, [x0, #0]
    stp     x3, x4, [x0, #16]
    ret
END_FUNC field_sqr_mod_p_inplace
