.text
.p2align 2
.globl fwd_pair_p256
fwd_pair_p256:
  sub sp, sp, #176
  stp x19, x20, [sp, #80]
  stp x21, x22, [sp, #96]
  stp x23, x24, [sp, #112]
  stp x25, x26, [sp, #128]
  stp x27, x28, [sp, #144]
  stp x29, x30, [sp, #160]
  stp x3, x5, [sp, #64]
  stp x1, x0, [sp, #48]
  add x6, x1, x4, lsl #6
  mov x7, x4
L_fp_mod24:
  cmp x7, #24
  b.lo L_fp_mod24_ok
  sub x7, x7, #24
  b L_fp_mod24
L_fp_mod24_ok:
  stp x6, x7, [sp, #32]
  mov x23, x2
  ldp x0, x1, [x3, #0]
  ldp x2, x3, [x3, #16]
  stp x0, x1, [x23, #0]
  stp x2, x3, [x23, #16]
  orr x22, xzr, #0xFFFFFFFF
  orr x30, xzr, #0xFFFFFFFF00000001
.globl L_fp_y_loop
L_fp_y_loop:
  ldp x19, x14, [sp, #48]
  ldp x16, x17, [x14, #96]
  ldp x20, x21, [x14, #112]
  stp x16, x17, [sp, #0]
  stp x20, x21, [sp, #16]
  ldp x24, x25, [x14, #128]
  ldp x26, x27, [x14, #144]
  ldp x28, x29, [x14, #160]
  add x14, x14, #576
  str x14, [sp, #56]
  ldr x14, [sp, #40]
  cbnz x14, L_fp_dispatch
L_fp_u0_fast:
  ld64b x8, [x19]
  add x19, x19, #64
  add x15, x8, x24
  ld64b x0, [x15]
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
  b.cc L_fp_efold_ok_0
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_0:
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
  b.cc L_fp_mm_done_0
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_0:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u1:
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
  b.cc L_fp_efold_ok_1
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_1:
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
  b.cc L_fp_mm_done_1
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_1:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u2:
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
  b.cc L_fp_efold_ok_2
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_2:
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
  b.cc L_fp_mm_done_2
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_2:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u3:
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
  b.cc L_fp_efold_ok_3
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_3:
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
  b.cc L_fp_mm_done_3
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_3:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u4:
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
  b.cc L_fp_efold_ok_4
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_4:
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
  b.cc L_fp_mm_done_4
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_4:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u5:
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
  b.cc L_fp_efold_ok_5
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_5:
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
  b.cc L_fp_mm_done_5
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_5:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u6:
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
  b.cc L_fp_efold_ok_6
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_6:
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
  b.cc L_fp_mm_done_6
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_6:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u7:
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
  b.cc L_fp_efold_ok_7
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_7:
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
  b.cc L_fp_mm_done_7
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_7:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u8:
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
  b.cc L_fp_efold_ok_8
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_8:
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
  b.cc L_fp_mm_done_8
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_8:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u9:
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
  b.cc L_fp_efold_ok_9
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_9:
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
  b.cc L_fp_mm_done_9
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_9:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u10:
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
  b.cc L_fp_efold_ok_10
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_10:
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
  b.cc L_fp_mm_done_10
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_10:
  add x23, x23, #64
  st64b x4, [x23]
L_fp_u11:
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
  b.cc L_fp_efold_ok_11
  adds x16, x16, #1
  sbcs x17, x17, x22
  sbcs x20, x20, xzr
  sbc x21, x21, x30
L_fp_efold_ok_11:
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
  b.cc L_fp_mm_done_11
  adds x4, x4, #1
  sbcs x5, x5, x22
  sbcs x6, x6, xzr
  sbc x7, x7, x30
L_fp_mm_done_11:
  add x23, x23, #64
  st64b x4, [x23]
  b L_fp_u12
.globl L_fp_u0
L_fp_u0:
  ldp x16, x17, [sp, #0]
  ldp x20, x21, [sp, #16]
  b L_fp_u0_fast
L_fp_dispatch:
  cmp x14, #1
  b.eq L_fp_u23
  cmp x14, #2
  b.eq L_fp_u22
  cmp x14, #3
  b.eq L_fp_u21
  cmp x14, #4
  b.eq L_fp_u20
  cmp x14, #5
  b.eq L_fp_u19
  cmp x14, #6
  b.eq L_fp_u18
  cmp x14, #7
  b.eq L_fp_u17
  cmp x14, #8
  b.eq L_fp_u16
  cmp x14, #9
  b.eq L_fp_u15
  cmp x14, #10
  b.eq L_fp_u14
  cmp x14, #11
  b.eq L_fp_u13
  cmp x14, #12
  b.eq L_fp_u12
  cmp x14, #13
  b.eq L_fp_u11
  cmp x14, #14
  b.eq L_fp_u10
  cmp x14, #15
  b.eq L_fp_u9
  cmp x14, #16
  b.eq L_fp_u8
  cmp x14, #17
  b.eq L_fp_u7
  cmp x14, #18
  b.eq L_fp_u6
  cmp x14, #19
  b.eq L_fp_u5
  cmp x14, #20
  b.eq L_fp_u4
  cmp x14, #21
  b.eq L_fp_u3
  cmp x14, #22
  b.eq L_fp_u2
  cmp x14, #23
  b.eq L_fp_u1
  b L_fp_u0_fast
