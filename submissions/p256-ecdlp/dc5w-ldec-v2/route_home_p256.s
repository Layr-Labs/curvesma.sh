// Scalar ARMv8.7-A (+ls64+lse+rng) paired batch-inv, 2-hop routing, 8 EiB Po2
// linear-probing home table (PROBE_CAP=32768), 64x DC ZVA, 6-pkt ypipe, barrier,
// and table-build kernels. Zero SIMD/NEON/SVE. x20=P1, x21=P3, x27=1<<57.
.text
.p2align 4

// 63-insn 4x4 schoolbook: (a0..a3)*(b0..b3) -> (x8..x15)
.macro m_mul4_gen a0, a1, a2, a3, b0, b1, b2, b3
  mul x8, \a0, \b0
  umulh x13, \a0, \b0
  mul x9, \a1, \b0
  umulh x14, \a1, \b0
  mul x10, \a2, \b0
  umulh x15, \a2, \b0
  mul x11, \a3, \b0
  umulh x12, \a3, \b0
  adds x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  adc x12, x12, xzr
  mul x13, \a0, \b1
  umulh x4, \a0, \b1
  mul x14, \a1, \b1
  umulh x16, \a1, \b1
  mul x15, \a2, \b1
  umulh x17, \a2, \b1
  adds x14, x14, x4
  mul x4, \a3, \b1
  adcs x15, x15, x16
  umulh x16, \a3, \b1
  adcs x4, x4, x17
  adc x16, x16, xzr
  adds x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  adcs x12, x12, x4
  adc x13, x16, xzr
  mul x14, \a0, \b2
  umulh x4, \a0, \b2
  mul x15, \a1, \b2
  umulh x16, \a1, \b2
  mul x5, \a2, \b2
  umulh x17, \a2, \b2
  adds x15, x15, x4
  mul x4, \a3, \b2
  adcs x5, x5, x16
  umulh x16, \a3, \b2
  adcs x4, x4, x17
  adc x16, x16, xzr
  adds x10, x10, x14
  adcs x11, x11, x15
  adcs x12, x12, x5
  adcs x13, x13, x4
  adc x14, x16, xzr
  mul x15, \a0, \b3
  umulh x4, \a0, \b3
  mul x5, \a1, \b3
  umulh x16, \a1, \b3
  mul x6, \a2, \b3
  umulh x17, \a2, \b3
  adds x5, x5, x4
  mul x4, \a3, \b3
  adcs x6, x6, x16
  umulh x16, \a3, \b3
  adcs x4, x4, x17
  adc x16, x16, xzr
  adds x11, x11, x15
  adcs x12, x12, x5
  adcs x13, x13, x6
  adcs x14, x14, x4
  adc x15, x16, xzr
.endm

// 34-insn WC extr-fused P-256 lazy MontRed -> [0, 2^256)
.macro m_montred4_lazy o0, o1, o2, o3
  adds x0, x9, x8, lsl #32
  extr x3, x0, x8, #32
  adcs x1, x10, x3
  extr x4, x1, x0, #32
  adcs x2, x11, x4
  adc x7, xzr, xzr
  adds x2, x2, x8
  adc x7, x7, xzr
  subs x2, x2, x8, lsl #32
  extr x5, x2, x1, #32
  lsr x6, x2, #32
  sbcs x8, x8, x3
  sbcs x9, x0, x4
  sbcs x10, x1, x5
  sbc x11, x2, x6
  adds x5, x5, x7
  adc x6, x6, xzr
  adds x8, x8, x5
  adcs x9, x9, x6
  adcs x10, x10, xzr
  adc x11, x11, xzr
  adds x8, x8, x0
  adcs x9, x9, x1
  adcs x10, x10, x2
  adc x11, x11, xzr
  adds \o0, x8, x12
  adcs \o1, x9, x13
  adcs \o2, x10, x14
  adcs \o3, x11, x15
  b.cc .Lmr_\@
  adds \o0, \o0, #1
  sbcs \o1, \o1, x20
  sbcs \o2, \o2, xzr
  sbc \o3, \o3, x21
