// Track W56 ntt_v110_pw_mont_12bf_ls64.s: 34-insn NEW12BF 8-pt DFT + Mont mul + tr8 (perm=[5,1,3,7,2,6,4,0], 0 extra Ir).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro pw_mont8_dft8
ld64b x0,[x20]
ld64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
mul x16,x0,x8
smulh x17,x0,x8
mul x16,x16,x24
smulh x16,x16,x28
sub x0,x17,x16
mul x16,x1,x9
smulh x17,x1,x9
mul x16,x16,x24
smulh x16,x16,x28
sub x1,x17,x16
mul x16,x2,x10
smulh x17,x2,x10
mul x16,x16,x24
smulh x16,x16,x28
sub x2,x17,x16
mul x16,x3,x11
smulh x17,x3,x11
mul x16,x16,x24
smulh x16,x16,x28
sub x3,x17,x16
mul x16,x4,x12
smulh x17,x4,x12
mul x16,x16,x24
smulh x16,x16,x28
sub x4,x17,x16
mul x16,x5,x13
smulh x17,x5,x13
mul x16,x16,x24
smulh x16,x16,x28
sub x5,x17,x16
mul x16,x6,x14
smulh x17,x6,x14
mul x16,x16,x24
smulh x16,x16,x28
sub x6,x17,x16
mul x16,x7,x15
smulh x17,x7,x15
mul x16,x16,x24
smulh x16,x16,x28
sub x7,x17,x16
add x6,x6,x7
sub x7,x6,x7,lsl #1
add x0,x0,x1
sub x1,x0,x1,lsl #1
add x5,x5,x4
sub x4,x5,x4,lsl #1
add x3,x3,x2
sub x2,x3,x2,lsl #1
add x5,x5,x6
sub x6,x5,x6,lsl #1
add x3,x3,x0
sub x0,x3,x0,lsl #1
smulh x16,x4,x30
madd x4,x4,x29,x7
msub x4,x16,x28,x4
sub x7,x4,x7,lsl #1
smulh x16,x2,x30
madd x2,x2,x29,x1
msub x2,x16,x28,x2
sub x1,x2,x1,lsl #1
smulh x16,x1,x23
madd x1,x1,x19,x7
msub x1,x16,x28,x1
sub x7,x1,x7,lsl #1
smulh x16,x0,x30
madd x0,x0,x29,x6
msub x0,x16,x28,x0
sub x6,x0,x6,lsl #1
smulh x16,x2,x26
madd x2,x2,x25,x4
msub x2,x16,x28,x2
sub x4,x2,x4,lsl #1
add x3,x3,x5
sub x5,x3,x5,lsl #1
.endm
.macro pw_pair_s64 adv
pw_mont8_dft8
st64b x0,[sp]
pw_mont8_dft8
ld64b x8,[sp]
stp x9,x1,[x27,#64]
stp x14,x6,[x27,#128]
stp x12,x4,[x27,#192]
stp x13,x5,[x27,#256]
stp x15,x7,[x27,#320]
stp x8,x0,[x27,#384]
stp x10,x2,[x27,#448]
stp x11,x3,[x27],#\adv
.endm
.macro pw_u4
pw_pair_s64 16
pw_pair_s64 16
pw_pair_s64 16
pw_pair_s64 464
.endm
.macro pw_u16
pw_u4
pw_u4
pw_u4
pw_u4
.endm
.macro pw_u32
pw_u16
pw_u16
.endm
.macro pw_u128
pw_u32
pw_u32
pw_u32
pw_u32
.endm
.macro pw_u256
pw_u128
pw_u128
.endm
.p2align 4
.globl _ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm
_ntt60_v110_18x_pw_mont_12bf_tr8_perm_u256_ls64_asm:
cbz x3,LPW_ret
mov x9,sp
sub x10,x9,#256
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
stp x9,x6,[sp,#160]
mov x27,x0
mov x20,x1
mov x21,x2
mov x24,x5
ldr x28,[x4,#0]
ldp x29,x30,[x4,#16]
ldp x19,x23,[x4,#32]
ldp x25,x26,[x4,#48]
cmp x6,#64
b.eq LPW_s64
str x3,[sp,#192]
b LPW_gen
LPW_s64:
and x16,x3,#255
str x16,[sp,#192]
lsr x16,x3,#8
cbz x16,LPW_t4_chk
add x22,x20,x16,lsl #15
LPW_u256:
pw_u256
cmp x20,x22
b.ne LPW_u256
LPW_t4_chk:
ldr x16,[sp,#192]
and x17,x16,#3
str x17,[sp,#192]
lsr x16,x16,#2
cbz x16,LPW_gen
add x22,x20,x16,lsl #9
LPW_t4:
pw_u4
cmp x20,x22
b.ne LPW_t4
LPW_gen:
ldr x22,[sp,#192]
cbz x22,LPW_exit
LPW_g1:
pw_mont8_dft8
st64b x0,[sp]
pw_mont8_dft8
ldr x17,[sp,#168]
ld64b x8,[sp]
add x16,x27,x17
stp x9,x1,[x16]
add x16,x16,x17
stp x14,x6,[x16]
add x16,x16,x17
stp x12,x4,[x16]
add x16,x16,x17
stp x13,x5,[x16]
add x16,x16,x17
stp x15,x7,[x16]
add x16,x16,x17
stp x8,x0,[x16]
add x16,x16,x17
stp x10,x2,[x16]
stp x11,x3,[x27],#16
subs x22,x22,#1
b.ne LPW_g1
LPW_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
LPW_ret:
ret
