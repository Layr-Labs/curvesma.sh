// Scalar ARMv8.7-A (+ls64+lse+rng) NIST P-256 Montgomery arithmetic, 255S+12M
// Fermat inversion, and branchless 8-incidence fused 5-window LDEC + emit loop.
// Zero SIMD/NEON/SVE. Constants: x20=P1=0x00000000ffffffff,
// x21=P3=0xffffffff00000001, x27=1<<57 (2^51 * 64B window stride).

.text
.p2align 4

// 63-insn 4x4 schoolbook product: (a0..a3) * (x4..x7) -> 512-bit (x8..x15)
.macro m_mul4_body a0, a1, a2, a3
    mul   x8,  \a0, x4
    umulh x13, \a0, x4
    mul   x9,  \a1, x4
    umulh x14, \a1, x4
    mul   x10, \a2, x4
    umulh x15, \a2, x4
    mul   x11, \a3, x4
    umulh x12, \a3, x4
    adds  x9,  x9,  x13
    adcs  x10, x10, x14
    adcs  x11, x11, x15
    adc   x12, x12, xzr
    mul   x13, \a0, x5
    umulh x4,  \a0, x5
    mul   x14, \a1, x5
    umulh x16, \a1, x5
    mul   x15, \a2, x5
    umulh x17, \a2, x5
    adds  x14, x14, x4
    mul   x4,  \a3, x5
    adcs  x15, x15, x16
    umulh x16, \a3, x5
    adcs  x4,  x4,  x17
    adc   x16, x16, xzr
    adds  x9,  x9,  x13
    adcs  x10, x10, x14
    adcs  x11, x11, x15
    adcs  x12, x12, x4
    adc   x13, x16, xzr
    mul   x14, \a0, x6
    umulh x4,  \a0, x6
    mul   x15, \a1, x6
    umulh x16, \a1, x6
    mul   x5,  \a2, x6
    umulh x17, \a2, x6
    adds  x15, x15, x4
    mul   x4,  \a3, x6
    adcs  x5,  x5,  x16
    umulh x16, \a3, x6
    adcs  x4,  x4,  x17
    adc   x16, x16, xzr
    adds  x10, x10, x14
    adcs  x11, x11, x15
    adcs  x12, x12, x5
    adcs  x13, x13, x4
    adc   x14, x16, xzr
    mul   x15, \a0, x7
    umulh x4,  \a0, x7
    mul   x5,  \a1, x7
    umulh x16, \a1, x7
    mul   x6,  \a2, x7
    umulh x17, \a2, x7
    adds  x5,  x5,  x4
    mul   x4,  \a3, x7
    adcs  x6,  x6,  x16
    umulh x16, \a3, x7
    adcs  x4,  x4,  x17
    adc   x16, x16, xzr
    adds  x11, x11, x15
    adcs  x12, x12, x5
    adcs  x13, x13, x6
    adcs  x14, x14, x4
    adc   x15, x16, xzr
.endm

// 43-insn 4x4 schoolbook squaring: (x0..x3)^2 -> 512-bit (x8..x15)
.macro m_sqr4_body
    mul   x9,  x0,  x1
    umulh x10, x0,  x1
    mul   x11, x0,  x3
    umulh x12, x0,  x3
    mul   x13, x2,  x3
    umulh x14, x2,  x3
    mul   x4,  x0,  x2
    umulh x5,  x0,  x2
    mul   x6,  x1,  x3
    umulh x7,  x1,  x3
    mul   x16, x1,  x2
    umulh x17, x1,  x2
    adds  x10, x10, x4
    adcs  x11, x11, x5
    adcs  x12, x12, x6
    adcs  x13, x13, x7
    adc   x14, x14, xzr
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, xzr
    adc   x14, x14, xzr
    adds  x9,  x9,  x9
    adcs  x10, x10, x10
    adcs  x11, x11, x11
    adcs  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adc   x15, xzr, xzr
    mul   x8,  x0,  x0
    umulh x4,  x0,  x0
    mul   x5,  x1,  x1
    umulh x6,  x1,  x1
    mul   x7,  x2,  x2
    umulh x16, x2,  x2
    mul   x17, x3,  x3
    umulh x0,  x3,  x3
    adds  x9,  x9,  x4
    adcs  x10, x10, x5
    adcs  x11, x11, x6
    adcs  x12, x12, x7
    adcs  x13, x13, x16
    adcs  x14, x14, x17
    adc   x15, x15, x0
.endm

