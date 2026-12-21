// rho_step.s — Ping-Pong Fused Double-PAIR_MUL hot step kernel for rho6-mem48-pair2
// (secp256k1-ecdlp, PEAK_BYTES <= 2^48 B, standard 48-bit flat scalar AArch64).
//
// Target features: -neon,-fp-armv8,-sve,-sve2,-sme,+lse,+rand,+ls64,+rcpc-immo,+cmpbr
//
// Memory layouts (identical in BOTH Slot A and Slot B, fwd and bwd; all ld64b/st64b
// targets including sp MUST be 64-byte aligned per ARMv8.7 FEAT_LS64):
//   BUF[i]      (64 B): (dx_i[0..3], Q_i[0..3])
//   WALK[i]     (64 B): (x_1[0..3], mptr, _, _, _)
//   M_TABLE[p]  (64 B): (y_2[0..3], x_2[0..3])
//   [sp + 0..63](64 B): CONSTS = (f0, f1, f2, f3, f4, mb0, mb1, mb2) (sp 64-B aligned!)
//   [sp + 64]    (8 B): p_buf_end
//   [sp + 72]    (8 B): aux_ctx (BETA, BETA2, T_DP, mb0..2, dp_hit_count, dp_queue[])
//   [sp + 80]    (8 B): saved caller LR (restored on return; x30 holds C0 in loop)
//
// Exact 2-slot closed 31-GPR zero-spill, zero-mov rotation:
//   Slot A entry: inv_acc = x20..x23, P_acc = x24..x27  -> exit: P_acc' = x0..x3,   inv_acc' = x4..x7
//   Slot B entry: P_acc   = x0..x3,   inv_acc = x4..x7  -> exit: inv_acc' = x20..x23, P_acc' = x24..x27
//   Always fixed: p_buf = x28, p_walk = x29, C0 = x30.

.text

// ----------------------------------------------------------------------------
// SHX_FAST (12 insns fast path): modular 2^64 shifts of (a0..a3) mod p.
// ----------------------------------------------------------------------------
.macro SHX_FAST a0, a1, a2, a3, lo1, r1_1, lo2, r2_1, lo3, r3_1, c0, slow_lbl
  mul   \lo1,  \a3,  \c0
  umulh \r1_1, \a3,  \c0
  adds  \r1_1, \a0,  \r1_1
  b.cs  \slow_lbl
  mul   \lo2,  \a2,  \c0
  umulh \r2_1, \a2,  \c0
  adds  \r2_1, \lo1, \r2_1
  b.cs  \slow_lbl
  mul   \lo3,  \a1,  \c0
  umulh \r3_1, \a1,  \c0
  adds  \r3_1, \lo2, \r3_1
  b.cs  \slow_lbl
.endm

// ----------------------------------------------------------------------------
// MUL_R_CORE (72 insns fast path): (a0..a3, SHX) * (b0..b3) -> (s0..s3).
// ----------------------------------------------------------------------------
.macro MUL_R_CORE a0, a1, a2, a3, lo1, r1_1, lo2, r2_1, lo3, r3_1, b0, b1, b2, b3, s0, s1, s2, s3, s4, t0, c0
  // Row 0 (12 insns)
  mul   \s0, \a0, \b0
  mul   \s1, \a1, \b0
  mul   \s2, \a2, \b0
  mul   \s3, \a3, \b0
  umulh \s4, \a3, \b0
  umulh \t0, \a0, \b0
  adds  \s1, \s1, \t0
  umulh \t0, \a1, \b0
  adcs  \s2, \s2, \t0
  umulh \t0, \a2, \b0
  adcs  \s3, \s3, \t0
  adc   \s4, \s4, xzr

  // Row 1 (18 insns); b0 dead -> t1/s5
  mul   \t0, \lo1,  \b1
  adds  \s0, \s0,   \t0
  mul   \t0, \r1_1, \b1
  adcs  \s1, \s1,   \t0
  mul   \t0, \a1,   \b1
  adcs  \s2, \s2,   \t0
  mul   \t0, \a2,   \b1
  adcs  \s3, \s3,   \t0
  umulh \t0, \a2,   \b1
  adc   \b0, \t0,   xzr
  umulh \t0, \lo1,  \b1
  adds  \s1, \s1,   \t0
  umulh \t0, \r1_1, \b1
  adcs  \s2, \s2,   \t0
  umulh \t0, \a1,   \b1
  adcs  \s3, \s3,   \t0
  adcs  \s4, \s4,   \b0
  adc   \b0, xzr,   xzr

  // Row 2 (18 insns); b1 dead -> t1
  mul   \t0, \lo2,  \b2
  adds  \s0, \s0,   \t0
  mul   \t0, \r2_1, \b2
  adcs  \s1, \s1,   \t0
  mul   \t0, \r1_1, \b2
  adcs  \s2, \s2,   \t0
  mul   \t0, \a1,   \b2
  adcs  \s3, \s3,   \t0
  umulh \t0, \a1,   \b2
  adc   \b1, \t0,   xzr
  umulh \t0, \lo2,  \b2
  adds  \s1, \s1,   \t0
  umulh \t0, \r2_1, \b2
  adcs  \s2, \s2,   \t0
  umulh \t0, \r1_1, \b2
  adcs  \s3, \s3,   \t0
  adcs  \s4, \s4,   \b1
  adc   \b0, \b0,   xzr

  // Row 3 (18 insns); b2 dead -> t1
  mul   \t0, \lo3,  \b3
  adds  \s0, \s0,   \t0
  mul   \t0, \r3_1, \b3
  adcs  \s1, \s1,   \t0
  mul   \t0, \r2_1, \b3
  adcs  \s2, \s2,   \t0
  mul   \t0, \r1_1, \b3
  adcs  \s3, \s3,   \t0
  umulh \t0, \r1_1, \b3
  adc   \b2, \t0,   xzr
  umulh \t0, \lo3,  \b3
  adds  \s1, \s1,   \t0
  umulh \t0, \r3_1, \b3
  adcs  \s2, \s2,   \t0
  umulh \t0, \r2_1, \b3
  adcs  \s3, \s3,   \t0
  adcs  \s4, \s4,   \b2
  adc   \b0, \b0,   xzr

  // Final fold (6 insns)
  mul   \t0, \s4, \c0
  adds  \s0, \s0, \t0
  umulh \t0, \s4, \c0
  madd  \t0, \b0, \c0, \t0
  adcs  \s1, \s1, \t0
  b.cs  .Lmr_fold_\@
