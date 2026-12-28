// Original clean-room scalar AArch64 radix-8 DIF butterfly/DFT kernel.
// Operates on Montgomery-form residues modulo an odd 59-bit prime q.
// Signature (AAPCS64):
//   void radix8_group(uint64_t *out, const uint64_t *in, uint64_t q,
//                     uint64_t qinv, const uint64_t *tw);
// in/out/tw are Montgomery residues; qinv = -q^{-1} mod 2^64.
// tw[0]=w, tw[1]=w^2, tw[2]=w^3, tw[3..9]=external twiddles e1..e7.
// All arithmetic paths are branchless (csel); no data-dependent branches.

.arch armv8-a
.text
.align 2

.macro ADDMOD dst, a, b, tmp
    add  \dst, \a, \b
    subs \tmp, \dst, x20
    csel \dst, \tmp, \dst, hs
.endm

.macro SUBMOD dst, a, b, tmp
    subs \dst, \a, \b
    add  \tmp, \dst, x20
    csel \dst, \tmp, \dst, lo
.endm

.macro MODMUL dst, a, b, ta, tb, tc, td
    mul   \ta, \a, \b          // p_lo
    umulh \tb, \a, \b          // p_hi
    mul   \tc, \ta, x21        // m = p_lo*qinv mod 2^64
    mul   \td, \tc, x20        // mq_lo
    umulh \tc, \tc, x20        // mq_hi
    adds  \ta, \ta, \td
    adc   \tb, \tb, \tc
    subs  \td, \tb, x20
    csel  \dst, \td, \tb, hs
.endm

.global radix8_group
.type radix8_group, %function
radix8_group:
    // save callee-saved registers used
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    mov x19, x0                // out
    mov x20, x2                // q
    mov x21, x3                // qinv
    mov x22, x4                // tw
    mov x23, x1                // in
    // load 8 inputs into x8..x15
    ldp x8,  x9,  [x23, #0]
    ldp x10, x11, [x23, #16]
    ldp x12, x13, [x23, #32]
    ldp x14, x15, [x23, #48]

    // ---- even DFT4 on (X0,X2,X4,X6) -> E0..E3 in x0..x3 ----
    ADDMOD x24, x8,  x12, x16  // t0 = X0+X4
    SUBMOD x25, x8,  x12, x16  // t1 = X0-X4
    ADDMOD x26, x10, x14, x16  // t2 = X2+X6
    SUBMOD x27, x10, x14, x16  // d  = X2-X6
    ldr x28, [x22, #8]         // u = w^2
    MODMUL x27, x27, x28, x16, x17, x0, x28  // t3 = d*u
    ADDMOD x0, x24, x26, x16   // E0 = t0+t2
    SUBMOD x2, x24, x26, x16   // E2 = t0-t2
    ADDMOD x1, x25, x27, x16   // E1 = t1+t3
    SUBMOD x3, x25, x27, x16   // E3 = t1-t3

    // ---- odd DFT4 on (X1,X3,X5,X7) -> O0..O3 in x4..x7 ----
    ADDMOD x24, x9,  x13, x16  // t0 = X1+X5
    SUBMOD x25, x9,  x13, x16  // t1 = X1-X5
    ADDMOD x26, x11, x15, x16  // t2 = X3+X7
    SUBMOD x27, x11, x15, x16  // d  = X3-X7
    ldr x28, [x22, #8]         // u = w^2
    MODMUL x27, x27, x28, x16, x17, x4, x28
    ADDMOD x4, x24, x26, x16   // O0 = t0+t2
    SUBMOD x6, x24, x26, x16   // O2 = t0-t2
    ADDMOD x5, x25, x27, x16   // O1 = t1+t3
    SUBMOD x7, x25, x27, x16   // O3 = t1-t3

    // ---- combine: Y_k = E_k + w^k O_k, Y_{k+4} = E_k - w^k O_k ----
    ADDMOD x8, x0, x4, x16     // Y0 (no external twiddle)
    SUBMOD x12, x0, x4, x16    // base Y4

    ldr x28, [x22, #0]         // w
    MODMUL x5, x5, x28, x16, x17, x24, x28
    ADDMOD x9, x1, x5, x16     // base Y1
    SUBMOD x13, x1, x5, x16    // base Y5

    ldr x28, [x22, #8]         // w^2
    MODMUL x6, x6, x28, x16, x17, x24, x28
    ADDMOD x10, x2, x6, x16    // base Y2
    SUBMOD x14, x2, x6, x16    // base Y6

    ldr x28, [x22, #16]        // w^3
    MODMUL x7, x7, x28, x16, x17, x24, x28
    ADDMOD x11, x3, x7, x16    // base Y3
    SUBMOD x15, x3, x7, x16    // base Y7

    // ---- external twiddles for outputs k=1..7 ----
    ldr x28, [x22, #24]        // e1
    MODMUL x9,  x9,  x28, x16, x17, x24, x28
    ldr x28, [x22, #32]        // e2
    MODMUL x10, x10, x28, x16, x17, x24, x28
    ldr x28, [x22, #40]        // e3
    MODMUL x11, x11, x28, x16, x17, x24, x28
    ldr x28, [x22, #48]        // e4
    MODMUL x12, x12, x28, x16, x17, x24, x28
    ldr x28, [x22, #56]        // e5
    MODMUL x13, x13, x28, x16, x17, x24, x28
    ldr x28, [x22, #64]        // e6
    MODMUL x14, x14, x28, x16, x17, x24, x28
    ldr x28, [x22, #72]        // e7
    MODMUL x15, x15, x28, x16, x17, x24, x28

    stp x8,  x9,  [x19, #0]
    stp x10, x11, [x19, #16]
    stp x12, x13, [x19, #32]
    stp x14, x15, [x19, #48]

    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.size radix8_group, .-radix8_group
