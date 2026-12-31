// Track W56 fp381_eval11_v110_ls64.s: E13 (A0/B0_sum reuse) + E16 (c10@sp+1024) + E17 (s_cbf_head live T) = -33 Ir vs W54.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro e11_s12_200
subs x20,x20,x0
sbcs x21,x21,x1
sbcs x22,x22,x2
sbcs x23,x23,x3
sbcs x24,x24,x4
sbcs x25,x25,x5
sbcs x26,x26,x6
sbcs x27,x27,x7
sbcs x12,x12,x8
sbcs x13,x13,x9
sbcs x14,x14,x28
sbc x15,x15,x29
.endm
.macro e11_a12_200
adds x20,x20,x0
adcs x21,x21,x1
adcs x22,x22,x2
adcs x23,x23,x3
adcs x24,x24,x4
adcs x25,x25,x5
adcs x26,x26,x6
adcs x27,x27,x7
adcs x12,x12,x8
adcs x13,x13,x9
adcs x14,x14,x28
adc x15,x15,x29
.endm
.macro e11_s12_020
subs x20,x0,x20
sbcs x21,x1,x21
sbcs x22,x2,x22
sbcs x23,x3,x23
sbcs x24,x4,x24
sbcs x25,x5,x25
sbcs x26,x6,x26
sbcs x27,x7,x27
sbcs x12,x8,x12
sbcs x13,x9,x13
sbcs x14,x10,x14
sbc x15,x11,x15
.endm
.macro e11_s12_l16
subs x20,x20,x0
sbcs x21,x21,x1
sbcs x22,x22,x2
sbcs x23,x23,x3
sbcs x24,x24,x4
sbcs x25,x25,x5
sbcs x26,x26,x6
sbcs x27,x27,x7
sbcs x28,x28,x8
sbcs x29,x29,x9
sbcs x30,x30,x10
sbc x15,x15,x11
.endm
.macro e11_s12_02b
subs x0,x20,x0
sbcs x1,x21,x1
sbcs x2,x22,x2
sbcs x3,x23,x3
sbcs x4,x24,x4
sbcs x5,x25,x5
sbcs x6,x26,x6
sbcs x7,x27,x7
sbcs x8,x28,x8
sbcs x9,x29,x9
sbcs x10,x30,x10
sbc x11,x15,x11
.endm
.macro e11_a12_02b
adds x0,x0,x20
adcs x1,x1,x21
adcs x2,x2,x22
adcs x3,x3,x23
adcs x4,x4,x24
adcs x5,x5,x25
adcs x6,x6,x26
adcs x7,x7,x27
adcs x8,x8,x28
adcs x9,x9,x29
adcs x10,x10,x30
adc x11,x11,x15
.endm
.macro e11_s12_02c
subs x0,x0,x20
sbcs x1,x1,x21
sbcs x2,x2,x22
sbcs x3,x3,x23
sbcs x4,x4,x24
sbcs x5,x5,x25
sbcs x6,x6,x26
sbcs x7,x7,x27
sbcs x8,x8,x28
sbcs x9,x9,x29
sbcs x10,x10,x30
sbc x11,x11,x15
.endm
.macro e11_div5_12
mov x13,#5
mul x0,x0,x14
umulh x16,x0,x13
subs x1,x1,x16
mul x1,x1,x14
umulh x16,x1,x13
sbcs x2,x2,x16
mul x2,x2,x14
umulh x16,x2,x13
sbcs x3,x3,x16
mul x3,x3,x14
umulh x16,x3,x13
sbcs x4,x4,x16
mul x4,x4,x14
umulh x16,x4,x13
sbcs x5,x5,x16
mul x5,x5,x14
umulh x16,x5,x13
sbcs x6,x6,x16
mul x6,x6,x14
umulh x16,x6,x13
sbcs x7,x7,x16
mul x7,x7,x14
umulh x16,x7,x13
sbcs x8,x8,x16
mul x8,x8,x14
umulh x16,x8,x13
sbcs x9,x9,x16
mul x9,x9,x14
umulh x16,x9,x13
sbcs x10,x10,x16
mul x10,x10,x14
umulh x16,x10,x13
sbc x11,x11,x16
mul x11,x11,x14
.endm
.macro e11_fsub6_x10
subs x6,x6,x10
sbcs x7,x7,x11
sbcs x8,x8,x12
sbcs x9,x9,x13
sbcs x28,x28,x14
sbcs x29,x29,x15
sbc x17,x17,xzr
.endm
.macro e11_fsub6_x20
subs x6,x6,x20
sbcs x7,x7,x21
sbcs x8,x8,x22
sbcs x9,x9,x23
sbcs x28,x28,x24
sbcs x29,x29,x25
sbc x17,x17,xzr
.endm
.macro e11_fadd6_x10
adds x6,x6,x10
adcs x7,x7,x11
adcs x8,x8,x12
adcs x9,x9,x13
adcs x28,x28,x14
adcs x29,x29,x15
adc x17,x17,xzr
.endm
.macro e11_fadd6_x20
adds x6,x6,x20
adcs x7,x7,x21
adcs x8,x8,x22
adcs x9,x9,x23
adcs x28,x28,x24
adcs x29,x29,x25
adc x17,x17,xzr
.endm
.macro e11_a6_20
adds x20,x20,x0
adcs x21,x21,x1
adcs x22,x22,x2
adcs x23,x23,x3
adcs x24,x24,x4
adc x25,x25,x5
.endm
.macro e11_a6_10
adds x10,x10,x0
adcs x11,x11,x1
adcs x12,x12,x2
adcs x13,x13,x3
adcs x14,x14,x4
adc x15,x15,x5
.endm
.macro e11_s6_20
subs x20,x20,x0
sbcs x21,x21,x1
sbcs x22,x22,x2
sbcs x23,x23,x3
sbcs x24,x24,x4
sbcs x25,x25,x5
.endm
.macro e11_s6_10
subs x10,x10,x0
sbcs x11,x11,x1
sbcs x12,x12,x2
sbcs x13,x13,x3
sbcs x14,x14,x4
sbcs x15,x15,x5
.endm
.macro e11_a12_20s
adds x0,x20,x0
adcs x1,x21,x1
adcs x2,x22,x2
adcs x3,x23,x3
adcs x4,x24,x4
adcs x5,x25,x5
adcs x6,x26,x6
adcs x7,x27,x7
adcs x8,x12,x8
adcs x9,x13,x9
adcs x28,x14,x28
adc x29,x15,x29
.endm
.macro e11_ldsp_12
ld64b x20,[sp]
ldp x12,x13,[sp,#64]
ldp x14,x15,[sp,#80]
.endm
.macro e11_stsp_12
st64b x0,[sp]
stp x8,x9,[sp,#64]
stp x28,x29,[sp,#80]
.endm
.macro e11_shr1_12
extr x0,x1,x0,#1
extr x1,x2,x1,#1
extr x2,x3,x2,#1
extr x3,x4,x3,#1
extr x4,x5,x4,#1
extr x5,x6,x5,#1
extr x6,x7,x6,#1
extr x7,x8,x7,#1
extr x8,x9,x8,#1
extr x9,x10,x9,#1
extr x10,x11,x10,#1
.endm
.macro e11_mul6x6
mul x0,x20,x10
umulh x1,x20,x10
mul x17,x20,x11
umulh x2,x20,x11
adds x1,x1,x17
mul x17,x20,x12
umulh x3,x20,x12
adcs x2,x2,x17
mul x17,x20,x13
umulh x4,x20,x13
adcs x3,x3,x17
mul x17,x20,x14
umulh x5,x20,x14
adcs x4,x4,x17
mul x17,x20,x15
umulh x6,x20,x15
adcs x5,x5,x17
adc x6,x6,xzr
mul x17,x21,x10
adds x1,x1,x17
mul x17,x21,x11
adcs x2,x2,x17
mul x17,x21,x12
adcs x3,x3,x17
mul x17,x21,x13
adcs x4,x4,x17
mul x17,x21,x14
adcs x5,x5,x17
mul x17,x21,x15
adcs x6,x6,x17
adc x7,xzr,xzr
umulh x17,x21,x10
adds x2,x2,x17
umulh x17,x21,x11
adcs x3,x3,x17
umulh x17,x21,x12
adcs x4,x4,x17
umulh x17,x21,x13
adcs x5,x5,x17
umulh x17,x21,x14
adcs x6,x6,x17
umulh x17,x21,x15
adc x7,x7,x17
mul x17,x22,x10
adds x2,x2,x17
mul x17,x22,x11
adcs x3,x3,x17
mul x17,x22,x12
adcs x4,x4,x17
mul x17,x22,x13
adcs x5,x5,x17
mul x17,x22,x14
adcs x6,x6,x17
mul x17,x22,x15
adcs x7,x7,x17
adc x8,xzr,xzr
umulh x17,x22,x10
adds x3,x3,x17
umulh x17,x22,x11
adcs x4,x4,x17
umulh x17,x22,x12
adcs x5,x5,x17
umulh x17,x22,x13
adcs x6,x6,x17
umulh x17,x22,x14
adcs x7,x7,x17
umulh x17,x22,x15
adc x8,x8,x17
mul x17,x23,x10
adds x3,x3,x17
mul x17,x23,x11
adcs x4,x4,x17
mul x17,x23,x12
adcs x5,x5,x17
mul x17,x23,x13
adcs x6,x6,x17
mul x17,x23,x14
adcs x7,x7,x17
mul x17,x23,x15
adcs x8,x8,x17
adc x9,xzr,xzr
umulh x17,x23,x10
adds x4,x4,x17
umulh x17,x23,x11
adcs x5,x5,x17
umulh x17,x23,x12
adcs x6,x6,x17
umulh x17,x23,x13
adcs x7,x7,x17
umulh x17,x23,x14
adcs x8,x8,x17
umulh x17,x23,x15
adc x9,x9,x17
mul x17,x24,x10
adds x4,x4,x17
mul x17,x24,x11
adcs x5,x5,x17
mul x17,x24,x12
adcs x6,x6,x17
mul x17,x24,x13
adcs x7,x7,x17
mul x17,x24,x14
adcs x8,x8,x17
mul x17,x24,x15
adcs x9,x9,x17
adc x28,xzr,xzr
umulh x17,x24,x10
adds x5,x5,x17
umulh x17,x24,x11
adcs x6,x6,x17
umulh x17,x24,x12
adcs x7,x7,x17
umulh x17,x24,x13
adcs x8,x8,x17
umulh x17,x24,x14
adcs x9,x9,x17
umulh x17,x24,x15
adc x28,x28,x17
mul x17,x25,x10
adds x5,x5,x17
mul x17,x25,x11
adcs x6,x6,x17
mul x17,x25,x12
adcs x7,x7,x17
mul x17,x25,x13
adcs x8,x8,x17
mul x17,x25,x14
adcs x9,x9,x17
mul x17,x25,x15
adcs x28,x28,x17
adc x29,xzr,xzr
umulh x17,x25,x10
adds x6,x6,x17
umulh x17,x25,x11
adcs x7,x7,x17
umulh x17,x25,x12
adcs x8,x8,x17
umulh x17,x25,x13
adcs x9,x9,x17
umulh x17,x25,x14
adcs x28,x28,x17
umulh x17,x25,x15
adc x29,x29,x17
.endm
.macro e11_ool_a tag
LP_\tag:
cbz x26,LD_\tag
e11_fadd6_x10
b LD_\tag
.endm
.macro e11_ool_b tag
LP_\tag:
cbz x16,LD_\tag
e11_fadd6_x20
b LD_\tag
.endm
.macro e11_red7x50
extr x16,x7,x6,#34
ubfx x16,x16,#0,#50
extr x6,x6,x5,#51
ubfx x6,x6,#0,#47
ubfx x5,x5,#0,#51
add x16,x20,x16,lsl #6
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
extr x7,x17,x7,#20
ubfx x7,x7,#0,#50
add x7,x21,x7,lsl #6
ld64b x8,[x7]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
ubfx x7,x17,#6,#50
add x7,x22,x7,lsl #6
ld64b x8,[x7]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
extr x7,x27,x17,#56
ubfx x7,x7,#0,#50
add x7,x23,x7,lsl #6
ld64b x8,[x7]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
extr x17,x28,x27,#42
ubfx x17,x17,#0,#50
add x17,x24,x17,lsl #6
ld64b x8,[x17]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
extr x17,x30,x28,#28
ubfx x17,x17,#0,#50
add x17,x25,x17,lsl #6
ld64b x8,[x17]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
lsr x17,x30,#14
add x17,x26,x17,lsl #6
ld64b x8,[x17]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
add x17,x6,x5,lsr #51
ubfx x5,x5,#0,#51
add x17,x29,x17,lsl #6
ld64b x8,[x17]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
.endm
.macro e11_eval_l23
add x16,x19,#128
ld64b x0,[x16]
add x16,x19,#640
ld64b x8,[x16]
adds x20,x0,x8
adcs x21,x1,x9
adcs x22,x2,x10
adcs x23,x3,x11
adcs x24,x4,x12
adc x25,x5,x13
extr x13,x13,x12,#62
extr x12,x12,x11,#62
extr x11,x11,x10,#62
extr x10,x10,x9,#62
extr x9,x9,x8,#62
lsl x8,x8,#2
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbcs x5,x13,x5
sbc x6,xzr,xzr
st64b x0,[x17]
add x16,x19,#384
ld64b x0,[x16]
adds x8,x20,x0
adcs x9,x21,x1
adcs x10,x22,x2
adcs x11,x23,x3
adcs x12,x24,x4
adc x13,x25,x5
st64b x8,[sp]
e11_s6_20
sbc x26,xzr,xzr
st64b x20,[x28]
extr x5,x5,x4,#63
extr x4,x4,x3,#63
extr x3,x3,x2,#63
extr x2,x2,x1,#63
extr x1,x1,x0,#63
lsl x0,x0,#1
st64b x0,[x29]
add x16,x19,#192
ld64b x0,[x16]
add x16,x19,#704
ld64b x8,[x16]
adds x20,x0,x8
adcs x21,x1,x9
adcs x22,x2,x10
adcs x23,x3,x11
adcs x24,x4,x12
adc x25,x5,x13
extr x13,x13,x12,#62
extr x12,x12,x11,#62
extr x11,x11,x10,#62
extr x10,x10,x9,#62
extr x9,x9,x8,#62
lsl x8,x8,#2
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbcs x5,x13,x5
sbc x6,xzr,xzr
st64b x0,[x30]
add x16,x19,#448
ld64b x0,[x16]
adds x8,x20,x0
adcs x9,x21,x1
adcs x10,x22,x2
adcs x11,x23,x3
adcs x12,x24,x4
adc x13,x25,x5
add x16,sp,#2560
st64b x8,[x16]
e11_s6_20
sbc x26,xzr,xzr
add x16,sp,#2624
st64b x20,[x16]
extr x5,x5,x4,#63
extr x4,x4,x3,#63
extr x3,x3,x2,#63
extr x2,x2,x1,#63
extr x1,x1,x0,#63
lsl x0,x0,#1
ld64b x20,[x17]
subs x8,x20,x0
sbcs x9,x21,x1
sbcs x10,x22,x2
sbcs x11,x23,x3
sbcs x12,x24,x4
sbcs x13,x25,x5
sbc x14,x26,xzr
st64b x8,[x17]
adds x8,x20,x0
adcs x9,x21,x1
adcs x10,x22,x2
adcs x11,x23,x3
adcs x12,x24,x4
adcs x13,x25,x5
adc x14,x26,xzr
add x16,sp,#2688
st64b x8,[x16]
ld64b x20,[x30]
ld64b x0,[x29]
subs x8,x20,x0
sbcs x9,x21,x1
sbcs x10,x22,x2
sbcs x11,x23,x3
sbcs x12,x24,x4
sbcs x13,x25,x5
sbc x14,x26,xzr
st64b x8,[x29]
adds x20,x20,x0
adcs x21,x21,x1
adcs x22,x22,x2
adcs x23,x23,x3
adcs x24,x24,x4
adcs x25,x25,x5
adc x26,x26,xzr
ld64b x8,[x17]
adds x0,x8,x20
adcs x1,x9,x21
adcs x2,x10,x22
adcs x3,x11,x23
adcs x4,x12,x24
adcs x5,x13,x25
adc x6,x14,x26
st64b x0,[x17]
subs x0,x20,x8
sbcs x1,x21,x9
sbcs x2,x22,x10
sbcs x3,x23,x11
sbcs x4,x24,x12
sbcs x5,x25,x13
sbc x6,x26,x14
add x16,sp,#2752
st64b x0,[x16]
add x16,sp,#2688
ld64b x20,[x16]
ld64b x8,[x29]
subs x0,x20,x8
sbcs x1,x21,x9
sbcs x2,x22,x10
sbcs x3,x23,x11
sbcs x4,x24,x12
sbcs x5,x25,x13
sbc x6,x26,x14
st64b x0,[x29]
adds x0,x20,x8
adcs x1,x21,x9
adcs x2,x22,x10
adcs x3,x23,x11
adcs x4,x24,x12
adcs x5,x25,x13
adc x6,x26,x14
st64b x0,[x16]
ld64b x0,[x19]
add x16,x19,#512
ld64b x8,[x16]
adds x20,x0,x8
adcs x21,x1,x9
adcs x22,x2,x10
adcs x23,x3,x11
adcs x24,x4,x12
adc x25,x5,x13
extr x13,x13,x12,#62
extr x12,x12,x11,#62
extr x11,x11,x10,#62
extr x10,x10,x9,#62
extr x9,x9,x8,#62
lsl x8,x8,#2
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbcs x5,x13,x5
sbc x6,xzr,xzr
add x16,sp,#2816
st64b x0,[x16]
add x16,x19,#256
ld64b x0,[x16]
adds x8,x20,x0
adcs x9,x21,x1
adcs x10,x22,x2
adcs x11,x23,x3
adcs x12,x24,x4
adc x13,x25,x5
e11_s6_20
sbc x26,xzr,xzr
ld64b x0,[sp]
adds x0,x8,x0
adcs x1,x9,x1
adcs x2,x10,x2
adcs x3,x11,x3
adcs x4,x12,x4
adc x5,x13,x5
st64b x0,[x30]
ld64b x0,[sp]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbcs x5,x13,x5
sbc x6,xzr,xzr
add x16,x30,#128
st64b x0,[x16]
add x16,sp,#2624
ld64b x8,[x16]
adds x0,x20,x8
adcs x1,x21,x9
adcs x2,x22,x10
adcs x3,x23,x11
adcs x4,x24,x12
adcs x5,x25,x13
adc x6,x26,x14
add x16,x30,#384
st64b x0,[x16]
subs x0,x20,x8
sbcs x1,x21,x9
sbcs x2,x22,x10
sbcs x3,x23,x11
sbcs x4,x24,x12
sbcs x5,x25,x13
sbc x6,x26,x14
add x16,x30,#256
st64b x0,[x16]
add x16,x19,#64
ld64b x0,[x16]
add x16,x19,#576
ld64b x8,[x16]
adds x20,x0,x8
adcs x21,x1,x9
adcs x22,x2,x10
adcs x23,x3,x11
adcs x24,x4,x12
adc x25,x5,x13
extr x13,x13,x12,#62
extr x12,x12,x11,#62
extr x11,x11,x10,#62
extr x10,x10,x9,#62
extr x9,x9,x8,#62
lsl x8,x8,#2
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbcs x5,x13,x5
sbc x6,xzr,xzr
st64b x0,[sp]
add x16,x19,#320
ld64b x0,[x16]
adds x8,x20,x0
adcs x9,x21,x1
adcs x10,x22,x2
adcs x11,x23,x3
adcs x12,x24,x4
adc x13,x25,x5
e11_s6_20
sbc x26,xzr,xzr
add x15,sp,#2560
ld64b x0,[x15]
adds x0,x8,x0
adcs x1,x9,x1
adcs x2,x10,x2
adcs x3,x11,x3
adcs x4,x12,x4
adc x5,x13,x5
add x16,x30,#64
st64b x0,[x16]
ld64b x0,[x15]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbcs x5,x13,x5
sbc x6,xzr,xzr
add x16,x30,#192
st64b x0,[x16]
ld64b x8,[x28]
adds x0,x20,x8
adcs x1,x21,x9
adcs x2,x22,x10
adcs x3,x23,x11
adcs x4,x24,x12
adcs x5,x25,x13
adc x6,x26,x14
add x16,x30,#320
st64b x0,[x16]
subs x0,x20,x8
sbcs x1,x21,x9
sbcs x2,x22,x10
sbcs x3,x23,x11
sbcs x4,x24,x12
sbcs x5,x25,x13
sbc x6,x26,x14
add x16,x30,#448
st64b x0,[x16]
add x16,x19,#320
ld64b x8,[x16]
extr x13,x13,x12,#63
extr x12,x12,x11,#63
extr x11,x11,x10,#63
extr x10,x10,x9,#63
extr x9,x9,x8,#63
lsl x8,x8,#1
add x16,sp,#2816
ld64b x20,[x16]
subs x0,x20,x8
sbcs x1,x21,x9
sbcs x2,x22,x10
sbcs x3,x23,x11
sbcs x4,x24,x12
sbcs x5,x25,x13
sbc x6,x26,xzr
adds x20,x20,x8
adcs x21,x21,x9
adcs x22,x22,x10
adcs x23,x23,x11
adcs x24,x24,x12
adcs x25,x25,x13
adc x26,x26,xzr
ld64b x8,[x29]
adds x8,x20,x8
adcs x9,x21,x9
adcs x10,x22,x10
adcs x11,x23,x11
adcs x12,x24,x12
adcs x13,x25,x13
adc x14,x26,x14
add x16,x30,#512
st64b x8,[x16]
ld64b x8,[x29]
subs x8,x8,x20
sbcs x9,x9,x21
sbcs x10,x10,x22
sbcs x11,x11,x23
sbcs x12,x12,x24
sbcs x13,x13,x25
sbc x14,x14,x26
add x16,x30,#640
st64b x8,[x16]
ld64b x8,[x17]
adds x20,x0,x8
adcs x21,x1,x9
adcs x22,x2,x10
adcs x23,x3,x11
adcs x24,x4,x12
adcs x25,x5,x13
adc x26,x6,x14
add x16,x30,#768
st64b x20,[x16]
subs x20,x0,x8
sbcs x21,x1,x9
sbcs x22,x2,x10
sbcs x23,x3,x11
sbcs x24,x4,x12
sbcs x25,x5,x13
sbc x26,x6,x14
add x16,x30,#896
st64b x20,[x16]
add x16,x19,#256
ld64b x8,[x16]
extr x13,x13,x12,#63
extr x12,x12,x11,#63
extr x11,x11,x10,#63
extr x10,x10,x9,#63
extr x9,x9,x8,#63
lsl x8,x8,#1
ld64b x20,[sp]
adds x0,x20,x8
adcs x1,x21,x9
adcs x2,x22,x10
adcs x3,x23,x11
adcs x4,x24,x12
adcs x5,x25,x13
adc x6,x26,xzr
subs x20,x20,x8
sbcs x21,x21,x9
sbcs x22,x22,x10
sbcs x23,x23,x11
sbcs x24,x24,x12
sbcs x25,x25,x13
sbc x26,x26,xzr
add x27,sp,#2688
ld64b x8,[x27]
adds x8,x20,x8
adcs x9,x21,x9
adcs x10,x22,x10
adcs x11,x23,x11
adcs x12,x24,x12
adcs x13,x25,x13
adc x14,x26,x14
add x16,x30,#576
st64b x8,[x16]
ld64b x8,[x27]
subs x8,x8,x20
sbcs x9,x9,x21
sbcs x10,x10,x22
sbcs x11,x11,x23
sbcs x12,x12,x24
sbcs x13,x13,x25
sbc x14,x14,x26
add x16,x30,#704
st64b x8,[x16]
add x16,sp,#2752
ld64b x8,[x16]
adds x20,x0,x8
adcs x21,x1,x9
adcs x22,x2,x10
adcs x23,x3,x11
adcs x24,x4,x12
adcs x25,x5,x13
adc x26,x6,x14
add x16,x30,#832
st64b x20,[x16]
subs x20,x0,x8
sbcs x21,x1,x9
sbcs x22,x2,x10
sbcs x23,x3,x11
sbcs x24,x4,x12
sbcs x25,x5,x13
sbc x26,x6,x14
add x16,x30,#960
st64b x20,[x16]
.endm
.macro e11_u12fix_26_16 id
cbz x26,LU1_\id
subs x6,x6,x10
sbcs x7,x7,x11
sbcs x8,x8,x12
sbcs x9,x9,x13
sbcs x28,x28,x14
sbc x29,x29,x15
LU1_\id:
cbz x16,LU2_\id
subs x6,x6,x20
sbcs x7,x7,x21
sbcs x8,x8,x22
sbcs x9,x9,x23
sbcs x28,x28,x24
sbc x29,x29,x25
LU2_\id:
.endm
.macro e11_signed_combine
ld64b x20,[sp]
ldp x10,x11,[sp,#64]
ldp x12,x13,[sp,#80]
ldr x14,[sp,#96]
e11_s6_20
sbcs x26,x26,x6
sbcs x27,x27,x7
sbcs x10,x10,x8
sbcs x11,x11,x9
sbcs x12,x12,x28
sbcs x13,x13,x29
sbc x14,x14,x17
st64b x20,[x16]
add x20,x16,#64
st64b x10,[x20]
ld64b x20,[sp]
ldp x10,x11,[sp,#64]
ldp x12,x13,[sp,#80]
ldr x14,[sp,#96]
adds x20,x20,x0
adcs x21,x21,x1
adcs x22,x22,x2
adcs x23,x23,x3
adcs x24,x24,x4
adcs x25,x25,x5
adcs x26,x26,x6
adcs x27,x27,x7
adcs x10,x10,x8
adcs x11,x11,x9
adcs x12,x12,x28
adcs x13,x13,x29
adc x14,x14,x17
add x15,sp,#128
ld64b x0,[x15]
ldp x8,x9,[sp,#192]
ldp x28,x29,[sp,#208]
ldr x17,[sp,#224]
e11_s6_20
sbcs x26,x26,x6
sbcs x27,x27,x7
sbcs x10,x10,x8
sbcs x11,x11,x9
sbcs x12,x12,x28
sbcs x13,x13,x29
sbc x14,x14,x17
add x16,x16,#128
st64b x20,[x16]
add x20,x16,#64
st64b x10,[x20]
.endm
.macro e11_12l_combine
e11_ldsp_12
e11_s12_200
st64b x20,[x16]
stp x12,x13,[x16,#64]
stp x14,x15,[x16,#80]
e11_ldsp_12
e11_a12_200
add x11,sp,#128
ld64b x0,[x11]
ldp x8,x9,[sp,#192]
ldp x10,x11,[sp,#208]
e11_s6_20
sbcs x26,x26,x6
sbcs x27,x27,x7
sbcs x12,x12,x8
sbcs x13,x13,x9
sbcs x14,x14,x10
sbc x15,x15,x11
add x16,x16,#128
st64b x20,[x16]
stp x12,x13,[x16,#64]
stp x14,x15,[x16,#80]
.endm
.macro e11_l20_3m
ld64b x10,[x20]
ld64b x20,[x28]
e11_mul6x6
e11_stsp_12
ld64b x0,[x19]
e11_a6_20
ld64b x0,[x30]
e11_a6_10
e11_mul6x6
add x16,sp,#128
st64b x0,[x16]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
.endm
.macro e11_l20_3m_c0
ld64b x10,[x20]
ld64b x20,[x28]
e11_mul6x6
e11_stsp_12
ld64b x0,[x19]
e11_a6_20
ld64b x0,[x30]
e11_a6_10
add x16,sp,#2560
st64b x20,[x16]
add x16,sp,#2624
st64b x10,[x16]
e11_mul6x6
add x16,sp,#128
st64b x0,[x16]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
.endm
.macro e11_l20_3m_c1a
ld64b x10,[x20]
ld64b x20,[x28]
e11_mul6x6
e11_stsp_12
add x16,sp,#2560
ld64b x20,[x16]
ld64b x0,[x30]
e11_a6_10
e11_mul6x6
add x16,sp,#2944
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x28,x29,[x16,#80]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
add x16,sp,#2688
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x28,x29,[x16,#80]
.endm
.macro e11_l20_3m_c1b
ld64b x10,[x27]
ld64b x20,[x28]
e11_mul6x6
e11_ldsp_12
e11_a12_20s
e11_stsp_12
sub x16,x19,#64
ld64b x20,[x16]
ld64b x0,[x19]
e11_a6_20
add x28,sp,#2624
ld64b x10,[x28]
e11_mul6x6
add x16,sp,#2944
ld64b x20,[x16]
ldp x12,x13,[x16,#64]
ldp x14,x15,[x16,#80]
e11_a12_20s
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x28,x29,[x16,#80]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
.endm
.macro e11_noop
.endm
.macro e11_eval_a_raw
mov x19,x1
add x30,sp,#512
add x17,sp,#64
add x28,sp,#128
add x29,sp,#192
e11_eval_l23
.endm
.macro e11_eval_b_raw
ldr x19,[sp,#376]
add x30,sp,#1536
e11_eval_l23
.endm
.macro e11_p19_sp osp, opa
add x19,sp,#\osp
.endm
.macro e11_p19_pa osp, opa
ldr x19,[sp,#368]
add x19,x19,#\opa
.endm
.macro e11_p30_sp osp, opb
add x30,sp,#\osp
.endm
.macro e11_p30_pb osp, opb
ldr x30,[sp,#376]
add x30,x30,#\opb
.endm
.macro e11_ld_p48 base, r0, r1, r2, r3, r4, r5, o0, o1, o2
ldp \r0,\r1,[\base,#\o0]
ldp \r2,\r3,[\base,#\o1]
ldp \r4,\r5,[\base,#\o2]
.endm
.macro e11_ld20_a_raw off
add x16,x19,#\off
ld64b x20,[x16]
.endm
.macro e11_ld20_a_raw0 off
ld64b x20,[x19]
.endm
.macro e11_ld0_a_raw off
add x16,x19,#\off
ld64b x0,[x16]
.endm
.macro e11_ld20_a_48 o0, o1, o2
e11_ld_p48 x19, x20, x21, x22, x23, x24, x25, \o0, \o1, \o2
.endm
.macro e11_ld0_a_48 o0, o1, o2
e11_ld_p48 x19, x0, x1, x2, x3, x4, x5, \o0, \o1, \o2
.endm
.macro e11_ld10_b_48 o0, o1, o2
e11_ld_p48 x30, x10, x11, x12, x13, x14, x15, \o0, \o1, \o2
.endm
.macro e11_ld0_b_48 o0, o1, o2
e11_ld_p48 x30, x0, x1, x2, x3, x4, x5, \o0, \o1, \o2
.endm
.macro e11_c1_fin
add x19,sp,#2816
sub x16,x19,#128
ld64b x20,[x16]
ldp x12,x13,[x16,#64]
ldp x14,x15,[x16,#80]
adds x0,x0,x20
adcs x1,x1,x21
adcs x2,x2,x22
adcs x3,x3,x23
adcs x4,x4,x24
adcs x5,x5,x25
adcs x6,x6,x26
adcs x7,x7,x27
adcs x8,x8,x12
adcs x9,x9,x13
adcs x28,x28,x14
adc x29,x29,x15
e11_ldsp_12
e11_s12_200
st64b x20,[x19]
stp x12,x13,[x19,#64]
stp x14,x15,[x19,#80]
e11_ldsp_12
e11_a12_200
add x16,x19,#128
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
e11_s12_020
st64b x20,[x16]
stp x12,x13,[x16,#64]
stp x14,x15,[x16,#80]
.endm
.macro e11_c015_raw
ldp x28,x20,[sp,#368]
add x19,x28,#64
add x30,x20,#64
e11_l20_3m_c0
add x19,sp,#3072
e11_l20_glue
ldp x28,x20,[sp,#368]
add x20,x20,#128
add x19,x28,#64
add x30,x20,#64
e11_l20_3m_c1a
add x28,x19,#64
sub x27,x30,#192
add x19,x28,#64
add x30,x27,#64
e11_l20_3m_c1b
e11_c1_fin
ldp x28,x20,[sp,#368]
add x28,x28,#640
add x20,x20,#640
add x19,x28,#64
add x30,x20,#64
e11_l20_3m
add x19,sp,#1024
e11_l20_glue
.endm
.macro e11_add12_sp
e11_ldsp_12
e11_a12_20s
.endm
.macro e11_c015_p la0, la1, la1_20, la2, la3, la3_20, la5r, la5i, la5i_20
ldp x19,x30,[sp,#368]
e11_ld10_b_48 96, 112, 128
\la0
e11_mul6x6
e11_stsp_12
\la1
e11_a6_20
e11_ld0_b_48 144, 160, 176
e11_a6_10
add x16,sp,#2560
st64b x20,[x16]
add x16,sp,#2624
st64b x10,[x16]
e11_mul6x6
add x16,sp,#128
st64b x0,[x16]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
\la1_20
e11_ld10_b_48 144, 160, 176
e11_mul6x6
add x19,sp,#3072
e11_l20_glue
ldp x19,x30,[sp,#368]
e11_ld10_b_48 192, 208, 224
\la0
e11_mul6x6
e11_stsp_12
add x16,sp,#2560
ld64b x20,[x16]
e11_ld0_b_48 240, 256, 272
e11_a6_10
e11_mul6x6
add x16,sp,#2944
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x28,x29,[x16,#80]
\la1_20
e11_ld10_b_48 240, 256, 272
e11_mul6x6
add x16,sp,#2688
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x28,x29,[x16,#80]
e11_ld10_b_48 96, 112, 128
\la2
e11_mul6x6
e11_add12_sp
e11_stsp_12
\la2
\la3
e11_a6_20
add x27,sp,#2624
ld64b x10,[x27]
e11_mul6x6
add x16,sp,#2944
ld64b x20,[x16]
ldp x12,x13,[x16,#64]
ldp x14,x15,[x16,#80]
e11_a12_20s
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x28,x29,[x16,#80]
ldr x30,[sp,#376]
\la3_20
e11_ld10_b_48 144, 160, 176
e11_mul6x6
e11_c1_fin
ldp x19,x30,[sp,#368]
e11_ld10_b_48 288, 304, 320
\la5r
e11_mul6x6
e11_stsp_12
\la5i
e11_a6_20
e11_ld0_b_48 336, 352, 368
e11_a6_10
e11_mul6x6
add x16,sp,#128
st64b x0,[x16]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
\la5i_20
e11_ld10_b_48 336, 352, 368
e11_mul6x6
add x19,sp,#1024
e11_l20_glue
.endm
.macro e11_a0_r
e11_ld20_a_raw0 0
.endm
.macro e11_a1_r
e11_ld0_a_raw 64
.endm
.macro e11_a1_r20
e11_ld20_a_raw 64
.endm
.macro e11_a2_r
e11_ld20_a_raw 128
.endm
.macro e11_a3_r
e11_ld0_a_raw 192
.endm
.macro e11_a3_r20
e11_ld20_a_raw 192
.endm
.macro e11_a5r_r
e11_ld20_a_raw 640
.endm
.macro e11_a5i_r
e11_ld0_a_raw 704
.endm
.macro e11_a5i_r20
e11_ld20_a_raw 704
.endm
.macro e11_a0_p
e11_ld20_a_48 96, 112, 128
.endm
.macro e11_a1_p
e11_ld0_a_48 144, 160, 176
.endm
.macro e11_a2_p
e11_ld20_a_48 192, 208, 224
.endm
.macro e11_a3_p
e11_ld0_a_48 240, 256, 272
.endm
.macro e11_a3_p20
e11_ld20_a_48 240, 256, 272
.endm
.macro e11_a5r_p
e11_ld20_a_48 288, 304, 320
.endm
.macro e11_a5i_p
e11_ld0_a_48 336, 352, 368
.endm
.macro e11_a5i_p20
e11_ld20_a_48 336, 352, 368
.endm
.macro e11_a1_p20
e11_ld20_a_48 144, 160, 176
.endm
.macro e11_c015_preb
e11_c015_p e11_a0_r, e11_a1_r, e11_a1_r20, e11_a2_r, e11_a3_r, e11_a3_r20, e11_a5r_r, e11_a5i_r, e11_a5i_r20
.endm
.macro e11_c015_preab
e11_c015_p e11_a0_p, e11_a1_p, e11_a1_p20, e11_a2_p, e11_a3_p, e11_a3_p20, e11_a5r_p, e11_a5i_p, e11_a5i_p20
.endm
.macro e11_u0_ld_raw
add x19,sp,#512
add x30,sp,#1536
ld64b x20,[x19]
ld64b x10,[x30]
.endm
.macro e11_u0_ld_preb
add x19,sp,#512
ldr x30,[sp,#376]
ld64b x20,[x19]
e11_ld10_b_48 0, 16, 32
.endm
.macro e11_u0_ld_preab
ldp x19,x30,[sp,#368]
e11_ld20_a_48 0, 16, 32
e11_ld10_b_48 0, 16, 32
.endm
.macro e11_u0_i_raw
add x19,x19,#64
add x30,x30,#64
ld64b x0,[x19]
.endm
.macro e11_u0_i_preb
add x19,x19,#64
ld64b x0,[x19]
.endm
.macro e11_u0_i_preab
e11_ld0_a_48 48, 64, 80
.endm
.macro e11_u0_ib_raw
ld64b x0,[x30]
.endm
.macro e11_u0_ib_pre
e11_ld0_b_48 48, 64, 80
.endm
.macro e11_u0_m2_raw
ld64b x20,[x19]
ld64b x10,[x30]
.endm
.macro e11_u0_m2_preb
ld64b x20,[x19]
e11_ld10_b_48 48, 64, 80
.endm
.macro e11_u0_m2_preab
e11_ld20_a_48 48, 64, 80
e11_ld10_b_48 48, 64, 80
.endm
.macro e11_l20_glue
e11_ldsp_12
e11_s12_200
st64b x20,[x19]
stp x12,x13,[x19,#64]
stp x14,x15,[x19,#80]
e11_ldsp_12
e11_a12_200
add x16,sp,#128
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
e11_s12_020
add x16,x19,#128
st64b x20,[x16]
stp x12,x13,[x16,#64]
stp x14,x15,[x16,#80]
.endm
.macro e11_s_cbf_head
ld64b x20,[sp]
ldp x10,x11,[sp,#64]
ldp x12,x13,[sp,#80]
ldr x14,[sp,#96]
e11_s6_20
sbcs x26,x26,x6
sbcs x27,x27,x7
sbcs x10,x10,x8
sbcs x11,x11,x9
sbcs x12,x12,x28
sbcs x13,x13,x29
sbc x14,x14,x17
st64b x20,[x16]
add x20,x16,#64
st64b x10,[x20]
ld64b x20,[sp]
ldp x10,x11,[sp,#64]
ldp x12,x13,[sp,#80]
ldr x14,[sp,#96]
adds x20,x20,x0
adcs x21,x21,x1
adcs x22,x22,x2
adcs x23,x23,x3
adcs x24,x24,x4
adcs x25,x25,x5
adcs x26,x26,x6
adcs x27,x27,x7
adcs x10,x10,x8
adcs x11,x11,x9
adcs x12,x12,x28
adcs x13,x13,x29
adc x14,x14,x17
add x15,sp,#128
ld64b x0,[x15]
ldp x8,x9,[sp,#192]
ldp x15,x19,[sp,#208]
ldr x17,[sp,#224]
e11_s6_20
sbcs x26,x26,x6
sbcs x27,x27,x7
sbcs x28,x10,x8
sbcs x29,x11,x9
sbcs x30,x12,x15
sbcs x19,x13,x19
sbc x17,x14,x17
sub x16,x16,#128
ld64b x0,[x16]
add x16,x16,#64
ld64b x8,[x16]
subs x0,x0,x20
sbcs x1,x1,x21
sbcs x2,x2,x22
sbcs x3,x3,x23
sbcs x4,x4,x24
sbcs x5,x5,x25
sbcs x6,x6,x26
sbcs x7,x7,x27
sbcs x8,x8,x28
sbcs x9,x9,x29
sbcs x10,x10,x30
sbcs x11,x11,x19
sbc x12,x12,x17
st64b x0,[sp]
add x14,sp,#64
st64b x8,[x14]
ld64b x8,[x16]
sub x16,x16,#64
ld64b x0,[x16]
adds x0,x0,x20
adcs x1,x1,x21
adcs x2,x2,x22
adcs x3,x3,x23
adcs x4,x4,x24
adcs x5,x5,x25
adcs x6,x6,x26
adcs x7,x7,x27
adcs x8,x8,x28
adcs x9,x9,x29
adcs x10,x10,x30
adcs x11,x11,x19
adc x12,x12,x17
st64b x0,[x16]
add x14,x16,#64
st64b x8,[x14]
sub x16,x16,#128
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x19,[x16,#80]
ldr x17,[x16,#96]
add x16,x16,#256
ld64b x0,[x16]
add x16,x16,#64
ld64b x8,[x16]
adds x0,x20,x0
adcs x1,x21,x1
adcs x2,x22,x2
adcs x3,x23,x3
adcs x4,x24,x4
adcs x5,x25,x5
adcs x6,x26,x6
adcs x7,x27,x7
adcs x8,x28,x8
adcs x9,x29,x9
adcs x10,x30,x10
adcs x11,x19,x11
adc x12,x17,x12
sub x14,x16,#320
st64b x0,[x14]
add x14,x14,#64
st64b x8,[x14]
ld64b x8,[x16]
sub x16,x16,#64
ld64b x0,[x16]
subs x0,x20,x0
sbcs x1,x21,x1
sbcs x2,x22,x2
sbcs x3,x23,x3
sbcs x4,x24,x4
sbcs x5,x25,x5
sbcs x6,x26,x6
sbcs x7,x27,x7
sbcs x8,x28,x8
sbcs x9,x29,x9
sbcs x10,x30,x10
sbcs x11,x19,x11
sbc x12,x17,x12
st64b x0,[x16]
add x16,x16,#64
st64b x8,[x16]
ld64b x20,[sp]
ldp x28,x29,[sp,#64]
ldp x30,x19,[sp,#80]
ldr x17,[sp,#96]
.endm
.macro e11_s1_combine_and_bf
e11_s_cbf_head
subs x0,x20,x0
sbcs x1,x21,x1
sbcs x2,x22,x2
sbcs x3,x23,x3
sbcs x4,x24,x4
sbcs x5,x25,x5
sbcs x6,x26,x6
sbcs x7,x27,x7
sbcs x8,x28,x8
sbcs x9,x29,x9
sbcs x10,x30,x10
sbcs x11,x19,x11
sbc x12,x17,x12
add x14,x16,#64
st64b x0,[x14]
add x14,x14,#64
st64b x8,[x14]
ld64b x8,[x16]
sub x16,x16,#64
ld64b x0,[x16]
adds x0,x0,x20
adcs x1,x1,x21
adcs x2,x2,x22
adcs x3,x3,x23
adcs x4,x4,x24
adcs x5,x5,x25
adcs x6,x6,x26
adcs x7,x7,x27
adcs x8,x8,x28
adcs x9,x9,x29
adcs x10,x10,x30
adcs x11,x11,x19
adc x12,x12,x17
st64b x0,[x16]
add x14,x16,#64
st64b x8,[x14]
.endm
.macro e11_s3_combine_and_bf
e11_s_cbf_head
adds x0,x0,x20
adcs x1,x1,x21
adcs x2,x2,x22
adcs x3,x3,x23
adcs x4,x4,x24
adcs x5,x5,x25
adcs x6,x6,x26
adcs x7,x7,x27
adcs x8,x8,x28
adcs x9,x9,x29
adcs x10,x10,x30
adcs x11,x11,x19
adc x12,x12,x17
add x14,x16,#64
st64b x0,[x14]
add x14,x14,#64
st64b x8,[x14]
ld64b x8,[x16]
sub x16,x16,#64
ld64b x0,[x16]
subs x0,x0,x20
sbcs x1,x1,x21
sbcs x2,x2,x22
sbcs x3,x3,x23
sbcs x4,x4,x24
sbcs x5,x5,x25
sbcs x6,x6,x26
sbcs x7,x7,x27
sbcs x8,x8,x28
sbcs x9,x9,x29
sbcs x10,x10,x30
sbcs x11,x11,x19
sbc x12,x12,x17
st64b x0,[x16]
add x14,x16,#64
st64b x8,[x14]
.endm
.macro e11_u3_combine_and_im_bf
e11_ldsp_12
e11_s12_200
st64b x20,[x16]
stp x12,x13,[x16,#64]
stp x14,x15,[x16,#80]
e11_ldsp_12
e11_a12_200
add x11,sp,#128
ld64b x0,[x11]
ldp x8,x9,[sp,#192]
ldp x10,x11,[sp,#208]
e11_s6_20
sbcs x26,x26,x6
sbcs x27,x27,x7
sbcs x28,x12,x8
sbcs x29,x13,x9
sbcs x30,x14,x10
sbc x15,x15,x11
add x19,sp,#3072
add x13,x19,#896
ld64b x0,[x13]
ldp x8,x9,[x13,#64]
ldp x10,x11,[x13,#80]
e11_a12_02b
e11_shr1_12
asr x11,x11,#1
st64b x0,[x13]
stp x8,x9,[x13,#64]
stp x10,x11,[x13,#80]
e11_s12_02c
add x16,x16,#128
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x10,x11,[x16,#80]
.endm
.macro e11_u0_combine_to_l36_im
e11_ldsp_12
e11_s12_200
st64b x20,[x16]
stp x12,x13,[x16,#64]
stp x14,x15,[x16,#80]
e11_ldsp_12
e11_a12_200
add x11,sp,#128
ld64b x0,[x11]
ldp x8,x9,[sp,#192]
ldp x10,x11,[sp,#208]
subs x0,x20,x0
sbcs x1,x21,x1
sbcs x2,x22,x2
sbcs x3,x23,x3
sbcs x4,x24,x4
sbcs x5,x25,x5
sbcs x6,x26,x6
sbcs x7,x27,x7
sbcs x8,x12,x8
sbcs x9,x13,x9
sbcs x10,x14,x10
sbc x11,x15,x11
.endm
.macro e11_l36 off_d
add x16,x19,#512
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x15,[x16,#80]
asr x13,x15,#63
adds x0,x0,x20
adcs x1,x1,x21
adcs x2,x2,x22
adcs x3,x3,x23
adcs x4,x4,x24
adcs x5,x5,x25
adcs x6,x6,x26
adcs x7,x7,x27
adcs x8,x8,x28
adcs x9,x9,x29
adcs x10,x10,x30
adcs x11,x11,x15
adc x12,x12,x13
e11_shr1_12
extr x11,x12,x11,#1
subs x20,x0,x20
sbcs x21,x1,x21
sbcs x22,x2,x22
sbcs x23,x3,x23
sbcs x24,x4,x24
sbcs x25,x5,x25
sbcs x26,x6,x26
sbcs x27,x7,x27
sbcs x28,x8,x28
sbcs x29,x9,x29
sbcs x30,x10,x30
sbc x15,x11,x15
add x16,sp,#128
st64b x20,[x16]
stp x28,x29,[x16,#64]
stp x30,x15,[x16,#80]
add x16,x19,#768
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x15,[x16,#80]
e11_a12_02b
e11_shr1_12
asr x11,x11,#1
subs x20,x0,x20
sbcs x21,x1,x21
sbcs x22,x2,x22
sbcs x23,x3,x23
sbcs x24,x4,x24
sbcs x25,x5,x25
sbcs x26,x6,x26
sbcs x27,x7,x27
sbcs x28,x8,x28
sbcs x29,x9,x29
sbcs x30,x10,x30
sbc x15,x11,x15
sub x16,x19,#2048
ldp x12,x13,[x16,#0]
subs x20,x20,x12
sbcs x21,x21,x13
ldp x12,x13,[x16,#16]
sbcs x22,x22,x12
sbcs x23,x23,x13
ldp x12,x13,[x16,#32]
sbcs x24,x24,x12
sbcs x25,x25,x13
ldp x12,x13,[x16,#48]
sbcs x26,x26,x12
sbcs x27,x27,x13
ldp x12,x13,[x16,#64]
sbcs x28,x28,x12
sbcs x29,x29,x13
ldp x12,x13,[x16,#80]
sbcs x30,x30,x12
sbc x15,x15,x13
st64b x20,[x17]
stp x28,x29,[x17,#64]
stp x30,x15,[x17,#80]
ld64b x20,[x19]
ldp x28,x29,[x19,#64]
ldp x30,x15,[x19,#80]
e11_s12_02c
st64b x0,[sp]
stp x8,x9,[sp,#64]
stp x10,x11,[sp,#80]
add x16,x19,#1280
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
ldr x12,[x16,#96]
add x16,x19,#1792
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x15,[x16,#80]
ldr x13,[x16,#96]
adds x0,x0,x20
adcs x1,x1,x21
adcs x2,x2,x22
adcs x3,x3,x23
adcs x4,x4,x24
adcs x5,x5,x25
adcs x6,x6,x26
adcs x7,x7,x27
adcs x8,x8,x28
adcs x9,x9,x29
adcs x10,x10,x30
adcs x11,x11,x15
adc x12,x12,x13
extr x0,x1,x0,#2
extr x1,x2,x1,#2
extr x2,x3,x2,#2
extr x3,x4,x3,#2
extr x4,x5,x4,#2
extr x5,x6,x5,#2
extr x6,x7,x6,#2
extr x7,x8,x7,#2
extr x8,x9,x8,#2
extr x9,x10,x9,#2
extr x10,x11,x10,#2
extr x11,x12,x11,#2
asr x12,x12,#2
ld64b x20,[x19]
ldp x28,x29,[x19,#64]
ldp x30,x15,[x19,#80]
asr x13,x15,#63
subs x0,x0,x20
sbcs x1,x1,x21
sbcs x2,x2,x22
sbcs x3,x3,x23
sbcs x4,x4,x24
sbcs x5,x5,x25
sbcs x6,x6,x26
sbcs x7,x7,x27
sbcs x8,x8,x28
sbcs x9,x9,x29
sbcs x10,x10,x30
sbcs x11,x11,x15
sbc x12,x12,x13
extr x0,x1,x0,#2
extr x1,x2,x1,#2
extr x2,x3,x2,#2
extr x3,x4,x3,#2
extr x4,x5,x4,#2
extr x5,x6,x5,#2
extr x6,x7,x6,#2
extr x7,x8,x7,#2
extr x8,x9,x8,#2
extr x9,x10,x9,#2
extr x10,x11,x10,#2
extr x11,x12,x11,#2
ld64b x20,[sp]
ldp x28,x29,[sp,#64]
ldp x30,x15,[sp,#80]
e11_a12_02b
e11_div5_12
add x16,x17,#1536
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x10,x11,[x16,#80]
e11_s12_l16
add x16,x17,#1792
st64b x20,[x16]
stp x28,x29,[x16,#64]
stp x30,x15,[x16,#80]
add x16,sp,#128
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
add x16,x19,#\off_d
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x15,[x16,#80]
e11_a12_02b
e11_shr1_12
asr x11,x11,#1
st64b x0,[sp]
stp x8,x9,[sp,#64]
stp x10,x11,[sp,#80]
subs x20,x0,x20
sbcs x21,x1,x21
sbcs x22,x2,x22
sbcs x23,x3,x23
sbcs x24,x4,x24
sbcs x25,x5,x25
sbcs x26,x6,x26
sbcs x27,x7,x27
sbcs x28,x8,x28
sbcs x29,x9,x29
sbcs x30,x10,x30
sbc x15,x11,x15
add x16,x17,#256
st64b x20,[x16]
stp x28,x29,[x16,#64]
stp x30,x15,[x16,#80]
add x16,x19,#1536
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
ldr x12,[x16,#96]
add x16,x19,#2048
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x15,[x16,#80]
ldr x16,[x16,#96]
adds x0,x0,x20
adcs x1,x1,x21
adcs x2,x2,x22
adcs x3,x3,x23
adcs x4,x4,x24
adcs x5,x5,x25
adcs x6,x6,x26
adcs x7,x7,x27
adcs x8,x8,x28
adcs x9,x9,x29
adcs x10,x10,x30
adcs x11,x11,x15
adc x12,x12,x16
extr x0,x1,x0,#3
extr x1,x2,x1,#3
extr x2,x3,x2,#3
extr x3,x4,x3,#3
extr x4,x5,x4,#3
extr x5,x6,x5,#3
extr x6,x7,x6,#3
extr x7,x8,x7,#3
extr x8,x9,x8,#3
extr x9,x10,x9,#3
extr x10,x11,x10,#3
extr x11,x12,x11,#3
ld64b x20,[sp]
ldp x28,x29,[sp,#64]
ldp x30,x15,[sp,#80]
e11_s12_02c
mul x0,x0,x14
umulh x16,x0,x13
subs x1,x1,x16
mul x1,x1,x14
umulh x16,x1,x13
sbcs x2,x2,x16
mul x2,x2,x14
umulh x16,x2,x13
sbcs x3,x3,x16
mul x3,x3,x14
umulh x16,x3,x13
sbcs x4,x4,x16
mul x4,x4,x14
umulh x16,x4,x13
sbcs x5,x5,x16
mul x5,x5,x14
umulh x16,x5,x13
sbcs x6,x6,x16
mul x6,x6,x14
umulh x16,x6,x13
sbcs x7,x7,x16
mul x7,x7,x14
umulh x16,x7,x13
sbcs x8,x8,x16
mul x8,x8,x14
umulh x16,x8,x13
sbcs x9,x9,x16
mul x9,x9,x14
umulh x16,x9,x13
sbcs x10,x10,x16
mul x10,x10,x14
umulh x16,x10,x13
sbc x11,x11,x16
mul x11,x11,x14
add x16,x17,#2304
ldp x12,x13,[x16,#0]
subs x20,x20,x12
sbcs x21,x21,x13
ldp x12,x13,[x16,#16]
sbcs x22,x22,x12
sbcs x23,x23,x13
ldp x12,x13,[x16,#32]
sbcs x24,x24,x12
sbcs x25,x25,x13
ldp x12,x13,[x16,#48]
sbcs x26,x26,x12
sbcs x27,x27,x13
ldp x12,x13,[x16,#64]
sbcs x28,x28,x12
sbcs x29,x29,x13
ldp x12,x13,[x16,#80]
sbcs x30,x30,x12
sbc x15,x15,x13
e11_a12_02b
extr x0,x1,x0,#2
extr x1,x2,x1,#2
extr x2,x3,x2,#2
extr x3,x4,x3,#2
extr x4,x5,x4,#2
extr x5,x6,x5,#2
extr x6,x7,x6,#2
extr x7,x8,x7,#2
extr x8,x9,x8,#2
extr x9,x10,x9,#2
extr x10,x11,x10,#2
asr x11,x11,#2
add x16,x19,#\off_d
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x10,x11,[x16,#80]
e11_s12_l16
add x16,x17,#1280
st64b x20,[x16]
stp x28,x29,[x16,#64]
stp x30,x15,[x16,#80]
.endm
.macro e11_l39
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
ldr x12,[x16,#96]
ld64b x20,[x13]
ldp x28,x29,[x13,#64]
ldp x30,x15,[x13,#80]
ldr x13,[x13,#96]
subs x0,x0,x20
sbcs x1,x1,x21
sbcs x2,x2,x22
sbcs x3,x3,x23
sbcs x4,x4,x24
sbcs x5,x5,x25
sbcs x6,x6,x26
sbcs x7,x7,x27
sbcs x8,x8,x28
sbcs x9,x9,x29
sbcs x10,x10,x30
sbcs x11,x11,x15
sbc x12,x12,x13
extr x0,x1,x0,#3
extr x1,x2,x1,#3
extr x2,x3,x2,#3
extr x3,x4,x3,#3
extr x4,x5,x4,#3
extr x5,x6,x5,#3
extr x6,x7,x6,#3
extr x7,x8,x7,#3
extr x8,x9,x8,#3
extr x9,x10,x9,#3
extr x10,x11,x10,#3
extr x11,x12,x11,#3
sub x16,x19,#2048
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x15,[x16,#80]
extr x15,x15,x30,#60
extr x30,x30,x29,#60
extr x29,x29,x28,#60
extr x28,x28,x27,#60
extr x27,x27,x26,#60
extr x26,x26,x25,#60
extr x25,x25,x24,#60
extr x24,x24,x23,#60
extr x23,x23,x22,#60
extr x22,x22,x21,#60
extr x21,x21,x20,#60
lsl x20,x20,#4
e11_s12_02c
ld64b x20,[x17]
ldp x28,x29,[x17,#64]
ldp x30,x15,[x17,#80]
e11_s12_02b
e11_div5_12
add x16,x17,#2048
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x10,x11,[x16,#80]
e11_s12_l16
add x16,x19,#256
st64b x20,[x16]
stp x28,x29,[x16,#64]
stp x30,x15,[x16,#80]
.endm
.macro e11_l41_head
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
ldr x12,[x16,#96]
ld64b x20,[x13]
ldp x28,x29,[x13,#64]
ldp x30,x15,[x13,#80]
ldr x13,[x13,#96]
subs x0,x0,x20
sbcs x1,x1,x21
sbcs x2,x2,x22
sbcs x3,x3,x23
sbcs x4,x4,x24
sbcs x5,x5,x25
sbcs x6,x6,x26
sbcs x7,x7,x27
sbcs x8,x8,x28
sbcs x9,x9,x29
sbcs x10,x10,x30
sbcs x11,x11,x15
sbc x12,x12,x13
extr x0,x1,x0,#4
extr x1,x2,x1,#4
extr x2,x3,x2,#4
extr x3,x4,x3,#4
extr x4,x5,x4,#4
extr x5,x6,x5,#4
extr x6,x7,x6,#4
extr x7,x8,x7,#4
extr x8,x9,x8,#4
extr x9,x10,x9,#4
extr x10,x11,x10,#4
extr x11,x12,x11,#4
add x16,x17,#256
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x15,[x16,#80]
e11_s12_02b
e11_div5_12
add x16,x19,#512
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x10,x11,[x16,#80]
.endm
.macro e11_l41
e11_l41_head
e11_s12_l16
add x16,x19,#768
st64b x20,[x16]
stp x28,x29,[x16,#64]
stp x30,x15,[x16,#80]
.endm
.macro e11_l41_r7_fused
e11_l41_head
subs x0,x20,x0
sbcs x1,x21,x1
sbcs x2,x22,x2
sbcs x3,x23,x3
sbcs x4,x24,x4
sbcs x5,x25,x5
sbcs x6,x26,x6
sbcs x7,x27,x7
sbcs x17,x28,x8
sbcs x12,x29,x9
sbcs x28,x30,x10
sbc x30,x15,x11
.endm
.macro e11_l44_re
ld64b x0,[x12]
ldp x17,x27,[x12,#64]
ldp x28,x30,[x12,#80]
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adcs x6,x6,x14
adcs x7,x7,x15
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
adcs x17,x17,x8
adcs x27,x27,x9
adcs x28,x28,x10
adc x30,x30,x11
add x16,x16,#128
ld64b x8,[x16]
subs x0,x0,x8
sbcs x1,x1,x9
sbcs x2,x2,x10
sbcs x3,x3,x11
sbcs x4,x4,x12
sbcs x5,x5,x13
sbcs x6,x6,x14
sbcs x7,x7,x15
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
sbcs x17,x17,x8
sbcs x27,x27,x9
sbcs x28,x28,x10
sbc x30,x30,x11
e11_red7x50
st64b x0,[x19]
add x19,x19,#64
.endm
.macro e11_l44_im
ld64b x0,[x12]
ldp x17,x27,[x12,#64]
ldp x28,x30,[x12,#80]
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adcs x6,x6,x14
adcs x7,x7,x15
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
adcs x17,x17,x8
adcs x27,x27,x9
adcs x28,x28,x10
adc x30,x30,x11
add x16,x16,#128
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adcs x6,x6,x14
adcs x7,x7,x15
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
adcs x17,x17,x8
adcs x27,x27,x9
adcs x28,x28,x10
adc x30,x30,x11
e11_red7x50
st64b x0,[x19]
add x19,x19,#64
.endm
.macro e11_l44_re_sw_inreg
ld64b x8,[x16]
subs x0,x0,x8
sbcs x1,x1,x9
sbcs x2,x2,x10
sbcs x3,x3,x11
sbcs x4,x4,x12
sbcs x5,x5,x13
sbcs x6,x6,x14
sbcs x7,x7,x15
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
sbcs x17,x17,x8
sbcs x27,x27,x9
sbcs x28,x28,x10
sbc x30,x30,x11
add x16,x16,#128
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adcs x6,x6,x14
adcs x7,x7,x15
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
adcs x17,x17,x8
adcs x27,x27,x9
adcs x28,x28,x10
adc x30,x30,x11
e11_red7x50
add x16,x19,#384
st64b x0,[x16]
.endm
.macro e11_core_body_p sfx, ma_ev, mb_ev, mp19, mp30, mc015, mu0ld, mu0i, mu0ib, mu0m2
mov x9,sp
sub x10,x9,#8192
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
stp x0,x1,[sp,#360]
stp x2,x3,[sp,#376]
ldp x14,x15,[x4]
stp x14,x15,[sp,#392]
\ma_ev
\mb_ev
\mp19 1024, 768
\mp30 2048, 768
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s0m0a\sfx
e11_fsub6_x10
LD_s0m0a\sfx:
tbz x16,#63,LP_s0m0b\sfx
e11_fsub6_x20
LD_s0m0b\sfx:
e11_stsp_12
str x17,[sp,#96]
add x19,x19,#64
add x30,x30,#64
ld64b x0,[x19]
e11_s6_20
sbc x26,x26,x6
ld64b x0,[x30]
e11_s6_10
sbc x16,x16,x6
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s0m1a\sfx
e11_fsub6_x10
tbnz x26,#0,LD_s0m1a\sfx
e11_fsub6_x10
LD_s0m1a\sfx:
tbz x16,#63,LP_s0m1b\sfx
e11_fsub6_x20
tbnz x16,#0,LD_s0m1b\sfx
e11_fsub6_x20
LD_s0m1b\sfx:
add x27,sp,#128
st64b x0,[x27]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
str x17,[sp,#224]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s0m2a\sfx
e11_fsub6_x10
LD_s0m2a\sfx:
tbz x16,#63,LP_s0m2b\sfx
e11_fsub6_x20
LD_s0m2b\sfx:
add x16,sp,#4096
add x16,x16,#256
e11_signed_combine
add x19,x19,#64
add x30,x30,#64
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s1m0a\sfx
e11_fsub6_x10
tbnz x26,#0,LD_s1m0a\sfx
e11_fsub6_x10
LD_s1m0a\sfx:
tbz x16,#63,LP_s1m0b\sfx
e11_fsub6_x20
tbnz x16,#0,LD_s1m0b\sfx
e11_fsub6_x20
LD_s1m0b\sfx:
e11_stsp_12
str x17,[sp,#96]
add x19,x19,#64
add x30,x30,#64
ld64b x0,[x19]
subs x20,x0,x20
sbcs x21,x1,x21
sbcs x22,x2,x22
sbcs x23,x3,x23
sbcs x24,x4,x24
sbcs x25,x5,x25
sbc x26,x6,x26
ld64b x0,[x30]
subs x10,x0,x10
sbcs x11,x1,x11
sbcs x12,x2,x12
sbcs x13,x3,x13
sbcs x14,x4,x14
sbcs x15,x5,x15
sbc x16,x6,x16
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s1m1a\sfx
e11_fsub6_x10
tbnz x26,#0,LD_s1m1a\sfx
e11_fsub6_x10
LD_s1m1a\sfx:
tbz x16,#63,LP_s1m1b\sfx
e11_fsub6_x20
tbnz x16,#0,LD_s1m1b\sfx
e11_fsub6_x20
LD_s1m1b\sfx:
add x27,sp,#128
st64b x0,[x27]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
str x17,[sp,#224]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s1m2a\sfx
e11_fsub6_x10
LD_s1m2a\sfx:
tbz x16,#63,LP_s1m2b\sfx
e11_fsub6_x20
LD_s1m2b\sfx:
add x16,sp,#4096
add x16,x16,#512
e11_s1_combine_and_bf
\mp19 1280, 1024
\mp30 2304, 1024
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s2m0a\sfx
e11_fsub6_x10
LD_s2m0a\sfx:
tbz x16,#63,LP_s2m0b\sfx
e11_fsub6_x20
LD_s2m0b\sfx:
e11_stsp_12
str x17,[sp,#96]
add x19,x19,#64
add x30,x30,#64
ld64b x0,[x19]
subs x20,x0,x20
sbcs x21,x1,x21
sbcs x22,x2,x22
sbcs x23,x3,x23
sbcs x24,x4,x24
sbcs x25,x5,x25
sbc x26,x6,x26
ld64b x0,[x30]
subs x10,x0,x10
sbcs x11,x1,x11
sbcs x12,x2,x12
sbcs x13,x3,x13
sbcs x14,x4,x14
sbcs x15,x5,x15
sbc x16,x6,x16
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s2m1a\sfx
e11_fsub6_x10
tbnz x26,#0,LD_s2m1a\sfx
e11_fsub6_x10
b LD_s2m1a\sfx
LP_s2m1a\sfx:
cbz x26,LD_s2m1a\sfx
e11_fadd6_x10
LD_s2m1a\sfx:
tbz x16,#63,LP_s2m1b\sfx
e11_fsub6_x20
tbnz x16,#0,LD_s2m1b\sfx
e11_fsub6_x20
b LD_s2m1b\sfx
LP_s2m1b\sfx:
cbz x16,LD_s2m1b\sfx
e11_fadd6_x20
LD_s2m1b\sfx:
add x27,sp,#128
st64b x0,[x27]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
str x17,[sp,#224]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s2m2a\sfx
e11_fsub6_x10
b LD_s2m2a\sfx
LP_s2m2a\sfx:
cbz x26,LD_s2m2a\sfx
e11_fadd6_x10
LD_s2m2a\sfx:
tbz x16,#63,LP_s2m2b\sfx
e11_fsub6_x20
b LD_s2m2b\sfx
LP_s2m2b\sfx:
cbz x16,LD_s2m2b\sfx
e11_fadd6_x20
LD_s2m2b\sfx:
add x16,sp,#4096
add x16,x16,#768
e11_signed_combine
add x19,x19,#64
add x30,x30,#64
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
mul x17,x26,x16
cbz x26,LD_s3m0a\sfx
e11_fsub6_x10
tbnz x26,#0,LD_s3m0a\sfx
e11_fsub6_x10
LD_s3m0a\sfx:
cbz x16,LD_s3m0b\sfx
e11_fsub6_x20
tbnz x16,#0,LD_s3m0b\sfx
e11_fsub6_x20
LD_s3m0b\sfx:
e11_stsp_12
str x17,[sp,#96]
add x19,x19,#64
add x30,x30,#64
ld64b x0,[x19]
subs x20,x0,x20
sbcs x21,x1,x21
sbcs x22,x2,x22
sbcs x23,x3,x23
sbcs x24,x4,x24
sbcs x25,x5,x25
sbc x26,x6,x26
ld64b x0,[x30]
subs x10,x0,x10
sbcs x11,x1,x11
sbcs x12,x2,x12
sbcs x13,x3,x13
sbcs x14,x4,x14
sbcs x15,x5,x15
sbc x16,x6,x16
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s3m1a\sfx
e11_fsub6_x10
tbnz x26,#0,LD_s3m1a\sfx
e11_fsub6_x10
LD_s3m1a\sfx:
tbz x16,#63,LP_s3m1b\sfx
e11_fsub6_x20
tbnz x16,#0,LD_s3m1b\sfx
e11_fsub6_x20
LD_s3m1b\sfx:
add x27,sp,#128
st64b x0,[x27]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
str x17,[sp,#224]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
mul x17,x26,x16
tbz x26,#63,LP_s3m2a\sfx
e11_fsub6_x10
tbnz x26,#0,LD_s3m2a\sfx
e11_fsub6_x10
LD_s3m2a\sfx:
tbz x16,#63,LP_s3m2b\sfx
e11_fsub6_x20
tbnz x16,#0,LD_s3m2b\sfx
e11_fsub6_x20
LD_s3m2b\sfx:
add x16,sp,#4096
add x16,x16,#1024
e11_s3_combine_and_bf
\mc015
\mp19 640, 384
\mp30 1664, 384
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
e11_u12fix_26_16 u1m0\sfx
e11_stsp_12
add x19,x19,#64
add x30,x30,#64
ld64b x0,[x19]
e11_s6_20
sbc x26,x26,x6
ld64b x0,[x30]
e11_s6_10
sbc x16,x16,x6
e11_mul6x6
e11_u12fix_26_16 u1m1\sfx
add x27,sp,#128
st64b x0,[x27]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
e11_u12fix_26_16 u1m2\sfx
add x16,sp,#3584
e11_12l_combine
add x19,x19,#64
add x30,x30,#64
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
e11_u12fix_26_16 u2m0\sfx
e11_stsp_12
add x19,x19,#64
add x30,x30,#64
ld64b x0,[x19]
e11_s6_20
sbc x26,x26,x6
ld64b x0,[x30]
e11_s6_10
sbc x16,x16,x6
e11_mul6x6
e11_u12fix_26_16 u2m1\sfx
add x27,sp,#128
st64b x0,[x27]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
e11_u12fix_26_16 u2m2\sfx
add x16,sp,#3840
e11_12l_combine
add x19,x19,#64
add x30,x30,#64
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
e11_u12fix_26_16 u3m0\sfx
e11_stsp_12
add x19,x19,#64
add x30,x30,#64
ld64b x0,[x19]
e11_s6_20
sbc x26,x26,x6
ld64b x0,[x30]
e11_s6_10
sbc x16,x16,x6
e11_mul6x6
e11_u12fix_26_16 u3m1\sfx
add x27,sp,#128
st64b x0,[x27]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
ld64b x20,[x19]
ld64b x10,[x30]
e11_mul6x6
e11_u12fix_26_16 u3m2\sfx
add x16,sp,#4096
e11_u3_combine_and_im_bf
add x12,x19,#768
ld64b x0,[x12]
ldp x8,x9,[x12,#64]
ldp x10,x11,[x12,#80]
add x16,x19,#1024
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x15,[x16,#80]
e11_a12_02b
e11_shr1_12
asr x11,x11,#1
st64b x0,[x12]
stp x8,x9,[x12,#64]
stp x10,x11,[x12,#80]
e11_s12_02b
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x10,x11,[x16,#80]
\mu0ld
e11_mul6x6
e11_stsp_12
\mu0i
e11_s6_20
sbc x26,xzr,xzr
\mu0ib
e11_s6_10
sbc x16,xzr,xzr
e11_mul6x6
e11_u12fix_26_16 u0m1\sfx
add x27,sp,#128
st64b x0,[x27]
stp x8,x9,[sp,#192]
stp x28,x29,[sp,#208]
\mu0m2
e11_mul6x6
add x16,sp,#3328
e11_u0_combine_to_l36_im
mov x12,#0
add x19,sp,#3200
add x17,sp,#640
movz x14,#52429
movk x14,#52428,lsl #16
movk x14,#52428,lsl #32
movk x14,#52428,lsl #48
e11_l36 896
add x16,x19,#1664
add x13,x19,#1152
e11_l39
add x16,x19,#1920
add x13,x19,#1408
e11_l41
sub x19,x19,#128
sub x17,x17,#128
add x16,x19,#256
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
asr x12,x11,#63
e11_l36 1152
add x16,x19,#1408
add x13,x19,#1920
e11_l39
add x16,x19,#1664
add x13,x19,#2176
.endm
.macro e11_ool_stubs sfx
e11_ool_a s0m0a\sfx
e11_ool_b s0m0b\sfx
e11_ool_a s0m1a\sfx
e11_ool_b s0m1b\sfx
e11_ool_a s0m2a\sfx
e11_ool_b s0m2b\sfx
e11_ool_a s1m0a\sfx
e11_ool_b s1m0b\sfx
e11_ool_a s1m1a\sfx
e11_ool_b s1m1b\sfx
e11_ool_a s1m2a\sfx
e11_ool_b s1m2b\sfx
e11_ool_a s2m0a\sfx
e11_ool_b s2m0b\sfx
e11_ool_a s3m1a\sfx
e11_ool_b s3m1b\sfx
e11_ool_a s3m2a\sfx
e11_ool_b s3m2b\sfx
.endm
.macro e11_core_body sfx
e11_core_body_p \sfx, e11_eval_a_raw, e11_eval_b_raw, e11_p19_sp, e11_p30_sp, e11_c015_raw, e11_u0_ld_raw, e11_u0_i_raw, e11_u0_ib_raw, e11_u0_m2_raw
.endm
.macro e11_r7_tail
e11_l41_r7_fused
ldr x16,[sp,#384]
ld64b x20,[x16]
mov x27,x12
ldr x29,[sp,#400]
ldr x19,[sp,#360]
add x16,sp,#4096
e11_l44_re_sw_inreg
add x12,sp,#3072
add x16,sp,#2560
e11_l44_re
add x12,sp,#3200
add x16,sp,#2560
e11_l44_im
add x12,sp,#2816
add x16,sp,#3584
e11_l44_re
add x12,sp,#2944
add x16,sp,#3584
e11_l44_im
add x12,sp,#3328
add x16,sp,#2048
e11_l44_re
add x12,sp,#3456
add x16,sp,#2048
e11_l44_im
add x19,x19,#64
add x12,sp,#3968
add x16,sp,#4096
e11_l44_im
add x12,sp,#2304
add x16,sp,#1024
e11_l44_re
add x12,sp,#2432
add x16,sp,#1024
e11_l44_im
add x16,sp,#1792
ld64b x0,[x16]
ldp x17,x27,[x16,#64]
ldp x28,x30,[x16,#80]
e11_red7x50
st64b x0,[x19]
add x19,x19,#64
add x16,sp,#1920
ld64b x0,[x16]
ldp x17,x27,[x16,#64]
ldp x28,x30,[x16,#80]
e11_red7x50
st64b x0,[x19]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
ldr x9,[sp,#352]
mov sp,x9
ret
.endm
.p2align 4
e11_ool_stubs _r7
.globl _fp381_fp12_eval11_red7x50_v110_ls64_asm
_fp381_fp12_eval11_red7x50_v110_ls64_asm:
e11_core_body _r7
e11_r7_tail
.p2align 4
e11_ool_stubs _pb
.globl _fp381_fp12_eval11_preb_red7x50_v115_ls64_asm
_fp381_fp12_eval11_preb_red7x50_v115_ls64_asm:
e11_core_body_p _pb, e11_eval_a_raw, e11_noop, e11_p19_sp, e11_p30_pb, e11_c015_preb, e11_u0_ld_preb, e11_u0_i_preb, e11_u0_ib_pre, e11_u0_m2_preb
e11_r7_tail
.p2align 4
e11_ool_stubs _pab
.globl _fp381_fp12_eval11_preab_red7x50_v115_ls64_asm
_fp381_fp12_eval11_preab_red7x50_v115_ls64_asm:
e11_core_body_p _pab, e11_noop, e11_noop, e11_p19_pa, e11_p30_pb, e11_c015_preab, e11_u0_ld_preab, e11_u0_i_preab, e11_u0_ib_pre, e11_u0_m2_preab
e11_r7_tail
.p2align 4
.globl _fp381_eval22_build_v115_ls64_asm
_fp381_eval22_build_v115_ls64_asm:
mov x9,sp
sub x10,x9,#3072
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
stp x0,x1,[sp,#360]
mov x19,x1
add x30,x0,#256
add x17,sp,#64
add x28,sp,#128
add x29,sp,#192
e11_eval_l23
ldp x16,x19,[sp,#360]
ldp x0,x1,[x16,#256]
ldp x2,x3,[x16,#272]
ldp x4,x5,[x16,#288]
stp x0,x1,[x16,#0]
stp x2,x3,[x16,#16]
stp x4,x5,[x16,#32]
ldp x0,x1,[x16,#320]
ldp x2,x3,[x16,#336]
ldp x4,x5,[x16,#352]
stp x0,x1,[x16,#48]
stp x2,x3,[x16,#64]
stp x4,x5,[x16,#80]
ldp x0,x1,[x19,#0]
ldp x2,x3,[x19,#16]
ldp x4,x5,[x19,#32]
stp x0,x1,[x16,#96]
stp x2,x3,[x16,#112]
stp x4,x5,[x16,#128]
ldp x0,x1,[x19,#64]
ldp x2,x3,[x19,#80]
ldp x4,x5,[x19,#96]
stp x0,x1,[x16,#144]
stp x2,x3,[x16,#160]
stp x4,x5,[x16,#176]
ldp x0,x1,[x19,#128]
ldp x2,x3,[x19,#144]
ldp x4,x5,[x19,#160]
stp x0,x1,[x16,#192]
stp x2,x3,[x16,#208]
stp x4,x5,[x16,#224]
ldp x0,x1,[x19,#192]
ldp x2,x3,[x19,#208]
ldp x4,x5,[x19,#224]
stp x0,x1,[x16,#240]
stp x2,x3,[x16,#256]
stp x4,x5,[x16,#272]
add x19,x19,#640
ldp x0,x1,[x19,#0]
ldp x2,x3,[x19,#16]
ldp x4,x5,[x19,#32]
stp x0,x1,[x16,#288]
stp x2,x3,[x16,#304]
stp x4,x5,[x16,#320]
ldp x0,x1,[x19,#64]
ldp x2,x3,[x19,#80]
ldp x4,x5,[x19,#96]
stp x0,x1,[x16,#336]
stp x2,x3,[x16,#352]
stp x4,x5,[x16,#368]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
ldr x9,[sp,#352]
mov sp,x9
ret
.p2align 4
e11_ool_stubs _r12
.globl _fp381_fp12_eval11_red12_v108_ls64_asm
_fp381_fp12_eval11_red12_v108_ls64_asm:
e11_core_body _r12
e11_l41
add x19,x19,#128
add x17,x17,#128
add x16,x19,#896
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
add x14,x19,#1024
ld64b x20,[x14]
ldp x28,x29,[x14,#64]
ldp x30,x15,[x14,#80]
st64b x20,[x16]
stp x28,x29,[x16,#64]
stp x30,x15,[x16,#80]
st64b x0,[x14]
stp x8,x9,[x14,#64]
stp x10,x11,[x14,#80]
add x14,sp,#4096
add x14,x14,#1536
sub x0,x19,#128
add x1,x17,#1920
stp x0,x1,[x14,#0]
add x0,x17,#2176
add x1,x19,#384
stp x0,x1,[x14,#16]
add x0,x19,#128
add x1,x17,#1408
stp x0,x1,[x14,#32]
add x0,x19,#640
add x1,x19,#896
stp x0,x1,[x14,#48]
add x0,x17,#1664
add x1,x19,#2176
stp x0,x1,[x14,#64]
stp xzr,xzr,[x14,#80]
add x12,sp,#1024
add x16,sp,#4096
add x16,x16,#1280
ld64b x0,[x12]
st64b x0,[x16]
add x12,x12,#64
add x16,x16,#64
ld64b x0,[x12]
st64b x0,[x16]
add x12,x12,#64
add x16,x16,#64
ld64b x0,[x12]
st64b x0,[x16]
add x12,x12,#64
add x16,x16,#64
ld64b x0,[x12]
st64b x0,[x16]
L49:
sub x17,x17,#128
mov x13,#5
L49_cb:
ldp x12,x19,[x14],#16
ld64b x0,[x12]
ldp x8,x9,[x12,#64]
ldp x10,x11,[x12,#80]
ld64b x20,[x19]
ldp x28,x29,[x19,#64]
ldp x30,x15,[x19,#80]
e11_a12_02b
add x16,x19,#128
ld64b x20,[x16]
ldp x28,x29,[x16,#64]
ldp x30,x15,[x16,#80]
e11_s12_02c
st64b x0,[x17]
stp x8,x9,[x17,#64]
stp x10,x11,[x17,#80]
add x16,x12,#128
ld64b x0,[x16]
ldp x8,x9,[x16,#64]
ldp x10,x11,[x16,#80]
e11_a12_02b
ld64b x20,[x19]
ldp x28,x29,[x19,#64]
ldp x30,x15,[x19,#80]
e11_a12_02b
add x16,x17,#128
st64b x0,[x16]
stp x8,x9,[x16,#64]
stp x10,x11,[x16,#80]
add x17,x17,#256
subs x13,x13,#1
b.ne L49_cb
add x28,sp,#512
ldr x19,[sp,#360]
ldr x29,[sp,#400]
mov x30,#12
L50:
ld64b x0,[x28]
ldr x20,[sp,#384]
add x21,x28,#48
mov x22,#6
mov x6,#0
L50_ch:
ldr x23,[x21],#8
ldr x24,[x20],#8
ubfx x17,x23,#0,#32
add x17,x24,x17,lsl #6
ld64b x8,[x17]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
ldr x24,[x20],#8
lsr x17,x23,#32
add x17,x24,x17,lsl #6
ld64b x8,[x17]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adc x6,x6,xzr
subs x22,x22,#1
b.ne L50_ch
extr x17,x6,x5,#52
add x17,x29,x17,lsl #6
ld64b x8,[x17]
subs x0,x0,x8
sbcs x1,x1,x9
sbcs x2,x2,x10
sbcs x3,x3,x11
sbcs x4,x4,x12
sbc x5,x5,x13
st64b x0,[x19]
add x19,x19,#64
add x28,x28,#128
subs x30,x30,#1
b.ne L50
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
ldr x9,[sp,#352]
mov sp,x9
ret