.Lmr_ret_\@:
.subsection 1
.Lmr_fold_\@:
  adcs  \s2, \s2, xzr
  adcs  \s3, \s3, xzr
  b.cc  .Lmr_ret_\@
  adds  \s0, \s0, \c0
  adcs  \s1, \s1, xzr
  adcs  \s2, \s2, xzr
  adc   \s3, \s3, xzr
  b     .Lmr_ret_\@
.subsection 0
.endm

// ----------------------------------------------------------------------------
// SQR512_FOLD1 (60 insns = 43 sqr512 + 17 fold1): lam^2 -> (l0..l3, v3).
// ----------------------------------------------------------------------------
.macro SQR512_FOLD1 a0, a1, a2, a3, l0, l1, l2, l3, v3, s0, s1, s2, s3, s4, c0
  mul   \l1, \a0, \a1
  umulh \l2, \a0, \a1
  umulh \l3, \a0, \a2
  umulh \s0, \a0, \a3
  umulh \s1, \a1, \a3
  umulh \s2, \a2, \a3

  mul   \s3, \a0, \a2
  adds  \l2, \l2, \s3
  mul   \s3, \a0, \a3
  adcs  \l3, \l3, \s3
  mul   \s3, \a1, \a3
  adcs  \s0, \s0, \s3
  mul   \s3, \a2, \a3
  adcs  \s1, \s1, \s3
  adc   \s2, \s2, xzr

  mul   \s3, \a1, \a2
  adds  \l3, \l3, \s3
  umulh \s3, \a1, \a2
  adcs  \s0, \s0, \s3
  adcs  \s1, \s1, xzr
  adc   \s2, \s2, xzr

  adds  \l1, \l1, \l1
  adcs  \l2, \l2, \l2
  adcs  \l3, \l3, \l3
  adcs  \s0, \s0, \s0
  adcs  \s1, \s1, \s1
  adcs  \s2, \s2, \s2
  adc   \s3, xzr, xzr

  mul   \l0, \a0, \a0
  umulh \s4, \a0, \a0
  adds  \l1, \l1, \s4
  mul   \s4, \a1, \a1
  adcs  \l2, \l2, \s4
  umulh \s4, \a1, \a1
  adcs  \l3, \l3, \s4
  mul   \s4, \a2, \a2
  adcs  \s0, \s0, \s4
  umulh \s4, \a2, \a2
  adcs  \s1, \s1, \s4
  mul   \s4, \a3, \a3
  adcs  \s2, \s2, \s4
  umulh \s4, \a3, \a3
  adc   \s3, \s3, \s4

  umulh \v3, \s3, \c0
  mul   \s4, \s0, \c0
  adds  \l0, \l0, \s4
  mul   \s4, \s1, \c0
  adcs  \l1, \l1, \s4
  mul   \s4, \s2, \c0
  adcs  \l2, \l2, \s4
  mul   \s4, \s3, \c0
  adcs  \l3, \l3, \s4
  adc   \v3, \v3, xzr
  umulh \s4, \s0, \c0
  adds  \l1, \l1, \s4
  umulh \s4, \s1, \c0
  adcs  \l2, \l2, \s4
  umulh \s4, \s2, \c0
  adcs  \l3, \l3, \s4
  adc   \v3, \v3, xzr
.endm

