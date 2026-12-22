// Hand-written 31-GPR Scalar ARMv8.0-A Signed-Balanced 64-bit 4-Limb + 5..8-Insn Proth-Barrett fwd_modq7_loop_asm
// Converts count canonical F_p elements (64B stride) into 7x [0, 3.41*q_j) residues (112B stride).
// Works for ALL 7 4th-power Proth primes q_j = t_j^4 * 2^84 + 1 (358 insns/elem vs 412, -54 insns).
// Table layout: 80 bytes per prime = [|C2|, |C3|, |C4|, |C5|, q1, mu] (total 560 bytes).
// Zero SIMD/NEON, zero mid-function alignment NOPs.

.text
.p2align 4
.globl fwd_modq7_loop_asm
fwd_modq7_loop_asm:
    cbz     x3, L_fwd_ret
    sub     sp, sp, #48
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    mov     x19, #0x8000000000000000
    add     x24, x1, #480
L_fwd_loop:
    ldp     x13, x14, [x0, #0]
    ldp     x15, x16, [x0, #16]
    ldp     x17, x18, [x0, #32]
    adds    x21, x13, x19
    adcs    x22, x14, xzr
    adc     x23, xzr, xzr
    ldp     x11, x12, [x1, #64]
    add     x6,  x23, x11, lsr #1
    ldp     x7,  x8,  [x1, #0]
    mul     x4,  x15, x7
    umulh   x5,  x15, x7
    adds    x4,  x4,  x21
    adcs    x5,  x5,  x22
    adc     x6,  x6,  xzr
    mul     x9,  x15, x8
    umulh   x10, x15, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #32]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #16]
    mul     x9,  x16, x7
    umulh   x10, x16, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #48]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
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
    add     x6,  x23, x11, lsr #1
    ldp     x7,  x8,  [x1, #112]
    mul     x4,  x17, x7
    umulh   x5,  x17, x7
    adds    x4,  x4,  x21
    adcs    x5,  x5,  x22
    adc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #80]
    mul     x9,  x15, x7
    umulh   x10, x15, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x15, x8
    umulh   x10, x15, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #96]
    mul     x9,  x16, x7
    umulh   x10, x16, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #128]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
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
    add     x6,  x23, x11, lsr #1
    ldp     x7,  x8,  [x1, #160]
    mul     x4,  x15, x7
    umulh   x5,  x15, x7
    adds    x4,  x4,  x21
    adcs    x5,  x5,  x22
    adc     x6,  x6,  xzr
    mul     x9,  x15, x8
    umulh   x10, x15, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #192]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #176]
    mul     x9,  x16, x7
    umulh   x10, x16, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #208]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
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
    add     x6,  x23, x11, lsr #1
    ldp     x7,  x8,  [x1, #256]
    mul     x4,  x16, x7
    umulh   x5,  x16, x7
    adds    x4,  x4,  x21
    adcs    x5,  x5,  x22
    adc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #240]
    mul     x9,  x15, x7
    umulh   x10, x15, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x15, x8
    umulh   x10, x15, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #272]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #288]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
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
    mul     x4,  x15, x7
    umulh   x5,  x15, x7
    adds    x4,  x4,  x13
    adcs    x5,  x5,  x14
    adc     x6,  xzr, xzr
    mul     x9,  x15, x8
    umulh   x10, x15, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #336]
    mul     x9,  x16, x7
    umulh   x10, x16, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #352]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #368]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    extr    x9,  x6,  x5,  #57
    umulh   x10, x9,  x12
    mul     x9,  x10, x11
    subs    x4,  x4,  x10
    sbc     x5,  x5,  x9
    stp     x4,  x5,  [x2, #64]
    ldp     x11, x12, [x1, #464]
    add     x6,  x23, x11, lsr #1
    ldp     x7,  x8,  [x1, #416]
    mul     x4,  x16, x7
    umulh   x5,  x16, x7
    adds    x4,  x4,  x21
    adcs    x5,  x5,  x22
    adc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #448]
    mul     x9,  x18, x7
    umulh   x10, x18, x7
    adds    x4,  x4,  x9
    adcs    x5,  x5,  x10
    adc     x6,  x6,  xzr
    mul     x9,  x18, x8
    umulh   x10, x18, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #400]
    mul     x9,  x15, x7
    umulh   x10, x15, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x15, x8
    umulh   x10, x15, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x1, #432]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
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
    add     x6,  x23, x11, lsr #1
    ldp     x7,  x8,  [x24, #0]
    mul     x4,  x15, x7
    umulh   x5,  x15, x7
    adds    x4,  x4,  x21
    adcs    x5,  x5,  x22
    adc     x6,  x6,  xzr
    mul     x9,  x15, x8
    umulh   x10, x15, x8
    adds    x5,  x5,  x9
    adc     x6,  x6,  x10
    ldp     x7,  x8,  [x24, #16]
    mul     x9,  x16, x7
    umulh   x10, x16, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x16, x8
    umulh   x10, x16, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x24, #32]
    mul     x9,  x17, x7
    umulh   x10, x17, x7
    subs    x4,  x4,  x9
    sbcs    x5,  x5,  x10
    sbc     x6,  x6,  xzr
    mul     x9,  x17, x8
    umulh   x10, x17, x8
    subs    x5,  x5,  x9
    sbc     x6,  x6,  x10
    ldp     x7,  x8,  [x24, #48]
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
    stp     x4,  x5,  [x2, #96]
    add     x0,  x0,  #64
    add     x2,  x2,  #112
    subs    x3,  x3,  #1
    b.ne    L_fwd_loop
    ldp     x23, x24, [sp, #32]
    ldp     x21, x22, [sp, #16]
    ldp     x19, x20, [sp, #0]
    add     sp,  sp,  #48
L_fwd_ret:
    ret
