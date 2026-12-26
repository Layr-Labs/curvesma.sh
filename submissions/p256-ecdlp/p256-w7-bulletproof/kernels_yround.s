// NIST P-256 verbatim branchless field, fe_inv, yround, and Y_CTX prep kernels (p256-w4-bulletproof).
// Dual-target clang -Werror clean: -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18
// Zero x18/w18, zero SIMD/FP/SVE, zero adrp, zero LD64B overlaps. x30 (LR) strictly preserved!

.text
.p2align 2

// Exact branchless 4-round Montgomery reduction step (p_256 = (M64, F32, 0, P3)).
// Requires x24 = 0xFFFFFFFF, x25 = 0xFFFFFFFF00000001. Clobbers x16, x17, x19, x20.
.macro MONT_STEP t0, t1, t2, t3, t4, c_in, c_out
    mul   x16, \t0, x24
    umulh x17, \t0, x24
    mul   x19, \t0, x25
    umulh x20, \t0, x25
    adds  \t1, \t1, \t0
    adcs  \t2, \t2, xzr
    adcs  \t3, \t3, x19
    adcs  \t4, \t4, x20
    adc   \c_out, \c_in, xzr
    adds  \t1, \t1, x16
    adcs  \t2, \t2, x17
    adcs  \t3, \t3, xzr
    adcs  \t4, \t4, xzr
    adc   \c_out, \c_out, xzr
.endm

// Full branchless 4x4 schoolbook multiply (a in x0..x3, b in x4..x7) -> 512b t in x8..x15.
.macro MUL4X4_512
    mul   x8,  x0, x4
    umulh x9,  x0, x4
    umulh x10, x1, x4
    umulh x11, x2, x4
    umulh x12, x3, x4
    mul   x13, x1, x4
    adds  x9,  x9, x13
    mul   x13, x2, x4
    adcs  x10, x10, x13
    mul   x13, x3, x4
    adcs  x11, x11, x13
    adc   x12, x12, xzr
    // + b1 * a
    mul   x13, x0, x5
    adds  x9,  x9, x13
    mul   x13, x1, x5
    adcs  x10, x10, x13
    mul   x13, x2, x5
    adcs  x11, x11, x13
    mul   x13, x3, x5
    adcs  x12, x12, x13
    adc   x13, xzr, xzr
    umulh x14, x0, x5
    adds  x10, x10, x14
    umulh x14, x1, x5
    adcs  x11, x11, x14
    umulh x14, x2, x5
    adcs  x12, x12, x14
    umulh x14, x3, x5
    adc   x13, x13, x14
    // + b2 * a
    mul   x14, x0, x6
    adds  x10, x10, x14
    mul   x14, x1, x6
    adcs  x11, x11, x14
    mul   x14, x2, x6
    adcs  x12, x12, x14
    mul   x14, x3, x6
    adcs  x13, x13, x14
    adc   x14, xzr, xzr
    umulh x15, x0, x6
    adds  x11, x11, x15
    umulh x15, x1, x6
    adcs  x12, x12, x15
    umulh x15, x2, x6
    adcs  x13, x13, x15
    umulh x15, x3, x6
    adc   x14, x14, x15
    // + b3 * a
    mul   x15, x0, x7
    adds  x11, x11, x15
    mul   x15, x1, x7
    adcs  x12, x12, x15
    mul   x15, x2, x7
    adcs  x13, x13, x15
    mul   x15, x3, x7
    adcs  x14, x14, x15
    adc   x15, xzr, xzr
    umulh x16, x0, x7
    adds  x12, x12, x16
    umulh x16, x1, x7
    adcs  x13, x13, x16
    umulh x16, x2, x7
    adcs  x14, x14, x16
    umulh x16, x3, x7
    adc   x15, x15, x16
.endm

// Full branchless MontRed (x8..x15 -> x0..x3 in [0, p_256)).
.macro MONT_RED_512
    orr   x24, xzr, #0xFFFFFFFF
    orr   x25, xzr, #0xFFFFFFFF00000001
    mov   x26, xzr
    MONT_STEP x8, x9, x10, x11, x12, x26, x26
    adds  x13, x13, x26
    adc   x26, xzr, xzr
    MONT_STEP x9, x10, x11, x12, x13, x26, x26
    adds  x14, x14, x26
    adc   x26, xzr, xzr
    MONT_STEP x10, x11, x12, x13, x14, x26, x26
    adds  x15, x15, x26
    adc   x26, xzr, xzr
    MONT_STEP x11, x12, x13, x14, x15, x26, x26
    adds  x0, x12, #1
    sbcs  x1, x13, x24
    sbcs  x2, x14, xzr
    sbcs  x3, x15, x25
    sbc   x26, x26, xzr
    cmp   x26, xzr
    csel  x0, x0, x12, eq
    csel  x1, x1, x13, eq
    csel  x2, x2, x14, eq
    csel  x3, x3, x15, eq
