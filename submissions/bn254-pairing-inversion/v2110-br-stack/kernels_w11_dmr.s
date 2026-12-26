.arch armv8.7-a+ls64
.text
.macro SYM_DECL name
.globl \name
.type \name,%function
\name:
.endm
.macro SYM_END name
.size \name,.-\name
.endm
.macro LD64_0 base
ld64b x0,[\base]
.endm
.macro LD64_2 base
ld64b x2,[\base]
.endm
.macro LDADD8 rd,addr
ldadd x21,\rd,[\addr]
.endm
.macro R8
ld64b x0,[x11]
str x16,[x0],#8
add x16,x16,#1
str x16,[x1],#8
add x16,x16,#1
str x16,[x2],#8
add x16,x16,#1
str x16,[x3],#8
add x16,x16,#1
str x16,[x4],#8
add x16,x16,#1
str x16,[x5],#8
add x16,x16,#1
str x16,[x6],#8
add x16,x16,#1
str x16,[x7],#8
add x16,x16,#1
st64b x0,[x11]
add x11,x11,#64
.endm
.macro R2
ldp x0,x1,[x11]
str x16,[x0],#8
add x16,x16,#1
str x16,[x1],#8
add x16,x16,#1
stp x0,x1,[x11],#16
.endm
.macro R1
ldr x14,[x11]
str x16,[x14],#8
str x14,[x11],#8
add x16,x16,#1
.endm
.p2align 4
SYM_DECL b15_c3_build_b0row_ls64
cbz x4,.Lb8
mov x8,x0
mov x9,x1
mov x15,x2
mov x16,x3
mov x17,x4
.Lb0:
sub x10,x15,x9
cmp x17,x10
csel x10,x17,x10,lo
sub x17,x17,x10
add x11,x8,x9,lsl #3
and x12,x9,#7
cbz x12,.Lb2
mov x13,#8
sub x12,x13,x12
cmp x10,x12
csel x12,x10,x12,lo
sub x10,x10,x12
tbz x12,#2,.Lb1a
R2
R2
.Lb1a:
tbz x12,#1,.Lb1b
R2
.Lb1b:
tbz x12,#0,.Lb2
R1
.Lb2:
cmp x10,#64
b.lo .Lb2b
lsr x12,x10,#6
and x10,x10,#63
add x13,x11,x12,lsl #9
.p2align 4
.Lb3:
R8
R8
R8
R8
R8
R8
R8
R8
cmp x11,x13
b.lo .Lb3
.Lb2b:
cmp x10,#16
b.lo .Lb4
lsr x12,x10,#4
and x10,x10,#15
add x13,x11,x12,lsl #7
.Lb3b:
R8
R8
cmp x11,x13
b.lo .Lb3b
.Lb4:
tbz x10,#3,.Lb5a
R8
.Lb5a:
tbz x10,#2,.Lb5b
R2
R2
.Lb5b:
tbz x10,#1,.Lb5c
R2
.Lb5c:
tbz x10,#0,.Lb7
R1
.Lb7:
mov x9,#0
cbnz x17,.Lb0
.Lb8:
ret
SYM_END b15_c3_build_b0row_ls64
.p2align 4
SYM_DECL w15_e8_owner_drain
cbz x1,.Ldd
mov x9,x0
mov w10,w2
mov x12,x1
lsr x11,x12,#11
cbz x11,.Ld8
.Ld64:
.rept 256
ld64b x0,[x9]
add x9,x9,#64
staddb w10,[x0]
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
.endr
subs x11,x11,#1
b.ne .Ld64
.Ld8:
ubfx x11,x12,#3,#8
cbz x11,.Ldt
.Ld8l:
ld64b x0,[x9]
add x9,x9,#64
staddb w10,[x0]
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
subs x11,x11,#1
b.ne .Ld8l
.Ldt:
and x11,x12,#7
cbz x11,.Ldd
.Ldt1:
ldr x0,[x9],#8
staddb w10,[x0]
subs x11,x11,#1
b.ne .Ldt1
.Ldd:
ret
SYM_END w15_e8_owner_drain
.p2align 4
SYM_DECL w20_s2_upper_level_loop_pb_batch
cbz x1,.Lw20uz
stp x29,x30,[sp,#-80]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
mov x25,x0
mov x26,x1
mov x27,x2
mov x17,x3
mov x28,x3
.Lw20uo:
ldp x2,x19,[x25,#8]
cmp x19,#0
b.lt .Lw20us
ldp x3,x20,[x25,#24]
ldp x8,x9,[x25,#40]
cmp x8,#0
b.le .Lw20us
subs x3,x19,x3
b.lt .Lw20ur
ldp x7,x4,[x25,#56]
ldr x12,[x25,#80]
ldp x5,x6,[x25,#88]
ldp x21,x22,[x25,#104]
add x0,x19,#(1<<23)
tst x0,#-0x4000000000
b.ne .Lw20uc
.p2align 4
.Lw20um:
umulh x13,x3,x9
clz x14,x13
lsl x13,x13,x14
extr x13,x14,x13,#53
ldr x13,[x27,x13,lsl #3]
sub x14,x7,x13
asr x0,x14,#32
add x15,x4,x13
cmp x0,x15,asr #32
b.gt .Lw20umn
asr x1,x15,#32
st64b x0,[x17]
add x17,x17,#64
.Lw20umn:
add x2,x2,#1
sub x7,x7,x12
sub x4,x4,x12
add x5,x5,x21
add x6,x6,x22
subs x3,x3,x20
add x20,x20,x8
b.ge .Lw20um
.Lw20us:
add x25,x25,#120
subs x26,x26,#1
b.ne .Lw20uo
sub x0,x17,x28
lsr x0,x0,#6
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#80
ret
.Lw20uc:
cmp x3,x19
csel x16,x19,x3,gt
umulh x13,x16,x9
clz x14,x13
lsl x13,x13,x14
extr x13,x14,x13,#53
ldr x13,[x27,x13,lsl #3]
sub x14,x7,x13
asr x0,x14,#32
add x15,x4,x13
cmp x0,x15,asr #32
b.gt .Lw20ucn
asr x1,x15,#32
mov x10,x3
mov x3,x16
st64b x0,[x17]
mov x3,x10
add x17,x17,#64
.Lw20ucn:
add x2,x2,#1
sub x7,x7,x12
sub x4,x4,x12
add x5,x5,x21
add x6,x6,x22
subs x3,x3,x20
add x20,x20,x8
b.ge .Lw20uc
b .Lw20us
.Lw20ur:
cmp x20,#0
b.ge .Lw20us
ldp x7,x4,[x25,#56]
ldr x12,[x25,#80]
ldp x5,x6,[x25,#88]
ldp x21,x22,[x25,#104]
.Lw20urn:
add x2,x2,#1
sub x7,x7,x12
sub x4,x4,x12
add x5,x5,x21
add x6,x6,x22
subs x3,x3,x20
add x20,x20,x8
b.ge .Lw20um
cmp x20,#0
b.lt .Lw20urn
b .Lw20us
.Lw20uz:
mov x0,#0
ret
SYM_END w20_s2_upper_level_loop_pb_batch
.macro WE0 op,a,b,rd
\op \a,x24,\a
\op \b,x25,\b
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WE1 op,a,b,rd
\op \a,x22,\a
\op \b,x30,\b
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WE2 op,a,b,rd
\op \a,x24,\a
\op \b,x25,\b
\op \a,\a,x26,lsl #1
\op \b,\b,x27,lsl #1
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WE3 op,a,b,rd
\op \a,x24,\a
\op \b,x25,\b
\op \a,\a,x12
\op \b,\b,x13
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WE4 op,a,b,rd
\op \a,x24,\a
\op \b,x25,\b
\op \a,\a,x26,lsl #2
\op \b,\b,x27,lsl #2
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WE5 op,a,b,rd
\op \a,x22,\a
\op \b,x30,\b
\op \a,\a,x26,lsl #2
\op \b,\b,x27,lsl #2
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WK1 op,a,b,rd
\op \a,\a,x26
\op \b,\b,x27
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WK2 op,a,b,rd
\op \a,\a,x26,lsl #1
\op \b,\b,x27,lsl #1
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WK3 op,a,b,rd
\op \a,\a,x12
\op \b,\b,x13
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WK4 op,a,b,rd
\op \a,\a,x26,lsl #2
\op \b,\b,x27,lsl #2
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WK6 op,a,b,rd
\op \a,\a,x12,lsl #1
\op \b,\b,x13,lsl #1
LDADD8 \rd,\a
str \b,[\rd]
.endm
.macro WTL0_A
LD64_2 x1
ldr x0,[x19,x8,lsl #3]
br x0
.endm
.macro WTL0_B
LD64_0 x9
ldr x8,[x19,x0,lsl #3]
br x8
.endm
.macro WTL04_A
add x0,x9,#64
LD64_2 x0
ldr x1,[x19,x1,lsl #3]
br x1
.endm
.macro WTL04_B
add x8,x1,#64
LD64_0 x8
ldr x9,[x19,x9,lsl #3]
br x9
.endm
.macro WT4_B_CONT
add x9,x0,#64
LD64_0 x9
ldr x8,[x19,x0,lsl #3]
br x8
.endm
.macro WT4_A_CONT
add x1,x8,#64
LD64_2 x1
ldr x0,[x19,x8,lsl #3]
br x0
.endm
.macro WTL1
br x29
.endm
.macro WP0 op,a,b,rd
.endm
.macro WP1 op,a,b,rd
WE0 \op,\a,\b,\rd
.endm
.macro WP2 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP3 op,a,b,rd
WE1 \op,\a,\b,\rd
.endm
.macro WP4 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP5 op,a,b,rd
WE1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP6 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP7 op,a,b,rd
WE2 \op,\a,\b,\rd
.endm
.macro WP8 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP9 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP10 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP11 op,a,b,rd
WE0 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP12 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP13 op,a,b,rd
WE1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP14 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP15 op,a,b,rd
WE1 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP16 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP17 op,a,b,rd
WE1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP18 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP19 op,a,b,rd
WE2 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP20 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP21 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP22 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP23 op,a,b,rd
WE0 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP24 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP25 op,a,b,rd
WE1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP26 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP27 op,a,b,rd
WE1 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP28 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP29 op,a,b,rd
WE1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP30 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP31 op,a,b,rd
WE2 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP32 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP33 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP34 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP35 op,a,b,rd
WE0 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP36 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP37 op,a,b,rd
WE1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP38 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP39 op,a,b,rd
WE1 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP40 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP41 op,a,b,rd
WE1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP42 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP43 op,a,b,rd
WE2 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP44 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP45 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP46 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP47 op,a,b,rd
WE0 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP48 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP49 op,a,b,rd
WE1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP50 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP51 op,a,b,rd
WE1 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP52 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP53 op,a,b,rd
WE1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP54 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP55 op,a,b,rd
WE2 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP56 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP57 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
.endm
.macro WP58 op,a,b,rd
WE0 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP59 op,a,b,rd
WE0 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
WK3 \op,\a,\b,\rd
.endm
.macro WP60 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP61 op,a,b,rd
WE3 \op,\a,\b,\rd
.endm
.macro WP62 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP63 op,a,b,rd
WE2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP64 op,a,b,rd
WE0 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP65 op,a,b,rd
WE4 \op,\a,\b,\rd
.endm
.macro WP66 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP67 op,a,b,rd
WE1 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP68 op,a,b,rd
WE3 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP69 op,a,b,rd
WE5 \op,\a,\b,\rd
.endm
.macro WP70 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP71 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP72 op,a,b,rd
WE0 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP73 op,a,b,rd
WE0 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WP74 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP75 op,a,b,rd
WE1 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP76 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP77 op,a,b,rd
WE1 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WP78 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP79 op,a,b,rd
WE2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP80 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP81 op,a,b,rd
WE2 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WP82 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP83 op,a,b,rd
WE3 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP84 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP85 op,a,b,rd
WE3 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WP86 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP87 op,a,b,rd
WE2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP88 op,a,b,rd
WE0 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP89 op,a,b,rd
WE4 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WP90 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP91 op,a,b,rd
WE1 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP92 op,a,b,rd
WE3 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP93 op,a,b,rd
WE5 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WP94 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP95 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP96 op,a,b,rd
WE0 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP97 op,a,b,rd
WE0 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WP98 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP99 op,a,b,rd
WE1 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP100 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP101 op,a,b,rd
WE1 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WP102 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP103 op,a,b,rd
WE2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP104 op,a,b,rd
WE0 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP105 op,a,b,rd
WE2 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WP106 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP107 op,a,b,rd
WE3 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
.endm
.macro WP108 op,a,b,rd
WE1 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
WK4 \op,\a,\b,\rd
WK2 \op,\a,\b,\rd
.endm
.macro WP109 op,a,b,rd
WE3 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
WK6 \op,\a,\b,\rd
.endm
.macro WT3_PAIR s,op,t,pa,pb,pc
.p2align 2
.Lw20_t3a_\s\()_\t\()_\pa\()_\pb\()_\pc:
WP\pa \op,x2,x3,x8
WP\pb \op,x4,x5,x8
WP\pc \op,x6,x7,x8
.if \t == 0
WTL0_A
.elseif \t == 1
WTL1
.else
WTL04_A
.endif
.p2align 2
.Lw20_t3b_\s\()_\t\()_\pa\()_\pb\()_\pc:
WP\pa \op,x2,x3,x0
WP\pb \op,x4,x5,x0
WP\pc \op,x6,x7,x0
.if \t == 0
WTL0_B
.elseif \t == 1
WTL1
.else
WTL04_B
.endif
.endm
.macro WT3_C s,op,t,pa,pb
.irp pc,0,1,2,3,4,5,6,7
WT3_PAIR \s,\op,\t,\pa,\pb,\pc
.endr
.endm
.macro WT3_B s,op,t,pa
.irp pb,0,1,2,3,4,5,6,7
WT3_C \s,\op,\t,\pa,\pb
.endr
.endm
.macro WT3_L s,op,t
.irp pa,0,1,2,3,4,5,6,7
WT3_B \s,\op,\t,\pa
.endr
.endm
WT3_L 0,add,0
WT3_L 0,add,1
WT3_L 0,add,2
WT3_L 1,sub,0
WT3_L 1,sub,1
WT3_L 1,sub,2
.macro WT4_ALL s,op,pa,pb,pc,pd
.p2align 2
.Lw20_t4_\s\()_0_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x2,x3,x0
WP\pb \op,x4,x5,x0
WP\pc \op,x6,x7,x0
WP\pd \op,x8,x9,x0
WTL1
.p2align 2
.Lw20_t4_\s\()_1_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x0,x1,x9
WP\pb \op,x2,x3,x9
WP\pc \op,x4,x5,x9
WP\pd \op,x6,x7,x9
WTL1
.p2align 2
.Lw20_t4_\s\()_2_\pa\()_\pb\()_\pc\()_\pd:
WP\pb \op,x2,x3,x8
WP\pc \op,x4,x5,x8
WP\pd \op,x6,x7,x8
ldr x0,[x9,#64]
WP\pa \op,x0,x1,x8
WTL1
.p2align 2
.Lw20_t4_\s\()_3_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x2,x3,x1
WP\pb \op,x4,x5,x1
WP\pc \op,x6,x7,x1
WP\pd \op,x8,x9,x1
WT4_B_CONT
.p2align 2
.Lw20_t4_\s\()_4_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x0,x1,x9
WP\pb \op,x2,x3,x9
WP\pc \op,x4,x5,x9
WP\pd \op,x6,x7,x9
WT4_A_CONT
.endm
.macro WT4_D s,op,pa,pb,pc
.irp pd,0,1,2,3
WT4_ALL \s,\op,\pa,\pb,\pc,\pd
.endr
.endm
.macro WT4_C s,op,pa,pb
.irp pc,0,1,2,3
WT4_D \s,\op,\pa,\pb,\pc
.endr
.endm
.macro WT4_B s,op,pa
.irp pb,0,1,2,3
WT4_C \s,\op,\pa,\pb
.endr
.endm
.macro WT4_L s,op
.irp pa,0,1,2,3
WT4_B \s,\op,\pa
.endr
.endm
WT4_L 0,add
WT4_L 1,sub
.macro WPAT_S s,op,pid
.p2align 2
.Lw20_pat_\s\()_0_\pid:
WP\pid \op,x2,x3,x8
WTL0_A
.p2align 2
.Lw20_pat_\s\()_1_\pid:
WP\pid \op,x2,x3,x8
WTL1
.p2align 2
.Lw20_pat_\s\()_2_\pid:
WP\pid \op,x2,x3,x0
WTL0_B
.p2align 2
.Lw20_pat_\s\()_3_\pid:
WP\pid \op,x2,x3,x0
WTL1
.endm
.irp p,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109
WPAT_S 0,add,\p
WPAT_S 1,sub,\p
.endr
.p2align 2
.Lw20_sp_0:
WTL0_A
.p2align 2
.Lw20_sp_1:
WTL0_B
.p2align 2
.Lw20_sp_2:
WTL1
.p2align 2
.Lw20_tt3:
.macro WLT3_C s,w,t,pa,pb
.irp pc,0,1,2,3,4,5,6,7
.long .Lw20_t3\w\()_\s\()_\t\()_\pa\()_\pb\()_\pc - .Lw20_tt3
.endr
.endm
.macro WLT3_B s,w,t,pa
.irp pb,0,1,2,3,4,5,6,7
WLT3_C \s,\w,\t,\pa,\pb
.endr
.endm
.macro WLT3_L s,w,t
.irp pa,0,1,2,3,4,5,6,7
WLT3_B \s,\w,\t,\pa
.endr
.endm
WLT3_L 0,a,0
WLT3_L 0,a,1
WLT3_L 0,a,2
WLT3_L 0,b,0
WLT3_L 0,b,1
WLT3_L 0,b,2
WLT3_L 1,a,0
WLT3_L 1,a,1
WLT3_L 1,a,2
WLT3_L 1,b,0
WLT3_L 1,b,1
WLT3_L 1,b,2
.p2align 2
.Lw20_tt4:
.macro WLT4_D s,m,pa,pb,pc
.irp pd,0,1,2,3
.long .Lw20_t4_\s\()_\m\()_\pa\()_\pb\()_\pc\()_\pd - .Lw20_tt4
.endr
.endm
.macro WLT4_C s,m,pa,pb
.irp pc,0,1,2,3
WLT4_D \s,\m,\pa,\pb,\pc
.endr
.endm
.macro WLT4_B s,m,pa
.irp pb,0,1,2,3
WLT4_C \s,\m,\pa,\pb
.endr
.endm
.macro WLT4_L s,m
.irp pa,0,1,2,3
WLT4_B \s,\m,\pa
.endr
.endm
WLT4_L 0,0
WLT4_L 0,1
WLT4_L 0,2
WLT4_L 0,3
WLT4_L 0,4
WLT4_L 1,0
WLT4_L 1,1
WLT4_L 1,2
WLT4_L 1,3
WLT4_L 1,4
.p2align 2
.Lw20_tpat:
.macro WLP s,m
.irp p,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109
.long .Lw20_pat_\s\()_\m\()_\p-.Lw20_tpat
.endr
.endm
WLP 0,0
WLP 0,1
WLP 0,2
WLP 0,3
WLP 1,0
WLP 1,1
WLP 1,2
WLP 1,3
.p2align 2
.Lw20_tsp:
.long .Lw20_sp_0 - .Lw20_tsp
.long .Lw20_sp_1 - .Lw20_tsp
.long .Lw20_sp_2 - .Lw20_tsp
.p2align 4
SYM_DECL w20_get_pp3_t3_ptr
add x0,x0,x0,lsl #1
add x0,x0,x1
lsl x0,x0,#9
add x0,x0,x2,lsl #6
add x0,x0,x3,lsl #3
add x0,x0,x4
adr x6,.Lw20_tt3
ldrsw x7,[x6,x0,lsl #2]
add x0,x6,x7
ret
SYM_END w20_get_pp3_t3_ptr
.p2align 4
SYM_DECL w20_get_pp3_t4_ptr
lsl x0,x0,#8
add x0,x0,x1,lsl #6
add x0,x0,x2,lsl #4
add x0,x0,x3,lsl #2
add x0,x0,x4
adr x6,.Lw20_tt4
ldrsw x7,[x6,x0,lsl #2]
add x0,x6,x7
ret
SYM_END w20_get_pp3_t4_ptr
.p2align 4
SYM_DECL w20_get_pp3_pat_ptr
mov x5,#110
madd x0,x0,x5,x1
adr x6,.Lw20_tpat
ldrsw x7,[x6,x0,lsl #2]
add x0,x6,x7
ret
SYM_END w20_get_pp3_pat_ptr
.p2align 4
SYM_DECL w20_get_pp3_sp_ptr
adr x6,.Lw20_tsp
ldrsw x7,[x6,x0,lsl #2]
add x0,x6,x7
ret
SYM_END w20_get_pp3_sp_ptr
.p2align 4
SYM_DECL w20_polx_init_p2_ring
cbz x0,.Lpr_bad
stp x29,x30,[sp,#-96]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
sub sp,sp,#4096
sub sp,sp,#1056
mov x29,x0
ldp x20,x21,[x29,#0]
ldp x22,x23,[x29,#16]
ldp x24,x25,[x29,#32]
ldp x26,x27,[x29,#48]
ldr x28,[x29,#80]
cbz x20,.Lpr_fail
cbz x21,.Lpr_fail
cbz x23,.Lpr_fail
cbz x28,.Lpr_fail
mov x19,#0
.Lpr_p1:
ldrb w10,[x23,x19]
ldrh w11,[x24,x19,lsl #1]
ldrb w12,[x23,x11]
ldrh w11,[x24,x11,lsl #1]
ldrb w13,[x23,x11]
orr w10,w10,w12,lsl #1
orr w10,w10,w13,lsl #2
strb w10,[sp,x19]
add x19,x19,#1
cmp x19,#729
b.lt .Lpr_p1
add x30,sp,#736
mov x19,#0
.Lpr_p2:
ldrb w10,[sp,x19]
ldrh w11,[x25,x19,lsl #1]
ldrb w12,[sp,x11]
ldrh w11,[x25,x11,lsl #1]
ldrb w13,[sp,x11]
orr w10,w10,w12,lsl #3
orr w10,w10,w13,lsl #6
strh w10,[x30,x19,lsl #1]
add x19,x19,#1
cmp x19,#729
b.lt .Lpr_p2
add x14,sp,#2208
mov x19,#0
.Lpr_p3:
ldrh w10,[x30,x19,lsl #1]
ldrh w11,[x26,x19,lsl #1]
ldrh w12,[x30,x11,lsl #1]
ldrh w11,[x26,x11,lsl #1]
ldrh w13,[x30,x11,lsl #1]
orr w10,w10,w12,lsl #9
orr w10,w10,w13,lsl #18
ldr w15,[x20,x10,lsl #2]
cmn w15,#1
b.eq .Lpr_fail
str w15,[x14,x19,lsl #2]
add x19,x19,#1
cmp x19,#729
b.lt .Lpr_p3
ldp x8,x9,[x29,#64]
ldr x15,[x8]
mov x19,#0
.Lpr_s3:
add x2,x27,x19,lsl #4
ldp x0,x1,[x2]
add x20,x28,x19,lsl #10
mov x23,#0
mov x24,x0
mov x25,x15
.Lpr_cm:
cmp x23,#4
csel x24,x1,x24,eq
and x3,x24,#0xFFFF
lsr x24,x24,#16
and x4,x25,#7
lsr x25,x25,#8
ldr w7,[x14,x3,lsl #2]
lsl x7,x7,#3
madd x10,x7,x22,x21
add x12,x28,x3,lsl #10
add x30,x20,x23,lsl #4
.macro RING_ST off
ldrb w6,[x9,x5]
madd x7,x6,x22,x10
add x11,x12,x5,lsl #7
stp x7,x11,[x30,#\off]
.endm
mov x5,x4
RING_ST 0
eor x5,x5,#1
RING_ST 128
eor x5,x5,#2
RING_ST 384
eor x5,x5,#1
RING_ST 256
add x30,x30,#512
eor x5,x5,#4
RING_ST 256
eor x5,x5,#1
RING_ST 384
eor x5,x5,#2
RING_ST 128
eor x5,x5,#1
RING_ST 0
.purgem RING_ST
add x23,x23,#1
cmp x23,#8
b.lt .Lpr_cm
add x19,x19,#1
cmp x19,#729
b.lt .Lpr_s3
mov x0,#0
b .Lpr_exit
.Lpr_fail:
mov x0,#-1
.Lpr_exit:
add sp,sp,#4096
add sp,sp,#1056
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
ret
.Lpr_bad:
mov x0,#-1
ret
SYM_END w20_polx_init_p2_ring
.macro W20_SYM_END pb,tag,c2,c1,c0,cr,cm
lsr x3,x16,#(\cr - 1)
extr w3,w3,w11,#\c0
extr w3,w3,w10,#\c1
extr x3,x3,x28,#(32 + \c2)
ldp x19,x17,[x17,#(16 * \cm)]
tbz x3,#(31 - \c2),.L_\pb\()_p_\tag
eor x3,x3,#((1 << (96 - \c2 - \c1 - \c0)) - 1)
ldr x9,[x23,x3,lsl #3]
add x19,x19,#4,lsl #12
sub x22,x24,x26
sub x30,x25,x27
LD64_0 x9
ldr x8,[x19,x0,lsl #3]
br x8
.L_\pb\()_p_\tag:
ldr x9,[x23,x3,lsl #3]
add x22,x24,x26
add x30,x25,x27
LD64_0 x9
ldr x8,[x19,x0,lsl #3]
br x8
.endm
.macro W20_SYM_LEAF pb,tag,off,c2,c1,c0,cr,cm
ldp x2,x4,[x20,#\off]
add x24,x24,x2
add x25,x25,x4
W20_SYM_END \pb,\tag,\c2,\c1,\c0,\cr,\cm
.endm
.macro W20_DL3_SYM pb,c2,c1,c0,cr,nb
.p2align 4
SYM_DECL \pb
cbz x2,.L_\pb\()_ret
stp x29,x30,[sp,#-128]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
stp x1,x2,[sp,#96]
mov x20,x0
mov x21,#8
ldr x23,[x20,#192]
ldp x26,x27,[x20,#200]
adr x29,.L_\pb\()_mp
add x12,x26,x26,lsl #1
add x13,x27,x27,lsl #1
b .L_\pb\()_po
.L_\pb\()_pu:
ldp x1,x2,[sp,#96]
subs x2,x2,#1
b.eq .L_\pb\()_t
add x1,x1,#88
stp x1,x2,[sp,#96]
.L_\pb\()_po:
ldr x3,[x1,#8]
cmp x3,#0
b.lt .L_\pb\()_pu
ldp x16,x14,[x1,#16]
ldp x15,x8,[x1,#32]
cmp x15,#0
b.le .L_\pb\()_pu
subs x16,x3,x16
b.lt .L_\pb\()_pu
ldp x10,x11,[x1,#48]
ldp x24,x25,[x1,#64]
ldr x17,[x1,#80]
ldp x4,x5,[x20,#216]
ldr x6,[x20,#232]
asr x0,x8,#32
msub x10,x4,x0,x10
asr x1,x10,#32
msub x11,x5,x0,x11
msub x11,x6,x1,x11
asr x2,x11,#32
ldp x4,x5,[x20,#256]
ldp x6,x7,[x20,#240]
madd x24,x0,x4,x24
madd x25,x0,x5,x25
madd x24,x1,x6,x24
madd x25,x1,x7,x25
madd x24,x2,x26,x24
madd x25,x2,x27,x25
ldr w0,[x20,#0]
lsl x28,x8,#32
orr x28,x28,x0
W20_SYM_END \pb,e,\c2,\c1,\c0,\cr,0
.L_\pb\()_mp:
subs x16,x16,x14
b.lt .L_\pb\()_pu
add x14,x14,x15
LD64_0 x20
adds x28,x28,x28,lsl #32
b.cs .L_\pb\()_c1
adds w10,w10,w1
b.cs .L_\pb\()_c01
adds w11,w11,w2
b.cs .L_\pb\()_c001
W20_SYM_LEAF \pb,0,64,\c2,\c1,\c0,\cr,0
.L_\pb\()_c001:
W20_SYM_LEAF \pb,1,80,\c2,\c1,\c0,\cr,1
.L_\pb\()_c01:
adds w11,w11,w3
b.cs .L_\pb\()_c011
W20_SYM_LEAF \pb,2,96,\c2,\c1,\c0,\cr,2
.L_\pb\()_c011:
W20_SYM_LEAF \pb,3,112,\c2,\c1,\c0,\cr,3
.L_\pb\()_c1:
adds w10,w10,w4
b.cs .L_\pb\()_c11
adds w11,w11,w5
b.cs .L_\pb\()_c101
W20_SYM_LEAF \pb,4,128,\c2,\c1,\c0,\cr,4
.L_\pb\()_c101:
W20_SYM_LEAF \pb,5,144,\c2,\c1,\c0,\cr,5
.L_\pb\()_c11:
adds w11,w11,w6
b.cs .L_\pb\()_c111
W20_SYM_LEAF \pb,6,160,\c2,\c1,\c0,\cr,6
.L_\pb\()_c111:
W20_SYM_LEAF \pb,7,176,\c2,\c1,\c0,\cr,7
.L_\pb\()_t:
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#128
.L_\pb\()_ret:
ret
SYM_END \pb
.endm
.macro W21_T6_DAG_BODY op,p0,p1
WE0 \op,x2,x3,x0
WE0 \op,x4,x5,x0
WE0 \op,x6,x7,x0
LD64_2 x1
WE0 \op,x2,x3,x0
WE0 \op,x4,x5,x0
WE0 \op,x6,x7,x0
LD64_0 x9
ldr x8,[x19,x0,lsl #3]
br x8
.endm
.macro W21_T6_END_BODY op,p0,p1
WE0 \op,x2,x3,x0
WE0 \op,x4,x5,x0
WE0 \op,x6,x7,x0
LD64_2 x1
WE0 \op,x2,x3,x0
WE0 \op,x4,x5,x0
WE0 \op,x6,x7,x0
br x29
.endm
.macro W21_T11_END_BODY op,p0
WE0 \op,x2,x3,x0
WE0 \op,x4,x5,x0
WE0 \op,x6,x7,x0
add x0,x9,#64
LD64_2 x0
WE0 \op,x1,x2,x0
WE0 \op,x3,x4,x0
WE0 \op,x5,x6,x0
WE0 \op,x7,x8,x0
LD64_0 x9
WE0 \op,x0,x1,x8
WE0 \op,x2,x3,x8
WE0 \op,x4,x5,x8
WE0 \op,x6,x7,x8
br x29
.endm
.macro W21_T3_END_BODY op,p0
WE0 \op,x2,x3,x0
WE0 \op,x4,x5,x0
WE0 \op,x6,x7,x0
br x29
.endm
.macro W21_T6_STUB_PAIR k,op
.p2align 4
.Lw21_\k\()_t6d:
W21_T6_DAG_BODY \op,0,0
.p2align 4
.Lw21_\k\()_t6e:
W21_T6_END_BODY \op,0,0
.p2align 4
.Lw21_\k\()_t11e:
W21_T11_END_BODY \op,0
.p2align 4
.Lw21_\k\()_t3e:
W21_T3_END_BODY \op,0
.endm
W21_T6_STUB_PAIR p,add
W21_T6_STUB_PAIR n,sub
.p2align 4
SYM_DECL w21_polx_t6_get_stub_ptr
cmp x0,#7
b.hi .Lw21_bad
adr x2,.Lw21_jt
ldrsw x3,[x2,x0,lsl #2]
add x0,x2,x3
ret
.Lw21_bad:
mov x0,#0
ret
.p2align 2
.Lw21_jt:
.long .Lw21_p_t6d - .Lw21_jt
.long .Lw21_p_t6e - .Lw21_jt
.long .Lw21_p_t11e - .Lw21_jt
.long .Lw21_p_t3e - .Lw21_jt
.long .Lw21_n_t6d - .Lw21_jt
.long .Lw21_n_t6e - .Lw21_jt
.long .Lw21_n_t11e - .Lw21_jt
.long .Lw21_n_t3e - .Lw21_jt
SYM_END w21_polx_t6_get_stub_ptr
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_256m,26,26,26,29,27
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_128m,26,26,27,29,26
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_64m,26,27,27,29,25
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_32m,27,27,27,29,24
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_16m,27,27,28,29,23
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_8m,27,28,28,29,22
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_4m,28,28,28,29,21
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_2m,28,28,29,29,20
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_1m,28,29,29,29,19
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_512k,29,29,29,29,18
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_256k,29,29,30,29,17
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_128k,29,30,30,29,16
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_8k,29,29,30,33,13
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_665_r10,26,26,27,28,27
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_655_r11,26,27,27,27,27
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_555_r11,27,27,27,27,26
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_554_r11,27,27,28,27,25
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_544_r11,27,28,28,27,24
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_443_r11,28,28,29,27,22
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_433_r10,28,29,29,28,20
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_333_r10,29,29,29,28,19
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_555_r12,27,27,27,26,27
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_554_r12,27,27,28,26,26
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_544_r12,27,28,28,26,25
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_433_r11,28,29,29,27,21
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_332_r10,29,29,30,28,18
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_333_r11,29,29,29,27,20
W20_DL3_SYM w20_pt_flat3l_l3loop_pp3_sym_batch_322_r8,29,30,30,30,15
.purgem WLP
.macro W20_L4A
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
.endm
.macro W20_L4B
ldp x23,x24,[sp,#64]
ldp x25,x26,[sp,#80]
.endm
.macro W20_L8B
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
ldp x14,x15,[sp,#96]
ldp x16,x17,[sp,#112]
.endm
.macro W20_S8B
stp x14,x15,[sp,#96]
stp x16,x17,[sp,#112]
.endm
.macro W20_NG8A
negs x19,x19
ngcs x20,x20
ngcs x21,x21
ngcs x22,x22
ngcs x23,x23
ngcs x24,x24
ngcs x25,x25
ngcs x26,x26
.endm
.macro W20_NG8B
negs x27,x27
ngcs x28,x28
ngcs x29,x29
ngcs x30,x30
ngcs x14,x14
ngcs x15,x15
ngcs x16,x16
ngcs x17,x17
.endm
.macro W20_MS d,a,b,c
mul \d,\a,\b
adds \d,\d,\c
umulh \c,\a,\b
adc \c,\c,xzr
.endm
.macro W20_R8B k
.Lg8_retB_\k:
ldr x0,[sp,#128]
stp x27,x28,[x0,#0]
stp x29,x30,[x0,#16]
stp x14,x15,[x0,#32]
stp x16,x17,[x0,#48]
b .Lg8_epilog
.endm
.macro W20_N4 w,k,a0,a1,a2,a3,r4,r5,r6,r7
cbnz x11,.Lg\w\()_chkB_\k
cmp \a3,#0
b.ge .Lg\w\()_k\k
negs \a0,\a0
ngcs \a1,\a1
ngcs \a2,\a2
ngcs \a3,\a3
b .Lg\w\()_k\k
.Lg\w\()_chkB_\k:
cmp \r7,#0
b.ge .Lg\w\()_k\k
negs \r4,\r4
ngcs \r5,\r5
ngcs \r6,\r6
ngcs \r7,\r7
b .Lg\w\()_k\k
.endm
.macro W20_AC a,b,c,d,e
adds \a,\a,\b
adcs \c,\c,\d
adc \e,\e,xzr
.endm
.macro W20_NG4 a,b,c,d
negs \a,\a
ngcs \b,\b
ngcs \c,\c
ngcs \d,\d
.endm
.macro W20_NG2 a,b
ngcs \a,\a
ngcs \b,\b
.endm
.macro W20_R4 k,ab,r0,r1,r2,r3
.Lg4_ret\ab\()_\k:
ldr x0,[sp,#128]
stp \r0,\r1,[x0,#0]
stp \r2,\r3,[x0,#16]
b .Lg4_epilog
.endm
.macro W20_R6 k,ab,r0,r1,r2,r3,r4,r5
.Lg6_ret\ab\()_\k:
ldr x0,[sp,#128]
stp \r0,\r1,[x0,#0]
stp \r2,\r3,[x0,#16]
stp \r4,\r5,[x0,#32]
b .Lg6_epilog
.endm
.macro W20_R8A k
.Lg8_retA_\k:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,x22,[x0,#16]
stp x23,x24,[x0,#32]
stp x25,x26,[x0,#48]
b .Lg8_epilog
.endm
.macro W20_LT w,k,ah,bh,al,bl,nx
.Lg\w\()_k\k:
orr x0,\ah,\bh
cbz x0,\nx
clz x2,x0
cbz x2,.Lg\w\()_sh0_\k
neg x3,x2
lsl x0,\ah,x2
lsr x4,\al,x3
orr x0,x0,x4
lsl x1,\bh,x2
lsr x4,\bl,x3
orr x1,x1,x4
b .Lg\w\()_chk_\k
.Lg\w\()_sh0_\k:
mov x0,\ah
mov x1,\bh
.Lg\w\()_chk_\k:
movz x5,#1,lsl #32
cmp x0,x1
b.lo .Lg\w\()_ba_\k
cmp x1,x5
b.lo .Lg\w\()_fbA_\k
adr x12,.Lg\w\()_post_\k
b .L_w20_lehmer_inner
.Lg\w\()_ba_\k:
cmp x0,x5
b.lo .Lg\w\()_fbB_\k
adr x12,.Lg\w\()_post_\k
b .L_w20_lehmer_inner_ba
.Lg\w\()_post_\k:
mov w0,w2
lsr x1,x2,#32
mov w2,w3
lsr x3,x3,#32
mov x11,x4
.endm
.macro W20_FH w,k,ab,r,nb
.Lg\w\()_fb\ab\()_\k:
mov x4,\r
mov x3,#\nb
sub x3,x3,x2
.endm
.macro W20_FA w,k
mov x0,sp
add x1,sp,#64
mov x2,#\k
adr x12,.Lg\w\()_fbAret_\k
b .L_w20_fb_step
.Lg\w\()_fbAret_\k:
cbz x0,.Lg\w\()_retA_\k
.endm
.macro W20_FB w,k
add x0,sp,#64
mov x1,sp
mov x2,#\k
adr x12,.Lg\w\()_fbBret_\k
b .L_w20_fb_step
.Lg\w\()_fbBret_\k:
cbz x0,.Lg\w\()_retB_\k
.endm
.macro W20_S4
stp x19,x20,[sp,#0]
stp x23,x24,[sp,#64]
stp x21,x22,[sp,#16]
stp x25,x26,[sp,#80]
.endm
.macro W20_S6
stp x19,x20,[sp,#0]
stp x25,x26,[sp,#64]
stp x21,x22,[sp,#16]
stp x27,x28,[sp,#80]
stp x23,x24,[sp,#32]
stp x29,x30,[sp,#96]
.endm
.macro W20_S6_4
stp x19,x20,[sp,#0]
stp x25,x26,[sp,#64]
stp x21,x22,[sp,#16]
stp x27,x28,[sp,#80]
.endm
.macro W20_S8_4
stp x19,x20,[sp,#0]
stp x27,x28,[sp,#64]
stp x21,x22,[sp,#16]
stp x29,x30,[sp,#80]
.endm
.macro W20_S8_HI
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
.endm
.macro W20_L8A
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
.endm
.macro W20_L6A
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
.endm
.macro W20_L6B
ldp x25,x26,[sp,#64]
ldp x27,x28,[sp,#80]
ldp x29,x30,[sp,#96]
.endm
.macro W20_MA t0,t1,a,b,u0,u1,u2
mul \t0,\a,\b
umulh \t1,\a,\b
adds \u0,\u0,\t0
adcs \u1,\u1,\t1
adc \u2,\u2,xzr
.endm
.macro W20_MU t0,t1,a,b
mul \t0,\a,\b
umulh \t1,\a,\b
.endm
.macro WLF ra,rb
mul x6,\ra,x0
umulh x7,\ra,x0
mul x8,\rb,x1
umulh x9,\rb,x1
subs x10,x6,x8
sbc x4,x7,x9
mul x6,\rb,x3
umulh x7,\rb,x3
mul x8,\ra,x2
umulh x9,\ra,x2
subs \rb,x6,x8
sbc x5,x7,x9
mov \ra,x10
.endm
.macro WLM ra,rb
mul x6,\ra,x0
umulh x7,\ra,x0
mul x8,\rb,x1
umulh x9,\rb,x1
subs x6,x6,x8
sbc x7,x7,x9
adds x10,x6,x4
asr x12,x4,#63
adc x4,x7,x12
mul x6,\rb,x3
umulh x7,\rb,x3
mul x8,\ra,x2
umulh x9,\ra,x2
subs x6,x6,x8
sbc x7,x7,x9
adds \rb,x6,x5
asr x12,x5,#63
adc x5,x7,x12
mov \ra,x10
.endm
.macro WLL ra,rb
madd x6,\ra,x0,x4
msub x10,\rb,x1,x6
madd x6,\rb,x3,x5
msub \rb,\ra,x2,x6
mov \ra,x10
.endm
.macro WLP
udiv x4,x0,x1
msub x0,x4,x1,x0
madd x2,x4,x3,x2
cmp x0,x5
b.lo .L_li_done_even
udiv x4,x1,x0
msub x1,x4,x0,x1
madd x3,x4,x2,x3
cmp x1,x5
b.lo .L_li_done_odd
.endm
.macro WML rp,rm,rn,rw
mul \rp,\rm,\rn
adcs \rw,\rw,\rp
.endm
.macro WMH rp,rm,rn,rw
umulh \rp,\rm,\rn
adcs \rw,\rw,\rp
.endm
.macro W20_MSTEP4 w0,w1,w2,w3,wn,is0
mul x15,\w0,x3
mul x13,x15,x19
adds xzr,\w0,x13
WML x13,x15,x20,\w1
WML x13,x15,x21,\w2
WML x13,x15,x22,\w3
.if \is0
adcs \wn,\wn,xzr
adc x16,xzr,xzr
.else
adcs \wn,\wn,x16
adc x17,xzr,xzr
.endif
umulh x13,x15,x19
adds \w1,\w1,x13
WMH x13,x15,x20,\w2
WMH x13,x15,x21,\w3
WMH x13,x15,x22,\wn
.if \is0
adc x16,x16,xzr
.else
adc x16,x17,xzr
.endif
.endm
.macro W20_MSTEP6 w0,w1,w2,w3,w4,w5,wn,is0
mul x26,\w0,x3
mul x17,x26,x19
adds xzr,\w0,x17
WML x17,x26,x20,\w1
WML x17,x26,x21,\w2
WML x17,x26,x22,\w3
WML x17,x26,x23,\w4
WML x17,x26,x24,\w5
.if \is0
adcs \wn,\wn,xzr
adc x27,xzr,xzr
.else
adcs \wn,\wn,x27
adc x28,xzr,xzr
.endif
umulh x17,x26,x19
adds \w1,\w1,x17
WMH x17,x26,x20,\w2
WMH x17,x26,x21,\w3
WMH x17,x26,x22,\w4
WMH x17,x26,x23,\w5
WMH x17,x26,x24,\wn
.if \is0
adc x27,x27,xzr
.else
adc x27,x28,xzr
.endif
.endm
.macro W20_MSTEP8 w0,w1,w2,w3,w4,w5,w6,w7,wn,is0
mul x0,\w0,x3
mul x1,x0,x19
adds xzr,\w0,x1
WML x1,x0,x20,\w1
WML x1,x0,x21,\w2
WML x1,x0,x22,\w3
WML x1,x0,x23,\w4
WML x1,x0,x24,\w5
WML x1,x0,x25,\w6
WML x1,x0,x26,\w7
.if \is0
adcs \wn,\wn,xzr
adc x2,xzr,xzr
.else
adcs \wn,\wn,x2
adc x4,xzr,xzr
.endif
umulh x1,x0,x19
adds \w1,\w1,x1
WMH x1,x0,x20,\w2
WMH x1,x0,x21,\w3
WMH x1,x0,x22,\w4
WMH x1,x0,x23,\w5
WMH x1,x0,x24,\w6
WMH x1,x0,x25,\w7
WMH x1,x0,x26,\wn
.if \is0
adc x2,x2,xzr
.else
adc x2,x4,xzr
.endif
.endm
.macro W20_DIAG ra,pl,ph,rlo,rhi
mul \pl,\ra,\ra
adcs \rlo,\rlo,\pl
umulh \ph,\ra,\ra
adcs \rhi,\rhi,\ph
.endm
.macro W20_SH2 ra,rb
lsr \ra,\ra,x5
lsl x10,\rb,x8
orr \ra,\ra,x10
.endm
.globl _w20_strip2_asm
.p2align 2
.type _w20_strip2_asm,%function
_w20_strip2_asm:
.Lloc__w20_strip2_asm:
ldr x4,[x1,#0]
cbz x4,.L_s2_slow
rbit x5,x4
clz x5,x5
cbnz x5,.L_s2_fast_sh
mov x9,xzr
.L_s2_cp0:
ldp x6,x7,[x1],#16
stp x6,x7,[x0],#16
add x9,x9,#2
cmp x9,x2
b.lo .L_s2_cp0
mov x0,#1
ret
.L_s2_fast_sh:
neg x8,x5
cmp x2,#8
b.eq .L_s2_sh8
cmp x2,#6
b.eq .L_s2_sh6
cmp x2,#4
b.ne .L_s2_slow
ldp x4,x6,[x1,#0]
ldp x7,x9,[x1,#16]
W20_SH2 x4,x6
W20_SH2 x6,x7
W20_SH2 x7,x9
lsr x9,x9,x5
stp x4,x6,[x0,#0]
stp x7,x9,[x0,#16]
mov x0,#1
ret
.L_s2_sh6:
ldp x4,x6,[x1,#0]
ldp x7,x9,[x1,#16]
ldp x11,x12,[x1,#32]
W20_SH2 x4,x6
W20_SH2 x6,x7
W20_SH2 x7,x9
W20_SH2 x9,x11
W20_SH2 x11,x12
lsr x12,x12,x5
stp x4,x6,[x0,#0]
stp x7,x9,[x0,#16]
stp x11,x12,[x0,#32]
mov x0,#1
ret
.L_s2_sh8:
ldp x4,x6,[x1,#0]
ldp x7,x9,[x1,#16]
ldp x11,x12,[x1,#32]
ldp x13,x14,[x1,#48]
W20_SH2 x4,x6
W20_SH2 x6,x7
W20_SH2 x7,x9
W20_SH2 x9,x11
W20_SH2 x11,x12
W20_SH2 x12,x13
W20_SH2 x13,x14
lsr x14,x14,x5
stp x4,x6,[x0,#0]
stp x7,x9,[x0,#16]
stp x11,x12,[x0,#32]
stp x13,x14,[x0,#48]
mov x0,#1
ret
.L_s2_slow:
mov x3,xzr
.L_s2_find:
cmp x3,x2
b.hs .L_s2_zero
ldr x4,[x1,x3,lsl #3]
cbnz x4,.L_s2_found
add x3,x3,#1
b .L_s2_find
.L_s2_zero:
mov x4,xzr
.L_s2_zloop:
cmp x4,x2
b.hs .L_s2_zret
str xzr,[x0,x4,lsl #3]
add x4,x4,#1
b .L_s2_zloop
.L_s2_zret:
mov x0,xzr
ret
.L_s2_found:
rbit x5,x4
clz x5,x5
sub x6,x2,x3
add x7,x1,x3,lsl #3
cbz x5,.L_s2_cw
neg x8,x5
mov x9,xzr
sub x10,x6,#1
.L_s2_shl:
cmp x9,x10
b.hs .L_s2_shlast
ldr x11,[x7,x9,lsl #3]
add x12,x9,#1
ldr x13,[x7,x12,lsl #3]
lsr x11,x11,x5
lsl x13,x13,x8
orr x11,x11,x13
str x11,[x0,x9,lsl #3]
mov x9,x12
b .L_s2_shl
.L_s2_shlast:
ldr x11,[x7,x10,lsl #3]
lsr x11,x11,x5
str x11,[x0,x10,lsl #3]
b .L_s2_zp
.L_s2_cw:
mov x9,xzr
.L_s2_cwl:
cmp x9,x6
b.hs .L_s2_zp
ldr x11,[x7,x9,lsl #3]
str x11,[x0,x9,lsl #3]
add x9,x9,#1
b .L_s2_cwl
.L_s2_zp:
mov x9,x6
.L_s2_zpl:
cmp x9,x2
b.hs .L_s2_ok
str xzr,[x0,x9,lsl #3]
add x9,x9,#1
b .L_s2_zpl
.L_s2_ok:
mov x0,#1
ret
.size _w20_strip2_asm,.-_w20_strip2_asm
.globl _w20_mont_sqr4_asm
.p2align 2
.type _w20_mont_sqr4_asm,%function
_w20_mont_sqr4_asm:
.Lloc__w20_mont_sqr4_asm:
sub sp,sp,#32
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
ldp x19,x20,[x1,#0]
ldp x21,x22,[x1,#16]
W20_MU x5,x14,x19,x20
W20_MS x6,x19,x21,x14
W20_MS x7,x19,x22,x14
mov x8,x14
mul x12,x20,x21
adds x7,x7,x12
WML x12,x20,x22,x8
adc x9,xzr,xzr
umulh x13,x20,x21
adds x8,x8,x13
WMH x13,x20,x22,x9
mul x12,x21,x22
adds x9,x9,x12
adc x10,xzr,xzr
umulh x13,x21,x22
adds x10,x10,x13
lsr x11,x10,#63
extr x10,x10,x9,#63
extr x9,x9,x8,#63
extr x8,x8,x7,#63
extr x7,x7,x6,#63
extr x6,x6,x5,#63
lsl x5,x5,#1
W20_MU x4,x13,x19,x19
adds x5,x5,x13
W20_DIAG x20,x12,x13,x6,x7
W20_DIAG x21,x12,x13,x8,x9
mul x12,x22,x22
adcs x10,x10,x12
umulh x13,x22,x22
adc x11,x11,x13
ldp x19,x20,[x2,#0]
ldp x21,x22,[x2,#16]
W20_MSTEP4 x4,x5,x6,x7,x8,1
W20_MSTEP4 x5,x6,x7,x8,x9,0
W20_MSTEP4 x6,x7,x8,x9,x10,0
W20_MSTEP4 x7,x8,x9,x10,x11,0
stp x8,x9,[x0,#0]
stp x10,x11,[x0,#16]
W20_L4A
add sp,sp,#32
ret
.size _w20_mont_sqr4_asm,.-_w20_mont_sqr4_asm
.globl _w20_mont_sqr6_asm
.p2align 2
.type _w20_mont_sqr6_asm,%function
_w20_mont_sqr6_asm:
.Lloc__w20_mont_sqr6_asm:
sub sp,sp,#80
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
W20_S8_HI
stp x27,x28,[sp,#64]
ldp x19,x20,[x1,#0]
ldp x21,x22,[x1,#16]
ldp x23,x24,[x1,#32]
W20_MU x5,x25,x19,x20
W20_MS x6,x19,x21,x25
W20_MS x7,x19,x22,x25
W20_MS x8,x19,x23,x25
W20_MS x9,x19,x24,x25
mov x10,x25
mul x16,x20,x21
adds x7,x7,x16
WML x16,x20,x22,x8
WML x16,x20,x23,x9
WML x16,x20,x24,x10
adc x11,xzr,xzr
umulh x17,x20,x21
adds x8,x8,x17
WMH x17,x20,x22,x9
WMH x17,x20,x23,x10
WMH x17,x20,x24,x11
mul x16,x21,x22
adds x9,x9,x16
WML x16,x21,x23,x10
WML x16,x21,x24,x11
adc x12,xzr,xzr
umulh x17,x21,x22
adds x10,x10,x17
WMH x17,x21,x23,x11
WMH x17,x21,x24,x12
mul x16,x22,x23
adds x11,x11,x16
WML x16,x22,x24,x12
adc x13,xzr,xzr
umulh x17,x22,x23
adds x12,x12,x17
WMH x17,x22,x24,x13
mul x16,x23,x24
adds x13,x13,x16
adc x14,xzr,xzr
umulh x17,x23,x24
adds x14,x14,x17
lsr x15,x14,#63
extr x14,x14,x13,#63
extr x13,x13,x12,#63
extr x12,x12,x11,#63
extr x11,x11,x10,#63
extr x10,x10,x9,#63
extr x9,x9,x8,#63
extr x8,x8,x7,#63
extr x7,x7,x6,#63
extr x6,x6,x5,#63
lsl x5,x5,#1
W20_MU x4,x17,x19,x19
adds x5,x5,x17
W20_DIAG x20,x16,x17,x6,x7
W20_DIAG x21,x16,x17,x8,x9
W20_DIAG x22,x16,x17,x10,x11
W20_DIAG x23,x16,x17,x12,x13
mul x16,x24,x24
adcs x14,x14,x16
umulh x17,x24,x24
adc x15,x15,x17
ldp x19,x20,[x2,#0]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
W20_MSTEP6 x4,x5,x6,x7,x8,x9,x10,1
W20_MSTEP6 x5,x6,x7,x8,x9,x10,x11,0
W20_MSTEP6 x6,x7,x8,x9,x10,x11,x12,0
W20_MSTEP6 x7,x8,x9,x10,x11,x12,x13,0
W20_MSTEP6 x8,x9,x10,x11,x12,x13,x14,0
W20_MSTEP6 x9,x10,x11,x12,x13,x14,x15,0
subs x1,x10,x19
sbcs x16,x11,x20
sbcs x17,x12,x21
sbcs x25,x13,x22
sbcs x26,x14,x23
sbcs x28,x15,x24
sbcs xzr,x27,xzr
csel x10,x1,x10,hs
csel x11,x16,x11,hs
csel x12,x17,x12,hs
csel x13,x25,x13,hs
csel x14,x26,x14,hs
csel x15,x28,x15,hs
stp x10,x11,[x0,#0]
stp x12,x13,[x0,#16]
stp x14,x15,[x0,#32]
W20_L8A
ldp x27,x28,[sp,#64]
add sp,sp,#80
ret
.size _w20_mont_sqr6_asm,.-_w20_mont_sqr6_asm
.globl _w20_mont_sqr8_asm
.p2align 2
.type _w20_mont_sqr8_asm,%function
_w20_mont_sqr8_asm:
.Lloc__w20_mont_sqr8_asm:
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
W20_S8_HI
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x29,x0
mov x30,x2
ldp x19,x20,[x1,#0]
ldp x21,x22,[x1,#16]
ldp x23,x24,[x1,#32]
ldp x25,x26,[x1,#48]
W20_MU x5,x2,x19,x20
W20_MS x6,x19,x21,x2
W20_MS x7,x19,x22,x2
W20_MS x8,x19,x23,x2
W20_MS x9,x19,x24,x2
W20_MS x10,x19,x25,x2
W20_MS x11,x19,x26,x2
mov x12,x2
mul x0,x20,x21
adds x7,x7,x0
WML x0,x20,x22,x8
WML x0,x20,x23,x9
WML x0,x20,x24,x10
WML x0,x20,x25,x11
WML x0,x20,x26,x12
adc x13,xzr,xzr
umulh x1,x20,x21
adds x8,x8,x1
WMH x1,x20,x22,x9
WMH x1,x20,x23,x10
WMH x1,x20,x24,x11
WMH x1,x20,x25,x12
WMH x1,x20,x26,x13
mul x0,x21,x22
adds x9,x9,x0
WML x0,x21,x23,x10
WML x0,x21,x24,x11
WML x0,x21,x25,x12
WML x0,x21,x26,x13
adc x14,xzr,xzr
umulh x1,x21,x22
adds x10,x10,x1
WMH x1,x21,x23,x11
WMH x1,x21,x24,x12
WMH x1,x21,x25,x13
WMH x1,x21,x26,x14
mul x0,x22,x23
adds x11,x11,x0
WML x0,x22,x24,x12
WML x0,x22,x25,x13
WML x0,x22,x26,x14
adc x15,xzr,xzr
umulh x1,x22,x23
adds x12,x12,x1
WMH x1,x22,x24,x13
WMH x1,x22,x25,x14
WMH x1,x22,x26,x15
mul x0,x23,x24
adds x13,x13,x0
WML x0,x23,x25,x14
WML x0,x23,x26,x15
adc x16,xzr,xzr
umulh x1,x23,x24
adds x14,x14,x1
WMH x1,x23,x25,x15
WMH x1,x23,x26,x16
mul x0,x24,x25
adds x15,x15,x0
WML x0,x24,x26,x16
adc x17,xzr,xzr
umulh x1,x24,x25
adds x16,x16,x1
WMH x1,x24,x26,x17
mul x0,x25,x26
adds x17,x17,x0
adc x27,xzr,xzr
umulh x1,x25,x26
adds x27,x27,x1
lsr x28,x27,#63
extr x27,x27,x17,#63
extr x17,x17,x16,#63
extr x16,x16,x15,#63
extr x15,x15,x14,#63
extr x14,x14,x13,#63
extr x13,x13,x12,#63
extr x12,x12,x11,#63
extr x11,x11,x10,#63
extr x10,x10,x9,#63
extr x9,x9,x8,#63
extr x8,x8,x7,#63
extr x7,x7,x6,#63
extr x6,x6,x5,#63
lsl x5,x5,#1
W20_MU x4,x1,x19,x19
adds x5,x5,x1
W20_DIAG x20,x0,x1,x6,x7
W20_DIAG x21,x0,x1,x8,x9
W20_DIAG x22,x0,x1,x10,x11
W20_DIAG x23,x0,x1,x12,x13
W20_DIAG x24,x0,x1,x14,x15
W20_DIAG x25,x0,x1,x16,x17
mul x0,x26,x26
adcs x27,x27,x0
umulh x1,x26,x26
adc x28,x28,x1
ldp x19,x20,[x30,#0]
ldp x21,x22,[x30,#16]
ldp x23,x24,[x30,#32]
ldp x25,x26,[x30,#48]
W20_MSTEP8 x4,x5,x6,x7,x8,x9,x10,x11,x12,1
W20_MSTEP8 x5,x6,x7,x8,x9,x10,x11,x12,x13,0
W20_MSTEP8 x6,x7,x8,x9,x10,x11,x12,x13,x14,0
W20_MSTEP8 x7,x8,x9,x10,x11,x12,x13,x14,x15,0
W20_MSTEP8 x8,x9,x10,x11,x12,x13,x14,x15,x16,0
W20_MSTEP8 x9,x10,x11,x12,x13,x14,x15,x16,x17,0
W20_MSTEP8 x10,x11,x12,x13,x14,x15,x16,x17,x27,0
W20_MSTEP8 x11,x12,x13,x14,x15,x16,x17,x27,x28,0
stp x12,x13,[x29,#0]
stp x14,x15,[x29,#16]
stp x16,x17,[x29,#32]
stp x27,x28,[x29,#48]
W20_L8A
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
ret
.size _w20_mont_sqr8_asm,.-_w20_mont_sqr8_asm
.p2align 2
.L_w20_lehmer_inner:
mov x2,#1
movz x3,#1,lsl #32
.L_li_loop:
WLP
WLP
WLP
WLP
b .L_li_loop
.L_li_done_even:
mov x4,xzr
br x12
.L_li_done_odd:
mov x4,#1
br x12
.p2align 2
.L_w20_lehmer_inner_ba:
mov x2,#1
movz x3,#1,lsl #32
udiv x4,x1,x0
msub x1,x4,x0,x1
madd x3,x4,x2,x3
cmp x1,x5
b.lo .L_li_done_odd
b .L_li_loop
.p2align 2
.L_w20_fb_step:
sub x5,x2,#1
.Lfb_findB:
ldr x6,[x1,x5,lsl #3]
cbnz x6,.Lfb_gotB
cbz x5,.Lfb_src_zero
sub x5,x5,#1
b .Lfb_findB
.Lfb_src_zero:
mov x0,xzr
br x12
.Lfb_gotB:
clz x8,x6
add x9,x5,#1
lsl x7,x9,#6
sub x7,x7,x8
sub x9,x3,x7
sub x3,x9,#32
cbz x8,.Lfb_bh0
lsl x7,x6,x8
cbz x5,.Lfb_bh_done
sub x10,x5,#1
ldr x11,[x1,x10,lsl #3]
neg x10,x8
lsr x11,x11,x10
orr x7,x7,x11
b .Lfb_bh_done
.Lfb_bh0:
mov x7,x6
.Lfb_bh_done:
lsr x7,x7,#32
add x7,x7,#1
udiv x6,x4,x7
lsr x7,x3,#6
and x8,x3,#63
mov x9,xzr
mov x10,xzr
cbz x8,.Lfb_loop0
mov x4,xzr
neg x11,x8
.Lfb_loop_sh:
add x3,x10,x7
cmp x3,x2
b.hs .Lfb_done
ldr x13,[x1,x10,lsl #3]
lsl x5,x13,x8
lsr x4,x4,x11
orr x5,x5,x4
mov x4,x13
W20_MU x13,x5,x6,x5
adds x13,x13,x9
adc x9,x5,xzr
ldr x5,[x0,x3,lsl #3]
subs x5,x5,x13
str x5,[x0,x3,lsl #3]
cinc x9,x9,lo
add x10,x10,#1
b .Lfb_loop_sh
.Lfb_loop0:
add x3,x10,x7
cmp x3,x2
b.hs .Lfb_done
ldr x5,[x1,x10,lsl #3]
W20_MU x13,x5,x6,x5
adds x13,x13,x9
adc x9,x5,xzr
ldr x5,[x0,x3,lsl #3]
subs x5,x5,x13
str x5,[x0,x3,lsl #3]
cinc x9,x9,lo
add x10,x10,#1
b .Lfb_loop0
.Lfb_done:
mov x0,#1
br x12
.globl _w20_gcd4_lehmer_asm
.p2align 2
.type _w20_gcd4_lehmer_asm,%function
_w20_gcd4_lehmer_asm:
.Lloc__w20_gcd4_lehmer_asm:
sub sp,sp,#240
stp x19,x20,[sp,#144]
stp x21,x22,[sp,#160]
stp x23,x24,[sp,#176]
stp x25,x26,[sp,#192]
stp x27,x28,[sp,#208]
stp x29,x30,[sp,#224]
str x0,[sp,#128]
ldp x19,x20,[x1,#0]
ldp x21,x22,[x1,#16]
ldp x23,x24,[x2,#0]
ldp x25,x26,[x2,#16]
W20_LT 4,4,x22,x26,x21,x25,.Lg4_k3
WLF x19,x23
WLM x20,x24
WLM x21,x25
WLL x22,x26
W20_N4 4,4,x19,x20,x21,x22,x23,x24,x25,x26
W20_FH 4,4,A,x0,256
W20_S4
W20_FA 4,4
W20_L4A
b .Lg4_k4
W20_FH 4,4,B,x1,256
W20_S4
W20_FB 4,4
W20_L4B
b .Lg4_k4
W20_R4 4,A,x19,x20,x21,x22
W20_R4 4,B,x23,x24,x25,x26
W20_LT 4,3,x21,x25,x20,x24,.Lg4_k2
WLF x19,x23
WLM x20,x24
WLL x21,x25
cbnz x11,.Lg4_chkB_3
cmp x21,#0
b.ge .Lg4_k3
negs x19,x19
W20_NG2 x20,x21
b .Lg4_k3
.Lg4_chkB_3:
cmp x25,#0
b.ge .Lg4_k3
negs x23,x23
W20_NG2 x24,x25
b .Lg4_k3
W20_FH 4,3,A,x0,192
stp x19,x20,[sp,#0]
stp x23,x24,[sp,#64]
str x21,[sp,#16]
str x25,[sp,#80]
W20_FA 4,3
ldp x19,x20,[sp,#0]
ldr x21,[sp,#16]
b .Lg4_k3
W20_FH 4,3,B,x1,192
stp x19,x20,[sp,#0]
stp x23,x24,[sp,#64]
str x21,[sp,#16]
str x25,[sp,#80]
W20_FB 4,3
ldp x23,x24,[sp,#64]
ldr x25,[sp,#80]
b .Lg4_k3
.Lg4_retA_3:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,xzr,[x0,#16]
b .Lg4_epilog
.Lg4_retB_3:
ldr x0,[sp,#128]
stp x23,x24,[x0,#0]
stp x25,xzr,[x0,#16]
b .Lg4_epilog
W20_LT 4,2,x20,x24,x19,x23,.Lg4_k1
WLF x19,x23
WLL x20,x24
cbnz x11,.Lg4_chkB_2
cmp x20,#0
b.ge .Lg4_k2
negs x19,x19
ngcs x20,x20
b .Lg4_k2
.Lg4_chkB_2:
cmp x24,#0
b.ge .Lg4_k2
negs x23,x23
ngcs x24,x24
b .Lg4_k2
W20_FH 4,2,A,x0,128
stp x19,x20,[sp,#0]
stp x23,x24,[sp,#64]
W20_FA 4,2
ldp x19,x20,[sp,#0]
b .Lg4_k2
W20_FH 4,2,B,x1,128
stp x19,x20,[sp,#0]
stp x23,x24,[sp,#64]
W20_FB 4,2
ldp x23,x24,[sp,#64]
b .Lg4_k2
.Lg4_retA_2:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp xzr,xzr,[x0,#16]
b .Lg4_epilog
.Lg4_retB_2:
ldr x0,[sp,#128]
stp x23,x24,[x0,#0]
stp xzr,xzr,[x0,#16]
b .Lg4_epilog
.Lg4_k1:
mov x1,x19
mov x2,x23
cbz x1,.Lg4_g64_retb
cbz x2,.Lg4_g64_reta
.Lg4_g64_loop:
udiv x3,x1,x2
msub x1,x3,x2,x1
cbz x1,.Lg4_g64_retb
udiv x3,x2,x1
msub x2,x3,x1,x2
cbnz x2,.Lg4_g64_loop
.Lg4_g64_reta:
mov x2,x1
.Lg4_g64_retb:
ldr x0,[sp,#128]
stp x2,xzr,[x0,#0]
stp xzr,xzr,[x0,#16]
.Lg4_epilog:
ldp x19,x20,[sp,#144]
ldp x21,x22,[sp,#160]
ldp x23,x24,[sp,#176]
ldp x25,x26,[sp,#192]
ldp x27,x28,[sp,#208]
ldp x29,x30,[sp,#224]
add sp,sp,#240
ret
.size _w20_gcd4_lehmer_asm,.-_w20_gcd4_lehmer_asm
.globl _w20_gcd6_lehmer_asm
.p2align 2
.type _w20_gcd6_lehmer_asm,%function
_w20_gcd6_lehmer_asm:
.Lloc__w20_gcd6_lehmer_asm:
sub sp,sp,#240
stp x19,x20,[sp,#144]
stp x21,x22,[sp,#160]
stp x23,x24,[sp,#176]
stp x25,x26,[sp,#192]
stp x27,x28,[sp,#208]
stp x29,x30,[sp,#224]
str x0,[sp,#128]
ldp x19,x20,[x1,#0]
ldp x21,x22,[x1,#16]
ldp x23,x24,[x1,#32]
ldp x25,x26,[x2,#0]
ldp x27,x28,[x2,#16]
ldp x29,x30,[x2,#32]
W20_LT 6,6,x24,x30,x23,x29,.Lg6_k5
WLF x19,x25
WLM x20,x26
WLM x21,x27
WLM x22,x28
WLM x23,x29
WLL x24,x30
cbnz x11,.Lg6_chkB_6
cmp x24,#0
b.ge .Lg6_k6
W20_NG4 x19,x20,x21,x22
W20_NG2 x23,x24
b .Lg6_k6
.Lg6_chkB_6:
cmp x30,#0
b.ge .Lg6_k6
W20_NG4 x25,x26,x27,x28
W20_NG2 x29,x30
b .Lg6_k6
W20_FH 6,6,A,x0,384
W20_S6
W20_FA 6,6
W20_L6A
b .Lg6_k6
W20_FH 6,6,B,x1,384
W20_S6
W20_FB 6,6
W20_L6B
b .Lg6_k6
W20_R6 6,A,x19,x20,x21,x22,x23,x24
W20_R6 6,B,x25,x26,x27,x28,x29,x30
W20_LT 6,5,x23,x29,x22,x28,.Lg6_k4
WLF x19,x25
WLM x20,x26
WLM x21,x27
WLM x22,x28
WLL x23,x29
cbnz x11,.Lg6_chkB_5
cmp x23,#0
b.ge .Lg6_k5
W20_NG4 x19,x20,x21,x22
ngcs x23,x23
b .Lg6_k5
.Lg6_chkB_5:
cmp x29,#0
b.ge .Lg6_k5
W20_NG4 x25,x26,x27,x28
ngcs x29,x29
b .Lg6_k5
W20_FH 6,5,A,x0,320
W20_S6_4
str x23,[sp,#32]
str x29,[sp,#96]
W20_FA 6,5
W20_L4A
ldr x23,[sp,#32]
b .Lg6_k5
W20_FH 6,5,B,x1,320
W20_S6_4
str x23,[sp,#32]
str x29,[sp,#96]
W20_FB 6,5
ldp x25,x26,[sp,#64]
ldp x27,x28,[sp,#80]
ldr x29,[sp,#96]
b .Lg6_k5
.Lg6_retA_5:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,x22,[x0,#16]
stp x23,xzr,[x0,#32]
b .Lg6_epilog
.Lg6_retB_5:
ldr x0,[sp,#128]
stp x25,x26,[x0,#0]
stp x27,x28,[x0,#16]
stp x29,xzr,[x0,#32]
b .Lg6_epilog
W20_LT 6,4,x22,x28,x21,x27,.Lg6_k3
WLF x19,x25
WLM x20,x26
WLM x21,x27
WLL x22,x28
cbnz x11,.Lg6_chkB_4
cmp x22,#0
b.ge .Lg6_k4
W20_NG4 x19,x20,x21,x22
b .Lg6_k4
.Lg6_chkB_4:
cmp x28,#0
b.ge .Lg6_k4
W20_NG4 x25,x26,x27,x28
b .Lg6_k4
W20_FH 6,4,A,x0,256
W20_S6_4
W20_FA 6,4
W20_L4A
b .Lg6_k4
W20_FH 6,4,B,x1,256
W20_S6_4
W20_FB 6,4
ldp x25,x26,[sp,#64]
ldp x27,x28,[sp,#80]
b .Lg6_k4
.Lg6_retA_4:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,x22,[x0,#16]
stp xzr,xzr,[x0,#32]
b .Lg6_epilog
.Lg6_retB_4:
ldr x0,[sp,#128]
stp x25,x26,[x0,#0]
stp x27,x28,[x0,#16]
stp xzr,xzr,[x0,#32]
b .Lg6_epilog
W20_LT 6,3,x21,x27,x20,x26,.Lg6_k2
WLF x19,x25
WLM x20,x26
WLL x21,x27
cbnz x11,.Lg6_chkB_3
cmp x21,#0
b.ge .Lg6_k3
negs x19,x19
W20_NG2 x20,x21
b .Lg6_k3
.Lg6_chkB_3:
cmp x27,#0
b.ge .Lg6_k3
negs x25,x25
W20_NG2 x26,x27
b .Lg6_k3
W20_FH 6,3,A,x0,192
stp x19,x20,[sp,#0]
stp x25,x26,[sp,#64]
str x21,[sp,#16]
str x27,[sp,#80]
W20_FA 6,3
ldp x19,x20,[sp,#0]
ldr x21,[sp,#16]
b .Lg6_k3
W20_FH 6,3,B,x1,192
stp x19,x20,[sp,#0]
stp x25,x26,[sp,#64]
str x21,[sp,#16]
str x27,[sp,#80]
W20_FB 6,3
ldp x25,x26,[sp,#64]
ldr x27,[sp,#80]
b .Lg6_k3
.Lg6_retA_3:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
b .Lg6_epilog
.Lg6_retB_3:
ldr x0,[sp,#128]
stp x25,x26,[x0,#0]
stp x27,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
b .Lg6_epilog
W20_LT 6,2,x20,x26,x19,x25,.Lg6_k1
WLF x19,x25
WLL x20,x26
cbnz x11,.Lg6_chkB_2
cmp x20,#0
b.ge .Lg6_k2
negs x19,x19
ngcs x20,x20
b .Lg6_k2
.Lg6_chkB_2:
cmp x26,#0
b.ge .Lg6_k2
negs x25,x25
ngcs x26,x26
b .Lg6_k2
W20_FH 6,2,A,x0,128
stp x19,x20,[sp,#0]
stp x25,x26,[sp,#64]
W20_FA 6,2
ldp x19,x20,[sp,#0]
b .Lg6_k2
W20_FH 6,2,B,x1,128
stp x19,x20,[sp,#0]
stp x25,x26,[sp,#64]
W20_FB 6,2
ldp x25,x26,[sp,#64]
b .Lg6_k2
.Lg6_retA_2:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
b .Lg6_epilog
.Lg6_retB_2:
ldr x0,[sp,#128]
stp x25,x26,[x0,#0]
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
b .Lg6_epilog
.Lg6_k1:
mov x1,x19
mov x2,x25
cbz x1,.Lg6_g64_retb
cbz x2,.Lg6_g64_reta
.Lg6_g64_loop:
udiv x3,x1,x2
msub x1,x3,x2,x1
cbz x1,.Lg6_g64_retb
udiv x3,x2,x1
msub x2,x3,x1,x2
cbnz x2,.Lg6_g64_loop
.Lg6_g64_reta:
mov x2,x1
.Lg6_g64_retb:
ldr x0,[sp,#128]
stp x2,xzr,[x0,#0]
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
.Lg6_epilog:
ldp x19,x20,[sp,#144]
ldp x21,x22,[sp,#160]
ldp x23,x24,[sp,#176]
ldp x25,x26,[sp,#192]
ldp x27,x28,[sp,#208]
ldp x29,x30,[sp,#224]
add sp,sp,#240
ret
.size _w20_gcd6_lehmer_asm,.-_w20_gcd6_lehmer_asm
.globl _w20_gcd8_lehmer_asm
.p2align 2
.type _w20_gcd8_lehmer_asm,%function
_w20_gcd8_lehmer_asm:
.Lloc__w20_gcd8_lehmer_asm:
sub sp,sp,#240
stp x19,x20,[sp,#144]
stp x21,x22,[sp,#160]
stp x23,x24,[sp,#176]
stp x25,x26,[sp,#192]
stp x27,x28,[sp,#208]
stp x29,x30,[sp,#224]
str x0,[sp,#128]
ldp x19,x20,[x1,#0]
ldp x21,x22,[x1,#16]
ldp x23,x24,[x1,#32]
ldp x25,x26,[x1,#48]
ldp x27,x28,[x2,#0]
ldp x29,x30,[x2,#16]
ldp x14,x15,[x2,#32]
ldp x16,x17,[x2,#48]
W20_LT 8,8,x26,x17,x25,x16,.Lg8_k7
WLF x19,x27
WLM x20,x28
WLM x21,x29
WLM x22,x30
WLM x23,x14
WLM x24,x15
WLM x25,x16
WLL x26,x17
cbnz x11,.Lg8_chkB_8
cmp x26,#0
b.ge .Lg8_k8
W20_NG4 x19,x20,x21,x22
W20_NG2 x23,x24
W20_NG2 x25,x26
b .Lg8_k8
.Lg8_chkB_8:
cmp x17,#0
b.ge .Lg8_k8
W20_NG4 x27,x28,x29,x30
W20_NG2 x14,x15
W20_NG2 x16,x17
b .Lg8_k8
W20_FH 8,8,A,x0,512
W20_S8_4
stp x23,x24,[sp,#32]
stp x14,x15,[sp,#96]
stp x25,x26,[sp,#48]
stp x16,x17,[sp,#112]
W20_FA 8,8
W20_L8A
b .Lg8_k8
W20_FH 8,8,B,x1,512
W20_S8_4
stp x23,x24,[sp,#32]
stp x14,x15,[sp,#96]
stp x25,x26,[sp,#48]
stp x16,x17,[sp,#112]
W20_FB 8,8
W20_L8B
b .Lg8_k8
W20_R8A 8
W20_R8B 8
W20_LT 8,7,x25,x16,x24,x15,.Lg8_k6
WLF x19,x27
WLM x20,x28
WLM x21,x29
WLM x22,x30
WLM x23,x14
WLM x24,x15
WLL x25,x16
cbnz x11,.Lg8_chkB_7
cmp x25,#0
b.ge .Lg8_k7
W20_NG4 x19,x20,x21,x22
W20_NG2 x23,x24
ngcs x25,x25
b .Lg8_k7
.Lg8_chkB_7:
cmp x16,#0
b.ge .Lg8_k7
W20_NG4 x27,x28,x29,x30
W20_NG2 x14,x15
ngcs x16,x16
b .Lg8_k7
W20_FH 8,7,A,x0,448
W20_S8_4
stp x23,x24,[sp,#32]
stp x14,x15,[sp,#96]
str x25,[sp,#48]
str x16,[sp,#112]
W20_FA 8,7
W20_L6A
ldr x25,[sp,#48]
b .Lg8_k7
W20_FH 8,7,B,x1,448
W20_S8_4
stp x23,x24,[sp,#32]
stp x14,x15,[sp,#96]
str x25,[sp,#48]
str x16,[sp,#112]
W20_FB 8,7
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
ldp x14,x15,[sp,#96]
ldr x16,[sp,#112]
b .Lg8_k7
.Lg8_retA_7:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,x22,[x0,#16]
stp x23,x24,[x0,#32]
stp x25,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_retB_7:
ldr x0,[sp,#128]
stp x27,x28,[x0,#0]
stp x29,x30,[x0,#16]
stp x14,x15,[x0,#32]
stp x16,xzr,[x0,#48]
b .Lg8_epilog
W20_LT 8,6,x24,x15,x23,x14,.Lg8_k5
WLF x19,x27
WLM x20,x28
WLM x21,x29
WLM x22,x30
WLM x23,x14
WLL x24,x15
cbnz x11,.Lg8_chkB_6
cmp x24,#0
b.ge .Lg8_k6
W20_NG4 x19,x20,x21,x22
W20_NG2 x23,x24
b .Lg8_k6
.Lg8_chkB_6:
cmp x15,#0
b.ge .Lg8_k6
W20_NG4 x27,x28,x29,x30
W20_NG2 x14,x15
b .Lg8_k6
W20_FH 8,6,A,x0,384
W20_S8_4
stp x23,x24,[sp,#32]
stp x14,x15,[sp,#96]
W20_FA 8,6
W20_L6A
b .Lg8_k6
W20_FH 8,6,B,x1,384
W20_S8_4
stp x23,x24,[sp,#32]
stp x14,x15,[sp,#96]
W20_FB 8,6
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
ldp x14,x15,[sp,#96]
b .Lg8_k6
.Lg8_retA_6:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,x22,[x0,#16]
stp x23,x24,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_retB_6:
ldr x0,[sp,#128]
stp x27,x28,[x0,#0]
stp x29,x30,[x0,#16]
stp x14,x15,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
W20_LT 8,5,x23,x14,x22,x30,.Lg8_k4
WLF x19,x27
WLM x20,x28
WLM x21,x29
WLM x22,x30
WLL x23,x14
cbnz x11,.Lg8_chkB_5
cmp x23,#0
b.ge .Lg8_k5
W20_NG4 x19,x20,x21,x22
ngcs x23,x23
b .Lg8_k5
.Lg8_chkB_5:
cmp x14,#0
b.ge .Lg8_k5
W20_NG4 x27,x28,x29,x30
ngcs x14,x14
b .Lg8_k5
W20_FH 8,5,A,x0,320
W20_S8_4
str x23,[sp,#32]
str x14,[sp,#96]
W20_FA 8,5
W20_L4A
ldr x23,[sp,#32]
b .Lg8_k5
W20_FH 8,5,B,x1,320
W20_S8_4
str x23,[sp,#32]
str x14,[sp,#96]
W20_FB 8,5
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
ldr x14,[sp,#96]
b .Lg8_k5
.Lg8_retA_5:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,x22,[x0,#16]
stp x23,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_retB_5:
ldr x0,[sp,#128]
stp x27,x28,[x0,#0]
stp x29,x30,[x0,#16]
stp x14,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
W20_LT 8,4,x22,x30,x21,x29,.Lg8_k3
WLF x19,x27
WLM x20,x28
WLM x21,x29
WLL x22,x30
cbnz x11,.Lg8_chkB_4
cmp x22,#0
b.ge .Lg8_k4
W20_NG4 x19,x20,x21,x22
b .Lg8_k4
.Lg8_chkB_4:
cmp x30,#0
b.ge .Lg8_k4
W20_NG4 x27,x28,x29,x30
b .Lg8_k4
W20_FH 8,4,A,x0,256
W20_S8_4
W20_FA 8,4
W20_L4A
b .Lg8_k4
W20_FH 8,4,B,x1,256
W20_S8_4
W20_FB 8,4
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
b .Lg8_k4
.Lg8_retA_4:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,x22,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_retB_4:
ldr x0,[sp,#128]
stp x27,x28,[x0,#0]
stp x29,x30,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
W20_LT 8,3,x21,x29,x20,x28,.Lg8_k2
WLF x19,x27
WLM x20,x28
WLL x21,x29
cbnz x11,.Lg8_chkB_3
cmp x21,#0
b.ge .Lg8_k3
negs x19,x19
W20_NG2 x20,x21
b .Lg8_k3
.Lg8_chkB_3:
cmp x29,#0
b.ge .Lg8_k3
negs x27,x27
W20_NG2 x28,x29
b .Lg8_k3
W20_FH 8,3,A,x0,192
stp x19,x20,[sp,#0]
stp x27,x28,[sp,#64]
str x21,[sp,#16]
str x29,[sp,#80]
W20_FA 8,3
ldp x19,x20,[sp,#0]
ldr x21,[sp,#16]
b .Lg8_k3
W20_FH 8,3,B,x1,192
stp x19,x20,[sp,#0]
stp x27,x28,[sp,#64]
str x21,[sp,#16]
str x29,[sp,#80]
W20_FB 8,3
ldp x27,x28,[sp,#64]
ldr x29,[sp,#80]
b .Lg8_k3
.Lg8_retA_3:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp x21,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_retB_3:
ldr x0,[sp,#128]
stp x27,x28,[x0,#0]
stp x29,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
W20_LT 8,2,x20,x28,x19,x27,.Lg8_k1
WLF x19,x27
WLL x20,x28
cbnz x11,.Lg8_chkB_2
cmp x20,#0
b.ge .Lg8_k2
negs x19,x19
ngcs x20,x20
b .Lg8_k2
.Lg8_chkB_2:
cmp x28,#0
b.ge .Lg8_k2
negs x27,x27
ngcs x28,x28
b .Lg8_k2
W20_FH 8,2,A,x0,128
stp x19,x20,[sp,#0]
stp x27,x28,[sp,#64]
W20_FA 8,2
ldp x19,x20,[sp,#0]
b .Lg8_k2
W20_FH 8,2,B,x1,128
stp x19,x20,[sp,#0]
stp x27,x28,[sp,#64]
W20_FB 8,2
ldp x27,x28,[sp,#64]
b .Lg8_k2
.Lg8_retA_2:
ldr x0,[sp,#128]
stp x19,x20,[x0,#0]
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_retB_2:
ldr x0,[sp,#128]
stp x27,x28,[x0,#0]
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_k1:
mov x1,x19
mov x2,x27
cbz x1,.Lg8_g64_retb
cbz x2,.Lg8_g64_reta
.Lg8_g64_loop:
udiv x3,x1,x2
msub x1,x3,x2,x1
cbz x1,.Lg8_g64_retb
udiv x3,x2,x1
msub x2,x3,x1,x2
cbnz x2,.Lg8_g64_loop
.Lg8_g64_reta:
mov x2,x1
.Lg8_g64_retb:
ldr x0,[sp,#128]
stp x2,xzr,[x0,#0]
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
.Lg8_epilog:
ldp x19,x20,[sp,#144]
ldp x21,x22,[sp,#160]
ldp x23,x24,[sp,#176]
ldp x25,x26,[sp,#192]
ldp x27,x28,[sp,#208]
ldp x29,x30,[sp,#224]
add sp,sp,#240
ret
.size _w20_gcd8_lehmer_asm,.-_w20_gcd8_lehmer_asm
.globl _w20_srt_leaf_198_asm
.p2align 2
.type _w20_srt_leaf_198_asm,%function
_w20_srt_leaf_198_asm:
.Lloc__w20_srt_leaf_198_asm:
sub sp,sp,#176
stp x19,x20,[sp,#128]
stp x21,x22,[sp,#144]
stp x29,x30,[sp,#160]
mov x19,x0
mov x20,x1
ldr x4,[x1,#0]
mov x5,x4
mov x6,#2
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
neg x21,x5
mov x0,sp
mov x1,x2
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr4_asm
add x0,sp,#64
add x1,sp,#0
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr4_asm
mov x0,x19
mov x1,x20
add x2,sp,#64
bl .Lloc__w20_gcd4_lehmer_asm
ldp x19,x20,[sp,#128]
ldp x21,x22,[sp,#144]
ldp x29,x30,[sp,#160]
add sp,sp,#176
ret
.size _w20_srt_leaf_198_asm,.-_w20_srt_leaf_198_asm
.globl _w20_srt_leaf_383_asm
.p2align 2
.type _w20_srt_leaf_383_asm,%function
_w20_srt_leaf_383_asm:
.Lloc__w20_srt_leaf_383_asm:
sub sp,sp,#176
stp x19,x20,[sp,#128]
stp x21,x22,[sp,#144]
stp x29,x30,[sp,#160]
mov x19,x0
mov x20,x1
ldr x4,[x1,#0]
mov x5,x4
mov x6,#2
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
neg x21,x5
mov x0,sp
mov x1,x2
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr6_asm
add x0,sp,#64
add x1,sp,#0
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr6_asm
add x0,sp,#0
add x1,sp,#64
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr6_asm
mov x0,x19
mov x1,x20
add x2,sp,#0
bl .Lloc__w20_gcd6_lehmer_asm
ldp x19,x20,[sp,#128]
ldp x21,x22,[sp,#144]
ldp x29,x30,[sp,#160]
add sp,sp,#176
ret
.size _w20_srt_leaf_383_asm,.-_w20_srt_leaf_383_asm
.globl _w20_srt_leaf_472_asm
.p2align 2
.type _w20_srt_leaf_472_asm,%function
_w20_srt_leaf_472_asm:
.Lloc__w20_srt_leaf_472_asm:
sub sp,sp,#176
stp x19,x20,[sp,#128]
stp x21,x22,[sp,#144]
stp x29,x30,[sp,#160]
mov x19,x0
mov x20,x1
ldr x4,[x1,#0]
mov x5,x4
mov x6,#2
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
msub x7,x4,x5,x6
mul x5,x5,x7
neg x21,x5
mov x0,sp
mov x1,x2
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr8_asm
add x0,sp,#64
add x1,sp,#0
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr8_asm
add x0,sp,#0
add x1,sp,#64
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr8_asm
add x0,sp,#64
add x1,sp,#0
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr8_asm
add x0,sp,#0
add x1,sp,#64
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr8_asm
add x0,sp,#64
add x1,sp,#0
mov x2,x20
mov x3,x21
bl .Lloc__w20_mont_sqr8_asm
mov x0,x19
mov x1,x20
add x2,sp,#64
bl .Lloc__w20_gcd8_lehmer_asm
ldp x19,x20,[sp,#128]
ldp x21,x22,[sp,#144]
ldp x29,x30,[sp,#160]
add sp,sp,#176
ret
.size _w20_srt_leaf_472_asm,.-_w20_srt_leaf_472_asm
