// bls-v60-stacked: consolidated aux routing/conj_rev, base pw/fold/chain_hash/twgen, v80 DFT_25, and v59 0-table CRT14-fast.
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
.globl _v56_ckpt_576b_copy_ls64_asm
_v56_ckpt_576b_copy_ls64_asm:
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
ld64b x8,[x1]
st64b x8,[x0]
ret
.p2align 4
.globl _v58_preeval_1728b_copy_ls64_asm
_v58_preeval_1728b_copy_ls64_asm:
mov x2,#6
L_pe1728_lp4:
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
b.ne L_pe1728_lp4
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
ret
.p2align 4
.globl _v59_conj_rev_copy_v80_asm
_v59_conj_rev_copy_v80_asm:
cbz x2,L__v59_conj_rev_copy_v80_asm_ret
L__v59_conj_rev_copy_v80_asm_lp:
sub x1,x1,#16
ldp x3,x4,[x1,#0]
stp x4,x3,[x0,#0]
add x0,x0,#16
subs x2,x2,#1
b.ne L__v59_conj_rev_copy_v80_asm_lp
L__v59_conj_rev_copy_v80_asm_ret:
ret
.p2align 4
.globl _ntt61_twist_soa8_ls64_asm
_ntt61_twist_soa8_ls64_asm:
cbz x1,L_tw_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x19,x0
mov x20,x1
mov x21,x3
mov x22,x4
mov x23,x5
mov x24,x6
mov x25,x7
ld64b x8,[x2]
L_tw_loop:
ld64b x0,[x19]
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x23
sub x0,x17,x16
smulh x16,x0,x25
msub x0,x16,x23,x0
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x23,x17
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x23
sub x1,x17,x16
smulh x16,x1,x25
msub x1,x16,x23,x1
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x23,x17
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x23
sub x2,x17,x16
smulh x16,x2,x25
msub x2,x16,x23,x2
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x23,x17
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x23
sub x3,x17,x16
smulh x16,x3,x25
msub x3,x16,x23,x3
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x23,x17
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x23
sub x4,x17,x16
smulh x16,x4,x25
msub x4,x16,x23,x4
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x23,x17
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x23
sub x5,x17,x16
smulh x16,x5,x25
msub x5,x16,x23,x5
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x23,x17
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x23
sub x6,x17,x16
smulh x16,x6,x25
msub x6,x16,x23,x6
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x23,x17
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x23
sub x7,x17,x16
smulh x16,x7,x25
msub x7,x16,x23,x7
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x23,x17
st64b x0,[x19]
add x19,x19,#64
subs x20,x20,#1
b.ne L_tw_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L_tw_ret:
ret
.p2align 4
.globl _ntt61_fold_mod_root_soa8_ls64_asm
_ntt61_fold_mod_root_soa8_ls64_asm:
cbz x3,L_fl_ret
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
mov x25,x6
mov x26,x7
L_fl_loop:
ld64b x0,[x20]
ld64b x8,[x21]
smulh x16,x8,x24
mul x17,x8,x23
msub x16,x16,x25,x17
add x0,x0,x16
smulh x16,x0,x26
msub x0,x16,x25,x0
smulh x16,x9,x24
mul x17,x9,x23
msub x16,x16,x25,x17
add x1,x1,x16
smulh x16,x1,x26
msub x1,x16,x25,x1
smulh x16,x10,x24
mul x17,x10,x23
msub x16,x16,x25,x17
add x2,x2,x16
smulh x16,x2,x26
msub x2,x16,x25,x2
smulh x16,x11,x24
mul x17,x11,x23
msub x16,x16,x25,x17
add x3,x3,x16
smulh x16,x3,x26
msub x3,x16,x25,x3
smulh x16,x12,x24
mul x17,x12,x23
msub x16,x16,x25,x17
add x4,x4,x16
smulh x16,x4,x26
msub x4,x16,x25,x4
smulh x16,x13,x24
mul x17,x13,x23
msub x16,x16,x25,x17
add x5,x5,x16
smulh x16,x5,x26
msub x5,x16,x25,x5
smulh x16,x14,x24
mul x17,x14,x23
msub x16,x16,x25,x17
add x6,x6,x16
smulh x16,x6,x26
msub x6,x16,x25,x6
smulh x16,x15,x24
mul x17,x15,x23
msub x16,x16,x25,x17
add x7,x7,x16
smulh x16,x7,x26
msub x7,x16,x25,x7
st64b x0,[x19]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
subs x22,x22,#1
b.ne L_fl_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
add sp,sp,#64
L_fl_ret:
ret
.p2align 4
.globl _ntt61_pruned_copy_soa8_ls64_asm
_ntt61_pruned_copy_soa8_ls64_asm:
cbz x2,L_pc_ret
mov x16,x0
mov x17,x1
mov x15,x2
L_pc_loop:
ld64b x0,[x17]
st64b x0,[x16]
add x17,x17,#64
add x16,x16,#64
subs x15,x15,#1
b.ne L_pc_loop
L_pc_ret:
ret
.p2align 4
.globl _ntt61_barrett_shrink_soa8_ls64_asm
_ntt61_barrett_shrink_soa8_ls64_asm:
cbz x1,L_bs_ret
mov x12,x0
mov x13,x1
mov x14,x2
mov x15,x3
L_bs_loop:
ld64b x0,[x12]
smulh x16,x0,x15
msub x0,x16,x14,x0
smulh x16,x1,x15
msub x1,x16,x14,x1
smulh x16,x2,x15
msub x2,x16,x14,x2
smulh x16,x3,x15
msub x3,x16,x14,x3
smulh x16,x4,x15
msub x4,x16,x14,x4
smulh x16,x5,x15
msub x5,x16,x14,x5
smulh x16,x6,x15
msub x6,x16,x14,x6
smulh x16,x7,x15
msub x7,x16,x14,x7
st64b x0,[x12]
add x12,x12,#64
subs x13,x13,#1
b.ne L_bs_loop
L_bs_ret:
ret
.p2align 4
.globl _ntt61_shoup_scale_soa8_ls64_asm
_ntt61_shoup_scale_soa8_ls64_asm:
cbz x1,L_ss_ret
mov x11,x0
mov x12,x1
mov x13,x2
mov x14,x3
mov x15,x4
L_ss_loop:
ld64b x0,[x11]
smulh x16,x0,x14
mul x17,x0,x13
msub x0,x16,x15,x17
smulh x16,x1,x14
mul x17,x1,x13
msub x1,x16,x15,x17
smulh x16,x2,x14
mul x17,x2,x13
msub x2,x16,x15,x17
smulh x16,x3,x14
mul x17,x3,x13
msub x3,x16,x15,x17
smulh x16,x4,x14
mul x17,x4,x13
msub x4,x16,x15,x17
smulh x16,x5,x14
mul x17,x5,x13
msub x5,x16,x15,x17
smulh x16,x6,x14
mul x17,x6,x13
msub x6,x16,x15,x17
smulh x16,x7,x14
mul x17,x7,x13
msub x7,x16,x15,x17
st64b x0,[x11]
add x11,x11,#64
subs x12,x12,#1
b.ne L_ss_loop
L_ss_ret:
ret
.p2align 4
.globl _ntt61_transpose_8x8_stp_ls64_asm
_ntt61_transpose_8x8_stp_ls64_asm:
cbz x4,L_tr_ret
sub sp,sp,#48
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
mov x22,x3
mov x23,x4
L_tr_lp:
mov x16,x20
ld64b x0,[x16]
add x16,x16,x21
ld64b x8,[x16]
add x16,x16,x21
add x17,x19,#0
stp x0,x8,[x17,#0]
add x17,x17,x22
stp x1,x9,[x17,#0]
add x17,x17,x22
stp x2,x10,[x17,#0]
add x17,x17,x22
stp x3,x11,[x17,#0]
add x17,x17,x22
stp x4,x12,[x17,#0]
add x17,x17,x22
stp x5,x13,[x17,#0]
add x17,x17,x22
stp x6,x14,[x17,#0]
add x17,x17,x22
stp x7,x15,[x17,#0]
ld64b x0,[x16]
add x16,x16,x21
ld64b x8,[x16]
add x16,x16,x21
add x17,x19,#16
stp x0,x8,[x17,#0]
add x17,x17,x22
stp x1,x9,[x17,#0]
add x17,x17,x22
stp x2,x10,[x17,#0]
add x17,x17,x22
stp x3,x11,[x17,#0]
add x17,x17,x22
stp x4,x12,[x17,#0]
add x17,x17,x22
stp x5,x13,[x17,#0]
add x17,x17,x22
stp x6,x14,[x17,#0]
add x17,x17,x22
stp x7,x15,[x17,#0]
ld64b x0,[x16]
add x16,x16,x21
ld64b x8,[x16]
add x16,x16,x21
add x17,x19,#32
stp x0,x8,[x17,#0]
add x17,x17,x22
stp x1,x9,[x17,#0]
add x17,x17,x22
stp x2,x10,[x17,#0]
add x17,x17,x22
stp x3,x11,[x17,#0]
add x17,x17,x22
stp x4,x12,[x17,#0]
add x17,x17,x22
stp x5,x13,[x17,#0]
add x17,x17,x22
stp x6,x14,[x17,#0]
add x17,x17,x22
stp x7,x15,[x17,#0]
ld64b x0,[x16]
add x16,x16,x21
ld64b x8,[x16]
add x17,x19,#48
stp x0,x8,[x17,#0]
add x17,x17,x22
stp x1,x9,[x17,#0]
add x17,x17,x22
stp x2,x10,[x17,#0]
add x17,x17,x22
stp x3,x11,[x17,#0]
add x17,x17,x22
stp x4,x12,[x17,#0]
add x17,x17,x22
stp x5,x13,[x17,#0]
add x17,x17,x22
stp x6,x14,[x17,#0]
add x17,x17,x22
stp x7,x15,[x17,#0]
add x19,x19,x22,lsl #3
add x20,x20,#64
subs x23,x23,#1
b.ne L_tr_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
L_tr_ret:
ret
.p2align 4
.globl _chain_hash_probe_insert_v56_asm
_chain_hash_probe_insert_v56_asm:
cbz x1,L_ch_ret
sub sp,sp,#64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
ldr x19,[x4,#0]
ldr x20,[x6,#0]
L_ch_rec:
ldr x10,[x0,#24]
lsr x10,x10,#63
cbz x10,L_ch_skip
ldp x8,x9,[x0,#0]
extr x11,x9,x8,#48
and x11,x11,x7
lsr x12,x9,#42
ldr x13,[x2,x11,lsl #3]
mov x14,x13
cbz x13,L_ch_ins
L_ch_walk:
sub x15,x13,#1
add x15,x3,x15,lsl #4
ldp x16,x17,[x15,#0]
lsr x21,x16,#42
cmp x21,x12
b.ne L_ch_next
add x22,x5,x20,lsl #4
stp x17,x19,[x22,#0]
add x20,x20,#1
L_ch_next:
ubfx x13,x16,#0,#42
cbnz x13,L_ch_walk
L_ch_ins:
orr x16,x14,x12,lsl #42
sub x15,x19,#1
add x15,x3,x15,lsl #4
stp x16,x19,[x15,#0]
str x19,[x2,x11,lsl #3]
L_ch_skip:
add x19,x19,#1
add x0,x0,#32
subs x1,x1,#1
b.ne L_ch_rec
str x19,[x4,#0]
str x20,[x6,#0]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
add sp,sp,#64
L_ch_ret:
ret
.p2align 4
.globl _chain_hash_tag167_cmp_v56_asm
_chain_hash_tag167_cmp_v56_asm:
sub x1,x1,#1
sub x2,x2,#1
add x3,x0,x1,lsl #5
add x4,x0,x2,lsl #5
ldp x5,x6,[x3,#0]
ldp x7,x8,[x4,#0]
eor x5,x5,x7
eor x6,x6,x8
orr x5,x5,x6
ldr x6,[x3,#16]
ldr x7,[x4,#16]
eor x6,x6,x7
and x6,x6,#0x7fffffffff
orr x5,x5,x6
cmp x5,#0
mov x9,#1
csel x0,x9,xzr,eq
ret
.p2align 4
.globl _chain_hash_zero_heads_v56_ls64_asm
_chain_hash_zero_heads_v56_ls64_asm:
cbz x1,L_zh_ret
mov x8,xzr
mov x9,xzr
mov x10,xzr
mov x11,xzr
mov x12,xzr
mov x13,xzr
mov x14,xzr
mov x15,xzr
lsr x2,x1,#2
cbz x2,L_zh_tail_chk
L_zh_lp4:
st64b x8,[x0]
add x0,x0,#64
st64b x8,[x0]
add x0,x0,#64
st64b x8,[x0]
add x0,x0,#64
st64b x8,[x0]
add x0,x0,#64
subs x2,x2,#1
b.ne L_zh_lp4
L_zh_tail_chk:
and x1,x1,#3
cbz x1,L_zh_ret
L_zh_lp1:
st64b x8,[x0]
add x0,x0,#64
subs x1,x1,#1
b.ne L_zh_lp1
L_zh_ret:
ret
.p2align 4
.globl _ntt60_tw_gen_fused_step_asm
_ntt60_tw_gen_fused_step_asm:
cbz x1,L_twgen54_ret
sub sp,sp,#48
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
lsr x22,x5,#1
neg x23,x22
movz x24,#0x8000,lsl #48
L_twgen54_lp:
sub x8,x21,x5
cmp x21,x22
csel x21,x8,x21,gt
add x8,x21,x5
cmp x21,x23
csel x21,x8,x21,lt
add x9,x21,x5
cmp x21,#0
csel x9,x9,x21,lt
mul x10,x9,x6
mul x11,x9,x7
umulh x12,x9,x7
adds x11,x11,x24
adc x12,x12,x10
mul x13,x12,x5
neg x13,x13
add x8,x12,#1
cmp x13,x22
csel x12,x8,x12,gt
sub x8,x12,#1
cmp x13,x23
csel x12,x8,x12,lt
stp x21,x12,[x19],#16
smulh x16,x21,x4
mul x17,x21,x3
msub x21,x16,x5,x17
subs x20,x20,#1
b.ne L_twgen54_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
L_twgen54_ret:
ret
.p2align 4
.globl _ntt61_dft12_ls64_asm
_ntt61_dft12_ls64_asm:
cbz x1,L_d12_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x12,x0
mov x13,x1
mov x14,x2
ldp x28,x27,[x14,#0]
ldp x21,x22,[x14,#16]
ldp x23,x24,[x14,#32]
ldp x25,x26,[x14,#48]
L_d12_loop:
ldp x0,x1,[x12,#0]
ldp x2,x3,[x12,#16]
ldp x4,x5,[x12,#32]
ldp x6,x7,[x12,#48]
ldp x8,x9,[x12,#64]
ldp x10,x11,[x12,#80]
add x16,x4,x8
sub x17,x4,x8
add x19,x0,x16
smulh x20,x16,x22
mul x29,x16,x21
msub x16,x20,x28,x29
add x16,x0,x16
smulh x20,x17,x24
mul x29,x17,x23
msub x17,x20,x28,x29
add x4,x16,x17
sub x8,x16,x17
smulh x20,x19,x27
msub x0,x20,x28,x19
smulh x20,x4,x27
msub x4,x20,x28,x4
smulh x20,x8,x27
msub x8,x20,x28,x8
add x16,x1,x5
sub x17,x1,x5
add x19,x9,x16
smulh x20,x16,x22
mul x29,x16,x21
msub x16,x20,x28,x29
add x16,x9,x16
smulh x20,x17,x24
mul x29,x17,x23
msub x17,x20,x28,x29
add x1,x16,x17
sub x5,x16,x17
smulh x20,x19,x27
msub x9,x20,x28,x19
smulh x20,x1,x27
msub x1,x20,x28,x1
smulh x20,x5,x27
msub x5,x20,x28,x5
add x16,x10,x2
sub x17,x10,x2
add x19,x6,x16
smulh x20,x16,x22
mul x29,x16,x21
msub x16,x20,x28,x29
add x16,x6,x16
smulh x20,x17,x24
mul x29,x17,x23
msub x17,x20,x28,x29
add x10,x16,x17
sub x2,x16,x17
smulh x20,x19,x27
msub x6,x20,x28,x19
smulh x20,x10,x27
msub x10,x20,x28,x10
smulh x20,x2,x27
msub x2,x20,x28,x2
add x16,x7,x11
sub x17,x7,x11
add x19,x3,x16
smulh x20,x16,x22
mul x29,x16,x21
msub x16,x20,x28,x29
add x16,x3,x16
smulh x20,x17,x24
mul x29,x17,x23
msub x17,x20,x28,x29
add x7,x16,x17
sub x11,x16,x17
smulh x20,x19,x27
msub x3,x20,x28,x19
smulh x20,x7,x27
msub x7,x20,x28,x7
smulh x20,x11,x27
msub x11,x20,x28,x11
mov x29,x25
mov x30,x26
add x16,x0,x6
sub x17,x0,x6
sub x16,x16,x28
add x19,x9,x3
sub x20,x9,x3
sub x19,x19,x28
smulh x0,x20,x30
mul x6,x20,x29
msub x20,x0,x28,x6
add x0,x16,x19
sub x6,x16,x19
add x9,x17,x20
sub x3,x17,x20
add x16,x4,x10
sub x17,x4,x10
sub x16,x16,x28
add x19,x1,x7
sub x20,x1,x7
sub x19,x19,x28
smulh x4,x20,x30
mul x10,x20,x29
msub x20,x4,x28,x10
add x4,x16,x19
sub x10,x16,x19
add x1,x17,x20
sub x7,x17,x20
add x16,x8,x2
sub x17,x8,x2
sub x16,x16,x28
add x19,x5,x11
sub x20,x5,x11
sub x19,x19,x28
smulh x8,x20,x30
mul x2,x20,x29
msub x20,x8,x28,x2
add x8,x16,x19
sub x2,x16,x19
add x5,x17,x20
sub x11,x17,x20
stp x0,x1,[x12,#0]
stp x2,x3,[x12,#16]
stp x4,x5,[x12,#32]
stp x6,x7,[x12,#48]
stp x8,x9,[x12,#64]
stp x10,x11,[x12,#80]
add x12,x12,#96
subs x13,x13,#1
b.ne L_d12_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L_d12_ret:
ret
.p2align 4
.globl _explicit_crt14_modp_ls64_asm
_explicit_crt14_modp_ls64_asm:
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x27,x0
mov x28,x3
mov x19,xzr
mov x20,xzr
mov x21,xzr
mov x22,xzr
mov x23,xzr
mov x24,xzr
mov x25,xzr
mov x26,xzr
mov x29,#14
L_crt14_loop:
ldr x4,[x1],#8
ldp x5,x6,[x2,#0]
ldp x7,x8,[x2,#16]
ldr x9,[x2,#32]
smulh x10,x4,x7
mul x11,x4,x6
msub x4,x10,x5,x11
sub x10,x4,x5
cmp x4,x9
csel x4,x10,x4,gt
smulh x10,x4,x8
add x26,x26,x10
add x11,x2,#40
add x12,x2,#88
neg x10,x4
cmp x4,#0
csel x4,x10,x4,lt
csel x11,x12,x11,lt
ldp x6,x7,[x11,#0]
ldp x8,x9,[x11,#16]
ldp x12,x13,[x11,#32]
mul x14,x4,x6
mul x15,x4,x7
mul x16,x4,x8
mul x17,x4,x9
mul x0,x4,x12
mul x30,x4,x13
adds x19,x19,x14
adcs x20,x20,x15
adcs x21,x21,x16
adcs x22,x22,x17
adcs x23,x23,x0
adcs x24,x24,x30
adc x25,x25,xzr
umulh x14,x4,x6
umulh x15,x4,x7
umulh x16,x4,x8
umulh x17,x4,x9
umulh x0,x4,x12
umulh x30,x4,x13
adds x20,x20,x14
adcs x21,x21,x15
adcs x22,x22,x16
adcs x23,x23,x17
adcs x24,x24,x0
adc x25,x25,x30
add x2,x2,#144
subs x29,x29,#1
b.ne L_crt14_loop
movz x10,#1,lsl #48
lsl x10,x10,#7
add x26,x26,x10
asr x26,x26,#56
add x11,x28,#104
add x12,x28,#56
neg x10,x26
cmp x26,#0
csel x4,x10,x26,lt
csel x11,x12,x11,lt
ldp x6,x7,[x11,#0]
ldp x8,x9,[x11,#16]
ldp x12,x13,[x11,#32]
mul x14,x4,x6
mul x15,x4,x7
mul x16,x4,x8
mul x17,x4,x9
mul x0,x4,x12
mul x30,x4,x13
adds x19,x19,x14
adcs x20,x20,x15
adcs x21,x21,x16
adcs x22,x22,x17
adcs x23,x23,x0
adcs x24,x24,x30
adc x25,x25,xzr
umulh x14,x4,x6
umulh x15,x4,x7
umulh x16,x4,x8
umulh x17,x4,x9
umulh x0,x4,x12
umulh x30,x4,x13
adds x20,x20,x14
adcs x21,x21,x15
adcs x22,x22,x16
adcs x23,x23,x17
adcs x24,x24,x0
adc x25,x25,x30
ldr x5,[x28,#48]
mul x4,x19,x5
ldp x6,x7,[x28,#0]
ldp x8,x9,[x28,#16]
ldp x12,x13,[x28,#32]
mul x14,x4,x6
mul x15,x4,x7
mul x16,x4,x8
mul x17,x4,x9
mul x0,x4,x12
mul x30,x4,x13
adds xzr,x19,x14
adcs x20,x20,x15
adcs x21,x21,x16
adcs x22,x22,x17
adcs x23,x23,x0
adcs x24,x24,x30
adc x25,x25,xzr
umulh x14,x4,x6
umulh x15,x4,x7
umulh x16,x4,x8
umulh x17,x4,x9
umulh x0,x4,x12
umulh x30,x4,x13
adds x20,x20,x14
adcs x21,x21,x15
adcs x22,x22,x16
adcs x23,x23,x17
adcs x24,x24,x0
adc x25,x25,x30
subs x14,x20,x6
sbcs x15,x21,x7
sbcs x16,x22,x8
sbcs x17,x23,x9
sbcs x0,x24,x12
sbcs x30,x25,x13
csel x20,x14,x20,hs
csel x21,x15,x21,hs
csel x22,x16,x22,hs
csel x23,x17,x23,hs
csel x24,x0,x24,hs
csel x25,x30,x25,hs
stp x20,x21,[x27,#0]
stp x22,x23,[x27,#16]
stp x24,x25,[x27,#32]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
ret
.p2align 4
.globl _ntt60_v59_dft25_inv_v80_asm
_ntt60_v59_dft25_inv_v80_asm:
cbz x1,L__ntt60_v59_dft25_inv_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x27,x1
mov x29,x2
ldp x28,x23,[x29,#0]
L__ntt60_v59_dft25_inv_v80_asm_blk:
mov x21,x20
mov x22,#5
L__ntt60_v59_dft25_inv_v80_asm_c1:
ldr x0,[x21,#0]
ldr x1,[x21,#40]
ldr x4,[x21,#160]
ldr x2,[x21,#80]
ldr x3,[x21,#120]
add x1,x1,x4
sub x4,x1,x4,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x23
msub x1,x16,x28,x1
add x0,x0,x1
smulh x16,x0,x23
msub x0,x16,x28,x0
str x0,[x21,#0]
ldp x19,x24,[x29,#16]
smulh x16,x1,x24
mul x17,x1,x19
msub x1,x16,x28,x17
add x0,x0,x1
ldp x19,x24,[x29,#32]
smulh x16,x2,x24
mul x17,x2,x19
msub x2,x16,x28,x17
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x5,x4,x3
ldp x19,x24,[x29,#80]
smulh x16,x5,x24
mul x17,x5,x19
msub x5,x16,x28,x17
ldp x19,x24,[x29,#64]
smulh x16,x3,x24
mul x17,x3,x19
msub x3,x16,x28,x17
sub x3,x5,x3
ldp x19,x24,[x29,#48]
smulh x16,x4,x24
mul x17,x4,x19
msub x4,x16,x28,x17
add x4,x5,x4
sub x0,x0,x28
add x0,x0,x4
sub x4,x0,x4,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
smulh x16,x4,x23
msub x4,x16,x28,x4
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x2,x23
msub x2,x16,x28,x2
smulh x16,x3,x23
msub x3,x16,x28,x3
str x0,[x21,#40]
str x4,[x21,#160]
str x2,[x21,#80]
str x3,[x21,#120]
add x21,x21,#8
subs x22,x22,#1
b.ne L__ntt60_v59_dft25_inv_v80_asm_c1
ldr x0,[x20,#48]
ldp x19,x24,[x29,#160]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#48]
ldr x0,[x20,#56]
ldp x19,x24,[x29,#176]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#56]
ldr x0,[x20,#64]
ldp x19,x24,[x29,#192]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#64]
ldr x0,[x20,#72]
ldp x19,x24,[x29,#208]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#72]
ldr x0,[x20,#88]
ldp x19,x24,[x29,#224]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#88]
ldr x0,[x20,#96]
ldp x19,x24,[x29,#240]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#96]
ldr x0,[x20,#104]
ldp x19,x24,[x29,#256]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#104]
ldr x0,[x20,#112]
ldp x19,x24,[x29,#272]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#112]
ldr x0,[x20,#128]
ldp x19,x24,[x29,#288]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#128]
ldr x0,[x20,#136]
ldp x19,x24,[x29,#304]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#136]
ldr x0,[x20,#144]
ldp x19,x24,[x29,#320]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#144]
ldr x0,[x20,#152]
ldp x19,x24,[x29,#336]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#152]
ldr x0,[x20,#168]
ldp x19,x24,[x29,#352]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#168]
ldr x0,[x20,#176]
ldp x19,x24,[x29,#368]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#176]
ldr x0,[x20,#184]
ldp x19,x24,[x29,#384]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#184]
ldr x0,[x20,#192]
ldp x19,x24,[x29,#400]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#192]
mov x21,x20
mov x22,#5
L__ntt60_v59_dft25_inv_v80_asm_r1:
ldr x0,[x21,#0]
ldr x1,[x21,#8]
ldr x4,[x21,#32]
ldr x2,[x21,#16]
ldr x3,[x21,#24]
add x1,x1,x4
sub x4,x1,x4,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x23
msub x1,x16,x28,x1
add x0,x0,x1
smulh x16,x0,x23
msub x0,x16,x28,x0
str x0,[x21,#0]
ldp x19,x24,[x29,#16]
smulh x16,x1,x24
mul x17,x1,x19
msub x1,x16,x28,x17
add x0,x0,x1
ldp x19,x24,[x29,#32]
smulh x16,x2,x24
mul x17,x2,x19
msub x2,x16,x28,x17
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x5,x4,x3
ldp x19,x24,[x29,#80]
smulh x16,x5,x24
mul x17,x5,x19
msub x5,x16,x28,x17
ldp x19,x24,[x29,#64]
smulh x16,x3,x24
mul x17,x3,x19
msub x3,x16,x28,x17
sub x3,x5,x3
ldp x19,x24,[x29,#48]
smulh x16,x4,x24
mul x17,x4,x19
msub x4,x16,x28,x17
add x4,x5,x4
sub x0,x0,x28
add x0,x0,x4
sub x4,x0,x4,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
smulh x16,x4,x23
msub x4,x16,x28,x4
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x2,x23
msub x2,x16,x28,x2
smulh x16,x3,x23
msub x3,x16,x28,x3
str x0,[x21,#8]
str x4,[x21,#32]
str x2,[x21,#16]
str x3,[x21,#24]
add x21,x21,#40
subs x22,x22,#1
b.ne L__ntt60_v59_dft25_inv_v80_asm_r1
add x20,x20,#200
subs x27,x27,#1
b.ne L__ntt60_v59_dft25_inv_v80_asm_blk
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_v59_dft25_inv_v80_asm_ret:
ret
.p2align 4
.globl _ntt60_v59_dft25_fwd_pruned_v80_asm
_ntt60_v59_dft25_fwd_pruned_v80_asm:
cbz x1,L__ntt60_v59_dft25_fwd_pruned_v80_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x27,x1
mov x29,x2
ldp x28,x23,[x29,#0]
L__ntt60_v59_dft25_fwd_pruned_v80_asm_blk:
mov x21,x20
mov x22,#5
L__ntt60_v59_dft25_fwd_pruned_v80_asm_c1:
ldr x0,[x21,#0]
ldr x1,[x21,#40]
ldr x2,[x21,#80]
mov x4,x1
mov x3,x2
add x1,x1,x2
sub x2,x1,x2,lsl #1
add x0,x0,x1
smulh x16,x0,x23
msub x0,x16,x28,x0
str x0,[x21,#0]
ldp x19,x24,[x29,#16]
smulh x16,x1,x24
mul x17,x1,x19
msub x1,x16,x28,x17
add x0,x0,x1
ldp x19,x24,[x29,#32]
smulh x16,x2,x24
mul x17,x2,x19
msub x2,x16,x28,x17
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x5,x4,x3
ldp x19,x24,[x29,#80]
smulh x16,x5,x24
mul x17,x5,x19
msub x5,x16,x28,x17
ldp x19,x24,[x29,#64]
smulh x16,x3,x24
mul x17,x3,x19
msub x3,x16,x28,x17
sub x3,x5,x3
ldp x19,x24,[x29,#48]
smulh x16,x4,x24
mul x17,x4,x19
msub x4,x16,x28,x17
add x4,x5,x4
sub x0,x0,x28
add x0,x0,x4
sub x4,x0,x4,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
smulh x16,x4,x23
msub x4,x16,x28,x4
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x2,x23
msub x2,x16,x28,x2
smulh x16,x3,x23
msub x3,x16,x28,x3
str x0,[x21,#40]
str x4,[x21,#160]
str x2,[x21,#80]
str x3,[x21,#120]
add x21,x21,#8
subs x22,x22,#1
b.ne L__ntt60_v59_dft25_fwd_pruned_v80_asm_c1
ldr x0,[x20,#48]
ldp x19,x24,[x29,#160]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#48]
ldr x0,[x20,#56]
ldp x19,x24,[x29,#176]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#56]
ldr x0,[x20,#64]
ldp x19,x24,[x29,#192]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#64]
ldr x0,[x20,#72]
ldp x19,x24,[x29,#208]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#72]
ldr x0,[x20,#88]
ldp x19,x24,[x29,#224]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#88]
ldr x0,[x20,#96]
ldp x19,x24,[x29,#240]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#96]
ldr x0,[x20,#104]
ldp x19,x24,[x29,#256]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#104]
ldr x0,[x20,#112]
ldp x19,x24,[x29,#272]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#112]
ldr x0,[x20,#128]
ldp x19,x24,[x29,#288]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#128]
ldr x0,[x20,#136]
ldp x19,x24,[x29,#304]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#136]
ldr x0,[x20,#144]
ldp x19,x24,[x29,#320]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#144]
ldr x0,[x20,#152]
ldp x19,x24,[x29,#336]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#152]
ldr x0,[x20,#168]
ldp x19,x24,[x29,#352]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#168]
ldr x0,[x20,#176]
ldp x19,x24,[x29,#368]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#176]
ldr x0,[x20,#184]
ldp x19,x24,[x29,#384]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#184]
ldr x0,[x20,#192]
ldp x19,x24,[x29,#400]
smulh x16,x0,x24
mul x17,x0,x19
msub x0,x16,x28,x17
str x0,[x20,#192]
mov x21,x20
mov x22,#5
L__ntt60_v59_dft25_fwd_pruned_v80_asm_r1:
ldr x0,[x21,#0]
ldr x1,[x21,#8]
ldr x4,[x21,#32]
ldr x2,[x21,#16]
ldr x3,[x21,#24]
add x1,x1,x4
sub x4,x1,x4,lsl #1
add x2,x2,x3
sub x3,x2,x3,lsl #1
add x1,x1,x2
sub x2,x1,x2,lsl #1
smulh x16,x1,x23
msub x1,x16,x28,x1
add x0,x0,x1
smulh x16,x0,x23
msub x0,x16,x28,x0
str x0,[x21,#0]
ldp x19,x24,[x29,#16]
smulh x16,x1,x24
mul x17,x1,x19
msub x1,x16,x28,x17
add x0,x0,x1
ldp x19,x24,[x29,#32]
smulh x16,x2,x24
mul x17,x2,x19
msub x2,x16,x28,x17
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x5,x4,x3
ldp x19,x24,[x29,#80]
smulh x16,x5,x24
mul x17,x5,x19
msub x5,x16,x28,x17
ldp x19,x24,[x29,#64]
smulh x16,x3,x24
mul x17,x3,x19
msub x3,x16,x28,x17
sub x3,x5,x3
ldp x19,x24,[x29,#48]
smulh x16,x4,x24
mul x17,x4,x19
msub x4,x16,x28,x17
add x4,x5,x4
sub x0,x0,x28
add x0,x0,x4
sub x4,x0,x4,lsl #1
smulh x16,x0,x23
msub x0,x16,x28,x0
smulh x16,x4,x23
msub x4,x16,x28,x4
add x2,x2,x3
sub x3,x2,x3,lsl #1
smulh x16,x2,x23
msub x2,x16,x28,x2
smulh x16,x3,x23
msub x3,x16,x28,x3
str x0,[x21,#8]
str x4,[x21,#32]
str x2,[x21,#16]
str x3,[x21,#24]
add x21,x21,#40
subs x22,x22,#1
b.ne L__ntt60_v59_dft25_fwd_pruned_v80_asm_r1
add x20,x20,#200
subs x27,x27,#1
b.ne L__ntt60_v59_dft25_fwd_pruned_v80_asm_blk
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_v59_dft25_fwd_pruned_v80_asm_ret:
ret
.p2align 4
.globl _explicit_crt14_p191_v59_fast_ls64_asm
_explicit_crt14_p191_v59_fast_ls64_asm:
sub sp,sp,#128
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x27,x0
mov x28,x1
mov x19,x2
mov x21,x3
mov x29,x4
mov x30,x5
mov x20,x6
movz x25,#0x4000,lsl #48
ldp x15,x17,[x28,#0]
add x15,x15,x25
ubfx x14,x15,#0,#31
lsr x24,x15,#31
ldp x22,x23,[x21,#0]
add x16,x22,x14,lsl #6
ld64b x0,[x16]
mov x26,x6
mov x6,xzr
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x17,x17,x25
ubfx x14,x17,#0,#31
lsr x24,x17,#31
ldp x22,x23,[x21,#16]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldp x15,x17,[x28,#16]
add x15,x15,x25
ubfx x14,x15,#0,#31
lsr x24,x15,#31
ldp x22,x23,[x21,#32]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x17,x17,x25
ubfx x14,x17,#0,#31
lsr x24,x17,#31
ldp x22,x23,[x21,#48]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldp x15,x17,[x28,#32]
add x15,x15,x25
ubfx x14,x15,#0,#31
lsr x24,x15,#31
ldp x22,x23,[x21,#64]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x17,x17,x25
ubfx x14,x17,#0,#31
lsr x24,x17,#31
ldp x22,x23,[x21,#80]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldp x15,x17,[x28,#48]
add x15,x15,x25
ubfx x14,x15,#0,#31
lsr x24,x15,#31
ldp x22,x23,[x21,#96]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x17,x17,x25
ubfx x14,x17,#0,#31
lsr x24,x17,#31
ldp x22,x23,[x21,#112]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldp x15,x17,[x28,#64]
add x15,x15,x25
ubfx x14,x15,#0,#31
lsr x24,x15,#31
ldp x22,x23,[x21,#128]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x17,x17,x25
ubfx x14,x17,#0,#31
lsr x24,x17,#31
ldp x22,x23,[x21,#144]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldp x15,x17,[x28,#80]
add x15,x15,x25
ubfx x14,x15,#0,#31
lsr x24,x15,#31
ldp x22,x23,[x21,#160]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x17,x17,x25
ubfx x14,x17,#0,#31
lsr x24,x17,#31
ldp x22,x23,[x21,#176]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldp x15,x17,[x28,#96]
add x15,x15,x25
ubfx x14,x15,#0,#31
lsr x24,x15,#31
ldp x22,x23,[x21,#192]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x17,x17,x25
ubfx x14,x17,#0,#31
lsr x24,x17,#31
ldp x22,x23,[x21,#208]
add x16,x22,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x16,x23,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
movz x14,#0x0080,lsl #48
add x26,x26,x14
asr x26,x26,#56
add x26,x26,#41
add x16,x19,x26,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
extr x14,x6,x5,#60
and x5,x5,#0x0fffffffffffffff
add x14,x14,#82
add x16,x19,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
ld64b x8,[x19]
subs x8,x0,x8
sbcs x9,x1,x9
sbcs x10,x2,x10
sbcs x11,x3,x11
sbcs x12,x4,x12
sbcs x13,x5,x13
csel x0,x8,x0,hs
csel x1,x9,x1,hs
csel x2,x10,x2,hs
csel x3,x11,x3,hs
csel x4,x12,x4,hs
csel x5,x13,x5,hs
extr x6,x3,x2,#62
extr x7,x4,x3,#62
extr x8,x5,x4,#62
and x2,x2,#0x3fffffffffffffff
ldp x3,x4,[x29,#24]
ldr x5,[x29,#40]
mul x9,x3,x6
umulh x10,x3,x6
mul x14,x3,x7
umulh x11,x3,x7
adds x10,x10,x14
mul x14,x3,x8
umulh x12,x3,x8
adcs x11,x11,x14
adc x12,x12,xzr
mul x14,x4,x6
mul x15,x4,x7
mul x16,x4,x8
adds x10,x10,x14
adcs x11,x11,x15
adcs x12,x12,x16
adc x13,xzr,xzr
umulh x14,x4,x6
umulh x15,x4,x7
umulh x16,x4,x8
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,x16
mul x14,x5,x6
mul x15,x5,x7
mul x16,x5,x8
adds x11,x11,x14
adcs x12,x12,x15
adcs x13,x13,x16
adc x25,xzr,xzr
umulh x14,x5,x6
umulh x15,x5,x7
umulh x16,x5,x8
adds x12,x12,x14
adcs x13,x13,x15
adc x25,x25,x16
ldp x3,x4,[x29,#0]
ldr x5,[x29,#16]
mul x19,x3,x0
umulh x21,x3,x0
mul x14,x3,x1
umulh x22,x3,x1
adds x21,x21,x14
mul x14,x3,x2
umulh x23,x3,x2
adcs x22,x22,x14
adc x23,x23,xzr
mul x14,x4,x0
mul x15,x4,x1
mul x16,x4,x2
adds x21,x21,x14
adcs x22,x22,x15
adcs x23,x23,x16
adc x24,xzr,xzr
umulh x14,x4,x0
umulh x15,x4,x1
umulh x16,x4,x2
adds x22,x22,x14
adcs x23,x23,x15
adc x24,x24,x16
mul x14,x5,x0
mul x15,x5,x1
mul x16,x5,x2
adds x22,x22,x14
adcs x23,x23,x15
adcs x24,x24,x16
adc x26,xzr,xzr
umulh x14,x5,x0
umulh x15,x5,x1
umulh x16,x5,x2
adds x23,x23,x14
adcs x24,x24,x15
adc x26,x26,x16
adds x9,x9,x19
adcs x10,x10,x21
adcs x11,x11,x22
adcs x12,x12,x23
adcs x13,x13,x24
adc x25,x25,x26
mov x0,#38
mul x14,x12,x0
umulh x15,x12,x0
mul x16,x13,x0
umulh x17,x13,x0
mul x1,x25,x0
umulh x2,x25,x0
adds x15,x15,x16
adcs x1,x1,x17
adc x2,x2,xzr
adds x22,x9,x14
adcs x23,x10,x15
adcs x24,x11,x1
adc x2,x2,xzr
ldp x14,x15,[x29,#48]
ldr x16,[x29,#64]
adds x22,x22,x14
adcs x23,x23,x15
adcs x24,x24,x16
adc x2,x2,xzr
mov x13,#19
extr x14,x2,x24,#63
and x24,x24,#0x7fffffffffffffff
mul x14,x14,x13
adds x22,x22,x14
adcs x23,x23,xzr
adc x24,x24,xzr
adds x8,x22,x13
adcs x9,x23,xzr
adc x10,x24,xzr
lsr x14,x10,#63
cmp x14,#0
and x10,x10,#0x7fffffffffffffff
csel x22,x8,x22,ne
csel x23,x9,x23,ne
csel x24,x10,x24,ne
mov x13,#38
mul x1,x22,x23
umulh x2,x22,x23
mul x14,x22,x24
umulh x6,x22,x24
adds x2,x2,x14
mul x14,x23,x24
umulh x7,x23,x24
adcs x6,x6,x14
adc x7,x7,xzr
adds x1,x1,x1
adcs x2,x2,x2
adcs x6,x6,x6
adcs x7,x7,x7
adc x8,xzr,xzr
mul x3,x22,x22
umulh x14,x22,x22
mul x15,x23,x23
umulh x16,x23,x23
mul x17,x24,x24
umulh x9,x24,x24
adds x4,x1,x14
adcs x5,x2,x15
adcs x6,x6,x16
adcs x7,x7,x17
adc x8,x8,x9
mul x14,x6,x13
umulh x15,x6,x13
mul x16,x7,x13
umulh x17,x7,x13
mul x9,x8,x13
umulh x12,x8,x13
adds x15,x15,x16
adcs x9,x9,x17
adc x12,x12,xzr
adds x3,x3,x14
adcs x4,x4,x15
adcs x5,x5,x9
adc x12,x12,xzr
mul x14,x12,x13
adds x3,x3,x14
adcs x4,x4,xzr
adcs x5,x5,xzr
csel x14,x13,xzr,hs
add x3,x3,x14
ldp x14,x15,[x30,#0]
ldr x16,[x30,#16]
adds x0,x3,x14
adcs x1,x4,x15
adcs x2,x5,x16
csel x14,x13,xzr,hs
adds x0,x0,x14
adcs x1,x1,xzr
adc x2,x2,xzr
mul x6,x0,x22
umulh x7,x0,x22
mul x14,x0,x23
umulh x8,x0,x23
adds x7,x7,x14
mul x14,x0,x24
umulh x9,x0,x24
adcs x8,x8,x14
adc x9,x9,xzr
mul x14,x1,x22
mul x15,x1,x23
mul x16,x1,x24
adds x7,x7,x14
adcs x8,x8,x15
adcs x9,x9,x16
adc x10,xzr,xzr
umulh x14,x1,x22
umulh x15,x1,x23
umulh x16,x1,x24
adds x8,x8,x14
adcs x9,x9,x15
adc x10,x10,x16
mul x14,x2,x22
mul x15,x2,x23
mul x16,x2,x24
adds x8,x8,x14
adcs x9,x9,x15
adcs x10,x10,x16
adc x11,xzr,xzr
umulh x14,x2,x22
umulh x15,x2,x23
umulh x16,x2,x24
adds x9,x9,x14
adcs x10,x10,x15
adc x11,x11,x16
mul x14,x9,x13
umulh x15,x9,x13
mul x16,x10,x13
umulh x17,x10,x13
mul x25,x11,x13
umulh x12,x11,x13
adds x15,x15,x16
adcs x25,x25,x17
adc x12,x12,xzr
adds x0,x6,x14
adcs x1,x7,x15
adcs x2,x8,x25
adc x12,x12,xzr
ldp x14,x15,[x30,#32]
ldr x16,[x30,#48]
adds x0,x0,x14
adcs x1,x1,x15
adcs x2,x2,x16
adc x12,x12,xzr
mul x14,x12,x13
adds x0,x0,x14
adcs x1,x1,xzr
adcs x2,x2,xzr
csel x14,x13,xzr,hs
add x0,x0,x14
ldp x14,x15,[x30,#64]
ldr x16,[x30,#80]
adds x22,x3,x14
adcs x23,x4,x15
adcs x24,x5,x16
csel x14,x13,xzr,hs
adds x22,x22,x14
adcs x23,x23,xzr
adc x24,x24,xzr
mul x6,x0,x22
umulh x7,x0,x22
mul x14,x0,x23
umulh x8,x0,x23
adds x7,x7,x14
mul x14,x0,x24
umulh x9,x0,x24
adcs x8,x8,x14
adc x9,x9,xzr
mul x14,x1,x22
mul x15,x1,x23
mul x16,x1,x24
adds x7,x7,x14
adcs x8,x8,x15
adcs x9,x9,x16
adc x10,xzr,xzr
umulh x14,x1,x22
umulh x15,x1,x23
umulh x16,x1,x24
adds x8,x8,x14
adcs x9,x9,x15
adc x10,x10,x16
mul x14,x2,x22
mul x15,x2,x23
mul x16,x2,x24
adds x8,x8,x14
adcs x9,x9,x15
adcs x10,x10,x16
adc x11,xzr,xzr
umulh x14,x2,x22
umulh x15,x2,x23
umulh x16,x2,x24
adds x9,x9,x14
adcs x10,x10,x15
adc x11,x11,x16
mul x14,x9,x13
umulh x15,x9,x13
mul x16,x10,x13
umulh x17,x10,x13
mul x25,x11,x13
umulh x12,x11,x13
adds x15,x15,x16
adcs x25,x25,x17
adc x12,x12,xzr
adds x0,x6,x14
adcs x1,x7,x15
adcs x2,x8,x25
adc x12,x12,xzr
ldp x14,x15,[x30,#96]
ldr x16,[x30,#112]
adds x0,x0,x14
adcs x1,x1,x15
adcs x2,x2,x16
adc x12,x12,xzr
mov x13,#19
extr x14,x12,x2,#63
and x2,x2,#0x7fffffffffffffff
mul x14,x14,x13
adds x0,x0,x14
adcs x1,x1,xzr
adc x2,x2,xzr
adds x8,x0,x13
adcs x9,x1,xzr
adc x10,x2,xzr
lsr x14,x10,#63
cmp x14,#0
and x10,x10,#0x7fffffffffffffff
csel x0,x8,x0,ne
csel x1,x9,x1,ne
csel x2,x10,x2,ne
and x2,x2,#0x7fffffffff
ldp x10,x11,[x20,#0]
orr x2,x2,x10,lsl #39
lsr x3,x10,#25
orr x3,x3,x11
stp x0,x1,[x27,#0]
stp x2,x3,[x27,#16]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#128
ret
.p2align 4
.globl _tbld_l3a_packq_v59_step_asm
_tbld_l3a_packq_v59_step_asm:
ldp x12,x13,[x4,#0]
ldp x14,x15,[x4,#16]
add x12,x12,x14
subs x16,x12,x13
csel x12,x16,x12,hs
add x17,x2,#64
csel x2,x17,x2,hs
str x12,[x4,#0]
umulh x16,x12,x15
stp x16,xzr,[x0,#48]
ldp x6,x7,[x1,#0]
ldp x8,x9,[x1,#16]
ldp x10,x11,[x1,#32]
ldp x12,x13,[x2,#0]
adds x6,x6,x12
adcs x7,x7,x13
ldp x12,x13,[x2,#16]
adcs x8,x8,x12
adcs x9,x9,x13
ldp x12,x13,[x2,#32]
adcs x10,x10,x12
adc x11,x11,x13
ldp x12,x13,[x3,#0]
subs x12,x6,x12
sbcs x13,x7,x13
ldp x14,x15,[x3,#16]
sbcs x14,x8,x14
sbcs x15,x9,x15
ldp x16,x17,[x3,#32]
sbcs x16,x10,x16
sbcs x17,x11,x17
csel x6,x12,x6,hs
csel x7,x13,x7,hs
csel x8,x14,x8,hs
csel x9,x15,x9,hs
csel x10,x16,x10,hs
csel x11,x17,x11,hs
stp x6,x7,[x1,#0]
stp x8,x9,[x1,#16]
stp x10,x11,[x1,#32]
stp x6,x7,[x0,#0]
stp x8,x9,[x0,#16]
stp x10,x11,[x0,#32]
ret
.p2align 4
.globl _part_comb_resp1216_v61_ls64_asm
_part_comb_resp1216_v61_ls64_asm:
cbz x3,L_pcr1216_ret
sub sp,sp,#64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
mov x19,x0
mov x20,x0
mov x21,x1
mov x25,x2
mov x26,x3
mov x22,x3
L_pcr1216_hist_lp:
ldr x23,[x20]
add x20,x20,#1216
and x23,x23,#4095
ldr x24,[x21,x23,lsl #3]
add x24,x24,#1
str x24,[x21,x23,lsl #3]
subs x22,x22,#1
b.ne L_pcr1216_hist_lp
mov x22,x26
L_pcr1216_scat_lp:
ldr x23,[x19]
and x23,x23,#4095
ldr x24,[x25,x23,lsl #3]
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
str x24,[x25,x23,lsl #3]
subs x22,x22,#1
b.ne L_pcr1216_scat_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
add sp,sp,#64
L_pcr1216_ret:
ret
