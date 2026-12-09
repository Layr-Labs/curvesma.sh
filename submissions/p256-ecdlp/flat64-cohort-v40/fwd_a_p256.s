.text
.p2align 2
.globl fwd_pair_p256
fwd_pair_p256:
  sub sp, sp, #256
  stp x19, x20, [sp, #112]
  stp x21, x22, [sp, #128]
  stp x23, x24, [sp, #144]
  stp x25, x26, [sp, #160]
  stp x27, x28, [sp, #176]
  stp x29, x30, [sp, #192]
  stp x3, x5, [sp, #96]
  mov x19, x0
  mov x18, x5
  mov x6, #12
  sub x7, x6, x4, lsr #1
  stp xzr, x7, [sp, #64]
  mov x29, x2
  ldp x0, x1, [x3, #0]
  ldp x2, x3, [x3, #16]
  stp x0, x1, [x29, #0]
  stp x2, x3, [x29, #16]
  orr x28, xzr, #0xFFFFFFFF
  orr x30, xzr, #0xFFFFFFFF00000001
  cbnz x7, L_fp_tail_init
.globl L_fp_y_loop
L_fp_y_loop:
  add x15, x19, #128
  ld64b x0, [x15]
  add x6, x19, #192
  st64b x0, [sp]
  add x19, x19, #576
.globl L_fp_u0
L_fp_u0:
  ld64b x20, [x0]
  ld64b x8, [x1]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, xzr, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, xzr, xzr
  ld64b x8, [x2]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x3]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x4]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x5]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  add x7, x6, x16, lsl #6
  ld64b x8, [x7]
  adds x20, x20, x12
  adcs x21, x21, x13
  adcs x22, x22, x14
  adcs x23, x23, x15
  b.cc L_fp_efA_ok_0
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_efA_ok_0:
  add x7, x6, x17, lsl #6
  ld64b x8, [x7]
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  b.cc L_fp_efB_ok_0
  adds x24, x24, #1
  sbcs x25, x25, x28
  sbcs x26, x26, xzr
  sbc x27, x27, x30
L_fp_efB_ok_0:
  stp x20, x21, [x29, #32]
  stp x22, x23, [x29, #48]
  ld64b x0, [x29]
  mul x4, x0, x20
  umulh x5, x0, x20
  umulh x6, x1, x20
  umulh x7, x2, x20
  umulh x8, x3, x20
  mul x12, x1, x20
  adds x5, x5, x12
  mul x12, x2, x20
  adcs x6, x6, x12
  mul x12, x3, x20
  adcs x7, x7, x12
  mul x12, x3, x21
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x21
  adds x5, x5, x12
  mul x12, x1, x21
  adcs x6, x6, x12
  mul x12, x2, x21
  adcs x7, x7, x12
  umulh x12, x2, x21
  adcs x8, x8, x12
  umulh x12, x3, x21
  adc x9, x9, x12
  umulh x12, x0, x21
  adds x6, x6, x12
  umulh x12, x1, x21
  adcs x7, x7, x12
  mul x12, x2, x22
  adcs x8, x8, x12
  mul x12, x3, x22
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x22
  adds x6, x6, x12
  mul x12, x1, x22
  adcs x7, x7, x12
  umulh x12, x1, x22
  adcs x8, x8, x12
  umulh x12, x2, x22
  adcs x9, x9, x12
  umulh x12, x3, x22
  adc x10, x10, x12
  umulh x12, x0, x22
  adds x7, x7, x12
  mul x12, x1, x23
  adcs x8, x8, x12
  mul x12, x2, x23
  adcs x9, x9, x12
  mul x12, x3, x23
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x23
  adds x7, x7, x12
  umulh x12, x0, x23
  adcs x8, x8, x12
  umulh x12, x1, x23
  adcs x9, x9, x12
  umulh x12, x2, x23
  adcs x10, x10, x12
  umulh x12, x3, x23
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
  adds x20, x2, x8
  adcs x21, x3, x9
  adcs x22, x12, x10
  adcs x23, x13, x11
  b.cc L_fp_mmA_done_0
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_mmA_done_0:
  add x29, x29, #64
  st64b x20, [x29]
  mul x4, x20, x24
  umulh x5, x20, x24
  umulh x6, x21, x24
  umulh x7, x22, x24
  umulh x8, x23, x24
  mul x12, x21, x24
  adds x5, x5, x12
  mul x12, x22, x24
  adcs x6, x6, x12
  mul x12, x23, x24
  adcs x7, x7, x12
  mul x12, x23, x25
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x20, x25
  adds x5, x5, x12
  mul x12, x21, x25
  adcs x6, x6, x12
  mul x12, x22, x25
  adcs x7, x7, x12
  umulh x12, x22, x25
  adcs x8, x8, x12
  umulh x12, x23, x25
  adc x9, x9, x12
  umulh x12, x20, x25
  adds x6, x6, x12
  umulh x12, x21, x25
  adcs x7, x7, x12
  mul x12, x22, x26
  adcs x8, x8, x12
  mul x12, x23, x26
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x20, x26
  adds x6, x6, x12
  mul x12, x21, x26
  adcs x7, x7, x12
  umulh x12, x21, x26
  adcs x8, x8, x12
  umulh x12, x22, x26
  adcs x9, x9, x12
  umulh x12, x23, x26
  adc x10, x10, x12
  umulh x12, x20, x26
  adds x7, x7, x12
  mul x12, x21, x27
  adcs x8, x8, x12
  mul x12, x22, x27
  adcs x9, x9, x12
  mul x12, x23, x27
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x20, x27
  adds x7, x7, x12
  umulh x12, x20, x27
  adcs x8, x8, x12
  umulh x12, x21, x27
  adcs x9, x9, x12
  umulh x12, x22, x27
  adcs x10, x10, x12
  umulh x12, x23, x27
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
  b.cc L_fp_mmB_done_0
  adds x4, x4, #1
  sbcs x5, x5, x28
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_0:
  add x29, x29, #64
  st64b x4, [x29]
.globl L_fp_u1
L_fp_u1:
  ld64b x0, [sp]
  add x0, x0, #64
  add x1, x1, #64
  add x2, x2, #64
  add x3, x3, #64
  add x4, x4, #64
  add x5, x5, #64
  ld64b x20, [x0]
  ld64b x8, [x1]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, xzr, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, xzr, xzr
  ld64b x8, [x2]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x3]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x4]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x5]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  add x7, x6, x16, lsl #6
  ld64b x8, [x7]
  adds x20, x20, x12
  adcs x21, x21, x13
  adcs x22, x22, x14
  adcs x23, x23, x15
  b.cc L_fp_efA_ok_1
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_efA_ok_1:
  add x7, x6, x17, lsl #6
  ld64b x8, [x7]
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  b.cc L_fp_efB_ok_1
  adds x24, x24, #1
  sbcs x25, x25, x28
  sbcs x26, x26, xzr
  sbc x27, x27, x30
L_fp_efB_ok_1:
  stp x20, x21, [x29, #32]
  stp x22, x23, [x29, #48]
  ld64b x0, [x29]
  mul x4, x0, x20
  umulh x5, x0, x20
  umulh x6, x1, x20
  umulh x7, x2, x20
  umulh x8, x3, x20
  mul x12, x1, x20
  adds x5, x5, x12
  mul x12, x2, x20
  adcs x6, x6, x12
  mul x12, x3, x20
  adcs x7, x7, x12
  mul x12, x3, x21
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x21
  adds x5, x5, x12
  mul x12, x1, x21
  adcs x6, x6, x12
  mul x12, x2, x21
  adcs x7, x7, x12
  umulh x12, x2, x21
  adcs x8, x8, x12
  umulh x12, x3, x21
  adc x9, x9, x12
  umulh x12, x0, x21
  adds x6, x6, x12
  umulh x12, x1, x21
  adcs x7, x7, x12
  mul x12, x2, x22
  adcs x8, x8, x12
  mul x12, x3, x22
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x22
  adds x6, x6, x12
  mul x12, x1, x22
  adcs x7, x7, x12
  umulh x12, x1, x22
  adcs x8, x8, x12
  umulh x12, x2, x22
  adcs x9, x9, x12
  umulh x12, x3, x22
  adc x10, x10, x12
  umulh x12, x0, x22
  adds x7, x7, x12
  mul x12, x1, x23
  adcs x8, x8, x12
  mul x12, x2, x23
  adcs x9, x9, x12
  mul x12, x3, x23
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x23
  adds x7, x7, x12
  umulh x12, x0, x23
  adcs x8, x8, x12
  umulh x12, x1, x23
  adcs x9, x9, x12
  umulh x12, x2, x23
  adcs x10, x10, x12
  umulh x12, x3, x23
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
  adds x20, x2, x8
  adcs x21, x3, x9
  adcs x22, x12, x10
  adcs x23, x13, x11
  b.cc L_fp_mmA_done_1
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_mmA_done_1:
  add x29, x29, #64
  st64b x20, [x29]
  mul x4, x20, x24
  umulh x5, x20, x24
  umulh x6, x21, x24
  umulh x7, x22, x24
  umulh x8, x23, x24
  mul x12, x21, x24
  adds x5, x5, x12
  mul x12, x22, x24
  adcs x6, x6, x12
  mul x12, x23, x24
  adcs x7, x7, x12
  mul x12, x23, x25
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x20, x25
  adds x5, x5, x12
  mul x12, x21, x25
  adcs x6, x6, x12
  mul x12, x22, x25
  adcs x7, x7, x12
  umulh x12, x22, x25
  adcs x8, x8, x12
  umulh x12, x23, x25
  adc x9, x9, x12
  umulh x12, x20, x25
  adds x6, x6, x12
  umulh x12, x21, x25
  adcs x7, x7, x12
  mul x12, x22, x26
  adcs x8, x8, x12
  mul x12, x23, x26
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x20, x26
  adds x6, x6, x12
  mul x12, x21, x26
  adcs x7, x7, x12
  umulh x12, x21, x26
  adcs x8, x8, x12
  umulh x12, x22, x26
  adcs x9, x9, x12
  umulh x12, x23, x26
  adc x10, x10, x12
  umulh x12, x20, x26
  adds x7, x7, x12
  mul x12, x21, x27
  adcs x8, x8, x12
  mul x12, x22, x27
  adcs x9, x9, x12
  mul x12, x23, x27
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x20, x27
  adds x7, x7, x12
  umulh x12, x20, x27
  adcs x8, x8, x12
  umulh x12, x21, x27
  adcs x9, x9, x12
  umulh x12, x22, x27
  adcs x10, x10, x12
  umulh x12, x23, x27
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
  b.cc L_fp_mmB_done_1
  adds x4, x4, #1
  sbcs x5, x5, x28
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_1:
  add x29, x29, #64
  st64b x4, [x29]
.globl L_fp_u2
L_fp_u2:
  ld64b x0, [sp]
  add x0, x0, #128
  add x1, x1, #128
  add x2, x2, #128
  add x3, x3, #128
  add x4, x4, #128
  add x5, x5, #128
  ld64b x20, [x0]
  ld64b x8, [x1]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, xzr, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, xzr, xzr
  ld64b x8, [x2]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x3]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x4]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x5]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  add x7, x6, x16, lsl #6
  ld64b x8, [x7]
  adds x20, x20, x12
  adcs x21, x21, x13
  adcs x22, x22, x14
  adcs x23, x23, x15
  b.cc L_fp_efA_ok_2
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_efA_ok_2:
  add x7, x6, x17, lsl #6
  ld64b x8, [x7]
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  b.cc L_fp_efB_ok_2
  adds x24, x24, #1
  sbcs x25, x25, x28
  sbcs x26, x26, xzr
  sbc x27, x27, x30
L_fp_efB_ok_2:
  stp x20, x21, [x29, #32]
  stp x22, x23, [x29, #48]
  ld64b x0, [x29]
  mul x4, x0, x20
  umulh x5, x0, x20
  umulh x6, x1, x20
  umulh x7, x2, x20
  umulh x8, x3, x20
  mul x12, x1, x20
  adds x5, x5, x12
  mul x12, x2, x20
  adcs x6, x6, x12
  mul x12, x3, x20
  adcs x7, x7, x12
  mul x12, x3, x21
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x21
  adds x5, x5, x12
  mul x12, x1, x21
  adcs x6, x6, x12
  mul x12, x2, x21
  adcs x7, x7, x12
  umulh x12, x2, x21
  adcs x8, x8, x12
  umulh x12, x3, x21
  adc x9, x9, x12
  umulh x12, x0, x21
  adds x6, x6, x12
  umulh x12, x1, x21
  adcs x7, x7, x12
  mul x12, x2, x22
  adcs x8, x8, x12
  mul x12, x3, x22
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x22
  adds x6, x6, x12
  mul x12, x1, x22
  adcs x7, x7, x12
  umulh x12, x1, x22
  adcs x8, x8, x12
  umulh x12, x2, x22
  adcs x9, x9, x12
  umulh x12, x3, x22
  adc x10, x10, x12
  umulh x12, x0, x22
  adds x7, x7, x12
  mul x12, x1, x23
  adcs x8, x8, x12
  mul x12, x2, x23
  adcs x9, x9, x12
  mul x12, x3, x23
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x23
  adds x7, x7, x12
  umulh x12, x0, x23
  adcs x8, x8, x12
  umulh x12, x1, x23
  adcs x9, x9, x12
  umulh x12, x2, x23
  adcs x10, x10, x12
  umulh x12, x3, x23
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
  adds x20, x2, x8
  adcs x21, x3, x9
  adcs x22, x12, x10
  adcs x23, x13, x11
  b.cc L_fp_mmA_done_2
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_mmA_done_2:
  add x29, x29, #64
  st64b x20, [x29]
  mul x4, x20, x24
  umulh x5, x20, x24
  umulh x6, x21, x24
  umulh x7, x22, x24
  umulh x8, x23, x24
  mul x12, x21, x24
  adds x5, x5, x12
  mul x12, x22, x24
  adcs x6, x6, x12
  mul x12, x23, x24
  adcs x7, x7, x12
  mul x12, x23, x25
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x20, x25
  adds x5, x5, x12
  mul x12, x21, x25
  adcs x6, x6, x12
  mul x12, x22, x25
  adcs x7, x7, x12
  umulh x12, x22, x25
  adcs x8, x8, x12
  umulh x12, x23, x25
  adc x9, x9, x12
  umulh x12, x20, x25
  adds x6, x6, x12
  umulh x12, x21, x25
  adcs x7, x7, x12
  mul x12, x22, x26
  adcs x8, x8, x12
  mul x12, x23, x26
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x20, x26
  adds x6, x6, x12
  mul x12, x21, x26
  adcs x7, x7, x12
  umulh x12, x21, x26
  adcs x8, x8, x12
  umulh x12, x22, x26
  adcs x9, x9, x12
  umulh x12, x23, x26
  adc x10, x10, x12
  umulh x12, x20, x26
  adds x7, x7, x12
  mul x12, x21, x27
  adcs x8, x8, x12
  mul x12, x22, x27
  adcs x9, x9, x12
  mul x12, x23, x27
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x20, x27
  adds x7, x7, x12
  umulh x12, x20, x27
  adcs x8, x8, x12
  umulh x12, x21, x27
  adcs x9, x9, x12
  umulh x12, x22, x27
  adcs x10, x10, x12
  umulh x12, x23, x27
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
  b.cc L_fp_mmB_done_2
  adds x4, x4, #1
  sbcs x5, x5, x28
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_2:
  add x29, x29, #64
  st64b x4, [x29]
.globl L_fp_u3
L_fp_u3:
  ld64b x0, [sp]
  add x0, x0, #192
  add x1, x1, #192
  add x2, x2, #192
  add x3, x3, #192
  add x4, x4, #192
  add x5, x5, #192
  ld64b x20, [x0]
  ld64b x8, [x1]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, xzr, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, xzr, xzr
  ld64b x8, [x2]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x3]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x4]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x5]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  add x7, x6, x16, lsl #6
  ld64b x8, [x7]
  adds x20, x20, x12
  adcs x21, x21, x13
  adcs x22, x22, x14
  adcs x23, x23, x15
  b.cc L_fp_efA_ok_3
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_efA_ok_3:
  add x7, x6, x17, lsl #6
  ld64b x8, [x7]
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  b.cc L_fp_efB_ok_3
  adds x24, x24, #1
  sbcs x25, x25, x28
  sbcs x26, x26, xzr
  sbc x27, x27, x30
L_fp_efB_ok_3:
  stp x20, x21, [x29, #32]
  stp x22, x23, [x29, #48]
  ld64b x0, [x29]
  mul x4, x0, x20
  umulh x5, x0, x20
  umulh x6, x1, x20
  umulh x7, x2, x20
  umulh x8, x3, x20
  mul x12, x1, x20
  adds x5, x5, x12
  mul x12, x2, x20
  adcs x6, x6, x12
  mul x12, x3, x20
  adcs x7, x7, x12
  mul x12, x3, x21
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x21
  adds x5, x5, x12
  mul x12, x1, x21
  adcs x6, x6, x12
  mul x12, x2, x21
  adcs x7, x7, x12
  umulh x12, x2, x21
  adcs x8, x8, x12
  umulh x12, x3, x21
  adc x9, x9, x12
  umulh x12, x0, x21
  adds x6, x6, x12
  umulh x12, x1, x21
  adcs x7, x7, x12
  mul x12, x2, x22
  adcs x8, x8, x12
  mul x12, x3, x22
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x22
  adds x6, x6, x12
  mul x12, x1, x22
  adcs x7, x7, x12
  umulh x12, x1, x22
  adcs x8, x8, x12
  umulh x12, x2, x22
  adcs x9, x9, x12
  umulh x12, x3, x22
  adc x10, x10, x12
  umulh x12, x0, x22
  adds x7, x7, x12
  mul x12, x1, x23
  adcs x8, x8, x12
  mul x12, x2, x23
  adcs x9, x9, x12
  mul x12, x3, x23
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x23
  adds x7, x7, x12
  umulh x12, x0, x23
  adcs x8, x8, x12
  umulh x12, x1, x23
  adcs x9, x9, x12
  umulh x12, x2, x23
  adcs x10, x10, x12
  umulh x12, x3, x23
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
  adds x20, x2, x8
  adcs x21, x3, x9
  adcs x22, x12, x10
  adcs x23, x13, x11
  b.cc L_fp_mmA_done_3
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_mmA_done_3:
  add x29, x29, #64
  st64b x20, [x29]
  mul x4, x20, x24
  umulh x5, x20, x24
  umulh x6, x21, x24
  umulh x7, x22, x24
  umulh x8, x23, x24
  mul x12, x21, x24
  adds x5, x5, x12
  mul x12, x22, x24
  adcs x6, x6, x12
  mul x12, x23, x24
  adcs x7, x7, x12
  mul x12, x23, x25
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x20, x25
  adds x5, x5, x12
  mul x12, x21, x25
  adcs x6, x6, x12
  mul x12, x22, x25
  adcs x7, x7, x12
  umulh x12, x22, x25
  adcs x8, x8, x12
  umulh x12, x23, x25
  adc x9, x9, x12
  umulh x12, x20, x25
  adds x6, x6, x12
  umulh x12, x21, x25
  adcs x7, x7, x12
  mul x12, x22, x26
  adcs x8, x8, x12
  mul x12, x23, x26
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x20, x26
  adds x6, x6, x12
  mul x12, x21, x26
  adcs x7, x7, x12
  umulh x12, x21, x26
  adcs x8, x8, x12
  umulh x12, x22, x26
  adcs x9, x9, x12
  umulh x12, x23, x26
  adc x10, x10, x12
  umulh x12, x20, x26
  adds x7, x7, x12
  mul x12, x21, x27
  adcs x8, x8, x12
  mul x12, x22, x27
  adcs x9, x9, x12
  mul x12, x23, x27
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x20, x27
  adds x7, x7, x12
  umulh x12, x20, x27
  adcs x8, x8, x12
  umulh x12, x21, x27
  adcs x9, x9, x12
  umulh x12, x22, x27
  adcs x10, x10, x12
  umulh x12, x23, x27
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
  b.cc L_fp_mmB_done_3
  adds x4, x4, #1
  sbcs x5, x5, x28
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_3:
  add x29, x29, #64
  st64b x4, [x29]
.globl L_fp_u4
L_fp_u4:
  ld64b x0, [sp]
  add x0, x0, #256
  add x1, x1, #256
  add x2, x2, #256
  add x3, x3, #256
  add x4, x4, #256
  add x5, x5, #256
  ld64b x20, [x0]
  ld64b x8, [x1]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, xzr, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, xzr, xzr
  ld64b x8, [x2]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x3]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x4]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x5]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  add x7, x6, x16, lsl #6
  ld64b x8, [x7]
  adds x20, x20, x12
  adcs x21, x21, x13
  adcs x22, x22, x14
  adcs x23, x23, x15
  b.cc L_fp_efA_ok_4
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_efA_ok_4:
  add x7, x6, x17, lsl #6
  ld64b x8, [x7]
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  b.cc L_fp_efB_ok_4
  adds x24, x24, #1
  sbcs x25, x25, x28
  sbcs x26, x26, xzr
  sbc x27, x27, x30
L_fp_efB_ok_4:
  stp x20, x21, [x29, #32]
  stp x22, x23, [x29, #48]
  ld64b x0, [x29]
  mul x4, x0, x20
  umulh x5, x0, x20
  umulh x6, x1, x20
  umulh x7, x2, x20
  umulh x8, x3, x20
  mul x12, x1, x20
  adds x5, x5, x12
  mul x12, x2, x20
  adcs x6, x6, x12
  mul x12, x3, x20
  adcs x7, x7, x12
  mul x12, x3, x21
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x21
  adds x5, x5, x12
  mul x12, x1, x21
  adcs x6, x6, x12
  mul x12, x2, x21
  adcs x7, x7, x12
  umulh x12, x2, x21
  adcs x8, x8, x12
  umulh x12, x3, x21
  adc x9, x9, x12
  umulh x12, x0, x21
  adds x6, x6, x12
  umulh x12, x1, x21
  adcs x7, x7, x12
  mul x12, x2, x22
  adcs x8, x8, x12
  mul x12, x3, x22
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x22
  adds x6, x6, x12
  mul x12, x1, x22
  adcs x7, x7, x12
  umulh x12, x1, x22
  adcs x8, x8, x12
  umulh x12, x2, x22
  adcs x9, x9, x12
  umulh x12, x3, x22
  adc x10, x10, x12
  umulh x12, x0, x22
  adds x7, x7, x12
  mul x12, x1, x23
  adcs x8, x8, x12
  mul x12, x2, x23
  adcs x9, x9, x12
  mul x12, x3, x23
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x23
  adds x7, x7, x12
  umulh x12, x0, x23
  adcs x8, x8, x12
  umulh x12, x1, x23
  adcs x9, x9, x12
  umulh x12, x2, x23
  adcs x10, x10, x12
  umulh x12, x3, x23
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
  adds x20, x2, x8
  adcs x21, x3, x9
  adcs x22, x12, x10
  adcs x23, x13, x11
  b.cc L_fp_mmA_done_4
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_mmA_done_4:
  add x29, x29, #64
  st64b x20, [x29]
  mul x4, x20, x24
  umulh x5, x20, x24
  umulh x6, x21, x24
  umulh x7, x22, x24
  umulh x8, x23, x24
  mul x12, x21, x24
  adds x5, x5, x12
  mul x12, x22, x24
  adcs x6, x6, x12
  mul x12, x23, x24
  adcs x7, x7, x12
  mul x12, x23, x25
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x20, x25
  adds x5, x5, x12
  mul x12, x21, x25
  adcs x6, x6, x12
  mul x12, x22, x25
  adcs x7, x7, x12
  umulh x12, x22, x25
  adcs x8, x8, x12
  umulh x12, x23, x25
  adc x9, x9, x12
  umulh x12, x20, x25
  adds x6, x6, x12
  umulh x12, x21, x25
  adcs x7, x7, x12
  mul x12, x22, x26
  adcs x8, x8, x12
  mul x12, x23, x26
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x20, x26
  adds x6, x6, x12
  mul x12, x21, x26
  adcs x7, x7, x12
  umulh x12, x21, x26
  adcs x8, x8, x12
  umulh x12, x22, x26
  adcs x9, x9, x12
  umulh x12, x23, x26
  adc x10, x10, x12
  umulh x12, x20, x26
  adds x7, x7, x12
  mul x12, x21, x27
  adcs x8, x8, x12
  mul x12, x22, x27
  adcs x9, x9, x12
  mul x12, x23, x27
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x20, x27
  adds x7, x7, x12
  umulh x12, x20, x27
  adcs x8, x8, x12
  umulh x12, x21, x27
  adcs x9, x9, x12
  umulh x12, x22, x27
  adcs x10, x10, x12
  umulh x12, x23, x27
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
  b.cc L_fp_mmB_done_4
  adds x4, x4, #1
  sbcs x5, x5, x28
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_4:
  add x29, x29, #64
  st64b x4, [x29]
.globl L_fp_u5
L_fp_u5:
  ld64b x0, [sp]
  add x0, x0, #320
  add x1, x1, #320
  add x2, x2, #320
  add x3, x3, #320
  add x4, x4, #320
  add x5, x5, #320
  ld64b x20, [x0]
  ld64b x8, [x1]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, xzr, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, xzr, xzr
  ld64b x8, [x2]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x3]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x4]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  ld64b x8, [x5]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x16, x16, xzr
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  adc x17, x17, xzr
  add x7, x6, x16, lsl #6
  ld64b x8, [x7]
  adds x20, x20, x12
  adcs x21, x21, x13
  adcs x22, x22, x14
  adcs x23, x23, x15
  b.cc L_fp_efA_ok_5
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_efA_ok_5:
  add x7, x6, x17, lsl #6
  ld64b x8, [x7]
  adds x24, x24, x12
  adcs x25, x25, x13
  adcs x26, x26, x14
  adcs x27, x27, x15
  b.cc L_fp_efB_ok_5
  adds x24, x24, #1
  sbcs x25, x25, x28
  sbcs x26, x26, xzr
  sbc x27, x27, x30
L_fp_efB_ok_5:
  stp x20, x21, [x29, #32]
  stp x22, x23, [x29, #48]
  ld64b x0, [x29]
  mul x4, x0, x20
  umulh x5, x0, x20
  umulh x6, x1, x20
  umulh x7, x2, x20
  umulh x8, x3, x20
  mul x12, x1, x20
  adds x5, x5, x12
  mul x12, x2, x20
  adcs x6, x6, x12
  mul x12, x3, x20
  adcs x7, x7, x12
  mul x12, x3, x21
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x21
  adds x5, x5, x12
  mul x12, x1, x21
  adcs x6, x6, x12
  mul x12, x2, x21
  adcs x7, x7, x12
  umulh x12, x2, x21
  adcs x8, x8, x12
  umulh x12, x3, x21
  adc x9, x9, x12
  umulh x12, x0, x21
  adds x6, x6, x12
  umulh x12, x1, x21
  adcs x7, x7, x12
  mul x12, x2, x22
  adcs x8, x8, x12
  mul x12, x3, x22
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x22
  adds x6, x6, x12
  mul x12, x1, x22
  adcs x7, x7, x12
  umulh x12, x1, x22
  adcs x8, x8, x12
  umulh x12, x2, x22
  adcs x9, x9, x12
  umulh x12, x3, x22
  adc x10, x10, x12
  umulh x12, x0, x22
  adds x7, x7, x12
  mul x12, x1, x23
  adcs x8, x8, x12
  mul x12, x2, x23
  adcs x9, x9, x12
  mul x12, x3, x23
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x23
  adds x7, x7, x12
  umulh x12, x0, x23
  adcs x8, x8, x12
  umulh x12, x1, x23
  adcs x9, x9, x12
  umulh x12, x2, x23
  adcs x10, x10, x12
  umulh x12, x3, x23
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
  adds x20, x2, x8
  adcs x21, x3, x9
  adcs x22, x12, x10
  adcs x23, x13, x11
  b.cc L_fp_mmA_done_5
  adds x20, x20, #1
  sbcs x21, x21, x28
  sbcs x22, x22, xzr
  sbc x23, x23, x30
L_fp_mmA_done_5:
  add x29, x29, #64
  st64b x20, [x29]
  mul x4, x20, x24
  umulh x5, x20, x24
  umulh x6, x21, x24
  umulh x7, x22, x24
  umulh x8, x23, x24
  mul x12, x21, x24
  adds x5, x5, x12
  mul x12, x22, x24
  adcs x6, x6, x12
  mul x12, x23, x24
  adcs x7, x7, x12
  mul x12, x23, x25
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x20, x25
  adds x5, x5, x12
  mul x12, x21, x25
  adcs x6, x6, x12
  mul x12, x22, x25
  adcs x7, x7, x12
  umulh x12, x22, x25
  adcs x8, x8, x12
  umulh x12, x23, x25
  adc x9, x9, x12
  umulh x12, x20, x25
  adds x6, x6, x12
  umulh x12, x21, x25
  adcs x7, x7, x12
  mul x12, x22, x26
  adcs x8, x8, x12
  mul x12, x23, x26
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x20, x26
  adds x6, x6, x12
  mul x12, x21, x26
  adcs x7, x7, x12
  umulh x12, x21, x26
  adcs x8, x8, x12
  umulh x12, x22, x26
  adcs x9, x9, x12
  umulh x12, x23, x26
  adc x10, x10, x12
  umulh x12, x20, x26
  adds x7, x7, x12
  mul x12, x21, x27
  adcs x8, x8, x12
  mul x12, x22, x27
  adcs x9, x9, x12
  mul x12, x23, x27
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x20, x27
  adds x7, x7, x12
  umulh x12, x20, x27
  adcs x8, x8, x12
  umulh x12, x21, x27
  adcs x9, x9, x12
  umulh x12, x22, x27
  adcs x10, x10, x12
  umulh x12, x23, x27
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
  b.cc L_fp_mmB_done_5
  adds x4, x4, #1
  sbcs x5, x5, x28
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_5:
  add x29, x29, #64
  st64b x4, [x29]
  b L_fp_u6
L_fp_tail_init:
  str x18, [sp, #64]
.globl L_fp_tail_loop
L_fp_tail_loop:
  ldr x14, [sp, #64]
  sub x14, x14, #1
  str x14, [sp, #64]
  mov x18, #1
  add x15, x19, #128
  ld64b x0, [x15]
  add x6, x19, #192
  st64b x0, [sp]
  add x19, x19, #576
  ldr x14, [sp, #72]
L_fp_dispatch:
  cmp x14, #1
  b.eq L_fp_u1
  cmp x14, #2
  b.eq L_fp_u2
  cmp x14, #3
  b.eq L_fp_u3
  cmp x14, #4
  b.eq L_fp_u4
  cmp x14, #5
  b.eq L_fp_u5
  cmp x14, #6
  b.eq L_fp_u6
  cmp x14, #7
  b.eq L_fp_u7
  cmp x14, #8
  b.eq L_fp_u8
  cmp x14, #9
  b.eq L_fp_u9
  cmp x14, #10
  b.eq L_fp_u10
  cmp x14, #11
  b.eq L_fp_u11
  b L_fp_u0
