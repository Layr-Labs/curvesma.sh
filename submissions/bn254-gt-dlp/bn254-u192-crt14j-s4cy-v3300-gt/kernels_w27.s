.macro A0
staddb w10,[x0]
add x0,x0,x13
staddb w10,[x0]
add x0,x0,x15
staddb w10,[x0]
.endm
.macro A1
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
.endm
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
A0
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
A1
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
cbz x4,.Lw25sp_ret
stp x19,x20,[sp,#-64]!
stp x21,x22,[sp,#16]
A1
mov x19,x0
add x20,x0,x4,lsl #4
mov x21,x1
mov x22,x2
add x23,x2,x4,lsl #4
mov x24,x3
mov x25,x4
subs x25,x25,#64
b.lo .Lw25sp_c8
.p2align 4
.Lw25sp_64:
.rept 8
AS
.endr
subs x25,x25,#64
b.hs .Lw25sp_64
.Lw25sp_c8:
adds x25,x25,#64
b.eq .Lw25sp_done
subs x25,x25,#8
b.lo .Lw25sp_t1
.Lw25sp_8:
AS
subs x25,x25,#8
b.hs .Lw25sp_8
.Lw25sp_t1:
adds x25,x25,#8
b.eq .Lw25sp_done
.Lw25sp_1:
ldr x0,[x21],#8
str x0,[x19],#8
str x0,[x20,#-8]!
ldr x1,[x24],#8
str x1,[x22],#8
str x1,[x23,#-8]!
subs x25,x25,#1
b.ne .Lw25sp_1
.Lw25sp_done:
AJ
ldp x19,x20,[sp],#64
.Lw25sp_ret:
ret
.macro B a,c,e
adcs x\a,x\c,x\e
.endm
.macro D a,c,e
sbcs x\a,x\c,x\e
.endm
.macro I a,c,e
subs x\a,x\c,x\e
.endm
.macro P a,c,e
mul x\a,x\c,x\e
.endm
.macro Q a,c,e
umulh x\a,x\c,x\e
.endm
.macro S a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro V a,c,e,f
stp x\a,x\c,[x\e],#\f
.endm
.macro X a,c,e,f
ldp x\a,x\c,[x\e],#\f
.endm
.macro Z a,c,e
adc x\a,x\c,x\e
.endm
.macro Yc0 p
ld64b x8,[x\p]
W 0,0,8
B 1,1,9
B 2,2,10
B 3,3,11
B 4,4,12
B 5,5,13
B 6,6,14
B 7,7,15
a \p,\p,64
ld64b x8,[x\p]
B 19,zr,8
B 20,zr,9
B 21,zr,10
B 22,zr,11
B 23,zr,12
Z 24,zr,13
.endm
.macro Yc1 p
ld64b x8,[x\p]
W 0,0,8
B 1,1,9
B 2,2,10
B 3,3,11
B 4,4,12
B 5,5,13
B 6,6,14
B 7,7,15
a \p,\p,64
ld64b x8,[x\p]
B 19,19,8
B 20,20,9
B 21,21,10
B 22,22,11
B 23,23,12
Z 24,24,13
.endm
.macro Yc2 io
X 8,9,28,16
J 10,11,29,\io
J 16,17,30,\io
Q 12,8,10
Q 13,9,11
A 26,26,12
A 26,26,13
and x14,x8,#0x3ffffffffffff
and x15,x9,#0x3ffffffffffff
add x16,x16,x14,lsl #7
add x17,x17,x15,lsl #7
lsr x8,x8,#50
lsr x9,x9,#50
.endm
.macro Yc3 l0,l1
orr x25,x25,x8,lsl #\l0
orr x25,x25,x9,lsl #\l1
Yc1 16
Yc1 17
.endm
SYM_DECL w25_crt14_p51_priv50_u384_ls64_asm
H 1,.Lw25c_ret
sub sp,sp,#128
AO
AI
add x16,x1,x1,lsl #1
add x16,x0,x16,lsl #4
R 16,112
M 27,0
M 28,2
M 29,3
M 30,4
M 0,zr
M 1,zr
M 2,zr
M 3,zr
M 4,zr
M 5,zr
M 6,zr
M 7,zr
.p2align 4
.Lw25c_w:
N 26,32
Yc2 0
orr x25,x8,x9,lsl #9
Yc0 16
Yc1 17
Yc2 16
Yc3 18,27
Yc2 32
orr x25,x25,x8,lsl #36
orr x25,x25,x9,lsl #45
Yc1 16
Yc1 17
ldr x16,[x30,#112]
and x14,x25,#0x1fffffffffff
lsr x25,x25,#45
add x16,x16,x14,lsl #7
Yc1 16
Yc2 48
Yc3 9,19
Yc2 64
Yc3 29,39
ldr x16,[x30,#120]
add x16,x16,x25,lsl #7
Yc1 16
Yc2 80
orr x25,x8,x9,lsl #10
Yc1 16
Yc1 17
Yc2 96
Yc3 20,30
ldr x16,[x30,#128]
add x16,x16,x25,lsl #7
Yc1 16
lsr x26,x26,#56
a 16,29,128
add x16,x16,x26,lsl #7
ld64b x8,[x16]
I 0,0,8
D 1,1,9
D 2,2,10
D 3,3,11
D 4,4,12
D 5,5,13
D 6,6,14
D 7,7,15
a 16,16,64
ld64b x8,[x16]
D 19,19,8
D 20,20,9
D 21,21,10
D 22,22,11
D 23,23,12
sbc x24,x24,x13
V 0,1,27,16
V 2,3,27,16
V 4,5,27,16
M 0,6
M 1,7
M 2,19
M 3,20
M 4,21
M 5,22
M 6,23
M 7,24
Y 16,112
C 27,16
n .Lw25c_w
ZW272
S 6,7,27,48
ZW271
add sp,sp,#128
.Lw25c_ret:
ret
.macro Yp0 p,c,e0,e1,e2,e3,e4,e5,e6
add x\p,x\p,x\c,lsl #6
ld64b x8,[x\p]
A 0,\e0,8
A 1,\e1,9
A 2,\e2,10
A 3,\e3,11
A 4,\e4,12
A 5,\e5,13
A 6,\e6,14
.endm
.macro Yp1 ra,po
J 8,9,30,\po
Q 16,\ra,9
msub x\ra,x16,x8,x\ra
.endm
.macro Yp2 t0,t2,t4,t6,p0,p1,p2,p3,p4,p5,p6,k0,k1,k2,k3
J 16,17,29,\t0
Yp0 16,19,26,26,26,26,26,26,26
Yp0 17,20,0,1,2,3,4,5,6
J 16,17,29,\t2
Yp0 16,21,0,1,2,3,4,5,6
Yp0 17,22,0,1,2,3,4,5,6
J 16,17,29,\t4
Yp0 16,23,0,1,2,3,4,5,6
Yp0 17,24,0,1,2,3,4,5,6
ldr x16,[x29,#\t6]
Yp0 16,25,0,1,2,3,4,5,6
Yp1 0,\p0
Yp1 1,\p1
Yp1 2,\p2
Yp1 3,\p3
Yp1 4,\p4
Yp1 5,\p5
Yp1 6,\p6
S 0,1,27,\k0
S 2,3,27,\k1
S 4,5,27,\k2
str x6,[x27,#\k3]
.endm
SYM_DECL w25_pack14_p51_priv47_u384_ls64_asm
H 2,.Lw25p_ret
sub sp,sp,#112
AO
AI
M 27,0
M 28,1
M 7,2
M 29,3
M 30,4
.p2align 4
.Lw25p_w:
X 0,1,28,16
X 2,3,28,16
X 4,5,28,16
ubfx x26,x0,#0,#55
extr x19,x1,x0,#55
and x19,x19,#0x7fffffffffff
extr x20,x2,x1,#38
and x20,x20,#0x7fffffffffff
extr x21,x3,x2,#21
and x21,x21,#0x7fffffffffff
ubfx x22,x3,#4,#47
extr x23,x4,x3,#51
and x23,x23,#0x7fffffffffff
extr x24,x5,x4,#34
and x24,x24,#0x7fffffffffff
lsr x25,x5,#17
Yp2 0,16,32,48,0,16,32,48,64,80,96,0,16,32,48
Yp2 56,72,88,104,112,128,144,160,176,192,208,56,72,88,104
a 27,27,112
G 7,7,1
n .Lw25p_w
ZW271
add sp,sp,#112
.Lw25p_ret:
ret
.macro Yl0 a,c,e,f,k
W 0,0,\a
B 1,1,\c
B 2,2,\e
B 3,3,\f
Z 4,4,\k
.endm
.macro Yl1 a,c,e,f,k
I 0,0,\a
D 1,1,\c
D 2,2,\e
D 3,3,\f
sbc x4,x4,x\k
.endm
.macro Yl2 r,a0,a1,a2,a3,c0,c1
P 12,0,\r
W \a0,\a0,12
P 12,1,\r
B \a1,\a1,12
P 12,2,\r
B \a2,\a2,12
P 12,3,\r
B \a3,\a3,12
Z \c0,\c1,zr
Q 12,0,\r
W \a1,\a1,12
Q 12,1,\r
B \a2,\a2,12
Q 12,2,\r
B \a3,\a3,12
.endm
.macro Yl3 c,oa,ob
J 12,13,30,\oa
J 14,15,30,\ob
P 16,\c,12
W 0,0,16
P 16,\c,13
B 1,1,16
P 16,\c,14
B 2,2,16
P 16,\c,15
B 3,3,16
B 4,4,zr
Z 5,5,zr
Q 16,\c,12
W 1,1,16
Q 16,\c,13
B 2,2,16
Q 16,\c,14
B 3,3,16
Q 16,\c,15
B 4,4,16
Z 5,5,zr
.endm
.macro Yl4 a,c,e,f,ta,tc,te,tf,m0,m1,m2,m3
I \ta,\a,\m0
D \tc,\c,\m1
D \te,\e,\m2
D \tf,\f,\m3
csel x\a,x\ta,x\a,hs
csel x\c,x\tc,x\c,hs
csel x\e,x\te,x\e,hs
csel x\f,x\tf,x\f,hs
.endm
.macro Yl5
P 9,15,7
P 10,9,22
P 11,9,23
P 12,9,24
P 13,9,25
W zr,15,10
B 15,16,11
B 16,17,12
B 17,27,13
Z 27,19,zr
Q 10,9,22
Q 11,9,23
Q 12,9,24
Q 13,9,25
W 15,15,10
B 16,16,11
B 17,17,12
Z 27,27,13
.endm
.macro Yl6 la
P 10,0,\la
P 11,1,\la
P 12,2,\la
P 13,3,\la
W 15,15,10
B 16,16,11
B 17,17,12
B 27,27,13
Z 19,zr,zr
Q 10,0,\la
Q 11,1,\la
Q 12,2,\la
Q 13,3,\la
W 16,16,10
B 17,17,11
B 27,27,12
Z 19,19,13
Yl5
.endm
SYM_DECL _w23_la_row_tail_u192_batch_asm
H 2,.Lw23t_ret
MC 96
M 27,0
M 28,1
M 29,2
M 30,3
J 19,20,30,0
J 21,22,30,16
J 23,24,30,32
J 25,26,30,48
.p2align 4
.Lw23t_lp:
J 13,14,28,160
J 15,16,28,176
J 17,0,28,192
J 1,2,28,208
J 3,4,28,224
I 13,13,0
D 14,14,1
D 15,15,2
D 16,16,3
sbc x17,x17,x4
J 0,1,30,72
J 2,3,30,88
ldr x4,[x30,#104]
Yl0 13,14,15,16,17
J 5,6,28,80
J 7,8,28,96
J 9,10,28,112
Yl0 5,6,7,8,9
J 5,6,28,128
J 7,8,28,144
Yl1 10,5,6,7,8
extr x5,x4,x3,#61
Q 5,5,26
P 6,5,19
P 7,5,20
P 8,5,21
P 9,5,22
Q 10,5,19
Q 11,5,20
Q 12,5,21
W 7,7,10
B 8,8,11
Z 9,9,12
I 0,0,6
D 1,1,7
D 2,2,8
sbc x3,x3,x9
P 5,0,23
P 6,1,23
P 7,2,23
P 8,3,23
Q 12,0,23
W 6,6,12
Q 12,1,23
B 7,7,12
Q 12,2,23
B 8,8,12
Q 9,3,23
Z 9,9,zr
Yl2 24,6,7,8,9,10,zr
Q 12,3,24
B 10,10,12
Z 11,zr,zr
Yl2 25,7,8,9,10,11,11
Q 12,3,25
Z 11,11,12
J 0,1,30,72
J 2,3,30,88
ldr x4,[x30,#104]
Yl1 13,14,15,16,17
J 12,13,28,0
J 14,15,28,16
J 16,17,28,32
Yl0 12,13,14,15,16
J 12,13,28,48
J 14,15,28,64
Yl1 17,12,13,14,15
W 0,0,5
B 1,1,6
B 2,2,7
B 3,3,8
B 4,4,9
B 10,10,zr
Z 11,11,zr
M 5,zr
Yl3 10,112,128
Yl3 11,144,160
extr x6,x4,x3,#61
extr x7,x5,x4,#61
ldr x8,[x30,#64]
Q 10,6,8
P 12,6,26
W 10,10,12
Q 9,6,26
Z 9,9,zr
P 12,7,8
W 10,10,12
Q 11,7,8
B 9,9,11
Z 11,zr,zr
P 12,7,26
W 9,9,12
Q 12,7,26
Z 11,11,12
P 12,9,19
P 13,9,20
P 14,9,21
P 15,9,22
Q 16,9,19
W 13,13,16
Q 16,9,20
B 14,14,16
Q 16,9,21
Z 15,15,16
P 16,11,19
W 13,13,16
P 16,11,20
B 14,14,16
P 16,11,21
Z 15,15,16
Q 16,11,19
W 14,14,16
Q 16,11,20
Z 15,15,16
I 0,0,12
D 1,1,13
D 2,2,14
sbc x3,x3,x15
Yl4 0,1,2,3,6,7,8,9,19,20,21,22
V 0,1,27,16
V 2,3,27,16
a 28,28,240
G 29,29,1
n .Lw23t_lp
MR 96
.Lw23t_ret:
ret
SYM_DECL _w23_mont4_r254_batch_asm
H 3,.Lw23m_ret
stp x29,x30,[sp,#-80]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x27,[sp,#64]
M 20,0
M 6,1
M 21,2
M 8,3
J 22,23,4,0
J 24,25,4,16
ldr x7,[x4,#32]
.p2align 4
.Lw23m_lp:
X 0,1,21,16
X 2,3,21,16
X 4,5,6,16
P 15,0,4
P 16,1,4
P 17,2,4
P 27,3,4
Q 10,0,4
Q 11,1,4
Q 12,2,4
Q 13,3,4
W 16,16,10
B 17,17,11
B 27,27,12
Z 19,13,zr
Yl5
Yl6 5
X 4,5,6,16
Yl6 4
Yl6 5
Yl4 15,16,17,27,10,11,12,13,22,23,24,25
V 15,16,20,16
V 17,27,20,16
G 8,8,1
n .Lw23m_lp
ldp x25,x27,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#80
.Lw23m_ret:
ret
.p2align 4
.globl _w26_b15_apply_c3_fused_ls64_asm
_w26_b15_apply_c3_fused_ls64_asm:
subs x14,x1,x0
b.ls .Lw26c3_done
mov w10,w2
mov x13,x3
mov x15,x4
mov x9,x0
subs x14,x14,#1024
b.lo .Lw26c3_tail8_chk
.Lw26c3_loop128:
.rept 16
ld64b x0,[x9]
AL
.endr
subs x14,x14,#1024
b.hs .Lw26c3_loop128
.Lw26c3_tail8_chk:
adds x14,x14,#1024
b.eq .Lw26c3_done
subs x14,x14,#64
b.lo .Lw26c3_tail1_chk
.Lw26c3_loop8:
ld64b x0,[x9]
AL
subs x14,x14,#64
b.hs .Lw26c3_loop8
.Lw26c3_tail1_chk:
adds x14,x14,#64
b.eq .Lw26c3_done
.Lw26c3_loop1:
ldr x0,[x9],#8
A0
subs x14,x14,#8
b.ne .Lw26c3_loop1
.Lw26c3_done:
ret
