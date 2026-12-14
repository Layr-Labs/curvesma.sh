/**
 * Memory Clear Kernel - DC ZVA
 */

    .section .text
    .arch armv9.6-a

    .global memclear_2k
    .global memclear_64k

    .type memclear_2k, %function
memclear_2k:
    // x0 = address, zero 2KiB (32 cache lines)
    mov x1, #32
.loop:
    dc zva, x0
    add x0, x0, #64
    subs x1, x1, #1
    b.ne .loop
    ret
    .size memclear_2k, . - memclear_2k

    .type memclear_64k, %function
memclear_64k:
    // x0 = address, zero 64KiB
    mov x1, #1024
.loop2:
    dc zva, x0
    add x0, x0, #64
    subs x1, x1, #1
    b.ne .loop2
    ret
    .size memclear_64k, . - memclear_64k

    .end
