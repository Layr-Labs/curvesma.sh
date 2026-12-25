// V77-Leaf 18x ld64b Fused CRT10-FRAC256 + 5-Char Bijective Tabulation + Direct Hop-0 H(2) Scatter (+ls64).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _crt10_tab5_b157_d16_h2_v77_ls64_asm
_crt10_tab5_b157_d16_h2_v77_ls64_asm:
sub sp,sp,#288
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x0,x5,[sp,#96]
str x4,[sp,#112]
str xzr,[sp,#120]
stp x6,x7,[sp,#144]
add x27,x1,#256
mov x28,x2
cbz x3,L__crt10_tab5_b157_d16_h2_v77_ls64_asm_done
lsl x16,x3,#3
str x16,[sp,#120]
lsl x16,x3,#1
str x16,[sp,#128]
str xzr,[sp,#136]
L__crt10_tab5_b157_d16_h2_v77_ls64_asm_grp:
ld64b x0,[x28]
ldp x23,x24,[x27,#-256]
ldp x29,x30,[x27,#-240]
umulh x8,x23,x0
mul x9,x23,x2
umulh x10,x23,x2
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x11,x24,x0
mul x12,x24,x2
umulh x13,x24,x2
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x14,x29,x0
mul x15,x29,x2
umulh x19,x29,x2
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x20,x30,x0
mul x21,x30,x2
umulh x22,x30,x2
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#-192]
ldp x29,x30,[x27,#-176]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
add x17,x28,#64
ld64b x0,[x17]
ldp x23,x24,[x27,#-128]
ldp x29,x30,[x27,#-112]
umulh x26,x23,x0
mul x25,x23,x2
umulh x16,x23,x2
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x26,x24,x0
mul x25,x24,x2
umulh x16,x24,x2
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x26,x29,x0
mul x25,x29,x2
umulh x16,x29,x2
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x26,x30,x0
mul x25,x30,x2
umulh x16,x30,x2
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#-64]
ldp x29,x30,[x27,#-48]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
add x17,x28,#128
ld64b x0,[x17]
ldp x23,x24,[x27,#0]
ldp x29,x30,[x27,#16]
umulh x26,x23,x0
mul x25,x23,x2
umulh x16,x23,x2
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x26,x24,x0
mul x25,x24,x2
umulh x16,x24,x2
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x26,x29,x0
mul x25,x29,x2
umulh x16,x29,x2
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x26,x30,x0
mul x25,x30,x2
umulh x16,x30,x2
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#64]
ldp x29,x30,[x27,#80]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
add x17,x28,#192
ld64b x0,[x17]
ldp x23,x24,[x27,#128]
ldp x29,x30,[x27,#144]
umulh x26,x23,x0
mul x25,x23,x2
umulh x16,x23,x2
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x26,x24,x0
mul x25,x24,x2
umulh x16,x24,x2
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x26,x29,x0
mul x25,x29,x2
umulh x16,x29,x2
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x26,x30,x0
mul x25,x30,x2
umulh x16,x30,x2
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#192]
ldp x29,x30,[x27,#208]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
add x17,x28,#256
ld64b x0,[x17]
ldp x23,x24,[x27,#256]
ldp x29,x30,[x27,#272]
umulh x26,x23,x0
mul x25,x23,x2
umulh x16,x23,x2
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x26,x24,x0
mul x25,x24,x2
umulh x16,x24,x2
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x26,x29,x0
mul x25,x29,x2
umulh x16,x29,x2
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x26,x30,x0
mul x25,x30,x2
umulh x16,x30,x2
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#320]
ldp x29,x30,[x27,#336]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
stp x27,x28,[sp,#160]
stp x11,x12,[sp,#176]
stp x13,x14,[sp,#192]
stp x15,x19,[sp,#208]
stp x20,x21,[sp,#224]
str x22,[sp,#240]
ldr x16,[sp,#152]
ldp x19,x20,[x16,#0]
ldp x21,x22,[x16,#16]
ldp x23,x24,[x16,#32]
ldr x25,[x16,#48]
ldp x29,x30,[sp,#96]
ldr x3,[sp,#144]
extr x0,x9,x8,#35
extr x1,x10,x9,#35
lsr x2,x10,#35
ubfx x16,x8,#31,#4
ubfx x4,x0,#32,#25
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#57
ubfx x4,x4,#0,#25
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#18,#25
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#43
ubfx x4,x4,#0,#25
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#4
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
cmp x16,#15
b.ne L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l0_nx
ldr x17,[sp,#112]
cbz x17,L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l0_nx
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#29
ubfx x4,x0,#32,#25
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#57
ubfx x4,x4,#0,#25
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#18,#25
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#43
ubfx x4,x4,#0,#25
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#4
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
ldr x12,[sp,#120]
add x12,x12,#1
str x12,[sp,#120]
L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l0_nx:
adds x30,x30,#1
adc x3,x3,xzr
ldp x8,x9,[sp,#176]
ldr x10,[sp,#192]
extr x0,x9,x8,#35
extr x1,x10,x9,#35
lsr x2,x10,#35
ubfx x16,x8,#31,#4
ubfx x4,x0,#32,#25
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#57
ubfx x4,x4,#0,#25
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#18,#25
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#43
ubfx x4,x4,#0,#25
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#4
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
cmp x16,#15
b.ne L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l1_nx
ldr x17,[sp,#112]
cbz x17,L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l1_nx
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#29
ubfx x4,x0,#32,#25
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#57
ubfx x4,x4,#0,#25
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#18,#25
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#43
ubfx x4,x4,#0,#25
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#4
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
ldr x12,[sp,#120]
add x12,x12,#1
str x12,[sp,#120]
L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l1_nx:
adds x30,x30,#1
adc x3,x3,xzr
ldr x8,[sp,#200]
ldp x9,x10,[sp,#208]
extr x0,x9,x8,#35
extr x1,x10,x9,#35
lsr x2,x10,#35
ubfx x16,x8,#31,#4
ubfx x4,x0,#32,#25
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#57
ubfx x4,x4,#0,#25
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#18,#25
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#43
ubfx x4,x4,#0,#25
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#4
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
cmp x16,#15
b.ne L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l2_nx
ldr x17,[sp,#112]
cbz x17,L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l2_nx
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#29
ubfx x4,x0,#32,#25
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#57
ubfx x4,x4,#0,#25
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#18,#25
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#43
ubfx x4,x4,#0,#25
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#4
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
ldr x12,[sp,#120]
add x12,x12,#1
str x12,[sp,#120]
L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l2_nx:
adds x30,x30,#1
adc x3,x3,xzr
ldp x8,x9,[sp,#224]
ldr x10,[sp,#240]
extr x0,x9,x8,#35
extr x1,x10,x9,#35
lsr x2,x10,#35
ubfx x16,x8,#31,#4
ubfx x4,x0,#32,#25
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#57
ubfx x4,x4,#0,#25
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#18,#25
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#43
ubfx x4,x4,#0,#25
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#4
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
cmp x16,#15
b.ne L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l3_nx
ldr x17,[sp,#112]
cbz x17,L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l3_nx
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#29
ubfx x4,x0,#32,#25
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#57
ubfx x4,x4,#0,#25
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#18,#25
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#43
ubfx x4,x4,#0,#25
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#4
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
ldr x12,[sp,#120]
add x12,x12,#1
str x12,[sp,#120]
L__crt10_tab5_b157_d16_h2_v77_ls64_asm_l3_nx:
adds x30,x30,#1
adc x3,x3,xzr
str x3,[sp,#144]
str x30,[sp,#104]
ldp x27,x28,[sp,#160]
ldr x17,[sp,#136]
eor x17,x17,#1
str x17,[sp,#136]
cbz x17,L__crt10_tab5_b157_d16_h2_v77_ls64_asm_adv640
add x27,x27,#32
b L__crt10_tab5_b157_d16_h2_v77_ls64_asm_cnt
L__crt10_tab5_b157_d16_h2_v77_ls64_asm_adv640:
add x27,x27,#608
L__crt10_tab5_b157_d16_h2_v77_ls64_asm_cnt:
ldr x16,[sp,#128]
subs x16,x16,#1
str x16,[sp,#128]
b.ne L__crt10_tab5_b157_d16_h2_v77_ls64_asm_grp
L__crt10_tab5_b157_d16_h2_v77_ls64_asm_done:
ldr x0,[sp,#120]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#288
ret
.p2align 4
.globl _crt10_tab5_b164_d16_h2_v77_ls64_asm
_crt10_tab5_b164_d16_h2_v77_ls64_asm:
sub sp,sp,#288
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x0,x5,[sp,#96]
str x4,[sp,#112]
str xzr,[sp,#120]
stp x6,x7,[sp,#144]
add x27,x1,#256
mov x28,x2
cbz x3,L__crt10_tab5_b164_d16_h2_v77_ls64_asm_done
lsl x16,x3,#3
str x16,[sp,#120]
lsl x16,x3,#1
str x16,[sp,#128]
str xzr,[sp,#136]
L__crt10_tab5_b164_d16_h2_v77_ls64_asm_grp:
ld64b x0,[x28]
ldp x23,x24,[x27,#-256]
ldp x29,x30,[x27,#-240]
umulh x8,x23,x0
mul x9,x23,x2
umulh x10,x23,x2
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x11,x24,x0
mul x12,x24,x2
umulh x13,x24,x2
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x14,x29,x0
mul x15,x29,x2
umulh x19,x29,x2
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x20,x30,x0
mul x21,x30,x2
umulh x22,x30,x2
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#-192]
ldp x29,x30,[x27,#-176]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
add x17,x28,#64
ld64b x0,[x17]
ldp x23,x24,[x27,#-128]
ldp x29,x30,[x27,#-112]
umulh x26,x23,x0
mul x25,x23,x2
umulh x16,x23,x2
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x26,x24,x0
mul x25,x24,x2
umulh x16,x24,x2
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x26,x29,x0
mul x25,x29,x2
umulh x16,x29,x2
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x26,x30,x0
mul x25,x30,x2
umulh x16,x30,x2
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#-64]
ldp x29,x30,[x27,#-48]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
add x17,x28,#128
ld64b x0,[x17]
ldp x23,x24,[x27,#0]
ldp x29,x30,[x27,#16]
umulh x26,x23,x0
mul x25,x23,x2
umulh x16,x23,x2
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x26,x24,x0
mul x25,x24,x2
umulh x16,x24,x2
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x26,x29,x0
mul x25,x29,x2
umulh x16,x29,x2
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x26,x30,x0
mul x25,x30,x2
umulh x16,x30,x2
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#64]
ldp x29,x30,[x27,#80]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
add x17,x28,#192
ld64b x0,[x17]
ldp x23,x24,[x27,#128]
ldp x29,x30,[x27,#144]
umulh x26,x23,x0
mul x25,x23,x2
umulh x16,x23,x2
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x26,x24,x0
mul x25,x24,x2
umulh x16,x24,x2
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x26,x29,x0
mul x25,x29,x2
umulh x16,x29,x2
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x26,x30,x0
mul x25,x30,x2
umulh x16,x30,x2
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#192]
ldp x29,x30,[x27,#208]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
add x17,x28,#256
ld64b x0,[x17]
ldp x23,x24,[x27,#256]
ldp x29,x30,[x27,#272]
umulh x26,x23,x0
mul x25,x23,x2
umulh x16,x23,x2
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x1
umulh x26,x23,x1
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x3
adc x10,x10,x25
umulh x26,x24,x0
mul x25,x24,x2
umulh x16,x24,x2
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x1
umulh x26,x24,x1
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x3
adc x13,x13,x25
umulh x26,x29,x0
mul x25,x29,x2
umulh x16,x29,x2
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x1
umulh x26,x29,x1
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x3
adc x19,x19,x25
umulh x26,x30,x0
mul x25,x30,x2
umulh x16,x30,x2
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x1
umulh x26,x30,x1
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x3
adc x22,x22,x25
ldp x23,x24,[x27,#320]
ldp x29,x30,[x27,#336]
umulh x26,x23,x4
mul x25,x23,x6
umulh x16,x23,x6
adds x8,x8,x26
adcs x9,x9,x25
adc x10,x10,x16
mul x25,x23,x5
umulh x26,x23,x5
adds x8,x8,x25
adcs x9,x9,x26
mul x25,x23,x7
adc x10,x10,x25
umulh x26,x24,x4
mul x25,x24,x6
umulh x16,x24,x6
adds x11,x11,x26
adcs x12,x12,x25
adc x13,x13,x16
mul x25,x24,x5
umulh x26,x24,x5
adds x11,x11,x25
adcs x12,x12,x26
mul x25,x24,x7
adc x13,x13,x25
umulh x26,x29,x4
mul x25,x29,x6
umulh x16,x29,x6
adds x14,x14,x26
adcs x15,x15,x25
adc x19,x19,x16
mul x25,x29,x5
umulh x26,x29,x5
adds x14,x14,x25
adcs x15,x15,x26
mul x25,x29,x7
adc x19,x19,x25
umulh x26,x30,x4
mul x25,x30,x6
umulh x16,x30,x6
adds x20,x20,x26
adcs x21,x21,x25
adc x22,x22,x16
mul x25,x30,x5
umulh x26,x30,x5
adds x20,x20,x25
adcs x21,x21,x26
mul x25,x30,x7
adc x22,x22,x25
stp x27,x28,[sp,#160]
stp x11,x12,[sp,#176]
stp x13,x14,[sp,#192]
stp x15,x19,[sp,#208]
stp x20,x21,[sp,#224]
str x22,[sp,#240]
ldr x16,[sp,#152]
ldp x19,x20,[x16,#0]
ldp x21,x22,[x16,#16]
ldp x23,x24,[x16,#32]
ldr x25,[x16,#48]
ldp x29,x30,[sp,#96]
ldr x3,[sp,#144]
extr x0,x9,x8,#28
extr x1,x10,x9,#28
lsr x2,x10,#28
ubfx x16,x8,#24,#4
ubfx x4,x0,#32,#26
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#58
ubfx x4,x4,#0,#26
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#20,#26
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#46
ubfx x4,x4,#0,#27
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#9
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
cmp x16,#15
b.ne L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l0_nx
ldr x17,[sp,#112]
cbz x17,L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l0_nx
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#36
ubfx x4,x0,#32,#26
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#58
ubfx x4,x4,#0,#26
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#20,#26
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#46
ubfx x4,x4,#0,#27
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#9
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
ldr x12,[sp,#120]
add x12,x12,#1
str x12,[sp,#120]
L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l0_nx:
adds x30,x30,#1
adc x3,x3,xzr
ldp x8,x9,[sp,#176]
ldr x10,[sp,#192]
extr x0,x9,x8,#28
extr x1,x10,x9,#28
lsr x2,x10,#28
ubfx x16,x8,#24,#4
ubfx x4,x0,#32,#26
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#58
ubfx x4,x4,#0,#26
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#20,#26
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#46
ubfx x4,x4,#0,#27
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#9
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
cmp x16,#15
b.ne L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l1_nx
ldr x17,[sp,#112]
cbz x17,L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l1_nx
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#36
ubfx x4,x0,#32,#26
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#58
ubfx x4,x4,#0,#26
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#20,#26
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#46
ubfx x4,x4,#0,#27
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#9
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
ldr x12,[sp,#120]
add x12,x12,#1
str x12,[sp,#120]
L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l1_nx:
adds x30,x30,#1
adc x3,x3,xzr
ldr x8,[sp,#200]
ldp x9,x10,[sp,#208]
extr x0,x9,x8,#28
extr x1,x10,x9,#28
lsr x2,x10,#28
ubfx x16,x8,#24,#4
ubfx x4,x0,#32,#26
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#58
ubfx x4,x4,#0,#26
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#20,#26
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#46
ubfx x4,x4,#0,#27
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#9
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
cmp x16,#15
b.ne L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l2_nx
ldr x17,[sp,#112]
cbz x17,L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l2_nx
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#36
ubfx x4,x0,#32,#26
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#58
ubfx x4,x4,#0,#26
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#20,#26
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#46
ubfx x4,x4,#0,#27
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#9
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
ldr x12,[sp,#120]
add x12,x12,#1
str x12,[sp,#120]
L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l2_nx:
adds x30,x30,#1
adc x3,x3,xzr
ldp x8,x9,[sp,#224]
ldr x10,[sp,#240]
extr x0,x9,x8,#28
extr x1,x10,x9,#28
lsr x2,x10,#28
ubfx x16,x8,#24,#4
ubfx x4,x0,#32,#26
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#58
ubfx x4,x4,#0,#26
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#20,#26
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#46
ubfx x4,x4,#0,#27
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#9
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
cmp x16,#15
b.ne L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l3_nx
ldr x17,[sp,#112]
cbz x17,L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l3_nx
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#36
ubfx x4,x0,#32,#26
ldr x5,[x19,x4,lsl #3]
extr x4,x1,x0,#58
ubfx x4,x4,#0,#26
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
ubfx x4,x1,#20,#26
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#46
ubfx x4,x4,#0,#27
ldr x6,[x22,x4,lsl #3]
eor x5,x5,x6
lsr x4,x2,#9
ldr x6,[x23,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
ubfx x4,x0,#16,#16
ldr x6,[x24,x4,lsl #3]
eor x6,x6,x5
and x6,x6,#0xffff
ldr x7,[x25,x6,lsl #3]
eor x7,x7,x5
and x7,x7,#0xffff0000
lsr x8,x0,#32
orr x8,x6,x8,lsl #32
orr x8,x8,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
ldr x12,[x29,x6,lsl #3]
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x29,x6,lsl #3]
ldr x12,[sp,#120]
add x12,x12,#1
str x12,[sp,#120]
L__crt10_tab5_b164_d16_h2_v77_ls64_asm_l3_nx:
adds x30,x30,#1
adc x3,x3,xzr
str x3,[sp,#144]
str x30,[sp,#104]
ldp x27,x28,[sp,#160]
ldr x17,[sp,#136]
eor x17,x17,#1
str x17,[sp,#136]
cbz x17,L__crt10_tab5_b164_d16_h2_v77_ls64_asm_adv640
add x27,x27,#32
b L__crt10_tab5_b164_d16_h2_v77_ls64_asm_cnt
L__crt10_tab5_b164_d16_h2_v77_ls64_asm_adv640:
add x27,x27,#608
L__crt10_tab5_b164_d16_h2_v77_ls64_asm_cnt:
ldr x16,[sp,#128]
subs x16,x16,#1
str x16,[sp,#128]
b.ne L__crt10_tab5_b164_d16_h2_v77_ls64_asm_grp
L__crt10_tab5_b164_d16_h2_v77_ls64_asm_done:
ldr x0,[sp,#120]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#288
ret
