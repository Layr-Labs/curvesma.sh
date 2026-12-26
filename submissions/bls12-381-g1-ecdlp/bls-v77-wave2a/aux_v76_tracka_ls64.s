// V76-Ultra Track A Chain-Hash, ldrb H(2) Routing & Exact 10-Prime 53-Ir CMQ10 Table Builder (+ls64).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.p2align 4
.globl _chain_hash_probe_insert_v65_tracka_asm
_chain_hash_probe_insert_v65_tracka_asm:
cbz x1,L_chta_ret
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
ldr x19,[x4,#0]
ldr x20,[x6,#0]
ldp x24,x25,[x7,#0]
ldp x26,x27,[x7,#16]
sub x23,x19,#1
add x23,x3,x23,lsl #4
L_chta_rec:
ldp x8,x9,[x0],#32
ldr x10,[x0,#-16]
extr x28,x9,x8,#39
extr x29,x10,x9,#39
ubfx x29,x29,#0,#63
ubfx x30,x8,#32,#7
mul x11,x28,x25
madd x11,x29,x26,x11
madd x11,x30,x27,x11
lsr x11,x11,#7
and x11,x11,x24
ubfx x12,x29,#15,#48
ldr x13,[x2,x11,lsl #3]
cbnz x13,L_chta_walk_init
stp xzr,x12,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
subs x1,x1,#1
b.ne L_chta_rec
b L_chta_done
L_chta_walk_init:
mov x14,x13
L_chta_walk:
sub x15,x13,#1
add x15,x3,x15,lsl #4
ldp x16,x17,[x15,#0]
cmp x17,x12
b.ne L_chta_next
add x22,x5,x20,lsl #4
stp x13,x19,[x22,#0]
add x20,x20,#1
L_chta_next:
mov x13,x16
cbnz x13,L_chta_walk
stp x14,x12,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
subs x1,x1,#1
b.ne L_chta_rec
L_chta_done:
str x19,[x4,#0]
str x20,[x6,#0]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L_chta_ret:
ret
.p2align 4
.globl _chain_hash_tag165_cmp_v65_asm
_chain_hash_tag165_cmp_v65_asm:
ldp x4,x5,[x0,#0]
ldp x6,x7,[x1,#0]
eor x8,x4,x6
eor x9,x5,x7
orr x8,x8,x9
cbnz x8,L_t165_no
ldp x4,x5,[x0,#16]
ldp x6,x7,[x1,#16]
ubfx x8,x4,#0,#36
ubfx x9,x6,#0,#36
cmp x8,x9
b.ne L_t165_no
extr x10,x5,x4,#36
lsr x11,x5,#36
extr x12,x7,x6,#36
lsr x13,x7,#36
stp x10,x11,[x2,#0]
stp x12,x13,[x2,#16]
mov x0,#1
ret
L_t165_no:
mov x0,#0
ret
.p2align 4
.globl _part_32b_h2_2pass_p0_v65_asm
_part_32b_h2_2pass_p0_v65_asm:
cbz x1,L_p0_ret
mov x5,x0
lsr x6,x1,#4
cbz x6,L_p0_htc
L_p0_h16:
ldrb w7,[x5,#0]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#32]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#64]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#96]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#128]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#160]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#192]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#224]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#256]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#288]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#320]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#352]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#384]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#416]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#448]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#480]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
add x5,x5,#512
subs x6,x6,#1
b.ne L_p0_h16
L_p0_htc:
and x6,x1,#15
cbz x6,L_p0_sc
L_p0_ht:
ldr x7,[x5],#32
and x7,x7,#0xff
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L_p0_ht
L_p0_sc:
lsr x6,x1,#4
cbz x6,L_p0_stc
and x4,x0,#63
cbnz x4,L_p0_sfb
L_p0_s16:
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xff
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
and x4,x12,#0xff
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xff
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
and x4,x12,#0xff
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xff
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
and x4,x12,#0xff
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xff
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
and x4,x12,#0xff
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xff
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
and x4,x12,#0xff
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xff
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
and x4,x12,#0xff
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xff
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
and x4,x12,#0xff
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xff
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
and x4,x12,#0xff
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
subs x6,x6,#1
b.ne L_p0_s16
L_p0_stc:
and x6,x1,#15
cbz x6,L_p0_ret
b L_p0_st
L_p0_sfb:
mov x6,x1
L_p0_st:
ldp x7,x8,[x0],#32
ldp x9,x10,[x0,#-16]
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L_p0_st
L_p0_ret:
ret
.p2align 4
.globl _part_32b_h2_2pass_p1_v65_asm
_part_32b_h2_2pass_p1_v65_asm:
cbz x1,L_p1_ret
mov x5,x0
lsr x6,x1,#4
cbz x6,L_p1_htc
L_p1_h16:
ldrb w7,[x5,#1]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#33]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#65]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#97]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#129]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#161]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#193]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#225]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#257]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#289]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#321]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#353]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#385]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#417]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#449]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#481]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
add x5,x5,#512
subs x6,x6,#1
b.ne L_p1_h16
L_p1_htc:
and x6,x1,#15
cbz x6,L_p1_sc
L_p1_ht:
ldr x7,[x5],#32
ubfx x7,x7,#8,#8
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L_p1_ht
L_p1_sc:
lsr x6,x1,#4
cbz x6,L_p1_stc
and x4,x0,#63
cbnz x4,L_p1_sfb
L_p1_s16:
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#8,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
subs x6,x6,#1
b.ne L_p1_s16
L_p1_stc:
and x6,x1,#15
cbz x6,L_p1_ret
b L_p1_st
L_p1_sfb:
mov x6,x1
L_p1_st:
ldp x7,x8,[x0],#32
ldp x9,x10,[x0,#-16]
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L_p1_st
L_p1_ret:
ret
.p2align 4
.globl _part_32b_h2_2pass_p2_v65_asm
_part_32b_h2_2pass_p2_v65_asm:
cbz x1,L_p2_ret
mov x5,x0
lsr x6,x1,#4
cbz x6,L_p2_htc
L_p2_h16:
ldrb w7,[x5,#2]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#34]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#66]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#98]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#130]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#162]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#194]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#226]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#258]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#290]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#322]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#354]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#386]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#418]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#450]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#482]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
add x5,x5,#512
subs x6,x6,#1
b.ne L_p2_h16
L_p2_htc:
and x6,x1,#15
cbz x6,L_p2_sc
L_p2_ht:
ldr x7,[x5],#32
ubfx x7,x7,#16,#8
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L_p2_ht
L_p2_sc:
lsr x6,x1,#4
cbz x6,L_p2_stc
and x4,x0,#63
cbnz x4,L_p2_sfb
L_p2_s16:
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#16,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
subs x6,x6,#1
b.ne L_p2_s16
L_p2_stc:
and x6,x1,#15
cbz x6,L_p2_ret
b L_p2_st
L_p2_sfb:
mov x6,x1
L_p2_st:
ldp x7,x8,[x0],#32
ldp x9,x10,[x0,#-16]
ubfx x11,x7,#16,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L_p2_st
L_p2_ret:
ret
.p2align 4
.globl _part_32b_h2_2pass_p3_v65_asm
_part_32b_h2_2pass_p3_v65_asm:
cbz x1,L_p3_ret
mov x5,x0
lsr x6,x1,#4
cbz x6,L_p3_htc
L_p3_h16:
ldrb w7,[x5,#3]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#35]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#67]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#99]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#131]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#163]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#195]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#227]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#259]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#291]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#323]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#355]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#387]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#419]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#451]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
ldrb w7,[x5,#483]
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
add x5,x5,#512
subs x6,x6,#1
b.ne L_p3_h16
L_p3_htc:
and x6,x1,#15
cbz x6,L_p3_sc
L_p3_ht:
ldr x7,[x5],#32
ubfx x7,x7,#24,#8
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L_p3_ht
L_p3_sc:
lsr x6,x1,#4
cbz x6,L_p3_stc
and x4,x0,#63
cbnz x4,L_p3_sfb
L_p3_s16:
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x3,x4,lsl #3]
ubfx x4,x12,#24,#8
ldr x5,[x3,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x3,x4,lsl #3]
subs x6,x6,#1
b.ne L_p3_s16
L_p3_stc:
and x6,x1,#15
cbz x6,L_p3_ret
b L_p3_st
L_p3_sfb:
mov x6,x1
L_p3_st:
ldp x7,x8,[x0],#32
ldp x9,x10,[x0,#-16]
ubfx x11,x7,#24,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#32
stp x9,x10,[x12,#-16]
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L_p3_st
L_p3_ret:
ret
.p2align 4
.globl _part_comb_req16_h2_p0_v65_asm
_part_comb_req16_h2_p0_v65_asm:
cbz x1,L__part_comb_req16_h2_p0_v65_asm_ret
mov x5,x0
mov x6,x1
L__part_comb_req16_h2_p0_v65_asm_h:
ldr x7,[x5],#16
and x7,x7,#0xff
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L__part_comb_req16_h2_p0_v65_asm_h
mov x6,x1
L__part_comb_req16_h2_p0_v65_asm_s:
ldp x7,x8,[x0],#16
and x11,x7,#0xff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#16
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L__part_comb_req16_h2_p0_v65_asm_s
L__part_comb_req16_h2_p0_v65_asm_ret:
ret
.p2align 4
.globl _part_comb_req16_h2_p1_v65_asm
_part_comb_req16_h2_p1_v65_asm:
cbz x1,L__part_comb_req16_h2_p1_v65_asm_ret
mov x5,x0
mov x6,x1
L__part_comb_req16_h2_p1_v65_asm_h:
ldr x7,[x5],#16
ubfx x7,x7,#8,#8
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L__part_comb_req16_h2_p1_v65_asm_h
mov x6,x1
L__part_comb_req16_h2_p1_v65_asm_s:
ldp x7,x8,[x0],#16
ubfx x11,x7,#8,#8
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#16
str x12,[x3,x11,lsl #3]
subs x6,x6,#1
b.ne L__part_comb_req16_h2_p1_v65_asm_s
L__part_comb_req16_h2_p1_v65_asm_ret:
ret
.p2align 4
.globl _v65_ch_zero64_ls64_asm
_v65_ch_zero64_ls64_asm:
cbz x1,L_v65_z64_ret
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x7,#0
mov x8,#0
mov x9,#0
and x16,x1,#3
lsr x1,x1,#2
cbz x1,L_v65_z64_tchk
L_v65_z64_u4:
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
subs x1,x1,#1
b.ne L_v65_z64_u4
L_v65_z64_tchk:
cbz x16,L_v65_z64_ret
L_v65_z64_t1:
st64b x2,[x0]
add x0,x0,#64
subs x16,x16,#1
b.ne L_v65_z64_t1
L_v65_z64_ret:
ret
.p2align 4
.globl _v69_kcm_glue_768b_ls64_asm
_v69_kcm_glue_768b_ls64_asm:
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x2,[x1]
st64b x2,[x0]
ret
.p2align 4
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
.p2align 4
.globl _v69_comb_loc_load1152_unpack768_ls64_asm
_v69_comb_loc_load1152_unpack768_ls64_asm:
lsl x16,x2,#10
add x16,x16,x2,lsl #7
add x1,x1,x16
mov x14,#0
mov x15,#0
mov x17,#6
L_v69_cl1152_lp:
ldp x8,x9,[x1,#0]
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
add x1,x1,#192
subs x17,x17,#1
b.ne L_v69_cl1152_lp
ret
.p2align 4
.globl _hash_p64_k18_asm
_hash_p64_k18_asm:
mov x2,#59
ldr x4,[x1,#0]
mov x3,#8
L_hk18_pair:
ldp x9,x10,[x1,#8]
add x1,x1,#16
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x8,x6,x2
adds x5,x5,x7
adc x8,x8,xzr
adds x5,x5,x9
adc x8,x8,xzr
mul x8,x8,x2
adds x4,x5,x8
csel x7,x2,xzr,hs
add x4,x4,x7
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x8,x6,x2
adds x5,x5,x7
adc x8,x8,xzr
adds x5,x5,x10
adc x8,x8,xzr
mul x8,x8,x2
adds x4,x5,x8
csel x7,x2,xzr,hs
add x4,x4,x7
subs x3,x3,#1
b.ne L_hk18_pair
ldr x9,[x1,#8]
mul x5,x4,x0
umulh x6,x4,x0
mul x7,x6,x2
umulh x8,x6,x2
adds x5,x5,x7
adc x8,x8,xzr
adds x5,x5,x9
adc x8,x8,xzr
mul x8,x8,x2
adds x4,x5,x8
csel x7,x2,xzr,hs
add x4,x4,x7
adds x5,x4,x2
csel x0,x5,x4,hs
ret
.p2align 4
.globl _tbld_cmq10_128r_fill_ls64_asm
_tbld_cmq10_128r_fill_ls64_asm:
cbz x1,L_tbld_cmq10_ret
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
str x2,[sp,#96]
mov x24,x0
mov x25,x1
mov x17,x2
mov x16,x3
mov x26,x4
ldp x19,x20,[x17,#64]
ldp x21,x22,[x16,#64]
ldp x23,x28,[x26,#128]
ldp x29,x30,[x26,#144]
ld64b x0,[x17]
ld64b x8,[x16]
L_tbld_cmq10_lp:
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
sub x27,x0,x16
cmp x0,x17
csel x0,x27,x0,gt
ldp x16,x17,[x26,#16]
sub x27,x1,x16
cmp x1,x17
csel x1,x27,x1,gt
ldp x16,x17,[x26,#32]
sub x27,x2,x16
cmp x2,x17
csel x2,x27,x2,gt
ldp x16,x17,[x26,#48]
sub x27,x3,x16
cmp x3,x17
csel x3,x27,x3,gt
ldp x16,x17,[x26,#64]
sub x27,x4,x16
cmp x4,x17
csel x4,x27,x4,gt
ldp x16,x17,[x26,#80]
sub x27,x5,x16
cmp x5,x17
csel x5,x27,x5,gt
ldp x16,x17,[x26,#96]
sub x27,x6,x16
cmp x6,x17
csel x6,x27,x6,gt
ldp x16,x17,[x26,#112]
sub x27,x7,x16
cmp x7,x17
csel x7,x27,x7,gt
sub x27,x19,x23
cmp x19,x28
csel x19,x27,x19,gt
sub x27,x20,x29
cmp x20,x30
csel x20,x27,x20,gt
subs x25,x25,#1
b.ne L_tbld_cmq10_lp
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
L_tbld_cmq10_ret:
ret
.p2align 4
.globl _tbld_modp6_step_ls64_asm
_tbld_modp6_step_ls64_asm:
sub sp,sp,#16
stp x19,x20,[sp,#0]
mov x16,x0
mov x17,x1
mov x19,x2
mov x20,x3
ldp x0,x1,[x17,#0]
ldp x2,x3,[x17,#16]
ldp x4,x5,[x17,#32]
ldp x8,x9,[x19,#0]
ldp x10,x11,[x19,#16]
ldp x12,x13,[x19,#32]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
ldp x8,x9,[x20,#0]
ldp x10,x11,[x20,#16]
ldp x12,x13,[x20,#32]
subs x8,x0,x8
sbcs x9,x1,x9
sbcs x10,x2,x10
sbcs x11,x3,x11
sbcs x12,x4,x12
sbcs x13,x5,x13
csel x0,x8,x0,hs
csel x1,x9,x1,hs
csel x2,x10,x2,hs
csel x3,x11,x3,hs
csel x4,x12,x4,hs
csel x5,x13,x5,hs
mov x6,xzr
mov x7,xzr
st64b x0,[x17]
st64b x0,[x16]
ldp x19,x20,[sp,#0]
add sp,sp,#16
ret

// bls-v58-stacked: Barretted fold_mod_root, Side-B shoup_scale, stp 8x8 transpose, chain_hash 42b + 167b cmp, twist/prune/shrink.
.p2align 4
.globl _fp381_sub6_modp_asm
_fp381_sub6_modp_asm:
ldp x4,x5,[x1,#0]
ldp x6,x7,[x1,#16]
ldp x8,x9,[x1,#32]
ldp x10,x11,[x2,#0]
ldp x12,x13,[x2,#16]
ldp x14,x15,[x2,#32]
subs x4,x4,x10
sbcs x5,x5,x11
sbcs x6,x6,x12
sbcs x7,x7,x13
sbcs x8,x8,x14
sbcs x9,x9,x15
b.hs L_sub6_done
ldp x10,x11,[x3,#0]
ldp x12,x13,[x3,#16]
ldp x14,x15,[x3,#32]
adds x4,x4,x10
adcs x5,x5,x11
adcs x6,x6,x12
adcs x7,x7,x13
adcs x8,x8,x14
adc x9,x9,x15
L_sub6_done:
stp x4,x5,[x0,#0]
stp x6,x7,[x0,#16]
stp x8,x9,[x0,#32]
ret
.p2align 4
.globl _radix16_pass_u64_asm
_radix16_pass_u64_asm:
cbz x1,L_r16u_ret
mov x5,x0
mov x6,x1
L_r16u_h:
ldr x7,[x5],#16
lsr x7,x7,x4
and x7,x7,#0xffff
ldr x8,[x2,x7,lsl #3]
add x8,x8,#1
str x8,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L_r16u_h
L_r16u_s:
ldp x7,x8,[x0],#16
lsr x11,x7,x4
and x11,x11,#0xffff
ldr x12,[x3,x11,lsl #3]
stp x7,x8,[x12],#16
str x12,[x3,x11,lsl #3]
subs x1,x1,#1
b.ne L_r16u_s
L_r16u_ret:
ret
.p2align 4
.globl _coalesce_req16_dedup_asm
_coalesce_req16_dedup_asm:
cbz x3,L_cded_zero
ldp x4,x5,[x0],#16
stp x4,xzr,[x1],#16
stp xzr,x5,[x2],#16
mov x6,#0
mov x7,#1
subs x3,x3,#1
b.eq L_cded_done
L_cded_loop:
ldp x8,x9,[x0],#16
cmp x8,x4
b.eq L_cded_same
mov x4,x8
mov x6,x7
add x7,x7,#1
stp x8,xzr,[x1],#16
L_cded_same:
stp x6,x9,[x2],#16
subs x3,x3,#1
b.ne L_cded_loop
L_cded_done:
mov x0,x7
ret
L_cded_zero:
mov x0,#0
ret
.p2align 4
.globl _part_comb_resp1152_v60_ls64_asm
_part_comb_resp1152_v60_ls64_asm:
cbz x3,L_pcr1152_ret
sub sp,sp,#48
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
mov x22,x3
L_pcr1152_lp:
ldr x23,[x20],#8
and x23,x23,#4095
ldr x24,[x21,x23,lsl #3]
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
str x24,[x21,x23,lsl #3]
subs x22,x22,#1
b.ne L_pcr1152_lp
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
L_pcr1152_ret:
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
.globl _fp381_mul_mont_v65_asm
_fp381_mul_mont_v65_asm:
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x0,x4,[sp,#96]
mov x29,x1
mov x30,x3
ldp x19,x20,[x2,#0]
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
L_v65_mm_lp:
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
ldp x13,x14,[x30,#0]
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
b.ne L_v65_mm_lp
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
stp x0,x1,[x16,#0]
stp x2,x3,[x16,#16]
stp x4,x5,[x16,#32]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
ret
.p2align 4
.globl _v65_leaf_exp_recode_asm
_v65_leaf_exp_recode_asm:
ldp x2,x3,[x1,#0]
ldp x4,x5,[x1,#16]
ubfx x6,x2,#0,#39
lsr x7,x6,#38
movz x8,#0x80,lsl #32
sub x9,x8,x6
cmp x7,#0
csel x10,x9,x6,ne
stp x10,xzr,[x0,#0]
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
.p2align 4
.globl _v65_hop_barrier_asm
_v65_hop_barrier_asm:
ldr x3,[x0,#0]
add x3,x3,#1
cmp x3,x2
b.ne L_v65_hb_store
str xzr,[x0,#0]
ldr x4,[x1,#0]
add x4,x4,#1
str x4,[x1,#0]
mov x0,#1
ret
L_v65_hb_store:
str x3,[x0,#0]
mov x0,#0
ret
