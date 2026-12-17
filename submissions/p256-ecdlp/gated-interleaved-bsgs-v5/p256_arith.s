// NIST P-256 (secp256r1) 4x64-bit lazy [0, 2^256-1] scalar AArch64 field &
// canonical affine elliptic-curve arithmetic (gated-interleaved-bsgs-v5).
// Prime modulus: p = 2^256 - 2^224 + 2^192 + 2^96 - 1
//   p  = (0xffffffffffffffff, 0x00000000ffffffff, 0x0000000000000000, 0xffffffff00000001)
//   c  = 2^256 - p = (0x0000000000000001, 0xffffffff00000000, 0xffffffffffffffff, 0x00000000fffffffe)
// Pure ARMv8.0 scalar AArch64 (general-purpose registers only, no SIMD/NEON, no LS64, no x18).
// All stack frames are 64-byte aligned (multiples of 64 bytes).

.text
.align 4

// ============================================================================
// p256_canon_sub_p(uint64_t r[4], const uint64_t a[4])
// Reduces lazy a in [0, 2^256-1] to canonical r in [0, p-1].
// Since 2*p > 2^256, at most one subtraction of p is needed.
// ============================================================================
.globl p256_canon_sub_p
.globl _p256_canon_sub_p
p256_canon_sub_p:
_p256_canon_sub_p:
    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
    mov   x8, #0xffffffff
    mov   x9, #0xffffffff00000001
    adds  x10, x3, #1
    sbcs  x11, x4, x8
    sbcs  x12, x5, xzr
    sbcs  x13, x6, x9
    csel  x3, x10, x3, cs
    csel  x4, x11, x4, cs
    csel  x5, x12, x5, cs
    csel  x6, x13, x6, cs
    stp   x3, x4, [x0]
    stp   x5, x6, [x0, #16]
    ret

// ============================================================================
// p256_lazy_add(uint64_t r[4], const uint64_t a[4], const uint64_t b[4])
// Computes r = (a + b) mod p in [0, 2^256-1] for any a, b in [0, 2^256-1].
// ============================================================================
.globl p256_lazy_add
.globl _p256_lazy_add
p256_lazy_add:
_p256_lazy_add:
    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
    ldp   x7, x8, [x2]
    ldp   x9, x10, [x2, #16]

    adds  x3, x3, x7
    adcs  x4, x4, x8
    adcs  x5, x5, x9
    adcs  x6, x6, x10
    csetm x11, cs

    // If carry1, add c = 2^256 - p = (1, 0xffffffff00000000, -1, 0xfffffffe)
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    adds  x3, x3, x11, lsr #63
    adcs  x4, x4, x13
    adcs  x5, x5, x11
    adcs  x6, x6, x14
    csetm x11, cs

    // At most one secondary carry (since 2*(2^256-1) - 2*p < 2^256)
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    adds  x3, x3, x11, lsr #63
    adcs  x4, x4, x13
    adcs  x5, x5, x11
    adc   x6, x6, x14

    stp   x3, x4, [x0]
    stp   x5, x6, [x0, #16]
    ret

// ============================================================================
// p256_lazy_sub(uint64_t r[4], const uint64_t a[4], const uint64_t b[4])
// Computes r = (a - b) mod p in [0, 2^256-1] for any a, b in [0, 2^256-1].
// ============================================================================
.globl p256_lazy_sub
.globl _p256_lazy_sub
p256_lazy_sub:
_p256_lazy_sub:
    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
    ldp   x7, x8, [x2]
    ldp   x9, x10, [x2, #16]

    subs  x3, x3, x7
    sbcs  x4, x4, x8
    sbcs  x5, x5, x9
    sbcs  x6, x6, x10
    csetm x11, cc

    // If borrow1, subtract c = 2^256 - p (equivalent to adding p - 2^256)
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    subs  x3, x3, x11, lsr #63
    sbcs  x4, x4, x13
    sbcs  x5, x5, x11
    sbcs  x6, x6, x14
    csetm x11, cc

    // At most one secondary borrow (since -(2^256-1) + 2*p > 0)
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    subs  x3, x3, x11, lsr #63
    sbcs  x4, x4, x13
    sbcs  x5, x5, x11
    sbc   x6, x6, x14

    stp   x3, x4, [x0]
    stp   x5, x6, [x0, #16]
    ret

// ============================================================================
// p256_mont_mul_lazy(uint64_t r[4], const uint64_t a[4], const uint64_t b[4])
// Computes r = a * b * 2^{-256} mod p in [0, 2^256-1] for any a, b in [0, 2^256-1].
// Uses 7-insn/round shifted-operand P-256 Montgomery reduction and single
// carry-only final reduction with lsr #63.
// ============================================================================
.globl p256_mont_mul_lazy
.globl _p256_mont_mul_lazy
p256_mont_mul_lazy:
_p256_mont_mul_lazy:
    stp   x19, x20, [sp, #-64]!
    stp   x21, x22, [sp, #16]
    stp   x23, x24, [sp, #32]

    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
    ldp   x7, x8, [x2]
    ldp   x9, x10, [x2, #16]

    // Row 0: a0 * (b0..b3) -> (t0..t4) = (x11..x15)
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

    // Row 1: a1 * (b0..b3) -> add to (t1..t5) = (x12..x16)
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

    // Row 2: a2 * (b0..b3) -> add to (t2..t6) = (x13..x17)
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

    // Row 3: a3 * (b0..b3) -> add to (t3..t7) = (x14..x17, x19)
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

    // 4-round 7-insn/round shifted-operand P-256 Montgomery reduction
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

    // Merge reduced low half (x11..x14) into upper half (x15..x17, x19)
    adds  x15, x15, x11
    adcs  x16, x16, x12
    adcs  x17, x17, x13
    adcs  x19, x19, x14
    csetm x24, cs

    // Single carry-only reduction: if carry=1, add c = 2^256 - p
    and   x21, x24, #0xffffffff00000000
    and   x22, x24, #0xfffffffe
    adds  x15, x15, x24, lsr #63
    adcs  x16, x16, x21
    adcs  x17, x17, x24
    adc   x19, x19, x22

    stp   x15, x16, [x0]
    stp   x17, x19, [x0, #16]

    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp], #64
    ret

// ============================================================================
// p256_mont_sqr_lazy(uint64_t r[4], const uint64_t a[4])
// Computes r = a^2 * 2^{-256} mod p in [0, 2^256-1] for any a in [0, 2^256-1].
// ============================================================================
.globl p256_mont_sqr_lazy
.globl _p256_mont_sqr_lazy
p256_mont_sqr_lazy:
_p256_mont_sqr_lazy:
    stp   x19, x20, [sp, #-64]!
    stp   x21, x22, [sp, #16]
    stp   x23, x24, [sp, #32]

    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]

    // Off-diagonal products: a0*(a1,a2,a3) -> (t1..t4) = (x12..x15)
    mul   x12, x3, x4
    umulh x13, x3, x4
    mul   x20, x3, x5
    umulh x14, x3, x5
    mul   x21, x3, x6
    umulh x15, x3, x6
    adds  x13, x13, x20
    adcs  x14, x14, x21
    adc   x15, x15, xzr

    // Off-diagonal: a1*(a2,a3) -> add to (t3..t5) = (x14..x16)
    mul   x20, x4, x5
    umulh x21, x4, x5
    mul   x22, x4, x6
    umulh x16, x4, x6
    adds  x14, x14, x20
    adcs  x15, x15, x22
    adc   x16, x16, xzr
    adds  x15, x15, x21
    adc   x16, x16, xzr

    // Off-diagonal: a2*a3 -> add to (t5..t6) = (x16..x17)
    mul   x20, x5, x6
    umulh x17, x5, x6
    adds  x16, x16, x20
    adc   x17, x17, xzr

    // Double off-diagonal sum (t1..t6) -> (t1..t7) = (x12..x17, x19)
    adds  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adcs  x15, x15, x15
    adcs  x16, x16, x16
    adcs  x17, x17, x17
    adc   x19, xzr, xzr

    // Add diagonal squares a0^2, a1^2, a2^2, a3^2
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

    // 4-round 7-insn/round shifted-operand P-256 Montgomery reduction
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

    // Merge reduced low half (x11..x14) into upper half (x15..x17, x19)
    adds  x15, x15, x11
    adcs  x16, x16, x12
    adcs  x17, x17, x13
    adcs  x19, x19, x14
    csetm x24, cs

    // Single carry-only reduction: if carry=1, add c = 2^256 - p
    and   x21, x24, #0xffffffff00000000
    and   x22, x24, #0xfffffffe
    adds  x15, x15, x24, lsr #63
    adcs  x16, x16, x21
    adcs  x17, x17, x24
    adc   x19, x19, x22

    stp   x15, x16, [x0]
    stp   x17, x19, [x0, #16]

    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp], #64
    ret

// ============================================================================
// p256_mont_sqr_n(uint64_t r[4], const uint64_t a[4], uint64_t n)
// Repeated Montgomery squaring (n >= 1): computes a^{2^n} in Montgomery domain.
// ============================================================================
.globl p256_mont_sqr_n
.globl _p256_mont_sqr_n
p256_mont_sqr_n:
_p256_mont_sqr_n:
    sub   sp, sp, #64
    stp   x19, x20, [sp, #0]
    stp   x29, x30, [sp, #16]
    mov   x19, x0
    mov   x20, x2
    bl    p256_mont_sqr_lazy
    subs  x20, x20, #1
    b.eq  L_sqrn_done
L_sqrn_loop:
    mov   x0, x19
    mov   x1, x19
    bl    p256_mont_sqr_lazy
    subs  x20, x20, #1
    b.ne  L_sqrn_loop
L_sqrn_done:
    ldp   x29, x30, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #64
    ret

// ============================================================================
// p256_fp_inv(uint64_t r[4], const uint64_t a[4])
// Exact P-256 Fermat addition-chain inversion in Montgomery domain:
//   input  a = x * R mod p (lazy [0, 2^256-1])
//   output r = x^{-1} * R mod p (canonical [0, p-1])
// Exponent p - 2 = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFD
// Uses 255 Montgomery squarings (via 14 calls to p256_mont_sqr_n) + 12
// Montgomery multiplications + 1 final canonicalization.
// Stack frame: 320 bytes (64-byte aligned):
//   [sp, #0..47]    = saved x19..x22, x29, x30
//   [sp, #64..95]   = a_copy (t1 = a^1)
//   [sp, #96..127]  = t2  = a^{2^2 - 1}
//   [sp, #128..159] = t4  = a^{2^4 - 1}
//   [sp, #160..191] = t8  = a^{2^8 - 1}
//   [sp, #192..223] = t16 = a^{2^16 - 1}
//   [sp, #224..255] = t32 = a^{2^32 - 1}
//   [sp, #256..287] = acc
// ============================================================================
.globl p256_fp_inv
.globl _p256_fp_inv
p256_fp_inv:
_p256_fp_inv:
    sub   sp, sp, #320
    stp   x19, x20, [sp, #0]
    stp   x21, x22, [sp, #16]
    stp   x29, x30, [sp, #32]
    mov   x19, x0

    // Copy input a -> [sp, #64] (safe for aliasing r == a)
    ldp   x3, x4, [x1]
    ldp   x5, x6, [x1, #16]
    stp   x3, x4, [sp, #64]
    stp   x5, x6, [sp, #80]

    // t2 = sqr^1(a) * a
    add   x0, sp, #96
    add   x1, sp, #64
    mov   x2, #1
    bl    p256_mont_sqr_n
    add   x0, sp, #96
    add   x1, sp, #96
    add   x2, sp, #64
    bl    p256_mont_mul_lazy

    // t4 = sqr^2(t2) * t2
    add   x0, sp, #128
    add   x1, sp, #96
    mov   x2, #2
    bl    p256_mont_sqr_n
    add   x0, sp, #128
    add   x1, sp, #128
    add   x2, sp, #96
    bl    p256_mont_mul_lazy

    // t8 = sqr^4(t4) * t4
    add   x0, sp, #160
    add   x1, sp, #128
    mov   x2, #4
    bl    p256_mont_sqr_n
    add   x0, sp, #160
    add   x1, sp, #160
    add   x2, sp, #128
    bl    p256_mont_mul_lazy

    // t16 = sqr^8(t8) * t8
    add   x0, sp, #192
    add   x1, sp, #160
    mov   x2, #8
    bl    p256_mont_sqr_n
    add   x0, sp, #192
    add   x1, sp, #192
    add   x2, sp, #160
    bl    p256_mont_mul_lazy

    // t32 = sqr^16(t16) * t16
    add   x0, sp, #224
    add   x1, sp, #192
    mov   x2, #16
    bl    p256_mont_sqr_n
    add   x0, sp, #224
    add   x1, sp, #224
    add   x2, sp, #192
    bl    p256_mont_mul_lazy

    // acc = sqr^32(t32) * a  (bits 255..192: FFFFFFFF_00000001)
    add   x0, sp, #256
    add   x1, sp, #224
    mov   x2, #32
    bl    p256_mont_sqr_n
    add   x0, sp, #256
    add   x1, sp, #256
    add   x2, sp, #64
    bl    p256_mont_mul_lazy

    // acc = sqr^96(acc)  (bits 191..96: 96 zero bits)
    add   x0, sp, #256
    add   x1, sp, #256
    mov   x2, #96
    bl    p256_mont_sqr_n

    // acc = sqr^32(acc) * t32  (bits 95..64: FFFFFFFF)
    add   x0, sp, #256
    add   x1, sp, #256
    mov   x2, #32
    bl    p256_mont_sqr_n
    add   x0, sp, #256
    add   x1, sp, #256
    add   x2, sp, #224
    bl    p256_mont_mul_lazy

    // acc = sqr^32(acc) * t32  (bits 63..32: FFFFFFFF)
    add   x0, sp, #256
    add   x1, sp, #256
    mov   x2, #32
    bl    p256_mont_sqr_n
    add   x0, sp, #256
    add   x1, sp, #256
    add   x2, sp, #224
    bl    p256_mont_mul_lazy

    // acc = sqr^16(acc) * t16  (bits 31..16: FFFF)
    add   x0, sp, #256
    add   x1, sp, #256
    mov   x2, #16
    bl    p256_mont_sqr_n
    add   x0, sp, #256
    add   x1, sp, #256
    add   x2, sp, #192
    bl    p256_mont_mul_lazy

    // acc = sqr^8(acc) * t8  (bits 15..8: FF)
    add   x0, sp, #256
    add   x1, sp, #256
    mov   x2, #8
    bl    p256_mont_sqr_n
    add   x0, sp, #256
    add   x1, sp, #256
    add   x2, sp, #160
    bl    p256_mont_mul_lazy

    // acc = sqr^4(acc) * t4  (bits 7..4: F)
    add   x0, sp, #256
    add   x1, sp, #256
    mov   x2, #4
    bl    p256_mont_sqr_n
    add   x0, sp, #256
    add   x1, sp, #256
    add   x2, sp, #128
    bl    p256_mont_mul_lazy

    // acc = sqr^2(acc) * t2  (bits 3..2: 11)
    add   x0, sp, #256
    add   x1, sp, #256
    mov   x2, #2
    bl    p256_mont_sqr_n
    add   x0, sp, #256
    add   x1, sp, #256
    add   x2, sp, #96
    bl    p256_mont_mul_lazy

    // acc = sqr^2(acc) * a  (bits 1..0: 01 -> final nibble D)
    add   x0, sp, #256
    add   x1, sp, #256
    mov   x2, #2
    bl    p256_mont_sqr_n
    add   x0, sp, #256
    add   x1, sp, #256
    add   x2, sp, #64
    bl    p256_mont_mul_lazy

    // Canonicalize output into r
    mov   x0, x19
    add   x1, sp, #256
    bl    p256_canon_sub_p

    ldp   x29, x30, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #320
    ret

// ============================================================================
// p256_affine_add(uint64_t out[8], const uint64_t p1[8], const uint64_t p2[8])
// Full canonical affine P-256 point addition in Montgomery coordinates:
//   out = p1 + p2 (for p1.x != p2.x), producing canonical (out.x, out.y) in [0, p-1].
// Used directly for every X-row advance, Y-table construction step, and scalar
// multiplication (no uncharged batching or borrowed C=1000 assumption).
// Safe for aliasing out == p1 or out == p2.
// Stack frame: 256 bytes (64-byte aligned):
//   [sp, #0..47]    = saved x19..x22, x29, x30
//   [sp, #64..95]   = dx / inv
//   [sp, #96..127]  = dy / lam
//   [sp, #128..159] = x3_tmp
//   [sp, #160..191] = tmp1
//   [sp, #192..223] = tmp2
// ============================================================================
.globl p256_affine_add
.globl _p256_affine_add
p256_affine_add:
_p256_affine_add:
    sub   sp, sp, #256
    stp   x19, x20, [sp, #0]
    stp   x21, x22, [sp, #16]
    stp   x29, x30, [sp, #32]
    mov   x19, x0
    mov   x20, x1
    mov   x21, x2

    // dx = p2.x - p1.x
    add   x0, sp, #64
    mov   x1, x21
    mov   x2, x20
    bl    p256_lazy_sub

    // dy = p2.y - p1.y
    add   x0, sp, #96
    add   x1, x21, #32
    add   x2, x20, #32
    bl    p256_lazy_sub

    // inv = fp_inv(dx)
    add   x0, sp, #64
    add   x1, sp, #64
    bl    p256_fp_inv

    // lam = dy * inv
    add   x0, sp, #96
    add   x1, sp, #96
    add   x2, sp, #64
    bl    p256_mont_mul_lazy

    // tmp1 = lam^2
    add   x0, sp, #160
    add   x1, sp, #96
    bl    p256_mont_sqr_lazy

    // tmp2 = p1.x + p2.x
    add   x0, sp, #192
    mov   x1, x20
    mov   x2, x21
    bl    p256_lazy_add

    // x3_tmp = canon(lam^2 - (p1.x + p2.x))
    add   x0, sp, #128
    add   x1, sp, #160
    add   x2, sp, #192
    bl    p256_lazy_sub
    add   x0, sp, #128
    add   x1, sp, #128
    bl    p256_canon_sub_p

    // tmp1 = p1.x - x3_tmp
    add   x0, sp, #160
    mov   x1, x20
    add   x2, sp, #128
    bl    p256_lazy_sub

    // tmp2 = lam * (p1.x - x3_tmp)
    add   x0, sp, #192
    add   x1, sp, #96
    add   x2, sp, #160
    bl    p256_mont_mul_lazy

    // out.y = canon(tmp2 - p1.y)  (compute before overwriting out.x if out==p1)
    add   x0, sp, #160
    add   x1, sp, #192
    add   x2, x20, #32
    bl    p256_lazy_sub
    add   x0, x19, #32
    add   x1, sp, #160
    bl    p256_canon_sub_p

    // Copy canonical x3_tmp -> out.x
    ldp   x3, x4, [sp, #128]
    ldp   x5, x6, [sp, #144]
    stp   x3, x4, [x19]
    stp   x5, x6, [x19, #16]

    ldp   x29, x30, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #256
    ret

// ============================================================================
// p256_affine_dbl(uint64_t out[8], const uint64_t p1[8])
// Full canonical affine P-256 point doubling in Montgomery coordinates:
//   out = [2]p1 (for y^2 = x^3 - 3x + b, p1.y != 0).
// Safe for aliasing out == p1.
// Stack frame: 256 bytes (64-byte aligned):
//   [sp, #0..47]    = saved x19..x22, x29, x30
//   [sp, #64..95]   = num / lam
//   [sp, #96..127]  = den / inv
//   [sp, #128..159] = x3_tmp
//   [sp, #160..191] = tmp1
//   [sp, #192..223] = tmp2
// ============================================================================
.globl p256_affine_dbl
.globl _p256_affine_dbl
p256_affine_dbl:
_p256_affine_dbl:
    sub   sp, sp, #256
    stp   x19, x20, [sp, #0]
    stp   x21, x22, [sp, #16]
    stp   x29, x30, [sp, #32]
    mov   x19, x0
    mov   x20, x1

    // tmp1 = p1.x^2; tmp2 = 2*p1.x^2; num = 3*p1.x^2
    add   x0, sp, #160
    mov   x1, x20
    bl    p256_mont_sqr_lazy
    add   x0, sp, #192
    add   x1, sp, #160
    add   x2, sp, #160
    bl    p256_lazy_add
    add   x0, sp, #64
    add   x1, sp, #192
    add   x2, sp, #160
    bl    p256_lazy_add

    // Form R mod p in [sp, #160], then 3*R mod p in [sp, #192]
    mov   x3, #1
    mov   x4, #0xffffffff00000000
    mov   x5, #-1
    mov   x6, #0xfffffffe
    stp   x3, x4, [sp, #160]
    stp   x5, x6, [sp, #176]
    add   x0, sp, #192
    add   x1, sp, #160
    add   x2, sp, #160
    bl    p256_lazy_add
    add   x0, sp, #192
    add   x1, sp, #192
    add   x2, sp, #160
    bl    p256_lazy_add

    // num = 3*p1.x^2 - 3*R  (= (3*x1^2 + a) * R mod p since a = -3)
    add   x0, sp, #64
    add   x1, sp, #64
    add   x2, sp, #192
    bl    p256_lazy_sub

    // den = 2*p1.y; inv = fp_inv(den)
    add   x0, sp, #96
    add   x1, x20, #32
    add   x2, x20, #32
    bl    p256_lazy_add
    add   x0, sp, #96
    add   x1, sp, #96
    bl    p256_fp_inv

    // lam = num * inv
    add   x0, sp, #64
    add   x1, sp, #64
    add   x2, sp, #96
    bl    p256_mont_mul_lazy

    // tmp1 = lam^2; tmp2 = 2*p1.x; x3_tmp = canon(lam^2 - 2*p1.x)
    add   x0, sp, #160
    add   x1, sp, #64
    bl    p256_mont_sqr_lazy
    add   x0, sp, #192
    mov   x1, x20
    mov   x2, x20
    bl    p256_lazy_add
    add   x0, sp, #128
    add   x1, sp, #160
    add   x2, sp, #192
    bl    p256_lazy_sub
    add   x0, sp, #128
    add   x1, sp, #128
    bl    p256_canon_sub_p

    // out.y = canon(lam * (p1.x - x3_tmp) - p1.y)
    add   x0, sp, #160
    mov   x1, x20
    add   x2, sp, #128
    bl    p256_lazy_sub
    add   x0, sp, #192
    add   x1, sp, #64
    add   x2, sp, #160
    bl    p256_mont_mul_lazy
    add   x0, sp, #160
    add   x1, sp, #192
    add   x2, x20, #32
    bl    p256_lazy_sub
    add   x0, x19, #32
    add   x1, sp, #160
    bl    p256_canon_sub_p

    // Copy canonical x3_tmp -> out.x
    ldp   x3, x4, [sp, #128]
    ldp   x5, x6, [sp, #144]
    stp   x3, x4, [x19]
    stp   x5, x6, [x19, #16]

    ldp   x29, x30, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #256
    ret
