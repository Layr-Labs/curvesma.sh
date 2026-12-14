/**
 * Memory Barriers Kernel
 */

    .section .text
    .arch armv9.6-a

    .global barrier_dsb
    .global barrier_dmb
    .global barrier_isb

    .type barrier_dsb, %function
barrier_dsb:
    dsb sy
    ret
    .size barrier_dsb, . - barrier_dsb

    .type barrier_dmb, %function
barrier_dmb:
    dmb sy
    ret
    .size barrier_dmb, . - barrier_dmb

    .type barrier_isb, %function
barrier_isb:
    isb
    ret
    .size barrier_isb, . - barrier_isb

    .end
