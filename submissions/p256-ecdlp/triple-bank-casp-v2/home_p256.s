// P-256 Run Gate, Home Overflow Scanner, 256B DC ZVA Zeroer, and Exact ST64B Bank Builders.
// Scalar ARMv8.7-A + FEAT_LS64 + FEAT_LSE + FEAT_RNG + DC ZVA (no SIMD/NEON/SVE).
.text
.p2align 4
.global gate_p256
.global _gate_p256
.global ovf_scan_p256
.global _ovf_scan_p256
.global zero_zva_256
.global _zero_zva_256
.global tbld_canon_row
.global tbld_canon_pair_row
.global tbld_label_row
.global tbld_comb_row
gate_p256:
_gate_p256:
 movz x4, #16
L_gt_lo:
 mrs x2, rndr
 b.ne L_gt_hi_init
 subs x4, x4, #1
 b.ne L_gt_lo
 mov x0, xzr
 ret
L_gt_hi_init:
 movz x4, #16
L_gt_hi:
 mrs x3, rndr
 b.ne L_gt_cmp
 subs x4, x4, #1
 b.ne L_gt_hi
 mov x0, xzr
 ret
L_gt_cmp:
 subs xzr, x2, x0
 sbcs xzr, x3, x1
 cset x0, cc
 ret
