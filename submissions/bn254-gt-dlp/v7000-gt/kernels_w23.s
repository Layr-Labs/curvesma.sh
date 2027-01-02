.arch armv8.7-a+ls64
.macro gF
d 13,13,0
d 1,1,2
d 13,13,1
D 13,.Lh
.endm
.macro gV a,b
A0 \a,\a,\b,x14,x15,x0,x1,x2
.endm
.macro BI
U 14,12,25
ya 15,16,12,26
ya 17,29,12,27
.endm
.macro gz
s 13,5,14
s 0,6,15
s 1,7,16
s 2,8,17
gF
X 23,23,1
.endm
.macro a2
s 11,5,12
s 15,6,13
s 16,7,14
d 11,11,15
d 11,11,16
D 11,.Lf
X 23,23,1
.endm
.macro gq
ya 1,2,5,6
ya 12,3,5,7
F 2,2,12
j 3,3
.endm
.macro gr
F 1,1,12
B 2,2,13
B 3,3,14
.endm
.macro gu
ya 0,12,5,5
ya 13,14,6,6
.endm
.macro gx
F 1,1,1
B 2,2,2
B 3,3,3
.endm
.macro gy
ya 12,13,6,7
F 3,3,12
.endm
.macro B8 a,b,c
AM 9,\a
J 14,63
Z 14,14,9
lsl \b,x15,x14
I 9,9,\c
.endm
.macro BA a,b,c,d
Bz \a,\b,\b,26
BL \a,\c
BQQ \a,\d,\d,13
.endm
.macro BC a,b,c
e \a,5,25
N \b,6,26
N \c,7,27
.endm
.macro Bs a,b,c
udiv x27,x22,\a
q 28,27,\b,22
D 28,\c
.endm
.macro BE a,b,c,d,e
b.cc \a
I 17,21,\b
As \c,\a,\d,\e
.endm
.macro Bt a
m \a,\a,0x1fffffffffff
.endm
.macro Bu a
AH 19,20,\a
H 21,22,16
.endm
.macro AD a,b,c,d,e
E \a,\b,\c,0
E \d,\e,\c,16
.endm
.macro AF a
J 0,\a
ret
.endm
.macro A7 a
I \a,\a,1
.endm
.macro BF a,b
BPP \a
lsr x23,\b,x15
.endm
.macro BH a
BK
L \a
y 19,20
.endm
.macro Bw a
m \a,\a,0xffffffffff
.endm
.macro AL a,b,c,d
E \a,\b,\c,0
Q \d,\c,16
.endm
.macro gP
A 9,0
mov w10,w2
A 12,1
.endm
.macro gQ
J 5,0
J 6,0
J 7,0
J 8,0
.endm
.macro Br
P 2,26,8
A 19,3
A 20,4
A 21,5
.endm
.macro gR
y 2,3
H 4,5,0
H 6,7,16
.endm
.macro gN
gV x10,x11
.endm
.text
.macro o a,b,c
X \a,\a,\b
L \c
.endm
.macro k a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro u a
X 11,11,\a
.endm
.macro m a,c,e
and x\a,x\c,#\e
.endm
.macro AA a,c,e
ldr x\a,[x\c],#\e
.endm
.macro L a
b.ne \a
.endm
.macro f a
b.eq \a
.endm
.macro W a
b.lo \a
.endm
.macro i a,c
cbnz x\a,\c
.endm
.macro AZ a,c,e,f
adds x\a,x\c,x\e,lsl #\f
.endm
.macro R a,c
ld64b x\a,[x\c]
.endm
.macro x a,c,e
ldrsh x\a,[x\c,#\e]
.endm
.macro D a,c
cbz x\a,\c
.endm
.macro AH a,c,e
stp x\a,x\c,[sp,#-\e]!
.endm
.macro A4 a,c,e
ldp x\a,x\c,[sp],#\e
.endm
.macro Ax a,c,e
adds x\a,x\c,#\e
.endm
.macro C a,c,e
add x\a,x\c,x\e
.endm
.macro a0 a,b,c,d,e,f
C \a,\b,\c
C \d,\b,\e
C \f,\b,10
C 3,\b,11
C 4,\b,12
C 5,\b,13
C 6,\b,14
C 7,\b,15
.endm
.macro F a,c,e
adds x\a,x\c,x\e
.endm
.macro B a,c,e
adcs x\a,x\c,x\e
.endm
.macro Z a,c,e
sub x\a,x\c,x\e
.endm
.macro e a,c,e
subs x\a,x\c,x\e
.endm
.macro N a,c,e
sbcs x\a,x\c,x\e
.endm
.macro U a,c,e
umulh x\a,x\c,x\e
.endm
.macro S a,c,e,f
madd x\a,x\c,x\e,x\f
.endm
.macro q a,c,e,f
msub x\a,x\c,x\e,x\f
.endm
.macro A a,c
mov x\a,x\c
.endm
.macro Q a,c,e
ldr x\a,[x\c,#\e]
.endm
.macro z a,c,e
str x\a,[x\c,#\e]
.endm
.macro E a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro M a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro AB a,c
ldr x\a,[sp,#\c]
.endm
.macro C8 a,c
str x\a,[sp,#\c]
.endm
.macro G a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro H a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro A5 a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro I a,c,e
add x\a,x\c,#\e
.endm
.macro X a,c,e
subs x\a,x\c,#\e
.endm
.macro T a,c,e,f
add x\a,x\c,x\e,lsl #\f
.endm
.macro O a,c,e
lsr x\a,x\c,#\e
.endm
.macro c a,c,e,f
extr x\a,x\c,x\e,#\f
.endm
.macro BZ a,c
cmp x\a,x\c
.endm
.macro Aa a,c
adcs x\a,x\c,xzr
.endm
.macro j a,c
adc x\a,x\c,xzr
.endm
.macro n a,c,e,f
ldp x\a,x\c,[x\e],#\f
.endm
.macro Bo
staddb w10,[x0]
.endm
.macro At
n 0,1,9,16
n 2,3,9,16
n 4,5,9,16
n 6,7,9,16
Bo
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
.endm
.macro A2 a,c,e,f
stp x\a,x\c,[x\e],#\f
.endm
.macro P a,c,e
str x\a,[x\c],#\e
.endm
.macro V a,c,e,f
csel x\a,x\c,x\e,\f
.endm
.macro h a,c
cmp x\a,#\c
.endm
.macro d a,c,e
orr x\a,x\c,x\e
.endm
.macro AM a,c
clz x\a,x\c
.endm
.macro Ah a,c
sbcs x\a,x\c,xzr
.endm
.macro Bn
H 19,20,16
H 21,22,32
.endm
.macro BV
Bn
H 23,24,48
H 25,26,64
H 27,28,80
.endm
.macro Ak
AH 29,30,96
BV
.endm
.macro gO
G 27,28,80
G 25,26,64
G 23,24,48
G 21,22,32
.endm
.macro BQ
gO
G 19,20,16
.endm
.macro AN
BQ
A4 29,30,96
.endm
.macro J a,c
mov x\a,#\c
.endm
.macro l a,c,e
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
.macro y a,c
A2 \a,\c,26,16
.endm
.macro A6 a
adc x\a,xzr,xzr
.endm
.macro CDU a,c,e,f
l \a,\c,\e
U \f,\c,\e
.endm
.macro A8 a,c,e,f
AM \a,\c
J \e,\f
Z \a,\e,\a
.endm
.macro A9 a,c,e,f
B \a,\a,\c
B \e,\e,\f
.endm
.macro BK
X 30,30,1
.endm
.macro Ab a,c,e,f,g
Aa \a,\a
Aa \c,\c
j \e,\e
y \f,\g
.endm
.macro Y a,c
CDU 10,\a,\c,11
.endm
.macro CH
C 0,16,14
cmp x16,#0
V 16,0,16,lt
P 16,13,8
X 12,12,1
.endm
.macro CK
AB 16,104
M 20,21,16,0
M 22,23,16,16
M 24,25,16,32
.endm
.macro BO a
add sp,sp,\a
.endm
.macro AK a,c
asr \a,\c,#32
.endm
.macro BU a
sub sp,sp,\a
.endm
.macro Aq
j 13,11
F 6,6,12
j 12,13
.endm
.macro AY
q 3,0,1,2
l 1,1,3
.endm
.macro BP
j 13,11
F 7,7,12
j 12,13
.endm
.macro Ar
F 5,5,10
j 12,11
.endm
.macro C2
E 5,6,19,0
.endm
.macro CJ
F 5,6,10
j 13,11
F 5,5,12
j 12,13
.endm
.macro CY
F 10,10,10
B 11,11,11
B 12,12,12
.endm
.macro CI
Q 0,19,0
bl _w23_mont_inv64_asm
A 22,0
C2
.endm
.macro AG a,c
mul x27,x\a,x\c
U 28,\a,\c
F 22,22,27
adc x23,x23,x28
.endm
.macro CB
B 4,4,12
B 5,5,13
B 6,6,14
.endm
.macro E8
R 0,9
.endm
.macro E9
AD 0,1,9,2,3
E 4,5,9,32
E 6,7,9,48
.endm
.macro Ac a,c,e,f,g,i
O 3,16,\f
c 3,3,11,\e
c 3,3,10,\c
c 3,3,28,\a
A5 9,23,3
\i
br x0
.endm
.macro AQ a,c,e,f,g,i,j
G 2,4,\a
C 24,24,2
C 25,25,4
Ac \c,\e,\f,\g,\i,\j
.endm
.macro p a,c
E 4,5,0,\a
H 4,5,\c
.endm
.macro y6
Q 4,0,232
ldr w5,[x0,#0]
lsl x5,x5,#32
.endm
.macro y7
ldp w4,w5,[x0,#8]
lsl x4,x4,#32
lsl x5,x5,#32
.endm
.macro y0
add x9,sp,#0
sub x8,sp,#480
and x8,x8,#-64
add sp,x8,#0
C9 320,336,352,368,384,304
H 1,2,208
add x8,sp,#64
str x9,[sp,#32]
str x8,[sp,#48]
p 240,0
p 200,16
p 216,64
y6
H 4,5,80
y7
H 4,5,96
p 256,112
.endm
.macro y1
BU #320
H 29,30,0
BV
H 1,2,208
p 216,112
y6
H 4,5,128
y7
H 4,5,144
p 256,160
p 240,176
p 200,304
.endm
.macro y8 b
h 15,0
b.le \b
e 16,3,16
b.lt \b
E 10,11,1,48
E 24,25,1,64
.endm
.macro y2 b
E 15,9,1,32
y8 \b
R 0,8
c 28,9,3,32
AK x9,x9
q 10,0,9,10
q 11,1,9,11
S 24,9,6,24
S 25,9,7,25
AK x0,x10
c 10,10,4,32
q 11,2,0,11
AK x1,x11
c 11,11,5,32
ld64b x2,[sp]
S 24,0,2,24
S 25,0,3,25
S 24,1,4,24
S 25,1,5,25
.endm
.macro y3 b
E 15,8,1,32
y8 \b
G 4,5,112
G 6,9,128
AK x0,x8
q 10,4,0,10
AK x1,x10
q 11,5,0,11
q 11,6,1,11
AK x2,x11
G 4,5,160
G 6,7,176
S 24,0,4,24
S 25,0,5,25
S 24,1,6,24
S 25,1,7,25
G 4,5,304
S 24,2,4,24
S 25,2,5,25
G 4,5,144
c 28,8,9,32
c 10,10,4,32
c 11,11,5,32
.endm
.macro y4
CA 320,336,352,368,384,304
AB 9,32
add sp,x9,#0
.endm
.macro y5
BQ
G 29,30,0
BO #320
.endm
.macro a a,c,e,f,g,i,q,u,v
K \a
cbz x2,.L_\a\()_r
\q
E 26,27,0,64
E 13,17,0,80
E 19,21,0,96
p 112,224
p 128,240
p 144,256
p 160,272
p 176,288
Q 23,0,192
E 22,30,0,16
m 20,22,0xffffffff00000000
m 12,30,0xffffffff00000000
adr x29,.L_\a\()_m
b .L_\a\()_p
.L_\a\()_u:
G 1,2,208
X 2,2,1
b.eq .L_\a\()_t
I 1,1,88
H 1,2,208
.L_\a\()_p:
Q 3,1,8
tbnz x3,#63,.L_\a\()_u
E 16,14,1,16
\u .L_\a\()_u
Ac \c,\e,\f,\g,0,\i
.p2align 4
.L_\a\()_m:
e 16,16,14
b.lt .L_\a\()_u
C 14,14,15
AZ 28,28,28,32
b.cs .L_\a\()_1
AZ 10,10,10,32
b.cs .L_\a\()_01
AZ 11,11,11,32
b.cs .L_\a\()_001
C 24,24,26
C 25,25,27
Ac \c,\e,\f,\g,0,\i
.L_\a\()_001:
C 24,24,13
C 25,25,17
Ac \c,\e,\f,\g,16,\i
.L_\a\()_01:
AZ 11,11,30,32
b.cs .L_\a\()_011
C 24,24,19
C 25,25,21
Ac \c,\e,\f,\g,32,\i
.L_\a\()_011:
AQ 224,\c,\e,\f,\g,48,\i
.L_\a\()_1:
AZ 10,10,22,32
b.cs .L_\a\()_11
F 11,11,20
b.cs .L_\a\()_101
AQ 240,\c,\e,\f,\g,64,\i
.L_\a\()_101:
AQ 256,\c,\e,\f,\g,80,\i
.L_\a\()_11:
F 11,11,12
b.cs .L_\a\()_111
AQ 272,\c,\e,\f,\g,96,\i
.L_\a\()_111:
AQ 288,\c,\e,\f,\g,112,\i
.L_\a\()_t:
\v
.L_\a\()_r:
ret
.endm
.macro Bm a,c,q,u,v
a w5_dl3_666_11_\a,58,58,58,26,\c,\q,\u,\v
a w5_dl3_655_11_\a,58,59,59,26,\c,\q,\u,\v
a w5_dl3_555_11_\a,59,59,59,26,\c,\q,\u,\v
a w5_dl3_554_11_\a,59,59,60,26,\c,\q,\u,\v
a w5_dl3_554_10_\a,59,59,60,27,\c,\q,\u,\v
a w5_dl3_544_11_\a,59,60,60,26,\c,\q,\u,\v
a w5_dl3_544_10_\a,59,60,60,27,\c,\q,\u,\v
a w5_dl3_444_11_\a,60,60,60,26,\c,\q,\u,\v
a w5_dl3_444_10_\a,60,60,60,27,\c,\q,\u,\v
a w5_dl3_444_9_\a,60,60,60,28,\c,\q,\u,\v
a w5_dl3_444_8_\a,60,60,60,29,\c,\q,\u,\v
a w5_dl3_443_10_\a,60,60,61,27,\c,\q,\u,\v
a w5_dl3_443_8_\a,60,60,61,29,\c,\q,\u,\v
a w5_dl3_433_10_\a,60,61,61,27,\c,\q,\u,\v
a w5_dl3_433_8_\a,60,61,61,29,\c,\q,\u,\v
a w5_dl3_333_10_\a,61,61,61,27,\c,\q,\u,\v
a w5_dl3_333_9_\a,61,61,61,28,\c,\q,\u,\v
a w5_dl3_333_8_\a,61,61,61,29,\c,\q,\u,\v
a w5_dl3_333_7_\a,61,61,61,30,\c,\q,\u,\v
a w5_dl3_332_8_\a,61,61,62,29,\c,\q,\u,\v
a w5_dl3_332_7_\a,61,61,62,30,\c,\q,\u,\v
a w5_dl3_322_8_\a,61,62,62,29,\c,\q,\u,\v
a w5_dl3_322_7_\a,61,62,62,30,\c,\q,\u,\v
a w5_dl3_222_7_\a,62,62,62,30,\c,\q,\u,\v
.p2align 4
.globl v4300_k3_s4_\a
.globl v5050_dl3_s4_\a
v4300_k3_s4_\a:
v5050_dl3_s4_\a:
a w5_dl3_8k_\a,61,61,62,32,\c,\q,\u,\v
.endm
.macro C9 a,c,e,f,g,i
H 19,20,\a
H 21,22,\c
H 23,24,\e
H 25,26,\f
H 27,28,\g
H 29,30,\i
.endm
.macro CA a,c,e,f,g,i
G 19,20,\a
G 21,22,\c
G 23,24,\e
G 25,26,\f
G 27,28,\g
G 29,30,\i
.endm
.macro Ch
A 26,0
A 30,1
A 27,2
A 28,3
A 29,4
.endm
.macro AO
BU #160
C9 64,80,96,112,128,144
Ch
.endm
.macro AV a
CA 64,80,96,112,128,144
BO #160
\a:
ret
.endm
.macro Az
BU #128
C9 32,48,64,80,96,112
Ch
A 20,5
g 19
.endm
.macro AU
R 8,17
F 0,0,8
B 1,1,9
B 2,2,10
B 3,3,11
.endm
.macro Dh
AU
adc x4,x4,x12
.endm
.macro Di
AU
B 4,4,12
adc x5,x5,x13
.endm
.macro Ce
AU
B 4,4,12
B 5,5,13
adc x6,x6,x14
.endm
.macro Ae
AU
CB
adc x7,x7,x15
.endm
.macro CM
AU
CB
B 7,7,15
.endm
.macro Ad
CM
E 8,9,17,64
B 22,22,8
adc x23,x23,x9
.endm
.macro AR a
I 25,25,32
O 25,25,56
I 17,28,128
T 17,17,25,\a
R 8,17
e 0,0,8
N 1,1,9
N 2,2,10
N 3,3,11
.endm
.macro CE
N 4,4,12
N 5,5,13
N 6,6,14
.endm
.macro CL
AR 7
CE
N 7,7,15
.endm
.macro t a,c
lsl \a,\a,x22
lsr x16,\c,x15
orr \a,\a,x16
.endm
.macro BPP a
O 21,19,6
T 21,26,21,3
m 22,19,63
g 23
D 22,\a
J 15,64
Z 15,15,22
.endm
.macro Ap
E 8,9,21,0
E 10,11,21,16
E 12,13,21,32
.endm
.macro Ao
F 8,8,0
B 9,9,1
B 10,10,2
B 11,11,3
B 12,12,4
.endm
.macro Ay
M 8,9,21,0
M 10,11,21,16
M 12,13,21,32
.endm
.macro As a,c,e,f
\a:
ldr x16,[x17]
Ax 16,16,1
P 16,17,8
b.cs \a
\c:
C 19,19,20
X 30,30,1
L \e
CA 32,48,64,80,96,112
BO #128
\f:
ret
.endm
.macro B1
g 19
g 20
g 21
.endm
.macro Am
F 0,0,19
B 1,1,20
B 2,2,21
.endm
.macro Al
t x4,x3
t x3,x2
t x2,x1
t x1,x0
lsl x0,x0,x22
.endm
.macro DU a
.p2align 4
.globl \a
.globl _\a
\a:
_\a:
.endm
.macro A0 a,c,e,f,g,i,j,k
mul \i,\c,\e
smulh \j,\c,\e
mul \k,\i,\g
smulh \k,\k,\f
sub \a,\j,\k
.endm
.macro AS a,c,e,f,g,i,j
smulh \i,\c,\f
mul \j,\c,\e
msub \a,\i,\g,\j
.endm
.macro CU
S 8,20,0,19
S 8,21,1,8
S 8,22,2,8
S 8,23,3,8
S 8,24,4,8
S 9,26,0,25
S 9,27,1,9
S 9,28,2,9
S 9,29,3,9
S 9,30,4,9
.endm
.macro Av
I 17,17,64
.endm
.macro BR
R 0,17
Av
.endm
.macro CP
BR
CU
AS x10,x8,x5,x6,x14,x0,x1
Z 8,9,10
C 9,9,10
A0 x8,x8,x9,x14,x15,x0,x1,x2
.endm
.macro CV
BR
CU
A0 x8,x8,x8,x14,x15,x0,x1,x2
A0 x9,x9,x9,x14,x15,x0,x1,x2
BR
AS x10,x9,x0,x1,x14,x10,x11
Z 10,8,10
AS x11,x9,x2,x3,x14,x0,x1
Z 11,8,11
gN
AS x11,x9,x4,x5,x14,x0,x1
Z 11,8,11
AS x0,x9,x6,x7,x14,x1,x2
Z 0,8,0
A0 x11,x11,x0,x14,x15,x1,x2,x3
gN
.endm
.macro CR
AH 19,20,192
H 21,22,16
H 23,24,32
H 25,26,48
H 27,28,64
H 29,30,80
H 3,4,96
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
.macro gI
G 25,26,48
G 23,24,32
G 21,22,16
.endm
.macro gM
G 29,30,80
G 27,28,64
gI
A4 19,20,192
ret
.endm
.macro CO
F 20,20,0
B 21,21,1
B 22,22,2
B 23,23,3
B 24,24,4
B 25,25,5
.endm
.macro EF
CO
B 26,26,6
adc x27,x27,x7
.endm
.macro EE
CO
adc x26,x26,x6
.endm
.macro CF a,c,e,f,g,i,j
subs \a,x20,x0
sbcs \c,x21,x1
sbcs \e,x22,x2
sbcs \f,x23,x3
sbcs \g,x24,x4
sbcs \i,x25,x5
sbcs \j,x26,x6
.endm
.macro CT
V 20,8,20,hs
V 21,9,21,hs
V 22,10,22,hs
V 23,11,23,hs
V 24,12,24,hs
V 25,13,25,hs
V 26,14,26,hs
.endm
.macro gC
n 10,11,16,16
T 8,10,8,6
.endm
.macro Bv a,c,e,f,g
AB 17,96
add x13,sp,#112
I 16,17,16
AA 12,13,8
m 8,12,\c
O 9,12,\a
gC
R 20,8
T 9,11,9,6
R 0,9
\e
J 15,\g
\f:
AA 12,13,8
m 8,12,\c
O 9,12,\a
gC
R 0,8
\e
T 9,11,9,6
R 0,9
\e
X 15,15,1
L \f
ldp x16,x19,[x17]
.endm
.macro Cg
AO
stp xzr,xzr,[sp,#0]
stp xzr,xzr,[sp,#16]
.endm
.macro Ca
T 8,19,8,6
R 0,8
CF x20,x21,x22,x23,x24,x25,x26
.endm
.macro Cf
I 19,19,64
R 0,19
CF x8,x9,x10,x11,x12,x13,x14
.endm
K _w23_cof_gap_filter_asm
i 3,.Lv
i 2,.Lt
i 1,.Lr
AF 0
.Lr:
h 1,4
W .Li
b.hi .Ls
D 0,.Li
.Ls:
J 4,1
lsl x4,x4,#59
BZ 1,4
W .L2
b.hi .Le
D 0,.L2
.Le:
AF 2
.Lt:
h 2,16
W .Le
b.hi .Lu
d 4,1,0
D 4,.Le
.Lu:
J 4,1
lsl x4,x4,#56
BZ 2,4
W .L2
AF 3
.Lv:
h 3,1024
W .Lw
b.hi .L2
d 4,2,1
d 4,4,0
i 4,.L2
.Lw:
AF 3
.Li:
AF 0
.L2:
AF 1
K _w23_mont_inv64_asm
A 1,0
J 2,2
AY
AY
AY
AY
AY
neg x0,x1
ret
K _w23_mont_mul3_asm
Ak
AL 19,20,2,21
AL 22,23,3,24
gQ
J 25,0
.Lx:
A5 9,1,25
Y 9,19
Ar
Y 9,20
F 6,6,10
Aq
Y 9,21
F 7,7,10
BP
F 8,8,12
A6 26
l 9,5,4
Y 9,22
Ar
Y 9,23
CJ
Y 9,24
F 6,7,10
Aq
F 7,8,12
j 8,26
A7 25
h 25,3
W .Lx
e 10,5,22
N 11,6,23
N 12,7,24
Ah 13,8
W .Ly
A 5,10
A 6,11
A 7,12
.Ly:
M 5,6,0,0
z 7,0,16
AN
ret
K _w23_mont_mul4_asm
AH 29,30,112
BV
H 0,1,96
AD 19,20,2,21,22
AD 23,24,3,25,26
gQ
J 9,0
J 27,0
.Lz:
AB 0,104
A5 14,0,27
Y 14,19
Ar
Y 14,20
F 6,6,10
Aq
Y 14,21
F 7,7,10
BP
Y 14,22
F 8,8,10
j 13,11
F 8,8,12
j 12,13
F 9,9,12
A6 28
l 14,5,4
Y 14,23
Ar
Y 14,24
CJ
Y 14,25
F 6,7,10
Aq
Y 14,26
F 7,8,10
BP
F 8,9,12
j 9,28
A7 27
h 27,4
W .Lz
e 10,5,23
N 11,6,24
N 12,7,25
N 13,8,26
Ah 14,9
W .LA
A 5,10
A 6,11
A 7,12
A 8,13
.LA:
AB 0,96
M 5,6,0,0
M 7,8,0,16
BQ
A4 29,30,112
ret
.macro ya a,b,c,d
l \a,\c,\d
U \b,\c,\d
.endm
.macro _R3 a,b,c,d,e
l 12,\a,22
BI
h \a,1
B \b,\b,15
B \c,\c,17
j 29,29
F \b,\b,14
B \c,\c,16
B \d,\d,29
A6 \e
.endm
.macro _R3L a,b,c,d
l 12,\a,22
BI
h \a,1
B \b,\b,15
B \c,\c,17
j 29,29
F \b,\b,14
B \c,\c,16
adc x\d,x\d,x29
.endm
.macro _R4 a,b,c,d,e,f
l 12,\a,22
BI
ya 5,6,12,28
h \a,1
B \b,\b,15
B \c,\c,17
B \d,\d,5
j 6,6
F \b,\b,14
B \c,\c,16
B \d,\d,29
B \e,\e,6
A6 \f
.endm
.macro _R4L a,b,c,d,e
l 12,\a,22
BI
ya 5,6,12,28
h \a,1
B \b,\b,15
B \c,\c,17
B \d,\d,5
j 6,6
F \b,\b,14
B \c,\c,16
B \d,\d,29
adc x\e,x\e,x6
.endm
.macro gS
gq
gy
j 4,13
gx
adc x4,x4,x4
gu
l 15,7,7
gr
adc x4,x4,x15
_R3 0,1,2,3,10
_R3 1,2,3,4,11
F 4,4,10
j 7,11
_R3L 2,3,4,7
A 5,3
A 6,4
.endm
.macro gT
gq
ya 12,4,5,8
F 3,3,12
j 4,4
gy
B 4,4,13
A6 9
ya 12,13,6,8
F 4,4,12
B 9,9,13
A6 10
ya 12,13,7,8
F 9,9,12
adc x10,x10,x13
gx
B 4,4,4
B 9,9,9
adc x10,x10,x10
gu
ya 15,16,7,7
l 17,8,8
gr
B 4,4,15
B 9,9,16
adc x10,x10,x17
_R4 0,1,2,3,4,30
_R4 1,2,3,4,9,0
F 9,9,30
j 0,0
_R4 2,3,4,9,10,30
F 10,10,0
j 11,30
_R4L 3,4,9,10,11
A 5,4
A 6,9
A 7,10
A 8,11
.endm
K _w23_mr3_base2_asm
.macro gJ
Ak
A 19,0
A 21,1
I 20,21,64
C2
.endm
gJ
Q 7,19,16
J 10,0
J 11,0
J 12,0
J 13,1
i 7,.L8
i 6,.L7
AM 8,5
.macro Bp
J 9,63
Z 9,9,8
.endm
Bp
lsl x10,x13,x9
I 8,8,129
b .L1
.L7:
AM 8,6
Bp
lsl x11,x13,x9
I 8,8,65
b .L1
.L8:
AM 8,7
Bp
lsl x12,x13,x9
A7 8
.L1:
CY
A6 13
e 14,10,5
N 15,11,6
N 16,12,7
Ah 17,13
W .L9
A 10,14
A 11,15
A 12,16
.L9:
o 8,1,.L1
M 10,11,20,0
z 12,20,16
CI
Q 7,19,16
A 25,5
A 26,6
A 27,7
sub x5,x5,#1
J 23,0
.LB:
tbnz x5,#0,.LC
c 5,6,5,1
c 6,7,6,1
O 7,7,1
A7 23
b .LB
.LC:
M 5,6,21,32
z 7,21,48
i 7,.LE
i 6,.LD
A8 24,5,8,63
b .Lj
.LD:
A8 24,6,8,127
b .Lj
.LE:
A8 24,7,8,191
.Lj:
AL 5,6,20,7
.macro gD
m 10,24,63
lsr x9,x9,x10
.endm
.LF:
gS
O 8,24,6
I 9,21,32
A5 9,9,8
gD
tbz x9,#0,.LI
F 5,5,5
B 6,6,6
adc x7,x7,x7
.LI:
X 24,24,1
b.ge .LF
.L3:
BC 12,13,14
W .L4
A 5,12
A 6,13
A 7,14
b .L3
.L4:
AL 8,9,20,10
e 12,25,8
N 13,26,9
sbc x14,x27,x10
s 11,5,8
s 15,6,9
s 16,7,10
d 11,11,15
d 11,11,16
D 11,.Lf
a2
b.le .LK
M 12,13,21,0
z 14,21,16
.LJ:
gS
BC 8,9,10
V 5,8,5,hs
V 6,9,6,hs
V 7,10,7,hs
AL 12,13,21,14
a2
b.gt .LJ
.LK:
J 0,0
b .LL
.Lf:
J 0,1
.LL:
AN
ret
K _w23_mr4_base2_asm
gJ
E 7,8,19,16
J 10,0
J 11,0
J 12,0
J 13,0
J 15,1
i 8,.Lc
i 7,.Lb
i 6,.La
B8 5,x10,193
b .L0
.La:
B8 6,x11,129
b .L0
.Lb:
B8 7,x12,65
b .L0
.Lc:
B8 8,x13,1
.L0:
CY
B 13,13,13
A6 14
e 15,10,5
N 16,11,6
N 17,12,7
N 23,13,8
Ah 24,14
W .Ld
A 10,15
A 11,16
A 12,17
A 13,23
.Ld:
o 9,1,.L0
M 10,11,20,0
M 12,13,20,16
CI
E 7,8,19,16
A 25,5
A 26,6
A 27,7
A 28,8
sub x5,x5,#1
J 23,0
.LM:
tbnz x5,#0,.LN
c 5,6,5,1
c 6,7,6,1
c 7,8,7,1
O 8,8,1
A7 23
b .LM
.LN:
M 5,6,21,32
M 7,8,21,48
i 8,.LQ
i 7,.LP
i 6,.LO
A8 24,5,9,63
b .Lg
.LO:
A8 24,6,9,127
b .Lg
.LP:
A8 24,7,9,191
b .Lg
.LQ:
A8 24,8,9,255
.Lg:
AD 5,6,20,7,8
.LR:
gT
O 10,24,6
I 9,21,32
A5 9,9,10
gD
tbz x9,#0,.LT
F 5,5,5
B 6,6,6
B 7,7,7
adc x8,x8,x8
.LT:
X 24,24,1
b.ge .LR
.L5:
BC 14,15,16
N 17,8,28
W .L6
A 5,14
A 6,15
A 7,16
A 8,17
b .L5
.L6:
AD 9,10,20,11,12
e 14,25,9
N 15,26,10
N 16,27,11
sbc x17,x28,x12
s 13,5,9
s 0,6,10
s 1,7,11
s 2,8,12
gF
gz
b.le .LV
M 14,15,21,0
M 16,17,21,16
.LU:
gT
BC 9,10,11
N 12,8,28
V 5,9,5,hs
V 6,10,6,hs
V 7,11,7,hs
V 8,12,8,hs
AD 14,15,21,16,17
gz
b.gt .LU
.LV:
J 0,0
b .LW
.Lh:
J 0,1
.LW:
AN
ret
K w23_d5_strip68_u472_asm
D 0,.Lo
D 1,.Lo
D 2,.Lo
D 3,.Lo
Ak
A 19,0
A 20,1
A 21,2
A 24,3
A 25,4
J 26,0
R 0,19
.macro c6 k
R 8,20
I 20,20,64
l 22,1,9
U 23,1,9
F 22,22,0
j 23,23
AG 2,10
AG 3,11
AG 4,12
AG 5,13
AG 6,14
AG 7,15
A 29,8
R 8,21
I 21,21,64
udiv x27,x23,x29
q 23,27,29,23
c 27,23,22,57
U 27,27,8
lsl x27,x27,#1
q 22,27,29,22
Bs x9,9,.K5\k
.K3\k:
Bs x11,11,.K6\k
.K4\k:
D 13,.KX\k
Bs x13,13,.K7\k
.KX\k:
.endm
.macro c7 r,l
str x\r,[x25,x26,lsl #3]
A7 26
b \l
.endm
X 24,24,4
W .Lk8t
.p2align 4
.Lk8:
.irp k_,0,1,2,3
c6 \k_
.endr
X 24,24,4
b.hs .Lk8
.Lk8t:
Ax 24,24,4
f .Lk8e
.Lk81:
c6 4
o 24,1,.Lk81
.Lk8e:
A 0,26
AN
ret
.irp k_,0,1,2,3,4
.K5\k_:
c7 9,.K3\k_
.K6\k_:
c7 11,.K4\k_
.K7\k_:
c7 13,.KX\k_
.endr
.Lo:
AF 0
Bm ls64,E8,y0,y2,y4
Bm nols64,E9,y1,y3,y5
DU w27_norm_g_split_ls64_asm
CR
J 12,9
.L09:
ldp x14,x15,[x17]
Q 11,17,16
Av
CP
A 16,8
.rept 5
CP
A0 x16,x16,x8,x14,x15,x0,x1,x2
.endr
gV x16,x11
CH
L .L09
Bv 27,0x7ffffff,EF,.L21,8
U 8,27,16
Ca
N 27,27,7
Cf
N 15,27,7
CT
V 27,15,27,hs
CK
M 26,27,16,48
gM
DU w27_norm_f_ls64_asm
CR
J 12,7
.L0a:
ldp x14,x15,[x17]
Q 7,17,16
C8 7,184
Av
CV
A 16,10
.rept 5
CV
A0 x16,x16,x10,x14,x15,x0,x1,x2
.endr
AB 7,184
gV x16,x7
CH
L .L0a
Bv 28,0xfffffff,EE,.L22,6
U 8,26,16
Ca
Cf
CT
CK
z 26,16,48
gM
.macro CC s
.globl \s
.globl _\s
\s:
_\s:
.endm
.macro Ci s
.endm
.macro Eg
st64b x0,[x17]
Av
.endm
.macro Eh
M 6,7,17,48
M 4,5,17,32
M 2,3,17,16
A2 0,1,17,64
.endm
.macro BS
I 2,2,1
Z 7,7,12
Z 4,4,12
C 5,5,21
C 6,6,22
e 3,3,20
C 20,20,8
.endm
.macro Cj
E 7,4,25,56
Q 12,25,80
E 5,6,25,88
E 21,22,25,104
.endm
.macro gE
Z 14,7,13
AK x0,x14
C 15,4,13
cmp x0,x15,asr #32
.endm
.macro Be
A 25,0
A 26,1
.endm
.macro CG s,m
CC \s
cbz x1,.L_\s\()_z
AH 29,30,80
Bn
H 25,26,48
H 27,28,64
Be
A 27,2
A 17,3
A 28,3
.L_\s\()_o:
E 2,19,25,8
h 19,0
b.lt .L_\s\()_s
E 3,20,25,24
E 8,9,25,40
h 8,0
b.le .L_\s\()_s
e 3,19,3
b.lt .L_\s\()_r
Cj
U 0,19,9
cmp x0,#1024,lsl #12
b.hs .L_\s\()_c
add x0,x19,#2048,lsl #12
tst x0,#-0x4000000000
b.ne .L_\s\()_c
.p2align 4
.L_\s\()_m:
U 13,3,9
A5 13,27,13
gE
b.gt .L_\s\()_mn
AK x1,x15
\m
.L_\s\()_mn:
BS
b.ge .L_\s\()_m
.L_\s\()_s:
I 25,25,120
X 26,26,1
b.ne .L_\s\()_o
Z 0,17,28
O 0,0,6
G 27,28,64
G 25,26,48
G 21,22,32
G 19,20,16
A4 29,30,80
ret
.L_\s\()_c:
BZ 3,19
V 16,19,3,gt
U 13,16,9
cmp x13,#1024,lsl #12
b.lo .L_\s\()_ci
O 13,13,6
A5 13,27,13
lsl x13,x13,#3
b .L_\s\()_ck
.L_\s\()_ci:
A5 13,27,13
.L_\s\()_ck:
gE
b.gt .L_\s\()_cn
AK x1,x15
A 10,3
A 3,16
\m
A 3,10
.L_\s\()_cn:
BS
b.ge .L_\s\()_c
b .L_\s\()_s
.L_\s\()_r:
h 20,0
b.ge .L_\s\()_s
Cj
.L_\s\()_rl:
BS
b.ge .L_\s\()_c
h 20,0
b.lt .L_\s\()_rl
b .L_\s\()_s
.L_\s\()_z:
J 0,0
ret
Ci \s
.endm
CG w28_upper_lut22_batch_ls64,Eg
CG w28_upper_lut22_batch_nols64,Eh
CC w28_e8_owner_drain_nols64
D 1,.LZ
gP
O 11,12,11
D 11,.L28d8
.L28d64:
.rept 256
At
.endr
u 1
L .L28d64
.L28d8:
k 11,12,3,8
D 11,.Ll
.Ln:
At
u 1
L .Ln
.Ll:
m 11,12,7
D 11,.LZ
.Lp:
AA 0,9,8
Bo
u 1
L .Lp
.LZ:
ret
Ci w28_e8_owner_drain_nols64
.macro BB s
.p2align 4
.globl \s
\s:
.endm
.macro Em p
ldp x0,x1,[\p,#0]
P 19,0,8
P 20,1,8
stp x0,x1,[\p],#16
ldp x0,x1,[\p,#0]
P 21,0,8
P 22,1,8
stp x0,x1,[\p],#16
ldp x0,x1,[\p,#0]
P 23,0,8
P 24,1,8
stp x0,x1,[\p],#16
ldp x0,x1,[\p,#0]
P 25,0,8
P 26,1,8
stp x0,x1,[\p],#16
.endm
.macro En p
ldp x0,x1,[\p,#-16]!
P 19,1,8
P 20,0,8
stp x0,x1,[\p,#0]
ldp x0,x1,[\p,#-16]!
P 21,1,8
P 22,0,8
stp x0,x1,[\p,#0]
ldp x0,x1,[\p,#-16]!
P 23,1,8
P 24,0,8
stp x0,x1,[\p,#0]
ldp x0,x1,[\p,#-16]!
P 25,1,8
P 26,0,8
stp x0,x1,[\p,#0]
.endm
.macro v a
E 8,9,28,0
\a x8
\a x9
A2 8,9,28,16
.endm
.macro Qx r
ldr x0,[x8]
P \r,0,8
P 0,8,8
.endm
.macro Qy r
sub x8,x8,#8
ldr x0,[x8]
P \r,0,8
str x0,[x8]
.endm
.macro CZ s,e,g,p
BB \s
D 1,.L\p\()9
D 3,.L\p\()9
AH 29,30,96
Bn
H 23,24,48
H 25,26,64
H 27,28,80
A 29,0
A 30,1
A 27,3
A 19,2
I 20,2,1
I 21,2,2
I 22,2,3
I 23,2,4
I 24,2,5
I 25,2,6
I 26,2,7
O 16,30,1
D 16,.L\p\()6
O 17,27,3
D 17,.L\p\()5
.p2align 4
.L\p\()1:
A 28,29
O 16,30,4
D 16,.L\p\()3
.p2align 4
.L\p\()2:
v \e
v \e
v \e
v \e
v \e
v \e
v \e
v \e
o 16,1,.L\p\()2
.L\p\()3:
k 16,30,1,3
D 16,.L\p\()4
.L\p\()a:
v \e
o 16,1,.L\p\()a
.L\p\()4:
I 19,19,8
I 20,20,8
I 21,21,8
I 22,22,8
I 23,23,8
I 24,24,8
I 25,25,8
I 26,26,8
o 17,1,.L\p\()1
.L\p\()5:
m 17,27,7
D 17,.L\p\()6
.L\p\()b:
A 28,29
bic x16,x30,#1
.L\p\()c:
ldr x8,[x28]
\g 19
P 8,28,8
o 16,1,.L\p\()c
I 19,19,1
o 17,1,.L\p\()b
.L\p\()6:
m 16,30,1
D 16,.L\p\()8
bic x15,x30,#1
T 28,29,15,3
D 15,.L\p\()7
Z 19,19,27
.L\p\()7:
ldr x8,[x28]
A 17,27
A 15,19
.L\p\()d:
\g 15
I 15,15,1
o 17,1,.L\p\()d
P 8,28,8
.L\p\()8:
gO
G 19,20,16
A4 29,30,96
ret
.L\p\()9:
ret
.endm
CZ w28_b15_build_batch_fwd_nols64,Em,Qx,f
CZ w28_b15_build_batch_rev_nols64,En,Qy,r
BB w28_b15_snap_pack8_nols64_asm
D 0,.Lm
D 1,.Lm
D 2,.Lm
A 10,0
A 9,1
T 12,0,2,4
A 11,2
u 32
W .Lk
.p2align 4
.L9X:
.macro gG
n 0,1,9,16
A2 0,1,10,16
stp x1,x0,[x12,#-16]!
.endm
.rept 16
gG
.endr
u 32
b.hs .L9X
.Lk:
Ax 11,11,32
f .Lm
u 2
W .L9Y
.LS:
gG
u 2
b.hs .LS
.L9Y:
Ax 11,11,2
f .Lm
AA 0,9,8
P 0,10,8
str x0,[x12,#-8]!
.Lm:
ret
BB w28_s4_owner_drain_nols64
D 0,.Lq
D 1,.Lq
gP
O 11,12,9
D 11,.L9a
.p2align 4
.L9b:
.rept 64
At
.endr
u 1
L .L9b
.L9a:
k 11,12,3,6
D 11,.L9c
.L9d:
At
u 1
L .L9d
.L9c:
m 11,12,7
D 11,.Lq
.L9e:
AA 0,9,8
Bo
u 1
L .L9e
.Lq:
ret
.macro BJ
T 17,17,15,6
.endm
.macro C6
AA 16,27,8
k 15,16,0,48
.endm
.macro Au
C6
Q 17,29,0
BJ
R 0,17
Q 15,28,0
U 25,16,15
O 24,16,48
.endm
.macro Ai
C 25,25,13
.endm
.macro BN
U 13,16,15
Ai
.endm
.macro C3 b,c,r1,r2
n 16,\r1,27,16
E 15,14,28,\b
BN
U 13,\r1,14
Ai
E 17,\r2,29,\c
.endm
.macro C4 a,f,r1,r2
k 15,16,0,48
BJ
\a
O 15,\r1,48
orr x24,x24,x15,lsl #\f
k 15,\r1,0,48
T 17,\r2,15,6
\a
.endm
.macro BX a,b,c,e,f,r1,r2
C3 \b,\c,\r1,\r2
O 15,16,48
orr x24,x24,x15,lsl #\e
C4 \a,\f,\r1,\r2
.endm
.macro C5 a,b,c,e,r1,r2
C3 \b,\c,\r1,\r2
O 24,16,48
C4 \a,\e,\r1,\r2
.endm
.macro BW a,b,c,d,e,f
BX \a,\b,\c,\e,\f,7,23
.endm
.macro BY a,b,c,d,e
C5 \a,\b,\c,\e,7,23
.endm
.macro Cb
Au
BX Ae,8,8,12,24,21,22
Ag Ae,24,24,36
r Ae,64
C5 Ae,32,32,12,21,22
BX Ae,48,48,24,36,21,22
r Ae,72
AR 6
CE
sbc x7,x7,x15
.endm
.macro C7
U 15,16,15
C 25,25,15
.endm
.macro Ag a,b,c,d
C6
Q 17,29,\c
BJ
\a
Q 15,28,\b
C7
O 15,16,48
orr x24,x24,x15,lsl #\d
.endm
.macro r a,b
Q 17,29,\b
T 17,17,24,6
\a
.endm
.macro Cl
Au
BW Dh,8,8,16,12,24
r Dh,40
BY Dh,24,24,32,12
r Dh,48
AR 6
sbc x4,x4,x12
.endm
.macro gA
Au
BW Di,8,8,16,12,24
r Di,48
BY Di,24,24,32,12
Ag Di,40,40,24
r Di,56
AR 6
N 4,4,12
sbc x5,x5,x13
.endm
.macro gB
Au
BW Ce,8,8,16,12,24
Ag Ce,24,24,36
r Ce,56
BY Ce,32,32,40,12
Ag Ce,48,48,24
r Ce,64
AR 6
N 4,4,12
N 5,5,13
sbc x6,x6,x14
.endm
.macro B6
k 15,16,0,47
T 17,17,15,7
.endm
.macro gH
U 13,20,14
Ai
O 19,16,47
O 15,20,47
.endm
.macro Ba
n 16,20,27,16
.endm
.macro Cd a,b
Ba
E 15,14,28,0
U 25,16,15
gH
orr x19,x19,x15,lsl #\b
E 17,21,29,0
B6
R 0,17
.endm
.macro B7
k 15,20,0,47
T 17,21,15,7
.endm
.macro BQQ a,b,c,d
Ba
E 15,14,28,\b
BN
gH
orr x19,x19,x15,lsl #\d
E 17,21,29,\c
B6
\a
B7
\a
.endm
.macro Bz a,b,c,d
AA 16,27,8
Q 15,28,\b
C7
O 15,16,47
orr x19,x19,x15,lsl #\d
Q 17,29,\c
B6
\a
.endm
.macro BL a,b
Q 17,29,\b
T 17,17,19,7
\a
.endm
K _w32_crt5_priv48_u128_ls64_asm
D 1,.Ly3
AO
B1
.Ly2:
Cl
Am
Aa 3,3
j 4,4
y 0,1
A 19,2
A 20,3
A 21,4
BH .Ly2
P 21,26,8
AV .Ly3
K _w32_crt6_priv48_u192_ls64_asm
D 1,.Lya
AO
B1
.Ly9:
gA
Am
Ab 3,4,5,0,1
Br
BH .Ly9
P 21,26,8
AV .Lya
.macro j0 a,b,c,d,e,f,g
R 8,17
F \a,\a,8
A9 \b,9,\c,10
B \d,\d,11
adcs x\e,x12,xzr
adcs x\f,x13,xzr
adc x\g,x14,xzr
.endm
.macro j1 a,b,c,d,e,f,g
R 8,17
F \a,\a,8
A9 \b,9,\c,10
A9 \d,11,\e,12
B \f,\f,13
adc x\g,x\g,x14
.endm
.macro j2 a,b,c,d,e,f,g
k 15,7,0,48
T 17,16,15,6
j1 \a,\b,\c,\d,\e,\f,\g
.endm
.macro j3 o,a,b,c,d,e,f,g
k 15,16,0,48
E 17,16,29,\o
BJ
j1 \a,\b,\c,\d,\e,\f,\g
j2 \a,\b,\c,\d,\e,\f,\g
.endm
.macro j4 o,a,b,c,d,e,f,g
Q 17,29,\o
T 17,17,24,6
j1 \a,\b,\c,\d,\e,\f,\g
.endm
.macro j5 s,t
O 15,16,48
orr x24,x24,x15,lsl #\s
O 15,7,48
orr x24,x24,x15,lsl #\t
.endm
.macro j6 a,b,c,d,e,f,g
n 16,7,27,56
U 25,16,19
U 13,7,20
Ai
O 24,16,48
O 15,7,48
orr x24,x24,x15,lsl #12
k 15,16,0,48
E 17,16,29,0
BJ
j0 \a,\b,\c,\d,\e,\f,\g
j2 \a,\b,\c,\d,\e,\f,\g
E 16,7,27,-40
U 13,16,21
Ai
U 13,7,22
Ai
j5 24,36
j3 16,\a,\b,\c,\d,\e,\f,\g
j4 56,\a,\b,\c,\d,\e,\f,\g
Q 16,27,-24
U 13,16,23
Ai
O 24,16,48
k 15,16,0,48
Q 17,29,32
BJ
j1 \a,\b,\c,\d,\e,\f,\g
E 16,7,27,-16
E 15,14,28,-88
BN
U 13,7,14
Ai
j5 12,24
j3 40,\a,\b,\c,\d,\e,\f,\g
j4 64,\a,\b,\c,\d,\e,\f,\g
I 25,25,32
O 25,25,56
T 17,28,25,6
R 8,17
e \a,\a,8
N \b,\b,9
N \c,\c,10
N \d,\d,11
N \e,\e,12
N \f,\f,13
sbc x\g,x\g,x14
y \a,\b
P \c,26,8
.endm
K _w32_crt7_priv48_u192_ls64_asm
D 1,.Lyh
AO
E 19,20,28,0
E 21,22,28,16
Q 23,28,32
I 28,28,128
g 0
g 1
g 2
g 3
X 30,30,8
W .L7_t
.p2align 4
.L00:
j6 0,1,2,3,4,5,6
j6 3,4,5,6,0,1,2
j6 6,0,1,2,3,4,5
j6 2,3,4,5,6,0,1
j6 5,6,0,1,2,3,4
j6 1,2,3,4,5,6,0
j6 4,5,6,0,1,2,3
j6 0,1,2,3,4,5,6
A 0,3
A 1,4
A 2,5
A 3,6
X 30,30,8
b.hs .L00
.L7_t:
Ax 30,30,8
f .L7_e
.L7_1:
j6 0,1,2,3,4,5,6
A 0,3
A 1,4
A 2,5
A 3,6
BK
L .L7_1
.L7_e:
y 0,1
y 2,3
AV .Lyh
K _w32_crt8_priv48_u192_ls64_asm
D 1,.Lyo
AO
B1
g 22
g 23
.Lyn:
H 21,22,0
Cb
G 21,22,0
Am
A9 3,22,4,23
Ab 5,6,7,0,1
Br
A 22,6
A 23,7
BH .Lyn
y 21,22
P 23,26,8
AV .Lyo
.macro gK
F 0,0,8
A9 1,9,2,10
A9 3,11,4,12
.endm
.macro gL
G 8,9,0
y 8,9
G 8,9,16
y 8,9
.endm
.macro cA a,b,c,d,e
R 8,17
F \a,\a,8
A9 \b,9,\c,10
A9 \d,11,\e,12
.endm
.macro c0 a,b,c,d,e,f,g,h,i
cA \a,\b,\c,\d,\e
adcs x\f,x13,xzr
adcs x\g,x14,xzr
adcs x\h,x15,xzr
Q 8,17,64
adc x\i,x8,xzr
.endm
.macro c1 a,b,c,d,e,f,g,h,i
cA \a,\b,\c,\d,\e
A9 \f,13,\g,14
B \h,\h,15
Q 8,17,64
adc x\i,x\i,x8
.endm
.macro c2 a,b,c,d,e,f,g,h,i
R 8,17
e \a,\a,8
N \b,\b,9
N \c,\c,10
N \d,\d,11
N \e,\e,12
N \f,\f,13
N \g,\g,14
N \h,\h,15
Q 8,17,64
sbc x\i,x\i,x8
.endm
.macro c8 s
orr x19,x19,x15,lsl #\s
.endm
.macro c3 o,p
E 16,20,27,\o
E 15,14,28,\p
BN
.endm
.macro c4 m,o
E 17,21,29,\o
B6
\m
B7
\m
.endm
.macro p0
c1 0,1,2,3,4,5,6,7,22
.endm
.macro p1
c1 4,5,6,7,22,0,1,2,3
.endm
.macro p2
c1 22,0,1,2,3,4,5,6,7
.endm
.macro p3
c1 3,4,5,6,7,22,0,1,2
.endm
.macro p4
c1 7,22,0,1,2,3,4,5,6
.endm
.macro p5
c1 2,3,4,5,6,7,22,0,1
.endm
.macro p6
c1 6,7,22,0,1,2,3,4,5
.endm
.macro p7
c1 1,2,3,4,5,6,7,22,0
.endm
.macro c5 m,a,b,c,d,e,f,g,h,i
n 16,20,27,72
E 15,14,28,-128
U 25,16,15
gH
c8 13
E 17,21,29,0
B6
c0 \a,\b,\c,\d,\e,\f,\g,\h,\i
B7
\m
c3 -56,-112
U 13,20,14
Ai
O 15,16,47
c8 26
E 17,21,29,16
B6
\m
BL \m,72
O 19,20,47
B7
\m
c3 -40,-96
U 13,20,14
Ai
O 15,16,47
c8 13
O 15,20,47
c8 26
c4 \m,32
BL \m,80
c3 -24,-80
gH
c8 13
c4 \m,48
ldur x16,[x27,#-8]
U 15,16,23
C 25,25,15
O 15,16,47
c8 25
Q 17,29,64
B6
\m
T 17,24,19,7
\m
I 25,25,32
O 25,25,56
T 17,28,25,7
c2 \a,\b,\c,\d,\e,\f,\g,\h,\i
y \a,\b
y \c,\d
.endm
K _w32_crt9_priv47_u256_ls64_asm
D 1,.Lyv
AO
Q 23,28,64
I 28,28,128
Q 24,29,88
g 0
g 1
g 2
g 3
g 4
X 30,30,8
W .L9_t
.p2align 4
.L02:
c5 p0,0,1,2,3,4,5,6,7,22
c5 p1,4,5,6,7,22,0,1,2,3
c5 p2,22,0,1,2,3,4,5,6,7
c5 p3,3,4,5,6,7,22,0,1,2
c5 p4,7,22,0,1,2,3,4,5,6
c5 p5,2,3,4,5,6,7,22,0,1
c5 p6,6,7,22,0,1,2,3,4,5
c5 p7,1,2,3,4,5,6,7,22,0
A 4,0
A 0,5
A 1,6
A 2,7
A 3,22
X 30,30,8
b.hs .L02
.L9_t:
Ax 30,30,8
f .L9_e
.L9_1:
c5 p0,0,1,2,3,4,5,6,7,22
A 0,4
A 1,5
A 2,6
A 3,7
A 4,22
BK
L .L9_1
.L9_e:
y 0,1
y 2,3
P 4,26,8
AV .Lyv
K _w32_crt10_priv47_u256_ls64_asm
D 1,.Ly1
Cg
stp xzr,xzr,[sp,#32]
.Ly0:
Cd Ad,13
E 22,23,17,64
B7
Ad
BA Ad,16,80,24
BA Ad,40,88,48
Ba
E 15,14,28,64
BN
U 13,20,14
Ai
O 15,16,47
orr x19,x19,x15,lsl #25
O 15,20,47
orr x19,x19,x15,lsl #37
E 17,21,29,64
B6
Ad
B7
Ad
BL Ad,96
CL
E 8,9,17,64
N 22,22,8
sbc x23,x23,x9
G 8,9,0
G 10,11,16
G 12,13,32
gK
B 5,5,13
Aa 6,6
Ab 7,22,23,0,1
gR
H 22,23,32
BK
L .Ly0
gL
G 8,9,32
y 8,9
AV .Ly1
K _w32_crt5_priv48_unalign_ls64_asm
D 1,.Ly7
Az
.Ly6:
Cl
BF .Ly8,x4
Al
.Ly8:
Ap
Ao
B 13,13,23
Ay
BE .Ly4,48,.Ly5,.Ly6,.Ly7
K _w32_crt6_priv48_unalign_ls64_asm
D 1,.Lye
Az
.Lyd:
gA
BF .Lyf,x5
t x5,x4
Al
.Lyf:
Ap
Q 14,21,48
Ao
A9 13,5,14,23
Ay
z 14,21,48
BE .Lyb,56,.Lyc,.Lyd,.Lye
K _w32_crt7_priv48_unalign_ls64_asm
D 1,.Lyl
Az
.Lyk:
gB
BF .Lym,x6
t x6,x5
t x5,x4
Al
.Lym:
Ap
E 14,15,21,48
Ao
A9 13,5,14,6
B 15,15,23
Ay
M 14,15,21,48
BE .Lyi,64,.Lyj,.Lyk,.Lyl
K _w32_crt8_priv48_unalign_ls64_asm
D 1,.Lys
Az
.Lyr:
Cb
BF .Lyt,x7
t x7,x6
t x6,x5
t x5,x4
Al
.Lyt:
Ap
E 14,15,21,48
Q 16,21,64
Ao
A9 13,5,14,6
A9 15,7,16,23
Ay
M 14,15,21,48
z 16,21,64
BE .Lyp,72,.Lyq,.Lyr,.Lys
.macro AJ a,b
add x16,\b,\a,lsl #6
R 8,16
C 0,0,8
C 1,1,9
C 2,2,10
C 3,3,11
C 4,4,12
C 5,5,13
C 6,6,14
C 7,7,15
.endm
K _w32_pack_priv45_u128_g5_ls64_asm
D 2,.Lyx
Bu 32
E 21,22,3,0
.p2align 4
.Lyw:
n 16,17,1,16
k 19,16,0,58
c 20,17,16,58
Bt 20
O 17,17,39
T 16,21,20,6
R 8,16
C 4,19,8
C 5,19,9
C 6,19,10
C 7,19,11
C 20,19,12
T 16,22,17,6
R 8,16
C 4,4,8
C 5,5,9
C 6,6,10
C 7,7,11
C 20,20,12
A2 4,5,0,40
M 6,7,0,-24
z 20,0,-8
o 2,1,.Lyw
G 21,22,16
A4 19,20,32
.Lyx:
ret
.macro j7
n 16,17,26,24
Q 19,26,-8
k 20,16,0,57
c 16,17,16,57
Bt 16
T 16,21,16,6
R 8,16
a0 0,20,8,1,9,2
c 16,19,17,38
Bt 16
AJ x16,x22
O 16,19,19
AJ x16,x23
st64b x0,[x25]
I 25,25,64
.endm
K _w32_pack_priv45_u192_g8_ls64_asm
D 2,.Lyz
Bu 64
H 23,24,32
H 25,26,48
Be
A 24,2
AL 21,22,3,23
X 24,24,8
W .L8_t
.p2align 4
.L01:
j7
j7
j7
j7
j7
j7
j7
j7
X 24,24,8
b.hs .L01
.L8_t:
Ax 24,24,8
f .L8_e
.Lyy:
j7
o 24,1,.Lyy
.L8_e:
gI
A4 19,20,64
.Lyz:
ret
.macro Aw a,b
T \a,\a,\b,4
E 8,9,\a,0
C 0,0,8
C 1,1,9
.endm
.macro j8
n 19,20,26,32
E 21,22,26,-16
k 23,19,0,56
c 19,20,19,56
Bw 19
c 20,21,20,32
Bw 20
c 28,22,21,48
Bw 28
k 21,21,8,40
O 22,22,24
E 16,17,27,0
T 16,16,19,6
R 8,16
a0 0,23,8,1,9,2
AJ x20,x17
E 16,17,27,16
AJ x21,x16
AJ x28,x17
AJ x22,x29
.endm
.macro j9
E 16,17,27,40
T 16,16,19,4
E 8,9,16,0
C 0,23,8
C 1,23,9
Aw 17,20
E 16,17,27,56
Aw 16,21
Aw 17,28
T 16,30,22,4
E 8,9,16,0
C 0,0,8
C 1,1,9
A2 0,1,25,16
.endm
.macro k5
j8
A2 0,1,25,64
M 2,3,25,-48
M 4,5,25,-32
M 6,7,25,-16
j9
.endm
K _w32_pack_priv40_u256_g10_ls64_asm
D 2,.Lz1
Ak
Be
A 24,2
A 27,3
Q 29,27,32
Q 30,27,72
X 24,24,4
W .L0_t
.p2align 4
.L0_w:
j8
st64b x0,[x25]
I 25,25,64
j9
k5
k5
k5
X 24,24,4
b.hs .L0_w
.L0_t:
Ax 24,24,4
f .L0_e
.Lz0:
k5
o 24,1,.Lz0
.L0_e:
AN
.Lz1:
ret
.macro W5220_H3LD_LS64
R 8,1
I 1,1,64
.endm
.macro y9
E 10,11,1,16
E 12,13,1,32
E 14,15,1,48
n 8,9,1,64
.endm
.macro A1 ldm
\ldm
S 16,8,19,9
l 4,8,16
S 5,8,19,16
C 5,5,19
q 6,8,20,11
q 7,8,21,12
q 16,8,22,13
S 17,8,23,14
S 11,8,24,15
M 5,0,2,16
M 6,7,2,32
M 16,17,2,48
z 11,2,64
A2 10,4,2,88
.endm
.macro a1 nm,ldm
K \nm
D 3,.L_\nm\()_z
Bu 48
H 23,24,32
I 2,2,8
AD 19,20,0,21,22
E 23,24,0,32
C 0,19,19
X 3,3,8
W .L_\nm\()_t
.p2align 4
.L_\nm\()_m:
A1 \ldm
A1 \ldm
A1 \ldm
A1 \ldm
A1 \ldm
A1 \ldm
A1 \ldm
A1 \ldm
X 3,3,8
b.hs .L_\nm\()_m
.L_\nm\()_t:
Ax 3,3,8
f .L_\nm\()_e
.L_\nm\()_1:
A1 \ldm
X 3,3,1
L .L_\nm\()_1
.L_\nm\()_e:
G 23,24,32
G 21,22,16
A4 19,20,48
.L_\nm\()_z:
ret
.endm
a1 w5220_h3_chord_setup_ls64_asm,W5220_H3LD_LS64
a1 w5220_h3_chord_setup_nols64_asm,y9
