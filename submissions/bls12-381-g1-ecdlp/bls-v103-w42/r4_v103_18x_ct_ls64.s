// Track W42 r4_v103_18x_ct_ls64.s: Scalar ARMv8.7-A +ls64 Radix-4 Fused-Shoup CT + In-Reg Radix-4x4.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro r4_bf8 rw, rsh, op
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
.macro r4_bar8 rmu, op
smulh x16,x0,\rmu
\op x0,x16,x28,x0
smulh x16,x1,\rmu
\op x1,x16,x28,x1
smulh x16,x2,\rmu
\op x2,x16,x28,x2
smulh x16,x3,\rmu
\op x3,x16,x28,x3
smulh x16,x4,\rmu
\op x4,x16,x28,x4
smulh x16,x5,\rmu
\op x5,x16,x28,x5
smulh x16,x6,\rmu
\op x6,x16,x28,x6
smulh x16,x7,\rmu
\op x7,x16,x28,x7
.endm
.macro r4_bar8_hi rmu, op
smulh x16,x8,\rmu
\op x8,x16,x28,x8
smulh x16,x9,\rmu
\op x9,x16,x28,x9
smulh x16,x10,\rmu
\op x10,x16,x28,x10
smulh x16,x11,\rmu
\op x11,x16,x28,x11
smulh x16,x12,\rmu
\op x12,x16,x28,x12
smulh x16,x13,\rmu
\op x13,x16,x28,x13
smulh x16,x14,\rmu
\op x14,x16,x28,x14
smulh x16,x15,\rmu
\op x15,x16,x28,x15
.endm
.macro r4_pbf8_ab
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
.endm
.macro r4_st_nb_p
ld64b x0,[x20]
ld64b x8,[x24]
r4_bf8 x19, x21, msub
st64b x0,[sp]
st64b x8,[x20]
ld64b x0,[x23]
ld64b x8,[x25]
r4_bf8 x19, x21, msub
st64b x0,[x25]
ld64b x0,[x20]
r4_bf8 x26, x29, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[sp]
ld64b x8,[x25]
r4_bf8 x30, x22, msub
st64b x8,[x25]
st64b x0,[x23]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
.endm
.macro r4_st_nb_p_end
ld64b x0,[x20]
ld64b x8,[x24]
r4_bf8 x19, x21, msub
st64b x0,[sp]
st64b x8,[x20]
ld64b x0,[x23]
ld64b x8,[x25]
r4_bf8 x19, x21, msub
st64b x0,[x25]
ld64b x0,[x20]
r4_bf8 x26, x29, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[sp]
ld64b x8,[x25]
r4_bf8 x30, x22, msub
st64b x8,[x25]
st64b x0,[x23]
add x25,x25,#64
.endm
.macro r4_u4_nb_p
r4_st_nb_p
r4_st_nb_p
r4_st_nb_p
r4_st_nb_p
.endm
.macro r4_u16_nb_p
r4_u4_nb_p
r4_u4_nb_p
r4_u4_nb_p
r4_u4_nb_p
.endm
.macro r4_nv8_nb_p
r4_u4_nb_p
r4_st_nb_p
r4_st_nb_p
r4_st_nb_p
r4_st_nb_p_end
.endm
.macro r4_st_nb_n
ld64b x0,[x20]
ld64b x8,[x24]
r4_bf8 x19, x21, madd
st64b x0,[sp]
st64b x8,[x20]
ld64b x0,[x23]
ld64b x8,[x25]
r4_bf8 x19, x21, madd
st64b x0,[x25]
ld64b x0,[x20]
r4_bf8 x26, x29, madd
st64b x8,[x24]
st64b x0,[x20]
ld64b x0,[sp]
ld64b x8,[x25]
r4_bf8 x30, x22, madd
st64b x8,[x23]
st64b x0,[x25]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
.endm
.macro r4_st_nb_n_end
ld64b x0,[x20]
ld64b x8,[x24]
r4_bf8 x19, x21, madd
st64b x0,[sp]
st64b x8,[x20]
ld64b x0,[x23]
ld64b x8,[x25]
r4_bf8 x19, x21, madd
st64b x0,[x25]
ld64b x0,[x20]
r4_bf8 x26, x29, madd
st64b x8,[x24]
st64b x0,[x20]
ld64b x0,[sp]
ld64b x8,[x25]
r4_bf8 x30, x22, madd
st64b x8,[x23]
st64b x0,[x25]
add x25,x25,#64
.endm
.macro r4_u4_nb_n
r4_st_nb_n
r4_st_nb_n
r4_st_nb_n
r4_st_nb_n
.endm
.macro r4_u16_nb_n
r4_u4_nb_n
r4_u4_nb_n
r4_u4_nb_n
r4_u4_nb_n
.endm
.macro r4_nv8_nb_n
r4_u4_nb_n
r4_st_nb_n
r4_st_nb_n
r4_st_nb_n
r4_st_nb_n_end
.endm
.macro r4_st_b_p
ld64b x0,[x20]
ld64b x8,[x24]
r4_bar8 x17, msub
r4_bf8 x19, x21, msub
st64b x0,[sp]
st64b x8,[x20]
ld64b x0,[x23]
ld64b x8,[x25]
r4_bf8 x19, x21, msub
st64b x0,[x25]
ld64b x0,[x20]
r4_bf8 x26, x29, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[sp]
ld64b x8,[x25]
r4_bf8 x30, x22, msub
st64b x8,[x25]
st64b x0,[x23]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
.endm
.macro r4_st_b_p_end
ld64b x0,[x20]
ld64b x8,[x24]
r4_bar8 x17, msub
r4_bf8 x19, x21, msub
st64b x0,[sp]
st64b x8,[x20]
ld64b x0,[x23]
ld64b x8,[x25]
r4_bf8 x19, x21, msub
st64b x0,[x25]
ld64b x0,[x20]
r4_bf8 x26, x29, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[sp]
ld64b x8,[x25]
r4_bf8 x30, x22, msub
st64b x8,[x25]
st64b x0,[x23]
add x25,x25,#64
.endm
.macro r4_u4_b_p
r4_st_b_p
r4_st_b_p
r4_st_b_p
r4_st_b_p
.endm
.macro r4_u16_b_p
r4_u4_b_p
r4_u4_b_p
r4_u4_b_p
r4_u4_b_p
.endm
.macro r4_nv8_b_p
r4_u4_b_p
r4_st_b_p
r4_st_b_p
r4_st_b_p
r4_st_b_p_end
.endm
.macro r4_st_b_n
ld64b x0,[x20]
ld64b x8,[x24]
r4_bar8 x17, madd
r4_bf8 x19, x21, madd
st64b x0,[sp]
st64b x8,[x20]
ld64b x0,[x23]
ld64b x8,[x25]
r4_bf8 x19, x21, madd
st64b x0,[x25]
ld64b x0,[x20]
r4_bf8 x26, x29, madd
st64b x8,[x24]
st64b x0,[x20]
ld64b x0,[sp]
ld64b x8,[x25]
r4_bf8 x30, x22, madd
st64b x8,[x23]
st64b x0,[x25]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
.endm
.macro r4_st_b_n_end
ld64b x0,[x20]
ld64b x8,[x24]
r4_bar8 x17, madd
r4_bf8 x19, x21, madd
st64b x0,[sp]
st64b x8,[x20]
ld64b x0,[x23]
ld64b x8,[x25]
r4_bf8 x19, x21, madd
st64b x0,[x25]
ld64b x0,[x20]
r4_bf8 x26, x29, madd
st64b x8,[x24]
st64b x0,[x20]
ld64b x0,[sp]
ld64b x8,[x25]
r4_bf8 x30, x22, madd
st64b x8,[x23]
st64b x0,[x25]
add x25,x25,#64
.endm
.macro r4_u4_b_n
r4_st_b_n
r4_st_b_n
r4_st_b_n
r4_st_b_n
.endm
.macro r4_u16_b_n
r4_u4_b_n
r4_u4_b_n
r4_u4_b_n
r4_u4_b_n
.endm
.macro r4_nv8_b_n
r4_u4_b_n
r4_st_b_n
r4_st_b_n
r4_st_b_n
r4_st_b_n_end
.endm
.macro r4_st_u3
ld64b x0,[x20]
ld64b x8,[x24]
r4_pbf8_ab
r4_bar8 x17, msub
r4_bar8_hi x17, msub
st64b x8,[sp]
st64b x0,[x20]
ld64b x0,[x23]
ld64b x8,[x25]
r4_pbf8_ab
r4_bar8 x17, msub
st64b x8,[x25]
ld64b x8,[x20]
r4_pbf8_ab
st64b x0,[x20]
st64b x8,[x24]
ld64b x0,[sp]
ld64b x8,[x25]
r4_bf8 x26, x29, msub
st64b x8,[x23]
st64b x0,[x25]
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x25,x25,#64
.endm
.macro r4_un8_u3
r4_st_u3
r4_st_u3
r4_st_u3
r4_st_u3
r4_st_u3
r4_st_u3
r4_st_u3
r4_st_u3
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
.macro r4x4_bar_a op
smulh x16,x0,x30
\op x0,x16,x28,x0
smulh x16,x1,x30
\op x1,x16,x28,x1
smulh x16,x2,x30
\op x2,x16,x28,x2
smulh x16,x3,x30
\op x3,x16,x28,x3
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
.macro r4x4_sb_bar
smulh x16,x0,x30
msub x0,x16,x28,x0
smulh x16,x4,x30
msub x4,x16,x28,x4
neg x30,x30
smulh x16,x8,x30
madd x8,x16,x28,x8
smulh x16,x12,x30
madd x12,x16,x28,x12
neg x30,x30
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
.p2align 4
.globl _ntt60_v103_18x_r4_ct_nobar_r4in_u16_ls64_asm
_ntt60_v103_18x_r4_ct_nobar_r4in_u16_ls64_asm:
mov x12,#0xCCCC
b Lr4n_st
.globl _ntt60_v103_18x_r4_ct_nobar_r8in_u16_ls64_asm
_ntt60_v103_18x_r4_ct_nobar_r8in_u16_ls64_asm:
mov x12,#0x5050
b Lr4n_st
.globl _ntt60_v103_18x_r4_ct_nobar_pos_u16_ls64_asm
_ntt60_v103_18x_r4_ct_nobar_pos_u16_ls64_asm:
mov x12,#0
b Lr4n_st
.globl _ntt60_v103_18x_r4_ct_nobar_neg1_u16_ls64_asm
_ntt60_v103_18x_r4_ct_nobar_neg1_u16_ls64_asm:
mov x12,#0xFFFF
b Lr4n_st
.globl _ntt60_v103_18x_r4_ct_nobar_s1_r8in_u16_ls64_asm
_ntt60_v103_18x_r4_ct_nobar_s1_r8in_u16_ls64_asm:
mov x12,#0x2828
b Lr4n_st
.globl _ntt60_v103_18x_r4_ct_nobar_s1_r4in_u16_ls64_asm
_ntt60_v103_18x_r4_ct_nobar_s1_r4in_u16_ls64_asm:
mov x12,#0x6666
Lr4n_st:
cbz x1,Lr4n_ret
cbz x5,Lr4n_ret
mov x9,sp
sub x10,x9,#512
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
orr x12,x12,x12,lsl #16
orr x12,x12,x12,lsl #32
mov x20,x0
mov x22,x3
add x16,x5,x5,lsl #1
add x16,x3,x16,lsl #4
stp x1,x2,[sp,#368]
stp x22,x16,[sp,#400]
mov x17,x12
ldr x28,[x4,#0]
cmp x2,x1,lsl #6
b.ne Lr4n_gen
cmp x1,#2
b.eq Lr4n_nv2_en
cmp x1,#8
b.eq Lr4n_nv8_en
and x16,x1,#15
cbnz x16,Lr4n_gen
Lr4n_u16_g:
ldr x16,[sp,#376]
add x23,x20,x16
add x24,x23,x16
add x25,x24,x16
mov x27,x23
add x16,x22,#48
str x16,[sp,#400]
ldp x19,x21,[x22,#0]
ldp x26,x29,[x22,#16]
ldp x30,x22,[x22,#32]
extr x17,x17,x17,#1
tbnz x17,#63,Lr4n_u16_n
Lr4n_u16_p:
r4_u16_nb_p
cmp x20,x27
b.ne Lr4n_u16_p
Lr4n_u16_d:
mov x20,x25
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo Lr4n_u16_g
b Lr4n_exit
Lr4n_u16_n:
r4_u16_nb_n
cmp x20,x27
b.ne Lr4n_u16_n
b Lr4n_u16_d
Lr4n_nv8_en:
mov x27,x22
Lr4n_nv8_g:
add x23,x20,#512
add x24,x23,#512
add x25,x24,#512
ldp x19,x21,[x27,#0]
ldp x26,x29,[x27,#16]
ldp x30,x22,[x27,#32]
add x27,x27,#48
extr x17,x17,x17,#1
tbnz x17,#63,Lr4n_nv8_n
r4_nv8_nb_p
Lr4n_nv8_d:
mov x20,x25
ldr x16,[sp,#408]
cmp x27,x16
b.lo Lr4n_nv8_g
b Lr4n_exit
Lr4n_nv8_n:
r4_nv8_nb_n
b Lr4n_nv8_d
Lr4n_nv2_en:
mov x27,x22
Lr4n_nv2_g:
add x23,x20,#128
add x24,x23,#128
add x25,x24,#128
ldp x19,x21,[x27,#0]
ldp x26,x29,[x27,#16]
ldp x30,x22,[x27,#32]
add x27,x27,#48
extr x17,x17,x17,#1
tbnz x17,#63,Lr4n_nv2_n
r4_st_nb_p
r4_st_nb_p_end
Lr4n_nv2_d:
mov x20,x25
ldr x16,[sp,#408]
cmp x27,x16
b.lo Lr4n_nv2_g
b Lr4n_exit
Lr4n_nv2_n:
r4_st_nb_n
r4_st_nb_n_end
b Lr4n_nv2_d
Lr4n_gen:
lsl x16,x2,#2
str x16,[sp,#416]
Lr4n_gen_g:
str x20,[sp,#448]
ldp x15,x16,[sp,#368]
add x23,x20,x16
add x24,x23,x16
add x25,x24,x16
add x27,x20,x15,lsl #6
add x16,x22,#48
str x16,[sp,#400]
ldp x19,x21,[x22,#0]
ldp x26,x29,[x22,#16]
ldp x30,x22,[x22,#32]
extr x17,x17,x17,#1
tbnz x17,#63,Lr4n_gen_n
Lr4n_gen_p:
r4_st_nb_p
cmp x20,x27
b.ne Lr4n_gen_p
Lr4n_gen_d:
ldr x20,[sp,#448]
ldr x16,[sp,#416]
add x20,x20,x16
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo Lr4n_gen_g
b Lr4n_exit
Lr4n_gen_n:
r4_st_nb_n
cmp x20,x27
b.ne Lr4n_gen_n
b Lr4n_gen_d
Lr4n_exit:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
Lr4n_ret:
ret
.p2align 4
.globl _ntt60_v103_18x_r4_ct_bar_r4in_u16_ls64_asm
_ntt60_v103_18x_r4_ct_bar_r4in_u16_ls64_asm:
mov x12,#0xCCCC
b Lr4b_st
.globl _ntt60_v103_18x_r4_ct_bar_r8in_u16_ls64_asm
_ntt60_v103_18x_r4_ct_bar_r8in_u16_ls64_asm:
mov x12,#0x5050
b Lr4b_st
.globl _ntt60_v103_18x_r4_ct_bar_pos_u16_ls64_asm
_ntt60_v103_18x_r4_ct_bar_pos_u16_ls64_asm:
mov x12,#0
b Lr4b_st
.globl _ntt60_v103_18x_r4_ct_bar_neg1_u16_ls64_asm
_ntt60_v103_18x_r4_ct_bar_neg1_u16_ls64_asm:
mov x12,#0xFFFF
b Lr4b_st
.globl _ntt60_v103_18x_r4_ct_bar_s1_r8in_u16_ls64_asm
_ntt60_v103_18x_r4_ct_bar_s1_r8in_u16_ls64_asm:
mov x12,#0x2828
b Lr4b_st
.globl _ntt60_v103_18x_r4_ct_bar_s1_r4in_u16_ls64_asm
_ntt60_v103_18x_r4_ct_bar_s1_r4in_u16_ls64_asm:
mov x12,#0x6666
Lr4b_st:
cbz x1,Lr4b_ret
cbz x5,Lr4b_ret
mov x9,sp
sub x10,x9,#512
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
orr x12,x12,x12,lsl #16
orr x12,x12,x12,lsl #32
mov x20,x0
mov x22,x3
add x16,x5,x5,lsl #1
add x16,x3,x16,lsl #4
stp x1,x2,[sp,#368]
stp x22,x16,[sp,#400]
str x12,[sp,#424]
ldp x28,x17,[x4,#0]
neg x16,x17
stp x17,x16,[sp,#432]
cmp x2,x1,lsl #6
b.ne Lr4b_gen
cmp x1,#2
b.eq Lr4b_nv2_en
cmp x1,#8
b.eq Lr4b_nv8_en
and x16,x1,#15
cbnz x16,Lr4b_gen
Lr4b_u16_g:
ldr x16,[sp,#376]
add x23,x20,x16
add x24,x23,x16
add x25,x24,x16
mov x27,x23
add x16,x22,#48
str x16,[sp,#400]
ldp x19,x21,[x22,#0]
ldp x26,x29,[x22,#16]
ldp x30,x22,[x22,#32]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,Lr4b_u16_n_en
ldr x17,[sp,#432]
Lr4b_u16_p:
r4_u16_b_p
cmp x20,x27
b.ne Lr4b_u16_p
Lr4b_u16_d:
mov x20,x25
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo Lr4b_u16_g
b Lr4b_exit
Lr4b_u16_n_en:
ldr x17,[sp,#440]
Lr4b_u16_n:
r4_u16_b_n
cmp x20,x27
b.ne Lr4b_u16_n
b Lr4b_u16_d
Lr4b_nv8_en:
mov x27,x22
Lr4b_nv8_g:
add x23,x20,#512
add x24,x23,#512
add x25,x24,#512
ldp x19,x21,[x27,#0]
ldp x26,x29,[x27,#16]
ldp x30,x22,[x27,#32]
add x27,x27,#48
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,Lr4b_nv8_n
ldr x17,[sp,#432]
r4_nv8_b_p
Lr4b_nv8_d:
mov x20,x25
ldr x16,[sp,#408]
cmp x27,x16
b.lo Lr4b_nv8_g
b Lr4b_exit
Lr4b_nv8_n:
ldr x17,[sp,#440]
r4_nv8_b_n
b Lr4b_nv8_d
Lr4b_nv2_en:
mov x27,x22
Lr4b_nv2_g:
add x23,x20,#128
add x24,x23,#128
add x25,x24,#128
ldp x19,x21,[x27,#0]
ldp x26,x29,[x27,#16]
ldp x30,x22,[x27,#32]
add x27,x27,#48
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,Lr4b_nv2_n
ldr x17,[sp,#432]
r4_st_b_p
r4_st_b_p_end
Lr4b_nv2_d:
mov x20,x25
ldr x16,[sp,#408]
cmp x27,x16
b.lo Lr4b_nv2_g
b Lr4b_exit
Lr4b_nv2_n:
ldr x17,[sp,#440]
r4_st_b_n
r4_st_b_n_end
b Lr4b_nv2_d
Lr4b_gen:
lsl x16,x2,#2
str x16,[sp,#416]
Lr4b_gen_g:
str x20,[sp,#448]
ldp x15,x16,[sp,#368]
add x23,x20,x16
add x24,x23,x16
add x25,x24,x16
add x27,x20,x15,lsl #6
add x16,x22,#48
str x16,[sp,#400]
ldp x19,x21,[x22,#0]
ldp x26,x29,[x22,#16]
ldp x30,x22,[x22,#32]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,Lr4b_gen_n_en
ldr x17,[sp,#432]
Lr4b_gen_p:
r4_st_b_p
cmp x20,x27
b.ne Lr4b_gen_p
Lr4b_gen_d:
ldr x20,[sp,#448]
ldr x16,[sp,#416]
add x20,x20,x16
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo Lr4b_gen_g
b Lr4b_exit
Lr4b_gen_n_en:
ldr x17,[sp,#440]
Lr4b_gen_n:
r4_st_b_n
cmp x20,x27
b.ne Lr4b_gen_n
b Lr4b_gen_d
Lr4b_exit:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
Lr4b_ret:
ret
.p2align 4
.globl _ntt60_v103_18x_r4_ct_untw_bar3_u8_ls64_asm
_ntt60_v103_18x_r4_ct_untw_bar3_u8_ls64_asm:
cbz x1,Lr4u3_ret
cbz x5,Lr4u3_ret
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
mov x20,x0
ldp x28,x17,[x4,#0]
ldp x26,x29,[x4,#16]
mov x19,x5
lsl x21,x2,#2
sub x21,x21,x1,lsl #6
add x23,x20,x2
add x24,x23,x2
add x25,x24,x2
and x22,x1,#-8
lsl x22,x22,#6
and x30,x1,#7
lsl x30,x30,#6
b Lr4u3_g
Lr4u3_adv:
add x20,x20,x21
add x23,x23,x21
add x24,x24,x21
add x25,x25,x21
Lr4u3_g:
cbz x22,Lr4u3_tl
add x27,x20,x22
Lr4u3_u8:
r4_un8_u3
cmp x20,x27
b.ne Lr4u3_u8
Lr4u3_tl:
cbz x30,Lr4u3_gd
add x27,x20,x30
Lr4u3_u1:
r4_st_u3
cmp x20,x27
b.ne Lr4u3_u1
Lr4u3_gd:
subs x19,x19,#1
b.ne Lr4u3_adv
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
Lr4u3_ret:
ret
.p2align 4
.globl _ntt60_v103_18x_r4x4_bot_nn_u4_ls64_asm
_ntt60_v103_18x_r4x4_bot_nn_u4_ls64_asm:
cbz x1,L44_nn_ret
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#3
and x15,x1,#7
stp x16,x15,[sp,#96]
cbz x16,L44_nn_tl4_en
L44_nn_u8:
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
ldr x16,[sp,#96]
subs x16,x16,#1
str x16,[sp,#96]
b.ne L44_nn_u8
L44_nn_tl4_en:
ldr x16,[sp,#104]
tbz x16,#2,L44_nn_tl_en
sub x16,x16,#4
str x16,[sp,#104]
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
L44_nn_tl_en:
ldr x16,[sp,#104]
cbz x16,L44_nn_exit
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
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_nn_exit
str x16,[sp,#104]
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
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_nn_exit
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
L44_nn_exit:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
L44_nn_ret:
ret
.p2align 4
.globl _ntt60_v103_18x_r4x4_bot_bn_u4_ls64_asm
_ntt60_v103_18x_r4x4_bot_bn_u4_ls64_asm:
cbz x1,L44_bn_ret
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#3
and x15,x1,#7
stp x16,x15,[sp,#96]
cbz x16,L44_bn_tl4_en
L44_bn_u8:
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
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
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a madd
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
r4x4_bar_a madd
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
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
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a madd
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
r4x4_bar_a madd
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ldr x16,[sp,#96]
subs x16,x16,#1
str x16,[sp,#96]
b.ne L44_bn_u8
L44_bn_tl4_en:
ldr x16,[sp,#104]
tbz x16,#2,L44_bn_tl_en
sub x16,x16,#4
str x16,[sp,#104]
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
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
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a madd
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
r4x4_bar_a madd
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
L44_bn_tl_en:
ldr x16,[sp,#104]
cbz x16,L44_bn_exit
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_bn_exit
str x16,[sp,#104]
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_bn_exit
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a madd
r4x4_sa_n
r4x4_sb_nb
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
L44_bn_exit:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
L44_bn_ret:
ret
.p2align 4
.globl _ntt60_v103_18x_r4x4_bot_nb_u4_ls64_asm
_ntt60_v103_18x_r4x4_bot_nb_u4_ls64_asm:
cbz x1,L44_nb_ret
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#3
and x15,x1,#7
stp x16,x15,[sp,#96]
cbz x16,L44_nb_tl4_en
L44_nb_u8:
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#96]
subs x16,x16,#1
str x16,[sp,#96]
b.ne L44_nb_u8
L44_nb_tl4_en:
ldr x16,[sp,#104]
tbz x16,#2,L44_nb_tl_en
sub x16,x16,#4
str x16,[sp,#104]
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
L44_nb_tl_en:
ldr x16,[sp,#104]
cbz x16,L44_nb_exit
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_nb_exit
str x16,[sp,#104]
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_nb_exit
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
L44_nb_exit:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
L44_nb_ret:
ret
.p2align 4
.globl _ntt60_v103_18x_r4x4_bot_bn_pos_u4_ls64_asm
_ntt60_v103_18x_r4x4_bot_bn_pos_u4_ls64_asm:
cbz x1,L44_bn_pos_ret
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#3
and x15,x1,#7
stp x16,x15,[sp,#96]
cbz x16,L44_bn_pos_tl4_en
L44_bn_pos_u8:
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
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
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a madd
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
r4x4_bar_a madd
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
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
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a madd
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
r4x4_bar_a madd
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ldr x16,[sp,#96]
subs x16,x16,#1
str x16,[sp,#96]
b.ne L44_bn_pos_u8
L44_bn_pos_tl4_en:
ldr x16,[sp,#104]
tbz x16,#2,L44_bn_pos_tl_en
sub x16,x16,#4
str x16,[sp,#104]
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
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
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a madd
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
r4x4_bar_a madd
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
neg x30,x30
L44_bn_pos_tl_en:
ldr x16,[sp,#104]
cbz x16,L44_bn_pos_exit
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_bn_pos_exit
str x16,[sp,#104]
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a msub
r4x4_sa_p
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_bn_pos_exit
neg x30,x30
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_bar_a madd
r4x4_sa_n
r4x4_sb_nb
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
L44_bn_pos_exit:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
L44_bn_pos_ret:
ret
.p2align 4
.globl _ntt60_v103_18x_r4x4_bot_nb_pos_u4_ls64_asm
_ntt60_v103_18x_r4x4_bot_nb_pos_u4_ls64_asm:
cbz x1,L44_nb_pos_ret
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x17,x0
mov x29,x3
ldp x28,x30,[x2,#0]
lsr x16,x1,#3
and x15,x1,#7
stp x16,x15,[sp,#96]
cbz x16,L44_nb_pos_tl4_en
L44_nb_pos_u8:
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#96]
subs x16,x16,#1
str x16,[sp,#96]
b.ne L44_nb_pos_u8
L44_nb_pos_tl4_en:
ldr x16,[sp,#104]
tbz x16,#2,L44_nb_pos_tl_en
sub x16,x16,#4
str x16,[sp,#104]
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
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
r4x4_sb_bar
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
L44_nb_pos_tl_en:
ldr x16,[sp,#104]
cbz x16,L44_nb_pos_exit
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_nb_pos_exit
str x16,[sp,#104]
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_p
r4x4_sb_bar
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
ldr x16,[sp,#104]
subs x16,x16,#1
b.eq L44_nb_pos_exit
ld64b x0,[x17]
add x16,x17,#64
ld64b x8,[x16]
ld64b x20,[x29]
add x29,x29,#64
r4x4_sa_n
r4x4_sb_bar
r4x4_neg_pos
st64b x0,[x17]
add x17,x17,#64
st64b x8,[x17]
add x17,x17,#64
L44_nb_pos_exit:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
L44_nb_pos_ret:
ret