.Lmr_\@:
.endm

.macro m_tau0_win wreg
  add x19, x19, x27
  add x18, x19, \wreg, lsl #6
  ld64b x0, [x18]
  adds x8, x8, x0
  adcs x9, x9, x1
  adcs x10, x10, x2
  adcs x11, x11, x3
  adc x16, x16, xzr
  adds x12, x12, x4
  adcs x13, x13, x5
  adcs x14, x14, x6
  adcs x15, x15, x7
  adc x17, x17, xzr
.endm

.macro m_tau0_dp out_off
  ldp x8, x9, [x28, #32]
  ldp x10, x11, [x28, #48]
  add x18, x19, x22, lsl #6
  ld64b x0, [x18]
  adds x12, x8, x4
  adcs x13, x9, x5
  adcs x14, x10, x6
  adcs x15, x11, x7
  adc x17, xzr, xzr
  adds x8, x8, x0
  adcs x9, x9, x1
  adcs x10, x10, x2
  adcs x11, x11, x3
  adc x16, xzr, xzr
  m_tau0_win x23
  m_tau0_win x24
  m_tau0_win x25
  m_tau0_win x26
  ldr x7, [sp]
  add x18, x7, x16, lsl #5
  ldp x0, x1, [x18]
  ldp x2, x3, [x18, #16]
  adds x8, x8, x0
  adcs x9, x9, x1
  adcs x10, x10, x2
  adcs x11, x11, x3
  b.cc .LtA_\@
  adds x8, x8, #1
  sbcs x9, x9, x20
  sbcs x10, x10, xzr
  sbc x11, x11, x21
.LtA_\@:
  stp x8, x9, [x29, #\out_off]
  stp x10, x11, [x29, #\out_off + 16]
  add x18, x7, x17, lsl #5
  ldp x0, x1, [x18]
  ldp x2, x3, [x18, #16]
  adds x12, x12, x0
  adcs x13, x13, x1
  adcs x14, x14, x2
  adcs x15, x15, x3
  b.cc .LtB_\@
  adds x12, x12, #1
  sbcs x13, x13, x20
  sbcs x14, x14, xzr
  sbc x15, x15, x21
.LtB_\@:
  stp x12, x13, [x29, #\out_off + 32]
  stp x14, x15, [x29, #\out_off + 48]
.endm

// tau0_y4_p256: 5-window x_Y split + 4 lazy d01[0..3] -> [x29,#0..127] (202 WC)
.global tau0_y4_p256
tau0_y4_p256:
  ldp x0, x1, [x28]
  ldp x2, x3, [x28, #16]
  and x22, x0, #0x7ffffffffffff
  extr x23, x1, x0, #51
  and x23, x23, #0x7ffffffffffff
  extr x24, x2, x1, #38
  and x24, x24, #0x7ffffffffffff
  extr x25, x3, x2, #25
  and x25, x25, #0x7ffffffffffff
  lsr x26, x3, #12
  m_tau0_dp 0
  add x19, x19, x27, lsl #1
  m_tau0_dp 64
  ret

// fwd_pair_y4_p256: 4x-unrolled prefix products over x22 Y-points (406 WC/Y)
.global fwd_pair_y4_p256
fwd_pair_y4_p256:
.Lfwd4_loop:
.rept 4
  ldp x4, x5, [x18], #16
  ldp x6, x7, [x18], #16
  m_mul4_gen x0, x1, x2, x3, x4, x5, x6, x7
  m_montred4_lazy x0, x1, x2, x3
  stp x0, x1, [x19], #16
  stp x2, x3, [x19], #16
.endr
  subs x22, x22, #1
  b.ne .Lfwd4_loop
  ret

// Single pair step inside bwd_unpair_y4_p256 (355 WC insns/pair, zero copy)
.macro m_bwd_pair doff, xoff, ioff
  ldp x4, x5, [x30, #\doff]
  ldp x6, x7, [x30, #\doff + 16]
  m_mul4_gen x22, x23, x24, x25, x4, x5, x6, x7
  m_montred4_lazy x19, x26, x27, x29
  ldp x4, x5, [x18, #\doff]
  ldp x6, x7, [x18, #\doff + 16]
  m_mul4_gen x22, x23, x24, x25, x4, x5, x6, x7
  m_montred4_lazy x22, x23, x24, x25
  ldr x16, [sp, #32]
  ldp x0, x1, [x28]
  ldp x2, x3, [x28, #16]
  ldp x4, x5, [x16, #\xoff]
  ldp x6, x7, [x16, #\xoff + 16]
  subs x0, x0, x4
  sbcs x1, x1, x5
  sbcs x2, x2, x6
  sbcs x3, x3, x7
  b.cs .Lbdx_\@
  subs x0, x0, #1
  adcs x1, x1, x20
  adcs x2, x2, xzr
  adc x3, x3, x21
.Lbdx_\@:
  m_mul4_gen x0, x1, x2, x3, x19, x26, x27, x29
  m_montred4_lazy x8, x9, x10, x11
  ldp x16, x17, [sp, #32]
  stp x8, x9, [x17, #\ioff]
  stp x10, x11, [x17, #\ioff + 16]
  ldr x4, [x16, #\xoff + 32]
  mul x12, x19, x4
  umulh x13, x19, x4
  mul x0, x26, x4
  umulh x14, x26, x4
  mul x1, x27, x4
  umulh x15, x27, x4
  mul x2, x29, x4
  umulh x3, x29, x4
  adds x0, x0, x13
  adcs x1, x1, x14
  adcs x2, x2, x15
  adc x3, x3, xzr
  lsr x6, x12, #32
  adds x0, x0, x12, lsl #32
  adcs x1, x1, x6
  adcs x2, x2, x12
  adcs x3, x3, x12
  adc x7, xzr, xzr
  subs x2, x2, x12, lsl #32
  sbcs x3, x3, x6
  sbc x7, x7, xzr
  cbz x7, .Lbm1_\@
  adds x0, x0, #1
  sbcs x1, x1, x20
  sbcs x2, x2, xzr
  sbc x3, x3, x21
.Lbm1_\@:
  adds x0, x0, x8
  adcs x1, x1, x9
  adcs x2, x2, x10
  adcs x3, x3, x11
  b.cc .Lbi1_\@
  adds x0, x0, #1
  sbcs x1, x1, x20
  sbcs x2, x2, xzr
  sbcs x3, x3, x21
  b.cc .Lbi1_\@
  adds x0, x0, #1
  sbcs x1, x1, x20
  sbcs x2, x2, xzr
  sbc x3, x3, x21
.Lbi1_\@:
  stp x0, x1, [x17, #\ioff + 32]
  stp x2, x3, [x17, #\ioff + 48]
.endm

// bwd_unpair_y4_p256: 4x-unrolled zero-copy backward unpair (1427 WC/Y)
.global bwd_unpair_y4_p256
bwd_unpair_y4_p256:
  stp x27, x29, [sp, #-48]!
  str x30, [sp, #16]
  stp x0, x1, [sp, #32]
  mov x30, x19
  m_bwd_pair 96, 144, 192
  m_bwd_pair 64, 96, 128
  m_bwd_pair 32, 48, 64
  m_bwd_pair 0, 0, 0
  ldr x30, [sp, #16]
  ldp x27, x29, [sp], #48
  ret

// relay_block16_p256 & relay_drain1_p256: PORT_COL -> PORT_ROW (39 insns/16 pkts)
.global relay_block16_p256
relay_block16_p256:
  ldr x11, [x20, #64]
  cmp x11, #16
  b.cc .Lrel_done
  ldr x11, [x21, #64]
  cmp x11, #16
  b.cc .Lrel_done
.rept 16
  ld64b x0, [x20]
  st64b x0, [x21]
.endr
.Lrel_done:
  ret

.global relay_drain1_p256
relay_drain1_p256:
  ldr x11, [x20, #64]
  cbz x11, .Lrdr_done
  ldr x11, [x21, #64]
  cbz x11, .Lrdr_done
  ld64b x0, [x20]
  st64b x0, [x21]
.Lrdr_done:
  ret

// _home_slow_insert_p256: S0-occ & linear-probing path (PROBE_CAP=32768)
// Adversarial WC extra: +11 (S0 occ, K=0), +21 per extra probed bucket.
_home_slow_insert_p256:
  eor x11, x15, x5
  tst x11, #0x7fff00
  b.ne .Lhs_s1_chk
  sub x11, x0, x12
  add x11, x11, #28
  cmp x11, #56
  b.hi .Lhs_s1_chk
  cmp x27, x28
  b.cs .Lhs_s1_chk
  stp x0, x3, [x27]
  stp x4, x5, [x27, #16]
  stp x12, x13, [x27, #32]
  stp x14, x15, [x27, #48]
  add x27, x27, #64
.Lhs_s1_chk:
  cbnz x19, .Lhs_s1_occ
  stp x0, x3, [x8, #32]
  stp x4, x5, [x8, #48]
  ret
.Lhs_s1_occ:
  eor x11, x19, x5
  tst x11, #0x7fff00
  b.ne .Lhs_adv
  sub x11, x0, x16
  add x11, x11, #28
  cmp x11, #56
  b.hi .Lhs_adv
  cmp x27, x28
  b.cs .Lhs_adv
  stp x0, x3, [x27]
  stp x4, x5, [x27, #16]
  stp x16, x17, [x27, #32]
  stp x18, x19, [x27, #48]
  add x27, x27, #64
.Lhs_adv:
  add x8, x8, #64
  orr x8, x8, x26
  add x5, x5, #256
  tbnz x5, #23, .Lhs_done
  ld64b x12, [x8]
  cbnz x15, _home_slow_insert_p256
  stp x0, x3, [x8]
  stp x4, x5, [x8, #16]
.Lhs_done:
  ret

// home_block16_p256 & home_drain1_p256: 7-insn/pkt bfi insert (119 fast/16 pkts)
.macro m_hp_body idx
  ld64b x0, [x21]
  extr x10, x1, x0, #62
  bfi x8, x10, #6, #57
  ld64b x12, [x8]
  cbnz x15, .Lhb_s\idx
  stp x0, x3, [x8]
  stp x4, x5, [x8, #16]
.Lhb_r\idx:
.endm
.macro m_hp_stub idx
.Lhb_s\idx:
  bl _home_slow_insert_p256
  b .Lhb_r\idx
.endm

.global home_block16_p256
home_block16_p256:
  ldr x11, [x21, #128]
  cmp x11, #16
  b.cc .Lhb16_early
  mov x29, x30
  mov x8, x26
  m_hp_body 0
  m_hp_body 1
  m_hp_body 2
  m_hp_body 3
  m_hp_body 4
  m_hp_body 5
  m_hp_body 6
  m_hp_body 7
  m_hp_body 8
  m_hp_body 9
  m_hp_body 10
  m_hp_body 11
  m_hp_body 12
  m_hp_body 13
  m_hp_body 14
  m_hp_body 15
  mov x30, x29
.Lhb16_early:
  ret
  m_hp_stub 0
  m_hp_stub 1
  m_hp_stub 2
  m_hp_stub 3
  m_hp_stub 4
  m_hp_stub 5
  m_hp_stub 6
  m_hp_stub 7
  m_hp_stub 8
  m_hp_stub 9
  m_hp_stub 10
  m_hp_stub 11
  m_hp_stub 12
  m_hp_stub 13
  m_hp_stub 14
  m_hp_stub 15

.global home_drain1_p256
home_drain1_p256:
  ldr x11, [x21, #128]
  cbz x11, .Lhd1_done
  mov x29, x30
  mov x8, x26
  ld64b x0, [x21]
  extr x10, x1, x0, #62
  bfi x8, x10, #6, #57
  ld64b x12, [x8]
  cbnz x15, .Lhd1_slow
  stp x0, x3, [x8]
  stp x4, x5, [x8, #16]
  mov x30, x29
.Lhd1_done:
  ret
.Lhd1_slow:
  bl _home_slow_insert_p256
  mov x30, x29
  ret

// zero_ht_block64_p256: 64x-unrolled 256B DC ZVA (130 insns / 16 KiB)
.global zero_ht_block64_p256
zero_ht_block64_p256:
.Lzva64_loop:
.rept 64
  dc zva, x0
  add x0, x0, #256
.endr
  subs x1, x1, #1
  b.ne .Lzva64_loop
  ret

// ypipe_fwd_p256: 6-pkt 384B Y-frame recv/store/fwd (pre-zeroed +128, 24 insns/Y)
.global ypipe_fwd_p256
ypipe_fwd_p256:
  ld64b x12, [x0]
  st64b x12, [x1]
  st64b x12, [x2]
  add x1, x1, #64
  ld64b x12, [x0]
  st64b x12, [x1]
  st64b x12, [x2]
  add x1, x1, #128
.rept 3
  ld64b x12, [x0]
  st64b x12, [x1]
  st64b x12, [x2]
  add x1, x1, #64
.endr
  ld64b x12, [x0]
  st64b x12, [x1]
  st64b x12, [x2]
  ret

// Binary-tree OR-barrier step on PORT_BAR
.global bar_quiesce_p256
bar_quiesce_p256:
  cbz x3, .Lbar_send
  ld64b x8, [x0]
  orr x2, x2, x8
  ld64b x8, [x0]
  orr x2, x2, x8
.Lbar_send:
  mov x8, x2
  st64b x8, [x1]
  ret

// 5-window LDEC table-build step kernels (measured live by ledger.py)
.global build_c1_step_p256
build_c1_step_p256:
.Lbc1_loop:
  stp x1, x2, [x18]
  str x3, [x18, #16]
  adds x0, x0, x4
  adcs x1, x1, x5
  adcs x2, x2, x6
  adc x3, x3, x7
  add x18, x18, #64
  subs x19, x19, #1
  b.ne .Lbc1_loop
  ret

.macro m_add_mod_p r0, r1, r2, r3, d0, d1, d2, d3
  adds \r0, \r0, \d0
  adcs \r1, \r1, \d1
  adcs \r2, \r2, \d2
  adcs \r3, \r3, \d3
  b.cc .Lamp_c0_\@
  adds \r0, \r0, #1
  sbcs \r1, \r1, x20
  sbcs \r2, \r2, xzr
  sbc \r3, \r3, x21
  b .Lamp_dn_\@
.Lamp_c0_\@:
  adds x16, \r0, #1
  sbcs x17, \r1, x20
  sbcs x22, \r2, xzr
  sbcs x23, \r3, x21
  csel \r0, x16, \r0, cs
  csel \r1, x17, \r1, cs
  csel \r2, x22, \r2, cs
  csel \r3, x23, \r3, cs
.Lamp_dn_\@:
.endm

.global build_comb_step_p256
build_comb_step_p256:
.Lbcb_loop:
  stp x0, x1, [x18]
  stp x2, x3, [x18, #16]
  stp x9, x10, [x18, #32]
  str x11, [x18, #48]
  m_add_mod_p x0, x1, x2, x3, x4, x5, x6, x7
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adc x11, x11, x15
  add x18, x18, #64
  subs x19, x19, #1
  b.ne .Lbcb_loop
  ret

.global build_tau0_step_p256
build_tau0_step_p256:
.Lbt0_loop:
  st64b x0, [x18]
  m_add_mod_p x0, x1, x2, x3, x8, x9, x10, x11
  m_add_mod_p x4, x5, x6, x7, x12, x13, x14, x15
  add x18, x18, #64
  subs x19, x19, #1
  b.ne .Lbt0_loop
  ret
