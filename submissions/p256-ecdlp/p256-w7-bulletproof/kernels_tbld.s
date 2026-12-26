// NIST P-256 verbatim table-builder kernels (p256-w4-bulletproof).
// Dual-target clang -Werror clean: -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18
// Zero x18/w18, zero SIMD/FP/SVE, zero adrp, zero LD64B overlaps. x30 (LR) preserved!

.text
.p2align 2

// Reusable branchless add mod p_256 macro (a0..a3 += b0..b3 mod p_256).
// Clobbers x14..x17, x19. Requires x24=0xFFFFFFFF, x25=0xFFFFFFFF00000001.
.macro ADD_MOD_P a0, a1, a2, a3, b0, b1, b2, b3
    adds  \a0, \a0, \b0
    adcs  \a1, \a1, \b1
    adcs  \a2, \a2, \b2
    adcs  \a3, \a3, \b3
    adc   x14, xzr, xzr
    adds  x15, \a0, #1
    sbcs  x16, \a1, x24
    sbcs  x17, \a2, xzr
    sbcs  x19, \a3, x25
    sbc   x14, x14, xzr
    cmp   x14, xzr
    csel  \a0, x15, \a0, eq
    csel  \a1, x16, \a1, eq
    csel  \a2, x17, \a2, eq
    csel  \a3, x19, \a3, eq
.endm

// ---------------------------------------------------------------------------
// 1. tbld_sq_p256: Exact 2nd-order finite-difference loop for SQ_0/1/2/M2 banks.
//    In:  x0..x3 = T0, x4..x7 = dT0, x8..x11 = d2T, x12 = out_ptr, x13 = n_rows.
//    Each row writes 64 B (T in w[0..3], 0 in w[4..7]); zero multiplies!
// ---------------------------------------------------------------------------
.globl tbld_sq_p256
tbld_sq_p256:
    cbz   x13, L_tsq_done
    orr   x24, xzr, #0xFFFFFFFF
    orr   x25, xzr, #0xFFFFFFFF00000001
L_tsq_loop:
    stp   x0, x1, [x12, #0]
    stp   x2, x3, [x12, #16]
    stp   xzr, xzr, [x12, #32]
    stp   xzr, xzr, [x12, #48]
    add   x12, x12, #64
    ADD_MOD_P x0, x1, x2, x3, x4, x5, x6, x7
    ADD_MOD_P x4, x5, x6, x7, x8, x9, x10, x11
    subs  x13, x13, #1
    b.ne  L_tsq_loop
L_tsq_done:
    ret

// ---------------------------------------------------------------------------
// 2. tbld_sq_m01_p256: Exact integer linear-difference loop for SQ_M0 / SQ_M1.
//    In:  x0..x1 = val (128b), x2..x3 = step (128b), x12 = out_ptr, x13 = n_rows.
// ---------------------------------------------------------------------------
.globl tbld_sq_m01_p256
tbld_sq_m01_p256:
    cbz   x13, L_tm01_done
L_tm01_loop:
    stp   x0, x1, [x12], #16
    adds  x0, x0, x2
    adc   x1, x1, x3
    subs  x13, x13, #1
    b.ne  L_tm01_loop
L_tm01_done:
    ret

// ---------------------------------------------------------------------------
// 3. tbld_qt_p256: Exact 64-B/row Carry-Extended Q_TBL_TOOM3 builder loop.
//    Stores (fu 4w, T192(fA) 3w, 0) using 2nd-order diff on fu mod p_256
//    and 192-bit 2nd-order torus diff on T192(fA) (exact fixed-point).
//    In:  x0..x3 = fu, x4..x7 = dfu, x8..x11 = d2fu,
//         x20..x22 = tA (192b), x23..x25 = dtA (192b),
//         x12 = out_ptr, x13 = n_rows.
//    Note: uses x26=0xFFFFFFFF, x27=0xFFFFFFFF00000001 to preserve x23..x25.
// ---------------------------------------------------------------------------
.globl tbld_qt_p256
tbld_qt_p256:
    cbz   x13, L_tqt_done
    orr   x26, xzr, #0xFFFFFFFF
    orr   x27, xzr, #0xFFFFFFFF00000001
L_tqt_loop:
    stp   x0, x1, [x12, #0]
    stp   x2, x3, [x12, #16]
    stp   x20, x21, [x12, #32]
    stp   x22, xzr, [x12, #48]
    add   x12, x12, #64
    // fu = (fu + dfu) mod p_256
    adds  x0, x0, x4
    adcs  x1, x1, x5
    adcs  x2, x2, x6
    adcs  x3, x3, x7
    adc   x14, xzr, xzr
    adds  x15, x0, #1
    sbcs  x16, x1, x26
    sbcs  x17, x2, xzr
    sbcs  x19, x3, x27
    sbc   x14, x14, xzr
    cmp   x14, xzr
    csel  x0, x15, x0, eq
    csel  x1, x16, x1, eq
    csel  x2, x17, x2, eq
    csel  x3, x19, x3, eq
    // dfu = (dfu + d2fu) mod p_256
    adds  x4, x4, x8
    adcs  x5, x5, x9
    adcs  x6, x6, x10
    adcs  x7, x7, x11
    adc   x14, xzr, xzr
    adds  x15, x4, #1
    sbcs  x16, x5, x26
    sbcs  x17, x6, xzr
    sbcs  x19, x7, x27
    sbc   x14, x14, xzr
    cmp   x14, xzr
    csel  x4, x15, x4, eq
    csel  x5, x16, x5, eq
    csel  x6, x17, x6, eq
    csel  x7, x19, x7, eq
    // tA = (tA + dtA) mod 2^192
    adds  x20, x20, x23
    adcs  x21, x21, x24
    adc   x22, x22, x25
    subs  x13, x13, #1
    b.ne  L_tqt_loop
L_tqt_done:
    ret

// ---------------------------------------------------------------------------
// 4. tbld_x3b_p256: Exact linear-difference builder for 3-bank X3B tables.
//    In:  x0..x3 = val, x4..x7 = step, x12 = out_ptr, x13 = n_rows.
// ---------------------------------------------------------------------------
.globl tbld_x3b_p256
tbld_x3b_p256:
    cbz   x13, L_tx3_done
    orr   x24, xzr, #0xFFFFFFFF
    orr   x25, xzr, #0xFFFFFFFF00000001
L_tx3_loop:
    stp   x0, x1, [x12, #0]
    stp   x2, x3, [x12, #16]
    stp   xzr, xzr, [x12, #32]
    stp   xzr, xzr, [x12, #48]
    add   x12, x12, #64
    ADD_MOD_P x0, x1, x2, x3, x4, x5, x6, x7
    subs  x13, x13, #1
    b.ne  L_tx3_loop
L_tx3_done:
    ret

// ---------------------------------------------------------------------------
// 5. tbld_k8_p256: Exact linear-difference builder for K8_01 / K8_15 columns.
//    In:  x0..x3 = val, x4..x7 = step, x12 = out_ptr, x13 = n_rows, x14 = row_stride.
// ---------------------------------------------------------------------------
.globl tbld_k8_p256
tbld_k8_p256:
    cbz   x13, L_tk8_done
    orr   x24, xzr, #0xFFFFFFFF
    orr   x25, xzr, #0xFFFFFFFF00000001
    mov   x26, x14
L_tk8_loop:
    stp   x0, x1, [x12, #0]
    stp   x2, x3, [x12, #16]
    add   x12, x12, x26
    ADD_MOD_P x0, x1, x2, x3, x4, x5, x6, x7
    subs  x13, x13, #1
    b.ne  L_tk8_loop
L_tk8_done:
    ret
