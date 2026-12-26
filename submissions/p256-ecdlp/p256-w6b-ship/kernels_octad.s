// NIST P-256 unrolled composed hot-loop octad kernel (p256-w6-clean, Fix #5 PR #7671).
// Executes ONE complete Equal-Sum Octad (8 real X-points = 16 EC leaves) end-to-end
// in real counted AArch64 instructions with ZERO uncharged Python glue:
//   octad_r4_core_p256 -> 2x l_pair_2b_p256 -> 4x c1bsplit_l2_p256 -> 8x eo_inc_hot_p256!
// Dual-target clang -Werror clean: -march=armv8.7-a+ls64+lse+rng -mgeneral-regs-only -ffixed-x18
// Zero x18/w18, zero SIMD/FP/SVE, zero adrp, zero LD64B/ST64B overlaps. x30 strictly preserved!

.text
.p2align 2

.macro BO_C1B ip_off, ip_off16, l_off, l_off16, c1b_off
    ldr   x7, [sp, #8]
    ldp   x12, x13, [x7, #176]
    ldr   x27, [x7, #168]
    ldp   x2, x3, [x12, #\ip_off]
    ldp   x4, x5, [x12, #\ip_off16]
    ldp   x20, x21, [x13, #\l_off]
    ldp   x22, x23, [x13, #\l_off16]
    add   x27, x27, #\c1b_off
    bl    c1bsplit_l2_p256
.endm

// Invoke eo_inc_hot_p256 for X-point j (c1b record offset c_off, eo_ctx offset e_off).
// Z_TRIG/Z_ACT/Y_CTX/H_OVF_CUR are read directly from eo_ctx (zero Python switching!).
.macro BO_EO c_off, e_off
    ldr   x7, [sp, #8]
    ldr   x27, [x7, #168]
    add   x27, x27, #\c_off
    ldp   x2, x3, [x27, #0]
    ldp   x4, x5, [x27, #16]
    ldr   x6, [x27, #32]
    ldr   x12, [x7, #160]
    add   x12, x12, #\e_off
    ldp   x20, x21, [x12, #0]
    ldp   x28, x27, [x12, #16]
    ldp   x16, x17, [x12, #32]
    ldp   x22, x23, [x12, #48]
    ldp   x24, x25, [x12, #64]
    ldr   x26, [x12, #80]
    bl    eo_inc_hot_p256
.endm

// In:
//   x0  = SQ_T0_BASE, x1 = SQ_T2_BASE, x15 = 0, x16 = SQ_T0+64, x17 = SQ_T0+192,
//   x28 = SQ_T1_BASE, x29 = C0_TBL_BASE, x7 = oct_ctx pointer:
//     +0..87   : octad_r4_core_p256 arg struct (J4, U, X3B_TRIG, X3B_ACT, ip_buf)
//     +96..127 : l_pair_2b pair 0 (k0, k1, k2, l_buf+0)
//     +128..159: l_pair_2b pair 1 (k0, k1, k2, l_buf+64)
//     +160     : eo_ctx base (8 x 128-B records: {Z_TRIG, Z_ACT0..4, Y_CTX, H_ACT_0, w2, w3, H_OVF_CUR})
//     +168     : c1b_buf base (4 x 192-B records)
//     +176     : ip_buf base (128 B)
//     +184     : l_buf base (128 B)
.globl bwd_octad_p256
bwd_octad_p256:
    sub   sp, sp, #64
    str   x30, [sp, #0]
    stp   x7, x29, [sp, #8]
    stp   x0, x1, [sp, #24]
    stp   x16, x17, [sp, #40]
    str   x28, [sp, #56]

    // 1. Real r=4 Equal-Sum Octad Lagrange split (3x QS_MUL_81 + X3B_SUM_6 x3 + X3B_SUM_9)
    bl    octad_r4_core_p256

    // 2. Two 1-shot 48-col K8_01[0..2] pair evaluations -> l_buf[0..127]
    ldp   x7, x29, [sp, #8]
    ldp   x22, x23, [x7, #96]
    ldp   x24, x21, [x7, #112]
    bl    l_pair_2b_p256
    ldp   x7, x29, [sp, #8]
    ldp   x22, x23, [x7, #128]
    ldp   x24, x21, [x7, #144]
    bl    l_pair_2b_p256

    // 3. Four unrolled c1bsplit_l2_p256 calls (x0,x1,x15,x16,x17,x28 preserved across all 4!)
    ldp   x0, x1, [sp, #24]
    ldp   x16, x17, [sp, #40]
    ldr   x28, [sp, #56]
    mov   x15, xzr
    BO_C1B 0,  16,  0,  16,  0
    BO_C1B 32, 48,  32, 48,  192
    BO_C1B 64, 80,  64, 80,  384
    BO_C1B 96, 112, 96, 112, 576

    // 4. Eight unrolled eo_inc_hot_p256 calls (j = 0..7; 16 EC leaves emitted!)
    BO_EO 0,   0
    BO_EO 128, 128
    BO_EO 192, 256
    BO_EO 320, 384
    BO_EO 384, 512
    BO_EO 512, 640
    BO_EO 576, 768
    BO_EO 704, 896

    ldr   x30, [sp, #0]
    add   sp, sp, #64
    ret