// ----------------------------------------------------------------------------
// X3_SUB_FINAL (11 insns fast path): subtract x_2 and complete final fold.
// ----------------------------------------------------------------------------
.macro X3_SUB_FINAL l0, l1, l2, l3, v3, x2_0, x2_1, x2_2, x2_3, t0, t1, c0
  subs  \l0, \l0, \x2_0
  sbcs  \l1, \l1, \x2_1
  sbcs  \l2, \l2, \x2_2
  sbcs  \l3, \l3, \x2_3
  sbcs  \v3, \v3, xzr
  b.mi  .Lx3_neg_\@
  mul   \t0, \v3, \c0
  umulh \t1, \v3, \c0
  adds  \l0, \l0, \t0
  adcs  \l1, \l1, \t1
  b.cs  .Lx3_cry_\@
.Lx3_done_\@:
.subsection 1
.Lx3_neg_\@:
  add   \v3, \v3, #1
  subs  \l0, \l0, \c0
  sbcs  \l1, \l1, xzr
  sbcs  \l2, \l2, xzr
  sbcs  \l3, \l3, xzr
  sbcs  \v3, \v3, xzr
  b.mi  .Lx3_neg_\@
  b     .Lx3_done_\@
.Lx3_cry_\@:
  adcs  \l2, \l2, xzr
  adcs  \l3, \l3, xzr
  b.cc  .Lx3_done_\@
  adds  \l0, \l0, \c0
  adcs  \l1, \l1, xzr
  adcs  \l2, \l2, xzr
  adc   \l3, \l3, xzr
  b     .Lx3_done_\@
.subsection 0
.endm

// ----------------------------------------------------------------------------
// FE_SUB_BR (5 insns no-borrow, 7 insns borrow fast path).
// ----------------------------------------------------------------------------
.macro FE_SUB_BR d0, d1, d2, d3, a0, a1, a2, a3, b0, b1, b2, b3, c0
  subs  \d0, \a0, \b0
  sbcs  \d1, \a1, \b1
  sbcs  \d2, \a2, \b2
  sbcs  \d3, \a3, \b3
  b.hs  .Lfs_done_\@
  subs  \d0, \d0, \c0
  b.lo  .Lfs_rare_\@
.Lfs_done_\@:
.subsection 1
.Lfs_rare_\@:
  sbcs  \d1, \d1, xzr
  sbcs  \d2, \d2, xzr
  sbcs  \d3, \d3, xzr
  b.hs  .Lfs_done_\@
  subs  \d0, \d0, \c0
  sbcs  \d1, \d1, xzr
  sbcs  \d2, \d2, xzr
  sbc   \d3, \d3, xzr
  b     .Lfs_done_\@
.subsection 0
.endm

// ----------------------------------------------------------------------------
// Y3_FUSED_MUL (89 insns fast path): y_3* = y_2 + lam * t with in-place SHX.
// Requires (s0..s3), (a0..a3), (b0..b3), (y0..y3) pairwise disjoint; clobbers a, b, y!
// Uses y0 as s4 and y1 as t0 after Row 0 consumes y0..y3 (zero extra scratch regs!).
// ----------------------------------------------------------------------------
.macro Y3_FUSED_MUL a0, a1, a2, a3, y0, y1, y2, y3, b0, b1, b2, b3, s0, s1, s2, s3, c0
  // Row 0 with fused +y_2 (17 insns); y0..y3 dead after adcs s3 -> reuse y0=s4, y1=t0!
  mul   \s0, \a0, \b0
  adds  \s0, \y0, \s0
  mul   \s1, \a1, \b0
  adcs  \s1, \y1, \s1
  mul   \s2, \a2, \b0
  adcs  \s2, \y2, \s2
  mul   \s3, \a3, \b0
  adcs  \s3, \y3, \s3
  umulh \y0, \a3, \b0
  adc   \y0, \y0, xzr
  umulh \y1, \a0, \b0
  adds  \s1, \s1, \y1
  umulh \y1, \a1, \b0
  adcs  \s2, \s2, \y1
  umulh \y1, \a2, \b0
  adcs  \s3, \s3, \y1
  adc   \y0, \y0, xzr

  // In-place SHX1 (4 insns): (a0,a1,a2,a3) -> Row1=(lo1=a3, r1_1=a0, a1, a2)
  umulh \y1, \a3, \c0
  mul   \a3, \a3, \c0
  adds  \a0, \a0, \y1
  b.cs  .Lyshx1_\@
.Lyshx1_r_\@:

  // Row 1 (18 insns); b0 dead -> t1/s5
  mul   \y1, \a3, \b1
  adds  \s0, \s0, \y1
  mul   \y1, \a0, \b1
  adcs  \s1, \s1, \y1
  mul   \y1, \a1, \b1
  adcs  \s2, \s2, \y1
  mul   \y1, \a2, \b1
  adcs  \s3, \s3, \y1
  umulh \y1, \a2, \b1
  adc   \b0, \y1, xzr
  umulh \y1, \a3, \b1
  adds  \s1, \s1, \y1
  umulh \y1, \a0, \b1
  adcs  \s2, \s2, \y1
  umulh \y1, \a1, \b1
  adcs  \s3, \s3, \y1
  adcs  \y0, \y0, \b0
  adc   \b0, xzr, xzr

  // In-place SHX2 (4 insns): Row1=(a3,a0,a1,a2) -> Row2=(lo2=a2, r2_1=a3, a0, a1)
  umulh \y1, \a2, \c0
  mul   \a2, \a2, \c0
  adds  \a3, \a3, \y1
  b.cs  .Lyshx2_\@
