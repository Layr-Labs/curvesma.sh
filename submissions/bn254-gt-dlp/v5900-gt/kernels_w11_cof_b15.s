.arch armv8.7-a+ls64
.text
.macro V a,b
st64b x\a,[x\b]
.endm
.macro Ki a,b,c,d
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
.macro AM a,b,c
str x\a,[x\b,#\c]
.endm
.macro B1 a,b
ldr x\a,[sp,#\b]
.endm
.macro F a
b.ge \a
.endm
.macro Z a,b
cbnz x\a,\b
.endm
.macro Ar a,b,c
str x\a,[x\b,x\c]
.endm
.macro Kg a,b
csel x\a,x\b,xzr,gt
.endm
.macro K1 a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro BA a,b,c
asr x\a,x\b,x\c
.endm
.macro Ap a,b,c
lsl x\a,x\b,x\c
.endm
.macro Kt a,b,c,d
stp x\a,x\b,[x\c],#\d
.endm
.macro Kh a,b,c
ldp x\a,x\b,[x\c]
.endm
.macro K2 a,b
str x\a,[sp,#\b]
.endm
.macro Am a,b,c
eor x\a,x\b,x\c
.endm
.macro Az a,b,c
lsr x\a,x\b,x\c
.endm
.macro Aq a,b
clz x\a,x\b
.endm
.macro AF a
b.le \a
.endm
.macro BO a,b,c
sdiv x\a,x\b,x\c
.endm
.macro Ku a,b,c
ldp x\a,x\b,[sp],#\c
.endm
.macro Z3
Qa
J 6,7,8,9
J 4,5,10,11
J 2,3,12,13
J 0,1,14,15
.endm
.macro hI
n 0,16
t
V 8,16
V 0,17
G 16,16,64
G 17,17,64
n 0,16
t
V 8,16
V 0,17
.endm
.macro hJ
t
M 27,0,8
c 27,1,9,27
c 27,2,10,27
c 27,3,11,27
c 27,4,12,27
c 27,5,13,27
M 8,6,14
c 8,7,15,8
I 11,12,17,64
c 8,20,11,8
.endm
.macro hK
t
e 0,20,8,0
e 1,20,9,1
e 2,20,10,2
e 3,20,11,3
e 4,20,12,4
e 5,20,13,5
e 6,20,14,6
e 7,20,15,7
.endm
.macro Z4
Ki 6,5,2048,12
U 6,6,24
.endm
.macro hL
M 8,5,5
U 8,8,24
M 8,8,6
U 8,8,24
T 8,7,8
.endm
.macro hg
i 5,9,23,96
AM 10,23,112
Q 17,25,128
n 0,25
n 8,17
V 8,25
V 0,17
L 26,8
.endm
.macro hj
t
M 15,0,8
c 15,1,9,15
c 15,2,10,15
c 15,3,11,15
c 15,4,12,15
c 15,5,13,15
.endm
.macro Zg
Kh 0,1,14
h 2,5,1
g 2,0,2
.endm
.macro hn
M 9,3,5
h 10,3,5
m 7,7,9
l 8,8,10
M 9,4,6
h 10,4,6
m 7,7,9
l 8,8,10
.endm
.macro ho
n 8,30
e 0,26,8,0
e 1,26,9,1
e 2,26,10,2
e 3,26,11,3
e 4,26,12,4
.endm
.macro hq
M 7,3,5
h 8,3,5
m 0,0,7
l 1,1,8
M 7,4,6
h 8,4,6
m 0,0,7
l 1,1,8
.endm
.macro Zh
J 0,4,20,21
G 0,19
J 1,5,20,21
.endm
.macro Zj
T 3,1,3
Kt 3,2,14,128
.endm
.macro hr
C 0,1
a 0,0,26
O 6,0
j 6,0,6,gt
neg x0,x0
O 6,0
j 6,0,6,lt
.endm
.macro hu
n 0,17
G 17,17,128
t
T 8,0,8
T 9,1,9
T 10,2,10
T 11,3,11
.endm
.macro hv
str xzr,[x17,x26,lsl #3]
I 5,9,23,96
ldr x10,[x23,#112]
.endm
.macro Zk
G 16,16,96
G 25,25,1
L 25,12
.endm
.macro YM
G 10,10,128
V 0,10
.endm
.macro YI
H 29,19,25,7
n 0,29
.endm
.macro hM
i 5,6,23,96
i 7,8,23,112
H 16,19,24,7
H 17,19,26,7
hI
.endm
.macro hN
C 13,12
g 13,13,12
a 5,5,40
Ki 0,9,2048,12
R 0,0,24
.endm
.macro hO
gy
C 0,0
C 1,0
C 2,0
C 3,0
C 4,0
C 5,0
C 6,0
C 7,0
.endm
.macro YK
V 0,10
G 10,10,64
.endm
.macro hP
I 0,1,25,64
I 2,3,17,64
i 2,3,25,64
i 0,1,17,64
.endm
.macro N8
C 24,0
C 25,0
.endm
.macro Z6
D 0,27
o 26,27,48
z
ret
.endm
.macro Z7
O 13,24
j 24,13,24,gt
.endm
.macro Za
V 0,16
G 16,16,64
.endm
.macro hQ
D 2,26
D 3,27
bl .Lw48_div128_rnd
.endm
.macro hR
M 7,5,5
U 7,7,24
M 7,7,6
U 7,7,24
.endm
.macro hS
Ki 0,21,1,12
G 0,0,1024
r 1,0,160
.endm
.macro Zc
G 26,26,1
L 26,12
.endm
.macro hT
H 29,19,27,7
H 30,19,17,7
n 0,29
.endm
.macro hU
T 11,2,11
Kt 11,3,13,128
f 0,0,1
.endm
.macro Zf
Az 0,0,5
Ap 4,1,6
.endm
.macro hV
I 5,6,23,96
I 7,8,23,112
L 8,0
.endm
.macro hW
g 6,6,4
O 6,5
j 5,6,5,gt
b .LI
.endm
.macro hX
J 0,4,20,21
J 1,5,20,21
Z3
.endm
.macro hY
U 4,5,24
d 4,29,15
N 9,25,15
.endm
.macro hZ
Aq 4,1
C 5,66
g 5,5,4
L 5,64
.endm
.macro ha
Ki 22,21,1,12
A6 22,22,0x600
.endm
.macro hd
Ki 23,21,1,12
A6 23,23,0x400
.endm
.macro he
udiv x0,x0,x2
Ap 0,0,5
b .LH
.endm
.macro hy
hF
p 0,0,10
sbc x1,x1,x11
s
.endm
.macro hz
d 9,25,26
G 12,24,1
L 12,12
.endm
.macro i1
R 4,0,24
a 5,1,40
k 4,4,5
.endm
.macro Zl
C 6,64
g 6,6,5
.endm
.macro Zm
G 7,7,1
L 7,12
.endm
.macro Zn
L 0,27
u 27,64
.endm
.macro YN
K4u
f 6,6,1
.endm
.macro i6
C 3,0
bl .Lw48_div128_rnd
.endm
.macro i7
D 10,29
D 11,16
R 6,15,1
.endm
.macro i8
Kh 1,2,13
h 3,5,2
g 3,1,3
.endm
.macro i9
G 14,25,128
H 14,14,26,3
.endm
.macro gA
G 5,5,1
L 5,6
.endm
.macro iA
Kt 13,15,14,16
f 17,17,1
.endm
.macro iB
AG 0,1,8,16
AG 2,3,9,16
.endm
.macro iC
H 16,22,15,7
I 2,3,14,0
.endm
.macro iD
hB
d 8,23,26
d 10,23,24
.endm
.macro iE
a 0,5,24
U 1,5,40
C 6,0
.endm
.macro gB
N 5,25,26
Z4
.endm
.macro i2
N 6,23,26
N 7,23,24
hL
.endm
.macro i5
Zg
M 3,9,2
U 3,3,24
Zj
.endm
.macro Ak a,b
A7 \a
A7 \b
.endm
.macro As a,b,c
Ki \a,\b,\c,12
.endm
.macro Kk a
BA \a,\a,27
.endm
.macro K3 a,b
and \a,\a,\b
.endm
.macro Ao a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro y a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro S a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro P a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro YP a,b,c
smulh x\a,x\b,x\c
.endm
.macro C a,b,c
mul x\a,x\b,x\c
.endm
.macro d a,b,p
ldp x\a,x\b,[x\p],#16
.endm
.macro A6 a,b,i
add x\a,x\b,#\i
.endm
.macro Q a,b,i
sub x\a,x\b,#\i
.endm
.macro gG a,p,i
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
y \a,\b,\p,\o
.endm
.macro Ye a,b,o
S \a,\b,\o
.endm
.macro Yf a,b,o
P \a,\b,\o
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
P \a,\e,\f
.endm
.macro Jh a,e
adcs x\a,x\a,x\e
.endm
.macro J5 a,e,f,g
y \a,\e,\f,\g
.endm
.macro u a,e
add x\a,x\a,#\e
.endm
.macro JC a,e
subs x\a,x\a,#\e
.endm
.macro q a,e,f,g,i
y \a,\e,\a,\f
y \g,\i,\g,\f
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
.macro YT
stp x6,x7,[x8],#16
.endm
.macro gH
sbcs x6,x6,x13
sbcs x7,x7,x14
YT
.endm
.macro m a,e
cbz x\a,\e
.endm
.macro Kq a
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
.macro gw
str x6,[x0,x4,lsl #3]
u 4,1
.endm
.macro gC
H 4,3
b.hs .L0
gG 6,0,4
adds x6,x6,#1
gw
.endm
.macro AG a,e,f,g
ldp x\a,x\e,[x\f],#\g
.endm
.macro h a,e
cmp x\a,#\e
.endm
.macro gI
gG 6,0,4
JC 6,1
gw
.endm
.macro gD
w 6,7,8
AG 13,14,12,16
Jh 6,13
Jh 7,14
YT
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
.macro ih a,e
orr x\a,x\a,x\e
.endm
.macro YV
str x6,[x8],#8
.endm
.macro gE
sbcs x6,x6,x13
YV
Kq 5
.endm
.macro M
ret
.endm
.macro R a,e,f
lsr x\a,x\e,#\f
.endm
.macro gJ
AG 6,7,9,16
YT
.endm
.macro gF
AG 6,7,9,16
AG 13,14,10,16
gH
.endm
.macro Nb a,e
ldr x\a,[x\e]
.endm
.macro gK
w 6,7,8
AG 13,14,9,16
gH
.endm
.macro Na
D 8,0,5,3
.endm
.macro YW m
\m 0
\m 1
\m 2
\m 3
\m 4
\m 5
\m 6
\m 7
.endm
.macro gL m,a,b
\m 0,\a,\b
\m 1,\a,\b
\m 2,\a,\b
\m 3,\a,\b
\m 4,\a,\b
\m 5,\a,\b
\m 6,\a,\b
\m 7,\a,\b
.endm
.macro ij m,a,b
\m 8,\a,\b
\m 9,\a,\b
\m 10,\a,\b
\m 11,\a,\b
\m 12,\a,\b
\m 13,\a,\b
\m 14,\a,\b
\m 15,\a,\b
.endm
.macro K4 m
\m 0,8
\m 1,9
\m 2,10
\m 3,11
\m 4,12
\m 5,13
\m 6,14
\m 7,15
.endm
.macro J a,b,c,d
YP 16,\b,\d
Ao 17,\b,\c,\a
madd x\b,x16,x19,x17
sub x\a,x\b,x\a,lsl #1
.endm
.macro A4 a,b,c,d
YP 16,\b,\d
madd x17,x\b,x\c,x\a
Ao \b,16,19,17
sub x\a,x\b,x\a,lsl #1
.endm
.macro A7 r
YP 16,\r,26
Ao \r,16,19,\r
.endm
.macro K7 r
add x\r,x\r,x19,lsl #2
.endm
.macro Nh
YW K7
.endm
.macro Kl n
stp x29,x30,[sp,#-\n]!
P 19,20,16
P 21,22,32
P 23,24,48
P 25,26,64
P 27,28,80
.endm
.macro Kx n
S 27,28,80
S 25,26,64
S 23,24,48
S 21,22,32
S 19,20,16
ldp x29,x30,[sp],#\n
.endm
.macro Qa
J 2,6,20,21
J 3,7,20,21
A4 4,6,22,23
A4 5,7,22,23
A4 0,2,24,25
A4 1,3,24,25
.endm
.macro Kc
L 0,27
u 27,64
A7 0
J 0,4,20,21
G 0,19
J 1,5,20,21
Qa
J 6,7,8,9
J 4,5,10,11
J 2,3,12,13
J 0,1,14,15
.endm
.macro Kd
Kc
Nh
.endm
.macro Ke
L 0,27
u 27,64
A7 0
A7 1
J 0,4,20,21
G 0,19
J 1,5,20,21
G 1,19
Qa
J 6,7,8,9
G 6,19
J 4,5,10,11
G 4,19
J 2,3,12,13
G 2,19
J 0,1,14,15
G 0,19
.endm
.macro Kf
Ke
Nh
.endm
.macro gU a,b,c,d,e,f,g,h
stp x15,x7,[x29,#\a]
stp x14,x6,[x29,#\b]
stp x13,x5,[x29,#\c]
stp x12,x4,[x29,#\d]
stp x11,x3,[x29,#\e]
stp x10,x2,[x29,#\f]
stp x9,x1,[x29,#\g]
stp x8,x0,[x29,#\h]
.endm
.macro Qb m,a,b,c,d,e,f,g,h
\m
v 0,30
\m
L 8,30
gU \a,\b,\c,\d,\e,\f,\g,\h
.endm
.macro K5 m
Qb \m,0,64,128,192,256,320,384,448
L 8,28
Qb \m,16,80,144,208,272,336,400,464
L 8,28
Qb \m,32,96,160,224,288,352,416,480
L 8,28
Qb \m,48,112,176,240,304,368,432,496
u 29,512
.endm
.macro Kj nm,m,p
.p2align 4
.globl \nm
\nm:
m 2,.L\p\()d
Kl 224
add x30,sp,#159
and x30,x30,#-64
D 29,0,27,1
D 19,3,26,4
z 28,5
y 20,21,28,64
y 22,23,28,80
y 24,25,28,96
L 8,28
T 16,2,2
i .L\p\()t
.p2align 4
.L\p\()l:
str x16,[x30,#64]
K5 \m
L 8,28
K5 \m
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
K5 \m
.L\p\()e:
Kx 224
.L\p\()d:
M
.endm
Kj w52_ntt_r8_di_ls64_asm,Kc,52r8
Kj w52_ntt_r8_di_out_ls64_asm,Kd,52ro
Kj w52_ntt_r8_hi_ls64_asm,Ke,52h8
Kj w52_ntt_r8_hi_out_ls64_asm,Kf,52ho
.macro T0
Zn
hX
.endm
.macro T1
Zn
A7 0
hX
.endm
.macro T2
A7 0
Zh
Z3
.endm
.macro T3
Ak 0,1
Zh
G 1,19
Qa
J 6,7,8,9
G 6,19
J 4,5,10,11
G 4,19
J 2,3,12,13
G 2,19
J 0,1,14,15
G 0,19
.endm
.macro T4
T2
Nh
.endm
.macro T5
T3
Nh
.endm
.macro K6 m
L 0,27
u 27,512
\m
v 0,29
u 29,512
.endm
.macro im m
L 0,27
\m
v 0,29
.endm
.macro T7hu p,o0,o1,o2
m 2,.L\p\()d
sub sp,sp,#4096
sub sp,sp,#384
P 29,30,0
P 19,20,16
P 21,22,32
P 23,24,48
P 25,26,64
P 27,28,80
P 0,2,96
P 5,6,112
add x30,sp,#255
K3 x30,#-64
D 27,1,19,3
z 26,4
.p2align 4
.L\p\()b:
B1 28,112
y 20,21,28,\o0
y 22,23,28,\o1
y 24,25,28,\o2
A6 29,30,64
.endm
.macro T7s2
K2 27,136
K2 30,144
A6 27,30,64
S 29,28,96
B1 28,120
.endm
.macro T6x7 m2
K6 \m2
K6 \m2
K6 \m2
K6 \m2
K6 \m2
K6 \m2
K6 \m2
im \m2
Q 27,27,3520
Q 29,29,3520
.endm
.macro BU m2
L 8,28
y 20,21,28,64
y 22,23,28,80
y 24,25,28,96
u 28,128
T6x7 \m2
.endm
.macro T7r4 m2
BU \m2
BU \m2
BU \m2
BU \m2
.endm
.macro T7ep p
B1 30,144
u 29,3584
K2 29,96
B1 27,136
B1 16,104
JC 16,1
K2 16,104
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
K2 16,128
.endm
.macro T7t p,m2
B1 16,128
JC 16,1
g .L\p\()1
T7s2
mov x30,#8
.p2align 4
.L\p\()3:
BU \m2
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
K5 \m1
L 8,28
K5 \m1
T7t \p,\m2
.endm
.macro T7k2 m1
L 8,28
K5 \m1
L 8,28
K5 \m1
.endm
.macro T7u nm,m1,m2,p
.p2align 4
.globl \nm
\nm:
T7hu \p,64,80,96
T7k2 \m1
T7k2 \m1
T7k2 \m1
T7k2 \m1
T7s2
T7r4 \m2
T7r4 \m2
T7ep \p
.endm
T7u w52_ntt_r64_lo_ls64_asm,T0,T2,526l
T7u w52_ntt_r64_lo_out_ls64_asm,T0,T4,526o
T7u w52_ntt_r64_di_ls64_asm,T1,T2,526d
T7u w52_ntt_r64_di_out_ls64_asm,T1,T4,526e
T7 w52_ntt_r64_hi_ls64_asm,Ke,T3,526h
T7 w52_ntt_r64_hi_out_ls64_asm,Ke,T5,526i
.macro gV
L 0,27
O 0,4,1
O 1,5,1
O 2,6,1
O 3,7,1
.endm
.macro Qc
O 4,6,1
O 5,7,1
A4 0,2,20,21
A4 1,3,20,21
.endm
.macro gZ
O 6,7,1
A4 4,5,20,21
A4 2,3,22,23
A4 0,1,24,25
v 0,27
u 27,64
.endm
.macro Kn
gV
Qc
A7 6
A7 7
gZ
.endm
.macro Ko
gV
A7 4
A7 5
A7 6
A7 7
Qc
A7 0
A7 2
A7 6
A7 7
gZ
.endm
.macro Kp nm,m,p
.p2align 4
.globl \nm
\nm:
m 1,.L\p\()d
Kl 96
D 27,0,29,1
z 19,2
y 20,21,3,0
y 22,23,3,16
y 24,25,3,32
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
Kx 96
.L\p\()d:
M
.endm
Kp w52_ntt_leaf8_di_ls64_asm,Kn,52ld
Kp w52_ntt_leaf8_hi_ls64_asm,Ko,52lh
.macro gX
L 8,27
u 27,64
O 8,12,1
O 9,13,1
O 10,14,1
O 11,15,1
.endm
.macro gY
O 12,14,1
O 13,15,1
A4 8,10,20,21
A4 9,11,20,21
.endm
.macro go
O 14,15,1
A4 12,13,20,21
A4 10,11,22,23
A4 8,9,24,25
.endm
.macro gW
Zn
O 0,4,1
O 1,5,1
O 2,6,1
O 3,7,1
.endm
.macro gn
O 6,7,1
A4 4,5,20,21
A4 2,3,22,23
A4 0,1,24,25
.endm
.macro L8n
gX
gY
Ak 14,15
go
.endm
.macro L0n
gW
Qc
Ak 6,7
gn
.endm
.macro L8o
gX
Ak 12,13
Ak 14,15
gY
Ak 8,10
Ak 14,15
go
.endm
.macro L0o
gW
Ak 4,5
Ak 6,7
Qc
Ak 0,2
Ak 6,7
gn
.endm
.macro U8 m8,m0,a,b,c,d,e,f,g,h
\m8
\m0
gU \a,\b,\c,\d,\e,\f,\g,\h
.endm
.macro Km m8,m0
U8 \m8,\m0,0,64,128,192,256,320,384,448
U8 \m8,\m0,16,80,144,208,272,336,400,464
U8 \m8,\m0,32,96,160,224,288,352,416,480
U8 \m8,\m0,48,112,176,240,304,368,432,496
u 29,512
.endm
.macro Tm2
Ak 0,1
Zh
G 1,19
Z3
.endm
.macro T8 nm,m8,m0,m2,p
.p2align 4
.globl \nm
\nm:
T7h \p,0,16,32
Km \m8,\m0
Km \m8,\m0
T7t \p,\m2
.endm
.macro Kv a,b
sub x\b,x\a,x\b
sub x\a,x\b,x\a,lsl #1
.endm
.macro gM a,b
add x\b,x\a,x\b
sub x\a,x\b,x\a,lsl #1
.endm
.macro T2m0
Kv 0,4
Kv 1,5
Kv 2,6
Kv 3,7
Ak 0,1
Ak 2,3
Ak 4,5
A4 4,6,20,21
A4 5,7,20,21
gM 0,2
gM 1,3
J 6,7,22,23
G 6,19
J 4,5,24,25
G 4,19
Kv 2,3
add x2,x2,x19,lsl #1
J 0,1,20,21
.endm
.macro Lpt4 a,b
Km \a,\b
Km \a,\b
Km \a,\b
Km \a,\b
.endm
.macro T8m nm,m8,m0,ma,mb,p
.p2align 4
.globl \nm
\nm:
T7hu \p,0,16,32
Lpt4 \m8,\m0
Lpt4 \m8,\m0
T7s2
u 28,128
T6x7 T2m0
BU \ma
BU \mb
BU \mb
T7r4 \ma
T7ep \p
.endm
T8m w58_ntt_leaf64_lo_ls64_asm,L8n,L0n,T2,T2,58l6l
T8m w58_ntt_leaf64_di_ls64_asm,L8n,L0n,T2,Tm2,58l6d
T8 w58_ntt_leaf64_hi_ls64_asm,L8o,L0o,T3,58l6h
.macro BQ a,b
umulh x\a,x\b,x\a
.endm
.macro BS a,b
C \a,\b,\a
.endm
.macro Ks a,b
Ao \a,\a,19,\b
.endm
.macro gp
L 0,17
BQ 0,20
BQ 1,21
BQ 2,22
BQ 3,23
BQ 4,24
BQ 5,25
BQ 6,26
BQ 7,27
L 8,16
BS 8,20
BS 9,21
BS 10,22
BS 11,23
BS 12,24
BS 13,25
BS 14,26
BS 15,27
K4 Ks
v 0,28
G 28,29
u 16,64
u 17,64
.endm
.macro T6 o
ldp x20,x0,[x20,#\o]
ldp x21,x1,[x21,#\o]
ldp x22,x2,[x22,#\o]
ldp x23,x3,[x23,#\o]
ldp x24,x4,[x24,#\o]
ldp x25,x5,[x25,#\o]
ldp x26,x6,[x26,#\o]
ldp x27,x7,[x27,#\o]
v 0,30
gp
L 20,30
gp
.endm
.macro YR
Q 30,30,64
L 20,30
u 30,64
.endm
.p2align 4
.globl _w11_4step_tr8x8_fast_ls64_asm
_w11_4step_tr8x8_fast_ls64_asm:
m 7,.L0S
sub sp,sp,#320
P 29,30,192
P 19,20,208
P 21,22,224
P 23,24,240
P 25,26,256
P 27,28,272
D 19,4,28,0
D 29,3,16,5
z 17,6
add x30,sp,#63
K3 x30,#-64
AM 7,30,128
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
T6 0
YR
T6 16
YR
T6 32
YR
T6 48
ldr x8,[x30,#64]
JC 8,1
AM 8,30,64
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
Ao \r,16,19,\r
.endm
.macro Kz r
umulh x16,x\r,x30
Ao \r,16,19,\r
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
.macro iq m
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
gL Kw,23,24
L 8,22
ij Kw,25,26
K4 N1
iq Kz
gL Kw,27,28
v 0,22
L 0,20
YW Kz
K4 N2
v 0,20
L 0,22
K4 N3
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
Kl 112
D 19,3,20,0
add x17,x19,x19,lsl #1
I 21,20,2
I 22,21,2
y 23,24,4,0
y 25,26,4,16
y 27,28,4,32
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
Kx 112
.L0P:
M
.macro V1 a,b,c,d,e,f,g
Ao \a,\b,\c,\a
umulh x\b,x\d,x\e
C \f,\d,\g
Ao \f,\b,\c,\f
.endm
.macro V3 a,b,c,d,e,f
Ao \a,\b,\c,\a
umulh x\b,x\d,x\e
C \d,\d,\f
Ao \d,\b,\c,\d
.endm
.macro gr a,c
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x0,x9
C 8,0,8
V1 8,16,19,1,11,9,10
umulh x16,x2,x13
C 10,2,12
V1 10,16,19,3,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x4,x9
C 8,4,8
V1 8,16,19,5,11,9,10
umulh x16,x6,x13
C 10,6,12
V1 10,16,19,7,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
.endm
.macro ik a,c
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x0,x9
C 0,0,8
V3 0,16,19,1,11,10
umulh x16,x2,x13
C 2,2,12
V3 2,16,19,3,15,14
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x4,x9
C 4,4,8
V3 4,16,19,5,11,10
umulh x16,x6,x13
C 6,6,12
V3 6,16,19,7,15,14
st64b x0,[\a]
add \a,\a,#64
.endm
.macro N9
L 0,24
v 0,20
u 24,64
u 20,64
gr x21,x26
gr x22,x27
ik x23,x28
.endm
.macro V4 a,b,c,d,e,f,g
Ao \a,\b,\c,\a
umulh x\b,x\d,x\e
madd x\f,x\d,x\g,x\f
Ao \f,\b,\c,\f
.endm
.macro YS a,c
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x0,x29,x8,x0
V4 0,16,19,30,11,1,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x2,x29,x12,x2
V4 2,16,19,30,15,3,14
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x4,x29,x8,x4
V4 4,16,19,30,11,5,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x6,x29,x12,x6
V4 6,16,19,30,15,7,14
.endm
.macro Nc
L 0,21
u 21,64
B1 30,96
YW Kz
YS x22,x26
YS x23,x27
YS x24,x28
v 0,20
u 20,64
.endm
.macro gu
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
Kx 112
.L\p\()d:
M
.endm
.p2align 4
.globl _w10_4ary_zpad_dif2_ls64_asm
_w10_4ary_zpad_dif2_ls64_asm:
m 5,.L52zpd
S 9,10,0
Kl 112
gu
Ne N9,52zp
.p2align 4
.globl _w10_4ary_oprun_dit2_ls64_asm
_w10_4ary_oprun_dit2_ls64_asm:
m 5,.L52opd
S 9,10,0
B1 11,16
Kl 112
K2 11,96
gu
Ne Nc,52op
.macro Nf a,b
umulh x\a,x\b,x22
.endm
.macro Ng a,b
C \b,\b,21
.endm
.macro N5 d
L 8,20
u 20,64
K4 Nf
K4 Ng
K4 Ks
v 0,\d
A6 \d,\d,64
.endm
.p2align 4
.globl w52_pw_mul_shoup_fan4_ls64_asm
w52_pw_mul_shoup_fan4_ls64_asm:
m 5,.L0L
Kl 112
D 20,0,23,1
D 24,2,25,3
D 26,4,27,5
D 19,6,28,7
JC 27,4
i .L0N
.p2align 4
.L0H:
AG 21,22,28,16
N5 23
AG 21,22,28,16
N5 24
AG 21,22,28,16
N5 25
AG 21,22,28,16
N5 26
JC 27,4
c .L0H
.L0N:
f 27,27,4
b.eq .L0M
.L0G:
AG 21,22,28,16
N5 23
JC 27,1
g .L0G
.L0M:
Kx 112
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
R 5,3,2
m 5,.Le
.Lg:
gJ
gJ
N 5,.Lg
.Le:
and x5,x3,#3
m 5,.Lm
.Lo:
l 6,9,8
YV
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
R 5,11,2
adds xzr,xzr,xzr
m 5,.Lz
.LB:
gD
gD
u 4,4
Kq 5
U 5,.LB
.Lz:
and x5,x11,#3
m 5,.LC
.LD:
Nb 6,8
l 13,12,8
Jh 6,13
YV
u 4,1
Kq 5
U 5,.LD
.LC:
b.cc .Lt
.LF:
gC
b.cs .LF
b .Lt
.L0:
r 4,0
.LM:
gC
b.cs .LM
.Lt:
G 10,11
b .Lv
.Lw:
Na
r 6,-1
.LP:
l 7,8,8
K3 x6,x7
N 5,.LP
cmn x6,#1
g .LQ
Na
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
R 5,3,2
cmp xzr,xzr
m 5,.LU
.LW:
gF
gF
Kq 5
U 5,.LW
.LU:
and x5,x3,#3
m 5,.LX
.LZ:
l 6,9,8
l 13,10,8
gE
U 5,.LZ
.LX:
b.cs .Lu
r 4,0
.L17:
H 4,3
c .Lu
gI
b.cc .L17
.Lu:
Na
r 6,-1
.L18:
l 7,8,8
K3 x6,x7
N 5,.L18
cmn x6,#1
g .L19
Na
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
ih 6,7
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
Kq 4
j 6,0,4,3,7,1
H 6,7
b.hi .Lf
i .L0J
b .L0I
.Lf:
h 15,3
c .L3
D 8,0,9,1
R 5,3,2
cmp xzr,xzr
m 5,.L1D
.L1E:
gK
gK
Kq 5
U 5,.L1E
.L1D:
and x5,x3,#3
m 5,.L1F
.L1C:
Nb 6,8
l 13,9,8
gE
U 5,.L1C
.L1F:
b.cs .Lq
z 4,3
.L1G:
H 4,2
c .Lq
gI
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
.macro ib a,b,c,d,e,f,g
ldp x\a,x\b,[x\c,#\d];ldp x\e,x\f,[x\c,#\g]
.endm
.macro Yh a,b,c,d,e
umulh x\a,x\b,x\c;umulh x\d,x\b,x\e
.endm
.macro iG a,b,c,d
smulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro ia a,b,c,d
umulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro ie a,b,c,d
y \a,\b,\c,\d
.endm
.macro n a,b
ld64b x\a,[x\b]
.endm
.macro Nd a,b,c
orr x\a,x\b,x\c
.endm
.macro Yg a,c,e,f=x11
sub x10,x10,\a
ldp x12,x13,[\c,#\e]
iG 14,10,13,12
msub x10,x14,\f,x10
.endm
.macro p a,c,e,f,g=x11
add x10,x10,\g,lsl #1
sub x10,x10,\a
ldp x12,x13,[\e,#\f]
ia 14,10,13,12
msub x10,x14,\g,x10
subs x14,x10,\g
csel \c,x14,x10,hs
.endm
.p2align 4
.globl _w12_b1_p2_nondiv_asm
_w12_b1_p2_nondiv_asm:
ib 1,2,0,0,3,4,16
ie 5,6,0,32
Am 3,3,4
Am 3,3,5
Am 1,1,3
Am 2,2,3
Am 6,6,3
Nd 1,1,2
Nd 1,1,6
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
.macro YZ
K1 29,30,-64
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
.macro gy
As 29,21,1
A6 29,29,0x580
.endm
.macro Z0
ha
.endm
.macro x
add x23,x21,#0x0A00
.endm
.macro gz
o 24,25,32
o 22,23,16
.endm
.macro t
ld64b x8,[x17]
.endm
.macro K4u
AG 8,9,10,16
AG 2,3,11,16
e 5,8,2,5
e 5,9,3,5
.endm
.macro Z1
subs x0,xzr,x0
sbc x1,xzr,x1
.endm
.macro hA
n 0,17
G 17,17,64
Za
.endm
.macro hB
M 9,5,6
BO 9,9,8
M 10,7,6
BO 10,10,8
.endm
.macro hC
ldr x0,[x8],#104
O 0,24
j 24,0,24,gt
f 7,7,1
.endm
.macro hD
o 28,30,32
o 21,22,16
Ku 19,20,64
.endm
.macro z
gz
ldp x29,x30,[sp],#64
.endm
.macro K5u
C 4,1
j 9,9,4,ge
BO 5,5,9
d 5,13,15
.endm
.macro Kk0
hY
L 9,1
.endm
.macro s
G 6,6,1
.endm
.macro YD
Nb 8,10
Nb 2,11
e 5,8,2,5
.endm
.macro hF
M 10,8,9
h 11,8,9
.endm
.Lw48_div128_rnd:
Z 3,.LG
U 4,0,63
O 4,1
E .LG
U 7,0,63
Am 5,0,7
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
Z1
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
Aq 4,3
C 5,72
g 5,5,4
A 1,.LI
Aq 4,1
C 6,66
hW
.L2f:
A 1,.L1L
hZ
F .LE
Az 6,2,5
L 6,1024
b.lo .LE
Aq 4,2
C 6,8
hW
.L1L:
Aq 4,2
C 5,8
p 5,5,4
AF .L24
.LI:
L 5,64
F .L29
Zl
Az 2,2,5
Ap 4,3,6
k 2,2,4
Zf
k 0,0,4
Z 2,.L9
C 0,1
b .LH
.L29:
Q 5,5,64
Az 2,3,5
Az 0,1,5
b .L9
.L24:
Z 1,.LE
tst x0,#0xC000000000000000
b.eq .L9
R 0,0,2
R 2,2,2
b .L9
.LE:
hZ
F .L2b
Zl
Zf
k 0,0,4
he
.L2b:
Q 6,5,64
Az 0,1,6
he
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
.macro V6 d,a,b,c
I 11,12,10,\a
M \d,4,11
c \d,5,12,\d
I 11,12,10,\b
c \d,6,11,\d
c \d,7,12,\d
I 11,12,10,\c
c \d,8,11,\d
c \d,9,12,\d
G 10,10,96
.endm
C 17,3
D 10,0
.L2F:
V6 13,0,16,32
V6 15,0,16,32
iA
E .L2F
L 2,6
b.eq .L3a
I 4,5,3,48
I 6,7,3,64
I 8,9,3,80
C 17,3
.L3i:
V6 13,48,64,80
V6 15,48,64,80
iA
E .L3i
.L3a:
G 16,16,1
O 16,2
B .L3l
ret
.p2align 4
.L0i:
Aq 4,24
C 17,34
p 17,17,4
Kg 17,17
x
v
w
u
hO
V 0,24
G 10,24,128
V 0,10
YM
YM
YM
YM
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
i7
A 6,.L15
.L3d:
YN
E .L3d
.L15:
tbz x15,#0,.L0x
YD
.L0x:
Kk0
K5u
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
R 6,14,1
A 6,.L14
.L2O:
YN
E .L2O
.L14:
tbz x14,#0,.L0o
YD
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
K1 29,30,-48
P 27,28,16
K2 26,32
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
L 17,0
B .L2H
N 5,16,17
Z4
A 6,.L0C
sub x5,x5,x6,lsl #24
d 5,16,17
D 26,6
hT
ho
e 5,26,13,5
V 0,29
A 17,.L0C
H 30,24,17,7
n 0,16
ho
V 0,16
.L0C:
Q 17,17,1
b .L3g
.L2H:
Q 17,27,1
N 5,16,17
N 6,25,17
N 7,25,27
hL
L 6,0
AF .L2u
C 9,48
M 9,6,9
U 9,9,6
O 8,9
F .L2P
.L2u:
i 5,6,25,96
i 7,8,25,112
hT
n 8,30
V 8,29
V 0,30
G 28,28,1
L 28,80
F .L5
I 5,6,25,96
I 7,8,25,112
L 8,0
AF .L5
L 6,0
AF .L5
hB
d 8,25,17
d 10,25,27
A 17,.L1T
i 5,9,25,96
AM 10,25,112
Q 30,16,128
n 0,16
n 8,30
V 8,16
V 0,30
str xzr,[x30,x17,lsl #3]
I 5,9,25,96
ldr x10,[x25,#112]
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
As 1,9,2048
R 1,1,24
Z 1,.L0w
a 9,9,40
.L1r:
i8
h 11,9,3
hU
E .L1r
b .L0v
.L0w:
i8
M 11,9,3
U 11,11,24
hU
E .L0w
.L0v:
L 10,0
AF .L5
L 27,1
Q 4,27,1
j 27,4,27,gt
b .L0F
.L2P:
G 27,27,1
b .L0F
.L5:
D 0,28
B1 26,32
S 27,28,16
Ku 29,30,48
ret
.p2align 4
.L0j:
K1 29,30,-48
q 22,23,16
q 24,25,32
hS
Z 1,.L00
D 0,20
Z0
D 1,22
C 2,6
bl .L0k
x
N8
.L2Z:
YI
H 16,25,25,1
a 16,16,1
C 30,0
.L2y:
H 17,22,30,7
hj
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
AF .L2y
G 25,25,1
L 25,6
B .L2Z
b .L0V
.L00:
x
N8
D 16,23
.L1y:
YI
C 30,0
.L1u:
O 30,25
b.eq .L1t
H 17,19,30,7
hj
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
gz
Ku 29,30,48
ret
.p2align 4
.L25:
YZ
x
Kh 0,1,23
r 2,23,104
M 3,4,1
T 5,0,3
T 6,5,3
T 6,6,2
stp x6,x5,[x23]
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
stp x2,x0,[x8]
G 8,8,96
Zm
B .L3k
w
u
r 27,25,136
BA 10,6,27
R 11,10,30
Z 11,.LA
L 10,16
B .LA
v
AM 10,25,0
BA 11,5,27
a 12,11,24
BO 12,12,10
AM 12,24,128
r 0,23,104
Kk 0
a 0,0,24
e 0,11,12,0
U 13,0,24
L 13,16
B .LA
AM 13,25,8
G 8,23,192
G 9,24,256
C 7,10
.L2B:
AG 0,1,8,96
Kk 0
a 2,0,24
BO 2,2,10
Kk 1
a 1,1,24
e 1,0,12,1
BO 3,1,13
Kt 2,3,9,128
f 7,7,1
E .L2B
Z6
.LA:
C 24,0
C 7,12
D 8,23
.L3b:
hC
E .L3b
b .L2
.p2align 4
.L26:
YZ
x
As 8,21,2
A6 9,8,0x500
D 10,23
C 7,72
L 3,3
E .L0z
.L3h:
iB
H 0,2,0,1
H 1,3,1,1
Kt 0,1,10,16
f 7,7,1
E .L3h
b .L2t
.L0z:
iB
H 0,0,2,1
H 1,1,3,1
Kt 0,1,10,16
f 7,7,1
E .L0z
.L2t:
C 24,0
C 7,12
D 8,23
.L2n:
hC
E .L2n
b .L2
.p2align 4
.L1:
YZ
C 4,0
C 5,0
.L1I:
H 6,19,5,7
n 8,6
.irp r,x8,x9,x10,x11,x12,x13,x14,x15
asr x7,\r,#63
eor x7,\r,x7
k 4,4,7
.endr
I 8,9,6,64
I 10,11,6,80
.irp r,x8,x9,x10,x11
asr x7,\r,#63
eor x7,\r,x7
k 4,4,7
.endr
G 5,5,1
L 5,12
B .L1I
hS
A 1,.L0W
D 22,19
x
R 26,4,17
Z 26,.Lk
b .L804_d64
.L0W:
r 20,0,184
R 26,4,13
G 0,20,1152
Z0
D 1,22
C 2,12
bl .L0k
x
Z 26,.Lk
K1 20,28,-16
N8
C 16,0
.L2p:
YI
I 20,28,29,64
C 26,0
.L2E:
H 17,22,26,7
hJ
c 8,28,12,8
I 9,10,29,80
I 11,12,17,80
c 8,9,11,8
c 8,10,12,8
T 13,27,8
H 14,16,26,3
H 15,26,26,1
a 15,15,5
H 15,15,25,3
Ar 13,23,14
Ar 13,23,15
As 9,21,2
Ar 27,9,14
Ar 27,9,15
A6 9,9,0x500
Ar 8,9,14
Ar 8,9,15
O 25,26
E .L2K
Z7
.L2K:
G 26,26,1
O 26,25
AF .L2E
Zk
B .L2p
Ku 20,28,16
b .L7
.L804_d64:
K1 20,28,-32
K2 21,16
N8
D 16,23
.L1s:
YI
I 20,22,29,64
I 28,30,29,80
C 26,0
D 29,16
H 21,23,25,3
.L1v:
O 26,25
b.eq .L13
H 17,19,26,7
hJ
c 8,22,12,8
I 11,12,17,80
c 8,28,11,8
c 8,30,12,8
T 13,27,8
a 13,13,20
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
Z7
Zk
B .L1s
B1 21,16
Ku 20,28,32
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
Aq 4,11
C 5,72
g 14,5,4
b .L8
.LY:
A 10,.L0c
Aq 4,10
C 5,8
p 14,5,4
Kg 14,14
b .L8
.L0c:
C 14,0
.L8:
C 15,64
g 15,15,14
N8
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
M 7,4,6
h 8,4,6
m 0,0,7
l 1,1,8
I 3,4,29,16
I 5,6,17,16
hq
I 3,4,29,32
I 5,6,17,32
hq
I 3,4,29,48
I 5,6,17,48
M 7,3,5
h 8,3,5
M 9,4,6
h 10,4,6
m 7,7,9
l 8,8,10
I 3,4,29,64
I 5,6,17,64
hn
I 3,4,29,80
I 5,6,17,80
hn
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
Ar 9,23,11
Ar 9,23,12
As 13,21,2
Ar 0,13,11
Ar 0,13,12
A6 13,13,0x500
Ar 7,13,11
Ar 7,13,12
O 25,26
E .L1b
O 9,24
j 24,9,24,gt
.L1b:
G 26,26,1
O 26,25
AF .L1H
Zk
B .L1A
.L7:
L 28,2
E .L2
B1 0,56
Z 0,.L2
As 0,21,1
A6 0,0,0x400
r 0,0,144
Z 0,.L2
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
Zm
B .L39
O 25,22
b.eq .L2l
H 16,19,22,7
H 17,19,25,7
hI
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
Aq 4,24
C 27,34
p 27,27,4
Kg 27,27
v
w
u
AM 27,25,136
hO
D 10,24
C 11,24
.L1n:
YK
YK
YK
YK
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
Kk 5
a 5,5,24
A 15,.L0D
i7
A 6,.L2U
.L2J:
YN
E .L2J
.L2U:
tbz x15,#0,.L0D
YD
.L0D:
hY
BO 5,5,9
d 5,13,15
G 16,16,128
G 15,15,1
b .L3f
.L2A:
N 5,12,26
Kk 5
a 5,5,24
A 26,.L0m
D 10,29
D 11,13
R 6,26,1
A 6,.L2j
.L21:
YN
E .L21
.L2j:
tbz x26,#0,.L0m
YD
.L0m:
U 5,5,24
L 5,16
B .LN
d 5,25,26
G 12,12,96
G 13,13,128
Zc
B .L2r
Z6
.LN:
K1 19,20,-64
q 21,22,16
q 28,30,32
v
w
u
gy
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
iE
.L12:
O 6,22
F .L0a
N 8,29,6
N 9,28,6
hy
b .L12
.L0a:
i1
d 4,29,22
N 2,25,22
L 2,1
C 4,1
j 2,2,4,ge
i6
d 0,20,22
G 28,28,128
G 22,22,1
b .L11
.LJ:
N 5,19,26
iE
.L07:
O 6,26
F .LO
N 8,29,6
N 9,20,6
hy
b .L07
.LO:
i1
L 4,256
F .LT
A 26,.Lj
B1 15,0
C 12,0
Q 22,26,1
.L06:
N 5,20,22
Z4
A 6,.Li
C 12,1
hr
H 16,15,26,7
H 17,15,22,7
C 7,0
.L04:
N 8,16,7
N 9,17,7
e 8,6,9,8
d 8,16,7
Zm
B .L04
sub x5,x5,x6,lsl #24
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
hD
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
Zc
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
Aq 5,4
C 27,34
p 27,27,5
Kg 27,27
AM 27,25,136
A 27,.LR
C 6,0
C 7,1
.L09:
N 5,25,6
Kk 5
L 5,1
j 5,5,7,ge
d 5,25,6
s
L 6,12
B .L09
.LR:
hD
Z6
.p2align 4
.L4:
As 0,6,2048
R 0,0,24
Z 0,.L01
.L02:
D 20,6
sub x5,x5,x6,lsl #24
d 5,25,26
H 16,19,24,7
H 17,19,26,7
n 0,16
hK
Za
G 17,17,64
n 0,16
t
e 0,20,8,0
e 1,20,9,1
e 2,20,10,2
e 3,20,11,3
V 0,16
A 26,.L0u
H 17,22,26,7
n 0,25
hK
V 0,25
L 26,8
AF .L0u
I 0,1,25,64
I 2,3,17,64
e 0,20,2,0
e 1,20,3,1
i 0,1,25,64
.L0u:
ret
.L01:
AM 24,23,152
hr
b .L02
.p2align 4
.globl w48_dq_p6_copy_ls64_asm
w48_dq_p6_copy_ls64_asm:
D 16,0
D 17,1
A 2,.L2D
hu
T 12,4,12
T 13,5,13
T 14,6,14
T 15,7,15
V 8,16
G 16,16,128
V 0,16
Q 17,17,64
hu
Q 16,16,64
V 8,16
G 16,16,128
Za
G 17,17,64
C 10,20
b .L0A
.L2D:
C 10,24
.L0A:
hA
f 10,10,1
E .L0A
A 3,.L2h
D 16,4
D 17,5
D 10,3
.L3c:
hA
f 10,10,1
E .L3c
.L2h:
ret
.p2align 4
.globl w48_hnf_lll12_ls64_asm
w48_hnf_lll12_ls64_asm:
K1 29,30,-96
q 19,20,16
q 21,22,32
q 23,24,48
q 25,26,64
q 27,28,80
D 19,0
D 20,1
D 21,2
As 5,21,1
G 5,5,1024
AM 20,5,184
G 6,20,1152
r 7,6,8
Z 7,.L8d_nd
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
Am 8,8,7
C 10,12
M 10,10,7
Am 10,10,26
k 8,8,10
Q 6,6,1152
C 9,12
.L1e:
ldr x11,[x6],#104
Am 11,11,7
k 8,8,11
f 9,9,1
E .L1e
L 8,0
cset x8,eq
b .L1f
.L8d_nd:
C 8,0
.L1f:
AM 8,5,160
Z 3,.L27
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
V 8,5
G 5,5,64
f 6,6,1
E .L2w
C 5,1
C 6,2
.L2z:
a 7,6,7
H 7,7,6,3
Ar 5,19,7
s
L 6,12
B .L2z
Kh 8,9,29
I 10,11,29,16
C 12,0
C 13,1
C 14,1
a 14,14,50
.L2T:
U 16,9,63
Am 5,8,16
Am 6,9,16
p 5,5,16
sbc x6,x6,x16
U 17,11,63
Am 7,10,17
Am 15,11,17
p 7,7,17
sbc x15,x15,x17
k 22,6,15
Z 22,.L2a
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
Aq 22,6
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
R 24,5,32
a 25,6,32
k 24,24,25
udiv x26,x24,x7
a 26,26,32
Z 26,.L6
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
Am 22,16,17
A 22,.L1N
sub x26,xzr,x26
.L1N:
M 22,26,10
umulh x23,x26,x10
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
bl .Lw48_div128_rnd
A 0,.L0r
e 22,0,24,22
e 23,0,25,23
b .L2o
.L0r:
stp x22,x23,[x19]
i 24,25,19,128
M 4,22,25
h 5,22,25
M 6,23,24
h 7,23,24
p 4,4,6
sbc x5,x5,x7
R 28,5,63
Kh 26,27,29
C 14,2
.L2Y:
a 15,14,4
T 15,29,15
Kh 8,9,15
M 0,8,25
umulh x1,x8,x25
U 4,25,63
K3 x4,x8
g 1,1,4
c 1,9,25,1
A 28,.L1Y
Z1
.L1Y:
hQ
D 16,0
M 0,8,23
umulh x1,x8,x23
U 4,23,63
K3 x4,x8
g 1,1,4
c 1,9,23,1
Z 28,.L1Z
Z1
.L1Z:
hQ
D 17,0
e 8,16,22,8
e 8,17,24,8
M 9,16,23
c 9,17,25,9
neg x9,x9
a 15,14,7
T 15,19,15
stp x8,x9,[x15]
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
gA
B .L2s
A 4,.L0s
Aq 5,4
Zl
L 6,14
AF .L0s
f 22,6,21
Kg 22,22
C 23,8
L 6,21
Kg 23,23
As 14,21,1
A6 14,14,0x600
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
gA
B .L2C
A6 15,21,0x0A00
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
Z7
.L2W:
G 7,7,1
O 7,5
AF .L3e
gA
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
Z0
v
w
u
r 0,25,160
A 0,.L0X
C 15,0
.L0Y:
H 14,19,15,7
iC
a 2,2,10
a 3,3,10
i 2,3,16,0
G 15,15,1
L 15,6
B .L0Y
.L0X:
As 28,21,1
A6 28,28,0x500
C 26,6
.L2q:
H 14,19,26,7
C 15,0
.L2N:
iC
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
Kk 1
.L2R:
A 15,.L1S
H 16,24,15,7
C 6,0
.L2I:
N 8,16,6
N 9,28,6
G 7,28,64
N 10,7,6
M 11,8,9
umulh x12,x8,x9
U 13,8,63
K3 x13,x9
g 12,12,13
c 12,8,10,12
R 11,11,24
a 13,12,40
k 11,11,13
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
i6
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
C 6,0
.L2L:
N 9,16,6
N 10,25,6
M 9,9,10
U 9,9,24
hF
N 12,28,6
G 7,28,64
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
Zc
B .L2q
.L27:
C 27,0
C 28,2
hd
AM 3,23,144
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
hd
AM 20,23,184
.L1O:
D 29,27
str xzr,[x23,#152]
C 9,60
L 28,2
E .Ll
r 10,23,144
Z 10,.Ll
C 9,48
.Ll:
AM 9,23,176
C 24,1
G 25,22,128
.Ly:
L 24,12
F .L1M
Q 26,24,1
gB
A 6,.L2e
bl .L4
N 5,25,26
.L2e:
i2
ldr x9,[x23,#176]
M 9,6,9
U 9,9,6
O 8,9
B .L1V
f 26,26,1
B .Lh
.LK:
L 26,1
B .L1w
Q 13,26,1
H 13,25,13,3
Kh 4,5,13
As 6,5,2048
As 7,4,2048
Nd 8,6,7
R 8,8,24
Z 8,.L1x
f 26,26,2
F .LK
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
gB
A 6,.Lh
bl .L4
.Lh:
G 24,24,1
G 25,25,128
b .Ly
.L1V:
hM
G 27,27,1
L 27,650
F .Ld
hV
AF .L0y
iD
A 26,.L2i
hg
AF .L1o
hP
.L1o:
hv
.L2i:
hz
F .Lc
i9
.macro YY
i5
.endm
.macro Y1Af
Zg
h 3,9,2
Zj
.endm
hN
Z 0,.L1q
a 9,9,40
R 12,13,1
A 12,.L03
.L1p:
Y1Af
Y1Af
f 12,12,1
E .L1p
.L03:
tbz x13,#0,.Lc
Y1Af
b .Lc
.L1q:
R 12,13,1
A 12,.L0Z
.L2m:
YY
YY
f 12,12,1
E .L2m
.L0Z:
tbz x13,#0,.Lc
YY
.Lc:
r 4,23,136
L 4,0
C 5,16
C 6,1
j 5,5,6,gt
O 10,5
B .L0y
g 4,27,29
tst x4,#255
E .L1U
.L0y:
bl .L1
.L1U:
L 24,1
AF .Ly
Q 24,24,1
Q 25,25,128
b .Ly
.L1M:
f 28,28,1
b.eq .Lx
g 4,27,29
r 5,23,144
Z 5,.L22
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
Z 4,.Ld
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
gB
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
hR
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
hR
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
i2
hM
hV
AF .L1g
iD
A 26,.L1m
hg
AF .L0e
hP
.L0e:
hv
.L1m:
hz
F .Lr
i9
hN
Z 0,.Ls
a 9,9,40
.L0f:
Zg
h 3,9,2
Zj
f 13,13,1
E .L0f
b .Lr
.Ls:
i5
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
Ku 29,30,96
ret
