// Audited Pure Scalar ARMv8.0-A Auxiliary Kernels for orbit-r16max-k6-h4-v2:
//   1. _pw_mul_122_loop_asm          (32 insns: Proth-122 lazy Mont pointwise mul)
//   2. _pw_ratmerge_direct_loop_asm  (52 insns: Single-reduce direct ratmerge fN = fN1*fD2 + fN2*fD1)
//   3. _hash_p167_k6_pack32_loop_asm (1-Modulus P167=2^167-135 (56,56,55) k=6 + 32B pack, 391 insns)
//   4. _part_32b_hist_scatter_asm    (16 insns: H(4, 4096) 12-bit Histogram + Pointer-Scatter)
//   5. _radix32_pass_asm             (19 insns: 16-bit LSD radix sort pass on 32B records)
//   6. _bulk_copy_128b_asm           (8x-unrolled ldp/stp bulk transfer: 2.25 insns/word TX+RX)
// Zero SIMD/NEON, zero mid-function alignment NOPs.

.text
.p2align 4
.globl _pw_mul_122_loop_asm
_pw_mul_122_loop_asm:
    cbz     x3, L_pw_ret
L_pw_loop:
    ldp     x5,  x6,  [x0], #16
    ldp     x7,  x8,  [x1], #16
    mul     x15, x5, x7
    umulh   x16, x5, x7
    mul     x9, x6, x8
    umulh   x10, x6, x8
    mul     x11, x5, x8
    umulh   x12, x5, x8
    mul     x13, x6, x7
    umulh   x14, x6, x7
    adds    x16, x16, x11
    adcs    x9, x9, x12
    adc     x10, x10, xzr
    adds    x16, x16, x13
    adcs    x9, x9, x14
    adc     x10, x10, xzr
    neg     x11, x15
    mul     x12, x11, x4
    umulh   x13, x11, x4
    cmp     x15, #1
    adcs    x16, x16, x12
    adcs    x9, x9, x13
    adc     x10, x10, xzr
    neg     x11, x16
    mul     x12, x11, x4
    umulh   x13, x11, x4
    cmp     x16, #1
    adcs    x9, x9, x12
    adc     x10, x10, x13
    stp     x9,  x10, [x2], #16
    subs    x3,  x3,  #1
    b.ne    L_pw_loop
L_pw_ret:
    ret

