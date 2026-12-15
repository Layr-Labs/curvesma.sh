// NIST P-256 (secp256r1) 4x64-bit lazy [0, 2^256-1] scalar AArch64 field arithmetic.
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
    and   x12, x11, #1
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    adds  x3, x3, x12
    adcs  x4, x4, x13
    adcs  x5, x5, x11
    adcs  x6, x6, x14
    csetm x11, cs

    // At most one secondary carry (since 2*(2^256-1) - 2*p < 2^256)
    and   x12, x11, #1
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    adds  x3, x3, x12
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
    and   x12, x11, #1
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    subs  x3, x3, x12
    sbcs  x4, x4, x13
    sbcs  x5, x5, x11
    sbcs  x6, x6, x14
    csetm x11, cc

    // At most one secondary borrow (since -(2^256-1) + 2*p > 0)
    and   x12, x11, #1
    and   x13, x11, #0xffffffff00000000
    and   x14, x11, #0xfffffffe
    subs  x3, x3, x12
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
// carry-only final reduction (since (a*b + M*p)/2^256 <= 2^256 + p - 2,
// subtracting p when carry=1 always yields < 2^256 - 1).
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
    // Round 0 (m = x11)
    lsr   x21, x11, #32
    subs  x22, x11, x11, lsl #32
    sbc   x23, x11, x21
    adds  x12, x12, x11, lsl #32
    adcs  x13, x13, x21
    adcs  x14, x14, x22
    adc   x11, x23, xzr

    // Round 1 (m = x12)
    lsr   x21, x12, #32
    subs  x22, x12, x12, lsl #32
    sbc   x23, x12, x21
    adds  x13, x13, x12, lsl #32
    adcs  x14, x14, x21
    adcs  x11, x11, x22
    adc   x12, x23, xzr

    // Round 2 (m = x13)
    lsr   x21, x13, #32
    subs  x22, x13, x13, lsl #32
    sbc   x23, x13, x21
    adds  x14, x14, x13, lsl #32
    adcs  x11, x11, x21
    adcs  x12, x12, x22
    adc   x13, x23, xzr

    // Round 3 (m = x14)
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
    and   x20, x24, #1
    and   x21, x24, #0xffffffff00000000
    and   x22, x24, #0xfffffffe
    adds  x15, x15, x20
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
    and   x20, x24, #1
    and   x21, x24, #0xffffffff00000000
    and   x22, x24, #0xfffffffe
    adds  x15, x15, x20
    adcs  x16, x16, x21
    adcs  x17, x17, x24
    adc   x19, x19, x22

    stp   x15, x16, [x0]
    stp   x17, x19, [x0, #16]

    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp], #64
    ret
