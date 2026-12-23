.arch armv8.7-a+ls64
.text
.macro C3 a,e,f,g,i
smulh x\a,x\e,x\f
mul x\e,x\e,x\g
msub x\e,x\a,x\i,x\e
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
ldp x\a,x\e,[sp,#\f]
.endm
.macro A a,e
mov x\a,x\e
.endm
.macro C a,e,f
stp x\a,x\e,[sp,#\f]
.endm
.macro FK
mul x14,x26,x14
mul x15,x27,x15
msub x0,x0,x19,x8
msub x1,x1,x19,x9
msub x2,x2,x19,x10
msub x3,x3,x19,x11
msub x4,x4,x19,x12
msub x5,x5,x19,x13
msub x6,x6,x19,x14
msub x7,x7,x19,x15
.endm
.macro L a,e
adcs x\a,x\a,x\e
.endm
.macro F a,e,f,g
ldp x\a,x\e,[x\f,#\g]
.endm
.macro E4
ld64b x0,[x17]
smulh x0,x20,x0
smulh x1,x21,x1
smulh x2,x22,x2
smulh x3,x23,x3
smulh x4,x24,x4
smulh x5,x25,x5
smulh x6,x26,x6
smulh x7,x27,x7
ld64b x8,[x16]
.endm
.macro EY
mul x9,x21,x9
mul x10,x22,x10
mul x11,x23,x11
mul x12,x24,x12
mul x13,x25,x13
FK
st64b x0,[x28]
add x28,x28,x29
add x16,x16,#64
add x17,x17,#64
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
ldp x\a,x\e,[x\a,#\f]
ldp x\g,x\i,[x\g,#\f]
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
mul x8,x20,x8
EY
N 20,30
E4
mul x8,x20,x8
EY
sub x30,x30,#64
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
ldr x6,[x0,x4,lsl #3]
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
ldr x6,[x0,x4,lsl #3]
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
.align 4
.globl _w10_r8_dit_x8_notk_ls64_asm
.type _w10_r8_dit_x8_notk_ls64_asm,%function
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
F 28,29,30,48
CN
A4
O 0,20
O 8,24
N 0,22
F 28,29,30,16
Cq
N 8,26
F 28,29,30,80
CN
A4
O 0,26
N 0,24
A4
O 8,24
O 0,22
N 0,21
F 28,29,30,0
Cq
N 8,25
F 28,29,30,64
CN
A4
O 0,21
O 8,25
N 0,23
F 28,29,30,32
Cq
N 8,27
F 28,29,30,96
CN
A4
O 0,27
N 0,25
A4
F 28,29,30,112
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
F 28,29,30,128
CN
F 28,29,30,144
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
.size _w10_r8_dit_x8_notk_ls64_asm,.-_w10_r8_dit_x8_notk_ls64_asm
.addrsig
.p2align 4
.globl _w11_4step_tr8x8_fast_ls64_asm
.type _w11_4step_tr8x8_fast_ls64_asm,%function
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
.size _w11_4step_tr8x8_fast_ls64_asm,.-_w11_4step_tr8x8_fast_ls64_asm
.p2align 4
.globl _w15_r3_dit_x8_ls64_asm
.type _w15_r3_dit_x8_ls64_asm,%function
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
.size _w15_r3_dit_x8_ls64_asm,.-_w15_r3_dit_x8_ls64_asm
.p2align 4
.globl w14_wrap_fold_eac_asm
.type w14_wrap_fold_eac_asm,%function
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
.size w14_wrap_fold_eac_asm,.-w14_wrap_fold_eac_asm
.p2align 4
.globl w14_wrap_sub_eac_asm
.type w14_wrap_sub_eac_asm,%function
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
.size w14_wrap_sub_eac_asm,.-w14_wrap_sub_eac_asm
.p2align 4
.globl w14_cond_sub_mod_asm
.type w14_cond_sub_mod_asm,%function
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
ldr x6,[x0,x4,lsl #3]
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
.size w14_cond_sub_mod_asm,.-w14_cond_sub_mod_asm
.macro NZ k0,k1,k2,k3,k4,k5,k6
lsr x\k0,x\k1,x\k2;lsl x\k3,x\k4,x\k5;orr x\k0,x\k0,x\k3;lsr x\k6,x\k4,x\k2
.endm
.macro Na k0,k1,k2,k3,k4,k5,k6
mul x\k0,x\k1,x\k2;umulh x\k3,x\k1,x\k2;adds x\k4,x\k5,x\k0;adc x\k6,x\k3,xzr
.endm
.macro Nb k0,k1,k2,k3
add x\k0,x\k0,x\k1;staddb w\k2,[x\k0];add x\k3,x\k3,x\k1;staddb w\k2,[x\k3]
.endm
.macro Nc k0,k1,k2,k3,k4
mul x\k0,x\k1,x\k2;umulh x\k3,x\k1,x\k2;adds x\k4,x\k4,x\k0;adc x\k1,x\k3,xzr
.endm
.macro Nd k0,k1,k2,k3,k4,k5,k6
msub x\k0,x\k1,x\k2,x\k0;smulh x\k1,x\k3,x\k4;madd x\k5,x\k3,x\k6,x\k5;msub x\k5,x\k1,x\k2,x\k5
.endm
.macro Ne k0,k1,k2,k3,k4,k5
msub x\k0,x\k1,x\k2,x\k0;smulh x\k1,x\k3,x\k4;mul x\k3,x\k3,x\k5;msub x\k3,x\k1,x\k2,x\k3
.endm
.macro Nf k0,k1,k2,k3,k4,k5
msub x\k0,x\k1,x\k2,x\k0;umulh x\k1,x\k3,x\k4;mul x\k3,x\k3,x\k5;msub x\k3,x\k1,x\k2,x\k3
.endm
.macro Ng k0,k1,k2,k3,k4,k5,k6,k7
mov x\k0,x\k1;mov x\k2,x\k3;mov x\k4,x\k5;mov x\k6,x\k7
.endm
.macro Nh k0,k1,k2,k3,k4,k5,k6
msub x\k0,x\k1,x\k2,x\k0;smulh x\k1,x\k3,x\k4;mul x\k5,x\k3,x\k6;msub x\k5,x\k1,x\k2,x\k5
.endm
.macro Ni k0,k1,k2,k3,k4
staddb w\k0,[x\k1];staddb w\k0,[x\k2];staddb w\k0,[x\k3];staddb w\k0,[x\k4]
.endm
.macro Nj k0
GM x\k0;GM x\k0;GM x\k0;GM x\k0
.endm
.macro Nl k0,k1,k2,k3,k4,k5
mov x\k0,x\k1;mov x\k2,x\k3;mov x\k4,x\k5
.endm
.macro Nm k0,k1,k2,k3,k4,k5,k6,k7
stp x\k0,x\k1,[sp,#\k2];stp x\k3,x\k4,[sp,#\k5];str x\k6,[sp,#\k7]
.endm
.macro Nn k0,k1,k2,k3,k4,k5
lsr x\k0,x\k1,x\k2;lsl x\k3,x\k4,x\k5;orr x\k0,x\k0,x\k3
.endm
.macro No k0,k1,k2,k3,k4,k5,k6
ldp x\k0,x\k1,[sp,#\k2];ldp x\k3,x\k4,[sp,#\k5];add sp,sp,#\k6
.endm
.macro Np k0,k1,k2,k3,k4,k5
adds x\k0,x\k0,x\k1;adcs x\k2,x\k2,x\k3;adcs x\k4,x\k5,xzr
.endm
.macro Nq k0,k1,k2,k3,k4,k5,k6,k7
GU x\k0,x\k1,x\k2;GU x\k3,x\k4,x\k5;stp x\k0,x\k3,[x\k6],#\k7
.endm
.macro Ns k0,k1,k2,k3,k4,k5
stp x\k0,x\k1,[sp,#\k2];stp x\k3,x\k4,[sp,#\k5]
.endm
.macro Nu k0,k1,k2,k3,k4,k5
ldp x\k0,x\k1,[sp,#\k2];ldp x\k3,x\k4,[sp,#\k5]
.endm
.macro Nv k0,k1,k2,k3,k4,k5,k6
ldp x\k0,x\k1,[x\k2,#\k3];ldp x\k4,x\k5,[x\k2,#\k6]
.endm
.macro Nw k0,k1,k2,k3,k4,k5
ldr x\k0,[x\k1,x\k2,lsl #\k3];ldr x\k4,[x\k5,x\k2,lsl #\k3]
.endm
.macro Ny k0,k1,k2
stp x\k0,x\k1,[sp,#\k2]!;Ns 19,20,16,21,22,32
.endm
.macro Nz k0,k1
mov x\k0,xzr;mov x\k1,xzr
.endm
.macro O0 k0,k1,k2,k3
add x\k0,x\k1,x\k2;sub x\k3,x\k1,x\k2
.endm
.macro O1 k0,k1,k2
Nu 23,24,48,21,22,32;ldp x\k0,x\k1,[sp,#\k2]
.endm
.macro O2 k0,k1,k2,k3,k4
umulh x\k0,x\k1,x\k2;umulh x\k3,x\k1,x\k4
.endm
.macro O3 k0,k1,k2,k3,k4,k5
stp x\k0,x\k1,[x\k2],#\k3;str x\k4,[x\k2],#\k5
.endm
.macro O4 k0,k1,k2,k3
mov x\k0,x\k1;mov x\k2,x\k3
.endm
.macro O6 k0,k1,k2,k3,k4,k5
stp x\k0,x\k1,[sp,#\k2]!;stp x\k3,x\k4,[sp,#\k5]
.endm
.macro O7 k0,k1,k2
O1 19,20,16;ldp x\k0,x\k1,[sp],#\k2
.endm
.macro O8 k0,k1,k2,k3,k4
mul x\k0,x\k1,x\k2;mul x\k3,x\k1,x\k4
.endm
.macro O9 k0,k1,k2
Ns 23,24,48,25,26,64;stp x\k0,x\k1,[sp,#\k2]
.endm
.macro OA k0,k1,k2
ldp x\k0,x\k1,[sp,#\k2];MN
.endm
.macro OB k0,k1,k2,k3
smulh x\k0,x\k1,x\k2;mul x\k1,x\k1,x\k3
.endm
.macro OC k0,k1,k2,k3
umulh x\k0,x\k1,x\k2;mul x\k1,x\k1,x\k3
.endm
.macro OD k0,k1,k2,k3
lsl x\k0,x\k1,x\k2;orr x\k3,x\k3,x\k0
.endm
.macro OE k0,k1,k2
ldr x\k0,[sp,#\k1];add sp,sp,#\k2
.endm
.macro OF k0,k1
mov x\k0,#\k1;b .Lc5
.endm
.macro OG k0,k1
ldr x\k0,[sp,#\k1]
.endm
.macro OH k0,k1,k2
stp x\k0,x\k1,[sp,#\k2]
.endm
.macro OI k0,k1,k2
subs x\k0,x\k1,#\k2
.endm
.macro OJ k0,k1,k2,k3
ldp x\k0,x\k1,[x\k2,#\k3]
.endm
.macro OK k0,k1,k2
ldp x\k0,x\k1,[sp,#\k2]
.endm
.macro OL k0,k1
mov x\k0,x\k1
.endm
.macro OM k0,k1,k2
umulh x\k0,x\k1,x\k2
.endm
.macro ON k0,k1,k2
lsr x\k0,x\k1,x\k2
.endm
.macro OO k0,k1,k2
sub x\k0,x\k1,x\k2
.endm
.macro OP k0
mov x\k0,xzr
.endm
.macro OQ k0,k1,k2
mul x\k0,x\k1,x\k2
.endm
.macro OR k0,k1,k2
add x\k0,x\k1,#\k2
.endm
.macro OS k0,k1
str x\k0,[sp,#\k1]
.endm
.macro OT k0,k1,k2
add x\k0,x\k1,x\k2
.endm
.macro OU k0
stp xzr,xzr,[sp,#\k0]
.endm
.macro OV k0,k1
adc x\k0,x\k1,xzr
.endm
.macro OW k0,k1
ld64b x\k0,[x\k1]
.endm
.macro OX k0,k1
adcs x\k0,x\k1,xzr
.endm
.macro OY k0,k1
staddb w\k0,[x\k1]
.endm
.macro OZ k0,k1,k2
ldr x\k0,[x\k1,#\k2]
.endm
.macro Oa k0,k1,k2
orr x\k0,x\k1,x\k2
.endm
.macro Ob k0,k1
cmp x\k0,x\k1
.endm
.macro Oc k0,k1,k2
lsr x\k0,x\k1,#\k2
.endm
.macro Od k0,k1,k2
stp x\k0,x\k1,[sp,#\k2]!
.endm
.macro Oe k0,k1,k2,k3
stp x\k0,x\k1,[x\k2],#\k3
.endm
.macro Of k0,k1
cmp x\k0,#\k1
.endm
.macro Og k0,k1,k2
str x\k0,[x\k1],#\k2
.endm
.macro Oh k0,k1,k2
smulh x\k0,x\k1,x\k2
.endm
.macro Oi k0
str xzr,[sp,#\k0]
.endm
.macro Oj k0,k1,k2
adds x\k0,x\k1,x\k2
.endm
.macro Ok k0
adc x\k0,xzr,xzr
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
ldr x10,[x10,x6,lsl #3]
.endm
.macro NY
ldr x10,[x15,x6,lsl #3]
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
ldr x9,[x2,x6,lsl #3]
NC
ldr x10,[x3,x6,lsl #3]
NM
ldr x10,[x30,x6,lsl #3]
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
sub x14,x14,#64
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
ldp x0,x1,[x9],#16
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
.p2align 4
.globl _w11_garner_m4_u128_asm
.type _w11_garner_m4_u128_asm,%function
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
.size _w11_garner_m4_u128_asm,.-_w11_garner_m4_u128_asm
.p2align 4
.globl _w11_garner_m5_u128_asm
.type _w11_garner_m5_u128_asm,%function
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
.size _w11_garner_m5_u128_asm,.-_w11_garner_m5_u128_asm
.p2align 4
.globl _w11_garner_m6_u192_asm
.type _w11_garner_m6_u192_asm,%function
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
.size _w11_garner_m6_u192_asm,.-_w11_garner_m6_u192_asm
.p2align 4
.globl _w11_garner_m7_u192_asm
.type _w11_garner_m7_u192_asm,%function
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
.size _w11_garner_m7_u192_asm,.-_w11_garner_m7_u192_asm
.p2align 4
.globl _w11_garner_m8_u192_asm
.type _w11_garner_m8_u192_asm,%function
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
.size _w11_garner_m8_u192_asm,.-_w11_garner_m8_u192_asm
.p2align 4
.globl _w11_garner_crt_gen_asm
.type _w11_garner_crt_gen_asm,%function
_w11_garner_crt_gen_asm:
cbz x1,.Lda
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
sub x12,x12,#1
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
cbz x10,.Le4
Jb
b.lo .Lbe
b.eq .Lbc
Jy
ON 23,22,10
Jx
b .Lc3
.Lbc:
M2
ON 23,21,10
lsl x15,x22,x11
Mv
ON 24,22,10
Mg
b .Lc3
.Lbe:
M5
ON 23,20,10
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
cbz x10,.Leb
Jb
b.lo .Lb8
b.eq .Lc7
Jy
ON 24,22,10
Mf
Mw
ON 25,23,10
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
ON 24,20,10
MX
Mw
J5
ON 27,23,10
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
cbz x10,.Lea
Jb
b.lo .Lc4
b.eq .Lb9
Jy
ON 25,22,10
Jm
Mx
My
ON 27,24,10
MI
b .Lbb
.Lb9:
M2
J5
Jn
ON 22,24,10
OP 23
b .Lbb
.Lc4:
M5
ON 25,20,10
MX
Oa 25,25,15
J6
ON 22,23,10
Mx
Oa 22,22,15
ON 23,24,10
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
cbz x10,.Le5
Jb
b.lo .Lc6
b.eq .Lc1
Jy
ON 26,22,10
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
ON 26,20,10
MX
My
J7
J8
ON 24,25,10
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
cbz x10,.Le2
Jb
b.lo .Lc9
b.eq .Lba
Jy
ON 27,22,10
Mf
Oa 27,27,15
Jo
ON 21,24,10
lsl x15,x25,x11
Mz
ON 22,25,10
N0
Oa 22,22,15
ON 23,26,10
Jx
b .Lb7
.Lba:
M2
J7
ON 21,23,10
Mx
Mz
JT
N0
Mv
ON 24,26,10
Mg
b .Lb7
.Lc9:
M5
ON 27,20,10
MX
Oa 27,27,15
Nn 28,21,10,15,22,11
ON 21,22,10
Mf
Mz
J8
ON 24,25,10
N0
Mw
ON 25,26,10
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
ldr x19,[x10],#8
GH x19
OI 9,9,1
b.ne .Le1
cbz x14,.Ldd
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
.size _w11_garner_crt_gen_asm,.-_w11_garner_crt_gen_asm
.align 4
.globl _w10_r8_s0_fwd_ls64_asm
.type _w10_r8_s0_fwd_ls64_asm,%function
_w10_r8_s0_fwd_ls64_asm:
cbz x1,.Lc8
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
adds x17,x17,#32
b.eq .Lbf
.Lc0:
GM x30
OI 17,17,1
b.ne .Lc0
.Lbf:
JO
.Lc8:
N4
.size _w10_r8_s0_fwd_ls64_asm,.-_w10_r8_s0_fwd_ls64_asm
.align 4
.globl _w10_4ary_zpad_dif2_ls64_asm
.type _w10_4ary_zpad_dif2_ls64_asm,%function
_w10_4ary_zpad_dif2_ls64_asm:
cbz x5,.Laa
Gz
b.lo .L30
.L8e:
JB
GP
GP
OI 25,25,8
b.hs .L8e
.L30:
adds x25,x25,#8
b.eq .L9d
.La1:
GP
OI 25,25,1
b.ne .La1
.L9d:
J0
.Laa:
N4
.size _w10_4ary_zpad_dif2_ls64_asm,.-_w10_4ary_zpad_dif2_ls64_asm
.align 4
.globl _w10_4ary_oprun_dit2_ls64_asm
.type _w10_4ary_oprun_dit2_ls64_asm,%function
_w10_4ary_oprun_dit2_ls64_asm:
cbz x5,.L72
Gz
b.lo .L27
.L5a:
JC
GS
GS
OI 25,25,8
b.hs .L5a
.L27:
adds x25,x25,#8
b.eq .L73
.L70:
GS
OI 25,25,1
b.ne .L70
.L73:
J0
.L72:
N4
.size _w10_4ary_oprun_dit2_ls64_asm,.-_w10_4ary_oprun_dit2_ls64_asm
.p2align 4
.globl w10_pw_mul_shoup_ls64
.type w10_pw_mul_shoup_ls64,%function
w10_pw_mul_shoup_ls64:
cbz x3,.Lb4
J1
OS 3,96
Ng 17,0,19,1,29,2,28,4
Oc 30,3,3
cbz x30,.L58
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
cbz x30,.La8
.Lb5:
GT
OI 30,30,1
b.ne .Lb5
.La8:
J0
.Lb4:
N4
.size w10_pw_mul_shoup_ls64,.-w10_pw_mul_shoup_ls64
.p2align 4
.globl _w10_4ary_pw_loo_asm
.type _w10_4ary_pw_loo_asm,%function
_w10_4ary_pw_loo_asm:
ldr x8,[sp]
OG 9,8
cbz x9,.Lb0
Mq
OG 11,24
J1
OS 9,96
Ng 20,0,21,1,22,2,23,3
Ng 24,4,25,5,26,6,27,7
Nl 28,8,19,10,30,11
Oc 29,9,1
cbz x29,.L74
.p2align 4
.Lae:
ldp x0,x1,[x25],#16
ldp x2,x3,[x26],#16
ldp x4,x5,[x27],#16
ldp x6,x7,[x28],#16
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
ldr x0,[x25],#8
ldr x1,[x26],#8
ldr x2,[x27],#8
ldr x3,[x28],#8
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
.size _w10_4ary_pw_loo_asm,.-_w10_4ary_pw_loo_asm
.p2align 4
.globl _w12_b15_apply_r0_128_ls64_asm
.type _w12_b15_apply_r0_128_ls64_asm,%function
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
ldr x0,[x9],#8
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
adr x12,1f
MT
1:
Jz
b.le 2f
adr x12,2f
MT
2:
Jr
.L2d:
Od 0,1,-80
Jf
OS 12,64
Me
b.le 1f
adr x12,1f
MT
1:
Jz
b.le 2f
adr x12,2f
MT
2:
OG 12,64
JG
.L2f:
stp x12,xzr,[sp,#-16]!
OL 17,19
adr x12,1f
b .L35
1:
OL 17,27
adr x12,2f
b .L35
2:
OL 17,29
adr x12,3f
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
adr x12,1f
MT
1:
Ml
Me
b.le 2f
adr x12,2f
MT
2:
OK 9,14,16
Me
b.le 3f
adr x12,3f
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
adr x12,1f
MT
1:
Ml
MN
b.ls 2f
adr x12,2f
MT
2:
OA 9,14,16
b.ls 3f
adr x12,3f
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
.size _w12_b15_apply_r0_128_ls64_asm,.-_w12_b15_apply_r0_128_ls64_asm
.p2align 4
.globl _w12_b15_apply_shift_128_ls64_asm
.type _w12_b15_apply_shift_128_ls64_asm,%function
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
ldr x0,[x9],#8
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
adr x12,1f
b .L3f
1:
Jz
b.le 2f
adr x12,2f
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
adr x12,1f
b .L3f
1:
Jz
b.le 2f
adr x12,2f
b .L3f
2:
OK 12,13,64
JG
.L8f:
N4
.size _w12_b15_apply_shift_128_ls64_asm,.-_w12_b15_apply_shift_128_ls64_asm
.p2align 4
.p2align 4
.p2align 4
.p2align 4
.p2align 4
.p2align 4
.p2align 4
.p2align 4
.p2align 4
.p2align 4
.globl _w12_b1_p2_nondiv_asm
.type _w12_b1_p2_nondiv_asm,%function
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
.size _w12_b1_p2_nondiv_asm,.-_w12_b1_p2_nondiv_asm
.macro W20_U_PRO
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
.endm
.macro W20_U_EPI
ldp x19,x20,[sp,#16]
ldp x21,x22,[sp,#32]
ldp x23,x24,[sp,#48]
ldp x25,x26,[sp,#64]
ldp x27,x28,[sp,#80]
.endm
.macro W20_U_APP lbl,tgt
b.le \lbl\()f
adr x12,\lbl\()f
b \tgt
\lbl:
.endm
.macro W20_U_SUB lbl,tgt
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
.type \name,%function
\name:
.endm
.macro SYM_END name
.size \name,.-\name
.endm
.macro W20_R0_8
LD64_0 x9
add x9,x9,#64
staddb w10,[x0]
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
.endm
.macro W20_SH_8
LD64_0 x9
add x9,x9,#64
add x0,x0,x13
staddb w10,[x0]
add x1,x1,x13
staddb w10,[x1]
add x2,x2,x13
staddb w10,[x2]
add x3,x3,x13
staddb w10,[x3]
add x4,x4,x13
staddb w10,[x4]
add x5,x5,x13
staddb w10,[x5]
add x6,x6,x13
staddb w10,[x6]
add x7,x7,x13
staddb w10,[x7]
.endm
.p2align 4
.Lw20_app_r0:
cmp x14,#0
b.le .Lw20_r0_ret
cmp x14,#64
b.lo .Lw20_r0_t1
subs x14,x14,#2048
b.lo .Lw20_r0_c64
.p2align 4
.Lw20_r0_2k:
.rept 32
W20_R0_8
.endr
subs x14,x14,#2048
b.hs .Lw20_r0_2k
.Lw20_r0_c64:
adds x14,x14,#2048
b.eq .Lw20_r0_ret
subs x14,x14,#64
b.lo .Lw20_r0_t0
.Lw20_r0_64:
W20_R0_8
subs x14,x14,#64
b.hs .Lw20_r0_64
.Lw20_r0_t0:
adds x14,x14,#64
b.eq .Lw20_r0_ret
.Lw20_r0_t1:
ldr x0,[x9],#8
staddb w10,[x0]
subs x14,x14,#8
b.ne .Lw20_r0_t1
.Lw20_r0_ret:
br x12
.p2align 4
.Lw20_app_sh:
cmp x14,#0
b.le .Lw20_sh_ret
cmp x14,#64
b.lo .Lw20_sh_t1
subs x14,x14,#2048
b.lo .Lw20_sh_c64
.p2align 4
.Lw20_sh_2k:
.rept 32
W20_SH_8
.endr
subs x14,x14,#2048
b.hs .Lw20_sh_2k
.Lw20_sh_c64:
adds x14,x14,#2048
b.eq .Lw20_sh_ret
subs x14,x14,#64
b.lo .Lw20_sh_t0
.Lw20_sh_64:
W20_SH_8
subs x14,x14,#64
b.hs .Lw20_sh_64
.Lw20_sh_t0:
adds x14,x14,#64
b.eq .Lw20_sh_ret
.Lw20_sh_t1:
ldr x0,[x9],#8
add x0,x0,x13
staddb w10,[x0]
subs x14,x14,#8
b.ne .Lw20_sh_t1
.Lw20_sh_ret:
br x12
.macro W20_USNAP8
LD64_0 x9
ST64_0 x10
stp x7,x6,[x12,#-64]!
stp x5,x4,[x12,#16]
stp x3,x2,[x12,#32]
stp x1,x0,[x12,#48]
add x9,x9,#64
add x10,x10,#64
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_snap_ls64_asm
cbz x0,.Lusn_ret
cbz x1,.Lusn_ret
cbz x2,.Lusn_ret
tbz x2,#0,.Lusn_ret
mov x10,x0
mov x9,x1
add x11,x2,#1
add x12,x0,x11,lsl #3
lsr x11,x11,#1
subs x11,x11,#64
b.lo .Lusn_c8
.p2align 4
.Lusn_64:
.rept 8
W20_USNAP8
.endr
subs x11,x11,#64
b.hs .Lusn_64
.Lusn_c8:
adds x11,x11,#64
b.eq .Lusn_ret
subs x11,x11,#8
b.lo .Lusn_t1
.Lusn_8:
W20_USNAP8
subs x11,x11,#8
b.hs .Lusn_8
.Lusn_t1:
adds x11,x11,#8
b.eq .Lusn_ret
.Lusn_1:
ldr x0,[x9],#8
str x0,[x10],#8
str x0,[x12,#-8]!
subs x11,x11,#1
b.ne .Lusn_1
.Lusn_ret:
ret
SYM_END _w20_b15_unfold_snap_ls64_asm
.macro WUJ dst,src,stp,pp
adds \dst,\src,\stp
b.mi 1f
sub \dst,\dst,\pp
1:
.endm
.macro W20_UZ12_1S_4
WUJ x27,x19,x20,x21
WUJ x28,x27,x20,x21
WUJ x29,x28,x20,x21
ldr x0,[x22,x19,lsl #3]
ldr x1,[x23,x19,lsl #3]
cmp x0,x1
ldr x2,[x22,x27,lsl #3]
ldr x3,[x23,x27,lsl #3]
ccmp x2,x3,#0,hs
ldr x4,[x22,x28,lsl #3]
ldr x5,[x23,x28,lsl #3]
ccmp x4,x5,#0,hs
ldr x6,[x22,x29,lsl #3]
ldr x7,[x23,x29,lsl #3]
ccmp x6,x7,#0,hs
b.hs 9f
adr x12,9f
b .Luz12_1_h4
9:
WUJ x19,x29,x20,x21
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_z12_1span_line_asm
cbz x3,.Luz12_1_ret0
cbz x2,.Luz12_1_ret0
tbz x2,#0,.Luz12_1_ret0
cmp x0,x2
b.hs .Luz12_1_ret0
cmp x1,x2
b.hs .Luz12_1_ret0
stp x29,x30,[sp,#-96]!
W20_U_PRO
sub x19,x0,x2
mov x20,x1
mov x21,x2
add x22,x4,x2,lsl #3
add x23,x5,x2,lsl #3
mov x24,x3
mov w10,w6
lsr x26,x24,#5
cbz x26,.Luz12_1_tchk
.p2align 4
.Luz12_1_lp32:
.rept 8
W20_UZ12_1S_4
.endr
subs x26,x26,#1
b.ne .Luz12_1_lp32
.Luz12_1_tchk:
ands x24,x24,#31
b.eq .Luz12_1_done
.Luz12_1_lp1:
ldr x9,[x22,x19,lsl #3]
ldr x14,[x23,x19,lsl #3]
W20_U_SUB 2,.Lw20_app_r0
WUJ x19,x19,x20,x21
subs x24,x24,#1
b.ne .Luz12_1_lp1
.Luz12_1_done:
add x0,x19,x21
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
.Luz12_1_ret0:
ret
.Luz12_1_h4:
stp x2,x3,[sp,#-64]!
stp x4,x5,[sp,#16]
stp x6,x7,[sp,#32]
str x12,[sp,#48]
mov x9,x0
subs x14,x1,x0
W20_U_APP 1,.Lw20_app_r0
ldp x9,x14,[sp,#0]
W20_U_SUB 2,.Lw20_app_r0
ldp x9,x14,[sp,#16]
W20_U_SUB 3,.Lw20_app_r0
ldp x9,x14,[sp,#32]
ldr x12,[sp,#48]
add sp,sp,#64
subs x14,x14,x9
b.gt .Lw20_app_r0
br x12
SYM_END _w20_b15_unfold_z12_1span_line_asm
.macro W20_UZ12_2S_4
WUJ x8,x19,x20,x21
WUJ x11,x8,x20,x21
WUJ x15,x11,x20,x21
ldr x0,[x23,x19,lsl #3]
ldr x1,[x24,x19,lsl #3]
cmp x0,x1
ldr x2,[x25,x19,lsl #3]
ldr x3,[x26,x19,lsl #3]
ccmp x2,x3,#0,hs
ldr x4,[x23,x8,lsl #3]
ldr x5,[x24,x8,lsl #3]
ccmp x4,x5,#0,hs
ldr x6,[x25,x8,lsl #3]
ldr x7,[x26,x8,lsl #3]
ccmp x6,x7,#0,hs
ldr x0,[x23,x11,lsl #3]
ldr x1,[x24,x11,lsl #3]
ccmp x0,x1,#0,hs
ldr x2,[x25,x11,lsl #3]
ldr x3,[x26,x11,lsl #3]
ccmp x2,x3,#0,hs
ldr x0,[x23,x15,lsl #3]
ldr x1,[x24,x15,lsl #3]
ccmp x0,x1,#0,hs
ldr x2,[x25,x15,lsl #3]
ldr x3,[x26,x15,lsl #3]
ccmp x2,x3,#0,hs
b.hs 9f
adr x12,9f
b .Luz12_2_h4
9:
WUJ x19,x15,x20,x21
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_z12_2span_line_asm
cbz x3,.Luz12_2_ret0
cbz x2,.Luz12_2_ret0
tbz x2,#0,.Luz12_2_ret0
cmp x0,x2
b.hs .Luz12_2_ret0
cmp x1,x2
b.hs .Luz12_2_ret0
stp x29,x30,[sp,#-96]!
W20_U_PRO
sub x19,x0,x2
mov x20,x1
mov x21,x2
mov x22,x3
ldp x23,x24,[x4,#0]
ldp x25,x26,[x4,#16]
add x23,x23,x2,lsl #3
add x24,x24,x2,lsl #3
add x25,x25,x2,lsl #3
add x26,x26,x2,lsl #3
mov w10,w5
lsr x28,x22,#5
cbz x28,.Luz12_2_tchk
.p2align 4
.Luz12_2_lp32:
.rept 8
W20_UZ12_2S_4
.endr
subs x28,x28,#1
b.ne .Luz12_2_lp32
.Luz12_2_tchk:
ands x22,x22,#31
b.eq .Luz12_2_done
.Luz12_2_lp1:
ldr x9,[x23,x19,lsl #3]
ldr x14,[x24,x19,lsl #3]
W20_U_SUB 1,.Lw20_app_r0
ldr x9,[x25,x19,lsl #3]
ldr x14,[x26,x19,lsl #3]
W20_U_SUB 2,.Lw20_app_r0
WUJ x19,x19,x20,x21
subs x22,x22,#1
b.ne .Luz12_2_lp1
.Luz12_2_done:
add x0,x19,x21
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
.Luz12_2_ret0:
ret
.Luz12_2_h4:
stp x8,x11,[sp,#-32]!
stp x15,x12,[sp,#16]
mov x27,x19
adr x29,1f
b .Luz12_2_one
1:
ldr x27,[sp,#0]
adr x29,2f
b .Luz12_2_one
2:
ldr x27,[sp,#8]
adr x29,3f
b .Luz12_2_one
3:
ldr x27,[sp,#16]
adr x29,4f
b .Luz12_2_one
4:
ldp x8,x11,[sp,#0]
ldp x15,x12,[sp,#16]
add sp,sp,#32
br x12
.Luz12_2_one:
ldr x9,[x23,x27,lsl #3]
ldr x14,[x24,x27,lsl #3]
W20_U_SUB 1,.Lw20_app_r0
ldr x9,[x25,x27,lsl #3]
ldr x14,[x26,x27,lsl #3]
subs x14,x14,x9
b.le 2f
mov x12,x29
b .Lw20_app_r0
2:
br x29
SYM_END _w20_b15_unfold_z12_2span_line_asm
.macro W20_UZ3_A1_2
WUJ x8,x19,x22,x23
WUJ x11,x20,x22,x23
WUJ x13,x21,x22,x23
ldr x0,[x24,x19,lsl #3]
ldr x1,[x25,x19,lsl #3]
cmp x0,x1
ldr x2,[x24,x20,lsl #3]
ldr x3,[x25,x20,lsl #3]
ccmp x2,x3,#0,hs
ldr x4,[x24,x21,lsl #3]
ldr x5,[x25,x21,lsl #3]
ccmp x4,x5,#0,hs
ldr x6,[x24,x8,lsl #3]
ldr x7,[x25,x8,lsl #3]
ccmp x6,x7,#0,hs
ldr x9,[x24,x11,lsl #3]
ldr x14,[x25,x11,lsl #3]
ccmp x9,x14,#0,hs
ldr x15,[x24,x13,lsl #3]
ldr x16,[x25,x13,lsl #3]
ccmp x15,x16,#0,hs
b.hs 9f
adr x12,9f
b .Luz3_a1_h2
9:
WUJ x19,x8,x22,x23
WUJ x20,x11,x22,x23
WUJ x21,x13,x22,x23
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_z3_all1_line_asm
cbz x3,.Luz3_a1_ret
cbz x2,.Luz3_a1_ret
tbz x2,#0,.Luz3_a1_ret
cmp x1,x2
b.hs .Luz3_a1_ret
ldp x9,x11,[x0,#0]
ldr x14,[x0,#16]
cmp x9,x2
ccmp x11,x2,#0,lo
ccmp x14,x2,#0,lo
b.hs .Luz3_a1_ret
stp x29,x30,[sp,#-112]!
W20_U_PRO
str x0,[sp,#96]
sub x19,x9,x2
sub x20,x11,x2
sub x21,x14,x2
mov x22,x1
mov x23,x2
add x24,x4,x2,lsl #3
add x25,x5,x2,lsl #3
ldp x26,x27,[x6,#0]
mov x28,x3
mov w10,w7
subs x28,x28,#32
b.lo .Luz3_a1_tchk
.p2align 4
.Luz3_a1_lp32:
.rept 16
W20_UZ3_A1_2
.endr
subs x28,x28,#32
b.hs .Luz3_a1_lp32
.Luz3_a1_tchk:
adds x28,x28,#32
b.eq .Luz3_a1_done
.Luz3_a1_lp1:
ldr x9,[x24,x19,lsl #3]
ldr x14,[x25,x19,lsl #3]
W20_U_SUB 1,.Lw20_app_r0
ldr x9,[x24,x20,lsl #3]
ldr x14,[x25,x20,lsl #3]
subs x14,x14,x9
b.le 2f
mov x13,x26
adr x12,2f
b .Lw20_app_sh
2:
ldr x9,[x24,x21,lsl #3]
ldr x14,[x25,x21,lsl #3]
subs x14,x14,x9
b.le 3f
mov x13,x27
adr x12,3f
b .Lw20_app_sh
3:
WUJ x19,x19,x22,x23
WUJ x20,x20,x22,x23
WUJ x21,x21,x22,x23
subs x28,x28,#1
b.ne .Luz3_a1_lp1
.Luz3_a1_done:
ldr x0,[sp,#96]
add x19,x19,x23
add x20,x20,x23
add x21,x21,x23
stp x19,x20,[x0,#0]
str x21,[x0,#16]
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#112
.Luz3_a1_ret:
ret
.Luz3_a1_h2:
stp x2,x3,[sp,#-112]!
stp x4,x5,[sp,#16]
stp x6,x7,[sp,#32]
stp x9,x14,[sp,#48]
stp x15,x16,[sp,#64]
stp x8,x11,[sp,#80]
stp x13,x12,[sp,#96]
mov x9,x0
subs x14,x1,x0
W20_U_APP 1,.Lw20_app_r0
ldp x9,x14,[sp,#0]
subs x14,x14,x9
b.le 2f
mov x13,x26
adr x12,2f
b .Lw20_app_sh
2:
ldp x9,x14,[sp,#16]
subs x14,x14,x9
b.le 3f
mov x13,x27
adr x12,3f
b .Lw20_app_sh
3:
ldp x9,x14,[sp,#32]
W20_U_SUB 4,.Lw20_app_r0
ldp x9,x14,[sp,#48]
subs x14,x14,x9
b.le 5f
mov x13,x26
adr x12,5f
b .Lw20_app_sh
5:
ldp x9,x14,[sp,#64]
subs x14,x14,x9
b.le 6f
mov x13,x27
adr x12,6f
b .Lw20_app_sh
6:
ldp x8,x11,[sp,#80]
ldp x13,x12,[sp,#96]
add sp,sp,#112
br x12
SYM_END _w20_b15_unfold_z3_all1_line_asm
.macro W20_UZ3_2S_BLK r1s0,r1s1,r1s2,r1s3,r2s0,r2s1,r2s2,r2s3,hlab
WUJ x2,x19,x22,x23
WUJ x3,x20,x22,x23
WUJ x4,x21,x22,x23
ldr x0,[x8,\r1s0,lsl #3]
ldr x1,[x9,\r1s0,lsl #3]
cmp x0,x1
ldr x0,[x11,\r1s1,lsl #3]
ldr x1,[x14,\r1s1,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x15,\r1s2,lsl #3]
ldr x1,[x16,\r1s2,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x17,\r1s3,lsl #3]
ldr x1,[x30,\r1s3,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x8,\r2s0,lsl #3]
ldr x1,[x9,\r2s0,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x11,\r2s1,lsl #3]
ldr x1,[x14,\r2s1,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x15,\r2s2,lsl #3]
ldr x1,[x16,\r2s2,lsl #3]
ccmp x0,x1,#0,hs
ldr x0,[x17,\r2s3,lsl #3]
ldr x1,[x30,\r2s3,lsl #3]
ccmp x0,x1,#0,hs
b.hs 9f
adr x12,9f
b \hlab
9:
WUJ x19,x2,x22,x23
WUJ x20,x3,x22,x23
WUJ x21,x4,x22,x23
.endm
.macro W20_UZ3_2S_PROLOG tag
cbz x3,.L\tag\()_ret
cbz x2,.L\tag\()_ret
tbz x2,#0,.L\tag\()_ret
cmp x1,x2
b.hs .L\tag\()_ret
ldp x9,x11,[x0,#0]
ldr x14,[x0,#16]
cmp x9,x2
ccmp x11,x2,#0,lo
ccmp x14,x2,#0,lo
b.hs .L\tag\()_ret
stp x29,x30,[sp,#-176]!
W20_U_PRO
str x0,[sp,#96]
add x24,sp,#112
sub x19,x9,x2
sub x20,x11,x2
sub x21,x14,x2
mov x22,x1
mov x23,x2
mov x25,x3
ldp x26,x27,[x5,#0]
mov w10,w6
ldp x8,x9,[x4,#0]
ldp x11,x14,[x4,#16]
ldp x15,x16,[x4,#32]
ldp x17,x30,[x4,#48]
add x8,x8,x2,lsl #3
add x9,x9,x2,lsl #3
add x11,x11,x2,lsl #3
add x14,x14,x2,lsl #3
add x15,x15,x2,lsl #3
add x16,x16,x2,lsl #3
add x17,x17,x2,lsl #3
add x30,x30,x2,lsl #3
stp x8,x9,[x24,#0]
stp x11,x14,[x24,#16]
stp x15,x16,[x24,#32]
stp x17,x30,[x24,#48]
.endm
.macro W20_UZ3_2S_EPILOG tag
.L\tag\()_done:
ldr x0,[sp,#96]
add x19,x19,x23
add x20,x20,x23
add x21,x21,x23
stp x19,x20,[x0,#0]
str x21,[x0,#16]
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#176
.L\tag\()_ret:
ret
.endm
.p2align 4
SYM_DECL _w20_b15_unfold_z3_r0_2s_line_asm
W20_UZ3_2S_PROLOG uz3r0
subs x25,x25,#32
b.lo .Luz3r0_tchk
.p2align 4
.Luz3r0_lp32:
.rept 16
W20_UZ3_2S_BLK x19,x19,x20,x21,x2,x2,x3,x4,.Luz3r0_h2
.endr
subs x25,x25,#32
b.hs .Luz3r0_lp32
.Luz3r0_tchk:
adds x25,x25,#32
b.eq .Luz3r0_done
.Luz3r0_lp1:
mov x28,x19
mov x29,x20
mov x30,x21
adr x12,.Luz3r0_t1n
b .Luz3r0_apply1
.Luz3r0_t1n:
WUJ x19,x19,x22,x23
WUJ x20,x20,x22,x23
WUJ x21,x21,x22,x23
subs x25,x25,#1
b.ne .Luz3r0_lp1
W20_UZ3_2S_EPILOG uz3r0
.Luz3r0_h2:
stp x2,x3,[sp,#-32]!
stp x4,x12,[sp,#16]
mov x28,x19
mov x29,x20
mov x30,x21
adr x12,1f
b .Luz3r0_apply1
1:
ldp x28,x29,[sp,#0]
ldr x30,[sp,#16]
adr x12,2f
b .Luz3r0_apply1
2:
ldp x2,x3,[sp,#0]
ldp x4,x12,[sp,#16]
add sp,sp,#32
ldp x8,x9,[x24,#0]
ldp x11,x14,[x24,#16]
ldp x15,x16,[x24,#32]
ldp x17,x30,[x24,#48]
br x12
.Luz3r0_apply1:
stp x12,xzr,[sp,#-16]!
ldp x8,x9,[x24,#0]
ldr x9,[x8,x28,lsl #3]
ldr x14,[x24,#8]
ldr x14,[x14,x28,lsl #3]
W20_U_SUB 1,.Lw20_app_r0
ldp x8,x11,[x24,#16]
ldr x9,[x8,x28,lsl #3]
ldr x14,[x11,x28,lsl #3]
W20_U_SUB 2,.Lw20_app_r0
ldp x8,x11,[x24,#32]
ldr x9,[x8,x29,lsl #3]
ldr x14,[x11,x29,lsl #3]
subs x14,x14,x9
b.le 3f
mov x13,x26
adr x12,3f
b .Lw20_app_sh
3:
ldp x8,x11,[x24,#48]
ldr x9,[x8,x30,lsl #3]
ldr x14,[x11,x30,lsl #3]
ldp x12,xzr,[sp],#16
subs x14,x14,x9
b.le 4f
mov x13,x27
b .Lw20_app_sh
4:
br x12
SYM_END _w20_b15_unfold_z3_r0_2s_line_asm
.p2align 4
SYM_DECL _w20_b15_unfold_z3_r2_2s_line_asm
W20_UZ3_2S_PROLOG uz3r2
subs x25,x25,#32
b.lo .Luz3r2_tchk
.p2align 4
.Luz3r2_lp32:
.rept 16
W20_UZ3_2S_BLK x19,x20,x21,x21,x2,x3,x4,x4,.Luz3r2_h2
.endr
subs x25,x25,#32
b.hs .Luz3r2_lp32
.Luz3r2_tchk:
adds x25,x25,#32
b.eq .Luz3r2_done
.Luz3r2_lp1:
mov x28,x19
mov x29,x20
mov x30,x21
adr x12,.Luz3r2_t1n
b .Luz3r2_apply1
.Luz3r2_t1n:
WUJ x19,x19,x22,x23
WUJ x20,x20,x22,x23
WUJ x21,x21,x22,x23
subs x25,x25,#1
b.ne .Luz3r2_lp1
W20_UZ3_2S_EPILOG uz3r2
.Luz3r2_h2:
stp x2,x3,[sp,#-32]!
stp x4,x12,[sp,#16]
mov x28,x19
mov x29,x20
mov x30,x21
adr x12,1f
b .Luz3r2_apply1
1:
ldp x28,x29,[sp,#0]
ldr x30,[sp,#16]
adr x12,2f
b .Luz3r2_apply1
2:
ldp x2,x3,[sp,#0]
ldp x4,x12,[sp,#16]
add sp,sp,#32
ldp x8,x9,[x24,#0]
ldp x11,x14,[x24,#16]
ldp x15,x16,[x24,#32]
ldp x17,x30,[x24,#48]
br x12
.Luz3r2_apply1:
stp x12,xzr,[sp,#-16]!
ldp x8,x11,[x24,#0]
ldr x9,[x8,x28,lsl #3]
ldr x14,[x11,x28,lsl #3]
W20_U_SUB 1,.Lw20_app_r0
ldp x8,x11,[x24,#16]
ldr x9,[x8,x29,lsl #3]
ldr x14,[x11,x29,lsl #3]
subs x14,x14,x9
b.le 2f
mov x13,x26
adr x12,2f
b .Lw20_app_sh
2:
ldp x8,x11,[x24,#32]
ldr x9,[x8,x30,lsl #3]
ldr x14,[x11,x30,lsl #3]
subs x14,x14,x9
b.le 3f
mov x13,x27
adr x12,3f
b .Lw20_app_sh
3:
ldp x8,x11,[x24,#48]
ldr x9,[x8,x30,lsl #3]
ldr x14,[x11,x30,lsl #3]
ldp x12,xzr,[sp],#16
subs x14,x14,x9
b.le 4f
mov x13,x27
b .Lw20_app_sh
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
.type \name,%function
\name:
.endm
.macro SYM_END name
.size \name,.-\name
.endm
.macro W20_ZN
ldp x12,x13,[x30],#16
add x19,x29,x12
add x1,x17,x13,lsr #32
br x1
.endm
.macro W20_ZO dst
orr \dst,x0,x1
orr x2,x2,x3
orr x4,x4,x5
orr x6,x6,x7
orr \dst,\dst,x2
orr x4,x4,x6
orr \dst,\dst,x4
.endm
.macro W20_ZF p
LD64_0 \p
W20_ZO x15
.endm
.macro W20_ZA p
LD64_0 \p
W20_ZO x0
orr x15,x15,x0
.endm
.macro W20_ZPL lc,p,sv=""
.if \lc == 1
ldr x0,[\p,#-8]
orr x15,x15,x0
.elseif \lc == 2
ldp x0,x1,[\p,#-16]
orr x0,x0,x1
orr x15,x15,x0
.elseif \lc >= 3 && \lc <= 7
.ifnb \sv
sub \sv,\p,#64
LD64_0 \sv
.else
sub x28,\p,#64
LD64_0 x28
.endif
.if \lc == 3
orr x5,x5,x6
orr x5,x5,x7
orr x15,x15,x5
.elseif \lc == 4
orr x4,x4,x5
orr x6,x6,x7
orr x4,x4,x6
orr x15,x15,x4
.elseif \lc == 5
orr x3,x3,x4
orr x5,x5,x6
orr x3,x3,x5
orr x3,x3,x7
orr x15,x15,x3
.elseif \lc == 6
orr x2,x2,x3
orr x4,x4,x5
orr x6,x6,x7
orr x2,x2,x4
orr x2,x2,x6
orr x15,x15,x2
.elseif \lc == 7
orr x1,x1,x2
orr x3,x3,x4
orr x5,x5,x6
orr x1,x1,x3
orr x5,x5,x7
orr x1,x1,x5
orr x15,x15,x1
.endif
.endif
.endm
.macro W20_ZPR rc,pe,sv=""
.if \rc == 1
ldr x0,[\pe,#64]
orr x15,x15,x0
.elseif \rc == 2
ldp x0,x1,[\pe,#64]
orr x0,x0,x1
orr x15,x15,x0
.elseif \rc >= 3 && \rc <= 7
.ifnb \sv
add \sv,\pe,#64
LD64_0 \sv
.else
add x28,\pe,#64
LD64_0 x28
.endif
.if \rc == 3
orr x0,x0,x1
orr x0,x0,x2
orr x15,x15,x0
.elseif \rc == 4
orr x0,x0,x1
orr x2,x2,x3
orr x0,x0,x2
orr x15,x15,x0
.elseif \rc == 5
orr x0,x0,x1
orr x2,x2,x3
orr x0,x0,x2
orr x0,x0,x4
orr x15,x15,x0
.elseif \rc == 6
orr x0,x0,x1
orr x2,x2,x3
orr x4,x4,x5
orr x0,x0,x2
orr x0,x0,x4
orr x15,x15,x0
.elseif \rc == 7
orr x0,x0,x1
orr x2,x2,x3
orr x4,x4,x5
orr x0,x0,x2
orr x4,x4,x6
orr x0,x0,x4
orr x15,x15,x0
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
sub x0,x0,#64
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
add x0,x0,#64
ST64_20 x0
.endif
.endm
.macro W20_SHL1 k,p,dst
.if \k == 1
ldr \dst,[\p]
.else
ldp x0,x1,[\p]
.if \k == 3
ldr x2,[\p,#16]
.elseif \k >= 4
ldp x2,x3,[\p,#16]
.endif
.if \k == 5
ldr x4,[\p,#32]
.elseif \k >= 6
ldp x4,x5,[\p,#32]
.endif
.if \k == 7
ldr x6,[\p,#48]
.elseif \k == 8
ldp x6,x7,[\p,#48]
.endif
.if \k == 8
W20_ZO \dst
.else
orr \dst,x0,x1
.if \k == 3
orr \dst,\dst,x2
.elseif \k >= 4
orr x2,x2,x3
.if \k >= 6
orr x4,x4,x5
.endif
orr \dst,\dst,x2
.if \k == 5
orr \dst,\dst,x4
.elseif \k == 6
orr \dst,\dst,x4
.elseif \k == 7
orr x4,x4,x6
orr \dst,\dst,x4
.endif
.endif
.endif
.endif
.endm
.macro W20_SHL k,p,is_first
.if \is_first == 1
W20_SHL1 \k,\p,x15
.else
W20_SHL1 \k,\p,x0
orr x15,x15,x0
.endif
.endm
.macro W20_SC1 p
bic x0,\p,#63
ST64_20 x0
.endm
.macro W20_SC2 p
bic x0,\p,#63
ST64_20 x0
add x0,x0,#64
ST64_20 x0
.endm
.macro W20_SQ k,p
.if \k == 1
str x20,[\p]
.else
stp x20,x21,[\p]
.endif
.endm
.macro W20_MK r
.if \r == 2
add x10,x19,#704
.elseif \r == 4
add x10,x19,#704
add x11,x10,#704
add x12,x11,#704
.elseif \r == 8
add x10,x19,#704
add x11,x10,#704
add x12,x11,#704
add x13,x12,#704
add x14,x13,#704
add x16,x14,#704
add x9,x16,#704
.endif
.endm
.macro W20_PR4 op,a=""
.irp p,x19,x10,x11,x12
.ifb \a
\op \p
.else
\op \a,\p
.endif
.endr
.endm
.macro W20_PR8 op,a=""
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
.ifb \a
\op \p
.else
\op \a,\p
.endif
.endr
.endm
.macro W20_HH r,tag,k,sop,a=""
.Lwz\r\()\tag\()\k:
W20_MK \r
W20_SHL \k,x19,1
.if \r >= 2
W20_SHL \k,x10,0
.endif
.if \r >= 4
W20_SHL \k,x11,0
W20_SHL \k,x12,0
.endif
.if \r == 8
.irp p,x13,x14,x16,x9
W20_SHL \k,\p,0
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
W20_PR4 \sop,\a
.else
W20_PR8 \sop,\a
.endif
W20_ZN
.endm
.macro W20_ZZ r,k
.Lwz\r\()z\k:
W20_MK \r
.if \r == 1
ST64_20 x19
.rept (\k - 1)
add x19,x19,#64
ST64_20 x19
.endr
.elseif \r == 2
ST64_20 x19
ST64_20 x10
.rept (\k - 1)
add x19,x19,#64
add x10,x10,#64
ST64_20 x19
ST64_20 x10
.endr
.elseif \r == 4
W20_PR4 ST64_20
.rept (\k - 1)
.irp p,x19,x10,x11,x12
add \p,\p,#64
.endr
W20_PR4 ST64_20
.endr
.else
W20_PR8 ST64_20
.rept (\k - 1)
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
add \p,\p,#64
.endr
W20_PR8 ST64_20
.endr
.endif
W20_ZN
.endm
.macro W20_ZA1 nm,k,dst,src
.if \nm >= \k
add \dst,\src,#64
W20_ZA \dst
.endif
.endm
.macro W20_ZS1 nm,k,reg
.if \nm >= \k
ST64_20 \reg
.endif
.endm
.macro W20_END1 op,rc,nm,sv=""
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
W20_ZF x19
.if \nm <= 8
W20_ZPL \lc,x19,x8
.else
W20_ZPL \lc,x19
.endif
W20_ZA1 \nm,2,x10,x19
W20_ZA1 \nm,3,x11,x10
W20_ZA1 \nm,4,x12,x11
W20_ZA1 \nm,5,x13,x12
W20_ZA1 \nm,6,x14,x13
W20_ZA1 \nm,7,x16,x14
W20_ZA1 \nm,8,x9,x16
W20_ZA1 \nm,9,x8,x9
.if \nm >= 10
.rept (\nm - 9)
add x8,x8,#64
W20_ZA x8
.endr
.endif
W20_END1 W20_ZPR,\rc,\nm,x28
tst x15,#0x8080808080808080
b.ne .Lwzh1
.if \nm <= 8
W20_ZEL \lc,x19,x8
.else
W20_ZEL \lc,x19
.endif
ST64_20 x19
W20_ZS1 \nm,2,x10
W20_ZS1 \nm,3,x11
W20_ZS1 \nm,4,x12
W20_ZS1 \nm,5,x13
W20_ZS1 \nm,6,x14
W20_ZS1 \nm,7,x16
W20_ZS1 \nm,8,x9
W20_ZS1 \nm,9,x8
W20_END1 W20_ZER,\rc,\nm,x28
.if \nm >= 10
.rept (\nm - 9)
sub x8,x8,#64
ST64_20 x8
.endr
.endif
W20_ZN
.endm
.macro W20_ZA2 nm,k,a,c,pa,pc
.if \nm >= \k
add \a,\pa,#64
add \c,\pc,#64
W20_ZA \a
W20_ZA \c
.endif
.endm
.macro W20_ZS2 nm,k,a,c
.if \nm >= \k
ST64_20 \a
ST64_20 \c
.endif
.endm
.macro W20_END2 op,rc,nm,sva="",svb=""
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
add x10,x19,#704
W20_ZF x19
W20_ZA x10
.if \nm <= 3
W20_ZPL \lc,x19,x16
W20_ZPL \lc,x10,x9
.else
W20_ZPL \lc,x19
W20_ZPL \lc,x10
.endif
W20_ZA2 \nm,2,x11,x12,x19,x10
W20_ZA2 \nm,3,x13,x14,x11,x12
W20_ZA2 \nm,4,x16,x9,x13,x14
.if \nm >= 5
.rept (\nm - 4)
add x16,x16,#64
add x9,x9,#64
W20_ZA x16
W20_ZA x9
.endr
.endif
W20_END2 W20_ZPR,\rc,\nm,x8,x28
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
W20_ZS2 \nm,2,x11,x12
W20_ZS2 \nm,3,x13,x14
W20_ZS2 \nm,4,x16,x9
W20_END2 W20_ZER,\rc,\nm,x8,x28
.if \nm >= 5
.rept (\nm - 4)
sub x16,x16,#64
sub x9,x9,#64
ST64_20 x16
ST64_20 x9
.endr
.endif
W20_ZN
.endm
.macro W20_M4 lc,nm,rc
.Lwz4_\lc\()_\nm\()_\rc:
W20_MK 4
W20_ZF x19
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
add x13,x19,#64
add x14,x10,#64
add x16,x11,#64
add x9,x12,#64
W20_ZA x13
W20_ZA x14
W20_ZA x16
W20_ZA x9
W20_ZPR \rc,x13
W20_ZPR \rc,x14
W20_ZPR \rc,x16
W20_ZPR \rc,x9
.elseif \nm == 3
W20_PR4 W20_ZPL,\lc
add x13,x19,#64
add x14,x10,#64
add x16,x11,#64
add x9,x12,#64
W20_ZA x13
W20_ZA x14
W20_ZA x16
W20_ZA x9
add x8,x13,#64
add x14,x14,#64
add x16,x16,#64
add x9,x9,#64
W20_ZA x8
W20_ZA x14
W20_ZA x16
W20_ZA x9
W20_ZPR \rc,x8
W20_ZPR \rc,x14
W20_ZPR \rc,x16
W20_ZPR \rc,x9
.else
W20_PR4 W20_ZPL,\lc
add x13,x19,#64
add x14,x10,#64
add x16,x11,#64
add x9,x12,#64
W20_ZA x13
W20_ZA x14
W20_ZA x16
W20_ZA x9
.rept 2
add x13,x13,#64
add x14,x14,#64
add x16,x16,#64
add x9,x9,#64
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
W20_PR4 ST64_20
W20_ZER \rc,x19,x8
W20_ZER \rc,x10
W20_ZER \rc,x11
W20_ZER \rc,x12
.elseif \nm == 2
W20_ZEL \lc,x19,x8
W20_ZEL \lc,x10
W20_ZEL \lc,x11
W20_ZEL \lc,x12
W20_PR4 ST64_20
ST64_20 x13
ST64_20 x14
ST64_20 x16
ST64_20 x9
W20_ZER \rc,x13
W20_ZER \rc,x14
W20_ZER \rc,x16
W20_ZER \rc,x9
.elseif \nm == 3
W20_PR4 W20_ZEL,\lc
W20_PR4 ST64_20
ST64_20 x13
ST64_20 x8
ST64_20 x14
ST64_20 x16
ST64_20 x9
W20_ZER \rc,x8
W20_ZER \rc,x14
W20_ZER \rc,x16
W20_ZER \rc,x9
sub x14,x14,#64
sub x16,x16,#64
sub x9,x9,#64
ST64_20 x14
ST64_20 x16
ST64_20 x9
.else
W20_PR4 W20_ZEL,\lc
W20_PR4 ST64_20
ST64_20 x13
ST64_20 x14
ST64_20 x16
ST64_20 x9
W20_ZER \rc,x13,x8
W20_ZER \rc,x14
W20_ZER \rc,x16
W20_ZER \rc,x9
.rept 2
sub x13,x13,#64
sub x14,x14,#64
sub x16,x16,#64
sub x9,x9,#64
ST64_20 x13
ST64_20 x14
ST64_20 x16
ST64_20 x9
.endr
.endif
W20_ZN
.endm
.macro W20_M8 lc,nm,rc
.Lwz8_\lc\()_\nm\()_\rc:
W20_MK 8
W20_ZF x19
.irp p,x10,x11,x12,x13,x14,x16,x9
W20_ZA \p
.endr
W20_PR8 W20_ZPL,\lc
.if \nm >= 2
.rept (\nm - 1)
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
add \p,\p,#64
.endr
W20_PR8 W20_ZA
.endr
.endif
W20_PR8 W20_ZPR,\rc
tst x15,#0x8080808080808080
b.ne .Lwzh8
W20_PR8 ST64_20
W20_PR8 W20_ZER,\rc
.if \nm >= 2
.rept (\nm - 1)
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
sub \p,\p,#64
.endr
W20_PR8 ST64_20
.endr
.endif
W20_PR8 W20_ZEL,\lc
W20_ZN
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
.macro W20_CL r,tag,k
.long .Lwz\r\()\tag\()\k - .Lwzb
.endm
.irp r,1,2,4,8
.irp k,1,2,3,4,5,6,7,8
W20_CL \r,a,\k
.endr
.endr
.irp r,1,2,4,8
.irp k,1,2
W20_CL \r,q,\k
.endr
.endr
.irp r,1,2,4,8
.irp k,2,3,4,5,6,7,8
W20_CL \r,c,\k
.endr
.endr
.irp k,1,2,3,4,5,6,7,8,9,10,11
W20_CL 1,z,\k
.endr
.irp k,1,2,3,4,5,6
W20_CL 2,z,\k
.endr
.irp r,4,8
.irp k,1,2,3,4
W20_CL \r,z,\k
.endr
.endr
.macro W20_CT r,lc,nm,rc
.long .Lwz\r\()_\lc\()_\nm\()_\rc - .Lwzb
.endm
.macro W20_EC_RC r,lc,nm
.irp rc,0,1,2,3,4,5,6,7,8,9
W20_CT \r,\lc,\nm,\rc
.endr
.endm
.macro W20_EC r,nms
.irp lc,0,1,2,3,4,5,6,7,8,9
.irp nm,\nms
W20_EC_RC \r,\lc,\nm
.endr
.endr
.endm
W20_EC 1,"1,2,3,4,5,6,7,8,9,10,11"
W20_EC 2,"1,2,3,4,5,6"
W20_EC 4,"1,2,3,4"
W20_EC 8,"1,2,3"
.p2align 4
SYM_DECL w20_scanzero_b1run_batch
cbz x0,.Lwzz
cbz x1,.Lwzz
cbz x2,.Lwzz
cbz x4,.Lwzz
stp x29,x30,[sp,#-144]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
stp x4,xzr,[sp,#96]
mov x29,x0
mov x30,x1
adr x17,.Lwzb
mov x20,x3
mov x21,x3
mov x22,x3
mov x23,x3
mov x24,x3
mov x25,x3
mov x26,x3
mov x27,x3
W20_ZN
.Lwzb:
.Lwzd:
ldr x0,[sp,#104]
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#144
ret
.Lwzz:
mov x0,#0
ret
.irp r,1,2,4,8
.irp k,1,2,3,4,5,6,7,8
W20_HH \r,a,\k,W20_SC1
.endr
.endr
.irp r,1,2,4,8
.irp k,1,2
W20_HH \r,q,\k,W20_SQ,\k
.endr
.endr
.irp r,1,2,4,8
.irp k,2,3,4,5,6,7,8
W20_HH \r,c,\k,W20_SC2
.endr
.endr
.irp k,1,2,3,4,5,6,7,8,9,10,11
W20_ZZ 1,\k
.endr
.irp k,1,2,3,4,5,6
W20_ZZ 2,\k
.endr
.irp r,4,8
.irp k,1,2,3,4
W20_ZZ \r,\k
.endr
.endr
.macro W20_EZ_RC op,lc,nm
.irp rc,0,1,2,3,4,5,6,7,8,9
\op \lc,\nm,\rc
.endr
.endm
.macro W20_EZ op,nms
.irp lc,0,1,2,3,4,5,6,7,8,9
.irp nm,\nms
W20_EZ_RC \op,\lc,\nm
.endr
.endr
.endm
W20_EZ W20_M1,"1,2,3,4,5,6,7,8,9,10,11"
W20_EZ W20_M2,"1,2,3,4,5,6"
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
mul x3,x1,x0
ubfx x4,x13,#0,#16
ubfx x5,x13,#16,#16
ldp x14,x15,[sp,#96]
.Lwzhf:
add x6,x29,x3
mov x7,x4
.Lwzhs:
ldrb w8,[x6,x7]
tbz w8,#7,.Lwzhk
add x9,x3,x7
str x9,[x14],#8
add x15,x15,#1
.Lwzhk:
add x7,x7,#1
cmp x7,x5
b.lt .Lwzhs
bic x7,x4,#63
add x8,x5,#63
bic x8,x8,#63
add x9,x6,x7
.Lwzhz:
ST64_20 x9
add x9,x9,#64
add x7,x7,#64
cmp x7,x8
b.lt .Lwzhz
add x3,x3,#704
subs x16,x16,#1
b.ne .Lwzhf
stp x14,x15,[sp,#96]
W20_ZN
W20_EZ W20_M4,"1,2,3,4"
W20_EZ W20_M8,"1,2,3"
SYM_END w20_scanzero_b1run_batch
