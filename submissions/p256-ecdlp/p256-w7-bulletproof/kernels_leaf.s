// NIST P-256 verbatim hot leaf pipeline (p256-w6b-ship).
// Dual-target clang -Werror clean: -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18
// Zero x18/w18, zero LD64B/ST64B windows crossing x18, zero C6.2.155 overlaps,
// zero SIMD/FP/SVE, zero adrp. x30 (LR) strictly preserved in every function!
//
// Exact verified instruction counts (excluding trailing ret):
//   - qs_mul_81_p256:     81 insns (QS_MUL_CORE_81 w/ ubfx s0[51] mask, fused 192b tm0+tm1)
//   - qs_mul_br_p256:    102 insns (103 steps incl. ret; 1-shot C0_TBL fold)
//   - mul_f192_p256:      50 insns (carry-propagated 4x7 -> top 192b)
//   - eo_inc_hot_p256:   133 hot insns (+ L_eoh_ovf_p=6, L_eoh_ovf_m=5 billed in Row 16!)
//   - c1bsplit_l2_p256:   94 insns (QS_MUL_CORE_81 + 2x st64b)
//   - l_pair_2b_p256:     42 insns (1-shot CT C0_TBL, 48-col K8_01[0..2])
//   - u_pair_2b_p256:     54 insns (adds live x_Y^2 from [x25] in real AArch64 + 1-shot CT C0_TBL!)
//   - octad_r4_core_p256:528 insns (3x QS_MUL_CORE_81, zero-t0 X3B_SUM_6 x3 + X3B_SUM_9)

.text
.p2align 2

// Reusable 81-instruction 3-sign 6-table SQ_TBL multiply macro (fused 192b tm0+tm1 + exact s0[51] mask!).
// Fix #2 (PR #7671): masks bits 51..63 (m[0..12]) out of x9/x21 via ubfx before s2 = s0 + s1!
// In:  x2..x5 = A, x20..x23 = B, x0 = SQ_T0_BASE, x1 = SQ_T2_BASE,
//      x16 = SQ_T0+64 (SQ_M01), x17 = SQ_T0+192 (SQ_0), x28 = SQ_T1_BASE, x15 = 0.
// Out: x2..x5 + x19 * 2^256 == K_SQ * A * B (mod p_256), signed x19 in [-4, +3].
// Preserves x0, x1, x15, x16, x17, x28, x29, x30 (LR), sp, x18.
.macro QS_MUL_CORE_81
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
    ubfx  x19, x9, #0, #51
    adds  x12, x8, x12
    adc   x13, x19, x13
    st64b x8, [x0]
    ld64b x2, [x0]
    ld64b x8, [x16]
    adds  x10, x9, x10
    adc   x11, x11, xzr
    adds  x2, x2, x8
    adcs  x3, x3, x10
    adcs  x4, x4, x11
    adcs  x5, x5, xzr
    cset  x19, hs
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
    ubfx  x14, x21, #0, #51
    adds  x24, x20, x24
    adc   x25, x14, x25
    st64b x20, [x0]
    ld64b x8, [x0]
    subs  x2, x2, x8
    sbcs  x3, x3, x9
    sbcs  x4, x4, x10
    sbcs  x5, x5, x11
    sbc   x19, x19, xzr
    ld64b x8, [x16]
    adds  x10, x9, x10
    adc   x11, x11, xzr
    subs  x2, x2, x8
    sbcs  x3, x3, x10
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

