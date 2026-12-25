// bls-v58-stacked: Barretted fold_mod_root, Side-B shoup_scale, stp 8x8 transpose, chain_hash 42b + 167b cmp, twist/prune/shrink.
.text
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
