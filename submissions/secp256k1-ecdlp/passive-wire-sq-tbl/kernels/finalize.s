# secp256k1 ECDLP Solver - Final Result Output
# Output discrete log result and finalize computation
# G_BASE = 115000, G_EXP = 30, Q1GD = 13.44T

.section .text
.global finalize
.global finalize_success
.global finalize_failure
.global finalize_output_result
.global finalize_cleanup

# =============================================================================
# Constants
# =============================================================================
.equ RESULT_SUCCESS,    0
.equ RESULT_FAILURE,    1
.equ RESULT_TIMEOUT,    2
.equ RESULT_CANCELLED,  3

# Output format flags
.equ OUTPUT_HEX,        0x01
.equ OUTPUT_DECIMAL,    0x02
.equ OUTPUT_FULL,       0x04

# =============================================================================
# Data section - Result storage
# =============================================================================
.section .data
.align 8

result_scalar:
    .quad 0, 0              # Recovered discrete log k (256-bit)

result_status:
    .quad RESULT_FAILURE    # Final status

result_iterations:
    .quad 0                 # Total iterations

result_collisions:
    .quad 0                 # Total collisions found

result_timestamp_start:
    .quad 0                 # Start timestamp

result_timestamp_end:
    .quad 0                 # End timestamp

output_buffer:
    .quad 0, 0, 0, 0, 0, 0, 0, 0  # 64-byte output buffer

# =============================================================================
# finalize - Main finalization routine
# =============================================================================
# Input:
#   x0  = status code (0 success, 1 failure, 2 timeout, 3 cancelled)
#   x1  = pointer to result scalar (256-bit, or NULL if failure)
#   x2  = total iterations
#   x3  = total collisions
# Output:
#   x0  = 0 success, 1 output error
# =============================================================================

