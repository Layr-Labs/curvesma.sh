// NIST P-256 Montgomery batch-inversion and K8 octad-gather kernels (p256-w7-bulletproof).
// Fixes #1 & #4 (PR #7675): real counted AArch64 batch inversion of Q_ALL across CH = 2^21
// Y-values + real AArch64 gathering of all 8*19 contiguous octad-major K8 terms into [x7]!
// Dual-target clang -Werror clean: -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18
// Zero x18/w18, zero SIMD/FP/SVE, zero adrp, zero LD64B/ST64B overlaps. x30 strictly preserved!

.text
.p2align 2

// Reusable 81-instruction 3-sign SQ_TBL mul (ubfx s0[51] masked!) + 1-shot C0_TBL fold.
.macro QS_MUL_B81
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

.macro QS_FOLD_B81 lbl
\lbl\()_l:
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
    cbnz  x19, \lbl\()_l
.endm

// ---------------------------------------------------------------------------
// 1. batch_inv_fwd_step_p256: prefix[k] = K_SQ * prefix[k-1] * Q_ALL[k] -> [x6]
//    In:  x2..x5 = prefix_prev, x20..x23 = Q_ALL[k], x6 = prefix_out ptr,
//         x0,x1,x16,x17,x28,x29 = SQ/C0 bases, x15 = 0.
//    Out: x2..x5 = prefix[k] (also stored to [x6+0..31]).
// ---------------------------------------------------------------------------
.globl batch_inv_fwd_step_p256
batch_inv_fwd_step_p256:
    sub   sp, sp, #16
    str   x6, [sp, #0]
    QS_MUL_B81
    QS_FOLD_B81 L_bif
    ldr   x6, [sp, #0]
    stp   x2, x3, [x6, #0]
    stp   x4, x5, [x6, #16]
    add   sp, sp, #16
    ret

// ---------------------------------------------------------------------------
// 2. batch_inv_bwd_step_p256: 2x QS_MUL_B81 unwinding one Montgomery batch slot!
//    Given acc = K_SQ^{-k-2} * (prod_{i=0..k} Q_ALL[i])^{-1} in x2..x5
//    (for k=K-1, computed by qs_mul_br(inv_prefix_mont, K_SQ^{-2} * R^{-1})!),
//    args at [x7]: +0=prefix[k-1] (1 for k=0), +32=Q_ALL[k], +64=inv_QALL_scaled_out[k].
//    Computes:
//      inv_QALL_scaled[k] = K_SQ * acc * prefix[k-1] = K_SQ^{-1} * Q_ALL[k]^{-1}
//      acc_next           = K_SQ * acc * Q_ALL[k]    = K_SQ^{-(k-1)-2} * prod_{0..k-1}^{-1}
//    Out: x2..x5 = acc_next.
// ---------------------------------------------------------------------------
.globl batch_inv_bwd_step_p256
batch_inv_bwd_step_p256:
    sub   sp, sp, #48
    str   x7, [sp, #0]
    stp   x2, x3, [sp, #16]
    stp   x4, x5, [sp, #32]
    ldp   x20, x21, [x7, #0]
    ldp   x22, x23, [x7, #16]
    QS_MUL_B81
    QS_FOLD_B81 L_bib1
    ldr   x7, [sp, #0]
    stp   x2, x3, [x7, #64]
    stp   x4, x5, [x7, #80]
    ldp   x2, x3, [sp, #16]
    ldp   x4, x5, [sp, #32]
    ldp   x20, x21, [x7, #32]
    ldp   x22, x23, [x7, #48]
    QS_MUL_B81
    QS_FOLD_B81 L_bib2
    add   sp, sp, #48
    ret

// ---------------------------------------------------------------------------
// 3. k8_gather_octad_p256: Gather ALL 8*19 contiguous octad-major 32-B K8 terms
//    into [x6] (640-B 64-B-aligned stride per octad!) in real counted AArch64!
//    Fix #4 (PR #7675): ZERO Python assembly of fwd64_one_p256's [x7] input!
//    In:  x0 = pow_buf (x_Y^1..x_Y^8, standard domain, 256 B)
//         x1 = k8_trig_ap (K8_AP_A latch base: writes x_Y^1..x_Y^7 via 4x ST64B)
//         x2 = k8_act_ap  (K8_AP_C read base: 18 banks x 256 B = 8 octads x 32 B each)
//         x6 = k8_out     (8 x 640 B = 5,120 B, octad-major)
// ---------------------------------------------------------------------------
.globl k8_gather_octad_p256
k8_gather_octad_p256:
    // A. Latch standard-domain x_Y^1..x_Y^7 into K8_AP_A passive-wire bit-slicers (4x ST64B)
    ld64b x8, [x0]
    st64b x8, [x1]
    add   x3, x0, #64
    add   x4, x1, #64
    ld64b x8, [x3]
    st64b x8, [x4]
    add   x3, x0, #128
    add   x4, x1, #128
    ld64b x8, [x3]
    st64b x8, [x4]
    add   x3, x0, #192
    add   x4, x1, #192
    ld64b x8, [x3]
    st64b x8, [x4]
    // B. Write term 0 = x_Y^8 (from [x0 + 224..255]) into all 8 octads [x6 + 640*h + 0..31]
    ldp   x8, x9, [x0, #224]
    ldp   x10, x11, [x0, #240]
    mov   x20, x6
    mov   x21, #8
L_k8g_t8:
    stp   x8, x9, [x20, #0]
    stp   x10, x11, [x20, #16]
    add   x20, x20, #640
    subs  x21, x21, #1
    b.ne  L_k8g_t8
    // C. Gather all 18 banks (K8_01[0..2] + K8_15[0..14]) -> terms 1..18 in octad-major order!
    add   x20, x6, #32
    mov   x21, x2
    mov   x22, #18
L_k8g_bank:
    mov   x23, x20
    ld64b x8, [x21]
    stp   x8, x9, [x23, #0]
    stp   x10, x11, [x23, #16]
    add   x23, x23, #640
    stp   x12, x13, [x23, #0]
    stp   x14, x15, [x23, #16]
    add   x23, x23, #640
    add   x21, x21, #64
    ld64b x8, [x21]
    stp   x8, x9, [x23, #0]
    stp   x10, x11, [x23, #16]
    add   x23, x23, #640
    stp   x12, x13, [x23, #0]
    stp   x14, x15, [x23, #16]
    add   x23, x23, #640
    add   x21, x21, #64
    ld64b x8, [x21]
    stp   x8, x9, [x23, #0]
    stp   x10, x11, [x23, #16]
    add   x23, x23, #640
    stp   x12, x13, [x23, #0]
    stp   x14, x15, [x23, #16]
    add   x23, x23, #640
    add   x21, x21, #64
    ld64b x8, [x21]
    stp   x8, x9, [x23, #0]
    stp   x10, x11, [x23, #16]
    add   x23, x23, #640
    stp   x12, x13, [x23, #0]
    stp   x14, x15, [x23, #16]
    add   x21, x21, #64
    add   x20, x20, #32
    subs  x22, x22, #1
    b.ne  L_k8g_bank
    ret