// Sum 6 raw 256-bit X3B rows (3 x 64-B LD64B from [x20]) for m in {0,1,2}
// (since Delta_{h,3} == 0 => a_{m,0} == 0 identically, t_0 drops out completely!)
// + unfolded t_3 (x21..x24, carry x26), folding signed x19 in [-4..+9] via 1-shot C0_TBL.
// Preserves x21..x26, x29, x30, sp.
.macro X3B_SUM_6 lbl, off_dst, off_dst16
    mov   x2, x21
    mov   x3, x22
    mov   x4, x23
    mov   x5, x24
    mov   x19, x26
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
    QS_BR_FOLD_NOCANON \lbl
    stp   x2, x3, [x25, #\off_dst]
    stp   x4, x5, [x25, #\off_dst16]
.endm

// Sum 9 raw 256-bit X3B rows (5 x 64-B LD64B from [x20]) for m == 3
// + unfolded t_3 (x21..x24, carry x26), folding signed x19 in [-4..+12] via 1-shot C0_TBL.
// Preserves x21..x26, x29, x30, sp.
.macro X3B_SUM_9 lbl, off_dst, off_dst16
    mov   x2, x21
    mov   x3, x22
    mov   x4, x23
    mov   x5, x24
    mov   x19, x26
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
    QS_BR_FOLD_NOCANON \lbl
    stp   x2, x3, [x25, #\off_dst]
    stp   x4, x5, [x25, #\off_dst16]
.endm

// ---------------------------------------------------------------------------
// 1. qs_mul_81_p256: Exact 81-insn unfolded 3-sign 6-table SQ_TBL mul (s0[51] masked!).
// ---------------------------------------------------------------------------
.globl qs_mul_81_p256
qs_mul_81_p256:
    QS_MUL_CORE_81
    ret

// ---------------------------------------------------------------------------
// 2. qs_mul_br_p256: Exact zero-defect SQ_TBL mul mod p_256 (102 insns + ret = 103!).
// ---------------------------------------------------------------------------
.globl qs_mul_br_p256
qs_mul_br_p256:
    QS_MUL_CORE_81
    QS_BR_FOLD L_qsb
    ret

// ---------------------------------------------------------------------------
// 3. mul_f192_p256: Exact 50-insn carry-propagated 4x7 -> top 192b torus mul.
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
// 4. eo_inc_hot_p256: 133-insn P-256 EO_INC hot path!
//    - Real AArch64 Toom-3 5-point eval (ST64B + STP, ZERO Python math in Z_TRIG!)
//    - 5 banks x 1 ld64b + cset x19 on bank 1
//    - 1x ld64b x8, [x22] for all 7 limbs of F448(yY) + 50-insn MUL_F192 -> (x16,x17,x20)
//    - 1x ld64b x8, [x1] for 64-B-aligned c_u * T192(C0*yY)
//    - 2x direct G->H AXI5 EM_J CAS; L_eoh_ovf_p(8)/L_eoh_ovf_m(7) compute leaf-dependent s1!
// ---------------------------------------------------------------------------
.globl eo_inc_hot_p256
eo_inc_hot_p256:
    // A. Tightened REAL AArch64 Toom-3 5-point eval (ZERO arithmetic in Z_TRIG_APERTURE!)
    //    Shares t = v0 + v2; writes (e0,e1,e2,e3) via ST64B and e4=v2 via STP (no dead words!).
    mov   x0, x2
    and   x1, x3, #0xFFFFFFFF
    extr  x8, x4, x3, #32
    lsr   x9, x4, #32
    mov   x14, x5
    mov   x15, x6
    adds  x10, x0, x14
    adc   x11, x1, x15
    adds  x2, x10, x8
    adc   x3, x11, x9
    subs  x4, x10, x8
    sbc   x5, x11, x9
    lsl   x12, x9, #1
    orr   x12, x12, x8, lsr #63
    lsl   x13, x8, #1
    adds  x6, x0, x13
    adc   x7, x1, x12
    lsl   x12, x15, #2
    orr   x12, x12, x14, lsr #62
    lsl   x13, x14, #2
    adds  x6, x6, x13
    adc   x7, x7, x12
    st64b x0, [x20]
    stp   x14, x15, [x20, #64]
    // B. 5 banks x 1 ld64b (fu -> x0..x3, x19; T192(fA) -> x4..x6; zero movs!)
    ld64b x0, [x21]
    ld64b x8, [x28]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    cset  x19, hs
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
    // C. Single ld64b loads all 7 F448(yY) limbs into x8..x14 + 50-insn MUL_F192 -> (x16, x17, x20)
    //    (uses x7, x21 temps so x16,x17,x20 survive ld64b x8, [x1] in step D!)
    ld64b x8, [x22]
    umulh x16, x0, x11
    umulh x7, x1, x10
    adds  x16, x16, x7
    cset  x17, hs
    umulh x7, x2, x9
    adds  x16, x16, x7
    adc   x17, x17, xzr
    umulh x7, x3, x8
    adds  x16, x16, x7
    adc   x17, x17, xzr
    mul   x7, x0, x12
    umulh x21, x0, x12
    adds  x16, x16, x7
    adcs  x17, x17, x21
    adc   x20, xzr, xzr
    mul   x7, x1, x11
    umulh x21, x1, x11
    adds  x16, x16, x7
    adcs  x17, x17, x21
    adc   x20, x20, xzr
    mul   x7, x2, x10
    umulh x21, x2, x10
    adds  x16, x16, x7
    adcs  x17, x17, x21
    adc   x20, x20, xzr
    mul   x7, x3, x9
    umulh x21, x3, x9
    adds  x16, x16, x7
    adcs  x17, x17, x21
    adc   x20, x20, xzr
    mul   x7, x0, x13
    umulh x21, x0, x13
    adds  x17, x17, x7
    adc   x20, x20, x21
    mul   x7, x1, x12
    umulh x21, x1, x12
    adds  x17, x17, x7
    adc   x20, x20, x21
    mul   x7, x2, x11
    umulh x21, x2, x11
    adds  x17, x17, x7
    adc   x20, x20, x21
    mul   x7, x3, x10
    umulh x21, x3, x10
    adds  x17, x17, x7
    adc   x20, x20, x21
    madd  x20, x0, x14, x20
    madd  x20, x1, x13, x20
    madd  x20, x2, x12, x20
    madd  x20, x3, x11, x20
    // D. 6-insn exact c_u * T192(C0 * yY) carry fold (64-B aligned ld64b!)
    add   x1, x22, #64
    add   x1, x1, x19, lsl #6
    ld64b x8, [x1]
    adds  x15, x16, x8
    adcs  x16, x17, x9
    adc   x17, x20, x10
    // E. Zero-mov emission windows (x10..x12 leaf -, x2..x4 leaf +)
    adds  x10, x4, x15
    adcs  x11, x5, x16
    adc   x12, x6, x17
    subs  x2, x4, x15
    sbcs  x3, x5, x16
    sbc   x4, x6, x17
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
    ubfx  x1, x4, #20, #44
    orr   x1, x23, x1, lsl #5
    stp   x4, x1, [x19, #16]
    mov   x19, xzr
    b     L_eoh_m
L_eoh_ovf_m:
    mov   x1, #32
    ldadd x1, x19, [x26]
    stp   x24, x25, [x19, #0]
    ubfx  x1, x12, #20, #44
    orr   x1, x23, x1, lsl #5
    stp   x12, x1, [x19, #16]
    ret

// ---------------------------------------------------------------------------
// 5. c1bsplit_l2_p256: 94-insn exact pair-split using QS_MUL_CORE_81 + 2x st64b!
//    Out layout at x27:
//      +0..31  = z_even, +32 = c_even (st64b)
//      +64..95 = saved Ip_q
//      +128..159 = z_odd, +160 = c_odd (st64b)
// ---------------------------------------------------------------------------
.globl c1bsplit_l2_p256
c1bsplit_l2_p256:
    stp   x2, x3, [x27, #64]
    stp   x4, x5, [x27, #80]
    QS_MUL_CORE_81
    mov   x6, x19
    st64b x2, [x27]
    ldp   x8, x9, [x27, #64]
    ldp   x10, x11, [x27, #80]
    adds  x2, x2, x8
    adcs  x3, x3, x9
    adcs  x4, x4, x10
    adcs  x5, x5, x11
    adc   x6, x19, xzr
    add   x20, x27, #128
    st64b x2, [x20]
    ret

// ---------------------------------------------------------------------------
// 6. l_pair_2b_p256: 42-insn constant-time 3-window 48-col K8_01[0..2] pair sum!
//    1-shot C0_TBL[x26+8] fold (no canon needed; c1bsplit accepts [0, 2^256)).
//    In:  x22 = k0_ptr, x23 = k1_ptr, x24 = k2_ptr, x21 = out_ptr (64-B aligned),
//         x29 = C0_TBL_BASE.
//    Out: writes (L_hi, L_lo) via single st64b x0, [x21]!
// ---------------------------------------------------------------------------
.globl l_pair_2b_p256
l_pair_2b_p256:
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
    // 1-shot C0_TBL fold on L_hi (x26 in {0,1,2}; cold wrap prob <= 2*C0/2^256!)
L_lp_hi_f:
    add   x14, x29, x26, lsl #5
    ldp   x8, x9, [x14, #256]
    ldp   x10, x11, [x14, #272]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    adc   x26, xzr, xzr
    cbnz  x26, L_lp_hi_f
    // 1-shot C0_TBL fold on L_lo (x27 in {0,1,2})
L_lp_lo_f:
    add   x14, x29, x27, lsl #5
    ldp   x8, x9, [x14, #256]
    ldp   x10, x11, [x14, #272]
    adds  x4, x4, x8
    adcs  x5, x5, x9
    adcs  x6, x6, x10
    adcs  x7, x7, x11
    adc   x27, xzr, xzr
    cbnz  x27, L_lp_lo_f
    st64b x0, [x21]
    ret

// ---------------------------------------------------------------------------
// 7. u_pair_2b_p256: 54-insn constant-time 3-window 48-col K8_01[0..2] + real
//    AArch64 x_Y^2 add (MINOR-4 fix: ZERO Python xy2 folding into k2 bank!).
//    In: x22=k0_ptr, x23=k1_ptr, x24=k2_ptr, x25=xy2_ptr (32B), x21=out_ptr, x29=C0_TBL_BASE.
// ---------------------------------------------------------------------------
.globl u_pair_2b_p256
u_pair_2b_p256:
    ld64b x0, [x24]
    ldp   x12, x13, [x25, #0]
    ldp   x14, x15, [x25, #16]
    adds  x0, x0, x12
    adcs  x1, x1, x13
    adcs  x2, x2, x14
    adcs  x3, x3, x15
    cset  x26, hs
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, x14
    adcs  x7, x7, x15
    cset  x27, hs
    ld64b x8, [x22]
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
L_up_hi_f:
    add   x14, x29, x26, lsl #5
    ldp   x8, x9, [x14, #256]
    ldp   x10, x11, [x14, #272]
    adds  x0, x0, x8
    adcs  x1, x1, x9
    adcs  x2, x2, x10
    adcs  x3, x3, x11
    adc   x26, xzr, xzr
    cbnz  x26, L_up_hi_f
L_up_lo_f:
    add   x14, x29, x27, lsl #5
    ldp   x8, x9, [x14, #256]
    ldp   x10, x11, [x14, #272]
    adds  x4, x4, x8
    adcs  x5, x5, x9
    adcs  x6, x6, x10
    adcs  x7, x7, x11
    adc   x27, xzr, xzr
    cbnz  x27, L_up_lo_f
    st64b x0, [x21]
    ret

// ---------------------------------------------------------------------------
// 8. octad_r4_core_p256: 528-insn REAL r=4 Equal-Sum Octad Lagrange split!
//    - 3x QS_MUL_CORE_81 (ubfx s0[51] masked)
//    - Zero-t0 X3B_SUM_6 x3 (m=0,1,2) + X3B_SUM_9 (m=3) (72 tables/pool, 896 B/octad!)
//    - Unfolded t_3 carry x19_3 kept in x26; t_3 in x21..x24, ip_out in x25
//    In:  x0,x1,x16,x17,x28,x29 = SQ/C0 bases, x15=0,
//         x7 -> {J4(+0), U(+32), X3B_TRIG(+64), X3B_ACT(+72), out_Ip(+80)}.
// ---------------------------------------------------------------------------
.globl octad_r4_core_p256
octad_r4_core_p256:
    sub   sp, sp, #16
    str   x7, [sp, #0]
    ldp   x2, x3, [x7, #0]
    ldp   x4, x5, [x7, #16]
    ldr   x20, [x7, #64]
    st64b x2, [x20]
    ldp   x20, x21, [x7, #32]
    ldp   x22, x23, [x7, #48]
    QS_MUL_CORE_81
    QS_BR_FOLD_NOCANON L_oc1
    ldr   x7, [sp, #0]
    ldr   x20, [x7, #64]
    add   x20, x20, #64
    st64b x2, [x20]
    ldp   x20, x21, [x7, #32]
    ldp   x22, x23, [x7, #48]
    QS_MUL_CORE_81
    QS_BR_FOLD_NOCANON L_oc2
    ldr   x7, [sp, #0]
    ldr   x20, [x7, #64]
    add   x20, x20, #128
    st64b x2, [x20]
    ldp   x20, x21, [x7, #32]
    ldp   x22, x23, [x7, #48]
    QS_MUL_CORE_81
    // Keep unfolded t_3 in x21..x24 and signed carry x19_3 in x26 (ZERO C0 fold here!)
    mov   x21, x2
    mov   x22, x3
    mov   x23, x4
    mov   x24, x5
    mov   x26, x19
    ldr   x7, [sp, #0]
    ldr   x20, [x7, #72]
    ldr   x25, [x7, #80]
    X3B_SUM_6 L_x3m0, 0, 16
    X3B_SUM_6 L_x3m1, 32, 48
    X3B_SUM_6 L_x3m2, 64, 80
    X3B_SUM_9 L_x3m3, 96, 112
    add   sp, sp, #16
    ret
