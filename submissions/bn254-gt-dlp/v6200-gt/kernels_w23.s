.arch armv8.7-a+ls64
.macro AK a,b,c
csel x\a,x\b,x\c,hs
.endm
.macro gK
s 13,5,14
s 0,6,15
s 1,7,16
s 2,8,17
d 13,13,0
d 1,1,2
d 13,13,1
D 13,.Lh
X 23,23,1
.endm
.macro gL
s 11,5,12
s 15,6,13
s 16,7,14
d 11,11,15
d 11,11,16
D 11,.Lf
X 23,23,1
.endm
.macro gM
m 13,14,12,25
m 15,16,12,26
m 17,29,12,27
.endm
.macro gD
m 0,12,5,5
m 13,14,6,6
m 15,16,7,7
.endm
.macro gE
m 1,2,5,6
m 12,3,5,7
F 2,2,12
j 3,3
.endm
.macro gF
F 1,1,12
B 2,2,13
B 3,3,14
B 4,4,15
.endm
.macro gH
F 1,1,1
B 2,2,2
B 3,3,3
B 4,4,4
.endm
.macro gI
m 12,13,6,7
F 3,3,12
.endm
.macro Q a,b
R \a,\a,\b
.endm
.macro BH a,b,c,d
C3 \a,\b,\b,26
BO \a,\c
gP \a,\d,\d,13
.endm
.macro BI a,b,c
AU 9,\a
gN
lsl \b,x15,x14
Q 9,\c
.endm
.macro Bu a,b,c
udiv x27,x22,\a
u 28,27,\b,22
D 28,\c
.endm
.macro BJ a,b,c,d,e
b.cc \a
R 17,21,\b
As \c,\a,\d,\e
.endm
.macro Bw a
q \a,\a,0x1fffffffffff
.endm
.macro Bz a
AM 19,20,\a
H 21,22,16
.endm
.macro AH a,b,c,d,e
C \a,\b,\c,0
C \d,\e,\c,16
.endm
.macro AJ a
J 0,\a
ret
.endm
.macro gJ a
E 2,\a,10
E 3,\a,11
E 4,\a,12
E 5,\a,13
.endm
.macro BK a,b
gO \a
lsr x23,\b,x15
.endm
.macro BL a
BN
L \a
A2 19,20
.endm
.macro C2 a
q \a,\a,0xffffffffff
.endm
.macro AS a,b,c,d
C \a,\b,\c,0
M \d,\c,16
.endm
.macro Qd
A 9,0
mov w10,w2
A 12,1
.endm
.macro Qh
J 5,0
J 6,0
J 7,0
J 8,0
.endm
.macro Bs
P 2,26,8
gT
.endm
.macro gA
A2 2,3
H 4,5,0
H 6,7,16
.endm
.macro Qb
A5 x10,x10,x11,x14,x15,x0,x1,x2
.endm
.text
.macro t a,b,c
X \a,\a,\b
L \c
.endm
.macro k a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro y a
X 11,11,\a
.endm
.macro q a,c,e
and x\a,x\c,#\e
.endm
.macro AF a,c,e
ldr x\a,[x\c],#\e
.endm
.macro L a
b.ne \a
.endm
.macro f a
b.eq \a
.endm
.macro Z a
b.lo \a
.endm
.macro i a,c
cbnz x\a,\c
.endm
.macro Ai a,c,e,f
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
.macro AM a,c,e
stp x\a,x\c,[sp,#-\e]!
.endm
.macro A8 a,c,e
ldp x\a,x\c,[sp],#\e
.endm
.macro B6 a,c,e
adds x\a,x\c,#\e
.endm
.macro E a,c,e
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
.macro I a,c,e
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
.macro M a,c,e
ldr x\a,[x\c,#\e]
.endm
.macro A4 a,c,e
str x\a,[x\c,#\e]
.endm
.macro C a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro N a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro AG a,c
ldr x\a,[sp,#\c]
.endm
.macro C5 a,c
str x\a,[sp,#\c]
.endm
.macro G a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro H a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro A9 a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro R a,c,e
add x\a,x\c,#\e
.endm
.macro X a,c,e
subs x\a,x\c,#\e
.endm
.macro U a,c,e,f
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
.macro AR a,c
adcs x\a,x\c,xzr
.endm
.macro j a,c
adc x\a,x\c,xzr
.endm
.macro n a,c,e,f
ldp x\a,x\c,[x\e],#\f
.endm
.macro Bp
staddb w10,[x0]
.endm
.macro Aw
n 0,1,9,16
n 2,3,9,16
n 4,5,9,16
n 6,7,9,16
Bp
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
.endm
.macro A7 a,c,e,f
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
.macro AU a,c
clz x\a,x\c
.endm
.macro AQ a,c
sbcs x\a,x\c,xzr
.endm
.macro Bn
H 19,20,16
H 21,22,32
.endm
.macro gp
Bn
H 23,24,48
H 25,26,64
.endm
.macro BW
gp
H 27,28,80
.endm
.macro Ao
AM 29,30,96
BW
.endm
.macro Qc
G 27,28,80
G 25,26,64
G 23,24,48
G 21,22,32
.endm
.macro BR
Qc
G 19,20,16
.endm
.macro AY
BR
A8 29,30,96
.endm
.macro J a,c
mov x\a,#\c
.endm
.macro A1 a,c,e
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
.macro A2 a,c
A7 \a,\c,26,16
.endm
.macro o a
adc x\a,xzr,xzr
.endm
.macro _R4 a,c,e,f
A1 \a,\c,\e
V \f,\c,\e
.endm
.macro AA a,c,e,f
AU \a,\c
J \e,\f
l \a,\e,\a
.endm
.macro gn
H 23,24,32
H 25,26,48
H 27,28,64
H 29,30,80
.endm
.macro AD a,c,e,f
B \a,\a,\c
B \e,\e,\f
.endm
.macro BN
X 30,30,1
.endm
.macro Al a,c,e,f,g
AR \a,\a
AR \c,\c
j \e,\e
A2 \f,\g
.endm
.macro Y a,c
_R4 10,\a,\c,11
.endm
.macro CB
E 0,16,14
cmp x16,#0
W 16,0,16,lt
P 16,13,8
X 12,12,1
.endm
.macro CF
AG 16,104
N 20,21,16,0
N 22,23,16,16
N 24,25,16,32
.endm
.macro BP a
add sp,sp,\a
.endm
.macro AO a,c
asr \a,\c,#32
.endm
.macro BV a
sub sp,sp,\a
.endm
.macro Au
j 13,11
F 6,6,12
j 12,13
.endm
.macro Ah
u 3,0,1,2
A1 1,1,3
.endm
.macro gN
J 14,63
l 14,14,9
.endm
.macro BQ
j 13,11
F 7,7,12
j 12,13
.endm
.macro Av
F 5,5,10
j 12,11
.endm
.macro C4
C 5,6,19,0
.endm
.macro CE
F 5,6,10
j 13,11
F 5,5,12
j 12,13
.endm
.macro CR
F 10,10,10
B 11,11,11
B 12,12,12
.endm
.macro CD
M 0,19,0
bl _w23_mont_inv64_asm
A 22,0
C4
.endm
.macro AL a,c
mul x27,x\a,x\c
V 28,\a,\c
F 22,22,27
adc x23,x23,x28
.endm
.macro C8
B 4,4,12
B 5,5,13
B 6,6,14
.endm
.macro gy
F 0,0,8
B 1,1,9
B 2,2,10
B 3,3,11
.endm
.macro E8
S 0,9
.endm
.macro E9
AH 0,1,9,2,3
C 4,5,9,32
C 6,7,9,48
.endm
.macro Am a,c,e,f,g,i
O 3,16,\f
c 3,3,11,\e
c 3,3,10,\c
c 3,3,28,\a
A9 9,23,3
\i
br x0
.endm
.macro Aa a,c,e,f,g,i,j
G 2,4,\a
E 24,24,2
E 25,25,4
Am \c,\e,\f,\g,\i,\j
.endm
.macro p a,c
C 4,5,0,\a
H 4,5,\c
.endm
.macro W5L_ls64
ld64b x0,[sp]
.endm
.macro W5L_nols64
G 0,1,0
G 2,3,16
G 4,5,32
G 6,7,48
.endm
.macro a a,c,e,f,g,i,ldp0
K \a
cbz x2,.L_\a\()_r
mov x4,sp
sub x5,sp,#384
and x5,x5,#-64
mov sp,x5
str x4,[sp,#208]
H 19,20,112
H 21,22,128
H 23,24,144
H 25,26,160
H 27,28,176
H 29,30,192
H 1,2,96
C 4,5,0,216
H 4,5,0
M 4,0,232
ldr w5,[x0,#0]
lsl x5,x5,#32
H 4,5,16
C 4,5,0,256
H 4,5,32
C 4,5,0,240
H 4,5,48
p 200,64
ldp w4,w5,[x0,#8]
lsl x4,x4,#32
lsl x5,x5,#32
H 4,5,80
C 26,27,0,64
C 13,17,0,80
C 19,21,0,96
p 112,224
p 128,240
p 144,256
p 160,272
p 176,288
M 23,0,192
C 22,30,0,16
q 20,22,0xffffffff00000000
q 12,30,0xffffffff00000000
adr x29,.L_\a\()_m
b .L_\a\()_p
.L_\a\()_u:
G 1,2,96
X 2,2,1
b.eq .L_\a\()_t
R 1,1,88
H 1,2,96
.L_\a\()_p:
M 3,1,8
tbnz x3,#63,.L_\a\()_u
C 16,14,1,16
C 15,8,1,32
e 16,3,16
b.lt .L_\a\()_u
C 10,11,1,48
C 24,25,1,64
\ldp0
AO x9,x8
u 10,0,9,10
AO x0,x10
u 11,1,9,11
u 11,2,0,11
AO x1,x11
T 24,9,4,24
T 25,9,5,25
T 24,0,6,24
T 25,0,7,25
G 4,5,64
T 24,1,4,24
T 25,1,5,25
G 4,5,80
c 28,8,3,32
c 10,10,4,32
c 11,11,5,32
Am \c,\e,\f,\g,0,\i
.p2align 4
.L_\a\()_m:
e 16,16,14
b.lt .L_\a\()_u
E 14,14,15
Ai 28,28,28,32
b.cs .L_\a\()_1
Ai 10,10,10,32
b.cs .L_\a\()_01
Ai 11,11,11,32
b.cs .L_\a\()_001
E 24,24,26
E 25,25,27
Am \c,\e,\f,\g,0,\i
.L_\a\()_001:
E 24,24,13
E 25,25,17
Am \c,\e,\f,\g,16,\i
.L_\a\()_01:
Ai 11,11,30,32
b.cs .L_\a\()_011
E 24,24,19
E 25,25,21
Am \c,\e,\f,\g,32,\i
.L_\a\()_011:
Aa 224,\c,\e,\f,\g,48,\i
.L_\a\()_1:
Ai 10,10,22,32
b.cs .L_\a\()_11
F 11,11,20
b.cs .L_\a\()_101
Aa 240,\c,\e,\f,\g,64,\i
.L_\a\()_101:
Aa 256,\c,\e,\f,\g,80,\i
.L_\a\()_11:
F 11,11,12
b.cs .L_\a\()_111
Aa 272,\c,\e,\f,\g,96,\i
.L_\a\()_111:
Aa 288,\c,\e,\f,\g,112,\i
.L_\a\()_t:
G 27,28,176
G 25,26,160
G 23,24,144
G 21,22,128
G 19,20,112
G 29,30,192
ldr x4,[sp,#208]
mov sp,x4
.L_\a\()_r:
ret
.endm
.macro Bm a,c
a w5_dl3_666_11_\a,58,58,58,26,\c,W5L_\a
a w5_dl3_655_11_\a,58,59,59,26,\c,W5L_\a
a w5_dl3_555_11_\a,59,59,59,26,\c,W5L_\a
a w5_dl3_554_11_\a,59,59,60,26,\c,W5L_\a
a w5_dl3_544_11_\a,59,60,60,26,\c,W5L_\a
a w5_dl3_444_11_\a,60,60,60,26,\c,W5L_\a
a w5_dl3_444_10_\a,60,60,60,27,\c,W5L_\a
a w5_dl3_443_10_\a,60,60,61,27,\c,W5L_\a
a w5_dl3_443_8_\a,60,60,61,29,\c,W5L_\a
a w5_dl3_433_10_\a,60,61,61,27,\c,W5L_\a
a w5_dl3_433_8_\a,60,61,61,29,\c,W5L_\a
a w5_dl3_333_10_\a,61,61,61,27,\c,W5L_\a
a w5_dl3_333_9_\a,61,61,61,28,\c,W5L_\a
a w5_dl3_333_8_\a,61,61,61,29,\c,W5L_\a
a w5_dl3_332_8_\a,61,61,62,29,\c,W5L_\a
a w5_dl3_332_7_\a,61,61,62,30,\c,W5L_\a
a w5_dl3_322_8_\a,61,62,62,29,\c,W5L_\a
a w5_dl3_322_7_\a,61,62,62,30,\c,W5L_\a
a w5_dl3_222_7_\a,62,62,62,30,\c,W5L_\a
.p2align 4
.globl v4300_k3_s4_\a
.globl v5050_dl3_s4_\a
v4300_k3_s4_\a:
v5050_dl3_s4_\a:
a w5_dl3_8k_\a,61,61,62,32,\c,W5L_\a
.endm
.macro C6 a,c,e,f,g,i
H 19,20,\a
H 21,22,\c
H 23,24,\e
H 25,26,\f
H 27,28,\g
H 29,30,\i
.endm
.macro C7 a,c,e,f,g,i
G 19,20,\a
G 21,22,\c
G 23,24,\e
G 25,26,\f
G 27,28,\g
G 29,30,\i
.endm
.macro Ca
A 26,0
A 30,1
A 27,2
A 28,3
A 29,4
.endm
.macro AZ
BV #160
C6 64,80,96,112,128,144
Ca
.endm
.macro AV a
C7 64,80,96,112,128,144
BP #160
\a:
ret
.endm
.macro B8
BV #128
C6 32,48,64,80,96,112
Ca
A 20,5
g 19
.endm
.macro Ag
S 8,17
gy
.endm
.macro Dh
Ag
adc x4,x4,x12
.endm
.macro Di
Ag
B 4,4,12
adc x5,x5,x13
.endm
.macro Ce
Ag
B 4,4,12
B 5,5,13
adc x6,x6,x14
.endm
.macro Ae
Ag
C8
adc x7,x7,x15
.endm
.macro CI
Ag
C8
B 7,7,15
.endm
.macro Af
CI
M 8,17,64
adc x22,x22,x8
.endm
.macro Ad
CI
C 8,9,17,64
B 22,22,8
adc x23,x23,x9
.endm
.macro _R3
e 0,0,8
I 1,1,9
I 2,2,10
I 3,3,11
.endm
.macro Ab a
R 25,25,32
O 25,25,56
R 17,28,128
U 17,17,25,\a
S 8,17
_R3
.endm
.macro gz
Ab 6
sbc x4,x4,x12
.endm
.macro H3B
Ab 6
I 4,4,12
sbc x5,x5,x13
.endm
.macro _M2
Ab 6
I 4,4,12
I 5,5,13
sbc x6,x6,x14
.endm
.macro C9
I 4,4,12
I 5,5,13
I 6,6,14
.endm
.macro gq
Ab 6
C9
sbc x7,x7,x15
.endm
.macro CH
Ab 7
C9
I 7,7,15
.endm
.macro v a,c
lsl \a,\a,x22
lsr x16,\c,x15
orr \a,\a,x16
.endm
.macro gO a
O 21,19,6
U 21,26,21,3
q 22,19,63
g 23
D 22,\a
J 15,64
l 15,15,22
.endm
.macro At
C 8,9,21,0
C 10,11,21,16
C 12,13,21,32
.endm
.macro Ar
F 8,8,0
B 9,9,1
B 10,10,2
B 11,11,3
B 12,12,4
.endm
.macro B7
N 8,9,21,0
N 10,11,21,16
N 12,13,21,32
.endm
.macro As a,c,e,f
\a:
ldr x16,[x17]
B6 16,16,1
P 16,17,8
b.cs \a
\c:
E 19,19,20
X 30,30,1
L \e
C7 32,48,64,80,96,112
BP #128
\f:
ret
.endm
.macro BA
g 19
g 20
g 21
.endm
.macro Aq
F 0,0,19
B 1,1,20
B 2,2,21
.endm
.macro gT
A 19,3
A 20,4
A 21,5
.endm
.macro Ap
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
.macro A5 a,c,e,f,g,i,j,k
mul \i,\c,\e
smulh \j,\c,\e
mul \k,\i,\g
smulh \k,\k,\f
sub \a,\j,\k
.endm
.macro Ac a,c,e,f,g,i,j
smulh \i,\c,\f
mul \j,\c,\e
msub \a,\i,\g,\j
.endm
.macro CO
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
.macro Az
R 17,17,64
.endm
.macro BS
S 0,17
Az
.endm
.macro CK
BS
CO
Ac x10,x8,x5,x6,x14,x0,x1
l 8,9,10
E 9,9,10
A5 x8,x8,x9,x14,x15,x0,x1,x2
.endm
.macro CP
BS
CO
A5 x8,x8,x8,x14,x15,x0,x1,x2
A5 x9,x9,x9,x14,x15,x0,x1,x2
BS
Ac x10,x9,x0,x1,x14,x10,x11
l 10,8,10
Ac x11,x9,x2,x3,x14,x0,x1
l 11,8,11
Qb
Ac x11,x9,x4,x5,x14,x0,x1
l 11,8,11
Ac x0,x9,x6,x7,x14,x1,x2
l 0,8,0
A5 x11,x11,x0,x14,x15,x1,x2,x3
Qb
.endm
.macro CL
AM 19,20,192
H 21,22,16
gn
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
.macro go
G 29,30,80
G 27,28,64
.endm
.macro Cn
G 25,26,48
G 23,24,32
G 21,22,16
.endm
.macro Qa
go
Cn
A8 19,20,192
ret
.endm
.macro CJ
F 20,20,0
B 21,21,1
B 22,22,2
B 23,23,3
B 24,24,4
B 25,25,5
.endm
.macro EF
CJ
B 26,26,6
adc x27,x27,x7
.endm
.macro EE
CJ
adc x26,x26,x6
.endm
.macro CA a,c,e,f,g,i,j
subs \a,x20,x0
sbcs \c,x21,x1
sbcs \e,x22,x2
sbcs \f,x23,x3
sbcs \g,x24,x4
sbcs \i,x25,x5
sbcs \j,x26,x6
.endm
.macro CM
W 20,8,20,hs
W 21,9,21,hs
W 22,10,22,hs
W 23,11,23,hs
W 24,12,24,hs
W 25,13,25,hs
W 26,14,26,hs
.endm
.macro Ci
n 10,11,16,16
U 8,10,8,6
.endm
.macro Bv a,c,e,f,g
AG 17,96
add x13,sp,#112
R 16,17,16
AF 12,13,8
q 8,12,\c
O 9,12,\a
Ci
S 20,8
U 9,11,9,6
S 0,9
\e
J 15,\g
\f:
AF 12,13,8
q 8,12,\c
O 9,12,\a
Ci
S 0,8
\e
U 9,11,9,6
S 0,9
\e
X 15,15,1
L \f
ldp x16,x19,[x17]
.endm
.macro CY
AZ
stp xzr,xzr,[sp,#0]
stp xzr,xzr,[sp,#16]
.endm
.macro CT
U 8,19,8,6
S 0,8
CA x20,x21,x22,x23,x24,x25,x26
.endm
.macro CX
R 19,19,64
S 0,19
CA x8,x9,x10,x11,x12,x13,x14
.endm
K _w23_cof_gap_filter_asm
i 3,.Lv
i 2,.Lt
i 1,.Lr
AJ 0
.Lr:
h 1,4
Z .Li
b.hi .Ls
D 0,.Li
.Ls:
J 4,1
lsl x4,x4,#59
BZ 1,4
Z .L2
b.hi .Le
D 0,.L2
.Le:
AJ 2
.Lt:
h 2,16
Z .Le
b.hi .Lu
d 4,1,0
D 4,.Le
.Lu:
J 4,1
lsl x4,x4,#56
BZ 2,4
Z .L2
AJ 3
.Lv:
h 3,1024
Z .Lw
b.hi .L2
d 4,2,1
d 4,4,0
i 4,.L2
.Lw:
AJ 3
.Li:
AJ 0
.L2:
AJ 1
K _w23_mont_inv64_asm
A 1,0
J 2,2
Ah
Ah
Ah
Ah
Ah
neg x0,x1
ret
K _w23_mont_mul3_asm
Ao
AS 19,20,2,21
AS 22,23,3,24
Qh
J 25,0
.Lx:
A9 9,1,25
Y 9,19
Av
Y 9,20
F 6,6,10
Au
Y 9,21
F 7,7,10
BQ
F 8,8,12
o 26
A1 9,5,4
Y 9,22
Av
Y 9,23
CE
Y 9,24
F 6,7,10
Au
F 7,8,12
j 8,26
Q 25,1
h 25,3
Z .Lx
e 10,5,22
I 11,6,23
I 12,7,24
AQ 13,8
Z .Ly
A 5,10
A 6,11
A 7,12
.Ly:
N 5,6,0,0
A4 7,0,16
AY
ret
K _w23_mont_mul4_asm
AM 29,30,112
BW
H 0,1,96
AH 19,20,2,21,22
AH 23,24,3,25,26
Qh
J 9,0
J 27,0
.Lz:
AG 0,104
A9 14,0,27
Y 14,19
Av
Y 14,20
F 6,6,10
Au
Y 14,21
F 7,7,10
BQ
Y 14,22
F 8,8,10
j 13,11
F 8,8,12
j 12,13
F 9,9,12
o 28
A1 14,5,4
Y 14,23
Av
Y 14,24
CE
Y 14,25
F 6,7,10
Au
Y 14,26
F 7,8,10
BQ
F 8,9,12
j 9,28
Q 27,1
h 27,4
Z .Lz
e 10,5,23
I 11,6,24
I 12,7,25
I 13,8,26
AQ 14,9
Z .LA
A 5,10
A 6,11
A 7,12
A 8,13
.LA:
AG 0,96
N 5,6,0,0
N 7,8,0,16
BR
A8 29,30,112
ret
.macro m a,b,c,d
A1 \a,\c,\d
V \b,\c,\d
.endm
.macro Bt a,b,c,d,e
A1 12,\a,22
gM
adds xzr,x\a,x13
B \b,\b,15
B \c,\c,17
j 29,29
F \b,\b,14
B \c,\c,16
B \d,\d,29
o \e
.endm
.macro BF a,b,c,d,e,f
A1 12,\a,22
gM
m 5,6,12,28
adds xzr,x\a,x13
B \b,\b,15
B \c,\c,17
B \d,\d,5
j 6,6
F \b,\b,14
B \c,\c,16
B \d,\d,29
B \e,\e,6
o \f
.endm
.macro gB
gE
gI
AR 4,13
o 9
gH
adc x9,x9,x9
gD
gF
adc x9,x9,x16
Bt 0,1,2,3,10
Bt 1,2,3,4,11
F 4,4,10
j 11,11
Bt 2,3,4,9,10
F 9,9,11
j 10,10
e 5,3,25
I 6,4,26
I 7,9,27
sbcs xzr,x10,xzr
AK 5,5,3
AK 6,6,4
AK 7,7,9
.endm
.macro gC
gE
m 12,4,5,8
F 3,3,12
j 4,4
gI
B 4,4,13
o 9
m 12,13,6,8
F 4,4,12
B 9,9,13
o 10
m 12,13,7,8
F 9,9,12
B 10,10,13
o 11
gH
B 9,9,9
B 10,10,10
adc x11,x11,x11
gD
m 17,29,8,8
gF
B 9,9,16
B 10,10,17
adc x11,x11,x29
BF 0,1,2,3,4,30
BF 1,2,3,4,9,0
F 9,9,30
j 0,0
BF 2,3,4,9,10,30
F 10,10,0
j 30,30
BF 3,4,9,10,11,0
F 11,11,30
j 0,0
e 5,4,25
I 6,9,26
I 7,10,27
I 8,11,28
sbcs xzr,x0,xzr
AK 5,5,4
AK 6,6,9
AK 7,7,10
AK 8,8,11
.endm
K _w23_mr3_base2_asm
.macro DA
Ao
A 19,0
A 21,1
R 20,21,64
C4
.endm
DA
M 7,19,16
J 10,0
J 11,0
J 12,0
J 13,1
i 7,.L8
i 6,.L7
AU 8,5
.macro Br
J 9,63
l 9,9,8
.endm
Br
lsl x10,x13,x9
Q 8,129
b .L1
.L7:
AU 8,6
Br
lsl x11,x13,x9
Q 8,65
b .L1
.L8:
AU 8,7
Br
lsl x12,x13,x9
Q 8,1
.L1:
CR
o 13
e 14,10,5
I 15,11,6
I 16,12,7
AQ 17,13
Z .L9
A 10,14
A 11,15
A 12,16
.L9:
t 8,1,.L1
N 10,11,20,0
A4 12,20,16
CD
M 7,19,16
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
Q 23,1
b .LB
.LC:
N 5,6,21,32
A4 7,21,48
i 7,.LE
i 6,.LD
AA 24,5,8,63
b .Lj
.LD:
AA 24,6,8,127
b .Lj
.LE:
AA 24,7,8,191
.Lj:
AS 5,6,20,7
.macro Cj
q 10,24,63
lsr x9,x9,x10
.endm
.LF:
gB
O 8,24,6
R 9,21,32
A9 9,9,8
Cj
tbz x9,#0,.LI
F 5,5,5
B 6,6,6
B 7,7,7
o 8
e 12,5,25
I 13,6,26
I 14,7,27
AQ 15,8
W 5,12,5,hs
W 6,13,6,hs
W 7,14,7,hs
.LI:
X 24,24,1
b.ge .LF
AS 8,9,20,10
e 12,25,8
I 13,26,9
sbc x14,x27,x10
s 11,5,8
s 15,6,9
s 16,7,10
d 11,11,15
d 11,11,16
D 11,.Lf
gL
b.le .LK
N 12,13,21,0
A4 14,21,16
.LJ:
gB
AS 12,13,21,14
gL
b.gt .LJ
.LK:
J 0,0
b .LL
.Lf:
J 0,1
.LL:
AY
ret
K _w23_mr4_base2_asm
DA
C 7,8,19,16
J 10,0
J 11,0
J 12,0
J 13,0
J 15,1
i 8,.Lc
i 7,.Lb
i 6,.La
BI 5,x10,193
b .L0
.La:
BI 6,x11,129
b .L0
.Lb:
BI 7,x12,65
b .L0
.Lc:
BI 8,x13,1
.L0:
CR
B 13,13,13
o 14
e 15,10,5
I 16,11,6
I 17,12,7
I 23,13,8
AQ 24,14
Z .Ld
A 10,15
A 11,16
A 12,17
A 13,23
.Ld:
t 9,1,.L0
N 10,11,20,0
N 12,13,20,16
CD
C 7,8,19,16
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
Q 23,1
b .LM
.LN:
N 5,6,21,32
N 7,8,21,48
i 8,.LQ
i 7,.LP
i 6,.LO
AA 24,5,9,63
b .Lg
.LO:
AA 24,6,9,127
b .Lg
.LP:
AA 24,7,9,191
b .Lg
.LQ:
AA 24,8,9,255
.Lg:
AH 5,6,20,7,8
.LR:
gC
O 10,24,6
R 9,21,32
A9 9,9,10
Cj
tbz x9,#0,.LT
F 5,5,5
B 6,6,6
B 7,7,7
B 8,8,8
o 9
e 14,5,25
I 15,6,26
I 16,7,27
I 17,8,28
AQ 9,9
W 5,14,5,hs
W 6,15,6,hs
W 7,16,7,hs
W 8,17,8,hs
.LT:
X 24,24,1
b.ge .LR
AH 9,10,20,11,12
e 14,25,9
I 15,26,10
I 16,27,11
sbc x17,x28,x12
s 13,5,9
s 0,6,10
s 1,7,11
s 2,8,12
d 13,13,0
d 1,1,2
d 13,13,1
D 13,.Lh
gK
b.le .LV
N 14,15,21,0
N 16,17,21,16
.LU:
gC
AH 14,15,21,16,17
gK
b.gt .LU
.LV:
J 0,0
b .LW
.Lh:
J 0,1
.LW:
AY
ret
K w23_d5_strip68_u472_asm
D 0,.Lo
D 1,.Lo
D 2,.Lo
D 3,.Lo
Ao
A 19,0
A 20,1
A 21,2
A 24,3
A 25,4
J 26,0
S 0,19
.p2align 4
.Lk8:
S 8,20
Q 20,64
A1 22,1,9
V 23,1,9
F 22,22,0
j 23,23
AL 2,10
AL 3,11
AL 4,12
AL 5,13
AL 6,14
AL 7,15
A 29,8
S 8,21
Q 21,64
udiv x27,x23,x29
u 23,27,29,23
c 27,23,22,57
V 27,27,8
lsl x27,x27,#1
u 22,27,29,22
Bu x9,9,.Lk5
.Lk3:
Bu x11,11,.Lk6
.Lk4:
D 13,.LX
Bu x13,13,.Lk7
.LX:
t 24,1,.Lk8
A 0,26
AY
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
AJ 0
Bm ls64,E8
Bm nols64,E9
DU w27_norm_g_split_ls64_asm
CL
J 12,9
.L09:
ldp x14,x15,[x17]
M 11,17,16
Az
CK
A 16,8
.rept 5
CK
A5 x16,x16,x8,x14,x15,x0,x1,x2
.endr
A5 x16,x16,x11,x14,x15,x0,x1,x2
CB
L .L09
Bv 27,0x7ffffff,EF,.L21,8
V 8,27,16
CT
I 27,27,7
CX
I 15,27,7
CM
W 27,15,27,hs
CF
N 26,27,16,48
Qa
DU w27_norm_f_ls64_asm
CL
J 12,7
.L0a:
ldp x14,x15,[x17]
M 7,17,16
C5 7,184
Az
CP
A 16,10
.rept 5
CP
A5 x16,x16,x10,x14,x15,x0,x1,x2
.endr
AG 7,184
A5 x16,x16,x7,x14,x15,x0,x1,x2
CB
L .L0a
Bv 28,0xfffffff,EE,.L22,6
V 8,26,16
CT
CX
CM
CF
A4 26,16,48
Qa
.macro CC s
.globl \s
.globl _\s
\s:
_\s:
.endm
.macro Cb s
.endm
.macro Eg
st64b x0,[x17]
Az
.endm
.macro Eh
N 6,7,17,48
N 4,5,17,32
N 2,3,17,16
A7 0,1,17,64
.endm
.macro BU
R 2,2,1
l 7,7,12
l 4,4,12
E 5,5,21
E 6,6,22
e 3,3,20
E 20,20,8
.endm
.macro Cd
C 7,4,25,56
M 12,25,80
C 5,6,25,88
C 21,22,25,104
.endm
.macro Ck
l 14,7,13
AO x0,x14
E 15,4,13
cmp x0,x15,asr #32
.endm
.macro Be
A 25,0
A 26,1
.endm
.macro CG s,m
CC \s
cbz x1,.L_\s\()_z
AM 29,30,80
Bn
H 25,26,48
H 27,28,64
Be
A 27,2
A 17,3
A 28,3
.L_\s\()_o:
C 2,19,25,8
h 19,0
b.lt .L_\s\()_s
C 3,20,25,24
C 8,9,25,40
h 8,0
b.le .L_\s\()_s
e 3,19,3
b.lt .L_\s\()_r
Cd
V 0,19,9
cmp x0,#1024,lsl #12
b.hs .L_\s\()_c
add x0,x19,#2048,lsl #12
tst x0,#-0x4000000000
b.ne .L_\s\()_c
.p2align 4
.L_\s\()_m:
V 13,3,9
A9 13,27,13
Ck
b.gt .L_\s\()_mn
AO x1,x15
\m
.L_\s\()_mn:
BU
b.ge .L_\s\()_m
.L_\s\()_s:
R 25,25,120
X 26,26,1
b.ne .L_\s\()_o
l 0,17,28
O 0,0,6
G 27,28,64
G 25,26,48
G 21,22,32
G 19,20,16
A8 29,30,80
ret
.L_\s\()_c:
BZ 3,19
W 16,19,3,gt
V 13,16,9
cmp x13,#1024,lsl #12
b.lo .L_\s\()_ci
O 13,13,6
A9 13,27,13
lsl x13,x13,#3
b .L_\s\()_ck
.L_\s\()_ci:
A9 13,27,13
.L_\s\()_ck:
Ck
b.gt .L_\s\()_cn
AO x1,x15
A 10,3
A 3,16
\m
A 3,10
.L_\s\()_cn:
BU
b.ge .L_\s\()_c
b .L_\s\()_s
.L_\s\()_r:
h 20,0
b.ge .L_\s\()_s
Cd
.L_\s\()_rl:
BU
b.ge .L_\s\()_c
h 20,0
b.lt .L_\s\()_rl
b .L_\s\()_s
.L_\s\()_z:
J 0,0
ret
Cb \s
.endm
CG w28_upper_lut22_batch_ls64,Eg
CG w28_upper_lut22_batch_nols64,Eh
CC w28_e8_owner_drain_nols64
D 1,.LZ
Qd
O 11,12,11
D 11,.L28d8
.L28d64:
.rept 256
Aw
.endr
y 1
L .L28d64
.L28d8:
k 11,12,3,8
D 11,.Ll
.Ln:
Aw
y 1
L .Ln
.Ll:
q 11,12,7
D 11,.LZ
.Lp:
AF 0,9,8
Bp
y 1
L .Lp
.LZ:
ret
Cb w28_e8_owner_drain_nols64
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
C 8,9,28,0
\a x8
\a x9
A7 8,9,28,16
.endm
.macro gu
AM 29,30,96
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
.macro gw
Qc
G 19,20,16
A8 29,30,96
ret
.endm
.macro gx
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
gu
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
z \e
z \e
z \e
z \e
z \e
z \e
z \e
z \e
t 16,1,.L\p\()2
.L\p\()3:
k 16,30,1,3
D 16,.L\p\()4
.L\p\()a:
z \e
t 16,1,.L\p\()a
.L\p\()4:
gx
t 17,1,.L\p\()1
.L\p\()5:
q 17,27,7
D 17,.L\p\()6
.L\p\()b:
A 28,29
bic x16,x30,#1
.L\p\()c:
ldr x8,[x28]
\g 19
P 8,28,8
t 16,1,.L\p\()c
R 19,19,1
t 17,1,.L\p\()b
.L\p\()6:
q 16,30,1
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
t 17,1,.L\p\()d
P 8,28,8
.L\p\()8:
gw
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
Z .L9W
.p2align 4
.L9X:
.macro Cl
n 0,1,9,16
A7 0,1,10,16
stp x1,x0,[x12,#-16]!
.endm
.rept 16
Cl
.endr
y 32
b.hs .L9X
.L9W:
B6 11,11,32
f .Lm
y 2
Z .L9Y
.L9Z:
Cl
y 2
b.hs .L9Z
.L9Y:
B6 11,11,2
f .Lm
AF 0,9,8
P 0,10,8
str x0,[x12,#-8]!
.Lm:
ret
BB w28_s4_owner_drain_nols64
D 0,.Lq
D 1,.Lq
Qd
O 11,12,9
D 11,.L9a
.p2align 4
.L9b:
.rept 64
Aw
.endr
y 1
L .L9b
.L9a:
k 11,12,3,6
D 11,.L9c
.L9d:
Aw
y 1
L .L9d
.L9c:
q 11,12,7
D 11,.Lq
.L9e:
AF 0,9,8
Bp
y 1
L .L9e
.Lq:
ret
.macro AB
U 17,17,15,6
.endm
.macro Bg
AF 16,27,8
k 15,16,0,48
.endm
.macro Ax
Bg
M 17,29,0
AB
S 0,17
M 15,28,0
V 25,16,15
O 24,16,48
.endm
.macro Ak
E 25,25,13
.endm
.macro Ay
V 13,16,15
Ak
.endm
.macro BX a,b,c,d,e,f
n 16,7,27,16
C 15,14,28,\b
Ay
V 13,7,14
Ak
O 15,16,48
orr x24,x24,x15,lsl #\e
k 15,16,0,48
M 17,29,\c
AB
\a
O 15,7,48
orr x24,x24,x15,lsl #\f
k 15,7,0,48
M 17,29,\d
AB
\a
.endm
.macro BY a,b,c,d,e
n 16,7,27,16
C 15,14,28,\b
Ay
V 13,7,14
Ak
O 24,16,48
k 15,16,0,48
M 17,29,\c
AB
\a
O 15,7,48
orr x24,x24,x15,lsl #\e
k 15,7,0,48
M 17,29,\d
AB
\a
.endm
.macro Bo
V 15,16,15
E 25,25,15
.endm
.macro A0 a,b,c,d
Bg
M 17,29,\c
AB
\a
M 15,28,\b
Bo
O 15,16,48
orr x24,x24,x15,lsl #\d
.endm
.macro gr a,b,c
Bg
M 17,29,\c
AB
\a
M 15,28,\b
Bo
O 24,16,48
.endm
.macro r a,b
M 17,29,\b
U 17,17,24,6
\a
.endm
.macro Cf
Ax
BX Dh,8,8,16,12,24
r Dh,40
BY Dh,24,24,32,12
r Dh,48
gz
.endm
.macro Cg
Ax
BX Di,8,8,16,12,24
r Di,48
BY Di,24,24,32,12
A0 Di,40,40,24
r Di,56
H3B
.endm
.macro Ch
Ax
BX Ce,8,8,16,12,24
A0 Ce,24,24,36
r Ce,56
BY Ce,32,32,40,12
A0 Ce,48,48,24
r Ce,64
_M2
.endm
.macro CU
Ax
A0 Ae,8,8,12
A0 Ae,16,16,24
A0 Ae,24,24,36
r Ae,64
gr Ae,32,32
A0 Ae,40,40,12
A0 Ae,48,48,24
A0 Ae,56,56,36
r Ae,72
gq
.endm
.macro BC
k 15,16,0,47
U 17,17,15,7
.endm
.macro Cm
V 13,20,14
Ak
O 19,16,47
O 15,20,47
.endm
.macro Ba
n 16,20,27,16
.endm
.macro CV a,b
Ba
C 15,14,28,0
V 25,16,15
Cm
orr x19,x19,x15,lsl #\b
C 17,21,29,0
BC
S 0,17
.endm
.macro BE
k 15,20,0,47
U 17,21,15,7
.endm
.macro gP a,b,c,d
Ba
C 15,14,28,\b
Ay
Cm
orr x19,x19,x15,lsl #\d
C 17,21,29,\c
BC
\a
BE
\a
.endm
.macro C3 a,b,c,d
AF 16,27,8
M 15,28,\b
Bo
O 15,16,47
orr x19,x19,x15,lsl #\d
M 17,29,\c
BC
\a
.endm
.macro BO a,b
M 17,29,\b
U 17,17,19,7
\a
.endm
K _w32_crt5_priv48_u128_ls64_asm
D 1,.Ly3
AZ
BA
.Ly2:
Cf
Aq
AR 3,3
j 4,4
A2 0,1
A 19,2
A 20,3
A 21,4
BL .Ly2
P 21,26,8
AV .Ly3
K _w32_crt6_priv48_u192_ls64_asm
D 1,.Lya
AZ
BA
.Ly9:
Cg
Aq
Al 3,4,5,0,1
Bs
BL .Ly9
P 21,26,8
AV .Lya
K _w32_crt7_priv48_u192_ls64_asm
D 1,.Lyh
AZ
BA
g 22
.Lyg:
Ch
Aq
B 3,3,22
Al 4,5,6,0,1
Bs
A 22,6
BL .Lyg
A2 21,22
AV .Lyh
K _w32_crt8_priv48_u192_ls64_asm
D 1,.Lyo
AZ
BA
g 22
g 23
.Lyn:
CU
Aq
AD 3,22,4,23
Al 5,6,7,0,1
Bs
A 22,6
A 23,7
BL .Lyn
A2 21,22
P 23,26,8
AV .Lyo
K _w32_crt9_priv47_u256_ls64_asm
D 1,.Lyv
CY
str xzr,[sp,#32]
.Lyu:
CV Af,13
M 22,17,64
BE
Af
BH Af,16,72,24
BH Af,40,80,48
C3 Af,64,64,25
BO Af,88
CH
M 8,17,64
sbc x22,x22,x8
G 8,9,0
G 10,11,16
AG 12,32
.macro DH
F 0,0,8
AD 1,9,2,10
AD 3,11,4,12
.endm
DH
AR 5,5
Al 6,7,22,0,1
gA
C5 22,32
BN
L .Lyu
.macro Dy
G 8,9,0
A2 8,9
G 8,9,16
A2 8,9
.endm
Dy
AG 8,32
P 8,26,8
AV .Lyv
K _w32_crt10_priv47_u256_ls64_asm
D 1,.Ly1
CY
stp xzr,xzr,[sp,#32]
.Ly0:
CV Ad,13
C 22,23,17,64
BE
Ad
BH Ad,16,80,24
BH Ad,40,88,48
Ba
C 15,14,28,64
Ay
V 13,20,14
Ak
O 15,16,47
orr x19,x19,x15,lsl #25
O 15,20,47
orr x19,x19,x15,lsl #37
C 17,21,29,64
BC
Ad
BE
Ad
BO Ad,96
CH
C 8,9,17,64
I 22,22,8
sbc x23,x23,x9
G 8,9,0
G 10,11,16
G 12,13,32
DH
B 5,5,13
AR 6,6
Al 7,22,23,0,1
gA
H 22,23,32
BN
L .Ly0
Dy
G 8,9,32
A2 8,9
AV .Ly1
K _w32_crt5_priv48_unalign_ls64_asm
D 1,.Ly7
B8
.Ly6:
Cf
BK .Ly8,x4
Ap
.Ly8:
At
Ar
B 13,13,23
B7
BJ .Ly4,48,.Ly5,.Ly6,.Ly7
K _w32_crt6_priv48_unalign_ls64_asm
D 1,.Lye
B8
.Lyd:
Cg
BK .Lyf,x5
v x5,x4
Ap
.Lyf:
At
M 14,21,48
Ar
AD 13,5,14,23
B7
A4 14,21,48
BJ .Lyb,56,.Lyc,.Lyd,.Lye
K _w32_crt7_priv48_unalign_ls64_asm
D 1,.Lyl
B8
.Lyk:
Ch
BK .Lym,x6
v x6,x5
v x5,x4
Ap
.Lym:
At
C 14,15,21,48
Ar
AD 13,5,14,6
B 15,15,23
B7
N 14,15,21,48
BJ .Lyi,64,.Lyj,.Lyk,.Lyl
K _w32_crt8_priv48_unalign_ls64_asm
D 1,.Lys
B8
.Lyr:
CU
BK .Lyt,x7
v x7,x6
v x6,x5
v x5,x4
Ap
.Lyt:
At
C 14,15,21,48
M 16,21,64
Ar
AD 13,5,14,6
AD 15,7,16,23
B7
N 14,15,21,48
A4 16,21,64
BJ .Lyp,72,.Lyq,.Lyr,.Lys
.macro AN a,b
add x16,\b,\a,lsl #6
S 8,16
E 0,0,8
E 1,1,9
E 2,2,10
E 3,3,11
E 4,4,12
E 5,5,13
E 6,6,14
E 7,7,15
.endm
K _w32_pack_priv45_u128_g5_ls64_asm
D 2,.Lyx
Bz 32
C 21,22,3,0
.p2align 4
.Lyw:
n 16,17,1,16
k 19,16,0,58
c 20,17,16,58
Bw 20
O 17,17,39
U 16,21,20,6
S 8,16
E 4,19,8
E 5,19,9
E 6,19,10
E 7,19,11
E 20,19,12
U 16,22,17,6
S 8,16
E 4,4,8
E 5,5,9
E 6,6,10
E 7,7,11
E 20,20,12
A7 4,5,0,40
N 6,7,0,-24
A4 20,0,-8
t 2,1,.Lyw
G 21,22,16
A8 19,20,32
.Lyx:
ret
K _w32_pack_priv45_u192_g8_ls64_asm
D 2,.Lyz
Bz 64
H 23,24,32
H 25,26,48
Be
A 24,2
AS 21,22,3,23
.p2align 4
.Lyy:
n 16,17,26,24
M 19,26,-8
k 20,16,0,57
c 16,17,16,57
Bw 16
add x16,x21,x16,lsl #6
S 8,16
E 0,20,8
E 1,20,9
gJ 20
E 6,20,14
E 7,20,15
c 16,19,17,38
Bw 16
AN x16,x22
O 16,19,19
AN x16,x23
st64b x0,[x25]
Q 25,64
t 24,1,.Lyy
Cn
A8 19,20,64
.Lyz:
ret
K _w32_pack_priv40_u256_g10_ls64_asm
D 2,.Lz1
Ao
Be
A 24,2
A 27,3
.p2align 4
.Lz0:
n 19,20,26,32
C 21,22,26,-16
k 23,19,0,56
c 19,20,19,56
C2 19
c 20,21,20,32
C2 20
c 28,22,21,48
C2 28
k 21,21,8,40
O 22,22,24
C 16,17,27,0
U 16,16,19,6
S 8,16
E 0,23,8
E 1,23,9
gJ 23
E 6,23,14
E 7,23,15
AN x20,x17
C 16,17,27,16
AN x21,x16
AN x28,x17
M 16,27,32
AN x22,x16
A7 0,1,25,64
N 2,3,25,-48
N 4,5,25,-32
N 6,7,25,-16
C 16,17,27,40
U 16,16,19,4
C 8,9,16,0
E 0,23,8
E 1,23,9
.macro B1 a,b
U \a,\a,\b,4
C 8,9,\a,0
E 0,0,8
E 1,1,9
.endm
B1 17,20
C 16,17,27,56
B1 16,21
B1 17,28
M 16,27,72
B1 16,22
A7 0,1,25,16
t 24,1,.Lz0
AY
.Lz1:
ret
.macro W5220_H3LD_LS64
S 8,1
Q 1,64
.endm
.macro W5220_H3LD_NOLS64
C 10,11,1,16
C 12,13,1,32
C 14,15,1,48
n 8,9,1,64
.endm
.macro A6 ldm
\ldm
u 11,8,5,11
u 12,8,6,12
u 13,8,7,13
T 14,8,16,14
T 15,8,17,15
N 11,12,2,32
N 13,14,2,48
A4 15,2,64
T 11,8,4,9
A1 12,8,11
T 13,8,4,11
E 13,13,4
N 13,0,2,16
A7 10,12,2,88
.endm
.macro X8 ldm
A6 \ldm
A6 \ldm
A6 \ldm
A6 \ldm
A6 \ldm
A6 \ldm
A6 \ldm
A6 \ldm
.endm
.macro W5220_H3K nm,ldm
K \nm
D 3,.L_\nm\()_z
Q 2,8
AH 4,5,0,6,7
C 16,17,0,32
E 0,4,4
X 3,3,32
Z .L_\nm\()_t
.p2align 4
.L_\nm\()_m:
X8 \ldm
X8 \ldm
X8 \ldm
X8 \ldm
X 3,3,32
b.hs .L_\nm\()_m
.L_\nm\()_t:
B6 3,3,32
f .L_\nm\()_z
.L_\nm\()_1:
A6 \ldm
X 3,3,1
L .L_\nm\()_1
.L_\nm\()_z:
ret
.endm
W5220_H3K w5220_h3_chord_setup_ls64_asm,W5220_H3LD_LS64
W5220_H3K w5220_h3_chord_setup_nols64_asm,W5220_H3LD_NOLS64
