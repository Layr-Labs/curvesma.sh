.arch armv8.7-a+ls64
.text
.macro _g
W20_S8_4
p10
_M 25,48
_M 16,112
.endm
.macro _h
pf
p18
WLM x23,x14
WLM x24,x15
.endm
.macro _i
U8
W20_SH2 x9,x11
W20_SH2 x11,x12
.endm
.macro _j
_A 0,19
_A 1,20
add x2,sp,#64
.endm
.macro _l
p17
WLM x21,x27
WLM x22,x28
.endm
.macro _m
_C 19,20,0
_G 21,16
.endm
.macro _n
W20_NG4 x19,x20,x21,x22
ngcs x23,x23
.endm
.macro _o
mov x0,#1
ret
.endm
.macro _p
_G 0,128
p14
.endm
.macro _q
mov x2,#1
movz x3,#1,lsl #32
.endm
.macro _r
_F 23,24,1,32
_F 25,26,1,48
.endm
.macro _B a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro _J a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro _K a,b
cmp x\a,#\b
.endm
.macro _N
W20_MU x13,x5,x6,x5
_D 13,13,9
adc x9,x5,xzr
_J 5,0,3
subs x5,x5,x13
str x5,[x0,x3,lsl #3]
cinc x9,x9,lo
add x10,x10,#1
.endm
.macro _P
sub x7,x7,x12
sub x4,x4,x12
add x5,x5,x21
add x6,x6,x22
subs x3,x3,x20
add x20,x20,x8
.endm
.macro _Q
_X 14,14,13,63
_X 13,13,12,63
_X 12,12,11,63
_X 11,11,10,63
U2
lsl x5,x5,#1
.endm
.macro _R
p12
_A 2,20
p9
add x0,sp,#0
add x1,sp,#64
_A 2,20
.endm
.macro _T
_C 19,20,144
_C 21,22,160
U1
ret
.endm
.macro _V
_E 19,20,0
_E 21,22,16
W20_S8_HI
_E 27,28,64
.endm
.macro _W
W20_S8_4
p10
_E 25,26,48
_E 16,17,112
.endm
.macro _Y
negs x19,x19
W20_NG2 x20,x21
.endm
.macro _Z
_G 0,128
stp x2,xzr,[x0,#0]
.endm
.macro _a
negs x19,x19
ngcs x20,x20
.endm
.macro _b
udiv x3,x1,x2
_S 1,3,2,1
.endm
.macro _c
udiv x3,x2,x1
_S 2,3,1,2
.endm
.macro _d
p7
stp x21,xzr,[x0,#16]
.endm
.macro _e
_F 4,6,1,0
_F 7,9,1,16
.endm
.macro _f
_L 4,6,0,0
_L 7,9,0,16
.endm
.macro U0
sub sp,sp,#240
_E 19,20,144
_E 21,22,160
_E 23,24,176
_E 25,26,192
.endm
.macro U1
_C 23,24,176
_C 25,26,192
_C 27,28,208
_C 29,30,224
add sp,sp,#240
.endm
.macro U2
_X 10,10,9,63
_X 9,9,8,63
_X 8,8,7,63
_X 7,7,6,63
_X 6,6,5,63
.endm
.macro U3
sub sp,sp,#176
_E 19,20,128
_E 21,22,144
_E 29,30,160
_A 19,0
.endm
.macro U4
_A 20,1
ldr x4,[x1,#0]
_A 5,4
mov x6,#2
p6
.endm
.macro U5
p6
p6
neg x21,x5
mov x0,sp
_A 1,2
.endm
.macro U6
_C 19,20,128
_C 21,22,144
_C 29,30,160
add sp,sp,#176
.endm
.macro U7
_E 27,28,208
_E 29,30,224
_M 0,128
pe
.endm
.macro U8
W20_SH2 x4,x6
W20_SH2 x6,x7
W20_SH2 x7,x9
.endm
.macro U9
ldrsw x7,[x6,x0,lsl #2]
add x0,x6,x7
.endm
.macro U10
add x19,x19,#1
cmp x19,#729
.endm
.macro SYM_DECL name
.globl \name
\name:
.endm
.macro SYM_END name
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
_B 11,8,9,3
and x12,x9,#7
cbz x12,.Lb2
mov x13,#8
sub x12,x13,x12
cmp x10,x12
csel x12,x10,x12,lo
sub x10,x10,x12
tbz x12,#2,.L06
R2
R2
.L06:
tbz x12,#1,.L07
R2
.L07:
tbz x12,#0,.Lb2
R1
.Lb2:
_K 10,64
b.lo .L08
lsr x12,x10,#6
and x10,x10,#63
_B 13,11,12,9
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
.L08:
_K 10,16
b.lo .Lb4
lsr x12,x10,#4
and x10,x10,#15
_B 13,11,12,7
.L09:
R8
R8
cmp x11,x13
b.lo .L09
.Lb4:
tbz x10,#3,.L0a
R8
.L0a:
tbz x10,#2,.L0b
R2
R2
.L0b:
tbz x10,#1,.L0c
R2
.L0c:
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
.L0d:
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
b.ne .L0d
.Ld8:
ubfx x11,x12,#3,#8
cbz x11,.Ldt
.L0e:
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
b.ne .L0e
.Ldt:
and x11,x12,#7
cbz x11,.Ldd
.L0f:
ldr x0,[x9],#8
staddb w10,[x0]
subs x11,x11,#1
b.ne .L0f
.Ldd:
ret
SYM_END w15_e8_owner_drain
.p2align 4
SYM_DECL w20_s2_upper_level_loop_pb_batch
cbz x1,.LX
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
.LZ:
ldp x2,x19,[x25,#8]
cmp x19,#0
b.lt .Lw20us
ldp x3,x20,[x25,#24]
ldp x8,x9,[x25,#40]
cmp x8,#0
b.le .Lw20us
subs x3,x19,x3
b.lt .L00
ldp x7,x4,[x25,#56]
ldr x12,[x25,#80]
ldp x5,x6,[x25,#88]
ldp x21,x22,[x25,#104]
add x0,x19,#(1<<23)
tst x0,#-0x4000000000
b.ne .LP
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
b.ne .LZ
sub x0,x17,x28
lsr x0,x0,#6
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#80
ret
.LP:
cmp x3,x19
csel x16,x19,x3,gt
umulh x13,x16,x9
clz x14,x13
lsl x13,x13,x14
extr x13,x14,x13,#53
_J 13,27,13
sub x14,x7,x13
asr x0,x14,#32
add x15,x4,x13
cmp x0,x15,asr #32
b.gt .LQ
asr x1,x15,#32
mov x10,x3
mov x3,x16
st64b x0,[x17]
mov x3,x10
add x17,x17,#64
.LQ:
add x2,x2,#1
_P
b.ge .LP
b .Lw20us
.L00:
_K 20,0
b.ge .Lw20us
ldp x7,x4,[x25,#56]
ldr x12,[x25,#80]
ldp x5,x6,[x25,#88]
ldp x21,x22,[x25,#104]
.LS:
add x2,x2,#1
_P
b.ge .Lw20um
_K 20,0
b.lt .LS
b .Lw20us
.LX:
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
\op \a,x24,\a
\op \b,x25,\b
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
\op \a,x24,\a
\op \b,x25,\b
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
.macro Q o,a,b,r,xs:vararg
.irp x,\xs
W\x \o,\a,\b,\r
.endr
.endm
.macro WP0 o,a,b,r
.endm
.macro WP1 o,a,b,r
Q \o,\a,\b,\r,E0
.endm
.macro WP2 o,a,b,r
Q \o,\a,\b,\r,E0,K1
.endm
.macro WP3 o,a,b,r
Q \o,\a,\b,\r,E1
.endm
.macro WP4 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1
.endm
.macro WP5 o,a,b,r
Q \o,\a,\b,\r,E1,K1
.endm
.macro WP6 o,a,b,r
Q \o,\a,\b,\r,E0,K2
.endm
.macro WP7 o,a,b,r
Q \o,\a,\b,\r,E2
.endm
.macro WP8 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1
.endm
.macro WP9 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K1
.endm
.macro WP10 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K2
.endm
.macro WP11 o,a,b,r
Q \o,\a,\b,\r,E0,K3
.endm
.macro WP12 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1
.endm
.macro WP13 o,a,b,r
Q \o,\a,\b,\r,E1,K1,K2
.endm
.macro WP14 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K2,K1
.endm
.macro WP15 o,a,b,r
Q \o,\a,\b,\r,E1,K3
.endm
.macro WP16 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1
.endm
.macro WP17 o,a,b,r
Q \o,\a,\b,\r,E1,K1,K2,K1
.endm
.macro WP18 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K1,K2
.endm
.macro WP19 o,a,b,r
Q \o,\a,\b,\r,E2,K3
.endm
.macro WP20 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1
.endm
.macro WP21 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K1,K2,K1
.endm
.macro WP22 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K2,K1,K2
.endm
.macro WP23 o,a,b,r
Q \o,\a,\b,\r,E0,K3,K3
.endm
.macro WP24 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP25 o,a,b,r
Q \o,\a,\b,\r,E1,K1,K2,K1,K2
.endm
.macro WP26 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K2,K1,K2,K1
.endm
.macro WP27 o,a,b,r
Q \o,\a,\b,\r,E1,K3,K3
.endm
.macro WP28 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP29 o,a,b,r
Q \o,\a,\b,\r,E1,K1,K2,K1,K2,K1
.endm
.macro WP30 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K1,K2,K1,K2
.endm
.macro WP31 o,a,b,r
Q \o,\a,\b,\r,E2,K3,K3
.endm
.macro WP32 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP33 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1
.endm
.macro WP34 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2
.endm
.macro WP35 o,a,b,r
Q \o,\a,\b,\r,E0,K3,K3,K3
.endm
.macro WP36 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP37 o,a,b,r
Q \o,\a,\b,\r,E1,K1,K2,K1,K2,K1,K2
.endm
.macro WP38 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP39 o,a,b,r
Q \o,\a,\b,\r,E1,K3,K3,K3
.endm
.macro WP40 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP41 o,a,b,r
Q \o,\a,\b,\r,E1,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP42 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP43 o,a,b,r
Q \o,\a,\b,\r,E2,K3,K3,K3
.endm
.macro WP44 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP45 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP46 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP47 o,a,b,r
Q \o,\a,\b,\r,E0,K3,K3,K3,K3
.endm
.macro WP48 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP49 o,a,b,r
Q \o,\a,\b,\r,E1,K1,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP50 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP51 o,a,b,r
Q \o,\a,\b,\r,E1,K3,K3,K3,K3
.endm
.macro WP52 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP53 o,a,b,r
Q \o,\a,\b,\r,E1,K1,K2,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP54 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP55 o,a,b,r
Q \o,\a,\b,\r,E2,K3,K3,K3,K3
.endm
.macro WP56 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP57 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP58 o,a,b,r
Q \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP59 o,a,b,r
Q \o,\a,\b,\r,E0,K3,K3,K3,K3,K3
.endm
.macro WP60 o,a,b,r
Q \o,\a,\b,\r,E1,K2
.endm
.macro WP61 o,a,b,r
Q \o,\a,\b,\r,E3
.endm
.macro WP62 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K2
.endm
.macro WP63 o,a,b,r
Q \o,\a,\b,\r,E2,K2
.endm
.macro WP64 o,a,b,r
Q \o,\a,\b,\r,E0,K4
.endm
.macro WP65 o,a,b,r
Q \o,\a,\b,\r,E4
.endm
.macro WP66 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K2
.endm
.macro WP67 o,a,b,r
Q \o,\a,\b,\r,E1,K4
.endm
.macro WP68 o,a,b,r
Q \o,\a,\b,\r,E3,K2
.endm
.macro WP69 o,a,b,r
Q \o,\a,\b,\r,E5
.endm
.macro WP70 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K2,K2
.endm
.macro WP71 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K4
.endm
.macro WP72 o,a,b,r
Q \o,\a,\b,\r,E0,K4,K2
.endm
.macro WP73 o,a,b,r
Q \o,\a,\b,\r,E0,K6
.endm
.macro WP74 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K2,K2
.endm
.macro WP75 o,a,b,r
Q \o,\a,\b,\r,E1,K4,K2
.endm
.macro WP76 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K4
.endm
.macro WP77 o,a,b,r
Q \o,\a,\b,\r,E1,K6
.endm
.macro WP78 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K2,K2,K2
.endm
.macro WP79 o,a,b,r
Q \o,\a,\b,\r,E2,K2,K4
.endm
.macro WP80 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K4,K2
.endm
.macro WP81 o,a,b,r
Q \o,\a,\b,\r,E2,K6
.endm
.macro WP82 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K2,K2,K2
.endm
.macro WP83 o,a,b,r
Q \o,\a,\b,\r,E3,K2,K4
.endm
.macro WP84 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K4,K2
.endm
.macro WP85 o,a,b,r
Q \o,\a,\b,\r,E3,K6
.endm
.macro WP86 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K2,K2,K2,K2
.endm
.macro WP87 o,a,b,r
Q \o,\a,\b,\r,E2,K2,K4,K2
.endm
.macro WP88 o,a,b,r
Q \o,\a,\b,\r,E0,K4,K2,K4
.endm
.macro WP89 o,a,b,r
Q \o,\a,\b,\r,E4,K6
.endm
.macro WP90 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K2,K2,K2,K2
.endm
.macro WP91 o,a,b,r
Q \o,\a,\b,\r,E1,K4,K2,K4
.endm
.macro WP92 o,a,b,r
Q \o,\a,\b,\r,E3,K2,K4,K2
.endm
.macro WP93 o,a,b,r
Q \o,\a,\b,\r,E5,K6
.endm
.macro WP94 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K2,K2,K2,K2,K2
.endm
.macro WP95 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K4,K2,K4
.endm
.macro WP96 o,a,b,r
Q \o,\a,\b,\r,E0,K4,K2,K4,K2
.endm
.macro WP97 o,a,b,r
Q \o,\a,\b,\r,E0,K6,K6
.endm
.macro WP98 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K2,K2,K2,K2,K2
.endm
.macro WP99 o,a,b,r
Q \o,\a,\b,\r,E1,K4,K2,K4,K2
.endm
.macro WP100 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K4,K2,K4
.endm
.macro WP101 o,a,b,r
Q \o,\a,\b,\r,E1,K6,K6
.endm
.macro WP102 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K2,K2,K2,K2,K2,K2
.endm
.macro WP103 o,a,b,r
Q \o,\a,\b,\r,E2,K2,K4,K2,K4
.endm
.macro WP104 o,a,b,r
Q \o,\a,\b,\r,E0,K2,K4,K2,K4,K2
.endm
.macro WP105 o,a,b,r
Q \o,\a,\b,\r,E2,K6,K6
.endm
.macro WP106 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K2,K2,K2,K2,K2,K2
.endm
.macro WP107 o,a,b,r
Q \o,\a,\b,\r,E3,K2,K4,K2,K4
.endm
.macro WP108 o,a,b,r
Q \o,\a,\b,\r,E1,K2,K4,K2,K4,K2
.endm
.macro WP109 o,a,b,r
Q \o,\a,\b,\r,E3,K6,K6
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
.LC:
WTL0_A
.p2align 2
.LD:
WTL0_B
.p2align 2
.LF:
WTL1
.p2align 2
.Lx:
.macro WLT3_C s,w,t,pa,pb
.irp pc,0,1,2,3,4,5,6,7
.long .Lw20_t3\w\()_\s\()_\t\()_\pa\()_\pb\()_\pc - .Lx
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
.Lz:
.macro WLT4_D s,m,pa,pb,pc
.irp pd,0,1,2,3
.long .Lw20_t4_\s\()_\m\()_\pa\()_\pb\()_\pc\()_\pd - .Lz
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
.Lq:
.macro WLP s,m
.irp p,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109
.long .Lw20_pat_\s\()_\m\()_\p-.Lq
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
.Lh:
.long .LC - .Lh
.long .LD - .Lh
.long .LF - .Lh
.p2align 4
SYM_DECL w20_get_pp3_t3_ptr
_B 0,0,0,1
add x0,x0,x1
lsl x0,x0,#9
_B 0,0,2,6
_B 0,0,3,3
add x0,x0,x4
adr x6,.Lx
U9
ret
SYM_END w20_get_pp3_t3_ptr
.p2align 4
SYM_DECL w20_get_pp3_t4_ptr
lsl x0,x0,#8
_B 0,0,1,6
_B 0,0,2,4
_B 0,0,3,2
add x0,x0,x4
adr x6,.Lz
U9
ret
SYM_END w20_get_pp3_t4_ptr
.p2align 4
SYM_DECL w20_get_pp3_pat_ptr
mov x5,#110
madd x0,x0,x5,x1
adr x6,.Lq
U9
ret
SYM_END w20_get_pp3_pat_ptr
.p2align 4
SYM_DECL w20_get_pp3_sp_ptr
adr x6,.Lh
U9
ret
SYM_END w20_get_pp3_sp_ptr
.p2align 4
SYM_DECL w20_polx_init_p2_ring
cbz x0,.LU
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
cbz x20,.Lf
cbz x21,.Lf
cbz x23,.Lf
cbz x28,.Lf
mov x19,#0
.L01:
ldrb w10,[x23,x19]
ldrh w11,[x24,x19,lsl #1]
ldrb w12,[x23,x11]
ldrh w11,[x24,x11,lsl #1]
ldrb w13,[x23,x11]
orr w10,w10,w12,lsl #1
orr w10,w10,w13,lsl #2
strb w10,[sp,x19]
U10
b.lt .L01
add x30,sp,#736
mov x19,#0
.L02:
ldrb w10,[sp,x19]
ldrh w11,[x25,x19,lsl #1]
ldrb w12,[sp,x11]
ldrh w11,[x25,x11,lsl #1]
ldrb w13,[sp,x11]
orr w10,w10,w12,lsl #3
orr w10,w10,w13,lsl #6
strh w10,[x30,x19,lsl #1]
U10
b.lt .L02
add x14,sp,#2208
mov x19,#0
.L03:
ldrh w10,[x30,x19,lsl #1]
ldrh w11,[x26,x19,lsl #1]
ldrh w12,[x30,x11,lsl #1]
ldrh w11,[x26,x11,lsl #1]
ldrh w13,[x30,x11,lsl #1]
orr w10,w10,w12,lsl #9
orr w10,w10,w13,lsl #18
ldr w15,[x20,x10,lsl #2]
cmn w15,#1
b.eq .Lf
str w15,[x14,x19,lsl #2]
U10
b.lt .L03
ldp x8,x9,[x29,#64]
ldr x15,[x8]
mov x19,#0
.L04:
_B 2,27,19,4
ldp x0,x1,[x2]
_B 20,28,19,10
mov x23,#0
mov x24,x0
mov x25,x15
.L05:
_K 23,4
csel x24,x1,x24,eq
and x3,x24,#0xFFFF
lsr x24,x24,#16
and x4,x25,#7
lsr x25,x25,#8
ldr w7,[x14,x3,lsl #2]
lsl x7,x7,#3
madd x10,x7,x22,x21
_B 12,28,3,10
_B 30,20,23,4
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
_K 23,8
b.lt .L05
U10
b.lt .L04
mov x0,#0
b .LL
.Lf:
mov x0,#-1
.LL:
add sp,sp,#4096
add sp,sp,#1056
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
ret
.LU:
mov x0,#-1
ret
SYM_END w20_polx_init_p2_ring
.macro W22_END pb,c2,c1,c0,cr,cm
lsr x3,x16,#(\cr - 1)
extr x3,x3,x11,#(32 + \c0)
extr x3,x3,x10,#(32 + \c1)
extr x3,x3,x28,#(32 + \c2)
ldp x19,x17,[x17,#(16 * \cm)]
ldr x9,[x23,x3,lsl #3]
LD64_0 x9
ldr x8,[x19,x0,lsl #3]
br x8
.endm
.macro W22_LEAF pb,off,c2,c1,c0,cr,cm
ldp x2,x4,[x20,#\off]
add x24,x24,x2
add x25,x25,x4
W22_END \pb,\c2,\c1,\c0,\cr,\cm
.endm
.macro W22_DL3_FAST pb,c2,c1,c0,cr,nb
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
ldp x22,x30,[x20,#16]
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
ldp w4,w5,[x20,#8]
lsl x10,x10,#32
orr x10,x10,x4
lsl x11,x11,#32
orr x11,x11,x5
W22_END \pb,\c2,\c1,\c0,\cr,0
.p2align 4
.L_\pb\()_mp:
subs x16,x16,x14
b.lt .L_\pb\()_pu
add x14,x14,x15
adds x28,x28,x28,lsl #32
b.cs .L_\pb\()_c1
adds x10,x10,x10,lsl #32
b.cs .L_\pb\()_c01
adds x11,x11,x11,lsl #32
b.cs .L_\pb\()_c001
W22_LEAF \pb,64,\c2,\c1,\c0,\cr,0
.L_\pb\()_c001:
W22_LEAF \pb,80,\c2,\c1,\c0,\cr,1
.L_\pb\()_c01:
adds x11,x11,x30,lsl #32
b.cs .L_\pb\()_c011
W22_LEAF \pb,96,\c2,\c1,\c0,\cr,2
.L_\pb\()_c011:
W22_LEAF \pb,112,\c2,\c1,\c0,\cr,3
.L_\pb\()_c1:
adds x10,x10,x22,lsl #32
b.cs .L_\pb\()_c11
and x2,x22,#0xffffffff00000000
adds x11,x11,x2
b.cs .L_\pb\()_c101
W22_LEAF \pb,128,\c2,\c1,\c0,\cr,4
.L_\pb\()_c101:
W22_LEAF \pb,144,\c2,\c1,\c0,\cr,5
.L_\pb\()_c11:
and x2,x30,#0xffffffff00000000
adds x11,x11,x2
b.cs .L_\pb\()_c111
W22_LEAF \pb,160,\c2,\c1,\c0,\cr,6
.L_\pb\()_c111:
W22_LEAF \pb,176,\c2,\c1,\c0,\cr,7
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
_K 0,7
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
W22_DL3_FAST w22_dl3_fast_666_11,26,26,26,27,29
W22_DL3_FAST w22_dl3_fast_655_11,26,27,27,27,27
W22_DL3_FAST w22_dl3_fast_555_11,27,27,27,27,26
W22_DL3_FAST w22_dl3_fast_554_11,27,27,28,27,25
W22_DL3_FAST w22_dl3_fast_544_11,27,28,28,27,24
W22_DL3_FAST w22_dl3_fast_444_11,28,28,28,27,23
W22_DL3_FAST w22_dl3_fast_444_10,28,28,28,28,22
W22_DL3_FAST w22_dl3_fast_443_10,28,28,29,28,21
W22_DL3_FAST w22_dl3_fast_433_10,28,29,29,28,20
W22_DL3_FAST w22_dl3_fast_333_10,29,29,29,28,19
W22_DL3_FAST w22_dl3_fast_333_9,29,29,29,29,18
W22_DL3_FAST w22_dl3_fast_332_8,29,29,30,30,16
W22_DL3_FAST w22_dl3_fast_322_8,29,30,30,30,15
W22_DL3_FAST w22_dl3_fast_8k,29,29,30,33,13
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
.macro _E p1,p2,p3
stp x\p1,x\p2,[sp,#\p3]
.endm
.macro _C p1,p2,p3
ldp x\p1,x\p2,[sp,#\p3]
.endm
.macro _L p1,p2,p3,p4
stp x\p1,x\p2,[x\p3,#\p4]
.endm
.macro _F p1,p2,p3,p4
ldp x\p1,x\p2,[x\p3,#\p4]
.endm
.macro _G p1,p2
ldr x\p1,[sp,#\p2]
.endm
.macro _M p1,p2
str x\p1,[sp,#\p2]
.endm
.macro _A p1,p2
mov x\p1,x\p2
.endm
.macro _U p1,p2,p3
mul x\p1,x\p2,x\p3
.endm
.macro _D p1,p2,p3
adds x\p1,x\p2,x\p3
.endm
.macro _S p1,p2,p3,p4
msub x\p1,x\p2,x\p3,x\p4
.endm
.macro _X p1,p2,p3,p4
extr x\p1,x\p2,x\p3,#\p4
.endm
.macro _H p1,p2,p3
umulh x\p1,x\p2,x\p3
.endm
.macro p5
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
.endm
.macro p6
_S 7,4,5,6
_U 5,5,7
.endm
.macro p7
_G 0,128
_L 19,20,0,0
.endm
.macro p8
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
.endm
.macro p9
_A 3,21
bl .Le
.endm
.macro pe
_F 19,20,1,0
_F 21,22,1,16
.endm
.macro pf
WLF x19,x27
WLM x20,x28
.endm
.macro p10
_E 23,24,32
_E 14,15,96
.endm
.macro p11
W20_NG4 x19,x20,x21,x22
W20_NG2 x23,x24
.endm
.macro p12
add x0,sp,#64
add x1,sp,#0
.endm
.macro p13
_C 27,28,64
_C 29,30,80
.endm
.macro p14
_L 27,28,0,0
_L 29,30,0,16
.endm
.macro p15
stp xzr,xzr,[x0,#32]
b .Lg6_epilog
.endm
.macro p16
p7
_L 21,22,0,16
.endm
.macro p17
WLF x19,x25
WLM x20,x26
.endm
.macro p18
WLM x21,x29
WLM x22,x30
.endm
.macro p19
stp xzr,xzr,[x0,#32]
p5
.endm
.macro y0
_E 19,20,0
_E 23,24,64
.endm
.macro y1
W20_NG4 x27,x28,x29,x30
W20_NG2 x14,x15
.endm
.macro y2
_G 0,128
_L 25,26,0,0
.endm
.macro y3
_A 2,20
_A 3,21
.endm
.macro y4
_E 19,20,0
_E 25,26,64
.endm
.macro y5
_E 19,20,0
_E 27,28,64
.endm
.globl _w20_strip2_asm
.p2align 2
_w20_strip2_asm:
.Lv:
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
_K 2,8
b.eq .L_s2_sh8
_K 2,6
b.eq .L_s2_sh6
_K 2,4
b.ne .L_s2_slow
_e
U8
lsr x9,x9,x5
_f
_o
.L_s2_sh6:
_e
_F 11,12,1,32
_i
lsr x12,x12,x5
_f
_L 11,12,0,32
_o
.L_s2_sh8:
_e
_F 11,12,1,32
_F 13,14,1,48
_i
W20_SH2 x12,x13
W20_SH2 x13,x14
lsr x14,x14,x5
_f
_L 11,12,0,32
_L 13,14,0,48
_o
.L_s2_slow:
mov x3,xzr
.L_s2_find:
cmp x3,x2
b.hs .L_s2_zero
_J 4,1,3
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
_B 7,1,3,3
cbz x5,.L_s2_cw
neg x8,x5
mov x9,xzr
sub x10,x6,#1
.L_s2_shl:
cmp x9,x10
b.hs .L_s2_shlast
_J 11,7,9
add x12,x9,#1
_J 13,7,12
lsr x11,x11,x5
lsl x13,x13,x8
orr x11,x11,x13
str x11,[x0,x9,lsl #3]
_A 9,12
b .L_s2_shl
.L_s2_shlast:
_J 11,7,10
lsr x11,x11,x5
str x11,[x0,x10,lsl #3]
b .L_s2_zp
.L_s2_cw:
mov x9,xzr
.L_s2_cwl:
cmp x9,x6
b.hs .L_s2_zp
_J 11,7,9
str x11,[x0,x9,lsl #3]
add x9,x9,#1
b .L_s2_cwl
.L_s2_zp:
_A 9,6
.L_s2_zpl:
cmp x9,x2
b.hs .L_s2_ok
str xzr,[x0,x9,lsl #3]
add x9,x9,#1
b .L_s2_zpl
.L_s2_ok:
_o
.globl _w20_mont_sqr4_asm
.p2align 2
_w20_mont_sqr4_asm:
.L2:
sub sp,sp,#32
_E 19,20,0
_E 21,22,16
pe
W20_MU x5,x14,x19,x20
W20_MS x6,x19,x21,x14
W20_MS x7,x19,x22,x14
_A 8,14
_U 12,20,21
_D 7,7,12
WML x12,x20,x22,x8
adc x9,xzr,xzr
_H 13,20,21
_D 8,8,13
WMH x13,x20,x22,x9
_U 12,21,22
_D 9,9,12
adc x10,xzr,xzr
_H 13,21,22
_D 10,10,13
lsr x11,x10,#63
U2
lsl x5,x5,#1
W20_MU x4,x13,x19,x19
_D 5,5,13
W20_DIAG x20,x12,x13,x6,x7
W20_DIAG x21,x12,x13,x8,x9
_U 12,22,22
adcs x10,x10,x12
_H 13,22,22
adc x11,x11,x13
_F 19,20,2,0
_F 21,22,2,16
W20_MSTEP4 x4,x5,x6,x7,x8,1
W20_MSTEP4 x5,x6,x7,x8,x9,0
W20_MSTEP4 x6,x7,x8,x9,x10,0
W20_MSTEP4 x7,x8,x9,x10,x11,0
_L 8,9,0,0
_L 10,11,0,16
W20_L4A
add sp,sp,#32
ret
.globl _w20_mont_sqr6_asm
.p2align 2
_w20_mont_sqr6_asm:
.L0:
sub sp,sp,#80
_V
pe
_F 23,24,1,32
W20_MU x5,x25,x19,x20
W20_MS x6,x19,x21,x25
W20_MS x7,x19,x22,x25
W20_MS x8,x19,x23,x25
W20_MS x9,x19,x24,x25
_A 10,25
_U 16,20,21
_D 7,7,16
WML x16,x20,x22,x8
WML x16,x20,x23,x9
WML x16,x20,x24,x10
adc x11,xzr,xzr
_H 17,20,21
_D 8,8,17
WMH x17,x20,x22,x9
WMH x17,x20,x23,x10
WMH x17,x20,x24,x11
_U 16,21,22
_D 9,9,16
WML x16,x21,x23,x10
WML x16,x21,x24,x11
adc x12,xzr,xzr
_H 17,21,22
_D 10,10,17
WMH x17,x21,x23,x11
WMH x17,x21,x24,x12
_U 16,22,23
_D 11,11,16
WML x16,x22,x24,x12
adc x13,xzr,xzr
_H 17,22,23
_D 12,12,17
WMH x17,x22,x24,x13
_U 16,23,24
_D 13,13,16
adc x14,xzr,xzr
_H 17,23,24
_D 14,14,17
lsr x15,x14,#63
_Q
W20_MU x4,x17,x19,x19
_D 5,5,17
W20_DIAG x20,x16,x17,x6,x7
W20_DIAG x21,x16,x17,x8,x9
W20_DIAG x22,x16,x17,x10,x11
W20_DIAG x23,x16,x17,x12,x13
_U 16,24,24
adcs x14,x14,x16
_H 17,24,24
adc x15,x15,x17
_F 19,20,2,0
_F 21,22,2,16
_F 23,24,2,32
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
_L 10,11,0,0
_L 12,13,0,16
_L 14,15,0,32
W20_L8A
_C 27,28,64
add sp,sp,#80
ret
.globl _w20_mont_sqr8_asm
.p2align 2
_w20_mont_sqr8_asm:
.Le:
sub sp,sp,#96
_V
_E 29,30,80
_A 29,0
_A 30,2
pe
_r
W20_MU x5,x2,x19,x20
W20_MS x6,x19,x21,x2
W20_MS x7,x19,x22,x2
W20_MS x8,x19,x23,x2
W20_MS x9,x19,x24,x2
W20_MS x10,x19,x25,x2
W20_MS x11,x19,x26,x2
_A 12,2
_U 0,20,21
_D 7,7,0
WML x0,x20,x22,x8
WML x0,x20,x23,x9
WML x0,x20,x24,x10
WML x0,x20,x25,x11
WML x0,x20,x26,x12
adc x13,xzr,xzr
_H 1,20,21
_D 8,8,1
WMH x1,x20,x22,x9
WMH x1,x20,x23,x10
WMH x1,x20,x24,x11
WMH x1,x20,x25,x12
WMH x1,x20,x26,x13
_U 0,21,22
_D 9,9,0
WML x0,x21,x23,x10
WML x0,x21,x24,x11
WML x0,x21,x25,x12
WML x0,x21,x26,x13
adc x14,xzr,xzr
_H 1,21,22
_D 10,10,1
WMH x1,x21,x23,x11
WMH x1,x21,x24,x12
WMH x1,x21,x25,x13
WMH x1,x21,x26,x14
_U 0,22,23
_D 11,11,0
WML x0,x22,x24,x12
WML x0,x22,x25,x13
WML x0,x22,x26,x14
adc x15,xzr,xzr
_H 1,22,23
_D 12,12,1
WMH x1,x22,x24,x13
WMH x1,x22,x25,x14
WMH x1,x22,x26,x15
_U 0,23,24
_D 13,13,0
WML x0,x23,x25,x14
WML x0,x23,x26,x15
adc x16,xzr,xzr
_H 1,23,24
_D 14,14,1
WMH x1,x23,x25,x15
WMH x1,x23,x26,x16
_U 0,24,25
_D 15,15,0
WML x0,x24,x26,x16
adc x17,xzr,xzr
_H 1,24,25
_D 16,16,1
WMH x1,x24,x26,x17
_U 0,25,26
_D 17,17,0
adc x27,xzr,xzr
_H 1,25,26
_D 27,27,1
lsr x28,x27,#63
_X 27,27,17,63
_X 17,17,16,63
_X 16,16,15,63
_X 15,15,14,63
_Q
W20_MU x4,x1,x19,x19
_D 5,5,1
W20_DIAG x20,x0,x1,x6,x7
W20_DIAG x21,x0,x1,x8,x9
W20_DIAG x22,x0,x1,x10,x11
W20_DIAG x23,x0,x1,x12,x13
W20_DIAG x24,x0,x1,x14,x15
W20_DIAG x25,x0,x1,x16,x17
_U 0,26,26
adcs x27,x27,x0
_H 1,26,26
adc x28,x28,x1
_F 19,20,30,0
_F 21,22,30,16
_F 23,24,30,32
_F 25,26,30,48
W20_MSTEP8 x4,x5,x6,x7,x8,x9,x10,x11,x12,1
W20_MSTEP8 x5,x6,x7,x8,x9,x10,x11,x12,x13,0
W20_MSTEP8 x6,x7,x8,x9,x10,x11,x12,x13,x14,0
W20_MSTEP8 x7,x8,x9,x10,x11,x12,x13,x14,x15,0
W20_MSTEP8 x8,x9,x10,x11,x12,x13,x14,x15,x16,0
W20_MSTEP8 x9,x10,x11,x12,x13,x14,x15,x16,x17,0
W20_MSTEP8 x10,x11,x12,x13,x14,x15,x16,x17,x27,0
W20_MSTEP8 x11,x12,x13,x14,x15,x16,x17,x27,x28,0
_L 12,13,29,0
_L 14,15,29,16
_L 16,17,29,32
_L 27,28,29,48
W20_L8A
p13
add sp,sp,#96
ret
.p2align 2
.L_w20_lehmer_inner:
_q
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
_q
udiv x4,x1,x0
_S 1,4,0,1
madd x3,x4,x2,x3
cmp x1,x5
b.lo .L_li_done_odd
b .L_li_loop
.p2align 2
.L_w20_fb_step:
sub x5,x2,#1
.LK:
_J 6,1,5
cbnz x6,.LM
cbz x5,.Lt
sub x5,x5,#1
b .LK
.Lt:
mov x0,xzr
br x12
.LM:
clz x8,x6
add x9,x5,#1
lsl x7,x9,#6
sub x7,x7,x8
sub x9,x3,x7
sub x3,x9,#32
cbz x8,.LW
lsl x7,x6,x8
cbz x5,.Li
sub x10,x5,#1
_J 11,1,10
neg x10,x8
lsr x11,x11,x10
orr x7,x7,x11
b .Li
.LW:
_A 7,6
.Li:
lsr x7,x7,#32
add x7,x7,#1
udiv x6,x4,x7
lsr x7,x3,#6
and x8,x3,#63
mov x9,xzr
mov x10,xzr
cbz x8,.Lu
mov x4,xzr
neg x11,x8
.Lw:
add x3,x10,x7
cmp x3,x2
b.hs .LB
_J 13,1,10
lsl x5,x13,x8
lsr x4,x4,x11
orr x5,x5,x4
_A 4,13
_N
b .Lw
.Lu:
add x3,x10,x7
cmp x3,x2
b.hs .LB
_J 5,1,10
_N
b .Lu
.LB:
mov x0,#1
br x12
.globl _w20_gcd4_lehmer_asm
.p2align 2
_w20_gcd4_lehmer_asm:
.La:
U0
U7
_F 23,24,2,0
_F 25,26,2,16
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
_K 21,0
b.ge .Lg4_k3
_Y
b .Lg4_k3
.Lg4_chkB_3:
_K 25,0
b.ge .Lg4_k3
negs x23,x23
W20_NG2 x24,x25
b .Lg4_k3
W20_FH 4,3,A,x0,192
y0
_M 21,16
_M 25,80
W20_FA 4,3
_m
b .Lg4_k3
W20_FH 4,3,B,x1,192
y0
_M 21,16
_M 25,80
W20_FB 4,3
_C 23,24,64
_G 25,80
b .Lg4_k3
.Lg4_retA_3:
_d
b .Lg4_epilog
.Lg4_retB_3:
_G 0,128
_L 23,24,0,0
stp x25,xzr,[x0,#16]
b .Lg4_epilog
W20_LT 4,2,x20,x24,x19,x23,.Lg4_k1
WLF x19,x23
WLL x20,x24
cbnz x11,.Lg4_chkB_2
_K 20,0
b.ge .Lg4_k2
_a
b .Lg4_k2
.Lg4_chkB_2:
_K 24,0
b.ge .Lg4_k2
negs x23,x23
ngcs x24,x24
b .Lg4_k2
W20_FH 4,2,A,x0,128
y0
W20_FA 4,2
_C 19,20,0
b .Lg4_k2
W20_FH 4,2,B,x1,128
y0
W20_FB 4,2
_C 23,24,64
b .Lg4_k2
.Lg4_retA_2:
p7
stp xzr,xzr,[x0,#16]
b .Lg4_epilog
.Lg4_retB_2:
_G 0,128
_L 23,24,0,0
stp xzr,xzr,[x0,#16]
b .Lg4_epilog
.Lg4_k1:
_A 1,19
_A 2,23
cbz x1,.Lg4_g64_retb
cbz x2,.Lg4_g64_reta
.Lg4_g64_loop:
_b
cbz x1,.Lg4_g64_retb
_c
cbnz x2,.Lg4_g64_loop
.Lg4_g64_reta:
_A 2,1
.Lg4_g64_retb:
_Z
stp xzr,xzr,[x0,#16]
.Lg4_epilog:
_T
.globl _w20_gcd6_lehmer_asm
.p2align 2
_w20_gcd6_lehmer_asm:
.Lc:
U0
U7
_F 23,24,1,32
_F 25,26,2,0
_F 27,28,2,16
_F 29,30,2,32
W20_LT 6,6,x24,x30,x23,x29,.Lg6_k5
_l
WLM x23,x29
WLL x24,x30
cbnz x11,.Lg6_chkB_6
_K 24,0
b.ge .Lg6_k6
p11
b .Lg6_k6
.Lg6_chkB_6:
_K 30,0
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
_l
WLL x23,x29
cbnz x11,.Lg6_chkB_5
_K 23,0
b.ge .Lg6_k5
_n
b .Lg6_k5
.Lg6_chkB_5:
_K 29,0
b.ge .Lg6_k5
W20_NG4 x25,x26,x27,x28
ngcs x29,x29
b .Lg6_k5
W20_FH 6,5,A,x0,320
W20_S6_4
_M 23,32
_M 29,96
W20_FA 6,5
W20_L4A
_G 23,32
b .Lg6_k5
W20_FH 6,5,B,x1,320
W20_S6_4
_M 23,32
_M 29,96
W20_FB 6,5
_C 25,26,64
_C 27,28,80
_G 29,96
b .Lg6_k5
.Lg6_retA_5:
p16
stp x23,xzr,[x0,#32]
b .Lg6_epilog
.Lg6_retB_5:
y2
_L 27,28,0,16
stp x29,xzr,[x0,#32]
b .Lg6_epilog
W20_LT 6,4,x22,x28,x21,x27,.Lg6_k3
p17
WLM x21,x27
WLL x22,x28
cbnz x11,.Lg6_chkB_4
_K 22,0
b.ge .Lg6_k4
W20_NG4 x19,x20,x21,x22
b .Lg6_k4
.Lg6_chkB_4:
_K 28,0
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
_C 25,26,64
_C 27,28,80
b .Lg6_k4
.Lg6_retA_4:
p16
p15
.Lg6_retB_4:
y2
_L 27,28,0,16
p15
W20_LT 6,3,x21,x27,x20,x26,.Lg6_k2
p17
WLL x21,x27
cbnz x11,.Lg6_chkB_3
_K 21,0
b.ge .Lg6_k3
_Y
b .Lg6_k3
.Lg6_chkB_3:
_K 27,0
b.ge .Lg6_k3
negs x25,x25
W20_NG2 x26,x27
b .Lg6_k3
W20_FH 6,3,A,x0,192
y4
_M 21,16
_M 27,80
W20_FA 6,3
_m
b .Lg6_k3
W20_FH 6,3,B,x1,192
y4
_M 21,16
_M 27,80
W20_FB 6,3
_C 25,26,64
_G 27,80
b .Lg6_k3
.Lg6_retA_3:
_d
p15
.Lg6_retB_3:
y2
stp x27,xzr,[x0,#16]
p15
W20_LT 6,2,x20,x26,x19,x25,.Lg6_k1
WLF x19,x25
WLL x20,x26
cbnz x11,.Lg6_chkB_2
_K 20,0
b.ge .Lg6_k2
_a
b .Lg6_k2
.Lg6_chkB_2:
_K 26,0
b.ge .Lg6_k2
negs x25,x25
ngcs x26,x26
b .Lg6_k2
W20_FH 6,2,A,x0,128
y4
W20_FA 6,2
_C 19,20,0
b .Lg6_k2
W20_FH 6,2,B,x1,128
y4
W20_FB 6,2
_C 25,26,64
b .Lg6_k2
.Lg6_retA_2:
p7
p8
b .Lg6_epilog
.Lg6_retB_2:
y2
p8
b .Lg6_epilog
.Lg6_k1:
_A 1,19
_A 2,25
cbz x1,.Lg6_g64_retb
cbz x2,.Lg6_g64_reta
.Lg6_g64_loop:
_b
cbz x1,.Lg6_g64_retb
_c
cbnz x2,.Lg6_g64_loop
.Lg6_g64_reta:
_A 2,1
.Lg6_g64_retb:
_Z
p8
.Lg6_epilog:
_T
.globl _w20_gcd8_lehmer_asm
.p2align 2
_w20_gcd8_lehmer_asm:
.Ld:
U0
U7
_r
_F 27,28,2,0
_F 29,30,2,16
_F 14,15,2,32
_F 16,17,2,48
W20_LT 8,8,x26,x17,x25,x16,.Lg8_k7
_h
WLM x25,x16
WLL x26,x17
cbnz x11,.Lg8_chkB_8
_K 26,0
b.ge .Lg8_k8
p11
W20_NG2 x25,x26
b .Lg8_k8
.Lg8_chkB_8:
_K 17,0
b.ge .Lg8_k8
y1
W20_NG2 x16,x17
b .Lg8_k8
W20_FH 8,8,A,x0,512
_W
W20_FA 8,8
W20_L8A
b .Lg8_k8
W20_FH 8,8,B,x1,512
_W
W20_FB 8,8
W20_L8B
b .Lg8_k8
W20_R8A 8
W20_R8B 8
W20_LT 8,7,x25,x16,x24,x15,.Lg8_k6
_h
WLL x25,x16
cbnz x11,.Lg8_chkB_7
_K 25,0
b.ge .Lg8_k7
p11
ngcs x25,x25
b .Lg8_k7
.Lg8_chkB_7:
_K 16,0
b.ge .Lg8_k7
y1
ngcs x16,x16
b .Lg8_k7
W20_FH 8,7,A,x0,448
_g
W20_FA 8,7
W20_L6A
_G 25,48
b .Lg8_k7
W20_FH 8,7,B,x1,448
_g
W20_FB 8,7
p13
_C 14,15,96
_G 16,112
b .Lg8_k7
.Lg8_retA_7:
p16
_L 23,24,0,32
stp x25,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_retB_7:
_p
_L 14,15,0,32
stp x16,xzr,[x0,#48]
b .Lg8_epilog
W20_LT 8,6,x24,x15,x23,x14,.Lg8_k5
pf
p18
WLM x23,x14
WLL x24,x15
cbnz x11,.Lg8_chkB_6
_K 24,0
b.ge .Lg8_k6
p11
b .Lg8_k6
.Lg8_chkB_6:
_K 15,0
b.ge .Lg8_k6
y1
b .Lg8_k6
W20_FH 8,6,A,x0,384
W20_S8_4
p10
W20_FA 8,6
W20_L6A
b .Lg8_k6
W20_FH 8,6,B,x1,384
W20_S8_4
p10
W20_FB 8,6
p13
_C 14,15,96
b .Lg8_k6
.Lg8_retA_6:
p16
_L 23,24,0,32
p5
.Lg8_retB_6:
_p
_L 14,15,0,32
p5
W20_LT 8,5,x23,x14,x22,x30,.Lg8_k4
pf
p18
WLL x23,x14
cbnz x11,.Lg8_chkB_5
_K 23,0
b.ge .Lg8_k5
_n
b .Lg8_k5
.Lg8_chkB_5:
_K 14,0
b.ge .Lg8_k5
W20_NG4 x27,x28,x29,x30
ngcs x14,x14
b .Lg8_k5
W20_FH 8,5,A,x0,320
W20_S8_4
_M 23,32
_M 14,96
W20_FA 8,5
W20_L4A
_G 23,32
b .Lg8_k5
W20_FH 8,5,B,x1,320
W20_S8_4
_M 23,32
_M 14,96
W20_FB 8,5
p13
_G 14,96
b .Lg8_k5
.Lg8_retA_5:
p16
stp x23,xzr,[x0,#32]
p5
.Lg8_retB_5:
_p
stp x14,xzr,[x0,#32]
p5
W20_LT 8,4,x22,x30,x21,x29,.Lg8_k3
pf
WLM x21,x29
WLL x22,x30
cbnz x11,.Lg8_chkB_4
_K 22,0
b.ge .Lg8_k4
W20_NG4 x19,x20,x21,x22
b .Lg8_k4
.Lg8_chkB_4:
_K 30,0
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
p13
b .Lg8_k4
.Lg8_retA_4:
p16
p19
.Lg8_retB_4:
_p
p19
W20_LT 8,3,x21,x29,x20,x28,.Lg8_k2
pf
WLL x21,x29
cbnz x11,.Lg8_chkB_3
_K 21,0
b.ge .Lg8_k3
_Y
b .Lg8_k3
.Lg8_chkB_3:
_K 29,0
b.ge .Lg8_k3
negs x27,x27
W20_NG2 x28,x29
b .Lg8_k3
W20_FH 8,3,A,x0,192
y5
_M 21,16
_M 29,80
W20_FA 8,3
_m
b .Lg8_k3
W20_FH 8,3,B,x1,192
y5
_M 21,16
_M 29,80
W20_FB 8,3
_C 27,28,64
_G 29,80
b .Lg8_k3
.Lg8_retA_3:
_d
p19
.Lg8_retB_3:
_G 0,128
_L 27,28,0,0
stp x29,xzr,[x0,#16]
p19
W20_LT 8,2,x20,x28,x19,x27,.Lg8_k1
WLF x19,x27
WLL x20,x28
cbnz x11,.Lg8_chkB_2
_K 20,0
b.ge .Lg8_k2
_a
b .Lg8_k2
.Lg8_chkB_2:
_K 28,0
b.ge .Lg8_k2
negs x27,x27
ngcs x28,x28
b .Lg8_k2
W20_FH 8,2,A,x0,128
y5
W20_FA 8,2
_C 19,20,0
b .Lg8_k2
W20_FH 8,2,B,x1,128
y5
W20_FB 8,2
_C 27,28,64
b .Lg8_k2
.Lg8_retA_2:
p7
p8
p5
.Lg8_retB_2:
_G 0,128
_L 27,28,0,0
p8
p5
.Lg8_k1:
_A 1,19
_A 2,27
cbz x1,.Lg8_g64_retb
cbz x2,.Lg8_g64_reta
.Lg8_g64_loop:
_b
cbz x1,.Lg8_g64_retb
_c
cbnz x2,.Lg8_g64_loop
.Lg8_g64_reta:
_A 2,1
.Lg8_g64_retb:
_Z
p8
stp xzr,xzr,[x0,#48]
.Lg8_epilog:
_T
.globl _w20_srt_leaf_198_asm
.p2align 2
_w20_srt_leaf_198_asm:
.Lk:
U3
U4
p6
p6
U5
y3
bl .L2
p12
y3
bl .L2
_j
bl .La
U6
ret
.globl _w20_srt_leaf_383_asm
.p2align 2
_w20_srt_leaf_383_asm:
.Lm:
U3
U4
p6
p6
U5
y3
bl .L0
p12
y3
bl .L0
add x0,sp,#0
add x1,sp,#64
y3
bl .L0
_A 0,19
_A 1,20
add x2,sp,#0
bl .Lc
U6
ret
.globl _w20_srt_leaf_472_asm
.p2align 2
_w20_srt_leaf_472_asm:
.Lo:
U3
U4
p6
p6
U5
_A 2,20
p9
_R
p9
_R
p9
p12
_A 2,20
p9
_j
bl .Ld
U6
ret
