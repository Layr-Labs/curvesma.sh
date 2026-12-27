// Scalar ARMv8.7-A (+ls64+lse+rng) NIST P-256 Montgomery arithmetic (62-insn
// mul4, 42-insn zero-tmp sqr4, 26-insn extr-fused MontRed), 255S+12M Fermat
// inversion, Phase-2A dual-sign 6-independent-pair-chain 32x-unrolled backward
// batch inversion (bwd_inv_pair_y32_{pos,neg}_p256 + swapped variants, reading
// x_Y directly from 384-B Y_CTX Line 0 and writing inv_p = pref_p >> 1 so x30
// holds P3 live across all 6 cold branches), 64x-unrolled prep_y_step_p256,
// Phase-2B-QR 128x-unrolled zero-conflict QR-fold 5-window LDEC for the 6 even
// leaves X_0,X_2,...,X_10 (ldec_qr_x_outer_{pos,neg}_p256, 168-hot/173-WC via
// u_0 in x19,x28..x30 + constant x27 w4_mask bic, 1-insn ld64b x6 c2_w0 init,
// carry-captured TP_448), and Phase-2B-T6 128x-unrolled D=11 Quotient-Packed
// Toom-6 (uniform radix B=2^43, limbs (42,43,43,43,43,42), 11 power-of-2 points
// {0,inf,+-1,+-2,+-1/2,+-4,+1/4}, Line-4 ld64b R_sum fold) for the 6 odd leaves
// X_1,X_3,...,X_11 (ldec_t6_x_outer_p256).
// Zero x18 (explicit or implicit in ld64b/st64b), zero SIMD/NEON/SVE,
// universal 64B-aligned stack frames globally.
// Constants: x20=P1=0x00000000ffffffff, x21=P3=0xffffffff00000001
//   (inside bwd_inv_pair_y32_*: x28=P1, x29=yf_l0_ptr, x30=P3).

.text
.p2align 4

// 62-insn 4x4 schoolbook: (a0..a3) * (b0..b3) -> (x8..x15), scratch x16 only,
// preserves a0..a3, b0..b3, and x17 (all inputs disjoint from x8..x16).
.macro m_mul4 a0, a1, a2, a3, b0, b1, b2, b3
    mul   x8,  \a0, \b0
    mul   x9,  \a1, \b0
    mul   x10, \a2, \b0
    mul   x11, \a3, \b0
    umulh x12, \a3, \b0
    mul   x16, \a0, \b1
    adds  x9,  x9,  x16
    mul   x16, \a1, \b1
    adcs  x10, x10, x16
    mul   x16, \a2, \b1
    adcs  x11, x11, x16
    mul   x16, \a3, \b1
    adcs  x12, x12, x16
    umulh x13, \a3, \b1
    adc   x13, x13, xzr
    umulh x16, \a0, \b1
    adds  x10, x10, x16
    umulh x16, \a1, \b1
    adcs  x11, x11, x16
    umulh x16, \a2, \b1
    adcs  x12, x12, x16
    adc   x13, x13, xzr
    mul   x16, \a0, \b2
    adds  x10, x10, x16
    mul   x16, \a1, \b2
    adcs  x11, x11, x16
    mul   x16, \a2, \b2
    adcs  x12, x12, x16
    mul   x16, \a3, \b2
    adcs  x13, x13, x16
    umulh x14, \a3, \b2
    adc   x14, x14, xzr
    umulh x16, \a0, \b2
    adds  x11, x11, x16
    umulh x16, \a1, \b2
    adcs  x12, x12, x16
    umulh x16, \a2, \b2
    adcs  x13, x13, x16
    adc   x14, x14, xzr
    mul   x16, \a0, \b3
    adds  x11, x11, x16
    mul   x16, \a1, \b3
    adcs  x12, x12, x16
    mul   x16, \a2, \b3
    adcs  x13, x13, x16
    mul   x16, \a3, \b3
    adcs  x14, x14, x16
    umulh x15, \a3, \b3
    adc   x15, x15, xzr
    umulh x16, \a0, \b0
    adds  x9,  x9,  x16
    umulh x16, \a1, \b0
    adcs  x10, x10, x16
    umulh x16, \a2, \b0
    adcs  x11, x11, x16
    umulh x16, \a0, \b3
    adcs  x12, x12, x16
    umulh x16, \a1, \b3
    adcs  x13, x13, x16
    umulh x16, \a2, \b3
    adcs  x14, x14, x16
    adc   x15, x15, xzr
.endm

// 42-insn zero-tmp 4x4 schoolbook squaring: (a0..a3)^2 -> (x8..x15),
// scratch x4..x7,x16,x17 only (reuses x4 after adds x9,x9,x4; preserves a0..a3
// whenever a0..a3 are disjoint from x4..x17).
.macro m_sqr4_body a0, a1, a2, a3
    mul   x9,  \a0, \a1
    umulh x10, \a0, \a1
    mul   x11, \a0, \a3
    umulh x12, \a0, \a3
    mul   x13, \a2, \a3
    umulh x14, \a2, \a3
    mul   x4,  \a0, \a2
    umulh x5,  \a0, \a2
    mul   x6,  \a1, \a3
    umulh x7,  \a1, \a3
    mul   x16, \a1, \a2
    umulh x17, \a1, \a2
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adc   x7,  x7,  xzr
    adds  x10, x10, x4
    adcs  x11, x11, x5
    adcs  x12, x12, x6
    adcs  x13, x13, x7
    adc   x14, x14, xzr
    adds  x9,  x9,  x9
    adcs  x10, x10, x10
    adcs  x11, x11, x11
    adcs  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adc   x15, xzr, xzr
    mul   x8,  \a0, \a0
    umulh x4,  \a0, \a0
    mul   x5,  \a1, \a1
    umulh x6,  \a1, \a1
    mul   x7,  \a2, \a2
    umulh x16, \a2, \a2
    mul   x17, \a3, \a3
    adds  x9,  x9,  x4
    umulh x4,  \a3, \a3
    adcs  x10, x10, x5
    adcs  x11, x11, x6
    adcs  x12, x12, x7
    adcs  x13, x13, x16
    adcs  x14, x14, x17
    adc   x15, x15, x4
