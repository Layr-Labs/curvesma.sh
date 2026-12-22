// Hand-written 31-GPR Scalar ARMv8.0-A Direct Preweighted [0, 64*q_j)^7 explicit_crt7_fast_loop_asm
// + Stwo Chunk-Fused _crt7_hash_p167_pack32_loop_asm (Pseudo-Mersenne Split P_127=2^127-1 (k=8) + P_61=2^61-1 (k=2)).
// Adapted for 7x 4th-Power Special-Proth primes q_j = t_j^4 * 2^84 + 1 via 7-umulh k_est.
// Zero SIMD/NEON, 16-byte SP alignment, zero mid-function alignment NOPs.

.text
.p2align 4
.globl explicit_crt7_fast_loop_asm
explicit_crt7_fast_loop_asm:
    cbz     x6, L_crt_ret
    sub     sp, sp, #96
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    mov     x27, x7
    mov     x28, x6
    mov     x29, x4
    mov     x30, x5
L_crt_loop:
    ldr     x7,  [x0, #8]
    ldr     x8,  [x0, #24]
    ldp     x14, x15, [x1, #336]
    umulh   x7,  x7,  x14
    umulh   x8,  x8,  x15
    add     x7,  x7,  x8
    ldr     x9,  [x0, #40]
    ldr     x10, [x0, #56]
    ldp     x14, x15, [x1, #352]
    umulh   x9,  x9,  x14
    umulh   x10, x10, x15
    add     x7,  x7,  x9
    add     x7,  x7,  x10
    ldr     x11, [x0, #72]
    ldr     x12, [x0, #88]
    ldp     x14, x15, [x1, #368]
    umulh   x11, x11, x14
    umulh   x12, x12, x15
    add     x7,  x7,  x11
    add     x7,  x7,  x12
    ldr     x13, [x0, #104]
    ldr     x14, [x1, #384]
    umulh   x13, x13, x14
    add     x7,  x7,  x13
    mov     x8,  #0x8000000000000
    add     x7,  x7,  x8
    lsr     x7,  x7,  #52
    add     x8,  x7,  x7, lsl #1
    add     x8,  x2,  x8, lsl #4
    ldp     x19, x20, [x8, #0]
    ldp     x21, x22, [x8, #16]
    ldp     x23, x24, [x8, #32]
    ldp     x4,  x5,  [x0, #0]
    ldp     x7,  x8,  [x1, #0]
    ldp     x9,  x10, [x1, #16]
    ldp     x11, x12, [x1, #32]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adc     x25, xzr, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, xzr, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #16]
    ldp     x7,  x8,  [x1, #48]
    ldp     x9,  x10, [x1, #64]
    ldp     x11, x12, [x1, #80]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #32]
    ldp     x7,  x8,  [x1, #96]
    ldp     x9,  x10, [x1, #112]
    ldp     x11, x12, [x1, #128]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #48]
    ldp     x7,  x8,  [x1, #144]
    ldp     x9,  x10, [x1, #160]
    ldp     x11, x12, [x1, #176]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #64]
    ldp     x7,  x8,  [x1, #192]
    ldp     x9,  x10, [x1, #208]
    ldp     x11, x12, [x1, #224]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #80]
    ldp     x7,  x8,  [x1, #240]
    ldp     x9,  x10, [x1, #256]
    ldp     x11, x12, [x1, #272]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #96]
    ldp     x7,  x8,  [x1, #288]
    ldp     x9,  x10, [x1, #304]
    ldp     x11, x12, [x1, #320]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x7,  x8,  [x3, #48]
    ldp     x9,  x10, [x3, #64]
    ldp     x11, x12, [x3, #80]
    mul     x6,  x19, x29
    mul     x13, x6,  x7
    mul     x14, x6,  x8
    mul     x15, x6,  x9
    mul     x16, x6,  x10
    mul     x17, x6,  x11
    mul     x18, x6,  x12
    cmn     x19, x13
    adcs    x19, x20, x14
    adcs    x20, x21, x15
    adcs    x21, x22, x16
    adcs    x22, x23, x17
    adcs    x23, x24, x18
    adcs    x24, x25, xzr
    adc     x25, x26, xzr
    umulh   x13, x6,  x7
    umulh   x14, x6,  x8
    umulh   x15, x6,  x9
    umulh   x16, x6,  x10
    umulh   x17, x6,  x11
    umulh   x18, x6,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adc     x25, x25, xzr
    mul     x6,  x19, x29
    mul     x13, x6,  x7
    mul     x14, x6,  x8
    mul     x15, x6,  x9
    mul     x16, x6,  x10
    mul     x17, x6,  x11
    mul     x18, x6,  x12
    cmn     x19, x13
    adcs    x19, x20, x14
    adcs    x20, x21, x15
    adcs    x21, x22, x16
    adcs    x22, x23, x17
    adcs    x23, x24, x18
    adc     x24, x25, xzr
    umulh   x13, x6,  x7
    umulh   x14, x6,  x8
    umulh   x15, x6,  x9
    umulh   x16, x6,  x10
    umulh   x17, x6,  x11
    umulh   x18, x6,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adc     x24, x24, x18
    umulh   x6,  x24, x30
    lsr     x6,  x6,  #56
    add     x13, x6,  x6, lsl #1
    add     x13, x3,  x13, lsl #4
    ldp     x14, x15, [x13, #0]
    ldp     x16, x17, [x13, #16]
    ldp     x18, x25, [x13, #32]
    subs    x19, x19, x14
    sbcs    x20, x20, x15
    sbcs    x21, x21, x16
    sbcs    x22, x22, x17
    sbcs    x23, x23, x18
    sbc     x24, x24, x25
    subs    x13, x19, x7
    sbcs    x14, x20, x8
    sbcs    x15, x21, x9
    sbcs    x16, x22, x10
    sbcs    x17, x23, x11
    sbcs    x18, x24, x12
    csel    x19, x13, x19, hs
    csel    x20, x14, x20, hs
    csel    x21, x15, x21, hs
    csel    x22, x16, x22, hs
    csel    x23, x17, x23, hs
    csel    x24, x18, x24, hs
    stp     x19, x20, [x27], #64
    stp     x21, x22, [x27, #-48]
    stp     x23, x24, [x27, #-32]
    add     x0,  x0,  #112
    subs    x28, x28, #1
    b.ne    L_crt_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #96
L_crt_ret:
    ret

// Stwo Chunk-Fused CRT7 -> Split P_127=2^127-1 (k=8) + P_61=2^61-1 (k=2) (hash_keys=224B) -> 32B Record Pack:
// Args: x0=u7, x1=w_tbl(+inv_q7@336, +p_inv_neg@392, +p_inv_p5@400), x2=km_tbl,
//       x3=p_tbl, x4=hash_keys(224B), x5=out_recs(32B stride), x6=count, x7=idx_pair_ptr(16B)
.globl _crt7_hash_p167_k6_pack32_loop_asm
_crt7_hash_p167_k6_pack32_loop_asm:
    cbz     x6, L_chp_ret
    sub     sp, sp, #160
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    ldp     x8,  x9,  [x1, #392]
    stp     x8,  x9,  [sp, #96]
    ldp     x8,  x9,  [x7, #0]
    stp     x8,  x9,  [sp, #112]
    stp     x4,  x5,  [sp, #128]
    stp     x6,  x7,  [sp, #144]
    mov     x30, x6
L_chp_loop:
    ldr     x7,  [x0, #8]
    ldr     x8,  [x0, #24]
    ldp     x14, x15, [x1, #336]
    umulh   x7,  x7,  x14
    umulh   x8,  x8,  x15
    add     x7,  x7,  x8
    ldr     x9,  [x0, #40]
    ldr     x10, [x0, #56]
    ldp     x14, x15, [x1, #352]
    umulh   x9,  x9,  x14
    umulh   x10, x10, x15
    add     x7,  x7,  x9
    add     x7,  x7,  x10
    ldr     x11, [x0, #72]
    ldr     x12, [x0, #88]
    ldp     x14, x15, [x1, #368]
    umulh   x11, x11, x14
    umulh   x12, x12, x15
    add     x7,  x7,  x11
    add     x7,  x7,  x12
    ldr     x13, [x0, #104]
    ldr     x14, [x1, #384]
    umulh   x13, x13, x14
    add     x7,  x7,  x13
    mov     x8,  #0x8000000000000
    add     x7,  x7,  x8
    lsr     x7,  x7,  #52
    add     x8,  x7,  x7, lsl #1
    add     x8,  x2,  x8, lsl #4
    ldp     x19, x20, [x8, #0]
    ldp     x21, x22, [x8, #16]
    ldp     x23, x24, [x8, #32]
    ldp     x4,  x5,  [x0, #0]
    ldp     x7,  x8,  [x1, #0]
    ldp     x9,  x10, [x1, #16]
    ldp     x11, x12, [x1, #32]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adc     x25, xzr, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, xzr, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #16]
    ldp     x7,  x8,  [x1, #48]
    ldp     x9,  x10, [x1, #64]
    ldp     x11, x12, [x1, #80]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #32]
    ldp     x7,  x8,  [x1, #96]
    ldp     x9,  x10, [x1, #112]
    ldp     x11, x12, [x1, #128]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #48]
    ldp     x7,  x8,  [x1, #144]
    ldp     x9,  x10, [x1, #160]
    ldp     x11, x12, [x1, #176]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #64]
    ldp     x7,  x8,  [x1, #192]
    ldp     x9,  x10, [x1, #208]
    ldp     x11, x12, [x1, #224]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #80]
    ldp     x7,  x8,  [x1, #240]
    ldp     x9,  x10, [x1, #256]
    ldp     x11, x12, [x1, #272]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [x0, #96]
    ldp     x7,  x8,  [x1, #288]
    ldp     x9,  x10, [x1, #304]
    ldp     x11, x12, [x1, #320]
    mul     x13, x4,  x7
    mul     x14, x4,  x8
    mul     x15, x4,  x9
    mul     x16, x4,  x10
    mul     x17, x4,  x11
    mul     x18, x4,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adcs    x25, x25, xzr
    adc     x26, x26, xzr
    umulh   x13, x4,  x7
    umulh   x14, x4,  x8
    umulh   x15, x4,  x9
    umulh   x16, x4,  x10
    umulh   x17, x4,  x11
    umulh   x18, x4,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    mul     x13, x5,  x7
    mul     x14, x5,  x8
    mul     x15, x5,  x9
    mul     x16, x5,  x10
    mul     x17, x5,  x11
    mul     x18, x5,  x12
    adds    x20, x20, x13
    adcs    x21, x21, x14
    adcs    x22, x22, x15
    adcs    x23, x23, x16
    adcs    x24, x24, x17
    adcs    x25, x25, x18
    adc     x26, x26, xzr
    umulh   x13, x5,  x7
    umulh   x14, x5,  x8
    umulh   x15, x5,  x9
    umulh   x16, x5,  x10
    umulh   x17, x5,  x11
    umulh   x18, x5,  x12
    adds    x21, x21, x13
    adcs    x22, x22, x14
    adcs    x23, x23, x15
    adcs    x24, x24, x16
    adcs    x25, x25, x17
    adc     x26, x26, x18
    ldp     x4,  x5,  [sp, #96]
    ldp     x7,  x8,  [x3, #48]
    ldp     x9,  x10, [x3, #64]
    ldp     x11, x12, [x3, #80]
    mul     x6,  x19, x4
    mul     x13, x6,  x7
    mul     x14, x6,  x8
    mul     x15, x6,  x9
    mul     x16, x6,  x10
    mul     x17, x6,  x11
    mul     x18, x6,  x12
    cmn     x19, x13
    adcs    x19, x20, x14
    adcs    x20, x21, x15
    adcs    x21, x22, x16
    adcs    x22, x23, x17
    adcs    x23, x24, x18
    adcs    x24, x25, xzr
    adc     x25, x26, xzr
    umulh   x13, x6,  x7
    umulh   x14, x6,  x8
    umulh   x15, x6,  x9
    umulh   x16, x6,  x10
    umulh   x17, x6,  x11
    umulh   x18, x6,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adcs    x24, x24, x18
    adc     x25, x25, xzr
    mul     x6,  x19, x4
    mul     x13, x6,  x7
    mul     x14, x6,  x8
    mul     x15, x6,  x9
    mul     x16, x6,  x10
    mul     x17, x6,  x11
    mul     x18, x6,  x12
    cmn     x19, x13
    adcs    x19, x20, x14
    adcs    x20, x21, x15
    adcs    x21, x22, x16
    adcs    x22, x23, x17
    adcs    x23, x24, x18
    adc     x24, x25, xzr
    umulh   x13, x6,  x7
    umulh   x14, x6,  x8
    umulh   x15, x6,  x9
    umulh   x16, x6,  x10
    umulh   x17, x6,  x11
    umulh   x18, x6,  x12
    adds    x19, x19, x13
    adcs    x20, x20, x14
    adcs    x21, x21, x15
    adcs    x22, x22, x16
    adcs    x23, x23, x17
    adc     x24, x24, x18
    umulh   x6,  x24, x5
    lsr     x6,  x6,  #56
    add     x13, x6,  x6, lsl #1
    add     x13, x3,  x13, lsl #4
    ldp     x14, x15, [x13, #0]
    ldp     x16, x17, [x13, #16]
    ldp     x18, x25, [x13, #32]
    subs    x19, x19, x14
    sbcs    x20, x20, x15
    sbcs    x21, x21, x16
    sbcs    x22, x22, x17
    sbcs    x23, x23, x18
    sbc     x24, x24, x25
    subs    x13, x19, x7
    sbcs    x14, x20, x8
    sbcs    x15, x21, x9
    sbcs    x16, x22, x10
    sbcs    x17, x23, x11
    sbcs    x18, x24, x12
    csel    x19, x13, x19, hs
    csel    x20, x14, x20, hs
    csel    x21, x15, x21, hs
    csel    x22, x16, x22, hs
    csel    x23, x17, x23, hs
    csel    x24, x18, x24, hs
    ldp     x28, x27, [sp, #128]
    ldp     x25, x26, [sp, #112]
    ldp     x10, x11, [x28, #0]
    ldr     x12, [x28, #16]
    ldp     x13, x14, [x28, #24]
    ldr     x15, [x28, #40]
    mul     x4, x21, x10
    umulh   x5, x21, x10
    adds    x4, x4, x19
    adcs    x5, x5, x20
    adc     x6, xzr, xzr
    mul     x16, x23, x13
    umulh   x17, x23, x13
    adds    x4, x4, x16
    adcs    x5, x5, x17
    adc     x6, x6, xzr
    mul     x16, x21, x11
    umulh   x17, x21, x11
    adds    x5, x5, x16
    adcs    x6, x6, x17
    adc     x7, xzr, xzr
    mul     x16, x22, x10
    umulh   x17, x22, x10
    adds    x5, x5, x16
    adcs    x6, x6, x17
    adc     x7, x7, xzr
    mul     x16, x23, x14
    umulh   x17, x23, x14
    adds    x5, x5, x16
    adcs    x6, x6, x17
    adc     x7, x7, xzr
    mul     x16, x24, x13
    umulh   x17, x24, x13
    adds    x5, x5, x16
    adcs    x6, x6, x17
    adc     x7, x7, xzr
    mul     x16, x21, x12
    umulh   x17, x21, x12
    adds    x6, x6, x16
    adcs    x7, x7, x17
    adc     x8, xzr, xzr
    mul     x16, x22, x11
    umulh   x17, x22, x11
    adds    x6, x6, x16
    adcs    x7, x7, x17
    adc     x8, x8, xzr
    mul     x16, x23, x15
    umulh   x17, x23, x15
    adds    x6, x6, x16
    adcs    x7, x7, x17
    adc     x8, x8, xzr
    mul     x16, x24, x14
    umulh   x17, x24, x14
    adds    x6, x6, x16
    adcs    x7, x7, x17
    adc     x8, x8, xzr
    mul     x16, x22, x12
    umulh   x17, x22, x12
    adds    x7, x7, x16
    adc     x8, x8, x17
    mul     x16, x24, x15
    umulh   x17, x24, x15
    adds    x7, x7, x16
    adc     x8, x8, x17
    ldp     x15, x17, [x28, #192]
    mul     x13, x7, x15
    umulh   x14, x7, x15
    adds    x4, x4, x13
    adcs    x5, x5, x14
    adc     x6, x6, xzr
    mul     x13, x8, x15
    umulh   x14, x8, x15
    adds    x5, x5, x13
    adcs    x6, x6, x14
    adc     x7, xzr, xzr
    extr    x13, x7, x6, #39
    and     x6, x6, #0x7fffffffff
    lsr     x15, x17, #1
    mul     x13, x13, x15
    adds    x4, x4, x13
    adcs    x5, x5, xzr
    adc     x6, x6, xzr
    and     x22, x4, #0x00ffffffffffffff
    extr    x23, x5, x4, #56
    and     x23, x23, #0x00ffffffffffffff
    extr    x24, x6, x5, #48
    mul     x16, x24, x17
    ldp     x19, x20, [x28, #48]
    ldr     x21, [x28, #64]
    mul     x10, x21, x17
    mul     x4, x19, x22
    umulh   x5, x19, x22
    mul     x11, x20, x16
    umulh   x12, x20, x16
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x11, x10, x23
    umulh   x12, x10, x23
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x6, x19, x23
    umulh   x7, x19, x23
    mul     x11, x20, x22
    umulh   x12, x20, x22
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x11, x21, x16
    umulh   x12, x21, x16
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x8, x19, x24
    umulh   x9, x19, x24
    mul     x11, x20, x23
    umulh   x12, x20, x23
    adds    x8, x8, x11
    adc     x9, x9, x12
    mul     x11, x21, x22
    umulh   x12, x21, x22
    adds    x8, x8, x11
    adc     x9, x9, x12
    ldp     x11, x12, [x28, #72]
    ldr     x13, [x28, #88]
    extr    x14, x5, x4, #56
    lsr     x5, x5, #56
    and     x19, x4, #0x00ffffffffffffff
    adds    x6, x6, x14
    adc     x7, x7, x5
    extr    x14, x7, x6, #56
    and     x20, x6, #0x00ffffffffffffff
    add     x14, x14, x13
    adds    x8, x8, x14
    adc     x9, x9, xzr
    extr    x14, x9, x8, #55
    and     x21, x8, #0x007fffffffffffff
    add     x19, x19, x11
    mul     x4, x14, x15
    umulh   x5, x14, x15
    adds    x19, x19, x4
    adc     x5, x5, xzr
    extr    x4, x5, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x12
    add     x20, x20, x4
    mul     x10, x21, x17
    mul     x4, x19, x22
    umulh   x5, x19, x22
    mul     x11, x20, x16
    umulh   x12, x20, x16
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x11, x10, x23
    umulh   x12, x10, x23
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x6, x19, x23
    umulh   x7, x19, x23
    mul     x11, x20, x22
    umulh   x12, x20, x22
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x11, x21, x16
    umulh   x12, x21, x16
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x8, x19, x24
    umulh   x9, x19, x24
    mul     x11, x20, x23
    umulh   x12, x20, x23
    adds    x8, x8, x11
    adc     x9, x9, x12
    mul     x11, x21, x22
    umulh   x12, x21, x22
    adds    x8, x8, x11
    adc     x9, x9, x12
    ldp     x11, x12, [x28, #96]
    ldr     x13, [x28, #112]
    extr    x14, x5, x4, #56
    lsr     x5, x5, #56
    and     x19, x4, #0x00ffffffffffffff
    adds    x6, x6, x14
    adc     x7, x7, x5
    extr    x14, x7, x6, #56
    and     x20, x6, #0x00ffffffffffffff
    add     x14, x14, x13
    adds    x8, x8, x14
    adc     x9, x9, xzr
    extr    x14, x9, x8, #55
    and     x21, x8, #0x007fffffffffffff
    add     x19, x19, x11
    mul     x4, x14, x15
    umulh   x5, x14, x15
    adds    x19, x19, x4
    adc     x5, x5, xzr
    extr    x4, x5, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x12
    add     x20, x20, x4
    mul     x10, x21, x17
    mul     x4, x19, x22
    umulh   x5, x19, x22
    mul     x11, x20, x16
    umulh   x12, x20, x16
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x11, x10, x23
    umulh   x12, x10, x23
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x6, x19, x23
    umulh   x7, x19, x23
    mul     x11, x20, x22
    umulh   x12, x20, x22
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x11, x21, x16
    umulh   x12, x21, x16
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x8, x19, x24
    umulh   x9, x19, x24
    mul     x11, x20, x23
    umulh   x12, x20, x23
    adds    x8, x8, x11
    adc     x9, x9, x12
    mul     x11, x21, x22
    umulh   x12, x21, x22
    adds    x8, x8, x11
    adc     x9, x9, x12
    ldp     x11, x12, [x28, #120]
    ldr     x13, [x28, #136]
    extr    x14, x5, x4, #56
    lsr     x5, x5, #56
    and     x19, x4, #0x00ffffffffffffff
    adds    x6, x6, x14
    adc     x7, x7, x5
    extr    x14, x7, x6, #56
    and     x20, x6, #0x00ffffffffffffff
    add     x14, x14, x13
    adds    x8, x8, x14
    adc     x9, x9, xzr
    extr    x14, x9, x8, #55
    and     x21, x8, #0x007fffffffffffff
    add     x19, x19, x11
    mul     x4, x14, x15
    umulh   x5, x14, x15
    adds    x19, x19, x4
    adc     x5, x5, xzr
    extr    x4, x5, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x12
    add     x20, x20, x4
    mul     x10, x21, x17
    mul     x4, x19, x22
    umulh   x5, x19, x22
    mul     x11, x20, x16
    umulh   x12, x20, x16
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x11, x10, x23
    umulh   x12, x10, x23
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x6, x19, x23
    umulh   x7, x19, x23
    mul     x11, x20, x22
    umulh   x12, x20, x22
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x11, x21, x16
    umulh   x12, x21, x16
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x8, x19, x24
    umulh   x9, x19, x24
    mul     x11, x20, x23
    umulh   x12, x20, x23
    adds    x8, x8, x11
    adc     x9, x9, x12
    mul     x11, x21, x22
    umulh   x12, x21, x22
    adds    x8, x8, x11
    adc     x9, x9, x12
    ldp     x11, x12, [x28, #144]
    ldr     x13, [x28, #160]
    extr    x14, x5, x4, #56
    lsr     x5, x5, #56
    and     x19, x4, #0x00ffffffffffffff
    adds    x6, x6, x14
    adc     x7, x7, x5
    extr    x14, x7, x6, #56
    and     x20, x6, #0x00ffffffffffffff
    add     x14, x14, x13
    adds    x8, x8, x14
    adc     x9, x9, xzr
    extr    x14, x9, x8, #55
    and     x21, x8, #0x007fffffffffffff
    add     x19, x19, x11
    mul     x4, x14, x15
    umulh   x5, x14, x15
    adds    x19, x19, x4
    adc     x5, x5, xzr
    extr    x4, x5, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x12
    add     x20, x20, x4
    mul     x10, x21, x17
    mul     x4, x19, x22
    umulh   x5, x19, x22
    mul     x11, x20, x16
    umulh   x12, x20, x16
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x11, x10, x23
    umulh   x12, x10, x23
    adds    x4, x4, x11
    adc     x5, x5, x12
    mul     x6, x19, x23
    umulh   x7, x19, x23
    mul     x11, x20, x22
    umulh   x12, x20, x22
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x11, x21, x16
    umulh   x12, x21, x16
    adds    x6, x6, x11
    adc     x7, x7, x12
    mul     x8, x19, x24
    umulh   x9, x19, x24
    mul     x11, x20, x23
    umulh   x12, x20, x23
    adds    x8, x8, x11
    adc     x9, x9, x12
    mul     x11, x21, x22
    umulh   x12, x21, x22
    adds    x8, x8, x11
    adc     x9, x9, x12
    ldp     x11, x12, [x28, #168]
    ldr     x13, [x28, #184]
    extr    x14, x5, x4, #56
    lsr     x5, x5, #56
    and     x19, x4, #0x00ffffffffffffff
    adds    x6, x6, x14
    adc     x7, x7, x5
    extr    x14, x7, x6, #56
    and     x20, x6, #0x00ffffffffffffff
    add     x14, x14, x13
    adds    x8, x8, x14
    adc     x9, x9, xzr
    extr    x14, x9, x8, #55
    and     x21, x8, #0x007fffffffffffff
    add     x19, x19, x11
    mul     x4, x14, x15
    umulh   x5, x14, x15
    adds    x19, x19, x4
    adc     x5, x5, xzr
    extr    x4, x5, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x12
    add     x20, x20, x4
    orr     x4, x19, x20, lsl #56
    lsr     x5, x20, #8
    lsr     x6, x21, #16
    adds    x5, x5, x21, lsl #48
    adc     x6, x6, xzr
    lsr     x10, x6, #39
    and     x6, x6, #0x7fffffffff
    mul     x10, x10, x15
    adds    x4, x4, x10
    adcs    x5, x5, xzr
    adc     x6, x6, xzr
    adds    x7, x4, #135
    adcs    x8, x5, xzr
    adc     x9, x6, xzr
    lsr     x10, x9, #39
    cmp     x10, #0
    and     x9, x9, #0x7fffffffff
    csel    x19, x7, x4, ne
    csel    x20, x8, x5, ne
    csel    x21, x9, x6, ne
    orr     x21, x21, x25, lsl #39
    extr    x22, x26, x25, #25
    orr     x22, x22, #0x8000000000000000
    stp     x19, x20, [x27, #0]
    stp     x21, x22, [x27, #16]
    adds    x25, x25, #1
    adc     x26, x26, xzr
    stp     x25, x26, [sp, #112]
    add     x27, x27, #32
    str     x27, [sp, #136]
    add     x0,  x0,  #112
    subs    x30, x30, #1
    b.ne    L_chp_loop
    ldp     x29, x30, [sp, #80]
    ldp     x27, x28, [sp, #64]
    ldp     x25, x26, [sp, #48]
    ldp     x23, x24, [sp, #32]
    ldp     x21, x22, [sp, #16]
    ldp     x19, x20, [sp, #0]
    add     sp,  sp,  #160
L_chp_ret:
    ret
