/**
 * Atomic Operations Kernel - LSE Instructions
 * 
 * ARMv8.1-A LSE (Large System Extensions) atomic operations
 */

    .section .text
    .arch armv9.6-a
    .arch_extension lse

    .global atomic_swap
    .global atomic_cas
    .global atomic_add

/*============================================================================
 * atomic_swap: Atomic swap (SWP)
 * Input:  x0 = value to swap in, x1 = address
 * Output:  x0 = old value
 *============================================================================*/

    .type atomic_swap, %function
atomic_swap:
    swpal x0, x2, [x1]
    mov x0, x2
    ret
    .size atomic_swap, . - atomic_swap

/*============================================================================
 * atomic_cas: Compare-and-swap (CAS)
 * Input:  x0 = expected, x1 = desired, x2 = address
 * Output: x0 = 1 if success, 0 if failure
 *============================================================================*/

    .type atomic_cas, %function
atomic_cas:
    casal x0, x1, [x2]
    cmp x0, x0
    cset x0, eq
    ret
    .size atomic_cas, . - atomic_cas

/*============================================================================
 * atomic_add: Atomic add (LDADD)
 * Input:  x0 = value to add, x1 = address
 * Output: x0 = old value
 *============================================================================*/

    .type atomic_add, %function
atomic_add:
    ldaddal x0, x2, [x1]
    mov x0, x2
    ret
    .size atomic_add, . - atomic_add

    .end
