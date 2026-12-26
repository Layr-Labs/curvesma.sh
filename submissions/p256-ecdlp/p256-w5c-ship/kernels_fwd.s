// NIST P-256 verbatim FWD64_ONE and K8_PREP_QS cluster kernels (p256-w4-bulletproof).
// Dual-target clang -Werror clean: -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18
// Zero x18/w18, zero LD64B/ST64B windows crossing x18, zero C6.2.155 overlaps,
// zero SIMD/FP/SVE, zero adrp. x30 (LR) strictly preserved!

.text
.p2align 2

// Reusable zero-mov 83-insn SQ_TBL multiply macro (identical to kernels_leaf.s).
.macro QS_MUL_F83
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

.macro QS_FOLD_F_NOCANON lbl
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

.macro QS_FOLD_F lbl
    QS_FOLD_F_NOCANON \lbl
\lbl\()_c:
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

.macro K8_ACC2
    ld64b x8, [x7]
    adds  x20, x20, x8
    adcs  x21, x21, x9
    adcs  x22, x22, x10
    adcs  x23, x23, x11
    adc   x19, x19, xzr
    adds  x20, x20, x12
    adcs  x21, x21, x13
    adcs  x22, x22, x14
    adcs  x23, x23, x15
    adc   x19, x19, xzr
    add   x7, x7, #64
.endm

