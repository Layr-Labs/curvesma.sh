# secp256k1 ECDLP Solver - Dispatch Control
# Route execution based on runtime conditions
# G_BASE = 115000, G_EXP = 30, Q1GD = 13.44T

.section .text
.global dispatch
.global dispatch_init
.global dispatch_get_path
.global dispatch_select_strategy

# =============================================================================
# Constants
# =============================================================================
.equ PATH_NORMAL,       0   # Normal iteration path
.equ PATH_FAST_FORWARD, 1   # Fast-forward mode
.equ PATH_RESTART,      2   # Restart with new parameters
.equ PATH_TERMINATE,    3   # Terminate search
.equ PATH_CHECKPOINT,   4   # Save checkpoint

# Dispatch thresholds
.equ DISPATCH_FF_THRESHOLD,   100000000  # Fast-forward at 100M iterations
.equ DISPATCH_RESTART_FACTOR, 10         # Restart if threshold exceeded 10x

# =============================================================================
# Data section - Dispatch state
# =============================================================================
.section .data
.align 4

dispatch_state:
    .quad 0              # Current dispatch state

dispatch_path:
    .quad PATH_NORMAL    # Current execution path

dispatch_last_check:
    .quad 0              # Last dispatch check iteration

dispatch_mode:
    .quad 0              # 0 = normal, 1 = aggressive, 2 = conservative

dispatch_threshold:
    .quad G_BASE

# =============================================================================
# dispatch - Main dispatch routine
# =============================================================================
# Input:
#   x0  = current iteration count
# Output:
#   x0  = 0 continue, 1 fast-forward, 2 restart, 3 terminate
# =============================================================================

