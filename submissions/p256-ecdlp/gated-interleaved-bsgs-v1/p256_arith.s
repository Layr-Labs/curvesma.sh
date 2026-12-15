// NIST P-256 (secp256r1) 4x64-bit scalar AArch64 field arithmetic kernels.
// Prime modulus: p = 2^256 - 2^224 + 2^192 + 2^96 - 1
// Limbs (little-endian 64-bit): p0 = 0xffffffffffffffff,
//   p1 = 0x00000000ffffffff, p2 = 0x0000000000000000, p3 = 0xffffffff00000001.
// Montgomery radix R = 2^256; since p0 = -1 mod 2^64, -p^{-1} = 1 mod 2^64,
// so each reduction round uses m = t0 and exact shift-add multiples of p.
// Pure scalar AArch64 (general-purpose registers only, no SIMD/NEON, no x18).

.text
.align 4

// ============================================================================
// p256_mod_add(uint64_t r[4], const uint64_t a[4], const uint64_t b[4])
// Computes r = (a + b) mod p for canonical a, b in [0, p-1].
// ============================================================================
.globl p256_mod_add
.globl _p256_mod_add
p256_mod_add:
_p256_mod_add:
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
    ret

// ============================================================================
// p256_mod_sub(uint64_t r[4], const uint64_t a[4], const uint64_t b[4])
// Computes r = (a - b) mod p for canonical a, b in [0, p-1].
// ============================================================================
.globl p256_mod_sub
.globl _p256_mod_sub
p256_mod_sub:
_p256_mod_sub:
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
    ret

// ============================================================================
// p256_mont_mul(uint64_t r[4], const uint64_t a[4], const uint64_t b[4])
// Computes r = a * b * 2^{-256} mod p for canonical a, b in [0, p-1].
// ============================================================================
.globl p256_mont_mul
.globl _p256_mont_mul
p256_mont_mul:
_p256_mont_mul:
    stp  x19, x20, [sp, #-64]!
    stp  x21, x22, [sp, #16]
    stp  x23, x24, [sp, #32]

    ldp  x3, x4, [x1]
    ldp  x5, x6, [x1, #16]
    ldp  x7, x8, [x2]
    ldp  x9, x10, [x2, #16]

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

    // 4-round P-256 shift-add Montgomery reduction on (t0..t3) = (x11..x14)
    // Round 0 (m = x11)
    lsl   x20, x11, #32
    lsr   x21, x11, #32
    subs  x22, x11, x20
    sbc   x23, x11, x21
    adds  x12, x12, x20
    adcs  x13, x13, x21
    adcs  x14, x14, x22
    adc   x11, x23, xzr

    // Round 1 (m = x12)
    lsl   x20, x12, #32
    lsr   x21, x12, #32
    subs  x22, x12, x20
    sbc   x23, x12, x21
    adds  x13, x13, x20
    adcs  x14, x14, x21
    adcs  x11, x11, x22
    adc   x12, x23, xzr

    // Round 2 (m = x13)
    lsl   x20, x13, #32
    lsr   x21, x13, #32
    subs  x22, x13, x20
    sbc   x23, x13, x21
    adds  x14, x14, x20
    adcs  x11, x11, x21
    adcs  x12, x12, x22
    adc   x13, x23, xzr

    // Round 3 (m = x14)
    lsl   x20, x14, #32
    lsr   x21, x14, #32
    subs  x22, x14, x20
    sbc   x23, x14, x21
    adds  x11, x11, x20
    adcs  x12, x12, x21
    adcs  x13, x13, x22
    adc   x14, x23, xzr

    // Merge reduced low half (x11..x14) into upper half (x15..x17, x19)
    adds  x15, x15, x11
    adcs  x16, x16, x12
    adcs  x17, x17, x13
    adcs  x19, x19, x14
    adc   x24, xzr, xzr

    // Constant-time conditional subtraction of p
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

    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp], #64
    ret

// ============================================================================
// p256_mont_sqr(uint64_t r[4], const uint64_t a[4])
// Computes r = a^2 * 2^{-256} mod p for canonical a in [0, p-1].
// ============================================================================
.globl p256_mont_sqr
.globl _p256_mont_sqr
p256_mont_sqr:
_p256_mont_sqr:
    stp  x19, x20, [sp, #-64]!
    stp  x21, x22, [sp, #16]
    stp  x23, x24, [sp, #32]

    ldp  x3, x4, [x1]
    ldp  x5, x6, [x1, #16]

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

    // 4-round P-256 shift-add Montgomery reduction on (t0..t3) = (x11..x14)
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

    // Merge reduced low half (x11..x14) into upper half (x15..x17, x19)
    adds  x15, x15, x11
    adcs  x16, x16, x12
    adcs  x17, x17, x13
    adcs  x19, x19, x14
    adc   x24, xzr, xzr

    // Constant-time conditional subtraction of p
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

    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp], #64
    ret
