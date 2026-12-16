// NIST P-256 (secp256r1) register-chained fused pure ARMv8.0 scalar AArch64 hot-loop
// kernels for Zero-Heuristic Interleaved Dual-Table Dual-Pair BSGS (v3).
// Pure ARMv8.0 scalar AArch64 (general-purpose registers only, no SIMD/NEON,
// no LS64, no x18). All stack frames are 64-byte aligned (multiples of 64B).

.text
.align 4

// ============================================================================
// Register-to-register field arithmetic macros (inputs in x3..x6, x7..x10,
// outputs directly in x3..x6). Preserves x0, x25..x30, sp.
// ============================================================================

// Canonical (a - b) mod p in [0, p-1] for canonical a, b in [0, p-1].
.macro P256_MOD_SUB_REG_INL
    subs  x3, x3, x7
    sbcs  x4, x4, x8
    sbcs  x5, x5, x9
    sbcs  x6, x6, x10
    csetm x11, cc
    and   x13, x11, #0xffffffff
    and   x15, x11, #0xffffffff00000001
    adds  x3, x3, x11
    adcs  x4, x4, x13
    adcs  x5, x5, xzr
    adc   x6, x6, x15
.endm

// Canonical (a + b) mod p in [0, p-1] for canonical a, b in [0, p-1].
.macro P256_MOD_ADD_REG_INL
    adds  x3, x3, x7
    adcs  x4, x4, x8
    adcs  x5, x5, x9
    adcs  x6, x6, x10
    adc   x11, xzr, xzr
    mov   x12, #-1
    mov   x13, #0xffffffff
    mov   x15, #0xffffffff00000001
    subs  x7, x3, x12
    sbcs  x8, x4, x13
    sbcs  x9, x5, xzr
    sbcs  x10, x6, x15
    sbcs  xzr, x11, xzr
    csel  x3, x7, x3, cs
    csel  x4, x8, x4, cs
    csel  x5, x9, x5, cs
    csel  x6, x10, x6, cs
.endm

// Single-pass lazy (a + b) mod p in [0, 2^256-1] for CANONICAL a, b in [0, p-1].
// Since a + b <= 2p - 2, if a + b >= 2^256 then a + b - p <= p - 2 < 2^256 (no 2nd carry).
.macro P256_LAZY_ADD1_REG_INL
    adds  x3, x3, x7
    adcs  x4, x4, x8
    adcs  x5, x5, x9
    adcs  x6, x6, x10
    csetm x11, cs
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    adds  x3, x3, x11, lsr #63
    adcs  x4, x4, x13
    adcs  x5, x5, x11
    adc   x6, x6, x14
.endm

// Canonical (a - b) mod p in [0, p-1] for lazy a in [0, 2^256-1] and CANONICAL b in [0, p-1].
// If a < b, adding p gives [1, p-1]. If a >= b, a - b in [0, 2^256-1] < 2p.
// One conditional subtraction of p yields exact canonical [0, p-1].
.macro P256_LAZY_CANON_SUB_REG_INL
    subs  x3, x3, x7
    sbcs  x4, x4, x8
    sbcs  x5, x5, x9
    sbcs  x6, x6, x10
    csetm x11, cc
    and   x13, x11, #0xffffffff
    and   x15, x11, #0xffffffff00000001
    adds  x3, x3, x11
    adcs  x4, x4, x13
    adcs  x5, x5, xzr
    adc   x6, x6, x15
    mov   x7, #-1
    mov   x8, #0xffffffff
    mov   x9, #0xffffffff00000001
    subs  x10, x3, x7
    sbcs  x11, x4, x8
    sbcs  x12, x5, xzr
    sbcs  x13, x6, x9
    csel  x3, x10, x3, cs
    csel  x4, x11, x4, cs
    csel  x5, x12, x5, cs
    csel  x6, x13, x6, cs
.endm

