// original cleanroom zero-half-p/zero-Ttop KCM generator (cycloref)
mov x9, sp
sub x8, x9, #1024
and sp, x8, #-64
str x9, [sp, #96]
stp x19, x20, [sp, #0]
stp x21, x22, [sp, #16]
stp x23, x24, [sp, #32]
stp x25, x26, [sp, #48]
stp x27, x28, [sp, #64]
stp x29, x30, [sp, #80]
mov x30, x0
ldr x29, [x30, #1472]
ldr x19, [x30, #1480]
ldr x28, [x30, #1488]
add x6, x29, #0
ld64b x0, [x6]
add x6, x29, #64
ld64b x8, [x6]
adds x20, x0, x8
adcs x21, x1, x9
adcs x22, x2, x10
adcs x23, x3, x11
adcs x24, x4, x12
adc x25, x5, x13
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, x30, #384
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #576
st64b x0, [x6]
add x6, x30, #320
ld64b x8, [x6]
adds x20, x20, x8
adcs x21, x21, x9
adcs x22, x22, x10
adcs x23, x23, x11
adcs x24, x24, x12
adc x25, x25, x13
add x6, sp, #512
st64b x20, [x6]
add x6, x29, #512
ld64b x0, [x6]
add x6, x29, #576
ld64b x8, [x6]
adds x20, x0, x8
adcs x21, x1, x9
adcs x22, x2, x10
adcs x23, x3, x11
adcs x24, x4, x12
adc x25, x5, x13
add x6, sp, #640
st64b x20, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #704
st64b x0, [x6]
add x6, x29, #128
ld64b x0, [x6]
add x6, x29, #192
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #768
st64b x0, [x6]
add x6, x29, #384
ld64b x0, [x6]
add x6, x29, #448
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #832
st64b x0, [x6]
add x6, x29, #640
ld64b x0, [x6]
add x6, x29, #704
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #896
st64b x0, [x6]
add x6, sp, #640
ld64b x0, [x6]
add x6, x29, #256
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x16, x30, #64
ld64b x8, [x16]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #6
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #6
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #6
lsr x16, x2, #16
add x23, x11, x16, lsl #6
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #6
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #6
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #6
lsr x16, x5, #16
add x27, x15, x16, lsl #6
ld64b x0, [x20]
ld64b x8, [x21]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x22]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x23]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x24]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x25]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x26]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x27]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
lsr x16, x5, #52
add x16, x28, x16, lsl #6
ld64b x8, [x16]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #128
st64b x0, [x6]
add x6, x30, #256
ld64b x0, [x6]
add x6, x29, #320
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #704
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x16, x30, #64
ld64b x8, [x16]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #6
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #6
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #6
lsr x16, x2, #16
add x23, x11, x16, lsl #6
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #6
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #6
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #6
lsr x16, x5, #16
add x27, x15, x16, lsl #6
ld64b x0, [x20]
ld64b x8, [x21]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x22]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x23]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x24]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x25]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x26]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x27]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
lsr x16, x5, #52
add x16, x28, x16, lsl #6
ld64b x8, [x16]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #192
st64b x0, [x6]
add x6, x29, #192
ld64b x0, [x6]
add x6, x29, #640
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x16, x30, #64
ld64b x8, [x16]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #6
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #6
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #6
lsr x16, x2, #16
add x23, x11, x16, lsl #6
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #6
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #6
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #6
lsr x16, x5, #16
add x27, x15, x16, lsl #6
ld64b x0, [x20]
ld64b x8, [x21]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x22]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x23]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x24]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x25]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x26]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x27]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
lsr x16, x5, #52
add x16, x28, x16, lsl #6
ld64b x8, [x16]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #256
st64b x0, [x6]
add x6, x30, #1280
ld64b x0, [x6]
add x6, sp, #768
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #832
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #896
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x16, x30, #128
ld64b x8, [x16]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #6
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #6
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #6
lsr x16, x2, #16
add x23, x11, x16, lsl #6
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #6
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #6
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #6
lsr x16, x5, #16
add x27, x15, x16, lsl #6
ld64b x0, [x20]
ld64b x8, [x21]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x22]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x23]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x24]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x25]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x26]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x27]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
lsr x16, x5, #52
add x16, x28, x16, lsl #6
ld64b x8, [x16]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #320
st64b x0, [x6]
add x6, x30, #1344
ld64b x0, [x6]
add x6, sp, #768
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #832
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #896
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x16, x30, #128
ld64b x8, [x16]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #6
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #6
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #6
lsr x16, x2, #16
add x23, x11, x16, lsl #6
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #6
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #6
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #6
lsr x16, x5, #16
add x27, x15, x16, lsl #6
ld64b x0, [x20]
ld64b x8, [x21]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x22]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x23]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x24]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x25]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x26]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x27]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
lsr x16, x5, #52
add x16, x28, x16, lsl #6
ld64b x8, [x16]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #384
st64b x0, [x6]
add x6, x30, #256
ld64b x0, [x6]
add x6, sp, #768
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #896
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x16, x30, #192
ld64b x8, [x16]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #6
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #6
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #6
lsr x16, x2, #16
add x23, x11, x16, lsl #6
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #6
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #6
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #6
lsr x16, x5, #16
add x27, x15, x16, lsl #6
ld64b x0, [x20]
ld64b x8, [x21]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x22]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x23]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x24]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x25]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x26]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x27]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
lsr x16, x5, #52
add x16, x28, x16, lsl #6
ld64b x8, [x16]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #448
st64b x0, [x6]
add x6, sp, #512
ld64b x0, [x6]
add x6, x29, #256
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #640
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, sp, #576
ld64b x0, [x6]
add x6, sp, #704
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #192
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, sp, #512
ld64b x0, [x6]
add x6, x29, #256
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #128
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, sp, #576
ld64b x0, [x6]
add x6, x29, #320
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #704
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, sp, #512
ld64b x0, [x6]
add x6, sp, #640
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #128
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, sp, #576
ld64b x0, [x6]
add x6, x29, #320
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
add x6, sp, #192
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, x29, #384
ld64b x0, [x6]
add x6, x29, #640
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, x29, #192
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
adds x0, x0, x0
adcs x1, x1, x1
adcs x2, x2, x2
adcs x3, x3, x3
adcs x4, x4, x4
adc x5, x5, x5
add x6, x30, #704
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, sp, #320
ld64b x0, [x6]
add x6, sp, #448
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, x29, #640
ld64b x0, [x6]
add x6, x29, #384
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
adds x0, x0, x0
adcs x1, x1, x1
adcs x2, x2, x2
adcs x3, x3, x3
adcs x4, x4, x4
adc x5, x5, x5
add x6, x30, #832
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #256
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, sp, #384
ld64b x0, [x6]
adds x0, x0, x0
adcs x1, x1, x1
adcs x2, x2, x2
adcs x3, x3, x3
adcs x4, x4, x4
adc x5, x5, x5
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, x29, #192
ld64b x0, [x6]
add x6, x29, #384
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
adds x0, x0, x0
adcs x1, x1, x1
adcs x2, x2, x2
adcs x3, x3, x3
adcs x4, x4, x4
adc x5, x5, x5
add x6, sp, #256
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
add x19, x19, #128
add x6, x30, #1024
ld64b x0, [x6]
add x6, sp, #320
ld64b x8, [x6]
adds x0, x0, x8
adcs x1, x1, x9
adcs x2, x2, x10
adcs x3, x3, x11
adcs x4, x4, x12
adc x5, x5, x13
add x6, sp, #448
ld64b x8, [x6]
subs x0, x0, x8
sbcs x1, x1, x9
sbcs x2, x2, x10
sbcs x3, x3, x11
sbcs x4, x4, x12
sbc x5, x5, x13
ld64b x8, [x30]
ubfx x16, x0, #0, #48
add x20, x8, x16, lsl #7
extr x16, x1, x0, #48
ubfx x16, x16, #0, #48
add x21, x9, x16, lsl #7
extr x16, x2, x1, #32
ubfx x16, x16, #0, #48
add x22, x10, x16, lsl #7
lsr x16, x2, #16
add x23, x11, x16, lsl #7
ubfx x16, x3, #0, #48
add x24, x12, x16, lsl #7
extr x16, x4, x3, #48
ubfx x16, x16, #0, #48
add x25, x13, x16, lsl #7
extr x16, x5, x4, #32
ubfx x16, x16, #0, #48
add x26, x14, x16, lsl #7
lsr x16, x5, #16
add x27, x15, x16, lsl #7
ld64b x0, [x20]
ldp x16, x17, [x20, #64]
ld64b x8, [x21]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x21, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x22]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x22, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x23]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x23, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x24]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x24, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x25]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x25, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x26]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x26, #64]
add x16, x16, x14
add x17, x17, x15
ld64b x8, [x27]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
ldp x14, x15, [x27, #64]
add x16, x16, x14
add x17, x17, x15
st64b x0, [x19]
stp x16, x17, [x19, #64]
ldr x9, [sp, #96]
ldp x19, x20, [sp, #0]
ldp x21, x22, [sp, #16]
ldp x23, x24, [sp, #32]
ldp x25, x26, [sp, #48]
ldp x27, x28, [sp, #64]
ldp x29, x30, [sp, #80]
mov sp, x9
ret
