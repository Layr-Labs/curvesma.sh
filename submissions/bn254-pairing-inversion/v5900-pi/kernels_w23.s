.arch armv8.7-a+ls64
.macro Ci
A 9,0
mov w10,w2
A 12,1
.endm
.macro Cj
F 5,0
F 6,0
F 7,0
F 8,0
.endm
.macro Ck
Q 5,5,5
J 6,6,6
J 7,7,7
.endm
.macro Ba
P 2,26,8
Cm
.endm
.macro Bd
Bg
G 7,21,16
.endm
.macro Cl
o 2,3
H 4,5,0
H 6,7,16
.endm
.macro Cg
y x10,x10,x11,x14,x15,x0,x1,x2
.endm
.text
.macro n a,b,c
U \a,\a,\b
L \c
.endm
.macro k a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro v a
U 11,11,\a
.endm
.macro W a,c,e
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
.macro X a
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
.macro AB a,c,e
stp x\a,x\c,[sp,#-\e]!
.endm
.macro A7 a,c,e
ldp x\a,x\c,[sp],#\e
.endm
.macro B7 a,c,e
adds x\a,x\c,#\e
.endm
.macro C a,c,e
add x\a,x\c,x\e
.endm
.macro Q a,c,e
adds x\a,x\c,x\e
.endm
.macro J a,c,e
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
.macro V a,c,e
umulh x\a,x\c,x\e
.endm
.macro S a,c,e,f
madd x\a,x\c,x\e,x\f
.endm
.macro l a,c,e,f
msub x\a,x\c,x\e,x\f
.endm
.macro A a,c
mov x\a,x\c
.endm
.macro G a,c,e
ldr x\a,[x\c,#\e]
.endm
.macro t a,c,e
str x\a,[x\c,#\e]
.endm
.macro B a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro O a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro AF a,c
ldr x\a,[sp,#\c]
.endm
.macro Be a,c
str x\a,[sp,#\c]
.endm
.macro I a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro H a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro AD a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro E a,c,e
add x\a,x\c,#\e
.endm
.macro U a,c,e
subs x\a,x\c,#\e
.endm
.macro T a,c,e,f
add x\a,x\c,x\e,lsl #\f
.endm
.macro M a,c,e
lsr x\a,x\c,#\e
.endm
.macro c a,c,e,f
extr x\a,x\c,x\e,#\f
.endm
.macro BR a,c
cmp x\a,x\c
.endm
.macro Aa a,c
adcs x\a,x\c,xzr
.endm
.macro j a,c
adc x\a,x\c,xzr
.endm
.macro m a,c,e,f
ldp x\a,x\c,[x\e],#\f
.endm
.macro BY
staddb w10,[x0]
.endm
.macro Av
m 0,1,9,16
m 2,3,9,16
m 4,5,9,16
m 6,7,9,16
BY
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
.macro q a,c,e,f
csel x\a,x\c,x\e,\f
.endm
.macro h a,c
cmp x\a,#\c
.endm
.macro d a,c,e
orr x\a,x\c,x\e
.endm
.macro A4 a,c
clz x\a,x\c
.endm
.macro AM a,c
sbcs x\a,x\c,xzr
.endm
.macro BW
H 19,20,16
H 21,22,32
.endm
.macro DH
BW
H 23,24,48
H 25,26,64
.endm
.macro BO
DH
H 27,28,80
.endm
.macro Ac
AB 29,30,96
BO
.endm
.macro Ch
I 27,28,80
I 25,26,64
I 23,24,48
I 21,22,32
.endm
.macro BJ
Ch
I 19,20,16
.endm
.macro AL
BJ
A7 29,30,96
.endm
.macro F a,c
mov x\a,#\c
.endm
.macro Ai a,c,e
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
.macro o a,c
A2 \a,\c,26,16
.endm
.macro AN a
adc x\a,xzr,xzr
.endm
.macro gq a,c,e,f
Ai \a,\c,\e
V \f,\c,\e
.endm
.macro A6 a,c,e,f
A4 \a,\c
F \e,\f
Z \a,\e,\a
.endm
.macro Cn
H 23,24,32
H 25,26,48
H 27,28,64
H 29,30,80
.endm
.macro A9 a,c,e,f
J \a,\a,\c
J \e,\e,\f
.endm
.macro AG
U 30,30,1
.endm
.macro Ag a,c,e,f,g
Aa \a,\a
Aa \c,\c
j \e,\e
o \f,\g
.endm
.macro Y a,c
gq 10,\a,\c,11
.endm
.macro Bt
C 0,16,14
cmp x16,#0
q 16,0,16,lt
P 16,13,8
U 12,12,1
.endm
.macro Bz
AF 16,104
O 20,21,16,0
O 22,23,16,16
O 24,25,16,32
.endm
.macro BH a
add sp,sp,\a
.endm
.macro AK a,c
asr \a,\c,#32
.endm
.macro BN a
sub sp,sp,\a
.endm
.macro CX
d 13,13,14
d 15,15,16
d 13,13,15
.endm
.macro C0
s 13,5,25
s 14,6,26
s 15,7,27
s 16,8,28
CX
.endm
.macro Ar
j 13,11
Q 6,6,12
j 12,13
.endm
.macro AY
l 3,0,1,2
Ai 1,1,3
.endm
.macro C1
s 11,5,25
s 12,6,26
s 13,7,27
d 11,11,12
d 11,11,13
.endm
.macro At
F 14,63
Z 14,14,9
.endm
.macro BI
j 13,11
Q 7,7,12
j 12,13
.endm
.macro Au
Q 5,5,10
j 12,11
.endm
.macro Am
B 5,6,19,0
.endm
.macro Bg
B 5,6,21,0
.endm
.macro Bw
Q 5,6,10
j 13,11
Q 5,5,12
j 12,13
.endm
.macro CA
Q 10,10,10
J 11,11,11
J 12,12,12
.endm
.macro Bu
G 0,19,0
bl _w23_mont_inv64_asm
A 22,0
Am
.endm
.macro Bh
A 0,21
A 1,21
A 2,21
A 3,19
A 4,22
.endm
.macro A5 a,c
mul x27,x\a,x\c
V 28,\a,\c
Q 22,22,27
adc x23,x23,x28
.endm
.macro Bp
J 4,4,12
J 5,5,13
J 6,6,14
.endm
.macro Qd
Q 0,0,8
J 1,1,9
J 2,2,10
J 3,3,11
.endm
.macro E8
R 0,9
.endm
.macro E9
B 0,1,9,0
B 2,3,9,16
B 4,5,9,32
B 6,7,9,48
.endm
.macro Ak a,c,e,f,g,i
M 3,16,\f
c 3,3,11,\e
c 3,3,10,\c
c 3,3,28,\a
AD 9,23,3
\i
br x0
.endm
.macro AQ a,c,e,f,g,i,j
I 2,4,\a
C 24,24,2
C 25,25,4
Ak \c,\e,\f,\g,\i,\j
.endm
.macro p a,c
B 4,5,0,\a
H 4,5,\c
.endm
.macro a a,c,e,f,g,i
K \a
cbz x2,.L_\a\()_r
BN #320
H 29,30,0
BO
H 1,2,96
B 4,5,0,216
H 4,5,112
G 4,0,232
ldr w5,[x0,#0]
lsl x5,x5,#32
H 4,5,128
ldp w4,w5,[x0,#8]
lsl x4,x4,#32
lsl x5,x5,#32
H 4,5,144
B 4,5,0,256
H 4,5,160
B 4,5,0,240
H 4,5,176
B 26,27,0,64
B 13,17,0,80
B 19,21,0,96
p 112,224
p 128,240
p 144,256
p 160,272
p 176,288
G 23,0,192
p 200,304
B 22,30,0,16
W 20,22,0xffffffff00000000
W 12,30,0xffffffff00000000
adr x29,.L_\a\()_m
b .L_\a\()_p
.L_\a\()_u:
I 1,2,96
U 2,2,1
b.eq .L_\a\()_t
E 1,1,88
H 1,2,96
.L_\a\()_p:
G 3,1,8
tbnz x3,#63,.L_\a\()_u
B 16,14,1,16
B 15,8,1,32
h 15,0
b.le .L_\a\()_u
e 16,3,16
b.lt .L_\a\()_u
B 10,11,1,48
B 24,25,1,64
I 4,5,112
I 6,9,128
AK x0,x8
l 10,4,0,10
AK x1,x10
l 11,5,0,11
l 11,6,1,11
AK x2,x11
I 4,5,160
I 6,7,176
S 24,0,4,24
S 25,0,5,25
S 24,1,6,24
S 25,1,7,25
I 4,5,304
S 24,2,4,24
S 25,2,5,25
I 4,5,144
c 28,8,9,32
c 10,10,4,32
c 11,11,5,32
Ak \c,\e,\f,\g,0,\i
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
Ak \c,\e,\f,\g,0,\i
.L_\a\()_001:
C 24,24,13
C 25,25,17
Ak \c,\e,\f,\g,16,\i
.L_\a\()_01:
AZ 11,11,30,32
b.cs .L_\a\()_011
C 24,24,19
C 25,25,21
Ak \c,\e,\f,\g,32,\i
.L_\a\()_011:
AQ 224,\c,\e,\f,\g,48,\i
.L_\a\()_1:
AZ 10,10,22,32
b.cs .L_\a\()_11
Q 11,11,20
b.cs .L_\a\()_101
AQ 240,\c,\e,\f,\g,64,\i
.L_\a\()_101:
AQ 256,\c,\e,\f,\g,80,\i
.L_\a\()_11:
Q 11,11,12
b.cs .L_\a\()_111
AQ 272,\c,\e,\f,\g,96,\i
.L_\a\()_111:
AQ 288,\c,\e,\f,\g,112,\i
.L_\a\()_t:
BJ
I 29,30,0
BH #320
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
.macro Bn a,c,e,f,g,i
H 19,20,\a
H 21,22,\c
H 23,24,\e
H 25,26,\f
H 27,28,\g
H 29,30,\i
.endm
.macro Bo a,c,e,f,g,i
I 19,20,\a
I 21,22,\c
I 23,24,\e
I 25,26,\f
I 27,28,\g
I 29,30,\i
.endm
.macro CI
A 26,0
A 30,1
A 27,2
A 28,3
A 29,4
.endm
.macro AO
BN #160
Bn 64,80,96,112,128,144
CI
.endm
.macro AV a
Bo 64,80,96,112,128,144
BH #160
\a:
ret
.endm
.macro BA
BN #128
Bn 32,48,64,80,96,112
CI
A 20,5
g 19
.endm
.macro AU
R 8,17
Qd
.endm
.macro Dh
AU
adc x4,x4,x12
.endm
.macro Di
AU
J 4,4,12
adc x5,x5,x13
.endm
.macro Ce
AU
J 4,4,12
J 5,5,13
adc x6,x6,x14
.endm
.macro Ae
AU
Bp
adc x7,x7,x15
.endm
.macro C3
AU
Bp
J 7,7,15
.endm
.macro Af
C3
G 8,17,64
adc x22,x22,x8
.endm
.macro Ad
C3
B 8,9,17,64
J 22,22,8
adc x23,x23,x9
.endm
.macro gp
e 0,0,8
N 1,1,9
N 2,2,10
N 3,3,11
.endm
.macro AR a
E 25,25,32
M 25,25,56
E 17,28,128
T 17,17,25,\a
R 8,17
gp
.endm
.macro Qh
AR 6
sbc x4,x4,x12
.endm
.macro gn
AR 6
N 4,4,12
sbc x5,x5,x13
.endm
.macro go
AR 6
N 4,4,12
N 5,5,13
sbc x6,x6,x14
.endm
.macro Br
N 4,4,12
N 5,5,13
N 6,6,14
.endm
.macro Dy
AR 6
Br
sbc x7,x7,x15
.endm
.macro C2
AR 7
Br
N 7,7,15
.endm
.macro u a,c
lsl \a,\a,x22
lsr x16,\c,x15
orr \a,\a,x16
.endm
.macro Aw a
M 21,19,6
T 21,26,21,3
W 22,19,63
g 23
D 22,\a
F 15,64
Z 15,15,22
.endm
.macro Aq
B 8,9,21,0
B 10,11,21,16
B 12,13,21,32
.endm
.macro Ap
Q 8,8,0
J 9,9,1
J 10,10,2
J 11,11,3
J 12,12,4
.endm
.macro B8
O 8,9,21,0
O 10,11,21,16
O 12,13,21,32
.endm
.macro As a,c,e,f
\a:
ldr x16,[x17]
B7 16,16,1
P 16,17,8
b.cs \a
\c:
C 19,19,20
U 30,30,1
L \e
Bo 32,48,64,80,96,112
BH #128
\f:
ret
.endm
.macro BC
g 19
g 20
g 21
.endm
.macro Ao
Q 0,0,19
J 1,1,20
J 2,2,21
.endm
.macro Cm
A 19,3
A 20,4
A 21,5
.endm
.macro Al
u x4,x3
u x3,x2
u x2,x1
u x1,x0
lsl x0,x0,x22
.endm
.macro DU a
.p2align 4
.globl \a
.globl _\a
\a:
_\a:
.endm
.macro y a,c,e,f,g,i,j,k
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
.macro C8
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
.macro B1
E 17,17,64
.endm
.macro BK
R 0,17
B1
.endm
.macro C5
BK
C8
AS x10,x8,x5,x6,x14,x0,x1
Z 8,9,10
C 9,9,10
y x8,x8,x9,x14,x15,x0,x1,x2
.endm
.macro C9
BK
C8
y x8,x8,x8,x14,x15,x0,x1,x2
y x9,x9,x9,x14,x15,x0,x1,x2
BK
AS x10,x9,x0,x1,x14,x10,x11
Z 10,8,10
AS x11,x9,x2,x3,x14,x0,x1
Z 11,8,11
Cg
AS x11,x9,x4,x5,x14,x0,x1
Z 11,8,11
AS x0,x9,x6,x7,x14,x1,x2
Z 0,8,0
y x11,x11,x0,x14,x15,x1,x2,x3
Cg
.endm
.macro C6
AB 19,20,192
H 21,22,16
Cn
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
.macro DA
I 29,30,80
I 27,28,64
.endm
.macro CY
I 25,26,48
I 23,24,32
I 21,22,16
.endm
.macro Cf
DA
CY
A7 19,20,192
ret
.endm
.macro C4
Q 20,20,0
J 21,21,1
J 22,22,2
J 23,23,3
J 24,24,4
J 25,25,5
.endm
.macro EF
C4
J 26,26,6
adc x27,x27,x7
.endm
.macro EE
C4
adc x26,x26,x6
.endm
.macro Bs a,c,e,f,g,i,j
subs \a,x20,x0
sbcs \c,x21,x1
sbcs \e,x22,x2
sbcs \f,x23,x3
sbcs \g,x24,x4
sbcs \i,x25,x5
sbcs \j,x26,x6
.endm
.macro C7
q 20,8,20,hs
q 21,9,21,hs
q 22,10,22,hs
q 23,11,23,hs
q 24,12,24,hs
q 25,13,25,hs
q 26,14,26,hs
.endm
.macro CP
m 10,11,16,16
T 8,10,8,6
.endm
.macro Bv a,c,e,f,g
AF 17,96
add x13,sp,#112
E 16,17,16
AA 12,13,8
W 8,12,\c
M 9,12,\a
CP
R 20,8
T 9,11,9,6
R 0,9
\e
F 15,\g
\f:
AA 12,13,8
W 8,12,\c
M 9,12,\a
CP
R 0,8
\e
T 9,11,9,6
R 0,9
\e
U 15,15,1
L \f
ldp x16,x19,[x17]
.endm
.macro CH
AO
stp xzr,xzr,[sp,#0]
stp xzr,xzr,[sp,#16]
.endm
.macro CB
T 8,19,8,6
R 0,8
Bs x20,x21,x22,x23,x24,x25,x26
.endm
.macro CF
E 19,19,64
R 0,19
Bs x8,x9,x10,x11,x12,x13,x14
.endm
K _w23_cof_gap_filter_asm
i 3,.Lv
i 2,.Lt
i 1,.Lr
F 0,0
ret
.Lr:
h 1,4
X .Li
b.hi .Ls
D 0,.Li
.Ls:
F 4,1
lsl x4,x4,#59
BR 1,4
X .L2
b.hi .Le
D 0,.L2
.Le:
F 0,2
ret
.Lt:
h 2,16
X .Le
b.hi .Lu
d 4,1,0
D 4,.Le
.Lu:
F 4,1
lsl x4,x4,#56
BR 2,4
X .L2
F 0,3
ret
.Lv:
h 3,1024
X .Lw
b.hi .L2
d 4,2,1
d 4,4,0
i 4,.L2
.Lw:
F 0,3
ret
.Li:
F 0,0
ret
.L2:
F 0,1
ret
K _w23_mont_inv64_asm
A 1,0
F 2,2
AY
AY
AY
AY
AY
neg x0,x1
ret
K _w23_mont_mul3_asm
Ac
B 19,20,2,0
G 21,2,16
B 22,23,3,0
G 24,3,16
Cj
F 25,0
.Lx:
AD 9,1,25
Y 9,19
Au
Y 9,20
Q 6,6,10
Ar
Y 9,21
Q 7,7,10
BI
Q 8,8,12
AN 26
Ai 9,5,4
Y 9,22
Au
Y 9,23
Bw
Y 9,24
Q 6,7,10
Ar
Q 7,8,12
j 8,26
E 25,25,1
h 25,3
X .Lx
e 10,5,22
N 11,6,23
N 12,7,24
AM 13,8
X .Ly
A 5,10
A 6,11
A 7,12
.Ly:
O 5,6,0,0
t 7,0,16
AL
ret
K _w23_mont_mul4_asm
AB 29,30,112
BO
H 0,1,96
B 19,20,2,0
B 21,22,2,16
B 23,24,3,0
B 25,26,3,16
Cj
F 9,0
F 27,0
.Lz:
AF 0,104
AD 14,0,27
Y 14,19
Au
Y 14,20
Q 6,6,10
Ar
Y 14,21
Q 7,7,10
BI
Y 14,22
Q 8,8,10
j 13,11
Q 8,8,12
j 12,13
Q 9,9,12
AN 28
Ai 14,5,4
Y 14,23
Au
Y 14,24
Bw
Y 14,25
Q 6,7,10
Ar
Y 14,26
Q 7,8,10
BI
Q 8,9,12
j 9,28
E 27,27,1
h 27,4
X .Lz
e 10,5,23
N 11,6,24
N 12,7,25
N 13,8,26
AM 14,9
X .LA
A 5,10
A 6,11
A 7,12
A 8,13
.LA:
AF 0,96
O 5,6,0,0
O 7,8,0,16
BJ
A7 29,30,112
ret
K _w23_mr3_base2_asm
.macro Ca
Ac
A 19,0
A 21,1
E 20,21,64
Am
.endm
Ca
G 7,19,16
F 10,0
F 11,0
F 12,0
F 13,1
i 7,.L8
i 6,.L7
A4 8,5
.macro BZ
F 9,63
Z 9,9,8
.endm
BZ
lsl x10,x13,x9
E 8,8,129
b .L1
.L7:
A4 8,6
BZ
lsl x11,x13,x9
E 8,8,65
b .L1
.L8:
A4 8,7
BZ
lsl x12,x13,x9
E 8,8,1
.L1:
CA
AN 13
e 14,10,5
N 15,11,6
N 16,12,7
AM 17,13
X .L9
A 10,14
A 11,15
A 12,16
.L9:
n 8,1,.L1
O 10,11,20,0
t 12,20,16
Bu
G 7,19,16
sub x5,x5,#1
F 23,0
.LB:
tbnz x5,#0,.LC
c 5,6,5,1
c 6,7,6,1
M 7,7,1
E 23,23,1
b .LB
.LC:
O 5,6,21,32
t 7,21,48
i 7,.LE
i 6,.LD
A6 24,5,8,63
b .Lj
.LD:
A6 24,6,8,127
b .Lj
.LE:
A6 24,7,8,191
.Lj:
B 5,6,20,0
G 7,20,16
.macro B5
O 5,6,21,0
.endm
B5
t 7,21,16
.LF:
.macro CQ
Bh
bl _w23_mont_mul3_asm
.endm
CQ
M 8,24,6
G 9,21,32
h 8,1
L .LG
G 9,21,40
b .Lk
.LG:
h 8,2
L .Lk
G 9,21,48
.Lk:
.macro CR
W 10,24,63
lsr x9,x9,x10
.endm
CR
tbz x9,#0,.LI
Bd
Ck
AN 8
B 9,10,19,0
G 11,19,16
e 12,5,9
N 13,6,10
N 14,7,11
AM 15,8
X .LH
A 5,12
A 6,13
A 7,14
.LH:
B5
t 7,21,16
.LI:
U 24,24,1
b.ge .LF
Am
G 7,19,16
B 8,9,20,0
G 10,20,16
e 25,5,8
N 26,6,9
sbc x27,x7,x10
Bd
s 11,5,8
s 12,6,9
s 13,7,10
d 11,11,12
d 11,11,13
D 11,.Lf
C1
D 11,.Lf
U 23,23,1
b.le .LK
.LJ:
CQ
Bd
C1
D 11,.Lf
U 23,23,1
b.gt .LJ
.LK:
F 0,0
b .LL
.Lf:
F 0,1
.LL:
AL
ret
K _w23_mr4_base2_asm
Ca
B 7,8,19,16
F 10,0
F 11,0
F 12,0
F 13,0
F 15,1
i 8,.Lc
i 7,.Lb
i 6,.La
A4 9,5
At
lsl x10,x15,x14
E 9,9,193
b .L0
.La:
A4 9,6
At
lsl x11,x15,x14
E 9,9,129
b .L0
.Lb:
A4 9,7
At
lsl x12,x15,x14
E 9,9,65
b .L0
.Lc:
A4 9,8
At
lsl x13,x15,x14
E 9,9,1
.L0:
CA
J 13,13,13
AN 14
e 15,10,5
N 16,11,6
N 17,12,7
N 23,13,8
AM 24,14
X .Ld
A 10,15
A 11,16
A 12,17
A 13,23
.Ld:
n 9,1,.L0
O 10,11,20,0
O 12,13,20,16
Bu
B 7,8,19,16
sub x5,x5,#1
F 23,0
.LM:
tbnz x5,#0,.LN
c 5,6,5,1
c 6,7,6,1
c 7,8,7,1
M 8,8,1
E 23,23,1
b .LM
.LN:
O 5,6,21,32
O 7,8,21,48
i 8,.LQ
i 7,.LP
i 6,.LO
A6 24,5,9,63
b .Lg
.LO:
A6 24,6,9,127
b .Lg
.LP:
A6 24,7,9,191
b .Lg
.LQ:
A6 24,8,9,255
.Lg:
B 5,6,20,0
B 7,8,20,16
B5
O 7,8,21,16
.LR:
.macro CS
Bh
bl _w23_mont_mul4_asm
.endm
CS
M 8,24,6
E 9,21,32
AD 9,9,8
CR
tbz x9,#0,.LT
.macro BT
Bg
B 7,8,21,16
.endm
BT
Ck
J 8,8,8
AN 9
B 10,11,19,0
B 12,13,19,16
e 14,5,10
N 15,6,11
N 16,7,12
N 17,8,13
AM 9,9
X .LS
A 5,14
A 6,15
A 7,16
A 8,17
.LS:
B5
O 7,8,21,16
.LT:
U 24,24,1
b.ge .LR
Am
B 7,8,19,16
B 9,10,20,0
B 11,12,20,16
e 25,5,9
N 26,6,10
N 27,7,11
sbc x28,x8,x12
BT
s 13,5,9
s 14,6,10
s 15,7,11
s 16,8,12
CX
D 13,.Lh
C0
D 13,.Lh
U 23,23,1
b.le .LV
.LU:
CS
BT
C0
D 13,.Lh
U 23,23,1
b.gt .LU
.LV:
F 0,0
b .LW
.Lh:
F 0,1
.LW:
AL
ret
K w23_d5_strip68_u472_asm
D 0,.Lo
D 1,.Lo
D 2,.Lo
D 3,.Lo
Ac
A 19,0
A 20,1
A 21,2
A 24,3
A 25,4
F 26,0
R 0,19
.p2align 4
.Lk8:
R 8,20
E 20,20,64
A 22,0
F 23,0
A5 1,9
A5 2,10
A5 3,11
A5 4,12
A5 5,13
A5 6,14
A5 7,15
A 29,8
R 8,21
E 21,21,64
udiv x27,x23,x29
l 23,27,29,23
c 27,23,22,57
V 27,27,8
lsl x27,x27,#1
l 22,27,29,22
udiv x27,x22,x29
l 22,27,29,22
udiv x27,x22,x9
l 28,27,9,22
D 28,.Lk5
.Lk3:
udiv x27,x22,x11
l 28,27,11,22
D 28,.Lk6
.Lk4:
D 13,.LX
udiv x27,x22,x13
l 28,27,13,22
D 28,.Lk7
.LX:
n 24,1,.Lk8
A 0,26
AL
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
F 0,0
ret
Bm ls64,E8
Bm nols64,E9
DU w27_norm_g_split_ls64_asm
C6
F 12,9
.L09:
ldp x14,x15,[x17]
G 11,17,16
B1
C5
A 16,8
.rept 5
C5
y x16,x16,x8,x14,x15,x0,x1,x2
.endr
y x16,x16,x11,x14,x15,x0,x1,x2
Bt
L .L09
Bv 27,0x7ffffff,EF,.L21,8
V 8,27,16
CB
N 27,27,7
CF
N 15,27,7
C7
q 27,15,27,hs
Bz
O 26,27,16,48
Cf
DU w27_norm_f_ls64_asm
C6
F 12,7
.L0a:
ldp x14,x15,[x17]
G 7,17,16
Be 7,184
B1
C9
A 16,10
.rept 5
C9
y x16,x16,x10,x14,x15,x0,x1,x2
.endr
AF 7,184
y x16,x16,x7,x14,x15,x0,x1,x2
Bt
L .L0a
Bv 28,0xfffffff,EE,.L22,6
V 8,26,16
CB
CF
C7
Bz
t 26,16,48
Cf
.macro CC s
.globl \s
.globl _\s
\s:
_\s:
.endm
.macro CJ s
.endm
.macro Eg
st64b x0,[x17]
B1
.endm
.macro Eh
O 6,7,17,48
O 4,5,17,32
O 2,3,17,16
A2 0,1,17,64
.endm
.macro BL
E 2,2,1
Z 7,7,12
Z 4,4,12
C 5,5,21
C 6,6,22
e 3,3,20
C 20,20,8
.endm
.macro CK
B 7,4,25,56
G 12,25,80
B 5,6,25,88
B 21,22,25,104
.endm
.macro CT
Z 14,7,13
AK x0,x14
C 15,4,13
cmp x0,x15,asr #32
.endm
.macro BU
A 25,0
A 26,1
.endm
.macro CG s,m
CC \s
cbz x1,.L_\s\()_z
AB 29,30,80
BW
H 25,26,48
H 27,28,64
BU
A 27,2
A 17,3
A 28,3
.L_\s\()_o:
B 2,19,25,8
h 19,0
b.lt .L_\s\()_s
B 3,20,25,24
B 8,9,25,40
h 8,0
b.le .L_\s\()_s
e 3,19,3
b.lt .L_\s\()_r
CK
V 0,19,9
cmp x0,#1024,lsl #12
b.hs .L_\s\()_c
add x0,x19,#2048,lsl #12
tst x0,#-0x4000000000
b.ne .L_\s\()_c
.p2align 4
.L_\s\()_m:
V 13,3,9
AD 13,27,13
CT
b.gt .L_\s\()_mn
AK x1,x15
\m
.L_\s\()_mn:
BL
b.ge .L_\s\()_m
.L_\s\()_s:
E 25,25,120
U 26,26,1
b.ne .L_\s\()_o
Z 0,17,28
M 0,0,6
I 27,28,64
I 25,26,48
I 21,22,32
I 19,20,16
A7 29,30,80
ret
.L_\s\()_c:
BR 3,19
q 16,19,3,gt
V 13,16,9
cmp x13,#1024,lsl #12
b.lo .L_\s\()_ci
M 13,13,6
AD 13,27,13
lsl x13,x13,#3
b .L_\s\()_ck
.L_\s\()_ci:
AD 13,27,13
.L_\s\()_ck:
CT
b.gt .L_\s\()_cn
AK x1,x15
A 10,3
A 3,16
\m
A 3,10
.L_\s\()_cn:
BL
b.ge .L_\s\()_c
b .L_\s\()_s
.L_\s\()_r:
h 20,0
b.ge .L_\s\()_s
CK
.L_\s\()_rl:
BL
b.ge .L_\s\()_c
h 20,0
b.lt .L_\s\()_rl
b .L_\s\()_s
.L_\s\()_z:
F 0,0
ret
CJ \s
.endm
CG w28_upper_lut22_batch_ls64,Eg
CG w28_upper_lut22_batch_nols64,Eh
CC w28_e8_owner_drain_nols64
D 1,.LZ
Ci
M 11,12,11
D 11,.L28d8
.L28d64:
.rept 256
Av
.endr
v 1
L .L28d64
.L28d8:
k 11,12,3,8
D 11,.Ll
.Ln:
Av
v 1
L .Ln
.Ll:
W 11,12,7
D 11,.LZ
.Lp:
AA 0,9,8
BY
v 1
L .Lp
.LZ:
ret
CJ w28_e8_owner_drain_nols64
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
.macro A0 a
B 8,9,28,0
\a x8
\a x9
A2 8,9,28,16
.endm
.macro Qa
AB 29,30,96
BW
H 23,24,48
H 25,26,64
H 27,28,80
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
.macro Qb
Ch
I 19,20,16
A7 29,30,96
ret
.endm
.macro Qc
E 19,19,8
E 20,20,8
E 21,21,8
E 22,22,8
E 23,23,8
E 24,24,8
E 25,25,8
E 26,26,8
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
Qa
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
A0 \e
A0 \e
A0 \e
A0 \e
A0 \e
A0 \e
A0 \e
A0 \e
n 16,1,.L\p\()2
.L\p\()3:
k 16,30,1,3
D 16,.L\p\()4
.L\p\()a:
A0 \e
n 16,1,.L\p\()a
.L\p\()4:
Qc
n 17,1,.L\p\()1
.L\p\()5:
W 17,27,7
D 17,.L\p\()6
.L\p\()b:
A 28,29
bic x16,x30,#1
.L\p\()c:
ldr x8,[x28]
\g 19
P 8,28,8
n 16,1,.L\p\()c
E 19,19,1
n 17,1,.L\p\()b
.L\p\()6:
W 16,30,1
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
E 15,15,1
n 17,1,.L\p\()d
P 8,28,8
.L\p\()8:
Qb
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
v 32
X .L9W
.p2align 4
.L9X:
.macro CU
m 0,1,9,16
A2 0,1,10,16
stp x1,x0,[x12,#-16]!
.endm
.rept 16
CU
.endr
v 32
b.hs .L9X
.L9W:
B7 11,11,32
f .Lm
v 2
X .L9Y
.L9Z:
CU
v 2
b.hs .L9Z
.L9Y:
B7 11,11,2
f .Lm
AA 0,9,8
P 0,10,8
str x0,[x12,#-8]!
.Lm:
ret
BB w28_s4_owner_drain_nols64
D 0,.Lq
D 1,.Lq
Ci
M 11,12,9
D 11,.L9a
.p2align 4
.L9b:
.rept 64
Av
.endr
v 1
L .L9b
.L9a:
k 11,12,3,6
D 11,.L9c
.L9d:
Av
v 1
L .L9d
.L9c:
W 11,12,7
D 11,.Lq
.L9e:
AA 0,9,8
BY
v 1
L .L9e
.Lq:
ret
.macro A8
T 17,17,15,6
.endm
.macro BV
AA 16,27,8
k 15,16,0,48
.endm
.macro Ay
BV
G 17,29,0
A8
R 0,17
G 15,28,0
V 25,16,15
M 24,16,48
.endm
.macro Ab
C 25,25,13
.endm
.macro Az
V 13,16,15
Ab
.endm
.macro BP a,b,c,d,e,f
m 16,7,27,16
B 15,14,28,\b
Az
V 13,7,14
Ab
M 15,16,48
orr x24,x24,x15,lsl #\e
k 15,16,0,48
G 17,29,\c
A8
\a
M 15,7,48
orr x24,x24,x15,lsl #\f
k 15,7,0,48
G 17,29,\d
A8
\a
.endm
.macro BQ a,b,c,d,e
m 16,7,27,16
B 15,14,28,\b
Az
V 13,7,14
Ab
M 24,16,48
k 15,16,0,48
G 17,29,\c
A8
\a
M 15,7,48
orr x24,x24,x15,lsl #\e
k 15,7,0,48
G 17,29,\d
A8
\a
.endm
.macro BX
V 15,16,15
C 25,25,15
.endm
.macro A1 a,b,c,d
BV
G 17,29,\c
A8
\a
G 15,28,\b
BX
M 15,16,48
orr x24,x24,x15,lsl #\d
.endm
.macro H3B a,b,c
BV
G 17,29,\c
A8
\a
G 15,28,\b
BX
M 24,16,48
.endm
.macro r a,b
G 17,29,\b
T 17,17,24,6
\a
.endm
.macro CL
Ay
BP Dh,8,8,16,12,24
r Dh,40
BQ Dh,24,24,32,12
r Dh,48
Qh
.endm
.macro CM
Ay
BP Di,8,8,16,12,24
r Di,48
BQ Di,24,24,32,12
A1 Di,40,40,24
r Di,56
gn
.endm
.macro CO
Ay
BP Ce,8,8,16,12,24
A1 Ce,24,24,36
r Ce,56
BQ Ce,32,32,40,12
A1 Ce,48,48,24
r Ce,64
go
.endm
.macro CD
Ay
A1 Ae,8,8,12
A1 Ae,16,16,24
A1 Ae,24,24,36
r Ae,64
H3B Ae,32,32
A1 Ae,40,40,12
A1 Ae,48,48,24
A1 Ae,56,56,36
r Ae,72
Dy
.endm
.macro BE
k 15,16,0,47
T 17,17,15,7
.endm
.macro CV
V 13,20,14
Ab
M 19,16,47
M 15,20,47
.endm
.macro BS
m 16,20,27,16
.endm
.macro CE a,b
BS
B 15,14,28,0
V 25,16,15
CV
orr x19,x19,x15,lsl #\b
B 17,21,29,0
BE
R 0,17
.endm
.macro BF
k 15,20,0,47
T 17,21,15,7
.endm
.macro gu a,b,c,d,e
BS
B 15,14,28,\b
Az
V 13,20,14
Ab
M 15,16,47
orr x19,x19,x15,lsl #\d
M 15,20,47
orr x19,x19,x15,lsl #\e
B 17,21,29,\c
BE
\a
BF
\a
.endm
.macro Ax a,b,c,d
BS
B 15,14,28,\b
Az
CV
orr x19,x19,x15,lsl #\d
B 17,21,29,\c
BE
\a
BF
\a
.endm
.macro Ah a,b,c,d
AA 16,27,8
G 15,28,\b
BX
M 15,16,47
orr x19,x19,x15,lsl #\d
G 17,29,\c
BE
\a
.endm
.macro AJ a,b
G 17,29,\b
T 17,17,19,7
\a
.endm
K _w32_crt5_priv48_u128_ls64_asm
D 1,.Ly3
AO
BC
.Ly2:
CL
Ao
Aa 3,3
j 4,4
o 0,1
A 19,2
A 20,3
A 21,4
AG
L .Ly2
o 19,20
P 21,26,8
AV .Ly3
K _w32_crt6_priv48_u192_ls64_asm
D 1,.Lya
AO
BC
.Ly9:
CM
Ao
Ag 3,4,5,0,1
Ba
AG
L .Ly9
o 19,20
P 21,26,8
AV .Lya
K _w32_crt7_priv48_u192_ls64_asm
D 1,.Lyh
AO
BC
g 22
.Lyg:
CO
Ao
J 3,3,22
Ag 4,5,6,0,1
Ba
A 22,6
AG
L .Lyg
o 19,20
o 21,22
AV .Lyh
K _w32_crt8_priv48_u192_ls64_asm
D 1,.Lyo
AO
BC
g 22
g 23
.Lyn:
CD
Ao
A9 3,22,4,23
Ag 5,6,7,0,1
Ba
A 22,6
A 23,7
AG
L .Lyn
o 19,20
o 21,22
P 23,26,8
AV .Lyo
K _w32_crt9_priv47_u256_ls64_asm
D 1,.Lyv
CH
str xzr,[sp,#32]
.Lyu:
CE Af,13
G 22,17,64
BF
Af
Ah Af,16,16,26
AJ Af,72
Ax Af,24,24,13
Ah Af,40,40,26
AJ Af,80
Ax Af,48,48,13
Ah Af,64,64,25
AJ Af,88
C2
G 8,17,64
sbc x22,x22,x8
I 8,9,0
I 10,11,16
AF 12,32
.macro Cb
Q 0,0,8
A9 1,9,2,10
A9 3,11,4,12
.endm
Cb
Aa 5,5
Ag 6,7,22,0,1
Cl
Be 22,32
AG
L .Lyu
.macro Cd
I 8,9,0
o 8,9
I 8,9,16
o 8,9
.endm
Cd
AF 8,32
P 8,26,8
AV .Lyv
K _w32_crt10_priv47_u256_ls64_asm
D 1,.Ly1
CH
stp xzr,xzr,[sp,#32]
.Ly0:
CE Ad,13
B 22,23,17,64
BF
Ad
Ah Ad,16,16,26
AJ Ad,80
Ax Ad,24,24,13
Ah Ad,40,40,26
AJ Ad,88
Ax Ad,48,48,13
gu Ad,64,64,25,37
AJ Ad,96
C2
B 8,9,17,64
N 22,22,8
sbc x23,x23,x9
I 8,9,0
I 10,11,16
I 12,13,32
Cb
J 5,5,13
Aa 6,6
Ag 7,22,23,0,1
Cl
H 22,23,32
AG
L .Ly0
Cd
I 8,9,32
o 8,9
AV .Ly1
K _w32_crt5_priv48_unalign_ls64_asm
D 1,.Ly7
BA
.Ly6:
CL
Aw .Ly8
lsr x23,x4,x15
Al
.Ly8:
Aq
Ap
J 13,13,23
B8
b.cc .Ly4
E 17,21,48
As .Ly5,.Ly4,.Ly6,.Ly7
K _w32_crt6_priv48_unalign_ls64_asm
D 1,.Lye
BA
.Lyd:
CM
Aw .Lyf
lsr x23,x5,x15
u x5,x4
Al
.Lyf:
Aq
G 14,21,48
Ap
A9 13,5,14,23
B8
t 14,21,48
b.cc .Lyb
E 17,21,56
As .Lyc,.Lyb,.Lyd,.Lye
K _w32_crt7_priv48_unalign_ls64_asm
D 1,.Lyl
BA
.Lyk:
CO
Aw .Lym
lsr x23,x6,x15
u x6,x5
u x5,x4
Al
.Lym:
Aq
B 14,15,21,48
Ap
A9 13,5,14,6
J 15,15,23
B8
O 14,15,21,48
b.cc .Lyi
E 17,21,64
As .Lyj,.Lyi,.Lyk,.Lyl
K _w32_crt8_priv48_unalign_ls64_asm
D 1,.Lys
BA
.Lyr:
CD
Aw .Lyt
lsr x23,x7,x15
u x7,x6
u x6,x5
u x5,x4
Al
.Lyt:
Aq
B 14,15,21,48
G 16,21,64
Ap
A9 13,5,14,6
A9 15,7,16,23
B8
O 14,15,21,48
t 16,21,64
b.cc .Lyp
E 17,21,72
As .Lyq,.Lyp,.Lyr,.Lys
.macro gr a,b
add x16,\b,\a,lsl #6
R 8,16
C 0,20,8
C 1,20,9
C 2,20,10
C 3,20,11
C 4,20,12
C 5,20,13
C 6,20,14
C 7,20,15
.endm
.macro AH a,b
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
AB 19,20,32
H 21,22,16
B 21,22,3,0
.p2align 4
.Lyw:
m 16,17,1,16
k 19,16,0,58
c 20,17,16,58
W 20,20,0x1fffffffffff
M 17,17,39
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
O 6,7,0,-24
t 20,0,-8
n 2,1,.Lyw
I 21,22,16
A7 19,20,32
.Lyx:
ret
K _w32_pack_priv45_u192_g8_ls64_asm
D 2,.Lyz
AB 19,20,64
H 21,22,16
H 23,24,32
H 25,26,48
BU
A 24,2
B 21,22,3,0
G 23,3,16
.p2align 4
.Lyy:
m 16,17,26,24
G 19,26,-8
k 20,16,0,57
c 16,17,16,57
W 16,16,0x1fffffffffff
gr x16,x21
c 16,19,17,38
W 16,16,0x1fffffffffff
AH x16,x22
M 16,19,19
AH x16,x23
st64b x0,[x25]
E 25,25,64
n 24,1,.Lyy
CY
A7 19,20,64
.Lyz:
ret
K _w32_pack_priv40_u256_g10_ls64_asm
D 2,.Lz1
Ac
BU
A 24,2
A 27,3
.p2align 4
.Lz0:
m 19,20,26,32
B 21,22,26,-16
k 23,19,0,56
c 19,20,19,56
W 19,19,0xffffffffff
c 20,21,20,32
W 20,20,0xffffffffff
c 28,22,21,48
W 28,28,0xffffffffff
k 21,21,8,40
M 22,22,24
B 16,17,27,0
T 16,16,19,6
R 8,16
C 0,23,8
C 1,23,9
C 2,23,10
C 3,23,11
C 4,23,12
C 5,23,13
C 6,23,14
C 7,23,15
AH x20,x17
B 16,17,27,16
AH x21,x16
AH x28,x17
G 16,27,32
AH x22,x16
A2 0,1,25,64
O 2,3,25,-48
O 4,5,25,-32
O 6,7,25,-16
B 16,17,27,40
T 16,16,19,4
B 8,9,16,0
C 0,23,8
C 1,23,9
.macro B6 a,b
T \a,\a,\b,4
B 8,9,\a,0
C 0,0,8
C 1,1,9
.endm
B6 17,20
B 16,17,27,56
B6 16,21
B6 17,28
G 16,27,72
B6 16,22
A2 0,1,25,16
n 24,1,.Lz0
AL
.Lz1:
ret
.macro W5220_H3LD_LS64
R 8,20
E 20,20,64
.endm
.macro W5220_H3LD_NOLS64
B 10,11,20,16
B 12,13,20,32
B 14,15,20,48
m 8,9,20,64
.endm
.macro z ldm
\ldm
S 16,8,23,9
Ai 1,8,16
S 2,8,23,16
C 2,2,23
l 4,8,24,11
l 5,8,25,12
l 6,8,26,13
S 7,8,27,14
S 3,8,28,15
O 2,19,21,16
O 4,5,21,32
O 6,7,21,48
t 3,21,64
A2 10,1,21,88
.endm
.macro W5220_H3K nm,ldm
K \nm
D 3,.L_\nm\()_z
Ac
A 20,1
E 21,2,8
A 22,3
B 23,24,0,0
B 25,26,0,16
B 27,28,0,32
C 19,23,23
U 22,22,8
X .L_\nm\()_t
.p2align 4
.L_\nm\()_m:
z \ldm
z \ldm
z \ldm
z \ldm
z \ldm
z \ldm
z \ldm
z \ldm
U 22,22,8
b.hs .L_\nm\()_m
.L_\nm\()_t:
B7 22,22,8
f .L_\nm\()_e
.L_\nm\()_1:
z \ldm
U 22,22,1
L .L_\nm\()_1
.L_\nm\()_e:
AL
.L_\nm\()_z:
ret
.endm
W5220_H3K w5220_h3_chord_setup_ls64_asm,W5220_H3LD_LS64
W5220_H3K w5220_h3_chord_setup_nols64_asm,W5220_H3LD_NOLS64
