.arch armv8.7-a+ls64
.text
.macro AF a,b,c,d
add x\a,x\b,#\c,lsl #\d
.endm
.macro B5 a,b
st64b x\a,[x\b]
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
.macro BU a,b,c,d
stp x\a,x\b,[x\c],#\d
.endm
.macro Ap a,b,c
str x\a,[x\b,x\c]
.endm
.macro B6 a,b
ldr x\a,[sp,#\b]
.endm
.macro F a
b.ge \a
.endm
.macro B8 a,b,c
ldp x\a,x\b,[x\c]
.endm
.macro Ak a,b,c
str x\a,[x\b,#\c]
.endm
.macro Kg a,b
csel x\a,x\b,xzr,gt
.endm
.macro BQ a,b,c
asr x\a,x\b,x\c
.endm
.macro Am a,b,c
lsl x\a,x\b,x\c
.endm
.macro A7 a,b
cbnz x\a,\b
.endm
.macro Ar a,b,c
lsr x\a,x\b,x\c
.endm
.macro Kh a,b
str x\a,[sp,#\b]
.endm
.macro Ao a,b
clz x\a,x\b
.endm
.macro As a,b,c
eor x\a,x\b,x\c
.endm
.macro Kq a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro BS a,b,c
sdiv x\a,x\b,x\c
.endm
.macro AG a
b.le \a
.endm
.macro gx
H 17,22,26,7
t
M 27,0,8
c 27,1,9,27
c 27,2,10,27
c 27,3,11,27
c 27,4,12,27
c 27,5,13,27
M 8,6,14
c 8,7,15,8
I 9,10,29,64
I 11,12,17,64
c 8,9,11,8
c 8,10,12,8
I 9,10,29,80
I 11,12,17,80
c 8,9,11,8
c 8,10,12,8
T 13,27,8
.endm
.macro YW
N7
J 6,7,8,9
J 4,5,10,11
J 2,3,12,13
J 0,1,14,15
.endm
.macro gy
n 0,16
t
B5 8,16
B5 0,17
G 16,16,64
G 17,17,64
n 0,16
t
B5 8,16
B5 0,17
.endm
.macro N4
AF 6,5,2048,12
U 6,6,24
.endm
.macro YY
M 8,5,5
U 8,8,24
M 8,8,6
U 8,8,24
T 8,7,8
.endm
.macro gz
H 14,16,26,3
H 15,26,26,1
a 15,15,5
H 15,15,25,3
Ap 13,23,14
Ap 13,23,15
.endm
.macro hA
B8 0,1,14
M 2,5,1
U 2,2,24
g 2,0,2
M 3,9,2
U 3,3,24
T 3,1,3
BU 3,2,14,96
.endm
.macro hB
M 9,3,5
h 10,3,5
m 7,7,9
l 8,8,10
M 9,4,6
h 10,4,6
m 7,7,9
l 8,8,10
.endm
.macro hC
M 7,3,5
h 8,3,5
m 0,0,7
l 1,1,8
M 7,4,6
h 8,4,6
m 0,0,7
l 1,1,8
.endm
.macro Z6
J 0,4,20,21
G 0,19
J 1,5,20,21
.endm
.macro hW
C 0,1
a 0,0,26
O 6,0
j 6,0,6,gt
neg x0,x0
O 6,0
j 6,0,6,lt
.endm
.macro hX
n 0,17
G 17,17,128
t
T 8,0,8
T 9,1,9
T 10,2,10
T 11,3,11
.endm
.macro hY
B8 0,1,13
B8 2,3,14
BU 2,3,13,16
BU 0,1,14,16
f 12,12,1
.endm
.macro Z7
G 16,16,96
G 25,25,1
L 25,12
.endm
.macro hZ
n 0,16
t
e 0,20,8,0
e 1,20,9,1
e 2,20,10,2
e 3,20,11,3
.endm
.macro ha
i 5,6,23,96
i 7,8,23,112
H 16,19,24,7
H 17,19,26,7
gy
.endm
.macro hd
D 13,25
H 14,26,26,1
a 14,14,5
T 14,22,14
R 12,26,1
.endm
.macro Za
D 0,27
o 26,27,48
z
ret
.endm
.macro he
Aq 0,13
Aq 1,14
str x1,[x13]
str x0,[x14]
.endm
.macro Zc
O 13,24
j 24,13,24,gt
.endm
.macro Zf
C 24,0
C 25,0
C 16,0
.endm
.macro Zg
B5 0,16
G 16,16,64
.endm
.macro hD
D 2,26
D 3,27
bl .Lw48_div128_rnd
.endm
.macro hF
H 25,24,24,1
a 25,25,5
T 25,22,25
.endm
.macro hG
M 7,5,5
U 7,7,24
M 7,7,6
U 7,7,24
.endm
.macro YZ
G 26,26,1
L 26,12
.endm
.macro Z0
G 26,26,1
O 26,25
.endm
.macro Z1
Ar 0,0,5
Am 4,1,6
.endm
.macro hH
H 16,15,15,1
H 16,24,16,4
C 6,0
.endm
.macro hI
I 5,6,23,96
I 7,8,23,112
L 8,0
.endm
.macro hJ
g 6,6,4
O 6,5
j 5,6,5,gt
b .LE
.endm
.macro hK
J 0,4,20,21
J 1,5,20,21
YW
.endm
.macro hL
U 4,5,24
d 4,29,15
N 9,25,15
.endm
.macro hM
Ao 4,1
C 5,66
g 5,5,4
L 5,64
.endm
.macro hN
AF 22,21,1,12
Z 22,22,0x600
.endm
.macro hO
AF 23,21,1,12
Z 23,23,0x400
.endm
.macro hP
udiv x0,x0,x2
Am 0,0,5
b .LA
.endm
.macro hQ
gr
p 0,0,10
sbc x1,x1,x11
s
.endm
.macro hR
d 9,25,26
G 12,24,1
L 12,12
.endm
.macro hS
R 4,0,24
a 5,1,40
k 4,4,5
.endm
.macro Z2
C 6,64
g 6,6,5
.endm
.macro Z3
G 7,7,1
L 7,12
.endm
.macro hT
H 29,19,25,7
n 0,29
C 26,0
.endm
.macro Z4
L 0,27
u 27,64
.endm
.macro V1
i9
f 6,6,1
.endm
.macro hU
C 3,0
bl .Lw48_div128_rnd
.endm
.macro hV
D 10,29
D 11,16
R 6,15,1
.endm
.macro Zh
G 5,5,1
L 5,6
.endm
.macro hg
BU 13,15,14,16
f 17,17,1
.endm
.macro hj
y 0,1,8,16
y 2,3,9,16
.endm
.macro hn
G 14,25,96
H 14,14,26,3
.endm
.macro ho
go
d 8,23,26
d 10,23,24
.endm
.macro hq
a 0,5,24
U 1,5,40
C 6,0
.endm
.macro Az a,b
A6 \a
A6 \b
.endm
.macro Ki a
BQ \a,\a,27
.endm
.macro Jg a,b
tbz \a,#0,\b
.endm
.macro K4 a,b
and \a,\a,\b
.endm
.macro AM a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro Q a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro S a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro P a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro V4 a,b,c
smulh x\a,x\b,x\c
.endm
.macro C a,b,c
mul x\a,x\b,x\c
.endm
.macro d a,b,p
ldp x\a,x\b,[x\p],#16
.endm
.macro Z a,b,i
add x\a,x\b,#\i
.endm
.macro V a,b,i
sub x\a,x\b,#\i
.endm
.macro Zn a,p,i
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
Q \a,\b,\p,\o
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
Q \a,\e,\f,\g
.endm
.macro u a,e
add x\a,x\a,#\e
.endm
.macro JC a,e
subs x\a,x\a,#\e
.endm
.macro q a,e,f,g,i
Q \a,\e,\a,\f
Q \g,\i,\g,\f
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
.macro YI
stp x6,x7,[x8],#16
.endm
.macro gA
sbcs x6,x6,x13
sbcs x7,x7,x14
YI
.endm
.macro m a,e
cbz x\a,\e
.endm
.macro Kl a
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
.macro gX
str x6,[x0,x4,lsl #3]
u 4,1
.endm
.macro Zj
H 4,3
b.hs .L0
Zn 6,0,4
adds x6,x6,#1
gX
.endm
.macro y a,e,f,g
ldp x\a,x\e,[x\f],#\g
.endm
.macro h a,e
cmp x\a,#\e
.endm
.macro gB
Zn 6,0,4
JC 6,1
gX
.endm
.macro Zk
w 6,7,8
y 13,14,12,16
Jh 6,13
Jh 7,14
YI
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
.macro hz a,e
orr x\a,x\a,x\e
.endm
.macro YK
str x6,[x8],#8
.endm
.macro Zl
sbcs x6,x6,x13
YK
Kl 5
.endm
.macro M
ret
.endm
.macro R a,e,f
lsr x\a,x\e,#\f
.endm
.macro gC
y 6,7,9,16
YI
.endm
.macro Zm
y 6,7,9,16
y 13,14,10,16
gA
.endm
.macro Aq a,e
ldr x\a,[x\e]
.endm
.macro gD
w 6,7,8
y 13,14,9,16
gA
.endm
.macro N5
D 8,0,5,3
.endm
.macro YM m
\m 0
\m 1
\m 2
\m 3
\m 4
\m 5
\m 6
\m 7
.endm
.macro gE m,a,b
\m 0,\a,\b
\m 1,\a,\b
\m 2,\a,\b
\m 3,\a,\b
\m 4,\a,\b
\m 5,\a,\b
\m 6,\a,\b
\m 7,\a,\b
.endm
.macro i1 m,a,b
\m 8,\a,\b
\m 9,\a,\b
\m 10,\a,\b
\m 11,\a,\b
\m 12,\a,\b
\m 13,\a,\b
\m 14,\a,\b
\m 15,\a,\b
.endm
.macro K5 m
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
V4 16,\b,\d
AM 17,\b,\c,\a
madd x\b,x16,x19,x17
sub x\a,x\b,x\a,lsl #1
.endm
.macro A4 a,b,c,d
V4 16,\b,\d
madd x17,x\b,x\c,x\a
AM \b,16,19,17
sub x\a,x\b,x\a,lsl #1
.endm
.macro A6 r
V4 16,\r,26
AM \r,16,19,\r
.endm
.macro K7 r
add x\r,x\r,x19,lsl #2
.endm
.macro N6
YM K7
.endm
.macro Kk n
stp x29,x30,[sp,#-\n]!
P 19,20,16
P 21,22,32
P 23,24,48
P 25,26,64
P 27,28,80
.endm
.macro Kr n
S 27,28,80
S 25,26,64
S 23,24,48
S 21,22,32
S 19,20,16
ldp x29,x30,[sp],#\n
.endm
.macro N7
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
A6 0
J 0,4,20,21
G 0,19
J 1,5,20,21
N7
J 6,7,8,9
J 4,5,10,11
J 2,3,12,13
J 0,1,14,15
.endm
.macro Kd
Kc
N6
.endm
.macro Ke
L 0,27
u 27,64
A6 0
A6 1
J 0,4,20,21
G 0,19
J 1,5,20,21
G 1,19
N7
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
N6
.endm
.macro gF a,b,c,d,e,f,g,h
stp x15,x7,[x29,#\a]
stp x14,x6,[x29,#\b]
stp x13,x5,[x29,#\c]
stp x12,x4,[x29,#\d]
stp x11,x3,[x29,#\e]
stp x10,x2,[x29,#\f]
stp x9,x1,[x29,#\g]
stp x8,x0,[x29,#\h]
.endm
.macro N8 m,a,b,c,d,e,f,g,h
\m
v 0,30
\m
L 8,30
gF \a,\b,\c,\d,\e,\f,\g,\h
.endm
.macro Kt m
N8 \m,0,64,128,192,256,320,384,448
L 8,28
N8 \m,16,80,144,208,272,336,400,464
L 8,28
N8 \m,32,96,160,224,288,352,416,480
L 8,28
N8 \m,48,112,176,240,304,368,432,496
u 29,512
.endm
.macro Kj nm,m,p
.p2align 4
.globl \nm
\nm:
m 2,.L\p\()d
Kk 224
add x30,sp,#159
and x30,x30,#-64
D 29,0,27,1
D 19,3,26,4
z 28,5
Q 20,21,28,64
Q 22,23,28,80
Q 24,25,28,96
L 8,28
T 16,2,2
i .L\p\()t
.p2align 4
.L\p\()l:
str x16,[x30,#64]
Kt \m
L 8,28
Kt \m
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
Kt \m
.L\p\()e:
Kr 224
.L\p\()d:
M
.endm
Kj w52_ntt_r8_di_ls64_asm,Kc,52r8
Kj w52_ntt_r8_di_out_ls64_asm,Kd,52ro
Kj w52_ntt_r8_hi_ls64_asm,Ke,52h8
Kj w52_ntt_r8_hi_out_ls64_asm,Kf,52ho
.macro T0
Z4
hK
.endm
.macro T1
Z4
A6 0
hK
.endm
.macro T2
A6 0
Z6
YW
.endm
.macro T3
Az 0,1
Z6
G 1,19
N7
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
N6
.endm
.macro T5
T3
N6
.endm
.macro K6 m
L 0,27
u 27,512
\m
v 0,29
u 29,512
.endm
.macro i5 m
L 0,27
\m
v 0,29
.endm
.macro T7h p,o0,o1,o2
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
K4 x30,#-64
D 27,1,19,3
z 26,4
.p2align 4
.L\p\()b:
B6 28,112
Q 20,21,28,\o0
Q 22,23,28,\o1
Q 24,25,28,\o2
Z 29,30,64
mov x16,#4
.p2align 4
.L\p\()1:
Kh 16,128
.endm
.macro T7t p,m2
B6 16,128
JC 16,1
g .L\p\()1
Kh 27,136
Kh 30,144
Z 27,30,64
S 29,28,96
B6 28,120
mov x30,#8
.p2align 4
.L\p\()3:
L 8,28
Q 20,21,28,64
Q 22,23,28,80
Q 24,25,28,96
u 28,128
K6 \m2
K6 \m2
K6 \m2
K6 \m2
K6 \m2
K6 \m2
K6 \m2
i5 \m2
V 27,27,3520
V 29,29,3520
JC 30,1
g .L\p\()3
B6 30,144
u 29,3584
Kh 29,96
B6 27,136
B6 16,104
JC 16,1
Kh 16,104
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
.macro T7 nm,m1,m2,p
.p2align 4
.globl \nm
\nm:
T7h \p,64,80,96
L 8,28
Kt \m1
L 8,28
Kt \m1
T7t \p,\m2
.endm
T7 w52_ntt_r64_lo_ls64_asm,T0,T2,526l
T7 w52_ntt_r64_lo_out_ls64_asm,T0,T4,526o
T7 w52_ntt_r64_di_ls64_asm,T1,T2,526d
T7 w52_ntt_r64_di_out_ls64_asm,T1,T4,526e
T7 w52_ntt_r64_hi_ls64_asm,Ke,T3,526h
T7 w52_ntt_r64_hi_out_ls64_asm,Ke,T5,526i
.macro gG
L 0,27
O 0,4,1
O 1,5,1
O 2,6,1
O 3,7,1
.endm
.macro Na
O 4,6,1
O 5,7,1
A4 0,2,20,21
A4 1,3,20,21
.endm
.macro gK
O 6,7,1
A4 4,5,20,21
A4 2,3,22,23
A4 0,1,24,25
v 0,27
u 27,64
.endm
.macro Kn
gG
Na
A6 6
A6 7
gK
.endm
.macro Ko
gG
A6 4
A6 5
A6 6
A6 7
Na
A6 0
A6 2
A6 6
A6 7
gK
.endm
.macro Kp nm,m,p
.p2align 4
.globl \nm
\nm:
m 1,.L\p\()d
Kk 96
D 27,0,29,1
z 19,2
Q 20,21,3,0
Q 22,23,3,16
Q 24,25,3,32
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
Kr 96
.L\p\()d:
M
.endm
Kp w52_ntt_leaf8_di_ls64_asm,Kn,52ld
Kp w52_ntt_leaf8_hi_ls64_asm,Ko,52lh
.macro gI
L 8,27
u 27,64
O 8,12,1
O 9,13,1
O 10,14,1
O 11,15,1
.endm
.macro gJ
O 12,14,1
O 13,15,1
A4 8,10,20,21
A4 9,11,20,21
.endm
.macro gR
O 14,15,1
A4 12,13,20,21
A4 10,11,22,23
A4 8,9,24,25
.endm
.macro gH
Z4
O 0,4,1
O 1,5,1
O 2,6,1
O 3,7,1
.endm
.macro gL
O 6,7,1
A4 4,5,20,21
A4 2,3,22,23
A4 0,1,24,25
.endm
.macro L8n
gI
gJ
Az 14,15
gR
.endm
.macro L0n
gH
Na
Az 6,7
gL
.endm
.macro L8o
gI
Az 12,13
Az 14,15
gJ
Az 8,10
Az 14,15
gR
.endm
.macro L0o
gH
Az 4,5
Az 6,7
Na
Az 0,2
Az 6,7
gL
.endm
.macro Nd m8,m0,a,b,c,d,e,f,g,h
\m8
\m0
gF \a,\b,\c,\d,\e,\f,\g,\h
.endm
.macro gU m8,m0
Nd \m8,\m0,0,64,128,192,256,320,384,448
Nd \m8,\m0,16,80,144,208,272,336,400,464
Nd \m8,\m0,32,96,160,224,288,352,416,480
Nd \m8,\m0,48,112,176,240,304,368,432,496
u 29,512
.endm
.macro Tm2
Az 0,1
Z6
G 1,19
YW
.endm
.macro T8 nm,m8,m0,m2,p
.p2align 4
.globl \nm
\nm:
T7h \p,0,16,32
gU \m8,\m0
gU \m8,\m0
T7t \p,\m2
.endm
T8 w58_ntt_leaf64_lo_ls64_asm,L8n,L0n,T2,58l6l
T8 w58_ntt_leaf64_di_ls64_asm,L8n,L0n,Tm2,58l6d
T8 w58_ntt_leaf64_hi_ls64_asm,L8o,L0o,T3,58l6h
.macro K1 a,b
umulh x\a,x\b,x\a
.endm
.macro K2 a,b
C \a,\b,\a
.endm
.macro Ks a,b
AM \a,\a,19,\b
.endm
.macro gS
L 0,17
K1 0,20
K1 1,21
K1 2,22
K1 3,23
K1 4,24
K1 5,25
K1 6,26
K1 7,27
L 8,16
K2 8,20
K2 9,21
K2 10,22
K2 11,23
K2 12,24
K2 13,25
K2 14,26
K2 15,27
K5 Ks
v 0,28
G 28,29
u 16,64
u 17,64
.endm
.macro Nb o
ldp x20,x0,[x20,#\o]
ldp x21,x1,[x21,#\o]
ldp x22,x2,[x22,#\o]
ldp x23,x3,[x23,#\o]
ldp x24,x4,[x24,#\o]
ldp x25,x5,[x25,#\o]
ldp x26,x6,[x26,#\o]
ldp x27,x7,[x27,#\o]
v 0,30
gS
L 20,30
gS
.endm
.macro V6
V 30,30,64
L 20,30
u 30,64
.endm
.p2align 4
.globl _w11_4step_tr8x8_fast_ls64_asm
_w11_4step_tr8x8_fast_ls64_asm:
m 7,.L0H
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
K4 x30,#-64
Ak 7,30,128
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
.L0M:
Nb 0
V6
Nb 16
V6
Nb 32
V6
Nb 48
ldr x8,[x30,#64]
JC 8,1
Ak 8,30,64
b.eq .L0L
V 30,30,64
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
b .L0M
.L0L:
S 27,28,272
S 25,26,256
S 23,24,240
S 21,22,224
S 19,20,208
S 29,30,192
add sp,sp,#320
.L0H:
M
.macro Kw r,c,d
umulh x16,x\r,x\d
C \r,\r,\c
AM \r,16,19,\r
.endm
.macro gT r
subs x16,x\r,x19
csel x\r,x16,x\r,hs
.endm
.macro Ky r,c,d
Kw \r,\c,\d
gT \r
.endm
.macro Kz r
umulh x16,x\r,x30
AM \r,16,19,\r
.endm
.macro N0 r
Kz \r
gT \r
.endm
.macro N1 r,s
sub x\r,x\r,x\s
add x\s,x\r,x\s,lsl #1
add x\r,x\r,x19,lsl #1
.endm
.macro N2 r,s
add x16,x\r,x19,lsl #2
add x\r,x\r,x\s,lsl #1
sub x\s,x16,x\s
.endm
.macro N3 r,s
O \s,\r,1
.endm
.macro YD
L 0,21
gE Ky,23,24
L 8,22
i1 Ky,25,26
K5 N1
gE Kw,27,28
v 0,22
L 0,20
YM N0
K5 N2
v 0,20
L 0,22
K5 N3
v 0,21
v 8,22
u 20,64
u 21,64
u 22,64
.endm
.p2align 4
.globl _w15_r3_dit_x8_ls64_asm
_w15_r3_dit_x8_ls64_asm:
m 1,.L0E
Kk 112
D 19,3,20,0
I 21,20,2
I 22,21,2
Q 23,24,4,0
Q 25,26,4,16
Q 27,28,4,32
ldr x30,[x4,#48]
z 29,1
JC 29,2
i .L0G
.p2align 4
.L0D:
YD
YD
JC 29,2
c .L0D
.L0G:
f 29,29,2
b.eq .L0F
YD
.L0F:
Kr 112
.L0E:
M
.macro Nh a,b,c,d,e,f,g
AM \a,\b,\c,\a
umulh x\b,x\d,x\e
C \f,\d,\g
AM \f,\b,\c,\f
.endm
.macro Qa a,b,c,d,e,f
AM \a,\b,\c,\a
umulh x\b,x\d,x\e
C \d,\d,\f
AM \d,\b,\c,\d
.endm
.macro gV a,c
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x0,x9
C 8,0,8
Nh 8,16,19,1,11,9,10
umulh x16,x2,x13
C 10,2,12
Nh 10,16,19,3,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x4,x9
C 8,4,8
Nh 8,16,19,5,11,9,10
umulh x16,x6,x13
C 10,6,12
Nh 10,16,19,7,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
.endm
.macro i2 a,c
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x0,x9
C 0,0,8
Qa 0,16,19,1,11,10
umulh x16,x2,x13
C 2,2,12
Qa 2,16,19,3,15,14
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x4,x9
C 4,4,8
Qa 4,16,19,5,11,10
umulh x16,x6,x13
C 6,6,12
Qa 6,16,19,7,15,14
st64b x0,[\a]
add \a,\a,#64
.endm
.macro N9
L 0,24
v 0,20
u 24,64
u 20,64
gV x21,x26
gV x22,x27
i2 x23,x28
.endm
.macro Qb a,b,c,d,e,f,g
AM \a,\b,\c,\a
umulh x\b,x\d,x\e
madd x\f,x\d,x\g,x\f
AM \f,\b,\c,\f
.endm
.macro YH a,c
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x0,x29,x8,x0
Qb 0,16,19,30,11,1,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x2,x29,x12,x2
Qb 2,16,19,30,15,3,14
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x4,x29,x8,x4
Qb 4,16,19,30,11,5,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x6,x29,x12,x6
Qb 6,16,19,30,15,7,14
.endm
.macro Nc
L 0,21
u 21,64
B6 30,96
YM Kz
YH x22,x26
YH x23,x27
YH x24,x28
v 0,20
u 20,64
.endm
.macro gW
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
Kr 112
.L\p\()d:
M
.endm
.p2align 4
.globl _w10_4ary_zpad_dif2_ls64_asm
_w10_4ary_zpad_dif2_ls64_asm:
m 5,.L52zpd
S 9,10,0
Kk 112
gW
Ne N9,52zp
.p2align 4
.globl _w10_4ary_oprun_dit2_ls64_asm
_w10_4ary_oprun_dit2_ls64_asm:
m 5,.L52opd
S 9,10,0
B6 11,16
Kk 112
Kh 11,96
gW
Ne Nc,52op
.macro Nf a,b
umulh x\a,x\b,x22
.endm
.macro Ng a,b
C \b,\b,21
.endm
.macro Ku d
L 8,20
u 20,64
K5 Nf
K5 Ng
K5 Ks
v 0,\d
Z \d,\d,64
.endm
.p2align 4
.globl w52_pw_mul_shoup_fan4_ls64_asm
w52_pw_mul_shoup_fan4_ls64_asm:
m 5,.L0A
Kk 112
D 20,0,23,1
D 24,2,25,3
D 26,4,27,5
D 19,6,28,7
JC 27,4
i .L0C
.p2align 4
.L0z:
y 21,22,28,16
Ku 23
y 21,22,28,16
Ku 24
y 21,22,28,16
Ku 25
y 21,22,28,16
Ku 26
JC 27,4
c .L0z
.L0C:
f 27,27,4
b.eq .L0B
.L0y:
y 21,22,28,16
Ku 23
JC 27,1
g .L0y
.L0B:
Kr 112
.L0A:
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
gC
gC
N 5,.Lg
.Le:
and x5,x3,#3
m 5,.Lm
.Lo:
l 6,9,8
YK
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
Zk
Zk
u 4,4
Kl 5
U 5,.LB
.Lz:
and x5,x11,#3
m 5,.LC
.LD:
Aq 6,8
l 13,12,8
Jh 6,13
YK
u 4,1
Kl 5
U 5,.LD
.LC:
b.cc .Lt
.LF:
Zj
b.cs .LF
b .Lt
.L0:
r 4,0
.LM:
Zj
b.cs .LM
.Lt:
G 10,11
b .Lv
.Lw:
N5
r 6,-1
.LP:
l 7,8,8
K4 x6,x7
N 5,.LP
cmn x6,#1
g .LQ
N5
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
Zm
Zm
Kl 5
U 5,.LW
.LU:
and x5,x3,#3
m 5,.LX
.LZ:
l 6,9,8
l 13,10,8
Zl
U 5,.LZ
.LX:
b.cs .Lu
r 4,0
.L17:
H 4,3
c .Lu
gB
b.cc .L17
.Lu:
N5
r 6,-1
.L18:
l 7,8,8
K4 x6,x7
N 5,.L18
cmn x6,#1
g .L19
N5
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
hz 6,7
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
Kl 4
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
gD
gD
Kl 5
U 5,.L1E
.L1D:
and x5,x3,#3
m 5,.L1F
.L1C:
Aq 6,8
l 13,9,8
Zl
U 5,.L1C
.L1F:
b.cs .Lq
z 4,3
.L1G:
H 4,2
c .Lq
gB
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
.macro hv a,b,c,d,e,f,g
ldp x\a,x\b,[x\c,#\d];ldp x\e,x\f,[x\c,#\g]
.endm
.macro Yh a,b,c,d,e
umulh x\a,x\b,x\c;umulh x\d,x\b,x\e
.endm
.macro hr a,b,c,d
smulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro hu a,b,c,d
umulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro hy a,b,c,d
Q \a,\b,\c,\d
.endm
.macro n a,b
ld64b x\a,[x\b]
.endm
.macro V3 a,b,c
orr x\a,x\b,x\c
.endm
.macro Yg a,c,e,f=x11
sub x10,x10,\a
ldp x12,x13,[\c,#\e]
hr 14,10,13,12
msub x10,x14,\f,x10
.endm
.macro p a,c,e,f,g=x11
add x10,x10,\g,lsl #1
sub x10,x10,\a
ldp x12,x13,[\e,#\f]
hu 14,10,13,12
msub x10,x14,\g,x10
subs x14,x10,\g
csel \c,x14,x10,hs
.endm
.p2align 4
.globl _w12_b1_p2_nondiv_asm
_w12_b1_p2_nondiv_asm:
hv 1,2,0,0,3,4,16
hy 5,6,0,32
As 3,3,4
As 3,3,5
As 1,1,3
As 2,2,3
As 6,6,3
V3 1,1,2
V3 1,1,6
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
.macro B1 a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro K8 a,b,c
str x\a,[x\b,x\c,lsl #3]
.endm
.macro Km a,b,c,d
Q \a,\b,\c,\d
.endm
.macro Kv a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro K9 a,b,c
Z \a,\b,\c
.endm
.macro BA a,b,c
add x\a,x\b,x\c
.endm
.macro gu a,b,c
sub x\a,x\b,x\c
.endm
.macro gw a,b,c
subs x\a,x\b,x\c
.endm
.macro BO a,b,c
mul x\a,x\b,x\c
.endm
.macro K3 a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro ie a,b,c,d
AM \a,\b,\c,\d
.endm
.macro Kx a,b,c
lsl x\a,x\b,#\c
.endm
.macro Ka a,b,c
asr x\a,x\b,#\c
.endm
.macro Kb a,b
mov x\a,#\b
.endm
.macro Kk0 a,b
mov x\a,x\b
.endm
.macro U8 a,b
cmp x\a,#\b
.endm
.macro YV a,b
cmp x\a,x\b
.endm
.macro V0
Ao 4,24
Kb 27,34
gw 27,27,4
Kg 27,27
Z 24,21,0x0F00
AF 25,21,1,12
Z 25,25,0x400
Kb 26,0
.endm
.macro gY
Ka 8,8,24
B1 9,25,6
ie 5,8,9,5
K9 6,6,1
.endm
.macro V2
B1 9,25,15
U8 9,1
Kb 4,1
csel x9,x9,x4,ge
BS 5,5,9
BA 4,14,15
K8 5,24,4
K9 15,15,1
.endm
.macro i6
B1 5,23,4
asr x5,x5,x27
Kx 5,5,24
.endm
.macro i7
K3 27,1,7,27
Km 6,7,17,16
K3 27,2,6,27
K3 27,3,7,27
Km 6,7,17,32
K3 27,4,6,27
K3 27,5,7,27
BA 8,16,26
.endm
.macro V5
BA 7,14,6
B1 8,24,7
BA 7,16,6
B1 9,24,7
BO 8,8,9
gY
.endm
.macro i8
BO 8,5,5
Ka 8,8,24
BO 8,8,6
Ka 8,8,24
BA 8,7,8
.endm
.macro V7
Kv 16,15,15,1
Kx 16,16,1
Kb 6,0
.endm
.macro V8
Kq 29,30,-64
P 22,23,16
P 24,25,32
P 26,27,48
.endm
.macro V9
Kv 17,22,26,7
Km 6,7,17,0
BO 27,0,6
i7
K8 27,23,8
Kv 9,26,26,1
Kx 9,9,1
BA 9,9,25
.endm
.macro Va
BO 10,15,8
umulh x11,x15,x8
Ka 12,15,63
K4 x12,x8
gu 11,11,12
K3 11,15,9,11
.endm
.macro Vb
Kv 29,19,25,7
Km 0,1,29,0
Km 2,3,29,16
Km 4,5,29,32
Kv 16,25,25,1
Kx 16,16,1
.endm
.macro Vc
B1 12,21,7
B1 13,24,7
gw 12,12,10
sbc x13,x13,x11
K8 12,21,7
K8 13,24,7
.endm
.macro Vd
K3 13,8,11,13
K3 13,9,12,13
K8 13,14,17
K9 10,10,96
K9 17,17,1
.endm
.macro Ve
BA 7,14,6
B1 8,24,7
BO 8,8,8
gY
.endm
.macro Vf
Ka 5,5,24
K8 5,25,26
K9 26,26,1
.endm
.macro Vg
AF 6,6,2048,12
R 6,6,24
U8 5,0
cneg x6,x6,lt
.endm
.macro Vh
BO 2,5,1
Ka 2,2,24
gu 2,0,2
BO 3,9,2
Ka 3,3,24
BA 3,1,3
.endm
.macro Vi
YV 27,24
csel x24,x27,x24,gt
.endm
.macro Vj
hN
Kk0 1,22
.endm
.macro Vk
BO 9,5,6
BS 9,9,8
BO 10,7,6
BS 10,10,8
.endm
.macro Vl
BA 4,25,26
B1 5,22,4
B1 6,23,26
B1 7,23,24
i8
.endm
.macro Vm
K9 7,7,1
U8 7,12
.endm
.macro Vn
U8 5,0
cneg x6,x5,lt
cmp x6,#2048,lsl #12
.endm
.macro Vo
Z1
V3 0,0,4
.endm
.macro Vp
BA 4,14,26
i6
Kb 6,0
.endm
.macro Vq
orr x5,x5,x6
sdiv x7,x5,x22
Kx 7,7,8
.endm
.macro Vr
K8 27,23,9
YV 25,26
.endm
.macro Vs
K9 26,26,1
YV 26,25
.endm
.macro Vt
Z 23,21,0x0A00
Kb 24,0
Kb 25,0
.endm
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
.macro YP
Kq 29,30,-64
q 22,23,16
q 24,25,32
q 26,27,48
.endm
.macro w
add x25,x21,#1,lsl #12
.endm
.macro v
add x24,x21,#0x0F00
.endm
.macro u
add x25,x25,#0x400
.endm
.macro YR
AF 29,21,1,12
Z 29,29,0x580
.endm
.macro YS
hN
.endm
.macro x
add x23,x21,#0x0A00
.endm
.macro gZ
o 24,25,32
o 22,23,16
.endm
.macro t
ld64b x8,[x17]
.endm
.macro i9
y 8,9,10,16
y 2,3,11,16
e 5,8,2,5
e 5,9,3,5
.endm
.macro YT
subs x0,xzr,x0
sbc x1,xzr,x1
.endm
.macro YO
c 13,9,12,13
str x13,[x14],#8
G 10,10,96
f 17,17,1
.endm
.macro gn
n 0,17
G 17,17,64
Zg
.endm
.macro YQ
ldr x8,[x10],#8
ldr x9,[x11],#8
e 5,8,9,5
f 6,6,1
.endm
.macro go
M 9,5,6
BS 9,9,8
M 10,7,6
BS 10,10,8
.endm
.macro gp
ldr x0,[x8],#104
O 0,24
j 24,0,24,gt
f 7,7,1
.endm
.macro gq
o 28,30,32
o 21,22,16
ldp x19,x20,[sp],#64
.endm
.macro z
gZ
ldp x29,x30,[sp],#64
.endm
.macro ia
C 4,1
j 9,9,4,ge
BS 5,5,9
d 5,13,15
.endm
.macro ib
hL
L 9,1
.endm
.macro s
G 6,6,1
.endm
.macro T6
Aq 8,10
Aq 2,11
e 5,8,2,5
.endm
.macro gr
M 10,8,9
h 11,8,9
.endm
.Lw48_div128_rnd:
A7 3,.Ly
U 4,0,63
O 4,1
E .Ly
U 7,0,63
As 5,0,7
g 5,5,7
k 6,5,2
tst x6,#0xC000000000000000
E .Ly
add x5,x5,x2,lsr #1
udiv x0,x5,x2
A 7,.L1H
neg x0,x0
.L1H:
ret
.Ly:
U 7,1,63
A 7,.L1u
YT
.L1u:
m 4,0,0
l 5,1,1
O 5,3
b.lo .L0u
b.hi .L23
O 4,2
b.ls .L0u
.L23:
A 3,.L21
Ao 4,3
C 5,72
g 5,5,4
A 1,.LE
Ao 4,1
C 6,66
hJ
.L21:
A 1,.L1o
hM
F .Lx
Ar 6,2,5
L 6,1024
b.lo .Lx
Ao 4,2
C 6,8
hJ
.L1o:
Ao 4,2
C 5,8
p 5,5,4
AG .L1Q
.LE:
L 5,64
F .L1V
Z2
Ar 2,2,5
Am 4,3,6
k 2,2,4
Z1
k 0,0,4
A7 2,.L8
C 0,1
b .LA
.L1V:
V 5,5,64
Ar 2,3,5
Ar 0,1,5
b .L8
.L1Q:
A7 1,.Lx
tst x0,#0xC000000000000000
b.eq .L8
R 0,0,2
R 2,2,2
b .L8
.Lx:
hM
F .L1X
Z2
Z1
k 0,0,4
hP
.L1X:
V 6,5,64
Ar 0,1,6
hP
.L8:
add x0,x0,x2,lsr #1
udiv x0,x0,x2
.LA:
A 7,.L1s
neg x0,x0
.L1s:
ret
.L0u:
C 0,0
ret
.p2align 4
.L0b:
C 16,0
.L3e:
H 3,19,16,7
H 14,1,16,7
I 4,5,3,0
I 6,7,3,16
I 8,9,3,32
.macro Qc d,a,b,c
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
.L2t:
Qc 13,0,16,32
Qc 15,0,16,32
hg
E .L2t
L 2,6
b.eq .L2W
I 4,5,3,48
I 6,7,3,64
I 8,9,3,80
C 17,3
.L3b:
Qc 13,48,64,80
Qc 15,48,64,80
hg
E .L3b
.L2W:
G 16,16,1
O 16,2
B .L3e
ret
.p2align 4
.L09:
Ao 4,24
C 17,34
p 17,17,4
Kg 17,17
x
v
w
u
YR
C 14,0
.L2T:
H 13,14,14,1
a 13,13,4
T 12,23,13
T 13,24,13
C 15,0
D 16,24
.L2j:
O 15,14
F .L2U
N 5,12,15
BQ 5,5,17
a 5,5,24
A 15,.L0q
hV
A 6,.L0U
.L2Z:
V1
E .L2Z
.L0U:
Jg x15,.L0q
T6
.L0q:
ib
ia
G 16,16,48
G 15,15,1
b .L2j
.L2U:
N 5,12,14
BQ 5,5,17
a 5,5,24
A 14,.L0f
D 10,29
D 11,13
R 6,14,1
A 6,.L0S
.L2C:
V1
E .L2C
.L0S:
Jg x14,.L0f
T6
.L0f:
U 5,5,24
d 5,25,14
G 14,14,1
L 14,6
B .L2T
D 0,17
ret
.p2align 4
.L0n:
Kq 29,30,-32
Kh 26,16
v
w
u
C 14,1
C 15,0
.L0x:
L 14,6
F .L4
H 16,14,14,1
a 16,16,1
V 17,14,1
.L39:
L 17,0
B .L2v
T 4,16,17
N 5,24,4
N4
A 6,.LH
sub x5,x5,x6,lsl #24
d 5,24,4
D 26,6
H 29,19,14,7
H 30,19,17,7
n 0,29
B8 8,9,30
Q 10,11,30,16
Q 12,13,30,32
e 0,26,8,0
e 1,26,9,1
e 2,26,10,2
e 3,26,11,3
e 4,26,12,4
e 5,26,13,5
B5 0,29
D 6,26
A 17,.LH
H 7,24,16,3
H 8,17,17,1
H 8,24,8,4
R 9,17,1
A 9,.L0T
.L2L:
B8 10,11,7
y 12,13,8,16
e 10,6,12,10
e 11,6,13,11
BU 10,11,7,16
f 9,9,1
E .L2L
.L0T:
Jg x17,.LH
Aq 11,7
Aq 13,8
e 11,6,13,11
str x11,[x7]
.LH:
V 17,17,1
b .L39
.L2v:
V 17,14,1
T 4,16,17
N 5,24,4
N 6,25,17
N 7,25,14
YY
L 6,0
AG .L2i
C 9,48
M 9,6,9
U 9,9,6
O 8,9
F .L2D
.L2i:
H 10,19,14,7
H 11,19,17,7
.irp off,0,16,32
ldp x0,x1,[x10,#\off]
ldp x2,x3,[x11,#\off]
stp x2,x3,[x10,#\off]
stp x0,x1,[x11,#\off]
.endr
G 15,15,1
L 15,80
F .L4
L 8,0
AG .L4
L 6,0
AG .L4
go
d 8,25,17
d 10,25,14
A 17,.L1x
H 11,24,16,3
H 12,17,17,1
H 12,24,12,4
D 13,17
.L2M:
Aq 0,11
Aq 1,12
str x1,[x11],#8
str x0,[x12],#8
f 13,13,1
E .L2M
.L1x:
d 9,24,4
G 12,14,1
L 12,6
F .L26
H 13,12,12,1
a 13,13,4
T 13,24,13
H 13,13,17,3
C 0,6
g 0,0,12
.L2b:
B8 1,2,13
M 3,5,2
U 3,3,24
g 3,1,3
M 11,9,3
U 11,11,24
T 11,2,11
BU 11,3,13,48
f 0,0,1
E .L2b
.L26:
L 10,0
AG .L4
L 14,1
V 4,14,1
j 14,4,14,gt
b .L0x
.L2D:
G 14,14,1
b .L0x
.L4:
B6 26,16
ldp x29,x30,[sp],#32
D 0,15
ret
.p2align 4
.L0a:
Kq 29,30,-48
q 22,23,16
q 24,25,32
D 0,20
YS
D 1,22
C 2,6
bl .L0b
x
C 24,0
C 25,0
.L2S:
H 29,19,25,7
I 0,1,29,0
I 2,3,29,16
I 4,5,29,32
H 16,25,25,1
a 16,16,1
C 14,0
.L2m:
H 17,22,14,7
I 6,7,17,0
M 15,0,6
c 15,1,7,15
I 6,7,17,16
c 15,2,6,15
c 15,3,7,15
I 6,7,17,32
c 15,4,6,15
c 15,5,7,15
T 8,16,14
d 15,23,8
H 9,14,14,1
a 9,9,1
T 9,9,25
d 15,23,9
O 25,14
E .L2A
O 15,24
j 24,15,24,gt
.L2A:
G 14,14,1
O 14,25
AG .L2m
G 25,25,1
L 25,6
B .L2S
bl .L09
gZ
ldp x29,x30,[sp],#48
ret
.p2align 4
.L1R:
YP
x
B8 0,1,23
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
.L3d:
N 0,23,7
N 1,9,7
c 2,4,1,0
d 2,23,7
d 0,9,7
stp x2,x0,[x8]
G 8,8,96
Z3
B .L3d
w
u
r 27,25,136
BQ 10,6,27
R 11,10,30
A7 11,.Ls
L 10,16
B .Ls
v
Ak 10,25,0
BQ 11,5,27
a 12,11,24
BS 12,12,10
Ak 12,24,96
r 0,23,104
Ki 0
a 0,0,24
e 0,11,12,0
U 13,0,24
L 13,16
B .Ls
Ak 13,25,8
G 8,23,192
G 9,24,192
C 7,10
.L2p:
y 0,1,8,96
Ki 0
a 2,0,24
BS 2,2,10
Ki 1
a 1,1,24
e 1,0,12,1
BS 3,1,13
BU 2,3,9,96
f 7,7,1
E .L2p
Za
.Ls:
C 24,0
C 7,12
D 8,23
.L2X:
gp
E .L2X
b .L2
.p2align 4
.L1S:
YP
x
AF 8,21,2,12
Z 9,8,0x500
D 10,23
C 7,72
L 3,3
E .L0s
.L3a:
hj
H 0,2,0,1
H 1,3,1,1
BU 0,1,10,16
f 7,7,1
E .L3a
b .L2h
.L0s:
hj
H 0,0,2,1
H 1,1,3,1
BU 0,1,10,16
f 7,7,1
E .L0s
.L2h:
C 24,0
C 7,12
D 8,23
.L2a:
gp
E .L2a
b .L2
.p2align 4
.L1:
YP
C 4,0
C 5,0
.L1l:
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
B .L1l
AF 0,21,1,12
G 0,0,1024
r 1,0,160
A 1,.L0N
D 22,19
x
R 26,4,17
A7 26,.Lh
b .L804_d64
.L0N:
r 20,0,184
R 26,4,13
G 0,20,1152
YS
D 1,22
C 2,12
bl .L0b
x
A7 26,.Lh
Zf
.L2d:
hT
.L2s:
gx
gz
AF 9,21,2,12
Ap 27,9,14
Ap 27,9,15
Z 9,9,0x500
Ap 8,9,14
Ap 8,9,15
O 25,26
E .L2y
Zc
.L2y:
Z0
AG .L2s
Z7
B .L2d
b .L6
.L804_d64:
Zf
.L1f:
hT
.L1g:
gx
a 13,13,20
gz
O 25,26
E .L1h
Zc
.L1h:
Z0
AG .L1g
Z7
B .L1f
b .L6
.Lh:
C 10,0
C 11,0
C 25,0
.L1i:
H 29,19,25,7
H 17,22,25,7
C 12,0
C 13,0
C 2,0
.L0V:
N 3,29,2
N 4,17,2
M 5,3,4
h 6,3,4
m 12,12,5
l 13,13,6
G 2,2,1
L 2,12
B .L0V
O 13,11
B .Lj
b.gt .L0W
O 12,10
b.ls .Lj
.L0W:
D 10,12
D 11,13
.Lj:
G 25,25,1
L 25,12
B .L1i
A 11,.LR
Ao 4,11
C 5,72
g 14,5,4
b .L7
.LR:
A 10,.L06
Ao 4,10
C 5,8
p 14,5,4
Kg 14,14
b .L7
.L06:
C 14,0
.L7:
C 15,64
g 15,15,14
Zf
.L1j:
H 29,19,25,7
C 26,0
.L1k:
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
hC
I 3,4,29,32
I 5,6,17,32
hC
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
hB
I 3,4,29,80
I 5,6,17,80
hB
m 9,0,7
l 10,1,8
A 14,.Lk
L 14,64
F .LO
Ar 0,0,14
Am 3,1,15
k 0,0,3
Ar 7,7,14
Am 3,8,15
k 7,7,3
Ar 9,9,14
Am 3,10,15
k 9,9,3
b .Lk
.LO:
V 3,14,64
BQ 0,1,3
BQ 7,8,3
BQ 9,10,3
.Lk:
H 11,16,26,3
H 12,26,26,1
a 12,12,5
H 12,12,25,3
Ap 9,23,11
Ap 9,23,12
AF 13,21,2,12
Ap 0,13,11
Ap 0,13,12
Z 13,13,0x500
Ap 7,13,11
Ap 7,13,12
O 25,26
E .L0X
O 9,24
j 24,9,24,gt
.L0X:
Z0
AG .L1k
Z7
B .L1j
.L6:
L 28,2
E .L2
B6 0,56
A7 0,.L2
AF 0,21,1,12
Z 0,0,0x400
r 0,0,144
A7 0,.L2
C 22,0
.L2u:
D 25,22
C 8,104
M 9,22,8
T 11,23,9
ldr x6,[x11],#104
G 7,22,1
.L2V:
ldr x10,[x11],#104
O 10,6
F .L2O
D 6,10
D 25,7
.L2O:
Z3
B .L2V
O 25,22
b.eq .L28
H 16,19,22,7
H 17,19,25,7
gy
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
.L2l:
N 0,9,22
N 1,9,25
d 1,9,22
d 0,9,25
G 9,9,96
f 7,7,1
E .L2l
.L28:
G 22,22,1
L 22,11
B .L2u
.L2:
Ao 4,24
C 27,34
p 27,27,4
Kg 27,27
v
w
u
Ak 27,25,136
YR
C 26,0
D 12,23
D 13,24
.L2f:
C 15,0
D 16,24
.L38:
O 15,26
F .L2o
N 5,12,15
Ki 5
a 5,5,24
A 15,.L0v
hV
A 6,.L2K
.L2x:
V1
E .L2x
.L2K:
Jg x15,.L0v
T6
.L0v:
hL
BS 5,5,9
d 5,13,15
G 16,16,96
G 15,15,1
b .L38
.L2o:
N 5,12,26
Ki 5
a 5,5,24
A 26,.L0d
D 10,29
D 11,13
R 6,26,1
A 6,.L25
.L1M:
V1
E .L1M
.L25:
Jg x26,.L0d
T6
.L0d:
U 5,5,24
L 5,16
B .LJ
d 5,25,26
G 12,12,96
G 13,13,96
YZ
B .L2f
Za
.LJ:
Kq 19,20,-64
q 21,22,16
q 28,30,32
v
w
u
YR
C 26,0
D 19,23
D 20,24
.L0P:
C 22,0
D 28,24
.L0Q:
O 22,26
F .LG
N 5,19,22
hq
.L0R:
O 6,22
F .L05
N 8,29,6
N 9,28,6
hQ
b .L0R
.L05:
hS
d 4,29,22
N 2,25,22
L 2,1
C 4,1
j 2,2,4,ge
hU
d 0,20,22
G 28,28,96
G 22,22,1
b .L0Q
.LG:
N 5,19,26
hq
.L02:
O 6,26
F .LK
N 8,29,6
N 9,20,6
hQ
b .L02
.LK:
hS
L 4,256
F .LN
A 26,.Ld
B6 15,0
C 12,0
V 22,26,1
.L01:
N 5,20,22
N4
A 6,.Lc
C 12,1
hW
H 16,15,26,7
H 17,15,22,7
C 7,0
.LY:
N 8,16,7
N 9,17,7
e 8,6,9,8
d 8,16,7
Z3
B .LY
sub x5,x5,x6,lsl #24
d 5,20,22
A 22,.Lc
H 16,22,22,1
a 16,16,5
T 16,24,16
C 7,0
.L00:
N 8,20,7
N 9,16,7
e 8,6,9,8
d 8,20,7
G 7,7,1
O 7,22
B .L00
.Lc:
f 22,22,1
F .L01
A 12,.Ld
gq
o 26,27,48
z
b .L1
.Ld:
L 4,1
C 5,1
j 4,4,5,ge
.LN:
d 4,25,26
G 19,19,96
G 20,20,96
YZ
B .L0P
C 4,0
C 6,0
.L03:
N 5,25,6
O 5,4
j 4,5,4,gt
s
L 6,12
B .L03
Ao 5,4
C 27,34
p 27,27,5
Kg 27,27
Ak 27,25,136
A 27,.LL
C 6,0
C 7,1
.L04:
N 5,25,6
Ki 5
L 5,1
j 5,5,7,ge
d 5,25,6
s
L 6,12
B .L04
.LL:
gq
Za
.p2align 4
.Lr:
Ak 24,23,152
AF 0,6,2048,12
R 0,0,24
A7 0,.LT
.LV:
D 20,6
sub x5,x5,x6,lsl #24
d 5,25,26
H 16,19,24,7
H 17,19,26,7
hZ
e 4,20,12,4
e 5,20,13,5
e 6,20,14,6
e 7,20,15,7
Zg
G 17,17,64
hZ
B5 0,16
A 26,.L0o
D 16,25
H 17,26,26,1
a 17,17,5
T 17,22,17
R 9,26,1
A 9,.L2F
.L2N:
B8 0,1,16
y 2,3,17,16
e 0,20,2,0
e 1,20,3,1
BU 0,1,16,16
f 9,9,1
E .L2N
.L2F:
Jg x26,.L0o
Aq 0,16
Aq 2,17
e 0,20,2,0
str x0,[x16]
.L0o:
ret
.LT:
hW
b .LV
.p2align 4
.globl w48_dq_p6_copy_ls64_asm
w48_dq_p6_copy_ls64_asm:
D 16,0
D 17,1
A 2,.L2r
hX
T 12,4,12
T 13,5,13
T 14,6,14
T 15,7,15
B5 8,16
G 16,16,128
B5 0,16
V 17,17,64
hX
V 16,16,64
B5 8,16
G 16,16,128
Zg
G 17,17,64
C 10,20
b .L0t
.L2r:
C 10,24
.L0t:
gn
f 10,10,1
E .L0t
A 3,.L24
D 16,4
D 17,5
D 10,3
.L2Y:
gn
f 10,10,1
E .L2Y
.L24:
ret
.p2align 4
.globl w48_hnf_lll12_ls64_asm
w48_hnf_lll12_ls64_asm:
Kq 29,30,-96
q 19,20,16
q 21,22,32
q 23,24,48
q 25,26,64
q 27,28,80
D 19,0
D 20,1
D 21,2
AF 5,21,1,12
G 5,5,1024
Ak 20,5,184
G 6,20,1152
r 7,6,8
A7 7,.L8d_nd
r 7,6,0
C 8,1
a 8,8,20
O 7,8
E .L8d_nd
C 8,0
C 9,0
.L0Y:
C 10,0
.L07:
ldr x11,[x6],#8
O 9,10
E .L0Z
As 11,11,7
.L0Z:
k 8,8,11
G 10,10,1
L 10,12
B .L07
G 9,9,1
L 9,12
B .L0Y
L 8,0
cset x8,eq
b .L10
.L8d_nd:
C 8,0
.L10:
Ak 8,5,160
A7 3,.L1T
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
.L2k:
B5 8,5
G 5,5,64
f 6,6,1
E .L2k
C 5,1
C 6,2
.L2n:
a 7,6,7
H 7,7,6,3
Ap 5,19,7
s
L 6,12
B .L2n
B8 8,9,29
I 10,11,29,16
C 12,0
C 13,1
C 14,1
a 14,14,50
.L2J:
U 16,9,63
As 5,8,16
As 6,9,16
p 5,5,16
sbc x6,x6,x16
U 17,11,63
As 7,10,17
As 15,11,17
p 7,7,17
sbc x15,x15,x17
k 22,6,15
A7 22,.L1W
O 5,14
ccmp x7,x14,#2,ls
b.ls .LI
.L1W:
O 6,15
b.hi .L0c
b.lo .L1Z
O 5,7
b.hs .L0c
.L1Z:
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
.L0c:
k 22,7,15
A 22,.LI
A 6,.L0j
Ao 22,6
C 23,66
g 22,23,22
L 22,64
F .L0j
C 23,64
g 23,23,22
Ar 24,5,22
Am 25,6,23
k 24,24,25
Ar 25,7,22
Am 26,15,23
k 25,25,26
A 25,.L1P
udiv x26,x24,x25
b .L5
.L1P:
R 24,5,32
a 25,6,32
k 24,24,25
udiv x26,x24,x7
a 26,26,32
A7 26,.L5
C 26,1
b .L5
.L0j:
udiv x26,x5,x7
tbnz x7,#63,.L5
tbnz x7,#62,.L5
e 24,26,7,5
T 24,24,24
O 24,7
cinc x26,x26,hi
.L5:
A 26,.LI
As 22,16,17
A 22,.L1q
sub x26,xzr,x26
.L1q:
M 22,26,10
umulh x23,x26,x10
c 23,26,11,23
L 26,0
F .L1U
g 23,23,10
.L1U:
p 8,8,22
sbc x9,x9,x23
e 12,26,13,12
b .L2J
.LI:
D 22,8
D 23,12
D 24,10
D 25,13
.L2c:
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
b.hi .L0e
b.lo .L1I
O 8,10
b.hs .L0e
.L1I:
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
.L0e:
k 4,10,11
A 4,.L0l
M 0,22,24
h 1,22,24
M 4,23,25
h 5,23,25
m 0,0,4
l 1,1,5
D 2,10
D 3,11
bl .Lw48_div128_rnd
A 0,.L0l
e 22,0,24,22
e 23,0,25,23
b .L2c
.L0l:
stp x22,x23,[x19]
i 24,25,19,128
M 4,22,25
h 5,22,25
M 6,23,24
h 7,23,24
p 4,4,6
sbc x5,x5,x7
R 28,5,63
B8 26,27,29
C 14,2
.L2R:
a 15,14,4
T 15,29,15
B8 8,9,15
M 0,8,25
umulh x1,x8,x25
U 4,25,63
K4 x4,x8
g 1,1,4
c 1,9,25,1
A 28,.L1J
YT
.L1J:
hD
D 16,0
M 0,8,23
umulh x1,x8,x23
U 4,23,63
K4 x4,x8
g 1,1,4
c 1,9,23,1
A7 28,.L1K
YT
.L1K:
hD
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
B .L2R
C 28,10
.L1L:
C 4,0
C 5,0
.L2g:
H 6,19,5,7
C 7,6
.L2I:
ldr x8,[x6],#8
L 8,0
cneg x8,x8,lt
O 8,4
j 4,8,4,gt
f 7,7,1
E .L2I
Zh
B .L2g
A 4,.L0m
Ao 5,4
Z2
L 6,14
AG .L0m
f 22,6,21
Kg 22,22
C 23,8
L 6,21
Kg 23,23
AF 14,21,1,12
Z 14,14,0x600
C 5,0
.L2q:
H 6,19,5,7
H 7,14,5,6
I 8,9,6,0
BQ 8,8,22
BQ 9,9,22
i 8,9,7,0
I 8,9,6,16
Am 8,8,23
Am 9,9,23
i 8,9,7,16
I 8,9,6,32
Am 8,8,23
Am 9,9,23
i 8,9,7,32
Zh
B .L2q
Z 15,21,0x0A00
C 24,0
C 5,0
.L2Q:
H 6,14,5,6
I 0,1,6,0
I 2,3,6,16
I 4,10,6,32
H 16,5,5,1
a 16,16,1
C 7,0
.L30:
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
E .L2P
Zc
.L2P:
G 7,7,1
O 7,5
AG .L30
Zh
B .L2Q
bl .L09
bl .L0n
f 28,28,1
E .L1L
.L0m:
bl .L0a
D 27,0
bl .L0n
bl .L0a
D 27,0
.L3f:
YS
v
w
u
AF 28,21,1,12
Z 28,28,0x500
C 26,6
.L2e:
H 14,19,26,7
C 15,0
.L2B:
H 16,22,15,7
I 2,3,14,0
I 4,5,16,0
M 0,2,4
h 1,2,4
M 6,3,5
h 7,3,5
m 0,0,6
l 1,1,7
A 27,.L2H
C 6,64
g 6,6,27
Ar 0,0,27
Am 7,1,6
k 0,0,7
Ki 1
.L2H:
A 15,.L1w
hH
.L2w:
N 8,16,6
N 9,28,6
G 7,28,64
N 10,7,6
M 11,8,9
umulh x12,x8,x9
U 13,8,63
K4 x13,x9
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
B .L2w
.L1w:
d 0,28,15
G 7,28,64
d 1,7,15
G 15,15,1
L 15,6
B .L2B
C 15,5
.L3c:
N 0,28,15
G 7,28,64
N 1,7,15
N 2,25,15
hU
A 0,.L0w
D 8,0
H 16,19,15,7
.irp off,0,16,32
ldp x9,x10,[x14,#\off]
ldp x11,x12,[x16,#\off]
e 9,8,11,9
e 10,8,12,10
stp x9,x10,[x14,#\off]
.endr
A 15,.L0w
hH
.L2z:
N 9,16,6
N 10,25,6
M 9,9,10
U 9,9,24
gr
N 12,28,6
G 7,28,64
N 13,7,6
p 12,12,10
sbc x13,x13,x11
d 12,28,6
d 13,7,6
s
O 6,15
B .L2z
.L0w:
f 15,15,1
F .L3c
YZ
B .L2e
.L1T:
C 27,0
C 28,2
hO
Ak 3,23,144
L 3,2
b.eq .L2E
L 3,3
F .L27
bl .L1
b .L0k
.L2E:
bl .L1R
b .L0k
.L27:
bl .L1S
.L0k:
Z 22,21,0x0F00
hO
Ak 20,23,184
.L1r:
D 29,27
str xzr,[x23,#152]
C 9,60
L 28,2
E .Li
r 10,23,144
A7 10,.Li
C 9,48
.Li:
Ak 9,23,176
C 24,1
G 25,22,96
.Lp:
L 24,12
F .L1p
V 26,24,1
N 5,25,26
N4
A 6,.L20
bl .Lr
N 5,25,26
.L20:
N 6,23,26
N 7,23,24
YY
ldr x9,[x23,#176]
M 9,6,9
U 9,9,6
O 8,9
B .L1A
f 26,26,1
B .L22
.L2G:
N 5,25,26
N4
A 6,.L1v
bl .Lr
.L1v:
f 26,26,1
F .L2G
.L22:
G 24,24,1
G 25,25,96
b .Lp
.L1A:
ha
G 27,27,1
L 27,650
F .L9
hI
AG .L0r
ho
A 26,.L0p
hd
A 12,.L1y
.L1N:
hY
E .L1N
.L1y:
Jg x26,.L0p
he
.L0p:
hR
F .L0i
hn
.macro YN
hA
.endm
C 13,12
g 13,13,12
R 12,13,1
A 12,.L0O
.L29:
YN
YN
f 12,12,1
E .L29
.L0O:
Jg x13,.L0i
YN
.L0i:
r 4,23,136
L 4,0
C 5,16
C 6,1
j 5,5,6,gt
O 10,5
B .L0r
g 4,27,29
tst x4,#255
E .L1z
.L0r:
bl .L1
.L1z:
L 24,1
AG .Lp
V 24,24,1
V 25,25,96
b .Lp
.L1p:
f 28,28,1
b.eq .Ln
g 4,27,29
r 5,23,144
A7 5,.L1O
A 4,.Ln
b .L1t
.L1O:
L 4,16
B .Ln
.L1t:
bl .L1
b .L1r
.Ln:
r 4,23,144
A7 4,.L9
O 27,29
E .L1Y
r 4,23,152
A 4,.L15
.L1Y:
bl .L1
.L15:
C 28,0
C 24,1
.L8d_lp:
L 24,12
F .L9
L 28,16
F .L9
hF
V 26,24,1
.L14:
N 5,25,26
N4
A 6,.L13
bl .Lr
.L13:
f 26,26,1
F .L14
N 8,23,24
C 10,0
.L1m:
N 5,25,10
N 6,23,10
hG
T 8,8,7
G 10,10,1
O 10,24
B .L1m
C 26,0
.L1n:
N 6,23,26
a 9,6,7
g 9,9,6
U 9,9,7
O 8,9
B .L08
N 5,25,26
hG
g 8,8,7
G 26,26,1
O 26,24
B .L1n
G 24,24,1
b .L8d_lp
.L08:
D 29,26
.L16:
V 26,24,1
hF
N 5,25,26
N 6,23,26
N 7,23,24
YY
ha
hI
AG .L11
ho
A 26,.Ll
hd
A 12,.L1a
.L1e:
hY
E .L1e
.L1a:
Jg x26,.Ll
he
.Ll:
hR
F .L1b
hn
C 13,12
g 13,13,12
.L1c:
hA
f 13,13,1
E .L1c
.L1b:
L 10,16
F .L12
.L11:
bl .L1
.L12:
D 24,26
O 24,29
b.gt .L16
G 28,28,1
G 27,27,1
C 4,1
O 29,4
j 24,29,4,gt
b .L8d_lp
.L9:
D 0,27
o 27,28,80
o 25,26,64
o 23,24,48
o 21,22,32
o 19,20,16
ldp x29,x30,[sp],#96
ret
