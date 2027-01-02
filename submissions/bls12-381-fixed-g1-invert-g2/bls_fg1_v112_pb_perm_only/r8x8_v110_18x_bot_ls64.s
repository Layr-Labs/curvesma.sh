// Track W56 r8x8_v110_18x_bot_ls64.s: v108 6-sym R8x8_bot + W56 bp_perm (-2 Ir/64e) & pb_perm (-2 Ir/64e).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro r88_bf8 rw, rsh, op
smulh x16,x8,\rsh
madd x8,x8,\rw,x0
\op x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,\rsh
madd x9,x9,\rw,x1
\op x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,\rsh
madd x10,x10,\rw,x2
\op x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,\rsh
madd x11,x11,\rw,x3
\op x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,\rsh
madd x12,x12,\rw,x4
\op x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,\rsh
madd x13,x13,\rw,x5
\op x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,\rsh
madd x14,x14,\rw,x6
\op x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,\rsh
madd x15,x15,\rw,x7
\op x15,x16,x28,x15
sub x7,x15,x7,lsl #1
.endm
.macro r88_bf8s rw, rsh, op
smulh x16,x0,\rsh
madd x0,x0,\rw,x8
\op x0,x16,x28,x0
sub x8,x0,x8,lsl #1
smulh x16,x1,\rsh
madd x1,x1,\rw,x9
\op x1,x16,x28,x1
sub x9,x1,x9,lsl #1
smulh x16,x2,\rsh
madd x2,x2,\rw,x10
\op x2,x16,x28,x2
sub x10,x2,x10,lsl #1
smulh x16,x3,\rsh
madd x3,x3,\rw,x11
\op x3,x16,x28,x3
sub x11,x3,x11,lsl #1
smulh x16,x4,\rsh
madd x4,x4,\rw,x12
\op x4,x16,x28,x4
sub x12,x4,x12,lsl #1
smulh x16,x5,\rsh
madd x5,x5,\rw,x13
\op x5,x16,x28,x5
sub x13,x5,x13,lsl #1
smulh x16,x6,\rsh
madd x6,x6,\rw,x14
\op x6,x16,x28,x6
sub x14,x6,x14,lsl #1
smulh x16,x7,\rsh
madd x7,x7,\rw,x15
\op x7,x16,x28,x7
sub x15,x7,x15,lsl #1
.endm
.macro r88_bar8_pos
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
.endm
.macro r88_sbf ra, rb, rw, rsh, ds, dn
smulh x16,\rb,\rsh
madd \ds,\rb,\rw,\ra
msub \ds,x16,x28,\ds
sub \dn,\ds,\ra,lsl #1
.endm
.macro r88_neg4_0
neg x4,x4
neg x5,x5
neg x6,x6
neg x7,x7
.endm
.macro r88_neg4_8
neg x12,x12
neg x13,x13
neg x14,x14
neg x15,x15
.endm
.macro r88_pb_bar
ldr x19,[sp,#72]
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x8,x19
msub x8,x16,x28,x8
.endm
.macro r88_lo_b0_p6_p
r88_sbf x0, x4, x26, x27, x4, x0
r88_sbf x1, x5, x26, x27, x5, x1
r88_sbf x2, x6, x26, x27, x6, x2
r88_sbf x3, x7, x26, x27, x7, x3
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x0, x2, x20, x21, x19, x0
r88_sbf x1, x3, x20, x21, x3, x1
r88_sbf x4, x6, x22, x23, x6, x2
r88_sbf x5, x7, x22, x23, x4, x7
r88_sbf x0, x1, x24, x25, x1, x5
r88_sbf x6, x4, x26, x27, x0, x4
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x2, x7, x20, x21, x6, x2
r88_sbf x19, x3, x22, x23, x7, x3
.endm
.macro r88_lo_b0_p6_n
r88_sbf x0, x4, x26, x27, x4, x0
r88_sbf x1, x5, x26, x27, x5, x1
r88_sbf x2, x6, x26, x27, x6, x2
r88_sbf x3, x7, x26, x27, x7, x3
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x4, x6, x20, x21, x19, x6
r88_sbf x5, x7, x20, x21, x4, x5
r88_sbf x0, x2, x22, x23, x2, x0
r88_sbf x1, x3, x22, x23, x3, x1
r88_sbf x2, x3, x24, x25, x3, x7
r88_sbf x6, x5, x26, x27, x2, x6
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x0, x1, x20, x21, x5, x1
r88_sbf x19, x4, x22, x23, x4, x0
.endm
.macro r88_lo_b8_p4_p
r88_sbf x8, x12, x24, x25, x12, x8
r88_sbf x9, x13, x24, x25, x13, x9
r88_sbf x10, x14, x24, x25, x14, x10
r88_sbf x11, x15, x24, x25, x15, x11
r88_sbf x8, x10, x26, x27, x0, x8
r88_sbf x9, x11, x26, x27, x11, x9
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x12, x14, x20, x21, x14, x10
r88_sbf x13, x15, x20, x21, x12, x15
r88_sbf x8, x9, x22, x23, x9, x13
r88_sbf x14, x12, x24, x25, x8, x12
r88_sbf x10, x15, x26, x27, x14, x10
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x0, x11, x20, x21, x15, x11
.endm
.macro r88_lo_b8_p4_n
r88_sbf x8, x12, x24, x25, x12, x8
r88_sbf x9, x13, x24, x25, x13, x9
r88_sbf x10, x14, x24, x25, x14, x10
r88_sbf x11, x15, x24, x25, x15, x11
r88_sbf x12, x14, x26, x27, x0, x14
r88_sbf x13, x15, x26, x27, x12, x13
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x8, x10, x20, x21, x10, x8
r88_sbf x9, x11, x20, x21, x11, x9
r88_sbf x10, x11, x22, x23, x11, x15
r88_sbf x14, x13, x24, x25, x10, x14
r88_sbf x8, x9, x26, x27, x13, x9
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x0, x12, x20, x21, x12, x8
.endm
.macro r88_lo_b0_p4_p
r88_sbf x0, x4, x24, x25, x4, x0
r88_sbf x1, x5, x24, x25, x5, x1
r88_sbf x2, x6, x24, x25, x6, x2
r88_sbf x3, x7, x24, x25, x7, x3
r88_sbf x0, x2, x26, x27, x19, x0
r88_sbf x1, x3, x26, x27, x3, x1
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x4, x6, x20, x21, x6, x2
r88_sbf x5, x7, x20, x21, x4, x7
r88_sbf x0, x1, x22, x23, x1, x5
r88_sbf x6, x4, x24, x25, x0, x4
r88_sbf x2, x7, x26, x27, x6, x2
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x19, x3, x20, x21, x7, x3
.endm
.macro r88_lo_b0_p4_n
r88_sbf x0, x4, x24, x25, x4, x0
r88_sbf x1, x5, x24, x25, x5, x1
r88_sbf x2, x6, x24, x25, x6, x2
r88_sbf x3, x7, x24, x25, x7, x3
r88_sbf x4, x6, x26, x27, x19, x6
r88_sbf x5, x7, x26, x27, x4, x5
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x0, x2, x20, x21, x2, x0
r88_sbf x1, x3, x20, x21, x3, x1
r88_sbf x2, x3, x22, x23, x3, x7
r88_sbf x6, x5, x24, x25, x2, x6
r88_sbf x0, x1, x26, x27, x5, x1
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x19, x4, x20, x21, x4, x0
.endm
.macro r88_lo_b8_p2_p
r88_sbf x8, x12, x22, x23, x12, x8
r88_sbf x9, x13, x22, x23, x13, x9
r88_sbf x10, x14, x22, x23, x14, x10
r88_sbf x11, x15, x22, x23, x15, x11
r88_sbf x8, x10, x24, x25, x0, x8
r88_sbf x9, x11, x24, x25, x11, x9
r88_sbf x12, x14, x26, x27, x14, x10
r88_sbf x13, x15, x26, x27, x12, x15
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x8, x9, x20, x21, x9, x13
r88_sbf x14, x12, x22, x23, x8, x12
r88_sbf x10, x15, x24, x25, x14, x10
r88_sbf x0, x11, x26, x27, x15, x11
.endm
.macro r88_lo_b8_p2_n
r88_sbf x8, x12, x22, x23, x12, x8
r88_sbf x9, x13, x22, x23, x13, x9
r88_sbf x10, x14, x22, x23, x14, x10
r88_sbf x11, x15, x22, x23, x15, x11
r88_sbf x12, x14, x24, x25, x0, x14
r88_sbf x13, x15, x24, x25, x12, x13
r88_sbf x8, x10, x26, x27, x10, x8
r88_sbf x9, x11, x26, x27, x11, x9
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x10, x11, x20, x21, x11, x15
r88_sbf x14, x13, x22, x23, x10, x14
r88_sbf x8, x9, x24, x25, x13, x9
r88_sbf x0, x12, x26, x27, x12, x8
.endm
.macro r88_lo_b0_p2_p
r88_sbf x0, x4, x22, x23, x4, x0
r88_sbf x1, x5, x22, x23, x5, x1
r88_sbf x2, x6, x22, x23, x6, x2
r88_sbf x3, x7, x22, x23, x7, x3
r88_sbf x0, x2, x24, x25, x19, x0
r88_sbf x1, x3, x24, x25, x3, x1
r88_sbf x4, x6, x26, x27, x6, x2
r88_sbf x5, x7, x26, x27, x4, x7
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x0, x1, x20, x21, x1, x5
r88_sbf x6, x4, x22, x23, x0, x4
r88_sbf x2, x7, x24, x25, x6, x2
r88_sbf x19, x3, x26, x27, x7, x3
.endm
.macro r88_lo_b0_p2_n
r88_sbf x0, x4, x22, x23, x4, x0
r88_sbf x1, x5, x22, x23, x5, x1
r88_sbf x2, x6, x22, x23, x6, x2
r88_sbf x3, x7, x22, x23, x7, x3
r88_sbf x4, x6, x24, x25, x19, x6
r88_sbf x5, x7, x24, x25, x4, x5
r88_sbf x0, x2, x26, x27, x2, x0
r88_sbf x1, x3, x26, x27, x3, x1
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x2, x3, x20, x21, x3, x7
r88_sbf x6, x5, x22, x23, x2, x6
r88_sbf x0, x1, x24, x25, x5, x1
r88_sbf x19, x4, x26, x27, x4, x0
.endm
.macro r88_lo_b8_p8_p
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x8, x12, x20, x21, x12, x8
r88_sbf x9, x13, x20, x21, x13, x9
r88_sbf x10, x14, x20, x21, x14, x10
r88_sbf x11, x15, x20, x21, x15, x11
r88_sbf x8, x10, x22, x23, x0, x8
r88_sbf x9, x11, x22, x23, x11, x9
r88_sbf x12, x14, x24, x25, x14, x10
r88_sbf x13, x15, x24, x25, x12, x15
r88_sbf x8, x9, x26, x27, x9, x13
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x14, x12, x20, x21, x8, x12
r88_sbf x10, x15, x22, x23, x14, x10
r88_sbf x0, x11, x24, x25, x15, x11
.endm
.macro r88_lo_b8_p8_n
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x8, x12, x20, x21, x12, x8
r88_sbf x9, x13, x20, x21, x13, x9
r88_sbf x10, x14, x20, x21, x14, x10
r88_sbf x11, x15, x20, x21, x15, x11
r88_sbf x12, x14, x22, x23, x0, x14
r88_sbf x13, x15, x22, x23, x12, x13
r88_sbf x8, x10, x24, x25, x10, x8
r88_sbf x9, x11, x24, x25, x11, x9
r88_sbf x10, x11, x26, x27, x11, x15
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x14, x13, x20, x21, x10, x14
r88_sbf x8, x9, x22, x23, x13, x9
r88_sbf x0, x12, x24, x25, x12, x8
.endm
.macro r88_up1_nb_p
ld64b x20,[x29]
add x29,x29,#64
add x30,x17,#256
ld64b x0,[x17]
ld64b x8,[x30]
r88_bf8 x20, x21, msub
st64b x8,[x17]
st64b x0,[sp]
add x19,x17,#128
add x16,x17,#384
ld64b x0,[x19]
ld64b x8,[x16]
r88_bf8 x20, x21, msub
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, msub
st64b x8,[x17]
st64b x0,[x19]
add x17,x17,#64
add x30,x30,#64
ld64b x0,[x17]
ld64b x8,[x30]
r88_bf8 x20, x21, msub
st64b x8,[x17]
st64b x0,[x30]
add x19,x19,#64
add x30,x30,#128
ld64b x0,[x19]
ld64b x8,[x30]
r88_bf8 x20, x21, msub
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, msub
st64b x8,[x19]
sub x30,x19,#64
ld64b x8,[x30]
r88_bf8s x24, x25, msub
.endm
.macro r88_up1_nb_n
ld64b x20,[x29]
add x29,x29,#64
add x30,x17,#256
ld64b x0,[x17]
ld64b x8,[x30]
r88_bf8 x20, x21, madd
st64b x8,[x17]
st64b x0,[sp]
add x19,x17,#128
add x16,x17,#384
ld64b x0,[x19]
ld64b x8,[x16]
r88_bf8 x20, x21, madd
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, madd
st64b x8,[x17]
st64b x0,[x19]
add x17,x17,#64
add x30,x30,#64
ld64b x0,[x17]
ld64b x8,[x30]
r88_bf8 x20, x21, madd
st64b x8,[x17]
st64b x0,[x30]
add x19,x19,#64
add x30,x30,#128
ld64b x0,[x19]
ld64b x8,[x30]
r88_bf8 x20, x21, madd
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, madd
st64b x8,[x19]
sub x30,x19,#64
ld64b x8,[x30]
r88_bf8s x24, x25, madd
.endm
.macro r88_up1_bp_p
ld64b x20,[x29]
add x29,x29,#64
add x30,x17,#256
ld64b x0,[x17]
ld64b x8,[x30]
ldr x19,[sp,#72]
r88_bar8_pos
r88_bf8 x20, x21, msub
st64b x8,[x17]
st64b x0,[sp]
add x19,x17,#128
add x16,x17,#384
ld64b x0,[x19]
ld64b x8,[x16]
r88_bf8 x20, x21, msub
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, msub
st64b x8,[x17]
st64b x0,[x19]
add x17,x17,#64
add x30,x30,#64
ld64b x0,[x17]
ld64b x8,[x30]
r88_bf8 x20, x21, msub
st64b x8,[x17]
st64b x0,[x30]
add x19,x19,#64
add x30,x30,#128
ld64b x0,[x19]
ld64b x8,[x30]
r88_bf8 x20, x21, msub
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, msub
st64b x8,[x19]
sub x30,x19,#64
ld64b x8,[x30]
r88_bf8s x24, x25, msub
.endm
.macro r88_up1_bp_n
ld64b x20,[x29]
add x29,x29,#64
add x30,x17,#256
ld64b x0,[x17]
ld64b x8,[x30]
ldr x19,[sp,#72]
r88_bar8_pos
r88_bf8 x20, x21, madd
st64b x8,[x17]
st64b x0,[sp]
add x19,x17,#128
add x16,x17,#384
ld64b x0,[x19]
ld64b x8,[x16]
r88_bf8 x20, x21, madd
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, madd
st64b x8,[x17]
st64b x0,[x19]
add x17,x17,#64
add x30,x30,#64
ld64b x0,[x17]
ld64b x8,[x30]
r88_bf8 x20, x21, madd
st64b x8,[x17]
st64b x0,[x30]
add x19,x19,#64
add x30,x30,#128
ld64b x0,[x19]
ld64b x8,[x30]
r88_bf8 x20, x21, madd
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, madd
st64b x8,[x19]
sub x30,x19,#64
ld64b x8,[x30]
r88_bf8s x24, x25, madd
.endm
.macro r88_up2_p
add x30,x30,#128
ld64b x0,[sp]
ld64b x8,[x30]
r88_bf8 x22, x23, msub
st64b x8,[sp]
st64b x0,[x17]
add x30,x30,#64
add x20,x30,#128
ld64b x0,[x30]
ld64b x8,[x20]
r88_bf8 x22, x23, msub
st64b x8,[x20]
ld64b x8,[x17]
r88_bf8s x24, x25, msub
.endm
.macro r88_up3_p
sub x17,x17,#64
sub x30,x30,#128
ld64b x0,[x17]
ld64b x8,[x30]
r88_bf8 x22, x23, msub
.endm
.macro r88_up4_p
ld64b x20,[x29]
add x29,x29,#64
add x17,x17,#448
ld64b x0,[sp]
ld64b x8,[x17]
r88_bf8 x20, x21, msub
.endm
.macro r88_up2_n
add x30,x30,#128
ld64b x0,[sp]
ld64b x8,[x30]
r88_bf8 x22, x23, madd
st64b x8,[sp]
st64b x0,[x17]
add x30,x30,#64
add x20,x30,#128
ld64b x0,[x30]
ld64b x8,[x20]
r88_bf8 x22, x23, madd
st64b x8,[x20]
ld64b x8,[x17]
r88_bf8s x24, x25, madd
.endm
.macro r88_up3_n
sub x17,x17,#64
sub x30,x30,#128
ld64b x0,[x17]
ld64b x8,[x30]
r88_bf8 x22, x23, madd
.endm
.macro r88_up4_n
ld64b x20,[x29]
add x29,x29,#64
add x17,x17,#448
ld64b x0,[sp]
ld64b x8,[x17]
r88_bf8 x20, x21, madd
.endm
.macro r88_t64_pp_p
r88_up1_nb_p
r88_lo_b0_p6_n
add x16,x17,#320
st64b x0,[x16]
r88_lo_b8_p4_p
st64b x8,[x30]
r88_up2_p
r88_lo_b0_p6_p
st64b x0,[x17]
r88_lo_b8_p4_n
st64b x8,[x30]
r88_up3_p
r88_lo_b0_p4_n
add x16,x17,#256
st64b x0,[x16]
r88_lo_b8_p2_p
st64b x8,[x17]
r88_up4_p
r88_lo_b0_p2_p
st64b x0,[x30]
r88_lo_b8_p8_n
st64b x8,[x17]
add x17,x17,#64
.endm
.macro r88_t64_pp_n
r88_up1_nb_n
r88_lo_b0_p6_p
st64b x0,[x30]
r88_lo_b8_p4_n
add x16,x17,#320
st64b x8,[x16]
r88_up2_n
r88_lo_b0_p6_n
st64b x0,[x30]
r88_lo_b8_p4_p
st64b x8,[x17]
r88_up3_n
r88_lo_b0_p4_p
st64b x0,[x17]
r88_lo_b8_p2_n
add x16,x17,#256
st64b x8,[x16]
r88_up4_n
r88_lo_b0_p2_n
st64b x0,[x17]
r88_lo_b8_p8_p
st64b x8,[x30]
add x17,x17,#64
.endm
.macro r88_t64_pp_u8
r88_t64_pp_p
r88_t64_pp_p
r88_t64_pp_p
r88_t64_pp_p
r88_t64_pp_n
r88_t64_pp_n
r88_t64_pp_n
r88_t64_pp_n
.endm
.macro r88_t64_pp_u32
r88_t64_pp_u8
r88_t64_pp_u8
r88_t64_pp_u8
r88_t64_pp_u8
.endm
.macro r88_t64_pp_u64
r88_t64_pp_u32
r88_t64_pp_u32
.endm
.macro r88_t64_pp_u128
r88_t64_pp_u64
r88_t64_pp_u64
.endm
.macro r88_t64_bp_p
r88_up1_bp_p
r88_lo_b0_p6_n
add x16,x17,#320
st64b x0,[x16]
r88_lo_b8_p4_p
st64b x8,[x30]
r88_up2_p
r88_lo_b0_p6_p
st64b x0,[x17]
r88_lo_b8_p4_n
st64b x8,[x30]
r88_up3_p
r88_lo_b0_p4_n
add x16,x17,#256
st64b x0,[x16]
r88_lo_b8_p2_p
st64b x8,[x17]
r88_up4_p
r88_lo_b0_p2_p
st64b x0,[x30]
r88_lo_b8_p8_n
st64b x8,[x17]
add x17,x17,#64
.endm
.macro r88_t64_bp_n
r88_up1_bp_n
r88_lo_b0_p6_p
st64b x0,[x30]
r88_lo_b8_p4_n
add x16,x17,#320
st64b x8,[x16]
r88_up2_n
r88_lo_b0_p6_n
st64b x0,[x30]
r88_lo_b8_p4_p
st64b x8,[x17]
r88_up3_n
r88_lo_b0_p4_p
st64b x0,[x17]
r88_lo_b8_p2_n
add x16,x17,#256
st64b x8,[x16]
r88_up4_n
r88_lo_b0_p2_n
st64b x0,[x17]
r88_lo_b8_p8_p
st64b x8,[x30]
add x17,x17,#64
.endm
.macro r88_t64_bp_u8
r88_t64_bp_p
r88_t64_bp_p
r88_t64_bp_p
r88_t64_bp_p
r88_t64_bp_n
r88_t64_bp_n
r88_t64_bp_n
r88_t64_bp_n
.endm
.macro r88_t64_bp_u32
r88_t64_bp_u8
r88_t64_bp_u8
r88_t64_bp_u8
r88_t64_bp_u8
.endm
.macro r88_t64_bp_u64
r88_t64_bp_u32
r88_t64_bp_u32
.endm
.macro r88_t64_bp_u128
r88_t64_bp_u64
r88_t64_bp_u64
.endm
.macro r88_t64_pb_p
r88_up1_nb_p
r88_pb_bar
r88_lo_b0_p6_n
add x16,x17,#320
st64b x0,[x16]
r88_lo_b8_p4_p
st64b x8,[x30]
r88_up2_p
r88_pb_bar
r88_lo_b0_p6_p
st64b x0,[x17]
r88_lo_b8_p4_n
st64b x8,[x30]
r88_up3_p
r88_pb_bar
r88_lo_b0_p4_n
add x16,x17,#256
st64b x0,[x16]
r88_lo_b8_p2_p
st64b x8,[x17]
r88_up4_p
r88_pb_bar
r88_lo_b0_p2_p
st64b x0,[x30]
r88_lo_b8_p8_n
st64b x8,[x17]
add x17,x17,#64
.endm
.macro r88_t64_pb_n
r88_up1_nb_n
r88_pb_bar
r88_lo_b0_p6_p
st64b x0,[x30]
r88_lo_b8_p4_n
add x16,x17,#320
st64b x8,[x16]
r88_up2_n
r88_pb_bar
r88_lo_b0_p6_n
st64b x0,[x30]
r88_lo_b8_p4_p
st64b x8,[x17]
r88_up3_n
r88_pb_bar
r88_lo_b0_p4_p
st64b x0,[x17]
r88_lo_b8_p2_n
add x16,x17,#256
st64b x8,[x16]
r88_up4_n
r88_pb_bar
r88_lo_b0_p2_n
st64b x0,[x17]
r88_lo_b8_p8_p
st64b x8,[x30]
add x17,x17,#64
.endm
.macro r88_t64_pb_u8
r88_t64_pb_p
r88_t64_pb_p
r88_t64_pb_p
r88_t64_pb_p
r88_t64_pb_n
r88_t64_pb_n
r88_t64_pb_n
r88_t64_pb_n
.endm
.macro r88_t64_pb_u32
r88_t64_pb_u8
r88_t64_pb_u8
r88_t64_pb_u8
r88_t64_pb_u8
.endm
.macro r88_t64_pb_u64
r88_t64_pb_u32
r88_t64_pb_u32
.endm
.macro r88_t64_pb_u128
r88_t64_pb_u64
r88_t64_pb_u64
.endm
.macro r88_t64_pp_pos_p
r88_up1_nb_p
r88_lo_b0_p6_n
r88_neg4_0
add x16,x17,#320
st64b x0,[x16]
r88_lo_b8_p4_p
r88_neg4_8
st64b x8,[x30]
r88_up2_p
r88_lo_b0_p6_p
r88_neg4_0
st64b x0,[x17]
r88_lo_b8_p4_n
r88_neg4_8
st64b x8,[x30]
r88_up3_p
r88_lo_b0_p4_n
r88_neg4_0
add x16,x17,#256
st64b x0,[x16]
r88_lo_b8_p2_p
r88_neg4_8
st64b x8,[x17]
r88_up4_p
r88_lo_b0_p2_p
r88_neg4_0
st64b x0,[x30]
r88_lo_b8_p8_n
r88_neg4_8
st64b x8,[x17]
add x17,x17,#64
.endm
.macro r88_t64_pp_pos_n
r88_up1_nb_n
r88_lo_b0_p6_p
r88_neg4_0
st64b x0,[x30]
r88_lo_b8_p4_n
r88_neg4_8
add x16,x17,#320
st64b x8,[x16]
r88_up2_n
r88_lo_b0_p6_n
r88_neg4_0
st64b x0,[x30]
r88_lo_b8_p4_p
r88_neg4_8
st64b x8,[x17]
r88_up3_n
r88_lo_b0_p4_p
r88_neg4_0
st64b x0,[x17]
r88_lo_b8_p2_n
r88_neg4_8
add x16,x17,#256
st64b x8,[x16]
r88_up4_n
r88_lo_b0_p2_n
r88_neg4_0
st64b x0,[x17]
r88_lo_b8_p8_p
r88_neg4_8
st64b x8,[x30]
add x17,x17,#64
.endm
.macro r88_t64_pp_pos_u8
r88_t64_pp_pos_p
r88_t64_pp_pos_p
r88_t64_pp_pos_p
r88_t64_pp_pos_p
r88_t64_pp_pos_n
r88_t64_pp_pos_n
r88_t64_pp_pos_n
r88_t64_pp_pos_n
.endm
.macro r88_t64_pp_pos_u32
r88_t64_pp_pos_u8
r88_t64_pp_pos_u8
r88_t64_pp_pos_u8
r88_t64_pp_pos_u8
.endm
.macro r88_t64_pp_pos_u64
r88_t64_pp_pos_u32
r88_t64_pp_pos_u32
.endm
.macro r88_t64_pp_pos_u128
r88_t64_pp_pos_u64
r88_t64_pp_pos_u64
.endm
.macro r88_t64_bp_pos_p
r88_up1_bp_p
r88_lo_b0_p6_n
r88_neg4_0
add x16,x17,#320
st64b x0,[x16]
r88_lo_b8_p4_p
r88_neg4_8
st64b x8,[x30]
r88_up2_p
r88_lo_b0_p6_p
r88_neg4_0
st64b x0,[x17]
r88_lo_b8_p4_n
r88_neg4_8
st64b x8,[x30]
r88_up3_p
r88_lo_b0_p4_n
r88_neg4_0
add x16,x17,#256
st64b x0,[x16]
r88_lo_b8_p2_p
r88_neg4_8
st64b x8,[x17]
r88_up4_p
r88_lo_b0_p2_p
r88_neg4_0
st64b x0,[x30]
r88_lo_b8_p8_n
r88_neg4_8
st64b x8,[x17]
add x17,x17,#64
.endm
.macro r88_t64_bp_pos_n
r88_up1_bp_n
r88_lo_b0_p6_p
r88_neg4_0
st64b x0,[x30]
r88_lo_b8_p4_n
r88_neg4_8
add x16,x17,#320
st64b x8,[x16]
r88_up2_n
r88_lo_b0_p6_n
r88_neg4_0
st64b x0,[x30]
r88_lo_b8_p4_p
r88_neg4_8
st64b x8,[x17]
r88_up3_n
r88_lo_b0_p4_p
r88_neg4_0
st64b x0,[x17]
r88_lo_b8_p2_n
r88_neg4_8
add x16,x17,#256
st64b x8,[x16]
r88_up4_n
r88_lo_b0_p2_n
r88_neg4_0
st64b x0,[x17]
r88_lo_b8_p8_p
r88_neg4_8
st64b x8,[x30]
add x17,x17,#64
.endm
.macro r88_t64_bp_pos_u8
r88_t64_bp_pos_p
r88_t64_bp_pos_p
r88_t64_bp_pos_p
r88_t64_bp_pos_p
r88_t64_bp_pos_n
r88_t64_bp_pos_n
r88_t64_bp_pos_n
r88_t64_bp_pos_n
.endm
.macro r88_t64_bp_pos_u32
r88_t64_bp_pos_u8
r88_t64_bp_pos_u8
r88_t64_bp_pos_u8
r88_t64_bp_pos_u8
.endm
.macro r88_t64_bp_pos_u64
r88_t64_bp_pos_u32
r88_t64_bp_pos_u32
.endm
.macro r88_t64_bp_pos_u128
r88_t64_bp_pos_u64
r88_t64_bp_pos_u64
.endm
.macro r88_t64_pb_pos_p
r88_up1_nb_p
r88_pb_bar
r88_lo_b0_p6_n
r88_neg4_0
add x16,x17,#320
st64b x0,[x16]
r88_lo_b8_p4_p
r88_neg4_8
st64b x8,[x30]
r88_up2_p
r88_pb_bar
r88_lo_b0_p6_p
r88_neg4_0
st64b x0,[x17]
r88_lo_b8_p4_n
r88_neg4_8
st64b x8,[x30]
r88_up3_p
r88_pb_bar
r88_lo_b0_p4_n
r88_neg4_0
add x16,x17,#256
st64b x0,[x16]
r88_lo_b8_p2_p
r88_neg4_8
st64b x8,[x17]
r88_up4_p
r88_pb_bar
r88_lo_b0_p2_p
r88_neg4_0
st64b x0,[x30]
r88_lo_b8_p8_n
r88_neg4_8
st64b x8,[x17]
add x17,x17,#64
.endm
.macro r88_t64_pb_pos_n
r88_up1_nb_n
r88_pb_bar
r88_lo_b0_p6_p
r88_neg4_0
st64b x0,[x30]
r88_lo_b8_p4_n
r88_neg4_8
add x16,x17,#320
st64b x8,[x16]
r88_up2_n
r88_pb_bar
r88_lo_b0_p6_n
r88_neg4_0
st64b x0,[x30]
r88_lo_b8_p4_p
r88_neg4_8
st64b x8,[x17]
r88_up3_n
r88_pb_bar
r88_lo_b0_p4_p
r88_neg4_0
st64b x0,[x17]
r88_lo_b8_p2_n
r88_neg4_8
add x16,x17,#256
st64b x8,[x16]
r88_up4_n
r88_pb_bar
r88_lo_b0_p2_n
r88_neg4_0
st64b x0,[x17]
r88_lo_b8_p8_p
r88_neg4_8
st64b x8,[x30]
add x17,x17,#64
.endm
.macro r88_t64_pb_pos_u8
r88_t64_pb_pos_p
r88_t64_pb_pos_p
r88_t64_pb_pos_p
r88_t64_pb_pos_p
r88_t64_pb_pos_n
r88_t64_pb_pos_n
r88_t64_pb_pos_n
r88_t64_pb_pos_n
.endm
.macro r88_t64_pb_pos_u32
r88_t64_pb_pos_u8
r88_t64_pb_pos_u8
r88_t64_pb_pos_u8
r88_t64_pb_pos_u8
.endm
.macro r88_t64_pb_pos_u64
r88_t64_pb_pos_u32
r88_t64_pb_pos_u32
.endm
.macro r88_t64_pb_pos_u128
r88_t64_pb_pos_u64
r88_t64_pb_pos_u64
.endm
.p2align 4
.globl _ntt60_v108_18x_r8x8_bot_pp_u128_ls64_asm
_ntt60_v108_18x_r8x8_bot_pp_u128_ls64_asm:
cbz x1,L88_pp_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#112]
stp x21,x22,[sp,#128]
stp x23,x24,[sp,#144]
stp x25,x26,[sp,#160]
stp x27,x28,[sp,#176]
stp x29,x30,[sp,#192]
str x9,[sp,#64]
mov x17,x0
mov x29,x3
ldr x28,[x2,#0]
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#80]
cbz x16,L88_pp_tl8_chk
L88_pp_u128:
r88_t64_pp_u128
ldr x16,[sp,#80]
subs x16,x16,#1
str x16,[sp,#80]
b.ne L88_pp_u128
L88_pp_tl8_chk:
ldr x16,[sp,#88]
cbz x16,L88_pp_exit
cmp x16,#8
b.lo L88_pp_tl4_en
sub x16,x16,#8
str x16,[sp,#88]
r88_t64_pp_u8
b L88_pp_tl8_chk
L88_pp_tl4_en:
cmp x16,#4
b.lo L88_pp_tlp
sub x16,x16,#4
str x16,[sp,#88]
r88_t64_pp_p
r88_t64_pp_p
r88_t64_pp_p
r88_t64_pp_p
ldr x16,[sp,#88]
cbz x16,L88_pp_exit
L88_pp_tln:
r88_t64_pp_n
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pp_tln
b L88_pp_exit
L88_pp_tlp:
r88_t64_pp_p
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pp_tlp
L88_pp_exit:
ldr x9,[sp,#64]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldp x27,x28,[sp,#176]
ldp x29,x30,[sp,#192]
mov sp,x9
L88_pp_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_r8x8_bot_bp_u128_ls64_asm
_ntt60_v108_18x_r8x8_bot_bp_u128_ls64_asm:
cbz x1,L88_bp_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#112]
stp x21,x22,[sp,#128]
stp x23,x24,[sp,#144]
stp x25,x26,[sp,#160]
stp x27,x28,[sp,#176]
stp x29,x30,[sp,#192]
str x9,[sp,#64]
mov x17,x0
mov x29,x3
ldp x28,x16,[x2,#0]
str x16,[sp,#72]
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#80]
cbz x16,L88_bp_tl8_chk
L88_bp_u128:
r88_t64_bp_u128
ldr x16,[sp,#80]
subs x16,x16,#1
str x16,[sp,#80]
b.ne L88_bp_u128
L88_bp_tl8_chk:
ldr x16,[sp,#88]
cbz x16,L88_bp_exit
cmp x16,#8
b.lo L88_bp_tl4_en
sub x16,x16,#8
str x16,[sp,#88]
r88_t64_bp_u8
b L88_bp_tl8_chk
L88_bp_tl4_en:
cmp x16,#4
b.lo L88_bp_tlp
sub x16,x16,#4
str x16,[sp,#88]
r88_t64_bp_p
r88_t64_bp_p
r88_t64_bp_p
r88_t64_bp_p
ldr x16,[sp,#88]
cbz x16,L88_bp_exit
L88_bp_tln:
r88_t64_bp_n
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_bp_tln
b L88_bp_exit
L88_bp_tlp:
r88_t64_bp_p
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_bp_tlp
L88_bp_exit:
ldr x9,[sp,#64]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldp x27,x28,[sp,#176]
ldp x29,x30,[sp,#192]
mov sp,x9
L88_bp_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_r8x8_bot_pb_u128_ls64_asm
_ntt60_v108_18x_r8x8_bot_pb_u128_ls64_asm:
cbz x1,L88_pb_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#112]
stp x21,x22,[sp,#128]
stp x23,x24,[sp,#144]
stp x25,x26,[sp,#160]
stp x27,x28,[sp,#176]
stp x29,x30,[sp,#192]
str x9,[sp,#64]
mov x17,x0
mov x29,x3
ldp x28,x16,[x2,#0]
str x16,[sp,#72]
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#80]
cbz x16,L88_pb_tl8_chk
L88_pb_u128:
r88_t64_pb_u128
ldr x16,[sp,#80]
subs x16,x16,#1
str x16,[sp,#80]
b.ne L88_pb_u128
L88_pb_tl8_chk:
ldr x16,[sp,#88]
cbz x16,L88_pb_exit
cmp x16,#8
b.lo L88_pb_tl4_en
sub x16,x16,#8
str x16,[sp,#88]
r88_t64_pb_u8
b L88_pb_tl8_chk
L88_pb_tl4_en:
cmp x16,#4
b.lo L88_pb_tlp
sub x16,x16,#4
str x16,[sp,#88]
r88_t64_pb_p
r88_t64_pb_p
r88_t64_pb_p
r88_t64_pb_p
ldr x16,[sp,#88]
cbz x16,L88_pb_exit
L88_pb_tln:
r88_t64_pb_n
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pb_tln
b L88_pb_exit
L88_pb_tlp:
r88_t64_pb_p
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pb_tlp
L88_pb_exit:
ldr x9,[sp,#64]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldp x27,x28,[sp,#176]
ldp x29,x30,[sp,#192]
mov sp,x9
L88_pb_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_r8x8_bot_pp_pos_u128_ls64_asm
_ntt60_v108_18x_r8x8_bot_pp_pos_u128_ls64_asm:
cbz x1,L88_pp_pos_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#112]
stp x21,x22,[sp,#128]
stp x23,x24,[sp,#144]
stp x25,x26,[sp,#160]
stp x27,x28,[sp,#176]
stp x29,x30,[sp,#192]
str x9,[sp,#64]
mov x17,x0
mov x29,x3
ldr x28,[x2,#0]
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#80]
cbz x16,L88_pp_pos_tl8_chk
L88_pp_pos_u128:
r88_t64_pp_pos_u128
ldr x16,[sp,#80]
subs x16,x16,#1
str x16,[sp,#80]
b.ne L88_pp_pos_u128
L88_pp_pos_tl8_chk:
ldr x16,[sp,#88]
cbz x16,L88_pp_pos_exit
cmp x16,#8
b.lo L88_pp_pos_tl4_en
sub x16,x16,#8
str x16,[sp,#88]
r88_t64_pp_pos_u8
b L88_pp_pos_tl8_chk
L88_pp_pos_tl4_en:
cmp x16,#4
b.lo L88_pp_pos_tlp
sub x16,x16,#4
str x16,[sp,#88]
r88_t64_pp_pos_p
r88_t64_pp_pos_p
r88_t64_pp_pos_p
r88_t64_pp_pos_p
ldr x16,[sp,#88]
cbz x16,L88_pp_pos_exit
L88_pp_pos_tln:
r88_t64_pp_pos_n
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pp_pos_tln
b L88_pp_pos_exit
L88_pp_pos_tlp:
r88_t64_pp_pos_p
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pp_pos_tlp
L88_pp_pos_exit:
ldr x9,[sp,#64]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldp x27,x28,[sp,#176]
ldp x29,x30,[sp,#192]
mov sp,x9
L88_pp_pos_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_r8x8_bot_bp_pos_u128_ls64_asm
_ntt60_v108_18x_r8x8_bot_bp_pos_u128_ls64_asm:
cbz x1,L88_bp_pos_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#112]
stp x21,x22,[sp,#128]
stp x23,x24,[sp,#144]
stp x25,x26,[sp,#160]
stp x27,x28,[sp,#176]
stp x29,x30,[sp,#192]
str x9,[sp,#64]
mov x17,x0
mov x29,x3
ldp x28,x16,[x2,#0]
str x16,[sp,#72]
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#80]
cbz x16,L88_bp_pos_tl8_chk
L88_bp_pos_u128:
r88_t64_bp_pos_u128
ldr x16,[sp,#80]
subs x16,x16,#1
str x16,[sp,#80]
b.ne L88_bp_pos_u128
L88_bp_pos_tl8_chk:
ldr x16,[sp,#88]
cbz x16,L88_bp_pos_exit
cmp x16,#8
b.lo L88_bp_pos_tl4_en
sub x16,x16,#8
str x16,[sp,#88]
r88_t64_bp_pos_u8
b L88_bp_pos_tl8_chk
L88_bp_pos_tl4_en:
cmp x16,#4
b.lo L88_bp_pos_tlp
sub x16,x16,#4
str x16,[sp,#88]
r88_t64_bp_pos_p
r88_t64_bp_pos_p
r88_t64_bp_pos_p
r88_t64_bp_pos_p
ldr x16,[sp,#88]
cbz x16,L88_bp_pos_exit
L88_bp_pos_tln:
r88_t64_bp_pos_n
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_bp_pos_tln
b L88_bp_pos_exit
L88_bp_pos_tlp:
r88_t64_bp_pos_p
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_bp_pos_tlp
L88_bp_pos_exit:
ldr x9,[sp,#64]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldp x27,x28,[sp,#176]
ldp x29,x30,[sp,#192]
mov sp,x9
L88_bp_pos_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_r8x8_bot_pb_pos_u128_ls64_asm
_ntt60_v108_18x_r8x8_bot_pb_pos_u128_ls64_asm:
cbz x1,L88_pb_pos_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#112]
stp x21,x22,[sp,#128]
stp x23,x24,[sp,#144]
stp x25,x26,[sp,#160]
stp x27,x28,[sp,#176]
stp x29,x30,[sp,#192]
str x9,[sp,#64]
mov x17,x0
mov x29,x3
ldp x28,x16,[x2,#0]
str x16,[sp,#72]
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#80]
cbz x16,L88_pb_pos_tl8_chk
L88_pb_pos_u128:
r88_t64_pb_pos_u128
ldr x16,[sp,#80]
subs x16,x16,#1
str x16,[sp,#80]
b.ne L88_pb_pos_u128
L88_pb_pos_tl8_chk:
ldr x16,[sp,#88]
cbz x16,L88_pb_pos_exit
cmp x16,#8
b.lo L88_pb_pos_tl4_en
sub x16,x16,#8
str x16,[sp,#88]
r88_t64_pb_pos_u8
b L88_pb_pos_tl8_chk
L88_pb_pos_tl4_en:
cmp x16,#4
b.lo L88_pb_pos_tlp
sub x16,x16,#4
str x16,[sp,#88]
r88_t64_pb_pos_p
r88_t64_pb_pos_p
r88_t64_pb_pos_p
r88_t64_pb_pos_p
ldr x16,[sp,#88]
cbz x16,L88_pb_pos_exit
L88_pb_pos_tln:
r88_t64_pb_pos_n
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pb_pos_tln
b L88_pb_pos_exit
L88_pb_pos_tlp:
r88_t64_pb_pos_p
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pb_pos_tlp
L88_pb_pos_exit:
ldr x9,[sp,#64]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldp x27,x28,[sp,#176]
ldp x29,x30,[sp,#192]
mov sp,x9
L88_pb_pos_ret:
ret
.macro r88_pb_bar_cached
smulh x16,x0,x19
msub x0,x16,x28,x0
smulh x16,x8,x19
msub x8,x16,x28,x8
.endm
.macro r88_lo_b0_perm_p6
r88_sbf x0, x4, x26, x27, x4, x0
r88_sbf x1, x5, x26, x27, x5, x1
r88_sbf x2, x6, x26, x27, x6, x2
r88_sbf x3, x7, x26, x27, x7, x3
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x0, x2, x20, x21, x2, x0
r88_sbf x1, x3, x20, x21, x3, x1
r88_sbf x4, x6, x22, x23, x6, x4
r88_sbf x5, x7, x22, x23, x7, x5
r88_sbf x0, x1, x24, x25, x1, x0
r88_sbf x6, x7, x26, x27, x7, x6
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x4, x5, x20, x21, x5, x4
r88_sbf x2, x3, x22, x23, x3, x2
.endm
.macro r88_lo_b8_perm_p4
r88_sbf x8, x12, x24, x25, x12, x8
r88_sbf x9, x13, x24, x25, x13, x9
r88_sbf x10, x14, x24, x25, x14, x10
r88_sbf x11, x15, x24, x25, x15, x11
r88_sbf x8, x10, x26, x27, x10, x8
r88_sbf x9, x11, x26, x27, x11, x9
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x12, x14, x20, x21, x14, x12
r88_sbf x13, x15, x20, x21, x15, x13
r88_sbf x8, x9, x22, x23, x9, x8
r88_sbf x14, x15, x24, x25, x15, x14
r88_sbf x12, x13, x26, x27, x13, x12
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x10, x11, x20, x21, x11, x10
.endm
.macro r88_lo_b0_perm_p4
r88_sbf x0, x4, x24, x25, x4, x0
r88_sbf x1, x5, x24, x25, x5, x1
r88_sbf x2, x6, x24, x25, x6, x2
r88_sbf x3, x7, x24, x25, x7, x3
r88_sbf x0, x2, x26, x27, x2, x0
r88_sbf x1, x3, x26, x27, x3, x1
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x4, x6, x20, x21, x6, x4
r88_sbf x5, x7, x20, x21, x7, x5
r88_sbf x0, x1, x22, x23, x1, x0
r88_sbf x6, x7, x24, x25, x7, x6
r88_sbf x4, x5, x26, x27, x5, x4
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x2, x3, x20, x21, x3, x2
.endm
.macro r88_lo_b8_perm_p2
r88_sbf x8, x12, x22, x23, x12, x8
r88_sbf x9, x13, x22, x23, x13, x9
r88_sbf x10, x14, x22, x23, x14, x10
r88_sbf x11, x15, x22, x23, x15, x11
r88_sbf x8, x10, x24, x25, x10, x8
r88_sbf x9, x11, x24, x25, x11, x9
r88_sbf x12, x14, x26, x27, x14, x12
r88_sbf x13, x15, x26, x27, x15, x13
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x8, x9, x20, x21, x9, x8
r88_sbf x14, x15, x22, x23, x15, x14
r88_sbf x12, x13, x24, x25, x13, x12
r88_sbf x10, x11, x26, x27, x11, x10
.endm
.macro r88_lo_b0_perm_p2
r88_sbf x0, x4, x22, x23, x4, x0
r88_sbf x1, x5, x22, x23, x5, x1
r88_sbf x2, x6, x22, x23, x6, x2
r88_sbf x3, x7, x22, x23, x7, x3
r88_sbf x0, x2, x24, x25, x2, x0
r88_sbf x1, x3, x24, x25, x3, x1
r88_sbf x4, x6, x26, x27, x6, x4
r88_sbf x5, x7, x26, x27, x7, x5
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x0, x1, x20, x21, x1, x0
r88_sbf x6, x7, x22, x23, x7, x6
r88_sbf x4, x5, x24, x25, x5, x4
r88_sbf x2, x3, x26, x27, x3, x2
.endm
.macro r88_lo_b8_perm_p8
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x8, x12, x20, x21, x12, x8
r88_sbf x9, x13, x20, x21, x13, x9
r88_sbf x10, x14, x20, x21, x14, x10
r88_sbf x11, x15, x20, x21, x15, x11
r88_sbf x8, x10, x22, x23, x10, x8
r88_sbf x9, x11, x22, x23, x11, x9
r88_sbf x12, x14, x24, x25, x14, x12
r88_sbf x13, x15, x24, x25, x15, x13
r88_sbf x8, x9, x26, x27, x9, x8
ld64b x20,[x29]
add x29,x29,#64
r88_sbf x14, x15, x20, x21, x15, x14
r88_sbf x12, x13, x22, x23, x13, x12
r88_sbf x10, x11, x24, x25, x11, x10
.endm
.macro r88_up1_bp_perm op
ld64b x20,[x29]
add x29,x29,#64
add x30,x17,#256
ld64b x0,[x17]
ld64b x8,[x30]
ldr x19,[sp,#72]
r88_bar8_pos
r88_bf8 x20, x21, \op
st64b x8,[x17]
st64b x0,[sp]
add x19,x17,#128
add x16,x17,#384
ld64b x0,[x19]
ld64b x8,[x16]
r88_bf8 x20, x21, \op
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, \op
st64b x8,[x17]
st64b x0,[x19]
add x17,x17,#64
add x30,x30,#64
ld64b x0,[x17]
ld64b x8,[x30]
r88_bf8 x20, x21, \op
st64b x8,[x17]
st64b x0,[x30]
add x16,x17,#128
add x30,x30,#128
ld64b x0,[x16]
ld64b x8,[x30]
r88_bf8 x20, x21, \op
st64b x0,[x30]
ld64b x0,[x17]
r88_bf8 x22, x23, \op
add x16,x17,#128
st64b x8,[x16]
ld64b x8,[x19]
r88_bf8s x24, x25, \op
.endm
.macro r88_up2_bp_perm op
add x19,x19,#128
ld64b x0,[sp]
ld64b x8,[x19]
r88_bf8 x22, x23, \op
st64b x8,[sp]
st64b x0,[x17]
add x19,x19,#64
ld64b x0,[x19]
ld64b x8,[x30]
r88_bf8 x22, x23, \op
st64b x8,[x30]
ld64b x8,[x17]
r88_bf8s x24, x25, \op
.endm
.macro r88_up3_bp_perm op
sub x17,x17,#64
sub x19,x19,#128
ld64b x0,[x17]
ld64b x8,[x19]
r88_bf8 x22, x23, \op
.endm
.macro r88_up4_bp_perm op
ld64b x20,[x29]
add x29,x29,#64
ld64b x0,[sp]
ld64b x8,[x30]
r88_bf8 x20, x21, \op
.endm
.macro r88_t64_bp_perm_p
r88_up1_bp_perm msub
r88_lo_b0_perm_p6
add x16,x17,#320
st64b x0,[x16]
r88_lo_b8_perm_p4
st64b x8,[x19]
r88_up2_bp_perm msub
r88_lo_b0_perm_p6
st64b x0,[x17]
r88_lo_b8_perm_p4
st64b x8,[x19]
r88_up3_bp_perm msub
r88_lo_b0_perm_p4
add x16,x17,#256
st64b x0,[x16]
r88_lo_b8_perm_p2
st64b x8,[x17]
r88_up4_bp_perm msub
r88_lo_b0_perm_p2
st64b x0,[x19]
r88_lo_b8_perm_p8
st64b x8,[x30]
add x17,x30,#64
.endm
.macro r88_t64_bp_perm_n
r88_up1_bp_perm madd
r88_lo_b0_perm_p6
st64b x0,[x19]
r88_lo_b8_perm_p4
add x16,x17,#320
st64b x8,[x16]
r88_up2_bp_perm madd
r88_lo_b0_perm_p6
st64b x0,[x19]
r88_lo_b8_perm_p4
st64b x8,[x17]
r88_up3_bp_perm madd
r88_lo_b0_perm_p4
st64b x0,[x17]
r88_lo_b8_perm_p2
add x16,x17,#256
st64b x8,[x16]
r88_up4_bp_perm madd
r88_lo_b0_perm_p2
st64b x0,[x30]
r88_lo_b8_perm_p8
st64b x8,[x19]
add x17,x30,#64
.endm
.macro r88_t64_bp_perm_u8
r88_t64_bp_perm_p
r88_t64_bp_perm_p
r88_t64_bp_perm_p
r88_t64_bp_perm_p
r88_t64_bp_perm_n
r88_t64_bp_perm_n
r88_t64_bp_perm_n
r88_t64_bp_perm_n
.endm
.macro r88_t64_bp_perm_u32
r88_t64_bp_perm_u8
r88_t64_bp_perm_u8
r88_t64_bp_perm_u8
r88_t64_bp_perm_u8
.endm
.macro r88_t64_bp_perm_u64
r88_t64_bp_perm_u32
r88_t64_bp_perm_u32
.endm
.macro r88_t64_bp_perm_u128
r88_t64_bp_perm_u64
r88_t64_bp_perm_u64
.endm
.macro r88_t64_pb_perm_p
r88_up1_nb_p
r88_pb_bar
r88_lo_b0_perm_p6
add x16,x17,#320
st64b x0,[x16]
r88_lo_b8_perm_p4
st64b x8,[x30]
r88_up2_p
r88_pb_bar_cached
r88_lo_b0_perm_p6
st64b x0,[x17]
r88_lo_b8_perm_p4
st64b x8,[x30]
r88_up3_p
r88_pb_bar_cached
r88_lo_b0_perm_p4
add x16,x17,#256
st64b x0,[x16]
r88_lo_b8_perm_p2
st64b x8,[x17]
r88_up4_p
r88_pb_bar_cached
r88_lo_b0_perm_p2
st64b x0,[x30]
r88_lo_b8_perm_p8
st64b x8,[x17]
add x17,x17,#64
.endm
.macro r88_t64_pb_perm_n
r88_up1_nb_n
r88_pb_bar
r88_lo_b0_perm_p6
st64b x0,[x30]
r88_lo_b8_perm_p4
add x16,x17,#320
st64b x8,[x16]
r88_up2_n
r88_pb_bar_cached
r88_lo_b0_perm_p6
st64b x0,[x30]
r88_lo_b8_perm_p4
st64b x8,[x17]
r88_up3_n
r88_pb_bar_cached
r88_lo_b0_perm_p4
st64b x0,[x17]
r88_lo_b8_perm_p2
add x16,x17,#256
st64b x8,[x16]
r88_up4_n
r88_pb_bar_cached
r88_lo_b0_perm_p2
st64b x0,[x17]
r88_lo_b8_perm_p8
st64b x8,[x30]
add x17,x17,#64
.endm
.macro r88_t64_pb_perm_u8
r88_t64_pb_perm_p
r88_t64_pb_perm_p
r88_t64_pb_perm_p
r88_t64_pb_perm_p
r88_t64_pb_perm_n
r88_t64_pb_perm_n
r88_t64_pb_perm_n
r88_t64_pb_perm_n
.endm
.macro r88_t64_pb_perm_u32
r88_t64_pb_perm_u8
r88_t64_pb_perm_u8
r88_t64_pb_perm_u8
r88_t64_pb_perm_u8
.endm
.macro r88_t64_pb_perm_u64
r88_t64_pb_perm_u32
r88_t64_pb_perm_u32
.endm
.macro r88_t64_pb_perm_u128
r88_t64_pb_perm_u64
r88_t64_pb_perm_u64
.endm
.p2align 4
.globl _ntt60_v110_18x_r8x8_bot_bp_perm_u128_ls64_asm
_ntt60_v110_18x_r8x8_bot_bp_perm_u128_ls64_asm:
cbz x1,L88_bpp_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#112]
stp x21,x22,[sp,#128]
stp x23,x24,[sp,#144]
stp x25,x26,[sp,#160]
stp x27,x28,[sp,#176]
stp x29,x30,[sp,#192]
str x9,[sp,#64]
mov x17,x0
mov x29,x3
ldp x28,x16,[x2,#0]
str x16,[sp,#72]
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#80]
cbz x16,L88_bpp_tl8_chk
L88_bpp_u128:
r88_t64_bp_perm_u128
ldr x16,[sp,#80]
subs x16,x16,#1
str x16,[sp,#80]
b.ne L88_bpp_u128
L88_bpp_tl8_chk:
ldr x16,[sp,#88]
cbz x16,L88_bpp_exit
cmp x16,#8
b.lo L88_bpp_tl4_en
sub x16,x16,#8
str x16,[sp,#88]
r88_t64_bp_perm_u8
b L88_bpp_tl8_chk
L88_bpp_tl4_en:
cmp x16,#4
b.lo L88_bpp_tlp
sub x16,x16,#4
str x16,[sp,#88]
r88_t64_bp_perm_p
r88_t64_bp_perm_p
r88_t64_bp_perm_p
r88_t64_bp_perm_p
ldr x16,[sp,#88]
cbz x16,L88_bpp_exit
L88_bpp_tln:
r88_t64_bp_perm_n
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_bpp_tln
b L88_bpp_exit
L88_bpp_tlp:
r88_t64_bp_perm_p
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_bpp_tlp
L88_bpp_exit:
ldr x9,[sp,#64]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldp x27,x28,[sp,#176]
ldp x29,x30,[sp,#192]
mov sp,x9
L88_bpp_ret:
ret
.p2align 4
.globl _ntt60_v110_18x_r8x8_bot_pb_perm_u128_ls64_asm
_ntt60_v110_18x_r8x8_bot_pb_perm_u128_ls64_asm:
cbz x1,L88_pbp_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#112]
stp x21,x22,[sp,#128]
stp x23,x24,[sp,#144]
stp x25,x26,[sp,#160]
stp x27,x28,[sp,#176]
stp x29,x30,[sp,#192]
str x9,[sp,#64]
mov x17,x0
mov x29,x3
ldp x28,x16,[x2,#0]
str x16,[sp,#72]
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#80]
cbz x16,L88_pbp_tl8_chk
L88_pbp_u128:
r88_t64_pb_perm_u128
ldr x16,[sp,#80]
subs x16,x16,#1
str x16,[sp,#80]
b.ne L88_pbp_u128
L88_pbp_tl8_chk:
ldr x16,[sp,#88]
cbz x16,L88_pbp_exit
cmp x16,#8
b.lo L88_pbp_tl4_en
sub x16,x16,#8
str x16,[sp,#88]
r88_t64_pb_perm_u8
b L88_pbp_tl8_chk
L88_pbp_tl4_en:
cmp x16,#4
b.lo L88_pbp_tlp
sub x16,x16,#4
str x16,[sp,#88]
r88_t64_pb_perm_p
r88_t64_pb_perm_p
r88_t64_pb_perm_p
r88_t64_pb_perm_p
ldr x16,[sp,#88]
cbz x16,L88_pbp_exit
L88_pbp_tln:
r88_t64_pb_perm_n
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pbp_tln
b L88_pbp_exit
L88_pbp_tlp:
r88_t64_pb_perm_p
ldr x16,[sp,#88]
subs x16,x16,#1
str x16,[sp,#88]
b.ne L88_pbp_tlp
L88_pbp_exit:
ldr x9,[sp,#64]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldp x27,x28,[sp,#176]
ldp x29,x30,[sp,#192]
mov sp,x9
L88_pbp_ret:
ret
