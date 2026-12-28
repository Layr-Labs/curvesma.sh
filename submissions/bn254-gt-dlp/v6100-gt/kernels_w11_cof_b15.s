.arch armv8.7-a+ls64
.text
.macro Na a,b,c,d
sub x\a,x\b,x\c,lsl #\d
.endm
.macro U8 a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro BO a,b,c
stp x\a,x\b,[x\c]
.endm
.macro BQ a,b,c
umulh x\a,x\b,x\c
.endm
.macro K2 a,b,c
ldr x\a,[x\b],#\c
.endm
.macro Kl a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro B1 a,b
cmp x\a,#\b
.endm
.macro Z3 a,b,c
str xzr,[x\a,x\b,lsl #\c]
.endm
.macro gO
t
e 0,20,8,0
e 1,20,9,1
e 2,20,10,2
e 3,20,11,3
.endm
.macro hV
j5
c 8,28,12,8
I 11,12,17,80
c 8,29,11,8
c 8,30,12,8
T 13,27,8
AM 13,23,16
.endm
.macro hW
t
M 27,0,8
c 27,1,9,27
c 27,2,10,27
c 27,3,11,27
c 27,4,12,27
c 27,5,13,27
.endm
.macro iC
AF 27,25,136
B1 27,0
mov x5,#16
mov x6,#1
csel x5,x5,x6,gt
AF 5,25,168
.endm
.macro gQ
q 22,23,16
q 24,25,32
.endm
.macro ii
Kk 13,16,48,64,80
Kk 15,1,144,160,176
.endm
.macro ij
Kk 13,16,0,16,32
Kk 15,1,96,112,128
.endm
.macro Z4
Nh 5
a 5,5,24
.endm
.macro iR
M 9,4,6
h 10,4,6
m 7,7,9
l 8,8,10
.endm
.macro gP
T6 8,6,7
A4 8,8,24
.endm
.macro iS
a 5,5,40
Kh 0,9,2048,12
A4 0,0,24
.endm
.macro iU
M 7,4,6
h 8,4,6
m 0,0,7
l 1,1,8
.endm
.macro iV
O 0,4,1
O 1,5,1
O 2,6,1
O 3,7,1
.endm
.macro iW
U8 12,13,13,1
Na 0,0,12,3
br x0
.endm
.macro iX
P 4,5,10,11
G 4,19
P 2,3,12,13
.endm
.macro iY
subs x17,x17,#1
F .L3g
b .L2H
.endm
.macro iZ
H 16,19,24,7
H 17,19,26,7
.endm
.macro ia
I 0,1,25,64
I 2,3,17,64
.endm
.macro ib
P 0,4,20,21
P 1,5,20,21
.endm
.macro ic
Kq 9,9,0x500
AM 8,9,16
.endm
.macro ie
Ki 11,3,13,128
f 0,0,1
.endm
.macro ih
n 0,16
t
Z 8,16
Z 0,17
.endm
.macro BS a,b
Kq \a,\a,\b
.endm
.macro BU a,b,c
gT \a,\b,\c,16
.endm
.macro Km a,b
Kt \a,\b,2048
.endm
.macro YI a
BU 21,22,28
iz \a
.endm
.macro gR
bl .Lw48_div128_rnd
.endm
.macro Nb a,b
Ao \a,\b,20,21
.endm
.macro ik a,b
adr x10,\a
U8 11,\b,\b,1
Na 10,10,11,2
br x10
.endm
.macro Z6 a,b
Kt \a,21,1
BS \a,\b
.endm
.macro gS
and x5,x3,#3
.endm
.macro Z a,b
st64b x\a,[x\b]
.endm
.macro Kh a,b,c,d
add x\a,x\b,#\c,lsl #\d
.endm
.macro A a,b
cbz x\a,\b
.endm
.macro B a
b.lt \a
.endm
.macro E a
b.ne \a
.endm
.macro AF a,b,c
str x\a,[x\b,#\c]
.endm
.macro Ak a,b
ldr x\a,[sp,#\b]
.endm
.macro F a
b.ge \a
.endm
.macro Q a,b
cbnz x\a,\b
.endm
.macro AM a,b,c
str x\a,[x\b,x\c]
.endm
.macro Nd a,b
csel x\a,x\b,xzr,gt
.endm
.macro Kg a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro BA a,b,c
asr x\a,x\b,x\c
.endm
.macro Ap a,b,c
lsl x\a,x\b,x\c
.endm
.macro Ki a,b,c,d
stp x\a,x\b,[x\c],#\d
.endm
.macro Am a,b,c
ldp x\a,x\b,[x\c]
.endm
.macro K1 a,b
str x\a,[sp,#\b]
.endm
.macro AG a,b,c
eor x\a,x\b,x\c
.endm
.macro As a,b,c
lsr x\a,x\b,x\c
.endm
.macro Ar a,b
clz x\a,x\b
.endm
.macro y a
b.le \a
.endm
.macro K3 a,b,c
sdiv x\a,x\b,x\c
.endm
.macro N8 a,b,c
ldp x\a,x\b,[sp],#\c
.endm
.macro gA
YD
P 6,7,8,9
P 4,5,10,11
P 2,3,12,13
P 0,1,14,15
.endm
.macro hX
ih
G 16,16,64
G 17,17,64
ih
.endm
.macro j5
hW
M 8,6,14
c 8,7,15,8
I 11,12,17,64
c 8,20,11,8
.endm
.macro hY
gO
e 4,20,12,4
e 5,20,13,5
e 6,20,14,6
e 7,20,15,7
.endm
.macro gB
Kh 6,5,2048,12
U 6,6,24
.endm
.macro hZ
M 8,5,5
U 8,8,24
M 8,8,6
add x8,x7,x8,asr #24
.endm
.macro i0
i 5,9,23,96
AF 10,23,112
R 17,25,128
n 0,25
n 8,17
Z 8,25
Z 0,17
L 26,8
.endm
.macro i1
t
M 15,0,8
c 15,1,9,15
c 15,2,10,15
c 15,3,11,15
c 15,4,12,15
c 15,5,13,15
.endm
.macro gG
Am 0,1,14
h 2,5,1
g 2,0,2
.endm
.macro i2
M 9,3,5
h 10,3,5
m 7,7,9
l 8,8,10
iR
.endm
.macro i5
n 8,30
e 0,26,8,0
e 1,26,9,1
e 2,26,10,2
e 3,26,11,3
e 4,26,12,4
.endm
.macro i6
M 7,3,5
h 8,3,5
m 0,0,7
l 1,1,8
iU
.endm
.macro gH
P 0,4,20,21
G 0,19
P 1,5,20,21
.endm
.macro gY
T 3,1,3
Ki 3,2,14,128
.endm
.macro i7
C 0,1
a 0,0,26
O 6,0
j 6,0,6,gt
neg x0,x0
O 6,0
j 6,0,6,lt
.endm
.macro i8
n 0,17
G 17,17,128
t
T 8,0,8
T 9,1,9
T 10,2,10
T 11,3,11
.endm
.macro i9
Z3 17,26,3
I 5,9,23,96
ldr x10,[x23,#112]
.endm
.macro gI
G 16,16,96
G 25,25,1
L 25,12
.endm
.macro Z1
G 10,10,128
Z 0,10
.endm
.macro YZ
H 29,19,25,7
n 0,29
.endm
.macro ha
i 5,6,23,96
i 7,8,23,112
iZ
hX
.endm
.macro hd
hO
C 0,0
C 1,0
C 2,0
C 3,0
C 4,0
C 5,0
C 6,0
C 7,0
.endm
.macro Z0
Z 0,10
G 10,10,64
.endm
.macro he
ia
i 2,3,25,64
i 0,1,17,64
.endm
.macro V4
C 24,0
C 25,0
.endm
.macro gC
D 0,27
o 26,27,48
z
ret
.endm
.macro gD
O 13,24
j 24,13,24,gt
.endm
.macro gE
Z 0,16
G 16,16,64
.endm
.macro hg
D 2,26
D 3,27
gR
.endm
.macro hj
M 7,5,5
U 7,7,24
M 7,7,6
.endm
.macro hl
Kh 0,21,1,12
G 0,0,1024
r 1,0,160
.endm
.macro gF
G 26,26,1
L 26,12
.endm
.macro hn
H 29,19,27,7
H 30,19,17,7
n 0,29
.endm
.macro gX
As 0,0,5
Ap 4,1,6
.endm
.macro ho
I 5,6,23,96
I 7,8,23,112
L 8,0
.endm
.macro hq
g 6,6,4
O 6,5
j 5,6,5,gt
b .LI
.endm
.macro hr
ib
gA
.endm
.macro hu
U 4,5,24
d 4,29,15
N 9,25,15
.endm
.macro hv
Ar 4,1
C 5,66
g 5,5,4
L 5,64
.endm
.macro j8
Kh 22,21,1,12
BS 22,0x600
.endm
.macro hy
Kh 23,21,1,12
BS 23,0x400
.endm
.macro hz
udiv x0,x0,x2
Ap 0,0,5
b .LH
.endm
.macro iB
hU
p 0,0,10
sbc x1,x1,x11
s
.endm
.macro iD
A4 4,0,24
a 5,1,40
k 4,4,5
.endm
.macro gJ
C 6,64
g 6,6,5
.endm
.macro gK
G 7,7,1
L 7,12
.endm
.macro gL
L 0,27
u 27,64
.endm
.macro gW
im
f 6,6,1
.endm
.macro iH
C 3,0
gR
.endm
.macro iI
Am 1,2,13
h 3,5,2
g 3,1,3
.endm
.macro iJ
G 14,25,128
H 14,14,26,3
.endm
.macro gM
G 5,5,1
L 5,6
.endm
.macro iM
BU 0,1,8
BU 2,3,9
.endm
.macro iN
H 16,22,15,7
I 2,3,14,0
.endm
.macro iO
hR
d 8,23,26
d 10,23,24
.endm
.macro iQ
a 0,5,24
U 1,5,40
C 6,0
.endm
.macro gN
N 5,25,26
gB
.endm
.macro iE
N 6,23,26
N 7,23,24
hZ
.endm
.macro iG
gG
M 3,9,2
add x3,x1,x3,asr #24
Ki 3,2,14,128
.endm
.macro A7 a,b
A6 \a
A6 \b
.endm
.macro Kt a,b,c
Kh \a,\b,\c,12
.endm
.macro Nh a
BA \a,\a,27
.endm
.macro Ku a,b
and \a,\a,\b
.endm
.macro Aq a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro J a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro S a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro V a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro Zc a,b,c
smulh x\a,x\b,x\c
.endm
.macro C a,b,c
mul x\a,x\b,x\c
.endm
.macro d a,b,p
ldp x\a,x\b,[x\p],#16
.endm
.macro Kq a,b,i
add x\a,x\b,#\i
.endm
.macro R a,b,i
sub x\a,x\b,#\i
.endm
.macro gr a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro e a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro f a,b,i
adds x\a,x\b,#\i
.endm
.macro k a,p,i
add x\a,x\p,x\i,lsl #3
.endm
.macro JD a,p
ldr x\a,[x\p],#8
.endm
.macro Yb a,b
mov x\a,x\b
.endm
.macro Yc a,b,c
subs x\a,x\b,x\c
.endm
.macro Yd a,b,p,o
J \a,\b,\p,\o
.endm
.macro Ye a,b,o
S \a,\b,\o
.endm
.macro Yf a,b,o
V \a,\b,\o
.endm
.macro T a,b,i
subs x\a,x\b,#\i
.endm
.macro a a,o
ldr x\a,[sp,#\o]
.endm
.macro O a,e,f
sub x\a,x\a,x\e
add x\e,x\a,x\e,lsl #\f
.endm
.macro j a,e,f,g,i,k
ldr x\a,[x\e,x\f,lsl #\g]
ldr x\i,[x\k,x\f,lsl #\g]
.endm
.macro t a,e,f
S \a,\e,\f
.endm
.macro z a,e
mov x\a,x\e
.endm
.macro s a,e,f
V \a,\e,\f
.endm
.macro Jh a,e
adcs x\a,x\a,x\e
.endm
.macro J5 a,e,f,g
J \a,\e,\f,\g
.endm
.macro u a,e
add x\a,x\a,#\e
.endm
.macro JC a,e
subs x\a,x\a,#\e
.endm
.macro q a,e,f,g,i
J \a,\e,\a,\f
J \g,\i,\g,\f
.endm
.macro G a,e
add x\a,x\a,x\e
.endm
.macro L a,e
ld64b x\a,[x\e]
.endm
.macro v a,e
st64b x\a,[x\e]
.endm
.macro o a,e,f,g
add x\a,x\e,x\f,lsl #\g
.endm
.macro I a,e,f
add x\a,x\e,x\f
.endm
.macro H a,e
cmp x\a,x\e
.endm
.macro Zh
Ki 6,7,8,16
.endm
.macro gu
sbcs x6,x6,x13
sbcs x7,x7,x14
Zh
.endm
.macro m a,e
cbz x\a,\e
.endm
.macro Qc a
sub x\a,x\a,#1
.endm
.macro l a,e,f
ldr x\a,[x\e],#\f
.endm
.macro r a,e
mov x\a,#\e
.endm
.macro N a,e
JC \a,1
b.ne \e
.endm
.macro w a,e,f
ldp x\a,x\e,[x\f]
.endm
.macro x a,e,f
sub x\a,x\e,x\f
.endm
.macro hN
str x6,[x0,x4,lsl #3]
u 4,1
.endm
.macro gZ
H 4,3
b.hs .L0
gr 6,0,4
adds x6,x6,#1
hN
.endm
.macro gT a,e,f,g
ldp x\a,x\e,[x\f],#\g
.endm
.macro h a,e
cmp x\a,#\e
.endm
.macro gw
gr 6,0,4
JC 6,1
hN
.endm
.macro gn
w 6,7,8
BU 13,14,12
Jh 6,13
Jh 7,14
Zh
.endm
.macro c a
b.hs \a
.endm
.macro i a
b.lo \a
.endm
.macro U a,e
cbnz x\a,\e
.endm
.macro D a,e,f,g
z \a,\e
z \f,\g
.endm
.macro g a
b.ne \a
.endm
.macro Zj
str x6,[x8],#8
.endm
.macro go
sbcs x6,x6,x13
Zj
Qc 5
.endm
.macro M
ret
.endm
.macro A4 a,e,f
lsr x\a,x\e,#\f
.endm
.macro gx
BU 6,7,9
Zh
.endm
.macro gp
BU 6,7,9
BU 13,14,10
gu
.endm
.macro Az a,e
ldr x\a,[x\e]
.endm
.macro gy
w 6,7,8
BU 13,14,9
gu
.endm
.macro YK
D 8,0,5,3
.endm
.macro Zk m
\m 0
\m 1
\m 2
\m 3
\m 4
\m 5
\m 6
\m 7
.endm
.macro gz m,a,b
\m 0,\a,\b
\m 1,\a,\b
\m 2,\a,\b
\m 3,\a,\b
\m 4,\a,\b
\m 5,\a,\b
\m 6,\a,\b
\m 7,\a,\b
.endm
.macro T7k2 m,a,b
\m 8,\a,\b
\m 9,\a,\b
\m 10,\a,\b
\m 11,\a,\b
\m 12,\a,\b
\m 13,\a,\b
\m 14,\a,\b
\m 15,\a,\b
.endm
.macro Kv m
\m 0,8
\m 1,9
\m 2,10
\m 3,11
\m 4,12
\m 5,13
\m 6,14
\m 7,15
.endm
.macro P a,b,c,d
Zc 16,\b,\d
Aq 17,\b,\c,\a
madd x\b,x16,x19,x17
sub x\a,x\b,x\a,lsl #1
.endm
.macro Ao a,b,c,d
Zc 16,\b,\d
madd x17,x\b,x\c,x\a
Aq \b,16,19,17
sub x\a,x\b,x\a,lsl #1
.endm
.macro A6 r
Zc 16,\r,26
Aq \r,16,19,\r
.endm
.macro K7 r
add x\r,x\r,x19,lsl #2
.endm
.macro YM
Zk K7
.endm
.macro Qa n
stp x29,x30,[sp,#-\n]!
V 19,20,16
V 21,22,32
V 23,24,48
V 25,26,64
V 27,28,80
.endm
.macro V3 n
S 27,28,80
S 25,26,64
S 23,24,48
S 21,22,32
S 19,20,16
ldp x29,x30,[sp],#\n
.endm
.macro YD
P 2,6,20,21
P 3,7,20,21
Ao 4,6,22,23
Ao 5,7,22,23
Ao 0,2,24,25
Ao 1,3,24,25
.endm
.macro Kc
L 0,27
u 27,64
A6 0
P 0,4,20,21
G 0,19
P 1,5,20,21
YD
P 6,7,8,9
P 4,5,10,11
P 2,3,12,13
P 0,1,14,15
.endm
.macro Kd
Kc
YM
.endm
.macro Ke
L 0,27
u 27,64
A6 0
A6 1
P 0,4,20,21
G 0,19
P 1,5,20,21
YD
P 6,7,8,9
G 6,19
P 4,5,10,11
G 4,19
P 2,3,12,13
G 2,19
P 0,1,14,15
G 0,19
.endm
.macro Kf
Ke
YM
.endm
.macro hB a,b,c,d,e,f,g,h
Kl 15,7,29,\a
Kl 14,6,29,\b
Kl 13,5,29,\c
Kl 12,4,29,\d
Kl 11,3,29,\e
Kl 10,2,29,\f
Kl 9,1,29,\g
Kl 8,0,29,\h
.endm
.macro YN m,a,b,c,d,e,f,g,h
\m
v 0,30
\m
L 8,30
hB \a,\b,\c,\d,\e,\f,\g,\h
.endm
.macro Kx m
YN \m,0,64,128,192,256,320,384,448
L 8,28
YN \m,16,80,144,208,272,336,400,464
L 8,28
YN \m,32,96,160,224,288,352,416,480
L 8,28
YN \m,48,112,176,240,304,368,432,496
u 29,512
.endm
.macro Kj nm,m,p
.p2align 4
.globl \nm
\nm:
m 2,.L\p\()d
Qa 224
add x30,sp,#159
and x30,x30,#-64
D 29,0,27,1
D 19,3,26,4
z 28,5
J 20,21,28,64
J 22,23,28,80
J 24,25,28,96
L 8,28
T 16,2,2
i .L\p\()t
.p2align 4
.L\p\()l:
str x16,[x30,#64]
Kx \m
L 8,28
Kx \m
ldr x16,[x30,#64]
JC 16,2
i .L\p\()0
L 8,28
b .L\p\()l
.L\p\()0:
f 16,16,2
b.eq .L\p\()e
L 8,28
b .L\p\()1
.L\p\()t:
f 16,16,2
b.eq .L\p\()e
.L\p\()1:
Kx \m
.L\p\()e:
V3 224
.L\p\()d:
M
.endm
Kj w52_ntt_r8_di_ls64_asm,Kc,52r8
Kj w52_ntt_r8_di_out_ls64_asm,Kd,52ro
Kj w52_ntt_r8_hi_ls64_asm,Ke,52h8
Kj w52_ntt_r8_hi_out_ls64_asm,Kf,52ho
.macro T0
gL
hr
.endm
.macro T1
gL
A6 0
hr
.endm
.macro T2
A6 0
gH
gA
.endm
.macro T3
A7 0,1
gH
YD
P 6,7,8,9
G 6,19
iX
G 2,19
P 0,1,14,15
G 0,19
.endm
.macro T4
T2
YM
.endm
.macro T5
T3
YM
.endm
.macro N5 m
L 0,27
u 27,512
\m
v 0,29
u 29,512
.endm
.macro T7s2 m
L 0,27
\m
v 0,29
.endm
.macro T7hu p,o0,o1,o2
m 2,.L\p\()d
sub sp,sp,#4096
sub sp,sp,#384
V 29,30,0
V 19,20,16
V 21,22,32
V 23,24,48
V 25,26,64
V 27,28,80
V 0,2,96
V 5,6,112
add x30,sp,#255
Ku x30,#-64
D 27,1,19,3
z 26,4
.p2align 4
.L\p\()b:
Ak 28,112
J 20,21,28,\o0
J 22,23,28,\o1
J 24,25,28,\o2
Kq 29,30,64
.endm
.macro Za
K1 27,136
K1 30,144
Kq 27,30,64
S 29,28,96
Ak 28,120
.endm
.macro gU m2
N5 \m2
N5 \m2
N5 \m2
N5 \m2
N5 \m2
N5 \m2
N5 \m2
T7s2 \m2
R 27,27,3520
R 29,29,3520
.endm
.macro K6 m2
L 8,28
J 20,21,28,64
J 22,23,28,80
J 24,25,28,96
u 28,128
gU \m2
.endm
.macro Z7 m2
K6 \m2
K6 \m2
K6 \m2
K6 \m2
.endm
.macro T7ep p
Ak 30,144
u 29,3584
K1 29,96
Ak 27,136
Ak 16,104
JC 16,1
K1 16,104
g .L\p\()b
S 27,28,80
S 25,26,64
S 23,24,48
S 21,22,32
S 19,20,16
S 29,30,0
add sp,sp,#384
add sp,sp,#4096
.L\p\()d:
M
.endm
.macro T7h p,o0,o1,o2
T7hu \p,\o0,\o1,\o2
mov x16,#4
.p2align 4
.L\p\()1:
K1 16,128
.endm
.macro T7t p,m2
Ak 16,128
JC 16,1
g .L\p\()1
Za
mov x30,#8
.p2align 4
.L\p\()3:
K6 \m2
JC 30,1
g .L\p\()3
T7ep \p
.endm
.macro T7 nm,m1,m2,p
.p2align 4
.globl \nm
\nm:
T7h \p,64,80,96
L 8,28
Kx \m1
L 8,28
Kx \m1
T7t \p,\m2
.endm
.macro YS m1
L 8,28
Kx \m1
L 8,28
Kx \m1
.endm
.macro T7u nm,m1,m2,p
.p2align 4
.globl \nm
\nm:
T7hu \p,64,80,96
YS \m1
YS \m1
YS \m1
YS \m1
Za
Z7 \m2
Z7 \m2
T7ep \p
.endm
T7u w52_ntt_r64_lo_ls64_asm,T0,T2,526l
T7u w52_ntt_r64_lo_out_ls64_asm,T0,T4,526o
T7u w52_ntt_r64_di_ls64_asm,T1,T2,526d
T7u w52_ntt_r64_di_out_ls64_asm,T1,T4,526e
T7u w52_ntt_r64_hi_ls64_asm,Ke,T3,526h
T7u w52_ntt_r64_hi_out_ls64_asm,Ke,T5,526i
.macro hC
L 0,27
iV
.endm
.macro YP
O 4,6,1
O 5,7,1
Nb 0,2
Nb 1,3
.endm
.macro hH
O 6,7,1
Nb 4,5
Ao 2,3,22,23
Ao 0,1,24,25
v 0,27
u 27,64
.endm
.macro Kn
hC
YP
A6 6
A6 7
hH
.endm
.macro Ko
hC
A6 4
A6 5
A6 6
A6 7
YP
A6 0
A6 2
A6 6
A6 7
hH
.endm
.macro Kp nm,m,p
.p2align 4
.globl \nm
\nm:
m 1,.L\p\()d
Qa 96
D 27,0,29,1
z 19,2
J 20,21,3,0
J 22,23,3,16
J 24,25,3,32
ldr x26,[x3,#48]
JC 29,8
i .L\p\()t
.p2align 4
.L\p\()8:
\m
\m
\m
\m
\m
\m
\m
\m
JC 29,8
c .L\p\()8
.L\p\()t:
f 29,29,8
b.eq .L\p\()e
.L\p\()1:
\m
JC 29,1
g .L\p\()1
.L\p\()e:
V3 96
.L\p\()d:
M
.endm
Kp w52_ntt_leaf8_di_ls64_asm,Kn,52ld
Kp w52_ntt_leaf8_hi_ls64_asm,Ko,52lh
.macro hF
L 8,27
u 27,64
O 8,12,1
O 9,13,1
O 10,14,1
O 11,15,1
.endm
.macro hG
O 12,14,1
O 13,15,1
Nb 8,10
Nb 9,11
.endm
.macro hJ
O 14,15,1
Ao 12,13,20,21
Ao 10,11,22,23
Ao 8,9,24,25
.endm
.macro hD
gL
iV
.endm
.macro hI
O 6,7,1
Ao 4,5,20,21
Ao 2,3,22,23
Ao 0,1,24,25
.endm
.macro L8n
hF
hG
A7 14,15
hJ
.endm
.macro L0n
hD
YP
A7 6,7
hI
.endm
.macro L8o
hF
A7 12,13
A7 14,15
hG
A7 8,10
A7 14,15
hJ
.endm
.macro L0o
hD
A7 4,5
A7 6,7
YP
A7 0,2
A7 6,7
hI
.endm
.macro YT m8,m0,a,b,c,d,e,f,g,h
\m8
\m0
hB \a,\b,\c,\d,\e,\f,\g,\h
.endm
.macro Qb m8,m0
YT \m8,\m0,0,64,128,192,256,320,384,448
YT \m8,\m0,16,80,144,208,272,336,400,464
YT \m8,\m0,32,96,160,224,288,352,416,480
YT \m8,\m0,48,112,176,240,304,368,432,496
u 29,512
.endm
.macro Tm2
A7 0,1
gH
gA
.endm
.macro T2m1
ib
YD
P 6,7,8,9
iX
P 0,1,14,15
G 0,19
.endm
.macro T8 nm,m8,m0,m2,p
.p2align 4
.globl \nm
\nm:
T7h \p,0,16,32
Qb \m8,\m0
Qb \m8,\m0
T7t \p,\m2
.endm
.macro V1 a,b
sub x\b,x\a,x\b
sub x\a,x\b,x\a,lsl #1
.endm
.macro hA a,b
add x\b,x\a,x\b
Na \a,\b,\a,1
.endm
.macro T2m0
V1 0,4
V1 1,5
V1 2,6
V1 3,7
A7 0,1
A7 2,3
A7 4,5
Nb 4,6
Nb 5,7
hA 0,2
hA 1,3
P 6,7,22,23
G 6,19
P 4,5,24,25
V1 2,3
U8 2,2,19,1
P 0,1,20,21
.endm
.macro Lpt4 a,b
Qb \a,\b
Qb \a,\b
Qb \a,\b
Qb \a,\b
.endm
.macro T8m nm,m8,m0,ma,mb,p
.p2align 4
.globl \nm
\nm:
T7hu \p,0,16,32
Lpt4 \m8,\m0
Lpt4 \m8,\m0
Za
u 28,128
gU T2m0
K6 T2m1
K6 \mb
K6 \mb
Z7 \ma
T7ep \p
.endm
T8m w58_ntt_leaf64_lo_ls64_asm,L8n,L0n,T2,T2,58l6l
T8m w58_ntt_leaf64_di_ls64_asm,L8n,L0n,T2,Tm2,58l6d
T8 w58_ntt_leaf64_hi_ls64_asm,L8o,L0o,T3,58l6h
.macro K4 a,b
umulh x\a,x\b,x\a
.endm
.macro K5 a,b
C \a,\b,\a
.endm
.macro Ks a,b
Aq \a,\a,19,\b
.endm
.macro hK
L 0,17
K4 0,20
K4 1,21
K4 2,22
K4 3,23
K4 4,24
K4 5,25
K4 6,26
K4 7,27
L 8,16
K5 8,20
K5 9,21
K5 10,22
K5 11,23
K5 12,24
K5 13,25
K5 14,26
K5 15,27
Kv Ks
v 0,28
G 28,29
u 16,64
u 17,64
.endm
.macro YR o
J 20,0,20,\o
J 21,1,21,\o
J 22,2,22,\o
J 23,3,23,\o
J 24,4,24,\o
J 25,5,25,\o
J 26,6,26,\o
J 27,7,27,\o
v 0,30
hK
L 20,30
hK
.endm
.macro Zf
R 30,30,64
L 20,30
u 30,64
.endm
.p2align 4
.globl _w11_4step_tr8x8_fast_ls64_asm
_w11_4step_tr8x8_fast_ls64_asm:
m 7,.L0S
sub sp,sp,#320
V 29,30,192
V 19,20,208
V 21,22,224
V 23,24,240
V 25,26,256
V 27,28,272
D 19,4,28,0
D 29,3,16,5
z 17,6
add x30,sp,#63
Ku x30,#-64
AF 7,30,128
z 20,1
I 21,20,2
I 22,21,2
I 23,22,2
I 24,23,2
I 25,24,2
I 26,25,2
I 27,26,2
v 20,30
u 30,64
.p2align 4
.L0U:
YR 0
Zf
YR 16
Zf
YR 32
Zf
YR 48
ldr x8,[x30,#64]
JC 8,1
AF 8,30,64
b.eq .L0T
R 30,30,64
L 20,30
u 20,64
u 21,64
u 22,64
u 23,64
u 24,64
u 25,64
u 26,64
u 27,64
v 20,30
u 30,64
b .L0U
.L0T:
S 27,28,272
S 25,26,256
S 23,24,240
S 21,22,224
S 19,20,208
S 29,30,192
add sp,sp,#320
.L0S:
M
.macro Kw r,c,d
umulh x16,x\r,x\d
C \r,\r,\c
Aq \r,16,19,\r
.endm
.macro Kz r
umulh x16,x\r,x30
Aq \r,16,19,\r
.endm
.macro N1 r,s
sub x\r,x\r,x\s
add x\s,x\r,x\s,lsl #1
add x\r,x\r,x19,lsl #1
.endm
.macro N2 r,s
add x16,x\r,x17
add x\r,x\r,x\s,lsl #1
sub x\s,x16,x\s
.endm
.macro N3 r,s
O \s,\r,1
.endm
.macro Y1Af m
\m 8
\m 9
\m 10
\m 11
\m 12
\m 13
\m 14
\m 15
.endm
.macro N4
L 0,21
gz Kw,23,24
L 8,22
T7k2 Kw,25,26
Kv N1
Y1Af Kz
gz Kw,27,28
v 0,22
L 0,20
Zk Kz
Kv N2
v 0,20
L 0,22
Kv N3
v 0,21
v 8,22
u 20,64
u 21,64
u 22,64
.endm
.p2align 4
.globl _w15_r3_dit_x8_ls64_asm
_w15_r3_dit_x8_ls64_asm:
m 1,.L0P
Qa 112
D 19,3,20,0
U8 17,19,19,1
I 21,20,2
I 22,21,2
J 23,24,4,0
J 25,26,4,16
J 27,28,4,32
ldr x30,[x4,#48]
z 29,1
JC 29,2
i .L0R
.p2align 4
.L0O:
N4
N4
JC 29,2
c .L0O
.L0R:
f 29,29,2
b.eq .L0Q
N4
.L0Q:
V3 112
.L0P:
M
.macro YV a,b,c,d,e,f,g
Aq \a,\b,\c,\a
BQ \b,\d,\e
C \f,\d,\g
Aq \f,\b,\c,\f
.endm
.macro YW a,b,c,d,e,f
Aq \a,\b,\c,\a
umulh x\b,x\d,x\e
C \d,\d,\f
Aq \d,\b,\c,\d
.endm
.macro hL a,c
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x0,x9
C 8,0,8
YV 8,16,19,1,11,9,10
umulh x16,x2,x13
C 10,2,12
YV 10,16,19,3,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x4,x9
C 8,4,8
YV 8,16,19,5,11,9,10
umulh x16,x6,x13
C 10,6,12
YV 10,16,19,7,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
.endm
.macro T7r4 a,c
ld64b x8,[\c]
add \c,\c,#64
BQ 16,0,9
C 0,0,8
YW 0,16,19,1,11,10
BQ 16,2,13
C 2,2,12
YW 2,16,19,3,15,14
ld64b x8,[\c]
add \c,\c,#64
BQ 16,4,9
C 4,4,8
YW 4,16,19,5,11,10
BQ 16,6,13
C 6,6,12
YW 6,16,19,7,15,14
st64b x0,[\a]
add \a,\a,#64
.endm
.macro N9
L 0,24
v 0,20
u 24,64
u 20,64
hL x21,x26
hL x22,x27
T7r4 x23,x28
.endm
.macro YY a,b,c,d,e,f,g
Aq \a,\b,\c,\a
BQ \b,\d,\e
madd x\f,x\d,x\g,x\f
Aq \f,\b,\c,\f
.endm
.macro Zg a,c
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x0,x29,x8,x0
YY 0,16,19,30,11,1,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x2,x29,x12,x2
YY 2,16,19,30,15,3,14
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x4,x29,x8,x4
YY 4,16,19,30,11,5,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x6,x29,x12,x6
YY 6,16,19,30,15,7,14
.endm
.macro Nc
L 0,21
u 21,64
Ak 30,96
Zk Kz
Zg x22,x26
Zg x23,x27
Zg x24,x28
v 0,20
u 20,64
.endm
.macro hM
D 20,0,21,1
D 22,2,23,3
D 24,4,25,5
D 19,6,26,7
D 27,9,28,10
.endm
.macro Ne m,p
JC 25,4
i .L\p\()t
.p2align 4
.L\p\()4:
\m
\m
\m
\m
JC 25,4
c .L\p\()4
.L\p\()t:
f 25,25,4
b.eq .L\p\()e
.L\p\()1:
\m
JC 25,1
g .L\p\()1
.L\p\()e:
V3 112
.L\p\()d:
M
.endm
.p2align 4
.globl _w10_4ary_zpad_dif2_ls64_asm
_w10_4ary_zpad_dif2_ls64_asm:
m 5,.L52zpd
S 9,10,0
Qa 112
hM
Ne N9,52zp
.p2align 4
.globl _w10_4ary_oprun_dit2_ls64_asm
_w10_4ary_oprun_dit2_ls64_asm:
m 5,.L52opd
S 9,10,0
Ak 11,16
Qa 112
K1 11,96
hM
Ne Nc,52op
.macro Nf a,b
umulh x\a,x\b,x22
.endm
.macro Ng a,b
C \b,\b,21
.endm
.macro iz d
L 8,20
u 20,64
Kv Nf
Kv Ng
Kv Ks
v 0,\d
Kq \d,\d,64
.endm
.p2align 4
.globl w52_pw_mul_shoup_fan4_ls64_asm
w52_pw_mul_shoup_fan4_ls64_asm:
m 5,.L0L
Qa 112
D 20,0,23,1
D 24,2,25,3
D 26,4,27,5
D 19,6,28,7
JC 27,4
i .L0N
.p2align 4
.L0H:
YI 23
YI 24
YI 25
YI 26
JC 27,4
c .L0H
.L0N:
f 27,27,4
b.eq .L0M
.L0G:
YI 23
JC 27,1
g .L0G
.L0M:
V3 112
.L0L:
M
.p2align 4
.globl w14_wrap_fold_eac_asm
w14_wrap_fold_eac_asm:
m 0,.La
m 1,.La
m 3,.La
H 2,3
i .La
D 8,0,9,1
A4 5,3,2
m 5,.Le
.Lg:
gx
gx
N 5,.Lg
.Le:
gS
m 5,.Lm
.Lo:
l 6,9,8
Zj
N 5,.Lo
.Lm:
z 10,3
.Lv:
H 10,2
c .Lw
x 11,2,10
H 11,3
csel x11,x3,x11,hi
o 12,1,10,3
z 8,0
r 4,0
A4 5,11,2
adds xzr,xzr,xzr
m 5,.Lz
.LB:
gn
gn
u 4,4
Qc 5
U 5,.LB
.Lz:
and x5,x11,#3
m 5,.LC
.LD:
Az 6,8
l 13,12,8
Jh 6,13
Zj
u 4,1
Qc 5
U 5,.LD
.LC:
b.cc .Lt
.LF:
gZ
b.cs .LF
b .Lt
.L0:
r 4,0
.LM:
gZ
b.cs .LM
.Lt:
G 10,11
b .Lv
.Lw:
YK
r 6,-1
.LP:
l 7,8,8
Ku x6,x7
N 5,.LP
cmn x6,#1
g .LQ
YK
.LS:
str xzr,[x8],#8
N 5,.LS
.LQ:
r 0,0
M
.La:
r 0,-1
M
.p2align 4
.globl w14_wrap_sub_eac_asm
w14_wrap_sub_eac_asm:
m 0,.Lb
m 1,.Lb
m 2,.Lb
m 3,.Lb
D 8,0,9,1
z 10,2
A4 5,3,2
cmp xzr,xzr
m 5,.LU
.LW:
gp
gp
Qc 5
U 5,.LW
.LU:
gS
m 5,.LX
.LZ:
l 6,9,8
l 13,10,8
go
U 5,.LZ
.LX:
b.cs .Lu
r 4,0
.L17:
H 4,3
c .Lu
gw
b.cc .L17
.Lu:
YK
r 6,-1
.L18:
l 7,8,8
Ku x6,x7
N 5,.L18
cmn x6,#1
g .L19
YK
.L1d:
str xzr,[x8],#8
N 5,.L1d
.L19:
r 0,0
M
.Lb:
r 0,-1
M
.p2align 4
.globl w14_cond_sub_mod_asm
w14_cond_sub_mod_asm:
m 0,.L3
m 1,.L3
m 3,.L3
H 2,3
i .L3
D 8,1,5,3
r 6,0
.L0g:
l 7,8,8
orr x6,x6,x7
N 5,.L0g
m 6,.L3
r 15,0
.L1B:
z 4,3
.L0K:
H 4,2
c .L0h
e 6,0,4
U 6,.Lf
u 4,1
b .L0K
.L0h:
z 4,3
.L0I:
m 4,.Lf
Qc 4
j 6,0,4,3,7,1
H 6,7
b.hi .Lf
i .L0J
b .L0I
.Lf:
h 15,3
c .L3
D 8,0,9,1
A4 5,3,2
cmp xzr,xzr
m 5,.L1D
.L1E:
gy
gy
Qc 5
U 5,.L1E
.L1D:
gS
m 5,.L1F
.L1C:
Az 6,8
l 13,9,8
go
U 5,.L1C
.L1F:
b.cs .Lq
z 4,3
.L1G:
H 4,2
c .Lq
gw
b.cc .L1G
.Lq:
u 15,1
b .L1B
.L0J:
z 0,15
M
.L3:
r 0,-1
M
.macro Yh a,b,c,d,e
umulh x\a,x\b,x\c;umulh x\d,x\b,x\e
.endm
.macro K4u a,b,c,d
smulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro K5u a,b,c,d
umulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro n a,b
ld64b x\a,[x\b]
.endm
.macro T6 a,b,c
orr x\a,x\b,x\c
.endm
.macro Yg a,c,e,f=x11
sub x10,x10,\a
ldp x12,x13,[\c,#\e]
K4u 14,10,13,12
msub x10,x14,\f,x10
.endm
.macro p a,c,e,f,g=x11
add x10,x10,\g,lsl #1
sub x10,x10,\a
ldp x12,x13,[\e,#\f]
K5u 14,10,13,12
msub x10,x14,\g,x10
subs x14,x10,\g
csel \c,x14,x10,hs
.endm
.p2align 4
.globl _w12_b1_p2_nondiv_asm
_w12_b1_p2_nondiv_asm:
ldp x1,x2,[x0,#0];ldp x3,x4,[x0,#16]
J 5,6,0,32
AG 3,3,4
AG 3,3,5
AG 1,1,3
AG 2,2,3
AG 6,6,3
T6 1,1,2
T6 1,1,6
and x0,x1,#1
ret
.macro Yi a
.globl 
:
.endm
.macro SYM_END a
.endm
.purgem z
.purgem Yi
.purgem C
.purgem s
.purgem t
.purgem m
.purgem J5
.purgem D
.purgem Yb
.purgem u
.purgem Jh
.purgem Yc
.purgem L
.purgem v
.purgem Yh
.purgem Yd
.purgem G
.purgem Ye
.purgem H
.purgem Yf
.purgem M
.purgem JC
.purgem I
.purgem r
.purgem T
.purgem Yg
.purgem a
.purgem c
.purgem d
.purgem e
.purgem f
.purgem g
.purgem h
.purgem i
.purgem j
.purgem k
.purgem l
.purgem U
.purgem o
.purgem p
.purgem N
.purgem O
.purgem q
.purgem JD
.purgem w
.purgem x
.p2align 4
.macro h a,b,c
smulh x\a,x\b,x\c
.endm
.macro c a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro e a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro m a,b,c
adds x\a,x\b,x\c
.endm
.macro p a,b,c
subs x\a,x\b,x\c
.endm
.macro M a,b,c
mul x\a,x\b,x\c
.endm
.macro T a,b,c
add x\a,x\b,x\c
.endm
.macro g a,b,c
sub x\a,x\b,x\c
.endm
.macro l a,b,c
adc x\a,x\b,x\c
.endm
.macro I a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro i a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro o a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro q a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro r a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro D a,b
mov x\a,x\b
.endm
.macro C a,b
mov x\a,#\b
.endm
.macro a a,b,c
lsl x\a,x\b,#\c
.endm
.macro U a,b,c
asr x\a,x\b,#\c
.endm
.macro G a,b,c
add x\a,x\b,#\c
.endm
.macro O a,b
cmp x\a,x\b
.endm
.macro L a,b
cmp x\a,#\b
.endm
.macro j a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro k a,b,c
orr x\a,x\b,x\c
.endm
.macro f a,b,c
subs x\a,x\b,#\c
.endm
.macro N a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro d a,b,c
str x\a,[x\b,x\c,lsl #3]
.endm
.macro H a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro Zl
Kg 29,30,-64
gQ
q 26,27,48
.endm
.macro w
add x25,x21,#1,lsl #12
.endm
.macro v
D 24,21
.endm
.macro u
add x25,x25,#0x400
.endm
.macro hO
Z6 29,0x580
.endm
.macro Zm
j8
.endm
.macro x
add x23,x21,#0x0A00
.endm
.macro hP
o 24,25,32
o 22,23,16
.endm
.macro t
ld64b x8,[x17]
.endm
.macro im
BU 8,9,10
BU 2,3,11
e 5,8,2,5
e 5,9,3,5
.endm
.macro Zn
subs x0,xzr,x0
sbc x1,xzr,x1
.endm
.macro hQ
n 0,17
G 17,17,64
gE
.endm
.macro hR
M 9,5,6
K3 9,9,8
M 10,7,6
K3 10,10,8
.endm
.macro hS
K2 0,8,104
O 0,24
j 24,0,24,gt
f 7,7,1
.endm
.macro hT
o 28,30,32
o 21,22,16
N8 19,20,64
.endm
.macro z
hP
ldp x29,x30,[sp],#64
.endm
.macro s
G 6,6,1
.endm
.macro gV
Az 8,10
Az 2,11
e 5,8,2,5
.endm
.macro hU
M 10,8,9
h 11,8,9
.endm
.Lw48_div128_rnd:
Q 3,.LG
U 4,0,63
O 4,1
E .LG
U 7,0,63
AG 5,0,7
g 5,5,7
k 6,5,2
tst x6,#0xC000000000000000
E .LG
add x5,x5,x2,lsr #1
udiv x0,x5,x2
A 7,.L1W
neg x0,x0
.L1W:
ret
.LG:
U 7,1,63
A 7,.L1R
Zn
.L1R:
m 4,0,0
l 5,1,1
O 5,3
b.lo .L0B
b.hi .L2g
O 4,2
b.ls .L0B
.L2g:
A 3,.L2f
Ar 4,3
C 5,72
g 5,5,4
A 1,.LI
Ar 4,1
C 6,66
hq
.L2f:
A 1,.L1L
hv
F .LE
As 6,2,5
L 6,1024
b.lo .LE
Ar 4,2
C 6,8
hq
.L1L:
Ar 4,2
C 5,8
p 5,5,4
y .L24
.LI:
L 5,64
F .L29
gJ
As 2,2,5
Ap 4,3,6
k 2,2,4
gX
k 0,0,4
Q 2,.L9
C 0,1
b .LH
.L29:
R 5,5,64
As 2,3,5
As 0,1,5
b .L9
.L24:
Q 1,.LE
tst x0,#0xC000000000000000
b.eq .L9
A4 0,0,2
A4 2,2,2
b .L9
.LE:
hv
F .L2b
gJ
gX
k 0,0,4
hz
.L2b:
R 6,5,64
As 0,1,6
hz
.L9:
add x0,x0,x2,lsr #1
udiv x0,x0,x2
.LH:
A 7,.L1P
neg x0,x0
.L1P:
ret
.L0B:
C 0,0
ret
.p2align 4
.macro Kk r0,r1,a,b,c
I 11,12,10,\a
M \r0,4,11
c \r0,5,12,\r0
M \r1,20,11
c \r1,21,12,\r1
I 11,12,10,\b
c \r0,6,11,\r0
c \r0,7,12,\r0
c \r1,22,11,\r1
c \r1,23,12,\r1
I 11,12,10,\c
c \r0,8,11,\r0
c \r0,9,12,\r0
c \r1,24,11,\r1
c \r1,25,12,\r1
.endm
.L0k:
Kg 20,21,-48
gQ
D 3,19
D 14,1
A4 17,2,1
.L3l:
I 4,5,3,0
I 6,7,3,16
I 8,9,3,32
I 20,21,3,128
I 22,23,3,144
I 24,25,3,160
D 10,0
.L2F:
ij
i 13,15,14,0
i 16,1,14,128
Kk 13,16,192,208,224
Kk 15,1,288,304,320
i 13,15,14,16
i 16,1,14,144
BS 10,384
ij
i 13,15,14,32
i 16,1,14,160
L 2,6
b.eq .L3a
BS 10,192
I 4,5,3,48
I 6,7,3,64
I 8,9,3,80
I 20,21,3,176
I 22,23,3,192
I 24,25,3,208
.L3i:
ii
i 13,15,14,48
i 16,1,14,176
Kk 13,16,240,256,272
Kk 15,1,336,352,368
i 13,15,14,64
i 16,1,14,192
BS 10,384
ii
i 13,15,14,80
i 16,1,14,208
.L3a:
G 3,3,256
G 14,14,256
f 17,17,1
E .L3l
o 24,25,32
o 22,23,16
N8 20,21,48
ret
.p2align 4
.L0i:
Ar 4,24
C 17,34
p 17,17,4
Nd 17,17
x
v
w
u
hd
Z 0,24
G 10,24,128
Z 0,10
Z1
Z1
Z1
Z1
C 14,0
.L30:
H 12,14,14,1
a 12,12,4
T 12,23,12
H 13,24,14,7
C 15,0
D 16,24
.L2v:
O 15,14
F .L38
N 5,12,15
BA 5,5,17
a 5,5,24
A 15,.L0x
D 10,29
D 11,16
A4 6,15,1
A 6,.L15
.L3d:
gW
E .L3d
.L15:
tbz x15,#0,.L0x
gV
.L0x:
hu
L 9,1
C 4,1
j 9,9,4,ge
K3 5,5,9
d 5,13,15
G 16,16,128
G 15,15,1
b .L2v
.L38:
N 5,12,14
BA 5,5,17
a 5,5,24
A 14,.L0o
D 10,29
D 11,13
A4 6,14,1
A 6,.L14
.L2O:
gW
E .L2O
.L14:
tbz x14,#0,.L0o
gV
.L0o:
U 5,5,24
d 5,25,14
G 14,14,1
L 14,6
B .L30
D 0,17
ret
.p2align 4
.L0t:
Kg 29,30,-48
V 27,28,16
K1 26,32
v
w
u
C 27,1
C 28,0
.L0F:
L 27,6
F .L5
H 16,24,27,7
R 17,27,1
.L3g:
B1 17,1
B .L3u
U8 13,16,17,3
J 4,5,13,-8
Kh 6,5,2048,12
Kh 7,4,2048,12
gP
Q 8,.L3v
subs x17,x17,#2
F .L3g
b .L2H
.L3v:
asr x6,x6,#24
Q 6,.L03
R 17,17,1
mov x5,x4
asr x6,x7,#24
b .L03
.L3u:
B1 17,0
B .L2H
N 5,16,17
gB
A 6,.L2H
.L03:
Na 5,5,6,24
d 5,16,17
D 26,6
hn
i5
e 5,26,13,5
Z 0,29
A 17,.L0C
H 30,24,17,7
B1 17,2
y .L2K
n 0,16
i5
Z 0,16
.L0C:
iY
.L2K:
Am 0,1,16
Am 8,9,30
e 0,26,8,0
e 1,26,9,1
BO 0,1,16
iY
.L2H:
R 17,27,1
N 5,16,17
N 6,25,17
N 7,25,27
hZ
L 6,0
y .L2u
U8 9,6,6,1
cmp x8,x9,asr #2
F .L2P
.L2u:
i 5,6,25,96
i 7,8,25,112
hn
n 8,30
Z 8,29
Z 0,30
G 28,28,1
L 28,80
F .L5
I 5,6,25,96
I 7,8,25,112
L 8,0
y .L5
L 6,0
y .L5
hR
d 8,25,17
d 10,25,27
A 17,.L1T
R 30,16,128
B1 17,2
y .L2J
i 5,9,25,96
mov x26,x10
n 0,16
n 8,30
Z 8,16
Z 0,30
Z3 30,17,3
I 5,9,25,96
mov x10,x26
b .L1T
.L2J:
Am 0,1,16
Am 2,3,30
BO 2,3,16
BO 0,1,30
Z3 30,17,3
.L1T:
d 9,16,17
G 12,27,1
L 12,6
F .L0v
G 13,16,128
H 13,13,17,3
C 0,6
g 0,0,12
a 5,5,40
Km 1,9
A4 1,1,24
Q 1,.L0w
a 9,9,40
.L1r:
iI
h 11,9,3
T 11,2,11
ie
E .L1r
b .L0v
.L0w:
iI
M 11,9,3
add x11,x2,x11,asr #24
ie
E .L0w
.L0v:
L 10,0
y .L5
L 27,1
R 4,27,1
j 27,4,27,gt
b .L0F
.L2P:
G 27,27,1
b .L0F
.L5:
D 0,28
Ak 26,32
S 27,28,16
N8 29,30,48
ret
.p2align 4
.L0j:
Kg 29,30,-48
gQ
hl
Q 1,.L00
D 0,20
Zm
D 1,22
C 2,6
bl .L0k
x
V4
.L2Z:
YZ
H 16,25,25,1
a 16,16,1
C 30,0
.L2y:
H 17,22,30,7
i1
T 8,16,30
d 15,23,8
H 9,30,30,1
a 9,9,1
T 9,9,25
d 15,23,9
O 25,30
E .L2M
O 15,24
j 24,15,24,gt
.L2M:
G 30,30,1
O 30,25
y .L2y
G 25,25,1
L 25,6
B .L2Z
b .L0V
.L00:
x
V4
D 16,23
.L1y:
YZ
C 30,0
.L1u:
O 30,25
b.eq .L1t
H 17,19,30,7
i1
a 15,15,10
d 15,16,30
G 30,30,1
b .L1u
.L1t:
M 15,0,0
c 15,1,1,15
c 15,2,2,15
c 15,3,3,15
c 15,4,4,15
c 15,5,5,15
a 15,15,10
d 15,16,25
O 15,24
j 24,15,24,gt
G 16,16,48
G 25,25,1
L 25,6
B .L1y
.L0V:
bl .L0i
hP
N8 29,30,48
ret
.p2align 4
.L25:
Zl
x
Am 0,1,23
r 2,23,104
M 3,4,1
T 5,0,3
T 6,5,3
T 6,6,2
BO 6,5,23
i 5,0,23,96
C 7,2
G 8,23,192
G 9,23,96
.L3k:
N 0,23,7
N 1,9,7
c 2,4,1,0
d 2,23,7
d 0,9,7
BO 2,0,8
G 8,8,96
gK
B .L3k
w
u
r 27,25,136
BA 10,6,27
A4 11,10,30
Q 11,.LA
L 10,16
B .LA
v
AF 10,25,0
BA 11,5,27
a 12,11,24
K3 12,12,10
AF 12,24,128
r 0,23,104
Nh 0
a 0,0,24
e 0,11,12,0
U 13,0,24
L 13,16
B .LA
AF 13,25,8
G 8,23,192
G 9,24,256
C 7,10
.L2B:
gT 0,1,8,96
Nh 0
a 2,0,24
K3 2,2,10
Nh 1
a 1,1,24
e 1,0,12,1
K3 3,1,13
Ki 2,3,9,128
f 7,7,1
E .L2B
gC
.LA:
C 24,0
C 7,12
D 8,23
.L3b:
hS
E .L3b
b .L2
.p2align 4
.L26:
Zl
x
Kt 8,21,2
Kq 9,8,0x500
D 10,23
C 7,72
L 3,3
E .L0z
.L3h:
iM
H 0,2,0,1
H 1,3,1,1
Ki 0,1,10,16
f 7,7,1
E .L3h
b .L2t
.L0z:
iM
H 0,0,2,1
H 1,1,3,1
Ki 0,1,10,16
f 7,7,1
E .L0z
.L2t:
C 24,0
C 7,12
D 8,23
.L2n:
hS
E .L2n
b .L2
.p2align 4
.L1:
Zl
C 4,0
C 5,0
.L1I:
H 6,19,5,7
n 8,6
// W41_LLL12_PASS3
.irp r,x8,x9,x10,x11,x12,x13,x14,x15
eor x7,\r,\r,asr #63
k 4,4,7
.endr
I 8,9,6,64
I 10,11,6,80
.irp r,x8,x9,x10,x11
eor x7,\r,\r,asr #63
k 4,4,7
.endr
G 5,5,1
L 5,12
B .L1I
hl
A 1,.L0W
D 22,19
x
A4 26,4,17
Q 26,.Lk
b .L804_d64
.L0W:
r 20,0,184
A4 26,4,13
G 0,20,1152
Zm
D 1,22
C 2,12
bl .L0k
x
Q 26,.Lk
Kg 20,28,-32
K1 22,16
V4
C 16,0
.L2p:
YZ
I 20,28,29,64
I 29,30,29,80
Ak 17,16
lsl x22,x25,#3
D 26,25
A 26,.L3q
.L2E:
hV
AM 13,23,22
Kt 9,21,2
AM 27,9,16
AM 27,9,22
ic
AM 8,9,22
BS 17,128
BS 22,96
BS 16,8
f 26,26,1
E .L2E
.L3q:
hV
Kt 9,21,2
AM 27,9,16
ic
gD
Na 16,16,25,3
gI
B .L2p
Ak 22,16
N8 20,28,32
b .L7
.L804_d64:
Kg 20,28,-32
K1 21,16
V4
D 16,23
.L1s:
YZ
I 20,22,29,64
I 28,30,29,80
D 29,16
H 21,23,25,3
A 25,.L13
D 17,19
H 26,19,25,7
.L1v:
hW
c 27,6,14,27
c 27,7,15,27
I 11,12,17,64
c 27,20,11,27
c 27,22,12,27
I 11,12,17,80
c 27,28,11,27
c 27,30,12,27
a 13,27,20
str x13,[x29],#8
str x13,[x21],#96
G 17,17,128
O 17,26
E .L1v
.L13:
M 27,0,0
c 27,1,1,27
c 27,2,2,27
c 27,3,3,27
c 27,4,4,27
c 27,5,5,27
M 8,6,6
c 8,7,7,8
c 8,20,20,8
c 8,22,22,8
c 8,28,28,8
c 8,30,30,8
T 13,27,8
a 13,13,20
str x13,[x29]
gD
gI
B .L1s
Ak 21,16
N8 20,28,32
b .L7
.Lk:
C 10,0
C 11,0
C 25,0
.L1z:
H 29,19,25,7
H 17,22,25,7
C 12,0
C 13,0
C 2,0
.L16:
N 3,29,2
N 4,17,2
M 5,3,4
h 6,3,4
m 12,12,5
l 13,13,6
G 2,2,1
L 2,12
B .L16
O 13,11
B .Ln
b.gt .L1a
O 12,10
b.ls .Ln
.L1a:
D 10,12
D 11,13
.Ln:
G 25,25,1
L 25,12
B .L1z
A 11,.LY
Ar 4,11
C 5,72
g 14,5,4
b .L8
.LY:
A 10,.L0c
Ar 4,10
C 5,8
p 14,5,4
Nd 14,14
b .L8
.L0c:
C 14,0
.L8:
C 15,64
g 15,15,14
V4
C 16,0
.L1A:
H 29,19,25,7
C 26,0
.L1H:
H 17,22,26,7
I 3,4,29,0
I 5,6,17,0
M 0,3,5
h 1,3,5
iU
I 3,4,29,16
I 5,6,17,16
i6
I 3,4,29,32
I 5,6,17,32
i6
I 3,4,29,48
I 5,6,17,48
M 7,3,5
h 8,3,5
iR
I 3,4,29,64
I 5,6,17,64
i2
I 3,4,29,80
I 5,6,17,80
i2
m 9,0,7
l 10,1,8
A 14,.Lp
L 14,64
F .LV
As 0,0,14
Ap 3,1,15
k 0,0,3
As 7,7,14
Ap 3,8,15
k 7,7,3
As 9,9,14
Ap 3,10,15
k 9,9,3
b .Lp
.LV:
R 3,14,64
BA 0,1,3
BA 7,8,3
BA 9,10,3
.Lp:
H 11,16,26,3
H 12,26,26,1
a 12,12,5
H 12,12,25,3
AM 9,23,11
AM 9,23,12
Kt 13,21,2
AM 0,13,11
AM 0,13,12
BS 13,0x500
AM 7,13,11
AM 7,13,12
O 25,26
E .L1b
O 9,24
j 24,9,24,gt
.L1b:
G 26,26,1
O 26,25
y .L1H
gI
B .L1A
.L7:
L 28,2
E .L2
Ak 0,56
Q 0,.L2
Z6 0,0x400
r 0,0,144
Q 0,.L2
C 22,0
.L2G:
D 25,22
C 8,104
M 9,22,8
T 11,23,9
K2 6,11,104
G 7,22,1
.L39:
K2 10,11,104
O 10,6
F .L2V
D 6,10
D 25,7
.L2V:
gK
B .L39
O 25,22
b.eq .L2l
H 16,19,22,7
H 17,19,25,7
hX
C 8,96
M 16,22,8
T 16,23,16
M 17,25,8
T 17,23,17
.irp off,0,16,32,48,64,80
ldp x0,x1,[x16,#\off]
ldp x2,x3,[x17,#\off]
stp x2,x3,[x16,#\off]
stp x0,x1,[x17,#\off]
.endr
C 7,12
D 9,23
.L2x:
N 0,9,22
N 1,9,25
d 1,9,22
d 0,9,25
G 9,9,96
f 7,7,1
E .L2x
.L2l:
G 22,22,1
L 22,11
B .L2G
.L2:
Ar 4,24
C 27,34
p 27,27,4
Nd 27,27
v
w
u
iC
hd
D 10,24
C 11,24
.L1n:
Z0
Z0
Z0
Z0
f 11,11,4
E .L1n
// W44_LLL12_PASS4_GS
C 26,0
D 12,23
D 13,24
Az 5,12
Z4
b .L0m
.L2r:
Az 5,12
Z4
U 4,5,24
str x4,[x29]
Az 9,25
K3 5,5,9
str x5,[x13]
C 15,1
G 16,24,128
O 15,26
F .L2A
.L3f:
N 5,12,15
Z4
ik .L3s,15
.irp o_,80,72,64,56,48,40,32,24,16,8,0
ldr x8,[x29,#\o_]
ldr x2,[x16,#\o_]
e 5,8,2,5
.endr
.L3s:
hu
K3 5,5,9
d 5,13,15
G 16,16,128
G 15,15,1
O 15,26
B .L3f
.L2A:
N 5,12,26
Z4
ik .L3o,26
.irp o_,80,72,64,56,48,40,32,24,16,8,0
ldr x8,[x29,#\o_]
ldr x2,[x13,#\o_]
e 5,8,2,5
.endr
.L3o:
.L0m:
U 5,5,24
L 5,16
B .LN
d 5,25,26
G 12,12,96
G 13,13,128
gF
B .L2r
gC
.LN:
Kg 19,20,-64
q 21,22,16
q 28,30,32
v
w
u
hO
C 26,0
D 19,23
D 20,24
.L10:
C 22,0
D 28,24
.L11:
O 22,26
F .LJ
N 5,19,22
iQ
.L12:
O 6,22
F .L0a
N 8,29,6
N 9,28,6
iB
b .L12
.L0a:
iD
d 4,29,22
N 2,25,22
L 2,1
C 4,1
j 2,2,4,ge
iH
d 0,20,22
G 28,28,128
G 22,22,1
b .L11
.LJ:
N 5,19,26
iQ
.L07:
O 6,26
F .LO
N 8,29,6
N 9,20,6
iB
b .L07
.LO:
iD
L 4,256
F .LT
A 26,.Lj
Ak 15,0
C 12,0
R 22,26,1
.L06:
N 5,20,22
gB
A 6,.Li
C 12,1
i7
H 16,15,26,7
H 17,15,22,7
C 7,0
.L04:
N 8,16,7
N 9,17,7
e 8,6,9,8
d 8,16,7
gK
B .L04
Na 5,5,6,24
d 5,20,22
A 22,.Li
H 16,24,22,7
C 7,0
.L05:
N 8,20,7
N 9,16,7
e 8,6,9,8
d 8,20,7
G 7,7,1
O 7,22
B .L05
.Li:
f 22,22,1
F .L06
A 12,.Lj
hT
o 26,27,48
z
b .L1
.Lj:
L 4,1
C 5,1
j 4,4,5,ge
.LT:
d 4,25,26
G 19,19,96
G 20,20,128
gF
B .L10
C 4,0
C 6,0
.L08:
N 5,25,6
O 5,4
j 4,5,4,gt
s
L 6,12
B .L08
Ar 5,4
C 27,34
p 27,27,5
Nd 27,27
iC
A 27,.LR
C 6,0
C 7,1
.L09:
N 5,25,6
Nh 5
L 5,1
j 5,5,7,ge
d 5,25,6
s
L 6,12
B .L09
.LR:
hT
gC
.p2align 4
.L4:
Km 0,6
A4 0,0,24
Q 0,.L01
.L02:
D 20,6
Na 5,5,6,24
d 5,25,26
iZ
n 0,16
hY
gE
G 17,17,64
n 0,16
gO
Z 0,16
A 26,.L0u
H 17,22,26,7
B1 26,2
y .L0Z
B1 26,4
y .L21
n 0,25
hY
Z 0,25
L 26,8
y .L0u
ia
e 0,20,2,0
e 1,20,3,1
i 0,1,25,64
.L0u:
ret
.L21:
n 0,25
gO
Z 0,25
ret
.L0Z:
B1 26,1
b.eq .L0D
Am 0,1,25
Am 8,9,17
e 0,20,8,0
e 1,20,9,1
BO 0,1,25
ret
.L0D:
Az 0,25
Az 8,17
e 0,20,8,0
str x0,[x25]
ret
.L01:
AF 24,23,152
i7
b .L02
.p2align 4
.globl w48_dq_p6_copy_ls64_asm
w48_dq_p6_copy_ls64_asm:
D 16,0
D 17,1
A 2,.L2D
i8
T 12,4,12
T 13,5,13
T 14,6,14
T 15,7,15
Z 8,16
G 16,16,128
Z 0,16
R 17,17,64
i8
R 16,16,64
Z 8,16
G 16,16,128
gE
G 17,17,64
C 10,20
b .L0A
.L2D:
C 10,24
.L0A:
hQ
f 10,10,1
E .L0A
A 3,.L2h
D 16,4
D 17,5
D 10,3
.L3c:
hQ
f 10,10,1
E .L3c
.L2h:
ret
.p2align 4
.globl w48_hnf_lll12_ls64_asm
w48_hnf_lll12_ls64_asm:
Kg 29,30,-96
q 19,20,16
q 21,22,32
q 23,24,48
q 25,26,64
q 27,28,80
D 19,0
D 20,1
D 21,2
Kt 5,21,1
G 5,5,1024
AF 20,5,184
G 6,20,1152
r 7,6,8
Q 7,.L8d_nd
r 7,6,0
C 8,1
a 8,8,20
O 7,8
E .L8d_nd
C 8,0
C 26,0
C 9,18
.L1c:
n 10,6
G 6,6,64
k 8,8,10
k 8,8,11
k 8,8,12
k 8,8,13
k 8,8,14
k 8,8,15
k 8,8,16
k 8,8,17
T 26,26,10
T 26,26,11
T 26,26,12
T 26,26,13
T 26,26,14
T 26,26,15
T 26,26,16
T 26,26,17
f 9,9,1
E .L1c
AG 8,8,7
C 10,12
M 10,10,7
AG 10,10,26
k 8,8,10
R 6,6,1152
C 9,12
.L1e:
K2 11,6,104
AG 11,11,7
k 8,8,11
f 9,9,1
E .L1e
L 8,0
cset x8,eq
b .L1f
.L8d_nd:
C 8,0
.L1f:
AF 8,5,160
Q 3,.L27
D 29,4
C 8,0
C 9,0
C 10,0
C 11,0
C 12,0
C 13,0
C 14,0
C 15,0
D 5,19
C 6,24
.L2w:
Z 8,5
G 5,5,64
f 6,6,1
E .L2w
C 5,1
C 6,2
.L2z:
a 7,6,7
H 7,7,6,3
AM 5,19,7
s
L 6,12
B .L2z
Am 8,9,29
I 10,11,29,16
C 12,0
C 13,1
C 14,1
a 14,14,50
.L2T:
U 16,9,63
AG 5,8,16
AG 6,9,16
p 5,5,16
sbc x6,x6,x16
U 17,11,63
AG 7,10,17
AG 15,11,17
p 7,7,17
sbc x15,x15,x17
k 22,6,15
Q 22,.L2a
O 5,14
ccmp x7,x14,#2,ls
b.ls .LL
.L2a:
O 6,15
b.hi .L0l
b.lo .L2d
O 5,7
b.hs .L0l
.L2d:
D 22,8
D 8,10
D 10,22
D 22,9
D 9,11
D 11,22
D 22,12
D 12,13
D 13,22
D 22,5
D 5,7
D 7,22
D 22,6
D 6,15
D 15,22
D 22,16
D 16,17
D 17,22
.L0l:
k 22,7,15
A 22,.LL
A 6,.L0p
Ar 22,6
C 23,66
g 22,23,22
L 22,64
F .L0p
C 23,64
g 23,23,22
As 24,5,22
Ap 25,6,23
k 24,24,25
As 25,7,22
Ap 26,15,23
k 25,25,26
A 25,.L23
udiv x26,x24,x25
b .L6
.L23:
A4 24,5,32
a 25,6,32
k 24,24,25
udiv x26,x24,x7
a 26,26,32
Q 26,.L6
C 26,1
b .L6
.L0p:
udiv x26,x5,x7
tbnz x7,#63,.L6
tbnz x7,#62,.L6
e 24,26,7,5
T 24,24,24
O 24,7
cinc x26,x26,hi
.L6:
A 26,.LL
AG 22,16,17
A 22,.L1N
sub x26,xzr,x26
.L1N:
M 22,26,10
BQ 23,26,10
c 23,26,11,23
L 26,0
F .L28
g 23,23,10
.L28:
p 8,8,22
sbc x9,x9,x23
e 12,26,13,12
b .L2T
.LL:
D 22,8
D 23,12
D 24,10
D 25,13
.L2o:
M 8,22,22
h 9,22,22
M 4,23,23
h 5,23,23
m 8,8,4
l 9,9,5
M 10,24,24
h 11,24,24
M 4,25,25
h 5,25,25
m 10,10,4
l 11,11,5
O 9,11
b.hi .L0n
b.lo .L1X
O 8,10
b.hs .L0n
.L1X:
D 4,22
D 22,24
D 24,4
D 4,23
D 23,25
D 25,4
D 4,8
D 8,10
D 10,4
D 4,9
D 9,11
D 11,4
.L0n:
k 4,10,11
A 4,.L0r
M 0,22,24
h 1,22,24
M 4,23,25
h 5,23,25
m 0,0,4
l 1,1,5
D 2,10
D 3,11
gR
A 0,.L0r
e 22,0,24,22
e 23,0,25,23
b .L2o
.L0r:
BO 22,23,19
i 24,25,19,128
M 4,22,25
h 5,22,25
M 6,23,24
h 7,23,24
p 4,4,6
sbc x5,x5,x7
A4 28,5,63
Am 26,27,29
C 14,2
.L2Y:
a 15,14,4
T 15,29,15
Am 8,9,15
M 0,8,25
BQ 1,8,25
U 4,25,63
Ku x4,x8
g 1,1,4
c 1,9,25,1
A 28,.L1Y
Zn
.L1Y:
hg
D 16,0
M 0,8,23
BQ 1,8,23
U 4,23,63
Ku x4,x8
g 1,1,4
c 1,9,23,1
Q 28,.L1Z
Zn
.L1Z:
hg
D 17,0
e 8,16,22,8
e 8,17,24,8
M 9,16,23
c 9,17,25,9
neg x9,x9
a 15,14,7
T 15,19,15
BO 8,9,15
G 14,14,1
L 14,12
B .L2Y
C 28,10
.L20:
C 4,0
C 5,0
.L2s:
H 6,19,5,7
n 8,6
.irp r_,8,9,10,11,12,13
L \r_,0
cneg x\r_,x\r_,lt
O \r_,4
j 4,\r_,4,gt
.endr
gM
B .L2s
A 4,.L0s
Ar 5,4
gJ
L 6,14
y .L0s
f 22,6,21
Nd 22,22
C 23,8
L 6,21
Nd 23,23
Z6 14,0x600
C 5,0
.L2C:
H 6,19,5,7
H 7,14,5,6
I 8,9,6,0
BA 8,8,22
BA 9,9,22
i 8,9,7,0
I 8,9,6,16
Ap 8,8,23
Ap 9,9,23
i 8,9,7,16
I 8,9,6,32
Ap 8,8,23
Ap 9,9,23
i 8,9,7,32
gM
B .L2C
Kq 15,21,0x0A00
C 24,0
C 5,0
.L2X:
H 6,14,5,6
I 0,1,6,0
I 2,3,6,16
I 4,10,6,32
H 16,5,5,1
a 16,16,1
D 8,14
D 9,5
D 7,5
.L3e:
I 11,12,8,0
M 13,0,11
c 13,1,12,13
I 11,12,8,16
c 13,2,11,13
c 13,3,12,13
I 11,12,8,32
c 13,4,11,13
c 13,10,12,13
d 13,15,16
d 13,15,9
G 16,16,1
G 9,9,6
G 8,8,64
Q 7,.L2W
gD
.L2W:
f 7,7,1
F .L3e
gM
B .L2X
bl .L0i
bl .L0t
f 28,28,1
E .L20
.L0s:
bl .L0j
D 27,0
bl .L0t
bl .L0j
D 27,0
.L3n:
Zm
v
w
u
r 0,25,160
A 0,.L0X
C 15,0
.L0Y:
H 14,19,15,7
iN
a 2,2,10
a 3,3,10
i 2,3,16,0
G 15,15,1
L 15,6
B .L0Y
.L0X:
Z6 28,0x500
C 26,6
.L2q:
H 14,19,26,7
C 15,0
.L2N:
iN
I 4,5,16,0
M 0,2,4
h 1,2,4
M 6,3,5
h 7,3,5
m 0,0,6
l 1,1,7
A 27,.L2R
C 6,64
g 6,6,27
As 0,0,27
Ap 7,1,6
k 0,0,7
Nh 1
.L2R:
G 7,28,64
A 15,.L1S
H 16,24,15,7
D 6,15
D 2,28
D 3,7
.L2I:
K2 8,16,8
K2 9,2,8
K2 10,3,8
M 11,8,9
BQ 12,8,9
U 13,8,63
Ku x13,x9
g 12,12,13
c 12,8,10,12
extr x11,x12,x11,#24
U 12,12,24
p 0,0,11
sbc x1,x1,x12
f 6,6,1
E .L2I
.L1S:
d 0,28,15
d 1,7,15
G 15,15,1
L 15,6
B .L2N
C 15,5
.L3j:
N 0,28,15
G 7,28,64
N 1,7,15
N 2,25,15
iH
A 0,.L0E
D 8,0
H 16,19,15,7
.irp off,0,16,32
ldp x9,x10,[x14,#\off]
ldp x11,x12,[x16,#\off]
e 9,8,11,9
e 10,8,12,10
stp x9,x10,[x14,#\off]
.endr
A 15,.L0E
H 16,24,15,7
G 3,28,64
D 6,15
D 2,28
D 4,25
.L2L:
K2 9,16,8
K2 10,4,8
M 9,9,10
U 9,9,24
hU
Az 12,2
Az 13,3
p 12,12,10
sbc x13,x13,x11
str x12,[x2],#8
str x13,[x3],#8
f 6,6,1
E .L2L
.L0E:
f 15,15,1
F .L3j
gF
B .L2q
.L27:
C 27,0
C 28,2
hy
AF 3,23,144
L 3,2
b.eq .L2Q
L 3,3
F .L2k
bl .L1
b .L0q
.L2Q:
bl .L25
b .L0q
.L2k:
bl .L26
.L0q:
D 22,21
hy
AF 20,23,184
.L1O:
D 29,27
str xzr,[x23,#152]
C 21,60
L 28,2
E .Ll
r 10,23,144
Q 10,.Ll
C 21,48
.Ll:
AF 21,23,176
C 24,1
G 25,22,128
.Ly:
L 24,12
F .L1M
R 26,24,1
gN
A 6,.L2e
bl .L4
N 5,25,26
.L2e:
iE
M 9,6,21
cmp x8,x9,asr #6
B .L1V
f 26,26,1
B .Lh
.LK:
B1 26,3
B .LK2
.L3x:
H 13,25,26,3
J 4,5,13,-24
J 2,3,13,-8
Km 6,3
Km 7,2
Km 9,5
Km 10,4
T6 8,6,7
T6 11,9,10
T6 8,8,11
A4 8,8,24
Q 8,.L3w
R 26,26,4
B1 26,3
F .L3x
tbnz x26,#63,.Lh
b .LK2
.L3w:
gP
Q 8,.L2S
R 26,26,2
mov x6,x9
mov x7,x10
b .L1x
.L2S:
mov x5,x3
mov x4,x2
b .L1x
.LK2:
L 26,1
B .L1w
H 13,25,26,3
J 4,5,13,-8
Km 6,5
Km 7,4
gP
Q 8,.L1x
f 26,26,2
F .LK2
b .Lh
.L1x:
U 6,6,24
A 6,.L0b
bl .L4
f 26,26,1
b .LK
.L0b:
R 26,26,1
D 5,4
U 6,7,24
bl .L4
f 26,26,1
F .LK
b .Lh
.L1w:
gN
A 6,.Lh
bl .L4
.Lh:
G 24,24,1
G 25,25,128
b .Ly
.L1V:
ha
G 27,27,1
L 27,650
F .Ld
ho
y .L0y
iO
A 26,.L2i
B1 26,2
y .L2j
i0
y .L1o
he
.L1o:
i9
b .L2i
.L2j:
R 17,25,128
Am 0,1,25
Am 2,3,17
BO 2,3,25
BO 0,1,17
Z3 17,26,3
.L2i:
d 9,25,26
mov x13,#11
subs x13,x13,x24
y .Lc
iJ
.macro j3
iG
.endm
.macro j2
gG
h 3,9,2
gY
.endm
iS
Q 0,.L1q
a 9,9,40
adr x0,.L2U
iW
.L1p:
.rept 10
j2
.endr
.L2U:
b .Lc
.L1q:
adr x0,.L3r
iW
.L2m:
.rept 10
j3
.endr
.L3r:
.Lc:
ldr x5,[x23,#168]
O 10,5
B .L0y
g 4,27,29
tst x4,#255
E .L1U
.L0y:
D 21,22
bl .L1
ldr x21,[x23,#176]
.L1U:
L 24,1
y .Ly
R 24,24,1
R 25,25,128
b .Ly
.L1M:
f 28,28,1
b.eq .Lx
g 4,27,29
r 5,23,144
Q 5,.L22
A 4,.Lx
b .L1Q
.L22:
L 4,16
B .Lx
.L1Q:
D 21,22
bl .L1
b .L1O
.Lx:
D 21,22
r 4,23,144
Q 4,.Ld
O 27,29
E .L2c
r 4,23,152
A 4,.L1k
.L2c:
bl .L1
.L1k:
C 28,0
C 24,1
.L8d_lp:
L 24,12
F .Ld
L 28,16
F .Ld
H 25,22,24,7
R 26,24,1
.L1j:
gN
A 6,.L1i
bl .L4
.L1i:
f 26,26,1
F .L1j
N 8,23,24
C 10,0
.L1J:
N 5,25,10
N 6,23,10
hj
add x8,x8,x7,asr #24
G 10,10,1
O 10,24
B .L1J
C 26,0
mov x11,#127
.L1K:
N 6,23,26
M 9,6,11
cmp x8,x9,asr #7
B .L0d
N 5,25,26
hj
sub x8,x8,x7,asr #24
G 26,26,1
O 26,24
B .L1K
G 24,24,1
b .L8d_lp
.L0d:
D 29,26
.L1l:
R 26,24,1
H 25,22,24,7
N 5,25,26
iE
ha
ho
y .L1g
iO
A 26,.L1m
i0
y .L0e
he
.L0e:
i9
.L1m:
d 9,25,26
G 12,24,1
L 12,12
F .Lr
iJ
C 13,12
g 13,13,12
iS
Q 0,.Ls
a 9,9,40
.L0f:
gG
h 3,9,2
gY
f 13,13,1
E .L0f
b .Lr
.Ls:
iG
f 13,13,1
E .Ls
.Lr:
L 10,16
F .L1h
.L1g:
bl .L1
.L1h:
D 24,26
O 24,29
b.gt .L1l
G 28,28,1
G 27,27,1
C 4,1
O 29,4
j 24,29,4,gt
b .L8d_lp
.Ld:
D 0,27
o 27,28,80
o 25,26,64
o 23,24,48
o 21,22,32
o 19,20,16
N8 29,30,96
ret
