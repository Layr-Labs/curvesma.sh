// Wave-6 V58-R8-4MUL Special: W=1 Untwisted R8_CT & R8_GS (4 muls), Pruned R8_CT, R8_TW_LOC.
.text
.p2align 4
.globl _ntt60_v58_6x_r8_ct_untw_ls64_asm
_ntt60_v58_6x_r8_ct_untw_ls64_asm:
cbz x1,L__ntt60_v58_6x_r8_ct_untw_ls64_asm_ret
cbz x5,L__ntt60_v58_6x_r8_ct_untw_ls64_asm_ret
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
mov x21,x2
mov x22,x3
lsl x16,x21,#3
add x19,x21,x21,lsl #1
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#400]
ldp x29,x30,[x4,#16]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
add x23,sp,#64
add x24,sp,#128
L__ntt60_v58_6x_r8_ct_untw_ls64_asm_grp:
str x20,[sp,#408]
ldr x27,[sp,#368]
L__ntt60_v58_6x_r8_ct_untw_ls64_asm_blk:
ld64b x0,[x20]
add x16,x20,x21,lsl #2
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
add x16,sp,#192
st64b x8,[x16]
add x16,x20,x21,lsl #1
ld64b x0,[x16]
add x16,x20,x19,lsl #1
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
add x16,sp,#448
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
st64b x8,[sp]
st64b x0,[x23]
add x16,x20,x21
ld64b x0,[x16]
add x16,x16,x21,lsl #2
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
st64b x0,[x24]
add x16,sp,#512
st64b x8,[x16]
add x16,x20,x19
ld64b x0,[x16]
add x16,x16,x21,lsl #2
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
add x16,sp,#576
st64b x8,[x16]
ld64b x8,[x24]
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
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
st64b x0,[x24]
ld64b x0,[sp]
sub x16,x0,x28,lsl #2
sub x0,x0,x8
add x8,x16,x8
sub x16,x1,x28,lsl #2
sub x1,x1,x9
add x9,x16,x9
sub x16,x2,x28,lsl #2
sub x2,x2,x10
add x10,x16,x10
sub x16,x3,x28,lsl #2
sub x3,x3,x11
add x11,x16,x11
sub x16,x4,x28,lsl #2
sub x4,x4,x12
add x12,x16,x12
sub x16,x5,x28,lsl #2
sub x5,x5,x13
add x13,x16,x13
sub x16,x6,x28,lsl #2
sub x6,x6,x14
add x14,x16,x14
sub x16,x7,x28,lsl #2
sub x7,x7,x15
add x15,x16,x15
st64b x8,[x20]
add x16,x20,x21,lsl #2
st64b x0,[x16]
ld64b x0,[x23]
ld64b x8,[x24]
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
add x16,x20,x21,lsl #1
st64b x0,[x16]
add x16,x20,x19,lsl #1
st64b x8,[x16]
add x16,sp,#512
ld64b x0,[x16]
add x16,sp,#576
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
ldp x25,x26,[sp,#416]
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
ldp x25,x26,[sp,#432]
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
st64b x8,[x23]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#448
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
st64b x8,[x24]
ld64b x8,[sp]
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
add x16,x16,x21,lsl #2
st64b x8,[x16]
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
add x16,x20,x19
st64b x0,[x16]
add x16,x16,x21,lsl #2
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L__ntt60_v58_6x_r8_ct_untw_ls64_asm_blk
ldr x20,[sp,#408]
ldr x16,[sp,#384]
add x20,x20,x16
add x22,x22,#128
ldr x16,[sp,#376]
subs x16,x16,#1
str x16,[sp,#376]
b.ne L__ntt60_v58_6x_r8_ct_untw_ls64_asm_grp
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L__ntt60_v58_6x_r8_ct_untw_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v58_5x_r8_ct_untw_ls64_asm
_ntt60_v58_5x_r8_ct_untw_ls64_asm:
cbz x1,L__ntt60_v58_5x_r8_ct_untw_ls64_asm_ret
cbz x5,L__ntt60_v58_5x_r8_ct_untw_ls64_asm_ret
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
mov x21,x2
mov x22,x3
lsl x16,x21,#3
add x19,x21,x21,lsl #1
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#400]
ldp x29,x30,[x4,#16]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
add x23,sp,#64
add x24,sp,#128
L__ntt60_v58_5x_r8_ct_untw_ls64_asm_grp:
str x20,[sp,#408]
ldr x27,[sp,#368]
L__ntt60_v58_5x_r8_ct_untw_ls64_asm_blk:
ld64b x0,[x20]
add x16,x20,x21,lsl #2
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
add x16,sp,#192
st64b x8,[x16]
add x16,x20,x21,lsl #1
ld64b x0,[x16]
add x16,x20,x19,lsl #1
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
add x16,sp,#448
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
ldr x25,[sp,#400]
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
st64b x8,[sp]
st64b x0,[x23]
add x16,x20,x21
ld64b x0,[x16]
add x16,x16,x21,lsl #2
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
st64b x0,[x24]
add x16,sp,#512
st64b x8,[x16]
add x16,x20,x19
ld64b x0,[x16]
add x16,x16,x21,lsl #2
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
add x16,sp,#576
st64b x8,[x16]
ld64b x8,[x24]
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
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
st64b x0,[x24]
ld64b x0,[sp]
sub x8,x8,x28,lsl #1
add x0,x0,x8
sub x8,x0,x8,lsl #1
sub x9,x9,x28,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
sub x10,x10,x28,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
sub x11,x11,x28,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
sub x12,x12,x28,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
sub x13,x13,x28,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
sub x14,x14,x28,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
sub x15,x15,x28,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x0,[x20]
add x16,x20,x21,lsl #2
st64b x8,[x16]
ld64b x0,[x23]
ld64b x8,[x24]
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
add x16,x20,x21,lsl #1
st64b x0,[x16]
add x16,x20,x19,lsl #1
st64b x8,[x16]
add x16,sp,#512
ld64b x0,[x16]
add x16,sp,#576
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
ldp x25,x26,[sp,#416]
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
ldp x25,x26,[sp,#432]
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
st64b x8,[x23]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#448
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
st64b x8,[x24]
ld64b x8,[sp]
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
add x16,x16,x21,lsl #2
st64b x8,[x16]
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
add x16,x20,x19
st64b x0,[x16]
add x16,x16,x21,lsl #2
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L__ntt60_v58_5x_r8_ct_untw_ls64_asm_blk
ldr x20,[sp,#408]
ldr x16,[sp,#384]
add x20,x20,x16
add x22,x22,#128
ldr x16,[sp,#376]
subs x16,x16,#1
str x16,[sp,#376]
b.ne L__ntt60_v58_5x_r8_ct_untw_ls64_asm_grp
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L__ntt60_v58_5x_r8_ct_untw_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v58_6x_r8_gs_untw_ls64_asm
_ntt60_v58_6x_r8_gs_untw_ls64_asm:
cbz x1,L__ntt60_v58_6x_r8_gs_untw_ls64_asm_ret
cbz x5,L__ntt60_v58_6x_r8_gs_untw_ls64_asm_ret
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
mov x21,x2
mov x22,x3
lsl x16,x21,#3
add x19,x21,x21,lsl #1
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#400]
ldp x29,x30,[x4,#16]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
add x23,sp,#64
add x24,sp,#128
L__ntt60_v58_6x_r8_gs_untw_ls64_asm_grp:
str x20,[sp,#408]
ldr x27,[sp,#368]
L__ntt60_v58_6x_r8_gs_untw_ls64_asm_blk:
ld64b x0,[x20]
add x16,x20,x21,lsl #2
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
add x16,sp,#192
st64b x8,[x16]
add x16,x20,x21,lsl #1
ld64b x0,[x16]
add x16,x20,x19,lsl #1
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
add x16,sp,#448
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
st64b x8,[sp]
st64b x0,[x23]
add x16,x20,x21
ld64b x0,[x16]
add x16,x16,x21,lsl #2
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
st64b x0,[x24]
add x16,sp,#512
st64b x8,[x16]
add x16,x20,x19
ld64b x0,[x16]
add x16,x16,x21,lsl #2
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
add x16,sp,#576
st64b x8,[x16]
ld64b x8,[x24]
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
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
st64b x0,[x24]
ld64b x0,[sp]
sub x16,x0,x28,lsl #2
sub x0,x0,x8
add x8,x16,x8
sub x16,x1,x28,lsl #2
sub x1,x1,x9
add x9,x16,x9
sub x16,x2,x28,lsl #2
sub x2,x2,x10
add x10,x16,x10
sub x16,x3,x28,lsl #2
sub x3,x3,x11
add x11,x16,x11
sub x16,x4,x28,lsl #2
sub x4,x4,x12
add x12,x16,x12
sub x16,x5,x28,lsl #2
sub x5,x5,x13
add x13,x16,x13
sub x16,x6,x28,lsl #2
sub x6,x6,x14
add x14,x16,x14
sub x16,x7,x28,lsl #2
sub x7,x7,x15
add x15,x16,x15
st64b x8,[x20]
add x16,x20,x21,lsl #2
st64b x0,[x16]
ld64b x0,[x23]
ld64b x8,[x24]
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
add x16,x20,x21,lsl #1
st64b x0,[x16]
add x16,x20,x19,lsl #1
st64b x8,[x16]
add x16,sp,#512
ld64b x0,[x16]
add x16,sp,#576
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
ldp x25,x26,[sp,#416]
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
ldp x25,x26,[sp,#432]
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
st64b x8,[x23]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#448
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
st64b x8,[x24]
ld64b x8,[sp]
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
add x16,x16,x21,lsl #2
st64b x8,[x16]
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
add x16,x20,x19
st64b x0,[x16]
add x16,x16,x21,lsl #2
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L__ntt60_v58_6x_r8_gs_untw_ls64_asm_blk
ldr x20,[sp,#408]
ldr x16,[sp,#384]
add x20,x20,x16
add x22,x22,#128
ldr x16,[sp,#376]
subs x16,x16,#1
str x16,[sp,#376]
b.ne L__ntt60_v58_6x_r8_gs_untw_ls64_asm_grp
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L__ntt60_v58_6x_r8_gs_untw_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v58_5x_r8_gs_untw_ls64_asm
_ntt60_v58_5x_r8_gs_untw_ls64_asm:
cbz x1,L__ntt60_v58_5x_r8_gs_untw_ls64_asm_ret
cbz x5,L__ntt60_v58_5x_r8_gs_untw_ls64_asm_ret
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
mov x21,x2
mov x22,x3
lsl x16,x21,#3
add x19,x21,x21,lsl #1
str x16,[sp,#384]
ldp x28,x16,[x4,#0]
str x16,[sp,#400]
ldp x29,x30,[x4,#16]
ldp x16,x17,[x4,#32]
stp x16,x17,[sp,#416]
ldp x16,x17,[x4,#48]
stp x16,x17,[sp,#432]
add x23,sp,#64
add x24,sp,#128
L__ntt60_v58_5x_r8_gs_untw_ls64_asm_grp:
str x20,[sp,#408]
ldr x27,[sp,#368]
L__ntt60_v58_5x_r8_gs_untw_ls64_asm_blk:
ld64b x0,[x20]
add x16,x20,x21,lsl #2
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
add x16,sp,#192
st64b x8,[x16]
add x16,x20,x21,lsl #1
ld64b x0,[x16]
add x16,x20,x19,lsl #1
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
add x16,sp,#448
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
ldr x25,[sp,#400]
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
st64b x8,[sp]
st64b x0,[x23]
add x16,x20,x21
ld64b x0,[x16]
add x16,x16,x21,lsl #2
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
st64b x0,[x24]
add x16,sp,#512
st64b x8,[x16]
add x16,x20,x19
ld64b x0,[x16]
add x16,x16,x21,lsl #2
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
add x16,sp,#576
st64b x8,[x16]
ld64b x8,[x24]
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
smulh x16,x0,x30
mul x17,x0,x29
msub x0,x16,x28,x17
smulh x16,x1,x30
mul x17,x1,x29
msub x1,x16,x28,x17
smulh x16,x2,x30
mul x17,x2,x29
msub x2,x16,x28,x17
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x4,x30
mul x17,x4,x29
msub x4,x16,x28,x17
smulh x16,x5,x30
mul x17,x5,x29
msub x5,x16,x28,x17
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
smulh x16,x7,x30
mul x17,x7,x29
msub x7,x16,x28,x17
st64b x0,[x24]
ld64b x0,[sp]
sub x8,x8,x28,lsl #1
add x0,x0,x8
sub x8,x0,x8,lsl #1
sub x9,x9,x28,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
sub x10,x10,x28,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
sub x11,x11,x28,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
sub x12,x12,x28,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
sub x13,x13,x28,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
sub x14,x14,x28,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
sub x15,x15,x28,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x0,[x20]
add x16,x20,x21,lsl #2
st64b x8,[x16]
ld64b x0,[x23]
ld64b x8,[x24]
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
add x16,x20,x21,lsl #1
st64b x0,[x16]
add x16,x20,x19,lsl #1
st64b x8,[x16]
add x16,sp,#512
ld64b x0,[x16]
add x16,sp,#576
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
ldp x25,x26,[sp,#416]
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
ldp x25,x26,[sp,#432]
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
st64b x8,[x23]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#448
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
st64b x8,[x24]
ld64b x8,[sp]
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
add x16,x16,x21,lsl #2
st64b x8,[x16]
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
add x16,x20,x19
st64b x0,[x16]
add x16,x16,x21,lsl #2
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L__ntt60_v58_5x_r8_gs_untw_ls64_asm_blk
ldr x20,[sp,#408]
ldr x16,[sp,#384]
add x20,x20,x16
add x22,x22,#128
ldr x16,[sp,#376]
subs x16,x16,#1
str x16,[sp,#376]
b.ne L__ntt60_v58_5x_r8_gs_untw_ls64_asm_grp
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L__ntt60_v58_5x_r8_gs_untw_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v58_r8_ct_pruned_ls64_asm
_ntt60_v58_r8_ct_pruned_ls64_asm:
cbz x1,L__ntt60_v58_r8_ct_pruned_ls64_asm_ret
mov x9,sp
sub x10,x9,#512
and sp,x10,#-64
stp x19,x20,[sp,#320]
stp x21,x22,[sp,#336]
stp x23,x24,[sp,#352]
stp x25,x26,[sp,#368]
stp x27,x28,[sp,#384]
stp x29,x30,[sp,#400]
str x9,[sp,#416]
mov x20,x0
mov x27,x1
mov x21,x2
mov x22,x3
add x19,x21,x21,lsl #1
ldp x28,x25,[x22,#0]
ldp x29,x30,[x22,#16]
add x23,sp,#64
add x24,sp,#128
L__ntt60_v58_r8_ct_pruned_ls64_asm_blk:
ld64b x0,[x20]
add x16,x20,x21,lsl #1
ld64b x8,[x16]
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
add x16,sp,#192
st64b x0,[x16]
st64b x8,[x23]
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
ld64b x8,[x23]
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
add x16,sp,#256
st64b x8,[x16]
add x16,x20,x21
ld64b x0,[x16]
add x16,x20,x19
ld64b x8,[x16]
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
st64b x0,[x23]
add x16,sp,#448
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
st64b x8,[x20]
add x16,x20,x21,lsl #2
st64b x0,[x16]
add x16,sp,#448
ld64b x8,[x16]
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
ld64b x0,[x24]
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
add x16,x20,x21,lsl #1
st64b x0,[x16]
add x16,x20,x19,lsl #1
st64b x8,[x16]
ld64b x0,[x23]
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
add x16,sp,#448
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
ldr x25,[x22,#8]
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
st64b x8,[x23]
add x16,sp,#192
ld64b x0,[x16]
add x16,sp,#256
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
st64b x8,[x24]
ld64b x8,[sp]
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
add x16,x16,x21,lsl #2
st64b x8,[x16]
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
add x16,x20,x19
st64b x0,[x16]
add x16,x16,x21,lsl #2
st64b x8,[x16]
add x20,x20,#64
subs x27,x27,#1
b.ne L__ntt60_v58_r8_ct_pruned_ls64_asm_blk
ldr x9,[sp,#416]
ldp x19,x20,[sp,#320]
ldp x21,x22,[sp,#336]
ldp x23,x24,[sp,#352]
ldp x25,x26,[sp,#368]
ldp x27,x28,[sp,#384]
ldp x29,x30,[sp,#400]
mov sp,x9
L__ntt60_v58_r8_ct_pruned_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v58_6x_r8_ct_tw_loc_ls64_asm
_ntt60_v58_6x_r8_ct_tw_loc_ls64_asm:
cbz x1,L__ntt60_v58_6x_r8_ct_tw_loc_ls64_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x21,x1
mov x22,x3
ldp x28,x19,[x2,#0]
ldp x29,x30,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_v58_6x_r8_ct_tw_loc_ls64_asm_lp:
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
sub x16,x0,x28,lsl #2
sub x8,x0,x1
add x0,x16,x1
add x2,x2,x3
sub x9,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x4,x5
sub x5,x4,x5
add x3,x6,x7
sub x7,x6,x7
mov x4,x8
mov x6,x9
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne L__ntt60_v58_6x_r8_ct_tw_loc_ls64_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_v58_6x_r8_ct_tw_loc_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v58_6x_r8_gs_tw_loc_ls64_asm
_ntt60_v58_6x_r8_gs_tw_loc_ls64_asm:
cbz x1,L__ntt60_v58_6x_r8_gs_tw_loc_ls64_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x21,x1
mov x22,x3
ldp x28,x19,[x2,#0]
ldp x29,x30,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_v58_6x_r8_gs_tw_loc_ls64_asm_lp:
ld64b x0,[x20]
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x0,x19
msub x0,x16,x28,x0
add x0,x0,x1
sub x8,x0,x1,lsl #1
add x2,x2,x3
sub x9,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x4,x5
sub x5,x4,x5
add x3,x6,x7
sub x7,x6,x7
mov x4,x8
mov x6,x9
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne L__ntt60_v58_6x_r8_gs_tw_loc_ls64_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_v58_6x_r8_gs_tw_loc_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v58_5x_r8_ct_tw_loc_ls64_asm
_ntt60_v58_5x_r8_ct_tw_loc_ls64_asm:
cbz x1,L__ntt60_v58_5x_r8_ct_tw_loc_ls64_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x21,x1
mov x22,x3
ldp x28,x19,[x2,#0]
ldp x29,x30,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_v58_5x_r8_ct_tw_loc_ls64_asm_lp:
ld64b x0,[x20]
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x1,x1,x28,lsl #1
add x0,x0,x1
sub x8,x0,x1,lsl #1
add x2,x2,x3
sub x9,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x4,x5
sub x5,x4,x5
add x3,x6,x7
sub x7,x6,x7
mov x4,x8
mov x6,x9
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne L__ntt60_v58_5x_r8_ct_tw_loc_ls64_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_v58_5x_r8_ct_tw_loc_ls64_asm_ret:
ret
.p2align 4
.globl _ntt60_v58_5x_r8_gs_tw_loc_ls64_asm
_ntt60_v58_5x_r8_gs_tw_loc_ls64_asm:
cbz x1,L__ntt60_v58_5x_r8_gs_tw_loc_ls64_asm_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x20,x0
mov x21,x1
mov x22,x3
ldp x28,x19,[x2,#0]
ldp x29,x30,[x2,#16]
ldp x23,x24,[x2,#32]
ldp x25,x26,[x2,#48]
L__ntt60_v58_5x_r8_gs_tw_loc_ls64_asm_lp:
ld64b x0,[x20]
add x0,x0,x4
sub x4,x0,x4,lsl #1
add x1,x1,x5
sub x5,x1,x5,lsl #1
add x2,x2,x6
sub x6,x2,x6,lsl #1
add x3,x3,x7
sub x7,x3,x7,lsl #1
add x0,x0,x2
sub x2,x0,x2,lsl #1
add x1,x1,x3
sub x3,x1,x3,lsl #1
smulh x16,x3,x30
mul x17,x3,x29
msub x3,x16,x28,x17
smulh x16,x0,x19
msub x0,x16,x28,x0
sub x1,x1,x28,lsl #1
add x0,x0,x1
sub x8,x0,x1,lsl #1
add x2,x2,x3
sub x9,x2,x3,lsl #1
smulh x16,x6,x30
mul x17,x6,x29
msub x6,x16,x28,x17
add x5,x5,x7
sub x7,x5,x7,lsl #1
smulh x16,x5,x24
mul x17,x5,x23
msub x5,x16,x28,x17
smulh x16,x7,x26
mul x17,x7,x25
msub x7,x16,x28,x17
add x4,x4,x6
sub x6,x4,x6,lsl #1
add x5,x5,x7
sub x7,x5,x7,lsl #1
add x1,x4,x5
sub x5,x4,x5
add x3,x6,x7
sub x7,x6,x7
mov x4,x8
mov x6,x9
smulh x16,x0,x19
msub x0,x16,x28,x0
ld64b x8,[x22]
smulh x16,x4,x9
mul x17,x4,x8
msub x4,x16,x28,x17
smulh x16,x2,x11
mul x17,x2,x10
msub x2,x16,x28,x17
smulh x16,x6,x13
mul x17,x6,x12
msub x6,x16,x28,x17
smulh x16,x1,x15
mul x17,x1,x14
msub x1,x16,x28,x17
add x22,x22,#64
ld64b x8,[x22]
smulh x16,x5,x9
mul x17,x5,x8
msub x5,x16,x28,x17
smulh x16,x3,x11
mul x17,x3,x10
msub x3,x16,x28,x17
smulh x16,x7,x13
mul x17,x7,x12
msub x7,x16,x28,x17
add x22,x22,#64
st64b x0,[x20]
add x20,x20,#64
subs x21,x21,#1
b.ne L__ntt60_v58_5x_r8_gs_tw_loc_ls64_asm_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L__ntt60_v58_5x_r8_gs_tw_loc_ls64_asm_ret:
ret
