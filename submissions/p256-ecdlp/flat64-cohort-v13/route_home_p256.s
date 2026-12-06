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
  ldr x21, [x7, #0x80]
  mov x25, #32
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_0
L_r1ra_0:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_0
L_r1rb_0:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_1
L_r1ra_1:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_1
L_r1rb_1:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_2
L_r1ra_2:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_2
L_r1rb_2:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_3
L_r1ra_3:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_3
L_r1rb_3:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_4
L_r1ra_4:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_4
L_r1rb_4:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_5
L_r1ra_5:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_5
L_r1rb_5:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_6
L_r1ra_6:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_6
L_r1rb_6:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_7
L_r1ra_7:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_7
L_r1rb_7:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_8
L_r1ra_8:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_8
L_r1rb_8:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_9
L_r1ra_9:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_9
L_r1rb_9:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_10
L_r1ra_10:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_10
L_r1rb_10:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_11
L_r1ra_11:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_11
L_r1rb_11:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_12
L_r1ra_12:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_12
L_r1rb_12:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_13
L_r1ra_13:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_13
L_r1rb_13:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_14
L_r1ra_14:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_14
L_r1rb_14:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_15
L_r1ra_15:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_15
L_r1rb_15:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_16
L_r1ra_16:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_16
L_r1rb_16:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_17
L_r1ra_17:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_17
L_r1rb_17:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_18
L_r1ra_18:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_18
L_r1rb_18:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_19
L_r1ra_19:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_19
L_r1rb_19:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_20
L_r1ra_20:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_20
L_r1rb_20:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_21
L_r1ra_21:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_21
L_r1rb_21:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_22
L_r1ra_22:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_22
L_r1rb_22:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_23
L_r1ra_23:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_23
L_r1rb_23:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_24
L_r1ra_24:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_24
L_r1rb_24:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_25
L_r1ra_25:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_25
L_r1rb_25:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_26
L_r1ra_26:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_26
L_r1rb_26:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_27
L_r1ra_27:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_27
L_r1rb_27:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_28
L_r1ra_28:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_28
L_r1rb_28:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_29
L_r1ra_29:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_29
L_r1rb_29:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_30
L_r1ra_30:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_30
L_r1rb_30:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_31
L_r1ra_31:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_31
L_r1rb_31:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_32
L_r1ra_32:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_32
L_r1rb_32:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_33
L_r1ra_33:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_33
L_r1rb_33:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_34
L_r1ra_34:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_34
L_r1rb_34:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_35
L_r1ra_35:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_35
L_r1rb_35:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_36
L_r1ra_36:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_36
L_r1rb_36:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_37
L_r1ra_37:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_37
L_r1rb_37:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_38
L_r1ra_38:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_38
L_r1rb_38:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_39
L_r1ra_39:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_39
L_r1rb_39:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_40
L_r1ra_40:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_40
L_r1rb_40:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_41
L_r1ra_41:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_41
L_r1rb_41:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_42
L_r1ra_42:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_42
L_r1rb_42:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_43
L_r1ra_43:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_43
L_r1rb_43:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_44
L_r1ra_44:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_44
L_r1rb_44:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_45
L_r1ra_45:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_45
L_r1rb_45:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_46
L_r1ra_46:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_46
L_r1rb_46:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_47
L_r1ra_47:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_47
L_r1rb_47:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_48
L_r1ra_48:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_48
L_r1rb_48:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_49
L_r1ra_49:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_49
L_r1rb_49:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_50
L_r1ra_50:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_50
L_r1rb_50:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_51
L_r1ra_51:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_51
L_r1rb_51:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_52
L_r1ra_52:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_52
L_r1rb_52:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_53
L_r1ra_53:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_53
L_r1rb_53:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_54
L_r1ra_54:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_54
L_r1rb_54:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_55
L_r1ra_55:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_55
L_r1rb_55:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_56
L_r1ra_56:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_56
L_r1rb_56:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_57
L_r1ra_57:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_57
L_r1rb_57:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_58
L_r1ra_58:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_58
L_r1rb_58:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_59
L_r1ra_59:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_59
L_r1rb_59:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_60
L_r1ra_60:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_60
L_r1rb_60:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_61
L_r1ra_61:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_61
L_r1rb_61:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_62
L_r1ra_62:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_62
L_r1rb_62:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
  ld64b x8, [x23]
  lsr x4, x9, #28
  bfi x9, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fa_63
L_r1ra_63:
  stp x8, x9, [x6, #0]
  stp x10, x11, [x6, #16]
  lsr x4, x13, #28
  bfi x13, x21, #28, #36
  add x5, x20, x4, lsl #3
  ldadd x25, x6, [x5]
  tbnz x6, #12, L_r1fb_63
L_r1rb_63:
  stp x12, x13, [x6, #0]
  stp x14, x15, [x6, #16]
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
  bic x2, x6, #0x1FFF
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
  bic x2, x6, #0x1FFF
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
  ldr x7, [x1, #0x80]
  mov x26, #0
  orr x27, xzr, #0x0FFFFFFF
  movz x23, #0x0380, lsl #48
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
  mov x0, x26
  ldp x29, x30, [sp, #80]
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #112
  ret
L_hboA_0:
  bl L_hb_probe_A
  b L_hbnA_0
L_hboB_0:
  bl L_hb_probe_B
  b L_hbnB_0
L_hboA_1:
  bl L_hb_probe_A
  b L_hbnA_1
L_hboB_1:
  bl L_hb_probe_B
  b L_hbnB_1
L_hboA_2:
  bl L_hb_probe_A
  b L_hbnA_2
L_hboB_2:
  bl L_hb_probe_B
  b L_hbnB_2
L_hboA_3:
  bl L_hb_probe_A
  b L_hbnA_3
L_hboB_3:
  bl L_hb_probe_B
  b L_hbnB_3
L_hboA_4:
  bl L_hb_probe_A
  b L_hbnA_4
L_hboB_4:
  bl L_hb_probe_B
  b L_hbnB_4
L_hboA_5:
  bl L_hb_probe_A
  b L_hbnA_5
L_hboB_5:
  bl L_hb_probe_B
  b L_hbnB_5
L_hboA_6:
  bl L_hb_probe_A
  b L_hbnA_6
L_hboB_6:
  bl L_hb_probe_B
  b L_hbnB_6
L_hboA_7:
  bl L_hb_probe_A
  b L_hbnA_7
L_hboB_7:
  bl L_hb_probe_B
  b L_hbnB_7
L_hboA_8:
  bl L_hb_probe_A
  b L_hbnA_8
L_hboB_8:
  bl L_hb_probe_B
  b L_hbnB_8
L_hboA_9:
  bl L_hb_probe_A
  b L_hbnA_9
L_hboB_9:
  bl L_hb_probe_B
  b L_hbnB_9
L_hboA_10:
  bl L_hb_probe_A
  b L_hbnA_10
L_hboB_10:
  bl L_hb_probe_B
  b L_hbnB_10
L_hboA_11:
  bl L_hb_probe_A
  b L_hbnA_11
L_hboB_11:
  bl L_hb_probe_B
  b L_hbnB_11
L_hboA_12:
  bl L_hb_probe_A
  b L_hbnA_12
L_hboB_12:
  bl L_hb_probe_B
  b L_hbnB_12
L_hboA_13:
  bl L_hb_probe_A
  b L_hbnA_13
L_hboB_13:
  bl L_hb_probe_B
  b L_hbnB_13
L_hboA_14:
  bl L_hb_probe_A
  b L_hbnA_14
L_hboB_14:
  bl L_hb_probe_B
  b L_hbnB_14
L_hboA_15:
  bl L_hb_probe_A
  b L_hbnA_15
L_hboB_15:
  bl L_hb_probe_B
  b L_hbnB_15
L_hboA_16:
  bl L_hb_probe_A
  b L_hbnA_16
L_hboB_16:
  bl L_hb_probe_B
  b L_hbnB_16
L_hboA_17:
  bl L_hb_probe_A
  b L_hbnA_17
L_hboB_17:
  bl L_hb_probe_B
  b L_hbnB_17
L_hboA_18:
  bl L_hb_probe_A
  b L_hbnA_18
L_hboB_18:
  bl L_hb_probe_B
  b L_hbnB_18
L_hboA_19:
  bl L_hb_probe_A
  b L_hbnA_19
L_hboB_19:
  bl L_hb_probe_B
  b L_hbnB_19
L_hboA_20:
  bl L_hb_probe_A
  b L_hbnA_20
L_hboB_20:
  bl L_hb_probe_B
  b L_hbnB_20
L_hboA_21:
  bl L_hb_probe_A
  b L_hbnA_21
L_hboB_21:
  bl L_hb_probe_B
  b L_hbnB_21
L_hboA_22:
  bl L_hb_probe_A
  b L_hbnA_22
L_hboB_22:
  bl L_hb_probe_B
  b L_hbnB_22
L_hboA_23:
  bl L_hb_probe_A
  b L_hbnA_23
L_hboB_23:
  bl L_hb_probe_B
  b L_hbnB_23
L_hboA_24:
  bl L_hb_probe_A
  b L_hbnA_24
L_hboB_24:
  bl L_hb_probe_B
  b L_hbnB_24
L_hboA_25:
  bl L_hb_probe_A
  b L_hbnA_25
L_hboB_25:
  bl L_hb_probe_B
  b L_hbnB_25
L_hboA_26:
  bl L_hb_probe_A
  b L_hbnA_26
L_hboB_26:
  bl L_hb_probe_B
  b L_hbnB_26
L_hboA_27:
  bl L_hb_probe_A
  b L_hbnA_27
L_hboB_27:
  bl L_hb_probe_B
  b L_hbnB_27
L_hboA_28:
  bl L_hb_probe_A
  b L_hbnA_28
L_hboB_28:
  bl L_hb_probe_B
  b L_hbnB_28
L_hboA_29:
  bl L_hb_probe_A
  b L_hbnA_29
L_hboB_29:
  bl L_hb_probe_B
  b L_hbnB_29
L_hboA_30:
  bl L_hb_probe_A
  b L_hbnA_30
L_hboB_30:
  bl L_hb_probe_B
  b L_hbnB_30
L_hboA_31:
  bl L_hb_probe_A
  b L_hbnA_31
L_hboB_31:
  bl L_hb_probe_B
  b L_hbnB_31
L_hboA_32:
  bl L_hb_probe_A
  b L_hbnA_32
L_hboB_32:
  bl L_hb_probe_B
  b L_hbnB_32
L_hboA_33:
  bl L_hb_probe_A
  b L_hbnA_33
L_hboB_33:
  bl L_hb_probe_B
  b L_hbnB_33
L_hboA_34:
  bl L_hb_probe_A
  b L_hbnA_34
L_hboB_34:
  bl L_hb_probe_B
  b L_hbnB_34
L_hboA_35:
  bl L_hb_probe_A
  b L_hbnA_35
L_hboB_35:
  bl L_hb_probe_B
  b L_hbnB_35
L_hboA_36:
  bl L_hb_probe_A
  b L_hbnA_36
L_hboB_36:
  bl L_hb_probe_B
  b L_hbnB_36
L_hboA_37:
  bl L_hb_probe_A
  b L_hbnA_37
L_hboB_37:
  bl L_hb_probe_B
  b L_hbnB_37
L_hboA_38:
  bl L_hb_probe_A
  b L_hbnA_38
L_hboB_38:
  bl L_hb_probe_B
  b L_hbnB_38
L_hboA_39:
  bl L_hb_probe_A
  b L_hbnA_39
L_hboB_39:
  bl L_hb_probe_B
  b L_hbnB_39
L_hboA_40:
  bl L_hb_probe_A
  b L_hbnA_40
L_hboB_40:
  bl L_hb_probe_B
  b L_hbnB_40
L_hboA_41:
  bl L_hb_probe_A
  b L_hbnA_41
L_hboB_41:
  bl L_hb_probe_B
  b L_hbnB_41
L_hboA_42:
  bl L_hb_probe_A
  b L_hbnA_42
L_hboB_42:
  bl L_hb_probe_B
  b L_hbnB_42
L_hboA_43:
  bl L_hb_probe_A
  b L_hbnA_43
L_hboB_43:
  bl L_hb_probe_B
  b L_hbnB_43
L_hboA_44:
  bl L_hb_probe_A
  b L_hbnA_44
L_hboB_44:
  bl L_hb_probe_B
  b L_hbnB_44
L_hboA_45:
  bl L_hb_probe_A
  b L_hbnA_45
L_hboB_45:
  bl L_hb_probe_B
  b L_hbnB_45
L_hboA_46:
  bl L_hb_probe_A
  b L_hbnA_46
L_hboB_46:
  bl L_hb_probe_B
  b L_hbnB_46
L_hboA_47:
  bl L_hb_probe_A
  b L_hbnA_47
L_hboB_47:
  bl L_hb_probe_B
  b L_hbnB_47
L_hboA_48:
  bl L_hb_probe_A
  b L_hbnA_48
L_hboB_48:
  bl L_hb_probe_B
  b L_hbnB_48
L_hboA_49:
  bl L_hb_probe_A
  b L_hbnA_49
L_hboB_49:
  bl L_hb_probe_B
  b L_hbnB_49
L_hboA_50:
  bl L_hb_probe_A
  b L_hbnA_50
L_hboB_50:
  bl L_hb_probe_B
  b L_hbnB_50
L_hboA_51:
  bl L_hb_probe_A
  b L_hbnA_51
L_hboB_51:
  bl L_hb_probe_B
  b L_hbnB_51
L_hboA_52:
  bl L_hb_probe_A
  b L_hbnA_52
L_hboB_52:
  bl L_hb_probe_B
  b L_hbnB_52
L_hboA_53:
  bl L_hb_probe_A
  b L_hbnA_53
L_hboB_53:
  bl L_hb_probe_B
  b L_hbnB_53
L_hboA_54:
  bl L_hb_probe_A
  b L_hbnA_54
L_hboB_54:
  bl L_hb_probe_B
  b L_hbnB_54
L_hboA_55:
  bl L_hb_probe_A
  b L_hbnA_55
L_hboB_55:
  bl L_hb_probe_B
  b L_hbnB_55
L_hboA_56:
  bl L_hb_probe_A
  b L_hbnA_56
L_hboB_56:
  bl L_hb_probe_B
  b L_hbnB_56
L_hboA_57:
  bl L_hb_probe_A
  b L_hbnA_57
L_hboB_57:
  bl L_hb_probe_B
  b L_hbnB_57
L_hboA_58:
  bl L_hb_probe_A
  b L_hbnA_58
L_hboB_58:
  bl L_hb_probe_B
  b L_hbnB_58
L_hboA_59:
  bl L_hb_probe_A
  b L_hbnA_59
L_hboB_59:
  bl L_hb_probe_B
  b L_hbnB_59
L_hboA_60:
  bl L_hb_probe_A
  b L_hbnA_60
L_hboB_60:
  bl L_hb_probe_B
  b L_hbnB_60
L_hboA_61:
  bl L_hb_probe_A
  b L_hbnA_61
L_hboB_61:
  bl L_hb_probe_B
  b L_hbnB_61
L_hboA_62:
  bl L_hb_probe_A
  b L_hbnA_62
L_hboB_62:
  bl L_hb_probe_B
  b L_hbnB_62
L_hboA_63:
  bl L_hb_probe_A
  b L_hbnA_63
L_hboB_63:
  bl L_hb_probe_B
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
  str x16, [sp, #96]
  eor x16, x5, x9
  ubfx x16, x16, #18, #10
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
  str x16, [sp, #96]
  eor x16, x1, x9
  ubfx x16, x16, #18, #10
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
  str x16, [sp, #96]
  eor x16, x5, x13
  ubfx x16, x16, #18, #10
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
  str x16, [sp, #96]
  eor x16, x1, x13
  ubfx x16, x16, #18, #10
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
    movz x23, #0x0380, lsl #48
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