.Lyshx2_r_\@:

  // Row 2 (18 insns); b1 dead -> t1
  mul   \y1, \a2, \b2
  adds  \s0, \s0, \y1
  mul   \y1, \a3, \b2
  adcs  \s1, \s1, \y1
  mul   \y1, \a0, \b2
  adcs  \s2, \s2, \y1
  mul   \y1, \a1, \b2
  adcs  \s3, \s3, \y1
  umulh \y1, \a1, \b2
  adc   \b1, \y1, xzr
  umulh \y1, \a2, \b2
  adds  \s1, \s1, \y1
  umulh \y1, \a3, \b2
  adcs  \s2, \s2, \y1
  umulh \y1, \a0, \b2
  adcs  \s3, \s3, \y1
  adcs  \y0, \y0, \b1
  adc   \b0, \b0, xzr

  // In-place SHX3 (4 insns): Row2=(a2,a3,a0,a1) -> Row3=(lo3=a1, r3_1=a2, a3, a0)
  umulh \y1, \a1, \c0
  mul   \a1, \a1, \c0
  adds  \a2, \a2, \y1
  b.cs  .Lyshx3_\@
.Lyshx3_r_\@:

  // Row 3 (18 insns); b2 dead -> t1
  mul   \y1, \a1, \b3
  adds  \s0, \s0, \y1
  mul   \y1, \a2, \b3
  adcs  \s1, \s1, \y1
  mul   \y1, \a3, \b3
  adcs  \s2, \s2, \y1
  mul   \y1, \a0, \b3
  adcs  \s3, \s3, \y1
  umulh \y1, \a0, \b3
  adc   \b2, \y1, xzr
  umulh \y1, \a1, \b3
  adds  \s1, \s1, \y1
  umulh \y1, \a2, \b3
  adcs  \s2, \s2, \y1
  umulh \y1, \a3, \b3
  adcs  \s3, \s3, \y1
  adcs  \y0, \y0, \b2
  adc   \b0, \b0, xzr

  // Final fold (6 insns)
  mul   \y1, \y0, \c0
  adds  \s0, \s0, \y1
  umulh \y1, \y0, \c0
  madd  \y1, \b0, \c0, \y1
  adcs  \s1, \s1, \y1
  b.cs  .Lyfold_\@
.Lyret_\@:
.subsection 1
.Lyshx1_\@:
  adds  \a1, \a1, #1
  adcs  \a2, \a2, xzr
  b.cc  .Lyshx1_r_\@
  adds  \a3, \a3, \c0
  adcs  \a0, \a0, xzr
  adcs  \a1, \a1, xzr
  adc   \a2, \a2, xzr
  b     .Lyshx1_r_\@
.Lyshx2_\@:
  adds  \a0, \a0, #1
  adcs  \a1, \a1, xzr
  b.cc  .Lyshx2_r_\@
  adds  \a2, \a2, \c0
  adcs  \a3, \a3, xzr
  adcs  \a0, \a0, xzr
  adc   \a1, \a1, xzr
  b     .Lyshx2_r_\@
.Lyshx3_\@:
  adds  \a3, \a3, #1
  adcs  \a0, \a0, xzr
  b.cc  .Lyshx3_r_\@
  adds  \a1, \a1, \c0
  adcs  \a2, \a2, xzr
  adcs  \a3, \a3, xzr
  adc   \a0, \a0, xzr
  b     .Lyshx3_r_\@
.Lyfold_\@:
  adcs  \s2, \s2, xzr
  adcs  \s3, \s3, xzr
  b.cc  .Lyret_\@
  adds  \s0, \s0, \c0
  adcs  \s1, \s1, xzr
  adcs  \s2, \s2, xzr
  adc   \s3, \s3, xzr
  b     .Lyret_\@
.subsection 0
.endm

// ----------------------------------------------------------------------------
// MUL_F64_DP (24 insns fast path): 11-insn MUL_F64 + 2-insn x_b2 + 5-insn min
// + 6-insn 4-way exact guard covering BOTH k-exactness and 100% of DP_tie!
// ----------------------------------------------------------------------------
.macro MUL_F64_DP x0, x1, x2, x3, f0, f1, f2, f3, f4, mb0, mb1, mb2, mptr, t0, t1, t2, slow_lbl
  umulh \t0, \x0, \f3
  madd  \t0, \x0, \f4, \t0
  umulh \t1, \x1, \f2
  madd  \t1, \x1, \f3, \t1
  add   \t0, \t0, \t1
  umulh \t1, \x2, \f1
  madd  \t1, \x2, \f2, \t1
  add   \t0, \t0, \t1
  umulh \t1, \x3, \f0
  madd  \t1, \x3, \f1, \t1
  add   \t0, \t0, \t1

  add   \t1, \x3, \t0
  neg   \t1, \t1

  subs  \f0,   \t0,  \x3
  csel  \f1,   \t0,  \x3,  lo
  csel  \mptr, \mb1, \mb0, lo
  subs  \f2,   \t1,  \f1
  csel  \mptr, \mb2, \mptr, lo

  // Exact 6-insn 4-way guard for e0 in [0,1], e1 in [0,6], e2 in [1,9]:
  //   d1 in [-7, 2] (<=> (d1+7) < 10), d2 < 17, xb2 < 9, xb1 >= 2^64-6 (<=> xb1+6 >= 2^64)
  // Guarantees: no wrap, exact k, AND E_(2) - E_(1) >= 2 (zero missed DP_tie!).
  add   \t2, \f0, #7
  cmp   \t2, #10
  ccmp  \f2, #17, #0, hs
  ccmp  \t1, #9,  #0, hs
  ccmn  \t0, #6,  #2, hs
  b.hs  \slow_lbl
