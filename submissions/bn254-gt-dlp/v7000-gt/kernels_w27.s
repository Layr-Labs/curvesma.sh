.macro gz a
udiv x15,\a,x19
msub x16,x15,x19,\a
M 15,184
A 17,0
.endm
.macro gB a
P 21,\a,112
N 12,128
.endm
.macro AL a,b,c
lsr x\a,x\b,#\c
.endm
.macro E3 a,b
stp xzr,xzr,[x\a,#\b]
.endm
.macro Dy
B8 10,0
E 15,15,0
.endm
.macro BS
a8 0
F 11,11,24
.endm
.macro hj
gz x3
.endm
.macro ho
B 6,2f
and x7,x6,#65535
AL 6,6,16
As 6,14,6,3
.endm
.macro hq
ldr x0,[x6],#8
staddb w13,[x0]
v 7
n 3b
.endm
.macro hr
J0 272
M 5,160
M 6,176
r 0,4,224
.endm
.macro E2
BR
I 16,0,4
.endm
.macro hu
N 3,152
gT x3
P 19,20,96
.endm
.macro hv
B8 11,15
B8 17,0
E 15,15,0
.endm
.macro gO
Bh
v 16
n 1b
.endm
.macro gP
F 10,11,14
Dy
.endm
.macro AK a,b
F \a,\a,\b
.endm
.macro u a
AK 11,\a
.endm
.macro BH a
lsl \a,\a,#3
.endm
.macro A6 a,b
tbz x9,\a,\b
.endm
.macro AM a,b
sub \a,\a,\b
.endm
.macro Ap a,b
P \a,\b,224
.endm
.macro Aa a
O \a,\a,13
.endm
.macro Ac a
O \a,\a,15
.endm
.macro BV a,b,c
N \a,240
S 5,\a,\b
a2 \c,_w52_u1
.endm
.macro BW a,b,c
Bd 17,\a
C 16,17,29,\b
Bd 16,\c
.endm
.macro gS a
AL 8,9,4
B 8,\a
and x9,x9,#15
.endm
.macro BX a,b,c,d
t \a,\b,\c,\d,#0x7fffffffffff
.endm
.macro Aq
Al 0,11
.endm
.macro BI
Ap 10,11
.endm
.macro Ba a
u \a
AK 17,\a
.endm
.macro BJ a,b
v 8
n \a
B 9,\b
.endm
.macro gQ a,b
tst x20,x20
csel \a,\a,\b,pl
.endm
.macro BT a,b,c
H \a,\b,64
H \c,\a,64
.endm
.macro gR a
a 5,0
a2 \a,_w52_u1
.endm
.macro BU
A 10,11
.endm
.macro J3
b _w52_cf
.endm
.macro J8 a,b,c
AF 2,3,\a,\b
AF 4,5,\a,\c
.endm
.macro S a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro As a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro M a,b
str x\a,[sp,#\b]
.endm
.macro N a,b
ldr x\a,[sp,#\b]
.endm
.macro Ah a,b,c
str x\a,[x\b,#\c]
.endm
.macro Ja a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro Al a,b
ldr x\a,[x\b]
.endm
.macro G a,b,c
ldr x\a,[x\b,x\c]
.endm
.macro AZ a
mov x\a,xzr
.endm
.macro Bh
Aq
a8 0
Al 0,17
BS
AK 17,24
.endm
.macro Bm
Aq
BS
Ai 16,16,1
n 1b
.endm
.macro gK
N 10,224
Ah 0,10,16
BQ 272
.endm
.macro KP4
and x11,x10,#65535
AL 10,10,16
As 10,14,10,3
.endm
.macro gV
A 14,7
neg x0,x7
tst x15,#1
csel x20,x0,x7,ne
.endm
.macro gL
Ah 0,10,8
S 0,10,16
.endm
.macro gN
Ah 0,10,0
S 0,10,8
.endm
.macro gW
hr
.endm
.macro gq
AM x9,#4
a7 11,15
.endm
.macro v a
Ai \a,\a,1
.endm
.macro BK a,b,c
adds \a,\a,\b
k \c
.endm
.macro l a,b
Xr4 \a,\a,\b
.endm
.macro hn
V x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24
.endm
.macro X1
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
.endm
.macro X9
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
.endm
.arch armv8.7-a+ls64
.text
.macro AF a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro O a,b,c
add x\a,x\b,x\c
.endm
.macro J a,b
mov x\a,x\b
.endm
.macro Xr4 a,b,c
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
.macro hG
E 0,0,1
E 2,2,3
E 4,4,5
E 6,6,7
E 0,0,2
.endm
.macro hk
hG
E 4,4,6
.endm
.macro F a,c,e
add x\a,x\c,x\e
.endm
.macro Z a,c,e
sub x\a,x\c,x\e
.endm
.macro Ai a,c,e
subs x\a,x\c,#\e
.endm
.macro j a,c,e
adds x\a,x\c,x\e
.endm
.macro E a,c,e
orr x\a,x\c,x\e
.endm
.macro A a,c
mov x\a,x\c
.endm
.macro a a,c
mov x\a,#\c
.endm
.macro B a,c
cbz x\a,\c
.endm
.macro K a,c
cbnz x\a,\c
.endm
.macro L a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro C a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro P a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro r a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro B5 a,c
adr x\a,\c
.endm
.macro Jd a,c,e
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
.macro he
r 19,20,16
r 21,22,32
r 23,24,48
.endm
.macro J0 f
stp x29,x30,[sp,#-\f]!
he
r 25,26,64
r 27,28,80
.endm
.macro hg
P 23,24,48
P 21,22,32
P 19,20,16
.endm
.macro BQ f
P 27,28,80
P 25,26,64
hg
ldp x29,x30,[sp],#\f
.endm
.macro hD
hk
E 0,0,4
E 16,16,0
.endm
.macro MO p
ld64b x0,[x\p]
hD
.endm
.macro NO a,c,e,f
C 0,1,8,\a
C 2,3,8,\c
C 4,5,8,\e
C 6,7,8,\f
hD
.endm
.macro NZ a,c,e,f
e \a
e \c
e \e
e \f
.endm
.macro Xc
staddb w10,[x3]
.endm
.macro Xh
staddb w10,[x4]
.endm
.macro Xr
staddb w10,[x5]
.endm
.macro Xs
staddb w10,[x6]
.endm
.macro Z2
staddb w10,[x0]
.endm
.macro ha
Z2
Aa 0
Z2
Ac 0
Z2
.endm
.macro Za
staddb w10,[x1]
.endm
.macro gA
staddb w10,[x2]
.endm
.macro gG
staddb w10,[x7]
.endm
.macro hB
add x9,x9,#64
ha
Za
Aa 1
Za
Ac 1
Za
gA
Aa 2
gA
Ac 2
gA
Xc
Aa 3
Xc
Ac 3
Xc
Xh
Aa 4
Xh
Ac 4
Xh
Xr
Aa 5
Xr
Ac 5
Xr
Xs
Aa 6
Xs
Ac 6
Xs
gG
Aa 7
gG
Ac 7
gG
.endm
.macro hA a,b,c
ld64b x0,[\c]
st64b x0,[\a]
stp x1,x0,[\b,#-16]!
stp x3,x2,[\b,#-16]!
stp x5,x4,[\b,#-16]!
stp x7,x6,[\b,#-16]!
add \c,\c,#64
add \a,\a,#64
.endm
.macro hC
hA x19,x20,x21
hA x22,x23,x24
.endm
.p2align 4
.globl w25_b15_snap_2par_ls64_asm
w25_b15_snap_2par_ls64_asm:
B 4,.L00
stp x19,x20,[sp,#-64]!
X1
J 19,0
As 20,0,4,4
J 21,1
J 22,2
As 23,2,4,4
J 24,3
J 25,4
l 25,64
c .L01
.p2align 4
.L02:
.rept 8
hC
.endr
l 25,64
h .L02
.L01:
BK x25,#64,.Li
l 25,8
c .L03
.L04:
hC
l 25,8
h .L04
.L03:
BK x25,#8,.Li
.L05:
ldr x0,[x21],#8
str x0,[x19],#8
str x0,[x20,#-8]!
ldr x1,[x24],#8
str x1,[x22],#8
str x1,[x23,#-8]!
l 25,1
n .L05
.Li:
X9
ldp x19,x20,[sp],#64
.L00:
ret
.macro Xp0 a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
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
.macro Xa a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
S 16,30,\a
As 16,16,25,7
s x16,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q
.endm
.p2align 4
.macro gX a,b
add \a,\a,\b,lsl #6
ld64b x8,[\a]
O 0,26,8
O 1,26,9
O 2,26,10
O 3,26,11
O 4,26,12
O 5,26,13
O 6,26,14
.endm
.macro Bd a,b
add x\a,x\a,x\b,lsl #6
ld64b x8,[x\a]
O 0,0,8
O 1,1,9
O 2,2,10
O 3,3,11
O 4,4,12
O 5,5,13
O 6,6,14
.endm
.macro Q a,b
ldp x8,x9,[x30,#\b]
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.macro j0 r,q,i
umulh x16,x\r,x\i
msub x\r,x16,x\q,x\r
.endm
.macro j1 a,b,c,d
j0 \a,8,9
j0 \b,10,11
j0 \c,12,13
j0 \d,14,15
.endm
.macro j2
ldp x0,x1,[x28],#48
C 2,3,28,-32
C 4,5,28,-16
Ja 26,0,0,55
BX x19,x1,x0,#55
BX x20,x2,x1,#38
BX x21,x3,x2,#21
Ja 22,3,4,47
BX x23,x4,x3,#51
BX x24,x5,x4,#34
AL 25,5,17
C 16,17,29,0
gX x16,x19
BW 20,16,21
BW 22,32,23
BW 24,48,25
ld64b x8,[x30]
j1 0,1,2,3
add x16,x30,#64
ld64b x8,[x16]
j0 4,8,9
j0 5,10,11
j0 6,12,13
stp x0,x1,[x27],#112
J8 27,-96,-80
Ah 6,27,-64
gX x17,x19
C 16,17,29,64
Bd 16,20
BW 21,80,22
BW 23,96,24
Bd 17,25
Q 0,112
add x16,x30,#128
ld64b x8,[x16]
j1 1,2,3,4
Q 5,192
Q 6,208
AF 0,1,27,-56
J8 27,-40,-24
Ah 6,27,-8
.endm
.p2align 4
.globl w25_pack14_p51_priv47_u384_ls64_asm
w25_pack14_p51_priv47_u384_ls64_asm:
B 2,.L09
AM sp,#112
stp x19,x20,[sp,#0]
X1
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
M 2,96
lsr x7,x2,#2
J 27,0
J 28,1
J 29,3
J 30,4
B 7,.L4t
.p2align 4
.Lw25p_w:
j2
j2
j2
j2
l 7,1
n .Lw25p_w
.L4t:
N 7,96
and x7,x7,#3
B 7,.L4e
.L41:
j2
l 7,1
n .L41
.L4e:
P 29,30,80
P 27,28,64
X9
P 19,20,0
add sp,sp,#112
.L09:
ret
.p2align 4
.globl _w26_b15_apply_c3_fused_ls64_asm
_w26_b15_apply_c3_fused_ls64_asm:
subs x14,x1,x0
b.ls .L2
mov w10,w2
J 13,3
J 15,4
J 9,0
l 14,1024
c .L0a
.L0b:
.macro gH
ld64b x0,[x9]
.endm
.rept 16
gH
hB
.endr
l 14,1024
h .L0b
.L0a:
BK x14,#1024,.L2
l 14,64
c .L0c
.L0d:
gH
hB
l 14,64
h .L0d
.L0c:
BK x14,#64,.L2
.L0e:
ldr x0,[x9],#8
ha
l 14,8
n .L0e
.L2:
ret
.macro gZ a,b,c
Ai \a,\b,\c
.endm
.macro Az a
.p2align 4
.globl \a
\a:
.endm
.macro H a,c,e
add x\a,x\c,#\e
.endm
.macro I a,c,e
orr x\a,x\c,x\e
.endm
.macro AU a,c,e
ldp x\a,x\c,[x8,#\e]
.endm
.macro U a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro W a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro hF f
stp x29,x30,[sp,#-\f]!
U 19,20,16
U 21,22,32
U 23,24,48
U 25,26,64
U 27,28,80
.endm
.macro gw f
W 27,28,80
W 25,26,64
W 23,24,48
W 21,22,32
W 19,20,16
ldp x29,x30,[sp],#\f
.endm
.macro BR
I 0,0,1
I 2,2,3
I 4,4,5
I 6,6,7
I 0,0,2
I 4,4,6
.endm
.macro p
BR
I 16,0,4
.endm
.macro i p
ld64b x0,[x\p]
BR
I 0,0,4
I 16,16,0
.endm
.macro y1 p
st64b x20,[x\p]
.endm
.macro y3 p
H \p,\p,768
.endm
.macro Ak q,a,c,e,f
\q \a
\q \c
\q \e
\q \f
.endm
.macro gY q
Ak \q,8,9,10,11
Ak \q,12,13,14,15
Ak \q,19,28,29,30
.endm
.macro Y
tst x16,#0x8080808080808080
.endm
.macro hd
ld64b x0,[x8]
p
i 9
i 10
i 11
Ak MO,12,13,14,15
.endm
.macro T h,y
hd
Ak MO,19,28,29,30
Y
b.ne \h
\y:
gY y1
gY y3
.endm
.macro X g,o
and x16,x\g,#0x8080808080808080
cbz x16,1f
2:
rbit x13,x16
clz x13,x13
O 14,8,12
H 14,14,\o
add x14,x14,x13,lsr #3
str w14,[x10,x11,lsl #2]
H 11,11,1
sub x13,x16,#1
ands x16,x16,x13
b.ne 2b
1:
.endm
.macro go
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
.macro gp a,c,e,f
E3 8,\a
E3 8,\c
E3 8,\e
E3 8,\f
.endm
.macro gn a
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
AU 0,1,-512
AU 2,3,-496
AU 4,5,-480
AU 6,7,-464
p
gn NO
Y
b.ne \h
\y:
gp -512,-496,-480,-464
gn NZ
H 8,8,1024
.endm
.macro q a,c
\a:
adr x15,\c
b .L0g
.endm
.macro y0
AU 0,1,0
AU 2,3,16
AU 4,5,32
AU 6,7,48
.endm
.macro y2
ld64b x0,[x8]
.endm
.macro Ay u
5:
\u
I 13,0,1
I 14,2,3
I 16,4,5
I 13,13,14
I 14,6,7
I 16,16,14
I 16,16,13
Y
b.eq 6f
go
6:
H 8,8,64
gZ 9,9,1
b.ne 5b
.endm
Az w27_scanzero_12x8_ls64_asm
.macro A4 a
gZ 17,17,\a
.endm
.macro g a
adds x17,x17,\a
.endm
B 0,.Lj
B 1,.Lj
hF 192
Z 4,3,0
U 2,4,96
str xzr,[sp,#112]
J 17,1
.irp k,20,21,22,23,24,25,26,27
mov x\k,#0
.endr
J 8,0
A4 12
c .L0h
BT 9,8,10
BT 11,10,12
BT 13,12,14
BT 15,14,19
BT 28,19,29
H 30,29,64
A4 84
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
A4 96
h .L0j
.L0i:
g #84
c .L0k
.p2align 4
.L0l:
T .L0L,.L0M
A4 12
h .L0l
.L0k:
g #12
k .L0
A4 8
c .L0m
hd
Y
n .L0N
.L0n:
Ak y1,8,9,10,11
Ak y1,12,13,14,15
H 8,8,512
B 17,.L0
b .Ld
.L0h:
g #12
k .L0
b .Ld
.L0m:
g #8
k .L0
.Ld:
y2
p
Y
n .L0o
.L0p:
y1 8
H 8,8,64
A4 1
n .Ld
.L0:
N 0,112
gw 192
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
J 0,8
a 1,1
.L0f:
U 8,9,120
U 10,11,136
U 12,13,152
U 14,16,168
J 8,0
J 9,1
W 10,12,96
N 11,112
Ay y2
M 11,112
W 14,16,168
W 12,13,152
W 10,11,136
W 8,9,120
br x16
Az w27_scanzero_64l_nols64_asm
B 0,.Lk
B 1,.Lk
hF 112
Z 12,3,0
J 10,2
a 11,0
J 17,1
H 8,0,512
A4 64
c .L0q
.p2align 4
.L0r:
o .L0O,.L0P
o .L0Q,.L0R
o .L0S,.L0T
o .L0U,.L0V
A4 64
h .L0r
.L0q:
g #64
A4 16
c .L0s
.p2align 4
.L0t:
o .L0W,.L0X
A4 16
h .L0t
.L0s:
AM x8,#512
g #16
k .L0u
.L0v:
y0
p
Y
n .L0w
.L0x:
gp 0,16,32,48
H 8,8,64
A4 1
n .L0v
.L0u:
J 0,11
gw 112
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
U 8,9,96
AM x8,#512
a 9,16
Ay y0
W 8,9,96
br x15
.L0w:
y0
go
b .L0x
.macro KH a
.p2align 4
.globl w30_\a
w30_\a:
.Lq\a:
.endm
.macro KC_ls64
H 9,9,64
gH
.endm
.macro KC_nols64
H 9,9,64
C 0,1,9,0
C 2,3,9,16
C 4,5,9,32
C 6,7,9,48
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
H 8,0,\n
str x8,[\a]
.endm
.macro y m,o,a,b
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
.macro gI m,o,a,b,c,d
\o \a,x24,\a
KP\m \a,x13,24
\o \b,x25,\b
\o \c,x25,\c
\o \d,x25,\d
stp \b,\c,[x0]
str \d,[x0,#16]
.endm
.macro X0 o
\o x2,x25,x2
\o x3,x25,x3
\o x4,x25,x4
\o x5,x25,x5
.endm
.macro Je o,b
X0 \o
stp x2,x3,[\b]
stp x4,x5,[\b,#16]
.endm
.macro Qh o,b
Je \o,\b
\o x6,x25,x6
\o x7,x25,x7
stp x6,x7,[\b,#32]
.endm
.macro gU m,o
\o x1,x24,x1
KP\m x1,x19,32
Je \o,x0
.endm
.macro U5O m,o
\o x1,x24,x1
KP\m x1,x26,40
Je \o,x0
\o x6,x25,x6
Ah 6,0,32
.endm
.macro Xg6 m,o
\o x1,x24,x1
KP\m x1,x27,48
Qh \o,x0
.endm
.macro KHL o,n
\o x1,x24,x1
a 0,\n
ldadd x0,x8,[x1]
Qh \o,x8
.endm
.macro KHV o,n
\o x1,x24,x1
Al 8,1
H 0,8,\n
str x0,[x1]
Qh \o,x8
.endm
.macro Xk8 o
\o x1,x25,x1
X0 \o
\o x6,x25,x6
\o x7,x25,x7
AF 1,2,8,48
AF 3,4,8,64
AF 5,6,8,80
Ah 7,8,96
.endm
.macro Xg7 o,a
KC_\a
\o x0,x25,x0
\o x1,x25,x1
X0 \o
\o x6,x25,x6
\o x7,x25,x7
AF 0,1,8,48
J8 8,64,80
AF 6,7,8,96
.endm
.macro KY_ls64
KC_ls64
A 8,1
br x8
.endm
.macro KY_nols64
H 1,9,64
br x2
.endm
.macro KY_m80
KY_nols64
.endm
.macro Bg m,s,o,t,i
KH \s\()_c6\t
Xg6 \m,\o
KT\t
KH \s\()_c5\t
U5O \m,\o
KT\t
KH \s\()_c41\t
gU \m,\o
y \m,\o,x6,x7
KT\t
KH \s\()_c4\t
gU \m,\o
KT\t
KH \s\()_c32\t
gI \m,\o,x1,x2,x3,x4
d \m,\o,x5,x6,x7
KT\t
KH \s\()_c31\t
gI \m,\o,x1,x2,x3,x4
y \m,\o,x5,x6
KT\t
KH \s\()_c3\t
gI \m,\o,x1,x2,x3,x4
KT\t
KH \s\()_c22\t
d \m,\o,x1,x2,x3
d \m,\o,x4,x5,x6
KT\t
KH \s\()_c211\t
d \m,\o,x1,x2,x3
y \m,\o,x4,x5
y \m,\o,x6,x7
KT\t
KH \s\()_c21\t
d \m,\o,x1,x2,x3
y \m,\o,x4,x5
KT\t
KH \s\()_c2\t
d \m,\o,x1,x2,x3
KT\t
KH \s\()_c13\t
y \m,\o,x1,x2
y \m,\o,x3,x4
y \m,\o,x5,x6
KT\t
KH \s\()_c12\t
y \m,\o,x1,x2
y \m,\o,x3,x4
KT\t
KH \s\()_c11\t
y \m,\o,x1,x2
KT\t
KH \s\()_h13\t
KH\m \o,104
KT\t
KH \s\()_k7\t
Xk8 \o
KT\t
KH \s\()_h14c8\t
KH\m \o,112
Xg7 \o,\i
KT\t
KH \s\()_c1hyb\t
KY_\i
.endm
.macro gJ m,t,i
Bg \m,p,add,d\t,\i
Bg \m,p,add,e\t,\i
Bg \m,n,sub,d\t,\i
Bg \m,n,sub,e\t,\i
.endm
gJ L,_ls64,ls64
gJ L,_nols64,nols64
gJ V,_v80,m80
AY w30_polx_7d_get_stub_ptr
cmp x0,#215
b.hi .Lqb
B5 2,.Lqj
ldrsw x3,[x2,x0,lsl #2]
F 0,2,3
ret
.Lqb:
a 0,0
ret
.macro D a
.long .Lq\a-.Lqj
.endm
.macro Be s,t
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
.macro Sc t
Be p,d\t
Be p,e\t
Be n,d\t
Be n,e\t
.endm
.p2align 2
.Lqj:
Sc _ls64
Sc _nols64
Sc _v80
.macro BC
add x17,x22,x24,lsl #6
a 15,8
2:
ldr x0,[x17],#8
B 0,3f
and x8,x0,#0xffff
lsr x9,x0,#16
Jd 9,14,9
4:
ldr x10,[x9],#8
staddb w13,[x10]
Ai 8,8,1
n 4b
3:
Ai 15,15,1
n 2b
.endm
AY w32_b15_unfold_full8_ls64_asm
B 3,.Ly8
stp x29,x30,[sp,#-64]!
he
Z 19,0,2
A 20,1
A 21,2
A 12,3
As 22,4,2,6
A 14,5
mov w13,w6
Ai 12,12,8
c .Lyb
.p2align 4
.Ly6:
A 24,19
a 16,0
.rept 8
add x17,x22,x19,lsl #6
ld64b x0,[x17]
hG
E 4,4,6
E 16,16,0
E 16,16,4
j 19,19,20
m 1f
Z 19,19,21
1:
.endr
K 16,.Ly9
.Ly7:
Ai 12,12,8
h .Ly6
.Lyb:
BK x12,#8,.Ly5
A 24,19
.Lyc:
BC
j 24,24,20
m 5f
Z 24,24,21
5:
v 12
n .Lyc
A 19,24
b .Ly5
.Ly9:
a 23,8
.Lya:
BC
j 24,24,20
m 6f
Z 24,24,21
6:
v 23
n .Lya
b .Ly7
.Ly5:
F 0,19,21
hg
ldp x29,x30,[sp],#64
.Ly8:
ret
.macro a1 lb,end_lb
B 3,\end_lb
hr
B5 16,\lb
J3
\lb:
Ap 0,4
N 14,160
ldr w13,[sp,#176]
.endm
.macro gT r
P 1,2,136
madd x6,\r,x1,x0
udiv x7,x6,x2
msub x6,x7,x2,x6
M 6,248
.endm
.macro gE
cmp x16,#0
cset x0,ne
N 15,184
F 8,15,0
Z 16,16,0
M 16,192
r 17,19,200
A 19,8
.endm
.macro gF breg,dreg
tst x20,x20
Z 9,\breg,11
cneg x9,x9,mi
udiv x9,x9,\dreg
H 9,9,1
cmp x9,x19
csel x9,x19,x9,hi
Z 19,19,9
.endm
.macro a3 d
N 16,192
P 17,19,200
P 1,2,136
AK 17,1
cmp x17,x2
c 1f
Z 17,17,2
1:
v 19
n \d
N 0,248
.endm
.macro gM r
G 0,22,\r
G 1,23,\r
G 2,24,\r
G 3,25,\r
G 4,26,\r
G 5,27,\r
G 6,28,\r
G 7,29,\r
.endm
.macro a0 a
G 6,\a,10
ho
3:
hq
2:
.endm
.macro gx
a0 22
a0 23
a0 24
a0 25
a0 26
a0 27
a0 28
a0 29
.endm
AY w32_b15_unfold_8tab_dir_asm
a1 .L8cf,.Lyg
C 22,23,4,0
C 24,25,4,16
C 26,27,4,32
C 28,29,4,48
hu
gB 5
sub x4,x21,#8
gQ x4,xzr
M 4,232
A 21,5
hj
.L8p:
lsl x11,x17,#3
gE
.L8r:
N 4,232
gF 4,x21
gS .L8t
.p2align 4
.Lm:
BU
gM 11
u 20
E2
.rept 15
gM 11
F 11,11,20
BR
I 0,0,4
I 16,16,0
.endr
K 16,.Lb
.La:
BJ .Lm,.L8w
.L8t:
BU
.Ln:
gM 10
E2
B 16,.Lp
gx
.Lp:
AK 10,20
v 9
n .Ln
A 11,10
.L8w:
B 19,.L8n
u 12
b .L8r
.Lb:
a 16,16
.Ll:
gx
AK 10,20
v 16
n .Ll
b .La
.L8n:
a3 .L8p
BQ 272
.Lyg:
ret
.macro Xb
umulh x12,x14,x15
F 26,26,12
umulh x12,x17,x16
F 26,26,12
Ja 15,14,0,52
.endm
.macro BL
add x16,x16,x15,lsl #7
.endm
.macro Xqa a,b,c,d,e,f,g,h,i,j,k,m,n,p
ldp x14,x17,[x28],#112
C 15,16,29,-128
umulh x26,x14,x15
umulh x12,x17,x16
F 26,26,12
Ja 15,14,0,52
AL 25,14,52
S 16,30,0
BL
Xp0 x16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
.endm
.macro BP a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r,s,t
ldp x14,x17,[x28,#\a]
ldp x15,x16,[x29,#\b]
Xb
lsr x14,x14,#52
orr x25,x25,x14,lsl #\d
ldr x16,[x30,#\c]
BL
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro Xq0 a,b,c,e,f,g,h,i,j,k,m,n,p,q,r,s,t
C 14,17,28,\a
C 15,16,29,\b
Xb
AL 25,14,52
S 16,30,\c
BL
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro f a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r
ubfx x15,x17,#0,#52
lsr x14,x17,#52
orr x25,x25,x14,lsl #\b
ldr x16,[x30,#\a]
BL
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro Xpa a,c,d,e,f,g,h,i,j,k,m,n,p,q,r
Ja 15,17,0,52
AL 25,17,52
S 16,30,\a
BL
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro V a,b,c,d,e,f,g,h,i,j,k,m,n,p
Xqa \a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 8,6,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BP -96,-112,16,13,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 24,20,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BP -80,-96,32,27,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xa 112,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xpa 40,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BP -64,-80,48,7,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 56,15,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BP -48,-64,64,23,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 72,31,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xa 120,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xq0 -32,-48,80,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 88,8,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BP -16,-32,96,16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 104,24,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xa 128,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
add x26,x26,#32
lsr x26,x26,#56
add x16,x29,x26,lsl #7
ld64b x8,[x16]
subs \a,\a,x8
sbcs \b,\b,x9
sbcs \c,\c,x10
sbcs \d,\d,x11
sbcs \e,\e,x12
sbcs \f,\f,x13
sbcs \g,\g,x14
sbcs \h,\h,x15
H 16,16,64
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
B 1,.Ly4
AM sp,#128
U 19,20,0
X1
U 27,28,64
U 29,30,80
Xr4 16,1,7
M 16,96
A 27,0
A 28,2
H 29,3,128
A 30,4
AZ 0
AZ 1
AZ 2
AZ 3
AZ 4
AZ 5
AZ 6
AZ 7
.macro z
ldr x16,[sp,#96]
.endm
c .Lw32c14_t1
.p2align 4
.Lw32c14_w:
hn
V x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5
V x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22
V x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3
V x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20
V x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1
V x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7
z
Xr4 16,16,7
M 16,96
h .Lw32c14_w
.Lw32c14_t1:
z
H 16,16,7
M 16,96
B 16,.Ly1
.Ly0:
hn
A 0,6
A 1,7
A 2,19
A 3,20
A 4,21
A 5,22
A 6,23
A 7,24
z
l 16,1
M 16,96
n .Ly0
.Ly1:
AF 0,1,27,0
J8 27,16,32
AF 6,7,27,48
W 29,30,80
W 27,28,64
X9
W 19,20,0
add sp,sp,#128
.Ly4:
ret
.macro a5 sk
ld64b x0,[x10]
E2
B 16,\sk
a 15,0
1:
ldr x6,[x10,x15,lsl #3]
ho
3:
hq
2:
H 15,15,1
cmp x15,#8
b.lt 1b
\sk:
AK 10,20
.endm
.p2align 4
.globl w48_b15_unfold_hi_ls64_asm
w48_b15_unfold_hi_ls64_asm:
a1 .L48cf,.L9
A 22,4
hu
gB 25
BH x20
BH x21
BH x25
BH x12
O 23,22,21
AM x23,#64
gQ x23,x22
hj
.Le:
As 11,22,17,6
gE
.Lf:
gF 23,x25
gS .Lg
.p2align 4
.L7:
BU
ld64b x0,[x11]
u 20
E2
.rept 15
ld64b x0,[x11]
F 11,11,20
BR
I 0,0,4
I 16,16,0
.endr
K 16,.L5
.L4:
BJ .L7,.Lh
.Lg:
BU
.L8:
a5 .L48tn
v 9
n .L8
A 11,10
.Lh:
B 19,.Lc
u 12
b .Lf
.L5:
a 24,16
.L6:
a5 .L48hn
v 24
n .L6
b .L4
.Lc:
a3 .Le
BQ 272
.L9:
ret
.macro B8 b,d
Al 0,\b
G 1,\b,24
G 2,\b,25
G 3,\b,26
G 4,\b,27
G 5,\b,28
G 6,\b,29
G 7,\b,30
hk
E \d,0,4
.endm
.macro a7 b,d
Al 0,\b
G 1,\b,24
G 2,\b,25
G 3,\b,26
E 0,0,1
E 2,2,3
E \d,0,2
.endm
.macro a8 g
B \g,9f
and x1,x\g,#65535
AL 2,\g,16
P 3,4,160
ldr w5,[sp,#176]
Jd 2,3,2
8:
ldr x6,[x2],#8
AK 6,4
ldrb w7,[x6]
add w7,w7,w5
strb w7,[x6]
v 1
n 8b
9:
.endm
.macro hz z
N 22,152
B 22,\z
gT x22
P 19,20,96
gB 13
A 24,20
F 25,24,20
F 26,25,20
F 27,26,20
F 28,27,20
F 29,28,20
F 30,29,20
F 14,30,20
gz x22
A 22,4
F 23,22,21
sub x23,x23,#8
tst x20,x20
csel x23,x23,x22,pl
.endm
.macro hy
Jd 11,22,17
gE
.endm
.macro a6
gF 23,x13
.endm
.macro a2 lb,tg
B5 16,\lb
M 16,216
b \tg
\lb:
.endm
.macro a4 r0,c0
B 3,\r0
J0 272
M 5,160
M 7,176
r 0,4,224
M 6,240
B5 16,\c0
J3
\c0:
.endm
.p2align 4
_w52_cf:
r 1,2,136
M 3,152
AL 9,3,5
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
Z 6,2,1
cmp x6,x14
h .LV
A 14,6
neg x20,x6
.LV:
a 15,1
.LW:
B 11,.L1
udiv x6,x10,x11
msub x7,x6,x11,x10
madd x8,x6,x13,x12
cmp x8,x9
b.hi .LY
B 7,.L1
cmp x7,x14
h .LX
A 19,8
gV
.LX:
BU
A 11,7
A 12,13
A 13,8
eor x15,x15,#1
b .LW
.LY:
Z 6,9,12
udiv x6,x6,x13
B 6,.L1
msub x7,x6,x11,x10
B 7,.L1
cmp x7,x14
h .L1
madd x19,x6,x13,x12
gV
.L1:
BH x20
lsl x21,x2,#3
BH x14
neg x15,x21
gQ x15,x21
r 19,20,96
r 21,14,112
M 15,128
br x16
.p2align 4
_w52_u1:
M 5,168
hz .LO
.LJ:
hy
.LL:
a6
AL 8,9,5
B 8,.L3
and x9,x9,#31
.p2align 4
.Lt:
B8 11,15
gP
AK 10,14
Dy
AK 10,14
Dy
K 15,.Ly
F 11,10,14
BJ .Lt,.LN
.L3:
A6 #4,.Ls
AM x9,#16
B8 11,15
gP
K 15,.LZ
F 11,10,14
B 9,.LN
.Ls:
A6 #3,.Lr
AM x9,#8
B8 11,15
K 15,.Lz
u 14
B 9,.LN
.Lr:
A6 #2,.Lo
gq
K 15,.Lx
u 27
.Lo:
B 9,.LN
A6 #1,.Lm1
Aq
G 1,11,24
E 15,0,1
K 15,.Lw2
u 25
A6 #0,.LN
.Lm1:
Aq
K 0,.Lw1
u 24
.LN:
B 19,.LK
u 12
b .LL
.Ly:
a 16,32
1:
Bm
BJ .Lt,.LN
b .L3
.LZ:
a 16,16
1:
Bm
b .Ls
.Lz:
a 16,8
1:
Bm
b .Lr
.Lx:
a 16,4
1:
Bm
b .Lo
.Lw2:
BS
Aq
BS
A6 #0,.LN
b .Lm1
.Lw1:
BS
b .LN
.LK:
a3 .LJ
.LO:
N 16,216
br x16
.p2align 4
_w52_u2:
M 6,168
hz .LU
Z 5,5,4
M 5,256
.LP:
hy
N 5,256
F 17,11,5
.LR:
a6
gS .Lv8
.p2align 4
.Lw:
hv
gP
F 10,17,14
Dy
K 15,.LB
u 14
u 14
F 17,10,14
BJ .Lw,.LT
.Lv8:
A6 #3,.Lv
AM x9,#8
hv
K 15,.LB8
Ba 14
B 9,.LT
.Lv:
A6 #2,.Lu
gq
a7 17,0
E 15,15,0
K 15,.LA
Ba 27
.Lu:
B 9,.LT
A6 #1,.Lu1
Aq
G 1,11,24
Al 2,17
G 3,17,24
E 0,0,1
E 2,2,3
E 15,0,2
K 15,.LS
Ba 25
A6 #0,.LT
.Lu1:
Aq
Al 1,17
E 15,0,1
K 15,.LM
Ba 24
.LT:
B 19,.LQ
Ba 12
b .LR
.LB:
a 16,16
1:
gO
BJ .Lw,.LT
b .Lv8
.LB8:
a 16,8
1:
gO
b .Lv
.LA:
a 16,4
1:
gO
b .Lu
.LS:
Bh
Bh
A6 #0,.LT
b .Lu1
.LM:
Bh
b .LT
.LQ:
a3 .LP
.LU:
N 16,216
br x16
AY w52_b15_unfold_z12_1span_dir_asm
B 3,.LH
gW
B5 16,.LD
J3
.LD:
Ap 0,4
gR .L5z1b
BQ 272
.LH:
ret
AY w52_b15_unfold_z12_2span_dir_asm
B 3,.LI
gW
B5 16,.LE
J3
.LE:
Ap 0,10
C 4,5,10,0
a 6,0
a2 .L5z2b,_w52_u2
BQ 272
.LI:
ret
AY w52_b15_unfold_z3_all1_dir_asm
a4 .LG,.L5za0
Ap 10,4
S 0,10,0
gR .L5za1
Ap 10,4
gN
BV 11,0,.L5za2
Ap 10,4
gL
BV 11,8,.L5za3
gK
.LG:
ret
AY w52_b15_unfold_z3_r0_2s_dir_asm
a4 .LC,.L5z00
BI
S 0,10,0
C 4,5,11,0
a 6,0
a2 .L5z01,_w52_u2
BI
gN
S 4,11,16
BV 12,0,.L5z02
BI
gL
S 4,11,24
BV 12,8,.L5z03
gK
.LC:
ret
AY w52_b15_unfold_z3_r2_2s_dir_asm
a4 .LF,.L5z30
BI
S 0,10,0
S 4,11,0
gR .L5z31
BI
gN
S 4,11,8
BV 12,0,.L5z32
BI
gL
C 4,5,11,16
N 12,240
S 6,12,8
a2 .L5z33,_w52_u2
gK
.LF:
ret

.text
.globl opt2_cone3_interior_asm
opt2_cone3_interior_asm:
ldr x1,[x0,#24]
ldr x2,[x0,#32]
ldr x3,[x0,#40]
neg x2,x2
add x4,x1,x2
add x4,x4,x3
cmp x4,#0
b.le .Lopt2_cone_reject
cmp x1,x2
b.gt .Lopt2_cone_second
b.lt .Lopt2_cone_reject
cmp x2,x3
b.gt .Lopt2_cone_second
b.lt .Lopt2_cone_reject
cmp x3,x1
b.le .Lopt2_cone_reject
.Lopt2_cone_second:
cmp x1,x3
b.gt .Lopt2_cone_accept
b.lt .Lopt2_cone_reject
cmp x2,x1
b.gt .Lopt2_cone_accept
b.lt .Lopt2_cone_reject
cmp x3,x2
b.gt .Lopt2_cone_accept
.Lopt2_cone_reject:
mov w0,#0
ret
.Lopt2_cone_accept:
mov w0,#1
ret

.text
.globl box3d_lookup_asm
box3d_lookup_asm:
cmp x2,#0
b.lt .Lbox3_miss
cmp x1,x3
b.lt .Lbox3_miss
cmp x1,x4
b.gt .Lbox3_miss
sub x5,x1,x2
cmp x5,x3
b.lt .Lbox3_miss
add x6,x1,x2
cmp x6,x4
b.gt .Lbox3_miss
ldr x7,[x0,x5,lsl #3]
ldr x8,[x0,x6,lsl #3]
add x0,x7,x8
mov w1,#1
ret
.Lbox3_miss:
mov x0,#0
mov w1,#0
ret

.text
.globl slab9d_inner_asm
slab9d_inner_asm:
cmp x5,#8
b.hs .Lslab9_miss
cmp x6,#16
b.hs .Lslab9_miss
cbz x4,.Lslab9_miss
cmp x1,#8
b.hs .Lslab9_miss
cmp x2,x3
b.hs .Lslab9_miss
lsl x7,x5,#3
add x7,x7,x1
mul x7,x7,x3
udiv x8,x2,x4
msub x9,x8,x4,x2
add x8,x8,x6
cmp x8,#16
b.hs .Lslab9_miss
add x10,x7,x2
ldrb w11,[x0,x10]
cbnz x9,.Lslab9_last
cbz x2,.Lslab9_last
cbz x8,.Lslab9_last
sub x12,x10,#1
ldrb w12,[x0,x12]
add w11,w11,w12
b .Lslab9_done
.Lslab9_last:
sub x12,x4,#1
cmp x9,x12
b.ne .Lslab9_done
cmp x8,#15
b.eq .Lslab9_done
add x12,x2,#1
cmp x12,x3
b.hs .Lslab9_done
add x12,x7,x12
ldrb w12,[x0,x12]
add w11,w11,w12
.Lslab9_done:
mov w0,w11
mov w1,#1
ret
.Lslab9_miss:
mov w0,#0
mov w1,#0
ret

.arch armv8.7-a+ls64
.text
.globl opt2_cone3_exact_asm
opt2_cone3_exact_asm:
stp x29,x30,[sp,#-16]!
sub sp,sp,#256
ldr x7,[x0]
ldr x8,[x0,#8]
ldr x9,[x0,#16]
ldr x10,[x0,#24]
ldr x11,[x0,#32]
ldr x12,[x0,#40]
add x13,x7,x9
add x13,x13,x11
str x13,[sp]
neg x14,x9
sub x14,x14,x11
add x14,x14,x12
str x14,[sp,#8]
sub x15,x8,x9
add x15,x15,x12
str x15,[sp,#16]
neg x13,x11
str x13,[sp,#24]
neg x14,x12
str x14,[sp,#32]
str x10,[sp,#40]
add x13,x7,x8
add x13,x13,x11
str x13,[sp,#48]
neg x13,x8
add x13,x13,x9
add x13,x13,x10
str x13,[sp,#56]
neg x13,x8
sub x13,x13,x11
add x13,x13,x10
str x13,[sp,#64]
str x12,[sp,#72]
neg x13,x10
str x13,[sp,#80]
neg x13,x11
str x13,[sp,#88]
neg x13,x7
str x13,[sp,#96]
neg x13,x8
str x13,[sp,#104]
neg x13,x9
str x13,[sp,#112]
neg x13,x10
str x13,[sp,#120]
neg x13,x11
str x13,[sp,#128]
neg x13,x12
str x13,[sp,#136]
ldr x13,[sp]
neg x13,x13
str x13,[sp,#144]
ldr x13,[sp,#8]
neg x13,x13
str x13,[sp,#152]
ldr x13,[sp,#16]
neg x13,x13
str x13,[sp,#160]
ldr x13,[sp,#24]
neg x13,x13
str x13,[sp,#168]
ldr x13,[sp,#32]
neg x13,x13
str x13,[sp,#176]
ldr x13,[sp,#40]
neg x13,x13
str x13,[sp,#184]
ldr x13,[sp,#48]
neg x13,x13
str x13,[sp,#192]
ldr x13,[sp,#56]
neg x13,x13
str x13,[sp,#200]
ldr x13,[sp,#64]
neg x13,x13
str x13,[sp,#208]
ldr x13,[sp,#72]
neg x13,x13
str x13,[sp,#216]
ldr x13,[sp,#80]
neg x13,x13
str x13,[sp,#224]
ldr x13,[sp,#88]
neg x13,x13
str x13,[sp,#232]
add x1,sp,#96
bl cone_a_ge_other
cbz w4,.Lcone_reject
mov x1,sp
bl cone_a_ge_other
cbz w4,.Lcone_reject
add x1,sp,#48
bl cone_a_ge_other
cbz w4,.Lcone_reject
add x1,sp,#144
bl cone_a_ge_other
cbz w4,.Lcone_reject
add x1,sp,#192
bl cone_a_ge_other
cbz w4,.Lcone_reject
mov w0,#1
b .Lcone_done
.Lcone_reject:
mov w0,#0
.Lcone_done:
add sp,sp,#256
ldp x29,x30,[sp],#16
ret
cone_a_ge_other:
ldr x2,[x0]
ldr x3,[x1]
cmp x2,x3
b.gt .Lge_yes
b.lt .Lge_no
ldr x2,[x0,#8]
ldr x3,[x1,#8]
cmp x2,x3
b.gt .Lge_yes
b.lt .Lge_no
ldr x2,[x0,#16]
ldr x3,[x1,#16]
cmp x2,x3
b.gt .Lge_yes
b.lt .Lge_no
ldr x2,[x0,#24]
ldr x3,[x1,#24]
cmp x2,x3
b.gt .Lge_yes
b.lt .Lge_no
ldr x2,[x0,#32]
ldr x3,[x1,#32]
cmp x2,x3
b.gt .Lge_yes
b.lt .Lge_no
ldr x2,[x0,#40]
ldr x3,[x1,#40]
cmp x2,x3
b.gt .Lge_yes
b.lt .Lge_no
.Lge_yes:
mov w4,#1
ret
.Lge_no:
mov w4,#0
ret
