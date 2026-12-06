.text
.p2align 2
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
  mov x26, #0
  orr x27, xzr, #0x0FFFFFFF
  movz x23, #0x03EB, lsl #48
  add x25, x19, x23, lsl #6
  str x24, [sp, #104]
L_hb_half:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_0
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_0:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_0
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_0:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_1
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_1:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_1
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_1:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_2
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_2:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_2
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_2:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_3
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_3:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_3
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_3:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_4
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_4:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_4
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_4:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_5
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_5:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_5
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_5:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_6
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_6:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_6
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_6:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_7
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_7:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_7
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_7:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_8
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_8:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_8
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_8:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_9
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_9:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_9
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_9:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_10
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_10:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_10
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_10:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_11
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_11:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_11
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_11:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_12
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_12:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_12
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_12:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_13
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_13:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_13
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_13:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_14
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_14:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_14
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_14:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_15
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_15:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_15
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_15:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_16
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_16:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_16
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_16:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_17
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_17:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_17
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_17:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_18
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_18:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_18
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_18:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_19
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_19:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_19
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_19:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_20
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_20:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_20
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_20:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_21
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_21:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_21
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_21:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_22
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_22:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_22
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_22:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_23
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_23:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_23
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_23:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_24
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_24:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_24
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_24:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_25
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_25:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_25
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_25:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_26
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_26:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_26
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_26:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_27
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_27:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_27
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_27:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_28
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_28:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_28
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_28:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_29
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_29:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_29
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_29:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_30
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_30:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_30
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_30:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_31
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_31:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_31
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_31:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_32
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_32:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_32
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_32:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_33
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_33:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_33
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_33:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_34
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_34:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_34
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_34:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_35
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_35:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_35
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_35:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_36
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_36:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_36
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_36:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_37
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_37:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_37
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_37:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_38
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_38:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_38
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_38:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_39
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_39:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_39
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_39:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_40
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_40:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_40
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_40:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_41
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_41:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_41
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_41:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_42
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_42:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_42
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_42:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_43
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_43:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_43
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_43:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_44
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_44:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_44
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_44:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_45
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_45:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_45
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_45:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_46
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_46:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_46
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_46:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_47
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_47:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_47
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_47:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_48
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_48:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_48
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_48:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_49
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_49:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_49
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_49:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_50
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_50:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_50
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_50:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_51
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_51:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_51
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_51:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_52
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_52:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_52
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_52:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_53
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_53:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_53
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_53:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_54
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_54:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_54
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_54:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_55
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_55:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_55
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_55:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_56
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_56:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_56
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_56:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_57
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_57:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_57
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_57:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_58
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_58:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_58
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_58:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_59
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_59:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_59
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_59:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_60
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_60:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_60
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_60:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_61
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_61:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_61
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_61:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_62
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_62:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_62
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_62:
  ld64b x8, [x24]
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboA_63
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
L_hbnA_63:
  umulh x28, x12, x23
  add x29, x19, x28, lsl #6
  ld64b x0, [x29]
  tbnz x3, #63, L_hboB_63
  stp x12, x13, [x29, #0]
  stp x14, x15, [x29, #16]
L_hbnB_63:
  ldr x0, [sp, #104]
  cbz x0, L_hb_done
  str xzr, [sp, #104]
  b L_hb_half
L_hb_done:
  mov x0, x26
  ldp x29, x30, [sp, #80]
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #112
  ret
L_hboA_0:
  cmp x0, x8
  b.eq L_hbpA_0
  tbnz x7, #63, L_hbfA_0
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_0
L_hbpA_0:
  bl L_hb_v0_init_A
  b L_hbnA_0
L_hbfA_0:
  bl L_hb_full_A
  b L_hbnA_0
L_hboB_0:
  cmp x0, x12
  b.eq L_hbpB_0
  tbnz x7, #63, L_hbfB_0
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_0
L_hbpB_0:
  bl L_hb_v0_init_B
  b L_hbnB_0
L_hbfB_0:
  bl L_hb_full_B
  b L_hbnB_0
L_hboA_1:
  cmp x0, x8
  b.eq L_hbpA_1
  tbnz x7, #63, L_hbfA_1
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_1
L_hbpA_1:
  bl L_hb_v0_init_A
  b L_hbnA_1
L_hbfA_1:
  bl L_hb_full_A
  b L_hbnA_1
L_hboB_1:
  cmp x0, x12
  b.eq L_hbpB_1
  tbnz x7, #63, L_hbfB_1
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_1
L_hbpB_1:
  bl L_hb_v0_init_B
  b L_hbnB_1
L_hbfB_1:
  bl L_hb_full_B
  b L_hbnB_1
L_hboA_2:
  cmp x0, x8
  b.eq L_hbpA_2
  tbnz x7, #63, L_hbfA_2
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_2
L_hbpA_2:
  bl L_hb_v0_init_A
  b L_hbnA_2
L_hbfA_2:
  bl L_hb_full_A
  b L_hbnA_2
L_hboB_2:
  cmp x0, x12
  b.eq L_hbpB_2
  tbnz x7, #63, L_hbfB_2
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_2
L_hbpB_2:
  bl L_hb_v0_init_B
  b L_hbnB_2
L_hbfB_2:
  bl L_hb_full_B
  b L_hbnB_2
L_hboA_3:
  cmp x0, x8
  b.eq L_hbpA_3
  tbnz x7, #63, L_hbfA_3
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_3
L_hbpA_3:
  bl L_hb_v0_init_A
  b L_hbnA_3
L_hbfA_3:
  bl L_hb_full_A
  b L_hbnA_3
L_hboB_3:
  cmp x0, x12
  b.eq L_hbpB_3
  tbnz x7, #63, L_hbfB_3
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_3
L_hbpB_3:
  bl L_hb_v0_init_B
  b L_hbnB_3
L_hbfB_3:
  bl L_hb_full_B
  b L_hbnB_3
L_hboA_4:
  cmp x0, x8
  b.eq L_hbpA_4
  tbnz x7, #63, L_hbfA_4
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_4
L_hbpA_4:
  bl L_hb_v0_init_A
  b L_hbnA_4
L_hbfA_4:
  bl L_hb_full_A
  b L_hbnA_4
L_hboB_4:
  cmp x0, x12
  b.eq L_hbpB_4
  tbnz x7, #63, L_hbfB_4
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_4
L_hbpB_4:
  bl L_hb_v0_init_B
  b L_hbnB_4
L_hbfB_4:
  bl L_hb_full_B
  b L_hbnB_4
L_hboA_5:
  cmp x0, x8
  b.eq L_hbpA_5
  tbnz x7, #63, L_hbfA_5
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_5
L_hbpA_5:
  bl L_hb_v0_init_A
  b L_hbnA_5
L_hbfA_5:
  bl L_hb_full_A
  b L_hbnA_5
L_hboB_5:
  cmp x0, x12
  b.eq L_hbpB_5
  tbnz x7, #63, L_hbfB_5
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_5
L_hbpB_5:
  bl L_hb_v0_init_B
  b L_hbnB_5
L_hbfB_5:
  bl L_hb_full_B
  b L_hbnB_5
L_hboA_6:
  cmp x0, x8
  b.eq L_hbpA_6
  tbnz x7, #63, L_hbfA_6
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_6
L_hbpA_6:
  bl L_hb_v0_init_A
  b L_hbnA_6
L_hbfA_6:
  bl L_hb_full_A
  b L_hbnA_6
L_hboB_6:
  cmp x0, x12
  b.eq L_hbpB_6
  tbnz x7, #63, L_hbfB_6
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_6
L_hbpB_6:
  bl L_hb_v0_init_B
  b L_hbnB_6
L_hbfB_6:
  bl L_hb_full_B
  b L_hbnB_6
L_hboA_7:
  cmp x0, x8
  b.eq L_hbpA_7
  tbnz x7, #63, L_hbfA_7
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_7
L_hbpA_7:
  bl L_hb_v0_init_A
  b L_hbnA_7
L_hbfA_7:
  bl L_hb_full_A
  b L_hbnA_7
L_hboB_7:
  cmp x0, x12
  b.eq L_hbpB_7
  tbnz x7, #63, L_hbfB_7
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_7
L_hbpB_7:
  bl L_hb_v0_init_B
  b L_hbnB_7
L_hbfB_7:
  bl L_hb_full_B
  b L_hbnB_7
L_hboA_8:
  cmp x0, x8
  b.eq L_hbpA_8
  tbnz x7, #63, L_hbfA_8
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_8
L_hbpA_8:
  bl L_hb_v0_init_A
  b L_hbnA_8
L_hbfA_8:
  bl L_hb_full_A
  b L_hbnA_8
L_hboB_8:
  cmp x0, x12
  b.eq L_hbpB_8
  tbnz x7, #63, L_hbfB_8
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_8
L_hbpB_8:
  bl L_hb_v0_init_B
  b L_hbnB_8
L_hbfB_8:
  bl L_hb_full_B
  b L_hbnB_8
L_hboA_9:
  cmp x0, x8
  b.eq L_hbpA_9
  tbnz x7, #63, L_hbfA_9
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_9
L_hbpA_9:
  bl L_hb_v0_init_A
  b L_hbnA_9
L_hbfA_9:
  bl L_hb_full_A
  b L_hbnA_9
L_hboB_9:
  cmp x0, x12
  b.eq L_hbpB_9
  tbnz x7, #63, L_hbfB_9
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_9
L_hbpB_9:
  bl L_hb_v0_init_B
  b L_hbnB_9
L_hbfB_9:
  bl L_hb_full_B
  b L_hbnB_9
L_hboA_10:
  cmp x0, x8
  b.eq L_hbpA_10
  tbnz x7, #63, L_hbfA_10
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_10
L_hbpA_10:
  bl L_hb_v0_init_A
  b L_hbnA_10
L_hbfA_10:
  bl L_hb_full_A
  b L_hbnA_10
L_hboB_10:
  cmp x0, x12
  b.eq L_hbpB_10
  tbnz x7, #63, L_hbfB_10
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_10
L_hbpB_10:
  bl L_hb_v0_init_B
  b L_hbnB_10
L_hbfB_10:
  bl L_hb_full_B
  b L_hbnB_10
L_hboA_11:
  cmp x0, x8
  b.eq L_hbpA_11
  tbnz x7, #63, L_hbfA_11
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_11
L_hbpA_11:
  bl L_hb_v0_init_A
  b L_hbnA_11
L_hbfA_11:
  bl L_hb_full_A
  b L_hbnA_11
L_hboB_11:
  cmp x0, x12
  b.eq L_hbpB_11
  tbnz x7, #63, L_hbfB_11
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_11
L_hbpB_11:
  bl L_hb_v0_init_B
  b L_hbnB_11
L_hbfB_11:
  bl L_hb_full_B
  b L_hbnB_11
L_hboA_12:
  cmp x0, x8
  b.eq L_hbpA_12
  tbnz x7, #63, L_hbfA_12
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_12
L_hbpA_12:
  bl L_hb_v0_init_A
  b L_hbnA_12
L_hbfA_12:
  bl L_hb_full_A
  b L_hbnA_12
L_hboB_12:
  cmp x0, x12
  b.eq L_hbpB_12
  tbnz x7, #63, L_hbfB_12
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_12
L_hbpB_12:
  bl L_hb_v0_init_B
  b L_hbnB_12
L_hbfB_12:
  bl L_hb_full_B
  b L_hbnB_12
L_hboA_13:
  cmp x0, x8
  b.eq L_hbpA_13
  tbnz x7, #63, L_hbfA_13
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_13
L_hbpA_13:
  bl L_hb_v0_init_A
  b L_hbnA_13
L_hbfA_13:
  bl L_hb_full_A
  b L_hbnA_13
L_hboB_13:
  cmp x0, x12
  b.eq L_hbpB_13
  tbnz x7, #63, L_hbfB_13
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_13
L_hbpB_13:
  bl L_hb_v0_init_B
  b L_hbnB_13
L_hbfB_13:
  bl L_hb_full_B
  b L_hbnB_13
L_hboA_14:
  cmp x0, x8
  b.eq L_hbpA_14
  tbnz x7, #63, L_hbfA_14
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_14
L_hbpA_14:
  bl L_hb_v0_init_A
  b L_hbnA_14
L_hbfA_14:
  bl L_hb_full_A
  b L_hbnA_14
L_hboB_14:
  cmp x0, x12
  b.eq L_hbpB_14
  tbnz x7, #63, L_hbfB_14
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_14
L_hbpB_14:
  bl L_hb_v0_init_B
  b L_hbnB_14
L_hbfB_14:
  bl L_hb_full_B
  b L_hbnB_14
L_hboA_15:
  cmp x0, x8
  b.eq L_hbpA_15
  tbnz x7, #63, L_hbfA_15
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_15
L_hbpA_15:
  bl L_hb_v0_init_A
  b L_hbnA_15
L_hbfA_15:
  bl L_hb_full_A
  b L_hbnA_15
L_hboB_15:
  cmp x0, x12
  b.eq L_hbpB_15
  tbnz x7, #63, L_hbfB_15
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_15
L_hbpB_15:
  bl L_hb_v0_init_B
  b L_hbnB_15
L_hbfB_15:
  bl L_hb_full_B
  b L_hbnB_15
L_hboA_16:
  cmp x0, x8
  b.eq L_hbpA_16
  tbnz x7, #63, L_hbfA_16
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_16
L_hbpA_16:
  bl L_hb_v0_init_A
  b L_hbnA_16
L_hbfA_16:
  bl L_hb_full_A
  b L_hbnA_16
L_hboB_16:
  cmp x0, x12
  b.eq L_hbpB_16
  tbnz x7, #63, L_hbfB_16
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_16
L_hbpB_16:
  bl L_hb_v0_init_B
  b L_hbnB_16
L_hbfB_16:
  bl L_hb_full_B
  b L_hbnB_16
L_hboA_17:
  cmp x0, x8
  b.eq L_hbpA_17
  tbnz x7, #63, L_hbfA_17
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_17
L_hbpA_17:
  bl L_hb_v0_init_A
  b L_hbnA_17
L_hbfA_17:
  bl L_hb_full_A
  b L_hbnA_17
L_hboB_17:
  cmp x0, x12
  b.eq L_hbpB_17
  tbnz x7, #63, L_hbfB_17
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_17
L_hbpB_17:
  bl L_hb_v0_init_B
  b L_hbnB_17
L_hbfB_17:
  bl L_hb_full_B
  b L_hbnB_17
L_hboA_18:
  cmp x0, x8
  b.eq L_hbpA_18
  tbnz x7, #63, L_hbfA_18
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_18
L_hbpA_18:
  bl L_hb_v0_init_A
  b L_hbnA_18
L_hbfA_18:
  bl L_hb_full_A
  b L_hbnA_18
L_hboB_18:
  cmp x0, x12
  b.eq L_hbpB_18
  tbnz x7, #63, L_hbfB_18
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_18
L_hbpB_18:
  bl L_hb_v0_init_B
  b L_hbnB_18
L_hbfB_18:
  bl L_hb_full_B
  b L_hbnB_18
L_hboA_19:
  cmp x0, x8
  b.eq L_hbpA_19
  tbnz x7, #63, L_hbfA_19
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_19
L_hbpA_19:
  bl L_hb_v0_init_A
  b L_hbnA_19
L_hbfA_19:
  bl L_hb_full_A
  b L_hbnA_19
L_hboB_19:
  cmp x0, x12
  b.eq L_hbpB_19
  tbnz x7, #63, L_hbfB_19
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_19
L_hbpB_19:
  bl L_hb_v0_init_B
  b L_hbnB_19
L_hbfB_19:
  bl L_hb_full_B
  b L_hbnB_19
L_hboA_20:
  cmp x0, x8
  b.eq L_hbpA_20
  tbnz x7, #63, L_hbfA_20
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_20
L_hbpA_20:
  bl L_hb_v0_init_A
  b L_hbnA_20
L_hbfA_20:
  bl L_hb_full_A
  b L_hbnA_20
L_hboB_20:
  cmp x0, x12
  b.eq L_hbpB_20
  tbnz x7, #63, L_hbfB_20
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_20
L_hbpB_20:
  bl L_hb_v0_init_B
  b L_hbnB_20
L_hbfB_20:
  bl L_hb_full_B
  b L_hbnB_20
L_hboA_21:
  cmp x0, x8
  b.eq L_hbpA_21
  tbnz x7, #63, L_hbfA_21
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_21
L_hbpA_21:
  bl L_hb_v0_init_A
  b L_hbnA_21
L_hbfA_21:
  bl L_hb_full_A
  b L_hbnA_21
L_hboB_21:
  cmp x0, x12
  b.eq L_hbpB_21
  tbnz x7, #63, L_hbfB_21
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_21
L_hbpB_21:
  bl L_hb_v0_init_B
  b L_hbnB_21
L_hbfB_21:
  bl L_hb_full_B
  b L_hbnB_21
L_hboA_22:
  cmp x0, x8
  b.eq L_hbpA_22
  tbnz x7, #63, L_hbfA_22
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_22
L_hbpA_22:
  bl L_hb_v0_init_A
  b L_hbnA_22
L_hbfA_22:
  bl L_hb_full_A
  b L_hbnA_22
L_hboB_22:
  cmp x0, x12
  b.eq L_hbpB_22
  tbnz x7, #63, L_hbfB_22
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_22
L_hbpB_22:
  bl L_hb_v0_init_B
  b L_hbnB_22
L_hbfB_22:
  bl L_hb_full_B
  b L_hbnB_22
L_hboA_23:
  cmp x0, x8
  b.eq L_hbpA_23
  tbnz x7, #63, L_hbfA_23
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_23
L_hbpA_23:
  bl L_hb_v0_init_A
  b L_hbnA_23
L_hbfA_23:
  bl L_hb_full_A
  b L_hbnA_23
L_hboB_23:
  cmp x0, x12
  b.eq L_hbpB_23
  tbnz x7, #63, L_hbfB_23
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_23
L_hbpB_23:
  bl L_hb_v0_init_B
  b L_hbnB_23
L_hbfB_23:
  bl L_hb_full_B
  b L_hbnB_23
L_hboA_24:
  cmp x0, x8
  b.eq L_hbpA_24
  tbnz x7, #63, L_hbfA_24
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_24
L_hbpA_24:
  bl L_hb_v0_init_A
  b L_hbnA_24
L_hbfA_24:
  bl L_hb_full_A
  b L_hbnA_24
L_hboB_24:
  cmp x0, x12
  b.eq L_hbpB_24
  tbnz x7, #63, L_hbfB_24
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_24
L_hbpB_24:
  bl L_hb_v0_init_B
  b L_hbnB_24
L_hbfB_24:
  bl L_hb_full_B
  b L_hbnB_24
L_hboA_25:
  cmp x0, x8
  b.eq L_hbpA_25
  tbnz x7, #63, L_hbfA_25
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_25
L_hbpA_25:
  bl L_hb_v0_init_A
  b L_hbnA_25
L_hbfA_25:
  bl L_hb_full_A
  b L_hbnA_25
L_hboB_25:
  cmp x0, x12
  b.eq L_hbpB_25
  tbnz x7, #63, L_hbfB_25
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_25
L_hbpB_25:
  bl L_hb_v0_init_B
  b L_hbnB_25
L_hbfB_25:
  bl L_hb_full_B
  b L_hbnB_25
L_hboA_26:
  cmp x0, x8
  b.eq L_hbpA_26
  tbnz x7, #63, L_hbfA_26
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_26
L_hbpA_26:
  bl L_hb_v0_init_A
  b L_hbnA_26
L_hbfA_26:
  bl L_hb_full_A
  b L_hbnA_26
L_hboB_26:
  cmp x0, x12
  b.eq L_hbpB_26
  tbnz x7, #63, L_hbfB_26
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_26
L_hbpB_26:
  bl L_hb_v0_init_B
  b L_hbnB_26
L_hbfB_26:
  bl L_hb_full_B
  b L_hbnB_26
L_hboA_27:
  cmp x0, x8
  b.eq L_hbpA_27
  tbnz x7, #63, L_hbfA_27
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_27
L_hbpA_27:
  bl L_hb_v0_init_A
  b L_hbnA_27
L_hbfA_27:
  bl L_hb_full_A
  b L_hbnA_27
L_hboB_27:
  cmp x0, x12
  b.eq L_hbpB_27
  tbnz x7, #63, L_hbfB_27
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_27
L_hbpB_27:
  bl L_hb_v0_init_B
  b L_hbnB_27
L_hbfB_27:
  bl L_hb_full_B
  b L_hbnB_27
L_hboA_28:
  cmp x0, x8
  b.eq L_hbpA_28
  tbnz x7, #63, L_hbfA_28
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_28
L_hbpA_28:
  bl L_hb_v0_init_A
  b L_hbnA_28
L_hbfA_28:
  bl L_hb_full_A
  b L_hbnA_28
L_hboB_28:
  cmp x0, x12
  b.eq L_hbpB_28
  tbnz x7, #63, L_hbfB_28
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_28
L_hbpB_28:
  bl L_hb_v0_init_B
  b L_hbnB_28
L_hbfB_28:
  bl L_hb_full_B
  b L_hbnB_28
L_hboA_29:
  cmp x0, x8
  b.eq L_hbpA_29
  tbnz x7, #63, L_hbfA_29
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_29
L_hbpA_29:
  bl L_hb_v0_init_A
  b L_hbnA_29
L_hbfA_29:
  bl L_hb_full_A
  b L_hbnA_29
L_hboB_29:
  cmp x0, x12
  b.eq L_hbpB_29
  tbnz x7, #63, L_hbfB_29
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_29
L_hbpB_29:
  bl L_hb_v0_init_B
  b L_hbnB_29
L_hbfB_29:
  bl L_hb_full_B
  b L_hbnB_29
L_hboA_30:
  cmp x0, x8
  b.eq L_hbpA_30
  tbnz x7, #63, L_hbfA_30
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_30
L_hbpA_30:
  bl L_hb_v0_init_A
  b L_hbnA_30
L_hbfA_30:
  bl L_hb_full_A
  b L_hbnA_30
L_hboB_30:
  cmp x0, x12
  b.eq L_hbpB_30
  tbnz x7, #63, L_hbfB_30
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_30
L_hbpB_30:
  bl L_hb_v0_init_B
  b L_hbnB_30
L_hbfB_30:
  bl L_hb_full_B
  b L_hbnB_30
L_hboA_31:
  cmp x0, x8
  b.eq L_hbpA_31
  tbnz x7, #63, L_hbfA_31
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_31
L_hbpA_31:
  bl L_hb_v0_init_A
  b L_hbnA_31
L_hbfA_31:
  bl L_hb_full_A
  b L_hbnA_31
L_hboB_31:
  cmp x0, x12
  b.eq L_hbpB_31
  tbnz x7, #63, L_hbfB_31
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_31
L_hbpB_31:
  bl L_hb_v0_init_B
  b L_hbnB_31
L_hbfB_31:
  bl L_hb_full_B
  b L_hbnB_31
L_hboA_32:
  cmp x0, x8
  b.eq L_hbpA_32
  tbnz x7, #63, L_hbfA_32
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_32
L_hbpA_32:
  bl L_hb_v0_init_A
  b L_hbnA_32
L_hbfA_32:
  bl L_hb_full_A
  b L_hbnA_32
L_hboB_32:
  cmp x0, x12
  b.eq L_hbpB_32
  tbnz x7, #63, L_hbfB_32
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_32
L_hbpB_32:
  bl L_hb_v0_init_B
  b L_hbnB_32
L_hbfB_32:
  bl L_hb_full_B
  b L_hbnB_32
L_hboA_33:
  cmp x0, x8
  b.eq L_hbpA_33
  tbnz x7, #63, L_hbfA_33
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_33
L_hbpA_33:
  bl L_hb_v0_init_A
  b L_hbnA_33
L_hbfA_33:
  bl L_hb_full_A
  b L_hbnA_33
L_hboB_33:
  cmp x0, x12
  b.eq L_hbpB_33
  tbnz x7, #63, L_hbfB_33
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_33
L_hbpB_33:
  bl L_hb_v0_init_B
  b L_hbnB_33
L_hbfB_33:
  bl L_hb_full_B
  b L_hbnB_33
L_hboA_34:
  cmp x0, x8
  b.eq L_hbpA_34
  tbnz x7, #63, L_hbfA_34
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_34
L_hbpA_34:
  bl L_hb_v0_init_A
  b L_hbnA_34
L_hbfA_34:
  bl L_hb_full_A
  b L_hbnA_34
L_hboB_34:
  cmp x0, x12
  b.eq L_hbpB_34
  tbnz x7, #63, L_hbfB_34
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_34
L_hbpB_34:
  bl L_hb_v0_init_B
  b L_hbnB_34
L_hbfB_34:
  bl L_hb_full_B
  b L_hbnB_34
L_hboA_35:
  cmp x0, x8
  b.eq L_hbpA_35
  tbnz x7, #63, L_hbfA_35
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_35
L_hbpA_35:
  bl L_hb_v0_init_A
  b L_hbnA_35
L_hbfA_35:
  bl L_hb_full_A
  b L_hbnA_35
L_hboB_35:
  cmp x0, x12
  b.eq L_hbpB_35
  tbnz x7, #63, L_hbfB_35
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_35
L_hbpB_35:
  bl L_hb_v0_init_B
  b L_hbnB_35
L_hbfB_35:
  bl L_hb_full_B
  b L_hbnB_35
L_hboA_36:
  cmp x0, x8
  b.eq L_hbpA_36
  tbnz x7, #63, L_hbfA_36
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_36
L_hbpA_36:
  bl L_hb_v0_init_A
  b L_hbnA_36
L_hbfA_36:
  bl L_hb_full_A
  b L_hbnA_36
L_hboB_36:
  cmp x0, x12
  b.eq L_hbpB_36
  tbnz x7, #63, L_hbfB_36
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_36
L_hbpB_36:
  bl L_hb_v0_init_B
  b L_hbnB_36
L_hbfB_36:
  bl L_hb_full_B
  b L_hbnB_36
L_hboA_37:
  cmp x0, x8
  b.eq L_hbpA_37
  tbnz x7, #63, L_hbfA_37
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_37
L_hbpA_37:
  bl L_hb_v0_init_A
  b L_hbnA_37
L_hbfA_37:
  bl L_hb_full_A
  b L_hbnA_37
L_hboB_37:
  cmp x0, x12
  b.eq L_hbpB_37
  tbnz x7, #63, L_hbfB_37
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_37
L_hbpB_37:
  bl L_hb_v0_init_B
  b L_hbnB_37
L_hbfB_37:
  bl L_hb_full_B
  b L_hbnB_37
L_hboA_38:
  cmp x0, x8
  b.eq L_hbpA_38
  tbnz x7, #63, L_hbfA_38
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_38
L_hbpA_38:
  bl L_hb_v0_init_A
  b L_hbnA_38
L_hbfA_38:
  bl L_hb_full_A
  b L_hbnA_38
L_hboB_38:
  cmp x0, x12
  b.eq L_hbpB_38
  tbnz x7, #63, L_hbfB_38
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_38
L_hbpB_38:
  bl L_hb_v0_init_B
  b L_hbnB_38
L_hbfB_38:
  bl L_hb_full_B
  b L_hbnB_38
L_hboA_39:
  cmp x0, x8
  b.eq L_hbpA_39
  tbnz x7, #63, L_hbfA_39
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_39
L_hbpA_39:
  bl L_hb_v0_init_A
  b L_hbnA_39
L_hbfA_39:
  bl L_hb_full_A
  b L_hbnA_39
L_hboB_39:
  cmp x0, x12
  b.eq L_hbpB_39
  tbnz x7, #63, L_hbfB_39
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_39
L_hbpB_39:
  bl L_hb_v0_init_B
  b L_hbnB_39
L_hbfB_39:
  bl L_hb_full_B
  b L_hbnB_39
L_hboA_40:
  cmp x0, x8
  b.eq L_hbpA_40
  tbnz x7, #63, L_hbfA_40
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_40
L_hbpA_40:
  bl L_hb_v0_init_A
  b L_hbnA_40
L_hbfA_40:
  bl L_hb_full_A
  b L_hbnA_40
L_hboB_40:
  cmp x0, x12
  b.eq L_hbpB_40
  tbnz x7, #63, L_hbfB_40
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_40
L_hbpB_40:
  bl L_hb_v0_init_B
  b L_hbnB_40
L_hbfB_40:
  bl L_hb_full_B
  b L_hbnB_40
L_hboA_41:
  cmp x0, x8
  b.eq L_hbpA_41
  tbnz x7, #63, L_hbfA_41
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_41
L_hbpA_41:
  bl L_hb_v0_init_A
  b L_hbnA_41
L_hbfA_41:
  bl L_hb_full_A
  b L_hbnA_41
L_hboB_41:
  cmp x0, x12
  b.eq L_hbpB_41
  tbnz x7, #63, L_hbfB_41
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_41
L_hbpB_41:
  bl L_hb_v0_init_B
  b L_hbnB_41
L_hbfB_41:
  bl L_hb_full_B
  b L_hbnB_41
L_hboA_42:
  cmp x0, x8
  b.eq L_hbpA_42
  tbnz x7, #63, L_hbfA_42
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_42
L_hbpA_42:
  bl L_hb_v0_init_A
  b L_hbnA_42
L_hbfA_42:
  bl L_hb_full_A
  b L_hbnA_42
L_hboB_42:
  cmp x0, x12
  b.eq L_hbpB_42
  tbnz x7, #63, L_hbfB_42
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_42
L_hbpB_42:
  bl L_hb_v0_init_B
  b L_hbnB_42
L_hbfB_42:
  bl L_hb_full_B
  b L_hbnB_42
L_hboA_43:
  cmp x0, x8
  b.eq L_hbpA_43
  tbnz x7, #63, L_hbfA_43
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_43
L_hbpA_43:
  bl L_hb_v0_init_A
  b L_hbnA_43
L_hbfA_43:
  bl L_hb_full_A
  b L_hbnA_43
L_hboB_43:
  cmp x0, x12
  b.eq L_hbpB_43
  tbnz x7, #63, L_hbfB_43
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_43
L_hbpB_43:
  bl L_hb_v0_init_B
  b L_hbnB_43
L_hbfB_43:
  bl L_hb_full_B
  b L_hbnB_43
L_hboA_44:
  cmp x0, x8
  b.eq L_hbpA_44
  tbnz x7, #63, L_hbfA_44
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_44
L_hbpA_44:
  bl L_hb_v0_init_A
  b L_hbnA_44
L_hbfA_44:
  bl L_hb_full_A
  b L_hbnA_44
L_hboB_44:
  cmp x0, x12
  b.eq L_hbpB_44
  tbnz x7, #63, L_hbfB_44
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_44
L_hbpB_44:
  bl L_hb_v0_init_B
  b L_hbnB_44
L_hbfB_44:
  bl L_hb_full_B
  b L_hbnB_44
L_hboA_45:
  cmp x0, x8
  b.eq L_hbpA_45
  tbnz x7, #63, L_hbfA_45
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_45
L_hbpA_45:
  bl L_hb_v0_init_A
  b L_hbnA_45
L_hbfA_45:
  bl L_hb_full_A
  b L_hbnA_45
L_hboB_45:
  cmp x0, x12
  b.eq L_hbpB_45
  tbnz x7, #63, L_hbfB_45
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_45
L_hbpB_45:
  bl L_hb_v0_init_B
  b L_hbnB_45
L_hbfB_45:
  bl L_hb_full_B
  b L_hbnB_45
L_hboA_46:
  cmp x0, x8
  b.eq L_hbpA_46
  tbnz x7, #63, L_hbfA_46
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_46
L_hbpA_46:
  bl L_hb_v0_init_A
  b L_hbnA_46
L_hbfA_46:
  bl L_hb_full_A
  b L_hbnA_46
L_hboB_46:
  cmp x0, x12
  b.eq L_hbpB_46
  tbnz x7, #63, L_hbfB_46
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_46
L_hbpB_46:
  bl L_hb_v0_init_B
  b L_hbnB_46
L_hbfB_46:
  bl L_hb_full_B
  b L_hbnB_46
L_hboA_47:
  cmp x0, x8
  b.eq L_hbpA_47
  tbnz x7, #63, L_hbfA_47
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_47
L_hbpA_47:
  bl L_hb_v0_init_A
  b L_hbnA_47
L_hbfA_47:
  bl L_hb_full_A
  b L_hbnA_47
L_hboB_47:
  cmp x0, x12
  b.eq L_hbpB_47
  tbnz x7, #63, L_hbfB_47
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_47
L_hbpB_47:
  bl L_hb_v0_init_B
  b L_hbnB_47
L_hbfB_47:
  bl L_hb_full_B
  b L_hbnB_47
L_hboA_48:
  cmp x0, x8
  b.eq L_hbpA_48
  tbnz x7, #63, L_hbfA_48
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_48
L_hbpA_48:
  bl L_hb_v0_init_A
  b L_hbnA_48
L_hbfA_48:
  bl L_hb_full_A
  b L_hbnA_48
L_hboB_48:
  cmp x0, x12
  b.eq L_hbpB_48
  tbnz x7, #63, L_hbfB_48
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_48
L_hbpB_48:
  bl L_hb_v0_init_B
  b L_hbnB_48
L_hbfB_48:
  bl L_hb_full_B
  b L_hbnB_48
L_hboA_49:
  cmp x0, x8
  b.eq L_hbpA_49
  tbnz x7, #63, L_hbfA_49
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_49
L_hbpA_49:
  bl L_hb_v0_init_A
  b L_hbnA_49
L_hbfA_49:
  bl L_hb_full_A
  b L_hbnA_49
L_hboB_49:
  cmp x0, x12
  b.eq L_hbpB_49
  tbnz x7, #63, L_hbfB_49
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_49
L_hbpB_49:
  bl L_hb_v0_init_B
  b L_hbnB_49
L_hbfB_49:
  bl L_hb_full_B
  b L_hbnB_49
L_hboA_50:
  cmp x0, x8
  b.eq L_hbpA_50
  tbnz x7, #63, L_hbfA_50
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_50
L_hbpA_50:
  bl L_hb_v0_init_A
  b L_hbnA_50
L_hbfA_50:
  bl L_hb_full_A
  b L_hbnA_50
L_hboB_50:
  cmp x0, x12
  b.eq L_hbpB_50
  tbnz x7, #63, L_hbfB_50
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_50
L_hbpB_50:
  bl L_hb_v0_init_B
  b L_hbnB_50
L_hbfB_50:
  bl L_hb_full_B
  b L_hbnB_50
L_hboA_51:
  cmp x0, x8
  b.eq L_hbpA_51
  tbnz x7, #63, L_hbfA_51
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_51
L_hbpA_51:
  bl L_hb_v0_init_A
  b L_hbnA_51
L_hbfA_51:
  bl L_hb_full_A
  b L_hbnA_51
L_hboB_51:
  cmp x0, x12
  b.eq L_hbpB_51
  tbnz x7, #63, L_hbfB_51
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_51
L_hbpB_51:
  bl L_hb_v0_init_B
  b L_hbnB_51
L_hbfB_51:
  bl L_hb_full_B
  b L_hbnB_51
L_hboA_52:
  cmp x0, x8
  b.eq L_hbpA_52
  tbnz x7, #63, L_hbfA_52
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_52
L_hbpA_52:
  bl L_hb_v0_init_A
  b L_hbnA_52
L_hbfA_52:
  bl L_hb_full_A
  b L_hbnA_52
L_hboB_52:
  cmp x0, x12
  b.eq L_hbpB_52
  tbnz x7, #63, L_hbfB_52
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_52
L_hbpB_52:
  bl L_hb_v0_init_B
  b L_hbnB_52
L_hbfB_52:
  bl L_hb_full_B
  b L_hbnB_52
L_hboA_53:
  cmp x0, x8
  b.eq L_hbpA_53
  tbnz x7, #63, L_hbfA_53
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_53
L_hbpA_53:
  bl L_hb_v0_init_A
  b L_hbnA_53
L_hbfA_53:
  bl L_hb_full_A
  b L_hbnA_53
L_hboB_53:
  cmp x0, x12
  b.eq L_hbpB_53
  tbnz x7, #63, L_hbfB_53
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_53
L_hbpB_53:
  bl L_hb_v0_init_B
  b L_hbnB_53
L_hbfB_53:
  bl L_hb_full_B
  b L_hbnB_53
L_hboA_54:
  cmp x0, x8
  b.eq L_hbpA_54
  tbnz x7, #63, L_hbfA_54
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_54
L_hbpA_54:
  bl L_hb_v0_init_A
  b L_hbnA_54
L_hbfA_54:
  bl L_hb_full_A
  b L_hbnA_54
L_hboB_54:
  cmp x0, x12
  b.eq L_hbpB_54
  tbnz x7, #63, L_hbfB_54
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_54
L_hbpB_54:
  bl L_hb_v0_init_B
  b L_hbnB_54
L_hbfB_54:
  bl L_hb_full_B
  b L_hbnB_54
L_hboA_55:
  cmp x0, x8
  b.eq L_hbpA_55
  tbnz x7, #63, L_hbfA_55
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_55
L_hbpA_55:
  bl L_hb_v0_init_A
  b L_hbnA_55
L_hbfA_55:
  bl L_hb_full_A
  b L_hbnA_55
L_hboB_55:
  cmp x0, x12
  b.eq L_hbpB_55
  tbnz x7, #63, L_hbfB_55
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_55
L_hbpB_55:
  bl L_hb_v0_init_B
  b L_hbnB_55
L_hbfB_55:
  bl L_hb_full_B
  b L_hbnB_55
L_hboA_56:
  cmp x0, x8
  b.eq L_hbpA_56
  tbnz x7, #63, L_hbfA_56
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_56
L_hbpA_56:
  bl L_hb_v0_init_A
  b L_hbnA_56
L_hbfA_56:
  bl L_hb_full_A
  b L_hbnA_56
L_hboB_56:
  cmp x0, x12
  b.eq L_hbpB_56
  tbnz x7, #63, L_hbfB_56
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_56
L_hbpB_56:
  bl L_hb_v0_init_B
  b L_hbnB_56
L_hbfB_56:
  bl L_hb_full_B
  b L_hbnB_56
L_hboA_57:
  cmp x0, x8
  b.eq L_hbpA_57
  tbnz x7, #63, L_hbfA_57
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_57
L_hbpA_57:
  bl L_hb_v0_init_A
  b L_hbnA_57
L_hbfA_57:
  bl L_hb_full_A
  b L_hbnA_57
L_hboB_57:
  cmp x0, x12
  b.eq L_hbpB_57
  tbnz x7, #63, L_hbfB_57
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_57
L_hbpB_57:
  bl L_hb_v0_init_B
  b L_hbnB_57
L_hbfB_57:
  bl L_hb_full_B
  b L_hbnB_57
L_hboA_58:
  cmp x0, x8
  b.eq L_hbpA_58
  tbnz x7, #63, L_hbfA_58
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_58
L_hbpA_58:
  bl L_hb_v0_init_A
  b L_hbnA_58
L_hbfA_58:
  bl L_hb_full_A
  b L_hbnA_58
L_hboB_58:
  cmp x0, x12
  b.eq L_hbpB_58
  tbnz x7, #63, L_hbfB_58
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_58
L_hbpB_58:
  bl L_hb_v0_init_B
  b L_hbnB_58
L_hbfB_58:
  bl L_hb_full_B
  b L_hbnB_58
L_hboA_59:
  cmp x0, x8
  b.eq L_hbpA_59
  tbnz x7, #63, L_hbfA_59
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_59
L_hbpA_59:
  bl L_hb_v0_init_A
  b L_hbnA_59
L_hbfA_59:
  bl L_hb_full_A
  b L_hbnA_59
L_hboB_59:
  cmp x0, x12
  b.eq L_hbpB_59
  tbnz x7, #63, L_hbfB_59
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_59
L_hbpB_59:
  bl L_hb_v0_init_B
  b L_hbnB_59
L_hbfB_59:
  bl L_hb_full_B
  b L_hbnB_59
L_hboA_60:
  cmp x0, x8
  b.eq L_hbpA_60
  tbnz x7, #63, L_hbfA_60
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_60
L_hbpA_60:
  bl L_hb_v0_init_A
  b L_hbnA_60
L_hbfA_60:
  bl L_hb_full_A
  b L_hbnA_60
L_hboB_60:
  cmp x0, x12
  b.eq L_hbpB_60
  tbnz x7, #63, L_hbfB_60
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_60
L_hbpB_60:
  bl L_hb_v0_init_B
  b L_hbnB_60
L_hbfB_60:
  bl L_hb_full_B
  b L_hbnB_60
L_hboA_61:
  cmp x0, x8
  b.eq L_hbpA_61
  tbnz x7, #63, L_hbfA_61
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_61
L_hbpA_61:
  bl L_hb_v0_init_A
  b L_hbnA_61
L_hbfA_61:
  bl L_hb_full_A
  b L_hbnA_61
L_hboB_61:
  cmp x0, x12
  b.eq L_hbpB_61
  tbnz x7, #63, L_hbfB_61
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_61
L_hbpB_61:
  bl L_hb_v0_init_B
  b L_hbnB_61
L_hbfB_61:
  bl L_hb_full_B
  b L_hbnB_61
L_hboA_62:
  cmp x0, x8
  b.eq L_hbpA_62
  tbnz x7, #63, L_hbfA_62
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_62
L_hbpA_62:
  bl L_hb_v0_init_A
  b L_hbnA_62
L_hbfA_62:
  bl L_hb_full_A
  b L_hbnA_62
L_hboB_62:
  cmp x0, x12
  b.eq L_hbpB_62
  tbnz x7, #63, L_hbfB_62
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_62
L_hbpB_62:
  bl L_hb_v0_init_B
  b L_hbnB_62
L_hbfB_62:
  bl L_hb_full_B
  b L_hbnB_62
L_hboA_63:
  cmp x0, x8
  b.eq L_hbpA_63
  tbnz x7, #63, L_hbfA_63
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hbnA_63
L_hbpA_63:
  bl L_hb_v0_init_A
  b L_hbnA_63
L_hbfA_63:
  bl L_hb_full_A
  b L_hbnA_63
L_hboB_63:
  cmp x0, x12
  b.eq L_hbpB_63
  tbnz x7, #63, L_hbfB_63
  stp x12, x13, [x29, #32]
  stp x14, x15, [x29, #48]
  b L_hbnB_63
L_hbpB_63:
  bl L_hb_v0_init_B
  b L_hbnB_63
L_hbfB_63:
  bl L_hb_full_B
  b L_hbnB_63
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
  cmp x4, x8
  b.eq L_hb_v1_A
L_hb_adv_A:
  subs x16, x16, #1
  b.eq L_hb_drop_A
  add x29, x29, #64
  cmp x29, x25
  csel x29, x19, x29, hs
  ld64b x0, [x29]
  tbz x3, #63, L_hb_ins0_A
  cmp x0, x8
  b.eq L_hb_v0_A
L_hb_chk1_A:
  tbz x7, #63, L_hb_ins1_A
  cmp x4, x8
  b.ne L_hb_adv_A
L_hb_v1_A:
  str x16, [sp, #96]
  eor x16, x5, x9
  ubfx x16, x16, #20, #8
  eor x17, x6, x10
  and x17, x17, x27
  orr x16, x16, x17
  cbnz x16, L_hb_v1_ret_A
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_v1_ret_A
  add x17, x20, x16, lsl #6
  stp x4, x5, [x17, #0]
  stp x6, x7, [x17, #16]
  stp x8, x9, [x17, #32]
  stp x10, x11, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hb_v1_ret_A:
  ldr x16, [sp, #96]
  b L_hb_adv_A
L_hb_v0_init_A:
  eor x16, x1, x9
  ubfx x16, x16, #20, #8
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
  str x16, [sp, #96]
  eor x16, x1, x9
  ubfx x16, x16, #20, #8
  eor x17, x2, x10
  and x17, x17, x27
  orr x16, x16, x17
  cbnz x16, L_hb_v0_ret_A
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_v0_ret_A
  add x17, x20, x16, lsl #6
  stp x0, x1, [x17, #0]
  stp x2, x3, [x17, #16]
  stp x8, x9, [x17, #32]
  stp x10, x11, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hb_v0_ret_A:
  ldr x16, [sp, #96]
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
  cmp x4, x12
  b.eq L_hb_v1_B
L_hb_adv_B:
  subs x16, x16, #1
  b.eq L_hb_drop_B
  add x29, x29, #64
  cmp x29, x25
  csel x29, x19, x29, hs
  ld64b x0, [x29]
  tbz x3, #63, L_hb_ins0_B
  cmp x0, x12
  b.eq L_hb_v0_B
L_hb_chk1_B:
  tbz x7, #63, L_hb_ins1_B
  cmp x4, x12
  b.ne L_hb_adv_B
L_hb_v1_B:
  str x16, [sp, #96]
  eor x16, x5, x13
  ubfx x16, x16, #20, #8
  eor x17, x6, x14
  and x17, x17, x27
  orr x16, x16, x17
  cbnz x16, L_hb_v1_ret_B
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_v1_ret_B
  add x17, x20, x16, lsl #6
  stp x4, x5, [x17, #0]
  stp x6, x7, [x17, #16]
  stp x12, x13, [x17, #32]
  stp x14, x15, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hb_v1_ret_B:
  ldr x16, [sp, #96]
  b L_hb_adv_B
L_hb_v0_init_B:
  eor x16, x1, x13
  ubfx x16, x16, #20, #8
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
  str x16, [sp, #96]
  eor x16, x1, x13
  ubfx x16, x16, #20, #8
  eor x17, x2, x14
  and x17, x17, x27
  orr x16, x16, x17
  cbnz x16, L_hb_v0_ret_B
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hb_v0_ret_B
  add x17, x20, x16, lsl #6
  stp x0, x1, [x17, #0]
  stp x2, x3, [x17, #16]
  stp x12, x13, [x17, #32]
  stp x14, x15, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hb_v0_ret_B:
  ldr x16, [sp, #96]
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
    movz x23, #0x03EB, lsl #48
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
    str x25, [sp, #104]
    add x25, x19, x23, lsl #6
    bl L_hb_probe_A
    ldr x25, [sp, #104]
    b L_dhb_next_A
L_dhb_occ_B:
    str x25, [sp, #104]
    add x25, x19, x23, lsl #6
    bl L_hb_probe_B
    ldr x25, [sp, #104]
    b L_dhb_next_B
