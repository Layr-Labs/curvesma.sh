.macro gB a,b,c
lsr x\a,x\b,#\c
.endm
.macro gC a,b,c
ldr x\a,[x\b],#\c
.endm
.macro gD a,b
stp xzr,xzr,[x\a,#\b]
.endm
.macro J4
BB 10,0
J 15,15,0
.endm
.macro BW
U5H 0
l 11,11,24
.endm
.macro Xg5
udiv x15,x3,x19
msub x16,x15,x19,x3
O 15,184
A 17,0
.endm
.macro Xg6
H 0,0,1
H 2,2,3
H 4,4,5
H 6,6,7
H 0,0,2
H 4,4,6
.endm
.macro Xg7
B 6,2f
and x7,x6,#65535
gB 6,6,16
AM 6,14,6,3
.endm
.macro hS
gA
H 0,0,4
H 16,16,0
.endm
.macro Xk8
G 0,1,27,0
G 2,3,27,16
G 4,5,27,32
.endm
.macro H5c
gC 0,6,8
staddb w13,[x0]
AN 7
n 3b
.endm
.macro LD8
J0 272
O 5,160
O 6,176
r 0,4,224
.endm
.macro J2
gA
H 16,0,4
.endm
.macro U5D
Q 3,152
hY x3
U 19,20,96
.endm
.macro U5M
BB 11,15
BB 17,0
J 15,15,0
.endm
.macro hO
E3
AN 16
n 1b
.endm
.macro hP
l 10,11,14
J4
.endm
.macro A7 a,b
l \a,\a,\b
.endm
.macro AF a
A7 11,\a
.endm
.macro BE a
lsl \a,\a,#3
.endm
.macro Af a,b
tbz x9,\a,\b
.endm
.macro Ah a,b
sub \a,\a,\b
.endm
.macro Aw a,b
U \a,\b,224
.endm
.macro Ao a
S \a,\a,13
.endm
.macro Ap a
S \a,\a,15
.endm
.macro BS a,b,c
Q \a,240
I 5,\a,\b
U5C \c,_w52_u1
.endm
.macro BH a
C 16,17,29,\a
.endm
.macro hR a
gB 8,9,4
B 8,\a
and x9,x9,#15
.endm
.macro BT a,b,c,d
t \a,\b,\c,\d,#0x7fffffffffff
.endm
.macro J3 a,b
I 16,29,\a
AM 16,16,\b,6
.endm
.macro BU a,b,c
Bd 17,\a
BH \b
Bd 16,\c
.endm
.macro Ax
Av 0,11
.endm
.macro BI
Aw 10,11
.endm
.macro BV a
AF \a
A7 17,\a
.endm
.macro BJ a,b
AN 8
n \a
B 9,\b
.endm
.macro hT a,b
tst x20,x20
csel \a,\a,\b,pl
.endm
.macro hU a
A 27,0
A 28,\a
A 29,3
.endm
.macro BX a,b,c
F \a,\b,64
F \c,\a,64
.endm
.macro hV a,b
j \a,\a,20
m \b
AL \a,\a,21
.endm
.macro hW a,b,c
AU 22,3,\a,\b
Ak 23,4,3,\c,0,\b
.endm
.macro hX a
a 5,0
U5C \a,_w52_u1
.endm
.macro Ba
A 10,11
.endm
.macro J5
b _w52_cf
.endm
.macro Xp0 a,b,c
Be
Bg 19,0,\a
Ak 20,2,1,\b,0,\a
Ak 21,3,2,\c,0,46
.endm
.macro I a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro AM a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro O a,b
str x\a,[sp,#\b]
.endm
.macro Q a,b
ldr x\a,[sp,#\b]
.endm
.macro Ac a,b,c
str x\a,[x\b,#\c]
.endm
.macro u a,b,c
adcs x\a,x\b,x\c
.endm
.macro AU a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro Av a,b
ldr x\a,[x\b]
.endm
.macro AK a,b
ld64b x\a,[x\b]
.endm
.macro M a,b,c
ldr x\a,[x\b,x\c]
.endm
.macro Am a
mov x\a,xzr
.endm
.macro E3
Ax
U5H 0
Av 0,17
BW
A7 17,24
.endm
.macro J1
Ax
BW
Aq 16,16,1
n 1b
.endm
.macro he
Ai 40,80
y
E 48,96,9
y
E 56,112,18
y
E 64,128,27
y
.endm
.macro hI
Q 10,224
Ac 0,10,16
BR 272
.endm
.macro KP4
and x11,x10,#65535
gB 10,10,16
AM 10,14,10,3
.endm
.macro ho
A 14,7
neg x0,x7
tst x15,#1
csel x20,x0,x7,ne
.endm
.macro hJ
Ac 0,10,8
I 0,10,16
.endm
.macro hq
Xk8
.endm
.macro hL
Ac 0,10,0
I 0,10,8
.endm
.macro hr
LD8
.endm
.macro hM
l 0,26,8
l 1,26,9
.endm
.macro hu
umulh x12,x16,x12
A7 26,12
.endm
.macro hv
AU 16,16,0,53
AM 17,17,16,7
.endm
.macro i6
gw
C 8,9,17,64
u 19,19,8
.endm
.macro i7
A7 0,8
A7 1,9
A7 2,10
.endm
.macro i8
Ah x9,#4
gq 11,15
.endm
.macro AN a
Aq \a,\a,1
.endm
.macro Ak a,b,c,d,e,f
gU \a,\b,\c,\d
Bg \a,\e,\f
.endm
.macro BK a,b,c
adds \a,\a,\b
k \c
.endm
.macro A4 a,b
gX \a,\a,\b
.endm
.macro gO
V x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24
.endm
.macro Qh
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
.endm
.macro Sa
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
.endm
.arch armv8.7-a+ls64
.text
.macro G a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro S a,b,c
add x\a,x\b,x\c
.endm
.macro N a,b
mov x\a,x\b
.endm
.macro gX a,b,c
subs x\a,x\b,#\c
.endm
.macro t a,b,c,d,e
extr \a,\b,\c,\d
and \a,\a,\e
.endm
.macro AY n
.p2align 4
.globl \n
\n:
.endm
.macro gF
J 0,0,1
J 2,2,3
J 4,4,5
J 6,6,7
J 0,0,2
.endm
.macro gN
gF
J 4,4,6
.endm
.macro l a,c,e
add x\a,x\c,x\e
.endm
.macro AL a,c,e
sub x\a,x\c,x\e
.endm
.macro Aq a,c,e
subs x\a,x\c,#\e
.endm
.macro j a,c,e
adds x\a,x\c,x\e
.endm
.macro J a,c,e
orr x\a,x\c,x\e
.endm
.macro A a,c
mov x\a,x\c
.endm
.macro a a,c
mov x\a,#\c
.endm
.macro B a,c
cbz x\a,\c
.endm
.macro K a,c
cbnz x\a,\c
.endm
.macro L a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro C a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro U a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro r a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro BA a,c
adr x\a,\c
.endm
.macro J6 a,c,e
add x\a,x\c,x\e,lsl #3
.endm
.macro e a
stp xzr,xzr,[x8,#\a]
.endm
.macro n a
b.ne \a
.endm
.macro m a
b.mi \a
.endm
.macro h a
b.hs \a
.endm
.macro c a
b.lo \a
.endm
.macro k a
b.eq \a
.endm
.macro gK
r 19,20,16
r 21,22,32
r 23,24,48
.endm
.macro J0 f
stp x29,x30,[sp,#-\f]!
gK
r 25,26,64
r 27,28,80
.endm
.macro gL
U 23,24,48
U 21,22,32
U 19,20,16
.endm
.macro BR f
U 27,28,80
U 25,26,64
gL
ldp x29,x30,[sp],#\f
.endm
.macro H0c
gN
J 0,0,4
J 16,16,0
.endm
.macro MO p
ld64b x0,[x\p]
H0c
.endm
.macro NO a,c,e,f
C 0,1,8,\a
C 2,3,8,\c
C 4,5,8,\e
C 6,7,8,\f
H0c
.endm
.macro NZ a,c,e,f
e \a
e \c
e \e
e \f
.endm
.macro X0
staddb w10,[x3]
.endm
.macro X1
staddb w10,[x4]
.endm
.macro X9
staddb w10,[x5]
.endm
.macro Xa
staddb w10,[x6]
.endm
.macro Xr6
X0
Ao 3
X0
Ap 3
X0
X1
Ao 4
X1
Ap 4
X1
X9
Ao 5
X9
Ap 5
X9
Xa
.endm
.macro Xb
staddb w10,[x0]
.endm
.macro gG
Xb
Ao 0
Xb
Ap 0
Xb
.endm
.macro Xc
staddb w10,[x1]
.endm
.macro Xh
staddb w10,[x2]
.endm
.macro Xr7
add x9,x9,#64
gG
Xc
Ao 1
Xc
Ap 1
Xc
Xh
Ao 2
Xh
Ap 2
Xh
.endm
.macro Z2
staddb w10,[x7]
.endm
.macro Xs7
Xr7
Xr6
Ao 6
Xa
Ap 6
Xa
Z2
Ao 7
.endm
.macro H0a
Xs7
Z2
Ap 7
Z2
.endm
.macro BZ8 a,b,c
ld64b x0,[\c]
st64b x0,[\a]
stp x1,x0,[\b,#-16]!
stp x3,x2,[\b,#-16]!
stp x5,x4,[\b,#-16]!
stp x7,x6,[\b,#-16]!
add \c,\c,#64
add \a,\a,#64
.endm
.macro H0b
BZ8 x19,x20,x21
BZ8 x22,x23,x24
.endm
.p2align 4
.globl w25_b15_snap_2par_ls64_asm
w25_b15_snap_2par_ls64_asm:
B 4,.L00
stp x19,x20,[sp,#-64]!
Qh
N 19,0
AM 20,0,4,4
N 21,1
N 22,2
AM 23,2,4,4
N 24,3
N 25,4
A4 25,64
c .L01
.p2align 4
.L02:
.rept 8
H0b
.endr
A4 25,64
h .L02
.L01:
BK x25,#64,.Li
A4 25,8
c .L03
.L04:
H0b
A4 25,8
h .L04
.L03:
BK x25,#8,.Li
.L05:
gC 0,21,8
str x0,[x19],#8
str x0,[x20,#-8]!
gC 1,24,8
str x1,[x22],#8
str x1,[x23,#-8]!
A4 25,1
n .L05
.Li:
Sa
ldp x19,x20,[sp],#64
.L00:
ret
.macro Xz3 a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ld64b x8,[\a]
adds \b,\b,x8
adcs \c,\c,x9
adcs \d,\d,x10
adcs \e,\e,x11
adcs \f,\f,x12
adcs \g,\g,x13
adcs \h,\h,x14
adcs \i,\i,x15
add \a,\a,#64
ld64b x8,[\a]
adcs \j,x8,xzr
adcs \k,x9,xzr
adcs \m,x10,xzr
adcs \n,x11,xzr
adcs \p,x12,xzr
adc \q,x13,xzr
.endm
.macro s a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ld64b x8,[\a]
adds \b,\b,x8
adcs \c,\c,x9
adcs \d,\d,x10
adcs \e,\e,x11
adcs \f,\f,x12
adcs \g,\g,x13
adcs \h,\h,x14
adcs \i,\i,x15
add \a,\a,#64
ld64b x8,[\a]
adcs \j,\j,x8
adcs \k,\k,x9
adcs \m,\m,x10
adcs \n,\n,x11
adcs \p,\p,x12
adc \q,\q,x13
.endm
.macro Sb a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ldr x16,[x30,#\a]
add x16,x16,x25,lsl #7
s x16,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q
.endm
.p2align 4
.macro hy a,b
add \a,\a,\b,lsl #6
ld64b x8,[\a]
S 0,26,8
S 1,26,9
S 2,26,10
S 3,26,11
S 4,26,12
S 5,26,13
S 6,26,14
.endm
.macro Bd a,b
add x\a,x\a,x\b,lsl #6
ld64b x8,[x\a]
S 0,0,8
S 1,1,9
S 2,2,10
S 3,3,11
S 4,4,12
S 5,5,13
S 6,6,14
.endm
.macro v a,b
ldp x8,x9,[x30,#\b]
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.p2align 4
.globl w25_pack14_p51_priv47_u384_ls64_asm
w25_pack14_p51_priv47_u384_ls64_asm:
B 2,.L09
Ah sp,#112
stp x19,x20,[sp,#0]
Qh
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
N 7,2
N 27,0
N 28,1
N 29,3
N 30,4
.p2align 4
.Lw25p_w:
ldp x0,x1,[x28],#48
C 2,3,28,-32
C 4,5,28,-16
AU 26,0,0,55
BT x19,x1,x0,#55
BT x20,x2,x1,#38
BT x21,x3,x2,#21
AU 22,3,4,47
BT x23,x4,x3,#51
BT x24,x5,x4,#34
gB 25,5,17
BH 0
hy x16,x19
BU 20,16,21
BU 22,32,23
BU 24,48,25
v 0,0
v 1,16
v 2,32
v 3,48
v 4,64
v 5,80
v 6,96
stp x0,x1,[x27],#112
G 2,3,27,-96
G 4,5,27,-80
Ac 6,27,-64
hy x17,x19
BH 64
Bd 16,20
BU 21,80,22
BU 23,96,24
Bd 17,25
v 0,112
v 1,128
v 2,144
v 3,160
v 4,176
v 5,192
v 6,208
G 0,1,27,-56
G 2,3,27,-40
G 4,5,27,-24
Ac 6,27,-8
A4 7,1
n .Lw25p_w
U 29,30,80
U 27,28,64
Sa
U 19,20,0
add sp,sp,#112
.L09:
ret
.p2align 4
.globl _w26_b15_apply_c3_fused_ls64_asm
_w26_b15_apply_c3_fused_ls64_asm:
subs x14,x1,x0
b.ls .L2
mov w10,w2
N 13,3
N 15,4
N 9,0
A4 14,1024
c .L0a
.L0b:
.macro Za
AK 0,9
.endm
.rept 16
Za
H0a
.endr
A4 14,1024
h .L0b
.L0a:
BK x14,#1024,.L2
A4 14,64
c .L0c
.L0d:
Za
H0a
A4 14,64
h .L0d
.L0c:
BK x14,#64,.L2
.L0e:
gC 0,9,8
gG
A4 14,8
n .L0e
.L2:
ret
.macro i0 a,b,c
Aq \a,\b,\c
.endm
.macro Az a
.p2align 4
.globl \a
\a:
.endm
.macro F a,c,e
add x\a,x\c,#\e
.endm
.macro H a,c,e
orr x\a,x\c,x\e
.endm
.macro Al a,c,e
ldp x\a,x\c,[x8,#\e]
.endm
.macro A6 a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro AG a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro gE f
stp x29,x30,[sp,#-\f]!
A6 19,20,16
A6 21,22,32
A6 23,24,48
A6 25,26,64
A6 27,28,80
.endm
.macro ia f
AG 27,28,80
AG 25,26,64
AG 23,24,48
AG 21,22,32
AG 19,20,16
ldp x29,x30,[sp],#\f
.endm
.macro gA
Xg6
.endm
.macro p
gA
H 16,0,4
.endm
.macro Xz0
hS
.endm
.macro i p
ld64b x0,[x\p]
Xz0
.endm
.macro SZ_MT p
st64b x20,[x\p]
.endm
.macro SZ_MA p
F \p,\p,768
.endm
.macro Au q,a,c,e,f
\q \a
\q \c
\q \e
\q \f
.endm
.macro hz q
Au \q,8,9,10,11
Au \q,12,13,14,15
Au \q,19,28,29,30
.endm
.macro Y
tst x16,#0x8080808080808080
.endm
.macro gI
AK 0,8
p
i 9
i 10
i 11
Au MO,12,13,14,15
.endm
.macro T h,y
gI
Au MO,19,28,29,30
Y
b.ne \h
\y:
hz SZ_MT
hz SZ_MA
.endm
.macro X g,o
and x16,x\g,#0x8080808080808080
cbz x16,1f
2:
rbit x13,x16
clz x13,x13
S 14,8,12
F 14,14,\o
add x14,x14,x13,lsr #3
str w14,[x10,x11,lsl #2]
F 11,11,1
sub x13,x16,#1
ands x16,x16,x13
b.ne 2b
1:
.endm
.macro i2
X 0,0
X 1,8
X 2,16
X 3,24
X 4,32
X 5,40
X 6,48
X 7,56
.endm
.macro R a,c,k
\a:
adr x16,\c
mov x0,x8
mov x1,#\k
b .L0f
.endm
.macro i5 a,c,e,f
gD 8,\a
gD 8,\c
gD 8,\e
gD 8,\f
.endm
.macro i1 a
\a -448,-432,-416,-400
\a -384,-368,-352,-336
\a -320,-304,-288,-272
\a -256,-240,-224,-208
\a -192,-176,-160,-144
\a -128,-112,-96,-80
\a -64,-48,-32,-16
\a 0,16,32,48
\a 64,80,96,112
\a 128,144,160,176
\a 192,208,224,240
\a 256,272,288,304
\a 320,336,352,368
\a 384,400,416,432
\a 448,464,480,496
.endm
.macro o h,y
Al 0,1,-512
Al 2,3,-496
Al 4,5,-480
Al 6,7,-464
p
i1 NO
Y
b.ne \h
\y:
i5 -512,-496,-480,-464
i1 NZ
F 8,8,1024
.endm
.macro q a,c
\a:
adr x15,\c
b .L0g
.endm
.macro SZ_AC8
Al 0,1,0
Al 2,3,16
Al 4,5,32
Al 6,7,48
.endm
.macro SZ_LD8
AK 0,8
.endm
.macro Ay u
5:
\u
H 13,0,1
H 14,2,3
H 16,4,5
H 13,13,14
H 14,6,7
H 16,16,14
H 16,16,13
Y
b.eq 6f
i2
6:
F 8,8,64
i0 9,9,1
b.ne 5b
.endm
Az w27_scanzero_12x8_ls64_asm
.macro Aa a
i0 17,17,\a
.endm
.macro g a
adds x17,x17,\a
.endm
B 0,.Lj
B 1,.Lj
gE 192
AL 4,3,0
A6 2,4,96
str xzr,[sp,#112]
N 17,1
.irp k,20,21,22,23,24,25,26,27
mov x\k,#0
.endr
N 8,0
Aa 12
c .L0h
BX 9,8,10
BX 11,10,12
BX 13,12,14
BX 15,14,19
BX 28,19,29
F 30,29,64
Aa 84
c .L0i
.p2align 4
.L0j:
T .L06,.L07
T .L08,.L0y
T .L0z,.L0A
T .L0B,.L0C
T .L0D,.L0E
T .L0F,.L0G
T .L0H,.L0I
T .L0J,.L0K
Aa 96
h .L0j
.L0i:
g #84
c .L0k
.p2align 4
.L0l:
T .L0L,.L0M
Aa 12
h .L0l
.L0k:
g #12
k .L0
Aa 8
c .L0m
gI
Y
n .L0N
.L0n:
Au SZ_MT,8,9,10,11
Au SZ_MT,12,13,14,15
F 8,8,512
B 17,.L0
b .Ld
.L0h:
g #12
k .L0
b .Ld
.L0m:
g #8
k .L0
.Ld:
SZ_LD8
p
Y
n .L0o
.L0p:
SZ_MT 8
F 8,8,64
Aa 1
n .Ld
.L0:
Q 0,112
ia 192
ret
.Lj:
a 0,0
ret
R .L06,.L07,12
R .L08,.L0y,12
R .L0z,.L0A,12
R .L0B,.L0C,12
R .L0D,.L0E,12
R .L0F,.L0G,12
R .L0H,.L0I,12
R .L0J,.L0K,12
R .L0L,.L0M,12
R .L0N,.L0n,8
.L0o:
adr x16,.L0p
N 0,8
a 1,1
.L0f:
A6 8,9,120
A6 10,11,136
A6 12,13,152
A6 14,16,168
N 8,0
N 9,1
AG 10,12,96
Q 11,112
Ay SZ_LD8
O 11,112
AG 14,16,168
AG 12,13,152
AG 10,11,136
AG 8,9,120
br x16
Az w27_scanzero_64l_nols64_asm
B 0,.Lk
B 1,.Lk
gE 112
AL 12,3,0
N 10,2
a 11,0
N 17,1
F 8,0,512
Aa 64
c .L0q
.p2align 4
.L0r:
o .L0O,.L0P
o .L0Q,.L0R
o .L0S,.L0T
o .L0U,.L0V
Aa 64
h .L0r
.L0q:
g #64
Aa 16
c .L0s
.p2align 4
.L0t:
o .L0W,.L0X
Aa 16
h .L0t
.L0s:
Ah x8,#512
g #16
k .L0u
.L0v:
SZ_AC8
p
Y
n .L0w
.L0x:
i5 0,16,32,48
F 8,8,64
Aa 1
n .L0v
.L0u:
N 0,11
ia 112
ret
.Lk:
a 0,0
ret
q .L0O,.L0P
q .L0Q,.L0R
q .L0S,.L0T
q .L0U,.L0V
q .L0W,.L0X
.L0g:
A6 8,9,96
Ah x8,#512
a 9,16
Ay SZ_AC8
AG 8,9,96
br x15
.L0w:
SZ_AC8
i2
b .L0x
.macro KH a
.p2align 4
.globl w30_\a
w30_\a:
.Lq\a:
.endm
.macro KC_ls64
F 9,9,64
Za
.endm
.macro KC_nols64
F 9,9,64
C 0,1,9,0
C 2,3,9,16
C 4,5,9,32
C 6,7,9,48
.endm
.macro KC_m80
KC_nols64
.endm
.macro KTd_ls64
KC_ls64
br x0
.endm
.macro KTd_nols64
KC_nols64
br x0
.endm
.macro KTd_v80
KTd_nols64
.endm
.macro KTe_ls64
br x29
.endm
.macro KTe_nols64
br x29
.endm
.macro KTe_v80
br x29
.endm
.macro KPL a,r,n
ldadd \r,x0,[\a]
.endm
.macro KPV a,r,n
ldr x0,[\a]
F 8,0,\n
str x8,[\a]
.endm
.macro AZ m,o,a,b
\o \a,x24,\a
\o \b,x25,\b
KP\m \a,x21,8
str \b,[x0]
.endm
.macro d m,o,a,b,c
\o \a,x24,\a
KP\m \a,x12,16
\o \b,x25,\b
\o \c,x25,\c
stp \b,\c,[x0]
.endm
.macro hA m,o,a,b,c,d
\o \a,x24,\a
KP\m \a,x13,24
\o \b,x25,\b
\o \c,x25,\c
\o \d,x25,\d
stp \b,\c,[x0]
str \d,[x0,#16]
.endm
.macro Je o
\o x2,x25,x2
\o x3,x25,x3
\o x4,x25,x4
\o x5,x25,x5
.endm
.macro J8 o,b
Je \o
stp x2,x3,[\b]
stp x4,x5,[\b,#16]
.endm
.macro Ja o,b
J8 \o,\b
\o x6,x25,x6
\o x7,x25,x7
stp x6,x7,[\b,#32]
.endm
.macro hg m,o
\o x1,x24,x1
KP\m x1,x19,32
J8 \o,x0
.endm
.macro Xq7 m,o
\o x1,x24,x1
KP\m x1,x26,40
J8 \o,x0
\o x6,x25,x6
Ac 6,0,32
.endm
.macro Xqa m,o
\o x1,x24,x1
KP\m x1,x27,48
Ja \o,x0
.endm
.macro KHL o,n
\o x1,x24,x1
a 0,\n
ldadd x0,x8,[x1]
Ja \o,x8
.endm
.macro KHV o,n
\o x1,x24,x1
Av 8,1
F 0,8,\n
str x0,[x1]
Ja \o,x8
.endm
.macro Xr5 o
\o x1,x25,x1
Je \o
\o x6,x25,x6
\o x7,x25,x7
G 1,2,8,48
G 3,4,8,64
G 5,6,8,80
Ac 7,8,96
.endm
.macro Xr4 o,a
KC_\a
\o x0,x25,x0
\o x1,x25,x1
Je \o
\o x6,x25,x6
\o x7,x25,x7
G 0,1,8,48
G 2,3,8,64
G 4,5,8,80
G 6,7,8,96
.endm
.macro KY_ls64
KC_ls64
A 8,1
br x8
.endm
.macro KY_nols64
F 1,9,64
br x2
.endm
.macro KY_m80
KY_nols64
.endm
.macro Bm m,s,o,t,i
KH \s\()_c6\t
Xqa \m,\o
KT\t
KH \s\()_c5\t
Xq7 \m,\o
KT\t
KH \s\()_c41\t
hg \m,\o
AZ \m,\o,x6,x7
KT\t
KH \s\()_c4\t
hg \m,\o
KT\t
KH \s\()_c32\t
hA \m,\o,x1,x2,x3,x4
d \m,\o,x5,x6,x7
KT\t
KH \s\()_c31\t
hA \m,\o,x1,x2,x3,x4
AZ \m,\o,x5,x6
KT\t
KH \s\()_c3\t
hA \m,\o,x1,x2,x3,x4
KT\t
KH \s\()_c22\t
d \m,\o,x1,x2,x3
d \m,\o,x4,x5,x6
KT\t
KH \s\()_c211\t
d \m,\o,x1,x2,x3
AZ \m,\o,x4,x5
AZ \m,\o,x6,x7
KT\t
KH \s\()_c21\t
d \m,\o,x1,x2,x3
AZ \m,\o,x4,x5
KT\t
KH \s\()_c2\t
d \m,\o,x1,x2,x3
KT\t
KH \s\()_c13\t
AZ \m,\o,x1,x2
AZ \m,\o,x3,x4
AZ \m,\o,x5,x6
KT\t
KH \s\()_c12\t
AZ \m,\o,x1,x2
AZ \m,\o,x3,x4
KT\t
KH \s\()_c11\t
AZ \m,\o,x1,x2
KT\t
KH \s\()_h13\t
KH\m \o,104
KT\t
KH \s\()_k7\t
Xr5 \o
KT\t
KH \s\()_h14c8\t
KH\m \o,112
Xr4 \o,\i
KT\t
KH \s\()_c1hyb\t
KY_\i
.endm
.macro hD m,t,i
Bm \m,p,add,d\t,\i
Bm \m,p,add,e\t,\i
Bm \m,n,sub,d\t,\i
Bm \m,n,sub,e\t,\i
.endm
hD L,_ls64,ls64
hD L,_nols64,nols64
hD V,_v80,m80
AY w30_polx_7d_get_stub_ptr
cmp x0,#215
b.hi .Lqb
BA 2,.Lqj
ldrsw x3,[x2,x0,lsl #2]
l 0,2,3
ret
.Lqb:
a 0,0
ret
.macro D a
.long .Lq\a-.Lqj
.endm
.macro Bh s,t
D \s\()_c6\t
D \s\()_c5\t
D \s\()_c41\t
D \s\()_c4\t
D \s\()_c32\t
D \s\()_c31\t
D \s\()_c3\t
D \s\()_c22\t
D \s\()_c211\t
D \s\()_c21\t
D \s\()_c2\t
D \s\()_c13\t
D \s\()_c12\t
D \s\()_c11\t
D \s\()_h13\t
D \s\()_k7\t
D \s\()_h14c8\t
D \s\()_c1hyb\t
.endm
.macro Jd t
Bh p,d\t
Bh p,e\t
Bh n,d\t
Bh n,e\t
.endm
.p2align 2
.Lqj:
Jd _ls64
Jd _nols64
Jd _v80
.macro gH
gF
J 4,4,6
J 16,16,0
J 16,16,4
hV 19,1f
.endm
.macro BY
add x17,x22,x19,lsl #6
ld64b x0,[x17]
gH
1:
.endm
.macro gY
and x8,x0,#0xffff
gB 9,0,16
J6 9,14,9
.endm
.macro gJ
gC 10,9,8
staddb w13,[x10]
Aq 8,8,1
.endm
.macro BC
add x17,x22,x24,lsl #6
a 15,8
2:
ldr x0,[x17],#8
B 0,3f
gY
4:
gJ
n 4b
3:
Aq 15,15,1
n 2b
.endm
AY w32_b15_unfold_full8_ls64_asm
B 3,.Ly8
stp x29,x30,[sp,#-64]!
gK
.macro gM
AL 19,0,2
A 20,1
A 21,2
A 12,3
.endm
gM
AM 22,4,2,6
A 14,5
mov w13,w6
Aq 12,12,8
c .Lyb
.p2align 4
.Ly6:
A 24,19
a 16,0
.rept 8
BY
.endr
K 16,.Ly9
.Ly7:
Aq 12,12,8
h .Ly6
.Lyb:
BK x12,#8,.Ly5
A 24,19
.Lyc:
BC
hV 24,5f
5:
AN 12
n .Lyc
A 19,24
b .Ly5
.Ly9:
a 23,8
.Lya:
BC
hV 24,6f
6:
AN 23
n .Lya
b .Ly7
.Ly5:
l 0,19,21
gL
ldp x29,x30,[sp],#64
.Ly8:
ret
.macro CF_SETUP lb,end_lb
B 3,\end_lb
LD8
BA 16,\lb
J5
\lb:
Aw 0,4
Q 14,160
ldr w13,[sp,#176]
.endm
.macro hY r
U 1,2,136
madd x6,\r,x1,x0
udiv x7,x6,x2
msub x6,x7,x2,x6
O 6,248
.endm
.macro Xr
cmp x16,#0
cset x0,ne
Q 15,184
l 8,15,0
AL 16,16,0
O 16,192
r 17,19,200
A 19,8
.endm
.macro Xs breg,dreg
tst x20,x20
AL 9,\breg,11
cneg x9,x9,mi
udiv x9,x9,\dreg
F 9,9,1
cmp x9,x19
csel x9,x19,x9,hi
AL 19,19,9
.endm
.macro U5N d
Q 16,192
U 17,19,200
U 1,2,136
A7 17,1
cmp x17,x2
c 1f
AL 17,17,2
1:
AN 19
n \d
Q 0,248
.endm
.macro hK r
M 0,22,\r
M 1,23,\r
M 2,24,\r
M 3,25,\r
M 4,26,\r
M 5,27,\r
M 6,28,\r
M 7,29,\r
.endm
.macro U8T a
M 6,\a,10
Xg7
3:
H5c
2:
.endm
.macro ib
U8T 22
U8T 23
U8T 24
U8T 25
U8T 26
U8T 27
U8T 28
U8T 29
.endm
.macro Xpa
hK 11
AF 20
hS
.endm
AY w32_b15_unfold_8tab_dir_asm
CF_SETUP .L8cf,.Lyg
C 22,23,4,0
C 24,25,4,16
C 26,27,4,32
C 28,29,4,48
U5D
U 21,5,112
Q 12,128
sub x4,x21,#8
hT x4,xzr
O 4,232
A 21,5
Xg5
.L8p:
lsl x11,x17,#3
Xr
.L8r:
Q 4,232
Xs 4,x21
hR .L8t
.p2align 4
.Ln:
Ba
hK 11
AF 20
J2
.rept 15
Xpa
.endr
K 16,.Lb
.La:
BJ .Ln,.L8w
.L8t:
Ba
.LM:
hK 10
J2
B 16,.LS
ib
.LS:
A7 10,20
AN 9
n .LM
A 11,10
.L8w:
B 19,.L8n
AF 12
b .L8r
.Lb:
a 16,16
.Lm:
ib
A7 10,20
AN 16
n .Lm
b .La
.L8n:
U5N .L8p
BR 272
.Lyg:
ret
.macro Sc
umulh x12,x14,x15
l 26,26,12
umulh x12,x17,x16
l 26,26,12
ubfx x15,x14,#0,#52
.endm
.macro BP
add x16,x16,x15,lsl #7
.endm
.macro Xz6 a,b,c,d,e,f,g,h,i,j,k,m,n,p
ldp x14,x17,[x28],#112
C 15,16,29,0
Sc
gB 25,14,52
I 16,30,0
BP
Xz3 x16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
.endm
.macro BQ a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r,s,t
ldp x14,x17,[x28,#\a]
ldp x15,x16,[x29,#\b]
Sc
lsr x14,x14,#52
orr x25,x25,x14,lsl #\d
ldr x16,[x30,#\c]
BP
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro Xz5 a,b,c,e,f,g,h,i,j,k,m,n,p,q,r,s,t
C 14,17,28,\a
C 15,16,29,\b
Sc
gB 25,14,52
I 16,30,\c
BP
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro f a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r
ubfx x15,x17,#0,#52
lsr x14,x17,#52
orr x25,x25,x14,lsl #\b
ldr x16,[x30,#\a]
BP
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro Xz4 a,c,d,e,f,g,h,i,j,k,m,n,p,q,r
AU 15,17,0,52
gB 25,17,52
I 16,30,\a
BP
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro V a,b,c,d,e,f,g,h,i,j,k,m,n,p
mov x26,#32
Xz6 \a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 8,6,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BQ -96,16,16,13,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 24,20,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BQ -80,32,32,27,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Sb 112,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xz4 40,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BQ -64,48,48,7,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 56,15,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BQ -48,64,64,23,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 72,31,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Sb 120,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xz5 -32,80,80,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 88,8,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BQ -16,96,96,16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 104,24,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Sb 128,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
lsr x26,x26,#56
F 16,29,128
add x16,x16,x26,lsl #7
ld64b x8,[x16]
subs \a,\a,x8
sbcs \b,\b,x9
sbcs \c,\c,x10
sbcs \d,\d,x11
sbcs \e,\e,x12
sbcs \f,\f,x13
sbcs \g,\g,x14
sbcs \h,\h,x15
F 16,16,64
ld64b x8,[x16]
sbcs \i,\i,x8
sbcs \j,\j,x9
sbcs \k,\k,x10
sbcs \m,\m,x11
sbcs \n,\n,x12
sbc \p,\p,x13
stp \a,\b,[x27],#16
stp \c,\d,[x27],#16
stp \e,\f,[x27],#16
.endm
.p2align 4
.globl w32_crt14_p51_priv52_u384_ls64_asm
w32_crt14_p51_priv52_u384_ls64_asm:
B 1,.Ly4
Ah sp,#128
A6 19,20,0
Qh
A6 27,28,64
A6 29,30,80
O 1,96
hU 2
A 30,4
Am 0
Am 1
Am 2
Am 3
Am 4
Am 5
Am 6
Am 7
.macro z
ldr x16,[sp,#96]
.endm
z
cmp x16,#7
c .Lw32c14_t1
.p2align 4
.Lw32c14_w:
gO
V x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5
V x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22
V x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3
V x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20
V x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1
V x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7
z
Ah x16,#7
O 16,96
cmp x16,#7
h .Lw32c14_w
.Lw32c14_t1:
z
B 16,.Ly1
.Ly0:
gO
A 0,6
A 1,7
A 2,19
A 3,20
A 4,21
A 5,22
A 6,23
A 7,24
z
A4 16,1
O 16,96
n .Ly0
.Ly1:
hq
G 6,7,27,48
AG 29,30,80
AG 27,28,64
Sa
AG 19,20,0
add sp,sp,#128
.Ly4:
ret
.macro H48 sk
AK 0,10
J2
B 16,\sk
a 15,0
1:
ldr x6,[x10,x15,lsl #3]
Xg7
3:
H5c
2:
F 15,15,1
cmp x15,#8
b.lt 1b
\sk:
A7 10,20
.endm
.macro Xq5
AK 0,11
AF 20
hS
.endm
.p2align 4
.globl w48_b15_unfold_hi_ls64_asm
w48_b15_unfold_hi_ls64_asm:
CF_SETUP .L48cf,.L9
A 22,4
U5D
U 21,25,112
Q 12,128
BE x20
BE x21
BE x25
BE x12
S 23,22,21
Ah x23,#64
hT x23,x22
Xg5
.Lf:
AM 11,22,17,6
Xr
.Lg:
Xs 23,x25
hR .Lh
.p2align 4
.L7:
Ba
AK 0,11
AF 20
J2
.rept 15
Xq5
.endr
K 16,.L5
.L4:
BJ .L7,.Ll
.Lh:
Ba
.L8:
H48 .L48tn
AN 9
n .L8
A 11,10
.Ll:
B 19,.Le
AF 12
b .Lg
.L5:
a 24,16
.L6:
H48 .L48hn
AN 24
n .L6
b .L4
.Le:
U5N .Lf
BR 272
.L9:
ret
.macro Z a,b
C 8,9,30,\b
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.macro gr
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
.endm
.macro gu
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp,#0]
add sp,sp,#96
.endm
.macro gw
AK 8,17
j 0,0,8
u 1,1,9
u 2,2,10
u 3,3,11
u 4,4,12
u 5,5,13
u 6,6,14
u 7,7,15
.endm
.macro y
i6
adc x20,x20,x9
.endm
.macro W
i6
u 20,20,9
C 8,9,17,80
u 21,21,8
adc x22,x22,x9
.endm
.macro P
gw
F 17,17,64
AK 8,17
u 19,19,8
u 20,20,9
u 21,21,10
u 22,22,11
u 23,23,12
adc x24,x24,x13
.endm
.macro La
AK 8,17
A 0,8
A 1,9
A 2,10
A 3,11
A 4,12
A 5,13
A 6,14
A 7,15
C 19,20,17,64
.endm
.macro Lb
La
ldp x21,x22,[x17,#80]
.endm
.macro Lc
Lb
ldp x23,x24,[x17,#96]
.endm
.macro hF
Xk8
G 6,7,27,48
G 19,20,27,64
.endm
.macro hG
hF
stp x21,x22,[x27,#80]
.endm
.macro gZ
hG
G 23,24,27,96
.endm
.macro Ai o,m
I 16,28,\o
C 17,12,29,\m
hu
AU 25,16,53,9
hv
.endm
.macro E o,m,s
I 16,28,\o
C 17,12,29,\m
hu
AU 12,16,53,9
orr x25,x25,x12,lsl #\s
hv
.endm
.macro Ab m
I 17,29,\m
AM 17,17,25,7
.endm
.macro B6 m
lsr x26,x26,#59
I 17,29,\m
AM 17,17,26,7
.endm
.macro Xch g
.p2align 4
.globl w32_crt\g\()_p612_priv53_ls64_asm
w32_crt\g\()_p612_priv53_ls64_asm:
cbz x1,.Lc\g\()r
gr
A 30,1
hU 2
.p2align 4
.Lc\g\()l:
a 26,64
.endm
.macro Xct g,a,b
F 27,27,\a
F 28,28,\b
A4 30,1
b.ne .Lc\g\()l
gu
.Lc\g\()r:
ret
.endm
.macro BZ8_0 t,x
add \t,\t,\x,lsl #6
ld64b x8,[\t]
hM
l 2,26,10
l 3,26,11
l 4,26,12
l 5,26,13
l 6,26,14
.endm
.macro Ar t,x
add \t,\t,\x,lsl #6
ld64b x8,[\t]
i7
l 3,3,11
l 4,4,12
l 5,5,13
l 6,6,14
.endm
.macro BO
Z 0,0
Z 1,16
Z 2,32
Z 3,48
Z 4,64
Z 5,80
Z 6,96
.endm
.macro E2
hq
Ac 6,27,48
.endm
.macro Xph g,w
.p2align 4
.globl w32_pack_g\g\()_bw\w\()_p612_priv49_ls64_asm
w32_pack_g\g\()_bw\w\()_p612_priv49_ls64_asm:
cbz x2,.Lp\g\()_\w\()r
gr
A 7,2
hU 1
A 30,4
.p2align 4
.Lp\g\()_\w\()l:
.endm
.macro Xpt g,w,b
F 27,27,\b
A4 7,1
b.ne .Lp\g\()_\w\()l
gu
.Lp\g\()_\w\()r:
ret
.endm
.macro gz o,x
I 16,29,\o
add x16,x16,\x,lsl #6
AK 8,16
hM
l 2,26,10
.endm
.macro BL o,x
I 16,29,\o
add x16,x16,\x,lsl #6
AK 8,16
i7
.endm
.macro U5O o,x
gz \o,\x
l 3,26,11
.endm
.macro BN o,x
BL \o,\x
l 3,3,11
.endm
.macro U5P o,x
U5O \o,\x
l 4,26,12
.endm
.macro B7 o,x
BN \o,\x
l 4,4,12
.endm
.macro U5Q o,x
U5P \o,\x
l 5,26,13
.endm
.macro As o,x
B7 \o,\x
l 5,5,13
.endm
.macro B8 o,x
As \o,\x
l 6,6,14
.endm
.macro hN
BH 0
BZ8_0 x16,x19
Ar x17,x20
BH 16
Ar x16,x21
Ar x17,x22
.endm
.macro gx
hN
I 16,29,32
Ar x16,x23
BO
E2
.endm
.macro i9
hN
BH 32
Ar x16,x23
Ar x17,x24
.endm
.macro gy
i9
BO
I 16,29,48
Ar x16,x25
BO
E2
.endm
.macro Xg4
Z 0,112
Z 1,128
Z 2,144
.endm
.macro hZ
Xg4
Z 3,160
.endm
.macro ha
hZ
Z 4,176
.endm
.macro hH
ha
Z 5,192
.endm
.macro hd
hH
Z 6,208
.endm
.macro gP m
Ai 0,0
La
E 8,16,9
y
E 16,32,18
y
E 24,48,27
y
E 32,64,36
y
Ab \m
y
.endm
.macro gQ m
Ai 0,0
Lb
E 8,16,9
W
E 16,32,18
W
E 24,48,27
W
E 32,64,36
W
Ab \m
W
.endm
.macro gR m
Ai 0,0
Lc
E 8,16,9
P
E 16,32,18
P
E 24,48,27
P
E 32,64,36
P
Ab \m
P
.endm
.macro gS m
Ai 40,80
W
E 48,96,9
W
E 56,112,18
W
E 64,128,27
W
E 72,144,36
W
Ab \m
W
.endm
.macro gT m
Ai 40,80
P
E 48,96,9
P
E 56,112,18
P
E 64,128,27
P
E 72,144,36
P
Ab \m
P
.endm
.macro gW
Ai 80,160
P
E 88,176,9
P
E 96,192,18
P
.endm
.macro B5 a,b
add x\a,x\a,#\b
.endm
.macro Be
ubfx x26,x0,#0,#60
extr x19,x1,x0,#60
.endm
.macro Bg a,b,c
ubfx x\a,x\a,#\b,#\c
.endm
.macro gU a,b,c,d
extr x\a,x\b,x\c,#\d
.endm
.macro B1
ldp x0,x1,[x28,#0]
ldp x2,x3,[x28,#16]
.endm
.macro hB
Bg 19,0,49
Ak 20,2,1,45,0,49
Ak 21,3,2,30,0,49
AU 22,3,15,49
.endm
.macro hC
ldp x8,x9,[x16]
add x0,x0,x8
add x1,x1,x9
.endm
.macro gV
Xp0 46,42,24
.endm
.macro Dy
G 0,1,27,56
G 2,3,27,72
.endm
Xch 9
gP 144
he
Ab 152
y
B6 160
y
hF
Xct 9,80,72
Xch 10
gP 160
he
E 72,144,36
y
Ab 168
y
B6 176
y
hF
Xct 10,80,80
Xch 11
gQ 176
gS 184
Ai 80,160
W
Ab 192
W
B6 200
W
hG
Xct 11,96,88
Xch 12
gQ 192
gS 200
Ai 80,160
W
E 88,176,9
W
Ab 208
W
B6 216
W
hG
Xct 12,96,96
Xch 13
gR 208
gT 216
gW
Ab 224
P
B6 232
P
gZ
Xct 13,112,104
Xch 14
gR 224
gT 232
gW
E 104,208,27
P
Ab 240
P
B6 248
P
gZ
Xct 14,112,112
Xph 9,256
B1
B5 28,32
Be
hB
hN
BO
E2
J3 32,19
ldp x8,x9,[x16]
hM
J3 40,20
hC
J3 48,21
hC
J3 56,22
hC
Z 0,112
Z 1,128
G 0,1,27,56
Xpt 9,256,72
Xph 10,288
B1
ldr w4,[x28,#32]
B5 28,36
gV
hW 6,45,51
gx
gz 40,x19
BL 48,x20
BL 56,x21
BL 64,x22
BL 72,x23
Xg4
G 0,1,27,56
Ac 2,27,72
Xpt 10,288,80
Xph 11,304
B1
ldr w4,[x28,#32]
ldrh w16,[x28,#36]
orr x4,x4,x16,lsl #32
B5 28,38
Be
hB
AU 23,4,0,48
gx
U5O 40,x19
BN 48,x20
BN 56,x21
BN 64,x22
BN 72,x23
hZ
Dy
Xpt 11,304,88
Xph 12,336
B1
I 4,28,32
ldrh w5,[x28,#40]
B5 28,42
gV
hW 6,46,52
Ak 24,5,4,34,0,46
i9
BO
E2
U5P 48,x19
B7 56,x20
B7 64,x21
B7 72,x22
B7 80,x23
B7 88,x24
ha
Dy
Ac 4,27,88
Xpt 12,336,96
Xph 13,384
B1
C 4,5,28,32
B5 28,48
Xp0 47,43,26
hW 8,46,54
Ak 24,5,4,36,0,46
AU 25,5,18,46
gy
U5Q 56,x19
As 64,x20
As 72,x21
As 80,x22
As 88,x23
As 96,x24
hH
As 104,x25
hH
Dy
G 4,5,27,88
Xpt 13,384,104
Xph 14,400
B1
C 4,5,28,32
ldrh w6,[x28,#48]
B5 28,50
Be
hB
AU 23,4,0,48
gU 24,5,4,48
Bg 24,0,48
Ak 25,6,5,32,0,48
gy
U5Q 56,x19
l 6,26,14
B8 64,x20
B8 72,x21
B8 80,x22
B8 88,x23
B8 96,x24
hd
B8 104,x25
hd
Dy
G 4,5,27,88
Ac 6,27,104
Xpt 14,400,112
.macro BB b,d
Av 0,\b
M 1,\b,24
M 2,\b,25
M 3,\b,26
M 4,\b,27
M 5,\b,28
M 6,\b,29
M 7,\b,30
gN
J \d,0,4
.endm
.macro gq b,d
Av 0,\b
M 1,\b,24
M 2,\b,25
M 3,\b,26
J 0,0,1
J 2,2,3
J \d,0,2
.endm
.macro U5H g
B \g,9f
and x1,x\g,#65535
gB 2,\g,16
U 3,4,160
ldr w5,[sp,#176]
J6 2,3,2
8:
gC 6,2,8
A7 6,4
ldrb w7,[x6]
add w7,w7,w5
strb w7,[x6]
AN 1
n 8b
9:
.endm
.macro W48S
A 24,20
l 25,24,20
l 26,25,20
l 27,26,20
l 28,27,20
l 29,28,20
l 30,29,20
l 14,30,20
.endm
.macro go z
Q 22,152
B 22,\z
hY x22
U 19,20,96
U 21,13,112
Q 12,128
W48S
udiv x15,x22,x19
msub x16,x15,x19,x22
O 15,184
A 17,0
A 22,4
l 23,22,21
sub x23,x23,#8
tst x20,x20
csel x23,x23,x22,pl
.endm
.macro gn
J6 11,22,17
Xr
.endm
.macro gp
Xs 23,x13
.endm
.macro U5C lb,tg
BA 16,\lb
O 16,216
b \tg
\lb:
.endm
.macro U5Z r0,c0
B 3,\r0
J0 272
O 5,160
O 7,176
r 0,4,224
O 6,240
BA 16,\c0
J5
\c0:
.endm
.p2align 4
_w52_cf:
r 1,2,136
O 3,152
gB 9,3,5
cmp x9,#32
a 10,32
csel x9,x10,x9,hi
a 10,1
cmp x9,#1
csel x9,x10,x9,lo
A 10,2
A 11,1
a 12,0
a 13,1
a 19,1
A 20,1
A 14,1
AL 6,2,1
cmp x6,x14
h .LV
A 14,6
neg x20,x6
.LV:
a 15,1
.LW:
B 11,.L1
udiv x6,x10,x11
msub x7,x6,x11,x10
madd x8,x6,x13,x12
cmp x8,x9
b.hi .LY
B 7,.L1
cmp x7,x14
h .LX
A 19,8
ho
.LX:
Ba
A 11,7
A 12,13
A 13,8
eor x15,x15,#1
b .LW
.LY:
AL 6,9,12
udiv x6,x6,x13
B 6,.L1
msub x7,x6,x11,x10
B 7,.L1
cmp x7,x14
h .L1
madd x19,x6,x13,x12
ho
.L1:
BE x20
lsl x21,x2,#3
BE x14
neg x15,x21
hT x15,x21
r 19,20,96
r 21,14,112
O 15,128
br x16
.p2align 4
_w52_u1:
O 5,168
go .LO
.LJ:
gn
.LL:
gp
gB 8,9,5
B 8,.L3
and x9,x9,#31
.p2align 4
.Lt:
BB 11,15
hP
A7 10,14
J4
A7 10,14
J4
K 15,.Ly
l 11,10,14
BJ .Lt,.LN
.L3:
Af #4,.Ls
Ah x9,#16
BB 11,15
hP
K 15,.L0Z
l 11,10,14
B 9,.LN
.Ls:
Af #3,.Lr
Ah x9,#8
BB 11,15
K 15,.Lz
AF 14
B 9,.LN
.Lr:
Af #2,.Lo
i8
K 15,.Lx
AF 27
.Lo:
B 9,.LN
Af #1,.Lm1
Ax
M 1,11,24
J 15,0,1
K 15,.Lw2
AF 25
Af #0,.LN
.Lm1:
Ax
K 0,.Lw1
AF 24
.LN:
B 19,.LK
AF 12
b .LL
.Ly:
a 16,32
1:
J1
BJ .Lt,.LN
b .L3
.L0Z:
a 16,16
1:
J1
b .Ls
.Lz:
a 16,8
1:
J1
b .Lr
.Lx:
a 16,4
1:
J1
b .Lo
.Lw2:
BW
Ax
BW
Af #0,.LN
b .Lm1
.Lw1:
BW
b .LN
.LK:
U5N .LJ
.LO:
Q 16,216
br x16
.p2align 4
_w52_u2:
O 6,168
go .LU
AL 5,5,4
O 5,256
.LP:
gn
Q 5,256
l 17,11,5
.LR:
gp
hR .Lv8
.p2align 4
.Lw:
U5M
hP
l 10,17,14
J4
K 15,.LB
AF 14
AF 14
l 17,10,14
BJ .Lw,.LT
.Lv8:
Af #3,.Lv
Ah x9,#8
U5M
K 15,.LB8
BV 14
B 9,.LT
.Lv:
Af #2,.Lu
i8
gq 17,0
J 15,15,0
K 15,.LA
BV 27
.Lu:
B 9,.LT
Af #1,.Lu1
Ax
M 1,11,24
Av 2,17
M 3,17,24
J 0,0,1
J 2,2,3
J 15,0,2
K 15,.L0Y
BV 25
Af #0,.LT
.Lu1:
Ax
Av 1,17
J 15,0,1
K 15,.LZ
BV 24
.LT:
B 19,.LQ
BV 12
b .LR
.LB:
a 16,16
1:
hO
BJ .Lw,.LT
b .Lv8
.LB8:
a 16,8
1:
hO
b .Lv
.LA:
a 16,4
1:
hO
b .Lu
.L0Y:
E3
E3
Af #0,.LT
b .Lu1
.LZ:
E3
b .LT
.LQ:
U5N .LP
.LU:
Q 16,216
br x16
AY w52_b15_unfold_z12_1span_dir_asm
B 3,.LH
hr
BA 16,.LD
J5
.LD:
Aw 0,4
hX .L5z1b
BR 272
.LH:
ret
AY w52_b15_unfold_z12_2span_dir_asm
B 3,.LI
hr
BA 16,.LE
J5
.LE:
Aw 0,10
C 4,5,10,0
a 6,0
U5C .L5z2b,_w52_u2
BR 272
.LI:
ret
AY w52_b15_unfold_z3_all1_dir_asm
U5Z .LG,.L5za0
Aw 10,4
I 0,10,0
hX .L5za1
Aw 10,4
hL
BS 11,0,.L5za2
Aw 10,4
hJ
BS 11,8,.L5za3
hI
.LG:
ret
AY w52_b15_unfold_z3_r0_2s_dir_asm
U5Z .LC,.L5z00
BI
I 0,10,0
C 4,5,11,0
a 6,0
U5C .L5z01,_w52_u2
BI
hL
I 4,11,16
BS 12,0,.L5z02
BI
hJ
I 4,11,24
BS 12,8,.L5z03
hI
.LC:
ret
AY w52_b15_unfold_z3_r2_2s_dir_asm
U5Z .LF,.L5z30
BI
I 0,10,0
I 4,11,0
hX .L5z31
BI
hL
I 4,11,8
BS 12,0,.L5z32
BI
hJ
C 4,5,11,16
Q 12,240
I 6,12,8
U5C .L5z33,_w52_u2
hI
.LF:
ret