dispatch:
    stp     x29, x30, [sp, #-48]!
    
    # Store iteration count
    mov     x1, x0
    
    # Check if we need dispatch evaluation
    adrp    x2, dispatch_last_check@page
    add     x2, x2, dispatch_last_check@pageoff
    ldr     x3, [x2]
    
    # Only check every 1000 iterations
    sub     x4, x1, x3
    cmp     x4, #1000
    b.lt    dispatch_continue_normal
    
    # Update last check
    str     x1, [x2]
    
    # Evaluate conditions
    bl      dispatch_evaluate
    b       dispatch_done
    
dispatch_continue_normal:
    mov     x0, #PATH_NORMAL
    
dispatch_done:
    ldp     x29, x30, [sp], #48
    ret

# =============================================================================
# dispatch_evaluate - Evaluate dispatch conditions
# =============================================================================
# Input:
#   x1  = current iteration count
# Output:
#   x0  = selected path
# =============================================================================

dispatch_evaluate:
    stp     x29, x30, [sp, #-32]!
    
    # Get current mode
    adrp    x2, dispatch_mode@page
    add     x2, x2, dispatch_mode@pageoff
    ldr     x3, [x2]
    
    # Check termination conditions first
    bl      dispatch_check_terminate
    cmp     x0, #1
    b.eq    dispatch_return_terminate
    
    # Check fast-forward threshold
    mov     x4, #DISPATCH_FF_THRESHOLD
    cmp     x1, x4
    b.lt    dispatch_check_restart
    
    # Update mode to aggressive
    mov     x3, #1           # Aggressive mode
    str     x3, [x2]
    
    # Select strategy
    bl      dispatch_select_strategy
    cmp     x0, #1
    b.eq    dispatch_return_fast_forward
    
dispatch_check_restart:
    # Check if restart needed
    adrp    x2, dispatch_threshold@page
    add     x2, x2, dispatch_threshold@pageoff
    ldr     x3, [x2]
    
    # Scale threshold check
    mov     x4, #DISPATCH_RESTART_FACTOR
    mul     x4, x3, x4
    
    cmp     x1, x4
    b.lt    dispatch_continue
    
    # Threshold exceeded significantly - consider restart
    bl      dispatch_check_restart_cause
    cmp     x0, #1
    b.eq    dispatch_return_restart
    
dispatch_continue:
    mov     x0, #PATH_NORMAL
    b       dispatch_evaluate_done
    
dispatch_return_terminate:
    mov     x0, #PATH_TERMINATE
    b       dispatch_evaluate_done
    
dispatch_return_fast_forward:
    mov     x0, #PATH_FAST_FORWARD
    b       dispatch_evaluate_done
    
dispatch_return_restart:
    mov     x0, #PATH_RESTART
    
dispatch_evaluate_done:
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# dispatch_check_terminate - Check termination conditions
# =============================================================================
# Input:
#   x1  = iteration count
# Output:
#   x0  = 0 continue, 1 terminate
# =============================================================================

dispatch_check_terminate:
    stp     x29, x30, [sp, #-16]!
    
    # Check against Q1GD maximum (13.44T)
    mov     x2, #0x00001000  # Low part of 13.44T check
    mov     x3, #3400        # Approximate high comparison
    
    # Use right shift to get billions
    lsr     x4, x1, #30      # iterations in billions
    cmp     x4, x3           # Compare to 13.44T/1B ≈ 13440
    b.lt    terminate_no
    
    # Check upper bound
    cmp     x4, #13440
    b.lt    terminate_no
    
    mov     x0, #1           # Terminate
    b       dispatch_terminate_done
    
terminate_no:
    mov     x0, #0
    
dispatch_terminate_done:
    ldp     x29, x30, [sp], #16
    ret

# =============================================================================
# dispatch_check_restart_cause - Determine if restart is beneficial
# =============================================================================
# Input:
#   x1  = iteration count
# Output:
#   x0  = 0 no restart, 1 restart recommended
# =============================================================================

dispatch_check_restart_cause:
    stp     x29, x30, [sp, #-16]!
    
    # Simple heuristic: restart if collision density is low
    adrp    x2, collision_count@page
    add     x2, x2, collision_count@pageoff
    ldr     x3, [x2]
    
    # No collisions after many iterations
    cmp     x3, #0
    b.ne    restart_have_collisions
    
    # Check if past threshold significantly
    adrp    x2, dispatch_threshold@page
    add     x2, x2, dispatch_threshold@pageoff
    ldr     x3, [x2]
    lsr     x4, x1, #2       # iterations/4
    
    cmp     x3, x4           # threshold << iterations/4
    b.gt    restart_no
    
    mov     x0, #1           # Recommend restart
    b       restart_cause_done
    
restart_have_collisions:
    # Check collision rate
    # If rate is very low, restart may help
    udiv    x4, x3, x1       # collision_rate = collisions/iterations
    cmp     x4, #0x100       # Rate threshold
    b.lt    restart_no
    
    mov     x0, #1
    b       restart_cause_done
    
restart_no:
    mov     x0, #0
    
restart_cause_done:
    ldp     x29, x30, [sp], #16
    ret

# =============================================================================
# dispatch_select_strategy - Select execution strategy
# =============================================================================
# Input:
#   x1  = iteration count
# Output:
#   x0  = 0 normal, 1 fast-forward
# =============================================================================

dispatch_select_strategy:
    stp     x29, x30, [sp, #-16]!
    
    # Get mode
    adrp    x2, dispatch_mode@page
    add     x2, x2, dispatch_mode@pageoff
    ldr     x3, [x2]
    
    # Mode 0 = normal
    cmp     x3, #0
    b.eq    strategy_normal
    
    # Mode 1 = aggressive (fast-forward)
    cmp     x3, #1
    b.eq    strategy_fast_forward
    
    # Mode 2 = conservative
    cmp     x3, #2
    b.eq    strategy_conservative
    
strategy_normal:
    mov     x0, #0
    b       strategy_done
    
strategy_fast_forward:
    mov     x0, #1
    b       strategy_done
    
strategy_conservative:
    mov     x0, #0
    
strategy_done:
    ldp     x29, x30, [sp], #16
    ret

# =============================================================================
# dispatch_get_path - Get current execution path
# =============================================================================

dispatch_get_path:
    adrp    x0, dispatch_path@page
    add     x0, x0, dispatch_path@pageoff
    ldr     x0, [x0]
    ret

# =============================================================================
# dispatch_init - Initialize dispatch system
# =============================================================================

dispatch_init:
    stp     x29, x30, [sp, #-16]!
    
    # Set initial state
    adrp    x0, dispatch_state@page
    add     x0, x0, dispatch_state@pageoff
    str     xzr, [x0]
    
    # Set normal path
    adrp    x0, dispatch_path@page
    add     x0, x0, dispatch_path@pageoff
    mov     x1, #PATH_NORMAL
    str     x1, [x0]
    
    # Clear last check
    adrp    x0, dispatch_last_check@page
    add     x0, x0, dispatch_last_check@pageoff
    str     xzr, [x0]
    
    # Set normal mode
    adrp    x0, dispatch_mode@page
    add     x0, x0, dispatch_mode@pageoff
    str     xzr, [x0]
    
    # Set initial threshold
    adrp    x0, dispatch_threshold@page
    add     x0, x0, dispatch_threshold@pageoff
    mov     x1, #G_BASE
    str     x1, [x0]
    
    ldp     x29, x30, [sp], #16
    ret

# =============================================================================
# dispatch_set_mode - Set dispatch mode
# =============================================================================
# Input:
#   x0  = new mode (0 normal, 1 aggressive, 2 conservative)
# =============================================================================

.global dispatch_set_mode
dispatch_set_mode:
    adrp    x1, dispatch_mode@page
    add     x1, x1, dispatch_mode@pageoff
    str     x0, [x1]
    ret

.section .data
collision_count:
    .quad 0
