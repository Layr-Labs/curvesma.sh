// fe_aux.s — Exact cold-path arithmetic helpers, Fermat batch inversion (fe_inv_secp),
// exact MUL_F64 tie/DP_tie handler, and strided checkpoint comparison (cp_check_batch)
// for rho6-mem48-pair2 (secp256k1-ecdlp, PEAK_BYTES <= 2^48 B).
//
// Target features: -neon,-fp-armv8,-sve,-sve2,-sme,+lse,+rand,+ls64,+rcpc-immo,+cmpbr
// p = 2^256 - C0, C0 = 2^32 + 977 = 0x1000003D1.

.text

// ============================================================================
// fe_mul_exact: (x0..x3) = (x0..x3) * (x4..x7) mod p, canonically in [0, p-1].
// Clobbers: x0..x18. Preserves: x19..x30, sp.
// ============================================================================
.global fe_mul_exact
fe_mul_exact:
  movz x18, #0x03D1
  movk x18, #0x0001, lsl #32

  // Row 0: (x0..x3) * x4 -> (x8..x12)
  mul   x8,  x0, x4
  mul   x9,  x1, x4
  mul   x10, x2, x4
  mul   x11, x3, x4
  umulh x12, x3, x4
  umulh x16, x0, x4
  adds  x9,  x9,  x16
  umulh x16, x1, x4
  adcs  x10, x10, x16
  umulh x16, x2, x4
  adcs  x11, x11, x16
  adc   x12, x12, xzr

  // Row 1: += (x0..x3) * x5 * 2^64 -> (x9..x13)
  mul   x16, x0, x5
  adds  x9,  x9,  x16
  mul   x16, x1, x5
  adcs  x10, x10, x16
  mul   x16, x2, x5
  adcs  x11, x11, x16
  mul   x16, x3, x5
  adcs  x12, x12, x16
  adc   x13, xzr, xzr
  umulh x16, x0, x5
  adds  x10, x10, x16
  umulh x16, x1, x5
  adcs  x11, x11, x16
  umulh x16, x2, x5
  adcs  x12, x12, x16
  umulh x16, x3, x5
  adc   x13, x13, x16

  // Row 2: += (x0..x3) * x6 * 2^128 -> (x10..x14)
  mul   x16, x0, x6
  adds  x10, x10, x16
  mul   x16, x1, x6
  adcs  x11, x11, x16
  mul   x16, x2, x6
  adcs  x12, x12, x16
  mul   x16, x3, x6
  adcs  x13, x13, x16
  adc   x14, xzr, xzr
  umulh x16, x0, x6
  adds  x11, x11, x16
  umulh x16, x1, x6
  adcs  x12, x12, x16
  umulh x16, x2, x6
  adcs  x13, x13, x16
  umulh x16, x3, x6
  adc   x14, x14, x16

  // Row 3: += (x0..x3) * x7 * 2^192 -> (x11..x15)
  mul   x16, x0, x7
  adds  x11, x11, x16
  mul   x16, x1, x7
  adcs  x12, x12, x16
  mul   x16, x2, x7
  adcs  x13, x13, x16
  mul   x16, x3, x7
  adcs  x14, x14, x16
  adc   x15, xzr, xzr
  umulh x16, x0, x7
  adds  x12, x12, x16
  umulh x16, x1, x7
  adcs  x13, x13, x16
  umulh x16, x2, x7
  adcs  x14, x14, x16
  umulh x16, x3, x7
  adc   x15, x15, x16

  // Fold1: (x12..x15) * C0 + (x8..x11)
  mul   x0,  x12, x18
  adds  x8,  x8,  x0
  mul   x0,  x13, x18
  adcs  x9,  x9,  x0
  mul   x0,  x14, x18
  adcs  x10, x10, x0
  mul   x0,  x15, x18
  adcs  x11, x11, x0
  adc   x17, xzr, xzr

  umulh x0,  x12, x18
  adds  x9,  x9,  x0
  umulh x0,  x13, x18
  adcs  x10, x10, x0
  umulh x0,  x14, x18
  adcs  x11, x11, x0
  umulh x0,  x15, x18
  adc   x17, x17, x0

  // Fold2: x17 * C0 -> (lo, hi)
  mul   x0,  x17, x18
  umulh x1,  x17, x18
  adds  x8,  x8,  x0
  adcs  x9,  x9,  x1
  adcs  x10, x10, xzr
  adcs  x11, x11, xzr
  adc   x17, xzr, xzr

  // Fold3: at most x17 = 1
  mul   x0,  x17, x18
  adds  x0,  x8,  x0
  adcs  x1,  x9,  xzr
  adcs  x2,  x10, xzr
  adc   x3,  x11, xzr

  // Canonical reduction mod p: if (x0..x3) >= p, subtract p (+C0 mod 2^256)
  adds  x8,  x0,  x18
  adcs  x9,  x1,  xzr
  adcs  x10, x2,  xzr
  adcs  x11, x3,  xzr
  csel  x0,  x8,  x0, cs
  csel  x1,  x9,  x1, cs
  csel  x2,  x10, x2, cs
  csel  x3,  x11, x3, cs
  ret

