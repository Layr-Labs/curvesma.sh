.text
.p2align 2

L_k6_ldec_emit_one:
  ld64b x20, [x0]
  extr x12, x9, x8, #30
  extr x13, x10, x9, #30
  and x13, x13, #0x1FFFFFFFFFFFF
  extr x14, x11, x10, #15
  lsr x15, x11, #15
  adds x16, x12, x14
  adc x17, x13, x15
  st64b x12, [x20]
  orr x12, x20, x13, lsl #6
  orr x21, x21, x17, lsl #6
  ld64b x0, [x12]
  orr x13, x4, x15, lsl #6
  and x20, x8, #0x3FFFFFFF
  lsl x4, x20, #1
  mul x14, x4, x8
  umulh x15, x4, x8
  mul x5, x4, x9
  umulh x16, x4, x9
  adds x15, x15, x5
  mul x5, x4, x10
  umulh x17, x4, x10
  adcs x16, x16, x5
  mul x5, x4, x11
  umulh x12, x4, x11
  adcs x17, x17, x5
  adc x12, x12, xzr
  adds x14, x14, x0
  adcs x15, x15, x1
  adcs x16, x16, x2
  adcs x17, x17, x3
  adc x12, x12, xzr
  ld64b x0, [x13]
  adds x14, x14, x0
  adcs x15, x15, x1
  adcs x16, x16, x2
  adcs x17, x17, x3
  adc x12, x12, xzr
  ld64b x0, [x21]
  adds x14, x14, x0
  adcs x15, x15, x1
  adcs x16, x16, x2
  adcs x17, x17, x3
  adc x12, x12, xzr
  mul x0, x20, x20
  lsl x1, x12, #32
  sub x2, x1, x12
  subs x4, x14, x0
  sbcs x5, x15, x1
  sbcs x6, x16, xzr
  sbcs x7, x17, xzr
  sbc x15, xzr, xzr
  adds x4, x4, x12
  adcs x5, x5, xzr
  adcs x6, x6, xzr
  adcs x7, x7, x2
  adc x15, x15, xzr
  cbnz x15, L_k6_sq_fix
