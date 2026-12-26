// NIST P-256 verbatim depth-3 binary-tree 19-term FWD64_ONE and K8_PREP_QS (p256-w6b-ship).
// Only 7 fwd + 14 bwd = 21 QS_MUL_F81 calls (ubfx s0[51] masked; 19 nonzero K8 terms!).
// Dual-target clang -Werror clean: -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18
// Zero x18/w18, zero LD64B/ST64B windows crossing x18, zero C6.2.155 overlaps,
// zero SIMD/FP/SVE, zero adrp. x30 (LR) strictly preserved!

.text
.p2align 2

// Reusable 81-instruction 3-sign 6-table SQ_TBL multiply macro (fused 192b tm0+tm1 + exact s0[51] mask!).
.macro QS_MUL_F81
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

// Multiply node [sp+#0]+offA by [sp+#0]+offB -> store at [sp+#0]+offD (clobbers x2..x14,x19..x26)
.macro TREE_MUL lbl, base_off, offA, offA16, offB, offB16, offD, offD16
    ldr   x6, [sp, #\base_off]
    ldp   x2, x3, [x6, #\offA]
    ldp   x4, x5, [x6, #\offA16]
    ldp   x20, x21, [x6, #\offB]
    ldp   x22, x23, [x6, #\offB16]
    QS_MUL_F81
    QS_FOLD_F_NOCANON \lbl
    ldr   x6, [sp, #\base_off]
    stp   x2, x3, [x6, #\offD]
    stp   x4, x5, [x6, #\offD16]
.endm

// Level 1 unwind helper: inv_child = K_SQ * inv_parent * opp_child -> scratch[dst]
.macro UNWIND_NODE lbl, inv_off, inv_off16, opp_off, opp_off16, dst_off, dst_off16
    ldr   x7, [sp, #8]
    ldp   x2, x3, [x7, #\inv_off]
    ldp   x4, x5, [x7, #\inv_off16]
    ldr   x6, [sp, #0]
    ldp   x20, x21, [x6, #\opp_off]
    ldp   x22, x23, [x6, #\opp_off16]
    QS_MUL_F81
    QS_FOLD_F_NOCANON \lbl
    ldr   x7, [sp, #8]
    stp   x2, x3, [x7, #\dst_off]
    stp   x4, x5, [x7, #\dst_off16]
.endm

// Level 0 unwind helper: J_4[h] = K_SQ^{-1} * Q_h^{-1} -> j4_out[out]
.macro UNWIND_LEAF lbl, inv_off, inv_off16, opp_off, opp_off16, out_off, out_off16
    ldr   x7, [sp, #8]
    ldp   x2, x3, [x7, #\inv_off]
    ldp   x4, x5, [x7, #\inv_off16]
    ldr   x6, [sp, #0]
    ldp   x20, x21, [x6, #\opp_off]
    ldp   x22, x23, [x6, #\opp_off16]
    QS_MUL_F81
    QS_FOLD_F_NOCANON \lbl
    ldr   x12, [sp, #16]
    stp   x2, x3, [x12, #\out_off]
    stp   x4, x5, [x12, #\out_off16]
.endm

// ---------------------------------------------------------------------------
// 1. fwd64_one_p256: Depth-3 binary-tree 19-term FWD64_ONE (7 QS_MUL_F81 calls!).
//    Evaluates Q_0..Q_7 from 19 nonzero 32-B terms at [x7] (640-B aligned octad stride)
//    into [x6 + 0..255], then computes P01..P67 (+256..383), P03/P47 (+384..447),
//    and root Q_ALL = K_SQ^7 * prod_{h=0..7} Q_h -> returned in x2..x5!
// ---------------------------------------------------------------------------
.globl fwd64_one_p256
fwd64_one_p256:
    sub   sp, sp, #32
    mov   x14, #8
    stp   x6, x7, [sp, #0]
    str   x14, [sp, #16]
L_f64o_q:
    ldr   x7, [sp, #8]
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
    // Term 18 (19th term: x_Y^8 + 3x K8_01 + 15x K8_15 == 19 nonzero terms, zero padding!)
    ldp   x8, x9, [x7, #0]
    ldp   x10, x11, [x7, #16]
    adds  x20, x20, x8
    adcs  x21, x21, x9
    adcs  x22, x22, x10
    adcs  x23, x23, x11
    adc   x19, x19, xzr
    add   x7, x7, #64
    str   x7, [sp, #8]
    // 1-shot C0_TBL fold of Q_h carry x19 in [0..18] (no canon needed!)
L_f64o_qf:
    add   x6, x29, x19, lsl #5
    ldp   x8, x9, [x6, #256]
    ldp   x10, x11, [x6, #272]
    adds  x20, x20, x8
    adcs  x21, x21, x9
    adcs  x22, x22, x10
    adcs  x23, x23, x11
    adc   x19, xzr, xzr
    cbnz  x19, L_f64o_qf
    ldr   x6, [sp, #0]
    stp   x20, x21, [x6, #0]
    stp   x22, x23, [x6, #16]
    add   x6, x6, #32
    str   x6, [sp, #0]
    ldr   x14, [sp, #16]
    subs  x14, x14, #1
    str   x14, [sp, #16]
    b.ne  L_f64o_q
    // Rewind tree_buf base to start (x6 - 256)
    ldr   x6, [sp, #0]
    sub   x6, x6, #256
    str   x6, [sp, #0]
    // Level 0: 4 pair products P01, P23, P45, P67
    TREE_MUL L_tm_p01, 0, 0,   16,  32,  48,  256, 272
    TREE_MUL L_tm_p23, 0, 64,  80,  96,  112, 288, 304
    TREE_MUL L_tm_p45, 0, 128, 144, 160, 176, 320, 336
    TREE_MUL L_tm_p67, 0, 192, 208, 224, 240, 352, 368
    // Level 1: 2 quad products P03, P47
    TREE_MUL L_tm_p03, 0, 256, 272, 288, 304, 384, 400
    TREE_MUL L_tm_p47, 0, 320, 336, 352, 368, 416, 432
    // Level 2: root product Q_ALL = K_SQ^7 * prod_{h=0..7} Q_h -> x2..x5
    ldr   x6, [sp, #0]
    ldp   x2, x3, [x6, #384]
    ldp   x4, x5, [x6, #400]
    ldp   x20, x21, [x6, #416]
    ldp   x22, x23, [x6, #432]
    QS_MUL_F81
    QS_FOLD_F_NOCANON L_tm_root
    add   sp, sp, #32
    ret

// ---------------------------------------------------------------------------
// 2. k8_prep_qs_p256: Depth-3 binary-tree K8_PREP_QS unwind (14 QS_MUL_F81 calls!).
//    Given inv_QALL = K_SQ^{-1} * Q_ALL^{-1} = K_SQ^{-8} * prod Q_h^{-1} in x2..x5,
//    tree_buf at x6 (Q_0..Q_7 at +0..255, P01..P67 at +256..383, P03/P47 at +384..447),
//    scratch at x7 (192 B for inv_P03..inv_P67), outputs J_4[0..7] = K_SQ^{-1} * Q_h^{-1}
//    to j4_out at x12 (+0..255).
// ---------------------------------------------------------------------------
.globl k8_prep_qs_p256
k8_prep_qs_p256:
    sub   sp, sp, #64
    stp   x6, x7, [sp, #0]
    str   x12, [sp, #16]
    stp   x2, x3, [sp, #32]
    stp   x4, x5, [sp, #48]
    // Level 2 unwind: inv_P03 = K_SQ * inv_QALL * P47, inv_P47 = K_SQ * inv_QALL * P03
    ldp   x20, x21, [x6, #416]
    ldp   x22, x23, [x6, #432]
    QS_MUL_F81
    QS_FOLD_F_NOCANON L_kp_ip03
    ldr   x7, [sp, #8]
    stp   x2, x3, [x7, #0]
    stp   x4, x5, [x7, #16]
    ldp   x2, x3, [sp, #32]
    ldp   x4, x5, [sp, #48]
    ldr   x6, [sp, #0]
    ldp   x20, x21, [x6, #384]
    ldp   x22, x23, [x6, #400]
    QS_MUL_F81
    QS_FOLD_F_NOCANON L_kp_ip47
    ldr   x7, [sp, #8]
    stp   x2, x3, [x7, #32]
    stp   x4, x5, [x7, #48]
    // Level 1 unwind: inv_P01, inv_P23, inv_P45, inv_P67
    UNWIND_NODE L_kp_ip01, 0,  16, 288, 304, 64,  80
    UNWIND_NODE L_kp_ip23, 0,  16, 256, 272, 96,  112
    UNWIND_NODE L_kp_ip45, 32, 48, 352, 368, 128, 144
    UNWIND_NODE L_kp_ip67, 32, 48, 320, 336, 160, 176
    // Level 0 unwind: J_4[0..7] = K_SQ^{-1} * Q_h^{-1} -> j4_out
    UNWIND_LEAF L_kp_j0, 64,  80,  32,  48,  0,   16
    UNWIND_LEAF L_kp_j1, 64,  80,  0,   16,  32,  48
    UNWIND_LEAF L_kp_j2, 96,  112, 96,  112, 64,  80
    UNWIND_LEAF L_kp_j3, 96,  112, 64,  80,  96,  112
    UNWIND_LEAF L_kp_j4, 128, 144, 160, 176, 128, 144
    UNWIND_LEAF L_kp_j5, 128, 144, 128, 144, 160, 176
    UNWIND_LEAF L_kp_j6, 160, 176, 224, 240, 192, 208
    UNWIND_LEAF L_kp_j7, 160, 176, 192, 208, 224, 240
    add   sp, sp, #64
    ret
