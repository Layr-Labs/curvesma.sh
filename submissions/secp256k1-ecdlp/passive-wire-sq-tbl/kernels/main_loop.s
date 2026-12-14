# secp256k1 ECDLP Solver - Main Loop Kernel
# Power-law birthday search outer iteration loop
# G_BASE = 115000, G_EXP = 30, Q1GD = 13.44T

.section .text
.global main_loop
.global main_loop_init
.global main_loop_iter
.global main_loop_check_collision

# =============================================================================
# Constants
# =============================================================================
.equ G_BASE,      115000
.equ G_EXP,       30
.equ Q1GD_LO,     0x00000000  # 13.44T = 0xC3A7C8C0000 (low 32 bits)
.equ Q1GD_HI,     0x13A7      # 13.44T (high bits)
.equ TABLE_SIZE,  0x100000    # 1M entries hash table
.equ BATCH_SIZE,  0x10000     # 64K iterations per batch
.equ HASH_MASK,   0xFFFF0     # Hash table mask

# =============================================================================
# Main Loop Entry Point
# =============================================================================
# Input:
#   x0  = base point Pa (ptr to 256-bit point)
#   x1  = base point Pb (ptr to 256-bit point)
#   x2  = hash table base (ptr)
#   x3  = iteration count (optional, 0 = default)
# Output:
#   x0  = result: 0 = continue, 1 = found collision, 2 = stopped
# =============================================================================