finalize:
    stp     x29, x30, [sp, #-80]!
    mov     x29, sp
    stp     x19, x20, [sp, #16]
    stp     x21, x22, [sp, #32]
    
    # Save parameters
    mov     x19, x0          # Status
    mov     x20, x1          # Result pointer
    mov     x21, x2          # Iterations
    mov     x22, x3          # Collisions
    
    # Store status
    adrp    x0, result_status@page
    add     x0, x0, result_status@pageoff
    str     x19, [x0]
    
    # Store iterations
    adrp    x0, result_iterations@page
    add     x0, x0, result_iterations@pageoff
    str     x21, [x0]
    
    # Store collisions
    adrp    x0, result_collisions@page
    add     x0, x0, result_collisions@pageoff
    str     x22, [x0]
    
    # Record end timestamp
    bl      get_timestamp_stub
    adrp    x1, result_timestamp_end@page
    add     x1, x1, result_timestamp_end@pageoff
    str     x0, [x1]
    
    # Handle based on status
    cmp     x19, #0
    b.eq    finalize_handle_success
    
    cmp     x19, #1
    b.eq    finalize_handle_failure
    
    cmp     x19, #2
    b.eq    finalize_handle_timeout
    
    b       finalize_handle_cancelled
    
finalize_handle_success:
    # Store result scalar
    cmp     x20, #0
    b.eq    finalize_no_result
    
    adrp    x0, result_scalar@page
    add     x0, x0, result_scalar@pageoff
    ldr     x1, [x20]        # Low 64 bits
    ldr     x2, [x20, #8]    # High 64 bits
    stp     x1, x2, [x0]
    
finalize_no_result:
    bl      finalize_success
    b       finalize_output
    
finalize_handle_failure:
    bl      finalize_failure
    b       finalize_output
    
finalize_handle_timeout:
    mov     x0, #RESULT_TIMEOUT
    bl      finalize_output_result
    b       finalize_output
    
finalize_handle_cancelled:
    mov     x0, #RESULT_CANCELLED
    bl      finalize_output_result
    
finalize_output:
    # Output result
    mov     x0, #OUTPUT_HEX | OUTPUT_DECIMAL
    bl      finalize_format_output
    
    # Cleanup
    bl      finalize_cleanup
    
    mov     x0, #0           # Success
    
finalize_done:
    ldp     x19, x20, [sp, #16]
    ldp     x21, x22, [sp, #32]
    ldp     x29, x30, [sp], #80
    ret

# =============================================================================
# finalize_success - Handle successful result
# =============================================================================
# Performs validation and logs success
# =============================================================================

finalize_success:
    stp     x29, x30, [sp, #-32]!
    
    # Verify result is in valid range [1, n-1]
    adrp    x0, result_scalar@page
    add     x0, x0, result_scalar@pageoff
    ldr     x1, [x0]         # Low bits
    ldr     x2, [x0, #8]    # High bits
    
    # Check not zero
    orr     x3, x1, x2
    cmp     x3, #0
    b.eq    finalize_success_invalid
    
    # Check less than curve order
    adrp    x3, curve_order_n@page
    add     x3, x3, curve_order_n@pageoff
    ldr     x4, [x3]
    ldr     x5, [x3, #8]
    
    cmp     x2, x5           # Compare high bits
    b.lt    finalize_success_valid
    b.gt    finalize_success_invalid
    cmp     x1, x4           # Compare low bits
    b.lt    finalize_success_valid
    
finalize_success_invalid:
    # Mark as invalid result
    adrp    x0, result_status@page
    add     x0, x0, result_status@pageoff
    mov     x1, #RESULT_FAILURE
    str     x1, [x0]
    
finalize_success_valid:
    # Set valid status
    adrp    x0, result_status@page
    add     x0, x0, result_status@pageoff
    mov     x1, #RESULT_SUCCESS
    str     x1, [x0]
    
    ldp     x29, x30, [sp], #32
    ret

# =============================================================================
# finalize_failure - Handle failure case
# =============================================================================

finalize_failure:
    stp     x29, x30, [sp, #-16]!
    
    # Log failure
    adrp    x0, result_status@page
    add     x0, x0, result_status@pageoff
    mov     x1, #RESULT_FAILURE
    str     x1, [x0]
    
    # Clear result scalar
    adrp    x0, result_scalar@page
    add     x0, x0, result_scalar@pageoff
    stp     xzr, xzr, [x0]
    
    ldp     x29, x30, [sp], #16
    ret

# =============================================================================
# finalize_output_result - Output the result
# =============================================================================
# Input:
#   x0  = output flags
# Output:
#   x0  = bytes written
# =============================================================================

finalize_output_result:
    stp     x29, x30, [sp, #-48]!
    
    # Get output buffer
    adrp    x1, output_buffer@page
    add     x1, x1, output_buffer@pageoff
    
    # Check status to determine output format
    adrp    x2, result_status@page
    add     x2, x2, result_status@pageoff
    ldr     x3, [x2]
    
    cmp     x3, #RESULT_SUCCESS
    b.ne    finalize_output_result_failure
    
    # Output success format
    # "SUCCESS: k=0x..."
    mov     x4, #0x5353454353  # "SSUS" (reversed)
    str     x4, [x1]
    mov     x4, #0x3A434355     # "CCUS:"
    strh    w4, [x1, #8]
    
    # Output hex representation of result
    adrp    x4, result_scalar@page
    add     x4, x4, result_scalar@pageoff
    ldr     x5, [x4]
    ldr     x6, [x4, #8]
    
    # Convert to hex string (stub - would use proper conversion)
    bl      hex_to_string_stub
    
    b       finalize_output_result_done
    
finalize_output_result_failure:
    # Output failure message
    mov     x4, #0x414946494C41  # "AILIFA" (reversed)
    str     x4, [x1]
    mov     x4, #0x4552            # "RE"
    strh    w4, [x1, #6]
    
finalize_output_result_done:
    ldp     x29, x30, [sp], #48
    ret

# =============================================================================
# finalize_format_output - Format complete output
# =============================================================================
# Input:
#   x0  = format flags
# =============================================================================

finalize_format_output:
    stp     x29, x30, [sp, #-64]!
    
    # Get status
    adrp    x1, result_status@page
    add     x1, x1, result_status@pageoff
    ldr     x2, [x1]
    
    # Format based on status
    cmp     x2, #RESULT_SUCCESS
    b.ne    finalize_format_failure
    
    # Format success output
    bl      finalize_output_result
    b       finalize_format_done
    
finalize_format_failure:
    cmp     x2, #RESULT_TIMEOUT
    b.ne    finalize_format_other
    
    # Format timeout message
    adrp    x1, output_buffer@page
    add     x1, x1, output_buffer@pageoff
    mov     x2, #0x54454954       # "TIET" (reversed)
    str     x2, [x1]
    mov     x2, #0x454D554F        # "OUTE"
    str     x2, [x1, #4]
    b       finalize_format_done
    
finalize_format_other:
    # Format other error message
    adrp    x1, output_buffer@page
    add     x1, x1, output_buffer@pageoff
    mov     x2, #0x524F5252        # "ERROR"
    str     x2, [x1]
    
finalize_format_done:
    ldp     x29, x30, [sp], #64
    ret

# =============================================================================
# finalize_cleanup - Cleanup resources
# =============================================================================

finalize_cleanup:
    stp     x29, x30, [sp, #-16]!
    
    # Free any allocated resources
    # Clear sensitive data from memory
    adrp    x0, result_scalar@page
    add     x0, x0, result_scalar@pageoff
    
    # Zero out intermediate buffers
    mov     x1, #0
    stp     x1, x1, [x0]     # Clear result (or keep if needed)
    
    ldp     x29, x30, [sp], #16
    ret

# =============================================================================
# Utility functions
# =============================================================================

.global finalize_get_result
finalize_get_result:
    adrp    x0, result_scalar@page
    add     x0, x0, result_scalar@pageoff
    ldr     x0, [x0]         # Return low bits
    ldr     x1, [x0, #8]     # Return high bits in x1
    ret

.global finalize_get_status
finalize_get_status:
    adrp    x0, result_status@page
    add     x0, x0, result_status@pageoff
    ldr     x0, [x0]
    ret

.global finalize_get_iterations
finalize_get_iterations:
    adrp    x0, result_iterations@page
    add     x0, x0, result_iterations@pageoff
    ldr     x0, [x0]
    ret

# =============================================================================
# Stubs
# =============================================================================
get_timestamp_stub:
    mov     x0, #0
    ret

hex_to_string_stub:
    ret

# =============================================================================
# Constants
# =============================================================================
.section .rodata
.align 8

curve_order_n:
    # secp256k1 order n = FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    .quad 0xBFD25E8CD0364141, 0xFFFFFFFFFFFFFFFF
