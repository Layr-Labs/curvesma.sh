// Scalar ARMv8.7-A (+ls64+lse+rng) NIST P-256 Montgomery arithmetic (62-insn
// mul4, 42-insn zero-tmp sqr4, 26-insn extr-fused MontRed), 255S+12M Fermat
// inversion, Phase-2A spill-free in-place ping-pong 8x-unrolled pos/neg
// 4-pair backward batch inversion with exact double-lazy i_1 guard
// (bwd_inv_y8_pos_p256, bwd_inv_y8_neg_p256), 16x-unrolled 2.125-insn/Y
// prep_y_step_p256, and Phase-2B 64x-unrolled 197.0625-insn/inc dual-sign
// X-outer 5-window LDEC (ldec_x_outer_pos_p256, ldec_x_outer_neg_p256:
// (51,51,51,51,52) c1 + (51,51,51,52,52) comb + 9-insn decoupled Toeplitz +
// [x20,#64] cached src_step + bit-63 occupied x3=src_node_hi + x7=0 emit).
// Zero x18 (explicit or implicit in ld64b/st64b), zero SIMD/NEON/SVE,
// universal 64B-aligned stack frames globally.
// Constants: x20=P1=0x00000000ffffffff, x21=P3=0xffffffff00000001
//   (inside bwd_inv_y8_{pos,neg}_p256: x28=P1, x29=P3).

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

// 31-insn WC (27 hot) lazy MontRed using x20=P1, x21=P3
.macro m_montred4_lazy o0, o1, o2, o3, u0, u1, u2, u3, tmp
    m_montred4_257 \o0, \o1, \o2, \o3, \u0, \u1, \u2, \u3, \tmp
    b.cc  .Lmrl_\@
    adds  \o0, \o0, #1
    sbcs  \o1, \o1, x20
    sbcs  \o2, \o2, xzr
    sbc   \o3, \o3, x21
.Lmrl_\@:
.endm