.endm

// 26-insn extr-fused P-256 MontRed: (x8..x15) -> (CF, o0..o3) in [0, 2^257).
// Scratch: (u0..u3), x16, x17, tmp (tmp disjoint from x8..x17 and u0..u3;
// o0..o3 may alias u0..u3, or tmp may alias o0 when o0..o3 disjoint from u0..u3).
.macro m_montred4_257 o0, o1, o2, o3, u0, u1, u2, u3, tmp
    subs  x11, x11, x8, lsl #32
    sbc   \u0, x8,  xzr
    adds  x9,  x9,  x8, lsl #32
    extr  x17, x9,  x8, #32
    adcs  x10, x10, x17
    extr  \tmp, x10, x9, #32
    adcs  x11, x11, \tmp
    adcs  \u0, \u0, x9
    adcs  \u1, x9,  x10
    adcs  \u2, x10, xzr
    adc   \u3, xzr, xzr
    adds  x11, x11, x8
    extr  x16, x11, x10, #32
    lsr   x8,  x11, #32
    adcs  \u0, \u0, x16
    adcs  \u1, \u1, x8
    adcs  \u2, \u2, x11
    adc   \u3, \u3, x11
    subs  \u0, \u0, x17
    sbcs  \u1, \u1, \tmp
    sbcs  \u2, \u2, x16
    sbc   \u3, \u3, x8
    adds  \o0, \u0, x12
    adcs  \o1, \u1, x13
    adcs  \o2, \u2, x14
    adcs  \o3, \u3, x15
.endm

// 31-insn WC (27 hot, 4 cold) lazy MontRed using x28=P1, x30=P3 (for bwd_inv_pair_y8)
.macro m_montred4_lazy_b o0, o1, o2, o3, u0, u1, u2, u3, tmp
    m_montred4_257 \o0, \o1, \o2, \o3, \u0, \u1, \u2, \u3, \tmp
    b.cc  .Lmrlb_\@
    adds  \o0, \o0, #1
    sbcs  \o1, \o1, x28
    sbcs  \o2, \o2, xzr
    sbc   \o3, \o3, x30
.Lmrlb_\@:
.endm

// Canonical 4x4 MontMul in [0, p)
.global gfp_mul4_canon_p256
gfp_mul4_canon_p256:
    m_mul4 x0, x1, x2, x3, x4, x5, x6, x7

.global gfp_montred4_canon_p256
gfp_montred4_canon_p256:
    m_montred4_257 x8, x9, x10, x11, x4, x5, x6, x7, x0
    b.cc  .Lmr4_c0
    adds  x0,  x8,  #1
    sbcs  x1,  x9,  x20
    sbcs  x2,  x10, xzr
    sbc   x3,  x11, x21
    ret
.Lmr4_c0:
    adds  x0,  x8,  #1
    sbcs  x1,  x9,  x20
    sbcs  x2,  x10, xzr
    sbcs  x3,  x11, x21
    csel  x0,  x0,  x8,  cs
    csel  x1,  x1,  x9,  cs
    csel  x2,  x2,  x10, cs
    csel  x3,  x3,  x11, cs
    ret

// Canonical 4x4 MontSqr in [0, p)
.global gfp_sqr4_canon_p256
gfp_sqr4_canon_p256:
    m_sqr4_body x0, x1, x2, x3
    b     gfp_montred4_canon_p256

// 257-bit MontSqr for lazy a in [0, 2^256): exact 68 insns + ret = 69 insns
.global gfp_sqr4_257_p256
gfp_sqr4_257_p256:
    m_sqr4_body x0, x1, x2, x3
    m_montred4_257 x8, x9, x10, x11, x4, x5, x6, x7, x0
    ret

