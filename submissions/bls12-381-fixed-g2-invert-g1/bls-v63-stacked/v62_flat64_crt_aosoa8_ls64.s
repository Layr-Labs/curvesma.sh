// V62 Ultra-Tight Flat-64 AoSoA8 CRT14-TRIPLE47-P191-48b (ubfx zero-bias + pre-baked fq + grp8 carry + trimmed Knuth-5).
.text
.p2align 4
.globl _explicit_crt14_p191_v62_aosoa8_triple47_ls64_asm
_explicit_crt14_p191_v62_aosoa8_triple47_ls64_asm:
sub sp,sp,#96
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
ldp x23,x24,[x21,#0]
ldr x15,[x28,#0]
and x14,x15,#0x7fffffffffff
ubfx x22,x15,#47,#16
add x16,x23,x14,lsl #6
ld64b x0,[x16]
mov x26,x6
ldr x15,[x28,#64]
and x14,x15,#0x7fffffffffff
ubfx x17,x15,#47,#16
orr x22,x22,x17,lsl #16
add x16,x24,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldp x23,x24,[x21,#16]
ldr x15,[x28,#128]
and x14,x15,#0x7fffffffffff
ubfx x17,x15,#47,#16
orr x22,x22,x17,lsl #32
add x16,x23,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
add x16,x24,x22,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldp x23,x24,[x21,#32]
ldr x15,[x28,#192]
and x14,x15,#0x7fffffffffff
ubfx x22,x15,#47,#16
add x16,x23,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldr x15,[x28,#256]
and x14,x15,#0x7fffffffffff
ubfx x17,x15,#47,#16
orr x22,x22,x17,lsl #16
add x16,x24,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldp x23,x24,[x21,#48]
ldr x15,[x28,#320]
and x14,x15,#0x7fffffffffff
ubfx x17,x15,#47,#16
orr x22,x22,x17,lsl #32
add x16,x23,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
add x16,x24,x22,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
add x7,x7,x5,lsr #60
and x5,x5,#0x0fffffffffffffff
ldp x23,x24,[x21,#64]
ldr x15,[x28,#384]
and x14,x15,#0x7fffffffffff
ubfx x22,x15,#47,#16
add x16,x23,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldr x15,[x28,#448]
and x14,x15,#0x7fffffffffff
ubfx x17,x15,#47,#16
orr x22,x22,x17,lsl #16
add x16,x24,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldp x23,x24,[x21,#80]
ldr x15,[x28,#512]
and x14,x15,#0x7fffffffffff
ubfx x17,x15,#47,#16
orr x22,x22,x17,lsl #32
add x16,x23,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
add x16,x24,x22,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldp x23,x24,[x21,#96]
ldr x15,[x28,#576]
and x14,x15,#0x7fffffffffff
ubfx x22,x15,#47,#16
add x16,x23,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldr x15,[x28,#640]
and x14,x15,#0x7fffffffffff
ubfx x17,x15,#47,#16
orr x22,x22,x17,lsl #16
add x16,x24,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldp x23,x24,[x21,#112]
ldr x15,[x28,#704]
and x14,x15,#0x7fffffffffff
ubfx x17,x15,#47,#16
orr x22,x22,x17,lsl #32
add x16,x23,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
add x16,x24,x22,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
add x7,x7,x5,lsr #60
and x5,x5,#0x0fffffffffffffff
ldp x23,x24,[x21,#128]
ldr x15,[x28,#768]
and x14,x15,#0x7fffffffffff
ubfx x22,x15,#47,#16
add x16,x23,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldr x15,[x28,#832]
and x14,x15,#0x7fffffffffff
ubfx x17,x15,#47,#16
orr x22,x22,x17,lsl #16
add x16,x24,x14,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
ldr x23,[x21,#144]
add x16,x23,x22,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x26,x26,x14
asr x26,x26,#56
add x16,x19,x26,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x14,x7,x5,lsr #60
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
ldp x17,x25,[x29,#0]
and x16,x0,#0xffffffffffff
add x16,x17,x16,lsl #6
ld64b x8,[x16]
mov x22,x8
mov x23,x9
mov x24,x10
mov x26,xzr
extr x16,x1,x0,#48
and x16,x16,#0xffffffffffff
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
ldp x17,x25,[x29,#16]
extr x16,x2,x1,#32
and x16,x16,#0xffffffffffff
add x16,x17,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
lsr x16,x2,#16
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
ldp x17,x25,[x29,#32]
and x16,x3,#0xffffffffffff
add x16,x17,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
extr x16,x4,x3,#48
and x16,x16,#0xffffffffffff
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
ldp x17,x25,[x29,#48]
extr x16,x5,x4,#32
and x16,x16,#0xffffffffffff
add x16,x17,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
lsr x16,x5,#16
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
mov x13,#19
extr x14,x26,x24,#63
and x24,x24,#0x7fffffffffffffff
mul x14,x14,x13
adds x22,x22,x14
adcs x23,x23,xzr
adc x24,x24,xzr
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
cmp x10,#0
csel x0,x8,x0,lt
csel x1,x9,x1,lt
csel x2,x10,x2,lt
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
add sp,sp,#96
ret

.p2align 4
.globl _ntt60_v61_inv12_gt_aosoa8_ls64_asm
_ntt60_v61_inv12_gt_aosoa8_ls64_asm:
cbz x1,L__ntt60_v61_inv12_gt_aosoa8_ls64_asm_ret
mov x9,sp
sub x10,x9,#1024
and sp,x10,#-64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
str x9,[sp,#96]
mov x20,x0
mov x27,x1
mov x29,x2
mov x30,x3
ldp x28,x19,[x29,#0]
ldp x21,x22,[x29,#16]
ldp x23,x24,[x29,#32]
ldp x25,x26,[x29,#48]
L__ntt60_v61_inv12_gt_aosoa8_ls64_asm_lp:
ld64b x0,[x20]
add x16,x20,#384
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,sp,#128
st64b x0,[x16]
add x16,sp,#320
st64b x8,[x16]
add x16,x20,#192
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
add x16,sp,#704
st64b x8,[x16]
add x16,sp,#128
ld64b x8,[x16]
add x8,x8,x0
sub x0,x8,x0,lsl #1
add x9,x9,x1
sub x1,x9,x1,lsl #1
add x10,x10,x2
sub x2,x10,x2,lsl #1
add x11,x11,x3
sub x3,x11,x3,lsl #1
add x12,x12,x4
sub x4,x12,x4,lsl #1
add x13,x13,x5
sub x5,x13,x5,lsl #1
add x14,x14,x6
sub x6,x14,x6,lsl #1
add x15,x15,x7
sub x7,x15,x7,lsl #1
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
smulh x16,x2,x19
msub x2,x16,x28,x2
smulh x16,x3,x19
msub x3,x16,x28,x3
smulh x16,x4,x19
msub x4,x16,x28,x4
smulh x16,x5,x19
msub x5,x16,x28,x5
smulh x16,x6,x19
msub x6,x16,x28,x6
smulh x16,x7,x19
msub x7,x16,x28,x7
add x16,sp,#128
st64b x8,[x16]
add x16,sp,#512
st64b x0,[x16]
add x16,sp,#320
ld64b x0,[x16]
add x16,sp,#704
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,sp,#320
st64b x0,[x16]
add x16,sp,#704
st64b x8,[x16]
add x16,x20,#256
ld64b x0,[x16]
add x16,x20,#640
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,sp,#192
st64b x0,[x16]
add x16,sp,#384
st64b x8,[x16]
add x16,x20,#448
ld64b x0,[x16]
add x16,x20,#64
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
add x16,sp,#768
st64b x8,[x16]
add x16,sp,#192
ld64b x8,[x16]
add x8,x8,x0
sub x0,x8,x0,lsl #1
add x9,x9,x1
sub x1,x9,x1,lsl #1
add x10,x10,x2
sub x2,x10,x2,lsl #1
add x11,x11,x3
sub x3,x11,x3,lsl #1
add x12,x12,x4
sub x4,x12,x4,lsl #1
add x13,x13,x5
sub x5,x13,x5,lsl #1
add x14,x14,x6
sub x6,x14,x6,lsl #1
add x15,x15,x7
sub x7,x15,x7,lsl #1
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
smulh x16,x2,x19
msub x2,x16,x28,x2
smulh x16,x3,x19
msub x3,x16,x28,x3
smulh x16,x4,x19
msub x4,x16,x28,x4
smulh x16,x5,x19
msub x5,x16,x28,x5
smulh x16,x6,x19
msub x6,x16,x28,x6
smulh x16,x7,x19
msub x7,x16,x28,x7
add x16,sp,#192
st64b x8,[x16]
add x16,sp,#576
st64b x0,[x16]
add x16,sp,#384
ld64b x0,[x16]
add x16,sp,#768
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,sp,#384
st64b x0,[x16]
add x16,sp,#768
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#128
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,sp,#256
st64b x0,[x16]
add x16,sp,#448
st64b x8,[x16]
add x16,x20,#704
ld64b x0,[x16]
add x16,x20,#320
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x22
mul x17,x8,x21
msub x8,x16,x28,x17
smulh x16,x9,x22
mul x17,x9,x21
msub x9,x16,x28,x17
smulh x16,x10,x22
mul x17,x10,x21
msub x10,x16,x28,x17
smulh x16,x11,x22
mul x17,x11,x21
msub x11,x16,x28,x17
smulh x16,x12,x22
mul x17,x12,x21
msub x12,x16,x28,x17
smulh x16,x13,x22
mul x17,x13,x21
msub x13,x16,x28,x17
smulh x16,x14,x22
mul x17,x14,x21
msub x14,x16,x28,x17
smulh x16,x15,x22
mul x17,x15,x21
msub x15,x16,x28,x17
add x16,sp,#832
st64b x8,[x16]
add x16,sp,#256
ld64b x8,[x16]
add x8,x8,x0
sub x0,x8,x0,lsl #1
add x9,x9,x1
sub x1,x9,x1,lsl #1
add x10,x10,x2
sub x2,x10,x2,lsl #1
add x11,x11,x3
sub x3,x11,x3,lsl #1
add x12,x12,x4
sub x4,x12,x4,lsl #1
add x13,x13,x5
sub x5,x13,x5,lsl #1
add x14,x14,x6
sub x6,x14,x6,lsl #1
add x15,x15,x7
sub x7,x15,x7,lsl #1
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
smulh x16,x2,x19
msub x2,x16,x28,x2
smulh x16,x3,x19
msub x3,x16,x28,x3
smulh x16,x4,x19
msub x4,x16,x28,x4
smulh x16,x5,x19
msub x5,x16,x28,x5
smulh x16,x6,x19
msub x6,x16,x28,x6
smulh x16,x7,x19
msub x7,x16,x28,x7
add x16,sp,#256
st64b x8,[x16]
add x16,sp,#640
st64b x0,[x16]
add x16,sp,#448
ld64b x0,[x16]
add x16,sp,#832
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,sp,#448
st64b x0,[x16]
add x16,sp,#832
st64b x8,[x16]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#256
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
add x16,sp,#256
st64b x8,[x16]
add x16,sp,#128
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
st64b x8,[x30]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#128
ld64b x8,[x16]
add x0,x0,x8
sub x0,x0,x28
add x1,x1,x9
sub x1,x1,x28
add x2,x2,x10
sub x2,x2,x28
add x3,x3,x11
sub x3,x3,x28
add x4,x4,x12
sub x4,x4,x28
add x5,x5,x13
sub x5,x5,x28
add x6,x6,x14
sub x6,x6,x28
add x7,x7,x15
sub x7,x7,x28
add x16,sp,#256
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,x30,#3584
st64b x0,[x16]
add x16,x30,#1,lsl #12
add x16,x16,#3072
st64b x8,[x16]
add x16,sp,#384
ld64b x0,[x16]
add x16,sp,#448
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
add x16,sp,#448
st64b x8,[x16]
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
smulh x16,x2,x19
msub x2,x16,x28,x2
smulh x16,x3,x19
msub x3,x16,x28,x3
smulh x16,x4,x19
msub x4,x16,x28,x4
smulh x16,x5,x19
msub x5,x16,x28,x5
smulh x16,x6,x19
msub x6,x16,x28,x6
smulh x16,x7,x19
msub x7,x16,x28,x7
add x16,sp,#320
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
add x16,x30,#1,lsl #12
add x16,x16,#3968
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#320
ld64b x8,[x16]
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
add x0,x0,x8
sub x0,x0,x28
add x1,x1,x9
sub x1,x1,x28
add x2,x2,x10
sub x2,x2,x28
add x3,x3,x11
sub x3,x3,x28
add x4,x4,x12
sub x4,x4,x28
add x5,x5,x13
sub x5,x5,x28
add x6,x6,x14
sub x6,x6,x28
add x7,x7,x15
sub x7,x7,x28
add x16,sp,#448
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,x30,#896
st64b x0,[x16]
add x16,x30,#1,lsl #12
add x16,x16,#384
st64b x8,[x16]
add x16,sp,#576
ld64b x0,[x16]
add x16,sp,#640
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
add x16,sp,#640
st64b x8,[x16]
add x16,sp,#512
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
add x16,x30,#1,lsl #12
add x16,x16,#1280
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#512
ld64b x8,[x16]
add x0,x0,x8
sub x0,x0,x28
add x1,x1,x9
sub x1,x1,x28
add x2,x2,x10
sub x2,x2,x28
add x3,x3,x11
sub x3,x3,x28
add x4,x4,x12
sub x4,x4,x28
add x5,x5,x13
sub x5,x5,x28
add x6,x6,x14
sub x6,x6,x28
add x7,x7,x15
sub x7,x7,x28
add x16,sp,#640
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,x30,#2,lsl #12
add x16,x16,#768
st64b x0,[x16]
add x16,x30,#1792
st64b x8,[x16]
add x16,sp,#768
ld64b x0,[x16]
add x16,sp,#832
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
add x16,sp,#832
st64b x8,[x16]
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x1,x19
msub x1,x16,x28,x1
smulh x16,x2,x19
msub x2,x16,x28,x2
smulh x16,x3,x19
msub x3,x16,x28,x3
smulh x16,x4,x19
msub x4,x16,x28,x4
smulh x16,x5,x19
msub x5,x16,x28,x5
smulh x16,x6,x19
msub x6,x16,x28,x6
smulh x16,x7,x19
msub x7,x16,x28,x7
add x16,sp,#704
ld64b x8,[x16]
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
add x16,x30,#2688
st64b x8,[x16]
smulh x16,x0,x24
mul x17,x0,x23
msub x0,x16,x28,x17
smulh x16,x1,x24
mul x17,x1,x23
msub x1,x16,x28,x17
smulh x16,x2,x24
mul x17,x2,x23
msub x2,x16,x28,x17
smulh x16,x3,x24
mul x17,x3,x23
msub x3,x16,x28,x17
smulh x16,x4,x24
mul x17,x4,x23
msub x4,x16,x28,x17
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x6,x24
mul x17,x6,x23
msub x6,x16,x28,x17
smulh x16,x7,x24
mul x17,x7,x23
msub x7,x16,x28,x17
add x16,sp,#704
ld64b x8,[x16]
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
add x0,x0,x8
sub x0,x0,x28
add x1,x1,x9
sub x1,x1,x28
add x2,x2,x10
sub x2,x2,x28
add x3,x3,x11
sub x3,x3,x28
add x4,x4,x12
sub x4,x4,x28
add x5,x5,x13
sub x5,x5,x28
add x6,x6,x14
sub x6,x6,x28
add x7,x7,x15
sub x7,x7,x28
add x16,sp,#832
ld64b x8,[x16]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
add x16,x30,#1,lsl #12
add x16,x16,#2176
st64b x0,[x16]
add x16,x30,#2,lsl #12
add x16,x16,#1664
st64b x8,[x16]
add x20,x20,#768
add x30,x30,#2,lsl #12
add x30,x30,#2560
subs x27,x27,#1
b.ne L__ntt60_v61_inv12_gt_aosoa8_ls64_asm_lp
ldr x9,[sp,#96]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
mov sp,x9
L__ntt60_v61_inv12_gt_aosoa8_ls64_asm_ret:
ret
.p2align 4
.p2align 4
.globl _explicit_crt14_p191_v61_aosoa8_triple47_ls64_asm
_explicit_crt14_p191_v61_aosoa8_triple47_ls64_asm:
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
ldr x15,[x28,#0]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
mov x24,x17
ldr x22,[x21,#0]
add x16,x22,x14,lsl #6
ld64b x0,[x16]
mov x26,x6
mov x6,xzr
ldr x15,[x28,#64]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#8]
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
ldr x15,[x28,#128]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #32
ldr x22,[x21,#16]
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
ldr x22,[x21,#112]
add x16,x22,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldr x15,[x28,#192]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
mov x24,x17
ldr x22,[x21,#24]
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
ldr x15,[x28,#256]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#32]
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
ldr x15,[x28,#320]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #32
ldr x22,[x21,#40]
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
ldr x22,[x21,#120]
add x16,x22,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldr x15,[x28,#384]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
mov x24,x17
ldr x22,[x21,#48]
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
ldr x15,[x28,#448]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#56]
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
ldr x15,[x28,#512]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #32
ldr x22,[x21,#64]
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
ldr x22,[x21,#128]
add x16,x22,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldr x15,[x28,#576]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
mov x24,x17
ldr x22,[x21,#72]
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
ldr x15,[x28,#640]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#80]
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
ldr x15,[x28,#704]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #32
ldr x22,[x21,#88]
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
ldr x22,[x21,#136]
add x16,x22,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldr x15,[x28,#768]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
mov x24,x17
ldr x22,[x21,#96]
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
ldr x15,[x28,#832]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#104]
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
ldr x22,[x21,#144]
add x16,x22,x24,lsl #6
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
ldp x17,x25,[x29,#0]
ubfx x16,x0,#0,#48
add x16,x17,x16,lsl #6
ld64b x8,[x16]
mov x22,x8
mov x23,x9
mov x24,x10
mov x26,xzr
extr x16,x1,x0,#48
ubfx x16,x16,#0,#48
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
ldp x17,x25,[x29,#16]
extr x16,x2,x1,#32
ubfx x16,x16,#0,#48
add x16,x17,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
lsr x16,x2,#16
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
ldp x17,x25,[x29,#32]
ubfx x16,x3,#0,#48
add x16,x17,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
extr x16,x4,x3,#48
ubfx x16,x16,#0,#48
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
ldp x17,x25,[x29,#48]
extr x16,x5,x4,#32
ubfx x16,x16,#0,#48
add x16,x17,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
lsr x16,x5,#16
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
mov x13,#19
extr x14,x26,x24,#63
and x24,x24,#0x7fffffffffffffff
mul x14,x14,x13
adds x22,x22,x14
adcs x23,x23,xzr
adc x24,x24,xzr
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
.globl _explicit_crt14_p191_v61_aos14_triple47_ls64_asm
_explicit_crt14_p191_v61_aos14_triple47_ls64_asm:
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
ldp x15,x23,[x28,#0]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
mov x24,x17
ldr x22,[x21,#0]
add x16,x22,x14,lsl #6
ld64b x0,[x16]
mov x26,x6
mov x6,xzr
add x23,x23,x25
ubfx x14,x23,#0,#47
lsr x17,x23,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#8]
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
ldp x15,x23,[x28,#16]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #32
ldr x22,[x21,#16]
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
ldr x22,[x21,#112]
add x16,x22,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x23,x23,x25
ubfx x14,x23,#0,#47
lsr x17,x23,#47
mov x24,x17
ldr x22,[x21,#24]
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
ldp x15,x23,[x28,#32]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#32]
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
add x23,x23,x25
ubfx x14,x23,#0,#47
lsr x17,x23,#47
orr x24,x24,x17,lsl #32
ldr x22,[x21,#40]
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
ldr x22,[x21,#120]
add x16,x22,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldp x15,x23,[x28,#48]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
mov x24,x17
ldr x22,[x21,#48]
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
add x23,x23,x25
ubfx x14,x23,#0,#47
lsr x17,x23,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#56]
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
ldp x15,x23,[x28,#64]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #32
ldr x22,[x21,#64]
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
ldr x22,[x21,#128]
add x16,x22,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
add x23,x23,x25
ubfx x14,x23,#0,#47
lsr x17,x23,#47
mov x24,x17
ldr x22,[x21,#72]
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
ldp x15,x23,[x28,#80]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#80]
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
add x23,x23,x25
ubfx x14,x23,#0,#47
lsr x17,x23,#47
orr x24,x24,x17,lsl #32
ldr x22,[x21,#88]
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
ldr x22,[x21,#136]
add x16,x22,x24,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
add x26,x26,x14
ldp x15,x23,[x28,#96]
add x15,x15,x25
ubfx x14,x15,#0,#47
lsr x17,x15,#47
mov x24,x17
ldr x22,[x21,#96]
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
add x23,x23,x25
ubfx x14,x23,#0,#47
lsr x17,x23,#47
orr x24,x24,x17,lsl #16
ldr x22,[x21,#104]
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
ldr x22,[x21,#144]
add x16,x22,x24,lsl #6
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
ldp x17,x25,[x29,#0]
ubfx x16,x0,#0,#48
add x16,x17,x16,lsl #6
ld64b x8,[x16]
mov x22,x8
mov x23,x9
mov x24,x10
mov x26,xzr
extr x16,x1,x0,#48
ubfx x16,x16,#0,#48
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
ldp x17,x25,[x29,#16]
extr x16,x2,x1,#32
ubfx x16,x16,#0,#48
add x16,x17,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
lsr x16,x2,#16
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
ldp x17,x25,[x29,#32]
ubfx x16,x3,#0,#48
add x16,x17,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
extr x16,x4,x3,#48
ubfx x16,x16,#0,#48
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
ldp x17,x25,[x29,#48]
extr x16,x5,x4,#32
ubfx x16,x16,#0,#48
add x16,x17,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
lsr x16,x5,#16
add x16,x25,x16,lsl #6
ld64b x8,[x16]
adds x22,x22,x8
adcs x23,x23,x9
adcs x24,x24,x10
adc x26,x26,xzr
mov x13,#19
extr x14,x26,x24,#63
and x24,x24,#0x7fffffffffffffff
mul x14,x14,x13
adds x22,x22,x14
adcs x23,x23,xzr
adc x24,x24,xzr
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
.globl _transpose_14x8_soa8_to_aos14_ls64_asm
_transpose_14x8_soa8_to_aos14_ls64_asm:
cbz x2,L_tr14x8_ret
sub sp,sp,#32
stp x19,x20,[sp,#0]
str x21,[sp,#16]
mov x19,x0
mov x20,x1
mov x21,x2
L_tr14x8_lp:
add x17,x19,#448
mov x16,x20
ld64b x0,[x16]
add x16,x20,#64
ld64b x8,[x16]
stp x0,x8,[x19,#0]
stp x1,x9,[x19,#112]
stp x2,x10,[x19,#224]
stp x3,x11,[x19,#336]
stp x4,x12,[x17,#0]
stp x5,x13,[x17,#112]
stp x6,x14,[x17,#224]
stp x7,x15,[x17,#336]
add x16,x20,#128
ld64b x0,[x16]
add x16,x20,#192
ld64b x8,[x16]
stp x0,x8,[x19,#16]
stp x1,x9,[x19,#128]
stp x2,x10,[x19,#240]
stp x3,x11,[x19,#352]
stp x4,x12,[x17,#16]
stp x5,x13,[x17,#128]
stp x6,x14,[x17,#240]
stp x7,x15,[x17,#352]
add x16,x20,#256
ld64b x0,[x16]
add x16,x20,#320
ld64b x8,[x16]
stp x0,x8,[x19,#32]
stp x1,x9,[x19,#144]
stp x2,x10,[x19,#256]
stp x3,x11,[x19,#368]
stp x4,x12,[x17,#32]
stp x5,x13,[x17,#144]
stp x6,x14,[x17,#256]
stp x7,x15,[x17,#368]
add x16,x20,#384
ld64b x0,[x16]
add x16,x20,#448
ld64b x8,[x16]
stp x0,x8,[x19,#48]
stp x1,x9,[x19,#160]
stp x2,x10,[x19,#272]
stp x3,x11,[x19,#384]
stp x4,x12,[x17,#48]
stp x5,x13,[x17,#160]
stp x6,x14,[x17,#272]
stp x7,x15,[x17,#384]
add x16,x20,#512
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
stp x0,x8,[x19,#64]
stp x1,x9,[x19,#176]
stp x2,x10,[x19,#288]
stp x3,x11,[x19,#400]
stp x4,x12,[x17,#64]
stp x5,x13,[x17,#176]
stp x6,x14,[x17,#288]
stp x7,x15,[x17,#400]
add x16,x20,#640
ld64b x0,[x16]
add x16,x20,#704
ld64b x8,[x16]
stp x0,x8,[x19,#80]
stp x1,x9,[x19,#192]
stp x2,x10,[x19,#304]
stp x3,x11,[x19,#416]
stp x4,x12,[x17,#80]
stp x5,x13,[x17,#192]
stp x6,x14,[x17,#304]
stp x7,x15,[x17,#416]
add x16,x20,#768
ld64b x0,[x16]
add x16,x20,#832
ld64b x8,[x16]
stp x0,x8,[x19,#96]
stp x1,x9,[x19,#208]
stp x2,x10,[x19,#320]
stp x3,x11,[x19,#432]
stp x4,x12,[x17,#96]
stp x5,x13,[x17,#208]
stp x6,x14,[x17,#320]
stp x7,x15,[x17,#432]
add x19,x19,#896
add x20,x20,#896
subs x21,x21,#1
b.ne L_tr14x8_lp
ldp x19,x20,[sp,#0]
ldr x21,[sp,#16]
add sp,sp,#32
L_tr14x8_ret:
ret
.p2align 4
.globl _tbld_l3a_packq_v61_step_asm
_tbld_l3a_packq_v61_step_asm:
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
.globl _tbld_p191_v61_64b_step_asm
_tbld_p191_v61_64b_step_asm:
ldp x6,x7,[x1,#0]
ldr x8,[x1,#16]
ldp x9,x10,[x2,#0]
ldr x11,[x2,#16]
adds x6,x6,x9
adcs x7,x7,x10
adc x8,x8,x11
mov x12,#19
adds x9,x6,x12
adcs x10,x7,xzr
adc x11,x8,xzr
lsr x13,x11,#63
cmp x13,#0
and x11,x11,#0x7fffffffffffffff
csel x6,x9,x6,ne
csel x7,x10,x7,ne
csel x8,x11,x8,ne
stp x6,x7,[x1,#0]
str x8,[x1,#16]
stp x6,x7,[x0,#0]
stp x8,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
ret
