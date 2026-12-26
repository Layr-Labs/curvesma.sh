// V81-Sub8377 Track A 128-Bit 2-Universal Dietzfelbinger Chain-Hash, 1-Pass H(2) Scatter (P=2^31), 4x Radix16 & Fast Table Builders (+ls64).
.text
.p2align 4
.globl _part_31b_h2_1pass_h1_v81_asm
_part_31b_h2_1pass_h1_v81_asm:
cbz x1,Lh31_ret
lsr x6,x1,#3
cbz x6,Lh31_tail
Lh31_u8:
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne Lh31_u8
Lh31_tail:
and x6,x1,#7
cbz x6,Lh31_ret
Lh31_t1:
ldp x8,x9,[x0],#32
ldp x10,x11,[x0,#-16]
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne Lh31_t1
Lh31_ret:
ret
.p2align 4
.globl _part_comb_req16_1pass_v77_asm
_part_comb_req16_1pass_v77_asm:
cbz x1,La30
lsr x6,x1,#3
cbz x6,La2
La50:
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x10,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x10,x11,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x12,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x14,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x14,x15,[x5],#16
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x10,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x10,x11,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x12,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x14,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x14,x15,[x5],#16
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne La50
La2:
and x6,x1,#7
cbz x6,La30
La24:
ldp x8,x9,[x0],#16
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne La24
La30:
ret
.p2align 4
.globl _radix16_pass_u64_asm
_radix16_pass_u64_asm:
cbz x1,La37
mov x5,x0
lsr x6,x1,#2
cbz x6,La18
La45:
ld64b x8,[x5]
add x5,x5,#64
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x10,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x12,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x14,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne La45
La18:
and x6,x1,#3
cbz x6,La13
La55:
ldr x7,[x5],#16
lsr x7,x7,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne La55
La13:
lsr x6,x1,#2
cbz x6,La15
La52:
ld64b x8,[x0]
add x0,x0,#64
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x10,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x10,x11,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x12,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x12,x13,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x14,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x14,x15,[x16],#16
str x16,[x3,x7,lsl #3]
subs x6,x6,#1
b.ne La52
La15:
and x6,x1,#3
cbz x6,La37
La44:
ldp x8,x9,[x0],#16
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
subs x6,x6,#1
b.ne La44
La37:
ret
.p2align 4
.globl _chain_hash_probe_insert_v81_tracka_asm
_chain_hash_probe_insert_v81_tracka_asm:
cbz x1,Lch_r
sub sp,sp,#128
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x4,x6,[sp,#96]
and x16,x1,#3
str x16,[sp,#112]
lsr x21,x1,#2
ldr x19,[x4]
ldr x20,[x6]
ldr x24,[x7,#0]
ldp x1,x4,[x7,#8]
ldp x6,x7,[x7,#24]
sub x23,x19,#1
add x23,x3,x23,lsl #4
cbz x21,Lch_tc
Lch_u4:
ld64b x8,[x0]
add x0,x0,#64
extr x28,x9,x8,#31
ubfx x29,x10,#0,#28
extr x29,x29,x9,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,Lch_i0
mov x28,x16
Lch_w0:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne Lch_n0
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
Lch_n0:
mov x28,x17
cbnz x28,Lch_w0
Lch_i0:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
extr x28,x13,x12,#31
ubfx x29,x14,#0,#28
extr x29,x29,x13,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,Lch_i1
mov x28,x16
Lch_w1:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne Lch_n1
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
Lch_n1:
mov x28,x17
cbnz x28,Lch_w1
Lch_i1:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
ld64b x8,[x0]
add x0,x0,#64
extr x28,x9,x8,#31
ubfx x29,x10,#0,#28
extr x29,x29,x9,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,Lch_i2
mov x28,x16
Lch_w2:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne Lch_n2
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
Lch_n2:
mov x28,x17
cbnz x28,Lch_w2
Lch_i2:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
extr x28,x13,x12,#31
ubfx x29,x14,#0,#28
extr x29,x29,x13,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,Lch_i3
mov x28,x16
Lch_w3:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne Lch_n3
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
Lch_n3:
mov x28,x17
cbnz x28,Lch_w3
Lch_i3:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
subs x21,x21,#1
b.ne Lch_u4
Lch_tc:
ldr x21,[sp,#112]
cbz x21,Lch_d
Lch_t1:
ldp x8,x9,[x0],#32
ldr x10,[x0,#-16]
extr x28,x9,x8,#31
ubfx x29,x10,#0,#28
extr x29,x29,x9,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,Lch_i4
mov x28,x16
Lch_w4:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne Lch_n4
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
Lch_n4:
mov x28,x17
cbnz x28,Lch_w4
Lch_i4:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
subs x21,x21,#1
b.ne Lch_t1
Lch_d:
ldp x4,x6,[sp,#96]
str x19,[x4]
str x20,[x6]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#128
Lch_r:
ret
.p2align 4
.globl _chain_hash_tag165_cmp_v65_asm
_chain_hash_tag165_cmp_v65_asm:
ldp x4,x5,[x0]
ldp x6,x7,[x1]
eor x8,x4,x6
eor x9,x5,x7
orr x8,x8,x9
cbnz x8,La19
ldp x4,x5,[x0,#16]
ldp x6,x7,[x1,#16]
ubfx x8,x4,#0,#36
ubfx x9,x6,#0,#36
cmp x8,x9
b.ne La19
extr x10,x5,x4,#36
lsr x11,x5,#36
extr x12,x7,x6,#36
lsr x13,x7,#36
stp x10,x11,[x2]
stp x12,x13,[x2,#16]
mov x0,#1
ret
La19:
mov x0,#0
ret
.p2align 4
.globl _v65_ch_zero64_ls64_asm
_v65_ch_zero64_ls64_asm:
cbz x1,La31
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x7,#0
mov x8,#0
mov x9,#0
and x16,x1,#7
lsr x1,x1,#3
cbz x1,La25
La42:
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
subs x1,x1,#1
b.ne La42
La25:
cbz x16,La31
La51:
st64b x2,[x0]
add x0,x0,#64
subs x16,x16,#1
b.ne La51
La31:
ret
.p2align 4
.globl _v69_ckpt_768b_copy_ls64_asm
_v69_ckpt_768b_copy_ls64_asm:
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
.globl _v69_comb_loc_load1152_unpack768_ls64_asm
_v69_comb_loc_load1152_unpack768_ls64_asm:
lsl x16,x2,#10
add x16,x16,x2,lsl #7
add x1,x1,x16
mov x14,#0
mov x15,#0
ldp x8,x9,[x1]
ldp x10,x11,[x1,#16]
ldp x12,x13,[x1,#32]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#48]
ldp x10,x11,[x1,#64]
ldp x12,x13,[x1,#80]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#96]
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#144]
ldp x10,x11,[x1,#160]
ldp x12,x13,[x1,#176]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#192]
ldp x10,x11,[x1,#208]
ldp x12,x13,[x1,#224]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#240]
ldp x10,x11,[x1,#256]
ldp x12,x13,[x1,#272]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#288]
ldp x10,x11,[x1,#304]
ldp x12,x13,[x1,#320]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#336]
ldp x10,x11,[x1,#352]
ldp x12,x13,[x1,#368]
st64b x8,[x0]
add x0,x0,#64
add x1,x1,#384
ldp x8,x9,[x1]
ldp x10,x11,[x1,#16]
ldp x12,x13,[x1,#32]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#48]
ldp x10,x11,[x1,#64]
ldp x12,x13,[x1,#80]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#96]
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#144]
ldp x10,x11,[x1,#160]
ldp x12,x13,[x1,#176]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#192]
ldp x10,x11,[x1,#208]
ldp x12,x13,[x1,#224]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#240]
ldp x10,x11,[x1,#256]
ldp x12,x13,[x1,#272]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#288]
ldp x10,x11,[x1,#304]
ldp x12,x13,[x1,#320]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#336]
ldp x10,x11,[x1,#352]
ldp x12,x13,[x1,#368]
st64b x8,[x0]
add x0,x0,#64
add x1,x1,#384
ldp x8,x9,[x1]
ldp x10,x11,[x1,#16]
ldp x12,x13,[x1,#32]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#48]
ldp x10,x11,[x1,#64]
ldp x12,x13,[x1,#80]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#96]
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#144]
ldp x10,x11,[x1,#160]
ldp x12,x13,[x1,#176]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#192]
ldp x10,x11,[x1,#208]
ldp x12,x13,[x1,#224]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#240]
ldp x10,x11,[x1,#256]
ldp x12,x13,[x1,#272]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#288]
ldp x10,x11,[x1,#304]
ldp x12,x13,[x1,#320]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#336]
ldp x10,x11,[x1,#352]
ldp x12,x13,[x1,#368]
st64b x8,[x0]
ret
.p2align 4
.globl _hash_p64_k18_asm
_hash_p64_k18_asm:
mov x2,#59
ld64b x8,[x1]
mov x4,x8
mov x17,#1
b La41
La53:
add x1,x1,#64
ld64b x8,[x1]
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x8
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
La41:
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x9
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x10
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x11
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x12
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x13
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x14
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x15
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
subs x17,x17,#1
b.ge La53
ldp x9,x10,[x1,#64]
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x9
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x3,x6,x2
adds x5,x5,x7
adc x3,x3,xzr
adds x5,x5,x10
adc x3,x3,xzr
mul x3,x3,x2
adds x4,x5,x3
csel x7,x2,xzr,hs
add x4,x4,x7
adds x5,x4,x2
csel x0,x5,x4,hs
ret
.p2align 4
.globl _tbld_cmq10_128r_fill_v77_ls64_asm
_tbld_cmq10_128r_fill_v77_ls64_asm:
cbz x1,Ltc_ret
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
and x16,x1,#1
stp x2,x16,[sp,#96]
mov x24,x0
lsr x25,x1,#1
mov x26,x4
mov x17,x2
mov x16,x3
ldp x19,x20,[x17,#64]
ldp x21,x22,[x16,#64]
ldp x23,x28,[x26,#48]
ldp x29,x30,[x26,#64]
ld64b x0,[x17]
ld64b x8,[x16]
cbz x25,Ltc_tchk
Ltc_u2:
st64b x0,[x24]
stp x19,x20,[x24,#64]
add x24,x24,#128
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x19,x19,x21
add x20,x20,x22
ldp x16,x17,[x26,#0]
subs x27,x0,x16
csel x0,x27,x0,hs
subs x27,x1,x17
csel x1,x27,x1,hs
ldp x16,x17,[x26,#16]
subs x27,x2,x16
csel x2,x27,x2,hs
subs x27,x3,x17
csel x3,x27,x3,hs
ldp x16,x17,[x26,#32]
subs x27,x4,x16
csel x4,x27,x4,hs
subs x27,x5,x17
csel x5,x27,x5,hs
subs x27,x6,x23
csel x6,x27,x6,hs
subs x27,x7,x28
csel x7,x27,x7,hs
subs x27,x19,x29
csel x19,x27,x19,hs
subs x27,x20,x30
csel x20,x27,x20,hs
st64b x0,[x24]
stp x19,x20,[x24,#64]
add x24,x24,#128
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x19,x19,x21
add x20,x20,x22
ldp x16,x17,[x26,#0]
subs x27,x0,x16
csel x0,x27,x0,hs
subs x27,x1,x17
csel x1,x27,x1,hs
ldp x16,x17,[x26,#16]
subs x27,x2,x16
csel x2,x27,x2,hs
subs x27,x3,x17
csel x3,x27,x3,hs
ldp x16,x17,[x26,#32]
subs x27,x4,x16
csel x4,x27,x4,hs
subs x27,x5,x17
csel x5,x27,x5,hs
subs x27,x6,x23
csel x6,x27,x6,hs
subs x27,x7,x28
csel x7,x27,x7,hs
subs x27,x19,x29
csel x19,x27,x19,hs
subs x27,x20,x30
csel x20,x27,x20,hs
subs x25,x25,#1
b.ne Ltc_u2
Ltc_tchk:
ldr x25,[sp,#104]
cbz x25,Ltc_done
st64b x0,[x24]
stp x19,x20,[x24,#64]
add x24,x24,#128
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x19,x19,x21
add x20,x20,x22
ldp x16,x17,[x26,#0]
subs x27,x0,x16
csel x0,x27,x0,hs
subs x27,x1,x17
csel x1,x27,x1,hs
ldp x16,x17,[x26,#16]
subs x27,x2,x16
csel x2,x27,x2,hs
subs x27,x3,x17
csel x3,x27,x3,hs
ldp x16,x17,[x26,#32]
subs x27,x4,x16
csel x4,x27,x4,hs
subs x27,x5,x17
csel x5,x27,x5,hs
subs x27,x6,x23
csel x6,x27,x6,hs
subs x27,x7,x28
csel x7,x27,x7,hs
subs x27,x19,x29
csel x19,x27,x19,hs
subs x27,x20,x30
csel x20,x27,x20,hs
Ltc_done:
ldr x17,[sp,#96]
st64b x0,[x17]
stp x19,x20,[x17,#64]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
Ltc_ret:
ret
.p2align 4
.globl _tbld_modp6_fill_v77_ls64_asm
_tbld_modp6_fill_v77_ls64_asm:
cbz x1,Lmp_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x25,x0
mov x26,x1
mov x27,x2
mov x28,x3
ldp x19,x20,[x4,#0]
ldp x21,x22,[x4,#16]
ldp x23,x24,[x4,#32]
ld64b x0,[x27]
mov x6,xzr
mov x7,xzr
ld64b x8,[x28]
subs x19,x19,x8
sbcs x20,x20,x9
sbcs x21,x21,x10
sbcs x22,x22,x11
sbcs x23,x23,x12
sbc x24,x24,x13
Lmp_lp:
st64b x0,[x25]
add x25,x25,#64
subs xzr,x0,x19
sbcs xzr,x1,x20
sbcs xzr,x2,x21
sbcs xzr,x3,x22
sbcs xzr,x4,x23
sbcs xzr,x5,x24
b.hs Lmp_sub
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
subs x26,x26,#1
b.ne Lmp_lp
b Lmp_done
Lmp_sub:
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbc x5,x5,x24
subs x26,x26,#1
b.ne Lmp_lp
Lmp_done:
st64b x0,[x27]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
Lmp_ret:
ret
.p2align 4
.globl _tbld_top49_fill_v77_ls64_asm
_tbld_top49_fill_v77_ls64_asm:
cbz x1,Lt49_ret
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x2,x3,[sp,#96]
mov x25,x0
mov x26,x1
mov x27,x4
mov x28,#1
lsl x28,x28,#52
ldp x19,x20,[x27,#0]
ldp x21,x22,[x27,#16]
ldp x23,x24,[x27,#32]
sub x24,x24,x28
mov x16,x2
mov x17,x3
ld64b x8,[x16]
ld64b x0,[x17]
mov x6,xzr
mov x7,xzr
Lt49_lp:
st64b x0,[x25]
add x25,x25,#64
subs xzr,x8,x19
sbcs xzr,x9,x20
sbcs xzr,x10,x21
sbcs xzr,x11,x22
sbcs xzr,x12,x23
sbcs xzr,x13,x24
b.hs Lt49_wrap
add x13,x13,x28
subs x26,x26,#1
b.ne Lt49_lp
b Lt49_done
Lt49_wrap:
subs x8,x8,x19
sbcs x9,x9,x20
sbcs x10,x10,x21
sbcs x11,x11,x22
sbcs x12,x12,x23
sbc x13,x13,x24
ldp x16,x17,[x27,#0]
adds x0,x0,x16
adcs x1,x1,x17
ldp x16,x17,[x27,#16]
adcs x2,x2,x16
adcs x3,x3,x17
ldp x16,x17,[x27,#32]
adcs x4,x4,x16
adc x5,x5,x17
subs x26,x26,#1
b.ne Lt49_lp
Lt49_done:
ldp x16,x17,[sp,#96]
st64b x8,[x16]
st64b x0,[x17]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
Lt49_ret:
ret
.p2align 4
.globl _tbld_tab3_fill_v77_ls64_asm
_tbld_tab3_fill_v77_ls64_asm:
cbz x1,Lt3_ret
sub sp,sp,#64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
mov x19,x0
ldr x20,[x2,#0]
mov x21,x3
mov x22,x4
mov x23,x5
mov x24,x2
lsr x25,x1,#3
and x26,x1,#7
cbz x25,Lt3_tchk
Lt3_u8:
add x20,x20,x21
lsr x16,x20,#30
eor x0,x20,x16
mul x0,x0,x22
lsr x16,x0,#27
eor x0,x0,x16
mul x0,x0,x23
lsr x16,x0,#31
eor x0,x0,x16
add x20,x20,x21
lsr x16,x20,#30
eor x1,x20,x16
mul x1,x1,x22
lsr x16,x1,#27
eor x1,x1,x16
mul x1,x1,x23
lsr x16,x1,#31
eor x1,x1,x16
add x20,x20,x21
lsr x16,x20,#30
eor x2,x20,x16
mul x2,x2,x22
lsr x16,x2,#27
eor x2,x2,x16
mul x2,x2,x23
lsr x16,x2,#31
eor x2,x2,x16
add x20,x20,x21
lsr x16,x20,#30
eor x3,x20,x16
mul x3,x3,x22
lsr x16,x3,#27
eor x3,x3,x16
mul x3,x3,x23
lsr x16,x3,#31
eor x3,x3,x16
add x20,x20,x21
lsr x16,x20,#30
eor x4,x20,x16
mul x4,x4,x22
lsr x16,x4,#27
eor x4,x4,x16
mul x4,x4,x23
lsr x16,x4,#31
eor x4,x4,x16
add x20,x20,x21
lsr x16,x20,#30
eor x5,x20,x16
mul x5,x5,x22
lsr x16,x5,#27
eor x5,x5,x16
mul x5,x5,x23
lsr x16,x5,#31
eor x5,x5,x16
add x20,x20,x21
lsr x16,x20,#30
eor x6,x20,x16
mul x6,x6,x22
lsr x16,x6,#27
eor x6,x6,x16
mul x6,x6,x23
lsr x16,x6,#31
eor x6,x6,x16
add x20,x20,x21
lsr x16,x20,#30
eor x7,x20,x16
mul x7,x7,x22
lsr x16,x7,#27
eor x7,x7,x16
mul x7,x7,x23
lsr x16,x7,#31
eor x7,x7,x16
st64b x0,[x19]
add x19,x19,#64
subs x25,x25,#1
b.ne Lt3_u8
Lt3_tchk:
cbz x26,Lt3_done
Lt3_t1:
add x20,x20,x21
lsr x16,x20,#30
eor x8,x20,x16
mul x8,x8,x22
lsr x16,x8,#27
eor x8,x8,x16
mul x8,x8,x23
lsr x16,x8,#31
eor x8,x8,x16
str x8,[x19],#8
subs x26,x26,#1
b.ne Lt3_t1
Lt3_done:
str x20,[x24,#0]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
add sp,sp,#64
Lt3_ret:
ret
.p2align 4
.globl _fp381_sub6_modp_asm
_fp381_sub6_modp_asm:
ldp x4,x5,[x1]
ldp x6,x7,[x1,#16]
ldp x8,x9,[x1,#32]
ldp x10,x11,[x2]
ldp x12,x13,[x2,#16]
ldp x14,x15,[x2,#32]
subs x4,x4,x10
sbcs x5,x5,x11
sbcs x6,x6,x12
sbcs x7,x7,x13
sbcs x8,x8,x14
sbcs x9,x9,x15
b.hs La5
ldp x10,x11,[x3]
ldp x12,x13,[x3,#16]
ldp x14,x15,[x3,#32]
adds x4,x4,x10
adcs x5,x5,x11
adcs x6,x6,x12
adcs x7,x7,x13
adcs x8,x8,x14
adc x9,x9,x15
La5:
stp x4,x5,[x0]
stp x6,x7,[x0,#16]
stp x8,x9,[x0,#32]
ret
.p2align 4
.globl _coalesce_req16_dedup_asm
_coalesce_req16_dedup_asm:
cbz x3,La20
ldp x4,x5,[x0],#16
stp x4,xzr,[x1],#16
stp xzr,x5,[x2],#16
mov x6,#0
mov x7,#1
subs x3,x3,#1
b.eq La28
La26:
ldp x8,x9,[x0],#16
cmp x8,x4
b.eq La22
mov x4,x8
mov x6,x7
add x7,x7,#1
stp x8,xzr,[x1],#16
La22:
stp x6,x9,[x2],#16
subs x3,x3,#1
b.ne La26
La28:
mov x0,x7
ret
La20:
mov x0,#0
ret
.p2align 4
.globl _part_comb_resp1152_v60_ls64_asm
_part_comb_resp1152_v60_ls64_asm:
cbz x3,La32
sub sp,sp,#48
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
mov x22,x3
La47:
ldr x23,[x20],#8
and x23,x23,#4095
ldr x24,[x21,x23,lsl #3]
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
str x24,[x21,x23,lsl #3]
subs x22,x22,#1
b.ne La47
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
La32:
ret
.p2align 4
.globl _ntt60_tw_gen_fused_step_asm
_ntt60_tw_gen_fused_step_asm:
cbz x1,La33
sub sp,sp,#48
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
lsr x22,x5,#1
neg x23,x22
movz x24,#0x8000,lsl #48
La49:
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
b.ne La49
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
La33:
ret
.p2align 4
.globl _fp381_mul_mont_v65_asm
_fp381_mul_mont_v65_asm:
sub sp,sp,#112
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x0,x4,[sp,#96]
mov x29,x1
mov x30,x3
ldp x19,x20,[x2]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
mov x0,#0
mov x1,#0
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x28,#6
La4:
ldr x25,[x29],#8
mul x7,x25,x19
mul x8,x25,x20
mul x9,x25,x21
mul x10,x25,x22
mul x11,x25,x23
mul x12,x25,x24
adds x0,x0,x7
adcs x1,x1,x8
adcs x2,x2,x9
adcs x3,x3,x10
adcs x4,x4,x11
adcs x5,x5,x12
adc x6,x6,xzr
umulh x7,x25,x19
umulh x8,x25,x20
umulh x9,x25,x21
umulh x10,x25,x22
umulh x11,x25,x23
umulh x12,x25,x24
adds x1,x1,x7
adcs x2,x2,x8
adcs x3,x3,x9
adcs x4,x4,x10
adcs x5,x5,x11
adc x6,x6,x12
ldr x26,[sp,#104]
mul x25,x0,x26
ldp x13,x14,[x30]
ldp x15,x16,[x30,#16]
ldp x17,x27,[x30,#32]
mul x7,x25,x13
mul x8,x25,x14
mul x9,x25,x15
mul x10,x25,x16
mul x11,x25,x17
mul x12,x25,x27
adds x7,x0,x7
adcs x0,x1,x8
adcs x1,x2,x9
adcs x2,x3,x10
adcs x3,x4,x11
adcs x4,x5,x12
adc x5,x6,xzr
umulh x7,x25,x13
umulh x8,x25,x14
umulh x9,x25,x15
umulh x10,x25,x16
umulh x11,x25,x17
umulh x12,x25,x27
adds x0,x0,x7
adcs x1,x1,x8
adcs x2,x2,x9
adcs x3,x3,x10
adcs x4,x4,x11
adcs x5,x5,x12
adc x6,xzr,xzr
subs x28,x28,#1
b.ne La4
subs x7,x0,x13
sbcs x8,x1,x14
sbcs x9,x2,x15
sbcs x10,x3,x16
sbcs x11,x4,x17
sbcs x12,x5,x27
csel x0,x7,x0,hs
csel x1,x8,x1,hs
csel x2,x9,x2,hs
csel x3,x10,x3,hs
csel x4,x11,x4,hs
csel x5,x12,x5,hs
ldr x16,[sp,#96]
stp x0,x1,[x16]
stp x2,x3,[x16,#16]
stp x4,x5,[x16,#32]
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
ret
.p2align 4
.globl _v65_leaf_exp_recode_asm
_v65_leaf_exp_recode_asm:
ldp x2,x3,[x1]
ldp x4,x5,[x1,#16]
ubfx x6,x2,#0,#39
lsr x7,x6,#38
movz x8,#0x80,lsl #32
sub x9,x8,x6
cmp x7,#0
csel x10,x9,x6,ne
stp x10,xzr,[x0]
str x7,[x0,#16]
extr x2,x3,x2,#39
extr x3,x4,x3,#39
extr x4,x5,x4,#39
lsr x5,x5,#39
adds x2,x2,x7
adcs x3,x3,xzr
adcs x4,x4,xzr
adc x5,x5,xzr
and x6,x3,#0xff
lsr x7,x6,#7
subs x8,xzr,x2
mov x11,#256
sbc x9,x11,x6
cmp x7,#0
csel x10,x8,x2,ne
csel x11,x9,x6,ne
stp x10,x11,[x0,#24]
str x7,[x0,#40]
extr x2,x4,x3,#8
extr x3,x5,x4,#8
lsr x4,x5,#8
adds x2,x2,x7
adcs x3,x3,xzr
adc x4,x4,xzr
and x6,x3,#0xff
lsr x7,x6,#7
subs x8,xzr,x2
mov x11,#256
sbc x9,x11,x6
cmp x7,#0
csel x10,x8,x2,ne
csel x11,x9,x6,ne
stp x10,x11,[x0,#48]
str x7,[x0,#64]
extr x2,x4,x3,#8
lsr x3,x4,#8
adds x2,x2,x7
adc x3,x3,xzr
stp x2,x3,[x0,#72]
str xzr,[x0,#88]
ret
.p2align 4
.globl _v65_hop_barrier_asm
_v65_hop_barrier_asm:
ldr x3,[x0]
add x3,x3,#1
cmp x3,x2
b.ne La0
str xzr,[x0]
ldr x4,[x1]
add x4,x4,#1
str x4,[x1]
mov x0,#1
ret
La0:
str x3,[x0]
mov x0,#0
ret
.p2align 4
.globl _fp381_fp12_conj_v78_ls64_asm
_fp381_fp12_conj_v78_ls64_asm:
mov x17,x0
ld64b x8,[x1]
add x16,x17,#128
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#192
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#384
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#448
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#640
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#704
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
ret