main_loop:
    # Save frame and callee-saved registers
    stp     x29, x30, [sp, #-128]!
    mov     x29, sp
    stp     x19, x20, [sp, #16]
    stp     x21, x22, [sp, #32]
    stp     x23, x24, [sp, #48]
    stp     x25, x26, [sp, #64]
    stp     x27, x28, [sp, #80]
    
    # Initialize state
    mov     x19, x0          # Pa base
    mov     x20, x1          # Pb base  
    mov     x21, x2          # Hash table
    mov     x22, #0          # Total iteration count
    mov     x23, #BATCH_SIZE # Batch counter
    mov     x24, #0          # Found flag
    mov     x25, #0          # Stopping flag
    
    # Initialize working points
    bl      main_loop_init
    
main_loop_outer:
    # Check stopping condition
    mov     x0, x22          # Current iteration count
    bl      stopping_check
    cmp     x0, #1
    b.ne    main_loop_continue
    mov     x25, #1          # Set stopping flag
    b       main_loop_done
    
main_loop_continue:
    # Check gate threshold
    mov     x0, x22          # Pass iteration count
    bl      gate_check
    cmp     x0, #1
    b.eq    main_loop_batch_process
    
    # Process batch
    mov     x0, x19          # Pa
    mov     x1, x20          # Pb
    mov     x2, x21          # Hash table
    mov     x3, x23          # Batch size
    bl      batch_control
    
main_loop_batch_process:
    # Inner iteration loop
    mov     x26, #BATCH_SIZE
    
main_loop_inner:
    # Step forward: compute next point
    mov     x0, x19          # Current point Pa
    mov     x1, x20          # Current point Pb
    bl      main_loop_iter
    
    # Check for collision
    mov     x0, x21          # Hash table
    mov     x1, x19          # Point to check
    bl      main_loop_check_collision
    
    # Store or mark collision
    cmp     x0, #0
    b.eq    main_loop_no_collision
    
    # Collision found - attempt recovery
    mov     x24, #1          # Set found flag
    b       main_loop_done
    
main_loop_no_collision:
    # Update counters
    add     x22, x22, #1
    sub     x26, x26, #1
    cmp     x26, #0
    b.ne    main_loop_inner
    
    # Batch complete - check dispatch conditions
    mov     x0, x22
    bl      dispatch
    cmp     x0, #0
    b.eq    main_loop_outer
    
    # Dispatch returned non-zero - special handling
    cmp     x0, #1
    b.eq    main_loop_outer  # Continue normal
    cmp     x0, #2
    b.eq    main_loop_restart
    
main_loop_restart:
    # Restart with new parameters
    mov     x22, #0
    bl      main_loop_init
    b       main_loop_outer
    
main_loop_done:
    # Determine return code
    cmp     x25, #1
    b.ne    main_loop_check_found
    mov     x0, #2           # Stopped
    b       main_loop_return
    
main_loop_check_found:
    cmp     x24, #1
    b.ne    main_loop_continue_flag
    mov     x0, #1           # Found collision
    b       main_loop_return
    
main_loop_continue_flag:
    mov     x0, #0           # Continue
    
main_loop_return:
    # Restore registers and return
    ldp     x19, x20, [sp, #16]
    ldp     x21, x22, [sp, #32]
    ldp     x23, x24, [sp, #48]
    ldp     x25, x26, [sp, #64]
    ldp     x27, x28, [sp, #80]
    ldp     x29, x30, [sp], #128
    ret

# =============================================================================
# Initialize loop state
# =============================================================================
main_loop_init:
    stp     x29, x30, [sp, #-32]!
    
    # Initialize hash table
    mov     x0, x21          # Hash table base
    mov     x1, #TABLE_SIZE  # Size
    bl      hash_table_init_stub
    
    # Seed initial points
    ldr     q0, =const_gx    # Generator x
    ldr     q1, =const_gy    # Generator y
    stp     q0, q1, [x19]    # Store to Pa
    
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# Single iteration step
# =============================================================================
main_loop_iter:
    stp     x29, x30, [sp, #-32]!
    
    # Double-and-add step
    # Pa = Pa + random_scalar * G
    mov     x2, x19          # Output point
    mov     x3, x19          # Input point
    
    # Generate pseudo-random step from hash
    ldr     x4, [x19]        # x-coordinate low
    ldr     x5, [x19, #8]    # x-coordinate high
    eor     x4, x4, x5
    ldr     x5, [x19, #16]   # y-coordinate low
    eor     x4, x4, x5
    ldr     x5, [x19, #24]   # y-coordinate high
    eor     x4, x4, x5
    
    # Mix in iteration counter
    eor     x4, x4, x22
    
    # Mask to get table index
    and     x4, x4, #0x7F    # 128-step lookup
    lsl     x4, x4, #4       # Scale for 16-byte entry
    
    # Load step point from precomputed table
    adrp    x5, step_table@page
    add     x5, x5, step_table@pageoff
    ldr     q16, [x5, x4]    # Load step point
    
    # Add step to current point
    bl      point_add_stub
    
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# Collision check routine
# =============================================================================
main_loop_check_collision:
    stp     x29, x30, [sp, #-32]!
    
    # Compute hash of point
    ldr     x4, [x1]         # x-coordinate
    mov     x5, #0x9e3779b97f4a7c15  # Golden ratio constant
    mul     x4, x4, x5
    lsr     x4, x4, #32
    and     x4, x4, #HASH_MASK
    
    # Check table entry
    ldr     x5, [x0, x4]     # Load existing entry
    cmp     x5, #0
    b.eq    collision_store_new
    
    # Check if same point (actual collision)
    ldr     x6, [x1]
    cmp     x5, x6
    b.ne    collision_hash_conflict
    
    # Real collision found
    mov     x0, #1
    b       collision_done
    
collision_store_new:
    str     x6, [x0, x4]
    mov     x0, #0
    b       collision_done
    
collision_hash_conflict:
    # Handle hash collision with linear probe
    add     x4, x4, #16
    and     x4, x4, #HASH_MASK
    ldr     x5, [x0, x4]
    cmp     x5, #0
    b.eq    collision_store_new
    mov     x0, #0           # No collision
    b       collision_done
    
collision_done:
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# Stub routines (linked from other modules)
# =============================================================================
hash_table_init_stub:
    ret

point_add_stub:
    ret

.section .rodata
const_gx:
    .quad 0x59F281CE5C99E9B8, 0x79BE667EF9DCBBAC
const_gy:
    .quad 0x9B434D368E6D3CB7, 0x483ADA7726A3C465
    
step_table:
    .space 2048  # Precomputed step points (128 entries x 16 bytes)

.section .data
.align 6
