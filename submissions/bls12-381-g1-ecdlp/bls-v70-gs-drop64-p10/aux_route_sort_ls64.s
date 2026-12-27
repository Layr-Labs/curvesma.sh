// Audited Scalar ARMv8.7-A (+ls64) Bulk-Copy, 4-Stage ubfx Routing, P167 Hash, Radix & Merge-Scan Kernels.
.text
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
    sub sp,sp,#80
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    stp x25,x26,[sp,#48]
    stp x27,x28,[sp,#64]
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
    ldp x17,x27,[x1,#16]
    lsr x6,x27,#63
    cbz x6,L_mro_ob_next
    and x6,x17,#0x7fffffffff
    cmp x6,x14
    b.ne L_mro_ob_next
    stp x9,x10,[x23],#16
    stp x17,x27,[x23],#16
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
    ldp x27,x28,[sp,#64]
    add sp,sp,#80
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
    sub     sp,  sp,  #16
    stp     x19, x20, [sp, #0]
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
    ldp     x17, x19, [x16, #16]
    lsr     x8,  x19, #63
    cbz     x8,  L_ms_emit_next
    and     x8,  x17, #0x7fffffffff
    cmp     x8,  x6
    b.ne    L_ms_emit_next
    stp     x17, x19, [x2], #16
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
    ldp     x19, x20, [sp, #0]
    add     sp,  sp,  #16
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
    ldp     x19, x20, [sp, #0]
    add     sp,  sp,  #16
    ret


.p2align 4
.globl _part_comb_req16_s0_asm
_part_comb_req16_s0_asm:
    cbz x1,L_creq_ret
    mov x4,x0
    mov x5,x1
L_creq_h:
    ldr x6,[x4],#16
    and x6,x6,#0xfff
    ldr x7,[x2,x6,lsl #3]
    add x7,x7,#1
    str x7,[x2,x6,lsl #3]
    subs x5,x5,#1
    b.ne L_creq_h
    mov x4,x0
    mov x5,x1
L_creq_s:
    ldp x6,x7,[x4],#16
    and x8,x6,#0xfff
    ldr x9,[x3,x8,lsl #3]
    stp x6,x7,[x9],#16
    str x9,[x3,x8,lsl #3]
    subs x5,x5,#1
    b.ne L_creq_s
L_creq_ret:
    ret
.p2align 4
.globl _part_comb_resp640_s0_ls64_asm
_part_comb_resp640_s0_ls64_asm:
    cbz x1,L_cresp_ret
    sub sp,sp,#64
    stp x19,x20,[sp,#0]
    stp x21,x22,[sp,#16]
    stp x23,x24,[sp,#32]
    stp x25,x26,[sp,#48]
    mov x19,x0
    mov x20,x1
    mov x21,x2
    mov x22,x3
    mov x23,x19
    mov x24,x20
L_cresp_h:
    ldr x8,[x23]
    and x8,x8,#0xfff
    ldr x9,[x21,x8,lsl #3]
    add x9,x9,#1
    str x9,[x21,x8,lsl #3]
    add x23,x23,#640
    subs x24,x24,#1
    b.ne L_cresp_h
    mov x23,x19
    mov x24,x20
L_cresp_s:
    ldr x8,[x23]
    and x8,x8,#0xfff
    ldr x25,[x22,x8,lsl #3]
    mov x26,x23
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    ld64b x0,[x26]
    st64b x0,[x25]
    add x26,x26,#64
    add x25,x25,#64
    str x25,[x22,x8,lsl #3]
    add x23,x23,#640
    subs x24,x24,#1
    b.ne L_cresp_s
    ldp x19,x20,[sp,#0]
    ldp x21,x22,[sp,#16]
    ldp x23,x24,[sp,#32]
    ldp x25,x26,[sp,#48]
    add sp,sp,#64
L_cresp_ret:
    ret
.p2align 4
.globl _hash_p64_k20_asm
_hash_p64_k20_asm:
    mov x2,#59
    neg x3,x2
    ldr x4,[x1,#0]
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#8]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#16]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#24]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#32]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#40]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#48]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#56]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#64]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#72]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#80]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#88]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#96]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#104]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#112]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#120]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#128]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#136]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#144]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    mul x5,x4,x0
    umulh x6,x4,x0
    mul x7,x6,x2
    umulh x8,x6,x2
    adds x5,x5,x7
    adc x8,x8,xzr
    mul x8,x8,x2
    adds x4,x5,x8
    csel x7,x2,xzr,hs
    add x4,x4,x7
    ldr x9,[x1,#152]
    adds x4,x4,x9
    csel x7,x2,xzr,hs
    add x4,x4,x7
    subs x7,x4,x3
    csel x0,x7,x4,hs
    ret
.p2align 4
.globl _radix16_pass_u64_asm
_radix16_pass_u64_asm:
    cbz x1,L_r16u_ret
    mov x5,x0
    mov x6,x1
L_r16u_h:
    ldr x7,[x5],#16
    lsr x7,x7,x4
    and x7,x7,#0xffff
    ldr x8,[x2,x7,lsl #3]
    add x8,x8,#1
    str x8,[x2,x7,lsl #3]
    subs x6,x6,#1
    b.ne L_r16u_h
L_r16u_s:
    ldp x7,x8,[x0],#16
    lsr x11,x7,x4
    and x11,x11,#0xffff
    ldr x12,[x3,x11,lsl #3]
    stp x7,x8,[x12],#16
    str x12,[x3,x11,lsl #3]
    subs x1,x1,#1
    b.ne L_r16u_s
L_r16u_ret:
    ret
.p2align 4
.globl _coalesce_req16_dedup_asm
_coalesce_req16_dedup_asm:
    cbz x3,L_cded_zero
    ldp x4,x5,[x0],#16
    stp x4,xzr,[x1],#16
    stp xzr,x5,[x2],#16
    mov x6,#0
    mov x7,#1
    subs x3,x3,#1
    b.eq L_cded_done
L_cded_loop:
    ldp x8,x9,[x0],#16
    cmp x8,x4
    b.eq L_cded_same
    mov x4,x8
    mov x6,x7
    add x7,x7,#1
    stp x8,xzr,[x1],#16
L_cded_same:
    stp x6,x9,[x2],#16
    subs x3,x3,#1
    b.ne L_cded_loop
L_cded_done:
    mov x0,x7
    ret
L_cded_zero:
    mov x0,#0
    ret
