.arch armv8.7-a+ls64
.text
.macro Am a,b,c
umulh x\a,x\b,x\c
.endm
.macro K5 a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro K6 a,b,c
stp x\a,x\b,[x\c]
.endm
.macro Qa a,b,c,d
sub x\a,x\b,x\c,lsl #\d
.endm
.macro gx
t
M 27,0,8
c 27,1,9,27
c 27,2,10,27
c 27,3,11,27
c 27,4,12,27
c 27,5,13,27
.endm
.macro gy
AG 27,25,136
cmp x27,#0
mov x5,#16
mov x6,#1
csel x5,x5,x6,gt
AG 5,25,168
.endm
.macro i0
iz
c 8,28,12,8
I 11,12,17,80
c 8,29,11,8
c 8,30,12,8
T 13,27,8
.endm
.macro i1
K4 13,48,64,80
K4 15,144,160,176
BO 13,15,14,16
.endm
.macro hT
K4 13,0,16,32
K4 15,96,112,128
BO 13,15,14,16
.endm
.macro hU
t
e 0,20,8,0
e 1,20,9,1
e 2,20,10,2
e 3,20,11,3
.endm
.macro iC
M 9,4,6
h 10,4,6
m 7,7,9
l 8,8,10
.endm
.macro gN
Nh 8,6,7
y 8,8,24
.endm
.macro ib
a 5,5,40
K3 0,9,2048,12
y 0,0,24
.endm
.macro ic
M 7,4,6
h 8,4,6
m 0,0,7
l 1,1,8
.endm
.macro ie
O 0,4,1
O 1,5,1
O 2,6,1
O 3,7,1
.endm
.macro iS
subs x17,x17,#1
F .L3g
b .L2H
.endm
.macro iV
H 16,24,15,7
G 7,28,64
C 6,0
.endm
.macro iW
BO 13,15,14,16
AF 10,10,384
.endm
.macro iX
H 16,19,24,7
H 17,19,26,7
.endm
.macro iY
I 0,1,25,64
I 2,3,17,64
.endm
.macro iZ
AF 9,9,0x500
Aq 8,9,14
.endm
.macro ia
n 0,16
t
Z 8,16
Z 0,17
.endm
.macro BQ a,b,c
gP \a,\b,\c,16
.endm
.macro Kg a,b
Kx \a,\b,2048
.endm
.macro U8 a
BQ 21,22,28
im \a
.endm
.macro gM
bl .Lw48_div128_rnd
.endm
.macro Z1 a,b
Kx \a,21,1
AF \a,\a,\b
.endm
.macro Ku a,b
Ao \a,\b,20,21
.endm
.macro Kv a,b
R \a,\b,20,21
.endm
.macro ih a
Aq 13,23,\a
Kx 9,21,2
Aq 27,9,14
.endm
.macro gO
and x5,x3,#3
.endm
.macro Z a,b
st64b x\a,[x\b]
.endm
.macro K3 a,b,c,d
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
.macro AG a,b,c
str x\a,[x\b,#\c]
.endm
.macro Ak a,b
ldr x\a,[sp,#\b]
.endm
.macro F a
b.ge \a
.endm
.macro P a,b
cbnz x\a,\b
.endm
.macro Aq a,b,c
str x\a,[x\b,x\c]
.endm
.macro N5 a,b
csel x\a,x\b,xzr,gt
.endm
.macro Ki a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro BA a,b,c
asr x\a,x\b,x\c
.endm
.macro Ap a,b,c
lsl x\a,x\b,x\c
.endm
.macro BO a,b,c,d
stp x\a,x\b,[x\c],#\d
.endm
.macro B1 a,b,c
ldp x\a,x\b,[x\c]
.endm
.macro BS a,b
str x\a,[sp,#\b]
.endm
.macro AM a,b,c
eor x\a,x\b,x\c
.endm
.macro Az a,b,c
lsr x\a,x\b,x\c
.endm
.macro As a,b
clz x\a,x\b
.endm
.macro A4 a
b.le \a
.endm
.macro Kh a,b,c
sdiv x\a,x\b,x\c
.endm
.macro Nd a,b,c
ldp x\a,x\b,[sp],#\c
.endm
.macro Zl
YD
R 6,7,8,9
R 4,5,10,11
R 2,3,12,13
R 0,1,14,15
.endm
.macro hV
ia
G 16,16,64
G 17,17,64
ia
.endm
.macro iz
gx
M 8,6,14
c 8,7,15,8
I 11,12,17,64
c 8,20,11,8
.endm
.macro hW
hU
e 4,20,12,4
e 5,20,13,5
e 6,20,14,6
e 7,20,15,7
.endm
.macro Zm
K3 6,5,2048,12
U 6,6,24
.endm
.macro hX
M 8,5,5
U 8,8,24
M 8,8,6
U 8,8,24
T 8,7,8
.endm
.macro hy
i 5,9,23,96
AG 10,23,112
Q 17,25,128
n 0,25
n 8,17
Z 8,25
Z 0,17
L 26,8
.endm
.macro hz
t
M 15,0,8
c 15,1,9,15
c 15,2,10,15
c 15,3,11,15
c 15,4,12,15
c 15,5,13,15
.endm
.macro gD
B1 0,1,14
h 2,5,1
g 2,0,2
.endm
.macro i2
M 9,3,5
h 10,3,5
m 7,7,9
l 8,8,10
iC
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
ic
.endm
.macro gE
Kv 0,4
G 0,19
Kv 1,5
.endm
.macro gF
T 3,1,3
BO 3,2,14,128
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
str xzr,[x17,x26,lsl #3]
I 5,9,23,96
ldr x10,[x23,#112]
.endm
.macro gG
G 16,16,96
G 25,25,1
L 25,12
.endm
.macro YZ
G 10,10,128
Z 0,10
.endm
.macro YW
H 29,19,25,7
n 0,29
.endm
.macro hY
i 5,6,23,96
i 7,8,23,112
iX
hV
.endm
.macro hZ
hM
C 0,0
C 1,0
C 2,0
C 3,0
C 4,0
C 5,0
C 6,0
C 7,0
.endm
.macro YY
Z 0,10
G 10,10,64
.endm
.macro ha
iY
i 2,3,25,64
i 0,1,17,64
.endm
.macro T6
C 24,0
C 25,0
.endm
.macro Zn
D 0,27
o 26,27,48
z
ret
.endm
.macro gA
O 13,24
j 24,13,24,gt
.endm
.macro gB
Z 0,16
G 16,16,64
.endm
.macro hd
D 2,26
D 3,27
gM
.endm
.macro he
M 7,5,5
U 7,7,24
M 7,7,6
U 7,7,24
.endm
.macro hg
K3 0,21,1,12
G 0,0,1024
r 1,0,160
.endm
.macro gC
G 26,26,1
L 26,12
.endm
.macro hj
H 29,19,27,7
H 30,19,17,7
n 0,29
.endm
.macro hk
T 11,2,11
BO 11,3,13,128
f 0,0,1
.endm
.macro gU
Az 0,0,5
Ap 4,1,6
.endm
.macro hl
I 5,6,23,96
I 7,8,23,112
L 8,0
.endm
.macro hn
g 6,6,4
O 6,5
j 5,6,5,gt
b .LI
.endm
.macro ho
Kv 0,4
Kv 1,5
Zl
.endm
.macro hq
U 4,5,24
d 4,29,15
N 9,25,15
.endm
.macro hr
As 4,1
C 5,66
g 5,5,4
L 5,64
.endm
.macro j3
K3 22,21,1,12
AF 22,22,0x600
.endm
.macro hu
K3 23,21,1,12
AF 23,23,0x400
.endm
.macro hv
udiv x0,x0,x2
Ap 0,0,5
b .LH
.endm
.macro iB
hS
p 0,0,10
sbc x1,x1,x11
s
.endm
.macro iD
y 4,0,24
a 5,1,40
k 4,4,5
.endm
.macro gH
C 6,64
g 6,6,5
.endm
.macro gI
G 7,7,1
L 7,12
.endm
.macro gJ
L 0,27
u 27,64
.endm
.macro Z0
ii
f 6,6,1
.endm
.macro iH
C 3,0
gM
.endm
.macro iI
D 10,29
D 11,16
y 6,15,1
.endm
.macro iJ
B1 1,2,13
h 3,5,2
g 3,1,3
.endm
.macro iM
G 14,25,128
H 14,14,26,3
.endm
.macro gK
G 5,5,1
L 5,6
.endm
.macro iN
BQ 0,1,8
BQ 2,3,9
.endm
.macro iO
H 16,22,15,7
I 2,3,14,0
.endm
.macro iQ
hP
d 8,23,26
d 10,23,24
.endm
.macro iR
a 0,5,24
U 1,5,40
C 6,0
.endm
.macro gL
N 5,25,26
Zm
.endm
.macro iE
N 6,23,26
N 7,23,24
hX
.endm
.macro iG
gD
M 3,9,2
U 3,3,24
gF
.endm
.macro A7 a,b
A6 \a
A6 \b
.endm
.macro Kx a,b,c
K3 \a,\b,\c,12
.endm
.macro Kt a
BA \a,\a,27
.endm
.macro Kk a,b
and \a,\a,\b
.endm
.macro Ar a,b,c,d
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
.macro Z6 a,b,c
smulh x\a,x\b,x\c
.endm
.macro C a,b,c
mul x\a,x\b,x\c
.endm
.macro d a,b,p
ldp x\a,x\b,[x\p],#16
.endm
.macro AF a,b,i
add x\a,x\b,#\i
.endm
.macro Q a,b,i
sub x\a,x\b,#\i
.endm
.macro gZ a,p,i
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
.macro Zc
BO 6,7,8,16
.endm
.macro gn
sbcs x6,x6,x13
sbcs x7,x7,x14
Zc
.endm
.macro m a,e
cbz x\a,\e
.endm
.macro Nb a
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
.macro hL
str x6,[x0,x4,lsl #3]
u 4,1
.endm
.macro gV
H 4,3
b.hs .L0
gZ 6,0,4
adds x6,x6,#1
hL
.endm
.macro gP a,e,f,g
ldp x\a,x\e,[x\f],#\g
.endm
.macro h a,e
cmp x\a,#\e
.endm
.macro go
gZ 6,0,4
JC 6,1
hL
.endm
.macro gW
w 6,7,8
BQ 13,14,12
Jh 6,13
Jh 7,14
Zc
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
.macro Zf
str x6,[x8],#8
.endm
.macro gX
sbcs x6,x6,x13
Zf
Nb 5
.endm
.macro M
ret
.endm
.macro y a,e,f
lsr x\a,x\e,#\f
.endm
.macro gp
BQ 6,7,9
Zc
.endm
.macro gY
BQ 6,7,9
BQ 13,14,10
gn
.endm
.macro V3 a,e
ldr x\a,[x\e]
.endm
.macro gr
w 6,7,8
BQ 13,14,9
gn
.endm
.macro V1
D 8,0,5,3
.endm
.macro Zg m
\m 0
\m 1
\m 2
\m 3
\m 4
\m 5
\m 6
\m 7
.endm
.macro gu m,a,b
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
.macro Kl m
\m 0,8
\m 1,9
\m 2,10
\m 3,11
\m 4,12
\m 5,13
\m 6,14
\m 7,15
.endm
.macro R a,b,c,d
Z6 16,\b,\d
Ar 17,\b,\c,\a
madd x\b,x16,x19,x17
sub x\a,x\b,x\a,lsl #1
.endm
.macro Ao a,b,c,d
Z6 16,\b,\d
madd x17,x\b,x\c,x\a
Ar \b,16,19,17
sub x\a,x\b,x\a,lsl #1
.endm
.macro A6 r
Z6 16,\r,26
Ar \r,16,19,\r
.endm
.macro K7 r
add x\r,x\r,x19,lsl #2
.endm
.macro V4
Zg K7
.endm
.macro N8 n
stp x29,x30,[sp,#-\n]!
V 19,20,16
V 21,22,32
V 23,24,48
V 25,26,64
V 27,28,80
.endm
.macro Qc n
S 27,28,80
S 25,26,64
S 23,24,48
S 21,22,32
S 19,20,16
ldp x29,x30,[sp],#\n
.endm
.macro YD
Kv 2,6
Kv 3,7
Ao 4,6,22,23
Ao 5,7,22,23
Ao 0,2,24,25
Ao 1,3,24,25
.endm
.macro Kc
L 0,27
u 27,64
A6 0
R 0,4,20,21
G 0,19
R 1,5,20,21
YD
R 6,7,8,9
R 4,5,10,11
R 2,3,12,13
R 0,1,14,15
.endm
.macro Kd
Kc
V4
.endm
.macro Ke
L 0,27
u 27,64
A6 0
A6 1
R 0,4,20,21
G 0,19
R 1,5,20,21
G 1,19
YD
R 6,7,8,9
G 6,19
R 4,5,10,11
G 4,19
R 2,3,12,13
G 2,19
R 0,1,14,15
G 0,19
.endm
.macro Kf
Ke
V4
.endm
.macro gz a,b,c,d,e,f,g,h
K5 15,7,29,\a
K5 14,6,29,\b
K5 13,5,29,\c
K5 12,4,29,\d
K5 11,3,29,\e
K5 10,2,29,\f
K5 9,1,29,\g
K5 8,0,29,\h
.endm
.macro YI m,a,b,c,d,e,f,g,h
\m
v 0,30
\m
L 8,30
gz \a,\b,\c,\d,\e,\f,\g,\h
.endm
.macro Km m
YI \m,0,64,128,192,256,320,384,448
L 8,28
YI \m,16,80,144,208,272,336,400,464
L 8,28
YI \m,32,96,160,224,288,352,416,480
L 8,28
YI \m,48,112,176,240,304,368,432,496
u 29,512
.endm
.macro Kj nm,m,p
.p2align 4
.globl \nm
\nm:
m 2,.L\p\()d
N8 224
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
Km \m
L 8,28
Km \m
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
Km \m
.L\p\()e:
Qc 224
.L\p\()d:
M
.endm
Kj w52_ntt_r8_di_ls64_asm,Kc,52r8
Kj w52_ntt_r8_di_out_ls64_asm,Kd,52ro
Kj w52_ntt_r8_hi_ls64_asm,Ke,52h8
Kj w52_ntt_r8_hi_out_ls64_asm,Kf,52ho
.macro T0
gJ
ho
.endm
.macro T1
gJ
A6 0
ho
.endm
.macro T2
A6 0
gE
Zl
.endm
.macro T3
A7 0,1
gE
G 1,19
YD
R 6,7,8,9
G 6,19
R 4,5,10,11
G 4,19
R 2,3,12,13
G 2,19
R 0,1,14,15
G 0,19
.endm
.macro T4
T2
V4
.endm
.macro T5
T3
V4
.endm
.macro Kq m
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
Kk x30,#-64
D 27,1,19,3
z 26,4
.p2align 4
.L\p\()b:
Ak 28,112
J 20,21,28,\o0
J 22,23,28,\o1
J 24,25,28,\o2
AF 29,30,64
.endm
.macro Z4
BS 27,136
BS 30,144
AF 27,30,64
S 29,28,96
Ak 28,120
.endm
.macro gT m2
Kq \m2
Kq \m2
Kq \m2
Kq \m2
Kq \m2
Kq \m2
Kq \m2
T7s2 \m2
Q 27,27,3520
Q 29,29,3520
.endm
.macro K2 m2
L 8,28
J 20,21,28,64
J 22,23,28,80
J 24,25,28,96
u 28,128
gT \m2
.endm
.macro Z3 m2
K2 \m2
K2 \m2
K2 \m2
K2 \m2
.endm
.macro T7ep p
Ak 30,144
u 29,3584
BS 29,96
Ak 27,136
Ak 16,104
JC 16,1
BS 16,104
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
BS 16,128
.endm
.macro T7t p,m2
Ak 16,128
JC 16,1
g .L\p\()1
Z4
mov x30,#8
.p2align 4
.L\p\()3:
K2 \m2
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
Km \m1
L 8,28
Km \m1
T7t \p,\m2
.endm
.macro YN m1
L 8,28
Km \m1
L 8,28
Km \m1
.endm
.macro T7u nm,m1,m2,p
.p2align 4
.globl \nm
\nm:
T7hu \p,64,80,96
YN \m1
YN \m1
YN \m1
YN \m1
Z4
Z3 \m2
Z3 \m2
T7ep \p
.endm
T7u w52_ntt_r64_lo_ls64_asm,T0,T2,526l
T7u w52_ntt_r64_lo_out_ls64_asm,T0,T4,526o
T7u w52_ntt_r64_di_ls64_asm,T1,T2,526d
T7u w52_ntt_r64_di_out_ls64_asm,T1,T4,526e
T7 w52_ntt_r64_hi_ls64_asm,Ke,T3,526h
T7 w52_ntt_r64_hi_out_ls64_asm,Ke,T5,526i
.macro hA
L 0,27
ie
.endm
.macro YK
O 4,6,1
O 5,7,1
Ku 0,2
Ku 1,3
.endm
.macro hF
O 6,7,1
Ku 4,5
Ao 2,3,22,23
Ao 0,1,24,25
v 0,27
u 27,64
.endm
.macro Kn
hA
YK
A6 6
A6 7
hF
.endm
.macro Ko
hA
A6 4
A6 5
A6 6
A6 7
YK
A6 0
A6 2
A6 6
A6 7
hF
.endm
.macro Kp nm,m,p
.p2align 4
.globl \nm
\nm:
m 1,.L\p\()d
N8 96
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
Qc 96
.L\p\()d:
M
.endm
Kp w52_ntt_leaf8_di_ls64_asm,Kn,52ld
Kp w52_ntt_leaf8_hi_ls64_asm,Ko,52lh
.macro hC
L 8,27
u 27,64
O 8,12,1
O 9,13,1
O 10,14,1
O 11,15,1
.endm
.macro hD
O 12,14,1
O 13,15,1
Ku 8,10
Ku 9,11
.endm
.macro hH
O 14,15,1
Ao 12,13,20,21
Ao 10,11,22,23
Ao 8,9,24,25
.endm
.macro hB
gJ
ie
.endm
.macro hG
O 6,7,1
Ao 4,5,20,21
Ao 2,3,22,23
Ao 0,1,24,25
.endm
.macro L8n
hC
hD
A7 14,15
hH
.endm
.macro L0n
hB
YK
A7 6,7
hG
.endm
.macro L8o
hC
A7 12,13
A7 14,15
hD
A7 8,10
A7 14,15
hH
.endm
.macro L0o
hB
A7 4,5
A7 6,7
YK
A7 0,2
A7 6,7
hG
.endm
.macro YP m8,m0,a,b,c,d,e,f,g,h
\m8
\m0
gz \a,\b,\c,\d,\e,\f,\g,\h
.endm
.macro Na m8,m0
YP \m8,\m0,0,64,128,192,256,320,384,448
YP \m8,\m0,16,80,144,208,272,336,400,464
YP \m8,\m0,32,96,160,224,288,352,416,480
YP \m8,\m0,48,112,176,240,304,368,432,496
u 29,512
.endm
.macro Tm2
A7 0,1
gE
G 1,19
Zl
.endm
.macro T8 nm,m8,m0,m2,p
.p2align 4
.globl \nm
\nm:
T7h \p,0,16,32
Na \m8,\m0
Na \m8,\m0
T7t \p,\m2
.endm
.macro Qb a,b
sub x\b,x\a,x\b
sub x\a,x\b,x\a,lsl #1
.endm
.macro gw a,b
add x\b,x\a,x\b
Qa \a,\b,\a,1
.endm
.macro T2m0
Qb 0,4
Qb 1,5
Qb 2,6
Qb 3,7
A7 0,1
A7 2,3
A7 4,5
Ku 4,6
Ku 5,7
gw 0,2
gw 1,3
R 6,7,22,23
G 6,19
R 4,5,24,25
G 4,19
Qb 2,3
add x2,x2,x19,lsl #1
Kv 0,1
.endm
.macro gS a,b
Na \a,\b
Na \a,\b
Na \a,\b
Na \a,\b
.endm
.macro T8m nm,m8,m0,ma,mb,p
.p2align 4
.globl \nm
\nm:
T7hu \p,0,16,32
gS \m8,\m0
gS \m8,\m0
Z4
u 28,128
gT T2m0
K2 \ma
K2 \mb
K2 \mb
Z3 \ma
T7ep \p
.endm
T8m w58_ntt_leaf64_lo_ls64_asm,L8n,L0n,T2,T2,58l6l
T8m w58_ntt_leaf64_di_ls64_asm,L8n,L0n,T2,Tm2,58l6d
T8 w58_ntt_leaf64_hi_ls64_asm,L8o,L0o,T3,58l6h
.macro BU a,b
umulh x\a,x\b,x\a
.endm
.macro K1 a,b
C \a,\b,\a
.endm
.macro Ks a,b
Ar \a,\a,19,\b
.endm
.macro hI
L 0,17
BU 0,20
BU 1,21
BU 2,22
BU 3,23
BU 4,24
BU 5,25
BU 6,26
BU 7,27
L 8,16
K1 8,20
K1 9,21
K1 10,22
K1 11,23
K1 12,24
K1 13,25
K1 14,26
K1 15,27
Kl Ks
v 0,28
G 28,29
u 16,64
u 17,64
.endm
.macro YM o
J 20,0,20,\o
J 21,1,21,\o
J 22,2,22,\o
J 23,3,23,\o
J 24,4,24,\o
J 25,5,25,\o
J 26,6,26,\o
J 27,7,27,\o
v 0,30
hI
L 20,30
hI
.endm
.macro Z7
Q 30,30,64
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
Kk x30,#-64
AG 7,30,128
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
YM 0
Z7
YM 16
Z7
YM 32
Z7
YM 48
ldr x8,[x30,#64]
JC 8,1
AG 8,30,64
b.eq .L0T
Q 30,30,64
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
Ar \r,16,19,\r
.endm
.macro Kz r
umulh x16,x\r,x30
Ar \r,16,19,\r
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
gu Kw,23,24
L 8,22
T7k2 Kw,25,26
Kl N1
Y1Af Kz
gu Kw,27,28
v 0,22
L 0,20
Zg Kz
Kl N2
v 0,20
L 0,22
Kl N3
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
N8 112
D 19,3,20,0
add x17,x19,x19,lsl #1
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
Qc 112
.L0P:
M
.macro YR a,b,c,d,e,f,g
Ar \a,\b,\c,\a
Am \b,\d,\e
C \f,\d,\g
Ar \f,\b,\c,\f
.endm
.macro YS a,b,c,d,e,f
Ar \a,\b,\c,\a
umulh x\b,x\d,x\e
C \d,\d,\f
Ar \d,\b,\c,\d
.endm
.macro hJ a,c
ld64b x8,[\c]
add \c,\c,#64
Am 16,0,9
C 8,0,8
YR 8,16,19,1,11,9,10
Am 16,2,13
C 10,2,12
YR 10,16,19,3,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
ld64b x8,[\c]
add \c,\c,#64
Am 16,4,9
C 8,4,8
YR 8,16,19,5,11,9,10
Am 16,6,13
C 10,6,12
YR 10,16,19,7,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
.endm
.macro T7r4 a,c
ld64b x8,[\c]
add \c,\c,#64
Am 16,0,9
C 0,0,8
YS 0,16,19,1,11,10
Am 16,2,13
C 2,2,12
YS 2,16,19,3,15,14
ld64b x8,[\c]
add \c,\c,#64
Am 16,4,9
C 4,4,8
YS 4,16,19,5,11,10
Am 16,6,13
C 6,6,12
YS 6,16,19,7,15,14
st64b x0,[\a]
add \a,\a,#64
.endm
.macro N9
L 0,24
v 0,20
u 24,64
u 20,64
hJ x21,x26
hJ x22,x27
T7r4 x23,x28
.endm
.macro YT a,b,c,d,e,f,g
Ar \a,\b,\c,\a
Am \b,\d,\e
madd x\f,x\d,x\g,x\f
Ar \f,\b,\c,\f
.endm
.macro Za a,c
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x0,x29,x8,x0
YT 0,16,19,30,11,1,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x2,x29,x12,x2
YT 2,16,19,30,15,3,14
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x4,x29,x8,x4
YT 4,16,19,30,11,5,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x6,x29,x12,x6
YT 6,16,19,30,15,7,14
.endm
.macro Nc
L 0,21
u 21,64
Ak 30,96
Zg Kz
Za x22,x26
Za x23,x27
Za x24,x28
v 0,20
u 20,64
.endm
.macro hK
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
Qc 112
.L\p\()d:
M
.endm
.p2align 4
.globl _w10_4ary_zpad_dif2_ls64_asm
_w10_4ary_zpad_dif2_ls64_asm:
m 5,.L52zpd
S 9,10,0
N8 112
hK
Ne N9,52zp
.p2align 4
.globl _w10_4ary_oprun_dit2_ls64_asm
_w10_4ary_oprun_dit2_ls64_asm:
m 5,.L52opd
S 9,10,0
Ak 11,16
N8 112
BS 11,96
hK
Ne Nc,52op
.macro Nf a,b
umulh x\a,x\b,x22
.endm
.macro Ng a,b
C \b,\b,21
.endm
.macro im d
L 8,20
u 20,64
Kl Nf
Kl Ng
Kl Ks
v 0,\d
AF \d,\d,64
.endm
.p2align 4
.globl w52_pw_mul_shoup_fan4_ls64_asm
w52_pw_mul_shoup_fan4_ls64_asm:
m 5,.L0L
N8 112
D 20,0,23,1
D 24,2,25,3
D 26,4,27,5
D 19,6,28,7
JC 27,4
i .L0N
.p2align 4
.L0H:
U8 23
U8 24
U8 25
U8 26
JC 27,4
c .L0H
.L0N:
f 27,27,4
b.eq .L0M
.L0G:
U8 23
JC 27,1
g .L0G
.L0M:
Qc 112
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
y 5,3,2
m 5,.Le
.Lg:
gp
gp
N 5,.Lg
.Le:
gO
m 5,.Lm
.Lo:
l 6,9,8
Zf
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
y 5,11,2
adds xzr,xzr,xzr
m 5,.Lz
.LB:
gW
gW
u 4,4
Nb 5
U 5,.LB
.Lz:
and x5,x11,#3
m 5,.LC
.LD:
V3 6,8
l 13,12,8
Jh 6,13
Zf
u 4,1
Nb 5
U 5,.LD
.LC:
b.cc .Lt
.LF:
gV
b.cs .LF
b .Lt
.L0:
r 4,0
.LM:
gV
b.cs .LM
.Lt:
G 10,11
b .Lv
.Lw:
V1
r 6,-1
.LP:
l 7,8,8
Kk x6,x7
N 5,.LP
cmn x6,#1
g .LQ
V1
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
y 5,3,2
cmp xzr,xzr
m 5,.LU
.LW:
gY
gY
Nb 5
U 5,.LW
.LU:
gO
m 5,.LX
.LZ:
l 6,9,8
l 13,10,8
gX
U 5,.LZ
.LX:
b.cs .Lu
r 4,0
.L17:
H 4,3
c .Lu
go
b.cc .L17
.Lu:
V1
r 6,-1
.L18:
l 7,8,8
Kk x6,x7
N 5,.L18
cmn x6,#1
g .L19
V1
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
Nb 4
j 6,0,4,3,7,1
H 6,7
b.hi .Lf
i .L0J
b .L0I
.Lf:
h 15,3
c .L3
D 8,0,9,1
y 5,3,2
cmp xzr,xzr
m 5,.L1D
.L1E:
gr
gr
Nb 5
U 5,.L1E
.L1D:
gO
m 5,.L1F
.L1C:
V3 6,8
l 13,9,8
gX
U 5,.L1C
.L1F:
b.cs .Lq
z 4,3
.L1G:
H 4,2
c .Lq
go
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
.macro K5u a,b,c,d
smulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro Kk0 a,b,c,d
umulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro Lpt4 a,b,c,d
J \a,\b,\c,\d
.endm
.macro n a,b
ld64b x\a,[x\b]
.endm
.macro Nh a,b,c
orr x\a,x\b,x\c
.endm
.macro Yg a,c,e,f=x11
sub x10,x10,\a
ldp x12,x13,[\c,#\e]
K5u 14,10,13,12
msub x10,x14,\f,x10
.endm
.macro p a,c,e,f,g=x11
add x10,x10,\g,lsl #1
sub x10,x10,\a
ldp x12,x13,[\e,#\f]
Kk0 14,10,13,12
msub x10,x14,\g,x10
subs x14,x10,\g
csel \c,x14,x10,hs
.endm
.p2align 4
.globl _w12_b1_p2_nondiv_asm
_w12_b1_p2_nondiv_asm:
ldp x1,x2,[x0,#0];ldp x3,x4,[x0,#16]
Lpt4 5,6,0,32
AM 3,3,4
AM 3,3,5
AM 1,1,3
AM 2,2,3
AM 6,6,3
Nh 1,1,2
Nh 1,1,6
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
.macro Zh
Ki 29,30,-64
q 22,23,16
q 24,25,32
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
.macro hM
Z1 29,0x580
.endm
.macro Zj
j3
.endm
.macro x
add x23,x21,#0x0A00
.endm
.macro hN
o 24,25,32
o 22,23,16
.endm
.macro t
ld64b x8,[x17]
.endm
.macro ii
BQ 8,9,10
BQ 2,3,11
e 5,8,2,5
e 5,9,3,5
.endm
.macro Zk
subs x0,xzr,x0
sbc x1,xzr,x1
.endm
.macro hO
n 0,17
G 17,17,64
gB
.endm
.macro hP
M 9,5,6
Kh 9,9,8
M 10,7,6
Kh 10,10,8
.endm
.macro hQ
ldr x0,[x8],#104
O 0,24
j 24,0,24,gt
f 7,7,1
.endm
.macro hR
o 28,30,32
o 21,22,16
Nd 19,20,64
.endm
.macro z
hN
ldp x29,x30,[sp],#64
.endm
.macro s
G 6,6,1
.endm
.macro YV
V3 8,10
V3 2,11
e 5,8,2,5
.endm
.macro hS
M 10,8,9
h 11,8,9
.endm
.Lw48_div128_rnd:
P 3,.LG
U 4,0,63
O 4,1
E .LG
U 7,0,63
AM 5,0,7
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
Zk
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
As 4,3
C 5,72
g 5,5,4
A 1,.LI
As 4,1
C 6,66
hn
.L2f:
A 1,.L1L
hr
F .LE
Az 6,2,5
L 6,1024
b.lo .LE
As 4,2
C 6,8
hn
.L1L:
As 4,2
C 5,8
p 5,5,4
A4 .L24
.LI:
L 5,64
F .L29
gH
Az 2,2,5
Ap 4,3,6
k 2,2,4
gU
k 0,0,4
P 2,.L9
C 0,1
b .LH
.L29:
Q 5,5,64
Az 2,3,5
Az 0,1,5
b .L9
.L24:
P 1,.LE
tst x0,#0xC000000000000000
b.eq .L9
y 0,0,2
y 2,2,2
b .L9
.LE:
hr
F .L2b
gH
gU
k 0,0,4
hv
.L2b:
Q 6,5,64
Az 0,1,6
hv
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
.L0k:
C 16,0
.L3l:
H 3,19,16,7
H 14,1,16,7
I 4,5,3,0
I 6,7,3,16
I 8,9,3,32
.macro K4 d,a,b,c
I 11,12,10,\a
M \d,4,11
c \d,5,12,\d
I 11,12,10,\b
c \d,6,11,\d
c \d,7,12,\d
I 11,12,10,\c
c \d,8,11,\d
c \d,9,12,\d
.endm
D 10,0
.L2F:
hT
K4 13,192,208,224
K4 15,288,304,320
iW
hT
L 2,6
b.eq .L3a
AF 10,10,192
I 4,5,3,48
I 6,7,3,64
I 8,9,3,80
.L3i:
i1
K4 13,240,256,272
K4 15,336,352,368
iW
i1
.L3a:
G 16,16,1
O 16,2
B .L3l
ret
.p2align 4
.L0i:
As 4,24
C 17,34
p 17,17,4
N5 17,17
x
v
w
u
hZ
Z 0,24
G 10,24,128
Z 0,10
YZ
YZ
YZ
YZ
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
iI
A 6,.L15
.L3d:
Z0
E .L3d
.L15:
tbz x15,#0,.L0x
YV
.L0x:
hq
L 9,1
C 4,1
j 9,9,4,ge
Kh 5,5,9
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
y 6,14,1
A 6,.L14
.L2O:
Z0
E .L2O
.L14:
tbz x14,#0,.L0o
YV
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
Ki 29,30,-48
V 27,28,16
BS 26,32
v
w
u
C 27,1
C 28,0
.L0F:
L 27,6
F .L5
H 16,24,27,7
Q 17,27,1
.L3g:
cmp x17,#1
B .L3v
add x13,x16,x17,lsl #3
J 4,5,13,-8
K3 6,5,2048,12
K3 7,4,2048,12
gN
P 8,.L3w
subs x17,x17,#2
F .L3g
b .L2H
.L3w:
asr x6,x6,#24
P 6,.L03
Q 17,17,1
mov x5,x4
asr x6,x7,#24
b .L03
.L3v:
cmp x17,#0
B .L2H
N 5,16,17
Zm
A 6,.L2H
.L03:
Qa 5,5,6,24
d 5,16,17
D 26,6
hj
i5
e 5,26,13,5
Z 0,29
A 17,.L0C
H 30,24,17,7
cmp x17,#2
A4 .L3o
n 0,16
i5
Z 0,16
.L0C:
iS
.L3o:
B1 0,1,16
B1 8,9,30
e 0,26,8,0
e 1,26,9,1
K6 0,1,16
iS
.L2H:
Q 17,27,1
N 5,16,17
N 6,25,17
N 7,25,27
hX
L 6,0
A4 .L2u
add x9,x6,x6,lsl #1
asr x9,x9,#2
O 8,9
F .L2P
.L2u:
i 5,6,25,96
i 7,8,25,112
hj
n 8,30
Z 8,29
Z 0,30
G 28,28,1
L 28,80
F .L5
I 5,6,25,96
I 7,8,25,112
L 8,0
A4 .L5
L 6,0
A4 .L5
hP
d 8,25,17
d 10,25,27
A 17,.L1T
Q 30,16,128
cmp x17,#2
A4 .L2K
i 5,9,25,96
mov x26,x10
n 0,16
n 8,30
Z 8,16
Z 0,30
str xzr,[x30,x17,lsl #3]
I 5,9,25,96
mov x10,x26
b .L1T
.L2K:
B1 0,1,16
B1 2,3,30
K6 2,3,16
K6 0,1,30
str xzr,[x30,x17,lsl #3]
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
Kg 1,9
y 1,1,24
P 1,.L0w
a 9,9,40
.L1r:
iJ
h 11,9,3
hk
E .L1r
b .L0v
.L0w:
iJ
M 11,9,3
U 11,11,24
hk
E .L0w
.L0v:
L 10,0
A4 .L5
L 27,1
Q 4,27,1
j 27,4,27,gt
b .L0F
.L2P:
G 27,27,1
b .L0F
.L5:
D 0,28
Ak 26,32
S 27,28,16
Nd 29,30,48
ret
.p2align 4
.L0j:
Ki 29,30,-48
q 22,23,16
q 24,25,32
hg
P 1,.L00
D 0,20
Zj
D 1,22
C 2,6
bl .L0k
x
T6
.L2Z:
YW
H 16,25,25,1
a 16,16,1
C 30,0
.L2y:
H 17,22,30,7
hz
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
A4 .L2y
G 25,25,1
L 25,6
B .L2Z
b .L0V
.L00:
x
T6
D 16,23
.L1y:
YW
C 30,0
.L1u:
O 30,25
b.eq .L1t
H 17,19,30,7
hz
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
hN
Nd 29,30,48
ret
.p2align 4
.L25:
Zh
x
B1 0,1,23
r 2,23,104
M 3,4,1
T 5,0,3
T 6,5,3
T 6,6,2
K6 6,5,23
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
K6 2,0,8
G 8,8,96
gI
B .L3k
w
u
r 27,25,136
BA 10,6,27
y 11,10,30
P 11,.LA
L 10,16
B .LA
v
AG 10,25,0
BA 11,5,27
a 12,11,24
Kh 12,12,10
AG 12,24,128
r 0,23,104
Kt 0
a 0,0,24
e 0,11,12,0
U 13,0,24
L 13,16
B .LA
AG 13,25,8
G 8,23,192
G 9,24,256
C 7,10
.L2B:
gP 0,1,8,96
Kt 0
a 2,0,24
Kh 2,2,10
Kt 1
a 1,1,24
e 1,0,12,1
Kh 3,1,13
BO 2,3,9,128
f 7,7,1
E .L2B
Zn
.LA:
C 24,0
C 7,12
D 8,23
.L3b:
hQ
E .L3b
b .L2
.p2align 4
.L26:
Zh
x
Kx 8,21,2
AF 9,8,0x500
D 10,23
C 7,72
L 3,3
E .L0z
.L3h:
iN
H 0,2,0,1
H 1,3,1,1
BO 0,1,10,16
f 7,7,1
E .L3h
b .L2t
.L0z:
iN
H 0,0,2,1
H 1,1,3,1
BO 0,1,10,16
f 7,7,1
E .L0z
.L2t:
C 24,0
C 7,12
D 8,23
.L2n:
hQ
E .L2n
b .L2
.p2align 4
.L1:
Zh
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
hg
A 1,.L0W
D 22,19
x
y 26,4,17
P 26,.Lk
b .L804_d64
.L0W:
r 20,0,184
y 26,4,13
G 0,20,1152
Zj
D 1,22
C 2,12
bl .L0k
x
P 26,.Lk
Ki 20,28,-32
BS 22,16
T6
C 16,0
.L2p:
YW
I 20,28,29,64
I 29,30,29,80
Ak 17,16
C 26,0
lsl x22,x25,#3
A 25,.L3s
.L2E:
i0
H 14,16,26,3
Aq 13,23,14
ih 22
Aq 27,9,22
iZ
Aq 8,9,22
AF 17,17,128
AF 22,22,96
G 26,26,1
O 26,25
B .L2E
.L3s:
i0
H 14,16,25,3
ih 14
iZ
gA
gG
B .L2p
Ak 22,16
Nd 20,28,32
b .L7
.L804_d64:
Ki 20,28,-32
BS 21,16
T6
D 16,23
.L1s:
YW
I 20,22,29,64
I 28,30,29,80
C 26,0
D 29,16
H 21,23,25,3
.L1v:
O 26,25
b.eq .L13
H 17,19,26,7
gx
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
G 26,26,1
b .L1v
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
gA
gG
B .L1s
Ak 21,16
Nd 20,28,32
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
As 4,11
C 5,72
g 14,5,4
b .L8
.LY:
A 10,.L0c
As 4,10
C 5,8
p 14,5,4
N5 14,14
b .L8
.L0c:
C 14,0
.L8:
C 15,64
g 15,15,14
T6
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
ic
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
iC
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
Az 0,0,14
Ap 3,1,15
k 0,0,3
Az 7,7,14
Ap 3,8,15
k 7,7,3
Az 9,9,14
Ap 3,10,15
k 9,9,3
b .Lp
.LV:
Q 3,14,64
BA 0,1,3
BA 7,8,3
BA 9,10,3
.Lp:
H 11,16,26,3
H 12,26,26,1
a 12,12,5
H 12,12,25,3
Aq 9,23,11
Aq 9,23,12
Kx 13,21,2
Aq 0,13,11
Aq 0,13,12
AF 13,13,0x500
Aq 7,13,11
Aq 7,13,12
O 25,26
E .L1b
O 9,24
j 24,9,24,gt
.L1b:
G 26,26,1
O 26,25
A4 .L1H
gG
B .L1A
.L7:
L 28,2
E .L2
Ak 0,56
P 0,.L2
Z1 0,0x400
r 0,0,144
P 0,.L2
C 22,0
.L2G:
D 25,22
C 8,104
M 9,22,8
T 11,23,9
ldr x6,[x11],#104
G 7,22,1
.L39:
ldr x10,[x11],#104
O 10,6
F .L2V
D 6,10
D 25,7
.L2V:
gI
B .L39
O 25,22
b.eq .L2l
H 16,19,22,7
H 17,19,25,7
hV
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
As 4,24
C 27,34
p 27,27,4
N5 27,27
v
w
u
gy
hZ
D 10,24
C 11,24
.L1n:
YY
YY
YY
YY
f 11,11,4
E .L1n
C 26,0
D 12,23
D 13,24
.L2r:
C 15,0
D 16,24
.L3f:
O 15,26
F .L2A
N 5,12,15
Kt 5
a 5,5,24
A 15,.L0D
iI
A 6,.L2U
.L2J:
Z0
E .L2J
.L2U:
tbz x15,#0,.L0D
YV
.L0D:
hq
Kh 5,5,9
d 5,13,15
G 16,16,128
G 15,15,1
b .L3f
.L2A:
N 5,12,26
Kt 5
a 5,5,24
A 26,.L0m
D 10,29
D 11,13
y 6,26,1
A 6,.L2j
.L21:
Z0
E .L21
.L2j:
tbz x26,#0,.L0m
YV
.L0m:
U 5,5,24
L 5,16
B .LN
d 5,25,26
G 12,12,96
G 13,13,128
gC
B .L2r
Zn
.LN:
Ki 19,20,-64
q 21,22,16
q 28,30,32
v
w
u
hM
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
iR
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
iR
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
Q 22,26,1
.L06:
N 5,20,22
Zm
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
gI
B .L04
Qa 5,5,6,24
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
hR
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
gC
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
As 5,4
C 27,34
p 27,27,5
N5 27,27
gy
A 27,.LR
C 6,0
C 7,1
.L09:
N 5,25,6
Kt 5
L 5,1
j 5,5,7,ge
d 5,25,6
s
L 6,12
B .L09
.LR:
hR
Zn
.p2align 4
.L4:
Kg 0,6
y 0,0,24
P 0,.L01
.L02:
D 20,6
Qa 5,5,6,24
d 5,25,26
iX
n 0,16
hW
gB
G 17,17,64
n 0,16
hU
Z 0,16
A 26,.L0u
H 17,22,26,7
cmp x26,#2
A4 .L0Z
n 0,25
hW
Z 0,25
L 26,8
A4 .L0u
iY
e 0,20,2,0
e 1,20,3,1
i 0,1,25,64
.L0u:
ret
.L0Z:
B1 0,1,25
B1 8,9,17
e 0,20,8,0
e 1,20,9,1
K6 0,1,25
ret
.L01:
AG 24,23,152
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
Q 17,17,64
i8
Q 16,16,64
Z 8,16
G 16,16,128
gB
G 17,17,64
C 10,20
b .L0A
.L2D:
C 10,24
.L0A:
hO
f 10,10,1
E .L0A
A 3,.L2h
D 16,4
D 17,5
D 10,3
.L3c:
hO
f 10,10,1
E .L3c
.L2h:
ret
.p2align 4
.globl w48_hnf_lll12_ls64_asm
w48_hnf_lll12_ls64_asm:
Ki 29,30,-96
q 19,20,16
q 21,22,32
q 23,24,48
q 25,26,64
q 27,28,80
D 19,0
D 20,1
D 21,2
Kx 5,21,1
G 5,5,1024
AG 20,5,184
G 6,20,1152
r 7,6,8
P 7,.L8d_nd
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
AM 8,8,7
C 10,12
M 10,10,7
AM 10,10,26
k 8,8,10
Q 6,6,1152
C 9,12
.L1e:
ldr x11,[x6],#104
AM 11,11,7
k 8,8,11
f 9,9,1
E .L1e
L 8,0
cset x8,eq
b .L1f
.L8d_nd:
C 8,0
.L1f:
AG 8,5,160
P 3,.L27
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
Aq 5,19,7
s
L 6,12
B .L2z
B1 8,9,29
I 10,11,29,16
C 12,0
C 13,1
C 14,1
a 14,14,50
.L2T:
U 16,9,63
AM 5,8,16
AM 6,9,16
p 5,5,16
sbc x6,x6,x16
U 17,11,63
AM 7,10,17
AM 15,11,17
p 7,7,17
sbc x15,x15,x17
k 22,6,15
P 22,.L2a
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
As 22,6
C 23,66
g 22,23,22
L 22,64
F .L0p
C 23,64
g 23,23,22
Az 24,5,22
Ap 25,6,23
k 24,24,25
Az 25,7,22
Ap 26,15,23
k 25,25,26
A 25,.L23
udiv x26,x24,x25
b .L6
.L23:
y 24,5,32
a 25,6,32
k 24,24,25
udiv x26,x24,x7
a 26,26,32
P 26,.L6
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
AM 22,16,17
A 22,.L1N
sub x26,xzr,x26
.L1N:
M 22,26,10
Am 23,26,10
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
gM
A 0,.L0r
e 22,0,24,22
e 23,0,25,23
b .L2o
.L0r:
K6 22,23,19
i 24,25,19,128
M 4,22,25
h 5,22,25
M 6,23,24
h 7,23,24
p 4,4,6
sbc x5,x5,x7
y 28,5,63
B1 26,27,29
C 14,2
.L2Y:
a 15,14,4
T 15,29,15
B1 8,9,15
M 0,8,25
Am 1,8,25
U 4,25,63
Kk x4,x8
g 1,1,4
c 1,9,25,1
A 28,.L1Y
Zk
.L1Y:
hd
D 16,0
M 0,8,23
Am 1,8,23
U 4,23,63
Kk x4,x8
g 1,1,4
c 1,9,23,1
P 28,.L1Z
Zk
.L1Z:
hd
D 17,0
e 8,16,22,8
e 8,17,24,8
M 9,16,23
c 9,17,25,9
neg x9,x9
a 15,14,7
T 15,19,15
K6 8,9,15
G 14,14,1
L 14,12
B .L2Y
C 28,10
.L20:
C 4,0
C 5,0
.L2s:
H 6,19,5,7
C 7,6
.L2S:
ldr x8,[x6],#8
L 8,0
cneg x8,x8,lt
O 8,4
j 4,8,4,gt
f 7,7,1
E .L2S
gK
B .L2s
A 4,.L0s
As 5,4
gH
L 6,14
A4 .L0s
f 22,6,21
N5 22,22
C 23,8
L 6,21
N5 23,23
Z1 14,0x600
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
gK
B .L2C
AF 15,21,0x0A00
C 24,0
C 5,0
.L2X:
H 6,14,5,6
I 0,1,6,0
I 2,3,6,16
I 4,10,6,32
H 16,5,5,1
a 16,16,1
C 7,0
.L3e:
H 8,14,7,6
I 11,12,8,0
M 13,0,11
c 13,1,12,13
I 11,12,8,16
c 13,2,11,13
c 13,3,12,13
I 11,12,8,32
c 13,4,11,13
c 13,10,12,13
T 8,16,7
d 13,15,8
H 9,7,7,1
a 9,9,1
T 9,9,5
d 13,15,9
O 5,7
E .L2W
gA
.L2W:
G 7,7,1
O 7,5
A4 .L3e
gK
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
Zj
v
w
u
r 0,25,160
A 0,.L0X
C 15,0
.L0Y:
H 14,19,15,7
iO
a 2,2,10
a 3,3,10
i 2,3,16,0
G 15,15,1
L 15,6
B .L0Y
.L0X:
Z1 28,0x500
C 26,6
.L2q:
H 14,19,26,7
C 15,0
.L2N:
iO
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
Az 0,0,27
Ap 7,1,6
k 0,0,7
Kt 1
.L2R:
A 15,.L1S
iV
.L2I:
N 8,16,6
N 9,28,6
N 10,7,6
M 11,8,9
Am 12,8,9
U 13,8,63
Kk x13,x9
g 12,12,13
c 12,8,10,12
extr x11,x12,x11,#24
U 12,12,24
p 0,0,11
sbc x1,x1,x12
s
O 6,15
B .L2I
.L1S:
d 0,28,15
G 7,28,64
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
iV
.L2L:
N 9,16,6
N 10,25,6
M 9,9,10
U 9,9,24
hS
N 12,28,6
N 13,7,6
p 12,12,10
sbc x13,x13,x11
d 12,28,6
d 13,7,6
s
O 6,15
B .L2L
.L0E:
f 15,15,1
F .L3j
gC
B .L2q
.L27:
C 27,0
C 28,2
hu
AG 3,23,144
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
hu
AG 20,23,184
.L1O:
D 29,27
str xzr,[x23,#152]
C 9,60
L 28,2
E .Ll
r 10,23,144
P 10,.Ll
C 9,48
.Ll:
AG 9,23,176
C 24,1
G 25,22,128
.Ly:
L 24,12
F .L1M
Q 26,24,1
gL
A 6,.L2e
bl .L4
N 5,25,26
.L2e:
iE
ldr x9,[x23,#176]
M 9,6,9
U 9,9,6
O 8,9
B .L1V
f 26,26,1
B .Lh
.LK:
cmp x26,#3
B .LK2
H 13,25,26,3
J 4,5,13,-24
J 2,3,13,-8
Kg 6,3
Kg 7,2
Kg 9,5
Kg 10,4
Nh 8,6,7
Nh 11,9,10
Nh 8,8,11
y 8,8,24
P 8,.L3x
f 26,26,4
F .LK
b .Lh
.L3x:
gN
P 8,.L3q
Q 26,26,2
mov x6,x9
mov x7,x10
b .L1x
.L3q:
mov x5,x3
mov x4,x2
b .L1x
.LK2:
L 26,1
B .L1w
H 13,25,26,3
J 4,5,13,-8
Kg 6,5
Kg 7,4
gN
P 8,.L1x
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
Q 26,26,1
D 5,4
U 6,7,24
bl .L4
f 26,26,1
F .LK
b .Lh
.L1w:
gL
A 6,.Lh
bl .L4
.Lh:
G 24,24,1
G 25,25,128
b .Ly
.L1V:
hY
G 27,27,1
L 27,650
F .Ld
hl
A4 .L0y
iQ
A 26,.L2i
hy
A4 .L1o
ha
.L1o:
i9
.L2i:
d 9,25,26
mov x13,#11
subs x13,x13,x24
A4 .Lc
iM
ib
P 0,.L1q
a 9,9,40
adr x0,.L3r
add x12,x13,x13,lsl #1
Qa 0,0,12,3
br x0
.L1p:
.rept 10
gD
h 3,9,2
gF
.endr
.L3r:
b .Lc
.L1q:
adr x0,.L3u
lsl x12,x13,#3
sub x12,x12,x13
Qa 0,0,12,2
br x0
.L2m:
.rept 10
iG
.endr
.L3u:
.Lc:
ldr x5,[x23,#168]
O 10,5
B .L0y
g 4,27,29
tst x4,#255
E .L1U
.L0y:
bl .L1
.L1U:
L 24,1
A4 .Ly
Q 24,24,1
Q 25,25,128
b .Ly
.L1M:
f 28,28,1
b.eq .Lx
g 4,27,29
r 5,23,144
P 5,.L22
A 4,.Lx
b .L1Q
.L22:
L 4,16
B .Lx
.L1Q:
bl .L1
b .L1O
.Lx:
r 4,23,144
P 4,.Ld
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
Q 26,24,1
.L1j:
gL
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
he
T 8,8,7
G 10,10,1
O 10,24
B .L1J
C 26,0
.L1K:
N 6,23,26
a 9,6,7
g 9,9,6
U 9,9,7
O 8,9
B .L0d
N 5,25,26
he
g 8,8,7
G 26,26,1
O 26,24
B .L1K
G 24,24,1
b .L8d_lp
.L0d:
D 29,26
.L1l:
Q 26,24,1
H 25,22,24,7
N 5,25,26
iE
hY
hl
A4 .L1g
iQ
A 26,.L1m
hy
A4 .L0e
ha
.L0e:
i9
.L1m:
d 9,25,26
G 12,24,1
L 12,12
F .Lr
iM
C 13,12
g 13,13,12
ib
P 0,.Ls
a 9,9,40
.L0f:
gD
h 3,9,2
gF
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
Nd 29,30,96
ret