ovf_scan_p256:
_ovf_scan_p256:
 sub sp, sp, #112
 stp x19, x20, [sp, #16]
 stp x21, x22, [sp, #32]
 stp x23, x24, [sp, #48]
 stp x25, x26, [sp, #64]
 stp x27, x28, [sp, #80]
 stp x29, x30, [sp, #96]
 ldr x19, [x0, #0]
 ldr x20, [x0, #8]
 ldr x21, [x0, #16]
 ldr x22, [x0, #24]
 ldr x23, [x0, #32]
 ldr x24, [x0, #40]
 ldr x25, [x0, #48]
 ldr x26, [x0, #56]
 ldr x27, [x0, #64]
 ldr x28, [x27, #0]
 ldr x29, [x0, #72]
 cmp x20, x21
 b.hs L_os_done
 movz x30, #0xffff, lsl #16
 movk x30, #0xffff, lsl #32
 movk x30, #0x1fff, lsl #48
L_os_loop:
 add x1, x19, x20, lsl #5
 ldp x2, x3, [x1, #16]
 add x4, x22, x3, lsl #5
 ldr x5, [x4, #16]
 eor x6, x2, x5
 tst x6, x30
 b.eq L_os_inl_hit
L_os_after_inl:
 and x7, x3, x25
 add x8, x23, x7, lsl #3
 ldr x9, [x8, #0]
 add x10, x20, #1
 str x10, [x8, #0]
 add x11, x24, x20, lsl #4
 stp x9, x3, [x11, #0]
 cbz x9, L_os_next
 movz x0, #64
L_os_walk:
 sub x12, x9, #1
 add x13, x24, x12, lsl #4
 ldp x9, x14, [x13, #0]
 cmp x14, x3
 b.ne L_os_wcont
 add x15, x19, x12, lsl #5
 ldr x16, [x15, #16]
 eor x16, x16, x2
 tst x16, x30
 b.eq L_os_ovf_hit
L_os_wcont:
 subs x0, x0, #1
 b.eq L_os_next
 cbnz x9, L_os_walk
L_os_next:
 add x20, x20, #1
 cmp x20, x21
 b.lo L_os_loop
L_os_done:
 str x28, [x27, #0]
 ldp x19, x20, [sp, #16]
 ldp x21, x22, [sp, #32]
 ldp x23, x24, [sp, #48]
 ldp x25, x26, [sp, #64]
 ldp x27, x28, [sp, #80]
 ldp x29, x30, [sp, #96]
 add sp, sp, #112
 ret
L_os_inl_hit:
 ldp x14, x15, [x1, #0]
 ldp x16, x17, [x4, #0]
 eor x6, x14, x16
 ubfx x6, x6, #53, #9
 cbz x6, L_os_after_inl
 cmp x28, x29
 b.hs L_os_after_inl
 add x6, x26, x28, lsl #5
 stp x14, x15, [x6, #0]
 stp x16, x17, [x6, #16]
 add x28, x28, #1
 b L_os_after_inl
L_os_ovf_hit:
 ldp x14, x17, [x1, #0]
 ldp x5, x6, [x15, #0]
 eor x4, x14, x5
 ubfx x4, x4, #53, #9
 cbz x4, L_os_wcont
 cmp x28, x29
 b.hs L_os_wcont
 add x4, x26, x28, lsl #5
 stp x14, x17, [x4, #0]
 stp x5, x6, [x4, #16]
 add x28, x28, #1
 b L_os_wcont
zero_zva_256:
_zero_zva_256:
 cbz x1, L_zva_ret
L_zva_loop:
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 dc zva, x0
 add x0, x0, #256
 subs x1, x1, #1
 b.ne L_zva_loop
L_zva_ret:
 ret
tbld_canon_row:
 sub sp, sp, #64
 stp x19, x20, [sp, #0]
 stp x21, x25, [sp, #16]
 str x26, [sp, #32]
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
 ldp x12, x13, [x2, #0]
 ldp x14, x15, [x2, #16]
 ldp x4, x5, [x3, #0]
 ldp x6, x7, [x3, #16]
 mov x8, xzr
 mov x9, xzr
 mov x10, xzr
 mov x11, xzr
 cbz x1, L_tbc_ret
L_tbc_loop:
 st64b x4, [x0]
 add x0, x0, #64
 adds x4, x4, x12
 adcs x5, x5, x13
 adcs x6, x6, x14
 adcs x7, x7, x15
 cset x16, cs
 adds x17, x4, #1
 sbcs x19, x5, x25
 sbcs x20, x6, xzr
 sbcs x21, x7, x26
 adc x16, x16, xzr
 cbz x16, L_tbc_keep
 mov x4, x17
 mov x5, x19
 mov x6, x20
 mov x7, x21
L_tbc_keep:
 subs x1, x1, #1
 b.ne L_tbc_loop
L_tbc_ret:
 ldp x19, x20, [sp, #0]
 ldp x21, x25, [sp, #16]
 ldr x26, [sp, #32]
 add sp, sp, #64
 ret
tbld_comb_row:
 sub sp, sp, #112
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 stp x29, x30, [sp, #80]
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
 ldp x4, x5, [x2, #32]
 ldp x6, x7, [x2, #48]
 ldp x8, x9, [x2, #128]
 ldr x10, [x2, #144]
 mov x11, xzr
 ldp x12, x13, [x2, #160]
 ldp x14, x15, [x2, #176]
 ldp x27, x28, [x2, #64]
 ldr x29, [x2, #80]
 cbz x1, L_tbcb_ret
L_tbcb_loop:
 st64b x4, [x0]
 add x0, x0, #64
 ldp x16, x17, [x2, #0]
 ldp x19, x20, [x2, #16]
 adds x4, x4, x16
 adcs x5, x5, x17
 adcs x6, x6, x19
 adcs x7, x7, x20
 cset x21, cs
 adds x22, x4, #1
 sbcs x23, x5, x25
 sbcs x24, x6, xzr
 sbcs x30, x7, x26
 adc x21, x21, xzr
 cbz x21, L_tbcb_ak
 mov x4, x22
 mov x5, x23
 mov x6, x24
 mov x7, x30
L_tbcb_ak:
 ldp x16, x17, [x2, #96]
 ldp x19, x20, [x2, #112]
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adcs x15, x15, x20
 cset x21, cs
 adds x22, x12, #1
 sbcs x23, x13, x25
 sbcs x24, x14, xzr
 sbcs x30, x15, x26
 adc x21, x21, xzr
 adds x8, x8, x27
 adcs x9, x9, x28
 adc x10, x10, x29
 cbz x21, L_tbcb_rk
 mov x12, x22
 mov x13, x23
 mov x14, x24
 mov x15, x30
 adds x8, x8, #1
 adcs x9, x9, xzr
 adc x10, x10, xzr
L_tbcb_rk:
 subs x1, x1, #1
 b.ne L_tbcb_loop
L_tbcb_ret:
 ldp x19, x20, [sp, #0]
 ldp x21, x22, [sp, #16]
 ldp x23, x24, [sp, #32]
 ldp x25, x26, [sp, #48]
 ldp x27, x28, [sp, #64]
 ldp x29, x30, [sp, #80]
 add sp, sp, #112
 ret
tbld_label_row:
 sub sp, sp, #96
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 stp x29, x30, [sp, #80]
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
 ldp x4, x5, [x2, #128]
 ldr x6, [x2, #144]
 mov x7, xzr
 mov x8, xzr
 mov x9, xzr
 mov x10, xzr
 mov x11, xzr
 ldp x12, x13, [x2, #160]
 ldp x14, x15, [x2, #176]
 ldp x27, x28, [x2, #64]
 ldr x29, [x2, #80]
 ldp x16, x17, [x2, #96]
 ldp x19, x20, [x2, #112]
 cbz x1, L_tblb_ret
L_tblb_loop:
 st64b x4, [x0]
 add x0, x0, #64
 adds x12, x12, x16
 adcs x13, x13, x17
 adcs x14, x14, x19
 adcs x15, x15, x20
 cset x21, cs
 adds x22, x12, #1
 sbcs x23, x13, x25
 sbcs x24, x14, xzr
 sbcs x30, x15, x26
 adc x21, x21, xzr
 adds x4, x4, x27
 adcs x5, x5, x28
 adc x6, x6, x29
 cbz x21, L_tblb_rk
 mov x12, x22
 mov x13, x23
 mov x14, x24
 mov x15, x30
 adds x4, x4, #1
 adcs x5, x5, xzr
 adc x6, x6, xzr
L_tblb_rk:
 subs x1, x1, #1
 b.ne L_tblb_loop
L_tblb_ret:
 ldp x19, x20, [sp, #0]
 ldp x21, x22, [sp, #16]
 ldp x23, x24, [sp, #32]
 ldp x25, x26, [sp, #48]
 ldp x27, x28, [sp, #64]
 ldp x29, x30, [sp, #80]
 add sp, sp, #96
 ret
tbld_canon_pair_row:
 sub sp, sp, #112
 stp x19, x20, [sp, #0]
 stp x21, x22, [sp, #16]
 stp x23, x24, [sp, #32]
 stp x25, x26, [sp, #48]
 stp x27, x28, [sp, #64]
 stp x29, x30, [sp, #80]
 movz x25, #0xffff
 movk x25, #0xffff, lsl #16
 movz x26, #0x0001
 movk x26, #0xffff, lsl #32
 movk x26, #0xffff, lsl #48
 ldp x4, x5, [x2, #32]
 ldp x6, x7, [x2, #48]
 ldp x8, x9, [x2, #96]
 ldp x10, x11, [x2, #112]
 ldp x12, x13, [x2, #0]
 ldp x14, x15, [x2, #16]
 ldp x27, x28, [x2, #64]
 ldp x29, x30, [x2, #80]
 cbz x1, L_tbcp_ret
L_tbcp_loop:
 st64b x4, [x0]
 add x0, x0, #64
 adds x4, x4, x12
 adcs x5, x5, x13
 adcs x6, x6, x14
 adcs x7, x7, x15
 cset x16, cs
 adds x17, x4, #1
 sbcs x19, x5, x25
 sbcs x20, x6, xzr
 sbcs x21, x7, x26
 adc x16, x16, xzr
 cbz x16, L_tbcp_ak
 mov x4, x17
 mov x5, x19
 mov x6, x20
 mov x7, x21
L_tbcp_ak:
 adds x8, x8, x27
 adcs x9, x9, x28
 adcs x10, x10, x29
 adcs x11, x11, x30
 cset x16, cs
 adds x17, x8, #1
 sbcs x19, x9, x25
 sbcs x20, x10, xzr
 sbcs x21, x11, x26
 adc x16, x16, xzr
 cbz x16, L_tbcp_bk
 mov x8, x17
 mov x9, x19
 mov x10, x20
 mov x11, x21
L_tbcp_bk:
 subs x1, x1, #1
 b.ne L_tbcp_loop
L_tbcp_ret:
 ldp x19, x20, [sp, #0]
 ldp x21, x22, [sp, #16]
 ldp x23, x24, [sp, #32]
 ldp x25, x26, [sp, #48]
 ldp x27, x28, [sp, #64]
 ldp x29, x30, [sp, #80]
 add sp, sp, #112
 ret