.endm

// ============================================================================
// SLOT A (Even walk):
//   Entry: inv_acc = x20..x23, P_acc = x24..x27
//   Exit:  P_acc'  = x0..x3,   inv_acc' = x4..x7
// ============================================================================
.macro RHO_STEP_SLOT_A dir_op
  // 1. Load BUF[i] = (dx_i = x0..x3, Q_i = x4..x7)
  ld64b x0, [x28]

  // 2. PAIR_MUL #2: inv_acc (x20..x23) * (Q_i = x4..x7, dx_i = x0..x3)
  //    -> lam = x12..x15, inv_acc' = x4..x7
  SHX_FAST x20, x21, x22, x23, x8, x9, x10, x11, x16, x17, x30, .Lsa_pm2_slow_\@
  MUL_R_CORE x20, x21, x22, x23, x8, x9, x10, x11, x16, x17, x4, x5, x6, x7, x12, x13, x14, x15, x18, x19, x30
  MUL_R_CORE x20, x21, x22, x23, x8, x9, x10, x11, x16, x17, x0, x1, x2, x3, x4,  x5,  x6,  x7,  x18, x19, x30
.Lsa_pm2_done_\@:

  // 3. sqr512(lam = x12..x15) + fold1 -> (l0..l3 = x8..x11, v3 = x0)
  SQR512_FOLD1 x12, x13, x14, x15, x8, x9, x10, x11, x0, x16, x17, x18, x19, x20, x30

  // 4. Load WALK[i] = (x_1 = x16..x19, mptr = x20) & subtract x_1
  ld64b x16, [x29]
  subs  x8,  x8,  x16
  sbcs  x9,  x9,  x17
  sbcs  x10, x10, x18
  sbcs  x11, x11, x19
  sbc   x0,  x0,  xzr

  // 5. Load M_TABLE[mptr] = (y_2 = x16..x19, x_2 = x20..x23) & finish x_3 = x8..x11
  ld64b x16, [x20]
  X3_SUB_FINAL x8, x9, x10, x11, x0, x20, x21, x22, x23, x1, x2, x30

  // 6. t = x_3 (x8..x11) - x_2 (x20..x23) -> t = x20..x23
  FE_SUB_BR x20, x21, x22, x23, x8, x9, x10, x11, x20, x21, x22, x23, x30

  // 7. y_3* = y_2 (x16..x19) + lam (x12..x15) * t (x20..x23) -> y_3* = x0..x3
  Y3_FUSED_MUL x12, x13, x14, x15, x16, x17, x18, x19, x20, x21, x22, x23, x0, x1, x2, x3, x30

  // 8. Load CONSTS = (f0..f4 = x14..x18, mb0..mb2 = x19..x21), MUL_F64_DP -> mptr' = x12
  ld64b x14, [sp]
  MUL_F64_DP x8, x9, x10, x11, x14, x15, x16, x17, x18, x19, x20, x21, x12, x13, x22, x23, .Lsa_tie_slow_\@
.Lsa_tie_done_\@:

  // 9. Insert y_3*[29:0], store WALK[i] = (x_3=x8..x11, mptr'=x12), load M_TABLE[mptr']
  bfi   x12, x0, #8, #30
  st64b x8,  [x29]
  ld64b x14, [x12]              // y_2' = x14..x17, x_2' = x18..x21

  // 10. dx' = x_3 - x_2' -> x8..x11; dy' = y_3* - y_2' -> x0..x3
  FE_SUB_BR x8, x9, x10, x11, x8, x9, x10, x11, x18, x19, x20, x21, x30
  FE_SUB_BR x0, x1, x2,  x3,  x0, x1, x2,  x3,  x14, x15, x16, x17, x30

  // 11. PAIR_MUL #1: P_acc (x24..x27) * (dy'=x0..x3, dx'=x8..x11) -> Q'=x12..x15, st64b, P_acc'=x0..x3
  SHX_FAST x24, x25, x26, x27, x16, x17, x18, x19, x20, x21, x30, .Lsa_pm1_slow_\@
  MUL_R_CORE x24, x25, x26, x27, x16, x17, x18, x19, x20, x21, x0, x1, x2, x3, x12, x13, x14, x15, x22, x23, x30
  st64b x8, [x28]
  MUL_R_CORE x24, x25, x26, x27, x16, x17, x18, x19, x20, x21, x8, x9, x10, x11, x0, x1, x2, x3, x22, x23, x30
