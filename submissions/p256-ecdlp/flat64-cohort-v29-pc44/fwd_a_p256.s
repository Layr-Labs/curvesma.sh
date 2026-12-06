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
  stp x1, x0, [sp, #80]
  mov x6, #12
  sub x7, x6, x4, lsr #1
  stp xzr, x7, [sp, #64]
  mov x23, x2
  ldp x0, x1, [x3, #0]
  ldp x2, x3, [x3, #16]
  stp x0, x1, [x23, #0]
  stp x2, x3, [x23, #16]
  orr x22, xzr, #0xFFFFFFFF
  orr x30, xzr, #0xFFFFFFFF00000001
  cbnz x7, L_fp_tail_init
.globl L_fp_y_loop
L_fp_y_loop:
  ldp x19, x14, [sp, #80]
  ldp x16, x17, [x14, #96]
  ldp x20, x21, [x14, #112]
  add x15, x14, #128
  ld64b x0, [x15]
  add x14, x14, #576
  str x14, [sp, #88]
  ldr x6, [x19, #48]
  st64b x0, [sp]
  stp x16, x17, [x6, #0]
  stp x20, x21, [x6, #16]
  adds xzr, x21, x22, lsl #3
  b.cs L_t2e_slow
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
  stp x16, x17, [x6, #64]
  stp x20, x21, [x6, #80]
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
  stp x16, x17, [x6, #128]
  stp x20, x21, [x6, #144]
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
  stp x16, x17, [x6, #192]
  stp x20, x21, [x6, #208]
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
  stp x16, x17, [x6, #256]
  stp x20, x21, [x6, #272]
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
  stp x16, x17, [x6, #320]
  stp x20, x21, [x6, #336]
L_t2e_done:
.globl L_fp_u0
L_fp_u0:
  ld64b x0, [sp]
  ld64b x8, [x19]
  add x19, x19, #64
  add x0, x0, x8
  add x1, x1, x9
  add x2, x2, x10
  add x3, x3, x11
  add x4, x4, x12
  add x5, x5, x13
  ldp x16, x17, [x0, #0]
  ldp x20, x21, [x0, #16]
  ldp x26, x27, [x0, #32]
  ldp x28, x29, [x0, #48]
  ld64b x8, [x1]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, xzr, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, xzr, xzr
  ld64b x8, [x2]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x3]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x4]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x5]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  add x7, x6, x24, lsl #6
  ld64b x8, [x7]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  b.cc L_fp_efA_ok_0
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efA_ok_0:
  add x7, x6, x25, lsl #6
  ld64b x8, [x7]
  adds x26, x26, x8
  adcs x27, x27, x9
  adcs x28, x28, x10
  adcs x29, x29, x11
  b.cc L_fp_efB_ok_0
  adds x26, x26, #1
  sbcs x27, x27, x22
  sbcs x28, x28, xzr
  sbc x29, x29, x30
L_fp_efB_ok_0:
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
  adds x0, x2, x8
  adcs x1, x3, x9
  adcs x2, x12, x10
  adcs x3, x13, x11
  b.cc L_fp_mmA_done_0
  adds x0, x0, #1
  sbcs x1, x1, x22
  sbcs x2, x2, xzr
  sbc x3, x3, x30
L_fp_mmA_done_0:
  stp x0, x1, [x23, #64]
  stp x2, x3, [x23, #80]
  stp x26, x27, [x23, #96]
  stp x28, x29, [x23, #112]
  mul x4, x0, x26
  umulh x5, x0, x26
  umulh x6, x1, x26
  umulh x7, x2, x26
  umulh x8, x3, x26
  mul x12, x1, x26
  adds x5, x5, x12
  mul x12, x2, x26
  adcs x6, x6, x12
  mul x12, x3, x26
  adcs x7, x7, x12
  mul x12, x3, x27
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x27
  adds x5, x5, x12
  mul x12, x1, x27
  adcs x6, x6, x12
  mul x12, x2, x27
  adcs x7, x7, x12
  umulh x12, x2, x27
  adcs x8, x8, x12
  umulh x12, x3, x27
  adc x9, x9, x12
  umulh x12, x0, x27
  adds x6, x6, x12
  umulh x12, x1, x27
  adcs x7, x7, x12
  mul x12, x2, x28
  adcs x8, x8, x12
  mul x12, x3, x28
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x28
  adds x6, x6, x12
  mul x12, x1, x28
  adcs x7, x7, x12
  umulh x12, x1, x28
  adcs x8, x8, x12
  umulh x12, x2, x28
  adcs x9, x9, x12
  umulh x12, x3, x28
  adc x10, x10, x12
  umulh x12, x0, x28
  adds x7, x7, x12
  mul x12, x1, x29
  adcs x8, x8, x12
  mul x12, x2, x29
  adcs x9, x9, x12
  mul x12, x3, x29
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x29
  adds x7, x7, x12
  umulh x12, x0, x29
  adcs x8, x8, x12
  umulh x12, x1, x29
  adcs x9, x9, x12
  umulh x12, x2, x29
  adcs x10, x10, x12
  umulh x12, x3, x29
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
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_0:
  add x23, x23, #128
  st64b x4, [x23]
.globl L_fp_u1
L_fp_u1:
  ld64b x0, [sp]
  ld64b x8, [x19]
  add x19, x19, #64
  add x0, x0, x8
  add x1, x1, x9
  add x2, x2, x10
  add x3, x3, x11
  add x4, x4, x12
  add x5, x5, x13
  ldp x16, x17, [x0, #0]
  ldp x20, x21, [x0, #16]
  ldp x26, x27, [x0, #32]
  ldp x28, x29, [x0, #48]
  ld64b x8, [x1]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, xzr, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, xzr, xzr
  ld64b x8, [x2]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x3]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x4]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x5]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  add x7, x6, x24, lsl #6
  ld64b x8, [x7]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  b.cc L_fp_efA_ok_1
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efA_ok_1:
  add x7, x6, x25, lsl #6
  ld64b x8, [x7]
  adds x26, x26, x8
  adcs x27, x27, x9
  adcs x28, x28, x10
  adcs x29, x29, x11
  b.cc L_fp_efB_ok_1
  adds x26, x26, #1
  sbcs x27, x27, x22
  sbcs x28, x28, xzr
  sbc x29, x29, x30
L_fp_efB_ok_1:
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
  adds x0, x2, x8
  adcs x1, x3, x9
  adcs x2, x12, x10
  adcs x3, x13, x11
  b.cc L_fp_mmA_done_1
  adds x0, x0, #1
  sbcs x1, x1, x22
  sbcs x2, x2, xzr
  sbc x3, x3, x30
L_fp_mmA_done_1:
  stp x0, x1, [x23, #64]
  stp x2, x3, [x23, #80]
  stp x26, x27, [x23, #96]
  stp x28, x29, [x23, #112]
  mul x4, x0, x26
  umulh x5, x0, x26
  umulh x6, x1, x26
  umulh x7, x2, x26
  umulh x8, x3, x26
  mul x12, x1, x26
  adds x5, x5, x12
  mul x12, x2, x26
  adcs x6, x6, x12
  mul x12, x3, x26
  adcs x7, x7, x12
  mul x12, x3, x27
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x27
  adds x5, x5, x12
  mul x12, x1, x27
  adcs x6, x6, x12
  mul x12, x2, x27
  adcs x7, x7, x12
  umulh x12, x2, x27
  adcs x8, x8, x12
  umulh x12, x3, x27
  adc x9, x9, x12
  umulh x12, x0, x27
  adds x6, x6, x12
  umulh x12, x1, x27
  adcs x7, x7, x12
  mul x12, x2, x28
  adcs x8, x8, x12
  mul x12, x3, x28
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x28
  adds x6, x6, x12
  mul x12, x1, x28
  adcs x7, x7, x12
  umulh x12, x1, x28
  adcs x8, x8, x12
  umulh x12, x2, x28
  adcs x9, x9, x12
  umulh x12, x3, x28
  adc x10, x10, x12
  umulh x12, x0, x28
  adds x7, x7, x12
  mul x12, x1, x29
  adcs x8, x8, x12
  mul x12, x2, x29
  adcs x9, x9, x12
  mul x12, x3, x29
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x29
  adds x7, x7, x12
  umulh x12, x0, x29
  adcs x8, x8, x12
  umulh x12, x1, x29
  adcs x9, x9, x12
  umulh x12, x2, x29
  adcs x10, x10, x12
  umulh x12, x3, x29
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
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_1:
  add x23, x23, #128
  st64b x4, [x23]
.globl L_fp_u2
L_fp_u2:
  ld64b x0, [sp]
  ld64b x8, [x19]
  add x19, x19, #64
  add x0, x0, x8
  add x1, x1, x9
  add x2, x2, x10
  add x3, x3, x11
  add x4, x4, x12
  add x5, x5, x13
  ldp x16, x17, [x0, #0]
  ldp x20, x21, [x0, #16]
  ldp x26, x27, [x0, #32]
  ldp x28, x29, [x0, #48]
  ld64b x8, [x1]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, xzr, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, xzr, xzr
  ld64b x8, [x2]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x3]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x4]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x5]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  add x7, x6, x24, lsl #6
  ld64b x8, [x7]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  b.cc L_fp_efA_ok_2
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efA_ok_2:
  add x7, x6, x25, lsl #6
  ld64b x8, [x7]
  adds x26, x26, x8
  adcs x27, x27, x9
  adcs x28, x28, x10
  adcs x29, x29, x11
  b.cc L_fp_efB_ok_2
  adds x26, x26, #1
  sbcs x27, x27, x22
  sbcs x28, x28, xzr
  sbc x29, x29, x30
L_fp_efB_ok_2:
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
  adds x0, x2, x8
  adcs x1, x3, x9
  adcs x2, x12, x10
  adcs x3, x13, x11
  b.cc L_fp_mmA_done_2
  adds x0, x0, #1
  sbcs x1, x1, x22
  sbcs x2, x2, xzr
  sbc x3, x3, x30
L_fp_mmA_done_2:
  stp x0, x1, [x23, #64]
  stp x2, x3, [x23, #80]
  stp x26, x27, [x23, #96]
  stp x28, x29, [x23, #112]
  mul x4, x0, x26
  umulh x5, x0, x26
  umulh x6, x1, x26
  umulh x7, x2, x26
  umulh x8, x3, x26
  mul x12, x1, x26
  adds x5, x5, x12
  mul x12, x2, x26
  adcs x6, x6, x12
  mul x12, x3, x26
  adcs x7, x7, x12
  mul x12, x3, x27
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x27
  adds x5, x5, x12
  mul x12, x1, x27
  adcs x6, x6, x12
  mul x12, x2, x27
  adcs x7, x7, x12
  umulh x12, x2, x27
  adcs x8, x8, x12
  umulh x12, x3, x27
  adc x9, x9, x12
  umulh x12, x0, x27
  adds x6, x6, x12
  umulh x12, x1, x27
  adcs x7, x7, x12
  mul x12, x2, x28
  adcs x8, x8, x12
  mul x12, x3, x28
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x28
  adds x6, x6, x12
  mul x12, x1, x28
  adcs x7, x7, x12
  umulh x12, x1, x28
  adcs x8, x8, x12
  umulh x12, x2, x28
  adcs x9, x9, x12
  umulh x12, x3, x28
  adc x10, x10, x12
  umulh x12, x0, x28
  adds x7, x7, x12
  mul x12, x1, x29
  adcs x8, x8, x12
  mul x12, x2, x29
  adcs x9, x9, x12
  mul x12, x3, x29
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x29
  adds x7, x7, x12
  umulh x12, x0, x29
  adcs x8, x8, x12
  umulh x12, x1, x29
  adcs x9, x9, x12
  umulh x12, x2, x29
  adcs x10, x10, x12
  umulh x12, x3, x29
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
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_2:
  add x23, x23, #128
  st64b x4, [x23]
.globl L_fp_u3
L_fp_u3:
  ld64b x0, [sp]
  ld64b x8, [x19]
  add x19, x19, #64
  add x0, x0, x8
  add x1, x1, x9
  add x2, x2, x10
  add x3, x3, x11
  add x4, x4, x12
  add x5, x5, x13
  ldp x16, x17, [x0, #0]
  ldp x20, x21, [x0, #16]
  ldp x26, x27, [x0, #32]
  ldp x28, x29, [x0, #48]
  ld64b x8, [x1]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, xzr, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, xzr, xzr
  ld64b x8, [x2]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x3]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x4]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x5]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  add x7, x6, x24, lsl #6
  ld64b x8, [x7]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  b.cc L_fp_efA_ok_3
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efA_ok_3:
  add x7, x6, x25, lsl #6
  ld64b x8, [x7]
  adds x26, x26, x8
  adcs x27, x27, x9
  adcs x28, x28, x10
  adcs x29, x29, x11
  b.cc L_fp_efB_ok_3
  adds x26, x26, #1
  sbcs x27, x27, x22
  sbcs x28, x28, xzr
  sbc x29, x29, x30
L_fp_efB_ok_3:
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
  adds x0, x2, x8
  adcs x1, x3, x9
  adcs x2, x12, x10
  adcs x3, x13, x11
  b.cc L_fp_mmA_done_3
  adds x0, x0, #1
  sbcs x1, x1, x22
  sbcs x2, x2, xzr
  sbc x3, x3, x30
L_fp_mmA_done_3:
  stp x0, x1, [x23, #64]
  stp x2, x3, [x23, #80]
  stp x26, x27, [x23, #96]
  stp x28, x29, [x23, #112]
  mul x4, x0, x26
  umulh x5, x0, x26
  umulh x6, x1, x26
  umulh x7, x2, x26
  umulh x8, x3, x26
  mul x12, x1, x26
  adds x5, x5, x12
  mul x12, x2, x26
  adcs x6, x6, x12
  mul x12, x3, x26
  adcs x7, x7, x12
  mul x12, x3, x27
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x27
  adds x5, x5, x12
  mul x12, x1, x27
  adcs x6, x6, x12
  mul x12, x2, x27
  adcs x7, x7, x12
  umulh x12, x2, x27
  adcs x8, x8, x12
  umulh x12, x3, x27
  adc x9, x9, x12
  umulh x12, x0, x27
  adds x6, x6, x12
  umulh x12, x1, x27
  adcs x7, x7, x12
  mul x12, x2, x28
  adcs x8, x8, x12
  mul x12, x3, x28
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x28
  adds x6, x6, x12
  mul x12, x1, x28
  adcs x7, x7, x12
  umulh x12, x1, x28
  adcs x8, x8, x12
  umulh x12, x2, x28
  adcs x9, x9, x12
  umulh x12, x3, x28
  adc x10, x10, x12
  umulh x12, x0, x28
  adds x7, x7, x12
  mul x12, x1, x29
  adcs x8, x8, x12
  mul x12, x2, x29
  adcs x9, x9, x12
  mul x12, x3, x29
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x29
  adds x7, x7, x12
  umulh x12, x0, x29
  adcs x8, x8, x12
  umulh x12, x1, x29
  adcs x9, x9, x12
  umulh x12, x2, x29
  adcs x10, x10, x12
  umulh x12, x3, x29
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
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_3:
  add x23, x23, #128
  st64b x4, [x23]
.globl L_fp_u4
L_fp_u4:
  ld64b x0, [sp]
  ld64b x8, [x19]
  add x19, x19, #64
  add x0, x0, x8
  add x1, x1, x9
  add x2, x2, x10
  add x3, x3, x11
  add x4, x4, x12
  add x5, x5, x13
  ldp x16, x17, [x0, #0]
  ldp x20, x21, [x0, #16]
  ldp x26, x27, [x0, #32]
  ldp x28, x29, [x0, #48]
  ld64b x8, [x1]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, xzr, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, xzr, xzr
  ld64b x8, [x2]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x3]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x4]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x5]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  add x7, x6, x24, lsl #6
  ld64b x8, [x7]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  b.cc L_fp_efA_ok_4
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efA_ok_4:
  add x7, x6, x25, lsl #6
  ld64b x8, [x7]
  adds x26, x26, x8
  adcs x27, x27, x9
  adcs x28, x28, x10
  adcs x29, x29, x11
  b.cc L_fp_efB_ok_4
  adds x26, x26, #1
  sbcs x27, x27, x22
  sbcs x28, x28, xzr
  sbc x29, x29, x30
L_fp_efB_ok_4:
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
  adds x0, x2, x8
  adcs x1, x3, x9
  adcs x2, x12, x10
  adcs x3, x13, x11
  b.cc L_fp_mmA_done_4
  adds x0, x0, #1
  sbcs x1, x1, x22
  sbcs x2, x2, xzr
  sbc x3, x3, x30
L_fp_mmA_done_4:
  stp x0, x1, [x23, #64]
  stp x2, x3, [x23, #80]
  stp x26, x27, [x23, #96]
  stp x28, x29, [x23, #112]
  mul x4, x0, x26
  umulh x5, x0, x26
  umulh x6, x1, x26
  umulh x7, x2, x26
  umulh x8, x3, x26
  mul x12, x1, x26
  adds x5, x5, x12
  mul x12, x2, x26
  adcs x6, x6, x12
  mul x12, x3, x26
  adcs x7, x7, x12
  mul x12, x3, x27
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x27
  adds x5, x5, x12
  mul x12, x1, x27
  adcs x6, x6, x12
  mul x12, x2, x27
  adcs x7, x7, x12
  umulh x12, x2, x27
  adcs x8, x8, x12
  umulh x12, x3, x27
  adc x9, x9, x12
  umulh x12, x0, x27
  adds x6, x6, x12
  umulh x12, x1, x27
  adcs x7, x7, x12
  mul x12, x2, x28
  adcs x8, x8, x12
  mul x12, x3, x28
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x28
  adds x6, x6, x12
  mul x12, x1, x28
  adcs x7, x7, x12
  umulh x12, x1, x28
  adcs x8, x8, x12
  umulh x12, x2, x28
  adcs x9, x9, x12
  umulh x12, x3, x28
  adc x10, x10, x12
  umulh x12, x0, x28
  adds x7, x7, x12
  mul x12, x1, x29
  adcs x8, x8, x12
  mul x12, x2, x29
  adcs x9, x9, x12
  mul x12, x3, x29
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x29
  adds x7, x7, x12
  umulh x12, x0, x29
  adcs x8, x8, x12
  umulh x12, x1, x29
  adcs x9, x9, x12
  umulh x12, x2, x29
  adcs x10, x10, x12
  umulh x12, x3, x29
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
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_4:
  add x23, x23, #128
  st64b x4, [x23]
.globl L_fp_u5
L_fp_u5:
  ld64b x0, [sp]
  ld64b x8, [x19]
  add x19, x19, #64
  add x0, x0, x8
  add x1, x1, x9
  add x2, x2, x10
  add x3, x3, x11
  add x4, x4, x12
  add x5, x5, x13
  ldp x16, x17, [x0, #0]
  ldp x20, x21, [x0, #16]
  ldp x26, x27, [x0, #32]
  ldp x28, x29, [x0, #48]
  ld64b x8, [x1]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, xzr, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, xzr, xzr
  ld64b x8, [x2]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x3]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x4]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  ld64b x8, [x5]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  adc x24, x24, xzr
  adds x26, x26, x12
  adcs x27, x27, x13
  adcs x28, x28, x14
  adcs x29, x29, x15
  adc x25, x25, xzr
  add x7, x6, x24, lsl #6
  ld64b x8, [x7]
  adds x16, x16, x8
  adcs x17, x17, x9
  adcs x20, x20, x10
  adcs x21, x21, x11
  b.cc L_fp_efA_ok_5
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efA_ok_5:
  add x7, x6, x25, lsl #6
  ld64b x8, [x7]
  adds x26, x26, x8
  adcs x27, x27, x9
  adcs x28, x28, x10
  adcs x29, x29, x11
  b.cc L_fp_efB_ok_5
  adds x26, x26, #1
  sbcs x27, x27, x22
  sbcs x28, x28, xzr
  sbc x29, x29, x30
L_fp_efB_ok_5:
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
  adds x0, x2, x8
  adcs x1, x3, x9
  adcs x2, x12, x10
  adcs x3, x13, x11
  b.cc L_fp_mmA_done_5
  adds x0, x0, #1
  sbcs x1, x1, x22
  sbcs x2, x2, xzr
  sbc x3, x3, x30
L_fp_mmA_done_5:
  stp x0, x1, [x23, #64]
  stp x2, x3, [x23, #80]
  stp x26, x27, [x23, #96]
  stp x28, x29, [x23, #112]
  mul x4, x0, x26
  umulh x5, x0, x26
  umulh x6, x1, x26
  umulh x7, x2, x26
  umulh x8, x3, x26
  mul x12, x1, x26
  adds x5, x5, x12
  mul x12, x2, x26
  adcs x6, x6, x12
  mul x12, x3, x26
  adcs x7, x7, x12
  mul x12, x3, x27
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x0, x27
  adds x5, x5, x12
  mul x12, x1, x27
  adcs x6, x6, x12
  mul x12, x2, x27
  adcs x7, x7, x12
  umulh x12, x2, x27
  adcs x8, x8, x12
  umulh x12, x3, x27
  adc x9, x9, x12
  umulh x12, x0, x27
  adds x6, x6, x12
  umulh x12, x1, x27
  adcs x7, x7, x12
  mul x12, x2, x28
  adcs x8, x8, x12
  mul x12, x3, x28
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x0, x28
  adds x6, x6, x12
  mul x12, x1, x28
  adcs x7, x7, x12
  umulh x12, x1, x28
  adcs x8, x8, x12
  umulh x12, x2, x28
  adcs x9, x9, x12
  umulh x12, x3, x28
  adc x10, x10, x12
  umulh x12, x0, x28
  adds x7, x7, x12
  mul x12, x1, x29
  adcs x8, x8, x12
  mul x12, x2, x29
  adcs x9, x9, x12
  mul x12, x3, x29
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x0, x29
  adds x7, x7, x12
  umulh x12, x0, x29
  adcs x8, x8, x12
  umulh x12, x1, x29
  adcs x9, x9, x12
  umulh x12, x2, x29
  adcs x10, x10, x12
  umulh x12, x3, x29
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
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mmB_done_5:
  add x23, x23, #128
  st64b x4, [x23]
  b L_fp_u6
L_t2e_slow:
  mov x4, #5
  add x5, x6, #64
L_t2e_sloop:
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
  adds x0, x16, #1
  sbcs x1, x17, x22
  sbcs x2, x20, xzr
  sbcs x3, x21, x30
  b.cc L_t2e_skeep
  mov x16, x0
  mov x17, x1
  mov x20, x2
  mov x21, x3
L_t2e_skeep:
  stp x16, x17, [x5, #0]
  stp x20, x21, [x5, #16]
  add x5, x5, #64
  subs x4, x4, #1
  b.ne L_t2e_sloop
  b L_t2e_done
L_fp_tail_init:
  ldr x14, [sp, #104]
  str x14, [sp, #64]
.globl L_fp_tail_loop
L_fp_tail_loop:
  ldr x14, [sp, #64]
  sub x14, x14, #1
  str x14, [sp, #64]
  mov x6, #1
  str x6, [sp, #104]
  ldp x19, x14, [sp, #80]
  ldp x16, x17, [x14, #96]
  ldp x20, x21, [x14, #112]
  add x15, x14, #128
  ld64b x0, [x15]
  add x14, x14, #576
  str x14, [sp, #88]
  ldr x6, [x19, #48]
  st64b x0, [sp]
  stp x16, x17, [x6, #0]
  stp x20, x21, [x6, #16]
  mov x4, #5
  add x5, x6, #64
L_t2e_tloop:
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
  adds x0, x16, #1
  sbcs x1, x17, x22
  sbcs x2, x20, xzr
  sbcs x3, x21, x30
  b.cc L_t2e_tkeep
  mov x16, x0
  mov x17, x1
  mov x20, x2
  mov x21, x3
L_t2e_tkeep:
  stp x16, x17, [x5, #0]
  stp x20, x21, [x5, #16]
  add x5, x5, #64
  subs x4, x4, #1
  b.ne L_t2e_tloop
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
