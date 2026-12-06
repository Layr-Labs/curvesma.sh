.text
.p2align 2
.globl gfp_mul_p256
gfp_mul_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x2, #0]
    ldp x9, x10, [x2, #16]
    mul x11, x3, x7
    umulh x12, x3, x7
    mul x20, x4, x7
    umulh x13, x4, x7
    adds x12, x12, x20
    mul x20, x5, x7
    umulh x14, x5, x7
    adcs x13, x13, x20
    mul x20, x6, x7
    umulh x15, x6, x7
    adcs x14, x14, x20
    adc x15, x15, xzr
    mul x20, x3, x8
    adds x12, x12, x20
    mul x20, x4, x8
    adcs x13, x13, x20
    mul x20, x5, x8
    adcs x14, x14, x20
    mul x20, x6, x8
    adcs x15, x15, x20
    adc x16, xzr, xzr
    umulh x20, x3, x8
    adds x13, x13, x20
    umulh x20, x4, x8
    adcs x14, x14, x20
    umulh x20, x5, x8
    adcs x15, x15, x20
    umulh x20, x6, x8
    adc x16, x16, x20
    mul x20, x3, x9
    adds x13, x13, x20
    mul x20, x4, x9
    adcs x14, x14, x20
    mul x20, x5, x9
    adcs x15, x15, x20
    mul x20, x6, x9
    adcs x16, x16, x20
    adc x17, xzr, xzr
    umulh x20, x3, x9
    adds x14, x14, x20
    umulh x20, x4, x9
    adcs x15, x15, x20
    umulh x20, x5, x9
    adcs x16, x16, x20
    umulh x20, x6, x9
    adc x17, x17, x20
    mul x20, x3, x10
    adds x14, x14, x20
    mul x20, x4, x10
    adcs x15, x15, x20
    mul x20, x5, x10
    adcs x16, x16, x20
    mul x20, x6, x10
    adcs x17, x17, x20
    adc x19, xzr, xzr
    umulh x20, x3, x10
    adds x15, x15, x20
    umulh x20, x4, x10
    adcs x16, x16, x20
    umulh x20, x5, x10
    adcs x17, x17, x20
    umulh x20, x6, x10
    adc x19, x19, x20
    adds x12, x12, x11, lsl #32
    extr x3, x12, x11, #32
    adcs x13, x13, x3
    extr x4, x13, x12, #32
    adcs x14, x14, x4
    adcs x5, x11, x12
    adcs x6, x12, x13
    adcs x7, x13, xzr
    adc x8, xzr, xzr
    subs x14, x14, x11, lsl #32
    sbcs x5, x5, x3
    sbcs x6, x6, x4
    sbcs x7, x7, xzr
    sbc x8, x8, xzr
    adds x14, x14, x11
    extr x9, x14, x13, #32
    lsr x10, x14, #32
    adcs x5, x5, x9
    adcs x6, x6, x10
    adcs x7, x7, x14
    adc x8, x8, x14
    subs x3, x7, x9
    sbc x4, x8, x10
    adds x20, x5, x15
    adcs x21, x6, x16
    adcs x22, x3, x17
    adcs x23, x4, x19
    adc x11, xzr, xzr
    orr x12, xzr, #0xFFFFFFFF
    orr x13, xzr, #0xFFFFFFFF00000001
    adds x3, x20, #1
    sbcs x4, x21, x12
    sbcs x5, x22, xzr
    sbcs x6, x23, x13
    sbcs x11, x11, xzr
    csel x20, x3, x20, cs
    csel x21, x4, x21, cs
    csel x22, x5, x22, cs
    csel x23, x6, x23, cs
    stp x20, x21, [x0, #0]
    stp x22, x23, [x0, #16]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
.globl gfp_sqr_p256
gfp_sqr_p256:
    stp x19, x20, [sp, #-48]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    mul x12, x3, x4
    umulh x13, x3, x4
    mul x20, x3, x5
    umulh x14, x3, x5
    adds x13, x13, x20
    mul x20, x3, x6
    umulh x15, x3, x6
    adcs x14, x14, x20
    mul x20, x4, x6
    umulh x16, x4, x6
    adcs x15, x15, x20
    mul x20, x5, x6
    umulh x17, x5, x6
    adcs x16, x16, x20
    adc x17, x17, xzr
    mul x20, x4, x5
    umulh x21, x4, x5
    adds x14, x14, x20
    adcs x15, x15, x21
    adcs x16, x16, xzr
    adc x17, x17, xzr
    adds x12, x12, x12
    adcs x13, x13, x13
    adcs x14, x14, x14
    adcs x15, x15, x15
    adcs x16, x16, x16
    adcs x17, x17, x17
    adc x19, xzr, xzr
    mul x11, x3, x3
    umulh x20, x3, x3
    mul x21, x4, x4
    adds x12, x12, x20
    adcs x13, x13, x21
    umulh x20, x4, x4
    mul x21, x5, x5
    adcs x14, x14, x20
    adcs x15, x15, x21
    umulh x20, x5, x5
    mul x21, x6, x6
    adcs x16, x16, x20
    adcs x17, x17, x21
    umulh x20, x6, x6
    adc x19, x19, x20
    adds x12, x12, x11, lsl #32
    extr x3, x12, x11, #32
    adcs x13, x13, x3
    extr x4, x13, x12, #32
    adcs x14, x14, x4
    adcs x5, x11, x12
    adcs x6, x12, x13
    adcs x7, x13, xzr
    adc x8, xzr, xzr
    subs x14, x14, x11, lsl #32
    sbcs x5, x5, x3
    sbcs x6, x6, x4
    sbcs x7, x7, xzr
    sbc x8, x8, xzr
    adds x14, x14, x11
    extr x9, x14, x13, #32
    lsr x10, x14, #32
    adcs x5, x5, x9
    adcs x6, x6, x10
    adcs x7, x7, x14
    adc x8, x8, x14
    subs x3, x7, x9
    sbc x4, x8, x10
    adds x20, x5, x15
    adcs x21, x6, x16
    adcs x22, x3, x17
    adcs x23, x4, x19
    adc x11, xzr, xzr
    orr x12, xzr, #0xFFFFFFFF
    orr x13, xzr, #0xFFFFFFFF00000001
    adds x3, x20, #1
    sbcs x4, x21, x12
    sbcs x5, x22, xzr
    sbcs x6, x23, x13
    sbcs x11, x11, xzr
    csel x20, x3, x20, cs
    csel x21, x4, x21, cs
    csel x22, x5, x22, cs
    csel x23, x6, x23, cs
    stp x20, x21, [x0, #0]
    stp x22, x23, [x0, #16]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #48
    ret
gfp_sqr_n_p256:
    stp x19, x20, [sp, #-32]!
    stp x21, x30, [sp, #16]
    mov x19, x0
    mov x20, x1
    mov x21, x2
L_sqn_loop:
    mov x0, x19
    mov x1, x20
    bl gfp_sqr_p256
    mov x20, x19
    subs x21, x21, #1
    b.ne L_sqn_loop
    ldp x21, x30, [sp, #16]
    ldp x19, x20, [sp], #32
    ret
.globl gfp_inv_p256
gfp_inv_p256:
    stp x19, x20, [sp, #-288]!
    stp x21, x30, [sp, #16]
    mov x19, x0
    ldp x2, x3, [x1, #0]
    ldp x4, x5, [x1, #16]
    orr x6, xzr, #0xFFFFFFFF
    orr x7, xzr, #0xFFFFFFFF00000001
    adds x8, x2, #1
    sbcs x9, x3, x6
    sbcs x10, x4, xzr
    sbcs x11, x5, x7
    csel x2, x8, x2, cs
    csel x3, x9, x3, cs
    csel x4, x10, x4, cs
    csel x5, x11, x5, cs
    add x20, sp, #256
    stp x2, x3, [x20, #0]
    stp x4, x5, [x20, #16]
    add x0, sp, #224
    mov x1, x20
    bl gfp_sqr_p256
    add x0, sp, #32
    add x1, sp, #224
    mov x2, x20
    bl gfp_mul_p256
    add x0, sp, #224
    add x1, sp, #32
    mov x2, #2
    bl gfp_sqr_n_p256
    add x0, sp, #64
    add x1, sp, #224
    add x2, sp, #32
    bl gfp_mul_p256
    add x0, sp, #224
    add x1, sp, #64
    mov x2, #4
    bl gfp_sqr_n_p256
    add x0, sp, #96
    add x1, sp, #224
    add x2, sp, #64
    bl gfp_mul_p256
    add x0, sp, #224
    add x1, sp, #96
    mov x2, #8
    bl gfp_sqr_n_p256
    add x0, sp, #128
    add x1, sp, #224
    add x2, sp, #96
    bl gfp_mul_p256
    add x0, sp, #224
    add x1, sp, #128
    mov x2, #16
    bl gfp_sqr_n_p256
    add x0, sp, #160
    add x1, sp, #224
    add x2, sp, #128
    bl gfp_mul_p256
    add x0, sp, #192
    add x1, sp, #160
    mov x2, #32
    bl gfp_sqr_n_p256
    add x0, sp, #192
    add x1, sp, #192
    mov x2, x20
    bl gfp_mul_p256
    add x0, sp, #192
    add x1, sp, #192
    mov x2, #128
    bl gfp_sqr_n_p256
    add x0, sp, #192
    add x1, sp, #192
    add x2, sp, #160
    bl gfp_mul_p256
    add x0, sp, #192
    add x1, sp, #192
    mov x2, #32
    bl gfp_sqr_n_p256
    add x0, sp, #192
    add x1, sp, #192
    add x2, sp, #160
    bl gfp_mul_p256
    add x0, sp, #192
    add x1, sp, #192
    mov x2, #16
    bl gfp_sqr_n_p256
    add x0, sp, #192
    add x1, sp, #192
    add x2, sp, #128
    bl gfp_mul_p256
    add x0, sp, #192
    add x1, sp, #192
    mov x2, #8
    bl gfp_sqr_n_p256
    add x0, sp, #192
    add x1, sp, #192
    add x2, sp, #96
    bl gfp_mul_p256
    add x0, sp, #192
    add x1, sp, #192
    mov x2, #4
    bl gfp_sqr_n_p256
    add x0, sp, #192
    add x1, sp, #192
    add x2, sp, #64
    bl gfp_mul_p256
    add x0, sp, #192
    add x1, sp, #192
    mov x2, #2
    bl gfp_sqr_n_p256
    add x0, sp, #192
    add x1, sp, #192
    add x2, sp, #32
    bl gfp_mul_p256
    add x0, sp, #192
    add x1, sp, #192
    mov x2, #2
    bl gfp_sqr_n_p256
    mov x0, x19
    add x1, sp, #192
    mov x2, x20
    bl gfp_mul_p256
    ldp x21, x30, [sp, #16]
    ldp x19, x20, [sp], #288
    ret
gfp_sub_mod_p:
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x2, #0]
    ldp x9, x10, [x2, #16]
    subs x3, x3, x7
    sbcs x4, x4, x8
    sbcs x5, x5, x9
    sbcs x6, x6, x10
    b.cs L_gsub_ok
    orr x11, xzr, #0xFFFFFFFF
    orr x12, xzr, #0xFFFFFFFF00000001
    subs x3, x3, #1
    adcs x4, x4, x11
    adcs x5, x5, xzr
    adc x6, x6, x12
L_gsub_ok:
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    ret
.globl ychain_batch_p256
ychain_batch_p256:
    stp x19, x20, [sp, #-80]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x29, x30, [sp, #64]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    mov x22, x3
    mov x23, #0
L_yc_fwd:
    lsl x24, x23, #6
    add x0, x21, x24
    add x1, x19, x24
    add x2, x20, x24
    bl gfp_sub_mod_p
    cbnz x23, L_yc_mul
L_yc_fwd_l0:
    ldp x4, x5, [x21, #0]
    ldp x6, x7, [x21, #16]
    stp x4, x5, [x21, #32]
    stp x6, x7, [x21, #48]
    b L_yc_fnext
L_yc_mul:
    add x0, x21, x24
    add x0, x0, #32
    sub x1, x0, #64
    add x2, x21, x24
    bl gfp_mul_p256
L_yc_fnext:
    add x23, x23, #1
    cmp x23, x22
    b.lo L_yc_fwd
L_yc_mid:
    lsl x25, x22, #6
    add x25, x21, x25
    sub x1, x25, #32
    mov x0, x25
    bl gfp_inv_p256
    sub x23, x22, #1
L_yc_bwd:
    lsl x24, x23, #6
    cbz x23, L_yc_last
L_yc_bwd_mul:
    add x0, x25, #32
    mov x1, x25
    add x2, x21, x24
    sub x2, x2, #32
    bl gfp_mul_p256
    mov x0, x25
    mov x1, x25
    add x2, x21, x24
    bl gfp_mul_p256
    b L_yc_add
L_yc_last:
    ldp x4, x5, [x25, #0]
    ldp x6, x7, [x25, #16]
    stp x4, x5, [x25, #32]
    stp x6, x7, [x25, #48]
L_yc_add:
    add x26, x20, x24
    add x0, x25, #96
    add x1, x19, x24
    add x1, x1, #32
    add x2, x26, #32
    bl gfp_sub_mod_p
    add x0, x25, #64
    add x1, x25, #96
    add x2, x25, #32
    bl gfp_mul_p256
    add x0, x25, #96
    add x1, x25, #64
    bl gfp_sqr_p256
    add x0, x25, #96
    add x1, x25, #96
    add x2, x19, x24
    bl gfp_sub_mod_p
    add x0, x25, #96
    add x1, x25, #96
    mov x2, x26
    bl gfp_sub_mod_p
    add x0, x25, #32
    mov x1, x26
    add x2, x25, #96
    bl gfp_sub_mod_p
    add x0, x25, #32
    add x1, x25, #64
    add x2, x25, #32
    bl gfp_mul_p256
    add x0, x19, x24
    add x0, x0, #32
    add x1, x25, #32
    add x2, x26, #32
    bl gfp_sub_mod_p
    add x0, x19, x24
    ldp x4, x5, [x25, #96]
    ldp x6, x7, [x25, #112]
    stp x4, x5, [x0, #0]
    stp x6, x7, [x0, #16]
    subs x23, x23, #1
    b.pl L_yc_bwd
L_yc_epi:
    ldp x29, x30, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #80
    ret
.globl yprep_frac256_p256
yprep_frac256_p256:
    stp x19, x20, [sp, #-80]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    ldp x4, x5, [x1, #0]
    ldp x6, x7, [x1, #16]
    mov x19, x4
    mov x20, x5
    mov x21, x6
    mov x22, x7
    mov x8, #0
    mov x9, #0
    mov x10, #0
    mov x11, #0
    mov x12, x4
    mov x13, x5
    mov x14, x6
    mov x15, x7
    mov x28, #9
L_yf_loop:
    adds x8, x8, x12
    adcs x9, x9, x13
    adcs x10, x10, x14
    adcs x11, x11, x15
    adc x23, xzr, xzr
    lsl x2, x12, #32
    extr x3, x13, x12, #32
    extr x4, x14, x13, #32
    extr x5, x15, x14, #32
    lsr x6, x15, #32
    adds x11, x11, x2
    adcs x23, x23, x3
    adcs x24, x4, xzr
    adcs x25, x5, xzr
    adc x26, x6, xzr
    subs x11, x11, x12
    sbcs x23, x23, x13
    sbcs x24, x24, x14
    sbcs x25, x25, x15
    sbc x26, x26, xzr
    subs x9, x9, x2
    sbcs x10, x10, x3
    sbcs x11, x11, x4
    sbcs x23, x23, x5
    sbcs x24, x24, x6
    sbcs x25, x25, xzr
    sbc x26, x26, xzr
    adds x19, x19, x23
    adcs x20, x20, x24
    adcs x21, x21, x25
    adc x22, x22, x26
    mov x12, x23
    mov x13, x24
    mov x14, x25
    mov x15, x26
    subs x28, x28, #1
    b.ne L_yf_loop
    orr x2, xzr, #0xFFFFFFFF
    orr x3, xzr, #0xFFFFFFFF00000001
    adds xzr, x8, #1
    sbcs xzr, x9, x2
    sbcs xzr, x10, xzr
    sbcs xzr, x11, x3
    b.cc L_yf_done
    adds x19, x19, #1
    adcs x20, x20, xzr
    adcs x21, x21, xzr
    adc x22, x22, xzr
L_yf_done:
    stp x19, x20, [x0, #0]
    stp x21, x22, [x0, #16]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #80
    ret
gfp_add_mod_p_canon:
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x2, #0]
    ldp x9, x10, [x2, #16]
    adds x3, x3, x7
    adcs x4, x4, x8
    adcs x5, x5, x9
    adcs x6, x6, x10
    adc x13, xzr, xzr
    orr x11, xzr, #0xFFFFFFFF
    orr x12, xzr, #0xFFFFFFFF00000001
    adds x7, x3, #1
    sbcs x8, x4, x11
    sbcs x9, x5, xzr
    sbcs x10, x6, x12
    sbcs x13, x13, xzr
    csel x3, x7, x3, cs
    csel x4, x8, x4, cs
    csel x5, x9, x5, cs
    csel x6, x10, x6, cs
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    ret
gfp_shl64_mod_p:
    ldp x2, x3, [x1, #0]
    ldp x4, x5, [x1, #16]
    lsl x6, x5, #32
    lsr x7, x5, #32
    adds x8, xzr, x5
    adcs x9, x2, xzr
    adcs x10, x3, xzr
    adcs x11, x4, x6
    adc x12, x7, xzr
    subs x9, x9, x6
    sbcs x10, x10, x7
    sbcs x11, x11, x5
    sbc x12, x12, xzr
    lsl x6, x12, #32
    lsr x7, x12, #32
    adds x8, x8, x12
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, x6
    adc x13, x7, xzr
    subs x9, x9, x6
    sbcs x10, x10, x7
    sbcs x11, x11, x12
    sbc x13, x13, xzr
    orr x6, xzr, #0xFFFFFFFF
    orr x7, xzr, #0xFFFFFFFF00000001
    cbz x13, L_sh64_chk
    adds x8, x8, #1
    sbcs x9, x9, x6
    sbcs x10, x10, xzr
    sbc x11, x11, x7
L_sh64_chk:
    adds x2, x8, #1
    sbcs x3, x9, x6
    sbcs x4, x10, xzr
    sbcs x5, x11, x7
    csel x8, x2, x8, cs
    csel x9, x3, x9, cs
    csel x10, x4, x10, cs
    csel x11, x5, x11, cs
    stp x8, x9, [x0, #0]
    stp x10, x11, [x0, #16]
    ret
// Compact 384-byte (6 x 64B line) YPrep layout:
//   [+0..+63]   : F_448(2*yY_std) = (f0, f1, f2, f3, f4, f5, f6, 0)  [1 ld64b!]
//   [+64..+95]  : carry_fold[0] = (0,0,0,0)    | [+96..+127] : t = xY_mont
//   [+128..+159]: carry_fold[1] = (f0,f1,f2,0) | [+160..+191]: sigma_1 * t^2
//   [+192..+223]: carry_fold[2]                | [+224..+255]: t_off[0..3] (5-win << 6)
//   [+256..+287]: carry_fold[3]                | [+288..+295]: t_off[4], [+296..+303]: y_step
//   [+320..+351]: carry_fold[4]                | [+352..+383]: 0
.globl yprep_p256
yprep_p256:
    stp x19, x20, [sp, #-192]!
    stp x21, x22, [sp, #16]
    stp x23, x30, [sp, #32]
    str x4, [sp, #48]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    mov x22, x3
    // Zero carry_fold[0] and upper padding of lines 4-5
    stp xzr, xzr, [x19, #64]
    stp xzr, xzr, [x19, #80]
    stp xzr, xzr, [x19, #304]
    stp xzr, xzr, [x19, #352]
    stp xzr, xzr, [x19, #368]
    // Store t = xY_mont at [+96..+127] and 5-window (52,51,51,51,51) offsets << 6
    ldp x4, x5, [x20, #0]
    ldp x6, x7, [x20, #16]
    stp x4, x5, [x19, #96]
    stp x6, x7, [x19, #112]
    orr x14, xzr, #0xFFFFFFFFFFFFF
    orr x15, xzr, #0x7FFFFFFFFFFFF
    and x8, x4, x14
    lsl x8, x8, #6
    extr x9, x5, x4, #52
    and x9, x9, x15
    lsl x9, x9, #6
    extr x10, x6, x5, #39
    and x10, x10, x15
    lsl x10, x10, #6
    extr x11, x7, x6, #26
    and x11, x11, x15
    lsl x11, x11, #6
    lsr x12, x7, #13
    lsl x12, x12, #6
    stp x8, x9, [x19, #224]
    stp x10, x11, [x19, #240]
    stp x12, x22, [x19, #288]
    // Compute sigma_1 * t^2 at [+160..+191]
    add x0, x19, #160
    mov x1, x20
    bl gfp_sqr_p256
    ldr x4, [sp, #48]
    cbz x4, L_yp_t2_ok
    stp xzr, xzr, [sp, #64]
    stp xzr, xzr, [sp, #80]
    add x0, x19, #160
    add x1, sp, #64
    add x2, x19, #160
    bl gfp_sub_mod_p
L_yp_t2_ok:
    // Convert yY_mont -> yY_std = MontMul(yY_mont, 1), then c = 2*yY_std mod p
    mov x4, #1
    stp x4, xzr, [sp, #160]
    stp xzr, xzr, [sp, #176]
    add x0, sp, #64
    mov x1, x21
    add x2, sp, #160
    bl gfp_mul_p256
    add x0, sp, #64
    add x1, sp, #64
    add x2, sp, #64
    bl gfp_add_mod_p_canon
    // q_hi = frac256(c) -> f3..f6 at [+24..+55], 0 at [+56..+63]
    add x0, sp, #96
    add x1, sp, #64
    bl yprep_frac256_p256
    ldp x4, x5, [sp, #96]
    ldp x6, x7, [sp, #112]
    str x4, [x19, #24]
    stp x5, x6, [x19, #32]
    stp x7, xzr, [x19, #48]
    // r_1 = (c * 2^256) mod p via 4x gfp_shl64_mod_p
    add x0, sp, #64
    add x1, sp, #64
    bl gfp_shl64_mod_p
    add x0, sp, #64
    add x1, sp, #64
    bl gfp_shl64_mod_p
    add x0, sp, #64
    add x1, sp, #64
    bl gfp_shl64_mod_p
    add x0, sp, #64
    add x1, sp, #64
    bl gfp_shl64_mod_p
    // q_lo = frac256(r_1) -> f0..f2 at [+0..+23] AND carry_fold[1] at [+128..+159]!
    add x0, sp, #96
    add x1, sp, #64
    bl yprep_frac256_p256
    ldp x4, x5, [sp, #104]
    ldr x6, [sp, #120]
    stp x4, x5, [x19, #0]
    str x6, [x19, #16]
    stp x4, x5, [x19, #128]
    stp x6, xzr, [x19, #144]
    // carry_fold[2..4] from acc = c * r_1 mod p (c = 2, 3, 4)
    ldp x4, x5, [sp, #64]
    ldp x6, x7, [sp, #80]
    stp x4, x5, [sp, #128]
    stp x6, x7, [sp, #144]
    mov x23, #2
L_yp_cf:
    add x0, sp, #128
    add x1, sp, #128
    add x2, sp, #64
    bl gfp_add_mod_p_canon
    add x0, sp, #96
    add x1, sp, #128
    bl yprep_frac256_p256
    ldp x4, x5, [sp, #104]
    ldr x6, [sp, #120]
    add x7, x19, #64
    add x7, x7, x23, lsl #6
    stp x4, x5, [x7, #0]
    stp x6, xzr, [x7, #16]
    add x23, x23, #1
    cmp x23, #5
    b.lo L_yp_cf
    ldp x23, x30, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #192
    ret
// Decoupled G-node 8-Y batched YPIPE TX: sends 48 lines (8 x 384B = 3,072B) over PORT_YPIPE.
// G-nodes have zero incoming PORT_COL/PORT_ROW data ports, so only PORT_YPIPE.TX_READY is polled.
.globl ypipe_tx_batch_p256
ypipe_tx_batch_p256:
    ldr x4, [x0, #16]
L_yptx_wait:
    ldr x7, [x4, #0x10]
    tbnz x7, #0, L_yptx_send
    wfe
    b L_yptx_wait
L_yptx_send:
    str x2, [x4, #0x00]
    add x5, x4, #0x40
    mov x6, #6
L_yptx_loop:
    ld64b x8, [x1]
    st64b x8, [x5]
    add x1, x1, #64
    ld64b x8, [x1]
    st64b x8, [x5]
    add x1, x1, #64
    ld64b x8, [x1]
    st64b x8, [x5]
    add x1, x1, #64
    ld64b x8, [x1]
    st64b x8, [x5]
    add x1, x1, #64
    ld64b x8, [x1]
    st64b x8, [x5]
    add x1, x1, #64
    ld64b x8, [x1]
    st64b x8, [x5]
    add x1, x1, #64
    ld64b x8, [x1]
    st64b x8, [x5]
    add x1, x1, #64
    ld64b x8, [x1]
    st64b x8, [x5]
    add x1, x1, #64
    subs x6, x6, #1
    b.ne L_yptx_loop
    ret
// Decoupled G-node 8-Y batched YPIPE RX+Forward: receives n_batches packets of 48 lines (8 Ys each).
// x0=ctx, x1=out_buf, x2=n_batches, x3=fwd_flag (0=cohort tail, 1=forward), x4=next_peer
.globl y_pipe_batch_p256
y_pipe_batch_p256:
    ldr x16, [x0, #16]
    cbz x2, L_ypipe_done
L_ypipe_wait:
    ldr x7, [x16, #0x10]
    tbz x7, #1, L_ypipe_wfe
    cbz x3, L_ypipe_xfer
    tbnz x7, #0, L_ypipe_xfer
L_ypipe_wfe:
    wfe
    b L_ypipe_wait
L_ypipe_xfer:
    ldr x7, [x16, #0x80]
    cbz x3, L_ypipe_rx_only
    str x4, [x16, #0x00]
    add x5, x16, #0xC0
    add x6, x16, #0x40
    mov x17, #6
L_ypipe_fwd_loop:
    ld64b x8, [x5]
    st64b x8, [x1]
    st64b x8, [x6]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    st64b x8, [x6]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    st64b x8, [x6]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    st64b x8, [x6]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    st64b x8, [x6]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    st64b x8, [x6]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    st64b x8, [x6]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    st64b x8, [x6]
    add x1, x1, #64
    subs x17, x17, #1
    b.ne L_ypipe_fwd_loop
    subs x2, x2, #1
    b.ne L_ypipe_wait
    ret
L_ypipe_rx_only:
    add x5, x16, #0xC0
    mov x17, #6
L_ypipe_rx_loop:
    ld64b x8, [x5]
    st64b x8, [x1]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    add x1, x1, #64
    ld64b x8, [x5]
    st64b x8, [x1]
    add x1, x1, #64
    subs x17, x17, #1
    b.ne L_ypipe_rx_loop
    subs x2, x2, #1
    b.ne L_ypipe_wait
L_ypipe_done:
    ret
// 2-pair-packed 5-window batched forward pass (P_X = 4 pairs = 2 super-pairs = 8 incidences per Y).
// x0=yprep_base (384B/Y), x1=tau0_super_bases (128B: 2 super-pairs x 5 base ptrs),
// x2=pq_buf (64B/pair: [P_{j-1}, q_j]), x3=r1_inout, x4=n_Y (>=1), x5=eps_tab_64B.
.globl fwd_pair_p256
fwd_pair_p256:
    stp x19, x20, [sp, #-144]!
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x25, x26, [sp, #48]
    stp x27, x28, [sp, #64]
    stp x29, x30, [sp, #80]
    str x3, [sp, #96]
    mov x6, #384
    mul x6, x4, x6
    add x6, x0, x6
    str x6, [sp, #104]
    mov x22, x0
    mov x19, x1
    mov x23, x2
    mov x29, x5
    ldp x0, x1, [x3, #0]
    ldp x2, x3, [x3, #16]
    stp x0, x1, [x23, #0]
    stp x2, x3, [x23, #16]
L_fp_yloop:
    ldp x24, x25, [x22, #224]
    ldp x26, x27, [x22, #240]
    ldr x28, [x22, #288]
    mov x30, #2
L_fp_loop:
    // Win 0: load packed 64B row [qA_w0 (x0..x3), qB_w0 (x4..x7)] and add sigma_1*t^2
    ldr x20, [x19, #0]
    add x21, x20, x24
    ld64b x0, [x21]
    ldp x8, x9, [x22, #160]
    ldp x10, x11, [x22, #176]
    adds x12, x8, x4
    adcs x13, x9, x5
    adcs x14, x10, x6
    adcs x15, x11, x7
    adc x17, xzr, xzr
    adds x8, x8, x0
    adcs x9, x9, x1
    adcs x10, x10, x2
    adcs x11, x11, x3
    adc x16, xzr, xzr
    // Win 1
    ldr x20, [x19, #8]
    add x21, x20, x25
    ld64b x0, [x21]
    adds x8, x8, x0
    adcs x9, x9, x1
    adcs x10, x10, x2
    adcs x11, x11, x3
    adc x16, x16, xzr
    adds x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    adc x17, x17, xzr
    // Win 2
    ldr x20, [x19, #16]
    add x21, x20, x26
    ld64b x0, [x21]
    adds x8, x8, x0
    adcs x9, x9, x1
    adcs x10, x10, x2
    adcs x11, x11, x3
    adc x16, x16, xzr
    adds x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    adc x17, x17, xzr
    // Win 3
    ldr x20, [x19, #24]
    add x21, x20, x27
    ld64b x0, [x21]
    adds x8, x8, x0
    adcs x9, x9, x1
    adcs x10, x10, x2
    adcs x11, x11, x3
    adc x16, x16, xzr
    adds x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    adc x17, x17, xzr
    // Win 4
    ldr x20, [x19, #32]
    add x21, x20, x28
    ld64b x0, [x21]
    adds x8, x8, x0
    adcs x9, x9, x1
    adcs x10, x10, x2
    adcs x11, x11, x3
    adc x16, x16, xzr
    adds x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    adc x17, x17, xzr
    add x19, x19, #64
    // efold qA (cA in 0..5 -> 64B eps_tab ld64b)
    add x20, x29, x16, lsl #6
    ld64b x0, [x20]
    adds x8, x8, x0
    adcs x9, x9, x1
    adcs x10, x10, x2
    adcs x11, x11, x3
    b.cc L_fp_efoldA_ok
    orr x0, xzr, #0xFFFFFFFF
    orr x1, xzr, #0xFFFFFFFF00000001
    adds x8, x8, #1
    sbcs x9, x9, x0
    sbcs x10, x10, xzr
    sbc x11, x11, x1
L_fp_efoldA_ok:
    stp x8, x9, [x23, #32]
    stp x10, x11, [x23, #48]
    // efold qB (cB in 0..5 -> 64B eps_tab ld64b)
    add x20, x29, x17, lsl #6
    ld64b x0, [x20]
    adds x12, x12, x0
    adcs x13, x13, x1
    adcs x14, x14, x2
    adcs x15, x15, x3
    b.cc L_fp_efoldB_ok
    orr x0, xzr, #0xFFFFFFFF
    orr x1, xzr, #0xFFFFFFFF00000001
    adds x12, x12, #1
    sbcs x13, x13, x0
    sbcs x14, x14, xzr
    sbc x15, x15, x1
L_fp_efoldB_ok:
    stp x12, x13, [x23, #96]
    stp x14, x15, [x23, #112]
    // Pair A: P_{2k+1} = MontMul(P_{2k}, qA), where qA = (x16, x17, x20, x21)
    mov x16, x8
    mov x17, x9
    mov x20, x10
    mov x21, x11
    ldp x0, x1, [x23, #0]
    ldp x2, x3, [x23, #16]
    mul x4, x0, x16
    umulh x5, x0, x16
    mul x12, x1, x16
    umulh x6, x1, x16
    adds x5, x5, x12
    mul x12, x2, x16
    umulh x7, x2, x16
    adcs x6, x6, x12
    mul x12, x3, x16
    umulh x8, x3, x16
    adcs x7, x7, x12
    adc x8, x8, xzr
    mul x12, x0, x17
    adds x5, x5, x12
    mul x12, x1, x17
    adcs x6, x6, x12
    mul x12, x2, x17
    adcs x7, x7, x12
    mul x12, x3, x17
    adcs x8, x8, x12
    adc x9, xzr, xzr
    umulh x12, x0, x17
    adds x6, x6, x12
    umulh x12, x1, x17
    adcs x7, x7, x12
    umulh x12, x2, x17
    adcs x8, x8, x12
    umulh x12, x3, x17
    adc x9, x9, x12
    mul x12, x0, x20
    adds x6, x6, x12
    mul x12, x1, x20
    adcs x7, x7, x12
    mul x12, x2, x20
    adcs x8, x8, x12
    mul x12, x3, x20
    adcs x9, x9, x12
    adc x10, xzr, xzr
    umulh x12, x0, x20
    adds x7, x7, x12
    umulh x12, x1, x20
    adcs x8, x8, x12
    umulh x12, x2, x20
    adcs x9, x9, x12
    umulh x12, x3, x20
    adc x10, x10, x12
    mul x12, x0, x21
    adds x7, x7, x12
    mul x12, x1, x21
    adcs x8, x8, x12
    mul x12, x2, x21
    adcs x9, x9, x12
    mul x12, x3, x21
    adcs x10, x10, x12
    adc x11, xzr, xzr
    umulh x12, x0, x21
    adds x8, x8, x12
    umulh x12, x1, x21
    adcs x9, x9, x12
    umulh x12, x2, x21
    adcs x10, x10, x12
    umulh x12, x3, x21
    adc x11, x11, x12
    adds x5, x5, x4, lsl #32
    extr x0, x5, x4, #32
    adcs x6, x6, x0
    extr x1, x6, x5, #32
    adcs x7, x7, x1
    adcs x2, x4, x5
    adcs x3, x5, x6
    adcs x12, x6, xzr
    adc x13, xzr, xzr
    subs x7, x7, x4, lsl #32
    sbcs x2, x2, x0
    sbcs x3, x3, x1
    sbcs x12, x12, xzr
    sbc x13, x13, xzr
    adds x7, x7, x4
    extr x15, x7, x6, #32
    lsr x21, x7, #32
    adcs x2, x2, x15
    adcs x3, x3, x21
    adcs x12, x12, x7
    adc x13, x13, x7
    subs x0, x12, x15
    sbc x1, x13, x21
    adds x16, x2, x8
    adcs x17, x3, x9
    adcs x20, x0, x10
    adcs x21, x1, x11
    b.cc L_fp_mmA_done
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x16, x16, #1
    sbcs x17, x17, x4
    sbcs x20, x20, xzr
    sbc x21, x21, x5
L_fp_mmA_done:
    stp x16, x17, [x23, #64]
    stp x20, x21, [x23, #80]
    // Pair B: P_{2k+2} = MontMul(P_{2k+1}, qB), where P_{2k+1} = (x16,x17,x20,x21) ALREADY IN REGS!
    ldp x0, x1, [x23, #96]
    ldp x2, x3, [x23, #112]
    mul x4, x0, x16
    umulh x5, x0, x16
    mul x12, x1, x16
    umulh x6, x1, x16
    adds x5, x5, x12
    mul x12, x2, x16
    umulh x7, x2, x16
    adcs x6, x6, x12
    mul x12, x3, x16
    umulh x8, x3, x16
    adcs x7, x7, x12
    adc x8, x8, xzr
    mul x12, x0, x17
    adds x5, x5, x12
    mul x12, x1, x17
    adcs x6, x6, x12
    mul x12, x2, x17
    adcs x7, x7, x12
    mul x12, x3, x17
    adcs x8, x8, x12
    adc x9, xzr, xzr
    umulh x12, x0, x17
    adds x6, x6, x12
    umulh x12, x1, x17
    adcs x7, x7, x12
    umulh x12, x2, x17
    adcs x8, x8, x12
    umulh x12, x3, x17
    adc x9, x9, x12
    mul x12, x0, x20
    adds x6, x6, x12
    mul x12, x1, x20
    adcs x7, x7, x12
    mul x12, x2, x20
    adcs x8, x8, x12
    mul x12, x3, x20
    adcs x9, x9, x12
    adc x10, xzr, xzr
    umulh x12, x0, x20
    adds x7, x7, x12
    umulh x12, x1, x20
    adcs x8, x8, x12
    umulh x12, x2, x20
    adcs x9, x9, x12
    umulh x12, x3, x20
    adc x10, x10, x12
    mul x12, x0, x21
    adds x7, x7, x12
    mul x12, x1, x21
    adcs x8, x8, x12
    mul x12, x2, x21
    adcs x9, x9, x12
    mul x12, x3, x21
    adcs x10, x10, x12
    adc x11, xzr, xzr
    umulh x12, x0, x21
    adds x8, x8, x12
    umulh x12, x1, x21
    adcs x9, x9, x12
    umulh x12, x2, x21
    adcs x10, x10, x12
    umulh x12, x3, x21
    adc x11, x11, x12
    adds x5, x5, x4, lsl #32
    extr x0, x5, x4, #32
    adcs x6, x6, x0
    extr x1, x6, x5, #32
    adcs x7, x7, x1
    adcs x2, x4, x5
    adcs x3, x5, x6
    adcs x12, x6, xzr
    adc x13, xzr, xzr
    subs x7, x7, x4, lsl #32
    sbcs x2, x2, x0
    sbcs x3, x3, x1
    sbcs x12, x12, xzr
    sbc x13, x13, xzr
    adds x7, x7, x4
    extr x15, x7, x6, #32
    lsr x21, x7, #32
    adcs x2, x2, x15
    adcs x3, x3, x21
    adcs x12, x12, x7
    adc x13, x13, x7
    subs x0, x12, x15
    sbc x1, x13, x21
    adds x16, x2, x8
    adcs x17, x3, x9
    adcs x20, x0, x10
    adcs x21, x1, x11
    b.cc L_fp_mmB_done
    orr x4, xzr, #0xFFFFFFFF
    orr x5, xzr, #0xFFFFFFFF00000001
    adds x16, x16, #1
    sbcs x17, x17, x4
    sbcs x20, x20, xzr
    sbc x21, x21, x5
L_fp_mmB_done:
    add x23, x23, #128
    stp x16, x17, [x23, #0]
    stp x20, x21, [x23, #16]
    subs x30, x30, #1
    b.ne L_fp_loop
L_fp_ynext:
    sub x19, x19, #128
    add x22, x22, #384
    ldr x0, [sp, #104]
    cmp x22, x0
    b.lo L_fp_yloop
    ldr x14, [sp, #96]
    stp x16, x17, [x14, #0]
    stp x20, x21, [x14, #16]
    ldp x29, x30, [sp, #80]
    ldp x27, x28, [sp, #64]
    ldp x25, x26, [sp, #48]
    ldp x23, x24, [sp, #32]
    ldp x21, x22, [sp, #16]
    ldp x19, x20, [sp], #144
    ret
