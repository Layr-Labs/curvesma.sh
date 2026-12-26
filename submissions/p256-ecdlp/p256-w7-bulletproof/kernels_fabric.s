// NIST P-256 banked flat-64 fabric, Phase-0, archive, and startup kernels (p256-w7-bulletproof).
// Dual-target clang -Werror clean: -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18
// Zero x18/w18, zero LD64B/ST64B windows crossing x18, zero C6.2.155 overlaps,
// zero SIMD/FP/SVE, zero adrp. Pure 7-bit ASCII.

.text
.p2align 2

// ---------------------------------------------------------------------------
// 1. gate_p256: 6-instruction constant-time startup coin-flip gate.
//    In:  x0 = lo, x1 = hi (K_gate threshold, 128b)
//    Out: x0 = 1 if (rnd0, rnd1) < (lo, hi), else 0.
// ---------------------------------------------------------------------------
.globl gate_p256
gate_p256:
    mrs   x2, rndr
    mrs   x3, rndr
    subs  xzr, x2, x0
    sbcs  xzr, x3, x1
    cset  x0, lo
    ret

// ---------------------------------------------------------------------------
// 2. zero_zva_2048: zero 2048-byte-aligned blocks via DC ZVA.
//    In:  x0 = base (2048-B aligned), x1 = n_blocks (> 0)
// ---------------------------------------------------------------------------
.globl zero_zva_2048
zero_zva_2048:
    cbz   x1, L_zva_done
L_zva_loop:
    dc    zva, x0
    add   x0, x0, #2048
    subs  x1, x1, #1
    b.ne  L_zva_loop
L_zva_done:
    ret

