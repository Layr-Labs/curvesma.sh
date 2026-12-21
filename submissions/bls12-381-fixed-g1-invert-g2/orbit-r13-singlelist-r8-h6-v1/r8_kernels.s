// Exact 28-GPR Scalar ARMv8.0-A 11-mul Proth-Shoup + 6-insn red6_pm Lazy Radix-8 DIF & DIT
// Zero SIMD/NEON, zero x18 (Darwin safe), zero x29/x30 inside loop.
//
// void r8_dif_asm(u128_s *out_base, size_t s8, size_t n_blocks, size_t step_bytes,
//                 const tw_s *tw_arr, const tw_s *w8_consts, uint64_t q1, uint64_t d_j)
// Args: x0=out_base, x1=s8, x2=n_blocks, x3=step_bytes, x4=tw_arr, x5=w8_consts, x6=q1, x7=d_j
// w8_consts layout: [0]=W4 (32B), [1]=c_plus (32B), [2]=c_minus (32B)
// tw_s layout: w0(0), w1(8), wp0(16), wp1(24)

.text
.align 4
.globl _r8_dif_asm
_r8_dif_asm:
    cbz     x1, L_dif_ret
    cbz     x2, L_dif_ret
    sub     sp, sp, #160
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x7,  x0,  [sp, #112]    // #112=d_j, #120=out_cur
    lsl     x12, x1, #4             // s8_bytes = s8 * 16
    stp     x12, x1,  [sp, #128]    // #128=s8_bytes, #136=k_rem
    stp     x2,  x4,  [sp, #144]    // #144=n_blocks, #152=twk
    mov     x8,  x5                 // x8 = w8_consts
    mov     x5,  x3                 // x5 = step_bytes
    mov     x9,  x6                 // x9 = q1
    lsl     x10, x9, #2             // x10 = q4_hi
    lsl     x11, x9, #3             // x11 = q8_hi
    lsl     x4,  x12, #2            // x4 = s8_4 = 4 * s8_bytes

L_dif_k_loop:
    ldp     x0,  x12, [sp, #120]    // x0 = p0, x12 = s8_bytes
    add     x1,  x0,  x12           // p1
    add     x2,  x1,  x12           // p2
    add     x3,  x2,  x12           // p3
    ldp     x6,  x7,  [sp, #144]    // x6 = n_blocks, x7 = twk

L_dif_blk_loop:
    // Available free regs (16): x12, x13, x14, x15, x16, x17, x19..x28
    // 1. Load (x1, x5) -> u1(x12,x13), d1(x14,x15)
    ldp     x12, x13, [x1]
    add     x28, x1,  x4
    ldp     x14, x15, [x28]
    adds    x16, x12, #4
    adc     x17, x13, x10
    subs    x16, x16, x14
    sbc     x17, x17, x15           // d1 = (x16, x17)
    adds    x12, x12, x14
    adc     x13, x13, x15           // u1 = (x12, x13)
    // Now u1=(x12,x13), d1=(x16,x17). Free: x14,x15, x19..x28 (12 regs)

    // 2. Load (x3, x7) -> u3(x14,x15), d3(x19,x20)
    ldp     x14, x15, [x3]
    add     x28, x3,  x4
    ldp     x21, x22, [x28]
    adds    x19, x14, #4
    adc     x20, x15, x10
    subs    x19, x19, x21
    sbc     x20, x20, x22           // d3 = (x19, x20)
    adds    x14, x14, x21
    adc     x15, x15, x22           // u3 = (x14, x15)
    // Live: u1(12,13), u3(14,15), d1(16,17), d3(19,20). Free: x21..x28 (8 regs)

    // 3. s = shoup15(d1 + d3, c_plus) -> (x21, x22)
    adds    x23, x16, x19
    adc     x24, x17, x20
    ldp     x25, x26, [x8, #48]     // cp.wp
    umulh   x21, x23, x26
    umulh   x22, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x21
    adc     x28, x28, xzr
    adds    x27, x27, x22
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #32]     // cp.w
    mul     x21, x23, x25
    umulh   x22, x23, x25
    madd    x22, x23, x26, x22
    madd    x22, x24, x25, x22
    madd    x28, x27, x9,  x28
    subs    x21, x21, x27
    sbc     x22, x22, x28           // s = (x21, x22)
    // Live: u1(12,13), u3(14,15), d1(16,17), d3(19,20), s(21,22). Free: x23..x28 (6 regs)

    // 4. t_in = d1 + 8q - d3 -> (x16, x17) (kills d1, d3!)
    adds    x23, x16, #8
    adc     x24, x17, x11
    subs    x16, x23, x19
    sbc     x17, x24, x20           // t_in = (x16, x17); d1, d3 dead -> x19, x20 free!
    // t = shoup15(t_in, c_minus) -> (x19, x20)
    ldp     x25, x26, [x8, #80]     // cm.wp
    umulh   x19, x16, x26
    umulh   x20, x17, x25
    mul     x27, x17, x26
    umulh   x28, x17, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #64]     // cm.w
    mul     x19, x16, x25
    umulh   x20, x16, x25
    madd    x20, x16, x26, x20
    madd    x20, x17, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28           // t = (x19, x20)

    // 5. b1 = s + t, b3 = s + 4q - t -> spill to [sp, #80], [sp, #96]
    adds    x23, x21, x19
    adc     x24, x22, x20
    stp     x23, x24, [sp, #80]     // spill b1
    adds    x23, x21, #4
    adc     x24, x22, x10
    subs    x23, x23, x19
    sbc     x24, x24, x20
    stp     x23, x24, [sp, #96]     // spill b3
    // Live: u1(12,13), u3(14,15). Free: x16,x17,x19..x28 (12 regs)

    // 6. a1 = u1 + u3 -> (x12, x13), a3 = shoup15(u1 + 8q - u3, W4) -> (x14, x15)
    adds    x16, x12, #8
    adc     x17, x13, x11
    subs    x16, x16, x14
    sbc     x17, x17, x15           // x16,x17 = u1 + 8q - u3
    adds    x12, x12, x14
    adc     x13, x13, x15           // a1 = (x12, x13)
    ldp     x25, x26, [x8, #16]     // W4.wp
    umulh   x14, x16, x26
    umulh   x15, x17, x25
    mul     x27, x17, x26
    umulh   x28, x17, x26
    adds    x27, x27, x14
    adc     x28, x28, xzr
    adds    x27, x27, x15
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #0]      // W4.w
    mul     x14, x16, x25
    umulh   x15, x16, x25
    madd    x15, x16, x26, x15
    madd    x15, x17, x25, x15
    madd    x28, x27, x9,  x28
    subs    x14, x14, x27
    sbc     x15, x15, x28           // a3 = (x14, x15)
    // Live: a1(12,13), a3(14,15). Free: 12 regs (x16,x17,x19..x28)

    // 7. Load (x2, x6) FIRST -> u2(x16,x17), v6(x19,x20)
    ldp     x16, x17, [x2]
    add     x28, x2,  x4
    ldp     x21, x22, [x28]
    adds    x23, x16, #4
    adc     x24, x17, x10
    subs    x23, x23, x21
    sbc     x24, x24, x22           // x23,x24 = x2 + 4q - x6
    adds    x16, x16, x21
    adc     x17, x17, x22           // u2 = (x16, x17)
    // v6 = shoup15(x23, x24, W4) -> (x19, x20)
    ldp     x25, x26, [x8, #16]     // W4.wp
    umulh   x19, x23, x26
    umulh   x20, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #0]      // W4.w
    mul     x19, x23, x25
    umulh   x20, x23, x25
    madd    x20, x23, x26, x20
    madd    x20, x24, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28           // v6 = (x19, x20)
    // Live: a1(12,13), a3(14,15), u2(16,17), v6(19,20). Free: x21..x28 (8 regs)

    // 8. Load (x0, x4) -> u0(x21,x22), v4(x23,x24)
    ldp     x21, x22, [x0]
    add     x28, x0,  x4
    ldp     x25, x26, [x28]
    add     x27, x10, x11           // q12_hi = q4_hi + q8_hi
    adds    x23, x21, #12
    adc     x24, x22, x27
    subs    x23, x23, x25
    sbc     x24, x24, x26           // v4 = (x23, x24)
    adds    x21, x21, x25
    adc     x22, x22, x26           // u0 = (x21, x22)
    // Live: a1(12,13), a3(14,15), u2(16,17), v6(19,20), u0(21,22), v4(23,24). Free: x25..x28 (4 regs)
    // Notice v4(23,24), v6(19,20) wait while out0..3 stores! If we had 6 free regs (instead of 4), wait:
    // After a0, a2 replace u0, u2:
    // out0 = red6(a0 + a1) -> needs ONLY x25,x26,x27,x28 (4 regs: 2 for a0+a1, 1 for d_j, 1 for xh/m -> wait: xh and m overwrite!).
    // So out1 OVERWRITES a0(21,22) directly, freeing 2 regs (wait: a1(12,13) is still needed until line 12 of shoup15 if we put t_in in a0, OR put t_in in (x25,x26) and overwrite a0,a1? Let's check!).
    // Let's trace:
    // Compute a2 first into (x16,x17) using (x25,x26):
    adds    x25, x21, #12
    adc     x26, x22, x27
    subs    x25, x25, x16
    sbc     x26, x26, x17           // x25,x26 = a2
    adds    x21, x21, x16
    adc     x22, x22, x17           // x21,x22 = a0
    mov     x16, x25
    mov     x17, x26
    // Actually:
    // out0 = red6(a0 + a1):
    adds    x25, x21, x12
    adc     x26, x22, x13           // x25,x26 = a0 + a1
    ldr     x28, [sp, #112]         // d_j
    lsr     x27, x26, #58
    and     x26, x26, #0x3ffffffffffffff
    mul     x28, x27, x28
    add     x26, x26, x28, lsl #21
    subs    x25, x25, x27
    sbc     x26, x26, xzr
    stp     x25, x26, [x0]          // store out0!
    // Now compute out1 = shoup15(a0 + 16q - a1, tw4): a0(21,22) and a1(12,13) are BOTH DEAD after a0+16q-a1!
    lsl     x27, x9, #4             // q16_hi
    adds    x25, x21, #16
    adc     x26, x22, x27
    subs    x21, x25, x12
    sbc     x22, x26, x13           // x21,x22 = t_in; x12,x13 (a1) are NOW DEAD -> 6 free regs (12,13,25,26,27,28)!
    ldp     x25, x26, [x7, #112]    // tw4.wp (3*32 + 16 = 112)
    umulh   x12, x21, x26
    umulh   x13, x22, x25
    mul     x27, x22, x26
    umulh   x28, x22, x26
    adds    x27, x27, x12
    adc     x28, x28, xzr
    adds    x27, x27, x13
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #96]     // tw4.w
    mul     x12, x21, x25
    umulh   x13, x21, x25
    madd    x13, x21, x26, x13
    madd    x13, x22, x25, x13
    madd    x28, x27, x9,  x28
    subs    x12, x12, x27
    sbc     x13, x13, x28
    stp     x12, x13, [x1]          // store out1!
    // Now live: a3(14,15), a2(16,17), v6(19,20), v4(23,24). Free: 8 regs (12,13,21,22,25..28)!
    // if we kept a2 in (x16,x17) via:
    //   adds x25, x21, #12; adc x26, x22, x27; subs x25, x25, x16; sbc x26, x26, x17
    //   adds x21, x21, x16; adc x22, x22, x17
    //   adds x25, x21, x16; adc x26, x22, x17  (x25,x26 = a0!)
    //   adds x27, x21, #12; adc x28, x22, x27 ... (clobbers q12_hi in x27!) -> wait: just overwrite u2(16,17) last? Still 2 adds + 4 subs.
    //   compute out2, out3 cleanly with (x16,x17)=a2, (x14,x15)=a3!
    // out2 = shoup15(a2 + a3, tw2) -> (x21, x22)
    adds    x21, x16, x14
    adc     x22, x17, x15
    ldp     x25, x26, [x7, #48]     // tw2.wp (1*32 + 16 = 48)
    umulh   x12, x21, x26
    umulh   x13, x22, x25
    mul     x27, x22, x26
    umulh   x28, x22, x26
    adds    x27, x27, x12
    adc     x28, x28, xzr
    adds    x27, x27, x13
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #32]     // tw2.w
    mul     x12, x21, x25
    umulh   x13, x21, x25
    madd    x13, x21, x26, x13
    madd    x13, x22, x25, x13
    madd    x28, x27, x9,  x28
    subs    x12, x12, x27
    sbc     x13, x13, x28
    stp     x12, x13, [x2]          // store out2!

    // out3 = shoup15(a2 - a3, tw6) (NO BIAS!)
    subs    x21, x16, x14
    sbc     x22, x17, x15
    ldp     x25, x26, [x7, #176]    // tw6.wp (5*32 + 16 = 176)
    umulh   x12, x21, x26
    umulh   x13, x22, x25
    mul     x27, x22, x26
    umulh   x28, x22, x26
    adds    x27, x27, x12
    adc     x28, x28, xzr
    adds    x27, x27, x13
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #160]    // tw6.w
    mul     x12, x21, x25
    umulh   x13, x21, x25
    madd    x13, x21, x26, x13
    madd    x13, x22, x25, x13
    madd    x28, x27, x9,  x28
    subs    x12, x12, x27
    sbc     x13, x13, x28
    stp     x12, x13, [x3]          // store out3!

    // Now live: v6(19,20), v4(23,24). Reload b1(12,13), b3(14,15)!
    ldp     x12, x13, [sp, #80]
    ldp     x14, x15, [sp, #96]
    // b0 = v4 + v6 -> (x16,x17), b2 = v4 + 4q - v6 -> (x23,x24) (overwrites v4!)
    adds    x16, x23, x19
    adc     x17, x24, x20
    adds    x25, x23, #4
    adc     x26, x24, x10
    subs    x23, x25, x19
    sbc     x24, x26, x20           // b2 = (x23, x24); v4,v6 dead!
    // Live: b1(12,13), b3(14,15), b0(16,17), b2(23,24). Free: 8 regs (19..22, 25..28)

    // out4 = shoup15(b0 + b1, tw1)
    adds    x21, x16, x12
    adc     x22, x17, x13
    ldp     x25, x26, [x7, #16]     // tw1.wp
    umulh   x19, x21, x26
    umulh   x20, x22, x25
    mul     x27, x22, x26
    umulh   x28, x22, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #0]      // tw1.w
    mul     x19, x21, x25
    umulh   x20, x21, x25
    madd    x20, x21, x26, x20
    madd    x20, x22, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28
    add     x27, x0,  x4
    stp     x19, x20, [x27]         // store out4!

    // out5 = shoup15(b0 - b1, tw5) (NO BIAS!)
    subs    x21, x16, x12
    sbc     x22, x17, x13
    ldp     x25, x26, [x7, #144]    // tw5.wp (4*32 + 16 = 144)
    umulh   x19, x21, x26
    umulh   x20, x22, x25
    mul     x27, x22, x26
    umulh   x28, x22, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #128]    // tw5.w
    mul     x19, x21, x25
    umulh   x20, x21, x25
    madd    x20, x21, x26, x20
    madd    x20, x22, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28
    add     x27, x1,  x4
    stp     x19, x20, [x27]         // store out5!

    // out6 = shoup15(b2 + b3, tw3)
    adds    x21, x23, x14
    adc     x22, x24, x15
    ldp     x25, x26, [x7, #80]     // tw3.wp (2*32 + 16 = 80)
    umulh   x19, x21, x26
    umulh   x20, x22, x25
    mul     x27, x22, x26
    umulh   x28, x22, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #64]     // tw3.w
    mul     x19, x21, x25
    umulh   x20, x21, x25
    madd    x20, x21, x26, x20
    madd    x20, x22, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28
    add     x27, x2,  x4
    stp     x19, x20, [x27]         // store out6!

    // out7 = shoup15(b2 - b3, tw7) (NO BIAS!)
    subs    x21, x23, x14
    sbc     x22, x24, x15
    ldp     x25, x26, [x7, #208]    // tw7.wp (6*32 + 16 = 208)
    umulh   x19, x21, x26
    umulh   x20, x22, x25
    mul     x27, x22, x26
    umulh   x28, x22, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #192]    // tw7.w
    mul     x19, x21, x25
    umulh   x20, x21, x25
    madd    x20, x21, x26, x20
    madd    x20, x22, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28
    add     x27, x3,  x4
    stp     x19, x20, [x27]         // store out7!

    // Pointer increments + loop branch
    add     x0,  x0,  x5
    add     x1,  x1,  x5
    add     x2,  x2,  x5
    add     x3,  x3,  x5
    subs    x6,  x6,  #1
    b.ne    L_dif_blk_loop

    // Outer loop update
    ldr     x12, [sp, #120]
    add     x12, x12, #16
    str     x12, [sp, #120]
    add     x7,  x7,  #224          // 7 * 32B
    str     x7,  [sp, #152]
    ldr     x13, [sp, #136]
    subs    x13, x13, #1
    str     x13, [sp, #136]
    b.ne    L_dif_k_loop

    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    add     sp, sp, #160
L_dif_ret:
    ret

// void r8_dit_asm(u128_s *out_base, size_t s8, size_t n_blocks, size_t step_bytes,
//                 const tw_s *tw_arr, const tw_s *iw8_consts, uint64_t q1, uint64_t d_j)
.align 4
.globl _r8_dit_asm
_r8_dit_asm:
    cbz     x1, L_dit_ret
    cbz     x2, L_dit_ret
    sub     sp, sp, #160
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    stp     x7,  x0,  [sp, #112]    // #112=d_j, #120=out_cur
    lsl     x12, x1, #4             // s8_bytes = s8 * 16
    stp     x12, x1,  [sp, #128]    // #128=s8_bytes, #136=k_rem
    stp     x2,  x4,  [sp, #144]    // #144=n_blocks, #152=twk
    mov     x8,  x5                 // x8 = iw8_consts
    mov     x5,  x3                 // x5 = step_bytes
    mov     x9,  x6                 // x9 = q1
    lsl     x10, x9, #2             // x10 = q4_hi
    lsl     x11, x9, #3             // x11 = q8_hi
    lsl     x4,  x12, #2            // x4 = s8_4 = 4 * s8_bytes

L_dit_k_loop:
    ldp     x0,  x12, [sp, #120]    // x0 = p0, x12 = s8_bytes
    add     x1,  x0,  x12           // p1
    add     x2,  x1,  x12           // p2
    add     x3,  x2,  x12           // p3
    ldp     x6,  x7,  [sp, #144]    // x6 = n_blocks, x7 = twk

L_dit_blk_loop:
    // 1. Load & twiddle lanes 4, 5 -> y4(12,13), y5(14,15)
    add     x28, x0,  x4
    ldp     x16, x17, [x28]
    ldp     x25, x26, [x7, #16]     // tw1.wp
    umulh   x12, x16, x26
    umulh   x13, x17, x25
    mul     x27, x17, x26
    umulh   x28, x17, x26
    adds    x27, x27, x12
    adc     x28, x28, xzr
    adds    x27, x27, x13
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #0]      // tw1.w
    mul     x12, x16, x25
    umulh   x13, x16, x25
    madd    x13, x16, x26, x13
    madd    x13, x17, x25, x13
    madd    x28, x27, x9,  x28
    subs    x12, x12, x27
    sbc     x13, x13, x28           // y4 = (x12, x13)

    add     x28, x1,  x4
    ldp     x16, x17, [x28]
    ldp     x25, x26, [x7, #144]    // tw5.wp
    umulh   x14, x16, x26
    umulh   x15, x17, x25
    mul     x27, x17, x26
    umulh   x28, x17, x26
    adds    x27, x27, x14
    adc     x28, x28, xzr
    adds    x27, x27, x15
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #128]    // tw5.w
    mul     x14, x16, x25
    umulh   x15, x16, x25
    madd    x15, x16, x26, x15
    madd    x15, x17, x25, x15
    madd    x28, x27, x9,  x28
    subs    x14, x14, x27
    sbc     x15, x15, x28           // y5 = (x14, x15)

    // b0 = y4 + y5 -> (x12,x13), b1 = y4 + 4q - y5 -> (x16,x17)
    adds    x16, x12, #4
    adc     x17, x13, x10
    subs    x16, x16, x14
    sbc     x17, x17, x15           // b1 = (x16, x17)
    adds    x12, x12, x14
    adc     x13, x13, x15           // b0 = (x12, x13)

    // 2. Load & twiddle lanes 6, 7 -> y6(14,15), y7(19,20)
    add     x28, x2,  x4
    ldp     x21, x22, [x28]
    ldp     x25, x26, [x7, #80]     // tw3.wp
    umulh   x14, x21, x26
    umulh   x15, x22, x25
    mul     x27, x22, x26
    umulh   x28, x22, x26
    adds    x27, x27, x14
    adc     x28, x28, xzr
    adds    x27, x27, x15
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #64]     // tw3.w
    mul     x14, x21, x25
    umulh   x15, x21, x25
    madd    x15, x21, x26, x15
    madd    x15, x22, x25, x15
    madd    x28, x27, x9,  x28
    subs    x14, x14, x27
    sbc     x15, x15, x28           // y6 = (x14, x15)

    add     x28, x3,  x4
    ldp     x21, x22, [x28]
    ldp     x25, x26, [x7, #208]    // tw7.wp
    umulh   x19, x21, x26
    umulh   x20, x22, x25
    mul     x27, x22, x26
    umulh   x28, x22, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #192]    // tw7.w
    mul     x19, x21, x25
    umulh   x20, x21, x25
    madd    x20, x21, x26, x20
    madd    x20, x22, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28           // y7 = (x19, x20)

    // b2 = y6 + y7 -> (x14,x15), d6 = y6 + 4q - y7 -> (x19,x20)
    adds    x21, x14, #4
    adc     x22, x15, x10
    subs    x21, x21, x19
    sbc     x22, x22, x20           // d6 = (x21,x22)
    adds    x14, x14, x19
    adc     x15, x15, x20           // b2 = (x14,x15)
    // Live: b0(12,13), b2(14,15), b1(16,17), d6(21,22). Free: 8 regs (19,20, 23..28)

    // 3. s = shoup15(b1 + d6, ic_plus) -> (x19, x20)
    adds    x23, x16, x21
    adc     x24, x17, x22
    ldp     x25, x26, [x8, #48]     // ic_plus.wp
    umulh   x19, x23, x26
    umulh   x20, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #32]     // ic_plus.w
    mul     x19, x23, x25
    umulh   x20, x23, x25
    madd    x20, x23, x26, x20
    madd    x20, x24, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28           // s = (x19, x20)

    // 4. t = shoup15(b1 + 8q - d6, ic_minus) -> (x16, x17) (kills b1, d6!)
    adds    x23, x16, #8
    adc     x24, x17, x11
    subs    x23, x23, x21
    sbc     x24, x24, x22           // t_in = (x23, x24); x16,x17,x21,x22 free!
    ldp     x25, x26, [x8, #80]     // ic_minus.wp
    umulh   x16, x23, x26
    umulh   x17, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x16
    adc     x28, x28, xzr
    adds    x27, x27, x17
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #64]     // ic_minus.w
    mul     x16, x23, x25
    umulh   x17, x23, x25
    madd    x17, x23, x26, x17
    madd    x17, x24, x25, x17
    madd    x28, x27, x9,  x28
    subs    x16, x16, x27
    sbc     x17, x17, x28           // t = (x16, x17)

    // 5. v5 = s + t, v7 = s + 4q - t -> SPILL v5, v7 to [sp, #80], [sp, #96]!
    adds    x21, x19, x16
    adc     x22, x20, x17
    stp     x21, x22, [sp, #80]     // spill v5
    adds    x21, x19, #4
    adc     x22, x20, x10
    subs    x21, x21, x16
    sbc     x22, x22, x17
    stp     x21, x22, [sp, #96]     // spill v7

    // 6. v4 = b0 + b2 -> (x12,x13), v6 = shoup15(b0 + 8q - b2, iw4) -> (x14,x15)
    adds    x23, x12, #8
    adc     x24, x13, x11
    subs    x23, x23, x14
    sbc     x24, x24, x15           // x23,x24 = b0 + 8q - b2
    adds    x12, x12, x14
    adc     x13, x13, x15           // v4 = (x12, x13)
    ldp     x25, x26, [x8, #16]     // iw4.wp
    umulh   x14, x23, x26
    umulh   x15, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x14
    adc     x28, x28, xzr
    adds    x27, x27, x15
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #0]      // iw4.w
    mul     x14, x23, x25
    umulh   x15, x23, x25
    madd    x15, x23, x26, x15
    madd    x15, x24, x25, x15
    madd    x28, x27, x9,  x28
    subs    x14, x14, x27
    sbc     x15, x15, x28           // v6 = (x14, x15)
    // Live: v4(12,13), v6(14,15). Free: 12 regs (16,17,19..28)

    // 7. Load & twiddle lanes 2, 3 FIRST -> y2(16,17), y3(19,20) -> a2(16,17), a3(19,20)
    ldp     x23, x24, [x2]
    ldp     x25, x26, [x7, #48]     // tw2.wp
    umulh   x16, x23, x26
    umulh   x17, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x16
    adc     x28, x28, xzr
    adds    x27, x27, x17
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #32]     // tw2.w
    mul     x16, x23, x25
    umulh   x17, x23, x25
    madd    x17, x23, x26, x17
    madd    x17, x24, x25, x17
    madd    x28, x27, x9,  x28
    subs    x16, x16, x27
    sbc     x17, x17, x28           // y2 = (x16, x17)

    ldp     x23, x24, [x3]
    ldp     x25, x26, [x7, #176]    // tw6.wp
    umulh   x19, x23, x26
    umulh   x20, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #160]    // tw6.w
    mul     x19, x23, x25
    umulh   x20, x23, x25
    madd    x20, x23, x26, x20
    madd    x20, x24, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28           // y3 = (x19, x20)

    adds    x23, x16, #4
    adc     x24, x17, x10
    subs    x23, x23, x19
    sbc     x24, x24, x20           // x23,x24 = y2 + 4q - y3
    adds    x16, x16, x19
    adc     x17, x17, x20           // a2 = (x16, x17)
    ldp     x25, x26, [x8, #16]     // iw4.wp
    umulh   x19, x23, x26
    umulh   x20, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #0]      // iw4.w
    mul     x19, x23, x25
    umulh   x20, x23, x25
    madd    x20, x23, x26, x20
    madd    x20, x24, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28           // a3 = (x19, x20)
    // Live: v4(12,13), v6(14,15), a2(16,17), a3(19,20). Free: 8 regs (21..28)

    // 8. Load & twiddle lane 1 FIRST -> y1(21,22), then reduce lane 0 (red6) -> y0(23,24)
    ldp     x23, x24, [x1]
    ldp     x25, x26, [x7, #112]    // tw4.wp
    umulh   x21, x23, x26
    umulh   x22, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x21
    adc     x28, x28, xzr
    adds    x27, x27, x22
    adc     x28, x28, xzr
    ldp     x25, x26, [x7, #96]     // tw4.w
    mul     x21, x23, x25
    umulh   x22, x23, x25
    madd    x22, x23, x26, x22
    madd    x22, x24, x25, x22
    madd    x28, x27, x9,  x28
    subs    x21, x21, x27
    sbc     x22, x22, x28           // y1 = (x21, x22)

    ldp     x25, x26, [x0]
    ldr     x28, [sp, #112]         // d_j
    lsr     x27, x26, #58
    and     x24, x26, #0x3ffffffffffffff
    mul     x28, x27, x28
    add     x24, x24, x28, lsl #21
    subs    x23, x25, x27
    sbc     x24, x24, xzr           // y0 = (x23, x24)
    // Live: v4(12,13), v6(14,15), a2(16,17), a3(19,20), y1(21,22), y0(23,24). Free: 4 regs (25..28)

    // 9. a0 = y0 + y1 -> (x23,x24), a1 = y0 + 16q - y1 -> (x21,x22)
    lsl     x27, x9, #4             // q16_hi
    adds    x25, x23, #16
    adc     x26, x24, x27
    subs    x25, x25, x21
    sbc     x26, x26, x22           // x25,x26 = a1
    adds    x23, x23, x21
    adc     x24, x24, x22           // a0 = (x23, x24)
    mov     x21, x25
    mov     x22, x26
    // Form u0 = a0 + a2 -> (x25,x26), u2 = a0 + 12q - a2 -> (x16,x17)! Then store out0, out4, out2, out6 (frees v4, v6, u0, u2!)
    add     x27, x10, x11           // q12_hi
    adds    x25, x23, x16
    adc     x26, x24, x17           // u0 = (x25,x26)
    adds    x28, x23, #12
    adc     x27, x24, x27
    subs    x16, x28, x16
    sbc     x17, x27, x17           // u2 = (x16,x17); a0(23,24), a2 dead!
    // out0 = u0 + v4 -> [x0], out4 = u0 + 16q - v4 -> [x0 + x4]
    adds    x23, x25, x12
    adc     x24, x26, x13
    stp     x23, x24, [x0]
    lsl     x27, x9, #4
    adds    x23, x25, #16
    adc     x24, x26, x27
    subs    x23, x23, x12
    sbc     x24, x24, x13
    add     x28, x0,  x4
    stp     x23, x24, [x28]
    // out2 = u2 + v6 -> [x2], out6 = u2 - v6 -> [x2 + x4] (NO BIAS!)
    adds    x23, x16, x14
    adc     x24, x17, x15
    stp     x23, x24, [x2]
    subs    x23, x16, x14
    sbc     x24, x17, x15
    add     x28, x2,  x4
    stp     x23, x24, [x28]
    // Now only a3(19,20), a1(21,22) live! Reload v5(12,13), v7(14,15)!
    ldp     x12, x13, [sp, #80]
    ldp     x14, x15, [sp, #96]
    // u1 = a1 + a3 -> (x16,x17), u3 = a1 - a3 -> (x21,x22) (NO BIAS!)
    adds    x16, x21, x19
    adc     x17, x22, x20
    subs    x21, x21, x19
    sbc     x22, x22, x20
    // out1 = u1 + v5 -> [x1], out5 = u1 - v5 -> [x1 + x4] (NO BIAS!)
    adds    x23, x16, x12
    adc     x24, x17, x13
    stp     x23, x24, [x1]
    subs    x23, x16, x12
    sbc     x24, x17, x13
    add     x28, x1,  x4
    stp     x23, x24, [x28]
    // out3 = u3 + v7 -> [x3], out7 = u3 - v7 -> [x3 + x4] (NO BIAS!)
    adds    x23, x21, x14
    adc     x24, x22, x15
    stp     x23, x24, [x3]
    subs    x23, x21, x14
    sbc     x24, x22, x15
    add     x28, x3,  x4
    stp     x23, x24, [x28]

    add     x0,  x0,  x5
    add     x1,  x1,  x5
    add     x2,  x2,  x5
    add     x3,  x3,  x5
    subs    x6,  x6,  #1
    b.ne    L_dit_blk_loop

    ldr     x12, [sp, #120]
    add     x12, x12, #16
    str     x12, [sp, #120]
    add     x7,  x7,  #224
    str     x7,  [sp, #152]
    ldr     x13, [sp, #136]
    subs    x13, x13, #1
    str     x13, [sp, #136]
    b.ne    L_dit_k_loop

    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    add     sp, sp, #160
L_dit_ret:
    ret
// void r8_dit_m1_skip_asm(u128_s *out_base, size_t n_blocks, const tw_s *iw8_consts, uint64_t q1)
// Exact m = 1 (s8 = 1, step = 128 bytes) inverse Radix-8 DIT stage right after mont122_lazy ([0, 1.25q)):
// skips all 7 external twiddle shoup15 calls and lane-0 red6_pm (166 literal inner-loop insns <= 228 Ir).
.align 4
.globl _r8_dit_m1_skip_asm
_r8_dit_m1_skip_asm:
    cbz     x1, L_m1_ret
    sub     sp, sp, #112
    stp     x19, x20, [sp, #0]
    stp     x21, x22, [sp, #16]
    stp     x23, x24, [sp, #32]
    stp     x25, x26, [sp, #48]
    stp     x27, x28, [sp, #64]
    mov     x8,  x2                 // x8 = iw8_consts
    mov     x9,  x3                 // x9 = q1
    lsl     x10, x9, #2             // x10 = q4_hi
    lsl     x11, x9, #3             // x11 = q8_hi

L_m1_blk_loop:
    // 1. Load y4, y5 directly in [0, 1.25q) -> b0(12,13), b1(16,17)
    ldp     x12, x13, [x0, #64]     // y4
    ldp     x14, x15, [x0, #80]     // y5
    adds    x16, x12, #4
    adc     x17, x13, x10
    subs    x16, x16, x14
    sbc     x17, x17, x15           // b1 = y4 + 4q - y5
    adds    x12, x12, x14
    adc     x13, x13, x15           // b0 = y4 + y5

    // 2. Load y6, y7 directly -> b2(14,15), d6(21,22)
    ldp     x14, x15, [x0, #96]     // y6
    ldp     x19, x20, [x0, #112]    // y7
    adds    x21, x14, #4
    adc     x22, x15, x10
    subs    x21, x21, x19
    sbc     x22, x22, x20           // d6 = y6 + 4q - y7
    adds    x14, x14, x19
    adc     x15, x15, x20           // b2 = y6 + y7

    // 3. s = shoup15(b1 + d6, ic_plus) -> (x19, x20)
    adds    x23, x16, x21
    adc     x24, x17, x22
    ldp     x25, x26, [x8, #48]     // ic_plus.wp
    umulh   x19, x23, x26
    umulh   x20, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #32]     // ic_plus.w
    mul     x19, x23, x25
    umulh   x20, x23, x25
    madd    x20, x23, x26, x20
    madd    x20, x24, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28

    // 4. t = shoup15(b1 + 8q - d6, ic_minus) -> (x16, x17)
    adds    x23, x16, #8
    adc     x24, x17, x11
    subs    x23, x23, x21
    sbc     x24, x24, x22
    ldp     x25, x26, [x8, #80]     // ic_minus.wp
    umulh   x16, x23, x26
    umulh   x17, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x16
    adc     x28, x28, xzr
    adds    x27, x27, x17
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #64]     // ic_minus.w
    mul     x16, x23, x25
    umulh   x17, x23, x25
    madd    x17, x23, x26, x17
    madd    x17, x24, x25, x17
    madd    x28, x27, x9,  x28
    subs    x16, x16, x27
    sbc     x17, x17, x28

    // 5. Spill v5 = s + t, v7 = s + 4q - t
    adds    x21, x19, x16
    adc     x22, x20, x17
    stp     x21, x22, [sp, #80]
    adds    x21, x19, #4
    adc     x22, x20, x10
    subs    x21, x21, x16
    sbc     x22, x22, x17
    stp     x21, x22, [sp, #96]

    // 6. v4 = b0 + b2 -> (12,13), v6 = shoup15(b0 + 8q - b2, iw4) -> (14,15)
    adds    x23, x12, #8
    adc     x24, x13, x11
    subs    x23, x23, x14
    sbc     x24, x24, x15
    adds    x12, x12, x14
    adc     x13, x13, x15
    ldp     x25, x26, [x8, #16]     // iw4.wp
    umulh   x14, x23, x26
    umulh   x15, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x14
    adc     x28, x28, xzr
    adds    x27, x27, x15
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #0]      // iw4.w
    mul     x14, x23, x25
    umulh   x15, x23, x25
    madd    x15, x23, x26, x15
    madd    x15, x24, x25, x15
    madd    x28, x27, x9,  x28
    subs    x14, x14, x27
    sbc     x15, x15, x28

    // 7. Load y2, y3 directly -> a2(16,17), a3(19,20)
    ldp     x16, x17, [x0, #32]     // y2
    ldp     x19, x20, [x0, #48]     // y3
    adds    x23, x16, #4
    adc     x24, x17, x10
    subs    x23, x23, x19
    sbc     x24, x24, x20
    adds    x16, x16, x19
    adc     x17, x17, x20
    ldp     x25, x26, [x8, #16]     // iw4.wp
    umulh   x19, x23, x26
    umulh   x20, x24, x25
    mul     x27, x24, x26
    umulh   x28, x24, x26
    adds    x27, x27, x19
    adc     x28, x28, xzr
    adds    x27, x27, x20
    adc     x28, x28, xzr
    ldp     x25, x26, [x8, #0]      // iw4.w
    mul     x19, x23, x25
    umulh   x20, x23, x25
    madd    x20, x23, x26, x20
    madd    x20, x24, x25, x20
    madd    x28, x27, x9,  x28
    subs    x19, x19, x27
    sbc     x20, x20, x28

    // 8. Load y0, y1 directly -> a0(23,24), a1(21,22)
    ldp     x23, x24, [x0, #0]      // y0
    ldp     x21, x22, [x0, #16]     // y1
    lsl     x27, x9, #4             // q16_hi
    adds    x25, x23, #16
    adc     x26, x24, x27
    subs    x25, x25, x21
    sbc     x26, x26, x22           // a1
    adds    x23, x23, x21
    adc     x24, x24, x22           // a0
    mov     x21, x25
    mov     x22, x26

    // 9. Combine & store all 8 outputs (direct offsets [x0, #0..#112])
    add     x27, x10, x11           // q12_hi
    adds    x25, x23, x16
    adc     x26, x24, x17           // u0
    adds    x28, x23, #12
    adc     x27, x24, x27
    subs    x16, x28, x16
    sbc     x17, x27, x17           // u2
    adds    x23, x25, x12
    adc     x24, x26, x13
    stp     x23, x24, [x0, #0]      // out0
    lsl     x27, x9, #4
    adds    x23, x25, #16
    adc     x24, x26, x27
    subs    x23, x23, x12
    sbc     x24, x24, x13
    stp     x23, x24, [x0, #64]     // out4
    adds    x23, x16, x14
    adc     x24, x17, x15
    stp     x23, x24, [x0, #32]     // out2
    subs    x23, x16, x14
    sbc     x24, x17, x15
    stp     x23, x24, [x0, #96]     // out6
    ldp     x12, x13, [sp, #80]     // v5
    ldp     x14, x15, [sp, #96]     // v7
    adds    x16, x21, x19
    adc     x17, x22, x20           // u1
    subs    x21, x21, x19
    sbc     x22, x22, x20           // u3
    adds    x23, x16, x12
    adc     x24, x17, x13
    stp     x23, x24, [x0, #16]     // out1
    subs    x23, x16, x12
    sbc     x24, x17, x13
    stp     x23, x24, [x0, #80]     // out5
    adds    x23, x21, x14
    adc     x24, x22, x15
    stp     x23, x24, [x0, #48]     // out3
    subs    x23, x21, x14
    sbc     x24, x22, x15
    stp     x23, x24, [x0, #112]    // out7

    add     x0,  x0,  #128
    subs    x1,  x1,  #1
    b.ne    L_m1_blk_loop

    ldp     x19, x20, [sp, #0]
    ldp     x21, x22, [sp, #16]
    ldp     x23, x24, [sp, #32]
    ldp     x25, x26, [sp, #48]
    ldp     x27, x28, [sp, #64]
    add     sp, sp, #112
L_m1_ret:
    ret

// Exact 28-GPR Scalar ARMv8.0-A Iterative Proth-Shoup (w, w'=floor(w*2^128/q)) Twiddle Builder
// Emits `count` 32B entries at byte stride `stride_bytes` using exact 129-bit Barrett R_q = 2^128 + R_lo
// (25 insns) + 32B store (3 insns) + shoup15 step with 3 branchless cond-subs (27 insns) + loop (2 insns)
// -> exact 19 + 57*count dynamic scalar ARMv8.0-A insns (<= 76*count <= 150*count charged Ir for all count >= 1).
//
// void shoup_twid_build_loop_asm(tw_s *out_ptr, size_t count, size_t stride_bytes,
//                                const u128_s *w_init, const tw_s *step_p, const u128_s *R_lo, uint64_t q1)
// Args: x0=out_ptr, x1=count, x2=stride_bytes, x3=w_init, x4=step_p, x5=R_lo, x6=q1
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
    adds    x14, x14, x19
    adc     x27, x27, x20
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
    subs    x12, x19, #1
    sbcs    x13, x20, x6
    csel    x19, x12, x19, hs
    csel    x20, x13, x20, hs
    subs    x12, x19, #1
    sbcs    x13, x20, x6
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
