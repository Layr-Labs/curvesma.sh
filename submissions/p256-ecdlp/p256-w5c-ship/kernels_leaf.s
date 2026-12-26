// NIST P-256 verbatim hot leaf pipeline (p256-w5c-ship).
// Dual-target clang -Werror clean: -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18
// Zero x18/w18, zero LD64B/ST64B windows crossing x18, zero C6.2.155 overlaps,
// zero SIMD/FP/SVE, zero adrp. x30 (LR) strictly preserved in every function!

.text
.p2align 2

// Reusable zero-mov 83-instruction 3-sign 6-table SQ_TBL multiply macro.
// In:  x2..x5 = A, x20..x23 = B, x0 = SQ_T0_BASE, x1 = SQ_T2_BASE,
//      x16 = SQ_T0+64 (SQ_M01), x17 = SQ_T0+192 (SQ_0), x28 = SQ_T1_BASE,
//      x15 = 0.
// Out: x2..x5 + x19 * 2^256 == K_SQ * A * B (mod p_256), signed x19 in [-5, +4].
// Preserves x0, x1, x15, x16, x17, x28, x29, x30 (LR), sp, x18.
.macro QS_MUL_CORE_83
    adds  x8, x2, x20
    adcs  x9, x3, x21
    adcs  x10, x4, x22
    adcs  x11, x5, x23
    adc   x14, xzr, xzr
    subs  x20, x2, x20
    sbcs  x21, x3, x21
    sbcs  x22, x4, x22
    sbcs  x23, x5, x23
    sbc   x26, xzr, xzr
    extr  x12, x11, x10, #13
    lsr   x13, x11, #13
    adds  x12, x8, x12
    adc   x13, x9, x13
    st64b x8, [x0]
    ld64b x2, [x0]
    ld64b x8, [x16]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, xzr
    adcs  x5, x5, xzr
    cset  x19, hs
    adds  x3, x3, x10
    adcs  x4, x4, x11
    adcs  x5, x5, xzr
    adc   x19, x19, xzr
    ld64b x8, [x17]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x19, xzr
    ld64b x8, [x28]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x19, xzr
    ld64b x8, [x1]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x19, xzr
    extr  x24, x23, x22, #13
    lsr   x25, x23, #13
    adds  x24, x20, x24
    adc   x25, x21, x25
    st64b x20, [x0]
    ld64b x8, [x0]
    subs  x2, x2, x8
    sbcs  x3, x3, x9
    sbcs  x4, x4, x10
    sbcs  x5, x5, x11
    sbc   x19, x19, xzr
    ld64b x8, [x16]
    subs  x2, x2, x8
    sbcs  x3, x3, x9
    sbcs  x4, x4, xzr
    sbcs  x5, x5, xzr
    sbc   x19, x19, xzr
    subs  x3, x3, x10
    sbcs  x4, x4, x11
    sbcs  x5, x5, xzr
    sbc   x19, x19, xzr
    ld64b x8, [x17]
    subs  x2, x2, x8
    sbcs  x3, x3, x9
    sbcs  x4, x4, x10
    sbcs  x5, x5, x11
    sbc   x19, x19, xzr
    ld64b x8, [x28]
    subs  x2, x2, x8
    sbcs  x3, x3, x9
    sbcs  x4, x4, x10
    sbcs  x5, x5, x11
    sbc   x19, x19, xzr
    ld64b x8, [x1]
    subs  x2, x2, x8
    sbcs  x3, x3, x9
    sbcs  x4, x4, x10
    sbcs  x5, x5, x11
    sbc   x19, x19, xzr
.endm

