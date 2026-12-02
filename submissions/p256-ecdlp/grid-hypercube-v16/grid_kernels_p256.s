// Baseline ARMv8-A scalar assembly for P-256 2-stage (36,37) x-bucketed + K=7 T_z hypercube.
// Pure 64-bit integer scalar subset (x0-x17, x19-x30, sp); zero SIMD, LS64, LSE, or DC ZVA.
.text
.p2align 4
.global grid_pair_step_p256
.global _grid_pair_step_p256
.global grid_build_tz_p256
.global _grid_build_tz_p256
.global grid_link_tx_32
.global _grid_link_tx_32
.global grid_route_rx_st1
.global _grid_route_rx_st1
.global grid_home_step
.global _grid_home_step
.global grid_zero_heads
.global _grid_zero_heads
.global grid_peer_scan
.global _grid_peer_scan
.global grid_chunk_epilogue
.global _grid_chunk_epilogue

grid_pair_step_p256:
_grid_pair_step_p256:
  sub sp, sp, #240
  stp x19, x20, [sp, #144]
  stp x21, x22, [sp, #160]
  stp x23, x24, [sp, #176]
  stp x25, x26, [sp, #192]
  stp x27, x28, [sp, #208]
  stp x29, x30, [sp, #224]
  str x0, [sp, #96]
  movz x25, #0xffff
  movk x25, #0xffff, lsl #16
  movz x26, #0x0001
  movk x26, #0xffff, lsl #32
  movk x26, #0xffff, lsl #48
  ldr x1, [x0, #0]
  str x1, [sp, #104]
  ldr x22, [x0, #8]
  add x22, x22, #272
  ldr x12, [x0, #16]
  str x12, [sp, #112]
  ldr x23, [x0, #24]
  ldr x28, [x0, #32]
  ldp x21, x24, [x12, #0]
  ldr x27, [x12, #16]
  ldr x13, [x0, #120]
  cbnz x13, L_gfwd_t1_entry
  ldr x10, [x22, #16]
  ldp x8, x9, [x22], #304
  subs x4, x21, x8
  sbcs x5, x24, x9
  sbc x6, x27, x10
  str x6, [x23, #16]
  stp x4, x5, [x23], #24
  ldr x12, [sp, #96]
  ldp x0, x1, [x12, #80]
  ldp x2, x3, [x12, #96]
  bl L_gfp_mul3x4_fn
  stp x0, x1, [x28], #16
  stp x2, x3, [x28], #16
  ldr x30, [sp, #104]
  sub x30, x30, #1
L_gfwd_loop_t0:
  ldr x10, [x22, #16]
  ldp x8, x9, [x22], #304
  subs x4, x21, x8
  sbcs x5, x24, x9
  sbc x6, x27, x10
  str x6, [x23, #16]
  stp x4, x5, [x23], #24
  mul x8, x4, x0
  mul x9, x4, x1
  mul x10, x4, x2
  mul x11, x4, x3
  umulh x16, x4, x0
  umulh x17, x4, x1
  umulh x19, x4, x2
  umulh x12, x4, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adc x12, x12, xzr
  mul x16, x5, x0
  mul x17, x5, x1
  mul x19, x5, x2
  mul x20, x5, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adcs x12, x12, x20
  adc x13, xzr, xzr
  umulh x16, x5, x0
  umulh x17, x5, x1
  umulh x19, x5, x2
  umulh x20, x5, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adc x13, x13, x20
  mul x16, x6, x0
  mul x17, x6, x1
  mul x19, x6, x2
  mul x20, x6, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adcs x13, x13, x20
  adc x14, xzr, xzr
  umulh x16, x6, x0
  umulh x17, x6, x1
  umulh x19, x6, x2
  umulh x20, x6, x3
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, x19
  adc x14, x14, x20
  adds x9, x9, x8, lsl #32
  extr x16, x9, x8, #32
  adcs x10, x10, x16
  extr x17, x10, x9, #32
  adcs x11, x11, x17
  adcs x19, x8, x9
  adcs x20, x9, x10
  adcs x0, x10, xzr
  adc x1, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x19, x19, x16
  sbcs x20, x20, x17
  sbcs x0, x0, xzr
  sbc x1, x1, xzr
  adds x11, x11, x8
  extr x2, x11, x10, #32
  lsr x3, x11, #32
  adcs x19, x19, x2
  adcs x20, x20, x3
  adcs x0, x0, x11
  adc x1, x1, x11
  subs x16, x0, x2
  sbc x17, x1, x3
  adds x0, x19, x12
  adcs x1, x20, x13
  adcs x2, x16, x14
  adc x3, x17, xzr
  stp x0, x1, [x28], #16
  stp x2, x3, [x28], #16
  subs x30, x30, #1
  b.ne L_gfwd_loop_t0
  b L_gfwd_post
L_gfwd_t1_entry:
  ldr x10, [x22, #16]
  ldp x8, x9, [x22], #304
  subs x4, x8, x21
  sbcs x5, x9, x24
  sbc x6, x10, x27
  str x6, [x23, #16]
  stp x4, x5, [x23], #24
  ldr x12, [sp, #96]
  ldp x0, x1, [x12, #80]
  ldp x2, x3, [x12, #96]
  bl L_gfp_mul3x4_fn
  stp x0, x1, [x28], #16
  stp x2, x3, [x28], #16
  ldr x30, [sp, #104]
  sub x30, x30, #1
L_gfwd_loop_t1:
  ldr x10, [x22, #16]
  ldp x8, x9, [x22], #304
  subs x4, x8, x21
  sbcs x5, x9, x24
  sbc x6, x10, x27
  str x6, [x23, #16]
  stp x4, x5, [x23], #24
  mul x8, x4, x0
  mul x9, x4, x1
  mul x10, x4, x2
  mul x11, x4, x3
  umulh x16, x4, x0
  umulh x17, x4, x1
  umulh x19, x4, x2
  umulh x12, x4, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adc x12, x12, xzr
  mul x16, x5, x0
  mul x17, x5, x1
  mul x19, x5, x2
  mul x20, x5, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adcs x12, x12, x20
  adc x13, xzr, xzr
  umulh x16, x5, x0
  umulh x17, x5, x1
  umulh x19, x5, x2
  umulh x20, x5, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adc x13, x13, x20
  mul x16, x6, x0
  mul x17, x6, x1
  mul x19, x6, x2
  mul x20, x6, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adcs x13, x13, x20
  adc x14, xzr, xzr
  umulh x16, x6, x0
  umulh x17, x6, x1
  umulh x19, x6, x2
  umulh x20, x6, x3
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, x19
  adc x14, x14, x20
  adds x9, x9, x8, lsl #32
  extr x16, x9, x8, #32
  adcs x10, x10, x16
  extr x17, x10, x9, #32
  adcs x11, x11, x17
  adcs x19, x8, x9
  adcs x20, x9, x10
  adcs x0, x10, xzr
  adc x1, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x19, x19, x16
  sbcs x20, x20, x17
  sbcs x0, x0, xzr
  sbc x1, x1, xzr
  adds x11, x11, x8
  extr x2, x11, x10, #32
  lsr x3, x11, #32
  adcs x19, x19, x2
  adcs x20, x20, x3
  adcs x0, x0, x11
  adc x1, x1, x11
  subs x16, x0, x2
  sbc x17, x1, x3
  adds x0, x19, x12
  adcs x1, x20, x13
  adcs x2, x16, x14
  adc x3, x17, xzr
  stp x0, x1, [x28], #16
  stp x2, x3, [x28], #16
  subs x30, x30, #1
  b.ne L_gfwd_loop_t1
L_gfwd_post:
  bl L_gfp_inv_p256
  movz x4, #1
  mov x5, xzr
  mov x6, xzr
  mov x7, xzr
  bl L_gfp_mul_fn
  bl L_gfp_canon_eps2
  sub x22, x22, #576
  sub x23, x23, #24
  sub x28, x28, #64
  ldr x12, [sp, #96]
  ldr x24, [x12, #40]
  ldr x29, [x12, #56]
  ldr x15, [x12, #64]
  str x15, [sp, #128]
  ldr x21, [x12, #72]
  ldr x27, [sp, #112]
  ldr x30, [sp, #104]
  sub x30, x30, #1
L_gbwd_loop:
  stp x0, x1, [sp, #0]
  stp x2, x3, [sp, #16]
  ldp x6, x7, [x28, #16]
  ldp x4, x5, [x28], #-32
  mul x8, x0, x4
  mul x9, x0, x5
  mul x10, x0, x6
  mul x11, x0, x7
  umulh x16, x0, x4
  umulh x17, x0, x5
  umulh x19, x0, x6
  umulh x12, x0, x7
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adc x12, x12, xzr
  mul x16, x1, x4
  mul x17, x1, x5
  mul x19, x1, x6
  mul x20, x1, x7
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adcs x12, x12, x20
  adc x13, xzr, xzr
  umulh x16, x1, x4
  umulh x17, x1, x5
  umulh x19, x1, x6
  umulh x20, x1, x7
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adc x13, x13, x20
  mul x16, x2, x4
  mul x17, x2, x5
  mul x19, x2, x6
  mul x20, x2, x7
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adcs x13, x13, x20
  adc x14, xzr, xzr
  umulh x16, x2, x4
  umulh x17, x2, x5
  umulh x19, x2, x6
  umulh x20, x2, x7
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, x19
  adc x14, x14, x20
  mul x16, x3, x4
  mul x17, x3, x5
  mul x19, x3, x6
  mul x20, x3, x7
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, x19
  adcs x14, x14, x20
  adc x15, xzr, xzr
  umulh x16, x3, x4
  umulh x17, x3, x5
  umulh x19, x3, x6
  umulh x20, x3, x7
  adds x12, x12, x16
  adcs x13, x13, x17
  adcs x14, x14, x19
  adc x15, x15, x20
  adds x9, x9, x8, lsl #32
  extr x16, x9, x8, #32
  adcs x10, x10, x16
  extr x17, x10, x9, #32
  adcs x11, x11, x17
  adcs x19, x8, x9
  adcs x20, x9, x10
  adcs x0, x10, xzr
  adc x1, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x19, x19, x16
  sbcs x20, x20, x17
  sbcs x0, x0, xzr
  sbc x1, x1, xzr
  adds x11, x11, x8
  extr x2, x11, x10, #32
  lsr x3, x11, #32
  adcs x19, x19, x2
  adcs x20, x20, x3
  adcs x0, x0, x11
  adc x1, x1, x11
  subs x16, x0, x2
  sbc x17, x1, x3
  adds x0, x19, x12
  adcs x1, x20, x13
  adcs x2, x16, x14
  adcs x3, x17, x15
  b.cc L_nr_inv_i
  adds x0, x0, #1
  sbcs x1, x1, x25
  sbcs x2, x2, xzr
  sbc x3, x3, x26
L_nr_inv_i:
  mul x9, x0, x1
  mul x10, x0, x2
  mul x11, x0, x3
  umulh x16, x0, x1
  umulh x17, x0, x2
  umulh x12, x0, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adc x12, x12, xzr
  mul x16, x1, x2
  mul x17, x1, x3
  mul x13, x2, x3
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, xzr
  adc x14, xzr, xzr
  umulh x16, x1, x2
  umulh x17, x1, x3
  umulh x19, x2, x3
  adds x12, x12, x16
  adcs x13, x13, x17
  adc x14, x14, x19
  adds x9, x9, x9
  adcs x10, x10, x10
  adcs x11, x11, x11
  adcs x12, x12, x12
  adcs x13, x13, x13
  adcs x14, x14, x14
  adc x15, xzr, xzr
  mul x8, x0, x0
  umulh x16, x0, x0
  mul x17, x1, x1
  umulh x19, x1, x1
  mul x20, x2, x2
  umulh x6, x2, x2
  mul x4, x3, x3
  umulh x5, x3, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adcs x12, x12, x20
  adcs x13, x13, x6
  adcs x14, x14, x4
  adc x15, x15, x5
  adds x9, x9, x8, lsl #32
  extr x16, x9, x8, #32
  adcs x10, x10, x16
  extr x17, x10, x9, #32
  adcs x11, x11, x17
  adcs x19, x8, x9
  adcs x20, x9, x10
  adcs x0, x10, xzr
  adc x1, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x19, x19, x16
  sbcs x20, x20, x17
  sbcs x0, x0, xzr
  sbc x1, x1, xzr
  adds x11, x11, x8
  extr x2, x11, x10, #32
  lsr x3, x11, #32
  adcs x19, x19, x2
  adcs x20, x20, x3
  adcs x0, x0, x11
  adc x1, x1, x11
  subs x16, x0, x2
  sbc x17, x1, x3
  adds x0, x19, x12
  adcs x1, x20, x13
  adcs x2, x16, x14
  adcs x3, x17, x15
  b.cc L_nr_sqr_m
  adds x0, x0, #1
  sbcs x1, x1, x25
  sbcs x2, x2, xzr
  sbc x3, x3, x26
L_nr_sqr_m:
  ldp x4, x5, [x27, #64]
  ldp x6, x7, [x27, #80]
  ldp x8, x9, [x22, #48]
  ldp x10, x11, [x22, #64]
  adds x4, x4, x8
  adcs x5, x5, x9
  adcs x6, x6, x10
  adc x7, x7, x11
  umulh x8, x0, x4
  mul x9, x0, x5
  umulh x10, x0, x5
  mul x11, x0, x6
  umulh x12, x0, x6
  mul x13, x0, x7
  adds x14, x8, x9
  adcs x15, x10, x11
  adc x16, x12, x13
  ldp x4, x5, [x27, #96]
  ldp x6, x7, [x27, #112]
  ldp x8, x9, [x22, #80]
  ldp x10, x11, [x22, #96]
  adds x4, x4, x8
  adcs x5, x5, x9
  adcs x6, x6, x10
  adc x7, x7, x11
  umulh x8, x1, x4
  mul x9, x1, x5
  umulh x10, x1, x5
  mul x11, x1, x6
  umulh x12, x1, x6
  mul x13, x1, x7
  adds x14, x14, x8
  adcs x15, x15, x10
  adc x16, x16, x12
  adds x14, x14, x9
  adcs x15, x15, x11
  adc x16, x16, x13
  ldp x4, x5, [x27, #128]
  ldp x6, x7, [x27, #144]
  ldp x8, x9, [x22, #112]
  ldp x10, x11, [x22, #128]
  adds x4, x4, x8
  adcs x5, x5, x9
  adcs x6, x6, x10
  adc x7, x7, x11
  umulh x8, x2, x4
  mul x9, x2, x5
  umulh x10, x2, x5
  mul x11, x2, x6
  umulh x12, x2, x6
  mul x13, x2, x7
  adds x14, x14, x8
  adcs x15, x15, x10
  adc x16, x16, x12
  adds x14, x14, x9
  adcs x15, x15, x11
  adc x16, x16, x13
  ldp x4, x5, [x27, #160]
  ldp x6, x7, [x27, #176]
  ldp x8, x9, [x22, #144]
  ldp x10, x11, [x22, #160]
  adds x4, x4, x8
  adcs x5, x5, x9
  adcs x6, x6, x10
  adc x7, x7, x11
  umulh x8, x3, x4
  mul x9, x3, x5
  umulh x10, x3, x5
  mul x11, x3, x6
  umulh x12, x3, x6
  mul x13, x3, x7
  adds x14, x14, x8
  adcs x15, x15, x10
  adc x16, x16, x12
  adds x14, x14, x9
  adcs x15, x15, x11
  adc x16, x16, x13
  ldp x4, x5, [x22, #32]
  subs x14, x14, x4
  sbcs x15, x15, x5
  sbc x16, x16, xzr
  ldp x4, x5, [x27, #32]
  ldr x6, [x27, #48]
  adds x14, x14, x4
  adcs x15, x15, x5
  adc x16, x16, x6
  ldp x5, x6, [x27, #192]
  and x4, x0, #0x1fffffffff
  add x4, x5, x4, lsl #5
  ldp x12, x13, [x4, #0]
  ldp x17, x19, [x4, #16]
  extr x4, x1, x0, #37
  and x4, x4, #0x1fffffffff
  add x4, x6, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, xzr, xzr
  ldp x5, x6, [x27, #208]
  ubfx x4, x1, #10, #37
  add x4, x5, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  extr x4, x2, x1, #47
  and x4, x4, #0x1fffffffff
  add x4, x6, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  ldp x5, x6, [x27, #224]
  ubfx x4, x2, #20, #36
  add x4, x5, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  extr x4, x3, x2, #56
  and x4, x4, #0xfffffffff
  add x4, x6, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  ldr x5, [x27, #240]
  lsr x4, x3, #28
  add x4, x5, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  add x4, x27, x20, lsl #5
  ldp x8, x9, [x4, #256]
  ldp x10, x11, [x4, #272]
  adds x0, x12, x8
  adcs x1, x13, x9
  adcs x2, x17, x10
  adcs x3, x19, x11
  b.cc L_tz_ok_m
  adds x0, x0, #1
  sbcs x1, x1, x25
  sbcs x2, x2, xzr
  sbc x3, x3, x26
L_tz_ok_m:
  ldp x4, x5, [x22, #176]
  ldp x6, x7, [x22, #192]
  umulh x8, x0, x4
  mul x9, x0, x5
  umulh x10, x0, x5
  mul x11, x0, x6
  umulh x12, x0, x6
  mul x13, x0, x7
  adds x17, x8, x9
  adcs x19, x10, x11
  adc x20, x12, x13
  ldp x4, x5, [x22, #208]
  ldp x6, x7, [x22, #224]
  umulh x8, x1, x4
  mul x9, x1, x5
  umulh x10, x1, x5
  mul x11, x1, x6
  umulh x12, x1, x6
  mul x13, x1, x7
  adds x17, x17, x8
  adcs x19, x19, x10
  adc x20, x20, x12
  adds x17, x17, x9
  adcs x19, x19, x11
  adc x20, x20, x13
  ldp x4, x5, [x22, #240]
  ldp x6, x7, [x22, #256]
  umulh x8, x2, x4
  mul x9, x2, x5
  umulh x10, x2, x5
  mul x11, x2, x6
  umulh x12, x2, x6
  mul x13, x2, x7
  adds x17, x17, x8
  adcs x19, x19, x10
  adc x20, x20, x12
  adds x17, x17, x9
  adcs x19, x19, x11
  adc x20, x20, x13
  ldp x6, x7, [x22, #16]
  ldp x4, x5, [x22], #-304
  umulh x8, x3, x4
  mul x9, x3, x5
  umulh x10, x3, x5
  mul x11, x3, x6
  umulh x12, x3, x6
  mul x13, x3, x7
  adds x17, x17, x8
  adcs x19, x19, x10
  adc x20, x20, x12
  adds x17, x17, x9
  adcs x19, x19, x11
  adc x20, x20, x13
  subs x0, x14, x17
  sbcs x1, x15, x19
  sbc x2, x16, x20
  adds x8, x14, x17
  adcs x9, x15, x19
  adc x10, x16, x20
  ldr x19, [sp, #128]
  orr x20, x21, x30, lsl #1
  lsr x4, x2, #28
  extr x2, x2, x1, #28
  bfi x2, x19, #0, #27
  bfi x0, x20, #0, #30
  ldr x6, [x24, x4, lsl #3]
  tbnz x6, #21, L_dp_m
  stp x2, x1, [x6], #16
  stp x29, x0, [x6], #16
  str x6, [x24, x4, lsl #3]
L_dp_m:
  lsr x4, x10, #28
  extr x10, x10, x9, #28
  bfi x10, x19, #0, #27
  bfi x8, x20, #0, #30
  orr x8, x8, #1
  ldr x6, [x24, x4, lsl #3]
  tbnz x6, #21, L_dm_m
  stp x10, x9, [x6], #16
  stp x29, x8, [x6], #16
  str x6, [x24, x4, lsl #3]
L_dm_m:
  ldp x0, x1, [sp, #0]
  ldp x2, x3, [sp, #16]
  ldr x6, [x23, #16]
  ldp x4, x5, [x23], #-24
  mul x8, x4, x0
  mul x9, x4, x1
  mul x10, x4, x2
  mul x11, x4, x3
  umulh x16, x4, x0
  umulh x17, x4, x1
  umulh x19, x4, x2
  umulh x12, x4, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adc x12, x12, xzr
  mul x16, x5, x0
  mul x17, x5, x1
  mul x19, x5, x2
  mul x20, x5, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adcs x12, x12, x20
  adc x13, xzr, xzr
  umulh x16, x5, x0
  umulh x17, x5, x1
  umulh x19, x5, x2
  umulh x20, x5, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adc x13, x13, x20
  mul x16, x6, x0
  mul x17, x6, x1
  mul x19, x6, x2
  mul x20, x6, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adcs x13, x13, x20
  adc x14, xzr, xzr
  umulh x16, x6, x0
  umulh x17, x6, x1
  umulh x19, x6, x2
  umulh x20, x6, x3
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, x19
  adc x14, x14, x20
  adds x9, x9, x8, lsl #32
  extr x16, x9, x8, #32
  adcs x10, x10, x16
  extr x17, x10, x9, #32
  adcs x11, x11, x17
  adcs x19, x8, x9
  adcs x20, x9, x10
  adcs x0, x10, xzr
  adc x1, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x19, x19, x16
  sbcs x20, x20, x17
  sbcs x0, x0, xzr
  sbc x1, x1, xzr
  adds x11, x11, x8
  extr x2, x11, x10, #32
  lsr x3, x11, #32
  adcs x19, x19, x2
  adcs x20, x20, x3
  adcs x0, x0, x11
  adc x1, x1, x11
  subs x16, x0, x2
  sbc x17, x1, x3
  adds x0, x19, x12
  adcs x1, x20, x13
  adcs x2, x16, x14
  adc x3, x17, xzr
  subs x30, x30, #1
  b.ne L_gbwd_loop
  ldr x12, [sp, #96]
  ldp x4, x5, [x12, #80]
  ldp x6, x7, [x12, #96]
  bl L_gfp_mul_fn
  bl L_gfp_sqr_fn
  ldp x4, x5, [x27, #64]
  ldp x6, x7, [x27, #80]
  ldp x8, x9, [x22, #48]
  ldp x10, x11, [x22, #64]
  adds x4, x4, x8
  adcs x5, x5, x9
  adcs x6, x6, x10
  adc x7, x7, x11
  umulh x8, x0, x4
  mul x9, x0, x5
  umulh x10, x0, x5
  mul x11, x0, x6
  umulh x12, x0, x6
  mul x13, x0, x7
  adds x14, x8, x9
  adcs x15, x10, x11
  adc x16, x12, x13
  ldp x4, x5, [x27, #96]
  ldp x6, x7, [x27, #112]
  ldp x8, x9, [x22, #80]
  ldp x10, x11, [x22, #96]
  adds x4, x4, x8
  adcs x5, x5, x9
  adcs x6, x6, x10
  adc x7, x7, x11
  umulh x8, x1, x4
  mul x9, x1, x5
  umulh x10, x1, x5
  mul x11, x1, x6
  umulh x12, x1, x6
  mul x13, x1, x7
  adds x14, x14, x8
  adcs x15, x15, x10
  adc x16, x16, x12
  adds x14, x14, x9
  adcs x15, x15, x11
  adc x16, x16, x13
  ldp x4, x5, [x27, #128]
  ldp x6, x7, [x27, #144]
  ldp x8, x9, [x22, #112]
  ldp x10, x11, [x22, #128]
  adds x4, x4, x8
  adcs x5, x5, x9
  adcs x6, x6, x10
  adc x7, x7, x11
  umulh x8, x2, x4
  mul x9, x2, x5
  umulh x10, x2, x5
  mul x11, x2, x6
  umulh x12, x2, x6
  mul x13, x2, x7
  adds x14, x14, x8
  adcs x15, x15, x10
  adc x16, x16, x12
  adds x14, x14, x9
  adcs x15, x15, x11
  adc x16, x16, x13
  ldp x4, x5, [x27, #160]
  ldp x6, x7, [x27, #176]
  ldp x8, x9, [x22, #144]
  ldp x10, x11, [x22, #160]
  adds x4, x4, x8
  adcs x5, x5, x9
  adcs x6, x6, x10
  adc x7, x7, x11
  umulh x8, x3, x4
  mul x9, x3, x5
  umulh x10, x3, x5
  mul x11, x3, x6
  umulh x12, x3, x6
  mul x13, x3, x7
  adds x14, x14, x8
  adcs x15, x15, x10
  adc x16, x16, x12
  adds x14, x14, x9
  adcs x15, x15, x11
  adc x16, x16, x13
  ldp x4, x5, [x22, #32]
  subs x14, x14, x4
  sbcs x15, x15, x5
  sbc x16, x16, xzr
  ldp x4, x5, [x27, #32]
  ldr x6, [x27, #48]
  adds x14, x14, x4
  adcs x15, x15, x5
  adc x16, x16, x6
  bl L_tz_lookup_fn
  ldp x4, x5, [x22, #176]
  ldp x6, x7, [x22, #192]
  umulh x8, x0, x4
  mul x9, x0, x5
  umulh x10, x0, x5
  mul x11, x0, x6
  umulh x12, x0, x6
  mul x13, x0, x7
  adds x17, x8, x9
  adcs x19, x10, x11
  adc x20, x12, x13
  ldp x4, x5, [x22, #208]
  ldp x6, x7, [x22, #224]
  umulh x8, x1, x4
  mul x9, x1, x5
  umulh x10, x1, x5
  mul x11, x1, x6
  umulh x12, x1, x6
  mul x13, x1, x7
  adds x17, x17, x8
  adcs x19, x19, x10
  adc x20, x20, x12
  adds x17, x17, x9
  adcs x19, x19, x11
  adc x20, x20, x13
  ldp x4, x5, [x22, #240]
  ldp x6, x7, [x22, #256]
  umulh x8, x2, x4
  mul x9, x2, x5
  umulh x10, x2, x5
  mul x11, x2, x6
  umulh x12, x2, x6
  mul x13, x2, x7
  adds x17, x17, x8
  adcs x19, x19, x10
  adc x20, x20, x12
  adds x17, x17, x9
  adcs x19, x19, x11
  adc x20, x20, x13
  ldp x6, x7, [x22, #16]
  ldp x4, x5, [x22, #0]
  umulh x8, x3, x4
  mul x9, x3, x5
  umulh x10, x3, x5
  mul x11, x3, x6
  umulh x12, x3, x6
  mul x13, x3, x7
  adds x17, x17, x8
  adcs x19, x19, x10
  adc x20, x20, x12
  adds x17, x17, x9
  adcs x19, x19, x11
  adc x20, x20, x13
  subs x0, x14, x17
  sbcs x1, x15, x19
  sbc x2, x16, x20
  adds x8, x14, x17
  adcs x9, x15, x19
  adc x10, x16, x20
  ldr x19, [sp, #128]
  mov x20, x21
  lsr x4, x2, #28
  extr x2, x2, x1, #28
  bfi x2, x19, #0, #27
  bfi x0, x20, #0, #30
  ldr x6, [x24, x4, lsl #3]
  tbnz x6, #21, L_dp_e
  stp x2, x1, [x6], #16
  stp x29, x0, [x6], #16
  str x6, [x24, x4, lsl #3]
L_dp_e:
  lsr x4, x10, #28
  extr x10, x10, x9, #28
  bfi x10, x19, #0, #27
  bfi x8, x20, #0, #30
  orr x8, x8, #1
  ldr x6, [x24, x4, lsl #3]
  tbnz x6, #21, L_dm_e
  stp x10, x9, [x6], #16
  stp x29, x8, [x6], #16
  str x6, [x24, x4, lsl #3]
L_dm_e:
  ldr x12, [sp, #96]
  ldr x13, [x12, #0]
  lsl x13, x13, #1
  str x13, [x12, #48]
  ldp x19, x20, [sp, #144]
  ldp x21, x22, [sp, #160]
  ldp x23, x24, [sp, #176]
  ldp x25, x26, [sp, #192]
  ldp x27, x28, [sp, #208]
  ldp x29, x30, [sp, #224]
  add sp, sp, #240
  ret
L_gfp_canon_eps2:
  adds x4, x0, #1
  sbcs x5, x1, x25
  sbcs x6, x2, xzr
  sbcs x7, x3, x26
  csel x0, x4, x0, cs
  csel x1, x5, x1, cs
  csel x2, x6, x2, cs
  csel x3, x7, x3, cs
  ldr x12, [sp, #96]
  ldr x13, [x12, #112]
  cbz x13, L_eps2_done
  mov x4, #-1
  subs x0, x4, x0
  sbcs x1, x25, x1
  sbcs x2, xzr, x2
  sbc x3, x26, x3
L_eps2_done:
  ret
L_gfp_inv_p256:
  sub sp, sp, #176
  stp x22, x30, [sp, #160]
  stp x0, x1, [sp, #0]
  stp x2, x3, [sp, #16]
  movz x22, #1
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #0]
  ldp x6, x7, [sp, #16]
  bl L_gfp_mul_fn
  stp x0, x1, [sp, #32]
  stp x2, x3, [sp, #48]
  movz x22, #1
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #0]
  ldp x6, x7, [sp, #16]
  bl L_gfp_mul_fn
  stp x0, x1, [sp, #64]
  stp x2, x3, [sp, #80]
  movz x22, #3
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #64]
  ldp x6, x7, [sp, #80]
  bl L_gfp_mul_fn
  stp x0, x1, [sp, #128]
  stp x2, x3, [sp, #144]
  movz x22, #6
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #128]
  ldp x6, x7, [sp, #144]
  bl L_gfp_mul_fn
  movz x22, #3
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #64]
  ldp x6, x7, [sp, #80]
  bl L_gfp_mul_fn
  stp x0, x1, [sp, #128]
  stp x2, x3, [sp, #144]
  movz x22, #15
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #128]
  ldp x6, x7, [sp, #144]
  bl L_gfp_mul_fn
  stp x0, x1, [sp, #96]
  stp x2, x3, [sp, #112]
  movz x22, #2
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #32]
  ldp x6, x7, [sp, #48]
  bl L_gfp_mul_fn
  stp x0, x1, [sp, #128]
  stp x2, x3, [sp, #144]
  movz x22, #32
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #0]
  ldp x6, x7, [sp, #16]
  bl L_gfp_mul_fn
  movz x22, #128
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #128]
  ldp x6, x7, [sp, #144]
  bl L_gfp_mul_fn
  movz x22, #32
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #128]
  ldp x6, x7, [sp, #144]
  bl L_gfp_mul_fn
  movz x22, #30
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #96]
  ldp x6, x7, [sp, #112]
  bl L_gfp_mul_fn
  movz x22, #2
  bl L_gfp_sqr_n
  ldp x4, x5, [sp, #0]
  ldp x6, x7, [sp, #16]
  bl L_gfp_mul_fn
  ldp x22, x30, [sp, #160]
  add sp, sp, #176
  ret
L_gfp_sqr_n:
  mul x9, x0, x1
  mul x10, x0, x2
  mul x11, x0, x3
  umulh x16, x0, x1
  umulh x17, x0, x2
  umulh x12, x0, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adc x12, x12, xzr
  mul x16, x1, x2
  mul x17, x1, x3
  mul x13, x2, x3
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, xzr
  adc x14, xzr, xzr
  umulh x16, x1, x2
  umulh x17, x1, x3
  umulh x19, x2, x3
  adds x12, x12, x16
  adcs x13, x13, x17
  adc x14, x14, x19
  adds x9, x9, x9
  adcs x10, x10, x10
  adcs x11, x11, x11
  adcs x12, x12, x12
  adcs x13, x13, x13
  adcs x14, x14, x14
  adc x15, xzr, xzr
  mul x8, x0, x0
  umulh x16, x0, x0
  mul x17, x1, x1
  umulh x19, x1, x1
  mul x20, x2, x2
  umulh x6, x2, x2
  mul x4, x3, x3
  umulh x5, x3, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adcs x12, x12, x20
  adcs x13, x13, x6
  adcs x14, x14, x4
  adc x15, x15, x5
  adds x9, x9, x8, lsl #32
  extr x16, x9, x8, #32
  adcs x10, x10, x16
  extr x17, x10, x9, #32
  adcs x11, x11, x17
  adcs x19, x8, x9
  adcs x20, x9, x10
  adcs x0, x10, xzr
  adc x1, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x19, x19, x16
  sbcs x20, x20, x17
  sbcs x0, x0, xzr
  sbc x1, x1, xzr
  adds x11, x11, x8
  extr x2, x11, x10, #32
  lsr x3, x11, #32
  adcs x19, x19, x2
  adcs x20, x20, x3
  adcs x0, x0, x11
  adc x1, x1, x11
  subs x16, x0, x2
  sbc x17, x1, x3
  adds x0, x19, x12
  adcs x1, x20, x13
  adcs x2, x16, x14
  adcs x3, x17, x15
  b.cc L_nr_sqrn
  adds x0, x0, #1
  sbcs x1, x1, x25
  sbcs x2, x2, xzr
  sbc x3, x3, x26
L_nr_sqrn:
  subs x22, x22, #1
  b.ne L_gfp_sqr_n
  ret
L_gfp_mul_fn:
  mul x8, x0, x4
  mul x9, x0, x5
  mul x10, x0, x6
  mul x11, x0, x7
  umulh x16, x0, x4
  umulh x17, x0, x5
  umulh x19, x0, x6
  umulh x12, x0, x7
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adc x12, x12, xzr
  mul x16, x1, x4
  mul x17, x1, x5
  mul x19, x1, x6
  mul x20, x1, x7
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adcs x12, x12, x20
  adc x13, xzr, xzr
  umulh x16, x1, x4
  umulh x17, x1, x5
  umulh x19, x1, x6
  umulh x20, x1, x7
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adc x13, x13, x20
  mul x16, x2, x4
  mul x17, x2, x5
  mul x19, x2, x6
  mul x20, x2, x7
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adcs x13, x13, x20
  adc x14, xzr, xzr
  umulh x16, x2, x4
  umulh x17, x2, x5
  umulh x19, x2, x6
  umulh x20, x2, x7
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, x19
  adc x14, x14, x20
  mul x16, x3, x4
  mul x17, x3, x5
  mul x19, x3, x6
  mul x20, x3, x7
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, x19
  adcs x14, x14, x20
  adc x15, xzr, xzr
  umulh x16, x3, x4
  umulh x17, x3, x5
  umulh x19, x3, x6
  umulh x20, x3, x7
  adds x12, x12, x16
  adcs x13, x13, x17
  adcs x14, x14, x19
  adc x15, x15, x20
  adds x9, x9, x8, lsl #32
  extr x16, x9, x8, #32
  adcs x10, x10, x16
  extr x17, x10, x9, #32
  adcs x11, x11, x17
  adcs x19, x8, x9
  adcs x20, x9, x10
  adcs x0, x10, xzr
  adc x1, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x19, x19, x16
  sbcs x20, x20, x17
  sbcs x0, x0, xzr
  sbc x1, x1, xzr
  adds x11, x11, x8
  extr x2, x11, x10, #32
  lsr x3, x11, #32
  adcs x19, x19, x2
  adcs x20, x20, x3
  adcs x0, x0, x11
  adc x1, x1, x11
  subs x16, x0, x2
  sbc x17, x1, x3
  adds x0, x19, x12
  adcs x1, x20, x13
  adcs x2, x16, x14
  adcs x3, x17, x15
  b.cc L_nr_mulfn
  adds x0, x0, #1
  sbcs x1, x1, x25
  sbcs x2, x2, xzr
  sbc x3, x3, x26
L_nr_mulfn:
  ret

L_gfp_mul3x4_fn:
  mul x8, x4, x0
  mul x9, x4, x1
  mul x10, x4, x2
  mul x11, x4, x3
  umulh x16, x4, x0
  umulh x17, x4, x1
  umulh x19, x4, x2
  umulh x12, x4, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adc x12, x12, xzr
  mul x16, x5, x0
  mul x17, x5, x1
  mul x19, x5, x2
  mul x20, x5, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adcs x12, x12, x20
  adc x13, xzr, xzr
  umulh x16, x5, x0
  umulh x17, x5, x1
  umulh x19, x5, x2
  umulh x20, x5, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adc x13, x13, x20
  mul x16, x6, x0
  mul x17, x6, x1
  mul x19, x6, x2
  mul x20, x6, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adcs x12, x12, x19
  adcs x13, x13, x20
  adc x14, xzr, xzr
  umulh x16, x6, x0
  umulh x17, x6, x1
  umulh x19, x6, x2
  umulh x20, x6, x3
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, x19
  adc x14, x14, x20
  adds x9, x9, x8, lsl #32
  extr x16, x9, x8, #32
  adcs x10, x10, x16
  extr x17, x10, x9, #32
  adcs x11, x11, x17
  adcs x19, x8, x9
  adcs x20, x9, x10
  adcs x0, x10, xzr
  adc x1, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x19, x19, x16
  sbcs x20, x20, x17
  sbcs x0, x0, xzr
  sbc x1, x1, xzr
  adds x11, x11, x8
  extr x2, x11, x10, #32
  lsr x3, x11, #32
  adcs x19, x19, x2
  adcs x20, x20, x3
  adcs x0, x0, x11
  adc x1, x1, x11
  subs x16, x0, x2
  sbc x17, x1, x3
  adds x0, x19, x12
  adcs x1, x20, x13
  adcs x2, x16, x14
  adc x3, x17, xzr
  ret

L_gfp_sqr_fn:
  mul x9, x0, x1
  mul x10, x0, x2
  mul x11, x0, x3
  umulh x16, x0, x1
  umulh x17, x0, x2
  umulh x12, x0, x3
  adds x10, x10, x16
  adcs x11, x11, x17
  adc x12, x12, xzr
  mul x16, x1, x2
  mul x17, x1, x3
  mul x13, x2, x3
  adds x11, x11, x16
  adcs x12, x12, x17
  adcs x13, x13, xzr
  adc x14, xzr, xzr
  umulh x16, x1, x2
  umulh x17, x1, x3
  umulh x19, x2, x3
  adds x12, x12, x16
  adcs x13, x13, x17
  adc x14, x14, x19
  adds x9, x9, x9
  adcs x10, x10, x10
  adcs x11, x11, x11
  adcs x12, x12, x12
  adcs x13, x13, x13
  adcs x14, x14, x14
  adc x15, xzr, xzr
  mul x8, x0, x0
  umulh x16, x0, x0
  mul x17, x1, x1
  umulh x19, x1, x1
  mul x20, x2, x2
  umulh x6, x2, x2
  mul x4, x3, x3
  umulh x5, x3, x3
  adds x9, x9, x16
  adcs x10, x10, x17
  adcs x11, x11, x19
  adcs x12, x12, x20
  adcs x13, x13, x6
  adcs x14, x14, x4
  adc x15, x15, x5
  adds x9, x9, x8, lsl #32
  extr x16, x9, x8, #32
  adcs x10, x10, x16
  extr x17, x10, x9, #32
  adcs x11, x11, x17
  adcs x19, x8, x9
  adcs x20, x9, x10
  adcs x0, x10, xzr
  adc x1, xzr, xzr
  subs x11, x11, x8, lsl #32
  sbcs x19, x19, x16
  sbcs x20, x20, x17
  sbcs x0, x0, xzr
  sbc x1, x1, xzr
  adds x11, x11, x8
  extr x2, x11, x10, #32
  lsr x3, x11, #32
  adcs x19, x19, x2
  adcs x20, x20, x3
  adcs x0, x0, x11
  adc x1, x1, x11
  subs x16, x0, x2
  sbc x17, x1, x3
  adds x0, x19, x12
  adcs x1, x20, x13
  adcs x2, x16, x14
  adcs x3, x17, x15
  b.cc L_nr_sqrfn
  adds x0, x0, #1
  sbcs x1, x1, x25
  sbcs x2, x2, xzr
  sbc x3, x3, x26
L_nr_sqrfn:
  ret

L_tz_lookup_fn:
  ldp x5, x6, [x27, #192]
  and x4, x0, #0x1fffffffff
  add x4, x5, x4, lsl #5
  ldp x12, x13, [x4, #0]
  ldp x17, x19, [x4, #16]
  extr x4, x1, x0, #37
  and x4, x4, #0x1fffffffff
  add x4, x6, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, xzr, xzr
  ldp x5, x6, [x27, #208]
  ubfx x4, x1, #10, #37
  add x4, x5, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  extr x4, x2, x1, #47
  and x4, x4, #0x1fffffffff
  add x4, x6, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  ldp x5, x6, [x27, #224]
  ubfx x4, x2, #20, #36
  add x4, x5, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  extr x4, x3, x2, #56
  and x4, x4, #0xfffffffff
  add x4, x6, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  ldr x5, [x27, #240]
  lsr x4, x3, #28
  add x4, x5, x4, lsl #5
  ldp x8, x9, [x4, #0]
  ldp x10, x11, [x4, #16]
  adds x12, x12, x8
  adcs x13, x13, x9
  adcs x17, x17, x10
  adcs x19, x19, x11
  adc x20, x20, xzr
  add x4, x27, x20, lsl #5
  ldp x8, x9, [x4, #256]
  ldp x10, x11, [x4, #272]
  adds x0, x12, x8
  adcs x1, x13, x9
  adcs x2, x17, x10
  adcs x3, x19, x11
  b.cc L_tz_ok_fn
  adds x0, x0, #1
  sbcs x1, x1, x25
  sbcs x2, x2, xzr
  sbc x3, x3, x26
L_tz_ok_fn:
  ret

grid_build_tz_p256:
_grid_build_tz_p256:
  cbz x3, L_btz_done
  movz x16, #0xffff
  movk x16, #0xffff, lsl #16
  movz x17, #0x0001
  movk x17, #0xffff, lsl #32
  movk x17, #0xffff, lsl #48
  ldp x8, x9, [x1, #0]
  ldp x10, x11, [x1, #16]
  ldp x12, x13, [x2, #0]
  ldp x14, x15, [x2, #16]
  sub x3, x3, #1
  cbnz x4, L_btz_bwd_entry
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  lsr x5, x3, #4
  cbz x5, L_btz_f_tchk
L_btz_f_u16:
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_0
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_0:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_1
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_1:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_2
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_2:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_3
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_3:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_4
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_4:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_5
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_5:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_6
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_6:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_7
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_7:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_8
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_8:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_9
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_9:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_10
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_10:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_11
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_11:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_12
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_12:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_13
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_13:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_14
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_14:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_15
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_15:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  subs x5, x5, #1
  b.ne L_btz_f_u16
L_btz_f_tchk:
  and x5, x3, #15
  cbz x5, L_btz_done
L_btz_f_tail:
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bf_t
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bf_t:
  stp x8, x9, [x0], #16
  stp x10, x11, [x0], #16
  subs x5, x5, #1
  b.ne L_btz_f_tail
  b L_btz_done
L_btz_bwd_entry:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  lsr x5, x3, #4
  cbz x5, L_btz_b_tchk
L_btz_b_u16:
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_0
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_0:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_1
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_1:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_2
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_2:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_3
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_3:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_4
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_4:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_5
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_5:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_6
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_6:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_7
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_7:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_8
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_8:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_9
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_9:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_10
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_10:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_11
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_11:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_12
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_12:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_13
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_13:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_14
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_14:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_15
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_15:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  subs x5, x5, #1
  b.ne L_btz_b_u16
L_btz_b_tchk:
  and x5, x3, #15
  cbz x5, L_btz_done
L_btz_b_tail:
  adds x8, x8, x12
  adcs x9, x9, x13
  adcs x10, x10, x14
  adcs x11, x11, x15
  b.cc L_bb_t
  adds x8, x8, #1
  sbcs x9, x9, x16
  sbcs x10, x10, xzr
  sbc x11, x11, x17
L_bb_t:
  stp x10, x11, [x0, #16]
  stp x8, x9, [x0], #-32
  subs x5, x5, #1
  b.ne L_btz_b_tail
L_btz_done:
  ret

grid_link_tx_32:
_grid_link_tx_32:
  lsr x5, x2, #5
  cbz x5, L_tx32_tchk
L_tx32_u32:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  subs x5, x5, #1
  b.ne L_tx32_u32
L_tx32_tchk:
  and x5, x2, #31
  cbz x5, L_tx32_done
L_tx32_tail:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  stp x6, x7, [x1], #16
  stp x8, x9, [x1], #16
  subs x5, x5, #1
  b.ne L_tx32_tail
L_tx32_done:
  mov x0, x2
  ret

grid_route_rx_st1:
_grid_route_rx_st1:
  lsr x5, x2, #5
  cbz x5, L_rx1_tchk
L_rx1_u32:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d0
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d0:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d1
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d1:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d2
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d2:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d3
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d3:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d4
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d4:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d5
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d5:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d6
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d6:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d7
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d7:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d8
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d8:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d9
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d9:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d10
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d10:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d11
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d11:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d12
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d12:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d13
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d13:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d14
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d14:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d15
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d15:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d16
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d16:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d17
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d17:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d18
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d18:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d19
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d19:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d20
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d20:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d21
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d21:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d22
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d22:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d23
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d23:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d24
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d24:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d25
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d25:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d26
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d26:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d27
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d27:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d28
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d28:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d29
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d29:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d30
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d30:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_d31
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_d31:
  subs x5, x5, #1
  b.ne L_rx1_u32
L_rx1_tchk:
  and x5, x2, #31
  cbz x5, L_rx1_done
L_rx1_tail:
  ldp x6, x7, [x0], #16
  ldp x8, x9, [x0], #16
  lsr x11, x6, #27
  ldr x12, [x1, x11, lsl #3]
  tbnz x12, #21, L_rx1_dt
  stp x6, x7, [x12], #16
  stp x8, x9, [x12], #16
  str x12, [x1, x11, lsl #3]
L_rx1_dt:
  subs x5, x5, #1
  b.ne L_rx1_tail
L_rx1_done:
  mov x0, x2
  ret

grid_home_step:
_grid_home_step:
  sub sp, sp, #96
  stp x19, x20, [sp, #0]
  stp x21, x22, [sp, #16]
  stp x23, x24, [sp, #32]
  stp x25, x26, [sp, #48]
  stp x27, x28, [sp, #64]
  stp x29, x30, [sp, #80]
  ldr x1, [x0, #0]
  ldr x2, [x0, #8]
  ldr x21, [x0, #32]
  ldr x22, [x0, #40]
  cmp x21, x22
  b.hs L_home_done
  sub x22, x22, x21
  cmp x2, x22
  csel x2, x22, x2, hi
  cbz x2, L_home_done
  ldr x19, [x0, #16]
  ldr x26, [x0, #24]
  add x20, x26, x21, lsl #5
  ldr x23, [x0, #48]
  ldr x24, [x0, #56]
  ldr x25, [x0, #64]
  movz x28, #0x07fc, lsl #16
  lsr x29, x2, #5
  cbz x29, L_home_tail_chk
L_home_u32:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_0
  bl L_home_walk_fn
L_hu32_0:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_1
  bl L_home_walk_fn
L_hu32_1:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_2
  bl L_home_walk_fn
L_hu32_2:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_3
  bl L_home_walk_fn
L_hu32_3:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_4
  bl L_home_walk_fn
L_hu32_4:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_5
  bl L_home_walk_fn
L_hu32_5:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_6
  bl L_home_walk_fn
L_hu32_6:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_7
  bl L_home_walk_fn
L_hu32_7:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_8
  bl L_home_walk_fn
L_hu32_8:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_9
  bl L_home_walk_fn
L_hu32_9:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_10
  bl L_home_walk_fn
L_hu32_10:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_11
  bl L_home_walk_fn
L_hu32_11:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_12
  bl L_home_walk_fn
L_hu32_12:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_13
  bl L_home_walk_fn
L_hu32_13:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_14
  bl L_home_walk_fn
L_hu32_14:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_15
  bl L_home_walk_fn
L_hu32_15:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_16
  bl L_home_walk_fn
L_hu32_16:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_17
  bl L_home_walk_fn
L_hu32_17:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_18
  bl L_home_walk_fn
L_hu32_18:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_19
  bl L_home_walk_fn
L_hu32_19:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_20
  bl L_home_walk_fn
L_hu32_20:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_21
  bl L_home_walk_fn
L_hu32_21:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_22
  bl L_home_walk_fn
L_hu32_22:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_23
  bl L_home_walk_fn
L_hu32_23:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_24
  bl L_home_walk_fn
L_hu32_24:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_25
  bl L_home_walk_fn
L_hu32_25:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_26
  bl L_home_walk_fn
L_hu32_26:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_27
  bl L_home_walk_fn
L_hu32_27:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_28
  bl L_home_walk_fn
L_hu32_28:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_29
  bl L_home_walk_fn
L_hu32_29:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_30
  bl L_home_walk_fn
L_hu32_30:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_hu32_31
  bl L_home_walk_fn
L_hu32_31:
  subs x29, x29, #1
  b.ne L_home_u32
L_home_tail_chk:
  and x29, x2, #31
  cbz x29, L_home_store
L_home_tail:
  ldp x4, x5, [x1], #16
  ldp x6, x7, [x1], #16
  lsr x8, x7, #62
  bfi x8, x5, #2, #55
  ldr x9, [x19, x8, lsl #3]
  stp x9, x7, [x20], #16
  stp x6, x4, [x20], #16
  str x20, [x19, x8, lsl #3]
  cbz x9, L_htail_ok
  bl L_home_walk_fn
L_htail_ok:
  subs x29, x29, #1
  b.ne L_home_tail
L_home_store:
  sub x21, x20, x26
  lsr x21, x21, #5
  str x21, [x0, #32]
  str x24, [x0, #56]
L_home_done:
  ldp x29, x30, [sp, #80]
  ldp x27, x28, [sp, #64]
  ldp x25, x26, [sp, #48]
  ldp x23, x24, [sp, #32]
  ldp x21, x22, [sp, #16]
  ldp x19, x20, [sp, #0]
  add sp, sp, #96
  ret
L_home_walk_fn:
  lsr x13, x7, #30
  and x14, x4, x28
  movz x3, #64
L_home_walk:
  ldp x16, x17, [x9, #-32]
  eor x17, x13, x17, lsr #30
  cbnz x17, L_home_walk_cont
  ldp x11, x12, [x9, #-16]
  eor x11, x11, x6
  and x12, x12, x28
  eor x12, x12, x14
  orr x11, x11, x12
  cbz x11, L_home_walk_cont
  cmp x24, x25
  b.hs L_home_walk_cont
  add x12, x23, x24, lsl #4
  stp x20, x9, [x12, #0]
  add x24, x24, #1
L_home_walk_cont:
  subs x3, x3, #1
  csel x9, x16, xzr, ne
  cbnz x9, L_home_walk
  ret

grid_zero_heads:
_grid_zero_heads:
  lsr x2, x1, #8
  cbz x2, L_zh_tail_chk
L_zh_u256:
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  stp xzr, xzr, [x0], #16
  subs x2, x2, #1
  b.ne L_zh_u256
L_zh_tail_chk:
  and x2, x1, #255
  cbz x2, L_zh_done
L_zh_tail:
  str xzr, [x0], #8
  subs x2, x2, #1
  b.ne L_zh_tail
L_zh_done:
  ret

grid_peer_scan:
_grid_peer_scan:
  cbz x2, L_ps_done
L_ps_loop:
  ldr x6, [x1, x3, lsl #3]
  ldr x7, [x0, x3, lsl #3]
  cmp x6, x7
  csel x8, x6, x7, hi
  add x4, x4, x8
  add x3, x3, #1
  subs x2, x2, #1
  b.ne L_ps_loop
L_ps_done:
  mov x0, x4
  ret

grid_chunk_epilogue:
_grid_chunk_epilogue:
  cbz x8, L_ce_done
L_ce_loop:
  ldr x5, [x0]
  str x5, [x1]
  ldr x6, [x2]
  cmp x5, x6
  csel x5, x5, x6, hi
  str x5, [x3]
  ldr x6, [x0, #8]
  str x6, [x1, #8]
  add x4, x4, #1
  str xzr, [x0]
  add x7, x7, #1
  subs x8, x8, #1
  b.ne L_ce_loop
L_ce_done:
  mov x0, x4
  ret

