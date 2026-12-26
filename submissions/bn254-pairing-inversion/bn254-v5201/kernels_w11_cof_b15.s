.arch armv8.7-a+ls64
.text
.macro Q a
b.lo \a
.endm
.macro P a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro A4 a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro Az a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro B1 a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro A a,b
staddb w\a,[x\b]
.endm
.macro B a,b,c
smulh x\a,x\b,x\c
.endm
.macro C a,b,c
mul x\a,x\b,x\c
.endm
.macro d a,b,p
ldp x\a,x\b,[x\p],#16
.endm
.macro E a,b,c
add x\a,x\b,x\c
.endm
.macro Jg a,b,i
add x\a,x\b,#\i
.endm
.macro BS a,b,i
sub x\a,x\b,#\i
.endm
.macro As a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro y a,l
cbz x\a,\l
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
A4 \a,\b,\p,\o
.endm
.macro Ye a,b,o
Az \a,\b,\o
.endm
.macro Yf a,b,o
B1 \a,\b,\o
.endm
.macro T a,b,i
subs x\a,x\b,#\i
.endm
.macro a a,o
ldr x\a,[sp,#\o]
.endm
.macro Ay a,e,f,g,i
B \a,\e,\f
mul x\e,x\e,x\g
P \e,\a,\i,\e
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
Az \a,\e,\f
.endm
.macro z a,e
mov x\a,x\e
.endm
.macro s a,e,f
B1 \a,\e,\f
.endm
.macro Al
C 14,26,14
C 15,27,15
P 0,0,19,8
P 1,1,19,9
P 2,2,19,10
P 3,3,19,11
P 4,4,19,12
P 5,5,19,13
P 6,6,19,14
P 7,7,19,15
.endm
.macro Jh a,e
adcs x\a,x\a,x\e
.endm
.macro J5 a,e,f,g
A4 \a,\e,\f,\g
.endm
.macro AL
ld64b x0,[x17]
B 0,20,0
B 1,21,1
B 2,22,2
B 3,23,3
B 4,24,4
B 5,25,5
B 6,26,6
B 7,27,7
ld64b x8,[x16]
.endm
.macro Aa
C 9,21,9
C 10,22,10
C 11,23,11
C 12,24,12
C 13,25,13
Al
st64b x0,[x28]
E 28,28,29
Jg 16,16,64
Jg 17,17,64
.endm
.macro Au
O 0,8,1
O 1,9,1
O 2,10,1
O 3,11,1
O 4,12,1
O 5,13,1
O 6,14,1
O 7,15,1
.endm
.macro Ax a,e,f,g,i,j
Ay \a,\e,\f,\g,\i
Ay \a,\j,\f,\g,\i
.endm
.macro u a,e
add x\a,x\a,#\e
.endm
.macro JC a,e
subs x\a,x\a,#\e
.endm
.macro q a,e,f,g,i
A4 \a,\e,\a,\f
A4 \g,\i,\g,\f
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
.macro BK a,e,f
stp x\a,x\e,[sp,#\f]!
.endm
.macro Ab
AL
C 8,20,8
Aa
L 20,30
AL
C 8,20,8
Aa
BS 30,30,64
L 20,30
u 30,64
.endm
.macro H a,e
cmp x\a,x\e
.endm
.macro Qa
stp x6,x7,[x8],#16
.endm
.macro B5
sbcs x6,x6,x13
sbcs x7,x7,x14
Qa
.endm
.macro m a,e
cbz x\a,\e
.endm
.macro Z a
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
.macro BT a
add sp,sp,#\a
.endm
.macro x a,e,f
sub x\a,x\e,x\f
.endm
.macro Qb
str x6,[x0,x4,lsl #3]
u 4,1
.endm
.macro Am
H 4,3
b.hs .L0
As 6,0,4
adds x6,x6,#1
Qb
.endm
.macro AF a,e,f,g
ldp x\a,x\e,[x\f],#\g
.endm
.macro h a,e
cmp x\a,#\e
.endm
.macro B6
As 6,0,4
JC 6,1
Qb
.endm
.macro Ao
w 6,7,8
AF 13,14,12,16
Jh 6,13
Jh 7,14
Qa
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
.macro R a,e
add x\a,x\e,x\a
.endm
.macro g a
b.ne \a
.endm
.macro BU a,e
orr x\a,x\a,x\e
.endm
.macro Qc
str x6,[x8],#8
.endm
.macro Ap
sbcs x6,x6,x13
Qc
Z 5
.endm
.macro M
ret
.endm
.macro AG a,e,f
lsr x\a,x\e,#\f
.endm
.macro S a,e,f,g,i,j,k,m
Ax \a,\e,\f,\g,\i,\j
Ax \a,\k,\f,\g,\i,\m
.endm
.macro B8
AF 6,7,9,16
Qa
.endm
.macro BV a
sub sp,sp,#\a
.endm
.macro Aq
AF 6,7,9,16
AF 13,14,10,16
B5
.endm
.macro W a,e
mul x\a,x\e,x\a
.endm
.macro Ak a,e
ldr x\a,[x\e]
.endm
.macro BA
w 6,7,8
AF 13,14,9,16
B5
.endm
.macro AM
D 8,0,5,3
.endm
.align 4
.globl _w11_4step_tr8x8_fast_ls64_asm
_w11_4step_tr8x8_fast_ls64_asm:
BV 288
s 29,30,192
s 19,20,208
s 21,22,224
s 23,24,240
s 25,26,256
s 27,28,272
D 19,4,28,0
D 29,3,16,5
D 17,6,20,1
I 21,20,2
I 22,21,2
I 23,22,2
I 24,23,2
I 25,24,2
I 26,25,2
I 27,26,2
add x30,sp,#63
and x30,x30,#-64
v 20,30
u 30,64
q 20,0,0,21,1
q 22,2,0,23,3
q 24,4,0,25,5
q 26,6,0,27,7
v 0,30
Ab
q 20,0,16,21,1
q 22,2,16,23,3
q 24,4,16,25,5
q 26,6,16,27,7
v 0,30
Ab
q 20,0,32,21,1
q 22,2,32,23,3
q 24,4,32,25,5
q 26,6,32,27,7
v 0,30
Ab
q 20,0,48,21,1
q 22,2,48,23,3
q 24,4,48,25,5
q 26,6,48,27,7
v 0,30
AL
W 8,20
Aa
L 20,30
AL
W 8,20
W 9,21
W 10,22
W 11,23
W 12,24
W 13,25
Al
v 0,28
t 27,28,272
t 25,26,256
t 23,24,240
t 21,22,224
t 19,20,208
t 29,30,192
BT 288
M
.p2align 4
.globl _w15_r3_dit_x8_ls64_asm
_w15_r3_dit_x8_ls64_asm:
m 1,.Lc
BK 29,30,-96
s 19,20,16
s 21,22,32
s 23,24,48
s 25,26,64
s 27,28,80
D 19,3,20,0
I 21,20,2
I 22,21,2
J5 27,28,4,0
J5 29,30,4,16
J5 23,24,4,32
J5 25,26,4,48
z 17,1
.p2align 4
.Ld:
L 0,21
S 16,0,28,27,19,1,2,3
S 16,4,28,27,19,5,6,7
L 8,22
S 16,8,30,29,19,9,10,11
S 16,12,30,29,19,13,14,15
Au
S 16,0,24,23,19,1,2,3
S 16,4,24,23,19,5,6,7
v 0,22
v 8,21
L 0,20
R 8,0
R 9,1
R 10,2
R 11,3
R 12,4
R 13,5
R 14,6
R 15,7
v 8,20
L 8,21
S 16,8,26,25,19,9,10,11
S 16,12,26,25,19,13,14,15
G 0,8
G 1,9
G 2,10
G 3,11
G 4,12
G 5,13
G 6,14
G 7,15
L 8,22
Au
v 8,21
v 0,22
u 20,64
u 21,64
u 22,64
N 17,.Ld
t 27,28,80
t 25,26,64
t 23,24,48
t 21,22,32
t 19,20,16
ldp x29,x30,[sp],#96
.Lc:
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
AG 5,3,2
m 5,.Le
.Lg:
B8
B8
N 5,.Lg
.Le:
and x5,x3,#3
m 5,.Lm
.Lo:
l 6,9,8
Qc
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
AG 5,11,2
adds xzr,xzr,xzr
m 5,.Lz
.LB:
Ao
Ao
u 4,4
Z 5
U 5,.LB
.Lz:
and x5,x11,#3
m 5,.LC
.LD:
Ak 6,8
l 13,12,8
Jh 6,13
Qc
u 4,1
Z 5
U 5,.LD
.LC:
b.cc .Lt
.LF:
Am
b.cs .LF
b .Lt
.L0:
r 4,0
.LM:
Am
b.cs .LM
.Lt:
G 10,11
b .Lv
.Lw:
AM
r 6,-1
.LP:
l 7,8,8
and x6,x6,x7
N 5,.LP
cmn x6,#1
g .LQ
AM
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
AG 5,3,2
cmp xzr,xzr
m 5,.LU
.LW:
Aq
Aq
Z 5
U 5,.LW
.LU:
and x5,x3,#3
m 5,.LX
.LZ:
l 6,9,8
l 13,10,8
Ap
U 5,.LZ
.LX:
b.cs .Lu
r 4,0
.L17:
H 4,3
c .Lu
B6
b.cc .L17
.Lu:
AM
r 6,-1
.L18:
l 7,8,8
and x6,x6,x7
N 5,.L18
cmn x6,#1
g .L19
AM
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
BU 6,7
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
Z 4
j 6,0,4,3,7,1
H 6,7
b.hi .Lf
i .L0J
b .L0I
.Lf:
h 15,3
c .L3
D 8,0,9,1
AG 5,3,2
cmp xzr,xzr
m 5,.L1D
.L1E:
BA
BA
Z 5
U 5,.L1E
.L1D:
and x5,x3,#3
m 5,.L1F
.L1C:
Ak 6,8
l 13,9,8
Ap
U 5,.L1C
.L1F:
b.cs .Lq
z 4,3
.L1G:
H 4,2
c .Lq
B6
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
.macro AN a,b,c,d,e,f,g
msub x\a,x\b,x\c,x\a;smulh x\b,x\d,x\e;madd x\f,x\d,x\g,x\f;msub x\f,x\b,x\c,x\f
.endm
.macro AU a,b,c,d,e,f
msub x\a,x\b,x\c,x\a;smulh x\b,x\d,x\e;mul x\d,x\d,x\f;msub x\d,x\b,x\c,x\d
.endm
.macro Jd a,b,c,d,e,f
msub x\a,x\b,x\c,x\a;umulh x\b,x\d,x\e;mul x\d,x\d,x\f;msub x\d,x\b,x\c,x\d
.endm
.macro Ah a,b,c,d,e,f,g,h
mov x\a,x\b;mov x\c,x\d;mov x\e,x\f;mov x\g,x\h
.endm
.macro AY a,b,c,d,e,f,g
msub x\a,x\b,x\c,x\a;smulh x\b,x\d,x\e;mul x\f,x\d,x\g;msub x\f,x\b,x\c,x\f
.endm
.macro Jw a,b,c,d,e,f
stp x\a,x\b,[sp,#\c];stp x\d,x\e,[sp,#\f]
.endm
.macro BC a,b,c,d,e,f
ldp x\a,x\b,[sp,#\c];ldp x\d,x\e,[sp,#\f]
.endm
.macro BO a,b,c,d,e,f,g
ldp x\a,x\b,[x\c,#\d];ldp x\e,x\f,[x\c,#\g]
.endm
.macro BE a,b,c
stp x\a,x\b,[sp,#\c]!;Jw 19,20,16,21,22,32
.endm
.macro BH a,b,c
BC 23,24,48,21,22,32;ldp x\a,x\b,[sp,#\c]
.endm
.macro Yh a,b,c,d,e
umulh x\a,x\b,x\c;umulh x\d,x\b,x\e
.endm
.macro BI a,b,c,d
mov x\a,x\b;mov x\c,x\d
.endm
.macro BP a,b,c
BH 19,20,16;ldp x\a,x\b,[sp],#\c
.endm
.macro BF a,b,c
Jw 23,24,48,25,26,64;stp x\a,x\b,[sp,#\c]
.endm
.macro A6 a,b,c,d
smulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro A7 a,b,c,d
umulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro Ai a,b
ldr x\a,[sp,#\b]
.endm
.macro X a,b,c
subs x\a,x\b,#\c
.endm
.macro BQ a,b,c,d
A4 \a,\b,\c,\d
.endm
.macro AZ a,b,c
mul x\a,x\b,x\c
.endm
.macro Y a,b,c
add x\a,x\b,#\c
.endm
.macro BJ a,b
str x\a,[sp,#\b]
.endm
.macro n a,b
ld64b x\a,[x\b]
.endm
.macro Ar a,b,c
orr x\a,x\b,x\c
.endm
.macro BR a,b,c
lsr x\a,x\b,#\c
.endm
.macro V a,b,c
B \a,\b,\c
.endm
.macro Yg a,c,e,f=x11
sub x10,x10,\a
ldp x12,x13,[\c,#\e]
A6 14,10,13,12
msub x10,x14,\f,x10
.endm
.macro p a,c,e,f,g=x11
add x10,x10,\g,lsl #1
sub x10,x10,\a
ldp x12,x13,[\e,#\f]
A7 14,10,13,12
msub x10,x14,\g,x10
subs x14,x10,\g
csel \c,x14,x10,hs
.endm
.macro B7 a,c
ld64b x8,[\c]
add \c,\c,#64
V 16,0,9
AZ 8,0,8
AY 8,16,19,1,11,9,10
V 16,2,13
AZ 10,2,12
AY 10,16,19,3,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
ld64b x8,[\c]
add \c,\c,#64
V 16,4,9
AZ 8,4,8
AY 8,16,19,5,11,9,10
V 16,6,13
AZ 10,6,12
AY 10,16,19,7,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
.endm
.macro BL a,c
ld64b x8,[\c]
add \c,\c,#64
A6 16,0,9,8
AU 0,16,19,1,11,10
A6 16,2,13,12
AU 2,16,19,3,15,14
ld64b x8,[\c]
add \c,\c,#64
A6 16,4,9,8
AU 4,16,19,5,11,10
A6 16,6,13,12
AU 6,16,19,7,15,14
st64b x0,[\a]
add \a,\a,#64
.endm
.macro F
n 0,24
st64b x0,[x20]
Y 24,24,64
Y 20,20,64
B7 x21,x26
B7 x22,x27
BL x23,x28
.endm
.macro Ac a,c
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
V 16,29,9
madd x0,x29,x8,x0
AN 0,16,19,30,11,1,10
ldp x29,x30,[\a],#16
V 16,29,13
madd x2,x29,x12,x2
AN 2,16,19,30,15,3,14
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
V 16,29,9
madd x4,x29,x8,x4
AN 4,16,19,30,11,5,10
ldp x29,x30,[\a],#16
V 16,29,13
madd x6,x29,x12,x6
AN 6,16,19,30,15,7,14
.endm
.macro J
n 0,21
Y 21,21,64
Ac x22,x26
Ac x23,x27
Ac x24,x28
st64b x0,[x20]
Y 20,20,64
.endm
.macro K
n 0,17
n 8,19
n 20,29
A7 16,0,20,8
Jd 0,16,28,1,21,9
A7 16,2,22,10
Jd 2,16,28,3,23,11
A7 16,4,24,12
Jd 4,16,28,5,25,13
A7 16,6,26,14
Jd 6,16,28,7,27,15
st64b x0,[x17]
Y 17,17,64
Y 19,19,64
Y 29,29,64
.endm
.macro Qe
BE 29,30,-112
BF 27,28,80
.endm
.macro BN
Ai 9,0
Ai 10,8
Qe
Ah 20,0,21,1,22,2,23,3
.endm
.macro BB
BN
Ah 24,4,25,5,19,6,26,7
BI 27,9,28,10
X 25,25,8
.endm
.macro Af
BC 27,28,80,25,26,64
BP 29,30,112
.endm
.p2align 4
.globl _w10_4ary_zpad_dif2_ls64_asm
_w10_4ary_zpad_dif2_ls64_asm:
y 5,.Laa
BB
Q .L30
.L4:
F
F
F
F
F
F
F
F
X 25,25,8
b.hs .L4
.L30:
f 25,25,8
b.eq .L9d
.La1:
F
X 25,25,1
b.ne .La1
.L9d:
Af
.Laa:
ret
.align 4
.globl _w10_4ary_oprun_dit2_ls64_asm
_w10_4ary_oprun_dit2_ls64_asm:
y 5,.L72
BB
Q .L27
.L5a:
J
J
J
J
J
J
J
J
X 25,25,8
b.hs .L5a
.L27:
f 25,25,8
b.eq .L73
.L70:
J
X 25,25,1
b.ne .L70
.L73:
Af
.L72:
ret
.p2align 4
.globl w10_pw_mul_shoup_ls64
w10_pw_mul_shoup_ls64:
y 3,.Lb4
Qe
BJ 3,96
Ah 17,0,19,1,29,2,28,4
BR 30,3,3
y 30,.L58
.p2align 4
.Lb6:
K
K
K
K
K
K
K
K
X 30,30,1
b.ne .Lb6
.L58:
Ai 30,96
and x30,x30,#7
y 30,.L5
.Lb5:
K
X 30,30,1
b.ne .Lb5
.L5:
Af
.Lb4:
ret
.p2align 4
.globl _w12_b1_p2_nondiv_asm
_w12_b1_p2_nondiv_asm:
BO 1,2,0,0,3,4,16
BQ 5,6,0,32
eor x3,x3,x4
eor x3,x3,x5
eor x1,x1,x3
eor x2,x2,x3
eor x6,x6,x3
Ar 1,1,2
Ar 1,1,6
and x0,x1,#1
ret
.macro LD64_0 p
ld64b x0,[\p]
.endm
.macro Yi a
.globl \a
\a:
.endm
.macro SYM_END a
.endm
.macro Aw
LD64_0 x9
Jg 9,9,64
A 10,0
A 10,1
A 10,2
A 10,3
A 10,4
A 10,5
A 10,6
A 10,7
.endm
.macro Av
LD64_0 x9
Jg 9,9,64
E 0,0,13
A 10,0
E 1,1,13
A 10,1
E 2,2,13
A 10,2
E 3,3,13
A 10,3
E 4,4,13
A 10,4
E 5,5,13
A 10,5
E 6,6,13
A 10,6
E 7,7,13
A 10,7
.endm
.p2align 4
.L1:
cmp x14,#0
b.le .Lh
cmp x14,#64
Q .Lj
.macro AK
T 14,14,2048
.endm
AK
Q .Lx
.p2align 4
.LG:
.rept 32
Aw
.endr
AK
b.hs .LG
.Lx:
f 14,14,2048
b.eq .Lh
.macro Qd
T 14,14,64
.endm
Qd
Q .LI
.LH:
Aw
Qd
b.hs .LH
.LI:
f 14,14,64
b.eq .Lh
.Lj:
JD 0,9
A 10,0
T 14,14,8
b.ne .Lj
.Lh:
br x12
.p2align 4
.L2:
cmp x14,#0
b.le .Li
cmp x14,#64
Q .Lk
AK
Q .Ly
.p2align 4
.LJ:
.rept 32
Av
.endr
AK
b.hs .LJ
.Ly:
f 14,14,2048
b.eq .Li
Qd
Q .LL
.LK:
Av
Qd
b.hs .LK
.LL:
f 14,14,64
b.eq .Li
.Lk:
JD 0,9
E 0,0,13
A 10,0
T 14,14,8
b.ne .Lk
.Li:
br x12
.purgem z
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
.purgem Yi
.purgem SYM_END
.macro Z0 a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro Z1 a,b,c
str x\a,[x\b,x\c,lsl #3]
.endm
.macro Z2 a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro Z3 a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro Z4 a,b,c
add x\a,x\b,#\c
.endm
.macro Z6 a,b,c
add x\a,x\b,x\c
.endm
.macro Z7 a,b,c
sub x\a,x\b,x\c
.endm
.macro Za a,b,c
subs x\a,x\b,x\c
.endm
.macro Zc a,b,c
mul x\a,x\b,x\c
.endm
.macro Zf a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro Zg a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro Zh a,b,c
lsl x\a,x\b,#\c
.endm
.macro Zj a,b,c
asr x\a,x\b,#\c
.endm
.macro Zk a,b
mov x\a,#\b
.endm
.macro Zl a,b
mov x\a,x\b
.endm
.macro Zm a,b
cmp x\a,#\b
.endm
.macro Zn a,b
cmp x\a,x\b
.endm
.macro V0
clz x4,x24
Zk 27,34
Za 27,27,4
csel x27,x27,xzr,gt
add x24,x21,#0x0F00
add x25,x21,#1,lsl #12
add x25,x25,#0x400
Zk 26,0
.endm
.macro V1
Zj 8,8,24
Z0 9,25,6
Zg 5,8,9,5
Z4 6,6,1
.endm
.macro V2
Z0 9,25,15
Zm 9,1
Zk 4,1
csel x9,x9,x4,ge
sdiv x5,x5,x9
Z6 4,14,15
Z1 5,24,4
Z4 15,15,1
.endm
.macro V3
Z0 5,23,4
asr x5,x5,x27
Zh 5,5,24
.endm
.macro V4
Zf 27,1,7,27
Z2 6,7,17,16
Zf 27,2,6,27
Zf 27,3,7,27
Z2 6,7,17,32
Zf 27,4,6,27
Zf 27,5,7,27
Z6 8,16,26
.endm
.macro V5
Z6 7,14,6
Z0 8,24,7
Z6 7,16,6
Z0 9,24,7
Zc 8,8,9
V1
.endm
.macro V6
Zc 8,5,5
Zj 8,8,24
Zc 8,8,6
Zj 8,8,24
Z6 8,7,8
.endm
.macro V7
Z3 16,15,15,1
Zh 16,16,1
Zk 6,0
.endm
.macro V8
stp x29,x30,[sp,#-64]!
stp x22,x23,[sp,#16]
stp x24,x25,[sp,#32]
stp x26,x27,[sp,#48]
.endm
.macro V9
Z3 17,22,26,7
Z2 6,7,17,0
Zc 27,0,6
V4
Z1 27,23,8
Z3 9,26,26,1
Zh 9,9,1
Z6 9,9,25
.endm
.macro Va
Zc 10,15,8
umulh x11,x15,x8
Zj 12,15,63
and x12,x12,x8
Z7 11,11,12
Zf 11,15,9,11
.endm
.macro Vb
Z3 29,19,25,7
Z2 0,1,29,0
Z2 2,3,29,16
Z2 4,5,29,32
Z3 16,25,25,1
Zh 16,16,1
.endm
.macro Vc
Z0 12,21,7
Z0 13,24,7
Za 12,12,10
sbc x13,x13,x11
Z1 12,21,7
Z1 13,24,7
.endm
.macro Vd
Zf 13,8,11,13
Zf 13,9,12,13
Z1 13,14,17
Z4 10,10,96
Z4 17,17,1
.endm
.macro Ve
Z6 7,14,6
Z0 8,24,7
Zc 8,8,8
V1
.endm
.macro Vf
Zj 5,5,24
Z1 5,25,26
Z4 26,26,1
.endm
.macro Vg
add x6,x6,#2048,lsl #12
lsr x6,x6,#24
Zm 5,0
cneg x6,x6,lt
.endm
.macro Vh
Zc 2,5,1
Zj 2,2,24
Z7 2,0,2
Zc 3,9,2
Zj 3,3,24
Z6 3,1,3
.endm
.macro Vi
Zn 27,24
csel x24,x27,x24,gt
.endm
.macro Vj
add x22,x21,#1,lsl #12
add x22,x22,#0x600
Zl 1,22
.endm
.macro Vk
Zc 9,5,6
sdiv x9,x9,x8
Zc 10,7,6
sdiv x10,x10,x8
.endm
.macro Vl
Z6 4,25,26
Z0 5,22,4
Z0 6,23,26
Z0 7,23,24
V6
.endm
.macro Vm
Z4 7,7,1
Zm 7,12
.endm
.macro Vn
Zm 5,0
cneg x6,x5,lt
cmp x6,#2048,lsl #12
.endm
.macro Vo
lsr x0,x0,x5
lsl x4,x1,x6
orr x0,x0,x4
.endm
.macro Vp
Z6 4,14,26
V3
Zk 6,0
.endm
.macro Vq
orr x5,x5,x6
sdiv x7,x5,x22
Zh 7,7,8
.endm
.macro Vr
Z1 27,23,9
Zn 25,26
.endm
.macro Vs
Z4 26,26,1
Zn 26,25
.endm
.macro Vt
add x23,x21,#0x0A00
Zk 24,0
Zk 25,0
.endm
.p2align 4
.Lw47_div128_rnd:
Zj 7,1,63
cbz x7,.L_1w
subs x0,xzr,x0
sbc x1,xzr,x1
.L_1w:
adds x4,x0,x0
adc x5,x1,x1
Zn 5,3
b.lo .L_21
b.hi .L_1v
Zn 4,2
b.ls .L_21
.L_1v:
cbz x3,.L_1s
clz x4,x3
Zk 5,72
Z7 5,5,4
b .L_1z
.L_1s:
clz x4,x2
Zk 5,8
Za 5,5,4
b.le .L_1u
.L_1z:
Zm 5,64
b.ge .L_20
Zk 6,64
Z7 6,6,5
lsr x2,x2,x5
lsl x4,x3,x6
orr x2,x2,x4
Vo
lsr x6,x1,x5
cbz x6,.L_1t
Zk 0,1
b .L_1y
.L_20:
sub x5,x5,#64
lsr x2,x3,x5
lsr x0,x1,x5
b .L_1t
.L_1u:
cbnz x1,.L_1q
tst x0,#0xC000000000000000
b.eq .L_1t
lsr x0,x0,#2
lsr x2,x2,#2
b .L_1t
.L_1q:
clz x4,x1
Zk 5,66
Z7 5,5,4
Zm 5,64
b.ge .L_1r
Zk 6,64
Z7 6,6,5
Vo
udiv x0,x0,x2
lsl x0,x0,x5
b .L_1y
.L_1r:
sub x6,x5,#64
lsr x0,x1,x6
udiv x0,x0,x2
lsl x0,x0,x5
b .L_1y
.L_1t:
add x0,x0,x2,lsr #1
udiv x0,x0,x2
.L_1y:
cbz x7,.L_1x
neg x0,x0
.L_1x:
ret
.L_21:
Zk 0,0
ret
.p2align 4
.L_3r:
Zk 12,0
Zk 13,0
Zk 3,0
.L_2j:
Z0 4,0,3
cbz x4,.L_2k
Z3 5,3,3,1
Z3 5,2,5,5
Zk 6,0
Zk 7,0
Zk 8,0
.L_2h:
Z0 9,1,8
cbz x9,.L_2i
Z0 10,5,8
Zc 11,9,10
smulh x14,x9,x10
adds x6,x6,x11
adc x7,x7,x14
.L_2i:
Z4 8,8,1
Zm 8,6
b.lt .L_2h
Zc 9,4,6
umulh x10,x4,x6
Zj 11,4,63
and x11,x11,x6
Z7 10,10,11
Zf 10,4,7,10
adds x12,x12,x9
adc x13,x13,x10
.L_2k:
Z4 3,3,1
Zm 3,6
b.lt .L_2j
Zl 0,12
Zl 1,13
ret
.p2align 4
.L_3s:
Zk 16,0
.L_2l:
Z3 3,19,16,7
Z3 14,1,16,7
Z2 4,5,3,0
Z2 6,7,3,16
Z2 8,9,3,32
Zk 17,0
Zl 10,0
.L_2n:
.irp _off,0,8,16,24,32,40
Z2 11,12,10,0
Zc 13,4,11
Zf 13,5,12,13
Z2 11,12,10,16
Zf 13,6,11,13
Zf 13,7,12,13
Z2 11,12,10,32
Zf 13,8,11,13
Zf 13,9,12,13
str x13,[x14,#\_off]
Z4 10,10,96
.endr
Zm 2,6
b.eq .L_2m
Z2 4,5,3,48
Z2 6,7,3,64
Z2 8,9,3,80
.L_2o:
.irp _off,48,56,64,72,80,88
Z2 11,12,10,48
Zc 13,4,11
Zf 13,5,12,13
Z2 11,12,10,64
Zf 13,6,11,13
Zf 13,7,12,13
Z2 11,12,10,80
Zf 13,8,11,13
Zf 13,9,12,13
str x13,[x14,#\_off]
Z4 10,10,96
.endr
.L_2m:
Z4 16,16,1
Zn 16,2
b.lt .L_2l
ret
.p2align 4
.p2align 4
.L_3p:
V8
add x23,x21,#0x0A00
ldp x0,x1,[x23]
ldr x2,[x23,#104]
Zc 3,4,1
Z6 5,0,3
Z6 6,5,3
Z6 6,6,2
stp x6,x5,[x23]
stp x5,x0,[x23,#96]
Zk 7,2
Z4 8,23,192
.L_2p:
Z0 0,23,7
Z4 9,23,96
Z0 1,9,7
Zf 2,4,1,0
Z1 2,23,7
Z1 0,9,7
stp x2,x0,[x8]
Z4 8,8,96
Vm
b.lt .L_2p
Zk 24,0
Zk 7,0
Zl 8,23
.L_2q:
ldr x0,[x8]
Zn 0,24
csel x24,x0,x24,gt
Z4 8,8,104
Vm
b.lt .L_2q
b .L_3o
.L_3q:
V8
Z4 0,20,1152
Vj
Zk 2,12
bl .L_3s
Vt
.L_29:
Z3 29,19,25,7
ld64b x0,[x29]
Z3 16,25,25,1
Zh 16,16,2
Z3 16,23,16,3
Z3 27,23,25,3
Zl 17,22
Zl 26,25
cbz x26,.L_29_d
.L_2a:
ld64b x8,[x17]
Zc 8,0,8
Zf 8,1,9,8
Zf 8,2,10,8
Zf 8,3,11,8
Zf 8,4,12,8
Zf 8,5,13,8
Zf 8,6,14,8
Zf 8,7,15,8
Z2 9,10,29,64
Z2 11,12,17,64
Zf 8,9,11,8
Zf 8,10,12,8
Z2 9,10,29,80
Z2 11,12,17,80
Zf 8,9,11,8
Zf 8,10,12,8
str x8,[x16],#8
str x8,[x27],#96
Z4 17,17,128
subs x26,x26,#1
b.ne .L_2a
.L_29_d:
ld64b x8,[x17]
Zc 8,0,8
Zf 8,1,9,8
Zf 8,2,10,8
Zf 8,3,11,8
Zf 8,4,12,8
Zf 8,5,13,8
Zf 8,6,14,8
Zf 8,7,15,8
Z2 9,10,29,64
Z2 11,12,17,64
Zf 8,9,11,8
Zf 8,10,12,8
Z2 9,10,29,80
Z2 11,12,17,80
Zf 8,9,11,8
Zf 8,10,12,8
str x8,[x16]
Zn 8,24
csel x24,x8,x24,gt
Z4 25,25,1
Zm 25,12
b.lt .L_29
Zm 28,3
b.ne .L_3o
Zk 4,0
.L_2d:
Zl 5,4
Zk 8,104
Zc 9,4,8
ldr x6,[x23,x9]
Z4 7,4,1
.L_2f:
Zc 9,7,8
ldr x10,[x23,x9]
Zn 10,6
b.ge .L_2g
Zl 6,10
Zl 5,7
.L_2g:
Vm
b.lt .L_2f
Zn 5,4
b.eq .L_2e
Z3 9,19,4,7
Z3 10,19,5,7
.irp off,0,16,32,48,64,80
ldp x0,x1,[x9,#\off]
ldp x2,x3,[x10,#\off]
stp x2,x3,[x9,#\off]
stp x0,x1,[x10,#\off]
.endr
Zk 8,96
Zc 9,4,8
Z6 9,23,9
Zc 10,5,8
Z6 10,23,10
.irp off,0,16,32,48,64,80
ldp x0,x1,[x9,#\off]
ldp x2,x3,[x10,#\off]
stp x2,x3,[x9,#\off]
stp x0,x1,[x10,#\off]
.endr
Zk 7,0
Zl 9,23
.L_2c:
Z0 0,9,4
Z0 1,9,5
Z1 1,9,4
Z1 0,9,5
Z4 9,9,96
Vm
b.lt .L_2c
.L_2e:
Z4 4,4,1
Zm 4,11
b.lt .L_2d
.L_3o:
V0
.L_22:
Z3 14,26,26,1
Zh 14,14,2
Zk 15,0
.L_23:
Zn 15,26
b.ge .L_24
Z6 4,14,15
V3
Z3 16,15,15,1
Zh 16,16,2
cbz x15,.L_28
Z3 10,24,14,3
Z3 11,24,16,3
Zl 12,25
Zl 6,15
subs x6,x6,#2
b.lo .L_27_t
.L_27:
ldp x8,x9,[x10],#16
ldp x13,x17,[x11],#16
ldp x4,x7,[x12],#16
Zc 8,8,13
Zj 8,8,24
Zg 5,8,4,5
Zc 9,9,17
Zj 9,9,24
Zg 5,9,7,5
subs x6,x6,#2
b.hs .L_27
.L_27_t:
tbz x15,#0,.L_28
ldr x8,[x10]
ldr x9,[x11]
ldr x4,[x12]
Zc 8,8,9
Zj 8,8,24
Zg 5,8,4,5
.L_28:
V2
b .L_23
.L_24:
Vp
cbz x26,.L_26
Z3 10,24,14,3
Zl 12,25
Zl 6,26
subs x6,x6,#2
b.lo .L_25_t
.L_25:
ldp x8,x9,[x10],#16
ldp x4,x7,[x12],#16
Zc 8,8,8
Zj 8,8,24
Zg 5,8,4,5
Zc 9,9,9
Zj 9,9,24
Zg 5,9,7,5
subs x6,x6,#2
b.hs .L_25
.L_25_t:
tbz x26,#0,.L_26
ldr x8,[x10]
ldr x4,[x12]
Zc 8,8,8
Zj 8,8,24
Zg 5,8,4,5
.L_26:
Vf
Zm 26,12
b.lt .L_22
Zl 0,27
ldp x26,x27,[sp,#48]
ldp x24,x25,[sp,#32]
ldp x22,x23,[sp,#16]
ldp x29,x30,[sp],#64
ret
.p2align 4
.globl w47_hnf_lll12_ls64_asm
w47_hnf_lll12_ls64_asm:
stp x29,x30,[sp,#-96]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
Zl 19,0
Zl 20,1
Zl 21,2
cbnz x3,.L_0i
Zk 8,0
Zk 9,0
Zk 10,0
Zk 11,0
Zk 12,0
Zk 13,0
Zk 14,0
Zk 15,0
Zl 5,19
Zk 6,24
.L_0h:
st64b x8,[x5]
Z4 5,5,64
subs x6,x6,#1
b.ne .L_0h
Zk 5,1
Zk 6,1
.L_0a:
Zh 7,6,7
Z3 7,7,6,3
str x5,[x19,x7]
Z4 6,6,1
Zm 6,12
b.lt .L_0a
ldp x8,x9,[x4]
Z2 10,11,4,16
Zk 12,0
Zk 13,1
Zk 14,1
Zh 14,14,46
.L_00:
Zj 16,9,63
eor x5,x8,x16
eor x6,x9,x16
Za 5,5,16
sbc x6,x6,x16
Zj 17,11,63
eor x7,x10,x17
eor x15,x11,x17
Za 7,7,17
sbc x15,x15,x17
orr x22,x6,x15
cbnz x22,.L_03
Zn 5,14
ccmp x7,x14,#2,ls
b.ls .L_02
.L_03:
Zn 6,15
b.hi .L_04
b.lo .L_09
Zn 5,7
b.hs .L_04
.L_09:
Zl 22,8
Zl 8,10
Zl 10,22
Zl 22,9
Zl 9,11
Zl 11,22
Zl 22,12
Zl 12,13
Zl 13,22
Zl 22,5
Zl 5,7
Zl 7,22
Zl 22,6
Zl 6,15
Zl 15,22
Zl 22,16
Zl 16,17
Zl 17,22
.L_04:
orr x22,x7,x15
cbz x22,.L_02
cbz x6,.L_07
clz x22,x6
Zk 23,66
Z7 22,23,22
Zm 22,64
b.ge .L_07
Zk 23,64
Z7 23,23,22
lsr x24,x5,x22
lsl x25,x6,x23
orr x24,x24,x25
lsr x25,x7,x22
lsl x26,x15,x23
orr x25,x25,x26
cbz x25,.L_01
udiv x26,x24,x25
b .L_05
.L_01:
lsr x24,x5,#32
Zh 25,6,32
orr x24,x24,x25
udiv x26,x24,x7
Zh 26,26,32
cbnz x26,.L_05
Zk 26,1
b .L_05
.L_07:
udiv x26,x5,x7
tbnz x7,#63,.L_05
tbnz x7,#62,.L_05
Zg 24,26,7,5
Z6 24,24,24
Zn 24,7
cinc x26,x26,hi
.L_05:
cbz x26,.L_02
eor x22,x16,x17
cbz x22,.L_06
sub x26,xzr,x26
.L_06:
Zc 22,26,10
umulh x23,x26,x10
Zf 23,26,11,23
Zm 26,0
b.ge .L_08
Z7 23,23,10
.L_08:
Za 8,8,22
sbc x9,x9,x23
Zg 12,26,13,12
b .L_00
.L_02:
orr x5,x8,x9
cbz x5,.L_0d
orr x6,x10,x11
cbz x6,.L_0c
Zm 8,0
cneg x5,x8,lt
Zm 10,0
cneg x6,x10,lt
Zn 5,6
b.le .L_0c
.L_0d:
Zl 22,10
Zl 23,13
Zl 24,8
Zl 25,9
Zl 26,12
b .L_0e
.L_0c:
Zl 22,8
Zl 23,12
Zl 24,10
Zl 25,11
Zl 26,13
.L_0e:
lsr x5,x24,#8
Zh 6,25,56
Vq
cbz x7,.L_0b
Zc 8,7,22
smulh x9,x7,x22
Za 24,24,8
sbc x25,x25,x9
Zg 26,7,23,26
.L_0b:
sdiv x7,x24,x22
Zg 24,7,22,24
Zg 26,7,23,26
stp x22,x23,[x19]
stp x24,x26,[x19,#128]
Zk 14,2
.L_0f:
Zh 15,14,4
Z6 15,4,15
ldp x8,x9,[x15]
Zk 12,0
lsr x5,x8,#8
Zh 6,9,56
Vq
cbz x7,.L_0g
Zc 10,7,22
smulh x11,x7,x22
Za 8,8,10
sbc x9,x9,x11
Zg 12,7,23,12
.L_0g:
sdiv x7,x8,x22
Zg 8,7,22,8
Zg 12,7,23,12
Zh 15,14,7
Z6 15,19,15
stp x8,x12,[x15]
Z4 14,14,1
Zm 14,12
b.lt .L_0f
Zk 22,0
.L_2r:
Zk 23,0
.L_2s:
Z3 0,19,22,7
Z3 1,19,23,7
Zl 2,20
bl .L_3r
Z3 4,22,22,1
Zh 4,4,1
Z6 4,4,23
Z1 0,21,4
add x5,x21,#0x0500
Z1 1,5,4
Z3 6,23,23,1
Zh 6,6,1
Z6 6,6,22
Z1 0,21,6
Z1 1,5,6
Z4 23,23,1
Zn 23,22
b.le .L_2s
Z4 22,22,1
Zm 22,6
b.lt .L_2r
Zk 28,48
.L_2y:
add x24,x21,#0x0500
add x25,x21,#1,lsl #12
add x25,x25,#0x500
Zk 4,0
.L_2x:
Z1 4,25,4
Z4 4,4,1
Zm 4,6
b.lt .L_2x
Zk 4,1
.L_32:
Z0 5,25,4
Zk 6,7
Zc 7,5,6
Z0 8,21,7
Z0 9,24,7
sub x10,x4,#1
.L_2z:
Zm 10,0
b.lt .L_30
Z0 11,25,10
Zc 12,11,6
Z0 13,21,12
Z0 14,24,12
Zn 14,9
b.lt .L_30
b.gt .L_31
Zn 13,8
b.ls .L_30
.L_31:
Z4 15,10,1
Z1 11,25,15
sub x10,x10,#1
b .L_2z
.L_30:
Z4 15,10,1
Z1 5,25,15
Z4 4,4,1
Zm 4,6
b.lt .L_32
Zk 29,0
Zk 22,5
.L_2t:
Z0 26,25,22
Zk 23,0
.L_2v:
Zn 23,22
b.ge .L_2u
Z0 27,25,23
Z3 4,26,26,1
Zh 4,4,1
Z6 4,4,27
Z0 0,21,4
Z0 1,24,4
Zk 5,7
Zc 5,27,5
Z0 2,21,5
Z0 3,24,5
bl .Lw47_div128_rnd
cbz x0,.L_2w
Zk 29,1
Zl 15,0
Z3 4,19,26,7
Z3 5,19,27,7
.irp off,0,16,32
ldp x7,x8,[x4,#\off]
ldp x9,x10,[x5,#\off]
Zg 7,15,9,7
Zg 8,15,10,8
stp x7,x8,[x4,#\off]
.endr
Z3 4,26,26,1
Zh 4,4,1
Z3 5,27,27,1
Zh 5,5,1
Z6 6,4,27
Z0 0,21,6
Z0 1,24,6
str x29,[sp,#-16]!
Zj 14,15,63
Z3 16,21,5,3
Z3 17,24,5,3
Z3 2,21,4,3
Z3 3,24,4,3
Z3 29,21,26,3
add x30,x24,x26,lsl #3
.macro W47_33 k,o8,o48
Zm 26,\k
b.eq .L_34_\k
ldr x8,[x16,#\o8]
ldr x9,[x17,#\o8]
Zc 10,15,8
umulh x11,x15,x8
and x12,x14,x8
Z7 11,11,12
Zf 11,15,9,11
ldr x12,[x2,#\o8]
ldr x13,[x3,#\o8]
Za 12,12,10
sbc x13,x13,x11
str x12,[x2,#\o8]
str x13,[x3,#\o8]
str x12,[x29,#\o48]
str x13,[x30,#\o48]
.L_34_\k:
.endm
W47_33 0,0,0
W47_33 1,8,48
W47_33 2,16,96
W47_33 3,24,144
W47_33 4,32,192
W47_33 5,40,240
ldr x29,[sp],#16
Z6 6,4,27
Z0 8,21,6
Z0 9,24,6
adds x8,x8,x0
adc x9,x9,x1
Va
Z6 7,4,26
Vc
.L_2w:
Z4 23,23,1
b .L_2v
.L_2u:
subs x22,x22,#1
b.gt .L_2t
cbz x29,.L_35
subs x28,x28,#1
b.ne .L_2y
.L_35:
Zl 0,20
Vj
Zk 2,6
bl .L_3s
Vt
.L_0z:
Vb
Zk 26,0
.L_10:
V9
Vr
b.ne .L_11
Vi
.L_11:
Vs
b.le .L_10
Z4 25,25,1
Zm 25,6
b.lt .L_0z
V0
.L_0r:
Z3 14,26,26,1
Zh 14,14,1
Zk 15,0
.L_0s:
Zn 15,26
b.ge .L_0u
Z6 4,14,15
V3
V7
.L_0x:
Zn 6,15
b.ge .L_0y
V5
b .L_0x
.L_0y:
V2
b .L_0s
.L_0u:
Vp
.L_0v:
Zn 6,26
b.ge .L_0w
Ve
b .L_0v
.L_0w:
Vf
Zm 26,6
b.lt .L_0r
Zk 28,2
.L_15:
Zk 14,1
Zk 15,0
.L_13:
Zm 14,6
b.ge .L_16
Z3 16,14,14,1
Zh 16,16,1
sub x17,x14,#1
.L_18:
Zm 17,0
b.lt .L_14
Z6 4,16,17
Z0 5,24,4
Vn
b.le .L_1a
Vg
cbz x6,.L_1a
Z3 7,19,14,7
Z3 8,19,17,7
.irp off,0,16,32
ldp x9,x10,[x7,#\off]
ldp x11,x12,[x8,#\off]
Zg 9,6,11,9
Zg 10,6,12,10
stp x9,x10,[x7,#\off]
.endr
sub x5,x5,x6,lsl #24
Z1 5,24,4
cbz x17,.L_1a
Z3 7,17,17,1
Zh 7,7,1
Z3 10,24,16,3
Z3 12,24,7,3
Zl 9,17
.L_19:
ldr x11,[x10]
ldr x13,[x12],#8
Zg 11,6,13,11
str x11,[x10],#8
subs x9,x9,#1
b.ne .L_19
.L_1a:
sub x17,x17,#1
b .L_18
.L_14:
sub x17,x14,#1
Z6 4,16,17
Z0 5,24,4
Z0 6,25,17
Z0 7,25,14
V6
Zk 9,48
Zc 9,6,9
Zj 9,9,6
Zn 8,9
b.ge .L_12
Z3 10,19,14,7
Z3 11,19,17,7
.irp off,0,16,32
ldp x0,x1,[x10,#\off]
ldp x2,x3,[x11,#\off]
stp x2,x3,[x10,#\off]
stp x0,x1,[x11,#\off]
.endr
Z4 15,15,1
Zm 15,60
b.ge .L_17
Zm 8,0
b.le .L_17
Vk
Z1 8,25,17
Z1 10,25,14
Z3 11,17,17,1
Zh 11,11,1
Zk 12,0
.L_1d:
Zn 12,17
b.ge .L_1e
Z6 13,16,12
Z6 26,11,12
Z0 0,24,13
Z0 1,24,26
Z1 1,24,13
Z1 0,24,26
Z4 12,12,1
b .L_1d
.L_1e:
Z1 9,24,4
Z4 12,14,1
.L_1b:
Zm 12,6
b.ge .L_1c
Z3 13,12,12,1
Zh 13,13,1
Z6 26,13,17
Z6 28,13,14
Z0 0,24,26
Z0 1,24,28
Vh
Z1 3,24,26
Z1 2,24,28
Z4 12,12,1
b .L_1b
.L_1c:
Zm 14,1
sub x4,x14,#1
csel x14,x4,x14,gt
b .L_13
.L_12:
Z4 14,14,1
b .L_13
.L_16:
cbz x15,.L_0j
.L_17:
Zl 0,20
Zl 1,22
Zk 2,6
bl .L_3s
Zk 24,0
Zk 25,0
.L_1n:
Vb
Zk 26,0
.L_1o:
V9
Vr
b.ne .L_1p
Vi
.L_1p:
Vs
b.le .L_1o
Z4 25,25,1
Zm 25,6
b.lt .L_1n
V0
.L_1g:
Z3 14,26,26,1
Zh 14,14,1
Zk 15,0
.L_1h:
Zn 15,26
b.ge .L_1i
Z6 4,14,15
V3
V7
.L_1l:
Zn 6,15
b.ge .L_1m
V5
b .L_1l
.L_1m:
V2
b .L_1h
.L_1i:
Vp
.L_1j:
Zn 6,26
b.ge .L_1k
Ve
b .L_1j
.L_1k:
Vf
Zm 26,6
b.lt .L_1g
subs x28,x28,#1
b.ne .L_15
.L_0j:
add x28,x21,#1,lsl #12
add x28,x28,#0x500
Zk 26,6
.L_0k:
Zk 29,4
.L_0l:
Z3 14,19,26,7
Zk 15,0
.L_0t:
Z3 16,22,15,7
Zk 0,0
Zk 1,0
.irp off,0,8,16,24,32,40
ldr x2,[x14,#\off]
ldr x3,[x16,#\off]
Zc 4,2,3
smulh x5,x2,x3
adds x0,x0,x4
adc x1,x1,x5
.endr
cbz x27,.L_1f
Zk 6,64
Z7 6,6,27
lsr x0,x0,x27
lsl x7,x1,x6
orr x0,x0,x7
asr x1,x1,x27
.L_1f:
cbz x15,.L_0q
Z3 16,15,15,1
Zh 16,16,1
Z3 3,24,16,3
Zl 4,28
Z4 5,28,64
Zl 6,15
.L_0p:
ldr x8,[x3],#8
ldr x9,[x4],#8
ldr x10,[x5],#8
Zc 11,8,9
umulh x12,x8,x9
Zj 13,8,63
and x13,x13,x9
Z7 12,12,13
Zf 12,8,10,12
lsr x11,x11,#24
Zh 13,12,40
orr x11,x11,x13
Zj 12,12,24
Za 0,0,11
sbc x1,x1,x12
subs x6,x6,#1
b.ne .L_0p
.L_0q:
Z1 0,28,15
Z4 7,28,64
Z1 1,7,15
Z4 15,15,1
Zm 15,6
b.lt .L_0t
Zk 15,5
.L_0m:
Z0 0,28,15
Z4 7,28,64
Z0 1,7,15
Z0 2,25,15
Zk 3,0
bl .Lw47_div128_rnd
cbz x0,.L_0n
Zl 8,0
Z3 16,19,15,7
.irp off,0,16,32
ldp x9,x10,[x14,#\off]
ldp x11,x12,[x16,#\off]
Zg 9,8,11,9
Zg 10,8,12,10
stp x9,x10,[x14,#\off]
.endr
cbz x15,.L_0n
Z3 16,15,15,1
Zh 16,16,1
Z3 3,24,16,3
Zl 4,25
Zl 5,28
Z4 7,28,64
Zl 6,15
.L_0o:
ldr x9,[x3],#8
ldr x10,[x4],#8
Zc 9,9,10
Zj 9,9,24
Zc 10,8,9
smulh x11,x8,x9
ldr x12,[x5]
ldr x13,[x7]
Za 12,12,10
sbc x13,x13,x11
str x12,[x5],#8
str x13,[x7],#8
subs x6,x6,#1
b.ne .L_0o
.L_0n:
subs x15,x15,#1
b.ge .L_0m
subs x29,x29,#1
b.ne .L_0l
Z4 26,26,1
Zm 26,12
b.lt .L_0k
.L_0i:
Zk 28,3
Zm 3,0
Zk 5,2
csel x28,x5,x28,ne
Zm 3,2
b.ne .L_38
bl .L_3p
b .L_36
.L_38:
bl .L_3q
.L_36:
add x22,x21,#0x0F00
add x23,x21,#1,lsl #12
add x23,x23,#0x400
Zk 27,0
.L_3c:
Zl 29,27
Zk 24,1
.L_3a:
Zm 24,12
b.ge .L_3d
Z3 25,24,24,1
Zh 25,25,2
sub x26,x24,#1
.L_3g:
Zm 26,0
b.lt .L_3b
Z6 4,25,26
Z0 5,22,4
Vn
b.le .L_3h
Vg
cbz x6,.L_3h
Z3 7,19,24,7
Z3 8,19,26,7
.irp off,0,16,32,48,64,80
ldp x10,x11,[x7,#\off]
ldp x12,x13,[x8,#\off]
Zg 10,6,12,10
Zg 11,6,13,11
stp x10,x11,[x7,#\off]
.endr
sub x5,x5,x6,lsl #24
Z1 5,22,4
cbz x26,.L_3h
Z3 7,26,26,1
Zh 7,7,2
Z3 10,22,25,3
Z3 12,22,7,3
Zl 9,26
.L_3i:
ldr x11,[x10]
ldr x13,[x12],#8
Zg 11,6,13,11
str x11,[x10],#8
subs x9,x9,#1
b.ne .L_3i
.L_3h:
sub x26,x26,#1
b .L_3g
.L_3b:
sub x26,x24,#1
Vl
Zm 28,3
Zk 9,48
Zk 10,61
csel x9,x9,x10,eq
Zc 9,6,9
Zj 9,9,6
Zn 8,9
b.lt .L_3j
Z4 24,24,1
b .L_3a
.L_3j:
Z3 16,19,24,7
Z3 17,19,26,7
ld64b x0,[x16]
ld64b x8,[x17]
st64b x8,[x16]
st64b x0,[x17]
Z4 16,16,64
Z4 17,17,64
ld64b x0,[x16]
ld64b x8,[x17]
st64b x8,[x16]
st64b x0,[x17]
Z4 27,27,1
Zm 27,650
b.ge .L_37
Vl
Zm 8,0
b.le .L_3f
Vk
Z1 8,23,26
Z1 10,23,24
Z3 11,26,26,1
Zh 11,11,2
cbz x26,.L_3n
Z3 13,22,25,3
Z3 14,22,11,3
Zl 12,26
.L_3m:
ldr x0,[x13]
ldr x1,[x14]
str x1,[x13],#8
str x0,[x14],#8
subs x12,x12,#1
b.ne .L_3m
.L_3n:
Z1 9,22,4
Z4 12,24,1
Zm 12,12
b.ge .L_3l
Z3 13,12,12,1
Zh 13,13,2
Z6 14,13,26
Z6 15,13,24
Z3 14,22,14,3
Z3 15,22,15,3
.L_3k:
ldr x0,[x14]
ldr x1,[x15]
Zc 2,5,1
Zj 2,2,24
Z7 2,0,2
Zc 3,9,2
Zj 3,3,24
Z6 3,1,3
str x3,[x14],#96
str x2,[x15],#96
Z4 12,12,1
Zm 12,12
b.lt .L_3k
.L_3l:
Zm 10,256
b.lt .L_3f
tst x27,#63
b.ne .L_39
.L_3f:
bl .L_3q
.L_39:
Zm 24,1
sub x4,x24,#1
csel x24,x4,x24,gt
b .L_3a
.L_3d:
subs x28,x28,#1
b.eq .L_37
Zm 28,1
b.ne .L_3e
Z7 4,27,29
Zm 4,16
b.lt .L_37
.L_3e:
bl .L_3q
b .L_3c
.L_37:
Zl 0,27
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
ret
