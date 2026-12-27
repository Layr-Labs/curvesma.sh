.arch armv8.7-a+ls64
.macro BJ
V 14,12,25
_M2 15,16,12,26
_M2 17,29,12,27
.endm
.macro gN
s 13,5,14
s 0,6,15
s 1,7,16
s 2,8,17
d 13,13,0
d 1,1,2
d 13,13,1
D 13,.Lh
Z 23,23,1
.endm
.macro gO
s 11,5,12
s 15,6,13
s 16,7,14
d 11,11,15
d 11,11,16
D 11,.Lf
Z 23,23,1
.endm
.macro gI
_M2 1,2,5,6
_M2 12,3,5,7
F 2,2,12
j 3,3
.endm
.macro gJ
F 1,1,12
B 2,2,13
B 3,3,14
.endm
.macro gK
_M2 0,12,5,5
_M2 13,14,6,6
.endm
.macro gL
F 1,1,1
B 2,2,2
B 3,3,3
.endm
.macro gM
_M2 12,13,6,7
F 3,3,12
.endm
.macro Q a,b
R \a,\a,\b
.endm
.macro BA a,b,c,d
C2 \a,\b,\b,26
BL \a,\c
gR \a,\d,\d,13
.endm
.macro BC a,b,c
AN 9,\a
gP
lsl \b,x15,x14
Q 9,\c
.endm
.macro BE a,b,c
e \a,5,25
N \b,6,26
N \c,7,27
.endm
.macro Bt a,b,c
udiv x27,x22,\a
u 28,27,\b,22
D 28,\c
.endm
.macro BF a,b,c,d,e
b.cc \a
R 17,21,\b
As \c,\a,\d,\e
.endm
.macro Bu a
n \a,\a,0x1fffffffffff
.endm
.macro Bw a
AJ 19,20,\a
H 21,22,16
.endm
.macro AF a,b,c,d,e
E \a,\b,\c,0
E \d,\e,\c,16
.endm
.macro AG a
I 0,\a
ret
.endm
.macro BH a,b
gQ \a
lsr x23,\b,x15
.endm
.macro BI a
BK
L \a
A0 19,20
.endm
.macro Bz a
n \a,\a,0xffffffffff
.endm
.macro AM a,b,c,d
E \a,\b,\c,0
O \d,\c,16
.endm
.macro gB
A 9,0
mov w10,w2
A 12,1
.endm
.macro gC
I 5,0
I 6,0
I 7,0
I 8,0
.endm
.macro Bs
P 2,26,8
go
.endm
.macro gD
A0 2,3
H 4,5,0
H 6,7,16
.endm
.macro Qh
A2 x10,x10,x11,x14,x15,x0,x1,x2
.endm
.text
.macro q a,b,c
Z \a,\a,\b
L \c
.endm
.macro k a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro y a
Z 11,11,\a
.endm
.macro n a,c,e
and x\a,x\c,#\e
.endm
.macro AB a,c,e
ldr x\a,[x\c],#\e
.endm
.macro L a
b.ne \a
.endm
.macro f a
b.eq \a
.endm
.macro X a
b.lo \a
.endm
.macro i a,c
cbnz x\a,\c
.endm
.macro Aa a,c,e,f
adds x\a,x\c,x\e,lsl #\f
.endm
.macro S a,c
ld64b x\a,[x\c]
.endm
.macro x a,c,e
ldrsh x\a,[x\c,#\e]
.endm
.macro D a,c
cbz x\a,\c
.endm
.macro AJ a,c,e
stp x\a,x\c,[sp,#-\e]!
.endm
.macro A6 a,c,e
ldp x\a,x\c,[sp],#\e
.endm
.macro Ay a,c,e
adds x\a,x\c,#\e
.endm
.macro C a,c,e
add x\a,x\c,x\e
.endm
.macro F a,c,e
adds x\a,x\c,x\e
.endm
.macro B a,c,e
adcs x\a,x\c,x\e
.endm
.macro l a,c,e
sub x\a,x\c,x\e
.endm
.macro e a,c,e
subs x\a,x\c,x\e
.endm
.macro N a,c,e
sbcs x\a,x\c,x\e
.endm
.macro V a,c,e
umulh x\a,x\c,x\e
.endm
.macro T a,c,e,f
madd x\a,x\c,x\e,x\f
.endm
.macro u a,c,e,f
msub x\a,x\c,x\e,x\f
.endm
.macro A a,c
mov x\a,x\c
.endm
.macro O a,c,e
ldr x\a,[x\c,#\e]
.endm
.macro A1 a,c,e
str x\a,[x\c,#\e]
.endm
.macro E a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro J a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro AD a,c
ldr x\a,[sp,#\c]
.endm
.macro C7 a,c
str x\a,[sp,#\c]
.endm
.macro G a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro H a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro A7 a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro R a,c,e
add x\a,x\c,#\e
.endm
.macro Z a,c,e
subs x\a,x\c,#\e
.endm
.macro U a,c,e,f
add x\a,x\c,x\e,lsl #\f
.endm
.macro M a,c,e
lsr x\a,x\c,#\e
.endm
.macro c a,c,e,f
extr x\a,x\c,x\e,#\f
.endm
.macro BZ a,c
cmp x\a,x\c
.endm
.macro Ab a,c
adcs x\a,x\c,xzr
.endm
.macro j a,c
adc x\a,x\c,xzr
.endm
.macro o a,c,e,f
ldp x\a,x\c,[x\e],#\f
.endm
.macro Bp
staddb w10,[x0]
.endm
.macro Av
o 0,1,9,16
o 2,3,9,16
o 4,5,9,16
o 6,7,9,16
Bp
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
.endm
.macro A5 a,c,e,f
stp x\a,x\c,[x\e],#\f
.endm
.macro P a,c,e
str x\a,[x\c],#\e
.endm
.macro W a,c,e,f
csel x\a,x\c,x\e,\f
.endm
.macro h a,c
cmp x\a,#\c
.endm
.macro d a,c,e
orr x\a,x\c,x\e
.endm
.macro AN a,c
clz x\a,x\c
.endm
.macro Ak a,c
sbcs x\a,x\c,xzr
.endm
.macro Bn
H 19,20,16
H 21,22,32
.endm
.macro gr
Bn
H 23,24,48
H 25,26,64
.endm
.macro BV
gr
H 27,28,80
.endm
.macro Am
AJ 29,30,96
BV
.endm
.macro gA
G 27,28,80
G 25,26,64
G 23,24,48
G 21,22,32
.endm
.macro BQ
gA
G 19,20,16
.endm
.macro AO
BQ
A6 29,30,96
.endm
.macro I a,c
mov x\a,#\c
.endm
.macro m a,c,e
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
.macro A0 a,c
A5 \a,\c,26,16
.endm
.macro A8 a
adc x\a,xzr,xzr
.endm
.macro H3B a,c,e,f
m \a,\c,\e
V \f,\c,\e
.endm
.macro A9 a,c,e,f
AN \a,\c
I \e,\f
l \a,\e,\a
.endm
.macro gp
H 23,24,32
H 25,26,48
H 27,28,64
H 29,30,80
.endm
.macro AA a,c,e,f
B \a,\a,\c
B \e,\e,\f
.endm
.macro BK
Z 30,30,1
.endm
.macro Ac a,c,e,f,g
Ab \a,\a
Ab \c,\c
j \e,\e
A0 \f,\g
.endm
.macro Y a,c
H3B 10,\a,\c,11
.endm
.macro CF
C 0,16,14
cmp x16,#0
W 16,0,16,lt
P 16,13,8
Z 12,12,1
.endm
.macro CJ
AD 16,104
J 20,21,16,0
J 22,23,16,16
J 24,25,16,32
.endm
.macro BO a
add sp,sp,\a
.endm
.macro AL a,c
asr \a,\c,#32
.endm
.macro BU a
sub sp,sp,\a
.endm
.macro At
j 13,11
F 6,6,12
j 12,13
.endm
.macro AZ
u 3,0,1,2
m 1,1,3
.endm
.macro gP
I 14,63
l 14,14,9
.endm
.macro BP
j 13,11
F 7,7,12
j 12,13
.endm
.macro Au
F 5,5,10
j 12,11
.endm
.macro C3
E 5,6,19,0
.endm
.macro CI
F 5,6,10
j 13,11
F 5,5,12
j 12,13
.endm
.macro CV
F 10,10,10
B 11,11,11
B 12,12,12
.endm
.macro CH
O 0,19,0
bl _w23_mont_inv64_asm
A 22,0
C3
.endm
.macro AH a,c
mul x27,x\a,x\c
V 28,\a,\c
F 22,22,27
adc x23,x23,x28
.endm
.macro CA
B 4,4,12
B 5,5,13
B 6,6,14
.endm
.macro BP1
F 0,0,8
B 1,1,9
B 2,2,10
B 3,3,11
.endm
.macro E8
S 0,9
.endm
.macro E9
AF 0,1,9,2,3
E 4,5,9,32
E 6,7,9,48
.endm
.macro Ag a,c,e,f,g,i
M 3,16,\f
c 3,3,11,\e
c 3,3,10,\c
c 3,3,28,\a
A7 9,23,3
\i
br x0
.endm
.macro AR a,c,e,f,g,i,j
G 2,4,\a
C 24,24,2
C 25,25,4
Ag \c,\e,\f,\g,\i,\j
.endm
.macro p a,c
E 4,5,0,\a
H 4,5,\c
.endm
.macro a a,c,e,f,g,i
K \a
cbz x2,.L_\a\()_r
BU #320
H 29,30,0
BV
H 1,2,96
E 4,5,0,216
H 4,5,112
O 4,0,232
ldr w5,[x0,#0]
lsl x5,x5,#32
H 4,5,128
ldp w4,w5,[x0,#8]
lsl x4,x4,#32
lsl x5,x5,#32
H 4,5,144
E 4,5,0,256
H 4,5,160
E 4,5,0,240
H 4,5,176
E 26,27,0,64
E 13,17,0,80
E 19,21,0,96
p 112,224
p 128,240
p 144,256
p 160,272
p 176,288
O 23,0,192
p 200,304
E 22,30,0,16
n 20,22,0xffffffff00000000
n 12,30,0xffffffff00000000
adr x29,.L_\a\()_m
b .L_\a\()_p
.L_\a\()_u:
G 1,2,96
Z 2,2,1
b.eq .L_\a\()_t
R 1,1,88
H 1,2,96
.L_\a\()_p:
O 3,1,8
tbnz x3,#63,.L_\a\()_u
E 16,14,1,16
E 15,8,1,32
h 15,0
b.le .L_\a\()_u
e 16,3,16
b.lt .L_\a\()_u
E 10,11,1,48
E 24,25,1,64
G 4,5,112
G 6,9,128
AL x0,x8
u 10,4,0,10
AL x1,x10
u 11,5,0,11
u 11,6,1,11
AL x2,x11
G 4,5,160
G 6,7,176
T 24,0,4,24
T 25,0,5,25
T 24,1,6,24
T 25,1,7,25
G 4,5,304
T 24,2,4,24
T 25,2,5,25
G 4,5,144
c 28,8,9,32
c 10,10,4,32
c 11,11,5,32
Ag \c,\e,\f,\g,0,\i
.p2align 4
.L_\a\()_m:
e 16,16,14
b.lt .L_\a\()_u
C 14,14,15
Aa 28,28,28,32
b.cs .L_\a\()_1
Aa 10,10,10,32
b.cs .L_\a\()_01
Aa 11,11,11,32
b.cs .L_\a\()_001
C 24,24,26
C 25,25,27
Ag \c,\e,\f,\g,0,\i
.L_\a\()_001:
C 24,24,13
C 25,25,17
Ag \c,\e,\f,\g,16,\i
.L_\a\()_01:
Aa 11,11,30,32
b.cs .L_\a\()_011
C 24,24,19
C 25,25,21
Ag \c,\e,\f,\g,32,\i
.L_\a\()_011:
AR 224,\c,\e,\f,\g,48,\i
.L_\a\()_1:
Aa 10,10,22,32
b.cs .L_\a\()_11
F 11,11,20
b.cs .L_\a\()_101
AR 240,\c,\e,\f,\g,64,\i
.L_\a\()_101:
AR 256,\c,\e,\f,\g,80,\i
.L_\a\()_11:
F 11,11,12
b.cs .L_\a\()_111
AR 272,\c,\e,\f,\g,96,\i
.L_\a\()_111:
AR 288,\c,\e,\f,\g,112,\i
.L_\a\()_t:
BQ
G 29,30,0
BO #320
.L_\a\()_r:
ret
.endm
.macro Bm a,c
a w5_dl3_666_11_\a,58,58,58,26,\c
a w5_dl3_655_11_\a,58,59,59,26,\c
a w5_dl3_555_11_\a,59,59,59,26,\c
a w5_dl3_554_11_\a,59,59,60,26,\c
a w5_dl3_544_11_\a,59,60,60,26,\c
a w5_dl3_444_11_\a,60,60,60,26,\c
a w5_dl3_444_10_\a,60,60,60,27,\c
a w5_dl3_443_10_\a,60,60,61,27,\c
a w5_dl3_443_8_\a,60,60,61,29,\c
a w5_dl3_433_10_\a,60,61,61,27,\c
a w5_dl3_433_8_\a,60,61,61,29,\c
a w5_dl3_333_10_\a,61,61,61,27,\c
a w5_dl3_333_9_\a,61,61,61,28,\c
a w5_dl3_333_8_\a,61,61,61,29,\c
a w5_dl3_332_8_\a,61,61,62,29,\c
a w5_dl3_332_7_\a,61,61,62,30,\c
a w5_dl3_322_8_\a,61,62,62,29,\c
a w5_dl3_322_7_\a,61,62,62,30,\c
a w5_dl3_222_7_\a,62,62,62,30,\c
.p2align 4
.globl v4300_k3_s4_\a
.globl v5050_dl3_s4_\a
v4300_k3_s4_\a:
v5050_dl3_s4_\a:
a w5_dl3_8k_\a,61,61,62,32,\c
.endm
.macro C8 a,c,e,f,g,i
H 19,20,\a
H 21,22,\c
H 23,24,\e
H 25,26,\f
H 27,28,\g
H 29,30,\i
.endm
.macro C9 a,c,e,f,g,i
G 19,20,\a
G 21,22,\c
G 23,24,\e
G 25,26,\f
G 27,28,\g
G 29,30,\i
.endm
.macro Cf
A 26,0
A 30,1
A 27,2
A 28,3
A 29,4
.endm
.macro AQ
BU #160
C8 64,80,96,112,128,144
Cf
.endm
.macro AV a
C9 64,80,96,112,128,144
BO #160
\a:
ret
.endm
.macro B1
BU #128
C8 32,48,64,80,96,112
Cf
A 20,5
g 19
.endm
.macro AY
S 8,17
BP1
.endm
.macro Dh
AY
adc x4,x4,x12
.endm
.macro Di
AY
B 4,4,12
adc x5,x5,x13
.endm
.macro Ce
AY
B 4,4,12
B 5,5,13
adc x6,x6,x14
.endm
.macro Ae
AY
CA
adc x7,x7,x15
.endm
.macro CL
AY
CA
B 7,7,15
.endm
.macro Af
CL
O 8,17,64
adc x22,x22,x8
.endm
.macro Ad
CL
E 8,9,17,64
B 22,22,8
adc x23,x23,x9
.endm
.macro CDU
e 0,0,8
N 1,1,9
N 2,2,10
N 3,3,11
.endm
.macro AS a
R 25,25,32
M 25,25,56
R 17,28,128
U 17,17,25,\a
S 8,17
CDU
.endm
.macro BP2
AS 6
sbc x4,x4,x12
.endm
.macro BPP
AS 6
N 4,4,12
sbc x5,x5,x13
.endm
.macro BQQ
AS 6
N 4,4,12
N 5,5,13
sbc x6,x6,x14
.endm
.macro CB
N 4,4,12
N 5,5,13
N 6,6,14
.endm
.macro gE
AS 6
CB
sbc x7,x7,x15
.endm
.macro CK
AS 7
CB
N 7,7,15
.endm
.macro v a,c
lsl \a,\a,x22
lsr x16,\c,x15
orr \a,\a,x16
.endm
.macro gQ a
M 21,19,6
U 21,26,21,3
n 22,19,63
g 23
D 22,\a
I 15,64
l 15,15,22
.endm
.macro Ar
E 8,9,21,0
E 10,11,21,16
E 12,13,21,32
.endm
.macro Aq
F 8,8,0
B 9,9,1
B 10,10,2
B 11,11,3
B 12,12,4
.endm
.macro Az
J 8,9,21,0
J 10,11,21,16
J 12,13,21,32
.endm
.macro As a,c,e,f
\a:
ldr x16,[x17]
Ay 16,16,1
P 16,17,8
b.cs \a
\c:
C 19,19,20
Z 30,30,1
L \e
C9 32,48,64,80,96,112
BO #128
\f:
ret
.endm
.macro B6
g 19
g 20
g 21
.endm
.macro Ap
F 0,0,19
B 1,1,20
B 2,2,21
.endm
.macro go
A 19,3
A 20,4
A 21,5
.endm
.macro Ao
v x4,x3
v x3,x2
v x2,x1
v x1,x0
lsl x0,x0,x22
.endm
.macro DU a
.p2align 4
.globl \a
.globl _\a
\a:
_\a:
.endm
.macro A2 a,c,e,f,g,i,j,k
mul \i,\c,\e
smulh \j,\c,\e
mul \k,\i,\g
smulh \k,\k,\f
sub \a,\j,\k
.endm
.macro AU a,c,e,f,g,i,j
smulh \i,\c,\f
mul \j,\c,\e
msub \a,\i,\g,\j
.endm
.macro CT
T 8,20,0,19
T 8,21,1,8
T 8,22,2,8
T 8,23,3,8
T 8,24,4,8
T 9,26,0,25
T 9,27,1,9
T 9,28,2,9
T 9,29,3,9
T 9,30,4,9
.endm
.macro Aw
R 17,17,64
.endm
.macro BR
S 0,17
Aw
.endm
.macro CO
BR
CT
AU x10,x8,x5,x6,x14,x0,x1
l 8,9,10
C 9,9,10
A2 x8,x8,x9,x14,x15,x0,x1,x2
.endm
.macro CU
BR
CT
A2 x8,x8,x8,x14,x15,x0,x1,x2
A2 x9,x9,x9,x14,x15,x0,x1,x2
BR
AU x10,x9,x0,x1,x14,x10,x11
l 10,8,10
AU x11,x9,x2,x3,x14,x0,x1
l 11,8,11
Qh
AU x11,x9,x4,x5,x14,x0,x1
l 11,8,11
AU x0,x9,x6,x7,x14,x1,x2
l 0,8,0
A2 x11,x11,x0,x14,x15,x1,x2,x3
Qh
.endm
.macro CP
AJ 19,20,192
H 21,22,16
gp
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
.macro gq
G 29,30,80
G 27,28,64
.endm
.macro Dy
G 25,26,48
G 23,24,32
G 21,22,16
.endm
.macro Qd
gq
Dy
A6 19,20,192
ret
.endm
.macro CM
F 20,20,0
B 21,21,1
B 22,22,2
B 23,23,3
B 24,24,4
B 25,25,5
.endm
.macro EF
CM
B 26,26,6
adc x27,x27,x7
.endm
.macro EE
CM
adc x26,x26,x6
.endm
.macro CE a,c,e,f,g,i,j
subs \a,x20,x0
sbcs \c,x21,x1
sbcs \e,x22,x2
sbcs \f,x23,x3
sbcs \g,x24,x4
sbcs \i,x25,x5
sbcs \j,x26,x6
.endm
.macro CR
W 20,8,20,hs
W 21,9,21,hs
W 22,10,22,hs
W 23,11,23,hs
W 24,12,24,hs
W 25,13,25,hs
W 26,14,26,hs
.endm
.macro Cl
o 10,11,16,16
U 8,10,8,6
.endm
.macro Bv a,c,e,f,g
AD 17,96
add x13,sp,#112
R 16,17,16
AB 12,13,8
n 8,12,\c
M 9,12,\a
Cl
S 20,8
U 9,11,9,6
S 0,9
\e
I 15,\g
\f:
AB 12,13,8
n 8,12,\c
M 9,12,\a
Cl
S 0,8
\e
U 9,11,9,6
S 0,9
\e
Z 15,15,1
L \f
ldp x16,x19,[x17]
.endm
.macro Cd
AQ
stp xzr,xzr,[sp,#0]
stp xzr,xzr,[sp,#16]
.endm
.macro CX
U 8,19,8,6
S 0,8
CE x20,x21,x22,x23,x24,x25,x26
.endm
.macro Cb
R 19,19,64
S 0,19
CE x8,x9,x10,x11,x12,x13,x14
.endm
K _w23_cof_gap_filter_asm
i 3,.Lv
i 2,.Lt
i 1,.Lr
AG 0
.Lr:
h 1,4
X .Li
b.hi .Ls
D 0,.Li
.Ls:
I 4,1
lsl x4,x4,#59
BZ 1,4
X .L2
b.hi .Le
D 0,.L2
.Le:
AG 2
.Lt:
h 2,16
X .Le
b.hi .Lu
d 4,1,0
D 4,.Le
.Lu:
I 4,1
lsl x4,x4,#56
BZ 2,4
X .L2
AG 3
.Lv:
h 3,1024
X .Lw
b.hi .L2
d 4,2,1
d 4,4,0
i 4,.L2
.Lw:
AG 3
.Li:
AG 0
.L2:
AG 1
K _w23_mont_inv64_asm
A 1,0
I 2,2
AZ
AZ
AZ
AZ
AZ
neg x0,x1
ret
K _w23_mont_mul3_asm
Am
AM 19,20,2,21
AM 22,23,3,24
gC
I 25,0
.Lx:
A7 9,1,25
Y 9,19
Au
Y 9,20
F 6,6,10
At
Y 9,21
F 7,7,10
BP
F 8,8,12
A8 26
m 9,5,4
Y 9,22
Au
Y 9,23
CI
Y 9,24
F 6,7,10
At
F 7,8,12
j 8,26
Q 25,1
h 25,3
X .Lx
e 10,5,22
N 11,6,23
N 12,7,24
Ak 13,8
X .Ly
A 5,10
A 6,11
A 7,12
.Ly:
J 5,6,0,0
A1 7,0,16
AO
ret
K _w23_mont_mul4_asm
AJ 29,30,112
BV
H 0,1,96
AF 19,20,2,21,22
AF 23,24,3,25,26
gC
I 9,0
I 27,0
.Lz:
AD 0,104
A7 14,0,27
Y 14,19
Au
Y 14,20
F 6,6,10
At
Y 14,21
F 7,7,10
BP
Y 14,22
F 8,8,10
j 13,11
F 8,8,12
j 12,13
F 9,9,12
A8 28
m 14,5,4
Y 14,23
Au
Y 14,24
CI
Y 14,25
F 6,7,10
At
Y 14,26
F 7,8,10
BP
F 8,9,12
j 9,28
Q 27,1
h 27,4
X .Lz
e 10,5,23
N 11,6,24
N 12,7,25
N 13,8,26
Ak 14,9
X .LA
A 5,10
A 6,11
A 7,12
A 8,13
.LA:
AD 0,96
J 5,6,0,0
J 7,8,0,16
BQ
A6 29,30,112
ret
.macro _M2 a,b,c,d
m \a,\c,\d
V \b,\c,\d
.endm
.macro _R3 a,b,c,d,e
m 12,\a,22
BJ
h \a,1
B \b,\b,15
B \c,\c,17
j 29,29
F \b,\b,14
B \c,\c,16
B \d,\d,29
A8 \e
.endm
.macro _R3L a,b,c,d
m 12,\a,22
BJ
h \a,1
B \b,\b,15
B \c,\c,17
j 29,29
F \b,\b,14
B \c,\c,16
adc x\d,x\d,x29
.endm
.macro _R4 a,b,c,d,e,f
m 12,\a,22
BJ
_M2 5,6,12,28
h \a,1
B \b,\b,15
B \c,\c,17
B \d,\d,5
j 6,6
F \b,\b,14
B \c,\c,16
B \d,\d,29
B \e,\e,6
A8 \f
.endm
.macro _R4L a,b,c,d,e
m 12,\a,22
BJ
_M2 5,6,12,28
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
.macro gF
gI
gM
j 4,13
gL
adc x4,x4,x4
gK
m 15,7,7
gJ
adc x4,x4,x15
_R3 0,1,2,3,10
_R3 1,2,3,4,11
F 4,4,10
j 7,11
_R3L 2,3,4,7
A 5,3
A 6,4
.endm
.macro gH
gI
_M2 12,4,5,8
F 3,3,12
j 4,4
gM
B 4,4,13
A8 9
_M2 12,13,6,8
F 4,4,12
B 9,9,13
A8 10
_M2 12,13,7,8
F 9,9,12
adc x10,x10,x13
gL
B 4,4,4
B 9,9,9
adc x10,x10,x10
gK
_M2 15,16,7,7
m 17,8,8
gJ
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
.macro Qa
Am
A 19,0
A 21,1
R 20,21,64
C3
.endm
Qa
O 7,19,16
I 10,0
I 11,0
I 12,0
I 13,1
i 7,.L8
i 6,.L7
AN 8,5
.macro Br
I 9,63
l 9,9,8
.endm
Br
lsl x10,x13,x9
Q 8,129
b .L1
.L7:
AN 8,6
Br
lsl x11,x13,x9
Q 8,65
b .L1
.L8:
AN 8,7
Br
lsl x12,x13,x9
Q 8,1
.L1:
CV
A8 13
e 14,10,5
N 15,11,6
N 16,12,7
Ak 17,13
X .L9
A 10,14
A 11,15
A 12,16
.L9:
q 8,1,.L1
J 10,11,20,0
A1 12,20,16
CH
O 7,19,16
A 25,5
A 26,6
A 27,7
sub x5,x5,#1
I 23,0
.LB:
tbnz x5,#0,.LC
c 5,6,5,1
c 6,7,6,1
M 7,7,1
Q 23,1
b .LB
.LC:
J 5,6,21,32
A1 7,21,48
i 7,.LE
i 6,.LD
A9 24,5,8,63
b .Lj
.LD:
A9 24,6,8,127
b .Lj
.LE:
A9 24,7,8,191
.Lj:
AM 5,6,20,7
.macro Cm
n 10,24,63
lsr x9,x9,x10
.endm
.LF:
gF
M 8,24,6
R 9,21,32
A7 9,9,8
Cm
tbz x9,#0,.LI
F 5,5,5
B 6,6,6
adc x7,x7,x7
.LI:
Z 24,24,1
b.ge .LF
.L3:
BE 12,13,14
X .L4
A 5,12
A 6,13
A 7,14
b .L3
.L4:
AM 8,9,20,10
e 12,25,8
N 13,26,9
sbc x14,x27,x10
s 11,5,8
s 15,6,9
s 16,7,10
d 11,11,15
d 11,11,16
D 11,.Lf
gO
b.le .LK
J 12,13,21,0
A1 14,21,16
.LJ:
gF
BE 8,9,10
W 5,8,5,hs
W 6,9,6,hs
W 7,10,7,hs
AM 12,13,21,14
gO
b.gt .LJ
.LK:
I 0,0
b .LL
.Lf:
I 0,1
.LL:
AO
ret
K _w23_mr4_base2_asm
Qa
E 7,8,19,16
I 10,0
I 11,0
I 12,0
I 13,0
I 15,1
i 8,.Lc
i 7,.Lb
i 6,.La
BC 5,x10,193
b .L0
.La:
BC 6,x11,129
b .L0
.Lb:
BC 7,x12,65
b .L0
.Lc:
BC 8,x13,1
.L0:
CV
B 13,13,13
A8 14
e 15,10,5
N 16,11,6
N 17,12,7
N 23,13,8
Ak 24,14
X .Ld
A 10,15
A 11,16
A 12,17
A 13,23
.Ld:
q 9,1,.L0
J 10,11,20,0
J 12,13,20,16
CH
E 7,8,19,16
A 25,5
A 26,6
A 27,7
A 28,8
sub x5,x5,#1
I 23,0
.LM:
tbnz x5,#0,.LN
c 5,6,5,1
c 6,7,6,1
c 7,8,7,1
M 8,8,1
Q 23,1
b .LM
.LN:
J 5,6,21,32
J 7,8,21,48
i 8,.LQ
i 7,.LP
i 6,.LO
A9 24,5,9,63
b .Lg
.LO:
A9 24,6,9,127
b .Lg
.LP:
A9 24,7,9,191
b .Lg
.LQ:
A9 24,8,9,255
.Lg:
AF 5,6,20,7,8
.LR:
gH
M 10,24,6
R 9,21,32
A7 9,9,10
Cm
tbz x9,#0,.LT
F 5,5,5
B 6,6,6
B 7,7,7
adc x8,x8,x8
.LT:
Z 24,24,1
b.ge .LR
.L5:
BE 14,15,16
N 17,8,28
X .L6
A 5,14
A 6,15
A 7,16
A 8,17
b .L5
.L6:
AF 9,10,20,11,12
e 14,25,9
N 15,26,10
N 16,27,11
sbc x17,x28,x12
s 13,5,9
s 0,6,10
s 1,7,11
s 2,8,12
d 13,13,0
d 1,1,2
d 13,13,1
D 13,.Lh
gN
b.le .LV
J 14,15,21,0
J 16,17,21,16
.LU:
gH
BE 9,10,11
N 12,8,28
W 5,9,5,hs
W 6,10,6,hs
W 7,11,7,hs
W 8,12,8,hs
AF 14,15,21,16,17
gN
b.gt .LU
.LV:
I 0,0
b .LW
.Lh:
I 0,1
.LW:
AO
ret
K w23_d5_strip68_u472_asm
D 0,.Lo
D 1,.Lo
D 2,.Lo
D 3,.Lo
Am
A 19,0
A 20,1
A 21,2
A 24,3
A 25,4
I 26,0
S 0,19
.p2align 4
.Lk8:
S 8,20
Q 20,64
m 22,1,9
V 23,1,9
F 22,22,0
j 23,23
AH 2,10
AH 3,11
AH 4,12
AH 5,13
AH 6,14
AH 7,15
A 29,8
S 8,21
Q 21,64
udiv x27,x23,x29
u 23,27,29,23
c 27,23,22,57
V 27,27,8
lsl x27,x27,#1
u 22,27,29,22
Bt x9,9,.Lk5
.Lk3:
Bt x11,11,.Lk6
.Lk4:
D 13,.LX
Bt x13,13,.Lk7
.LX:
q 24,1,.Lk8
A 0,26
AO
ret
.Lk5:
str x9,[x25,x26,lsl #3]
Q 26,1
b .Lk3
.Lk6:
str x11,[x25,x26,lsl #3]
Q 26,1
b .Lk4
.Lk7:
str x13,[x25,x26,lsl #3]
Q 26,1
b .LX
.Lo:
AG 0
Bm ls64,E8
Bm nols64,E9
DU w27_norm_g_split_ls64_asm
CP
I 12,9
.L09:
ldp x14,x15,[x17]
O 11,17,16
Aw
CO
A 16,8
.rept 5
CO
A2 x16,x16,x8,x14,x15,x0,x1,x2
.endr
A2 x16,x16,x11,x14,x15,x0,x1,x2
CF
L .L09
Bv 27,0x7ffffff,EF,.L21,8
V 8,27,16
CX
N 27,27,7
Cb
N 15,27,7
CR
W 27,15,27,hs
CJ
J 26,27,16,48
Qd
DU w27_norm_f_ls64_asm
CP
I 12,7
.L0a:
ldp x14,x15,[x17]
O 7,17,16
C7 7,184
Aw
CU
A 16,10
.rept 5
CU
A2 x16,x16,x10,x14,x15,x0,x1,x2
.endr
AD 7,184
A2 x16,x16,x7,x14,x15,x0,x1,x2
CF
L .L0a
Bv 28,0xfffffff,EE,.L22,6
V 8,26,16
CX
Cb
CR
CJ
A1 26,16,48
Qd
.macro CC s
.globl \s
.globl _\s
\s:
_\s:
.endm
.macro Cg s
.endm
.macro Eg
st64b x0,[x17]
Aw
.endm
.macro Eh
J 6,7,17,48
J 4,5,17,32
J 2,3,17,16
A5 0,1,17,64
.endm
.macro BS
R 2,2,1
l 7,7,12
l 4,4,12
C 5,5,21
C 6,6,22
e 3,3,20
C 20,20,8
.endm
.macro Ch
E 7,4,25,56
O 12,25,80
E 5,6,25,88
E 21,22,25,104
.endm
.macro Cn
l 14,7,13
AL x0,x14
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
AJ 29,30,80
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
Ch
V 0,19,9
cmp x0,#1024,lsl #12
b.hs .L_\s\()_c
add x0,x19,#2048,lsl #12
tst x0,#-0x4000000000
b.ne .L_\s\()_c
.p2align 4
.L_\s\()_m:
V 13,3,9
A7 13,27,13
Cn
b.gt .L_\s\()_mn
AL x1,x15
\m
.L_\s\()_mn:
BS
b.ge .L_\s\()_m
.L_\s\()_s:
R 25,25,120
Z 26,26,1
b.ne .L_\s\()_o
l 0,17,28
M 0,0,6
G 27,28,64
G 25,26,48
G 21,22,32
G 19,20,16
A6 29,30,80
ret
.L_\s\()_c:
BZ 3,19
W 16,19,3,gt
V 13,16,9
cmp x13,#1024,lsl #12
b.lo .L_\s\()_ci
M 13,13,6
A7 13,27,13
lsl x13,x13,#3
b .L_\s\()_ck
.L_\s\()_ci:
A7 13,27,13
.L_\s\()_ck:
Cn
b.gt .L_\s\()_cn
AL x1,x15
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
Ch
.L_\s\()_rl:
BS
b.ge .L_\s\()_c
h 20,0
b.lt .L_\s\()_rl
b .L_\s\()_s
.L_\s\()_z:
I 0,0
ret
Cg \s
.endm
CG w28_upper_lut22_batch_ls64,Eg
CG w28_upper_lut22_batch_nols64,Eh
CC w28_e8_owner_drain_nols64
D 1,.LZ
gB
M 11,12,11
D 11,.L28d8
.L28d64:
.rept 256
Av
.endr
y 1
L .L28d64
.L28d8:
k 11,12,3,8
D 11,.Ll
.Ln:
Av
y 1
L .Ln
.Ll:
n 11,12,7
D 11,.LZ
.Lp:
AB 0,9,8
Bp
y 1
L .Lp
.LZ:
ret
Cg w28_e8_owner_drain_nols64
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
.macro z a
E 8,9,28,0
\a x8
\a x9
A5 8,9,28,16
.endm
.macro gx
AJ 29,30,96
Bn
H 23,24,48
H 25,26,64
H 27,28,80
A 29,0
A 30,1
A 27,3
A 19,2
R 20,2,1
R 21,2,2
R 22,2,3
R 23,2,4
R 24,2,5
R 25,2,6
R 26,2,7
.endm
.macro gy
gA
G 19,20,16
A6 29,30,96
ret
.endm
.macro gz
Q 19,8
Q 20,8
Q 21,8
Q 22,8
Q 23,8
Q 24,8
Q 25,8
Q 26,8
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
gx
M 16,30,1
D 16,.L\p\()6
M 17,27,3
D 17,.L\p\()5
.p2align 4
.L\p\()1:
A 28,29
M 16,30,4
D 16,.L\p\()3
.p2align 4
.L\p\()2:
z \e
z \e
z \e
z \e
z \e
z \e
z \e
z \e
q 16,1,.L\p\()2
.L\p\()3:
k 16,30,1,3
D 16,.L\p\()4
.L\p\()a:
z \e
q 16,1,.L\p\()a
.L\p\()4:
gz
q 17,1,.L\p\()1
.L\p\()5:
n 17,27,7
D 17,.L\p\()6
.L\p\()b:
A 28,29
bic x16,x30,#1
.L\p\()c:
ldr x8,[x28]
\g 19
P 8,28,8
q 16,1,.L\p\()c
R 19,19,1
q 17,1,.L\p\()b
.L\p\()6:
n 16,30,1
D 16,.L\p\()8
bic x15,x30,#1
U 28,29,15,3
D 15,.L\p\()7
l 19,19,27
.L\p\()7:
ldr x8,[x28]
A 17,27
A 15,19
.L\p\()d:
\g 15
R 15,15,1
q 17,1,.L\p\()d
P 8,28,8
.L\p\()8:
gy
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
U 12,0,2,4
A 11,2
y 32
X .L9W
.p2align 4
.L9X:
.macro DA
o 0,1,9,16
A5 0,1,10,16
stp x1,x0,[x12,#-16]!
.endm
.rept 16
DA
.endr
y 32
b.hs .L9X
.L9W:
Ay 11,11,32
f .Lm
y 2
X .L9Y
.L9Z:
DA
y 2
b.hs .L9Z
.L9Y:
Ay 11,11,2
f .Lm
AB 0,9,8
P 0,10,8
str x0,[x12,#-8]!
.Lm:
ret
BB w28_s4_owner_drain_nols64
D 0,.Lq
D 1,.Lq
gB
M 11,12,9
D 11,.L9a
.p2align 4
.L9b:
.rept 64
Av
.endr
y 1
L .L9b
.L9a:
k 11,12,3,6
D 11,.L9c
.L9d:
Av
y 1
L .L9d
.L9c:
n 11,12,7
D 11,.Lq
.L9e:
AB 0,9,8
Bp
y 1
L .L9e
.Lq:
ret
.macro Ai
U 17,17,15,6
.endm
.macro Bg
AB 16,27,8
k 15,16,0,48
.endm
.macro Ah
Bg
O 17,29,0
Ai
S 0,17
O 15,28,0
V 25,16,15
M 24,16,48
.endm
.macro Al
C 25,25,13
.endm
.macro BN
V 13,16,15
Al
.endm
.macro C4 b,c,r1,r2
o 16,\r1,27,16
E 15,14,28,\b
BN
V 13,\r1,14
Al
E 17,\r2,29,\c
.endm
.macro C5 a,f,r1,r2
k 15,16,0,48
Ai
\a
M 15,\r1,48
orr x24,x24,x15,lsl #\f
k 15,\r1,0,48
U 17,\r2,15,6
\a
.endm
.macro BX a,b,c,e,f,r1,r2
C4 \b,\c,\r1,\r2
M 15,16,48
orr x24,x24,x15,lsl #\e
C5 \a,\f,\r1,\r2
.endm
.macro C6 a,b,c,e,r1,r2
C4 \b,\c,\r1,\r2
M 24,16,48
C5 \a,\e,\r1,\r2
.endm
.macro BW a,b,c,d,e,f
BX \a,\b,\c,\e,\f,7,23
.endm
.macro BY a,b,c,d,e
C6 \a,\b,\c,\e,7,23
.endm
.macro CY
Ah
BX Ae,8,8,12,24,21,22
t Ae,24,24,36
r Ae,64
C6 Ae,32,32,12,21,22
BX Ae,48,48,24,36,21,22
r Ae,72
gE
.endm
.macro Bo
V 15,16,15
C 25,25,15
.endm
.macro t a,b,c,d
Bg
O 17,29,\c
Ai
\a
O 15,28,\b
Bo
M 15,16,48
orr x24,x24,x15,lsl #\d
.endm
.macro r a,b
O 17,29,\b
U 17,17,24,6
\a
.endm
.macro Ci
Ah
BW Dh,8,8,16,12,24
r Dh,40
BY Dh,24,24,32,12
r Dh,48
BP2
.endm
.macro Cj
Ah
BW Di,8,8,16,12,24
r Di,48
BY Di,24,24,32,12
t Di,40,40,24
r Di,56
BPP
.endm
.macro Ck
Ah
BW Ce,8,8,16,12,24
t Ce,24,24,36
r Ce,56
BY Ce,32,32,40,12
t Ce,48,48,24
r Ce,64
BQQ
.endm
.macro B7
k 15,16,0,47
U 17,17,15,7
.endm
.macro DH
V 13,20,14
Al
M 19,16,47
M 15,20,47
.endm
.macro Ba
o 16,20,27,16
.endm
.macro Ca a,b
Ba
E 15,14,28,0
V 25,16,15
DH
orr x19,x19,x15,lsl #\b
E 17,21,29,0
B7
S 0,17
.endm
.macro B8
k 15,20,0,47
U 17,21,15,7
.endm
.macro gR a,b,c,d
Ba
E 15,14,28,\b
BN
DH
orr x19,x19,x15,lsl #\d
E 17,21,29,\c
B7
\a
B8
\a
.endm
.macro C2 a,b,c,d
AB 16,27,8
O 15,28,\b
Bo
M 15,16,47
orr x19,x19,x15,lsl #\d
O 17,29,\c
B7
\a
.endm
.macro BL a,b
O 17,29,\b
U 17,17,19,7
\a
.endm
K _w32_crt5_priv48_u128_ls64_asm
D 1,.Ly3
AQ
B6
.Ly2:
Ci
Ap
Ab 3,3
j 4,4
A0 0,1
A 19,2
A 20,3
A 21,4
BI .Ly2
P 21,26,8
AV .Ly3
K _w32_crt6_priv48_u192_ls64_asm
D 1,.Lya
AQ
B6
.Ly9:
Cj
Ap
Ac 3,4,5,0,1
Bs
BI .Ly9
P 21,26,8
AV .Lya
K _w32_crt7_priv48_u192_ls64_asm
D 1,.Lyh
AQ
B6
g 22
.Lyg:
Ck
Ap
B 3,3,22
Ac 4,5,6,0,1
Bs
A 22,6
BI .Lyg
A0 21,22
AV .Lyh
K _w32_crt8_priv48_u192_ls64_asm
D 1,.Lyo
AQ
B6
g 22
g 23
.Lyn:
H 21,22,0
CY
G 21,22,0
Ap
AA 3,22,4,23
Ac 5,6,7,0,1
Bs
A 22,6
A 23,7
BI .Lyn
A0 21,22
P 23,26,8
AV .Lyo
K _w32_crt9_priv47_u256_ls64_asm
D 1,.Lyv
Cd
str xzr,[sp,#32]
.Lyu:
Ca Af,13
O 22,17,64
B8
Af
BA Af,16,72,24
BA Af,40,80,48
C2 Af,64,64,25
BL Af,88
CK
O 8,17,64
sbc x22,x22,x8
G 8,9,0
G 10,11,16
AD 12,32
.macro Qb
F 0,0,8
AA 1,9,2,10
AA 3,11,4,12
.endm
Qb
Ab 5,5
Ac 6,7,22,0,1
gD
C7 22,32
BK
L .Lyu
.macro Qc
G 8,9,0
A0 8,9
G 8,9,16
A0 8,9
.endm
Qc
AD 8,32
P 8,26,8
AV .Lyv
K _w32_crt10_priv47_u256_ls64_asm
D 1,.Ly1
Cd
stp xzr,xzr,[sp,#32]
.Ly0:
Ca Ad,13
E 22,23,17,64
B8
Ad
BA Ad,16,80,24
BA Ad,40,88,48
Ba
E 15,14,28,64
BN
V 13,20,14
Al
M 15,16,47
orr x19,x19,x15,lsl #25
M 15,20,47
orr x19,x19,x15,lsl #37
E 17,21,29,64
B7
Ad
B8
Ad
BL Ad,96
CK
E 8,9,17,64
N 22,22,8
sbc x23,x23,x9
G 8,9,0
G 10,11,16
G 12,13,32
Qb
B 5,5,13
Ab 6,6
Ac 7,22,23,0,1
gD
H 22,23,32
BK
L .Ly0
Qc
G 8,9,32
A0 8,9
AV .Ly1
K _w32_crt5_priv48_unalign_ls64_asm
D 1,.Ly7
B1
.Ly6:
Ci
BH .Ly8,x4
Ao
.Ly8:
Ar
Aq
B 13,13,23
Az
BF .Ly4,48,.Ly5,.Ly6,.Ly7
K _w32_crt6_priv48_unalign_ls64_asm
D 1,.Lye
B1
.Lyd:
Cj
BH .Lyf,x5
v x5,x4
Ao
.Lyf:
Ar
O 14,21,48
Aq
AA 13,5,14,23
Az
A1 14,21,48
BF .Lyb,56,.Lyc,.Lyd,.Lye
K _w32_crt7_priv48_unalign_ls64_asm
D 1,.Lyl
B1
.Lyk:
Ck
BH .Lym,x6
v x6,x5
v x5,x4
Ao
.Lym:
Ar
E 14,15,21,48
Aq
AA 13,5,14,6
B 15,15,23
Az
J 14,15,21,48
BF .Lyi,64,.Lyj,.Lyk,.Lyl
K _w32_crt8_priv48_unalign_ls64_asm
D 1,.Lys
B1
.Lyr:
CY
BH .Lyt,x7
v x7,x6
v x6,x5
v x5,x4
Ao
.Lyt:
Ar
E 14,15,21,48
O 16,21,64
Aq
AA 13,5,14,6
AA 15,7,16,23
Az
J 14,15,21,48
A1 16,21,64
BF .Lyp,72,.Lyq,.Lyr,.Lys
.macro AK a,b
add x16,\b,\a,lsl #6
S 8,16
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
Bw 32
E 21,22,3,0
.p2align 4
.Lyw:
o 16,17,1,16
k 19,16,0,58
c 20,17,16,58
Bu 20
M 17,17,39
U 16,21,20,6
S 8,16
C 4,19,8
C 5,19,9
C 6,19,10
C 7,19,11
C 20,19,12
U 16,22,17,6
S 8,16
C 4,4,8
C 5,5,9
C 6,6,10
C 7,7,11
C 20,20,12
A5 4,5,0,40
J 6,7,0,-24
A1 20,0,-8
q 2,1,.Lyw
G 21,22,16
A6 19,20,32
.Lyx:
ret
K _w32_pack_priv45_u192_g8_ls64_asm
D 2,.Lyz
Bw 64
H 23,24,32
H 25,26,48
Be
A 24,2
AM 21,22,3,23
.p2align 4
.Lyy:
o 16,17,26,24
O 19,26,-8
k 20,16,0,57
c 16,17,16,57
Bu 16
add x16,x21,x16,lsl #6
S 8,16
C 0,20,8
C 1,20,9
C 2,20,10
C 3,20,11
C 4,20,12
C 5,20,13
C 6,20,14
C 7,20,15
c 16,19,17,38
Bu 16
AK x16,x22
M 16,19,19
AK x16,x23
st64b x0,[x25]
Q 25,64
q 24,1,.Lyy
Dy
A6 19,20,64
.Lyz:
ret
K _w32_pack_priv40_u256_g10_ls64_asm
D 2,.Lz1
Am
Be
A 24,2
A 27,3
.p2align 4
.Lz0:
o 19,20,26,32
E 21,22,26,-16
k 23,19,0,56
c 19,20,19,56
Bz 19
c 20,21,20,32
Bz 20
c 28,22,21,48
Bz 28
k 21,21,8,40
M 22,22,24
E 16,17,27,0
U 16,16,19,6
S 8,16
C 0,23,8
C 1,23,9
C 2,23,10
C 3,23,11
C 4,23,12
C 5,23,13
C 6,23,14
C 7,23,15
AK x20,x17
E 16,17,27,16
AK x21,x16
AK x28,x17
O 16,27,32
AK x22,x16
A5 0,1,25,64
J 2,3,25,-48
J 4,5,25,-32
J 6,7,25,-16
E 16,17,27,40
U 16,16,19,4
E 8,9,16,0
C 0,23,8
C 1,23,9
.macro Ax a,b
U \a,\a,\b,4
E 8,9,\a,0
C 0,0,8
C 1,1,9
.endm
Ax 17,20
E 16,17,27,56
Ax 16,21
Ax 17,28
O 16,27,72
Ax 16,22
A5 0,1,25,16
q 24,1,.Lz0
AO
.Lz1:
ret
.macro W5220_H3LD_LS64
S 8,1
Q 1,64
.endm
.macro W5220_H3LD_NOLS64
E 10,11,1,16
E 12,13,1,32
E 14,15,1,48
o 8,9,1,64
.endm
.macro A4 ldm
\ldm
T 16,8,19,9
m 4,8,16
T 5,8,19,16
C 5,5,19
u 6,8,20,11
u 7,8,21,12
u 16,8,22,13
T 17,8,23,14
T 11,8,24,15
J 5,0,2,16
J 6,7,2,32
J 16,17,2,48
A1 11,2,64
A5 10,4,2,88
.endm
.macro W5220_H3K nm,ldm
K \nm
D 3,.L_\nm\()_z
Bw 48
H 23,24,32
Q 2,8
AF 19,20,0,21,22
E 23,24,0,32
C 0,19,19
Z 3,3,8
X .L_\nm\()_t
.p2align 4
.L_\nm\()_m:
A4 \ldm
A4 \ldm
A4 \ldm
A4 \ldm
A4 \ldm
A4 \ldm
A4 \ldm
A4 \ldm
Z 3,3,8
b.hs .L_\nm\()_m
.L_\nm\()_t:
Ay 3,3,8
f .L_\nm\()_e
.L_\nm\()_1:
A4 \ldm
Z 3,3,1
L .L_\nm\()_1
.L_\nm\()_e:
G 23,24,32
G 21,22,16
A6 19,20,48
.L_\nm\()_z:
ret
.endm
W5220_H3K w5220_h3_chord_setup_ls64_asm,W5220_H3LD_LS64
W5220_H3K w5220_h3_chord_setup_nols64_asm,W5220_H3LD_NOLS64