.endm

// ---------------------------------------------------------------------------
// 1. p256_fe_add_ct / p256_fe_sub_ct / p256_mont_red_exact
// ---------------------------------------------------------------------------
.globl p256_fe_add_ct
p256_fe_add_ct:
    adds  x0, x0, x4
    adcs  x1, x1, x5
    adcs  x2, x2, x6
    adcs  x3, x3, x7
    adc   x8, xzr, xzr
    orr   x12, xzr, #0xFFFFFFFF
    orr   x13, xzr, #0xFFFFFFFF00000001
    adds  x9, x0, #1
    sbcs  x10, x1, x12
    sbcs  x11, x2, xzr
    sbcs  x14, x3, x13
    sbc   x8, x8, xzr
    cmp   x8, xzr
    csel  x0, x9, x0, eq
    csel  x1, x10, x1, eq
    csel  x2, x11, x2, eq
    csel  x3, x14, x3, eq
    ret

.globl p256_fe_sub_ct
p256_fe_sub_ct:
    subs  x0, x0, x4
    sbcs  x1, x1, x5
    sbcs  x2, x2, x6
    sbcs  x3, x3, x7
    sbc   x8, xzr, xzr
    orr   x12, xzr, #0xFFFFFFFF
    orr   x13, xzr, #0xFFFFFFFF00000001
    subs  x9, x0, #1
    adcs  x10, x1, x12
    adcs  x11, x2, xzr
    adc   x14, x3, x13
    cmp   x8, xzr
    csel  x0, x9, x0, ne
    csel  x1, x10, x1, ne
    csel  x2, x11, x2, ne
    csel  x3, x14, x3, ne
    ret

.globl p256_mont_red_exact
p256_mont_red_exact:
    MONT_RED_512
    ret

// ---------------------------------------------------------------------------
// 2. p256_fe_mul_mont: Full branchless Montgomery multiply (a * b * 2^-256 mod p).
//    In:  x0..x3 = a, x4..x7 = b. Out: x0..x3 = a * b * R^-1 mod p_256.
// ---------------------------------------------------------------------------
.globl p256_fe_mul_mont
p256_fe_mul_mont:
    MUL4X4_512
    MONT_RED_512
    ret