// ============================================================================
// fe_sqr_exact: (x0..x3) = (x0..x3)^2 mod p, canonically in [0, p-1].
// Clobbers: x0..x18. Preserves: x19..x30, sp.
// ============================================================================
.global fe_sqr_exact
fe_sqr_exact:
  mov   x4, x0
  mov   x5, x1
  mov   x6, x2
  mov   x7, x3
  b     fe_mul_exact

// ============================================================================
// fe_inv_secp: Minimal 255S + 15M exact Fermat inversion for p - 2 = 2^256 - 2^32 - 979.
// Input:  (x0..x3) in [0, 2^256-1]. Output: (x0..x3) = a^(p-2) mod p in [0, p-1].
// Preserves: x19..x30, sp.
// ============================================================================
.macro FE_STORE_SP off_lo, off_hi
  stp x0, x1, [sp, #\off_lo]
  stp x2, x3, [sp, #\off_hi]
.endm

.macro FE_LOAD_B_SP off_lo, off_hi
  ldp x4, x5, [sp, #\off_lo]
  ldp x6, x7, [sp, #\off_hi]
.endm

.macro FE_SQR_N n
  .rept \n
  bl fe_sqr_exact
  .endr
.endm

.global fe_inv_secp
fe_inv_secp:
  sub sp, sp, #256
  stp x29, x30, [sp, #224]
  // [sp+0]:x1, [sp+32]:x2, [sp+64]:x3, [sp+96]:x11, [sp+128]:x22, [sp+160]:x44, [sp+192]:x88
  FE_STORE_SP 0, 16
  bl fe_sqr_exact
  FE_LOAD_B_SP 0, 16
  bl fe_mul_exact               // x2 (1S+1M)
  FE_STORE_SP 32, 48

  bl fe_sqr_exact
  FE_LOAD_B_SP 0, 16
  bl fe_mul_exact               // x3 (1S+1M)
  FE_STORE_SP 64, 80

  FE_SQR_N 3
  FE_LOAD_B_SP 64, 80
  bl fe_mul_exact               // x6 (3S+1M)

  FE_SQR_N 3
  FE_LOAD_B_SP 64, 80
  bl fe_mul_exact               // x9 (3S+1M)

  FE_SQR_N 2
  FE_LOAD_B_SP 32, 48
  bl fe_mul_exact               // x11 (2S+1M)
  FE_STORE_SP 96, 112

  FE_SQR_N 11
  FE_LOAD_B_SP 96, 112
  bl fe_mul_exact               // x22 (11S+1M)
  FE_STORE_SP 128, 144

  FE_SQR_N 22
  FE_LOAD_B_SP 128, 144
  bl fe_mul_exact               // x44 (22S+1M)
  FE_STORE_SP 160, 176

  FE_SQR_N 44
  FE_LOAD_B_SP 160, 176
  bl fe_mul_exact               // x88 (44S+1M)
  FE_STORE_SP 192, 208

  FE_SQR_N 88
  FE_LOAD_B_SP 192, 208
  bl fe_mul_exact               // x176 (88S+1M)

  FE_SQR_N 44
  FE_LOAD_B_SP 160, 176
  bl fe_mul_exact               // x220 (44S+1M)

  FE_SQR_N 3
  FE_LOAD_B_SP 64, 80
  bl fe_mul_exact               // x223 (3S+1M)

  FE_SQR_N 23
  FE_LOAD_B_SP 128, 144
  bl fe_mul_exact               // <<23 + x22 (23S+1M)

  FE_SQR_N 5
  FE_LOAD_B_SP 0, 16
  bl fe_mul_exact               // <<5 + x1 (5S+1M)

  FE_SQR_N 3
  FE_LOAD_B_SP 32, 48
  bl fe_mul_exact               // <<3 + x2 (3S+1M)

  FE_SQR_N 2
  FE_LOAD_B_SP 0, 16
  bl fe_mul_exact               // <<2 + x1 (2S+1M)

  ldp x29, x30, [sp, #224]
  add sp, sp, #256
  ret

// ============================================================================
// mul_f64_tie_dp_exact: Exact cold fallback for MUL_F64 4-way guard & DP_tie.
// Inputs:
//   x0..x3 = x_3 (raw 256-bit)
//   x4     = aux_ctx:
//              [+  0.. 31]: BETA
//              [+ 32.. 63]: BETA2
//              [+ 64.. 95]: T_DP
//              [+ 96..119]: mb0, mb1, mb2
//              [+120]:      dp_hit_count (uint64)
//              [+128..]:    DP hit queue (48 B per entry: canonical x_(1)[0..3], p_walk, 0)
//   x5     = p_walk (exact pointer to WALK[i] for walk identification & chain restart)
// Output:
//   x0     = exact mptr_base = mb_{k_exact}
// Preserves: x19..x30, sp.
// ============================================================================
.global mul_f64_tie_dp_exact
mul_f64_tie_dp_exact:
  sub sp, sp, #192
  stp x19, x20, [sp, #128]
  stp x21, x22, [sp, #144]
  stp x23, x24, [sp, #160]
  stp x29, x30, [sp, #176]

  mov x19, x4
  mov x21, x5                   // save p_walk across fe_mul_exact calls!

  // Canonical reduce x_3 mod p
  movz x18, #0x03D1
  movk x18, #0x0001, lsl #32
  adds x8,  x0, x18
  adcs x9,  x1, xzr
  adcs x10, x2, xzr
  adcs x11, x3, xzr
  csel x0,  x8,  x0, cs
  csel x1,  x9,  x1, cs
  csel x2,  x10, x2, cs
  csel x3,  x11, x3, cs

  stp x0, x1, [sp, #0]
  stp x2, x3, [sp, #16]

  // x1 = (BETA * x0) mod p
  ldp x4, x5, [x19, #0]
  ldp x6, x7, [x19, #16]
  bl  fe_mul_exact
  stp x0, x1, [sp, #32]
  stp x2, x3, [sp, #48]

  // x2 = (BETA2 * x0) mod p
  ldp x0, x1, [sp, #0]
  ldp x2, x3, [sp, #16]
  ldp x4, x5, [x19, #32]
  ldp x6, x7, [x19, #48]
  bl  fe_mul_exact
  stp x0, x1, [sp, #64]
  stp x2, x3, [sp, #80]

  // Compare B vs A
  ldp x0, x1, [sp, #0]
  ldp x2, x3, [sp, #16]
  ldp x4, x5, [sp, #32]
  ldp x6, x7, [sp, #48]
  subs xzr, x4, x0
  sbcs xzr, x5, x1
  sbcs xzr, x6, x2
  sbcs xzr, x7, x3
  cset x20, lo
  csel x8,  x4, x0, lo
  csel x9,  x5, x1, lo
  csel x10, x6, x2, lo
  csel x11, x7, x3, lo
  csel x12, x0, x4, lo
  csel x13, x1, x5, lo
  csel x14, x2, x6, lo
  csel x15, x3, x7, lo

  // Compare C vs min(A,B)
  ldp x0, x1, [sp, #64]
  ldp x2, x3, [sp, #80]
  subs xzr, x0, x8
  sbcs xzr, x1, x9
  sbcs xzr, x2, x10
  sbcs xzr, x3, x11
  b.hs .Ltie_c_ge_m
  mov  x20, #2
  subs x4, x8,  x0
  sbcs x5, x9,  x1
  sbcs x6, x10, x2
  sbc  x7, x11, x3
  mov  x8, x0
  mov  x9, x1
  mov  x10, x2
  mov  x11, x3
  b    .Ltie_check_dp

.Ltie_c_ge_m:
  subs xzr, x0, x12
  sbcs xzr, x1, x13
  sbcs xzr, x2, x14
  sbcs xzr, x3, x15
  csel x12, x0, x12, lo
  csel x13, x1, x13, lo
  csel x14, x2, x14, lo
  csel x15, x3, x15, lo
  subs x4, x12, x8
  sbcs x5, x13, x9
  sbcs x6, x14, x10
  sbc  x7, x15, x11

.Ltie_check_dp:
  ldp  x0, x1, [x19, #64]
  ldp  x2, x3, [x19, #80]
  subs xzr, x4, x0
  sbcs xzr, x5, x1
  sbcs xzr, x6, x2
  sbcs xzr, x7, x3
  b.hs .Ltie_no_dp
  // Append 48-byte record (x_(1)[0..3], p_walk, 0) at [aux_ctx + 128 + 48 * idx]
  ldr  x0, [x19, #120]
  mov  x1, #48
  mul  x2, x0, x1
  add  x2, x19, x2
  add  x2, x2, #128
  stp  x8,  x9,  [x2, #0]
  stp  x10, x11, [x2, #16]
  stp  x21, xzr, [x2, #32]
  add  x0, x0, #1
  str  x0, [x19, #120]

.Ltie_no_dp:
  ldr  x0, [x19, #96]
  ldr  x1, [x19, #104]
  ldr  x2, [x19, #112]
  cmp  x20, #1
  csel x0, x1, x0, eq
  cmp  x20, #2
  csel x0, x2, x0, eq

  ldp x19, x20, [sp, #128]
  ldp x21, x22, [sp, #144]
  ldp x23, x24, [sp, #160]
  ldp x29, x30, [sp, #176]
  add sp, sp, #192
  ret

// ============================================================================
// cp_check_batch: Strided checkpoint sweep (every S_cp = 5040 rounds).
// Inputs: x0=p_walk (64B stride), x1=p_cp (16B stride), x2=B, x3=upd_brent, x4=p_hit_buf
// Output: x0 = hit count
// ============================================================================
.global cp_check_batch
cp_check_batch:
  mov  x5, #0
  mov  x6, #0
  cbz  x2, .Lcp_done
.Lcp_loop:
  ldr  x7, [x0]
  ldp  x8, x9, [x1]
  str  x7, [x1]
  cbeq x7, x8, .Lcp_hit
  cbeq x7, x9, .Lcp_hit
.Lcp_after_hit:
  cbz  x3, .Lcp_next
  str  x7, [x1, #8]
.Lcp_next:
  add  x0, x0, #64
  add  x1, x1, #16
  add  x5, x5, #1
  cbne x5, x2, .Lcp_loop
.Lcp_done:
  mov  x0, x6
  ret

.Lcp_hit:
  str  x5, [x4]
  add  x4, x4, #8
  add  x6, x6, #1
  b    .Lcp_after_hit
