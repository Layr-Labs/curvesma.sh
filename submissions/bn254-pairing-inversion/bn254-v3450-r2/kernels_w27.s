.macro ZW270
mov x0,x26
mov x1,x26
mov x2,x26
mov x3,x26
mov x4,x26
mov x5,x26
mov x6,x26
.endm
.macro ZW271
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
AJ
ldp x19,x20,[sp,#0]
.endm
.macro ZW272
stp x0,x1,[x27,#0]
stp x2,x3,[x27,#16]
stp x4,x5,[x27,#32]
.endm
.macro ZW273
add x16,x16,x25,lsl #7
A7 x16
.endm
.macro ZW274
ldr x16,[sp,#96]
subs x16,x16,#1
str x16,[sp,#96]
.endm
.text
.macro SYM_DECL n
.p2align 4
.globl \n
\n:
.endm
.macro SYM_END n
.endm
.macro At
OI
tst x16,#0x8080808080808080
.endm
.macro Ar
F 19,19,29
F 20,20,29
F 21,21,29
.endm
.macro An
M 23,5
mov w25,w6
R 1,96
R 0,144
N 14,8
.endm
.macro Am
and x14,x0,#0xffff
lsr x15,x0,#16
E 15,23,15
.endm
.macro Ak
O 0,0,1
O 2,2,3
O 4,4,5
O 6,6,7
O 0,0,2
O 4,4,6
.endm
.macro Ah
L 0,22,19
C1
W 19,19,20
m 2f
F 19,19,21
2:
G 24,24,1
.endm
.macro Ag
sub x26,x19,x20,lsl #3
W 27,26,21
csel x26,x27,x26,mi
N 27,8
.endm
.macro Af
L 0,22,19
C1
L 0,28,19
C2
W 19,19,20
m 3f
F 19,19,21
3:
G 24,24,1
.endm
.macro Ae
staddb w25,[x0]
G 14,14,1
.endm
.macro Ac
J 0,1,8,0
J 2,3,8,16
J 4,5,8,32
J 6,7,8,48
.endm
.macro Aa
O 13,0,1
O 14,2,3
O 16,4,5
O 13,13,14
O 14,6,7
O 16,16,14
O 16,16,13
tst x16,#0x8080808080808080
.endm
.macro A a,c,e
add x\a,x\c,x\e
.endm
.macro a a,c,e
add x\a,x\c,#\e
.endm
.macro F a,c,e
sub x\a,x\c,x\e
.endm
.macro G a,c,e
subs x\a,x\c,#\e
.endm
.macro W a,c,e
adds x\a,x\c,x\e
.endm
.macro O a,c,e
orr x\a,x\c,x\e
.endm
.macro M a,c
mov x\a,x\c
.endm
.macro N a,c
mov x\a,#\c
.endm
.macro H a,c
cbz x\a,\c
.endm
.macro K a,c
cbnz x\a,\c
.endm
.macro L a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro J a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro Y a,c
ldr x\a,[sp,#\c]
.endm
.macro R a,c
str x\a,[sp,#\c]
.endm
.macro y a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro r a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro T a,c
adr x\a,\c
.endm
.macro C a,c
cmp x\a,x\c
.endm
.macro U a,c
tbnz x\a,#63,\c
.endm
.macro E a,c,e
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
.macro w a
b.pl \a
.endm
.macro MC f
stp x29,x30,[sp,#-\f]!
r 19,20,16
r 21,22,32
r 23,24,48
r 25,26,64
r 27,28,80
.endm
.macro MR f
y 27,28,80
y 25,26,64
y 23,24,48
y 21,22,32
y 19,20,16
ldp x29,x30,[sp],#\f
.endm
.macro OI
Ak
O 16,0,4
.endm
.macro OA
Ak
O 0,0,4
O 16,16,0
.endm
.macro MO p
ld64b x0,[x\p]
OA
.endm
.macro M4 a,c,e,f
MO \a
MO \c
MO \e
MO \f
.endm
.macro T4 a,c,e,f
st64b x20,[x\a]
st64b x20,[x\c]
st64b x20,[x\e]
st64b x20,[x\f]
.endm
.macro A4 a,c,e,f
a \a,\a,768
a \c,\c,768
a \e,\e,768
a \f,\f,768
.endm
.macro MP h,y
ld64b x0,[x8]
OI
MO 9
MO 10
MO 11
M4 12,13,14,15
M4 19,28,29,30
tst x16,#0x8080808080808080
n \h
\y:
T4 8,9,10,11
T4 12,13,14,15
T4 19,28,29,30
A4 8,9,10,11
A4 12,13,14,15
A4 19,28,29,30
.endm
.macro ME g,o
and x16,x\g,#0x8080808080808080
H 16,1f
2:
rbit x13,x16
clz x13,x13
A 14,8,12
a 14,14,\o
add x14,x14,x13,lsr #3
str w14,[x10,x11,lsl #2]
a 11,11,1
sub x13,x16,#1
ands x16,x16,x13
n 2b
1:
.endm
.macro EQ
ME 0,0
ME 1,8
ME 2,16
ME 3,24
ME 4,32
ME 5,40
ME 6,48
ME 7,56
.endm
.macro NO a,c,e,f
J 0,1,8,\a
J 2,3,8,\c
J 4,5,8,\e
J 6,7,8,\f
OA
.endm
.macro NZ a,c,e,f
e \a
e \c
e \e
e \f
.endm
.macro BF a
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
.macro MW r,p,y
F \r,\r,\p
U 11,1f
F 14,14,\p
F 13,13,\p
F 12,12,\p
F 11,11,\p
U 10,\y
F 10,10,\p
U 9,\y
F 9,9,\p
U 8,\y
F 8,8,\p
b \y
1:
U 14,\y
F 14,14,\p
U 13,\y
F 13,13,\p
U 12,\y
F 12,12,\p
b \y
.endm
.macro MV t,r,l,d,p
sub x15,x\l,#1
mul x15,x15,x\d
udiv x16,x15,x\p
msub x15,x16,x\p,x15
subs x\t,x\r,x15
h 9f
A \t,\t,\p
9:
.endm
.macro GP e
H 3,\e
H 2,\e
tbz x2,#0,\e
C 1,2
h \e
J 9,11,0,0
ldr x14,[x0,#16]
C 9,2
ccmp x11,x2,#0,lo
ccmp x14,x2,#0,lo
h \e
MC 224
r 0,1,96
r 9,11,152
R 14,168
M 29,2
M 23,5
J 26,27,6,0
mov w25,w7
.endm
.macro E8 r,d
A 8,\r,\d
A 9,8,\d
A 10,9,\d
A 11,10,\d
A 12,11,\d
A 13,12,\d
A 14,13,\d
W \r,14,\d
.endm
.macro G0 r,t,w,y
L 0,\t,\r
E8 \r,22
w \w
\y:
L 1,\t,8
L 2,\t,9
L 3,\t,10
L 4,\t,11
L 5,\t,12
L 6,\t,13
L 7,\t,14
.endm
.macro G1 r,t,w,y
G0 \r,\t,\w,\y
OI
.endm
.macro G2 r,t,w,y
G0 \r,\t,\w,\y
OA
.endm
.macro LF a,c
L 2,\a,8
L 3,\c,8
L 4,\a,9
L 5,\c,9
L 6,\a,10
L 7,\c,10
O 2,2,3
O 4,4,5
O 6,6,7
O 16,16,2
O 4,4,6
O 16,16,4
L 0,\a,11
L 1,\c,11
L 2,\a,12
L 3,\c,12
L 4,\a,13
L 5,\c,13
L 6,\a,14
L 7,\c,14
OA
.endm
.macro G3 r,a,c,w,y
L 0,\a,\r
L 1,\c,\r
E8 \r,22
w \w
\y:
O 16,0,1
LF \a,\c
.endm
.macro G4 r,a,c,w,y
L 0,\a,\r
L 1,\c,\r
E8 \r,22
w \w
\y:
O 0,0,1
O 16,16,0
LF \a,\c
.endm
.macro AV o
Y 14,\o
A 14,14,15
C 14,29
c 1f
F 14,14,29
1:
R 14,\o
.endm
.macro GA l
Y 13,144
a 13,13,1
R 13,144
Y 15,104
AV 152
AV 160
AV 168
b \l
.endm
.macro RS t,o
Y 9,\o
MV \t,9,28,22,29
.endm
.macro RF t,o
subs x15,x\t,x22
h 4f
A 15,15,29
4:
R 15,\o
.endm
.macro GS u
Y 13,144
Y 8,112
C 13,8
h \u
y 11,12,128
C 13,12
cinc x28,x11,lo
Y 10,120
H 10,1f
RS 19,152
RS 20,160
RS 21,168
C 13,12
n 3f
RF 19,176
RF 20,184
RF 21,192
b 3f
1:
y 19,20,152
Y 21,168
3:
Ar
.endm
.macro GE
Y 10,120
K 10,1f
y 12,13,136
C 13,12
n 1f
A 14,19,29
A 15,20,29
r 14,15,176
A 14,21,29
R 14,192
1:
.endm
.macro GF u,e
\u:
Y 0,96
y 14,15,176
stp x14,x15,[x0,#0]
Y 14,192
str x14,[x0,#16]
MR 224
\e:
ret
.endm
.macro RR t
sub x\t,x\t,x22,lsl #3
W 0,\t,29
csel x\t,x0,x\t,mi
.endm
.macro GH
RR 19
RR 20
RR 21
.endm
.macro GT
W 19,19,22
m 4f
F 19,19,29
4:
W 20,20,22
m 5f
F 20,20,29
5:
W 21,21,22
m 6f
F 21,21,29
6:
.endm
.macro GI
y 19,20,152
Y 21,168
Ar
M 22,1
M 28,3
.endm
.macro GX
Y 0,96
A 19,19,29
A 20,20,29
A 21,21,29
stp x19,x20,[x0,#0]
str x21,[x0,#16]
MR 224
ret
.endm
.macro GB a,c,e,f
L 0,22,19
E8 19,20
w \a
\c:
L 1,22,8
L 2,22,9
L 3,22,10
L 4,22,11
L 5,22,12
L 6,22,13
L 7,22,14
OI
K 16,\e
\f:
.endm
.macro CI a,c,e,f,h,y
cmp x\a,x9,lsl #3
b.ls \c
M \e,9
r 8,10,\f
udiv x11,x3,x8
msub x12,x11,x8,x3
r 11,12,\h
str xzr,[sp,#\y]
.endm
.macro CP a
H 3,\a
H 2,\a
tbz x2,#0,\a
C 0,2
h \a
C 1,2
h \a
MC 176
M 21,2
.endm
.macro CS a,c,e
Y 13,136
Y 8,104
C 13,8
h \a
y 11,12,120
C 13,12
cinc x24,x11,lo
Y 14,144
Y 10,112
H 10,\c
MV 19,14,24,20,21
C 13,12
n \e
subs x15,x19,x20
h 1f
A 15,15,21
1:
R 15,152
b \e
\c:
M 19,14
\e:
F 19,19,21
.endm
.macro CA a,c,e,f
Y 10,112
K 10,\a
y 13,14,128
C 14,13
n \a
A 15,19,21
R 15,152
\a:
Y 13,136
a 13,13,1
R 13,136
Y 14,144
Y 15,96
A 14,14,15
C 14,21
c 1f
F 14,14,21
1:
R 14,144
b \c
\e:
Y 0,152
MR 176
\f:
ret
.endm
.macro C1
H 0,1f
T 12,1f
b .La
1:
.endm
.macro C2
H 0,2f
T 12,2f
b .La
2:
.endm
.macro CM r
H 0,2f
M 13,\r
T 12,2f
b .Lc
2:
.endm
.macro CN r
H 0,3f
M 13,\r
T 12,3f
b .Lc
3:
.endm
.macro CY o
H 0,2f
Y 13,\o
T 12,2f
b .Lc
2:
.endm
.macro CU o
H 0,3f
Y 13,\o
T 12,3f
b .Lc
3:
.endm
.macro CW o
H 0,4f
Y 13,\o
T 12,4f
b .Lc
4:
.endm
.macro HS a,c
\a:
T 16,\c
M 0,8
N 1,12
b .Le
.endm
.macro R0 a,c
L 0,17,19
C1
L 0,24,19
C2
L 0,26,20
CU \a
L 0,27,21
CW \c
GT
.endm
.macro R2 a,c
L 0,26,19
C1
L 0,27,20
CY \a
L 0,17,21
CU \c
L 0,24,21
CW \c
GT
.endm
.macro R1
L 0,24,19
C1
L 0,24,20
CM 26
L 0,24,21
CN 27
GT
.endm
.macro U2 a,b,c,d,e,f,g,h,i,j,k,m,n,o,p,q,r,s,t
\d:
adds x28,x28,#8
k \f
\g:
\a 200,208
G 28,28,1
n \g
\f:
GE
GA \b
GF \c,\h
\i:
MW 19,29,\j
\k:
MW 20,29,\m
\n:
MW 21,29,\o
\p:
stp x19,x20,[sp,#-32]!
r 21,28,16
GH
N 28,8
\r:
\a 232,240
G 28,28,1
n \r
y 21,28,16
ldp x19,x20,[sp],#32
b \q
\s:
GI
\t:
\a 200,208
G 28,28,1
n \t
GX
.endm
.macro A8 a,b,c,d,e,f,g,h
GP \a
r 26,27,200
R 4,216
N 14,12
T 12,\b
b .Lf
\b:
Y 4,216
J \c,\d,4,0
J \e,\f,4,16
E \c,\c,29
E \d,\d,29
E \e,\e,29
E \f,\f,29
CI 29,\g,22,112,128,144
\h:
.endm
SYM_DECL w26_scanzero_12x_ls64_asm
.macro A9
staddb w10,[x3]
add x3,x3,x13
staddb w10,[x3]
add x3,x3,x15
staddb w10,[x3]
staddb w10,[x4]
add x4,x4,x13
staddb w10,[x4]
add x4,x4,x15
staddb w10,[x4]
staddb w10,[x5]
add x5,x5,x13
staddb w10,[x5]
add x5,x5,x15
staddb w10,[x5]
staddb w10,[x6]
.endm
.macro AB
add x9,x9,#64
staddb w10,[x0]
add x0,x0,x13
staddb w10,[x0]
add x0,x0,x15
staddb w10,[x0]
staddb w10,[x1]
add x1,x1,x13
staddb w10,[x1]
add x1,x1,x15
staddb w10,[x1]
staddb w10,[x2]
add x2,x2,x13
staddb w10,[x2]
add x2,x2,x15
staddb w10,[x2]
.endm
.macro AD
AB
A9
add x6,x6,x13
staddb w10,[x6]
add x6,x6,x15
staddb w10,[x6]
staddb w10,[x7]
add x7,x7,x13
.endm
.macro AI
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
.endm
.macro AJ
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
.endm
.macro AL
AD
staddb w10,[x7]
add x7,x7,x15
staddb w10,[x7]
.endm
.macro AO
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
.endm
.macro AP
ldr x0,[x15],#8
.endm
.macro AQ
G 28,28,8
.endm
H 0,.Lk
H 1,.Lk
MC 192
F 4,3,0
r 2,4,96
str xzr,[sp,#112]
M 17,1
N 20,0
N 21,0
N 22,0
N 23,0
N 24,0
N 25,0
N 26,0
N 27,0
M 8,0
G 17,17,12
c .Lm
a 9,8,64
a 10,9,64
a 11,10,64
a 12,11,64
a 13,12,64
a 14,13,64
a 15,14,64
a 19,15,64
a 28,19,64
a 29,28,64
a 30,29,64
G 17,17,36
c .Lag
.p2align 4
.Lah:
MP .Lak,.Lam
MP .Lan,.Lar
MP .Lat,.Lau
MP .Law,.Lay
G 17,17,48
h .Lah
.Lag:
adds x17,x17,#36
c .Lm
.p2align 4
.Lca:
MP .Lcc,.Lce
G 17,17,12
h .Lca
.Lm:
adds x17,x17,#12
k .Lcf
.Lcg:
ld64b x0,[x8]
At
n .Lch
.Lck:
st64b x20,[x8]
a 8,8,64
G 17,17,1
n .Lcg
.Lcf:
Y 0,112
MR 192
ret
.Lk:
N 0,0
ret
HS .Lak,.Lam
HS .Lan,.Lar
HS .Lat,.Lau
HS .Law,.Lay
HS .Lcc,.Lce
.Lch:
T 16,.Lck
M 0,8
N 1,1
.Le:
r 8,9,120
r 10,11,136
r 12,13,152
r 14,16,168
M 8,0
M 9,1
y 10,12,96
Y 11,112
.Lcm:
ld64b x0,[x8]
Aa
k .Lcn
EQ
.Lcn:
a 8,8,64
G 9,9,1
n .Lcm
R 11,112
y 14,16,168
y 12,13,152
y 10,11,136
y 8,9,120
br x16
SYM_END w26_scanzero_12x_ls64_asm
SYM_DECL w26_scanzero_postidx_nols64_asm
H 0,.Ln
H 1,.Ln
MC 112
F 12,3,0
M 10,2
N 11,0
M 17,1
a 8,0,512
G 17,17,16
c .Lcr
.p2align 4
.Lct:
J 0,1,8,-512
J 2,3,8,-496
J 4,5,8,-480
J 6,7,8,-464
OI
BF NO
tst x16,#0x8080808080808080
n .Lcu
.Lcw:
NZ -512,-496,-480,-464
BF NZ
a 8,8,1024
G 17,17,16
h .Lct
.Lcr:
sub x8,x8,#512
adds x17,x17,#16
k .Lcy
.Lea:
Ac
At
n .Lec
.Lee:
e 0
e 16
e 32
e 48
a 8,8,64
G 17,17,1
n .Lea
.Lcy:
M 0,11
MR 112
ret
.Ln:
N 0,0
ret
.Lcu:
r 8,9,96
sub x8,x8,#512
N 9,16
.Lef:
Ac
Aa
k .Leg
EQ
.Leg:
a 8,8,64
G 9,9,1
n .Lef
y 8,9,96
b .Lcw
.Lec:
Ac
EQ
b .Lee
w26_h0:
.La:
Am
.Leh:
H 14,.Lr
tst x15,#63
k .Lek
AP
Ae
n .Leh
br x12
.Lek:
G 14,14,8
c .Lem
.Len:
ld64b x0,[x15]
a 15,15,64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
staddb w25,[\r]
.endr
G 14,14,8
h .Len
.Lem:
adds x14,x14,#8
k .Lr
.Ler:
AP
Ae
n .Ler
.Lr:
br x12
.Lc:
Am
.Let:
H 14,.Lt
tst x15,#63
k .Leu
AP
A 0,0,13
Ae
n .Let
br x12
.Leu:
G 14,14,8
c .Lew
.Ley:
ld64b x0,[x15]
a 15,15,64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
add \r,\r,x13
staddb w25,[\r]
.endr
G 14,14,8
h .Ley
.Lew:
adds x14,x14,#8
k .Lt
.Lfa:
AP
A 0,0,13
Ae
n .Lfa
.Lt:
br x12
.Lf:
H 1,.Lu
lsr x13,x3,#5
H 13,.Lu
C 13,14
csel x13,x14,x13,hi
F 14,2,1
C 1,14
cset x15,hi
csel x9,x14,x1,hi
M 11,2
N 14,0
N 8,1
N 10,0
.Lfc:
H 9,.Lw
udiv x16,x11,x9
madd x17,x16,x8,x14
C 17,13
b.hi .Lw
msub x11,x16,x9,x11
M 16,9
M 9,11
M 11,16
M 14,8
M 8,17
eor x10,x10,#1
b .Lfc
.Lw:
eor x10,x10,x15
cmp x2,x9,lsl #3
b.hi .Lfe
.Lu:
N 8,1
M 9,1
N 10,0
.Lfe:
br x12
SYM_END w26_scanzero_postidx_nols64_asm
SYM_DECL w26_b15_unfold_z12_1span_dir_asm
CP .Lg
E 22,4,2
An
T 12,.Lff
b .Lf
.Lff:
CI 21,.Lfg,20,104,120,136
.Lfh:
CS .Lfk,.Lfm,.Ly
G 24,24,16
c .Lfn
.p2align 4
.Lfr:
GB .Lft,.Lfu,.Lfw,.Lfy
GB .Lga,.Lgc,.Lge,.Lgf
G 24,24,16
h .Lfr
.Lfn:
adds x24,x24,#16
G 24,24,8
c .Lgg
.Lgh:
GB .Lgk,.Lgm,.Lgn,.Lgr
G 24,24,8
h .Lgh
.Lgg:
adds x24,x24,#8
k .Lgt
.Lgu:
Ah
n .Lgu
.Lgt:
CA .Laa,.Lfh,.Lfk,.Lg
.Lft:
MW 19,21,.Lfu
.Lga:
MW 19,21,.Lgc
.Lgk:
MW 19,21,.Lgm
.Lfw:
T 28,.Lfy
b .Lac
.Lge:
T 28,.Lgf
b .Lac
.Lgn:
T 28,.Lgr
.Lac:
Ag
.Lgw:
L 0,22,26
C1
W 26,26,20
m 2f
F 26,26,21
2:
G 27,27,1
n .Lgw
br x28
.Lfg:
F 19,0,21
M 20,1
M 24,3
.Lgy:
Ah
n .Lgy
A 0,19,21
MR 176
ret
SYM_END w26_b15_unfold_z12_1span_dir_asm
SYM_DECL w26_b15_unfold_z12_2span_dir_asm
CP .Lh
J 22,28,4,0
E 22,22,2
E 28,28,2
An
T 12,.Lha
b .Lf
.Lha:
CI 21,.Lhc,20,104,120,136
.Lhe:
CS .Lhf,.Lhg,.Lae
G 24,24,8
c .Lhh
.p2align 4
.Lhk:
L 0,22,19
L 1,28,19
E8 19,20
w .Lhm
.Lhn:
O 16,0,1
LF 22,28
K 16,.Lhr
.Lht:
G 24,24,8
h .Lhk
.Lhh:
adds x24,x24,#8
k .Lhu
.Lhw:
Af
n .Lhw
.Lhu:
CA .Laf,.Lhe,.Lhf,.Lh
.Lhm:
MW 19,21,.Lhn
.Lhr:
Ag
.Lhy:
L 0,22,26
C1
L 0,28,26
C2
W 26,26,20
m 3f
F 26,26,21
3:
G 27,27,1
n .Lhy
b .Lht
.Lhc:
F 19,0,21
M 20,1
M 24,3
.Lka:
Af
n .Lka
A 0,19,21
MR 176
ret
SYM_END w26_b15_unfold_z12_2span_dir_asm
SYM_DECL w26_b15_unfold_z3_all1_dir_asm
GP .Lkc
E 24,4,2
N 14,12
T 12,.Lke
b .Lf
.Lke:
CI 29,.Lkf,22,112,128,144
.Lkg:
GS .Lkh
AQ
c .Lkk
.p2align 4
.Lkm:
G1 19,24,.Lkn,.Lkr
G2 20,24,.Lkt,.Lku
G2 21,24,.Lkw,.Lky
K 16,.Lma
.Lmc:
AQ
h .Lkm
.Lkk:
adds x28,x28,#8
k .Lme
.Lmf:
R1
G 28,28,1
n .Lmf
.Lme:
GE
GA .Lkg
GF .Lkh,.Lkc
.Lkn:
MW 19,29,.Lkr
.Lkt:
MW 20,29,.Lku
.Lkw:
MW 21,29,.Lky
.Lma:
r 19,20,200
R 21,216
GH
N 30,8
.Lmg:
R1
G 30,30,1
n .Lmg
y 19,20,200
Y 21,216
b .Lmc
.Lkf:
GI
.Lmh:
R1
G 28,28,1
n .Lmh
GX
SYM_END w26_b15_unfold_z3_all1_dir_asm
SYM_DECL w26_b15_unfold_z3_r0_2s_dir_asm
A8 .Lmk,.Lmm,17,24,26,27,.Lmn,.Lmr
GS .Lmt
AQ
c .Lmu
.p2align 4
.Lmw:
G3 19,17,24,.Lmy,.Lna
G2 20,26,.Lnc,.Lne
G2 21,27,.Lnf,.Lng
K 16,.Lnh
.Lnk:
AQ
h .Lmw
U2 R0,.Lmr,.Lmt,.Lmu,.Lnm,.Lnm,.Lnn,.Lmk,.Lmy,.Lna,.Lnc,.Lne,.Lnf,.Lng,.Lnh,.Lnk,.Lnr,.Lmn,.Lnt
SYM_END w26_b15_unfold_z3_r0_2s_dir_asm
SYM_DECL w26_b15_unfold_z3_r2_2s_dir_asm
A8 .Lnu,.Lnw,26,27,17,24,.Lny,.Lra
GS .Lrc
AQ
c .Lre
.p2align 4
.Lrf:
G1 19,26,.Lrg,.Lrh
G2 20,27,.Lrk,.Lrm
G4 21,17,24,.Lrn,.Lrr
K 16,.Lrt
.Lru:
AQ
h .Lrf
U2 R2,.Lra,.Lrc,.Lre,.Lrw,.Lrw,.Lry,.Lnu,.Lrg,.Lrh,.Lrk,.Lrm,.Lrn,.Lrr,.Lrt,.Lru,.Lta,.Lny,.Ltc
SYM_END w26_b15_unfold_z3_r2_2s_dir_asm
.macro A5 d_fwd,d_mir,s_ptr
ld64b x0,[\s_ptr]
st64b x0,[\d_fwd]
stp x1,x0,[\d_mir,#-16]!
stp x3,x2,[\d_mir,#-16]!
stp x5,x4,[\d_mir,#-16]!
stp x7,x6,[\d_mir,#-16]!
add \s_ptr,\s_ptr,#64
add \d_fwd,\d_fwd,#64
.endm
.macro AS
A5 x19,x20,x21
A5 x22,x23,x24
.endm
.p2align 4
.globl w25_b15_snap_2par_ls64_asm
w25_b15_snap_2par_ls64_asm:
cbz x4,.L7
stp x19,x20,[sp,#-64]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
mov x19,x0
add x20,x0,x4,lsl #4
mov x21,x1
mov x22,x2
add x23,x2,x4,lsl #4
mov x24,x3
mov x25,x4
subs x25,x25,#64
b.lo .L13
.p2align 4
.Ld:
.rept 8
AS
.endr
subs x25,x25,#64
b.hs .Ld
.L13:
adds x25,x25,#64
b.eq .L2
subs x25,x25,#8
b.lo .L11
.L15:
AS
subs x25,x25,#8
b.hs .L15
.L11:
adds x25,x25,#8
b.eq .L2
.L14:
ldr x0,[x21],#8
str x0,[x19],#8
str x0,[x20,#-8]!
ldr x1,[x24],#8
str x1,[x22],#8
str x1,[x23,#-8]!
subs x25,x25,#1
b.ne .L14
.L2:
AJ
ldp x19,x20,[sp],#64
.L7:
ret
.macro A7 ptr
ld64b x8,[\ptr]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adcs x6,x6,x14
adcs x7,x7,x15
add \ptr,\ptr,#64
ld64b x8,[\ptr]
adcs x19,x19,x8
adcs x20,x20,x9
adcs x21,x21,x10
adcs x22,x22,x11
adcs x23,x23,x12
adc  x24,x24,x13
.endm
.macro A6 a,b
ldp x14,x17,[x28,#\a]
ldr x15,[x29,#\a]
umulh x12,x14,x15
add x26,x26,x12
ubfx x15,x14,#0,#50
lsr \b,x14,#50
ldr x16,[x30,#\a]
add x16,x16,x15,lsl #7
A7 x16
.endm
.macro A3 a,b,c
ldp x14,x17,[x28,#\a]
ldr x15,[x29,#\a]
umulh x12,x14,x15
add x26,x26,x12
ubfx x15,x14,#0,#50
lsr x14,x14,#50
orr \b,\b,x14,lsl #\c
ldr x16,[x30,#\a]
add x16,x16,x15,lsl #7
A7 x16
.endm
.macro CRT_ODD_FIRST a,b
ldr x15,[x29,#\a]
umulh x12,x17,x15
add x26,x26,x12
ubfx x15,x17,#0,#50
lsr \b,x17,#50
ldr x16,[x30,#\a]
add x16,x16,x15,lsl #7
A7 x16
.endm
.macro A2 a,b,c
ldr x15,[x29,#\a]
umulh x12,x17,x15
add x26,x26,x12
ubfx x15,x17,#0,#50
lsr x14,x17,#50
orr \b,\b,x14,lsl #\c
ldr x16,[x30,#\a]
add x16,x16,x15,lsl #7
A7 x16
.endm
.p2align 4
.globl w25_crt14_p51_priv50_u384_ls64_asm
w25_crt14_p51_priv50_u384_ls64_asm:
cbz x1,.L10
sub sp,sp,#128
AO
AI
str x1,[sp,#96]
mov x27,x0
mov x28,x2
mov x29,x3
mov x30,x4
mov x0,xzr
mov x1,xzr
mov x2,xzr
mov x3,xzr
mov x4,xzr
mov x5,xzr
mov x6,xzr
mov x7,xzr
.p2align 4
.Lw25c_w:
mov x19,xzr
mov x20,xzr
mov x21,xzr
mov x22,xzr
mov x23,xzr
mov x24,xzr
mov x26,#32
A6 0, x25
A2   8, x25,9
A3  16,x25,18
A2   24,x25,27
A3  32,x25,36
ldr x16,[x30,#112]
ZW273
CRT_ODD_FIRST  40,x25
A3  48,x25,9
A2   56,x25,19
A3  64,x25,29
A2   72,x25,39
ldr x16,[x30,#120]
ZW273
A6 80, x25
A2   88, x25,10
A3  96, x25,20
A2   104,x25,30
ldr x16,[x30,#128]
ZW273
add x28,x28,#112
lsr x26,x26,#56
add x16,x29,#128
add x16,x16,x26,lsl #7
ld64b x8,[x16]
subs x0,x0,x8
sbcs x1,x1,x9
sbcs x2,x2,x10
sbcs x3,x3,x11
sbcs x4,x4,x12
sbcs x5,x5,x13
sbcs x6,x6,x14
sbcs x7,x7,x15
add x16,x16,#64
ld64b x8,[x16]
sbcs x19,x19,x8
sbcs x20,x20,x9
sbcs x21,x21,x10
sbcs x22,x22,x11
sbcs x23,x23,x12
sbc  x24,x24,x13
stp x0,x1,[x27],#16
stp x2,x3,[x27],#16
stp x4,x5,[x27],#16
mov x0,x6
mov x1,x7
mov x2,x19
mov x3,x20
mov x4,x21
mov x5,x22
mov x6,x23
mov x7,x24
ZW274
b.ne .Lw25c_w
ZW272
stp x6,x7,[x27,#48]
ZW271
add sp,sp,#128
.L10:
ret
.macro A1 tbl_off,creg
ldr x16,[x29,#\tbl_off]
add x16,x16,\creg,lsl #6
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
.endm
.macro A0 a,b
ldp x8,x9,[x30,#\b]
umulh x16,\a,x9
msub \a,x16,x8,\a
.endm
.p2align 4
.globl w25_pack14_p51_priv47_u384_ls64_asm
w25_pack14_p51_priv47_u384_ls64_asm:
cbz x2,.L12
sub sp,sp,#112
AO
AI
str x2,[sp,#96]
mov x27,x0
mov x28,x1
mov x29,x3
mov x30,x4
.p2align 4
.Lw25p_w:
ldp x0,x1,[x28,#0]
ldp x2,x3,[x28,#16]
ldp x4,x5,[x28,#32]
add x28,x28,#48
ubfx x26,x0,#0,#55
extr x19,x1,x0,#55
and  x19,x19,#0x7fffffffffff
extr x20,x2,x1,#38
and  x20,x20,#0x7fffffffffff
extr x21,x3,x2,#21
and  x21,x21,#0x7fffffffffff
ubfx x22,x3,#4,#47
extr x23,x4,x3,#51
and  x23,x23,#0x7fffffffffff
extr x24,x5,x4,#34
and  x24,x24,#0x7fffffffffff
lsr  x25,x5,#17
ZW270
A1 0, x19
A1 8, x20
A1 16,x21
A1 24,x22
A1 32,x23
A1 40,x24
A1 48,x25
A0 x0,0
A0 x1,16
A0 x2,32
A0 x3,48
A0 x4,64
A0 x5,80
A0 x6,96
ZW272
str x6,[x27,#48]
ZW270
A1 56, x19
A1 64, x20
A1 72, x21
A1 80, x22
A1 88, x23
A1 96, x24
A1 104,x25
A0 x0,112
A0 x1,128
A0 x2,144
A0 x3,160
A0 x4,176
A0 x5,192
A0 x6,208
stp x0,x1,[x27,#56]
stp x2,x3,[x27,#72]
stp x4,x5,[x27,#88]
str x6,[x27,#104]
add x27,x27,#112
ZW274
b.ne .Lw25p_w
ZW271
add sp,sp,#112
.L12:
ret
.p2align 4
.globl _w26_b15_apply_c3_fused_ls64_asm
_w26_b15_apply_c3_fused_ls64_asm:
subs x14,x1,x0
b.ls .L1
mov w10,w2
mov x13,x3
mov x15,x4
mov x9,x0
subs x14,x14,#1024
b.lo .L4
.L5:
.rept 16
ld64b x0,[x9]
AL
.endr
subs x14,x14,#1024
b.hs .L5
.L4:
adds x14,x14,#1024
b.eq .L1
subs x14,x14,#64
b.lo .L3
.L6:
ld64b x0,[x9]
AL
subs x14,x14,#64
b.hs .L6
.L3:
adds x14,x14,#64
b.eq .L1
.L0:
ldr x0,[x9],#8
staddb w10,[x0]
add x0,x0,x13
staddb w10,[x0]
add x0,x0,x15
staddb w10,[x0]
subs x14,x14,#8
b.ne .L0
.L1:
ret
.macro WHL n
.globl \n
.p2align 4
\n:
add x11,x9,x8
ldadd x12,x13,[x11]
.endm
.macro WHV n
.globl \n
.p2align 4
\n:
add x11,x9,x8
ldr x13,[x11]
add x14,x13,x12
str x14,[x11]
.endm
.macro WA2
add x0,x10,x0
add x1,x10,x1
.endm
.macro WA4
WA2
add x2,x10,x2
add x3,x10,x3
.endm
.macro WA6
WA4
add x4,x10,x4
add x5,x10,x5
.endm
.macro WP4
stp x0,x1,[x13]
stp x2,x3,[x13,#16]
.endm
.macro WP6
WP4
stp x4,x5,[x13,#32]
.endm
.macro WB2
WA2
stp x0,x1,[x13]
ret
.endm
.macro WB3
WA2
add x2,x10,x2
stp x0,x1,[x13]
str x2,[x13,#16]
ret
.endm
.macro WB4
WA4
WP4
ret
.endm
.macro WB5
WA4
add x4,x10,x4
WP4
str x4,[x13,#32]
ret
.endm
.macro WB6
WA6
WP6
ret
.endm
.macro WB7
WA6
add x6,x10,x6
WP6
str x6,[x13,#48]
ret
.endm
.macro WB8
WA6
add x6,x10,x6
add x7,x10,x7
WP6
stp x6,x7,[x13,#48]
ret
.endm
.macro WP k
WHL w29_coal_emit_k\k\()_ls64_asm
WB\k
WHV w29_coal_emit_k\k\()_v80_asm
WB\k
.endm
WP 2
WP 3
WP 4
WP 5
WP 6
WP 7
WHL w29_coal_emit_k8_ls64_asm
WA6
add x6,x10,x6
add x7,x10,x7
st64b x0,[x13]
ret
WHL w29_coal_emit_k8_nols64_asm
WB8
WHV w29_coal_emit_k8_v80_asm
WB8
.macro W4
add x0,x14,x0
add x1,x14,x1
add x2,x14,x2
add x3,x14,x3
.endm
.macro WBT p
mov x13,x2
mov x14,x4
mov x15,x1
cmp x15,#4
b.lo .L9\p\()2
.L9\p\()4:
ldp x0,x1,[x13]
ldp x2,x3,[x13,#16]
add x13,x13,#32
W4
stp x0,x1,[x11]
stp x2,x3,[x11,#16]
add x11,x11,#32
subs x15,x15,#4
cmp x15,#4
b.hs .L9\p\()4
.L9\p\()2:
tbz x15,#1,.L9\p\()1
ldp x0,x1,[x13],#16
add x0,x14,x0
add x1,x14,x1
stp x0,x1,[x11],#16
.L9\p\()1:
tbz x15,#0,.L9\p\()0
ldr x0,[x13]
add x0,x14,x0
str x0,[x11]
.L9\p\()0:
ret
.endm
.globl w29_coal_emit_batch_ls64_asm
.p2align 4
w29_coal_emit_batch_ls64_asm:
add x10,x3,x0
lsl x12,x1,#3
ldadd x12,x11,[x10]
mov x13,x2
mov x14,x4
mov x15,x1
cmp x15,#8
b.lo .L1e
.L1d:
ld64b x0,[x13]
add x13,x13,#64
W4
add x4,x14,x4
add x5,x14,x5
add x6,x14,x6
add x7,x14,x7
st64b x0,[x11]
add x11,x11,#64
subs x15,x15,#8
cmp x15,#8
b.hs .L1d
.L1e:
tbz x15,#2,.L1c
ldp x0,x1,[x13]
ldp x2,x3,[x13,#16]
add x13,x13,#32
W4
stp x0,x1,[x11]
stp x2,x3,[x11,#16]
add x11,x11,#32
.L1c:
tbz x15,#1,.L1f
ldp x0,x1,[x13],#16
add x0,x14,x0
add x1,x14,x1
stp x0,x1,[x11],#16
.L1f:
tbz x15,#0,.L1b
ldr x0,[x13]
add x0,x14,x0
str x0,[x11]
.L1b:
ret
.globl w29_coal_emit_batch_nols64_asm
.p2align 4
w29_coal_emit_batch_nols64_asm:
add x10,x3,x0
lsl x12,x1,#3
ldadd x12,x11,[x10]
WBT b
.globl w29_coal_emit_batch_v80_asm
.p2align 4
w29_coal_emit_batch_v80_asm:
add x10,x3,x0
lsl x12,x1,#3
ldr x11,[x10]
add x15,x11,x12
str x15,[x10]
WBT c
.macro W8U nm,st
.globl \nm
.p2align 4
\nm:
cbz x1,.L8\nm\()_z
stp x29,x30,[sp,#-80]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
mov x25,x0
mov x26,x1
mov x27,x2
mov x17,x3
mov x28,x3
.L8\nm\()_o:
ldp x2,x19,[x25,#8]
cmp x19,#0
b.lt .L8\nm\()_s
ldp x3,x20,[x25,#24]
ldp x8,x9,[x25,#40]
cmp x8,#0
b.le .L8\nm\()_s
subs x3,x19,x3
b.lt .L8\nm\()_r
ldp x7,x4,[x25,#56]
ldr x12,[x25,#80]
ldp x5,x6,[x25,#88]
ldp x21,x22,[x25,#104]
.p2align 4
.L8\nm\()_m:
umulh x13,x3,x9
ldr x13,[x27,x13,lsl #3]
sub x14,x7,x13
asr x0,x14,#32
add x15,x4,x13
cmp x0,x15,asr #32
b.gt .L8\nm\()_mn
asr x1,x15,#32
\st
.L8\nm\()_mn:
add x2,x2,#1
sub x7,x7,x12
sub x4,x4,x12
add x5,x5,x21
add x6,x6,x22
subs x3,x3,x20
add x20,x20,x8
b.ge .L8\nm\()_m
.L8\nm\()_s:
add x25,x25,#120
subs x26,x26,#1
b.ne .L8\nm\()_o
sub x0,x17,x28
lsr x0,x0,#6
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#80
.L8\nm\()_z:
ret
.L8\nm\()_r:
b .L8\nm\()_s
.endm
.macro W8S
st64b x0,[x17]
add x17,x17,#64
.endm
.macro W8N
stp x6,x7,[x17,#48]
stp x4,x5,[x17,#32]
stp x2,x3,[x17,#16]
stp x0,x1,[x17],#64
.endm
W8U w28_upper_lut22_batch_ls64,W8S
W8U w28_upper_lut22_batch_nols64,W8N
.macro W8D
ldp x0,x1,[x9],#16
ldp x2,x3,[x9],#16
ldp x4,x5,[x9],#16
ldp x6,x7,[x9],#16
staddb w10,[x0]
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
.endm
.globl w28_e8_owner_drain_nols64
.p2align 4
w28_e8_owner_drain_nols64:
cbz x1,.Lb
mov x9,x0
mov w10,w2
mov x12,x1
lsr x11,x12,#11
cbz x11,.L19
.L17:
.rept 256
W8D
.endr
subs x11,x11,#1
b.ne .L17
.L19:
ubfx x11,x12,#3,#8
cbz x11,.L18
.L1a:
W8D
subs x11,x11,#1
b.ne .L1a
.L18:
and x11,x12,#7
cbz x11,.Lb
.L16:
ldr x0,[x9],#8
staddb w10,[x0]
subs x11,x11,#1
b.ne .L16
.Lb:
ret
