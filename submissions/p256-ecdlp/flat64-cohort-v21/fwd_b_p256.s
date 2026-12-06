.text
.p2align 2
.globl L_fp_u12
L_fp_u12:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_12
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_12:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_12
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_12:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u13
L_fp_u13:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_13
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_13:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_13
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_13:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u14
L_fp_u14:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_14
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_14:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_14
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_14:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u15
L_fp_u15:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_15
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_15:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_15
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_15:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u16
L_fp_u16:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_16
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_16:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_16
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_16:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u17
L_fp_u17:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_17
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_17:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_17
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_17:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u18
L_fp_u18:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_18
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_18:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_18
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_18:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u19
L_fp_u19:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_19
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_19:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_19
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_19:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u20
L_fp_u20:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_20
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_20:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_20
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_20:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u21
L_fp_u21:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_21
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_21:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_21
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_21:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u22
L_fp_u22:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_22
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_22:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_22
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_22:
  add x23, x23, #64
  st64b x4, [x23]
.globl L_fp_u23
L_fp_u23:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, xzr, xzr
  add x15, x9, x25
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x10, x26
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x11, x27
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x12, x28
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x13, x29
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  adc x8, x8, xzr
  add x15, x14, x8, lsl #6
  ld64b x0, [x15]
  adds x16, x16, x0
  adcs x17, x17, x1
  adcs x20, x20, x2
  adcs x21, x21, x3
  b.cc L_fp_efold_ok_23
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_23:
  stp x16, x17, [x23, #32]
  stp x20, x21, [x23, #48]
  ld64b x0, [x23]
  mul x4, x0, x16
  umulh x5, x0, x16
  umulh x6, x1, x16
  umulh x7, x2, x16
  umulh x8, x3, x16
  mul x12, x1, x16
  adds x5, x5, x12
  mul x12, x2, x16
  adcs x6, x6, x12
  mul x12, x3, x16
  adcs x7, x7, x12
  mul x12, x3, x17
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x17
  adds x5, x5, x12
  mul x12, x1, x17
  adcs x6, x6, x12
  mul x12, x2, x17
  adcs x7, x7, x12
  umulh x12, x2, x17
  adcs x8, x8, x12
  umulh x12, x3, x17
  adc x9, x9, x12
  umulh x12, x0, x17
  adds x6, x6, x12
  umulh x12, x1, x17
  adcs x7, x7, x12
  mul x12, x2, x20
  adcs x8, x8, x12
  mul x12, x3, x20
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x20
  adds x6, x6, x12
  mul x12, x1, x20
  adcs x7, x7, x12
  umulh x12, x1, x20
  adcs x8, x8, x12
  umulh x12, x2, x20
  adcs x9, x9, x12
  umulh x12, x3, x20
  adc x10, x10, x12
  umulh x12, x0, x20
  adds x7, x7, x12
  mul x12, x1, x21
  adcs x8, x8, x12
  mul x12, x2, x21
  adcs x9, x9, x12
  mul x12, x3, x21
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x21
  adds x7, x7, x12
  umulh x12, x0, x21
  adcs x8, x8, x12
  umulh x12, x1, x21
  adcs x9, x9, x12
  umulh x12, x2, x21
  adcs x10, x10, x12
  umulh x12, x3, x21
  adc x11, x11, x12
  subs x14, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x14
  extr x15, x7, x6, #32
  lsr x14, x7, #32
  adcs x2, x2, x15
  adcs x3, x3, x14
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x15
  sbc x13, x13, x14
  adds x4, x2, x8
  adcs x5, x3, x9
  adcs x6, x12, x10
  adcs x7, x13, x11
  b.cc L_fp_mm_done_23
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_23:
  add x23, x23, #64
  st64b x4, [x23]
  ldr x14, [sp, #32]
  cmp x19, x14
  b.lo L_fp_u0
L_fp_y_next:
  ldr x14, [sp, #72]
  subs x14, x14, #1
  str x14, [sp, #72]
  b.ne L_fp_y_loop
L_fp_done:
  ldr x14, [sp, #64]
  stp x4, x5, [x14, #0]
  stp x6, x7, [x14, #16]
  ldp x29, x30, [sp, #160]
  ldp x27, x28, [sp, #144]
  ldp x25, x26, [sp, #128]
  ldp x23, x24, [sp, #112]
  ldp x21, x22, [sp, #96]
  ldp x19, x20, [sp, #80]
  add sp, sp, #176
  ret
