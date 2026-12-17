// NIST P-256 (secp256r1) fused pure ARMv8.0 scalar AArch64 hot-loop kernels
// for Zero-Heuristic Interleaved Single-Table Dual-Pair BSGS (v2).
// Pure ARMv8.0 scalar AArch64 (general-purpose registers only, no SIMD/NEON,
// no LS64, no x18). All stack frames are 64-byte aligned (multiples of 64B).

.text
.align 4

// ============================================================================
// Inlined lazy [0, 2^256-1] & canonical field-arithmetic macros
// ============================================================================
.macro P256_MOD_SUB_INL
    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
    ldp   x7, x8, [x2]
    ldp   x9, x10, [x2, #16]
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
    stp   x3, x4, [x0]
    stp   x5, x6, [x0, #16]
.endm

.macro P256_LAZY_ADD_INL
    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
    ldp   x7, x8, [x2]
    ldp   x9, x10, [x2, #16]
    adds  x3, x3, x7
    adcs  x4, x4, x8
    adcs  x5, x5, x9
    adcs  x6, x6, x10
    csetm x11, cs
    and   x12, x11, #1
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    adds  x3, x3, x12
    adcs  x4, x4, x13
    adcs  x5, x5, x11
    adcs  x6, x6, x14
    csetm x11, cs
    and   x12, x11, #1
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    adds  x3, x3, x12
    adcs  x4, x4, x13
    adcs  x5, x5, x11
    adc   x6, x6, x14
    stp   x3, x4, [x0]
    stp   x5, x6, [x0, #16]
.endm

// Computes canonical r = (a - b) mod p in [0, p-1] for lazy a, b in [0, 2^256-1].
// Leaves canonical limbs in x3..x6 and stores to [x0].
.macro P256_LAZY_SUB_CANON_INL
    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
    ldp   x7, x8, [x2]
    ldp   x9, x10, [x2, #16]
    subs  x3, x3, x7
    sbcs  x4, x4, x8
    sbcs  x5, x5, x9
    sbcs  x6, x6, x10
    csetm x11, cc
    and   x12, x11, #1
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    subs  x3, x3, x12
    sbcs  x4, x4, x13
    sbcs  x5, x5, x11
    sbcs  x6, x6, x14
    csetm x11, cc
    and   x12, x11, #1
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    subs  x3, x3, x12
    sbcs  x4, x4, x13
    sbcs  x5, x5, x11
    sbc   x6, x6, x14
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
    stp   x3, x4, [x0]
    stp   x5, x6, [x0, #16]
.endm

.macro P256_MONT_MUL_LAZY_INL
    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
    ldp   x7, x8, [x2]
    ldp   x9, x10, [x2, #16]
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
    and   x20, x24, #1
    and   x21, x24, #0xffffffff00000000
    and   x22, x24, #0xfffffffe
    adds  x15, x15, x20
    adcs  x16, x16, x21
    adcs  x17, x17, x24
    adc   x19, x19, x22
    stp   x15, x16, [x0]
    stp   x17, x19, [x0, #16]
.endm

.macro P256_MONT_SQR_LAZY_INL
    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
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
    and   x20, x24, #1
    and   x21, x24, #0xffffffff00000000
    and   x22, x24, #0xfffffffe
    adds  x15, x15, x20
    adcs  x16, x16, x21
    adcs  x17, x17, x24
    adc   x19, x19, x22
    stp   x15, x16, [x0]
    stp   x17, x19, [x0, #16]
.endm

// Exact 3-wise independent 8-chunk 32-bit simple tabulation hash.
// Inputs: x3..x6 = canonical 256-bit x, x29 = const uint64_t *tab_ptrs[8].
// Outputs: x14, x15 = 128-bit hash (h0, h1). Preserves x3..x6, x25..x30.
.macro P256_HASH_TAB8_INL
    ldp   x7, x8, [x29]
    add   x9, x7, w3, uxtw #4
    ldp   x14, x15, [x9]
    lsr   x10, x3, #32
    add   x9, x8, x10, lsl #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    ldp   x7, x8, [x29, #16]
    add   x9, x7, w4, uxtw #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    lsr   x10, x4, #32
    add   x9, x8, x10, lsl #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    ldp   x7, x8, [x29, #32]
    add   x9, x7, w5, uxtw #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    lsr   x10, x5, #32
    add   x9, x8, x10, lsl #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    ldp   x7, x8, [x29, #48]
    add   x9, x7, w6, uxtw #4
    ldp   x11, x12, [x9]
    eor   x14, x14, x11
    eor   x15, x15, x12
    lsr   x10, x6, #32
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
    mov   x5, #1
    mov   x6, #0xffffffff00000000
    mov   x7, #-1
    mov   x8, #0xfffffffe
    stp   x5, x6, [x26]
    stp   x7, x8, [x26, #16]
    cbz   x30, L_bfwd_ok

L_bfwd_loop:
    mov   x0, x25
    mov   x1, x28
    mov   x2, x27
    P256_MOD_SUB_INL
    orr   x7, x3, x4
    orr   x8, x5, x6
    orr   x7, x7, x8
    cbz   x7, L_bfwd_zero

    add   x0, x26, #32
    mov   x1, x26
    mov   x2, x25
    P256_MONT_MUL_LAZY_INL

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
// p256_batch_bwd_loop(uint64_t *dinv_arr, uint64_t *inv_acc,
//                     const uint64_t *prod_arr, const uint64_t *dx_arr,
//                     uint64_t n_pairs)
// For j = n_pairs-1 down to 0:
//   dinv_arr[j] = mont_mul_lazy(inv_acc, prod_arr[j])
//   inv_acc     = mont_mul_lazy(inv_acc, dx_arr[j])
// ============================================================================
.globl p256_batch_bwd_loop
.globl _p256_batch_bwd_loop
p256_batch_bwd_loop:
_p256_batch_bwd_loop:
    sub   sp, sp, #128
    stp   x19, x20, [sp, #0]
    stp   x21, x22, [sp, #16]
    stp   x23, x24, [sp, #32]
    stp   x25, x26, [sp, #48]
    stp   x27, x28, [sp, #64]
    stp   x29, x30, [sp, #80]

    cbz   x4, L_bbwd_done
    sub   x5, x4, #1
    lsl   x5, x5, #5
    add   x25, x0, x5
    mov   x26, x1
    add   x27, x2, x5
    add   x28, x3, x5
    mov   x29, x4

L_bbwd_loop:
    mov   x0, x25
    mov   x1, x26
    mov   x2, x27
    P256_MONT_MUL_LAZY_INL

    mov   x0, x26
    mov   x1, x26
    mov   x2, x28
    P256_MONT_MUL_LAZY_INL

    sub   x25, x25, #32
    sub   x27, x27, #32
    sub   x28, x28, #32
    subs  x29, x29, #1
    b.ne  L_bbwd_loop

L_bbwd_done:
    ldp   x29, x30, [sp, #80]
    ldp   x27, x28, [sp, #64]
    ldp   x25, x26, [sp, #48]
    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #128
    ret

// ============================================================================
// p256_dual_x_hash_loop(uint64_t *pkt_out, const uint64_t *x_pt,
//                       const uint64_t *y_pts, const uint64_t *dinv_arr,
//                       const uint64_t *const tab_ptrs[8],
//                       uint64_t row_lo, uint64_t row_hi, uint64_t n_pairs)
// For j = 0..n_pairs-1, computes canonical x(X+Y_j), x(X-Y_j) in Montgomery
// domain, hashes each with 8-chunk 32-bit exact 3-wise simple tabulation,
// and writes two 64B packets (x[0..3], idx[0..1], h[0..1]) to pkt_out.
// ============================================================================
.globl p256_dual_x_hash_loop
.globl _p256_dual_x_hash_loop
p256_dual_x_hash_loop:
_p256_dual_x_hash_loop:
    sub   sp, sp, #320
    stp   x19, x20, [sp, #160]
    stp   x21, x22, [sp, #176]
    stp   x23, x24, [sp, #192]
    stp   x25, x26, [sp, #208]
    stp   x27, x28, [sp, #224]
    stp   x29, x30, [sp, #240]
    stp   x5, x6, [sp, #256]
    str   x7, [sp, #272]

    cbz   x7, L_dxh_done
    mov   x25, x0
    mov   x26, x1
    mov   x27, x2
    mov   x28, x3
    mov   x29, x4
    mov   x30, #0

L_dxh_loop:
    // [sp, #0] = a = y1 - y0 (canonical)
    mov   x0, sp
    add   x1, x27, #32
    add   x2, x26, #32
    P256_MOD_SUB_INL

    // [sp, #32] = b = y1 + y0 (lazy)
    add   x0, sp, #32
    add   x1, x27, #32
    add   x2, x26, #32
    P256_LAZY_ADD_INL

    // [sp, #64] = s_plus = a * dinv
    add   x0, sp, #64
    mov   x1, sp
    mov   x2, x28
    P256_MONT_MUL_LAZY_INL

    // [sp, #96] = s_minus = b * dinv
    add   x0, sp, #96
    add   x1, sp, #32
    mov   x2, x28
    P256_MONT_MUL_LAZY_INL

    // [sp, #0] = s_plus^2
    mov   x0, sp
    add   x1, sp, #64
    P256_MONT_SQR_LAZY_INL

    // [sp, #32] = s_minus^2
    add   x0, sp, #32
    add   x1, sp, #96
    P256_MONT_SQR_LAZY_INL

    // [sp, #128] = sx = x0 + x1 (lazy)
    add   x0, sp, #128
    mov   x1, x26
    mov   x2, x27
    P256_LAZY_ADD_INL

    // pkt_out[0..3] = canonical x_plus = s_plus^2 - sx (leaves limbs in x3..x6)
    mov   x0, x25
    mov   x1, sp
    add   x2, sp, #128
    P256_LAZY_SUB_CANON_INL
    P256_HASH_TAB8_INL
    lsl   x10, x30, #1
    orr   x10, x10, #1
    ldp   x11, x12, [sp, #256]
    adds  x16, x11, x10
    adc   x17, x12, xzr
    stp   x16, x17, [x25, #32]
    stp   x14, x15, [x25, #48]

    // pkt_out[8..11] = canonical x_minus = s_minus^2 - sx (leaves limbs in x3..x6)
    add   x0, x25, #64
    add   x1, sp, #32
    add   x2, sp, #128
    P256_LAZY_SUB_CANON_INL
    P256_HASH_TAB8_INL
    lsl   x10, x30, #1
    orr   x10, x10, #1
    ldp   x11, x12, [sp, #256]
    subs  x16, x11, x10
    sbc   x17, x12, xzr
    stp   x16, x17, [x25, #96]
    stp   x14, x15, [x25, #112]

    add   x25, x25, #128
    add   x27, x27, #64
    add   x28, x28, #32
    add   x30, x30, #1
    ldr   x7, [sp, #272]
    cmp   x30, x7
    b.lo  L_dxh_loop

L_dxh_done:
    ldp   x29, x30, [sp, #240]
    ldp   x27, x28, [sp, #224]
    ldp   x25, x26, [sp, #208]
    ldp   x23, x24, [sp, #192]
    ldp   x21, x22, [sp, #176]
    ldp   x19, x20, [sp, #160]
    add   sp, sp, #320
    ret

// ============================================================================
// p256_route_stage0(const uint64_t *in_buf, uint64_t *out_ptrs_ends,
//                   uint64_t count)
// Stage-0 radix-2^36 scatter: digit = hash[0] & ((1<<36)-1).
// Drops packet cleanly if cur_ptr >= end_ptr.
// ============================================================================
.globl p256_route_stage0
.globl _p256_route_stage0
p256_route_stage0:
_p256_route_stage0:
    cbz   x2, L_rs0_done
L_rs0_loop:
    ldp   x4, x5, [x0, #48]
    and   x6, x4, #0xfffffffff
    add   x14, x1, x6, lsl #4
    ldp   x7, x15, [x14]
    cmp   x7, x15
    b.hs  L_rs0_skip
    ldp   x8, x9, [x0]
    ldp   x10, x11, [x0, #16]
    ldp   x12, x13, [x0, #32]
    stp   x8, x9, [x7]
    stp   x10, x11, [x7, #16]
    stp   x12, x13, [x7, #32]
    stp   x4, x5, [x7, #48]
    add   x7, x7, #64
    str   x7, [x14]
L_rs0_skip:
    add   x0, x0, #64
    subs  x2, x2, #1
    b.ne  L_rs0_loop
L_rs0_done:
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
// p256_home_insert_and_probe(uint64_t *own_arena, uint64_t *own_buckets,
//                            uint64_t *own_top_ptr, uint64_t own_cap,
//                            const uint64_t *other_arena,
//                            const uint64_t *other_buckets,
//                            const uint64_t *pkt, uint64_t out_match_idx[2])
// Fused interleaved home-node operation:
//   1. Loads pkt.x[0..3] and bucket index b = pkt.hash[1] >> 8 (56 bits).
//   2. Inserts pkt into own_arena / own_buckets[b] if *own_top_ptr < own_cap.
//   3. Probes other_buckets[b] / other_arena for exact 256-bit x match.
// Returns 1 on match (writing matched idx[0..1] to out_match_idx), 0 on miss.
// ============================================================================
.globl p256_home_insert_and_probe
.globl _p256_home_insert_and_probe
p256_home_insert_and_probe:
_p256_home_insert_and_probe:
    ldr   x9, [x6, #56]
    lsr   x9, x9, #8
    ldp   x10, x11, [x6]
    ldp   x12, x13, [x6, #16]

    // 1. Insert into own arena & bucket chain (if space remains)
    ldr   x14, [x2]
    cmp   x14, x3
    b.hs  L_hip_probe
    ldr   x15, [x1, x9, lsl #3]
    add   x16, x0, x14, lsl #6
    ldp   x17, x8, [x6, #32]
    stp   x10, x11, [x16]
    stp   x12, x13, [x16, #16]
    stp   x17, x8, [x16, #32]
    stp   x15, xzr, [x16, #48]
    add   x14, x14, #1
    str   x14, [x2]
    str   x14, [x1, x9, lsl #3]

L_hip_probe:
    // 2. Probe other table's bucket chain using x10..x13 already in registers
    ldr   x14, [x5, x9, lsl #3]
    cbz   x14, L_hip_miss
L_hip_loop:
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
    cbz   x16, L_hip_hit
    ldr   x14, [x15, #48]
    cbnz  x14, L_hip_loop
L_hip_miss:
    mov   x0, #0
    ret
L_hip_hit:
    ldp   x16, x17, [x15, #32]
    stp   x16, x17, [x7]
    mov   x0, #1
    ret