// 29-insn extr-fused P-256 MontRed: (x8..x15) -> (C_flag, o0..o3) in [0, 2^257)
.macro m_montred4_257 o0, o1, o2, o3
    adds  x0,  x9,  x8,  lsl #32
    extr  x3,  x0,  x8,  #32
    adcs  x1,  x10, x3
    extr  x4,  x1,  x0,  #32
    adcs  x2,  x11, x4
    adc   x7,  xzr, xzr
    adds  x2,  x2,  x8
    adc   x7,  x7,  xzr
    subs  x2,  x2,  x8,  lsl #32
    extr  x5,  x2,  x1,  #32
    lsr   x6,  x2,  #32
    sbcs  x8,  x8,  x3
    sbcs  x9,  x0,  x4
    sbcs  x10, x1,  x5
    sbc   x11, x2,  x6
    adds  x5,  x5,  x7
    adc   x6,  x6,  xzr
    adds  x8,  x8,  x5
    adcs  x9,  x9,  x6
    adcs  x10, x10, xzr
    adc   x11, x11, xzr
    adds  x8,  x8,  x0
    adcs  x9,  x9,  x1
    adcs  x10, x10, x2
    adc   x11, x11, xzr
    adds  \o0, x8,  x12
    adcs  \o1, x9,  x13
    adcs  \o2, x10, x14
    adcs  \o3, x11, x15
.endm

.macro m_c1_win idx
    add   x19, x19, x27
    add   x18, x19, \idx, lsl #6
    ld64b x8,  [x18]
    adds  x22, x22, x8
    adcs  x23, x23, x9
    adc   x24, x24, x10
.endm

.macro m_comb_win idx
    add   x28, x28, x27
    add   x18, x28, \idx, lsl #6
    ld64b x0,  [x18]
    adds  x8,  x8,  x0
    adcs  x9,  x9,  x1
    adcs  x10, x10, x2
    adcs  x11, x11, x3
    adc   x15, x15, xzr
    adds  x22, x22, x4
    adcs  x23, x23, x5
    adc   x24, x24, x6
.endm

.macro m_toep_row zi, g0, g1, g2, g3
    umulh x16, \zi, \g3
    mul   x19, \zi, \g2
    umulh x17, \zi, \g2
    adds  x16, x16, x19
    mul   x19, \zi, \g1
    umulh x18, \zi, \g1
    adcs  x17, x17, x19
    mul   x19, \zi, \g0
    adc   x18, x18, x19
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adc   x14, x14, x18
.endm

// Canonical 4x4 MontMul in [0, p)
.global gfp_mul4_canon_p256
gfp_mul4_canon_p256:
    m_mul4_body x0, x1, x2, x3

.global gfp_montred4_canon_p256
gfp_montred4_canon_p256:
    m_montred4_257 x8, x9, x10, x11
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
    m_sqr4_body
    b     gfp_montred4_canon_p256

// 257-bit MontSqr for any lazy a in [0, 2^256): exact 72 insns + ret
.global gfp_sqr4_257_p256
gfp_sqr4_257_p256:
    m_sqr4_body
    m_montred4_257 x8, x9, x10, x11
    ret

