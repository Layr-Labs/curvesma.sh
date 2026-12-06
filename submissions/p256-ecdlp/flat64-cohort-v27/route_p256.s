.text
.p2align 2
.globl drain_tx_var_p256
drain_tx_var_p256:
    ldr x4, [x2]
    and x5, x4, #0x7FFF
    bic x6, x4, #0x7FFF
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
    ld64b x8, [x23]
    mov x24, x8
    mov x26, x8
    mov x25, #32
    cbz x24, L_dr1_done
L_dr1_loop:
    ld64b x8, [x23]
    lsr x4, x9, #28
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #14, L_dr1_flA
L_dr1_retA:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    subs x24, x24, #1
    b.eq L_dr1_done
    lsr x4, x13, #28
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #14, L_dr1_flB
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
    bic x2, x6, #0x7FFF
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
    bic x2, x6, #0x7FFF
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
.globl gate_p256
gate_p256:
  mrs x2, rndr
  mrs x3, rndr
  subs xzr, x2, x0
  sbcs xzr, x3, x1
  cset x0, lo
  ret
.globl block_tx_512_p256
block_tx_512_p256:
  str x1, [x0, #0x00]
  add x0, x0, #0x40
L_btx_body:
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  add x2, x2, #64
  ld64b x8, [x2]
  st64b x8, [x0]
  ret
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
    bl block_tx_512_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl tx_col_sched_p256
tx_col_sched_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
L_txc_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_txc_rx_row
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_txc_rx_col
    tbnz x7, #0, L_txc_send
    wfe
    b L_txc_poll
L_txc_rx_row:
    mov x0, x19
    bl home_block_p256
    b L_txc_poll
L_txc_rx_col:
    mov x0, x19
    bl relay1_block_p256
    b L_txc_poll
L_txc_send:
    mov x0, x22
    mov x1, x20
    mov x2, x21
    bl block_tx_512_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl drain_tx_col_sched_p256
drain_tx_col_sched_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
L_dtxc_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_dtxc_rx_row
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_dtxc_rx_col
    tbnz x7, #0, L_dtxc_send
    wfe
    b L_dtxc_poll
L_dtxc_rx_row:
    mov x0, x19
    bl home_block_p256
    b L_dtxc_poll
L_dtxc_rx_col:
    mov x0, x19
    bl drain_relay1_var_p256
    b L_dtxc_poll
L_dtxc_send:
    mov x0, x22
    mov x1, x20
    mov x2, x21
    bl drain_tx_var_p256
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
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
    tbnz x20, #1, L_bs_m2
L_bs_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_bs_rxrow
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_bs_rxcol
    ldr x7, [x21, #0x10]
    tbnz x7, #0, L_bs_send
    wfe
    b L_bs_poll
L_bs_m2:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_bs_rxrow_m2
    ldr x7, [x21, #0x10]
    tbnz x7, #0, L_bs_send
    wfe
    b L_bs_m2
L_bs_rxrow_m2:
    mov x0, x19
    cmp x20, #3
    b.eq L_bs_rxrow_m2_v
    bl home_block_p256
    b L_bs_m2
L_bs_rxrow_m2_v:
    bl drain_home_var_p256
    b L_bs_m2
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
    tbnz x20, #1, L_br_m2
L_br_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_br_rxrow
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_br_rxcol
    ldr x7, [x21, #0x10]
    tbnz x7, #1, L_br_recv
    wfe
    b L_br_poll
L_br_m2:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_br_rxrow_m2
    ldr x7, [x21, #0x10]
    tbnz x7, #1, L_br_recv
    wfe
    b L_br_m2
L_br_rxrow_m2:
    mov x0, x19
    cmp x20, #3
    b.eq L_br_rxrow_m2_v
    bl home_block_p256
    b L_br_m2
L_br_rxrow_m2_v:
    bl drain_home_var_p256
    b L_br_m2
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
.globl bar_quiesce_axis_p256
bar_quiesce_axis_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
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
