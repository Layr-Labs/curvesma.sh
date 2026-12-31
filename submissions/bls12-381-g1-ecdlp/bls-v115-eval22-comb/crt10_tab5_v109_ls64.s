// Track W54 crt10_tab5_v109_ls64.s: cmp-lsl28 b.hi (-3.0 Ir/4e) + hoisted L_u16 128e wrap (-2.9375 Ir/4e) -> 591.6875 Ir/4e.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro crt_ma0 ru, xa, xb, xc
umulh x25,\ru,x0
adds \xa,\xa,x25
mul x25,\ru,x2
adcs \xb,\xb,x25
umulh x25,\ru,x2
adc \xc,\xc,x25
mul x25,\ru,x1
adds \xa,\xa,x25
umulh x25,\ru,x1
adcs \xb,\xb,x25
mul x25,\ru,x3
adc \xc,\xc,x25
.endm
.macro crt_ma4 ru, xa, xb, xc
umulh x25,\ru,x4
adds \xa,\xa,x25
mul x25,\ru,x6
adcs \xb,\xb,x25
umulh x25,\ru,x6
adc \xc,\xc,x25
mul x25,\ru,x5
adds \xa,\xa,x25
umulh x25,\ru,x5
adcs \xb,\xb,x25
mul x25,\ru,x7
adc \xc,\xc,x25
.endm
.macro crt_step8_fast id
ld64b x0,[x28]
ldp x23,x24,[x27,#-256]
umulh x8,x23,x0
mul x9,x23,x2
umulh x10,x23,x2
mul x25,x23,x1
adds x8,x8,x25
umulh x25,x23,x1
adcs x9,x9,x25
mul x25,x23,x3
adc x10,x10,x25
umulh x11,x24,x0
mul x12,x24,x2
umulh x13,x24,x2
mul x25,x24,x1
adds x11,x11,x25
umulh x25,x24,x1
adcs x12,x12,x25
mul x25,x24,x3
adc x13,x13,x25
ldp x23,x24,[x27,#-240]
umulh x14,x23,x0
mul x15,x23,x2
umulh x19,x23,x2
mul x25,x23,x1
adds x14,x14,x25
umulh x25,x23,x1
adcs x15,x15,x25
mul x25,x23,x3
adc x19,x19,x25
umulh x20,x24,x0
mul x21,x24,x2
umulh x22,x24,x2
mul x25,x24,x1
adds x20,x20,x25
umulh x25,x24,x1
adcs x21,x21,x25
mul x25,x24,x3
adc x22,x22,x25
ldp x23,x24,[x27,#-192]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#-176]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#-128]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#-112]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#-64]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#-48]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#16]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#64]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#80]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#128]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#144]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#192]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#208]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#256]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#272]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#320]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#336]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
ldr x3,[sp,#120]
orr x23,xzr,#0xf800000000000000
extr x0,x9,x8,#36
extr x1,x10,x9,#36
lsr x2,x10,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x8,lsl #28
b.hi L1_\id
ldr x4,[sp,#96]
cbz x4,L1_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L1_\id:
add x16,x16,#1
extr x0,x12,x11,#36
extr x1,x13,x12,#36
lsr x2,x13,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x11,lsl #28
b.hi L2_\id
ldr x4,[sp,#96]
cbz x4,L2_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L2_\id:
add x16,x16,#1
extr x0,x15,x14,#36
extr x1,x19,x15,#36
lsr x2,x19,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x14,lsl #28
b.hi L3_\id
ldr x4,[sp,#96]
cbz x4,L3_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L3_\id:
add x16,x16,#1
extr x0,x21,x20,#36
extr x1,x22,x21,#36
lsr x2,x22,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x20,lsl #28
b.hi L4_\id
ldr x4,[sp,#96]
cbz x4,L4_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L4_\id:
add x16,x16,#1
ld64b x0,[x28]
ldp x23,x24,[x27,#288]
umulh x8,x23,x0
mul x9,x23,x2
umulh x10,x23,x2
mul x25,x23,x1
adds x8,x8,x25
umulh x25,x23,x1
adcs x9,x9,x25
mul x25,x23,x3
adc x10,x10,x25
umulh x11,x24,x0
mul x12,x24,x2
umulh x13,x24,x2
mul x25,x24,x1
adds x11,x11,x25
umulh x25,x24,x1
adcs x12,x12,x25
mul x25,x24,x3
adc x13,x13,x25
ldp x23,x24,[x27,#304]
umulh x14,x23,x0
mul x15,x23,x2
umulh x19,x23,x2
mul x25,x23,x1
adds x14,x14,x25
umulh x25,x23,x1
adcs x15,x15,x25
mul x25,x23,x3
adc x19,x19,x25
umulh x20,x24,x0
mul x21,x24,x2
umulh x22,x24,x2
mul x25,x24,x1
adds x20,x20,x25
umulh x25,x24,x1
adcs x21,x21,x25
mul x25,x24,x3
adc x22,x22,x25
ldp x23,x24,[x27,#352]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#368]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
sub x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#160]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#176]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#224]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#240]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
sub x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#32]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#48]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#96]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#112]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
sub x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#-96]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#-80]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#-32]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#-16]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
sub x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#-224]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#-208]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#-160]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#-144]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
ldr x3,[sp,#120]
orr x23,xzr,#0xf800000000000000
extr x0,x9,x8,#36
extr x1,x10,x9,#36
lsr x2,x10,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x8,lsl #28
b.hi L5_\id
ldr x4,[sp,#96]
cbz x4,L5_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L5_\id:
add x16,x16,#1
extr x0,x12,x11,#36
extr x1,x13,x12,#36
lsr x2,x13,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x11,lsl #28
b.hi L6_\id
ldr x4,[sp,#96]
cbz x4,L6_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L6_\id:
add x16,x16,#1
extr x0,x15,x14,#36
extr x1,x19,x15,#36
lsr x2,x19,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x14,lsl #28
b.hi L7_\id
ldr x4,[sp,#96]
cbz x4,L7_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L7_\id:
add x16,x16,#1
extr x0,x21,x20,#36
extr x1,x22,x21,#36
lsr x2,x22,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x20,lsl #28
b.hi L8_\id
ldr x4,[sp,#96]
cbz x4,L8_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L8_\id:
add x16,x16,#1
add x27,x27,#640
.endm
.macro crt_step8 id
ld64b x0,[x28]
ldp x23,x24,[x27,#-256]
umulh x8,x23,x0
mul x9,x23,x2
umulh x10,x23,x2
mul x25,x23,x1
adds x8,x8,x25
umulh x25,x23,x1
adcs x9,x9,x25
mul x25,x23,x3
adc x10,x10,x25
umulh x11,x24,x0
mul x12,x24,x2
umulh x13,x24,x2
mul x25,x24,x1
adds x11,x11,x25
umulh x25,x24,x1
adcs x12,x12,x25
mul x25,x24,x3
adc x13,x13,x25
ldp x23,x24,[x27,#-240]
umulh x14,x23,x0
mul x15,x23,x2
umulh x19,x23,x2
mul x25,x23,x1
adds x14,x14,x25
umulh x25,x23,x1
adcs x15,x15,x25
mul x25,x23,x3
adc x19,x19,x25
umulh x20,x24,x0
mul x21,x24,x2
umulh x22,x24,x2
mul x25,x24,x1
adds x20,x20,x25
umulh x25,x24,x1
adcs x21,x21,x25
mul x25,x24,x3
adc x22,x22,x25
ldp x23,x24,[x27,#-192]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#-176]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#-128]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#-112]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#-64]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#-48]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#16]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#64]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#80]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#128]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#144]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#192]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#208]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#256]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#272]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#320]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#336]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x4,x16,#4
eor x4,x4,x16
tbnz x4,#28,L_w0_\id
ldr x3,[sp,#120]
orr x23,xzr,#0xf800000000000000
extr x0,x9,x8,#36
extr x1,x10,x9,#36
lsr x2,x10,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x8,lsl #28
b.hi L1_\id
ldr x4,[sp,#96]
cbz x4,L1_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L1_\id:
add x16,x16,#1
extr x0,x12,x11,#36
extr x1,x13,x12,#36
lsr x2,x13,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x11,lsl #28
b.hi L2_\id
ldr x4,[sp,#96]
cbz x4,L2_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L2_\id:
add x16,x16,#1
extr x0,x15,x14,#36
extr x1,x19,x15,#36
lsr x2,x19,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x14,lsl #28
b.hi L3_\id
ldr x4,[sp,#96]
cbz x4,L3_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L3_\id:
add x16,x16,#1
extr x0,x21,x20,#36
extr x1,x22,x21,#36
lsr x2,x22,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x20,lsl #28
b.hi L4_\id
ldr x4,[sp,#96]
cbz x4,L4_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L4_\id:
add x16,x16,#1
L4_d_\id:
ld64b x0,[x28]
ldp x23,x24,[x27,#288]
umulh x8,x23,x0
mul x9,x23,x2
umulh x10,x23,x2
mul x25,x23,x1
adds x8,x8,x25
umulh x25,x23,x1
adcs x9,x9,x25
mul x25,x23,x3
adc x10,x10,x25
umulh x11,x24,x0
mul x12,x24,x2
umulh x13,x24,x2
mul x25,x24,x1
adds x11,x11,x25
umulh x25,x24,x1
adcs x12,x12,x25
mul x25,x24,x3
adc x13,x13,x25
ldp x23,x24,[x27,#304]
umulh x14,x23,x0
mul x15,x23,x2
umulh x19,x23,x2
mul x25,x23,x1
adds x14,x14,x25
umulh x25,x23,x1
adcs x15,x15,x25
mul x25,x23,x3
adc x19,x19,x25
umulh x20,x24,x0
mul x21,x24,x2
umulh x22,x24,x2
mul x25,x24,x1
adds x20,x20,x25
umulh x25,x24,x1
adcs x21,x21,x25
mul x25,x24,x3
adc x22,x22,x25
ldp x23,x24,[x27,#352]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#368]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
sub x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#160]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#176]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#224]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#240]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
sub x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#32]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#48]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#96]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#112]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
sub x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#-96]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#-80]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#-32]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#-16]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
sub x28,x28,#64
ld64b x0,[x28]
ldp x23,x24,[x27,#-224]
crt_ma0 x23, x8, x9, x10
crt_ma0 x24, x11, x12, x13
ldp x23,x24,[x27,#-208]
crt_ma0 x23, x14, x15, x19
crt_ma0 x24, x20, x21, x22
ldp x23,x24,[x27,#-160]
crt_ma4 x23, x8, x9, x10
crt_ma4 x24, x11, x12, x13
ldp x23,x24,[x27,#-144]
crt_ma4 x23, x14, x15, x19
crt_ma4 x24, x20, x21, x22
add x4,x16,#4
eor x4,x4,x16
tbnz x4,#28,L_w1_\id
ldr x3,[sp,#120]
orr x23,xzr,#0xf800000000000000
extr x0,x9,x8,#36
extr x1,x10,x9,#36
lsr x2,x10,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x8,lsl #28
b.hi L5_\id
ldr x4,[sp,#96]
cbz x4,L5_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L5_\id:
add x16,x16,#1
extr x0,x12,x11,#36
extr x1,x13,x12,#36
lsr x2,x13,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x11,lsl #28
b.hi L6_\id
ldr x4,[sp,#96]
cbz x4,L6_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L6_\id:
add x16,x16,#1
extr x0,x15,x14,#36
extr x1,x19,x15,#36
lsr x2,x19,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x14,lsl #28
b.hi L7_\id
ldr x4,[sp,#96]
cbz x4,L7_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L7_\id:
add x16,x16,#1
extr x0,x21,x20,#36
extr x1,x22,x21,#36
lsr x2,x22,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x20,lsl #28
b.hi L8_\id
ldr x4,[sp,#96]
cbz x4,L8_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
L8_\id:
add x16,x16,#1
L8_d_\id:
add x27,x27,#640
.endm
.macro crt_wrap id
L_w0_\id:
ldr x24,[sp,#112]
orr x23,xzr,#0xf800000000000000
extr x0,x9,x8,#36
extr x1,x10,x9,#36
lsr x2,x10,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
extr x3,x24,x16,#28
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x8,lsl #28
b.hi LS_L1_\id
ldr x4,[sp,#96]
cbz x4,LS_L1_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
LS_L1_\id:
adds x16,x16,#1
adc x24,x24,xzr
extr x0,x12,x11,#36
extr x1,x13,x12,#36
lsr x2,x13,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
extr x3,x24,x16,#28
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x11,lsl #28
b.hi LS_L2_\id
ldr x4,[sp,#96]
cbz x4,LS_L2_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
LS_L2_\id:
adds x16,x16,#1
adc x24,x24,xzr
extr x0,x15,x14,#36
extr x1,x19,x15,#36
lsr x2,x19,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
extr x3,x24,x16,#28
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x14,lsl #28
b.hi LS_L3_\id
ldr x4,[sp,#96]
cbz x4,LS_L3_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
LS_L3_\id:
adds x16,x16,#1
adc x24,x24,xzr
extr x0,x21,x20,#36
extr x1,x22,x21,#36
lsr x2,x22,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
extr x3,x24,x16,#28
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x20,lsl #28
b.hi LS_L4_\id
ldr x4,[sp,#96]
cbz x4,LS_L4_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
LS_L4_\id:
adds x16,x16,#1
adc x24,x24,xzr
str x24,[sp,#112]
extr x3,x24,x16,#28
str x3,[sp,#120]
b L4_d_\id
L_w1_\id:
ldr x24,[sp,#112]
orr x23,xzr,#0xf800000000000000
extr x0,x9,x8,#36
extr x1,x10,x9,#36
lsr x2,x10,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
extr x3,x24,x16,#28
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x8,lsl #28
b.hi LS_L5_\id
ldr x4,[sp,#96]
cbz x4,LS_L5_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
LS_L5_\id:
adds x16,x16,#1
adc x24,x24,xzr
extr x0,x12,x11,#36
extr x1,x13,x12,#36
lsr x2,x13,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
extr x3,x24,x16,#28
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x11,lsl #28
b.hi LS_L6_\id
ldr x4,[sp,#96]
cbz x4,LS_L6_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
LS_L6_\id:
adds x16,x16,#1
adc x24,x24,xzr
extr x0,x15,x14,#36
extr x1,x19,x15,#36
lsr x2,x19,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
extr x3,x24,x16,#28
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x14,lsl #28
b.hi LS_L7_\id
ldr x4,[sp,#96]
cbz x4,LS_L7_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
LS_L7_\id:
adds x16,x16,#1
adc x24,x24,xzr
extr x0,x21,x20,#36
extr x1,x22,x21,#36
lsr x2,x22,#36
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
extr x3,x24,x16,#28
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
cmp x23,x20,lsl #28
b.hi LS_L8_\id
ldr x4,[sp,#96]
cbz x4,LS_L8_\id
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#28
lsr x4,x0,#16
ldr x5,[x17,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x26,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x29,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0x7fff
add x4,x30,x6,lsl #4
ldp x7,x6,[x4]
eor x5,x5,x6
orr x6,x2,x16,lsl #36
stp x5,x1,[x7],#32
stp x6,x3,[x7,#-16]
str x7,[x4]
ldr x4,[sp,#104]
add x4,x4,#1
str x4,[sp,#104]
LS_L8_\id:
adds x16,x16,#1
adc x24,x24,xzr
str x24,[sp,#112]
extr x3,x24,x16,#28
str x3,[sp,#120]
b L8_d_\id
.endm
.p2align 4
.globl _crt10_tab3_b156_d32_h2_v109_ls64_asm
_crt10_tab3_b156_d32_h2_v109_ls64_asm:
sub sp,sp,#160
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x30,x0
add x27,x1,#256
mov x28,x2
str x4,[sp,#96]
str xzr,[sp,#104]
cbz x3,L9
lsl x4,x3,#3
str x4,[sp,#104]
mov x16,x5
extr x4,x6,x5,#28
stp x6,x4,[sp,#112]
ldp x17,x26,[x7]
ldr x29,[x7,#16]
and x4,x3,#15
str x4,[sp,#128]
lsr x4,x3,#4
cbz x4,L_tl_chk
lsl x5,x4,#13
add x5,x5,x4,lsl #11
add x5,x27,x5
str x5,[sp,#136]
b L_u16
L_u16_wrap:
mov x4,#10240
add x5,x27,x4
str x5,[sp,#144]
L_u16_wloop:
crt_step8 w0
ldr x4,[sp,#144]
cmp x27,x4
b.ne L_u16_wloop
b L_u16_next
crt_wrap w0
L_u16:
add x4,x16,#128
eor x4,x4,x16
tbnz x4,#28,L_u16_wrap
crt_step8_fast u0
crt_step8_fast u1
crt_step8_fast u2
crt_step8_fast u3
crt_step8_fast u4
crt_step8_fast u5
crt_step8_fast u6
crt_step8_fast u7
crt_step8_fast u8
crt_step8_fast u9
crt_step8_fast u10
crt_step8_fast u11
crt_step8_fast u12
crt_step8_fast u13
crt_step8_fast u14
crt_step8_fast u15
L_u16_next:
ldr x4,[sp,#136]
cmp x27,x4
b.ne L_u16
L_tl_chk:
ldr x4,[sp,#128]
cbz x4,L9
lsl x5,x4,#9
add x5,x5,x4,lsl #7
add x5,x27,x5
str x5,[sp,#136]
L_t1:
crt_step8 t0
ldr x4,[sp,#136]
cmp x27,x4
b.ne L_t1
L9:
ldr x0,[sp,#104]
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#160
ret
crt_wrap t0
.globl _crt10_tab3_b164_d16_h2_v78_ls64_asm
_crt10_tab3_b164_d16_h2_v78_ls64_asm:
sub sp,sp,#160
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x4,x6,[sp,#96]
str x2,[sp,#112]
str xzr,[sp,#120]
cbz x3,L15
mov x29,x0
mov x27,x1
mov x28,x3
mov x30,x5
ldp x19,x20,[x7,#0]
ldr x21,[x7,#16]
L10:
mov x22,#0
L11:
mov x24,#0
mov x25,#0
mov x26,#0
add x14,x27,x22,lsl #3
ldr x15,[sp,#112]
mov x23,#10
L12:
ldr x0,[x14]
ldp x1,x2,[x15,#0]
ldp x3,x4,[x15,#16]
umulh x5,x0,x1
mul x6,x0,x3
umulh x7,x0,x3
mul x8,x0,x2
umulh x9,x0,x2
adds x5,x5,x8
adcs x6,x6,x9
mul x8,x0,x4
adc x7,x7,x8
adds x24,x24,x5
adcs x25,x25,x6
adc x26,x26,x7
add x14,x14,#64
add x15,x15,#32
subs x23,x23,#1
b.ne L12
extr x0,x25,x24,#28
extr x1,x26,x25,#28
lsr x2,x26,#28
ubfx x16,x24,#24,#4
ldr x3,[sp,#104]
mov x23,#1
cmp x16,#15
b.ne L13
ldr x17,[sp,#96]
cbz x17,L13
mov x23,#2
L13:
lsr x4,x0,#16
ldr x5,[x19,x4,lsl #3]
ubfx x4,x1,#0,#48
ldr x6,[x20,x4,lsl #3]
eor x5,x5,x6
extr x4,x2,x1,#48
ldr x6,[x21,x4,lsl #3]
eor x5,x5,x6
eor x5,x5,x0
and x6,x5,#0xffff
add x17,x29,x6,lsl #4
ldp x12,x7,[x17]
eor x8,x5,x7
orr x9,x2,x30,lsl #36
extr x10,x3,x30,#28
stp x8,x1,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x17]
ldr x12,[sp,#120]
add x12,x12,#1
str x12,[sp,#120]
subs x23,x23,#1
b.eq L14
adds x0,x0,#1
adcs x1,x1,xzr
adc x2,x2,xzr
ubfx x2,x2,#0,#36
b L13
L14:
adds x30,x30,#1
adc x3,x3,xzr
str x3,[sp,#104]
add x22,x22,#1
cmp x22,#8
b.ne L11
add x27,x27,#640
subs x28,x28,#1
b.ne L10
L15:
ldr x0,[sp,#120]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#160
ret