// ---------------------------------------------------------------------------
// 3. p256_fe_inv_ct: Full verbatim branchless 256-bit Montgomery inversion!
//    Computes a^(p-2) * R mod p_256 (given a_mont = a*R mod p and r_mod = R mod p).
//    In:  x0..x3 = a_mont, x4..x7 = exp (p - 2, 256b),
//         x20..x23 = R mod p (Montgomery 1, initial acc).
//    Out: x0..x3 = a^-1 * R mod p_256 (in Montgomery domain).
//    Note: strictly fixed 256-iteration loop (0 data-dependent branches!).
// ---------------------------------------------------------------------------
.globl p256_fe_inv_ct
p256_fe_inv_ct:
    sub   sp, sp, #112
    // [sp+0..31] = base (a_mont), [sp+32..63] = acc (R mod p),
    // [sp+64..95] = exp (p-2), [sp+96] = bit_idx (0..255)
    stp   x0, x1, [sp, #0]
    stp   x2, x3, [sp, #16]
    stp   x20, x21, [sp, #32]
    stp   x22, x23, [sp, #48]
    stp   x4, x5, [sp, #64]
    stp   x6, x7, [sp, #80]
    mov   x27, #256
    str   x27, [sp, #96]
L_inv_loop:
    // acc = acc * acc * R^-1 mod p
    ldp   x0, x1, [sp, #32]
    ldp   x2, x3, [sp, #48]
    mov   x4, x0
    mov   x5, x1
    mov   x6, x2
    mov   x7, x3
    MUL4X4_512
    MONT_RED_512
    stp   x0, x1, [sp, #32]
    stp   x2, x3, [sp, #48]
    // cand = acc * base * R^-1 mod p
    ldp   x4, x5, [sp, #0]
    ldp   x6, x7, [sp, #16]
    MUL4X4_512
    MONT_RED_512
    // Branchlessly select acc = bit ? cand : acc (MSB-first!)
    ldr   x27, [sp, #96]
    sub   x27, x27, #1
    str   x27, [sp, #96]
    lsr   x28, x27, #6
    add   x29, sp, #64
    ldr   x28, [x29, x28, lsl #3]
    lsr   x28, x28, x27
    and   x28, x28, #1
    ldp   x4, x5, [sp, #32]
    ldp   x6, x7, [sp, #48]
    cmp   x28, xzr
    csel  x0, x0, x4, ne
    csel  x1, x1, x5, ne
    csel  x2, x2, x6, ne
    csel  x3, x3, x7, ne
    stp   x0, x1, [sp, #32]
    stp   x2, x3, [sp, #48]
    cbnz  x27, L_inv_loop
    add   sp, sp, #112
    ret

// ---------------------------------------------------------------------------
// 4. p256_yround_step: One verbatim Montgomery batch-inversion step (fwd/bwd).
//    Computes out = in * acc * R^-1 mod p (1x MUL4X4_512 + MONT_RED_512).
//    In:  x0..x3 = elem_mont, x4..x7 = acc_mont. Out: x0..x3 = product_mont.
// ---------------------------------------------------------------------------
.globl p256_yround_step
p256_yround_step:
    MUL4X4_512
    MONT_RED_512
    ret

// ---------------------------------------------------------------------------
// 5. p256_yprep_f448_cu: Build 5-entry 64-B-aligned T192(k * C0 * y_Y) table in Y_CTX.
//    In:  x0..x2 = T192(C0 * y_Y), x6 = Y_CTX+64 base.
// ---------------------------------------------------------------------------
.globl p256_yprep_f448_cu
p256_yprep_f448_cu:
    mov   x3, xzr
    mov   x4, xzr
    mov   x5, xzr
    mov   x7, #5
L_yc_loop:
    stp   x3, x4, [x6, #0]
    stp   x5, xzr, [x6, #16]
    add   x6, x6, #64
    adds  x3, x3, x0
    adcs  x4, x4, x1
    adc   x5, x5, x2
    subs  x7, x7, #1
    b.ne  L_yc_loop
    ret

// ---------------------------------------------------------------------------
// 6. p256_expand_k8_powers: Verbatim Montgomery power chain computing AND
//    converting (x_Y^1 .. x_Y^8) to STANDARD domain mod p_256!
//    Fix #4 (PR #7675): outputs standard-domain x_Y^1..x_Y^8 at [x20 + 0..255].
//    In:  x0..x3 = x_Y_mont, x20 = out_buf (8 x 32 B = 256 B).
// ---------------------------------------------------------------------------
.globl p256_expand_k8_powers
p256_expand_k8_powers:
    sub   sp, sp, #80
    stp   x0, x1, [sp, #0]
    stp   x2, x3, [sp, #16]
    str   x20, [sp, #32]
    // Store x_Y^1 in standard domain at [x20 + 0..31]
    mov   x8, x0
    mov   x9, x1
    mov   x10, x2
    mov   x11, x3
    mov   x12, xzr
    mov   x13, xzr
    mov   x14, xzr
    mov   x15, xzr
    MONT_RED_512
    ldr   x20, [sp, #32]
    stp   x0, x1, [x20, #0]
    stp   x2, x3, [x20, #16]
    add   x20, x20, #32
    str   x20, [sp, #32]
    // Restore x_Y_mont as running power cur in [sp + 48..71]
    ldp   x0, x1, [sp, #0]
    ldp   x2, x3, [sp, #16]
    stp   x0, x1, [sp, #48]
    stp   x2, x3, [sp, #64]
    mov   x27, #7
    str   x27, [sp, #40]
L_ek8_loop:
    ldp   x0, x1, [sp, #48]
    ldp   x2, x3, [sp, #64]
    ldp   x4, x5, [sp, #0]
    ldp   x6, x7, [sp, #16]
    MUL4X4_512
    MONT_RED_512
    stp   x0, x1, [sp, #48]
    stp   x2, x3, [sp, #64]
    // Convert x_Y^d out of Montgomery domain -> standard domain mod p_256!
    mov   x8, x0
    mov   x9, x1
    mov   x10, x2
    mov   x11, x3
    mov   x12, xzr
    mov   x13, xzr
    mov   x14, xzr
    mov   x15, xzr
    MONT_RED_512
    ldr   x20, [sp, #32]
    stp   x0, x1, [x20, #0]
    stp   x2, x3, [x20, #16]
    add   x20, x20, #32
    str   x20, [sp, #32]
    ldr   x27, [sp, #40]
    subs  x27, x27, #1
    str   x27, [sp, #40]
    b.ne  L_ek8_loop
    add   sp, sp, #80
    ret
