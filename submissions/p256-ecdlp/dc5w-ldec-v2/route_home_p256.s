// Scalar ARMv8.7-A (+ls64+lse+rng) 8x-unrolled DP-outer 4-independent-pair-
// chain leader-precomputed static-tau0 forward passes (dp0 & dp1, pos & neg,
// contiguous 384B 6-line Y_CTX, ldp-loaded dp0/dp1 window pointers, zero
// add #64, pref_odd = pref_even + 8MiB via 1-insn add #0x800,lsl #12),
// 256x-unrolled 5-insn/pkt bic x7=0 st64b home insert with inlined 7-insn
// S0-occ/S1-empty fast path (44b bucket at [2^64-1PiB,2^64), bit-63 occupied
// x3=src_node_hi, w0-first +-1522 probe + Stage-2 +-118 guard2 matching the
// 4-QR+4-T6 deterministic envelopes, poff in x1[63:21], PROBE_CAP=512),
// contiguous 384B 8x 6-pkt ypipe_fwd8, seed_fwd, bar_quiesce, DC ZVA, relay
// sensitivity reference, and QR/T6/tau0 table builders.
// Zero x18, zero SIMD/NEON/SVE, universal 64B-aligned stack frames globally.
// Constants: x20=P1, x21=P3.

.text
.p2align 4

// 62-insn 4x4 schoolbook: (a0..a3) * (b0..b3) -> (x8..x15), scratch x16 only
.macro m_mul4_r a0, a1, a2, a3, b0, b1, b2, b3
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

// 31-insn WC (27 hot) lazy extr-fused MontRed using x29=P1, x30=P3
.macro m_montred4_lazy_r o0, o1, o2, o3, u0, u1, u2, u3, tmp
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
    b.cc  .Lmrlr_\@
    adds  \o0, \o0, #1
    sbcs  \o1, \o1, x29
    sbcs  \o2, \o2, xzr
    sbc   \o3, \o3, x30
.Lmrlr_\@:
.endm

// Leader-precomputed static-tau0 window step from live ptr reg (11 insns)
.macro m_tau0_reg preg, ca_in, cb_in
    ld64b x0,  [\preg]
    adds  x8,  x8,  x0
    adcs  x9,  x9,  x1
    adcs  x10, x10, x2
    adcs  x11, x11, x3
    adc   x16, \ca_in, xzr
    adds  x12, x12, x4
    adcs  x13, x13, x5
    adcs  x14, x14, x6
    adcs  x15, x15, x7
    adc   x17, \cb_in, xzr
.endm

// Independent dual-chain prefix-product suffix (A_even in x20..x23 -> pref_even,
// A_odd in [sp,#0..#31] -> pref_odd = pref_even + 8 MiB, stride 128B each).
.macro m_fwd_mm2_indep
    st64b x20, [x19]
    m_mul4_r x20, x21, x22, x23, x24, x25, x26, x27
    m_montred4_lazy_r x20, x21, x22, x23, x24, x25, x26, x27, x20
    ld64b x4,  [sp]
    add   x16, x19, #0x800, lsl #12
    st64b x0,  [x16]
    add   x19, x19, #128
    m_mul4_r x4, x5, x6, x7, x0, x1, x2, x3
    m_montred4_lazy_r x4, x5, x6, x7, x24, x25, x26, x27, x0
    st64b x4,  [sp]
.endm