L_k6_sq_ok:
  extr x12, x10, x9, #26
  bfxil x12, x5, #39, #13
  st64b x8, [x22]
  st64b x4, [x25]
  bfi x22, x9, #6, #39
  bic x23, x23, x10, lsr #20
  bfi x25, x5, #6, #39
  bic x26, x26, x6, lsr #20
  extr x0, x6, x5, #52
  bfi x24, x0, #6, #38
  mov x17, x27
  ld64b x0, [x25]
  ld64b x8, [x26]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  cset x16, hs
  adds x4, x4, x12
  adcs x5, x5, x13
  adc x6, x6, x14
  ld64b x8, [x24]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adc x6, x6, x14
  ldp x8, x9, [x22, #0]
  ldr x10, [x22, #16]
  adds x4, x4, x8
  adcs x5, x5, x9
  adc x6, x6, x10
  ldp x8, x9, [x23, #0]
  ldr x10, [x23, #16]
  adds x4, x4, x8
  adcs x5, x5, x9
  adc x6, x6, x10
  add x7, x19, #416
  add x7, x7, x16, lsl #5
  ldp x8, x9, [x7, #0]
  ldr x10, [x7, #16]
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
  ldr x20, [x29, #0]
  ldp x21, x22, [x29, #16]
  ldp x23, x24, [x29, #32]
  mov x0, #0
  mov x1, #0
  subs x3, x4, x8
  sbcs x2, x5, x9
  sbc x12, x6, x10
  lsr x13, x3, #56
  stp x12, x13, [x20, #0]
  bfi x3, x17, #0, #20
  bfi x3, x23, #56, #8
  umulh x12, x2, x24
  lsl x12, x12, #6
  casp x0, x1, x2, x3, [x12]
  tbnz x1, #63, L_k6_cold_p
  stp x21, x22, [x12, #16]
L_k6_ret_p:
  lsr x17, x17, #32
  adds x3, x4, x8
  adcs x2, x5, x9
  adc x12, x6, x10
  lsr x13, x3, #56
  stp x12, x13, [x20, #0]
  bfi x3, x17, #0, #20
  bfi x3, x23, #56, #8
  umulh x12, x2, x24
  lsl x12, x12, #6
  casp x0, x1, x2, x3, [x12]
  tbnz x1, #63, L_k6_cold_m
  stp x21, x22, [x12, #16]
L_k6_ret_m:
  ret
L_k6_sq_fix:
  ldp x12, x13, [x29, #48]
  tbnz x15, #63, L_k6_sq_neg
  adds x4, x4, #1
  sbcs x5, x5, x12
  sbcs x6, x6, xzr
  sbc x7, x7, x13
  b L_k6_sq_ok
L_k6_sq_neg:
  subs x4, x4, #1
  adcs x5, x5, x12
  adcs x6, x6, xzr
  adc x7, x7, x13
  b L_k6_sq_ok
L_k6_cold_p:
  cmp x0, x2
  mov x0, #0
  mov x1, #0
  b.eq L_k6_ovf_p
  add x13, x12, #32
  casp x0, x1, x2, x3, [x13]
  tbnz x1, #63, L_k6_ovf1_p
  stp x21, x22, [x13, #16]
  b L_k6_ret_p
L_k6_ovf1_p:
  mov x0, #0
  mov x1, #0
L_k6_ovf_p:
  ldr x14, [x29, #8]
  mov x15, #32
  ldadd x15, x16, [x14]
  tbnz x16, #54, L_k6_ret_p
  stp x2, x3, [x16, #0]
  stp x21, x22, [x16, #16]
  b L_k6_ret_p
L_k6_cold_m:
  cmp x0, x2
  mov x0, #0
  mov x1, #0
  b.eq L_k6_ovf_m
  add x13, x12, #32
  casp x0, x1, x2, x3, [x13]
  tbnz x1, #63, L_k6_ovf1_m
  stp x21, x22, [x13, #16]
  b L_k6_ret_m
L_k6_ovf1_m:
  mov x0, #0
  mov x1, #0
L_k6_ovf_m:
  ldr x14, [x29, #8]
  mov x15, #32
  ldadd x15, x16, [x14]
  tbnz x16, #54, L_k6_ret_m
  stp x2, x3, [x16, #0]
  stp x21, x22, [x16, #16]
  b L_k6_ret_m

.globl bwd_k6_p256
bwd_k6_p256:
  stp x19, x20, [sp, #-464]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x27, x28, [sp, #64]
  stp x29, x30, [sp, #80]
  add x29, sp, #384
  movz x4, #0xFFFA, lsl #48
  add x5, x4, #0x800
  add x6, x4, #0x840
  stp x5, x6, [x29, #0]
  mov x7, #1
  str x7, [x4, #0x810]
  ldp x8, x9, [x0, #40]
  ldr x10, [x0, #56]
  movz x11, #0x03E0, lsl #48
  stp x8, x9, [x29, #16]
  stp x10, x11, [x29, #32]
  orr x12, xzr, #0xFFFFFFFF
  orr x13, xzr, #0xFFFFFFFF00000001
  stp x12, x13, [x29, #48]
  ldp x19, x28, [x0, #0]
  ldp x4, x5, [x0, #16]
  ldr x6, [x0, #32]
  sub x7, x1, #1
  lsl x8, x7, #7
  add x8, x8, #2560
  stp x4, x5, [sp, #96]
  stp x6, x7, [sp, #112]
  str x8, [sp, #128]
L_bk_loop:
  ldp x12, x13, [x29, #48]
  ldp x14, x15, [sp, #96]
  ldr x16, [sp, #112]
  ldp x0, x1, [x14, #0]
  ldp x2, x3, [x14, #16]
  ldp x20, x21, [x16, #0]
  ldp x22, x23, [x16, #16]
  sub x14, x14, #32
  str x14, [sp, #96]
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x14, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x14
  mul x14, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x14
  mul x14, x23, x0
  umulh x8, x23, x0
  adcs x7, x7, x14
  adc x8, x8, xzr
  mul x14, x20, x1
  adds x5, x5, x14
  mul x14, x21, x1
  adcs x6, x6, x14
  mul x14, x22, x1
  adcs x7, x7, x14
  mul x14, x23, x1
  adcs x8, x8, x14
  adc x9, xzr, xzr
  umulh x14, x20, x1
  adds x6, x6, x14
  umulh x14, x21, x1
  adcs x7, x7, x14
  umulh x14, x22, x1
  adcs x8, x8, x14
  umulh x14, x23, x1
  adc x9, x9, x14
  mul x14, x20, x2
  adds x6, x6, x14
  mul x14, x21, x2
  adcs x7, x7, x14
  mul x14, x22, x2
  adcs x8, x8, x14
  mul x14, x23, x2
  adcs x9, x9, x14
  adc x10, xzr, xzr
  umulh x14, x20, x2
  adds x7, x7, x14
  umulh x14, x21, x2
  adcs x8, x8, x14
  umulh x14, x22, x2
  adcs x9, x9, x14
  umulh x14, x23, x2
  adc x10, x10, x14
  mul x14, x20, x3
  adds x7, x7, x14
  mul x14, x21, x3
  adcs x8, x8, x14
  mul x14, x22, x3
  adcs x9, x9, x14
  mul x14, x23, x3
  adcs x10, x10, x14
  adc x11, xzr, xzr
  umulh x14, x20, x3
  adds x8, x8, x14
  umulh x14, x21, x3
  adcs x9, x9, x14
  umulh x14, x22, x3
  adcs x10, x10, x14
  umulh x14, x23, x3
  adc x11, x11, x14
  adds x5, x5, x4, lsl #32
  extr x15, x5, x4, #32
  adcs x6, x6, x15
  extr x16, x6, x5, #32
  adcs x7, x7, x16
  adcs x17, x4, x5
  adcs x25, x5, x6
  adcs x14, x6, xzr
  adc x24, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x17, x17, x15
  sbcs x25, x25, x16
  sbcs x14, x14, xzr
  sbc x24, x24, xzr
  adds x7, x7, x4
  extr x15, x7, x6, #32
  lsr x16, x7, #32
  adcs x17, x17, x15
  adcs x25, x25, x16
  adcs x14, x14, x7
  adc x24, x24, x7
  subs x26, x14, x15
  sbc x27, x24, x16
  adds x24, x17, x8
  adcs x25, x25, x9
  adcs x26, x26, x10
  adcs x27, x27, x11
  b.cc L_bk_mm_iq
  adds x24, x24, #1
  sbcs x25, x25, x12
  sbcs x26, x26, xzr
  sbc x27, x27, x13
L_bk_mm_iq:
  stp x24, x25, [sp, #144]
  stp x26, x27, [sp, #160]
  ldr x15, [sp, #104]
  ldp x0, x1, [x15, #0]
  ldp x2, x3, [x15, #16]
  sub x15, x15, #32
  str x15, [sp, #104]
  mul x8, x20, x0
  umulh x9, x20, x0
  mul x24, x21, x0
  umulh x10, x21, x0
  adds x9, x9, x24
  mul x24, x22, x0
  umulh x11, x22, x0
  adcs x10, x10, x24
  mul x24, x23, x0
  umulh x14, x23, x0
  adcs x11, x11, x24
  adc x14, x14, xzr
  mul x24, x20, x1
  adds x9, x9, x24
  mul x24, x21, x1
  adcs x10, x10, x24
  mul x24, x22, x1
  adcs x11, x11, x24
  mul x24, x23, x1
  adcs x14, x14, x24
  adc x15, xzr, xzr
  umulh x24, x20, x1
  adds x10, x10, x24
  umulh x24, x21, x1
  adcs x11, x11, x24
  umulh x24, x22, x1
  adcs x14, x14, x24
  umulh x24, x23, x1
  adc x15, x15, x24
  mul x24, x20, x2
  adds x10, x10, x24
  mul x24, x21, x2
  adcs x11, x11, x24
  mul x24, x22, x2
  adcs x14, x14, x24
  mul x24, x23, x2
  adcs x15, x15, x24
  adc x16, xzr, xzr
  umulh x24, x20, x2
  adds x11, x11, x24
  umulh x24, x21, x2
  adcs x14, x14, x24
  umulh x24, x22, x2
  adcs x15, x15, x24
  umulh x24, x23, x2
  adc x16, x16, x24
  mul x24, x20, x3
  adds x11, x11, x24
  mul x24, x21, x3
  adcs x14, x14, x24
  mul x24, x22, x3
  adcs x15, x15, x24
  mul x24, x23, x3
  adcs x16, x16, x24
  adc x17, xzr, xzr
  umulh x24, x20, x3
  adds x14, x14, x24
  umulh x24, x21, x3
  adcs x15, x15, x24
  umulh x24, x22, x3
  adcs x16, x16, x24
  umulh x24, x23, x3
  adc x17, x17, x24
  adds x9, x9, x8, lsl #32
  extr x25, x9, x8, #32
  adcs x10, x10, x25
  extr x26, x10, x9, #32
  adcs x11, x11, x26
  adcs x27, x8, x9
  adcs x5, x9, x10
  adcs x24, x10, xzr
  adc x4, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x27, x27, x25
  sbcs x5, x5, x26
  sbcs x24, x24, xzr
  sbc x4, x4, xzr
  adds x11, x11, x8
  extr x25, x11, x10, #32
  lsr x26, x11, #32
  adcs x27, x27, x25
  adcs x5, x5, x26
  adcs x24, x24, x11
  adc x4, x4, x11
  subs x6, x24, x25
  sbc x7, x4, x26
  adds x4, x27, x14
  adcs x5, x5, x15
  adcs x6, x6, x16
  adcs x7, x7, x17
  b.cc L_bk_mm_ia
  adds x4, x4, #1
  sbcs x5, x5, x12
  sbcs x6, x6, xzr
  sbc x7, x7, x13
L_bk_mm_ia:
  ldr x16, [sp, #112]
  stp x4, x5, [x16, #0]
  stp x6, x7, [x16, #16]
  ldr x27, [sp, #128]
  ldp x0, x1, [x19, #96]
  ldp x2, x3, [x19, #112]
  mov x4, x0
  mov x5, x1
  mov x6, x2
  mov x7, x3
  mov x20, x0
  mov x21, x1
  mov x22, x2
  mov x23, x3
  ldr x16, [x19, #256]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  cset x24, hs
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  cset x25, hs
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  cset x26, hs
  ldr x16, [x19, #264]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #272]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #280]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #288]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #296]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #304]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #312]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  sub x27, x27, #128
  str x27, [sp, #128]
  ldp x12, x13, [x29, #48]
  lsl x8, x24, #32
  sub x9, x8, x24
  adds x0, x0, x24
  adcs x1, x1, xzr
  adcs x2, x2, xzr
  adcs x3, x3, x9
  adc x24, xzr, xzr
  subs x1, x1, x8
  sbcs x2, x2, xzr
  sbcs x3, x3, xzr
  sbc x24, x24, xzr
  cbnz x24, L_bk_c0_fix
L_bk_c0_chk_p:
  adds x8, x0, #1
  sbcs x9, x1, x12
  sbcs xzr, x2, xzr
  sbcs xzr, x3, x13
  b.cc L_bk_c0_done
  adds x0, x0, #1
  sbcs x1, x1, x12
  sbcs x2, x2, xzr
  sbc x3, x3, x13
  b L_bk_c0_done
L_bk_c0_fix:
  tbnz x24, #63, L_bk_c0_neg
  adds x0, x0, #1
  sbcs x1, x1, x12
  sbcs x2, x2, xzr
  sbc x3, x3, x13
  b L_bk_c0_chk_p
L_bk_c0_neg:
  subs x0, x0, #1
  adcs x1, x1, x12
  adcs x2, x2, xzr
  adc x3, x3, x13
L_bk_c0_done:
  lsl x8, x25, #32
  sub x9, x8, x25
  adds x4, x4, x25
  adcs x5, x5, xzr
  adcs x6, x6, xzr
  adcs x7, x7, x9
  adc x25, xzr, xzr
  subs x5, x5, x8
  sbcs x6, x6, xzr
  sbcs x7, x7, xzr
  sbc x25, x25, xzr
  cbnz x25, L_bk_c1_fix
L_bk_c1_chk_p:
  adds x8, x4, #1
  sbcs x9, x5, x12
  sbcs xzr, x6, xzr
  sbcs xzr, x7, x13
  b.cc L_bk_c1_done
  adds x4, x4, #1
  sbcs x5, x5, x12
  sbcs x6, x6, xzr
  sbc x7, x7, x13
  b L_bk_c1_done
L_bk_c1_fix:
  tbnz x25, #63, L_bk_c1_neg
  adds x4, x4, #1
  sbcs x5, x5, x12
  sbcs x6, x6, xzr
  sbc x7, x7, x13
  b L_bk_c1_chk_p
L_bk_c1_neg:
  subs x4, x4, #1
  adcs x5, x5, x12
  adcs x6, x6, xzr
  adc x7, x7, x13
L_bk_c1_done:
  lsl x8, x26, #32
  sub x9, x8, x26
  adds x20, x20, x26
  adcs x21, x21, xzr
  adcs x22, x22, xzr
  adcs x23, x23, x9
  adc x26, xzr, xzr
  subs x21, x21, x8
  sbcs x22, x22, xzr
  sbcs x23, x23, xzr
  sbc x26, x26, xzr
  cbnz x26, L_bk_c2_fix
L_bk_c2_chk_p:
  adds x8, x20, #1
  sbcs x9, x21, x12
  sbcs xzr, x22, xzr
  sbcs xzr, x23, x13
  b.cc L_bk_c2_done
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
  b L_bk_c2_done
L_bk_c2_fix:
  tbnz x26, #63, L_bk_c2_neg
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
  b L_bk_c2_chk_p
L_bk_c2_neg:
  subs x20, x20, #1
  adcs x21, x21, x12
  adcs x22, x22, xzr
  adc x23, x23, x13
L_bk_c2_done:
  stp x0, x1, [sp, #176]
  stp x2, x3, [sp, #192]
  stp x4, x5, [sp, #208]
  stp x6, x7, [sp, #224]
  stp x20, x21, [sp, #240]
  stp x22, x23, [sp, #256]
  ldp x12, x13, [x29, #48]
  ldp x20, x21, [sp, #144]
  ldp x22, x23, [sp, #160]
  ldp x0, x1, [sp, #176]
  ldp x2, x3, [sp, #192]
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x14, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x14
  mul x14, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x14
  mul x14, x23, x0
  umulh x8, x23, x0
  adcs x7, x7, x14
  adc x8, x8, xzr
  mul x14, x20, x1
  adds x5, x5, x14
  mul x14, x21, x1
  adcs x6, x6, x14
  mul x14, x22, x1
  adcs x7, x7, x14
  mul x14, x23, x1
  adcs x8, x8, x14
  adc x9, xzr, xzr
  umulh x14, x20, x1
  adds x6, x6, x14
  umulh x14, x21, x1
  adcs x7, x7, x14
  umulh x14, x22, x1
  adcs x8, x8, x14
  umulh x14, x23, x1
  adc x9, x9, x14
  mul x14, x20, x2
  adds x6, x6, x14
  mul x14, x21, x2
  adcs x7, x7, x14
  mul x14, x22, x2
  adcs x8, x8, x14
  mul x14, x23, x2
  adcs x9, x9, x14
  adc x10, xzr, xzr
  umulh x14, x20, x2
  adds x7, x7, x14
  umulh x14, x21, x2
  adcs x8, x8, x14
  umulh x14, x22, x2
  adcs x9, x9, x14
  umulh x14, x23, x2
  adc x10, x10, x14
  mul x14, x20, x3
  adds x7, x7, x14
  mul x14, x21, x3
  adcs x8, x8, x14
  mul x14, x22, x3
  adcs x9, x9, x14
  mul x14, x23, x3
  adcs x10, x10, x14
  adc x11, xzr, xzr
  umulh x14, x20, x3
  adds x8, x8, x14
  umulh x14, x21, x3
  adcs x9, x9, x14
  umulh x14, x22, x3
  adcs x10, x10, x14
  umulh x14, x23, x3
  adc x11, x11, x14
  adds x5, x5, x4, lsl #32
  extr x15, x5, x4, #32
  adcs x6, x6, x15
  extr x16, x6, x5, #32
  adcs x7, x7, x16
  adcs x17, x4, x5
  adcs x21, x5, x6
  adcs x14, x6, xzr
  adc x20, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x17, x17, x15
  sbcs x21, x21, x16
  sbcs x14, x14, xzr
  sbc x20, x20, xzr
  adds x7, x7, x4
  extr x15, x7, x6, #32
  lsr x16, x7, #32
  adcs x17, x17, x15
  adcs x21, x21, x16
  adcs x14, x14, x7
  adc x20, x20, x7
  subs x22, x14, x15
  sbc x23, x20, x16
  adds x20, x17, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  b.cc L_bk_m12_0
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
L_bk_m12_0:
  ldp x0, x1, [x19, #64]
  ldp x2, x3, [x19, #80]
  ldp x4, x5, [x28, #0]
  ldp x6, x7, [x28, #16]
  adds x0, x0, x4
  adcs x1, x1, x5
  adcs x2, x2, x6
  adcs x3, x3, x7
  b.cc L_bk_td_0
  adds x0, x0, #1
  sbcs x1, x1, x12
  sbcs x2, x2, xzr
  sbc x3, x3, x13
L_bk_td_0:
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x24, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x24
  mul x24, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x24
  mul x24, x23, x0
  umulh x14, x23, x0
  adcs x7, x7, x24
  adc x14, x14, xzr
  mul x24, x20, x1
  adds x5, x5, x24
  mul x24, x21, x1
  adcs x6, x6, x24
  mul x24, x22, x1
  adcs x7, x7, x24
  mul x24, x23, x1
  adcs x14, x14, x24
  adc x15, xzr, xzr
  umulh x24, x20, x1
  adds x6, x6, x24
  umulh x24, x21, x1
  adcs x7, x7, x24
  umulh x24, x22, x1
  adcs x14, x14, x24
  umulh x24, x23, x1
  adc x15, x15, x24
  mul x24, x20, x2
  adds x6, x6, x24
  mul x24, x21, x2
  adcs x7, x7, x24
  mul x24, x22, x2
  adcs x14, x14, x24
  mul x24, x23, x2
  adcs x15, x15, x24
  adc x16, xzr, xzr
  umulh x24, x20, x2
  adds x7, x7, x24
  umulh x24, x21, x2
  adcs x14, x14, x24
  umulh x24, x22, x2
  adcs x15, x15, x24
  umulh x24, x23, x2
  adc x16, x16, x24
  mul x24, x20, x3
  adds x7, x7, x24
  mul x24, x21, x3
  adcs x14, x14, x24
  mul x24, x22, x3
  adcs x15, x15, x24
  mul x24, x23, x3
  adcs x16, x16, x24
  adc x17, xzr, xzr
  umulh x24, x20, x3
  adds x14, x14, x24
  umulh x24, x21, x3
  adcs x15, x15, x24
  umulh x24, x22, x3
  adcs x16, x16, x24
  umulh x24, x23, x3
  adc x17, x17, x24
  adds x5, x5, x4, lsl #32
  extr x25, x5, x4, #32
  adcs x6, x6, x25
  extr x26, x6, x5, #32
  adcs x7, x7, x26
  adcs x27, x4, x5
  adcs x9, x5, x6
  adcs x24, x6, xzr
  adc x8, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x27, x27, x25
  sbcs x9, x9, x26
  sbcs x24, x24, xzr
  sbc x8, x8, xzr
  adds x7, x7, x4
  extr x25, x7, x6, #32
  lsr x26, x7, #32
  adcs x27, x27, x25
  adcs x9, x9, x26
  adcs x24, x24, x7
  adc x8, x8, x7
  subs x10, x24, x25
  sbc x11, x8, x26
  adds x8, x27, x14
  adcs x9, x9, x15
  adcs x10, x10, x16
  adcs x11, x11, x17
  b.cc L_bk_mi1_0
  adds x8, x8, #1
  sbcs x9, x9, x12
  sbcs x10, x10, xzr
  sbc x11, x11, x13
L_bk_mi1_0:
  ldr x3, [x28, #96]
  mul x0, x20, x3
  umulh x1, x20, x3
  mul x2, x21, x3
  umulh x4, x21, x3
  adds x1, x1, x2
  mul x2, x22, x3
  umulh x5, x22, x3
  adcs x2, x2, x4
  mul x4, x23, x3
  umulh x6, x23, x3
  adcs x4, x4, x5
  adc x5, x6, xzr
  lsr x6, x0, #32
  subs x7, x0, x0, lsl #32
  sbc x14, x0, x6
  adds x1, x1, x0, lsl #32
  adcs x2, x2, x6
  adcs x4, x4, x7
  adcs x5, x5, x14
  adc x15, xzr, xzr
  adds x1, x1, x8
  adcs x2, x2, x9
  adcs x4, x4, x10
  adcs x5, x5, x11
  adc x15, x15, xzr
  cbz x15, L_bk_i2ok_0
  adds x1, x1, #1
  sbcs x2, x2, x12
  sbcs x4, x4, xzr
  sbcs x5, x5, x13
  sbc x15, x15, xzr
  cbz x15, L_bk_i2ok_0
  adds x1, x1, #1
  sbcs x2, x2, x12
  sbcs x4, x4, xzr
  sbc x5, x5, x13
L_bk_i2ok_0:
  stp x1, x2, [sp, #272]
  stp x4, x5, [sp, #288]
  add x0, x28, #128
  bl L_k6_ldec_emit_one
  ldp x8, x9, [sp, #272]
  ldp x10, x11, [sp, #288]
  add x0, x28, #192
  bl L_k6_ldec_emit_one
  ldp x12, x13, [x29, #48]
  ldp x20, x21, [sp, #144]
  ldp x22, x23, [sp, #160]
  ldp x0, x1, [sp, #208]
  ldp x2, x3, [sp, #224]
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x14, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x14
  mul x14, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x14
  mul x14, x23, x0
  umulh x8, x23, x0
  adcs x7, x7, x14
  adc x8, x8, xzr
  mul x14, x20, x1
  adds x5, x5, x14
  mul x14, x21, x1
  adcs x6, x6, x14
  mul x14, x22, x1
  adcs x7, x7, x14
  mul x14, x23, x1
  adcs x8, x8, x14
  adc x9, xzr, xzr
  umulh x14, x20, x1
  adds x6, x6, x14
  umulh x14, x21, x1
  adcs x7, x7, x14
  umulh x14, x22, x1
  adcs x8, x8, x14
  umulh x14, x23, x1
  adc x9, x9, x14
  mul x14, x20, x2
  adds x6, x6, x14
  mul x14, x21, x2
  adcs x7, x7, x14
  mul x14, x22, x2
  adcs x8, x8, x14
  mul x14, x23, x2
  adcs x9, x9, x14
  adc x10, xzr, xzr
  umulh x14, x20, x2
  adds x7, x7, x14
  umulh x14, x21, x2
  adcs x8, x8, x14
  umulh x14, x22, x2
  adcs x9, x9, x14
  umulh x14, x23, x2
  adc x10, x10, x14
  mul x14, x20, x3
  adds x7, x7, x14
  mul x14, x21, x3
  adcs x8, x8, x14
  mul x14, x22, x3
  adcs x9, x9, x14
  mul x14, x23, x3
  adcs x10, x10, x14
  adc x11, xzr, xzr
  umulh x14, x20, x3
  adds x8, x8, x14
  umulh x14, x21, x3
  adcs x9, x9, x14
  umulh x14, x22, x3
  adcs x10, x10, x14
  umulh x14, x23, x3
  adc x11, x11, x14
  adds x5, x5, x4, lsl #32
  extr x15, x5, x4, #32
  adcs x6, x6, x15
  extr x16, x6, x5, #32
  adcs x7, x7, x16
  adcs x17, x4, x5
  adcs x21, x5, x6
  adcs x14, x6, xzr
  adc x20, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x17, x17, x15
  sbcs x21, x21, x16
  sbcs x14, x14, xzr
  sbc x20, x20, xzr
  adds x7, x7, x4
  extr x15, x7, x6, #32
  lsr x16, x7, #32
  adcs x17, x17, x15
  adcs x21, x21, x16
  adcs x14, x14, x7
  adc x20, x20, x7
  subs x22, x14, x15
  sbc x23, x20, x16
  adds x20, x17, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  b.cc L_bk_m12_1
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
L_bk_m12_1:
  ldp x0, x1, [x19, #64]
  ldp x2, x3, [x19, #80]
  ldp x4, x5, [x28, #32]
  ldp x6, x7, [x28, #48]
  adds x0, x0, x4
  adcs x1, x1, x5
  adcs x2, x2, x6
  adcs x3, x3, x7
  b.cc L_bk_td_1
  adds x0, x0, #1
  sbcs x1, x1, x12
  sbcs x2, x2, xzr
  sbc x3, x3, x13
L_bk_td_1:
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x24, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x24
  mul x24, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x24
  mul x24, x23, x0
  umulh x14, x23, x0
  adcs x7, x7, x24
  adc x14, x14, xzr
  mul x24, x20, x1
  adds x5, x5, x24
  mul x24, x21, x1
  adcs x6, x6, x24
  mul x24, x22, x1
  adcs x7, x7, x24
  mul x24, x23, x1
  adcs x14, x14, x24
  adc x15, xzr, xzr
  umulh x24, x20, x1
  adds x6, x6, x24
  umulh x24, x21, x1
  adcs x7, x7, x24
  umulh x24, x22, x1
  adcs x14, x14, x24
  umulh x24, x23, x1
  adc x15, x15, x24
  mul x24, x20, x2
  adds x6, x6, x24
  mul x24, x21, x2
  adcs x7, x7, x24
  mul x24, x22, x2
  adcs x14, x14, x24
  mul x24, x23, x2
  adcs x15, x15, x24
  adc x16, xzr, xzr
  umulh x24, x20, x2
  adds x7, x7, x24
  umulh x24, x21, x2
  adcs x14, x14, x24
  umulh x24, x22, x2
  adcs x15, x15, x24
  umulh x24, x23, x2
  adc x16, x16, x24
  mul x24, x20, x3
  adds x7, x7, x24
  mul x24, x21, x3
  adcs x14, x14, x24
  mul x24, x22, x3
  adcs x15, x15, x24
  mul x24, x23, x3
  adcs x16, x16, x24
  adc x17, xzr, xzr
  umulh x24, x20, x3
  adds x14, x14, x24
  umulh x24, x21, x3
  adcs x15, x15, x24
  umulh x24, x22, x3
  adcs x16, x16, x24
  umulh x24, x23, x3
  adc x17, x17, x24
  adds x5, x5, x4, lsl #32
  extr x25, x5, x4, #32
  adcs x6, x6, x25
  extr x26, x6, x5, #32
  adcs x7, x7, x26
  adcs x27, x4, x5
  adcs x9, x5, x6
  adcs x24, x6, xzr
  adc x8, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x27, x27, x25
  sbcs x9, x9, x26
  sbcs x24, x24, xzr
  sbc x8, x8, xzr
  adds x7, x7, x4
  extr x25, x7, x6, #32
  lsr x26, x7, #32
  adcs x27, x27, x25
  adcs x9, x9, x26
  adcs x24, x24, x7
  adc x8, x8, x7
  subs x10, x24, x25
  sbc x11, x8, x26
  adds x8, x27, x14
  adcs x9, x9, x15
  adcs x10, x10, x16
  adcs x11, x11, x17
  b.cc L_bk_mi1_1
  adds x8, x8, #1
  sbcs x9, x9, x12
  sbcs x10, x10, xzr
  sbc x11, x11, x13
L_bk_mi1_1:
  ldr x3, [x28, #104]
  mul x0, x20, x3
  umulh x1, x20, x3
  mul x2, x21, x3
  umulh x4, x21, x3
  adds x1, x1, x2
  mul x2, x22, x3
  umulh x5, x22, x3
  adcs x2, x2, x4
  mul x4, x23, x3
  umulh x6, x23, x3
  adcs x4, x4, x5
  adc x5, x6, xzr
  lsr x6, x0, #32
  subs x7, x0, x0, lsl #32
  sbc x14, x0, x6
  adds x1, x1, x0, lsl #32
  adcs x2, x2, x6
  adcs x4, x4, x7
  adcs x5, x5, x14
  adc x15, xzr, xzr
  adds x1, x1, x8
  adcs x2, x2, x9
  adcs x4, x4, x10
  adcs x5, x5, x11
  adc x15, x15, xzr
  cbz x15, L_bk_i2ok_1
  adds x1, x1, #1
  sbcs x2, x2, x12
  sbcs x4, x4, xzr
  sbcs x5, x5, x13
  sbc x15, x15, xzr
  cbz x15, L_bk_i2ok_1
  adds x1, x1, #1
  sbcs x2, x2, x12
  sbcs x4, x4, xzr
  sbc x5, x5, x13
L_bk_i2ok_1:
  stp x1, x2, [sp, #272]
  stp x4, x5, [sp, #288]
  add x0, x28, #256
  bl L_k6_ldec_emit_one
  ldp x8, x9, [sp, #272]
  ldp x10, x11, [sp, #288]
  add x0, x28, #320
  bl L_k6_ldec_emit_one
  ldp x12, x13, [x29, #48]
  ldp x20, x21, [sp, #144]
  ldp x22, x23, [sp, #160]
  ldp x0, x1, [sp, #240]
  ldp x2, x3, [sp, #256]
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x14, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x14
  mul x14, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x14
  mul x14, x23, x0
  umulh x8, x23, x0
  adcs x7, x7, x14
  adc x8, x8, xzr
  mul x14, x20, x1
  adds x5, x5, x14
  mul x14, x21, x1
  adcs x6, x6, x14
  mul x14, x22, x1
  adcs x7, x7, x14
  mul x14, x23, x1
  adcs x8, x8, x14
  adc x9, xzr, xzr
  umulh x14, x20, x1
  adds x6, x6, x14
  umulh x14, x21, x1
  adcs x7, x7, x14
  umulh x14, x22, x1
  adcs x8, x8, x14
  umulh x14, x23, x1
  adc x9, x9, x14
  mul x14, x20, x2
  adds x6, x6, x14
  mul x14, x21, x2
  adcs x7, x7, x14
  mul x14, x22, x2
  adcs x8, x8, x14
  mul x14, x23, x2
  adcs x9, x9, x14
  adc x10, xzr, xzr
  umulh x14, x20, x2
  adds x7, x7, x14
  umulh x14, x21, x2
  adcs x8, x8, x14
  umulh x14, x22, x2
  adcs x9, x9, x14
  umulh x14, x23, x2
  adc x10, x10, x14
  mul x14, x20, x3
  adds x7, x7, x14
  mul x14, x21, x3
  adcs x8, x8, x14
  mul x14, x22, x3
  adcs x9, x9, x14
  mul x14, x23, x3
  adcs x10, x10, x14
  adc x11, xzr, xzr
  umulh x14, x20, x3
  adds x8, x8, x14
  umulh x14, x21, x3
  adcs x9, x9, x14
  umulh x14, x22, x3
  adcs x10, x10, x14
  umulh x14, x23, x3
  adc x11, x11, x14
  adds x5, x5, x4, lsl #32
  extr x15, x5, x4, #32
  adcs x6, x6, x15
  extr x16, x6, x5, #32
  adcs x7, x7, x16
  adcs x17, x4, x5
  adcs x21, x5, x6
  adcs x14, x6, xzr
  adc x20, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x17, x17, x15
  sbcs x21, x21, x16
  sbcs x14, x14, xzr
  sbc x20, x20, xzr
  adds x7, x7, x4
  extr x15, x7, x6, #32
  lsr x16, x7, #32
  adcs x17, x17, x15
  adcs x21, x21, x16
  adcs x14, x14, x7
  adc x20, x20, x7
  subs x22, x14, x15
  sbc x23, x20, x16
  adds x20, x17, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  b.cc L_bk_m12_2
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
L_bk_m12_2:
  ldp x0, x1, [x19, #64]
  ldp x2, x3, [x19, #80]
  ldp x4, x5, [x28, #64]
  ldp x6, x7, [x28, #80]
  adds x0, x0, x4
  adcs x1, x1, x5
  adcs x2, x2, x6
  adcs x3, x3, x7
  b.cc L_bk_td_2
  adds x0, x0, #1
  sbcs x1, x1, x12
  sbcs x2, x2, xzr
  sbc x3, x3, x13
L_bk_td_2:
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x24, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x24
  mul x24, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x24
  mul x24, x23, x0
  umulh x14, x23, x0
  adcs x7, x7, x24
  adc x14, x14, xzr
  mul x24, x20, x1
  adds x5, x5, x24
  mul x24, x21, x1
  adcs x6, x6, x24
  mul x24, x22, x1
  adcs x7, x7, x24
  mul x24, x23, x1
  adcs x14, x14, x24
  adc x15, xzr, xzr
  umulh x24, x20, x1
  adds x6, x6, x24
  umulh x24, x21, x1
  adcs x7, x7, x24
  umulh x24, x22, x1
  adcs x14, x14, x24
  umulh x24, x23, x1
  adc x15, x15, x24
  mul x24, x20, x2
  adds x6, x6, x24
  mul x24, x21, x2
  adcs x7, x7, x24
  mul x24, x22, x2
  adcs x14, x14, x24
  mul x24, x23, x2
  adcs x15, x15, x24
  adc x16, xzr, xzr
  umulh x24, x20, x2
  adds x7, x7, x24
  umulh x24, x21, x2
  adcs x14, x14, x24
  umulh x24, x22, x2
  adcs x15, x15, x24
  umulh x24, x23, x2
  adc x16, x16, x24
  mul x24, x20, x3
  adds x7, x7, x24
  mul x24, x21, x3
  adcs x14, x14, x24
  mul x24, x22, x3
  adcs x15, x15, x24
  mul x24, x23, x3
  adcs x16, x16, x24
  adc x17, xzr, xzr
  umulh x24, x20, x3
  adds x14, x14, x24
  umulh x24, x21, x3
  adcs x15, x15, x24
  umulh x24, x22, x3
  adcs x16, x16, x24
  umulh x24, x23, x3
  adc x17, x17, x24
  adds x5, x5, x4, lsl #32
  extr x25, x5, x4, #32
  adcs x6, x6, x25
  extr x26, x6, x5, #32
  adcs x7, x7, x26
  adcs x27, x4, x5
  adcs x9, x5, x6
  adcs x24, x6, xzr
  adc x8, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x27, x27, x25
  sbcs x9, x9, x26
  sbcs x24, x24, xzr
  sbc x8, x8, xzr
  adds x7, x7, x4
  extr x25, x7, x6, #32
  lsr x26, x7, #32
  adcs x27, x27, x25
  adcs x9, x9, x26
  adcs x24, x24, x7
  adc x8, x8, x7
  subs x10, x24, x25
  sbc x11, x8, x26
  adds x8, x27, x14
  adcs x9, x9, x15
  adcs x10, x10, x16
  adcs x11, x11, x17
  b.cc L_bk_mi1_2
  adds x8, x8, #1
  sbcs x9, x9, x12
  sbcs x10, x10, xzr
  sbc x11, x11, x13
L_bk_mi1_2:
  ldr x3, [x28, #112]
  mul x0, x20, x3
  umulh x1, x20, x3
  mul x2, x21, x3
  umulh x4, x21, x3
  adds x1, x1, x2
  mul x2, x22, x3
  umulh x5, x22, x3
  adcs x2, x2, x4
  mul x4, x23, x3
  umulh x6, x23, x3
  adcs x4, x4, x5
  adc x5, x6, xzr
  lsr x6, x0, #32
  subs x7, x0, x0, lsl #32
  sbc x14, x0, x6
  adds x1, x1, x0, lsl #32
  adcs x2, x2, x6
  adcs x4, x4, x7
  adcs x5, x5, x14
  adc x15, xzr, xzr
  adds x1, x1, x8
  adcs x2, x2, x9
  adcs x4, x4, x10
  adcs x5, x5, x11
  adc x15, x15, xzr
  cbz x15, L_bk_i2ok_2
  adds x1, x1, #1
  sbcs x2, x2, x12
  sbcs x4, x4, xzr
  sbcs x5, x5, x13
  sbc x15, x15, xzr
  cbz x15, L_bk_i2ok_2
  adds x1, x1, #1
  sbcs x2, x2, x12
  sbcs x4, x4, xzr
  sbc x5, x5, x13
L_bk_i2ok_2:
  stp x1, x2, [sp, #272]
  stp x4, x5, [sp, #288]
  add x0, x28, #384
  bl L_k6_ldec_emit_one
  ldp x8, x9, [sp, #272]
  ldp x10, x11, [sp, #288]
  add x0, x28, #448
  bl L_k6_ldec_emit_one
  sub x28, x28, #512
  ldr x7, [sp, #120]
  subs x7, x7, #1
  str x7, [sp, #120]
  b.pl L_bk_loop
  movz x4, #0xFFFA, lsl #48
  str xzr, [x4, #0x810]
  ldp x29, x30, [sp, #80]
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #464
  ret

.globl bwd_k6_neg_p256
bwd_k6_neg_p256:
  stp x19, x20, [sp, #-464]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x27, x28, [sp, #64]
  stp x29, x30, [sp, #80]
  add x29, sp, #384
  movz x4, #0xFFFA, lsl #48
  add x5, x4, #0x800
  add x6, x4, #0x840
  stp x5, x6, [x29, #0]
  mov x7, #1
  str x7, [x4, #0x810]
  ldp x8, x9, [x0, #40]
  ldr x10, [x0, #56]
  movz x11, #0x03E0, lsl #48
  stp x8, x9, [x29, #16]
  stp x10, x11, [x29, #32]
  orr x12, xzr, #0xFFFFFFFF
  orr x13, xzr, #0xFFFFFFFF00000001
  stp x12, x13, [x29, #48]
  ldp x19, x28, [x0, #0]
  ldp x4, x5, [x0, #16]
  ldr x6, [x0, #32]
  sub x7, x1, #1
  lsl x8, x7, #7
  add x8, x8, #2560
  stp x4, x5, [sp, #96]
  stp x6, x7, [sp, #112]
  str x8, [sp, #128]
L_bkn_loop:
  ldp x12, x13, [x29, #48]
  ldp x14, x15, [sp, #96]
  ldr x16, [sp, #112]
  ldp x0, x1, [x14, #0]
  ldp x2, x3, [x14, #16]
  ldp x20, x21, [x16, #0]
  ldp x22, x23, [x16, #16]
  sub x14, x14, #32
  str x14, [sp, #96]
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x14, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x14
  mul x14, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x14
  mul x14, x23, x0
  umulh x8, x23, x0
  adcs x7, x7, x14
  adc x8, x8, xzr
  mul x14, x20, x1
  adds x5, x5, x14
  mul x14, x21, x1
  adcs x6, x6, x14
  mul x14, x22, x1
  adcs x7, x7, x14
  mul x14, x23, x1
  adcs x8, x8, x14
  adc x9, xzr, xzr
  umulh x14, x20, x1
  adds x6, x6, x14
  umulh x14, x21, x1
  adcs x7, x7, x14
  umulh x14, x22, x1
  adcs x8, x8, x14
  umulh x14, x23, x1
  adc x9, x9, x14
  mul x14, x20, x2
  adds x6, x6, x14
  mul x14, x21, x2
  adcs x7, x7, x14
  mul x14, x22, x2
  adcs x8, x8, x14
  mul x14, x23, x2
  adcs x9, x9, x14
  adc x10, xzr, xzr
  umulh x14, x20, x2
  adds x7, x7, x14
  umulh x14, x21, x2
  adcs x8, x8, x14
  umulh x14, x22, x2
  adcs x9, x9, x14
  umulh x14, x23, x2
  adc x10, x10, x14
  mul x14, x20, x3
  adds x7, x7, x14
  mul x14, x21, x3
  adcs x8, x8, x14
  mul x14, x22, x3
  adcs x9, x9, x14
  mul x14, x23, x3
  adcs x10, x10, x14
  adc x11, xzr, xzr
  umulh x14, x20, x3
  adds x8, x8, x14
  umulh x14, x21, x3
  adcs x9, x9, x14
  umulh x14, x22, x3
  adcs x10, x10, x14
  umulh x14, x23, x3
  adc x11, x11, x14
  adds x5, x5, x4, lsl #32
  extr x15, x5, x4, #32
  adcs x6, x6, x15
  extr x16, x6, x5, #32
  adcs x7, x7, x16
  adcs x17, x4, x5
  adcs x25, x5, x6
  adcs x14, x6, xzr
  adc x24, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x17, x17, x15
  sbcs x25, x25, x16
  sbcs x14, x14, xzr
  sbc x24, x24, xzr
  adds x7, x7, x4
  extr x15, x7, x6, #32
  lsr x16, x7, #32
  adcs x17, x17, x15
  adcs x25, x25, x16
  adcs x14, x14, x7
  adc x24, x24, x7
  subs x26, x14, x15
  sbc x27, x24, x16
  adds x24, x17, x8
  adcs x25, x25, x9
  adcs x26, x26, x10
  adcs x27, x27, x11
  b.cc L_bkn_mm_iq
  adds x24, x24, #1
  sbcs x25, x25, x12
  sbcs x26, x26, xzr
  sbc x27, x27, x13
L_bkn_mm_iq:
  orr x0, x24, x25
  orr x1, x26, x27
  orr x0, x0, x1
  cbz x0, L_bkn_iq_zero
  mov x0, #0
  subs x0, x0, #1
  subs x24, x0, x24
  sbcs x25, x12, x25
  sbcs x26, xzr, x26
  sbc x27, x13, x27
L_bkn_iq_zero:
  stp x24, x25, [sp, #144]
  stp x26, x27, [sp, #160]
  ldr x15, [sp, #104]
  ldp x0, x1, [x15, #0]
  ldp x2, x3, [x15, #16]
  sub x15, x15, #32
  str x15, [sp, #104]
  mul x8, x20, x0
  umulh x9, x20, x0
  mul x24, x21, x0
  umulh x10, x21, x0
  adds x9, x9, x24
  mul x24, x22, x0
  umulh x11, x22, x0
  adcs x10, x10, x24
  mul x24, x23, x0
  umulh x14, x23, x0
  adcs x11, x11, x24
  adc x14, x14, xzr
  mul x24, x20, x1
  adds x9, x9, x24
  mul x24, x21, x1
  adcs x10, x10, x24
  mul x24, x22, x1
  adcs x11, x11, x24
  mul x24, x23, x1
  adcs x14, x14, x24
  adc x15, xzr, xzr
  umulh x24, x20, x1
  adds x10, x10, x24
  umulh x24, x21, x1
  adcs x11, x11, x24
  umulh x24, x22, x1
  adcs x14, x14, x24
  umulh x24, x23, x1
  adc x15, x15, x24
  mul x24, x20, x2
  adds x10, x10, x24
  mul x24, x21, x2
  adcs x11, x11, x24
  mul x24, x22, x2
  adcs x14, x14, x24
  mul x24, x23, x2
  adcs x15, x15, x24
  adc x16, xzr, xzr
  umulh x24, x20, x2
  adds x11, x11, x24
  umulh x24, x21, x2
  adcs x14, x14, x24
  umulh x24, x22, x2
  adcs x15, x15, x24
  umulh x24, x23, x2
  adc x16, x16, x24
  mul x24, x20, x3
  adds x11, x11, x24
  mul x24, x21, x3
  adcs x14, x14, x24
  mul x24, x22, x3
  adcs x15, x15, x24
  mul x24, x23, x3
  adcs x16, x16, x24
  adc x17, xzr, xzr
  umulh x24, x20, x3
  adds x14, x14, x24
  umulh x24, x21, x3
  adcs x15, x15, x24
  umulh x24, x22, x3
  adcs x16, x16, x24
  umulh x24, x23, x3
  adc x17, x17, x24
  adds x9, x9, x8, lsl #32
  extr x25, x9, x8, #32
  adcs x10, x10, x25
  extr x26, x10, x9, #32
  adcs x11, x11, x26
  adcs x27, x8, x9
  adcs x5, x9, x10
  adcs x24, x10, xzr
  adc x4, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x27, x27, x25
  sbcs x5, x5, x26
  sbcs x24, x24, xzr
  sbc x4, x4, xzr
  adds x11, x11, x8
  extr x25, x11, x10, #32
  lsr x26, x11, #32
  adcs x27, x27, x25
  adcs x5, x5, x26
  adcs x24, x24, x11
  adc x4, x4, x11
  subs x6, x24, x25
  sbc x7, x4, x26
  adds x4, x27, x14
  adcs x5, x5, x15
  adcs x6, x6, x16
  adcs x7, x7, x17
  b.cc L_bkn_mm_ia
  adds x4, x4, #1
  sbcs x5, x5, x12
  sbcs x6, x6, xzr
  sbc x7, x7, x13
L_bkn_mm_ia:
  ldr x16, [sp, #112]
  stp x4, x5, [x16, #0]
  stp x6, x7, [x16, #16]
  ldr x27, [sp, #128]
  ldp x0, x1, [x19, #96]
  ldp x2, x3, [x19, #112]
  mov x4, x0
  mov x5, x1
  mov x6, x2
  mov x7, x3
  mov x20, x0
  mov x21, x1
  mov x22, x2
  mov x23, x3
  ldr x16, [x19, #256]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  cset x24, hs
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  cset x25, hs
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  cset x26, hs
  ldr x16, [x19, #264]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #272]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #280]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #288]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #296]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #304]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  ldr x16, [x19, #312]
  add x16, x16, x27
  ld64b x8, [x16]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x24, x24, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x25, x25, xzr
  add x16, x16, #64
  ld64b x8, [x16]
  adds x20, x20, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  adc x26, x26, xzr
  sub x27, x27, #128
  str x27, [sp, #128]
  ldp x12, x13, [x29, #48]
  lsl x8, x24, #32
  sub x9, x8, x24
  adds x0, x0, x24
  adcs x1, x1, xzr
  adcs x2, x2, xzr
  adcs x3, x3, x9
  adc x24, xzr, xzr
  subs x1, x1, x8
  sbcs x2, x2, xzr
  sbcs x3, x3, xzr
  sbc x24, x24, xzr
  cbnz x24, L_bkn_c0_fix
L_bkn_c0_chk_p:
  adds x8, x0, #1
  sbcs x9, x1, x12
  sbcs xzr, x2, xzr
  sbcs xzr, x3, x13
  b.cc L_bkn_c0_done
  adds x0, x0, #1
  sbcs x1, x1, x12
  sbcs x2, x2, xzr
  sbc x3, x3, x13
  b L_bkn_c0_done
L_bkn_c0_fix:
  tbnz x24, #63, L_bkn_c0_neg
  adds x0, x0, #1
  sbcs x1, x1, x12
  sbcs x2, x2, xzr
  sbc x3, x3, x13
  b L_bkn_c0_chk_p
L_bkn_c0_neg:
  subs x0, x0, #1
  adcs x1, x1, x12
  adcs x2, x2, xzr
  adc x3, x3, x13
L_bkn_c0_done:
  lsl x8, x25, #32
  sub x9, x8, x25
  adds x4, x4, x25
  adcs x5, x5, xzr
  adcs x6, x6, xzr
  adcs x7, x7, x9
  adc x25, xzr, xzr
  subs x5, x5, x8
  sbcs x6, x6, xzr
  sbcs x7, x7, xzr
  sbc x25, x25, xzr
  cbnz x25, L_bkn_c1_fix
L_bkn_c1_chk_p:
  adds x8, x4, #1
  sbcs x9, x5, x12
  sbcs xzr, x6, xzr
  sbcs xzr, x7, x13
  b.cc L_bkn_c1_done
  adds x4, x4, #1
  sbcs x5, x5, x12
  sbcs x6, x6, xzr
  sbc x7, x7, x13
  b L_bkn_c1_done
L_bkn_c1_fix:
  tbnz x25, #63, L_bkn_c1_neg
  adds x4, x4, #1
  sbcs x5, x5, x12
  sbcs x6, x6, xzr
  sbc x7, x7, x13
  b L_bkn_c1_chk_p
L_bkn_c1_neg:
  subs x4, x4, #1
  adcs x5, x5, x12
  adcs x6, x6, xzr
  adc x7, x7, x13
L_bkn_c1_done:
  lsl x8, x26, #32
  sub x9, x8, x26
  adds x20, x20, x26
  adcs x21, x21, xzr
  adcs x22, x22, xzr
  adcs x23, x23, x9
  adc x26, xzr, xzr
  subs x21, x21, x8
  sbcs x22, x22, xzr
  sbcs x23, x23, xzr
  sbc x26, x26, xzr
  cbnz x26, L_bkn_c2_fix
L_bkn_c2_chk_p:
  adds x8, x20, #1
  sbcs x9, x21, x12
  sbcs xzr, x22, xzr
  sbcs xzr, x23, x13
  b.cc L_bkn_c2_done
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
  b L_bkn_c2_done
L_bkn_c2_fix:
  tbnz x26, #63, L_bkn_c2_neg
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
  b L_bkn_c2_chk_p
L_bkn_c2_neg:
  subs x20, x20, #1
  adcs x21, x21, x12
  adcs x22, x22, xzr
  adc x23, x23, x13
L_bkn_c2_done:
  stp x0, x1, [sp, #176]
  stp x2, x3, [sp, #192]
  stp x4, x5, [sp, #208]
  stp x6, x7, [sp, #224]
  stp x20, x21, [sp, #240]
  stp x22, x23, [sp, #256]
  ldp x12, x13, [x29, #48]
  ldp x20, x21, [sp, #144]
  ldp x22, x23, [sp, #160]
  ldp x0, x1, [sp, #176]
  ldp x2, x3, [sp, #192]
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x14, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x14
  mul x14, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x14
  mul x14, x23, x0
  umulh x8, x23, x0
  adcs x7, x7, x14
  adc x8, x8, xzr
  mul x14, x20, x1
  adds x5, x5, x14
  mul x14, x21, x1
  adcs x6, x6, x14
  mul x14, x22, x1
  adcs x7, x7, x14
  mul x14, x23, x1
  adcs x8, x8, x14
  adc x9, xzr, xzr
  umulh x14, x20, x1
  adds x6, x6, x14
  umulh x14, x21, x1
  adcs x7, x7, x14
  umulh x14, x22, x1
  adcs x8, x8, x14
  umulh x14, x23, x1
  adc x9, x9, x14
  mul x14, x20, x2
  adds x6, x6, x14
  mul x14, x21, x2
  adcs x7, x7, x14
  mul x14, x22, x2
  adcs x8, x8, x14
  mul x14, x23, x2
  adcs x9, x9, x14
  adc x10, xzr, xzr
  umulh x14, x20, x2
  adds x7, x7, x14
  umulh x14, x21, x2
  adcs x8, x8, x14
  umulh x14, x22, x2
  adcs x9, x9, x14
  umulh x14, x23, x2
  adc x10, x10, x14
  mul x14, x20, x3
  adds x7, x7, x14
  mul x14, x21, x3
  adcs x8, x8, x14
  mul x14, x22, x3
  adcs x9, x9, x14
  mul x14, x23, x3
  adcs x10, x10, x14
  adc x11, xzr, xzr
  umulh x14, x20, x3
  adds x8, x8, x14
  umulh x14, x21, x3
  adcs x9, x9, x14
  umulh x14, x22, x3
  adcs x10, x10, x14
  umulh x14, x23, x3
  adc x11, x11, x14
  adds x5, x5, x4, lsl #32
  extr x15, x5, x4, #32
  adcs x6, x6, x15
  extr x16, x6, x5, #32
  adcs x7, x7, x16
  adcs x17, x4, x5
  adcs x21, x5, x6
  adcs x14, x6, xzr
  adc x20, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x17, x17, x15
  sbcs x21, x21, x16
  sbcs x14, x14, xzr
  sbc x20, x20, xzr
  adds x7, x7, x4
  extr x15, x7, x6, #32
  lsr x16, x7, #32
  adcs x17, x17, x15
  adcs x21, x21, x16
  adcs x14, x14, x7
  adc x20, x20, x7
  subs x22, x14, x15
  sbc x23, x20, x16
  adds x20, x17, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  b.cc L_bkn_m12_0
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
L_bkn_m12_0:
  ldp x0, x1, [x19, #64]
  ldp x2, x3, [x19, #80]
  ldp x4, x5, [x28, #0]
  ldp x6, x7, [x28, #16]
  subs x0, x0, x4
  sbcs x1, x1, x5
  sbcs x2, x2, x6
  sbcs x3, x3, x7
  b.cs L_bkn_td_0
  subs x0, x0, #1
  adcs x1, x1, x12
  adcs x2, x2, xzr
  adc x3, x3, x13
L_bkn_td_0:
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x24, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x24
  mul x24, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x24
  mul x24, x23, x0
  umulh x14, x23, x0
  adcs x7, x7, x24
  adc x14, x14, xzr
  mul x24, x20, x1
  adds x5, x5, x24
  mul x24, x21, x1
  adcs x6, x6, x24
  mul x24, x22, x1
  adcs x7, x7, x24
  mul x24, x23, x1
  adcs x14, x14, x24
  adc x15, xzr, xzr
  umulh x24, x20, x1
  adds x6, x6, x24
  umulh x24, x21, x1
  adcs x7, x7, x24
  umulh x24, x22, x1
  adcs x14, x14, x24
  umulh x24, x23, x1
  adc x15, x15, x24
  mul x24, x20, x2
  adds x6, x6, x24
  mul x24, x21, x2
  adcs x7, x7, x24
  mul x24, x22, x2
  adcs x14, x14, x24
  mul x24, x23, x2
  adcs x15, x15, x24
  adc x16, xzr, xzr
  umulh x24, x20, x2
  adds x7, x7, x24
  umulh x24, x21, x2
  adcs x14, x14, x24
  umulh x24, x22, x2
  adcs x15, x15, x24
  umulh x24, x23, x2
  adc x16, x16, x24
  mul x24, x20, x3
  adds x7, x7, x24
  mul x24, x21, x3
  adcs x14, x14, x24
  mul x24, x22, x3
  adcs x15, x15, x24
  mul x24, x23, x3
  adcs x16, x16, x24
  adc x17, xzr, xzr
  umulh x24, x20, x3
  adds x14, x14, x24
  umulh x24, x21, x3
  adcs x15, x15, x24
  umulh x24, x22, x3
  adcs x16, x16, x24
  umulh x24, x23, x3
  adc x17, x17, x24
  adds x5, x5, x4, lsl #32
  extr x25, x5, x4, #32
  adcs x6, x6, x25
  extr x26, x6, x5, #32
  adcs x7, x7, x26
  adcs x27, x4, x5
  adcs x9, x5, x6
  adcs x24, x6, xzr
  adc x8, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x27, x27, x25
  sbcs x9, x9, x26
  sbcs x24, x24, xzr
  sbc x8, x8, xzr
  adds x7, x7, x4
  extr x25, x7, x6, #32
  lsr x26, x7, #32
  adcs x27, x27, x25
  adcs x9, x9, x26
  adcs x24, x24, x7
  adc x8, x8, x7
  subs x10, x24, x25
  sbc x11, x8, x26
  adds x8, x27, x14
  adcs x9, x9, x15
  adcs x10, x10, x16
  adcs x11, x11, x17
  b.cc L_bkn_mi1_0
  adds x8, x8, #1
  sbcs x9, x9, x12
  sbcs x10, x10, xzr
  sbc x11, x11, x13
L_bkn_mi1_0:
  ldr x3, [x28, #96]
  mul x0, x20, x3
  umulh x1, x20, x3
  mul x2, x21, x3
  umulh x4, x21, x3
  adds x1, x1, x2
  mul x2, x22, x3
  umulh x5, x22, x3
  adcs x2, x2, x4
  mul x4, x23, x3
  umulh x6, x23, x3
  adcs x4, x4, x5
  adc x5, x6, xzr
  lsr x6, x0, #32
  subs x7, x0, x0, lsl #32
  sbc x14, x0, x6
  adds x1, x1, x0, lsl #32
  adcs x2, x2, x6
  adcs x4, x4, x7
  adcs x5, x5, x14
  adc x15, xzr, xzr
  subs x1, x8, x1
  sbcs x2, x9, x2
  sbcs x4, x10, x4
  sbcs x5, x11, x5
  sbc x15, xzr, x15
  cbz x15, L_bkn_i2ok_0
  subs x1, x1, #1
  adcs x2, x2, x12
  adcs x4, x4, xzr
  adcs x5, x5, x13
  adc x15, x15, xzr
  cbz x15, L_bkn_i2ok_0
  subs x1, x1, #1
  adcs x2, x2, x12
  adcs x4, x4, xzr
  adc x5, x5, x13
L_bkn_i2ok_0:
  stp x1, x2, [sp, #272]
  stp x4, x5, [sp, #288]
  add x0, x28, #128
  bl L_k6_ldec_emit_one
  ldp x8, x9, [sp, #272]
  ldp x10, x11, [sp, #288]
  add x0, x28, #192
  bl L_k6_ldec_emit_one
  ldp x12, x13, [x29, #48]
  ldp x20, x21, [sp, #144]
  ldp x22, x23, [sp, #160]
  ldp x0, x1, [sp, #208]
  ldp x2, x3, [sp, #224]
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x14, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x14
  mul x14, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x14
  mul x14, x23, x0
  umulh x8, x23, x0
  adcs x7, x7, x14
  adc x8, x8, xzr
  mul x14, x20, x1
  adds x5, x5, x14
  mul x14, x21, x1
  adcs x6, x6, x14
  mul x14, x22, x1
  adcs x7, x7, x14
  mul x14, x23, x1
  adcs x8, x8, x14
  adc x9, xzr, xzr
  umulh x14, x20, x1
  adds x6, x6, x14
  umulh x14, x21, x1
  adcs x7, x7, x14
  umulh x14, x22, x1
  adcs x8, x8, x14
  umulh x14, x23, x1
  adc x9, x9, x14
  mul x14, x20, x2
  adds x6, x6, x14
  mul x14, x21, x2
  adcs x7, x7, x14
  mul x14, x22, x2
  adcs x8, x8, x14
  mul x14, x23, x2
  adcs x9, x9, x14
  adc x10, xzr, xzr
  umulh x14, x20, x2
  adds x7, x7, x14
  umulh x14, x21, x2
  adcs x8, x8, x14
  umulh x14, x22, x2
  adcs x9, x9, x14
  umulh x14, x23, x2
  adc x10, x10, x14
  mul x14, x20, x3
  adds x7, x7, x14
  mul x14, x21, x3
  adcs x8, x8, x14
  mul x14, x22, x3
  adcs x9, x9, x14
  mul x14, x23, x3
  adcs x10, x10, x14
  adc x11, xzr, xzr
  umulh x14, x20, x3
  adds x8, x8, x14
  umulh x14, x21, x3
  adcs x9, x9, x14
  umulh x14, x22, x3
  adcs x10, x10, x14
  umulh x14, x23, x3
  adc x11, x11, x14
  adds x5, x5, x4, lsl #32
  extr x15, x5, x4, #32
  adcs x6, x6, x15
  extr x16, x6, x5, #32
  adcs x7, x7, x16
  adcs x17, x4, x5
  adcs x21, x5, x6
  adcs x14, x6, xzr
  adc x20, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x17, x17, x15
  sbcs x21, x21, x16
  sbcs x14, x14, xzr
  sbc x20, x20, xzr
  adds x7, x7, x4
  extr x15, x7, x6, #32
  lsr x16, x7, #32
  adcs x17, x17, x15
  adcs x21, x21, x16
  adcs x14, x14, x7
  adc x20, x20, x7
  subs x22, x14, x15
  sbc x23, x20, x16
  adds x20, x17, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  b.cc L_bkn_m12_1
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
L_bkn_m12_1:
  ldp x0, x1, [x19, #64]
  ldp x2, x3, [x19, #80]
  ldp x4, x5, [x28, #32]
  ldp x6, x7, [x28, #48]
  subs x0, x0, x4
  sbcs x1, x1, x5
  sbcs x2, x2, x6
  sbcs x3, x3, x7
  b.cs L_bkn_td_1
  subs x0, x0, #1
  adcs x1, x1, x12
  adcs x2, x2, xzr
  adc x3, x3, x13
L_bkn_td_1:
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x24, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x24
  mul x24, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x24
  mul x24, x23, x0
  umulh x14, x23, x0
  adcs x7, x7, x24
  adc x14, x14, xzr
  mul x24, x20, x1
  adds x5, x5, x24
  mul x24, x21, x1
  adcs x6, x6, x24
  mul x24, x22, x1
  adcs x7, x7, x24
  mul x24, x23, x1
  adcs x14, x14, x24
  adc x15, xzr, xzr
  umulh x24, x20, x1
  adds x6, x6, x24
  umulh x24, x21, x1
  adcs x7, x7, x24
  umulh x24, x22, x1
  adcs x14, x14, x24
  umulh x24, x23, x1
  adc x15, x15, x24
  mul x24, x20, x2
  adds x6, x6, x24
  mul x24, x21, x2
  adcs x7, x7, x24
  mul x24, x22, x2
  adcs x14, x14, x24
  mul x24, x23, x2
  adcs x15, x15, x24
  adc x16, xzr, xzr
  umulh x24, x20, x2
  adds x7, x7, x24
  umulh x24, x21, x2
  adcs x14, x14, x24
  umulh x24, x22, x2
  adcs x15, x15, x24
  umulh x24, x23, x2
  adc x16, x16, x24
  mul x24, x20, x3
  adds x7, x7, x24
  mul x24, x21, x3
  adcs x14, x14, x24
  mul x24, x22, x3
  adcs x15, x15, x24
  mul x24, x23, x3
  adcs x16, x16, x24
  adc x17, xzr, xzr
  umulh x24, x20, x3
  adds x14, x14, x24
  umulh x24, x21, x3
  adcs x15, x15, x24
  umulh x24, x22, x3
  adcs x16, x16, x24
  umulh x24, x23, x3
  adc x17, x17, x24
  adds x5, x5, x4, lsl #32
  extr x25, x5, x4, #32
  adcs x6, x6, x25
  extr x26, x6, x5, #32
  adcs x7, x7, x26
  adcs x27, x4, x5
  adcs x9, x5, x6
  adcs x24, x6, xzr
  adc x8, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x27, x27, x25
  sbcs x9, x9, x26
  sbcs x24, x24, xzr
  sbc x8, x8, xzr
  adds x7, x7, x4
  extr x25, x7, x6, #32
  lsr x26, x7, #32
  adcs x27, x27, x25
  adcs x9, x9, x26
  adcs x24, x24, x7
  adc x8, x8, x7
  subs x10, x24, x25
  sbc x11, x8, x26
  adds x8, x27, x14
  adcs x9, x9, x15
  adcs x10, x10, x16
  adcs x11, x11, x17
  b.cc L_bkn_mi1_1
  adds x8, x8, #1
  sbcs x9, x9, x12
  sbcs x10, x10, xzr
  sbc x11, x11, x13
L_bkn_mi1_1:
  ldr x3, [x28, #104]
  mul x0, x20, x3
  umulh x1, x20, x3
  mul x2, x21, x3
  umulh x4, x21, x3
  adds x1, x1, x2
  mul x2, x22, x3
  umulh x5, x22, x3
  adcs x2, x2, x4
  mul x4, x23, x3
  umulh x6, x23, x3
  adcs x4, x4, x5
  adc x5, x6, xzr
  lsr x6, x0, #32
  subs x7, x0, x0, lsl #32
  sbc x14, x0, x6
  adds x1, x1, x0, lsl #32
  adcs x2, x2, x6
  adcs x4, x4, x7
  adcs x5, x5, x14
  adc x15, xzr, xzr
  subs x1, x8, x1
  sbcs x2, x9, x2
  sbcs x4, x10, x4
  sbcs x5, x11, x5
  sbc x15, xzr, x15
  cbz x15, L_bkn_i2ok_1
  subs x1, x1, #1
  adcs x2, x2, x12
  adcs x4, x4, xzr
  adcs x5, x5, x13
  adc x15, x15, xzr
  cbz x15, L_bkn_i2ok_1
  subs x1, x1, #1
  adcs x2, x2, x12
  adcs x4, x4, xzr
  adc x5, x5, x13
L_bkn_i2ok_1:
  stp x1, x2, [sp, #272]
  stp x4, x5, [sp, #288]
  add x0, x28, #256
  bl L_k6_ldec_emit_one
  ldp x8, x9, [sp, #272]
  ldp x10, x11, [sp, #288]
  add x0, x28, #320
  bl L_k6_ldec_emit_one
  ldp x12, x13, [x29, #48]
  ldp x20, x21, [sp, #144]
  ldp x22, x23, [sp, #160]
  ldp x0, x1, [sp, #240]
  ldp x2, x3, [sp, #256]
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x14, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x14
  mul x14, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x14
  mul x14, x23, x0
  umulh x8, x23, x0
  adcs x7, x7, x14
  adc x8, x8, xzr
  mul x14, x20, x1
  adds x5, x5, x14
  mul x14, x21, x1
  adcs x6, x6, x14
  mul x14, x22, x1
  adcs x7, x7, x14
  mul x14, x23, x1
  adcs x8, x8, x14
  adc x9, xzr, xzr
  umulh x14, x20, x1
  adds x6, x6, x14
  umulh x14, x21, x1
  adcs x7, x7, x14
  umulh x14, x22, x1
  adcs x8, x8, x14
  umulh x14, x23, x1
  adc x9, x9, x14
  mul x14, x20, x2
  adds x6, x6, x14
  mul x14, x21, x2
  adcs x7, x7, x14
  mul x14, x22, x2
  adcs x8, x8, x14
  mul x14, x23, x2
  adcs x9, x9, x14
  adc x10, xzr, xzr
  umulh x14, x20, x2
  adds x7, x7, x14
  umulh x14, x21, x2
  adcs x8, x8, x14
  umulh x14, x22, x2
  adcs x9, x9, x14
  umulh x14, x23, x2
  adc x10, x10, x14
  mul x14, x20, x3
  adds x7, x7, x14
  mul x14, x21, x3
  adcs x8, x8, x14
  mul x14, x22, x3
  adcs x9, x9, x14
  mul x14, x23, x3
  adcs x10, x10, x14
  adc x11, xzr, xzr
  umulh x14, x20, x3
  adds x8, x8, x14
  umulh x14, x21, x3
  adcs x9, x9, x14
  umulh x14, x22, x3
  adcs x10, x10, x14
  umulh x14, x23, x3
  adc x11, x11, x14
  adds x5, x5, x4, lsl #32
  extr x15, x5, x4, #32
  adcs x6, x6, x15
  extr x16, x6, x5, #32
  adcs x7, x7, x16
  adcs x17, x4, x5
  adcs x21, x5, x6
  adcs x14, x6, xzr
  adc x20, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x17, x17, x15
  sbcs x21, x21, x16
  sbcs x14, x14, xzr
  sbc x20, x20, xzr
  adds x7, x7, x4
  extr x15, x7, x6, #32
  lsr x16, x7, #32
  adcs x17, x17, x15
  adcs x21, x21, x16
  adcs x14, x14, x7
  adc x20, x20, x7
  subs x22, x14, x15
  sbc x23, x20, x16
  adds x20, x17, x8
  adcs x21, x21, x9
  adcs x22, x22, x10
  adcs x23, x23, x11
  b.cc L_bkn_m12_2
  adds x20, x20, #1
  sbcs x21, x21, x12
  sbcs x22, x22, xzr
  sbc x23, x23, x13
L_bkn_m12_2:
  ldp x0, x1, [x19, #64]
  ldp x2, x3, [x19, #80]
  ldp x4, x5, [x28, #64]
  ldp x6, x7, [x28, #80]
  subs x0, x0, x4
  sbcs x1, x1, x5
  sbcs x2, x2, x6
  sbcs x3, x3, x7
  b.cs L_bkn_td_2
  subs x0, x0, #1
  adcs x1, x1, x12
  adcs x2, x2, xzr
  adc x3, x3, x13
L_bkn_td_2:
  mul x4, x20, x0
  umulh x5, x20, x0
  mul x24, x21, x0
  umulh x6, x21, x0
  adds x5, x5, x24
  mul x24, x22, x0
  umulh x7, x22, x0
  adcs x6, x6, x24
  mul x24, x23, x0
  umulh x14, x23, x0
  adcs x7, x7, x24
  adc x14, x14, xzr
  mul x24, x20, x1
  adds x5, x5, x24
  mul x24, x21, x1
  adcs x6, x6, x24
  mul x24, x22, x1
  adcs x7, x7, x24
  mul x24, x23, x1
  adcs x14, x14, x24
  adc x15, xzr, xzr
  umulh x24, x20, x1
  adds x6, x6, x24
  umulh x24, x21, x1
  adcs x7, x7, x24
  umulh x24, x22, x1
  adcs x14, x14, x24
  umulh x24, x23, x1
  adc x15, x15, x24
  mul x24, x20, x2
  adds x6, x6, x24
  mul x24, x21, x2
  adcs x7, x7, x24
  mul x24, x22, x2
  adcs x14, x14, x24
  mul x24, x23, x2
  adcs x15, x15, x24
  adc x16, xzr, xzr
  umulh x24, x20, x2
  adds x7, x7, x24
  umulh x24, x21, x2
  adcs x14, x14, x24
  umulh x24, x22, x2
  adcs x15, x15, x24
  umulh x24, x23, x2
  adc x16, x16, x24
  mul x24, x20, x3
  adds x7, x7, x24
  mul x24, x21, x3
  adcs x14, x14, x24
  mul x24, x22, x3
  adcs x15, x15, x24
  mul x24, x23, x3
  adcs x16, x16, x24
  adc x17, xzr, xzr
  umulh x24, x20, x3
  adds x14, x14, x24
  umulh x24, x21, x3
  adcs x15, x15, x24
  umulh x24, x22, x3
  adcs x16, x16, x24
  umulh x24, x23, x3
  adc x17, x17, x24
  adds x5, x5, x4, lsl #32
  extr x25, x5, x4, #32
  adcs x6, x6, x25
  extr x26, x6, x5, #32
  adcs x7, x7, x26
  adcs x27, x4, x5
  adcs x9, x5, x6
  adcs x24, x6, xzr
  adc x8, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x27, x27, x25
  sbcs x9, x9, x26
  sbcs x24, x24, xzr
  sbc x8, x8, xzr
  adds x7, x7, x4
  extr x25, x7, x6, #32
  lsr x26, x7, #32
  adcs x27, x27, x25
  adcs x9, x9, x26
  adcs x24, x24, x7
  adc x8, x8, x7
  subs x10, x24, x25
  sbc x11, x8, x26
  adds x8, x27, x14
  adcs x9, x9, x15
  adcs x10, x10, x16
  adcs x11, x11, x17
  b.cc L_bkn_mi1_2
  adds x8, x8, #1
  sbcs x9, x9, x12
  sbcs x10, x10, xzr
  sbc x11, x11, x13
L_bkn_mi1_2:
  ldr x3, [x28, #112]
  mul x0, x20, x3
  umulh x1, x20, x3
  mul x2, x21, x3
  umulh x4, x21, x3
  adds x1, x1, x2
  mul x2, x22, x3
  umulh x5, x22, x3
  adcs x2, x2, x4
  mul x4, x23, x3
  umulh x6, x23, x3
  adcs x4, x4, x5
  adc x5, x6, xzr
  lsr x6, x0, #32
  subs x7, x0, x0, lsl #32
  sbc x14, x0, x6
  adds x1, x1, x0, lsl #32
  adcs x2, x2, x6
  adcs x4, x4, x7
  adcs x5, x5, x14
  adc x15, xzr, xzr
  subs x1, x8, x1
  sbcs x2, x9, x2
  sbcs x4, x10, x4
  sbcs x5, x11, x5
  sbc x15, xzr, x15
  cbz x15, L_bkn_i2ok_2
  subs x1, x1, #1
  adcs x2, x2, x12
  adcs x4, x4, xzr
  adcs x5, x5, x13
  adc x15, x15, xzr
  cbz x15, L_bkn_i2ok_2
  subs x1, x1, #1
  adcs x2, x2, x12
  adcs x4, x4, xzr
  adc x5, x5, x13
L_bkn_i2ok_2:
  stp x1, x2, [sp, #272]
  stp x4, x5, [sp, #288]
  add x0, x28, #384
  bl L_k6_ldec_emit_one
  ldp x8, x9, [sp, #272]
  ldp x10, x11, [sp, #288]
  add x0, x28, #448
  bl L_k6_ldec_emit_one
  sub x28, x28, #512
  ldr x7, [sp, #120]
  subs x7, x7, #1
  str x7, [sp, #120]
  b.pl L_bkn_loop
  movz x4, #0xFFFA, lsl #48
  str xzr, [x4, #0x810]
  ldp x29, x30, [sp, #80]
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #464
  ret

