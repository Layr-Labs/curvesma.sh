.arch armv8.7-a+ls64
.text
.macro C8 a,b,c
sub x\a,x\b,x\c
.endm
.macro C9 a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro CA a,b,c
add x\a,x\b,#\c
.endm
.macro CB a,b,c
lsr x\a,x\b,#\c
.endm
.macro CC a,b
adc x\a,x\b,xzr
.endm
.macro u a,p,o
str x\a,[x\p],#\o
.endm
.macro Zl a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro Zm a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro Zr a,b
cmp x\a,x\b
.endm
.macro J a,p,i
ldrh w\a,[x\p,x\i,lsl #1]
.endm
.macro y a,b,c,s
add x\a,x\b,x\c,lsl #\s
.endm
.macro Zg a,l
cbz x\a,\l
.endm
.macro Zh a,l
cbnz x\a,\l
.endm
.macro W a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro Y a,p,i
str x\a,[x\p,x\i,lsl #3]
.endm
.macro a a,i
cmp x\a,#\i
.endm
.macro A a,b
mov x\a,x\b
.endm
.macro C a,i
mov x\a,#\i
.endm
.macro E a,b,i
CA \a,\b,\i
.endm
.macro F a,b,c
add x\a,x\b,x\c
.endm
.macro G a,b,c
adds x\a,x\b,x\c
.endm
.macro I a,b,c
mul x\a,x\b,x\c
.endm
.macro K a,b,c
umulh x\a,x\b,x\c
.endm
.macro L a,b,p,o
ldp x\a,x\b,[x\p,#\o]
.endm
.macro M a,b,p,o
C9 \a,\b,\p,\o
.endm
.macro N a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro O a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro P a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro R a,o
ldr x\a,[sp,#\o]
.endm
.macro T a,o
str x\a,[sp,#\o]
.endm
.macro U a,b,c,s
extr x\a,x\b,x\c,#\s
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
.macro LDADD8 a,b
ldadd x21,\a,[\b]
.endm
.macro f
ld64b x0,[x11]
u 16,0,8
CA 16,16,1
u 16,1,8
CA 16,16,1
u 16,2,8
CA 16,16,1
u 16,3,8
CA 16,16,1
u 16,4,8
CA 16,16,1
u 16,5,8
CA 16,16,1
u 16,6,8
CA 16,16,1
u 16,7,8
CA 16,16,1
st64b x0,[x11]
CA 11,11,64
.endm
.macro e
ldp x0,x1,[x11]
u 16,0,8
CA 16,16,1
u 16,1,8
CA 16,16,1
stp x0,x1,[x11],#16
.endm
.macro c
ldr x14,[x11]
u 16,14,8
u 14,11,8
CA 16,16,1
.endm
.macro CD a
adc x\a,xzr,xzr
.endm
.macro CF a
O 19,20,\a
.endm
.macro CK a,b
add \a,sp,\b
.endm
.macro CL a
mov x\a,xzr
.endm
.macro CP a,b
M \a,\b,0,16
.endm
.macro CQ a,b,c
U \a,\b,\c,63
.endm
.macro CT a
eor x5,x5,\a
.endm
.macro CU a
N \a,28,64
.endm
.macro CW
stp xzr,xzr,[x0,#32]
.endm
.macro CX a,b,c,d
CQ \a,\a,\b
CQ \b,\b,\c
CQ \c,\c,\d
.endm
.macro CY
b .Lg6_epilog
.endm
.macro CZ a,b
negs \a,\a
ngcs \b,\b
.endm
.macro E7
ldrsw x7,[x6,x0,lsl #2]
.endm
.macro E8
E 2,2,1
C8 7,7,12
C8 4,4,12
F 5,5,21
F 6,6,22
subs x3,x3,x20
.endm
.macro E9 a,b,c,d
K \a,\b,\c
G \d,\d,\a
.endm
.macro EA
R 0,128
stp x2,xzr,[x0,#0]
.endm
.macro EB
O 27,28,64
.endm
.macro EC a,b,c,d
I \a,\b,\c
G \d,\d,\a
.endm
.macro ED
subs x5,x5,x13
Y 5,0,3
cinc x9,x9,lo
E 10,10,1
.endm
.macro EE
udiv x3,x1,x2
P 1,3,2,1
.endm
.macro EF
udiv x3,x2,x1
P 2,3,1,2
.endm
.macro EJ
N 19,20,0
.endm
.macro EK a,b,c,d,e,f,g
L \a,\b,\c,\d
L \e,\f,\c,\g
.endm
.macro EL
b .Lg4_epilog
.endm
.macro EM
CK x0,#64
CK x1,#0
.endm
.macro EN
O 25,26,64
.endm
.macro EO
N 29,30,80
.endm
.macro EP
N 25,26,64
.endm
.p2align 4
SYM_DECL b15_c3_build_b0row_ls64
Zg 4,.Lb8
A 8,0
A 9,1
A 15,2
A 16,3
A 17,4
.Lb0:
C8 10,15,9
Zr 17,10
csel x10,x17,x10,lo
C8 17,17,10
y 11,8,9,3
and x12,x9,#7
Zg 12,.Lb2
C 13,8
C8 12,13,12
Zr 10,12
csel x12,x10,x12,lo
C8 10,10,12
tbz x12,#2,.Lr
e
e
.Lr:
tbz x12,#1,.Ls
e
.Ls:
tbz x12,#0,.Lb2
c
.Lb2:
a 10,64
b.lo .Lt
CB 12,10,6
and x10,x10,#63
y 13,11,12,9
.p2align 4
.Lb3:
f
f
f
f
f
f
f
f
Zr 11,13
b.lo .Lb3
.Lt:
a 10,16
b.lo .Lb4
CB 12,10,4
and x10,x10,#15
y 13,11,12,7
.Lu:
f
f
Zr 11,13
b.lo .Lu
.Lb4:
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
tbz x10,#0,.Lb7
c
.Lb7:
C 9,0
Zh 17,.Lb0
.Lb8:
ret
SYM_END b15_c3_build_b0row_ls64
.p2align 4
SYM_DECL w15_e8_owner_drain
cbz x1,.Ldd
A 9,0
mov w10,w2
A 12,1
lsr x11,x12,#11
cbz x11,.Ld8
.Ld64:
.rept 256
ld64b x0,[x9]
E 9,9,64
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
E 9,9,64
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
CF 16
O 21,22,32
O 25,26,48
EB
A 25,0
A 26,1
A 27,2
A 17,3
A 28,3
.Lw20uo:
L 2,19,25,8
a 19,0
b.lt .Lw20us
EK 3,20,25,24,8,9,40
a 8,0
b.le .Lw20us
subs x3,x19,x3
b.lt .Lw20ur
L 7,4,25,56
ldr x12,[x25,#80]
EK 5,6,25,88,21,22,104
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
E 25,25,120
subs x26,x26,#1
b.ne .Lw20uo
C8 0,17,28
CB 0,0,6
CU 27
N 25,26,48
N 21,22,32
N 19,20,16
ldp x29,x30,[sp],#80
ret
.Lw20uc:
cmp x3,x19
csel x16,x19,x3,gt
K 13,16,9
clz x14,x13
lsl x13,x13,x14
U 13,14,13,53
W 13,27,13
C8 14,7,13
asr x0,x14,#32
F 15,4,13
cmp x0,x15,asr #32
b.gt .Lw20ucn
asr x1,x15,#32
A 10,3
A 3,16
st64b x0,[x17]
A 3,10
E 17,17,64
.Lw20ucn:
E8
F 20,20,8
b.ge .Lw20uc
b .Lw20us
.Lw20ur:
a 20,0
b.ge .Lw20us
L 7,4,25,56
ldr x12,[x25,#80]
EK 5,6,25,88,21,22,104
.Lw20urn:
E8
F 20,20,8
b.ge .Lw20um
a 20,0
b.lt .Lw20urn
b .Lw20us
.Lw20uz:
C 0,0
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
.macro WE2 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #1
\a \c,\c,x27,lsl #1
LDADD8 \d,\b
str \c,[\d]
.endm
.macro WE3 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x12
\a \c,\c,x13
LDADD8 \d,\b
str \c,[\d]
.endm
.macro WE4 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
LDADD8 \d,\b
str \c,[\d]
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
.macro WK4 a,b,c,d
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
LDADD8 \d,\b
str \c,[\d]
.endm
.macro WK6 a,b,c,d
\a \b,\b,x12,lsl #1
\a \c,\c,x13,lsl #1
LDADD8 \d,\b
str \c,[\d]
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
CA 8,1,64
LD64_0 x8
ldr x9,[x19,x9,lsl #3]
br x9
.endm
.macro WT4_B_CONT
CA 9,0,64
LD64_0 x9
ldr x8,[x19,x0,lsl #3]
br x8
.endm
.macro WT4_A_CONT
CA 1,8,64
LD64_2 x1
ldr x0,[x19,x8,lsl #3]
br x0
.endm
.macro AV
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
AV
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
AV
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
.macro AU a,b,c
.irp pa,0,1,2,3,4,5,6,7
WT3_B \a,\b,\c,\pa
.endr
.endm
AU 0,add,0
AU 0,add,1
AU 0,add,2
AU 1,sub,0
AU 1,sub,1
AU 1,sub,2
.macro WT4_ALL s,op,pa,pb,pc,pd
.p2align 2
.Lw20_t4_\s\()_0_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x2,x3,x0
WP\pb \op,x4,x5,x0
WP\pc \op,x6,x7,x0
WP\pd \op,x8,x9,x0
AV
.p2align 2
.Lw20_t4_\s\()_1_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x0,x1,x9
WP\pb \op,x2,x3,x9
WP\pc \op,x4,x5,x9
WP\pd \op,x6,x7,x9
AV
.p2align 2
.Lw20_t4_\s\()_2_\pa\()_\pb\()_\pc\()_\pd:
WP\pb \op,x2,x3,x8
WP\pc \op,x4,x5,x8
WP\pd \op,x6,x7,x8
ldr x0,[x9,#64]
WP\pa \op,x0,x1,x8
AV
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
.macro C7 a,b
.irp pa,0,1,2,3
WT4_B \a,\b,\pa
.endr
.endm
C7 0,add
C7 1,sub
.macro C5 s,op,pid
.p2align 2
.Lw20_pat_\s\()_0_\pid:
WP\pid \op,x2,x3,x8
WTL0_A
.p2align 2
.Lw20_pat_\s\()_1_\pid:
WP\pid \op,x2,x3,x8
AV
.p2align 2
.Lw20_pat_\s\()_2_\pid:
WP\pid \op,x2,x3,x0
WTL0_B
.p2align 2
.Lw20_pat_\s\()_3_\pid:
WP\pid \op,x2,x3,x0
AV
.endm
.irp p,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109
C5 0,add,\p
C5 1,sub,\p
.endr
.p2align 2
.Lw20_sp_0:
WTL0_A
.p2align 2
.Lw20_sp_1:
WTL0_B
.p2align 2
.Lw20_sp_2:
AV
.p2align 2
.Lw20_tt3:
.macro WLT3_C s,w,t,pa,pb
.irp pc,0,1,2,3,4,5,6,7
.long .Lw20_t3\w\()_\s\()_\t\()_\pa\()_\pb\()_\pc - .Lw20_tt3
.endr
.endm
.macro WLT3_B a,b,c,d
.irp pb,0,1,2,3,4,5,6,7
WLT3_C \a,\b,\c,\d,\pb
.endr
.endm
.macro AI s,w,t
.irp pa,0,1,2,3,4,5,6,7
WLT3_B \s,\w,\t,\pa
.endr
.endm
AI 0,a,0
AI 0,a,1
AI 0,a,2
AI 0,b,0
AI 0,b,1
AI 0,b,2
AI 1,a,0
AI 1,a,1
AI 1,a,2
AI 1,b,0
AI 1,b,1
AI 1,b,2
.p2align 2
.Lw20_tt4:
.macro WLT4_D s,m,pa,pb,pc
.irp pd,0,1,2,3
.long .Lw20_t4_\s\()_\m\()_\pa\()_\pb\()_\pc\()_\pd - .Lw20_tt4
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
y 0,0,0,1
F 0,0,1
lsl x0,x0,#9
y 0,0,2,6
y 0,0,3,3
F 0,0,4
adr x6,.Lw20_tt3
E7
F 0,6,7
ret
SYM_END w20_get_pp3_t3_ptr
.p2align 4
SYM_DECL w20_get_pp3_t4_ptr
lsl x0,x0,#8
y 0,0,1,6
y 0,0,2,4
y 0,0,3,2
F 0,0,4
adr x6,.Lw20_tt4
E7
F 0,6,7
ret
SYM_END w20_get_pp3_t4_ptr
.p2align 4
SYM_DECL w20_get_pp3_pat_ptr
C 5,110
madd x0,x0,x5,x1
adr x6,.Lw20_tpat
E7
F 0,6,7
ret
SYM_END w20_get_pp3_pat_ptr
.p2align 4
SYM_DECL w20_get_pp3_sp_ptr
adr x6,.Lw20_tsp
E7
F 0,6,7
ret
SYM_END w20_get_pp3_sp_ptr
.p2align 4
SYM_DECL w20_polx_init_p2_ring
Zg 0,.Lk
stp x29,x30,[sp,#-96]!
CF 16
O 21,22,32
O 23,24,48
EN
O 27,28,80
sub sp,sp,#4096
sub sp,sp,#1056
A 29,0
EK 20,21,29,0,22,23,16
EK 24,25,29,32,26,27,48
ldr x28,[x29,#80]
Zg 20,.L6
Zg 21,.L6
Zg 23,.L6
Zg 28,.L6
C 19,0
.Lm:
ldrb w10,[x23,x19]
J 11,24,19
ldrb w12,[x23,x11]
J 11,24,11
ldrb w13,[x23,x11]
orr w10,w10,w12,lsl #1
orr w10,w10,w13,lsl #2
strb w10,[sp,x19]
E 19,19,1
a 19,729
b.lt .Lm
CK x30,#736
C 19,0
.Ln:
ldrb w10,[sp,x19]
J 11,25,19
ldrb w12,[sp,x11]
J 11,25,11
ldrb w13,[sp,x11]
orr w10,w10,w12,lsl #3
orr w10,w10,w13,lsl #6
strh w10,[x30,x19,lsl #1]
E 19,19,1
a 19,729
b.lt .Ln
CK x14,#2208
C 19,0
.Lo:
J 10,30,19
J 11,26,19
J 12,30,11
J 11,26,11
J 13,30,11
orr w10,w10,w12,lsl #9
orr w10,w10,w13,lsl #18
ldr w15,[x20,x10,lsl #2]
cmn w15,#1
b.eq .L6
str w15,[x14,x19,lsl #2]
E 19,19,1
a 19,729
b.lt .Lo
L 8,9,29,64
ldr x15,[x8]
C 19,0
.Lp:
y 2,27,19,4
ldp x0,x1,[x2]
y 20,28,19,10
C 23,0
A 24,0
A 25,15
.Lq:
a 23,4
csel x24,x1,x24,eq
and x3,x24,#0xFFFF
CB 24,24,16
and x4,x25,#7
CB 25,25,8
ldr w7,[x14,x3,lsl #2]
lsl x7,x7,#3
madd x10,x7,x22,x21
y 12,28,3,10
y 30,20,23,4
.macro RING_ST a
ldrb w6,[x9,x5]
madd x7,x6,x22,x10
add x11,x12,x5,lsl #7
C9 7,11,30,\a
.endm
A 5,4
RING_ST 0
CT #1
RING_ST 128
CT #2
RING_ST 384
CT #1
RING_ST 256
E 30,30,512
CT #4
RING_ST 256
CT #1
RING_ST 384
CT #2
RING_ST 128
CT #1
RING_ST 0
.purgem RING_ST
E 23,23,1
a 23,8
b.lt .Lq
E 19,19,1
a 19,729
b.lt .Lp
C 0,0
b .Li
.L6:
mov x0,#-1
.Li:
CK sp,#4096
CK sp,#1056
N 27,28,80
EP
N 23,24,48
N 21,22,32
N 19,20,16
ldp x29,x30,[sp],#96
ret
.Lk:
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
.macro AO k,op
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
AO p,add
AO n,sub
.p2align 4
SYM_DECL w21_polx_t6_get_stub_ptr
a 0,7
b.hi .Lw21_bad
adr x2,.Lw21_jt
ldrsw x3,[x2,x0,lsl #2]
F 0,2,3
ret
.Lw21_bad:
C 0,0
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
.macro AQ
Zl 19,20,0
Zl 21,22,16
.endm
.macro W20_L4B
Zl 23,24,64
Zl 25,26,80
.endm
.macro W20_L8B
Zl 27,28,64
Zl 29,30,80
Zl 14,15,96
Zl 16,17,112
.endm
.macro AJ d,a,b,c
mul \d,\a,\b
adds \d,\d,\c
umulh \c,\a,\b
adc \c,\c,xzr
.endm
.macro W20_R8B k
.Lg8_retB_\k:
ldr x0,[sp,#128]
C9 27,28,0,0
C9 29,30,0,16
C9 14,15,0,32
C9 16,17,0,48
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
.macro A6 a,b,c,d
negs \a,\a
ngcs \b,\b
ngcs \c,\c
ngcs \d,\d
.endm
.macro A5 a,b
ngcs \a,\a
ngcs \b,\b
.endm
.macro C6 k,ab,r0,r1,r2,r3
.Lg4_ret\ab\()_\k:
ldr x0,[sp,#128]
stp \r0,\r1,[x0,#0]
stp \r2,\r3,[x0,#16]
b .Lg4_epilog
.endm
.macro C3 k,ab,r0,r1,r2,r3,r4,r5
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
C9 19,20,0,0
C9 21,22,0,16
C9 23,24,0,32
C9 25,26,0,48
b .Lg8_epilog
.endm
.macro AA w,k,ah,bh,al,bl,nx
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
Zr 0,1
b.lo .Lg\w\()_ba_\k
Zr 1,5
b.lo .Lg\w\()_fbA_\k
adr x12,.Lg\w\()_post_\k
b .L_w20_lehmer_inner
.Lg\w\()_ba_\k:
Zr 0,5
b.lo .Lg\w\()_fbB_\k
adr x12,.Lg\w\()_post_\k
b .L_w20_lehmer_inner_ba
.Lg\w\()_post_\k:
mov w0,w2
CB 1,2,32
mov w2,w3
CB 3,3,32
mov x11,x4
.endm
.macro A4 w,k,ab,r,nb
.Lg\w\()_fb\ab\()_\k:
mov x4,\r
mov x3,#\nb
C8 3,3,2
.endm
.macro AD w,k
mov x0,sp
add x1,sp,#64
mov x2,#\k
adr x12,.Lg\w\()_fbAret_\k
b .L_w20_fb_step
.Lg\w\()_fbAret_\k:
cbz x0,.Lg\w\()_retA_\k
.endm
.macro AC w,k
add x0,sp,#64
mov x1,sp
mov x2,#\k
adr x12,.Lg\w\()_fbBret_\k
b .L_w20_fb_step
.Lg\w\()_fbBret_\k:
cbz x0,.Lg\w\()_retB_\k
.endm
.macro C4
Zm 19,20,0
Zm 23,24,64
Zm 21,22,16
Zm 25,26,80
.endm
.macro AZ
Zm 19,20,0
Zm 25,26,64
Zm 21,22,16
Zm 27,28,80
Zm 23,24,32
Zm 29,30,96
.endm
.macro AR
Zm 19,20,0
Zm 25,26,64
Zm 21,22,16
Zm 27,28,80
.endm
.macro AE
Zm 19,20,0
Zm 27,28,64
Zm 21,22,16
Zm 29,30,80
.endm
.macro AY
Zm 23,24,32
Zm 25,26,48
.endm
.macro AW
Zl 19,20,0
Zl 21,22,16
Zl 23,24,32
Zl 25,26,48
.endm
.macro AX
Zl 19,20,0
Zl 21,22,16
Zl 23,24,32
.endm
.macro W20_L6B
Zl 25,26,64
Zl 27,28,80
Zl 29,30,96
.endm
.macro AN a,b,c,d
mul \a,\c,\d
umulh \b,\c,\d
.endm
.macro AS a,b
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
.macro AM a,b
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
.macro AT a,b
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
Zr 0,5
b.lo .L_li_done_even
udiv x4,x1,x0
msub x1,x4,x0,x1
madd x3,x4,x2,x3
Zr 1,5
b.lo .L_li_done_odd
.endm
.macro AG a,b,c,d
mul \a,\b,\c
adcs \d,\d,\a
.endm
.macro AF a,b,c,d
umulh \a,\b,\c
adcs \d,\d,\a
.endm
.macro AP a,b,c,d,e,f
mul x15,\a,x3
mul x13,x15,x19
adds xzr,\a,x13
AG x13,x15,x20,\b
AG x13,x15,x21,\c
AG x13,x15,x22,\d
.if \f
adcs \e,\e,xzr
adc x16,xzr,xzr
.else
adcs \e,\e,x16
adc x17,xzr,xzr
.endif
umulh x13,x15,x19
adds \b,\b,x13
AF x13,x15,x20,\c
AF x13,x15,x21,\d
AF x13,x15,x22,\e
.if \f
CC 16,16
.else
CC 16,17
.endif
.endm
.macro AK a,b,c,d,e,f,g,h
mul x26,\a,x3
mul x17,x26,x19
adds xzr,\a,x17
AG x17,x26,x20,\b
AG x17,x26,x21,\c
AG x17,x26,x22,\d
AG x17,x26,x23,\e
AG x17,x26,x24,\f
.if \h
adcs \g,\g,xzr
adc x27,xzr,xzr
.else
adcs \g,\g,x27
adc x28,xzr,xzr
.endif
umulh x17,x26,x19
adds \b,\b,x17
AF x17,x26,x20,\c
AF x17,x26,x21,\d
AF x17,x26,x22,\e
AF x17,x26,x23,\f
AF x17,x26,x24,\g
.if \h
CC 27,27
.else
CC 27,28
.endif
.endm
.macro A9 a,b,c,d,e,f,g,h,i,j
mul x0,\a,x3
mul x1,x0,x19
adds xzr,\a,x1
AG x1,x0,x20,\b
AG x1,x0,x21,\c
AG x1,x0,x22,\d
AG x1,x0,x23,\e
AG x1,x0,x24,\f
AG x1,x0,x25,\g
AG x1,x0,x26,\h
.if \j
adcs \i,\i,xzr
adc x2,xzr,xzr
.else
adcs \i,\i,x2
adc x4,xzr,xzr
.endif
umulh x1,x0,x19
adds \b,\b,x1
AF x1,x0,x20,\c
AF x1,x0,x21,\d
AF x1,x0,x22,\e
AF x1,x0,x23,\f
AF x1,x0,x24,\g
AF x1,x0,x25,\h
AF x1,x0,x26,\i
.if \j
CC 2,2
.else
CC 2,4
.endif
.endm
.macro A8 a,b,c,d,e
mul \b,\a,\a
adcs \d,\d,\b
umulh \c,\a,\a
adcs \e,\e,\c
.endm
.macro A7 a,b
lsr \a,\a,x5
lsl x10,\b,x8
orr \a,\a,x10
.endm
.macro CE a
A6 x\a,x20,x21,x22
.endm
.macro CG a,b,c
AG x0,x\a,x\b,x\c
.endm
.macro CH a,b,c
AF x1,x\a,x\b,x\c
.endm
.macro CI a
AS x19,x\a
.endm
.macro CJ a,b,c
AJ x\a,x19,x\b,x\c
.endm
.macro CN a,b,c
A4 \a,\b,A,x0,\c
.endm
.macro CO a,b,c
A4 \a,\b,B,x1,\c
.endm
.macro CV a
AM x20,x\a
.endm
.macro E6
A6 x27,x28,x29,x30
.endm
.macro EI
AN x13,x5,x6,x5
G 13,13,9
CC 9,5
W 5,0,3
.endm
.macro ER a,b,c
negs \a,\a
A5 \b,\c
.endm
.macro ES
A7 x4,x6
A7 x6,x7
.endm
.globl _w20_strip2_asm
.p2align 2
_w20_strip2_asm:
.Ld:
ldr x4,[x1,#0]
Zg 4,.L_s2_slow
rbit x5,x4
clz x5,x5
Zh 5,.L_s2_fast_sh
CL 9
.L_s2_cp0:
ldp x6,x7,[x1],#16
stp x6,x7,[x0],#16
E 9,9,2
Zr 9,2
b.lo .L_s2_cp0
C 0,1
ret
.L_s2_fast_sh:
neg x8,x5
a 2,8
b.eq .L_s2_sh8
a 2,6
b.eq .L_s2_sh6
a 2,4
b.ne .L_s2_slow
EK 4,6,1,0,7,9,16
ES
A7 x7,x9
lsr x9,x9,x5
M 4,6,0,0
CP 7,9
C 0,1
ret
.L_s2_sh6:
EK 4,6,1,0,7,9,16
L 11,12,1,32
ES
A7 x7,x9
A7 x9,x11
A7 x11,x12
lsr x12,x12,x5
M 4,6,0,0
CP 7,9
M 11,12,0,32
C 0,1
ret
.L_s2_sh8:
EK 4,6,1,0,7,9,16
EK 11,12,1,32,13,14,48
ES
A7 x7,x9
A7 x9,x11
A7 x11,x12
A7 x12,x13
A7 x13,x14
lsr x14,x14,x5
M 4,6,0,0
CP 7,9
M 11,12,0,32
M 13,14,0,48
C 0,1
ret
.L_s2_slow:
CL 3
.L_s2_find:
Zr 3,2
b.hs .L_s2_zero
W 4,1,3
Zh 4,.L_s2_found
E 3,3,1
b .L_s2_find
.L_s2_zero:
CL 4
.L_s2_zloop:
Zr 4,2
b.hs .L_s2_zret
str xzr,[x0,x4,lsl #3]
E 4,4,1
b .L_s2_zloop
.L_s2_zret:
CL 0
ret
.L_s2_found:
rbit x5,x4
clz x5,x5
C8 6,2,3
y 7,1,3,3
Zg 5,.L_s2_cw
neg x8,x5
CL 9
sub x10,x6,#1
.L_s2_shl:
Zr 9,10
b.hs .L_s2_shlast
W 11,7,9
E 12,9,1
W 13,7,12
lsr x11,x11,x5
lsl x13,x13,x8
orr x11,x11,x13
Y 11,0,9
A 9,12
b .L_s2_shl
.L_s2_shlast:
W 11,7,10
lsr x11,x11,x5
Y 11,0,10
b .L_s2_zp
.L_s2_cw:
CL 9
.L_s2_cwl:
Zr 9,6
b.hs .L_s2_zp
W 11,7,9
Y 11,0,9
E 9,9,1
b .L_s2_cwl
.L_s2_zp:
A 9,6
.L_s2_zpl:
Zr 9,2
b.hs .L_s2_ok
str xzr,[x0,x9,lsl #3]
E 9,9,1
b .L_s2_zpl
.L_s2_ok:
C 0,1
ret
.globl _w20_mont_sqr4_asm
.p2align 2
_w20_mont_sqr4_asm:
.L2:
sub sp,sp,#32
CF 0
O 21,22,16
EK 19,20,1,0,21,22,16
AN x5,x14,x19,x20
CJ 6,21,14
CJ 7,22,14
A 8,14
EC 12,20,21,7
AG x12,x20,x22,x8
CD 9
E9 13,20,21,8
AF x13,x20,x22,x9
EC 12,21,22,9
CD 10
E9 13,21,22,10
CB 11,10,63
CX 10,9,8,7
CQ 7,7,6
CQ 6,6,5
lsl x5,x5,#1
AN x4,x13,x19,x19
G 5,5,13
A8 x20,x12,x13,x6,x7
A8 x21,x12,x13,x8,x9
I 12,22,22
adcs x10,x10,x12
K 13,22,22
adc x11,x11,x13
EK 19,20,2,0,21,22,16
AP x4,x5,x6,x7,x8,1
AP x5,x6,x7,x8,x9,0
AP x6,x7,x8,x9,x10,0
AP x7,x8,x9,x10,x11,0
M 8,9,0,0
CP 10,11
AQ
CK sp,#32
ret
.globl _w20_mont_sqr6_asm
.p2align 2
_w20_mont_sqr6_asm:
.L1:
sub sp,sp,#80
CF 0
O 21,22,16
AY
EB
EK 19,20,1,0,21,22,16
L 23,24,1,32
AN x5,x25,x19,x20
CJ 6,21,25
CJ 7,22,25
CJ 8,23,25
CJ 9,24,25
A 10,25
EC 16,20,21,7
AG x16,x20,x22,x8
AG x16,x20,x23,x9
AG x16,x20,x24,x10
CD 11
E9 17,20,21,8
AF x17,x20,x22,x9
AF x17,x20,x23,x10
AF x17,x20,x24,x11
EC 16,21,22,9
AG x16,x21,x23,x10
AG x16,x21,x24,x11
CD 12
E9 17,21,22,10
AF x17,x21,x23,x11
AF x17,x21,x24,x12
EC 16,22,23,11
AG x16,x22,x24,x12
CD 13
E9 17,22,23,12
AF x17,x22,x24,x13
EC 16,23,24,13
CD 14
E9 17,23,24,14
CB 15,14,63
CX 14,13,12,11
CX 11,10,9,8
CX 8,7,6,5
lsl x5,x5,#1
AN x4,x17,x19,x19
G 5,5,17
A8 x20,x16,x17,x6,x7
A8 x21,x16,x17,x8,x9
A8 x22,x16,x17,x10,x11
A8 x23,x16,x17,x12,x13
I 16,24,24
adcs x14,x14,x16
K 17,24,24
adc x15,x15,x17
EK 19,20,2,0,21,22,16
L 23,24,2,32
AK x4,x5,x6,x7,x8,x9,x10,1
AK x5,x6,x7,x8,x9,x10,x11,0
AK x6,x7,x8,x9,x10,x11,x12,0
AK x7,x8,x9,x10,x11,x12,x13,0
AK x8,x9,x10,x11,x12,x13,x14,0
AK x9,x10,x11,x12,x13,x14,x15,0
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
M 10,11,0,0
CP 12,13
M 14,15,0,32
AW
CU 27
CK sp,#80
ret
.globl _w20_mont_sqr8_asm
.p2align 2
_w20_mont_sqr8_asm:
.L0:
sub sp,sp,#96
CF 0
O 21,22,16
AY
EB
O 29,30,80
A 29,0
A 30,2
EK 19,20,1,0,21,22,16
EK 23,24,1,32,25,26,48
AN x5,x2,x19,x20
CJ 6,21,2
CJ 7,22,2
CJ 8,23,2
CJ 9,24,2
CJ 10,25,2
CJ 11,26,2
A 12,2
EC 0,20,21,7
CG 20,22,8
CG 20,23,9
CG 20,24,10
CG 20,25,11
CG 20,26,12
CD 13
E9 1,20,21,8
CH 20,22,9
CH 20,23,10
CH 20,24,11
CH 20,25,12
CH 20,26,13
EC 0,21,22,9
CG 21,23,10
CG 21,24,11
CG 21,25,12
CG 21,26,13
CD 14
E9 1,21,22,10
CH 21,23,11
CH 21,24,12
CH 21,25,13
CH 21,26,14
EC 0,22,23,11
CG 22,24,12
CG 22,25,13
CG 22,26,14
CD 15
E9 1,22,23,12
CH 22,24,13
CH 22,25,14
CH 22,26,15
EC 0,23,24,13
CG 23,25,14
CG 23,26,15
CD 16
E9 1,23,24,14
CH 23,25,15
CH 23,26,16
EC 0,24,25,15
CG 24,26,16
CD 17
E9 1,24,25,16
CH 24,26,17
EC 0,25,26,17
CD 27
E9 1,25,26,27
CB 28,27,63
CX 27,17,16,15
CX 15,14,13,12
CX 12,11,10,9
CX 9,8,7,6
CQ 6,6,5
lsl x5,x5,#1
AN x4,x1,x19,x19
G 5,5,1
A8 x20,x0,x1,x6,x7
A8 x21,x0,x1,x8,x9
A8 x22,x0,x1,x10,x11
A8 x23,x0,x1,x12,x13
A8 x24,x0,x1,x14,x15
A8 x25,x0,x1,x16,x17
I 0,26,26
adcs x27,x27,x0
K 1,26,26
adc x28,x28,x1
EK 19,20,30,0,21,22,16
EK 23,24,30,32,25,26,48
A9 x4,x5,x6,x7,x8,x9,x10,x11,x12,1
A9 x5,x6,x7,x8,x9,x10,x11,x12,x13,0
A9 x6,x7,x8,x9,x10,x11,x12,x13,x14,0
A9 x7,x8,x9,x10,x11,x12,x13,x14,x15,0
A9 x8,x9,x10,x11,x12,x13,x14,x15,x16,0
A9 x9,x10,x11,x12,x13,x14,x15,x16,x17,0
A9 x10,x11,x12,x13,x14,x15,x16,x17,x27,0
A9 x11,x12,x13,x14,x15,x16,x17,x27,x28,0
M 12,13,29,0
M 14,15,29,16
M 16,17,29,32
M 27,28,29,48
AW
CU 27
EO
CK sp,#96
ret
.p2align 2
.L_w20_lehmer_inner:
C 2,1
movz x3,#1,lsl #32
.L_li_loop:
WLP
WLP
WLP
WLP
b .L_li_loop
.L_li_done_even:
CL 4
br x12
.L_li_done_odd:
C 4,1
br x12
.p2align 2
.L_w20_lehmer_inner_ba:
C 2,1
movz x3,#1,lsl #32
udiv x4,x1,x0
P 1,4,0,1
madd x3,x4,x2,x3
Zr 1,5
b.lo .L_li_done_odd
b .L_li_loop
.p2align 2
.L_w20_fb_step:
sub x5,x2,#1
.Lh:
W 6,1,5
Zh 6,.Lj
Zg 5,.Lc
sub x5,x5,#1
b .Lh
.Lc:
CL 0
br x12
.Lj:
clz x8,x6
E 9,5,1
lsl x7,x9,#6
C8 7,7,8
C8 9,3,7
sub x3,x9,#32
Zg 8,.Ll
lsl x7,x6,x8
Zg 5,.L7
sub x10,x5,#1
W 11,1,10
neg x10,x8
lsr x11,x11,x10
orr x7,x7,x11
b .L7
.Ll:
A 7,6
.L7:
CB 7,7,32
E 7,7,1
udiv x6,x4,x7
CB 7,3,6
and x8,x3,#63
CL 9
CL 10
Zg 8,.Lb
CL 4
neg x11,x8
.Le:
F 3,10,7
Zr 3,2
b.hs .Lf
W 13,1,10
lsl x5,x13,x8
lsr x4,x4,x11
orr x5,x5,x4
A 4,13
EI
ED
b .Le
.Lb:
F 3,10,7
Zr 3,2
b.hs .Lf
W 5,1,10
EI
ED
b .Lb
.Lf:
C 0,1
br x12
.globl _w20_gcd4_lehmer_asm
.p2align 2
_w20_gcd4_lehmer_asm:
.L3:
.macro H
sub sp,sp,#240
O 19,20,144
O 21,22,160
O 23,24,176
O 25,26,192
O 27,28,208
O 29,30,224
T 0,128
L 19,20,1,0
L 21,22,1,16
.endm
H
EK 23,24,2,0,25,26,16
AA 4,4,x22,x26,x21,x25,.Lg4_k3
CI 23
CV 24
AM x21,x25
AT x22,x26
W20_N4 4,4,x19,x20,x21,x22,x23,x24,x25,x26
CN 4,4,256
C4
AD 4,4
AQ
b .Lg4_k4
CO 4,4,256
C4
AC 4,4
W20_L4B
b .Lg4_k4
C6 4,A,x19,x20,x21,x22
C6 4,B,x23,x24,x25,x26
AA 4,3,x21,x25,x20,x24,.Lg4_k2
CI 23
CV 24
AT x21,x25
Zh 11,.Lg4_chkB_3
a 21,0
b.ge .Lg4_k3
ER x19,x20,x21
b .Lg4_k3
.Lg4_chkB_3:
a 25,0
b.ge .Lg4_k3
ER x23,x24,x25
b .Lg4_k3
CN 4,3,192
CF 0
O 23,24,64
T 21,16
T 25,80
AD 4,3
EJ
R 21,16
b .Lg4_k3
CO 4,3,192
CF 0
O 23,24,64
T 21,16
T 25,80
AC 4,3
N 23,24,64
R 25,80
b .Lg4_k3
.Lg4_retA_3:
.macro Z
R 0,128
M 19,20,0,0
.endm
.macro EG
Z
stp x21,xzr,[x0,#16]
.endm
.macro EH
Z
CP 21,22
.endm
EG
EL
.Lg4_retB_3:
R 0,128
M 23,24,0,0
stp x25,xzr,[x0,#16]
EL
AA 4,2,x20,x24,x19,x23,.Lg4_k1
CI 23
AT x20,x24
Zh 11,.Lg4_chkB_2
a 20,0
b.ge .Lg4_k2
CZ x19,x20
b .Lg4_k2
.Lg4_chkB_2:
a 24,0
b.ge .Lg4_k2
CZ x23,x24
b .Lg4_k2
CN 4,2,128
CF 0
O 23,24,64
AD 4,2
EJ
b .Lg4_k2
CO 4,2,128
CF 0
O 23,24,64
AC 4,2
N 23,24,64
b .Lg4_k2
.Lg4_retA_2:
Z
stp xzr,xzr,[x0,#16]
EL
.Lg4_retB_2:
R 0,128
M 23,24,0,0
stp xzr,xzr,[x0,#16]
EL
.Lg4_k1:
A 1,19
A 2,23
Zg 1,.Lg4_g64_retb
Zg 2,.Lg4_g64_reta
.Lg4_g64_loop:
EE
Zg 1,.Lg4_g64_retb
EF
Zh 2,.Lg4_g64_loop
.Lg4_g64_reta:
A 2,1
.Lg4_g64_retb:
EA
stp xzr,xzr,[x0,#16]
.Lg4_epilog:
.macro h
N 19,20,144
N 21,22,160
N 23,24,176
N 25,26,192
N 27,28,208
N 29,30,224
add sp,sp,#240
ret
.endm
h
.globl _w20_gcd6_lehmer_asm
.p2align 2
_w20_gcd6_lehmer_asm:
.L4:
H
L 23,24,1,32
EK 25,26,2,0,27,28,16
L 29,30,2,32
AA 6,6,x24,x30,x23,x29,.Lg6_k5
CI 25
CV 26
AM x21,x27
AM x22,x28
AM x23,x29
AT x24,x30
Zh 11,.Lg6_chkB_6
a 24,0
b.ge .Lg6_k6
CE 19
A5 x23,x24
b .Lg6_k6
.Lg6_chkB_6:
a 30,0
b.ge .Lg6_k6
A6 x25,x26,x27,x28
A5 x29,x30
b .Lg6_k6
CN 6,6,384
AZ
AD 6,6
AX
b .Lg6_k6
CO 6,6,384
AZ
AC 6,6
W20_L6B
b .Lg6_k6
C3 6,A,x19,x20,x21,x22,x23,x24
C3 6,B,x25,x26,x27,x28,x29,x30
AA 6,5,x23,x29,x22,x28,.Lg6_k4
CI 25
CV 26
AM x21,x27
AM x22,x28
AT x23,x29
Zh 11,.Lg6_chkB_5
a 23,0
b.ge .Lg6_k5
CE 19
ngcs x23,x23
b .Lg6_k5
.Lg6_chkB_5:
a 29,0
b.ge .Lg6_k5
A6 x25,x26,x27,x28
ngcs x29,x29
b .Lg6_k5
CN 6,5,320
AR
T 23,32
T 29,96
AD 6,5
AQ
R 23,32
b .Lg6_k5
CO 6,5,320
AR
T 23,32
T 29,96
AC 6,5
EP
N 27,28,80
R 29,96
b .Lg6_k5
.Lg6_retA_5:
EH
stp x23,xzr,[x0,#32]
CY
.Lg6_retB_5:
.macro Z3
R 0,128
M 25,26,0,0
.endm
Z3
CP 27,28
stp x29,xzr,[x0,#32]
CY
AA 6,4,x22,x28,x21,x27,.Lg6_k3
CI 25
CV 26
AM x21,x27
AT x22,x28
Zh 11,.Lg6_chkB_4
a 22,0
b.ge .Lg6_k4
CE 19
b .Lg6_k4
.Lg6_chkB_4:
a 28,0
b.ge .Lg6_k4
A6 x25,x26,x27,x28
b .Lg6_k4
CN 6,4,256
AR
AD 6,4
AQ
b .Lg6_k4
CO 6,4,256
AR
AC 6,4
EP
N 27,28,80
b .Lg6_k4
.Lg6_retA_4:
EH
CW
CY
.Lg6_retB_4:
Z3
CP 27,28
CW
CY
AA 6,3,x21,x27,x20,x26,.Lg6_k2
CI 25
CV 26
AT x21,x27
Zh 11,.Lg6_chkB_3
a 21,0
b.ge .Lg6_k3
ER x19,x20,x21
b .Lg6_k3
.Lg6_chkB_3:
a 27,0
b.ge .Lg6_k3
ER x25,x26,x27
b .Lg6_k3
CN 6,3,192
CF 0
EN
T 21,16
T 27,80
AD 6,3
EJ
R 21,16
b .Lg6_k3
CO 6,3,192
CF 0
EN
T 21,16
T 27,80
AC 6,3
EP
R 27,80
b .Lg6_k3
.Lg6_retA_3:
EG
CW
CY
.Lg6_retB_3:
Z3
stp x27,xzr,[x0,#16]
CW
CY
AA 6,2,x20,x26,x19,x25,.Lg6_k1
CI 25
AT x20,x26
Zh 11,.Lg6_chkB_2
a 20,0
b.ge .Lg6_k2
CZ x19,x20
b .Lg6_k2
.Lg6_chkB_2:
a 26,0
b.ge .Lg6_k2
CZ x25,x26
b .Lg6_k2
CN 6,2,128
CF 0
EN
AD 6,2
EJ
b .Lg6_k2
CO 6,2,128
CF 0
EN
AC 6,2
EP
b .Lg6_k2
.Lg6_retA_2:
Z
.macro X
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
.endm
X
CY
.Lg6_retB_2:
Z3
X
CY
.Lg6_k1:
A 1,19
A 2,25
Zg 1,.Lg6_g64_retb
Zg 2,.Lg6_g64_reta
.Lg6_g64_loop:
EE
Zg 1,.Lg6_g64_retb
EF
Zh 2,.Lg6_g64_loop
.Lg6_g64_reta:
A 2,1
.Lg6_g64_retb:
EA
X
.Lg6_epilog:
h
.globl _w20_gcd8_lehmer_asm
.p2align 2
_w20_gcd8_lehmer_asm:
.L5:
H
EK 23,24,1,32,25,26,48
EK 27,28,2,0,29,30,16
EK 14,15,2,32,16,17,48
AA 8,8,x26,x17,x25,x16,.Lg8_k7
CI 27
.macro v
AM x20,x28
AM x21,x29
AM x22,x30
AM x23,x14
.endm
v
AM x24,x15
AM x25,x16
AT x26,x17
Zh 11,.Lg8_chkB_8
a 26,0
b.ge .Lg8_k8
CE 19
A5 x23,x24
A5 x25,x26
b .Lg8_k8
.Lg8_chkB_8:
a 17,0
b.ge .Lg8_k8
E6
A5 x14,x15
A5 x16,x17
b .Lg8_k8
CN 8,8,512
AE
.macro Z0
O 23,24,32
O 14,15,96
.endm
Z0
O 25,26,48
O 16,17,112
AD 8,8
AW
b .Lg8_k8
CO 8,8,512
AE
Z0
O 25,26,48
O 16,17,112
AC 8,8
W20_L8B
b .Lg8_k8
W20_R8A 8
W20_R8B 8
AA 8,7,x25,x16,x24,x15,.Lg8_k6
CI 27
v
AM x24,x15
AT x25,x16
Zh 11,.Lg8_chkB_7
a 25,0
b.ge .Lg8_k7
CE 19
A5 x23,x24
ngcs x25,x25
b .Lg8_k7
.Lg8_chkB_7:
a 16,0
b.ge .Lg8_k7
E6
A5 x14,x15
ngcs x16,x16
b .Lg8_k7
CN 8,7,448
AE
Z0
T 25,48
T 16,112
AD 8,7
AX
R 25,48
b .Lg8_k7
CO 8,7,448
AE
Z0
T 25,48
T 16,112
AC 8,7
CU 27
EO
N 14,15,96
R 16,112
b .Lg8_k7
.Lg8_retA_7:
EH
M 23,24,0,32
stp x25,xzr,[x0,#48]
b .Lg8_epilog
.Lg8_retB_7:
.macro z
R 0,128
M 27,28,0,0
M 29,30,0,16
.endm
z
M 14,15,0,32
stp x16,xzr,[x0,#48]
b .Lg8_epilog
AA 8,6,x24,x15,x23,x14,.Lg8_k5
CI 27
v
AT x24,x15
Zh 11,.Lg8_chkB_6
a 24,0
b.ge .Lg8_k6
CE 19
A5 x23,x24
b .Lg8_k6
.Lg8_chkB_6:
a 15,0
b.ge .Lg8_k6
E6
A5 x14,x15
b .Lg8_k6
CN 8,6,384
AE
Z0
AD 8,6
AX
b .Lg8_k6
CO 8,6,384
AE
Z0
AC 8,6
CU 27
EO
N 14,15,96
b .Lg8_k6
.Lg8_retA_6:
EH
M 23,24,0,32
.macro D
stp xzr,xzr,[x0,#48]
b .Lg8_epilog
.endm
D
.Lg8_retB_6:
z
M 14,15,0,32
D
AA 8,5,x23,x14,x22,x30,.Lg8_k4
CI 27
CV 28
AM x21,x29
AM x22,x30
AT x23,x14
Zh 11,.Lg8_chkB_5
a 23,0
b.ge .Lg8_k5
CE 19
ngcs x23,x23
b .Lg8_k5
.Lg8_chkB_5:
a 14,0
b.ge .Lg8_k5
E6
ngcs x14,x14
b .Lg8_k5
CN 8,5,320
AE
T 23,32
T 14,96
AD 8,5
AQ
R 23,32
b .Lg8_k5
CO 8,5,320
AE
T 23,32
T 14,96
AC 8,5
CU 27
EO
R 14,96
b .Lg8_k5
.Lg8_retA_5:
EH
stp x23,xzr,[x0,#32]
D
.Lg8_retB_5:
z
stp x14,xzr,[x0,#32]
D
AA 8,4,x22,x30,x21,x29,.Lg8_k3
CI 27
CV 28
AM x21,x29
AT x22,x30
Zh 11,.Lg8_chkB_4
a 22,0
b.ge .Lg8_k4
CE 19
b .Lg8_k4
.Lg8_chkB_4:
a 30,0
b.ge .Lg8_k4
E6
b .Lg8_k4
CN 8,4,256
AE
AD 8,4
AQ
b .Lg8_k4
CO 8,4,256
AE
AC 8,4
CU 27
EO
b .Lg8_k4
.Lg8_retA_4:
EH
CW
D
.Lg8_retB_4:
z
CW
D
AA 8,3,x21,x29,x20,x28,.Lg8_k2
CI 27
CV 28
AT x21,x29
Zh 11,.Lg8_chkB_3
a 21,0
b.ge .Lg8_k3
ER x19,x20,x21
b .Lg8_k3
.Lg8_chkB_3:
a 29,0
b.ge .Lg8_k3
ER x27,x28,x29
b .Lg8_k3
CN 8,3,192
CF 0
EB
T 21,16
T 29,80
AD 8,3
EJ
R 21,16
b .Lg8_k3
CO 8,3,192
CF 0
EB
T 21,16
T 29,80
AC 8,3
CU 27
R 29,80
b .Lg8_k3
.Lg8_retA_3:
EG
CW
D
.Lg8_retB_3:
R 0,128
M 27,28,0,0
stp x29,xzr,[x0,#16]
CW
D
AA 8,2,x20,x28,x19,x27,.Lg8_k1
CI 27
AT x20,x28
Zh 11,.Lg8_chkB_2
a 20,0
b.ge .Lg8_k2
CZ x19,x20
b .Lg8_k2
.Lg8_chkB_2:
a 28,0
b.ge .Lg8_k2
CZ x27,x28
b .Lg8_k2
CN 8,2,128
CF 0
EB
AD 8,2
EJ
b .Lg8_k2
CO 8,2,128
CF 0
EB
AC 8,2
CU 27
b .Lg8_k2
.Lg8_retA_2:
Z
X
D
.Lg8_retB_2:
R 0,128
M 27,28,0,0
X
D
.Lg8_k1:
A 1,19
A 2,27
Zg 1,.Lg8_g64_retb
Zg 2,.Lg8_g64_reta
.Lg8_g64_loop:
EE
Zg 1,.Lg8_g64_retb
EF
Zh 2,.Lg8_g64_loop
.Lg8_g64_reta:
A 2,1
.Lg8_g64_retb:
EA
X
stp xzr,xzr,[x0,#48]
.Lg8_epilog:
h
.globl _w20_srt_leaf_198_asm
.p2align 2
_w20_srt_leaf_198_asm:
.L8:
.macro V
sub sp,sp,#176
O 19,20,128
O 21,22,144
O 29,30,160
A 19,0
A 20,1
ldr x4,[x1,#0]
A 5,4
C 6,2
P 7,4,5,6
.endm
V
.macro g
I 5,5,7
P 7,4,5,6
I 5,5,7
P 7,4,5,6
I 5,5,7
P 7,4,5,6
I 5,5,7
P 7,4,5,6
I 5,5,7
neg x21,x5
.endm
g
.macro Z1
mov x0,sp
A 1,2
A 2,20
A 3,21
.endm
Z1
bl .L2
EM
A 2,20
A 3,21
bl .L2
A 0,19
A 1,20
CK x2,#64
bl .L3
.macro Z2
N 19,20,128
N 21,22,144
N 29,30,160
add sp,sp,#176
ret
.endm
Z2
.globl _w20_srt_leaf_383_asm
.p2align 2
_w20_srt_leaf_383_asm:
.L9:
V
g
Z1
bl .L1
EM
A 2,20
A 3,21
bl .L1
CK x0,#0
CK x1,#64
A 2,20
A 3,21
bl .L1
A 0,19
A 1,20
CK x2,#0
bl .L4
Z2
.globl _w20_srt_leaf_472_asm
.p2align 2
_w20_srt_leaf_472_asm:
.La:
V
g
Z1
bl .L0
EM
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
CK x2,#64
bl .L5
Z2
.p2align 4
.macro W27_D0_LSE reg
add x8,x24,\reg
staddb w23,[x8]
.endm
.macro W27_D0_V80 reg
add x8,x24,\reg
ldrb w14,[x8]
add w14,w14,w23
strb w14,[x8]
.endm
.macro W27_DS_LSE step
add x8,x8,\step
staddb w23,[x8]
.endm
.macro W27_DS_V80 step
add x8,x8,\step
ldrb w14,[x8]
add w14,w14,w23
strb w14,[x8]
.endm
.macro W27_LD_LS64
ld64b x0,[x9]
add x9,x9,#64
.endm
.macro W27_LD_NOLS64
ldp x0,x1,[x9,#0]
ldp x2,x3,[x9,#16]
ldp x4,x5,[x9,#32]
ldp x6,x7,[x9,#48]
add x9,x9,#64
.endm
SYM_DECL _w27s_o4_strip_dispatch_asm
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
.macro W27S_P2 nm,pn,d0m,dsm,ldm,pa
.p2align 4
.L_\nm\()_\pn\()d:
W27S_S1 \d0m,\dsm,x1,\pa
W27S_S1 \d0m,\dsm,x2,\pa
W27S_S1 \d0m,\dsm,x3,\pa
W27S_S1 \d0m,\dsm,x4,\pa
W27S_S1 \d0m,\dsm,x5,\pa
W27S_S1 \d0m,\dsm,x6,\pa
W27S_S1 \d0m,\dsm,x7,\pa
\ldm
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
\ldm
br x0
.endm
.macro W27S_P3 nm,pn,d0m,dsm,ldm,pa,pb
.p2align 4
.L_\nm\()_\pn\()d:
W27S_S2 \d0m,\dsm,x1,\pa,\pb
W27S_S2 \d0m,\dsm,x2,\pa,\pb
W27S_S2 \d0m,\dsm,x3,\pa,\pb
W27S_S2 \d0m,\dsm,x4,\pa,\pb
W27S_S2 \d0m,\dsm,x5,\pa,\pb
W27S_S2 \d0m,\dsm,x6,\pa,\pb
W27S_S2 \d0m,\dsm,x7,\pa,\pb
\ldm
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
\ldm
br x0
.endm
.macro W27S_DIRECT_SLAB nm,ldm,d0m,dsm
.p2align 4
SYM_DECL \nm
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
str x4,[x20,x1,lsl #4]
ldp x9,x24,[x20],#16
\ldm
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
\ldm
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
\ldm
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
\ldm
br x0
W27S_P2 \nm,p1_,\d0m,\dsm,\ldm,x15
W27S_P2 \nm,p2_,\d0m,\dsm,\ldm,x16
W27S_P3 \nm,p11_,\d0m,\dsm,\ldm,x15,x15
W27S_P3 \nm,p12_,\d0m,\dsm,\ldm,x15,x16
W27S_P3 \nm,p21_,\d0m,\dsm,\ldm,x16,x15
SYM_END \nm
.endm
W27S_DIRECT_SLAB _w27s_slab_direct_t7_ls64_asm,W27_LD_LS64,W27_D0_LSE,W27_DS_LSE
W27S_DIRECT_SLAB _w27s_slab_direct_t7_nols64_asm,W27_LD_NOLS64,W27_D0_LSE,W27_DS_LSE
W27S_DIRECT_SLAB _w27s_slab_direct_t7_v80_asm,W27_LD_NOLS64,W27_D0_V80,W27_DS_V80
