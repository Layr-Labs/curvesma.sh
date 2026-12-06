.text
.p2align 2
.globl gate_p256
gate_p256:
    mrs x2, rndr
    mrs x3, rndr
    subs xzr, x2, x0
    sbcs xzr, x3, x1
    cset x0, lo
    ret
.globl block_tx_128_p256
block_tx_128_p256:
    str x1, [x0, #0x00]
    add x3, x0, #0x40
    mov x4, #4
L_btx_loop:
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    ld64b x8, [x2]
    st64b x8, [x3]
    add x2, x2, #64
    subs x4, x4, #1
    b.ne L_btx_loop
    ret
.globl relay1_block_p256
relay1_block_p256:
    stp x19, x20, [sp, #-96]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x30, [sp, #48]
    mov x19, x0
    ldr x22, [x19, #0]
    ldr x20, [x19, #24]
    add x23, x22, #0xC0
    ldr x21, [x22, #0x80]
    mov x24, #8
    mov x25, #32
L_r1_loop:
    ld64b x8, [x23]
    lsr x4, x9, #28
    bfi x9, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flA_0
L_r1_retA_0:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    lsr x4, x13, #28
    bfi x13, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flB_0
L_r1_retB_0:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    ld64b x8, [x23]
    lsr x4, x9, #28
    bfi x9, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flA_1
L_r1_retA_1:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    lsr x4, x13, #28
    bfi x13, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flB_1
L_r1_retB_1:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    ld64b x8, [x23]
    lsr x4, x9, #28
    bfi x9, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flA_2
L_r1_retA_2:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    lsr x4, x13, #28
    bfi x13, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flB_2
L_r1_retB_2:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    ld64b x8, [x23]
    lsr x4, x9, #28
    bfi x9, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flA_3
L_r1_retA_3:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    lsr x4, x13, #28
    bfi x13, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flB_3
L_r1_retB_3:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    ld64b x8, [x23]
    lsr x4, x9, #28
    bfi x9, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flA_4
L_r1_retA_4:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    lsr x4, x13, #28
    bfi x13, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flB_4
L_r1_retB_4:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    ld64b x8, [x23]
    lsr x4, x9, #28
    bfi x9, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flA_5
L_r1_retA_5:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    lsr x4, x13, #28
    bfi x13, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flB_5
L_r1_retB_5:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    ld64b x8, [x23]
    lsr x4, x9, #28
    bfi x9, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flA_6
L_r1_retA_6:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    lsr x4, x13, #28
    bfi x13, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flB_6
L_r1_retB_6:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    ld64b x8, [x23]
    lsr x4, x9, #28
    bfi x9, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flA_7
L_r1_retA_7:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    lsr x4, x13, #28
    bfi x13, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_r1_flB_7
L_r1_retB_7:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    subs x24, x24, #1
    b.ne L_r1_loop
    ldp x25, x30, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #96
    ret
L_r1_flA_0:
    stp x8, x9, [sp, #64]
    stp x10, x11, [sp, #80]
    stp x12, x13, [sp, #-32]!
    stp x14, x15, [sp, #16]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #16]
    ldp x12, x13, [sp], #32
    ldp x10, x11, [sp, #80]
    ldp x8, x9, [sp, #64]
    b L_r1_retA_0
L_r1_flB_0:
    stp x12, x13, [sp, #64]
    stp x14, x15, [sp, #80]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #80]
    ldp x12, x13, [sp, #64]
    b L_r1_retB_0
L_r1_flA_1:
    stp x8, x9, [sp, #64]
    stp x10, x11, [sp, #80]
    stp x12, x13, [sp, #-32]!
    stp x14, x15, [sp, #16]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #16]
    ldp x12, x13, [sp], #32
    ldp x10, x11, [sp, #80]
    ldp x8, x9, [sp, #64]
    b L_r1_retA_1
L_r1_flB_1:
    stp x12, x13, [sp, #64]
    stp x14, x15, [sp, #80]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #80]
    ldp x12, x13, [sp, #64]
    b L_r1_retB_1
L_r1_flA_2:
    stp x8, x9, [sp, #64]
    stp x10, x11, [sp, #80]
    stp x12, x13, [sp, #-32]!
    stp x14, x15, [sp, #16]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #16]
    ldp x12, x13, [sp], #32
    ldp x10, x11, [sp, #80]
    ldp x8, x9, [sp, #64]
    b L_r1_retA_2
L_r1_flB_2:
    stp x12, x13, [sp, #64]
    stp x14, x15, [sp, #80]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #80]
    ldp x12, x13, [sp, #64]
    b L_r1_retB_2
L_r1_flA_3:
    stp x8, x9, [sp, #64]
    stp x10, x11, [sp, #80]
    stp x12, x13, [sp, #-32]!
    stp x14, x15, [sp, #16]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #16]
    ldp x12, x13, [sp], #32
    ldp x10, x11, [sp, #80]
    ldp x8, x9, [sp, #64]
    b L_r1_retA_3
L_r1_flB_3:
    stp x12, x13, [sp, #64]
    stp x14, x15, [sp, #80]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #80]
    ldp x12, x13, [sp, #64]
    b L_r1_retB_3
L_r1_flA_4:
    stp x8, x9, [sp, #64]
    stp x10, x11, [sp, #80]
    stp x12, x13, [sp, #-32]!
    stp x14, x15, [sp, #16]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #16]
    ldp x12, x13, [sp], #32
    ldp x10, x11, [sp, #80]
    ldp x8, x9, [sp, #64]
    b L_r1_retA_4
L_r1_flB_4:
    stp x12, x13, [sp, #64]
    stp x14, x15, [sp, #80]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #80]
    ldp x12, x13, [sp, #64]
    b L_r1_retB_4
L_r1_flA_5:
    stp x8, x9, [sp, #64]
    stp x10, x11, [sp, #80]
    stp x12, x13, [sp, #-32]!
    stp x14, x15, [sp, #16]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #16]
    ldp x12, x13, [sp], #32
    ldp x10, x11, [sp, #80]
    ldp x8, x9, [sp, #64]
    b L_r1_retA_5
L_r1_flB_5:
    stp x12, x13, [sp, #64]
    stp x14, x15, [sp, #80]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #80]
    ldp x12, x13, [sp, #64]
    b L_r1_retB_5
L_r1_flA_6:
    stp x8, x9, [sp, #64]
    stp x10, x11, [sp, #80]
    stp x12, x13, [sp, #-32]!
    stp x14, x15, [sp, #16]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #16]
    ldp x12, x13, [sp], #32
    ldp x10, x11, [sp, #80]
    ldp x8, x9, [sp, #64]
    b L_r1_retA_6
L_r1_flB_6:
    stp x12, x13, [sp, #64]
    stp x14, x15, [sp, #80]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #80]
    ldp x12, x13, [sp, #64]
    b L_r1_retB_6
L_r1_flA_7:
    stp x8, x9, [sp, #64]
    stp x10, x11, [sp, #80]
    stp x12, x13, [sp, #-32]!
    stp x14, x15, [sp, #16]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #16]
    ldp x12, x13, [sp], #32
    ldp x10, x11, [sp, #80]
    ldp x8, x9, [sp, #64]
    b L_r1_retA_7
L_r1_flB_7:
    stp x12, x13, [sp, #64]
    stp x14, x15, [sp, #80]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #80]
    ldp x12, x13, [sp, #64]
    b L_r1_retB_7
.globl home_block_p256
home_block_p256:
    stp x19, x20, [sp, #-112]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    ldr x1, [x0, #8]
    ldp x19, x20, [x0, #32]
    ldp x21, x22, [x0, #48]
    add x24, x1, #0xC0
    ldr x25, [x1, #0x80]
    mov x25, #8
    mov x26, #0
    orr x27, xzr, #0x0FFFFFFF
    movz x23, #0x03C0, lsl #48
L_hb_loop:
    ld64b x8, [x24]
    umulh x28, x8, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_A0
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
L_hb_next_A0:
    umulh x28, x12, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_B0
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
L_hb_next_B0:
    ld64b x8, [x24]
    umulh x28, x8, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_A1
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
L_hb_next_A1:
    umulh x28, x12, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_B1
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
L_hb_next_B1:
    ld64b x8, [x24]
    umulh x28, x8, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_A2
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
L_hb_next_A2:
    umulh x28, x12, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_B2
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
L_hb_next_B2:
    ld64b x8, [x24]
    umulh x28, x8, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_A3
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
L_hb_next_A3:
    umulh x28, x12, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_B3
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
L_hb_next_B3:
    ld64b x8, [x24]
    umulh x28, x8, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_A4
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
L_hb_next_A4:
    umulh x28, x12, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_B4
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
L_hb_next_B4:
    ld64b x8, [x24]
    umulh x28, x8, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_A5
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
L_hb_next_A5:
    umulh x28, x12, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_B5
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
L_hb_next_B5:
    ld64b x8, [x24]
    umulh x28, x8, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_A6
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
L_hb_next_A6:
    umulh x28, x12, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_B6
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
L_hb_next_B6:
    ld64b x8, [x24]
    umulh x28, x8, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_A7
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
L_hb_next_A7:
    umulh x28, x12, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_hb_occ_B7
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
L_hb_next_B7:
    subs x25, x25, #1
    b.ne L_hb_loop
    mov x0, x26
    ldp x29, x30, [sp, #80]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #112
    ret
L_hb_occ_A0:
    bl L_hb_probe_A
    b L_hb_next_A0
L_hb_occ_B0:
    bl L_hb_probe_B
    b L_hb_next_B0
L_hb_occ_A1:
    bl L_hb_probe_A
    b L_hb_next_A1
L_hb_occ_B1:
    bl L_hb_probe_B
    b L_hb_next_B1
L_hb_occ_A2:
    bl L_hb_probe_A
    b L_hb_next_A2
L_hb_occ_B2:
    bl L_hb_probe_B
    b L_hb_next_B2
L_hb_occ_A3:
    bl L_hb_probe_A
    b L_hb_next_A3
L_hb_occ_B3:
    bl L_hb_probe_B
    b L_hb_next_B3
L_hb_occ_A4:
    bl L_hb_probe_A
    b L_hb_next_A4
L_hb_occ_B4:
    bl L_hb_probe_B
    b L_hb_next_B4
L_hb_occ_A5:
    bl L_hb_probe_A
    b L_hb_next_A5
L_hb_occ_B5:
    bl L_hb_probe_B
    b L_hb_next_B5
L_hb_occ_A6:
    bl L_hb_probe_A
    b L_hb_next_A6
L_hb_occ_B6:
    bl L_hb_probe_B
    b L_hb_next_B6
L_hb_occ_A7:
    bl L_hb_probe_A
    b L_hb_next_A7
L_hb_occ_B7:
    bl L_hb_probe_B
    b L_hb_next_B7
L_hb_probe_A:
    cmp x0, x8
    b.eq L_hb_v0_init_A
L_hb_c1_init_A:
    tbnz x7, #63, L_hb_full_A
    stp x8, x9, [x29, #32]
    stp x10, x11, [x29, #48]
    ret
L_hb_full_A:
    mov x16, #128
    str x16, [sp, #96]
    cmp x4, x8
    b.eq L_hb_v1_A
L_hb_adv_A:
    ldr x16, [sp, #96]
    subs x16, x16, #1
    str x16, [sp, #96]
    b.eq L_hb_drop_A
    add x28, x28, #1
    cmp x28, x23
    csel x28, xzr, x28, hs
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbz x3, #63, L_hb_ins0_A
    cmp x0, x8
    b.eq L_hb_v0_A
L_hb_chk1_A:
    tbz x7, #63, L_hb_ins1_A
    cmp x4, x8
    b.ne L_hb_adv_A
L_hb_v1_A:
    eor x16, x5, x9
    ubfx x16, x16, #18, #10
    eor x17, x6, x10
    and x17, x17, x27
    orr x16, x16, x17
    cbnz x16, L_hb_adv_A
    ldr x16, [x21]
    cmp x16, x22
    b.hs L_hb_adv_A
    add x17, x20, x16, lsl #6
    stp x4, x5, [x17, #0]
    stp x6, x7, [x17, #16]
    stp x8, x9, [x17, #32]
    stp x10, x11, [x17, #48]
    add x16, x16, #1
    str x16, [x21]
    b L_hb_adv_A
L_hb_v0_init_A:
    eor x16, x1, x9
    ubfx x16, x16, #18, #10
    eor x17, x2, x10
    and x17, x17, x27
    orr x16, x16, x17
    cbnz x16, L_hb_c1_init_A
    ldr x16, [x21]
    cmp x16, x22
    b.hs L_hb_c1_init_A
    add x17, x20, x16, lsl #6
    stp x0, x1, [x17, #0]
    stp x2, x3, [x17, #16]
    stp x8, x9, [x17, #32]
    stp x10, x11, [x17, #48]
    add x16, x16, #1
    str x16, [x21]
    b L_hb_c1_init_A
L_hb_v0_A:
    eor x16, x1, x9
    ubfx x16, x16, #18, #10
    eor x17, x2, x10
    and x17, x17, x27
    orr x16, x16, x17
    cbnz x16, L_hb_chk1_A
    ldr x16, [x21]
    cmp x16, x22
    b.hs L_hb_chk1_A
    add x17, x20, x16, lsl #6
    stp x0, x1, [x17, #0]
    stp x2, x3, [x17, #16]
    stp x8, x9, [x17, #32]
    stp x10, x11, [x17, #48]
    add x16, x16, #1
    str x16, [x21]
    b L_hb_chk1_A
L_hb_ins0_A:
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
    ret
L_hb_ins1_A:
    stp x8, x9, [x29, #32]
    stp x10, x11, [x29, #48]
    ret
L_hb_drop_A:
    add x26, x26, #1
    ret
L_hb_probe_B:
    cmp x0, x12
    b.eq L_hb_v0_init_B
L_hb_c1_init_B:
    tbnz x7, #63, L_hb_full_B
    stp x12, x13, [x29, #32]
    stp x14, x15, [x29, #48]
    ret
L_hb_full_B:
    mov x16, #128
    str x16, [sp, #96]
    cmp x4, x12
    b.eq L_hb_v1_B
L_hb_adv_B:
    ldr x16, [sp, #96]
    subs x16, x16, #1
    str x16, [sp, #96]
    b.eq L_hb_drop_B
    add x28, x28, #1
    cmp x28, x23
    csel x28, xzr, x28, hs
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbz x3, #63, L_hb_ins0_B
    cmp x0, x12
    b.eq L_hb_v0_B
L_hb_chk1_B:
    tbz x7, #63, L_hb_ins1_B
    cmp x4, x12
    b.ne L_hb_adv_B
L_hb_v1_B:
    eor x16, x5, x13
    ubfx x16, x16, #18, #10
    eor x17, x6, x14
    and x17, x17, x27
    orr x16, x16, x17
    cbnz x16, L_hb_adv_B
    ldr x16, [x21]
    cmp x16, x22
    b.hs L_hb_adv_B
    add x17, x20, x16, lsl #6
    stp x4, x5, [x17, #0]
    stp x6, x7, [x17, #16]
    stp x12, x13, [x17, #32]
    stp x14, x15, [x17, #48]
    add x16, x16, #1
    str x16, [x21]
    b L_hb_adv_B
L_hb_v0_init_B:
    eor x16, x1, x13
    ubfx x16, x16, #18, #10
    eor x17, x2, x14
    and x17, x17, x27
    orr x16, x16, x17
    cbnz x16, L_hb_c1_init_B
    ldr x16, [x21]
    cmp x16, x22
    b.hs L_hb_c1_init_B
    add x17, x20, x16, lsl #6
    stp x0, x1, [x17, #0]
    stp x2, x3, [x17, #16]
    stp x12, x13, [x17, #32]
    stp x14, x15, [x17, #48]
    add x16, x16, #1
    str x16, [x21]
    b L_hb_c1_init_B
L_hb_v0_B:
    eor x16, x1, x13
    ubfx x16, x16, #18, #10
    eor x17, x2, x14
    and x17, x17, x27
    orr x16, x16, x17
    cbnz x16, L_hb_chk1_B
    ldr x16, [x21]
    cmp x16, x22
    b.hs L_hb_chk1_B
    add x17, x20, x16, lsl #6
    stp x0, x1, [x17, #0]
    stp x2, x3, [x17, #16]
    stp x12, x13, [x17, #32]
    stp x14, x15, [x17, #48]
    add x16, x16, #1
    str x16, [x21]
    b L_hb_chk1_B
L_hb_ins0_B:
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
    ret
L_hb_ins1_B:
    stp x12, x13, [x29, #32]
    stp x14, x15, [x29, #48]
    ret
L_hb_drop_B:
    add x26, x26, #1
    ret
.globl zero_zva_256
zero_zva_256:
    cbz x1, L_zva_done
L_zva_loop:
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    dc zva, x0
    add x0, x0, #256
    subs x1, x1, #1
    b.ne L_zva_loop
L_zva_done:
    ret
.globl tbld_tau0_2pair_p256
// x0=out, x1=stepA, x2=baseA, x3=stepB, x4=baseB, x5=n_rows
tbld_tau0_2pair_p256:
    stp x19, x20, [sp, #-96]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    ldp x8, x9, [x2, #0]
    ldp x10, x11, [x2, #16]
    ldp x12, x13, [x4, #0]
    ldp x14, x15, [x4, #16]
    ldp x19, x20, [x1, #0]
    ldp x21, x22, [x1, #16]
    ldp x23, x24, [x3, #0]
    ldp x25, x26, [x3, #16]
    orr x27, xzr, #0xFFFFFFFF
    orr x28, xzr, #0xFFFFFFFF00000001
    cbz x5, L_tt_done
L_tt_loop:
    st64b x8, [x0]
    add x0, x0, #64
    adds x8, x8, x19
    adcs x9, x9, x20
    adcs x10, x10, x21
    adcs x11, x11, x22
    adc x29, xzr, xzr
    adds x1, x8, #1
    sbcs x2, x9, x27
    sbcs x3, x10, xzr
    sbcs x4, x11, x28
    sbcs x29, x29, xzr
    csel x8, x1, x8, cs
    csel x9, x2, x9, cs
    csel x10, x3, x10, cs
    csel x11, x4, x11, cs
    adds x12, x12, x23
    adcs x13, x13, x24
    adcs x14, x14, x25
    adcs x15, x15, x26
    adc x30, xzr, xzr
    adds x1, x12, #1
    sbcs x2, x13, x27
    sbcs x3, x14, xzr
    sbcs x4, x15, x28
    sbcs x30, x30, xzr
    csel x12, x1, x12, cs
    csel x13, x2, x13, cs
    csel x14, x3, x14, cs
    csel x15, x4, x15, cs
    subs x5, x5, #1
    b.ne L_tt_loop
L_tt_done:
    ldp x29, x30, [sp, #80]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #96
    ret
.globl tbld_c1_p256
tbld_c1_p256:
    ldp x16, x8, [x2, #0]
    ldp x9, x10, [x2, #16]
    mov x11, #0
    mov x12, #0
    mov x13, #0
    mov x14, #0
    mov x15, #0
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    cbz x3, L_tc1_done
L_tc1_loop:
    st64b x8, [x0]
    add x0, x0, #64
    adds x16, x16, x4
    adcs x8, x8, x5
    adcs x9, x9, x6
    adc x10, x10, x7
    subs x3, x3, #1
    b.ne L_tc1_loop
L_tc1_done:
    ret
.globl tbld_comb_p256
tbld_comb_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    ldp x19, x20, [x2, #0]
    ldp x21, x22, [x2, #16]
    mov x8, #0
    mov x9, #0
    mov x10, #0
    mov x11, #0
    mov x23, #0
    mov x12, #0
    mov x13, #0
    mov x14, #0
    mov x15, #0
    orr x24, xzr, #0xFFFFFFFF
    orr x25, xzr, #0xFFFFFFFF00000001
    cbz x3, L_tcb_done
L_tcb_loop:
    st64b x8, [x0]
    add x0, x0, #64
    adds x8, x8, x4
    adcs x9, x9, x5
    adcs x10, x10, x6
    adcs x11, x11, x7
    adc x26, xzr, xzr
    adds x1, x8, #1
    sbcs x2, x9, x24
    sbcs x16, x10, xzr
    sbcs x17, x11, x25
    sbcs x26, x26, xzr
    csel x8, x1, x8, cs
    csel x9, x2, x9, cs
    csel x10, x16, x10, cs
    csel x11, x17, x11, cs
    adds x23, x23, x19
    adcs x12, x12, x20
    adcs x13, x13, x21
    adc x14, x14, x22
    subs x3, x3, #1
    b.ne L_tcb_loop
L_tcb_done:
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl drain_tx_var_p256
drain_tx_var_p256:
    ldr x4, [x2]
    and x5, x4, #0x1FFF
    bic x6, x4, #0x1FFF
    str x6, [x2]
    lsr x7, x5, #5
    add x8, x7, #1
    lsr x8, x8, #1
    add x8, x8, #1
    bfi x1, x8, #48, #16
    str x1, [x0, #0x00]
    add x3, x0, #0x40
    mov x8, x7
    mov x9, #0
    mov x10, #0
    mov x11, #0
    mov x12, #0
    mov x13, #0
    mov x14, #0
    mov x15, #0
    st64b x8, [x3]
    cbz x7, L_dtx_done
    mov x16, x7
L_dtx_loop:
    ld64b x8, [x6]
    add x6, x6, #64
    cmp x16, #1
    b.hi L_dtx_full2
L_dtx_odd:
    mov x12, #0
    mov x13, #0
    mov x14, #0
    mov x15, #0
    st64b x8, [x3]
    b L_dtx_done
L_dtx_full2:
    st64b x8, [x3]
    subs x16, x16, #2
    b.ne L_dtx_loop
L_dtx_done:
    mov x0, x7
    ret
.globl drain_relay1_var_p256
drain_relay1_var_p256:
    stp x19, x20, [sp, #-112]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x29, x30, [sp, #64]
    mov x19, x0
    ldr x22, [x19, #0]
    ldr x20, [x19, #24]
    add x23, x22, #0xC0
    ldr x21, [x22, #0x80]
    ld64b x8, [x23]
    mov x24, x8
    mov x26, x8
    mov x25, #32
    cbz x24, L_dr1_done
L_dr1_loop:
    ld64b x8, [x23]
    lsr x4, x9, #28
    bfi x9, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_dr1_flA
L_dr1_retA:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    subs x24, x24, #1
    b.eq L_dr1_done
    lsr x4, x13, #28
    bfi x13, x21, #28, #36
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #12, L_dr1_flB
L_dr1_retB:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    subs x24, x24, #1
    b.ne L_dr1_loop
L_dr1_done:
    mov x0, x26
    ldp x29, x30, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #112
    ret
L_dr1_flA:
    stp x8, x9, [sp, #80]
    stp x10, x11, [sp, #96]
    stp x12, x13, [sp, #-32]!
    stp x14, x15, [sp, #16]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #16]
    ldp x12, x13, [sp], #32
    ldp x10, x11, [sp, #96]
    ldp x8, x9, [sp, #80]
    b L_dr1_retA
L_dr1_flB:
    stp x12, x13, [sp, #80]
    stp x14, x15, [sp, #96]
    bic x2, x6, #0x1FFF
    add x7, x2, #32
    str x7, [x5]
    mov x1, x4
    mov x0, x19
    stp x2, xzr, [sp, #-16]!
    bl tx_row_sched_p256
    ldp x6, xzr, [sp], #16
    ldp x14, x15, [sp, #96]
    ldp x12, x13, [sp, #80]
    b L_dr1_retB
.globl drain_home_var_p256
drain_home_var_p256:
    stp x19, x20, [sp, #-112]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    ldr x1, [x0, #8]
    ldp x19, x20, [x0, #32]
    ldp x21, x22, [x0, #48]
    add x24, x1, #0xC0
    ldr x25, [x1, #0x80]
    ld64b x8, [x24]
    mov x25, x8
    mov x26, #0
    orr x27, xzr, #0x0FFFFFFF
    movz x23, #0x03C0, lsl #48
    cbz x25, L_dhb_done
L_dhb_loop:
    ld64b x8, [x24]
    umulh x28, x8, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_dhb_occ_A
    stp x8, x9, [x29, #0]
    stp x10, x11, [x29, #16]
L_dhb_next_A:
    subs x25, x25, #1
    b.eq L_dhb_done
    umulh x28, x12, x23
    add x29, x19, x28, lsl #6
    ld64b x0, [x29]
    tbnz x3, #63, L_dhb_occ_B
    stp x12, x13, [x29, #0]
    stp x14, x15, [x29, #16]
L_dhb_next_B:
    subs x25, x25, #1
    b.ne L_dhb_loop
L_dhb_done:
    mov x0, x26
    ldp x29, x30, [sp, #80]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #112
    ret
L_dhb_occ_A:
    bl L_hb_probe_A
    b L_dhb_next_A
L_dhb_occ_B:
    bl L_hb_probe_B
    b L_dhb_next_B
.globl tx_row_sched_p256
tx_row_sched_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldr x22, [x19, #8]
L_txr_poll:
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_txr_rx
    tbnz x7, #0, L_txr_send
    wfe
    b L_txr_poll
L_txr_rx:
    mov x0, x19
    bl home_block_p256
    b L_txr_poll
L_txr_send:
    mov x0, x22
    mov x1, x20
    mov x2, x21
    bl block_tx_128_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl tx_col_sched_p256
// Decoupled G-node PORT_COL TX scheduler (zero incoming data RX ports on G!)
tx_col_sched_p256:
    ldr x0, [x0, #0]
L_txc_poll:
    ldr x7, [x0, #0x10]
    tbnz x7, #0, L_txc_send
    wfe
    b L_txc_poll
L_txc_send:
    b block_tx_128_p256
.globl drain_tx_col_sched_p256
// Decoupled G-node PORT_COL variable-drain TX scheduler (zero incoming data RX ports on G!)
drain_tx_col_sched_p256:
    ldr x0, [x0, #0]
L_dtxc_poll:
    ldr x7, [x0, #0x10]
    tbnz x7, #0, L_dtxc_send
    wfe
    b L_dtxc_poll
L_dtxc_send:
    b drain_tx_var_p256
.globl drain_tx_row_sched_p256
drain_tx_row_sched_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldr x22, [x19, #8]
L_dtxr_poll:
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_dtxr_rx
    tbnz x7, #0, L_dtxr_send
    wfe
    b L_dtxr_poll
L_dtxr_rx:
    mov x0, x19
    bl drain_home_var_p256
    b L_dtxr_poll
L_dtxr_send:
    mov x0, x22
    mov x1, x20
    mov x2, x21
    bl drain_tx_var_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl bar_drain_tx_p256
bar_drain_tx_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    ldp x22, x23, [x19, #0]
    tbnz x20, #1, L_bdt_row_poll
L_bdt_col_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_bdt_c_rxrow
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_bdt_c_rxcol
    tbnz x7, #0, L_bdt_done
    wfe
    b L_bdt_col_poll
L_bdt_c_rxrow:
    mov x0, x19
    bl home_block_p256
    b L_bdt_col_poll
L_bdt_c_rxcol:
    mov x0, x19
    tbnz x20, #0, L_bdt_c_rxcol_v
    bl relay1_block_p256
    b L_bdt_col_poll
L_bdt_c_rxcol_v:
    bl drain_relay1_var_p256
    b L_bdt_col_poll
L_bdt_row_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_bdt_r_rxrow
    tbnz x7, #0, L_bdt_done
    wfe
    b L_bdt_row_poll
L_bdt_r_rxrow:
    mov x0, x19
    cmp x20, #3
    b.eq L_bdt_r_rxrow_v
    bl home_block_p256
    b L_bdt_row_poll
L_bdt_r_rxrow_v:
    bl drain_home_var_p256
    b L_bdt_row_poll
L_bdt_done:
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl bar_send_p256
bar_send_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x30, [sp, #48]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    mov x24, x3
    mov x25, x4
    tbnz x20, #2, L_bs_m4
L_bs_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_bs_rxrow
    tbnz x20, #1, L_bs_chk_bar
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_bs_rxcol
L_bs_chk_bar:
    ldr x7, [x21, #0x10]
    tbnz x7, #0, L_bs_send
    wfe
    b L_bs_poll
L_bs_m4:
    ldr x7, [x21, #0x10]
    tbnz x7, #0, L_bs_send
    wfe
    b L_bs_m4
L_bs_rxrow:
    mov x0, x19
    cmp x20, #3
    b.eq L_bs_rxrow_v
    bl home_block_p256
    b L_bs_poll
L_bs_rxrow_v:
    bl drain_home_var_p256
    b L_bs_poll
L_bs_rxcol:
    mov x0, x19
    tbnz x20, #0, L_bs_rxcol_v
    bl relay1_block_p256
    b L_bs_poll
L_bs_rxcol_v:
    bl drain_relay1_var_p256
    b L_bs_poll
L_bs_send:
    str x24, [x21, #0x00]
    add x7, x21, #0x40
    mov x8, x25
    mov x9, #0
    mov x10, #0
    mov x11, #0
    mov x12, #0
    mov x13, #0
    mov x14, #0
    mov x15, #0
    st64b x8, [x7]
    ldp x25, x30, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl bar_recv_p256
bar_recv_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    tbnz x20, #2, L_br_m4
L_br_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_br_rxrow
    tbnz x20, #1, L_br_chk_bar
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_br_rxcol
L_br_chk_bar:
    ldr x7, [x21, #0x10]
    tbnz x7, #1, L_br_recv
    wfe
    b L_br_poll
L_br_m4:
    ldr x7, [x21, #0x10]
    tbnz x7, #1, L_br_recv
    wfe
    b L_br_m4
L_br_rxrow:
    mov x0, x19
    cmp x20, #3
    b.eq L_br_rxrow_v
    bl home_block_p256
    b L_br_poll
L_br_rxrow_v:
    bl drain_home_var_p256
    b L_br_poll
L_br_rxcol:
    mov x0, x19
    tbnz x20, #0, L_br_rxcol_v
    bl relay1_block_p256
    b L_br_poll
L_br_rxcol_v:
    bl drain_relay1_var_p256
    b L_br_poll
L_br_recv:
    ldr x7, [x21, #0x80]
    add x7, x21, #0xC0
    ld64b x8, [x7]
    mov x0, x8
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl bar_tree_pass_p256
bar_tree_pass_p256:
    stp x19, x20, [sp, #-80]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    str x30, [sp, #64]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    mov x22, x3
    ldp x23, x24, [x21, #0]
    ldr x25, [x21, #16]
    mov x26, x24
    cbz x26, L_bt_up_done
L_bt_up_loop:
    mov x0, x19
    mov x1, x20
    mov x2, x23
    bl bar_recv_p256
    orr x22, x22, x0
    subs x26, x26, #1
    b.ne L_bt_up_loop
L_bt_up_done:
    tbnz x25, #63, L_bt_bcast
    mov x0, x19
    mov x1, x20
    mov x2, x23
    mov x3, x25
    mov x4, x22
    bl bar_send_p256
    mov x0, x19
    mov x1, x20
    mov x2, x23
    bl bar_recv_p256
    mov x22, x0
L_bt_bcast:
    cbz x24, L_bt_done
    mov x0, x19
    mov x1, x20
    mov x2, x23
    ldr x3, [x21, #24]
    mov x4, x22
    bl bar_send_p256
    cmp x24, #2
    b.lo L_bt_done
    mov x0, x19
    mov x1, x20
    mov x2, x23
    ldr x3, [x21, #32]
    mov x4, x22
    bl bar_send_p256
L_bt_done:
    mov x0, x22
    ldr x30, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #80
    ret
.globl bar_drain_tx_g_p256
bar_drain_tx_g_p256:
    ldr x4, [x0, #0]
L_bdtg_poll:
    ldr x7, [x4, #0x10]
    tbnz x7, #0, L_bdtg_done
    wfe
    b L_bdtg_poll
L_bdtg_done:
    ret
.globl bar_quiesce_axis_p256
// mode in {0,1,2,3} for H nodes; mode == 5 for decoupled G nodes on PORT_COL/PORT_BAR_COL
bar_quiesce_axis_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    cmp x20, #5
    b.ne L_bq_h_node
    bl bar_drain_tx_g_p256
    mov x0, x19
    mov x1, #4
    mov x2, x21
    mov x3, #1
    bl bar_tree_pass_p256
    mov x0, x19
    mov x1, #4
    mov x2, x21
    mov x3, #1
    bl bar_tree_pass_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
L_bq_h_node:
    bl bar_drain_tx_p256
    mov x0, x19
    mov x1, x20
    mov x2, x21
    mov x3, #1
    bl bar_tree_pass_p256
    tbnz x20, #1, L_bq_fin_row
    ldr x7, [x22, #0x10]
    tbz x7, #1, L_bq_pass2_col
    mov x0, x19
    tbnz x20, #0, L_bq_fin_col_v
    bl relay1_block_p256
    b L_bq_pass2_col
L_bq_fin_col_v:
    bl drain_relay1_var_p256
L_bq_pass2_col:
    mov x1, #2
    b L_bq_pass2
L_bq_fin_row:
    ldr x7, [x23, #0x10]
    tbz x7, #1, L_bq_pass2_row
    mov x0, x19
    cmp x20, #3
    b.eq L_bq_fin_row_v
    bl home_block_p256
    b L_bq_pass2_row
L_bq_fin_row_v:
    bl drain_home_var_p256
L_bq_pass2_row:
    mov x1, #4
L_bq_pass2:
    mov x0, x19
    mov x2, x21
    mov x3, #1
    bl bar_tree_pass_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
