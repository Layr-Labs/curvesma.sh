.macro Be a,b
stp xzr,xzr,[x\a,#\b]
.endm
.macro Ac a,b,c
lsr x\a,x\b,#\c
.endm
.macro Xg4
G 0,0,1
G 2,2,3
G 4,4,5
G 6,6,7
G 0,0,2
G 4,4,6
.endm
.macro Xg5
H 0,1,27,0
H 2,3,27,16
H 4,5,27,32
.endm
.macro Xg6
N 19,20,16
N 21,22,32
N 23,24,48
.endm
.macro Xg7
A7 23,24,48
A7 21,22,32
A7 19,20,16
.endm
.macro gG
U5H 0
l 11,11,24
.endm
.macro Xp0
A6 19,0,2
A 20,1
A 21,2
A 12,3
.endm
.macro Ap a
BS \a,\a,21
.endm
.macro BP a,b,c,d
j \a,\a,\b
m \c
A6 \a,\a,\d
.endm
.macro BQ a,b,c
AK \a,240
I 5,\a,\b
U5C \c,_w52_u1
.endm
.macro B8 a
C 16,17,29,\a
.endm
.macro Ah a
J 10,\a,224
.endm
.macro BL a,b,c,d
t \a,\b,\c,\d,#0x7fffffffffff
.endm
.macro Bg a,b
I 16,29,\a
AG 16,16,\b,6
.endm
.macro BN a,b,c
BR 17,\a
B8 \b
BR 16,\c
.endm
.macro Am a
W \a,\a,13
.endm
.macro Ao a
W \a,\a,15
.endm
.macro gB a
l 11,11,\a
l 17,17,\a
.endm
.macro gC a
A 27,0
A 28,\a
A 29,3
.endm
.macro BO a,b,c
F \a,\b,64
F \c,\a,64
.endm
.macro Bh
Aw 12,12,8
.endm
.macro gE a,b,c
AL 22,3,\a,\b
Ai 23,4,3,\c,0,\b
.endm
.macro gF a
a 5,0
U5C \a,_w52_u1
.endm
.macro U5D a,b,c
BT
BU 19,0,\a
Ai 20,2,1,\b,0,\a
Ai 21,3,2,\c,0,46
.endm
.macro U5I a
gN 272
AF 5,160
AF \a,176
r 0,4,224
.endm
.macro I a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro AG a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro AF a,b
str x\a,[sp,#\b]
.endm
.macro AK a,b
ldr x\a,[sp,#\b]
.endm
.macro AZ a,b,c
str x\a,[x\b,#\c]
.endm
.macro u a,b,c
adcs x\a,x\b,x\c
.endm
.macro AL a,b,c,d
ubfx x\a,x\b,#\c,#\d
.endm
.macro Au a,b
ldr x\a,[x\b]
.endm
.macro Ab a,b
ld64b x\a,[x\b]
.endm
.macro Aa a,b,c
ldr x\a,[x\b,x\c]
.endm
.macro Al a
mov x\a,xzr
.endm
.macro Xb
Au 0,11
U5H 0
Au 0,17
gG
l 17,17,24
.endm
.macro Xc
Au 0,11
gG
Aw 16,16,1
n 1b
.endm
.macro gK
AG 17,22,19,6
Ab 0,17
Xg4
.endm
.macro gL
Ab 0,17
G 8,0,1
G 9,2,3
G 10,4,5
G 11,6,7
G 8,8,9
G 10,10,11
G 8,8,10
.endm
.macro BI
W48UH
W48UH
W48UH
.endm
.macro gM
Af 40,80
y
E 48,96,9
y
E 56,112,18
y
E 64,128,27
y
.endm
.macro Xh
j 19,19,20
b.mi 1f
A6 19,19,21
.endm
.macro Xk
AK 10,224
AZ 0,10,16
BX 272
.endm
.macro gO
and x11,x10,#65535
Ac 10,10,16
AG 10,14,10,3
.endm
.macro gQ
A 14,7
neg x0,x7
tst x15,#1
csel x20,x0,x7,ne
.endm
.macro gR
ldr x15,[x10],#8
staddb w13,[x15]
ho 11,11,1
.endm
.macro Xr
AZ 0,10,8
I 0,10,16
.endm
.macro gS
Xg5
.endm
.macro Xs
AZ 0,10,0
I 0,10,8
.endm
.macro gT
U5I 6
.endm
.macro Z2
A 14,5
mov w13,w6
.endm
.macro Za
l 0,26,8
l 1,26,9
.endm
.macro gU
umulh x12,x16,x12
l 26,26,12
.endm
.macro gV
AL 16,16,0,53
AG 17,17,16,7
.endm
.macro gp
H5a
C 8,9,17,64
u 19,19,8
.endm
.macro gq
l 0,0,8
l 1,1,9
l 2,2,10
.endm
.macro gr
sub x9,x9,#4
H0a 11,15
.endm
.macro A4 a
Aw \a,\a,1
.endm
.macro Ai a,b,c,d,e,f
hk \a,\b,\c,\d
BU \a,\e,\f
.endm
.macro Av a,b,c
adds \a,\a,\b
k \c
.endm
.macro S a,b
ho \a,\a,\b
.endm
.macro hO
V x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24
.endm
.macro J0
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
.endm
.macro J1
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
.endm
.arch armv8.7-a+ls64
.text
.macro H a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro W a,b,c
add x\a,x\b,x\c
.endm
.macro M a,b
mov x\a,x\b
.endm
.macro ho a,b,c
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
.macro hF
P 0,0,1
P 2,2,3
P 4,4,5
P 6,6,7
P 0,0,2
.endm
.macro hN
hF
P 4,4,6
.endm
.macro l a,c,e
add x\a,x\c,x\e
.endm
.macro A6 a,c,e
sub x\a,x\c,x\e
.endm
.macro Aw a,c,e
subs x\a,x\c,#\e
.endm
.macro j a,c,e
adds x\a,x\c,x\e
.endm
.macro P a,c,e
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
.macro J a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro r a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro BA a,c
adr x\a,\c
.endm
.macro BS a,c,e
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
.macro hK
r 19,20,16
r 21,22,32
r 23,24,48
.endm
.macro gN f
stp x29,x30,[sp,#-\f]!
hK
r 25,26,64
r 27,28,80
.endm
.macro hL
J 23,24,48
J 21,22,32
J 19,20,16
.endm
.macro BX f
J 27,28,80
J 25,26,64
hL
ldp x29,x30,[sp],#\f
.endm
.macro hB
hN
P 0,0,4
P 16,16,0
.endm
.macro MO p
ld64b x0,[x\p]
hB
.endm
.macro NO a,c,e,f
C 0,1,8,\a
C 2,3,8,\c
C 4,5,8,\e
C 6,7,8,\f
hB
.endm
.macro NZ a,c,e,f
e \a
e \c
e \e
e \f
.endm
.macro J4
staddb w10,[x3]
.endm
.macro J5
staddb w10,[x4]
.endm
.macro J6
staddb w10,[x5]
.endm
.macro J8
staddb w10,[x6]
.endm
.macro Xq6
J4
Am 3
J4
Ao 3
J4
J5
Am 4
J5
Ao 4
J5
J6
Am 5
J6
Ao 5
J6
J8
.endm
.macro Ja
staddb w10,[x0]
.endm
.macro hG
Ja
Am 0
Ja
Ao 0
Ja
.endm
.macro Jc
staddb w10,[x1]
.endm
.macro Jd
staddb w10,[x2]
.endm
.macro Xq7
add x9,x9,#64
hG
Jc
Am 1
Jc
Ao 1
Jc
Jd
Am 2
Jd
Ao 2
Jd
.endm
.macro Je
staddb w10,[x7]
.endm
.macro Xqa
Xq7
Xq6
Am 6
J8
Ao 6
J8
Je
Am 7
.endm
.macro gz
Xqa
Je
Ao 7
Je
.endm
.macro gy a,b,c
ld64b x0,[\c]
st64b x0,[\a]
stp x1,x0,[\b,#-16]!
stp x3,x2,[\b,#-16]!
stp x5,x4,[\b,#-16]!
stp x7,x6,[\b,#-16]!
add \c,\c,#64
add \a,\a,#64
.endm
.macro hA
gy x19,x20,x21
gy x22,x23,x24
.endm
.p2align 4
.globl w25_b15_snap_2par_ls64_asm
w25_b15_snap_2par_ls64_asm:
B 4,.L00
stp x19,x20,[sp,#-64]!
J0
M 19,0
AG 20,0,4,4
M 21,1
M 22,2
AG 23,2,4,4
M 24,3
M 25,4
S 25,64
c .L01
.p2align 4
.L02:
.rept 8
hA
.endr
S 25,64
h .L02
.L01:
Av x25,#64,.Li
S 25,8
c .L03
.L04:
hA
S 25,8
h .L04
.L03:
Av x25,#8,.Li
.L05:
ldr x0,[x21],#8
str x0,[x19],#8
str x0,[x20,#-8]!
ldr x1,[x24],#8
str x1,[x22],#8
str x1,[x23,#-8]!
S 25,1
n .L05
.Li:
J1
ldp x19,x20,[sp],#64
.L00:
ret
.macro Xr5 a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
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
.macro J2 a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ldr x16,[x30,#\a]
add x16,x16,x25,lsl #7
s x16,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q
.endm
.p2align 4
.macro gW a,b
add \a,\a,\b,lsl #6
ld64b x8,[\a]
W 0,26,8
W 1,26,9
W 2,26,10
W 3,26,11
W 4,26,12
W 5,26,13
W 6,26,14
.endm
.macro BR a,b
add x\a,x\a,x\b,lsl #6
ld64b x8,[x\a]
W 0,0,8
W 1,1,9
W 2,2,10
W 3,3,11
W 4,4,12
W 5,5,13
W 6,6,14
.endm
.macro v a,b
ldp x8,x9,[x30,#\b]
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.p2align 4
.globl w25_pack14_p51_priv47_u384_ls64_asm
w25_pack14_p51_priv47_u384_ls64_asm:
B 2,.L09
sub sp,sp,#112
stp x19,x20,[sp,#0]
J0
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
C 2,3,28,-32
C 4,5,28,-16
AL 26,0,0,55
BL x19,x1,x0,#55
BL x20,x2,x1,#38
BL x21,x3,x2,#21
AL 22,3,4,47
BL x23,x4,x3,#51
BL x24,x5,x4,#34
Ac 25,5,17
B8 0
gW x16,x19
BN 20,16,21
BN 22,32,23
BN 24,48,25
v 0,0
v 1,16
v 2,32
v 3,48
v 4,64
v 5,80
v 6,96
stp x0,x1,[x27],#112
H 2,3,27,-96
H 4,5,27,-80
AZ 6,27,-64
gW x17,x19
B8 64
BR 16,20
BN 21,80,22
BN 23,96,24
BR 17,25
v 0,112
v 1,128
v 2,144
v 3,160
v 4,176
v 5,192
v 6,208
H 0,1,27,-56
H 2,3,27,-40
H 4,5,27,-24
AZ 6,27,-8
S 7,1
n .Lw25p_w
J 29,30,80
J 27,28,64
J1
J 19,20,0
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
S 14,1024
c .L0a
.L0b:
.macro Qh
Ab 0,9
.endm
.rept 16
Qh
gz
.endr
S 14,1024
h .L0b
.L0a:
Av x14,#1024,.L2
S 14,64
c .L0c
.L0d:
Qh
gz
S 14,64
h .L0d
.L0c:
Av x14,#64,.L2
.L0e:
ldr x0,[x9],#8
hG
S 14,8
n .L0e
.L2:
ret
.macro gY a,b,c
Aw \a,\b,\c
.endm
.macro Az a
.p2align 4
.globl \a
\a:
.endm
.macro F a,c,e
add x\a,x\c,#\e
.endm
.macro G a,c,e
orr x\a,x\c,x\e
.endm
.macro Ak a,c,e
ldp x\a,x\c,[x8,#\e]
.endm
.macro N a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro A7 a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro hD f
stp x29,x30,[sp,#-\f]!
Xg6
N 25,26,64
N 27,28,80
.endm
.macro gw f
A7 27,28,80
A7 25,26,64
Xg7
ldp x29,x30,[sp],#\f
.endm
.macro hC
Xg4
.endm
.macro p
hC
G 16,0,4
.endm
.macro Xr4
hC
G 0,0,4
G 16,16,0
.endm
.macro i p
ld64b x0,[x\p]
Xr4
.endm
.macro SZ_MT p
st64b x20,[x\p]
.endm
.macro SZ_MA p
F \p,\p,768
.endm
.macro As q,a,c,e,f
\q \a
\q \c
\q \e
\q \f
.endm
.macro gX q
As \q,8,9,10,11
As \q,12,13,14,15
As \q,19,28,29,30
.endm
.macro Y
tst x16,#0x8080808080808080
.endm
.macro hI
Ab 0,8
p
i 9
i 10
i 11
As MO,12,13,14,15
.endm
.macro T h,y
hI
As MO,19,28,29,30
Y
b.ne \h
\y:
gX SZ_MT
gX SZ_MA
.endm
.macro X g,o
and x16,x\g,#0x8080808080808080
cbz x16,1f
2:
rbit x13,x16
clz x13,x13
W 14,8,12
F 14,14,\o
add x14,x14,x13,lsr #3
str w14,[x10,x11,lsl #2]
F 11,11,1
sub x13,x16,#1
ands x16,x16,x13
b.ne 2b
1:
.endm
.macro gn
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
.macro go a,c,e,f
Be 8,\a
Be 8,\c
Be 8,\e
Be 8,\f
.endm
.macro gZ a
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
gZ NO
Y
b.ne \h
\y:
go -512,-496,-480,-464
gZ NZ
F 8,8,1024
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
Ab 0,8
.endm
.macro Ay u
5:
\u
G 13,0,1
G 14,2,3
G 16,4,5
G 13,13,14
G 14,6,7
G 16,16,14
G 16,16,13
Y
b.eq 6f
gn
6:
F 8,8,64
gY 9,9,1
b.ne 5b
.endm
Az w27_scanzero_12x8_ls64_asm
.macro AN a
gY 17,17,\a
.endm
.macro g a
adds x17,x17,\a
.endm
B 0,.Lj
B 1,.Lj
hD 192
A6 4,3,0
N 2,4,96
str xzr,[sp,#112]
M 17,1
.irp k,20,21,22,23,24,25,26,27
mov x\k,#0
.endr
M 8,0
AN 12
c .L0h
BO 9,8,10
BO 11,10,12
BO 13,12,14
BO 15,14,19
BO 28,19,29
F 30,29,64
AN 84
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
AN 96
h .L0j
.L0i:
g #84
c .L0k
.p2align 4
.L0l:
T .L0L,.L0M
AN 12
h .L0l
.L0k:
g #12
k .L0
AN 8
c .L0m
hI
Y
n .L0N
.L0n:
As SZ_MT,8,9,10,11
As SZ_MT,12,13,14,15
F 8,8,512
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
SZ_LD8
p
Y
n .L0o
.L0p:
SZ_MT 8
F 8,8,64
AN 1
n .Ld
.L0:
AK 0,112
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
M 0,8
a 1,1
.L0f:
N 8,9,120
N 10,11,136
N 12,13,152
N 14,16,168
M 8,0
M 9,1
A7 10,12,96
AK 11,112
Ay SZ_LD8
AF 11,112
A7 14,16,168
A7 12,13,152
A7 10,11,136
A7 8,9,120
br x16
Az w27_scanzero_64l_nols64_asm
B 0,.Lk
B 1,.Lk
hD 112
A6 12,3,0
M 10,2
a 11,0
M 17,1
F 8,0,512
AN 64
c .L0q
.p2align 4
.L0r:
o .L0O,.L0P
o .L0Q,.L0R
o .L0S,.L0T
o .L0U,.L0V
AN 64
h .L0r
.L0q:
g #64
AN 16
c .L0s
.p2align 4
.L0t:
o .L0W,.L0X
AN 16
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
go 0,16,32,48
F 8,8,64
AN 1
n .L0v
.L0u:
M 0,11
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
N 8,9,96
sub x8,x8,#512
a 9,16
Ay SZ_AC8
A7 8,9,96
br x15
.L0w:
SZ_AC8
gn
b .L0x
.macro KH a
.p2align 4
.globl w30_\a
w30_\a:
.Lq\a:
.endm
.macro KC_ls64
F 9,9,64
Qh
.endm
.macro KC_nols64
F 9,9,64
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
F 8,0,\n
str x8,[\a]
.endm
.macro AM m,o,a,b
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
.macro Sa m,o,a,b,c,d
\o \a,x24,\a
KP\m \a,x13,24
\o \b,x25,\b
\o \c,x25,\c
\o \d,x25,\d
stp \b,\c,[x0]
str \d,[x0,#16]
.endm
.macro E3 o
\o x2,x25,x2
\o x3,x25,x3
\o x4,x25,x4
\o x5,x25,x5
.endm
.macro Bm o,b
E3 \o
stp x2,x3,[\b]
stp x4,x5,[\b,#16]
.endm
.macro Dy o,b
Bm \o,\b
\o x6,x25,x6
\o x7,x25,x7
stp x6,x7,[\b,#32]
.endm
.macro gP m,o
\o x1,x24,x1
KP\m x1,x19,32
Bm \o,x0
.endm
.macro Xpa m,o
\o x1,x24,x1
KP\m x1,x26,40
Bm \o,x0
\o x6,x25,x6
AZ 6,0,32
.endm
.macro Xq0 m,o
\o x1,x24,x1
KP\m x1,x27,48
Dy \o,x0
.endm
.macro KHL o,n
\o x1,x24,x1
a 0,\n
ldadd x0,x8,[x1]
Dy \o,x8
.endm
.macro KHV o,n
\o x1,x24,x1
Au 8,1
F 0,8,\n
str x0,[x1]
Dy \o,x8
.endm
.macro Xq5 o
\o x1,x25,x1
E3 \o
\o x6,x25,x6
\o x7,x25,x7
H 1,2,8,48
H 3,4,8,64
H 5,6,8,80
AZ 7,8,96
.endm
.macro Xq4 o,a
KC_\a
\o x0,x25,x0
\o x1,x25,x1
E3 \o
\o x6,x25,x6
\o x7,x25,x7
H 0,1,8,48
H 2,3,8,64
H 4,5,8,80
H 6,7,8,96
.endm
.macro KY_ls64
KC_ls64
A 8,1
br x8
.endm
.macro KY_nols64
F 1,9,64
br x2
.endm
.macro KY_m80
KY_nols64
.endm
.macro BW m,s,o,t,i
KH \s\()_c6\t
Xq0 \m,\o
KT\t
KH \s\()_c5\t
Xpa \m,\o
KT\t
KH \s\()_c41\t
gP \m,\o
AM \m,\o,x6,x7
KT\t
KH \s\()_c4\t
gP \m,\o
KT\t
KH \s\()_c32\t
Sa \m,\o,x1,x2,x3,x4
d \m,\o,x5,x6,x7
KT\t
KH \s\()_c31\t
Sa \m,\o,x1,x2,x3,x4
AM \m,\o,x5,x6
KT\t
KH \s\()_c3\t
Sa \m,\o,x1,x2,x3,x4
KT\t
KH \s\()_c22\t
d \m,\o,x1,x2,x3
d \m,\o,x4,x5,x6
KT\t
KH \s\()_c211\t
d \m,\o,x1,x2,x3
AM \m,\o,x4,x5
AM \m,\o,x6,x7
KT\t
KH \s\()_c21\t
d \m,\o,x1,x2,x3
AM \m,\o,x4,x5
KT\t
KH \s\()_c2\t
d \m,\o,x1,x2,x3
KT\t
KH \s\()_c13\t
AM \m,\o,x1,x2
AM \m,\o,x3,x4
AM \m,\o,x5,x6
KT\t
KH \s\()_c12\t
AM \m,\o,x1,x2
AM \m,\o,x3,x4
KT\t
KH \s\()_c11\t
AM \m,\o,x1,x2
KT\t
KH \s\()_h13\t
KH\m \o,104
KT\t
KH \s\()_k7\t
Xq5 \o
KT\t
KH \s\()_h14c8\t
KH\m \o,112
Xq4 \o,\i
KT\t
KH \s\()_c1hyb\t
KY_\i
.endm
.macro X0 m,t,i
BW \m,p,add,d\t,\i
BW \m,p,add,e\t,\i
BW \m,n,sub,d\t,\i
BW \m,n,sub,e\t,\i
.endm
X0 L,_ls64,ls64
X0 L,_nols64,nols64
X0 V,_v80,m80
AY w30_polx_7d_get_stub_ptr
cmp x0,#215
b.hi .Lqb
BA 2,.Lqj
ldrsw x3,[x2,x0,lsl #2]
l 0,2,3
ret
.Lqb:
a 0,0
ret
.macro D a
.long .Lq\a-.Lqj
.endm
.macro BV s,t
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
.macro E2 t
BV p,d\t
BV p,e\t
BV n,d\t
BV n,e\t
.endm
.p2align 2
.Lqj:
E2 _ls64
E2 _nols64
E2 _v80
.macro hH
hF
P 4,4,6
P 16,16,0
P 16,16,4
BP 19,20,1f,21
.endm
.macro BY
add x17,x22,x19,lsl #6
ld64b x0,[x17]
hH
1:
.endm
.macro hq
and x8,x0,#0xffff
Ac 9,0,16
BS 9,14,9
.endm
.macro hJ
ldr x10,[x9],#8
staddb w13,[x10]
Aw 8,8,1
.endm
.macro BC
add x17,x22,x24,lsl #6
a 15,8
2:
ldr x0,[x17],#8
B 0,3f
hq
4:
hJ
n 4b
3:
Aw 15,15,1
n 2b
.endm
AY w32_b15_unfold_full8_ls64_asm
B 3,.Ly8
stp x29,x30,[sp,#-64]!
hK
.macro hM
Xp0
.endm
hM
AG 22,4,2,6
Z2
Bh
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
Bh
h .Ly6
.Lyb:
Av x12,#8,.Ly5
A 24,19
.Lyc:
BC
BP 24,20,5f,21
5:
A4 12
n .Lyc
A 19,24
b .Ly5
.Ly9:
a 23,8
.Lya:
BC
BP 24,20,6f,21
6:
A4 23
n .Lya
b .Ly7
.Ly5:
l 0,19,21
hL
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
hH
1:
.endm
.macro U a
L 0,\a,17
B 0,2f
hq
3:
hJ
n 3b
2:
.endm
.macro gx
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
B 3,.Lyg
gN 96
hM
Z2
C 22,23,4,0
C 24,25,4,16
C 26,27,4,32
C 28,15,4,48
Ap 22
Ap 23
Ap 24
Ap 25
Ap 26
Ap 27
Ap 28
Ap 15
Bh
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
Bh
h .Lye
.Lyj:
Av x12,#8,.Lyd
A 17,19
.Lyk:
gx
BP 17,20,4f,21
4:
A4 12
n .Lyk
A 19,17
b .Lyd
.Lyh:
a 11,8
.Lyi:
gx
BP 17,20,5f,21
5:
A4 11
n .Lyi
b .Lyf
.Lyd:
l 0,19,21
BX 96
.Lyg:
ret
.macro J3
umulh x12,x14,x15
l 26,26,12
umulh x12,x17,x16
l 26,26,12
ubfx x15,x14,#0,#52
.endm
.macro BJ
add x16,x16,x15,lsl #7
.endm
.macro Xs7 a,b,c,d,e,f,g,h,i,j,k,m,n,p
ldp x14,x17,[x28],#112
C 15,16,29,0
J3
Ac 25,14,52
I 16,30,0
BJ
Xr5 x16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
.endm
.macro BK a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r,s,t
ldp x14,x17,[x28,#\a]
ldp x15,x16,[x29,#\b]
J3
lsr x14,x14,#52
orr x25,x25,x14,lsl #\d
ldr x16,[x30,#\c]
BJ
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro Xr7 a,b,c,e,f,g,h,i,j,k,m,n,p,q,r,s,t
C 14,17,28,\a
C 15,16,29,\b
J3
Ac 25,14,52
I 16,30,\c
BJ
s x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro f a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r
ubfx x15,x17,#0,#52
lsr x14,x17,#52
orr x25,x25,x14,lsl #\b
ldr x16,[x30,#\a]
BJ
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro Xr6 a,c,d,e,f,g,h,i,j,k,m,n,p,q,r
AL 15,17,0,52
Ac 25,17,52
I 16,30,\a
BJ
s x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro V a,b,c,d,e,f,g,h,i,j,k,m,n,p
mov x26,#32
Xs7 \a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 8,6,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BK -96,16,16,13,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 24,20,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BK -80,32,32,27,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
J2 112,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xr6 40,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BK -64,48,48,7,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 56,15,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BK -48,64,64,23,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 72,31,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
J2 120,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Xr7 -32,80,80,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 88,8,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
BK -16,96,96,16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
f 104,24,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
J2 128,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
lsr x26,x26,#56
F 16,29,128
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
F 16,16,64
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
sub sp,sp,#128
N 19,20,0
J0
N 27,28,64
N 29,30,80
AF 1,96
gC 2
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
hO
V x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5
V x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22
V x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3
V x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20
V x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1
V x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7
z
sub x16,x16,#7
AF 16,96
cmp x16,#7
h .Lw32c14_w
.Lw32c14_t1:
z
B 16,.Ly1
.Ly0:
hO
A 0,6
A 1,7
A 2,19
A 3,20
A 4,21
A 5,22
A 6,23
A 7,24
z
S 16,1
AF 16,96
n .Ly0
.Ly1:
gS
H 6,7,27,48
A7 29,30,80
A7 27,28,64
J1
A7 19,20,0
add sp,sp,#128
.Ly4:
ret
.macro W48UH
gK
G 0,0,4
G 16,16,0
Xh
1:
.endm
.p2align 4
.globl w48_b15_unfold_hi_ls64_asm
w48_b15_unfold_hi_ls64_asm:
B 3,.L9
stp x29,x30,[sp,#-64]!
Xg6
Xp0
AG 22,4,2,6
Z2
S 12,16
c .L6
.p2align 4
.L8:
A 24,19
gK
G 16,0,4
Xh
1:
BI
BI
BI
BI
BI
K 16,.L3
.L7:
S 12,16
h .L8
.L6:
Av x12,#16,.L4
.Lh:
AG 17,22,19,6
gL
B 8,.Ll
a 9,0
.Ln:
ldr x10,[x17,x9,lsl #3]
B 10,.Lf
gO
.Lg:
gR
n .Lg
.Lf:
F 9,9,1
cmp x9,#8
b.lt .Ln
.Ll:
Xh
1:
S 12,1
n .Lh
.L4:
l 0,19,21
Xg7
ldp x29,x30,[sp],#64
.L9:
ret
.L3:
a 23,16
.Lm:
AG 17,22,24,6
gL
B 8,.Lb
a 9,0
.Le:
ldr x10,[x17,x9,lsl #3]
B 10,.L5
gO
.La:
gR
n .La
.L5:
F 9,9,1
cmp x9,#8
b.lt .Le
.Lb:
j 24,24,20
b.mi 1f
A6 24,24,21
1:
S 23,1
n .Lm
b .L7
.macro Z a,b
C 8,9,30,\b
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.macro H0b
sub sp,sp,#96
N 19,20,0
N 21,22,16
N 23,24,32
N 25,26,48
N 27,28,64
N 29,30,80
.endm
.macro H0c
J 29,30,80
J 27,28,64
J 25,26,48
J 23,24,32
J 21,22,16
J 19,20,0
add sp,sp,#96
.endm
.macro H5a
Ab 8,17
j 0,0,8
u 1,1,9
u 2,2,10
u 3,3,11
u 4,4,12
u 5,5,13
u 6,6,14
u 7,7,15
.endm
.macro y
gp
adc x20,x20,x9
.endm
.macro Q
gp
u 20,20,9
C 8,9,17,80
u 21,21,8
adc x22,x22,x9
.endm
.macro O
H5a
F 17,17,64
Ab 8,17
u 19,19,8
u 20,20,9
u 21,21,10
u 22,22,11
u 23,23,12
adc x24,x24,x13
.endm
.macro La
Ab 8,17
A 0,8
A 1,9
A 2,10
A 3,11
A 4,12
A 5,13
A 6,14
A 7,15
C 19,20,17,64
.endm
.macro Lb
La
ldp x21,x22,[x17,#80]
.endm
.macro Lc
Lb
ldp x23,x24,[x17,#96]
.endm
.macro X1
Xg5
H 6,7,27,48
H 19,20,27,64
.endm
.macro X9
X1
stp x21,x22,[x27,#80]
.endm
.macro hr
X9
H 23,24,27,96
.endm
.macro Af o,m
I 16,28,\o
C 17,12,29,\m
gU
AL 25,16,53,9
gV
.endm
.macro E o,m,s
I 16,28,\o
C 17,12,29,\m
gU
AL 12,16,53,9
orr x25,x25,x12,lsl #\s
gV
.endm
.macro AU m
I 17,29,\m
AG 17,17,25,7
.endm
.macro B5 m
lsr x26,x26,#59
I 17,29,\m
AG 17,17,26,7
.endm
.macro Xch g
.p2align 4
.globl w32_crt\g\()_p612_priv53_ls64_asm
w32_crt\g\()_p612_priv53_ls64_asm:
cbz x1,.Lc\g\()r
H0b
A 30,1
gC 2
.p2align 4
.Lc\g\()l:
a 26,64
.endm
.macro Xct g,a,b
F 27,27,\a
F 28,28,\b
S 30,1
b.ne .Lc\g\()l
H0c
.Lc\g\()r:
ret
.endm
.macro Xg4b t,x
add \t,\t,\x,lsl #6
ld64b x8,[\t]
Za
l 2,26,10
l 3,26,11
l 4,26,12
l 5,26,13
l 6,26,14
.endm
.macro Aq t,x
add \t,\t,\x,lsl #6
ld64b x8,[\t]
gq
l 3,3,11
l 4,4,12
l 5,5,13
l 6,6,14
.endm
.macro BH
Z 0,0
Z 1,16
Z 2,32
Z 3,48
Z 4,64
Z 5,80
Z 6,96
.endm
.macro Bd
gS
AZ 6,27,48
.endm
.macro Xph g,w
.p2align 4
.globl w32_pack_g\g\()_bw\w\()_p612_priv49_ls64_asm
w32_pack_g\g\()_bw\w\()_p612_priv49_ls64_asm:
cbz x2,.Lp\g\()_\w\()r
H0b
A 7,2
gC 1
A 30,4
.p2align 4
.Lp\g\()_\w\()l:
.endm
.macro Xpt g,w,b
F 27,27,\b
S 7,1
b.ne .Lp\g\()_\w\()l
H0c
.Lp\g\()_\w\()r:
ret
.endm
.macro KP4 o,x
I 16,29,\o
add x16,x16,\x,lsl #6
Ab 8,16
Za
l 2,26,10
.endm
.macro BE o,x
I 16,29,\o
add x16,x16,\x,lsl #6
Ab 8,16
gq
.endm
.macro U5M o,x
KP4 \o,\x
l 3,26,11
.endm
.macro BF o,x
BE \o,\x
l 3,3,11
.endm
.macro U5O o,x
U5M \o,\x
l 4,26,12
.endm
.macro B6 o,x
BF \o,\x
l 4,4,12
.endm
.macro U5P o,x
U5O \o,\x
l 5,26,13
.endm
.macro Ar o,x
B6 \o,\x
l 5,5,13
.endm
.macro B7 o,x
Ar \o,\x
l 6,6,14
.endm
.macro gA
B8 0
Xg4b x16,x19
Aq x17,x20
B8 16
Aq x16,x21
Aq x17,x22
.endm
.macro H5b
gA
I 16,29,32
Aq x16,x23
BH
Bd
.endm
.macro gu
gA
B8 32
Aq x16,x23
Aq x17,x24
.endm
.macro H5c
gu
BH
I 16,29,48
Aq x16,x25
BH
Bd
.endm
.macro U5Q
Z 0,112
Z 1,128
Z 2,144
.endm
.macro gH
U5Q
Z 3,160
.endm
.macro gI
gH
Z 4,176
.endm
.macro Xa
gI
Z 5,192
.endm
.macro gJ
Xa
Z 6,208
.endm
.macro ha m
Af 0,0
La
E 8,16,9
y
E 16,32,18
y
E 24,48,27
y
E 32,64,36
y
AU \m
y
.endm
.macro hd m
Af 0,0
Lb
E 8,16,9
Q
E 16,32,18
Q
E 24,48,27
Q
E 32,64,36
Q
AU \m
Q
.endm
.macro he m
Af 0,0
Lc
E 8,16,9
O
E 16,32,18
O
E 24,48,27
O
E 32,64,36
O
AU \m
O
.endm
.macro hg m
Af 40,80
Q
E 48,96,9
Q
E 56,112,18
Q
E 64,128,27
Q
E 72,144,36
Q
AU \m
Q
.endm
.macro hj m
Af 40,80
O
E 48,96,9
O
E 56,112,18
O
E 64,128,27
O
E 72,144,36
O
AU \m
O
.endm
.macro hn
Af 80,160
O
E 88,176,9
O
E 96,192,18
O
.endm
.macro B1 a,b
add x\a,x\a,#\b
.endm
.macro BT
ubfx x26,x0,#0,#60
extr x19,x1,x0,#60
.endm
.macro BU a,b,c
ubfx x\a,x\a,#\b,#\c
.endm
.macro hk a,b,c,d
extr x\a,x\b,x\c,#\d
.endm
.macro Ax
ldp x0,x1,[x28,#0]
ldp x2,x3,[x28,#16]
.endm
.macro Sb
BU 19,0,49
Ai 20,2,1,45,0,49
Ai 21,3,2,30,0,49
AL 22,3,15,49
.endm
.macro Sc
ldp x8,x9,[x16]
add x0,x0,x8
add x1,x1,x9
.endm
.macro hl
U5D 46,42,24
.endm
.macro Ba
H 0,1,27,56
H 2,3,27,72
.endm
Xch 9
ha 144
gM
AU 152
y
B5 160
y
X1
Xct 9,80,72
Xch 10
ha 160
gM
E 72,144,36
y
AU 168
y
B5 176
y
X1
Xct 10,80,80
Xch 11
hd 176
hg 184
Af 80,160
Q
AU 192
Q
B5 200
Q
X9
Xct 11,96,88
Xch 12
hd 192
hg 200
Af 80,160
Q
E 88,176,9
Q
AU 208
Q
B5 216
Q
X9
Xct 12,96,96
Xch 13
he 208
hj 216
hn
AU 224
O
B5 232
O
hr
Xct 13,112,104
Xch 14
he 224
hj 232
hn
E 104,208,27
O
AU 240
O
B5 248
O
hr
Xct 14,112,112
Xph 9,256
Ax
B1 28,32
BT
Sb
gA
BH
Bd
Bg 32,19
ldp x8,x9,[x16]
Za
Bg 40,20
Sc
Bg 48,21
Sc
Bg 56,22
Sc
Z 0,112
Z 1,128
H 0,1,27,56
Xpt 9,256,72
Xph 10,288
Ax
ldr w4,[x28,#32]
B1 28,36
hl
gE 6,45,51
H5b
KP4 40,x19
BE 48,x20
BE 56,x21
BE 64,x22
BE 72,x23
U5Q
H 0,1,27,56
AZ 2,27,72
Xpt 10,288,80
Xph 11,304
Ax
ldr w4,[x28,#32]
ldrh w16,[x28,#36]
orr x4,x4,x16,lsl #32
B1 28,38
BT
Sb
AL 23,4,0,48
H5b
U5M 40,x19
BF 48,x20
BF 56,x21
BF 64,x22
BF 72,x23
gH
Ba
Xpt 11,304,88
Xph 12,336
Ax
I 4,28,32
ldrh w5,[x28,#40]
B1 28,42
hl
gE 6,46,52
Ai 24,5,4,34,0,46
gu
BH
Bd
U5O 48,x19
B6 56,x20
B6 64,x21
B6 72,x22
B6 80,x23
B6 88,x24
gI
Ba
AZ 4,27,88
Xpt 12,336,96
Xph 13,384
Ax
C 4,5,28,32
B1 28,48
U5D 47,43,26
gE 8,46,54
Ai 24,5,4,36,0,46
AL 25,5,18,46
H5c
U5P 56,x19
Ar 64,x20
Ar 72,x21
Ar 80,x22
Ar 88,x23
Ar 96,x24
Xa
Ar 104,x25
Xa
Ba
H 4,5,27,88
Xpt 13,384,104
Xph 14,400
Ax
C 4,5,28,32
ldrh w6,[x28,#48]
B1 28,50
BT
Sb
AL 23,4,0,48
hk 24,5,4,48
BU 24,0,48
Ai 25,6,5,32,0,48
H5c
U5P 56,x19
l 6,26,14
B7 64,x20
B7 72,x21
B7 80,x22
B7 88,x23
B7 96,x24
gJ
B7 104,x25
gJ
Ba
H 4,5,27,88
AZ 6,27,104
Xpt 14,400,112
.macro BB b,d
Au 0,\b
Aa 1,\b,24
Aa 2,\b,25
Aa 3,\b,26
Aa 4,\b,27
Aa 5,\b,28
Aa 6,\b,29
Aa 7,\b,30
hN
P \d,0,4
.endm
.macro H0a b,d
Au 0,\b
Aa 1,\b,24
Aa 2,\b,25
Aa 3,\b,26
P 0,0,1
P 2,2,3
P \d,0,2
.endm
.macro U5H g
B \g,9f
and x1,x\g,#65535
Ac 2,\g,16
J 3,4,160
ldr w5,[sp,#176]
BS 2,3,2
8:
ldr x6,[x2],#8
l 6,6,4
ldrb w7,[x6]
add w7,w7,w5
strb w7,[x6]
A4 1
n 8b
9:
.endm
.macro Xz5
A 24,20
l 25,24,20
l 26,25,20
l 27,26,20
l 28,27,20
l 29,28,20
l 30,29,20
l 14,30,20
.endm
.macro hy z
AK 22,152
B 22,\z
J 1,2,136
madd x6,x22,x1,x0
udiv x7,x6,x2
msub x6,x7,x2,x6
AF 6,248
J 19,20,96
J 21,13,112
AK 12,128
Xz5
udiv x15,x22,x19
msub x16,x15,x19,x22
A 17,0
A 22,4
l 23,22,21
sub x23,x23,#8
.endm
.macro hu
BS 11,22,17
cmp x16,#0
cset x0,ne
l 8,15,0
A6 16,16,0
r 15,16,184
r 17,19,200
A 19,8
.endm
.macro hz
tst x20,x20
A6 9,23,11
A6 10,11,22
csel x9,x9,x10,pl
udiv x9,x9,x13
F 9,9,1
cmp x9,x19
csel x9,x19,x9,hi
A6 19,19,9
.endm
.macro U5N d
J 15,16,184
J 17,19,200
J 1,2,136
l 17,17,1
cmp x17,x2
c 1f
A6 17,17,2
1:
A4 19
n \d
AK 0,248
.endm
.macro U5C lb,tg
BA 16,\lb
AF 16,216
b \tg
\lb:
.endm
.macro U5Z r0,c0
B 3,\r0
U5I 7
AF 6,240
BA 16,\c0
b _w52_cf
\c0:
.endm
.p2align 4
_w52_cf:
r 1,2,136
AF 3,152
Ac 9,3,5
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
A6 6,2,1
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
gQ
.LX:
A 10,11
A 11,7
A 12,13
A 13,8
eor x15,x15,#1
b .LW
.LY:
A6 6,9,12
udiv x6,x6,x13
B 6,.L1
msub x7,x6,x11,x10
B 7,.L1
cmp x7,x14
h .L1
madd x19,x6,x13,x12
gQ
.L1:
lsl x20,x20,#3
lsl x21,x2,#3
lsl x14,x14,#3
neg x15,x21
tst x20,x20
csel x15,x15,x21,pl
r 19,20,96
r 21,14,112
AF 15,128
br x16
.p2align 4
_w52_u1:
AF 5,168
hy .LO
.LJ:
hu
.LL:
hz
Ac 8,9,4
B 8,.Ls
sub x9,x9,x8,lsl #4
.p2align 4
.Lt:
BB 11,15
l 10,11,14
BB 10,0
P 15,15,0
K 15,.Ly
l 11,10,14
A4 8
n .Lt
.Ls:
tbz x9,#3,.Lr
sub x9,x9,#8
BB 11,15
K 15,.Lz
l 11,11,14
.Lr:
tbz x9,#2,.Lo
gr
K 15,.Lx
l 11,11,27
.Lo:
B 9,.LN
.LM:
Au 0,11
gG
A4 9
n .LM
.LN:
B 19,.LK
l 11,11,12
b .LL
.Ly:
a 16,16
1:
Xc
A4 8
n .Lt
b .Ls
.Lz:
a 16,8
1:
Xc
b .Lr
.Lx:
a 16,4
1:
Xc
b .Lo
.LK:
U5N .LJ
.LO:
AK 16,216
br x16
.p2align 4
_w52_u2:
AF 6,168
hy .LU
A6 5,5,4
AF 5,256
.LP:
hu
AK 5,256
l 17,11,5
.LR:
hz
Ac 8,9,3
B 8,.Lv
sub x9,x9,x8,lsl #3
.p2align 4
.Lw:
BB 11,15
BB 17,0
P 15,15,0
K 15,.LB
gB 14
A4 8
n .Lw
.Lv:
tbz x9,#2,.Lu
gr
H0a 17,0
P 15,15,0
K 15,.LA
gB 27
.Lu:
B 9,.LT
.LS:
Xb
A4 9
n .LS
.LT:
B 19,.LQ
gB 12
b .LR
.LB:
a 16,8
1:
Xb
A4 16
n 1b
A4 8
n .Lw
b .Lv
.LA:
a 16,4
1:
Xb
A4 16
n 1b
b .Lu
.LQ:
U5N .LP
.LU:
AK 16,216
br x16
AY w52_b15_unfold_z12_1span_dir_asm
B 3,.LH
gT
BA 16,.LD
b _w52_cf
.LD:
J 0,4,224
gF .L5z1b
BX 272
.LH:
ret
AY w52_b15_unfold_z12_2span_dir_asm
B 3,.LI
gT
BA 16,.LE
b _w52_cf
.LE:
J 0,10,224
C 4,5,10,0
a 6,0
U5C .L5z2b,_w52_u2
BX 272
.LI:
ret
AY w52_b15_unfold_z3_all1_dir_asm
U5Z .LG,.L5za0
Ah 4
I 0,10,0
gF .L5za1
Ah 4
Xs
BQ 11,0,.L5za2
Ah 4
Xr
BQ 11,8,.L5za3
Xk
.LG:
ret
AY w52_b15_unfold_z3_r0_2s_dir_asm
U5Z .LC,.L5z00
Ah 11
I 0,10,0
C 4,5,11,0
a 6,0
U5C .L5z01,_w52_u2
Ah 11
Xs
I 4,11,16
BQ 12,0,.L5z02
Ah 11
Xr
I 4,11,24
BQ 12,8,.L5z03
Xk
.LC:
ret
AY w52_b15_unfold_z3_r2_2s_dir_asm
U5Z .LF,.L5z30
Ah 11
I 0,10,0
I 4,11,0
gF .L5z31
Ah 11
Xs
I 4,11,8
BQ 12,0,.L5z32
Ah 11
Xr
C 4,5,11,16
AK 12,240
I 6,12,8
U5C .L5z33,_w52_u2
Xk
.LF:
ret
