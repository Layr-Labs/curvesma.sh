.arch armv8.7-a+ls64
.macro gn
A 9,0
mov w10,w2
A 12,1
.endm
.macro go
F 5,0
F 6,0
F 7,0
F 8,0
.endm
.macro gp
O 5,5,5
J 6,6,6
J 7,7,7
.endm
.macro gq a
E \a,\a,1
.endm
.macro gr a,b,c,d,e,f
Ab \a,\b,\b,\c
A7 \a,\d
Au \a,\e,\e,\f
.endm
.macro gu a,b
A5 \a,\b,8
.endm
.macro Dy
AA x10,x10,x11,x14,x15,x0,x1,x2
.endm
.text
.macro Qa a,b,c
W \a,\a,\b
L \c
.endm
.macro k a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro l a
W 11,11,\a
.endm
.macro T a,c,e
and x\a,x\c,#\e
.endm
.macro t a,c,e
ldr x\a,[x\c],#\e
.endm
.macro L a
b.ne \a
.endm
.macro f a
b.eq \a
.endm
.macro V a
b.lo \a
.endm
.macro i a,c
cbnz x\a,\c
.endm
.macro AS a,c,e,f
adds x\a,x\c,x\e,lsl #\f
.endm
.macro Q a,c
ld64b x\a,[x\c]
.endm
.macro x a,c,e
ldrsh x\a,[x\c,#\e]
.endm
.macro D a,c
cbz x\a,\c
.endm
.macro u a,c,e
stp x\a,x\c,[sp,#-\e]!
.endm
.macro AR a,c,e
ldp x\a,x\c,[sp],#\e
.endm
.macro BJ a,c,e
adds x\a,x\c,#\e
.endm
.macro C a,c,e
add x\a,x\c,x\e
.endm
.macro O a,c,e
adds x\a,x\c,x\e
.endm
.macro J a,c,e
adcs x\a,x\c,x\e
.endm
.macro X a,c,e
sub x\a,x\c,x\e
.endm
.macro e a,c,e
subs x\a,x\c,x\e
.endm
.macro N a,c,e
sbcs x\a,x\c,x\e
.endm
.macro S a,c,e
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
.macro G a,c,e
ldr x\a,[x\c,#\e]
.endm
.macro A8 a,c,e
str x\a,[x\c,#\e]
.endm
.macro B a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro P a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro y a,c
ldr x\a,[sp,#\c]
.endm
.macro AD a,c
str x\a,[sp,#\c]
.endm
.macro I a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro H a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro v a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro E a,c,e
add x\a,x\c,#\e
.endm
.macro W a,c,e
subs x\a,x\c,#\e
.endm
.macro R a,c,e,f
add x\a,x\c,x\e,lsl #\f
.endm
.macro M a,c,e
lsr x\a,x\c,#\e
.endm
.macro c a,c,e,f
extr x\a,x\c,x\e,#\f
.endm
.macro BI a,c
cmp x\a,x\c
.endm
.macro AU a,c
adcs x\a,x\c,xzr
.endm
.macro j a,c
adc x\a,x\c,xzr
.endm
.macro A1 a,c,e,f
ldp x\a,x\c,[x\e],#\f
.endm
.macro BR
staddb w10,[x0]
.endm
.macro Aq
A1 0,1,9,16
A1 2,3,9,16
A1 4,5,9,16
A1 6,7,9,16
BR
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
.macro h a,c
cmp x\a,#\c
.endm
.macro d a,c,e
orr x\a,x\c,x\e
.endm
.macro o a,c
clz x\a,x\c
.endm
.macro Ag a,c
sbcs x\a,x\c,xzr
.endm
.macro BP
H 19,20,16
H 21,22,32
.endm
.macro C8
BP
H 23,24,48
H 25,26,64
.endm
.macro BE
C8
H 27,28,80
.endm
.macro AZ
u 29,30,96
BE
.endm
.macro Qh
I 27,28,80
I 25,26,64
I 23,24,48
I 21,22,32
.endm
.macro B6
Qh
I 19,20,16
.endm
.macro AF
B6
AR 29,30,96
.endm
.macro F a,c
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
.macro Z a,c
At \a,\c,26,16
.endm
.macro z a
adc x\a,xzr,xzr
.endm
.macro Ck a,c,e,f
CJ \a,\c,\e
S \f,\c,\e
.endm
.macro AQ a,c,e,f
o \a,\c
F \e,\f
X \a,\e,\a
.endm
.macro C6
H 23,24,32
H 25,26,48
H 27,28,64
H 29,30,80
.endm
.macro q a,c,e,f
J \a,\a,\c
J \e,\e,\f
.endm
.macro A4
W 30,30,1
.endm
.macro Aa a,c,e,f,g
AU \a,\a
AU \c,\c
j \e,\e
Z \f,\g
.endm
.macro Y a,c
Ck 10,\a,\c,11
.endm
.macro BZ
C 0,16,14
cmp x16,#0
A2 16,0,16,lt
A5 16,13,8
W 12,12,1
.endm
.macro Be
y 16,104
P 20,21,16,0
P 22,23,16,16
P 24,25,16,32
.endm
.macro AH a
add sp,sp,\a
.endm
.macro A9 a,c
asr \a,\c,#32
.endm
.macro BC a
sub sp,sp,\a
.endm
.macro CT
d 13,13,14
d 15,15,16
d 13,13,15
.endm
.macro Bg
s 13,5,25
s 14,6,26
s 15,7,27
s 16,8,28
CT
.endm
.macro Am
j 13,11
O 6,6,12
j 12,13
.endm
.macro AN
A0 3,0,1,2
CJ 1,1,3
.endm
.macro Bh
s 11,5,25
s 12,6,26
s 13,7,27
d 11,11,12
d 11,11,13
.endm
.macro Ao
F 14,63
X 14,14,9
.endm
.macro B1
j 13,11
O 7,7,12
j 12,13
.endm
.macro Ap
O 5,5,10
j 12,11
.endm
.macro Ah
B 5,6,19,0
.endm
.macro BA
B 5,6,21,0
.endm
.macro Bd
O 5,6,10
j 13,11
O 5,5,12
j 12,13
.endm
.macro Bz
O 10,10,10
J 11,11,11
J 12,12,12
.endm
.macro Ba
G 0,19,0
bl _w23_mont_inv64_asm
A 22,0
Ah
.endm
.macro BT
A 0,21
A 1,21
A 2,21
A 3,19
A 4,22
.endm
.macro AO a,c
mul x27,x\a,x\c
S 28,\a,\c
O 22,22,27
adc x23,x23,x28
.endm
.macro BW
J 4,4,12
J 5,5,13
J 6,6,14
.endm
.macro Cf
O 0,0,8
J 1,1,9
J 2,2,10
J 3,3,11
.endm
.macro E8
Q 0,9
.endm
.macro E9
B 0,1,9,0
B 2,3,9,16
B 4,5,9,32
B 6,7,9,48
.endm
.macro DA a,c,e,f,g,i
M 3,16,\f
c 3,3,11,\e
c 3,3,10,\c
c 3,3,28,\a
v 9,23,3
\i
br x0
.endm
.macro AJ a,c,e,f,g,i,j
I 2,4,\a
C 24,24,2
C 25,25,4
DA \c,\e,\f,\g,\i,\j
.endm
.macro p a,c
B 4,5,0,\a
H 4,5,\c
.endm
.macro a a,c,e,f,g,i
K \a
cbz x2,.L_\a\()_r
BC #320
H 29,30,0
BE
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
T 20,22,0xffffffff00000000
T 12,30,0xffffffff00000000
adr x29,.L_\a\()_m
b .L_\a\()_p
.L_\a\()_u:
I 1,2,96
W 2,2,1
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
C 14,14,15
AS 28,28,28,32
b.cs .L_\a\()_1
AS 10,10,10,32
b.cs .L_\a\()_01
AS 11,11,11,32
b.cs .L_\a\()_001
C 24,24,26
C 25,25,27
DA \c,\e,\f,\g,0,\i
.L_\a\()_001:
C 24,24,13
C 25,25,17
DA \c,\e,\f,\g,16,\i
.L_\a\()_01:
AS 11,11,30,32
b.cs .L_\a\()_011
C 24,24,19
C 25,25,21
DA \c,\e,\f,\g,32,\i
.L_\a\()_011:
AJ 224,\c,\e,\f,\g,48,\i
.L_\a\()_1:
AS 10,10,22,32
b.cs .L_\a\()_11
O 11,11,20
b.cs .L_\a\()_101
AJ 240,\c,\e,\f,\g,64,\i
.L_\a\()_101:
AJ 256,\c,\e,\f,\g,80,\i
.L_\a\()_11:
O 11,11,12
b.cs .L_\a\()_111
AJ 272,\c,\e,\f,\g,96,\i
.L_\a\()_111:
AJ 288,\c,\e,\f,\g,112,\i
.L_\a\()_t:
B6
I 29,30,0
AH #320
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
.macro BU a,c,e,f,g,i
H 19,20,\a
H 21,22,\c
H 23,24,\e
H 25,26,\f
H 27,28,\g
H 29,30,\i
.endm
.macro BV a,c,e,f,g,i
I 19,20,\a
I 21,22,\c
I 23,24,\e
I 25,26,\f
I 27,28,\g
I 29,30,\i
.endm
.macro CD
A 26,0
A 30,1
A 27,2
A 28,3
A 29,4
.endm
.macro AG
BC #160
BU 64,80,96,112,128,144
CD
.endm
.macro AV a
BV 64,80,96,112,128,144
AH #160
\a:
ret
.endm
.macro C2
BC #128
BU 32,48,64,80,96,112
CD
A 20,5
g 19
.endm
.macro AM
Q 8,17
Cf
.endm
.macro Dh
AM
adc x4,x4,x12
.endm
.macro Di
AM
J 4,4,12
adc x5,x5,x13
.endm
.macro Ce
AM
J 4,4,12
J 5,5,13
adc x6,x6,x14
.endm
.macro Ae
AM
BW
adc x7,x7,x15
.endm
.macro Bo
AM
BW
J 7,7,15
.endm
.macro Af
Bo
G 8,17,64
adc x22,x22,x8
.endm
.macro Ad
Bo
B 8,9,17,64
J 22,22,8
adc x23,x23,x9
.endm
.macro Cj
e 0,0,8
N 1,1,9
N 2,2,10
N 3,3,11
.endm
.macro AK a
E 25,25,32
M 25,25,56
E 17,28,128
R 17,17,25,\a
Q 8,17
Cj
.endm
.macro Cg
AK 6
sbc x4,x4,x12
.endm
.macro Ch
AK 6
N 4,4,12
sbc x5,x5,x13
.endm
.macro Ci
AK 6
N 4,4,12
N 5,5,13
sbc x6,x6,x14
.endm
.macro BX
N 4,4,12
N 5,5,13
N 6,6,14
.endm
.macro C9
AK 6
BX
sbc x7,x7,x15
.endm
.macro Bn
AK 7
BX
N 7,7,15
.endm
.macro AB a,c
lsl \a,\a,x22
lsr x16,\c,x15
orr \a,\a,x16
.endm
.macro Ar a
M 21,19,6
R 21,26,21,3
T 22,19,63
g 23
D 22,\a
F 15,64
X 15,15,22
.endm
.macro Al
B 8,9,21,0
B 10,11,21,16
B 12,13,21,32
.endm
.macro Ak
O 8,8,0
J 9,9,1
J 10,10,2
J 11,11,3
J 12,12,4
.endm
.macro C1
P 8,9,21,0
P 10,11,21,16
P 12,13,21,32
.endm
.macro As a,c,e,f
\a:
ldr x16,[x17]
BJ 16,16,1
A5 16,17,8
b.cs \a
\c:
C 19,19,20
W 30,30,1
L \e
BV 32,48,64,80,96,112
AH #128
\f:
ret
.endm
.macro C3
g 19
g 20
g 21
.endm
.macro Ai
O 0,0,19
J 1,1,20
J 2,2,21
.endm
.macro B5
A 19,3
A 20,4
A 21,5
.endm
.macro Ac
AB x4,x3
AB x3,x2
AB x2,x1
AB x1,x0
lsl x0,x0,x22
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
.macro AL a,c,e,f,g,i,j
smulh \i,\c,\f
mul \j,\c,\e
msub \a,\i,\g,\j
.endm
.macro Bu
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
.macro Ax
E 17,17,64
.endm
.macro B7
Q 0,17
Ax
.endm
.macro Br
B7
Bu
AL x10,x8,x5,x6,x14,x0,x1
X 8,9,10
C 9,9,10
AA x8,x8,x9,x14,x15,x0,x1,x2
.endm
.macro Bw
B7
Bu
AA x8,x8,x8,x14,x15,x0,x1,x2
AA x9,x9,x9,x14,x15,x0,x1,x2
B7
AL x10,x9,x0,x1,x14,x10,x11
X 10,8,10
AL x11,x9,x2,x3,x14,x0,x1
X 11,8,11
Dy
AL x11,x9,x4,x5,x14,x0,x1
X 11,8,11
AL x0,x9,x6,x7,x14,x1,x2
X 0,8,0
AA x11,x11,x0,x14,x15,x1,x2,x3
Dy
.endm
.macro Bs
u 19,20,192
H 21,22,16
C6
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
.macro C7
I 29,30,80
I 27,28,64
.endm
.macro CU
I 25,26,48
I 23,24,32
I 21,22,16
.endm
.macro DH
C7
CU
AR 19,20,192
ret
.endm
.macro Bp
O 20,20,0
J 21,21,1
J 22,22,2
J 23,23,3
J 24,24,4
J 25,25,5
.endm
.macro EF
Bp
J 26,26,6
adc x27,x27,x7
.endm
.macro EE
Bp
adc x26,x26,x6
.endm
.macro BY a,c,e,f,g,i,j
subs \a,x20,x0
sbcs \c,x21,x1
sbcs \e,x22,x2
sbcs \f,x23,x3
sbcs \g,x24,x4
sbcs \i,x25,x5
sbcs \j,x26,x6
.endm
.macro Bt
A2 20,8,20,hs
A2 21,9,21,hs
A2 22,10,22,hs
A2 23,11,23,hs
A2 24,12,24,hs
A2 25,13,25,hs
A2 26,14,26,hs
.endm
.macro CL
A1 10,11,16,16
R 8,10,8,6
.endm
.macro Bv a,c,e,f,g
y 17,96
add x13,sp,#112
E 16,17,16
t 12,13,8
T 8,12,\c
M 9,12,\a
CL
Q 20,8
R 9,11,9,6
Q 0,9
\e
F 15,\g
\f:
t 12,13,8
T 8,12,\c
M 9,12,\a
CL
Q 0,8
\e
R 9,11,9,6
Q 0,9
\e
W 15,15,1
L \f
ldp x16,x19,[x17]
.endm
.macro CB
AG
stp xzr,xzr,[sp,#0]
stp xzr,xzr,[sp,#16]
.endm
.macro C0
R 8,19,8,6
Q 0,8
BY x20,x21,x22,x23,x24,x25,x26
.endm
.macro CA
E 19,19,64
Q 0,19
BY x8,x9,x10,x11,x12,x13,x14
.endm
K _w23_cof_gap_filter_asm
i 3,.Lv
i 2,.Lt
i 1,.Lr
F 0,0
ret
.Lr:
h 1,4
V .Li
b.hi .Ls
D 0,.Li
.Ls:
F 4,1
lsl x4,x4,#59
BI 1,4
V .L2
b.hi .Le
D 0,.L2
.Le:
F 0,2
ret
.Lt:
h 2,16
V .Le
b.hi .Lu
d 4,1,0
D 4,.Le
.Lu:
F 4,1
lsl x4,x4,#56
BI 2,4
V .L2
F 0,3
ret
.Lv:
h 3,1024
V .Lw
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
AN
AN
AN
AN
AN
neg x0,x1
ret
K _w23_mont_mul3_asm
AZ
B 19,20,2,0
G 21,2,16
B 22,23,3,0
G 24,3,16
go
F 25,0
.Lx:
v 9,1,25
Y 9,19
Ap
Y 9,20
O 6,6,10
Am
Y 9,21
O 7,7,10
B1
O 8,8,12
z 26
CJ 9,5,4
Y 9,22
Ap
Y 9,23
Bd
Y 9,24
O 6,7,10
Am
O 7,8,12
j 8,26
gq 25
h 25,3
V .Lx
e 10,5,22
N 11,6,23
N 12,7,24
Ag 13,8
V .Ly
A 5,10
A 6,11
A 7,12
.Ly:
P 5,6,0,0
A8 7,0,16
AF
ret
K _w23_mont_mul4_asm
u 29,30,112
BE
H 0,1,96
B 19,20,2,0
B 21,22,2,16
B 23,24,3,0
B 25,26,3,16
go
F 9,0
F 27,0
.Lz:
y 0,104
v 14,0,27
Y 14,19
Ap
Y 14,20
O 6,6,10
Am
Y 14,21
O 7,7,10
B1
Y 14,22
O 8,8,10
j 13,11
O 8,8,12
j 12,13
O 9,9,12
z 28
CJ 14,5,4
Y 14,23
Ap
Y 14,24
Bd
Y 14,25
O 6,7,10
Am
Y 14,26
O 7,8,10
B1
O 8,9,12
j 9,28
gq 27
h 27,4
V .Lz
e 10,5,23
N 11,6,24
N 12,7,25
N 13,8,26
Ag 14,9
V .LA
A 5,10
A 6,11
A 7,12
A 8,13
.LA:
y 0,96
P 5,6,0,0
P 7,8,0,16
B6
AR 29,30,112
ret
K _w23_mr3_base2_asm
.macro CV
AZ
A 19,0
A 21,1
E 20,21,64
Ah
.endm
CV
G 7,19,16
F 10,0
F 11,0
F 12,0
F 13,1
i 7,.L8
i 6,.L7
o 8,5
.macro BS
F 9,63
X 9,9,8
.endm
BS
lsl x10,x13,x9
E 8,8,129
b .L1
.L7:
o 8,6
BS
lsl x11,x13,x9
E 8,8,65
b .L1
.L8:
o 8,7
BS
lsl x12,x13,x9
gq 8
.L1:
Bz
z 13
e 14,10,5
N 15,11,6
N 16,12,7
Ag 17,13
V .L9
A 10,14
A 11,15
A 12,16
.L9:
Qa 8,1,.L1
P 10,11,20,0
A8 12,20,16
Ba
G 7,19,16
sub x5,x5,#1
F 23,0
.LB:
tbnz x5,#0,.LC
c 5,6,5,1
c 6,7,6,1
M 7,7,1
gq 23
b .LB
.LC:
P 5,6,21,32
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
B 5,6,20,0
G 7,20,16
.macro Ay
P 5,6,21,0
.endm
Ay
A8 7,21,16
.LF:
.macro CM
BT
bl _w23_mont_mul3_asm
.endm
CM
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
.macro CO
T 10,24,63
lsr x9,x9,x10
.endm
CO
tbz x9,#0,.LI
BA
G 7,21,16
gp
z 8
B 9,10,19,0
G 11,19,16
e 12,5,9
N 13,6,10
N 14,7,11
Ag 15,8
V .LH
A 5,12
A 6,13
A 7,14
.LH:
Ay
A8 7,21,16
.LI:
W 24,24,1
b.ge .LF
Ah
G 7,19,16
B 8,9,20,0
G 10,20,16
e 25,5,8
N 26,6,9
sbc x27,x7,x10
BA
G 7,21,16
s 11,5,8
s 12,6,9
s 13,7,10
d 11,11,12
d 11,11,13
D 11,.Lf
Bh
D 11,.Lf
W 23,23,1
b.le .LK
.LJ:
CM
BA
G 7,21,16
Bh
D 11,.Lf
W 23,23,1
b.gt .LJ
.LK:
F 0,0
b .LL
.Lf:
F 0,1
.LL:
AF
ret
K _w23_mr4_base2_asm
CV
B 7,8,19,16
F 10,0
F 11,0
F 12,0
F 13,0
F 15,1
i 8,.Lc
i 7,.Lb
i 6,.La
o 9,5
Ao
lsl x10,x15,x14
E 9,9,193
b .L0
.La:
o 9,6
Ao
lsl x11,x15,x14
E 9,9,129
b .L0
.Lb:
o 9,7
Ao
lsl x12,x15,x14
E 9,9,65
b .L0
.Lc:
o 9,8
Ao
lsl x13,x15,x14
gq 9
.L0:
Bz
J 13,13,13
z 14
e 15,10,5
N 16,11,6
N 17,12,7
N 23,13,8
Ag 24,14
V .Ld
A 10,15
A 11,16
A 12,17
A 13,23
.Ld:
Qa 9,1,.L0
P 10,11,20,0
P 12,13,20,16
Ba
B 7,8,19,16
sub x5,x5,#1
F 23,0
.LM:
tbnz x5,#0,.LN
c 5,6,5,1
c 6,7,6,1
c 7,8,7,1
M 8,8,1
gq 23
b .LM
.LN:
P 5,6,21,32
P 7,8,21,48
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
B 5,6,20,0
B 7,8,20,16
Ay
P 7,8,21,16
.LR:
.macro CP
BT
bl _w23_mont_mul4_asm
.endm
CP
M 8,24,6
E 9,21,32
v 9,9,8
CO
tbz x9,#0,.LT
.macro BL
BA
B 7,8,21,16
.endm
BL
gp
J 8,8,8
z 9
B 10,11,19,0
B 12,13,19,16
e 14,5,10
N 15,6,11
N 16,7,12
N 17,8,13
Ag 9,9
V .LS
A 5,14
A 6,15
A 7,16
A 8,17
.LS:
Ay
P 7,8,21,16
.LT:
W 24,24,1
b.ge .LR
Ah
B 7,8,19,16
B 9,10,20,0
B 11,12,20,16
e 25,5,9
N 26,6,10
N 27,7,11
sbc x28,x8,x12
BL
s 13,5,9
s 14,6,10
s 15,7,11
s 16,8,12
CT
D 13,.Lh
Bg
D 13,.Lh
W 23,23,1
b.le .LV
.LU:
CP
BL
Bg
D 13,.Lh
W 23,23,1
b.gt .LU
.LV:
F 0,0
b .LW
.Lh:
F 0,1
.LW:
AF
ret
K w23_d5_strip68_u472_asm
D 0,.Lo
D 1,.Lo
D 2,.Lo
D 3,.Lo
AZ
A 19,0
A 20,1
A 21,2
A 24,3
A 25,4
F 26,0
Q 0,19
.p2align 4
.Lk8:
Q 8,20
E 20,20,64
A 22,0
F 23,0
AO 1,9
AO 2,10
AO 3,11
AO 4,12
AO 5,13
AO 6,14
AO 7,15
A 29,8
Q 8,21
E 21,21,64
udiv x27,x23,x29
A0 23,27,29,23
c 27,23,22,57
S 27,27,8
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
Qa 24,1,.Lk8
A 0,26
AF
ret
.Lk5:
str x9,[x25,x26,lsl #3]
gq 26
b .Lk3
.Lk6:
str x11,[x25,x26,lsl #3]
gq 26
b .Lk4
.Lk7:
str x13,[x25,x26,lsl #3]
gq 26
b .LX
.Lo:
F 0,0
ret
Bm ls64,E8
Bm nols64,E9
DU w27_norm_g_split_ls64_asm
Bs
F 12,9
.L09:
ldp x14,x15,[x17]
G 11,17,16
Ax
Br
A 16,8
.rept 5
Br
AA x16,x16,x8,x14,x15,x0,x1,x2
.endr
AA x16,x16,x11,x14,x15,x0,x1,x2
BZ
L .L09
Bv 27,0x7ffffff,EF,.L21,8
S 8,27,16
C0
N 27,27,7
CA
N 15,27,7
Bt
A2 27,15,27,hs
Be
P 26,27,16,48
DH
DU w27_norm_f_ls64_asm
Bs
F 12,7
.L0a:
ldp x14,x15,[x17]
G 7,17,16
AD 7,184
Ax
Bw
A 16,10
.rept 5
Bw
AA x16,x16,x10,x14,x15,x0,x1,x2
.endr
y 7,184
AA x16,x16,x7,x14,x15,x0,x1,x2
BZ
L .L0a
Bv 28,0xfffffff,EE,.L22,6
S 8,26,16
C0
CA
Bt
Be
A8 26,16,48
DH
.macro CC s
.globl \s
.globl _\s
\s:
_\s:
.endm
.macro CE s
.endm
.macro Eg
st64b x0,[x17]
Ax
.endm
.macro Eh
P 6,7,17,48
P 4,5,17,32
P 2,3,17,16
At 0,1,17,64
.endm
.macro B8
E 2,2,1
X 7,7,12
X 4,4,12
C 5,5,21
C 6,6,22
e 3,3,20
C 20,20,8
.endm
.macro CF
B 7,4,25,56
G 12,25,80
B 5,6,25,88
B 21,22,25,104
.endm
.macro CQ
X 14,7,13
A9 x0,x14
C 15,4,13
cmp x0,x15,asr #32
.endm
.macro BN
A 25,0
A 26,1
.endm
.macro CG s,m
CC \s
cbz x1,.L_\s\()_z
u 29,30,80
BP
H 25,26,48
H 27,28,64
BN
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
CF
S 0,19,9
cmp x0,#1024,lsl #12
b.hs .L_\s\()_c
add x0,x19,#2048,lsl #12
tst x0,#-0x4000000000
b.ne .L_\s\()_c
.p2align 4
.L_\s\()_m:
S 13,3,9
v 13,27,13
CQ
b.gt .L_\s\()_mn
A9 x1,x15
\m
.L_\s\()_mn:
B8
b.ge .L_\s\()_m
.L_\s\()_s:
E 25,25,120
W 26,26,1
b.ne .L_\s\()_o
X 0,17,28
M 0,0,6
I 27,28,64
I 25,26,48
I 21,22,32
I 19,20,16
AR 29,30,80
ret
.L_\s\()_c:
BI 3,19
A2 16,19,3,gt
S 13,16,9
cmp x13,#1024,lsl #12
b.lo .L_\s\()_ci
M 13,13,6
v 13,27,13
lsl x13,x13,#3
b .L_\s\()_ck
.L_\s\()_ci:
v 13,27,13
.L_\s\()_ck:
CQ
b.gt .L_\s\()_cn
A9 x1,x15
A 10,3
A 3,16
\m
A 3,10
.L_\s\()_cn:
B8
b.ge .L_\s\()_c
b .L_\s\()_s
.L_\s\()_r:
h 20,0
b.ge .L_\s\()_s
CF
.L_\s\()_rl:
B8
b.ge .L_\s\()_c
h 20,0
b.lt .L_\s\()_rl
b .L_\s\()_s
.L_\s\()_z:
F 0,0
ret
CE \s
.endm
CG w28_upper_lut22_batch_ls64,Eg
CG w28_upper_lut22_batch_nols64,Eh
CC w28_e8_owner_drain_nols64
D 1,.LZ
gn
M 11,12,11
D 11,.L28d8
.L28d64:
.rept 256
Aq
.endr
l 1
L .L28d64
.L28d8:
k 11,12,3,8
D 11,.Ll
.Ln:
Aq
l 1
L .Ln
.Ll:
T 11,12,7
D 11,.LZ
.Lp:
t 0,9,8
BR
l 1
L .Lp
.LZ:
ret
CE w28_e8_owner_drain_nols64
.macro BB s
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
gu 19,1
gu 20,0
stp x0,x1,[\p,#0]
ldp x0,x1,[\p,#-16]!
gu 21,1
gu 22,0
stp x0,x1,[\p,#0]
ldp x0,x1,[\p,#-16]!
gu 23,1
gu 24,0
stp x0,x1,[\p,#0]
ldp x0,x1,[\p,#-16]!
gu 25,1
gu 26,0
stp x0,x1,[\p,#0]
.endm
.macro m a
B 8,9,28,0
\a x8
\a x9
At 8,9,28,16
.endm
.macro Ca
u 29,30,96
BP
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
.macro Cb
Qh
I 19,20,16
AR 29,30,96
ret
.endm
.macro Cd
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
A5 \r,0,8
gu 0,8
.endm
.macro Qy r
sub x8,x8,#8
ldr x0,[x8]
A5 \r,0,8
str x0,[x8]
.endm
.macro CZ s,e,g,p
BB \s
D 1,.L\p\()9
D 3,.L\p\()9
Ca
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
m \e
m \e
m \e
m \e
m \e
m \e
m \e
m \e
Qa 16,1,.L\p\()2
.L\p\()3:
k 16,30,1,3
D 16,.L\p\()4
.L\p\()a:
m \e
Qa 16,1,.L\p\()a
.L\p\()4:
Cd
Qa 17,1,.L\p\()1
.L\p\()5:
T 17,27,7
D 17,.L\p\()6
.L\p\()b:
A 28,29
bic x16,x30,#1
.L\p\()c:
ldr x8,[x28]
\g 19
A5 8,28,8
Qa 16,1,.L\p\()c
E 19,19,1
Qa 17,1,.L\p\()b
.L\p\()6:
T 16,30,1
D 16,.L\p\()8
bic x15,x30,#1
R 28,29,15,3
D 15,.L\p\()7
X 19,19,27
.L\p\()7:
ldr x8,[x28]
A 17,27
A 15,19
.L\p\()d:
\g 15
E 15,15,1
Qa 17,1,.L\p\()d
A5 8,28,8
.L\p\()8:
Cb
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
R 12,0,2,4
A 11,2
l 32
V .L9W
.p2align 4
.L9X:
.macro CR
A1 0,1,9,16
At 0,1,10,16
stp x1,x0,[x12,#-16]!
.endm
.rept 16
CR
.endr
l 32
b.hs .L9X
.L9W:
BJ 11,11,32
f .Lm
l 2
V .L9Y
.L9Z:
CR
l 2
b.hs .L9Z
.L9Y:
BJ 11,11,2
f .Lm
t 0,9,8
gu 0,10
str x0,[x12,#-8]!
.Lm:
ret
BB w28_s4_owner_drain_nols64
D 0,.Lq
D 1,.Lq
gn
M 11,12,9
D 11,.L9a
.p2align 4
.L9b:
.rept 64
Aq
.endr
l 1
L .L9b
.L9a:
k 11,12,3,6
D 11,.L9c
.L9d:
Aq
l 1
L .L9d
.L9c:
T 11,12,7
D 11,.Lq
.L9e:
t 0,9,8
BR
l 1
L .L9e
.Lq:
ret
.macro Qd
R 17,17,15,6
.endm
.macro BO
t 16,27,8
k 15,16,0,48
.endm
.macro Av
BO
G 17,29,0
Qd
Q 0,17
G 15,28,0
S 25,16,15
M 24,16,48
.endm
.macro AY
C 25,25,13
.endm
.macro Aw
S 13,16,15
AY
.endm
.macro BF a,b,c,d,e,f
A1 16,7,27,16
B 15,14,28,\b
Aw
S 13,7,14
AY
M 15,16,48
orr x24,x24,x15,lsl #\e
k 15,16,0,48
G 17,29,\c
Qd
\a
M 15,7,48
orr x24,x24,x15,lsl #\f
k 15,7,0,48
G 17,29,\d
Qd
\a
.endm
.macro BH a,b,c,d,e
A1 16,7,27,16
B 15,14,28,\b
Aw
S 13,7,14
AY
M 24,16,48
k 15,16,0,48
G 17,29,\c
Qd
\a
M 15,7,48
orr x24,x24,x15,lsl #\e
k 15,7,0,48
G 17,29,\d
Qd
\a
.endm
.macro BQ
S 15,16,15
C 25,25,15
.endm
.macro n a,b,c,d
BO
G 17,29,\c
Qd
\a
G 15,28,\b
BQ
M 15,16,48
orr x24,x24,x15,lsl #\d
.endm
.macro Cn a,b,c
BO
G 17,29,\c
Qd
\a
G 15,28,\b
BQ
M 24,16,48
.endm
.macro r a,b
G 17,29,\b
R 17,17,24,6
\a
.endm
.macro CH
Av
BF Dh,8,8,16,12,24
r Dh,40
BH Dh,24,24,32,12
r Dh,48
Cg
.endm
.macro CI
Av
BF Di,8,8,16,12,24
r Di,48
BH Di,24,24,32,12
n Di,40,40,24
r Di,56
Ch
.endm
.macro CK
Av
BF Ce,8,8,16,12,24
n Ce,24,24,36
r Ce,56
BH Ce,32,32,40,12
n Ce,48,48,24
r Ce,64
Ci
.endm
.macro C4
Av
n Ae,8,8,12
n Ae,16,16,24
n Ae,24,24,36
r Ae,64
Cn Ae,32,32
n Ae,40,40,12
n Ae,48,48,24
n Ae,56,56,36
r Ae,72
C9
.endm
.macro Qb
k 15,16,0,47
R 17,17,15,7
.endm
.macro CS
S 13,20,14
AY
M 19,16,47
M 15,20,47
.endm
.macro BK
A1 16,20,27,16
.endm
.macro C5 a,b
BK
B 15,14,28,0
S 25,16,15
CS
orr x19,x19,x15,lsl #\b
B 17,21,29,0
Qb
Q 0,17
.endm
.macro Qc
k 15,20,0,47
R 17,21,15,7
.endm
.macro Cm a,b,c,d,e
BK
B 15,14,28,\b
Aw
S 13,20,14
AY
M 15,16,47
orr x19,x19,x15,lsl #\d
M 15,20,47
orr x19,x19,x15,lsl #\e
B 17,21,29,\c
Qb
\a
Qc
\a
.endm
.macro Au a,b,c,d
BK
B 15,14,28,\b
Aw
CS
orr x19,x19,x15,lsl #\d
B 17,21,29,\c
Qb
\a
Qc
\a
.endm
.macro Ab a,b,c,d
t 16,27,8
G 15,28,\b
BQ
M 15,16,47
orr x19,x19,x15,lsl #\d
G 17,29,\c
Qb
\a
.endm
.macro A7 a,b
G 17,29,\b
R 17,17,19,7
\a
.endm
K _w32_crt5_priv48_u128_ls64_asm
D 1,.Ly3
AG
C3
.Ly2:
CH
Ai
AU 3,3
j 4,4
Z 0,1
A 19,2
A 20,3
A 21,4
A4
L .Ly2
Z 19,20
gu 21,26
AV .Ly3
K _w32_crt6_priv48_u192_ls64_asm
D 1,.Lya
AG
C3
.Ly9:
CI
Ai
Aa 3,4,5,0,1
gu 2,26
B5
A4
L .Ly9
Z 19,20
gu 21,26
AV .Lya
K _w32_crt7_priv48_u192_ls64_asm
D 1,.Lyh
AG
C3
g 22
.Lyg:
CK
Ai
J 3,3,22
Aa 4,5,6,0,1
gu 2,26
B5
A 22,6
A4
L .Lyg
Z 19,20
Z 21,22
AV .Lyh
K _w32_crt8_priv48_u192_ls64_asm
D 1,.Lyo
AG
C3
g 22
g 23
.Lyn:
C4
Ai
q 3,22,4,23
Aa 5,6,7,0,1
gu 2,26
B5
A 22,6
A 23,7
A4
L .Lyn
Z 19,20
Z 21,22
gu 23,26
AV .Lyo
K _w32_crt9_priv47_u256_ls64_asm
D 1,.Lyv
CB
str xzr,[sp,#32]
.Lyu:
C5 Af,13
G 22,17,64
Qc
Af
gr Af,16,26,72,24,13
gr Af,40,26,80,48,13
Ab Af,64,64,25
A7 Af,88
Bn
G 8,17,64
sbc x22,x22,x8
I 8,9,0
I 10,11,16
y 12,32
.macro CX
O 0,0,8
q 1,9,2,10
q 3,11,4,12
.endm
CX
AU 5,5
Aa 6,7,22,0,1
Z 2,3
H 4,5,0
H 6,7,16
AD 22,32
A4
L .Lyu
.macro CY
I 8,9,0
Z 8,9
I 8,9,16
Z 8,9
.endm
CY
y 8,32
gu 8,26
AV .Lyv
K _w32_crt10_priv47_u256_ls64_asm
D 1,.Ly1
CB
stp xzr,xzr,[sp,#32]
.Ly0:
C5 Ad,13
B 22,23,17,64
Qc
Ad
gr Ad,16,26,80,24,13
gr Ad,40,26,88,48,13
Cm Ad,64,64,25,37
A7 Ad,96
Bn
B 8,9,17,64
N 22,22,8
sbc x23,x23,x9
I 8,9,0
I 10,11,16
I 12,13,32
CX
J 5,5,13
AU 6,6
Aa 7,22,23,0,1
Z 2,3
H 4,5,0
H 6,7,16
H 22,23,32
A4
L .Ly0
CY
I 8,9,32
Z 8,9
AV .Ly1
K _w32_crt5_priv48_unalign_ls64_asm
D 1,.Ly7
C2
.Ly6:
CH
Ar .Ly8
lsr x23,x4,x15
Ac
.Ly8:
Al
Ak
J 13,13,23
C1
b.cc .Ly4
E 17,21,48
As .Ly5,.Ly4,.Ly6,.Ly7
K _w32_crt6_priv48_unalign_ls64_asm
D 1,.Lye
C2
.Lyd:
CI
Ar .Lyf
lsr x23,x5,x15
AB x5,x4
Ac
.Lyf:
Al
G 14,21,48
Ak
q 13,5,14,23
C1
A8 14,21,48
b.cc .Lyb
E 17,21,56
As .Lyc,.Lyb,.Lyd,.Lye
K _w32_crt7_priv48_unalign_ls64_asm
D 1,.Lyl
C2
.Lyk:
CK
Ar .Lym
lsr x23,x6,x15
AB x6,x5
AB x5,x4
Ac
.Lym:
Al
B 14,15,21,48
Ak
q 13,5,14,6
J 15,15,23
C1
P 14,15,21,48
b.cc .Lyi
E 17,21,64
As .Lyj,.Lyi,.Lyk,.Lyl
K _w32_crt8_priv48_unalign_ls64_asm
D 1,.Lys
C2
.Lyr:
C4
Ar .Lyt
lsr x23,x7,x15
AB x7,x6
AB x6,x5
AB x5,x4
Ac
.Lyt:
Al
B 14,15,21,48
G 16,21,64
Ak
q 13,5,14,6
q 15,7,16,23
C1
P 14,15,21,48
A8 16,21,64
b.cc .Lyp
E 17,21,72
As .Lyq,.Lyp,.Lyr,.Lys
.macro Cl a,b
add x16,\b,\a,lsl #6
Q 8,16
C 0,20,8
C 1,20,9
C 2,20,10
C 3,20,11
C 4,20,12
C 5,20,13
C 6,20,14
C 7,20,15
.endm
.macro A6 a,b
add x16,\b,\a,lsl #6
Q 8,16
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
u 19,20,32
H 21,22,16
B 21,22,3,0
.p2align 4
.Lyw:
A1 16,17,1,16
k 19,16,0,58
c 20,17,16,58
T 20,20,0x1fffffffffff
M 17,17,39
R 16,21,20,6
Q 8,16
C 4,19,8
C 5,19,9
C 6,19,10
C 7,19,11
C 20,19,12
R 16,22,17,6
Q 8,16
C 4,4,8
C 5,5,9
C 6,6,10
C 7,7,11
C 20,20,12
At 4,5,0,40
P 6,7,0,-24
A8 20,0,-8
Qa 2,1,.Lyw
I 21,22,16
AR 19,20,32
.Lyx:
ret
K _w32_pack_priv45_u192_g8_ls64_asm
D 2,.Lyz
u 19,20,64
H 21,22,16
H 23,24,32
H 25,26,48
BN
A 24,2
B 21,22,3,0
G 23,3,16
.p2align 4
.Lyy:
A1 16,17,26,24
G 19,26,-8
k 20,16,0,57
c 16,17,16,57
T 16,16,0x1fffffffffff
Cl x16,x21
c 16,19,17,38
T 16,16,0x1fffffffffff
A6 x16,x22
M 16,19,19
A6 x16,x23
st64b x0,[x25]
E 25,25,64
Qa 24,1,.Lyy
CU
AR 19,20,64
.Lyz:
ret
K _w32_pack_priv40_u256_g10_ls64_asm
D 2,.Lz1
AZ
BN
A 24,2
A 27,3
.p2align 4
.Lz0:
A1 19,20,26,32
B 21,22,26,-16
k 23,19,0,56
c 19,20,19,56
T 19,19,0xffffffffff
c 20,21,20,32
T 20,20,0xffffffffff
c 28,22,21,48
T 28,28,0xffffffffff
k 21,21,8,40
M 22,22,24
B 16,17,27,0
R 16,16,19,6
Q 8,16
C 0,23,8
C 1,23,9
C 2,23,10
C 3,23,11
C 4,23,12
C 5,23,13
C 6,23,14
C 7,23,15
A6 x20,x17
B 16,17,27,16
A6 x21,x16
A6 x28,x17
G 16,27,32
A6 x22,x16
At 0,1,25,64
P 2,3,25,-48
P 4,5,25,-32
P 6,7,25,-16
B 16,17,27,40
R 16,16,19,4
B 8,9,16,0
C 0,23,8
C 1,23,9
.macro Az a,b
R \a,\a,\b,4
B 8,9,\a,0
C 0,0,8
C 1,1,9
.endm
Az 17,20
B 16,17,27,56
Az 16,21
Az 17,28
G 16,27,72
Az 16,22
At 0,1,25,16
Qa 24,1,.Lz0
AF
.Lz1:
ret
.macro W5220_H3LD_LS64
Q 8,20
E 20,20,64
.endm
.macro W5220_H3LD_NOLS64
B 10,11,20,16
B 12,13,20,32
B 14,15,20,48
A1 8,9,20,64
.endm
.macro H3B ldm
\ldm
U 16,8,23,9
CJ 1,8,16
U 2,8,23,16
C 2,2,23
A0 4,8,24,11
A0 5,8,25,12
A0 6,8,26,13
U 7,8,27,14
U 3,8,28,15
P 2,19,21,16
P 4,5,21,32
P 6,7,21,48
A8 3,21,64
At 10,1,21,88
.endm
.macro W5220_H3K nm,ldm
K \nm
D 3,.L_\nm\()_z
AZ
A 20,1
E 21,2,8
A 22,3
B 23,24,0,0
B 25,26,0,16
B 27,28,0,32
C 19,23,23
W 22,22,8
V .L_\nm\()_t
.p2align 4
.L_\nm\()_m:
H3B \ldm
H3B \ldm
H3B \ldm
H3B \ldm
H3B \ldm
H3B \ldm
H3B \ldm
H3B \ldm
W 22,22,8
b.hs .L_\nm\()_m
.L_\nm\()_t:
BJ 22,22,8
f .L_\nm\()_e
.L_\nm\()_1:
H3B \ldm
W 22,22,1
L .L_\nm\()_1
.L_\nm\()_e:
AF
.L_\nm\()_z:
ret
.endm
W5220_H3K w5220_h3_chord_setup_ls64_asm,W5220_H3LD_LS64
W5220_H3K w5220_h3_chord_setup_nols64_asm,W5220_H3LD_NOLS64
