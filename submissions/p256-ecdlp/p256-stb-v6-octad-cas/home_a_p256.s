.text
.p2align 2
.globl home_block_p256
home_block_p256:
  stp x19, x20, [sp, #-128]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x29, x30, [sp, #64]
  ldr x1, [x0, #8]
  ldp x19, x20, [x0, #32]
  ldp x21, x22, [x0, #48]
  add x24, x1, #0xC0
  mov x26, #0
  mov x25, #2
.globl L_hb_p0
L_hb_p0:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_0
L_hbsB_0:
  st64b x4, [x29]
L_hbnB_0:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_0
L_hbsA_0:
  st64b x0, [x29]
L_hbnA_0:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_1
L_hbsB_1:
  st64b x4, [x29]
L_hbnB_1:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_1
L_hbsA_1:
  st64b x0, [x29]
L_hbnA_1:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_2
L_hbsB_2:
  st64b x4, [x29]
L_hbnB_2:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_2
L_hbsA_2:
  st64b x0, [x29]
L_hbnA_2:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_3
L_hbsB_3:
  st64b x4, [x29]
L_hbnB_3:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_3
L_hbsA_3:
  st64b x0, [x29]
L_hbnA_3:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_4
L_hbsB_4:
  st64b x4, [x29]
L_hbnB_4:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_4
L_hbsA_4:
  st64b x0, [x29]
L_hbnA_4:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_5
L_hbsB_5:
  st64b x4, [x29]
L_hbnB_5:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_5
L_hbsA_5:
  st64b x0, [x29]
L_hbnA_5:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_6
L_hbsB_6:
  st64b x4, [x29]
L_hbnB_6:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_6
L_hbsA_6:
  st64b x0, [x29]
L_hbnA_6:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_7
L_hbsB_7:
  st64b x4, [x29]
L_hbnB_7:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_7
L_hbsA_7:
  st64b x0, [x29]
L_hbnA_7:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_8
L_hbsB_8:
  st64b x4, [x29]
L_hbnB_8:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_8
L_hbsA_8:
  st64b x0, [x29]
L_hbnA_8:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_9
L_hbsB_9:
  st64b x4, [x29]
L_hbnB_9:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_9
L_hbsA_9:
  st64b x0, [x29]
L_hbnA_9:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_10
L_hbsB_10:
  st64b x4, [x29]
L_hbnB_10:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_10
L_hbsA_10:
  st64b x0, [x29]
L_hbnA_10:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_11
L_hbsB_11:
  st64b x4, [x29]
L_hbnB_11:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_11
L_hbsA_11:
  st64b x0, [x29]
L_hbnA_11:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_12
L_hbsB_12:
  st64b x4, [x29]
L_hbnB_12:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_12
L_hbsA_12:
  st64b x0, [x29]
L_hbnA_12:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_13
L_hbsB_13:
  st64b x4, [x29]
L_hbnB_13:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_13
L_hbsA_13:
  st64b x0, [x29]
L_hbnA_13:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_14
L_hbsB_14:
  st64b x4, [x29]
L_hbnB_14:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_14
L_hbsA_14:
  st64b x0, [x29]
L_hbnA_14:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_15
L_hbsB_15:
  st64b x4, [x29]
L_hbnB_15:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_15
L_hbsA_15:
  st64b x0, [x29]
L_hbnA_15:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_16
L_hbsB_16:
  st64b x4, [x29]
L_hbnB_16:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_16
L_hbsA_16:
  st64b x0, [x29]
L_hbnA_16:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_17
L_hbsB_17:
  st64b x4, [x29]
L_hbnB_17:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_17
L_hbsA_17:
  st64b x0, [x29]
L_hbnA_17:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_18
L_hbsB_18:
  st64b x4, [x29]
L_hbnB_18:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_18
L_hbsA_18:
  st64b x0, [x29]
L_hbnA_18:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_19
L_hbsB_19:
  st64b x4, [x29]
L_hbnB_19:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_19
L_hbsA_19:
  st64b x0, [x29]
L_hbnA_19:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_20
L_hbsB_20:
  st64b x4, [x29]
L_hbnB_20:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_20
L_hbsA_20:
  st64b x0, [x29]
L_hbnA_20:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_21
L_hbsB_21:
  st64b x4, [x29]
L_hbnB_21:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_21
L_hbsA_21:
  st64b x0, [x29]
L_hbnA_21:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_22
L_hbsB_22:
  st64b x4, [x29]
L_hbnB_22:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_22
L_hbsA_22:
  st64b x0, [x29]
L_hbnA_22:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_23
L_hbsB_23:
  st64b x4, [x29]
L_hbnB_23:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_23
L_hbsA_23:
  st64b x0, [x29]
L_hbnA_23:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_24
L_hbsB_24:
  st64b x4, [x29]
L_hbnB_24:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_24
L_hbsA_24:
  st64b x0, [x29]
L_hbnA_24:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_25
L_hbsB_25:
  st64b x4, [x29]
L_hbnB_25:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_25
L_hbsA_25:
  st64b x0, [x29]
L_hbnA_25:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_26
L_hbsB_26:
  st64b x4, [x29]
L_hbnB_26:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_26
L_hbsA_26:
  st64b x0, [x29]
L_hbnA_26:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_27
L_hbsB_27:
  st64b x4, [x29]
L_hbnB_27:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_27
L_hbsA_27:
  st64b x0, [x29]
L_hbnA_27:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_28
L_hbsB_28:
  st64b x4, [x29]
L_hbnB_28:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_28
L_hbsA_28:
  st64b x0, [x29]
L_hbnA_28:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_29
L_hbsB_29:
  st64b x4, [x29]
L_hbnB_29:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_29
L_hbsA_29:
  st64b x0, [x29]
L_hbnA_29:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_30
L_hbsB_30:
  st64b x4, [x29]
L_hbnB_30:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_30
L_hbsA_30:
  st64b x0, [x29]
L_hbnA_30:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_31
L_hbsB_31:
  st64b x4, [x29]
L_hbnB_31:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_31
L_hbsA_31:
  st64b x0, [x29]
L_hbnA_31:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_32
L_hbsB_32:
  st64b x4, [x29]
L_hbnB_32:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_32
L_hbsA_32:
  st64b x0, [x29]
L_hbnA_32:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_33
L_hbsB_33:
  st64b x4, [x29]
L_hbnB_33:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_33
L_hbsA_33:
  st64b x0, [x29]
L_hbnA_33:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_34
L_hbsB_34:
  st64b x4, [x29]
L_hbnB_34:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_34
L_hbsA_34:
  st64b x0, [x29]
L_hbnA_34:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_35
L_hbsB_35:
  st64b x4, [x29]
L_hbnB_35:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_35
L_hbsA_35:
  st64b x0, [x29]
L_hbnA_35:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_36
L_hbsB_36:
  st64b x4, [x29]
L_hbnB_36:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_36
L_hbsA_36:
  st64b x0, [x29]
L_hbnA_36:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_37
L_hbsB_37:
  st64b x4, [x29]
L_hbnB_37:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_37
L_hbsA_37:
  st64b x0, [x29]
L_hbnA_37:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_38
L_hbsB_38:
  st64b x4, [x29]
L_hbnB_38:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_38
L_hbsA_38:
  st64b x0, [x29]
L_hbnA_38:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_39
L_hbsB_39:
  st64b x4, [x29]
L_hbnB_39:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_39
L_hbsA_39:
  st64b x0, [x29]
L_hbnA_39:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_40
L_hbsB_40:
  st64b x4, [x29]
L_hbnB_40:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_40
L_hbsA_40:
  st64b x0, [x29]
L_hbnA_40:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_41
L_hbsB_41:
  st64b x4, [x29]
L_hbnB_41:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_41
L_hbsA_41:
  st64b x0, [x29]
L_hbnA_41:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_42
L_hbsB_42:
  st64b x4, [x29]
L_hbnB_42:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_42
L_hbsA_42:
  st64b x0, [x29]
L_hbnA_42:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_43
L_hbsB_43:
  st64b x4, [x29]
L_hbnB_43:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_43
L_hbsA_43:
  st64b x0, [x29]
L_hbnA_43:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_44
L_hbsB_44:
  st64b x4, [x29]
L_hbnB_44:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_44
L_hbsA_44:
  st64b x0, [x29]
L_hbnA_44:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_45
L_hbsB_45:
  st64b x4, [x29]
L_hbnB_45:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_45
L_hbsA_45:
  st64b x0, [x29]
L_hbnA_45:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_46
L_hbsB_46:
  st64b x4, [x29]
L_hbnB_46:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_46
L_hbsA_46:
  st64b x0, [x29]
L_hbnA_46:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_47
L_hbsB_47:
  st64b x4, [x29]
L_hbnB_47:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_47
L_hbsA_47:
  st64b x0, [x29]
L_hbnA_47:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_48
L_hbsB_48:
  st64b x4, [x29]
L_hbnB_48:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_48
L_hbsA_48:
  st64b x0, [x29]
L_hbnA_48:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_49
L_hbsB_49:
  st64b x4, [x29]
L_hbnB_49:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_49
L_hbsA_49:
  st64b x0, [x29]
L_hbnA_49:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_50
L_hbsB_50:
  st64b x4, [x29]
L_hbnB_50:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_50
L_hbsA_50:
  st64b x0, [x29]
L_hbnA_50:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_51
L_hbsB_51:
  st64b x4, [x29]
L_hbnB_51:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_51
L_hbsA_51:
  st64b x0, [x29]
L_hbnA_51:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_52
L_hbsB_52:
  st64b x4, [x29]
L_hbnB_52:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_52
L_hbsA_52:
  st64b x0, [x29]
L_hbnA_52:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_53
L_hbsB_53:
  st64b x4, [x29]
L_hbnB_53:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_53
L_hbsA_53:
  st64b x0, [x29]
L_hbnA_53:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_54
L_hbsB_54:
  st64b x4, [x29]
L_hbnB_54:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_54
L_hbsA_54:
  st64b x0, [x29]
L_hbnA_54:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_55
L_hbsB_55:
  st64b x4, [x29]
L_hbnB_55:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_55
L_hbsA_55:
  st64b x0, [x29]
L_hbnA_55:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_56
L_hbsB_56:
  st64b x4, [x29]
L_hbnB_56:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_56
L_hbsA_56:
  st64b x0, [x29]
L_hbnA_56:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_57
L_hbsB_57:
  st64b x4, [x29]
L_hbnB_57:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_57
L_hbsA_57:
  st64b x0, [x29]
L_hbnA_57:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_58
L_hbsB_58:
  st64b x4, [x29]
L_hbnB_58:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_58
L_hbsA_58:
  st64b x0, [x29]
L_hbnA_58:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_59
L_hbsB_59:
  st64b x4, [x29]
L_hbnB_59:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_59
L_hbsA_59:
  st64b x0, [x29]
L_hbnA_59:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_60
L_hbsB_60:
  st64b x4, [x29]
L_hbnB_60:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_60
L_hbsA_60:
  st64b x0, [x29]
L_hbnA_60:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_61
L_hbsB_61:
  st64b x4, [x29]
L_hbnB_61:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_61
L_hbsA_61:
  st64b x0, [x29]
L_hbnA_61:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_62
L_hbsB_62:
  st64b x4, [x29]
L_hbnB_62:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_62
L_hbsA_62:
  st64b x0, [x29]
L_hbnA_62:
  ld64b x0, [x24]
  and x29, x4, #0x7fffffffffffffc0
  ld64b x8, [x29]
  tbnz x11, #63, L_hboB_63
L_hbsB_63:
  st64b x4, [x29]
L_hbnB_63:
  and x29, x0, #0x7fffffffffffffc0
  ld64b x4, [x29]
  tbnz x7, #63, L_hboA_63
L_hbsA_63:
  st64b x0, [x29]
L_hbnA_63:
  b L_hb_p64
L_hboB_0:
  cmp x8, x4
  b.eq L_hbpB_0
L_hbcB_0:
  tbz x15, #63, L_hbsB_0
  bl L_hb_full_B
  b L_hbnB_0
L_hbpB_0:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_0
  bl L_hb_v0i_s2_B
  b L_hbcB_0
L_hboA_0:
  cmp x4, x0
  b.eq L_hbpA_0
L_hbcA_0:
  tbz x11, #63, L_hbsA_0
  bl L_hb_full_A
  b L_hbnA_0
L_hbpA_0:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_0
  bl L_hb_v0i_s2_A
  b L_hbcA_0
L_hboB_1:
  cmp x8, x4
  b.eq L_hbpB_1
L_hbcB_1:
  tbz x15, #63, L_hbsB_1
  bl L_hb_full_B
  b L_hbnB_1
L_hbpB_1:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_1
  bl L_hb_v0i_s2_B
  b L_hbcB_1
L_hboA_1:
  cmp x4, x0
  b.eq L_hbpA_1
L_hbcA_1:
  tbz x11, #63, L_hbsA_1
  bl L_hb_full_A
  b L_hbnA_1
L_hbpA_1:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_1
  bl L_hb_v0i_s2_A
  b L_hbcA_1
L_hboB_2:
  cmp x8, x4
  b.eq L_hbpB_2
L_hbcB_2:
  tbz x15, #63, L_hbsB_2
  bl L_hb_full_B
  b L_hbnB_2
L_hbpB_2:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_2
  bl L_hb_v0i_s2_B
  b L_hbcB_2
L_hboA_2:
  cmp x4, x0
  b.eq L_hbpA_2
L_hbcA_2:
  tbz x11, #63, L_hbsA_2
  bl L_hb_full_A
  b L_hbnA_2
L_hbpA_2:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_2
  bl L_hb_v0i_s2_A
  b L_hbcA_2
L_hboB_3:
  cmp x8, x4
  b.eq L_hbpB_3
L_hbcB_3:
  tbz x15, #63, L_hbsB_3
  bl L_hb_full_B
  b L_hbnB_3
L_hbpB_3:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_3
  bl L_hb_v0i_s2_B
  b L_hbcB_3
L_hboA_3:
  cmp x4, x0
  b.eq L_hbpA_3
L_hbcA_3:
  tbz x11, #63, L_hbsA_3
  bl L_hb_full_A
  b L_hbnA_3
L_hbpA_3:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_3
  bl L_hb_v0i_s2_A
  b L_hbcA_3
L_hboB_4:
  cmp x8, x4
  b.eq L_hbpB_4
L_hbcB_4:
  tbz x15, #63, L_hbsB_4
  bl L_hb_full_B
  b L_hbnB_4
L_hbpB_4:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_4
  bl L_hb_v0i_s2_B
  b L_hbcB_4
L_hboA_4:
  cmp x4, x0
  b.eq L_hbpA_4
L_hbcA_4:
  tbz x11, #63, L_hbsA_4
  bl L_hb_full_A
  b L_hbnA_4
L_hbpA_4:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_4
  bl L_hb_v0i_s2_A
  b L_hbcA_4
L_hboB_5:
  cmp x8, x4
  b.eq L_hbpB_5
L_hbcB_5:
  tbz x15, #63, L_hbsB_5
  bl L_hb_full_B
  b L_hbnB_5
L_hbpB_5:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_5
  bl L_hb_v0i_s2_B
  b L_hbcB_5
L_hboA_5:
  cmp x4, x0
  b.eq L_hbpA_5
L_hbcA_5:
  tbz x11, #63, L_hbsA_5
  bl L_hb_full_A
  b L_hbnA_5
L_hbpA_5:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_5
  bl L_hb_v0i_s2_A
  b L_hbcA_5
L_hboB_6:
  cmp x8, x4
  b.eq L_hbpB_6
L_hbcB_6:
  tbz x15, #63, L_hbsB_6
  bl L_hb_full_B
  b L_hbnB_6
L_hbpB_6:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_6
  bl L_hb_v0i_s2_B
  b L_hbcB_6
L_hboA_6:
  cmp x4, x0
  b.eq L_hbpA_6
L_hbcA_6:
  tbz x11, #63, L_hbsA_6
  bl L_hb_full_A
  b L_hbnA_6
L_hbpA_6:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_6
  bl L_hb_v0i_s2_A
  b L_hbcA_6
L_hboB_7:
  cmp x8, x4
  b.eq L_hbpB_7
L_hbcB_7:
  tbz x15, #63, L_hbsB_7
  bl L_hb_full_B
  b L_hbnB_7
L_hbpB_7:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_7
  bl L_hb_v0i_s2_B
  b L_hbcB_7
L_hboA_7:
  cmp x4, x0
  b.eq L_hbpA_7
L_hbcA_7:
  tbz x11, #63, L_hbsA_7
  bl L_hb_full_A
  b L_hbnA_7
L_hbpA_7:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_7
  bl L_hb_v0i_s2_A
  b L_hbcA_7
L_hboB_8:
  cmp x8, x4
  b.eq L_hbpB_8
L_hbcB_8:
  tbz x15, #63, L_hbsB_8
  bl L_hb_full_B
  b L_hbnB_8
L_hbpB_8:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_8
  bl L_hb_v0i_s2_B
  b L_hbcB_8
L_hboA_8:
  cmp x4, x0
  b.eq L_hbpA_8
L_hbcA_8:
  tbz x11, #63, L_hbsA_8
  bl L_hb_full_A
  b L_hbnA_8
L_hbpA_8:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_8
  bl L_hb_v0i_s2_A
  b L_hbcA_8
L_hboB_9:
  cmp x8, x4
  b.eq L_hbpB_9
L_hbcB_9:
  tbz x15, #63, L_hbsB_9
  bl L_hb_full_B
  b L_hbnB_9
L_hbpB_9:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_9
  bl L_hb_v0i_s2_B
  b L_hbcB_9
L_hboA_9:
  cmp x4, x0
  b.eq L_hbpA_9
L_hbcA_9:
  tbz x11, #63, L_hbsA_9
  bl L_hb_full_A
  b L_hbnA_9
L_hbpA_9:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_9
  bl L_hb_v0i_s2_A
  b L_hbcA_9
L_hboB_10:
  cmp x8, x4
  b.eq L_hbpB_10
L_hbcB_10:
  tbz x15, #63, L_hbsB_10
  bl L_hb_full_B
  b L_hbnB_10
L_hbpB_10:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_10
  bl L_hb_v0i_s2_B
  b L_hbcB_10
L_hboA_10:
  cmp x4, x0
  b.eq L_hbpA_10
L_hbcA_10:
  tbz x11, #63, L_hbsA_10
  bl L_hb_full_A
  b L_hbnA_10
L_hbpA_10:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_10
  bl L_hb_v0i_s2_A
  b L_hbcA_10
L_hboB_11:
  cmp x8, x4
  b.eq L_hbpB_11
L_hbcB_11:
  tbz x15, #63, L_hbsB_11
  bl L_hb_full_B
  b L_hbnB_11
L_hbpB_11:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_11
  bl L_hb_v0i_s2_B
  b L_hbcB_11
L_hboA_11:
  cmp x4, x0
  b.eq L_hbpA_11
L_hbcA_11:
  tbz x11, #63, L_hbsA_11
  bl L_hb_full_A
  b L_hbnA_11
L_hbpA_11:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_11
  bl L_hb_v0i_s2_A
  b L_hbcA_11
L_hboB_12:
  cmp x8, x4
  b.eq L_hbpB_12
L_hbcB_12:
  tbz x15, #63, L_hbsB_12
  bl L_hb_full_B
  b L_hbnB_12
L_hbpB_12:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_12
  bl L_hb_v0i_s2_B
  b L_hbcB_12
L_hboA_12:
  cmp x4, x0
  b.eq L_hbpA_12
L_hbcA_12:
  tbz x11, #63, L_hbsA_12
  bl L_hb_full_A
  b L_hbnA_12
L_hbpA_12:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_12
  bl L_hb_v0i_s2_A
  b L_hbcA_12
L_hboB_13:
  cmp x8, x4
  b.eq L_hbpB_13
L_hbcB_13:
  tbz x15, #63, L_hbsB_13
  bl L_hb_full_B
  b L_hbnB_13
L_hbpB_13:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_13
  bl L_hb_v0i_s2_B
  b L_hbcB_13
L_hboA_13:
  cmp x4, x0
  b.eq L_hbpA_13
L_hbcA_13:
  tbz x11, #63, L_hbsA_13
  bl L_hb_full_A
  b L_hbnA_13
L_hbpA_13:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_13
  bl L_hb_v0i_s2_A
  b L_hbcA_13
L_hboB_14:
  cmp x8, x4
  b.eq L_hbpB_14
L_hbcB_14:
  tbz x15, #63, L_hbsB_14
  bl L_hb_full_B
  b L_hbnB_14
L_hbpB_14:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_14
  bl L_hb_v0i_s2_B
  b L_hbcB_14
L_hboA_14:
  cmp x4, x0
  b.eq L_hbpA_14
L_hbcA_14:
  tbz x11, #63, L_hbsA_14
  bl L_hb_full_A
  b L_hbnA_14
L_hbpA_14:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_14
  bl L_hb_v0i_s2_A
  b L_hbcA_14
L_hboB_15:
  cmp x8, x4
  b.eq L_hbpB_15
L_hbcB_15:
  tbz x15, #63, L_hbsB_15
  bl L_hb_full_B
  b L_hbnB_15
L_hbpB_15:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_15
  bl L_hb_v0i_s2_B
  b L_hbcB_15
L_hboA_15:
  cmp x4, x0
  b.eq L_hbpA_15
L_hbcA_15:
  tbz x11, #63, L_hbsA_15
  bl L_hb_full_A
  b L_hbnA_15
L_hbpA_15:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_15
  bl L_hb_v0i_s2_A
  b L_hbcA_15
L_hboB_16:
  cmp x8, x4
  b.eq L_hbpB_16
L_hbcB_16:
  tbz x15, #63, L_hbsB_16
  bl L_hb_full_B
  b L_hbnB_16
L_hbpB_16:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_16
  bl L_hb_v0i_s2_B
  b L_hbcB_16
L_hboA_16:
  cmp x4, x0
  b.eq L_hbpA_16
L_hbcA_16:
  tbz x11, #63, L_hbsA_16
  bl L_hb_full_A
  b L_hbnA_16
L_hbpA_16:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_16
  bl L_hb_v0i_s2_A
  b L_hbcA_16
L_hboB_17:
  cmp x8, x4
  b.eq L_hbpB_17
L_hbcB_17:
  tbz x15, #63, L_hbsB_17
  bl L_hb_full_B
  b L_hbnB_17
L_hbpB_17:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_17
  bl L_hb_v0i_s2_B
  b L_hbcB_17
L_hboA_17:
  cmp x4, x0
  b.eq L_hbpA_17
L_hbcA_17:
  tbz x11, #63, L_hbsA_17
  bl L_hb_full_A
  b L_hbnA_17
L_hbpA_17:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_17
  bl L_hb_v0i_s2_A
  b L_hbcA_17
L_hboB_18:
  cmp x8, x4
  b.eq L_hbpB_18
L_hbcB_18:
  tbz x15, #63, L_hbsB_18
  bl L_hb_full_B
  b L_hbnB_18
L_hbpB_18:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_18
  bl L_hb_v0i_s2_B
  b L_hbcB_18
L_hboA_18:
  cmp x4, x0
  b.eq L_hbpA_18
L_hbcA_18:
  tbz x11, #63, L_hbsA_18
  bl L_hb_full_A
  b L_hbnA_18
L_hbpA_18:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_18
  bl L_hb_v0i_s2_A
  b L_hbcA_18
L_hboB_19:
  cmp x8, x4
  b.eq L_hbpB_19
L_hbcB_19:
  tbz x15, #63, L_hbsB_19
  bl L_hb_full_B
  b L_hbnB_19
L_hbpB_19:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_19
  bl L_hb_v0i_s2_B
  b L_hbcB_19
L_hboA_19:
  cmp x4, x0
  b.eq L_hbpA_19
L_hbcA_19:
  tbz x11, #63, L_hbsA_19
  bl L_hb_full_A
  b L_hbnA_19
L_hbpA_19:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_19
  bl L_hb_v0i_s2_A
  b L_hbcA_19
L_hboB_20:
  cmp x8, x4
  b.eq L_hbpB_20
L_hbcB_20:
  tbz x15, #63, L_hbsB_20
  bl L_hb_full_B
  b L_hbnB_20
L_hbpB_20:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_20
  bl L_hb_v0i_s2_B
  b L_hbcB_20
L_hboA_20:
  cmp x4, x0
  b.eq L_hbpA_20
L_hbcA_20:
  tbz x11, #63, L_hbsA_20
  bl L_hb_full_A
  b L_hbnA_20
L_hbpA_20:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_20
  bl L_hb_v0i_s2_A
  b L_hbcA_20
L_hboB_21:
  cmp x8, x4
  b.eq L_hbpB_21
L_hbcB_21:
  tbz x15, #63, L_hbsB_21
  bl L_hb_full_B
  b L_hbnB_21
L_hbpB_21:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_21
  bl L_hb_v0i_s2_B
  b L_hbcB_21
L_hboA_21:
  cmp x4, x0
  b.eq L_hbpA_21
L_hbcA_21:
  tbz x11, #63, L_hbsA_21
  bl L_hb_full_A
  b L_hbnA_21
L_hbpA_21:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_21
  bl L_hb_v0i_s2_A
  b L_hbcA_21
L_hboB_22:
  cmp x8, x4
  b.eq L_hbpB_22
L_hbcB_22:
  tbz x15, #63, L_hbsB_22
  bl L_hb_full_B
  b L_hbnB_22
L_hbpB_22:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_22
  bl L_hb_v0i_s2_B
  b L_hbcB_22
L_hboA_22:
  cmp x4, x0
  b.eq L_hbpA_22
L_hbcA_22:
  tbz x11, #63, L_hbsA_22
  bl L_hb_full_A
  b L_hbnA_22
L_hbpA_22:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_22
  bl L_hb_v0i_s2_A
  b L_hbcA_22
L_hboB_23:
  cmp x8, x4
  b.eq L_hbpB_23
L_hbcB_23:
  tbz x15, #63, L_hbsB_23
  bl L_hb_full_B
  b L_hbnB_23
L_hbpB_23:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_23
  bl L_hb_v0i_s2_B
  b L_hbcB_23
L_hboA_23:
  cmp x4, x0
  b.eq L_hbpA_23
L_hbcA_23:
  tbz x11, #63, L_hbsA_23
  bl L_hb_full_A
  b L_hbnA_23
L_hbpA_23:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_23
  bl L_hb_v0i_s2_A
  b L_hbcA_23
L_hboB_24:
  cmp x8, x4
  b.eq L_hbpB_24
L_hbcB_24:
  tbz x15, #63, L_hbsB_24
  bl L_hb_full_B
  b L_hbnB_24
L_hbpB_24:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_24
  bl L_hb_v0i_s2_B
  b L_hbcB_24
L_hboA_24:
  cmp x4, x0
  b.eq L_hbpA_24
L_hbcA_24:
  tbz x11, #63, L_hbsA_24
  bl L_hb_full_A
  b L_hbnA_24
L_hbpA_24:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_24
  bl L_hb_v0i_s2_A
  b L_hbcA_24
L_hboB_25:
  cmp x8, x4
  b.eq L_hbpB_25
L_hbcB_25:
  tbz x15, #63, L_hbsB_25
  bl L_hb_full_B
  b L_hbnB_25
L_hbpB_25:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_25
  bl L_hb_v0i_s2_B
  b L_hbcB_25
L_hboA_25:
  cmp x4, x0
  b.eq L_hbpA_25
L_hbcA_25:
  tbz x11, #63, L_hbsA_25
  bl L_hb_full_A
  b L_hbnA_25
L_hbpA_25:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_25
  bl L_hb_v0i_s2_A
  b L_hbcA_25
L_hboB_26:
  cmp x8, x4
  b.eq L_hbpB_26
L_hbcB_26:
  tbz x15, #63, L_hbsB_26
  bl L_hb_full_B
  b L_hbnB_26
L_hbpB_26:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_26
  bl L_hb_v0i_s2_B
  b L_hbcB_26
L_hboA_26:
  cmp x4, x0
  b.eq L_hbpA_26
L_hbcA_26:
  tbz x11, #63, L_hbsA_26
  bl L_hb_full_A
  b L_hbnA_26
L_hbpA_26:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_26
  bl L_hb_v0i_s2_A
  b L_hbcA_26
L_hboB_27:
  cmp x8, x4
  b.eq L_hbpB_27
L_hbcB_27:
  tbz x15, #63, L_hbsB_27
  bl L_hb_full_B
  b L_hbnB_27
L_hbpB_27:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_27
  bl L_hb_v0i_s2_B
  b L_hbcB_27
L_hboA_27:
  cmp x4, x0
  b.eq L_hbpA_27
L_hbcA_27:
  tbz x11, #63, L_hbsA_27
  bl L_hb_full_A
  b L_hbnA_27
L_hbpA_27:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_27
  bl L_hb_v0i_s2_A
  b L_hbcA_27
L_hboB_28:
  cmp x8, x4
  b.eq L_hbpB_28
L_hbcB_28:
  tbz x15, #63, L_hbsB_28
  bl L_hb_full_B
  b L_hbnB_28
L_hbpB_28:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_28
  bl L_hb_v0i_s2_B
  b L_hbcB_28
L_hboA_28:
  cmp x4, x0
  b.eq L_hbpA_28
L_hbcA_28:
  tbz x11, #63, L_hbsA_28
  bl L_hb_full_A
  b L_hbnA_28
L_hbpA_28:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_28
  bl L_hb_v0i_s2_A
  b L_hbcA_28
L_hboB_29:
  cmp x8, x4
  b.eq L_hbpB_29
L_hbcB_29:
  tbz x15, #63, L_hbsB_29
  bl L_hb_full_B
  b L_hbnB_29
L_hbpB_29:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_29
  bl L_hb_v0i_s2_B
  b L_hbcB_29
L_hboA_29:
  cmp x4, x0
  b.eq L_hbpA_29
L_hbcA_29:
  tbz x11, #63, L_hbsA_29
  bl L_hb_full_A
  b L_hbnA_29
L_hbpA_29:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_29
  bl L_hb_v0i_s2_A
  b L_hbcA_29
L_hboB_30:
  cmp x8, x4
  b.eq L_hbpB_30
L_hbcB_30:
  tbz x15, #63, L_hbsB_30
  bl L_hb_full_B
  b L_hbnB_30
L_hbpB_30:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_30
  bl L_hb_v0i_s2_B
  b L_hbcB_30
L_hboA_30:
  cmp x4, x0
  b.eq L_hbpA_30
L_hbcA_30:
  tbz x11, #63, L_hbsA_30
  bl L_hb_full_A
  b L_hbnA_30
L_hbpA_30:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_30
  bl L_hb_v0i_s2_A
  b L_hbcA_30
L_hboB_31:
  cmp x8, x4
  b.eq L_hbpB_31
L_hbcB_31:
  tbz x15, #63, L_hbsB_31
  bl L_hb_full_B
  b L_hbnB_31
L_hbpB_31:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_31
  bl L_hb_v0i_s2_B
  b L_hbcB_31
L_hboA_31:
  cmp x4, x0
  b.eq L_hbpA_31
L_hbcA_31:
  tbz x11, #63, L_hbsA_31
  bl L_hb_full_A
  b L_hbnA_31
L_hbpA_31:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_31
  bl L_hb_v0i_s2_A
  b L_hbcA_31
L_hboB_32:
  cmp x8, x4
  b.eq L_hbpB_32
L_hbcB_32:
  tbz x15, #63, L_hbsB_32
  bl L_hb_full_B
  b L_hbnB_32
L_hbpB_32:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_32
  bl L_hb_v0i_s2_B
  b L_hbcB_32
L_hboA_32:
  cmp x4, x0
  b.eq L_hbpA_32
L_hbcA_32:
  tbz x11, #63, L_hbsA_32
  bl L_hb_full_A
  b L_hbnA_32
L_hbpA_32:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_32
  bl L_hb_v0i_s2_A
  b L_hbcA_32
L_hboB_33:
  cmp x8, x4
  b.eq L_hbpB_33
L_hbcB_33:
  tbz x15, #63, L_hbsB_33
  bl L_hb_full_B
  b L_hbnB_33
L_hbpB_33:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_33
  bl L_hb_v0i_s2_B
  b L_hbcB_33
L_hboA_33:
  cmp x4, x0
  b.eq L_hbpA_33
L_hbcA_33:
  tbz x11, #63, L_hbsA_33
  bl L_hb_full_A
  b L_hbnA_33
L_hbpA_33:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_33
  bl L_hb_v0i_s2_A
  b L_hbcA_33
L_hboB_34:
  cmp x8, x4
  b.eq L_hbpB_34
L_hbcB_34:
  tbz x15, #63, L_hbsB_34
  bl L_hb_full_B
  b L_hbnB_34
L_hbpB_34:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_34
  bl L_hb_v0i_s2_B
  b L_hbcB_34
L_hboA_34:
  cmp x4, x0
  b.eq L_hbpA_34
L_hbcA_34:
  tbz x11, #63, L_hbsA_34
  bl L_hb_full_A
  b L_hbnA_34
L_hbpA_34:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_34
  bl L_hb_v0i_s2_A
  b L_hbcA_34
L_hboB_35:
  cmp x8, x4
  b.eq L_hbpB_35
L_hbcB_35:
  tbz x15, #63, L_hbsB_35
  bl L_hb_full_B
  b L_hbnB_35
L_hbpB_35:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_35
  bl L_hb_v0i_s2_B
  b L_hbcB_35
L_hboA_35:
  cmp x4, x0
  b.eq L_hbpA_35
L_hbcA_35:
  tbz x11, #63, L_hbsA_35
  bl L_hb_full_A
  b L_hbnA_35
L_hbpA_35:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_35
  bl L_hb_v0i_s2_A
  b L_hbcA_35
L_hboB_36:
  cmp x8, x4
  b.eq L_hbpB_36
L_hbcB_36:
  tbz x15, #63, L_hbsB_36
  bl L_hb_full_B
  b L_hbnB_36
L_hbpB_36:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_36
  bl L_hb_v0i_s2_B
  b L_hbcB_36
L_hboA_36:
  cmp x4, x0
  b.eq L_hbpA_36
L_hbcA_36:
  tbz x11, #63, L_hbsA_36
  bl L_hb_full_A
  b L_hbnA_36
L_hbpA_36:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_36
  bl L_hb_v0i_s2_A
  b L_hbcA_36
L_hboB_37:
  cmp x8, x4
  b.eq L_hbpB_37
L_hbcB_37:
  tbz x15, #63, L_hbsB_37
  bl L_hb_full_B
  b L_hbnB_37
L_hbpB_37:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_37
  bl L_hb_v0i_s2_B
  b L_hbcB_37
L_hboA_37:
  cmp x4, x0
  b.eq L_hbpA_37
L_hbcA_37:
  tbz x11, #63, L_hbsA_37
  bl L_hb_full_A
  b L_hbnA_37
L_hbpA_37:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_37
  bl L_hb_v0i_s2_A
  b L_hbcA_37
L_hboB_38:
  cmp x8, x4
  b.eq L_hbpB_38
L_hbcB_38:
  tbz x15, #63, L_hbsB_38
  bl L_hb_full_B
  b L_hbnB_38
L_hbpB_38:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_38
  bl L_hb_v0i_s2_B
  b L_hbcB_38
L_hboA_38:
  cmp x4, x0
  b.eq L_hbpA_38
L_hbcA_38:
  tbz x11, #63, L_hbsA_38
  bl L_hb_full_A
  b L_hbnA_38
L_hbpA_38:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_38
  bl L_hb_v0i_s2_A
  b L_hbcA_38
L_hboB_39:
  cmp x8, x4
  b.eq L_hbpB_39
L_hbcB_39:
  tbz x15, #63, L_hbsB_39
  bl L_hb_full_B
  b L_hbnB_39
L_hbpB_39:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_39
  bl L_hb_v0i_s2_B
  b L_hbcB_39
L_hboA_39:
  cmp x4, x0
  b.eq L_hbpA_39
L_hbcA_39:
  tbz x11, #63, L_hbsA_39
  bl L_hb_full_A
  b L_hbnA_39
L_hbpA_39:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_39
  bl L_hb_v0i_s2_A
  b L_hbcA_39
L_hboB_40:
  cmp x8, x4
  b.eq L_hbpB_40
L_hbcB_40:
  tbz x15, #63, L_hbsB_40
  bl L_hb_full_B
  b L_hbnB_40
L_hbpB_40:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_40
  bl L_hb_v0i_s2_B
  b L_hbcB_40
L_hboA_40:
  cmp x4, x0
  b.eq L_hbpA_40
L_hbcA_40:
  tbz x11, #63, L_hbsA_40
  bl L_hb_full_A
  b L_hbnA_40
L_hbpA_40:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_40
  bl L_hb_v0i_s2_A
  b L_hbcA_40
L_hboB_41:
  cmp x8, x4
  b.eq L_hbpB_41
L_hbcB_41:
  tbz x15, #63, L_hbsB_41
  bl L_hb_full_B
  b L_hbnB_41
L_hbpB_41:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_41
  bl L_hb_v0i_s2_B
  b L_hbcB_41
L_hboA_41:
  cmp x4, x0
  b.eq L_hbpA_41
L_hbcA_41:
  tbz x11, #63, L_hbsA_41
  bl L_hb_full_A
  b L_hbnA_41
L_hbpA_41:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_41
  bl L_hb_v0i_s2_A
  b L_hbcA_41
L_hboB_42:
  cmp x8, x4
  b.eq L_hbpB_42
L_hbcB_42:
  tbz x15, #63, L_hbsB_42
  bl L_hb_full_B
  b L_hbnB_42
L_hbpB_42:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_42
  bl L_hb_v0i_s2_B
  b L_hbcB_42
L_hboA_42:
  cmp x4, x0
  b.eq L_hbpA_42
L_hbcA_42:
  tbz x11, #63, L_hbsA_42
  bl L_hb_full_A
  b L_hbnA_42
L_hbpA_42:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_42
  bl L_hb_v0i_s2_A
  b L_hbcA_42
L_hboB_43:
  cmp x8, x4
  b.eq L_hbpB_43
L_hbcB_43:
  tbz x15, #63, L_hbsB_43
  bl L_hb_full_B
  b L_hbnB_43
L_hbpB_43:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_43
  bl L_hb_v0i_s2_B
  b L_hbcB_43
L_hboA_43:
  cmp x4, x0
  b.eq L_hbpA_43
L_hbcA_43:
  tbz x11, #63, L_hbsA_43
  bl L_hb_full_A
  b L_hbnA_43
L_hbpA_43:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_43
  bl L_hb_v0i_s2_A
  b L_hbcA_43
L_hboB_44:
  cmp x8, x4
  b.eq L_hbpB_44
L_hbcB_44:
  tbz x15, #63, L_hbsB_44
  bl L_hb_full_B
  b L_hbnB_44
L_hbpB_44:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_44
  bl L_hb_v0i_s2_B
  b L_hbcB_44
L_hboA_44:
  cmp x4, x0
  b.eq L_hbpA_44
L_hbcA_44:
  tbz x11, #63, L_hbsA_44
  bl L_hb_full_A
  b L_hbnA_44
L_hbpA_44:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_44
  bl L_hb_v0i_s2_A
  b L_hbcA_44
L_hboB_45:
  cmp x8, x4
  b.eq L_hbpB_45
L_hbcB_45:
  tbz x15, #63, L_hbsB_45
  bl L_hb_full_B
  b L_hbnB_45
L_hbpB_45:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_45
  bl L_hb_v0i_s2_B
  b L_hbcB_45
L_hboA_45:
  cmp x4, x0
  b.eq L_hbpA_45
L_hbcA_45:
  tbz x11, #63, L_hbsA_45
  bl L_hb_full_A
  b L_hbnA_45
L_hbpA_45:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_45
  bl L_hb_v0i_s2_A
  b L_hbcA_45
L_hboB_46:
  cmp x8, x4
  b.eq L_hbpB_46
L_hbcB_46:
  tbz x15, #63, L_hbsB_46
  bl L_hb_full_B
  b L_hbnB_46
L_hbpB_46:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_46
  bl L_hb_v0i_s2_B
  b L_hbcB_46
L_hboA_46:
  cmp x4, x0
  b.eq L_hbpA_46
L_hbcA_46:
  tbz x11, #63, L_hbsA_46
  bl L_hb_full_A
  b L_hbnA_46
L_hbpA_46:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_46
  bl L_hb_v0i_s2_A
  b L_hbcA_46
L_hboB_47:
  cmp x8, x4
  b.eq L_hbpB_47
L_hbcB_47:
  tbz x15, #63, L_hbsB_47
  bl L_hb_full_B
  b L_hbnB_47
L_hbpB_47:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_47
  bl L_hb_v0i_s2_B
  b L_hbcB_47
L_hboA_47:
  cmp x4, x0
  b.eq L_hbpA_47
L_hbcA_47:
  tbz x11, #63, L_hbsA_47
  bl L_hb_full_A
  b L_hbnA_47
L_hbpA_47:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_47
  bl L_hb_v0i_s2_A
  b L_hbcA_47
L_hboB_48:
  cmp x8, x4
  b.eq L_hbpB_48
L_hbcB_48:
  tbz x15, #63, L_hbsB_48
  bl L_hb_full_B
  b L_hbnB_48
L_hbpB_48:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_48
  bl L_hb_v0i_s2_B
  b L_hbcB_48
L_hboA_48:
  cmp x4, x0
  b.eq L_hbpA_48
L_hbcA_48:
  tbz x11, #63, L_hbsA_48
  bl L_hb_full_A
  b L_hbnA_48
L_hbpA_48:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_48
  bl L_hb_v0i_s2_A
  b L_hbcA_48
L_hboB_49:
  cmp x8, x4
  b.eq L_hbpB_49
L_hbcB_49:
  tbz x15, #63, L_hbsB_49
  bl L_hb_full_B
  b L_hbnB_49
L_hbpB_49:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_49
  bl L_hb_v0i_s2_B
  b L_hbcB_49
L_hboA_49:
  cmp x4, x0
  b.eq L_hbpA_49
L_hbcA_49:
  tbz x11, #63, L_hbsA_49
  bl L_hb_full_A
  b L_hbnA_49
L_hbpA_49:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_49
  bl L_hb_v0i_s2_A
  b L_hbcA_49
L_hboB_50:
  cmp x8, x4
  b.eq L_hbpB_50
L_hbcB_50:
  tbz x15, #63, L_hbsB_50
  bl L_hb_full_B
  b L_hbnB_50
L_hbpB_50:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_50
  bl L_hb_v0i_s2_B
  b L_hbcB_50
L_hboA_50:
  cmp x4, x0
  b.eq L_hbpA_50
L_hbcA_50:
  tbz x11, #63, L_hbsA_50
  bl L_hb_full_A
  b L_hbnA_50
L_hbpA_50:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_50
  bl L_hb_v0i_s2_A
  b L_hbcA_50
L_hboB_51:
  cmp x8, x4
  b.eq L_hbpB_51
L_hbcB_51:
  tbz x15, #63, L_hbsB_51
  bl L_hb_full_B
  b L_hbnB_51
L_hbpB_51:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_51
  bl L_hb_v0i_s2_B
  b L_hbcB_51
L_hboA_51:
  cmp x4, x0
  b.eq L_hbpA_51
L_hbcA_51:
  tbz x11, #63, L_hbsA_51
  bl L_hb_full_A
  b L_hbnA_51
L_hbpA_51:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_51
  bl L_hb_v0i_s2_A
  b L_hbcA_51
L_hboB_52:
  cmp x8, x4
  b.eq L_hbpB_52
L_hbcB_52:
  tbz x15, #63, L_hbsB_52
  bl L_hb_full_B
  b L_hbnB_52
L_hbpB_52:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_52
  bl L_hb_v0i_s2_B
  b L_hbcB_52
L_hboA_52:
  cmp x4, x0
  b.eq L_hbpA_52
L_hbcA_52:
  tbz x11, #63, L_hbsA_52
  bl L_hb_full_A
  b L_hbnA_52
L_hbpA_52:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_52
  bl L_hb_v0i_s2_A
  b L_hbcA_52
L_hboB_53:
  cmp x8, x4
  b.eq L_hbpB_53
L_hbcB_53:
  tbz x15, #63, L_hbsB_53
  bl L_hb_full_B
  b L_hbnB_53
L_hbpB_53:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_53
  bl L_hb_v0i_s2_B
  b L_hbcB_53
L_hboA_53:
  cmp x4, x0
  b.eq L_hbpA_53
L_hbcA_53:
  tbz x11, #63, L_hbsA_53
  bl L_hb_full_A
  b L_hbnA_53
L_hbpA_53:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_53
  bl L_hb_v0i_s2_A
  b L_hbcA_53
L_hboB_54:
  cmp x8, x4
  b.eq L_hbpB_54
L_hbcB_54:
  tbz x15, #63, L_hbsB_54
  bl L_hb_full_B
  b L_hbnB_54
L_hbpB_54:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_54
  bl L_hb_v0i_s2_B
  b L_hbcB_54
L_hboA_54:
  cmp x4, x0
  b.eq L_hbpA_54
L_hbcA_54:
  tbz x11, #63, L_hbsA_54
  bl L_hb_full_A
  b L_hbnA_54
L_hbpA_54:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_54
  bl L_hb_v0i_s2_A
  b L_hbcA_54
L_hboB_55:
  cmp x8, x4
  b.eq L_hbpB_55
L_hbcB_55:
  tbz x15, #63, L_hbsB_55
  bl L_hb_full_B
  b L_hbnB_55
L_hbpB_55:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_55
  bl L_hb_v0i_s2_B
  b L_hbcB_55
L_hboA_55:
  cmp x4, x0
  b.eq L_hbpA_55
L_hbcA_55:
  tbz x11, #63, L_hbsA_55
  bl L_hb_full_A
  b L_hbnA_55
L_hbpA_55:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_55
  bl L_hb_v0i_s2_A
  b L_hbcA_55
L_hboB_56:
  cmp x8, x4
  b.eq L_hbpB_56
L_hbcB_56:
  tbz x15, #63, L_hbsB_56
  bl L_hb_full_B
  b L_hbnB_56
L_hbpB_56:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_56
  bl L_hb_v0i_s2_B
  b L_hbcB_56
L_hboA_56:
  cmp x4, x0
  b.eq L_hbpA_56
L_hbcA_56:
  tbz x11, #63, L_hbsA_56
  bl L_hb_full_A
  b L_hbnA_56
L_hbpA_56:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_56
  bl L_hb_v0i_s2_A
  b L_hbcA_56
L_hboB_57:
  cmp x8, x4
  b.eq L_hbpB_57
L_hbcB_57:
  tbz x15, #63, L_hbsB_57
  bl L_hb_full_B
  b L_hbnB_57
L_hbpB_57:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_57
  bl L_hb_v0i_s2_B
  b L_hbcB_57
L_hboA_57:
  cmp x4, x0
  b.eq L_hbpA_57
L_hbcA_57:
  tbz x11, #63, L_hbsA_57
  bl L_hb_full_A
  b L_hbnA_57
L_hbpA_57:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_57
  bl L_hb_v0i_s2_A
  b L_hbcA_57
L_hboB_58:
  cmp x8, x4
  b.eq L_hbpB_58
L_hbcB_58:
  tbz x15, #63, L_hbsB_58
  bl L_hb_full_B
  b L_hbnB_58
L_hbpB_58:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_58
  bl L_hb_v0i_s2_B
  b L_hbcB_58
L_hboA_58:
  cmp x4, x0
  b.eq L_hbpA_58
L_hbcA_58:
  tbz x11, #63, L_hbsA_58
  bl L_hb_full_A
  b L_hbnA_58
L_hbpA_58:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_58
  bl L_hb_v0i_s2_A
  b L_hbcA_58
L_hboB_59:
  cmp x8, x4
  b.eq L_hbpB_59
L_hbcB_59:
  tbz x15, #63, L_hbsB_59
  bl L_hb_full_B
  b L_hbnB_59
L_hbpB_59:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_59
  bl L_hb_v0i_s2_B
  b L_hbcB_59
L_hboA_59:
  cmp x4, x0
  b.eq L_hbpA_59
L_hbcA_59:
  tbz x11, #63, L_hbsA_59
  bl L_hb_full_A
  b L_hbnA_59
L_hbpA_59:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_59
  bl L_hb_v0i_s2_A
  b L_hbcA_59
L_hboB_60:
  cmp x8, x4
  b.eq L_hbpB_60
L_hbcB_60:
  tbz x15, #63, L_hbsB_60
  bl L_hb_full_B
  b L_hbnB_60
L_hbpB_60:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_60
  bl L_hb_v0i_s2_B
  b L_hbcB_60
L_hboA_60:
  cmp x4, x0
  b.eq L_hbpA_60
L_hbcA_60:
  tbz x11, #63, L_hbsA_60
  bl L_hb_full_A
  b L_hbnA_60
L_hbpA_60:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_60
  bl L_hb_v0i_s2_A
  b L_hbcA_60
L_hboB_61:
  cmp x8, x4
  b.eq L_hbpB_61
L_hbcB_61:
  tbz x15, #63, L_hbsB_61
  bl L_hb_full_B
  b L_hbnB_61
L_hbpB_61:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_61
  bl L_hb_v0i_s2_B
  b L_hbcB_61
L_hboA_61:
  cmp x4, x0
  b.eq L_hbpA_61
L_hbcA_61:
  tbz x11, #63, L_hbsA_61
  bl L_hb_full_A
  b L_hbnA_61
L_hbpA_61:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_61
  bl L_hb_v0i_s2_A
  b L_hbcA_61
L_hboB_62:
  cmp x8, x4
  b.eq L_hbpB_62
L_hbcB_62:
  tbz x15, #63, L_hbsB_62
  bl L_hb_full_B
  b L_hbnB_62
L_hbpB_62:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_62
  bl L_hb_v0i_s2_B
  b L_hbcB_62
L_hboA_62:
  cmp x4, x0
  b.eq L_hbpA_62
L_hbcA_62:
  tbz x11, #63, L_hbsA_62
  bl L_hb_full_A
  b L_hbnA_62
L_hbpA_62:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_62
  bl L_hb_v0i_s2_A
  b L_hbcA_62
L_hboB_63:
  cmp x8, x4
  b.eq L_hbpB_63
L_hbcB_63:
  tbz x15, #63, L_hbsB_63
  bl L_hb_full_B
  b L_hbnB_63
L_hbpB_63:
  eor x17, x9, x5
  tst x17, #0x07F00000
  b.ne L_hbcB_63
  bl L_hb_v0i_s2_B
  b L_hbcB_63
L_hboA_63:
  cmp x4, x0
  b.eq L_hbpA_63
L_hbcA_63:
  tbz x11, #63, L_hbsA_63
  bl L_hb_full_A
  b L_hbnA_63
L_hbpA_63:
  eor x17, x5, x1
  tst x17, #0x07F00000
  b.ne L_hbcA_63
  bl L_hb_v0i_s2_A
  b L_hbcA_63

.globl home_ovf_scan_p256
home_ovf_scan_p256:
 sub sp, sp, #128
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 stp x29, x30, [sp, #80]
 ldp x19, x20, [x0, #0]
 ldp x21, x22, [x0, #16]
 ldp x23, x24, [x0, #32]
 ldp x25, x26, [x0, #48]
 mov x27, x19
 cmp x19, x20
 b.hs L_hos_done
.globl L_hos_loop
L_hos_loop:
 ldp x0, x4, [x19, #0]
 ldp x2, x3, [x19, #16]
 add x6, x21, x4, lsl #5
 ldp x8, x9, [x6, #0]
 ldr x10, [x6, #16]
 eor x11, x10, x0
 tst x11, #0x7FF00000
 b.ne L_hos_chain
 sub x12, x10, x0
 add x12, x12, #20
 ubfx x12, x12, #0, #20
 cmp x12, #40
 b.hi L_hos_chain
 ldr x13, [x25]
 cmp x13, x26
 b.hs L_hos_chain
 add x14, x24, x13, lsl #7
 stp x10, x4, [x14, #0]
 stp x8, x9, [x14, #16]
 stp x0, x4, [x14, #32]
 stp x2, x3, [x14, #48]
 add x13, x13, #1
 str x13, [x25]
.globl L_hos_chain
L_hos_chain:
 lsr x5, x4, #3
 add x6, x22, x5, lsl #3
 ldr x7, [x6]
 sub x15, x19, x27
 lsr x15, x15, #5
 str x7, [x23, x15, lsl #3]
 str x19, [x6]
 mov x16, #47
.globl L_hos_cloop
L_hos_cloop:
 cbz x7, L_hos_next
 subs x16, x16, #1
 b.eq L_hos_next
 ldp x10, x12, [x7, #0]
 cmp x12, x4
 b.ne L_hos_cadv
 eor x11, x10, x0
 tst x11, #0x7FF00000
 b.ne L_hos_cadv
 sub x12, x10, x0
 add x12, x12, #20
 ubfx x12, x12, #0, #20
 cmp x12, #40
 b.hi L_hos_cadv
 ldp x8, x9, [x7, #16]
 ldr x13, [x25]
 cmp x13, x26
 b.hs L_hos_cadv
 add x14, x24, x13, lsl #7
 stp x10, x4, [x14, #0]
 stp x8, x9, [x14, #16]
 stp x0, x4, [x14, #32]
 stp x2, x3, [x14, #48]
 add x13, x13, #1
 str x13, [x25]
.globl L_hos_cadv
L_hos_cadv:
 sub x15, x7, x27
 lsr x15, x15, #5
 ldr x7, [x23, x15, lsl #3]
 b L_hos_cloop
.globl L_hos_next
L_hos_next:
 add x19, x19, #32
 cmp x19, x20
 b.lo L_hos_loop
.globl L_hos_done
L_hos_done:
 ldp x29, x30, [sp, #80]
 ldp x27, x28, [sp, #64]
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #128
 ret

.globl tbld_qtoom3_p256
tbld_qtoom3_p256:
 sub sp, sp, #128
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 ldp x8, x9, [x2, #0]
 ldp x10, x11, [x2, #16]
 ldp x16, x17, [x2, #32]
 ldp x18, x19, [x2, #48]
 ldp x7, x12, [x3, #0]
 ldp x13, x14, [x3, #16]
 ldp x20, x21, [x3, #32]
 ldp x22, x23, [x3, #48]
 mov x15, x4
 cbz x1, L_tqt_done
.globl L_tqt_loop
L_tqt_loop:
 st64b x8, [x0]
 add x0, x0, #64
 adds x8, x8, x16
 adcs x9, x9, x17
 adcs x10, x10, x18
 adcs x11, x11, x19
 b.cc L_tqt_u_ok
L_tqt_u_fold:
 adds x8, x8, #1
 sbcs x9, x9, x24
 sbcs x10, x10, xzr
 sbcs x11, x11, x25
 b.cs L_tqt_u_fold
L_tqt_u_ok:
 ldp x4, x5, [x2, #64]
 ldp x6, x26, [x2, #80]
 adds x16, x16, x4
 adcs x17, x17, x5
 adcs x18, x18, x6
 adcs x19, x19, x26
 b.cc L_tqt_us_ok
 adds x16, x16, #1
 sbcs x17, x17, x24
 sbcs x18, x18, xzr
 sbc x19, x19, x25
L_tqt_us_ok:
 adds x7, x7, x20
 adcs x12, x12, x21
 adcs x13, x13, x22
 adc x14, x14, x23
 ldp x4, x5, [x3, #64]
 ldp x6, x26, [x3, #80]
 adds x20, x20, x4
 adcs x21, x21, x5
 adcs x22, x22, x6
 adc x23, x23, x26
 subs x1, x1, #1
 b.ne L_tqt_loop
.globl L_tqt_done
L_tqt_done:
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #128
 ret

.globl tbld_sq_m_p256
tbld_sq_m_p256:
 sub sp, sp, #64
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 ldp x8, x9, [x2, #0]
 ldp x10, x11, [x2, #16]
 ldp x12, x13, [x2, #32]
 ldp x14, x15, [x2, #48]
 ldp x5, x6, [x3, #0]
 ldp x7, x16, [x3, #16]
 orr x17, xzr, #0xFFFFFFFF
 orr x18, xzr, #0xFFFFFFFF00000001
 cbz x1, L_tsm_done
 cbnz x4, L_tsm_16_loop
.globl L_tsm_64_loop
L_tsm_64_loop:
 st64b x8, [x0]
 add x0, x0, #64
 adds x8, x8, x5
 adcs x9, x9, x6
 adcs x10, x10, x7
 adcs x11, x11, x16
 cset x19, cs
 adds x20, x8, #1
 sbcs x21, x9, x17
 sbcs x22, x10, xzr
 sbcs x3, x11, x18
 sbcs xzr, x19, xzr
 csel x8, x20, x8, cs
 csel x9, x21, x9, cs
 csel x10, x22, x10, cs
 csel x11, x3, x11, cs
 subs x1, x1, #1
 b.ne L_tsm_64_loop
 b L_tsm_done
.globl L_tsm_16_loop
L_tsm_16_loop:
 stp x8, x9, [x0], #16
 adds x8, x8, x5
 adc x9, x9, x6
 subs x1, x1, #1
 b.ne L_tsm_16_loop
.globl L_tsm_done
L_tsm_done:
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #64
 ret

.globl tbld_stb_k6_newton_p256
tbld_stb_k6_newton_p256:
 sub sp, sp, #128
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 orr x24, xzr, #0xFFFFFFFF
 orr x25, xzr, #0xFFFFFFFF00000001
 ldp x8, x9, [x2, #0]
 ldp x10, x11, [x2, #16]
 ldp x12, x13, [x4, #0]
 ldp x14, x15, [x4, #16]
 ldp x16, x17, [x3, #0]
 ldp x18, x19, [x3, #16]
 ldp x20, x21, [x5, #0]
 ldp x22, x23, [x5, #16]
 cbz x1, L_tsk_done
.globl L_tsk_loop
L_tsk_loop:
 st64b x8, [x0]
 add x0, x0, #64
 adds x8, x8, x16
 adcs x9, x9, x17
 adcs x10, x10, x18
 adcs x11, x11, x19
 b.cc L_tsk_a_ok
 adds x8, x8, #1
 sbcs x9, x9, x24
 sbcs x10, x10, xzr
 sbc x11, x11, x25
L_tsk_a_ok:
 adds x12, x12, x20
 adcs x13, x13, x21
 adcs x14, x14, x22
 adcs x15, x15, x23
 b.cc L_tsk_b_ok
 adds x12, x12, #1
 sbcs x13, x13, x24
 sbcs x14, x14, xzr
 sbc x15, x15, x25
L_tsk_b_ok:
 subs x1, x1, #1
 b.ne L_tsk_loop
.globl L_tsk_done
L_tsk_done:
 ldp x25, x26, [sp, #48]
 ldp x23, x24, [sp, #32]
 ldp x21, x22, [sp, #16]
 ldp x19, x20, [sp, #0]
 add sp, sp, #128
 ret