// Canonical Fermat inversion a^(p-2) mod p (255S + 12M addition chain)
_inv_sqr_n:
    stp   x29, x30, [sp, #-16]!
.Lisq_loop:
    bl    gfp_sqr4_canon_p256
    subs  x24, x24, #1
    b.ne  .Lisq_loop
    ldp   x29, x30, [sp], #16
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
    sub   sp,  sp,  #176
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
    add   sp,  sp,  #176
    ret

// -----------------------------------------------------------------------------
// ldec_5w_emit_y8_p256: 8-incidence branchless 5-window LDEC + dual-sign emit.
// Exact 1,929 insns / Y (241.125 insns/inc, zero arg/call/stack-spill overhead).
// Inputs:
//   x0 = inv_arr (8 x 32B lazy inverses i[0..7]), x1 = y_ptr (+0: gamma[1..7],
//   +64: cfold[0..4] at 64B stride), x2 = PORT_COL, x27 = 1<<57,
//   [sp, #0] = src_node, [sp, #8] = src_step, [sp, #16..143] = tbl_arr[0..7]
//   (8 x (c1_base, comb_base) 16B pairs). Preserves x20, x21, x29, x30.
// -----------------------------------------------------------------------------
.global ldec_5w_emit_y8_p256
ldec_5w_emit_y8_p256:
    stp   x20, x21, [sp, #-32]!
    stp   x29, x30, [sp, #16]
    mov   x20, x1
    mov   x21, x2
    add   x30, x0,  #256
    mov   x29, #28
.Lldec_y8_loop:
    ldp   x0,  x1,  [x30, #-32]!
    ldp   x2,  x3,  [x30, #16]
    add   x18, sp,  x29, lsl #2
    ldp   x19, x28, [x18, #48]
    // 1. Extract 5 windows (51,51,51,51,52) of i (8 insns)
    and   x4,  x0,  #0x7ffffffffffff
    extr  x5,  x1,  x0,  #51
    and   x5,  x5,  #0x7ffffffffffff
    extr  x6,  x2,  x1,  #38
    and   x6,  x6,  #0x7ffffffffffff
    extr  x7,  x3,  x2,  #25
    and   x7,  x7,  #0x7ffffffffffff
    lsr   x26, x3,  #12
    // 2. 5-window c1 lookup -> L_base in x22..x24 (27 insns)
    add   x18, x19, x4,  lsl #6
    ldp   x22, x23, [x18]
    ldr   x24, [x18, #16]
    m_c1_win x5
    m_c1_win x6
    m_c1_win x7
    m_c1_win x26
    // 3. Inline 257-bit MontSqr (72 insns)
    m_sqr4_body
    m_montred4_257 x8, x9, x10, x11
    // 4. Extract 5 windows (52,51,51,51,52) of 257-bit w (9 insns)
    lsr   x26, x11, #13
    adc   x26, x26, x26
    and   x16, x8,  #0xfffffffffffff
    extr  x17, x9,  x8,  #52
    and   x17, x17, #0x7ffffffffffff
    extr  x19, x10, x9,  #39
    and   x19, x19, #0x7ffffffffffff
    extr  x25, x11, x10, #26
    and   x25, x25, #0x7ffffffffffff
    // 5. 5-window comb lookup -> z in (x15, x11..x8), L_base += Lab(c2*w) (49 insns)
    add   x18, x28, x16, lsl #6
    ld64b x8,  [x18]
    adds  x22, x22, x12
    adcs  x23, x23, x13
    adc   x24, x24, x14
    add   x28, x28, x27, lsl #1
    add   x18, x28, x17, lsl #6
    ld64b x0,  [x18]
    adds  x8,  x8,  x0
    adcs  x9,  x9,  x1
    adcs  x10, x10, x2
    adcs  x11, x11, x3
    adc   x15, xzr, xzr
    adds  x22, x22, x4
    adcs  x23, x23, x5
    adc   x24, x24, x6
    m_comb_win x19
    m_comb_win x25
    m_comb_win x26
    // 6. Single-ld64b 7-word Toeplitz cross-term -> T in x12..x14 (46 insns)
    ld64b x0,  [x20]
    umulh x12, x8,  x3
    mul   x16, x8,  x2
    umulh x13, x8,  x2
    adds  x12, x12, x16
    mul   x16, x8,  x1
    umulh x14, x8,  x1
    adcs  x13, x13, x16
    mul   x16, x8,  x0
    adc   x14, x14, x16
    m_toep_row x9,  x1, x2, x3, x4
    m_toep_row x10, x2, x3, x4, x5
    m_toep_row x11, x3, x4, x5, x6
    // 7. 5-entry carry fold CFOLD[c_z] (6 insns)
    add   x18, x20, #64
    add   x18, x18, x15, lsl #6
    ld64b x0,  [x18]
    adds  x12, x12, x0
    adcs  x13, x13, x1
    adc   x14, x14, x2
    // 8. Dual-sign 64B emit with dst_col (x6, 36b) & dst_row (x7, 37b) (19 insns)
    ldp   x3,  x4,  [sp, #32]
    orr   x5,  x29, #1
    subs  x0,  x22, x12
    sbcs  x1,  x23, x13
    sbc   x2,  x24, x14
    lsr   x6,  x2,  #28
    extr  x7,  x2,  x1,  #55
    and   x7,  x7,  #0x1fffffffff
    st64b x0,  [x21]
    adds  x0,  x22, x12
    adcs  x1,  x23, x13
    adc   x2,  x24, x14
    orr   x5,  x5,  #2
    lsr   x6,  x2,  #28
    extr  x7,  x2,  x1,  #55
    and   x7,  x7,  #0x1fffffffff
    st64b x0,  [x21]
    subs  x29, x29, #4
    b.pl  .Lldec_y8_loop
    ldp   x29, x30, [sp, #16]
    ldp   x20, x21, [sp], #32
    ret
