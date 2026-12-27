.macro gn a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro go a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro gp a,b
str x\a,[sp,#\b]
.endm
.macro gq a,b
ldr x\a,[sp,#\b]
.endm
.macro gr a,b,c
adcs x\a,x\b,x\c
.endm
.macro gu a,b,c
str x\a,[x\b,#\c]
.endm
.macro gw a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro gx a,b
ldr x\a,[x\b]
.endm
.macro gy a,b
ld64b x\a,[x\b]
.endm
.macro gz a,b,c
ldr x\a,[x\b,x\c]
.endm
.macro gA a
mov x\a,xzr
.endm
.macro gB
gx 0,11
U5H 0
gx 0,17
U5H 0
l 11,11,24
l 17,17,24
.endm
.macro gC
gx 0,11
U5H 0
l 11,11,24
Q 16,16,1
n 1b
.endm
.macro gD
go 17,22,19,6
gy 0,17
E 0,0,1
E 2,2,3
E 4,4,5
E 6,6,7
E 0,0,2
E 4,4,6
.endm
.macro gE
gy 0,17
E 8,0,1
E 9,2,3
E 10,4,5
E 11,6,7
E 8,8,9
E 10,10,11
E 8,8,10
.endm
.macro gF
W48UH
W48UH
W48UH
.endm
.macro gG
Xr 40,80
Xa
Xs 48,96,9
Xa
Xs 56,112,18
Xa
Xs 64,128,27
Xa
.endm
.macro gH
j 19,19,20
b.mi 1f
Z 19,19,21
.endm
.macro gI
gq 10,224
gu 0,10,16
Bg 272
.endm
.macro gJ
and x11,x10,#65535
lsr x10,x10,#16
go 10,14,10,3
.endm
.macro gK
B 14,7
neg x0,x7
tst x15,#1
csel x20,x0,x7,ne
.endm
.macro gL
ldr x15,[x10],#8
staddb w13,[x15]
M 11,11,1
.endm
.macro gM
gu 0,10,8
gn 0,10,16
.endm
.macro gN
E3 0,1,27,0
E3 2,3,27,16
E3 4,5,27,32
.endm
.macro gO
gu 0,10,0
gn 0,10,8
.endm
.macro gP
BS 272
gp 5,160
gp 6,176
r 0,4,224
.endm
.macro gQ
B 14,5
mov w13,w6
.endm
.macro gR
l 0,26,8
l 1,26,9
.endm
.macro gS
umulh x12,x16,x12
l 26,26,12
.endm
.macro gT a
Q \a,\a,1
.endm
.macro gU a,b,c,d,e,f
J6 \a,\b,\c,\d
J1 \a,\e,\f
.endm
.macro gV a,b,c
adds \a,\a,\b
k \c
.endm
.macro gW a
S \a,\a,21
.endm
.macro gX a,b
gr \a,\a,\b
.endm
.macro Dy
V x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24
.endm
.macro AM
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
.endm
.macro AN
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
.endm
.arch armv8.7-a+ls64
.text
.macro E3 a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro E2 a,b,c
add x\a,x\b,x\c
.endm
.macro C a,b
mov x\a,x\b
.endm
.macro M a,b,c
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
.macro BE
N 0,0,1
N 2,2,3
N 4,4,5
N 6,6,7
N 0,0,2
.endm
.macro Be
BE
N 4,4,6
.endm
.macro l a,c,e
add x\a,x\c,x\e
.endm
.macro Z a,c,e
sub x\a,x\c,x\e
.endm
.macro Q a,c,e
subs x\a,x\c,#\e
.endm
.macro j a,c,e
adds x\a,x\c,x\e
.endm
.macro N a,c,e
orr x\a,x\c,x\e
.endm
.macro B a,c
mov x\a,x\c
.endm
.macro a a,c
mov x\a,#\c
.endm
.macro A7 a,c
cbz x\a,\c
.endm
.macro K a,c
cbnz x\a,\c
.endm
.macro L a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro I a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro v a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro r a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro Bm a,c
adr x\a,\c
.endm
.macro S a,c,e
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
.macro BK
r 19,20,16
r 21,22,32
r 23,24,48
.endm
.macro BS f
stp x29,x30,[sp,#-\f]!
BK
r 25,26,64
r 27,28,80
.endm
.macro BL
v 23,24,48
v 21,22,32
v 19,20,16
.endm
.macro Bg f
v 27,28,80
v 25,26,64
BL
ldp x29,x30,[sp],#\f
.endm
.macro B8
Be
N 0,0,4
N 16,16,0
.endm
.macro MO p
ld64b x0,[x\p]
B8
.endm
.macro NO a,c,e,f
I 0,1,8,\a
I 2,3,8,\c
I 4,5,8,\e
I 6,7,8,\f
B8
.endm
.macro NZ a,c,e,f
e \a
e \c
e \e
e \f
.endm
.macro Aa
staddb w10,[x3]
.endm
.macro Ab
staddb w10,[x4]
.endm
.macro Ac
staddb w10,[x5]
.endm
.macro Af
staddb w10,[x6]
.endm
.macro BT
Aa
E2 3,3,13
Aa
E2 3,3,15
Aa
Ab
E2 4,4,13
Ab
E2 4,4,15
Ab
Ac
E2 5,5,13
Ac
E2 5,5,15
Ac
Af
.endm
.macro Ah
staddb w10,[x0]
.endm
.macro BF
Ah
E2 0,0,13
Ah
E2 0,0,15
Ah
.endm
.macro Ai
staddb w10,[x1]
.endm
.macro Ak
staddb w10,[x2]
.endm
.macro BU
add x9,x9,#64
BF
Ai
E2 1,1,13
Ai
E2 1,1,15
Ai
Ak
E2 2,2,13
Ak
E2 2,2,15
Ak
.endm
.macro Al
staddb w10,[x7]
.endm
.macro BV
BU
BT
E2 6,6,13
Af
E2 6,6,15
Af
Al
E2 7,7,13
.endm
.macro B6
BV
Al
E2 7,7,15
Al
.endm
.macro B5 a,b,c
ld64b x0,[\c]
st64b x0,[\a]
stp x1,x0,[\b,#-16]!
stp x3,x2,[\b,#-16]!
stp x5,x4,[\b,#-16]!
stp x7,x6,[\b,#-16]!
add \c,\c,#64
add \a,\a,#64
.endm
.macro B7
B5 x19,x20,x21
B5 x22,x23,x24
.endm
.p2align 4
.globl w25_b15_snap_2par_ls64_asm
w25_b15_snap_2par_ls64_asm:
A7 4,.L00
stp x19,x20,[sp,#-64]!
AM
C 19,0
go 20,0,4,4
C 21,1
C 22,2
go 23,2,4,4
C 24,3
C 25,4
M 25,25,64
c .L01
.p2align 4
.L02:
.rept 8
B7
.endr
M 25,25,64
h .L02
.L01:
gV x25,#64,.Li
M 25,25,8
c .L03
.L04:
B7
M 25,25,8
h .L04
.L03:
gV x25,#8,.Li
.L05:
ldr x0,[x21],#8
str x0,[x19],#8
str x0,[x20,#-8]!
ldr x1,[x24],#8
str x1,[x22],#8
str x1,[x23,#-8]!
M 25,25,1
n .L05
.Li:
AN
ldp x19,x20,[sp],#64
.L00:
ret
.macro BX a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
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
.macro AU a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ldr x16,[x30,#\a]
add x16,x16,x25,lsl #7
s x16,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q
.endm
.p2align 4
.macro Aq a,b
add \a,\a,\b,lsl #6
ld64b x8,[\a]
E2 0,26,8
E2 1,26,9
E2 2,26,10
E2 3,26,11
E2 4,26,12
E2 5,26,13
E2 6,26,14
.endm
.macro J a,b
add x\a,x\a,x\b,lsl #6
ld64b x8,[x\a]
E2 0,0,8
E2 1,1,9
E2 2,2,10
E2 3,3,11
E2 4,4,12
E2 5,5,13
E2 6,6,14
.endm
.macro F a,b
ldp x8,x9,[x30,#\b]
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.p2align 4
.globl w25_pack14_p51_priv47_u384_ls64_asm
w25_pack14_p51_priv47_u384_ls64_asm:
A7 2,.L09
sub sp,sp,#112
stp x19,x20,[sp,#0]
AM
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
C 7,2
C 27,0
C 28,1
C 29,3
C 30,4
.p2align 4
.Lw25p_w:
ldp x0,x1,[x28],#48
ldp x2,x3,[x28,#-32]
ldp x4,x5,[x28,#-16]
gw 26,0,0,55
t x19,x1,x0,#55,#0x7fffffffffff
t x20,x2,x1,#38,#0x7fffffffffff
t x21,x3,x2,#21,#0x7fffffffffff
gw 22,3,4,47
t x23,x4,x3,#51,#0x7fffffffffff
t x24,x5,x4,#34,#0x7fffffffffff
lsr x25,x5,#17
I 16,17,29,0
Aq x16,x19
J 17,20
I 16,17,29,16
J 16,21
J 17,22
I 16,17,29,32
J 16,23
J 17,24
I 16,17,29,48
J 16,25
F 0,0
F 1,16
F 2,32
F 3,48
F 4,64
F 5,80
F 6,96
stp x0,x1,[x27],#112
stp x2,x3,[x27,#-96]
stp x4,x5,[x27,#-80]
str x6,[x27,#-64]
Aq x17,x19
I 16,17,29,64
J 16,20
J 17,21
I 16,17,29,80
J 16,22
J 17,23
I 16,17,29,96
J 16,24
J 17,25
F 0,112
F 1,128
F 2,144
F 3,160
F 4,176
F 5,192
F 6,208
stp x0,x1,[x27,#-56]
stp x2,x3,[x27,#-40]
stp x4,x5,[x27,#-24]
str x6,[x27,#-8]
M 7,7,1
n .Lw25p_w
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
AN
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
C 13,3
C 15,4
C 9,0
M 14,14,1024
c .L0a
.L0b:
.macro Am
ld64b x0,[x9]
.endm
.rept 16
Am
B6
.endr
M 14,14,1024
h .L0b
.L0a:
gV x14,#1024,.L2
M 14,14,64
c .L0c
.L0d:
Am
B6
M 14,14,64
h .L0d
.L0c:
gV x14,#64,.L2
.L0e:
ldr x0,[x9],#8
BF
M 14,14,8
n .L0e
.L2:
ret
.macro As a,b,c
subs x\a,x\b,#\c
.endm
.macro Az a
.p2align 4
.globl \a
\a:
.endm
.macro A a,c,e
add x\a,x\c,#\e
.endm
.macro E a,c,e
orr x\a,x\c,x\e
.endm
.macro W a,c,e
ldp x\a,x\c,[x8,#\e]
.endm
.macro G a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro H a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro BB f
stp x29,x30,[sp,#-\f]!
G 19,20,16
G 21,22,32
G 23,24,48
G 25,26,64
G 27,28,80
.endm
.macro Ax f
H 27,28,80
H 25,26,64
H 23,24,48
H 21,22,32
H 19,20,16
ldp x29,x30,[sp],#\f
.endm
.macro BA
E 0,0,1
E 2,2,3
E 4,4,5
E 6,6,7
E 0,0,2
E 4,4,6
.endm
.macro p
BA
E 16,0,4
.endm
.macro BW
BA
E 0,0,4
E 16,16,0
.endm
.macro i p
ld64b x0,[x\p]
BW
.endm
.macro SZ_MT p
st64b x20,[x\p]
.endm
.macro SZ_MA p
A \p,\p,768
.endm
.macro Za q,a,c,e,f
\q \a
\q \c
\q \e
\q \f
.endm
.macro Ar q
Za \q,8,9,10,11
Za \q,12,13,14,15
Za \q,19,28,29,30
.endm
.macro Y
tst x16,#0x8080808080808080
.endm
.macro BI
ld64b x0,[x8]
p
i 9
i 10
i 11
Za MO,12,13,14,15
.endm
.macro T h,y
BI
Za MO,19,28,29,30
Y
b.ne \h
\y:
Ar SZ_MT
Ar SZ_MA
.endm
.macro X g,o
and x16,x\g,#0x8080808080808080
cbz x16,1f
2:
rbit x13,x16
clz x13,x13
E2 14,8,12
A 14,14,\o
add x14,x14,x13,lsr #3
str w14,[x10,x11,lsl #2]
A 11,11,1
sub x13,x16,#1
ands x16,x16,x13
b.ne 2b
1:
.endm
.macro Av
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
.macro Aw a,c,e,f
stp xzr,xzr,[x8,#\a]
stp xzr,xzr,[x8,#\c]
stp xzr,xzr,[x8,#\e]
stp xzr,xzr,[x8,#\f]
.endm
.macro Au a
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
W 0,1,-512
W 2,3,-496
W 4,5,-480
W 6,7,-464
p
Au NO
Y
b.ne \h
\y:
Aw -512,-496,-480,-464
Au NZ
A 8,8,1024
.endm
.macro q a,c
\a:
adr x15,\c
b .L0g
.endm
.macro SZ_AC8
W 0,1,0
W 2,3,16
W 4,5,32
W 6,7,48
.endm
.macro SZ_LD8
ld64b x0,[x8]
.endm
.macro Ay u
5:
\u
E 13,0,1
E 14,2,3
E 16,4,5
E 13,13,14
E 14,6,7
E 16,16,14
E 16,16,13
Y
b.eq 6f
Av
6:
A 8,8,64
As 9,9,1
b.ne 5b
.endm
Az w27_scanzero_12x8_ls64_asm
.macro P a
As 17,17,\a
.endm
.macro g a
adds x17,x17,\a
.endm
A7 0,.Lj
A7 1,.Lj
BB 192
Z 4,3,0
G 2,4,96
str xzr,[sp,#112]
C 17,1
.irp k,20,21,22,23,24,25,26,27
mov x\k,#0
.endr
C 8,0
P 12
c .L0h
A 9,8,64
A 10,9,64
A 11,10,64
A 12,11,64
A 13,12,64
A 14,13,64
A 15,14,64
A 19,15,64
A 28,19,64
A 29,28,64
A 30,29,64
P 84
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
P 96
h .L0j
.L0i:
g #84
c .L0k
.p2align 4
.L0l:
T .L0L,.L0M
P 12
h .L0l
.L0k:
g #12
k .L0
P 8
c .L0m
BI
Y
n .L0N
.L0n:
Za SZ_MT,8,9,10,11
Za SZ_MT,12,13,14,15
A 8,8,512
A7 17,.L0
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
A 8,8,64
P 1
n .Ld
.L0:
gq 0,112
Ax 192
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
C 0,8
a 1,1
.L0f:
G 8,9,120
G 10,11,136
G 12,13,152
G 14,16,168
C 8,0
C 9,1
H 10,12,96
gq 11,112
Ay SZ_LD8
gp 11,112
H 14,16,168
H 12,13,152
H 10,11,136
H 8,9,120
br x16
Az w27_scanzero_64l_nols64_asm
A7 0,.Lk
A7 1,.Lk
BB 112
Z 12,3,0
C 10,2
a 11,0
C 17,1
A 8,0,512
P 64
c .L0q
.p2align 4
.L0r:
o .L0O,.L0P
o .L0Q,.L0R
o .L0S,.L0T
o .L0U,.L0V
P 64
h .L0r
.L0q:
g #64
P 16
c .L0s
.p2align 4
.L0t:
o .L0W,.L0X
P 16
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
Aw 0,16,32,48
A 8,8,64
P 1
n .L0v
.L0u:
C 0,11
Ax 112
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
G 8,9,96
sub x8,x8,#512
a 9,16
Ay SZ_AC8
H 8,9,96
br x15
.L0w:
SZ_AC8
Av
b .L0x
.macro KH a
.p2align 4
.globl w30_\a
w30_\a:
.Lq\a:
.endm
.macro KC_ls64
A 9,9,64
Am
.endm
.macro KC_nols64
A 9,9,64
I 0,1,9,0
I 2,3,9,16
I 4,5,9,32
I 6,7,9,48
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
A 8,0,\n
str x8,[\a]
.endm
.macro O m,o,a,b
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
.macro Ao m,o,a,b,c,d
\o \a,x24,\a
KP\m \a,x13,24
\o \b,x25,\b
\o \c,x25,\c
\o \d,x25,\d
stp \b,\c,[x0]
str \d,[x0,#16]
.endm
.macro AL o
\o x2,x25,x2
\o x3,x25,x3
\o x4,x25,x4
\o x5,x25,x5
.endm
.macro AF o,b
AL \o
stp x2,x3,[\b]
stp x4,x5,[\b,#16]
.endm
.macro AG o,b
AF \o,\b
\o x6,x25,x6
\o x7,x25,x7
stp x6,x7,[\b,#32]
.endm
.macro Ap m,o
\o x1,x24,x1
KP\m x1,x19,32
AF \o,x0
.endm
.macro BO m,o
\o x1,x24,x1
KP\m x1,x26,40
AF \o,x0
\o x6,x25,x6
str x6,[x0,#32]
.endm
.macro BP m,o
\o x1,x24,x1
KP\m x1,x27,48
AG \o,x0
.endm
.macro KHL o,n
\o x1,x24,x1
a 0,\n
ldadd x0,x8,[x1]
AG \o,x8
.endm
.macro KHV o,n
\o x1,x24,x1
gx 8,1
A 0,8,\n
str x0,[x1]
AG \o,x8
.endm
.macro BR o
\o x1,x25,x1
AL \o
\o x6,x25,x6
\o x7,x25,x7
E3 1,2,8,48
E3 3,4,8,64
E3 5,6,8,80
str x7,[x8,#96]
.endm
.macro BQ o,a
KC_\a
\o x0,x25,x0
\o x1,x25,x1
AL \o
\o x6,x25,x6
\o x7,x25,x7
E3 0,1,8,48
E3 2,3,8,64
E3 4,5,8,80
E3 6,7,8,96
.endm
.macro KY_ls64
KC_ls64
B 8,1
br x8
.endm
.macro KY_nols64
A 1,9,64
br x2
.endm
.macro KY_m80
KY_nols64
.endm
.macro A6 m,s,o,t,i
KH \s\()_c6\t
BP \m,\o
KT\t
KH \s\()_c5\t
BO \m,\o
KT\t
KH \s\()_c41\t
Ap \m,\o
O \m,\o,x6,x7
KT\t
KH \s\()_c4\t
Ap \m,\o
KT\t
KH \s\()_c32\t
Ao \m,\o,x1,x2,x3,x4
d \m,\o,x5,x6,x7
KT\t
KH \s\()_c31\t
Ao \m,\o,x1,x2,x3,x4
O \m,\o,x5,x6
KT\t
KH \s\()_c3\t
Ao \m,\o,x1,x2,x3,x4
KT\t
KH \s\()_c22\t
d \m,\o,x1,x2,x3
d \m,\o,x4,x5,x6
KT\t
KH \s\()_c211\t
d \m,\o,x1,x2,x3
O \m,\o,x4,x5
O \m,\o,x6,x7
KT\t
KH \s\()_c21\t
d \m,\o,x1,x2,x3
O \m,\o,x4,x5
KT\t
KH \s\()_c2\t
d \m,\o,x1,x2,x3
KT\t
KH \s\()_c13\t
O \m,\o,x1,x2
O \m,\o,x3,x4
O \m,\o,x5,x6
KT\t
KH \s\()_c12\t
O \m,\o,x1,x2
O \m,\o,x3,x4
KT\t
KH \s\()_c11\t
O \m,\o,x1,x2
KT\t
KH \s\()_h13\t
KH\m \o,104
KT\t
KH \s\()_k7\t
BR \o
KT\t
KH \s\()_h14c8\t
KH\m \o,112
BQ \o,\i
KT\t
KH \s\()_c1hyb\t
KY_\i
.endm
.macro KP4 m,t,i
A6 \m,p,add,d\t,\i
A6 \m,p,add,e\t,\i
A6 \m,n,sub,d\t,\i
A6 \m,n,sub,e\t,\i
.endm
KP4 L,_ls64,ls64
KP4 L,_nols64,nols64
KP4 V,_v80,m80
AY w30_polx_7d_get_stub_ptr
cmp x0,#215
b.hi .Lqb
Bm 2,.Lqj
ldrsw x3,[x2,x0,lsl #2]
l 0,2,3
ret
.Lqb:
a 0,0
ret
.macro D a
.long .Lq\a-.Lqj
.endm
.macro A4 s,t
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
.macro AK t
A4 p,d\t
A4 p,e\t
A4 n,d\t
A4 n,e\t
.endm
.p2align 2
.Lqj:
AK _ls64
AK _nols64
AK _v80
.macro BH
BE
N 4,4,6
N 16,16,0
N 16,16,4
j 19,19,20
m 1f
Z 19,19,21
.endm
.macro BY
add x17,x22,x19,lsl #6
ld64b x0,[x17]
BH
1:
.endm
.macro Qh
and x8,x0,#0xffff
lsr x9,x0,#16
S 9,14,9
.endm
.macro BJ
ldr x10,[x9],#8
staddb w13,[x10]
Q 8,8,1
.endm
.macro BC
add x17,x22,x24,lsl #6
a 15,8
2:
ldr x0,[x17],#8
A7 0,3f
Qh
4:
BJ
n 4b
3:
Q 15,15,1
n 2b
.endm
AY w32_b15_unfold_full8_ls64_asm
A7 3,.Ly8
stp x29,x30,[sp,#-64]!
BK
.macro BN
Z 19,0,2
B 20,1
B 21,2
B 12,3
.endm
BN
go 22,4,2,6
gQ
Q 12,12,8
c .Lyb
.p2align 4
.Ly6:
B 24,19
a 16,0
.rept 8
BY
.endr
K 16,.Ly9
.Ly7:
Q 12,12,8
h .Ly6
.Lyb:
gV x12,#8,.Ly5
B 24,19
.Lyc:
BC
j 24,24,20
m 5f
Z 24,24,21
5:
gT 12
n .Lyc
B 19,24
b .Ly5
.Ly9:
a 23,8
.Lya:
BC
j 24,24,20
m 6f
Z 24,24,21
6:
gT 23
n .Lya
b .Ly7
.Ly5:
l 0,19,21
BL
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
BH
1:
.endm
.macro U a
L 0,\a,17
A7 0,2f
Qh
3:
BJ
n 3b
2:
.endm
.macro B1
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
A7 3,.Lyg
BS 96
BN
gQ
I 22,23,4,0
I 24,25,4,16
I 26,27,4,32
I 28,15,4,48
gW 22
gW 23
gW 24
gW 25
gW 26
gW 27
gW 28
gW 15
Q 12,12,8
c .Lyj
.p2align 4
.Lye:
B 17,19
a 16,0
.rept 8
BZ
.endr
K 16,.Lyh
.Lyf:
Q 12,12,8
h .Lye
.Lyj:
gV x12,#8,.Lyd
B 17,19
.Lyk:
B1
j 17,17,20
m 4f
Z 17,17,21
4:
gT 12
n .Lyk
B 19,17
b .Lyd
.Lyh:
a 11,8
.Lyi:
B1
j 17,17,20
m 5f
Z 17,17,21
5:
gT 11
n .Lyi
b .Lyf
.Lyd:
l 0,19,21
Bg 96
.Lyg:
ret
.macro AZ
umulh x12,x14,x15
l 26,26,12
umulh x12,x17,x16
l 26,26,12
ubfx x15,x14,#0,#52
.endm
.macro u
add x16,x16,x15,lsl #7
.endm
.macro Bh a,b,c,d,e,f,g,h,i,j,k,m,n,p
ldp x14,x17,[x28],#112
I 15,16,29,0
AZ
lsr x25,x14,#52
ldr x16,[x30,#0]
u
BX x16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
.endm
.macro y a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r,s,t
ldp x14,x17,[x28,#\a]
ldp x15,x16,[x29,#\b]
AZ
lsr x14,x14,#52
orr x25,x25,x14,lsl #\d
ldr x16,[x30,#\c]
u
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro Bd a,b,c,e,f,g,h,i,j,k,m,n,p,q,r,s,t
ldp x14,x17,[x28,#\a]
ldp x15,x16,[x29,#\b]
AZ
lsr x25,x14,#52
ldr x16,[x30,#\c]
u
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro f a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r
ubfx x15,x17,#0,#52
lsr x14,x17,#52
orr x25,x25,x14,lsl #\b
ldr x16,[x30,#\a]
u
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro Ba a,c,d,e,f,g,h,i,j,k,m,n,p,q,r
ubfx x15,x17,#0,#52
lsr x25,x17,#52
ldr x16,[x30,#\a]
u
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro V a,b,c,d,e,f,g,h,i,j,k,m,n,p
mov x26,#32
Bh \a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 8,6,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
y -96,16,16,13,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 24,20,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
y -80,32,32,27,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
AU 112,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Ba 40,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
y -64,48,48,7,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 56,15,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
y -48,64,64,23,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 72,31,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
AU 120,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Bd -32,80,80,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 88,8,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
y -16,96,96,16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 104,24,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
AU 128,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
lsr x26,x26,#56
A 16,29,128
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
A 16,16,64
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
A7 1,.Ly4
sub sp,sp,#128
G 19,20,0
AM
G 27,28,64
G 29,30,80
gp 1,96
B 27,0
B 28,2
B 29,3
B 30,4
gA 0
gA 1
gA 2
gA 3
gA 4
gA 5
gA 6
gA 7
.macro z
ldr x16,[sp,#96]
.endm
z
cmp x16,#7
c .Lw32c14_t1
.p2align 4
.Lw32c14_w:
Dy
V x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5
V x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22
V x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3
V x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20
V x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1
V x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7
z
sub x16,x16,#7
gp 16,96
cmp x16,#7
h .Lw32c14_w
.Lw32c14_t1:
z
A7 16,.Ly1
.Ly0:
Dy
B 0,6
B 1,7
B 2,19
B 3,20
B 4,21
B 5,22
B 6,23
B 7,24
z
M 16,16,1
gp 16,96
n .Ly0
.Ly1:
gN
E3 6,7,27,48
H 29,30,80
H 27,28,64
AN
H 19,20,0
add sp,sp,#128
.Ly4:
ret
.macro W48UH
gD
E 0,0,4
E 16,16,0
gH
1:
.endm
.p2align 4
.globl w48_b15_unfold_hi_ls64_asm
w48_b15_unfold_hi_ls64_asm:
A7 3,.L9
stp x29,x30,[sp,#-64]!
G 19,20,16
G 21,22,32
G 23,24,48
Z 19,0,2
B 20,1
B 21,2
B 12,3
go 22,4,2,6
gQ
M 12,12,16
c .L6
.p2align 4
.L8:
B 24,19
gD
E 16,0,4
gH
1:
gF
gF
gF
gF
gF
K 16,.L3
.L7:
M 12,12,16
h .L8
.L6:
gV x12,#16,.L4
.Lh:
go 17,22,19,6
gE
A7 8,.Ll
a 9,0
.Ln:
ldr x10,[x17,x9,lsl #3]
A7 10,.Lf
gJ
.Lg:
gL
n .Lg
.Lf:
A 9,9,1
cmp x9,#8
b.lt .Ln
.Ll:
gH
1:
M 12,12,1
n .Lh
.L4:
l 0,19,21
H 23,24,48
H 21,22,32
H 19,20,16
ldp x29,x30,[sp],#64
.L9:
ret
.L3:
a 23,16
.Lm:
go 17,22,24,6
gE
A7 8,.Lb
a 9,0
.Le:
ldr x10,[x17,x9,lsl #3]
A7 10,.L5
gJ
.La:
gL
n .La
.L5:
A 9,9,1
cmp x9,#8
b.lt .Le
.Lb:
j 24,24,20
b.mi 1f
Z 24,24,21
1:
M 23,23,1
n .Lm
b .L7
.macro Z2 a,b
I 8,9,30,\b
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.macro X0
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
.endm
.macro X1
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp,#0]
add sp,sp,#96
.endm
.macro X9
gy 8,17
j 0,0,8
gX 1,9
gX 2,10
gX 3,11
gX 4,12
gX 5,13
gX 6,14
gX 7,15
.endm
.macro Xa
X9
I 8,9,17,64
gX 19,8
adc x20,x20,x9
.endm
.macro Xb
X9
I 8,9,17,64
gX 19,8
gX 20,9
I 8,9,17,80
gX 21,8
adc x22,x22,x9
.endm
.macro Xc
X9
A 17,17,64
gy 8,17
gX 19,8
gX 20,9
gX 21,10
gX 22,11
gX 23,12
adc x24,x24,x13
.endm
.macro La
gy 8,17
B 0,8
B 1,9
B 2,10
B 3,11
B 4,12
B 5,13
B 6,14
B 7,15
I 19,20,17,64
.endm
.macro Lb
La
ldp x21,x22,[x17,#80]
.endm
.macro Lc
Lb
ldp x23,x24,[x17,#96]
.endm
.macro Sa
stp x0,x1,[x27,#0]
stp x2,x3,[x27,#16]
stp x4,x5,[x27,#32]
stp x6,x7,[x27,#48]
stp x19,x20,[x27,#64]
.endm
.macro Sb
Sa
stp x21,x22,[x27,#80]
.endm
.macro Sc
Sb
stp x23,x24,[x27,#96]
.endm
.macro Xr o,m
gn 16,28,\o
I 17,12,29,\m
gS
gw 25,16,53,9
gw 16,16,0,53
go 17,17,16,7
.endm
.macro Xs o,m,s
gn 16,28,\o
I 17,12,29,\m
gS
gw 12,16,53,9
orr x25,x25,x12,lsl #\s
gw 16,16,0,53
go 17,17,16,7
.endm
.macro Xh m
gn 17,29,\m
go 17,17,25,7
.endm
.macro Xk m
lsr x26,x26,#59
gn 17,29,\m
go 17,17,26,7
.endm
.macro Xch g
.p2align 4
.globl w32_crt\g\()_p612_priv53_ls64_asm
w32_crt\g\()_p612_priv53_ls64_asm:
cbz x1,.Lc\g\()r
X0
B 30,1
B 27,0
B 28,2
B 29,3
.p2align 4
.Lc\g\()l:
a 26,64
.endm
.macro Xct g,a,b
A 27,27,\a
A 28,28,\b
M 30,30,1
b.ne .Lc\g\()l
X1
.Lc\g\()r:
ret
.endm
.macro Xp0 t,x
add \t,\t,\x,lsl #6
ld64b x8,[\t]
gR
l 2,26,10
l 3,26,11
l 4,26,12
l 5,26,13
l 6,26,14
.endm
.macro Xpa t,x
add \t,\t,\x,lsl #6
ld64b x8,[\t]
l 0,0,8
l 1,1,9
l 2,2,10
l 3,3,11
l 4,4,12
l 5,5,13
l 6,6,14
.endm
.macro Xz0
Z2 0,0
Z2 1,16
Z2 2,32
Z2 3,48
Z2 4,64
Z2 5,80
Z2 6,96
.endm
.macro Xs7
gN
gu 6,27,48
.endm
.macro Xph g,w
.p2align 4
.globl w32_pack_g\g\()_bw\w\()_p612_priv49_ls64_asm
w32_pack_g\g\()_bw\w\()_p612_priv49_ls64_asm:
cbz x2,.Lp\g\()_\w\()r
X0
B 7,2
B 27,0
B 28,1
B 29,3
B 30,4
.p2align 4
.Lp\g\()_\w\()l:
.endm
.macro Xpt g,w,b
A 27,27,\b
M 7,7,1
b.ne .Lp\g\()_\w\()l
X1
.Lp\g\()_\w\()r:
ret
.endm
.macro Xq0 o,x
gn 16,29,\o
add x16,x16,\x,lsl #6
gy 8,16
gR
l 2,26,10
.endm
.macro Xqa o,x
gn 16,29,\o
add x16,x16,\x,lsl #6
gy 8,16
l 0,0,8
l 1,1,9
l 2,2,10
.endm
.macro Xq4 o,x
Xq0 \o,\x
l 3,26,11
.endm
.macro Xr4 o,x
Xqa \o,\x
l 3,3,11
.endm
.macro Xq5 o,x
Xq4 \o,\x
l 4,26,12
.endm
.macro Xr5 o,x
Xr4 \o,\x
l 4,4,12
.endm
.macro Xq6 o,x
Xq5 \o,\x
l 5,26,13
.endm
.macro Xr6 o,x
Xr5 \o,\x
l 5,5,13
.endm
.macro Xq7 o,x
Xq6 \o,\x
l 6,26,14
.endm
.macro Xr7 o,x
Xr6 \o,\x
l 6,6,14
.endm
.macro Xg4b
I 16,17,29,0
Xp0 x16,x19
Xpa x17,x20
I 16,17,29,16
Xpa x16,x21
Xpa x17,x22
.endm
.macro Xg4
Xg4b
Xz0
Xs7
.endm
.macro Xg5
Xg4b
gn 16,29,32
Xpa x16,x23
Xz0
Xs7
.endm
.macro Xg6b
Xg4b
I 16,17,29,32
Xpa x16,x23
Xpa x17,x24
.endm
.macro Xg6
Xg6b
Xz0
Xs7
.endm
.macro Xg7
Xg6b
Xz0
gn 16,29,48
Xpa x16,x25
Xz0
Xs7
.endm
.macro Xz3
Z2 0,112
Z2 1,128
Z2 2,144
.endm
.macro Xz4
Xz3
Z2 3,160
.endm
.macro Xz5
Xz4
Z2 4,176
.endm
.macro Xz6
Xz5
Z2 5,192
.endm
.macro Xz7
Xz6
Z2 6,208
.endm
.macro H0a m
Xr 0,0
La
Xs 8,16,9
Xa
Xs 16,32,18
Xa
Xs 24,48,27
Xa
Xs 32,64,36
Xa
Xh \m
Xa
.endm
.macro H0b m
Xr 0,0
Lb
Xs 8,16,9
Xb
Xs 16,32,18
Xb
Xs 24,48,27
Xb
Xs 32,64,36
Xb
Xh \m
Xb
.endm
.macro H0c m
Xr 0,0
Lc
Xs 8,16,9
Xc
Xs 16,32,18
Xc
Xs 24,48,27
Xc
Xs 32,64,36
Xc
Xh \m
Xc
.endm
.macro H5a m
gG
Xs 72,144,36
Xa
Xh \m
Xa
.endm
.macro H5b m
Xr 40,80
Xb
Xs 48,96,9
Xb
Xs 56,112,18
Xb
Xs 64,128,27
Xb
Xs 72,144,36
Xb
Xh \m
Xb
.endm
.macro H5c m
Xr 40,80
Xc
Xs 48,96,9
Xc
Xs 56,112,18
Xc
Xs 64,128,27
Xc
Xs 72,144,36
Xc
Xh \m
Xc
.endm
.macro Je
Xr 80,160
Xc
Xs 88,176,9
Xc
Xs 96,192,18
Xc
.endm
.macro Jd a,b
add x\a,x\a,#\b
.endm
.macro J0
ubfx x26,x0,#0,#60
extr x19,x1,x0,#60
.endm
.macro J1 a,b,c
ubfx x\a,x\a,#\b,#\c
.endm
.macro J6 a,b,c,d
extr x\a,x\b,x\c,#\d
.endm
.macro J2
ldp x0,x1,[x28,#0]
ldp x2,x3,[x28,#16]
.endm
.macro J3
J1 19,0,49
gU 20,2,1,45,0,49
gU 21,3,2,30,0,49
gw 22,3,15,49
.endm
.macro J5
ldp x8,x9,[x16]
add x0,x0,x8
add x1,x1,x9
.endm
.macro J8
Xqa 56,x21
Xqa 64,x22
Xqa 72,x23
Xz3
E3 0,1,27,56
gu 2,27,72
.endm
.macro Ja
J0
J1 19,0,46
gU 20,2,1,42,0,46
gU 21,3,2,24,0,46
.endm
.macro J4
E3 0,1,27,56
E3 2,3,27,72
.endm
.macro Jc
Xq6 56,x19
Xr6 64,x20
Xr6 72,x21
Xr6 80,x22
Xr6 88,x23
Xr6 96,x24
Xz6
Xr6 104,x25
Xz6
J4
stp x4,x5,[x27,#88]
.endm
Xch 9
H0a 144
gG
Xh 152
Xa
Xk 160
Xa
Sa
Xct 9,80,72
Xch 10
H0a 160
H5a 168
Xk 176
Xa
Sa
Xct 10,80,80
Xch 11
H0b 176
H5b 184
Xr 80,160
Xb
Xh 192
Xb
Xk 200
Xb
Sb
Xct 11,96,88
Xch 12
H0b 192
H5b 200
Xr 80,160
Xb
Xs 88,176,9
Xb
Xh 208
Xb
Xk 216
Xb
Sb
Xct 12,96,96
Xch 13
H0c 208
H5c 216
Je
Xh 224
Xc
Xk 232
Xc
Sc
Xct 13,112,104
Xch 14
H0c 224
H5c 232
Je
Xs 104,208,27
Xc
Xh 240
Xc
Xk 248
Xc
Sc
Xct 14,112,112
Xph 9,256
J2
Jd 28,32
J0
J3
Xg4
gn 16,29,32
go 16,16,19,6
ldp x8,x9,[x16]
gR
gn 16,29,40
go 16,16,20,6
J5
gn 16,29,48
go 16,16,21,6
J5
gn 16,29,56
go 16,16,22,6
J5
Z2 0,112
Z2 1,128
E3 0,1,27,56
Xpt 9,256,72
Xph 10,288
J2
ldr w4,[x28,#32]
Jd 28,36
Ja
gw 22,3,6,45
gU 23,4,3,51,0,45
Xg5
Xq0 40,x19
Xqa 48,x20
J8
Xpt 10,288,80
Xph 11,304
J2
ldr w4,[x28,#32]
ldrh w16,[x28,#36]
orr x4,x4,x16,lsl #32
Jd 28,38
J0
J3
gw 23,4,0,48
Xg5
Xq4 40,x19
Xr4 48,x20
Xr4 56,x21
Xr4 64,x22
Xr4 72,x23
Xz4
J4
Xpt 11,304,88
Xph 12,336
J2
gn 4,28,32
ldrh w5,[x28,#40]
Jd 28,42
Ja
gw 22,3,6,46
gU 23,4,3,52,0,46
gU 24,5,4,34,0,46
Xg6
Xq5 48,x19
Xr5 56,x20
Xr5 64,x21
Xr5 72,x22
Xr5 80,x23
Xr5 88,x24
Xz5
J4
gu 4,27,88
Xpt 12,336,96
Xph 13,384
J2
I 4,5,28,32
Jd 28,48
J0
J1 19,0,47
gU 20,2,1,43,0,47
gU 21,3,2,26,0,46
gw 22,3,8,46
gU 23,4,3,54,0,46
gU 24,5,4,36,0,46
gw 25,5,18,46
Xg7
Jc
Xpt 13,384,104
Xph 14,400
J2
I 4,5,28,32
ldrh w6,[x28,#48]
Jd 28,50
J0
J3
gw 23,4,0,48
J6 24,5,4,48
J1 24,0,48
gU 25,6,5,32,0,48
Xg7
Xq7 56,x19
Xr7 64,x20
Xr7 72,x21
Xr7 80,x22
Xr7 88,x23
Xr7 96,x24
Xz7
Xr7 104,x25
Xz7
J4
E3 4,5,27,88
gu 6,27,104
Xpt 14,400,112
.macro U5O b,d
gx 0,\b
gz 1,\b,24
gz 2,\b,25
gz 3,\b,26
gz 4,\b,27
gz 5,\b,28
gz 6,\b,29
gz 7,\b,30
Be
N \d,0,4
.endm
.macro U5Q b,d
gx 0,\b
gz 1,\b,24
gz 2,\b,25
gz 3,\b,26
N 0,0,1
N 2,2,3
N \d,0,2
.endm
.macro U5H g
A7 \g,9f
and x1,x\g,#65535
lsr x2,x\g,#16
v 3,4,160
ldr w5,[sp,#176]
S 2,3,2
8:
ldr x6,[x2],#8
l 6,6,4
ldrb w7,[x6]
add w7,w7,w5
strb w7,[x6]
gT 1
n 8b
9:
.endm
.macro U5P
B 24,20
l 25,24,20
l 26,25,20
l 27,26,20
l 28,27,20
l 29,28,20
l 30,29,20
l 14,30,20
.endm
.macro U5I z
gq 22,152
A7 22,\z
v 1,2,136
madd x6,x22,x1,x0
udiv x7,x6,x2
msub x6,x7,x2,x6
gp 6,248
v 19,20,96
v 21,13,112
gq 12,128
U5P
udiv x15,x22,x19
msub x16,x15,x19,x22
B 17,0
B 22,4
l 23,22,21
sub x23,x23,#8
.endm
.macro U5D
S 11,22,17
cmp x16,#0
cset x0,ne
l 8,15,0
Z 16,16,0
r 15,16,184
r 17,19,200
B 19,8
.endm
.macro U5M
tst x20,x20
Z 9,23,11
Z 10,11,22
csel x9,x9,x10,pl
udiv x9,x9,x13
A 9,9,1
cmp x9,x19
csel x9,x19,x9,hi
Z 19,19,9
.endm
.macro U5N d
v 15,16,184
v 17,19,200
v 1,2,136
l 17,17,1
cmp x17,x2
c 1f
Z 17,17,2
1:
gT 19
n \d
gq 0,248
.endm
.macro U5C lb,tg
Bm 16,\lb
gp 16,216
b \tg
\lb:
.endm
.macro U5Z r0,c0
A7 3,\r0
BS 272
gp 5,160
gp 7,176
r 0,4,224
gp 6,240
Bm 16,\c0
b _w52_cf
\c0:
.endm
.p2align 4
_w52_cf:
r 1,2,136
gp 3,152
lsr x9,x3,#5
cmp x9,#32
a 10,32
csel x9,x10,x9,hi
a 10,1
cmp x9,#1
csel x9,x10,x9,lo
B 10,2
B 11,1
a 12,0
a 13,1
a 19,1
B 20,1
B 14,1
Z 6,2,1
cmp x6,x14
h .LV
B 14,6
neg x20,x6
.LV:
a 15,1
.LW:
A7 11,.L1
udiv x6,x10,x11
msub x7,x6,x11,x10
madd x8,x6,x13,x12
cmp x8,x9
b.hi .LY
A7 7,.L1
cmp x7,x14
h .LX
B 19,8
gK
.LX:
B 10,11
B 11,7
B 12,13
B 13,8
eor x15,x15,#1
b .LW
.LY:
Z 6,9,12
udiv x6,x6,x13
A7 6,.L1
msub x7,x6,x11,x10
A7 7,.L1
cmp x7,x14
h .L1
madd x19,x6,x13,x12
gK
.L1:
lsl x20,x20,#3
lsl x21,x2,#3
lsl x14,x14,#3
neg x15,x21
tst x20,x20
csel x15,x15,x21,pl
r 19,20,96
r 21,14,112
gp 15,128
br x16
.p2align 4
_w52_u1:
gp 5,168
U5I .LO
.LJ:
U5D
.LL:
U5M
lsr x8,x9,#4
A7 8,.Ls
sub x9,x9,x8,lsl #4
.p2align 4
.Lt:
U5O 11,15
l 10,11,14
U5O 10,0
N 15,15,0
K 15,.Ly
l 11,10,14
gT 8
n .Lt
.Ls:
tbz x9,#3,.Lr
sub x9,x9,#8
U5O 11,15
K 15,.Lz
l 11,11,14
.Lr:
tbz x9,#2,.Lo
sub x9,x9,#4
U5Q 11,15
K 15,.Lx
l 11,11,27
.Lo:
A7 9,.LN
.LM:
gx 0,11
U5H 0
l 11,11,24
gT 9
n .LM
.LN:
A7 19,.LK
l 11,11,12
b .LL
.Ly:
a 16,16
1:
gC
gT 8
n .Lt
b .Ls
.Lz:
a 16,8
1:
gC
b .Lr
.Lx:
a 16,4
1:
gC
b .Lo
.LK:
U5N .LJ
.LO:
gq 16,216
br x16
.p2align 4
_w52_u2:
gp 6,168
U5I .LU
Z 5,5,4
gp 5,256
.LP:
U5D
gq 5,256
l 17,11,5
.LR:
U5M
lsr x8,x9,#3
A7 8,.Lv
sub x9,x9,x8,lsl #3
.p2align 4
.Lw:
U5O 11,15
U5O 17,0
N 15,15,0
K 15,.LB
l 11,11,14
l 17,17,14
gT 8
n .Lw
.Lv:
tbz x9,#2,.Lu
sub x9,x9,#4
U5Q 11,15
U5Q 17,0
N 15,15,0
K 15,.LA
l 11,11,27
l 17,17,27
.Lu:
A7 9,.LT
.LS:
gB
gT 9
n .LS
.LT:
A7 19,.LQ
l 11,11,12
l 17,17,12
b .LR
.LB:
a 16,8
1:
gB
gT 16
n 1b
gT 8
n .Lw
b .Lv
.LA:
a 16,4
1:
gB
gT 16
n 1b
b .Lu
.LQ:
U5N .LP
.LU:
gq 16,216
br x16
AY w52_b15_unfold_z12_1span_dir_asm
A7 3,.LH
gP
Bm 16,.LD
b _w52_cf
.LD:
v 0,4,224
a 5,0
U5C .L5z1b,_w52_u1
Bg 272
.LH:
ret
AY w52_b15_unfold_z12_2span_dir_asm
A7 3,.LI
gP
Bm 16,.LE
b _w52_cf
.LE:
v 0,10,224
I 4,5,10,0
a 6,0
U5C .L5z2b,_w52_u2
Bg 272
.LI:
ret
AY w52_b15_unfold_z3_all1_dir_asm
U5Z .LG,.L5za0
v 10,4,224
gn 0,10,0
a 5,0
U5C .L5za1,_w52_u1
v 10,4,224
gO
gq 11,240
gn 5,11,0
U5C .L5za2,_w52_u1
v 10,4,224
gM
gq 11,240
gn 5,11,8
U5C .L5za3,_w52_u1
gI
.LG:
ret
AY w52_b15_unfold_z3_r0_2s_dir_asm
U5Z .LC,.L5z00
v 10,11,224
gn 0,10,0
I 4,5,11,0
a 6,0
U5C .L5z01,_w52_u2
v 10,11,224
gO
gn 4,11,16
gq 12,240
gn 5,12,0
U5C .L5z02,_w52_u1
v 10,11,224
gM
gn 4,11,24
gq 12,240
gn 5,12,8
U5C .L5z03,_w52_u1
gI
.LC:
ret
AY w52_b15_unfold_z3_r2_2s_dir_asm
U5Z .LF,.L5z30
v 10,11,224
gn 0,10,0
gn 4,11,0
a 5,0
U5C .L5z31,_w52_u1
v 10,11,224
gO
gn 4,11,8
gq 12,240
gn 5,12,0
U5C .L5z32,_w52_u1
v 10,11,224
gM
I 4,5,11,16
gq 12,240
gn 6,12,8
U5C .L5z33,_w52_u2
gI
.LF:
ret