.globl _pw_ratmerge_direct_loop_asm
_pw_ratmerge_direct_loop_asm:
    cbz     x5, L_rm_ret
    sub     sp, sp, #16
    stp     x19, x20, [sp, #0]
L_rm_loop:
    ldp     x7,  x8,  [x0], #16
    ldp     x9,  x10, [x1], #16
    mul     x15, x7,  x9
    umulh   x16, x7,  x9
    mul     x19, x8,  x10
    umulh   x20, x8,  x10
    mul     x11, x7,  x10
    umulh   x12, x7,  x10
    mul     x13, x8,  x9
    umulh   x14, x8,  x9
    adds    x16, x16, x11
    adcs    x19, x19, x12
    adc     x20, x20, xzr
    adds    x16, x16, x13
    adcs    x19, x19, x14
    adc     x20, x20, xzr
    ldp     x7,  x8,  [x2], #16
    ldp     x9,  x10, [x3], #16
    mul     x11, x7,  x9
    umulh   x12, x7,  x9
    mul     x13, x8,  x10
    umulh   x14, x8,  x10
    adds    x15, x15, x11
    adcs    x16, x16, x12
    adcs    x19, x19, x13
    adc     x20, x20, x14
    mul     x11, x7,  x10
    umulh   x12, x7,  x10
    mul     x13, x8,  x9
    umulh   x14, x8,  x9
    adds    x16, x16, x11
    adcs    x19, x19, x12
    adc     x20, x20, xzr
    adds    x16, x16, x13
    adcs    x19, x19, x14
    adc     x20, x20, xzr
    neg     x11, x15
    mul     x12, x11, x6
    umulh   x13, x11, x6
    cmp     x15, #1
    adcs    x16, x16, x12
    adcs    x19, x19, x13
    adc     x20, x20, xzr
    neg     x11, x16
    mul     x12, x11, x6
    umulh   x13, x11, x6
    cmp     x16, #1
    adcs    x19, x19, x12
    adc     x20, x20, x13
    stp     x19, x20, [x4], #16
    subs    x5,  x5,  #1
    b.ne    L_rm_loop
    ldp     x19, x20, [sp, #0]
    add     sp, sp, #16
L_rm_ret:
    ret

// Standalone 1-Modulus P_167 = 2^167 - 135 (k=6, deg-5 Horner in (56,56,55) 270*b2 limbs) + 32B pack
// Key layout (208B): a1 (24B), a2 (24B), c5..c0 in (56,56,55) (144B), [C192=135<<25, 270] (16B)
.globl _hash_p167_k6_pack32_loop_asm
_hash_p167_k6_pack32_loop_asm:
    cbz     x3, L_hp_ret
    sub     sp, sp, #64
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
L_hp_loop:
    ldp     x19, x20, [x0, #0]
    ldp     x21, x22, [x0, #16]
    ldp     x23, x24, [x0, #32]
    ldp     x12, x13, [x1, #0]
    ldr     x14, [x1, #16]
    ldp     x15, x16, [x1, #24]
    ldr     x17, [x1, #40]
    mul     x6, x21, x12
    umulh   x7, x21, x12
    adds    x6, x6, x19
    adcs    x7, x7, x20
    adc     x8, xzr, xzr
    mul     x25, x23, x15
    umulh   x26, x23, x15
    adds    x6, x6, x25
    adcs    x7, x7, x26
    adc     x8, x8, xzr
    mul     x25, x21, x13
    umulh   x26, x21, x13
    adds    x7, x7, x25
    adcs    x8, x8, x26
    adc     x9, xzr, xzr
    mul     x25, x22, x12
    umulh   x26, x22, x12
    adds    x7, x7, x25
    adcs    x8, x8, x26
    adc     x9, x9, xzr
    mul     x25, x23, x16
    umulh   x26, x23, x16
    adds    x7, x7, x25
    adcs    x8, x8, x26
    adc     x9, x9, xzr
    mul     x25, x24, x15
    umulh   x26, x24, x15
    adds    x7, x7, x25
    adcs    x8, x8, x26
    adc     x9, x9, xzr
    mul     x25, x21, x14
    umulh   x26, x21, x14
    adds    x8, x8, x25
    adcs    x9, x9, x26
    adc     x10, xzr, xzr
    mul     x25, x22, x13
    umulh   x26, x22, x13
    adds    x8, x8, x25
    adcs    x9, x9, x26
    adc     x10, x10, xzr
    mul     x25, x23, x17
    umulh   x26, x23, x17
    adds    x8, x8, x25
    adcs    x9, x9, x26
    adc     x10, x10, xzr
    mul     x25, x24, x16
    umulh   x26, x24, x16
    adds    x8, x8, x25
    adcs    x9, x9, x26
    adc     x10, x10, xzr
    mul     x25, x22, x14
    umulh   x26, x22, x14
    adds    x9, x9, x25
    adc     x10, x10, x26
    mul     x25, x24, x17
    umulh   x26, x24, x17
    adds    x9, x9, x25
    adc     x10, x10, x26
    ldp     x17, x26, [x1, #192]
    mul     x15, x9, x17
    umulh   x16, x9, x17
    adds    x6, x6, x15
    adcs    x7, x7, x16
    adc     x8, x8, xzr
    mul     x15, x10, x17
    umulh   x16, x10, x17
    adds    x7, x7, x15
    adcs    x8, x8, x16
    adc     x9, xzr, xzr
    extr    x15, x9, x8, #39
    and     x8, x8, #0x7fffffffff
    lsr     x17, x26, #1
    mul     x15, x15, x17
    adds    x6, x6, x15
    adcs    x7, x7, xzr
    adc     x8, x8, xzr
    and     x22, x6, #0x00ffffffffffffff
    extr    x23, x7, x6, #56
    and     x23, x23, #0x00ffffffffffffff
    extr    x24, x8, x7, #48
    mul     x25, x24, x26
    ldp     x19, x20, [x1, #48]
    ldr     x21, [x1, #64]
    mul     x12, x21, x26
    mul     x6, x19, x22
    umulh   x7, x19, x22
    mul     x13, x20, x25
    umulh   x14, x20, x25
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x13, x12, x23
    umulh   x14, x12, x23
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x8, x19, x23
    umulh   x9, x19, x23
    mul     x13, x20, x22
    umulh   x14, x20, x22
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x13, x21, x25
    umulh   x14, x21, x25
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x10, x19, x24
    umulh   x11, x19, x24
    mul     x13, x20, x23
    umulh   x14, x20, x23
    adds    x10, x10, x13
    adc     x11, x11, x14
    mul     x13, x21, x22
    umulh   x14, x21, x22
    adds    x10, x10, x13
    adc     x11, x11, x14
    ldp     x13, x14, [x1, #72]
    ldr     x15, [x1, #88]
    extr    x16, x7, x6, #56
    lsr     x7, x7, #56
    and     x19, x6, #0x00ffffffffffffff
    adds    x8, x8, x16
    adc     x9, x9, x7
    extr    x16, x9, x8, #56
    and     x20, x8, #0x00ffffffffffffff
    add     x16, x16, x15
    adds    x10, x10, x16
    adc     x11, x11, xzr
    extr    x16, x11, x10, #55
    and     x21, x10, #0x007fffffffffffff
    add     x19, x19, x13
    mul     x6, x16, x17
    umulh   x7, x16, x17
    adds    x19, x19, x6
    adc     x7, x7, xzr
    extr    x6, x7, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x14
    add     x20, x20, x6
    mul     x12, x21, x26
    mul     x6, x19, x22
    umulh   x7, x19, x22
    mul     x13, x20, x25
    umulh   x14, x20, x25
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x13, x12, x23
    umulh   x14, x12, x23
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x8, x19, x23
    umulh   x9, x19, x23
    mul     x13, x20, x22
    umulh   x14, x20, x22
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x13, x21, x25
    umulh   x14, x21, x25
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x10, x19, x24
    umulh   x11, x19, x24
    mul     x13, x20, x23
    umulh   x14, x20, x23
    adds    x10, x10, x13
    adc     x11, x11, x14
    mul     x13, x21, x22
    umulh   x14, x21, x22
    adds    x10, x10, x13
    adc     x11, x11, x14
    ldp     x13, x14, [x1, #96]
    ldr     x15, [x1, #112]
    extr    x16, x7, x6, #56
    lsr     x7, x7, #56
    and     x19, x6, #0x00ffffffffffffff
    adds    x8, x8, x16
    adc     x9, x9, x7
    extr    x16, x9, x8, #56
    and     x20, x8, #0x00ffffffffffffff
    add     x16, x16, x15
    adds    x10, x10, x16
    adc     x11, x11, xzr
    extr    x16, x11, x10, #55
    and     x21, x10, #0x007fffffffffffff
    add     x19, x19, x13
    mul     x6, x16, x17
    umulh   x7, x16, x17
    adds    x19, x19, x6
    adc     x7, x7, xzr
    extr    x6, x7, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x14
    add     x20, x20, x6
    mul     x12, x21, x26
    mul     x6, x19, x22
    umulh   x7, x19, x22
    mul     x13, x20, x25
    umulh   x14, x20, x25
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x13, x12, x23
    umulh   x14, x12, x23
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x8, x19, x23
    umulh   x9, x19, x23
    mul     x13, x20, x22
    umulh   x14, x20, x22
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x13, x21, x25
    umulh   x14, x21, x25
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x10, x19, x24
    umulh   x11, x19, x24
    mul     x13, x20, x23
    umulh   x14, x20, x23
    adds    x10, x10, x13
    adc     x11, x11, x14
    mul     x13, x21, x22
    umulh   x14, x21, x22
    adds    x10, x10, x13
    adc     x11, x11, x14
    ldp     x13, x14, [x1, #120]
    ldr     x15, [x1, #136]
    extr    x16, x7, x6, #56
    lsr     x7, x7, #56
    and     x19, x6, #0x00ffffffffffffff
    adds    x8, x8, x16
    adc     x9, x9, x7
    extr    x16, x9, x8, #56
    and     x20, x8, #0x00ffffffffffffff
    add     x16, x16, x15
    adds    x10, x10, x16
    adc     x11, x11, xzr
    extr    x16, x11, x10, #55
    and     x21, x10, #0x007fffffffffffff
    add     x19, x19, x13
    mul     x6, x16, x17
    umulh   x7, x16, x17
    adds    x19, x19, x6
    adc     x7, x7, xzr
    extr    x6, x7, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x14
    add     x20, x20, x6
    mul     x12, x21, x26
    mul     x6, x19, x22
    umulh   x7, x19, x22
    mul     x13, x20, x25
    umulh   x14, x20, x25
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x13, x12, x23
    umulh   x14, x12, x23
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x8, x19, x23
    umulh   x9, x19, x23
    mul     x13, x20, x22
    umulh   x14, x20, x22
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x13, x21, x25
    umulh   x14, x21, x25
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x10, x19, x24
    umulh   x11, x19, x24
    mul     x13, x20, x23
    umulh   x14, x20, x23
    adds    x10, x10, x13
    adc     x11, x11, x14
    mul     x13, x21, x22
    umulh   x14, x21, x22
    adds    x10, x10, x13
    adc     x11, x11, x14
    ldp     x13, x14, [x1, #144]
    ldr     x15, [x1, #160]
    extr    x16, x7, x6, #56
    lsr     x7, x7, #56
    and     x19, x6, #0x00ffffffffffffff
    adds    x8, x8, x16
    adc     x9, x9, x7
    extr    x16, x9, x8, #56
    and     x20, x8, #0x00ffffffffffffff
    add     x16, x16, x15
    adds    x10, x10, x16
    adc     x11, x11, xzr
    extr    x16, x11, x10, #55
    and     x21, x10, #0x007fffffffffffff
    add     x19, x19, x13
    mul     x6, x16, x17
    umulh   x7, x16, x17
    adds    x19, x19, x6
    adc     x7, x7, xzr
    extr    x6, x7, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x14
    add     x20, x20, x6
    mul     x12, x21, x26
    mul     x6, x19, x22
    umulh   x7, x19, x22
    mul     x13, x20, x25
    umulh   x14, x20, x25
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x13, x12, x23
    umulh   x14, x12, x23
    adds    x6, x6, x13
    adc     x7, x7, x14
    mul     x8, x19, x23
    umulh   x9, x19, x23
    mul     x13, x20, x22
    umulh   x14, x20, x22
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x13, x21, x25
    umulh   x14, x21, x25
    adds    x8, x8, x13
    adc     x9, x9, x14
    mul     x10, x19, x24
    umulh   x11, x19, x24
    mul     x13, x20, x23
    umulh   x14, x20, x23
    adds    x10, x10, x13
    adc     x11, x11, x14
    mul     x13, x21, x22
    umulh   x14, x21, x22
    adds    x10, x10, x13
    adc     x11, x11, x14
    ldp     x13, x14, [x1, #168]
    ldr     x15, [x1, #184]
    extr    x16, x7, x6, #56
    lsr     x7, x7, #56
    and     x19, x6, #0x00ffffffffffffff
    adds    x8, x8, x16
    adc     x9, x9, x7
    extr    x16, x9, x8, #56
    and     x20, x8, #0x00ffffffffffffff
    add     x16, x16, x15
    adds    x10, x10, x16
    adc     x11, x11, xzr
    extr    x16, x11, x10, #55
    and     x21, x10, #0x007fffffffffffff
    add     x19, x19, x13
    mul     x6, x16, x17
    umulh   x7, x16, x17
    adds    x19, x19, x6
    adc     x7, x7, xzr
    extr    x6, x7, x19, #56
    and     x19, x19, #0x00ffffffffffffff
    add     x20, x20, x14
    add     x20, x20, x6
    orr     x6, x19, x20, lsl #56
    lsr     x7, x20, #8
    lsr     x8, x21, #16
    adds    x7, x7, x21, lsl #48
    adc     x8, x8, xzr
    lsr     x12, x8, #39
    and     x8, x8, #0x7fffffffff
    mul     x12, x12, x17
    adds    x6, x6, x12
    adcs    x7, x7, xzr
    adc     x8, x8, xzr
    adds    x9, x6, #135
    adcs    x10, x7, xzr
    adc     x11, x8, xzr
    lsr     x12, x11, #39
    cmp     x12, #0
    and     x11, x11, #0x7fffffffff
    csel    x19, x9, x6, ne
    csel    x20, x10, x7, ne
    csel    x21, x11, x8, ne
    orr     x21, x21, x4, lsl #39
    extr    x22, x5, x4, #25
    orr     x22, x22, #0x8000000000000000
    stp     x19, x20, [x2, #0]
    stp     x21, x22, [x2, #16]
    adds    x4, x4, #1
    adc     x5, x5, xzr
    add     x0, x0, #64
    add     x2, x2, #32
    subs    x3, x3, #1
    b.ne    L_hp_loop
    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    add     sp, sp, #64
L_hp_ret:
    ret

.globl _part_32b_hist_scatter_asm
_part_32b_hist_scatter_asm:
    cbz     x1, L_part_ret
    mov     x5,  x0
    mov     x6,  x1
L_part_hist_loop:
    ldr     x7,  [x5], #32
    and     x7,  x7,  #0xfff
    ldr     x8,  [x3, x7, lsl #3]
    add     x8,  x8,  #1
    str     x8,  [x3, x7, lsl #3]
    subs    x6,  x6,  #1
    b.ne    L_part_hist_loop
L_part_scat_loop:
    ldp     x7,  x8,  [x0], #32
    ldp     x9,  x10, [x0, #-16]
    and     x11, x7,  #0xfff
    ldr     x12, [x4, x11, lsl #3]
    stp     x7,  x8,  [x12], #32
    stp     x9,  x10, [x12, #-16]
    str     x12, [x4, x11, lsl #3]
    subs    x1,  x1,  #1
    b.ne    L_part_scat_loop
L_part_ret:
    ret

.globl _radix32_pass_asm
_radix32_pass_asm:
    cbz     x1, L_rad_ret
    mov     x5,  x0
    mov     x6,  x1
L_rad_hist_loop:
    ldr     x7,  [x5, #8]
    add     x5,  x5,  #32
    lsr     x7,  x7,  #16
    and     x7,  x7,  #0xffff
    ldr     x8,  [x2, x7, lsl #3]
    add     x8,  x8,  #1
    str     x8,  [x2, x7, lsl #3]
    subs    x6,  x6,  #1
    b.ne    L_rad_hist_loop
L_rad_scat_loop:
    ldp     x7,  x8,  [x0], #32
    ldp     x9,  x10, [x0, #-16]
    lsr     x11, x8,  #16
    and     x11, x11, #0xffff
    ldr     x12, [x3, x11, lsl #3]
    stp     x7,  x8,  [x12], #32
    stp     x9,  x10, [x12, #-16]
    str     x12, [x3, x11, lsl #3]
    subs    x1,  x1,  #1
    b.ne    L_rad_scat_loop
L_rad_ret:
    ret

.globl _bulk_copy_128b_asm
_bulk_copy_128b_asm:
    cbz     x2, L_bc_ret
L_bc_loop:
    ldp     x3,  x4,  [x1], #128
    ldp     x5,  x6,  [x1, #-112]
    ldp     x7,  x8,  [x1, #-96]
    ldp     x9,  x10, [x1, #-80]
    ldp     x11, x12, [x1, #-64]
    ldp     x13, x14, [x1, #-48]
    ldp     x15, x16, [x1, #-32]
    ldp     x17, x18, [x1, #-16]
    stp     x3,  x4,  [x0], #128
    stp     x5,  x6,  [x0, #-112]
    stp     x7,  x8,  [x0, #-96]
    stp     x9,  x10, [x0, #-80]
    stp     x11, x12, [x0, #-64]
    stp     x13, x14, [x0, #-48]
    stp     x15, x16, [x0, #-32]
    stp     x17, x18, [x0, #-16]
    subs    x2,  x2,  #1
    b.ne    L_bc_loop
L_bc_ret:
    ret

.globl _merge_scan32_asm
_merge_scan32_asm:
    mov     x11, #0
    cbz     x1,  L_ms_ret
    mov     x12, #0
    mov     x13, #0x8000000000000000
    mov     x9,  x0
L_ms_loop:
    ldp     x4,  x5,  [x0], #32
    ldp     x10, x7,  [x0, #-16]
    lsr     x8,  x7,  #63
    cbz     x8,  L_ms_next
    and     x14, x5,  #0xffffffff
    cmp     x4,  x12
    b.ne    L_ms_new
    cmp     x14, x13
    b.ne    L_ms_new
    and     x6,  x10, #0x7fffffffff
    sub     x15, x0,  #32
    sub     x16, x9,  #32
L_ms_emit:
    cbz     x3,  L_ms_next
    ldr     x8,  [x16, #8]
    cmp     x8,  x5
    b.ne    L_ms_emit_next
    ldp     x17, x18, [x16, #16]
    lsr     x8,  x18, #63
    cbz     x8,  L_ms_emit_next
    and     x8,  x17, #0x7fffffffff
    cmp     x8,  x6
    b.ne    L_ms_emit_next
    stp     x17, x18, [x2], #16
    stp     x10, x7,  [x2], #16
    add     x11, x11, #1
    sub     x3,  x3,  #1
L_ms_emit_next:
    add     x16, x16, #32
    cmp     x16, x15
    b.ne    L_ms_emit
    subs    x1,  x1,  #1
    b.ne    L_ms_loop
    mov     x0,  x11
    ret
L_ms_new:
    mov     x12, x4
    mov     x13, x14
    mov     x9,  x0
L_ms_next:
    subs    x1,  x1,  #1
    b.ne    L_ms_loop
L_ms_ret:
    mov     x0,  x11
    ret

.globl _res_overlap_add_asm
_res_overlap_add_asm:
    cbz     x2, L_roa_ret
L_roa_loop:
    ldp     x4,  x5,  [x0]
    ldp     x6,  x7,  [x1], #16
    adds    x4,  x4,  x6
    adc     x5,  x5,  x7
    stp     x4,  x5,  [x0], #16
    subs    x2,  x2,  #1
    b.ne    L_roa_loop
L_roa_ret:
    ret

.globl _radix32_pass_w0_hi16_asm
_radix32_pass_w0_hi16_asm:
    cbz     x1, L__radix32_pass_w0_hi16_asm_r
    mov     x5,  x0
    mov     x6,  x1
L__radix32_pass_w0_hi16_asm_h:
    ldr     x7,  [x5, #0]
    add     x5,  x5,  #32
    lsr     x7,  x7,  #48
    ldr     x8,  [x2, x7, lsl #3]
    add     x8,  x8,  #1
    str     x8,  [x2, x7, lsl #3]
    subs    x6,  x6,  #1
    b.ne    L__radix32_pass_w0_hi16_asm_h
L__radix32_pass_w0_hi16_asm_s:
    ldp     x7,  x8,  [x0], #32
    ldp     x9,  x10, [x0, #-16]
    lsr     x11, x7, #48
    ldr     x12, [x3, x11, lsl #3]
    stp     x7,  x8,  [x12], #32
    stp     x9,  x10, [x12, #-16]
    str     x12, [x3, x11, lsl #3]
    subs    x1,  x1,  #1
    b.ne    L__radix32_pass_w0_hi16_asm_s
L__radix32_pass_w0_hi16_asm_r:
    ret

.globl _radix32_pass_w1_lo16_asm
_radix32_pass_w1_lo16_asm:
    cbz     x1, L__radix32_pass_w1_lo16_asm_r
    mov     x5,  x0
    mov     x6,  x1
L__radix32_pass_w1_lo16_asm_h:
    ldr     x7,  [x5, #8]
    add     x5,  x5,  #32
    and     x7,  x7,  #0xffff
    ldr     x8,  [x2, x7, lsl #3]
    add     x8,  x8,  #1
    str     x8,  [x2, x7, lsl #3]
    subs    x6,  x6,  #1
    b.ne    L__radix32_pass_w1_lo16_asm_h
L__radix32_pass_w1_lo16_asm_s:
    ldp     x7,  x8,  [x0], #32
    ldp     x9,  x10, [x0, #-16]
    and     x11, x8, #0xffff
    ldr     x12, [x3, x11, lsl #3]
    stp     x7,  x8,  [x12], #32
    stp     x9,  x10, [x12, #-16]
    str     x12, [x3, x11, lsl #3]
    subs    x1,  x1,  #1
    b.ne    L__radix32_pass_w1_lo16_asm_s
L__radix32_pass_w1_lo16_asm_r:
    ret

.globl _radix32_pass_w1_mid16_asm
_radix32_pass_w1_mid16_asm:
    cbz     x1, L__radix32_pass_w1_mid16_asm_r
    mov     x5,  x0
    mov     x6,  x1
L__radix32_pass_w1_mid16_asm_h:
    ldr     x7,  [x5, #8]
    add     x5,  x5,  #32
    lsr     x7,  x7,  #16
    and     x7,  x7,  #0xffff
    ldr     x8,  [x2, x7, lsl #3]
    add     x8,  x8,  #1
    str     x8,  [x2, x7, lsl #3]
    subs    x6,  x6,  #1
    b.ne    L__radix32_pass_w1_mid16_asm_h
L__radix32_pass_w1_mid16_asm_s:
    ldp     x7,  x8,  [x0], #32
    ldp     x9,  x10, [x0, #-16]
    lsr     x11, x8, #16
    and     x11, x11, #0xffff
    ldr     x12, [x3, x11, lsl #3]
    stp     x7,  x8,  [x12], #32
    stp     x9,  x10, [x12, #-16]
    str     x12, [x3, x11, lsl #3]
    subs    x1,  x1,  #1
    b.ne    L__radix32_pass_w1_mid16_asm_s
L__radix32_pass_w1_mid16_asm_r:
    ret

.globl _bulk_copy_256b_asm
_bulk_copy_256b_asm:
    cbz     x2, L_bc256_ret
L_bc256_loop:
    ldp     x3,  x4,  [x1], #128
    ldp     x5,  x6,  [x1, #-112]
    ldp     x7,  x8,  [x1, #-96]
    ldp     x9,  x10, [x1, #-80]
    ldp     x11, x12, [x1, #-64]
    ldp     x13, x14, [x1, #-48]
    ldp     x15, x16, [x1, #-32]
    ldp     x17, x18, [x1, #-16]
    stp     x3,  x4,  [x0], #128
    stp     x5,  x6,  [x0, #-112]
    stp     x7,  x8,  [x0, #-96]
    stp     x9,  x10, [x0, #-80]
    stp     x11, x12, [x0, #-64]
    stp     x13, x14, [x0, #-48]
    stp     x15, x16, [x0, #-32]
    stp     x17, x18, [x0, #-16]
    ldp     x3,  x4,  [x1], #128
    ldp     x5,  x6,  [x1, #-112]
    ldp     x7,  x8,  [x1, #-96]
    ldp     x9,  x10, [x1, #-80]
    ldp     x11, x12, [x1, #-64]
    ldp     x13, x14, [x1, #-48]
    ldp     x15, x16, [x1, #-32]
    ldp     x17, x18, [x1, #-16]
    stp     x3,  x4,  [x0], #128
    stp     x5,  x6,  [x0, #-112]
    stp     x7,  x8,  [x0, #-96]
    stp     x9,  x10, [x0, #-80]
    stp     x11, x12, [x0, #-64]
    stp     x13, x14, [x0, #-48]
    stp     x15, x16, [x0, #-32]
    stp     x17, x18, [x0, #-16]
    subs    x2,  x2,  #1
    b.ne    L_bc256_loop
L_bc256_ret:
    ret

.globl _bulk_copy_512b_asm
_bulk_copy_512b_asm:
    cbz     x2, L_bc512_ret
L_bc512_loop:
    ldp     x3,  x4,  [x1], #128
    ldp     x5,  x6,  [x1, #-112]
    ldp     x7,  x8,  [x1, #-96]
    ldp     x9,  x10, [x1, #-80]
    ldp     x11, x12, [x1, #-64]
    ldp     x13, x14, [x1, #-48]
    ldp     x15, x16, [x1, #-32]
    ldp     x17, x18, [x1, #-16]
    stp     x3,  x4,  [x0], #128
    stp     x5,  x6,  [x0, #-112]
    stp     x7,  x8,  [x0, #-96]
    stp     x9,  x10, [x0, #-80]
    stp     x11, x12, [x0, #-64]
    stp     x13, x14, [x0, #-48]
    stp     x15, x16, [x0, #-32]
    stp     x17, x18, [x0, #-16]
    ldp     x3,  x4,  [x1], #128
    ldp     x5,  x6,  [x1, #-112]
    ldp     x7,  x8,  [x1, #-96]
    ldp     x9,  x10, [x1, #-80]
    ldp     x11, x12, [x1, #-64]
    ldp     x13, x14, [x1, #-48]
    ldp     x15, x16, [x1, #-32]
    ldp     x17, x18, [x1, #-16]
    stp     x3,  x4,  [x0], #128
    stp     x5,  x6,  [x0, #-112]
    stp     x7,  x8,  [x0, #-96]
    stp     x9,  x10, [x0, #-80]
    stp     x11, x12, [x0, #-64]
    stp     x13, x14, [x0, #-48]
    stp     x15, x16, [x0, #-32]
    stp     x17, x18, [x0, #-16]
    ldp     x3,  x4,  [x1], #128
    ldp     x5,  x6,  [x1, #-112]
    ldp     x7,  x8,  [x1, #-96]
    ldp     x9,  x10, [x1, #-80]
    ldp     x11, x12, [x1, #-64]
    ldp     x13, x14, [x1, #-48]
    ldp     x15, x16, [x1, #-32]
    ldp     x17, x18, [x1, #-16]
    stp     x3,  x4,  [x0], #128
    stp     x5,  x6,  [x0, #-112]
    stp     x7,  x8,  [x0, #-96]
    stp     x9,  x10, [x0, #-80]
    stp     x11, x12, [x0, #-64]
    stp     x13, x14, [x0, #-48]
    stp     x15, x16, [x0, #-32]
    stp     x17, x18, [x0, #-16]
    ldp     x3,  x4,  [x1], #128
    ldp     x5,  x6,  [x1, #-112]
    ldp     x7,  x8,  [x1, #-96]
    ldp     x9,  x10, [x1, #-80]
    ldp     x11, x12, [x1, #-64]
    ldp     x13, x14, [x1, #-48]
    ldp     x15, x16, [x1, #-32]
    ldp     x17, x18, [x1, #-16]
    stp     x3,  x4,  [x0], #128
    stp     x5,  x6,  [x0, #-112]
    stp     x7,  x8,  [x0, #-96]
    stp     x9,  x10, [x0, #-80]
    stp     x11, x12, [x0, #-64]
    stp     x13, x14, [x0, #-48]
    stp     x15, x16, [x0, #-32]
    stp     x17, x18, [x0, #-16]
    subs    x2,  x2,  #1
    b.ne    L_bc512_loop
L_bc512_ret:
    ret
