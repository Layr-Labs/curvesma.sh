// v51c Option-A single-group SoA8 radix-2 TOP butterfly kernels (pure-1D Harvey leftover stage).
// Replace the rem=2 R4 layer: 1 call per sub-transform, block-constant scalar twiddle (w, w').
// SoA8: each "point" is 8 contiguous u64 columns (one ld64b). The two radix-2 halves are at
// [A + v*64] (a0) and [A + stride + v*64] (a1), for v = 0..nb-1.
// Args: x0=A, x1=nb (SoA8 vectors), x2=stride (bytes to paired half), x3=w, x4=wp (Shoup
//        wp=round(w*2^64/q); for w=1 pass wp=mu=round(2^64/q) => Barrett shrink), x5=q, x6=mu.
// Shoup(a,w,wp) = a*w - smulh(a,wp)*q  (exact signed Montgomery-free, |.|<= ~1.5q for |a|<=3q).
// CT (pre-twiddle, hi->lo): a1t = Shoup(a1,w,wp); out0 = a0 + a1t; out1 = a0 - a1t.
// GS (post-twiddle, lo->hi): s = a0 + a1; d = a0 - a1; out0 = Shoup(s,1,mu) (Barrett shrink);
//        out1 = Shoup(d,w,wp).  All GS outputs strictly in (-0.26q, +1.26q) for a0,a1 in (-0.26q,1.26q).
.text
.p2align 4
.globl _ntt61_r2_ct_top_soa8_ls64_asm
_ntt61_r2_ct_top_soa8_ls64_asm:
    cbz x1,L_r2ct_ret
    mov x9,sp
    sub x10,x9,#128
    and sp,x10,#-64
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    stp x25,x26,[sp,#48]
    str x9,[sp,#96]
    mov x24,x3            // w
    mov x25,x4            // wp
    mov x26,x5            // q
    mov x22,x0            // a0 ptr
    add x23,x0,x2         // a1 ptr
    mov x19,x1            // nb
L_r2ct_loop:
    ld64b x8,[x23]        // a1 -> x8..x15
    smulh x16,x8,x25
    mul x17,x8,x24
    msub x8,x16,x26,x17
    smulh x16,x9,x25
    mul x17,x9,x24
    msub x9,x16,x26,x17
    smulh x16,x10,x25
    mul x17,x10,x24
    msub x10,x16,x26,x17
    smulh x16,x11,x25
    mul x17,x11,x24
    msub x11,x16,x26,x17
    smulh x16,x12,x25
    mul x17,x12,x24
    msub x12,x16,x26,x17
    smulh x16,x13,x25
    mul x17,x13,x24
    msub x13,x16,x26,x17
    smulh x16,x14,x25
    mul x17,x14,x24
    msub x14,x16,x26,x17
    smulh x16,x15,x25
    mul x17,x15,x24
    msub x15,x16,x26,x17
    ld64b x0,[x22]        // a0 -> x0..x7
    add x16,x0,x8
    sub x8,x0,x8
    mov x0,x16
    add x16,x1,x9
    sub x9,x1,x9
    mov x1,x16
    add x16,x2,x10
    sub x10,x2,x10
    mov x2,x16
    add x16,x3,x11
    sub x11,x3,x11
    mov x3,x16
    add x16,x4,x12
    sub x12,x4,x12
    mov x4,x16
    add x16,x5,x13
    sub x13,x5,x13
    mov x5,x16
    add x16,x6,x14
    sub x14,x6,x14
    mov x6,x16
    add x16,x7,x15
    sub x15,x7,x15
    mov x7,x16
    st64b x0,[x22]
    st64b x8,[x23]
    add x22,x22,#64
    add x23,x23,#64
    subs x19,x19,#1
    b.ne L_r2ct_loop
    ldp x19,x20,[sp,#0]
    ldp x21,x22,[sp,#16]
    ldp x23,x24,[sp,#32]
    ldp x25,x26,[sp,#48]
    ldr x9,[sp,#96]
    mov sp,x9
L_r2ct_ret:
    ret
.p2align 4
.globl _ntt61_r2_gs_top_soa8_ls64_asm
_ntt61_r2_gs_top_soa8_ls64_asm:
    cbz x1,L_r2gs_ret
    mov x9,sp
    sub x10,x9,#128
    and sp,x10,#-64
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    stp x25,x26,[sp,#48]
    stp x27,x28,[sp,#64]
    str x9,[sp,#96]
    mov x24,x3            // w
    mov x25,x4            // wp
    mov x26,x5            // q
    mov x27,x6            // mu
    mov x22,x0            // a0 ptr
    add x23,x0,x2         // a1 ptr
    mov x19,x1            // nb
L_r2gs_loop:
    ld64b x0,[x22]        // a0 -> x0..x7
    ld64b x8,[x23]        // a1 -> x8..x15
    add x16,x0,x8         // s col0
    sub x8,x0,x8          // d col0
    smulh x17,x16,x27
    msub x0,x17,x26,x16   // out0 col0 = barrett(s)
    smulh x16,x8,x25
    mul x17,x8,x24
    msub x8,x16,x26,x17   // out1 col0 = Shoup(d,w,wp)
    add x16,x1,x9
    sub x9,x1,x9
    smulh x17,x16,x27
    msub x1,x17,x26,x16
    smulh x16,x9,x25
    mul x17,x9,x24
    msub x9,x16,x26,x17
    add x16,x2,x10
    sub x10,x2,x10
    smulh x17,x16,x27
    msub x2,x17,x26,x16
    smulh x16,x10,x25
    mul x17,x10,x24
    msub x10,x16,x26,x17
    add x16,x3,x11
    sub x11,x3,x11
    smulh x17,x16,x27
    msub x3,x17,x26,x16
    smulh x16,x11,x25
    mul x17,x11,x24
    msub x11,x16,x26,x17
    add x16,x4,x12
    sub x12,x4,x12
    smulh x17,x16,x27
    msub x4,x17,x26,x16
    smulh x16,x12,x25
    mul x17,x12,x24
    msub x12,x16,x26,x17
    add x16,x5,x13
    sub x13,x5,x13
    smulh x17,x16,x27
    msub x5,x17,x26,x16
    smulh x16,x13,x25
    mul x17,x13,x24
    msub x13,x16,x26,x17
    add x16,x6,x14
    sub x14,x6,x14
    smulh x17,x16,x27
    msub x6,x17,x26,x16
    smulh x16,x14,x25
    mul x17,x14,x24
    msub x14,x16,x26,x17
    add x16,x7,x15
    sub x15,x7,x15
    smulh x17,x16,x27
    msub x7,x17,x26,x16
    smulh x16,x15,x25
    mul x17,x15,x24
    msub x15,x16,x26,x17
    st64b x0,[x22]
    st64b x8,[x23]
    add x22,x22,#64
    add x23,x23,#64
    subs x19,x19,#1
    b.ne L_r2gs_loop
    ldp x19,x20,[sp,#0]
    ldp x21,x22,[sp,#16]
    ldp x23,x24,[sp,#32]
    ldp x25,x26,[sp,#48]
    ldp x27,x28,[sp,#64]
    ldr x9,[sp,#96]
    mov sp,x9
L_r2gs_ret:
    ret
