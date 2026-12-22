// Exact 31-GPR Scalar ARMv8.0-A 4th-Power Special-Proth (q = t^4 * 2^84 + 1)
// k-inner Radix-8 DIF kernels (FREE [xi],#16 post-inc, 7-insn mul_W8, 8/9-insn mul_W4, 5-insn red5).
// Zero NEON/SIMD, 16-byte SP alignment, zero mid-function alignment NOPs.

.text
.p2align 4

.globl _r8_dif_asm
_r8_dif_asm:
    cbz     x1, L_dif_ret
    cbz     x2, L_dif_ret
    sub     sp, sp, #176
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    stp     x3,  x0,  [sp, #128]
    lsl     x15, x1, #4
    stp     x15, x2,  [sp, #144]
    stp     x1,  x4,  [sp, #160]
    mov     x8,  x5
    mov     x9,  x6
    lsl     x11, x9, #1
    lsl     x10, x9, #2
L_dif_blk_loop:
    ldp     x0,  x15, [sp, #136]
    add     x1,  x0,  x15
    add     x2,  x1,  x15
    add     x3,  x2,  x15
    add     x4,  x3,  x15
    add     x5,  x4,  x15
    add     x6,  x5,  x15
    add     x7,  x6,  x15
    ldp     x13, x14, [sp, #160]
L_dif_k_loop:
    ldp     x15, x16, [x1]
    ldp     x21, x22, [x5]
    adds    x19, x15, #4
    adc     x20, x16, x10
    subs    x19, x19, x21
    sbc     x20, x20, x22
    adds    x15, x15, x21
    adc     x16, x16, x22
    ldp     x21, x22, [x3]
    ldp     x25, x26, [x7]
    adds    x23, x21, #4
    adc     x24, x22, x10
    subs    x23, x23, x25
    sbc     x24, x24, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    ldp     x17, x18, [x8, #0]
    extr    x29, x20, x19, #61
    umulh   x29, x29, x18
    mul     x25, x19, x17
    umulh   x26, x19, x17
    madd    x26, x20, x17, x26
    mul     x30, x29, x11
    subs    x25, x25, x29, lsl #1
    sbc     x26, x26, x30
    extr    x29, x24, x23, #61
    umulh   x29, x29, x18
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x24, x17, x28
    mul     x30, x29, x11
    subs    x27, x27, x29, lsl #1
    sbc     x28, x28, x30
    adds    x19, x19, x27
    adc     x20, x20, x28
    adds    x23, x23, x25
    adc     x24, x24, x26
    lsl     x12, x9, #3
    adds    x25, x15, #8
    adc     x26, x16, x12
    subs    x25, x25, x21
    sbc     x26, x26, x22
    adds    x15, x15, x21
    adc     x16, x16, x22
    extr    x29, x26, x25, #62
    umulh   x29, x29, x18
    lsr     x30, x29, #62
    mul     x27, x25, x17
    umulh   x28, x25, x17
    madd    x28, x26, x17, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    ldp     x21, x22, [x2]
    ldp     x29, x30, [x6]
    adds    x25, x21, #4
    adc     x26, x22, x10
    subs    x25, x25, x29
    sbc     x26, x26, x30
    adds    x21, x21, x29
    adc     x22, x22, x30
    extr    x12, x26, x25, #61
    umulh   x12, x12, x18
    mul     x29, x25, x17
    umulh   x30, x25, x17
    madd    x30, x26, x17, x30
    mul     x25, x12, x11
    subs    x29, x29, x12, lsl #1
    sbc     x30, x30, x25
    ldp     x17, x18, [x8, #16]
    umulh   x12, x20, x18
    mul     x25, x19, x17
    umulh   x26, x19, x17
    madd    x26, x20, x17, x26
    mul     x19, x12, x9
    subs    x25, x25, x12
    sbc     x26, x26, x19
    stp     x25, x26, [sp, #96]
    umulh   x12, x24, x18
    mul     x25, x23, x17
    umulh   x26, x23, x17
    madd    x26, x24, x17, x26
    mul     x23, x12, x9
    subs    x25, x25, x12
    sbc     x26, x26, x23
    stp     x25, x26, [sp, #112]
    ldp     x23, x24, [x0]
    ldp     x25, x26, [x4]
    lsl     x12, x9, #4
    adds    x19, x23, #16
    adc     x20, x24, x12
    adds    x23, x19, x25
    adc     x24, x20, x26
    subs    x25, x19, x25
    sbc     x26, x20, x26
    adds    x19, x23, x21
    adc     x20, x24, x22
    subs    x21, x23, x21
    sbc     x22, x24, x22
    subs    x23, x19, x15
    sbc     x24, x20, x16
    adds    x19, x19, x15
    adc     x20, x20, x16
    ldr     x17, [x8, #32]
    lsr     x15, x20, #56
    umulh   x15, x15, x17
    mul     x16, x15, x9
    subs    x19, x19, x15
    sbc     x20, x20, x16
    stp     x19, x20, [x0], #16
    ldp     x17, x18, [x14, #112]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x19, x24, x18
    umulh   x20, x24, x18
    adds    x19, x19, x15
    adc     x20, x20, xzr
    adds    x19, x19, x16
    adc     x20, x20, xzr
    ldp     x17, x18, [x14, #96]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x20, x19, x9, x20
    subs    x15, x15, x19
    sbc     x16, x16, x20
    stp     x15, x16, [x1], #16
    adds    x23, x21, x27
    adc     x24, x22, x28
    ldp     x17, x18, [x14, #48]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x19, x24, x18
    umulh   x20, x24, x18
    adds    x19, x19, x15
    adc     x20, x20, xzr
    adds    x19, x19, x16
    adc     x20, x20, xzr
    ldp     x17, x18, [x14, #32]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x20, x19, x9, x20
    subs    x15, x15, x19
    sbc     x16, x16, x20
    stp     x15, x16, [x2], #16
    subs    x23, x21, x27
    sbc     x24, x22, x28
    ldp     x17, x18, [x14, #176]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x19, x24, x18
    umulh   x20, x24, x18
    adds    x19, x19, x15
    adc     x20, x20, xzr
    adds    x19, x19, x16
    adc     x20, x20, xzr
    ldp     x17, x18, [x14, #160]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x20, x19, x9, x20
    subs    x15, x15, x19
    sbc     x16, x16, x20
    stp     x15, x16, [x3], #16
    ldp     x15, x16, [sp, #96]
    ldp     x19, x20, [sp, #112]
    adds    x21, x25, x29
    adc     x22, x26, x30
    subs    x25, x25, x29
    sbc     x26, x26, x30
    adds    x23, x21, x15
    adc     x24, x22, x16
    ldp     x17, x18, [x14, #16]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14], #224
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x4], #16
    subs    x23, x21, x15
    sbc     x24, x22, x16
    ldp     x17, x18, [x14, #-80]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-96]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x5], #16
    adds    x23, x25, x19
    adc     x24, x26, x20
    ldp     x17, x18, [x14, #-144]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-160]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x6], #16
    subs    x23, x25, x19
    sbc     x24, x26, x20
    ldp     x17, x18, [x14, #-16]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-32]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x7], #16
    subs    x13, x13, #1
    b.ne    L_dif_k_loop
    ldp     x15, x16, [sp, #128]
    add     x16, x16, x15
    str     x16, [sp, #136]
    ldr     x16, [sp, #152]
    subs    x16, x16, #1
    str     x16, [sp, #152]
    b.ne    L_dif_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #176
L_dif_ret:
    ret

.globl _r8_dif_scale_asm
_r8_dif_scale_asm:
    cbz     x1, L_difs_ret
    cbz     x2, L_difs_ret
    sub     sp, sp, #176
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    stp     x3,  x0,  [sp, #128]
    lsl     x15, x1, #4
    stp     x15, x2,  [sp, #144]
    stp     x1,  x4,  [sp, #160]
    mov     x8,  x5
    mov     x9,  x6
    lsl     x11, x9, #1
    lsl     x10, x9, #2
L_difs_blk_loop:
    ldp     x0,  x15, [sp, #136]
    add     x1,  x0,  x15
    add     x2,  x1,  x15
    add     x3,  x2,  x15
    add     x4,  x3,  x15
    add     x5,  x4,  x15
    add     x6,  x5,  x15
    add     x7,  x6,  x15
    ldp     x13, x14, [sp, #160]
L_difs_k_loop:
    ldp     x15, x16, [x1]
    ldp     x21, x22, [x5]
    adds    x19, x15, #4
    adc     x20, x16, x10
    subs    x19, x19, x21
    sbc     x20, x20, x22
    adds    x15, x15, x21
    adc     x16, x16, x22
    ldp     x21, x22, [x3]
    ldp     x25, x26, [x7]
    adds    x23, x21, #4
    adc     x24, x22, x10
    subs    x23, x23, x25
    sbc     x24, x24, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    ldp     x17, x18, [x8, #0]
    extr    x29, x20, x19, #61
    umulh   x29, x29, x18
    mul     x25, x19, x17
    umulh   x26, x19, x17
    madd    x26, x20, x17, x26
    mul     x30, x29, x11
    subs    x25, x25, x29, lsl #1
    sbc     x26, x26, x30
    extr    x29, x24, x23, #61
    umulh   x29, x29, x18
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x24, x17, x28
    mul     x30, x29, x11
    subs    x27, x27, x29, lsl #1
    sbc     x28, x28, x30
    adds    x19, x19, x27
    adc     x20, x20, x28
    adds    x23, x23, x25
    adc     x24, x24, x26
    lsl     x12, x9, #3
    adds    x25, x15, #8
    adc     x26, x16, x12
    subs    x25, x25, x21
    sbc     x26, x26, x22
    adds    x15, x15, x21
    adc     x16, x16, x22
    extr    x29, x26, x25, #62
    umulh   x29, x29, x18
    lsr     x30, x29, #62
    mul     x27, x25, x17
    umulh   x28, x25, x17
    madd    x28, x26, x17, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    ldp     x21, x22, [x2]
    ldp     x29, x30, [x6]
    adds    x25, x21, #4
    adc     x26, x22, x10
    subs    x25, x25, x29
    sbc     x26, x26, x30
    adds    x21, x21, x29
    adc     x22, x22, x30
    extr    x12, x26, x25, #61
    umulh   x12, x12, x18
    mul     x29, x25, x17
    umulh   x30, x25, x17
    madd    x30, x26, x17, x30
    mul     x25, x12, x11
    subs    x29, x29, x12, lsl #1
    sbc     x30, x30, x25
    ldp     x17, x18, [x8, #16]
    umulh   x12, x20, x18
    mul     x25, x19, x17
    umulh   x26, x19, x17
    madd    x26, x20, x17, x26
    mul     x19, x12, x9
    subs    x25, x25, x12
    sbc     x26, x26, x19
    stp     x25, x26, [sp, #96]
    umulh   x12, x24, x18
    mul     x25, x23, x17
    umulh   x26, x23, x17
    madd    x26, x24, x17, x26
    mul     x23, x12, x9
    subs    x25, x25, x12
    sbc     x26, x26, x23
    stp     x25, x26, [sp, #112]
    ldp     x23, x24, [x0]
    ldp     x25, x26, [x4]
    lsl     x12, x9, #4
    adds    x19, x23, #16
    adc     x20, x24, x12
    adds    x23, x19, x25
    adc     x24, x20, x26
    subs    x25, x19, x25
    sbc     x26, x20, x26
    adds    x19, x23, x21
    adc     x20, x24, x22
    subs    x21, x23, x21
    sbc     x22, x24, x22
    subs    x23, x19, x15
    sbc     x24, x20, x16
    adds    x19, x19, x15
    adc     x20, x20, x16
    ldp     x17, x18, [x8, #64]
    umulh   x15, x19, x18
    umulh   x16, x20, x17
    mul     x12, x20, x18
    umulh   x11, x20, x18
    adds    x12, x12, x15
    adc     x11, x11, xzr
    adds    x12, x12, x16
    adc     x11, x11, xzr
    ldp     x17, x18, [x8, #48]
    mul     x15, x19, x17
    umulh   x16, x19, x17
    madd    x16, x19, x18, x16
    madd    x16, x20, x17, x16
    madd    x11, x12, x9, x11
    subs    x15, x15, x12
    sbc     x16, x16, x11
    lsl     x11, x9, #1
    stp     x15, x16, [x0], #16
    ldp     x17, x18, [x14, #112]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x19, x24, x18
    umulh   x20, x24, x18
    adds    x19, x19, x15
    adc     x20, x20, xzr
    adds    x19, x19, x16
    adc     x20, x20, xzr
    ldp     x17, x18, [x14, #96]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x20, x19, x9, x20
    subs    x15, x15, x19
    sbc     x16, x16, x20
    stp     x15, x16, [x1], #16
    adds    x23, x21, x27
    adc     x24, x22, x28
    ldp     x17, x18, [x14, #48]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x19, x24, x18
    umulh   x20, x24, x18
    adds    x19, x19, x15
    adc     x20, x20, xzr
    adds    x19, x19, x16
    adc     x20, x20, xzr
    ldp     x17, x18, [x14, #32]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x20, x19, x9, x20
    subs    x15, x15, x19
    sbc     x16, x16, x20
    stp     x15, x16, [x2], #16
    subs    x23, x21, x27
    sbc     x24, x22, x28
    ldp     x17, x18, [x14, #176]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x19, x24, x18
    umulh   x20, x24, x18
    adds    x19, x19, x15
    adc     x20, x20, xzr
    adds    x19, x19, x16
    adc     x20, x20, xzr
    ldp     x17, x18, [x14, #160]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x20, x19, x9, x20
    subs    x15, x15, x19
    sbc     x16, x16, x20
    stp     x15, x16, [x3], #16
    ldp     x15, x16, [sp, #96]
    ldp     x19, x20, [sp, #112]
    adds    x21, x25, x29
    adc     x22, x26, x30
    subs    x25, x25, x29
    sbc     x26, x26, x30
    adds    x23, x21, x15
    adc     x24, x22, x16
    ldp     x17, x18, [x14, #16]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14], #224
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x4], #16
    subs    x23, x21, x15
    sbc     x24, x22, x16
    ldp     x17, x18, [x14, #-80]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-96]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x5], #16
    adds    x23, x25, x19
    adc     x24, x26, x20
    ldp     x17, x18, [x14, #-144]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-160]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x6], #16
    subs    x23, x25, x19
    sbc     x24, x26, x20
    ldp     x17, x18, [x14, #-16]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-32]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x7], #16
    subs    x13, x13, #1
    b.ne    L_difs_k_loop
    ldp     x15, x16, [sp, #128]
    add     x16, x16, x15
    str     x16, [sp, #136]
    ldr     x16, [sp, #152]
    subs    x16, x16, #1
    str     x16, [sp, #152]
    b.ne    L_difs_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #176
L_difs_ret:
    ret

.globl _r8_dif_s8_1_twid_asm
_r8_dif_s8_1_twid_asm:
    cbz     x1, L_dif1t_ret
    sub     sp, sp, #128
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    mov     x13, x1
    mov     x14, x2
    mov     x15, x3
    mov     x9,  x4
    ldp     x1,  x2,  [x15, #0]
    ldp     x3,  x4,  [x15, #16]
    ldr     x5,  [x15, #32]
    lsr     x5,  x5,  #56
    lsl     x11, x9,  #1
    lsl     x10, x9,  #2
    lsl     x12, x9,  #3
    add     x6,  x10, x12
    lsl     x7,  x9,  #4
    add     x8,  x7,  x11
L_dif1t_blk_loop:
    ldp     x15, x16, [x0, #16]
    ldp     x21, x22, [x0, #80]
    adds    x19, x15, #4
    adc     x20, x16, x10
    subs    x19, x19, x21
    sbc     x20, x20, x22
    adds    x15, x15, x21
    adc     x16, x16, x22
    ldp     x21, x22, [x0, #48]
    ldp     x25, x26, [x0, #112]
    adds    x23, x21, #4
    adc     x24, x22, x10
    subs    x23, x23, x25
    sbc     x24, x24, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    extr    x29, x20, x19, #61
    umulh   x29, x29, x2
    mul     x25, x19, x1
    umulh   x26, x19, x1
    madd    x26, x20, x1, x26
    mul     x30, x29, x11
    subs    x25, x25, x29, lsl #1
    sbc     x26, x26, x30
    extr    x29, x24, x23, #61
    umulh   x29, x29, x2
    mul     x27, x23, x1
    umulh   x28, x23, x1
    madd    x28, x24, x1, x28
    mul     x30, x29, x11
    subs    x27, x27, x29, lsl #1
    sbc     x28, x28, x30
    adds    x19, x19, x27
    adc     x20, x20, x28
    adds    x23, x23, x25
    adc     x24, x24, x26
    umulh   x29, x20, x4
    mul     x25, x19, x3
    umulh   x26, x19, x3
    madd    x26, x20, x3, x26
    mul     x30, x29, x9
    subs    x25, x25, x29
    sbc     x26, x26, x30
    stp     x25, x26, [sp, #96]
    umulh   x29, x24, x4
    mul     x25, x23, x3
    umulh   x26, x23, x3
    madd    x26, x24, x3, x26
    mul     x30, x29, x9
    subs    x25, x25, x29
    sbc     x26, x26, x30
    stp     x25, x26, [sp, #112]
    adds    x23, x15, #8
    adc     x24, x16, x12
    subs    x23, x23, x21
    sbc     x24, x24, x22
    adds    x15, x15, x21
    adc     x16, x16, x22
    extr    x29, x24, x23, #62
    umulh   x29, x29, x2
    lsr     x30, x29, #62
    mul     x27, x23, x1
    umulh   x28, x23, x1
    madd    x28, x24, x1, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    ldp     x21, x22, [x0, #32]
    ldp     x25, x26, [x0, #96]
    adds    x23, x21, #4
    adc     x24, x22, x10
    subs    x23, x23, x25
    sbc     x24, x24, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    extr    x25, x24, x23, #61
    umulh   x25, x25, x2
    mul     x29, x23, x1
    umulh   x30, x23, x1
    madd    x30, x24, x1, x30
    mul     x26, x25, x11
    subs    x29, x29, x25, lsl #1
    sbc     x30, x30, x26
    ldp     x23, x24, [x0, #0]
    ldp     x25, x26, [x0, #64]
    adds    x19, x23, #16
    adc     x20, x24, x7
    adds    x23, x19, x25
    adc     x24, x20, x26
    subs    x25, x19, x25
    sbc     x26, x20, x26
    adds    x19, x23, x21
    adc     x20, x24, x22
    subs    x21, x23, x21
    sbc     x22, x24, x22
    subs    x23, x19, x15
    sbc     x24, x20, x16
    adds    x19, x19, x15
    adc     x20, x20, x16
    umulh   x17, x20, x5
    mul     x18, x17, x9
    subs    x19, x19, x17
    sbc     x20, x20, x18
    stp     x19, x20, [x0, #0]
    ldp     x17, x18, [x14, #112]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x19, x24, x18
    umulh   x20, x24, x18
    adds    x19, x19, x15
    adc     x20, x20, xzr
    adds    x19, x19, x16
    adc     x20, x20, xzr
    ldp     x17, x18, [x14, #96]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x20, x19, x9, x20
    subs    x15, x15, x19
    sbc     x16, x16, x20
    stp     x15, x16, [x0, #16]
    adds    x23, x21, x27
    adc     x24, x22, x28
    ldp     x17, x18, [x14, #48]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x19, x24, x18
    umulh   x20, x24, x18
    adds    x19, x19, x15
    adc     x20, x20, xzr
    adds    x19, x19, x16
    adc     x20, x20, xzr
    ldp     x17, x18, [x14, #32]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x20, x19, x9, x20
    subs    x15, x15, x19
    sbc     x16, x16, x20
    stp     x15, x16, [x0, #32]
    subs    x23, x21, x27
    sbc     x24, x22, x28
    ldp     x17, x18, [x14, #176]
    umulh   x15, x23, x18
    umulh   x16, x24, x17
    mul     x19, x24, x18
    umulh   x20, x24, x18
    adds    x19, x19, x15
    adc     x20, x20, xzr
    adds    x19, x19, x16
    adc     x20, x20, xzr
    ldp     x17, x18, [x14, #160]
    mul     x15, x23, x17
    umulh   x16, x23, x17
    madd    x16, x23, x18, x16
    madd    x16, x24, x17, x16
    madd    x20, x19, x9, x20
    subs    x15, x15, x19
    sbc     x16, x16, x20
    stp     x15, x16, [x0, #48]
    ldp     x15, x16, [sp, #96]
    ldp     x19, x20, [sp, #112]
    adds    x21, x25, x29
    adc     x22, x26, x30
    subs    x25, x25, x29
    sbc     x26, x26, x30
    adds    x23, x21, x15
    adc     x24, x22, x16
    ldp     x17, x18, [x14, #16]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #0]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x0, #64]
    subs    x23, x21, x15
    sbc     x24, x22, x16
    ldp     x17, x18, [x14, #144]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #128]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x0, #80]
    adds    x23, x25, x19
    adc     x24, x26, x20
    ldp     x17, x18, [x14, #80]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #64]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x0, #96]
    subs    x23, x25, x19
    sbc     x24, x26, x20
    ldp     x17, x18, [x14, #208]
    umulh   x27, x23, x18
    umulh   x28, x24, x17
    mul     x29, x24, x18
    umulh   x30, x24, x18
    adds    x29, x29, x27
    adc     x30, x30, xzr
    adds    x29, x29, x28
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #192]
    mul     x27, x23, x17
    umulh   x28, x23, x17
    madd    x28, x23, x18, x28
    madd    x28, x24, x17, x28
    madd    x30, x29, x9, x30
    subs    x27, x27, x29
    sbc     x28, x28, x30
    stp     x27, x28, [x0, #112]
    add     x0,  x0,  #128
    subs    x13, x13, #1
    b.ne    L_dif1t_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #128
L_dif1t_ret:
    ret

.globl _r8_dif_s8_1_asm
_r8_dif_s8_1_asm:
    cbz     x1, L_dif1_ret
    sub     sp, sp, #96
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    mov     x13, x1
    mov     x9,  x3
    mov     x14, x2
    ldp     x1,  x2,  [x14, #0]
    ldp     x3,  x4,  [x14, #16]
    ldr     x5,  [x14, #32]
    lsr     x5,  x5,  #56
    lsl     x11, x9,  #1
    lsl     x10, x9,  #2
    lsl     x12, x9,  #3
    add     x6,  x10, x12
    lsl     x7,  x9,  #4
L_dif1_blk_loop:
    ldp     x15, x16, [x0, #16]
    ldp     x21, x22, [x0, #80]
    adds    x19, x15, #4
    adc     x20, x16, x10
    subs    x19, x19, x21
    sbc     x20, x20, x22
    adds    x15, x15, x21
    adc     x16, x16, x22
    ldp     x21, x22, [x0, #48]
    ldp     x25, x26, [x0, #112]
    adds    x23, x21, #4
    adc     x24, x22, x10
    subs    x23, x23, x25
    sbc     x24, x24, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    extr    x29, x20, x19, #61
    umulh   x29, x29, x2
    mul     x25, x19, x1
    umulh   x26, x19, x1
    madd    x26, x20, x1, x26
    mul     x30, x29, x11
    subs    x25, x25, x29, lsl #1
    sbc     x26, x26, x30
    extr    x29, x24, x23, #61
    umulh   x29, x29, x2
    mul     x27, x23, x1
    umulh   x28, x23, x1
    madd    x28, x24, x1, x28
    mul     x30, x29, x11
    subs    x27, x27, x29, lsl #1
    sbc     x28, x28, x30
    adds    x19, x19, x27
    adc     x20, x20, x28
    adds    x23, x23, x25
    adc     x24, x24, x26
    umulh   x29, x20, x4
    mul     x14, x19, x3
    umulh   x17, x19, x3
    madd    x17, x20, x3, x17
    mul     x30, x29, x9
    subs    x14, x14, x29
    sbc     x17, x17, x30
    umulh   x29, x24, x4
    mul     x18, x23, x3
    umulh   x19, x23, x3
    madd    x19, x24, x3, x19
    mul     x30, x29, x9
    subs    x18, x18, x29
    sbc     x19, x19, x30
    adds    x23, x15, #8
    adc     x24, x16, x12
    subs    x23, x23, x21
    sbc     x24, x24, x22
    adds    x15, x15, x21
    adc     x16, x16, x22
    extr    x29, x24, x23, #62
    umulh   x29, x29, x2
    lsr     x30, x29, #62
    mul     x27, x23, x1
    umulh   x28, x23, x1
    madd    x28, x24, x1, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    ldp     x21, x22, [x0, #32]
    ldp     x25, x26, [x0, #96]
    adds    x23, x21, #4
    adc     x24, x22, x10
    subs    x23, x23, x25
    sbc     x24, x24, x26
    adds    x21, x21, x25
    adc     x22, x22, x26
    extr    x29, x24, x23, #61
    umulh   x29, x29, x2
    mul     x25, x23, x1
    umulh   x26, x23, x1
    madd    x26, x24, x1, x26
    mul     x30, x29, x11
    subs    x25, x25, x29, lsl #1
    sbc     x26, x26, x30
    ldp     x23, x24, [x0, #0]
    ldp     x29, x30, [x0, #64]
    adds    x8,  x23, #16
    adc     x20, x24, x7
    adds    x23, x8,  x29
    adc     x24, x20, x30
    subs    x29, x8,  x29
    sbc     x30, x20, x30
    adds    x8,  x23, x21
    adc     x20, x24, x22
    subs    x21, x23, x21
    sbc     x22, x24, x22
    subs    x23, x8,  x15
    sbc     x24, x20, x16
    adds    x8,  x8,  x15
    adc     x20, x20, x16
    umulh   x15, x20, x5
    mul     x16, x15, x9
    subs    x8, x8, x15
    sbc     x20, x20, x16
    stp     x8,  x20, [x0, #0]
    umulh   x15, x24, x5
    mul     x16, x15, x9
    subs    x23, x23, x15
    sbc     x24, x24, x16
    stp     x23, x24, [x0, #16]
    adds    x23, x21, x27
    adc     x24, x22, x28
    subs    x21, x21, x27
    sbc     x22, x22, x28
    umulh   x15, x24, x5
    mul     x16, x15, x9
    subs    x23, x23, x15
    sbc     x24, x24, x16
    stp     x23, x24, [x0, #32]
    umulh   x15, x22, x5
    mul     x16, x15, x9
    subs    x21, x21, x15
    sbc     x22, x22, x16
    stp     x21, x22, [x0, #48]
    adds    x21, x29, x25
    adc     x22, x30, x26
    subs    x29, x29, x25
    sbc     x30, x30, x26
    adds    x23, x21, x14
    adc     x24, x22, x17
    subs    x21, x21, x14
    sbc     x22, x22, x17
    umulh   x15, x24, x5
    mul     x16, x15, x9
    subs    x23, x23, x15
    sbc     x24, x24, x16
    stp     x23, x24, [x0, #64]
    umulh   x15, x22, x5
    mul     x16, x15, x9
    subs    x21, x21, x15
    sbc     x22, x22, x16
    stp     x21, x22, [x0, #80]
    adds    x23, x29, x18
    adc     x24, x30, x19
    subs    x29, x29, x18
    sbc     x30, x30, x19
    umulh   x15, x24, x5
    mul     x16, x15, x9
    subs    x23, x23, x15
    sbc     x24, x24, x16
    stp     x23, x24, [x0, #96]
    umulh   x15, x30, x5
    mul     x16, x15, x9
    subs    x29, x29, x15
    sbc     x30, x30, x16
    stp     x29, x30, [x0, #112]
    add     x0,  x0,  #128
    subs    x13, x13, #1
    b.ne    L_dif1_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #96
L_dif1_ret:
    ret

.globl _shoup_twid_build_loop_asm
_shoup_twid_build_loop_asm:
    cbz     x1, L_twid_ret
    sub     sp, sp, #80
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    ldp     x19, x20, [x3, #0]
    ldp     x21, x22, [x4, #0]
    ldp     x23, x24, [x4, #16]
    ldp     x25, x26, [x5, #0]
    ldr     x8,  [x5, #16]
    lsl     x7,  x6,  #1
    mov     x28, #1
L_twid_loop:
    umulh   x12, x19, x25
    mul     x13, x19, x26
    umulh   x14, x19, x26
    mul     x15, x20, x25
    umulh   x16, x20, x25
    mul     x17, x20, x26
    umulh   x27, x20, x26
    adds    x12, x12, x13
    adcs    x14, x14, x17
    adc     x27, x27, xzr
    adds    x12, x12, x15
    adcs    x14, x14, x16
    adc     x27, x27, xzr
    mul     x15, x19, x8
    umulh   x16, x19, x8
    madd    x16, x20, x8, x16
    adds    x14, x14, x15
    adc     x27, x27, x16
    extr    x13, x14, x12, #58
    extr    x14, x27, x14, #58
    madd    x15, x13, x6, x14
    subs    x16, xzr, x13
    sbc     x17, xzr, x15
    subs    xzr, x16, #1
    sbcs    xzr, x17, x6
    csel    x16, x28, xzr, hs
    adds    x13, x13, x16
    adc     x14, x14, xzr
    stp     x19, x20, [x0, #0]
    stp     x13, x14, [x0, #16]
    add     x0,  x0,  x2
    umulh   x12, x19, x24
    umulh   x13, x20, x23
    mul     x14, x20, x24
    umulh   x15, x20, x24
    adds    x14, x14, x12
    adc     x15, x15, xzr
    adds    x14, x14, x13
    adc     x15, x15, xzr
    mul     x12, x19, x21
    umulh   x13, x19, x21
    madd    x13, x19, x22, x13
    madd    x13, x20, x21, x13
    madd    x15, x14, x6,  x15
    subs    x19, x12, x14
    sbc     x20, x13, x15
    subs    x12, x19, #2
    sbcs    x13, x20, x7
    csel    x19, x12, x19, hs
    csel    x20, x13, x20, hs
    subs    x12, x19, #1
    sbcs    x13, x20, x6
    csel    x19, x12, x19, hs
    csel    x20, x13, x20, hs
    subs    x1,  x1,  #1
    b.ne    L_twid_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    add     sp, sp, #80
L_twid_ret:
    ret
