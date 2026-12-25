// bls-v58-stacked: R4_CT_8x & R4_GS_TW for o2=14 (R4+4*R8), 0-ULP tw_gen, 0-ls64 DFT_12, & base CRT14.
.text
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
.p2align 4
.globl _ntt61_dft12_ls64_asm
_ntt61_dft12_ls64_asm:
cbz x1,L_d12_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x12,x0
mov x13,x1
mov x14,x2
ldp x28,x27,[x14,#0]
ldp x21,x22,[x14,#16]
ldp x23,x24,[x14,#32]
ldp x25,x26,[x14,#48]
L_d12_loop:
ldp x0,x1,[x12,#0]
ldp x2,x3,[x12,#16]
ldp x4,x5,[x12,#32]
ldp x6,x7,[x12,#48]
ldp x8,x9,[x12,#64]
ldp x10,x11,[x12,#80]
add x16,x4,x8
sub x17,x4,x8
add x19,x0,x16
smulh x20,x16,x22
mul x29,x16,x21
msub x16,x20,x28,x29
add x16,x0,x16
smulh x20,x17,x24
mul x29,x17,x23
msub x17,x20,x28,x29
add x4,x16,x17
sub x8,x16,x17
smulh x20,x19,x27
msub x0,x20,x28,x19
smulh x20,x4,x27
msub x4,x20,x28,x4
smulh x20,x8,x27
msub x8,x20,x28,x8
add x16,x1,x5
sub x17,x1,x5
add x19,x9,x16
smulh x20,x16,x22
mul x29,x16,x21
msub x16,x20,x28,x29
add x16,x9,x16
smulh x20,x17,x24
mul x29,x17,x23
msub x17,x20,x28,x29
add x1,x16,x17
sub x5,x16,x17
smulh x20,x19,x27
msub x9,x20,x28,x19
smulh x20,x1,x27
msub x1,x20,x28,x1
smulh x20,x5,x27
msub x5,x20,x28,x5
add x16,x10,x2
sub x17,x10,x2
add x19,x6,x16
smulh x20,x16,x22
mul x29,x16,x21
msub x16,x20,x28,x29
add x16,x6,x16
smulh x20,x17,x24
mul x29,x17,x23
msub x17,x20,x28,x29
add x10,x16,x17
sub x2,x16,x17
smulh x20,x19,x27
msub x6,x20,x28,x19
smulh x20,x10,x27
msub x10,x20,x28,x10
smulh x20,x2,x27
msub x2,x20,x28,x2
add x16,x7,x11
sub x17,x7,x11
add x19,x3,x16
smulh x20,x16,x22
mul x29,x16,x21
msub x16,x20,x28,x29
add x16,x3,x16
smulh x20,x17,x24
mul x29,x17,x23
msub x17,x20,x28,x29
add x7,x16,x17
sub x11,x16,x17
smulh x20,x19,x27
msub x3,x20,x28,x19
smulh x20,x7,x27
msub x7,x20,x28,x7
smulh x20,x11,x27
msub x11,x20,x28,x11
mov x29,x25
mov x30,x26
add x16,x0,x6
sub x17,x0,x6
sub x16,x16,x28
add x19,x9,x3
sub x20,x9,x3
sub x19,x19,x28
smulh x0,x20,x30
mul x6,x20,x29
msub x20,x0,x28,x6
add x0,x16,x19
sub x6,x16,x19
add x9,x17,x20
sub x3,x17,x20
add x16,x4,x10
sub x17,x4,x10
sub x16,x16,x28
add x19,x1,x7
sub x20,x1,x7
sub x19,x19,x28
smulh x4,x20,x30
mul x10,x20,x29
msub x20,x4,x28,x10
add x4,x16,x19
sub x10,x16,x19
add x1,x17,x20
sub x7,x17,x20
add x16,x8,x2
sub x17,x8,x2
sub x16,x16,x28
add x19,x5,x11
sub x20,x5,x11
sub x19,x19,x28
smulh x8,x20,x30
mul x2,x20,x29
msub x20,x8,x28,x2
add x8,x16,x19
sub x2,x16,x19
add x5,x17,x20
sub x11,x17,x20
stp x0,x1,[x12,#0]
stp x2,x3,[x12,#16]
stp x4,x5,[x12,#32]
stp x6,x7,[x12,#48]
stp x8,x9,[x12,#64]
stp x10,x11,[x12,#80]
add x12,x12,#96
subs x13,x13,#1
b.ne L_d12_loop
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L_d12_ret:
ret
.p2align 4
.globl _explicit_crt14_modp_ls64_asm
_explicit_crt14_modp_ls64_asm:
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x27,x0
mov x28,x3
mov x19,xzr
mov x20,xzr
mov x21,xzr
mov x22,xzr
mov x23,xzr
mov x24,xzr
mov x25,xzr
mov x26,xzr
mov x29,#14
L_crt14_loop:
ldr x4,[x1],#8
ldp x5,x6,[x2,#0]
ldp x7,x8,[x2,#16]
ldr x9,[x2,#32]
smulh x10,x4,x7
mul x11,x4,x6
msub x4,x10,x5,x11
sub x10,x4,x5
cmp x4,x9
csel x4,x10,x4,gt
smulh x10,x4,x8
add x26,x26,x10
add x11,x2,#40
add x12,x2,#88
neg x10,x4
cmp x4,#0
csel x4,x10,x4,lt
csel x11,x12,x11,lt
ldp x6,x7,[x11,#0]
ldp x8,x9,[x11,#16]
ldp x12,x13,[x11,#32]
mul x14,x4,x6
mul x15,x4,x7
mul x16,x4,x8
mul x17,x4,x9
mul x0,x4,x12
mul x30,x4,x13
adds x19,x19,x14
adcs x20,x20,x15
adcs x21,x21,x16
adcs x22,x22,x17
adcs x23,x23,x0
adcs x24,x24,x30
adc x25,x25,xzr
umulh x14,x4,x6
umulh x15,x4,x7
umulh x16,x4,x8
umulh x17,x4,x9
umulh x0,x4,x12
umulh x30,x4,x13
adds x20,x20,x14
adcs x21,x21,x15
adcs x22,x22,x16
adcs x23,x23,x17
adcs x24,x24,x0
adc x25,x25,x30
add x2,x2,#144
subs x29,x29,#1
b.ne L_crt14_loop
movz x10,#1,lsl #48
lsl x10,x10,#7
add x26,x26,x10
asr x26,x26,#56
add x11,x28,#104
add x12,x28,#56
neg x10,x26
cmp x26,#0
csel x4,x10,x26,lt
csel x11,x12,x11,lt
ldp x6,x7,[x11,#0]
ldp x8,x9,[x11,#16]
ldp x12,x13,[x11,#32]
mul x14,x4,x6
mul x15,x4,x7
mul x16,x4,x8
mul x17,x4,x9
mul x0,x4,x12
mul x30,x4,x13
adds x19,x19,x14
adcs x20,x20,x15
adcs x21,x21,x16
adcs x22,x22,x17
adcs x23,x23,x0
adcs x24,x24,x30
adc x25,x25,xzr
umulh x14,x4,x6
umulh x15,x4,x7
umulh x16,x4,x8
umulh x17,x4,x9
umulh x0,x4,x12
umulh x30,x4,x13
adds x20,x20,x14
adcs x21,x21,x15
adcs x22,x22,x16
adcs x23,x23,x17
adcs x24,x24,x0
adc x25,x25,x30
ldr x5,[x28,#48]
mul x4,x19,x5
ldp x6,x7,[x28,#0]
ldp x8,x9,[x28,#16]
ldp x12,x13,[x28,#32]
mul x14,x4,x6
mul x15,x4,x7
mul x16,x4,x8
mul x17,x4,x9
mul x0,x4,x12
mul x30,x4,x13
adds xzr,x19,x14
adcs x20,x20,x15
adcs x21,x21,x16
adcs x22,x22,x17
adcs x23,x23,x0
adcs x24,x24,x30
adc x25,x25,xzr
umulh x14,x4,x6
umulh x15,x4,x7
umulh x16,x4,x8
umulh x17,x4,x9
umulh x0,x4,x12
umulh x30,x4,x13
adds x20,x20,x14
adcs x21,x21,x15
adcs x22,x22,x16
adcs x23,x23,x17
adcs x24,x24,x0
adc x25,x25,x30
subs x14,x20,x6
sbcs x15,x21,x7
sbcs x16,x22,x8
sbcs x17,x23,x9
sbcs x0,x24,x12
sbcs x30,x25,x13
csel x20,x14,x20,hs
csel x21,x15,x21,hs
csel x22,x16,x22,hs
csel x23,x17,x23,hs
csel x24,x0,x24,hs
csel x25,x30,x25,hs
stp x20,x21,[x27,#0]
stp x22,x23,[x27,#16]
stp x24,x25,[x27,#32]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
ret
