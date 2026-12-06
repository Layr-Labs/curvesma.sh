.text
.p2align 2
.globl relay1_block_p256
relay1_block_p256:
  stp x19, x20, [sp, #-80]!
  stp x21, x23, [sp, #16]
  stp x25, x30, [sp, #32]
  mov x19, x0
  ldr x7, [x19, #0]
  ldr x20, [x19, #24]
  add x23, x7, #0xC0
  mov x25, #32
  mov x21, #2
L_r1_half:
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_0
L_r1ra_0:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_0
L_r1rb_0:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_1
L_r1ra_1:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_1
L_r1rb_1:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_2
L_r1ra_2:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_2
L_r1rb_2:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_3
L_r1ra_3:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_3
L_r1rb_3:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_4
L_r1ra_4:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_4
L_r1rb_4:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_5
L_r1ra_5:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_5
L_r1rb_5:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_6
L_r1ra_6:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_6
L_r1rb_6:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_7
L_r1ra_7:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_7
L_r1rb_7:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_8
L_r1ra_8:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_8
L_r1rb_8:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_9
L_r1ra_9:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_9
L_r1rb_9:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_10
L_r1ra_10:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_10
L_r1rb_10:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_11
L_r1ra_11:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_11
L_r1rb_11:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_12
L_r1ra_12:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_12
L_r1rb_12:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_13
L_r1ra_13:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_13
L_r1rb_13:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_14
L_r1ra_14:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_14
L_r1rb_14:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_15
L_r1ra_15:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_15
L_r1rb_15:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_16
L_r1ra_16:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_16
L_r1rb_16:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_17
L_r1ra_17:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_17
L_r1rb_17:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_18
L_r1ra_18:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_18
L_r1rb_18:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_19
L_r1ra_19:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_19
L_r1rb_19:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_20
L_r1ra_20:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_20
L_r1rb_20:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_21
L_r1ra_21:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_21
L_r1rb_21:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_22
L_r1ra_22:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_22
L_r1rb_22:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_23
L_r1ra_23:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_23
L_r1rb_23:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_24
L_r1ra_24:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_24
L_r1rb_24:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_25
L_r1ra_25:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_25
L_r1rb_25:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_26
L_r1ra_26:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_26
L_r1rb_26:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_27
L_r1ra_27:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_27
L_r1rb_27:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_28
L_r1ra_28:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_28
L_r1rb_28:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_29
L_r1ra_29:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_29
L_r1rb_29:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_30
L_r1ra_30:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_30
L_r1rb_30:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_31
L_r1ra_31:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_31
L_r1rb_31:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_32
L_r1ra_32:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_32
L_r1rb_32:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_33
L_r1ra_33:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_33
L_r1rb_33:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_34
L_r1ra_34:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_34
L_r1rb_34:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_35
L_r1ra_35:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_35
L_r1rb_35:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_36
L_r1ra_36:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_36
L_r1rb_36:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_37
L_r1ra_37:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_37
L_r1rb_37:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_38
L_r1ra_38:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_38
L_r1rb_38:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_39
L_r1ra_39:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_39
L_r1rb_39:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_40
L_r1ra_40:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_40
L_r1rb_40:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_41
L_r1ra_41:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_41
L_r1rb_41:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_42
L_r1ra_42:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_42
L_r1rb_42:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_43
L_r1ra_43:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_43
L_r1rb_43:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_44
L_r1ra_44:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_44
L_r1rb_44:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_45
L_r1ra_45:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_45
L_r1rb_45:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_46
L_r1ra_46:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_46
L_r1rb_46:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_47
L_r1ra_47:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_47
L_r1rb_47:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_48
L_r1ra_48:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_48
L_r1rb_48:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_49
L_r1ra_49:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_49
L_r1rb_49:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_50
L_r1ra_50:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_50
L_r1rb_50:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_51
L_r1ra_51:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_51
L_r1rb_51:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_52
L_r1ra_52:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_52
L_r1rb_52:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_53
L_r1ra_53:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_53
L_r1rb_53:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_54
L_r1ra_54:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_54
L_r1rb_54:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_55
L_r1ra_55:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_55
L_r1rb_55:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_56
L_r1ra_56:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_56
L_r1rb_56:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_57
L_r1ra_57:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_57
L_r1rb_57:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_58
L_r1ra_58:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_58
L_r1rb_58:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_59
L_r1ra_59:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_59
L_r1rb_59:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_60
L_r1ra_60:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_60
L_r1rb_60:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_61
L_r1ra_61:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_61
L_r1rb_61:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_62
L_r1ra_62:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_62
L_r1rb_62:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fa_63
L_r1ra_63:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #13, L_r1fb_63
L_r1rb_63:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  subs x21, x21, #1
  b.ne L_r1_half
L_r1_done:
  ldp x25, x30, [sp, #32]
  ldp x21, x23, [sp, #16]
  ldp x19, x20, [sp], #80
  ret
L_r1fa_0:
  bl L_r1_flA_c
  b L_r1ra_0
L_r1fb_0:
  bl L_r1_flB_c
  b L_r1rb_0
L_r1fa_1:
  bl L_r1_flA_c
  b L_r1ra_1
L_r1fb_1:
  bl L_r1_flB_c
  b L_r1rb_1
L_r1fa_2:
  bl L_r1_flA_c
  b L_r1ra_2
L_r1fb_2:
  bl L_r1_flB_c
  b L_r1rb_2
L_r1fa_3:
  bl L_r1_flA_c
  b L_r1ra_3
L_r1fb_3:
  bl L_r1_flB_c
  b L_r1rb_3
L_r1fa_4:
  bl L_r1_flA_c
  b L_r1ra_4
L_r1fb_4:
  bl L_r1_flB_c
  b L_r1rb_4
L_r1fa_5:
  bl L_r1_flA_c
  b L_r1ra_5
L_r1fb_5:
  bl L_r1_flB_c
  b L_r1rb_5
L_r1fa_6:
  bl L_r1_flA_c
  b L_r1ra_6
L_r1fb_6:
  bl L_r1_flB_c
  b L_r1rb_6
L_r1fa_7:
  bl L_r1_flA_c
  b L_r1ra_7
L_r1fb_7:
  bl L_r1_flB_c
  b L_r1rb_7
L_r1fa_8:
  bl L_r1_flA_c
  b L_r1ra_8
L_r1fb_8:
  bl L_r1_flB_c
  b L_r1rb_8
L_r1fa_9:
  bl L_r1_flA_c
  b L_r1ra_9
L_r1fb_9:
  bl L_r1_flB_c
  b L_r1rb_9
L_r1fa_10:
  bl L_r1_flA_c
  b L_r1ra_10
L_r1fb_10:
  bl L_r1_flB_c
  b L_r1rb_10
L_r1fa_11:
  bl L_r1_flA_c
  b L_r1ra_11
L_r1fb_11:
  bl L_r1_flB_c
  b L_r1rb_11
L_r1fa_12:
  bl L_r1_flA_c
  b L_r1ra_12
L_r1fb_12:
  bl L_r1_flB_c
  b L_r1rb_12
L_r1fa_13:
  bl L_r1_flA_c
  b L_r1ra_13
L_r1fb_13:
  bl L_r1_flB_c
  b L_r1rb_13
L_r1fa_14:
  bl L_r1_flA_c
  b L_r1ra_14
L_r1fb_14:
  bl L_r1_flB_c
  b L_r1rb_14
L_r1fa_15:
  bl L_r1_flA_c
  b L_r1ra_15
L_r1fb_15:
  bl L_r1_flB_c
  b L_r1rb_15
L_r1fa_16:
  bl L_r1_flA_c
  b L_r1ra_16
L_r1fb_16:
  bl L_r1_flB_c
  b L_r1rb_16
L_r1fa_17:
  bl L_r1_flA_c
  b L_r1ra_17
L_r1fb_17:
  bl L_r1_flB_c
  b L_r1rb_17
L_r1fa_18:
  bl L_r1_flA_c
  b L_r1ra_18
L_r1fb_18:
  bl L_r1_flB_c
  b L_r1rb_18
L_r1fa_19:
  bl L_r1_flA_c
  b L_r1ra_19
L_r1fb_19:
  bl L_r1_flB_c
  b L_r1rb_19
L_r1fa_20:
  bl L_r1_flA_c
  b L_r1ra_20
L_r1fb_20:
  bl L_r1_flB_c
  b L_r1rb_20
L_r1fa_21:
  bl L_r1_flA_c
  b L_r1ra_21
L_r1fb_21:
  bl L_r1_flB_c
  b L_r1rb_21
L_r1fa_22:
  bl L_r1_flA_c
  b L_r1ra_22
L_r1fb_22:
  bl L_r1_flB_c
  b L_r1rb_22
L_r1fa_23:
  bl L_r1_flA_c
  b L_r1ra_23
L_r1fb_23:
  bl L_r1_flB_c
  b L_r1rb_23
L_r1fa_24:
  bl L_r1_flA_c
  b L_r1ra_24
L_r1fb_24:
  bl L_r1_flB_c
  b L_r1rb_24
L_r1fa_25:
  bl L_r1_flA_c
  b L_r1ra_25
L_r1fb_25:
  bl L_r1_flB_c
  b L_r1rb_25
L_r1fa_26:
  bl L_r1_flA_c
  b L_r1ra_26
L_r1fb_26:
  bl L_r1_flB_c
  b L_r1rb_26
L_r1fa_27:
  bl L_r1_flA_c
  b L_r1ra_27
L_r1fb_27:
  bl L_r1_flB_c
  b L_r1rb_27
L_r1fa_28:
  bl L_r1_flA_c
  b L_r1ra_28
L_r1fb_28:
  bl L_r1_flB_c
  b L_r1rb_28
L_r1fa_29:
  bl L_r1_flA_c
  b L_r1ra_29
L_r1fb_29:
  bl L_r1_flB_c
  b L_r1rb_29
L_r1fa_30:
  bl L_r1_flA_c
  b L_r1ra_30
L_r1fb_30:
  bl L_r1_flB_c
  b L_r1rb_30
L_r1fa_31:
  bl L_r1_flA_c
  b L_r1ra_31
L_r1fb_31:
  bl L_r1_flB_c
  b L_r1rb_31
L_r1fa_32:
  bl L_r1_flA_c
  b L_r1ra_32
L_r1fb_32:
  bl L_r1_flB_c
  b L_r1rb_32
L_r1fa_33:
  bl L_r1_flA_c
  b L_r1ra_33
L_r1fb_33:
  bl L_r1_flB_c
  b L_r1rb_33
L_r1fa_34:
  bl L_r1_flA_c
  b L_r1ra_34
L_r1fb_34:
  bl L_r1_flB_c
  b L_r1rb_34
L_r1fa_35:
  bl L_r1_flA_c
  b L_r1ra_35
L_r1fb_35:
  bl L_r1_flB_c
  b L_r1rb_35
L_r1fa_36:
  bl L_r1_flA_c
  b L_r1ra_36
L_r1fb_36:
  bl L_r1_flB_c
  b L_r1rb_36
L_r1fa_37:
  bl L_r1_flA_c
  b L_r1ra_37
L_r1fb_37:
  bl L_r1_flB_c
  b L_r1rb_37
L_r1fa_38:
  bl L_r1_flA_c
  b L_r1ra_38
L_r1fb_38:
  bl L_r1_flB_c
  b L_r1rb_38
L_r1fa_39:
  bl L_r1_flA_c
  b L_r1ra_39
L_r1fb_39:
  bl L_r1_flB_c
  b L_r1rb_39
L_r1fa_40:
  bl L_r1_flA_c
  b L_r1ra_40
L_r1fb_40:
  bl L_r1_flB_c
  b L_r1rb_40
L_r1fa_41:
  bl L_r1_flA_c
  b L_r1ra_41
L_r1fb_41:
  bl L_r1_flB_c
  b L_r1rb_41
L_r1fa_42:
  bl L_r1_flA_c
  b L_r1ra_42
L_r1fb_42:
  bl L_r1_flB_c
  b L_r1rb_42
L_r1fa_43:
  bl L_r1_flA_c
  b L_r1ra_43
L_r1fb_43:
  bl L_r1_flB_c
  b L_r1rb_43
L_r1fa_44:
  bl L_r1_flA_c
  b L_r1ra_44
L_r1fb_44:
  bl L_r1_flB_c
  b L_r1rb_44
L_r1fa_45:
  bl L_r1_flA_c
  b L_r1ra_45
L_r1fb_45:
  bl L_r1_flB_c
  b L_r1rb_45
L_r1fa_46:
  bl L_r1_flA_c
  b L_r1ra_46
L_r1fb_46:
  bl L_r1_flB_c
  b L_r1rb_46
L_r1fa_47:
  bl L_r1_flA_c
  b L_r1ra_47
L_r1fb_47:
  bl L_r1_flB_c
  b L_r1rb_47
L_r1fa_48:
  bl L_r1_flA_c
  b L_r1ra_48
L_r1fb_48:
  bl L_r1_flB_c
  b L_r1rb_48
L_r1fa_49:
  bl L_r1_flA_c
  b L_r1ra_49
L_r1fb_49:
  bl L_r1_flB_c
  b L_r1rb_49
L_r1fa_50:
  bl L_r1_flA_c
  b L_r1ra_50
L_r1fb_50:
  bl L_r1_flB_c
  b L_r1rb_50
L_r1fa_51:
  bl L_r1_flA_c
  b L_r1ra_51
L_r1fb_51:
  bl L_r1_flB_c
  b L_r1rb_51
L_r1fa_52:
  bl L_r1_flA_c
  b L_r1ra_52
L_r1fb_52:
  bl L_r1_flB_c
  b L_r1rb_52
L_r1fa_53:
  bl L_r1_flA_c
  b L_r1ra_53
L_r1fb_53:
  bl L_r1_flB_c
  b L_r1rb_53
L_r1fa_54:
  bl L_r1_flA_c
  b L_r1ra_54
L_r1fb_54:
  bl L_r1_flB_c
  b L_r1rb_54
L_r1fa_55:
  bl L_r1_flA_c
  b L_r1ra_55
L_r1fb_55:
  bl L_r1_flB_c
  b L_r1rb_55
L_r1fa_56:
  bl L_r1_flA_c
  b L_r1ra_56
L_r1fb_56:
  bl L_r1_flB_c
  b L_r1rb_56
L_r1fa_57:
  bl L_r1_flA_c
  b L_r1ra_57
L_r1fb_57:
  bl L_r1_flB_c
  b L_r1rb_57
L_r1fa_58:
  bl L_r1_flA_c
  b L_r1ra_58
L_r1fb_58:
  bl L_r1_flB_c
  b L_r1rb_58
L_r1fa_59:
  bl L_r1_flA_c
  b L_r1ra_59
L_r1fb_59:
  bl L_r1_flB_c
  b L_r1rb_59
L_r1fa_60:
  bl L_r1_flA_c
  b L_r1ra_60
L_r1fb_60:
  bl L_r1_flB_c
  b L_r1rb_60
L_r1fa_61:
  bl L_r1_flA_c
  b L_r1ra_61
L_r1fb_61:
  bl L_r1_flB_c
  b L_r1rb_61
L_r1fa_62:
  bl L_r1_flA_c
  b L_r1ra_62
L_r1fb_62:
  bl L_r1_flB_c
  b L_r1rb_62
L_r1fa_63:
  bl L_r1_flA_c
  b L_r1ra_63
L_r1fb_63:
  bl L_r1_flB_c
  b L_r1rb_63
L_r1_flA_c:
  stp x8, x9, [sp, #48]
  stp x10, x11, [sp, #64]
  stp x12, x13, [sp, #-32]!
  stp x14, x15, [sp, #16]
  bic x2, x6, #0x3FFF
  add x7, x2, #32
  str x7, [x5]
  mov x1, x4
  mov x0, x19
  stp x2, x30, [sp, #-16]!
  bl tx_row_sched_p256
  ldp x6, x30, [sp], #16
  ldp x14, x15, [sp, #16]
  ldp x12, x13, [sp], #32
  ldp x10, x11, [sp, #64]
  ldp x8, x9, [sp, #48]
  ret
L_r1_flB_c:
  stp x12, x13, [sp, #48]
  stp x14, x15, [sp, #64]
  bic x2, x6, #0x3FFF
  add x7, x2, #32
  str x7, [x5]
  mov x1, x4
  mov x0, x19
  stp x2, x30, [sp, #-16]!
  bl tx_row_sched_p256
  ldp x6, x30, [sp], #16
  ldp x14, x15, [sp, #64]
  ldp x12, x13, [sp, #48]
  ret
.globl drain_tx_var_p256
drain_tx_var_p256:
    ldr x4, [x2]
    and x5, x4, #0x3FFF
    bic x6, x4, #0x3FFF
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
    tbnz x6, #13, L_dr1_flA
L_dr1_retA:
    stp x8, x9, [x6, #0]
    stp x10, x11, [x6, #16]
    subs x24, x24, #1
    b.eq L_dr1_done
    lsr x4, x13, #28
    add x5, x20, x4, lsl #3
    ldadd x25, x6, [x5]
    tbnz x6, #13, L_dr1_flB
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
    bic x2, x6, #0x3FFF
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
    bic x2, x6, #0x3FFF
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
.globl block_tx_256_p256
block_tx_256_p256:
  str x1, [x0, #0x00]
  add x3, x0, #0x40
  mov x4, #2
L_btx_half:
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
  b.ne L_btx_half
L_btx_done:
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
    bl block_tx_256_p256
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
    bl block_tx_256_p256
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
