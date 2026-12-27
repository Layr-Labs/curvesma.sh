.macro I a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro A4 a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro y a,b
str x\a,[sp,#\b]
.endm
.macro A6 a,b
ldr x\a,[sp,#\b]
.endm
.macro Ah a,b,c
str x\a,[x\b,#\c]
.endm
.macro A7 a,b,c
adcs x\a,x\b,x\c
.endm
.macro AM a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro Aq a,b
ldr x\a,[x\b]
.endm
.macro Ar a,b
ld64b x\a,[x\b]
.endm
.macro Ac a,b,c
ldr x\a,[x\b,x\c]
.endm
.macro Al a
mov x\a,xzr
.endm
.macro Ja
Aq 0,11
U5H 0
Aq 0,17
U5H 0
l 11,11,24
l 17,17,24
.endm
.macro Jc
Aq 0,11
U5H 0
l 11,11,24
Ai 16,16,1
n 1b
.endm
.macro H5b
A4 17,22,19,6
Ar 0,17
F 0,0,1
F 2,2,3
F 4,4,5
F 6,6,7
F 0,0,2
F 4,4,6
.endm
.macro H5c
Ar 0,17
F 8,0,1
F 9,2,3
F 10,4,5
F 11,6,7
F 8,8,9
F 10,10,11
F 8,8,10
.endm
.macro BF
W48UH
W48UH
W48UH
.endm
.macro KP4
Af 40,80
AG
H 48,96,9
AG
H 56,112,18
AG
H 64,128,27
AG
.endm
.macro Jd
j 19,19,20
b.mi 1f
P 19,19,21
.endm
.macro Je
A6 10,224
Ah 0,10,16
BL 272
.endm
.macro U5D
and x11,x10,#65535
lsr x10,x10,#16
A4 10,14,10,3
.endm
.macro U5I
A 14,7
neg x0,x7
tst x15,#1
csel x20,x0,x7,ne
.endm
.macro U5M
ldr x15,[x10],#8
staddb w13,[x15]
gY 11,11,1
.endm
.macro Qh
Ah 0,10,8
I 0,10,16
.endm
.macro U5O
N 0,1,27,0
N 2,3,27,16
N 4,5,27,32
.endm
.macro Sa
Ah 0,10,0
I 0,10,8
.endm
.macro U5P
J0 272
y 5,160
y 6,176
r 0,4,224
.endm
.macro Sb
A 14,5
mov w13,w6
.endm
.macro Sc
l 0,26,8
l 1,26,9
.endm
.macro U5Q
umulh x12,x16,x12
l 26,26,12
.endm
.macro Xg4
AM 16,16,0,53
A4 17,17,16,7
.endm
.macro Xg5
gw
B 8,9,17,64
A7 19,19,8
.endm
.macro Xg6
l 0,0,8
l 1,1,9
l 2,2,10
.endm
.macro AK a
Ai \a,\a,1
.endm
.macro AN a,b,c,d,e,f
gV \a,\b,\c,\d
B7 \a,\e,\f
.endm
.macro As a,b,c
adds \a,\a,\b
k \c
.endm
.macro W a,b
gY \a,\a,\b
.endm
.macro gP
V x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24
.endm
.macro BT
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
.endm
.macro BU
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
.endm
.arch armv8.7-a+ls64
.text
.macro N a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro G a,b,c
add x\a,x\b,x\c
.endm
.macro M a,b
mov x\a,x\b
.endm
.macro gY a,b,c
subs x\a,x\b,#\c
.endm
.macro t a,b,c,d,e
extr \a,\b,\c,\d
and \a,\a,\e
.endm
.macro AY n
.p2align 4
.globl \n
\n:
.endm
.macro gG
Q 0,0,1
Q 2,2,3
Q 4,4,5
Q 6,6,7
Q 0,0,2
.endm
.macro gO
gG
Q 4,4,6
.endm
.macro l a,c,e
add x\a,x\c,x\e
.endm
.macro P a,c,e
sub x\a,x\c,x\e
.endm
.macro Ai a,c,e
subs x\a,x\c,#\e
.endm
.macro j a,c,e
adds x\a,x\c,x\e
.endm
.macro Q a,c,e
orr x\a,x\c,x\e
.endm
.macro A a,c
mov x\a,x\c
.endm
.macro a a,c
mov x\a,#\c
.endm
.macro E a,c
cbz x\a,\c
.endm
.macro K a,c
cbnz x\a,\c
.endm
.macro L a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro B a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro J a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro r a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro B5 a,c
adr x\a,\c
.endm
.macro Aa a,c,e
add x\a,x\c,x\e,lsl #3
.endm
.macro e a
stp xzr,xzr,[x8,#\a]
.endm
.macro n a
b.ne \a
.endm
.macro m a
b.mi \a
.endm
.macro h a
b.hs \a
.endm
.macro c a
b.lo \a
.endm
.macro k a
b.eq \a
.endm
.macro gL
r 19,20,16
r 21,22,32
r 23,24,48
.endm
.macro J0 f
stp x29,x30,[sp,#-\f]!
gL
r 25,26,64
r 27,28,80
.endm
.macro gM
J 23,24,48
J 21,22,32
J 19,20,16
.endm
.macro BL f
J 27,28,80
J 25,26,64
gM
ldp x29,x30,[sp],#\f
.endm
.macro gA
gO
Q 0,0,4
Q 16,16,0
.endm
.macro MO p
ld64b x0,[x\p]
gA
.endm
.macro NO a,c,e,f
B 0,1,8,\a
B 2,3,8,\c
B 4,5,8,\e
B 6,7,8,\f
gA
.endm
.macro NZ a,c,e,f
e \a
e \c
e \e
e \f
.endm
.macro BX
staddb w10,[x3]
.endm
.macro Ba
staddb w10,[x4]
.endm
.macro Bd
staddb w10,[x5]
.endm
.macro Be
staddb w10,[x6]
.endm
.macro Xq4
BX
G 3,3,13
BX
G 3,3,15
BX
Ba
G 4,4,13
Ba
G 4,4,15
Ba
Bd
G 5,5,13
Bd
G 5,5,15
Bd
Be
.endm
.macro Bg
staddb w10,[x0]
.endm
.macro gH
Bg
G 0,0,13
Bg
G 0,0,15
Bg
.endm
.macro Bh
staddb w10,[x1]
.endm
.macro Bm
staddb w10,[x2]
.endm
.macro Xq5
add x9,x9,#64
gH
Bh
G 1,1,13
Bh
G 1,1,15
Bh
Bm
G 2,2,13
Bm
G 2,2,15
Bm
.endm
.macro Dy
staddb w10,[x7]
.endm
.macro Xq6
Xq5
Xq4
G 6,6,13
Be
G 6,6,15
Be
Dy
G 7,7,13
.endm
.macro Z2
Xq6
Dy
G 7,7,15
Dy
.endm
.macro Xs a,b,c
ld64b x0,[\c]
st64b x0,[\a]
stp x1,x0,[\b,#-16]!
stp x3,x2,[\b,#-16]!
stp x5,x4,[\b,#-16]!
stp x7,x6,[\b,#-16]!
add \c,\c,#64
add \a,\a,#64
.endm
.macro Za
Xs x19,x20,x21
Xs x22,x23,x24
.endm
.p2align 4
.globl w25_b15_snap_2par_ls64_asm
w25_b15_snap_2par_ls64_asm:
E 4,.L00
stp x19,x20,[sp,#-64]!
BT
M 19,0
A4 20,0,4,4
M 21,1
M 22,2
A4 23,2,4,4
M 24,3
M 25,4
W 25,64
c .L01
.p2align 4
.L02:
.rept 8
Za
.endr
W 25,64
h .L02
.L01:
As x25,#64,.Li
W 25,8
c .L03
.L04:
Za
W 25,8
h .L04
.L03:
As x25,#8,.Li
.L05:
ldr x0,[x21],#8
str x0,[x19],#8
str x0,[x20,#-8]!
ldr x1,[x24],#8
str x1,[x22],#8
str x1,[x23,#-8]!
W 25,1
n .L05
.Li:
BU
ldp x19,x20,[sp],#64
.L00:
ret
.macro Xqa a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ld64b x8,[\a]
adds \b,\b,x8
adcs \c,\c,x9
adcs \d,\d,x10
adcs \e,\e,x11
adcs \f,\f,x12
adcs \g,\g,x13
adcs \h,\h,x14
adcs \i,\i,x15
add \a,\a,#64
ld64b x8,[\a]
adcs \j,x8,xzr
adcs \k,x9,xzr
adcs \m,x10,xzr
adcs \n,x11,xzr
adcs \p,x12,xzr
adc \q,x13,xzr
.endm
.macro s a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ld64b x8,[\a]
adds \b,\b,x8
adcs \c,\c,x9
adcs \d,\d,x10
adcs \e,\e,x11
adcs \f,\f,x12
adcs \g,\g,x13
adcs \h,\h,x14
adcs \i,\i,x15
add \a,\a,#64
ld64b x8,[\a]
adcs \j,\j,x8
adcs \k,\k,x9
adcs \m,\m,x10
adcs \n,\n,x11
adcs \p,\p,x12
adc \q,\q,x13
.endm
.macro BV a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ldr x16,[x30,#\a]
add x16,x16,x25,lsl #7
s x16,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q
.endm
.p2align 4
.macro X1 a,b
add \a,\a,\b,lsl #6
ld64b x8,[\a]
G 0,26,8
G 1,26,9
G 2,26,10
G 3,26,11
G 4,26,12
G 5,26,13
G 6,26,14
.endm
.macro AL a,b
add x\a,x\a,x\b,lsl #6
ld64b x8,[x\a]
G 0,0,8
G 1,1,9
G 2,2,10
G 3,3,11
G 4,4,12
G 5,5,13
G 6,6,14
.endm
.macro AF a,b
ldp x8,x9,[x30,#\b]
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.p2align 4
.globl w25_pack14_p51_priv47_u384_ls64_asm
w25_pack14_p51_priv47_u384_ls64_asm:
E 2,.L09
sub sp,sp,#112
stp x19,x20,[sp,#0]
BT
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
M 7,2
M 27,0
M 28,1
M 29,3
M 30,4
.p2align 4
.Lw25p_w:
ldp x0,x1,[x28],#48
B 2,3,28,-32
B 4,5,28,-16
AM 26,0,0,55
t x19,x1,x0,#55,#0x7fffffffffff
t x20,x2,x1,#38,#0x7fffffffffff
t x21,x3,x2,#21,#0x7fffffffffff
AM 22,3,4,47
t x23,x4,x3,#51,#0x7fffffffffff
t x24,x5,x4,#34,#0x7fffffffffff
lsr x25,x5,#17
B 16,17,29,0
X1 x16,x19
AL 17,20
B 16,17,29,16
AL 16,21
AL 17,22
B 16,17,29,32
AL 16,23
AL 17,24
B 16,17,29,48
AL 16,25
AF 0,0
AF 1,16
AF 2,32
AF 3,48
AF 4,64
AF 5,80
AF 6,96
stp x0,x1,[x27],#112
N 2,3,27,-96
N 4,5,27,-80
Ah 6,27,-64
X1 x17,x19
B 16,17,29,64
AL 16,20
AL 17,21
B 16,17,29,80
AL 16,22
AL 17,23
B 16,17,29,96
AL 16,24
AL 17,25
AF 0,112
AF 1,128
AF 2,144
AF 3,160
AF 4,176
AF 5,192
AF 6,208
N 0,1,27,-56
N 2,3,27,-40
N 4,5,27,-24
Ah 6,27,-8
W 7,1
n .Lw25p_w
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
BU
ldp x19,x20,[sp,#0]
add sp,sp,#112
.L09:
ret
.p2align 4
.globl _w26_b15_apply_c3_fused_ls64_asm
_w26_b15_apply_c3_fused_ls64_asm:
subs x14,x1,x0
b.ls .L2
mov w10,w2
M 13,3
M 15,4
M 9,0
W 14,1024
c .L0a
.L0b:
.macro E2
ld64b x0,[x9]
.endm
.rept 16
E2
Z2
.endr
W 14,1024
h .L0b
.L0a:
As x14,#1024,.L2
W 14,64
c .L0c
.L0d:
E2
Z2
W 14,64
h .L0d
.L0c:
As x14,#64,.L2
.L0e:
ldr x0,[x9],#8
gH
W 14,8
n .L0e
.L2:
ret
.macro Xa a,b,c
subs x\a,x\b,#\c
.endm
.macro Az a
.p2align 4
.globl \a
\a:
.endm
.macro C a,c,e
add x\a,x\c,#\e
.endm
.macro F a,c,e
orr x\a,x\c,x\e
.endm
.macro Ak a,c,e
ldp x\a,x\c,[x8,#\e]
.endm
.macro Z a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro u a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro gF f
stp x29,x30,[sp,#-\f]!
Z 19,20,16
Z 21,22,32
Z 23,24,48
Z 25,26,64
Z 27,28,80
.endm
.macro Xk f
u 27,28,80
u 25,26,64
u 23,24,48
u 21,22,32
u 19,20,16
ldp x29,x30,[sp],#\f
.endm
.macro gE
F 0,0,1
F 2,2,3
F 4,4,5
F 6,6,7
F 0,0,2
F 4,4,6
.endm
.macro p
gE
F 16,0,4
.endm
.macro Xq7
gE
F 0,0,4
F 16,16,0
.endm
.macro i p
ld64b x0,[x\p]
Xq7
.endm
.macro SZ_MT p
st64b x20,[x\p]
.endm
.macro SZ_MA p
C \p,\p,768
.endm
.macro Ap q,a,c,e,f
\q \a
\q \c
\q \e
\q \f
.endm
.macro X9 q
Ap \q,8,9,10,11
Ap \q,12,13,14,15
Ap \q,19,28,29,30
.endm
.macro Y
tst x16,#0x8080808080808080
.endm
.macro gJ
ld64b x0,[x8]
p
i 9
i 10
i 11
Ap MO,12,13,14,15
.endm
.macro T h,y
gJ
Ap MO,19,28,29,30
Y
b.ne \h
\y:
X9 SZ_MT
X9 SZ_MA
.endm
.macro X g,o
and x16,x\g,#0x8080808080808080
cbz x16,1f
2:
rbit x13,x16
clz x13,x13
G 14,8,12
C 14,14,\o
add x14,x14,x13,lsr #3
str w14,[x10,x11,lsl #2]
C 11,11,1
sub x13,x16,#1
ands x16,x16,x13
b.ne 2b
1:
.endm
.macro Xc
X 0,0
X 1,8
X 2,16
X 3,24
X 4,32
X 5,40
X 6,48
X 7,56
.endm
.macro R a,c,k
\a:
adr x16,\c
mov x0,x8
mov x1,#\k
b .L0f
.endm
.macro Xh a,c,e,f
stp xzr,xzr,[x8,#\a]
stp xzr,xzr,[x8,#\c]
stp xzr,xzr,[x8,#\e]
stp xzr,xzr,[x8,#\f]
.endm
.macro Xb a
\a -448,-432,-416,-400
\a -384,-368,-352,-336
\a -320,-304,-288,-272
\a -256,-240,-224,-208
\a -192,-176,-160,-144
\a -128,-112,-96,-80
\a -64,-48,-32,-16
\a 0,16,32,48
\a 64,80,96,112
\a 128,144,160,176
\a 192,208,224,240
\a 256,272,288,304
\a 320,336,352,368
\a 384,400,416,432
\a 448,464,480,496
.endm
.macro o h,y
Ak 0,1,-512
Ak 2,3,-496
Ak 4,5,-480
Ak 6,7,-464
p
Xb NO
Y
b.ne \h
\y:
Xh -512,-496,-480,-464
Xb NZ
C 8,8,1024
.endm
.macro q a,c
\a:
adr x15,\c
b .L0g
.endm
.macro SZ_AC8
Ak 0,1,0
Ak 2,3,16
Ak 4,5,32
Ak 6,7,48
.endm
.macro SZ_LD8
ld64b x0,[x8]
.endm
.macro Ay u
5:
\u
F 13,0,1
F 14,2,3
F 16,4,5
F 13,13,14
F 14,6,7
F 16,16,14
F 16,16,13
Y
b.eq 6f
Xc
6:
C 8,8,64
Xa 9,9,1
b.ne 5b
.endm
Az w27_scanzero_12x8_ls64_asm
.macro AZ a
Xa 17,17,\a
.endm
.macro g a
adds x17,x17,\a
.endm
E 0,.Lj
E 1,.Lj
gF 192
P 4,3,0
Z 2,4,96
str xzr,[sp,#112]
M 17,1
.irp k,20,21,22,23,24,25,26,27
mov x\k,#0
.endr
M 8,0
AZ 12
c .L0h
C 9,8,64
C 10,9,64
C 11,10,64
C 12,11,64
C 13,12,64
C 14,13,64
C 15,14,64
C 19,15,64
C 28,19,64
C 29,28,64
C 30,29,64
AZ 84
c .L0i
.p2align 4
.L0j:
T .L06,.L07
T .L08,.L0y
T .L0z,.L0A
T .L0B,.L0C
T .L0D,.L0E
T .L0F,.L0G
T .L0H,.L0I
T .L0J,.L0K
AZ 96
h .L0j
.L0i:
g #84
c .L0k
.p2align 4
.L0l:
T .L0L,.L0M
AZ 12
h .L0l
.L0k:
g #12
k .L0
AZ 8
c .L0m
gJ
Y
n .L0N
.L0n:
Ap SZ_MT,8,9,10,11
Ap SZ_MT,12,13,14,15
C 8,8,512
E 17,.L0
b .Ld
.L0h:
g #12
k .L0
b .Ld
.L0m:
g #8
k .L0
.Ld:
SZ_LD8
p
Y
n .L0o
.L0p:
SZ_MT 8
C 8,8,64
AZ 1
n .Ld
.L0:
A6 0,112
Xk 192
ret
.Lj:
a 0,0
ret
R .L06,.L07,12
R .L08,.L0y,12
R .L0z,.L0A,12
R .L0B,.L0C,12
R .L0D,.L0E,12
R .L0F,.L0G,12
R .L0H,.L0I,12
R .L0J,.L0K,12
R .L0L,.L0M,12
R .L0N,.L0n,8
.L0o:
adr x16,.L0p
M 0,8
a 1,1
.L0f:
Z 8,9,120
Z 10,11,136
Z 12,13,152
Z 14,16,168
M 8,0
M 9,1
u 10,12,96
A6 11,112
Ay SZ_LD8
y 11,112
u 14,16,168
u 12,13,152
u 10,11,136
u 8,9,120
br x16
Az w27_scanzero_64l_nols64_asm
E 0,.Lk
E 1,.Lk
gF 112
P 12,3,0
M 10,2
a 11,0
M 17,1
C 8,0,512
AZ 64
c .L0q
.p2align 4
.L0r:
o .L0O,.L0P
o .L0Q,.L0R
o .L0S,.L0T
o .L0U,.L0V
AZ 64
h .L0r
.L0q:
g #64
AZ 16
c .L0s
.p2align 4
.L0t:
o .L0W,.L0X
AZ 16
h .L0t
.L0s:
sub x8,x8,#512
g #16
k .L0u
.L0v:
SZ_AC8
p
Y
n .L0w
.L0x:
Xh 0,16,32,48
C 8,8,64
AZ 1
n .L0v
.L0u:
M 0,11
Xk 112
ret
.Lk:
a 0,0
ret
q .L0O,.L0P
q .L0Q,.L0R
q .L0S,.L0T
q .L0U,.L0V
q .L0W,.L0X
.L0g:
Z 8,9,96
sub x8,x8,#512
a 9,16
Ay SZ_AC8
u 8,9,96
br x15
.L0w:
SZ_AC8
Xc
b .L0x
.macro KH a
.p2align 4
.globl w30_\a
w30_\a:
.Lq\a:
.endm
.macro KC_ls64
C 9,9,64
E2
.endm
.macro KC_nols64
C 9,9,64
B 0,1,9,0
B 2,3,9,16
B 4,5,9,32
B 6,7,9,48
.endm
.macro KC_m80
KC_nols64
.endm
.macro KTd_ls64
KC_ls64
br x0
.endm
.macro KTd_nols64
KC_nols64
br x0
.endm
.macro KTd_v80
KTd_nols64
.endm
.macro KTe_ls64
br x29
.endm
.macro KTe_nols64
br x29
.endm
.macro KTe_v80
br x29
.endm
.macro KPL a,r,n
ldadd \r,x0,[\a]
.endm
.macro KPV a,r,n
ldr x0,[\a]
C 8,0,\n
str x8,[\a]
.endm
.macro AU m,o,a,b
\o \a,x24,\a
\o \b,x25,\b
KP\m \a,x21,8
str \b,[x0]
.endm
.macro d m,o,a,b,c
\o \a,x24,\a
KP\m \a,x12,16
\o \b,x25,\b
\o \c,x25,\c
stp \b,\c,[x0]
.endm
.macro E3 m,o,a,b,c,d
\o \a,x24,\a
KP\m \a,x13,24
\o \b,x25,\b
\o \c,x25,\c
\o \d,x25,\d
stp \b,\c,[x0]
str \d,[x0,#16]
.endm
.macro BS o
\o x2,x25,x2
\o x3,x25,x3
\o x4,x25,x4
\o x5,x25,x5
.endm
.macro BP o,b
BS \o
stp x2,x3,[\b]
stp x4,x5,[\b,#16]
.endm
.macro BQ o,b
BP \o,\b
\o x6,x25,x6
\o x7,x25,x7
stp x6,x7,[\b,#32]
.endm
.macro X0 m,o
\o x1,x24,x1
KP\m x1,x19,32
BP \o,x0
.endm
.macro Xg7 m,o
\o x1,x24,x1
KP\m x1,x26,40
BP \o,x0
\o x6,x25,x6
str x6,[x0,#32]
.endm
.macro Xp0 m,o
\o x1,x24,x1
KP\m x1,x27,48
BQ \o,x0
.endm
.macro KHL o,n
\o x1,x24,x1
a 0,\n
ldadd x0,x8,[x1]
BQ \o,x8
.endm
.macro KHV o,n
\o x1,x24,x1
Aq 8,1
C 0,8,\n
str x0,[x1]
BQ \o,x8
.endm
.macro Xq0 o
\o x1,x25,x1
BS \o
\o x6,x25,x6
\o x7,x25,x7
N 1,2,8,48
N 3,4,8,64
N 5,6,8,80
str x7,[x8,#96]
.endm
.macro Xpa o,a
KC_\a
\o x0,x25,x0
\o x1,x25,x1
BS \o
\o x6,x25,x6
\o x7,x25,x7
N 0,1,8,48
N 2,3,8,64
N 4,5,8,80
N 6,7,8,96
.endm
.macro KY_ls64
KC_ls64
A 8,1
br x8
.endm
.macro KY_nols64
C 1,9,64
br x2
.endm
.macro KY_m80
KY_nols64
.endm
.macro BK m,s,o,t,i
KH \s\()_c6\t
Xp0 \m,\o
KT\t
KH \s\()_c5\t
Xg7 \m,\o
KT\t
KH \s\()_c41\t
X0 \m,\o
AU \m,\o,x6,x7
KT\t
KH \s\()_c4\t
X0 \m,\o
KT\t
KH \s\()_c32\t
E3 \m,\o,x1,x2,x3,x4
d \m,\o,x5,x6,x7
KT\t
KH \s\()_c31\t
E3 \m,\o,x1,x2,x3,x4
AU \m,\o,x5,x6
KT\t
KH \s\()_c3\t
E3 \m,\o,x1,x2,x3,x4
KT\t
KH \s\()_c22\t
d \m,\o,x1,x2,x3
d \m,\o,x4,x5,x6
KT\t
KH \s\()_c211\t
d \m,\o,x1,x2,x3
AU \m,\o,x4,x5
AU \m,\o,x6,x7
KT\t
KH \s\()_c21\t
d \m,\o,x1,x2,x3
AU \m,\o,x4,x5
KT\t
KH \s\()_c2\t
d \m,\o,x1,x2,x3
KT\t
KH \s\()_c13\t
AU \m,\o,x1,x2
AU \m,\o,x3,x4
AU \m,\o,x5,x6
KT\t
KH \s\()_c12\t
AU \m,\o,x1,x2
AU \m,\o,x3,x4
KT\t
KH \s\()_c11\t
AU \m,\o,x1,x2
KT\t
KH \s\()_h13\t
KH\m \o,104
KT\t
KH \s\()_k7\t
Xq0 \o
KT\t
KH \s\()_h14c8\t
KH\m \o,112
Xpa \o,\i
KT\t
KH \s\()_c1hyb\t
KY_\i
.endm
.macro J3 m,t,i
BK \m,p,add,d\t,\i
BK \m,p,add,e\t,\i
BK \m,n,sub,d\t,\i
BK \m,n,sub,e\t,\i
.endm
J3 L,_ls64,ls64
J3 L,_nols64,nols64
J3 V,_v80,m80
AY w30_polx_7d_get_stub_ptr
cmp x0,#215
b.hi .Lqb
B5 2,.Lqj
ldrsw x3,[x2,x0,lsl #2]
l 0,2,3
ret
.Lqb:
a 0,0
ret
.macro D a
.long .Lq\a-.Lqj
.endm
.macro BJ s,t
D \s\()_c6\t
D \s\()_c5\t
D \s\()_c41\t
D \s\()_c4\t
D \s\()_c32\t
D \s\()_c31\t
D \s\()_c3\t
D \s\()_c22\t
D \s\()_c211\t
D \s\()_c21\t
D \s\()_c2\t
D \s\()_c13\t
D \s\()_c12\t
D \s\()_c11\t
D \s\()_h13\t
D \s\()_k7\t
D \s\()_h14c8\t
D \s\()_c1hyb\t
.endm
.macro BR t
BJ p,d\t
BJ p,e\t
BJ n,d\t
BJ n,e\t
.endm
.p2align 2
.Lqj:
BR _ls64
BR _nols64
BR _v80
.macro gI
gG
Q 4,4,6
Q 16,16,0
Q 16,16,4
j 19,19,20
m 1f
P 19,19,21
.endm
.macro BY
add x17,x22,x19,lsl #6
ld64b x0,[x17]
gI
1:
.endm
.macro gZ
and x8,x0,#0xffff
lsr x9,x0,#16
Aa 9,14,9
.endm
.macro gK
ldr x10,[x9],#8
staddb w13,[x10]
Ai 8,8,1
.endm
.macro BC
add x17,x22,x24,lsl #6
a 15,8
2:
ldr x0,[x17],#8
E 0,3f
gZ
4:
gK
n 4b
3:
Ai 15,15,1
n 2b
.endm
AY w32_b15_unfold_full8_ls64_asm
E 3,.Ly8
stp x29,x30,[sp,#-64]!
gL
.macro gN
P 19,0,2
A 20,1
A 21,2
A 12,3
.endm
gN
A4 22,4,2,6
Sb
Ai 12,12,8
c .Lyb
.p2align 4
.Ly6:
A 24,19
a 16,0
.rept 8
BY
.endr
K 16,.Ly9
.Ly7:
Ai 12,12,8
h .Ly6
.Lyb:
As x12,#8,.Ly5
A 24,19
.Lyc:
BC
j 24,24,20
m 5f
P 24,24,21
5:
AK 12
n .Lyc
A 19,24
b .Ly5
.Ly9:
a 23,8
.Lya:
BC
j 24,24,20
m 6f
P 24,24,21
6:
AK 23
n .Lya
b .Ly7
.Ly5:
l 0,19,21
gM
ldp x29,x30,[sp],#64
.Ly8:
ret
.macro BZ
L 0,22,19
L 1,23,19
L 2,24,19
L 3,25,19
L 4,26,19
L 5,27,19
L 6,28,19
L 7,15,19
gI
1:
.endm
.macro U a
L 0,\a,17
E 0,2f
gZ
3:
gK
n 3b
2:
.endm
.macro Xr
U 22
U 23
U 24
U 25
U 26
U 27
U 28
U 15
.endm
AY w32_b15_unfold_8tab_dir_asm
E 3,.Lyg
J0 96
gN
Sb
B 22,23,4,0
B 24,25,4,16
B 26,27,4,32
B 28,15,4,48
Aa 22,22,21
Aa 23,23,21
Aa 24,24,21
Aa 25,25,21
Aa 26,26,21
Aa 27,27,21
Aa 28,28,21
Aa 15,15,21
Ai 12,12,8
c .Lyj
.p2align 4
.Lye:
A 17,19
a 16,0
.rept 8
BZ
.endr
K 16,.Lyh
.Lyf:
Ai 12,12,8
h .Lye
.Lyj:
As x12,#8,.Lyd
A 17,19
.Lyk:
Xr
j 17,17,20
m 4f
P 17,17,21
4:
AK 12
n .Lyk
A 19,17
b .Lyd
.Lyh:
a 11,8
.Lyi:
Xr
j 17,17,20
m 5f
P 17,17,21
5:
AK 11
n .Lyi
b .Lyf
.Lyd:
l 0,19,21
BL 96
.Lyg:
ret
.macro BW
umulh x12,x14,x15
l 26,26,12
umulh x12,x17,x16
l 26,26,12
ubfx x15,x14,#0,#52
.endm
.macro BH
add x16,x16,x15,lsl #7
.endm
.macro Xr6 a,b,c,d,e,f,g,h,i,j,k,m,n,p
ldp x14,x17,[x28],#112
B 15,16,29,0
BW
lsr x25,x14,#52
ldr x16,[x30,#0]
BH
Xqa x16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
.endm
.macro BI a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r,s,t
ldp x14,x17,[x28,#\a]
ldp x15,x16,[x29,#\b]
BW
lsr x14,x14,#52
orr x25,x25,x14,lsl #\d
ldr x16,[x30,#\c]
BH
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro Xr5 a,b,c,e,f,g,h,i,j,k,m,n,p,q,r,s,t
ldp x14,x17,[x28,#\a]
ldp x15,x16,[x29,#\b]
BW
lsr x25,x14,#52
ldr x16,[x30,#\c]
BH
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro f a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r
ubfx x15,x17,#0,#52
lsr x14,x17,#52
orr x25,x25,x14,lsl #\b
ldr x16,[x30,#\a]
BH
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro Xr4 a,c,d,e,f,g,h,i,j,k,m,n,p,q,r
ubfx x15,x17,#0,#52
lsr x25,x17,#52
ldr x16,[x30,#\a]
BH
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro V a,b,c,d,e,f,g,h,i,j,k,m,n,p
mov x26,#32
Xr6 \a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 8,6,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BI -96,16,16,13,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 24,20,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BI -80,32,32,27,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BV 112,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xr4 40,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BI -64,48,48,7,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 56,15,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BI -48,64,64,23,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 72,31,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BV 120,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xr5 -32,80,80,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 88,8,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BI -16,96,96,16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 104,24,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BV 128,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
lsr x26,x26,#56
C 16,29,128
add x16,x16,x26,lsl #7
ld64b x8,[x16]
subs \a,\a,x8
sbcs \b,\b,x9
sbcs \c,\c,x10
sbcs \d,\d,x11
sbcs \e,\e,x12
sbcs \f,\f,x13
sbcs \g,\g,x14
sbcs \h,\h,x15
C 16,16,64
ld64b x8,[x16]
sbcs \i,\i,x8
sbcs \j,\j,x9
sbcs \k,\k,x10
sbcs \m,\m,x11
sbcs \n,\n,x12
sbc \p,\p,x13
stp \a,\b,[x27],#16
stp \c,\d,[x27],#16
stp \e,\f,[x27],#16
.endm
.p2align 4
.globl w32_crt14_p51_priv52_u384_ls64_asm
w32_crt14_p51_priv52_u384_ls64_asm:
E 1,.Ly4
sub sp,sp,#128
Z 19,20,0
BT
Z 27,28,64
Z 29,30,80
y 1,96
A 27,0
A 28,2
A 29,3
A 30,4
Al 0
Al 1
Al 2
Al 3
Al 4
Al 5
Al 6
Al 7
.macro z
ldr x16,[sp,#96]
.endm
z
cmp x16,#7
c .Lw32c14_t1
.p2align 4
.Lw32c14_w:
gP
V x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5
V x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22
V x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3
V x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20
V x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1
V x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7
z
sub x16,x16,#7
y 16,96
cmp x16,#7
h .Lw32c14_w
.Lw32c14_t1:
z
E 16,.Ly1
.Ly0:
gP
A 0,6
A 1,7
A 2,19
A 3,20
A 4,21
A 5,22
A 6,23
A 7,24
z
W 16,1
y 16,96
n .Ly0
.Ly1:
U5O
N 6,7,27,48
u 29,30,80
u 27,28,64
BU
u 19,20,0
add sp,sp,#128
.Ly4:
ret
.macro W48UH
H5b
F 0,0,4
F 16,16,0
Jd
1:
.endm
.p2align 4
.globl w48_b15_unfold_hi_ls64_asm
w48_b15_unfold_hi_ls64_asm:
E 3,.L9
stp x29,x30,[sp,#-64]!
Z 19,20,16
Z 21,22,32
Z 23,24,48
P 19,0,2
A 20,1
A 21,2
A 12,3
A4 22,4,2,6
Sb
W 12,16
c .L6
.p2align 4
.L8:
A 24,19
H5b
F 16,0,4
Jd
1:
BF
BF
BF
BF
BF
K 16,.L3
.L7:
W 12,16
h .L8
.L6:
As x12,#16,.L4
.Lh:
A4 17,22,19,6
H5c
E 8,.Ll
a 9,0
.Ln:
ldr x10,[x17,x9,lsl #3]
E 10,.Lf
U5D
.Lg:
U5M
n .Lg
.Lf:
C 9,9,1
cmp x9,#8
b.lt .Ln
.Ll:
Jd
1:
W 12,1
n .Lh
.L4:
l 0,19,21
u 23,24,48
u 21,22,32
u 19,20,16
ldp x29,x30,[sp],#64
.L9:
ret
.L3:
a 23,16
.Lm:
A4 17,22,24,6
H5c
E 8,.Lb
a 9,0
.Le:
ldr x10,[x17,x9,lsl #3]
E 10,.L5
U5D
.La:
U5M
n .La
.L5:
C 9,9,1
cmp x9,#8
b.lt .Le
.Lb:
j 24,24,20
b.mi 1f
P 24,24,21
1:
W 23,1
n .Lm
b .L7
.macro v a,b
B 8,9,30,\b
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.macro gr
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
.endm
.macro gu
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp,#0]
add sp,sp,#96
.endm
.macro gw
Ar 8,17
j 0,0,8
A7 1,1,9
A7 2,2,10
A7 3,3,11
A7 4,4,12
A7 5,5,13
A7 6,6,14
A7 7,7,15
.endm
.macro AG
Xg5
adc x20,x20,x9
.endm
.macro S
Xg5
A7 20,20,9
B 8,9,17,80
A7 21,21,8
adc x22,x22,x9
.endm
.macro O
gw
C 17,17,64
Ar 8,17
A7 19,19,8
A7 20,20,9
A7 21,21,10
A7 22,22,11
A7 23,23,12
adc x24,x24,x13
.endm
.macro La
Ar 8,17
A 0,8
A 1,9
A 2,10
A 3,11
A 4,12
A 5,13
A 6,14
A 7,15
B 19,20,17,64
.endm
.macro Lb
La
ldp x21,x22,[x17,#80]
.endm
.macro Lc
Lb
ldp x23,x24,[x17,#96]
.endm
.macro J4
stp x0,x1,[x27,#0]
stp x2,x3,[x27,#16]
stp x4,x5,[x27,#32]
stp x6,x7,[x27,#48]
stp x19,x20,[x27,#64]
.endm
.macro J5
J4
stp x21,x22,[x27,#80]
.endm
.macro gn
J5
stp x23,x24,[x27,#96]
.endm
.macro Af o,m
I 16,28,\o
B 17,12,29,\m
U5Q
AM 25,16,53,9
Xg4
.endm
.macro H o,m,s
I 16,28,\o
B 17,12,29,\m
U5Q
AM 12,16,53,9
orr x25,x25,x12,lsl #\s
Xg4
.endm
.macro Ab m
I 17,29,\m
A4 17,17,25,7
.endm
.macro Aw m
lsr x26,x26,#59
I 17,29,\m
A4 17,17,26,7
.endm
.macro Xch g
.p2align 4
.globl w32_crt\g\()_p612_priv53_ls64_asm
w32_crt\g\()_p612_priv53_ls64_asm:
cbz x1,.Lc\g\()r
gr
A 30,1
A 27,0
A 28,2
A 29,3
.p2align 4
.Lc\g\()l:
a 26,64
.endm
.macro Xct g,a,b
C 27,27,\a
C 28,28,\b
W 30,1
b.ne .Lc\g\()l
gu
.Lc\g\()r:
ret
.endm
.macro Xz6 t,x
add \t,\t,\x,lsl #6
ld64b x8,[\t]
Sc
l 2,26,10
l 3,26,11
l 4,26,12
l 5,26,13
l 6,26,14
.endm
.macro Am t,x
add \t,\t,\x,lsl #6
ld64b x8,[\t]
Xg6
l 3,3,11
l 4,4,12
l 5,5,13
l 6,6,14
.endm
.macro BE
v 0,0
v 1,16
v 2,32
v 3,48
v 4,64
v 5,80
v 6,96
.endm
.macro BO
U5O
Ah 6,27,48
.endm
.macro Xph g,w
.p2align 4
.globl w32_pack_g\g\()_bw\w\()_p612_priv49_ls64_asm
w32_pack_g\g\()_bw\w\()_p612_priv49_ls64_asm:
cbz x2,.Lp\g\()_\w\()r
gr
A 7,2
A 27,0
A 28,1
A 29,3
A 30,4
.p2align 4
.Lp\g\()_\w\()l:
.endm
.macro Xpt g,w,b
C 27,27,\b
W 7,1
b.ne .Lp\g\()_\w\()l
gu
.Lp\g\()_\w\()r:
ret
.endm
.macro gz o,x
I 16,29,\o
add x16,x16,\x,lsl #6
Ar 8,16
Sc
l 2,26,10
.endm
.macro BA o,x
I 16,29,\o
add x16,x16,\x,lsl #6
Ar 8,16
Xg6
.endm
.macro ha o,x
gz \o,\x
l 3,26,11
.endm
.macro BB o,x
BA \o,\x
l 3,3,11
.endm
.macro hd o,x
ha \o,\x
l 4,26,12
.endm
.macro Ax o,x
BB \o,\x
l 4,4,12
.endm
.macro he o,x
hd \o,\x
l 5,26,13
.endm
.macro Ao o,x
Ax \o,\x
l 5,5,13
.endm
.macro Xz7 o,x
he \o,\x
l 6,26,14
.endm
.macro B1 o,x
Ao \o,\x
l 6,6,14
.endm
.macro Xg4b
B 16,17,29,0
Xz6 x16,x19
Am x17,x20
B 16,17,29,16
Am x16,x21
Am x17,x22
.endm
.macro Xz4
Xg4b
BE
BO
.endm
.macro gx
Xg4b
I 16,29,32
Am x16,x23
BE
BO
.endm
.macro Xg6b
Xg4b
B 16,17,29,32
Am x16,x23
Am x17,x24
.endm
.macro Xz5
Xg6b
BE
BO
.endm
.macro gy
Xg6b
BE
I 16,29,48
Am x16,x25
BE
BO
.endm
.macro H0a
v 0,112
v 1,128
v 2,144
.endm
.macro H0b
H0a
v 3,160
.endm
.macro H0c
H0b
v 4,176
.endm
.macro J8
H0c
v 5,192
.endm
.macro H5a
J8
v 6,208
.endm
.macro gQ m
Af 0,0
La
H 8,16,9
AG
H 16,32,18
AG
H 24,48,27
AG
H 32,64,36
AG
Ab \m
AG
.endm
.macro gR m
Af 0,0
Lb
H 8,16,9
S
H 16,32,18
S
H 24,48,27
S
H 32,64,36
S
Ab \m
S
.endm
.macro gS m
Af 0,0
Lc
H 8,16,9
O
H 16,32,18
O
H 24,48,27
O
H 32,64,36
O
Ab \m
O
.endm
.macro Xr7 m
KP4
H 72,144,36
AG
Ab \m
AG
.endm
.macro gT m
Af 40,80
S
H 48,96,9
S
H 56,112,18
S
H 64,128,27
S
H 72,144,36
S
Ab \m
S
.endm
.macro gU m
Af 40,80
O
H 48,96,9
O
H 56,112,18
O
H 64,128,27
O
H 72,144,36
O
Ab \m
O
.endm
.macro gX
Af 80,160
O
H 88,176,9
O
H 96,192,18
O
.endm
.macro Av a,b
add x\a,x\a,#\b
.endm
.macro B6
ubfx x26,x0,#0,#60
extr x19,x1,x0,#60
.endm
.macro B7 a,b,c
ubfx x\a,x\a,#\b,#\c
.endm
.macro gV a,b,c,d
extr x\a,x\b,x\c,#\d
.endm
.macro Au
ldp x0,x1,[x28,#0]
ldp x2,x3,[x28,#16]
.endm
.macro J1
B7 19,0,49
AN 20,2,1,45,0,49
AN 21,3,2,30,0,49
AM 22,3,15,49
.endm
.macro J2
ldp x8,x9,[x16]
add x0,x0,x8
add x1,x1,x9
.endm
.macro Xs7
BA 56,x21
BA 64,x22
BA 72,x23
H0a
N 0,1,27,56
Ah 2,27,72
.endm
.macro gW
B6
B7 19,0,46
AN 20,2,1,42,0,46
AN 21,3,2,24,0,46
.endm
.macro BN
N 0,1,27,56
N 2,3,27,72
.endm
.macro Xz0
he 56,x19
Ao 64,x20
Ao 72,x21
Ao 80,x22
Ao 88,x23
Ao 96,x24
J8
Ao 104,x25
J8
BN
stp x4,x5,[x27,#88]
.endm
Xch 9
gQ 144
KP4
Ab 152
AG
Aw 160
AG
J4
Xct 9,80,72
Xch 10
gQ 160
Xr7 168
Aw 176
AG
J4
Xct 10,80,80
Xch 11
gR 176
gT 184
Af 80,160
S
Ab 192
S
Aw 200
S
J5
Xct 11,96,88
Xch 12
gR 192
gT 200
Af 80,160
S
H 88,176,9
S
Ab 208
S
Aw 216
S
J5
Xct 12,96,96
Xch 13
gS 208
gU 216
gX
Ab 224
O
Aw 232
O
gn
Xct 13,112,104
Xch 14
gS 224
gU 232
gX
H 104,208,27
O
Ab 240
O
Aw 248
O
gn
Xct 14,112,112
Xph 9,256
Au
Av 28,32
B6
J1
Xz4
I 16,29,32
A4 16,16,19,6
ldp x8,x9,[x16]
Sc
I 16,29,40
A4 16,16,20,6
J2
I 16,29,48
A4 16,16,21,6
J2
I 16,29,56
A4 16,16,22,6
J2
v 0,112
v 1,128
N 0,1,27,56
Xpt 9,256,72
Xph 10,288
Au
ldr w4,[x28,#32]
Av 28,36
gW
AM 22,3,6,45
AN 23,4,3,51,0,45
gx
gz 40,x19
BA 48,x20
Xs7
Xpt 10,288,80
Xph 11,304
Au
ldr w4,[x28,#32]
ldrh w16,[x28,#36]
orr x4,x4,x16,lsl #32
Av 28,38
B6
J1
AM 23,4,0,48
gx
ha 40,x19
BB 48,x20
BB 56,x21
BB 64,x22
BB 72,x23
H0b
BN
Xpt 11,304,88
Xph 12,336
Au
I 4,28,32
ldrh w5,[x28,#40]
Av 28,42
gW
AM 22,3,6,46
AN 23,4,3,52,0,46
AN 24,5,4,34,0,46
Xz5
hd 48,x19
Ax 56,x20
Ax 64,x21
Ax 72,x22
Ax 80,x23
Ax 88,x24
H0c
BN
Ah 4,27,88
Xpt 12,336,96
Xph 13,384
Au
B 4,5,28,32
Av 28,48
B6
B7 19,0,47
AN 20,2,1,43,0,47
AN 21,3,2,26,0,46
AM 22,3,8,46
AN 23,4,3,54,0,46
AN 24,5,4,36,0,46
AM 25,5,18,46
gy
Xz0
Xpt 13,384,104
Xph 14,400
Au
B 4,5,28,32
ldrh w6,[x28,#48]
Av 28,50
B6
J1
AM 23,4,0,48
gV 24,5,4,48
B7 24,0,48
AN 25,6,5,32,0,48
gy
Xz7 56,x19
B1 64,x20
B1 72,x21
B1 80,x22
B1 88,x23
B1 96,x24
H5a
B1 104,x25
H5a
BN
N 4,5,27,88
Ah 6,27,104
Xpt 14,400,112
.macro B8 b,d
Aq 0,\b
Ac 1,\b,24
Ac 2,\b,25
Ac 3,\b,26
Ac 4,\b,27
Ac 5,\b,28
Ac 6,\b,29
Ac 7,\b,30
gO
Q \d,0,4
.endm
.macro J6 b,d
Aq 0,\b
Ac 1,\b,24
Ac 2,\b,25
Ac 3,\b,26
Q 0,0,1
Q 2,2,3
Q \d,0,2
.endm
.macro U5H g
E \g,9f
and x1,x\g,#65535
lsr x2,x\g,#16
J 3,4,160
ldr w5,[sp,#176]
Aa 2,3,2
8:
ldr x6,[x2],#8
l 6,6,4
ldrb w7,[x6]
add w7,w7,w5
strb w7,[x6]
AK 1
n 8b
9:
.endm
.macro Xz3
A 24,20
l 25,24,20
l 26,25,20
l 27,26,20
l 28,27,20
l 29,28,20
l 30,29,20
l 14,30,20
.endm
.macro gp z
A6 22,152
E 22,\z
J 1,2,136
madd x6,x22,x1,x0
udiv x7,x6,x2
msub x6,x7,x2,x6
y 6,248
J 19,20,96
J 21,13,112
A6 12,128
Xz3
udiv x15,x22,x19
msub x16,x15,x19,x22
A 17,0
A 22,4
l 23,22,21
sub x23,x23,#8
.endm
.macro go
Aa 11,22,17
cmp x16,#0
cset x0,ne
l 8,15,0
P 16,16,0
r 15,16,184
r 17,19,200
A 19,8
.endm
.macro gq
tst x20,x20
P 9,23,11
P 10,11,22
csel x9,x9,x10,pl
udiv x9,x9,x13
C 9,9,1
cmp x9,x19
csel x9,x19,x9,hi
P 19,19,9
.endm
.macro U5N d
J 15,16,184
J 17,19,200
J 1,2,136
l 17,17,1
cmp x17,x2
c 1f
P 17,17,2
1:
AK 19
n \d
A6 0,248
.endm
.macro U5C lb,tg
B5 16,\lb
y 16,216
b \tg
\lb:
.endm
.macro U5Z r0,c0
E 3,\r0
J0 272
y 5,160
y 7,176
r 0,4,224
y 6,240
B5 16,\c0
b _w52_cf
\c0:
.endm
.p2align 4
_w52_cf:
r 1,2,136
y 3,152
lsr x9,x3,#5
cmp x9,#32
a 10,32
csel x9,x10,x9,hi
a 10,1
cmp x9,#1
csel x9,x10,x9,lo
A 10,2
A 11,1
a 12,0
a 13,1
a 19,1
A 20,1
A 14,1
P 6,2,1
cmp x6,x14
h .LV
A 14,6
neg x20,x6
.LV:
a 15,1
.LW:
E 11,.L1
udiv x6,x10,x11
msub x7,x6,x11,x10
madd x8,x6,x13,x12
cmp x8,x9
b.hi .LY
E 7,.L1
cmp x7,x14
h .LX
A 19,8
U5I
.LX:
A 10,11
A 11,7
A 12,13
A 13,8
eor x15,x15,#1
b .LW
.LY:
P 6,9,12
udiv x6,x6,x13
E 6,.L1
msub x7,x6,x11,x10
E 7,.L1
cmp x7,x14
h .L1
madd x19,x6,x13,x12
U5I
.L1:
lsl x20,x20,#3
lsl x21,x2,#3
lsl x14,x14,#3
neg x15,x21
tst x20,x20
csel x15,x15,x21,pl
r 19,20,96
r 21,14,112
y 15,128
br x16
.p2align 4
_w52_u1:
y 5,168
gp .LO
.LJ:
go
.LL:
gq
lsr x8,x9,#4
E 8,.Ls
sub x9,x9,x8,lsl #4
.p2align 4
.Lt:
B8 11,15
l 10,11,14
B8 10,0
Q 15,15,0
K 15,.Ly
l 11,10,14
AK 8
n .Lt
.Ls:
tbz x9,#3,.Lr
sub x9,x9,#8
B8 11,15
K 15,.Lz
l 11,11,14
.Lr:
tbz x9,#2,.Lo
sub x9,x9,#4
J6 11,15
K 15,.Lx
l 11,11,27
.Lo:
E 9,.LN
.LM:
Aq 0,11
U5H 0
l 11,11,24
AK 9
n .LM
.LN:
E 19,.LK
l 11,11,12
b .LL
.Ly:
a 16,16
1:
Jc
AK 8
n .Lt
b .Ls
.Lz:
a 16,8
1:
Jc
b .Lr
.Lx:
a 16,4
1:
Jc
b .Lo
.LK:
U5N .LJ
.LO:
A6 16,216
br x16
.p2align 4
_w52_u2:
y 6,168
gp .LU
P 5,5,4
y 5,256
.LP:
go
A6 5,256
l 17,11,5
.LR:
gq
lsr x8,x9,#3
E 8,.Lv
sub x9,x9,x8,lsl #3
.p2align 4
.Lw:
B8 11,15
B8 17,0
Q 15,15,0
K 15,.LB
l 11,11,14
l 17,17,14
AK 8
n .Lw
.Lv:
tbz x9,#2,.Lu
sub x9,x9,#4
J6 11,15
J6 17,0
Q 15,15,0
K 15,.LA
l 11,11,27
l 17,17,27
.Lu:
E 9,.LT
.LS:
Ja
AK 9
n .LS
.LT:
E 19,.LQ
l 11,11,12
l 17,17,12
b .LR
.LB:
a 16,8
1:
Ja
AK 16
n 1b
AK 8
n .Lw
b .Lv
.LA:
a 16,4
1:
Ja
AK 16
n 1b
b .Lu
.LQ:
U5N .LP
.LU:
A6 16,216
br x16
AY w52_b15_unfold_z12_1span_dir_asm
E 3,.LH
U5P
B5 16,.LD
b _w52_cf
.LD:
J 0,4,224
a 5,0
U5C .L5z1b,_w52_u1
BL 272
.LH:
ret
AY w52_b15_unfold_z12_2span_dir_asm
E 3,.LI
U5P
B5 16,.LE
b _w52_cf
.LE:
J 0,10,224
B 4,5,10,0
a 6,0
U5C .L5z2b,_w52_u2
BL 272
.LI:
ret
AY w52_b15_unfold_z3_all1_dir_asm
U5Z .LG,.L5za0
J 10,4,224
I 0,10,0
a 5,0
U5C .L5za1,_w52_u1
J 10,4,224
Sa
A6 11,240
I 5,11,0
U5C .L5za2,_w52_u1
J 10,4,224
Qh
A6 11,240
I 5,11,8
U5C .L5za3,_w52_u1
Je
.LG:
ret
AY w52_b15_unfold_z3_r0_2s_dir_asm
U5Z .LC,.L5z00
J 10,11,224
I 0,10,0
B 4,5,11,0
a 6,0
U5C .L5z01,_w52_u2
J 10,11,224
Sa
I 4,11,16
A6 12,240
I 5,12,0
U5C .L5z02,_w52_u1
J 10,11,224
Qh
I 4,11,24
A6 12,240
I 5,12,8
U5C .L5z03,_w52_u1
Je
.LC:
ret
AY w52_b15_unfold_z3_r2_2s_dir_asm
U5Z .LF,.L5z30
J 10,11,224
I 0,10,0
I 4,11,0
a 5,0
U5C .L5z31,_w52_u1
J 10,11,224
Sa
I 4,11,8
A6 12,240
I 5,12,0
U5C .L5z32,_w52_u1
J 10,11,224
Qh
B 4,5,11,16
A6 12,240
I 6,12,8
U5C .L5z33,_w52_u2
Je
.LF:
ret
