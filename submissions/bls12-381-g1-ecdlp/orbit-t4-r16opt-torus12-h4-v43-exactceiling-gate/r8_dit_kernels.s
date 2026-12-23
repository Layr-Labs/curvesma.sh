// Exact 31-GPR Scalar ARMv8.0-A 4th-Power Special-Proth (q = t^4 * 2^84 + 1)
// k-inner Radix-8 DIT, Pre-Scaled DIT, s8=1 Twiddled DIT, and m=1 Skip kernels.
// Zero NEON/SIMD, 16-byte SP alignment, zero mid-function alignment NOPs.

.text
.p2align 4
.globl _r8_dit_asm
_r8_dit_asm:
    cbz     x1, L_dit_ret
    cbz     x2, L_dit_ret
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
L_dit_blk_loop:
    ldp     x0,  x15, [sp, #136]
    add     x1,  x0,  x15
    add     x2,  x1,  x15
    add     x3,  x2,  x15
    add     x4,  x3,  x15
    add     x5,  x4,  x15
    add     x6,  x5,  x15
    add     x7,  x6,  x15
    ldp     x13, x14, [sp, #160]
L_dit_k_loop:
    ldp     x25, x26, [x4]
    ldp     x17, x18, [x14, #16]
    umulh   x15, x25, x18
    umulh   x16, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14], #224
    mul     x15, x25, x17
    umulh   x16, x25, x17
    madd    x16, x25, x18, x16
    madd    x16, x26, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    ldp     x25, x26, [x5]
    ldp     x17, x18, [x14, #-80]
    umulh   x19, x25, x18
    umulh   x20, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-96]
    mul     x19, x25, x17
    umulh   x20, x25, x17
    madd    x20, x25, x18, x20
    madd    x20, x26, x17, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    adds    x21, x15, #4
    adc     x22, x16, x10
    subs    x21, x21, x19
    sbc     x22, x22, x20
    adds    x15, x15, x19
    adc     x16, x16, x20
    ldp     x25, x26, [x6]
    ldp     x17, x18, [x14, #-144]
    umulh   x19, x25, x18
    umulh   x20, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-160]
    mul     x19, x25, x17
    umulh   x20, x25, x17
    madd    x20, x25, x18, x20
    madd    x20, x26, x17, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    ldp     x25, x26, [x7]
    ldp     x17, x18, [x14, #-16]
    umulh   x23, x25, x18
    umulh   x24, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-32]
    mul     x23, x25, x17
    umulh   x24, x25, x17
    madd    x24, x25, x18, x24
    madd    x24, x26, x17, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x27, x19, #4
    adc     x28, x20, x10
    subs    x25, x27, x23
    sbc     x26, x28, x24
    adds    x19, x19, x23
    adc     x20, x20, x24
    ldp     x17, x18, [x8, #0]
    extr    x29, x22, x21, #61
    umulh   x29, x29, x18
    mul     x23, x21, x17
    umulh   x24, x21, x17
    madd    x24, x22, x17, x24
    mul     x30, x29, x11
    subs    x23, x23, x29, lsl #1
    sbc     x24, x24, x30
    extr    x29, x26, x25, #61
    umulh   x29, x29, x18
    mul     x27, x25, x17
    umulh   x28, x25, x17
    madd    x28, x26, x17, x28
    mul     x30, x29, x11
    subs    x27, x27, x29, lsl #1
    sbc     x28, x28, x30
    adds    x23, x23, x25
    adc     x24, x24, x26
    adds    x21, x21, x27
    adc     x22, x22, x28
    lsl     x12, x9, #3
    adds    x25, x19, #8
    adc     x26, x20, x12
    subs    x25, x25, x15
    sbc     x26, x26, x16
    adds    x15, x15, x19
    adc     x16, x16, x20
    extr    x29, x26, x25, #62
    umulh   x29, x29, x18
    lsr     x30, x29, #62
    mul     x27, x25, x17
    umulh   x28, x25, x17
    madd    x28, x26, x17, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    ldp     x17, x18, [x8, #16]
    umulh   x29, x24, x18
    mul     x19, x23, x17
    umulh   x20, x23, x17
    madd    x20, x24, x17, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    stp     x19, x20, [sp, #96]
    umulh   x29, x22, x18
    mul     x19, x21, x17
    umulh   x20, x21, x17
    madd    x20, x22, x17, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    stp     x19, x20, [sp, #112]
    ldp     x25, x26, [x2]
    ldp     x17, x18, [x14, #-176]
    umulh   x21, x25, x18
    umulh   x22, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-192]
    mul     x21, x25, x17
    umulh   x22, x25, x17
    madd    x22, x25, x18, x22
    madd    x22, x26, x17, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    ldp     x25, x26, [x3]
    ldp     x17, x18, [x14, #-48]
    umulh   x23, x25, x18
    umulh   x24, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-64]
    mul     x23, x25, x17
    umulh   x24, x25, x17
    madd    x24, x25, x18, x24
    madd    x24, x26, x17, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x25, x23, #4
    adc     x26, x24, x10
    subs    x25, x25, x21
    sbc     x26, x26, x22
    adds    x21, x21, x23
    adc     x22, x22, x24
    ldp     x17, x18, [x8, #0]
    extr    x29, x26, x25, #61
    umulh   x29, x29, x18
    mul     x23, x25, x17
    umulh   x24, x25, x17
    madd    x24, x26, x17, x24
    mul     x30, x29, x11
    subs    x23, x23, x29, lsl #1
    sbc     x24, x24, x30
    ldp     x25, x26, [x1]
    ldp     x17, x18, [x14, #-112]
    umulh   x19, x25, x18
    umulh   x20, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-128]
    mul     x19, x25, x17
    umulh   x20, x25, x17
    madd    x20, x25, x18, x20
    madd    x20, x26, x17, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    ldp     x25, x26, [x0]
    ldr     x17, [x8, #32]
    lsr     x12, x26, #56
    umulh   x12, x12, x17
    mul     x18, x12, x9
    subs    x25, x25, x12
    sbc     x26, x26, x18
    lsl     x12, x9, #4
    adds    x29, x25, #16
    adc     x30, x26, x12
    adds    x25, x29, x19
    adc     x26, x30, x20
    subs    x19, x29, x19
    sbc     x20, x30, x20
    adds    x29, x25, x21
    adc     x30, x26, x22
    subs    x21, x25, x21
    sbc     x22, x26, x22
    adds    x25, x29, x15
    adc     x26, x30, x16
    stp     x25, x26, [x0], #16
    subs    x25, x29, x15
    sbc     x26, x30, x16
    stp     x25, x26, [x4], #16
    adds    x25, x21, x27
    adc     x26, x22, x28
    stp     x25, x26, [x2], #16
    subs    x25, x21, x27
    sbc     x26, x22, x28
    stp     x25, x26, [x6], #16
    ldp     x15, x16, [sp, #96]
    ldp     x27, x28, [sp, #112]
    adds    x21, x19, x23
    adc     x22, x20, x24
    subs    x19, x19, x23
    sbc     x20, x20, x24
    subs    x25, x21, x15
    sbc     x26, x22, x16
    stp     x25, x26, [x1], #16
    adds    x25, x21, x15
    adc     x26, x22, x16
    stp     x25, x26, [x5], #16
    subs    x25, x19, x27
    sbc     x26, x20, x28
    stp     x25, x26, [x3], #16
    adds    x25, x19, x27
    adc     x26, x20, x28
    stp     x25, x26, [x7], #16
    subs    x13, x13, #1
    b.ne    L_dit_k_loop
    ldp     x15, x16, [sp, #128]
    add     x16, x16, x15
    str     x16, [sp, #136]
    ldr     x16, [sp, #152]
    subs    x16, x16, #1
    str     x16, [sp, #152]
    b.ne    L_dit_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #176
L_dit_ret:
    ret

.globl _r8_dit_scale_asm
_r8_dit_scale_asm:
    cbz     x1, L_dits_ret
    cbz     x2, L_dits_ret
    sub     sp, sp, #192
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
    ldr     x17, [x8, #32]
    lsr     x17, x17, #56
    str     x17, [sp, #176]
    mov     x9,  x6
    lsl     x11, x9, #1
    lsl     x10, x9, #2
L_dits_blk_loop:
    ldp     x0,  x15, [sp, #136]
    add     x1,  x0,  x15
    add     x2,  x1,  x15
    add     x3,  x2,  x15
    add     x4,  x3,  x15
    add     x5,  x4,  x15
    add     x6,  x5,  x15
    add     x7,  x6,  x15
    ldp     x13, x14, [sp, #160]
L_dits_k_loop:
    ldp     x25, x26, [x4]
    ldp     x17, x18, [x14, #16]
    umulh   x15, x25, x18
    umulh   x16, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14], #224
    mul     x15, x25, x17
    umulh   x16, x25, x17
    madd    x16, x25, x18, x16
    madd    x16, x26, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    ldp     x25, x26, [x5]
    ldp     x17, x18, [x14, #-80]
    umulh   x19, x25, x18
    umulh   x20, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-96]
    mul     x19, x25, x17
    umulh   x20, x25, x17
    madd    x20, x25, x18, x20
    madd    x20, x26, x17, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    adds    x21, x15, #4
    adc     x22, x16, x10
    subs    x21, x21, x19
    sbc     x22, x22, x20
    adds    x15, x15, x19
    adc     x16, x16, x20
    ldp     x25, x26, [x6]
    ldp     x17, x18, [x14, #-144]
    umulh   x19, x25, x18
    umulh   x20, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-160]
    mul     x19, x25, x17
    umulh   x20, x25, x17
    madd    x20, x25, x18, x20
    madd    x20, x26, x17, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    ldp     x25, x26, [x7]
    ldp     x17, x18, [x14, #-16]
    umulh   x23, x25, x18
    umulh   x24, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-32]
    mul     x23, x25, x17
    umulh   x24, x25, x17
    madd    x24, x25, x18, x24
    madd    x24, x26, x17, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x27, x19, #4
    adc     x28, x20, x10
    subs    x25, x27, x23
    sbc     x26, x28, x24
    adds    x19, x19, x23
    adc     x20, x20, x24
    ldp     x17, x18, [x8, #0]
    extr    x29, x22, x21, #61
    umulh   x29, x29, x18
    mul     x23, x21, x17
    umulh   x24, x21, x17
    madd    x24, x22, x17, x24
    mul     x30, x29, x11
    subs    x23, x23, x29, lsl #1
    sbc     x24, x24, x30
    extr    x29, x26, x25, #61
    umulh   x29, x29, x18
    mul     x27, x25, x17
    umulh   x28, x25, x17
    madd    x28, x26, x17, x28
    mul     x30, x29, x11
    subs    x27, x27, x29, lsl #1
    sbc     x28, x28, x30
    adds    x23, x23, x25
    adc     x24, x24, x26
    adds    x21, x21, x27
    adc     x22, x22, x28
    lsl     x12, x9, #3
    adds    x25, x19, #8
    adc     x26, x20, x12
    subs    x25, x25, x15
    sbc     x26, x26, x16
    adds    x15, x15, x19
    adc     x16, x16, x20
    extr    x29, x26, x25, #62
    umulh   x29, x29, x18
    lsr     x30, x29, #62
    mul     x27, x25, x17
    umulh   x28, x25, x17
    madd    x28, x26, x17, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    ldp     x17, x18, [x8, #16]
    umulh   x29, x24, x18
    mul     x19, x23, x17
    umulh   x20, x23, x17
    madd    x20, x24, x17, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    stp     x19, x20, [sp, #96]
    umulh   x29, x22, x18
    mul     x19, x21, x17
    umulh   x20, x21, x17
    madd    x20, x22, x17, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    stp     x19, x20, [sp, #112]
    ldp     x25, x26, [x2]
    ldp     x17, x18, [x14, #-176]
    umulh   x21, x25, x18
    umulh   x22, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-192]
    mul     x21, x25, x17
    umulh   x22, x25, x17
    madd    x22, x25, x18, x22
    madd    x22, x26, x17, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    ldp     x25, x26, [x3]
    ldp     x17, x18, [x14, #-48]
    umulh   x23, x25, x18
    umulh   x24, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #-64]
    mul     x23, x25, x17
    umulh   x24, x25, x17
    madd    x24, x25, x18, x24
    madd    x24, x26, x17, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x25, x23, #4
    adc     x26, x24, x10
    subs    x25, x25, x21
    sbc     x26, x26, x22
    adds    x21, x21, x23
    adc     x22, x22, x24
    ldp     x17, x18, [x8, #0]
    extr    x29, x26, x25, #61
    umulh   x29, x29, x18
    mul     x23, x25, x17
    umulh   x24, x25, x17
    madd    x24, x26, x17, x24
    mul     x30, x29, x11
    subs    x23, x23, x29, lsl #1
    sbc     x24, x24, x30
    ldp     x29, x30, [x0]
    ldp     x17, x18, [x8, #64]
    umulh   x25, x29, x18
    umulh   x26, x30, x17
    mul     x12, x30, x18
    umulh   x19, x30, x18
    adds    x12, x12, x25
    adc     x19, x19, xzr
    adds    x12, x12, x26
    adc     x19, x19, xzr
    ldp     x17, x18, [x8, #48]
    mul     x25, x29, x17
    umulh   x26, x29, x17
    madd    x26, x29, x18, x26
    madd    x26, x30, x17, x26
    madd    x19, x12, x9, x19
    subs    x25, x25, x12
    sbc     x26, x26, x19
    ldp     x29, x30, [x1]
    ldp     x17, x18, [x14, #-112]
    umulh   x19, x29, x18
    umulh   x20, x30, x17
    mul     x12, x30, x18
    umulh   x11, x30, x18
    adds    x12, x12, x19
    adc     x11, x11, xzr
    adds    x12, x12, x20
    adc     x11, x11, xzr
    ldp     x17, x18, [x14, #-128]
    mul     x19, x29, x17
    umulh   x20, x29, x17
    madd    x20, x29, x18, x20
    madd    x20, x30, x17, x20
    madd    x11, x12, x9, x11
    subs    x19, x19, x12
    sbc     x20, x20, x11
    lsl     x11, x9, #1
    lsl     x12, x9, #4
    adds    x29, x25, #16
    adc     x30, x26, x12
    adds    x25, x29, x19
    adc     x26, x30, x20
    subs    x19, x29, x19
    sbc     x20, x30, x20
    adds    x29, x25, x21
    adc     x30, x26, x22
    subs    x21, x25, x21
    sbc     x22, x26, x22
    adds    x25, x29, x15
    adc     x26, x30, x16
    ldr     x17, [sp, #176]
    umulh   x12, x26, x17
    subs    x25, x25, x12
    mul     x12, x12, x9
    sbc     x26, x26, x12
    stp     x25, x26, [x0], #16
    subs    x25, x29, x15
    sbc     x26, x30, x16
    stp     x25, x26, [x4], #16
    adds    x25, x21, x27
    adc     x26, x22, x28
    stp     x25, x26, [x2], #16
    subs    x25, x21, x27
    sbc     x26, x22, x28
    stp     x25, x26, [x6], #16
    ldp     x15, x16, [sp, #96]
    ldp     x27, x28, [sp, #112]
    adds    x21, x19, x23
    adc     x22, x20, x24
    subs    x19, x19, x23
    sbc     x20, x20, x24
    subs    x25, x21, x15
    sbc     x26, x22, x16
    stp     x25, x26, [x1], #16
    adds    x25, x21, x15
    adc     x26, x22, x16
    stp     x25, x26, [x5], #16
    subs    x25, x19, x27
    sbc     x26, x20, x28
    stp     x25, x26, [x3], #16
    adds    x25, x19, x27
    adc     x26, x20, x28
    stp     x25, x26, [x7], #16
    subs    x13, x13, #1
    b.ne    L_dits_k_loop
    ldp     x15, x16, [sp, #128]
    add     x16, x16, x15
    str     x16, [sp, #136]
    ldr     x16, [sp, #152]
    subs    x16, x16, #1
    str     x16, [sp, #152]
    b.ne    L_dits_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #192
L_dits_ret:
    ret

.globl _r8_dit_s8_1_twid_asm
_r8_dit_s8_1_twid_asm:
    cbz     x1, L_dit1t_ret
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
L_dit1t_blk_loop:
    ldp     x25, x26, [x0, #64]
    ldp     x17, x18, [x14, #16]
    umulh   x15, x25, x18
    umulh   x16, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x15
    adc     x30, x30, xzr
    adds    x29, x29, x16
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #0]
    mul     x15, x25, x17
    umulh   x16, x25, x17
    madd    x16, x25, x18, x16
    madd    x16, x26, x17, x16
    madd    x30, x29, x9, x30
    subs    x15, x15, x29
    sbc     x16, x16, x30
    ldp     x25, x26, [x0, #80]
    ldp     x17, x18, [x14, #144]
    umulh   x19, x25, x18
    umulh   x20, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #128]
    mul     x19, x25, x17
    umulh   x20, x25, x17
    madd    x20, x25, x18, x20
    madd    x20, x26, x17, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    adds    x21, x15, #4
    adc     x22, x16, x10
    subs    x21, x21, x19
    sbc     x22, x22, x20
    adds    x15, x15, x19
    adc     x16, x16, x20
    ldp     x25, x26, [x0, #96]
    ldp     x17, x18, [x14, #80]
    umulh   x19, x25, x18
    umulh   x20, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #64]
    mul     x19, x25, x17
    umulh   x20, x25, x17
    madd    x20, x25, x18, x20
    madd    x20, x26, x17, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    ldp     x25, x26, [x0, #112]
    ldp     x17, x18, [x14, #208]
    umulh   x23, x25, x18
    umulh   x24, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #192]
    mul     x23, x25, x17
    umulh   x24, x25, x17
    madd    x24, x25, x18, x24
    madd    x24, x26, x17, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x27, x19, #4
    adc     x28, x20, x10
    subs    x25, x27, x23
    sbc     x26, x28, x24
    adds    x19, x19, x23
    adc     x20, x20, x24
    extr    x29, x22, x21, #61
    umulh   x29, x29, x2
    mul     x23, x21, x1
    umulh   x24, x21, x1
    madd    x24, x22, x1, x24
    mul     x30, x29, x11
    subs    x23, x23, x29, lsl #1
    sbc     x24, x24, x30
    extr    x29, x26, x25, #61
    umulh   x29, x29, x2
    mul     x27, x25, x1
    umulh   x28, x25, x1
    madd    x28, x26, x1, x28
    mul     x30, x29, x11
    subs    x27, x27, x29, lsl #1
    sbc     x28, x28, x30
    adds    x23, x23, x25
    adc     x24, x24, x26
    adds    x21, x21, x27
    adc     x22, x22, x28
    adds    x25, x19, #8
    adc     x26, x20, x12
    subs    x25, x25, x15
    sbc     x26, x26, x16
    adds    x15, x15, x19
    adc     x16, x16, x20
    extr    x29, x26, x25, #62
    umulh   x29, x29, x2
    lsr     x30, x29, #62
    mul     x27, x25, x1
    umulh   x28, x25, x1
    madd    x28, x26, x1, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    umulh   x29, x24, x4
    mul     x19, x23, x3
    umulh   x20, x23, x3
    madd    x20, x24, x3, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    stp     x19, x20, [sp, #96]
    umulh   x29, x22, x4
    mul     x19, x21, x3
    umulh   x20, x21, x3
    madd    x20, x22, x3, x20
    mul     x30, x29, x9
    subs    x19, x19, x29
    sbc     x20, x20, x30
    stp     x19, x20, [sp, #112]
    ldp     x25, x26, [x0, #32]
    ldp     x17, x18, [x14, #48]
    umulh   x21, x25, x18
    umulh   x22, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x21
    adc     x30, x30, xzr
    adds    x29, x29, x22
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #32]
    mul     x21, x25, x17
    umulh   x22, x25, x17
    madd    x22, x25, x18, x22
    madd    x22, x26, x17, x22
    madd    x30, x29, x9, x30
    subs    x21, x21, x29
    sbc     x22, x22, x30
    ldp     x25, x26, [x0, #48]
    ldp     x17, x18, [x14, #176]
    umulh   x23, x25, x18
    umulh   x24, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x23
    adc     x30, x30, xzr
    adds    x29, x29, x24
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #160]
    mul     x23, x25, x17
    umulh   x24, x25, x17
    madd    x24, x25, x18, x24
    madd    x24, x26, x17, x24
    madd    x30, x29, x9, x30
    subs    x23, x23, x29
    sbc     x24, x24, x30
    adds    x25, x23, #4
    adc     x26, x24, x10
    subs    x25, x25, x21
    sbc     x26, x26, x22
    adds    x21, x21, x23
    adc     x22, x22, x24
    extr    x29, x26, x25, #61
    umulh   x29, x29, x2
    mul     x23, x25, x1
    umulh   x24, x25, x1
    madd    x24, x26, x1, x24
    mul     x30, x29, x11
    subs    x23, x23, x29, lsl #1
    sbc     x24, x24, x30
    ldp     x25, x26, [x0, #16]
    ldp     x17, x18, [x14, #112]
    umulh   x19, x25, x18
    umulh   x20, x26, x17
    mul     x29, x26, x18
    umulh   x30, x26, x18
    adds    x29, x29, x19
    adc     x30, x30, xzr
    adds    x29, x29, x20
    adc     x30, x30, xzr
    ldp     x17, x18, [x14, #96]
    mul     x19, x25, x17
    umulh   x20, x25, x17
    madd    x20, x25, x18, x20
    madd    x20, x26, x17, x20
    madd    x30, x29, x9, x30
    subs    x19, x19, x29
    sbc     x20, x20, x30
    ldp     x25, x26, [x0, #0]
    umulh   x17, x26, x5
    mul     x18, x17, x9
    subs    x25, x25, x17
    sbc     x26, x26, x18
    adds    x29, x25, #16
    adc     x30, x26, x7
    adds    x25, x29, x19
    adc     x26, x30, x20
    subs    x19, x29, x19
    sbc     x20, x30, x20
    adds    x29, x25, x21
    adc     x30, x26, x22
    subs    x21, x25, x21
    sbc     x22, x26, x22
    adds    x25, x29, x15
    adc     x26, x30, x16
    stp     x25, x26, [x0, #0]
    subs    x25, x29, x15
    sbc     x26, x30, x16
    stp     x25, x26, [x0, #64]
    adds    x25, x21, x27
    adc     x26, x22, x28
    stp     x25, x26, [x0, #32]
    subs    x25, x21, x27
    sbc     x26, x22, x28
    stp     x25, x26, [x0, #96]
    ldp     x15, x16, [sp, #96]
    ldp     x27, x28, [sp, #112]
    adds    x21, x19, x23
    adc     x22, x20, x24
    subs    x19, x19, x23
    sbc     x20, x20, x24
    subs    x25, x21, x15
    sbc     x26, x22, x16
    stp     x25, x26, [x0, #16]
    adds    x25, x21, x15
    adc     x26, x22, x16
    stp     x25, x26, [x0, #80]
    subs    x25, x19, x27
    sbc     x26, x20, x28
    stp     x25, x26, [x0, #48]
    adds    x25, x19, x27
    adc     x26, x20, x28
    stp     x25, x26, [x0, #112]
    add     x0,  x0,  #128
    subs    x13, x13, #1
    b.ne    L_dit1t_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #128
L_dit1t_ret:
    ret

.globl _r8_dit_m1_skip_asm
_r8_dit_m1_skip_asm:
    cbz     x1, L_m1_ret
    sub     sp, sp, #96
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x29, x30, [sp, #80]
    mov     x13, x1
    mov     x14, x2
    mov     x9,  x3
    ldp     x1,  x2,  [x14, #0]
    ldp     x3,  x4,  [x14, #16]
    lsl     x11, x9,  #1
    lsl     x10, x9,  #2
    lsl     x12, x9,  #3
    add     x6,  x10, x12
    lsl     x7,  x9,  #4
    add     x5,  x7,  x11
L_m1_blk_loop:
    ldp     x15, x16, [x0, #64]
    ldp     x21, x22, [x0, #80]
    adds    x19, x15, #4
    adc     x20, x16, x10
    subs    x19, x19, x21
    sbc     x20, x20, x22
    adds    x15, x15, x21
    adc     x16, x16, x22
    ldp     x21, x22, [x0, #96]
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
    adds    x25, x25, x23
    adc     x26, x26, x24
    adds    x19, x19, x27
    adc     x20, x20, x28
    umulh   x29, x26, x4
    mul     x14, x25, x3
    umulh   x17, x25, x3
    madd    x17, x26, x3, x17
    mul     x30, x29, x9
    subs    x14, x14, x29
    sbc     x17, x17, x30
    umulh   x29, x20, x4
    mul     x18, x19, x3
    umulh   x23, x19, x3
    madd    x23, x20, x3, x23
    mul     x30, x29, x9
    subs    x18, x18, x29
    sbc     x23, x23, x30
    adds    x25, x21, #8
    adc     x26, x22, x12
    subs    x25, x25, x15
    sbc     x26, x26, x16
    adds    x15, x15, x21
    adc     x16, x16, x22
    extr    x29, x26, x25, #62
    umulh   x29, x29, x2
    lsr     x30, x29, #62
    mul     x27, x25, x1
    umulh   x28, x25, x1
    madd    x28, x26, x1, x28
    madd    x30, x29, x10, x30
    subs    x27, x27, x29, lsl #2
    sbc     x28, x28, x30
    ldp     x21, x22, [x0, #32]
    ldp     x25, x26, [x0, #48]
    adds    x29, x25, #4
    adc     x30, x26, x10
    subs    x29, x29, x21
    sbc     x30, x30, x22
    adds    x21, x21, x25
    adc     x22, x22, x26
    extr    x25, x30, x29, #61
    umulh   x25, x25, x2
    mul     x19, x29, x1
    umulh   x20, x29, x1
    madd    x20, x30, x1, x20
    mul     x26, x25, x11
    subs    x19, x19, x25, lsl #1
    sbc     x20, x20, x26
    ldp     x25, x26, [x0, #0]
    ldp     x29, x30, [x0, #16]
    adds    x8,  x25, #16
    adc     x24, x26, x7
    adds    x25, x8,  x29
    adc     x26, x24, x30
    subs    x29, x8,  x29
    sbc     x30, x24, x30
    adds    x8,  x25, x21
    adc     x24, x26, x22
    subs    x21, x25, x21
    sbc     x22, x26, x22
    adds    x25, x8,  x15
    adc     x26, x24, x16
    stp     x25, x26, [x0, #0]
    subs    x25, x8,  x15
    sbc     x26, x24, x16
    stp     x25, x26, [x0, #64]
    adds    x8,  x21, x27
    adc     x24, x22, x28
    stp     x8,  x24, [x0, #32]
    subs    x21, x21, x27
    sbc     x22, x22, x28
    stp     x21, x22, [x0, #96]
    adds    x21, x29, x19
    adc     x22, x30, x20
    subs    x29, x29, x19
    sbc     x30, x30, x20
    subs    x8,  x21, x14
    sbc     x24, x22, x17
    stp     x8,  x24, [x0, #16]
    adds    x21, x21, x14
    adc     x22, x22, x17
    stp     x21, x22, [x0, #80]
    subs    x8,  x29, x18
    sbc     x24, x30, x23
    stp     x8,  x24, [x0, #48]
    adds    x29, x29, x18
    adc     x30, x30, x23
    stp     x29, x30, [x0, #112]
    add     x0,  x0,  #128
    subs    x13, x13, #1
    b.ne    L_m1_blk_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    ldp     x29, x30, [sp, #80]
    add     sp, sp, #96
L_m1_ret:
    ret
