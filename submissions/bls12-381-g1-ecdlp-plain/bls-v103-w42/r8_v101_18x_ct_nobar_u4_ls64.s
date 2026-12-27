// Track W42 GAS-.macro u16 nobar r8_ct (pos+neg u16 + _r4in 0xCCCC entry).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro m_bf8 rw, rsh, op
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
.macro m_bf8s rw, rsh, op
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
.macro m_sm8_0 rw, rsh, op
smulh x16,x0,\rsh
mul x0,x0,\rw
\op x0,x16,x28,x0
smulh x16,x1,\rsh
mul x1,x1,\rw
\op x1,x16,x28,x1
smulh x16,x2,\rsh
mul x2,x2,\rw
\op x2,x16,x28,x2
smulh x16,x3,\rsh
mul x3,x3,\rw
\op x3,x16,x28,x3
smulh x16,x4,\rsh
mul x4,x4,\rw
\op x4,x16,x28,x4
smulh x16,x5,\rsh
mul x5,x5,\rw
\op x5,x16,x28,x5
smulh x16,x6,\rsh
mul x6,x6,\rw
\op x6,x16,x28,x6
smulh x16,x7,\rsh
mul x7,x7,\rw
\op x7,x16,x28,x7
.endm
.macro m_bar8_0 rmu, op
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
.macro m_sm8_8 rw, rsh, op
smulh x16,x8,\rsh
mul x8,x8,\rw
\op x8,x16,x28,x8
smulh x16,x9,\rsh
mul x9,x9,\rw
\op x9,x16,x28,x9
smulh x16,x10,\rsh
mul x10,x10,\rw
\op x10,x16,x28,x10
smulh x16,x11,\rsh
mul x11,x11,\rw
\op x11,x16,x28,x11
smulh x16,x12,\rsh
mul x12,x12,\rw
\op x12,x16,x28,x12
smulh x16,x13,\rsh
mul x13,x13,\rw
\op x13,x16,x28,x13
smulh x16,x14,\rsh
mul x14,x14,\rw
\op x14,x16,x28,x14
smulh x16,x15,\rsh
mul x15,x15,\rw
\op x15,x16,x28,x15
.endm
.macro m_bar8_8 rmu, op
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
.macro m_pbf_a0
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
.macro m_pbf_a8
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
.endm
.macro m_pbf_s0
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
.endm
.macro m_pbf_s8
sub x8,x0,x8
sub x0,x8,x0,lsl #1
sub x9,x1,x9
sub x1,x9,x1,lsl #1
sub x10,x2,x10
sub x2,x10,x2,lsl #1
sub x11,x3,x11
sub x3,x11,x3,lsl #1
sub x12,x4,x12
sub x4,x12,x4,lsl #1
sub x13,x5,x13
sub x5,x13,x5,lsl #1
sub x14,x6,x14
sub x6,x14,x6,lsl #1
sub x15,x7,x15
sub x7,x15,x7,lsl #1
.endm
.macro m_pbf_r0
add x0,x8,x0
sub x8,x0,x8,lsl #1
add x1,x9,x1
sub x9,x1,x9,lsl #1
add x2,x10,x2
sub x10,x2,x10,lsl #1
add x3,x11,x3
sub x11,x3,x11,lsl #1
add x4,x12,x4
sub x12,x4,x12,lsl #1
add x5,x13,x5
sub x13,x5,x13,lsl #1
add x6,x14,x6
sub x14,x6,x14,lsl #1
add x7,x15,x7
sub x15,x7,x15,lsl #1
.endm
.macro m_inc8p
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x19,x19,#64
add x29,x29,#64
add x27,x27,#64
add x30,x30,#64
add x21,x21,#64
.endm
.macro r8_bp
ld64b x0,[x20]
ld64b x8,[x29]
m_bf8 x17, x22, msub
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[x23]
ld64b x8,[x27]
m_bf8 x17, x22, msub
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x24]
ld64b x8,[x30]
m_bf8 x17, x22, msub
st64b x0,[sp]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
m_bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x19]
ld64b x8,[x21]
m_sm8_0 x25, x26, msub
ldp x25,x26,[sp,#112]
m_bf8 x25, x26, madd
st64b x0,[x21]
ld64b x0,[x23]
m_pbf_a0
st64b x0,[x19]
ld64b x0,[x24]
ldp x25,x26,[sp,#144]
m_bf8 x25, x26, msub
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[x29]
ld64b x8,[sp]
ldp x25,x26,[sp,#96]
m_bf8 x25, x26, madd
st64b x8,[x29]
st64b x0,[sp]
ld64b x0,[x27]
ld64b x8,[x21]
m_pbf_a0
ldp x25,x26,[sp,#160]
m_sm8_0 x25, x26, msub
ldp x25,x26,[sp,#176]
m_bf8 x25, x26, msub
st64b x0,[x21]
ld64b x0,[x29]
m_pbf_s0
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#128]
m_bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
m_pbf_a0
st64b x8,[x19]
st64b x0,[x21]
m_inc8p
.endm
.macro r8_bn
ld64b x0,[x20]
ld64b x8,[x29]
m_bf8 x17, x22, madd
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[x23]
ld64b x8,[x27]
m_bf8 x17, x22, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x24]
ld64b x8,[x30]
m_bf8 x17, x22, madd
st64b x0,[sp]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
m_bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x19]
ld64b x8,[x21]
m_sm8_0 x25, x26, madd
ldp x25,x26,[sp,#112]
m_bf8 x25, x26, msub
st64b x0,[x21]
ld64b x0,[x23]
m_pbf_a0
st64b x0,[x19]
ld64b x0,[x24]
ldp x25,x26,[sp,#144]
m_bf8 x25, x26, msub
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[x29]
ld64b x8,[sp]
ldp x25,x26,[sp,#96]
m_bf8 x25, x26, msub
st64b x8,[x29]
st64b x0,[sp]
ld64b x0,[x27]
ld64b x8,[x21]
m_pbf_a0
ldp x25,x26,[sp,#160]
m_sm8_0 x25, x26, madd
ldp x25,x26,[sp,#176]
m_bf8 x25, x26, madd
st64b x0,[x21]
ld64b x0,[x29]
m_pbf_a0
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#128]
m_bf8 x25, x26, madd
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
m_pbf_s0
st64b x0,[x19]
st64b x8,[x21]
m_inc8p
.endm
.macro r8_bp4
r8_bp
r8_bp
r8_bp
r8_bp
.endm
.macro r8_bn4
r8_bn
r8_bn
r8_bn
r8_bn
.endm
.macro r8_bp16
r8_bp4
r8_bp4
r8_bp4
r8_bp4
.endm
.macro r8_bn16
r8_bn4
r8_bn4
r8_bn4
r8_bn4
.endm
.p2align 4
.globl _ntt60_v100_18x_r8_ct_nobar_u4_ls64_asm
_ntt60_v100_18x_r8_ct_nobar_u4_ls64_asm:
mov x12,#0x5050
b Lnb_st
.globl _ntt60_v100_18x_r8_ct_nobar_start1_u4_ls64_asm
_ntt60_v100_18x_r8_ct_nobar_start1_u4_ls64_asm:
mov x12,#0x2828
b Lnb_st
.globl _ntt60_v100_18x_r8_ct_nobar_neg1_u4_ls64_asm
_ntt60_v100_18x_r8_ct_nobar_neg1_u4_ls64_asm:
mov x12,#0x0505
b Lnb_st
.globl _ntt60_v103_18x_r8_ct_nobar_r4in_u16_ls64_asm
_ntt60_v103_18x_r8_ct_nobar_r4in_u16_ls64_asm:
mov x12,#0xCCCC
Lnb_st:
cbz x1,L5
cbz x5,L5
mov x9,sp
sub x10,x9,#640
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
str x12,[sp,#424]
mov x20,x0
mov x22,x3
add x16,x3,x5,lsl #7
str x1,[sp,#368]
str x16,[sp,#408]
lsl x16,x2,#2
stp x2,x16,[sp,#384]
ldr x28,[x4,#0]
cmp x2,x1,lsl #6
b.ne L0
and x16,x1,#15
cbz x16,L0f16
and x16,x1,#3
cbnz x16,L0
L0f:
ldp x16,x17,[sp,#384]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
str x23,[sp,#464]
ld64b x0,[x22]
add x22,x22,#64
ld64b x8,[x22]
add x16,sp,#64
st64b x0,[x16]
add x16,x16,#64
st64b x8,[x16]
add x22,x22,#64
str x22,[sp,#400]
mov x17,x0
mov x22,x1
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,Ln_0
L1_0:
r8_bp
L1_1:
r8_bp
L1_2:
r8_bp
L1_3:
r8_bp
ldr x16,[sp,#464]
cmp x20,x16
b.ne L1_0
L1d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L0f
cbz x16,L3d
b L4e
Ln_0:
r8_bn
Ln_1:
r8_bn
Ln_2:
r8_bn
Ln_3:
r8_bn
ldr x16,[sp,#464]
cmp x20,x16
b.ne Ln_0
b L1d
L0f16:
ldp x16,x17,[sp,#384]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
str x23,[sp,#464]
ld64b x0,[x22]
add x22,x22,#64
ld64b x8,[x22]
add x16,sp,#64
st64b x0,[x16]
add x16,x16,#64
st64b x8,[x16]
add x22,x22,#64
str x22,[sp,#400]
mov x17,x0
mov x22,x1
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,Ln16_0
L16_0:
r8_bp16
ldr x16,[sp,#464]
cmp x20,x16
b.ne L16_0
L16d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L0f16
b L4e
Ln16_0:
r8_bn16
ldr x16,[sp,#464]
cmp x20,x16
b.ne Ln16_0
b L16d
L0:
ldr x17,[sp,#408]
str x17,[sp,#440]
str xzr,[sp,#408]
lsl x17,x2,#3
str x17,[sp,#480]
L0g:
str x20,[sp,#416]
ldp x16,x17,[sp,#384]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
ldr x16,[sp,#368]
add x17,x20,x16,lsl #6
str x17,[sp,#464]
ld64b x0,[x22]
add x22,x22,#64
ld64b x8,[x22]
add x16,sp,#64
st64b x0,[x16]
add x16,x16,#64
st64b x8,[x16]
add x22,x22,#64
str x22,[sp,#400]
mov x17,x0
mov x22,x1
ldr x14,[sp,#368]
and x14,x14,#3
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,L0n_d
cbz x14,L1_0
cmp x14,#2
b.eq L1_2
b.hi L1_1
b L1_3
L0n_d:
cbz x14,Ln_0
cmp x14,#2
b.eq Ln_2
b.hi Ln_1
b Ln_3
L3d:
ldr x20,[sp,#416]
ldr x16,[sp,#480]
add x20,x20,x16
ldr x22,[sp,#400]
ldr x16,[sp,#440]
cmp x22,x16
b.ne L0g
L4e:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L5:
ret
