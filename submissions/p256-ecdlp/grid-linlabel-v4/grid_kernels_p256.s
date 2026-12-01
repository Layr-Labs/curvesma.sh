// Baseline ARMv8-A scalar assembly for grid-linlabel-v4 (P-256 2D-grid paired-leaf search).
// Pure 64-bit integer scalar subset (x0-x17, x19-x30, sp); zero SIMD, LS64, LSE, or DC ZVA.
.text
.p2align 4
.global grid_pair_step_p256
.global _grid_pair_step_p256
.global grid_relay_step
.global _grid_relay_step
.global grid_home_step
.global _grid_home_step
.global grid_zero_heads
.global _grid_zero_heads

grid_pair_step_p256:
_grid_pair_step_p256:
    sub   sp, sp, #240
    stp   x19, x20, [sp, #144]
    stp   x21, x22, [sp, #160]
    stp   x23, x24, [sp, #176]
    stp   x25, x26, [sp, #192]
    stp   x27, x28, [sp, #208]
    stp   x29, x30, [sp, #224]
    str   x0,  [sp, #96]
    str   xzr, [x0, #56]
    str   xzr, [x0, #88]
    movz  x25, #0xffff
    movk  x25, #0xffff, lsl #16
    movz  x26, #0x0001
    movk  x26, #0xffff, lsl #32
    movk  x26, #0xffff, lsl #48
    ldr   x1,  [x0, #0]
    str   x1,  [sp, #104]
    ldr   x22, [x0, #8]
    ldr   x12, [x0, #16]
    str   x12, [sp, #112]
    ldr   x23, [x0, #24]
    ldr   x28, [x0, #32]
    ldp   x21, x24, [x12, #0]
    ldp   x27, x29, [x12, #16]
    ldp   x8,  x9,  [x22], #224
    ldp   x10, x11, [x22, #-208]
    subs  x0, x21, x8
    sbcs  x1, x24, x9
    sbcs  x2, x27, x10
    sbcs  x3, x29, x11
    b.cs  L_fsub0_ok
    subs  x0, x0, #1
    adcs  x1, x1, x25
    adcs  x2, x2, xzr
    adc   x3, x3, x26
L_fsub0_ok:
    orr   x12, x0,  x1
    orr   x13, x2,  x3
    orr   x12, x12, x13
    cbz   x12, L_gfwd0_exc
L_gfwd0_res:
    stp   x0,  x1,  [x23], #16
    stp   x2,  x3,  [x23], #16
    stp   x0,  x1,  [x28], #16
    stp   x2,  x3,  [x28], #16
    ldr   x30, [sp, #104]
    sub   x30, x30, #1
L_gfwd_loop:
    ldp   x8,  x9,  [x22], #224
    ldp   x10, x11, [x22, #-208]
    subs  x4, x21, x8
    sbcs  x5, x24, x9
    sbcs  x6, x27, x10
    sbcs  x7, x29, x11
    b.cs  L_fsub_ok
    subs  x4, x4, #1
    adcs  x5, x5, x25
    adcs  x6, x6, xzr
    adc   x7, x7, x26
L_fsub_ok:
    orr   x12, x4,  x5
    orr   x13, x6,  x7
    orr   x12, x12, x13
    cbz   x12, L_gfwd_exc
L_gfwd_res:
    stp   x4,  x5,  [x23], #16
    stp   x6,  x7,  [x23], #16
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9, x9, x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    b.cc  L_nr_fwd
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x25
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x26
L_nr_fwd:
    stp   x0,  x1,  [x28], #16
    stp   x2,  x3,  [x28], #16
    subs  x30, x30, #1
    b.ne  L_gfwd_loop
    bl    L_gfp_inv_p256
    sub   x22, x22, #192
    sub   x23, x23, #32
    sub   x28, x28, #64
    ldr   x12, [sp, #96]
    ldr   x24, [x12, #48]
    ldr   x29, [x12, #64]
    ldr   x15, [x12, #72]
    str   x15, [sp, #128]
    ldr   x21, [x12, #80]
    ldr   x27, [sp, #112]
    ldr   x30, [sp, #104]
    sub   x30, x30, #1
    ldr   x16, [x12, #88]
    cbnz  x16, L_gbwd_exc_loop
L_gbwd_loop:
    stp   x0,  x1,  [sp, #0]
    stp   x2,  x3,  [sp, #16]
    ldp   x4,  x5,  [x28], #-32
    ldp   x6,  x7,  [x28, #48]
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9, x9, x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    b.cc  L_nr_inv_i
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x25
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x26
L_nr_inv_i:
    mul   x9,  x0, x1
    mul   x10, x0, x2
    mul   x11, x0, x3
    umulh x16, x0, x1
    umulh x17, x0, x2
    umulh x12, x0, x3
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adc   x12, x12, xzr
    mul   x16, x1, x2
    mul   x17, x1, x3
    mul   x13, x2, x3
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, xzr
    adc   x14, xzr, xzr
    umulh x16, x1, x2
    umulh x17, x1, x3
    umulh x19, x2, x3
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adc   x14, x14, x19
    adds  x9,  x9,  x9
    adcs  x10, x10, x10
    adcs  x11, x11, x11
    adcs  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adc   x15, xzr, xzr
    mul   x8,  x0, x0
    umulh x16, x0, x0
    mul   x17, x1, x1
    umulh x19, x1, x1
    mul   x20, x2, x2
    umulh x6,  x2, x2
    mul   x4,  x3, x3
    umulh x5,  x3, x3
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adcs  x13, x13, x6
    adcs  x14, x14, x4
    adc   x15, x15, x5
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    b.cc  L_nr_sqr_m
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x25
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x26
L_nr_sqr_m:
    ldp   x4,  x5,  [x27, #64]
    ldp   x6,  x7,  [x27, #80]
    ldp   x8,  x9,  [x22, #64]
    ldp   x10, x11, [x22, #80]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x0, x4
    mul   x9,  x0, x5
    umulh x10, x0, x5
    mul   x11, x0, x6
    umulh x12, x0, x6
    mul   x13, x0, x7
    adds  x14, x8,  x9
    adcs  x15, x10, x11
    adc   x16, x12, x13
    ldp   x4,  x5,  [x27, #96]
    ldp   x6,  x7,  [x27, #112]
    ldp   x8,  x9,  [x22, #96]
    ldp   x10, x11, [x22, #112]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x1, x4
    mul   x9,  x1, x5
    umulh x10, x1, x5
    mul   x11, x1, x6
    umulh x12, x1, x6
    mul   x13, x1, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #128]
    ldp   x6,  x7,  [x27, #144]
    ldp   x8,  x9,  [x22, #128]
    ldp   x10, x11, [x22, #144]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x2, x4
    mul   x9,  x2, x5
    umulh x10, x2, x5
    mul   x11, x2, x6
    umulh x12, x2, x6
    mul   x13, x2, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #160]
    ldp   x6,  x7,  [x27, #176]
    ldp   x8,  x9,  [x22, #160]
    ldp   x10, x11, [x22, #176]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x3, x4
    mul   x9,  x3, x5
    umulh x10, x3, x5
    mul   x11, x3, x6
    umulh x12, x3, x6
    mul   x13, x3, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x22, #32]
    ldr   x6,  [x22, #48]
    adds  x14, x14, x4
    adcs  x15, x15, x5
    adc   x16, x16, x6
    ldp   x4,  x5,  [x27, #32]
    ldr   x6,  [x27, #48]
    adds  x14, x14, x4
    adcs  x15, x15, x5
    adc   x16, x16, x6
    stp   x14, x15, [sp, #32]
    str   x16, [sp, #48]
    ldp   x6,  x7,  [x22, #16]
    ldp   x4,  x5,  [x22], #-224
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9, x9, x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    b.cc  L_nr_z_m
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x25
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x26
L_nr_z_m:
    ldp   x4,  x5,  [x27, #192]
    ldp   x6,  x7,  [x27, #208]
    umulh x8,  x0, x4
    mul   x9,  x0, x5
    umulh x10, x0, x5
    mul   x11, x0, x6
    umulh x12, x0, x6
    mul   x13, x0, x7
    adds  x14, x8,  x9
    adcs  x15, x10, x11
    adc   x16, x12, x13
    ldp   x4,  x5,  [x27, #224]
    ldp   x6,  x7,  [x27, #240]
    umulh x8,  x1, x4
    mul   x9,  x1, x5
    umulh x10, x1, x5
    mul   x11, x1, x6
    umulh x12, x1, x6
    mul   x13, x1, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #256]
    ldp   x6,  x7,  [x27, #272]
    umulh x8,  x2, x4
    mul   x9,  x2, x5
    umulh x10, x2, x5
    mul   x11, x2, x6
    umulh x12, x2, x6
    mul   x13, x2, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #288]
    ldp   x6,  x7,  [x27, #304]
    umulh x8,  x3, x4
    mul   x9,  x3, x5
    umulh x10, x3, x5
    mul   x11, x3, x6
    umulh x12, x3, x6
    mul   x13, x3, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x11, x12, [sp, #32]
    ldr   x13, [sp, #48]
    subs  x0,  x11, x14
    sbcs  x1,  x12, x15
    sbc   x2,  x13, x16
    adds  x8,  x11, x14
    adcs  x9,  x12, x15
    adc   x10, x13, x16
    ldr   x19, [sp, #128]
    orr   x19, x19, x30, lsl #13
    lsr   x4,  x1, #54
    bfi   x4,  x2, #10, #27
    bfi   x2, x19, #0, #27
    bfi   x0, x21, #0, #25
    stp   x2, x1, [x24], #16
    stp   x29, x0, [x24], #16
    str   x4,  [x24], #8
    lsr   x4,  x9, #54
    bfi   x4,  x10, #10, #27
    bfi   x10, x19, #0, #27
    orr   x10, x10, #0x1000
    bfi   x8, x21, #0, #25
    stp   x10, x9, [x24], #16
    stp   x29, x8, [x24], #16
    str   x4,  [x24], #8
    ldp   x0,  x1,  [sp, #0]
    ldp   x2,  x3,  [sp, #16]
    ldp   x4,  x5,  [x23], #-32
    ldp   x6,  x7,  [x23, #48]
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9, x9, x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    b.cc  L_nr_inv_n
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x25
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x26
L_nr_inv_n:
    subs  x30, x30, #1
    b.ne  L_gbwd_loop
    bl    L_gfp_sqr_fn
    ldp   x4,  x5,  [x27, #64]
    ldp   x6,  x7,  [x27, #80]
    ldp   x8,  x9,  [x22, #64]
    ldp   x10, x11, [x22, #80]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x0, x4
    mul   x9,  x0, x5
    umulh x10, x0, x5
    mul   x11, x0, x6
    umulh x12, x0, x6
    mul   x13, x0, x7
    adds  x14, x8,  x9
    adcs  x15, x10, x11
    adc   x16, x12, x13
    ldp   x4,  x5,  [x27, #96]
    ldp   x6,  x7,  [x27, #112]
    ldp   x8,  x9,  [x22, #96]
    ldp   x10, x11, [x22, #112]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x1, x4
    mul   x9,  x1, x5
    umulh x10, x1, x5
    mul   x11, x1, x6
    umulh x12, x1, x6
    mul   x13, x1, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #128]
    ldp   x6,  x7,  [x27, #144]
    ldp   x8,  x9,  [x22, #128]
    ldp   x10, x11, [x22, #144]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x2, x4
    mul   x9,  x2, x5
    umulh x10, x2, x5
    mul   x11, x2, x6
    umulh x12, x2, x6
    mul   x13, x2, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #160]
    ldp   x6,  x7,  [x27, #176]
    ldp   x8,  x9,  [x22, #160]
    ldp   x10, x11, [x22, #176]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x3, x4
    mul   x9,  x3, x5
    umulh x10, x3, x5
    mul   x11, x3, x6
    umulh x12, x3, x6
    mul   x13, x3, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x22, #32]
    ldr   x6,  [x22, #48]
    adds  x14, x14, x4
    adcs  x15, x15, x5
    adc   x16, x16, x6
    ldp   x4,  x5,  [x27, #32]
    ldr   x6,  [x27, #48]
    adds  x14, x14, x4
    adcs  x15, x15, x5
    adc   x16, x16, x6
    stp   x14, x15, [sp, #32]
    str   x16, [sp, #48]
    ldp   x6,  x7,  [x22, #16]
    ldp   x4,  x5,  [x22, #0]
    bl    L_gfp_mul_fn
    ldp   x4,  x5,  [x27, #192]
    ldp   x6,  x7,  [x27, #208]
    umulh x8,  x0, x4
    mul   x9,  x0, x5
    umulh x10, x0, x5
    mul   x11, x0, x6
    umulh x12, x0, x6
    mul   x13, x0, x7
    adds  x14, x8,  x9
    adcs  x15, x10, x11
    adc   x16, x12, x13
    ldp   x4,  x5,  [x27, #224]
    ldp   x6,  x7,  [x27, #240]
    umulh x8,  x1, x4
    mul   x9,  x1, x5
    umulh x10, x1, x5
    mul   x11, x1, x6
    umulh x12, x1, x6
    mul   x13, x1, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #256]
    ldp   x6,  x7,  [x27, #272]
    umulh x8,  x2, x4
    mul   x9,  x2, x5
    umulh x10, x2, x5
    mul   x11, x2, x6
    umulh x12, x2, x6
    mul   x13, x2, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #288]
    ldp   x6,  x7,  [x27, #304]
    umulh x8,  x3, x4
    mul   x9,  x3, x5
    umulh x10, x3, x5
    mul   x11, x3, x6
    umulh x12, x3, x6
    mul   x13, x3, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x11, x12, [sp, #32]
    ldr   x13, [sp, #48]
    subs  x0,  x11, x14
    sbcs  x1,  x12, x15
    sbc   x2,  x13, x16
    adds  x8,  x11, x14
    adcs  x9,  x12, x15
    adc   x10, x13, x16
    ldr   x19, [sp, #128]
    lsr   x4,  x1, #54
    bfi   x4,  x2, #10, #27
    bfi   x2, x19, #0, #27
    bfi   x0, x21, #0, #25
    stp   x2, x1, [x24], #16
    stp   x29, x0, [x24], #16
    str   x4,  [x24], #8
    lsr   x4,  x9, #54
    bfi   x4,  x10, #10, #27
    bfi   x10, x19, #0, #27
    orr   x10, x10, #0x1000
    bfi   x8, x21, #0, #25
    stp   x10, x9, [x24], #16
    stp   x29, x8, [x24], #16
    str   x4,  [x24], #8
L_gbwd_done:
    ldr   x12, [sp, #96]
    ldr   x13, [x12, #0]
    ldr   x14, [x12, #88]
    sub   x13, x13, x14
    lsl   x13, x13, #1
    str   x13, [x12, #56]
    ldp   x19, x20, [sp, #144]
    ldp   x21, x22, [sp, #160]
    ldp   x23, x24, [sp, #176]
    ldp   x25, x26, [sp, #192]
    ldp   x27, x28, [sp, #208]
    ldp   x29, x30, [sp, #224]
    add   sp, sp, #240
    ret
L_gbwd_exc_loop:
    str   x30, [sp, #56]
    stp   x0,  x1,  [sp, #0]
    stp   x2,  x3,  [sp, #16]
    ldp   x4,  x5,  [x28], #-32
    ldp   x6,  x7,  [x28, #48]
    bl    L_gfp_mul_fn
    ldr   x30, [sp, #56]
    ldr   x12, [sp, #96]
    ldr   x13, [x12, #40]
    ldr   x16, [x13, x30, lsl #3]
    cbnz  x16, L_gbwd_exc_skip
    bl    L_gfp_sqr_fn
    ldp   x4,  x5,  [x27, #64]
    ldp   x6,  x7,  [x27, #80]
    ldp   x8,  x9,  [x22, #64]
    ldp   x10, x11, [x22, #80]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x0, x4
    mul   x9,  x0, x5
    umulh x10, x0, x5
    mul   x11, x0, x6
    umulh x12, x0, x6
    mul   x13, x0, x7
    adds  x14, x8,  x9
    adcs  x15, x10, x11
    adc   x16, x12, x13
    ldp   x4,  x5,  [x27, #96]
    ldp   x6,  x7,  [x27, #112]
    ldp   x8,  x9,  [x22, #96]
    ldp   x10, x11, [x22, #112]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x1, x4
    mul   x9,  x1, x5
    umulh x10, x1, x5
    mul   x11, x1, x6
    umulh x12, x1, x6
    mul   x13, x1, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #128]
    ldp   x6,  x7,  [x27, #144]
    ldp   x8,  x9,  [x22, #128]
    ldp   x10, x11, [x22, #144]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x2, x4
    mul   x9,  x2, x5
    umulh x10, x2, x5
    mul   x11, x2, x6
    umulh x12, x2, x6
    mul   x13, x2, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #160]
    ldp   x6,  x7,  [x27, #176]
    ldp   x8,  x9,  [x22, #160]
    ldp   x10, x11, [x22, #176]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x3, x4
    mul   x9,  x3, x5
    umulh x10, x3, x5
    mul   x11, x3, x6
    umulh x12, x3, x6
    mul   x13, x3, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x22, #32]
    ldr   x6,  [x22, #48]
    adds  x14, x14, x4
    adcs  x15, x15, x5
    adc   x16, x16, x6
    ldp   x4,  x5,  [x27, #32]
    ldr   x6,  [x27, #48]
    adds  x14, x14, x4
    adcs  x15, x15, x5
    adc   x16, x16, x6
    stp   x14, x15, [sp, #32]
    str   x16, [sp, #48]
    ldp   x6,  x7,  [x22, #16]
    ldp   x4,  x5,  [x22], #-224
    bl    L_gfp_mul_fn
    ldp   x4,  x5,  [x27, #192]
    ldp   x6,  x7,  [x27, #208]
    umulh x8,  x0, x4
    mul   x9,  x0, x5
    umulh x10, x0, x5
    mul   x11, x0, x6
    umulh x12, x0, x6
    mul   x13, x0, x7
    adds  x14, x8,  x9
    adcs  x15, x10, x11
    adc   x16, x12, x13
    ldp   x4,  x5,  [x27, #224]
    ldp   x6,  x7,  [x27, #240]
    umulh x8,  x1, x4
    mul   x9,  x1, x5
    umulh x10, x1, x5
    mul   x11, x1, x6
    umulh x12, x1, x6
    mul   x13, x1, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #256]
    ldp   x6,  x7,  [x27, #272]
    umulh x8,  x2, x4
    mul   x9,  x2, x5
    umulh x10, x2, x5
    mul   x11, x2, x6
    umulh x12, x2, x6
    mul   x13, x2, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #288]
    ldp   x6,  x7,  [x27, #304]
    umulh x8,  x3, x4
    mul   x9,  x3, x5
    umulh x10, x3, x5
    mul   x11, x3, x6
    umulh x12, x3, x6
    mul   x13, x3, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x11, x12, [sp, #32]
    ldr   x13, [sp, #48]
    subs  x0,  x11, x14
    sbcs  x1,  x12, x15
    sbc   x2,  x13, x16
    adds  x8,  x11, x14
    adcs  x9,  x12, x15
    adc   x10, x13, x16
    ldr   x19, [sp, #128]
    ldr   x30, [sp, #56]
    orr   x19, x19, x30, lsl #13
    lsr   x4,  x1, #54
    bfi   x4,  x2, #10, #27
    bfi   x2, x19, #0, #27
    bfi   x0, x21, #0, #25
    stp   x2, x1, [x24], #16
    stp   x29, x0, [x24], #16
    str   x4,  [x24], #8
    lsr   x4,  x9, #54
    bfi   x4,  x10, #10, #27
    bfi   x10, x19, #0, #27
    orr   x10, x10, #0x1000
    bfi   x8, x21, #0, #25
    stp   x10, x9, [x24], #16
    stp   x29, x8, [x24], #16
    str   x4,  [x24], #8
    b     L_gbwd_exc_next
L_gbwd_exc_skip:
    str   xzr, [x13, x30, lsl #3]
    sub   x22, x22, #224
L_gbwd_exc_next:
    ldp   x0,  x1,  [sp, #0]
    ldp   x2,  x3,  [sp, #16]
    ldp   x4,  x5,  [x23], #-32
    ldp   x6,  x7,  [x23, #48]
    bl    L_gfp_mul_fn
    ldr   x30, [sp, #56]
    subs  x30, x30, #1
    b.ne  L_gbwd_exc_loop
    ldr   x12, [sp, #96]
    ldr   x13, [x12, #40]
    ldr   x16, [x13, #0]
    cbz   x16, L_gbwd_exc0_emit
    str   xzr, [x13, #0]
    b     L_gbwd_done
L_gbwd_exc0_emit:
    bl    L_gfp_sqr_fn
    ldp   x4,  x5,  [x27, #64]
    ldp   x6,  x7,  [x27, #80]
    ldp   x8,  x9,  [x22, #64]
    ldp   x10, x11, [x22, #80]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x0, x4
    mul   x9,  x0, x5
    umulh x10, x0, x5
    mul   x11, x0, x6
    umulh x12, x0, x6
    mul   x13, x0, x7
    adds  x14, x8,  x9
    adcs  x15, x10, x11
    adc   x16, x12, x13
    ldp   x4,  x5,  [x27, #96]
    ldp   x6,  x7,  [x27, #112]
    ldp   x8,  x9,  [x22, #96]
    ldp   x10, x11, [x22, #112]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x1, x4
    mul   x9,  x1, x5
    umulh x10, x1, x5
    mul   x11, x1, x6
    umulh x12, x1, x6
    mul   x13, x1, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #128]
    ldp   x6,  x7,  [x27, #144]
    ldp   x8,  x9,  [x22, #128]
    ldp   x10, x11, [x22, #144]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x2, x4
    mul   x9,  x2, x5
    umulh x10, x2, x5
    mul   x11, x2, x6
    umulh x12, x2, x6
    mul   x13, x2, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #160]
    ldp   x6,  x7,  [x27, #176]
    ldp   x8,  x9,  [x22, #160]
    ldp   x10, x11, [x22, #176]
    adds  x4,  x4,  x8
    adcs  x5,  x5,  x9
    adcs  x6,  x6,  x10
    adc   x7,  x7,  x11
    umulh x8,  x3, x4
    mul   x9,  x3, x5
    umulh x10, x3, x5
    mul   x11, x3, x6
    umulh x12, x3, x6
    mul   x13, x3, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x22, #32]
    ldr   x6,  [x22, #48]
    adds  x14, x14, x4
    adcs  x15, x15, x5
    adc   x16, x16, x6
    ldp   x4,  x5,  [x27, #32]
    ldr   x6,  [x27, #48]
    adds  x14, x14, x4
    adcs  x15, x15, x5
    adc   x16, x16, x6
    stp   x14, x15, [sp, #32]
    str   x16, [sp, #48]
    ldp   x6,  x7,  [x22, #16]
    ldp   x4,  x5,  [x22, #0]
    bl    L_gfp_mul_fn
    ldp   x4,  x5,  [x27, #192]
    ldp   x6,  x7,  [x27, #208]
    umulh x8,  x0, x4
    mul   x9,  x0, x5
    umulh x10, x0, x5
    mul   x11, x0, x6
    umulh x12, x0, x6
    mul   x13, x0, x7
    adds  x14, x8,  x9
    adcs  x15, x10, x11
    adc   x16, x12, x13
    ldp   x4,  x5,  [x27, #224]
    ldp   x6,  x7,  [x27, #240]
    umulh x8,  x1, x4
    mul   x9,  x1, x5
    umulh x10, x1, x5
    mul   x11, x1, x6
    umulh x12, x1, x6
    mul   x13, x1, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #256]
    ldp   x6,  x7,  [x27, #272]
    umulh x8,  x2, x4
    mul   x9,  x2, x5
    umulh x10, x2, x5
    mul   x11, x2, x6
    umulh x12, x2, x6
    mul   x13, x2, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x4,  x5,  [x27, #288]
    ldp   x6,  x7,  [x27, #304]
    umulh x8,  x3, x4
    mul   x9,  x3, x5
    umulh x10, x3, x5
    mul   x11, x3, x6
    umulh x12, x3, x6
    mul   x13, x3, x7
    adds  x14, x14, x8
    adcs  x15, x15, x10
    adc   x16, x16, x12
    adds  x14, x14, x9
    adcs  x15, x15, x11
    adc   x16, x16, x13
    ldp   x11, x12, [sp, #32]
    ldr   x13, [sp, #48]
    subs  x0,  x11, x14
    sbcs  x1,  x12, x15
    sbc   x2,  x13, x16
    adds  x8,  x11, x14
    adcs  x9,  x12, x15
    adc   x10, x13, x16
    ldr   x19, [sp, #128]
    lsr   x4,  x1, #54
    bfi   x4,  x2, #10, #27
    bfi   x2, x19, #0, #27
    bfi   x0, x21, #0, #25
    stp   x2, x1, [x24], #16
    stp   x29, x0, [x24], #16
    str   x4,  [x24], #8
    lsr   x4,  x9, #54
    bfi   x4,  x10, #10, #27
    bfi   x10, x19, #0, #27
    orr   x10, x10, #0x1000
    bfi   x8, x21, #0, #25
    stp   x10, x9, [x24], #16
    stp   x29, x8, [x24], #16
    str   x4,  [x24], #8
    b     L_gbwd_done
L_gfwd0_exc:
    ldr   x13, [sp, #96]
    ldr   x14, [x13, #40]
    movz  x12, #1
    str   x12, [x14, #0]
    ldr   x15, [x13, #88]
    add   x15, x15, #1
    str   x15, [x13, #88]
    movz  x0,  #1
    movz  x1,  #0xffff, lsl #32
    movk  x1,  #0xffff, lsl #48
    mov   x2,  #-1
    movz  x3,  #0xfffe
    movk  x3,  #0xffff, lsl #16
    b     L_gfwd0_res
L_gfwd_exc:
    ldr   x13, [sp, #96]
    ldr   x14, [x13, #40]
    ldr   x15, [sp, #104]
    sub   x15, x15, x30
    movz  x12, #1
    str   x12, [x14, x15, lsl #3]
    ldr   x15, [x13, #88]
    add   x15, x15, #1
    str   x15, [x13, #88]
    movz  x4,  #1
    movz  x5,  #0xffff, lsl #32
    movk  x5,  #0xffff, lsl #48
    mov   x6,  #-1
    movz  x7,  #0xfffe
    movk  x7,  #0xffff, lsl #16
    b     L_gfwd_res
L_gfp_inv_p256:
    sub   sp, sp, #176
    stp   x22, x30, [sp, #160]
    stp   x0,  x1,  [sp, #0]
    stp   x2,  x3,  [sp, #16]
    movz  x22, #1
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #0]
    ldp   x6,  x7,  [sp, #16]
    bl    L_gfp_mul_fn
    stp   x0,  x1,  [sp, #32]
    stp   x2,  x3,  [sp, #48]
    movz  x22, #1
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #0]
    ldp   x6,  x7,  [sp, #16]
    bl    L_gfp_mul_fn
    stp   x0,  x1,  [sp, #64]
    stp   x2,  x3,  [sp, #80]
    movz  x22, #3
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #64]
    ldp   x6,  x7,  [sp, #80]
    bl    L_gfp_mul_fn
    stp   x0,  x1,  [sp, #128]
    stp   x2,  x3,  [sp, #144]
    movz  x22, #6
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #128]
    ldp   x6,  x7,  [sp, #144]
    bl    L_gfp_mul_fn
    movz  x22, #3
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #64]
    ldp   x6,  x7,  [sp, #80]
    bl    L_gfp_mul_fn
    stp   x0,  x1,  [sp, #128]
    stp   x2,  x3,  [sp, #144]
    movz  x22, #15
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #128]
    ldp   x6,  x7,  [sp, #144]
    bl    L_gfp_mul_fn
    stp   x0,  x1,  [sp, #96]
    stp   x2,  x3,  [sp, #112]
    movz  x22, #2
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #32]
    ldp   x6,  x7,  [sp, #48]
    bl    L_gfp_mul_fn
    stp   x0,  x1,  [sp, #128]
    stp   x2,  x3,  [sp, #144]
    movz  x22, #32
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #0]
    ldp   x6,  x7,  [sp, #16]
    bl    L_gfp_mul_fn
    movz  x22, #128
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #128]
    ldp   x6,  x7,  [sp, #144]
    bl    L_gfp_mul_fn
    movz  x22, #32
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #128]
    ldp   x6,  x7,  [sp, #144]
    bl    L_gfp_mul_fn
    movz  x22, #30
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #96]
    ldp   x6,  x7,  [sp, #112]
    bl    L_gfp_mul_fn
    movz  x22, #2
    bl    L_gfp_sqr_n
    ldp   x4,  x5,  [sp, #0]
    ldp   x6,  x7,  [sp, #16]
    bl    L_gfp_mul_fn
    ldp   x22, x30, [sp, #160]
    add   sp, sp, #176
    ret
L_gfp_sqr_n:
    mul   x9,  x0, x1
    mul   x10, x0, x2
    mul   x11, x0, x3
    umulh x16, x0, x1
    umulh x17, x0, x2
    umulh x12, x0, x3
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adc   x12, x12, xzr
    mul   x16, x1, x2
    mul   x17, x1, x3
    mul   x13, x2, x3
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, xzr
    adc   x14, xzr, xzr
    umulh x16, x1, x2
    umulh x17, x1, x3
    umulh x19, x2, x3
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adc   x14, x14, x19
    adds  x9,  x9,  x9
    adcs  x10, x10, x10
    adcs  x11, x11, x11
    adcs  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adc   x15, xzr, xzr
    mul   x8,  x0, x0
    umulh x16, x0, x0
    mul   x17, x1, x1
    umulh x19, x1, x1
    mul   x20, x2, x2
    umulh x6,  x2, x2
    mul   x4,  x3, x3
    umulh x5,  x3, x3
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adcs  x13, x13, x6
    adcs  x14, x14, x4
    adc   x15, x15, x5
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    b.cc  L_nr_sqrn
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x25
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x26
L_nr_sqrn:
    subs  x22, x22, #1
    b.ne  L_gfp_sqr_n
    ret
L_gfp_mul_fn:
    mul   x8,  x0, x4
    mul   x9,  x0, x5
    mul   x10, x0, x6
    mul   x11, x0, x7
    umulh x16, x0, x4
    umulh x17, x0, x5
    umulh x19, x0, x6
    umulh x12, x0, x7
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x12, x12, xzr
    mul   x16, x1, x4
    mul   x17, x1, x5
    mul   x19, x1, x6
    mul   x20, x1, x7
    adds  x9, x9, x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adc   x13, xzr, xzr
    umulh x16, x1, x4
    umulh x17, x1, x5
    umulh x19, x1, x6
    umulh x20, x1, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adc   x13, x13, x20
    mul   x16, x2, x4
    mul   x17, x2, x5
    mul   x19, x2, x6
    mul   x20, x2, x7
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adcs  x12, x12, x19
    adcs  x13, x13, x20
    adc   x14, xzr, xzr
    umulh x16, x2, x4
    umulh x17, x2, x5
    umulh x19, x2, x6
    umulh x20, x2, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adc   x14, x14, x20
    mul   x16, x3, x4
    mul   x17, x3, x5
    mul   x19, x3, x6
    mul   x20, x3, x7
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, x19
    adcs  x14, x14, x20
    adc   x15, xzr, xzr
    umulh x16, x3, x4
    umulh x17, x3, x5
    umulh x19, x3, x6
    umulh x20, x3, x7
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adcs  x14, x14, x19
    adc   x15, x15, x20
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    b.cc  L_nr_mulfn
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x25
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x26
L_nr_mulfn:
    ret

L_gfp_sqr_fn:
    mul   x9,  x0, x1
    mul   x10, x0, x2
    mul   x11, x0, x3
    umulh x16, x0, x1
    umulh x17, x0, x2
    umulh x12, x0, x3
    adds  x10, x10, x16
    adcs  x11, x11, x17
    adc   x12, x12, xzr
    mul   x16, x1, x2
    mul   x17, x1, x3
    mul   x13, x2, x3
    adds  x11, x11, x16
    adcs  x12, x12, x17
    adcs  x13, x13, xzr
    adc   x14, xzr, xzr
    umulh x16, x1, x2
    umulh x17, x1, x3
    umulh x19, x2, x3
    adds  x12, x12, x16
    adcs  x13, x13, x17
    adc   x14, x14, x19
    adds  x9,  x9,  x9
    adcs  x10, x10, x10
    adcs  x11, x11, x11
    adcs  x12, x12, x12
    adcs  x13, x13, x13
    adcs  x14, x14, x14
    adc   x15, xzr, xzr
    mul   x8,  x0, x0
    umulh x16, x0, x0
    mul   x17, x1, x1
    umulh x19, x1, x1
    mul   x20, x2, x2
    umulh x6,  x2, x2
    mul   x4,  x3, x3
    umulh x5,  x3, x3
    adds  x9,  x9,  x16
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adcs  x12, x12, x20
    adcs  x13, x13, x6
    adcs  x14, x14, x4
    adc   x15, x15, x5
    lsr   x17, x8, #32
    subs  x19, x8, x8, lsl #32
    sbc   x20, x8, x17
    adds  x9, x9, x8, lsl #32
    adcs  x10, x10, x17
    adcs  x11, x11, x19
    adc   x8, x20, xzr
    lsr   x17, x9, #32
    subs  x19, x9, x9, lsl #32
    sbc   x20, x9, x17
    adds  x10, x10, x9, lsl #32
    adcs  x11, x11, x17
    adcs  x8, x8, x19
    adc   x9, x20, xzr
    lsr   x17, x10, #32
    subs  x19, x10, x10, lsl #32
    sbc   x20, x10, x17
    adds  x11, x11, x10, lsl #32
    adcs  x8, x8, x17
    adcs  x9, x9, x19
    adc   x10, x20, xzr
    lsr   x17, x11, #32
    subs  x19, x11, x11, lsl #32
    sbc   x20, x11, x17
    adds  x8, x8, x11, lsl #32
    adcs  x9, x9, x17
    adcs  x10, x10, x19
    adc   x11, x20, xzr
    adds  x0,  x8,  x12
    adcs  x1,  x9,  x13
    adcs  x2,  x10, x14
    adcs  x3,  x11, x15
    b.cc  L_nr_sqrfn
    adds  x0,  x0,  #1
    sbcs  x1,  x1,  x25
    sbcs  x2,  x2,  xzr
    sbc   x3,  x3,  x26
L_nr_sqrfn:
    ret

grid_relay_step:
_grid_relay_step:
    cmp   x2,  x3
    csel  x4,  x3,  x2, hi
    lsr   x5,  x4,  #4
    cbz   x5,  L_relay_tail_chk
L_relay_u16:
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    subs  x5,  x5,  #1
    b.ne  L_relay_u16
L_relay_tail_chk:
    and   x5,  x4,  #15
    cbz   x5,  L_relay_done
L_relay_tail:
    ldp   x6,  x7,  [x0], #16
    ldp   x8,  x9,  [x0], #16
    lsr   x10, x6,  #27
    stp   x6,  x7,  [x1], #16
    stp   x8,  x9,  [x1], #16
    str   x10, [x1], #8
    subs  x5,  x5,  #1
    b.ne  L_relay_tail
L_relay_done:
    mov   x0,  x4
    ret

grid_home_step:
_grid_home_step:
    sub   sp, sp, #96
    stp   x19, x20, [sp, #0]
    stp   x21, x22, [sp, #16]
    stp   x23, x24, [sp, #32]
    stp   x25, x26, [sp, #48]
    stp   x27, x28, [sp, #64]
    stp   x29, x30, [sp, #80]
    ldr   x1,  [x0, #0]
    ldr   x2,  [x0, #8]
    ldr   x21, [x0, #32]
    ldr   x22, [x0, #40]
    cmp   x21, x22
    b.hs  L_home_done
    sub   x22, x22, x21
    cmp   x2,  x22
    csel  x2,  x22, x2, hi
    cbz   x2,  L_home_done
    ldr   x19, [x0, #16]
    ldr   x26, [x0, #24]
    add   x20, x26, x21, lsl #5
    ldr   x23, [x0, #48]
    ldr   x24, [x0, #56]
    ldr   x25, [x0, #64]
    movz  x28, #0x0ffc
    lsr   x29, x2,  #4
    cbz   x29, L_home_tail_chk
L_home_u16:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_0
    bl    L_home_walk_fn
L_hu16_0:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_1
    bl    L_home_walk_fn
L_hu16_1:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_2
    bl    L_home_walk_fn
L_hu16_2:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_3
    bl    L_home_walk_fn
L_hu16_3:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_4
    bl    L_home_walk_fn
L_hu16_4:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_5
    bl    L_home_walk_fn
L_hu16_5:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_6
    bl    L_home_walk_fn
L_hu16_6:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_7
    bl    L_home_walk_fn
L_hu16_7:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_8
    bl    L_home_walk_fn
L_hu16_8:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_9
    bl    L_home_walk_fn
L_hu16_9:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_10
    bl    L_home_walk_fn
L_hu16_10:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_11
    bl    L_home_walk_fn
L_hu16_11:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_12
    bl    L_home_walk_fn
L_hu16_12:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_13
    bl    L_home_walk_fn
L_hu16_13:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_14
    bl    L_home_walk_fn
L_hu16_14:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_hu16_15
    bl    L_home_walk_fn
L_hu16_15:
    subs  x29, x29, #1
    b.ne  L_home_u16
L_home_tail_chk:
    and   x29, x2,  #15
    cbz   x29, L_home_store
L_home_tail:
    ldp   x4,  x5,  [x1], #16
    ldp   x6,  x7,  [x1], #16
    lsr   x8,  x7,  #62
    bfi   x8,  x5,  #2,  #54
    ldr   x9,  [x19, x8, lsl #3]
    stp   x9,  x7,  [x20], #16
    stp   x6,  x4,  [x20], #16
    add   x21, x21, #1
    str   x21, [x19, x8, lsl #3]
    cbz   x9,  L_htail_ok
    bl    L_home_walk_fn
L_htail_ok:
    subs  x29, x29, #1
    b.ne  L_home_tail
L_home_store:
    str   x21, [x0, #32]
    str   x24, [x0, #56]
L_home_done:
    ldp   x29, x30, [sp, #80]
    ldp   x27, x28, [sp, #64]
    ldp   x25, x26, [sp, #48]
    ldp   x23, x24, [sp, #32]
    ldp   x21, x22, [sp, #16]
    ldp   x19, x20, [sp, #0]
    add   sp, sp, #96
    ret
L_home_walk_fn:
    lsr   x13, x7,  #25
    and   x14, x4,  x28
    movz  x3,  #512
L_home_walk:
    sub   x15, x9,  #1
    add   x15, x26, x15, lsl #5
    ldp   x16, x17, [x15, #0]
    eor   x17, x13, x17, lsr #25
    cbnz  x17, L_home_walk_cont
    ldp   x11, x12, [x15, #16]
    eor   x11, x11, x6
    and   x12, x12, x28
    eor   x12, x12, x14
    orr   x11, x11, x12
    cbz   x11, L_home_walk_cont
    cmp   x24, x25
    b.hs  L_home_walk_cont
    add   x12, x23, x24, lsl #4
    stp   x21, x9,  [x12, #0]
    add   x24, x24, #1
L_home_walk_cont:
    subs  x3,  x3,  #1
    csel  x9,  x16, xzr, ne
    cbnz  x9,  L_home_walk
    ret

grid_zero_heads:
_grid_zero_heads:
    lsr   x2,  x1,  #5
    cbz   x2,  L_zh_tail_chk
L_zh_u32:
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    stp   xzr, xzr, [x0], #16
    subs  x2,  x2,  #1
    b.ne  L_zh_u32
L_zh_tail_chk:
    and   x2,  x1,  #31
    cbz   x2,  L_zh_done
L_zh_tail:
    str   xzr, [x0], #8
    subs  x2,  x2,  #1
    b.ne  L_zh_tail
L_zh_done:
    ret