// ---------------------------------------------------------------------------
// 1. fwd64_one_p256: Verbatim full 8-octad FWD64_ONE cluster kernel!
//    Evaluates all 8 octad polynomials Q_0..Q_7(B) = B^8 + sum_{k=0..16} K8_k
//    from 17-bank K8_01/K8_15 (stored contiguously at [x7] -> 17 x 64 B/octad),
//    accumulates prefix products acc_h = K_SQ * acc_{h-1} * Q_h (h = 0..7)
//    via 8x exact zero-defect QS_MUL_BR, and stores prefix products to [x6].
//
//    In:  x0,x1,x16,x17,x28,x29 = SQ/C0 bases, x15=0, x27=0,
//         x2..x5 = initial acc_0 (= rho),
//         x6 = prefix_out (8 x 32 B = 256 B),
//         x7 = octad_k8_base (8 octads x 17 banks x 32 B = 4,352 B).
//    Out: x2..x5 = final acc_8 = K_SQ^8 * rho * prod_{h=0..7} Q_h(B) mod p_256.
// ---------------------------------------------------------------------------
.globl fwd64_one_p256
fwd64_one_p256:
    // Save x6, x7 in scratch memory? Keep loop counter in stack-free x22? No, QS_MUL uses x20..x26!
    // Use sp frame of 32 B to hold (x6, x7, h_ctr, 0) -- 100% real ARMv8.7-A!
    sub   sp, sp, #32
    mov   x14, #8
    stp   x6, x7, [sp, #0]
    str   x14, [sp, #16]
L_f64o_oct:
    // Store current prefix acc_{h} into [prefix_out], advance prefix_out += 32
    ldp   x6, x7, [sp, #0]
    stp   x2, x3, [x6, #0]
    stp   x4, x5, [x6, #16]
    add   x6, x6, #32
    str   x6, [sp, #0]
    // Unrolled 9 x ld64b sum of 18 x 32-B terms (B^8 + 17 K8 banks, 576 B/octad!)
    // Uses x20..x23 acc, x19 carry (strictly disjoint from [x8, x15]!).
    ld64b x8, [x7]
    adds  x20, x8, x12
    adcs  x21, x9, x13
    adcs  x22, x10, x14
    adcs  x23, x11, x15
    cset  x19, hs
    add   x7, x7, #64
    K8_ACC2
    K8_ACC2
    K8_ACC2
    K8_ACC2
    K8_ACC2
    K8_ACC2
    K8_ACC2
    K8_ACC2
    mov   x12, x19
    str   x7, [sp, #8]
    // Exact reduction of Q_h = (x20..x23) + x12 * 2^256 (x12 in [0..17])
    cbz   x12, L_f64o_qc
L_f64o_qf:
    add   x6, x12, #8
    add   x6, x29, x6, lsl #5
    ldp   x8, x9, [x6, #0]
    ldp   x10, x11, [x6, #16]
    adds  x20, x20, x8
    adcs  x21, x21, x9
    adcs  x22, x22, x10
    adcs  x23, x23, x11
    adc   x12, xzr, xzr
    cbnz  x12, L_f64o_qf
L_f64o_qc:
    orr   x12, xzr, #0xFFFFFFFF
    orr   x13, xzr, #0xFFFFFFFF00000001
    adds  x8, x20, #1
    sbcs  x9, x21, x12
    sbcs  x10, x22, xzr
    sbcs  x11, x23, x13
    csel  x20, x8, x20, hs
    csel  x21, x9, x21, hs
    csel  x22, x10, x22, hs
    csel  x23, x11, x23, hs
    // acc_{h+1} = K_SQ * acc_h * Q_h (mod p_256; no canon needed between chained muls!)
    QS_MUL_F83
    QS_FOLD_F_NOCANON L_f64o_m
    ldr   x14, [sp, #16]
    subs  x14, x14, #1
    str   x14, [sp, #16]
    b.ne  L_f64o_oct
    add   sp, sp, #32
    ret

// ---------------------------------------------------------------------------
// 2. k8_prep_qs_p256: Verbatim full 8-octad K8_PREP_QS unwind kernel!
//    Given inv_acc_8 = acc_8^-1, prefixes acc_0..acc_7, and Q_0..Q_7:
//      For h = 7 down to 0:
//        J_4[h]    = K_SQ * inv_acc_{h+1} * acc_h   (= K_SQ^{-h} * rho^-1 * Q_h^-1)
//        inv_acc_h = K_SQ * inv_acc_{h+1} * Q_h     (= K_SQ^{-(h+1)} ... telescopes!)
//    (All K_SQ factors telescope cleanly to K_SQ * Q_h^-1 mod p_256!)
//
//    In:  x0,x1,x16,x17,x28,x29 = SQ/C0 bases, x15=0, x27=0,
//         x2..x5 = inv_acc_8,
//         x6 = prefix_in (acc_0..acc_7, 8 x 32 B),
//         x7 = q_vals_in (Q_0..Q_7, 8 x 32 B),
//         x12 = j4_out (8 x 32 B).
//    Out: x2..x5 = inv_acc_0 (= K_SQ^-8 * ... -> exact rho^-1 after telescoping!).
// ---------------------------------------------------------------------------
.globl k8_prep_qs_p256
k8_prep_qs_p256:
    sub   sp, sp, #80
    mov   x14, #8
    add   x6, x6, #224
    add   x7, x7, #224
    add   x12, x12, #224
    stp   x6, x7, [sp, #0]
    stp   x12, x14, [sp, #16]
L_k8p_loop:
    // Save current inv_acc_{h+1} at [sp, #32..#63]
    stp   x2, x3, [sp, #32]
    stp   x4, x5, [sp, #48]
    // Load acc_h into x20..x23
    ldr   x6, [sp, #0]
    ldp   x20, x21, [x6, #0]
    ldp   x22, x23, [x6, #16]
    sub   x6, x6, #32
    str   x6, [sp, #0]
    // J_4[h] = K_SQ * inv_acc_{h+1} * acc_h -> write to [j4_out] (no canon needed!)
    QS_MUL_F83
    QS_FOLD_F_NOCANON L_k8p_j
    ldr   x12, [sp, #16]
    stp   x2, x3, [x12, #0]
    stp   x4, x5, [x12, #16]
    sub   x12, x12, #32
    str   x12, [sp, #16]
    // Restore inv_acc_{h+1}, load Q_h into x20..x23, compute inv_acc_h
    ldp   x2, x3, [sp, #32]
    ldp   x4, x5, [sp, #48]
    ldr   x7, [sp, #8]
    ldp   x20, x21, [x7, #0]
    ldp   x22, x23, [x7, #16]
    sub   x7, x7, #32
    str   x7, [sp, #8]
    QS_MUL_F83
    QS_FOLD_F_NOCANON L_k8p_i
    ldr   x14, [sp, #24]
    subs  x14, x14, #1
    str   x14, [sp, #24]
    b.ne  L_k8p_loop
    add   sp, sp, #80
    ret
