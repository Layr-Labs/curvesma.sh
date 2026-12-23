// Audited Scalar ARMv8.7-A (+ls64) Auxiliary, Bulk-Copy, Shoup-PW, Slice-Add, Radix & Merge-Scan Kernels for v44.
// Zero SIMD/NEON, zero ELF-only directives, explicit 64B alignment on every ld64b/st64b.
.text
.p2align 4
.globl _pw_mul_122_ls64_asm
_pw_mul_122_ls64_asm:
    cbz x3,L_pw4_ret
    sub sp,sp,#96
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    stp x25,x26,[sp,#48]
    stp x27,x28,[sp,#64]
    stp x29,x30,[sp,#80]
    mov x24,x0
    mov x25,x1
    mov x26,x2
    mov x27,x3
    mov x28,x4
L_pw4_loop:
    ld64b x0,[x24]
    ld64b x8,[x25]
    add x24,x24,#64
    add x25,x25,#64
    mul x22,x0,x8
    umulh x23,x0,x8
    mul x16,x1,x9
    umulh x17,x1,x9
    mul x18,x0,x9
    umulh x19,x0,x9
    mul x20,x1,x8
    umulh x21,x1,x8
    adds x23,x23,x18
    adcs x16,x16,x19
    adc x17,x17,xzr
    adds x23,x23,x20
    adcs x16,x16,x21
    adc x17,x17,xzr
    neg x18,x22
    mul x19,x18,x28
    umulh x20,x18,x28
    cmp x22,#1
    adcs x23,x23,x19
    adcs x16,x16,x20
    adc x17,x17,xzr
    neg x18,x23
    mul x19,x18,x28
    umulh x20,x18,x28
    cmp x23,#1
    adcs x16,x16,x19
    adc x17,x17,x20
    mul x29,x2,x10
    umulh x30,x2,x10
    mul x18,x3,x11
    umulh x19,x3,x11
    mul x0,x2,x11
    umulh x1,x2,x11
    mul x8,x3,x10
    umulh x9,x3,x10
    adds x30,x30,x0
    adcs x18,x18,x1
    adc x19,x19,xzr
    adds x30,x30,x8
    adcs x18,x18,x9
    adc x19,x19,xzr
    neg x0,x29
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x29,#1
    adcs x30,x30,x1
    adcs x18,x18,x8
    adc x19,x19,xzr
    neg x0,x30
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x30,#1
    adcs x18,x18,x1
    adc x19,x19,x8
    mul x29,x4,x12
    umulh x30,x4,x12
    mul x20,x5,x13
    umulh x21,x5,x13
    mul x0,x4,x13
    umulh x1,x4,x13
    mul x8,x5,x12
    umulh x9,x5,x12
    adds x30,x30,x0
    adcs x20,x20,x1
    adc x21,x21,xzr
    adds x30,x30,x8
    adcs x20,x20,x9
    adc x21,x21,xzr
    neg x0,x29
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x29,#1
    adcs x30,x30,x1
    adcs x20,x20,x8
    adc x21,x21,xzr
    neg x0,x30
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x30,#1
    adcs x20,x20,x1
    adc x21,x21,x8
    mul x29,x6,x14
    umulh x30,x6,x14
    mul x22,x7,x15
    umulh x23,x7,x15
    mul x0,x6,x15
    umulh x1,x6,x15
    mul x8,x7,x14
    umulh x9,x7,x14
    adds x30,x30,x0
    adcs x22,x22,x1
    adc x23,x23,xzr
    adds x30,x30,x8
    adcs x22,x22,x9
    adc x23,x23,xzr
    neg x0,x29
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x29,#1
    adcs x30,x30,x1
    adcs x22,x22,x8
    adc x23,x23,xzr
    neg x0,x30
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x30,#1
    adcs x22,x22,x1
    adc x23,x23,x8
    st64b x16,[x26]
    add x26,x26,#64
    subs x27,x27,#1
    b.ne L_pw4_loop
    ldp x19,x20,[sp,#0]
    ldp x21,x22,[sp,#16]
    ldp x23,x24,[sp,#32]
    ldp x25,x26,[sp,#48]
    ldp x27,x28,[sp,#64]
    ldp x29,x30,[sp,#80]
    add sp,sp,#96
L_pw4_ret:
    ret

.p2align 4
.globl _pw_mul_shoup_122_ls64_asm
_pw_mul_shoup_122_ls64_asm:
    cbz x3,L_pws_ret
    sub sp,sp,#64
    stp x19,x24,[sp,#0]
    stp x25,x26,[sp,#16]
    stp x27,x28,[sp,#32]
    mov x24,x0
    mov x25,x1
    mov x26,x2
    mov x27,x3
    mov x28,x4
L_pws_loop:
    ld64b x0,[x24]
    add x24,x24,#64
    ld64b x8,[x25]
    add x25,x25,#64
    umulh x16,x0,x11
    umulh x17,x1,x10
    mul x18,x1,x11
    umulh x19,x1,x11
    adds x18,x18,x16
    adc x19,x19,xzr
    adds x18,x18,x17
    adc x19,x19,xzr
    mul x16,x0,x8
    umulh x17,x0,x8
    madd x17,x0,x9,x17
    madd x17,x1,x8,x17
    madd x19,x18,x28,x19
    subs x0,x16,x18
    sbc x1,x17,x19
    umulh x16,x2,x15
    umulh x17,x3,x14
    mul x18,x3,x15
    umulh x19,x3,x15
    adds x18,x18,x16
    adc x19,x19,xzr
    adds x18,x18,x17
    adc x19,x19,xzr
    mul x16,x2,x12
    umulh x17,x2,x12
    madd x17,x2,x13,x17
    madd x17,x3,x12,x17
    madd x19,x18,x28,x19
    subs x2,x16,x18
    sbc x3,x17,x19
    ld64b x8,[x25]
    add x25,x25,#64
    umulh x16,x4,x11
    umulh x17,x5,x10
    mul x18,x5,x11
    umulh x19,x5,x11
    adds x18,x18,x16
    adc x19,x19,xzr
    adds x18,x18,x17
    adc x19,x19,xzr
    mul x16,x4,x8
    umulh x17,x4,x8
    madd x17,x4,x9,x17
    madd x17,x5,x8,x17
    madd x19,x18,x28,x19
    subs x4,x16,x18
    sbc x5,x17,x19
    umulh x16,x6,x15
    umulh x17,x7,x14
    mul x18,x7,x15
    umulh x19,x7,x15
    adds x18,x18,x16
    adc x19,x19,xzr
    adds x18,x18,x17
    adc x19,x19,xzr
    mul x16,x6,x12
    umulh x17,x6,x12
    madd x17,x6,x13,x17
    madd x17,x7,x12,x17
    madd x19,x18,x28,x19
    subs x6,x16,x18
    sbc x7,x17,x19
    st64b x0,[x26]
    add x26,x26,#64
    subs x27,x27,#1
    b.ne L_pws_loop
    ldp x19,x24,[sp,#0]
    ldp x25,x26,[sp,#16]
    ldp x27,x28,[sp,#32]
    add sp,sp,#64
L_pws_ret:
    ret

.p2align 4
.globl _shoup_precomp_122_ls64_asm
_shoup_precomp_122_ls64_asm:
    cbz x2,L_spc_ret
    sub sp,sp,#80
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    stp x25,x26,[sp,#48]
    stp x27,x28,[sp,#64]
    mov x19,x0
    mov x20,x1
    mov x21,x2
    mov x22,x4
    mov x23,#1
    ldp x25,x26,[x3,#0]
    ldr x27,[x3,#16]
L_spc_loop:
    ld64b x0,[x19]
    add x19,x19,#64
    subs x12,x0,#1
    sbcs x13,x1,x22
    csel x8,x12,x0,hs
    csel x9,x13,x1,hs
    umulh x12,x8,x25
    mul x13,x8,x26
    umulh x14,x8,x26
    mul x15,x9,x25
    umulh x16,x9,x25
    mul x17,x9,x26
    umulh x18,x9,x26
    adds x12,x12,x13
    adcs x14,x14,x17
    adc x18,x18,xzr
    adds x12,x12,x15
    adcs x14,x14,x16
    adc x18,x18,xzr
    mul x15,x8,x27
    umulh x16,x8,x27
    madd x16,x9,x27,x16
    adds x14,x14,x15
    adc x18,x18,x16
    extr x10,x14,x12,#58
    extr x11,x18,x14,#58
    madd x15,x10,x22,x11
    subs x16,xzr,x10
    sbc x17,xzr,x15
    subs xzr,x16,#1
    sbcs xzr,x17,x22
    csel x16,x23,xzr,hs
    adds x10,x10,x16
    adc x11,x11,xzr
    subs x0,x2,#1
    sbcs x1,x3,x22
    csel x12,x0,x2,hs
    csel x13,x1,x3,hs
    umulh x0,x12,x25
    mul x1,x12,x26
    umulh x16,x12,x26
    mul x17,x13,x25
    umulh x18,x13,x25
    mul x24,x13,x26
    umulh x28,x13,x26
    adds x0,x0,x1
    adcs x16,x16,x24
    adc x28,x28,xzr
    adds x0,x0,x17
    adcs x16,x16,x18
    adc x28,x28,xzr
    mul x17,x12,x27
    umulh x18,x12,x27
    madd x18,x13,x27,x18
    adds x16,x16,x17
    adc x28,x28,x18
    extr x14,x16,x0,#58
    extr x15,x28,x16,#58
    madd x17,x14,x22,x15
    subs x18,xzr,x14
    sbc x24,xzr,x17
    subs xzr,x18,#1
    sbcs xzr,x24,x22
    csel x18,x23,xzr,hs
    adds x14,x14,x18
    adc x15,x15,xzr
    st64b x8,[x20]
    add x20,x20,#64
    subs x12,x4,#1
    sbcs x13,x5,x22
    csel x8,x12,x4,hs
    csel x9,x13,x5,hs
    umulh x12,x8,x25
    mul x13,x8,x26
    umulh x14,x8,x26
    mul x15,x9,x25
    umulh x16,x9,x25
    mul x17,x9,x26
    umulh x18,x9,x26
    adds x12,x12,x13
    adcs x14,x14,x17
    adc x18,x18,xzr
    adds x12,x12,x15
    adcs x14,x14,x16
    adc x18,x18,xzr
    mul x15,x8,x27
    umulh x16,x8,x27
    madd x16,x9,x27,x16
    adds x14,x14,x15
    adc x18,x18,x16
    extr x10,x14,x12,#58
    extr x11,x18,x14,#58
    madd x15,x10,x22,x11
    subs x16,xzr,x10
    sbc x17,xzr,x15
    subs xzr,x16,#1
    sbcs xzr,x17,x22
    csel x16,x23,xzr,hs
    adds x10,x10,x16
    adc x11,x11,xzr
    subs x0,x6,#1
    sbcs x1,x7,x22
    csel x12,x0,x6,hs
    csel x13,x1,x7,hs
    umulh x0,x12,x25
    mul x1,x12,x26
    umulh x16,x12,x26
    mul x17,x13,x25
    umulh x18,x13,x25
    mul x24,x13,x26
    umulh x28,x13,x26
    adds x0,x0,x1
    adcs x16,x16,x24
    adc x28,x28,xzr
    adds x0,x0,x17
    adcs x16,x16,x18
    adc x28,x28,xzr
    mul x17,x12,x27
    umulh x18,x12,x27
    madd x18,x13,x27,x18
    adds x16,x16,x17
    adc x28,x28,x18
    extr x14,x16,x0,#58
    extr x15,x28,x16,#58
    madd x17,x14,x22,x15
    subs x18,xzr,x14
    sbc x24,xzr,x17
    subs xzr,x18,#1
    sbcs xzr,x24,x22
    csel x18,x23,xzr,hs
    adds x14,x14,x18
    adc x15,x15,xzr
    st64b x8,[x20]
    add x20,x20,#64
    subs x21,x21,#1
    b.ne L_spc_loop
    ldp x19,x20,[sp,#0]
    ldp x21,x22,[sp,#16]
    ldp x23,x24,[sp,#32]
    ldp x25,x26,[sp,#48]
    ldp x27,x28,[sp,#64]
    add sp,sp,#80
L_spc_ret:
    ret

.p2align 4
.globl _vec_add_shoup32_mod2q_ls64_asm
_vec_add_shoup32_mod2q_ls64_asm:
    cbz x2,L_vas_ret
    sub sp,sp,#16
    stp x19,x24,[sp,#0]
    lsl x24,x3,#1
L_vas_loop:
    ld64b x4,[x0]
    ld64b x12,[x1]
    add x1,x1,#64
    adds x4,x4,x12
    adc x5,x5,x13
    subs x14,x4,#2
    sbcs x15,x5,x24
    csel x4,x14,x4,hs
    csel x5,x15,x5,hs
    adds x6,x6,x16
    adc x7,x7,x17
    subs x14,x6,#2
    sbcs x15,x7,x24
    csel x6,x14,x6,hs
    csel x7,x15,x7,hs
    ld64b x12,[x1]
    add x1,x1,#64
    adds x8,x8,x12
    adc x9,x9,x13
    subs x14,x8,#2
    sbcs x15,x9,x24
    csel x8,x14,x8,hs
    csel x9,x15,x9,hs
    adds x10,x10,x16
    adc x11,x11,x17
    subs x14,x10,#2
    sbcs x15,x11,x24
    csel x10,x14,x10,hs
    csel x11,x15,x11,hs
    st64b x4,[x0]
    add x0,x0,#64
    subs x2,x2,#1
    b.ne L_vas_loop
    ldp x19,x24,[sp,#0]
    add sp,sp,#16
L_vas_ret:
    ret

.p2align 4
.globl _pw_ratmerge_direct_ls64_asm
_pw_ratmerge_direct_ls64_asm:
    cbz x5,L_rm4_ret
    sub sp,sp,#96
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    stp x25,x26,[sp,#48]
    stp x27,x28,[sp,#64]
    stp x29,x30,[sp,#80]
    mov x24,x0
    mov x25,x1
    mov x26,x4
    mov x27,x5
    mov x28,x6
    mov x29,x2
    mov x30,x3
L_rm4_loop:
    ld64b x0,[x24]
    ld64b x8,[x25]
    add x24,x24,#64
    add x25,x25,#64
    mul x22,x0,x8
    umulh x23,x0,x8
    mul x16,x1,x9
    umulh x17,x1,x9
    mul x18,x0,x9
    umulh x19,x0,x9
    mul x20,x1,x8
    umulh x21,x1,x8
    adds x23,x23,x18
    adcs x16,x16,x19
    adc x17,x17,xzr
    adds x23,x23,x20
    adcs x16,x16,x21
    adc x17,x17,xzr
    ldp x0,x1,[x29,#0]
    ldp x8,x9,[x30,#0]
    mul x18,x0,x8
    umulh x19,x0,x8
    mul x20,x1,x9
    umulh x21,x1,x9
    adds x22,x22,x18
    adcs x23,x23,x19
    adcs x16,x16,x20
    adc x17,x17,x21
    mul x18,x0,x9
    umulh x19,x0,x9
    mul x20,x1,x8
    umulh x21,x1,x8
    adds x23,x23,x18
    adcs x16,x16,x19
    adc x17,x17,xzr
    adds x23,x23,x20
    adcs x16,x16,x21
    adc x17,x17,xzr
    neg x18,x22
    mul x19,x18,x28
    umulh x20,x18,x28
    cmp x22,#1
    adcs x23,x23,x19
    adcs x16,x16,x20
    adc x17,x17,xzr
    neg x18,x23
    mul x19,x18,x28
    umulh x20,x18,x28
    cmp x23,#1
    adcs x16,x16,x19
    adc x17,x17,x20
    mul x22,x2,x10
    umulh x23,x2,x10
    mul x18,x3,x11
    umulh x19,x3,x11
    mul x0,x2,x11
    umulh x1,x2,x11
    mul x8,x3,x10
    umulh x9,x3,x10
    adds x23,x23,x0
    adcs x18,x18,x1
    adc x19,x19,xzr
    adds x23,x23,x8
    adcs x18,x18,x9
    adc x19,x19,xzr
    ldp x2,x3,[x29,#16]
    ldp x10,x11,[x30,#16]
    mul x0,x2,x10
    umulh x1,x2,x10
    mul x8,x3,x11
    umulh x9,x3,x11
    adds x22,x22,x0
    adcs x23,x23,x1
    adcs x18,x18,x8
    adc x19,x19,x9
    mul x0,x2,x11
    umulh x1,x2,x11
    mul x8,x3,x10
    umulh x9,x3,x10
    adds x23,x23,x0
    adcs x18,x18,x1
    adc x19,x19,xzr
    adds x23,x23,x8
    adcs x18,x18,x9
    adc x19,x19,xzr
    neg x0,x22
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x22,#1
    adcs x23,x23,x1
    adcs x18,x18,x8
    adc x19,x19,xzr
    neg x0,x23
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x23,#1
    adcs x18,x18,x1
    adc x19,x19,x8
    mul x22,x4,x12
    umulh x23,x4,x12
    mul x20,x5,x13
    umulh x21,x5,x13
    mul x0,x4,x13
    umulh x1,x4,x13
    mul x8,x5,x12
    umulh x9,x5,x12
    adds x23,x23,x0
    adcs x20,x20,x1
    adc x21,x21,xzr
    adds x23,x23,x8
    adcs x20,x20,x9
    adc x21,x21,xzr
    ldp x4,x5,[x29,#32]
    ldp x12,x13,[x30,#32]
    mul x0,x4,x12
    umulh x1,x4,x12
    mul x8,x5,x13
    umulh x9,x5,x13
    adds x22,x22,x0
    adcs x23,x23,x1
    adcs x20,x20,x8
    adc x21,x21,x9
    mul x0,x4,x13
    umulh x1,x4,x13
    mul x8,x5,x12
    umulh x9,x5,x12
    adds x23,x23,x0
    adcs x20,x20,x1
    adc x21,x21,xzr
    adds x23,x23,x8
    adcs x20,x20,x9
    adc x21,x21,xzr
    neg x0,x22
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x22,#1
    adcs x23,x23,x1
    adcs x20,x20,x8
    adc x21,x21,xzr
    neg x0,x23
    mul x1,x0,x28
    umulh x8,x0,x28
    cmp x23,#1
    adcs x20,x20,x1
    adc x21,x21,x8
    mul x0,x6,x14
    umulh x1,x6,x14
    mul x22,x7,x15
    umulh x23,x7,x15
    mul x2,x6,x15
    umulh x3,x6,x15
    mul x8,x7,x14
    umulh x9,x7,x14
    adds x1,x1,x2
    adcs x22,x22,x3
    adc x23,x23,xzr
    adds x1,x1,x8
    adcs x22,x22,x9
    adc x23,x23,xzr
    ldp x6,x7,[x29,#48]
    ldp x14,x15,[x30,#48]
    mul x2,x6,x14
    umulh x3,x6,x14
    mul x8,x7,x15
    umulh x9,x7,x15
    adds x0,x0,x2
    adcs x1,x1,x3
    adcs x22,x22,x8
    adc x23,x23,x9
    mul x2,x6,x15
    umulh x3,x6,x15
    mul x8,x7,x14
    umulh x9,x7,x14
    adds x1,x1,x2
    adcs x22,x22,x3
    adc x23,x23,xzr
    adds x1,x1,x8
    adcs x22,x22,x9
    adc x23,x23,xzr
    neg x2,x0
    mul x3,x2,x28
    umulh x8,x2,x28
    cmp x0,#1
    adcs x1,x1,x3
    adcs x22,x22,x8
    adc x23,x23,xzr
    neg x2,x1
    mul x3,x2,x28
    umulh x8,x2,x28
    cmp x1,#1
    adcs x22,x22,x3
    adc x23,x23,x8
    st64b x16,[x26]
    add x26,x26,#64
    add x29,x29,#64
    add x30,x30,#64
    subs x27,x27,#1
    b.ne L_rm4_loop
    ldp x19,x20,[sp,#0]
    ldp x21,x22,[sp,#16]
    ldp x23,x24,[sp,#32]
    ldp x25,x26,[sp,#48]
    ldp x27,x28,[sp,#64]
    ldp x29,x30,[sp,#80]
    add sp,sp,#96
L_rm4_ret:
    ret

.p2align 4
.globl _res_overlap_add_red_ls64_asm
_res_overlap_add_red_ls64_asm:
    cbz x2,L_oar_ret
    sub sp,sp,#48
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    mov x19,x0
    mov x20,x1
    mov x21,x2
    mov x22,x3
    mov x23,x4
L_oar_loop:
    ld64b x0,[x19]
    ld64b x8,[x20]
    add x20,x20,#64
    umulh x16,x1,x22
    mul x17,x16,x23
    subs x0,x0,x16
    sbc x1,x1,x17
    umulh x16,x9,x22
    mul x17,x16,x23
    subs x8,x8,x16
    sbc x9,x9,x17
    adds x0,x0,x8
    adc x1,x1,x9
    umulh x16,x3,x22
    mul x17,x16,x23
    subs x2,x2,x16
    sbc x3,x3,x17
    umulh x16,x11,x22
    mul x17,x16,x23
    subs x10,x10,x16
    sbc x11,x11,x17
    adds x2,x2,x10
    adc x3,x3,x11
    umulh x16,x5,x22
    mul x17,x16,x23
    subs x4,x4,x16
    sbc x5,x5,x17
    umulh x16,x13,x22
    mul x17,x16,x23
    subs x12,x12,x16
    sbc x13,x13,x17
    adds x4,x4,x12
    adc x5,x5,x13
    umulh x16,x7,x22
    mul x17,x16,x23
    subs x6,x6,x16
    sbc x7,x7,x17
    umulh x16,x15,x22
    mul x17,x16,x23
    subs x14,x14,x16
    sbc x15,x15,x17
    adds x6,x6,x14
    adc x7,x7,x15
    st64b x0,[x19]
    add x19,x19,#64
    subs x21,x21,#1
    b.ne L_oar_loop
    ldp x19,x20,[sp,#0]
    ldp x21,x22,[sp,#16]
    ldp x23,x24,[sp,#32]
    add sp,sp,#48
L_oar_ret:
    ret

.p2align 4
.globl _bulk_copy_512b_ls64_asm
_bulk_copy_512b_ls64_asm:
    cbz x2,L_bc64_ret
L_bc64_loop:
    ld64b x8,[x1]
    st64b x8,[x0]
    add x1,x1,#64
    add x0,x0,#64
    ld64b x8,[x1]
    st64b x8,[x0]
    add x1,x1,#64
    add x0,x0,#64
    ld64b x8,[x1]
    st64b x8,[x0]
    add x1,x1,#64
    add x0,x0,#64
    ld64b x8,[x1]
    st64b x8,[x0]
    add x1,x1,#64
    add x0,x0,#64
    ld64b x8,[x1]
    st64b x8,[x0]
    add x1,x1,#64
    add x0,x0,#64
    ld64b x8,[x1]
    st64b x8,[x0]
    add x1,x1,#64
    add x0,x0,#64
    ld64b x8,[x1]
    st64b x8,[x0]
    add x1,x1,#64
    add x0,x0,#64
    ld64b x8,[x1]
    st64b x8,[x0]
    add x1,x1,#64
    add x0,x0,#64
    subs x2,x2,#1
    b.ne L_bc64_loop
L_bc64_ret:
    ret

.p2align 4
.globl _pruned_copy_ls64_asm
_pruned_copy_ls64_asm:
    cbz x2,L_pc64_ret
    cbz x4,L_pc64_ret
L_pc64_chunk:
    ld64b x8,[x1]
    add x1,x1,#64
    mov x5,x0
    mov x6,x4
L_pc64_rep:
    st64b x8,[x5]
    add x5,x5,x3
    subs x6,x6,#1
    b.ne L_pc64_rep
    add x0,x0,#64
    subs x2,x2,#1
    b.ne L_pc64_chunk
L_pc64_ret:
    ret

.p2align 4
.globl _merge_2way_32b_asm
_merge_2way_32b_asm:
    cbz x1,L_m2_drain_b
    cbz x3,L_m2_drain_a
    ldp x7,x8,[x0],#32
    ldp x9,x10,[x0,#-16]
    extr x15,x8,x7,#48
    and x15,x15,#0xffffffffffff
    ldp x11,x12,[x2],#32
    ldp x13,x14,[x2,#-16]
    extr x16,x12,x11,#48
    and x16,x16,#0xffffffffffff
L_m2_both:
    cmp x15,x16
    b.hi L_m2_take_b
L_m2_take_a:
    stp x7,x8,[x4],#32
    stp x9,x10,[x4,#-16]
    subs x1,x1,#1
    b.eq L_m2_drain_b_loaded
    ldp x7,x8,[x0],#32
    ldp x9,x10,[x0,#-16]
    extr x15,x8,x7,#48
    and x15,x15,#0xffffffffffff
    b L_m2_both
L_m2_take_b:
    stp x11,x12,[x4],#32
    stp x13,x14,[x4,#-16]
    subs x3,x3,#1
    b.eq L_m2_drain_a_loaded
    ldp x11,x12,[x2],#32
    ldp x13,x14,[x2,#-16]
    extr x16,x12,x11,#48
    and x16,x16,#0xffffffffffff
    b L_m2_both
L_m2_drain_a:
    cbz x1,L_m2_done
    ldp x7,x8,[x0],#32
    ldp x9,x10,[x0,#-16]
L_m2_drain_a_loaded:
    stp x7,x8,[x4],#32
    stp x9,x10,[x4,#-16]
    subs x1,x1,#1
    b.ne L_m2_drain_a
    ret
L_m2_drain_b:
    cbz x3,L_m2_done
    ldp x11,x12,[x2],#32
    ldp x13,x14,[x2,#-16]
L_m2_drain_b_loaded:
    stp x11,x12,[x4],#32
    stp x13,x14,[x4,#-16]
    subs x3,x3,#1
    b.ne L_m2_drain_b
L_m2_done:
    ret

.p2align 4
.globl _merge_sorted_scan32_asm
_merge_sorted_scan32_asm:
    sub sp,sp,#96
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    stp x25,x26,[sp,#48]
    stp x27,x28,[sp,#64]
    stp x29,x30,[sp,#80]
    mov x19,x0
    mov x20,x1
    mov x21,x2
    mov x22,x3
    mov x23,x4
    mov x24,x5
    mov x25,x6
    mov x26,#0
    mov x28,#0x8000000000000000
    mov x29,x23
    cbz x20,L_ms2_drain_b
    cbz x22,L_ms2_drain_a
    ldp x7,x8,[x19],#32
    ldp x9,x10,[x19,#-16]
    extr x15,x8,x7,#48
    and x15,x15,#0xffffffffffff
    ldp x11,x12,[x21],#32
    ldp x13,x14,[x21,#-16]
    extr x16,x12,x11,#48
    and x16,x16,#0xffffffffffff
L_ms2_both:
    cmp x15,x16
    b.hi L_ms2_take_b
L_ms2_take_a:
    stp x7,x8,[x23],#32
    stp x9,x10,[x23,#-16]
    lsr x30,x10,#63
    cbz x30,L_ms2_a_adv
    cmp x15,x28
    b.eq L_ms2_a_hit
    mov x28,x15
    mov x29,x23
L_ms2_a_adv:
    subs x20,x20,#1
    b.eq L_ms2_drain_b_loaded
    ldp x7,x8,[x19],#32
    ldp x9,x10,[x19,#-16]
    extr x15,x8,x7,#48
    and x15,x15,#0xffffffffffff
    b L_ms2_both
L_ms2_a_hit:
    and x6,x9,#0x7fffffffff
    sub x4,x23,#32
    sub x5,x29,#32
L_ms2_a_scan:
    cbz x25,L_ms2_a_adv
    ldr x30,[x5,#8]
    cmp x30,x8
    b.ne L_ms2_a_snext
    ldr x30,[x5,#0]
    cmp x30,x7
    b.ne L_ms2_a_snext
    ldp x0,x1,[x5,#16]
    lsr x30,x1,#63
    cbz x30,L_ms2_a_snext
    and x30,x0,#0x7fffffffff
    cmp x30,x6
    b.ne L_ms2_a_snext
    stp x0,x1,[x24],#16
    stp x9,x10,[x24],#16
    add x26,x26,#1
    sub x25,x25,#1
L_ms2_a_snext:
    add x5,x5,#32
    cmp x5,x4
    b.ne L_ms2_a_scan
    b L_ms2_a_adv
L_ms2_take_b:
    stp x11,x12,[x23],#32
    stp x13,x14,[x23,#-16]
    lsr x30,x14,#63
    cbz x30,L_ms2_b_adv
    cmp x16,x28
    b.eq L_ms2_b_hit
    mov x28,x16
    mov x29,x23
L_ms2_b_adv:
    subs x22,x22,#1
    b.eq L_ms2_drain_a_loaded
    ldp x11,x12,[x21],#32
    ldp x13,x14,[x21,#-16]
    extr x16,x12,x11,#48
    and x16,x16,#0xffffffffffff
    b L_ms2_both
L_ms2_b_hit:
    and x6,x13,#0x7fffffffff
    sub x4,x23,#32
    sub x5,x29,#32
L_ms2_b_scan:
    cbz x25,L_ms2_b_adv
    ldr x30,[x5,#8]
    cmp x30,x12
    b.ne L_ms2_b_snext
    ldr x30,[x5,#0]
    cmp x30,x11
    b.ne L_ms2_b_snext
    ldp x0,x1,[x5,#16]
    lsr x30,x1,#63
    cbz x30,L_ms2_b_snext
    and x30,x0,#0x7fffffffff
    cmp x30,x6
    b.ne L_ms2_b_snext
    stp x0,x1,[x24],#16
    stp x13,x14,[x24],#16
    add x26,x26,#1
    sub x25,x25,#1
L_ms2_b_snext:
    add x5,x5,#32
    cmp x5,x4
    b.ne L_ms2_b_scan
    b L_ms2_b_adv
L_ms2_drain_a:
    cbz x20,L_ms2_done
    ldp x7,x8,[x19],#32
    ldp x9,x10,[x19,#-16]
    extr x15,x8,x7,#48
    and x15,x15,#0xffffffffffff
L_ms2_drain_a_loaded:
    stp x7,x8,[x23],#32
    stp x9,x10,[x23,#-16]
    lsr x30,x10,#63
    cbz x30,L_ms2_da_next
    cmp x15,x28
    b.eq L_ms2_da_hit
    mov x28,x15
    mov x29,x23
L_ms2_da_next:
    subs x20,x20,#1
    b.ne L_ms2_drain_a
    b L_ms2_done
L_ms2_da_hit:
    and x6,x9,#0x7fffffffff
    sub x4,x23,#32
    sub x5,x29,#32
L_ms2_da_scan:
    cbz x25,L_ms2_da_next
    ldr x30,[x5,#8]
    cmp x30,x8
    b.ne L_ms2_da_sn
    ldr x30,[x5,#0]
    cmp x30,x7
    b.ne L_ms2_da_sn
    ldp x0,x1,[x5,#16]
    lsr x30,x1,#63
    cbz x30,L_ms2_da_sn
    and x30,x0,#0x7fffffffff
    cmp x30,x6
    b.ne L_ms2_da_sn
    stp x0,x1,[x24],#16
    stp x9,x10,[x24],#16
    add x26,x26,#1
    sub x25,x25,#1
L_ms2_da_sn:
    add x5,x5,#32
    cmp x5,x4
    b.ne L_ms2_da_scan
    b L_ms2_da_next
L_ms2_drain_b:
    cbz x22,L_ms2_done
    ldp x11,x12,[x21],#32
    ldp x13,x14,[x21,#-16]
    extr x16,x12,x11,#48
    and x16,x16,#0xffffffffffff
L_ms2_drain_b_loaded:
    stp x11,x12,[x23],#32
    stp x13,x14,[x23,#-16]
    lsr x30,x14,#63
    cbz x30,L_ms2_db_next
    cmp x16,x28
    b.eq L_ms2_db_hit
    mov x28,x16
    mov x29,x23
L_ms2_db_next:
    subs x22,x22,#1
    b.ne L_ms2_drain_b
    b L_ms2_done
L_ms2_db_hit:
    and x6,x13,#0x7fffffffff
    sub x4,x23,#32
    sub x5,x29,#32
L_ms2_db_scan:
    cbz x25,L_ms2_db_next
    ldr x30,[x5,#8]
    cmp x30,x12
    b.ne L_ms2_db_sn
    ldr x30,[x5,#0]
    cmp x30,x11
    b.ne L_ms2_db_sn
    ldp x0,x1,[x5,#16]
    lsr x30,x1,#63
    cbz x30,L_ms2_db_sn
    and x30,x0,#0x7fffffffff
    cmp x30,x6
    b.ne L_ms2_db_sn
    stp x0,x1,[x24],#16
    stp x13,x14,[x24],#16
    add x26,x26,#1
    sub x25,x25,#1
L_ms2_db_sn:
    add x5,x5,#32
    cmp x5,x4
    b.ne L_ms2_db_scan
    b L_ms2_db_next
L_ms2_done:
    mov x0,x26
    ldp x19,x20,[sp,#0]
    ldp x21,x22,[sp,#16]
    ldp x23,x24,[sp,#32]
    ldp x25,x26,[sp,#48]
    ldp x27,x28,[sp,#64]
    ldp x29,x30,[sp,#80]
    add sp,sp,#96
    ret

.p2align 4
.globl _merge_scan32_ro_asm
_merge_scan32_ro_asm:
    sub sp,sp,#64
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    stp x25,x26,[sp,#48]
    mov x19,x0
    mov x20,x1
    mov x21,x2
    mov x22,x3
    mov x23,x4
    mov x24,x5
    mov x25,#0
    cbz x20,L_mro_done
    cbz x22,L_mro_done
    ldp x7,x8,[x19]
    extr x15,x8,x7,#48
    and x15,x15,#0xffffffffffff
    ldp x11,x12,[x21]
    extr x16,x12,x11,#48
    and x16,x16,#0xffffffffffff
L_mro_loop:
    cmp x15,x16
    b.lo L_mro_adv_a
    b.hi L_mro_adv_b
    mov x2,x19
    mov x3,x20
L_mro_arun:
    add x2,x2,#32
    subs x3,x3,#1
    b.eq L_mro_arun_done
    ldp x9,x10,[x2]
    extr x10,x10,x9,#48
    and x10,x10,#0xffffffffffff
    cmp x10,x15
    b.eq L_mro_arun
L_mro_arun_done:
    mov x4,x21
    mov x5,x22
L_mro_brun:
    add x4,x4,#32
    subs x5,x5,#1
    b.eq L_mro_brun_done
    ldp x9,x10,[x4]
    extr x10,x10,x9,#48
    and x10,x10,#0xffffffffffff
    cmp x10,x16
    b.eq L_mro_brun
L_mro_brun_done:
    mov x0,x19
L_mro_oa:
    ldp x9,x10,[x0,#16]
    lsr x6,x10,#63
    cbz x6,L_mro_oa_next
    ldp x12,x13,[x0,#0]
    and x14,x9,#0x7fffffffff
    mov x1,x21
L_mro_ob:
    cbz x24,L_mro_after_cross
    ldr x6,[x1,#8]
    cmp x6,x13
    b.ne L_mro_ob_next
    ldr x6,[x1,#0]
    cmp x6,x12
    b.ne L_mro_ob_next
    ldp x17,x18,[x1,#16]
    lsr x6,x18,#63
    cbz x6,L_mro_ob_next
    and x6,x17,#0x7fffffffff
    cmp x6,x14
    b.ne L_mro_ob_next
    stp x9,x10,[x23],#16
    stp x17,x18,[x23],#16
    add x25,x25,#1
    sub x24,x24,#1
L_mro_ob_next:
    add x1,x1,#32
    cmp x1,x4
    b.ne L_mro_ob
L_mro_oa_next:
    add x0,x0,#32
    cmp x0,x2
    b.ne L_mro_oa
L_mro_after_cross:
    mov x19,x2
    mov x20,x3
    mov x21,x4
    mov x22,x5
    cbz x20,L_mro_done
    cbz x22,L_mro_done
    ldp x7,x8,[x19]
    extr x15,x8,x7,#48
    and x15,x15,#0xffffffffffff
    ldp x11,x12,[x21]
    extr x16,x12,x11,#48
    and x16,x16,#0xffffffffffff
    b L_mro_loop
L_mro_adv_a:
    add x19,x19,#32
    subs x20,x20,#1
    b.eq L_mro_done
    ldp x7,x8,[x19]
    extr x15,x8,x7,#48
    and x15,x15,#0xffffffffffff
    b L_mro_loop
L_mro_adv_b:
    add x21,x21,#32
    subs x22,x22,#1
    b.eq L_mro_done
    ldp x11,x12,[x21]
    extr x16,x12,x11,#48
    and x16,x16,#0xffffffffffff
    b L_mro_loop
L_mro_done:
    mov x0,x25
    ldp x19,x20,[sp,#0]
    ldp x21,x22,[sp,#16]
    ldp x23,x24,[sp,#32]
    ldp x25,x26,[sp,#48]
    add sp,sp,#64
    ret

.p2align 4
.globl _part_32b_s0_hist_scatter_asm
_part_32b_s0_hist_scatter_asm:
    cbz x1,L_p32s0_ret
    mov x5,x0
    mov x6,x1
L_p32s0_h:
    ldr x7,[x5],#32
    and x7,x7,#0xfff
    ldr x8,[x2,x7,lsl #3]
    add x8,x8,#1
    str x8,[x2,x7,lsl #3]
    subs x6,x6,#1
    b.ne L_p32s0_h
L_p32s0_s:
    ldp x7,x8,[x0],#32
    ldp x9,x10,[x0,#-16]
    and x11,x7,#0xfff
    ldr x12,[x3,x11,lsl #3]
    stp x7,x8,[x12],#32
    stp x9,x10,[x12,#-16]
    str x12,[x3,x11,lsl #3]
    subs x1,x1,#1
    b.ne L_p32s0_s
L_p32s0_ret:
    ret

.p2align 4
.globl _part_32b_s1_hist_scatter_asm
_part_32b_s1_hist_scatter_asm:
    cbz x1,L_p32s1_ret
    mov x5,x0
    mov x6,x1
L_p32s1_h:
    ldr x7,[x5],#32
    ubfx x7,x7,#12,#12
    ldr x8,[x2,x7,lsl #3]
    add x8,x8,#1
    str x8,[x2,x7,lsl #3]
    subs x6,x6,#1
    b.ne L_p32s1_h
L_p32s1_s:
    ldp x7,x8,[x0],#32
    ldp x9,x10,[x0,#-16]
    ubfx x11,x7,#12,#12
    ldr x12,[x3,x11,lsl #3]
    stp x7,x8,[x12],#32
    stp x9,x10,[x12,#-16]
    str x12,[x3,x11,lsl #3]
    subs x1,x1,#1
    b.ne L_p32s1_s
L_p32s1_ret:
    ret

.p2align 4
.globl _part_32b_s2_hist_scatter_asm
_part_32b_s2_hist_scatter_asm:
    cbz x1,L_p32s2_ret
    mov x5,x0
    mov x6,x1
L_p32s2_h:
    ldr x7,[x5],#32
    ubfx x7,x7,#24,#12
    ldr x8,[x2,x7,lsl #3]
    add x8,x8,#1
    str x8,[x2,x7,lsl #3]
    subs x6,x6,#1
    b.ne L_p32s2_h
L_p32s2_s:
    ldp x7,x8,[x0],#32
    ldp x9,x10,[x0,#-16]
    ubfx x11,x7,#24,#12
    ldr x12,[x3,x11,lsl #3]
    stp x7,x8,[x12],#32
    stp x9,x10,[x12,#-16]
    str x12,[x3,x11,lsl #3]
    subs x1,x1,#1
    b.ne L_p32s2_s
L_p32s2_ret:
    ret

.p2align 4
.globl _part_32b_s3_hist_scatter_asm
_part_32b_s3_hist_scatter_asm:
    cbz x1,L_p32s3_ret
    mov x5,x0
    mov x6,x1
L_p32s3_h:
    ldr x7,[x5],#32
    ubfx x7,x7,#36,#12
    ldr x8,[x2,x7,lsl #3]
    add x8,x8,#1
    str x8,[x2,x7,lsl #3]
    subs x6,x6,#1
    b.ne L_p32s3_h
L_p32s3_s:
    ldp x7,x8,[x0],#32
    ldp x9,x10,[x0,#-16]
    ubfx x11,x7,#36,#12
    ldr x12,[x3,x11,lsl #3]
    stp x7,x8,[x12],#32
    stp x9,x10,[x12,#-16]
    str x12,[x3,x11,lsl #3]
    subs x1,x1,#1
    b.ne L_p32s3_s
L_p32s3_ret:
    ret

.p2align 4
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


.p2align 4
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


.p2align 4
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


.p2align 4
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


.p2align 4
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


