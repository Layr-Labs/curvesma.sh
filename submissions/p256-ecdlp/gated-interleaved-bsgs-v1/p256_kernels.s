// NIST P-256 (secp256r1) pure scalar AArch64 hot-loop kernels for
// Zero-Heuristic Single-Table Gated Dual-Pair BSGS.
// Pure scalar AArch64 (general-purpose registers only, no SIMD/NEON, no x18).
// All stack frames are 64-byte aligned (multiples of 64 bytes).

.text
.align 4

// ============================================================================
// Inlined field-arithmetic macros (identical to p256_arith.s without ret/frame)
// ============================================================================
.macro P256_MOD_ADD_INL
    ldp  x3, x4, [x1]
    ldp  x5, x6, [x1, #16]
    ldp  x7, x8, [x2]
    ldp  x9, x10, [x2, #16]
    adds x3, x3, x7
    adcs x4, x4, x8
    adcs x5, x5, x9
    adcs x6, x6, x10
    adc  x11, xzr, xzr
    mov  x12, #-1
    mov  x13, #0xffffffff
    mov  x15, #0xffffffff00000001
    subs x7, x3, x12
    sbcs x8, x4, x13
    sbcs x9, x5, xzr
    sbcs x10, x6, x15
    sbcs xzr, x11, xzr
    csel x3, x7, x3, cs
    csel x4, x8, x4, cs
    csel x5, x9, x5, cs
    csel x6, x10, x6, cs
    stp  x3, x4, [x0]
    stp  x5, x6, [x0, #16]
.endm

.macro P256_MOD_SUB_INL
    ldp  x3, x4, [x1]
    ldp  x5, x6, [x1, #16]
    ldp  x7, x8, [x2]
    ldp  x9, x10, [x2, #16]
    subs x3, x3, x7
    sbcs x4, x4, x8
    sbcs x5, x5, x9
    sbcs x6, x6, x10
    csetm x11, cc
    and  x13, x11, #0xffffffff
    and  x15, x11, #0xffffffff00000001
    adds x3, x3, x11
    adcs x4, x4, x13
    adcs x5, x5, xzr
    adc  x6, x6, x15
    stp  x3, x4, [x0]
    stp  x5, x6, [x0, #16]
.endm

.macro P256_MONT_MUL_INL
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
    lsl   x20, x11, #32
    lsr   x21, x11, #32
    subs  x22, x11, x20
    sbc   x23, x11, x21
    adds  x12, x12, x20
    adcs  x13, x13, x21
    adcs  x14, x14, x22
    adc   x11, x23, xzr
    lsl   x20, x12, #32
    lsr   x21, x12, #32
    subs  x22, x12, x20
    sbc   x23, x12, x21
    adds  x13, x13, x20
    adcs  x14, x14, x21
    adcs  x11, x11, x22
    adc   x12, x23, xzr
    lsl   x20, x13, #32
    lsr   x21, x13, #32
    subs  x22, x13, x20
    sbc   x23, x13, x21
    adds  x14, x14, x20
    adcs  x11, x11, x21
    adcs  x12, x12, x22
    adc   x13, x23, xzr
    lsl   x20, x14, #32
    lsr   x21, x14, #32
    subs  x22, x14, x20
    sbc   x23, x14, x21
    adds  x11, x11, x20
    adcs  x12, x12, x21
    adcs  x13, x13, x22
    adc   x14, x23, xzr
    adds  x15, x15, x11
    adcs  x16, x16, x12
    adcs  x17, x17, x13
    adcs  x19, x19, x14
    adc   x24, xzr, xzr
    mov   x20, #-1
    mov   x21, #0xffffffff
    mov   x23, #0xffffffff00000001
    subs  x3, x15, x20
    sbcs  x4, x16, x21
    sbcs  x5, x17, xzr
    sbcs  x6, x19, x23
    sbcs  xzr, x24, xzr
    csel  x15, x3, x15, cs
    csel  x16, x4, x16, cs
    csel  x17, x5, x17, cs
    csel  x19, x6, x19, cs
    stp   x15, x16, [x0]
    stp   x17, x19, [x0, #16]
.endm

.macro P256_MONT_SQR_INL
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
    lsl   x20, x11, #32
    lsr   x21, x11, #32
    subs  x22, x11, x20
    sbc   x23, x11, x21
    adds  x12, x12, x20
    adcs  x13, x13, x21
    adcs  x14, x14, x22
    adc   x11, x23, xzr
    lsl   x20, x12, #32
    lsr   x21, x12, #32
    subs  x22, x12, x20
    sbc   x23, x12, x21
    adds  x13, x13, x20
    adcs  x14, x14, x21
    adcs  x11, x11, x22
    adc   x12, x23, xzr
    lsl   x20, x13, #32
    lsr   x21, x13, #32
    subs  x22, x13, x20
    sbc   x23, x13, x21
    adds  x14, x14, x20
    adcs  x11, x11, x21
    adcs  x12, x12, x22
    adc   x13, x23, xzr
    lsl   x20, x14, #32
    lsr   x21, x14, #32
    subs  x22, x14, x20
    sbc   x23, x14, x21
    adds  x11, x11, x20
    adcs  x12, x12, x21
    adcs  x13, x13, x22
    adc   x14, x23, xzr
    adds  x15, x15, x11
    adcs  x16, x16, x12
    adcs  x17, x17, x13
    adcs  x19, x19, x14
    adc   x24, xzr, xzr
    mov   x20, #-1
    mov   x21, #0xffffffff
    mov   x23, #0xffffffff00000001
    subs  x3, x15, x20
    sbcs  x4, x16, x21
    sbcs  x5, x17, xzr
    sbcs  x6, x19, x23
    sbcs  xzr, x24, xzr
    csel  x15, x3, x15, cs
    csel  x16, x4, x16, cs
    csel  x17, x5, x17, cs
    csel  x19, x6, x19, cs
    stp   x15, x16, [x0]
    stp   x17, x19, [x0, #16]
.endm

// ============================================================================
// p256_dual_x_pair(uint64_t x_plus[4], uint64_t x_minus[4],
//                  const uint64_t pt0[8], const uint64_t pt1[8],
//                  const uint64_t d_inv[4])
// Computes x(pt0 + pt1) and x(pt0 - pt1) in Montgomery form given
// d_inv = (x1 - x0)^{-1} * R mod p.
// ============================================================================
.globl p256_dual_x_pair
.globl _p256_dual_x_pair
p256_dual_x_pair:
_p256_dual_x_pair:
    sub   sp, sp, #256
    stp   x19, x20, [sp, #160]
    stp   x21, x22, [sp, #176]
    stp   x23, x24, [sp, #192]
    stp   x25, x26, [sp, #208]
    stp   x27, x28, [sp, #224]
    stp   x29, x30, [sp, #240]

    mov   x25, x0
    mov   x26, x1
    mov   x27, x2
    mov   x28, x3
    mov   x29, x4

    // [sp, #0] = a = y1 - y0
    mov   x0, sp
    add   x1, x28, #32
    add   x2, x27, #32
    P256_MOD_SUB_INL

    // [sp, #32] = b = y1 + y0
    add   x0, sp, #32
    add   x1, x28, #32
    add   x2, x27, #32
    P256_MOD_ADD_INL

    // [sp, #64] = s_plus = a * d_inv
    add   x0, sp, #64
    mov   x1, sp
    mov   x2, x29
    P256_MONT_MUL_INL

    // [sp, #96] = s_minus = b * d_inv
    add   x0, sp, #96
    add   x1, sp, #32
    mov   x2, x29
    P256_MONT_MUL_INL

    // [sp, #0] = s_plus^2
    mov   x0, sp
    add   x1, sp, #64
    P256_MONT_SQR_INL

    // [sp, #32] = s_minus^2
    add   x0, sp, #32
    add   x1, sp, #96
    P256_MONT_SQR_INL

    // [sp, #128] = sx = x0 + x1
    add   x0, sp, #128
    mov   x1, x27
    mov   x2, x28
    P256_MOD_ADD_INL

    // x_plus = s_plus^2 - sx
    mov   x0, x25
    mov   x1, sp
    add   x2, sp, #128
    P256_MOD_SUB_INL

    // x_minus = s_minus^2 - sx
    mov   x0, x26
    add   x1, sp, #32
    add   x2, sp, #128
    P256_MOD_SUB_INL

    ldp   x29, x30, [sp, #240]
    ldp   x27, x28, [sp, #224]
    ldp   x25, x26, [sp, #208]
    ldp   x23, x24, [sp, #192]
    ldp   x21, x22, [sp, #176]
    ldp   x19, x20, [sp, #160]
    add   sp, sp, #256
    ret

// ============================================================================
// p256_batch_inv_fwd_step(uint64_t dx_out[4], uint64_t prod_out[4],
//                         const uint64_t x0[4], const uint64_t x1[4],
//                         const uint64_t prod_in[4])
// Computes dx_out = (x1 - x0) mod p. If dx_out == 0, returns 0.
// Otherwise computes prod_out = mont_mul(prod_in, dx_out) and returns 1.
// ============================================================================
.globl p256_batch_inv_fwd_step
.globl _p256_batch_inv_fwd_step
p256_batch_inv_fwd_step:
_p256_batch_inv_fwd_step:
    sub   sp, sp, #128
    stp   x19, x20, [sp, #0]
    stp   x21, x22, [sp, #16]
    stp   x23, x24, [sp, #32]
    stp   x25, x26, [sp, #48]
    stp   x27, x28, [sp, #64]

    mov   x25, x0
    mov   x26, x1
    mov   x27, x4

    // dx_out = x1 - x0
    mov   x1, x3
    // x2 already holds x0
    P256_MOD_SUB_INL

    // Check if dx_out == 0 (x3..x6 hold dx_out limbs)
    orr   x7, x3, x4
    orr   x8, x5, x6
    orr   x7, x7, x8
    cbz   x7, L_fwd_zero

    // prod_out = mont_mul(prod_in, dx_out)
    mov   x0, x26
    mov   x1, x27
    mov   x2, x25
    P256_MONT_MUL_INL

    mov   x0, #1
    b     L_fwd_done

L_fwd_zero:
    mov   x0, #0

L_fwd_done:
    ldp   x27, x28, [sp, #64]
    ldp   x25, x26, [sp, #48]
    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #128
    ret

// ============================================================================
// p256_batch_inv_bwd_step(uint64_t d_inv_out[4], uint64_t inv_inout[4],
//                         const uint64_t prev_prod[4], const uint64_t dx[4])
// Computes d_inv_out = mont_mul(inv_inout, prev_prod) and
// inv_inout = mont_mul(inv_inout, dx).
// ============================================================================
.globl p256_batch_inv_bwd_step
.globl _p256_batch_inv_bwd_step
p256_batch_inv_bwd_step:
_p256_batch_inv_bwd_step:
    sub   sp, sp, #128
    stp   x19, x20, [sp, #0]
    stp   x21, x22, [sp, #16]
    stp   x23, x24, [sp, #32]
    stp   x25, x26, [sp, #48]
    stp   x27, x28, [sp, #64]

    mov   x25, x0
    mov   x26, x1
    mov   x27, x2
    mov   x28, x3

    // d_inv_out = mont_mul(inv_inout, prev_prod)
    mov   x0, x25
    mov   x1, x26
    mov   x2, x27
    P256_MONT_MUL_INL

    // inv_inout = mont_mul(inv_inout, dx)
    mov   x0, x26
    mov   x1, x26
    mov   x2, x28
    P256_MONT_MUL_INL

    ldp   x27, x28, [sp, #64]
    ldp   x25, x26, [sp, #48]
    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #128
    ret

// ============================================================================
// p256_hash_fp3(uint64_t out_hash[2], const uint64_t x[4],
//               const uint64_t keys[12])
// Exact 3-wise independent quadratic polynomial hash over F_p (P-256 prime):
//   H(x) = (c0 + mont_mul(x, (c1 + mont_mul(c2, x)) mod p)) mod p
//        = (c0 + (c1 * R^-1) * x + (c2 * R^-2) * x^2) mod p
// Outputs out_hash = H(x) mod 2^127 (low 127 bits: 72b node | 55b bucket).
// keys layout (12 x uint64_t, three canonical F_p elements in [0, p-1]):
//   keys[0..3] = c0, keys[4..7] = c1, keys[8..11] = c2.
// Stack frame: 192 bytes (64-byte aligned).
// ============================================================================
.globl p256_hash_fp3
.globl _p256_hash_fp3
p256_hash_fp3:
_p256_hash_fp3:
    sub   sp, sp, #192
    stp   x19, x20, [sp, #64]
    stp   x21, x22, [sp, #80]
    stp   x23, x24, [sp, #96]
    stp   x25, x26, [sp, #112]
    stp   x27, x28, [sp, #128]

    mov   x25, x0
    mov   x26, x1
    mov   x27, x2

    // [sp, #0] = mont_mul(c2, x)
    mov   x0, sp
    add   x1, x27, #64
    mov   x2, x26
    P256_MONT_MUL_INL

    // [sp, #0] = (c1 + mont_mul(c2, x)) mod p
    mov   x0, sp
    mov   x1, sp
    add   x2, x27, #32
    P256_MOD_ADD_INL

    // [sp, #0] = mont_mul(t, x)
    mov   x0, sp
    mov   x1, sp
    mov   x2, x26
    P256_MONT_MUL_INL

    // [sp, #0] = (c0 + mont_mul(t, x)) mod p
    mov   x0, sp
    mov   x1, sp
    mov   x2, x27
    P256_MOD_ADD_INL

    // Extract low 127 bits -> out_hash[0..1]
    ldp   x3, x4, [sp]
    and   x4, x4, #0x7fffffffffffffff
    stp   x3, x4, [x25]

    ldp   x27, x28, [sp, #128]
    ldp   x25, x26, [sp, #112]
    ldp   x23, x24, [sp, #96]
    ldp   x21, x22, [sp, #80]
    ldp   x19, x20, [sp, #64]
    add   sp, sp, #192
    ret

// ============================================================================
// p256_route_stage_lo(const uint64_t *in_buf, uint64_t *out_ptrs_ends,
//                     uint64_t count, uint32_t shift_bits)
// Radix-4096 scatter for stages 0..4 (shift_bits in {0, 12, 24, 36, 48}).
// out_ptrs_ends[2*d] = cur_ptr, out_ptrs_ends[2*d+1] = end_ptr (16B/port).
// Drops packet cleanly if cur_ptr >= end_ptr.
// Each packet is 64 bytes: (x[0..3], idx[0..1], hash[0..1]).
// ============================================================================
.globl p256_route_stage_lo
.globl _p256_route_stage_lo
p256_route_stage_lo:
_p256_route_stage_lo:
    cbz   x2, L_rlo_done
L_rlo_loop:
    ldp   x4, x5, [x0, #48]
    lsr   x6, x4, x3
    and   x6, x6, #0xfff
    add   x14, x1, x6, lsl #4
    ldp   x7, x15, [x14]
    cmp   x7, x15
    b.hs  L_rlo_skip
    ldp   x8, x9, [x0]
    ldp   x10, x11, [x0, #16]
    ldp   x12, x13, [x0, #32]
    stp   x8, x9, [x7]
    stp   x10, x11, [x7, #16]
    stp   x12, x13, [x7, #32]
    stp   x4, x5, [x7, #48]
    add   x7, x7, #64
    str   x7, [x14]
L_rlo_skip:
    add   x0, x0, #64
    subs  x2, x2, #1
    b.ne  L_rlo_loop
L_rlo_done:
    ret

// ============================================================================
// p256_route_stage_s5(const uint64_t *in_buf, uint64_t *out_ptrs_ends,
//                     uint64_t count)
// Radix-4096 scatter for stage 5: digit = (hash[0] >> 60) | ((hash[1]&0xff)<<4).
// out_ptrs_ends[2*d] = cur_ptr, out_ptrs_ends[2*d+1] = end_ptr (16B/port).
// Drops packet cleanly if cur_ptr >= end_ptr.
// ============================================================================
.globl p256_route_stage_s5
.globl _p256_route_stage_s5
p256_route_stage_s5:
_p256_route_stage_s5:
    cbz   x2, L_rs5_done
L_rs5_loop:
    ldp   x4, x5, [x0, #48]
    lsr   x6, x4, #60
    bfi   x6, x5, #4, #8
    add   x14, x1, x6, lsl #4
    ldp   x7, x15, [x14]
    cmp   x7, x15
    b.hs  L_rs5_skip
    ldp   x8, x9, [x0]
    ldp   x10, x11, [x0, #16]
    ldp   x12, x13, [x0, #32]
    stp   x8, x9, [x7]
    stp   x10, x11, [x7, #16]
    stp   x12, x13, [x7, #32]
    stp   x4, x5, [x7, #48]
    add   x7, x7, #64
    str   x7, [x14]
L_rs5_skip:
    add   x0, x0, #64
    subs  x2, x2, #1
    b.ne  L_rs5_loop
L_rs5_done:
    ret

// ============================================================================
// p256_home_insert(uint64_t *arena, uint64_t *buckets,
//                  uint64_t *arena_top_ptr, uint64_t arena_cap,
//                  const uint64_t *pkt)
// Inserts 64-byte baby record into flat arena and prepends to bucket chain.
// Returns 1 on success, 0 if arena is full (dropped).
// ============================================================================
.globl p256_home_insert
.globl _p256_home_insert
p256_home_insert:
_p256_home_insert:
    ldr   x5, [x2]
    cmp   x5, x3
    b.hs  L_ins_full
    ldr   x6, [x4, #56]
    lsr   x6, x6, #8
    ldr   x7, [x1, x6, lsl #3]
    add   x8, x0, x5, lsl #6
    ldp   x9, x10, [x4]
    ldp   x11, x12, [x4, #16]
    ldp   x13, x14, [x4, #32]
    stp   x9, x10, [x8]
    stp   x11, x12, [x8, #16]
    stp   x13, x14, [x8, #32]
    stp   x7, xzr, [x8, #48]
    add   x5, x5, #1
    str   x5, [x2]
    str   x5, [x1, x6, lsl #3]
    mov   x0, #1
    ret
L_ins_full:
    mov   x0, #0
    ret

// ============================================================================
// p256_home_probe(const uint64_t *arena, const uint64_t *buckets,
//                 const uint64_t *pkt, uint64_t out_u[2])
// Probes giant packet against Table 0 bucket chain (exact 256-bit x match).
// Returns 1 on match (writing baby index u[0..1] to out_u), 0 on miss.
// ============================================================================
.globl p256_home_probe
.globl _p256_home_probe
p256_home_probe:
_p256_home_probe:
    ldr   x4, [x2, #56]
    lsr   x4, x4, #8
    ldr   x5, [x1, x4, lsl #3]
    cbz   x5, L_probe_miss
    ldp   x6, x7, [x2]
    ldp   x8, x9, [x2, #16]
L_probe_loop:
    sub   x10, x5, #1
    add   x10, x0, x10, lsl #6
    ldp   x11, x12, [x10]
    ldp   x13, x14, [x10, #16]
    eor   x11, x11, x6
    eor   x12, x12, x7
    eor   x13, x13, x8
    eor   x14, x14, x9
    orr   x11, x11, x12
    orr   x13, x13, x14
    orr   x11, x11, x13
    cbz   x11, L_probe_hit
    ldr   x5, [x10, #48]
    cbnz  x5, L_probe_loop
L_probe_miss:
    mov   x0, #0
    ret
L_probe_hit:
    ldp   x11, x12, [x10, #32]
    stp   x11, x12, [x3]
    mov   x0, #1
    ret
