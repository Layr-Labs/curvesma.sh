// V77-Leaf Track A Chain-Hash, 1-Pass Direct H(2) Scatter, 4x Radix16 & CMQ10 Table Builder (+ls64).
.text
.p2align 4
.globl _part_32b_h2_1pass_h1_v77_asm
_part_32b_h2_1pass_h1_v77_asm:
cbz x1,La39
lsr x6,x1,#3
cbz x6,La3
La54:
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#16,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#16,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#16,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#16,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne La54
La3:
and x6,x1,#7
cbz x6,La39
La27:
ldp x8,x9,[x0],#32
ldp x10,x11,[x0,#-16]
ubfx x4,x8,#16,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne La27
La39:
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
.globl _chain_hash_probe_insert_v65_tracka_asm
_chain_hash_probe_insert_v65_tracka_asm:
cbz x1,La38
sub sp,sp,#96
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
ldr x19,[x4]
ldr x20,[x6]
ldp x24,x25,[x7]
ldr x26,[x7,#16]
sub x23,x19,#1
add x23,x3,x23,lsl #4
lsr x21,x1,#2
cbz x21,La1
La57:
ld64b x8,[x0]
add x0,x0,#64
extr x28,x9,x8,#32
extr x29,x10,x9,#32
mul x30,x28,x25
madd x30,x29,x26,x30
lsr x30,x30,x24
lsr x27,x29,#13
ldr x16,[x2,x30,lsl #3]
cbnz x16,La10
stp xzr,x27,[x23],#16
str x19,[x2,x30,lsl #3]
add x19,x19,#1
La9:
extr x28,x13,x12,#32
extr x29,x14,x13,#32
mul x30,x28,x25
madd x30,x29,x26,x30
lsr x30,x30,x24
lsr x27,x29,#13
ldr x16,[x2,x30,lsl #3]
cbnz x16,La14
stp xzr,x27,[x23],#16
str x19,[x2,x30,lsl #3]
add x19,x19,#1
La12:
ld64b x8,[x0]
add x0,x0,#64
extr x28,x9,x8,#32
extr x29,x10,x9,#32
mul x30,x28,x25
madd x30,x29,x26,x30
lsr x30,x30,x24
lsr x27,x29,#13
ldr x16,[x2,x30,lsl #3]
cbnz x16,La8
stp xzr,x27,[x23],#16
str x19,[x2,x30,lsl #3]
add x19,x19,#1
La6:
extr x28,x13,x12,#32
extr x29,x14,x13,#32
mul x30,x28,x25
madd x30,x29,x26,x30
lsr x30,x30,x24
lsr x27,x29,#13
ldr x16,[x2,x30,lsl #3]
cbnz x16,La11
stp xzr,x27,[x23],#16
str x19,[x2,x30,lsl #3]
add x19,x19,#1
La17:
subs x21,x21,#1
b.ne La57
La1:
and x21,x1,#3
cbz x21,La23
La21:
ldp x8,x9,[x0],#32
ldr x10,[x0,#-16]
extr x28,x9,x8,#32
extr x29,x10,x9,#32
mul x30,x28,x25
madd x30,x29,x26,x30
lsr x30,x30,x24
lsr x27,x29,#13
ldr x16,[x2,x30,lsl #3]
cbnz x16,La7
stp xzr,x27,[x23],#16
str x19,[x2,x30,lsl #3]
add x19,x19,#1
La16:
subs x21,x21,#1
b.ne La21
b La23
La10:
mov x11,#0
b La29
La14:
mov x11,#1
b La29
La8:
mov x11,#2
b La29
La11:
mov x11,#3
b La29
La7:
mov x11,#4
b La29
La29:
mov x28,x16
La48:
sub x29,x16,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne La56
add x29,x5,x20,lsl #4
stp x16,x19,[x29]
add x20,x20,#1
La56:
mov x16,x17
cbnz x16,La48
stp x28,x27,[x23],#16
str x19,[x2,x30,lsl #3]
add x19,x19,#1
cbz x11,La9
cmp x11,#1
b.eq La12
cmp x11,#2
b.eq La6
cmp x11,#3
b.eq La17
b La16
La23:
str x19,[x4]
str x20,[x6]
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
La38:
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
.globl _tbld_cmq10_128r_fill_ls64_asm
_tbld_cmq10_128r_fill_ls64_asm:
cbz x1,La35
sub sp,sp,#112
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
str x2,[sp,#96]
mov x24,x0
mov x25,x1
mov x17,x2
mov x16,x3
mov x26,x4
ldp x19,x20,[x17,#64]
ldp x21,x22,[x16,#64]
ldp x23,x28,[x26,#128]
ldp x29,x30,[x26,#144]
ld64b x0,[x17]
ld64b x8,[x16]
La43:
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
ldp x16,x17,[x26]
sub x27,x0,x16
cmp x0,x17
csel x0,x27,x0,gt
ldp x16,x17,[x26,#16]
sub x27,x1,x16
cmp x1,x17
csel x1,x27,x1,gt
ldp x16,x17,[x26,#32]
sub x27,x2,x16
cmp x2,x17
csel x2,x27,x2,gt
ldp x16,x17,[x26,#48]
sub x27,x3,x16
cmp x3,x17
csel x3,x27,x3,gt
ldp x16,x17,[x26,#64]
sub x27,x4,x16
cmp x4,x17
csel x4,x27,x4,gt
ldp x16,x17,[x26,#80]
sub x27,x5,x16
cmp x5,x17
csel x5,x27,x5,gt
ldp x16,x17,[x26,#96]
sub x27,x6,x16
cmp x6,x17
csel x6,x27,x6,gt
ldp x16,x17,[x26,#112]
sub x27,x7,x16
cmp x7,x17
csel x7,x27,x7,gt
sub x27,x19,x23
cmp x19,x28
csel x19,x27,x19,gt
sub x27,x20,x29
cmp x20,x30
csel x20,x27,x20,gt
subs x25,x25,#1
b.ne La43
ldr x17,[sp,#96]
st64b x0,[x17]
stp x19,x20,[x17,#64]
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
La35:
ret
.p2align 4
.globl _tbld_modp6_fill_ls64_asm
_tbld_modp6_fill_ls64_asm:
cbz x1,La34
sub sp,sp,#96
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x25,x0
mov x26,x1
mov x27,x2
ldp x19,x20,[x4]
ldp x21,x22,[x4,#16]
ldp x23,x24,[x4,#32]
ld64b x8,[x3]
ld64b x0,[x27]
mov x6,xzr
mov x7,xzr
La40:
st64b x0,[x25]
add x25,x25,#64
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
subs x14,x0,x19
sbcs x15,x1,x20
sbcs x16,x2,x21
sbcs x17,x3,x22
sbcs x28,x4,x23
sbcs x29,x5,x24
csel x0,x14,x0,hs
csel x1,x15,x1,hs
csel x2,x16,x2,hs
csel x3,x17,x3,hs
csel x4,x28,x4,hs
csel x5,x29,x5,hs
subs x26,x26,#1
b.ne La40
st64b x0,[x27]
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
La34:
ret
.p2align 4
.globl _tbld_tab3_fill_ls64_asm
_tbld_tab3_fill_ls64_asm:
cbz x2,La36
mov x16,x0
mov x17,x1
mov x15,x2
mov x14,x3
La46:
ld64b x0,[x17]
eor x0,x0,x14
eor x1,x1,x14
eor x2,x2,x14
eor x3,x3,x14
eor x4,x4,x14
eor x5,x5,x14
eor x6,x6,x14
eor x7,x7,x14
st64b x0,[x16]
add x17,x17,#64
add x16,x16,#64
subs x15,x15,#1
b.ne La46
La36:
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