// Canonical Fermat inversion a^(p-2) mod p (255S + 12M, 64B-aligned frames)
_inv_sqr_n:
    stp   x29, x30, [sp, #-64]!
.Lisq_loop:
    bl    gfp_sqr4_canon_p256
    subs  x24, x24, #1
    b.ne  .Lisq_loop
    ldp   x29, x30, [sp], #64
    ret

.macro m_inv_step nsqr, soff
    mov   x24, #\nsqr
    bl    _inv_sqr_n
    ldp   x4,  x5,  [sp, #\soff]
    ldp   x6,  x7,  [sp, #\soff + 16]
    bl    gfp_mul4_canon_p256
.endm

.global gfp_inv_p256
gfp_inv_p256:
    sub   sp,  sp,  #192
    stp   x24, x30, [sp, #160]
    adds  x4,  x0,  #1
    sbcs  x5,  x1,  x20
    sbcs  x6,  x2,  xzr
    sbcs  x7,  x3,  x21
    csel  x0,  x4,  x0,  cs
    csel  x1,  x5,  x1,  cs
    csel  x2,  x6,  x2,  cs
    csel  x3,  x7,  x3,  cs
    stp   x0,  x1,  [sp]
    stp   x2,  x3,  [sp, #16]
    bl    gfp_sqr4_canon_p256
    ldp   x4,  x5,  [sp]
    ldp   x6,  x7,  [sp, #16]
    bl    gfp_mul4_canon_p256
    stp   x0,  x1,  [sp, #32]
    stp   x2,  x3,  [sp, #48]
    bl    gfp_sqr4_canon_p256
    ldp   x4,  x5,  [sp]
    ldp   x6,  x7,  [sp, #16]
    bl    gfp_mul4_canon_p256
    stp   x0,  x1,  [sp, #64]
    stp   x2,  x3,  [sp, #80]
    m_inv_step 3, 64
    stp   x0,  x1,  [sp, #96]
    stp   x2,  x3,  [sp, #112]
    m_inv_step 6, 96
    m_inv_step 3, 64
    stp   x0,  x1,  [sp, #96]
    stp   x2,  x3,  [sp, #112]
    m_inv_step 15, 96
    stp   x0,  x1,  [sp, #96]
    stp   x2,  x3,  [sp, #112]
    m_inv_step 2, 32
    stp   x0,  x1,  [sp, #128]
    stp   x2,  x3,  [sp, #144]
    m_inv_step 32, 0
    m_inv_step 128, 128
    m_inv_step 32, 128
    m_inv_step 30, 96
    m_inv_step 2, 0
    ldp   x24, x30, [sp, #160]
    add   sp,  sp,  #192
    ret

// ============================================================================
// Phase 2A: 6-independent-chain per-pair 32x-unrolled dual-sign backward batch
// inversion (bwd_inv_pair_y32_{pos,neg}_p256 + swapped variants for pref_odd).
// Independent quadrant sign tau in {+1,-1} selects pos (dx = x_Y - x_{0,p},
// u_0 = u_1 - delta) vs neg (dx = x_{0,p} - x_Y, s_eff negated, u_0 = u_1 + delta),
// making B3 strictly disjoint (p_b3 = 1/2 exact) while keeping identical output
// [u_1, u_0] = [sigma*s_p*i_1, sigma*s_p*i_0] for both tau signs. Each pair p in
// {0..5} carries blind s_eff = tau*gamma*sigma*s_p where s_p^2*R = -eps_p *
// 2*y_{X_{2p}} * 11^{-1} mod p (unlocking 6 QR-fold leaves X_0,X_2,...,X_10),
// with ordered x_{0,p} < x_{1,p} and Cauchy-Schwarz mined d_{3,p} < 2^60
// (yielding exact zero-heuristic p_b5 <= 1/8).
// Reads x_Y directly from 384-B Y_CTX Line 0 ([yf[j]+0], stride 384B) via
// 1-insn ld64b, reads pref_p[j] = [A_prev, q_p] (or swapped [q_p, A_prev],
// stride 128B), and writes [u_1, u_0] to inv_p[j] = pref_p[j] >> 1 (stride 64B)
// via lsr x16, x19, #1 + st64b, freeing x30 to hold P3 live across all 6 cold
// branches. Double-lazy guards on u_0 = u_1 -+ delta are 100% exact on [0,R)^2.
// Stack frame (192B = 3*64B, 64B-aligned):
//   [sp,#0..#63]:   xmeta_p ([+x_{0,p}[0..3], d3_p, 0, 0, 0])
//   [sp,#64]:       loop_cnt (B_Y/32)
//   [sp,#80..#143]: saved x19..x23, x28..x30
//   (x28=P1, x29=yf_l0_ptr = &yf[j]+0 stride 384B/Y, x30=P3)
// Inputs: x0=pref_p_end (&pref_p[B_Y], even 128B-aligned, inv_p[j]=pref_p[j]>>1),
//   x1=yf_l0_end (&yf[B_Y]+0, stride 384B/Y), x2=xmeta_p, x3=B_Y/32,
//   x20=P1, x21=P3, x24..x27=s_eff*A_{p,B_Y-1}^{-1}.
// ============================================================================
.macro m_bi_mm3_d3_b treg, q0, q1, q2, q3
    // MontMul #3: u_1 = q_p_inv (q0..q3) * dx (x4..x7) -> x4..x7
    m_mul4 \q0, \q1, \q2, \q3, x4, x5, x6, x7
    m_montred4_lazy_b x4, x5, x6, x7, x4, x5, x6, x7, \treg
    // 1-limb d3 MontMul (q_p_inv * d3 -> x9..x12, preserves T_next and x4..x7)
    ldr   \treg, [sp, #32]
    mul   x8,  \treg, \q0
    umulh x13, \treg, \q0
    mul   x9,  \treg, \q1
    umulh x14, \treg, \q1
    mul   x10, \treg, \q2
    umulh x15, \treg, \q2
    mul   x11, \treg, \q3
    umulh x12, \treg, \q3
    adds  x9,  x9,  x13
    adcs  x10, x10, x14
    adcs  x11, x11, x15
    adc   x12, x12, xzr
    lsr   x14, x8,  #32
    subs  x13, x8,  x8, lsl #32
    sbc   x15, x8,  x14
    adds  x9,  x9,  x8, lsl #32
    adcs  x10, x10, x14
    adcs  x11, x11, x13
    adcs  x12, x12, x15
    b.cc  .Lb1lb_\@
    adds  x9,  x9,  #1
    sbcs  x10, x10, x28
    sbcs  x11, x11, xzr
    sbc   x12, x12, x30
.Lb1lb_\@:
.endm

// Odd step (j=31,29,...,1): T_cur in x24..x27, [x19]=[A_prev, q_p]
//   -> T_next in x0..x3, q_p_inv in x20..x23
.macro m_bi_odd_pre
    sub   x19, x19, #128
    ld64b x0,  [x19]
    m_mul4 x24, x25, x26, x27, x0, x1, x2, x3
    m_montred4_lazy_b x20, x21, x22, x23, x0, x1, x2, x3, x20
    m_mul4 x24, x25, x26, x27, x4, x5, x6, x7
    m_montred4_lazy_b x0, x1, x2, x3, x4, x5, x6, x7, x24
.endm

// Even step (j=30,28,...,0): T_cur in x0..x3, [x19]=[A_prev, q_p]
//   -> T_next in x24..x27, q_p_inv in x20..x23
.macro m_bi_even_pre
    sub   x19, x19, #128
    ld64b x20, [x19]
    m_mul4 x0, x1, x2, x3, x24, x25, x26, x27
    m_montred4_lazy_b x24, x25, x26, x27, x4, x5, x6, x7, x24
    m_mul4 x0, x1, x2, x3, x20, x21, x22, x23
    m_montred4_lazy_b x20, x21, x22, x23, x0, x1, x2, x3, x20
.endm

// Swapped odd step for pref_odd ([x19]=[q_p, A_prev]): T_cur in x20..x23
//   -> T_next in x0..x3, q_p_inv in x24..x27
.macro m_bi_odd_pre_sw
    sub   x19, x19, #128
    ld64b x0,  [x19]
    m_mul4 x20, x21, x22, x23, x4, x5, x6, x7
    m_montred4_lazy_b x24, x25, x26, x27, x4, x5, x6, x7, x24
    m_mul4 x20, x21, x22, x23, x0, x1, x2, x3
    m_montred4_lazy_b x0, x1, x2, x3, x4, x5, x6, x7, x20
.endm

// Swapped even step for pref_odd ([x19]=[q_p, A_prev]): T_cur in x0..x3
//   -> T_next in x20..x23, q_p_inv in x24..x27
.macro m_bi_even_pre_sw
    sub   x19, x19, #128
    ld64b x20, [x19]
    m_mul4 x0, x1, x2, x3, x24, x25, x26, x27
    m_montred4_lazy_b x24, x25, x26, x27, x4, x5, x6, x7, x24
    m_mul4 x0, x1, x2, x3, x20, x21, x22, x23
    m_montred4_lazy_b x20, x21, x22, x23, x0, x1, x2, x3, x20
.endm

.macro m_bip_tail_pos treg, q0, q1, q2, q3
    ld64b x4,  [sp]
    ldp   x8,  x9,  [x29, #-384]!
    ldp   x10, x11, [x29, #16]
    subs  x4,  x8,  x4
    sbcs  x5,  x9,  x5
    sbcs  x6,  x10, x6
    sbcs  x7,  x11, x7
    b.cs  .Lbipdxp_\@
    subs  x4,  x4,  #1
    adcs  x5,  x5,  x28
    adcs  x6,  x6,  xzr
    adc   x7,  x7,  x30
.Lbipdxp_\@:
    m_bi_mm3_d3_b \treg, \q0, \q1, \q2, \q3
    subs  x8,  x4,  x9
    sbcs  x9,  x5,  x10
    sbcs  x10, x6,  x11
    sbcs  x11, x7,  x12
    b.cs  .Lbipi0p_\@
    subs  x8,  x8,  #1
    adcs  x9,  x9,  x28
    adcs  x10, x10, xzr
    adcs  x11, x11, x30
    b.cs  .Lbipi0p_\@
    subs  x8,  x8,  #1
    adcs  x9,  x9,  x28
    adcs  x10, x10, xzr
    adc   x11, x11, x30
.Lbipi0p_\@:
    lsr   x16, x19, #1
    st64b x4,  [x16]
.endm

.macro m_bip_tail_neg treg, q0, q1, q2, q3
    ld64b x4,  [sp]
    ldp   x8,  x9,  [x29, #-384]!
    ldp   x10, x11, [x29, #16]
    subs  x4,  x4,  x8
    sbcs  x5,  x5,  x9
    sbcs  x6,  x6,  x10
    sbcs  x7,  x7,  x11
    b.cs  .Lbipdxn_\@
    subs  x4,  x4,  #1
    adcs  x5,  x5,  x28
    adcs  x6,  x6,  xzr
    adc   x7,  x7,  x30
.Lbipdxn_\@:
    m_bi_mm3_d3_b \treg, \q0, \q1, \q2, \q3
    adds  x8,  x4,  x9
    adcs  x9,  x5,  x10
    adcs  x10, x6,  x11
    adcs  x11, x7,  x12
    b.cc  .Lbipi0n_\@
    adds  x8,  x8,  #1
    sbcs  x9,  x9,  x28
    sbcs  x10, x10, xzr
    sbcs  x11, x11, x30
    b.cc  .Lbipi0n_\@
    adds  x8,  x8,  #1
    sbcs  x9,  x9,  x28
    sbcs  x10, x10, xzr
    sbc   x11, x11, x30
.Lbipi0n_\@:
    lsr   x16, x19, #1
    st64b x4,  [x16]
.endm

.macro m_bip_prolog
    sub   sp,  sp,  #192
    stp   x19, x20, [sp, #80]
    stp   x21, x22, [sp, #96]
    stp   x23, x28, [sp, #112]
    stp   x29, x30, [sp, #128]
    ld64b x10, [x2]
    st64b x10, [sp]
    mov   x19, x0
    mov   x29, x1
    str   x3,  [sp, #64]
    mov   x28, x20
    mov   x30, x21
.endm

.macro m_bip_epilog
    ldp   x29, x30, [sp, #128]
    ldp   x23, x28, [sp, #112]
    ldp   x21, x22, [sp, #96]
    ldp   x19, x20, [sp, #80]
    add   sp,  sp,  #192
    ret
.endm

.global bwd_inv_pair_y32_pos_p256
bwd_inv_pair_y32_pos_p256:
    m_bip_prolog
.Lbip32p_loop:
.rept 16
    m_bi_odd_pre
    m_bip_tail_pos x24, x20, x21, x22, x23
    m_bi_even_pre
    m_bip_tail_pos x0, x20, x21, x22, x23
.endr
    ldr   x8,  [sp, #64]
    subs  x8,  x8,  #1
    str   x8,  [sp, #64]
    b.ne  .Lbip32p_loop
    m_bip_epilog

.global bwd_inv_pair_y32_neg_p256
bwd_inv_pair_y32_neg_p256:
    m_bip_prolog
.Lbip32n_loop:
.rept 16
    m_bi_odd_pre
    m_bip_tail_neg x24, x20, x21, x22, x23
    m_bi_even_pre
    m_bip_tail_neg x0, x20, x21, x22, x23
.endr
    ldr   x8,  [sp, #64]
    subs  x8,  x8,  #1
    str   x8,  [sp, #64]
    b.ne  .Lbip32n_loop
    m_bip_epilog

.global bwd_inv_pair_swapped_y32_pos_p256
bwd_inv_pair_swapped_y32_pos_p256:
    m_bip_prolog
    mov   x20, x24
    mov   x21, x25
    mov   x22, x26
    mov   x23, x27
.Lbip32swp_loop:
.rept 16
    m_bi_odd_pre_sw
    m_bip_tail_pos x20, x24, x25, x26, x27
    m_bi_even_pre_sw
    m_bip_tail_pos x0, x24, x25, x26, x27
.endr
    ldr   x8,  [sp, #64]
    subs  x8,  x8,  #1
    str   x8,  [sp, #64]
    b.ne  .Lbip32swp_loop
    mov   x24, x20
    mov   x25, x21
    mov   x26, x22
    mov   x27, x23
    m_bip_epilog

.global bwd_inv_pair_swapped_y32_neg_p256
bwd_inv_pair_swapped_y32_neg_p256:
    m_bip_prolog
    mov   x20, x24
    mov   x21, x25
    mov   x22, x26
    mov   x23, x27
.Lbip32swn_loop:
.rept 16
    m_bi_odd_pre_sw
    m_bip_tail_neg x20, x24, x25, x26, x27
    m_bi_even_pre_sw
    m_bip_tail_neg x0, x24, x25, x26, x27
.endr
    ldr   x8,  [sp, #64]
    subs  x8,  x8,  #1
    str   x8,  [sp, #64]
    b.ne  .Lbip32swn_loop
    mov   x24, x20
    mov   x25, x21
    mov   x26, x22
    mov   x27, x23
    m_bip_epilog

// ============================================================================
// prep_y_step_p256: 64x-unrolled 2.03125-insn/Y post-fwd Y-frame preparation.
// Writes (src_step_lo, src_node_hi) into 384-B Y_CTX Line 4 words 2..3
// ([yf[j]+272..+287], overwriting dead dp0_ptr[2..3] while preserving g_1[0..2]
// at +288..+311 and 0 at +312) in ONE stp per Y.
// Inputs: x0=&yf[0]+272, x1=B_Y/64, x2=src_step_first, x3=src_node_hi (bit 63=1).
// ============================================================================
.global prep_y_step_p256
prep_y_step_p256:
.Lpys_loop:
.rept 64
    stp   x2,  x3,  [x0], #384
    add   x2,  x2,  #1
.endr
    subs  x1,  x1,  #1
    b.ne  .Lpys_loop
    ret

// ============================================================================
// Phase 2B-QR: 128x-unrolled zero-conflict QR-fold 5-window LDEC for the 6 even
// leaves X_0, X_2, X_4, X_6, X_8, X_10 (50% of all incidences) on 384-B Y_CTX.
// With u_0 = sigma * s_p * i_0 * R mod p (s_p^2 = -eps_p * 2 * y_X * (11*R)^{-1} mod p),
// U = MontSqr(u_0) mod p = -eps_p * (2 * y_X * i_0^2) / 11 mod p, sharing
// g_11[0..6] in Y_CTX Line 3 with Toom-6 at zero extra cost.
// Zero-conflict register map (packed c1+c2 shared 5-window tables = 0.75 EiB/leaf):
//   - u_0 held live in x19,x28..x30 across m_sqr4_body, m_montred4_257, TP_448,
//     and c2 accumulation; x23..x26 hold q_w0..q_w3 bases reused for both c2 & c1;
//   - x27 holds constant q_w4_mask = q_w4_base | 0x03FFFFFFFFFFFFC0, allowing
//     1-insn bic x14, x27, reg, lsr #6 for BOTH c2_w4 and c1_w4 (saving 2 hot
//     insns/leaf; q_w4 is stored in bit-inverted 52-bit index order ~w4);
//   - Each 64B entry in shared q_w0..4 stores [c1_L0, c1_L1, c1_L2, 0, c2_L0, c2_L1, c2_L2, 0]
//     (1-insn ld64b x6,[x23] initializes x10..x12 = c2_w0, and trailing c1 ld64b
//     guarantees x7 = 0 at st64b emit).
// Exact 173 WC / 168 hot insns/step (+4/128 loop = 168.03125 hot insns/leaf).
// Deterministic error envelope (centered in c2_w0): |d0|<=8, |d1|<=2,
// |d2|<=2 off-boundary (<=8,3,3 everywhere).
// Stack frame (192B = 3*64B, 64B-aligned):
//   [sp,#0]:       loop_cnt (B_Y/128)
//   [sp,#16..#31]: P1, P3
//   [sp,#64..#159]: saved x19..x30
// Inputs: x0=inv_p_u0_ptr (&inv_buf_p[0]+32, stride 64B/Y),
//   x1=yf_l3_ptr (&yf[0]+192, stride 384B/Y), x2=PORT_COL, x3=B_Y/128,
//   x5=tbl_bases ([q_w0..q_w3, q_w4_mask, P1, P3], 7 x 8B).
// ============================================================================
.macro m_toep_qr_hi zi, g0, g1, g2, g3
    umulh x0,  \zi, \g3
    madd  x15, \zi, \g2, x15
    adds  x15, x15, x0
    umulh x0,  \zi, \g2
    madd  x16, \zi, \g1, x16
    adcs  x16, x16, x0
    umulh x0,  \zi, \g1
    madd  x17, \zi, \g0, x17
    adc   x17, x17, x0
.endm

.macro m_c2_acc_qr base_reg
    ld64b x0,  [\base_reg]
    adds  x10, x10, x4
    adcs  x11, x11, x5
    adc   x12, x12, x6
.endm

.macro m_c1_add_qr base_reg
    ld64b x0,  [\base_reg]
    adds  x10, x10, x0
    adcs  x11, x11, x1
    adc   x12, x12, x2
.endm

.macro m_c1_sub_qr base_reg
    ld64b x0,  [\base_reg]
    subs  x10, x10, x0
    sbcs  x11, x11, x1
    sbc   x12, x12, x2
.endm

.macro m_ldec_qr_pre
    ldp   x29, x30, [x22, #16]
    ldp   x19, x28, [x22], #64
    m_sqr4_body x19, x28, x29, x30
    m_montred4_257 x4, x5, x6, x7, x4, x5, x6, x7, x0
    b.cc  .Lqrmr_\@
    ldp   x8,  x9,  [sp, #16]
    adds  x4,  x4,  #1
    sbcs  x5,  x5,  x8
    sbcs  x6,  x6,  xzr
    sbc   x7,  x7,  x9
.Lqrmr_\@:
    ld64b x8,  [x20]
    umulh x15, x4,  x11
    madd  x15, x4,  x10, x15
    umulh x16, x4,  x10
    madd  x16, x4,  x9,  x16
    umulh x17, x4,  x9
    madd  x17, x4,  x8,  x17
    m_toep_qr_hi x5, x9,  x10, x11, x12
    m_toep_qr_hi x6, x10, x11, x12, x13
    m_toep_qr_hi x7, x11, x12, x13, x14
    bfi   x23, x4,  #6,  #51
    extr  x0,  x5,  x4,  #51
    bfi   x24, x0,  #6,  #51
    extr  x0,  x6,  x5,  #38
    bfi   x25, x0,  #6,  #51
    extr  x0,  x7,  x6,  #25
    bfi   x26, x0,  #6,  #51
    bic   x14, x27, x7,  lsr #6
    ld64b x6,  [x23]
    m_c2_acc_qr x24
    m_c2_acc_qr x25
    m_c2_acc_qr x26
    m_c2_acc_qr x14
    bfi   x23, x19, #6,  #51
    extr  x0,  x28, x19, #51
    bfi   x24, x0,  #6,  #51
    extr  x0,  x29, x28, #38
    bfi   x25, x0,  #6,  #51
    extr  x0,  x30, x29, #25
    bfi   x26, x0,  #6,  #51
    bic   x14, x27, x30, lsr #6
.endm

.macro m_ldec_qr_post
    ldp   x2,  x3,  [x20, #80]
    subs  x0,  x10, x15
    sbcs  x4,  x11, x16
    sbc   x1,  x12, x17
    st64b x0,  [x21]
    adds  x0,  x10, x15
    adcs  x4,  x11, x16
    adc   x1,  x12, x17
    st64b x0,  [x21]
    add   x20, x20, #384
.endm

.macro m_ldec_qr_step_pos
    m_ldec_qr_pre
    m_c1_add_qr x23
    m_c1_add_qr x24
    m_c1_add_qr x25
    m_c1_add_qr x26
    m_c1_add_qr x14
    m_ldec_qr_post
.endm

.macro m_ldec_qr_step_neg
    m_ldec_qr_pre
    m_c1_sub_qr x23
    m_c1_sub_qr x24
    m_c1_sub_qr x25
    m_c1_sub_qr x26
    m_c1_sub_qr x14
    m_ldec_qr_post
.endm

.macro m_ldec_qr_prolog
    sub   sp,  sp,  #192
    stp   x19, x20, [sp, #64]
    stp   x21, x22, [sp, #80]
    stp   x23, x24, [sp, #96]
    stp   x25, x26, [sp, #112]
    stp   x27, x28, [sp, #128]
    stp   x29, x30, [sp, #144]
    str   x3,  [sp]
    ldp   x12, x13, [x5, #40]
    stp   x12, x13, [sp, #16]
    ldp   x23, x24, [x5]
    ldp   x25, x26, [x5, #16]
    ldr   x27, [x5, #32]
    mov   x22, x0
    mov   x20, x1
    mov   x21, x2
.endm

.macro m_ldec_qr_epilog
    ldp   x29, x30, [sp, #144]
    ldp   x27, x28, [sp, #128]
    ldp   x25, x26, [sp, #112]
    ldp   x23, x24, [sp, #96]
    ldp   x21, x22, [sp, #80]
    ldp   x19, x20, [sp, #64]
    add   sp,  sp,  #192
    ret
.endm

.global ldec_qr_x_outer_pos_p256
ldec_qr_x_outer_pos_p256:
    m_ldec_qr_prolog
.Lldecqrp_loop:
.rept 128
    m_ldec_qr_step_pos
.endr
    ldr   x1,  [sp]
    subs  x1,  x1,  #1
    str   x1,  [sp]
    b.ne  .Lldecqrp_loop
    m_ldec_qr_epilog

.global ldec_qr_x_outer_neg_p256
ldec_qr_x_outer_neg_p256:
    m_ldec_qr_prolog
.Lldecqrn_loop:
.rept 128
    m_ldec_qr_step_neg
.endr
    ldr   x1,  [sp]
    subs  x1,  x1,  #1
    str   x1,  [sp]
    b.ne  .Lldecqrn_loop
    m_ldec_qr_epilog

// ============================================================================
// Phase 2B-T6: 128x-unrolled Power-of-2 Quotient-Packed Toom-6 (D=11, B=2^43)
// for odd leaves X_1, X_3, X_5, X_7, ... (50% of all incidences) on 384-B Y_CTX.
// Exact 2*u_1-scaled uniform-radix B = 2^43 symmetric limb split
// W = (42,43,43,43,43,42) (zero word-128 crossing -> 8-insn extract, A_0=2*a_0),
// 11 power-of-2 points {0, inf, +-1, +-2 (halved), +-1/2, +-4 (halved), +1/4},
// D=11 quotient packing u_k = 11*q_k + r_k (sum q_k <= P-5 < 2^256 ->
// zero x17 carry accumulation; r_k packed in L0[6:0] via ((L0+64-r_k)&~0x7F)|r_k,
// sum r_k <= 110 < 128), carry-captured TP_448(q_sum, g_11), and 1-insn Line-4
// ld64b loading [ptr_0,ptr_1, src_step_lo, src_node_hi, g_1[0..2], 0] for the
// exact carry-propagating R_sum fold and packet emit (guaranteeing x7 = 0).
// Tables k=0..5 hold sigma-specific linear c1 terms (0.030 EiB/leaf); tables
// k=6..10 are purely quadratic and shared across sigma in {+1,-1} (1.143 EiB/leaf).
// All 6 non-negative tables {0,inf,+1,+2,+1/2,+4} share exact T_k[0]=0, paired
// via add/sub on 3 live base regs (x29=0/inf, x30=+1/+2, x19=+1/2/+4), while
// constant a0_const + centering (+57,+58,+58) live in unshared signed T_{-1}.
// Dropping umulh(R_sum,g1) saves 4 insns/leaf (omitted carries in [0,109],
// centered +-55); deterministic envelope: |d0|<=761, |d1|<=58, |d2|<=58
// off-boundary (<=761,59,59 everywhere). Exact 183 insns/step (+4/128=183.03125).
// Stack frame (192B = 3*64B, 64B-aligned):
//   [sp,#0]:       loop_cnt (B_Y/128)
//   [sp,#16..#55]: base_{-1}, base_{-2}, base_{-1/2}, base_{-4}, base_{+1/4}
//   [sp,#64..#159]: saved x19..x30
// Inputs: x0=inv_p_u1_ptr (&inv_buf_p[0]+0, stride 64B/Y),
//   x1=yf_l3_ptr (&yf[0]+192, stride 384B/Y), x2=PORT_COL, x3=B_Y/128,
//   x5=tbl_bases (8 x 8B: [b_0_inf, b_p1_p2, b_ph_p4, b_m1, b_m2, b_mh, b_m4, b_pq]).
// ============================================================================
.macro m_t6_acc addr_reg
    ld64b x0,  [\addr_reg]
    adds  x8,  x8,  x0
    adcs  x9,  x9,  x1
    adcs  x10, x10, x2
    adc   x11, x11, x3
    adds  x12, x12, x4
    adcs  x13, x13, x5
    adc   x14, x14, x6
.endm

.macro m_toep_t6 zi, g0, g1, g2, g3
    umulh x23, \zi, \g3
    madd  x15, \zi, \g2, x15
    adds  x15, x15, x23
    umulh x23, \zi, \g2
    madd  x16, \zi, \g1, x16
    adcs  x16, x16, x23
    umulh x23, \zi, \g1
    madd  x17, \zi, \g0, x17
    adc   x17, x17, x23
.endm

.macro m_ldec_t6_step
    ldp   x2,  x3,  [x22, #16]
    ldp   x0,  x1,  [x22], #64
    and   x23, x0,  #0x3ffffffffff
    extr  x24, x1,  x0,  #42
    and   x24, x24, #0x7ffffffffff
    lsr   x25, x1,  #21
    and   x26, x2,  #0x7ffffffffff
    extr  x27, x3,  x2,  #43
    and   x27, x27, #0x7ffffffffff
    lsr   x28, x3,  #22
    add   x16, x29, x23, lsl #6
    ld64b x8,  [x16]
    sub   x16, x29, x28, lsl #6
    m_t6_acc x16
    add   x0,  x25, x23, lsl #1
    add   x0,  x0,  x27
    add   x1,  x24, x26
    add   x1,  x1,  x28
    add   x2,  x0,  x1
    sub   x15, x0,  x1
    add   x16, x30, x2,  lsl #6
    m_t6_acc x16
    ldp   x16, x17, [sp, #16]
    add   x16, x16, x15, lsl #6
    m_t6_acc x16
    add   x0,  x23, x25, lsl #1
    add   x0,  x0,  x27, lsl #3
    add   x1,  x24, x26, lsl #2
    add   x1,  x1,  x28, lsl #4
    add   x2,  x0,  x1
    sub   x15, x0,  x1
    sub   x16, x30, x2,  lsl #6
    m_t6_acc x16
    add   x17, x17, x15, lsl #6
    m_t6_acc x17
    add   x0,  x27, x25, lsl #2
    add   x0,  x0,  x23, lsl #5
    add   x1,  x28, x26, lsl #2
    add   x1,  x1,  x24, lsl #4
    add   x2,  x1,  x0,  lsl #1
    sub   x15, x1,  x0,  lsl #1
    add   x16, x19, x2,  lsl #6
    m_t6_acc x16
    ldp   x16, x17, [sp, #32]
    add   x16, x16, x15, lsl #6
    m_t6_acc x16
    add   x0,  x23, x25, lsl #3
    add   x0,  x0,  x27, lsl #7
    add   x1,  x24, x26, lsl #4
    add   x1,  x1,  x28, lsl #8
    add   x2,  x0,  x1,  lsl #1
    sub   x15, x0,  x1,  lsl #1
    sub   x16, x19, x2,  lsl #6
    m_t6_acc x16
    add   x17, x17, x15, lsl #6
    m_t6_acc x17
    add   x15, x28, x27, lsl #2
    add   x15, x15, x26, lsl #4
    add   x15, x15, x25, lsl #6
    add   x15, x15, x24, lsl #8
    add   x15, x15, x23, lsl #11
    ldr   x16, [sp, #48]
    add   x16, x16, x15, lsl #6
    m_t6_acc x16
    ld64b x0,  [x20]
    umulh x15, x8,  x3
    madd  x15, x8,  x2,  x15
    umulh x16, x8,  x2
    madd  x16, x8,  x1,  x16
    umulh x17, x8,  x1
    madd  x17, x8,  x0,  x17
    m_toep_t6 x9,  x1, x2, x3, x4
    m_toep_t6 x10, x2, x3, x4, x5
    m_toep_t6 x11, x3, x4, x5, x6
    and   x23, x12, #0x7F
    add   x24, x20, #64
    ld64b x0,  [x24]
    madd  x15, x23, x6,  x15
    madd  x16, x23, x5,  x16
    madd  x17, x23, x4,  x17
    subs  x0,  x12, x15
    sbcs  x4,  x13, x16
    sbc   x1,  x14, x17
    st64b x0,  [x21]
    adds  x0,  x12, x15
    adcs  x4,  x13, x16
    adc   x1,  x14, x17
    st64b x0,  [x21]
    add   x20, x20, #384
.endm

.macro m_ldec_t6_prolog
    sub   sp,  sp,  #192
    stp   x19, x20, [sp, #64]
    stp   x21, x22, [sp, #80]
    stp   x23, x24, [sp, #96]
    stp   x25, x26, [sp, #112]
    stp   x27, x28, [sp, #128]
    stp   x29, x30, [sp, #144]
    str   x3,  [sp]
    ldp   x29, x30, [x5]
    ldp   x19, x12, [x5, #16]
    ldr   x13, [x5, #32]
    stp   x12, x13, [sp, #16]
    ldp   x12, x13, [x5, #40]
    stp   x12, x13, [sp, #32]
    ldr   x12, [x5, #56]
    str   x12, [sp, #48]
    mov   x22, x0
    mov   x20, x1
    mov   x21, x2
.endm

.macro m_ldec_t6_epilog
    ldp   x29, x30, [sp, #144]
    ldp   x27, x28, [sp, #128]
    ldp   x25, x26, [sp, #112]
    ldp   x23, x24, [sp, #96]
    ldp   x21, x22, [sp, #80]
    ldp   x19, x20, [sp, #64]
    add   sp,  sp,  #192
    ret
.endm

.global ldec_t6_x_outer_p256
ldec_t6_x_outer_p256:
    m_ldec_t6_prolog
.Lldect6_loop:
.rept 128
    m_ldec_t6_step
.endr
    ldr   x1,  [sp]
    subs  x1,  x1,  #1
    str   x1,  [sp]
    b.ne  .Lldect6_loop
    m_ldec_t6_epilog
