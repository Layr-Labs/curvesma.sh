// Track W45 r4x4x4_v105_18x_bot_ls64.s: Fused 6-bit 64e In-Reg Radix-4x4x4 Bottom.
// Upgrades: bar_pos on bpp/pbp/ppb (-8 Ir/64e on ppb, -2 Ir/64e on pbp), u16 unroll, x30 counter on ppp.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro f4_bf8 rw, rsh, op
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
.macro f4_bar8_pos
smulh x16,x0,x30
msub x0,x16,x28,x0
smulh x16,x1,x30
msub x1,x16,x28,x1
smulh x16,x2,x30
msub x2,x16,x28,x2
smulh x16,x3,x30
msub x3,x16,x28,x3
smulh x16,x4,x30
msub x4,x16,x28,x4
smulh x16,x5,x30
msub x5,x16,x28,x5
smulh x16,x6,x30
msub x6,x16,x28,x6
smulh x16,x7,x30
msub x7,x16,x28,x7
.endm
.macro f444_s0_p_p
ld64b x20,[x29]
add x29,x29,#64
add x26,x17,#128
add x27,x17,#256
add x19,x17,#384
ld64b x0,[x17]
ld64b x8,[x27]
f4_bf8 x20, x21, msub
st64b x0,[sp]
st64b x8,[x17]
ld64b x0,[x26]
ld64b x8,[x19]
f4_bf8 x20, x21, msub
st64b x0,[x19]
ld64b x0,[x17]
f4_bf8 x22, x23, msub
st64b x8,[x17]
st64b x0,[x27]
ld64b x0,[sp]
ld64b x8,[x19]
f4_bf8 x24, x25, msub
st64b x8,[x19]
st64b x0,[x26]
add x17,x17,#64
add x26,x26,#64
add x27,x27,#64
add x19,x19,#64
ld64b x0,[x17]
ld64b x8,[x27]
f4_bf8 x20, x21, msub
st64b x0,[sp]
st64b x8,[x17]
ld64b x0,[x26]
ld64b x8,[x19]
f4_bf8 x20, x21, msub
st64b x0,[x19]
ld64b x0,[x17]
f4_bf8 x22, x23, msub
st64b x8,[x17]
st64b x0,[x27]
ld64b x0,[sp]
ld64b x8,[x19]
f4_bf8 x24, x25, msub
st64b x0,[x26]
.endm
.macro f444_s0_p_n
ld64b x20,[x29]
add x29,x29,#64
add x26,x17,#128
add x27,x17,#256
add x19,x17,#384
ld64b x0,[x17]
ld64b x8,[x27]
f4_bf8 x20, x21, madd
st64b x0,[sp]
st64b x8,[x17]
ld64b x0,[x26]
ld64b x8,[x19]
f4_bf8 x20, x21, madd
st64b x0,[x19]
ld64b x0,[x17]
f4_bf8 x22, x23, madd
st64b x8,[x27]
st64b x0,[x17]
ld64b x0,[sp]
ld64b x8,[x19]
f4_bf8 x24, x25, madd
st64b x8,[x26]
st64b x0,[x19]
add x17,x17,#64
add x26,x26,#64
add x27,x27,#64
add x19,x19,#64
ld64b x0,[x17]
ld64b x8,[x27]
f4_bf8 x20, x21, madd
st64b x0,[sp]
st64b x8,[x17]
ld64b x0,[x26]
ld64b x8,[x19]
f4_bf8 x20, x21, madd
st64b x0,[x19]
ld64b x0,[x17]
f4_bf8 x22, x23, madd
st64b x8,[x27]
st64b x0,[x17]
ld64b x0,[sp]
ld64b x8,[x19]
f4_bf8 x24, x25, madd
st64b x0,[x19]
.endm
.macro f444_s0_b_p
ld64b x20,[x29]
add x29,x29,#64
add x26,x17,#128
add x27,x17,#256
add x19,x17,#384
ld64b x0,[x17]
ld64b x8,[x27]
f4_bar8_pos
f4_bf8 x20, x21, msub
st64b x0,[sp]
st64b x8,[x17]
ld64b x0,[x26]
ld64b x8,[x19]
f4_bf8 x20, x21, msub
st64b x0,[x19]
ld64b x0,[x17]
f4_bf8 x22, x23, msub
st64b x8,[x17]
st64b x0,[x27]
ld64b x0,[sp]
ld64b x8,[x19]
f4_bf8 x24, x25, msub
st64b x8,[x19]
st64b x0,[x26]
add x17,x17,#64
add x26,x26,#64
add x27,x27,#64
add x19,x19,#64
ld64b x0,[x17]
ld64b x8,[x27]
f4_bar8_pos
f4_bf8 x20, x21, msub
st64b x0,[sp]
st64b x8,[x17]
ld64b x0,[x26]
ld64b x8,[x19]
f4_bf8 x20, x21, msub
st64b x0,[x19]
ld64b x0,[x17]
f4_bf8 x22, x23, msub
st64b x8,[x17]
st64b x0,[x27]
ld64b x0,[sp]
ld64b x8,[x19]
f4_bf8 x24, x25, msub
st64b x0,[x26]
.endm
.macro f444_s0_b_n
ld64b x20,[x29]
add x29,x29,#64
add x26,x17,#128
add x27,x17,#256
add x19,x17,#384
ld64b x0,[x17]
ld64b x8,[x27]
f4_bar8_pos
f4_bf8 x20, x21, madd
st64b x0,[sp]
st64b x8,[x17]
ld64b x0,[x26]
ld64b x8,[x19]
f4_bf8 x20, x21, madd
st64b x0,[x19]
ld64b x0,[x17]
f4_bf8 x22, x23, madd
st64b x8,[x27]
st64b x0,[x17]
ld64b x0,[sp]
ld64b x8,[x19]
f4_bf8 x24, x25, madd
st64b x8,[x26]
st64b x0,[x19]
add x17,x17,#64
add x26,x26,#64
add x27,x27,#64
add x19,x19,#64
ld64b x0,[x17]
ld64b x8,[x27]
f4_bar8_pos
f4_bf8 x20, x21, madd
st64b x0,[sp]
st64b x8,[x17]
ld64b x0,[x26]
ld64b x8,[x19]
f4_bf8 x20, x21, madd
st64b x0,[x19]
ld64b x0,[x17]
f4_bf8 x22, x23, madd
st64b x8,[x27]
st64b x0,[x17]
ld64b x0,[sp]
ld64b x8,[x19]
f4_bf8 x24, x25, madd
st64b x0,[x19]
.endm
.macro q4_bf12 r0, r1, r2, r3, w2, s2, op
smulh x16,\r2,\s2
madd x19,\r2,\w2,\r0
\op x19,x16,x28,x19
sub \r0,x19,\r0,lsl #1
smulh x16,\r3,\s2
madd \r2,\r3,\w2,\r1
\op \r2,x16,x28,\r2
sub \r1,\r2,\r1,lsl #1
.endm
.macro q4_bf4_p r0, r1, r3, jw, sj
smulh x16,\r1,\sj
madd \r3,\r1,\jw,\r0
msub \r3,x16,x28,\r3
sub \r1,\r3,\r0,lsl #1
.endm
.macro q4_bf3_p r0, r2, w1, s1
smulh x16,\r2,\s1
madd \r0,\r2,\w1,x19
msub \r0,x16,x28,\r0
sub \r2,\r0,x19,lsl #1
.endm
.macro q4_bf4_n r0, r1, r3, jw, sj
smulh x16,\r1,\sj
madd \r1,\r1,\jw,\r0
madd \r1,x16,x28,\r1
sub \r3,\r1,\r0,lsl #1
.endm
.macro q4_bf3_n r0, r2, w1, s1
smulh x16,\r2,\s1
madd \r2,\r2,\w1,x19
madd \r2,x16,x28,\r2
sub \r0,\r2,x19,lsl #1
.endm
.macro q4_full_p r0, r1, r2, r3, w2, s2, w1, s1, jw, sj
q4_bf12 \r0, \r1, \r2, \r3, \w2, \s2, msub
q4_bf4_p \r0, \r1, \r3, \jw, \sj
q4_bf3_p \r0, \r2, \w1, \s1
.endm
.macro q4_full_n r0, r1, r2, r3, w2, s2, w1, s1, jw, sj
q4_bf12 \r0, \r1, \r2, \r3, \w2, \s2, madd
q4_bf4_n \r0, \r1, \r3, \jw, \sj
q4_bf3_n \r0, \r2, \w1, \s1
.endm
.macro r4x4_sa_p
q4_full_p x0, x4, x8, x12, x20, x21, x22, x23, x24, x25
q4_full_p x1, x5, x9, x13, x20, x21, x22, x23, x24, x25
q4_full_p x2, x6, x10, x14, x20, x21, x22, x23, x24, x25
q4_full_p x3, x7, x11, x15, x20, x21, x22, x23, x24, x25
.endm
.macro r4x4_sa_n
q4_full_n x0, x4, x8, x12, x20, x21, x22, x23, x24, x25
q4_full_n x1, x5, x9, x13, x20, x21, x22, x23, x24, x25
q4_full_n x2, x6, x10, x14, x20, x21, x22, x23, x24, x25
q4_full_n x3, x7, x11, x15, x20, x21, x22, x23, x24, x25
.endm
.macro r4x4_bar_a_pos
smulh x16,x0,x30
msub x0,x16,x28,x0
smulh x16,x1,x30
msub x1,x16,x28,x1
smulh x16,x2,x30
msub x2,x16,x28,x2
smulh x16,x3,x30
msub x3,x16,x28,x3
.endm
.macro r4x4_sb_nb
ld64b x20,[x29]
add x29,x29,#64
q4_full_p x0, x1, x2, x3, x20, x21, x22, x23, x24, x25
q4_bf12 x4, x5, x6, x7, x26, x27, msub
ld64b x20,[x29]
add x29,x29,#64
q4_bf4_p x4, x5, x7, x22, x23
q4_bf3_p x4, x6, x20, x21
q4_bf12 x8, x9, x10, x11, x24, x25, madd
q4_bf4_n x8, x9, x11, x26, x27
ld64b x20,[x29]
add x29,x29,#64
q4_bf3_n x8, x10, x20, x21
q4_full_n x12, x13, x14, x15, x22, x23, x24, x25, x26, x27
.endm
.macro r4x4_sb_bar_pos
smulh x16,x0,x30
msub x0,x16,x28,x0
smulh x16,x4,x30
msub x4,x16,x28,x4
smulh x16,x8,x30
msub x8,x16,x28,x8
smulh x16,x12,x30
msub x12,x16,x28,x12
r4x4_sb_nb
.endm
.macro r4x4_neg_pos
neg x2,x2
neg x3,x3
neg x6,x6
neg x7,x7
neg x10,x10
neg x11,x11
neg x14,x14
neg x15,x15
.endm
.macro t64_ppp_p
f444_s0_p_p
add x17,x17,#320
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#320
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#320
.endm
.macro t64_ppp_n
f444_s0_p_n
add x17,x17,#64
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
.endm
.macro t64_ppp_u8
t64_ppp_p
t64_ppp_p
t64_ppp_p
t64_ppp_p
t64_ppp_n
t64_ppp_n
t64_ppp_n
t64_ppp_n
.endm
.macro t64_bpp_p
f444_s0_b_p
add x17,x17,#320
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#320
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#320
.endm
.macro t64_bpp_n
f444_s0_b_n
add x17,x17,#64
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
.endm
.macro t64_bpp_u8
t64_bpp_p
t64_bpp_p
t64_bpp_p
t64_bpp_p
t64_bpp_n
t64_bpp_n
t64_bpp_n
t64_bpp_n
.endm
.macro t64_pbp_p
f444_s0_p_p
add x17,x17,#320
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#320
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#320
.endm
.macro t64_pbp_n
f444_s0_p_n
add x17,x17,#64
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
.endm
.macro t64_pbp_u8
t64_pbp_p
t64_pbp_p
t64_pbp_p
t64_pbp_p
t64_pbp_n
t64_pbp_n
t64_pbp_n
t64_pbp_n
.endm
.macro t64_ppb_p
f444_s0_p_p
add x17,x17,#320
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#320
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#320
.endm
.macro t64_ppb_n
f444_s0_p_n
add x17,x17,#64
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
.endm
.macro t64_ppb_u8
t64_ppb_p
t64_ppb_p
t64_ppb_p
t64_ppb_p
t64_ppb_n
t64_ppb_n
t64_ppb_n
t64_ppb_n
.endm
.macro t64_bpp_pos_p
f444_s0_b_p
add x17,x17,#320
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#320
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#320
.endm
.macro t64_bpp_pos_n
f444_s0_b_n
add x17,x17,#64
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
.endm
.macro t64_bpp_pos_u8
t64_bpp_pos_p
t64_bpp_pos_p
t64_bpp_pos_p
t64_bpp_pos_p
t64_bpp_pos_n
t64_bpp_pos_n
t64_bpp_pos_n
t64_bpp_pos_n
.endm
.macro t64_pbp_pos_p
f444_s0_p_p
add x17,x17,#320
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#320
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#320
.endm
.macro t64_pbp_pos_n
f444_s0_p_n
add x17,x17,#64
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a_pos
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
.endm
.macro t64_pbp_pos_u8
t64_pbp_pos_p
t64_pbp_pos_p
t64_pbp_pos_p
t64_pbp_pos_p
t64_pbp_pos_n
t64_pbp_pos_n
t64_pbp_pos_n
t64_pbp_pos_n
.endm
.macro t64_ppb_pos_p
f444_s0_p_p
add x17,x17,#320
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar_pos
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar_pos
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#320
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar_pos
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar_pos
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#320
.endm
.macro t64_ppb_pos_n
f444_s0_p_n
add x17,x17,#64
ld64b x0,[x17]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar_pos
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
sub x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar_pos
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#192
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar_pos
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar_pos
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
.endm
.macro t64_ppb_pos_u8
t64_ppb_pos_p
t64_ppb_pos_p
t64_ppb_pos_p
t64_ppb_pos_p
t64_ppb_pos_n
t64_ppb_pos_n
t64_ppb_pos_n
t64_ppb_pos_n
.endm
.p2align 4
.globl _ntt60_v105_18x_r4x4x4_bot_ppp_u16_ls64_asm
_ntt60_v105_18x_r4x4x4_bot_ppp_u16_ls64_asm:
cbz x1,L444_ppp_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
mov x17,x0
mov x29,x3
ldr x28,[x2,#0]
lsr x16,x1,#4
and x15,x1,#15
stp x16,x15,[sp,#176]
cbz x16,L444_ppp_tl8_chk
mov x30,x16
L444_ppp_u16:
t64_ppp_u8
t64_ppp_u8
subs x30,x30,#1
b.ne L444_ppp_u16
L444_ppp_tl8_chk:
ldr x16,[sp,#184]
cbz x16,L444_ppp_exit
cmp x16,#8
b.lo L444_ppp_tl4_en
sub x16,x16,#8
str x16,[sp,#184]
t64_ppp_u8
ldr x16,[sp,#184]
cbz x16,L444_ppp_exit
L444_ppp_tl4_en:
cmp x16,#4
b.lo L444_ppp_tlp
sub x16,x16,#4
str x16,[sp,#184]
t64_ppp_p
t64_ppp_p
t64_ppp_p
t64_ppp_p
ldr x16,[sp,#184]
cbz x16,L444_ppp_exit
L444_ppp_tln:
t64_ppp_n
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_ppp_tln
b L444_ppp_exit
L444_ppp_tlp:
t64_ppp_p
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_ppp_tlp
L444_ppp_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L444_ppp_ret:
ret
.p2align 4
.globl _ntt60_v105_18x_r4x4x4_bot_bpp_u16_ls64_asm
_ntt60_v105_18x_r4x4x4_bot_bpp_u16_ls64_asm:
cbz x1,L444_bpp_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#4
and x15,x1,#15
stp x16,x15,[sp,#176]
cbz x16,L444_bpp_tl8_chk
L444_bpp_u16:
t64_bpp_u8
t64_bpp_u8
ldr x16,[sp,#176]
subs x16,x16,#1
str x16,[sp,#176]
b.ne L444_bpp_u16
L444_bpp_tl8_chk:
ldr x16,[sp,#184]
cbz x16,L444_bpp_exit
cmp x16,#8
b.lo L444_bpp_tl4_en
sub x16,x16,#8
str x16,[sp,#184]
t64_bpp_u8
ldr x16,[sp,#184]
cbz x16,L444_bpp_exit
L444_bpp_tl4_en:
cmp x16,#4
b.lo L444_bpp_tlp
sub x16,x16,#4
str x16,[sp,#184]
t64_bpp_p
t64_bpp_p
t64_bpp_p
t64_bpp_p
ldr x16,[sp,#184]
cbz x16,L444_bpp_exit
L444_bpp_tln:
t64_bpp_n
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_bpp_tln
b L444_bpp_exit
L444_bpp_tlp:
t64_bpp_p
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_bpp_tlp
L444_bpp_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L444_bpp_ret:
ret
.p2align 4
.globl _ntt60_v105_18x_r4x4x4_bot_pbp_u16_ls64_asm
_ntt60_v105_18x_r4x4x4_bot_pbp_u16_ls64_asm:
cbz x1,L444_pbp_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#4
and x15,x1,#15
stp x16,x15,[sp,#176]
cbz x16,L444_pbp_tl8_chk
L444_pbp_u16:
t64_pbp_u8
t64_pbp_u8
ldr x16,[sp,#176]
subs x16,x16,#1
str x16,[sp,#176]
b.ne L444_pbp_u16
L444_pbp_tl8_chk:
ldr x16,[sp,#184]
cbz x16,L444_pbp_exit
cmp x16,#8
b.lo L444_pbp_tl4_en
sub x16,x16,#8
str x16,[sp,#184]
t64_pbp_u8
ldr x16,[sp,#184]
cbz x16,L444_pbp_exit
L444_pbp_tl4_en:
cmp x16,#4
b.lo L444_pbp_tlp
sub x16,x16,#4
str x16,[sp,#184]
t64_pbp_p
t64_pbp_p
t64_pbp_p
t64_pbp_p
ldr x16,[sp,#184]
cbz x16,L444_pbp_exit
L444_pbp_tln:
t64_pbp_n
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_pbp_tln
b L444_pbp_exit
L444_pbp_tlp:
t64_pbp_p
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_pbp_tlp
L444_pbp_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L444_pbp_ret:
ret
.p2align 4
.globl _ntt60_v105_18x_r4x4x4_bot_ppb_u16_ls64_asm
_ntt60_v105_18x_r4x4x4_bot_ppb_u16_ls64_asm:
cbz x1,L444_ppb_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#4
and x15,x1,#15
stp x16,x15,[sp,#176]
cbz x16,L444_ppb_tl8_chk
L444_ppb_u16:
t64_ppb_u8
t64_ppb_u8
ldr x16,[sp,#176]
subs x16,x16,#1
str x16,[sp,#176]
b.ne L444_ppb_u16
L444_ppb_tl8_chk:
ldr x16,[sp,#184]
cbz x16,L444_ppb_exit
cmp x16,#8
b.lo L444_ppb_tl4_en
sub x16,x16,#8
str x16,[sp,#184]
t64_ppb_u8
ldr x16,[sp,#184]
cbz x16,L444_ppb_exit
L444_ppb_tl4_en:
cmp x16,#4
b.lo L444_ppb_tlp
sub x16,x16,#4
str x16,[sp,#184]
t64_ppb_p
t64_ppb_p
t64_ppb_p
t64_ppb_p
ldr x16,[sp,#184]
cbz x16,L444_ppb_exit
L444_ppb_tln:
t64_ppb_n
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_ppb_tln
b L444_ppb_exit
L444_ppb_tlp:
t64_ppb_p
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_ppb_tlp
L444_ppb_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L444_ppb_ret:
ret
.p2align 4
.globl _ntt60_v105_18x_r4x4x4_bot_bpp_pos_u16_ls64_asm
_ntt60_v105_18x_r4x4x4_bot_bpp_pos_u16_ls64_asm:
cbz x1,L444_bpp_pos_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#4
and x15,x1,#15
stp x16,x15,[sp,#176]
cbz x16,L444_bpp_pos_tl8_chk
L444_bpp_pos_u16:
t64_bpp_pos_u8
t64_bpp_pos_u8
ldr x16,[sp,#176]
subs x16,x16,#1
str x16,[sp,#176]
b.ne L444_bpp_pos_u16
L444_bpp_pos_tl8_chk:
ldr x16,[sp,#184]
cbz x16,L444_bpp_pos_exit
cmp x16,#8
b.lo L444_bpp_pos_tl4_en
sub x16,x16,#8
str x16,[sp,#184]
t64_bpp_pos_u8
ldr x16,[sp,#184]
cbz x16,L444_bpp_pos_exit
L444_bpp_pos_tl4_en:
cmp x16,#4
b.lo L444_bpp_pos_tlp
sub x16,x16,#4
str x16,[sp,#184]
t64_bpp_pos_p
t64_bpp_pos_p
t64_bpp_pos_p
t64_bpp_pos_p
ldr x16,[sp,#184]
cbz x16,L444_bpp_pos_exit
L444_bpp_pos_tln:
t64_bpp_pos_n
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_bpp_pos_tln
b L444_bpp_pos_exit
L444_bpp_pos_tlp:
t64_bpp_pos_p
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_bpp_pos_tlp
L444_bpp_pos_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L444_bpp_pos_ret:
ret
.p2align 4
.globl _ntt60_v105_18x_r4x4x4_bot_pbp_pos_u16_ls64_asm
_ntt60_v105_18x_r4x4x4_bot_pbp_pos_u16_ls64_asm:
cbz x1,L444_pbp_pos_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#4
and x15,x1,#15
stp x16,x15,[sp,#176]
cbz x16,L444_pbp_pos_tl8_chk
L444_pbp_pos_u16:
t64_pbp_pos_u8
t64_pbp_pos_u8
ldr x16,[sp,#176]
subs x16,x16,#1
str x16,[sp,#176]
b.ne L444_pbp_pos_u16
L444_pbp_pos_tl8_chk:
ldr x16,[sp,#184]
cbz x16,L444_pbp_pos_exit
cmp x16,#8
b.lo L444_pbp_pos_tl4_en
sub x16,x16,#8
str x16,[sp,#184]
t64_pbp_pos_u8
ldr x16,[sp,#184]
cbz x16,L444_pbp_pos_exit
L444_pbp_pos_tl4_en:
cmp x16,#4
b.lo L444_pbp_pos_tlp
sub x16,x16,#4
str x16,[sp,#184]
t64_pbp_pos_p
t64_pbp_pos_p
t64_pbp_pos_p
t64_pbp_pos_p
ldr x16,[sp,#184]
cbz x16,L444_pbp_pos_exit
L444_pbp_pos_tln:
t64_pbp_pos_n
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_pbp_pos_tln
b L444_pbp_pos_exit
L444_pbp_pos_tlp:
t64_pbp_pos_p
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_pbp_pos_tlp
L444_pbp_pos_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L444_pbp_pos_ret:
ret
.p2align 4
.globl _ntt60_v105_18x_r4x4x4_bot_ppb_pos_u16_ls64_asm
_ntt60_v105_18x_r4x4x4_bot_ppb_pos_u16_ls64_asm:
cbz x1,L444_ppb_pos_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#4
and x15,x1,#15
stp x16,x15,[sp,#176]
cbz x16,L444_ppb_pos_tl8_chk
L444_ppb_pos_u16:
t64_ppb_pos_u8
t64_ppb_pos_u8
ldr x16,[sp,#176]
subs x16,x16,#1
str x16,[sp,#176]
b.ne L444_ppb_pos_u16
L444_ppb_pos_tl8_chk:
ldr x16,[sp,#184]
cbz x16,L444_ppb_pos_exit
cmp x16,#8
b.lo L444_ppb_pos_tl4_en
sub x16,x16,#8
str x16,[sp,#184]
t64_ppb_pos_u8
ldr x16,[sp,#184]
cbz x16,L444_ppb_pos_exit
L444_ppb_pos_tl4_en:
cmp x16,#4
b.lo L444_ppb_pos_tlp
sub x16,x16,#4
str x16,[sp,#184]
t64_ppb_pos_p
t64_ppb_pos_p
t64_ppb_pos_p
t64_ppb_pos_p
ldr x16,[sp,#184]
cbz x16,L444_ppb_pos_exit
L444_ppb_pos_tln:
t64_ppb_pos_n
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_ppb_pos_tln
b L444_ppb_pos_exit
L444_ppb_pos_tlp:
t64_ppb_pos_p
ldr x16,[sp,#184]
subs x16,x16,#1
str x16,[sp,#184]
b.ne L444_ppb_pos_tlp
L444_ppb_pos_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
L444_ppb_pos_ret:
ret
