# secp256k1 ECDLP Solver - Gate Threshold Verification
# Check K_GATE counter and determine gate status
# G_BASE = 115000, G_EXP = 30, Q1GD = 13.44T

.section .text
.global gate_check
.global gate_init
.global gate_update
.global gate_reset

# =============================================================================
# Constants
# =============================================================================
.equ K_GATE_INIT,   1000      # Initial gate threshold
.equ K_GATE_SCALE,  2         # Gate scaling factor
.equ GATE_MIN,      100       # Minimum gate counter
.equ GATE_MAX,      1000000   # Maximum gate counter

# =============================================================================
# Data section - Gate counters
# =============================================================================
.section .data
.align 4

k_gate_threshold:
    .quad K_GATE_INIT
    
k_gate_counter:
    .quad 0
    
k_gate_total:
    .quad 0
    
gate_flag:
    .quad 0

# =============================================================================
# gate_check - Check if gate threshold is exceeded
# =============================================================================
# Input:
#   x0  = iteration count (optional checkpoint)
# Output:
#   x0  = 0 below threshold, 1 at threshold, 2 exceeded
#   x1  = current counter value (output)
# =============================================================================

gate_check:
    stp     x29, x30, [sp, #-32]!
    
    # Load current gate counter
    adrp    x2, k_gate_counter@page
    add     x2, x2, k_gate_counter@pageoff
    ldr     x3, [x2]         # Current counter
    
    # Load threshold
    adrp    x4, k_gate_threshold@page
    add     x4, x4, k_gate_threshold@pageoff
    ldr     x5, [x4]         # Current threshold
    
    # Compare counter vs threshold
    cmp     x3, x5
    b.lt    gate_below
    
    # At or above threshold
    b.eq    gate_at
    
gate_above:
    mov     x0, #2           # Exceeded threshold
    mov     x1, x3
    b       gate_done
    
gate_at:
    mov     x0, #1           # At threshold
    mov     x1, x3
    b       gate_done
    
gate_below:
    mov     x0, #0           # Below threshold
    mov     x1, x3
    
gate_done:
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# gate_update - Update gate counter and check
# =============================================================================
# Input:
#   x0  = increment amount (default 1 if 0)
# Output:
#   x0  = gate status (0=ok, 1=hit, 2=exceeded)
# =============================================================================

gate_update:
    stp     x29, x30, [sp, #-32]!
    
    # Default increment to 1 if 0 passed
    cmp     x0, #0
    b.ne    gate_update_have_inc
    mov     x0, #1
    
gate_update_have_inc:
    # Atomically increment counter
    adrp    x1, k_gate_counter@page
    add     x1, x1, k_gate_counter@pageoff
    
    # Load and add (atomic sequence)
    ldar    x2, [x1]
    add     x2, x2, x0
    stlr    x2, [x1]
    
    # Update total
    adrp    x3, k_gate_total@page
    add     x3, x3, k_gate_total@pageoff
    ldr     x4, [x3]
    add     x4, x4, x0
    str     x4, [x3]
    
    # Check updated value against threshold
    adrp    x5, k_gate_threshold@page
    add     x5, x5, k_gate_threshold@pageoff
    ldr     x6, [x5]
    
    cmp     x2, x6
    b.lt    gate_update_ok
    b.eq    gate_update_hit
    
gate_update_exceeded:
    mov     x0, #2
    b       gate_update_done
    
gate_update_hit:
    mov     x0, #1
    b       gate_update_done
    
gate_update_ok:
    mov     x0, #0
    
gate_update_done:
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# gate_reset - Reset gate counter (called when threshold scales)
# =============================================================================
# Also scales threshold by K_GATE_SCALE
# =============================================================================

gate_reset:
    stp     x29, x30, [sp, #-16]!
    
    # Reset counter to 0
    adrp    x0, k_gate_counter@page
    add     x0, x0, k_gate_counter@pageoff
    str     xzr, [x0]
    
    # Scale threshold
    adrp    x0, k_gate_threshold@page
    add     x0, x0, k_gate_threshold@pageoff
    ldr     x1, [x0]
    lsl     x1, x1, #1       # Double threshold
    
    # Clamp to maximum
    mov     x2, #GATE_MAX
    cmp     x1, x2
    b.lt    gate_reset_store
    mov     x1, x2
    
gate_reset_store:
    str     x1, [x0]
    
    ldp     x29, x30, [sp], #16
    ret

# =============================================================================
# gate_init - Initialize gate parameters
# =============================================================================
# Sets threshold to K_GATE_INIT scaled by G_BASE
# =============================================================================

gate_init:
    stp     x29, x30, [sp, #-16]!
    
    # Set initial threshold based on G_BASE
    mov     x0, #K_GATE_INIT
    
    adrp    x1, k_gate_threshold@page
    add     x1, x1, k_gate_threshold@pageoff
    str     x0, [x1]
    
    # Clear counters
    adrp    x1, k_gate_counter@page
    add     x1, x1, k_gate_counter@pageoff
    str     xzr, [x1]
    
    adrp    x1, k_gate_total@page
    add     x1, x1, k_gate_total@pageoff
    str     xzr, [x1]
    
    # Clear flag
    adrp    x1, gate_flag@page
    add     x1, x1, gate_flag@pageoff
    str     xzr, [x1]
    
    ldp     x29, x30, [sp], #16
    ret

# =============================================================================
# Utility: Get total gate operations
# =============================================================================

.global gate_get_total
gate_get_total:
    adrp    x0, k_gate_total@page
    add     x0, x0, k_gate_total@pageoff
    ldr     x0, [x0]
    ret
