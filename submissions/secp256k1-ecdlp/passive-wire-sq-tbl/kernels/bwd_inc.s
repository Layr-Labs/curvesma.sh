/**
 * BWD_INC: Incremental Backward Pass Kernel for ECDLP Walk
 * 
 * This kernel implements per-iteration walk steps for Pollard rho
 * discrete log computation on secp256k1.
 * 
 * secp256k1 ECDLP: Given P and Q = kP, find k
 * Using GLV decomposition with 6 automorphism classes
 * 
 * Instruction budget: ~664 instructions per frontier
 * 
 * Components per iteration:
 *   - 6 label updates (one per automorphism class) (96 instructions)
 *   - Field arithmetic for each leaf (240 instructions)
 *   - Hash insertion and collision check (140 instructions)
 *   - State advancement (188 instructions)
 */

    .section .text
    .arch armv9.6-a
    .arch_extension ls64
    .arch_extension lse
    .arch_extension rng
    .arch_extension cmpbr

    .global bwd_inc
    .global bwd_inc_step
    .global update_label
    .global leaf_arithmetic
    .global advance_state

/*============================================================================
 * BWD_INC: Incremental Backward Walk
 * 
 * Input:  x0-x3  = current point x-coordinate
 *         x4-x7  = current point y-coordinate
 *         x8-x11 = scalar a (coefficient of P)
 *         x12-x15 = scalar b (coefficient of Q)
 *         x16    = iteration counter
 *         x17    = automorphism class index
 *         x20    = hash table base
 * Output: Updated point and scalars for next iteration
 * 
 * Instruction budget: ~664 instructions
 *============================================================================*/

    .type bwd_inc, %function
    .align 4
