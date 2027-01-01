// Track W60 aux_v109_tracka_ls64.s: Dirichlet-1024 strided-sub tbld_modp6 + ld64b coalesce u64 + OOL tbld_modp6 u128 + ld64b hash_p64 + u128/u256.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro p31_pair
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
.endm
.macro p31_u16
p31_pair
p31_pair
p31_pair
p31_pair
p31_pair
p31_pair
p31_pair
p31_pair
.endm
.macro p31_u64
p31_u16
p31_u16
p31_u16
p31_u16
.endm
.macro p31_u128
p31_u64
p31_u64
.endm
.macro p31_u256
p31_u128
p31_u128
.endm
.p2align 4
.globl _part_31b_h2_1pass_h1_v108_asm
_part_31b_h2_1pass_h1_v108_asm:
cbz x1,Lp31_3
lsr x6,x1,#8
cbz x6,Lp31_1
Lp31_0:
p31_u256
subs x6,x6,#1
b.ne Lp31_0
Lp31_1:
and x6,x1,#255
cbz x6,Lp31_3
Lp31_2:
ldp x8,x9,[x0],#32
ldp x10,x11,[x0,#-16]
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne Lp31_2
Lp31_3:
ret
.macro creq_4
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x10,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x10,x11,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x12,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x14,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x14,x15,[x5],#16
str x5,[x2,x4,lsl #3]
.endm
.macro creq_32
creq_4
creq_4
creq_4
creq_4
creq_4
creq_4
creq_4
creq_4
.endm
.macro creq_128
creq_32
creq_32
creq_32
creq_32
.endm
.globl _part_comb_req16_1pass_v108_asm
_part_comb_req16_1pass_v108_asm:
cbz x1,Lcreq_3
lsr x6,x1,#7
cbz x6,Lcreq_1
Lcreq_0:
creq_128
subs x6,x6,#1
b.ne Lcreq_0
Lcreq_1:
and x6,x1,#127
cbz x6,Lcreq_3
Lcreq_2:
ldp x8,x9,[x0],#16
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne Lcreq_2
Lcreq_3:
ret
.macro r16_h4_s0
ld64b x8,[x5]
add x5,x5,#64
and x7,x8,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
and x7,x10,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
and x7,x12,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
and x7,x14,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
.endm
.macro r16_h32_s0
r16_h4_s0
r16_h4_s0
r16_h4_s0
r16_h4_s0
r16_h4_s0
r16_h4_s0
r16_h4_s0
r16_h4_s0
.endm
.macro r16_h64_s0
r16_h32_s0
r16_h32_s0
.endm
.macro r16_h128_s0
r16_h64_s0
r16_h64_s0
.endm
.macro r16_s4_s0
ld64b x8,[x0]
add x0,x0,#64
and x7,x8,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
and x7,x10,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x10,x11,[x16],#16
str x16,[x3,x7,lsl #3]
and x7,x12,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x12,x13,[x16],#16
str x16,[x3,x7,lsl #3]
and x7,x14,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x14,x15,[x16],#16
str x16,[x3,x7,lsl #3]
.endm
.macro r16_s32_s0
r16_s4_s0
r16_s4_s0
r16_s4_s0
r16_s4_s0
r16_s4_s0
r16_s4_s0
r16_s4_s0
r16_s4_s0
.endm
.macro r16_s64_s0
r16_s32_s0
r16_s32_s0
.endm
.macro r16_s128_s0
r16_s64_s0
r16_s64_s0
.endm
.macro r16_h4_s16
ld64b x8,[x5]
add x5,x5,#64
ubfx x7,x8,#16,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
ubfx x7,x10,#16,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
ubfx x7,x12,#16,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
ubfx x7,x14,#16,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
.endm
.macro r16_h32_s16
r16_h4_s16
r16_h4_s16
r16_h4_s16
r16_h4_s16
r16_h4_s16
r16_h4_s16
r16_h4_s16
r16_h4_s16
.endm
.macro r16_h64_s16
r16_h32_s16
r16_h32_s16
.endm
.macro r16_h128_s16
r16_h64_s16
r16_h64_s16
.endm
.macro r16_s4_s16
ld64b x8,[x0]
add x0,x0,#64
ubfx x7,x8,#16,#16
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
ubfx x7,x10,#16,#16
ldr x16,[x3,x7,lsl #3]
stp x10,x11,[x16],#16
str x16,[x3,x7,lsl #3]
ubfx x7,x12,#16,#16
ldr x16,[x3,x7,lsl #3]
stp x12,x13,[x16],#16
str x16,[x3,x7,lsl #3]
ubfx x7,x14,#16,#16
ldr x16,[x3,x7,lsl #3]
stp x14,x15,[x16],#16
str x16,[x3,x7,lsl #3]
.endm
.macro r16_s32_s16
r16_s4_s16
r16_s4_s16
r16_s4_s16
r16_s4_s16
r16_s4_s16
r16_s4_s16
r16_s4_s16
r16_s4_s16
.endm
.macro r16_s64_s16
r16_s32_s16
r16_s32_s16
.endm
.macro r16_s128_s16
r16_s64_s16
r16_s64_s16
.endm
.macro r16_h4_s32
ld64b x8,[x5]
add x5,x5,#64
ubfx x7,x8,#32,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
ubfx x7,x10,#32,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
ubfx x7,x12,#32,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
ubfx x7,x14,#32,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
.endm
.macro r16_h32_s32
r16_h4_s32
r16_h4_s32
r16_h4_s32
r16_h4_s32
r16_h4_s32
r16_h4_s32
r16_h4_s32
r16_h4_s32
.endm
.macro r16_h64_s32
r16_h32_s32
r16_h32_s32
.endm
.macro r16_h128_s32
r16_h64_s32
r16_h64_s32
.endm
.macro r16_s4_s32
ld64b x8,[x0]
add x0,x0,#64
ubfx x7,x8,#32,#16
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
ubfx x7,x10,#32,#16
ldr x16,[x3,x7,lsl #3]
stp x10,x11,[x16],#16
str x16,[x3,x7,lsl #3]
ubfx x7,x12,#32,#16
ldr x16,[x3,x7,lsl #3]
stp x12,x13,[x16],#16
str x16,[x3,x7,lsl #3]
ubfx x7,x14,#32,#16
ldr x16,[x3,x7,lsl #3]
stp x14,x15,[x16],#16
str x16,[x3,x7,lsl #3]
.endm
.macro r16_s32_s32
r16_s4_s32
r16_s4_s32
r16_s4_s32
r16_s4_s32
r16_s4_s32
r16_s4_s32
r16_s4_s32
r16_s4_s32
.endm
.macro r16_s64_s32
r16_s32_s32
r16_s32_s32
.endm
.macro r16_s128_s32
r16_s64_s32
r16_s64_s32
.endm
.macro r16_h4_s48
ld64b x8,[x5]
add x5,x5,#64
lsr x7,x8,#48
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x10,#48
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x12,#48
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x14,#48
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
.endm
.macro r16_h32_s48
r16_h4_s48
r16_h4_s48
r16_h4_s48
r16_h4_s48
r16_h4_s48
r16_h4_s48
r16_h4_s48
r16_h4_s48
.endm
.macro r16_h64_s48
r16_h32_s48
r16_h32_s48
.endm
.macro r16_h128_s48
r16_h64_s48
r16_h64_s48
.endm
.macro r16_s4_s48
ld64b x8,[x0]
add x0,x0,#64
lsr x7,x8,#48
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x10,#48
ldr x16,[x3,x7,lsl #3]
stp x10,x11,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x12,#48
ldr x16,[x3,x7,lsl #3]
stp x12,x13,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x14,#48
ldr x16,[x3,x7,lsl #3]
stp x14,x15,[x16],#16
str x16,[x3,x7,lsl #3]
.endm
.macro r16_s32_s48
r16_s4_s48
r16_s4_s48
r16_s4_s48
r16_s4_s48
r16_s4_s48
r16_s4_s48
r16_s4_s48
r16_s4_s48
.endm
.macro r16_s64_s48
r16_s32_s48
r16_s32_s48
.endm
.macro r16_s128_s48
r16_s64_s48
r16_s64_s48
.endm
.macro r16_h4_gen
ld64b x8,[x5]
add x5,x5,#64
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x10,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x12,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x14,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
.endm
.macro r16_h32_gen
r16_h4_gen
r16_h4_gen
r16_h4_gen
r16_h4_gen
r16_h4_gen
r16_h4_gen
r16_h4_gen
r16_h4_gen
.endm
.macro r16_h64_gen
r16_h32_gen
r16_h32_gen
.endm
.macro r16_h128_gen
r16_h64_gen
r16_h64_gen
.endm
.macro r16_s4_gen
ld64b x8,[x0]
add x0,x0,#64
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x10,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x10,x11,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x12,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x12,x13,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x14,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x14,x15,[x16],#16
str x16,[x3,x7,lsl #3]
.endm
.macro r16_s32_gen
r16_s4_gen
r16_s4_gen
r16_s4_gen
r16_s4_gen
r16_s4_gen
r16_s4_gen
r16_s4_gen
r16_s4_gen
.endm
.macro r16_s64_gen
r16_s32_gen
r16_s32_gen
.endm
.macro r16_s128_gen
r16_s64_gen
r16_s64_gen
.endm
.p2align 4
.globl _radix16_pass_u128_v108_asm
_radix16_pass_u128_v108_asm:
cbz x1,Lr16_ret
mov x5,x0
cbz x4,Lr16_s0
cmp x4,#16
b.eq Lr16_s16
cmp x4,#32
b.eq Lr16_s32
cmp x4,#48
b.eq Lr16_s48
b Lr16_gen
Lr16_s0:
lsr x6,x1,#7
cbz x6,Lr16_s0_h1
Lr16_s0_h0:
r16_h128_s0
subs x6,x6,#1
b.ne Lr16_s0_h0
Lr16_s0_h1:
and x6,x1,#127
cbz x6,Lr16_s0_s0c
Lr16_s0_h2:
ldr x7,[x5],#16
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_s0_h2
Lr16_s0_s0c:
lsr x6,x1,#7
cbz x6,Lr16_s0_s1
Lr16_s0_s0:
r16_s128_s0
subs x6,x6,#1
b.ne Lr16_s0_s0
Lr16_s0_s1:
and x6,x1,#127
cbz x6,Lr16_ret
Lr16_s0_s2:
ldp x8,x9,[x0],#16
and x7,x8,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_s0_s2
ret
Lr16_s16:
lsr x6,x1,#7
cbz x6,Lr16_s16_h1
Lr16_s16_h0:
r16_h128_s16
subs x6,x6,#1
b.ne Lr16_s16_h0
Lr16_s16_h1:
and x6,x1,#127
cbz x6,Lr16_s16_s0c
Lr16_s16_h2:
ldr x7,[x5],#16
ubfx x7,x7,#16,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_s16_h2
Lr16_s16_s0c:
lsr x6,x1,#7
cbz x6,Lr16_s16_s1
Lr16_s16_s0:
r16_s128_s16
subs x6,x6,#1
b.ne Lr16_s16_s0
Lr16_s16_s1:
and x6,x1,#127
cbz x6,Lr16_ret
Lr16_s16_s2:
ldp x8,x9,[x0],#16
ubfx x7,x8,#16,#16
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_s16_s2
ret
Lr16_s32:
lsr x6,x1,#7
cbz x6,Lr16_s32_h1
Lr16_s32_h0:
r16_h128_s32
subs x6,x6,#1
b.ne Lr16_s32_h0
Lr16_s32_h1:
and x6,x1,#127
cbz x6,Lr16_s32_s0c
Lr16_s32_h2:
ldr x7,[x5],#16
ubfx x7,x7,#32,#16
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_s32_h2
Lr16_s32_s0c:
lsr x6,x1,#7
cbz x6,Lr16_s32_s1
Lr16_s32_s0:
r16_s128_s32
subs x6,x6,#1
b.ne Lr16_s32_s0
Lr16_s32_s1:
and x6,x1,#127
cbz x6,Lr16_ret
Lr16_s32_s2:
ldp x8,x9,[x0],#16
ubfx x7,x8,#32,#16
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_s32_s2
ret
Lr16_s48:
lsr x6,x1,#7
cbz x6,Lr16_s48_h1
Lr16_s48_h0:
r16_h128_s48
subs x6,x6,#1
b.ne Lr16_s48_h0
Lr16_s48_h1:
and x6,x1,#127
cbz x6,Lr16_s48_s0c
Lr16_s48_h2:
ldr x7,[x5],#16
lsr x7,x7,#48
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_s48_h2
Lr16_s48_s0c:
lsr x6,x1,#7
cbz x6,Lr16_s48_s1
Lr16_s48_s0:
r16_s128_s48
subs x6,x6,#1
b.ne Lr16_s48_s0
Lr16_s48_s1:
and x6,x1,#127
cbz x6,Lr16_ret
Lr16_s48_s2:
ldp x8,x9,[x0],#16
lsr x7,x8,#48
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_s48_s2
ret
Lr16_gen:
lsr x6,x1,#7
cbz x6,Lr16_gen_h1
Lr16_gen_h0:
r16_h128_gen
subs x6,x6,#1
b.ne Lr16_gen_h0
Lr16_gen_h1:
and x6,x1,#127
cbz x6,Lr16_gen_s0c
Lr16_gen_h2:
ldr x7,[x5],#16
lsr x7,x7,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_gen_h2
Lr16_gen_s0c:
lsr x6,x1,#7
cbz x6,Lr16_gen_s1
Lr16_gen_s0:
r16_s128_gen
subs x6,x6,#1
b.ne Lr16_gen_s0
Lr16_gen_s1:
and x6,x1,#127
cbz x6,Lr16_ret
Lr16_gen_s2:
ldp x8,x9,[x0],#16
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
subs x6,x6,#1
b.ne Lr16_gen_s2
Lr16_ret:
ret
.macro ch_one id, r0, r1, r2
extr x28,\r1,\r0,#31
ubfx x29,\r2,#0,#28
extr x29,x29,\r1,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
str x23,[x2,x11,lsl #3]
stp x16,x27,[x23],#16
cbz x16,Lch_d_\id
Lch_w0_\id:
ldp x29,x22,[x16]
cmp x22,x27
b.eq Lch_ha_\id
cbz x29,Lch_d_\id
Lch_w1_\id:
ldp x16,x22,[x29]
cmp x22,x27
b.eq Lch_hb_\id
cbnz x16,Lch_w0_\id
Lch_d_\id:
.endm
.macro ch_hit id
Lch_ha_\id:
sub x28,x16,x25
lsr x28,x28,#4
sub x19,x23,x3
lsr x19,x19,#4
add x16,x5,x20,lsl #4
stp x28,x19,[x16]
add x20,x20,#1
cbnz x29,Lch_w1_\id
b Lch_d_\id
Lch_hb_\id:
sub x28,x29,x25
lsr x28,x28,#4
sub x19,x23,x3
lsr x19,x19,#4
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
cbnz x16,Lch_w0_\id
b Lch_d_\id
.endm
.macro ch_pair p
ld64b x8,[x0]
add x0,x0,#64
ch_one \p\()a, x8, x9, x10
ch_one \p\()b, x12, x13, x14
.endm
.p2align 4
.globl _chain_hash_probe_insert_v108_tracka_asm
_chain_hash_probe_insert_v108_tracka_asm:
cbz x1,Lch_ret
sub sp,sp,#128
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x4,x6,[sp,#96]
and x16,x1,#127
str x16,[sp,#112]
lsr x21,x1,#7
ldr x19,[x4]
ldr x20,[x6]
ldr x24,[x7,#0]
ldp x1,x4,[x7,#8]
ldp x6,x7,[x7,#24]
sub x25,x3,#16
add x23,x25,x19,lsl #4
cbz x21,Lch_tail_chk
Lch_u128:
ch_pair 0
ch_pair 1
ch_pair 2
ch_pair 3
ch_pair 4
ch_pair 5
ch_pair 6
ch_pair 7
ch_pair 8
ch_pair 9
ch_pair 10
ch_pair 11
ch_pair 12
ch_pair 13
ch_pair 14
ch_pair 15
ch_pair 16
ch_pair 17
ch_pair 18
ch_pair 19
ch_pair 20
ch_pair 21
ch_pair 22
ch_pair 23
ch_pair 24
ch_pair 25
ch_pair 26
ch_pair 27
ch_pair 28
ch_pair 29
ch_pair 30
ch_pair 31
ch_pair 32
ch_pair 33
ch_pair 34
ch_pair 35
ch_pair 36
ch_pair 37
ch_pair 38
ch_pair 39
ch_pair 40
ch_pair 41
ch_pair 42
ch_pair 43
ch_pair 44
ch_pair 45
ch_pair 46
ch_pair 47
ch_pair 48
ch_pair 49
ch_pair 50
ch_pair 51
ch_pair 52
ch_pair 53
ch_pair 54
ch_pair 55
ch_pair 56
ch_pair 57
ch_pair 58
ch_pair 59
ch_pair 60
ch_pair 61
ch_pair 62
ch_pair 63
subs x21,x21,#1
b.ne Lch_u128
Lch_tail_chk:
ldr x21,[sp,#112]
cbz x21,Lch_exit
Lch_t1:
ldp x8,x9,[x0],#32
ldr x10,[x0,#-16]
ch_one tl, x8, x9, x10
subs x21,x21,#1
b.ne Lch_t1
Lch_exit:
sub x19,x23,x25
lsr x19,x19,#4
ldp x4,x6,[sp,#96]
str x19,[x4]
str x20,[x6]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#128
Lch_ret:
ret
ch_hit 0a
ch_hit 1a
ch_hit 2a
ch_hit 3a
ch_hit 4a
ch_hit 5a
ch_hit 6a
ch_hit 7a
ch_hit 8a
ch_hit 9a
ch_hit 10a
ch_hit 11a
ch_hit 12a
ch_hit 13a
ch_hit 14a
ch_hit 15a
ch_hit 16a
ch_hit 17a
ch_hit 18a
ch_hit 19a
ch_hit 20a
ch_hit 21a
ch_hit 22a
ch_hit 23a
ch_hit 24a
ch_hit 25a
ch_hit 26a
ch_hit 27a
ch_hit 28a
ch_hit 29a
ch_hit 30a
ch_hit 31a
ch_hit 32a
ch_hit 33a
ch_hit 34a
ch_hit 35a
ch_hit 36a
ch_hit 37a
ch_hit 38a
ch_hit 39a
ch_hit 40a
ch_hit 41a
ch_hit 42a
ch_hit 43a
ch_hit 44a
ch_hit 45a
ch_hit 46a
ch_hit 47a
ch_hit 48a
ch_hit 49a
ch_hit 50a
ch_hit 51a
ch_hit 52a
ch_hit 53a
ch_hit 54a
ch_hit 55a
ch_hit 56a
ch_hit 57a
ch_hit 58a
ch_hit 59a
ch_hit 60a
ch_hit 61a
ch_hit 62a
ch_hit 63a
ch_hit 0b
ch_hit 1b
ch_hit 2b
ch_hit 3b
ch_hit 4b
ch_hit 5b
ch_hit 6b
ch_hit 7b
ch_hit 8b
ch_hit 9b
ch_hit 10b
ch_hit 11b
ch_hit 12b
ch_hit 13b
ch_hit 14b
ch_hit 15b
ch_hit 16b
ch_hit 17b
ch_hit 18b
ch_hit 19b
ch_hit 20b
ch_hit 21b
ch_hit 22b
ch_hit 23b
ch_hit 24b
ch_hit 25b
ch_hit 26b
ch_hit 27b
ch_hit 28b
ch_hit 29b
ch_hit 30b
ch_hit 31b
ch_hit 32b
ch_hit 33b
ch_hit 34b
ch_hit 35b
ch_hit 36b
ch_hit 37b
ch_hit 38b
ch_hit 39b
ch_hit 40b
ch_hit 41b
ch_hit 42b
ch_hit 43b
ch_hit 44b
ch_hit 45b
ch_hit 46b
ch_hit 47b
ch_hit 48b
ch_hit 49b
ch_hit 50b
ch_hit 51b
ch_hit 52b
ch_hit 53b
ch_hit 54b
ch_hit 55b
ch_hit 56b
ch_hit 57b
ch_hit 58b
ch_hit 59b
ch_hit 60b
ch_hit 61b
ch_hit 62b
ch_hit 63b
ch_hit tl
.globl _chain_hash_tag165_cmp_v65_asm
_chain_hash_tag165_cmp_v65_asm:
ldp x4,x5,[x0]
ldp x6,x7,[x1]
eor x8,x4,x6
eor x9,x5,x7
orr x8,x8,x9
cbnz x8,Ltag_0
ldp x4,x5,[x0,#16]
ldp x6,x7,[x1,#16]
ubfx x8,x4,#0,#36
ubfx x9,x6,#0,#36
cmp x8,x9
b.ne Ltag_0
extr x10,x5,x4,#36
lsr x11,x5,#36
extr x12,x7,x6,#36
lsr x13,x7,#36
stp x10,x11,[x2]
stp x12,x13,[x2,#16]
mov x0,#1
ret
Ltag_0:
mov x0,#0
ret
.macro z64_u8
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
.endm
.macro z64_u32
z64_u8
z64_u8
z64_u8
z64_u8
.endm
.macro z64_u128
z64_u32
z64_u32
z64_u32
z64_u32
.endm
.macro z64_u256
z64_u128
z64_u128
.endm
.p2align 4
.globl _v108_ch_zero64_ls64_asm
_v108_ch_zero64_ls64_asm:
cbz x1,Lz64_3
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x7,#0
mov x8,#0
mov x9,#0
and x16,x1,#255
lsr x1,x1,#8
cbz x1,Lz64_1
Lz64_0:
z64_u256
subs x1,x1,#1
b.ne Lz64_0
Lz64_1:
cbz x16,Lz64_3
Lz64_2:
st64b x2,[x0]
add x0,x0,#64
subs x16,x16,#1
b.ne Lz64_2
Lz64_3:
ret
.globl _v69_ckpt_768b_copy_ls64_asm
_v69_ckpt_768b_copy_ls64_asm:
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
ret
.globl _v69_comb_loc_load1152_unpack768_ls64_asm
_v69_comb_loc_load1152_unpack768_ls64_asm:
lsl x16,x2,#10
add x16,x16,x2,lsl #7
add x1,x1,x16
mov x14,#0
mov x15,#0
ldp x8,x9,[x1]
ldp x10,x11,[x1,#16]
ldp x12,x13,[x1,#32]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#48]
ldp x10,x11,[x1,#64]
ldp x12,x13,[x1,#80]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#96]
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#144]
ldp x10,x11,[x1,#160]
ldp x12,x13,[x1,#176]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#192]
ldp x10,x11,[x1,#208]
ldp x12,x13,[x1,#224]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#240]
ldp x10,x11,[x1,#256]
ldp x12,x13,[x1,#272]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#288]
ldp x10,x11,[x1,#304]
ldp x12,x13,[x1,#320]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#336]
ldp x10,x11,[x1,#352]
ldp x12,x13,[x1,#368]
st64b x8,[x0]
add x0,x0,#64
add x1,x1,#384
ldp x8,x9,[x1]
ldp x10,x11,[x1,#16]
ldp x12,x13,[x1,#32]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#48]
ldp x10,x11,[x1,#64]
ldp x12,x13,[x1,#80]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#96]
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#144]
ldp x10,x11,[x1,#160]
ldp x12,x13,[x1,#176]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#192]
ldp x10,x11,[x1,#208]
ldp x12,x13,[x1,#224]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#240]
ldp x10,x11,[x1,#256]
ldp x12,x13,[x1,#272]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#288]
ldp x10,x11,[x1,#304]
ldp x12,x13,[x1,#320]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#336]
ldp x10,x11,[x1,#352]
ldp x12,x13,[x1,#368]
st64b x8,[x0]
add x0,x0,#64
add x1,x1,#384
ldp x8,x9,[x1]
ldp x10,x11,[x1,#16]
ldp x12,x13,[x1,#32]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#48]
ldp x10,x11,[x1,#64]
ldp x12,x13,[x1,#80]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#96]
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#144]
ldp x10,x11,[x1,#160]
ldp x12,x13,[x1,#176]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#192]
ldp x10,x11,[x1,#208]
ldp x12,x13,[x1,#224]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#240]
ldp x10,x11,[x1,#256]
ldp x12,x13,[x1,#272]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#288]
ldp x10,x11,[x1,#304]
ldp x12,x13,[x1,#320]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#336]
ldp x10,x11,[x1,#352]
ldp x12,x13,[x1,#368]
st64b x8,[x0]
ret
.globl _hash_p64_k18_asm
_hash_p64_k18_asm:
mov x2,#59
mul x7,x0,x0
umulh x16,x0,x0
mul x17,x16,x2
umulh x6,x16,x2
adds x7,x7,x17
adc x6,x6,xzr
mul x6,x6,x2
adds x3,x7,x6
csel x17,x2,xzr,hs
add x3,x3,x17
mul x7,x3,x0
umulh x16,x3,x0
mul x17,x16,x2
umulh x6,x16,x2
adds x7,x7,x17
adc x6,x6,xzr
mul x6,x6,x2
adds x4,x7,x6
csel x17,x2,xzr,hs
add x4,x4,x17
mul x7,x3,x3
umulh x16,x3,x3
mul x17,x16,x2
umulh x6,x16,x2
adds x7,x7,x17
adc x6,x6,xzr
mul x6,x6,x2
adds x5,x7,x6
csel x17,x2,xzr,hs
add x5,x5,x17
ld64b x8,[x1]
mul x7,x8,x0
umulh x16,x8,x0
adds x7,x7,x9
adc x16,x16,xzr
mul x17,x16,x2
umulh x8,x16,x2
adds x7,x7,x17
adc x8,x8,xzr
mul x8,x8,x2
adds x6,x7,x8
csel x17,x2,xzr,hs
add x6,x6,x17
mul x7,x6,x5
umulh x16,x6,x5
mul x8,x10,x4
umulh x9,x10,x4
adds x7,x7,x8
adcs x16,x16,x9
adc x17,xzr,xzr
mul x8,x11,x3
umulh x9,x11,x3
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
mul x8,x12,x0
umulh x9,x12,x0
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
adds x7,x7,x13
adcs x16,x16,xzr
adc x17,x17,xzr
mul x8,x16,x2
umulh x9,x16,x2
adds x7,x7,x8
adc x9,x9,xzr
madd x9,x17,x2,x9
mul x9,x9,x2
adds x6,x7,x9
csel x8,x2,xzr,hs
add x6,x6,x8
mul x7,x6,x5
umulh x16,x6,x5
mul x8,x14,x4
umulh x9,x14,x4
adds x7,x7,x8
adcs x16,x16,x9
adc x17,xzr,xzr
mul x8,x15,x3
umulh x9,x15,x3
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
add x1,x1,#64
ld64b x8,[x1]
mul x6,x8,x0
umulh x8,x8,x0
adds x7,x7,x6
adcs x16,x16,x8
adc x17,x17,xzr
adds x7,x7,x9
adcs x16,x16,xzr
adc x17,x17,xzr
mul x8,x16,x2
umulh x9,x16,x2
adds x7,x7,x8
adc x9,x9,xzr
madd x9,x17,x2,x9
mul x9,x9,x2
adds x6,x7,x9
csel x8,x2,xzr,hs
add x6,x6,x8
mul x7,x6,x5
umulh x16,x6,x5
mul x8,x10,x4
umulh x9,x10,x4
adds x7,x7,x8
adcs x16,x16,x9
adc x17,xzr,xzr
mul x8,x11,x3
umulh x9,x11,x3
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
mul x8,x12,x0
umulh x9,x12,x0
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
adds x7,x7,x13
adcs x16,x16,xzr
adc x17,x17,xzr
mul x8,x16,x2
umulh x9,x16,x2
adds x7,x7,x8
adc x9,x9,xzr
madd x9,x17,x2,x9
mul x9,x9,x2
adds x6,x7,x9
csel x8,x2,xzr,hs
add x6,x6,x8
ldp x10,x11,[x1,#64]
mul x7,x6,x5
umulh x16,x6,x5
mul x8,x14,x4
umulh x9,x14,x4
adds x7,x7,x8
adcs x16,x16,x9
adc x17,xzr,xzr
mul x8,x15,x3
umulh x9,x15,x3
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
mul x8,x10,x0
umulh x9,x10,x0
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
adds x7,x7,x11
adcs x16,x16,xzr
adc x17,x17,xzr
mul x8,x16,x2
umulh x9,x16,x2
adds x7,x7,x8
adc x9,x9,xzr
madd x9,x17,x2,x9
mul x9,x9,x2
adds x6,x7,x9
csel x8,x2,xzr,hs
add x6,x6,x8
adds x7,x6,x2
csel x0,x7,x6,hs
ret
.macro tcmq_row
st64b x0,[x24]
stp x19,x20,[x24,#64]
add x24,x24,#128
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x19,x19,x21
add x20,x20,x22
ldp x16,x17,[x26,#0]
subs x27,x0,x16
csel x0,x27,x0,hs
subs x27,x1,x17
csel x1,x27,x1,hs
ldp x16,x17,[x26,#16]
subs x27,x2,x16
csel x2,x27,x2,hs
subs x27,x3,x17
csel x3,x27,x3,hs
ldp x16,x17,[x26,#32]
subs x27,x4,x16
csel x4,x27,x4,hs
subs x27,x5,x17
csel x5,x27,x5,hs
subs x27,x6,x23
csel x6,x27,x6,hs
subs x27,x7,x28
csel x7,x27,x7,hs
subs x27,x19,x29
csel x19,x27,x19,hs
subs x27,x20,x30
csel x20,x27,x20,hs
.endm
.macro tcmq_u4
tcmq_row
tcmq_row
tcmq_row
tcmq_row
.endm
.macro tcmq_u16
tcmq_u4
tcmq_u4
tcmq_u4
tcmq_u4
.endm
.macro tcmq_u64
tcmq_u16
tcmq_u16
tcmq_u16
tcmq_u16
.endm
.p2align 4
.globl _tbld_cmq10_128r_fill_v108_ls64_asm
_tbld_cmq10_128r_fill_v108_ls64_asm:
cbz x1,Ltcmq_3
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
and x16,x1,#63
stp x2,x16,[sp,#96]
mov x24,x0
lsr x25,x1,#6
mov x26,x4
mov x17,x2
mov x16,x3
ldp x19,x20,[x17,#64]
ldp x21,x22,[x16,#64]
ldp x23,x28,[x26,#48]
ldp x29,x30,[x26,#64]
ld64b x0,[x17]
ld64b x8,[x16]
cbz x25,Ltcmq_1
Ltcmq_0:
tcmq_u64
subs x25,x25,#1
b.ne Ltcmq_0
Ltcmq_1:
ldr x25,[sp,#104]
cbz x25,Ltcmq_2
Ltcmq_t:
tcmq_row
subs x25,x25,#1
b.ne Ltcmq_t
Ltcmq_2:
ldr x17,[sp,#96]
st64b x0,[x17]
stp x19,x20,[x17,#64]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
Ltcmq_3:
ret
.macro mp6_add_row id
st64b x0,[x25]
add x25,x25,#64
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
cmp x5,x24
b.lo Lmp_aok_\id
b.eq Lmp_aeq_\id
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbc x5,x5,x24
Lmp_aok_\id:
.endm
.macro mp6_aeq id
Lmp_aeq_\id:
subs x14,x0,x19
sbcs x15,x1,x20
sbcs x16,x2,x21
sbcs x17,x3,x22
sbcs x29,x4,x23
sbcs x30,x5,x24
b.lo Lmp_aok_\id
mov x0,x14
mov x1,x15
mov x2,x16
mov x3,x17
mov x4,x29
mov x5,x30
b Lmp_aok_\id
.endm
.macro mp6_sub_row id
st64b x0,[x25]
add x25,x25,#64
subs x0,x0,x8
sbcs x1,x1,x9
sbcs x2,x2,x10
sbcs x3,x3,x11
sbcs x4,x4,x12
sbcs x5,x5,x13
b.hs Lmp_sok_\id
adds x0,x0,x19
adcs x1,x1,x20
adcs x2,x2,x21
adcs x3,x3,x22
adcs x4,x4,x23
adc x5,x5,x24
Lmp_sok_\id:
.endm
.macro mp6_sub_row_b id
subs x0,x0,x8
sbcs x1,x1,x9
sbcs x2,x2,x10
sbcs x3,x3,x11
sbcs x4,x4,x12
sbcs x5,x5,x13
b.hs Lmp_bsok_\id
adds x0,x0,x19
adcs x1,x1,x20
adcs x2,x2,x21
adcs x3,x3,x22
adcs x4,x4,x23
adc x5,x5,x24
Lmp_bsok_\id:
st64b x0,[x25]
sub x25,x25,#64
.endm
.p2align 4
.macro mp6_nb_sub
st64b x0,[x25]
add x25,x25,x26
subs x0,x0,x8
sbcs x1,x1,x9
sbcs x2,x2,x10
sbcs x3,x3,x11
sbcs x4,x4,x12
sbcs x5,x5,x13
.endm
.macro mp6_nb_u16
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
mp6_nb_sub
.endm
.macro mp6_nb_u64
mp6_nb_u16
mp6_nb_u16
mp6_nb_u16
mp6_nb_u16
.endm
.macro mp6_nb_u128
mp6_nb_u64
mp6_nb_u64
.endm
.macro mp6_dir_add_step
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
subs x14,x0,x19
sbcs x15,x1,x20
sbcs x16,x2,x21
sbcs x17,x3,x22
sbcs x29,x4,x23
sbcs x30,x5,x24
csel x0,x14,x0,hs
csel x1,x15,x1,hs
csel x2,x16,x2,hs
csel x3,x17,x3,hs
csel x4,x29,x4,hs
csel x5,x30,x5,hs
.endm
.macro mp6_dir_sub_step id
subs x0,x0,x8
sbcs x1,x1,x9
sbcs x2,x2,x10
sbcs x3,x3,x11
sbcs x4,x4,x12
sbcs x5,x5,x13
b.hs Ldir_ss_\id
adds x0,x0,x19
adcs x1,x1,x20
adcs x2,x2,x21
adcs x3,x3,x22
adcs x4,x4,x23
adc x5,x5,x24
Ldir_ss_\id:
.endm
.globl _tbld_modp6_fill_v108_ls64_asm
_tbld_modp6_fill_v108_ls64_asm:
cbz x1,Ltmp6_done
sub sp,sp,#160
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x25,x0
mov x27,x2
mov x29,x3
and x28,x1,#127
lsr x26,x1,#7
ldp x19,x20,[x4,#0]
ldp x21,x22,[x4,#16]
ldp x23,x24,[x4,#32]
ld64b x0,[x27]
mov x6,xzr
mov x7,xzr
ld64b x8,[x29]
lsr x14,x26,#9
cbnz x14,Ltmp6_dir_en
cmp x13,x24,lsr #1
b.hi Ltmp6_sub_en
cbz x26,Ltmp6_atchk
stp x8,x9,[sp,#96]
stp x10,x11,[sp,#112]
stp x12,x13,[sp,#128]
stp x25,x28,[sp,#144]
extr x14,x13,x12,#61
movz x15,#0xe458
movk x15,#0x3cc9,lsl #16
movk x15,#0x5d2f,lsl #32
movk x15,#0x9d83,lsl #48
umulh x25,x14,x15
lsr x25,x25,#56
extr x13,x13,x12,#57
extr x12,x12,x11,#57
extr x11,x11,x10,#57
extr x10,x10,x9,#57
extr x9,x9,x8,#57
lsl x8,x8,#7
mul x14,x25,x19
umulh x28,x25,x19
mul x15,x25,x20
adds x15,x15,x28
umulh x28,x25,x20
mul x16,x25,x21
adcs x16,x16,x28
umulh x28,x25,x21
mul x17,x25,x22
adcs x17,x17,x28
umulh x28,x25,x22
mul x29,x25,x23
adcs x29,x29,x28
umulh x28,x25,x23
mul x30,x25,x24
adc x30,x30,x28
subs x8,x8,x14
sbcs x9,x9,x15
sbcs x10,x10,x16
sbcs x11,x11,x17
sbcs x12,x12,x29
sbc x13,x13,x30
Ltmp6_sh7_fix:
cmp x13,x24
b.lo Ltmp6_sh7_ok
b.hi Ltmp6_sh7_sub
subs x14,x8,x19
sbcs x15,x9,x20
sbcs x16,x10,x21
sbcs x17,x11,x22
sbcs x29,x12,x23
sbcs x30,x13,x24
b.lo Ltmp6_sh7_ok
mov x8,x14
mov x9,x15
mov x10,x16
mov x11,x17
mov x12,x29
mov x13,x30
b Ltmp6_sh7_fix
Ltmp6_sh7_sub:
subs x8,x8,x19
sbcs x9,x9,x20
sbcs x10,x10,x21
sbcs x11,x11,x22
sbcs x12,x12,x23
sbc x13,x13,x24
b Ltmp6_sh7_fix
Ltmp6_sh7_ok:
mov x28,x26
Ltmp6_daa:
tbz x28,#0,Ltmp6_daa_dbl
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
cmp x5,x24
b.lo Ltmp6_daa_dbl
b.hi Ltmp6_daa_asub
subs x14,x0,x19
sbcs x15,x1,x20
sbcs x16,x2,x21
sbcs x17,x3,x22
sbcs x29,x4,x23
sbcs x30,x5,x24
b.lo Ltmp6_daa_dbl
mov x0,x14
mov x1,x15
mov x2,x16
mov x3,x17
mov x4,x29
mov x5,x30
b Ltmp6_daa_dbl
Ltmp6_daa_asub:
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbc x5,x5,x24
Ltmp6_daa_dbl:
lsr x28,x28,#1
cbz x28,Ltmp6_daa_done
adds x8,x8,x8
adcs x9,x9,x9
adcs x10,x10,x10
adcs x11,x11,x11
adcs x12,x12,x12
adc x13,x13,x13
cmp x13,x24
b.lo Ltmp6_daa
b.hi Ltmp6_daa_tsub
subs x14,x8,x19
sbcs x15,x9,x20
sbcs x16,x10,x21
sbcs x17,x11,x22
sbcs x29,x12,x23
sbcs x30,x13,x24
b.lo Ltmp6_daa
mov x8,x14
mov x9,x15
mov x10,x16
mov x11,x17
mov x12,x29
mov x13,x30
b Ltmp6_daa
Ltmp6_daa_tsub:
subs x8,x8,x19
sbcs x9,x9,x20
sbcs x10,x10,x21
sbcs x11,x11,x22
sbcs x12,x12,x23
sbc x13,x13,x24
b Ltmp6_daa
Ltmp6_daa_done:
st64b x0,[x27]
ldp x8,x9,[sp,#96]
ldp x10,x11,[sp,#112]
ldp x12,x13,[sp,#128]
ldp x25,x28,[sp,#144]
add x14,x25,x26,lsl #13
str x14,[sp,#144]
sub x25,x14,#64
Ltmp6_bu128:
mp6_sub_row_b b0
mp6_sub_row_b b1
mp6_sub_row_b b2
mp6_sub_row_b b3
mp6_sub_row_b b4
mp6_sub_row_b b5
mp6_sub_row_b b6
mp6_sub_row_b b7
mp6_sub_row_b b8
mp6_sub_row_b b9
mp6_sub_row_b b10
mp6_sub_row_b b11
mp6_sub_row_b b12
mp6_sub_row_b b13
mp6_sub_row_b b14
mp6_sub_row_b b15
mp6_sub_row_b b16
mp6_sub_row_b b17
mp6_sub_row_b b18
mp6_sub_row_b b19
mp6_sub_row_b b20
mp6_sub_row_b b21
mp6_sub_row_b b22
mp6_sub_row_b b23
mp6_sub_row_b b24
mp6_sub_row_b b25
mp6_sub_row_b b26
mp6_sub_row_b b27
mp6_sub_row_b b28
mp6_sub_row_b b29
mp6_sub_row_b b30
mp6_sub_row_b b31
mp6_sub_row_b b32
mp6_sub_row_b b33
mp6_sub_row_b b34
mp6_sub_row_b b35
mp6_sub_row_b b36
mp6_sub_row_b b37
mp6_sub_row_b b38
mp6_sub_row_b b39
mp6_sub_row_b b40
mp6_sub_row_b b41
mp6_sub_row_b b42
mp6_sub_row_b b43
mp6_sub_row_b b44
mp6_sub_row_b b45
mp6_sub_row_b b46
mp6_sub_row_b b47
mp6_sub_row_b b48
mp6_sub_row_b b49
mp6_sub_row_b b50
mp6_sub_row_b b51
mp6_sub_row_b b52
mp6_sub_row_b b53
mp6_sub_row_b b54
mp6_sub_row_b b55
mp6_sub_row_b b56
mp6_sub_row_b b57
mp6_sub_row_b b58
mp6_sub_row_b b59
mp6_sub_row_b b60
mp6_sub_row_b b61
mp6_sub_row_b b62
mp6_sub_row_b b63
mp6_sub_row_b b64
mp6_sub_row_b b65
mp6_sub_row_b b66
mp6_sub_row_b b67
mp6_sub_row_b b68
mp6_sub_row_b b69
mp6_sub_row_b b70
mp6_sub_row_b b71
mp6_sub_row_b b72
mp6_sub_row_b b73
mp6_sub_row_b b74
mp6_sub_row_b b75
mp6_sub_row_b b76
mp6_sub_row_b b77
mp6_sub_row_b b78
mp6_sub_row_b b79
mp6_sub_row_b b80
mp6_sub_row_b b81
mp6_sub_row_b b82
mp6_sub_row_b b83
mp6_sub_row_b b84
mp6_sub_row_b b85
mp6_sub_row_b b86
mp6_sub_row_b b87
mp6_sub_row_b b88
mp6_sub_row_b b89
mp6_sub_row_b b90
mp6_sub_row_b b91
mp6_sub_row_b b92
mp6_sub_row_b b93
mp6_sub_row_b b94
mp6_sub_row_b b95
mp6_sub_row_b b96
mp6_sub_row_b b97
mp6_sub_row_b b98
mp6_sub_row_b b99
mp6_sub_row_b b100
mp6_sub_row_b b101
mp6_sub_row_b b102
mp6_sub_row_b b103
mp6_sub_row_b b104
mp6_sub_row_b b105
mp6_sub_row_b b106
mp6_sub_row_b b107
mp6_sub_row_b b108
mp6_sub_row_b b109
mp6_sub_row_b b110
mp6_sub_row_b b111
mp6_sub_row_b b112
mp6_sub_row_b b113
mp6_sub_row_b b114
mp6_sub_row_b b115
mp6_sub_row_b b116
mp6_sub_row_b b117
mp6_sub_row_b b118
mp6_sub_row_b b119
mp6_sub_row_b b120
mp6_sub_row_b b121
mp6_sub_row_b b122
mp6_sub_row_b b123
mp6_sub_row_b b124
mp6_sub_row_b b125
mp6_sub_row_b b126
mp6_sub_row_b b127
subs x26,x26,#1
b.ne Ltmp6_bu128
cbz x28,Ltmp6_epilog
ld64b x0,[x27]
ldr x25,[sp,#144]
b Ltmp6_at
Ltmp6_atchk:
cbz x28,Ltmp6_exit
Ltmp6_at:
mp6_add_row at
subs x28,x28,#1
b.ne Ltmp6_at
b Ltmp6_exit
Ltmp6_sub_en:
subs x8,x19,x8
sbcs x9,x20,x9
sbcs x10,x21,x10
sbcs x11,x22,x11
sbcs x12,x23,x12
sbc x13,x24,x13
cbz x26,Ltmp6_tchk
Ltmp6_su128:
mp6_sub_row s0
mp6_sub_row s1
mp6_sub_row s2
mp6_sub_row s3
mp6_sub_row s4
mp6_sub_row s5
mp6_sub_row s6
mp6_sub_row s7
mp6_sub_row s8
mp6_sub_row s9
mp6_sub_row s10
mp6_sub_row s11
mp6_sub_row s12
mp6_sub_row s13
mp6_sub_row s14
mp6_sub_row s15
mp6_sub_row s16
mp6_sub_row s17
mp6_sub_row s18
mp6_sub_row s19
mp6_sub_row s20
mp6_sub_row s21
mp6_sub_row s22
mp6_sub_row s23
mp6_sub_row s24
mp6_sub_row s25
mp6_sub_row s26
mp6_sub_row s27
mp6_sub_row s28
mp6_sub_row s29
mp6_sub_row s30
mp6_sub_row s31
mp6_sub_row s32
mp6_sub_row s33
mp6_sub_row s34
mp6_sub_row s35
mp6_sub_row s36
mp6_sub_row s37
mp6_sub_row s38
mp6_sub_row s39
mp6_sub_row s40
mp6_sub_row s41
mp6_sub_row s42
mp6_sub_row s43
mp6_sub_row s44
mp6_sub_row s45
mp6_sub_row s46
mp6_sub_row s47
mp6_sub_row s48
mp6_sub_row s49
mp6_sub_row s50
mp6_sub_row s51
mp6_sub_row s52
mp6_sub_row s53
mp6_sub_row s54
mp6_sub_row s55
mp6_sub_row s56
mp6_sub_row s57
mp6_sub_row s58
mp6_sub_row s59
mp6_sub_row s60
mp6_sub_row s61
mp6_sub_row s62
mp6_sub_row s63
mp6_sub_row s64
mp6_sub_row s65
mp6_sub_row s66
mp6_sub_row s67
mp6_sub_row s68
mp6_sub_row s69
mp6_sub_row s70
mp6_sub_row s71
mp6_sub_row s72
mp6_sub_row s73
mp6_sub_row s74
mp6_sub_row s75
mp6_sub_row s76
mp6_sub_row s77
mp6_sub_row s78
mp6_sub_row s79
mp6_sub_row s80
mp6_sub_row s81
mp6_sub_row s82
mp6_sub_row s83
mp6_sub_row s84
mp6_sub_row s85
mp6_sub_row s86
mp6_sub_row s87
mp6_sub_row s88
mp6_sub_row s89
mp6_sub_row s90
mp6_sub_row s91
mp6_sub_row s92
mp6_sub_row s93
mp6_sub_row s94
mp6_sub_row s95
mp6_sub_row s96
mp6_sub_row s97
mp6_sub_row s98
mp6_sub_row s99
mp6_sub_row s100
mp6_sub_row s101
mp6_sub_row s102
mp6_sub_row s103
mp6_sub_row s104
mp6_sub_row s105
mp6_sub_row s106
mp6_sub_row s107
mp6_sub_row s108
mp6_sub_row s109
mp6_sub_row s110
mp6_sub_row s111
mp6_sub_row s112
mp6_sub_row s113
mp6_sub_row s114
mp6_sub_row s115
mp6_sub_row s116
mp6_sub_row s117
mp6_sub_row s118
mp6_sub_row s119
mp6_sub_row s120
mp6_sub_row s121
mp6_sub_row s122
mp6_sub_row s123
mp6_sub_row s124
mp6_sub_row s125
mp6_sub_row s126
mp6_sub_row s127
subs x26,x26,#1
b.ne Ltmp6_su128
Ltmp6_tchk:
cbz x28,Ltmp6_exit
Ltmp6_st:
mp6_sub_row st
subs x28,x28,#1
b.ne Ltmp6_st
Ltmp6_exit:
st64b x0,[x27]
Ltmp6_epilog:
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#160
Ltmp6_done:
ret
mp6_aeq at
Ltmp6_dir_en:
sub sp,sp,#224
stp x0,x1,[sp,#0]
stp x2,x3,[sp,#16]
stp x4,x5,[sp,#32]
stp x8,x9,[sp,#48]
stp x10,x11,[sp,#64]
stp x12,x13,[sp,#80]
orr x14,x28,x26,lsl #7
stp x25,x14,[sp,#96]
str x27,[sp,#112]
mov x0,x8
mov x1,x9
mov x2,x10
mov x3,x11
mov x4,x12
mov x5,x13
mov x26,#1
mov x27,#0
stp x0,x1,[sp,#120]
stp x2,x3,[sp,#136]
stp x4,x5,[sp,#152]
subs x14,x19,x0
sbcs x15,x20,x1
sbcs x16,x21,x2
sbcs x17,x22,x3
sbcs x29,x23,x4
sbcs x30,x24,x5
subs xzr,x14,x0
sbcs xzr,x15,x1
sbcs xzr,x16,x2
sbcs xzr,x17,x3
sbcs xzr,x29,x4
sbcs xzr,x30,x5
b.hs Ldir_s1_ok
mov x27,#1
stp x14,x15,[sp,#120]
stp x16,x17,[sp,#136]
stp x29,x30,[sp,#152]
Ldir_s1_ok:
str x26,[sp,#168]
str x27,[sp,#176]
mov x28,#2
Ldir_scan:
mp6_dir_add_step
ldp x14,x15,[sp,#120]
ldp x16,x17,[sp,#136]
ldp x29,x30,[sp,#152]
subs xzr,x0,x14
sbcs xzr,x1,x15
sbcs xzr,x2,x16
sbcs xzr,x3,x17
sbcs xzr,x4,x29
sbcs xzr,x5,x30
b.hs Ldir_chk_neg
stp x0,x1,[sp,#120]
stp x2,x3,[sp,#136]
stp x4,x5,[sp,#152]
str x28,[sp,#168]
str xzr,[sp,#176]
Ldir_chk_neg:
subs x6,x19,x0
sbcs x7,x20,x1
sbcs x14,x21,x2
sbcs x15,x22,x3
sbcs x16,x23,x4
sbcs x17,x24,x5
ldp x25,x26,[sp,#120]
subs xzr,x6,x25
sbcs xzr,x7,x26
ldp x25,x26,[sp,#136]
sbcs xzr,x14,x25
sbcs xzr,x15,x26
ldp x25,x26,[sp,#152]
sbcs xzr,x16,x25
sbcs xzr,x17,x26
b.hs Ldir_scan_nxt
stp x6,x7,[sp,#120]
stp x14,x15,[sp,#136]
stp x16,x17,[sp,#152]
str x28,[sp,#168]
mov x25,#1
str x25,[sp,#176]
Ldir_scan_nxt:
add x28,x28,#1
cmp x28,#1025
b.lo Ldir_scan
mov x6,xzr
mov x7,xzr
ldr x14,[sp,#160]
cbz x14,Ldir_invd_zero
add x14,x14,#1
mov x15,#1
mov x16,#0
mov x17,#64
Ldir_idiv:
lsl x15,x15,#1
lsl x16,x16,#1
cmp x15,x14
b.lo Ldir_idiv_no
sub x15,x15,x14
orr x16,x16,#1
Ldir_idiv_no:
subs x17,x17,#1
b.ne Ldir_idiv
b Ldir_invd_done
Ldir_invd_zero:
mov x16,#0
Ldir_invd_done:
str x16,[sp,#184]
ldr x14,[sp,#104]
sub x14,x14,#1
ldr x15,[sp,#168]
mov x16,#0
mov x17,#0
mov x25,#64
Ldir_ndiv:
lsr x26,x14,#63
lsl x14,x14,#1
orr x16,x26,x16,lsl #1
lsl x17,x17,#1
cmp x16,x15
b.lo Ldir_ndiv_no
sub x16,x16,x15
orr x17,x17,#1
Ldir_ndiv_no:
subs x25,x25,#1
b.ne Ldir_ndiv
stp x17,x16,[sp,#192]
ldp x0,x1,[sp,#0]
ldp x2,x3,[sp,#16]
ldp x4,x5,[sp,#32]
ldp x8,x9,[sp,#48]
ldp x10,x11,[sp,#64]
ldp x12,x13,[sp,#80]
ldr x26,[sp,#104]
Ldir_mul_lp:
tbz x26,#0,Ldir_mul_skip
mp6_dir_add_step
Ldir_mul_skip:
lsr x26,x26,#1
cbz x26,Ldir_mul_done
adds x8,x8,x8
adcs x9,x9,x9
adcs x10,x10,x10
adcs x11,x11,x11
adcs x12,x12,x12
adc x13,x13,x13
subs x14,x8,x19
sbcs x15,x9,x20
sbcs x16,x10,x21
sbcs x17,x11,x22
sbcs x29,x12,x23
sbcs x30,x13,x24
csel x8,x14,x8,hs
csel x9,x15,x9,hs
csel x10,x16,x10,hs
csel x11,x17,x11,hs
csel x12,x29,x12,hs
csel x13,x30,x13,hs
b Ldir_mul_lp
Ldir_mul_done:
ldr x27,[sp,#112]
st64b x0,[x27]
ldp x8,x9,[sp,#48]
ldp x10,x11,[sp,#64]
ldp x12,x13,[sp,#80]
ldr x25,[sp,#176]
cbnz x25,Ldir_fwd_init
mp6_dir_sub_step d0
stp x0,x1,[sp,#0]
stp x2,x3,[sp,#16]
stp x4,x5,[sp,#32]
ldr x25,[sp,#96]
ldr x14,[sp,#104]
sub x14,x14,#1
add x25,x25,x14,lsl #6
str x25,[sp,#96]
ldr x26,[sp,#168]
lsl x26,x26,#6
neg x26,x26
b Ldir_lanes_go
Ldir_fwd_init:
ldr x26,[sp,#168]
lsl x26,x26,#6
Ldir_lanes_go:
stp x26,xzr,[sp,#208]
ldp x8,x9,[sp,#120]
ldp x10,x11,[sp,#136]
ldp x12,x13,[sp,#152]
orr x14,x8,x9
orr x14,x14,x10
orr x14,x14,x11
orr x14,x14,x12
orr x14,x14,x13
cbnz x14,Ldir_lane_lp
mov x14,#-1
str x14,[sp,#184]
Ldir_lane_lp:
ldr x28,[sp,#192]
ldr x14,[sp,#200]
ldr x15,[sp,#216]
cmp x15,x14
b.hi Ldir_rem_ok
add x28,x28,#1
Ldir_rem_ok:
ldp x0,x1,[sp,#0]
ldp x2,x3,[sp,#16]
ldp x4,x5,[sp,#32]
ldr x25,[sp,#96]
ldr x26,[sp,#208]
Ldir_burst:
ldr x15,[sp,#184]
cmn x15,#1
b.eq Ldir_ms_all
extr x14,x13,x12,#54
extr x16,x12,x11,#54
extr x17,x11,x10,#54
extr x29,x10,x9,#54
extr x30,x9,x8,#54
lsl x27,x8,#10
subs xzr,x0,x27
sbcs xzr,x1,x30
sbcs xzr,x2,x29
sbcs xzr,x3,x17
sbcs xzr,x4,x16
sbcs xzr,x5,x14
b.lo Ldir_ms_sub1k
mov x14,#1024
b Ldir_ms_chk
Ldir_ms_sub1k:
cbz x15,Ldir_ms_d0
umulh x14,x5,x15
b Ldir_ms_chk
Ldir_ms_d0:
cbnz x5,Ldir_ms_x5
extr x14,x13,x12,#58
extr x16,x12,x11,#58
extr x17,x11,x10,#58
extr x29,x10,x9,#58
extr x30,x9,x8,#58
lsl x27,x8,#6
subs xzr,x0,x27
sbcs xzr,x1,x30
sbcs xzr,x2,x29
sbcs xzr,x3,x17
sbcs xzr,x4,x16
sbcs xzr,x5,x14
b.lo Ldir_wrap1
mov x14,#64
b Ldir_ms_chk
Ldir_ms_x5:
mov x14,x5
b Ldir_ms_chk
Ldir_ms_all:
mov x14,x28
Ldir_ms_chk:
cbz x14,Ldir_wrap1
cmp x14,x28
csel x14,x28,x14,hi
sub x28,x28,x14
lsr x15,x14,#7
and x14,x14,#127
cbz x15,Ldir_u64_chk
Ldir_u128:
mp6_nb_u128
subs x15,x15,#1
b.ne Ldir_u128
Ldir_u64_chk:
tbz x14,#6,Ldir_u16_chk
mp6_nb_u64
and x14,x14,#63
Ldir_u16_chk:
lsr x15,x14,#4
and x14,x14,#15
cbz x15,Ldir_u1_chk
Ldir_u16:
mp6_nb_u16
subs x15,x15,#1
b.ne Ldir_u16
Ldir_u1_chk:
cbz x14,Ldir_b_next
Ldir_u1:
mp6_nb_sub
subs x14,x14,#1
b.ne Ldir_u1
Ldir_b_next:
cbnz x28,Ldir_burst
b Ldir_lane_done
Ldir_wrap1:
st64b x0,[x25]
add x25,x25,x26
mp6_dir_sub_step d1
subs x28,x28,#1
b.ne Ldir_burst
Ldir_lane_done:
ldr x15,[sp,#216]
add x15,x15,#1
ldr x14,[sp,#168]
cmp x15,x14
b.hs Ldir_exit
str x15,[sp,#216]
ldr x25,[sp,#96]
ldp x0,x1,[sp,#0]
ldp x2,x3,[sp,#16]
ldp x4,x5,[sp,#32]
ldp x8,x9,[sp,#48]
ldp x10,x11,[sp,#64]
ldp x12,x13,[sp,#80]
ldr x16,[sp,#176]
cbnz x16,Ldir_adv_fwd
sub x25,x25,#64
mp6_dir_sub_step d2
b Ldir_adv_st
Ldir_adv_fwd:
add x25,x25,#64
mp6_dir_add_step
Ldir_adv_st:
str x25,[sp,#96]
stp x0,x1,[sp,#0]
stp x2,x3,[sp,#16]
stp x4,x5,[sp,#32]
ldp x8,x9,[sp,#120]
ldp x10,x11,[sp,#136]
ldp x12,x13,[sp,#152]
b Ldir_lane_lp
Ldir_exit:
add sp,sp,#224
b Ltmp6_epilog
.macro tt3_one rd
add x20,x20,x21
lsr x16,x20,#30
eor \rd,x20,x16
mul \rd,\rd,x22
lsr x16,\rd,#27
eor \rd,\rd,x16
mul \rd,\rd,x23
lsr x16,\rd,#31
eor \rd,\rd,x16
.endm
.macro tt3_8
tt3_one x0
tt3_one x1
tt3_one x2
tt3_one x3
tt3_one x4
tt3_one x5
tt3_one x6
tt3_one x7
st64b x0,[x19]
add x19,x19,#64
.endm
.macro tt3_32
tt3_8
tt3_8
tt3_8
tt3_8
.endm
.globl _tbld_tab3_fill_v108_ls64_asm
_tbld_tab3_fill_v108_ls64_asm:
cbz x1,Ltt3_4
sub sp,sp,#64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
mov x19,x0
ldr x20,[x2,#0]
mov x21,x3
mov x22,x4
mov x23,x5
mov x24,x2
lsr x25,x1,#5
and x26,x1,#31
cbz x25,Ltt3_1
Ltt3_0:
tt3_32
subs x25,x25,#1
b.ne Ltt3_0
Ltt3_1:
cbz x26,Ltt3_3
Ltt3_2:
tt3_one x8
str x8,[x19],#8
subs x26,x26,#1
b.ne Ltt3_2
Ltt3_3:
str x20,[x24,#0]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
add sp,sp,#64
Ltt3_4:
ret
.globl _fp381_sub6_modp_asm
_fp381_sub6_modp_asm:
ldp x4,x5,[x1]
ldp x6,x7,[x1,#16]
ldp x8,x9,[x1,#32]
ldp x10,x11,[x2]
ldp x12,x13,[x2,#16]
ldp x14,x15,[x2,#32]
subs x4,x4,x10
sbcs x5,x5,x11
sbcs x6,x6,x12
sbcs x7,x7,x13
sbcs x8,x8,x14
sbcs x9,x9,x15
b.hs Lsub6_0
ldp x10,x11,[x3]
ldp x12,x13,[x3,#16]
ldp x14,x15,[x3,#32]
adds x4,x4,x10
adcs x5,x5,x11
adcs x6,x6,x12
adcs x7,x7,x13
adcs x8,x8,x14
adc x9,x9,x15
Lsub6_0:
stp x4,x5,[x0]
stp x6,x7,[x0,#16]
stp x8,x9,[x0,#32]
ret
.globl _coalesce_req16_dedup_asm
_coalesce_req16_dedup_asm:
cbz x3,Lcoal_3
ldp x4,x5,[x0],#16
stp x4,xzr,[x1],#16
stp xzr,x5,[x2],#16
mov x6,#0
mov x7,#1
subs x3,x3,#1
b.eq Lcoal_2
Lcoal_0:
ldp x8,x9,[x0],#16
cmp x8,x4
b.eq Lcoal_1
mov x4,x8
mov x6,x7
add x7,x7,#1
stp x8,xzr,[x1],#16
Lcoal_1:
stp x6,x9,[x2],#16
subs x3,x3,#1
b.ne Lcoal_0
Lcoal_2:
mov x0,x7
ret
Lcoal_3:
mov x0,#0
ret
.macro coal_e id, rk, rv, rp
cmp \rk,\rp
b.eq Lc_\id
add x6,x6,#1
stp \rk,xzr,[x1],#16
Lc_\id:
stp x6,\rv,[x2],#16
.endm
.macro coal_8 p
ld64b x8,[x0]
add x0,x0,#64
coal_e \p\()a0, x8, x9, x26
coal_e \p\()a1, x10, x11, x8
coal_e \p\()a2, x12, x13, x10
coal_e \p\()a3, x14, x15, x12
ld64b x20,[x0]
add x0,x0,#64
coal_e \p\()b0, x20, x21, x14
coal_e \p\()b1, x22, x23, x20
coal_e \p\()b2, x24, x25, x22
coal_e \p\()b3, x26, x27, x24
.endm
.globl _coalesce_req16_dedup_v108_ls64_asm
_coalesce_req16_dedup_v108_ls64_asm:
cbz x3,Lcv_ret0
cmp x3,#4
b.lo _coalesce_req16_dedup_asm
sub sp,sp,#64
stp x20,x21,[sp,#0]
stp x22,x23,[sp,#16]
stp x24,x25,[sp,#32]
stp x26,x27,[sp,#48]
ld64b x20,[x0]
add x0,x0,#64
stp x20,xzr,[x1],#16
stp xzr,x21,[x2],#16
mov x6,#0
coal_e h1, x22, x23, x20
coal_e h2, x24, x25, x22
coal_e h3, x26, x27, x24
sub x3,x3,#4
lsr x7,x3,#6
cbz x7,Lcv_t8c
Lcv_u64:
coal_8 c0
coal_8 c1
coal_8 c2
coal_8 c3
coal_8 c4
coal_8 c5
coal_8 c6
coal_8 c7
subs x7,x7,#1
b.ne Lcv_u64
Lcv_t8c:
and x3,x3,#63
lsr x7,x3,#3
cbz x7,Lcv_t1c
Lcv_t8:
coal_8 t8
subs x7,x7,#1
b.ne Lcv_t8
Lcv_t1c:
and x3,x3,#7
cbz x3,Lcv_done
Lcv_t1:
ldp x8,x9,[x0],#16
cmp x8,x26
b.eq Lcv_t1s
mov x26,x8
add x6,x6,#1
stp x8,xzr,[x1],#16
Lcv_t1s:
stp x6,x9,[x2],#16
subs x3,x3,#1
b.ne Lcv_t1
Lcv_done:
add x0,x6,#1
ldp x20,x21,[sp,#0]
ldp x22,x23,[sp,#16]
ldp x24,x25,[sp,#32]
ldp x26,x27,[sp,#48]
add sp,sp,#64
ret
Lcv_ret0:
mov x0,#0
ret
.macro resp_copy1 ridx
and \ridx,\ridx,#4095
ldr x24,[x21,\ridx,lsl #3]
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
str x24,[x21,\ridx,lsl #3]
.endm
.macro resp_pair
ldp x23,x25,[x20],#16
resp_copy1 x23
resp_copy1 x25
.endm
.macro resp_u8
resp_pair
resp_pair
resp_pair
resp_pair
.endm
.macro resp_u32
resp_u8
resp_u8
resp_u8
resp_u8
.endm
.p2align 4
.globl _part_comb_resp1152_v108_ls64_asm
_part_comb_resp1152_v108_ls64_asm:
cbz x3,Lresp_1
sub sp,sp,#64
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
mov x19,x0
mov x20,x1
mov x21,x2
and x26,x3,#31
lsr x22,x3,#5
cbz x22,Lresp_tchk
Lresp_u32:
resp_u32
subs x22,x22,#1
b.ne Lresp_u32
Lresp_tchk:
cbz x26,Lresp_ex
Lresp_0:
ldr x23,[x20],#8
resp_copy1 x23
subs x26,x26,#1
b.ne Lresp_0
Lresp_ex:
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
add sp,sp,#64
Lresp_1:
ret
.globl _ntt60_tw_gen_fused_step_asm
_ntt60_tw_gen_fused_step_asm:
cbz x1,Ltw_1
sub sp,sp,#48
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
lsr x22,x5,#1
neg x23,x22
movz x24,#0x8000,lsl #48
Ltw_0:
sub x8,x21,x5
cmp x21,x22
csel x21,x8,x21,gt
add x8,x21,x5
cmp x21,x23
csel x21,x8,x21,lt
add x9,x21,x5
cmp x21,#0
csel x9,x9,x21,lt
mul x10,x9,x6
mul x11,x9,x7
umulh x12,x9,x7
adds x11,x11,x24
adc x12,x12,x10
mul x13,x12,x5
neg x13,x13
add x8,x12,#1
cmp x13,x22
csel x12,x8,x12,gt
sub x8,x12,#1
cmp x13,x23
csel x12,x8,x12,lt
stp x21,x12,[x19],#16
smulh x16,x21,x4
mul x17,x21,x3
msub x21,x16,x5,x17
subs x20,x20,#1
b.ne Ltw_0
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
Ltw_1:
ret
.globl _fp381_mul_mont_v65_asm
_fp381_mul_mont_v65_asm:
sub sp,sp,#112
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x0,x4,[sp,#96]
mov x29,x1
mov x30,x3
ldp x19,x20,[x2]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
mov x0,#0
mov x1,#0
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x28,#6
Lmm_0:
ldr x25,[x29],#8
mul x7,x25,x19
mul x8,x25,x20
mul x9,x25,x21
mul x10,x25,x22
mul x11,x25,x23
mul x12,x25,x24
adds x0,x0,x7
adcs x1,x1,x8
adcs x2,x2,x9
adcs x3,x3,x10
adcs x4,x4,x11
adcs x5,x5,x12
adc x6,x6,xzr
umulh x7,x25,x19
umulh x8,x25,x20
umulh x9,x25,x21
umulh x10,x25,x22
umulh x11,x25,x23
umulh x12,x25,x24
adds x1,x1,x7
adcs x2,x2,x8
adcs x3,x3,x9
adcs x4,x4,x10
adcs x5,x5,x11
adc x6,x6,x12
ldr x26,[sp,#104]
mul x25,x0,x26
ldp x13,x14,[x30]
ldp x15,x16,[x30,#16]
ldp x17,x27,[x30,#32]
mul x7,x25,x13
mul x8,x25,x14
mul x9,x25,x15
mul x10,x25,x16
mul x11,x25,x17
mul x12,x25,x27
adds x7,x0,x7
adcs x0,x1,x8
adcs x1,x2,x9
adcs x2,x3,x10
adcs x3,x4,x11
adcs x4,x5,x12
adc x5,x6,xzr
umulh x7,x25,x13
umulh x8,x25,x14
umulh x9,x25,x15
umulh x10,x25,x16
umulh x11,x25,x17
umulh x12,x25,x27
adds x0,x0,x7
adcs x1,x1,x8
adcs x2,x2,x9
adcs x3,x3,x10
adcs x4,x4,x11
adcs x5,x5,x12
adc x6,xzr,xzr
subs x28,x28,#1
b.ne Lmm_0
subs x7,x0,x13
sbcs x8,x1,x14
sbcs x9,x2,x15
sbcs x10,x3,x16
sbcs x11,x4,x17
sbcs x12,x5,x27
csel x0,x7,x0,hs
csel x1,x8,x1,hs
csel x2,x9,x2,hs
csel x3,x10,x3,hs
csel x4,x11,x4,hs
csel x5,x12,x5,hs
ldr x16,[sp,#96]
stp x0,x1,[x16]
stp x2,x3,[x16,#16]
stp x4,x5,[x16,#32]
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
ret
.globl _v65_leaf_exp_recode_asm
_v65_leaf_exp_recode_asm:
ldp x2,x3,[x1]
ldp x4,x5,[x1,#16]
ubfx x6,x2,#0,#39
lsr x7,x6,#38
movz x8,#0x80,lsl #32
sub x9,x8,x6
cmp x7,#0
csel x10,x9,x6,ne
stp x10,xzr,[x0]
str x7,[x0,#16]
extr x2,x3,x2,#39
extr x3,x4,x3,#39
extr x4,x5,x4,#39
lsr x5,x5,#39
adds x2,x2,x7
adcs x3,x3,xzr
adcs x4,x4,xzr
adc x5,x5,xzr
and x6,x3,#0xff
lsr x7,x6,#7
subs x8,xzr,x2
mov x11,#256
sbc x9,x11,x6
cmp x7,#0
csel x10,x8,x2,ne
csel x11,x9,x6,ne
stp x10,x11,[x0,#24]
str x7,[x0,#40]
extr x2,x4,x3,#8
extr x3,x5,x4,#8
lsr x4,x5,#8
adds x2,x2,x7
adcs x3,x3,xzr
adc x4,x4,xzr
and x6,x3,#0xff
lsr x7,x6,#7
subs x8,xzr,x2
mov x11,#256
sbc x9,x11,x6
cmp x7,#0
csel x10,x8,x2,ne
csel x11,x9,x6,ne
stp x10,x11,[x0,#48]
str x7,[x0,#64]
extr x2,x4,x3,#8
lsr x3,x4,#8
adds x2,x2,x7
adc x3,x3,xzr
stp x2,x3,[x0,#72]
str xzr,[x0,#88]
ret
.globl _v65_hop_barrier_asm
_v65_hop_barrier_asm:
ldr x3,[x0]
add x3,x3,#1
cmp x3,x2
b.ne Lhbar_0
str xzr,[x0]
ldr x4,[x1]
add x4,x4,#1
str x4,[x1]
mov x0,#1
ret
Lhbar_0:
str x3,[x0]
mov x0,#0
ret
.globl _fp381_fp12_conj_lazy_v109_ls64_asm
_fp381_fp12_conj_lazy_v109_ls64_asm:
Lclz_body:
sub sp,sp,#48
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
ld64b x8,[x1]
ldp x19,x20,[x1,#64]
ldp x21,x22,[x1,#80]
ldp x23,x24,[x1,#96]
add x16,x0,#128
ld64b x0,[x16]
cmp x5,x13
b.hs Lclz_2p_0
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
Lclz_n1:
add x16,x16,#64
ld64b x0,[x16]
cmp x5,x13
b.hs Lclz_2p_1
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
Lclz_n2:
add x16,x16,#192
ld64b x0,[x16]
cmp x5,x13
b.hs Lclz_2p_2
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
Lclz_n3:
add x16,x16,#64
ld64b x0,[x16]
cmp x5,x13
b.hs Lclz_2p_3
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
Lclz_n4:
add x16,x16,#192
ld64b x0,[x16]
cmp x5,x13
b.hs Lclz_2p_4
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
Lclz_n5:
add x16,x16,#64
ld64b x0,[x16]
cmp x5,x13
b.hs Lclz_2p_5
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
ret
Lclz_2p_0:
subs x0,x19,x0
sbcs x1,x20,x1
sbcs x2,x21,x2
sbcs x3,x22,x3
sbcs x4,x23,x4
sbc x5,x24,x5
st64b x0,[x16]
b Lclz_n1
Lclz_2p_1:
subs x0,x19,x0
sbcs x1,x20,x1
sbcs x2,x21,x2
sbcs x3,x22,x3
sbcs x4,x23,x4
sbc x5,x24,x5
st64b x0,[x16]
b Lclz_n2
Lclz_2p_2:
subs x0,x19,x0
sbcs x1,x20,x1
sbcs x2,x21,x2
sbcs x3,x22,x3
sbcs x4,x23,x4
sbc x5,x24,x5
st64b x0,[x16]
b Lclz_n3
Lclz_2p_3:
subs x0,x19,x0
sbcs x1,x20,x1
sbcs x2,x21,x2
sbcs x3,x22,x3
sbcs x4,x23,x4
sbc x5,x24,x5
st64b x0,[x16]
b Lclz_n4
Lclz_2p_4:
subs x0,x19,x0
sbcs x1,x20,x1
sbcs x2,x21,x2
sbcs x3,x22,x3
sbcs x4,x23,x4
sbc x5,x24,x5
st64b x0,[x16]
b Lclz_n5
Lclz_2p_5:
subs x0,x19,x0
sbcs x1,x20,x1
sbcs x2,x21,x2
sbcs x3,x22,x3
sbcs x4,x23,x4
sbc x5,x24,x5
st64b x0,[x16]
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
ret
.globl _fp381_root4_conj1_plan_v109_asm
_fp381_root4_conj1_plan_v109_asm:
mov x8,x0
ldr x9,[x5,#16]
ldr x10,[x5,#40]
ldr x11,[x5,#64]
ldr x12,[x5,#88]
tbnz x9,#0,Lr4_1
tbnz x10,#0,Lr4_01
tbnz x11,#0,Lr4_001
tbnz x12,#0,Lr4_m8
Lr4_m0:
stp x1,x2,[x8]
stp x3,x4,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#0
stp xzr,x0,[x8,#48]
ret
Lr4_m8:
stp x4,x1,[x8]
stp x2,x3,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#1
stp x4,x0,[x8,#48]
ret
Lr4_001:
tbnz x12,#0,Lr4_m12
Lr4_m4:
stp x3,x1,[x8]
stp x2,x4,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#1
stp x3,x0,[x8,#48]
ret
Lr4_m12:
stp x3,x4,[x8]
stp x1,x2,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr4_01:
tbnz x11,#0,Lr4_011
tbnz x12,#0,Lr4_m10
Lr4_m2:
stp x2,x1,[x8]
stp x3,x4,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#1
stp x2,x0,[x8,#48]
ret
Lr4_m10:
stp x2,x4,[x8]
stp x1,x3,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr4_011:
tbnz x12,#0,Lr4_m14
Lr4_m6:
stp x2,x3,[x8]
stp x1,x4,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr4_m14:
stp x2,x3,[x8]
stp x6,x4,[x8,#16]
stp x7,x1,[x8,#32]
mov x0,#4
stp x7,x0,[x8,#48]
ret
Lr4_1:
tbnz x10,#0,Lr4_11
tbnz x11,#0,Lr4_101
tbnz x12,#0,Lr4_m9
Lr4_m1:
stp x1,x2,[x8]
stp x3,x4,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#1
stp x1,x0,[x8,#48]
ret
Lr4_m9:
stp x1,x4,[x8]
stp x2,x3,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr4_101:
tbnz x12,#0,Lr4_m13
Lr4_m5:
stp x1,x3,[x8]
stp x2,x4,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr4_m13:
stp x1,x3,[x8]
stp x6,x4,[x8,#16]
stp x7,x2,[x8,#32]
mov x0,#4
stp x7,x0,[x8,#48]
ret
Lr4_11:
tbnz x11,#0,Lr4_111
tbnz x12,#0,Lr4_m11
Lr4_m3:
stp x1,x2,[x8]
stp x3,x4,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr4_m11:
stp x1,x2,[x8]
stp x6,x4,[x8,#16]
stp x7,x3,[x8,#32]
mov x0,#4
stp x7,x0,[x8,#48]
ret
Lr4_111:
tbnz x12,#0,Lr4_m15
Lr4_m7:
stp x1,x2,[x8]
stp x6,x3,[x8,#16]
stp x7,x4,[x8,#32]
mov x0,#4
stp x7,x0,[x8,#48]
ret
Lr4_m15:
stp x1,x2,[x8]
stp x3,x4,[x8,#16]
stp x6,x7,[x8,#32]
mov x0,#8
stp xzr,x0,[x8,#48]
ret
.globl _fp381_root4_conj1_dispatch_v109_asm
_fp381_root4_conj1_dispatch_v109_asm:
ldp x6,x7,[x1,#48]
cmp x3,#3
b.eq Lr4d_s3
add x8,x1,x3,lsl #4
ldp x9,x10,[x8]
stp x9,x10,[x0]
lsr x7,x7,x3
tbz x7,#0,Lr4d_ret
mov x0,x6
mov x1,x2
b Lclz_body
Lr4d_s3:
tbz x7,#3,Lr4d_ret
mov x0,x4
mov x1,x2
b Lclz_body
Lr4d_ret:
ret

.macro r2560_c128
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
.endm
.macro r2560_copy1 ridx
and \ridx,\ridx,#4095
ldr x24,[x21,\ridx,lsl #3]
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
r2560_c128
str x24,[x21,\ridx,lsl #3]
.endm
.macro r2560_u4
ldp x23,x25,[x20],#16
r2560_copy1 x23
r2560_copy1 x25
ldp x23,x25,[x20],#16
r2560_copy1 x23
r2560_copy1 x25
.endm
.p2align 4
.globl _part_comb_resp2560_v115_ls64_asm
_part_comb_resp2560_v115_ls64_asm:
cbz x3,Lr2560_1
sub sp,sp,#64
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
mov x19,x0
mov x20,x1
mov x21,x2
and x26,x3,#3
lsr x22,x3,#2
cbz x22,Lr2560_t
Lr2560_u4:
r2560_u4
subs x22,x22,#1
b.ne Lr2560_u4
Lr2560_t:
cbz x26,Lr2560_e
Lr2560_0:
ldr x23,[x20],#8
r2560_copy1 x23
subs x26,x26,#1
b.ne Lr2560_0
Lr2560_e:
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
add sp,sp,#64
Lr2560_1:
ret
.p2align 4
.globl _fp381_root4_conj1_plan_v115_asm
_fp381_root4_conj1_plan_v115_asm:
mov x8,x0
ldrb w9,[x5,#16]
ldrb w10,[x5,#40]
ldrb w11,[x5,#64]
ldrb w12,[x5,#88]
tbnz w9,#0,Lr5_1
tbnz w10,#0,Lr5_01
tbnz w11,#0,Lr5_001
tbnz w12,#0,Lr5_m8
Lr5_m0:
stp x1,x2,[x8]
stp x6,x3,[x8,#16]
stp x7,x4,[x8,#32]
mov x0,#0
stp xzr,x0,[x8,#48]
ret
Lr5_m8:
stp x1,x2,[x8]
stp x6,x3,[x8,#16]
stp x7,x4,[x8,#32]
mov x0,#12
stp x7,x0,[x8,#48]
ret
Lr5_001:
tbnz w12,#0,Lr5_m12
Lr5_m4:
stp x1,x2,[x8]
stp x6,x4,[x8,#16]
stp x7,x3,[x8,#32]
mov x0,#12
stp x7,x0,[x8,#48]
ret
Lr5_m12:
stp x3,x4,[x8]
stp x6,x1,[x8,#16]
stp x7,x2,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr5_01:
tbnz w11,#0,Lr5_011
tbnz w12,#0,Lr5_m10
Lr5_m2:
stp x1,x3,[x8]
stp x6,x4,[x8,#16]
stp x7,x2,[x8,#32]
mov x0,#12
stp x7,x0,[x8,#48]
ret
Lr5_m10:
stp x2,x4,[x8]
stp x6,x1,[x8,#16]
stp x7,x3,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr5_011:
tbnz w12,#0,Lr5_m14
Lr5_m6:
stp x2,x3,[x8]
stp x6,x1,[x8,#16]
stp x7,x4,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr5_m14:
stp x2,x3,[x8]
stp x6,x4,[x8,#16]
stp x7,x1,[x8,#32]
mov x0,#4
stp x7,x0,[x8,#48]
ret
Lr5_1:
tbnz w10,#0,Lr5_11
tbnz w11,#0,Lr5_101
tbnz w12,#0,Lr5_m9
Lr5_m1:
stp x2,x3,[x8]
stp x6,x4,[x8,#16]
stp x7,x1,[x8,#32]
mov x0,#12
stp x7,x0,[x8,#48]
ret
Lr5_m9:
stp x1,x4,[x8]
stp x6,x2,[x8,#16]
stp x7,x3,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr5_101:
tbnz w12,#0,Lr5_m13
Lr5_m5:
stp x1,x3,[x8]
stp x6,x2,[x8,#16]
stp x7,x4,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr5_m13:
stp x1,x3,[x8]
stp x6,x4,[x8,#16]
stp x7,x2,[x8,#32]
mov x0,#4
stp x7,x0,[x8,#48]
ret
Lr5_11:
tbnz w11,#0,Lr5_111
tbnz w12,#0,Lr5_m11
Lr5_m3:
stp x1,x2,[x8]
stp x6,x3,[x8,#16]
stp x7,x4,[x8,#32]
mov x0,#2
stp x6,x0,[x8,#48]
ret
Lr5_m11:
stp x1,x2,[x8]
stp x6,x4,[x8,#16]
stp x7,x3,[x8,#32]
mov x0,#4
stp x7,x0,[x8,#48]
ret
Lr5_111:
tbnz w12,#0,Lr5_m15
Lr5_m7:
stp x1,x2,[x8]
stp x6,x3,[x8,#16]
stp x7,x4,[x8,#32]
mov x0,#4
stp x7,x0,[x8,#48]
ret
Lr5_m15:
stp x1,x2,[x8]
stp x6,x3,[x8,#16]
stp x7,x4,[x8,#32]
mov x0,#8
stp xzr,x0,[x8,#48]
ret
