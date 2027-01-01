// Track W56 r8_v110_18x_untw_12bf_ls64.s: v108 u128 untw/b4/b5 + W56 b2/b3/b4s1.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro u12_pbf_a8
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
.macro u12_bf8 rw, rsh
smulh x16,x8,\rsh
madd x8,x8,\rw,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,\rsh
madd x9,x9,\rw,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,\rsh
madd x10,x10,\rw,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,\rsh
madd x11,x11,\rw,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,\rsh
madd x12,x12,\rw,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,\rsh
madd x13,x13,\rw,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,\rsh
madd x14,x14,\rw,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,\rsh
madd x15,x15,\rw,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
.endm
.macro u12_bf8s rw, rsh
smulh x16,x0,\rsh
madd x0,x0,\rw,x8
msub x0,x16,x28,x0
sub x8,x0,x8,lsl #1
smulh x16,x1,\rsh
madd x1,x1,\rw,x9
msub x1,x16,x28,x1
sub x9,x1,x9,lsl #1
smulh x16,x2,\rsh
madd x2,x2,\rw,x10
msub x2,x16,x28,x2
sub x10,x2,x10,lsl #1
smulh x16,x3,\rsh
madd x3,x3,\rw,x11
msub x3,x16,x28,x3
sub x11,x3,x11,lsl #1
smulh x16,x4,\rsh
madd x4,x4,\rw,x12
msub x4,x16,x28,x4
sub x12,x4,x12,lsl #1
smulh x16,x5,\rsh
madd x5,x5,\rw,x13
msub x5,x16,x28,x5
sub x13,x5,x13,lsl #1
smulh x16,x6,\rsh
madd x6,x6,\rw,x14
msub x6,x16,x28,x6
sub x14,x6,x14,lsl #1
smulh x16,x7,\rsh
madd x7,x7,\rw,x15
msub x7,x16,x28,x7
sub x15,x7,x15,lsl #1
.endm
.macro u12_bar0
smulh x16,x0,x25
msub x0,x16,x28,x0
smulh x16,x1,x25
msub x1,x16,x28,x1
smulh x16,x2,x25
msub x2,x16,x28,x2
smulh x16,x3,x25
msub x3,x16,x28,x3
smulh x16,x4,x25
msub x4,x16,x28,x4
smulh x16,x5,x25
msub x5,x16,x28,x5
smulh x16,x6,x25
msub x6,x16,x28,x6
smulh x16,x7,x25
msub x7,x16,x28,x7
.endm
.macro u12_bar8
smulh x16,x8,x25
msub x8,x16,x28,x8
smulh x16,x9,x25
msub x9,x16,x28,x9
smulh x16,x10,x25
msub x10,x16,x28,x10
smulh x16,x11,x25
msub x11,x16,x28,x11
smulh x16,x12,x25
msub x12,x16,x28,x12
smulh x16,x13,x25
msub x13,x16,x28,x13
smulh x16,x14,x25
msub x14,x16,x28,x14
smulh x16,x15,x25
msub x15,x16,x28,x15
.endm
.macro u12_inc8p
add x20,x20,#64
add x23,x23,#64
add x24,x24,#64
add x19,x19,#64
add x29,x29,#64
add x27,x27,#64
add x30,x30,#64
add x21,x21,#64
.endm
.macro u12_step_nb
ld64b x0,[x20]
ld64b x8,[x29]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
u12_pbf_a8
st64b x0,[x29]
ld64b x0,[x20]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
u12_pbf_a8
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
u12_pbf_a8
st64b x0,[x21]
ld64b x0,[x23]
u12_pbf_a8
st64b x8,[x19]
ld64b x8,[x24]
u12_bf8s x17, x22
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
u12_bf8 x17, x22
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
u12_bf8 x17, x22
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#416]
u12_bf8s x25, x26
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#432]
u12_bf8 x25, x26
st64b x0,[x19]
st64b x8,[x21]
u12_inc8p
.endm
.macro u12_u4_nb
u12_step_nb
u12_step_nb
u12_step_nb
u12_step_nb
.endm
.macro u12_u16_nb
u12_u4_nb
u12_u4_nb
u12_u4_nb
u12_u4_nb
.endm
.macro u12_u64_nb
u12_u16_nb
u12_u16_nb
u12_u16_nb
u12_u16_nb
.endm
.macro u12_u128_nb
u12_u64_nb
u12_u64_nb
.endm
.macro u12_step_b4
ldr x25,[sp,#448]
ld64b x0,[x20]
ld64b x8,[x29]
u12_pbf_a8
u12_bar0
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
u12_pbf_a8
st64b x0,[x29]
ld64b x0,[x20]
u12_pbf_a8
u12_bar8
u12_bar0
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
u12_pbf_a8
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
u12_pbf_a8
st64b x0,[x21]
ld64b x0,[x23]
u12_pbf_a8
u12_bar8
st64b x8,[x19]
ld64b x8,[x24]
u12_bf8s x17, x22
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
u12_bf8 x17, x22
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
u12_bf8 x17, x22
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#416]
u12_bf8s x25, x26
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#432]
u12_bf8 x25, x26
st64b x0,[x19]
st64b x8,[x21]
u12_inc8p
.endm
.macro u12_u4_b4
u12_step_b4
u12_step_b4
u12_step_b4
u12_step_b4
.endm
.macro u12_u16_b4
u12_u4_b4
u12_u4_b4
u12_u4_b4
u12_u4_b4
.endm
.macro u12_u64_b4
u12_u16_b4
u12_u16_b4
u12_u16_b4
u12_u16_b4
.endm
.macro u12_u128_b4
u12_u64_b4
u12_u64_b4
.endm
.macro u12_step_b5
ldr x25,[sp,#448]
ld64b x0,[x20]
ld64b x8,[x29]
u12_pbf_a8
u12_bar8
u12_bar0
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
u12_pbf_a8
u12_bar8
st64b x0,[x29]
ld64b x0,[x20]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
u12_pbf_a8
u12_bar8
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
u12_pbf_a8
u12_bar8
st64b x0,[x21]
ld64b x0,[x23]
u12_pbf_a8
st64b x8,[x19]
ld64b x8,[x24]
u12_bf8s x17, x22
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
u12_bf8 x17, x22
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
u12_bf8 x17, x22
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#416]
u12_bf8s x25, x26
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#432]
u12_bf8 x25, x26
st64b x0,[x19]
st64b x8,[x21]
u12_inc8p
.endm
.macro u12_u4_b5
u12_step_b5
u12_step_b5
u12_step_b5
u12_step_b5
.endm
.macro u12_u16_b5
u12_u4_b5
u12_u4_b5
u12_u4_b5
u12_u4_b5
.endm
.macro u12_u64_b5
u12_u16_b5
u12_u16_b5
u12_u16_b5
u12_u16_b5
.endm
.macro u12_u128_b5
u12_u64_b5
u12_u64_b5
.endm
.macro u12_step_b4n
ldr x25,[sp,#448]
ld64b x0,[x20]
ld64b x8,[x29]
u12_pbf_a8
u12_bar0
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
u12_pbf_a8
st64b x0,[x29]
ld64b x0,[x20]
u12_pbf_a8
u12_bar8
u12_bar0
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
u12_pbf_a8
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
u12_pbf_a8
st64b x0,[x21]
ld64b x0,[x23]
u12_pbf_a8
u12_bar8
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#480]
u12_bf8s x25, x26
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
u12_bf8 x17, x22
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
u12_bf8 x17, x22
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#416]
u12_bf8s x25, x26
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
sub x0,x0,x8
add x8,x0,x8,lsl #1
neg x8,x8
sub x1,x1,x9
add x9,x1,x9,lsl #1
neg x9,x9
sub x2,x2,x10
add x10,x2,x10,lsl #1
neg x10,x10
sub x3,x3,x11
add x11,x3,x11,lsl #1
neg x11,x11
sub x4,x4,x12
add x12,x4,x12,lsl #1
neg x12,x12
sub x5,x5,x13
add x13,x5,x13,lsl #1
neg x13,x13
sub x6,x6,x14
add x14,x6,x14,lsl #1
neg x14,x14
sub x7,x7,x15
add x15,x7,x15,lsl #1
neg x15,x15
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#432]
u12_bf8 x25, x26
st64b x8,[x19]
st64b x0,[x21]
u12_inc8p
.endm
.macro u12_u4_b4n
u12_step_b4n
u12_step_b4n
u12_step_b4n
u12_step_b4n
.endm
.macro u12_u16_b4n
u12_u4_b4n
u12_u4_b4n
u12_u4_b4n
u12_u4_b4n
.endm
.macro u12_u64_b4n
u12_u16_b4n
u12_u16_b4n
u12_u16_b4n
u12_u16_b4n
.endm
.macro u12_u128_b4n
u12_u64_b4n
u12_u64_b4n
.endm
.macro u12_step_b5n
ldr x25,[sp,#448]
ld64b x0,[x20]
ld64b x8,[x29]
u12_pbf_a8
u12_bar8
u12_bar0
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
u12_pbf_a8
u12_bar8
st64b x0,[x29]
ld64b x0,[x20]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
u12_pbf_a8
u12_bar8
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
u12_pbf_a8
u12_bar8
st64b x0,[x21]
ld64b x0,[x23]
u12_pbf_a8
st64b x8,[x19]
ld64b x8,[x24]
ldp x25,x26,[sp,#480]
u12_bf8s x25, x26
st64b x0,[x24]
st64b x8,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
u12_bf8 x17, x22
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
u12_bf8 x17, x22
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#416]
u12_bf8s x25, x26
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
sub x0,x0,x8
add x8,x0,x8,lsl #1
neg x8,x8
sub x1,x1,x9
add x9,x1,x9,lsl #1
neg x9,x9
sub x2,x2,x10
add x10,x2,x10,lsl #1
neg x10,x10
sub x3,x3,x11
add x11,x3,x11,lsl #1
neg x11,x11
sub x4,x4,x12
add x12,x4,x12,lsl #1
neg x12,x12
sub x5,x5,x13
add x13,x5,x13,lsl #1
neg x13,x13
sub x6,x6,x14
add x14,x6,x14,lsl #1
neg x14,x14
sub x7,x7,x15
add x15,x7,x15,lsl #1
neg x15,x15
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#432]
u12_bf8 x25, x26
st64b x8,[x19]
st64b x0,[x21]
u12_inc8p
.endm
.macro u12_u4_b5n
u12_step_b5n
u12_step_b5n
u12_step_b5n
u12_step_b5n
.endm
.macro u12_u16_b5n
u12_u4_b5n
u12_u4_b5n
u12_u4_b5n
u12_u4_b5n
.endm
.macro u12_u64_b5n
u12_u16_b5n
u12_u16_b5n
u12_u16_b5n
u12_u16_b5n
.endm
.macro u12_u128_b5n
u12_u64_b5n
u12_u64_b5n
.endm
.p2align 4
.globl _ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm
_ntt60_v108_18x_r8_ct_untw_12bf_u128_ls64_asm:
cbz x1,LU12_nb_ret
cbz x5,LU12_nb_ret
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x4,[sp,#352]
stp x1,x5,[sp,#368]
mov x20,x0
lsl x16,x2,#3
sub x16,x16,x1,lsl #6
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
add x23,x20,x2
add x24,x23,x2
add x19,x24,x2
lsl x17,x2,#2
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
ldp x17,x22,[x4,#16]
b LU12_nb_g
LU12_nb_adv:
add x20,x20,x16
add x23,x23,x16
add x24,x24,x16
add x19,x19,x16
add x29,x29,x16
add x27,x27,x16
add x30,x30,x16
add x21,x21,x16
LU12_nb_g:
ldr x16,[sp,#368]
add x14,x20,x16,lsl #6
str x14,[sp,#464]
and x15,x16,#127
cbz x15,LU12_nb_u128
and x15,x16,#63
cbz x15,LU12_nb_u64
and x15,x16,#15
cbz x15,LU12_nb_u16
and x14,x16,#3
cbz x14,LU12_nb_u4
cmp x14,#2
b.eq LU12_nb_t2
b.hi LU12_nb_t1
b LU12_nb_t3
LU12_nb_u128:
u12_u128_nb
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_nb_u128
b LU12_nb_dn
LU12_nb_u64:
u12_u64_nb
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_nb_u64
b LU12_nb_dn
LU12_nb_u16:
u12_u16_nb
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_nb_u16
b LU12_nb_dn
LU12_nb_u4:
u12_step_nb
LU12_nb_t1:
u12_step_nb
LU12_nb_t2:
u12_step_nb
LU12_nb_t3:
u12_step_nb
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_nb_u4
LU12_nb_dn:
ldp x9,x16,[sp,#376]
subs x9,x9,#1
str x9,[sp,#376]
b.ne LU12_nb_adv
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
LU12_nb_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_r8_ct_untw_12bf_b4_u128_ls64_asm
_ntt60_v108_18x_r8_ct_untw_12bf_b4_u128_ls64_asm:
cbz x1,LU12_b4_ret
cbz x5,LU12_b4_ret
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x4,[sp,#352]
stp x1,x5,[sp,#368]
mov x20,x0
lsl x16,x2,#3
sub x16,x16,x1,lsl #6
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#448]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
add x23,x20,x2
add x24,x23,x2
add x19,x24,x2
lsl x17,x2,#2
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
ldp x17,x22,[x4,#16]
b LU12_b4_g
LU12_b4_adv:
add x20,x20,x16
add x23,x23,x16
add x24,x24,x16
add x19,x19,x16
add x29,x29,x16
add x27,x27,x16
add x30,x30,x16
add x21,x21,x16
LU12_b4_g:
ldr x16,[sp,#368]
add x14,x20,x16,lsl #6
str x14,[sp,#464]
and x15,x16,#127
cbz x15,LU12_b4_u128
and x15,x16,#63
cbz x15,LU12_b4_u64
and x15,x16,#15
cbz x15,LU12_b4_u16
and x14,x16,#3
cbz x14,LU12_b4_u4
cmp x14,#2
b.eq LU12_b4_t2
b.hi LU12_b4_t1
b LU12_b4_t3
LU12_b4_u128:
u12_u128_b4
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b4_u128
b LU12_b4_dn
LU12_b4_u64:
u12_u64_b4
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b4_u64
b LU12_b4_dn
LU12_b4_u16:
u12_u16_b4
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b4_u16
b LU12_b4_dn
LU12_b4_u4:
u12_step_b4
LU12_b4_t1:
u12_step_b4
LU12_b4_t2:
u12_step_b4
LU12_b4_t3:
u12_step_b4
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b4_u4
LU12_b4_dn:
ldp x9,x16,[sp,#376]
subs x9,x9,#1
str x9,[sp,#376]
b.ne LU12_b4_adv
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
LU12_b4_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_r8_ct_untw_12bf_b5_u128_ls64_asm
_ntt60_v108_18x_r8_ct_untw_12bf_b5_u128_ls64_asm:
cbz x1,LU12_b5_ret
cbz x5,LU12_b5_ret
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x4,[sp,#352]
stp x1,x5,[sp,#368]
mov x20,x0
lsl x16,x2,#3
sub x16,x16,x1,lsl #6
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#448]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
add x23,x20,x2
add x24,x23,x2
add x19,x24,x2
lsl x17,x2,#2
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
ldp x17,x22,[x4,#16]
b LU12_b5_g
LU12_b5_adv:
add x20,x20,x16
add x23,x23,x16
add x24,x24,x16
add x19,x19,x16
add x29,x29,x16
add x27,x27,x16
add x30,x30,x16
add x21,x21,x16
LU12_b5_g:
ldr x16,[sp,#368]
add x14,x20,x16,lsl #6
str x14,[sp,#464]
and x15,x16,#127
cbz x15,LU12_b5_u128
and x15,x16,#63
cbz x15,LU12_b5_u64
and x15,x16,#15
cbz x15,LU12_b5_u16
and x14,x16,#3
cbz x14,LU12_b5_u4
cmp x14,#2
b.eq LU12_b5_t2
b.hi LU12_b5_t1
b LU12_b5_t3
LU12_b5_u128:
u12_u128_b5
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b5_u128
b LU12_b5_dn
LU12_b5_u64:
u12_u64_b5
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b5_u64
b LU12_b5_dn
LU12_b5_u16:
u12_u16_b5
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b5_u16
b LU12_b5_dn
LU12_b5_u4:
u12_step_b5
LU12_b5_t1:
u12_step_b5
LU12_b5_t2:
u12_step_b5
LU12_b5_t3:
u12_step_b5
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b5_u4
LU12_b5_dn:
ldp x9,x16,[sp,#376]
subs x9,x9,#1
str x9,[sp,#376]
b.ne LU12_b5_adv
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
LU12_b5_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_r8_ct_untw_12bf_b4_neg_u128_ls64_asm
_ntt60_v108_18x_r8_ct_untw_12bf_b4_neg_u128_ls64_asm:
cbz x1,LU12_b4n_ret
cbz x5,LU12_b4n_ret
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x4,[sp,#352]
stp x1,x5,[sp,#368]
mov x20,x0
lsl x16,x2,#3
sub x16,x16,x1,lsl #6
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#448]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
ldp x16,x17,[x4,#64]
stp x16,x17,[sp,#480]
add x23,x20,x2
add x24,x23,x2
add x19,x24,x2
lsl x17,x2,#2
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
ldp x17,x22,[x4,#16]
b LU12_b4n_g
LU12_b4n_adv:
add x20,x20,x16
add x23,x23,x16
add x24,x24,x16
add x19,x19,x16
add x29,x29,x16
add x27,x27,x16
add x30,x30,x16
add x21,x21,x16
LU12_b4n_g:
ldr x16,[sp,#368]
add x14,x20,x16,lsl #6
str x14,[sp,#464]
and x15,x16,#127
cbz x15,LU12_b4n_u128
and x15,x16,#63
cbz x15,LU12_b4n_u64
and x15,x16,#15
cbz x15,LU12_b4n_u16
and x14,x16,#3
cbz x14,LU12_b4n_u4
cmp x14,#2
b.eq LU12_b4n_t2
b.hi LU12_b4n_t1
b LU12_b4n_t3
LU12_b4n_u128:
u12_u128_b4n
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b4n_u128
b LU12_b4n_dn
LU12_b4n_u64:
u12_u64_b4n
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b4n_u64
b LU12_b4n_dn
LU12_b4n_u16:
u12_u16_b4n
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b4n_u16
b LU12_b4n_dn
LU12_b4n_u4:
u12_step_b4n
LU12_b4n_t1:
u12_step_b4n
LU12_b4n_t2:
u12_step_b4n
LU12_b4n_t3:
u12_step_b4n
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b4n_u4
LU12_b4n_dn:
ldp x9,x16,[sp,#376]
subs x9,x9,#1
str x9,[sp,#376]
b.ne LU12_b4n_adv
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
LU12_b4n_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_r8_ct_untw_12bf_b5_neg_u128_ls64_asm
_ntt60_v108_18x_r8_ct_untw_12bf_b5_neg_u128_ls64_asm:
cbz x1,LU12_b5n_ret
cbz x5,LU12_b5n_ret
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x4,[sp,#352]
stp x1,x5,[sp,#368]
mov x20,x0
lsl x16,x2,#3
sub x16,x16,x1,lsl #6
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#448]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
ldp x16,x17,[x4,#64]
stp x16,x17,[sp,#480]
add x23,x20,x2
add x24,x23,x2
add x19,x24,x2
lsl x17,x2,#2
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
ldp x17,x22,[x4,#16]
b LU12_b5n_g
LU12_b5n_adv:
add x20,x20,x16
add x23,x23,x16
add x24,x24,x16
add x19,x19,x16
add x29,x29,x16
add x27,x27,x16
add x30,x30,x16
add x21,x21,x16
LU12_b5n_g:
ldr x16,[sp,#368]
add x14,x20,x16,lsl #6
str x14,[sp,#464]
and x15,x16,#127
cbz x15,LU12_b5n_u128
and x15,x16,#63
cbz x15,LU12_b5n_u64
and x15,x16,#15
cbz x15,LU12_b5n_u16
and x14,x16,#3
cbz x14,LU12_b5n_u4
cmp x14,#2
b.eq LU12_b5n_t2
b.hi LU12_b5n_t1
b LU12_b5n_t3
LU12_b5n_u128:
u12_u128_b5n
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b5n_u128
b LU12_b5n_dn
LU12_b5n_u64:
u12_u64_b5n
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b5n_u64
b LU12_b5n_dn
LU12_b5n_u16:
u12_u16_b5n
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b5n_u16
b LU12_b5n_dn
LU12_b5n_u4:
u12_step_b5n
LU12_b5n_t1:
u12_step_b5n
LU12_b5n_t2:
u12_step_b5n
LU12_b5n_t3:
u12_step_b5n
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_b5n_u4
LU12_b5n_dn:
ldp x9,x16,[sp,#376]
subs x9,x9,#1
str x9,[sp,#376]
b.ne LU12_b5n_adv
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
LU12_b5n_ret:
ret
.macro u12_p4 m
\m
\m
\m
\m
.endm
.macro u12_p16 m
u12_p4 \m
u12_p4 \m
u12_p4 \m
u12_p4 \m
.endm
.macro u12_p64 m
u12_p16 \m
u12_p16 \m
u12_p16 \m
u12_p16 \m
.endm
.macro u12_p128 m
u12_p64 \m
u12_p64 \m
.endm
.macro u12_fn_pos sfx, m
cbz x1,LU12_ret\sfx
cbz x5,LU12_ret\sfx
mov x9,sp
sub x10,x9,#640
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
stp x9,x4,[sp,#352]
stp x1,x5,[sp,#368]
mov x20,x0
lsl x16,x2,#3
sub x16,x16,x1,lsl #6
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#448]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
add x23,x20,x2
add x24,x23,x2
add x19,x24,x2
lsl x17,x2,#2
add x29,x20,x17
add x27,x23,x17
add x30,x24,x17
add x21,x19,x17
ldp x17,x22,[x4,#16]
b LU12_g\sfx
LU12_adv\sfx:
add x20,x20,x16
add x23,x23,x16
add x24,x24,x16
add x19,x19,x16
add x29,x29,x16
add x27,x27,x16
add x30,x30,x16
add x21,x21,x16
LU12_g\sfx:
ldr x16,[sp,#368]
add x14,x20,x16,lsl #6
str x14,[sp,#464]
and x15,x16,#127
cbz x15,LU12_u128\sfx
and x15,x16,#63
cbz x15,LU12_u64\sfx
and x15,x16,#15
cbz x15,LU12_u16\sfx
and x14,x16,#3
cbz x14,LU12_u4\sfx
cmp x14,#2
b.eq LU12_t2\sfx
b.hi LU12_t1\sfx
b LU12_t3\sfx
LU12_u128\sfx:
u12_p128 \m
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_u128\sfx
b LU12_dn\sfx
LU12_u64\sfx:
u12_p64 \m
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_u64\sfx
b LU12_dn\sfx
LU12_u16\sfx:
u12_p16 \m
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_u16\sfx
b LU12_dn\sfx
LU12_u4\sfx:
\m
LU12_t1\sfx:
\m
LU12_t2\sfx:
\m
LU12_t3\sfx:
\m
ldr x16,[sp,#464]
cmp x20,x16
b.ne LU12_u4\sfx
LU12_dn\sfx:
ldp x9,x16,[sp,#376]
subs x9,x9,#1
str x9,[sp,#376]
b.ne LU12_adv\sfx
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
LU12_ret\sfx:
ret
.endm
.macro u12_step_b2
ldr x25,[sp,#448]
ld64b x0,[x20]
ld64b x8,[x29]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
u12_pbf_a8
st64b x0,[x29]
ld64b x0,[x20]
u12_pbf_a8
u12_bar8
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
u12_pbf_a8
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
u12_pbf_a8
st64b x0,[x21]
ld64b x0,[x23]
u12_pbf_a8
u12_bar8
st64b x8,[x19]
ld64b x8,[x24]
u12_bf8s x17, x22
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
u12_bf8 x17, x22
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
u12_bf8 x17, x22
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#416]
u12_bf8s x25, x26
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#432]
u12_bf8 x25, x26
st64b x0,[x19]
st64b x8,[x21]
u12_inc8p
.endm
.p2align 4
.globl _ntt60_v110_18x_r8_ct_untw_12bf_b2_u128_ls64_asm
_ntt60_v110_18x_r8_ct_untw_12bf_b2_u128_ls64_asm:
u12_fn_pos _b2, u12_step_b2
.macro u12_step_b3
ldr x25,[sp,#448]
ld64b x0,[x20]
ld64b x8,[x29]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
u12_pbf_a8
st64b x0,[x29]
ld64b x0,[x20]
u12_pbf_a8
u12_bar8
u12_bar0
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
u12_pbf_a8
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
u12_pbf_a8
st64b x0,[x21]
ld64b x0,[x23]
u12_pbf_a8
u12_bar8
st64b x8,[x19]
ld64b x8,[x24]
u12_bf8s x17, x22
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
u12_bf8 x17, x22
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
u12_bf8 x17, x22
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#416]
u12_bf8s x25, x26
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#432]
u12_bf8 x25, x26
st64b x0,[x19]
st64b x8,[x21]
u12_inc8p
.endm
.p2align 4
.globl _ntt60_v110_18x_r8_ct_untw_12bf_b3_u128_ls64_asm
_ntt60_v110_18x_r8_ct_untw_12bf_b3_u128_ls64_asm:
u12_fn_pos _b3, u12_step_b3
.macro u12_step_b4s1
ldr x25,[sp,#448]
ld64b x0,[x20]
ld64b x8,[x29]
u12_pbf_a8
u12_bar8
st64b x8,[x20]
st64b x0,[sp]
ld64b x0,[x24]
ld64b x8,[x30]
u12_pbf_a8
u12_bar8
st64b x0,[x29]
ld64b x0,[x20]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x24]
ld64b x0,[x23]
ld64b x8,[x27]
u12_pbf_a8
u12_bar8
st64b x8,[x23]
st64b x0,[x27]
ld64b x0,[x19]
ld64b x8,[x21]
u12_pbf_a8
u12_bar8
st64b x0,[x21]
ld64b x0,[x23]
u12_pbf_a8
st64b x8,[x19]
ld64b x8,[x24]
u12_bf8s x17, x22
st64b x8,[x24]
st64b x0,[x30]
ld64b x0,[sp]
ld64b x8,[x29]
u12_bf8 x17, x22
st64b x8,[sp]
st64b x0,[x23]
ld64b x0,[x27]
ld64b x8,[x21]
u12_bf8 x17, x22
st64b x8,[x21]
ld64b x8,[x23]
ldp x25,x26,[sp,#416]
u12_bf8s x25, x26
st64b x0,[x23]
st64b x8,[x27]
ld64b x0,[x20]
ld64b x8,[x19]
u12_pbf_a8
st64b x8,[x20]
st64b x0,[x29]
ld64b x0,[sp]
ld64b x8,[x21]
ldp x25,x26,[sp,#432]
u12_bf8 x25, x26
st64b x0,[x19]
st64b x8,[x21]
u12_inc8p
.endm
.p2align 4
.globl _ntt60_v110_18x_r8_ct_untw_12bf_b4s1_u128_ls64_asm
_ntt60_v110_18x_r8_ct_untw_12bf_b4s1_u128_ls64_asm:
u12_fn_pos _b4s1, u12_step_b4s1