// Lazy Montgomery multiply: (x3..x6) = mont_mul_lazy(x3..x6, x7..x10) in [0, 2^256-1].
.macro P256_MONT_MUL_REG_INL
    mul   x11, x3, x7
    umulh x12, x3, x7
    mul   x20, x3, x8
    umulh x13, x3, x8
    mul   x21, x3, x9
    umulh x14, x3, x9
    mul   x22, x3, x10
    umulh x15, x3, x10
    adds  x12, x12, x20
    adcs  x13, x13, x21
    adcs  x14, x14, x22
    adc   x15, x15, xzr
    mul   x20, x4, x7
    umulh x21, x4, x7
    mul   x22, x4, x8
    umulh x23, x4, x8
    mul   x24, x4, x9
    umulh x1,  x4, x9
    mul   x2,  x4, x10
    umulh x16, x4, x10
    adds  x12, x12, x20
    adcs  x13, x13, x22
    adcs  x14, x14, x24
    adcs  x15, x15, x2
    adc   x16, x16, xzr
    adds  x13, x13, x21
    adcs  x14, x14, x23
    adcs  x15, x15, x1
    adc   x16, x16, xzr
    mul   x20, x5, x7
    umulh x21, x5, x7
    mul   x22, x5, x8
    umulh x23, x5, x8
    mul   x24, x5, x9
    umulh x1,  x5, x9
    mul   x2,  x5, x10
    umulh x17, x5, x10
    adds  x13, x13, x20
    adcs  x14, x14, x22
    adcs  x15, x15, x24
    adcs  x16, x16, x2
    adc   x17, x17, xzr
    adds  x14, x14, x21
    adcs  x15, x15, x23
    adcs  x16, x16, x1
    adc   x17, x17, xzr
    mul   x20, x6, x7
    umulh x21, x6, x7
    mul   x22, x6, x8
    umulh x23, x6, x8
    mul   x24, x6, x9
    umulh x1,  x6, x9
    mul   x2,  x6, x10
    umulh x19, x6, x10
    adds  x14, x14, x20
    adcs  x15, x15, x22
    adcs  x16, x16, x24
    adcs  x17, x17, x2
    adc   x19, x19, xzr
    adds  x15, x15, x21
    adcs  x16, x16, x23
    adcs  x17, x17, x1
    adc   x19, x19, xzr
    lsr   x21, x11, #32
    subs  x22, x11, x11, lsl #32
    sbc   x23, x11, x21
    adds  x12, x12, x11, lsl #32
    adcs  x13, x13, x21
    adcs  x14, x14, x22
    adc   x11, x23, xzr
    lsr   x21, x12, #32
    subs  x22, x12, x12, lsl #32
    sbc   x23, x12, x21
    adds  x13, x13, x12, lsl #32
    adcs  x14, x14, x21
    adcs  x11, x11, x22
    adc   x12, x23, xzr
    lsr   x21, x13, #32
    subs  x22, x13, x13, lsl #32
    sbc   x23, x13, x21
    adds  x14, x14, x13, lsl #32
    adcs  x11, x11, x21
    adcs  x12, x12, x22
    adc   x13, x23, xzr
    lsr   x21, x14, #32
    subs  x22, x14, x14, lsl #32
    sbc   x23, x14, x21
    adds  x11, x11, x14, lsl #32
    adcs  x12, x12, x21
    adcs  x13, x13, x22
    adc   x14, x23, xzr
    adds  x15, x15, x11
    adcs  x16, x16, x12
    adcs  x17, x17, x13
    adcs  x19, x19, x14
    csetm x24, cs
    and   x21, x24, #0xffffffff00000000
    and   x22, x24, #0xfffffffe
    adds  x3, x15, x24, lsr #63
    adcs  x4, x16, x21
    adcs  x5, x17, x24
    adc   x6, x19, x22
.endm

