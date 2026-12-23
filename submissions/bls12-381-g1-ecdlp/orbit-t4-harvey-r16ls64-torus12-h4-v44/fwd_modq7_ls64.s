// Scalar ARMv8.7-A (+ls64) Signed-Balanced 64-bit 4-Limb + Proth-Barrett _fwd_modq7_loop_ls64_asm
// Converts count canonical 64B-aligned F_p elements into 7x [0, 3.41*q_j) residues (112B stride).
// Zero SIMD/NEON, 16B SP alignment, explicit ld64b 64B F_p load.
.text
.p2align 4
.globl _fwd_modq7_loop_ls64_asm
_fwd_modq7_loop_ls64_asm:
    cbz     x3, L_fwd_ret
    sub     sp, sp, #80
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    mov     x25, #0x8000000000000000
    add     x24, x1, #480
L_fwd_loop:
    ld64b   x14, [x0]
    adds    x26, x14, x25
    adcs    x27, x15, xzr
    adc     x28, xzr, xzr
    ldp     x11, x12, [x1, #64]
    add     x6,  x28, x11, lsr #1
    ldp     x7,  x8,  [x1, #0]
    mul     x4,  x16, x7
    umulh   x5,  x16, x7
    adds    x4,  x4,  x26
    adcs    x5,  x5,  x27
    adc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #32]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #16]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #48]
    mul     x9,  x19, x7
    umulh   x10, x19, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x19, x8
    umulh   x10, x19, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    extr    x9,  x6,  x5,  #59
    mul     x10, x9,  x12
    umulh   x9,  x9,  x12
    extr    x10, x9,  x10, #62
    lsr     x9,  x9,  #62
    madd    x9,  x10, x11, x9
    subs    x4,  x4,  x10
    sbc     x5,  x5,  x9
    stp     x4,  x5,  [x2, #0]
    ldp     x11, x12, [x1, #144]
    add     x6,  x28, x11, lsr #1
    ldp     x7,  x8,  [x1, #112]
    mul     x4,  x18, x7
    umulh   x5,  x18, x7
    adds    x4,  x4,  x26
    adcs    x5,  x5,  x27
    adc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #80]
    mul     x9,  x16, x7
    umulh   x10, x16, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #96]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #128]
    mul     x9,  x19, x7
    umulh   x10, x19, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x19, x8
    umulh   x10, x19, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    extr    x9,  x6,  x5,  #58
    mul     x10, x9,  x12
    umulh   x9,  x9,  x12
    extr    x10, x9,  x10, #63
    mul     x9,  x10, x11
    subs    x4,  x4,  x10
    sbc     x5,  x5,  x9
    stp     x4,  x5,  [x2, #16]
    ldp     x11, x12, [x1, #224]
    add     x6,  x28, x11, lsr #1
    ldp     x7,  x8,  [x1, #160]
    mul     x4,  x16, x7
    umulh   x5,  x16, x7
    adds    x4,  x4,  x26
    adcs    x5,  x5,  x27
    adc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #192]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #176]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #208]
    mul     x9,  x19, x7
    umulh   x10, x19, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x19, x8
    umulh   x10, x19, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    extr    x9,  x6,  x5,  #58
    mul     x10, x9,  x12
    umulh   x9,  x9,  x12
    extr    x10, x9,  x10, #63
    mul     x9,  x10, x11
    subs    x4,  x4,  x10
    sbc     x5,  x5,  x9
    stp     x4,  x5,  [x2, #32]
    ldp     x11, x12, [x1, #304]
    add     x6,  x28, x11, lsr #1
    ldp     x7,  x8,  [x1, #256]
    mul     x4,  x17, x7
    umulh   x5,  x17, x7
    adds    x4,  x4,  x26
    adcs    x5,  x5,  x27
    adc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #240]
    mul     x9,  x16, x7
    umulh   x10, x16, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #272]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #288]
    mul     x9,  x19, x7
    umulh   x10, x19, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x19, x8
    umulh   x10, x19, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    extr    x9,  x6,  x5,  #58
    mul     x10, x9,  x12
    umulh   x9,  x9,  x12
    extr    x10, x9,  x10, #63
    mul     x9,  x10, x11
    subs    x4,  x4,  x10
    sbc     x5,  x5,  x9
    stp     x4,  x5,  [x2, #48]
    ldp     x11, x12, [x1, #384]
    ldp     x7,  x8,  [x1, #320]
    mul     x4,  x16, x7
    umulh   x5,  x16, x7
    adds    x4,  x4,  x14
    adcs    x5,  x5,  x15
    adc     x6,  xzr, xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #336]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #352]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #368]
    mul     x9,  x19, x7
    umulh   x10, x19, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x19, x8
    umulh   x10, x19, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    extr    x9,  x6,  x5,  #57
    umulh   x10, x9,  x12
    mul     x9,  x10, x11
    subs    x4,  x4,  x10
    sbc     x5,  x5,  x9
    stp     x4,  x5,  [x2, #64]
    ldp     x11, x12, [x1, #464]
    add     x6,  x28, x11, lsr #1
    ldp     x7,  x8,  [x1, #416]
    mul     x4,  x17, x7
    umulh   x5,  x17, x7
    adds    x4,  x4,  x26
    adcs    x5,  x5,  x27
    adc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #448]
    mul     x9,  x19, x7
    umulh   x10, x19, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x19, x8
    umulh   x10, x19, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #400]
    mul     x9,  x16, x7
    umulh   x10, x16, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #432]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    extr    x9,  x6,  x5,  #57
    mul     x10, x9,  x12
    umulh   x9,  x9,  x12
    extr    x10, x9,  x10, #63
    mul     x9,  x10, x11
    subs    x4,  x4,  x10
    sbc     x5,  x5,  x9
    stp     x4,  x5,  [x2, #80]
    ldp     x11, x12, [x24, #64]
    add     x6,  x28, x11, lsr #1
    ldp     x7,  x8,  [x24, #0]
    mul     x4,  x16, x7
    umulh   x5,  x16, x7
    adds    x4,  x4,  x26
    adcs    x5,  x5,  x27
    adc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x24, #16]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x24, #32]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x24, #48]
    mul     x9,  x19, x7
    umulh   x10, x19, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x19, x8
    umulh   x10, x19, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    extr    x9,  x6,  x5,  #57
    mul     x10, x9,  x12
    umulh   x9,  x9,  x12
    extr    x10, x9,  x10, #63
    mul     x9,  x10, x11
    subs    x4,  x4,  x10
    sbc     x5,  x5,  x9
    stp     x4,  x5,  [x2, #96]
    add     x0,  x0,  #64
    add     x2,  x2,  #112
    subs    x3,  x3,  #1
    b.ne    L_fwd_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    add     sp, sp, #80
L_fwd_ret:
    ret