// 31-insn WC (27 hot) lazy MontRed using x28=P1, x29=P3 (for bwd_inv_y8)
.macro m_montred4_lazy_b o0, o1, o2, o3, u0, u1, u2, u3, tmp
    m_montred4_257 \o0, \o1, \o2, \o3, \u0, \u1, \u2, \u3, \tmp
    b.cc  .Lmrlb_\@
    adds  \o0, \o0, #1
    sbcs  \o1, \o1, x28
    sbcs  \o2, \o2, xzr
    sbc   \o3, \o3, x29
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
// Phase 2A: Spill-free in-place ping-pong bwd_inv_y8_pos_p256 & bwd_inv_y8_neg_p256
// 8x-unrolled (1341.5 WC/Y): ping-pongs T_cur between x24..x27 (odd pairs 3,1)
// and x0..x3 (even pairs 2,0) with ZERO T_next stack spills/reloads.
// Stack frame (448B = 7*64B, 64B-aligned):
//   [sp,#0..#63]:    x_Y cached once/Y (read via 1-insn ld64b x8, [sp])
//   [sp,#64..#319]:  xmeta[0..3] copied once in prologue ([+x_{1,m}, d3])
//   [sp,#320]:       yf_ptr, [sp,#328]: loop_cnt (B_Y/8)
//   [sp,#336..#399]: saved x19..x23, x28..x30
// Independent (gamma, sigma) in {+1,-1}^2 with tau = gamma*sigma:
//   - pos (tau=+1): dx = (x_Y - x_1) mod p, i_1 = i_0 + delta -> outputs sigma*i
//   - neg (tau=-1): dx = (x_1 - x_Y) mod p, i_1 = i_0 - delta -> outputs sigma*i
// Double-lazy guard on i_1 guarantees 100% exactness for ALL (i_0,delta) in [0,R)^2.
// Zero x18; constants x28=P1, x29=P3; pointers x19=pref_ptr, x30=inv_ptr.
// ============================================================================
.macro m_bi_mm3_d3_b q0, q1, q2, q3, treg, xmoff
    // MontMul #3: i_0 = q_p_inv * dx -> x4..x7 (preserves T_next and q0..q3)
    m_mul4 \q0, \q1, \q2, \q3, x4, x5, x6, x7
    m_montred4_lazy_b x4, x5, x6, x7, x4, x5, x6, x7, \treg
    // 1-limb d3 MontMul (q_p_inv * d3 -> x9..x12, preserves T_next and x4..x7)
    ldr   \treg, [sp, #\xmoff + 32]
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
    sbc   x12, x12, x29
.Lb1lb_\@:
.endm

.macro m_bi_tail_pos q0, q1, q2, q3, treg, xmoff
    ld64b x8,  [sp]
    ldp   x4,  x5,  [sp, #\xmoff]
    ldp   x6,  x7,  [sp, #\xmoff + 16]
    // dx_pos = (x_Y - x_1) mod p in [0, p-1] (fires iff x_Y < x_1)
    subs  x4,  x8,  x4
    sbcs  x5,  x9,  x5
    sbcs  x6,  x10, x6
    sbcs  x7,  x11, x7
    b.cs  .Lbdxp_\@
    subs  x4,  x4,  #1
    adcs  x5,  x5,  x28
    adcs  x6,  x6,  xzr
    adc   x7,  x7,  x29
.Lbdxp_\@:
    m_bi_mm3_d3_b \q0, \q1, \q2, \q3, \treg, \xmoff
    // i_1 = i_0 + delta_pos -> x8..x11 (exact for all i_0, delta in [0, R)^2)
    adds  x8,  x9,  x4
    adcs  x9,  x10, x5
    adcs  x10, x11, x6
    adcs  x11, x12, x7
    b.cc  .Lbi1p_\@
    adds  x8,  x8,  #1
    sbcs  x9,  x9,  x28
    sbcs  x10, x10, xzr
    sbcs  x11, x11, x29
    b.cc  .Lbi1p_\@
    adds  x8,  x8,  #1
    sbcs  x9,  x9,  x28
    sbcs  x10, x10, xzr
    sbc   x11, x11, x29
.Lbi1p_\@:
    sub   x30, x30, #64
    st64b x4,  [x30]
.endm

.macro m_bi_tail_neg q0, q1, q2, q3, treg, xmoff
    ld64b x8,  [sp]
    ldp   x4,  x5,  [sp, #\xmoff]
    ldp   x6,  x7,  [sp, #\xmoff + 16]
    // dx_neg = (x_1 - x_Y) mod p in [0, p-1] (fires iff x_Y > x_1, disjoint from pos)
    subs  x4,  x4,  x8
    sbcs  x5,  x5,  x9
    sbcs  x6,  x6,  x10
    sbcs  x7,  x7,  x11
    b.cs  .Lbdxn_\@
    subs  x4,  x4,  #1
    adcs  x5,  x5,  x28
    adcs  x6,  x6,  xzr
    adc   x7,  x7,  x29
.Lbdxn_\@:
    m_bi_mm3_d3_b \q0, \q1, \q2, \q3, \treg, \xmoff
    // i_1 = i_0 - delta_neg -> x8..x11 (exact for all i_0, delta in [0, R)^2)
    subs  x8,  x4,  x9
    sbcs  x9,  x5,  x10
    sbcs  x10, x6,  x11
    sbcs  x11, x7,  x12
    b.cs  .Lbi1n_\@
    subs  x8,  x8,  #1
    adcs  x9,  x9,  x28
    adcs  x10, x10, xzr
    adcs  x11, x11, x29
    b.cs  .Lbi1n_\@
    subs  x8,  x8,  #1
    adcs  x9,  x9,  x28
    adcs  x10, x10, xzr
    adc   x11, x11, x29
.Lbi1n_\@:
    sub   x30, x30, #64
    st64b x4,  [x30]
.endm

// Odd pair (3, 1): T_cur in x24..x27 -> T_next in x0..x3, q_p_inv in x24..x27
.macro m_bi_odd_pre
    sub   x19, x19, #64
    ld64b x0,  [x19]
    m_mul4 x24, x25, x26, x27, x0, x1, x2, x3
    m_montred4_lazy_b x0, x1, x2, x3, x0, x1, x2, x3, x20
    m_mul4 x24, x25, x26, x27, x4, x5, x6, x7
    m_montred4_lazy_b x24, x25, x26, x27, x4, x5, x6, x7, x20
.endm

// Even pair (2, 0): T_cur in x0..x3 -> T_next in x24..x27, q_p_inv in x20..x23
.macro m_bi_even_pre
    sub   x19, x19, #64
    ld64b x20, [x19]
    m_mul4 x0, x1, x2, x3, x24, x25, x26, x27
    m_montred4_lazy_b x24, x25, x26, x27, x4, x5, x6, x7, x24
    m_mul4 x0, x1, x2, x3, x20, x21, x22, x23
    m_montred4_lazy_b x20, x21, x22, x23, x0, x1, x2, x3, x20
.endm

.macro m_bi_load_xy_once
    ldr   x8,  [sp, #320]
    sub   x8,  x8,  #448
    str   x8,  [sp, #320]
    ld64b x0,  [x8]
    st64b x0,  [sp]
.endm

.macro m_bi_y_pos
    m_bi_load_xy_once
    m_bi_odd_pre
    m_bi_tail_pos  x24, x25, x26, x27, x20, 256
    m_bi_even_pre
    m_bi_tail_pos  x20, x21, x22, x23, x0,  192
    m_bi_odd_pre
    m_bi_tail_pos  x24, x25, x26, x27, x20, 128
    m_bi_even_pre
    m_bi_tail_pos  x20, x21, x22, x23, x0,  64
.endm

.macro m_bi_y_neg
    m_bi_load_xy_once
    m_bi_odd_pre
    m_bi_tail_neg  x24, x25, x26, x27, x20, 256
    m_bi_even_pre
    m_bi_tail_neg  x20, x21, x22, x23, x0,  192
    m_bi_odd_pre
    m_bi_tail_neg  x24, x25, x26, x27, x20, 128
    m_bi_even_pre
    m_bi_tail_neg  x20, x21, x22, x23, x0,  64
.endm

.macro m_bi_prolog
    sub   sp,  sp,  #448
    stp   x19, x20, [sp, #336]
    stp   x21, x22, [sp, #352]
    stp   x23, x28, [sp, #368]
    stp   x29, x30, [sp, #384]
    mov   x19, x0
    stp   x1,  x4,  [sp, #320]
    mov   x28, x20
    mov   x29, x21
    mov   x30, x3
    add   x8,  sp,  #64
    ld64b x10, [x2]
    st64b x10, [x8]
    add   x2,  x2,  #64
    add   x8,  x8,  #64
    ld64b x10, [x2]
    st64b x10, [x8]
    add   x2,  x2,  #64
    add   x8,  x8,  #64
    ld64b x10, [x2]
    st64b x10, [x8]
    add   x2,  x2,  #64
    add   x8,  x8,  #64
    ld64b x10, [x2]
    st64b x10, [x8]
.endm

.macro m_bi_epilog
    ldp   x29, x30, [sp, #384]
    ldp   x23, x28, [sp, #368]
    ldp   x21, x22, [sp, #352]
    ldp   x19, x20, [sp, #336]
    add   sp,  sp,  #448
    ret
.endm

// Inputs: x0=pref_end (&pref[4*B_Y]), x1=yf_end (&yf[B_Y], stride 448B),
//   x2=xmeta (4x64B: [+x_{1,m}[0..3], d3, 0,0,0]), x3=inv_end (&inv_buf[4*B_Y]),
//   x4=B_Y/8 (8x-unrolled), x20=P1, x21=P3, x24..x27=A_{4*B_Y-1}^{-1}.
.global bwd_inv_y8_pos_p256
bwd_inv_y8_pos_p256:
    m_bi_prolog
.Lbi8p_loop:
.rept 8
    m_bi_y_pos
.endr
    ldr   x8,  [sp, #328]
    subs  x8,  x8,  #1
    str   x8,  [sp, #328]
    b.ne  .Lbi8p_loop
    m_bi_epilog

.global bwd_inv_y8_neg_p256
bwd_inv_y8_neg_p256:
    m_bi_prolog
.Lbi8n_loop:
.rept 8
    m_bi_y_neg
.endr
    ldr   x8,  [sp, #328]
    subs  x8,  x8,  #1
    str   x8,  [sp, #328]
    b.ne  .Lbi8n_loop
    m_bi_epilog

// ============================================================================
// prep_y_step_p256: 16x-unrolled 2.125-insn/Y post-fwd Y-frame preparation.
// Clears [yf[j]+248] (ptr_4 -> 0 so x7=0 in ldec_x_outer) and writes
// src_step_lo to [yf[j]+256] in ONE stp per Y; [yf[j]+264]=src_node_hi
// (bit 63 = 1) is pre-initialized once at startup.
// Inputs: x0=&yf[0]+248, x1=B_Y/16, x2=src_step_first.
// ============================================================================
.global prep_y_step_p256
prep_y_step_p256:
.Lpys_loop:
.rept 16
    stp   xzr, x2,  [x0], #448
    add   x2,  x2,  #1
.endr
    subs  x1,  x1,  #1
    b.ne  .Lpys_loop
    ret

// ============================================================================
// Phase 2B: Dual-sign ldec_x_outer_pos_p256 & ldec_x_outer_neg_p256
// (64x-unrolled 197.0625-insn/inc X-outer 5-window LDEC, unlocking Theorem B4).
// Fixed X-point across all B_Y segment steps with inv_buf holding sigma*i:
//   - c1 64B entry (half-rounded, purely linear, NO a0): [0,0,0,0,0, L0, L1, L2]
//   - comb 64B entry (all 5 windows half-rounded, w0 incl. a0): [L0,L1,z0..z3,L2,0]
//   - pos (sigma=+1): L_base = comb + c1; neg (sigma=-1): L_base = comb - c1
//   - Half-rounded CFOLD centered (+4,+4,+4) -> exact |w0-w0*|<=10, |w1-w1*|<=4,
//     |w2-w2*|<=4 deterministically across all 4 (gamma,sigma) quadrants.
//   - Packet layout via st64b x0, [x21]:
//       x0=w0, x1=w2, x2=src_step_lo, x3=src_node_hi (bit 63=1 ALWAYS),
//       x4=w1, x5=g5, x6=g6, x7=0 (from [x20,#56]=0).
// ============================================================================
.macro m_toep_dec zi, g0, g1, g2, g3
    umulh x19, \zi, \g3
    madd  x12, \zi, \g2, x12
    add   x12, x12, x19
    umulh x19, \zi, \g2
    madd  x13, \zi, \g1, x13
    add   x13, x13, x19
    umulh x19, \zi, \g1
    madd  x14, \zi, \g0, x14
    add   x14, x14, x19
.endm

.macro m_c1_acc base_reg
    ld64b x0,  [\base_reg]
    adds  x15, x15, x5
    adcs  x16, x16, x6
    adc   x17, x17, x7
.endm

.macro m_comb_acc base_reg, carry_in
    ld64b x0,  [\base_reg]
    adds  x8,  x8,  x2
    adcs  x9,  x9,  x3
    adcs  x10, x10, x4
    adcs  x11, x11, x5
    adc   x14, \carry_in, xzr
    adds  x15, x15, x0
    adcs  x16, x16, x1
    adc   x17, x17, x6
.endm

.macro m_ldec_pre
    ldp   x2,  x3,  [x22, #16]
    ldp   x0,  x1,  [x22], #256
    m_sqr4_body x0, x1, x2, x3
    bfi   x23, x0,  #6,  #51
    extr  x0,  x1,  x0,  #51
    bfi   x24, x0,  #6,  #51
    m_montred4_257 x8, x9, x10, x11, x4, x5, x6, x7, x0
    lsr   x16, x11, #13
    adc   x16, x16, x16
    extr  x14, x11, x10, #25
    extr  x13, x10, x9,  #38
    extr  x12, x9,  x8,  #51
    bfi   x26, x8,  #6,  #51
    bfi   x27, x12, #6,  #51
    bfi   x28, x13, #6,  #51
    bfi   x29, x14, #6,  #52
    bfi   x30, x16, #6,  #52
    extr  x5,  x2,  x1,  #38
    extr  x6,  x3,  x2,  #25
    lsr   x7,  x3,  #12
    ldp   x8,  x9,  [sp, #16]
    bfi   x25, x5,  #6,  #51
    bfi   x8,  x6,  #6,  #51
    bfi   x9,  x7,  #6,  #52
    ld64b x10, [x23]
    m_c1_acc x24
    m_c1_acc x25
    m_c1_acc x8
    m_c1_acc x9
    ld64b x6,  [x26]
.endm

.macro m_ldec_post
    m_comb_acc x27, xzr
    m_comb_acc x28, x14
    m_comb_acc x29, x14
    m_comb_acc x30, x14
    add   x14, x20, x14, lsl #5
    ldp   x12, x13, [x14, #96]
    ldr   x14, [x14, #112]
    ld64b x0,  [x20]
    m_toep_dec x8,  x0, x1, x2, x3
    m_toep_dec x9,  x1, x2, x3, x4
    m_toep_dec x10, x2, x3, x4, x5
    m_toep_dec x11, x3, x4, x5, x6
    ldp   x2,  x3,  [x20, #64]
    subs  x0,  x15, x12
    sbcs  x4,  x16, x13
    sbc   x1,  x17, x14
    st64b x0,  [x21]
    adds  x0,  x15, x12
    adcs  x4,  x16, x13
    adc   x1,  x17, x14
    st64b x0,  [x21]
    add   x20, x20, #448
.endm

.macro m_ldec_step_pos
    m_ldec_pre
    adds  x15, x15, x6
    adcs  x16, x16, x7
    adc   x17, x17, x12
    m_ldec_post
.endm

.macro m_ldec_step_neg
    m_ldec_pre
    subs  x15, x6,  x15
    sbcs  x16, x7,  x16
    sbc   x17, x12, x17
    m_ldec_post
.endm

.macro m_ldec_prolog
    sub   sp,  sp,  #128
    stp   x19, x20, [sp, #32]
    stp   x21, x22, [sp, #48]
    stp   x23, x24, [sp, #64]
    stp   x25, x26, [sp, #80]
    stp   x27, x28, [sp, #96]
    stp   x29, x30, [sp, #112]
    str   x3,  [sp]
    ldp   x23, x24, [x5]
    ldp   x25, x12, [x5, #16]
    ldr   x13, [x5, #32]
    stp   x12, x13, [sp, #16]
    ldp   x26, x27, [x5, #40]
    ldp   x28, x29, [x5, #56]
    ldr   x30, [x5, #72]
    mov   x22, x0
    mov   x20, x1
    mov   x21, x2
.endm

.macro m_ldec_epilog
    ldp   x29, x30, [sp, #112]
    ldp   x27, x28, [sp, #96]
    ldp   x25, x26, [sp, #80]
    ldp   x23, x24, [sp, #64]
    ldp   x21, x22, [sp, #48]
    ldp   x19, x20, [sp, #32]
    add   sp,  sp,  #128
    ret
.endm

// ldec_x_outer_{pos,neg}_p256: 64B-aligned 128B stack frame.
// Inputs: x0=inv_ptr (&inv_buf[0] + 64*p + 32*slot, stride 256B/Y),
//   x1=yf_g0 (&yf[0] + 192, stride 448B/Y), x2=PORT_COL,
//   x3=n_blocks64 (B_Y/64; production B_Y=65536 -> 1024),
//   x5=tbl_bases ([c1_w0..c1_w4, comb_w0..comb_w4], 10 x 8B).
.global ldec_x_outer_pos_p256
ldec_x_outer_pos_p256:
    m_ldec_prolog
.Lldecp_loop:
.rept 64
    m_ldec_step_pos
.endr
    ldr   x1,  [sp]
    subs  x1,  x1,  #1
    str   x1,  [sp]
    b.ne  .Lldecp_loop
    m_ldec_epilog

.global ldec_x_outer_neg_p256
ldec_x_outer_neg_p256:
    m_ldec_prolog
.Lldecn_loop:
.rept 64
    m_ldec_step_neg
.endr
    ldr   x1,  [sp]
    subs  x1,  x1,  #1
    str   x1,  [sp]
    b.ne  .Lldecn_loop
    m_ldec_epilog
