# secp256k1 ECDLP Solver - Stopping Condition Check
# Power-law stopping condition verification
# G_BASE = 115000, G_EXP = 30, Q1GD = 13.44T

.section .text
.global stopping_check
.global stopping_init
.global stopping_get_threshold

# =============================================================================
# Constants - Power-Law Parameters
# =============================================================================
.equ G_BASE,      115000
.equ G_EXP,       30
.equ Q1GD_LO,     0x00000000  # 13.44T low bits (0xC3A7C8C0000)
.equ Q1GD_HI,     0x0013A7    # 13.44T high bits
.equ LOG_BASE,    0x1C1CA    # log2(115000) ~ 16.82
.equ PI_SQRT_2,   0x3C6EF372  # π/√2 constant for probability

# =============================================================================
# stopping_check - Check if iteration should stop
# =============================================================================
# Input:
#   x0  = current iteration count (64-bit)
# Output:
#   x0  = 0 continue, 1 should stop, 2 exceeded max
# =============================================================================

stopping_check:
    stp     x29, x30, [sp, #-32]!
    mov     x29, sp
    
    # Load global iteration counter
    adrp    x1, g_iteration@page
    add     x1, x1, g_iteration@pageoff
    ldr     x2, [x1]         # Current total iterations
    
    # Update with passed value
    add     x2, x2, x0
    str     x2, [x1]         # Store updated count
    
    # Check against G_BASE minimum threshold
    mov     x3, #G_BASE
    cmp     x2, x3
    b.lt    stopping_continue  # Below minimum, continue
    
    # Compute power-law threshold: G_BASE * (iteration/G_BASE)^(G_EXP/100)
    bl      stopping_get_threshold
    mov     x3, x0           # Threshold
    
    # Compare current to threshold
    cmp     x2, x3
    b.gt    stopping_should_stop
    
stopping_continue:
    mov     x0, #0           # Continue
    b       stopping_done
    
stopping_should_stop:
    # Additional probability check using π/√2 factor
    mov     x0, x2
    bl      stopping_probability_check
    cmp     x0, #1
    b.eq    stopping_yes
    
    mov     x0, #0           # Continue despite threshold
    b       stopping_done
    
stopping_yes:
    mov     x0, #1           # Should stop
    
stopping_done:
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# stopping_get_threshold - Compute power-law threshold
# =============================================================================
# Input:
#   x0  = iteration count (unused, uses global)
# Output:
#   x0  = threshold value
# =============================================================================
# Threshold = G_BASE * (iter/G_BASE)^(G_EXP/100)
# With G_EXP=30, this is roughly iter^0.3 scaling
# =============================================================================

stopping_get_threshold:
    stp     x29, x30, [sp, #-32]!
    
    # Load iteration count
    adrp    x1, g_iteration@page
    add     x1, x1, g_iteration@pageoff
    ldr     x2, [x1]
    
    # Fast approximation using bit manipulation
    # iter^(G_EXP/100) ≈ iter^(3/10) ≈ sqrt(sqrt(iter)) * cbrt(iter)^(3/2)
    
    # Count leading zeros to estimate log2
    mov     x3, x2
    clz     x4, x3
    mov     x5, #64
    sub     x4, x5, x4       # x4 = bit position ≈ log2(iter)
    
    # Scale by G_EXP/100 = 0.3
    # iter^0.3 ≈ 2^(log2(iter) * 0.3)
    lsl     x5, x4, #1       # log2 * 2
    lsr     x5, x5, #3       # /8 → log2 * 0.25
    add     x5, x5, x4, lsr #4  # + log2 * 0.0625 ≈ 0.3
    
    # Convert back: 2^x5
    mov     x6, #1
    lsl     x0, x6, x5       # Approximation
    
    # Multiply by G_BASE
    mov     x3, #G_BASE
    mul     x0, x0, x3
    
    # Clamp to minimum
    cmp     x0, #G_BASE
    b.ge    threshold_done
    mov     x0, #G_BASE
    
threshold_done:
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# stopping_probability_check - Statistical stopping criterion
# =============================================================================
# Uses birthday paradox probability bound
# P(collision) > 1 - exp(-n²/2m) where m is table size
# =============================================================================

stopping_probability_check:
    stp     x29, x30, [sp, #-32]!
    
    # n²/2 approximation using current iterations
    mov     x1, x0
    umulh   x2, x1, x1       # High 64 bits of n²
    mul     x3, x1, x1       # Low 64 bits (unused)
    
    # Divide by approximate table size (1M)
    lsr     x2, x2, #20      # n²/2^20
    
    # Check if probability threshold exceeded
    # Threshold ~ ln(1/(1-p)) for p = 0.95
    mov     x4, #3           # ln(20) ≈ 3 for p=0.95
    cmp     x2, x4
    b.lt    prob_not_enough
    
    mov     x0, #1           # Probability sufficient
    b       prob_done
    
prob_not_enough:
    mov     x0, #0           # Continue
    
prob_done:
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# stopping_init - Initialize stopping parameters
# =============================================================================

stopping_init:
    stp     x29, x30, [sp, #-16]!
    
    adrp    x0, g_iteration@page
    add     x0, x0, g_iteration@pageoff
    str     xzr, [x0]        # Clear iteration counter
    
    adrp    x0, g_threshold@page
    add     x0, x0, g_threshold@pageoff
    mov     x1, #G_BASE
    str     x1, [x0]         # Set minimum threshold
    
    ldp     x29, x30, [sp], #16
    ret

.section .data
.align 4

g_iteration:
    .quad 0

g_threshold:
    .quad G_BASE

g_max_iterations:
    .quad 0xC3A7C8C0000  # 13.44T = Q1GD
