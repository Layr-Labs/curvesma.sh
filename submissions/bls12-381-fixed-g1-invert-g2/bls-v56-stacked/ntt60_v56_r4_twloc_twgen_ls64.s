// bls-v56-stacked: Consolidated V56 R4_top (2^14 & 2^18), R2_top/R2_ct, 5x/8x R16 tw_loc, and 0-ULP tw_gen.
.text
.p2align 4
.globl _ntt60_v56_r4_ct_tw_5x_ls64_asm
_ntt60_v56_r4_ct_tw_5x_ls64_asm:
cbz x1,L_r4ct5_ret
mov x9,sp
sub x10,x9,#320
and sp,x10,#-64
stp x19,x20,[sp,#192]
stp x21,x22,[sp,#208]
stp x23,x24,[sp,#224]
stp x25,x26,[sp,#240]
stp x27,x28,[sp,#256]
stp x29,x30,[sp,#272]
str x9,[sp,#288]
mov x20,x0
mov x27,x1
mov x21,x2
mov x22,x3
ldp x28,x19,[x4,#0]
ldp x29,x30,[x4,#16]
add x24,sp,#64
add x23,sp,#128
L_r4ct5_lp:
ld64b x0,[x20]
ldp x25,x26,[x22,#0]
smulh x16,x0,x26
mul x17,x0,x25
msub x0,x16,x28,x17
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x3,x26
mul x17,x3,x25
msub x3,x16,x28,x17
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
msub x6,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x16,x20,x21,lsl #1
ld64b x8,[x16]
ldp x25,x26,[x22,#32]
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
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
st64b x0,[sp]
st64b x8,[x24]
add x16,x20,x21
ld64b x0,[x16]
ldp x25,x26,[x22,#16]
smulh x16,x0,x26
mul x17,x0,x25
msub x0,x16,x28,x17
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x3,x26
mul x17,x3,x25
msub x3,x16,x28,x17
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
msub x6,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x17,x21,x21,lsl #1
add x16,x20,x17
ld64b x8,[x16]
ldp x25,x26,[x22,#48]
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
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
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
st64b x8,[x23]
ld64b x8,[sp]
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
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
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
st64b x8,[x20]
add x16,x20,x21,lsl #1
st64b x0,[x16]
ld64b x0,[x24]
ld64b x8,[x23]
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
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
add x16,x20,x21
st64b x0,[x16]
add x17,x21,x21,lsl #1
add x16,x20,x17
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L_r4ct5_lp
ldr x9,[sp,#288]
ldp x19,x20,[sp,#192]
ldp x21,x22,[sp,#208]
ldp x23,x24,[sp,#224]
ldp x25,x26,[sp,#240]
ldp x27,x28,[sp,#256]
ldp x29,x30,[sp,#272]
mov sp,x9
L_r4ct5_ret:
ret
.p2align 4
.globl _ntt60_v56_r4_ct_tw_8x_ls64_asm
_ntt60_v56_r4_ct_tw_8x_ls64_asm:
cbz x1,L_r4ct8_ret
mov x9,sp
sub x10,x9,#320
and sp,x10,#-64
stp x19,x20,[sp,#192]
stp x21,x22,[sp,#208]
stp x23,x24,[sp,#224]
stp x25,x26,[sp,#240]
stp x27,x28,[sp,#256]
stp x29,x30,[sp,#272]
str x9,[sp,#288]
mov x20,x0
mov x27,x1
mov x21,x2
mov x22,x3
ldp x28,x19,[x4,#0]
ldp x29,x30,[x4,#16]
add x24,sp,#64
add x23,sp,#128
L_r4ct8_lp:
ld64b x0,[x20]
ldp x25,x26,[x22,#0]
smulh x16,x0,x26
mul x17,x0,x25
msub x0,x16,x28,x17
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x3,x26
mul x17,x3,x25
msub x3,x16,x28,x17
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
msub x6,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x16,x20,x21,lsl #1
ld64b x8,[x16]
ldp x25,x26,[x22,#32]
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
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
st64b x0,[sp]
st64b x8,[x24]
add x16,x20,x21
ld64b x0,[x16]
ldp x25,x26,[x22,#16]
smulh x16,x0,x26
mul x17,x0,x25
msub x0,x16,x28,x17
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x3,x26
mul x17,x3,x25
msub x3,x16,x28,x17
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
msub x6,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x17,x21,x21,lsl #1
add x16,x20,x17
ld64b x8,[x16]
ldp x25,x26,[x22,#48]
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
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
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
st64b x8,[x23]
ld64b x8,[sp]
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
st64b x8,[x20]
add x16,x20,x21,lsl #1
st64b x0,[x16]
ld64b x0,[x24]
ld64b x8,[x23]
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
add x16,x20,x21
st64b x0,[x16]
add x17,x21,x21,lsl #1
add x16,x20,x17
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L_r4ct8_lp
ldr x9,[sp,#288]
ldp x19,x20,[sp,#192]
ldp x21,x22,[sp,#208]
ldp x23,x24,[sp,#224]
ldp x25,x26,[sp,#240]
ldp x27,x28,[sp,#256]
ldp x29,x30,[sp,#272]
mov sp,x9
L_r4ct8_ret:
ret
.p2align 4
.globl _ntt60_v56_r4_gs_tw_v56_ls64_asm
_ntt60_v56_r4_gs_tw_v56_ls64_asm:
cbz x1,L_r4gst_ret
mov x9,sp
sub x10,x9,#320
and sp,x10,#-64
stp x19,x20,[sp,#192]
stp x21,x22,[sp,#208]
stp x23,x24,[sp,#224]
stp x25,x26,[sp,#240]
stp x27,x28,[sp,#256]
stp x29,x30,[sp,#272]
str x9,[sp,#288]
mov x20,x0
mov x27,x1
mov x21,x2
mov x22,x3
ldp x28,x19,[x4,#0]
ldp x29,x30,[x4,#16]
add x24,sp,#64
add x23,sp,#128
L_r4gst_lp:
ld64b x0,[x20]
add x16,x20,x21,lsl #1
ld64b x8,[x16]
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
st64b x0,[sp]
st64b x8,[x24]
sub x16,x16,x21
ld64b x0,[x16]
add x16,x16,x21,lsl #1
ld64b x8,[x16]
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
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
st64b x8,[x23]
ld64b x8,[sp]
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
ldp x25,x26,[x22,#0]
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
st64b x8,[x20]
ldp x25,x26,[x22,#32]
smulh x16,x0,x26
mul x17,x0,x25
msub x0,x16,x28,x17
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x3,x26
mul x17,x3,x25
msub x3,x16,x28,x17
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
msub x6,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x16,x20,x21,lsl #1
st64b x0,[x16]
ld64b x0,[x24]
ld64b x8,[x23]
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
ldp x25,x26,[x22,#16]
smulh x16,x0,x26
mul x17,x0,x25
msub x0,x16,x28,x17
smulh x16,x1,x26
mul x17,x1,x25
msub x1,x16,x28,x17
smulh x16,x2,x26
mul x17,x2,x25
msub x2,x16,x28,x17
smulh x16,x3,x26
mul x17,x3,x25
msub x3,x16,x28,x17
smulh x16,x4,x26
mul x17,x4,x25
msub x4,x16,x28,x17
smulh x16,x5,x26
mul x17,x5,x25
msub x5,x16,x28,x17
smulh x16,x6,x26
mul x17,x6,x25
msub x6,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x16,x20,x21
st64b x0,[x16]
ldp x25,x26,[x22,#48]
smulh x16,x8,x26
mul x17,x8,x25
msub x8,x16,x28,x17
smulh x16,x9,x26
mul x17,x9,x25
msub x9,x16,x28,x17
smulh x16,x10,x26
mul x17,x10,x25
msub x10,x16,x28,x17
smulh x16,x11,x26
mul x17,x11,x25
msub x11,x16,x28,x17
smulh x16,x12,x26
mul x17,x12,x25
msub x12,x16,x28,x17
smulh x16,x13,x26
mul x17,x13,x25
msub x13,x16,x28,x17
smulh x16,x14,x26
mul x17,x14,x25
msub x14,x16,x28,x17
smulh x16,x15,x26
mul x17,x15,x25
msub x15,x16,x28,x17
add x17,x21,x21,lsl #1
add x16,x20,x17
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L_r4gst_lp
ldr x9,[sp,#288]
ldp x19,x20,[sp,#192]
ldp x21,x22,[sp,#208]
ldp x23,x24,[sp,#224]
ldp x25,x26,[sp,#240]
ldp x27,x28,[sp,#256]
ldp x29,x30,[sp,#272]
mov sp,x9
L_r4gst_ret:
ret
.p2align 4
.globl _ntt60_v56_r4_gs_untw_5x_ls64_asm
_ntt60_v56_r4_gs_untw_5x_ls64_asm:
cbz x1,L_r4gsu5_ret
mov x9,sp
sub x10,x9,#320
and sp,x10,#-64
stp x19,x20,[sp,#192]
stp x21,x22,[sp,#208]
stp x23,x24,[sp,#224]
stp x25,x26,[sp,#240]
stp x27,x28,[sp,#256]
stp x29,x30,[sp,#272]
str x9,[sp,#288]
mov x20,x0
mov x21,x2
mov x23,x3
add x24,sp,#64
mov x27,x1
ldp x28,x19,[x23,#0]
ldp x29,x30,[x23,#16]
L_r4gsu5_lp:
mov x16,x20
ld64b x0,[x16]
add x16,x20,x21,lsl #1
ld64b x8,[x16]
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
st64b x0,[sp]
st64b x8,[x24]
add x16,x20,x21
ld64b x0,[x16]
add x17,x21,x21,lsl #1
add x16,x20,x17
ld64b x8,[x16]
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
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
add x16,x24,#64
st64b x8,[x16]
ld64b x8,[sp]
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
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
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
mov x16,x20
st64b x8,[x16]
add x16,x20,x21,lsl #1
st64b x0,[x16]
ld64b x0,[x24]
add x16,x24,#64
ld64b x8,[x16]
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
smulh x16,x8,x19
msub x8,x16,x28,x8
smulh x16,x9,x19
msub x9,x16,x28,x9
smulh x16,x10,x19
msub x10,x16,x28,x10
smulh x16,x11,x19
msub x11,x16,x28,x11
smulh x16,x12,x19
msub x12,x16,x28,x12
smulh x16,x13,x19
msub x13,x16,x28,x13
smulh x16,x14,x19
msub x14,x16,x28,x14
smulh x16,x15,x19
msub x15,x16,x28,x15
add x16,x20,x21
st64b x0,[x16]
add x17,x21,x21,lsl #1
add x16,x20,x17
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L_r4gsu5_lp
ldp x19,x20,[sp,#192]
ldp x21,x22,[sp,#208]
ldp x23,x24,[sp,#224]
ldp x25,x26,[sp,#240]
ldp x27,x28,[sp,#256]
ldp x29,x30,[sp,#272]
ldr x9,[sp,#288]
mov sp,x9
L_r4gsu5_ret:
ret
.p2align 4
.globl _ntt60_v56_r4_gs_untw_8x_ls64_asm
_ntt60_v56_r4_gs_untw_8x_ls64_asm:
cbz x1,L_r4gsu8_ret
mov x9,sp
sub x10,x9,#320
and sp,x10,#-64
stp x19,x20,[sp,#192]
stp x21,x22,[sp,#208]
stp x23,x24,[sp,#224]
stp x25,x26,[sp,#240]
stp x27,x28,[sp,#256]
stp x29,x30,[sp,#272]
str x9,[sp,#288]
mov x20,x0
mov x21,x2
mov x23,x3
add x24,sp,#64
mov x27,x1
ldp x28,x19,[x23,#0]
ldp x29,x30,[x23,#16]
L_r4gsu8_lp:
mov x16,x20
ld64b x0,[x16]
add x16,x20,x21,lsl #1
ld64b x8,[x16]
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
st64b x0,[sp]
st64b x8,[x24]
add x16,x20,x21
ld64b x0,[x16]
add x17,x21,x21,lsl #1
add x16,x20,x17
ld64b x8,[x16]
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
smulh x16,x8,x30
mul x17,x8,x29
msub x8,x16,x28,x17
smulh x16,x9,x30
mul x17,x9,x29
msub x9,x16,x28,x17
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
smulh x16,x11,x30
mul x17,x11,x29
msub x11,x16,x28,x17
smulh x16,x12,x30
mul x17,x12,x29
msub x12,x16,x28,x17
smulh x16,x13,x30
mul x17,x13,x29
msub x13,x16,x28,x17
smulh x16,x14,x30
mul x17,x14,x29
msub x14,x16,x28,x17
smulh x16,x15,x30
mul x17,x15,x29
msub x15,x16,x28,x17
add x16,x24,#64
st64b x8,[x16]
ld64b x8,[sp]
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
mov x16,x20
st64b x8,[x16]
add x16,x20,x21,lsl #1
st64b x0,[x16]
ld64b x0,[x24]
add x16,x24,#64
ld64b x8,[x16]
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
add x16,x20,x21
st64b x0,[x16]
add x17,x21,x21,lsl #1
add x16,x20,x17
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L_r4gsu8_lp
ldp x19,x20,[sp,#192]
ldp x21,x22,[sp,#208]
ldp x23,x24,[sp,#224]
ldp x25,x26,[sp,#240]
ldp x27,x28,[sp,#256]
ldp x29,x30,[sp,#272]
ldr x9,[sp,#288]
mov sp,x9
L_r4gsu8_ret:
ret
.p2align 4
.globl _ntt61_r2_ct_top_soa8_ls64_asm
_ntt61_r2_ct_top_soa8_ls64_asm:
cbz x1,L_r2ct_ret
mov x9,sp
sub x10,x9,#128
and sp,x10,#-64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
str x9,[sp,#96]
mov x24,x3            // w
mov x25,x4            // wp
mov x26,x5            // q
mov x22,x0            // a0 ptr
add x23,x0,x2         // a1 ptr
mov x19,x1            // nb
L_r2ct_loop:
ld64b x8,[x23]        // a1 -> x8..x15
smulh x16,x8,x25
mul x17,x8,x24
msub x8,x16,x26,x17
smulh x16,x9,x25
mul x17,x9,x24
msub x9,x16,x26,x17
smulh x16,x10,x25
mul x17,x10,x24
msub x10,x16,x26,x17
smulh x16,x11,x25
mul x17,x11,x24
msub x11,x16,x26,x17
smulh x16,x12,x25
mul x17,x12,x24
msub x12,x16,x26,x17
smulh x16,x13,x25
mul x17,x13,x24
msub x13,x16,x26,x17
smulh x16,x14,x25
mul x17,x14,x24
msub x14,x16,x26,x17
smulh x16,x15,x25
mul x17,x15,x24
msub x15,x16,x26,x17
ld64b x0,[x22]        // a0 -> x0..x7
add x16,x0,x8
sub x8,x0,x8
mov x0,x16
add x16,x1,x9
sub x9,x1,x9
mov x1,x16
add x16,x2,x10
sub x10,x2,x10
mov x2,x16
add x16,x3,x11
sub x11,x3,x11
mov x3,x16
add x16,x4,x12
sub x12,x4,x12
mov x4,x16
add x16,x5,x13
sub x13,x5,x13
mov x5,x16
add x16,x6,x14
sub x14,x6,x14
mov x6,x16
add x16,x7,x15
sub x15,x7,x15
mov x7,x16
st64b x0,[x22]
st64b x8,[x23]
add x22,x22,#64
add x23,x23,#64
subs x19,x19,#1
b.ne L_r2ct_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldr x9,[sp,#96]
mov sp,x9
L_r2ct_ret:
ret
.p2align 4
.globl _ntt61_r2_gs_top_soa8_ls64_asm
_ntt61_r2_gs_top_soa8_ls64_asm:
cbz x1,L_r2gs_ret
mov x9,sp
sub x10,x9,#128
and sp,x10,#-64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
str x9,[sp,#96]
mov x24,x3            // w
mov x25,x4            // wp
mov x26,x5            // q
mov x27,x6            // mu
mov x22,x0            // a0 ptr
add x23,x0,x2         // a1 ptr
mov x19,x1            // nb
L_r2gs_loop:
ld64b x0,[x22]        // a0 -> x0..x7
ld64b x8,[x23]        // a1 -> x8..x15
add x16,x0,x8         // s col0
sub x8,x0,x8          // d col0
smulh x17,x16,x27
msub x0,x17,x26,x16   // out0 col0 = barrett(s)
smulh x16,x8,x25
mul x17,x8,x24
msub x8,x16,x26,x17   // out1 col0 = Shoup(d,w,wp)
add x16,x1,x9
sub x9,x1,x9
smulh x17,x16,x27
msub x1,x17,x26,x16
smulh x16,x9,x25
mul x17,x9,x24
msub x9,x16,x26,x17
add x16,x2,x10
sub x10,x2,x10
smulh x17,x16,x27
msub x2,x17,x26,x16
smulh x16,x10,x25
mul x17,x10,x24
msub x10,x16,x26,x17
add x16,x3,x11
sub x11,x3,x11
smulh x17,x16,x27
msub x3,x17,x26,x16
smulh x16,x11,x25
mul x17,x11,x24
msub x11,x16,x26,x17
add x16,x4,x12
sub x12,x4,x12
smulh x17,x16,x27
msub x4,x17,x26,x16
smulh x16,x12,x25
mul x17,x12,x24
msub x12,x16,x26,x17
add x16,x5,x13
sub x13,x5,x13
smulh x17,x16,x27
msub x5,x17,x26,x16
smulh x16,x13,x25
mul x17,x13,x24
msub x13,x16,x26,x17
add x16,x6,x14
sub x14,x6,x14
smulh x17,x16,x27
msub x6,x17,x26,x16
smulh x16,x14,x25
mul x17,x14,x24
msub x14,x16,x26,x17
add x16,x7,x15
sub x15,x7,x15
smulh x17,x16,x27
msub x7,x17,x26,x16
smulh x16,x15,x25
mul x17,x15,x24
msub x15,x16,x26,x17
st64b x0,[x22]
st64b x8,[x23]
add x22,x22,#64
add x23,x23,#64
subs x19,x19,#1
b.ne L_r2gs_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldr x9,[sp,#96]
mov sp,x9
L_r2gs_ret:
ret
.p2align 4
.globl _ntt61_r2_ct_top_shrink_ls64_asm
_ntt61_r2_ct_top_shrink_ls64_asm:
cbz x1,L_r2cts_ret
sub sp,sp,#64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
mov x20,x0
add x21,x0,x2
mov x22,x1
mov x23,x3
mov x24,x4
mov x25,x5
mov x26,x6
L_r2cts_lp:
ld64b x0,[x20]
ld64b x8,[x21]
smulh x16,x0,x26
msub x0,x16,x25,x0
smulh x16,x1,x26
msub x1,x16,x25,x1
smulh x16,x2,x26
msub x2,x16,x25,x2
smulh x16,x3,x26
msub x3,x16,x25,x3
smulh x16,x4,x26
msub x4,x16,x25,x4
smulh x16,x5,x26
msub x5,x16,x25,x5
smulh x16,x6,x26
msub x6,x16,x25,x6
smulh x16,x7,x26
msub x7,x16,x25,x7
smulh x16,x8,x24
mul x17,x8,x23
msub x8,x16,x25,x17
smulh x16,x9,x24
mul x17,x9,x23
msub x9,x16,x25,x17
smulh x16,x10,x24
mul x17,x10,x23
msub x10,x16,x25,x17
smulh x16,x11,x24
mul x17,x11,x23
msub x11,x16,x25,x17
smulh x16,x12,x24
mul x17,x12,x23
msub x12,x16,x25,x17
smulh x16,x13,x24
mul x17,x13,x23
msub x13,x16,x25,x17
smulh x16,x14,x24
mul x17,x14,x23
msub x14,x16,x25,x17
smulh x16,x15,x24
mul x17,x15,x23
msub x15,x16,x25,x17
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
st64b x0,[x20]
st64b x8,[x21]
add x20,x20,#64
add x21,x21,#64
subs x22,x22,#1
b.ne L_r2cts_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
add sp,sp,#64
L_r2cts_ret:
ret
.p2align 4
.globl _ntt61_r2_ct_untw_top_ls64_asm
_ntt61_r2_ct_untw_top_ls64_asm:
cbz x1,L_r2ctu_ret
sub sp,sp,#16
str x19,[sp,#0]
mov x16,x0
add x17,x0,x2
mov x19,x1
L_r2ctu_lp:
ld64b x0,[x16]
ld64b x8,[x17]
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
st64b x0,[x16]
st64b x8,[x17]
add x16,x16,#64
add x17,x17,#64
subs x19,x19,#1
b.ne L_r2ctu_lp
ldr x19,[sp,#0]
add sp,sp,#16
L_r2ctu_ret:
ret
.p2align 4
.globl _ntt60_5x_r16_ct_tw_loc_ls64_asm
_ntt60_5x_r16_ct_tw_loc_ls64_asm:
cbz x1,L__ntt60_5x_r16_ct_tw_loc_ls64_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x24,x0
mov x25,x1
mov x26,x2
mov x22,x3
ldp x28,x27,[x26,#0]
ldp x29,x30,[x26,#16]
L__ntt60_5x_r16_ct_tw_loc_ls64_asm_lp:
ld64b x0,[x24]
add x23,x24,#64
ld64b x8,[x23]
smulh x16,x0,x27
msub x0,x16,x28,x0
ldp x17,x19,[x22],#16
smulh x20,x1,x19
mul x21,x1,x17
msub x1,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x2,x19
mul x21,x2,x17
msub x2,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x3,x19
mul x21,x3,x17
msub x3,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x4,x19
mul x21,x4,x17
msub x4,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x5,x19
mul x21,x5,x17
msub x5,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x6,x19
mul x21,x6,x17
msub x6,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x7,x19
mul x21,x7,x17
msub x7,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x8,x19
mul x21,x8,x17
msub x8,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x9,x19
mul x21,x9,x17
msub x9,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x10,x19
mul x21,x10,x17
msub x10,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x11,x19
mul x21,x11,x17
msub x11,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x12,x19
mul x21,x12,x17
msub x12,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x13,x19
mul x21,x13,x17
msub x13,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x14,x19
mul x21,x14,x17
msub x14,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x15,x19
mul x21,x15,x17
msub x15,x20,x28,x21
add x16,x0,x8
sub x17,x0,x8
add x19,x4,x12
sub x20,x4,x12
smulh x0,x20,x30
mul x8,x20,x29
msub x20,x0,x28,x8
add x0,x16,x19
sub x8,x16,x19
add x4,x17,x20
sub x12,x17,x20
add x16,x1,x9
sub x17,x1,x9
add x19,x5,x13
sub x20,x5,x13
smulh x1,x20,x30
mul x9,x20,x29
msub x20,x1,x28,x9
add x1,x16,x19
sub x9,x16,x19
add x5,x17,x20
sub x13,x17,x20
add x16,x2,x10
sub x17,x2,x10
add x19,x6,x14
sub x20,x6,x14
smulh x2,x20,x30
mul x10,x20,x29
msub x20,x2,x28,x10
add x2,x16,x19
sub x10,x16,x19
add x6,x17,x20
sub x14,x17,x20
add x16,x3,x11
sub x17,x3,x11
add x19,x7,x15
sub x20,x7,x15
smulh x3,x20,x30
mul x11,x20,x29
msub x20,x3,x28,x11
add x3,x16,x19
sub x11,x16,x19
add x7,x17,x20
sub x15,x17,x20
smulh x16,x0,x27
msub x0,x16,x28,x0
smulh x16,x1,x27
msub x1,x16,x28,x1
smulh x16,x2,x27
msub x2,x16,x28,x2
smulh x16,x3,x27
msub x3,x16,x28,x3
smulh x16,x4,x27
msub x4,x16,x28,x4
smulh x16,x8,x27
msub x8,x16,x28,x8
smulh x16,x12,x27
msub x12,x16,x28,x12
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
ldp x19,x20,[x26,#32]
smulh x16,x6,x20
mul x17,x6,x19
msub x6,x16,x28,x17
smulh x16,x9,x20
mul x17,x9,x19
msub x9,x16,x28,x17
ldp x19,x20,[x26,#48]
smulh x16,x11,x20
mul x17,x11,x19
msub x11,x16,x28,x17
smulh x16,x14,x20
mul x17,x14,x19
msub x14,x16,x28,x17
ldp x19,x20,[x26,#64]
smulh x16,x5,x20
mul x17,x5,x19
msub x5,x16,x28,x17
ldp x19,x20,[x26,#80]
smulh x16,x7,x20
mul x17,x7,x19
msub x7,x16,x28,x17
smulh x16,x13,x20
mul x17,x13,x19
msub x13,x16,x28,x17
ldp x19,x20,[x26,#96]
smulh x16,x15,x20
mul x17,x15,x19
msub x15,x16,x28,x17
add x16,x0,x2
sub x17,x0,x2
add x19,x1,x3
sub x20,x1,x3
smulh x0,x20,x30
mul x2,x20,x29
msub x20,x0,x28,x2
add x0,x16,x19
sub x2,x16,x19
add x1,x17,x20
sub x3,x17,x20
add x16,x4,x6
sub x17,x4,x6
add x19,x5,x7
sub x20,x5,x7
smulh x4,x20,x30
mul x6,x20,x29
msub x20,x4,x28,x6
add x4,x16,x19
sub x6,x16,x19
add x5,x17,x20
sub x7,x17,x20
add x16,x8,x10
sub x17,x8,x10
add x19,x9,x11
sub x20,x9,x11
smulh x8,x20,x30
mul x10,x20,x29
msub x20,x8,x28,x10
add x8,x16,x19
sub x10,x16,x19
add x9,x17,x20
sub x11,x17,x20
add x16,x12,x14
sub x17,x12,x14
add x19,x13,x15
sub x20,x13,x15
smulh x12,x20,x30
mul x14,x20,x29
msub x20,x12,x28,x14
add x12,x16,x19
sub x14,x16,x19
add x13,x17,x20
sub x15,x17,x20
st64b x0,[x24]
st64b x8,[x23]
add x24,x24,#128
subs x25,x25,#1
b.ne L__ntt60_5x_r16_ct_tw_loc_ls64_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_5x_r16_ct_tw_loc_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_5x_r16_gs_tw_loc_ls64_asm
_ntt60_5x_r16_gs_tw_loc_ls64_asm:
cbz x1,L__ntt60_5x_r16_gs_tw_loc_ls64_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x24,x0
mov x25,x1
mov x26,x2
mov x22,x3
ldp x28,x27,[x26,#0]
ldp x29,x30,[x26,#16]
L__ntt60_5x_r16_gs_tw_loc_ls64_asm_lp:
ld64b x0,[x24]
add x23,x24,#64
ld64b x8,[x23]
add x16,x0,x2
sub x17,x0,x2
add x19,x1,x3
sub x20,x1,x3
smulh x0,x20,x30
mul x2,x20,x29
msub x20,x0,x28,x2
add x0,x16,x19
sub x2,x16,x19
add x1,x17,x20
sub x3,x17,x20
add x16,x4,x6
sub x17,x4,x6
add x19,x5,x7
sub x20,x5,x7
smulh x4,x20,x30
mul x6,x20,x29
msub x20,x4,x28,x6
add x4,x16,x19
sub x6,x16,x19
add x5,x17,x20
sub x7,x17,x20
add x16,x8,x10
sub x17,x8,x10
add x19,x9,x11
sub x20,x9,x11
smulh x8,x20,x30
mul x10,x20,x29
msub x20,x8,x28,x10
add x8,x16,x19
sub x10,x16,x19
add x9,x17,x20
sub x11,x17,x20
add x16,x12,x14
sub x17,x12,x14
add x19,x13,x15
sub x20,x13,x15
smulh x12,x20,x30
mul x14,x20,x29
msub x20,x12,x28,x14
add x12,x16,x19
sub x14,x16,x19
add x13,x17,x20
sub x15,x17,x20
smulh x16,x0,x27
msub x0,x16,x28,x0
smulh x16,x1,x27
msub x1,x16,x28,x1
smulh x16,x2,x27
msub x2,x16,x28,x2
smulh x16,x3,x27
msub x3,x16,x28,x3
smulh x16,x4,x27
msub x4,x16,x28,x4
smulh x16,x8,x27
msub x8,x16,x28,x8
smulh x16,x12,x27
msub x12,x16,x28,x12
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
ldp x19,x20,[x26,#32]
smulh x16,x6,x20
mul x17,x6,x19
msub x6,x16,x28,x17
smulh x16,x9,x20
mul x17,x9,x19
msub x9,x16,x28,x17
ldp x19,x20,[x26,#48]
smulh x16,x11,x20
mul x17,x11,x19
msub x11,x16,x28,x17
smulh x16,x14,x20
mul x17,x14,x19
msub x14,x16,x28,x17
ldp x19,x20,[x26,#64]
smulh x16,x5,x20
mul x17,x5,x19
msub x5,x16,x28,x17
ldp x19,x20,[x26,#80]
smulh x16,x7,x20
mul x17,x7,x19
msub x7,x16,x28,x17
smulh x16,x13,x20
mul x17,x13,x19
msub x13,x16,x28,x17
ldp x19,x20,[x26,#96]
smulh x16,x15,x20
mul x17,x15,x19
msub x15,x16,x28,x17
add x16,x0,x8
sub x17,x0,x8
add x19,x4,x12
sub x20,x4,x12
smulh x0,x20,x30
mul x8,x20,x29
msub x20,x0,x28,x8
add x0,x16,x19
sub x8,x16,x19
add x4,x17,x20
sub x12,x17,x20
add x16,x1,x9
sub x17,x1,x9
add x19,x5,x13
sub x20,x5,x13
smulh x1,x20,x30
mul x9,x20,x29
msub x20,x1,x28,x9
add x1,x16,x19
sub x9,x16,x19
add x5,x17,x20
sub x13,x17,x20
add x16,x2,x10
sub x17,x2,x10
add x19,x6,x14
sub x20,x6,x14
smulh x2,x20,x30
mul x10,x20,x29
msub x20,x2,x28,x10
add x2,x16,x19
sub x10,x16,x19
add x6,x17,x20
sub x14,x17,x20
add x16,x3,x11
sub x17,x3,x11
add x19,x7,x15
sub x20,x7,x15
smulh x3,x20,x30
mul x11,x20,x29
msub x20,x3,x28,x11
add x3,x16,x19
sub x11,x16,x19
add x7,x17,x20
sub x15,x17,x20
ldp x17,x19,[x22],#16
smulh x20,x1,x19
mul x21,x1,x17
msub x1,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x2,x19
mul x21,x2,x17
msub x2,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x3,x19
mul x21,x3,x17
msub x3,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x4,x19
mul x21,x4,x17
msub x4,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x5,x19
mul x21,x5,x17
msub x5,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x6,x19
mul x21,x6,x17
msub x6,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x7,x19
mul x21,x7,x17
msub x7,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x8,x19
mul x21,x8,x17
msub x8,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x9,x19
mul x21,x9,x17
msub x9,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x10,x19
mul x21,x10,x17
msub x10,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x11,x19
mul x21,x11,x17
msub x11,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x12,x19
mul x21,x12,x17
msub x12,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x13,x19
mul x21,x13,x17
msub x13,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x14,x19
mul x21,x14,x17
msub x14,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x15,x19
mul x21,x15,x17
msub x15,x20,x28,x21
smulh x16,x0,x27
msub x0,x16,x28,x0
st64b x0,[x24]
st64b x8,[x23]
add x24,x24,#128
subs x25,x25,#1
b.ne L__ntt60_5x_r16_gs_tw_loc_ls64_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_5x_r16_gs_tw_loc_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_8x_r16_ct_tw_loc_ls64_asm
_ntt60_8x_r16_ct_tw_loc_ls64_asm:
cbz x1,L__ntt60_8x_r16_ct_tw_loc_ls64_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x24,x0
mov x25,x1
mov x26,x2
mov x22,x3
ldp x28,x27,[x26,#0]
ldp x29,x30,[x26,#16]
L__ntt60_8x_r16_ct_tw_loc_ls64_asm_lp:
ld64b x0,[x24]
add x23,x24,#64
ld64b x8,[x23]
smulh x16,x0,x27
msub x0,x16,x28,x0
ldp x17,x19,[x22],#16
smulh x20,x1,x19
mul x21,x1,x17
msub x1,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x2,x19
mul x21,x2,x17
msub x2,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x3,x19
mul x21,x3,x17
msub x3,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x4,x19
mul x21,x4,x17
msub x4,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x5,x19
mul x21,x5,x17
msub x5,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x6,x19
mul x21,x6,x17
msub x6,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x7,x19
mul x21,x7,x17
msub x7,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x8,x19
mul x21,x8,x17
msub x8,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x9,x19
mul x21,x9,x17
msub x9,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x10,x19
mul x21,x10,x17
msub x10,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x11,x19
mul x21,x11,x17
msub x11,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x12,x19
mul x21,x12,x17
msub x12,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x13,x19
mul x21,x13,x17
msub x13,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x14,x19
mul x21,x14,x17
msub x14,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x15,x19
mul x21,x15,x17
msub x15,x20,x28,x21
add x16,x0,x8
sub x17,x0,x8
add x19,x4,x12
sub x20,x4,x12
smulh x0,x20,x30
mul x8,x20,x29
msub x20,x0,x28,x8
add x0,x16,x19
sub x8,x16,x19
add x4,x17,x20
sub x12,x17,x20
add x16,x1,x9
sub x17,x1,x9
add x19,x5,x13
sub x20,x5,x13
smulh x1,x20,x30
mul x9,x20,x29
msub x20,x1,x28,x9
add x1,x16,x19
sub x9,x16,x19
add x5,x17,x20
sub x13,x17,x20
add x16,x2,x10
sub x17,x2,x10
add x19,x6,x14
sub x20,x6,x14
smulh x2,x20,x30
mul x10,x20,x29
msub x20,x2,x28,x10
add x2,x16,x19
sub x10,x16,x19
add x6,x17,x20
sub x14,x17,x20
add x16,x3,x11
sub x17,x3,x11
add x19,x7,x15
sub x20,x7,x15
smulh x3,x20,x30
mul x11,x20,x29
msub x20,x3,x28,x11
add x3,x16,x19
sub x11,x16,x19
add x7,x17,x20
sub x15,x17,x20
smulh x16,x1,x27
msub x1,x16,x28,x1
smulh x16,x2,x27
msub x2,x16,x28,x2
smulh x16,x3,x27
msub x3,x16,x28,x3
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
ldp x19,x20,[x26,#32]
smulh x16,x6,x20
mul x17,x6,x19
msub x6,x16,x28,x17
smulh x16,x9,x20
mul x17,x9,x19
msub x9,x16,x28,x17
ldp x19,x20,[x26,#48]
smulh x16,x11,x20
mul x17,x11,x19
msub x11,x16,x28,x17
smulh x16,x14,x20
mul x17,x14,x19
msub x14,x16,x28,x17
ldp x19,x20,[x26,#64]
smulh x16,x5,x20
mul x17,x5,x19
msub x5,x16,x28,x17
ldp x19,x20,[x26,#80]
smulh x16,x7,x20
mul x17,x7,x19
msub x7,x16,x28,x17
smulh x16,x13,x20
mul x17,x13,x19
msub x13,x16,x28,x17
ldp x19,x20,[x26,#96]
smulh x16,x15,x20
mul x17,x15,x19
msub x15,x16,x28,x17
add x16,x0,x2
sub x17,x0,x2
add x19,x1,x3
sub x20,x1,x3
smulh x0,x20,x30
mul x2,x20,x29
msub x20,x0,x28,x2
add x0,x16,x19
sub x2,x16,x19
add x1,x17,x20
sub x3,x17,x20
add x16,x4,x6
sub x17,x4,x6
add x19,x5,x7
sub x20,x5,x7
smulh x4,x20,x30
mul x6,x20,x29
msub x20,x4,x28,x6
add x4,x16,x19
sub x6,x16,x19
add x5,x17,x20
sub x7,x17,x20
add x16,x8,x10
sub x17,x8,x10
add x19,x9,x11
sub x20,x9,x11
smulh x8,x20,x30
mul x10,x20,x29
msub x20,x8,x28,x10
add x8,x16,x19
sub x10,x16,x19
add x9,x17,x20
sub x11,x17,x20
add x16,x12,x14
sub x17,x12,x14
add x19,x13,x15
sub x20,x13,x15
smulh x12,x20,x30
mul x14,x20,x29
msub x20,x12,x28,x14
add x12,x16,x19
sub x14,x16,x19
add x13,x17,x20
sub x15,x17,x20
st64b x0,[x24]
st64b x8,[x23]
add x24,x24,#128
subs x25,x25,#1
b.ne L__ntt60_8x_r16_ct_tw_loc_ls64_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_8x_r16_ct_tw_loc_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_8x_r16_gs_tw_loc_ls64_asm
_ntt60_8x_r16_gs_tw_loc_ls64_asm:
cbz x1,L__ntt60_8x_r16_gs_tw_loc_ls64_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x24,x0
mov x25,x1
mov x26,x2
mov x22,x3
ldp x28,x27,[x26,#0]
ldp x29,x30,[x26,#16]
L__ntt60_8x_r16_gs_tw_loc_ls64_asm_lp:
ld64b x0,[x24]
add x23,x24,#64
ld64b x8,[x23]
add x16,x0,x2
sub x17,x0,x2
add x19,x1,x3
sub x20,x1,x3
smulh x0,x20,x30
mul x2,x20,x29
msub x20,x0,x28,x2
add x0,x16,x19
sub x2,x16,x19
add x1,x17,x20
sub x3,x17,x20
add x16,x4,x6
sub x17,x4,x6
add x19,x5,x7
sub x20,x5,x7
smulh x4,x20,x30
mul x6,x20,x29
msub x20,x4,x28,x6
add x4,x16,x19
sub x6,x16,x19
add x5,x17,x20
sub x7,x17,x20
add x16,x8,x10
sub x17,x8,x10
add x19,x9,x11
sub x20,x9,x11
smulh x8,x20,x30
mul x10,x20,x29
msub x20,x8,x28,x10
add x8,x16,x19
sub x10,x16,x19
add x9,x17,x20
sub x11,x17,x20
add x16,x12,x14
sub x17,x12,x14
add x19,x13,x15
sub x20,x13,x15
smulh x12,x20,x30
mul x14,x20,x29
msub x20,x12,x28,x14
add x12,x16,x19
sub x14,x16,x19
add x13,x17,x20
sub x15,x17,x20
smulh x16,x1,x27
msub x1,x16,x28,x1
smulh x16,x2,x27
msub x2,x16,x28,x2
smulh x16,x3,x27
msub x3,x16,x28,x3
smulh x16,x4,x27
msub x4,x16,x28,x4
smulh x16,x8,x27
msub x8,x16,x28,x8
smulh x16,x12,x27
msub x12,x16,x28,x12
smulh x16,x10,x30
mul x17,x10,x29
msub x10,x16,x28,x17
ldp x19,x20,[x26,#32]
smulh x16,x6,x20
mul x17,x6,x19
msub x6,x16,x28,x17
smulh x16,x9,x20
mul x17,x9,x19
msub x9,x16,x28,x17
ldp x19,x20,[x26,#48]
smulh x16,x11,x20
mul x17,x11,x19
msub x11,x16,x28,x17
smulh x16,x14,x20
mul x17,x14,x19
msub x14,x16,x28,x17
ldp x19,x20,[x26,#64]
smulh x16,x5,x20
mul x17,x5,x19
msub x5,x16,x28,x17
ldp x19,x20,[x26,#80]
smulh x16,x7,x20
mul x17,x7,x19
msub x7,x16,x28,x17
smulh x16,x13,x20
mul x17,x13,x19
msub x13,x16,x28,x17
ldp x19,x20,[x26,#96]
smulh x16,x15,x20
mul x17,x15,x19
msub x15,x16,x28,x17
add x16,x0,x8
sub x17,x0,x8
add x19,x4,x12
sub x20,x4,x12
smulh x0,x20,x30
mul x8,x20,x29
msub x20,x0,x28,x8
add x0,x16,x19
sub x8,x16,x19
add x4,x17,x20
sub x12,x17,x20
add x16,x1,x9
sub x17,x1,x9
add x19,x5,x13
sub x20,x5,x13
smulh x1,x20,x30
mul x9,x20,x29
msub x20,x1,x28,x9
add x1,x16,x19
sub x9,x16,x19
add x5,x17,x20
sub x13,x17,x20
add x16,x2,x10
sub x17,x2,x10
add x19,x6,x14
sub x20,x6,x14
smulh x2,x20,x30
mul x10,x20,x29
msub x20,x2,x28,x10
add x2,x16,x19
sub x10,x16,x19
add x6,x17,x20
sub x14,x17,x20
add x16,x3,x11
sub x17,x3,x11
add x19,x7,x15
sub x20,x7,x15
smulh x3,x20,x30
mul x11,x20,x29
msub x20,x3,x28,x11
add x3,x16,x19
sub x11,x16,x19
add x7,x17,x20
sub x15,x17,x20
ldp x17,x19,[x22],#16
smulh x20,x1,x19
mul x21,x1,x17
msub x1,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x2,x19
mul x21,x2,x17
msub x2,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x3,x19
mul x21,x3,x17
msub x3,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x4,x19
mul x21,x4,x17
msub x4,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x5,x19
mul x21,x5,x17
msub x5,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x6,x19
mul x21,x6,x17
msub x6,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x7,x19
mul x21,x7,x17
msub x7,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x8,x19
mul x21,x8,x17
msub x8,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x9,x19
mul x21,x9,x17
msub x9,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x10,x19
mul x21,x10,x17
msub x10,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x11,x19
mul x21,x11,x17
msub x11,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x12,x19
mul x21,x12,x17
msub x12,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x13,x19
mul x21,x13,x17
msub x13,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x14,x19
mul x21,x14,x17
msub x14,x20,x28,x21
ldp x17,x19,[x22],#16
smulh x20,x15,x19
mul x21,x15,x17
msub x15,x20,x28,x21
smulh x16,x0,x27
msub x0,x16,x28,x0
st64b x0,[x24]
st64b x8,[x23]
add x24,x24,#128
subs x25,x25,#1
b.ne L__ntt60_8x_r16_gs_tw_loc_ls64_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_8x_r16_gs_tw_loc_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_tw_gen_fused_step_asm
_ntt60_tw_gen_fused_step_asm:
cbz x1,L_twgen54_ret
sub sp,sp,#48
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
lsr x22,x5,#1
neg x23,x22
movz x24,#0x8000,lsl #48
L_twgen54_lp:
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
b.ne L_twgen54_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
L_twgen54_ret:
ret