// Lazy Montgomery square: (x3..x6) = mont_sqr_lazy(x3..x6) in [0, 2^256-1].
.macro P256_MONT_SQR_REG_INL
    mul   x12, x3, x4
    umulh x13, x3, x4
    mul   x20, x3, x5
    umulh x14, x3, x5
    mul   x21, x3, x6
    umulh x15, x3, x6
    adds  x13, x13, x20
    adcs  x14, x14, x21
    adc   x15, x15, xzr
    mul   x20, x4, x5
    umulh x21, x4, x5
    mul   x22, x4, x6
    umulh x16, x4, x6
    adds  x14, x14, x20
    adcs  x15, x15, x22
    adc   x16, x16, xzr
    adds  x15, x15, x21
    adc   x16, x16, xzr
    mul   x20, x5, x6
    umulh x17, x5, x6
    adds  x16, x16, x20
    adc   x17, x17, xzr
    adds  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adcs  x15, x15, x15
    adcs  x16, x16, x16
    adcs  x17, x17, x17
    adc   x19, xzr, xzr
    mul   x11, x3, x3
    umulh x20, x3, x3
    mul   x21, x4, x4
    umulh x22, x4, x4
    mul   x23, x5, x5
    umulh x24, x5, x5
    mul   x1,  x6, x6
    umulh x2,  x6, x6
    adds  x12, x12, x20
    adcs  x13, x13, x21
    adcs  x14, x14, x22
    adcs  x15, x15, x23
    adcs  x16, x16, x24
    adcs  x17, x17, x1
    adc   x19, x19, x2
    lsr   x21, x11, #32
    subs  x22, x11, x11, lsl #32
    sbc   x23, x11, x21
    adds  x12, x12, x11, lsl #32
    adcs  x13, x13, x21
    adcs  x14, x14, x22
    adc   x11, x23, xzr
    lsr   x21, x12, #32
    subs  x22, x12, x12, lsl #32
    sbc   x23, x12, x21
    adds  x13, x13, x12, lsl #32
    adcs  x14, x14, x21
    adcs  x11, x11, x22
    adc   x12, x23, xzr
    lsr   x21, x13, #32
    subs  x22, x13, x13, lsl #32
    sbc   x23, x13, x21
    adds  x14, x14, x13, lsl #32
    adcs  x11, x11, x21
    adcs  x12, x12, x22
    adc   x13, x23, xzr
    lsr   x21, x14, #32
    subs  x22, x14, x14, lsl #32
    sbc   x23, x14, x21
    adds  x11, x11, x14, lsl #32
    adcs  x12, x12, x21
    adcs  x13, x13, x22
    adc   x14, x23, xzr
    adds  x15, x15, x11
    adcs  x16, x16, x12
    adcs  x17, x17, x13
    adcs  x19, x19, x14
    csetm x24, cs
    and   x21, x24, #0xffffffff00000000
    and   x22, x24, #0xfffffffe
    adds  x3, x15, x24, lsr #63
    adcs  x4, x16, x21
    adcs  x5, x17, x24
    adc   x6, x19, x22
.endm

// Exact 3-wise independent 6-chunk (43+43+42 + 43+43+42 = 256b) simple tabulation hash.
// Inputs: x3..x6 = canonical 256-bit x, x29 = const uint64_t *tab_ptrs[6].
// Outputs: x14, x15 = 128-bit hash (h0, h1). Preserves x3..x6, x25..x30.
.macro P256_HASH_TAB6_INL
    ldp   x7, x8, [x29]
    and   x10, x3, #0x7ffffffffff
    add   x9, x7, x10, lsl #4
    ldp   x14, x15, [x9]
    extr  x10, x4, x3, #43
    and   x10, x10, #0x7ffffffffff
    add   x9, x8, x10, lsl #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    ldp   x7, x8, [x29, #16]
    lsr   x10, x4, #22
    add   x9, x7, x10, lsl #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    and   x10, x5, #0x7ffffffffff
    add   x9, x8, x10, lsl #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    ldp   x7, x8, [x29, #32]
    extr  x10, x6, x5, #43
    and   x10, x10, #0x7ffffffffff
    add   x9, x7, x10, lsl #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    lsr   x10, x6, #22
    add   x9, x8, x10, lsl #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
.endm

