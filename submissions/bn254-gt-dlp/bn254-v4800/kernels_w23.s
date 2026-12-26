.arch armv8.7-a+ls64
.text
.macro Et a,c,e
and x\a,x\c,#\e
.endm
.macro Es a,c,e
ldr x\a,[x\c],#\e
.endm
.macro R a
b.ne \a
.endm
.macro f a
b.eq \a
.endm
.macro Y a
b.lo \a
.endm
.macro i a,c
cbnz x\a,\c
.endm
.macro AS a,c,e,f
adds x\a,x\c,x\e,lsl #\f
.endm
.macro a a,c
adr x\a,\c
.endm
.macro X a,c
ld64b x\a,[x\c]
.endm
.macro x a,c,e
ldrsh x\a,[x\c,#\e]
.endm
.macro D a,c
cbz x\a,\c
.endm
.macro A7 a,c,e
stp x\a,x\c,[sp,#-\e]!
.endm
.macro AR a,c,e
ldp x\a,x\c,[sp],#\e
.endm
.macro y a,c,e
adds x\a,x\c,#\e
.endm
.macro N a,c,e
add x\a,x\c,x\e
.endm
.macro T a,c,e
adds x\a,x\c,x\e
.endm
.macro M a,c,e
adcs x\a,x\c,x\e
.endm
.macro W a,c,e
sub x\a,x\c,x\e
.endm
.macro e a,c,e
subs x\a,x\c,x\e
.endm
.macro P a,c,e
sbcs x\a,x\c,x\e
.endm
.macro h a,c,e
umulh x\a,x\c,x\e
.endm
.macro U a,c,e,f
madd x\a,x\c,x\e,x\f
.endm
.macro A0 a,c,e,f
msub x\a,x\c,x\e,x\f
.endm
.macro A a,c
mov x\a,x\c
.endm
.macro F a,c,e
ldr x\a,[x\c,#\e]
.endm
.macro A8 a,c,e
str x\a,[x\c,#\e]
.endm
.macro C a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro Q a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro Z a,c
ldr x\a,[sp,#\c]
.endm
.macro AD a,c
str x\a,[sp,#\c]
.endm
.macro I a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro G a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro L a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro E a,c,e
add x\a,x\c,#\e
.endm
.macro J a,c,e
subs x\a,x\c,#\e
.endm
.macro S a,c,e,f
add x\a,x\c,x\e,lsl #\f
.endm
.macro V a,c,e
lsr x\a,x\c,#\e
.endm
.macro c a,c,e,f
extr x\a,x\c,x\e,#\f
.endm
.macro q a,c
cmp x\a,x\c
.endm
.macro As a,c
adcs x\a,x\c,xzr
.endm
.macro v a,c
adc x\a,x\c,xzr
.endm
.macro A1 a,c,e,f
ldp x\a,x\c,[x\e],#\f
.endm
.macro CB
A1 0,1,9,16
A1 2,3,9,16
A1 4,5,9,16
A1 6,7,9,16
staddb w10,[x0]
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
.endm
.macro At a,c,e,f
stp x\a,x\c,[x\e],#\f
.endm
.macro A5 a,c,e
str x\a,[x\c],#\e
.endm
.macro A2 a,c,e,f
csel x\a,x\c,x\e,\f
.endm
.macro m a,c
cmp x\a,#\c
.endm
.macro O a,c,e
orr x\a,x\c,x\e
.endm
.macro AL a,c
clz x\a,x\c
.endm
.macro Ag a,c
sbcs x\a,x\c,xzr
.endm
.macro Cq
G 19,20,16
G 21,22,32
G 23,24,48
G 25,26,64
.endm
.macro CL
Cq
G 27,28,80
.endm
.macro AM
A7 29,30,96
CL
.endm
.macro Ci
I 27,28,80
I 25,26,64
I 23,24,48
I 21,22,32
I 19,20,16
.endm
.macro AN
Ci
AR 29,30,96
.endm
.macro H a,c
mov x\a,#\c
.endm
.macro CJ a,c,e
mul x\a,x\c,x\e
.endm
.macro s a,c,e
eor x\a,x\c,x\e
.endm
.macro K a
.p2align 4
.globl \a
\a:
.endm
.macro g a
mov x\a,xzr
.endm
.macro w a,c
At \a,\c,26,16
.endm
.macro AZ a
adc x\a,xzr,xzr
.endm
.macro EC a,c,e,f
CJ \a,\c,\e
h \f,\c,\e
.endm
.macro AQ a,c,e,f
AL \a,\c
H \e,\f
W \a,\e,\a
.endm
.macro Cn
G 23,24,32
G 25,26,48
G 27,28,64
G 29,30,80
.endm
.macro AF a,c,e,f
M \a,\a,\c
M \e,\e,\f
.endm
.macro Aa
J 30,30,1
.endm
.macro Au a,c,e,f,g
As \a,\a
As \c,\c
v \e,\e
w \f,\g
.endm
.macro l a,c
EC 10,\a,\c,11
.endm
.macro Cw
N 0,16,14
cmp x16,#0
A2 16,0,16,lt
A5 16,13,8
J 12,12,1
.endm
.macro Cy
Z 16,104
Q 20,21,16,0
Q 22,23,16,16
Q 24,25,16,32
.endm
.macro AH a
add sp,sp,\a
.endm
.macro A9 a,c
asr \a,\c,#32
.endm
.macro Ab a
sub sp,sp,\a
.endm
.macro Cc a
and x15,\a,#0x3fffffff
.endm
.macro D4
s 13,5,25
s 14,6,26
s 15,7,27
s 16,8,28
O 13,13,14
O 15,15,16
O 13,13,15
.endm
.macro C8
v 13,11
T 6,6,12
v 12,13
.endm
.macro Aq
A0 3,0,1,2
CJ 1,1,3
.endm
.macro D6
s 11,5,25
s 12,6,26
s 13,7,27
O 11,11,12
O 11,11,13
.endm
.macro C9
H 14,63
W 14,14,9
.endm
.macro CS
v 13,11
T 7,7,12
v 12,13
.endm
.macro CA
T 5,5,10
v 12,11
.endm
.macro Ar
C 5,6,19,0
.endm
.macro AY
C 5,6,21,0
.endm
.macro Df
T 5,6,10
v 13,11
T 5,5,12
v 12,13
.endm
.macro Dg
T 10,10,10
M 11,11,11
M 12,12,12
.endm
.macro DX
F 0,19,0
bl _w23_mont_inv64_asm
A 22,0
Ar
.endm
.macro CH
A 0,21
A 1,21
A 2,21
A 3,19
A 4,22
.endm
.macro AO a,c
mul x27,x\a,x\c
h 28,\a,\c
T 22,22,27
adc x23,x23,x28
.endm
.macro Ck
M 4,4,12
M 5,5,13
M 6,6,14
.endm
.macro E1
T 0,0,8
M 1,1,9
M 2,2,10
M 3,3,11
.endm
.macro E8
X 0,9
.endm
.macro E9
C 0,1,9,0
C 2,3,9,16
C 4,5,9,32
C 6,7,9,48
.endm
.macro DA a,c,e,f,g,i
V 3,16,\f
c 3,3,11,\e
c 3,3,10,\c
c 3,3,28,\a
C 19,17,17,\g
L 9,23,3
\i
br x0
.endm
.macro AJ a,c,e,f,g,i,j
I 2,4,\a
N 24,24,2
N 25,25,4
DA \c,\e,\f,\g,\i,\j
.endm
.macro AK a,c
C 4,5,0,\a
G 4,5,\c
.endm
.macro o a,c,e,f,g,i
K \a
cbz x2,.L_\a\()_r
Ab #320
G 29,30,0
CL
G 1,2,96
C 4,5,0,216
G 4,5,112
F 4,0,232
ldr w5,[x0,#0]
lsl x5,x5,#32
G 4,5,128
ldp w4,w5,[x0,#8]
lsl x4,x4,#32
lsl x5,x5,#32
G 4,5,144
C 4,5,0,256
G 4,5,160
C 4,5,0,240
G 4,5,176
C 26,27,0,64
AK 80,192
AK 96,208
AK 112,224
AK 128,240
AK 144,256
AK 160,272
AK 176,288
F 23,0,192
AK 200,304
C 22,30,0,16
Et 20,22,0xffffffff00000000
Et 12,30,0xffffffff00000000
adr x29,.L_\a\()_m
b .L_\a\()_p
.L_\a\()_u:
I 1,2,96
J 2,2,1
b.eq .L_\a\()_t
E 1,1,88
G 1,2,96
.L_\a\()_p:
F 3,1,8
m 3,0
b.lt .L_\a\()_u
C 16,14,1,16
C 15,8,1,32
m 15,0
b.le .L_\a\()_u
e 16,3,16
b.lt .L_\a\()_u
C 10,11,1,48
C 24,25,1,64
F 17,1,80
I 4,5,112
I 6,9,128
A9 x0,x8
A0 10,4,0,10
A9 x1,x10
A0 11,5,0,11
A0 11,6,1,11
A9 x2,x11
I 4,5,160
I 6,7,176
U 24,0,4,24
U 25,0,5,25
U 24,1,6,24
U 25,1,7,25
I 4,5,304
U 24,2,4,24
U 25,2,5,25
I 4,5,144
c 28,8,9,32
c 10,10,4,32
c 11,11,5,32
DA \c,\e,\f,\g,0,\i
.p2align 4
.L_\a\()_m:
e 16,16,14
b.lt .L_\a\()_u
N 14,14,15
AS 28,28,28,32
b.cs .L_\a\()_1
AS 10,10,10,32
b.cs .L_\a\()_01
AS 11,11,11,32
b.cs .L_\a\()_001
N 24,24,26
N 25,25,27
DA \c,\e,\f,\g,0,\i
.L_\a\()_001:
AJ 192,\c,\e,\f,\g,16,\i
.L_\a\()_01:
AS 11,11,30,32
b.cs .L_\a\()_011
AJ 208,\c,\e,\f,\g,32,\i
.L_\a\()_011:
AJ 224,\c,\e,\f,\g,48,\i
.L_\a\()_1:
AS 10,10,22,32
b.cs .L_\a\()_11
T 11,11,20
b.cs .L_\a\()_101
AJ 240,\c,\e,\f,\g,64,\i
.L_\a\()_101:
AJ 256,\c,\e,\f,\g,80,\i
.L_\a\()_11:
T 11,11,12
b.cs .L_\a\()_111
AJ 272,\c,\e,\f,\g,96,\i
.L_\a\()_111:
AJ 288,\c,\e,\f,\g,112,\i
.L_\a\()_t:
Ci
I 29,30,0
AH #320
.L_\a\()_r:
ret
.endm
.macro DB a,c
o w5_dl3_666_11_\a,58,58,58,26,\c
o w5_dl3_655_11_\a,58,59,59,26,\c
o w5_dl3_555_11_\a,59,59,59,26,\c
o w5_dl3_554_11_\a,59,59,60,26,\c
o w5_dl3_544_11_\a,59,60,60,26,\c
o w5_dl3_444_11_\a,60,60,60,26,\c
o w5_dl3_444_10_\a,60,60,60,27,\c
o w5_dl3_443_10_\a,60,60,61,27,\c
o w5_dl3_433_10_\a,60,61,61,27,\c
o w5_dl3_333_10_\a,61,61,61,27,\c
o w5_dl3_333_9_\a,61,61,61,28,\c
o w5_dl3_332_8_\a,61,61,62,29,\c
o w5_dl3_322_8_\a,61,62,62,29,\c
.p2align 4
.globl v4300_k3_s4_\a
v4300_k3_s4_\a:
o w5_dl3_8k_\a,61,61,62,32,\c
.endm
.macro j a,c
F 16,29,\a
add x16,x16,\c,lsl #6
X 8,16
N 0,0,8
N 1,1,9
N 2,2,10
N 3,3,11
N 4,4,12
N 5,5,13
N 6,6,14
.endm
.macro k a,c
C 8,9,30,\c
umulh x16,\a,x9
msub \a,x16,x8,\a
.endm
.macro Cf a,c,e,f,g,i
G 19,20,\a
G 21,22,\c
G 23,24,\e
G 25,26,\f
G 27,28,\g
G 29,30,\i
.endm
.macro Cg a,c,e,f,g,i
I 19,20,\a
I 21,22,\c
I 23,24,\e
I 25,26,\f
I 27,28,\g
I 29,30,\i
.endm
.macro Dz
A 26,0
A 30,1
A 27,2
A 28,3
A 29,4
.endm
.macro Ai
Ab #160
Cf 64,80,96,112,128,144
Dz
.endm
.macro AV a
Cg 64,80,96,112,128,144
AH #160
\a:
ret
.endm
.macro C2
Ab #128
Cf 32,48,64,80,96,112
Dz
A 20,5
g 19
.endm
.macro Am
X 8,17
E1
.endm
.macro Dh
Am
adc x4,x4,x12
.endm
.macro Di
Am
M 4,4,12
adc x5,x5,x13
.endm
.macro Ce
Am
M 4,4,12
M 5,5,13
adc x6,x6,x14
.endm
.macro Ae
Am
Ck
adc x7,x7,x15
.endm
.macro DD
Am
Ck
M 7,7,15
.endm
.macro Af
DD
F 8,17,64
adc x22,x22,x8
.endm
.macro Ad
DD
C 8,9,17,64
M 22,22,8
adc x23,x23,x9
.endm
.macro E2
e 0,0,8
P 1,1,9
P 2,2,10
P 3,3,11
.endm
.macro Ak a
E 25,25,32
V 25,25,56
E 17,28,128
S 17,17,25,\a
X 8,17
E2
.endm
.macro EI
Ak 6
sbc x4,x4,x12
.endm
.macro EJ
Ak 6
P 4,4,12
sbc x5,x5,x13
.endm
.macro EK
Ak 6
P 4,4,12
P 5,5,13
sbc x6,x6,x14
.endm
.macro Cl
P 4,4,12
P 5,5,13
P 6,6,14
.endm
.macro DI
Ak 6
Cl
sbc x7,x7,x15
.endm
.macro DC
Ak 7
Cl
P 7,7,15
.endm
.macro Cj
F 15,28,0
h 25,16,15
V 15,16,30
.endm
.macro EG a,c,e
Et 15,16,0x3fffffff
ldp x17,\c,[x29,#0]
S 17,17,15,\e
X 0,17
Cj
add x17,\c,x15,lsl #\e
\a
.endm
.macro DF
Et 15,16,0x3fffffff
C 17,19,29,0
S 17,17,15,7
X 0,17
.endm
.macro DE a
Cj
S 17,19,15,7
\a
.endm
.macro AX a,c,e,f,g,i
Cc \i
ldp x17,\c,[x29,#\f]
S 17,17,15,\e
\a
F 15,28,\g
umulh x15,\i,x15
N 25,25,15
lsr x15,\i,#30
add x17,\c,x15,lsl #\e
\a
.endm
.macro z a,c,e,f,g,i,j
A1 16,24,27,16
AX \a,\c,\e,\f,\g,x16
AX \a,\c,\e,\i,\j,x24
.endm
.macro CV a,c,e,f,g
Es 16,27,8
AX \a,\c,\e,\f,\g,x16
.endm
.macro CC a,c,e
A1 16,24,27,16
EG \a,\c,\e
AX \a,\c,\e,16,8,x24
z \a,\c,\e,32,16,48,24
.endm
.macro DT
CC Dh,x23,6
CV Dh,x23,6,64,32
EI
.endm
.macro DK
CC Di,x23,6
z Di,x23,6,64,32,80,40
EJ
.endm
.macro DS
CC Ce,x23,6
z Ce,x23,6,64,32,80,40
CV Ce,x23,6,96,48
EK
.endm
.macro CW a,c,e,f
Cc \f
F 17,29,\a
S 17,17,15,6
Ae
F 15,28,\e
umulh x15,\f,x15
N 25,25,15
lsr x15,\f,#30
F 17,29,\c
S 17,17,15,6
Ae
.endm
.macro CX a,c,e,f,g,i
A1 16,24,27,16
CW \a,\c,\e,x16
CW \f,\g,\i,x24
.endm
.macro AB a,c
lsl \a,\a,x22
lsr x16,\c,x15
orr \a,\a,x16
.endm
.macro CD a
V 21,19,6
S 21,26,21,3
Et 22,19,63
g 23
D 22,\a
H 15,64
W 15,15,22
.endm
.macro C4
C 8,9,21,0
C 10,11,21,16
C 12,13,21,32
.endm
.macro C0
T 8,8,0
M 9,9,1
M 10,10,2
M 11,11,3
M 12,12,4
.endm
.macro C1
Q 8,9,21,0
Q 10,11,21,16
Q 12,13,21,32
.endm
.macro CE a,c,e,f
\a:
ldr x16,[x17]
y 16,16,1
A5 16,17,8
b.cs \a
\c:
N 19,19,20
J 30,30,1
R \e
Cg 32,48,64,80,96,112
AH #128
\f:
ret
.endm
.macro DO a,c
umulh x16,\c,x20
V 16,16,56
msub \a,x16,x19,\c
.endm
.macro AW a,c,e,f
umulh x16,\c,\f
madd \a,\c,\e,\a
msub \a,x16,x19,\a
.endm
.macro A3 a,c,e
DO \a,\c
AW \a,\e,x21,x22
.endm
.macro AI a,c,e,f
A3 \a,\c,\e
AW \a,\f,x23,x24
.endm
.macro CT a,c,e,f,g
AI \a,\c,\e,\f
AW \a,\g,x29,x30
.endm
.macro C3
g 19
g 20
g 21
.endm
.macro Az
T 0,0,19
M 1,1,20
M 2,2,21
.endm
.macro CU
A 19,3
A 20,4
A 21,5
.endm
.macro CP a
D 2,\a
Ab #96
Cf 0,16,32,48,64,80
A 26,0
A 27,1
A 28,2
A 19,3
F 20,4,0
C 21,22,4,8
.endm
.macro CO a,c,e
A5 0,26,8
J 25,25,1
R \a
\c:
Cg 0,16,32,48,64,80
AH #96
\e:
ret
.endm
.macro CN a,c,e,f
st64b x0,[x26]
E 26,26,64
J 25,25,1
R \a
\c:
Et 25,28,7
D 25,\e
\f:
.endm
.macro AU
X 8,27
E 27,27,64
.endm
.macro Ax
AB x4,x3
AB x3,x2
AB x2,x1
AB x1,x0
lsl x0,x0,x22
.endm
.macro Ay a,c
AU
CT \a,x8,x9,x10,x11
CT \c,x12,x13,x14,x15
.endm
.macro DU a
.p2align 4
.globl \a
.globl _\a
\a:
_\a:
.endm
.macro AA a,c,e,f,g,i,j,k
mul \i,\c,\e
smulh \j,\c,\e
mul \k,\i,\g
smulh \k,\k,\f
sub \a,\j,\k
.endm
.macro Al a,c,e,f,g,i,j
smulh \i,\c,\f
mul \j,\c,\e
msub \a,\i,\g,\j
.endm
.macro DQ
U 8,20,0,19
U 8,21,1,8
U 8,22,2,8
U 8,23,3,8
U 8,24,4,8
U 9,26,0,25
U 9,27,1,9
U 9,28,2,9
U 9,29,3,9
U 9,30,4,9
.endm
.macro Cm
X 0,17
E 17,17,64
.endm
.macro DL
Cm
DQ
Al x10,x8,x5,x6,x14,x0,x1
W 8,9,10
N 9,9,10
AA x8,x8,x9,x14,x15,x0,x1,x2
.endm
.macro DV
Cm
DQ
AA x8,x8,x8,x14,x15,x0,x1,x2
AA x9,x9,x9,x14,x15,x0,x1,x2
Cm
Al x10,x9,x0,x1,x14,x10,x11
W 10,8,10
Al x11,x9,x2,x3,x14,x0,x1
W 11,8,11
AA x10,x10,x11,x14,x15,x0,x1,x2
Al x11,x9,x4,x5,x14,x0,x1
W 11,8,11
Al x0,x9,x6,x7,x14,x1,x2
W 0,8,0
AA x11,x11,x0,x14,x15,x1,x2,x3
AA x10,x10,x11,x14,x15,x0,x1,x2
.endm
.macro DM
A7 19,20,192
G 21,22,16
Cn
G 3,4,96
x 19,0,0
x 20,0,2
x 21,0,4
x 22,0,6
x 23,0,8
x 24,0,10
x 25,1,0
x 26,1,2
x 27,1,4
x 28,1,6
x 29,1,8
x 30,1,10
A 17,2
add x13,sp,#112
.endm
.macro Co
I 29,30,80
I 27,28,64
.endm
.macro DH
Co
I 25,26,48
I 23,24,32
I 21,22,16
AR 19,20,192
ret
.endm
.macro DG
T 20,20,0
M 21,21,1
M 22,22,2
M 23,23,3
M 24,24,4
M 25,25,5
.endm
.macro EF
DG
M 26,26,6
adc x27,x27,x7
.endm
.macro EE
DG
adc x26,x26,x6
.endm
.macro Cs a,c,e,f,g,i,j
subs \a,x20,x0
sbcs \c,x21,x1
sbcs \e,x22,x2
sbcs \f,x23,x3
sbcs \g,x24,x4
sbcs \i,x25,x5
sbcs \j,x26,x6
.endm
.macro DP
A2 20,8,20,hs
A2 21,9,21,hs
A2 22,10,22,hs
A2 23,11,23,hs
A2 24,12,24,hs
A2 25,13,25,hs
A2 26,14,26,hs
.endm
.macro DR a,c,e,f,g
Z 17,96
add x13,sp,#112
E 16,17,16
Es 12,13,8
Et 8,12,\c
V 9,12,\a
A1 10,11,16,16
S 8,10,8,6
X 20,8
S 9,11,9,6
X 0,9
\e
H 15,\g
\f:
Es 12,13,8
Et 8,12,\c
V 9,12,\a
A1 10,11,16,16
S 8,10,8,6
X 0,8
\e
S 9,11,9,6
X 0,9
\e
J 15,15,1
R \f
ldp x16,x19,[x17]
.endm
.macro Dt
Ai
stp xzr,xzr,[sp,#0]
stp xzr,xzr,[sp,#16]
.endm
.macro Dm
S 8,19,8,6
X 0,8
Cs x20,x21,x22,x23,x24,x25,x26
.endm
.macro Dn
E 19,19,64
X 0,19
Cs x8,x9,x10,x11,x12,x13,x14
.endm
K _w23_cof_gap_filter_asm
i 3,.Lv
i 2,.Lt
i 1,.Lr
H 0,0
ret
.Lr:
m 1,4
Y .Li
b.hi .Ls
D 0,.Li
.Ls:
H 4,1
lsl x4,x4,#59
q 1,4
Y .L2
b.hi .Le
D 0,.L2
.Le:
H 0,2
ret
.Lt:
m 2,16
Y .Le
b.hi .Lu
O 4,1,0
D 4,.Le
.Lu:
H 4,1
lsl x4,x4,#56
q 2,4
Y .L2
H 0,3
ret
.Lv:
m 3,64
Y .Lw
b.hi .L2
O 4,2,1
O 4,4,0
i 4,.L2
.Lw:
H 0,3
ret
.Li:
H 0,0
ret
.L2:
H 0,1
ret
K _w23_mont_inv64_asm
A 1,0
H 2,2
Aq
Aq
Aq
Aq
Aq
neg x0,x1
ret
K _w23_mont_mul3_asm
AM
C 19,20,2,0
F 21,2,16
C 22,23,3,0
F 24,3,16
H 5,0
H 6,0
H 7,0
H 8,0
H 25,0
.Lx:
L 9,1,25
l 9,19
CA
l 9,20
T 6,6,10
C8
l 9,21
T 7,7,10
CS
T 8,8,12
AZ 26
CJ 9,5,4
l 9,22
CA
l 9,23
Df
l 9,24
T 6,7,10
C8
T 7,8,12
v 8,26
E 25,25,1
m 25,3
Y .Lx
e 10,5,22
P 11,6,23
P 12,7,24
Ag 13,8
Y .Ly
A 5,10
A 6,11
A 7,12
.Ly:
Q 5,6,0,0
A8 7,0,16
AN
ret
K _w23_mont_mul4_asm
A7 29,30,112
CL
G 0,1,96
C 19,20,2,0
C 21,22,2,16
C 23,24,3,0
C 25,26,3,16
H 5,0
H 6,0
H 7,0
H 8,0
H 9,0
H 27,0
.Lz:
Z 0,104
L 14,0,27
l 14,19
CA
l 14,20
T 6,6,10
C8
l 14,21
T 7,7,10
CS
l 14,22
T 8,8,10
v 13,11
T 8,8,12
v 12,13
T 9,9,12
AZ 28
CJ 14,5,4
l 14,23
CA
l 14,24
Df
l 14,25
T 6,7,10
C8
l 14,26
T 7,8,10
CS
T 8,9,12
v 9,28
E 27,27,1
m 27,4
Y .Lz
e 10,5,23
P 11,6,24
P 12,7,25
P 13,8,26
Ag 14,9
Y .LA
A 5,10
A 6,11
A 7,12
A 8,13
.LA:
Z 0,96
Q 5,6,0,0
Q 7,8,0,16
Ci
AR 29,30,112
ret
K _w23_mr3_base2_asm
AM
A 19,0
A 21,1
E 20,21,64
Ar
F 7,19,16
H 10,0
H 11,0
H 12,0
H 13,1
i 7,.L8
i 6,.L7
AL 8,5
H 9,63
W 9,9,8
lsl x10,x13,x9
E 8,8,129
b .L1
.L7:
AL 8,6
H 9,63
W 9,9,8
lsl x11,x13,x9
E 8,8,65
b .L1
.L8:
AL 8,7
H 9,63
W 9,9,8
lsl x12,x13,x9
E 8,8,1
.L1:
Dg
AZ 13
e 14,10,5
P 15,11,6
P 16,12,7
Ag 17,13
Y .L9
A 10,14
A 11,15
A 12,16
.L9:
J 8,8,1
R .L1
Q 10,11,20,0
A8 12,20,16
DX
F 7,19,16
sub x5,x5,#1
H 23,0
.LB:
tbnz x5,#0,.LC
c 5,6,5,1
c 6,7,6,1
V 7,7,1
E 23,23,1
b .LB
.LC:
Q 5,6,21,32
A8 7,21,48
i 7,.LE
i 6,.LD
AQ 24,5,8,63
b .Lj
.LD:
AQ 24,6,8,127
b .Lj
.LE:
AQ 24,7,8,191
.Lj:
C 5,6,20,0
F 7,20,16
Q 5,6,21,0
A8 7,21,16
.LF:
CH
bl _w23_mont_mul3_asm
V 8,24,6
F 9,21,32
m 8,1
R .LG
F 9,21,40
b .Lk
.LG:
m 8,2
R .Lk
F 9,21,48
.Lk:
Et 10,24,63
lsr x9,x9,x10
tbz x9,#0,.LI
AY
F 7,21,16
T 5,5,5
M 6,6,6
M 7,7,7
AZ 8
C 9,10,19,0
F 11,19,16
e 12,5,9
P 13,6,10
P 14,7,11
Ag 15,8
Y .LH
A 5,12
A 6,13
A 7,14
.LH:
Q 5,6,21,0
A8 7,21,16
.LI:
J 24,24,1
b.ge .LF
Ar
F 7,19,16
C 8,9,20,0
F 10,20,16
e 25,5,8
P 26,6,9
sbc x27,x7,x10
AY
F 7,21,16
s 11,5,8
s 12,6,9
s 13,7,10
O 11,11,12
O 11,11,13
D 11,.Lf
D6
D 11,.Lf
J 23,23,1
b.le .LK
.LJ:
CH
bl _w23_mont_mul3_asm
AY
F 7,21,16
D6
D 11,.Lf
J 23,23,1
b.gt .LJ
.LK:
H 0,0
b .LL
.Lf:
H 0,1
.LL:
AN
ret
K _w23_mr4_base2_asm
AM
A 19,0
A 21,1
E 20,21,64
Ar
C 7,8,19,16
H 10,0
H 11,0
H 12,0
H 13,0
H 15,1
i 8,.Lc
i 7,.Lb
i 6,.La
AL 9,5
C9
lsl x10,x15,x14
E 9,9,193
b .L0
.La:
AL 9,6
C9
lsl x11,x15,x14
E 9,9,129
b .L0
.Lb:
AL 9,7
C9
lsl x12,x15,x14
E 9,9,65
b .L0
.Lc:
AL 9,8
C9
lsl x13,x15,x14
E 9,9,1
.L0:
Dg
M 13,13,13
AZ 14
e 15,10,5
P 16,11,6
P 17,12,7
P 23,13,8
Ag 24,14
Y .Ld
A 10,15
A 11,16
A 12,17
A 13,23
.Ld:
J 9,9,1
R .L0
Q 10,11,20,0
Q 12,13,20,16
DX
C 7,8,19,16
sub x5,x5,#1
H 23,0
.LM:
tbnz x5,#0,.LN
c 5,6,5,1
c 6,7,6,1
c 7,8,7,1
V 8,8,1
E 23,23,1
b .LM
.LN:
Q 5,6,21,32
Q 7,8,21,48
i 8,.LQ
i 7,.LP
i 6,.LO
AQ 24,5,9,63
b .Lg
.LO:
AQ 24,6,9,127
b .Lg
.LP:
AQ 24,7,9,191
b .Lg
.LQ:
AQ 24,8,9,255
.Lg:
C 5,6,20,0
C 7,8,20,16
Q 5,6,21,0
Q 7,8,21,16
.LR:
CH
bl _w23_mont_mul4_asm
V 8,24,6
E 9,21,32
L 9,9,8
Et 10,24,63
lsr x9,x9,x10
tbz x9,#0,.LT
AY
C 7,8,21,16
T 5,5,5
M 6,6,6
M 7,7,7
M 8,8,8
AZ 9
C 10,11,19,0
C 12,13,19,16
e 14,5,10
P 15,6,11
P 16,7,12
P 17,8,13
Ag 9,9
Y .LS
A 5,14
A 6,15
A 7,16
A 8,17
.LS:
Q 5,6,21,0
Q 7,8,21,16
.LT:
J 24,24,1
b.ge .LR
Ar
C 7,8,19,16
C 9,10,20,0
C 11,12,20,16
e 25,5,9
P 26,6,10
P 27,7,11
sbc x28,x8,x12
AY
C 7,8,21,16
s 13,5,9
s 14,6,10
s 15,7,11
s 16,8,12
O 13,13,14
O 15,15,16
O 13,13,15
D 13,.Lh
D4
D 13,.Lh
J 23,23,1
b.le .LV
.LU:
CH
bl _w23_mont_mul4_asm
AY
C 7,8,21,16
D4
D 13,.Lh
J 23,23,1
b.gt .LU
.LV:
H 0,0
b .LW
.Lh:
H 0,1
.LW:
AN
ret
K w23_d5_strip68_u472_asm
D 0,.Lo
D 1,.Lo
D 2,.Lo
D 3,.Lo
AM
A 19,0
A 20,1
A 21,2
A 24,3
A 25,4
H 26,0
X 0,19
.p2align 4
.Lk8:
X 8,20
E 20,20,64
A 22,0
H 23,0
AO 1,9
AO 2,10
AO 3,11
AO 4,12
AO 5,13
AO 6,14
AO 7,15
A 29,8
X 8,21
E 21,21,64
udiv x27,x23,x29
A0 23,27,29,23
c 27,23,22,57
h 27,27,8
lsl x27,x27,#1
A0 22,27,29,22
udiv x27,x22,x29
A0 22,27,29,22
udiv x27,x22,x9
A0 28,27,9,22
D 28,.Lk5
.Lk3:
udiv x27,x22,x11
A0 28,27,11,22
D 28,.Lk6
.Lk4:
D 13,.LX
udiv x27,x22,x13
A0 28,27,13,22
D 28,.Lk7
.LX:
J 24,24,1
R .Lk8
A 0,26
AN
ret
.Lk5:
str x9,[x25,x26,lsl #3]
E 26,26,1
b .Lk3
.Lk6:
str x11,[x25,x26,lsl #3]
E 26,26,1
b .Lk4
.Lk7:
str x13,[x25,x26,lsl #3]
E 26,26,1
b .LX
.Lo:
H 0,0
ret
DB ls64,E8
DB nols64,E9
K _w26_crt5_priv2x30_u128_ls64_asm
D 1,.L23
Ai
C3
.L11:
DT
Az
As 3,3
v 4,4
w 0,1
A 19,2
A 20,3
A 21,4
Aa
R .L11
w 19,20
A5 21,26,8
AV .L23
K _w26_crt6_priv2x30_u192_ls64_asm
D 1,.L24
Ai
C3
.L10:
DK
Az
Au 3,4,5,0,1
A5 2,26,8
CU
Aa
R .L10
w 19,20
A5 21,26,8
AV .L24
K _w26_crt7_priv2x30_u192_ls64_asm
D 1,.L25
Ai
C3
g 22
.L0Z:
DS
Az
M 3,3,22
Au 4,5,6,0,1
A5 2,26,8
CU
A 22,6
Aa
R .L0Z
w 19,20
w 21,22
AV .L25
K _w26_crt8_priv2x30_u192_ls64_asm
D 1,.L26
Ai
C3
g 22
g 23
.L0Y:
A1 16,24,27,16
Cc x16
F 17,29,0
S 17,17,15,6
X 0,17
Cj
F 17,29,8
S 17,17,15,6
Ae
CW 16,24,8,x24
CX 32,40,16,48,56,24
CX 64,72,32,80,88,40
CX 96,104,48,112,120,56
DI
Az
AF 3,22,4,23
Au 5,6,7,0,1
A5 2,26,8
CU
A 22,6
A 23,7
Aa
R .L0Y
w 19,20
w 21,22
A5 23,26,8
AV .L26
K _w26_crt9_priv2x30_u256_ls64_asm
D 1,.L27
Dt
str xzr,[sp,#32]
.L0X:
A1 16,24,27,16
DF
F 22,17,64
DE Af
AX Af,x19,7,16,8,x24
z Af,x19,7,32,16,48,24
z Af,x19,7,64,32,80,40
z Af,x19,7,96,48,112,56
CV Af,x19,7,128,64
DC
F 8,17,64
sbc x22,x22,x8
I 8,9,0
I 10,11,16
Z 12,32
T 0,0,8
AF 1,9,2,10
AF 3,11,4,12
As 5,5
Au 6,7,22,0,1
w 2,3
G 4,5,0
G 6,7,16
AD 22,32
Aa
R .L0X
I 8,9,0
w 8,9
I 8,9,16
w 8,9
Z 8,32
A5 8,26,8
AV .L27
K _w26_crt10_priv2x30_u256_ls64_asm
D 1,.L20
Dt
stp xzr,xzr,[sp,#32]
.L0S:
A1 16,24,27,16
DF
C 22,23,17,64
DE Ad
AX Ad,x19,7,16,8,x24
z Ad,x19,7,32,16,48,24
z Ad,x19,7,64,32,80,40
z Ad,x19,7,96,48,112,56
z Ad,x19,7,128,64,144,72
DC
C 8,9,17,64
P 22,22,8
sbc x23,x23,x9
I 8,9,0
I 10,11,16
I 12,13,32
T 0,0,8
AF 1,9,2,10
AF 3,11,4,12
M 5,5,13
As 6,6
Au 7,22,23,0,1
w 2,3
G 4,5,0
G 6,7,16
G 22,23,32
Aa
R .L0S
I 8,9,0
w 8,9
I 8,9,16
w 8,9
I 8,9,32
w 8,9
AV .L20
K _w26_crt5_priv2x30_unalign_ls64_asm
D 1,.L28
C2
.L0W:
DT
CD .L0N
lsr x23,x4,x15
Ax
.L0N:
C4
C0
M 13,13,23
C1
b.cc .L29
E 17,21,48
CE .L2K,.L29,.L0W,.L28
K _w26_crt6_priv2x30_unalign_ls64_asm
D 1,.L2A
C2
.L0V:
DK
CD .L0M
lsr x23,x5,x15
AB x5,x4
Ax
.L0M:
C4
F 14,21,48
C0
AF 13,5,14,23
C1
A8 14,21,48
b.cc .L2B
E 17,21,56
CE .L2L,.L2B,.L0V,.L2A
K _w26_crt7_priv2x30_unalign_ls64_asm
D 1,.L2C
C2
.L0U:
DS
CD .L0L
lsr x23,x6,x15
AB x6,x5
AB x5,x4
Ax
.L0L:
C4
C 14,15,21,48
C0
AF 13,5,14,6
M 15,15,23
C1
Q 14,15,21,48
b.cc .L2D
E 17,21,64
CE .L2M,.L2D,.L0U,.L2C
K _w26_crt8_priv2x30_unalign_ls64_asm
D 1,.L2E
C2
.L0T:
CC Ae,x23,6
z Ae,x23,6,64,32,80,40
z Ae,x23,6,96,48,112,56
DI
CD .L0K
lsr x23,x7,x15
AB x7,x6
AB x6,x5
AB x5,x4
Ax
.L0K:
C4
C 14,15,21,48
F 16,21,64
C0
AF 13,5,14,6
AF 15,7,16,23
C1
Q 14,15,21,48
A8 16,21,64
b.cc .L2F
E 17,21,72
CE .L2N,.L2F,.L0T,.L2E
K _w26_pack_shoup_u128_x8_ls64_asm
CP .L1R
V 25,28,3
D 25,.L1O
.L0d:
AU
A3 x0,x8,x9
A3 x1,x10,x11
A3 x2,x12,x13
A3 x3,x14,x15
AU
A3 x4,x8,x9
A3 x5,x10,x11
A3 x6,x12,x13
A3 x7,x14,x15
CN .L0d,.L1O,.L1S,.L1T
A1 8,9,27,16
A3 x0,x8,x9
CO .L1T,.L1S,.L1R
K _w26_pack_shoup_u192_x8_ls64_asm
CP .L1U
C 23,24,4,24
V 25,28,3
D 25,.L1P
.L0c:
AU
AI x0,x8,x9,x10
AI x1,x11,x12,x13
A3 x2,x14,x15
AU
AW x2,x8,x23,x24
AI x3,x9,x10,x11
AI x4,x12,x13,x14
DO x5,x15
AU
AW x5,x8,x21,x22
AW x5,x9,x23,x24
AI x6,x10,x11,x12
AI x7,x13,x14,x15
CN .L0c,.L1P,.L1V,.L1W
A1 8,9,27,16
Es 10,27,8
AI x0,x8,x9,x10
CO .L1W,.L1V,.L1U
K _w26_pack_shoup_u256_x8_ls64_asm
CP .L1X
C 23,24,4,24
C 29,30,4,40
V 25,28,3
D 25,.L1Q
.L0b:
Ay x0,x1
Ay x2,x3
Ay x4,x5
Ay x6,x7
CN .L0b,.L1Q,.L1Y,.L1Z
A1 8,9,27,16
A1 10,11,27,16
CT x0,x8,x9,x10,x11
CO .L1Z,.L1Y,.L1X
DU w27_norm_g_split_ls64_asm
DM
H 12,9
.L09:
ldp x14,x15,[x17]
F 11,17,16
E 17,17,64
DL
A 16,8
.rept 5
DL
AA x16,x16,x8,x14,x15,x0,x1,x2
.endr
AA x16,x16,x11,x14,x15,x0,x1,x2
Cw
R .L09
DR 27,0x7ffffff,EF,.L21,8
h 8,27,16
Dm
P 27,27,7
Dn
P 15,27,7
DP
A2 27,15,27,hs
Cy
Q 26,27,16,48
DH
DU w27_norm_f_ls64_asm
DM
H 12,7
.L0a:
ldp x14,x15,[x17]
F 7,17,16
AD 7,184
E 17,17,64
DV
A 16,10
.rept 5
DV
AA x16,x16,x10,x14,x15,x0,x1,x2
.endr
Z 7,184
AA x16,x16,x7,x14,x15,x0,x1,x2
Cw
R .L0a
DR 28,0xfffffff,EE,.L22,6
h 8,26,16
Dm
Dn
DP
Cy
A8 26,16,48
DH
.macro A4 s
.globl \s
.globl _\s
\s:
_\s:
.endm
.macro A6 s
.endm
.macro QW o,a,b,c
\o \a,x24,\a
\o \b,x25,\b
ldadd x21,\c,[\a]
str \b,[\c]
.endm
.macro M1
X 2,1
.endm
.macro M2
X 0,9
.endm
.macro AC o,c
.endm
.macro AG o,c
QW \o,x2,x3,\c
.endm
.macro AP o,c
AG \o,\c
QW \o,x4,x5,\c
.endm
.macro Ac o,c
AP \o,\c
QW \o,x6,x7,\c
.endm
.macro Ao o
M1
Ac \o,x0
M2
QW \o,x8,x0,x9
Ac \o,x0
.endm
.macro Ap o
M2
Ac \o,x8
M1
QW \o,x0,x8,x1
Ac \o,x0
.endm
.macro Av b,o
.endm
.macro C5 b,o
\b \o
.endm
.macro C6 b,o
\b \o
\b \o
.endm
.macro C7 b,o
C6 \b,\o
\b \o
.endm
.macro CI b,o
C6 \b,\o
C6 \b,\o
.endm
.macro CQ x
A4 w7_\x
.L_\x:
.endm
.macro CR o,g
CQ \g\()_s3
AG \o,x0
CQ \g\()_s2
QW \o,x4,x5,x0
CQ \g\()_s1
QW \o,x6,x7,x0
CQ \g\()_s0
.endm
.macro CY a,b,c,d,e,f,g,h,i
\d
\b \a,\f
br \h
.endm
.macro Ca a,b,c,d,e,f,g,h,i
\d
\b \a,\f
\e
\c \a,\g
br \i
.endm
.macro Cd a,b,c,d,e,f,g,h,i
\d
Ac \a,\f
\e
\c \a,\g
\d
br \h
.endm
.macro Ch a,b,c,d,e,f,g,h
br x29
.endm
.macro Cz a,b,c,d,e,f,g,h
\c
\b \a,\e
br x29
.endm
.macro E3 a,b,c,d,e,f,g,h
\c
Ac \a,\e
QW \a,\f,\g,\e
br x29
.endm
.macro E4 a,b,c,d,e,f,g,h
\c
Ac \a,\e
\d
QW \a,\f,\g,\h
\b \a,x0
br x29
.endm
.macro E5 s,o,m,j,k,t,p,q
CR \o,\s\()_d\m\()_\j\()_pa
\k Ao,\o
\t \o,\p,\q,M1,M2,x0,x8,x8,x0
A6 w7_\s\()_d\m\()_\j\()_pa_s0
CR \o,\s\()_d\m\()_\j\()_pb
\k Ap,\o
\t \o,\p,\q,M2,M1,x8,x0,x0,x8
A6 w7_\s\()_d\m\()_\j\()_pb_s0
.endm
.macro E6 s,o,m,k,t,p
CR \o,\s\()_e\m\()_pa
\k Ao,\o
\t \o,\p,M1,M2,x0,x8,x0,x9
A6 w7_\s\()_e\m\()_pa_s0
CR \o,\s\()_e\m\()_pb
\k Ap,\o
\t \o,\p,M2,M1,x8,x0,x8,x1
A6 w7_\s\()_e\m\()_pb_s0
.endm
.macro E7 s,o,m,k
CR \o,\s\()_e\m\()_pa
\k Ao,\o
E3 \o,AC,M1,M2,x0,x8,x9,x0
A6 w7_\s\()_e\m\()_pa_s0
CR \o,\s\()_e\m\()_pb
\k Ap,\o
E3 \o,AC,M2,M1,x8,x0,x1,x8
A6 w7_\s\()_e\m\()_pb_s0
.endm
.macro EA f,s,o,a,b,c,d,j,t,p,q
\f \s,\o,\a,\j,Av,\t,\p,\q
\f \s,\o,\b,\j,C5,\t,\p,\q
\f \s,\o,\c,\j,C6,\t,\p,\q
\f \s,\o,\d,\j,C7,\t,\p,\q
.endm
.macro ED f,s,o,a,b,c,d,t,p
\f \s,\o,\a,Av,\t,\p
\f \s,\o,\b,C5,\t,\p
\f \s,\o,\c,C6,\t,\p
\f \s,\o,\d,C7,\t,\p
.endm
.macro EO f,s,o,a,b,c,d
\f \s,\o,\a,Av
\f \s,\o,\b,C5
\f \s,\o,\c,C6
\f \s,\o,\d,C7
.endm
.macro EP x
.long .L_\x\()_s3-.L7j,.L_\x\()_s2-.L7j,.L_\x\()_s1-.L7j,.L_\x\()_s0-.L7j
.endm
.macro EQ s,o,m,j,k,t,p,q
EP \s\()_d\m\()_\j\()_pa
EP \s\()_d\m\()_\j\()_pb
.endm
.macro ER s,o,m,k,t,p
EP \s\()_e\m\()_pa
EP \s\()_e\m\()_pb
.endm
.macro ES s,o,m,k
ER \s,\o,\m,\k,0,0
.endm
.macro ET a,b,c,d,e
EA \a,\d,\e,3,10,17,24,0,CY,Ac,AC
EA \a,\d,\e,6,13,20,27,0,Ca,Ac,Ac
EA \a,\d,\e,2,9,16,23,1,CY,AP,AC
EA \a,\d,\e,5,12,19,26,1,Ca,Ac,AP
EA \a,\d,\e,1,8,15,22,2,CY,AG,AC
EA \a,\d,\e,4,11,18,25,2,Ca,Ac,AG
EA \a,\d,\e,0,7,14,21,3,CY,AC,AC
EA \a,\d,\e,1,8,15,22,3,Ca,AG,AC
EA \a,\d,\e,2,9,16,23,3,Ca,AP,AC
EA \a,\d,\e,3,10,17,24,3,Ca,Ac,AC
EA \a,\d,\e,4,11,18,25,3,Cd,Ac,AG
EA \a,\d,\e,5,12,19,26,3,Cd,Ac,AP
EA \a,\d,\e,6,13,20,27,3,Cd,Ac,Ac
\b \d,\e,7,C5,Ch,AC
\b \d,\e,14,C6,Ch,AC
\b \d,\e,21,C7,Ch,AC
\b \d,\e,28,CI,Ch,AC
ED \b,\d,\e,1,8,15,22,Cz,AG
ED \b,\d,\e,2,9,16,23,Cz,AP
ED \b,\d,\e,3,10,17,24,Cz,Ac
EO \c,\d,\e,4,11,18,25
ED \b,\d,\e,5,12,19,26,E4,AG
ED \b,\d,\e,6,13,20,27,E4,AP
.endm
.macro EU f,s,o,k,a,b,c,d,e,g,h
\f \s,\o,\k,\a
\f \s,\o,\k,\b
\f \s,\o,\k,\c
\f \s,\o,\k,\d
\f \s,\o,\k,\e
\f \s,\o,\k,\g
\f \s,\o,\k,\h
.endm
.macro EV f,s,o,k
EU \f,\s,\o,\k,28,27,26,25,24,23,22
EU \f,\s,\o,\k,21,20,19,18,17,16,15
EU \f,\s,\o,\k,14,13,12,11,10,9,8
\f \s,\o,\k,7
\f \s,\o,\k,6
\f \s,\o,\k,5
\f \s,\o,\k,4
.endm
.macro EW f,s,o,k
EV \f,\s,\o,\k
\f \s,\o,\k,3
\f \s,\o,\k,2
\f \s,\o,\k,1
.endm
.macro EX s,o,k,a
CQ \s\()_\k\()\a\()_nl
A1 2,3,1,16
AG \o,x0
.endm
.macro EY s,o,k,a
CQ \s\()_\k\()\a\()_nl
A1 8,9,1,16
QW \o,x8,x9,x0
.endm
.macro EZ o,k,s
CQ \s\()_\k\()3_nl
AG \o,x0
CQ \s\()_\k\()2_nl
QW \o,x4,x5,x0
CQ \s\()_\k\()1_nl
QW \o,x6,x7,x0
.endm
.macro Ea s,o
ET E5,E6,E7,\s,\o
CQ \s\()_e0_s3
AG \o,x0
CQ \s\()_e0_s2
QW \o,x4,x5,x0
CQ \s\()_e0_s1
QW \o,x6,x7,x0
br x29
A6 w7_\s\()_e0_s1
CQ \s\()_x2d_pa
AP \o,x0
M1
br x8
A6 w7_\s\()_x2d_pa
CQ \s\()_x2d_pb
AP \o,x0
M2
br x0
A6 w7_\s\()_x2d_pb
CQ \s\()_x2e
AP \o,x0
br x29
A6 w7_\s\()_x2e
EW EX,\s,\o,td
Es 0,1,8
br x0
A6 w7_\s\()_td1_nl
EW EX,\s,\o,te
br x29
A6 w7_\s\()_te1_nl
EV EY,\s,\o,ed
CQ \s\()_ed3f_nl
Ac \o,x0
Es 0,1,8
br x0
A6 w7_\s\()_ed3f_nl
EV EY,\s,\o,ee
CQ \s\()_ee3f_nl
Ac \o,x0
br x29
A6 w7_\s\()_ee3f_nl
EZ \o,ed,\s
Es 0,1,8
br x0
A6 w7_\s\()_ed1_nl
EZ \o,ee,\s
br x29
A6 w7_\s\()_ee1_nl
CQ \s\()_x2d_nl
A1 2,3,1,16
AG \o,x0
A1 2,3,1,16
AG \o,x0
Es 0,1,8
br x0
A6 w7_\s\()_x2d_nl
CQ \s\()_x2e_nl
A1 2,3,1,16
AG \o,x0
A1 2,3,1,16
AG \o,x0
br x29
A6 w7_\s\()_x2e_nl
.endm
Ea p,add
Ea n,sub
A4 w7_polx_pp_get_stub_ptr
m 0,1519
b.hi .L7o
a 2,.L7j
ldrsw x3,[x2,x0,lsl #2]
N 0,2,3
ret
.L7o:
H 0,0
ret
.L7j:
.macro Eb s,o,k,a
.long .L_\s\()_td\a\()_nl-.L7j,.L_\s\()_te\a\()_nl-.L7j
.endm
.macro Ec s,o,k,a
.long .L_\s\()_ed\a\()_nl-.L7j,.L_\s\()_ee\a\()_nl-.L7j
.endm
.macro Ed s
ET EQ,ER,ES,\s,0
.long .L_\s\()_e0_s3-.L7j,.L_\s\()_e0_s2-.L7j,.L_\s\()_e0_s1-.L7j,.L_\s\()_x2d_pa-.L7j,.L_\s\()_x2d_pb-.L7j,.L_\s\()_x2e-.L7j
.long .L_\s\()_ed3_nl-.L7j,.L_\s\()_ed2_nl-.L7j,.L_\s\()_ed1_nl-.L7j,.L_\s\()_ee3_nl-.L7j,.L_\s\()_ee2_nl-.L7j,.L_\s\()_ee1_nl-.L7j,.L_\s\()_x2d_nl-.L7j,.L_\s\()_x2e_nl-.L7j
EW Eb,\s,0,0
EV Ec,\s,0,0
.endm
Ed p
Ed n
A6 w7_polx_pp_get_stub_ptr
.macro Ee s
.globl \s
.globl _\s
\s:
_\s:
.endm
.macro Ef s
.endm
.macro Eg
st64b x0,[x17]
E 17,17,64
.endm
.macro Eh
Q 6,7,17,48
Q 4,5,17,32
Q 2,3,17,16
At 0,1,17,64
.endm
.macro Ei
E 2,2,1
W 7,7,12
W 4,4,12
N 5,5,21
N 6,6,22
e 3,3,20
N 20,20,8
.endm
.macro Ej
C 7,4,25,56
F 12,25,80
C 5,6,25,88
C 21,22,25,104
.endm
.macro Ek s,m
Ee \s
cbz x1,.L_\s\()_z
A7 29,30,80
G 19,20,16
G 21,22,32
G 25,26,48
G 27,28,64
A 25,0
A 26,1
A 27,2
A 17,3
A 28,3
.L_\s\()_o:
C 2,19,25,8
m 19,0
b.lt .L_\s\()_s
C 3,20,25,24
C 8,9,25,40
m 8,0
b.le .L_\s\()_s
e 3,19,3
b.lt .L_\s\()_r
Ej
h 0,19,9
cmp x0,#1024,lsl #12
b.hs .L_\s\()_c
add x0,x19,#2048,lsl #12
tst x0,#-0x4000000000
b.ne .L_\s\()_c
.p2align 4
.L_\s\()_m:
h 13,3,9
L 13,27,13
W 14,7,13
A9 x0,x14
N 15,4,13
cmp x0,x15,asr #32
b.gt .L_\s\()_mn
A9 x1,x15
\m
.L_\s\()_mn:
Ei
b.ge .L_\s\()_m
.L_\s\()_s:
E 25,25,120
J 26,26,1
b.ne .L_\s\()_o
W 0,17,28
V 0,0,6
I 27,28,64
I 25,26,48
I 21,22,32
I 19,20,16
AR 29,30,80
ret
.L_\s\()_c:
q 3,19
A2 16,19,3,gt
h 13,16,9
cmp x13,#1024,lsl #12
b.lo .L_\s\()_ci
V 13,13,6
L 13,27,13
lsl x13,x13,#3
b .L_\s\()_ck
.L_\s\()_ci:
L 13,27,13
.L_\s\()_ck:
W 14,7,13
A9 x0,x14
N 15,4,13
cmp x0,x15,asr #32
b.gt .L_\s\()_cn
A9 x1,x15
A 10,3
A 3,16
\m
A 3,10
.L_\s\()_cn:
Ei
b.ge .L_\s\()_c
b .L_\s\()_s
.L_\s\()_r:
m 20,0
b.ge .L_\s\()_s
Ej
.L_\s\()_rl:
Ei
b.ge .L_\s\()_c
m 20,0
b.lt .L_\s\()_rl
b .L_\s\()_s
.L_\s\()_z:
H 0,0
ret
Ef \s
.endm
Ek w28_upper_lut22_batch_ls64,Eg
Ek w28_upper_lut22_batch_nols64,Eh
Ee w28_e8_owner_drain_nols64
D 1,.LZ
A 9,0
mov w10,w2
A 12,1
V 11,12,11
D 11,.L28d8
.L28d64:
.rept 256
CB
.endr
J 11,11,1
R .L28d64
.L28d8:
ubfx x11,x12,#3,#8
D 11,.Ll
.Ln:
CB
J 11,11,1
R .Ln
.Ll:
Et 11,12,7
D 11,.LZ
.Lp:
Es 0,9,8
staddb w10,[x0]
J 11,11,1
R .Lp
.LZ:
ret
Ef w28_e8_owner_drain_nols64
.macro El s
.p2align 4
.globl \s
\s:
.endm
.macro Em p
ldp x0,x1,[\p,#0]
A5 19,0,8
A5 20,1,8
stp x0,x1,[\p],#16
ldp x0,x1,[\p,#0]
A5 21,0,8
A5 22,1,8
stp x0,x1,[\p],#16
ldp x0,x1,[\p,#0]
A5 23,0,8
A5 24,1,8
stp x0,x1,[\p],#16
ldp x0,x1,[\p,#0]
A5 25,0,8
A5 26,1,8
stp x0,x1,[\p],#16
.endm
.macro En p
ldp x0,x1,[\p,#-16]!
A5 19,1,8
A5 20,0,8
stp x0,x1,[\p,#0]
ldp x0,x1,[\p,#-16]!
A5 21,1,8
A5 22,0,8
stp x0,x1,[\p,#0]
ldp x0,x1,[\p,#-16]!
A5 23,1,8
A5 24,0,8
stp x0,x1,[\p,#0]
ldp x0,x1,[\p,#-16]!
A5 25,1,8
A5 26,0,8
stp x0,x1,[\p,#0]
.endm
.macro Eo a
C 8,9,28,0
\a x8
\a x9
At 8,9,28,16
.endm
.macro Ep
A7 29,30,96
G 19,20,16
G 21,22,32
G 23,24,48
G 25,26,64
G 27,28,80
A 29,0
A 30,1
A 27,3
A 19,2
E 20,2,1
E 21,2,2
E 22,2,3
E 23,2,4
E 24,2,5
E 25,2,6
E 26,2,7
.endm
.macro Eq
I 27,28,80
I 25,26,64
I 23,24,48
I 21,22,32
I 19,20,16
AR 29,30,96
ret
.endm
.macro Er
E 19,19,8
E 20,20,8
E 21,21,8
E 22,22,8
E 23,23,8
E 24,24,8
E 25,25,8
E 26,26,8
.endm
El w28_b15_build_batch_fwd_nols64
D 1,.L3
D 3,.L3
Ep
V 16,30,1
D 16,.L4
V 17,27,3
D 17,.LY
.p2align 4
.L9B:
A 28,29
V 16,30,4
D 16,.L9C
.p2align 4
.L9D:
.rept 8
Eo Em
.endr
J 16,16,1
R .L9D
.L9C:
ubfx x16,x30,#1,#3
D 16,.L9E
.L9F:
Eo Em
J 16,16,1
R .L9F
.L9E:
Er
J 17,17,1
R .L9B
.LY:
Et 17,27,7
D 17,.L4
.L9G:
A 28,29
bic x16,x30,#1
.L9H:
ldr x8,[x28]
ldr x0,[x8]
A5 19,0,8
A5 0,8,8
A5 8,28,8
J 16,16,1
R .L9H
E 19,19,1
J 17,17,1
R .L9G
.L4:
Et 16,30,1
D 16,.L9I
bic x15,x30,#1
S 28,29,15,3
D 15,.L9J
W 19,19,27
.L9J:
ldr x8,[x28]
A 17,27
A 15,19
.L9K:
ldr x0,[x8]
A5 15,0,8
A5 0,8,8
E 15,15,1
J 17,17,1
R .L9K
A5 8,28,8
.L9I:
Eq
.L3:
ret
El w28_b15_build_batch_rev_nols64
D 1,.L5
D 3,.L5
Ep
V 16,30,1
D 16,.L6
V 17,27,3
D 17,.L9L
.p2align 4
.L9M:
A 28,29
V 16,30,4
D 16,.L9N
.p2align 4
.L9O:
.rept 8
Eo En
.endr
J 16,16,1
R .L9O
.L9N:
ubfx x16,x30,#1,#3
D 16,.L9P
.L9Q:
Eo En
J 16,16,1
R .L9Q
.L9P:
Er
J 17,17,1
R .L9M
.L9L:
Et 17,27,7
D 17,.L6
.L9R:
A 28,29
bic x16,x30,#1
.L9S:
ldr x8,[x28]
sub x8,x8,#8
ldr x0,[x8]
A5 19,0,8
str x0,[x8]
A5 8,28,8
J 16,16,1
R .L9S
E 19,19,1
J 17,17,1
R .L9R
.L6:
Et 16,30,1
D 16,.L9T
bic x15,x30,#1
S 28,29,15,3
D 15,.L9U
W 19,19,27
.L9U:
ldr x8,[x28]
A 17,27
A 15,19
.L9V:
sub x8,x8,#8
ldr x0,[x8]
A5 15,0,8
str x0,[x8]
E 15,15,1
J 17,17,1
R .L9V
A5 8,28,8
.L9T:
Eq
.L5:
ret
El w28_b15_snap_pack8_nols64_asm
D 0,.Lm
D 1,.Lm
D 2,.Lm
A 10,0
A 9,1
S 12,0,2,4
A 11,2
J 11,11,32
Y .L9W
.p2align 4
.L9X:
.rept 16
A1 0,1,9,16
At 0,1,10,16
stp x1,x0,[x12,#-16]!
.endr
J 11,11,32
b.hs .L9X
.L9W:
y 11,11,32
f .Lm
J 11,11,2
Y .L9Y
.L9Z:
A1 0,1,9,16
At 0,1,10,16
stp x1,x0,[x12,#-16]!
J 11,11,2
b.hs .L9Z
.L9Y:
y 11,11,2
f .Lm
Es 0,9,8
A5 0,10,8
str x0,[x12,#-8]!
.Lm:
ret
El w28_s4_owner_drain_nols64
D 0,.Lq
D 1,.Lq
A 9,0
mov w10,w2
A 12,1
V 11,12,9
D 11,.L9a
.p2align 4
.L9b:
.rept 64
CB
.endr
J 11,11,1
R .L9b
.L9a:
ubfx x11,x12,#3,#6
D 11,.L9c
.L9d:
CB
J 11,11,1
R .L9d
.L9c:
Et 11,12,7
D 11,.Lq
.L9e:
Es 0,9,8
staddb w10,[x0]
J 11,11,1
R .L9e
.Lq:
ret