// gamma=+1 tail: q = S_lo + t2_pos[c] (sub p iff carry >= R)
.macro m_fwd_tail_pos
    add   x16, x28, x16, lsl #5
    ldp   x0,  x1,  [x16, #32]
    ldp   x2,  x3,  [x16, #48]
    adds  x24, x8,  x0
    adcs  x25, x9,  x1
    adcs  x26, x10, x2
    adcs  x27, x11, x3
    b.cc  .Lftpa_\@
    adds  x24, x24, #1
    sbcs  x25, x25, x29
    sbcs  x26, x26, xzr
    sbc   x27, x27, x30
.Lftpa_\@:
    add   x17, x28, x17, lsl #5
    ldp   x0,  x1,  [x17, #32]
    ldp   x2,  x3,  [x17, #48]
    adds  x0,  x12, x0
    adcs  x1,  x13, x1
    adcs  x2,  x14, x2
    adcs  x3,  x15, x3
    b.cc  .Lftpb_\@
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x29
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x30
.Lftpb_\@:
    m_fwd_mm2_indep
.endm

// gamma=-1 tail (same static tau0 table!): t2_neg[c] = (-t2_pos[c] - (R-p)) mod p.
.macro m_fwd_tail_neg
    add   x16, x28, x16, lsl #5
    ldp   x0,  x1,  [x16, #32]
    ldp   x2,  x3,  [x16, #48]
    subs  x24, x0,  x8
    sbcs  x25, x1,  x9
    sbcs  x26, x2,  x10
    sbcs  x27, x3,  x11
    b.cc  .Lftna_\@
    adds  x24, x24, #1
    sbcs  x25, x25, x29
    sbcs  x26, x26, xzr
    sbc   x27, x27, x30
.Lftna_\@:
    add   x17, x28, x17, lsl #5
    ldp   x0,  x1,  [x17, #32]
    ldp   x2,  x3,  [x17, #48]
    subs  x0,  x0,  x12
    sbcs  x1,  x1,  x13
    sbcs  x2,  x2,  x14
    sbcs  x3,  x3,  x15
    b.cc  .Lftnb_\@
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x29
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x30
.Lftnb_\@:
    m_fwd_mm2_indep
.endm

.macro m_fwd_y_dp0_pos
    ldr   x24, [x28, #248]
    ld64b x8,  [x24]
    ldp   x24, x25, [x28, #256]
    ldp   x26, x27, [x28, #272]
    m_tau0_reg x24, xzr, xzr
    m_tau0_reg x25, x16, x17
    m_tau0_reg x26, x16, x17
    m_tau0_reg x27, x16, x17
    m_fwd_tail_pos
    add   x28, x28, #384
.endm

.macro m_fwd_y_dp0_neg
    ldr   x24, [x28, #248]
    ld64b x8,  [x24]
    ldp   x24, x25, [x28, #256]
    ldp   x26, x27, [x28, #272]
    m_tau0_reg x24, xzr, xzr
    m_tau0_reg x25, x16, x17
    m_tau0_reg x26, x16, x17
    m_tau0_reg x27, x16, x17
    m_fwd_tail_neg
    add   x28, x28, #384
.endm

.macro m_fwd_y_dp1_pos
    ldr   x24, [x28, #352]
    ld64b x8,  [x24]
    ldp   x24, x25, [x28, #320]
    ldp   x26, x27, [x28, #336]
    m_tau0_reg x24, xzr, xzr
    m_tau0_reg x25, x16, x17
    m_tau0_reg x26, x16, x17
    m_tau0_reg x27, x16, x17
    m_fwd_tail_pos
    add   x28, x28, #384
.endm

.macro m_fwd_y_dp1_neg
    ldr   x24, [x28, #352]
    ld64b x8,  [x24]
    ldp   x24, x25, [x28, #320]
    ldp   x26, x27, [x28, #336]
    m_tau0_reg x24, xzr, xzr
    m_tau0_reg x25, x16, x17
    m_tau0_reg x26, x16, x17
    m_tau0_reg x27, x16, x17
    m_fwd_tail_neg
    add   x28, x28, #384
.endm

// 64B-aligned 192B stack frame: [sp,#0..#63]=A_odd slot, [sp,#64..#159]=x19..x30,
//   [sp,#160]=loop_cnt (B_Y/8).
// Inputs: x0..x3=A_even_init, x4=yf_ptr (stride 384B), x5=pref_even_ptr
//   (128B-aligned, pref_odd = pref_even + 8MiB), x6=B_Y/8, x7=&A_odd_init,
//   x20=P1, x21=P3. Outputs: x0..x3=A_even_final, x4..x7=A_odd_final.
.macro m_fwd_prolog
    sub   sp,  sp,  #192
    stp   x19, x20, [sp, #64]
    stp   x21, x22, [sp, #80]
    stp   x23, x24, [sp, #96]
    stp   x25, x26, [sp, #112]
    stp   x27, x28, [sp, #128]
    stp   x29, x30, [sp, #144]
    str   x6,  [sp, #160]
    ldp   x8,  x9,  [x7]
    ldp   x10, x11, [x7, #16]
    stp   x8,  x9,  [sp]
    stp   x10, x11, [sp, #16]
    mov   x29, x20
    mov   x30, x21
    mov   x20, x0
    mov   x21, x1
    mov   x22, x2
    mov   x23, x3
    mov   x28, x4
    mov   x19, x5
.endm

.macro m_fwd_epilog
    mov   x0,  x20
    mov   x1,  x21
    mov   x2,  x22
    mov   x3,  x23
    ldp   x4,  x5,  [sp]
    ldp   x6,  x7,  [sp, #16]
    ldp   x29, x30, [sp, #144]
    ldp   x27, x28, [sp, #128]
    ldp   x25, x26, [sp, #112]
    ldp   x23, x24, [sp, #96]
    ldp   x21, x22, [sp, #80]
    ldp   x19, x20, [sp, #64]
    add   sp,  sp,  #192
    ret
.endm

.global fwd_tau0_dp0_y8_pos_p256
fwd_tau0_dp0_y8_pos_p256:
    m_fwd_prolog
.Lft0p_loop:
.rept 8
    m_fwd_y_dp0_pos
.endr
    ldr   x24, [sp, #160]
    subs  x24, x24, #1
    str   x24, [sp, #160]
    b.ne  .Lft0p_loop
    m_fwd_epilog

.global fwd_tau0_dp0_y8_neg_p256
fwd_tau0_dp0_y8_neg_p256:
    m_fwd_prolog
.Lft0n_loop:
.rept 8
    m_fwd_y_dp0_neg
.endr
    ldr   x24, [sp, #160]
    subs  x24, x24, #1
    str   x24, [sp, #160]
    b.ne  .Lft0n_loop
    m_fwd_epilog

.global fwd_tau0_dp1_y8_pos_p256
fwd_tau0_dp1_y8_pos_p256:
    m_fwd_prolog
.Lft1p_loop:
.rept 8
    m_fwd_y_dp1_pos
.endr
    ldr   x24, [sp, #160]
    subs  x24, x24, #1
    str   x24, [sp, #160]
    b.ne  .Lft1p_loop
    m_fwd_epilog

.global fwd_tau0_dp1_y8_neg_p256
fwd_tau0_dp1_y8_neg_p256:
    m_fwd_prolog
.Lft1n_loop:
.rept 8
    m_fwd_y_dp1_neg
.endr
    ldr   x24, [sp, #160]
    subs  x24, x24, #1
    str   x24, [sp, #160]
    b.ne  .Lft1n_loop
    m_fwd_epilog

// relay_block256_p256 & relay_drain1_p256: PORT_COL -> PORT_ROW (519 insns/256 pkts)
.global relay_block256_p256
relay_block256_p256:
    ldr   x9,  [x20, #64]
    cmp   x9,  #256
    b.cc  .Lrel_done
    ldr   x9,  [x21, #64]
    cmp   x9,  #256
    b.cc  .Lrel_done
.rept 256
    ld64b x0,  [x20]
    st64b x0,  [x21]
.endr
.Lrel_done:
    ret

.global relay_drain1_p256
relay_drain1_p256:
    ldr   x9,  [x20, #64]
    cbz   x9,  .Lrdr_done
    ldr   x9,  [x21, #64]
    cbz   x9,  .Lrdr_done
    ld64b x0,  [x20]
    st64b x0,  [x21]
.Lrdr_done:
    ret

// _home_slow_insert_p256: w0-first S0-occ & linear-probing path (PROBE_CAP=512, zero x18)
// HT lives at [2^64-1PiB, 2^64) = [0xFFFC000000000000, 0xFFFFFFFFFFFFFFC0]:
//   x26 = 0xFFFFFFFFFFFFFFC0 (~63) -> bic x8, x26, x4, lsr #14 gives HT_BASE | ((~bkt)<<6)
//   x25 = 0xFFFC000000000000 (HT_BASE) -> add x8, x8, #64; orr x8, x8, x25 wraps branchlessly
//   x22 = 1 << 21 (poff step for N_S=2^85, g2_bits=21)
//   x24 = ((dst_col + 512) << 21) mod 2^64 (PROBE_CAP stop sentinel)
//   Stage-1 w0 tol = +-1522 (#1522/#3044 <= 4095); Stage-2 w2 tol = +-118 (#118/#236).
// Packet: [x0=w0, x1=w2=((dst_col+poff)<<21)|guard2, x2=src_step_lo,
//          x3=src_node_hi (bit 63=1 ALWAYS -> nonzero occupancy tag),
//          x4=w1=(bkt<<20)|guard1, x5=g5, x6=g6, x7=0]
_home_slow_insert_p256:
    sub   x9,  x0,  x10
    add   x9,  x9,  #1522
    cmp   x9,  #3044
    b.hi  .Lhs_s1_chk
_home_slow_s0_w0hit_p256:
    sub   x9,  x1,  x11
    add   x9,  x9,  #118
    cmp   x9,  #236
    b.hi  .Lhs_s1_chk
    cmp   x27, x28
    b.cs  .Lhs_s1_chk
    stp   x0,  x1,  [x27]
    stp   x2,  x3,  [x27, #16]
    stp   x10, x11, [x27, #32]
    stp   x12, x13, [x27, #48]
    add   x27, x27, #64
.Lhs_s1_chk:
    cbnz  x17, _home_slow_s1_p256
    stp   x0,  x1,  [x8, #32]
    stp   x2,  x3,  [x8, #48]
    ret
_home_slow_s1_p256:
    sub   x9,  x0,  x14
    add   x9,  x9,  #1522
    cmp   x9,  #3044
    b.hi  .Lhs_adv
    sub   x9,  x1,  x15
    add   x9,  x9,  #118
    cmp   x9,  #236
    b.hi  .Lhs_adv
    cmp   x27, x28
    b.cs  .Lhs_adv
    stp   x0,  x1,  [x27]
    stp   x2,  x3,  [x27, #16]
    stp   x14, x15, [x27, #32]
    stp   x16, x17, [x27, #48]
    add   x27, x27, #64
.Lhs_adv:
    add   x8,  x8,  #64
    orr   x8,  x8,  x25
    add   x1,  x1,  x22
    eor   x9,  x1,  x24
    cmp   x9,  x22
    b.cc  .Lhs_done
    ld64b x10, [x8]
    cbnz  x13, _home_slow_insert_p256
    st64b x0,  [x8]
.Lhs_done:
    ret

// home_block256_p256 & home_drain1_p256: 5-insn/pkt bic + x7=0 st64b (1286 fast/256 pkts)
// with inlined 7-insn S0-occ/S1-empty fast path per packet.
.macro m_hp_body idx
    ld64b x0,  [x21]
    bic   x8,  x26, x4, lsr #14
    ld64b x10, [x8]
    cbnz  x13, .Lhb_s\idx
    st64b x0,  [x8]
.Lhb_r\idx:
.endm
.macro m_hp_stub idx
.Lhb_s\idx:
    sub   x9,  x0,  x10
    add   x9,  x9,  #1522
    cmp   x9,  #3044
    b.ls  .Lhb_c\idx
    cbnz  x17, .Lhb_p\idx
    stp   x0,  x1,  [x8, #32]
    stp   x2,  x3,  [x8, #48]
    b     .Lhb_r\idx
.Lhb_c\idx:
    bl    _home_slow_s0_w0hit_p256
    b     .Lhb_r\idx
.Lhb_p\idx:
    bl    _home_slow_s1_p256
    b     .Lhb_r\idx
.endm
.macro m_hp_b8 i0, i1, i2, i3, i4, i5, i6, i7
    m_hp_body \i0
    m_hp_body \i1
    m_hp_body \i2
    m_hp_body \i3
    m_hp_body \i4
    m_hp_body \i5
    m_hp_body \i6
    m_hp_body \i7
.endm
.macro m_hp_s8 i0, i1, i2, i3, i4, i5, i6, i7
    m_hp_stub \i0
    m_hp_stub \i1
    m_hp_stub \i2
    m_hp_stub \i3
    m_hp_stub \i4
    m_hp_stub \i5
    m_hp_stub \i6
    m_hp_stub \i7
.endm

.global home_block256_p256
home_block256_p256:
    ldr   x9,  [x21, #128]
    cmp   x9,  #256
    b.cc  .Lhb256_early
    mov   x29, x30
    m_hp_b8 0,   1,   2,   3,   4,   5,   6,   7
    m_hp_b8 8,   9,   10,  11,  12,  13,  14,  15
    m_hp_b8 16,  17,  18,  19,  20,  21,  22,  23
    m_hp_b8 24,  25,  26,  27,  28,  29,  30,  31
    m_hp_b8 32,  33,  34,  35,  36,  37,  38,  39
    m_hp_b8 40,  41,  42,  43,  44,  45,  46,  47
    m_hp_b8 48,  49,  50,  51,  52,  53,  54,  55
    m_hp_b8 56,  57,  58,  59,  60,  61,  62,  63
    m_hp_b8 64,  65,  66,  67,  68,  69,  70,  71
    m_hp_b8 72,  73,  74,  75,  76,  77,  78,  79
    m_hp_b8 80,  81,  82,  83,  84,  85,  86,  87
    m_hp_b8 88,  89,  90,  91,  92,  93,  94,  95
    m_hp_b8 96,  97,  98,  99,  100, 101, 102, 103
    m_hp_b8 104, 105, 106, 107, 108, 109, 110, 111
    m_hp_b8 112, 113, 114, 115, 116, 117, 118, 119
    m_hp_b8 120, 121, 122, 123, 124, 125, 126, 127
    m_hp_b8 128, 129, 130, 131, 132, 133, 134, 135
    m_hp_b8 136, 137, 138, 139, 140, 141, 142, 143
    m_hp_b8 144, 145, 146, 147, 148, 149, 150, 151
    m_hp_b8 152, 153, 154, 155, 156, 157, 158, 159
    m_hp_b8 160, 161, 162, 163, 164, 165, 166, 167
    m_hp_b8 168, 169, 170, 171, 172, 173, 174, 175
    m_hp_b8 176, 177, 178, 179, 180, 181, 182, 183
    m_hp_b8 184, 185, 186, 187, 188, 189, 190, 191
    m_hp_b8 192, 193, 194, 195, 196, 197, 198, 199
    m_hp_b8 200, 201, 202, 203, 204, 205, 206, 207
    m_hp_b8 208, 209, 210, 211, 212, 213, 214, 215
    m_hp_b8 216, 217, 218, 219, 220, 221, 222, 223
    m_hp_b8 224, 225, 226, 227, 228, 229, 230, 231
    m_hp_b8 232, 233, 234, 235, 236, 237, 238, 239
    m_hp_b8 240, 241, 242, 243, 244, 245, 246, 247
    m_hp_b8 248, 249, 250, 251, 252, 253, 254, 255
    mov   x30, x29
.Lhb256_early:
    ret
    m_hp_s8 0,   1,   2,   3,   4,   5,   6,   7
    m_hp_s8 8,   9,   10,  11,  12,  13,  14,  15
    m_hp_s8 16,  17,  18,  19,  20,  21,  22,  23
    m_hp_s8 24,  25,  26,  27,  28,  29,  30,  31
    m_hp_s8 32,  33,  34,  35,  36,  37,  38,  39
    m_hp_s8 40,  41,  42,  43,  44,  45,  46,  47
    m_hp_s8 48,  49,  50,  51,  52,  53,  54,  55
    m_hp_s8 56,  57,  58,  59,  60,  61,  62,  63
    m_hp_s8 64,  65,  66,  67,  68,  69,  70,  71
    m_hp_s8 72,  73,  74,  75,  76,  77,  78,  79
    m_hp_s8 80,  81,  82,  83,  84,  85,  86,  87
    m_hp_s8 88,  89,  90,  91,  92,  93,  94,  95
    m_hp_s8 96,  97,  98,  99,  100, 101, 102, 103
    m_hp_s8 104, 105, 106, 107, 108, 109, 110, 111
    m_hp_s8 112, 113, 114, 115, 116, 117, 118, 119
    m_hp_s8 120, 121, 122, 123, 124, 125, 126, 127
    m_hp_s8 128, 129, 130, 131, 132, 133, 134, 135
    m_hp_s8 136, 137, 138, 139, 140, 141, 142, 143
    m_hp_s8 144, 145, 146, 147, 148, 149, 150, 151
    m_hp_s8 152, 153, 154, 155, 156, 157, 158, 159
    m_hp_s8 160, 161, 162, 163, 164, 165, 166, 167
    m_hp_s8 168, 169, 170, 171, 172, 173, 174, 175
    m_hp_s8 176, 177, 178, 179, 180, 181, 182, 183
    m_hp_s8 184, 185, 186, 187, 188, 189, 190, 191
    m_hp_s8 192, 193, 194, 195, 196, 197, 198, 199
    m_hp_s8 200, 201, 202, 203, 204, 205, 206, 207
    m_hp_s8 208, 209, 210, 211, 212, 213, 214, 215
    m_hp_s8 216, 217, 218, 219, 220, 221, 222, 223
    m_hp_s8 224, 225, 226, 227, 228, 229, 230, 231
    m_hp_s8 232, 233, 234, 235, 236, 237, 238, 239
    m_hp_s8 240, 241, 242, 243, 244, 245, 246, 247
    m_hp_s8 248, 249, 250, 251, 252, 253, 254, 255

.global home_drain1_p256
home_drain1_p256:
    ldr   x9,  [x21, #128]
    cbz   x9,  .Lhd1_done
    mov   x29, x30
    ld64b x0,  [x21]
    bic   x8,  x26, x4, lsr #14
    ld64b x10, [x8]
    cbnz  x13, .Lhd1_slow
    st64b x0,  [x8]
    mov   x30, x29
.Lhd1_done:
    ret
.Lhd1_slow:
    bl    _home_slow_insert_p256
    mov   x30, x29
    ret

// zero_ht_block64_p256: 64x-unrolled 2048B DC ZVA (DCZID_EL0.BS=9, 130 insns/128 KiB)
.global zero_ht_block64_p256
zero_ht_block64_p256:
.Lzva64_loop:
.rept 64
    dc    zva, x0
    add   x0,  x0,  #2048
.endr
    subs  x1,  x1,  #1
    b.ne  .Lzva64_loop
    ret

// zero_ht_block64_256b_p256: 64x-unrolled 256B DC ZVA (DCZID_EL0.BS=6, 130 insns/16 KiB)
.global zero_ht_block64_256b_p256
zero_ht_block64_256b_p256:
.Lzva256_loop:
.rept 64
    dc    zva, x0
    add   x0,  x0,  #256
.endr
    subs  x1,  x1,  #1
    b.ne  .Lzva256_loop
    ret

// ypipe_fwd8_p256: 8x-unrolled 6-pkt contiguous 384B Y_CTX recv/store/fwd (193 insns / 8 Y).
// Contiguous 384B Y_CTX layout (6 x 64B lines):
//   Line 0 (+0..+63):    x_Y[0..3] (+0..+31), t2_ef[0] (+32..+63)
//   Line 1 (+64..+127):  t2_ef[1] (+64..+95), t2_ef[2] (+96..+127)
//   Line 2 (+128..+191): t2_ef[3] (+128..+159), t2_ef[4] (+160..+191)
//   Line 3 (+192..+255): g_11[0..6] (+192..+247), dp0_ptr[4] (+248)
//   Line 4 (+256..+319): dp0_ptrs[0..3] (+256..+287; +272..+287 overwritten post-fwd by
//                        prep_y_step with src_step_lo,src_node_hi), g_1[0..2] (+288..+311), 0 (+312)
//   Line 5 (+320..+383): dp1_ptrs[0..4] (+320..+359), spare 0 (+360..+383)
.global ypipe_fwd8_p256
ypipe_fwd8_p256:
.rept 48
    ld64b x10, [x0]
    st64b x10, [x1]
    st64b x10, [x2]
    add   x1,  x1,  #64
.endr
    ret

// seed_fwd_p256: 128B (2-line) cohort segment-seed distribution along YPIPE chain.
.global seed_fwd_p256
seed_fwd_p256:
    ld64b x8,  [x0]
    cbz   x3,  .Lsf_f0
    st64b x8,  [x1]
.Lsf_f0:
    cbz   x4,  .Lsf_p1
    st64b x8,  [x2]
.Lsf_p1:
    ld64b x8,  [x0]
    cbz   x3,  .Lsf_f1
    add   x1,  x1,  #64
    st64b x8,  [x1]
.Lsf_f1:
    cbz   x4,  .Lsf_done
    st64b x8,  [x2]
.Lsf_done:
    ret

// Payload-carrying binary-tree OR-barrier & R4 scalar extraction on PORT_BAR (zero x18).
.global bar_quiesce_p256
bar_quiesce_p256:
    cbz   x3,  .Lbar_send
.Lbar_loop:
    ld64b x8,  [x0]
    cbnz  x2,  .Lbar_next
    cbz   x8,  .Lbar_next
    mov   x2,  x8
    mov   x4,  x9
    mov   x5,  x10
    mov   x6,  x11
    mov   x7,  x12
.Lbar_next:
    subs  x3,  x3,  #1
    b.ne  .Lbar_loop
.Lbar_send:
    mov   x8,  x2
    mov   x9,  x4
    mov   x10, x5
    mov   x11, x6
    mov   x12, x7
    mov   x13, xzr
    mov   x14, xzr
    mov   x15, xzr
    st64b x8,  [x1]
    mov   x0,  x2
    ret

// 5-window table-build step kernels (zero x18, measured live by ledger.py)
.macro m_add_mod_p r0, r1, r2, r3, b0, b1, b2, b3
    adds  \r0, \r0, \b0
    adcs  \r1, \r1, \b1
    adcs  \r2, \r2, \b2
    adcs  \r3, \r3, \b3
    b.cc  .Lamp_c0_\@
    adds  \r0, \r0, #1
    sbcs  \r1, \r1, x20
    sbcs  \r2, \r2, xzr
    sbc   \r3, \r3, x21
    b     .Lamp_dn_\@
.Lamp_c0_\@:
    adds  x16, \r0, #1
    sbcs  x17, \r1, x20
    sbcs  x22, \r2, xzr
    sbcs  x23, \r3, x21
    csel  \r0, x16, \r0, cs
    csel  \r1, x17, \r1, cs
    csel  \r2, x22, \r2, cs
    csel  \r3, x23, \r3, cs
.Lamp_dn_\@:
.endm

// build_c1_step_p256: writes L[0..2] at [+40, +48, +56] for 1-insn ld64b x10, [x23]
.global build_c1_step_p256
build_c1_step_p256:
.Lbc1_loop:
    str   x1,  [x24, #40]
    stp   x2,  x3,  [x24, #48]
    adds  x0,  x0,  x4
    adcs  x1,  x1,  x5
    adcs  x2,  x2,  x6
    adc   x3,  x3,  x7
    add   x24, x24, #64
    subs  x19, x19, #1
    b.ne  .Lbc1_loop
    ret

// build_comb_step_p256: writes [L0,L1, z0..z3, L2,0] for 1-insn ld64b x6, [x26]
// Inputs: x0..x3=z, x4..x7=dz, x8..x11=L256, x12..x15=dL256, x24=dst, x25=stride (64 for w0..w3, 128 for w4), x19=cnt
.global build_comb_step_p256
build_comb_step_p256:
.Lbcb_loop:
    stp   x9,  x10, [x24]
    stp   x0,  x1,  [x24, #16]
    stp   x2,  x3,  [x24, #32]
    str   x11, [x24, #48]
    m_add_mod_p x0, x1, x2, x3, x4, x5, x6, x7
    adds  x8,  x8,  x12
    adcs  x9,  x9,  x13
    adcs  x10, x10, x14
    adc   x11, x11, x15
    add   x24, x24, x25
    subs  x19, x19, #1
    b.ne  .Lbcb_loop
    ret

// build_tau0_step_p256: x0..x3=a, x4..x7=b, x8..x11=da, x12..x15=db, x24=dst (128B stride), x19=cnt
.global build_tau0_step_p256
build_tau0_step_p256:
.Lbt0_loop:
    st64b x0,  [x24]
    m_add_mod_p x0, x1, x2, x3, x8, x9, x10, x11
    m_add_mod_p x4, x5, x6, x7, x12, x13, x14, x15
    add   x24, x24, #128
    subs  x19, x19, #1
    b.ne  .Lbt0_loop
    ret

// build_qr_c2_step_p256: writes [L0,L1,L2,0,0,0,0,0] at 64B stride (10 insns/entry)
.global build_qr_c2_step_p256
build_qr_c2_step_p256:
.Lbqc2_loop:
    stp   x1,  x2,  [x24]
    stp   x3,  xzr, [x24, #16]
    adds  x0,  x0,  x4
    adcs  x1,  x1,  x5
    adcs  x2,  x2,  x6
    adc   x3,  x3,  x7
    add   x24, x24, #64
    subs  x19, x19, #1
    b.ne  .Lbqc2_loop
    ret

// Helper macro: (a0..a3, ar) = (a0..a3, ar) + (b0..b3, br) mod P (P = 11*Q_P + 5),
// with Q_P[0..3] at [sp, #144..#175] (callee frame +64B). Clobbers x9, x14..x17, b0..b3.
.macro m_q11_add_modp a0, a1, a2, a3, ar, b0, b1, b2, b3, br
    add   \ar, \ar, \br
    cmp   \ar, #11
    b.cc  .Lq11_nr_\@
    sub   \ar, \ar, #11
    adds  \a0, \a0, #1
    adcs  \a1, \a1, xzr
    adcs  \a2, \a2, xzr
    adc   \a3, \a3, xzr
.Lq11_nr_\@:
    adds  \a0, \a0, \b0
    adcs  \a1, \a1, \b1
    adcs  \a2, \a2, \b2
    adc   \a3, \a3, \b3
    ldp   \b0, \b1, [sp, #144]
    ldp   \b2, \b3, [sp, #160]
    subs  x14, \a0, \b0
    sbcs  x15, \a1, \b1
    sbcs  x16, \a2, \b2
    sbcs  x17, \a3, \b3
    b.cc  .Lq11_dn_\@
    orr   x9,  x14, x15
    orr   x9,  x9,  x16
    orr   x9,  x9,  x17
    cbnz  x9,  .Lq11_sp_\@
    cmp   \ar, #5
    b.cc  .Lq11_dn_\@
.Lq11_sp_\@:
    mov   \a0, x14
    mov   \a1, x15
    mov   \a2, x16
    mov   \a3, x17
    subs  \ar, \ar, #5
    b.cs  .Lq11_dn_\@
    add   \ar, \ar, #11
    subs  \a0, \a0, #1
    sbcs  \a1, \a1, xzr
    sbcs  \a2, \a2, xzr
    sbc   \a3, \a3, xzr
.Lq11_dn_\@:
.endm

// build_t6_q11_step_p256: exact 2nd-order finite-diff incremental D=11 quotient-packed
// Toom-6 quadratic table entry builder (zero multiplies; emits [q0..q3, ((L0+64-r)&~0x7f)|r, L1, L2, 0],
// updates (q,r) += (dq,dr) mod P, (dq,dr) += (d2q,d2r) mod P, L += dL, dL += d2L).
// 64B-aligned callee frame [sp,#0..#47]=saved x25..x30; caller args at [sp,#64+off]:
//   [sp_in,#0..#31]=dq[0..3], [sp_in,#32]=dr, [sp_in,#40]=d2r, [sp_in,#48..#79]=d2q[0..3],
//   [sp_in,#80..#111]=Q_P[0..3], [sp_in,#112..#143]=dL[0..3], [sp_in,#144..#175]=d2L[0..3].
.global build_t6_q11_step_p256
build_t6_q11_step_p256:
    sub   sp,  sp,  #64
    stp   x25, x26, [sp]
    stp   x27, x28, [sp, #16]
    stp   x29, x30, [sp, #32]
.Lbt6_loop:
    add   x9,  x6,  #64
    sub   x9,  x9,  x4
    and   x9,  x9,  #0xffffffffffffff80
    orr   x9,  x9,  x4
    stp   x0,  x1,  [x24]
    stp   x2,  x3,  [x24, #16]
    stp   x9,  x7,  [x24, #32]
    stp   x8,  xzr, [x24, #48]
    ldp   x25, x26, [sp, #64]
    ldp   x27, x28, [sp, #80]
    ldp   x29, x30, [sp, #96]
    mov   x10, x25
    mov   x11, x26
    mov   x12, x27
    mov   x13, x28
    m_q11_add_modp x0, x1, x2, x3, x4, x10, x11, x12, x13, x29
    ldp   x10, x11, [sp, #112]
    ldp   x12, x13, [sp, #128]
    m_q11_add_modp x25, x26, x27, x28, x29, x10, x11, x12, x13, x30
    stp   x25, x26, [sp, #64]
    stp   x27, x28, [sp, #80]
    str   x29, [sp, #96]
    ldp   x10, x11, [sp, #176]
    ldp   x12, x13, [sp, #192]
    adds  x5,  x5,  x10
    adcs  x6,  x6,  x11
    adcs  x7,  x7,  x12
    adc   x8,  x8,  x13
    ldp   x14, x15, [sp, #208]
    ldp   x16, x17, [sp, #224]
    adds  x10, x10, x14
    adcs  x11, x11, x15
    adcs  x12, x12, x16
    adc   x13, x13, x17
    stp   x10, x11, [sp, #176]
    stp   x12, x13, [sp, #192]
    add   x24, x24, #64
    subs  x19, x19, #1
    b.ne  .Lbt6_loop
    ldp   x29, x30, [sp, #32]
    ldp   x27, x28, [sp, #16]
    ldp   x25, x26, [sp]
    add   sp,  sp,  #64
    ret
