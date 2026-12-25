.arch armv8.7-a+ls64
.text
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
.macro CI
b.le 2f
I 13,26
CF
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
adc x\a,x\b,xzr
.endm
.macro OW U0,U1
ld64b x\U0,[x\U1]
.endm
.macro OX a,b
adcs x\a,x\b,xzr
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
adc x\a,xzr,xzr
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
csel x19,x10,x9,hs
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
adc \f,x14,xzr
.else
adc \f,\f,x14
.endif
.endm
.macro G1 a,c,e,f,g
N7
adds \a,\a,x15
adcs \c,\c,x12
adcs \e,\e,x13
adcs \f,\f,x14
adc \g,\g,xzr
.endm
.macro G2 a,c,e,f,g,m
N7
adds \a,\a,x15
adcs \c,\c,x12
adcs \e,\e,x13
adcs \f,\f,x14
adcs \g,\g,xzr
adc \m,\m,xzr
.endm
.macro G3 a,c,e,f,g,m,n
N7
adds \a,\a,x15
adcs \c,\c,x12
adcs \e,\e,x13
adcs \f,\f,x14
adcs \g,\g,xzr
adcs \m,\m,xzr
adc \n,\n,xzr
.endm
.macro G4 a,c,e,f,g,m=0
Nv 10,11,4,80,13,14,96
NI
adds \a,\a,x12
adcs \c,\c,x15
adcs \e,\e,x16
adcs \f,\f,x17
.if \m
adc \g,xzr,xzr
.else
adc \g,\g,xzr
.endif
ND
adds \c,\c,x12
adcs \e,\e,x15
adcs \f,\f,x16
adc \g,\g,x17
.endm
.macro G5 a,c,e,f,g,m,n=0
N9
adds \a,\a,x12
adcs \c,\c,x15
adcs \e,\e,x16
adcs \f,\f,x17
.if \n
adc \g,xzr,xzr
.else
adc \g,\g,xzr
.endif
NE
adds \c,\c,x12
adcs \e,\e,x15
adcs \f,\f,x16
adcs \g,\g,x17
adc \m,xzr,xzr
NJ
adds \c,\c,x12
adcs \e,\e,x15
adcs \f,\f,x16
adcs \g,\g,x17
adc \m,\m,xzr
NF
adds \e,\e,x12
adcs \f,\f,x15
adcs \g,\g,x16
adc \m,\m,x17
.endm
.macro G7 a,c,e,f,g,m,n,o=0
N9
adds \a,\a,x12
adcs \c,\c,x15
adcs \e,\e,x16
adcs \f,\f,x17
adcs \g,\g,xzr
adcs \m,\m,xzr
.if \o
adc \n,xzr,xzr
.else
adc \n,\n,xzr
.endif
NE
adds \c,\c,x12
adcs \e,\e,x15
adcs \f,\f,x16
adcs \g,\g,x17
adcs \m,\m,xzr
adc \n,\n,xzr
NJ
adds \c,\c,x12
adcs \e,\e,x15
adcs \f,\f,x16
adcs \g,\g,x17
adcs \m,\m,xzr
adc \n,\n,xzr
NF
adds \e,\e,x12
adcs \f,\f,x15
adcs \g,\g,x16
adcs \m,\m,x17
adc \n,\n,xzr
.endm
.macro G8 a,c,e,f,g,m,n,o=0
Nv 10,11,4,112,13,14,128
NI
adds \a,\a,x12
adcs \c,\c,x15
adcs \e,\e,x16
adcs \f,\f,x17
ND
OJ 10,11,4,144
O8 13,9,10,14,11
adcs \g,\g,x13
adcs \m,\m,x14
.if \o
adc \n,xzr,xzr
.else
adc \n,\n,xzr
.endif
O2 13,9,10,14,11
adds \c,\c,x12
adcs \e,\e,x15
adcs \f,\f,x16
adcs \g,\g,x17
adcs \m,\m,x13
adc \n,\n,x14
.endm
.macro G9 a,c,e,f,g,m,n,o,p=0
Nv 10,11,4,112,12,13,128
OJ 14,15,4,144
OQ 16,7,10
adds \a,\a,x16
OQ 16,7,11
adcs \c,\c,x16
OQ 16,7,12
adcs \e,\e,x16
OQ 16,7,13
adcs \f,\f,x16
OQ 16,7,14
adcs \g,\g,x16
OQ 16,7,15
adcs \m,\m,x16
.if \p
adc \n,xzr,xzr
.else
adc \n,\n,xzr
.endif
OM 16,7,10
adds \c,\c,x16
OM 16,7,11
adcs \e,\e,x16
OM 16,7,12
adcs \f,\f,x16
OM 16,7,13
adcs \g,\g,x16
OM 16,7,14
adcs \m,\m,x16
OM 16,7,15
adcs \n,\n,x16
adc \o,xzr,xzr
OQ 16,8,10
adds \c,\c,x16
OQ 16,8,11
adcs \e,\e,x16
OQ 16,8,12
adcs \f,\f,x16
OQ 16,8,13
adcs \g,\g,x16
OQ 16,8,14
adcs \m,\m,x16
OQ 16,8,15
adcs \n,\n,x16
adc \o,\o,xzr
OM 16,8,10
adds \e,\e,x16
OM 16,8,11
adcs \f,\f,x16
OM 16,8,12
adcs \g,\g,x16
OM 16,8,13
adcs \m,\m,x16
OM 16,8,14
adcs \n,\n,x16
OM 16,8,15
adc \o,\o,x16
.endm
.macro GB a,c,e,f,g,m,n,o
ldr x9,[\a],#8
and x10,\g,x9,asr #63
OT 9,9,10
subs x10,x9,\g
csel x19,x10,x9,hs
ldr x10,[\c],#8
p x19,x20,x4,160,\m
ldr x10,[\e],#8
Z x19,x4,176,\n
p x20,x21,x4,192,\n
ldr x10,[\f],#8
Z x19,x4,208,\o
Z x20,x4,224,\o
p x21,x22,x4,240,\o
.endm
.macro GD a,c,e,f,g,m,n=0
ldr x9,[\a],#8
and x10,\m,x9,asr #63
OT 9,9,10
subs x10,x9,\m
csel x19,x10,x9,hs
.if \n
OZ 11,4,8
ldr x10,[\c],#8
p x19,x20,x4,160
ldr x10,[\e],#8
Z x19,x4,176,x30
p x20,x21,x4,192,x30
.else
OJ 11,7,4,8
ldr x10,[\c],#8
p x19,x20,x4,160,x11
ldr x10,[\e],#8
Z x19,x4,176,x7
p x20,x21,x4,192,x7
.endif
OJ 11,16,4,24
ldr x10,[\f],#8
Z x19,x4,208,x11
Z x20,x4,224,x11
p x21,x22,x4,240,x11
ldr x10,[\g],#8
Z x19,x4,256,x16
Z x20,x4,272,x16
Z x21,x4,288,x16
p x22,x23,x4,304,x16
.endm
.macro GE a,c,e,f,g,m
OJ 7,16,4,0
ldr x9,[\a],#8
NC
ldr x10,[\c],#8
NM
ldr x10,[\e],#8
NO
ldr x10,[\f],#8
NA
ldr x10,[\g],#8
NG
ldr x10,[\m],#8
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
lsl x15,\a,x14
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
lsl x15,\a,x14
Oa 13,13,15
lsr x17,\a,x16
lsl x15,\c,x14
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
lsl x15,\a,x14
Oa 13,13,15
lsr x17,\a,x16
lsl x15,\c,x14
NN
lsr x13,\c,x16
lsl x15,\e,x14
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
lsl x15,x21,x11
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
lsl x15,x23,x11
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
lsl x15,x24,x11
.endm
.macro My
Oa 26,26,15
.endm
.macro Mz
Oa 21,21,15
.endm
.macro N0
lsl x15,x26,x11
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
b.lo .Lc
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
b.lo .L0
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
b.lo .Le3
b.eq .Le8
Of 3,7
b.lo .Le9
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
b.lo .Lbe
b.eq .Lbc
Jy
CB 23,22
Jx
b .Lc3
.Lbc:
M2
CB 23,21
lsl x15,x22,x11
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
b.lo .Ld6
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
b.lo .Lb8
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
b.lo .Ld0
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
b.lo .Lc4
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
b.lo .Ld7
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
b.lo .Lc6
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
b.lo .Lde
OK 19,20,16
OG 21,32
Ns 26,27,16,28,19,32
OH 20,21,48
OF 9,6
.Le5:
Mr
b.lo .Ld9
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
b.lo .Lc9
b.eq .Lba
Jy
CB 27,22
Mf
Oa 27,27,15
Jo
CB 21,24
lsl x15,x25,x11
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
b.lo .Le0
Nu 19,20,16,21,22,32
OG 23,0
OH 27,28,16
Nm 19,20,32,21,22,48,23,64
OF 9,7
.Le2:
Mr
b.lo .Lcb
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
b.lo .L4a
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
b.lo .L30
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
b.lo .L27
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
b.lo .L3c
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
b.lo .L41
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
b.lo .L97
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
b.le 1f
CH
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
b.le 1f
CH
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
b.le 1f
CH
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
b.lo .L43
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
b.lo .L34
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
b.lo .Lac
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
b.le 1f
CH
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
b.le 1f
CH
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
.macro AR lbl,tgt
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
.macro AV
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
b.lo .Lj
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
b.lo .Lx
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
b.lo .LI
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
b.lo .Lk
B3
b.lo .Ly
.p2align 4
.LJ:
.rept 32
AV
.endr
B3
b.hs .LJ
.Ly:
f 14,14,2048
b.eq .Li
Y 14,14,64
b.lo .LL
.LK:
AV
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
.macro AH
LD64_0 x9
ST64_0 x10
stp x7,x6,[x12,#-64]!
Zm 5,4,12,16
Zm 3,2,12,32
Zm 1,0,12,48
Zf 9,9,64
Zf 10,10,64
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_snap_ls64_asm
Zh 0,.Lg
Zh 1,.Lg
Zh 2,.Lg
tbz x2,#0,.Lg
I 10,0
I 9,1
Zf 11,2,1
k 12,0,11
lsr x11,x11,#1
Y 11,11,64
b.lo .LT
.p2align 4
.LS:
.rept 8
AH
.endr
Y 11,11,64
b.hs .LS
.LT:
f 11,11,64
b.eq .Lg
Y 11,11,8
b.lo .LU
.LV:
AH
Y 11,11,8
b.hs .LV
.LU:
f 11,11,8
b.eq .Lg
.LW:
t 0,9
str x0,[x10],#8
str x0,[x12,#-8]!
Y 11,11,1
b.ne .LW
.Lg:
ret
SYM_END _w20_b15_unfold_snap_ls64_asm
.macro A9 a,b,c,d
adds \a,\b,\c
b.mi 1f
sub \a,\a,\d
1:
.endm
.macro W20_UZ12_1S_4
A9 x27,x19,x20,x21
A9 x28,x27,x20,x21
A9 x29,x28,x20,x21
Zr 0,22,19
Zr 1,23,19
B0 0,1
Zr 2,22,27
Zr 3,23,27
ccmp x2,x3,#0,hs
Zr 4,22,28
Zr 5,23,28
ccmp x4,x5,#0,hs
Zr 6,22,29
Zr 7,23,29
ccmp x6,x7,#0,hs
b.hs 9f
adr x12,9f
b .Luz12_1_h4
9:
A9 x19,x29,x20,x21
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_z12_1span_line_asm
Zh 3,.L4
Zh 2,.L4
tbz x2,#0,.L4
B0 0,2
b.hs .L4
B0 1,2
b.hs .L4
.macro Z2
stp x29,x30,[sp,#-96]!
AG
sub x19,x0,x2
I 20,1
.endm
Z2
I 21,2
k 22,4,2
k 23,5,2
I 24,3
mov w10,w6
lsr x26,x24,#5
Zh 26,.Lm
.p2align 4
.Ll:
.rept 8
W20_UZ12_1S_4
.endr
Y 26,26,1
b.ne .Ll
.Lm:
ands x24,x24,#31
b.eq .Ln
.Lz:
e 9,22,19
e 14,23,19
A1 2,.L1
A9 x19,x19,x20,x21
Y 24,24,1
b.ne .Lz
.Ln:
.macro u
Za 0,19,21
R 27,28,80
R 25,26,64
R 23,24,48
R 21,22,32
R 19,20,16
.endm
u
ldp x29,x30,[sp],#96
.L4:
ret
.Luz12_1_h4:
stp x2,x3,[sp,#-64]!
T 4,5,16
T 6,7,32
str x12,[sp,#48]
I 9,0
M 14,1,0
AR 1,.L1
R 9,14,0
A1 2,.L1
R 9,14,16
A1 3,.L1
R 9,14,32
a 12,48
add sp,sp,#64
B1
b.gt .L1
br x12
SYM_END _w20_b15_unfold_z12_1span_line_asm
.macro W20_UZ12_2S_4
A9 x8,x19,x20,x21
A9 x11,x8,x20,x21
A9 x15,x11,x20,x21
Zr 0,23,19
Zr 1,24,19
B0 0,1
Zr 2,25,19
Zr 3,26,19
ccmp x2,x3,#0,hs
Zr 4,23,8
Zr 5,24,8
ccmp x4,x5,#0,hs
Zr 6,25,8
Zr 7,26,8
ccmp x6,x7,#0,hs
Zr 0,23,11
Zr 1,24,11
ccmp x0,x1,#0,hs
Zr 2,25,11
Zr 3,26,11
ccmp x2,x3,#0,hs
Zr 0,23,15
Zr 1,24,15
ccmp x0,x1,#0,hs
Zr 2,25,15
Zr 3,26,15
ccmp x2,x3,#0,hs
b.hs 9f
adr x12,9f
b .Luz12_2_h4
9:
A9 x19,x15,x20,x21
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_z12_2span_line_asm
Zh 3,.L5
Zh 2,.L5
tbz x2,#0,.L5
B0 0,2
b.hs .L5
B0 1,2
b.hs .L5
Z2
I 21,2
I 22,3
P 23,24,4,0
P 25,26,4,16
k 23,23,2
k 24,24,2
k 25,25,2
k 26,26,2
mov w10,w5
lsr x28,x22,#5
Zh 28,.Lp
.p2align 4
.Lo:
.rept 8
W20_UZ12_2S_4
.endr
Y 28,28,1
b.ne .Lo
.Lp:
ands x22,x22,#31
b.eq .Lr
.LA:
e 9,23,19
e 14,24,19
A1 1,.L1
e 9,25,19
e 14,26,19
A1 2,.L1
A9 x19,x19,x20,x21
Y 22,22,1
b.ne .LA
.Lr:
u
ldp x29,x30,[sp],#96
.L5:
ret
.Luz12_2_h4:
stp x8,x11,[sp,#-32]!
T 15,12,16
I 27,19
adr x29,1f
b .L8
1:
a 27,0
adr x29,2f
b .L8
2:
a 27,8
adr x29,3f
b .L8
3:
a 27,16
adr x29,4f
b .L8
4:
R 8,11,0
R 15,12,16
add sp,sp,#32
br x12
.L8:
e 9,23,27
e 14,24,27
A1 1,.L1
e 9,25,27
e 14,26,27
B1
b.le 2f
I 12,29
b .L1
2:
br x29
SYM_END _w20_b15_unfold_z12_2span_line_asm
.macro W20_UZ3_A1_2
A9 x8,x19,x22,x23
A9 x11,x20,x22,x23
A9 x13,x21,x22,x23
Zr 0,24,19
Zr 1,25,19
B0 0,1
Zr 2,24,20
Zr 3,25,20
ccmp x2,x3,#0,hs
Zr 4,24,21
Zr 5,25,21
ccmp x4,x5,#0,hs
Zr 6,24,8
Zr 7,25,8
ccmp x6,x7,#0,hs
Zr 9,24,11
Zr 14,25,11
ccmp x9,x14,#0,hs
Zr 15,24,13
Zr 16,25,13
ccmp x15,x16,#0,hs
b.hs 9f
adr x12,9f
b .Luz3_a1_h2
9:
A9 x19,x8,x22,x23
A9 x20,x11,x22,x23
A9 x21,x13,x22,x23
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_z3_all1_line_asm
Zh 3,.L7
Zh 2,.L7
tbz x2,#0,.L7
B0 1,2
b.hs .L7
P 9,11,0,0
ldr x14,[x0,#16]
B0 9,2
ccmp x11,x2,#0,lo
ccmp x14,x2,#0,lo
b.hs .L7
stp x29,x30,[sp,#-112]!
AG
str x0,[sp,#96]
sub x19,x9,x2
sub x20,x11,x2
sub x21,x14,x2
I 22,1
I 23,2
k 24,4,2
k 25,5,2
P 26,27,6,0
I 28,3
mov w10,w7
Y 28,28,32
b.lo .Lv
.p2align 4
.Ls:
.rept 16
W20_UZ3_A1_2
.endr
Y 28,28,32
b.hs .Ls
.Lv:
f 28,28,32
b.eq .Lw
.LB:
e 9,24,19
e 14,25,19
A1 1,.L1
e 9,24,20
e 14,25,20
B1
CI
b .L2
2:
e 9,24,21
e 14,25,21
B1
b.le 3f
I 13,27
CG
b .L2
3:
.macro v
A9 x19,x19,x22,x23
A9 x20,x20,x22,x23
A9 x21,x21,x22,x23
.endm
v
Y 28,28,1
b.ne .LB
.Lw:
a 0,96
Za 19,19,23
Za 20,20,23
Za 21,21,23
Zm 19,20,0,0
str x21,[x0,#16]
B2
ldp x29,x30,[sp],#112
.L7:
ret
.Luz3_a1_h2:
stp x2,x3,[sp,#-112]!
T 4,5,16
T 6,7,32
T 9,14,48
T 15,16,64
T 8,11,80
T 13,12,96
I 9,0
M 14,1,0
AR 1,.L1
R 9,14,0
B1
CI
b .L2
2:
R 9,14,16
B1
b.le 3f
I 13,27
CG
b .L2
3:
R 9,14,32
A1 4,.L1
R 9,14,48
B1
b.le 5f
I 13,26
adr x12,5f
b .L2
5:
R 9,14,64
B1
b.le 6f
I 13,27
adr x12,6f
b .L2
6:
R 8,11,80
R 13,12,96
add sp,sp,#112
br x12
SYM_END _w20_b15_unfold_z3_all1_line_asm
.macro AD a,b,c,d,e,f,g,h,i
A9 x2,x19,x22,x23
A9 x3,x20,x22,x23
A9 x4,x21,x22,x23
ldr x0,[x8,\a,lsl #3]
ldr x1,[x9,\a,lsl #3]
B0 0,1
ldr x0,[x11,\b,lsl #3]
ldr x1,[x14,\b,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x15,\c,lsl #3]
ldr x1,[x16,\c,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x17,\d,lsl #3]
ldr x1,[x30,\d,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x8,\e,lsl #3]
ldr x1,[x9,\e,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x11,\f,lsl #3]
ldr x1,[x14,\f,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x15,\g,lsl #3]
ldr x1,[x16,\g,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x17,\h,lsl #3]
ldr x1,[x30,\h,lsl #3]
ccmp x0,x1,#0,hs
b.hs 9f
adr x12,9f
b \i
9:
A9 x19,x2,x22,x23
A9 x20,x3,x22,x23
A9 x21,x4,x22,x23
.endm
.macro AA tag
cbz x3,.L\tag\()_ret
cbz x2,.L\tag\()_ret
tbz x2,#0,.L\tag\()_ret
B0 1,2
b.hs .L\tag\()_ret
C6 9,11,0,0
ldr x14,[x0,#16]
B0 9,2
ccmp x11,x2,#0,lo
ccmp x14,x2,#0,lo
b.hs .L\tag\()_ret
stp x29,x30,[sp,#-176]!
AG
str x0,[sp,#96]
add x24,sp,#112
sub x19,x9,x2
sub x20,x11,x2
sub x21,x14,x2
mov x22,x1
mov x23,x2
mov x25,x3
C6 26,27,5,0
mov w10,w6
C6 8,9,4,0
C6 11,14,4,16
C6 15,16,4,32
C6 17,30,4,48
Z0 8,8,2,3
Z0 9,9,2,3
Z0 11,11,2,3
Z0 14,14,2,3
Z0 15,15,2,3
Z0 16,16,2,3
Z0 17,17,2,3
Z0 30,30,2,3
Zm 8,9,24,0
Zm 11,14,24,16
Zm 15,16,24,32
Zm 17,30,24,48
.endm
.macro AB tag
.L\tag\()_done:
ldr x0,[sp,#96]
Za 19,19,23
Za 20,20,23
Za 21,21,23
Zm 19,20,0,0
str x21,[x0,#16]
C7 27,28,80
C7 25,26,64
C7 23,24,48
C7 21,22,32
C7 19,20,16
ldp x29,x30,[sp],#176
.L\tag\()_ret:
ret
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_z3_r0_2s_line_asm
AA uz3r0
Y 25,25,32
b.lo .LD
.p2align 4
.LC:
.rept 16
AD x19,x19,x20,x21,x2,x2,x3,x4,.LQ
.endr
Y 25,25,32
b.hs .LC
.LD:
f 25,25,32
b.eq .Luz3r0_done
.LM:
I 28,19
I 29,20
I 30,21
adr x12,.LN
b .L9
.LN:
v
Y 25,25,1
b.ne .LM
AB uz3r0
.LQ:
.macro y
stp x2,x3,[sp,#-32]!
T 4,12,16
I 28,19
I 29,20
I 30,21
adr x12,1f
.endm
y
b .L9
1:
R 28,29,0
a 30,16
CF
b .L9
2:
.macro H
R 2,3,0
R 4,12,16
add sp,sp,#32
P 8,9,24,0
P 11,14,24,16
P 15,16,24,32
P 17,30,24,48
br x12
.endm
H
.L9:
stp x12,xzr,[sp,#-16]!
P 8,9,24,0
e 9,8,28
ldr x14,[x24,#8]
e 14,14,28
A1 1,.L1
P 8,11,24,16
e 9,8,28
e 14,11,28
A1 2,.L1
P 8,11,24,32
e 9,8,29
e 14,11,29
B1
b.le 3f
I 13,26
CG
b .L2
3:
.macro J
P 8,11,24,48
e 9,8,30
e 14,11,30
ldp x12,xzr,[sp],#16
M 14,14,9
b.le 4f
I 13,27
b .L2
.endm
J
4:
br x12
SYM_END _w20_b15_unfold_z3_r0_2s_line_asm
.p2align 4
SYM_DECL _w20_b15_unfold_z3_r2_2s_line_asm
AA uz3r2
Y 25,25,32
b.lo .LF
.p2align 4
.LE:
.rept 16
AD x19,x20,x21,x21,x2,x3,x4,x4,.LR
.endr
Y 25,25,32
b.hs .LE
.LF:
f 25,25,32
b.eq .Luz3r2_done
.LO:
I 28,19
I 29,20
I 30,21
adr x12,.LP
b .Le
.LP:
v
Y 25,25,1
b.ne .LO
AB uz3r2
.LR:
y
b .Le
1:
R 28,29,0
a 30,16
CF
b .Le
2:
H
.Le:
stp x12,xzr,[sp,#-16]!
P 8,11,24,0
e 9,8,28
e 14,11,28
A1 1,.L1
P 8,11,24,16
e 9,8,29
e 14,11,29
B1
CI
b .L2
2:
P 8,11,24,32
e 9,8,30
e 14,11,30
B1
b.le 3f
I 13,27
CG
b .L2
3:
J
4:
br x12
SYM_END _w20_b15_unfold_z3_r2_2s_line_asm
.purgem LD64_0
.purgem SYM_DECL
.purgem SYM_END
.macro LD64_0 p
ld64b x0,[\p]
.endm
.macro ST64_20 p
st64b x20,[\p]
.endm
.macro SYM_DECL name
.globl \name
\name:
.endm
.macro SYM_END name
.endm
.macro AC
d 12,13,30
Za 19,29,12
add x1,x17,x13,lsr #32
br x1
.endm
.macro AZ a
orr \a,x0,x1
Zd 2,2,3
Zd 4,4,5
Zd 6,6,7
orr \a,\a,x2
Zd 4,4,6
orr \a,\a,x4
.endm
.macro AN p
LD64_0 \p
AZ x15
.endm
.macro W20_ZA p
LD64_0 \p
AZ x0
Zd 15,15,0
.endm
.macro W20_ZPL lc,p,sv=""
.if \lc == 1
ldr x0,[\p,#-8]
Zd 15,15,0
.elseif \lc == 2
ldp x0,x1,[\p,#-16]
Zd 0,0,1
Zd 15,15,0
.elseif \lc >= 3 && \lc <= 7
.ifnb \sv
sub \sv,\p,#64
LD64_0 \sv
.else
sub x28,\p,#64
LD64_0 x28
.endif
.if \lc == 3
Zd 5,5,6
Zd 5,5,7
Zd 15,15,5
.elseif \lc == 4
Zd 4,4,5
Zd 6,6,7
Zd 4,4,6
Zd 15,15,4
.elseif \lc == 5
Zd 3,3,4
Zd 5,5,6
Zd 3,3,5
Zd 3,3,7
Zd 15,15,3
.elseif \lc == 6
Zd 2,2,3
Zd 4,4,5
Zd 6,6,7
Zd 2,2,4
Zd 2,2,6
Zd 15,15,2
.elseif \lc == 7
Zd 1,1,2
Zd 3,3,4
Zd 5,5,6
Zd 1,1,3
Zd 5,5,7
Zd 1,1,5
Zd 15,15,1
.endif
.endif
.endm
.macro W20_ZPR rc,pe,sv=""
.if \rc == 1
ldr x0,[\pe,#64]
Zd 15,15,0
.elseif \rc == 2
ldp x0,x1,[\pe,#64]
Zd 0,0,1
Zd 15,15,0
.elseif \rc >= 3 && \rc <= 7
.ifnb \sv
add \sv,\pe,#64
LD64_0 \sv
.else
add x28,\pe,#64
LD64_0 x28
.endif
.if \rc == 3
Zd 0,0,1
Zd 0,0,2
Zd 15,15,0
.elseif \rc == 4
Zd 0,0,1
Zd 2,2,3
Zd 0,0,2
Zd 15,15,0
.elseif \rc == 5
Zd 0,0,1
Zd 2,2,3
Zd 0,0,2
Zd 0,0,4
Zd 15,15,0
.elseif \rc == 6
Zd 0,0,1
Zd 2,2,3
Zd 4,4,5
Zd 0,0,2
Zd 0,0,4
Zd 15,15,0
.elseif \rc == 7
Zd 0,0,1
Zd 2,2,3
Zd 4,4,5
Zd 0,0,2
Zd 4,4,6
Zd 0,0,4
Zd 15,15,0
.endif
.endif
.endm
.macro W20_ZEL lc,p,sv=""
.if \lc == 1
str x20,[\p,#-8]
.elseif \lc == 2
stp x20,x21,[\p,#-16]
.elseif \lc >= 3 && \lc <= 7
.ifnb \sv
ST64_20 \sv
.else
sub x0,\p,#64
ST64_20 x0
.endif
.elseif \lc == 8
sub x0,\p,#64
ST64_20 x0
.elseif \lc == 9
sub x0,\p,#64
ST64_20 x0
Zg 0,0,64
ST64_20 x0
.endif
.endm
.macro W20_ZER rc,pe,sv=""
.if \rc == 1
str x20,[\pe,#64]
.elseif \rc == 2
stp x20,x21,[\pe,#64]
.elseif \rc >= 3 && \rc <= 7
.ifnb \sv
ST64_20 \sv
.else
add x0,\pe,#64
ST64_20 x0
.endif
.elseif \rc == 8
add x0,\pe,#64
ST64_20 x0
.elseif \rc == 9
add x0,\pe,#64
ST64_20 x0
Zf 0,0,64
ST64_20 x0
.endif
.endm
.macro AY a,b,c
.if \a == 1
ldr \c,[\b]
.else
ldp x0,x1,[\b]
.if \a == 3
ldr x2,[\b,#16]
.elseif \a >= 4
ldp x2,x3,[\b,#16]
.endif
.if \a == 5
ldr x4,[\b,#32]
.elseif \a >= 6
ldp x4,x5,[\b,#32]
.endif
.if \a == 7
ldr x6,[\b,#48]
.elseif \a == 8
ldp x6,x7,[\b,#48]
.endif
.if \a == 8
AZ \c
.else
orr \c,x0,x1
.if \a == 3
orr \c,\c,x2
.elseif \a >= 4
Zd 2,2,3
.if \a >= 6
Zd 4,4,5
.endif
orr \c,\c,x2
.if \a == 5
orr \c,\c,x4
.elseif \a == 6
orr \c,\c,x4
.elseif \a == 7
Zd 4,4,6
orr \c,\c,x4
.endif
.endif
.endif
.endif
.endm
.macro AE a,b,c
.if \c == 1
AY \a,\b,x15
.else
AY \a,\b,x0
Zd 15,15,0
.endif
.endm
.macro W20_SC1 p
bic x0,\p,#63
ST64_20 x0
.endm
.macro W20_SC2 p
bic x0,\p,#63
ST64_20 x0
Zf 0,0,64
ST64_20 x0
.endm
.macro W20_SQ k,p
.if \k == 1
str x20,[\p]
.else
stp x20,x21,[\p]
.endif
.endm
.macro AI r
.if \r == 2
Zf 10,19,704
.elseif \r == 4
Zf 10,19,704
Zf 11,10,704
Zf 12,11,704
.elseif \r == 8
Zf 10,19,704
Zf 11,10,704
Zf 12,11,704
Zf 13,12,704
Zf 14,13,704
Zf 16,14,704
Zf 9,16,704
.endif
.endm
.macro A3 op,a=""
.irp p,x19,x10,x11,x12
.ifb \a
\op \p
.else
\op \a,\p
.endif
.endr
.endm
.macro A5 op,a=""
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
.ifb \a
\op \p
.else
\op \a,\p
.endif
.endr
.endm
.macro C4 r,tag,k,sop,a=""
.Lwz\r\()\tag\()\k:
AI \r
AE \k,x19,1
.if \r >= 2
AE \k,x10,0
.endif
.if \r >= 4
AE \k,x11,0
AE \k,x12,0
.endif
.if \r == 8
.irp p,x13,x14,x16,x9
AE \k,\p,0
.endr
.endif
tst x15,#0x8080808080808080
b.ne .Lwzh\r
.if \r == 1
.ifb \a
\sop x19
.else
\sop \a,x19
.endif
.elseif \r == 2
.ifb \a
\sop x19
\sop x10
.else
\sop \a,x19
\sop \a,x10
.endif
.elseif \r == 4
A3 \sop,\a
.else
A5 \sop,\a
.endif
AC
.endm
.macro C0 r,k
.Lwz\r\()z\k:
AI \r
.if \r == 1
ST64_20 x19
.rept (\k - 1)
Zf 19,19,64
ST64_20 x19
.endr
.elseif \r == 2
ST64_20 x19
ST64_20 x10
.rept (\k - 1)
Zf 19,19,64
Zf 10,10,64
ST64_20 x19
ST64_20 x10
.endr
.elseif \r == 4
A3 ST64_20
.rept (\k - 1)
.irp p,x19,x10,x11,x12
add \p,\p,#64
.endr
A3 ST64_20
.endr
.else
A5 ST64_20
.rept (\k - 1)
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
add \p,\p,#64
.endr
A5 ST64_20
.endr
.endif
AC
.endm
.macro A7 a,b,c,d
.if \a >= \b
add \c,\d,#64
W20_ZA \c
.endif
.endm
.macro A8 a,b,c
.if \a >= \b
ST64_20 \c
.endif
.endm
.macro AT op,rc,nm,sv=""
.if \rc > 0
.if \nm == 1
\op \rc,x19,\sv
.elseif \nm == 2
\op \rc,x10,\sv
.elseif \nm == 3
\op \rc,x11,\sv
.elseif \nm == 4
\op \rc,x12,\sv
.elseif \nm == 5
\op \rc,x13,\sv
.elseif \nm == 6
\op \rc,x14,\sv
.elseif \nm == 7
\op \rc,x16,\sv
.elseif \nm == 8
\op \rc,x9,\sv
.else
\op \rc,x8,\sv
.endif
.endif
.endm
.macro W20_M1 lc,nm,rc
.Lwz1_\lc\()_\nm\()_\rc:
AN x19
.if \nm <= 8
W20_ZPL \lc,x19,x8
.else
W20_ZPL \lc,x19
.endif
A7 \nm,2,x10,x19
A7 \nm,3,x11,x10
A7 \nm,4,x12,x11
A7 \nm,5,x13,x12
A7 \nm,6,x14,x13
A7 \nm,7,x16,x14
A7 \nm,8,x9,x16
A7 \nm,9,x8,x9
.if \nm >= 10
.rept (\nm - 9)
Zf 8,8,64
W20_ZA x8
.endr
.endif
AT W20_ZPR,\rc,\nm,x28
tst x15,#0x8080808080808080
b.ne .Lwzh1
.if \nm <= 8
W20_ZEL \lc,x19,x8
.else
W20_ZEL \lc,x19
.endif
ST64_20 x19
A8 \nm,2,x10
A8 \nm,3,x11
A8 \nm,4,x12
A8 \nm,5,x13
A8 \nm,6,x14
A8 \nm,7,x16
A8 \nm,8,x9
A8 \nm,9,x8
AT W20_ZER,\rc,\nm,x28
.if \nm >= 10
.rept (\nm - 9)
Zg 8,8,64
ST64_20 x8
.endr
.endif
AC
.endm
.macro AQ a,b,c,d,e,f
.if \a >= \b
add \c,\e,#64
add \d,\f,#64
W20_ZA \c
W20_ZA \d
.endif
.endm
.macro AO a,b,c,d
.if \a >= \b
ST64_20 \c
ST64_20 \d
.endif
.endm
.macro AS op,rc,nm,sva="",svb=""
.if \rc > 0
.if \nm == 1
\op \rc,x19,\sva
\op \rc,x10,\svb
.elseif \nm == 2
\op \rc,x11,\sva
\op \rc,x12,\svb
.elseif \nm == 3
\op \rc,x13,\sva
\op \rc,x14,\svb
.else
\op \rc,x16,\sva
\op \rc,x9,\svb
.endif
.endif
.endm
.macro W20_M2 lc,nm,rc
.Lwz2_\lc\()_\nm\()_\rc:
Zf 10,19,704
AN x19
W20_ZA x10
.if \nm <= 3
W20_ZPL \lc,x19,x16
W20_ZPL \lc,x10,x9
.else
W20_ZPL \lc,x19
W20_ZPL \lc,x10
.endif
AQ \nm,2,x11,x12,x19,x10
AQ \nm,3,x13,x14,x11,x12
AQ \nm,4,x16,x9,x13,x14
.if \nm >= 5
.rept (\nm - 4)
Zf 16,16,64
Zf 9,9,64
W20_ZA x16
W20_ZA x9
.endr
.endif
AS W20_ZPR,\rc,\nm,x8,x28
tst x15,#0x8080808080808080
b.ne .Lwzh2
.if \nm <= 3
W20_ZEL \lc,x19,x16
W20_ZEL \lc,x10,x9
.else
W20_ZEL \lc,x19
W20_ZEL \lc,x10
.endif
ST64_20 x19
ST64_20 x10
AO \nm,2,x11,x12
AO \nm,3,x13,x14
AO \nm,4,x16,x9
AS W20_ZER,\rc,\nm,x8,x28
.if \nm >= 5
.rept (\nm - 4)
Zg 16,16,64
Zg 9,9,64
ST64_20 x16
ST64_20 x9
.endr
.endif
AC
.endm
.macro W20_M4 lc,nm,rc
.Lwz4_\lc\()_\nm\()_\rc:
AI 4
AN x19
W20_ZA x10
W20_ZA x11
W20_ZA x12
.if \nm == 1
W20_ZPL \lc,x19,x13
W20_ZPL \lc,x10,x14
W20_ZPL \lc,x11,x16
W20_ZPL \lc,x12,x9
W20_ZPR \rc,x19,x8
W20_ZPR \rc,x10
W20_ZPR \rc,x11
W20_ZPR \rc,x12
.elseif \nm == 2
W20_ZPL \lc,x19,x8
W20_ZPL \lc,x10
W20_ZPL \lc,x11
W20_ZPL \lc,x12
Zf 13,19,64
Zf 14,10,64
Zf 16,11,64
Zf 9,12,64
W20_ZA x13
W20_ZA x14
W20_ZA x16
W20_ZA x9
W20_ZPR \rc,x13
W20_ZPR \rc,x14
W20_ZPR \rc,x16
W20_ZPR \rc,x9
.elseif \nm == 3
A3 W20_ZPL,\lc
Zf 13,19,64
Zf 14,10,64
Zf 16,11,64
Zf 9,12,64
W20_ZA x13
W20_ZA x14
W20_ZA x16
W20_ZA x9
Zf 8,13,64
Zf 14,14,64
Zf 16,16,64
Zf 9,9,64
W20_ZA x8
W20_ZA x14
W20_ZA x16
W20_ZA x9
W20_ZPR \rc,x8
W20_ZPR \rc,x14
W20_ZPR \rc,x16
W20_ZPR \rc,x9
.else
A3 W20_ZPL,\lc
Zf 13,19,64
Zf 14,10,64
Zf 16,11,64
Zf 9,12,64
W20_ZA x13
W20_ZA x14
W20_ZA x16
W20_ZA x9
.rept 2
Zf 13,13,64
Zf 14,14,64
Zf 16,16,64
Zf 9,9,64
W20_ZA x13
W20_ZA x14
W20_ZA x16
W20_ZA x9
.endr
W20_ZPR \rc,x13,x8
W20_ZPR \rc,x14
W20_ZPR \rc,x16
W20_ZPR \rc,x9
.endif
tst x15,#0x8080808080808080
b.ne .Lwzh4
.if \nm == 1
W20_ZEL \lc,x19,x13
W20_ZEL \lc,x10,x14
W20_ZEL \lc,x11,x16
W20_ZEL \lc,x12,x9
A3 ST64_20
W20_ZER \rc,x19,x8
W20_ZER \rc,x10
W20_ZER \rc,x11
W20_ZER \rc,x12
.elseif \nm == 2
W20_ZEL \lc,x19,x8
W20_ZEL \lc,x10
W20_ZEL \lc,x11
W20_ZEL \lc,x12
A3 ST64_20
ST64_20 x13
ST64_20 x14
ST64_20 x16
ST64_20 x9
W20_ZER \rc,x13
W20_ZER \rc,x14
W20_ZER \rc,x16
W20_ZER \rc,x9
.elseif \nm == 3
A3 W20_ZEL,\lc
A3 ST64_20
ST64_20 x13
ST64_20 x8
ST64_20 x14
ST64_20 x16
ST64_20 x9
W20_ZER \rc,x8
W20_ZER \rc,x14
W20_ZER \rc,x16
W20_ZER \rc,x9
Zg 14,14,64
Zg 16,16,64
Zg 9,9,64
ST64_20 x14
ST64_20 x16
ST64_20 x9
.else
A3 W20_ZEL,\lc
A3 ST64_20
ST64_20 x13
ST64_20 x14
ST64_20 x16
ST64_20 x9
W20_ZER \rc,x13,x8
W20_ZER \rc,x14
W20_ZER \rc,x16
W20_ZER \rc,x9
.rept 2
Zg 13,13,64
Zg 14,14,64
Zg 16,16,64
Zg 9,9,64
ST64_20 x13
ST64_20 x14
ST64_20 x16
ST64_20 x9
.endr
.endif
AC
.endm
.macro W20_M8 lc,nm,rc
.Lwz8_\lc\()_\nm\()_\rc:
AI 8
AN x19
.irp p,x10,x11,x12,x13,x14,x16,x9
W20_ZA \p
.endr
A5 W20_ZPL,\lc
.if \nm >= 2
.rept (\nm - 1)
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
add \p,\p,#64
.endr
A5 W20_ZA
.endr
.endif
A5 W20_ZPR,\rc
tst x15,#0x8080808080808080
b.ne .Lwzh8
A5 ST64_20
A5 W20_ZER,\rc
.if \nm >= 2
.rept (\nm - 1)
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
sub \p,\p,#64
.endr
A5 ST64_20
.endr
.endif
A5 W20_ZEL,\lc
AC
.endm
.p2align 4
SYM_DECL w20_scanzero_case_off
cmp x0,#2493
b.hi .Lwzo
adr x1,.Lwzct
ldrsw x0,[x1,x0,lsl #2]
ret
.Lwzo:
mov x0,#0
ret
SYM_END w20_scanzero_case_off
.p2align 2
.Lwzct:
.long .Lwzd - .Lwzb
.macro AF r,tag,k
.long .Lwz\r\()\tag\()\k - .Lwzb
.endm
.irp r,1,2,4,8
.irp k,1,2,3,4,5,6,7,8
AF \r,a,\k
.endr
.endr
.irp r,1,2,4,8
.irp k,1,2
AF \r,q,\k
.endr
.endr
.irp r,1,2,4,8
.irp k,2,3,4,5,6,7,8
AF \r,c,\k
.endr
.endr
.irp k,1,2,3,4,5,6,7,8,9,10,11
AF 1,z,\k
.endr
.irp k,1,2,3,4,5,6
AF 2,z,\k
.endr
.irp r,4,8
.irp k,1,2,3,4
AF \r,z,\k
.endr
.endr
.macro W20_CT r,lc,nm,rc
.long .Lwz\r\()_\lc\()_\nm\()_\rc - .Lwzb
.endm
.macro W20_EC_RC a,b,c
.irp rc,0,1,2,3,4,5,6,7,8,9
W20_CT \a,\b,\c,\rc
.endr
.endm
.macro AJ a,b
.irp lc,0,1,2,3,4,5,6,7,8,9
.irp nm,\b
W20_EC_RC \a,\lc,\nm
.endr
.endr
.endm
AJ 1,"1,2,3,4,5,6,7,8,9,10,11"
AJ 2,"1,2,3,4,5,6"
AJ 4,"1,2,3,4"
AJ 8,"1,2,3"
.p2align 4
SYM_DECL w20_scanzero_b1run_batch
Zh 0,.Lwzz
Zh 1,.Lwzz
Zh 2,.Lwzz
Zh 4,.Lwzz
stp x29,x30,[sp,#-144]!
T 19,20,16
T 21,22,32
T 23,24,48
T 25,26,64
T 27,28,80
stp x4,xzr,[sp,#96]
I 29,0
I 30,1
adr x17,.Lwzb
I 20,3
I 21,3
I 22,3
I 23,3
I 24,3
I 25,3
I 26,3
I 27,3
AC
.Lwzb:
.Lwzd:
a 0,104
B2
ldp x29,x30,[sp],#144
ret
.Lwzz:
mov x0,#0
ret
.irp r,1,2,4,8
.irp k,1,2,3,4,5,6,7,8
C4 \r,a,\k,W20_SC1
.endr
.endr
.irp r,1,2,4,8
.irp k,1,2
C4 \r,q,\k,W20_SQ,\k
.endr
.endr
.irp r,1,2,4,8
.irp k,2,3,4,5,6,7,8
C4 \r,c,\k,W20_SC2
.endr
.endr
.irp k,1,2,3,4,5,6,7,8,9,10,11
C0 1,\k
.endr
.irp k,1,2,3,4,5,6
C0 2,\k
.endr
.irp r,4,8
.irp k,1,2,3,4
C0 \r,\k
.endr
.endr
.macro W20_EZ_RC a,b,c
.irp rc,0,1,2,3,4,5,6,7,8,9
\a \b,\c,\rc
.endr
.endm
.macro AL a,b
.irp lc,0,1,2,3,4,5,6,7,8,9
.irp nm,\b
W20_EZ_RC \a,\lc,\nm
.endr
.endr
.endm
AL W20_M1,"1,2,3,4,5,6,7,8,9,10,11"
AL W20_M2,"1,2,3,4,5,6"
.Lwzh1:
mov x16,#1
b .Lwzhc
.Lwzh2:
mov x16,#2
b .Lwzhc
.Lwzh4:
mov x16,#4
b .Lwzhc
.Lwzh8:
mov x16,#8
.Lwzhc:
ldp x12,x13,[x30,#-16]
mov x0,#704
udiv x1,x12,x0
B 3,1,0
ubfx x4,x13,#0,#16
ubfx x5,x13,#16,#16
R 14,15,96
.Lwzhf:
Za 6,29,3
I 7,4
.Lwzhs:
ldrb w8,[x6,x7]
tbz w8,#7,.Lwzhk
Za 9,3,7
str x9,[x14],#8
Zf 15,15,1
.Lwzhk:
Zf 7,7,1
B0 7,5
b.lt .Lwzhs
bic x7,x4,#63
Zf 8,5,63
bic x8,x8,#63
Za 9,6,7
.Lwzhz:
ST64_20 x9
Zf 9,9,64
Zf 7,7,64
B0 7,8
b.lt .Lwzhz
Zf 3,3,704
Y 16,16,1
b.ne .Lwzhf
T 14,15,96
AC
AL W20_M4,"1,2,3,4"
AL W20_M8,"1,2,3"
SYM_END w20_scanzero_b1run_batch
