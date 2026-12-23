// Exact 31-GPR Scalar ARMv8.0-A t^4 Radix-16 DIT, m=1 Skip, and Pre-Scaled DIT Kernels
// 7x 4th-Power Special-Proth-2^84 primes: q_j = t_j^4 * 2^84 + 1 (W8=t<<21, W4=t^2<<42)
// Zero NEON/SIMD, 16-byte SP alignment, zero mid-function alignment NOPs.

.text
.p2align 4
.globl _r16_dit_asm
_r16_dit_asm:
    cbz     x1, L_r16_dit_ret
    cbz     x2, L_r16_dit_ret
    sub     sp, sp, #336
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
    lsr     x7,  x7,  #56
    str     x7,  [sp, #144]
    mov     x8,  x5
    mov     x9,  x6
    lsl     x10, x9, #2
    lsl     x13, x9, #1
    lsl     x12, x15, #3
    sub     x12, x12, #16
L_r16_dit_blk_outer:
    ldp     x0,  x15, [sp, #96]
    add     x1,  x0,  x15
    add     x2,  x1,  x15
    add     x3,  x2,  x15
    add     x4,  x3,  x15
    add     x5,  x4,  x15
    add     x6,  x5,  x15
    add     x7,  x6,  x15
    ldr     x11, [sp, #112]
    ldr     x14, [sp, #136]
L_r16_dit_k_inner:
    add     x29, x2, x12
    ldp     x21, x22, [x29, #16]
    ldp     x23, x24, [x14, #144]
    umulh   x17, x21, x24
    umulh   x18, x22, x23
    mul     x29, x22, x24
    umulh   x30, x22, x24
    adds    x29, x29, x17
    adc     x30, x30, xzr
    adds    x29, x29, x18
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #128]
    mul     x17, x21, x23
    umulh   x18, x21, x23
    madd    x18, x21, x24, x18
    madd    x18, x22, x23, x18
    madd    x30, x29, x9, x30
    subs    x17, x17, x29
    sbc     x18, x18, x30
    add     x29, x3, x12
    ldp     x21, x22, [x29, #16]
    ldp     x23, x24, [x14, #400]
    umulh   x19, x21, x24
    umulh   x20, x22, x23
    mul     x29, x22, x24
    umulh   x30, x22, x24
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #384]
    mul     x19, x21, x23
    umulh   x20, x21, x23
    madd    x20, x21, x24, x20
    madd    x20, x22, x23, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    ldp     x15, x16, [x8, #0]
    adds    x23, x17, #4
    adc     x24, x18, x10
    subs    x23, x23, x19
    sbc     x24, x24, x20
    adds    x17, x17, x19
    adc     x18, x18, x20
    extr    x25, x24, x23, #61
    umulh   x25, x25, x16
    mul     x19, x23, x15
    umulh   x20, x23, x15
    madd    x20, x24, x15, x20
    mul     x27, x25, x13
    subs    x19, x19, x25, lsl #1
    sbc     x20, x20, x27
    add     x29, x0, x12
    ldp     x23, x24, [x29, #16]
    ldp     x25, x26, [x14, #16]
    umulh   x21, x23, x26
    umulh   x22, x24, x25
    mul     x29, x24, x26
    umulh   x30, x24, x26
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x25, x26, [x14], #480
    mul     x21, x23, x25
    umulh   x22, x23, x25
    madd    x22, x23, x26, x22
    madd    x22, x24, x25, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    add     x29, x1, x12
    ldp     x25, x26, [x29, #16]
    ldp     x27, x28, [x14, #-208]
    umulh   x23, x25, x28
    umulh   x24, x26, x27
    mul     x29, x26, x28
    umulh   x30, x26, x28
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-224]
    mul     x23, x25, x27
    umulh   x24, x25, x27
    madd    x24, x25, x28, x24
    madd    x24, x26, x27, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    lsl     x29, x10, #1
    adds    x25, x21, #8
    adc     x26, x22, x29
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x21, x21, x23
    adc     x22, x22, x24
    adds    x27, x25, x19
    adc     x28, x26, x20
    stp     x27, x28, [sp, #160]
    subs    x27, x25, x19
    sbc     x28, x26, x20
    stp     x27, x28, [sp, #176]
    add     x29, x6, x12
    ldp     x23, x24, [x29, #16]
    ldp     x25, x26, [x14, #-272]
    umulh   x19, x23, x26
    umulh   x20, x24, x25
    mul     x29, x24, x26
    umulh   x30, x24, x26
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x25, x26, [x14, #-288]
    mul     x19, x23, x25
    umulh   x20, x23, x25
    madd    x20, x23, x26, x20
    madd    x20, x24, x25, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    add     x29, x7, x12
    ldp     x25, x26, [x29, #16]
    ldp     x27, x28, [x14, #-16]
    umulh   x23, x25, x28
    umulh   x24, x26, x27
    mul     x29, x26, x28
    umulh   x30, x26, x28
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-32]
    mul     x23, x25, x27
    umulh   x24, x25, x27
    madd    x24, x25, x28, x24
    madd    x24, x26, x27, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x25, x19, #4
    adc     x26, x20, x10
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x19, x19, x23
    adc     x20, x20, x24
    extr    x27, x26, x25, #61
    umulh   x27, x27, x16
    mul     x23, x25, x15
    umulh   x24, x25, x15
    madd    x24, x26, x15, x24
    mul     x29, x27, x13
    subs    x23, x23, x27, lsl #1
    sbc     x24, x24, x29
    stp     x23, x24, [sp, #192]
    add     x29, x4, x12
    ldp     x25, x26, [x29, #16]
    ldp     x27, x28, [x14, #-400]
    umulh   x23, x25, x28
    umulh   x24, x26, x27
    mul     x29, x26, x28
    umulh   x30, x26, x28
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-416]
    mul     x23, x25, x27
    umulh   x24, x25, x27
    madd    x24, x25, x28, x24
    madd    x24, x26, x27, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    add     x29, x5, x12
    ldp     x15, x16, [x29, #16]
    ldp     x27, x28, [x14, #-144]
    umulh   x25, x15, x28
    umulh   x26, x16, x27
    mul     x29, x16, x28
    umulh   x30, x16, x28
    adds    x29, x29, x25
    adc     x30, x30, xzr
    adds    x29, x29, x26
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-160]
    mul     x25, x15, x27
    umulh   x26, x15, x27
    madd    x26, x15, x28, x26
    madd    x26, x16, x27, x26
    madd    x30, x29, x9, x30
    subs    x25, x25, x29
    sbc     x26, x26, x30
    ldp     x27, x28, [sp, #192]
    lsl     x15, x10, #1
    adds    x29, x23, #8
    adc     x30, x24, x15
    subs    x29, x29, x25
    sbc     x30, x30, x26
    adds    x25, x23, x25
    adc     x26, x24, x26
    subs    x23, x29, x27
    sbc     x24, x30, x28
    stp     x23, x24, [sp, #192]
    adds    x23, x29, x27
    adc     x24, x30, x28
    stp     x23, x24, [sp, #208]
    ldp     x15, x16, [x8, #0]
    adds    x23, x21, x17
    adc     x24, x22, x18
    adds    x27, x25, x19
    adc     x28, x26, x20
    adds    x29, x23, x27
    adc     x30, x24, x28
    stp     x29, x30, [sp, #224]
    lsl     x29, x10, #1
    adds    x23, x23, #8
    adc     x24, x24, x29
    subs    x23, x23, x27
    sbc     x24, x24, x28
    extr    x29, x24, x23, #62
    umulh   x29, x29, x16
    lsr     x30, x29, #62
    mul     x27, x23, x15
    umulh   x28, x23, x15
    madd    x28, x24, x15, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    stp     x27, x28, [sp, #240]
    adds    x21, x21, #4
    adc     x22, x22, x10
    subs    x21, x21, x17
    sbc     x22, x22, x18
    adds    x25, x25, #4
    adc     x26, x26, x10
    subs    x25, x25, x19
    sbc     x26, x26, x20
    lsl     x23, x10, #2
    umulh   x29, x22, x16
    mul     x17, x21, x15
    umulh   x18, x21, x15
    madd    x18, x22, x15, x18
    mul     x30, x29, x23
    subs    x17, x17, x29, lsl #4
    sbc     x18, x18, x30
    umulh   x29, x26, x16
    mul     x19, x25, x15
    umulh   x20, x25, x15
    madd    x20, x26, x15, x20
    mul     x30, x29, x23
    subs    x19, x19, x29, lsl #4
    sbc     x20, x20, x30
    adds    x27, x21, x19
    adc     x28, x22, x20
    adds    x19, x17, x25
    adc     x20, x18, x26
    stp     x27, x28, [sp, #288]
    stp     x19, x20, [sp, #304]
    ldp     x21, x22, [x4]
    ldp     x23, x24, [x14, #-432]
    umulh   x17, x21, x24
    umulh   x18, x22, x23
    mul     x29, x22, x24
    umulh   x30, x22, x24
    adds    x29, x29, x17
    adc     x30, x30, xzr
    adds    x29, x29, x18
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #-448]
    mul     x17, x21, x23
    umulh   x18, x21, x23
    madd    x18, x21, x24, x18
    madd    x18, x22, x23, x18
    madd    x30, x29, x9, x30
    subs    x17, x17, x29
    sbc     x18, x18, x30
    ldp     x15, x16, [x5]
    ldp     x23, x24, [x14, #-176]
    umulh   x21, x15, x24
    umulh   x22, x16, x23
    mul     x29, x16, x24
    umulh   x30, x16, x24
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #-192]
    mul     x21, x15, x23
    umulh   x22, x15, x23
    madd    x22, x15, x24, x22
    madd    x22, x16, x23, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    adds    x23, x17, #4
    adc     x24, x18, x10
    subs    x23, x23, x21
    sbc     x24, x24, x22
    adds    x17, x17, x21
    adc     x18, x18, x22
    ldp     x15, x16, [x6]
    ldp     x25, x26, [x14, #-304]
    umulh   x21, x15, x26
    umulh   x22, x16, x25
    mul     x29, x16, x26
    umulh   x30, x16, x26
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x25, x26, [x14, #-320]
    mul     x21, x15, x25
    umulh   x22, x15, x25
    madd    x22, x15, x26, x22
    madd    x22, x16, x25, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    ldp     x15, x16, [x7]
    ldp     x27, x28, [x14, #-48]
    umulh   x25, x15, x28
    umulh   x26, x16, x27
    mul     x29, x16, x28
    umulh   x30, x16, x28
    adds    x29, x29, x25
    adc     x30, x30, xzr
    adds    x29, x29, x26
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-64]
    mul     x25, x15, x27
    umulh   x26, x15, x27
    madd    x26, x15, x28, x26
    madd    x26, x16, x27, x26
    madd    x30, x29, x9, x30
    subs    x25, x25, x29
    sbc     x26, x26, x30
    adds    x19, x21, #4
    adc     x20, x22, x10
    subs    x19, x19, x25
    sbc     x20, x20, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    adds    x25, x17, x21
    adc     x26, x18, x22
    stp     x25, x26, [sp, #256]
    adds    x17, x17, #4
    adc     x18, x18, x10
    subs    x17, x17, x21
    sbc     x18, x18, x22
    ldp     x15, x16, [x8, #0]
    extr    x29, x18, x17, #61
    umulh   x29, x29, x16
    mul     x25, x17, x15
    umulh   x26, x17, x15
    madd    x26, x18, x15, x26
    mul     x30, x29, x13
    subs    x25, x25, x29, lsl #1
    sbc     x26, x26, x30
    stp     x25, x26, [sp, #272]
    lsl     x25, x10, #2
    umulh   x29, x24, x16
    mul     x17, x23, x15
    umulh   x18, x23, x15
    madd    x18, x24, x15, x18
    mul     x30, x29, x25
    subs    x17, x17, x29, lsl #4
    sbc     x18, x18, x30
    umulh   x29, x20, x16
    mul     x21, x19, x15
    umulh   x22, x19, x15
    madd    x22, x20, x15, x22
    mul     x30, x29, x25
    subs    x21, x21, x29, lsl #4
    sbc     x22, x22, x30
    adds    x23, x23, x21
    adc     x24, x24, x22
    adds    x17, x17, x19
    adc     x18, x18, x20
    ldp     x15, x16, [x8, #192]
    ldp     x25, x26, [sp, #288]
    ldp     x27, x28, [sp, #304]
    umulh   x29, x24, x16
    mul     x21, x23, x15
    umulh   x22, x23, x15
    madd    x22, x24, x15, x22
    mul     x30, x29, x9
    subs    x21, x21, x29
    sbc     x22, x22, x30
    stp     x21, x22, [sp, #288]
    umulh   x29, x18, x16
    mul     x21, x17, x15
    umulh   x22, x17, x15
    madd    x22, x18, x15, x22
    mul     x30, x29, x9
    subs    x21, x21, x29
    sbc     x22, x22, x30
    stp     x21, x22, [sp, #304]
    umulh   x29, x26, x16
    mul     x17, x25, x15
    umulh   x18, x25, x15
    madd    x18, x26, x15, x18
    mul     x30, x29, x9
    subs    x17, x17, x29
    sbc     x18, x18, x30
    umulh   x29, x28, x16
    mul     x19, x27, x15
    umulh   x20, x27, x15
    madd    x20, x28, x15, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    ldp     x15, x16, [x2]
    ldp     x23, x24, [x14, #-368]
    umulh   x21, x15, x24
    umulh   x22, x16, x23
    mul     x29, x16, x24
    umulh   x30, x16, x24
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #-384]
    mul     x21, x15, x23
    umulh   x22, x15, x23
    madd    x22, x15, x24, x22
    madd    x22, x16, x23, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    ldp     x15, x16, [x3]
    ldp     x25, x26, [x14, #-112]
    umulh   x23, x15, x26
    umulh   x24, x16, x25
    mul     x29, x16, x26
    umulh   x30, x16, x26
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x25, x26, [x14, #-128]
    mul     x23, x15, x25
    umulh   x24, x15, x25
    madd    x24, x15, x26, x24
    madd    x24, x16, x25, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    ldp     x15, x16, [x8, #0]
    adds    x25, x21, #4
    adc     x26, x22, x10
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x21, x21, x23
    adc     x22, x22, x24
    extr    x27, x26, x25, #61
    umulh   x27, x27, x16
    mul     x23, x25, x15
    umulh   x24, x25, x15
    madd    x24, x26, x15, x24
    mul     x29, x27, x13
    subs    x23, x23, x27, lsl #1
    sbc     x24, x24, x29
    ldp     x15, x16, [x1]
    ldp     x27, x28, [x14, #-240]
    umulh   x25, x15, x28
    umulh   x26, x16, x27
    mul     x29, x16, x28
    umulh   x30, x16, x28
    adds    x29, x29, x25
    adc     x30, x30, xzr
    adds    x29, x29, x26
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-256]
    mul     x25, x15, x27
    umulh   x26, x15, x27
    madd    x26, x15, x28, x26
    madd    x26, x16, x27, x26
    madd    x30, x29, x9, x30
    subs    x25, x25, x29
    sbc     x26, x26, x30
    ldp     x27, x28, [x0]
    ldr     x29, [sp, #144]
    umulh   x30, x28, x29
    mul     x29, x30, x9
    subs    x27, x27, x30
    sbc     x28, x28, x29
    lsl     x29, x10, #2
    adds    x27, x27, #16
    adc     x28, x28, x29
    subs    x15, x27, x25
    sbc     x16, x28, x26
    adds    x27, x27, x25
    adc     x28, x28, x26
    adds    x25, x15, x23
    adc     x26, x16, x24
    subs    x23, x15, x23
    sbc     x24, x16, x24
    subs    x15, x27, x21
    sbc     x16, x28, x22
    adds    x27, x27, x21
    adc     x28, x28, x22
    ldp     x21, x22, [sp, #256]
    stp     x25, x26, [sp, #256]
    subs    x25, x27, x21
    sbc     x26, x28, x22
    adds    x27, x27, x21
    adc     x28, x28, x22
    ldp     x21, x22, [sp, #272]
    stp     x23, x24, [sp, #272]
    adds    x23, x15, x21
    adc     x24, x16, x22
    subs    x21, x15, x21
    sbc     x22, x16, x22
    ldp     x15, x16, [sp, #224]
    adds    x29, x27, x15
    adc     x30, x28, x16
    stp     x29, x30, [x0], #16
    subs    x27, x27, x15
    sbc     x28, x28, x16
    add     x30, x0, x12
    stp     x27, x28, [x30]
    ldp     x15, x16, [sp, #240]
    subs    x27, x25, x15
    sbc     x28, x26, x16
    adds    x25, x25, x15
    adc     x26, x26, x16
    stp     x27, x28, [x4], #16
    add     x30, x4, x12
    stp     x25, x26, [x30]
    subs    x15, x23, x17
    sbc     x16, x24, x18
    adds    x17, x23, x17
    adc     x18, x24, x18
    subs    x23, x21, x19
    sbc     x24, x22, x20
    adds    x21, x21, x19
    adc     x22, x22, x20
    stp     x15, x16, [x6], #16
    add     x30, x6, x12
    stp     x17, x18, [x30]
    stp     x23, x24, [x2], #16
    add     x30, x2, x12
    stp     x21, x22, [x30]
    ldp     x17, x18, [sp, #160]
    ldp     x19, x20, [sp, #176]
    ldp     x21, x22, [sp, #192]
    ldp     x23, x24, [sp, #208]
    ldp     x25, x26, [x8, #96]
    ldp     x27, x28, [x8, #80]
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
    ldp     x25, x26, [x8, #128]
    ldp     x27, x28, [x8, #112]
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
    ldp     x15, x16, [x8, #0]
    subs    x25, x19, x21
    sbc     x26, x20, x22
    stp     x25, x26, [sp, #160]
    adds    x19, x19, x21
    adc     x20, x20, x22
    extr    x27, x20, x19, #61
    umulh   x27, x27, x16
    mul     x25, x19, x15
    umulh   x26, x19, x15
    madd    x26, x20, x15, x26
    mul     x29, x27, x13
    subs    x25, x25, x27, lsl #1
    sbc     x26, x26, x29
    stp     x25, x26, [sp, #176]
    adds    x21, x17, x23
    adc     x22, x18, x24
    adds    x17, x17, #4
    adc     x18, x18, x10
    subs    x17, x17, x23
    sbc     x18, x18, x24
    extr    x25, x18, x17, #61
    umulh   x25, x25, x16
    mul     x19, x17, x15
    umulh   x20, x17, x15
    madd    x20, x18, x15, x20
    mul     x27, x25, x13
    subs    x19, x19, x25, lsl #1
    sbc     x20, x20, x27
    ldp     x15, x16, [sp, #256]
    ldp     x17, x18, [sp, #288]
    adds    x23, x15, x17
    adc     x24, x16, x18
    subs    x25, x15, x17
    sbc     x26, x16, x18
    subs    x15, x23, x21
    sbc     x16, x24, x22
    adds    x23, x23, x21
    adc     x24, x24, x22
    subs    x17, x25, x19
    sbc     x18, x26, x20
    adds    x25, x25, x19
    adc     x26, x26, x20
    stp     x15, x16, [x7], #16
    add     x30, x7, x12
    stp     x23, x24, [x30]
    stp     x17, x18, [x3], #16
    add     x30, x3, x12
    stp     x25, x26, [x30]
    ldp     x15, x16, [sp, #272]
    ldp     x17, x18, [sp, #304]
    adds    x19, x15, x17
    adc     x20, x16, x18
    subs    x21, x15, x17
    sbc     x22, x16, x18
    ldp     x15, x16, [sp, #160]
    subs    x23, x19, x15
    sbc     x24, x20, x16
    adds    x25, x19, x15
    adc     x26, x20, x16
    ldp     x15, x16, [sp, #176]
    subs    x19, x21, x15
    sbc     x20, x22, x16
    adds    x21, x21, x15
    adc     x22, x22, x16
    stp     x23, x24, [x5], #16
    add     x30, x5, x12
    stp     x25, x26, [x30]
    stp     x19, x20, [x1], #16
    add     x30, x1, x12
    stp     x21, x22, [x30]
    subs    x11, x11, #1
    b.ne    L_r16_dit_k_inner
    ldr     x15, [sp, #96]
    ldr     x16, [sp, #128]
    add     x15, x15, x16
    str     x15, [sp, #96]
    ldr     x16, [sp, #120]
    subs    x16, x16, #1
    str     x16, [sp, #120]
    b.ne    L_r16_dit_blk_outer
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #336
L_r16_dit_ret:
    ret

.globl _r16_dit_m1_skip_asm
_r16_dit_m1_skip_asm:
    cbz     x1, L_r16_m1_ret
    sub     sp, sp, #256
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    mov     x13, x1
    mov     x8,  x2
    mov     x9,  x3
    ldp     x2,  x3,  [x8, #0]
    ldp     x1,  x4,  [x8, #192]
    lsl     x7,  x9,  #1
    lsl     x10, x9,  #2
    lsl     x6,  x9,  #3
    lsl     x5,  x9,  #4
L_r16_m1_blk_loop:
    ldp     x17, x18, [x0, #160]
    ldp     x19, x20, [x0, #176]
    adds    x23, x17, #2
    adc     x24, x18, x7
    subs    x23, x23, x19
    sbc     x24, x24, x20
    adds    x17, x17, x19
    adc     x18, x18, x20
    extr    x25, x24, x23, #60
    umulh   x25, x25, x3
    mul     x19, x23, x2
    umulh   x20, x23, x2
    madd    x20, x24, x2, x20
    mul     x27, x25, x9
    subs    x19, x19, x25
    sbc     x20, x20, x27
    ldp     x21, x22, [x0, #128]
    ldp     x23, x24, [x0, #144]
    adds    x25, x21, #4
    adc     x26, x22, x10
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x21, x21, x23
    adc     x22, x22, x24
    adds    x27, x25, x19
    adc     x28, x26, x20
    stp     x27, x28, [sp, #96]
    subs    x27, x25, x19
    sbc     x28, x26, x20
    stp     x27, x28, [sp, #112]
    ldp     x19, x20, [x0, #224]
    ldp     x23, x24, [x0, #240]
    adds    x25, x19, #2
    adc     x26, x20, x7
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x19, x19, x23
    adc     x20, x20, x24
    extr    x29, x26, x25, #60
    umulh   x29, x29, x3
    mul     x27, x25, x2
    umulh   x28, x25, x2
    madd    x28, x26, x2, x28
    mul     x30, x29, x9
    subs    x27, x27, x29
    sbc     x28, x28, x30
    ldp     x23, x24, [x0, #192]
    ldp     x25, x26, [x0, #208]
    adds    x29, x23, #4
    adc     x30, x24, x10
    subs    x29, x29, x25
    sbc     x30, x30, x26
    adds    x25, x23, x25
    adc     x26, x24, x26
    subs    x23, x29, x27
    sbc     x24, x30, x28
    stp     x23, x24, [sp, #128]
    adds    x23, x29, x27
    adc     x24, x30, x28
    stp     x23, x24, [sp, #144]
    adds    x23, x21, x17
    adc     x24, x22, x18
    adds    x27, x25, x19
    adc     x28, x26, x20
    adds    x29, x23, x27
    adc     x30, x24, x28
    stp     x29, x30, [sp, #160]
    adds    x23, x23, #8
    adc     x24, x24, x6
    subs    x23, x23, x27
    sbc     x24, x24, x28
    extr    x29, x24, x23, #62
    umulh   x29, x29, x3
    lsr     x30, x29, #62
    mul     x27, x23, x2
    umulh   x28, x23, x2
    madd    x28, x24, x2, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    stp     x27, x28, [sp, #176]
    adds    x21, x21, #4
    adc     x22, x22, x10
    subs    x21, x21, x17
    sbc     x22, x22, x18
    adds    x25, x25, #4
    adc     x26, x26, x10
    subs    x25, x25, x19
    sbc     x26, x26, x20
    umulh   x29, x22, x3
    mul     x17, x21, x2
    umulh   x18, x21, x2
    madd    x18, x22, x2, x18
    mul     x30, x29, x5
    subs    x17, x17, x29, lsl #4
    sbc     x18, x18, x30
    umulh   x29, x26, x3
    mul     x19, x25, x2
    umulh   x20, x25, x2
    madd    x20, x26, x2, x20
    mul     x30, x29, x5
    subs    x19, x19, x29, lsl #4
    sbc     x20, x20, x30
    adds    x27, x21, x19
    adc     x28, x22, x20
    adds    x23, x17, x25
    adc     x24, x18, x26
    umulh   x29, x28, x4
    mul     x11, x27, x1
    umulh   x12, x27, x1
    madd    x12, x28, x1, x12
    mul     x30, x29, x9
    subs    x11, x11, x29
    sbc     x12, x12, x30
    umulh   x29, x24, x4
    mul     x14, x23, x1
    umulh   x15, x23, x1
    madd    x15, x24, x1, x15
    mul     x30, x29, x9
    subs    x14, x14, x29
    sbc     x15, x15, x30
    ldp     x17, x18, [x0, #64]
    ldp     x21, x22, [x0, #80]
    adds    x23, x17, #2
    adc     x24, x18, x7
    subs    x23, x23, x21
    sbc     x24, x24, x22
    adds    x17, x17, x21
    adc     x18, x18, x22
    ldp     x21, x22, [x0, #96]
    ldp     x25, x26, [x0, #112]
    adds    x19, x21, #2
    adc     x20, x22, x7
    subs    x19, x19, x25
    sbc     x20, x20, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    adds    x25, x17, x21
    adc     x26, x18, x22
    stp     x25, x26, [sp, #192]
    adds    x17, x17, #4
    adc     x18, x18, x10
    subs    x17, x17, x21
    sbc     x18, x18, x22
    extr    x29, x18, x17, #61
    umulh   x29, x29, x3
    mul     x25, x17, x2
    umulh   x26, x17, x2
    madd    x26, x18, x2, x26
    mul     x30, x29, x7
    subs    x25, x25, x29, lsl #1
    sbc     x26, x26, x30
    stp     x25, x26, [sp, #208]
    umulh   x29, x24, x3
    mul     x17, x23, x2
    umulh   x18, x23, x2
    madd    x18, x24, x2, x18
    mul     x30, x29, x5
    subs    x17, x17, x29, lsl #4
    sbc     x18, x18, x30
    umulh   x29, x20, x3
    mul     x21, x19, x2
    umulh   x22, x19, x2
    madd    x22, x20, x2, x22
    mul     x30, x29, x5
    subs    x21, x21, x29, lsl #4
    sbc     x22, x22, x30
    adds    x23, x23, x21
    adc     x24, x24, x22
    adds    x17, x17, x19
    adc     x18, x18, x20
    umulh   x29, x24, x4
    mul     x21, x23, x1
    umulh   x22, x23, x1
    madd    x22, x24, x1, x22
    mul     x30, x29, x9
    subs    x21, x21, x29
    sbc     x22, x22, x30
    stp     x21, x22, [sp, #224]
    umulh   x29, x18, x4
    mul     x21, x17, x1
    umulh   x22, x17, x1
    madd    x22, x18, x1, x22
    mul     x30, x29, x9
    subs    x21, x21, x29
    sbc     x22, x22, x30
    stp     x21, x22, [sp, #240]
    ldp     x21, x22, [x0, #32]
    ldp     x23, x24, [x0, #48]
    adds    x25, x21, #2
    adc     x26, x22, x7
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x21, x21, x23
    adc     x22, x22, x24
    extr    x27, x26, x25, #60
    umulh   x27, x27, x3
    mul     x23, x25, x2
    umulh   x24, x25, x2
    madd    x24, x26, x2, x24
    mul     x29, x27, x9
    subs    x23, x23, x27
    sbc     x24, x24, x29
    ldp     x25, x26, [x0, #16]
    ldp     x27, x28, [x0, #0]
    adds    x27, x27, #16
    adc     x28, x28, x5
    subs    x17, x27, x25
    sbc     x18, x28, x26
    adds    x27, x27, x25
    adc     x28, x28, x26
    adds    x25, x17, x23
    adc     x26, x18, x24
    subs    x23, x17, x23
    sbc     x24, x18, x24
    subs    x17, x27, x21
    sbc     x18, x28, x22
    adds    x27, x27, x21
    adc     x28, x28, x22
    ldp     x21, x22, [sp, #192]
    stp     x25, x26, [sp, #192]
    subs    x25, x27, x21
    sbc     x26, x28, x22
    adds    x27, x27, x21
    adc     x28, x28, x22
    ldp     x21, x22, [sp, #208]
    stp     x23, x24, [sp, #208]
    adds    x23, x17, x21
    adc     x24, x18, x22
    subs    x21, x17, x21
    sbc     x22, x18, x22
    ldp     x17, x18, [sp, #160]
    adds    x29, x27, x17
    adc     x30, x28, x18
    stp     x29, x30, [x0], #256
    subs    x27, x27, x17
    sbc     x28, x28, x18
    stp     x27, x28, [x0, #-128]
    ldp     x17, x18, [sp, #176]
    subs    x27, x25, x17
    sbc     x28, x26, x18
    adds    x25, x25, x17
    adc     x26, x26, x18
    stp     x27, x28, [x0, #-192]
    stp     x25, x26, [x0, #-64]
    subs    x17, x23, x11
    sbc     x18, x24, x12
    adds    x23, x23, x11
    adc     x24, x24, x12
    subs    x19, x21, x14
    sbc     x20, x22, x15
    adds    x21, x21, x14
    adc     x22, x22, x15
    stp     x17, x18, [x0, #-160]
    stp     x23, x24, [x0, #-32]
    stp     x19, x20, [x0, #-224]
    stp     x21, x22, [x0, #-96]
    ldp     x17, x18, [sp, #96]
    ldp     x19, x20, [sp, #112]
    ldp     x21, x22, [sp, #128]
    ldp     x23, x24, [sp, #144]
    ldp     x25, x26, [x8, #96]
    ldp     x27, x28, [x8, #80]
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
    ldp     x25, x26, [x8, #128]
    ldp     x27, x28, [x8, #112]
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
    subs    x11, x19, x21
    sbc     x12, x20, x22
    adds    x19, x19, x21
    adc     x20, x20, x22
    extr    x27, x20, x19, #61
    umulh   x27, x27, x3
    mul     x14, x19, x2
    umulh   x15, x19, x2
    madd    x15, x20, x2, x15
    mul     x29, x27, x7
    subs    x14, x14, x27, lsl #1
    sbc     x15, x15, x29
    adds    x21, x17, x23
    adc     x22, x18, x24
    adds    x17, x17, #4
    adc     x18, x18, x10
    subs    x17, x17, x23
    sbc     x18, x18, x24
    extr    x25, x18, x17, #61
    umulh   x25, x25, x3
    mul     x19, x17, x2
    umulh   x20, x17, x2
    madd    x20, x18, x2, x20
    mul     x27, x25, x7
    subs    x19, x19, x25, lsl #1
    sbc     x20, x20, x27
    ldp     x27, x28, [sp, #192]
    ldp     x17, x18, [sp, #224]
    adds    x23, x27, x17
    adc     x24, x28, x18
    subs    x25, x27, x17
    sbc     x26, x28, x18
    subs    x27, x23, x21
    sbc     x28, x24, x22
    adds    x23, x23, x21
    adc     x24, x24, x22
    subs    x17, x25, x19
    sbc     x18, x26, x20
    adds    x25, x25, x19
    adc     x26, x26, x20
    stp     x27, x28, [x0, #-144]
    stp     x23, x24, [x0, #-16]
    stp     x17, x18, [x0, #-208]
    stp     x25, x26, [x0, #-80]
    ldp     x27, x28, [sp, #208]
    ldp     x17, x18, [sp, #240]
    adds    x19, x27, x17
    adc     x20, x28, x18
    subs    x21, x27, x17
    sbc     x22, x28, x18
    subs    x23, x19, x11
    sbc     x24, x20, x12
    adds    x25, x19, x11
    adc     x26, x20, x12
    subs    x19, x21, x14
    sbc     x20, x22, x15
    adds    x21, x21, x14
    adc     x22, x22, x15
    stp     x23, x24, [x0, #-176]
    stp     x25, x26, [x0, #-48]
    stp     x19, x20, [x0, #-240]
    stp     x21, x22, [x0, #-112]
    subs    x13, x13, #1
    b.ne    L_r16_m1_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #256
L_r16_m1_ret:
    ret

.globl _r16_dit_scale_asm
_r16_dit_scale_asm:
    cbz     x1, L_r16_dits_ret
    cbz     x2, L_r16_dits_ret
    sub     sp, sp, #336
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
    lsr     x7,  x7,  #56
    str     x7,  [sp, #144]
    mov     x8,  x5
    mov     x9,  x6
    lsl     x10, x9, #2
    lsl     x13, x9, #1
    lsl     x12, x15, #3
    sub     x12, x12, #16
L_r16_dits_blk_outer:
    ldp     x0,  x15, [sp, #96]
    add     x1,  x0,  x15
    add     x2,  x1,  x15
    add     x3,  x2,  x15
    add     x4,  x3,  x15
    add     x5,  x4,  x15
    add     x6,  x5,  x15
    add     x7,  x6,  x15
    ldr     x11, [sp, #112]
    ldr     x14, [sp, #136]
L_r16_dits_k_inner:
    add     x29, x2, x12
    ldp     x21, x22, [x29, #16]
    ldp     x23, x24, [x14, #144]
    umulh   x17, x21, x24
    umulh   x18, x22, x23
    mul     x29, x22, x24
    umulh   x30, x22, x24
    adds    x29, x29, x17
    adc     x30, x30, xzr
    adds    x29, x29, x18
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #128]
    mul     x17, x21, x23
    umulh   x18, x21, x23
    madd    x18, x21, x24, x18
    madd    x18, x22, x23, x18
    madd    x30, x29, x9, x30
    subs    x17, x17, x29
    sbc     x18, x18, x30
    add     x29, x3, x12
    ldp     x21, x22, [x29, #16]
    ldp     x23, x24, [x14, #400]
    umulh   x19, x21, x24
    umulh   x20, x22, x23
    mul     x29, x22, x24
    umulh   x30, x22, x24
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #384]
    mul     x19, x21, x23
    umulh   x20, x21, x23
    madd    x20, x21, x24, x20
    madd    x20, x22, x23, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    ldp     x15, x16, [x8, #0]
    adds    x23, x17, #4
    adc     x24, x18, x10
    subs    x23, x23, x19
    sbc     x24, x24, x20
    adds    x17, x17, x19
    adc     x18, x18, x20
    extr    x25, x24, x23, #61
    umulh   x25, x25, x16
    mul     x19, x23, x15
    umulh   x20, x23, x15
    madd    x20, x24, x15, x20
    mul     x27, x25, x13
    subs    x19, x19, x25, lsl #1
    sbc     x20, x20, x27
    add     x29, x0, x12
    ldp     x23, x24, [x29, #16]
    ldp     x25, x26, [x14, #16]
    umulh   x21, x23, x26
    umulh   x22, x24, x25
    mul     x29, x24, x26
    umulh   x30, x24, x26
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x25, x26, [x14], #480
    mul     x21, x23, x25
    umulh   x22, x23, x25
    madd    x22, x23, x26, x22
    madd    x22, x24, x25, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    add     x29, x1, x12
    ldp     x25, x26, [x29, #16]
    ldp     x27, x28, [x14, #-208]
    umulh   x23, x25, x28
    umulh   x24, x26, x27
    mul     x29, x26, x28
    umulh   x30, x26, x28
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-224]
    mul     x23, x25, x27
    umulh   x24, x25, x27
    madd    x24, x25, x28, x24
    madd    x24, x26, x27, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    lsl     x29, x10, #1
    adds    x25, x21, #8
    adc     x26, x22, x29
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x21, x21, x23
    adc     x22, x22, x24
    adds    x27, x25, x19
    adc     x28, x26, x20
    stp     x27, x28, [sp, #160]
    subs    x27, x25, x19
    sbc     x28, x26, x20
    stp     x27, x28, [sp, #176]
    add     x29, x6, x12
    ldp     x23, x24, [x29, #16]
    ldp     x25, x26, [x14, #-272]
    umulh   x19, x23, x26
    umulh   x20, x24, x25
    mul     x29, x24, x26
    umulh   x30, x24, x26
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x25, x26, [x14, #-288]
    mul     x19, x23, x25
    umulh   x20, x23, x25
    madd    x20, x23, x26, x20
    madd    x20, x24, x25, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    add     x29, x7, x12
    ldp     x25, x26, [x29, #16]
    ldp     x27, x28, [x14, #-16]
    umulh   x23, x25, x28
    umulh   x24, x26, x27
    mul     x29, x26, x28
    umulh   x30, x26, x28
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-32]
    mul     x23, x25, x27
    umulh   x24, x25, x27
    madd    x24, x25, x28, x24
    madd    x24, x26, x27, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x25, x19, #4
    adc     x26, x20, x10
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x19, x19, x23
    adc     x20, x20, x24
    extr    x27, x26, x25, #61
    umulh   x27, x27, x16
    mul     x23, x25, x15
    umulh   x24, x25, x15
    madd    x24, x26, x15, x24
    mul     x29, x27, x13
    subs    x23, x23, x27, lsl #1
    sbc     x24, x24, x29
    stp     x23, x24, [sp, #192]
    add     x29, x4, x12
    ldp     x25, x26, [x29, #16]
    ldp     x27, x28, [x14, #-400]
    umulh   x23, x25, x28
    umulh   x24, x26, x27
    mul     x29, x26, x28
    umulh   x30, x26, x28
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-416]
    mul     x23, x25, x27
    umulh   x24, x25, x27
    madd    x24, x25, x28, x24
    madd    x24, x26, x27, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    add     x29, x5, x12
    ldp     x15, x16, [x29, #16]
    ldp     x27, x28, [x14, #-144]
    umulh   x25, x15, x28
    umulh   x26, x16, x27
    mul     x29, x16, x28
    umulh   x30, x16, x28
    adds    x29, x29, x25
    adc     x30, x30, xzr
    adds    x29, x29, x26
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-160]
    mul     x25, x15, x27
    umulh   x26, x15, x27
    madd    x26, x15, x28, x26
    madd    x26, x16, x27, x26
    madd    x30, x29, x9, x30
    subs    x25, x25, x29
    sbc     x26, x26, x30
    ldp     x27, x28, [sp, #192]
    lsl     x15, x10, #1
    adds    x29, x23, #8
    adc     x30, x24, x15
    subs    x29, x29, x25
    sbc     x30, x30, x26
    adds    x25, x23, x25
    adc     x26, x24, x26
    subs    x23, x29, x27
    sbc     x24, x30, x28
    stp     x23, x24, [sp, #192]
    adds    x23, x29, x27
    adc     x24, x30, x28
    stp     x23, x24, [sp, #208]
    ldp     x15, x16, [x8, #0]
    adds    x23, x21, x17
    adc     x24, x22, x18
    adds    x27, x25, x19
    adc     x28, x26, x20
    adds    x29, x23, x27
    adc     x30, x24, x28
    stp     x29, x30, [sp, #224]
    lsl     x29, x10, #1
    adds    x23, x23, #8
    adc     x24, x24, x29
    subs    x23, x23, x27
    sbc     x24, x24, x28
    extr    x29, x24, x23, #62
    umulh   x29, x29, x16
    lsr     x30, x29, #62
    mul     x27, x23, x15
    umulh   x28, x23, x15
    madd    x28, x24, x15, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    stp     x27, x28, [sp, #240]
    adds    x21, x21, #4
    adc     x22, x22, x10
    subs    x21, x21, x17
    sbc     x22, x22, x18
    adds    x25, x25, #4
    adc     x26, x26, x10
    subs    x25, x25, x19
    sbc     x26, x26, x20
    lsl     x23, x10, #2
    umulh   x29, x22, x16
    mul     x17, x21, x15
    umulh   x18, x21, x15
    madd    x18, x22, x15, x18
    mul     x30, x29, x23
    subs    x17, x17, x29, lsl #4
    sbc     x18, x18, x30
    umulh   x29, x26, x16
    mul     x19, x25, x15
    umulh   x20, x25, x15
    madd    x20, x26, x15, x20
    mul     x30, x29, x23
    subs    x19, x19, x29, lsl #4
    sbc     x20, x20, x30
    adds    x27, x21, x19
    adc     x28, x22, x20
    adds    x19, x17, x25
    adc     x20, x18, x26
    stp     x27, x28, [sp, #288]
    stp     x19, x20, [sp, #304]
    ldp     x21, x22, [x4]
    ldp     x23, x24, [x14, #-432]
    umulh   x17, x21, x24
    umulh   x18, x22, x23
    mul     x29, x22, x24
    umulh   x30, x22, x24
    adds    x29, x29, x17
    adc     x30, x30, xzr
    adds    x29, x29, x18
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #-448]
    mul     x17, x21, x23
    umulh   x18, x21, x23
    madd    x18, x21, x24, x18
    madd    x18, x22, x23, x18
    madd    x30, x29, x9, x30
    subs    x17, x17, x29
    sbc     x18, x18, x30
    ldp     x15, x16, [x5]
    ldp     x23, x24, [x14, #-176]
    umulh   x21, x15, x24
    umulh   x22, x16, x23
    mul     x29, x16, x24
    umulh   x30, x16, x24
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #-192]
    mul     x21, x15, x23
    umulh   x22, x15, x23
    madd    x22, x15, x24, x22
    madd    x22, x16, x23, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    adds    x23, x17, #4
    adc     x24, x18, x10
    subs    x23, x23, x21
    sbc     x24, x24, x22
    adds    x17, x17, x21
    adc     x18, x18, x22
    ldp     x15, x16, [x6]
    ldp     x25, x26, [x14, #-304]
    umulh   x21, x15, x26
    umulh   x22, x16, x25
    mul     x29, x16, x26
    umulh   x30, x16, x26
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x25, x26, [x14, #-320]
    mul     x21, x15, x25
    umulh   x22, x15, x25
    madd    x22, x15, x26, x22
    madd    x22, x16, x25, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    ldp     x15, x16, [x7]
    ldp     x27, x28, [x14, #-48]
    umulh   x25, x15, x28
    umulh   x26, x16, x27
    mul     x29, x16, x28
    umulh   x30, x16, x28
    adds    x29, x29, x25
    adc     x30, x30, xzr
    adds    x29, x29, x26
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-64]
    mul     x25, x15, x27
    umulh   x26, x15, x27
    madd    x26, x15, x28, x26
    madd    x26, x16, x27, x26
    madd    x30, x29, x9, x30
    subs    x25, x25, x29
    sbc     x26, x26, x30
    adds    x19, x21, #4
    adc     x20, x22, x10
    subs    x19, x19, x25
    sbc     x20, x20, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    adds    x25, x17, x21
    adc     x26, x18, x22
    stp     x25, x26, [sp, #256]
    adds    x17, x17, #4
    adc     x18, x18, x10
    subs    x17, x17, x21
    sbc     x18, x18, x22
    ldp     x15, x16, [x8, #0]
    extr    x29, x18, x17, #61
    umulh   x29, x29, x16
    mul     x25, x17, x15
    umulh   x26, x17, x15
    madd    x26, x18, x15, x26
    mul     x30, x29, x13
    subs    x25, x25, x29, lsl #1
    sbc     x26, x26, x30
    stp     x25, x26, [sp, #272]
    lsl     x25, x10, #2
    umulh   x29, x24, x16
    mul     x17, x23, x15
    umulh   x18, x23, x15
    madd    x18, x24, x15, x18
    mul     x30, x29, x25
    subs    x17, x17, x29, lsl #4
    sbc     x18, x18, x30
    umulh   x29, x20, x16
    mul     x21, x19, x15
    umulh   x22, x19, x15
    madd    x22, x20, x15, x22
    mul     x30, x29, x25
    subs    x21, x21, x29, lsl #4
    sbc     x22, x22, x30
    adds    x23, x23, x21
    adc     x24, x24, x22
    adds    x17, x17, x19
    adc     x18, x18, x20
    ldp     x15, x16, [x8, #192]
    ldp     x25, x26, [sp, #288]
    ldp     x27, x28, [sp, #304]
    umulh   x29, x24, x16
    mul     x21, x23, x15
    umulh   x22, x23, x15
    madd    x22, x24, x15, x22
    mul     x30, x29, x9
    subs    x21, x21, x29
    sbc     x22, x22, x30
    stp     x21, x22, [sp, #288]
    umulh   x29, x18, x16
    mul     x21, x17, x15
    umulh   x22, x17, x15
    madd    x22, x18, x15, x22
    mul     x30, x29, x9
    subs    x21, x21, x29
    sbc     x22, x22, x30
    stp     x21, x22, [sp, #304]
    umulh   x29, x26, x16
    mul     x17, x25, x15
    umulh   x18, x25, x15
    madd    x18, x26, x15, x18
    mul     x30, x29, x9
    subs    x17, x17, x29
    sbc     x18, x18, x30
    umulh   x29, x28, x16
    mul     x19, x27, x15
    umulh   x20, x27, x15
    madd    x20, x28, x15, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    ldp     x15, x16, [x2]
    ldp     x23, x24, [x14, #-368]
    umulh   x21, x15, x24
    umulh   x22, x16, x23
    mul     x29, x16, x24
    umulh   x30, x16, x24
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x23, x24, [x14, #-384]
    mul     x21, x15, x23
    umulh   x22, x15, x23
    madd    x22, x15, x24, x22
    madd    x22, x16, x23, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    ldp     x15, x16, [x3]
    ldp     x25, x26, [x14, #-112]
    umulh   x23, x15, x26
    umulh   x24, x16, x25
    mul     x29, x16, x26
    umulh   x30, x16, x26
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x25, x26, [x14, #-128]
    mul     x23, x15, x25
    umulh   x24, x15, x25
    madd    x24, x15, x26, x24
    madd    x24, x16, x25, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    ldp     x15, x16, [x8, #0]
    adds    x25, x21, #4
    adc     x26, x22, x10
    subs    x25, x25, x23
    sbc     x26, x26, x24
    adds    x21, x21, x23
    adc     x22, x22, x24
    extr    x27, x26, x25, #61
    umulh   x27, x27, x16
    mul     x23, x25, x15
    umulh   x24, x25, x15
    madd    x24, x26, x15, x24
    mul     x29, x27, x13
    subs    x23, x23, x27, lsl #1
    sbc     x24, x24, x29
    ldp     x15, x16, [x1]
    ldp     x27, x28, [x14, #-240]
    umulh   x25, x15, x28
    umulh   x26, x16, x27
    mul     x29, x16, x28
    umulh   x30, x16, x28
    adds    x29, x29, x25
    adc     x30, x30, xzr
    adds    x29, x29, x26
    adc     x30, x30, xzr
    ldp     x27, x28, [x14, #-256]
    mul     x25, x15, x27
    umulh   x26, x15, x27
    madd    x26, x15, x28, x26
    madd    x26, x16, x27, x26
    madd    x30, x29, x9, x30
    subs    x25, x25, x29
    sbc     x26, x26, x30
    stp     x23, x24, [sp, #320]
    ldp     x15, x16, [x0]
    ldp     x23, x24, [x8, #160]
    umulh   x27, x15, x24
    umulh   x28, x16, x23
    mul     x29, x16, x24
    umulh   x30, x16, x24
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x23, x24, [x8, #144]
    mul     x27, x15, x23
    umulh   x28, x15, x23
    madd    x28, x15, x24, x28
    madd    x28, x16, x23, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    ldp     x23, x24, [sp, #320]
    lsl     x29, x10, #2
    adds    x27, x27, #16
    adc     x28, x28, x29
    subs    x15, x27, x25
    sbc     x16, x28, x26
    adds    x27, x27, x25
    adc     x28, x28, x26
    adds    x25, x15, x23
    adc     x26, x16, x24
    subs    x23, x15, x23
    sbc     x24, x16, x24
    subs    x15, x27, x21
    sbc     x16, x28, x22
    adds    x27, x27, x21
    adc     x28, x28, x22
    ldp     x21, x22, [sp, #256]
    stp     x25, x26, [sp, #256]
    subs    x25, x27, x21
    sbc     x26, x28, x22
    adds    x27, x27, x21
    adc     x28, x28, x22
    ldp     x21, x22, [sp, #272]
    stp     x23, x24, [sp, #272]
    adds    x23, x15, x21
    adc     x24, x16, x22
    subs    x21, x15, x21
    sbc     x22, x16, x22
    ldp     x15, x16, [sp, #224]
    adds    x29, x27, x15
    adc     x30, x28, x16
    subs    x27, x27, x15
    sbc     x28, x28, x16
    ldr     x15, [sp, #144]
    umulh   x16, x30, x15
    subs    x29, x29, x16
    mul     x16, x16, x9
    sbc     x30, x30, x16
    umulh   x16, x28, x15
    subs    x27, x27, x16
    mul     x16, x16, x9
    sbc     x28, x28, x16
    stp     x29, x30, [x0], #16
    add     x30, x0, x12
    stp     x27, x28, [x30]
    ldp     x15, x16, [sp, #240]
    subs    x27, x25, x15
    sbc     x28, x26, x16
    adds    x25, x25, x15
    adc     x26, x26, x16
    stp     x27, x28, [x4], #16
    add     x30, x4, x12
    stp     x25, x26, [x30]
    subs    x15, x23, x17
    sbc     x16, x24, x18
    adds    x17, x23, x17
    adc     x18, x24, x18
    subs    x23, x21, x19
    sbc     x24, x22, x20
    adds    x21, x21, x19
    adc     x22, x22, x20
    stp     x15, x16, [x6], #16
    add     x30, x6, x12
    stp     x17, x18, [x30]
    stp     x23, x24, [x2], #16
    add     x30, x2, x12
    stp     x21, x22, [x30]
    ldp     x17, x18, [sp, #160]
    ldp     x19, x20, [sp, #176]
    ldp     x21, x22, [sp, #192]
    ldp     x23, x24, [sp, #208]
    ldp     x25, x26, [x8, #96]
    ldp     x27, x28, [x8, #80]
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
    ldp     x25, x26, [x8, #128]
    ldp     x27, x28, [x8, #112]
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
    ldp     x15, x16, [x8, #0]
    subs    x25, x19, x21
    sbc     x26, x20, x22
    stp     x25, x26, [sp, #160]
    adds    x19, x19, x21
    adc     x20, x20, x22
    extr    x27, x20, x19, #61
    umulh   x27, x27, x16
    mul     x25, x19, x15
    umulh   x26, x19, x15
    madd    x26, x20, x15, x26
    mul     x29, x27, x13
    subs    x25, x25, x27, lsl #1
    sbc     x26, x26, x29
    stp     x25, x26, [sp, #176]
    adds    x21, x17, x23
    adc     x22, x18, x24
    adds    x17, x17, #4
    adc     x18, x18, x10
    subs    x17, x17, x23
    sbc     x18, x18, x24
    extr    x25, x18, x17, #61
    umulh   x25, x25, x16
    mul     x19, x17, x15
    umulh   x20, x17, x15
    madd    x20, x18, x15, x20
    mul     x27, x25, x13
    subs    x19, x19, x25, lsl #1
    sbc     x20, x20, x27
    ldp     x15, x16, [sp, #256]
    ldp     x17, x18, [sp, #288]
    adds    x23, x15, x17
    adc     x24, x16, x18
    subs    x25, x15, x17
    sbc     x26, x16, x18
    subs    x15, x23, x21
    sbc     x16, x24, x22
    adds    x23, x23, x21
    adc     x24, x24, x22
    subs    x17, x25, x19
    sbc     x18, x26, x20
    adds    x25, x25, x19
    adc     x26, x26, x20
    stp     x15, x16, [x7], #16
    add     x30, x7, x12
    stp     x23, x24, [x30]
    stp     x17, x18, [x3], #16
    add     x30, x3, x12
    stp     x25, x26, [x30]
    ldp     x15, x16, [sp, #272]
    ldp     x17, x18, [sp, #304]
    adds    x19, x15, x17
    adc     x20, x16, x18
    subs    x21, x15, x17
    sbc     x22, x16, x18
    ldp     x15, x16, [sp, #160]
    subs    x23, x19, x15
    sbc     x24, x20, x16
    adds    x25, x19, x15
    adc     x26, x20, x16
    ldp     x15, x16, [sp, #176]
    subs    x19, x21, x15
    sbc     x20, x22, x16
    adds    x21, x21, x15
    adc     x22, x22, x16
    stp     x23, x24, [x5], #16
    add     x30, x5, x12
    stp     x25, x26, [x30]
    stp     x19, x20, [x1], #16
    add     x30, x1, x12
    stp     x21, x22, [x30]
    subs    x11, x11, #1
    b.ne    L_r16_dits_k_inner
    ldr     x15, [sp, #96]
    ldr     x16, [sp, #128]
    add     x15, x15, x16
    str     x15, [sp, #96]
    ldr     x16, [sp, #120]
    subs    x16, x16, #1
    str     x16, [sp, #120]
    b.ne    L_r16_dits_blk_outer
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #336
L_r16_dits_ret:
    ret