// ============================================================================
// p256_batch_fwd_loop(uint64_t *dx_arr, uint64_t *prod_arr,
//                     const uint64_t *x_pt, const uint64_t *y_pts,
//                     uint64_t n_pairs)
// Sets prod_arr[0] = R mod p. For j = 0..n_pairs-1:
//   dx_arr[j] = (y_pts[j].x - x_pt.x) mod p (canonical)
//   if dx_arr[j] == 0: returns j + 1 immediately
//   prod_arr[j+1] = mont_mul_lazy(prod_arr[j], dx_arr[j])
// Returns 0 if all dx_arr[j] != 0.
// ============================================================================
.globl p256_batch_fwd_loop
.globl _p256_batch_fwd_loop
p256_batch_fwd_loop:
_p256_batch_fwd_loop:
    sub   sp, sp, #128
    stp   x19, x20, [sp, #0]
    stp   x21, x22, [sp, #16]
    stp   x23, x24, [sp, #32]
    stp   x25, x26, [sp, #48]
    stp   x27, x28, [sp, #64]
    stp   x29, x30, [sp, #80]

    mov   x25, x0
    mov   x26, x1
    mov   x27, x2
    mov   x28, x3
    mov   x29, #0
    mov   x30, x4

    // prod_arr[0] = R mod p = 2^256 - p
    mov   x7, #1
    mov   x8, #0xffffffff00000000
    mov   x9, #-1
    mov   x10, #0xfffffffe
    stp   x7, x8, [x26]
    stp   x9, x10, [x26, #16]
    cbz   x30, L_bfwd_ok

L_bfwd_loop:
    ldp   x3, x4, [x28]
    ldp   x5, x6, [x28, #16]
    ldp   x7, x8, [x27]
    ldp   x9, x10, [x27, #16]
    P256_MOD_SUB_REG_INL
    stp   x3, x4, [x25]
    stp   x5, x6, [x25, #16]
    orr   x7, x3, x4
    orr   x8, x5, x6
    orr   x7, x7, x8
    cbz   x7, L_bfwd_zero

    // dx is already in x3..x6; load prod[j] into x7..x10
    ldp   x7, x8, [x26]
    ldp   x9, x10, [x26, #16]
    P256_MONT_MUL_REG_INL
    stp   x3, x4, [x26, #32]
    stp   x5, x6, [x26, #48]

    add   x25, x25, #32
    add   x26, x26, #32
    add   x28, x28, #64
    add   x29, x29, #1
    cmp   x29, x30
    b.lo  L_bfwd_loop

L_bfwd_ok:
    mov   x0, #0
    b     L_bfwd_done

L_bfwd_zero:
    add   x0, x29, #1

L_bfwd_done:
    ldp   x29, x30, [sp, #80]
    ldp   x27, x28, [sp, #64]
    ldp   x25, x26, [sp, #48]
    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #128
    ret

// ============================================================================
// p256_bwd_dual_hash_stage0_loop(
//     const uint64_t *x_pt,           // x0: canonical (x0, y0)
//     const uint64_t *y_pts,          // x1: n_pairs canonical (x1_j, y1_j)
//     const uint64_t *prod_arr,       // x2: n_pairs lazy prefix products
//     const uint64_t *dx_arr,         // x3: n_pairs canonical dx_j
//     uint64_t *inv_acc,              // x4: in/out lazy running inverse
//     const uint64_t *const tab[6],   // x5: 6 pointers for 43/42-bit tabulation
//     uint64_t *out_ptrs_ends,        // x6: Stage-0 [cur_ptr, end_ptr] x 2^36
//     const uint64_t *params)         // x7: {row_lo, row_hi, n_pairs}
// Fused backward batch-inversion + dual-pair x-coordinate + 6-chunk tabulation
// hash + Stage-0 radix-2^36 scatter directly from registers.
// Stack frame: 256 bytes (64-byte aligned).
//   [sp, #0..31]   = dinv
//   [sp, #32..63]  = inv_acc
//   [sp, #64..95]  = sx = (x0 + x1) mod p (canonical)
//   [sp, #96..111] = row_lo, row_hi
//   [sp, #112..127]= inv_acc_ptr, out_ptrs_ends
//   [sp, #128..223]= saved x19..x30
// ============================================================================
.globl p256_bwd_dual_hash_stage0_loop
.globl _p256_bwd_dual_hash_stage0_loop
p256_bwd_dual_hash_stage0_loop:
_p256_bwd_dual_hash_stage0_loop:
    sub   sp, sp, #256
    stp   x19, x20, [sp, #128]
    stp   x21, x22, [sp, #144]
    stp   x23, x24, [sp, #160]
    stp   x25, x26, [sp, #176]
    stp   x27, x28, [sp, #192]
    stp   x29, x30, [sp, #208]

    ldr   x30, [x7, #16]
    cbz   x30, L_bdhs_done
    ldp   x8, x9, [x7]
    stp   x8, x9, [sp, #96]
    stp   x4, x6, [sp, #112]

    // Copy inv_acc to [sp, #32]
    ldp   x8, x9, [x4]
    ldp   x10, x11, [x4, #16]
    stp   x8, x9, [sp, #32]
    stp   x10, x11, [sp, #48]

    sub   x30, x30, #1
    add   x25, x1, x30, lsl #6
    mov   x26, x0
    add   x27, x2, x30, lsl #5
    add   x28, x3, x30, lsl #5
    mov   x29, x5

L_bdhs_loop:
    // 1. dinv = mont_mul_lazy(inv_acc, prod_arr[j]) -> [sp, #0]
    ldp   x3, x4, [sp, #32]
    ldp   x5, x6, [sp, #48]
    ldp   x7, x8, [x27]
    ldp   x9, x10, [x27, #16]
    P256_MONT_MUL_REG_INL
    stp   x3, x4, [sp, #0]
    stp   x5, x6, [sp, #16]

    // 2. inv_acc = mont_mul_lazy(inv_acc, dx_arr[j]) -> [sp, #32]
    ldp   x3, x4, [sp, #32]
    ldp   x5, x6, [sp, #48]
    ldp   x7, x8, [x28]
    ldp   x9, x10, [x28, #16]
    P256_MONT_MUL_REG_INL
    stp   x3, x4, [sp, #32]
    stp   x5, x6, [sp, #48]

    // 3. sx = (x0 + x1) mod p (canonical) -> [sp, #64]
    ldp   x3, x4, [x26]
    ldp   x5, x6, [x26, #16]
    ldp   x7, x8, [x25]
    ldp   x9, x10, [x25, #16]
    P256_MOD_ADD_REG_INL
    stp   x3, x4, [sp, #64]
    stp   x5, x6, [sp, #80]

    // 4. a = (y1 - y0) mod p -> s_plus = a * dinv -> s_plus^2 -> x_plus (all in x3..x6!)
    ldp   x3, x4, [x25, #32]
    ldp   x5, x6, [x25, #48]
    ldp   x7, x8, [x26, #32]
    ldp   x9, x10, [x26, #48]
    P256_MOD_SUB_REG_INL
    ldp   x7, x8, [sp, #0]
    ldp   x9, x10, [sp, #16]
    P256_MONT_MUL_REG_INL
    P256_MONT_SQR_REG_INL
    ldp   x7, x8, [sp, #64]
    ldp   x9, x10, [sp, #80]
    P256_LAZY_CANON_SUB_REG_INL

    // 5. Hash x_plus (x3..x6) -> (x14, x15) and Stage-0 scatter directly from registers
    P256_HASH_TAB6_INL
    and   x10, x14, #0xfffffffff
    ldr   x11, [sp, #120]
    add   x11, x11, x10, lsl #4
    ldp   x12, x13, [x11]
    cmp   x12, x13
    b.hs  L_bdhs_skip_plus
    lsl   x10, x30, #1
    orr   x10, x10, #1
    ldp   x16, x17, [sp, #96]
    adds  x16, x16, x10
    adc   x17, x17, xzr
    stp   x3, x4, [x12]
    stp   x5, x6, [x12, #16]
    stp   x16, x17, [x12, #32]
    stp   x14, x15, [x12, #48]
    add   x12, x12, #64
    str   x12, [x11]
L_bdhs_skip_plus:

    // 6. b = lazy1(y1 + y0) -> s_minus = b * dinv -> s_minus^2 -> x_minus (all in x3..x6!)
    ldp   x3, x4, [x25, #32]
    ldp   x5, x6, [x25, #48]
    ldp   x7, x8, [x26, #32]
    ldp   x9, x10, [x26, #48]
    P256_LAZY_ADD1_REG_INL
    ldp   x7, x8, [sp, #0]
    ldp   x9, x10, [sp, #16]
    P256_MONT_MUL_REG_INL
    P256_MONT_SQR_REG_INL
    ldp   x7, x8, [sp, #64]
    ldp   x9, x10, [sp, #80]
    P256_LAZY_CANON_SUB_REG_INL

    // 7. Hash x_minus (x3..x6) -> (x14, x15) and Stage-0 scatter directly from registers
    P256_HASH_TAB6_INL
    and   x10, x14, #0xfffffffff
    ldr   x11, [sp, #120]
    add   x11, x11, x10, lsl #4
    ldp   x12, x13, [x11]
    cmp   x12, x13
    b.hs  L_bdhs_skip_minus
    lsl   x10, x30, #1
    orr   x10, x10, #1
    ldp   x16, x17, [sp, #96]
    subs  x16, x16, x10
    sbc   x17, x17, xzr
    stp   x3, x4, [x12]
    stp   x5, x6, [x12, #16]
    stp   x16, x17, [x12, #32]
    stp   x14, x15, [x12, #48]
    add   x12, x12, #64
    str   x12, [x11]
L_bdhs_skip_minus:

    sub   x25, x25, #64
    sub   x27, x27, #32
    sub   x28, x28, #32
    subs  x30, x30, #1
    b.pl  L_bdhs_loop

    // Write updated inv_acc back to caller
    ldr   x4, [sp, #112]
    ldp   x8, x9, [sp, #32]
    ldp   x10, x11, [sp, #48]
    stp   x8, x9, [x4]
    stp   x10, x11, [x4, #16]

L_bdhs_done:
    ldp   x29, x30, [sp, #208]
    ldp   x27, x28, [sp, #192]
    ldp   x25, x26, [sp, #176]
    ldp   x23, x24, [sp, #160]
    ldp   x21, x22, [sp, #144]
    ldp   x19, x20, [sp, #128]
    add   sp, sp, #256
    ret

// ============================================================================
// p256_route_stage1(const uint64_t *in_buf, uint64_t *out_ptrs_ends,
//                   uint64_t count)
// Stage-1 radix-2^36 scatter: digit = (hash[0] >> 36) | ((hash[1]&0xff)<<28).
// Drops packet cleanly if cur_ptr >= end_ptr.
// ============================================================================
.globl p256_route_stage1
.globl _p256_route_stage1
p256_route_stage1:
_p256_route_stage1:
    cbz   x2, L_rs1_done
L_rs1_loop:
    ldp   x4, x5, [x0, #48]
    lsr   x6, x4, #36
    bfi   x6, x5, #28, #8
    add   x14, x1, x6, lsl #4
    ldp   x7, x15, [x14]
    cmp   x7, x15
    b.hs  L_rs1_skip
    ldp   x8, x9, [x0]
    ldp   x10, x11, [x0, #16]
    ldp   x12, x13, [x0, #32]
    stp   x8, x9, [x7]
    stp   x10, x11, [x7, #16]
    stp   x12, x13, [x7, #32]
    stp   x4, x5, [x7, #48]
    add   x7, x7, #64
    str   x7, [x14]
L_rs1_skip:
    add   x0, x0, #64
    subs  x2, x2, #1
    b.ne  L_rs1_loop
L_rs1_done:
    ret

// ============================================================================
// p256_home_insert_and_probe_batch(
//     uint64_t *own_arena,          // x0
//     uint64_t *own_buckets,        // x1
//     uint64_t *own_top_ptr,        // x2
//     uint64_t own_cap,             // x3
//     const uint64_t *other_arena,  // x4
//     const uint64_t *other_buckets,// x5
//     const uint64_t *pkts,         // x6: array of count 64B packets
//     uint64_t *io)                 // x7: {count, match_own[2], match_other[2]}
// Batched fused home-node insert-and-probe keeping own_top in register x19.
// Bucket index b = pkt.hash[1] >> 9 (55 bits for B_BUCKETS = 2^55).
// Returns 1 on match (writing own & other indices to io[1..4]), 0 on miss.
// ============================================================================
.globl p256_home_insert_and_probe_batch
.globl _p256_home_insert_and_probe_batch
p256_home_insert_and_probe_batch:
_p256_home_insert_and_probe_batch:
    sub   sp, sp, #64
    stp   x19, x20, [sp, #0]
    stp   x21, x22, [sp, #16]

    ldr   x20, [x7]
    cbz   x20, L_hipb_none
    ldr   x19, [x2]
    mov   x21, x0
    mov   x22, x1

L_hipb_pkt_loop:
    ldr   x9, [x6, #56]
    lsr   x9, x9, #9
    ldp   x10, x11, [x6]
    ldp   x12, x13, [x6, #16]

    // 1. Insert into own arena & bucket chain (if space remains)
    cmp   x19, x3
    b.hs  L_hipb_probe
    ldr   x15, [x22, x9, lsl #3]
    add   x16, x21, x19, lsl #6
    ldp   x17, x8, [x6, #32]
    stp   x10, x11, [x16]
    stp   x12, x13, [x16, #16]
    stp   x17, x8, [x16, #32]
    stp   x15, xzr, [x16, #48]
    add   x19, x19, #1
    str   x19, [x22, x9, lsl #3]

L_hipb_probe:
    // 2. Probe other table's bucket chain using x10..x13 already in registers
    ldr   x14, [x5, x9, lsl #3]
    cbz   x14, L_hipb_next
L_hipb_chain_loop:
    sub   x15, x14, #1
    add   x15, x4, x15, lsl #6
    ldp   x16, x17, [x15]
    ldp   x0, x1, [x15, #16]
    eor   x16, x16, x10
    eor   x17, x17, x11
    eor   x0, x0, x12
    eor   x1, x1, x13
    orr   x16, x16, x17
    orr   x0, x0, x1
    orr   x16, x16, x0
    cbz   x16, L_hipb_hit
    ldr   x14, [x15, #48]
    cbnz  x14, L_hipb_chain_loop

L_hipb_next:
    add   x6, x6, #64
    subs  x20, x20, #1
    b.ne  L_hipb_pkt_loop

    str   x19, [x2]
L_hipb_none:
    mov   x0, #0
    b     L_hipb_done

L_hipb_hit:
    str   x19, [x2]
    ldp   x16, x17, [x6, #32]
    stp   x16, x17, [x7, #8]
    ldp   x16, x17, [x15, #32]
    stp   x16, x17, [x7, #24]
    mov   x0, #1

L_hipb_done:
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #64
    ret

// ============================================================================
// p256_zero_buckets(uint64_t *buckets, uint64_t n_blocks_of_16)
// 8x-unrolled bucket-array zeroing: clears 16 x 8-byte (128B) buckets per
// loop iteration in 11 instructions (0.6875 instructions/bucket).
// ============================================================================
.globl p256_zero_buckets
.globl _p256_zero_buckets
p256_zero_buckets:
_p256_zero_buckets:
    cbz   x1, L_zbk_done
L_zbk_loop:
    stp   xzr, xzr, [x0, #0]
    stp   xzr, xzr, [x0, #16]
    stp   xzr, xzr, [x0, #32]
    stp   xzr, xzr, [x0, #48]
    stp   xzr, xzr, [x0, #64]
    stp   xzr, xzr, [x0, #80]
    stp   xzr, xzr, [x0, #96]
    stp   xzr, xzr, [x0, #112]
    add   x0, x0, #128
    subs  x1, x1, #1
    b.ne  L_zbk_loop
L_zbk_done:
    ret
