// Wave-3 Optimized 31-GPR Scalar ARMv8.0-A 4th-Power Special-Proth Radix-16 DIF Kernels
// Primes: q_j = t_j^4 * 2^84 + 1; spec[x8] backward-compat + [x8,#192]=(W8, wp_W8)
// 4-insn red4_barrett_t4 (M64=mu_red>>56) + 7i mul_w4_7i->mul_w8 + mul_w4_16q(9i) + hoisted x0/x1 bias
// Zero SIMD/NEON, 16-byte SP alignment, zero mid-function alignment NOPs.

.text
.p2align 4
.globl _r16_dif_asm
_r16_dif_asm:
    cbz     x1, L_r16_dif_ret
    cbz     x2, L_r16_dif_ret
    sub     sp, sp, #352
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    lsl     x15, x1, #4
    stp     x0,  x15, [sp, #96]
    stp     x1,  x2,  [sp, #112]
    stp     x3,  x4,  [sp, #128]
    lsr     x16, x7,  #56
    mov     x17, #480
    madd    x17, x1, x17, x4
    stp     x16, x17, [sp, #144]
    mov     x8,  x5
    mov     x9,  x6
    lsl     x10, x9,  #2
    lsl     x11, x9,  #4
    lsl     x13, x9,  #1
    lsl     x12, x15, #3
    sub     x12, x12, #16
L_r16_dif_blk_outer:
    ldp     x0,  x15, [sp, #96]
    add     x1,  x0,  x15
    add     x2,  x1,  x15
    add     x3,  x2,  x15
    add     x4,  x3,  x15
    add     x5,  x4,  x15
    add     x6,  x5,  x15
    add     x7,  x6,  x15
    ldr     x14, [sp, #136]
L_r16_dif_k_inner:
    ldp     x15, x16, [x8, #0]
    ldp     x17, x18, [x5]
    add     x29, x5,  x12
    ldp     x21, x22, [x29, #16]
    adds    x23, x17, #4
    adc     x24, x18, x10
    subs    x23, x23, x21
    sbc     x24, x24, x22
    adds    x17, x17, x21
    adc     x18, x18, x22
    extr    x29, x24, x23, #61
    umulh   x29, x29, x16
    mul     x19, x23, x15
    umulh   x20, x23, x15
    madd    x20, x24, x15, x20
    mul     x30, x29, x13
    subs    x19, x19, x29, lsl #1
    sbc     x20, x20, x30
    ldp     x21, x22, [x1]
    add     x29, x1,  x12
    ldp     x23, x24, [x29, #16]
    adds    x21, x21, #16
    adc     x22, x22, x11
    subs    x25, x21, x23
    sbc     x26, x22, x24
    adds    x21, x21, x23
    adc     x22, x22, x24
    adds    x27, x25, x19
    adc     x28, x26, x20
    stp     x27, x28, [sp, #160]
    subs    x27, x25, x19
    sbc     x28, x26, x20
    stp     x27, x28, [sp, #176]
    adds    x19, x21, x17
    adc     x20, x22, x18
    subs    x17, x21, x17
    sbc     x18, x22, x18
    ldp     x21, x22, [x7]
    add     x29, x7,  x12
    ldp     x23, x24, [x29, #16]
    adds    x25, x21, #4
    adc     x26, x22, x10
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x21, x21, x23
    adc     x22, x22, x24
    extr    x29, x26, x25, #61
    umulh   x29, x29, x16
    mul     x23, x25, x15
    umulh   x24, x25, x15
    madd    x24, x26, x15, x24
    mul     x30, x29, x13
    subs    x23, x23, x29, lsl #1
    sbc     x24, x24, x30
    ldp     x25, x26, [x3]
    add     x29, x3,  x12
    ldp     x27, x28, [x29, #16]
    adds    x29, x25, #16
    adc     x30, x26, x11
    subs    x29, x29, x27
    sbc     x30, x30, x28
    adds    x25, x25, x27
    adc     x26, x26, x28
    adds    x27, x29, x23
    adc     x28, x30, x24
    stp     x27, x28, [sp, #192]
    subs    x27, x29, x23
    sbc     x28, x30, x24
    stp     x27, x28, [sp, #208]
    adds    x23, x25, x21
    adc     x24, x26, x22
    adds    x25, x25, #16
    adc     x26, x26, x11
    subs    x25, x25, x21
    sbc     x26, x26, x22
    subs    x21, x19, x23
    sbc     x22, x20, x24
    adds    x19, x19, x23
    adc     x20, x20, x24
    subs    x19, x19, #16
    sbc     x20, x20, x11
    stp     x19, x20, [sp, #224]
    ldr     x27, [sp, #144]
    umulh   x29, x22, x27
    mul     x30, x29, x9
    subs    x21, x21, x29
    sbc     x22, x22, x30
    extr    x29, x22, x21, #60
    umulh   x29, x29, x16
    mul     x19, x21, x15
    umulh   x20, x21, x15
    madd    x20, x22, x15, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    stp     x19, x20, [sp, #240]
    ldp     x27, x28, [x8, #192]
    umulh   x29, x18, x28
    mul     x19, x17, x27
    umulh   x20, x17, x27
    madd    x20, x18, x27, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    umulh   x29, x26, x28
    mul     x21, x25, x27
    umulh   x22, x25, x27
    madd    x22, x26, x27, x22
    mul     x30, x29, x9
    subs    x21, x21, x29
    sbc     x22, x22, x30
    extr    x29, x22, x21, #60
    umulh   x29, x29, x16
    mul     x23, x21, x15
    umulh   x24, x21, x15
    madd    x24, x22, x15, x24
    mul     x30, x29, x9
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x17, x19, x23
    adc     x18, x20, x24
    extr    x29, x20, x19, #60
    umulh   x29, x29, x16
    mul     x23, x19, x15
    umulh   x24, x19, x15
    madd    x24, x20, x15, x24
    mul     x30, x29, x9
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x25, x23, x21
    adc     x26, x24, x22
    stp     x25, x26, [sp, #320]
    ldp     x19, x20, [x2]
    add     x29, x2,  x12
    ldp     x21, x22, [x29, #16]
    adds    x23, x19, #4
    adc     x24, x20, x10
    subs    x23, x23, x21
    sbc     x24, x24, x22
    adds    x19, x19, x21
    adc     x20, x20, x22
    ldp     x21, x22, [x6]
    add     x29, x6,  x12
    ldp     x25, x26, [x29, #16]
    adds    x29, x21, #4
    adc     x30, x22, x10
    subs    x29, x29, x25
    sbc     x30, x30, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    adds    x25, x19, x21
    adc     x26, x20, x22
    stp     x25, x26, [sp, #288]
    lsl     x25, x10, #1
    adds    x19, x19, #8
    adc     x20, x20, x25
    subs    x19, x19, x21
    sbc     x20, x20, x22
    umulh   x25, x30, x16
    mul     x21, x29, x15
    umulh   x22, x29, x15
    madd    x22, x30, x15, x22
    mul     x26, x25, x11
    subs    x21, x21, x25, lsl #4
    sbc     x22, x22, x26
    adds    x21, x23, x21
    adc     x22, x24, x22
    umulh   x25, x22, x28
    mul     x26, x21, x27
    umulh   x21, x21, x27
    madd    x21, x22, x27, x21
    mul     x22, x25, x9
    subs    x25, x26, x25
    sbc     x26, x21, x22
    stp     x25, x26, [sp, #256]
    umulh   x25, x24, x16
    mul     x21, x23, x15
    umulh   x22, x23, x15
    madd    x22, x24, x15, x22
    mul     x26, x25, x11
    subs    x21, x21, x25, lsl #4
    sbc     x22, x22, x26
    adds    x21, x21, x29
    adc     x22, x22, x30
    umulh   x29, x22, x28
    mul     x25, x21, x27
    umulh   x26, x21, x27
    madd    x26, x22, x27, x26
    mul     x30, x29, x9
    subs    x25, x25, x29
    sbc     x26, x26, x30
    stp     x25, x26, [sp, #272]
    extr    x29, x20, x19, #62
    umulh   x29, x29, x16
    lsr     x30, x29, #62
    mul     x25, x19, x15
    umulh   x26, x19, x15
    madd    x26, x20, x15, x26
    madd    x30, x29, x10, x30
    subs    x25, x25, x29, lsl #2
    sbc     x26, x26, x30
    ldp     x19, x20, [x4]
    add     x29, x4,  x12
    ldp     x21, x22, [x29, #16]
    adds    x23, x19, #4
    adc     x24, x20, x10
    subs    x23, x23, x21
    sbc     x24, x24, x22
    adds    x19, x19, x21
    adc     x20, x20, x22
    extr    x29, x24, x23, #61
    umulh   x29, x29, x16
    mul     x21, x23, x15
    umulh   x22, x23, x15
    madd    x22, x24, x15, x22
    mul     x30, x29, x13
    subs    x21, x21, x29, lsl #1
    sbc     x22, x22, x30
    ldp     x23, x24, [x0]
    add     x29, x0,  x12
    ldp     x27, x28, [x29, #16]
    lsl     x29, x11, #1
    adds    x23, x23, #32
    adc     x24, x24, x29
    subs    x15, x23, x27
    sbc     x16, x24, x28
    adds    x23, x23, x27
    adc     x24, x24, x28
    adds    x27, x15, x21
    adc     x28, x16, x22
    stp     x27, x28, [sp, #304]
    subs    x27, x15, x21
    sbc     x28, x16, x22
    stp     x27, x28, [sp, #336]
    adds    x21, x23, x19
    adc     x22, x24, x20
    subs    x19, x23, x19
    sbc     x20, x24, x20
    ldp     x23, x24, [sp, #288]
    ldp     x27, x28, [sp, #224]
    adds    x15, x21, x23
    adc     x16, x22, x24
    subs    x21, x21, x23
    sbc     x22, x22, x24
    subs    x23, x15, x27
    sbc     x24, x16, x28
    subs    x15, x15, #32
    sbc     x16, x16, x29
    adds    x15, x15, x27
    adc     x16, x16, x28
    ldr     x27, [sp, #144]
    umulh   x29, x16, x27
    mul     x30, x29, x9
    subs    x15, x15, x29
    sbc     x16, x16, x30
    stp     x15, x16, [x0], #16
    ldp     x27, x28, [x14, #240]
    umulh   x15, x23, x28
    umulh   x16, x24, x27
    mul     x29, x24, x28
    umulh   x30, x24, x28
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #224]
    mul     x15, x23, x27
    umulh   x16, x23, x27
    madd    x16, x23, x28, x16
    madd    x16, x24, x27, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    stp     x15, x16, [x1], #16
    ldp     x27, x28, [sp, #240]
    adds    x23, x21, x27
    adc     x24, x22, x28
    subs    x21, x21, x27
    sbc     x22, x22, x28
    ldp     x27, x28, [x14, #112]
    umulh   x15, x23, x28
    umulh   x16, x24, x27
    mul     x29, x24, x28
    umulh   x30, x24, x28
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #96]
    mul     x15, x23, x27
    umulh   x16, x23, x27
    madd    x16, x23, x28, x16
    madd    x16, x24, x27, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    stp     x15, x16, [x2], #16
    ldp     x27, x28, [x14, #368]
    umulh   x15, x21, x28
    umulh   x16, x22, x27
    mul     x29, x22, x28
    umulh   x30, x22, x28
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #352]
    mul     x15, x21, x27
    umulh   x16, x21, x27
    madd    x16, x21, x28, x16
    madd    x16, x22, x27, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    stp     x15, x16, [x3], #16
    adds    x23, x19, x25
    adc     x24, x20, x26
    subs    x19, x19, x25
    sbc     x20, x20, x26
    adds    x25, x23, x17
    adc     x26, x24, x18
    subs    x23, x23, x17
    sbc     x24, x24, x18
    ldp     x17, x18, [x14, #48]
    umulh   x15, x25, x18
    umulh   x16, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #32]
    mul     x15, x25, x17
    umulh   x16, x25, x17
    madd    x16, x25, x18, x16
    madd    x16, x26, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    stp     x15, x16, [x4], #16
    ldp     x17, x18, [x14, #304]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #288]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    stp     x15, x16, [x5], #16
    ldp     x27, x28, [sp, #320]
    adds    x25, x19, x27
    adc     x26, x20, x28
    subs    x23, x19, x27
    sbc     x24, x20, x28
    ldp     x17, x18, [x14, #176]
    umulh   x15, x25, x18
    umulh   x16, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #160]
    mul     x15, x25, x17
    umulh   x16, x25, x17
    madd    x16, x25, x18, x16
    madd    x16, x26, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    stp     x15, x16, [x6], #16
    ldp     x17, x18, [x14, #432]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #416]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    stp     x15, x16, [x7], #16
    ldp     x17, x18, [sp, #160]
    ldp     x19, x20, [sp, #208]
    ldp     x21, x22, [sp, #192]
    ldp     x23, x24, [sp, #176]
    ldp     x27, x28, [x8, #80]
    ldp     x25, x26, [x8, #96]
    umulh   x15, x17, x26
    umulh   x16, x18, x25
    mul     x29, x18, x26
    umulh   x30, x18, x26
    add     x15, x15, x16
    adds    x29, x29, x15
    adc     x30, x30, xzr
    mul     x15, x17, x27
    umulh   x16, x17, x27
    madd    x16, x17, x28, x16
    madd    x16, x18, x27, x16
    madd    x30, x29, x9, x30
    subs    x17, x15, x29
    sbc     x18, x16, x30
    umulh   x15, x19, x26
    umulh   x16, x20, x25
    mul     x29, x20, x26
    umulh   x30, x20, x26
    add     x15, x15, x16
    adds    x29, x29, x15
    adc     x30, x30, xzr
    mul     x15, x19, x27
    umulh   x16, x19, x27
    madd    x16, x19, x28, x16
    madd    x16, x20, x27, x16
    madd    x30, x29, x9, x30
    subs    x19, x15, x29
    sbc     x20, x16, x30
    ldp     x27, x28, [x8, #112]
    ldp     x25, x26, [x8, #128]
    umulh   x15, x21, x26
    umulh   x16, x22, x25
    mul     x29, x22, x26
    umulh   x30, x22, x26
    add     x15, x15, x16
    adds    x29, x29, x15
    adc     x30, x30, xzr
    mul     x15, x21, x27
    umulh   x16, x21, x27
    madd    x16, x21, x28, x16
    madd    x16, x22, x27, x16
    madd    x30, x29, x9, x30
    subs    x21, x15, x29
    sbc     x22, x16, x30
    umulh   x15, x23, x26
    umulh   x16, x24, x25
    mul     x29, x24, x26
    umulh   x30, x24, x26
    add     x15, x15, x16
    adds    x29, x29, x15
    adc     x30, x30, xzr
    mul     x15, x23, x27
    umulh   x16, x23, x27
    madd    x16, x23, x28, x16
    madd    x16, x24, x27, x16
    madd    x30, x29, x9, x30
    subs    x23, x15, x29
    sbc     x24, x16, x30
    ldp     x15, x16, [x8, #0]
    adds    x25, x23, x19
    adc     x26, x24, x20
    subs    x23, x23, x19
    sbc     x24, x24, x20
    extr    x29, x26, x25, #61
    umulh   x29, x29, x16
    mul     x27, x25, x15
    umulh   x28, x25, x15
    madd    x28, x26, x15, x28
    mul     x30, x29, x13
    subs    x27, x27, x29, lsl #1
    sbc     x28, x28, x30
    stp     x27, x28, [sp, #288]
    adds    x19, x17, x21
    adc     x20, x18, x22
    adds    x17, x17, #4
    adc     x18, x18, x10
    subs    x17, x17, x21
    sbc     x18, x18, x22
    extr    x29, x18, x17, #61
    umulh   x29, x29, x16
    mul     x21, x17, x15
    umulh   x22, x17, x15
    madd    x22, x18, x15, x22
    mul     x30, x29, x13
    subs    x21, x21, x29, lsl #1
    sbc     x22, x22, x30
    ldp     x15, x16, [sp, #304]
    ldp     x17, x18, [sp, #256]
    adds    x25, x15, x17
    adc     x26, x16, x18
    subs    x27, x15, x17
    sbc     x28, x16, x18
    adds    x15, x25, x19
    adc     x16, x26, x20
    subs    x25, x25, x19
    sbc     x26, x26, x20
    ldp     x19, x20, [x14, #16]
    umulh   x17, x15, x20
    umulh   x18, x16, x19
    mul     x29, x16, x20
    umulh   x30, x16, x20
    adds    x29, x29, x17
    adc     x30, x30, xzr
    adds    x29, x29, x18
    adc     x30, x30, xzr
    ldp     x19, x20, [x14], #480
    mul     x17, x15, x19
    umulh   x18, x15, x19
    madd    x18, x15, x20, x18
    madd    x18, x16, x19, x18
    madd    x30, x29, x9, x30
    subs    x17, x17, x29
    sbc     x18, x18, x30
    add     x30, x0, x12
    stp     x17, x18, [x30]
    ldp     x17, x18, [x14, #-208]
    umulh   x15, x25, x18
    umulh   x16, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-224]
    mul     x15, x25, x17
    umulh   x16, x25, x17
    madd    x16, x25, x18, x16
    madd    x16, x26, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    add     x30, x1, x12
    stp     x15, x16, [x30]
    adds    x19, x27, x21
    adc     x20, x28, x22
    subs    x21, x27, x21
    sbc     x22, x28, x22
    ldp     x17, x18, [x14, #-336]
    umulh   x15, x19, x18
    umulh   x16, x20, x17
    mul     x29, x20, x18
    umulh   x30, x20, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-352]
    mul     x15, x19, x17
    umulh   x16, x19, x17
    madd    x16, x19, x18, x16
    madd    x16, x20, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    add     x30, x2, x12
    stp     x15, x16, [x30]
    ldp     x17, x18, [x14, #-80]
    umulh   x15, x21, x18
    umulh   x16, x22, x17
    mul     x29, x22, x18
    umulh   x30, x22, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-96]
    mul     x15, x21, x17
    umulh   x16, x21, x17
    madd    x16, x21, x18, x16
    madd    x16, x22, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    add     x30, x3, x12
    stp     x15, x16, [x30]
    ldp     x15, x16, [sp, #336]
    ldp     x17, x18, [sp, #272]
    adds    x25, x15, x17
    adc     x26, x16, x18
    subs    x27, x15, x17
    sbc     x28, x16, x18
    ldp     x21, x22, [sp, #288]
    adds    x19, x25, x23
    adc     x20, x26, x24
    subs    x23, x25, x23
    sbc     x24, x26, x24
    adds    x25, x27, x21
    adc     x26, x28, x22
    subs    x21, x27, x21
    sbc     x22, x28, x22
    ldp     x17, x18, [x14, #-400]
    umulh   x15, x19, x18
    umulh   x16, x20, x17
    mul     x29, x20, x18
    umulh   x30, x20, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-416]
    mul     x15, x19, x17
    umulh   x16, x19, x17
    madd    x16, x19, x18, x16
    madd    x16, x20, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    add     x30, x4, x12
    stp     x15, x16, [x30]
    ldp     x17, x18, [x14, #-144]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-160]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    add     x30, x5, x12
    stp     x15, x16, [x30]
    ldp     x17, x18, [x14, #-272]
    umulh   x15, x25, x18
    umulh   x16, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-288]
    mul     x15, x25, x17
    umulh   x16, x25, x17
    madd    x16, x25, x18, x16
    madd    x16, x26, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    add     x30, x6, x12
    stp     x15, x16, [x30]
    ldp     x17, x18, [x14, #-16]
    umulh   x15, x21, x18
    umulh   x16, x22, x17
    mul     x29, x22, x18
    umulh   x30, x22, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-32]
    mul     x15, x21, x17
    umulh   x16, x21, x17
    madd    x16, x21, x18, x16
    madd    x16, x22, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    add     x30, x7, x12
    stp     x15, x16, [x30]
    ldr     x15, [sp, #152]
    cmp     x14, x15
    b.ne    L_r16_dif_k_inner
    ldr     x15, [sp, #96]
    ldr     x16, [sp, #128]
    add     x15, x15, x16
    str     x15, [sp, #96]
    ldr     x16, [sp, #120]
    subs    x16, x16, #1
    str     x16, [sp, #120]
    b.ne    L_r16_dif_blk_outer
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #352
L_r16_dif_ret:
    ret

.globl _r16_dif_s16_1_asm
_r16_dif_s16_1_asm:
    cbz     x1, L_r16_dif1_ret
    sub     sp, sp, #224
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    mov     x13, x1
    mov     x8,  x2
    mov     x9,  x3
    lsr     x1,  x4,  #56
    ldp     x2,  x3,  [x8, #0]
    ldp     x4,  x5,  [x8, #192]
    lsl     x6,  x9,  #1
    lsl     x10, x9,  #2
    lsl     x11, x9,  #4
    lsl     x7,  x9,  #5
L_r16_dif1_blk_loop:
    ldp     x15, x16, [x0, #80]
    ldp     x17, x18, [x0, #208]
    adds    x19, x15, #4
    adc     x20, x16, x10
    subs    x19, x19, x17
    sbc     x20, x20, x18
    adds    x15, x15, x17
    adc     x16, x16, x18
    extr    x29, x20, x19, #61
    umulh   x29, x29, x3
    mul     x21, x19, x2
    umulh   x22, x19, x2
    madd    x22, x20, x2, x22
    mul     x30, x29, x6
    subs    x21, x21, x29, lsl #1
    sbc     x22, x22, x30
    ldp     x17, x18, [x0, #16]
    ldp     x19, x20, [x0, #144]
    adds    x17, x17, #16
    adc     x18, x18, x11
    subs    x23, x17, x19
    sbc     x24, x18, x20
    adds    x17, x17, x19
    adc     x18, x18, x20
    adds    x25, x23, x21
    adc     x26, x24, x22
    stp     x25, x26, [sp, #96]
    subs    x25, x23, x21
    sbc     x26, x24, x22
    stp     x25, x26, [sp, #112]
    adds    x14, x17, x15
    adc     x12, x18, x16
    subs    x15, x17, x15
    sbc     x16, x18, x16
    ldp     x17, x18, [x0, #112]
    ldp     x19, x20, [x0, #240]
    adds    x21, x17, #4
    adc     x22, x18, x10
    subs    x21, x21, x19
    sbc     x22, x22, x20
    adds    x17, x17, x19
    adc     x18, x18, x20
    extr    x29, x22, x21, #61
    umulh   x29, x29, x3
    mul     x23, x21, x2
    umulh   x24, x21, x2
    madd    x24, x22, x2, x24
    mul     x30, x29, x6
    subs    x23, x23, x29, lsl #1
    sbc     x24, x24, x30
    ldp     x19, x20, [x0, #48]
    ldp     x21, x22, [x0, #176]
    adds    x25, x19, #16
    adc     x26, x20, x11
    subs    x27, x25, x21
    sbc     x28, x26, x22
    adds    x19, x19, x21
    adc     x20, x20, x22
    adds    x25, x27, x23
    adc     x26, x28, x24
    stp     x25, x26, [sp, #128]
    subs    x25, x27, x23
    sbc     x26, x28, x24
    stp     x25, x26, [sp, #144]
    adds    x21, x19, x17
    adc     x22, x20, x18
    adds    x19, x19, #16
    adc     x20, x20, x11
    subs    x19, x19, x17
    sbc     x20, x20, x18
    subs    x23, x14, x21
    sbc     x24, x12, x22
    adds    x14, x14, x21
    adc     x12, x12, x22
    subs    x14, x14, #16
    sbc     x12, x12, x11
    umulh   x29, x24, x1
    mul     x30, x29, x9
    subs    x23, x23, x29
    sbc     x24, x24, x30
    extr    x29, x24, x23, #60
    umulh   x29, x29, x3
    mul     x17, x23, x2
    umulh   x18, x23, x2
    madd    x18, x24, x2, x18
    mul     x30, x29, x9
    subs    x17, x17, x29
    sbc     x18, x18, x30
    umulh   x29, x16, x5
    mul     x21, x15, x4
    umulh   x22, x15, x4
    madd    x22, x16, x4, x22
    mul     x30, x29, x9
    subs    x21, x21, x29
    sbc     x22, x22, x30
    umulh   x29, x20, x5
    mul     x23, x19, x4
    umulh   x24, x19, x4
    madd    x24, x20, x4, x24
    mul     x30, x29, x9
    subs    x23, x23, x29
    sbc     x24, x24, x30
    extr    x29, x22, x21, #60
    umulh   x29, x29, x3
    mul     x25, x21, x2
    umulh   x26, x21, x2
    madd    x26, x22, x2, x26
    mul     x30, x29, x9
    subs    x25, x25, x29
    sbc     x26, x26, x30
    extr    x29, x24, x23, #60
    umulh   x29, x29, x3
    mul     x27, x23, x2
    umulh   x28, x23, x2
    madd    x28, x24, x2, x28
    mul     x30, x29, x9
    subs    x27, x27, x29
    sbc     x28, x28, x30
    adds    x15, x21, x27
    adc     x16, x22, x28
    adds    x19, x25, x23
    adc     x20, x26, x24
    ldp     x21, x22, [x0, #32]
    ldp     x23, x24, [x0, #160]
    adds    x25, x21, #4
    adc     x26, x22, x10
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x21, x21, x23
    adc     x22, x22, x24
    ldp     x23, x24, [x0, #96]
    ldp     x27, x28, [x0, #224]
    adds    x29, x23, #4
    adc     x30, x24, x10
    subs    x29, x29, x27
    sbc     x30, x30, x28
    adds    x23, x23, x27
    adc     x24, x24, x28
    adds    x27, x21, x23
    adc     x28, x22, x24
    stp     x27, x28, [sp, #192]
    lsl     x27, x10, #1
    adds    x21, x21, #8
    adc     x22, x22, x27
    subs    x21, x21, x23
    sbc     x22, x22, x24
    umulh   x27, x30, x3
    mul     x23, x29, x2
    umulh   x24, x29, x2
    madd    x24, x30, x2, x24
    mul     x28, x27, x11
    subs    x23, x23, x27, lsl #4
    sbc     x24, x24, x28
    adds    x23, x25, x23
    adc     x24, x26, x24
    umulh   x27, x24, x5
    mul     x28, x23, x4
    umulh   x23, x23, x4
    madd    x23, x24, x4, x23
    mul     x24, x27, x9
    subs    x27, x28, x27
    sbc     x28, x23, x24
    stp     x27, x28, [sp, #160]
    umulh   x27, x26, x3
    mul     x23, x25, x2
    umulh   x24, x25, x2
    madd    x24, x26, x2, x24
    mul     x28, x27, x11
    subs    x23, x23, x27, lsl #4
    sbc     x24, x24, x28
    adds    x23, x23, x29
    adc     x24, x24, x30
    umulh   x29, x24, x5
    mul     x27, x23, x4
    umulh   x28, x23, x4
    madd    x28, x24, x4, x28
    mul     x30, x29, x9
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [sp, #176]
    extr    x29, x22, x21, #62
    umulh   x29, x29, x3
    lsr     x30, x29, #62
    mul     x23, x21, x2
    umulh   x24, x21, x2
    madd    x24, x22, x2, x24
    madd    x30, x29, x10, x30
    subs    x23, x23, x29, lsl #2
    sbc     x24, x24, x30
    stp     x23, x24, [sp, #208]
    ldp     x21, x22, [x0, #64]
    ldp     x25, x26, [x0, #192]
    adds    x27, x21, #4
    adc     x28, x22, x10
    subs    x27, x27, x25
    sbc     x28, x28, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    extr    x29, x28, x27, #61
    umulh   x29, x29, x3
    mul     x25, x27, x2
    umulh   x26, x27, x2
    madd    x26, x28, x2, x26
    mul     x30, x29, x6
    subs    x25, x25, x29, lsl #1
    sbc     x26, x26, x30
    ldp     x27, x28, [x0, #0]
    ldp     x29, x30, [x0, #128]
    adds    x27, x27, #32
    adc     x28, x28, x7
    subs    x23, x27, x29
    sbc     x24, x28, x30
    adds    x27, x27, x29
    adc     x28, x28, x30
    adds    x29, x23, x25
    adc     x30, x24, x26
    subs    x25, x23, x25
    sbc     x26, x24, x26
    adds    x23, x27, x21
    adc     x24, x28, x22
    subs    x21, x27, x21
    sbc     x22, x28, x22
    ldp     x27, x28, [sp, #192]
    stp     x29, x30, [sp, #192]
    adds    x29, x23, x27
    adc     x30, x24, x28
    subs    x23, x23, x27
    sbc     x24, x24, x28
    subs    x27, x29, x14
    sbc     x28, x30, x12
    subs    x29, x29, #32
    sbc     x30, x30, x7
    adds    x29, x29, x14
    adc     x30, x30, x12
    umulh   x14, x30, x1
    mul     x12, x14, x9
    subs    x29, x29, x14
    sbc     x30, x30, x12
    stp     x29, x30, [x0], #256
    umulh   x14, x28, x1
    mul     x12, x14, x9
    subs    x27, x27, x14
    sbc     x28, x28, x12
    stp     x27, x28, [x0, #-240]
    adds    x27, x23, x17
    adc     x28, x24, x18
    subs    x23, x23, x17
    sbc     x24, x24, x18
    umulh   x14, x28, x1
    mul     x12, x14, x9
    subs    x27, x27, x14
    sbc     x28, x28, x12
    stp     x27, x28, [x0, #-224]
    umulh   x14, x24, x1
    mul     x12, x14, x9
    subs    x23, x23, x14
    sbc     x24, x24, x12
    stp     x23, x24, [x0, #-208]
    ldp     x17, x18, [sp, #208]
    adds    x23, x21, x17
    adc     x24, x22, x18
    subs    x21, x21, x17
    sbc     x22, x22, x18
    adds    x27, x23, x15
    adc     x28, x24, x16
    subs    x23, x23, x15
    sbc     x24, x24, x16
    adds    x29, x21, x19
    adc     x30, x22, x20
    subs    x21, x21, x19
    sbc     x22, x22, x20
    umulh   x14, x28, x1
    mul     x12, x14, x9
    subs    x27, x27, x14
    sbc     x28, x28, x12
    stp     x27, x28, [x0, #-192]
    umulh   x14, x24, x1
    mul     x12, x14, x9
    subs    x23, x23, x14
    sbc     x24, x24, x12
    stp     x23, x24, [x0, #-176]
    umulh   x14, x30, x1
    mul     x12, x14, x9
    subs    x29, x29, x14
    sbc     x30, x30, x12
    stp     x29, x30, [x0, #-160]
    umulh   x14, x22, x1
    mul     x12, x14, x9
    subs    x21, x21, x14
    sbc     x22, x22, x12
    stp     x21, x22, [x0, #-144]
    ldp     x17, x18, [sp, #96]
    ldp     x19, x20, [sp, #144]
    ldp     x21, x22, [sp, #128]
    ldp     x23, x24, [sp, #112]
    ldp     x27, x28, [x8, #80]
    ldp     x29, x30, [x8, #96]
    umulh   x14, x17, x30
    umulh   x12, x18, x29
    mul     x15, x18, x30
    umulh   x16, x18, x30
    add     x14, x14, x12
    adds    x15, x15, x14
    adc     x16, x16, xzr
    mul     x14, x17, x27
    umulh   x12, x17, x27
    madd    x12, x17, x28, x12
    madd    x12, x18, x27, x12
    madd    x16, x15, x9, x16
    subs    x17, x14, x15
    sbc     x18, x12, x16
    umulh   x14, x19, x30
    umulh   x12, x20, x29
    mul     x15, x20, x30
    umulh   x16, x20, x30
    add     x14, x14, x12
    adds    x15, x15, x14
    adc     x16, x16, xzr
    mul     x14, x19, x27
    umulh   x12, x19, x27
    madd    x12, x19, x28, x12
    madd    x12, x20, x27, x12
    madd    x16, x15, x9, x16
    subs    x19, x14, x15
    sbc     x20, x12, x16
    ldp     x27, x28, [x8, #112]
    ldp     x29, x30, [x8, #128]
    umulh   x14, x21, x30
    umulh   x12, x22, x29
    mul     x15, x22, x30
    umulh   x16, x22, x30
    add     x14, x14, x12
    adds    x15, x15, x14
    adc     x16, x16, xzr
    mul     x14, x21, x27
    umulh   x12, x21, x27
    madd    x12, x21, x28, x12
    madd    x12, x22, x27, x12
    madd    x16, x15, x9, x16
    subs    x21, x14, x15
    sbc     x22, x12, x16
    umulh   x14, x23, x30
    umulh   x12, x24, x29
    mul     x15, x24, x30
    umulh   x16, x24, x30
    add     x14, x14, x12
    adds    x15, x15, x14
    adc     x16, x16, xzr
    mul     x14, x23, x27
    umulh   x12, x23, x27
    madd    x12, x23, x28, x12
    madd    x12, x24, x27, x12
    madd    x16, x15, x9, x16
    subs    x23, x14, x15
    sbc     x24, x12, x16
    adds    x15, x17, x21
    adc     x16, x18, x22
    adds    x17, x17, #4
    adc     x18, x18, x10
    subs    x17, x17, x21
    sbc     x18, x18, x22
    extr    x29, x18, x17, #61
    umulh   x29, x29, x3
    mul     x27, x17, x2
    umulh   x28, x17, x2
    madd    x28, x18, x2, x28
    mul     x30, x29, x6
    subs    x27, x27, x29, lsl #1
    sbc     x28, x28, x30
    adds    x21, x23, x19
    adc     x22, x24, x20
    subs    x23, x23, x19
    sbc     x24, x24, x20
    extr    x29, x22, x21, #61
    umulh   x29, x29, x3
    mul     x19, x21, x2
    umulh   x20, x21, x2
    madd    x20, x22, x2, x20
    mul     x30, x29, x6
    subs    x19, x19, x29, lsl #1
    sbc     x20, x20, x30
    ldp     x17, x18, [sp, #192]
    ldp     x21, x22, [sp, #160]
    adds    x29, x17, x21
    adc     x30, x18, x22
    subs    x17, x17, x21
    sbc     x18, x18, x22
    adds    x21, x29, x15
    adc     x22, x30, x16
    subs    x29, x29, x15
    sbc     x30, x30, x16
    adds    x15, x17, x27
    adc     x16, x18, x28
    subs    x17, x17, x27
    sbc     x18, x18, x28
    umulh   x14, x22, x1
    mul     x12, x14, x9
    subs    x21, x21, x14
    sbc     x22, x22, x12
    stp     x21, x22, [x0, #-128]
    umulh   x14, x30, x1
    mul     x12, x14, x9
    subs    x29, x29, x14
    sbc     x30, x30, x12
    stp     x29, x30, [x0, #-112]
    umulh   x14, x16, x1
    mul     x12, x14, x9
    subs    x15, x15, x14
    sbc     x16, x16, x12
    stp     x15, x16, [x0, #-96]
    umulh   x14, x18, x1
    mul     x12, x14, x9
    subs    x17, x17, x14
    sbc     x18, x18, x12
    stp     x17, x18, [x0, #-80]
    ldp     x21, x22, [sp, #176]
    adds    x29, x25, x21
    adc     x30, x26, x22
    subs    x25, x25, x21
    sbc     x26, x26, x22
    adds    x21, x29, x23
    adc     x22, x30, x24
    subs    x29, x29, x23
    sbc     x30, x30, x24
    adds    x23, x25, x19
    adc     x24, x26, x20
    subs    x25, x25, x19
    sbc     x26, x26, x20
    umulh   x14, x22, x1
    mul     x12, x14, x9
    subs    x21, x21, x14
    sbc     x22, x22, x12
    stp     x21, x22, [x0, #-64]
    umulh   x14, x30, x1
    mul     x12, x14, x9
    subs    x29, x29, x14
    sbc     x30, x30, x12
    stp     x29, x30, [x0, #-48]
    umulh   x14, x24, x1
    mul     x12, x14, x9
    subs    x23, x23, x14
    sbc     x24, x24, x12
    stp     x23, x24, [x0, #-32]
    umulh   x14, x26, x1
    mul     x12, x14, x9
    subs    x25, x25, x14
    sbc     x26, x26, x12
    stp     x25, x26, [x0, #-16]
    subs    x13, x13, #1
    b.ne    L_r16_dif1_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #224
L_r16_dif1_ret:
    ret
