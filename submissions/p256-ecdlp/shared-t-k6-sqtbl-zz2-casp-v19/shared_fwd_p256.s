.text
.p2align 2

// ============================================================================
// 1. yprep_k6_p256: Cohort-leader per-Y setup (512B Y_K6_CTX + 13 K6 latches)
// Args: x0 = yctx (512B, 64B-aligned), x1 = &tx_mont, x2 = &ty_mont,
//     x3 = y_tag, x4 = sig_flags (bit 1: negate t_std for neg test)
// ============================================================================
.globl yprep_k6_p256
yprep_k6_p256:
  stp x19, x20, [sp, #-320]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x27, x30, [sp, #64]
  mov x19, x0
  mov x20, x1
  mov x21, x2
  mov x22, x3
  mov x23, x4
  mov x4, #1
  stp x4, xzr, [sp, #80]
  stp xzr, xzr, [sp, #96]
  add x0, x19, #64
  mov x1, x20
  add x2, sp, #80
  bl gfp_mul_p256
  ldp x4, x5, [x20, #0]
  ldp x6, x7, [x20, #16]
  stp x4, x5, [sp, #112]
  stp x6, x7, [sp, #128]
  tbz x23, #1, L_ypk6_t_pos
  stp xzr, xzr, [sp, #80]
  stp xzr, xzr, [sp, #96]
  add x0, x19, #64
  add x1, sp, #80
  add x2, x19, #64
  bl gfp_sub_mod_p
L_ypk6_t_pos:
  add x0, sp, #144
  add x1, sp, #112
  bl gfp_sqr_p256
  add x0, sp, #176
  add x1, sp, #144
  add x2, sp, #112
  bl gfp_mul_p256
  add x0, sp, #208
  add x1, sp, #144
  bl gfp_sqr_p256
  ldp x4, x5, [sp, #208]
  ldp x6, x7, [sp, #224]
  stp x4, x5, [x19, #96]
  stp x6, x7, [x19, #112]
  tbz x23, #0, L_ypk6_t4_pos
  stp xzr, xzr, [sp, #80]
  stp xzr, xzr, [sp, #96]
  add x0, x19, #96
  add x1, sp, #80
  add x2, x19, #96
  bl gfp_sub_mod_p
L_ypk6_t4_pos:
  add x0, sp, #240
  add x1, sp, #208
  add x2, sp, #112
  bl gfp_mul_p256
  add x0, x19, #384
  add x1, sp, #176
  bl gfp_sqr_p256
  movz x24, #0xFA00, lsl #48
  movz x25, #0x0000, lsl #48
  movk x25, #0x4000, lsl #32
  ldp x4, x5, [sp, #112]
  ldr x6, [sp, #128]
  and x7, x5, #0xFFFFFFFF
  extr x8, x6, x5, #32
  lsr x9, x6, #32
  stp x4, x8, [x19, #128]
  add x10, x24, x7, lsl #14
  add x24, x24, x25
  add x11, x24, x9, lsl #14
  add x24, x24, x25
  stp x10, x11, [x19, #256]
  ldp x4, x5, [sp, #136]
  ldr x6, [sp, #152]
  and x7, x5, #0xFFFFFFFF
  extr x8, x6, x5, #32
  lsr x9, x6, #32
  stp x4, x8, [x19, #144]
  add x10, x24, x7, lsl #14
  add x24, x24, x25
  add x11, x24, x9, lsl #14
  add x24, x24, x25
  stp x10, x11, [x19, #272]
  ldp x4, x5, [sp, #160]
  ldr x6, [sp, #176]
  and x7, x5, #0xFFFFFFFF
  extr x8, x6, x5, #32
  lsr x9, x6, #32
  stp x4, x8, [x19, #160]
  add x10, x24, x7, lsl #14
  add x24, x24, x25
  add x11, x24, x9, lsl #14
  add x24, x24, x25
  stp x10, x11, [x19, #288]
  ldp x4, x5, [sp, #184]
  ldr x6, [sp, #200]
  and x7, x5, #0xFFFFFFFF
  extr x8, x6, x5, #32
  lsr x9, x6, #32
  stp x4, x8, [x19, #176]
  add x10, x24, x7, lsl #14
  add x24, x24, x25
  add x11, x24, x9, lsl #14
  add x24, x24, x25
  stp x10, x11, [x19, #304]
  movz x24, #0xFA10, lsl #48
  movz x25, #0x0008, lsl #48
  orr x26, xzr, #0x7FFFFFFFFF
  orr x27, xzr, #0x3FFFFFFFFF
  ldp x4, x5, [sp, #208]
  ldp x6, x7, [sp, #224]
  ldp x8, x9, [sp, #240]
  ldp x10, x11, [sp, #256]
  and x12, x5, x26
  str x4, [x19, #192]
  add x13, x24, x12, lsl #12
  str x13, [x19, #320]
  add x24, x24, x25
  extr x12, x6, x5, #39
  extr x13, x7, x6, #39
  and x13, x13, x26
  str x12, [x19, #200]
  add x14, x24, x13, lsl #12
  str x14, [x19, #328]
  add x24, x24, x25
  extr x12, x8, x7, #14
  lsr x13, x8, #14
  and x13, x13, x27
  str x12, [x19, #208]
  add x14, x24, x13, lsl #12
  str x14, [x19, #336]
  add x24, x24, x25
  extr x12, x9, x8, #52
  extr x13, x10, x9, #52
  and x13, x13, x27
  str x12, [x19, #216]
  add x14, x24, x13, lsl #12
  str x14, [x19, #344]
  add x24, x24, x25
  extr x12, x11, x10, #26
  lsr x13, x11, #26
  str x12, [x19, #224]
  stp xzr, xzr, [x19, #232]
  str xzr, [x19, #248]
  add x14, x24, x13, lsl #12
  str x14, [x19, #352]
  stp xzr, xzr, [x19, #360]
  str xzr, [x19, #376]
  movz x24, #0xFFFA, lsl #48
  add x24, x24, #0x900
  add x25, x19, #128
  ld64b x4, [x25]
  st64b x4, [x24]
  add x25, x19, #192
  add x24, x24, #64
  ld64b x4, [x25]
  st64b x4, [x24]
  mov x4, #1
  stp x4, xzr, [sp, #80]
  stp xzr, xzr, [sp, #96]
  add x0, sp, #112
  mov x1, x21
  add x2, sp, #80
  bl gfp_mul_p256
  add x0, sp, #112
  add x1, sp, #112
  add x2, sp, #112
  bl gfp_add_mod_p_canon
  add x0, sp, #144
  add x1, sp, #112
  bl yprep_frac256_p256
  ldp x4, x5, [sp, #144]
  ldp x6, x7, [sp, #160]
  str x4, [x19, #24]
  stp x5, x6, [x19, #32]
  stp x7, x22, [x19, #48]
  ldp x4, x5, [sp, #176]
  ldp x6, x7, [sp, #192]
  stp x4, x5, [sp, #112]
  stp x6, x7, [sp, #128]
  add x0, sp, #144
  add x1, sp, #112
  bl yprep_frac256_p256
  ldp x4, x5, [sp, #152]
  ldr x6, [sp, #168]
  stp x4, x5, [x19, #0]
  str x6, [x19, #16]
  mov x24, #4
  stp x24, xzr, [x19, #416]
  stp xzr, xzr, [x19, #432]
  ldp x3, x4, [sp, #144]
  ldp x5, x6, [sp, #160]
  adds xzr, x3, x3
  adcs x4, x4, x24
  adcs x5, x5, xzr
  adc x6, x6, xzr
  stp x4, x5, [x19, #448]
  stp x6, xzr, [x19, #464]
  add x0, sp, #112
  add x1, sp, #112
  add x2, sp, #112
  bl gfp_add_mod_p_canon
  add x0, sp, #144
  add x1, sp, #112
  bl yprep_frac256_p256
  ldp x3, x4, [sp, #144]
  ldp x5, x6, [sp, #160]
  adds xzr, x3, x3
  adcs x4, x4, x24
  adcs x5, x5, xzr
  adc x6, x6, xzr
  stp x4, x5, [x19, #480]
  stp x6, xzr, [x19, #496]
  ldp x27, x30, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #320
  ret

// ============================================================================
// 2. ylatch_k6_p256: Follower per-Y 13-bank latch install (4 LS64 insns)
// Args: x0 = yctx (512B, 64B-aligned)
// ============================================================================
.globl ylatch_k6_p256
ylatch_k6_p256:
  movz x1, #0xFFFA, lsl #48
  add x1, x1, #0x900
  add x2, x0, #128
  ld64b x4, [x2]
  st64b x4, [x1]
  add x2, x0, #192
  add x1, x1, #64
  ld64b x4, [x2]
  st64b x4, [x1]
  ret

// ============================================================================
// 3. fwd_k6_p256: K=6 sextic forward product (processes pairs of hexads = 12 X-pts/iter!)
// Args: x0 = yctx, x1 = q_buf (stores Q_{2g}, Q_{2g+1} at 64B/pair),
//     x2 = pref_buf (64B/hexad: pref[h] = prefix before hexad h; pref[0] = acc_in),
//     x3 = acc_ptr (in/out 32B running batch Montgomery product),
//     x4 = n_hex_pairs (N_HEX / 2; e.g. 40 for M_X = 480)
// ============================================================================
.globl fwd_k6_p256
fwd_k6_p256:
  stp x19, x20, [sp, #-144]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x27, x28, [sp, #64]
  stp x29, x30, [sp, #80]
  stp x3, x4, [sp, #96]
  mov x19, x0
  mov x20, x1
  mov x21, x2
  mov x22, #0
  mov x23, x4
  orr x28, xzr, #0xFFFFFFFF
  orr x29, xzr, #0xFFFFFFFF00000001
  ldp x24, x25, [x3, #0]
  ldp x26, x27, [x3, #16]
L_fk6_loop:
  stp x24, x25, [x21, #0]
  stp x26, x27, [x21, #16]
  stp x24, x25, [sp, #112]
  stp x26, x27, [sp, #128]
  ldp x0, x1, [x19, #384]
  ldp x2, x3, [x19, #400]
  mov x4, x0
  mov x5, x1
  mov x6, x2
  mov x7, x3
  ldr x24, [x19, #256]
  add x24, x24, x22
  ld64b x8, [x24]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  cset x16, hs
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  cset x17, hs
  ldp x24, x25, [x19, #264]
  add x24, x24, x22
  ld64b x8, [x24]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  add x25, x25, x22
  ld64b x8, [x25]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  ldp x24, x25, [x19, #280]
  add x24, x24, x22
  ld64b x8, [x24]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  add x25, x25, x22
  ld64b x8, [x25]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  ldp x24, x25, [x19, #296]
  add x24, x24, x22
  ld64b x8, [x24]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  add x25, x25, x22
  ld64b x8, [x25]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  ldp x24, x25, [x19, #312]
  add x24, x24, x22
  ld64b x8, [x24]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  add x25, x25, x22
  ld64b x8, [x25]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  ldp x24, x25, [x19, #328]
  add x24, x24, x22
  ld64b x8, [x24]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  add x25, x25, x22
  ld64b x8, [x25]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  ldp x24, x25, [x19, #344]
  add x24, x24, x22
  ld64b x8, [x24]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  add x25, x25, x22
  ld64b x8, [x25]
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  adc x16, x16, xzr
  adds x4, x4, x12
  adcs x5, x5, x13
  adcs x6, x6, x14
  adcs x7, x7, x15
  adc x17, x17, xzr
  lsl x8, x16, #32
  sub x9, x8, x16
  adds x0, x0, x16
  adcs x1, x1, xzr
  adcs x2, x2, xzr
  adcs x3, x3, x9
  adc x16, xzr, xzr
  subs x1, x1, x8
  sbcs x2, x2, xzr
  sbcs x3, x3, xzr
  sbc x16, x16, xzr
  cbnz x16, L_fk6_fA_fix
L_fk6_fA_chk_p:
  adds x8, x0, #1
  sbcs x9, x1, x28
  sbcs xzr, x2, xzr
  sbcs xzr, x3, x29
  b.cc L_fk6_fA_done
  adds x0, x0, #1
  sbcs x1, x1, x28
  sbcs x2, x2, xzr
  sbc x3, x3, x29
  b L_fk6_fA_done
L_fk6_fA_fix:
  tbnz x16, #63, L_fk6_fA_neg
  adds x0, x0, #1
  sbcs x1, x1, x28
  sbcs x2, x2, xzr
  sbc x3, x3, x29
  b L_fk6_fA_chk_p
L_fk6_fA_neg:
  subs x0, x0, #1
  adcs x1, x1, x28
  adcs x2, x2, xzr
  adc x3, x3, x29
L_fk6_fA_done:
  lsl x8, x17, #32
  sub x9, x8, x17
  adds x4, x4, x17
  adcs x5, x5, xzr
  adcs x6, x6, xzr
  adcs x7, x7, x9
  adc x17, xzr, xzr
  subs x5, x5, x8
  sbcs x6, x6, xzr
  sbcs x7, x7, xzr
  sbc x17, x17, xzr
  cbnz x17, L_fk6_fB_fix
L_fk6_fB_chk_p:
  adds x8, x4, #1
  sbcs x9, x5, x28
  sbcs xzr, x6, xzr
  sbcs xzr, x7, x29
  b.cc L_fk6_fB_done
  adds x4, x4, #1
  sbcs x5, x5, x28
  sbcs x6, x6, xzr
  sbc x7, x7, x29
  b L_fk6_fB_done
L_fk6_fB_fix:
  tbnz x17, #63, L_fk6_fB_neg
  adds x4, x4, #1
  sbcs x5, x5, x28
  sbcs x6, x6, xzr
  sbc x7, x7, x29
  b L_fk6_fB_chk_p
L_fk6_fB_neg:
  subs x4, x4, #1
  adcs x5, x5, x28
  adcs x6, x6, xzr
  adc x7, x7, x29
L_fk6_fB_done:
  st64b x0, [x20]
  add x20, x20, #64
  ldp x24, x25, [sp, #112]
  ldp x26, x27, [sp, #128]
  mul x4, x24, x0
  umulh x5, x24, x0
  mul x12, x25, x0
  umulh x6, x25, x0
  adds x5, x5, x12
  mul x12, x26, x0
  umulh x7, x26, x0
  adcs x6, x6, x12
  mul x12, x27, x0
  umulh x8, x27, x0
  adcs x7, x7, x12
  adc x8, x8, xzr
  mul x12, x24, x1
  adds x5, x5, x12
  mul x12, x25, x1
  adcs x6, x6, x12
  mul x12, x26, x1
  adcs x7, x7, x12
  mul x12, x27, x1
  adcs x8, x8, x12
  adc x9, xzr, xzr
  umulh x12, x24, x1
  adds x6, x6, x12
  umulh x12, x25, x1
  adcs x7, x7, x12
  umulh x12, x26, x1
  adcs x8, x8, x12
  umulh x12, x27, x1
  adc x9, x9, x12
  mul x12, x24, x2
  adds x6, x6, x12
  mul x12, x25, x2
  adcs x7, x7, x12
  mul x12, x26, x2
  adcs x8, x8, x12
  mul x12, x27, x2
  adcs x9, x9, x12
  adc x10, xzr, xzr
  umulh x12, x24, x2
  adds x7, x7, x12
  umulh x12, x25, x2
  adcs x8, x8, x12
  umulh x12, x26, x2
  adcs x9, x9, x12
  umulh x12, x27, x2
  adc x10, x10, x12
  mul x12, x24, x3
  adds x7, x7, x12
  mul x12, x25, x3
  adcs x8, x8, x12
  mul x12, x26, x3
  adcs x9, x9, x12
  mul x12, x27, x3
  adcs x10, x10, x12
  adc x11, xzr, xzr
  umulh x12, x24, x3
  adds x8, x8, x12
  umulh x12, x25, x3
  adcs x9, x9, x12
  umulh x12, x26, x3
  adcs x10, x10, x12
  umulh x12, x27, x3
  adc x11, x11, x12
  adds x5, x5, x4, lsl #32
  extr x13, x5, x4, #32
  adcs x6, x6, x13
  extr x14, x6, x5, #32
  adcs x7, x7, x14
  adcs x15, x4, x5
  adcs x25, x5, x6
  adcs x12, x6, xzr
  adc x24, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x15, x15, x13
  sbcs x25, x25, x14
  sbcs x12, x12, xzr
  sbc x24, x24, xzr
  adds x7, x7, x4
  extr x13, x7, x6, #32
  lsr x14, x7, #32
  adcs x15, x15, x13
  adcs x25, x25, x14
  adcs x12, x12, x7
  adc x24, x24, x7
  subs x26, x12, x13
  sbc x27, x24, x14
  adds x24, x15, x8
  adcs x25, x25, x9
  adcs x26, x26, x10
  adcs x27, x27, x11
  b.cc L_fk6_mmA_done
  adds x24, x24, #1
  sbcs x25, x25, x28
  sbcs x26, x26, xzr
  sbc x27, x27, x29
L_fk6_mmA_done:
  stp x24, x25, [x21, #32]
  stp x26, x27, [x21, #48]
  add x21, x21, #64
  ldp x0, x1, [x20, #-32]
  ldp x2, x3, [x20, #-16]
  mul x4, x24, x0
  umulh x5, x24, x0
  mul x12, x25, x0
  umulh x6, x25, x0
  adds x5, x5, x12
  mul x12, x26, x0
  umulh x7, x26, x0
  adcs x6, x6, x12
  mul x12, x27, x0
  umulh x8, x27, x0
  adcs x7, x7, x12
  adc x8, x8, xzr
  mul x12, x24, x1
  adds x5, x5, x12
  mul x12, x25, x1
  adcs x6, x6, x12
  mul x12, x26, x1
  adcs x7, x7, x12
  mul x12, x27, x1
  adcs x8, x8, x12
  adc x9, xzr, xzr
  umulh x12, x24, x1
  adds x6, x6, x12
  umulh x12, x25, x1
  adcs x7, x7, x12
  umulh x12, x26, x1
  adcs x8, x8, x12
  umulh x12, x27, x1
  adc x9, x9, x12
  mul x12, x24, x2
  adds x6, x6, x12
  mul x12, x25, x2
  adcs x7, x7, x12
  mul x12, x26, x2
  adcs x8, x8, x12
  mul x12, x27, x2
  adcs x9, x9, x12
  adc x10, xzr, xzr
  umulh x12, x24, x2
  adds x7, x7, x12
  umulh x12, x25, x2
  adcs x8, x8, x12
  umulh x12, x26, x2
  adcs x9, x9, x12
  umulh x12, x27, x2
  adc x10, x10, x12
  mul x12, x24, x3
  adds x7, x7, x12
  mul x12, x25, x3
  adcs x8, x8, x12
  mul x12, x26, x3
  adcs x9, x9, x12
  mul x12, x27, x3
  adcs x10, x10, x12
  adc x11, xzr, xzr
  umulh x12, x24, x3
  adds x8, x8, x12
  umulh x12, x25, x3
  adcs x9, x9, x12
  umulh x12, x26, x3
  adcs x10, x10, x12
  umulh x12, x27, x3
  adc x11, x11, x12
  adds x5, x5, x4, lsl #32
  extr x13, x5, x4, #32
  adcs x6, x6, x13
  extr x14, x6, x5, #32
  adcs x7, x7, x14
  adcs x15, x4, x5
  adcs x25, x5, x6
  adcs x12, x6, xzr
  adc x24, xzr, xzr
  subs x7, x7, x4, lsl #32
  sbcs x15, x15, x13
  sbcs x25, x25, x14
  sbcs x12, x12, xzr
  sbc x24, x24, xzr
  adds x7, x7, x4
  extr x13, x7, x6, #32
  lsr x14, x7, #32
  adcs x15, x15, x13
  adcs x25, x25, x14
  adcs x12, x12, x7
  adc x24, x24, x7
  subs x26, x12, x13
  sbc x27, x24, x14
  adds x24, x15, x8
  adcs x25, x25, x9
  adcs x26, x26, x10
  adcs x27, x27, x11
  b.cc L_fk6_mmB_done
  adds x24, x24, #1
  sbcs x25, x25, x28
  sbcs x26, x26, xzr
  sbc x27, x27, x29
L_fk6_mmB_done:
  add x22, x22, #64
  subs x23, x23, #1
  b.ne L_fk6_loop
  ldr x14, [sp, #96]
  stp x24, x25, [x14, #0]
  stp x26, x27, [x14, #16]
  ldp x29, x30, [sp, #80]
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #144
  ret

.globl batch_y_k6_driver_p256
batch_y_k6_driver_p256:
  stp x19, x20, [sp, #-112]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x27, x28, [sp, #64]
  stp x29, x30, [sp, #80]
  str x3, [sp, #96]
  ldp x19, x20, [x0, #0]
  ldp x21, x22, [x0, #16]
  ldp x25, x26, [x0, #32]
  mov x28, x1
  mov x24, x2
  lsl x23, x24, #5
  mov x27, x28
L_byk6_fwd:
  mov x0, x19
  bl ylatch_k6_p256
  mov x0, x19
  mov x1, x20
  mov x2, x21
  mov x3, x22
  lsr x4, x24, #1
  bl fwd_k6_p256
  add x19, x19, #512
  add x20, x20, x23
  add x21, x21, x23
  subs x27, x27, #1
  b.ne L_byk6_fwd
  ldr x0, [x26, #32]
  mov x1, x22
  bl gfp_inv_p256
  sub x20, x20, #32
  sub x21, x21, #32
  str x25, [x26, #8]
  ldr x29, [sp, #96]
L_byk6_bwd:
  sub x19, x19, #512
  mov x0, x19
  bl ylatch_k6_p256
  str x19, [x26, #0]
  str x21, [x26, #16]
  str x20, [x26, #24]
  mov x0, x26
  mov x1, x24
  cbnz x29, L_byk6_call_neg
  bl bwd_k6_p256
  b L_byk6_after_bwd
L_byk6_call_neg:
  bl bwd_k6_neg_p256
L_byk6_after_bwd:
  sub x20, x20, x23
  sub x21, x21, x23
  subs x28, x28, #1
  b.ne L_byk6_bwd
  ldp x29, x30, [sp, #80]
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #112
  ret

// ============================================================================
// 7. home_ovf_drain_p256: Post-barrier single-threaded R2_OVERFLOW linear prober
// Args: x0 = node_ctx ([+32]=hh_base, [+40]=cand_base, [+48]=cand_cnt_ptr, [+56]=cand_cap)
// Returns: x0 = dropped_records (0 under Theorem 0), resets H_OVF_CUR_LOC to R2_OVF_BASE.
// ============================================================================
.globl home_ovf_drain_p256
home_ovf_drain_p256:
  stp x19, x20, [sp, #-96]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x27, x28, [sp, #64]
  stp x29, x30, [sp, #80]
  ldp x19, x20, [x0, #32]
  ldp x21, x22, [x0, #48]
  movz x23, #0x03E0, lsl #48
  add x25, x19, x23, lsl #6
  movz x24, #0xFFB0, lsl #48
  movz x4, #0xFFFA, lsl #48
  ldr x27, [x4, #0x848]
  str x24, [x4, #0x848]
  mov x26, #0
  cmp x24, x27
  b.hs L_hod_done
L_hod_rec_loop:
  ldp x8, x9, [x24, #0]
  ldp x10, x11, [x24, #16]
  add x24, x24, #32
  umulh x28, x8, x23
  add x29, x19, x28, lsl #6
  mov x15, #128
L_hod_probe_step:
  ld64b x0, [x29]
  tbz x1, #63, L_hod_ins0
  cmp x0, x8
  b.ne L_hod_chk1
  eor x16, x1, x9
  ubfx x16, x16, #20, #36
  cbnz x16, L_hod_chk1
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hod_chk1
  add x17, x20, x16, lsl #6
  stp x0, x1, [x17, #0]
  stp x2, x3, [x17, #16]
  stp x8, x9, [x17, #32]
  stp x10, x11, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hod_chk1:
  tbz x5, #63, L_hod_ins1
  cmp x4, x8
  b.ne L_hod_adv
  eor x16, x5, x9
  ubfx x16, x16, #20, #36
  cbnz x16, L_hod_adv
  ldr x16, [x21]
  cmp x16, x22
  b.hs L_hod_adv
  add x17, x20, x16, lsl #6
  stp x4, x5, [x17, #0]
  stp x6, x7, [x17, #16]
  stp x8, x9, [x17, #32]
  stp x10, x11, [x17, #48]
  add x16, x16, #1
  str x16, [x21]
L_hod_adv:
  subs x15, x15, #1
  b.eq L_hod_drop
  add x29, x29, #64
  cmp x29, x25
  csel x29, x19, x29, hs
  b L_hod_probe_step
L_hod_ins0:
  stp x8, x9, [x29, #0]
  stp x10, x11, [x29, #16]
  b L_hod_next
L_hod_ins1:
  stp x8, x9, [x29, #32]
  stp x10, x11, [x29, #48]
  b L_hod_next
L_hod_drop:
  add x26, x26, #1
L_hod_next:
  cmp x24, x27
  b.lo L_hod_rec_loop
L_hod_done:
  mov x0, x26
  ldp x29, x30, [sp, #80]
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #96
  ret

// ============================================================================
// 8. tbld_sq_p256: Counted 8x-unrolled 2nd-order finite-difference SQ_0..2 builder
//  Builds rows k = k0 .. k0 + n - 1 of V(k) = (C * k^2) mod P:
//    V(k+1) = (V(k) + D(k)) mod P,   D(k+1) = (D(k) + D2) mod P
//  Args: x0 = dst_ptr (64B-aligned), x1 = &V_init (32B), x2 = &D_init (32B),
//        x3 = &D2_const (32B, = 2*C mod P), x4 = n_rows, x5 = word4_tag (SQ1_AP_BASE for SQ_0 else 0)
// ============================================================================
.globl tbld_sq_p256
tbld_sq_p256:
  stp x19, x20, [sp, #-64]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  ldp x8, x9, [x1, #0]
  ldp x10, x11, [x1, #16]
  mov x12, x5
  mov x13, #0
  mov x14, #0
  mov x15, #0
  ldp x16, x17, [x2, #0]
  ldp x19, x20, [x2, #16]
  ldp x21, x22, [x3, #0]
  ldp x23, x24, [x3, #16]
  orr x25, xzr, #0xFFFFFFFF
  orr x26, xzr, #0xFFFFFFFF00000001
  lsr x6, x4, #3
  and x7, x4, #7
  cbz x6, L_tsq_tail_chk
L_tsq_loop8:
  st64b x8, [x0]
  add x0, x0, #64
  adds x8, x8, x16
  adcs x9, x9, x17
  adcs x10, x10, x19
  adcs x11, x11, x20
  b.cs L_tsq_vf_0
  adds x1, x8, #1
  sbcs x2, x9, x25
  sbcs xzr, x10, xzr
  sbcs xzr, x11, x26
  b.cc L_tsq_vok_0
L_tsq_vf_0:
  adds x8, x8, #1
  sbcs x9, x9, x25
  sbcs x10, x10, xzr
  sbc x11, x11, x26
L_tsq_vok_0:
  adds x16, x16, x21
  adcs x17, x17, x22
  adcs x19, x19, x23
  adcs x20, x20, x24
  b.cs L_tsq_df_0
  adds x1, x16, #1
  sbcs x2, x17, x25
  sbcs xzr, x19, xzr
  sbcs xzr, x20, x26
  b.cc L_tsq_dok_0
L_tsq_df_0:
  adds x16, x16, #1
  sbcs x17, x17, x25
  sbcs x19, x19, xzr
  sbc x20, x20, x26
L_tsq_dok_0:
  st64b x8, [x0]
  add x0, x0, #64
  adds x8, x8, x16
  adcs x9, x9, x17
  adcs x10, x10, x19
  adcs x11, x11, x20
  b.cs L_tsq_vf_1
  adds x1, x8, #1
  sbcs x2, x9, x25
  sbcs xzr, x10, xzr
  sbcs xzr, x11, x26
  b.cc L_tsq_vok_1
L_tsq_vf_1:
  adds x8, x8, #1
  sbcs x9, x9, x25
  sbcs x10, x10, xzr
  sbc x11, x11, x26
L_tsq_vok_1:
  adds x16, x16, x21
  adcs x17, x17, x22
  adcs x19, x19, x23
  adcs x20, x20, x24
  b.cs L_tsq_df_1
  adds x1, x16, #1
  sbcs x2, x17, x25
  sbcs xzr, x19, xzr
  sbcs xzr, x20, x26
  b.cc L_tsq_dok_1
L_tsq_df_1:
  adds x16, x16, #1
  sbcs x17, x17, x25
  sbcs x19, x19, xzr
  sbc x20, x20, x26
L_tsq_dok_1:
  st64b x8, [x0]
  add x0, x0, #64
  adds x8, x8, x16
  adcs x9, x9, x17
  adcs x10, x10, x19
  adcs x11, x11, x20
  b.cs L_tsq_vf_2
  adds x1, x8, #1
  sbcs x2, x9, x25
  sbcs xzr, x10, xzr
  sbcs xzr, x11, x26
  b.cc L_tsq_vok_2
L_tsq_vf_2:
  adds x8, x8, #1
  sbcs x9, x9, x25
  sbcs x10, x10, xzr
  sbc x11, x11, x26
L_tsq_vok_2:
  adds x16, x16, x21
  adcs x17, x17, x22
  adcs x19, x19, x23
  adcs x20, x20, x24
  b.cs L_tsq_df_2
  adds x1, x16, #1
  sbcs x2, x17, x25
  sbcs xzr, x19, xzr
  sbcs xzr, x20, x26
  b.cc L_tsq_dok_2
L_tsq_df_2:
  adds x16, x16, #1
  sbcs x17, x17, x25
  sbcs x19, x19, xzr
  sbc x20, x20, x26
L_tsq_dok_2:
  st64b x8, [x0]
  add x0, x0, #64
  adds x8, x8, x16
  adcs x9, x9, x17
  adcs x10, x10, x19
  adcs x11, x11, x20
  b.cs L_tsq_vf_3
  adds x1, x8, #1
  sbcs x2, x9, x25
  sbcs xzr, x10, xzr
  sbcs xzr, x11, x26
  b.cc L_tsq_vok_3
L_tsq_vf_3:
  adds x8, x8, #1
  sbcs x9, x9, x25
  sbcs x10, x10, xzr
  sbc x11, x11, x26
L_tsq_vok_3:
  adds x16, x16, x21
  adcs x17, x17, x22
  adcs x19, x19, x23
  adcs x20, x20, x24
  b.cs L_tsq_df_3
  adds x1, x16, #1
  sbcs x2, x17, x25
  sbcs xzr, x19, xzr
  sbcs xzr, x20, x26
  b.cc L_tsq_dok_3
L_tsq_df_3:
  adds x16, x16, #1
  sbcs x17, x17, x25
  sbcs x19, x19, xzr
  sbc x20, x20, x26
L_tsq_dok_3:
  st64b x8, [x0]
  add x0, x0, #64
  adds x8, x8, x16
  adcs x9, x9, x17
  adcs x10, x10, x19
  adcs x11, x11, x20
  b.cs L_tsq_vf_4
  adds x1, x8, #1
  sbcs x2, x9, x25
  sbcs xzr, x10, xzr
  sbcs xzr, x11, x26
  b.cc L_tsq_vok_4
L_tsq_vf_4:
  adds x8, x8, #1
  sbcs x9, x9, x25
  sbcs x10, x10, xzr
  sbc x11, x11, x26
L_tsq_vok_4:
  adds x16, x16, x21
  adcs x17, x17, x22
  adcs x19, x19, x23
  adcs x20, x20, x24
  b.cs L_tsq_df_4
  adds x1, x16, #1
  sbcs x2, x17, x25
  sbcs xzr, x19, xzr
  sbcs xzr, x20, x26
  b.cc L_tsq_dok_4
L_tsq_df_4:
  adds x16, x16, #1
  sbcs x17, x17, x25
  sbcs x19, x19, xzr
  sbc x20, x20, x26
L_tsq_dok_4:
  st64b x8, [x0]
  add x0, x0, #64
  adds x8, x8, x16
  adcs x9, x9, x17
  adcs x10, x10, x19
  adcs x11, x11, x20
  b.cs L_tsq_vf_5
  adds x1, x8, #1
  sbcs x2, x9, x25
  sbcs xzr, x10, xzr
  sbcs xzr, x11, x26
  b.cc L_tsq_vok_5
L_tsq_vf_5:
  adds x8, x8, #1
  sbcs x9, x9, x25
  sbcs x10, x10, xzr
  sbc x11, x11, x26
L_tsq_vok_5:
  adds x16, x16, x21
  adcs x17, x17, x22
  adcs x19, x19, x23
  adcs x20, x20, x24
  b.cs L_tsq_df_5
  adds x1, x16, #1
  sbcs x2, x17, x25
  sbcs xzr, x19, xzr
  sbcs xzr, x20, x26
  b.cc L_tsq_dok_5
L_tsq_df_5:
  adds x16, x16, #1
  sbcs x17, x17, x25
  sbcs x19, x19, xzr
  sbc x20, x20, x26
L_tsq_dok_5:
  st64b x8, [x0]
  add x0, x0, #64
  adds x8, x8, x16
  adcs x9, x9, x17
  adcs x10, x10, x19
  adcs x11, x11, x20
  b.cs L_tsq_vf_6
  adds x1, x8, #1
  sbcs x2, x9, x25
  sbcs xzr, x10, xzr
  sbcs xzr, x11, x26
  b.cc L_tsq_vok_6
L_tsq_vf_6:
  adds x8, x8, #1
  sbcs x9, x9, x25
  sbcs x10, x10, xzr
  sbc x11, x11, x26
L_tsq_vok_6:
  adds x16, x16, x21
  adcs x17, x17, x22
  adcs x19, x19, x23
  adcs x20, x20, x24
  b.cs L_tsq_df_6
  adds x1, x16, #1
  sbcs x2, x17, x25
  sbcs xzr, x19, xzr
  sbcs xzr, x20, x26
  b.cc L_tsq_dok_6
L_tsq_df_6:
  adds x16, x16, #1
  sbcs x17, x17, x25
  sbcs x19, x19, xzr
  sbc x20, x20, x26
L_tsq_dok_6:
  st64b x8, [x0]
  add x0, x0, #64
  adds x8, x8, x16
  adcs x9, x9, x17
  adcs x10, x10, x19
  adcs x11, x11, x20
  b.cs L_tsq_vf_7
  adds x1, x8, #1
  sbcs x2, x9, x25
  sbcs xzr, x10, xzr
  sbcs xzr, x11, x26
  b.cc L_tsq_vok_7
L_tsq_vf_7:
  adds x8, x8, #1
  sbcs x9, x9, x25
  sbcs x10, x10, xzr
  sbc x11, x11, x26
L_tsq_vok_7:
  adds x16, x16, x21
  adcs x17, x17, x22
  adcs x19, x19, x23
  adcs x20, x20, x24
  b.cs L_tsq_df_7
  adds x1, x16, #1
  sbcs x2, x17, x25
  sbcs xzr, x19, xzr
  sbcs xzr, x20, x26
  b.cc L_tsq_dok_7
L_tsq_df_7:
  adds x16, x16, #1
  sbcs x17, x17, x25
  sbcs x19, x19, xzr
  sbc x20, x20, x26
L_tsq_dok_7:
  subs x6, x6, #1
  b.ne L_tsq_loop8
L_tsq_tail_chk:
  cbz x7, L_tsq_done
L_tsq_tail:
  st64b x8, [x0]
  add x0, x0, #64
  adds x8, x8, x16
  adcs x9, x9, x17
  adcs x10, x10, x19
  adcs x11, x11, x20
  b.cs L_tsq_tvf
  adds x1, x8, #1
  sbcs x2, x9, x25
  sbcs xzr, x10, xzr
  sbcs xzr, x11, x26
  b.cc L_tsq_tvok
L_tsq_tvf:
  adds x8, x8, #1
  sbcs x9, x9, x25
  sbcs x10, x10, xzr
  sbc x11, x11, x26
L_tsq_tvok:
  adds x16, x16, x21
  adcs x17, x17, x22
  adcs x19, x19, x23
  adcs x20, x20, x24
  b.cs L_tsq_tdf
  adds x1, x16, #1
  sbcs x2, x17, x25
  sbcs xzr, x19, xzr
  sbcs xzr, x20, x26
  b.cc L_tsq_tdok
L_tsq_tdf:
  adds x16, x16, #1
  sbcs x17, x17, x25
  sbcs x19, x19, xzr
  sbc x20, x20, x26
L_tsq_tdok:
  subs x7, x7, #1
  b.ne L_tsq_tail
L_tsq_done:
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #64
  ret

// ============================================================================
// 9. tbld_k6_2col_p256: Counted 16x-unrolled 2-column Mod-P Dirichlet builder
//  Writes 64B lines [colA (32B), colB (32B)] stepping colA -= dA mod P, colB -= dB mod P
//  Args: x0 = dst_ptr, x1 = &dA (32B), x2 = &initA (32B), x3 = &dB (32B),
//        x4 = &initB (32B), x5 = n_rows, x6 = byte_stride
// ============================================================================
.globl tbld_k6_2col_p256
tbld_k6_2col_p256:
  stp x19, x20, [sp, #-80]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x27, x28, [sp, #64]
  mov x27, x6
  ldp x8, x9, [x2, #0]
  ldp x10, x11, [x2, #16]
  ldp x12, x13, [x4, #0]
  ldp x14, x15, [x4, #16]
  ldp x19, x20, [x3, #0]
  ldp x21, x22, [x3, #16]
  mov x2, x5
  ldp x4, x5, [x1, #0]
  ldp x6, x7, [x1, #16]
  orr x25, xzr, #0xFFFFFFFF
  orr x26, xzr, #0xFFFFFFFF00000001
  lsr x1, x2, #4
  and x2, x2, #15
  cbz x1, L_tk2_tail_chk
L_tk2_loop16:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_0
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_0:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_0
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_0:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_1
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_1:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_1
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_1:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_2
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_2:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_2
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_2:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_3
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_3:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_3
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_3:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_4
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_4:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_4
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_4:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_5
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_5:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_5
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_5:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_6
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_6:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_6
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_6:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_7
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_7:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_7
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_7:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_8
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_8:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_8
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_8:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_9
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_9:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_9
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_9:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_10
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_10:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_10
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_10:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_11
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_11:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_11
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_11:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_12
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_12:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_12
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_12:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_13
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_13:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_13
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_13:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_14
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_14:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_14
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_14:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_aok_15
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_aok_15:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_bok_15
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_bok_15:
  subs x1, x1, #1
  b.ne L_tk2_loop16
L_tk2_tail_chk:
  cbz x2, L_tk2_done
L_tk2_tail:
  st64b x8, [x0]
  add x0, x0, x27
  subs x8, x8, x4
  sbcs x9, x9, x5
  sbcs x10, x10, x6
  sbcs x11, x11, x7
  b.cs L_tk2_taok
  subs x8, x8, #1
  adcs x9, x9, x25
  adcs x10, x10, xzr
  adc x11, x11, x26
L_tk2_taok:
  subs x12, x12, x19
  sbcs x13, x13, x20
  sbcs x14, x14, x21
  sbcs x15, x15, x22
  b.cs L_tk2_tbok
  subs x12, x12, #1
  adcs x13, x13, x25
  adcs x14, x14, xzr
  adc x15, x15, x26
L_tk2_tbok:
  subs x2, x2, #1
  b.ne L_tk2_tail
L_tk2_done:
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #80
  ret
.globl bar_extract_winner_p256
bar_extract_winner_p256:
  stp x19, x20, [sp, #-80]!
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x27, x30, [sp, #64]
  ldp x24, x25, [x0, #0]
  ldp x26, x27, [x0, #16]
  mov x19, x1
  mov x20, #0
  mov x21, #0
  mov x22, #0
  mov x23, #0
  cbz x19, L_bex_up_chk
  ldp x20, x21, [x2, #0]
  ldp x22, x23, [x2, #16]
L_bex_up_chk:
  cbz x25, L_bex_up_done
L_bex_rx_poll:
  ldr x7, [x24, #0x10]
  tbnz x7, #1, L_bex_rx_pop
  wfe
  b L_bex_rx_poll
L_bex_rx_pop:
  ldr x7, [x24, #0x80]
  add x7, x24, #0xC0
  ld64b x8, [x7]
  cbnz x19, L_bex_rx_next
  cbz x8, L_bex_rx_next
  mov x19, x8
  mov x20, x9
  mov x21, x10
  mov x22, x11
  mov x23, x12
L_bex_rx_next:
  subs x25, x25, #1
  b.ne L_bex_rx_poll
L_bex_up_done:
  tbnz x26, #63, L_bex_root
L_bex_tx_poll:
  ldr x7, [x24, #0x10]
  tbnz x7, #0, L_bex_tx_push
  wfe
  b L_bex_tx_poll
L_bex_tx_push:
  str x26, [x24, #0x00]
  add x7, x24, #0x40
  mov x8, x19
  mov x9, x20
  mov x10, x21
  mov x11, x22
  mov x12, x23
  mov x13, #0
  mov x14, #0
  mov x15, #0
  st64b x8, [x7]
  b L_bex_ret
L_bex_root:
  cbz x27, L_bex_ret
  stp x20, x21, [x27, #0]
  stp x22, x23, [x27, #16]
  str x19, [x27, #32]
L_bex_ret:
  mov x0, x19
  ldp x27, x30, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp], #80
  ret
