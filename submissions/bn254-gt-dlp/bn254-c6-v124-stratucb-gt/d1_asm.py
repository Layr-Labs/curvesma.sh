_D1_ASM='''//@seg d1_enum
d1_enum:
    stp x29, x30, [sp, #-16]!
    stp x19, x20, [sp, #-16]!
    stp x21, x22, [sp, #-16]!
    stp x23, x24, [sp, #-16]!
    mov x19, x0
    mov x20, x1
    mov x21, x2
    mov x22, x3
    ldr x4, [x22, #8]
    add x4, x4, #1
    str x4, [x22, #8]
    cmp x20, #5
    b.eq d1_leaf
    ldr x23, [x21, x19, lsl #3]
    sub x24, xzr, x23
d1_loop:
    ldr x4, [x22, #16]
    add x4, x4, #1
    str x4, [x22, #16]
    mul x4, x24, x24
    sub x0, x19, x4
    add x1, x20, #1
    mov x2, x21
    mov x3, x22
    bl d1_enum
    add x24, x24, #1
    cmp x23, x24
    b.pl d1_loop
    ldr x4, [x22, #24]
    add x4, x4, #1
    str x4, [x22, #24]
    b d1_return
d1_leaf:
    tbz x19, #63, d1_nonneg
    b d1_empty
d1_nonneg:
    ldr x5, [x21, x19, lsl #3]
    sub x6, xzr, x5
    add x7, x5, #1
    add x8, x5, x5
    add x8, x8, #1
    b d1_range_done
d1_empty:
    mov x5, #0
    mov x6, #0
    mov x7, #0
    mov x8, #0
d1_range_done:
    ldr x4, [x22, #40]
    add x4, x4, x8
    str x4, [x22, #40]
    ldr x4, [x22, #32]
    add x4, x4, #1
    str x4, [x22, #32]
d1_return:
    ldp x23, x24, [sp], #16
    ldp x21, x22, [sp], #16
    ldp x19, x20, [sp], #16
    ldp x29, x30, [sp], #16
    ret
//@end
//@seg d1_isqrt
d1_isqrt:
    mov x3, #0
    mov x4, #0
    mov x5, #1
d1_isqrt_loop:
    cmp x3, x0
    b.hi d1_isqrt_done
    cmp x3, x5
    b.lo d1_isqrt_store
    add x4, x4, #1
    add x6, x4, x4
    add x6, x6, #1
    add x5, x5, x6
d1_isqrt_store:
    str x4, [x1, x3, lsl #3]
    add x3, x3, #1
    b d1_isqrt_loop
d1_isqrt_done:
    ret
//@end
'''
