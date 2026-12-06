.text
.p2align 2
.globl bwd_pair_neg_p256
bwd_pair_neg_p256:
  sub sp, sp, #384
  stp x19, x20, [sp, #64]
  stp x21, x22, [sp, #80]
  stp x23, x24, [sp, #96]
  stp x25, x26, [sp, #112]
  stp x27, x28, [sp, #128]
  stp x29, x30, [sp, #144]
  ldp x19, x28, [x0, #0]
  mov x5, #384
  sub x3, x1, #1
  mul x5, x3, x5
  sub x5, x28, x5
  mov x3, x1
L_bpn_mod3:
  cmp x3, #3
  b.lo L_bpn_mod3_ok
  sub x3, x3, #3
  b L_bpn_mod3
L_bpn_mod3_ok:
  ldp x4, x26, [x0, #16]
  add x27, x4, #64
  ldp x7, x8, [x0, #32]
  ldr x10, [x0, #48]
  mov x11, #32
  str x7, [sp, #0]
  str x11, [sp, #24]
  stp x8, x5, [sp, #32]
  stp x26, x27, [sp, #48]
  stp x28, x3, [sp, #176]
  stp x10, x2, [sp, #208]
L_bpn_y_loop:
  ldp x28, x14, [sp, #176]
  ldr x9, [x19, #176]
  ldr x10, [sp, #208]
  lsr x11, x9, #36
  orr x10, x10, x11
  stp x9, x10, [sp, #8]
  cbnz x14, L_bpn_dispatch
L_bpn_loop:
L_bpn_u0:
  ld64b x8, [x26]
  sub x15, x27, #64
  str x15, [sp, #56]
  ld64b x0, [x15]
  mul x14, x8, x4
  umulh x15, x8, x4
  umulh x16, x9, x4
  umulh x17, x10, x4
  umulh x20, x11, x4
  mul x12, x9, x4
  adds x15, x15, x12
  mul x12, x10, x4
  adcs x16, x16, x12
  mul x12, x11, x4
  adcs x17, x17, x12
  mul x12, x11, x5
  adcs x20, x20, x12
  adc x21, xzr, xzr
  mul x12, x8, x5
  adds x15, x15, x12
  mul x12, x9, x5
  adcs x16, x16, x12
  mul x12, x10, x5
  adcs x17, x17, x12
  umulh x12, x10, x5
  adcs x20, x20, x12
  umulh x12, x11, x5
  adc x21, x21, x12
  umulh x12, x8, x5
  adds x16, x16, x12
  umulh x12, x9, x5
  adcs x17, x17, x12
  mul x12, x10, x6
  adcs x20, x20, x12
  mul x12, x11, x6
  adcs x21, x21, x12
  adc x22, xzr, xzr
  mul x12, x8, x6
  adds x16, x16, x12
  mul x12, x9, x6
  adcs x17, x17, x12
  umulh x12, x9, x6
  adcs x20, x20, x12
  umulh x12, x10, x6
  adcs x21, x21, x12
  umulh x12, x11, x6
  adc x22, x22, x12
  umulh x12, x8, x6
  adds x17, x17, x12
  mul x12, x9, x7
  adcs x20, x20, x12
  mul x12, x10, x7
  adcs x21, x21, x12
  mul x12, x11, x7
  adcs x22, x22, x12
  adc x23, xzr, xzr
  mul x12, x8, x7
  adds x17, x17, x12
  umulh x12, x8, x7
  adcs x20, x20, x12
  umulh x12, x9, x7
  adcs x21, x21, x12
  umulh x12, x10, x7
  adcs x22, x22, x12
  umulh x12, x11, x7
  adc x23, x23, x12
  orr x24, xzr, #0xFFFFFFFF
  orr x25, xzr, #0xFFFFFFFF00000001
  subs x12, x14, x14, lsl #32
  adds x15, x15, x14, lsl #32
  extr x13, x15, x14, #32
  adcs x16, x16, x13
  extr x27, x16, x15, #32
  adcs x17, x17, x27
  adcs x4, x14, x15
  adcs x5, x15, x16
  adcs x6, x16, xzr
  adc x7, xzr, xzr
  adds x17, x17, x12
  extr x29, x17, x16, #32
  lsr x12, x17, #32
  adcs x4, x4, x29
  adcs x5, x5, x12
  adcs x6, x6, x17
  adc x7, x7, x17
  cmp x14, x14, lsl #32
  sbcs x4, x4, x13
  sbcs x5, x5, x27
  sbcs x6, x6, x29
  sbc x7, x7, x12
  adds x4, x4, x20
  adcs x5, x5, x21
  adcs x6, x6, x22
  adcs x7, x7, x23
  b.cc L_bpn_bn_done_0
  adds x4, x4, #1
  sbcs x5, x5, x24
  sbcs x6, x6, xzr
  sbc x7, x7, x25
L_bpn_bn_done_0:
  st64b x4, [x26]
  mul x4, x0, x8
  umulh x5, x0, x8
  umulh x6, x1, x8
  umulh x7, x2, x8
  umulh x14, x3, x8
  mul x12, x1, x8
  adds x5, x5, x12
  mul x12, x2, x8
  adcs x6, x6, x12
  mul x12, x3, x8
  adcs x7, x7, x12
  mul x12, x3, x9
  adcs x14, x14, x12
  adc x15, xzr, xzr
  mul x12, x0, x9
  adds x5, x5, x12
  mul x12, x1, x9
  adcs x6, x6, x12
  mul x12, x2, x9
  adcs x7, x7, x12
  umulh x12, x2, x9
  adcs x14, x14, x12
  umulh x12, x3, x9
  adc x15, x15, x12
  umulh x12, x0, x9
  adds x6, x6, x12
  umulh x12, x1, x9
  adcs x7, x7, x12
  mul x12, x2, x10
  adcs x14, x14, x12
  mul x12, x3, x10
  adcs x15, x15, x12
  adc x16, xzr, xzr
  mul x12, x0, x10
  adds x6, x6, x12
  mul x12, x1, x10
  adcs x7, x7, x12
  umulh x12, x1, x10
  adcs x14, x14, x12
  umulh x12, x2, x10
  adcs x15, x15, x12
  umulh x12, x3, x10
  adc x16, x16, x12
  umulh x12, x0, x10
  adds x7, x7, x12
  mul x12, x1, x11
  adcs x14, x14, x12
  mul x12, x2, x11
  adcs x15, x15, x12
  mul x12, x3, x11
  adcs x16, x16, x12
  adc x17, xzr, xzr
  mul x12, x0, x11
  adds x7, x7, x12
  umulh x12, x0, x11
  adcs x14, x14, x12
  umulh x12, x1, x11
  adcs x15, x15, x12
  umulh x12, x2, x11
  adcs x16, x16, x12
  umulh x12, x3, x11
  adc x17, x17, x12
  subs x10, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x10
  extr x11, x7, x6, #32
  lsr x10, x7, #32
  adcs x2, x2, x11
  adcs x3, x3, x10
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x11
  sbc x13, x13, x10
  adds x20, x2, x14
  adcs x21, x3, x15
  adcs x22, x12, x16
  adcs x23, x13, x17
  b.cc L_bpn_i12_done_0
  adds x20, x20, #1
  sbcs x21, x21, x24
  sbcs x22, x22, xzr
  sbc x23, x23, x25
L_bpn_i12_done_0:
  ldp x0, x1, [x19, #64]
  ldp x2, x3, [x19, #80]
  ldp x4, x5, [x28, #256]
  ldp x6, x7, [x28, #272]
  adds x0, x0, x4
  adcs x1, x1, x5
  adcs x2, x2, x6
  adcs x3, x3, x7
  b.cc L_bpn_tmx2_ok_0
  adds x0, x0, #1
  sbcs x1, x1, x24
  sbcs x2, x2, xzr
  sbc x3, x3, x25
L_bpn_tmx2_ok_0:
  mul x4, x20, x0
  umulh x5, x20, x0
  umulh x6, x21, x0
  umulh x7, x22, x0
  umulh x8, x23, x0
  mul x12, x21, x0
  adds x5, x5, x12
  mul x12, x22, x0
  adcs x6, x6, x12
  mul x12, x23, x0
  adcs x7, x7, x12
  mul x12, x23, x1
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x20, x1
  adds x5, x5, x12
  mul x12, x21, x1
  adcs x6, x6, x12
  mul x12, x22, x1
  adcs x7, x7, x12
  umulh x12, x22, x1
  adcs x8, x8, x12
  umulh x12, x23, x1
  adc x9, x9, x12
  umulh x12, x20, x1
  adds x6, x6, x12
  umulh x12, x21, x1
  adcs x7, x7, x12
  mul x12, x22, x2
  adcs x8, x8, x12
  mul x12, x23, x2
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x20, x2
  adds x6, x6, x12
  mul x12, x21, x2
  adcs x7, x7, x12
  umulh x12, x21, x2
  adcs x8, x8, x12
  umulh x12, x22, x2
  adcs x9, x9, x12
  umulh x12, x23, x2
  adc x10, x10, x12
  umulh x12, x20, x2
  adds x7, x7, x12
  mul x12, x21, x3
  adcs x8, x8, x12
  mul x12, x22, x3
  adcs x9, x9, x12
  mul x12, x23, x3
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x20, x3
  adds x7, x7, x12
  umulh x12, x20, x3
  adcs x8, x8, x12
  umulh x12, x21, x3
  adcs x9, x9, x12
  umulh x12, x22, x3
  adcs x10, x10, x12
  umulh x12, x23, x3
  adc x11, x11, x12
  subs x15, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x15
  extr x14, x7, x6, #32
  lsr x15, x7, #32
  adcs x2, x2, x14
  adcs x3, x3, x15
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x14
  sbc x13, x13, x15
  adds x16, x2, x8
  adcs x17, x3, x9
  adcs x29, x12, x10
  adcs x30, x13, x11
  b.cc L_bpn_i1_done_0
  adds x16, x16, #1
  sbcs x17, x17, x24
  sbcs x29, x29, xzr
  sbc x30, x30, x25
L_bpn_i1_done_0:
  ldr x3, [x28, #288]
  mul x8, x20, x3
  umulh x9, x20, x3
  mul x10, x21, x3
  umulh x11, x21, x3
  adds x9, x9, x10
  mul x10, x22, x3
  umulh x12, x22, x3
  adcs x10, x10, x11
  mul x11, x23, x3
  umulh x13, x23, x3
  adcs x11, x11, x12
  adc x12, x13, xzr
  lsr x14, x8, #32
  subs x15, x8, x8, lsl #32
  sbc x13, x8, x14
  adds x9, x9, x8, lsl #32
  adcs x10, x10, x14
  adcs x11, x11, x15
  adcs x12, x12, x13
  b.cs L_bpn_i2_cred1_0
L_bpn_i2_sub_0:
  subs x9, x16, x9
  sbcs x10, x17, x10
  sbcs x11, x29, x11
  sbcs x12, x30, x12
  b.cs L_bpn_i2_done_0
  subs x9, x9, #1
  adcs x10, x10, x24
  adcs x11, x11, xzr
  adcs x12, x12, x25
  b.cc L_bpn_i2_fold2_0
L_bpn_i2_done_0:
  stp x9, x10, [sp, #224]
  stp x11, x12, [sp, #240]
  ld64b x8, [x28]
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  mul x5, x16, x17
  umulh x6, x16, x17
  umulh x7, x16, x29
  umulh x8, x16, x30
  umulh x9, x17, x30
  umulh x10, x29, x30
  mul x12, x17, x29
  umulh x13, x17, x29
  adds x7, x7, x12
  adcs x8, x8, x13
  adc x9, x9, xzr
  mul x12, x16, x29
  adds x6, x6, x12
  mul x12, x16, x30
  adcs x7, x7, x12
  mul x12, x17, x30
  adcs x8, x8, x12
  mul x12, x29, x30
  adcs x9, x9, x12
  adc x10, x10, xzr
  adds x5, x5, x5
  adcs x6, x6, x6
  adcs x7, x7, x7
  adcs x8, x8, x8
  adcs x9, x9, x9
  adcs x10, x10, x10
  adc x11, xzr, xzr
  mul x4, x16, x16
  umulh x12, x16, x16
  mul x13, x17, x17
  adds x5, x5, x12
  adcs x6, x6, x13
  umulh x12, x17, x17
  mul x13, x29, x29
  adcs x7, x7, x12
  adcs x8, x8, x13
  umulh x12, x29, x29
  mul x13, x30, x30
  adcs x9, x9, x12
  adcs x10, x10, x13
  umulh x12, x30, x30
  adc x11, x11, x12
  subs x15, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x15
  extr x14, x7, x6, #32
  lsr x15, x7, #32
  adcs x2, x2, x14
  adcs x3, x3, x15
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x14
  sbc x13, x13, x15
  adds x16, x2, x8
  adcs x17, x3, x9
  adcs x29, x12, x10
  adcs x30, x13, x11
  adc x7, xzr, xzr
  add x0, x28, #64
  ld64b x8, [x0]
  extr x15, x7, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x4, x4, x20
  adcs x5, x5, x21
  adc x6, x6, x22
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x14, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  add x7, x19, x13, lsl #6
  ld64b x8, [x7]
  ld64b x20, [x19]
  umulh x11, x0, x23
  mul x12, x0, x24
  umulh x13, x0, x24
  mul x14, x0, x25
  umulh x15, x0, x25
  mul x16, x0, x26
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x1, x22
  mul x12, x1, x23
  umulh x13, x1, x23
  mul x14, x1, x24
  umulh x15, x1, x24
  mul x16, x1, x25
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x2, x21
  mul x12, x2, x22
  umulh x13, x2, x22
  mul x14, x2, x23
  umulh x15, x2, x23
  mul x16, x2, x24
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x3, x20
  mul x12, x3, x21
  umulh x13, x3, x21
  mul x14, x3, x22
  umulh x15, x3, x22
  mul x16, x3, x23
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  ld64b x20, [sp]
  ldp x13, x7, [x28, #296]
  subs x1, x4, x8
  sbcs x0, x5, x9
  sbc x2, x6, x10
  bfi x1, x13, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnp_x1_0
L_flnp_ret_x1_0:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  adds x1, x4, x8
  adcs x0, x5, x9
  adc x2, x6, x10
  bfi x1, x7, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnm_x1_0
L_flnm_ret_x1_0:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  ldp x16, x17, [sp, #224]
  ldp x29, x30, [sp, #240]
  add x0, x28, #128
  ld64b x8, [x0]
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  mul x5, x16, x17
  umulh x6, x16, x17
  umulh x7, x16, x29
  umulh x8, x16, x30
  umulh x9, x17, x30
  umulh x10, x29, x30
  mul x12, x17, x29
  umulh x13, x17, x29
  adds x7, x7, x12
  adcs x8, x8, x13
  adc x9, x9, xzr
  mul x12, x16, x29
  adds x6, x6, x12
  mul x12, x16, x30
  adcs x7, x7, x12
  mul x12, x17, x30
  adcs x8, x8, x12
  mul x12, x29, x30
  adcs x9, x9, x12
  adc x10, x10, xzr
  adds x5, x5, x5
  adcs x6, x6, x6
  adcs x7, x7, x7
  adcs x8, x8, x8
  adcs x9, x9, x9
  adcs x10, x10, x10
  adc x11, xzr, xzr
  mul x4, x16, x16
  umulh x12, x16, x16
  mul x13, x17, x17
  adds x5, x5, x12
  adcs x6, x6, x13
  umulh x12, x17, x17
  mul x13, x29, x29
  adcs x7, x7, x12
  adcs x8, x8, x13
  umulh x12, x29, x29
  mul x13, x30, x30
  adcs x9, x9, x12
  adcs x10, x10, x13
  umulh x12, x30, x30
  adc x11, x11, x12
  subs x15, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x15
  extr x14, x7, x6, #32
  lsr x15, x7, #32
  adcs x2, x2, x14
  adcs x3, x3, x15
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x14
  sbc x13, x13, x15
  adds x16, x2, x8
  adcs x17, x3, x9
  adcs x29, x12, x10
  adcs x30, x13, x11
  adc x7, xzr, xzr
  add x0, x28, #192
  ld64b x8, [x0]
  extr x15, x7, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x4, x4, x20
  adcs x5, x5, x21
  adc x6, x6, x22
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x14, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  add x7, x19, x13, lsl #6
  ld64b x8, [x7]
  ld64b x20, [x19]
  umulh x11, x0, x23
  mul x12, x0, x24
  umulh x13, x0, x24
  mul x14, x0, x25
  umulh x15, x0, x25
  mul x16, x0, x26
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x1, x22
  mul x12, x1, x23
  umulh x13, x1, x23
  mul x14, x1, x24
  umulh x15, x1, x24
  mul x16, x1, x25
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x2, x21
  mul x12, x2, x22
  umulh x13, x2, x22
  mul x14, x2, x23
  umulh x15, x2, x23
  mul x16, x2, x24
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x3, x20
  mul x12, x3, x21
  umulh x13, x3, x21
  mul x14, x3, x22
  umulh x15, x3, x22
  mul x16, x3, x23
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  ld64b x20, [sp]
  ldp x13, x7, [x28, #312]
  subs x1, x4, x8
  sbcs x0, x5, x9
  sbc x2, x6, x10
  bfi x1, x13, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnp_x2_0
L_flnp_ret_x2_0:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  adds x1, x4, x8
  adcs x0, x5, x9
  adc x2, x6, x10
  bfi x1, x7, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnm_x2_0
L_flnm_ret_x2_0:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  sub x28, x28, #384
L_bpn_u1:
  ld64b x8, [x26]
  sub x15, x27, #64
  str x15, [sp, #56]
  ld64b x0, [x15]
  mul x14, x8, x4
  umulh x15, x8, x4
  umulh x16, x9, x4
  umulh x17, x10, x4
  umulh x20, x11, x4
  mul x12, x9, x4
  adds x15, x15, x12
  mul x12, x10, x4
  adcs x16, x16, x12
  mul x12, x11, x4
  adcs x17, x17, x12
  mul x12, x11, x5
  adcs x20, x20, x12
  adc x21, xzr, xzr
  mul x12, x8, x5
  adds x15, x15, x12
  mul x12, x9, x5
  adcs x16, x16, x12
  mul x12, x10, x5
  adcs x17, x17, x12
  umulh x12, x10, x5
  adcs x20, x20, x12
  umulh x12, x11, x5
  adc x21, x21, x12
  umulh x12, x8, x5
  adds x16, x16, x12
  umulh x12, x9, x5
  adcs x17, x17, x12
  mul x12, x10, x6
  adcs x20, x20, x12
  mul x12, x11, x6
  adcs x21, x21, x12
  adc x22, xzr, xzr
  mul x12, x8, x6
  adds x16, x16, x12
  mul x12, x9, x6
  adcs x17, x17, x12
  umulh x12, x9, x6
  adcs x20, x20, x12
  umulh x12, x10, x6
  adcs x21, x21, x12
  umulh x12, x11, x6
  adc x22, x22, x12
  umulh x12, x8, x6
  adds x17, x17, x12
  mul x12, x9, x7
  adcs x20, x20, x12
  mul x12, x10, x7
  adcs x21, x21, x12
  mul x12, x11, x7
  adcs x22, x22, x12
  adc x23, xzr, xzr
  mul x12, x8, x7
  adds x17, x17, x12
  umulh x12, x8, x7
  adcs x20, x20, x12
  umulh x12, x9, x7
  adcs x21, x21, x12
  umulh x12, x10, x7
  adcs x22, x22, x12
  umulh x12, x11, x7
  adc x23, x23, x12
  orr x24, xzr, #0xFFFFFFFF
  orr x25, xzr, #0xFFFFFFFF00000001
  subs x12, x14, x14, lsl #32
  adds x15, x15, x14, lsl #32
  extr x13, x15, x14, #32
  adcs x16, x16, x13
  extr x27, x16, x15, #32
  adcs x17, x17, x27
  adcs x4, x14, x15
  adcs x5, x15, x16
  adcs x6, x16, xzr
  adc x7, xzr, xzr
  adds x17, x17, x12
  extr x29, x17, x16, #32
  lsr x12, x17, #32
  adcs x4, x4, x29
  adcs x5, x5, x12
  adcs x6, x6, x17
  adc x7, x7, x17
  cmp x14, x14, lsl #32
  sbcs x4, x4, x13
  sbcs x5, x5, x27
  sbcs x6, x6, x29
  sbc x7, x7, x12
  adds x4, x4, x20
  adcs x5, x5, x21
  adcs x6, x6, x22
  adcs x7, x7, x23
  b.cc L_bpn_bn_done_1
  adds x4, x4, #1
  sbcs x5, x5, x24
  sbcs x6, x6, xzr
  sbc x7, x7, x25
L_bpn_bn_done_1:
  st64b x4, [x26]
  mul x4, x0, x8
  umulh x5, x0, x8
  umulh x6, x1, x8
  umulh x7, x2, x8
  umulh x14, x3, x8
  mul x12, x1, x8
  adds x5, x5, x12
  mul x12, x2, x8
  adcs x6, x6, x12
  mul x12, x3, x8
  adcs x7, x7, x12
  mul x12, x3, x9
  adcs x14, x14, x12
  adc x15, xzr, xzr
  mul x12, x0, x9
  adds x5, x5, x12
  mul x12, x1, x9
  adcs x6, x6, x12
  mul x12, x2, x9
  adcs x7, x7, x12
  umulh x12, x2, x9
  adcs x14, x14, x12
  umulh x12, x3, x9
  adc x15, x15, x12
  umulh x12, x0, x9
  adds x6, x6, x12
  umulh x12, x1, x9
  adcs x7, x7, x12
  mul x12, x2, x10
  adcs x14, x14, x12
  mul x12, x3, x10
  adcs x15, x15, x12
  adc x16, xzr, xzr
  mul x12, x0, x10
  adds x6, x6, x12
  mul x12, x1, x10
  adcs x7, x7, x12
  umulh x12, x1, x10
  adcs x14, x14, x12
  umulh x12, x2, x10
  adcs x15, x15, x12
  umulh x12, x3, x10
  adc x16, x16, x12
  umulh x12, x0, x10
  adds x7, x7, x12
  mul x12, x1, x11
  adcs x14, x14, x12
  mul x12, x2, x11
  adcs x15, x15, x12
  mul x12, x3, x11
  adcs x16, x16, x12
  adc x17, xzr, xzr
  mul x12, x0, x11
  adds x7, x7, x12
  umulh x12, x0, x11
  adcs x14, x14, x12
  umulh x12, x1, x11
  adcs x15, x15, x12
  umulh x12, x2, x11
  adcs x16, x16, x12
  umulh x12, x3, x11
  adc x17, x17, x12
  subs x10, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x10
  extr x11, x7, x6, #32
  lsr x10, x7, #32
  adcs x2, x2, x11
  adcs x3, x3, x10
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x11
  sbc x13, x13, x10
  adds x20, x2, x14
  adcs x21, x3, x15
  adcs x22, x12, x16
  adcs x23, x13, x17
  b.cc L_bpn_i12_done_1
  adds x20, x20, #1
  sbcs x21, x21, x24
  sbcs x22, x22, xzr
  sbc x23, x23, x25
L_bpn_i12_done_1:
  ldp x0, x1, [x19, #64]
  ldp x2, x3, [x19, #80]
  ldp x4, x5, [x28, #256]
  ldp x6, x7, [x28, #272]
  adds x0, x0, x4
  adcs x1, x1, x5
  adcs x2, x2, x6
  adcs x3, x3, x7
  b.cc L_bpn_tmx2_ok_1
  adds x0, x0, #1
  sbcs x1, x1, x24
  sbcs x2, x2, xzr
  sbc x3, x3, x25
L_bpn_tmx2_ok_1:
  mul x4, x20, x0
  umulh x5, x20, x0
  umulh x6, x21, x0
  umulh x7, x22, x0
  umulh x8, x23, x0
  mul x12, x21, x0
  adds x5, x5, x12
  mul x12, x22, x0
  adcs x6, x6, x12
  mul x12, x23, x0
  adcs x7, x7, x12
  mul x12, x23, x1
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x20, x1
  adds x5, x5, x12
  mul x12, x21, x1
  adcs x6, x6, x12
  mul x12, x22, x1
  adcs x7, x7, x12
  umulh x12, x22, x1
  adcs x8, x8, x12
  umulh x12, x23, x1
  adc x9, x9, x12
  umulh x12, x20, x1
  adds x6, x6, x12
  umulh x12, x21, x1
  adcs x7, x7, x12
  mul x12, x22, x2
  adcs x8, x8, x12
  mul x12, x23, x2
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x20, x2
  adds x6, x6, x12
  mul x12, x21, x2
  adcs x7, x7, x12
  umulh x12, x21, x2
  adcs x8, x8, x12
  umulh x12, x22, x2
  adcs x9, x9, x12
  umulh x12, x23, x2
  adc x10, x10, x12
  umulh x12, x20, x2
  adds x7, x7, x12
  mul x12, x21, x3
  adcs x8, x8, x12
  mul x12, x22, x3
  adcs x9, x9, x12
  mul x12, x23, x3
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x20, x3
  adds x7, x7, x12
  umulh x12, x20, x3
  adcs x8, x8, x12
  umulh x12, x21, x3
  adcs x9, x9, x12
  umulh x12, x22, x3
  adcs x10, x10, x12
  umulh x12, x23, x3
  adc x11, x11, x12
  subs x15, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x15
  extr x14, x7, x6, #32
  lsr x15, x7, #32
  adcs x2, x2, x14
  adcs x3, x3, x15
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x14
  sbc x13, x13, x15
  adds x16, x2, x8
  adcs x17, x3, x9
  adcs x29, x12, x10
  adcs x30, x13, x11
  b.cc L_bpn_i1_done_1
  adds x16, x16, #1
  sbcs x17, x17, x24
  sbcs x29, x29, xzr
  sbc x30, x30, x25
L_bpn_i1_done_1:
  ldr x3, [x28, #288]
  mul x8, x20, x3
  umulh x9, x20, x3
  mul x10, x21, x3
  umulh x11, x21, x3
  adds x9, x9, x10
  mul x10, x22, x3
  umulh x12, x22, x3
  adcs x10, x10, x11
  mul x11, x23, x3
  umulh x13, x23, x3
  adcs x11, x11, x12
  adc x12, x13, xzr
  lsr x14, x8, #32
  subs x15, x8, x8, lsl #32
  sbc x13, x8, x14
  adds x9, x9, x8, lsl #32
  adcs x10, x10, x14
  adcs x11, x11, x15
  adcs x12, x12, x13
  b.cs L_bpn_i2_cred1_1
L_bpn_i2_sub_1:
  subs x9, x16, x9
  sbcs x10, x17, x10
  sbcs x11, x29, x11
  sbcs x12, x30, x12
  b.cs L_bpn_i2_done_1
  subs x9, x9, #1
  adcs x10, x10, x24
  adcs x11, x11, xzr
  adcs x12, x12, x25
  b.cc L_bpn_i2_fold2_1
L_bpn_i2_done_1:
  stp x9, x10, [sp, #224]
  stp x11, x12, [sp, #240]
  ld64b x8, [x28]
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  mul x5, x16, x17
  umulh x6, x16, x17
  umulh x7, x16, x29
  umulh x8, x16, x30
  umulh x9, x17, x30
  umulh x10, x29, x30
  mul x12, x17, x29
  umulh x13, x17, x29
  adds x7, x7, x12
  adcs x8, x8, x13
  adc x9, x9, xzr
  mul x12, x16, x29
  adds x6, x6, x12
  mul x12, x16, x30
  adcs x7, x7, x12
  mul x12, x17, x30
  adcs x8, x8, x12
  mul x12, x29, x30
  adcs x9, x9, x12
  adc x10, x10, xzr
  adds x5, x5, x5
  adcs x6, x6, x6
  adcs x7, x7, x7
  adcs x8, x8, x8
  adcs x9, x9, x9
  adcs x10, x10, x10
  adc x11, xzr, xzr
  mul x4, x16, x16
  umulh x12, x16, x16
  mul x13, x17, x17
  adds x5, x5, x12
  adcs x6, x6, x13
  umulh x12, x17, x17
  mul x13, x29, x29
  adcs x7, x7, x12
  adcs x8, x8, x13
  umulh x12, x29, x29
  mul x13, x30, x30
  adcs x9, x9, x12
  adcs x10, x10, x13
  umulh x12, x30, x30
  adc x11, x11, x12
  subs x15, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x15
  extr x14, x7, x6, #32
  lsr x15, x7, #32
  adcs x2, x2, x14
  adcs x3, x3, x15
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x14
  sbc x13, x13, x15
  adds x16, x2, x8
  adcs x17, x3, x9
  adcs x29, x12, x10
  adcs x30, x13, x11
  adc x7, xzr, xzr
  add x0, x28, #64
  ld64b x8, [x0]
  extr x15, x7, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x4, x4, x20
  adcs x5, x5, x21
  adc x6, x6, x22
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x14, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  add x7, x19, x13, lsl #6
  ld64b x8, [x7]
  ld64b x20, [x19]
  umulh x11, x0, x23
  mul x12, x0, x24
  umulh x13, x0, x24
  mul x14, x0, x25
  umulh x15, x0, x25
  mul x16, x0, x26
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x1, x22
  mul x12, x1, x23
  umulh x13, x1, x23
  mul x14, x1, x24
  umulh x15, x1, x24
  mul x16, x1, x25
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x2, x21
  mul x12, x2, x22
  umulh x13, x2, x22
  mul x14, x2, x23
  umulh x15, x2, x23
  mul x16, x2, x24
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x3, x20
  mul x12, x3, x21
  umulh x13, x3, x21
  mul x14, x3, x22
  umulh x15, x3, x22
  mul x16, x3, x23
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  ld64b x20, [sp]
  ldp x13, x7, [x28, #296]
  subs x1, x4, x8
  sbcs x0, x5, x9
  sbc x2, x6, x10
  bfi x1, x13, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnp_x1_1
L_flnp_ret_x1_1:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  adds x1, x4, x8
  adcs x0, x5, x9
  adc x2, x6, x10
  bfi x1, x7, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnm_x1_1
L_flnm_ret_x1_1:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  ldp x16, x17, [sp, #224]
  ldp x29, x30, [sp, #240]
  add x0, x28, #128
  ld64b x8, [x0]
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  mul x5, x16, x17
  umulh x6, x16, x17
  umulh x7, x16, x29
  umulh x8, x16, x30
  umulh x9, x17, x30
  umulh x10, x29, x30
  mul x12, x17, x29
  umulh x13, x17, x29
  adds x7, x7, x12
  adcs x8, x8, x13
  adc x9, x9, xzr
  mul x12, x16, x29
  adds x6, x6, x12
  mul x12, x16, x30
  adcs x7, x7, x12
  mul x12, x17, x30
  adcs x8, x8, x12
  mul x12, x29, x30
  adcs x9, x9, x12
  adc x10, x10, xzr
  adds x5, x5, x5
  adcs x6, x6, x6
  adcs x7, x7, x7
  adcs x8, x8, x8
  adcs x9, x9, x9
  adcs x10, x10, x10
  adc x11, xzr, xzr
  mul x4, x16, x16
  umulh x12, x16, x16
  mul x13, x17, x17
  adds x5, x5, x12
  adcs x6, x6, x13
  umulh x12, x17, x17
  mul x13, x29, x29
  adcs x7, x7, x12
  adcs x8, x8, x13
  umulh x12, x29, x29
  mul x13, x30, x30
  adcs x9, x9, x12
  adcs x10, x10, x13
  umulh x12, x30, x30
  adc x11, x11, x12
  subs x15, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x15
  extr x14, x7, x6, #32
  lsr x15, x7, #32
  adcs x2, x2, x14
  adcs x3, x3, x15
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x14
  sbc x13, x13, x15
  adds x16, x2, x8
  adcs x17, x3, x9
  adcs x29, x12, x10
  adcs x30, x13, x11
  adc x7, xzr, xzr
  add x0, x28, #192
  ld64b x8, [x0]
  extr x15, x7, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x4, x4, x20
  adcs x5, x5, x21
  adc x6, x6, x22
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x14, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  add x7, x19, x13, lsl #6
  ld64b x8, [x7]
  ld64b x20, [x19]
  umulh x11, x0, x23
  mul x12, x0, x24
  umulh x13, x0, x24
  mul x14, x0, x25
  umulh x15, x0, x25
  mul x16, x0, x26
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x1, x22
  mul x12, x1, x23
  umulh x13, x1, x23
  mul x14, x1, x24
  umulh x15, x1, x24
  mul x16, x1, x25
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x2, x21
  mul x12, x2, x22
  umulh x13, x2, x22
  mul x14, x2, x23
  umulh x15, x2, x23
  mul x16, x2, x24
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x3, x20
  mul x12, x3, x21
  umulh x13, x3, x21
  mul x14, x3, x22
  umulh x15, x3, x22
  mul x16, x3, x23
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  ld64b x20, [sp]
  ldp x13, x7, [x28, #312]
  subs x1, x4, x8
  sbcs x0, x5, x9
  sbc x2, x6, x10
  bfi x1, x13, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnp_x2_1
L_flnp_ret_x2_1:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  adds x1, x4, x8
  adcs x0, x5, x9
  adc x2, x6, x10
  bfi x1, x7, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnm_x2_1
L_flnm_ret_x2_1:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  sub x28, x28, #384
L_bpn_u2:
  ld64b x8, [x26]
  sub x15, x27, #64
  str x15, [sp, #56]
  ld64b x0, [x15]
  mul x14, x8, x4
  umulh x15, x8, x4
  umulh x16, x9, x4
  umulh x17, x10, x4
  umulh x20, x11, x4
  mul x12, x9, x4
  adds x15, x15, x12
  mul x12, x10, x4
  adcs x16, x16, x12
  mul x12, x11, x4
  adcs x17, x17, x12
  mul x12, x11, x5
  adcs x20, x20, x12
  adc x21, xzr, xzr
  mul x12, x8, x5
  adds x15, x15, x12
  mul x12, x9, x5
  adcs x16, x16, x12
  mul x12, x10, x5
  adcs x17, x17, x12
  umulh x12, x10, x5
  adcs x20, x20, x12
  umulh x12, x11, x5
  adc x21, x21, x12
  umulh x12, x8, x5
  adds x16, x16, x12
  umulh x12, x9, x5
  adcs x17, x17, x12
  mul x12, x10, x6
  adcs x20, x20, x12
  mul x12, x11, x6
  adcs x21, x21, x12
  adc x22, xzr, xzr
  mul x12, x8, x6
  adds x16, x16, x12
  mul x12, x9, x6
  adcs x17, x17, x12
  umulh x12, x9, x6
  adcs x20, x20, x12
  umulh x12, x10, x6
  adcs x21, x21, x12
  umulh x12, x11, x6
  adc x22, x22, x12
  umulh x12, x8, x6
  adds x17, x17, x12
  mul x12, x9, x7
  adcs x20, x20, x12
  mul x12, x10, x7
  adcs x21, x21, x12
  mul x12, x11, x7
  adcs x22, x22, x12
  adc x23, xzr, xzr
  mul x12, x8, x7
  adds x17, x17, x12
  umulh x12, x8, x7
  adcs x20, x20, x12
  umulh x12, x9, x7
  adcs x21, x21, x12
  umulh x12, x10, x7
  adcs x22, x22, x12
  umulh x12, x11, x7
  adc x23, x23, x12
  orr x24, xzr, #0xFFFFFFFF
  orr x25, xzr, #0xFFFFFFFF00000001
  subs x12, x14, x14, lsl #32
  adds x15, x15, x14, lsl #32
  extr x13, x15, x14, #32
  adcs x16, x16, x13
  extr x27, x16, x15, #32
  adcs x17, x17, x27
  adcs x4, x14, x15
  adcs x5, x15, x16
  adcs x6, x16, xzr
  adc x7, xzr, xzr
  adds x17, x17, x12
  extr x29, x17, x16, #32
  lsr x12, x17, #32
  adcs x4, x4, x29
  adcs x5, x5, x12
  adcs x6, x6, x17
  adc x7, x7, x17
  cmp x14, x14, lsl #32
  sbcs x4, x4, x13
  sbcs x5, x5, x27
  sbcs x6, x6, x29
  sbc x7, x7, x12
  adds x4, x4, x20
  adcs x5, x5, x21
  adcs x6, x6, x22
  adcs x7, x7, x23
  b.cc L_bpn_bn_done_2
  adds x4, x4, #1
  sbcs x5, x5, x24
  sbcs x6, x6, xzr
  sbc x7, x7, x25
L_bpn_bn_done_2:
  st64b x4, [x26]
  mul x4, x0, x8
  umulh x5, x0, x8
  umulh x6, x1, x8
  umulh x7, x2, x8
  umulh x14, x3, x8
  mul x12, x1, x8
  adds x5, x5, x12
  mul x12, x2, x8
  adcs x6, x6, x12
  mul x12, x3, x8
  adcs x7, x7, x12
  mul x12, x3, x9
  adcs x14, x14, x12
  adc x15, xzr, xzr
  mul x12, x0, x9
  adds x5, x5, x12
  mul x12, x1, x9
  adcs x6, x6, x12
  mul x12, x2, x9
  adcs x7, x7, x12
  umulh x12, x2, x9
  adcs x14, x14, x12
  umulh x12, x3, x9
  adc x15, x15, x12
  umulh x12, x0, x9
  adds x6, x6, x12
  umulh x12, x1, x9
  adcs x7, x7, x12
  mul x12, x2, x10
  adcs x14, x14, x12
  mul x12, x3, x10
  adcs x15, x15, x12
  adc x16, xzr, xzr
  mul x12, x0, x10
  adds x6, x6, x12
  mul x12, x1, x10
  adcs x7, x7, x12
  umulh x12, x1, x10
  adcs x14, x14, x12
  umulh x12, x2, x10
  adcs x15, x15, x12
  umulh x12, x3, x10
  adc x16, x16, x12
  umulh x12, x0, x10
  adds x7, x7, x12
  mul x12, x1, x11
  adcs x14, x14, x12
  mul x12, x2, x11
  adcs x15, x15, x12
  mul x12, x3, x11
  adcs x16, x16, x12
  adc x17, xzr, xzr
  mul x12, x0, x11
  adds x7, x7, x12
  umulh x12, x0, x11
  adcs x14, x14, x12
  umulh x12, x1, x11
  adcs x15, x15, x12
  umulh x12, x2, x11
  adcs x16, x16, x12
  umulh x12, x3, x11
  adc x17, x17, x12
  subs x10, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x10
  extr x11, x7, x6, #32
  lsr x10, x7, #32
  adcs x2, x2, x11
  adcs x3, x3, x10
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x11
  sbc x13, x13, x10
  adds x20, x2, x14
  adcs x21, x3, x15
  adcs x22, x12, x16
  adcs x23, x13, x17
  b.cc L_bpn_i12_done_2
  adds x20, x20, #1
  sbcs x21, x21, x24
  sbcs x22, x22, xzr
  sbc x23, x23, x25
L_bpn_i12_done_2:
  ldp x0, x1, [x19, #64]
  ldp x2, x3, [x19, #80]
  ldp x4, x5, [x28, #256]
  ldp x6, x7, [x28, #272]
  adds x0, x0, x4
  adcs x1, x1, x5
  adcs x2, x2, x6
  adcs x3, x3, x7
  b.cc L_bpn_tmx2_ok_2
  adds x0, x0, #1
  sbcs x1, x1, x24
  sbcs x2, x2, xzr
  sbc x3, x3, x25
L_bpn_tmx2_ok_2:
  mul x4, x20, x0
  umulh x5, x20, x0
  umulh x6, x21, x0
  umulh x7, x22, x0
  umulh x8, x23, x0
  mul x12, x21, x0
  adds x5, x5, x12
  mul x12, x22, x0
  adcs x6, x6, x12
  mul x12, x23, x0
  adcs x7, x7, x12
  mul x12, x23, x1
  adcs x8, x8, x12
  adc x9, xzr, xzr
  mul x12, x20, x1
  adds x5, x5, x12
  mul x12, x21, x1
  adcs x6, x6, x12
  mul x12, x22, x1
  adcs x7, x7, x12
  umulh x12, x22, x1
  adcs x8, x8, x12
  umulh x12, x23, x1
  adc x9, x9, x12
  umulh x12, x20, x1
  adds x6, x6, x12
  umulh x12, x21, x1
  adcs x7, x7, x12
  mul x12, x22, x2
  adcs x8, x8, x12
  mul x12, x23, x2
  adcs x9, x9, x12
  adc x10, xzr, xzr
  mul x12, x20, x2
  adds x6, x6, x12
  mul x12, x21, x2
  adcs x7, x7, x12
  umulh x12, x21, x2
  adcs x8, x8, x12
  umulh x12, x22, x2
  adcs x9, x9, x12
  umulh x12, x23, x2
  adc x10, x10, x12
  umulh x12, x20, x2
  adds x7, x7, x12
  mul x12, x21, x3
  adcs x8, x8, x12
  mul x12, x22, x3
  adcs x9, x9, x12
  mul x12, x23, x3
  adcs x10, x10, x12
  adc x11, xzr, xzr
  mul x12, x20, x3
  adds x7, x7, x12
  umulh x12, x20, x3
  adcs x8, x8, x12
  umulh x12, x21, x3
  adcs x9, x9, x12
  umulh x12, x22, x3
  adcs x10, x10, x12
  umulh x12, x23, x3
  adc x11, x11, x12
  subs x15, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x15
  extr x14, x7, x6, #32
  lsr x15, x7, #32
  adcs x2, x2, x14
  adcs x3, x3, x15
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x14
  sbc x13, x13, x15
  adds x16, x2, x8
  adcs x17, x3, x9
  adcs x29, x12, x10
  adcs x30, x13, x11
  b.cc L_bpn_i1_done_2
  adds x16, x16, #1
  sbcs x17, x17, x24
  sbcs x29, x29, xzr
  sbc x30, x30, x25
L_bpn_i1_done_2:
  ldr x3, [x28, #288]
  mul x8, x20, x3
  umulh x9, x20, x3
  mul x10, x21, x3
  umulh x11, x21, x3
  adds x9, x9, x10
  mul x10, x22, x3
  umulh x12, x22, x3
  adcs x10, x10, x11
  mul x11, x23, x3
  umulh x13, x23, x3
  adcs x11, x11, x12
  adc x12, x13, xzr
  lsr x14, x8, #32
  subs x15, x8, x8, lsl #32
  sbc x13, x8, x14
  adds x9, x9, x8, lsl #32
  adcs x10, x10, x14
  adcs x11, x11, x15
  adcs x12, x12, x13
  b.cs L_bpn_i2_cred1_2
L_bpn_i2_sub_2:
  subs x9, x16, x9
  sbcs x10, x17, x10
  sbcs x11, x29, x11
  sbcs x12, x30, x12
  b.cs L_bpn_i2_done_2
  subs x9, x9, #1
  adcs x10, x10, x24
  adcs x11, x11, xzr
  adcs x12, x12, x25
  b.cc L_bpn_i2_fold2_2
L_bpn_i2_done_2:
  stp x9, x10, [sp, #224]
  stp x11, x12, [sp, #240]
  ld64b x8, [x28]
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  mul x5, x16, x17
  umulh x6, x16, x17
  umulh x7, x16, x29
  umulh x8, x16, x30
  umulh x9, x17, x30
  umulh x10, x29, x30
  mul x12, x17, x29
  umulh x13, x17, x29
  adds x7, x7, x12
  adcs x8, x8, x13
  adc x9, x9, xzr
  mul x12, x16, x29
  adds x6, x6, x12
  mul x12, x16, x30
  adcs x7, x7, x12
  mul x12, x17, x30
  adcs x8, x8, x12
  mul x12, x29, x30
  adcs x9, x9, x12
  adc x10, x10, xzr
  adds x5, x5, x5
  adcs x6, x6, x6
  adcs x7, x7, x7
  adcs x8, x8, x8
  adcs x9, x9, x9
  adcs x10, x10, x10
  adc x11, xzr, xzr
  mul x4, x16, x16
  umulh x12, x16, x16
  mul x13, x17, x17
  adds x5, x5, x12
  adcs x6, x6, x13
  umulh x12, x17, x17
  mul x13, x29, x29
  adcs x7, x7, x12
  adcs x8, x8, x13
  umulh x12, x29, x29
  mul x13, x30, x30
  adcs x9, x9, x12
  adcs x10, x10, x13
  umulh x12, x30, x30
  adc x11, x11, x12
  subs x15, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x15
  extr x14, x7, x6, #32
  lsr x15, x7, #32
  adcs x2, x2, x14
  adcs x3, x3, x15
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x14
  sbc x13, x13, x15
  adds x16, x2, x8
  adcs x17, x3, x9
  adcs x29, x12, x10
  adcs x30, x13, x11
  adc x7, xzr, xzr
  add x0, x28, #64
  ld64b x8, [x0]
  extr x15, x7, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x4, x4, x20
  adcs x5, x5, x21
  adc x6, x6, x22
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x14, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  add x7, x19, x13, lsl #6
  ld64b x8, [x7]
  ld64b x20, [x19]
  umulh x11, x0, x23
  mul x12, x0, x24
  umulh x13, x0, x24
  mul x14, x0, x25
  umulh x15, x0, x25
  mul x16, x0, x26
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x1, x22
  mul x12, x1, x23
  umulh x13, x1, x23
  mul x14, x1, x24
  umulh x15, x1, x24
  mul x16, x1, x25
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x2, x21
  mul x12, x2, x22
  umulh x13, x2, x22
  mul x14, x2, x23
  umulh x15, x2, x23
  mul x16, x2, x24
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x3, x20
  mul x12, x3, x21
  umulh x13, x3, x21
  mul x14, x3, x22
  umulh x15, x3, x22
  mul x16, x3, x23
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  ld64b x20, [sp]
  ldp x13, x7, [x28, #296]
  subs x1, x4, x8
  sbcs x0, x5, x9
  sbc x2, x6, x10
  bfi x1, x13, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnp_x1_2
L_flnp_ret_x1_2:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  adds x1, x4, x8
  adcs x0, x5, x9
  adc x2, x6, x10
  bfi x1, x7, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnm_x1_2
L_flnm_ret_x1_2:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  ldp x16, x17, [sp, #224]
  ldp x29, x30, [sp, #240]
  add x0, x28, #128
  ld64b x8, [x0]
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  lsr x15, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x20, x20, x0
  adcs x21, x21, x1
  adc x22, x22, x2
  mul x5, x16, x17
  umulh x6, x16, x17
  umulh x7, x16, x29
  umulh x8, x16, x30
  umulh x9, x17, x30
  umulh x10, x29, x30
  mul x12, x17, x29
  umulh x13, x17, x29
  adds x7, x7, x12
  adcs x8, x8, x13
  adc x9, x9, xzr
  mul x12, x16, x29
  adds x6, x6, x12
  mul x12, x16, x30
  adcs x7, x7, x12
  mul x12, x17, x30
  adcs x8, x8, x12
  mul x12, x29, x30
  adcs x9, x9, x12
  adc x10, x10, xzr
  adds x5, x5, x5
  adcs x6, x6, x6
  adcs x7, x7, x7
  adcs x8, x8, x8
  adcs x9, x9, x9
  adcs x10, x10, x10
  adc x11, xzr, xzr
  mul x4, x16, x16
  umulh x12, x16, x16
  mul x13, x17, x17
  adds x5, x5, x12
  adcs x6, x6, x13
  umulh x12, x17, x17
  mul x13, x29, x29
  adcs x7, x7, x12
  adcs x8, x8, x13
  umulh x12, x29, x29
  mul x13, x30, x30
  adcs x9, x9, x12
  adcs x10, x10, x13
  umulh x12, x30, x30
  adc x11, x11, x12
  subs x15, x4, x4, lsl #32
  adds x5, x5, x4, lsl #32
  extr x0, x5, x4, #32
  adcs x6, x6, x0
  extr x1, x6, x5, #32
  adcs x7, x7, x1
  adcs x2, x4, x5
  adcs x3, x5, x6
  adcs x12, x6, xzr
  adc x13, xzr, xzr
  adds x7, x7, x15
  extr x14, x7, x6, #32
  lsr x15, x7, #32
  adcs x2, x2, x14
  adcs x3, x3, x15
  adcs x12, x12, x7
  adc x13, x13, x7
  cmp x4, x4, lsl #32
  sbcs x2, x2, x0
  sbcs x3, x3, x1
  sbcs x12, x12, x14
  sbc x13, x13, x15
  adds x16, x2, x8
  adcs x17, x3, x9
  adcs x29, x12, x10
  adcs x30, x13, x11
  adc x7, xzr, xzr
  add x0, x28, #192
  ld64b x8, [x0]
  extr x15, x7, x30, #22
  add x15, x13, x15, lsl #6
  ld64b x0, [x15]
  adds x4, x4, x20
  adcs x5, x5, x21
  adc x6, x6, x22
  and x15, x16, #0x7FFFFFFFFFF
  add x15, x8, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x14, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x17, x16, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x9, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  lsr x15, x17, #22
  add x15, x10, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  and x15, x29, #0x7FFFFFFFFFF
  add x15, x11, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  extr x15, x30, x29, #43
  and x15, x15, #0x7FFFFFFFFFF
  add x15, x12, x15, lsl #6
  ld64b x20, [x15]
  adds x0, x0, x20
  adcs x1, x1, x21
  adcs x2, x2, x22
  adcs x3, x3, x23
  adc x13, x13, xzr
  adds x4, x4, x24
  adcs x5, x5, x25
  adc x6, x6, x26
  add x7, x19, x13, lsl #6
  ld64b x8, [x7]
  ld64b x20, [x19]
  umulh x11, x0, x23
  mul x12, x0, x24
  umulh x13, x0, x24
  mul x14, x0, x25
  umulh x15, x0, x25
  mul x16, x0, x26
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x1, x22
  mul x12, x1, x23
  umulh x13, x1, x23
  mul x14, x1, x24
  umulh x15, x1, x24
  mul x16, x1, x25
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x2, x21
  mul x12, x2, x22
  umulh x13, x2, x22
  mul x14, x2, x23
  umulh x15, x2, x23
  mul x16, x2, x24
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  umulh x11, x3, x20
  mul x12, x3, x21
  umulh x13, x3, x21
  mul x14, x3, x22
  umulh x15, x3, x22
  mul x16, x3, x23
  adds x8, x8, x11
  adcs x9, x9, x13
  adc x10, x10, x15
  adds x8, x8, x12
  adcs x9, x9, x14
  adc x10, x10, x16
  ld64b x20, [sp]
  ldp x13, x7, [x28, #312]
  subs x1, x4, x8
  sbcs x0, x5, x9
  sbc x2, x6, x10
  bfi x1, x13, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnp_x2_2
L_flnp_ret_x2_2:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  adds x1, x4, x8
  adcs x0, x5, x9
  adc x2, x6, x10
  bfi x1, x7, #0, #20
  lsr x11, x2, #28
  bfi x2, x21, #28, #36
  add x12, x20, x11, lsl #3
  ldadd x23, x14, [x12]
  tbnz x14, #13, L_flnm_x2_2
L_flnm_ret_x2_2:
  stp x0, x1, [x14, #0]
  stp x2, x22, [x14, #16]
  sub x28, x28, #384
  cmp x28, x25
  b.hs L_bpn_loop
L_bpn_y_next:
  sub x19, x19, #576
  ldr x14, [sp, #216]
  subs x14, x14, #1
  str x14, [sp, #216]
  b.ne L_bpn_y_loop
L_bpn_done:
  ldp x29, x30, [sp, #144]
  ldp x27, x28, [sp, #128]
  ldp x25, x26, [sp, #112]
  ldp x23, x24, [sp, #96]
  ldp x21, x22, [sp, #80]
  ldp x19, x20, [sp, #64]
  add sp, sp, #384
  ret
L_bpn_dispatch:
  cmp x14, #1
  b.eq L_bpn_u2
  b L_bpn_u1
L_bpn_i2_cred1_0:
  adds x9, x9, #1
  sbcs x10, x10, x24
  sbcs x11, x11, xzr
  sbc x12, x12, x25
  b L_bpn_i2_sub_0
L_bpn_i2_fold2_0:
  subs x9, x9, #1
  adcs x10, x10, x24
  adcs x11, x11, xzr
  adc x12, x12, x25
  b L_bpn_i2_done_0
L_flnp_x1_0:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnp_ret_x1_0
L_flnm_x1_0:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnm_ret_x1_0
L_flnp_x2_0:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnp_ret_x2_0
L_flnm_x2_0:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnm_ret_x2_0
L_bpn_i2_cred1_1:
  adds x9, x9, #1
  sbcs x10, x10, x24
  sbcs x11, x11, xzr
  sbc x12, x12, x25
  b L_bpn_i2_sub_1
L_bpn_i2_fold2_1:
  subs x9, x9, #1
  adcs x10, x10, x24
  adcs x11, x11, xzr
  adc x12, x12, x25
  b L_bpn_i2_done_1
L_flnp_x1_1:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnp_ret_x1_1
L_flnm_x1_1:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnm_ret_x1_1
L_flnp_x2_1:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnp_ret_x2_1
L_flnm_x2_1:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnm_ret_x2_1
L_bpn_i2_cred1_2:
  adds x9, x9, #1
  sbcs x10, x10, x24
  sbcs x11, x11, xzr
  sbc x12, x12, x25
  b L_bpn_i2_sub_2
L_bpn_i2_fold2_2:
  subs x9, x9, #1
  adcs x10, x10, x24
  adcs x11, x11, xzr
  adc x12, x12, x25
  b L_bpn_i2_done_2
L_flnp_x1_2:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnp_ret_x1_2
L_flnm_x1_2:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnm_ret_x1_2
L_flnp_x2_2:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnp_ret_x2_2
L_flnm_x2_2:
  stp x0, x1, [sp, #272]
  stp x2, x14, [sp, #288]
  stp x4, x5, [sp, #304]
  stp x6, x7, [sp, #320]
  stp x8, x9, [sp, #336]
  stp x10, x15, [sp, #352]
  bic x2, x14, #0x3FFF
  add x8, x2, #32
  str x8, [x12]
  mov x1, x11
  mov x0, x24
  bl tx_col_sched_p256
  ldp x10, x15, [sp, #352]
  ldp x8, x9, [sp, #336]
  ldp x6, x7, [sp, #320]
  ldp x4, x5, [sp, #304]
  ldp x2, x14, [sp, #288]
  bic x14, x14, #0x3FFF
  ldp x0, x1, [sp, #272]
  b L_flnm_ret_x2_2
