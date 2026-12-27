// Track W43 r8_v104_18x_12bf_ls64.s: Scalar ARMv8.7-A +ls64 12-Butterfly Fused-Shoup Radix-8 CT.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro bf8 rw, rsh, op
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
.macro bf8s rw, rsh, op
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
.macro bar8_0 op
smulh x16,x0,x25
\op x0,x16,x28,x0
smulh x16,x1,x25
\op x1,x16,x28,x1
smulh x16,x2,x25
\op x2,x16,x28,x2
smulh x16,x3,x25
\op x3,x16,x28,x3
smulh x16,x4,x25
\op x4,x16,x28,x4
smulh x16,x5,x25
\op x5,x16,x28,x5
smulh x16,x6,x25
\op x6,x16,x28,x6
smulh x16,x7,x25
\op x7,x16,x28,x7
.endm
.macro neg8_0
neg x0,x0
neg x1,x1
neg x2,x2
neg x3,x3
neg x4,x4
neg x5,x5
neg x6,x6
neg x7,x7
.endm
.macro neg8_8
neg x8,x8
neg x9,x9
neg x10,x10
neg x11,x11
neg x12,x12
neg x13,x13
neg x14,x14
neg x15,x15
.endm
.macro inc8p
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x19,x19,#64
add x29,x29,#64
add x27,x27,#64
add x30,x30,#64
add x21,x21,#64
.endm
.macro s12_nb_p
ld64b x0,[x20]
ld64b x8,[x29]
bf8 x17, x22, msub
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, msub
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, msub
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, msub
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, msub
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, msub
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, msub
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, msub
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, msub
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, msub
st64b x0,[x19]
st64b x8,[x21]
inc8p
.endm
.macro s12_nb_p_e
ld64b x0,[x20]
ld64b x8,[x29]
bf8 x17, x22, msub
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, msub
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, msub
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, msub
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, msub
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, msub
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, msub
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, msub
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, msub
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, msub
st64b x0,[x19]
st64b x8,[x21]
add x21,x21,#64
.endm
.macro u4_nb_p
s12_nb_p
s12_nb_p
s12_nb_p
s12_nb_p
.endm
.macro u8_nb_p
u4_nb_p
u4_nb_p
.endm
.macro u32_nb_p
u8_nb_p
u8_nb_p
u8_nb_p
u8_nb_p
.endm
.macro nv8_nb_p
u4_nb_p
s12_nb_p
s12_nb_p
s12_nb_p
s12_nb_p_e
.endm
.macro m32_nb_p
u8_nb_p
u8_nb_p
u8_nb_p
u4_nb_p
s12_nb_p
s12_nb_p
s12_nb_p
s12_nb_p_e
.endm
.macro s12_nb_n
ld64b x0,[x20]
ld64b x8,[x29]
bf8 x17, x22, madd
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, madd
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, madd
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, madd
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, madd
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, madd
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, madd
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, madd
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, madd
st64b x8,[x19]
st64b x0,[x21]
inc8p
.endm
.macro s12_nb_n_e
ld64b x0,[x20]
ld64b x8,[x29]
bf8 x17, x22, madd
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, madd
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, madd
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, madd
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, madd
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, madd
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, madd
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, madd
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, madd
st64b x8,[x19]
st64b x0,[x21]
add x21,x21,#64
.endm
.macro u4_nb_n
s12_nb_n
s12_nb_n
s12_nb_n
s12_nb_n
.endm
.macro u8_nb_n
u4_nb_n
u4_nb_n
.endm
.macro u32_nb_n
u8_nb_n
u8_nb_n
u8_nb_n
u8_nb_n
.endm
.macro nv8_nb_n
u4_nb_n
s12_nb_n
s12_nb_n
s12_nb_n
s12_nb_n_e
.endm
.macro m32_nb_n
u8_nb_n
u8_nb_n
u8_nb_n
u4_nb_n
s12_nb_n
s12_nb_n
s12_nb_n
s12_nb_n_e
.endm
.macro s12_nbx_p
ld64b x0,[x20]
ld64b x8,[x29]
bf8 x17, x22, msub
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, msub
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, msub
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, msub
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, msub
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, msub
neg8_0
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, msub
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, msub
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, msub
neg8_8
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, msub
neg8_0
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, msub
neg8_8
st64b x0,[x19]
st64b x8,[x21]
inc8p
.endm
.macro s12_nbx_p_e
ld64b x0,[x20]
ld64b x8,[x29]
bf8 x17, x22, msub
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, msub
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, msub
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, msub
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, msub
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, msub
neg8_0
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, msub
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, msub
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, msub
neg8_8
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, msub
neg8_0
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, msub
neg8_8
st64b x0,[x19]
st64b x8,[x21]
add x21,x21,#64
.endm
.macro u4_nbx_p
s12_nbx_p
s12_nbx_p
s12_nbx_p
s12_nbx_p
.endm
.macro u8_nbx_p
u4_nbx_p
u4_nbx_p
.endm
.macro u32_nbx_p
u8_nbx_p
u8_nbx_p
u8_nbx_p
u8_nbx_p
.endm
.macro nv8_nbx_p
u4_nbx_p
s12_nbx_p
s12_nbx_p
s12_nbx_p
s12_nbx_p_e
.endm
.macro m32_nbx_p
u8_nbx_p
u8_nbx_p
u8_nbx_p
u4_nbx_p
s12_nbx_p
s12_nbx_p
s12_nbx_p
s12_nbx_p_e
.endm
.macro s12_nbx_n
ld64b x0,[x20]
ld64b x8,[x29]
bf8 x17, x22, madd
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, madd
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, madd
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, madd
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, madd
neg8_8
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, madd
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, madd
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, madd
neg8_0
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, madd
neg8_8
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, madd
neg8_0
st64b x8,[x19]
st64b x0,[x21]
inc8p
.endm
.macro s12_nbx_n_e
ld64b x0,[x20]
ld64b x8,[x29]
bf8 x17, x22, madd
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, madd
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, madd
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, madd
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, madd
neg8_8
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, madd
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, madd
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, madd
neg8_0
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, madd
neg8_8
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, madd
neg8_0
st64b x8,[x19]
st64b x0,[x21]
add x21,x21,#64
.endm
.macro u4_nbx_n
s12_nbx_n
s12_nbx_n
s12_nbx_n
s12_nbx_n
.endm
.macro u8_nbx_n
u4_nbx_n
u4_nbx_n
.endm
.macro u32_nbx_n
u8_nbx_n
u8_nbx_n
u8_nbx_n
u8_nbx_n
.endm
.macro nv8_nbx_n
u4_nbx_n
s12_nbx_n
s12_nbx_n
s12_nbx_n
s12_nbx_n_e
.endm
.macro m32_nbx_n
u8_nbx_n
u8_nbx_n
u8_nbx_n
u4_nbx_n
s12_nbx_n
s12_nbx_n
s12_nbx_n
s12_nbx_n_e
.endm
.macro s12_b_p
ld64b x0,[x20]
ld64b x8,[x29]
ldr x25,[sp,#432]
bar8_0 msub
bf8 x17, x22, msub
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, msub
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, msub
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, msub
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, msub
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, msub
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, msub
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, msub
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, msub
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, msub
st64b x0,[x19]
st64b x8,[x21]
inc8p
.endm
.macro s12_b_p_e
ld64b x0,[x20]
ld64b x8,[x29]
ldr x25,[sp,#432]
bar8_0 msub
bf8 x17, x22, msub
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, msub
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, msub
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, msub
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, msub
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, msub
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, msub
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, msub
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, msub
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, msub
st64b x0,[x19]
st64b x8,[x21]
add x21,x21,#64
.endm
.macro u4_b_p
s12_b_p
s12_b_p
s12_b_p
s12_b_p
.endm
.macro u8_b_p
u4_b_p
u4_b_p
.endm
.macro u32_b_p
u8_b_p
u8_b_p
u8_b_p
u8_b_p
.endm
.macro nv8_b_p
u4_b_p
s12_b_p
s12_b_p
s12_b_p
s12_b_p_e
.endm
.macro m32_b_p
u8_b_p
u8_b_p
u8_b_p
u4_b_p
s12_b_p
s12_b_p
s12_b_p
s12_b_p_e
.endm
.macro s12_b_n
ld64b x0,[x20]
ld64b x8,[x29]
ldr x25,[sp,#440]
bar8_0 madd
bf8 x17, x22, madd
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, madd
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, madd
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, madd
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, madd
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, madd
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, madd
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, madd
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, madd
st64b x8,[x19]
st64b x0,[x21]
inc8p
.endm
.macro s12_b_n_e
ld64b x0,[x20]
ld64b x8,[x29]
ldr x25,[sp,#440]
bar8_0 madd
bf8 x17, x22, madd
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, madd
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, madd
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, madd
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, madd
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, madd
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, madd
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, madd
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, madd
st64b x8,[x19]
st64b x0,[x21]
add x21,x21,#64
.endm
.macro u4_b_n
s12_b_n
s12_b_n
s12_b_n
s12_b_n
.endm
.macro u8_b_n
u4_b_n
u4_b_n
.endm
.macro u32_b_n
u8_b_n
u8_b_n
u8_b_n
u8_b_n
.endm
.macro nv8_b_n
u4_b_n
s12_b_n
s12_b_n
s12_b_n
s12_b_n_e
.endm
.macro m32_b_n
u8_b_n
u8_b_n
u8_b_n
u4_b_n
s12_b_n
s12_b_n
s12_b_n
s12_b_n_e
.endm
.macro s12_bx_p
ld64b x0,[x20]
ld64b x8,[x29]
ldr x25,[sp,#432]
bar8_0 msub
bf8 x17, x22, msub
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, msub
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, msub
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, msub
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, msub
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, msub
neg8_0
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, msub
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, msub
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, msub
neg8_8
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, msub
neg8_0
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, msub
neg8_8
st64b x0,[x19]
st64b x8,[x21]
inc8p
.endm
.macro s12_bx_p_e
ld64b x0,[x20]
ld64b x8,[x29]
ldr x25,[sp,#432]
bar8_0 msub
bf8 x17, x22, msub
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, msub
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, msub
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, msub
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, msub
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, msub
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, msub
neg8_0
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, msub
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, msub
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, msub
neg8_8
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, msub
neg8_0
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, msub
neg8_8
st64b x0,[x19]
st64b x8,[x21]
add x21,x21,#64
.endm
.macro u4_bx_p
s12_bx_p
s12_bx_p
s12_bx_p
s12_bx_p
.endm
.macro u8_bx_p
u4_bx_p
u4_bx_p
.endm
.macro u32_bx_p
u8_bx_p
u8_bx_p
u8_bx_p
u8_bx_p
.endm
.macro nv8_bx_p
u4_bx_p
s12_bx_p
s12_bx_p
s12_bx_p
s12_bx_p_e
.endm
.macro m32_bx_p
u8_bx_p
u8_bx_p
u8_bx_p
u4_bx_p
s12_bx_p
s12_bx_p
s12_bx_p
s12_bx_p_e
.endm
.macro s12_bx_n
ld64b x0,[x20]
ld64b x8,[x29]
ldr x25,[sp,#440]
bar8_0 madd
bf8 x17, x22, madd
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, madd
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, madd
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, madd
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, madd
neg8_8
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, madd
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, madd
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, madd
neg8_0
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, madd
neg8_8
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, madd
neg8_0
st64b x8,[x19]
st64b x0,[x21]
inc8p
.endm
.macro s12_bx_n_e
ld64b x0,[x20]
ld64b x8,[x29]
ldr x25,[sp,#440]
bar8_0 madd
bf8 x17, x22, madd
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
bf8 x17, x22, madd
st64b x0,[x29]
ld64b x0,[x20]
ldp x25,x26,[sp,#80]
bf8 x25, x26, madd
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
bf8 x17, x22, madd
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
bf8 x17, x22, madd
st64b x0,[x21]
ld64b x0,[x23]
bf8 x25, x26, madd
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#128]
bf8s x25, x26, madd
neg8_8
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
ldp x25,x26,[sp,#96]
bf8 x25, x26, madd
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
bf8 x25, x26, madd
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#144]
bf8s x25, x26, madd
neg8_0
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
ldp x25,x26,[sp,#112]
bf8 x25, x26, madd
neg8_8
st64b x0,[x20]
st64b x8,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#160]
bf8 x25, x26, madd
neg8_0
st64b x8,[x19]
st64b x0,[x21]
add x21,x21,#64
.endm
.macro u4_bx_n
s12_bx_n
s12_bx_n
s12_bx_n
s12_bx_n
.endm
.macro u8_bx_n
u4_bx_n
u4_bx_n
.endm
.macro u32_bx_n
u8_bx_n
u8_bx_n
u8_bx_n
u8_bx_n
.endm
.macro nv8_bx_n
u4_bx_n
s12_bx_n
s12_bx_n
s12_bx_n
s12_bx_n_e
.endm
.macro m32_bx_n
u8_bx_n
u8_bx_n
u8_bx_n
u4_bx_n
s12_bx_n
s12_bx_n
s12_bx_n
s12_bx_n_e
.endm
.p2align 4
.globl _ntt60_v104_18x_r8_12bf_nobar_r8bf_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_r8bf_ls64_asm:
mov x12,#0xf0f0
b L12_nb_st
.globl _ntt60_v104_18x_r8_12bf_nobar_r8u_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_r8u_ls64_asm:
mov x12,#0x5050
b L12_nb_st
.globl _ntt60_v104_18x_r8_12bf_nobar_r4in_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_r4in_ls64_asm:
mov x12,#0xcccc
b L12_nb_st
.globl _ntt60_v104_18x_r8_12bf_nobar_pos_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_pos_ls64_asm:
mov x12,#0x0
b L12_nb_st
.globl _ntt60_v104_18x_r8_12bf_nobar_neg1_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_neg1_ls64_asm:
mov x12,#0xffff
b L12_nb_st
.globl _ntt60_v104_18x_r8_12bf_nobar_s1_r8u_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_s1_r8u_ls64_asm:
mov x12,#0x2828
b L12_nb_st
.globl _ntt60_v104_18x_r8_12bf_nobar_s1_r8bf_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_s1_r8bf_ls64_asm:
mov x12,#0x7878
L12_nb_st:
cbz x1,L12_nb_ret
cbz x5,L12_nb_ret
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
stp x1,x2,[sp,#368]
stp x22,x16,[sp,#400]
ldr x28,[x4,#0]
cmp x2,x1,lsl #6
b.ne L12_nb_gen
cmp x1,#8
b.eq L12_nb_nv8_g
cmp x1,#32
b.eq L12_nb_m32_g
and x16,x1,#31
cbnz x16,L12_nb_gen
L12_nb_u32_g:
ldr x16,[sp,#376]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x19,x16
add x27,x29,x16
add x30,x27,x16
add x21,x30,x16
str x23,[sp,#416]
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_nb_u32_g_p
b L12_nb_u32_n
L12_nb_u32_g_p:
L12_nb_u32_p:
u32_nb_p
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_nb_u32_p
L12_nb_u32_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_nb_u32_g
b L12_nb_exit
L12_nb_u32_n:
u32_nb_n
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_nb_u32_n
b L12_nb_u32_d
L12_nb_m32_g:
add x23,x20,#2048
add x24,x23,#2048
add x19,x24,#2048
add x29,x19,#2048
add x27,x29,#2048
add x30,x27,#2048
add x21,x30,#2048
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_nb_m32_g_p
b L12_nb_m32_n
L12_nb_m32_g_p:
m32_nb_p
L12_nb_m32_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_nb_m32_g
b L12_nb_exit
L12_nb_m32_n:
m32_nb_n
b L12_nb_m32_d
L12_nb_nv8_g:
add x23,x20,#512
add x24,x23,#512
add x19,x24,#512
add x29,x19,#512
add x27,x29,#512
add x30,x27,#512
add x21,x30,#512
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_nb_nv8_g_p
b L12_nb_nv8_n
L12_nb_nv8_g_p:
nv8_nb_p
L12_nb_nv8_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_nb_nv8_g
b L12_nb_exit
L12_nb_nv8_n:
nv8_nb_n
b L12_nb_nv8_d
L12_nb_gen:
lsl x16,x2,#3
str x16,[sp,#448]
L12_nb_gen_g:
str x20,[sp,#456]
ldp x15,x16,[sp,#368]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x19,x16
add x27,x29,x16
add x30,x27,x16
add x21,x30,x16
add x15,x20,x15,lsl #6
str x15,[sp,#416]
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,L12_nb_gen_n
L12_nb_gen_p:
s12_nb_p
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_nb_gen_p
L12_nb_gen_d:
ldr x20,[sp,#456]
ldr x16,[sp,#448]
add x20,x20,x16
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_nb_gen_g
b L12_nb_exit
L12_nb_gen_n:
s12_nb_n
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_nb_gen_n
b L12_nb_gen_d
L12_nb_exit:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L12_nb_ret:
ret
.p2align 4
.globl _ntt60_v104_18x_r8_12bf_bar_r8bf_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_r8bf_ls64_asm:
mov x12,#0xf0f0
b L12_b_st
.globl _ntt60_v104_18x_r8_12bf_bar_r8u_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_r8u_ls64_asm:
mov x12,#0x5050
b L12_b_st
.globl _ntt60_v104_18x_r8_12bf_bar_r4in_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_r4in_ls64_asm:
mov x12,#0xcccc
b L12_b_st
.globl _ntt60_v104_18x_r8_12bf_bar_pos_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_pos_ls64_asm:
mov x12,#0x0
b L12_b_st
.globl _ntt60_v104_18x_r8_12bf_bar_neg1_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_neg1_ls64_asm:
mov x12,#0xffff
b L12_b_st
.globl _ntt60_v104_18x_r8_12bf_bar_s1_r8u_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_s1_r8u_ls64_asm:
mov x12,#0x2828
b L12_b_st
.globl _ntt60_v104_18x_r8_12bf_bar_s1_r8bf_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_s1_r8bf_ls64_asm:
mov x12,#0x7878
L12_b_st:
cbz x1,L12_b_ret
cbz x5,L12_b_ret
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
stp x1,x2,[sp,#368]
stp x22,x16,[sp,#400]
ldp x28,x16,[x4,#0]
neg x17,x16
stp x16,x17,[sp,#432]
cmp x2,x1,lsl #6
b.ne L12_b_gen
cmp x1,#8
b.eq L12_b_nv8_g
cmp x1,#32
b.eq L12_b_m32_g
and x16,x1,#31
cbnz x16,L12_b_gen
L12_b_u32_g:
ldr x16,[sp,#376]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x19,x16
add x27,x29,x16
add x30,x27,x16
add x21,x30,x16
str x23,[sp,#416]
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_b_u32_g_p
b L12_b_u32_n
L12_b_u32_g_p:
L12_b_u32_p:
u32_b_p
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_b_u32_p
L12_b_u32_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_b_u32_g
b L12_b_exit
L12_b_u32_n:
u32_b_n
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_b_u32_n
b L12_b_u32_d
L12_b_m32_g:
add x23,x20,#2048
add x24,x23,#2048
add x19,x24,#2048
add x29,x19,#2048
add x27,x29,#2048
add x30,x27,#2048
add x21,x30,#2048
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_b_m32_g_p
b L12_b_m32_n
L12_b_m32_g_p:
m32_b_p
L12_b_m32_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_b_m32_g
b L12_b_exit
L12_b_m32_n:
m32_b_n
b L12_b_m32_d
L12_b_nv8_g:
add x23,x20,#512
add x24,x23,#512
add x19,x24,#512
add x29,x19,#512
add x27,x29,#512
add x30,x27,#512
add x21,x30,#512
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_b_nv8_g_p
b L12_b_nv8_n
L12_b_nv8_g_p:
nv8_b_p
L12_b_nv8_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_b_nv8_g
b L12_b_exit
L12_b_nv8_n:
nv8_b_n
b L12_b_nv8_d
L12_b_gen:
lsl x16,x2,#3
str x16,[sp,#448]
L12_b_gen_g:
str x20,[sp,#456]
ldp x15,x16,[sp,#368]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x19,x16
add x27,x29,x16
add x30,x27,x16
add x21,x30,x16
add x15,x20,x15,lsl #6
str x15,[sp,#416]
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,L12_b_gen_n
L12_b_gen_p:
s12_b_p
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_b_gen_p
L12_b_gen_d:
ldr x20,[sp,#456]
ldr x16,[sp,#448]
add x20,x20,x16
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_b_gen_g
b L12_b_exit
L12_b_gen_n:
s12_b_n
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_b_gen_n
b L12_b_gen_d
L12_b_exit:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L12_b_ret:
ret
.p2align 4
.globl _ntt60_v104_18x_r8_12bf_nobar_exit_r8bf_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_exit_r8bf_ls64_asm:
mov x12,#0xf0f0
b L12_nbx_st
.globl _ntt60_v104_18x_r8_12bf_nobar_exit_r8u_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_exit_r8u_ls64_asm:
mov x12,#0x5050
b L12_nbx_st
.globl _ntt60_v104_18x_r8_12bf_nobar_exit_r4in_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_exit_r4in_ls64_asm:
mov x12,#0xcccc
b L12_nbx_st
.globl _ntt60_v104_18x_r8_12bf_nobar_exit_pos_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_exit_pos_ls64_asm:
mov x12,#0x0
b L12_nbx_st
.globl _ntt60_v104_18x_r8_12bf_nobar_exit_neg1_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_exit_neg1_ls64_asm:
mov x12,#0xffff
b L12_nbx_st
.globl _ntt60_v104_18x_r8_12bf_nobar_exit_s1_r8u_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_exit_s1_r8u_ls64_asm:
mov x12,#0x2828
b L12_nbx_st
.globl _ntt60_v104_18x_r8_12bf_nobar_exit_s1_r8bf_ls64_asm
_ntt60_v104_18x_r8_12bf_nobar_exit_s1_r8bf_ls64_asm:
mov x12,#0x7878
L12_nbx_st:
cbz x1,L12_nbx_ret
cbz x5,L12_nbx_ret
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
stp x1,x2,[sp,#368]
stp x22,x16,[sp,#400]
ldr x28,[x4,#0]
cmp x2,x1,lsl #6
b.ne L12_nbx_gen
cmp x1,#8
b.eq L12_nbx_nv8_g
cmp x1,#32
b.eq L12_nbx_m32_g
and x16,x1,#31
cbnz x16,L12_nbx_gen
L12_nbx_u32_g:
ldr x16,[sp,#376]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x19,x16
add x27,x29,x16
add x30,x27,x16
add x21,x30,x16
str x23,[sp,#416]
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_nbx_u32_g_p
b L12_nbx_u32_n
L12_nbx_u32_g_p:
L12_nbx_u32_p:
u32_nbx_p
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_nbx_u32_p
L12_nbx_u32_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_nbx_u32_g
b L12_nbx_exit
L12_nbx_u32_n:
u32_nbx_n
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_nbx_u32_n
b L12_nbx_u32_d
L12_nbx_m32_g:
add x23,x20,#2048
add x24,x23,#2048
add x19,x24,#2048
add x29,x19,#2048
add x27,x29,#2048
add x30,x27,#2048
add x21,x30,#2048
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_nbx_m32_g_p
b L12_nbx_m32_n
L12_nbx_m32_g_p:
m32_nbx_p
L12_nbx_m32_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_nbx_m32_g
b L12_nbx_exit
L12_nbx_m32_n:
m32_nbx_n
b L12_nbx_m32_d
L12_nbx_nv8_g:
add x23,x20,#512
add x24,x23,#512
add x19,x24,#512
add x29,x19,#512
add x27,x29,#512
add x30,x27,#512
add x21,x30,#512
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_nbx_nv8_g_p
b L12_nbx_nv8_n
L12_nbx_nv8_g_p:
nv8_nbx_p
L12_nbx_nv8_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_nbx_nv8_g
b L12_nbx_exit
L12_nbx_nv8_n:
nv8_nbx_n
b L12_nbx_nv8_d
L12_nbx_gen:
lsl x16,x2,#3
str x16,[sp,#448]
L12_nbx_gen_g:
str x20,[sp,#456]
ldp x15,x16,[sp,#368]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x19,x16
add x27,x29,x16
add x30,x27,x16
add x21,x30,x16
add x15,x20,x15,lsl #6
str x15,[sp,#416]
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,L12_nbx_gen_n
L12_nbx_gen_p:
s12_nbx_p
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_nbx_gen_p
L12_nbx_gen_d:
ldr x20,[sp,#456]
ldr x16,[sp,#448]
add x20,x20,x16
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_nbx_gen_g
b L12_nbx_exit
L12_nbx_gen_n:
s12_nbx_n
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_nbx_gen_n
b L12_nbx_gen_d
L12_nbx_exit:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L12_nbx_ret:
ret
.p2align 4
.globl _ntt60_v104_18x_r8_12bf_bar_exit_r8bf_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_exit_r8bf_ls64_asm:
mov x12,#0xf0f0
b L12_bx_st
.globl _ntt60_v104_18x_r8_12bf_bar_exit_r8u_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_exit_r8u_ls64_asm:
mov x12,#0x5050
b L12_bx_st
.globl _ntt60_v104_18x_r8_12bf_bar_exit_r4in_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_exit_r4in_ls64_asm:
mov x12,#0xcccc
b L12_bx_st
.globl _ntt60_v104_18x_r8_12bf_bar_exit_pos_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_exit_pos_ls64_asm:
mov x12,#0x0
b L12_bx_st
.globl _ntt60_v104_18x_r8_12bf_bar_exit_neg1_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_exit_neg1_ls64_asm:
mov x12,#0xffff
b L12_bx_st
.globl _ntt60_v104_18x_r8_12bf_bar_exit_s1_r8u_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_exit_s1_r8u_ls64_asm:
mov x12,#0x2828
b L12_bx_st
.globl _ntt60_v104_18x_r8_12bf_bar_exit_s1_r8bf_ls64_asm
_ntt60_v104_18x_r8_12bf_bar_exit_s1_r8bf_ls64_asm:
mov x12,#0x7878
L12_bx_st:
cbz x1,L12_bx_ret
cbz x5,L12_bx_ret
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
stp x1,x2,[sp,#368]
stp x22,x16,[sp,#400]
ldp x28,x16,[x4,#0]
neg x17,x16
stp x16,x17,[sp,#432]
cmp x2,x1,lsl #6
b.ne L12_bx_gen
cmp x1,#8
b.eq L12_bx_nv8_g
cmp x1,#32
b.eq L12_bx_m32_g
and x16,x1,#31
cbnz x16,L12_bx_gen
L12_bx_u32_g:
ldr x16,[sp,#376]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x19,x16
add x27,x29,x16
add x30,x27,x16
add x21,x30,x16
str x23,[sp,#416]
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_bx_u32_g_p
b L12_bx_u32_n
L12_bx_u32_g_p:
L12_bx_u32_p:
u32_bx_p
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_bx_u32_p
L12_bx_u32_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_bx_u32_g
b L12_bx_exit
L12_bx_u32_n:
u32_bx_n
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_bx_u32_n
b L12_bx_u32_d
L12_bx_m32_g:
add x23,x20,#2048
add x24,x23,#2048
add x19,x24,#2048
add x29,x19,#2048
add x27,x29,#2048
add x30,x27,#2048
add x21,x30,#2048
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_bx_m32_g_p
b L12_bx_m32_n
L12_bx_m32_g_p:
m32_bx_p
L12_bx_m32_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_bx_m32_g
b L12_bx_exit
L12_bx_m32_n:
m32_bx_n
b L12_bx_m32_d
L12_bx_nv8_g:
add x23,x20,#512
add x24,x23,#512
add x19,x24,#512
add x29,x19,#512
add x27,x29,#512
add x30,x27,#512
add x21,x30,#512
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbz x16,#0,L12_bx_nv8_g_p
b L12_bx_nv8_n
L12_bx_nv8_g_p:
nv8_bx_p
L12_bx_nv8_d:
mov x20,x21
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_bx_nv8_g
b L12_bx_exit
L12_bx_nv8_n:
nv8_bx_n
b L12_bx_nv8_d
L12_bx_gen:
lsl x16,x2,#3
str x16,[sp,#448]
L12_bx_gen_g:
str x20,[sp,#456]
ldp x15,x16,[sp,#368]
add x23,x20,x16
add x24,x23,x16
add x19,x24,x16
add x29,x19,x16
add x27,x29,x16
add x30,x27,x16
add x21,x30,x16
add x15,x20,x15,lsl #6
str x15,[sp,#416]
ld64b x0,[x22]
add x16,x22,#64
ld64b x8,[x16]
add x22,x22,#128
str x22,[sp,#400]
mov x17,x0
mov x22,x1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldr x16,[sp,#424]
extr x15,x16,x16,#1
str x15,[sp,#424]
tbnz x16,#0,L12_bx_gen_n
L12_bx_gen_p:
s12_bx_p
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_bx_gen_p
L12_bx_gen_d:
ldr x20,[sp,#456]
ldr x16,[sp,#448]
add x20,x20,x16
ldp x22,x16,[sp,#400]
cmp x22,x16
b.lo L12_bx_gen_g
b L12_bx_exit
L12_bx_gen_n:
s12_bx_n
ldr x16,[sp,#416]
cmp x20,x16
b.ne L12_bx_gen_n
b L12_bx_gen_d
L12_bx_exit:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L12_bx_ret:
ret