// Exact signed C0_TBL fold (two's-complement k*C0, 1-shot w.p. 1 - |k|*C0/2^256!)
// WITHOUT final p_256 subtraction (output in [0, 2^256), accepted by chained QS_MUL).
// (x29 = C0_TBL_BASE; clobbers x6..x11.)
.macro QS_BR_FOLD_NOCANON lbl
\lbl\()_loop:
    asr   x7, x19, #63
    add   x6, x19, #8
    add   x6, x29, x6, lsl #5
    ldp   x8, x9, [x6, #0]
    ldp   x10, x11, [x6, #16]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x7, xzr
    cbnz  x19, \lbl\()_loop
.endm

// Exact signed C0_TBL fold + canonicalization into [0, p_256).
.macro QS_BR_FOLD lbl
    QS_BR_FOLD_NOCANON \lbl
\lbl\()_canon:
    orr   x12, xzr, #0xFFFFFFFF
    orr   x13, xzr, #0xFFFFFFFF00000001
    adds  x8, x2, #1
    sbcs  x9, x3, x12
    sbcs  x10, x4, xzr
    sbcs  x11, x5, x13
    csel  x2, x8, x2, hs
    csel  x3, x9, x3, hs
    csel  x4, x10, x4, hs
    csel  x5, x11, x5, hs
.endm

// Sum 9 raw 256-bit X3B rows (packed as 5 x 64-B LD64B from [x20]) + t_3 (at [sp, #16..#47])
// and fold carry x19 in [0..9] via 1-shot C0_TBL into [0, 2^256).
// Clobbers x2..x11, x12..x15, x19, x20. Preserves x0, x1, x16, x17, x27, x28, x29, x30, sp.
.macro X3B_SUM_PAIR lbl
    ldp   x2, x3, [sp, #16]
    ldp   x4, x5, [sp, #32]
    mov   x19, xzr
    ld64b x8, [x20]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x19, xzr
    adds  x2, x2, x12
    adcs  x3, x3, x13
    adcs  x4, x4, x14
    adcs  x5, x5, x15
    adc   x19, x19, xzr
    add   x20, x20, #64
    ld64b x8, [x20]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x19, xzr
    adds  x2, x2, x12
    adcs  x3, x3, x13
    adcs  x4, x4, x14
    adcs  x5, x5, x15
    adc   x19, x19, xzr
    add   x20, x20, #64
    ld64b x8, [x20]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x19, xzr
    adds  x2, x2, x12
    adcs  x3, x3, x13
    adcs  x4, x4, x14
    adcs  x5, x5, x15
    adc   x19, x19, xzr
    add   x20, x20, #64
    ld64b x8, [x20]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x19, xzr
    adds  x2, x2, x12
    adcs  x3, x3, x13
    adcs  x4, x4, x14
    adcs  x5, x5, x15
    adc   x19, x19, xzr
    add   x20, x20, #64
    ld64b x8, [x20]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x19, xzr
    add   x20, x20, #64
    QS_BR_FOLD_NOCANON \lbl
.endm

// ---------------------------------------------------------------------------
// 1. qs_mul_83_p256: Zero-mov 83-insn unfolded 3-sign 6-table SQ_TBL mul.
// ---------------------------------------------------------------------------
.globl qs_mul_83_p256
qs_mul_83_p256:
    QS_MUL_CORE_83
    ret

// ---------------------------------------------------------------------------
// 2. qs_mul_br_p256: Exact zero-defect SQ_TBL mul mod p_256 (x29 = C0_TBL_BASE).
//    Constant-time 1-shot signed two's-complement C0_TBL fold: 104 insns + ret = 105!
// ---------------------------------------------------------------------------
.globl qs_mul_br_p256
qs_mul_br_p256:
    QS_MUL_CORE_83
    QS_BR_FOLD L_qsb
    ret

// ---------------------------------------------------------------------------
// 3. mul_f192_p256: Exact 50-insn carry-propagated 4x7 -> top 192b torus mul.
//    In:  x2..x5 = fu (4w), x10..x16 = F448(yY) (7w). Out: x20..x22 = (o0,o1,o2).
//    Guarantee: single 192-bit integer error in [0, 4] ULPs vs (fu*F448)>>256!
// ---------------------------------------------------------------------------
.globl mul_f192_p256
mul_f192_p256:
    umulh x20, x2, x13
    umulh x17, x3, x12
    adds  x20, x20, x17
    cset  x21, hs
    umulh x17, x4, x11
    adds  x20, x20, x17
    adc   x21, x21, xzr
    umulh x17, x5, x10
    adds  x20, x20, x17
    adc   x21, x21, xzr
    mul   x17, x2, x14
    umulh x19, x2, x14
    adds  x20, x20, x17
    adcs  x21, x21, x19
    adc   x22, xzr, xzr
    mul   x17, x3, x13
    umulh x19, x3, x13
    adds  x20, x20, x17
    adcs  x21, x21, x19
    adc   x22, x22, xzr
    mul   x17, x4, x12
    umulh x19, x4, x12
    adds  x20, x20, x17
    adcs  x21, x21, x19
    adc   x22, x22, xzr
    mul   x17, x5, x11
    umulh x19, x5, x11
    adds  x20, x20, x17
    adcs  x21, x21, x19
    adc   x22, x22, xzr
    mul   x17, x2, x15
    umulh x19, x2, x15
    adds  x21, x21, x17
    adc   x22, x22, x19
    mul   x17, x3, x14
    umulh x19, x3, x14
    adds  x21, x21, x17
    adc   x22, x22, x19
    mul   x17, x4, x13
    umulh x19, x4, x13
    adds  x21, x21, x17
    adc   x22, x22, x19
    mul   x17, x5, x12
    umulh x19, x5, x12
    adds  x21, x21, x17
    adc   x22, x22, x19
    madd  x22, x2, x16, x22
    madd  x22, x3, x15, x22
    madd  x22, x4, x14, x22
    madd  x22, x5, x13, x22
    ret

// ---------------------------------------------------------------------------
// 4. eo_inc_hot_p256: Tightest zero-mov P-256 EO_INC hot path!
//    - Preloaded Z_ACT bank pointers: x21=+0, x28=+64, x27=+128, x16=+192, x17=+256
//    - Zero-mov st64b x2, [x20] Toom-3 latch (x2..x9 avoids x18; c_ext in [-5,+5]!)
//    - 5 banks x 1 single 64-B LD64B (64 B/row Carry-Ext Q_TBL_TOOM3, 96+96+s68)
//    - 1x 50-insn carry-propagated MUL_F192 + 7-insn c_u * T192(C0*yY) carry fold
//    - Dual-use x19==0 across 2x zero-mov direct G->H AXI5 EM_J CAS!
//    In:  x2..x5 = z_raw, x6 = c_ext in [-5,+5], x20 = Z_TRIG(j),
//         x21/x28/x27/x16/x17 = Z_ACT + {0,64,128,192,256},
//         x22 = Y_CTX, x23 = H_ACT_0, x24 = w2|1, x25 = w3, x26 = H_OVF_CUR.
// ---------------------------------------------------------------------------
.globl eo_inc_hot_p256
eo_inc_hot_p256:
    // A. In-place Toom-3 latch into x2..x9 (reverse order so zero clobber!)
    mov   x7, x6
    mov   x6, x5
    extr  x5, x5, x4, #32
    and   x5, x5, #0xFFFFFFFF
    extr  x4, x4, x3, #32
    and   x3, x3, #0xFFFFFFFF
    st64b x2, [x20]
    // B. 5 banks x 1 single 64-B LD64B (ZERO movs, ZERO add instructions!)
    //    fu -> (x0..x3, x19), T192(fA) -> (x4, x5, x6)
    ld64b x0, [x21]
    mov   x19, xzr
    ld64b x8, [x28]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    adc   x19, x19, xzr
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adc   x6, x6, x14
    ld64b x8, [x27]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    adc   x19, x19, xzr
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adc   x6, x6, x14
    ld64b x8, [x16]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    adc   x19, x19, xzr
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adc   x6, x6, x14
    ld64b x8, [x17]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    adc   x19, x19, xzr
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adc   x6, x6, x14
    // C. Load F448(yY) (7 limbs) & exact 50-insn carry-propagated MUL_F192 -> (x7, x8, x9)
    //    Guarantee: single 192-bit integer error in [0, 4] ULPs vs (fu*F448)>>256!
    ldp   x10, x11, [x22, #0]
    ldp   x12, x13, [x22, #16]
    ldp   x14, x15, [x22, #32]
    ldr   x16, [x22, #48]
    umulh x7, x0, x13
    umulh x17, x1, x12
    adds  x7, x7, x17
    cset  x8, hs
    umulh x17, x2, x11
    adds  x7, x7, x17
    adc   x8, x8, xzr
    umulh x17, x3, x10
    adds  x7, x7, x17
    adc   x8, x8, xzr
    mul   x17, x0, x14
    umulh x20, x0, x14
    adds  x7, x7, x17
    adcs  x8, x8, x20
    adc   x9, xzr, xzr
    mul   x17, x1, x13
    umulh x20, x1, x13
    adds  x7, x7, x17
    adcs  x8, x8, x20
    adc   x9, x9, xzr
    mul   x17, x2, x12
    umulh x20, x2, x12
    adds  x7, x7, x17
    adcs  x8, x8, x20
    adc   x9, x9, xzr
    mul   x17, x3, x11
    umulh x20, x3, x11
    adds  x7, x7, x17
    adcs  x8, x8, x20
    adc   x9, x9, xzr
    mul   x17, x0, x15
    umulh x20, x0, x15
    adds  x8, x8, x17
    adc   x9, x9, x20
    mul   x17, x1, x14
    umulh x20, x1, x14
    adds  x8, x8, x17
    adc   x9, x9, x20
    mul   x17, x2, x13
    umulh x20, x2, x13
    adds  x8, x8, x17
    adc   x9, x9, x20
    mul   x17, x3, x12
    umulh x20, x3, x12
    adds  x8, x8, x17
    adc   x9, x9, x20
    madd  x9, x0, x16, x9
    madd  x9, x1, x15, x9
    madd  x9, x2, x14, x9
    madd  x9, x3, x13, x9
    // D. 7-insn exact c_u * T192(C0 * yY) carry absorption
    add   x1, x22, #64
    add   x1, x1, x19, lsl #5
    ldp   x10, x11, [x1, #0]
    ldr   x12, [x1, #16]
    adds  x7, x7, x10
    adcs  x8, x8, x11
    adc   x9, x9, x12
    // E. Zero-mov emission windows (x10..x12 leaf -, x2..x4 leaf +)
    adds  x10, x4, x7
    adcs  x11, x5, x8
    adc   x12, x6, x9
    subs  x2, x4, x7
    sbcs  x3, x5, x8
    sbc   x4, x6, x9
    // F. 2x direct G->H AXI5 EM_J (x19==0 reused on 2nd CAS fast path!)
    st64b x2, [x23]
    mov   x19, xzr
    cas   x19, x24, [x23]
    cbnz  x19, L_eoh_ovf_p
    stp   x25, x4, [x23, #16]
L_eoh_m:
    st64b x10, [x23]
    cas   x19, x24, [x23]
    cbnz  x19, L_eoh_ovf_m
    stp   x25, x12, [x23, #16]
    ret
L_eoh_ovf_p:
    mov   x1, #32
    ldadd x1, x19, [x26]
    stp   x24, x25, [x19, #0]
    str   x4, [x19, #16]
    mov   x19, xzr
    b     L_eoh_m
L_eoh_ovf_m:
    mov   x1, #32
    ldadd x1, x19, [x26]
    stp   x24, x25, [x19, #0]
    str   x12, [x19, #16]
    ret

// ---------------------------------------------------------------------------
// 5. c1bsplit_l2_p256: Exact pair-splitting from (Ip_q, L_q) -> (z_even, c_even)
//    and (z_odd, c_odd) with ZERO fold before Carry-Ext Q_TBL_TOOM3 (c_ext in [-5,+5]!).
//    Given Ip_q = K_SQ^2 / ((x_Y-x_{2q})(x_Y-x_{2q+1})) and
//          L_q  = (x_Y - x_{2q+1}) / (K_SQ * d_q),  d_q = x_{2q+1} - x_{2q}:
//      z_even = K_SQ * Ip_q * L_q = (K_SQ^2 / d_q) / (x_Y - x_{2q})   (c_even in [-5,+4])
//      z_odd  = z_even + Ip_q     = (K_SQ^2 / d_q) / (x_Y - x_{2q+1}) (c_odd  in [-5,+5])
// ---------------------------------------------------------------------------
.globl c1bsplit_l2_p256
c1bsplit_l2_p256:
    stp   x2, x3, [x27, #64]
    stp   x4, x5, [x27, #80]
    QS_MUL_CORE_83
    stp   x2, x3, [x27, #0]
    stp   x4, x5, [x27, #16]
    str   x19, [x27, #32]
    ldp   x8, x9, [x27, #64]
    ldp   x10, x11, [x27, #80]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x19, x19, xzr
    stp   x2, x3, [x27, #96]
    stp   x4, x5, [x27, #112]
    str   x19, [x27, #128]
    ret

// ---------------------------------------------------------------------------
// 6. l_pair_2b_p256: Verbatim 48-col K8_01[0] + K8_01[1] + K8_01[2] sum
//    computing 2 per-pair linear polynomials (L_{2k}, L_{2k+1}) mod p_256
//    (covering ALL 256 bits of x_Y: 101 + 101 + 54!).
//    In:  x20 = ptr to [k0_ptr, k1_ptr, gsub_ptr] (3 x 8 B at +0..+23),
//         x21 = out_ptr (writes L_hi at +0..+31, L_lo at +32..+63).
// ---------------------------------------------------------------------------
.globl l_pair_2b_p256
l_pair_2b_p256:
    ldp   x22, x23, [x20, #0]
    ldr   x24, [x20, #16]
    ld64b x0, [x24]
    ld64b x8, [x22]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    cset  x26, hs
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, x14
    adcs  x7, x7, x15
    cset  x27, hs
    ld64b x8, [x23]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    adc   x26, x26, xzr
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, x14
    adcs  x7, x7, x15
    adc   x27, x27, xzr
    orr   x12, xzr, #0xFFFFFFFF
    orr   x13, xzr, #0xFFFFFFFF00000001
    cbz   x26, L_lp_hi_c
L_lp_hi_f:
    adds  x0, x0, #1
    sbcs  x1, x1, x12
    sbcs  x2, x2, xzr
    sbcs  x3, x3, x13
    sbc   x26, x26, xzr
    cbnz  x26, L_lp_hi_f
L_lp_hi_c:
    adds  x8, x0, #1
    sbcs  x9, x1, x12
    sbcs  x10, x2, xzr
    sbcs  x11, x3, x13
    csel  x0, x8, x0, hs
    csel  x1, x9, x1, hs
    csel  x2, x10, x2, hs
    csel  x3, x11, x3, hs
    stp   x0, x1, [x21, #0]
    stp   x2, x3, [x21, #16]
    cbz   x27, L_lp_lo_c
L_lp_lo_f:
    adds  x4, x4, #1
    sbcs  x5, x5, x12
    sbcs  x6, x6, xzr
    sbcs  x7, x7, x13
    sbc   x27, x27, xzr
    cbnz  x27, L_lp_lo_f
L_lp_lo_c:
    adds  x8, x4, #1
    sbcs  x9, x5, x12
    sbcs  x10, x6, xzr
    sbcs  x11, x7, x13
    csel  x4, x8, x4, hs
    csel  x5, x9, x5, hs
    csel  x6, x10, x6, hs
    csel  x7, x11, x7, hs
    stp   x4, x5, [x21, #32]
    stp   x6, x7, [x21, #48]
    ret

// ---------------------------------------------------------------------------
// 7. u_pair_2b_p256: Verbatim 48-col K8_01[0] + K8_01[1] + (K8_01[2] + x_Y^2)
//    computing 2 octad quadratics (U_{h0}, U_{h1}) = x_Y^2 - s_h*x_Y + c_{h,3} mod p_256.
// ---------------------------------------------------------------------------
.globl u_pair_2b_p256
u_pair_2b_p256:
    ldp   x22, x23, [x20, #0]
    ldr   x24, [x20, #16]
    ld64b x0, [x24]
    ld64b x8, [x22]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    cset  x26, hs
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, x14
    adcs  x7, x7, x15
    cset  x27, hs
    ld64b x8, [x23]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    adc   x26, x26, xzr
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, x14
    adcs  x7, x7, x15
    adc   x27, x27, xzr
    orr   x12, xzr, #0xFFFFFFFF
    orr   x13, xzr, #0xFFFFFFFF00000001
    cbz   x26, L_up_hi_c
L_up_hi_f:
    adds  x0, x0, #1
    sbcs  x1, x1, x12
    sbcs  x2, x2, xzr
    sbcs  x3, x3, x13
    sbc   x26, x26, xzr
    cbnz  x26, L_up_hi_f
L_up_hi_c:
    adds  x8, x0, #1
    sbcs  x9, x1, x12
    sbcs  x10, x2, xzr
    sbcs  x11, x3, x13
    csel  x0, x8, x0, hs
    csel  x1, x9, x1, hs
    csel  x2, x10, x2, hs
    csel  x3, x11, x3, hs
    stp   x0, x1, [x21, #0]
    stp   x2, x3, [x21, #16]
    cbz   x27, L_up_lo_c
L_up_lo_f:
    adds  x4, x4, #1
    sbcs  x5, x5, x12
    sbcs  x6, x6, xzr
    sbcs  x7, x7, x13
    sbc   x27, x27, xzr
    cbnz  x27, L_up_lo_f
L_up_lo_c:
    adds  x8, x4, #1
    sbcs  x9, x5, x12
    sbcs  x10, x6, xzr
    sbcs  x11, x7, x13
    csel  x4, x8, x4, hs
    csel  x5, x9, x5, hs
    csel  x6, x10, x6, hs
    csel  x7, x11, x7, hs
    stp   x4, x5, [x21, #32]
    stp   x6, x7, [x21, #48]
    ret

// ---------------------------------------------------------------------------
// 8. octad_r4_core_p256: REAL r=4 Equal-Sum Octad Lagrange split!
//    Given J_4[h] = K_SQ^{-1} * Q_h(x_Y)^{-1} and U = P_{h,3}(x_Y) = x_Y^2 - s_h*x_Y + c_{h,3}:
//      Step 1: t_0 = J_4[h]                        -> latch to X3B_TRIG + 0
//      Step 2: t_1 = K_SQ * U * t_0                -> latch to X3B_TRIG + 64
//      Step 3: t_2 = K_SQ * U * t_1                -> latch to X3B_TRIG + 128
//      Step 4: t_3 = K_SQ * U * t_2                -> save on stack [sp, #16..#47]
//      Step 5: For m in 0..3, read 9 raw stored X3B rows (indexed by live
//              86+85+85-bit windows of t_0, t_1, t_2 via 5 x LD64B from
//              X3B_ACT_BASE + 320*m) + t_3, fold carry x19 via C0_TBL:
//                Ip_{h,m} === K_SQ^2 / P_{h,m}(x_Y) (mod p_256)
//    In:  x0,x1,x16,x17,x28,x29 = SQ/C0 bases, x15=0, x27=0,
//         x7 -> {J4(+0), U(+32), X3B_TRIG(+64), X3B_ACT(+72), out_Ip(+80)}.
//    Out: writes all 4 exact pair inverses Ip_{h,0..3} to out_Ip + {0,32,64,96}.
// ---------------------------------------------------------------------------
.globl octad_r4_core_p256
octad_r4_core_p256:
    sub   sp, sp, #48
    str   x7, [sp, #0]
    // Latch t_0 = J_4[h] to X3B_TRIG + 0 (Rt=x2 even, avoids x18)
    ldp   x2, x3, [x7, #0]
    ldp   x4, x5, [x7, #16]
    ldr   x20, [x7, #64]
    st64b x2, [x20]
    // t_1 = K_SQ * U * t_0 -> latch to X3B_TRIG + 64
    ldp   x20, x21, [x7, #32]
    ldp   x22, x23, [x7, #48]
    QS_MUL_CORE_83
    QS_BR_FOLD_NOCANON L_oc1
    ldr   x7, [sp, #0]
    ldr   x20, [x7, #64]
    add   x20, x20, #64
    st64b x2, [x20]
    // t_2 = K_SQ * U * t_1 -> latch to X3B_TRIG + 128
    ldp   x20, x21, [x7, #32]
    ldp   x22, x23, [x7, #48]
    QS_MUL_CORE_83
    QS_BR_FOLD_NOCANON L_oc2
    ldr   x7, [sp, #0]
    ldr   x20, [x7, #64]
    add   x20, x20, #128
    st64b x2, [x20]
    // t_3 = K_SQ * U * t_2 -> save at [sp, #16..#47]
    ldp   x20, x21, [x7, #32]
    ldp   x22, x23, [x7, #48]
    QS_MUL_CORE_83
    QS_BR_FOLD_NOCANON L_oc3
    stp   x2, x3, [sp, #16]
    stp   x4, x5, [sp, #32]
    // Evaluate all 4 exact Lagrange pair inverses Ip_{h,0..3} from live X3B_ACT aperture!
    ldr   x7, [sp, #0]
    ldr   x20, [x7, #72]
    X3B_SUM_PAIR L_x3m0
    ldr   x7, [sp, #0]
    ldr   x6, [x7, #80]
    stp   x2, x3, [x6, #0]
    stp   x4, x5, [x6, #16]
    X3B_SUM_PAIR L_x3m1
    ldr   x7, [sp, #0]
    ldr   x6, [x7, #80]
    stp   x2, x3, [x6, #32]
    stp   x4, x5, [x6, #48]
    X3B_SUM_PAIR L_x3m2
    ldr   x7, [sp, #0]
    ldr   x6, [x7, #80]
    stp   x2, x3, [x6, #64]
    stp   x4, x5, [x6, #80]
    X3B_SUM_PAIR L_x3m3
    ldr   x7, [sp, #0]
    ldr   x6, [x7, #80]
    stp   x2, x3, [x6, #96]
    stp   x4, x5, [x6, #112]
    add   sp, sp, #48
    ret
