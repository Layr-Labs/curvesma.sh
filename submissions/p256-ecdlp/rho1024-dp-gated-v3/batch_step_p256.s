// Baseline ARMv8-A scalar assembly for P-256 batched incomplete affine K=1024 rho step.
// Uses only 64-bit general-purpose integer registers (x0-x17, x19-x30, sp).
// Zero SIMD/NEON, zero crypto extensions, zero LS64, standard 64-bit addressing.
.text
.p2align 4
.global batch_step_p256
.global _batch_step_p256

// BatchCtx layout (all 64-bit fields):
//   [x0, #0]  B             (uint64_t, batch size >= 2)
//   [x0, #8]  states        (uint64_t*, B * 64 bytes: X[4], Y[4] in canonical Mont [0, p-1])
//   [x0, #16] addends       (uint64_t*, 1024 * 64 bytes: Rx[4], Ry[4] in canonical Mont [0, p-1])
//   [x0, #24] dx_buf        (uint64_t*, B * 32 bytes)
//   [x0, #32] prod_buf      (uint64_t*, B * 32 bytes)
//   [x0, #40] step_idx      (uint64_t*, B * 8 bytes; bit 63 = exceptional flag)
//   [x0, #48] counters      (uint64_t*, B * 1024 * 16 bytes: 128-bit counters)
//   [x0, #56] dp_hits       (uint64_t*, B * 8 bytes)
//   [x0, #64] dp_hit_count  (uint64_t, reset to 0 on entry)
//   [x0, #72] exc_hits      (uint64_t*, B * 8 bytes)
//   [x0, #80] exc_hit_count (uint64_t, reset to 0 on entry)
batch_step_p256:
_batch_step_p256:
    sub   sp, sp, #224
    stp   x19, x20, [sp, #128]
    stp   x21, x22, [sp, #144]
    stp   x23, x24, [sp, #160]
    stp   x25, x26, [sp, #176]
    stp   x27, x28, [sp, #192]
    stp   x29, x30, [sp, #208]

    str   x0, [sp, #72]
    str   xzr, [x0, #64]
    str   xzr, [x0, #80]

    mov   x24, #-1
    movz  x25, #0xffff
    movk  x25, #0xffff, lsl #16
    movz  x26, #0x0001
    movk  x26, #0xffff, lsl #32
    movk  x26, #0xffff, lsl #48

    ldr   x1,  [x0, #0]
    str   x1,  [sp, #88]
    ldr   x22, [x0, #8]
    ldr   x27, [x0, #16]
    ldr   x23, [x0, #24]
    ldr   x28, [x0, #32]
    ldr   x29, [x0, #40]
    ldr   x2,  [x0, #48]
    str   x2,  [sp, #80]

    // Forward sweep: i = 0
    ldp   x8,  x9,  [x22, #0]
    ldp   x10, x11, [x22, #16]
    ldr   x12, [x22, #32]
    eor   x16, x8,  x12
    and   x16, x16, #1023
    str   x16, [x29], #8
    add   x17, x27, x16, lsl #6
    ldp   x0,  x1,  [x17, #0]
    ldp   x2,  x3,  [x17, #16]
    subs  x0, x0, x8
    sbcs  x1, x1, x9
    sbcs  x2, x2, x10
    sbcs  x3, x3, x11
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x0, x0, x12
    adcs  x1, x1, x13
    adcs  x2, x2, xzr
    adc   x3, x3, x14
    orr   x12, x0,  x1
    orr   x13, x2,  x3
    orr   x12, x12, x13
    cbz   x12, L_fwd0_exc
L_fwd0_resume:
    stp   x0,  x1,  [x23], #16
    stp   x2,  x3,  [x23], #16
    stp   x0,  x1,  [x28], #16
    stp   x2,  x3,  [x28], #16
    add   x22, x22, #64
    ldr   x30, [sp, #88]
    sub   x30, x30, #1

    // Forward sweep hot loop: i = 1 .. B-1 (133 instructions/chain)
L_fwd_loop:
    ldp   x8,  x9,  [x22, #0]
    ldp   x10, x11, [x22, #16]
    ldr   x12, [x22, #32]
    eor   x16, x8,  x12
    and   x16, x16, #1023
    str   x16, [x29], #8
    add   x17, x27, x16, lsl #6
    ldp   x4,  x5,  [x17, #0]
    ldp   x6,  x7,  [x17, #16]
    subs  x4, x4, x8
    sbcs  x5, x5, x9
    sbcs  x6, x6, x10
    sbcs  x7, x7, x11
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, xzr
    adc   x7, x7, x14
    orr   x12, x4,  x5
    orr   x13, x6,  x7
    orr   x12, x12, x13
    cbz   x12, L_fwd_exc
L_fwd_resume:
    stp   x4,  x5,  [x23], #16
    stp   x6,  x7,  [x23], #16
    // fp_mul_256 (102 instructions)
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    csinv x16, xzr, xzr, cc
    and   x17, x16, x25
    and   x19, x16, x26
    subs  x0,  x0,  x16
    sbcs  x1,  x1,  x17
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x19
    stp   x0,  x1,  [x28], #16
    stp   x2,  x3,  [x28], #16
    add   x22, x22, #64
    subs  x30, x30, #1
    b.ne  L_fwd_loop

    // Single batch inversion: (x0..x3) = P_{B-1}^-1 mod p in [0, 2^256-1]
    bl    L_fp_inv_p256

    sub   x22, x22, #64
    sub   x23, x23, #32
    sub   x28, x28, #64
    sub   x29, x29, #8
    ldr   x30, [sp, #88]
    sub   x30, x30, #1

    // Backward sweep hot loop: i = B-1 .. 1 (602 instructions/chain)
L_bwd_loop:
    stp   x0,  x1,  [sp, #0]
    stp   x2,  x3,  [sp, #16]
    ldp   x4,  x5,  [x28, #0]
    ldp   x6,  x7,  [x28, #16]
    sub   x28, x28, #32
    // fp_mul_256 (102 instructions)
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    csinv x16, xzr, xzr, cc
    and   x17, x16, x25
    and   x19, x16, x26
    subs  x0,  x0,  x16
    sbcs  x1,  x1,  x17
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x19
    ldr   x16, [x29], #-8
    tbnz  x16, #63, L_bwd_exc_skip
    add   x17, x27, x16, lsl #6
    str   x17, [sp, #64]
    ldp   x4,  x5,  [x17, #32]
    ldp   x6,  x7,  [x17, #48]
    ldp   x8,  x9,  [x22, #32]
    ldp   x10, x11, [x22, #48]
    ldr   x12, [sp, #80]
    add   x12, x12, x30, lsl #14
    add   x12, x12, x16, lsl #4
    ldp   x13, x14, [x12, #0]
    adds  x13, x13, #1
    adc   x14, x14, xzr
    stp   x13, x14, [x12, #0]
    subs  x4, x4, x8
    sbcs  x5, x5, x9
    sbcs  x6, x6, x10
    sbcs  x7, x7, x11
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, xzr
    adc   x7, x7, x14
    // fp_mul_canon (105 instructions)
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    adc   x16, xzr, xzr
    subs  x17, x0,  x24
    sbcs  x19, x1,  x25
    sbcs  x20, x2,  xzr
    sbcs  x21, x3,  x26
    sbcs  xzr, x16, xzr
    csel  x0,  x17, x0, cs
    csel  x1,  x19, x1, cs
    csel  x2,  x20, x2, cs
    csel  x3,  x21, x3, cs
    stp   x0,  x1,  [sp, #32]
    stp   x2,  x3,  [sp, #48]
    // fp_sqr_canon (86 instructions)
    mul   x9,  x0, x1
    mul   x10, x0, x2
    mul   x11, x0, x3
    umulh x16, x0, x1
    umulh x17, x0, x2
    umulh x12, x0, x3
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adc   x12, x12, xzr
    mul   x16, x1, x2
    mul   x17, x1, x3
    mul   x13, x2, x3
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, xzr
    adc   x14, xzr, xzr
    umulh x16, x1, x2
    umulh x17, x1, x3
    umulh x19, x2, x3
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adc   x14, x14, x19
    adds  x9,  x9,  x9
    adcs  x10, x10, x10
    adcs  x11, x11, x11
    adcs  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adc   x15, xzr, xzr
    mul   x8,  x0, x0
    umulh x16, x0, x0
    mul   x17, x1, x1
    umulh x19, x1, x1
    mul   x20, x2, x2
    umulh x21, x2, x2
    mul   x4,  x3, x3
    umulh x5,  x3, x3
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adcs  x13, x13, x21
    adcs  x14, x14, x4
    adc   x15, x15, x5
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    adc   x16, xzr, xzr
    subs  x17, x0,  x24
    sbcs  x19, x1,  x25
    sbcs  x20, x2,  xzr
    sbcs  x21, x3,  x26
    sbcs  xzr, x16, xzr
    csel  x0,  x17, x0, cs
    csel  x1,  x19, x1, cs
    csel  x2,  x20, x2, cs
    csel  x3,  x21, x3, cs
    ldp   x4,  x5,  [x22, #0]
    ldp   x6,  x7,  [x22, #16]
    subs  x0, x0, x4
    sbcs  x1, x1, x5
    sbcs  x2, x2, x6
    sbcs  x3, x3, x7
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x0, x0, x12
    adcs  x1, x1, x13
    adcs  x2, x2, xzr
    adc   x3, x3, x14
    ldr   x17, [sp, #64]
    ldp   x4,  x5,  [x17, #0]
    ldp   x6,  x7,  [x17, #16]
    subs  x0, x0, x4
    sbcs  x1, x1, x5
    sbcs  x2, x2, x6
    sbcs  x3, x3, x7
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x0, x0, x12
    adcs  x1, x1, x13
    adcs  x2, x2, xzr
    adc   x3, x3, x14
    ldp   x4,  x5,  [x22, #0]
    ldp   x6,  x7,  [x22, #16]
    stp   x0,  x1,  [x22, #0]
    stp   x2,  x3,  [x22, #16]
    // Check 98-bit DP predicate x3_mont < 2^158 before computing y3 (saves ldp + skips y3 on DP)
    orr   x12, x3,  x2, lsr #30
    cbz   x12, L_bwd_dp_hit
    subs  x4, x4, x0
    sbcs  x5, x5, x1
    sbcs  x6, x6, x2
    sbcs  x7, x7, x3
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, xzr
    adc   x7, x7, x14
    ldp   x0,  x1,  [sp, #32]
    ldp   x2,  x3,  [sp, #48]
    // fp_mul_canon (105 instructions)
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    adc   x16, xzr, xzr
    subs  x17, x0,  x24
    sbcs  x19, x1,  x25
    sbcs  x20, x2,  xzr
    sbcs  x21, x3,  x26
    sbcs  xzr, x16, xzr
    csel  x0,  x17, x0, cs
    csel  x1,  x19, x1, cs
    csel  x2,  x20, x2, cs
    csel  x3,  x21, x3, cs
    ldp   x4,  x5,  [x22, #32]
    ldp   x6,  x7,  [x22, #48]
    subs  x0, x0, x4
    sbcs  x1, x1, x5
    sbcs  x2, x2, x6
    sbcs  x3, x3, x7
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x0, x0, x12
    adcs  x1, x1, x13
    adcs  x2, x2, xzr
    adc   x3, x3, x14
    stp   x0,  x1,  [x22, #32]
    stp   x2,  x3,  [x22, #48]
L_bwd_exc_skip:
    ldp   x0,  x1,  [sp, #0]
    ldp   x2,  x3,  [sp, #16]
    ldp   x4,  x5,  [x23, #0]
    ldp   x6,  x7,  [x23, #16]
    sub   x23, x23, #32
    // fp_mul_256 (102 instructions)
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    csinv x16, xzr, xzr, cc
    and   x17, x16, x25
    and   x19, x16, x26
    subs  x0,  x0,  x16
    sbcs  x1,  x1,  x17
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x19
    sub   x22, x22, #64
    subs  x30, x30, #1
    b.ne  L_bwd_loop

    // Backward sweep epilogue: i = 0
    ldr   x16, [x29, #0]
    tbnz  x16, #63, L_bwd0_done
    add   x17, x27, x16, lsl #6
    str   x17, [sp, #64]
    ldp   x4,  x5,  [x17, #32]
    ldp   x6,  x7,  [x17, #48]
    ldp   x8,  x9,  [x22, #32]
    ldp   x10, x11, [x22, #48]
    ldr   x12, [sp, #80]
    add   x12, x12, x16, lsl #4
    ldp   x13, x14, [x12, #0]
    adds  x13, x13, #1
    adc   x14, x14, xzr
    stp   x13, x14, [x12, #0]
    subs  x4, x4, x8
    sbcs  x5, x5, x9
    sbcs  x6, x6, x10
    sbcs  x7, x7, x11
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, xzr
    adc   x7, x7, x14
    // fp_mul_canon (105 instructions)
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    adc   x16, xzr, xzr
    subs  x17, x0,  x24
    sbcs  x19, x1,  x25
    sbcs  x20, x2,  xzr
    sbcs  x21, x3,  x26
    sbcs  xzr, x16, xzr
    csel  x0,  x17, x0, cs
    csel  x1,  x19, x1, cs
    csel  x2,  x20, x2, cs
    csel  x3,  x21, x3, cs
    stp   x0,  x1,  [sp, #32]
    stp   x2,  x3,  [sp, #48]
    // fp_sqr_canon (86 instructions)
    mul   x9,  x0, x1
    mul   x10, x0, x2
    mul   x11, x0, x3
    umulh x16, x0, x1
    umulh x17, x0, x2
    umulh x12, x0, x3
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adc   x12, x12, xzr
    mul   x16, x1, x2
    mul   x17, x1, x3
    mul   x13, x2, x3
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, xzr
    adc   x14, xzr, xzr
    umulh x16, x1, x2
    umulh x17, x1, x3
    umulh x19, x2, x3
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adc   x14, x14, x19
    adds  x9,  x9,  x9
    adcs  x10, x10, x10
    adcs  x11, x11, x11
    adcs  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adc   x15, xzr, xzr
    mul   x8,  x0, x0
    umulh x16, x0, x0
    mul   x17, x1, x1
    umulh x19, x1, x1
    mul   x20, x2, x2
    umulh x21, x2, x2
    mul   x4,  x3, x3
    umulh x5,  x3, x3
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adcs  x13, x13, x21
    adcs  x14, x14, x4
    adc   x15, x15, x5
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    adc   x16, xzr, xzr
    subs  x17, x0,  x24
    sbcs  x19, x1,  x25
    sbcs  x20, x2,  xzr
    sbcs  x21, x3,  x26
    sbcs  xzr, x16, xzr
    csel  x0,  x17, x0, cs
    csel  x1,  x19, x1, cs
    csel  x2,  x20, x2, cs
    csel  x3,  x21, x3, cs
    ldp   x4,  x5,  [x22, #0]
    ldp   x6,  x7,  [x22, #16]
    subs  x0, x0, x4
    sbcs  x1, x1, x5
    sbcs  x2, x2, x6
    sbcs  x3, x3, x7
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x0, x0, x12
    adcs  x1, x1, x13
    adcs  x2, x2, xzr
    adc   x3, x3, x14
    ldr   x17, [sp, #64]
    ldp   x4,  x5,  [x17, #0]
    ldp   x6,  x7,  [x17, #16]
    subs  x0, x0, x4
    sbcs  x1, x1, x5
    sbcs  x2, x2, x6
    sbcs  x3, x3, x7
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x0, x0, x12
    adcs  x1, x1, x13
    adcs  x2, x2, xzr
    adc   x3, x3, x14
    ldp   x4,  x5,  [x22, #0]
    ldp   x6,  x7,  [x22, #16]
    stp   x0,  x1,  [x22, #0]
    stp   x2,  x3,  [x22, #16]
    orr   x12, x3,  x2, lsr #30
    cbz   x12, L_bwd0_dp_hit
    subs  x4, x4, x0
    sbcs  x5, x5, x1
    sbcs  x6, x6, x2
    sbcs  x7, x7, x3
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x4, x4, x12
    adcs  x5, x5, x13
    adcs  x6, x6, xzr
    adc   x7, x7, x14
    ldp   x0,  x1,  [sp, #32]
    ldp   x2,  x3,  [sp, #48]
    // fp_mul_canon (105 instructions)
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    adc   x16, xzr, xzr
    subs  x17, x0,  x24
    sbcs  x19, x1,  x25
    sbcs  x20, x2,  xzr
    sbcs  x21, x3,  x26
    sbcs  xzr, x16, xzr
    csel  x0,  x17, x0, cs
    csel  x1,  x19, x1, cs
    csel  x2,  x20, x2, cs
    csel  x3,  x21, x3, cs
    ldp   x4,  x5,  [x22, #32]
    ldp   x6,  x7,  [x22, #48]
    subs  x0, x0, x4
    sbcs  x1, x1, x5
    sbcs  x2, x2, x6
    sbcs  x3, x3, x7
    sbc   x12, xzr, xzr
    and   x13, x12, x25
    and   x14, x12, x26
    adds  x0, x0, x12
    adcs  x1, x1, x13
    adcs  x2, x2, xzr
    adc   x3, x3, x14
    stp   x0,  x1,  [x22, #32]
    stp   x2,  x3,  [x22, #48]
L_bwd0_done:
    ldp   x19, x20, [sp, #128]
    ldp   x21, x22, [sp, #144]
    ldp   x23, x24, [sp, #160]
    ldp   x25, x26, [sp, #176]
    ldp   x27, x28, [sp, #192]
    ldp   x29, x30, [sp, #208]
    add   sp, sp, #224
    ret

    // Cold paths: exceptional dx == 0 and DP hit recording
L_fwd0_exc:
    ldr   x12, [sp, #72]
    ldr   x13, [x12, #72]
    ldr   x14, [x12, #80]
    str   xzr, [x13, x14, lsl #3]
    add   x14, x14, #1
    str   x14, [x12, #80]
    orr   x16, x16, #0x8000000000000000
    str   x16, [x29, #-8]
    movz  x0,  #1
    movz  x1,  #0xffff, lsl #32
    movk  x1,  #0xffff, lsl #48
    mov   x2,  #-1
    movz  x3,  #0xfffe
    movk  x3,  #0xffff, lsl #16
    b     L_fwd0_resume

L_fwd_exc:
    ldr   x12, [sp, #72]
    ldr   x13, [x12, #72]
    ldr   x14, [x12, #80]
    ldr   x15, [sp, #88]
    sub   x15, x15, x30
    str   x15, [x13, x14, lsl #3]
    add   x14, x14, #1
    str   x14, [x12, #80]
    orr   x16, x16, #0x8000000000000000
    str   x16, [x29, #-8]
    movz  x4,  #1
    movz  x5,  #0xffff, lsl #32
    movk  x5,  #0xffff, lsl #48
    mov   x6,  #-1
    movz  x7,  #0xfffe
    movk  x7,  #0xffff, lsl #16
    b     L_fwd_resume

L_bwd_dp_hit:
    ldr   x12, [sp, #72]
    ldr   x13, [x12, #56]
    ldr   x14, [x12, #64]
    str   x30, [x13, x14, lsl #3]
    add   x14, x14, #1
    str   x14, [x12, #64]
    b     L_bwd_exc_skip

L_bwd0_dp_hit:
    ldr   x12, [sp, #72]
    ldr   x13, [x12, #56]
    ldr   x14, [x12, #64]
    str   xzr, [x13, x14, lsl #3]
    add   x14, x14, #1
    str   x14, [x12, #64]
    b     L_bwd0_done

    // Internal Fermat inversion mod p (255 squarings + 12 multiplications)
    // Works for any input in [0, 2^256-1], outputs a^(p-2) in [0, 2^256-1].
L_fp_inv_p256:
    sub   sp, sp, #176
    stp   x22, x30, [sp, #160]
    stp   x0,  x1,  [sp, #0]
    stp   x2,  x3,  [sp, #16]
    movz  x22, #1
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #0]
    ldp   x6,  x7,  [sp, #16]
    bl    L_fp_mul_fn
    stp   x0,  x1,  [sp, #32]
    stp   x2,  x3,  [sp, #48]
    movz  x22, #1
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #0]
    ldp   x6,  x7,  [sp, #16]
    bl    L_fp_mul_fn
    stp   x0,  x1,  [sp, #64]
    stp   x2,  x3,  [sp, #80]
    movz  x22, #3
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #64]
    ldp   x6,  x7,  [sp, #80]
    bl    L_fp_mul_fn
    stp   x0,  x1,  [sp, #128]
    stp   x2,  x3,  [sp, #144]
    movz  x22, #6
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #128]
    ldp   x6,  x7,  [sp, #144]
    bl    L_fp_mul_fn
    movz  x22, #3
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #64]
    ldp   x6,  x7,  [sp, #80]
    bl    L_fp_mul_fn
    stp   x0,  x1,  [sp, #128]
    stp   x2,  x3,  [sp, #144]
    movz  x22, #15
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #128]
    ldp   x6,  x7,  [sp, #144]
    bl    L_fp_mul_fn
    stp   x0,  x1,  [sp, #96]
    stp   x2,  x3,  [sp, #112]
    movz  x22, #2
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #32]
    ldp   x6,  x7,  [sp, #48]
    bl    L_fp_mul_fn
    stp   x0,  x1,  [sp, #128]
    stp   x2,  x3,  [sp, #144]
    movz  x22, #32
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #0]
    ldp   x6,  x7,  [sp, #16]
    bl    L_fp_mul_fn
    movz  x22, #128
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #128]
    ldp   x6,  x7,  [sp, #144]
    bl    L_fp_mul_fn
    movz  x22, #32
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #128]
    ldp   x6,  x7,  [sp, #144]
    bl    L_fp_mul_fn
    movz  x22, #30
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #96]
    ldp   x6,  x7,  [sp, #112]
    bl    L_fp_mul_fn
    movz  x22, #2
    bl    L_fp_sqr_n
    ldp   x4,  x5,  [sp, #0]
    ldp   x6,  x7,  [sp, #16]
    bl    L_fp_mul_fn
    ldp   x22, x30, [sp, #160]
    add   sp, sp, #176
    ret

L_fp_sqr_n:
    // fp_sqr_256 (83 instructions)
    mul   x9,  x0, x1
    mul   x10, x0, x2
    mul   x11, x0, x3
    umulh x16, x0, x1
    umulh x17, x0, x2
    umulh x12, x0, x3
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adc   x12, x12, xzr
    mul   x16, x1, x2
    mul   x17, x1, x3
    mul   x13, x2, x3
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, xzr
    adc   x14, xzr, xzr
    umulh x16, x1, x2
    umulh x17, x1, x3
    umulh x19, x2, x3
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adc   x14, x14, x19
    adds  x9,  x9,  x9
    adcs  x10, x10, x10
    adcs  x11, x11, x11
    adcs  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adc   x15, xzr, xzr
    mul   x8,  x0, x0
    umulh x16, x0, x0
    mul   x17, x1, x1
    umulh x19, x1, x1
    mul   x20, x2, x2
    umulh x21, x2, x2
    mul   x4,  x3, x3
    umulh x5,  x3, x3
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adcs  x13, x13, x21
    adcs  x14, x14, x4
    adc   x15, x15, x5
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    csinv x16, xzr, xzr, cc
    and   x17, x16, x25
    and   x19, x16, x26
    subs  x0,  x0,  x16
    sbcs  x1,  x1,  x17
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x19
    subs  x22, x22, #1
    b.ne  L_fp_sqr_n
    ret

L_fp_mul_fn:
    // fp_mul_256 (102 instructions)
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    csinv x16, xzr, xzr, cc
    and   x17, x16, x25
    and   x19, x16, x26
    subs  x0,  x0,  x16
    sbcs  x1,  x1,  x17
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x19
    ret