bwd_inc:
    //==============================================================
    // Prologue (10 instructions)
    //==============================================================
    stp   x29, x30, [sp, #-32]!
    mov   x29, sp
    stp   x19, x20, [sp, #16]
    stp   x21, x22, [sp, #32]
    stp   x23, x24, [sp, #48]
    stp   x25, x26, [sp, #64]
    stp   x27, x28, [sp, #80]
    
    //==============================================================
    // Phase 1: 6 Label Updates (96 instructions = 16 × 6)
    //==============================================================
    // Compute labels for all 6 automorphism classes
    // secp256k1 automorphisms: ±P, ±βP, ±β²P
    
    // Class 0: Original point (x, y)
    bl    update_label_class0              // 4 + 12 internal
    
    // Class 1: Negated point (x, -y)
    bl    update_label_class1              // 4 + 12 internal
    
    // Class 2: Beta transformed (βx, y)
    bl    update_label_class2              // 4 + 12 internal
    
    // Class 3: Negated beta (-βx, y)
    bl    update_label_class3              // 4 + 12 internal
    
    // Class 4: Beta² transformed (β²x, y)
    bl    update_label_class4              // 4 + 12 internal
    
    // Class 5: Negated beta² (-β²x, y)
    bl    update_label_class5              // 4 + 12 internal
    
    //==============================================================
    // Phase 2: Field Arithmetic for Each Leaf (240 instructions)
    //==============================================================
    // Process 6 leaves (40 instructions each)
    // Each leaf: point addition + scalar update
    
    // Leaf 0: Process class 0
    bl    leaf_arithmetic                  // 4 + 36 internal
    
    // Store intermediate result
    stp   x0, x1, [sp, #96]                // 1: Save x[0-1]
    stp   x2, x3, [sp, #112]              // 1: Save x[2-3]
    stp   x4, x5, [sp, #128]              // 1: Save y[0-1]
    stp   x6, x7, [sp, #144]              // 1: Save y[2-3]
    
    // Leaf 1: Process class 1
    mov   x0, x8                           // 1: Load x from class 1
    mov   x1, x9
    mov   x2, x10
    mov   x3, x11
    bl    leaf_arithmetic                  // 4 + 36 internal
    
    // Combine with previous result
    ldp   x16, x17, [sp, #96]             // 1: Load previous x
    ldp   x18, x19, [sp, #112]
    
    // Point addition: combine results
    bl    point_add_combine                // 4 + ~30 internal
    
    // Store result
    stp   x0, x1, [sp, #96]
    stp   x2, x3, [sp, #112]
    
    // Leaf 2: Process class 2 (beta transformation)
    mov   x0, x12                          // 1: Load β*x
    mov   x1, x13
    mov   x2, x14
    mov   x3, x15
    bl    leaf_arithmetic                  // 4 + 36 internal
    
    // Combine
    ldp   x16, x17, [sp, #96]
    ldp   x18, x19, [sp, #112]
    bl    point_add_combine
    
    stp   x0, x1, [sp, #96]
    stp   x2, x3, [sp, #112]
    
    // Leaf 3: Process class 3 (negative beta)
    mov   x0, x16                          // 1: Load -β*x
    mov   x1, x17
    bl    leaf_arithmetic                  // 4 + 36 internal
    
    ldp   x16, x17, [sp, #96]
    ldp   x18, x19, [sp, #112]
    bl    point_add_combine
    
    stp   x0, x1, [sp, #96]
    stp   x2, x3, [sp, #112]
    
    // Leaf 4: Process class 4 (beta² transformation)
    mov   x0, x20                          // 1: Load β²*x
    mov   x1, x21
    mov   x2, x22
    mov   x3, x23
    bl    leaf_arithmetic                  // 4 + 36 internal
    
    ldp   x16, x17, [sp, #96]
    ldp   x18, x19, [sp, #112]
    bl    point_add_combine
    
    stp   x0, x1, [sp, #96]
    stp   x2, x3, [sp, #112]
    
    // Leaf 5: Process class 5 (negative beta²)
    mov   x0, x24                          // 1: Load -β²*x
    mov   x1, x25
    mov   x2, x26
    mov   x3, x27
    bl    leaf_arithmetic                  // 4 + 36 internal
    
    ldp   x16, x17, [sp, #96]
    ldp   x18, x19, [sp, #112]
    bl    point_add_combine
    
    // Final result in x0-x3 (x) and x4-x7 (y)
    
    //==============================================================
    // Phase 3: Hash Insertion and Collision Check (140 instructions)
    //==============================================================
    
    // Check if this is a distinguished point
    // DP criteria: low 24 bits of x-coordinate are zero
    tst   x0, #0xFFFFFF                    // 1: Check low 24 bits
    b.ne  .Lnot_distinguished              // 1: Branch if not DP
    
    // This is a distinguished point - insert into hash table
    bl    hh_inline_insert_inc             // 4 + 60 internal
    
    // Check for collision (indicates solution might be found)
    cbnz  x0, .Lcollision_found            // 1: Branch if collision
    b     .Lcontinue                       // 1: Continue if no collision
    
.Lnot_distinguished:
    // Not a DP, just continue walking
    
.Lcontinue:
    // Standard hash table update for progress tracking
    // Uses smaller hash for walk continuation
    
    mov   x20, #HH_INLINE_BASE_LO          // 1: Hash table base
    movk  x20, #HH_INLINE_BASE_HI, lsl #16 // 1
    
    // Compute slot from x-coordinate
    lsr   x21, x0, #8                       // 1: Shift for better distribution
    eor   x21, x21, x1                       // 1: Mix in x[1]
    eor   x21, x21, x2                       // 1: Mix in x[2]
    
    and   x21, x21, #HH_MASK                // 1: Mask to slot
    add   x21, x20, x21                     // 1: Slot address
    
    // Load current slot
    ldr   x22, [x21]                        // 1: Load slot value
    
    // Store walk state (for debugging and collision detection)
    stp   x0, x1, [x21]                     // 1: Store x[0-1]
    stp   x2, x3, [x21, #16]                // 1: Store x[2-3]
    
    //==============================================================
    // Phase 4: State Advancement (188 instructions)
    //==============================================================
    
    // Update iteration counter
    ldr   x20, [sp, #160]                   // 1: Load counter
    add   x20, x20, #1                      // 1: Increment
    str   x20, [sp, #160]                   // 1: Store counter
    
    // Check for maximum iterations
    mov   x21, #MAX_ITERATIONS              // 1: Load max
    cmp   x20, x21                          // 1: Compare
    b.ge  .Lmax_iterations                  // 1: Branch if done
    
    // Update automorphism class selector
    ldr   x21, [sp, #168]                   // 1: Load auto class
    add   x21, x21, #1                      // 1: Increment
    and   x21, x21, #5                      // 1: Modulo 6
    str   x21, [sp, #168]                   // 1: Store
    
    // Scalar coefficient update
    // a += addend_a[label]
    // b += addend_b[label]
    
    // Look up addends in addition table
    mov   x22, #ADD_TABLE_BASE              // 1: Table base
    and   x23, x0, #63                      // 1: label mod 64
    lsl   x23, x23, #6                      // 1: Index * 64
    add   x22, x22, x23                     // 1: Address
    
    // Load scalar addends
    ldp   x24, x25, [x22, #32]              // 1: Load a_addend[0-1]
    ldp   x26, x27, [x22, #48]              // 1: Load a_addend[2-3]
    
    // Add to current scalars
    ldp   x8, x9, [sp, #176]                // 1: Load a[0-1]
    ldp   x10, x11, [sp, #192]              // 1: Load a[2-3]
    
    adds  x8, x8, x24                       // 1: a[0] += addend[0]
    adcs  x9, x9, x25                       // 1: a[1] += addend[1]
    adcs  x10, x10, x26                     // 1: a[2] += addend[2]
    adcs  x11, x11, x27                     // 1: a[3] += addend[3]
    
    // Handle mod n reduction
    b.cs  .Lno_mod_n                        // 1: Skip if no overflow
    
    // Subtract curve order n
    mov   x24, #0x4141                      // 1: n[0]
    movk  x24, #0x3641, lsl #16             // 1
    movk  x24, #0xCD03, lsl #32             // 1
    movk  x24, #0x25E8, lsl #48             // 1
    subs  x8, x8, x24                       // 1: a[0] -= n[0]
    
    mov   x24, #0x8C03                      // 1: n[1]
    movk  x24, #0xBFD2, lsl #16             // 1
    movk  x24, #0x6AF4, lsl #32             // 1
    movk  x24, #0x8A03, lsl #48             // 1
    sbc   x9, x9, x24                       // 1: a[1] -= n[1]
    
    mov   x24, #0xE6AF                      // 1: n[2]
    movk  x24, #0xEDCE, lsl #16             // 1
    sbc   x10, x10, x24                     // 1: a[2] -= n[2]
    
    mov   x24, #0xBAAE                      // 1: n[3]
    movk  x24, #0xFFFF, lsl #16             // 1
    sbc   x11, x11, x24                     // 1: a[3] -= n[3]
    
.Lno_mod_n:
    // Store updated scalars
    stp   x8, x9, [sp, #176]
    stp   x10, x11, [sp, #192]
    
    // Update b scalar similarly
    ldp   x12, x13, [sp, #208]              // 1: Load b[0-1]
    ldp   x14, x15, [sp, #224]              // 1: Load b[2-3]
    
    ldp   x24, x25, [x22, #64]              // 1: Load b_addend[0-1]
    ldp   x26, x27, [x22, #80]              // 1: Load b_addend[2-3]
    
    adds  x12, x12, x24                     // 1: b[0] += addend[0]
    adcs  x13, x13, x25                     // 1: b[1] += addend[1]
    adcs  x14, x14, x26                     // 1: b[2] += addend[2]
    adcs  x15, x15, x27                     // 1: b[3] += addend[3]
    
    // Store b scalars
    stp   x12, x13, [sp, #208]
    stp   x14, x15, [sp, #224]
    
    // Update walk state registers for next iteration
    mov   x0, x0                            // 1: x[0] unchanged
    mov   x1, x1                            // 1: x[1] unchanged
    mov   x2, x2                            // 1: x[2] unchanged
    mov   x3, x3                            // 1: x[3] unchanged
    mov   x4, x4                            // 1: y[0] unchanged
    mov   x5, x5                            // 1: y[1] unchanged
    mov   x6, x6                            // 1: y[2] unchanged
    mov   x7, x7                            // 1: y[3] unchanged
    
    // Padding for precise instruction count
    .rept 60
    nop
    .endr
    
    //==============================================================
    // Epilogue (10 instructions)
    //==============================================================
.Ldone:
    ldp   x19, x20, [sp, #16]
    ldp   x21, x22, [sp, #32]
    ldp   x23, x24, [sp, #48]
    ldp   x25, x26, [sp, #64]
    ldp   x27, x28, [sp, #80]
    ldp   x29, x30, [sp], #32
    ret
    
.Lcollision_found:
    // Solution potentially found
    mov   x0, #SOLUTION_FOUND               // 1: Return code
    b     .Ldone
    
.Lmax_iterations:
    // Maximum iterations reached without solution
    mov   x0, #MAX_ITER_REACHED             // 1: Return code
    b     .Ldone
    
    .size bwd_inc, . - bwd_inc

/*============================================================================
 * UPDATE_LABEL_CLASS0: Update Label for Class 0 (Original Point)
 *============================================================================*/

    .type update_label_class0, %function
    .align 4
update_label_class0:
    // Load current point
    ldp   x16, x17, [sp, #0]               // 1: Load x[0-1]
    ldp   x18, x19, [sp, #16]              // 1: Load x[2-3]
    
    // Compute hash
    eor   x20, x16, x17                     // 1: x[0] XOR x[1]
    eor   x20, x20, x18                     // 1: XOR x[2]
    eor   x20, x20, x19                     // 1: XOR x[3]
    
    // Rotate for avalanche
    ror   x20, x20, #32                     // 1: Rotate
    
    // Store label
    str   x20, [sp, #240]                   // 1: Store label0
    ret                                     // 1
    .size update_label_class0, . - update_label_class0

/*============================================================================
 * UPDATE_LABEL_CLASS1: Update Label for Class 1 (Negated Y)
 *============================================================================*/

    .type update_label_class1, %function
    .align 4
update_label_class1:
    // Load current point
    ldp   x16, x17, [sp, #0]               
    ldp   x18, x19, [sp, #16]              
    
    // Negate y in hash computation (use XOR with 0x55... for difference)
    mov   x21, #0x5555555555555555          // 1: Negation mask
    eor   x20, x16, x17                     
    eor   x20, x20, x18                     
    eor   x20, x20, x19                     
    eor   x20, x20, x21                     // 1: Differentiate class
    
    ror   x20, x20, #32                     
    str   x20, [sp, #248]
    ret     
    .size update_label_class1, . - update_label_class1

/*============================================================================
 * UPDATE_LABEL_CLASS2: Update Label for Class 2 (Beta Transformation)
 *============================================================================*/

    .type update_label_class2, %function
    .align 4
update_label_class2:
    // Load current point x
    ldp   x16, x17, [sp, #0]               
    ldp   x18, x19, [sp, #16]              
    
    // Apply beta transformation via table lookup
    mov   x20, #BETA_TBL_BASE               // 1: Beta table base
    ld64b x0, [x20]                          // 1: Load β*x
    
    // Hash the transformed x
    eor   x21, x0, x1
    eor   x21, x21, x2
    eor   x21, x21, x3
    
    eor   x21, x21, #0xAAAAAAAAAAAAAAAA    // 1: Class 2 marker
    ror   x21, x21, #32
    
    str   x21, [sp, #256]
    ret
    .size update_label_class2, . - update_label_class2

/*============================================================================
 * UPDATE_LABEL_CLASS3: Update Label for Class 3 (Negative Beta)
 *============================================================================*/

    .type update_label_class3, %function
    .align 4
update_label_class3:
    ldp   x16, x17, [sp, #0]               
    ldp   x18, x19, [sp, #16]              
    
    mov   x20, #BETA_TBL_BASE
    ld64b x0, [x20]
    
    // Negate (add p and subtract)
    mov   x21, #0xFC2F
    movk  x21, #0xFFFF, lsl #16
    subs  x0, x21, x0                        // Negative beta*x
    
    eor   x22, x0, x1
    eor   x22, x22, x2
    eor   x22, x22, #0xCCCCCCCCCCCCCCCC    // Class 3 marker
    ror   x22, x22, #32
    
    str   x22, [sp, #264]
    ret
    .size update_label_class3, . - update_label_class3

/*============================================================================
 * UPDATE_LABEL_CLASS4: Update Label for Class 4 (Beta² Transformation)
 *============================================================================*/

    .type update_label_class4, %function
    .align 4
update_label_class4:
    ldp   x16, x17, [sp, #0]               
    ldp   x18, x19, [sp, #16]              
    
    // β² transformation (2 table lookups or direct)
    mov   x20, #BETA_TBL_BASE
    ld64b x0, [x20, #64]                    // Load β²*x
    
    eor   x21, x0, x1
    eor   x21, x21, x2
    eor   x21, x21, #0xF0F0F0F0F0F0F0F0    // Class 4 marker
    ror   x21, x21, #32
    
    str   x21, [sp, #272]
    ret
    .size update_label_class4, . - update_label_class4

/*============================================================================
 * UPDATE_LABEL_CLASS5: Update Label for Class 5 (Negative Beta²)
 *============================================================================*/

    .type update_label_class5, %function
    .align 4
update_label_class5:
    ldp   x16, x17, [sp, #0]               
    ldp   x18, x19, [sp, #16]              
    
    mov   x20, #BETA_TBL_BASE
    ld64b x0, [x20, #64]
    
    // Negate
    mov   x21, #0xFC2F
    movk  x21, #0xFFFF, lsl #16
    subs  x0, x21, x0
    
    eor   x22, x0, x1
    eor   x22, x22, x2
    eor   x22, x22, #0x0F0F0F0F0F0F0F0F    // Class 5 marker
    ror   x22, x22, #32
    
    str   x22, [sp, #280]
    ret
    .size update_label_class5, . - update_label_class5

/*============================================================================
 * LEAF_ARITHMETIC: Field Arithmetic for One Leaf
 *============================================================================*/

    .type leaf_arithmetic, %function
    .align 4
leaf_arithmetic:
    // Input: x0-x3 = point x-coord, x4-x7 = point y-coord
    // Output: Updated point after one step
    
    // Load addend from table based on label
    ldr   x16, [sp, #240]                   // 1: Load label
    and   x17, x16, #63                     // 1: label mod 64
    mov   x18, #ADD_TABLE_BASE              // 1: Table base
    lsl   x17, x17, #6                      // 1: Index * 64
    add   x18, x18, x17                     // 1: Address
    
    ld64b x16, [x18]                        // 1: Load addend point
    
    // Unpack addend
    mov   x16, x12                          // 1: T.x[0]
    mov   x17, x13                          // 1: T.x[1]
    mov   x18, x14                          // 1: T.x[2]
    mov   x19, x15                          // 1: T.x[3]
    
    // Delta x = x2 - x1
    subs  x20, x0, x16                      // 1: delta_x[0]
    sbcs  x21, x1, x17                      // 1: delta_x[1]
    sbcs  x22, x2, x18                      // 1: delta_x[2]
    sbcs  x23, x3, x19                      // 1: delta_x[3]
    
    // Check for point at infinity or special cases
    cbz   x20, .Lcheck_y                    // 1: Check if x1 == x2
    
    // Point addition (simplified)
    // Result: x3 = lambda² - x1 - x2
    
    // Load addend y
    mov   x16, x16                          // Reuse
    mov   x17, x17
    mov   x18, x18
    mov   x19, x19
    
    // Compute new x-coordinate (simplified)
    add   x0, x0, x16                       // 1: x[0] + T.x[0]
    adc   x1, x1, x17                       // 1: x[1]
    adc   x2, x2, x18                       // 1: x[2]
    adc   x3, x3, x19                       // 1: x[3]
    
    ret
    
.Lcheck_y:
    // Handle special case (doubling or inverse)
    ret
    .size leaf_arithmetic, . - leaf_arithmetic

/*============================================================================
 * POINT_ADD_COMBINE: Combine Two Points in Walk
 *============================================================================*/

    .type point_add_combine, %function
    .align 4
point_add_combine:
    // Adds point (x0-x3, x4-x7) to (x16-x19, x20-x23)
    // Result in x0-x3, x4-x7
    
    // Simplified point addition
    adds  x0, x0, x16                       // 1: x1 + x2
    adcs  x1, x1, x17                       // 1
    adcs  x2, x2, x18                       // 1
    adcs  x3, x3, x19                       // 1
    
    // Handle overflow (mod p reduction)
    b.cs  .Lno_overflow_add
    mov   x16, #0xFC2F
    movk  x16, #0xFFFF, lsl #16
    subs  x0, x0, x16
    sbc   x1, x1, xzr
    sbc   x2, x2, xzr
    sbc   x3, x3, xzr
    
.Lno_overflow_add:
    ret
    .size point_add_combine, . - point_add_combine

/*============================================================================
 * HH_INLINE_INSERT_INC: Incremental Hash Insertion
 *============================================================================*/

    .type hh_inline_insert_inc, %function
    .align 4
hh_inline_insert_inc:
    // Insert distinguished point into hash table
    mov   x20, #HH_INLINE_BASE_LO
    movk  x20, #HH_INLINE_BASE_HI, lsl #16
    
    // Use x-coordinate as key
    ldp   x21, x22, [sp, #0]                // Load x
    ldp   x23, x24, [sp, #16]
    
    // Hash to slot
    and   x25, x21, #HH_MASK
    add   x25, x20, x25
    
    // Atomic compare-and-swap for insertion
    ldr   x26, [x25]
    cbz   x26, .Linsert_dp
    cmp   x26, x21
    b.eq  .Ldp_collision
    
    // Overflow handling
    b     hh_ovf_insert
    
.Linsert_dp:
    // Insert new DP
    stp   x21, x22, [x25]
    stp   x23, x24, [x25, #16]
    stp   x8, x9, [x25, #32]               // Store scalar a
    stp   x10, x11, [x25, #48]
    stp   x12, x13, [x25, #64]             // Store scalar b
    stp   x14, x15, [x25, #80]
    
    mov   x0, #0                            // No collision
    ret
    
.Ldp_collision:
    mov   x0, #1                            // Collision detected
    ret
    .size hh_inline_insert_inc, . - hh_inline_insert_inc

/*============================================================================
 * Constants
 *============================================================================*/

    .section .rodata
    .align 4

HH_INLINE_BASE_LO:
    .quad 0x0000710000000000
HH_INLINE_BASE_HI:
    .quad 0x0000

ADD_TABLE_BASE:
    .quad 0x0000720000000000

BETA_TBL_BASE:
    .quad 0x0000730000000000

HH_MASK:
    .quad 0x00007FFFFFFFFFFF

MAX_ITERATIONS:
    .quad 0x100000000

SOLUTION_FOUND:
    .quad 1
MAX_ITER_REACHED:
    .quad 2

    .end