.Lsa_pm1_done_\@:

  // 12. Advance pointers
  \dir_op x28, x28, #64
  \dir_op x29, x29, #64

.subsection 1
.Lsa_pm2_slow_\@:
  sub sp, sp, #128
  stp x0,  x1,  [sp, #0]        // dx_i
  stp x2,  x3,  [sp, #16]
  stp x4,  x5,  [sp, #32]       // Q_i
  stp x6,  x7,  [sp, #48]
  stp x20, x21, [sp, #64]       // inv_acc
  stp x22, x23, [sp, #80]
  stp x28, x29, [sp, #96]
  stp x30, xzr, [sp, #112]
  // lam = inv_acc * Q_i (x4..x7 already holds Q_i)
  mov x0, x20; mov x1, x21; mov x2, x22; mov x3, x23
  bl  fe_mul_exact
  stp x0, x1, [sp, #32]         // save lam over dead Q_i
  stp x2, x3, [sp, #48]
  // inv_acc' = inv_acc * dx_i -> x4..x7
  ldp x0, x1, [sp, #64]
  ldp x2, x3, [sp, #80]
  ldp x4, x5, [sp, #0]
  ldp x6, x7, [sp, #16]
  bl  fe_mul_exact
  mov x4, x0; mov x5, x1; mov x6, x2; mov x7, x3
  ldp x12, x13, [sp, #32]       // restore lam -> x12..x15
  ldp x14, x15, [sp, #48]
  ldp x28, x29, [sp, #96]
  ldp x30, xzr, [sp, #112]
  add sp, sp, #128
  b   .Lsa_pm2_done_\@

.Lsa_tie_slow_\@:
  sub sp, sp, #128
  stp x0,  x1,  [sp, #0]
  stp x2,  x3,  [sp, #16]
  stp x4,  x5,  [sp, #32]
  stp x6,  x7,  [sp, #48]
  stp x8,  x9,  [sp, #64]
  stp x10, x11, [sp, #80]
  stp x28, x29, [sp, #96]
  stp x30, xzr, [sp, #112]
  mov x0, x8; mov x1, x9; mov x2, x10; mov x3, x11
  ldr x4, [sp, #200]            // [orig_sp + 72] = aux_ctx
  mov x5, x29                   // exact p_walk for DP walk identification
  bl  mul_f64_tie_dp_exact
  mov x12, x0
  ldp x0,  x1,  [sp, #0]
  ldp x2,  x3,  [sp, #16]
  ldp x4,  x5,  [sp, #32]
  ldp x6,  x7,  [sp, #48]
  ldp x8,  x9,  [sp, #64]
  ldp x10, x11, [sp, #80]
  ldp x28, x29, [sp, #96]
  ldp x30, xzr, [sp, #112]
  add sp, sp, #128
  b   .Lsa_tie_done_\@

.Lsa_pm1_slow_\@:
  sub sp, sp, #128
  stp x4,  x5,  [sp, #0]        // inv_acc'
  stp x6,  x7,  [sp, #16]
  stp x8,  x9,  [sp, #32]       // dx'
  stp x10, x11, [sp, #48]
  stp x24, x25, [sp, #64]       // P_acc
  stp x26, x27, [sp, #80]
  stp x28, x29, [sp, #96]
  stp x30, xzr, [sp, #112]
  mov x4, x0; mov x5, x1; mov x6, x2; mov x7, x3
  mov x0, x24; mov x1, x25; mov x2, x26; mov x3, x27
  bl  fe_mul_exact
  mov x12, x0; mov x13, x1; mov x14, x2; mov x15, x3
  ldp x8,  x9,  [sp, #32]
  ldp x10, x11, [sp, #48]
  ldr x28, [sp, #96]
  st64b x8, [x28]
  ldp x0, x1, [sp, #64]
  ldp x2, x3, [sp, #80]
  ldp x4, x5, [sp, #32]
  ldp x6, x7, [sp, #48]
  bl  fe_mul_exact
  ldp x4,  x5,  [sp, #0]
  ldp x6,  x7,  [sp, #16]
  ldp x28, x29, [sp, #96]
  ldp x30, xzr, [sp, #112]
  add sp, sp, #128
  b   .Lsa_pm1_done_\@
.subsection 0
.endm

// ============================================================================
// SLOT B (Odd walk):
//   Entry: P_acc   = x0..x3,   inv_acc  = x4..x7
//   Exit:  inv_acc' = x20..x23, P_acc'  = x24..x27
// ============================================================================
.macro RHO_STEP_SLOT_B dir_op
  // 1. Load BUF[i] = (dx_i = x8..x11, Q_i = x12..x15)
  ld64b x8, [x28]

  // 2. PAIR_MUL #2: inv_acc (x4..x7) * (dx_i = x8..x11, Q_i = x12..x15)
  //    -> inv_acc' = x20..x23, lam = x8..x11
  SHX_FAST x4, x5, x6, x7, x16, x17, x18, x19, x24, x25, x30, .Lsb_pm2_slow_\@
  MUL_R_CORE x4, x5, x6, x7, x16, x17, x18, x19, x24, x25, x8,  x9,  x10, x11, x20, x21, x22, x23, x26, x27, x30
  MUL_R_CORE x4, x5, x6, x7, x16, x17, x18, x19, x24, x25, x12, x13, x14, x15, x8,  x9,  x10, x11, x26, x27, x30
.Lsb_pm2_done_\@:

  // 3. sqr512(lam = x8..x11) + fold1 -> (l0..l3 = x4..x7, v3 = x24)
  SQR512_FOLD1 x8, x9, x10, x11, x4, x5, x6, x7, x24, x12, x13, x14, x15, x16, x30

  // 4. Load WALK[i] = (x_1 = x12..x15, mptr = x16) & subtract x_1
  ld64b x12, [x29]
  subs  x4,  x4,  x12
  sbcs  x5,  x5,  x13
  sbcs  x6,  x6,  x14
  sbcs  x7,  x7,  x15
  sbc   x24, x24, xzr

  // 5. Load M_TABLE[mptr] = (y_2 = x12..x15, x_2 = x16..x19) & finish x_3 = x4..x7
  ld64b x12, [x16]
  X3_SUB_FINAL x4, x5, x6, x7, x24, x16, x17, x18, x19, x25, x26, x30

  // 6. t = x_3 (x4..x7) - x_2 (x16..x19) -> t = x16..x19
  FE_SUB_BR x16, x17, x18, x19, x4, x5, x6, x7, x16, x17, x18, x19, x30

  // 7. y_3* = y_2 (x12..x15) + lam (x8..x11) * t (x16..x19) -> y_3* = x24..x27
  Y3_FUSED_MUL x8, x9, x10, x11, x12, x13, x14, x15, x16, x17, x18, x19, x24, x25, x26, x27, x30

  // 8. Load CONSTS = (f0..f4 = x10..x14, mb0..mb2 = x15..x17), MUL_F64_DP -> mptr' = x8
  ld64b x10, [sp]
  MUL_F64_DP x4, x5, x6, x7, x10, x11, x12, x13, x14, x15, x16, x17, x8, x9, x18, x19, .Lsb_tie_slow_\@
.Lsb_tie_done_\@:

  // 9. Insert y_3*[29:0], store WALK[i] = (x_3=x4..x7, mptr'=x8), load M_TABLE[mptr']
  bfi   x8,  x24, #8, #30
  st64b x4,  [x29]
  ld64b x10, [x8]               // y_2' = x10..x13, x_2' = x14..x17

  // 10. dx' = x_3 - x_2' -> x4..x7; dy' = y_3* - y_2' -> x24..x27
  FE_SUB_BR x4,  x5,  x6,  x7,  x4,  x5,  x6,  x7,  x14, x15, x16, x17, x30
  FE_SUB_BR x24, x25, x26, x27, x24, x25, x26, x27, x10, x11, x12, x13, x30

  // 11. PAIR_MUL #1: P_acc (x0..x3) * (dy'=x24..x27, dx'=x4..x7) -> Q'=x8..x11, st64b, P_acc'=x24..x27
  SHX_FAST x0, x1, x2, x3, x12, x13, x14, x15, x16, x17, x30, .Lsb_pm1_slow_\@
  MUL_R_CORE x0, x1, x2, x3, x12, x13, x14, x15, x16, x17, x24, x25, x26, x27, x8,  x9,  x10, x11, x18, x19, x30
  st64b x4, [x28]
  MUL_R_CORE x0, x1, x2, x3, x12, x13, x14, x15, x16, x17, x4,  x5,  x6,  x7,  x24, x25, x26, x27, x18, x19, x30
.Lsb_pm1_done_\@:

  // 12. Advance pointers
  \dir_op x28, x28, #64
  \dir_op x29, x29, #64

.subsection 1
.Lsb_pm2_slow_\@:
  sub sp, sp, #128
  stp x0,  x1,  [sp, #0]        // P_acc
  stp x2,  x3,  [sp, #16]
  stp x4,  x5,  [sp, #32]       // inv_acc
  stp x6,  x7,  [sp, #48]
  stp x12, x13, [sp, #64]       // Q_i
  stp x14, x15, [sp, #80]
  stp x28, x29, [sp, #96]
  stp x30, xzr, [sp, #112]
  // inv_acc' = inv_acc * dx_i (x8..x11)
  mov x0, x4; mov x1, x5; mov x2, x6; mov x3, x7
  mov x4, x8; mov x5, x9; mov x6, x10; mov x7, x11
  bl  fe_mul_exact
  mov x20, x0; mov x21, x1; mov x22, x2; mov x23, x3
  // lam = inv_acc * Q_i
  ldp x0, x1, [sp, #32]
  ldp x2, x3, [sp, #48]
  ldp x4, x5, [sp, #64]
  ldp x6, x7, [sp, #80]
  bl  fe_mul_exact
  mov x8, x0; mov x9, x1; mov x10, x2; mov x11, x3
  ldp x0,  x1,  [sp, #0]
  ldp x2,  x3,  [sp, #16]
  ldp x28, x29, [sp, #96]
  ldp x30, xzr, [sp, #112]
  add sp, sp, #128
  b   .Lsb_pm2_done_\@

.Lsb_tie_slow_\@:
  sub sp, sp, #128
  stp x0,  x1,  [sp, #0]        // P_acc
  stp x2,  x3,  [sp, #16]
  stp x4,  x5,  [sp, #32]       // x_3
  stp x6,  x7,  [sp, #48]
  stp x24, x25, [sp, #64]       // y_3*
  stp x26, x27, [sp, #80]
  stp x28, x29, [sp, #96]
  stp x30, xzr, [sp, #112]
  mov x0, x4; mov x1, x5; mov x2, x6; mov x3, x7
  ldr x4, [sp, #200]            // [orig_sp + 72] = aux_ctx
  mov x5, x29                   // exact p_walk for DP walk identification
  bl  mul_f64_tie_dp_exact
  mov x8, x0
  ldp x0,  x1,  [sp, #0]
  ldp x2,  x3,  [sp, #16]
  ldp x4,  x5,  [sp, #32]
  ldp x6,  x7,  [sp, #48]
  ldp x24, x25, [sp, #64]
  ldp x26, x27, [sp, #80]
  ldp x28, x29, [sp, #96]
  ldp x30, xzr, [sp, #112]
  add sp, sp, #128
  b   .Lsb_tie_done_\@

.Lsb_pm1_slow_\@:
  sub sp, sp, #128
  stp x0,  x1,  [sp, #0]        // P_acc
  stp x2,  x3,  [sp, #16]
  stp x4,  x5,  [sp, #32]       // dx'
  stp x6,  x7,  [sp, #48]
  stp x20, x21, [sp, #64]       // inv_acc'
  stp x22, x23, [sp, #80]
  stp x28, x29, [sp, #96]
  stp x30, xzr, [sp, #112]
  // Q' = P_acc * dy' (x24..x27)
  mov x4, x24; mov x5, x25; mov x6, x26; mov x7, x27
  bl  fe_mul_exact
  mov x8, x0; mov x9, x1; mov x10, x2; mov x11, x3
  ldp x4, x5, [sp, #32]
  ldp x6, x7, [sp, #48]
  ldr x28, [sp, #96]
  st64b x4, [x28]
  // P_acc' = P_acc * dx'
  ldp x0, x1, [sp, #0]
  ldp x2, x3, [sp, #16]
  ldp x4, x5, [sp, #32]
  ldp x6, x7, [sp, #48]
  bl  fe_mul_exact
  mov x24, x0; mov x25, x1; mov x26, x2; mov x27, x3
  ldp x20, x21, [sp, #64]
  ldp x22, x23, [sp, #80]
  ldp x28, x29, [sp, #96]
  ldp x30, xzr, [sp, #112]
  add sp, sp, #128
  b   .Lsb_pm1_done_\@
.subsection 0
.endm

// ============================================================================
// Exported kernels:
//   rho_step_fwd_2 / rho_step_bwd_2     : 2-walk pair loop (for small-batch E2E tests)
//   rho_step_fwd_128 / rho_step_bwd_128 : 128-walk (64-pair) unrolled production loop!
// ============================================================================
.global rho_step_fwd_2
rho_step_fwd_2:
  str  x30, [sp, #80]
  movz x30, #0x03D1
  movk x30, #0x0001, lsl #32
.Lfwd2_loop:
  RHO_STEP_SLOT_A add
  RHO_STEP_SLOT_B add
  ldr  x0, [sp, #64]
  cmp  x28, x0
  b.ne .Lfwd2_loop
  ldr  x30, [sp, #80]
  ret

.global rho_step_bwd_2
rho_step_bwd_2:
  str  x30, [sp, #80]
  movz x30, #0x03D1
  movk x30, #0x0001, lsl #32
.Lbwd2_loop:
  RHO_STEP_SLOT_A sub
  RHO_STEP_SLOT_B sub
  ldr  x0, [sp, #64]
  cmp  x28, x0
  b.ne .Lbwd2_loop
  ldr  x30, [sp, #80]
  ret

.global rho_step_fwd_128
rho_step_fwd_128:
  str  x30, [sp, #80]
  movz x30, #0x03D1
  movk x30, #0x0001, lsl #32
.Lfwd128_loop:
  .rept 64
  RHO_STEP_SLOT_A add
  RHO_STEP_SLOT_B add
  .endr
  ldr  x0, [sp, #64]
  cmp  x28, x0
  b.ne .Lfwd128_loop
  ldr  x30, [sp, #80]
  ret

.global rho_step_bwd_128
rho_step_bwd_128:
  str  x30, [sp, #80]
  movz x30, #0x03D1
  movk x30, #0x0001, lsl #32
.Lbwd128_loop:
  .rept 64
  RHO_STEP_SLOT_A sub
  RHO_STEP_SLOT_B sub
  .endr
  ldr  x0, [sp, #64]
  cmp  x28, x0
  b.ne .Lbwd128_loop
  ldr  x30, [sp, #80]
  ret
