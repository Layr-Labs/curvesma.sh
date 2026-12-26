.arch armv8.7-a+ls64
.text
.macro A3 a
b.lo \a
.endm
.macro C5 a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro C6 a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro C7 a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro C8 a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro C9 a,b
staddb w\a,[x\b]
.endm
.macro CA a,b,c
smulh x\a,x\b,x\c
.endm
.macro B a,b,c
mul x\a,x\b,x\c
.endm
.macro B0 a,b
cmp x\a,x\b
.endm
.macro d a,b,p
ldp x\a,x\b,[x\p],#16
.endm
.macro Z0 a,b,c,s
add x\a,x\b,x\c,lsl #\s
.endm
.macro Za a,b,c
add x\a,x\b,x\c
.endm
.macro Zd a,b,c
orr x\a,x\b,x\c
.endm
.macro Zf a,b,i
add x\a,x\b,#\i
.endm
.macro Zg a,b,i
sub x\a,x\b,#\i
.endm
.macro Zm a,b,p,o
stp x\a,x\b,[x\p,#\o]
.endm
.macro Zr a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro Zh a,l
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
.macro t a,p
ldr x\a,[x\p],#8
.endm
.macro I a,b
mov x\a,x\b
.endm
.macro M a,b,c
subs x\a,x\b,x\c
.endm
.macro P a,b,p,o
C6 \a,\b,\p,\o
.endm
.macro R a,b,o
C7 \a,\b,\o
.endm
.macro T a,b,o
C8 \a,\b,\o
.endm
.macro Y a,b,i
subs x\a,x\b,#\i
.endm
.macro a a,o
ldr x\a,[sp,#\o]
.endm
.macro C3 a,e,f,g,i
CA \a,\e,\f
mul x\e,x\e,x\g
C5 \e,\a,\i,\e
.endm
.macro r a,e,f
sub x\a,x\a,x\e
add x\e,x\a,x\e,lsl #\f
.endm
.macro j a,e,f,g,i,k
ldr x\a,[x\e,x\f,lsl #\g]
ldr x\i,[x\k,x\f,lsl #\g]
.endm
.macro D a,e,f
C7 \a,\e,\f
.endm
.macro A a,e
mov x\a,x\e
.endm
.macro C a,e,f
C8 \a,\e,\f
.endm
.macro FK
B 14,26,14
B 15,27,15
C5 0,0,19,8
C5 1,1,19,9
C5 2,2,19,10
C5 3,3,19,11
C5 4,4,19,12
C5 5,5,19,13
C5 6,6,19,14
C5 7,7,19,15
.endm
.macro L a,e
adcs x\a,x\a,x\e
.endm
.macro F a,e,f,g
C6 \a,\e,\f,\g
.endm
.macro E4
ld64b x0,[x17]
CA 0,20,0
CA 1,21,1
CA 2,22,2
CA 3,23,3
CA 4,24,4
CA 5,25,5
CA 6,26,6
CA 7,27,7
ld64b x8,[x16]
.endm
.macro EY
B 9,21,9
B 10,22,10
B 11,23,11
B 12,24,12
B 13,25,13
FK
st64b x0,[x28]
Za 28,28,29
Zf 16,16,64
Zf 17,17,64
.endm
.macro A4
r 0,8,1
r 1,9,1
r 2,10,1
r 3,11,1
r 4,12,1
r 5,13,1
r 6,14,1
r 7,15,1
.endm
.macro AX a,e,f,g,i,j
C3 \a,\e,\f,\g,\i
C3 \a,\j,\f,\g,\i
.endm
.macro K a,e
add x\a,x\a,#\e
.endm
.macro E5
C 19,20,16
C 21,22,32
C 23,24,48
C 25,26,64
C 27,28,80
.endm
.macro Ea
D 27,28,80
D 25,26,64
D 23,24,48
D 21,22,32
D 19,20,16
.endm
.macro V a,e
subs x\a,x\a,#\e
.endm
.macro CN
AX 16,8,29,28,19,9
AX 16,10,29,28,19,11
AX 16,12,29,28,19,13
AX 16,14,29,28,19,15
.endm
.macro s a,e,f,g,i
C6 \a,\e,\a,\f
C6 \g,\i,\g,\f
.endm
.macro Q a,e
add x\a,x\a,x\e
.endm
.macro N a,e
ld64b x\a,[x\e]
.endm
.macro Cq
AX 16,0,29,28,19,1
AX 16,2,29,28,19,3
AX 16,4,29,28,19,5
AX 16,6,29,28,19,7
.endm
.macro O a,e
st64b x\a,[x\e]
.endm
.macro o a,e,f,g
add x\a,x\e,x\f,lsl #\g
.endm
.macro W a,e,f
add x\a,x\e,x\f
.endm
.macro A0 a,e,f
stp x\a,x\e,[sp,#\f]!
.endm
.macro Em
E4
B 8,20,8
EY
N 20,30
E4
B 8,20,8
EY
Zg 30,30,64
N 20,30
K 30,64
.endm
.macro S a,e
cmp x\a,x\e
.endm
.macro FP
sbcs x6,x6,x13
sbcs x7,x7,x14
stp x6,x7,[x8],#16
.endm
.macro E a,e
cbz x\a,\e
.endm
.macro A6 a
sub x\a,x\a,#1
.endm
.macro l a,e,f
ldr x\a,[x\e],#\f
.endm
.macro X a,e
mov x\a,#\e
.endm
.macro q a,e
V \a,1
b.ne \e
.endm
.macro w a,e,f
ldp x\a,x\e,[x\f]
.endm
.macro AK a
add sp,sp,#\a
.endm
.macro x a,e,f
sub x\a,x\e,x\f
.endm
.macro Fm
S 4,3
b.hs .L2X
Zr 6,0,4
adds x6,x6,#1
str x6,[x0,x4,lsl #3]
K 4,1
.endm
.macro Fn
K 20,64
K 21,64
K 22,64
K 23,64
K 24,64
.endm
.macro Am a,e,f,g
ldp x\a,x\e,[x\f],#\g
.endm
.macro Fr
r 8,0,1
r 9,1,1
r 10,2,1
r 11,3,1
r 12,4,1
r 13,5,1
r 14,6,1
r 15,7,1
.endm
.macro EK
Ea
ldp x29,x30,[sp],#112
.endm
.macro EN
Ea
ldp x29,x30,[sp],#96
.endm
.macro Ft
W 21,20,2
W 22,21,2
W 23,22,2
W 24,23,2
W 25,24,2
W 26,25,2
.endm
.macro h a,e
cmp x\a,#\e
.endm
.macro Fw
Zr 6,0,4
V 6,1
str x6,[x0,x4,lsl #3]
K 4,1
.endm
.macro Fx
w 6,7,8
Am 13,14,12,16
L 6,13
L 7,14
stp x6,x7,[x8],#16
.endm
.macro c a
b.hs \a
.endm
.macro i a
b.lo \a
.endm
.macro n a,e
cbnz x\a,\e
.endm
.macro G a,e,f,g
A \a,\e
A \f,\g
.endm
.macro Ap a,e
add x\a,x\e,x\a
.endm
.macro g a
b.ne \a
.endm
.macro Aw a,e
orr x\a,x\a,x\e
.endm
.macro F6
A0 29,30,-96
E5
.endm
.macro GF
sbcs x6,x6,x13
str x6,[x8],#8
A6 5
.endm
.macro U
ret
.endm
.macro A2 a,e,f
lsr x\a,x\e,#\f
.endm
.macro C1 a,e,f,g,i,j,k,m
AX \a,\e,\f,\g,\i,\j
AX \a,\k,\f,\g,\i,\m
.endm
.macro GR
Am 6,7,9,16
stp x6,x7,[x8],#16
.endm
.macro Cz a
sub sp,sp,#\a
.endm
.macro Ga
Am 6,7,9,16
Am 13,14,10,16
FP
.endm
.macro CE a,e
mul x\a,x\e,x\a
.endm
.macro C2 a,e
ldr x\a,[x\e]
.endm
.macro Gu
w 6,7,8
Am 13,14,9,16
FP
.endm
.macro KX
G 8,0,5,3
.endm
.macro CD a
F 28,29,30,\a
.endm
.macro CF
adr x12,2f
.endm
.macro CG
adr x12,3f
.endm
.macro CH
adr x12,1f
.endm
.macro A5
b.le 1f
CH
.endm
.macro CI
b.le 2f
I 13,26
CF
.endm
.macro Gb a,c,e,f,g,i,j,k
adds \a,\a,x\c
adcs \e,\e,x\f
adcs \g,\g,x\i
adcs \j,\j,x\k
.endm
.macro I0 a,c
ccmp x\a,x\c,#0,hs
.endm
.macro I4 a,c
adcs \a,\c,x16
.endm
.macro I8 a,c
adc \a,\c,xzr
.endm
.macro IQ
tst x15,#0x8080808080808080
.endm
.macro IY a
ldr x10,\a,#8
.endm
.macro Ir a,c
add \a,\c,#64
.endm
.macro Iw a,c
lsl x15,\a,x\c
.endm
.macro KC
sub x19,x9,x2
sub x20,x11,x2
sub x21,x14,x2
.endm
.macro Ka
ccmp x11,x2,#0,lo
ccmp x14,x2,#0,lo
.endm
.macro Kc a,c
adcs \a,\c,xzr
.endm
.macro MZ
csel x19,x10,x9,hs
.endm
.macro Mu a,c
ldp x29,x\a,[sp],#\c
.endm
.align 4
.globl _w10_r8_dit_x8_notk_ls64_asm
_w10_r8_dit_x8_notk_ls64_asm:
E 1,.L2N
A0 29,30,-112
E5
G 19,3,20,0
Ft
W 27,26,2
G 30,4,17,1
Cz 64
.L0p:
N 0,20
N 8,24
CD 48
CN
A4
O 0,20
O 8,24
N 0,22
CD 16
Cq
N 8,26
CD 80
CN
A4
O 0,26
N 0,24
A4
O 8,24
O 0,22
N 0,21
CD 0
Cq
N 8,25
CD 64
CN
A4
O 0,21
O 8,25
N 0,23
CD 32
Cq
N 8,27
CD 96
CN
A4
O 0,27
N 0,25
A4
CD 112
Cq
O 0,23
N 0,24
A4
O 0,24
st64b x8,[sp]
N 0,20
N 8,26
CN
A4
O 8,25
ld64b x8,[sp]
O 8,20
st64b x0,[sp]
N 0,22
N 8,23
A4
O 8,22
O 0,26
N 0,21
N 8,27
A4
CD 128
CN
CD 144
Cq
Fr
O 8,23
N 8,25
Fr
O 0,21
O 8,25
ld64b x0,[sp]
N 8,23
A4
O 8,23
O 0,27
Fn
K 25,64
K 26,64
K 27,64
q 17,.L0p
AK 64
EK
.L2N:
U
.addrsig
.p2align 4
.globl _w11_4step_tr8x8_fast_ls64_asm
_w11_4step_tr8x8_fast_ls64_asm:
Cz 288
C 29,30,192
C 19,20,208
C 21,22,224
C 23,24,240
C 25,26,256
C 27,28,272
G 19,4,28,0
G 29,3,16,5
G 17,6,20,1
Ft
W 27,26,2
add x30,sp,#63
and x30,x30,#-64
O 20,30
K 30,64
s 20,0,0,21,1
s 22,2,0,23,3
s 24,4,0,25,5
s 26,6,0,27,7
O 0,30
Em
s 20,0,16,21,1
s 22,2,16,23,3
s 24,4,16,25,5
s 26,6,16,27,7
O 0,30
Em
s 20,0,32,21,1
s 22,2,32,23,3
s 24,4,32,25,5
s 26,6,32,27,7
O 0,30
Em
s 20,0,48,21,1
s 22,2,48,23,3
s 24,4,48,25,5
s 26,6,48,27,7
O 0,30
E4
CE 8,20
EY
N 20,30
E4
CE 8,20
CE 9,21
CE 10,22
CE 11,23
CE 12,24
CE 13,25
FK
O 0,28
D 27,28,272
D 25,26,256
D 23,24,240
D 21,22,224
D 19,20,208
D 29,30,192
AK 288
U
.p2align 4
.globl _w15_r3_dit_x8_ls64_asm
_w15_r3_dit_x8_ls64_asm:
E 1,.L2s
F6
G 19,3,20,0
W 21,20,2
W 22,21,2
F 27,28,4,0
F 29,30,4,16
F 23,24,4,32
F 25,26,4,48
A 17,1
.p2align 4
.L2E:
N 0,21
C1 16,0,28,27,19,1,2,3
C1 16,4,28,27,19,5,6,7
N 8,22
C1 16,8,30,29,19,9,10,11
C1 16,12,30,29,19,13,14,15
A4
C1 16,0,24,23,19,1,2,3
C1 16,4,24,23,19,5,6,7
O 0,22
O 8,21
N 0,20
Ap 8,0
Ap 9,1
Ap 10,2
Ap 11,3
Ap 12,4
Ap 13,5
Ap 14,6
Ap 15,7
O 8,20
N 8,21
C1 16,8,26,25,19,9,10,11
C1 16,12,26,25,19,13,14,15
Q 0,8
Q 1,9
Q 2,10
Q 3,11
Q 4,12
Q 5,13
Q 6,14
Q 7,15
N 8,22
A4
O 8,21
O 0,22
K 20,64
K 21,64
K 22,64
q 17,.L2E
EN
.L2s:
U
.p2align 4
.globl w14_wrap_fold_eac_asm
w14_wrap_fold_eac_asm:
E 0,.La
E 1,.La
E 3,.La
S 2,3
i .La
G 8,0,9,1
A2 5,3,2
E 5,.L0Y
.L0Z:
GR
GR
q 5,.L0Z
.L0Y:
and x5,x3,#3
E 5,.L11
.L0X:
l 6,9,8
str x6,[x8],#8
q 5,.L0X
.L11:
A 10,3
.L0W:
S 10,2
c .L0U
x 11,2,10
S 11,3
csel x11,x3,x11,hi
o 12,1,10,3
A 8,0
X 4,0
A2 5,11,2
adds xzr,xzr,xzr
E 5,.L0S
.L0T:
Fx
Fx
K 4,4
A6 5
n 5,.L0T
.L0S:
and x5,x11,#3
E 5,.L13
.L1H:
C2 6,8
l 13,12,8
L 6,13
str x6,[x8],#8
K 4,1
A6 5
n 5,.L1H
.L13:
b.cc .Lt
.L14:
Fm
b.cs .L14
b .Lt
.L2X:
X 4,0
.L10:
Fm
b.cs .L10
.Lt:
Q 10,11
b .L0W
.L0U:
KX
X 6,-1
.L0V:
l 7,8,8
and x6,x6,x7
q 5,.L0V
cmn x6,#1
g .L12
KX
.L15:
str xzr,[x8],#8
q 5,.L15
.L12:
X 0,0
U
.La:
X 0,-1
U
.p2align 4
.globl w14_wrap_sub_eac_asm
w14_wrap_sub_eac_asm:
E 0,.Lb
E 1,.Lb
E 2,.Lb
E 3,.Lb
G 8,0,9,1
A 10,2
A2 5,3,2
cmp xzr,xzr
E 5,.L1b
.L1c:
Ga
Ga
A6 5
n 5,.L1c
.L1b:
and x5,x3,#3
E 5,.L16
.L1a:
l 6,9,8
l 13,10,8
GF
n 5,.L1a
.L16:
b.cs .Lu
X 4,0
.L17:
S 4,3
c .Lu
Fw
b.cc .L17
.Lu:
KX
X 6,-1
.L18:
l 7,8,8
and x6,x6,x7
q 5,.L18
cmn x6,#1
g .L19
KX
.L1d:
str xzr,[x8],#8
q 5,.L1d
.L19:
X 0,0
U
.Lb:
X 0,-1
U
.p2align 4
.globl w14_cond_sub_mod_asm
w14_cond_sub_mod_asm:
E 0,.L3
E 1,.L3
E 3,.L3
S 2,3
i .L3
G 8,1,5,3
X 6,0
.L0g:
l 7,8,8
Aw 6,7
q 5,.L0g
E 6,.L3
X 15,0
.L1B:
A 4,3
.L0K:
S 4,2
c .L0h
e 6,0,4
n 6,.Lf
K 4,1
b .L0K
.L0h:
A 4,3
.L0I:
E 4,.Lf
A6 4
j 6,0,4,3,7,1
S 6,7
b.hi .Lf
i .L0J
b .L0I
.Lf:
h 15,3
c .L3
G 8,0,9,1
A2 5,3,2
cmp xzr,xzr
E 5,.L1D
.L1E:
Gu
Gu
A6 5
n 5,.L1E
.L1D:
and x5,x3,#3
E 5,.L1F
.L1C:
C2 6,8
l 13,9,8
GF
n 5,.L1C
.L1F:
b.cs .Lq
A 4,3
.L1G:
S 4,2
c .Lq
Fw
b.cc .L1G
.Lq:
K 15,1
b .L1B
.L0J:
A 0,15
U
.L3:
X 0,-1
U
.macro NZ a,b,c,d,e,f,g
lsr x\a,x\b,x\c;lsl x\d,x\e,x\f;orr x\a,x\a,x\d;lsr x\g,x\e,x\c
.endm
.macro Na a,b,c,d,e,f,g
mul x\a,x\b,x\c;umulh x\d,x\b,x\c;adds x\e,x\f,x\a;adc x\g,x\d,xzr
.endm
.macro Nb a,b,c,d
add x\a,x\a,x\b;staddb w\c,[x\a];add x\d,x\d,x\b;staddb w\c,[x\d]
.endm
.macro Nc a,b,c,d,e
mul x\a,x\b,x\c;umulh x\d,x\b,x\c;adds x\e,x\e,x\a;adc x\b,x\d,xzr
.endm
.macro Nd a,b,c,d,e,f,g
msub x\a,x\b,x\c,x\a;smulh x\b,x\d,x\e;madd x\f,x\d,x\g,x\f;msub x\f,x\b,x\c,x\f
.endm
.macro Ne a,b,c,d,e,f
msub x\a,x\b,x\c,x\a;smulh x\b,x\d,x\e;mul x\d,x\d,x\f;msub x\d,x\b,x\c,x\d
.endm
.macro Nf a,b,c,d,e,f
msub x\a,x\b,x\c,x\a;umulh x\b,x\d,x\e;mul x\d,x\d,x\f;msub x\d,x\b,x\c,x\d
.endm
.macro Ng a,b,c,d,e,f,g,h
mov x\a,x\b;mov x\c,x\d;mov x\e,x\f;mov x\g,x\h
.endm
.macro Nh a,b,c,d,e,f,g
msub x\a,x\b,x\c,x\a;smulh x\b,x\d,x\e;mul x\f,x\d,x\g;msub x\f,x\b,x\c,x\f
.endm
.macro Ni a,b,c,d,e
staddb w\a,[x\b];staddb w\a,[x\c];staddb w\a,[x\d];staddb w\a,[x\e]
.endm
.macro Nj a
GM x\a;GM x\a;GM x\a;GM x\a
.endm
.macro Nl a,b,c,d,e,f
mov x\a,x\b;mov x\c,x\d;mov x\e,x\f
.endm
.macro Nm a,b,c,d,e,f,g,h
stp x\a,x\b,[sp,#\c];stp x\d,x\e,[sp,#\f];str x\g,[sp,#\h]
.endm
.macro Nn a,b,c,d,e,f
lsr x\a,x\b,x\c;lsl x\d,x\e,x\f;orr x\a,x\a,x\d
.endm
.macro No a,b,c,d,e,f,g
ldp x\a,x\b,[sp,#\c];ldp x\d,x\e,[sp,#\f];add sp,sp,#\g
.endm
.macro Np a,b,c,d,e,f
adds x\a,x\a,x\b;adcs x\c,x\c,x\d;adcs x\e,x\f,xzr
.endm
.macro Nq a,b,c,d,e,f,g,h
GU x\a,x\b,x\c;GU x\d,x\e,x\f;stp x\a,x\d,[x\g],#\h
.endm
.macro Ns a,b,c,d,e,f
stp x\a,x\b,[sp,#\c];stp x\d,x\e,[sp,#\f]
.endm
.macro Nu a,b,c,d,e,f
ldp x\a,x\b,[sp,#\c];ldp x\d,x\e,[sp,#\f]
.endm
.macro Nv a,b,c,d,e,f,g
ldp x\a,x\b,[x\c,#\d];ldp x\e,x\f,[x\c,#\g]
.endm
.macro Nw a,b,c,d,e,f
ldr x\a,[x\b,x\c,lsl #\d];ldr x\e,[x\f,x\c,lsl #\d]
.endm
.macro Ny a,b,c
stp x\a,x\b,[sp,#\c]!;Ns 19,20,16,21,22,32
.endm
.macro Nz a,b
mov x\a,xzr;mov x\b,xzr
.endm
.macro O0 a,b,c,d
add x\a,x\b,x\c;sub x\d,x\b,x\c
.endm
.macro O1 a,b,c
Nu 23,24,48,21,22,32;ldp x\a,x\b,[sp,#\c]
.endm
.macro O2 a,b,c,d,e
umulh x\a,x\b,x\c;umulh x\d,x\b,x\e
.endm
.macro O3 a,b,c,d,e,f
stp x\a,x\b,[x\c],#\d;str x\e,[x\c],#\f
.endm
.macro O4 a,b,c,d
mov x\a,x\b;mov x\c,x\d
.endm
.macro O6 a,b,c,d,e,f
stp x\a,x\b,[sp,#\c]!;stp x\d,x\e,[sp,#\f]
.endm
.macro O7 a,b,c
O1 19,20,16;ldp x\a,x\b,[sp],#\c
.endm
.macro O8 a,b,c,d,e
mul x\a,x\b,x\c;mul x\d,x\b,x\e
.endm
.macro O9 a,b,c
Ns 23,24,48,25,26,64;stp x\a,x\b,[sp,#\c]
.endm
.macro OA a,b,c
ldp x\a,x\b,[sp,#\c];MN
.endm
.macro OB a,b,c,d
smulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro OC a,b,c,d
umulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro OD a,b,c,d
lsl x\a,x\b,x\c;orr x\d,x\d,x\a
.endm
.macro OE a,b,c
ldr x\a,[sp,#\b];add sp,sp,#\c
.endm
.macro OF a,b
mov x\a,#\b;b .Lc5
.endm
.macro OG a,b
ldr x\a,[sp,#\b]
.endm
.macro OH a,b,c
C8 \a,\b,\c
.endm
.macro OI a,b,c
subs x\a,x\b,#\c
.endm
.macro OJ a,b,c,d
C6 \a,\b,\c,\d
.endm
.macro OK a,b,c
C7 \a,\b,\c
.endm
.macro OL a,b
mov x\a,x\b
.endm
.macro OM a,b,c
umulh x\a,x\b,x\c
.endm
.macro ON a,b,c
lsr x\a,x\b,x\c
.endm
.macro OO a,b,c
sub x\a,x\b,x\c
.endm
.macro OP a
mov x\a,xzr
.endm
.macro OQ a,b,c
mul x\a,x\b,x\c
.endm
.macro OR a,b,c
add x\a,x\b,#\c
.endm
.macro OS a,b
str x\a,[sp,#\b]
.endm
.macro OT a,b,c
add x\a,x\b,x\c
.endm
.macro OU a
stp xzr,xzr,[sp,#\a]
.endm
.macro OV a,b
I8 x\a,x\b
.endm
.macro OW U0,U1
ld64b x\U0,[x\U1]
.endm
.macro OX a,b
Kc x\a,x\b
.endm
.macro OY a,b
C9 \a,\b
.endm
.macro OZ a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro Oa a,b,c
orr x\a,x\b,x\c
.endm
.macro Ob a,b
cmp x\a,x\b
.endm
.macro Oc a,b,c
lsr x\a,x\b,#\c
.endm
.macro Od a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro Oe a,b,c,d
stp x\a,x\b,[x\c],#\d
.endm
.macro Of a,b
cmp x\a,#\b
.endm
.macro Og a,b,c
str x\a,[x\b],#\c
.endm
.macro Oh a,b,c
CA \a,\b,\c
.endm
.macro Oi a
str xzr,[sp,#\a]
.endm
.macro Oj a,b,c
adds x\a,x\b,x\c
.endm
.macro Ok a
I8 x\a,xzr
.endm
.macro N7
OJ 10,11,4,64
OQ 12,7,11
OQ 13,8,10
Oj 12,12,13
OM 13,7,11
OM 14,8,10
adcs x13,x13,x14
OM 14,8,11
OV 14,14
OM 15,7,10
Oj 12,12,15
OQ 15,8,11
adcs x13,x13,x15
OV 14,14
OQ 15,7,10
.endm
.macro N9
Nv 10,11,4,80,13,14,96
O8 12,7,10,15,11
O8 16,7,13,17,14
.endm
.macro NA
Z x19,x4,208,x16
Z x20,x4,224,x16
p x21,x22,x4,240,x16
OJ 9,16,4,32
.endm
.macro NB
Z x20,x4,336,x16
Z x21,x4,352,x16
Z x22,x4,368,x16
p x23,x24,x4,384,x16
.endm
.macro NC
and x10,x7,x9,asr #63
OT 9,9,10
subs x10,x9,x7
MZ
.endm
.macro ND
O2 12,9,10,15,11
O2 16,9,13,17,14
.endm
.macro NE
O2 12,7,10,15,11
O2 16,7,13,17,14
.endm
.macro NF
O2 12,8,10,15,11
O2 16,8,13,17,14
.endm
.macro NG
Z x19,x4,256,x9
Z x20,x4,272,x9
Z x21,x4,288,x9
p x22,x23,x4,304,x9
.endm
.macro NI
O8 12,9,10,15,11
O8 16,9,13,17,14
.endm
.macro NJ
O8 12,8,10,15,11
O8 16,8,13,17,14
.endm
.macro NM
p x19,x20,x4,160,x16
OJ 8,16,4,16
.endm
.macro NN
Oa 17,17,15
Oe 13,17,5,16
.endm
.macro NO
Z x19,x4,176,x8
p x20,x21,x4,192,x8
.endm
.macro NP
Oa 13,13,15
Og 13,5,8
.endm
.macro NQ
O0 1,9,11,3
.endm
.macro NR
OW 0,9
OR 9,9,64
.endm
.macro NT
Zr 10,10,6
.endm
.macro NY
Zr 10,15,6
.endm
.macro Z a,c,e,f=x11
sub x10,x10,\a
ldp x12,x13,[\c,#\e]
OB 14,10,13,12
msub x10,x14,\f,x10
.endm
.macro p a,c,e,f,g=x11
add x10,x10,\g,lsl #1
sub x10,x10,\a
ldp x12,x13,[\e,#\f]
OC 14,10,13,12
msub x10,x14,\g,x10
subs x14,x10,\g
csel \c,x14,x10,hs
.endm
.macro G0 a,c,e,f,g=0
N7
adds \a,\a,x15
adcs \c,\c,x12
adcs \e,\e,x13
.if \g
I8 \f,x14
.else
adc \f,\f,x14
.endif
.endm
.macro G1 a,c,e,f,g
N7
Gb \a,15,\c,12,\e,13,\f,14
I8 \g,\g
.endm
.macro G2 a,c,e,f,g,m
N7
Gb \a,15,\c,12,\e,13,\f,14
Kc \g,\g
I8 \m,\m
.endm
.macro G3 a,c,e,f,g,m,n
N7
Gb \a,15,\c,12,\e,13,\f,14
Kc \g,\g
Kc \m,\m
I8 \n,\n
.endm
.macro G4 a,c,e,f,g,m=0
Nv 10,11,4,80,13,14,96
NI
Gb \a,12,\c,15,\e,16,\f,17
.if \m
I8 \g,xzr
.else
I8 \g,\g
.endif
ND
adds \c,\c,x12
adcs \e,\e,x15
I4 \f,\f
adc \g,\g,x17
.endm
.macro G5 a,c,e,f,g,m,n=0
N9
Gb \a,12,\c,15,\e,16,\f,17
.if \n
I8 \g,xzr
.else
I8 \g,\g
.endif
NE
Gb \c,12,\e,15,\f,16,\g,17
I8 \m,xzr
NJ
Gb \c,12,\e,15,\f,16,\g,17
I8 \m,\m
NF
adds \e,\e,x12
adcs \f,\f,x15
I4 \g,\g
adc \m,\m,x17
.endm
.macro G7 a,c,e,f,g,m,n,o=0
N9
Gb \a,12,\c,15,\e,16,\f,17
Kc \g,\g
Kc \m,\m
.if \o
I8 \n,xzr
.else
I8 \n,\n
.endif
NE
Gb \c,12,\e,15,\f,16,\g,17
Kc \m,\m
I8 \n,\n
NJ
Gb \c,12,\e,15,\f,16,\g,17
Kc \m,\m
I8 \n,\n
NF
Gb \e,12,\f,15,\g,16,\m,17
I8 \n,\n
.endm
.macro G8 a,c,e,f,g,m,n,o=0
Nv 10,11,4,112,13,14,128
NI
Gb \a,12,\c,15,\e,16,\f,17
ND
OJ 10,11,4,144
O8 13,9,10,14,11
adcs \g,\g,x13
adcs \m,\m,x14
.if \o
I8 \n,xzr
.else
I8 \n,\n
.endif
O2 13,9,10,14,11
Gb \c,12,\e,15,\f,16,\g,17
adcs \m,\m,x13
adc \n,\n,x14
.endm
.macro G9 a,c,e,f,g,m,n,o,p=0
Nv 10,11,4,112,12,13,128
OJ 14,15,4,144
OQ 16,7,10
adds \a,\a,x16
OQ 16,7,11
I4 \c,\c
OQ 16,7,12
I4 \e,\e
OQ 16,7,13
I4 \f,\f
OQ 16,7,14
I4 \g,\g
OQ 16,7,15
I4 \m,\m
.if \p
I8 \n,xzr
.else
I8 \n,\n
.endif
OM 16,7,10
adds \c,\c,x16
OM 16,7,11
I4 \e,\e
OM 16,7,12
I4 \f,\f
OM 16,7,13
I4 \g,\g
OM 16,7,14
I4 \m,\m
OM 16,7,15
I4 \n,\n
I8 \o,xzr
OQ 16,8,10
adds \c,\c,x16
OQ 16,8,11
I4 \e,\e
OQ 16,8,12
I4 \f,\f
OQ 16,8,13
I4 \g,\g
OQ 16,8,14
I4 \m,\m
OQ 16,8,15
I4 \n,\n
I8 \o,\o
OM 16,8,10
adds \e,\e,x16
OM 16,8,11
I4 \f,\f
OM 16,8,12
I4 \g,\g
OM 16,8,13
I4 \m,\m
OM 16,8,14
I4 \n,\n
OM 16,8,15
adc \o,\o,x16
.endm
.macro GB a,c,e,f,g,m,n,o
ldr x9,[\a],#8
and x10,\g,x9,asr #63
OT 9,9,10
subs x10,x9,\g
MZ
IY [\c]
p x19,x20,x4,160,\m
IY [\e]
Z x19,x4,176,\n
p x20,x21,x4,192,\n
IY [\f]
Z x19,x4,208,\o
Z x20,x4,224,\o
p x21,x22,x4,240,\o
.endm
.macro GD a,c,e,f,g,m,n=0
ldr x9,[\a],#8
and x10,\m,x9,asr #63
OT 9,9,10
subs x10,x9,\m
MZ
.if \n
OZ 11,4,8
IY [\c]
p x19,x20,x4,160
IY [\e]
Z x19,x4,176,x30
p x20,x21,x4,192,x30
.else
OJ 11,7,4,8
IY [\c]
p x19,x20,x4,160,x11
IY [\e]
Z x19,x4,176,x7
p x20,x21,x4,192,x7
.endif
OJ 11,16,4,24
IY [\f]
Z x19,x4,208,x11
Z x20,x4,224,x11
p x21,x22,x4,240,x11
IY [\g]
Z x19,x4,256,x16
Z x20,x4,272,x16
Z x21,x4,288,x16
p x22,x23,x4,304,x16
.endm
.macro GE a,c,e,f,g,m
OJ 7,16,4,0
ldr x9,[\a],#8
NC
IY [\c]
NM
IY [\e]
NO
IY [\f]
NA
IY [\g]
NG
IY [\m]
Z x19,x4,320,x16
NB
.endm
.macro GG a
OJ 7,16,4,0
Zr 9,2,6
NC
Zr 10,3,6
NM
Zr 10,30,6
NO
OJ 10,15,0,24
NT
NA
NY
NG
OJ 10,15,0,40
NT
Z x19,x4,320,x16
NB
.if \a == 7
OZ 11,4,48
.else
OJ 11,16,4,48
.endif
NY
Z x19,x4,400,x11
Z x20,x4,416,x11
Z x21,x4,432,x11
Z x22,x4,448,x11
Z x23,x4,464,x11
p x24,x25,x4,480,x11
.if \a >= 8
OR 17,4,496
OZ 10,0,56
NT
Z x19,x17,0,x16
Z x20,x17,16,x16
Z x21,x17,32,x16
Z x22,x17,48,x16
Z x23,x17,64,x16
Z x24,x17,80,x16
p x25,x26,x17,96,x16
.endif
.endm
.macro GH a
cbz x14,1f
Iw \a,14
NP
neg x15,x14
lsr x13,\a,x15
b 2f
1:
str \a,[x5],#8
2:
.endm
.macro GI a,c
cbz x14,1f
neg x16,x14
Iw \a,14
Oa 13,13,15
lsr x17,\a,x16
Iw \c,14
NN
lsr x13,\c,x16
b 2f
1:
stp \a,\c,[x5],#16
2:
.endm
.macro GJ a,c,e
cbz x14,1f
neg x16,x14
Iw \a,14
Oa 13,13,15
lsr x17,\a,x16
Iw \c,14
NN
lsr x13,\c,x16
Iw \e,14
NP
lsr x13,\e,x16
b 2f
1:
stp \a,\c,[x5],#16
str \e,[x5],#8
2:
.endm
.macro GK a
and x15,\a,x12
OD 16,15,14,13
OT 14,14,10
Of 14,64
b.lo 3f
Og 13,5,8
Zg 14,14,64
OO 16,10,14
ON 13,15,16
3:
.endm
.macro GL a,c,e,f
smulh x16,\a,\e
mul \a,\a,\c
msub \a,x16,\f,\a
.endm
.macro GM a
ld64b x0,[\a]
O0 8,0,4,12
O0 9,1,5,13
O0 10,2,6,14
O0 11,3,7,15
O0 0,8,10,2
NQ
GL x3,x20,x21,x19
OO 4,0,1
OT 0,0,1
OO 6,2,3
OT 2,2,3
GL x14,x20,x21,x19
O0 8,12,14,10
O0 9,13,15,11
GL x9,x22,x23,x19
GL x11,x24,x29,x19
NQ
OO 5,8,1
OT 1,8,1
OO 7,10,3
OT 3,10,3
st64b x0,[\a]
add \a,\a,#64
.endm
.macro GN a,c
ld64b x8,[\c]
add \c,\c,#64
Oh 16,0,9
OQ 8,0,8
Nh 8,16,19,1,11,9,10
Oh 16,2,13
OQ 10,2,12
Nh 10,16,19,3,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
ld64b x8,[\c]
add \c,\c,#64
Oh 16,4,9
OQ 8,4,8
Nh 8,16,19,5,11,9,10
Oh 16,6,13
OQ 10,6,12
Nh 10,16,19,7,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
.endm
.macro GO a,c
ld64b x8,[\c]
add \c,\c,#64
OB 16,0,9,8
Ne 0,16,19,1,11,10
OB 16,2,13,12
Ne 2,16,19,3,15,14
ld64b x8,[\c]
add \c,\c,#64
OB 16,4,9,8
Ne 4,16,19,5,11,10
OB 16,6,13,12
Ne 6,16,19,7,15,14
st64b x0,[\a]
add \a,\a,#64
.endm
.macro GP
OW 0,24
st64b x0,[x20]
OR 24,24,64
OR 20,20,64
GN x21,x26
GN x22,x27
GO x23,x28
.endm
.macro GQ a,c
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
Oh 16,29,9
madd x0,x29,x8,x0
Nd 0,16,19,30,11,1,10
ldp x29,x30,[\a],#16
Oh 16,29,13
madd x2,x29,x12,x2
Nd 2,16,19,30,15,3,14
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
Oh 16,29,9
madd x4,x29,x8,x4
Nd 4,16,19,30,11,5,10
ldp x29,x30,[\a],#16
Oh 16,29,13
madd x6,x29,x12,x6
Nd 6,16,19,30,15,7,14
.endm
.macro GS
OW 0,21
OR 21,21,64
GQ x22,x26
GQ x23,x27
GQ x24,x28
st64b x0,[x20]
OR 20,20,64
.endm
.macro GT
OW 0,17
OW 8,19
OW 20,29
OC 16,0,20,8
Nf 0,16,28,1,21,9
OC 16,2,22,10
Nf 2,16,28,3,23,11
OC 16,4,24,12
Nf 4,16,28,5,25,13
OC 16,6,26,14
Nf 6,16,28,7,27,15
st64b x0,[x17]
OR 17,17,64
OR 19,19,64
OR 29,29,64
.endm
.macro GU a,c,e
mul x16,\c,\e
smulh \a,\c,\e
OQ 16,16,30
Oh 17,16,19
sub \a,\a,x17
.endm
.macro GV
NR
Ni 10,0,1,2,3
Ni 10,4,5,6,7
.endm
.macro GY
NR
Nb 0,13,10,1
Nb 2,13,10,3
Nb 4,13,10,5
Nb 6,13,10,7
.endm
.macro Gp
Nj 30
Nj 30
Nj 30
.endm
.macro Gq
cbz x1,.Lc2
sub sp,sp,#192
OH 29,30,160
add x29,sp,#160
Ns 27,28,80,19,20,96
Ns 21,22,112,23,24,128
OH 25,26,144
O4 4,2,5,3
OS 5,8
.endm
.macro Gr
OG 9,0
OG 10,8
Ny 29,30,-112
O9 27,28,80
Ng 20,0,21,1,22,2,23,3
.endm
.macro Gt
Nc 11,20,7,12,19
OQ 11,22,8
OM 12,22,8
Oj 7,21,11
OV 8,12
OK 10,11,16
OG 12,32
.endm
.macro Gv
Nc 11,20,0,12,19
Na 11,22,3,12,7,21,8
Oj 19,19,23
adcs x20,x20,x24
.endm
.macro Gw
Nc 11,20,7,12,19
OQ 11,22,8
OM 12,22,8
Oj 7,21,11
OV 8,12
.endm
.macro Gz
Gr
Ng 24,4,25,5,19,6,26,7
O4 27,9,28,10
OI 25,25,8
.endm
.macro J0
Nu 27,28,80,25,26,64
O7 29,30,112
.endm
.macro J1
Ny 29,30,-112
O9 27,28,80
.endm
.macro J2
Na 11,24,9,12,7,23,8
OL 23,16
G5 x19,x20,x21,x22,x23,x24
.endm
.macro J5
NZ 25,21,10,15,22,11,26
OD 15,23,11,26
.endm
.macro J6
NZ 26,21,10,15,22,11,27
OD 15,23,11,27
.endm
.macro J7
NZ 27,21,10,15,22,11,28
OD 15,23,11,28
.endm
.macro J8
Nn 22,23,10,15,24,11
Nn 23,24,10,15,25,11
.endm
.macro J9
Oj 7,21,11
OV 8,12
OL 9,23
Np 19,24,20,25,21,26
.endm
.macro JA
Nj 30
GM x30
GM x30
.endm
.macro JB
GP
GP
GP
GP
GP
GP
.endm
.macro JC
GS
GS
GS
GS
GS
GS
.endm
.macro JD
GT
GT
GT
GT
GT
GT
.endm
.macro JF
OZ 10,4,48
Na 11,26,10,12,7,25,8
.endm
.macro JG
OK 6,7,48
No 4,5,32,2,3,16,80
br x12
.endm
.macro JI
O3 19,20,5,16,21,8
Nl 25,22,26,23,27,24
.endm
.macro JJ
O3 19,20,5,16,21,8
Nl 26,22,27,23,28,24
.endm
.macro JN
Ny 29,30,-64
OH 23,24,48
.endm
.macro JO
O7 29,30,64
.endm
.macro JP
Np 19,26,20,27,21,28
OX 22,10
.endm
.macro JQ
Np 19,27,20,28,21,10
OX 22,11
.endm
.macro JR
Nc 11,20,6,12,19
.endm
.macro JS
NZ 24,21,10,15,22,11,25
.endm
.macro JT
NZ 22,24,10,15,25,11,23
.endm
.macro JU
Na 11,24,9,12,7,23,8
.endm
.macro JV
Nv 0,2,4,0,3,6,16
Nz 23,24
.endm
.macro JW
O3 19,20,5,16,21,8
O4 27,22,28,23
.endm
.macro JY
Oe 19,20,5,16
Nl 24,21,25,22,26,23
.endm
.macro Ja
Gq
OJ 2,3,0,0
OZ 30,0,16
OP 6
.endm
.macro Jb
Nu 11,12,96,13,14,112
Of 9,2
.endm
.macro Jd
Nz 25,26
OP 27
.endm
.macro Je
Nv 28,30,0,0,2,3,16
OJ 6,0,0,32
.endm
.macro Jf
Ns 2,3,16,4,5,32
OH 6,7,48
.endm
.macro Jg
OJ 2,3,0,0
OZ 30,0,16
OU 16
.endm
.macro Jj
Np 19,25,20,26,21,27
.endm
.macro Jk
OJ 2,3,0,16
OZ 0,0,32
OZ 6,4,0
.endm
.macro Jl
Od 0,1,-32
OS 12,16
Of 14,0
.endm
.macro Jm
OD 15,23,11,25
ON 26,23,10
.endm
.macro Jn
Nn 27,23,10,15,24,11
.endm
.macro Jo
Nn 28,23,10,15,24,11
.endm
.macro Jp
Oe 19,20,5,16
O4 23,21,24,22
.endm
.macro Jq
OG 10,8
OO 0,5,10
Oc 0,0,3
.endm
.macro Jr
OE 12,16,32
br x12
.endm
.macro Js
Nz 26,27
OP 28
.endm
.macro Jt
Nl 25,21,26,22,27,23
.endm
.macro Ju
OL 22,23
OL 23,24
OL 24,25
.endm
.macro Jx
Nz 24,25
.endm
.macro Jy
GJ x19,x20,x21
GK x22
.endm
.macro Jz
ldp x9,x14,[sp]
Of 14,0
.endm
.macro M0
Ok 22
G0 x19,x20,x21,x22
.endm
.macro M1
OR 6,6,1
Ob 6,1
.endm
.macro M2
GI x19,x20
GK x21
.endm
.macro M3
OT 0,0,13
OY 10,0
.endm
.macro M4
G1 x19,x20,x21,x22,x16
J2
.endm
.macro M5
GH x19
GK x20
.endm
.macro M7
O6 0,1,-80,12,13,64
.endm
.macro M9
O3 19,20,5,16,21,8
.endm
.macro MB
OY 10,0
OY 10,1
.endm
.macro ME
GE x28,x30,x2,x3,x6,x0
Gw
.endm
.macro MG
Nz 27,28
.endm
.macro MH
Nz 26,27
.endm
.macro MI
Nz 22,23
.endm
.macro MJ
O4 26,21,27,22
.endm
.macro MK
Nz 23,24
.endm
.macro ML
O4 22,24,23,25
.endm
.macro MM
O4 27,21,28,22
.endm
.macro MN
subs x14,x14,x9
.endm
.macro MO
OH 13,14,112
.endm
.macro MQ
OK 9,10,80
.endm
.macro MT
b .L33
.endm
.macro MW
OI 1,1,1
.endm
.macro MX
Iw x21,11
.endm
.macro MY
Og 19,5,8
.endm
.macro Ma
OI 14,14,2048
.endm
.macro Mb
OI 14,14,64
.endm
.macro Mc
OI 14,14,16
.endm
.macro Md
br x12
.endm
.macro Me
Of 14,0
.endm
.macro Mf
Iw x23,11
.endm
.macro Mg
OP 25
.endm
.macro Mh
Oe 19,20,5,16
.endm
.macro Mk
d 0,1,9
.endm
.macro Ml
OK 9,14,0
.endm
.macro Mm
OH 4,5,16
.endm
.macro Mq
OG 10,16
.endm
.macro Mr
Of 9,2
.endm
.macro Mv
Oa 23,23,15
.endm
.macro Mw
Oa 24,24,15
.endm
.macro Mx
Iw x24,11
.endm
.macro My
Oa 26,26,15
.endm
.macro Mz
Oa 21,21,15
.endm
.macro N0
Iw x26,11
.endm
.macro N1
subs x14,x1,x0
.endm
.macro N3
OL 9,0
.endm
.macro N4
ret
.endm
.macro N5
cbz x14,.L9a
.endm
.macro N6
cbz x14,.Lad
.endm
.macro CB a,b
ON \a,\b,10
.endm
.p2align 4
.globl _w11_garner_m4_u128_asm
_w11_garner_m4_u128_asm:
Gq
Nv 25,26,0,0,27,28,16
JV
.p2align 4
.L6:
GB x25,x26,x27,x28,x0,x2,x3,x6
Gv
Ok 21
G0 x19,x20,x21,x22,1
Jp
MW
b.ne .L6
Oe 23,24,5,16
b .L32
.p2align 4
.globl _w11_garner_m5_u128_asm
_w11_garner_m5_u128_asm:
Gq
OJ 27,28,0,0
Jk
OZ 30,4,16
Jx
OP 26
.p2align 4
.L20:
GD x27,x28,x2,x3,x0,x6,1
JR
OQ 11,22,30
OM 12,22,30
J9
M0
G4 x19,x20,x21,x22,x23,1
JY
MW
b.ne .L20
O3 24,25,5,16,26,8
b .L32
.p2align 4
.globl _w11_garner_m6_u192_asm
_w11_garner_m6_u192_asm:
Gq
Je
Jd
.p2align 4
.Ld:
ME
Jj
M0
JU
G5 x19,x20,x21,x22,x23,x24,1
JI
MW
b.ne .Ld
O3 25,26,5,16,27,8
b .L32
.p2align 4
.globl _w11_garner_m7_u192_asm
_w11_garner_m7_u192_asm:
Ja
Js
Oi 16
.p2align 4
.Lc:
GG 7
Gw
Mq
JP
Ok 16
M4
OL 9,25
G8 x19,x20,x21,x22,x23,x24,x25,1
JJ
OS 25,16
M1
A3 .Lc
Mq
Oe 26,27,5,16
Oe 28,10,5,16
b .L32
.p2align 4
.globl _w11_garner_m8_u192_asm
_w11_garner_m8_u192_asm:
Ja
MG
OU 16
Oi 32
.p2align 4
.L0:
GG 8
Gt
JQ
OV 16,12
M4
JF
G9 x19,x20,x21,x22,x23,x24,x25,x26,1
JW
OH 24,25,16
OS 26,32
M1
A3 .L0
OK 10,11,16
OG 12,32
Oe 27,28,5,16
O3 10,11,5,16,12,8
.L32:
Jq
Nu 25,26,144,23,24,128
Nu 21,22,112,19,20,96
No 27,28,80,29,30,160,192
N4
.Lc2:
OP 0
N4
.p2align 4
.globl _w11_garner_crt_gen_asm
_w11_garner_crt_gen_asm:
Zh 1,.Lda
sub sp,sp,#224
OH 29,30,208
add x29,sp,#208
Ns 27,28,192,19,20,128
OH 21,22,144
Nm 23,24,160,25,26,176,5,8
Oc 9,2,6
and x10,x2,#63
mov x11,#64
OO 11,11,10
mov x12,#1
lsl x12,x12,x10
Zg 12,12,1
Ns 9,10,80,11,12,96
OU 112
OP 6
Of 3,5
A3 .Le3
b.eq .Le8
Of 3,7
A3 .Le9
b.eq .Le7
b .Le6
.p2align 4
.Le3:
Nv 26,27,0,0,28,30,16
JV
Mg
.p2align 4
.Ldf:
GB x26,x27,x28,x30,x0,x2,x3,x6
Gv
OX 21,25
M0
MQ
Zh 10,.Le4
Jb
A3 .Lbe
b.eq .Lbc
Jy
CB 23,22
Jx
b .Lc3
.Lbc:
M2
CB 23,21
Iw x22,11
Mv
CB 24,22
Mg
b .Lc3
.Lbe:
M5
CB 23,20
MX
Mv
JS
.Lc3:
MO
.Ld3:
MW
b.ne .Ldf
OH 23,24,16
OS 25,32
OF 9,3
.Le4:
Mr
A3 .Ld6
b.eq .Ld5
M9
OL 23,22
Jx
b .Ld3
.Ld5:
Jp
Mg
b .Ld3
.Ld6:
MY
Nl 23,20,24,21,25,22
b .Ld3
.p2align 4
.Le8:
OJ 28,30,0,0
Jk
OP 24
Jd
.p2align 4
.Ldb:
GD x28,x30,x2,x3,x0,x6
JR
OQ 11,22,7
OM 12,22,7
J9
OX 22,27
Ok 23
G1 x19,x20,x21,x22,x23
G4 x19,x20,x21,x22,x23
MQ
Zh 10,.Leb
Jb
A3 .Lb8
b.eq .Lc7
Jy
CB 24,22
Mf
Mw
CB 25,23
MH
b .Lca
.Lc7:
M2
JS
Jm
OP 27
b .Lca
.Lb8:
M5
CB 24,20
MX
Mw
J5
CB 27,23
.Lca:
MO
.Ld8:
MW
b.ne .Ldb
Ns 24,25,16,26,27,32
OF 9,4
.Leb:
Mr
A3 .Ld0
b.eq .Ld1
M9
O4 24,22,25,23
MH
b .Ld8
.Ld1:
JY
OP 27
b .Ld8
.Ld0:
MY
OL 24,20
Jt
b .Ld8
.p2align 4
.Le9:
Je
OU 32
Jd
.p2align 4
.Ldc:
ME
OK 10,11,32
Jj
OX 22,10
OV 16,11
M4
MQ
Zh 10,.Lea
Jb
A3 .Lc4
b.eq .Lb9
Jy
CB 25,22
Jm
Mx
My
CB 27,24
MI
b .Lbb
.Lb9:
M2
J5
Jn
CB 22,24
OP 23
b .Lbb
.Lc4:
M5
CB 25,20
MX
Oa 25,25,15
J6
CB 22,23
Mx
Oa 22,22,15
CB 23,24
.Lbb:
MO
.Lcd:
OH 22,23,32
MW
b.ne .Ldc
OK 19,20,32
Nm 25,26,16,27,19,32,20,48
OF 9,5
.Lea:
Mr
A3 .Ld7
b.eq .Lcc
JI
MI
b .Lcd
.Lcc:
Mh
Jt
OL 22,24
OP 23
b .Lcd
.Ld7:
MY
OL 25,20
MJ
OL 22,23
OL 23,24
b .Lcd
.p2align 4
.Le7:
Jg
Oi 32
Js
.p2align 4
.Lde:
GG 7
Gt
JP
OX 16,11
OV 17,12
G2 x19,x20,x21,x22,x16,x17
JU
Nl 23,16,24,17,9,25
G7 x19,x20,x21,x22,x23,x24,x25,1
G8 x19,x20,x21,x22,x23,x24,x25
MQ
Zh 10,.Le5
Jb
A3 .Lc6
b.eq .Lc1
Jy
CB 26,22
Mf
My
Jn
NZ 28,24,10,15,25,11,22
MK
b .Lbd
.Lc1:
M2
J6
Jo
JT
OP 24
b .Lbd
.Lc6:
M5
CB 26,20
MX
My
J7
J8
CB 24,25
.Lbd:
MO
.Ld4:
OH 22,23,16
OS 24,32
M1
A3 .Lde
OK 19,20,16
OG 21,32
Ns 26,27,16,28,19,32
OH 20,21,48
OF 9,6
.Le5:
Mr
A3 .Ld9
b.eq .Lce
JJ
OL 22,25
MK
b .Ld4
.Lce:
Mh
MJ
OL 28,23
ML
OP 24
b .Ld4
.Ld9:
MY
OL 26,20
MM
Ju
b .Ld4
.p2align 4
.Le6:
Jg
OU 32
Oi 0
MG
.p2align 4
.Le0:
GG 8
Gw
Nu 10,11,16,12,13,32
OG 14,0
JQ
OX 9,12
OX 16,13
OV 17,14
G3 x19,x20,x21,x22,x9,x16,x17
OZ 10,4,32
Na 11,24,10,12,7,23,8
O4 23,9,24,16
OL 9,17
G7 x19,x20,x21,x22,x23,x24,x9
JF
OL 25,9
G9 x19,x20,x21,x22,x23,x24,x25,x26
MQ
Zh 10,.Le2
Jb
A3 .Lc9
b.eq .Lba
Jy
CB 27,22
Mf
Oa 27,27,15
Jo
CB 21,24
Iw x25,11
Mz
CB 22,25
N0
Oa 22,22,15
CB 23,26
Jx
b .Lb7
.Lba:
M2
J7
CB 21,23
Mx
Mz
JT
N0
Mv
CB 24,26
Mg
b .Lb7
.Lc9:
M5
CB 27,20
MX
Oa 27,27,15
Nn 28,21,10,15,22,11
CB 21,22
Mf
Mz
J8
CB 24,25
N0
Mw
CB 25,26
.Lb7:
MO
.Lcf:
Nm 21,22,16,23,24,32,25,0
M1
A3 .Le0
Nu 19,20,16,21,22,32
OG 23,0
OH 27,28,16
Nm 19,20,32,21,22,48,23,64
OF 9,7
.Le2:
Mr
A3 .Lcb
b.eq .Ld2
JW
Nl 21,24,22,25,23,26
Jx
b .Lcf
.Ld2:
Mh
MM
OL 21,23
ML
OL 24,26
Mg
b .Lcf
.Lcb:
MY
O4 27,20,28,21
OL 21,22
Ju
OL 25,26
b .Lcf
.Lc5:
OK 13,14,112
add x10,sp,#16
.Le1:
t 19,10
GH x19
OI 9,9,1
b.ne .Le1
Zh 14,.Ldd
Og 13,5,8
.Ldd:
Jq
Nu 25,26,176,23,24,160
Nu 21,22,144,19,20,128
No 27,28,192,29,30,208,224
N4
.Lda:
OP 0
N4
.align 4
.globl _w10_r8_s0_fwd_ls64_asm
_w10_r8_s0_fwd_ls64_asm:
Zh 1,.Lc8
JN
Nl 30,0,17,1,19,2
Nv 20,21,3,0,22,23,16
OJ 24,29,3,32
OI 17,17,32
A3 .L4a
.Lb1:
Gp
Gp
JA
GM x30
GM x30
OI 17,17,32
b.hs .Lb1
.L4a:
f 17,17,32
b.eq .Lbf
.Lc0:
GM x30
OI 17,17,1
b.ne .Lc0
.Lbf:
JO
.Lc8:
N4
.align 4
.globl _w10_4ary_zpad_dif2_ls64_asm
_w10_4ary_zpad_dif2_ls64_asm:
Zh 5,.Laa
Gz
A3 .L30
.L8e:
JB
GP
GP
OI 25,25,8
b.hs .L8e
.L30:
f 25,25,8
b.eq .L9d
.La1:
GP
OI 25,25,1
b.ne .La1
.L9d:
J0
.Laa:
N4
.align 4
.globl _w10_4ary_oprun_dit2_ls64_asm
_w10_4ary_oprun_dit2_ls64_asm:
Zh 5,.L72
Gz
A3 .L27
.L5a:
JC
GS
GS
OI 25,25,8
b.hs .L5a
.L27:
f 25,25,8
b.eq .L73
.L70:
GS
OI 25,25,1
b.ne .L70
.L73:
J0
.L72:
N4
.p2align 4
.globl w10_pw_mul_shoup_ls64
w10_pw_mul_shoup_ls64:
Zh 3,.Lb4
J1
OS 3,96
Ng 17,0,19,1,29,2,28,4
Oc 30,3,3
Zh 30,.L58
.p2align 4
.Lb6:
JD
GT
GT
OI 30,30,1
b.ne .Lb6
.L58:
OG 30,96
and x30,x30,#7
Zh 30,.La8
.Lb5:
GT
OI 30,30,1
b.ne .Lb5
.La8:
J0
.Lb4:
N4
.p2align 4
.globl _w10_4ary_pw_loo_asm
_w10_4ary_pw_loo_asm:
ldr x8,[sp]
OG 9,8
Zh 9,.Lb0
Mq
OG 11,24
J1
OS 9,96
Ng 20,0,21,1,22,2,23,3
Ng 24,4,25,5,26,6,27,7
Nl 28,8,19,10,30,11
Oc 29,9,1
Zh 29,.L74
.p2align 4
.Lae:
d 0,1,25
d 2,3,26
d 4,5,27
d 6,7,28
GU x8,x0,x2
GU x9,x1,x3
GU x10,x4,x6
GU x11,x5,x7
Nq 12,8,10,13,9,11,20,16
Nq 12,2,10,13,3,11,21,16
Nq 12,0,10,13,1,11,22,16
Nq 12,8,6,13,9,7,23,16
Nq 12,8,4,13,9,5,24,16
OI 29,29,1
b.ne .Lae
.L74:
OG 9,96
tbz x9,#0,.L77
t 0,25
t 1,26
t 2,27
t 3,28
GU x4,x0,x1
GU x5,x2,x3
GU x6,x4,x5
Og 6,20,8
GU x6,x1,x5
Og 6,21,8
GU x6,x0,x5
Og 6,22,8
GU x6,x4,x3
Og 6,23,8
GU x6,x4,x2
Og 6,24,8
.L77:
J0
.Lb0:
N4
.p2align 4
.globl _w12_b15_apply_r0_128_ls64_asm
_w12_b15_apply_r0_128_ls64_asm:
N1
b.ls .L67
mov w10,w2
N3
OL 12,30
.L51:
Ma
A3 .L3c
.p2align 4
.L93:
.rept 32
GV
.endr
N5
Ma
b.hs .L93
.L3c:
OR 14,14,2048
.L95:
Mb
A3 .L41
.L68:
GV
N5
Mb
b.hs .L68
.L41:
OR 14,14,64
.L87:
t 0,9
OY 10,0
OI 14,14,8
b.ne .L87
.L9a:
Md
.L33:
Of 14,64
b.hs .L51
Mc
A3 .L97
.La7:
Mk
MB
N5
Mc
b.hs .La7
.L97:
ldr x0,[x9]
OY 10,0
Md
.L5e:
Jl
A5
MT
1:
.macro Z1
Jz
b.le 2f
adr x12,2f
.endm
Z1
MT
2:
Jr
.L2d:
Od 0,1,-80
Jf
OS 12,64
Me
A5
MT
1:
Z1
MT
2:
OG 12,64
JG
.L2f:
stp x12,xzr,[sp,#-16]!
OL 17,19
CH
b .L35
1:
OL 17,27
CF
b .L35
2:
OL 17,29
CG
b .L35
3:
OL 17,30
ldp x12,xzr,[sp],#16
.L35:
neg x13,x17
Nw 9,8,17,3,14,11
MN
Nw 0,15,17,3,1,16
Nw 2,23,13,3,3,24
Nw 4,25,13,3,5,26
.L61:
OO 6,1,0
OO 7,3,2
OO 13,5,4
Of 14,16
ccmp x6,#16,#0,eq
ccmp x7,#16,#0,eq
ccmp x13,#16,#0,eq
b.ne .L26
ldp x9,x14,[x9]
ldp x0,x1,[x0]
ldp x2,x3,[x2]
ldp x4,x5,[x4]
OY 10,9
OY 10,14
MB
Ni 10,2,3,4,5
Md
.L26:
Od 0,6,-64
Nm 2,7,16,4,13,32,12,48
Me
A5
MT
1:
Ml
Me
b.le 2f
CF
MT
2:
OK 9,14,16
Me
b.le 3f
CG
MT
3:
OK 9,14,32
Me
b.le 4f
adr x12,4f
MT
4:
OE 12,48,64
Md
.L6d:
Od 2,3,-128
Mm
Ns 6,7,32,8,9,48
OH 11,13,64
Nm 14,15,80,16,17,96,12,112
N3
N1
b.ls 1f
CH
MT
1:
Ml
MN
b.ls 2f
CF
MT
2:
OA 9,14,16
b.ls 3f
CG
MT
3:
OA 9,14,32
b.ls 4f
adr x12,4f
MT
4:
OA 9,14,48
b.ls 5f
adr x12,5f
MT
5:
OA 9,14,64
b.ls 6f
adr x12,6f
MT
6:
OA 9,14,80
b.ls 7f
adr x12,7f
MT
7:
OA 9,14,96
b.ls 8f
adr x12,8f
MT
8:
OE 12,112,128
Md
.L67:
N4
.p2align 4
.globl _w12_b15_apply_shift_128_ls64_asm
_w12_b15_apply_shift_128_ls64_asm:
N1
b.ls .L8f
mov w10,w2
OL 13,3
N3
OL 12,30
.L52:
Ma
A3 .L43
.p2align 4
.L94:
.rept 32
GY
.endr
N6
Ma
b.hs .L94
.L43:
OR 14,14,2048
.L96:
Mb
A3 .L34
.L7f:
GY
N6
Mb
b.hs .L7f
.L34:
OR 14,14,64
.L7d:
t 0,9
M3
OI 14,14,8
b.ne .L7d
.Lad:
Md
.L3f:
Of 14,64
b.hs .L52
Mc
A3 .Lac
.La2:
Mk
M3
OT 1,1,13
OY 10,1
N6
Mc
b.hs .La2
.Lac:
ldr x0,[x9]
M3
Md
.L60:
Jl
A5
b .L3f
1:
Z1
b .L3f
2:
Jr
.L21:
M7
OL 13,24
b .L23
.L22:
M7
OL 13,30
.L23:
Jf
Me
A5
b .L3f
1:
Z1
b .L3f
2:
OK 12,13,64
JG
.L8f:
N4
.p2align 4
.globl _w12_b1_p2_nondiv_asm
_w12_b1_p2_nondiv_asm:
Nv 1,2,0,0,3,4,16
OJ 5,6,0,32
eor x3,x3,x4
eor x3,x3,x5
eor x1,x1,x3
eor x2,x2,x3
eor x6,x6,x3
Oa 1,1,2
Oa 1,1,6
and x0,x1,#1
N4
.macro AG
C8 19,20,16
C8 21,22,32
C8 23,24,48
C8 25,26,64
C8 27,28,80
.endm
.macro AO lbl,tgt
b.le \lbl\()f
adr x12,\lbl\()f
b \tgt
\lbl:
.endm
.macro A1 lbl,tgt
subs x14,x14,x9
b.le \lbl\()f
adr x12,\lbl\()f
b \tgt
\lbl:
.endm
.macro LD64_0 p
ld64b x0,[\p]
.endm
.macro ST64_0 p
st64b x0,[\p]
.endm
.macro SYM_DECL name
.globl \name
\name:
.endm
.macro SYM_END name
.endm
.macro AU
LD64_0 x9
Zf 9,9,64
C9 10,0
C9 10,1
C9 10,2
C9 10,3
C9 10,4
C9 10,5
C9 10,6
C9 10,7
.endm
.macro AT
LD64_0 x9
Zf 9,9,64
Za 0,0,13
C9 10,0
Za 1,1,13
C9 10,1
Za 2,2,13
C9 10,2
Za 3,3,13
C9 10,3
Za 4,4,13
C9 10,4
Za 5,5,13
C9 10,5
Za 6,6,13
C9 10,6
Za 7,7,13
C9 10,7
.endm
.p2align 4
.L1:
cmp x14,#0
b.le .Lh
cmp x14,#64
A3 .Lj
.macro B1
M 14,14,9
.endm
.macro B2
R 27,28,80
R 25,26,64
R 23,24,48
R 21,22,32
R 19,20,16
.endm
.macro B3
Y 14,14,2048
.endm
B3
A3 .Lx
.p2align 4
.LG:
.rept 32
AU
.endr
B3
b.hs .LG
.Lx:
f 14,14,2048
b.eq .Lh
Y 14,14,64
A3 .LI
.LH:
AU
Y 14,14,64
b.hs .LH
.LI:
f 14,14,64
b.eq .Lh
.Lj:
t 0,9
C9 10,0
Y 14,14,8
b.ne .Lj
.Lh:
br x12
.p2align 4
.L2:
cmp x14,#0
b.le .Li
cmp x14,#64
A3 .Lk
B3
A3 .Ly
.p2align 4
.LJ:
.rept 32
AT
.endr
B3
b.hs .LJ
.Ly:
f 14,14,2048
b.eq .Li
Y 14,14,64
A3 .LL
.LK:
AT
Y 14,14,64
b.hs .LK
.LL:
f 14,14,64
b.eq .Li
.Lk:
t 0,9
Za 0,0,13
C9 10,0
Y 14,14,8
b.ne .Lk
.Li:
br x12
.purgem A
.purgem B
.purgem C
.purgem D
.purgem E
.purgem F
.purgem G
.purgem I
.purgem K
.purgem L
.purgem M
.purgem N
.purgem O
.purgem O2
.purgem P
.purgem Q
.purgem R
.purgem S
.purgem T
.purgem U
.purgem V
.purgem W
.purgem X
.purgem Y
.purgem Z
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
.purgem n
.purgem o
.purgem p
.purgem q
.purgem r
.purgem s
.purgem t
.purgem w
.purgem x
.purgem SYM_DECL
.purgem SYM_END
