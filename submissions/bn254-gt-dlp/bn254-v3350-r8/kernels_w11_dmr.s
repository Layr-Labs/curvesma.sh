.arch armv8.7-a+ls64
.text
.macro Zn a,b,c
sub x\a,x\b,x\c
.endm
.macro Zz a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro Za a,b,c
add x\a,x\b,#\c
.endm
.macro Zo a,b,c
lsr x\a,x\b,#\c
.endm
.macro ZL a,b
adc x\a,x\b,xzr
.endm
.macro t a,p,o
str x\a,[x\p],#\o
.endm
.macro Z7 a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro Z5 a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro Z8 a,b
cmp x\a,x\b
.endm
.macro w a,p,i
ldrh w\a,[x\p,x\i,lsl #1]
.endm
.macro q a,b,c,s
add x\a,x\b,x\c,lsl #\s
.endm
.macro Z3 a,l
cbz x\a,\l
.endm
.macro Z4 a,l
cbnz x\a,\l
.endm
.macro W a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro E a,p,i
str x\a,[x\p,x\i,lsl #3]
.endm
.macro a a,i
cmp x\a,#\i
.endm
.macro A a,b
mov x\a,x\b
.endm
.macro n a,i
mov x\a,#\i
.endm
.macro p a,b,i
Za \a,\b,\i
.endm
.macro r a,b,c
add x\a,x\b,x\c
.endm
.macro y a,b,c
adds x\a,x\b,x\c
.endm
.macro v a,b,c
mul x\a,x\b,x\c
.endm
.macro C a,b,c
umulh x\a,x\b,x\c
.endm
.macro s a,b,p,o
ldp x\a,x\b,[x\p,#\o]
.endm
.macro k a,b,p,o
Zz \a,\b,\p,\o
.endm
.macro l a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro i a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro x a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro o a,o
ldr x\a,[sp,#\o]
.endm
.macro m a,o
str x\a,[sp,#\o]
.endm
.macro O a,b,c,s
extr x\a,x\b,x\c,#\s
.endm
.macro Zt a
.globl \a
\a:
.endm
.macro SYM_END a
.endm
.macro LD64_0 a
ld64b x0,[\a]
.endm
.macro ZX a
ld64b x2,[\a]
.endm
.macro Zx a,b
ldadd x21,\a,[\b]
.endm
.macro f
ld64b x0,[x11]
t 16,0,8
Za 16,16,1
t 16,1,8
Za 16,16,1
t 16,2,8
Za 16,16,1
t 16,3,8
Za 16,16,1
t 16,4,8
Za 16,16,1
t 16,5,8
Za 16,16,1
t 16,6,8
Za 16,16,1
t 16,7,8
Za 16,16,1
st64b x0,[x11]
Za 11,11,64
.endm
.macro e
ldp x0,x1,[x11]
t 16,0,8
Za 16,16,1
t 16,1,8
Za 16,16,1
stp x0,x1,[x11],#16
.endm
.macro c
ldr x14,[x11]
t 16,14,8
t 14,11,8
Za 16,16,1
.endm
.macro Zp a
adc x\a,xzr,xzr
.endm
.macro Z9 a
i 19,20,\a
.endm
.macro Zk a,b
add \a,sp,\b
.endm
.macro Zw a
mov x\a,xzr
.endm
.macro ZF a,b
k \a,\b,0,16
.endm
.macro ZR a,b,c
O \a,\b,\c,63
.endm
.macro ZM a
eor x5,x5,\a
.endm
.macro ZA a
l \a,28,64
.endm
.macro ZG
stp xzr,xzr,[x0,#32]
.endm
.macro ZH a,b,c,d
ZR \a,\a,\b
ZR \b,\b,\c
ZR \c,\c,\d
.endm
.macro ZI
b .Lg6_epilog
.endm
.macro ZS a,b
negs \a,\a
ngcs \b,\b
.endm
.macro Qq
p 2,2,1
Zn 7,7,12
Zn 4,4,12
r 5,5,21
r 6,6,22
subs x3,x3,x20
.endm
.macro Zr a,b,c,d
C \a,\b,\c
y \d,\d,\a
.endm
.macro Q9
o 0,128
stp x2,xzr,[x0,#0]
.endm
.macro ZN
i 27,28,64
.endm
.macro Zs a,b,c,d
v \a,\b,\c
y \d,\d,\a
.endm
.macro Qr
subs x5,x5,x13
E 5,0,3
cinc x9,x9,lo
p 10,10,1
.endm
.macro Qa
udiv x3,x1,x2
x 1,3,2,1
.endm
.macro Qb
udiv x3,x2,x1
x 2,3,1,2
.endm
.macro ZU
l 19,20,0
.endm
.macro Z2 a,b,c,d,e,f,g
s \a,\b,\c,\d
s \e,\f,\c,\g
.endm
.macro Q5
b .Lg4_epilog
.endm
.macro Qd
Zk x0,#64
Zk x1,#0
.endm
.macro Z_
i 25,26,64
.endm
.macro Q0
l 29,30,80
.endm
.macro Q1
l 25,26,64
.endm
.p2align 4
Zt b15_c3_build_b0row_ls64
Z3 4,.LQ
A 8,0
A 9,1
A 15,2
A 16,3
A 17,4
.LS:
Zn 10,15,9
Z8 17,10
csel x10,x17,x10,lo
Zn 17,17,10
q 11,8,9,3
and x12,x9,#7
Z3 12,.LC
n 13,8
Zn 12,13,12
Z8 10,12
csel x12,x10,x12,lo
Zn 10,10,12
tbz x12,#2,.Lr
e
e
.Lr:
tbz x12,#1,.Ls
e
.Ls:
tbz x12,#0,.LC
c
.LC:
a 10,64
b.lo .Lt
Zo 12,10,6
and x10,x10,#63
q 13,11,12,9
.p2align 4
.LU:
f
f
f
f
f
f
f
f
Z8 11,13
b.lo .LU
.Lt:
a 10,16
b.lo .LW
Zo 12,10,4
and x10,x10,#15
q 13,11,12,7
.Lu:
f
f
Z8 11,13
b.lo .Lu
.LW:
tbz x10,#3,.Lv
f
.Lv:
tbz x10,#2,.Lw
e
e
.Lw:
tbz x10,#1,.Lx
e
.Lx:
tbz x10,#0,.LX
c
.LX:
n 9,0
Z4 17,.LS
.LQ:
ret
SYM_END b15_c3_build_b0row_ls64
.p2align 4
Zt w15_e8_owner_drain
cbz x1,.LD
A 9,0
mov w10,w2
A 12,1
lsr x11,x12,#11
cbz x11,.LZ
.L00:
.rept 256
ld64b x0,[x9]
p 9,9,64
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
b.ne .L00
.LZ:
ubfx x11,x12,#3,#8
cbz x11,.Ldt
.L01:
ld64b x0,[x9]
p 9,9,64
staddb w10,[x0]
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
subs x11,x11,#1
b.ne .L01
.Ldt:
and x11,x12,#7
cbz x11,.LD
.L02:
ldr x0,[x9],#8
staddb w10,[x0]
subs x11,x11,#1
b.ne .L02
.LD:
ret
SYM_END w15_e8_owner_drain
.p2align 4
Zt w20_s2_upper_level_loop_pb_batch
cbz x1,.L03
stp x29,x30,[sp,#-80]!
Z9 16
i 21,22,32
i 25,26,48
ZN
A 25,0
A 26,1
A 27,2
A 17,3
A 28,3
.L04:
s 2,19,25,8
a 19,0
b.lt .Lw20us
Z2 3,20,25,24,8,9,40
a 8,0
b.le .Lw20us
subs x3,x19,x3
b.lt .L05
.macro Q
s 7,4,25,56
ldr x12,[x25,#80]
Z2 5,6,25,88,21,22,104
.endm
Q
add x0,x19,#(1<<23)
tst x0,#-0x4000000000
b.ne .LF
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
b.gt .L06
asr x1,x15,#32
st64b x0,[x17]
add x17,x17,#64
.L06:
add x2,x2,#1
sub x7,x7,x12
sub x4,x4,x12
add x5,x5,x21
add x6,x6,x22
subs x3,x3,x20
add x20,x20,x8
b.ge .Lw20um
.Lw20us:
p 25,25,120
subs x26,x26,#1
b.ne .L04
Zn 0,17,28
Zo 0,0,6
ZA 27
l 25,26,48
l 21,22,32
l 19,20,16
ldp x29,x30,[sp],#80
ret
.LF:
cmp x3,x19
csel x16,x19,x3,gt
C 13,16,9
clz x14,x13
lsl x13,x13,x14
O 13,14,13,53
W 13,27,13
Zn 14,7,13
asr x0,x14,#32
r 15,4,13
cmp x0,x15,asr #32
b.gt .L07
asr x1,x15,#32
A 10,3
A 3,16
st64b x0,[x17]
A 3,10
p 17,17,64
.L07:
Qq
r 20,20,8
b.ge .LF
b .Lw20us
.L05:
a 20,0
b.ge .Lw20us
Q
.L08:
Qq
r 20,20,8
b.ge .Lw20um
a 20,0
b.lt .L08
b .Lw20us
.L03:
n 0,0
ret
SYM_END w20_s2_upper_level_loop_pb_batch
.macro WE0 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
Zx \d,\b
str \c,[\d]
.endm
.macro WE1 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
Zx \d,\b
str \c,[\d]
.endm
.macro WE2 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #1
\a \c,\c,x27,lsl #1
Zx \d,\b
str \c,[\d]
.endm
.macro WE3 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x12
\a \c,\c,x13
Zx \d,\b
str \c,[\d]
.endm
.macro WE4 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
Zx \d,\b
str \c,[\d]
.endm
.macro WE5 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
Zx \d,\b
str \c,[\d]
.endm
.macro WK1 a,b,c,d
\a \b,\b,x26
\a \c,\c,x27
Zx \d,\b
str \c,[\d]
.endm
.macro WK2 a,b,c,d
\a \b,\b,x26,lsl #1
\a \c,\c,x27,lsl #1
Zx \d,\b
str \c,[\d]
.endm
.macro WK3 a,b,c,d
\a \b,\b,x12
\a \c,\c,x13
Zx \d,\b
str \c,[\d]
.endm
.macro WK4 a,b,c,d
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
Zx \d,\b
str \c,[\d]
.endm
.macro WK6 a,b,c,d
\a \b,\b,x12,lsl #1
\a \c,\c,x13,lsl #1
Zx \d,\b
str \c,[\d]
.endm
.macro WTL0_A
ZX x1
br x8
.endm
.macro WTL0_B
LD64_0 x9
br x0
.endm
.macro WTL04_A
add x0,x9,#64
ZX x0
br x1
.endm
.macro WTL04_B
Za 8,1,64
LD64_0 x8
br x9
.endm
.macro WT4_B_CONT
Za 9,0,64
LD64_0 x9
br x0
.endm
.macro WT4_A_CONT
Za 1,8,64
ZX x1
br x8
.endm
.macro ZD
br x29
.endm
.macro d o,a,b,r,xs:vararg
.irp x,\xs
W\x \o,\a,\b,\r
.endr
.endm
.macro WP0 o,a,b,r
.endm
.macro WP1 o,a,b,r
d \o,\a,\b,\r,E0
.endm
.macro WP2 o,a,b,r
d \o,\a,\b,\r,E0,K1
.endm
.macro WP3 o,a,b,r
d \o,\a,\b,\r,E1
.endm
.macro WP4 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1
.endm
.macro WP5 o,a,b,r
d \o,\a,\b,\r,E1,K1
.endm
.macro WP6 o,a,b,r
d \o,\a,\b,\r,E0,K2
.endm
.macro WP7 o,a,b,r
d \o,\a,\b,\r,E2
.endm
.macro WP8 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1
.endm
.macro WP9 o,a,b,r
d \o,\a,\b,\r,E0,K2,K1
.endm
.macro WP10 o,a,b,r
d \o,\a,\b,\r,E0,K1,K2
.endm
.macro WP11 o,a,b,r
d \o,\a,\b,\r,E0,K3
.endm
.macro WP12 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1
.endm
.macro WP13 o,a,b,r
d \o,\a,\b,\r,E1,K1,K2
.endm
.macro WP14 o,a,b,r
d \o,\a,\b,\r,E0,K1,K2,K1
.endm
.macro WP15 o,a,b,r
d \o,\a,\b,\r,E1,K3
.endm
.macro WP16 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1
.endm
.macro WP17 o,a,b,r
d \o,\a,\b,\r,E1,K1,K2,K1
.endm
.macro WP18 o,a,b,r
d \o,\a,\b,\r,E0,K2,K1,K2
.endm
.macro WP19 o,a,b,r
d \o,\a,\b,\r,E2,K3
.endm
.macro WP20 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1
.endm
.macro WP21 o,a,b,r
d \o,\a,\b,\r,E0,K2,K1,K2,K1
.endm
.macro WP22 o,a,b,r
d \o,\a,\b,\r,E0,K1,K2,K1,K2
.endm
.macro WP23 o,a,b,r
d \o,\a,\b,\r,E0,K3,K3
.endm
.macro WP24 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP25 o,a,b,r
d \o,\a,\b,\r,E1,K1,K2,K1,K2
.endm
.macro WP26 o,a,b,r
d \o,\a,\b,\r,E0,K1,K2,K1,K2,K1
.endm
.macro WP27 o,a,b,r
d \o,\a,\b,\r,E1,K3,K3
.endm
.macro WP28 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP29 o,a,b,r
d \o,\a,\b,\r,E1,K1,K2,K1,K2,K1
.endm
.macro WP30 o,a,b,r
d \o,\a,\b,\r,E0,K2,K1,K2,K1,K2
.endm
.macro WP31 o,a,b,r
d \o,\a,\b,\r,E2,K3,K3
.endm
.macro WP32 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP33 o,a,b,r
d \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1
.endm
.macro WP34 o,a,b,r
d \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2
.endm
.macro WP35 o,a,b,r
d \o,\a,\b,\r,E0,K3,K3,K3
.endm
.macro WP36 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP37 o,a,b,r
d \o,\a,\b,\r,E1,K1,K2,K1,K2,K1,K2
.endm
.macro WP38 o,a,b,r
d \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP39 o,a,b,r
d \o,\a,\b,\r,E1,K3,K3,K3
.endm
.macro WP40 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP41 o,a,b,r
d \o,\a,\b,\r,E1,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP42 o,a,b,r
d \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP43 o,a,b,r
d \o,\a,\b,\r,E2,K3,K3,K3
.endm
.macro WP44 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP45 o,a,b,r
d \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP46 o,a,b,r
d \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP47 o,a,b,r
d \o,\a,\b,\r,E0,K3,K3,K3,K3
.endm
.macro WP48 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP49 o,a,b,r
d \o,\a,\b,\r,E1,K1,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP50 o,a,b,r
d \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP51 o,a,b,r
d \o,\a,\b,\r,E1,K3,K3,K3,K3
.endm
.macro WP52 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP53 o,a,b,r
d \o,\a,\b,\r,E1,K1,K2,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP54 o,a,b,r
d \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP55 o,a,b,r
d \o,\a,\b,\r,E2,K3,K3,K3,K3
.endm
.macro WP56 o,a,b,r
d \o,\a,\b,\r,E0,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1,K1
.endm
.macro WP57 o,a,b,r
d \o,\a,\b,\r,E0,K2,K1,K2,K1,K2,K1,K2,K1,K2,K1
.endm
.macro WP58 o,a,b,r
d \o,\a,\b,\r,E0,K1,K2,K1,K2,K1,K2,K1,K2,K1,K2
.endm
.macro WP59 o,a,b,r
d \o,\a,\b,\r,E0,K3,K3,K3,K3,K3
.endm
.macro WP60 o,a,b,r
d \o,\a,\b,\r,E1,K2
.endm
.macro WP61 o,a,b,r
d \o,\a,\b,\r,E3
.endm
.macro WP62 o,a,b,r
d \o,\a,\b,\r,E0,K2,K2
.endm
.macro WP63 o,a,b,r
d \o,\a,\b,\r,E2,K2
.endm
.macro WP64 o,a,b,r
d \o,\a,\b,\r,E0,K4
.endm
.macro WP65 o,a,b,r
d \o,\a,\b,\r,E4
.endm
.macro WP66 o,a,b,r
d \o,\a,\b,\r,E1,K2,K2
.endm
.macro WP67 o,a,b,r
d \o,\a,\b,\r,E1,K4
.endm
.macro WP68 o,a,b,r
d \o,\a,\b,\r,E3,K2
.endm
.macro WP69 o,a,b,r
d \o,\a,\b,\r,E5
.endm
.macro WP70 o,a,b,r
d \o,\a,\b,\r,E0,K2,K2,K2
.endm
.macro WP71 o,a,b,r
d \o,\a,\b,\r,E0,K2,K4
.endm
.macro WP72 o,a,b,r
d \o,\a,\b,\r,E0,K4,K2
.endm
.macro WP73 o,a,b,r
d \o,\a,\b,\r,E0,K6
.endm
.macro WP74 o,a,b,r
d \o,\a,\b,\r,E1,K2,K2,K2
.endm
.macro WP75 o,a,b,r
d \o,\a,\b,\r,E1,K4,K2
.endm
.macro WP76 o,a,b,r
d \o,\a,\b,\r,E1,K2,K4
.endm
.macro WP77 o,a,b,r
d \o,\a,\b,\r,E1,K6
.endm
.macro WP78 o,a,b,r
d \o,\a,\b,\r,E0,K2,K2,K2,K2
.endm
.macro WP79 o,a,b,r
d \o,\a,\b,\r,E2,K2,K4
.endm
.macro WP80 o,a,b,r
d \o,\a,\b,\r,E0,K2,K4,K2
.endm
.macro WP81 o,a,b,r
d \o,\a,\b,\r,E2,K6
.endm
.macro WP82 o,a,b,r
d \o,\a,\b,\r,E1,K2,K2,K2,K2
.endm
.macro WP83 o,a,b,r
d \o,\a,\b,\r,E3,K2,K4
.endm
.macro WP84 o,a,b,r
d \o,\a,\b,\r,E1,K2,K4,K2
.endm
.macro WP85 o,a,b,r
d \o,\a,\b,\r,E3,K6
.endm
.macro WP86 o,a,b,r
d \o,\a,\b,\r,E0,K2,K2,K2,K2,K2
.endm
.macro WP87 o,a,b,r
d \o,\a,\b,\r,E2,K2,K4,K2
.endm
.macro WP88 o,a,b,r
d \o,\a,\b,\r,E0,K4,K2,K4
.endm
.macro WP89 o,a,b,r
d \o,\a,\b,\r,E4,K6
.endm
.macro WP90 o,a,b,r
d \o,\a,\b,\r,E1,K2,K2,K2,K2,K2
.endm
.macro WP91 o,a,b,r
d \o,\a,\b,\r,E1,K4,K2,K4
.endm
.macro WP92 o,a,b,r
d \o,\a,\b,\r,E3,K2,K4,K2
.endm
.macro WP93 o,a,b,r
d \o,\a,\b,\r,E5,K6
.endm
.macro WP94 o,a,b,r
d \o,\a,\b,\r,E0,K2,K2,K2,K2,K2,K2
.endm
.macro WP95 o,a,b,r
d \o,\a,\b,\r,E0,K2,K4,K2,K4
.endm
.macro WP96 o,a,b,r
d \o,\a,\b,\r,E0,K4,K2,K4,K2
.endm
.macro WP97 o,a,b,r
d \o,\a,\b,\r,E0,K6,K6
.endm
.macro WP98 o,a,b,r
d \o,\a,\b,\r,E1,K2,K2,K2,K2,K2,K2
.endm
.macro WP99 o,a,b,r
d \o,\a,\b,\r,E1,K4,K2,K4,K2
.endm
.macro WP100 o,a,b,r
d \o,\a,\b,\r,E1,K2,K4,K2,K4
.endm
.macro WP101 o,a,b,r
d \o,\a,\b,\r,E1,K6,K6
.endm
.macro WP102 o,a,b,r
d \o,\a,\b,\r,E0,K2,K2,K2,K2,K2,K2,K2
.endm
.macro WP103 o,a,b,r
d \o,\a,\b,\r,E2,K2,K4,K2,K4
.endm
.macro WP104 o,a,b,r
d \o,\a,\b,\r,E0,K2,K4,K2,K4,K2
.endm
.macro WP105 o,a,b,r
d \o,\a,\b,\r,E2,K6,K6
.endm
.macro WP106 o,a,b,r
d \o,\a,\b,\r,E1,K2,K2,K2,K2,K2,K2,K2
.endm
.macro WP107 o,a,b,r
d \o,\a,\b,\r,E3,K2,K4,K2,K4
.endm
.macro WP108 o,a,b,r
d \o,\a,\b,\r,E1,K2,K4,K2,K4,K2
.endm
.macro WP109 o,a,b,r
d \o,\a,\b,\r,E3,K6,K6
.endm
.macro WT3_PAIR s,op,t,pa,pb,pc
.Lw20_t3a_\s\()_\t\()_\pa\()_\pb\()_\pc:
WP\pa \op,x2,x3,x8
WP\pb \op,x4,x5,x8
WP\pc \op,x6,x7,x8
.if \t == 0
WTL0_A
.elseif \t == 1
ZD
.else
WTL04_A
.endif
.Lw20_t3b_\s\()_\t\()_\pa\()_\pb\()_\pc:
WP\pa \op,x2,x3,x0
WP\pb \op,x4,x5,x0
WP\pc \op,x6,x7,x0
.if \t == 0
WTL0_B
.elseif \t == 1
ZD
.else
WTL04_B
.endif
.endm
.macro WT3_C a,b,c,d,e
.irp pc,0,1,2,3,4,5,6,7
WT3_PAIR \a,\b,\c,\d,\e,\pc
.endr
.endm
.macro WT3_B a,b,c,d
.irp pb,0,1,2,3,4,5,6,7
WT3_C \a,\b,\c,\d,\pb
.endr
.endm
.macro ZQ a,b,c
.irp pa,0,1,2,3,4,5,6,7
WT3_B \a,\b,\c,\pa
.endr
.endm
ZQ 0,add,0
ZQ 0,add,1
ZQ 0,add,2
ZQ 1,sub,0
ZQ 1,sub,1
ZQ 1,sub,2
.macro WT4_ALL s,op,pa,pb,pc,pd
.Lw20_t4_\s\()_0_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x2,x3,x0
WP\pb \op,x4,x5,x0
WP\pc \op,x6,x7,x0
WP\pd \op,x8,x9,x0
ZD
.Lw20_t4_\s\()_1_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x0,x1,x9
WP\pb \op,x2,x3,x9
WP\pc \op,x4,x5,x9
WP\pd \op,x6,x7,x9
ZD
.Lw20_t4_\s\()_2_\pa\()_\pb\()_\pc\()_\pd:
WP\pb \op,x2,x3,x8
WP\pc \op,x4,x5,x8
WP\pd \op,x6,x7,x8
ldr x0,[x9,#64]
WP\pa \op,x0,x1,x8
ZD
.Lw20_t4_\s\()_3_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x2,x3,x1
WP\pb \op,x4,x5,x1
WP\pc \op,x6,x7,x1
WP\pd \op,x8,x9,x1
WT4_B_CONT
.Lw20_t4_\s\()_4_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x0,x1,x9
WP\pb \op,x2,x3,x9
WP\pc \op,x4,x5,x9
WP\pd \op,x6,x7,x9
WT4_A_CONT
.endm
.macro WT4_D a,b,c,d,e
.irp pd,0,1,2,3
WT4_ALL \a,\b,\c,\d,\e,\pd
.endr
.endm
.macro WT4_C a,b,c,d
.irp pc,0,1,2,3
WT4_D \a,\b,\c,\d,\pc
.endr
.endm
.macro WT4_B a,b,c
.irp pb,0,1,2,3
WT4_C \a,\b,\c,\pb
.endr
.endm
.macro Qp a,b
.irp pa,0,1,2,3
WT4_B \a,\b,\pa
.endr
.endm
Qp 0,add
Qp 1,sub
.macro Qn s,op,pid
.Lw20_pat_\s\()_0_\pid:
WP\pid \op,x2,x3,x8
WTL0_A
.Lw20_pat_\s\()_1_\pid:
WP\pid \op,x2,x3,x8
ZD
.Lw20_pat_\s\()_2_\pid:
WP\pid \op,x2,x3,x0
WTL0_B
.Lw20_pat_\s\()_3_\pid:
WP\pid \op,x2,x3,x0
ZD
.endm
.irp p,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109
Qn 0,add,\p
Qn 1,sub,\p
.endr
.L09:
WTL0_A
.L0a:
WTL0_B
.L0b:
ZD
.LK:
.macro WLT3_C s,w,t,pa,pb
.irp pc,0,1,2,3,4,5,6,7
.long .Lw20_t3\w\()_\s\()_\t\()_\pa\()_\pb\()_\pc - .LK
.endr
.endm
.macro WLT3_B a,b,c,d
.irp pb,0,1,2,3,4,5,6,7
WLT3_C \a,\b,\c,\d,\pb
.endr
.endm
.macro Zm s,w,t
.irp pa,0,1,2,3,4,5,6,7
WLT3_B \s,\w,\t,\pa
.endr
.endm
Zm 0,a,0
Zm 0,a,1
Zm 0,a,2
Zm 0,b,0
Zm 0,b,1
Zm 0,b,2
Zm 1,a,0
Zm 1,a,1
Zm 1,a,2
Zm 1,b,0
Zm 1,b,1
Zm 1,b,2
.LL:
.macro WLT4_D s,m,pa,pb,pc
.irp pd,0,1,2,3
.long .Lw20_t4_\s\()_\m\()_\pa\()_\pb\()_\pc\()_\pd - .LL
.endr
.endm
.macro WLT4_C a,b,c,d
.irp pc,0,1,2,3
WLT4_D \a,\b,\c,\d,\pc
.endr
.endm
.macro WLT4_B a,b,c
.irp pb,0,1,2,3
WLT4_C \a,\b,\c,\pb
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
.LM:
.macro WLP s,m
.irp p,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109
.long .Lw20_pat_\s\()_\m\()_\p-.LM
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
.Lz:
.long .L09 - .Lz
.long .L0a - .Lz
.long .L0b - .Lz
.p2align 4
Zt w20_get_pp3_t3_ptr
q 0,0,0,1
r 0,0,1
lsl x0,x0,#9
q 0,0,2,6
q 0,0,3,3
r 0,0,4
adr x6,.LK
.macro G
ldrsw x7,[x6,x0,lsl #2]
r 0,6,7
ret
.endm
G
SYM_END w20_get_pp3_t3_ptr
.p2align 4
Zt w20_get_pp3_t4_ptr
lsl x0,x0,#8
q 0,0,1,6
q 0,0,2,4
q 0,0,3,2
r 0,0,4
adr x6,.LL
G
SYM_END w20_get_pp3_t4_ptr
.p2align 4
Zt w20_get_pp3_pat_ptr
n 5,110
madd x0,x0,x5,x1
adr x6,.LM
G
SYM_END w20_get_pp3_pat_ptr
.p2align 4
Zt w20_get_pp3_sp_ptr
adr x6,.Lz
G
SYM_END w20_get_pp3_sp_ptr
.p2align 4
Zt w20_polx_init_p2_ring
Z3 0,.Lk
stp x29,x30,[sp,#-96]!
Z9 16
i 21,22,32
i 23,24,48
Z_
i 27,28,80
sub sp,sp,#4096
sub sp,sp,#1056
A 29,0
Z2 20,21,29,0,22,23,16
Z2 24,25,29,32,26,27,48
ldr x28,[x29,#80]
Z3 20,.L6
Z3 21,.L6
Z3 23,.L6
Z3 28,.L6
n 19,0
.Lm:
ldrb w10,[x23,x19]
w 11,24,19
ldrb w12,[x23,x11]
w 11,24,11
ldrb w13,[x23,x11]
orr w10,w10,w12,lsl #1
orr w10,w10,w13,lsl #2
strb w10,[sp,x19]
.macro H
p 19,19,1
a 19,729
.endm
H
b.lt .Lm
Zk x30,#736
n 19,0
.Ln:
ldrb w10,[sp,x19]
w 11,25,19
ldrb w12,[sp,x11]
w 11,25,11
ldrb w13,[sp,x11]
orr w10,w10,w12,lsl #3
orr w10,w10,w13,lsl #6
strh w10,[x30,x19,lsl #1]
H
b.lt .Ln
Zk x14,#2208
n 19,0
.Lo:
w 10,30,19
w 11,26,19
w 12,30,11
w 11,26,11
w 13,30,11
orr w10,w10,w12,lsl #9
orr w10,w10,w13,lsl #18
ldr w15,[x20,x10,lsl #2]
cmn w15,#1
b.eq .L6
str w15,[x14,x19,lsl #2]
H
b.lt .Lo
s 8,9,29,64
ldr x15,[x8]
n 19,0
.Lp:
q 2,27,19,4
ldp x0,x1,[x2]
q 20,28,19,10
n 23,0
A 24,0
A 25,15
.Lq:
a 23,4
csel x24,x1,x24,eq
and x3,x24,#0xFFFF
Zo 24,24,16
and x4,x25,#7
Zo 25,25,8
ldr w7,[x14,x3,lsl #2]
lsl x7,x7,#3
madd x10,x7,x22,x21
q 12,28,3,10
q 30,20,23,4
.macro ZJ a
ldrb w6,[x9,x5]
madd x7,x6,x22,x10
add x11,x12,x5,lsl #7
Zz 7,11,30,\a
.endm
A 5,4
ZJ 0
ZM #1
ZJ 128
ZM #2
ZJ 384
ZM #1
ZJ 256
p 30,30,512
ZM #4
ZJ 256
ZM #1
ZJ 384
ZM #2
ZJ 128
ZM #1
ZJ 0
.purgem ZJ
p 23,23,1
a 23,8
b.lt .Lq
H
b.lt .Lp
n 0,0
b .Li
.L6:
mov x0,#-1
.Li:
Zk sp,#4096
Zk sp,#1056
l 27,28,80
Q1
l 23,24,48
l 21,22,32
l 19,20,16
ldp x29,x30,[sp],#96
ret
.Lk:
mov x0,#-1
ret
SYM_END w20_polx_init_p2_ring
.macro W22_END a,b,c,d,e,f
lsr x3,x16,#(\e - 1)
extr x3,x3,x11,#(32 + \d)
extr x3,x3,x10,#(32 + \c)
extr x3,x3,x28,#(32 + \b)
ldp x19,x17,[x17,#(16 * \f)]
ldr x9,[x23,x3,lsl #3]
LD64_0 x9
br x0
.endm
.macro W22_LEAF a,b,c,d,e,f,g
ldp x2,x4,[x20,#\b]
add x24,x24,x2
add x25,x25,x4
W22_END \a,\c,\d,\e,\f,\g
.endm
.macro W22_DL3_FAST pb,c2,c1,c0,cr,nb
.p2align 4
Zt \pb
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
.macro W21_T6_DAG_BODY a,b,c
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
ZX x1
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
LD64_0 x9
br x0
.endm
.macro W21_T6_END_BODY a,b,c
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
ZX x1
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
br x29
.endm
.macro W21_T11_END_BODY a,b
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
add x0,x9,#64
ZX x0
WE0 \a,x1,x2,x0
WE0 \a,x3,x4,x0
WE0 \a,x5,x6,x0
WE0 \a,x7,x8,x0
LD64_0 x9
WE0 \a,x0,x1,x8
WE0 \a,x2,x3,x8
WE0 \a,x4,x5,x8
WE0 \a,x6,x7,x8
br x29
.endm
.macro W21_T3_END_BODY a,b
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
br x29
.endm
.macro Qi k,op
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
Qi p,add
Qi n,sub
.p2align 4
Zt w21_polx_t6_get_stub_ptr
a 0,7
b.hi .Lw21_bad
adr x2,.Lw21_jt
ldrsw x3,[x2,x0,lsl #2]
r 0,2,3
ret
.Lw21_bad:
n 0,0
ret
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
.macro ZP
Z7 19,20,0
Z7 21,22,16
.endm
.macro W20_L4B
Z7 23,24,64
Z7 25,26,80
.endm
.macro W20_L8B
Z7 27,28,64
Z7 29,30,80
Z7 14,15,96
Z7 16,17,112
.endm
.macro Qt d,a,b,c
mul \d,\a,\b
adds \d,\d,\c
umulh \c,\a,\b
adc \c,\c,xzr
.endm
.macro W20_R8B k
.Lg8_retB_\k:
ldr x0,[sp,#128]
Zz 27,28,0,0
Zz 29,30,0,16
Zz 14,15,0,32
Zz 16,17,0,48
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
.macro ZY a,b,c,d
negs \a,\a
ngcs \b,\b
ngcs \c,\c
ngcs \d,\d
.endm
.macro Zu a,b
ngcs \a,\a
ngcs \b,\b
.endm
.macro Qo k,ab,r0,r1,r2,r3
.Lg4_ret\ab\()_\k:
ldr x0,[sp,#128]
stp \r0,\r1,[x0,#0]
stp \r2,\r3,[x0,#16]
b .Lg4_epilog
.endm
.macro Ql k,ab,r0,r1,r2,r3,r4,r5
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
Zz 19,20,0,0
Zz 21,22,0,16
Zz 23,24,0,32
Zz 25,26,0,48
b .Lg8_epilog
.endm
.macro Zb w,k,ah,bh,al,bl,nx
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
Z8 0,1
b.lo .Lg\w\()_ba_\k
Z8 1,5
b.lo .Lg\w\()_fbA_\k
adr x12,.Lg\w\()_post_\k
b .L_w20_lehmer_inner
.Lg\w\()_ba_\k:
Z8 0,5
b.lo .Lg\w\()_fbB_\k
adr x12,.Lg\w\()_post_\k
b .L_w20_lehmer_inner_ba
.Lg\w\()_post_\k:
mov w0,w2
Zo 1,2,32
mov w2,w3
Zo 3,3,32
mov x11,x4
.endm
.macro Qh w,k,ab,r,nb
.Lg\w\()_fb\ab\()_\k:
mov x4,\r
mov x3,#\nb
Zn 3,3,2
.endm
.macro Zd w,k
mov x0,sp
add x1,sp,#64
mov x2,#\k
adr x12,.Lg\w\()_fbAret_\k
b .L_w20_fb_step
.Lg\w\()_fbAret_\k:
cbz x0,.Lg\w\()_retA_\k
.endm
.macro Zc w,k
add x0,sp,#64
mov x1,sp
mov x2,#\k
adr x12,.Lg\w\()_fbBret_\k
b .L_w20_fb_step
.Lg\w\()_fbBret_\k:
cbz x0,.Lg\w\()_retB_\k
.endm
.macro Qm
Z5 19,20,0
Z5 23,24,64
Z5 21,22,16
Z5 25,26,80
.endm
.macro Qk
Z5 19,20,0
Z5 25,26,64
Z5 21,22,16
Z5 27,28,80
Z5 23,24,32
Z5 29,30,96
.endm
.macro Q3
Z5 19,20,0
Z5 25,26,64
Z5 21,22,16
Z5 27,28,80
.endm
.macro Zy
Z5 19,20,0
Z5 27,28,64
Z5 21,22,16
Z5 29,30,80
.endm
.macro Qj
Z5 23,24,32
Z5 25,26,48
.endm
.macro Q7
Z7 19,20,0
Z7 21,22,16
Z7 23,24,32
Z7 25,26,48
.endm
.macro Q8
Z7 19,20,0
Z7 21,22,16
Z7 23,24,32
.endm
.macro W20_L6B
Z7 25,26,64
Z7 27,28,80
Z7 29,30,96
.endm
.macro ZK a,b,c,d
mul \a,\c,\d
umulh \b,\c,\d
.endm
.macro Qu a,b
mul x6,\a,x0
umulh x7,\a,x0
mul x8,\b,x1
umulh x9,\b,x1
subs x10,x6,x8
sbc x4,x7,x9
mul x6,\b,x3
umulh x7,\b,x3
mul x8,\a,x2
umulh x9,\a,x2
subs \b,x6,x8
sbc x5,x7,x9
mov \a,x10
.endm
.macro Z6 a,b
mul x6,\a,x0
umulh x7,\a,x0
mul x8,\b,x1
umulh x9,\b,x1
subs x6,x6,x8
sbc x7,x7,x9
adds x10,x6,x4
asr x12,x4,#63
adc x4,x7,x12
mul x6,\b,x3
umulh x7,\b,x3
mul x8,\a,x2
umulh x9,\a,x2
subs x6,x6,x8
sbc x7,x7,x9
adds \b,x6,x5
asr x12,x5,#63
adc x5,x7,x12
mov \a,x10
.endm
.macro Ze a,b
madd x6,\a,x0,x4
msub x10,\b,x1,x6
madd x6,\b,x3,x5
msub \b,\a,x2,x6
mov \a,x10
.endm
.macro WLP
udiv x4,x0,x1
msub x0,x4,x1,x0
madd x2,x4,x3,x2
Z8 0,5
b.lo .L_li_done_even
udiv x4,x1,x0
msub x1,x4,x0,x1
madd x3,x4,x2,x3
Z8 1,5
b.lo .L_li_done_odd
.endm
.macro Z1 a,b,c,d
mul \a,\b,\c
adcs \d,\d,\a
.endm
.macro Z0 a,b,c,d
umulh \a,\b,\c
adcs \d,\d,\a
.endm
.macro Q2 a,b,c,d,e,f
mul x15,\a,x3
mul x13,x15,x19
adds xzr,\a,x13
Z1 x13,x15,x20,\b
Z1 x13,x15,x21,\c
Z1 x13,x15,x22,\d
.if \f
adcs \e,\e,xzr
adc x16,xzr,xzr
.else
adcs \e,\e,x16
adc x17,xzr,xzr
.endif
umulh x13,x15,x19
adds \b,\b,x13
Z0 x13,x15,x20,\c
Z0 x13,x15,x21,\d
Z0 x13,x15,x22,\e
.if \f
ZL 16,16
.else
ZL 16,17
.endif
.endm
.macro ZO a,b,c,d,e,f,g,h
mul x26,\a,x3
mul x17,x26,x19
adds xzr,\a,x17
Z1 x17,x26,x20,\b
Z1 x17,x26,x21,\c
Z1 x17,x26,x22,\d
Z1 x17,x26,x23,\e
Z1 x17,x26,x24,\f
.if \h
adcs \g,\g,xzr
adc x27,xzr,xzr
.else
adcs \g,\g,x27
adc x28,xzr,xzr
.endif
umulh x17,x26,x19
adds \b,\b,x17
Z0 x17,x26,x20,\c
Z0 x17,x26,x21,\d
Z0 x17,x26,x22,\e
Z0 x17,x26,x23,\f
Z0 x17,x26,x24,\g
.if \h
ZL 27,27
.else
ZL 27,28
.endif
.endm
.macro ZC a,b,c,d,e,f,g,h,i,j
mul x0,\a,x3
mul x1,x0,x19
adds xzr,\a,x1
Z1 x1,x0,x20,\b
Z1 x1,x0,x21,\c
Z1 x1,x0,x22,\d
Z1 x1,x0,x23,\e
Z1 x1,x0,x24,\f
Z1 x1,x0,x25,\g
Z1 x1,x0,x26,\h
.if \j
adcs \i,\i,xzr
adc x2,xzr,xzr
.else
adcs \i,\i,x2
adc x4,xzr,xzr
.endif
umulh x1,x0,x19
adds \b,\b,x1
Z0 x1,x0,x20,\c
Z0 x1,x0,x21,\d
Z0 x1,x0,x22,\e
Z0 x1,x0,x23,\f
Z0 x1,x0,x24,\g
Z0 x1,x0,x25,\h
Z0 x1,x0,x26,\i
.if \j
ZL 2,2
.else
ZL 2,4
.endif
.endm
.macro Zl a,b,c,d,e
mul \b,\a,\a
adcs \d,\d,\b
umulh \c,\a,\a
adcs \e,\e,\c
.endm
.macro Zv a,b
lsr \a,\a,x5
lsl x10,\b,x8
orr \a,\a,x10
.endm
.macro ZE a
ZY x\a,x20,x21,x22
.endm
.macro Zf a,b,c
Z1 x0,x\a,x\b,x\c
.endm
.macro Zg a,b,c
Z0 x1,x\a,x\b,x\c
.endm
.macro Zh a
Qu x19,x\a
.endm
.macro Zq a,b,c
Qt x\a,x19,x\b,x\c
.endm
.macro Zi a,b,c
Qh \a,\b,A,x0,\c
.endm
.macro Zj a,b,c
Qh \a,\b,B,x1,\c
.endm
.macro ZB a
Z6 x20,x\a
.endm
.macro ZZ
ZY x27,x28,x29,x30
.endm
.macro Qs
ZK x13,x5,x6,x5
y 13,13,9
ZL 9,5
W 5,0,3
.endm
.macro ZV a,b,c
negs \a,\a
Zu \b,\c
.endm
.macro Qe
Zv x4,x6
Zv x6,x7
.endm
.globl _w20_strip2_asm
_w20_strip2_asm:
.Ld:
ldr x4,[x1,#0]
Z3 4,.L_s2_slow
rbit x5,x4
clz x5,x5
Z4 5,.L_s2_fast_sh
Zw 9
.L_s2_cp0:
ldp x6,x7,[x1],#16
stp x6,x7,[x0],#16
p 9,9,2
Z8 9,2
b.lo .L_s2_cp0
n 0,1
ret
.L_s2_fast_sh:
neg x8,x5
a 2,8
b.eq .L_s2_sh8
a 2,6
b.eq .L_s2_sh6
a 2,4
b.ne .L_s2_slow
Z2 4,6,1,0,7,9,16
Qe
Zv x7,x9
lsr x9,x9,x5
k 4,6,0,0
ZF 7,9
n 0,1
ret
.L_s2_sh6:
Z2 4,6,1,0,7,9,16
s 11,12,1,32
Qe
Zv x7,x9
Zv x9,x11
Zv x11,x12
lsr x12,x12,x5
k 4,6,0,0
ZF 7,9
k 11,12,0,32
n 0,1
ret
.L_s2_sh8:
Z2 4,6,1,0,7,9,16
Z2 11,12,1,32,13,14,48
Qe
Zv x7,x9
Zv x9,x11
Zv x11,x12
Zv x12,x13
Zv x13,x14
lsr x14,x14,x5
k 4,6,0,0
ZF 7,9
k 11,12,0,32
k 13,14,0,48
n 0,1
ret
.L_s2_slow:
Zw 3
.L_s2_find:
Z8 3,2
b.hs .L_s2_zero
W 4,1,3
Z4 4,.L_s2_found
p 3,3,1
b .L_s2_find
.L_s2_zero:
Zw 4
.L_s2_zloop:
Z8 4,2
b.hs .L_s2_zret
str xzr,[x0,x4,lsl #3]
p 4,4,1
b .L_s2_zloop
.L_s2_zret:
Zw 0
ret
.L_s2_found:
rbit x5,x4
clz x5,x5
Zn 6,2,3
q 7,1,3,3
Z3 5,.L_s2_cw
neg x8,x5
Zw 9
sub x10,x6,#1
.L_s2_shl:
Z8 9,10
b.hs .L_s2_shlast
W 11,7,9
p 12,9,1
W 13,7,12
lsr x11,x11,x5
lsl x13,x13,x8
orr x11,x11,x13
E 11,0,9
A 9,12
b .L_s2_shl
.L_s2_shlast:
W 11,7,10
lsr x11,x11,x5
E 11,0,10
b .L_s2_zp
.L_s2_cw:
Zw 9
.L_s2_cwl:
Z8 9,6
b.hs .L_s2_zp
W 11,7,9
E 11,0,9
p 9,9,1
b .L_s2_cwl
.L_s2_zp:
A 9,6
.L_s2_zpl:
Z8 9,2
b.hs .L_s2_ok
str xzr,[x0,x9,lsl #3]
p 9,9,1
b .L_s2_zpl
.L_s2_ok:
n 0,1
ret
.globl _w20_mont_sqr4_asm
_w20_mont_sqr4_asm:
.L2:
sub sp,sp,#32
Z9 0
i 21,22,16
Z2 19,20,1,0,21,22,16
ZK x5,x14,x19,x20
Zq 6,21,14
Zq 7,22,14
A 8,14
Zs 12,20,21,7
Z1 x12,x20,x22,x8
Zp 9
Zr 13,20,21,8
Z0 x13,x20,x22,x9
Zs 12,21,22,9
Zp 10
Zr 13,21,22,10
Zo 11,10,63
ZH 10,9,8,7
ZR 7,7,6
ZR 6,6,5
lsl x5,x5,#1
ZK x4,x13,x19,x19
y 5,5,13
Zl x20,x12,x13,x6,x7
Zl x21,x12,x13,x8,x9
v 12,22,22
adcs x10,x10,x12
C 13,22,22
adc x11,x11,x13
Z2 19,20,2,0,21,22,16
Q2 x4,x5,x6,x7,x8,1
Q2 x5,x6,x7,x8,x9,0
Q2 x6,x7,x8,x9,x10,0
Q2 x7,x8,x9,x10,x11,0
k 8,9,0,0
ZF 10,11
ZP
Zk sp,#32
ret
.globl _w20_mont_sqr6_asm
_w20_mont_sqr6_asm:
.L1:
sub sp,sp,#80
Z9 0
i 21,22,16
Qj
ZN
Z2 19,20,1,0,21,22,16
s 23,24,1,32
ZK x5,x25,x19,x20
Zq 6,21,25
Zq 7,22,25
Zq 8,23,25
Zq 9,24,25
A 10,25
Zs 16,20,21,7
Z1 x16,x20,x22,x8
Z1 x16,x20,x23,x9
Z1 x16,x20,x24,x10
Zp 11
Zr 17,20,21,8
Z0 x17,x20,x22,x9
Z0 x17,x20,x23,x10
Z0 x17,x20,x24,x11
Zs 16,21,22,9
Z1 x16,x21,x23,x10
Z1 x16,x21,x24,x11
Zp 12
Zr 17,21,22,10
Z0 x17,x21,x23,x11
Z0 x17,x21,x24,x12
Zs 16,22,23,11
Z1 x16,x22,x24,x12
Zp 13
Zr 17,22,23,12
Z0 x17,x22,x24,x13
Zs 16,23,24,13
Zp 14
Zr 17,23,24,14
Zo 15,14,63
ZH 14,13,12,11
ZH 11,10,9,8
ZH 8,7,6,5
lsl x5,x5,#1
ZK x4,x17,x19,x19
y 5,5,17
Zl x20,x16,x17,x6,x7
Zl x21,x16,x17,x8,x9
Zl x22,x16,x17,x10,x11
Zl x23,x16,x17,x12,x13
v 16,24,24
adcs x14,x14,x16
C 17,24,24
adc x15,x15,x17
Z2 19,20,2,0,21,22,16
s 23,24,2,32
ZO x4,x5,x6,x7,x8,x9,x10,1
ZO x5,x6,x7,x8,x9,x10,x11,0
ZO x6,x7,x8,x9,x10,x11,x12,0
ZO x7,x8,x9,x10,x11,x12,x13,0
ZO x8,x9,x10,x11,x12,x13,x14,0
ZO x9,x10,x11,x12,x13,x14,x15,0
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
k 10,11,0,0
ZF 12,13
k 14,15,0,32
Q7
ZA 27
Zk sp,#80
ret
.globl _w20_mont_sqr8_asm
_w20_mont_sqr8_asm:
.L0:
sub sp,sp,#96
Z9 0
i 21,22,16
Qj
ZN
i 29,30,80
A 29,0
A 30,2
Z2 19,20,1,0,21,22,16
Z2 23,24,1,32,25,26,48
ZK x5,x2,x19,x20
Zq 6,21,2
Zq 7,22,2
Zq 8,23,2
Zq 9,24,2
Zq 10,25,2
Zq 11,26,2
A 12,2
Zs 0,20,21,7
Zf 20,22,8
Zf 20,23,9
Zf 20,24,10
Zf 20,25,11
Zf 20,26,12
Zp 13
Zr 1,20,21,8
Zg 20,22,9
Zg 20,23,10
Zg 20,24,11
Zg 20,25,12
Zg 20,26,13
Zs 0,21,22,9
Zf 21,23,10
Zf 21,24,11
Zf 21,25,12
Zf 21,26,13
Zp 14
Zr 1,21,22,10
Zg 21,23,11
Zg 21,24,12
Zg 21,25,13
Zg 21,26,14
Zs 0,22,23,11
Zf 22,24,12
Zf 22,25,13
Zf 22,26,14
Zp 15
Zr 1,22,23,12
Zg 22,24,13
Zg 22,25,14
Zg 22,26,15
Zs 0,23,24,13
Zf 23,25,14
Zf 23,26,15
Zp 16
Zr 1,23,24,14
Zg 23,25,15
Zg 23,26,16
Zs 0,24,25,15
Zf 24,26,16
Zp 17
Zr 1,24,25,16
Zg 24,26,17
Zs 0,25,26,17
Zp 27
Zr 1,25,26,27
Zo 28,27,63
ZH 27,17,16,15
ZH 15,14,13,12
ZH 12,11,10,9
ZH 9,8,7,6
ZR 6,6,5
lsl x5,x5,#1
ZK x4,x1,x19,x19
y 5,5,1
Zl x20,x0,x1,x6,x7
Zl x21,x0,x1,x8,x9
Zl x22,x0,x1,x10,x11
Zl x23,x0,x1,x12,x13
Zl x24,x0,x1,x14,x15
Zl x25,x0,x1,x16,x17
v 0,26,26
adcs x27,x27,x0
C 1,26,26
adc x28,x28,x1
Z2 19,20,30,0,21,22,16
Z2 23,24,30,32,25,26,48
ZC x4,x5,x6,x7,x8,x9,x10,x11,x12,1
ZC x5,x6,x7,x8,x9,x10,x11,x12,x13,0
ZC x6,x7,x8,x9,x10,x11,x12,x13,x14,0
ZC x7,x8,x9,x10,x11,x12,x13,x14,x15,0
ZC x8,x9,x10,x11,x12,x13,x14,x15,x16,0
ZC x9,x10,x11,x12,x13,x14,x15,x16,x17,0
ZC x10,x11,x12,x13,x14,x15,x16,x17,x27,0
ZC x11,x12,x13,x14,x15,x16,x17,x27,x28,0
k 12,13,29,0
k 14,15,29,16
k 16,17,29,32
k 27,28,29,48
Q7
ZA 27
Q0
Zk sp,#96
ret
.L_w20_lehmer_inner:
n 2,1
movz x3,#1,lsl #32
.L_li_loop:
WLP
WLP
WLP
WLP
b .L_li_loop
.L_li_done_even:
Zw 4
br x12
.L_li_done_odd:
n 4,1
br x12
.L_w20_lehmer_inner_ba:
n 2,1
movz x3,#1,lsl #32
udiv x4,x1,x0
x 1,4,0,1
madd x3,x4,x2,x3
Z8 1,5
b.lo .L_li_done_odd
b .L_li_loop
.L_w20_fb_step:
sub x5,x2,#1
.Lh:
W 6,1,5
Z4 6,.Lj
Z3 5,.Lc
sub x5,x5,#1
b .Lh
.Lc:
Zw 0
br x12
.Lj:
clz x8,x6
p 9,5,1
lsl x7,x9,#6
Zn 7,7,8
Zn 9,3,7
sub x3,x9,#32
Z3 8,.Ll
lsl x7,x6,x8
Z3 5,.L7
sub x10,x5,#1
W 11,1,10
neg x10,x8
lsr x11,x11,x10
orr x7,x7,x11
b .L7
.Ll:
A 7,6
.L7:
Zo 7,7,32
p 7,7,1
udiv x6,x4,x7
Zo 7,3,6
and x8,x3,#63
Zw 9
Zw 10
Z3 8,.Lb
Zw 4
neg x11,x8
.Le:
r 3,10,7
Z8 3,2
b.hs .Lf
W 13,1,10
lsl x5,x13,x8
lsr x4,x4,x11
orr x5,x5,x4
A 4,13
Qs
Qr
b .Le
.Lb:
r 3,10,7
Z8 3,2
b.hs .Lf
W 5,1,10
Qs
Qr
b .Lb
.Lf:
n 0,1
br x12
.globl _w20_gcd4_lehmer_asm
_w20_gcd4_lehmer_asm:
.L3:
.macro K
sub sp,sp,#240
i 19,20,144
i 21,22,160
i 23,24,176
i 25,26,192
i 27,28,208
i 29,30,224
m 0,128
s 19,20,1,0
s 21,22,1,16
.endm
K
Z2 23,24,2,0,25,26,16
Zb 4,4,x22,x26,x21,x25,.Lg4_k3
Zh 23
ZB 24
Z6 x21,x25
Ze x22,x26
W20_N4 4,4,x19,x20,x21,x22,x23,x24,x25,x26
Zi 4,4,256
Qm
Zd 4,4
ZP
b .Lg4_k4
Zj 4,4,256
Qm
Zc 4,4
W20_L4B
b .Lg4_k4
Qo 4,A,x19,x20,x21,x22
Qo 4,B,x23,x24,x25,x26
Zb 4,3,x21,x25,x20,x24,.Lg4_k2
Zh 23
ZB 24
Ze x21,x25
Z4 11,.Lg4_chkB_3
a 21,0
b.ge .Lg4_k3
ZV x19,x20,x21
b .Lg4_k3
.Lg4_chkB_3:
a 25,0
b.ge .Lg4_k3
ZV x23,x24,x25
b .Lg4_k3
Zi 4,3,192
.macro J
Z9 0
i 23,24,64
.endm
J
m 21,16
m 25,80
Zd 4,3
ZU
o 21,16
b .Lg4_k3
Zj 4,3,192
J
m 21,16
m 25,80
Zc 4,3
l 23,24,64
o 25,80
b .Lg4_k3
.Lg4_retA_3:
.macro D
o 0,128
k 19,20,0,0
.endm
.macro Qc
D
stp x21,xzr,[x0,#16]
.endm
.macro ZT
D
ZF 21,22
.endm
Qc
Q5
.Lg4_retB_3:
o 0,128
k 23,24,0,0
stp x25,xzr,[x0,#16]
Q5
Zb 4,2,x20,x24,x19,x23,.Lg4_k1
Zh 23
Ze x20,x24
Z4 11,.Lg4_chkB_2
a 20,0
b.ge .Lg4_k2
ZS x19,x20
b .Lg4_k2
.Lg4_chkB_2:
a 24,0
b.ge .Lg4_k2
ZS x23,x24
b .Lg4_k2
Zi 4,2,128
J
Zd 4,2
ZU
b .Lg4_k2
Zj 4,2,128
J
Zc 4,2
l 23,24,64
b .Lg4_k2
.Lg4_retA_2:
D
stp xzr,xzr,[x0,#16]
Q5
.Lg4_retB_2:
o 0,128
k 23,24,0,0
stp xzr,xzr,[x0,#16]
Q5
.Lg4_k1:
A 1,19
A 2,23
Z3 1,.Lg4_g64_retb
Z3 2,.Lg4_g64_reta
.Lg4_g64_loop:
Qa
Z3 1,.Lg4_g64_retb
Qb
Z4 2,.Lg4_g64_loop
.Lg4_g64_reta:
A 2,1
.Lg4_g64_retb:
Q9
stp xzr,xzr,[x0,#16]
.Lg4_epilog:
.macro h
l 19,20,144
l 21,22,160
l 23,24,176
l 25,26,192
l 27,28,208
l 29,30,224
add sp,sp,#240
ret
.endm
h
.globl _w20_gcd6_lehmer_asm
_w20_gcd6_lehmer_asm:
.L4:
K
s 23,24,1,32
Z2 25,26,2,0,27,28,16
s 29,30,2,32
Zb 6,6,x24,x30,x23,x29,.Lg6_k5
.macro N
Zh 25
ZB 26
Z6 x21,x27
.endm
N
Z6 x22,x28
Z6 x23,x29
Ze x24,x30
Z4 11,.Lg6_chkB_6
a 24,0
b.ge .Lg6_k6
.macro I
ZE 19
Zu x23,x24
.endm
I
b .Lg6_k6
.Lg6_chkB_6:
a 30,0
b.ge .Lg6_k6
ZY x25,x26,x27,x28
Zu x29,x30
b .Lg6_k6
Zi 6,6,384
Qk
Zd 6,6
Q8
b .Lg6_k6
Zj 6,6,384
Qk
Zc 6,6
W20_L6B
b .Lg6_k6
Ql 6,A,x19,x20,x21,x22,x23,x24
Ql 6,B,x25,x26,x27,x28,x29,x30
Zb 6,5,x23,x29,x22,x28,.Lg6_k4
N
Z6 x22,x28
Ze x23,x29
Z4 11,.Lg6_chkB_5
a 23,0
b.ge .Lg6_k5
ZE 19
ngcs x23,x23
b .Lg6_k5
.Lg6_chkB_5:
a 29,0
b.ge .Lg6_k5
ZY x25,x26,x27,x28
ngcs x29,x29
b .Lg6_k5
Zi 6,5,320
Q3
m 23,32
m 29,96
Zd 6,5
ZP
o 23,32
b .Lg6_k5
Zj 6,5,320
Q3
m 23,32
m 29,96
Zc 6,5
Q1
l 27,28,80
o 29,96
b .Lg6_k5
.Lg6_retA_5:
ZT
stp x23,xzr,[x0,#32]
ZI
.Lg6_retB_5:
.macro Q6
o 0,128
k 25,26,0,0
.endm
Q6
ZF 27,28
stp x29,xzr,[x0,#32]
ZI
Zb 6,4,x22,x28,x21,x27,.Lg6_k3
N
Ze x22,x28
Z4 11,.Lg6_chkB_4
a 22,0
b.ge .Lg6_k4
ZE 19
b .Lg6_k4
.Lg6_chkB_4:
a 28,0
b.ge .Lg6_k4
ZY x25,x26,x27,x28
b .Lg6_k4
Zi 6,4,256
Q3
Zd 6,4
ZP
b .Lg6_k4
Zj 6,4,256
Q3
Zc 6,4
Q1
l 27,28,80
b .Lg6_k4
.Lg6_retA_4:
ZT
ZG
ZI
.Lg6_retB_4:
Q6
ZF 27,28
ZG
ZI
Zb 6,3,x21,x27,x20,x26,.Lg6_k2
Zh 25
ZB 26
Ze x21,x27
Z4 11,.Lg6_chkB_3
a 21,0
b.ge .Lg6_k3
ZV x19,x20,x21
b .Lg6_k3
.Lg6_chkB_3:
a 27,0
b.ge .Lg6_k3
ZV x25,x26,x27
b .Lg6_k3
Zi 6,3,192
Z9 0
Z_
m 21,16
m 27,80
Zd 6,3
ZU
o 21,16
b .Lg6_k3
Zj 6,3,192
Z9 0
Z_
m 21,16
m 27,80
Zc 6,3
Q1
o 27,80
b .Lg6_k3
.Lg6_retA_3:
Qc
ZG
ZI
.Lg6_retB_3:
Q6
stp x27,xzr,[x0,#16]
ZG
ZI
Zb 6,2,x20,x26,x19,x25,.Lg6_k1
Zh 25
Ze x20,x26
Z4 11,.Lg6_chkB_2
a 20,0
b.ge .Lg6_k2
ZS x19,x20
b .Lg6_k2
.Lg6_chkB_2:
a 26,0
b.ge .Lg6_k2
ZS x25,x26
b .Lg6_k2
Zi 6,2,128
Z9 0
Z_
Zd 6,2
ZU
b .Lg6_k2
Zj 6,2,128
Z9 0
Z_
Zc 6,2
Q1
b .Lg6_k2
.Lg6_retA_2:
D
.macro z
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
.endm
z
ZI
.Lg6_retB_2:
Q6
z
ZI
.Lg6_k1:
A 1,19
A 2,25
Z3 1,.Lg6_g64_retb
Z3 2,.Lg6_g64_reta
.Lg6_g64_loop:
Qa
Z3 1,.Lg6_g64_retb
Qb
Z4 2,.Lg6_g64_loop
.Lg6_g64_reta:
A 2,1
.Lg6_g64_retb:
Q9
z
.Lg6_epilog:
h
.globl _w20_gcd8_lehmer_asm
_w20_gcd8_lehmer_asm:
.L5:
K
Z2 23,24,1,32,25,26,48
Z2 27,28,2,0,29,30,16
Z2 14,15,2,32,16,17,48
Zb 8,8,x26,x17,x25,x16,.Lg8_k7
Zh 27
.macro M
Z6 x20,x28
Z6 x21,x29
Z6 x22,x30
Z6 x23,x14
.endm
M
Z6 x24,x15
Z6 x25,x16
Ze x26,x17
Z4 11,.Lg8_chkB_8
a 26,0
b.ge .Lg8_k8
I
Zu x25,x26
b .Lg8_k8
.Lg8_chkB_8:
a 17,0
b.ge .Lg8_k8
ZZ
Zu x14,x15
Zu x16,x17
b .Lg8_k8
Zi 8,8,512
Zy
.macro ZW
i 23,24,32
i 14,15,96
.endm
ZW
i 25,26,48
i 16,17,112
Zd 8,8
Q7
b .Lg8_k8
Zj 8,8,512
Zy
ZW
i 25,26,48
i 16,17,112
Zc 8,8
W20_L8B
b .Lg8_k8
W20_R8A 8
W20_R8B 8
Zb 8,7,x25,x16,x24,x15,.Lg8_k6
Zh 27
M
Z6 x24,x15
Ze x25,x16
Z4 11,.Lg8_chkB_7
a 25,0
b.ge .Lg8_k7
I
ngcs x25,x25
b .Lg8_k7
.Lg8_chkB_7:
a 16,0
b.ge .Lg8_k7
ZZ
Zu x14,x15
ngcs x16,x16
b .Lg8_k7
Zi 8,7,448
Zy
ZW
m 25,48
m 16,112
Zd 8,7
Q8
o 25,48
b .Lg8_k7
Zj 8,7,448
Zy
ZW
m 25,48
m 16,112
Zc 8,7
ZA 27
Q0
l 14,15,96
o 16,112
b .Lg8_k7
.Lg8_retA_7:
ZT
k 23,24,0,32
stp x25,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_retB_7:
.macro F
o 0,128
k 27,28,0,0
k 29,30,0,16
.endm
F
k 14,15,0,32
stp x16,xzr,[x0,#48]
b .Lg8_epilog
Zb 8,6,x24,x15,x23,x14,.Lg8_k5
Zh 27
M
Ze x24,x15
Z4 11,.Lg8_chkB_6
a 24,0
b.ge .Lg8_k6
I
b .Lg8_k6
.Lg8_chkB_6:
a 15,0
b.ge .Lg8_k6
ZZ
Zu x14,x15
b .Lg8_k6
Zi 8,6,384
Zy
ZW
Zd 8,6
Q8
b .Lg8_k6
Zj 8,6,384
Zy
ZW
Zc 8,6
ZA 27
Q0
l 14,15,96
b .Lg8_k6
.Lg8_retA_6:
ZT
k 23,24,0,32
.macro u
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
.endm
u
.Lg8_retB_6:
F
k 14,15,0,32
u
Zb 8,5,x23,x14,x22,x30,.Lg8_k4
Zh 27
ZB 28
Z6 x21,x29
Z6 x22,x30
Ze x23,x14
Z4 11,.Lg8_chkB_5
a 23,0
b.ge .Lg8_k5
ZE 19
ngcs x23,x23
b .Lg8_k5
.Lg8_chkB_5:
a 14,0
b.ge .Lg8_k5
ZZ
ngcs x14,x14
b .Lg8_k5
Zi 8,5,320
Zy
m 23,32
m 14,96
Zd 8,5
ZP
o 23,32
b .Lg8_k5
Zj 8,5,320
Zy
m 23,32
m 14,96
Zc 8,5
ZA 27
Q0
o 14,96
b .Lg8_k5
.Lg8_retA_5:
ZT
stp x23,xzr,[x0,#32]
u
.Lg8_retB_5:
F
stp x14,xzr,[x0,#32]
u
Zb 8,4,x22,x30,x21,x29,.Lg8_k3
Zh 27
ZB 28
Z6 x21,x29
Ze x22,x30
Z4 11,.Lg8_chkB_4
a 22,0
b.ge .Lg8_k4
ZE 19
b .Lg8_k4
.Lg8_chkB_4:
a 30,0
b.ge .Lg8_k4
ZZ
b .Lg8_k4
Zi 8,4,256
Zy
Zd 8,4
ZP
b .Lg8_k4
Zj 8,4,256
Zy
Zc 8,4
ZA 27
Q0
b .Lg8_k4
.Lg8_retA_4:
ZT
ZG
u
.Lg8_retB_4:
F
ZG
u
Zb 8,3,x21,x29,x20,x28,.Lg8_k2
Zh 27
ZB 28
Ze x21,x29
Z4 11,.Lg8_chkB_3
a 21,0
b.ge .Lg8_k3
ZV x19,x20,x21
b .Lg8_k3
.Lg8_chkB_3:
a 29,0
b.ge .Lg8_k3
ZV x27,x28,x29
b .Lg8_k3
Zi 8,3,192
Z9 0
ZN
m 21,16
m 29,80
Zd 8,3
ZU
o 21,16
b .Lg8_k3
Zj 8,3,192
Z9 0
ZN
m 21,16
m 29,80
Zc 8,3
ZA 27
o 29,80
b .Lg8_k3
.Lg8_retA_3:
Qc
ZG
u
.Lg8_retB_3:
o 0,128
k 27,28,0,0
stp x29,xzr,[x0,#16]
ZG
u
Zb 8,2,x20,x28,x19,x27,.Lg8_k1
Zh 27
Ze x20,x28
Z4 11,.Lg8_chkB_2
a 20,0
b.ge .Lg8_k2
ZS x19,x20
b .Lg8_k2
.Lg8_chkB_2:
a 28,0
b.ge .Lg8_k2
ZS x27,x28
b .Lg8_k2
Zi 8,2,128
Z9 0
ZN
Zd 8,2
ZU
b .Lg8_k2
Zj 8,2,128
Z9 0
ZN
Zc 8,2
ZA 27
b .Lg8_k2
.Lg8_retA_2:
D
z
u
.Lg8_retB_2:
o 0,128
k 27,28,0,0
z
u
.Lg8_k1:
A 1,19
A 2,27
Z3 1,.Lg8_g64_retb
Z3 2,.Lg8_g64_reta
.Lg8_g64_loop:
Qa
Z3 1,.Lg8_g64_retb
Qb
Z4 2,.Lg8_g64_loop
.Lg8_g64_reta:
A 2,1
.Lg8_g64_retb:
Q9
z
stp xzr,xzr,[x0,#48]
.Lg8_epilog:
h
.globl _w20_srt_leaf_198_asm
_w20_srt_leaf_198_asm:
.L8:
.macro L
sub sp,sp,#176
i 19,20,128
i 21,22,144
i 29,30,160
A 19,0
A 20,1
ldr x4,[x1,#0]
A 5,4
n 6,2
x 7,4,5,6
.endm
L
.macro g
v 5,5,7
x 7,4,5,6
v 5,5,7
x 7,4,5,6
v 5,5,7
x 7,4,5,6
v 5,5,7
x 7,4,5,6
v 5,5,7
neg x21,x5
.endm
g
.macro Qf
mov x0,sp
A 1,2
A 2,20
A 3,21
.endm
Qf
bl .L2
Qd
A 2,20
A 3,21
bl .L2
A 0,19
A 1,20
Zk x2,#64
bl .L3
.macro Qg
l 19,20,128
l 21,22,144
l 29,30,160
add sp,sp,#176
ret
.endm
Qg
.globl _w20_srt_leaf_383_asm
_w20_srt_leaf_383_asm:
.L9:
L
g
Qf
bl .L1
Qd
A 2,20
A 3,21
bl .L1
Zk x0,#0
Zk x1,#64
A 2,20
A 3,21
bl .L1
A 0,19
A 1,20
Zk x2,#0
bl .L4
Qg
.globl _w20_srt_leaf_472_asm
_w20_srt_leaf_472_asm:
.La:
L
g
Qf
bl .L0
Qd
A 2,20
A 3,21
bl .L0
.macro j
add x0,sp,#0
add x1,sp,#64
A 2,20
A 3,21
bl .L0
add x0,sp,#64
add x1,sp,#0
A 2,20
A 3,21
bl .L0
.endm
j
j
A 0,19
A 1,20
Zk x2,#64
bl .L5
Qg
.macro W27_DS_V80 a
add x8,x8,\a
ldrb w14,[x8]
add w14,w14,w23
strb w14,[x8]
.endm
.macro W27_DS_LSE a
add x8,x8,\a
staddb w23,[x8]
.endm
.macro W27_D0_V80 a
add x8,x24,\a
ldrb w14,[x8]
add w14,w14,w23
strb w14,[x8]
.endm
.macro W27_D0_LSE a
add x8,x24,\a
staddb w23,[x8]
.endm
.macro W27_LDE_LS64
ld64b x0,[x9]
.endm
.macro W27_LDD_LS64
add x9,x9,#64
ld64b x0,[x9]
.endm
.macro W27_LDE_NOLS64
ldp x0,x1,[x9,#0]
ldp x2,x3,[x9,#16]
ldp x4,x5,[x9,#32]
ldp x6,x7,[x9,#48]
.endm
.macro W27_LDD_NOLS64
add x9,x9,#64
ldp x0,x1,[x9,#0]
ldp x2,x3,[x9,#16]
ldp x4,x5,[x9,#32]
ldp x6,x7,[x9,#48]
.endm
Zt _w27s_o4_strip_dispatch_asm
add x9,x0,x1
add x10,x0,x2
tbnz x9,#63,.Lw27s_neg
umulh x11,x9,x3
umulh x16,x10,x3
cmp x11,x16
b.ne .Lw27s_crp
cmp x11,x7
b.hi .Lw27s_ret
ldr x13,[x12,x11,lsl #3]
add x5,x5,x13
ldr x1,[x6,x11,lsl #3]
stp x8,x5,[x1],#16
str x1,[x6,x11,lsl #3]
ret
.Lw27s_neg:
tbnz x10,#63,.Lw27s_ret
mov x11,#0
umulh x16,x10,x3
cmp x16,x7
csel x16,x7,x16,hi
add x15,x0,x4,lsl #6
umulh x17,x15,x3
msub x15,x17,x4,x15
add x14,x14,x15,lsl #4
ldp x17,x13,[x14]
sub x15,xzr,x9
sub x15,x15,#1
umulh x15,x15,x3
add x15,x15,#1
add x17,x17,x15,lsl #1
b .Lw27s_lp
.Lw27s_crp:
cmp x16,x7
csel x16,x7,x16,hi
cmp x11,x16
b.hi .Lw27s_ret
add x15,x0,x4,lsl #6
umulh x17,x15,x3
msub x15,x17,x4,x15
add x14,x14,x15,lsl #4
ldp x17,x13,[x14]
.Lw27s_lp:
ldrh w1,[x17],#2
add x0,x13,x1,lsl #6
ldr x15,[x12,x11,lsl #3]
add x15,x5,x15
ldr x1,[x6,x11,lsl #3]
stp x0,x15,[x1],#16
str x1,[x6,x11,lsl #3]
add x11,x11,#1
cmp x11,x16
b.ls .Lw27s_lp
.Lw27s_ret:
ret
SYM_END _w27s_o4_strip_dispatch_asm
.macro W27S_S1 d0m,dsm,r,pa
\d0m \r
\dsm \pa
.endm
.macro W27S_S2 d0m,dsm,r,pa,pb
\d0m \r
\dsm \pa
\dsm \pb
.endm
.macro W27S_P2 nm,pn,d0m,dsm,ldd,lde,pa
.p2align 4
.L_\nm\()_\pn\()d:
W27S_S1 \d0m,\dsm,x1,\pa
W27S_S1 \d0m,\dsm,x2,\pa
W27S_S1 \d0m,\dsm,x3,\pa
W27S_S1 \d0m,\dsm,x4,\pa
W27S_S1 \d0m,\dsm,x5,\pa
W27S_S1 \d0m,\dsm,x6,\pa
W27S_S1 \d0m,\dsm,x7,\pa
\ldd
br x0
.p2align 4
.L_\nm\()_\pn\()e:
W27S_S1 \d0m,\dsm,x7,\pa
.L_\nm\()_\pn\()6e:
W27S_S1 \d0m,\dsm,x6,\pa
.L_\nm\()_\pn\()5e:
W27S_S1 \d0m,\dsm,x5,\pa
.L_\nm\()_\pn\()4e:
W27S_S1 \d0m,\dsm,x4,\pa
.L_\nm\()_\pn\()3e:
W27S_S1 \d0m,\dsm,x3,\pa
.L_\nm\()_\pn\()2e:
W27S_S1 \d0m,\dsm,x2,\pa
.L_\nm\()_\pn\()1e:
W27S_S1 \d0m,\dsm,x1,\pa
ldp x9,x24,[x20],#16
\lde
br x0
.endm
.macro W27S_P3 nm,pn,d0m,dsm,ldd,lde,pa,pb
.p2align 4
.L_\nm\()_\pn\()d:
W27S_S2 \d0m,\dsm,x1,\pa,\pb
W27S_S2 \d0m,\dsm,x2,\pa,\pb
W27S_S2 \d0m,\dsm,x3,\pa,\pb
W27S_S2 \d0m,\dsm,x4,\pa,\pb
W27S_S2 \d0m,\dsm,x5,\pa,\pb
W27S_S2 \d0m,\dsm,x6,\pa,\pb
W27S_S2 \d0m,\dsm,x7,\pa,\pb
\ldd
br x0
.p2align 4
.L_\nm\()_\pn\()e:
W27S_S2 \d0m,\dsm,x7,\pa,\pb
.L_\nm\()_\pn\()6e:
W27S_S2 \d0m,\dsm,x6,\pa,\pb
.L_\nm\()_\pn\()5e:
W27S_S2 \d0m,\dsm,x5,\pa,\pb
.L_\nm\()_\pn\()4e:
W27S_S2 \d0m,\dsm,x4,\pa,\pb
.L_\nm\()_\pn\()3e:
W27S_S2 \d0m,\dsm,x3,\pa,\pb
.L_\nm\()_\pn\()2e:
W27S_S2 \d0m,\dsm,x2,\pa,\pb
.L_\nm\()_\pn\()1e:
W27S_S2 \d0m,\dsm,x1,\pa,\pb
ldp x9,x24,[x20],#16
\lde
br x0
.endm
.macro W27S_DIRECT_SLAB nm,ldd,lde,d0m,dsm
.p2align 4
Zt \nm
cbz x1,.L_\nm\()_z
stp x29,x30,[sp,#-96]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
mov x20,x0
mov w23,w2
mov x15,x3
lsl x16,x15,#1
adr x12,.L_\nm\()_done
str x12,[x4]
add x12,x20,x1,lsl #4
str x4,[x12]
ldp x9,x24,[x20],#16
\lde
br x0
.L_\nm\()_done:
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
.L_\nm\()_z:
ret
.p2align 4
.L_\nm\()_t7d:
\d0m x1
\d0m x2
\d0m x3
\d0m x4
\d0m x5
\d0m x6
\d0m x7
\ldd
br x0
.p2align 4
.L_\nm\()_t6d:
\d0m x6
.L_\nm\()_t5d:
\d0m x5
.L_\nm\()_t4d:
\d0m x4
.L_\nm\()_t3d:
\d0m x3
.L_\nm\()_t2d:
\d0m x2
.L_\nm\()_t1d:
\d0m x1
\ldd
br x0
.p2align 4
.L_\nm\()_t7e:
\d0m x7
.L_\nm\()_t6e:
\d0m x6
.L_\nm\()_t5e:
\d0m x5
.L_\nm\()_t4e:
\d0m x4
.L_\nm\()_t3e:
\d0m x3
.L_\nm\()_t2e:
\d0m x2
.L_\nm\()_t1e:
\d0m x1
.L_\nm\()_t0e:
ldp x9,x24,[x20],#16
\lde
br x0
W27S_P2 \nm,p1_,\d0m,\dsm,\ldd,\lde,x15
W27S_P2 \nm,p2_,\d0m,\dsm,\ldd,\lde,x16
W27S_P3 \nm,p11_,\d0m,\dsm,\ldd,\lde,x15,x15
W27S_P3 \nm,p12_,\d0m,\dsm,\ldd,\lde,x15,x16
W27S_P3 \nm,p21_,\d0m,\dsm,\ldd,\lde,x16,x15
SYM_END \nm
.endm
W27S_DIRECT_SLAB _w27s_slab_direct_t7_ls64_asm,W27_LDD_LS64,W27_LDE_LS64,W27_D0_LSE,W27_DS_LSE
W27S_DIRECT_SLAB _w27s_slab_direct_t7_nols64_asm,W27_LDD_NOLS64,W27_LDE_NOLS64,W27_D0_LSE,W27_DS_LSE
W27S_DIRECT_SLAB _w27s_slab_direct_t7_v80_asm,W27_LDD_NOLS64,W27_LDE_NOLS64,W27_D0_V80,W27_DS_V80
