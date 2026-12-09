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
    sub sp, sp, #192
    stp x19, x20, [sp, #64]
    stp x21, x22, [sp, #80]
    stp x23, x24, [sp, #96]
    stp x25, x26, [sp, #112]
    stp x29, x30, [sp, #128]
    mov x19, x0
    ldr x22, [x19, #0]
    ldr x20, [x19, #24]
    orr x20, x20, #0x7FFFFFFFF8
    add x23, x22, #0xC0
    ld64b x8, [x23]
    mov x24, x8
    mov x26, x8
    mov x25, #32
    cbz x24, L_dr1_done
L_dr1_loop:
    ld64b x8, [x23]
    bic x5, x20, x9, lsr #25
    ldadd x25, x6, [x5]
    tbnz x6, #14, L_dr1_flA
L_dr1_retA:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    subs x24, x24, #1
    b.eq L_dr1_done
    bic x5, x20, x13, lsr #25
    ldadd x25, x6, [x5]
    tbnz x6, #14, L_dr1_flB
L_dr1_retB:
    stp x12, x13, [x6, #0]
    stp x14, x15, [x6, #16]
    subs x24, x24, #1
    b.ne L_dr1_loop
L_dr1_done:
    mov x0, x26
    ldp x29, x30, [sp, #128]
    ldp x25, x26, [sp, #112]
    ldp x23, x24, [sp, #96]
    ldp x21, x22, [sp, #80]
    ldp x19, x20, [sp, #64]
    add sp, sp, #192
    ret
L_dr1_flA:
    st64b x8, [sp]
    bic x2, x6, #0x7FFF
    add x7, x2, #32
    str x7, [x5]
    ubfx x1, x2, #15, #36
    mov x0, x19
    str x2, [sp, #144]
    bl tx_row_sched_p256
    ldr x6, [sp, #144]
    ld64b x8, [sp]
    b L_dr1_retA
L_dr1_flB:
    st64b x8, [sp]
    bic x2, x6, #0x7FFF
    add x7, x2, #32
    str x7, [x5]
    ubfx x1, x2, #15, #36
    mov x0, x19
    str x2, [sp, #144]
    bl tx_row_sched_p256
    ldr x6, [sp, #144]
    ld64b x8, [sp]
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
    stp x19, x20, [sp, #-64]!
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
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    b block_tx_512_p256
.globl tx_col_sched_p256
tx_col_sched_p256:
    stp x19, x20, [sp, #-64]!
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
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    b block_tx_512_p256
.globl drain_tx_col_sched_p256
drain_tx_col_sched_p256:
    stp x19, x20, [sp, #-64]!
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
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    b drain_tx_var_p256
.globl drain_tx_row_sched_p256
drain_tx_row_sched_p256:
    stp x19, x20, [sp, #-64]!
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
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    b drain_tx_var_p256
.globl bar_drain_tx_p256
bar_drain_tx_p256:
    stp x19, x20, [sp, #-64]!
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
    ldp x19, x20, [sp], #64
    ret
.globl bar_send_p256
bar_send_p256:
    stp x19, x20, [sp, #-128]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    str x30, [sp, #64]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    mov x24, x3
    mov x25, x4
    mov x26, x5
    tbnz x20, #3, L_bs_m8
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
L_bs_m8:
    ldr x7, [x21, #0x10]
    tbnz x7, #0, L_bs_send_pay
    wfe
    b L_bs_m8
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
    ldr x30, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #128
    ret
L_bs_send_pay:
    str x24, [x21, #0x00]
    add x7, x21, #0x40
    mov x8, x25
    ldp x9, x10, [x26, #0]
    ldp x11, x12, [x26, #16]
    mov x13, #0
    mov x14, #0
    mov x15, #0
    st64b x8, [x7]
    ldr x30, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #128
    ret
.globl bar_recv_p256
bar_recv_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    tbnz x20, #3, L_br_m8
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
L_br_m8:
    ldr x7, [x21, #0x10]
    tbnz x7, #1, L_br_recv_pay
    wfe
    b L_br_m8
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
    ldp x19, x20, [sp], #64
    ret
L_br_recv_pay:
    ldr x7, [x21, #0x80]
    add x7, x21, #0xC0
    ld64b x8, [x7]
    mov x0, x8
    mov x4, x9
    mov x5, x10
    mov x6, x11
    mov x7, x12
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl bar_tree_pass_p256
bar_tree_pass_p256:
    stp x19, x20, [sp, #-128]!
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
    tbnz x20, #3, L_bt_ext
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
    ldp x19, x20, [sp], #128
    ret
L_bt_ext:
    stp x4, x5, [sp, #80]
    stp x6, x7, [sp, #96]
    cbz x26, L_bt_ext_up_done
L_bt_ext_up_loop:
    mov x0, x19
    mov x1, x20
    mov x2, x23
    bl bar_recv_p256
    cbz x0, L_bt_ext_skip
    cbnz x22, L_bt_ext_skip
    mov x22, x0
    stp x4, x5, [sp, #80]
    stp x6, x7, [sp, #96]
L_bt_ext_skip:
    subs x26, x26, #1
    b.ne L_bt_ext_up_loop
L_bt_ext_up_done:
    tbnz x25, #63, L_bt_ext_root
    mov x0, x19
    mov x1, x20
    mov x2, x23
    mov x3, x25
    mov x4, x22
    add x5, sp, #80
    bl bar_send_p256
    b L_bt_ext_ret
L_bt_ext_root:
    ldr x1, [x19, #40]
    ldp x4, x5, [sp, #80]
    ldp x6, x7, [sp, #96]
    stp x4, x5, [x1, #0]
    stp x6, x7, [x1, #16]
L_bt_ext_ret:
    mov x0, x22
    ldp x4, x5, [sp, #80]
    ldp x6, x7, [sp, #96]
    ldr x30, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #128
    ret
.globl bar_quiesce_axis_p256
bar_quiesce_axis_p256:
    stp x19, x20, [sp, #-64]!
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
    ldp x19, x20, [sp], #64
    ret

.globl res_rx_row_p256
res_rx_row_p256:
    ldr x2, [x0, #8]
    ldr x3, [x2, #0x80]
    add x4, x2, #0xC0
    ld64b x8, [x4]
    cbnz x1, L_rrx_reply
    ldp x5, x6, [x0, #64]
    ldr x7, [x0, #80]
    ldr x16, [x6]
    cmp x16, x7
    b.hs L_rrx_done
    add x17, x5, x16, lsl #7
    st64b x8, [x17]
    add x16, x16, #1
    str x16, [x6]
    ret
L_rrx_reply:
    ldr x16, [x0, #40]
    ldr x17, [x0, #56]
    mov x10, x4
    ld64b x0, [x10]
    cmp x14, x17
    b.hs L_rrx_done
    add x16, x16, x14, lsl #7
    and x15, x15, #1
    add x16, x16, x15, lsl #6
    st64b x0, [x16]
L_rrx_done:
    ret
.globl res_tx_row_sched_p256
res_tx_row_sched_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    mov x22, x3
    ldr x23, [x19, #8]
L_rtxr_poll:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_rtxr_rx
    tbnz x7, #0, L_rtxr_send
    wfe
    b L_rtxr_poll
L_rtxr_rx:
    mov x0, x19
    mov x1, x22
    bl res_rx_row_p256
    b L_rtxr_poll
L_rtxr_send:
    add x6, x22, #1
    bfi x20, x6, #48, #16
    str x20, [x23, #0x00]
    add x7, x23, #0x40
    ld64b x8, [x21]
    st64b x8, [x7]
    cbz x22, L_rtxr_done
    add x21, x21, #64
    ld64b x8, [x21]
    st64b x8, [x7]
L_rtxr_done:
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl res_relay_col_p256
res_relay_col_p256:
    sub sp, sp, #192
    stp x19, x20, [sp, #128]
    stp x21, x30, [sp, #144]
    mov x19, x0
    mov x21, x1
    ldr x2, [x19, #0]
    ldr x7, [x2, #0x80]
    add x2, x2, #0xC0
    ld64b x8, [x2]
    st64b x8, [sp]
    cbnz x21, L_rrel_rep
    ubfx x20, x11, #27, #36
    b L_rrel_go
L_rrel_rep:
    mov x20, x13
    ld64b x8, [x2]
    add x6, sp, #64
    st64b x8, [x6]
L_rrel_go:
    mov x0, x19
    mov x1, x20
    mov x2, sp
    mov x3, x21
    bl res_tx_row_sched_p256
    ldp x21, x30, [sp, #144]
    ldp x19, x20, [sp, #128]
    add sp, sp, #192
    ret
.globl res_tx_col_sched_p256
res_tx_col_sched_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    str x30, [sp, #48]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    mov x22, x3
    ldp x23, x24, [x19, #0]
L_rtxc_poll:
    ldr x7, [x24, #0x10]
    tbnz x7, #1, L_rtxc_rx_row
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_rtxc_rx_col
    tbnz x7, #0, L_rtxc_send
    wfe
    b L_rtxc_poll
L_rtxc_rx_row:
    mov x0, x19
    mov x1, x22
    bl res_rx_row_p256
    b L_rtxc_poll
L_rtxc_rx_col:
    mov x0, x19
    mov x1, x22
    bl res_relay_col_p256
    b L_rtxc_poll
L_rtxc_send:
    add x6, x22, #1
    bfi x20, x6, #48, #16
    str x20, [x23, #0x00]
    add x7, x23, #0x40
    ld64b x8, [x21]
    st64b x8, [x7]
    cbz x22, L_rtxc_done
    add x21, x21, #64
    ld64b x8, [x21]
    st64b x8, [x7]
L_rtxc_done:
    ldr x30, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl res_bar_drain_tx_p256
res_bar_drain_tx_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    and x21, x20, #1
    ldp x22, x23, [x19, #0]
    tbnz x20, #1, L_rbdt_row
L_rbdt_col:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_rbdt_c_row
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_rbdt_c_col
    tbnz x7, #0, L_rbdt_done
    wfe
    b L_rbdt_col
L_rbdt_c_row:
    mov x0, x19
    mov x1, x21
    bl res_rx_row_p256
    b L_rbdt_col
L_rbdt_c_col:
    mov x0, x19
    mov x1, x21
    bl res_relay_col_p256
    b L_rbdt_col
L_rbdt_row:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_rbdt_r_row
    tbnz x7, #0, L_rbdt_done
    wfe
    b L_rbdt_row
L_rbdt_r_row:
    mov x0, x19
    mov x1, x21
    bl res_rx_row_p256
    b L_rbdt_row
L_rbdt_done:
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl res_bar_send_p256
res_bar_send_p256:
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
    tbnz x20, #1, L_rbs_row
L_rbs_col:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_rbs_c_row
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_rbs_c_col
    ldr x7, [x21, #0x10]
    tbnz x7, #0, L_rbs_send
    wfe
    b L_rbs_col
L_rbs_c_row:
    mov x0, x19
    and x1, x20, #1
    bl res_rx_row_p256
    b L_rbs_col
L_rbs_c_col:
    mov x0, x19
    and x1, x20, #1
    bl res_relay_col_p256
    b L_rbs_col
L_rbs_row:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_rbs_r_row
    ldr x7, [x21, #0x10]
    tbnz x7, #0, L_rbs_send
    wfe
    b L_rbs_row
L_rbs_r_row:
    mov x0, x19
    and x1, x20, #1
    bl res_rx_row_p256
    b L_rbs_row
L_rbs_send:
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
.globl res_bar_recv_p256
res_bar_recv_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    tbnz x20, #1, L_rbr_row
L_rbr_col:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_rbr_c_row
    ldr x7, [x22, #0x10]
    tbnz x7, #1, L_rbr_c_col
    ldr x7, [x21, #0x10]
    tbnz x7, #1, L_rbr_recv
    wfe
    b L_rbr_col
L_rbr_c_row:
    mov x0, x19
    and x1, x20, #1
    bl res_rx_row_p256
    b L_rbr_col
L_rbr_c_col:
    mov x0, x19
    and x1, x20, #1
    bl res_relay_col_p256
    b L_rbr_col
L_rbr_row:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_rbr_r_row
    ldr x7, [x21, #0x10]
    tbnz x7, #1, L_rbr_recv
    wfe
    b L_rbr_row
L_rbr_r_row:
    mov x0, x19
    and x1, x20, #1
    bl res_rx_row_p256
    b L_rbr_row
L_rbr_recv:
    ldr x7, [x21, #0x80]
    add x7, x21, #0xC0
    ld64b x8, [x7]
    mov x0, x8
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl res_bar_tree_pass_p256
res_bar_tree_pass_p256:
    stp x19, x20, [sp, #-128]!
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
    cbz x26, L_rbt_up_done
L_rbt_up_loop:
    mov x0, x19
    mov x1, x20
    mov x2, x23
    bl res_bar_recv_p256
    orr x22, x22, x0
    subs x26, x26, #1
    b.ne L_rbt_up_loop
L_rbt_up_done:
    tbnz x25, #63, L_rbt_bcast
    mov x0, x19
    mov x1, x20
    mov x2, x23
    mov x3, x25
    mov x4, x22
    bl res_bar_send_p256
    mov x0, x19
    mov x1, x20
    mov x2, x23
    bl res_bar_recv_p256
    mov x22, x0
L_rbt_bcast:
    cbz x24, L_rbt_done
    mov x0, x19
    mov x1, x20
    mov x2, x23
    ldr x3, [x21, #24]
    mov x4, x22
    bl res_bar_send_p256
    cmp x24, #2
    b.lo L_rbt_done
    mov x0, x19
    mov x1, x20
    mov x2, x23
    ldr x3, [x21, #32]
    mov x4, x22
    bl res_bar_send_p256
L_rbt_done:
    mov x0, x22
    ldr x30, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #128
    ret
.globl res_quiesce_axis_p256
res_quiesce_axis_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    ldp x22, x23, [x19, #0]
    bl res_bar_drain_tx_p256
    mov x0, x19
    mov x1, x20
    mov x2, x21
    mov x3, #1
    bl res_bar_tree_pass_p256
    tbnz x20, #1, L_rbq_fin_row
    ldr x7, [x22, #0x10]
    tbz x7, #1, L_rbq_p2_col
    mov x0, x19
    and x1, x20, #1
    bl res_relay_col_p256
L_rbq_p2_col:
    mov x0, x19
    orr x1, x20, #2
    mov x2, x21
    mov x3, #1
    bl res_bar_tree_pass_p256
    b L_rbq_done
L_rbq_fin_row:
    ldr x7, [x23, #0x10]
    tbz x7, #1, L_rbq_p2_row
    mov x0, x19
    and x1, x20, #1
    bl res_rx_row_p256
L_rbq_p2_row:
    mov x0, x19
    mov x1, #4
    mov x2, x21
    mov x3, #1
    bl bar_tree_pass_p256
L_rbq_done:
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl sw8_step_p256
sw8_step_p256:
    stp x19, x20, [sp, #-64]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    mov x19, x0
    add x20, x19, #64
    ldp x21, x22, [x19, #128]
    ldp x25, x26, [x19, #144]
    mov x23, #0
    mov x24, #0
    cmp x25, #255
    b.eq L_sw8_mbcast
L_sw8_loop:
    lsr x7, x25, x23
    tbnz x7, #0, L_sw8_next
    add x1, x19, x23, lsl #3
    ldr x2, [x1]
    ldr x3, [x2, #0x10]
    tbz x3, #1, L_sw8_next
    ldr x4, [x2, #0x80]
    tbnz x4, #47, L_sw8_m_in
    lsr x5, x4, x21
    and x5, x5, #7
    add x6, x20, x5, lsl #3
    ldr x5, [x6]
    ldr x3, [x5, #0x10]
    tbz x3, #0, L_sw8_next
L_sw8_fwd:
    add x24, x24, #1
    str x4, [x5, #0x00]
    lsr x6, x4, #48
    cbnz x6, L_sw8_len_ok
    mov x6, x22
L_sw8_len_ok:
    add x2, x2, #0xC0
    add x5, x5, #0x40
    cmp x6, #256
    b.ne L_sw8_var
    mov x7, #16
L_sw8_u16:
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    ld64b x8, [x2]
    st64b x8, [x5]
    subs x7, x7, #1
    b.ne L_sw8_u16
    b L_sw8_next
L_sw8_var:
    ld64b x8, [x2]
    st64b x8, [x5]
    subs x6, x6, #1
    b.ne L_sw8_var
    b L_sw8_next
L_sw8_m_in:
    add x2, x2, #0xC0
    ld64b x8, [x2]
    str x4, [x19, #160]
    mov x6, #1
    lsl x6, x6, x23
    orr x25, x25, x6
    add x24, x24, #1
L_sw8_next:
    add x23, x23, #1
    cmp x23, #8
    b.lo L_sw8_loop
L_sw8_tail:
    str x25, [x19, #144]
    cbnz x24, L_sw8_done
    wfe
    b L_sw8_done
L_sw8_mbcast:
    ldr x4, [x19, #160]
L_sw8_mb_loop:
    lsr x7, x26, x23
    tbnz x7, #0, L_sw8_mb_next
    add x1, x20, x23, lsl #3
    ldr x5, [x1]
    ldr x3, [x5, #0x10]
    tbz x3, #0, L_sw8_mb_next
L_sw8_mb_out:
    str x4, [x5, #0x00]
    add x5, x5, #0x40
    mov x8, #0
    mov x9, #0
    mov x10, #0
    mov x11, #0
    mov x12, #0
    mov x13, #0
    mov x14, #0
    mov x15, #0
    st64b x8, [x5]
    mov x6, #1
    lsl x6, x6, x23
    orr x26, x26, x6
    add x24, x24, #1
L_sw8_mb_next:
    add x23, x23, #1
    cmp x23, #8
    b.lo L_sw8_mb_loop
L_sw8_mb_tail:
    cmp x26, #255
    b.ne L_sw8_mb_save
    stp xzr, xzr, [x19, #144]
    b L_sw8_done
L_sw8_mb_save:
    str x26, [x19, #152]
    cbnz x24, L_sw8_done
    wfe
L_sw8_done:
    mov x0, x24
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #64
    ret
.globl sw8_quiesce_axis_p256
sw8_quiesce_axis_p256:
    stp x19, x20, [sp, #-128]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    str x30, [sp, #48]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    mov x24, x3
    ldp x22, x23, [x19, #0]
    mov x0, x19
    and x1, x20, #3
    tbnz x20, #2, L_sw8q_dtx_res
    bl bar_drain_tx_p256
    b L_sw8q_send_m
L_sw8q_dtx_res:
    bl res_bar_drain_tx_p256
L_sw8q_send_m:
    mov x5, x22
    tbz x20, #1, L_sw8q_port_ok
    mov x5, x23
L_sw8q_port_ok:
    str x24, [x5, #0x00]
    add x5, x5, #0x40
    mov x8, #0
    mov x9, #0
    mov x10, #0
    mov x11, #0
    mov x12, #0
    mov x13, #0
    mov x14, #0
    mov x15, #0
    st64b x8, [x5]
    tbnz x20, #1, L_sw8q_row_loop
L_sw8q_col_loop:
    ldr x7, [x23, #0x10]
    tbnz x7, #1, L_sw8q_c_row
    ldr x7, [x22, #0x10]
    tbz x7, #1, L_sw8q_c_wfe
    ldr x7, [x22, #0x80]
    tbnz x7, #47, L_sw8q_c_got_m
    mov x0, x19
    tbnz x20, #2, L_sw8q_c_col_res
    tbnz x20, #0, L_sw8q_c_col_v
    bl relay1_block_p256
    b L_sw8q_col_loop
L_sw8q_c_col_v:
    bl drain_relay1_var_p256
    b L_sw8q_col_loop
L_sw8q_c_col_res:
    and x1, x20, #1
    bl res_relay_col_p256
    b L_sw8q_col_loop
L_sw8q_c_row:
    mov x0, x19
    tbnz x20, #2, L_sw8q_c_row_res
    bl home_block_p256
    b L_sw8q_col_loop
L_sw8q_c_row_res:
    and x1, x20, #1
    bl res_rx_row_p256
    b L_sw8q_col_loop
L_sw8q_c_wfe:
    wfe
    b L_sw8q_col_loop
L_sw8q_c_got_m:
    add x7, x22, #0xC0
    ld64b x8, [x7]
    mov x0, x19
    mov x2, x21
    mov x3, #1
    tbnz x20, #2, L_sw8q_c_bar_res
    mov x1, #2
    bl bar_tree_pass_p256
    b L_sw8q_done
L_sw8q_c_bar_res:
    and x1, x20, #1
    orr x1, x1, #2
    bl res_bar_tree_pass_p256
    b L_sw8q_done
L_sw8q_row_loop:
    ldr x7, [x23, #0x10]
    tbz x7, #1, L_sw8q_r_wfe
    ldr x7, [x23, #0x80]
    tbnz x7, #47, L_sw8q_r_got_m
    mov x0, x19
    tbnz x20, #2, L_sw8q_r_row_res
    tbnz x20, #0, L_sw8q_r_row_v
    bl home_block_p256
    b L_sw8q_row_loop
L_sw8q_r_row_v:
    bl drain_home_var_p256
    b L_sw8q_row_loop
L_sw8q_r_row_res:
    and x1, x20, #1
    bl res_rx_row_p256
    b L_sw8q_row_loop
L_sw8q_r_wfe:
    wfe
    b L_sw8q_row_loop
L_sw8q_r_got_m:
    add x7, x23, #0xC0
    ld64b x8, [x7]
    mov x0, x19
    mov x1, #4
    mov x2, x21
    mov x3, #1
    bl bar_tree_pass_p256
L_sw8q_done:
    ldr x30, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #128
    ret