// ---------------------------------------------------------------------------
// 3. ovf_scan_step_p256: 7-instruction SWP HH_OVF chain-insert hot body.
//    In:  x0 = rec_ptr (R2_OVERFLOW slot holding [w2, w3, q, s1]),
//         x1 = H_OVF_MASK (0x7000_07ff_ffff_eff0),
//         x2 = NX_OVF_CUR cursor ptr.
//    Out: chains (w2, w3, q, s1) into HH_OVF slot via atomic SWP.
// ---------------------------------------------------------------------------
.globl ovf_scan_step_p256
ovf_scan_step_p256:
    ldp   x8, x9, [x0, #16]
    and   x10, x9, x1
    mov   x11, #16
    ldadd x11, x12, [x2]
    swp   x12, x13, [x10]
    stp   x8, x13, [x12, #0]
    ret

// ---------------------------------------------------------------------------
// 4. ovf_scan_inl_check_p256: Stage-1 guarded q-tag match (G_GUARD = 24 bits!).
//    Compares top 36 bits of the 60-bit q-tag (ignores bottom 24 guard bits so
//    exact 192-bit error |diff192| <= 11 ULPs crosses a boundary w.p. <= 11/2^24).
//    In:  x0 = s1_ptr (HH_INLINE payload [w3, q]), x1 = q_incoming.
//    Out: x0 = 1 if guarded q_tag matches (candidate emit), else 0.
// ---------------------------------------------------------------------------
.globl ovf_scan_inl_check_p256
ovf_scan_inl_check_p256:
    ldr   x8, [x0, #8]
    eor   x8, x8, x1
    lsr   x8, x8, #24
    cmp   x8, xzr
    cset  x0, eq
    ret

// ---------------------------------------------------------------------------
// 5. hh_ovf_clr_p256: zero touched HH_OVF chain-head entries after Phase 0.
//    In:  x0 = ptr_list, x1 = n_entries
// ---------------------------------------------------------------------------
.globl hh_ovf_clr_p256
hh_ovf_clr_p256:
    cbz   x1, L_clr_done
L_clr_loop:
    ldr   x8, [x0], #8
    str   xzr, [x8]
    subs  x1, x1, #1
    b.ne  L_clr_loop
L_clr_done:
    ret

// ---------------------------------------------------------------------------
// 6. xemit_sum_p0_p256: Unfiltered Phase-0 Equal-Sum Octad emitter.
//    Computes S = A_L + A_R (exact 257-bit sum), checks low B1=112 bits == 0,
//    allocates a 32-byte R2_OVERFLOW slot via LDADD #32, and writes
//    [w2, w3, sum_lo, sum_hi].
//    In:  x0..x3 = A_L (256b), x4..x7 = A_R (256b),
//         x20 = H_OVF_CUR, x21 = w2, x22 = w3.
//    Out: x0 = 1 if emitted, else 0.
// ---------------------------------------------------------------------------
.globl xemit_sum_p0_p256
xemit_sum_p0_p256:
    adds  x8, x0, x4
    adcs  x9, x1, x5
    adcs  x10, x2, x6
    adcs  x11, x3, x7
    adc   x12, xzr, xzr
    // Check low 112 bits: x8 == 0 and (x9 & 0xFFFFFFFFFFFF) == 0
    movz  x13, #0xFFFF
    movk  x13, #0xFFFF, lsl #16
    movk  x13, #0xFFFF, lsl #32
    and   x14, x9, x13
    orr   x15, x8, x14
    cbnz  x15, L_p0_skip
    mov   x13, #32
    ldadd x13, x14, [x20]
    tbz   x14, #63, L_p0_sat
    // Store (w2, w3, Q_lo, Q_hi) where Q = S >> 112 (145 bits)
    extr  x15, x10, x9, #48
    extr  x16, x11, x10, #48
    extr  x17, x12, x11, #48
    stp   x21, x22, [x14, #0]
    stp   x15, x16, [x14, #16]
    mov   x0, #1
    ret
L_p0_sat:
    str   xzr, [x20]
    dsb   sy
L_p0_skip:
    mov   x0, xzr
    ret

// ---------------------------------------------------------------------------
// 7. yalloc_b_p256: Direct lock-free G->B archive slot allocation.
//    In:  x0 = B_LATCH base, x1 = B_META_AP base, x2 = owner_sub, x3 = bank_slot,
//         x4 = y_drop_sink VA, x5 = Y_VIEW base, x6 = slot_stride (4096).
//    Out: x0 = allocated frame pointer (or y_drop_sink on saturation).
// ---------------------------------------------------------------------------
.globl yalloc_b_p256
yalloc_b_p256:
    dsb   sy
    stp   x2, x3, [x0, #0]
    mov   x8, #1
    ldadd x8, x9, [x1]
    tbnz  x9, #63, L_yb_drop
    and   x9, x9, #0x1FFFFFF
    mul   x10, x9, x6
    add   x0, x5, x10
    ret
L_yb_drop:
    mov   x0, x4
    ret

// ---------------------------------------------------------------------------
// 8. generic_lock_18erg_p256: Strict 18-ERG 2-KiB-spaced SWP INBOX_LOCK.
//    Acquire ERG 16 (base + 32768), write payload word, publish READY on ERG 17
//    (base + 34816), release lock with STLR.
//    In:  x0 = generic_remote base, x1 = msg_word.
// ---------------------------------------------------------------------------
.globl generic_lock_18erg_p256
generic_lock_18erg_p256:
    add   x8, x0, #32768
    mov   x9, #1
L_gl_spin:
    swp   x9, x10, [x8]
    cbz   x10, L_gl_held
    ldaxr x10, [x8]
    cbz   x10, L_gl_spin
    wfe
    b     L_gl_spin
L_gl_held:
    dsb   sy
    str   x1, [x0, #0]
    add   x11, x8, #2048
    stlr  x9, [x11]
    dsb   sy
    stlr  xzr, [x8]
    ret

// ---------------------------------------------------------------------------
// 9. reqh_p256 / dlvq_p256 / sendh_p256: Direct H<->G Phase-4 request/reply.
//    In (reqh_p256): x0 = rec_ptr (bit 63=0 inline s1, bit 63=1 R2_OVERFLOW),
//                    x1 = req_out_ptr, x2 = H_lo, x3 = H_hi, x4 = reply_va.
// ---------------------------------------------------------------------------
.globl reqh_p256
reqh_p256:
    tbz   x0, #63, L_rq_inl
    ldp   x8, x9, [x0, #0]
    b     L_rq_emit
L_rq_inl:
    ldr   x9, [x0, #0]
    and   x10, x0, #0xFFFFFFFFFFFFE00F
    and   x11, x0, #0xFF0
    add   x10, x10, x11, lsr #1
    ldr   x8, [x10, #0]
L_rq_emit:
    mov   x12, #1
    stp   x12, x2, [x1, #0]
    stp   x3, x8, [x1, #16]
    stp   x9, x4, [x1, #32]
    ret

.globl dlvq_p256
dlvq_p256:
    ldp   x8, x9, [x0, #8]
    ldp   x10, x11, [x0, #24]
    ldr   x12, [x0, #40]
    stp   x8, x9, [x1, #0]
    stp   x10, x11, [x1, #16]
    str   x12, [x1, #32]
    ret

.globl sendh_p256
sendh_p256:
    ldp   x8, x9, [x0, #0]
    ldr   x10, [x0, #32]
    str   x1, [x10, #0]
    mov   x0, x8
    mov   x1, x9
    ret
