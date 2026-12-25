// V68-CRT10-Armored Bijective 4-Wise Feistel-M127 LSH-to-Shard Hash, Track A 64b-Next Chain-Hash,
// 166b Key-Cmp + 84b/6b Unpacker, H(2) 2-Pass 8b+8b Hop0/Hop1 Partitioners, & Glue Kernels (+ls64).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _hash_lsh165_feistel_m127_v65_asm
_hash_lsh165_feistel_m127_v65_asm:
cbz x1,L_fm61_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x29,x0
mov x30,x1
ldp x19,x20,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
mov x28,#-1
lsr x27,x28,#5
lsr x28,x28,#3
lsr x17,x30,#2
cbz x17,L_fm61_tchk
and x30,x30,#3
L_fm61_u4:
ldp x0,x1,[x29,#0]
ldp x2,x3,[x29,#16]
extr x4,x2,x1,#62
ubfx x4,x4,#0,#39
ubfx x1,x1,#0,#62
mul x10,x4,x19
umulh x11,x4,x19
mul x12,x4,x20
umulh x13,x4,x20
adds x0,x0,x10
adcs x1,x1,x11
adc x13,x13,xzr
adds x1,x1,x12
adc x13,x13,xzr
adds x0,x0,x13,lsl #1
adc x1,x1,xzr
lsr x14,x1,#63
ubfx x1,x1,#0,#63
adds x5,x0,x14
adc x6,x1,xzr
and x16,x5,x27
extr x14,x6,x5,#59
and x14,x14,x27
lsr x15,x6,#54
mul x10,x14,x21
umulh x11,x14,x21
mul x12,x15,x22
umulh x13,x15,x22
adds x10,x10,x12
adc x11,x11,x13
extr x11,x11,x10,#61
and x10,x10,x28
add x14,x10,x11
add x14,x14,x16
and x10,x14,x28
add x14,x10,x14,lsr #61
mul x10,x23,x14
umulh x11,x23,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x24
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x25
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x26
and x10,x7,x28
add x7,x10,x7,lsr #61
add x10,x7,#1
add x7,x7,x10,lsr #61
and x7,x7,x28
add x4,x4,x7
ubfx x4,x4,#0,#39
orr x10,x4,x5,lsl #39
extr x11,x6,x5,#25
lsr x12,x6,#25
ubfx x14,x2,#37,#26
orr x12,x12,x14,lsl #38
extr x13,x3,x2,#63
stp x10,x11,[x29,#0]
stp x12,x13,[x29,#16]
ldp x0,x1,[x29,#32]
ldp x2,x3,[x29,#48]
extr x4,x2,x1,#62
ubfx x4,x4,#0,#39
ubfx x1,x1,#0,#62
mul x10,x4,x19
umulh x11,x4,x19
mul x12,x4,x20
umulh x13,x4,x20
adds x0,x0,x10
adcs x1,x1,x11
adc x13,x13,xzr
adds x1,x1,x12
adc x13,x13,xzr
adds x0,x0,x13,lsl #1
adc x1,x1,xzr
lsr x14,x1,#63
ubfx x1,x1,#0,#63
adds x5,x0,x14
adc x6,x1,xzr
and x16,x5,x27
extr x14,x6,x5,#59
and x14,x14,x27
lsr x15,x6,#54
mul x10,x14,x21
umulh x11,x14,x21
mul x12,x15,x22
umulh x13,x15,x22
adds x10,x10,x12
adc x11,x11,x13
extr x11,x11,x10,#61
and x10,x10,x28
add x14,x10,x11
add x14,x14,x16
and x10,x14,x28
add x14,x10,x14,lsr #61
mul x10,x23,x14
umulh x11,x23,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x24
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x25
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x26
and x10,x7,x28
add x7,x10,x7,lsr #61
add x10,x7,#1
add x7,x7,x10,lsr #61
and x7,x7,x28
add x4,x4,x7
ubfx x4,x4,#0,#39
orr x10,x4,x5,lsl #39
extr x11,x6,x5,#25
lsr x12,x6,#25
ubfx x14,x2,#37,#26
orr x12,x12,x14,lsl #38
extr x13,x3,x2,#63
stp x10,x11,[x29,#32]
stp x12,x13,[x29,#48]
ldp x0,x1,[x29,#64]
ldp x2,x3,[x29,#80]
extr x4,x2,x1,#62
ubfx x4,x4,#0,#39
ubfx x1,x1,#0,#62
mul x10,x4,x19
umulh x11,x4,x19
mul x12,x4,x20
umulh x13,x4,x20
adds x0,x0,x10
adcs x1,x1,x11
adc x13,x13,xzr
adds x1,x1,x12
adc x13,x13,xzr
adds x0,x0,x13,lsl #1
adc x1,x1,xzr
lsr x14,x1,#63
ubfx x1,x1,#0,#63
adds x5,x0,x14
adc x6,x1,xzr
and x16,x5,x27
extr x14,x6,x5,#59
and x14,x14,x27
lsr x15,x6,#54
mul x10,x14,x21
umulh x11,x14,x21
mul x12,x15,x22
umulh x13,x15,x22
adds x10,x10,x12
adc x11,x11,x13
extr x11,x11,x10,#61
and x10,x10,x28
add x14,x10,x11
add x14,x14,x16
and x10,x14,x28
add x14,x10,x14,lsr #61
mul x10,x23,x14
umulh x11,x23,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x24
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x25
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x26
and x10,x7,x28
add x7,x10,x7,lsr #61
add x10,x7,#1
add x7,x7,x10,lsr #61
and x7,x7,x28
add x4,x4,x7
ubfx x4,x4,#0,#39
orr x10,x4,x5,lsl #39
extr x11,x6,x5,#25
lsr x12,x6,#25
ubfx x14,x2,#37,#26
orr x12,x12,x14,lsl #38
extr x13,x3,x2,#63
stp x10,x11,[x29,#64]
stp x12,x13,[x29,#80]
ldp x0,x1,[x29,#96]
ldp x2,x3,[x29,#112]
extr x4,x2,x1,#62
ubfx x4,x4,#0,#39
ubfx x1,x1,#0,#62
mul x10,x4,x19
umulh x11,x4,x19
mul x12,x4,x20
umulh x13,x4,x20
adds x0,x0,x10
adcs x1,x1,x11
adc x13,x13,xzr
adds x1,x1,x12
adc x13,x13,xzr
adds x0,x0,x13,lsl #1
adc x1,x1,xzr
lsr x14,x1,#63
ubfx x1,x1,#0,#63
adds x5,x0,x14
adc x6,x1,xzr
and x16,x5,x27
extr x14,x6,x5,#59
and x14,x14,x27
lsr x15,x6,#54
mul x10,x14,x21
umulh x11,x14,x21
mul x12,x15,x22
umulh x13,x15,x22
adds x10,x10,x12
adc x11,x11,x13
extr x11,x11,x10,#61
and x10,x10,x28
add x14,x10,x11
add x14,x14,x16
and x10,x14,x28
add x14,x10,x14,lsr #61
mul x10,x23,x14
umulh x11,x23,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x24
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x25
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x26
and x10,x7,x28
add x7,x10,x7,lsr #61
add x10,x7,#1
add x7,x7,x10,lsr #61
and x7,x7,x28
add x4,x4,x7
ubfx x4,x4,#0,#39
orr x10,x4,x5,lsl #39
extr x11,x6,x5,#25
lsr x12,x6,#25
ubfx x14,x2,#37,#26
orr x12,x12,x14,lsl #38
extr x13,x3,x2,#63
stp x10,x11,[x29,#96]
stp x12,x13,[x29,#112]
add x29,x29,#128
subs x17,x17,#1
b.ne L_fm61_u4
L_fm61_tchk:
cbz x30,L_fm61_dn
L_fm61_tl:
ldp x0,x1,[x29,#0]
ldp x2,x3,[x29,#16]
extr x4,x2,x1,#62
ubfx x4,x4,#0,#39
ubfx x1,x1,#0,#62
mul x10,x4,x19
umulh x11,x4,x19
mul x12,x4,x20
umulh x13,x4,x20
adds x0,x0,x10
adcs x1,x1,x11
adc x13,x13,xzr
adds x1,x1,x12
adc x13,x13,xzr
adds x0,x0,x13,lsl #1
adc x1,x1,xzr
lsr x14,x1,#63
ubfx x1,x1,#0,#63
adds x5,x0,x14
adc x6,x1,xzr
and x16,x5,x27
extr x14,x6,x5,#59
and x14,x14,x27
lsr x15,x6,#54
mul x10,x14,x21
umulh x11,x14,x21
mul x12,x15,x22
umulh x13,x15,x22
adds x10,x10,x12
adc x11,x11,x13
extr x11,x11,x10,#61
and x10,x10,x28
add x14,x10,x11
add x14,x14,x16
and x10,x14,x28
add x14,x10,x14,lsr #61
mul x10,x23,x14
umulh x11,x23,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x24
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x25
mul x10,x7,x14
umulh x11,x7,x14
extr x11,x11,x10,#61
and x10,x10,x28
add x7,x10,x11
add x7,x7,x26
and x10,x7,x28
add x7,x10,x7,lsr #61
add x10,x7,#1
add x7,x7,x10,lsr #61
and x7,x7,x28
add x4,x4,x7
ubfx x4,x4,#0,#39
orr x10,x4,x5,lsl #39
extr x11,x6,x5,#25
lsr x12,x6,#25
ubfx x14,x2,#37,#26
orr x12,x12,x14,lsl #38
extr x13,x3,x2,#63
stp x10,x11,[x29,#0]
stp x12,x13,[x29,#16]
add x29,x29,#32
subs x30,x30,#1
b.ne L_fm61_tl
L_fm61_dn:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L_fm61_ret:
ret
.p2align 4
.globl _chain_hash_probe_insert_v65_tracka_asm
_chain_hash_probe_insert_v65_tracka_asm:
cbz x1,L_chta_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
ldr x19,[x4,#0]
ldr x20,[x6,#0]
ldp x24,x25,[x7,#0]
ldp x26,x27,[x7,#16]
sub x23,x19,#1
add x23,x3,x23,lsl #4
L_chta_rec:
ldp x8,x9,[x0],#32
ldr x10,[x0,#-16]
extr x28,x9,x8,#39
extr x29,x10,x9,#39
ubfx x29,x29,#0,#63
ubfx x30,x8,#32,#7
mul x11,x28,x25
madd x11,x29,x26,x11
madd x11,x30,x27,x11
lsr x11,x11,#7
and x11,x11,x24
ubfx x12,x29,#15,#48
ldr x13,[x2,x11,lsl #3]
cbnz x13,L_chta_walk_init
stp xzr,x12,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
subs x1,x1,#1
b.ne L_chta_rec
b L_chta_done
L_chta_walk_init:
mov x14,x13
L_chta_walk:
sub x15,x13,#1
add x15,x3,x15,lsl #4
ldp x16,x17,[x15,#0]
cmp x17,x12
b.ne L_chta_next
add x22,x5,x20,lsl #4
stp x13,x19,[x22,#0]
add x20,x20,#1
L_chta_next:
mov x13,x16
cbnz x13,L_chta_walk
stp x14,x12,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
subs x1,x1,#1
b.ne L_chta_rec
L_chta_done:
str x19,[x4,#0]
str x20,[x6,#0]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L_chta_ret:
ret
.p2align 4
.globl _chain_hash_tag165_cmp_v65_asm
_chain_hash_tag165_cmp_v65_asm:
ldp x4,x5,[x0,#0]
ldp x6,x7,[x1,#0]
eor x8,x4,x6
eor x9,x5,x7
orr x8,x8,x9
cbnz x8,L_t165_no
ldp x4,x5,[x0,#16]
ldp x6,x7,[x1,#16]
ubfx x8,x4,#0,#38
ubfx x9,x6,#0,#38
cmp x8,x9
b.ne L_t165_no
extr x10,x5,x4,#38
lsr x11,x5,#38
extr x12,x7,x6,#38
lsr x13,x7,#38
stp x10,x11,[x2,#0]
stp x12,x13,[x2,#16]
mov x0,#1
ret
L_t165_no:
mov x0,#0
ret
.p2align 4
.globl _part_32b_h2_2pass_p0_v65_asm
_part_32b_h2_2pass_p0_v65_asm:
cbz x1,L__part_32b_h2_2pass_p0_v65_asm_ret
mov x5,x0
lsr x6,x1,#3
cbz x6,L__part_32b_h2_2pass_p0_v65_asm_htail_chk
L__part_32b_h2_2pass_p0_v65_asm_h8:
ldrb w7,[x5,#0]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#32]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#64]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#96]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#128]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#160]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#192]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#224]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
add x5,x5,#256
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p0_v65_asm_h8
L__part_32b_h2_2pass_p0_v65_asm_htail_chk:
and x6,x1,#7
cbz x6,L__part_32b_h2_2pass_p0_v65_asm_s8_chk
L__part_32b_h2_2pass_p0_v65_asm_htail:
ldr x7,[x5],#32
and x7,x7,#0xff
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p0_v65_asm_htail
L__part_32b_h2_2pass_p0_v65_asm_s8_chk:
lsr x6,x1,#3
cbz x6,L__part_32b_h2_2pass_p0_v65_asm_stail_chk
L__part_32b_h2_2pass_p0_v65_asm_s8:
ldp x7,x8,[x0,#0]
ldp x9,x10,[x0,#16]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#32]
ldp x9,x10,[x0,#48]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#64]
ldp x9,x10,[x0,#80]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#96]
ldp x9,x10,[x0,#112]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#128]
ldp x9,x10,[x0,#144]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#160]
ldp x9,x10,[x0,#176]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#192]
ldp x9,x10,[x0,#208]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#224]
ldp x9,x10,[x0,#240]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
add x0,x0,#256
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p0_v65_asm_s8
L__part_32b_h2_2pass_p0_v65_asm_stail_chk:
and x6,x1,#7
cbz x6,L__part_32b_h2_2pass_p0_v65_asm_ret
L__part_32b_h2_2pass_p0_v65_asm_stail:
ldp x7,x8,[x0],#32
ldp x9,x10,[x0,#-16]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p0_v65_asm_stail
L__part_32b_h2_2pass_p0_v65_asm_ret:
ret
.p2align 4
.globl _part_32b_h2_2pass_p1_v65_asm
_part_32b_h2_2pass_p1_v65_asm:
cbz x1,L__part_32b_h2_2pass_p1_v65_asm_ret
mov x5,x0
lsr x6,x1,#3
cbz x6,L__part_32b_h2_2pass_p1_v65_asm_htail_chk
L__part_32b_h2_2pass_p1_v65_asm_h8:
ldrb w7,[x5,#1]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#33]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#65]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#97]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#129]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#161]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#193]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#225]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
add x5,x5,#256
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p1_v65_asm_h8
L__part_32b_h2_2pass_p1_v65_asm_htail_chk:
and x6,x1,#7
cbz x6,L__part_32b_h2_2pass_p1_v65_asm_s8_chk
L__part_32b_h2_2pass_p1_v65_asm_htail:
ldr x7,[x5],#32
ubfx x7,x7,#8,#8
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p1_v65_asm_htail
L__part_32b_h2_2pass_p1_v65_asm_s8_chk:
lsr x6,x1,#3
cbz x6,L__part_32b_h2_2pass_p1_v65_asm_stail_chk
L__part_32b_h2_2pass_p1_v65_asm_s8:
ldp x7,x8,[x0,#0]
ldp x9,x10,[x0,#16]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#32]
ldp x9,x10,[x0,#48]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#64]
ldp x9,x10,[x0,#80]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#96]
ldp x9,x10,[x0,#112]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#128]
ldp x9,x10,[x0,#144]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#160]
ldp x9,x10,[x0,#176]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#192]
ldp x9,x10,[x0,#208]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#224]
ldp x9,x10,[x0,#240]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
add x0,x0,#256
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p1_v65_asm_s8
L__part_32b_h2_2pass_p1_v65_asm_stail_chk:
and x6,x1,#7
cbz x6,L__part_32b_h2_2pass_p1_v65_asm_ret
L__part_32b_h2_2pass_p1_v65_asm_stail:
ldp x7,x8,[x0],#32
ldp x9,x10,[x0,#-16]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p1_v65_asm_stail
L__part_32b_h2_2pass_p1_v65_asm_ret:
ret
.p2align 4
.globl _part_32b_h2_2pass_p2_v65_asm
_part_32b_h2_2pass_p2_v65_asm:
cbz x1,L__part_32b_h2_2pass_p2_v65_asm_ret
mov x5,x0
lsr x6,x1,#3
cbz x6,L__part_32b_h2_2pass_p2_v65_asm_htail_chk
L__part_32b_h2_2pass_p2_v65_asm_h8:
ldrb w7,[x5,#2]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#34]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#66]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#98]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#130]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#162]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#194]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#226]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
add x5,x5,#256
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p2_v65_asm_h8
L__part_32b_h2_2pass_p2_v65_asm_htail_chk:
and x6,x1,#7
cbz x6,L__part_32b_h2_2pass_p2_v65_asm_s8_chk
L__part_32b_h2_2pass_p2_v65_asm_htail:
ldr x7,[x5],#32
ubfx x7,x7,#16,#8
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p2_v65_asm_htail
L__part_32b_h2_2pass_p2_v65_asm_s8_chk:
lsr x6,x1,#3
cbz x6,L__part_32b_h2_2pass_p2_v65_asm_stail_chk
L__part_32b_h2_2pass_p2_v65_asm_s8:
ldp x7,x8,[x0,#0]
ldp x9,x10,[x0,#16]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#32]
ldp x9,x10,[x0,#48]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#64]
ldp x9,x10,[x0,#80]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#96]
ldp x9,x10,[x0,#112]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#128]
ldp x9,x10,[x0,#144]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#160]
ldp x9,x10,[x0,#176]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#192]
ldp x9,x10,[x0,#208]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#224]
ldp x9,x10,[x0,#240]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
add x0,x0,#256
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p2_v65_asm_s8
L__part_32b_h2_2pass_p2_v65_asm_stail_chk:
and x6,x1,#7
cbz x6,L__part_32b_h2_2pass_p2_v65_asm_ret
L__part_32b_h2_2pass_p2_v65_asm_stail:
ldp x7,x8,[x0],#32
ldp x9,x10,[x0,#-16]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p2_v65_asm_stail
L__part_32b_h2_2pass_p2_v65_asm_ret:
ret
.p2align 4
.globl _part_32b_h2_2pass_p3_v65_asm
_part_32b_h2_2pass_p3_v65_asm:
cbz x1,L__part_32b_h2_2pass_p3_v65_asm_ret
mov x5,x0
lsr x6,x1,#3
cbz x6,L__part_32b_h2_2pass_p3_v65_asm_htail_chk
L__part_32b_h2_2pass_p3_v65_asm_h8:
ldrb w7,[x5,#3]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#35]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#67]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#99]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#131]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#163]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#195]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#227]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
add x5,x5,#256
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p3_v65_asm_h8
L__part_32b_h2_2pass_p3_v65_asm_htail_chk:
and x6,x1,#7
cbz x6,L__part_32b_h2_2pass_p3_v65_asm_s8_chk
L__part_32b_h2_2pass_p3_v65_asm_htail:
ldr x7,[x5],#32
ubfx x7,x7,#24,#8
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p3_v65_asm_htail
L__part_32b_h2_2pass_p3_v65_asm_s8_chk:
lsr x6,x1,#3
cbz x6,L__part_32b_h2_2pass_p3_v65_asm_stail_chk
L__part_32b_h2_2pass_p3_v65_asm_s8:
ldp x7,x8,[x0,#0]
ldp x9,x10,[x0,#16]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#32]
ldp x9,x10,[x0,#48]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#64]
ldp x9,x10,[x0,#80]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#96]
ldp x9,x10,[x0,#112]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#128]
ldp x9,x10,[x0,#144]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#160]
ldp x9,x10,[x0,#176]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#192]
ldp x9,x10,[x0,#208]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
ldp x7,x8,[x0,#224]
ldp x9,x10,[x0,#240]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
add x0,x0,#256
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p3_v65_asm_s8
L__part_32b_h2_2pass_p3_v65_asm_stail_chk:
and x6,x1,#7
cbz x6,L__part_32b_h2_2pass_p3_v65_asm_ret
L__part_32b_h2_2pass_p3_v65_asm_stail:
ldp x7,x8,[x0],#32
ldp x9,x10,[x0,#-16]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L__part_32b_h2_2pass_p3_v65_asm_stail
L__part_32b_h2_2pass_p3_v65_asm_ret:
ret
.p2align 4
.globl _part_comb_req16_h2_p0_v65_asm
_part_comb_req16_h2_p0_v65_asm:
cbz x1,L__part_comb_req16_h2_p0_v65_asm_ret
mov x5,x0
mov x6,x1
L__part_comb_req16_h2_p0_v65_asm_h:
ldr x7,[x5],#16
and x7,x7,#0xff
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L__part_comb_req16_h2_p0_v65_asm_h
mov x6,x1
L__part_comb_req16_h2_p0_v65_asm_s:
ldp x7,x8,[x0],#16
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#16
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L__part_comb_req16_h2_p0_v65_asm_s
L__part_comb_req16_h2_p0_v65_asm_ret:
ret
.p2align 4
.globl _part_comb_req16_h2_p1_v65_asm
_part_comb_req16_h2_p1_v65_asm:
cbz x1,L__part_comb_req16_h2_p1_v65_asm_ret
mov x5,x0
mov x6,x1
L__part_comb_req16_h2_p1_v65_asm_h:
ldr x7,[x5],#16
ubfx x7,x7,#8,#8
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L__part_comb_req16_h2_p1_v65_asm_h
mov x6,x1
L__part_comb_req16_h2_p1_v65_asm_s:
ldp x7,x8,[x0],#16
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#16
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L__part_comb_req16_h2_p1_v65_asm_s
L__part_comb_req16_h2_p1_v65_asm_ret:
ret
.p2align 4
.globl _v65_kcm_glue_ls64_asm
_v65_kcm_glue_ls64_asm:
mov x16,#9
L_v65_kcm_lp:
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
subs x16,x16,#1
b.ne L_v65_kcm_lp
ret
.p2align 4
.globl _v65_comb_loc_load1152_ls64_asm
_v65_comb_loc_load1152_ls64_asm:
lsl x16,x2,#10
add x16,x16,x2,lsl #7
add x1,x1,x16
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
ret
.p2align 4
.globl _v65_ch_zero64_ls64_asm
_v65_ch_zero64_ls64_asm:
cbz x1,L_v65_z64_ret
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x7,#0
mov x8,#0
mov x9,#0
and x16,x1,#3
lsr x1,x1,#2
cbz x1,L_v65_z64_tchk
L_v65_z64_u4:
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
subs x1,x1,#1
b.ne L_v65_z64_u4
L_v65_z64_tchk:
cbz x16,L_v65_z64_ret
L_v65_z64_t1:
st64b x2,[x0]
add x0,x0,#64
subs x16,x16,#1
b.ne L_v65_z64_t1
L_v65_z64_ret:
ret
