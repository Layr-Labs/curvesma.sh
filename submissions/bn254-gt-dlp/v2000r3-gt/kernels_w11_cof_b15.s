.arch armv8.7-a+ls64
.text
.macro C3 a,e,f,g,i
smulh x\a,x\e,x\f
mul x\e,x\e,x\g
msub x\e,x\a,x\i,x\e
.endm
.macro m a,e,f,g,i,j,k,n
sub x\a,x\a,x\e
ldp x\f,x\g,[x\i,#\j]
C3 \k,\a,\g,\f,\n
.endm
.macro I a,e,f,g
mul x\a,x\e,x\f
umulh x\g,x\e,x\f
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
.macro d a,e
adds x\a,x\a,x\e
.endm
.macro AF a,e,f,g,i,j
adds x\a,x\e,x\f
asr x\g,x\f,#\i
adc x\f,x\j,x\g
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
.macro AY a,e,f,g,i,j
I \a,\e,\f,\g
subs x\i,x\i,x\a
sbc x\j,x\j,x\g
.endm
.macro K a,e
add x\a,x\a,#\e
.endm
.macro H a,e
str x\a,[x\e],#8
.endm
.macro M a,e
sub x\a,x\a,x\e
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
.macro R a,e
adc x\a,x\a,x\e
.endm
.macro E6
AF 21,13,16,22,63,3
F 12,17,15,24
F 11,13,9,24
I 1,11,6,3
AY 7,12,2,19,1,3
AF 22,1,14,24,63,3
I 1,12,5,3
AY 7,11,4,19,1,3
AF 23,1,16,24,63,3
stp x20,x22,[x9,#16]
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
.macro P a,e,f
mul x\a,x\e,x\f
.endm
.macro Q a,e
add x\a,x\a,x\e
.endm
.macro Y a,e
str x\a,[sp,#\e]
.endm
.macro N a,e
ld64b x\a,[x\e]
.endm
.macro T a,e
ldr x\a,[sp,#\e]
.endm
.macro A9 a,e,f,g
umulh x\a,x\e,x\f
L \g,\a
.endm
.macro Cp
I 13,17,6,3
AY 7,1,2,19,13,3
AF 20,13,14,22,63,3
I 13,1,5,3
AY 7,17,4,19,13,3
.endm
.macro Cq
AX 16,0,29,28,19,1
AX 16,2,29,28,19,3
AX 16,4,29,28,19,5
AX 16,6,29,28,19,7
.endm
.macro Ee
I 1,13,6,3
AY 7,17,2,19,1,3
AF 20,1,14,22,63,3
I 1,17,5,3
AY 7,13,4,19,1,3
AF 21,1,16,22,63,3
.endm
.macro O a,e
st64b x\a,[x\e]
.endm
.macro AA a,e,f
udiv x\a,x\e,x\f
msub x\e,x\a,x\f,x\e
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
.macro FM
add w10,w8,w3
sub w8,w8,w14
K 10,1
sub w11,w8,w1
add x8,x9,#1
and x10,x10,#0x1fffffffe
K 11,1
and x9,x8,#0x1fffffffe
add x10,x10,w14,uxtw
and x11,x11,#0x1fffffffe
.endm
.macro k a,e
A \a,zr
A \e,zr
.endm
.macro Ek
P 13,11,6
P 17,12,2
M 13,17
W 1,13,14
P 13,12,5
P 17,11,4
M 13,17
W 3,13,16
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
.macro FN
adc x0,xzr,xzr
umulh x16,x3,x4
.endm
.macro FP
sbcs x6,x6,x13
sbcs x7,x7,x14
stp x6,x7,[x8],#16
.endm
.macro FR
stp x21,x23,[x15,#16]
Ee
F 11,13,9,40
F 12,17,15,40
I 1,11,6,3
AY 7,12,2,19,1,3
AF 22,1,14,24,63,3
I 1,12,5,3
AY 7,11,4,19,1,3
AF 23,1,16,24,63,3
.endm
.macro AG a
adc x\a,xzr,xzr
.endm
.macro t a,e
P 16,3,\a
L \e,16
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
.macro CY a
P 16,3,8
L \a,16
P 16,3,9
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
.macro C7
mov w14,w8
b .L8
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
.macro Cw a,e,f
P 3,\a,\e
P 16,3,4
adds xzr,x\a,x\f
.endm
.macro Fq
P 11,13,6
P 12,17,2
M 11,12
W 1,11,14
P 11,17,5
P 12,13,4
M 11,12
W 3,11,16
.endm
.macro A1 a,e,f,g,i,j
I \a,\e,\f,\g
d \i,\a
L \j,\g
.endm
.macro Et
add w9,w9,#1
str xzr,[x8],#8
cmp w9,#7
.endm
.macro y a,e,f,g
stp x\a,x\e,[x\f,#\g]
.endm
.macro Am a,e,f,g
ldp x\a,x\e,[x\f],#\g
.endm
.macro Eu
V 11,2
stp xzr,xzr,[x17,#-8]
K 17,16
.endm
.macro CZ a,e,f
mul x\a,x\e,x\e
umulh x\f,x\e,x\e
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
.macro AM a,e,f
extr x\a,x\a,x\e,#\f
.endm
.macro e a,f
mov w\a,#\f
.endm
.macro Ca a,e,f,g,i
A9 16,3,\a,\e
A9 16,3,\f,\g
A9 16,3,8,\i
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
.macro Fu
cmp w8,#1
add x10,x1,w14,uxtw
A 12,0
csinc w11,w8,wzr,gt
.endm
.macro Fw
ldr x6,[x0,x4,lsl #3]
V 6,1
str x6,[x0,x4,lsl #3]
K 4,1
.endm
.macro AP a,e
orr x\a,x\e,x\a
.endm
.macro Fx
w 6,7,8
Am 13,14,12,16
L 6,13
L 7,14
stp x6,x7,[x8],#16
.endm
.macro A7 a,e,f
ldr x\a,[x\e,#\f]
.endm
.macro ER a,e
str x\a,[x9,x\e,lsl #3]
K \e,1
.endm
.macro c a
b.hs \a
.endm
.macro i a
b.lo \a
.endm
.macro F2
cmp w8,#7
b.gt .L1
e 11,7
.endm
.macro n a,e
cbnz x\a,\e
.endm
.macro Ar a,e,f
madd x\a,x\e,x\f,x\a
.endm
.macro G a,e,f,g
A \a,\e
A \f,\g
.endm
.macro Ap a,e
add x\a,x\e,x\a
.endm
.macro C9 a,e,f,g
ldr x\a,[x\e,w\f,uxtw #\g]
.endm
.macro g a
b.ne \a
.endm
.macro C0 a,e
lsr x\a,x\a,x\e
.endm
.macro Ce a,e
csel x\a,x\e,x\a,hs
.endm
.macro AE a,e,f
subs x\a,x\e,x\f
.endm
.macro Aw a,e
orr x\a,x\a,x\e
.endm
.macro u a,e
cmp w\a,#\e
.endm
.macro F6
A0 29,30,-96
E5
.endm
.macro G6
cset w17,lo
S 11,12
cinc x17,x17,lo
.endm
.macro GA
AG 17
Q 0,2
.endm
.macro ET a
A9 16,3,9,\a
GA
d \a,0
.endm
.macro GC
udiv x11,x9,x10
msub w9,w11,w10,w9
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
.macro A3 a,e,f
orr x\a,x\e,x\f
.endm
.macro z a,e
mov w\a,w\e
.endm
.macro EU a,e
ldr x\a,[x9,x\e,lsl #3]
.endm
.macro C1 a,e,f,g,i,j,k,m
AX \a,\e,\f,\g,\i,\j
AX \a,\k,\f,\g,\i,\m
.endm
.macro CA a,e
adc x\a,x\e,xzr
.endm
.macro GR
Am 6,7,9,16
stp x6,x7,[x8],#16
.endm
.macro GW
z 4,zr
h 25,1
b.ge .Ls
b .L9
.endm
.macro GX
AE 13,11,12
subs x13,x13,x17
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
.macro CF a,e
sub w\a,w\a,#\e
.endm
.macro Gc
o 8,0,10,3
sub w9,w10,#1
.endm
.macro E0 a,e
L \a,16
FN
d \e,16
.endm
.macro Gf
u 8,7
csel w8,w8,w11,gt
.endm
.macro Gg
l 13,9,8
V 11,1
H 13,12
.endm
.macro EW a,e,f
ldr x\a,[x\e,w\a,uxtw #\f]
.endm
.macro C2 a,e
ldr x\a,[x\e]
.endm
.macro FG a
R 0,zr
A \a,1
X 1,0
.endm
.macro Gu
w 6,7,8
Am 13,14,9,16
FP
.endm
.macro Cg a,e,f,g,j,k
madd x\a,x\e,x\f,x\g
S \j,\a
i \k
.endm
.macro KX
G 8,0,5,3
.endm
.macro Kd
Cp
E6
FR
y 21,23,15,32
.endm
.macro KP
CA 2,17
.endm
.macro KK
A 2,15
.endm
.macro KM
A 9,zr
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
.globl _w10_mont_sqr6_asm
.type _w10_mont_sqr6_asm,%function
_w10_mont_sqr6_asm:
F6
G 28,0,27,2
A 26,3
F 4,5,1,0
F 6,7,1,16
F 8,9,1,32
X 0,0
X 1,0
X 2,0
I 11,4,5,0
A1 16,4,6,17,0,1
R 2,zr
A 12,0
X 0,0
A1 16,4,7,17,1,2
R 0,zr
A1 16,5,6,17,1,2
FG 13
A1 16,4,8,17,2,0
R 1,zr
A1 16,5,7,17,2,0
R 1,zr
A 14,2
X 2,0
A1 16,4,9,17,0,1
R 2,zr
A1 16,5,8,17,0,1
R 2,zr
A1 16,6,7,17,0,1
R 2,zr
A 15,0
X 0,0
A1 16,5,9,17,1,2
R 0,zr
A1 16,6,8,17,1,2
FG 19
A1 16,6,9,17,2,0
R 1,zr
A1 16,7,8,17,2,0
R 1,zr
A 20,2
X 2,0
A1 16,7,9,17,0,1
R 2,zr
A 21,0
X 0,0
A1 16,8,9,17,1,2
FG 22
A 23,2
A2 24,23,63
AM 23,22,63
AM 22,21,63
AM 21,20,63
AM 20,19,63
AM 19,15,63
AM 15,14,63
AM 14,13,63
AM 13,12,63
AM 12,11,63
lsl x11,x11,#1
CZ 10,4,0
d 11,0
CZ 0,5,1
L 12,0
L 13,1
CZ 0,6,1
L 14,0
L 15,1
CZ 0,7,1
L 19,0
L 20,1
CZ 0,8,1
L 21,0
L 22,1
CZ 0,9,1
L 23,0
R 24,1
F 4,5,27,0
F 6,7,27,16
F 8,9,27,32
X 2,0
Cw 10,26,16
t 5,11
P 16,3,6
L 12,16
t 7,13
CY 14
E0 15,11
A9 16,3,5,12
Ca 6,13,7,14,15
A9 16,3,9,19
AG 17
d 19,0
KP
Cw 11,26,16
P 16,3,5
L 12,16
t 6,13
t 7,14
CY 15
L 19,16
FN
d 12,16
A9 16,3,5,13
Ca 6,14,7,15,19
ET 20
KP
P 3,12,26
P 16,3,4
adds xzr,x12,x16
t 5,13
t 6,14
t 7,15
CY 19
E0 20,13
A9 16,3,5,14
Ca 6,15,7,19,20
ET 21
KP
Cw 13,26,16
t 5,14
t 6,15
t 7,19
CY 20
E0 21,14
A9 16,3,5,15
Ca 6,19,7,20,21
ET 22
KP
Cw 14,26,16
t 5,15
t 6,19
t 7,20
CY 21
E0 22,15
A9 16,3,5,19
Ca 6,20,7,21,22
ET 23
KP
Cw 15,26,16
t 5,19
t 6,20
t 7,21
CY 22
E0 23,19
A9 16,3,5,20
Ca 6,21,7,22,23
A9 16,3,9,24
GA
d 24,0
CA 25,17
AE 0,19,4
sbcs x1,x20,x5
sbcs x2,x21,x6
sbcs x3,x22,x7
sbcs x29,x23,x8
sbcs x30,x24,x9
sbcs xzr,x25,xzr
Ce 19,0
Ce 20,1
Ce 21,2
Ce 22,3
Ce 23,29
Ce 24,30
y 19,20,28,0
y 21,22,28,16
y 23,24,28,32
EN
U
.size _w10_mont_sqr6_asm,.-_w10_mont_sqr6_asm
.globl _w9_bingcd8_pornin_asm
.p2align 2
.type _w9_bingcd8_pornin_asm,@function
_w9_bingcd8_pornin_asm:
Cz 224
w 8,10,1
Y 30,128
w 9,11,2
C 28,27,144
C 26,25,160
F 12,14,1,16
C 24,23,176
F 13,15,2,16
C 22,21,192
F 16,3,1,32
C 20,19,208
F 17,4,2,32
C 8,10,64
F 5,6,1,48
stp x9,x11,[sp]
ldp x1,x2,[x2,#48]
C 12,14,80
C 5,6,112
AP 6,2
C 13,15,16
C 16,3,96
C 17,4,32
C 1,2,48
E 6,.LW
e 14,8
b .L2
.LW:
Aw 1,5
E 1,.L02
e 14,7
b .L2
.L02:
A3 1,4,3
E 1,.L01
e 14,6
b .L2
.L01:
AP 16,17
E 16,.L1A
e 14,5
b .L2
.L1A:
AP 14,15
E 14,.L1z
e 14,4
b .L2
.L1z:
AP 12,13
E 12,.L0f
e 14,3
b .L2
.L0f:
AP 10,11
E 10,.L0x
e 14,2
b .L2
.L0x:
AP 8,9
E 8,.L2P
e 14,1
.L2:
add x10,x0,#8
add x9,sp,#64
mov x2,sp
.L8:
ubfiz x8,x14,#3,#32
sub w16,w14,#1
lsl w22,w14,#6
ubfiz x4,x16,#3,#32
z 15,14
A 1,zr
sub x24,x8,#8
neg w3,w14
W 17,10,8
neg x7,x4
W 5,24,2
W 6,24,9
add x23,x15,#1
sub x21,x15,#1
neg w20,w22
A 16,15
z 8,14
.L0w:
j 19,6,1,3,25,5
AP 19,25
n 19,.L0v
CF 8,1
sub x17,x17,#8
add w3,w3,#1
K 7,8
sub x1,x1,#1
A6 23
CF 22,64
sub x24,x24,#8
u 8,1
A6 21
add w20,w20,#64
A6 16
b.ge .L0w
b .L0P
.L0v:
W 25,15,1
h 25,2
b.ls .LP
W 5,9,4
W 6,2,4
add w15,w15,w1
j 4,5,1,3,19,6
A3 5,19,4
clz x5,x5
E 5,.L1K
sub w6,w15,#2
CF 15,3
mvn w26,w5
C9 27,9,6,3
C9 28,9,15,3
EW 6,2,3
EW 15,2,3
lsl x4,x4,x5
lsl x19,x19,x5
A2 30,27,1
lsr x28,x28,#1
A2 11,6,1
lsr x15,x15,#1
lsl x27,x27,x5
lsl x5,x6,x5
lsr x6,x30,x26
C0 28,26
C0 11,26
lsr x26,x15,x26
Aw 4,6
A3 15,27,28
Aw 19,11
AP 26,5
S 4,19
c .L1J
.L0u:
G 27,15,28,4
A 15,9
A 9,2
E 4,.L1I
.L0t:
G 2,zr,11,28
A 4,zr
e 5,1
A 30,19
e 6,1
.L0s:
AA 13,30,11
Cg 12,13,5,2,30,.LA
A 2,12
Ar 6,13,4
AA 13,11,30
Cg 12,13,6,4,11,.LA
A 4,12
Ar 5,13,2
b .L0s
.LA:
A3 30,2,4
E 30,.L1h
.L1N:
A3 11,30,5
Aw 11,6
lsr x11,x11,#31
n 11,.L7
I 11,26,6,12
I 13,27,2,3
AE 1,11,13
sbc x12,x12,x3
P 11,19,6
P 13,28,2
M 11,13
W 16,11,12
I 11,27,5,12
I 13,26,4,3
AE 17,11,13
sbc x12,x12,x3
P 11,28,5
P 13,19,4
M 11,13
W 14,11,12
A3 3,16,14
E 3,.L7
clz x11,x3
e 12,31
A2 13,1,1
u 11,31
lsr x17,x17,#1
csel w12,w11,w12,lo
h 11,0
mvn w1,w12
lsl x3,x16,x12
lsl x12,x14,x12
C0 13,1
lsr x1,x17,x1
AP 13,3
A3 11,12,1
csel x17,x16,x13,eq
csel x3,x14,x11,eq
E 17,.L7
E 3,.L7
A 14,zr
e 11,1
e 16,1
e 1,1
e 12,1
A 7,zr
X 20,4294967296
S 17,3
i .L1L
.L1M:
udiv x13,x17,x3
S 13,20
c .L4
msub x17,x13,x3,x17
Cg 19,13,11,12,17,.L4
S 19,20
c .L4
A 12,19
Ar 16,13,7
Ar 14,13,1
.L1L:
udiv x13,x3,x17
S 13,20
c .L4
msub x3,x13,x17,x3
Cg 19,13,12,11,3,.L4
S 19,20
c .L4
A 11,19
Ar 7,13,16
Ar 1,13,14
b .L1M
.L4:
A3 11,14,7
E 11,.L7
P 11,1,4
P 12,14,4
madd x4,x7,x6,x11
P 11,14,5
madd x6,x16,x6,x12
P 12,1,5
Ar 11,16,2
madd x5,x7,x2,x12
A 2,11
.L7:
w 11,17,15
w 12,13,9
I 1,12,6,3
I 7,11,2,19
AE 20,1,7
sbc x14,x3,x19
I 1,11,5,3
I 7,12,4,19
AE 21,1,7
sbc x16,x3,x19
I 11,13,6,12
AY 1,17,2,3,11,12
AF 7,11,14,22,63,12
I 11,17,5,12
AY 1,13,4,3,11,12
AF 19,11,16,22,63,12
A7 17,9,16
stp x20,x7,[x9]
A7 1,15,16
u 8,5
stp x21,x19,[x15]
b.le .L1f
u 8,6
b.eq .L0c
u 8,7
b.eq .L0b
u 8,8
g .Lz
Kd
A7 11,9,56
A7 12,15,56
y 20,22,9,32
Ee
Ek
y 21,3,15,48
KK
y 20,1,9,48
C7
.L1K:
sub w5,w15,#2
C9 15,9,5,3
C9 26,2,5,3
S 4,19
i .L0u
.L1J:
G 27,26,28,19
G 26,15,19,4
A 15,2
n 28,.L0t
.L1I:
A 4,zr
A 2,zr
e 5,1
e 6,1
A 30,zr
n zr,.L1N
.L1h:
h 25,1
b.lt .L1e
W 2,9,24
.L1g:
l 4,2,-8
n 4,.L0e
A6 23
CF 22,64
h 23,2
c .L1g
GW
.L1f:
u 8,4
b.eq .L0a
u 8,5
g .Lz
Cp
E6
Fq
KK
y 21,23,15,16
z 14,8
str x1,[x9,#32]
str x3,[x15,#32]
b .L8
.L1e:
GW
.L0e:
clz x11,x4
sub w4,w22,w11
h 25,1
b.lt .L9
.Ls:
ldr x2,[x15,x21,lsl #3]
n 2,.L0d
A6 21
add w20,w20,#64
cmn x21,#2
i .Ls
b .L9
.L0d:
clz x2,x2
cmn w20,w2
b.eq .L9
cbz w4,.L1q
neg w11,w20
sub w2,w11,w2
cmp w4,w2
b.ge .L09
z 5,2
A 2,9
A 9,15
b .LS
.L0c:
Cp
E6
A7 11,9,40
A7 12,15,40
y 21,23,15,16
Ee
Ek
y 21,3,15,32
KK
y 20,1,9,32
C7
.L0b:
Kd
Fq
KK
y 20,22,9,32
z 14,8
str x1,[x9,#48]
str x3,[x15,#48]
b .L8
.L0a:
Cp
AF 21,13,16,22,63,3
A7 11,9,24
A7 12,15,24
Ek
y 20,1,9,16
y 21,3,15,16
b .Ly
.Lz:
P 11,17,6
P 12,1,2
M 11,12
W 13,11,14
P 11,1,5
P 12,17,4
M 11,12
W 3,11,16
str x13,[x9,#16]
str x3,[x15,#16]
.Ly:
KK
C7
.L09:
z 5,4
z 4,2
KK
.LS:
u 4,32
b.le .L1l
sub w15,w5,w4
u 15,64
b.lt .L0H
subs w14,w4,#64
i .L0F
lsr w17,w14,#6
ands w14,w4,#0x3f
b.eq .L0C
add w1,w17,#1
cmp w1,w8
c .L1k
EW 1,2,3
b .L1j
.L0H:
cmp w5,w4
z 4,8
b.le .Lp
sub w11,w15,#1
asr w15,w11,#6
ands w14,w11,#0x3f
b.eq .L0o
sxtw x15,w15
e 11,64
A 3,zr
A 4,zr
sub w17,w11,w14
A 1,2
.L0G:
l 11,1,8
EU 13,15
lsl x12,x11,x14
Aw 12,4
AE 4,13,12
subs x3,x4,x3
ER 3,15
cset w5,lo
S 13,12
lsr x4,x11,x17
cinc x3,x5,lo
S 16,15
g .L0G
C7
.Lp:
CF 4,1
C9 11,9,4,3
C9 12,2,4,3
S 11,12
g .L0E
u 4,0
b.gt .Lp
b .L1w
.L0F:
C2 11,2
neg w12,w4
lsl x17,x11,x12
b .Ln
.L0E:
k 14,17
csel x15,x2,x9,hi
csel x9,x9,x2,hi
.L0D:
ldr x11,[x9,x14]
ldr x12,[x15,x14]
GX
str x13,[x9,x14]
K 14,8
G6
V 16,1
g .L0D
b .Ly
.L0C:
EW 17,2,3
b .Ln
.L0o:
sxtw x14,w15
G 17,zr,15,2
.L0n:
EU 11,14
l 12,15,8
GX
ER 13,14
G6
S 16,14
g .L0n
C7
.L1k:
A 1,zr
.L1j:
C9 11,2,17,3
lsl x12,x1,#1
mvn w13,w14
C0 11,14
lsl x12,x12,x13
A3 17,12,11
.Ln:
sub w1,w15,#32
z 14,8
lsr w15,w1,#6
cmp w15,w8
c .L8
A2 11,17,32
and w17,w1,#0x3f
K 11,1
udiv x14,x19,x11
cbz w17,.L0R
e 11,64
A 5,zr
A 4,zr
A 6,zr
sub w1,w11,w17
A 3,2
.L1i:
l 11,3,8
lsl x12,x11,x17
Aw 12,5
lsr x5,x11,x1
P 13,12,14
umulh x12,x12,x14
d 13,4
EU 4,15
R 12,6
subs x13,x4,x13
ER 13,15
cinc x4,x12,lo
A 6,zr
S 16,15
g .L1i
C7
.L0R:
A 1,zr
G 3,zr,17,2
.L0Q:
l 11,17,8
EU 13,15
P 12,11,14
umulh x11,x11,x14
d 12,1
R 11,3
subs x12,x13,x12
ER 12,15
cinc x1,x11,lo
A 3,zr
S 16,15
g .L0Q
C7
.L0P:
A 8,zr
k 15,14
KM
E zr,.Lo
.Lm:
e 11,64
e 12,-63
b .L0M
.L0O:
A 16,zr
e 17,1
e 1,1
E 15,.LL
.L0N:
I 5,8,17,6
I 7,10,15,19
AE 2,5,7
sbc x6,x6,x19
P 5,9,17
P 7,13,15
M 5,7
W 14,5,6
I 5,10,1,6
I 7,8,16,19
AE 3,5,7
sbc x6,x6,x19
P 5,13,1
P 7,9,16
M 5,7
W 4,5,6
G 13,4,10,3
A 8,2
.Le:
A3 16,14,13
A 15,8
G 8,10,9,13
E 16,.LO
.L0M:
S 14,9
i .L0L
g .Ll
S 15,8
c .Ll
.L0L:
G 13,14,10,15
AP 14,15
n 14,.LV
b .Lj
.Ll:
G 13,9,10,8
G 9,14,8,15
A3 14,10,13
E 14,.Lj
.LV:
clz x16,x9
A2 14,10,1
mvn w15,w16
lsl x17,x13,x16
h 16,0
C0 14,15
A 15,zr
AP 14,17
csel x14,x13,x14,eq
E 14,.L0O
x 17,11,16
lsl x1,x9,x16
h 16,0
lsr x17,x8,x17
A3 16,17,1
e 1,1
e 17,1
csel x2,x9,x16,eq
A 16,zr
.LU:
AA 3,2,14
Cg 4,3,1,15,2,.Lk
A 15,4
Ar 17,3,16
AA 3,14,2
Cg 4,3,17,16,14,.Lk
A 16,4
Ar 1,3,15
b .LU
.Lk:
A3 14,16,15
n 14,.L0N
.LL:
E 13,.LJ
tbnz x13,#63,.LK
add x14,x13,#1
cmp x9,x14,lsl #1
c .L2W
.LK:
subs x8,x8,x10
M 9,13
cset w14,lo
sub x14,x9,x14
b .Le
.LJ:
A2 13,10,32
E 13,.L0j
S 9,10
i .LI
AA 13,9,10
.LI:
A 13,zr
n 9,.L2V
A 14,zr
b .Le
.L2W:
udiv x14,x9,x14
umulh x15,x14,x10
P 16,14,10
madd x14,x14,x13,x15
subs x8,x8,x16
b .L2U
.L2V:
clz x14,x10
clz x15,x9
orr w14,w14,#0xffffffc0
sub w14,w14,w15
adds w15,w14,#127
sub w14,w12,w14
lsl x15,x10,x15
lsr x14,x10,x14
csel x14,xzr,x14,eq
subs x8,x8,x15
.L2U:
cset w15,lo
M 9,14
x 14,9,15
b .Le
.Lj:
A 10,8
b .L5
.L9:
Fu
.L2T:
Gg
g .L2T
F2
csel w9,w8,w11,gt
u 8,6
b.gt .L0l
u 8,7
sub w9,w9,w14
csel w8,w8,w11,gt
sub w9,w9,w1
FM
Q 10,1
.L0m:
Eu
g .L0m
S 8,9
b.eq .L1
.L0l:
Gc
.L0k:
Et
b.lt .L0k
b .L1
.L0j:
GC
AM 9,8,32
GC
bfi x8,x9,#32,#32
AA 9,8,10
E 8,.LF
KM
.L0i:
AA 11,10,8
E 10,.LR
AA 11,8,10
n 8,.L0i
b .LQ
.LR:
A 10,8
.LQ:
b .L5
.LP:
add x8,x1,w14,uxtw
C2 15,9
h 8,2
b.eq .L1r
C2 8,2
A 14,zr
KM
n zr,.Lm
.Lo:
A 10,8
.LO:
E 15,.LF
KM
E 10,.L1x
.LN:
AA 8,15,10
E 15,.LM
AA 8,10,15
n 10,.LN
b .L1y
.LM:
A 15,10
.L1y:
A 10,15
b .L5
.L1x:
A 10,15
b .L5
.L1w:
Fu
.L1v:
Gg
g .L1v
F2
csel w9,w8,w11,gt
sub w9,w9,w14
subs w9,w9,w1
b.eq .L1t
Gf
FM
Q 10,1
.L1u:
Eu
g .L1u
S 8,9
b.eq .L1
.L1t:
Gc
.L1s:
Et
b.lt .L1s
b .L1
.L1r:
A7 14,9,8
w 8,9,2
A3 10,9,14
n 10,.Lm
b .Lo
.L1q:
u 8,1
add x9,x1,w14,uxtw
A 11,0
csinc w10,w8,wzr,gt
.L1p:
l 12,15,8
V 10,1
H 12,11
g .L1p
F2
csel w10,w8,w11,gt
sub w10,w10,w14
subs w10,w10,w1
b.eq .L1n
Gf
add w9,w8,w3
sub w8,w8,w14
K 9,1
sub w11,w8,w1
add x8,x10,#1
and x9,x9,#0x1fffffffe
K 11,1
and x10,x8,#0x1fffffffe
add x9,x9,w14,uxtw
and x11,x11,#0x1fffffffe
Q 9,1
.L1o:
Eu
g .L1o
S 8,10
b.eq .L1
.L1n:
o 8,0,9,3
CF 9,1
.L1m:
Et
b.lt .L1m
b .L1
.L1l:
C2 10,2
A 11,zr
M 9,7
.L2R:
l 12,9,-8
CF 8,1
u 8,0
AM 11,12,32
udiv x13,x11,x10
msub w11,w13,w10,w11
bfi x12,x11,#32,#32
udiv x11,x12,x10
msub x11,x11,x10,x12
b.gt .L2R
KM
E 11,.L5
.L2M:
AA 8,10,11
E 10,.L1O
AA 8,11,10
n 11,.L2M
b .L2Q
.L1O:
A 10,11
.L2Q:
b .L5
.L2P:
A 10,zr
.LF:
KM
.L5:
stp x10,x9,[x0]
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
stp xzr,xzr,[x0,#48]
.L1:
D 20,19,208
T 30,128
D 22,21,192
D 24,23,176
D 26,25,160
D 28,27,144
AK 224
U
.L2O:
.size _w9_bingcd8_pornin_asm,.L2O-_w9_bingcd8_pornin_asm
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
.macro NZ z0,z1,z2,z3,z4,z5,z6
lsr x\z0,x\z1,x\z2;lsl x\z3,x\z4,x\z5;orr x\z0,x\z0,x\z3;lsr x\z6,x\z4,x\z2
.endm
.macro Na z0,z1,z2,z3,z4,z5,z6
mul x\z0,x\z1,x\z2;umulh x\z3,x\z1,x\z2;adds x\z4,x\z5,x\z0;adc x\z6,x\z3,xzr
.endm
.macro Nb z0,z1,z2,z3
add x\z0,x\z0,x\z1;staddb w\z2,[x\z0];add x\z3,x\z3,x\z1;staddb w\z2,[x\z3]
.endm
.macro Nc z0,z1,z2,z3,z4
mul x\z0,x\z1,x\z2;umulh x\z3,x\z1,x\z2;adds x\z4,x\z4,x\z0;adc x\z1,x\z3,xzr
.endm
.macro Nd z0,z1,z2,z3,z4,z5,z6
msub x\z0,x\z1,x\z2,x\z0;smulh x\z1,x\z3,x\z4;madd x\z5,x\z3,x\z6,x\z5;msub x\z5,x\z1,x\z2,x\z5
.endm
.macro Ne z0,z1,z2,z3,z4,z5
msub x\z0,x\z1,x\z2,x\z0;smulh x\z1,x\z3,x\z4;mul x\z3,x\z3,x\z5;msub x\z3,x\z1,x\z2,x\z3
.endm
.macro Nf z0,z1,z2,z3,z4,z5
msub x\z0,x\z1,x\z2,x\z0;umulh x\z1,x\z3,x\z4;mul x\z3,x\z3,x\z5;msub x\z3,x\z1,x\z2,x\z3
.endm
.macro Ng z0,z1,z2,z3,z4,z5,z6,z7
mov x\z0,x\z1;mov x\z2,x\z3;mov x\z4,x\z5;mov x\z6,x\z7
.endm
.macro Nh z0,z1,z2,z3,z4,z5,z6
msub x\z0,x\z1,x\z2,x\z0;smulh x\z1,x\z3,x\z4;mul x\z5,x\z3,x\z6;msub x\z5,x\z1,x\z2,x\z5
.endm
.macro Ni z0,z1,z2,z3,z4
staddb w\z0,[x\z1];staddb w\z0,[x\z2];staddb w\z0,[x\z3];staddb w\z0,[x\z4]
.endm
.macro Nj z0
GM x\z0;GM x\z0;GM x\z0;GM x\z0
.endm
.macro Nk z0,z1,z2,z3,z4,z5,z6
adds x\z0,x\z1,x\z2; cneg x\z0,x\z0,mi;adds x\z3,x\z4,x\z2; cneg x\z3,x\z3,mi;adds x\z5,x\z6,x\z2; cneg x\z5,x\z5,mi
.endm
.macro Nl z0,z1,z2,z3,z4,z5
mov x\z0,x\z1;mov x\z2,x\z3;mov x\z4,x\z5
.endm
.macro Nm z0,z1,z2,z3,z4,z5,z6,z7
stp x\z0,x\z1,[sp,#\z2];stp x\z3,x\z4,[sp,#\z5];str x\z6,[sp,#\z7]
.endm
.macro Nn z0,z1,z2,z3,z4,z5
lsr x\z0,x\z1,x\z2;lsl x\z3,x\z4,x\z5;orr x\z0,x\z0,x\z3
.endm
.macro No z0,z1,z2,z3,z4,z5,z6
ldp x\z0,x\z1,[sp,#\z2];ldp x\z3,x\z4,[sp,#\z5];add sp,sp,#\z6
.endm
.macro Np z0,z1,z2,z3,z4,z5
adds x\z0,x\z0,x\z1;adcs x\z2,x\z2,x\z3;adcs x\z4,x\z5,xzr
.endm
.macro Nq z0,z1,z2,z3,z4,z5,z6,z7
GU x\z0,x\z1,x\z2;GU x\z3,x\z4,x\z5;stp x\z0,x\z3,[x\z6],#\z7
.endm
.macro Nr z0,z1,z2,z3,z4
Gj x\z0,x\z0,x\z1,x\z2;Gj x\z3,x\z3,x\z1,x\z2;Gj x\z4,x\z4,x\z1,x\z2
.endm
.macro Ns z0,z1,z2,z3,z4,z5
stp x\z0,x\z1,[sp,#\z2];stp x\z3,x\z4,[sp,#\z5]
.endm
.macro Nt z0,z1,z2,z3,z4,z5,z6,z7
adds x\z0,x\z1,x\z2; cneg x\z0,x\z0,mi;ldr x\z3,[x\z4,x\z0,lsl #\z5]; ldr x\z6,[x\z7,x\z0,lsl #\z5]
.endm
.macro Nu z0,z1,z2,z3,z4,z5
ldp x\z0,x\z1,[sp,#\z2];ldp x\z3,x\z4,[sp,#\z5]
.endm
.macro Nv z0,z1,z2,z3,z4,z5,z6
ldp x\z0,x\z1,[x\z2,#\z3];ldp x\z4,x\z5,[x\z2,#\z6]
.endm
.macro Nw z0,z1,z2,z3,z4,z5
ldr x\z0,[x\z1,x\z2,lsl #\z3];ldr x\z4,[x\z5,x\z2,lsl #\z3]
.endm
.macro Nx z0,z1,z2,z3,z4,z5,z6,z7
ldp x\z0,x\z1,[x\z2,#\z3];ldr x\z4,[x\z0,x\z5,lsl #\z6]; ldr x\z7,[x\z1,x\z5,lsl #\z6]; sub x\z7,x\z7,x\z4
.endm
.macro Ny z0,z1,z2
stp x\z0,x\z1,[sp,#\z2]!;Ns 19,20,16,21,22,32
.endm
.macro Nz z0,z1
mov x\z0,xzr;mov x\z1,xzr
.endm
.macro O0 z0,z1,z2,z3
add x\z0,x\z1,x\z2;sub x\z3,x\z1,x\z2
.endm
.macro O1 z0,z1,z2
Nu 23,24,48,21,22,32;ldp x\z0,x\z1,[sp,#\z2]
.endm
.macro O2 z0,z1,z2,z3,z4
umulh x\z0,x\z1,x\z2;umulh x\z3,x\z1,x\z4
.endm
.macro O3 z0,z1,z2,z3,z4,z5
stp x\z0,x\z1,[x\z2],#\z3;str x\z4,[x\z2],#\z5
.endm
.macro O4 z0,z1,z2,z3
mov x\z0,x\z1;mov x\z2,x\z3
.endm
.macro O5 z0,z1,z2
ldr x\z0,[sp,#\z1]; adds x\z0,x\z0,x\z2; cneg x\z0,x\z0,mi;Jw
.endm
.macro O6 z0,z1,z2,z3,z4,z5
stp x\z0,x\z1,[sp,#\z2]!;stp x\z3,x\z4,[sp,#\z5]
.endm
.macro O7 z0,z1,z2
O1 19,20,16;ldp x\z0,x\z1,[sp],#\z2
.endm
.macro O8 z0,z1,z2,z3,z4
mul x\z0,x\z1,x\z2;mul x\z3,x\z1,x\z4
.endm
.macro O9 z0,z1,z2
Ns 23,24,48,25,26,64;stp x\z0,x\z1,[sp,#\z2]
.endm
.macro OA z0,z1,z2
ldp x\z0,x\z1,[sp,#\z2];MN
.endm
.macro OB z0,z1,z2,z3
smulh x\z0,x\z1,x\z2;mul x\z1,x\z1,x\z3
.endm
.macro OC z0,z1,z2,z3
umulh x\z0,x\z1,x\z2;mul x\z1,x\z1,x\z3
.endm
.macro OD z0,z1,z2,z3
lsl x\z0,x\z1,x\z2;orr x\z3,x\z3,x\z0
.endm
.macro OE z0,z1,z2
ldr x\z0,[sp,#\z1];add sp,sp,#\z2
.endm
.macro OF z0,z1
mov x\z0,#\z1;b .Lc5
.endm
.macro OG z0,z1
ldr x\z0,[sp,#\z1]
.endm
.macro OH z0,z1,z2
stp x\z0,x\z1,[sp,#\z2]
.endm
.macro OI z0,z1,z2
subs x\z0,x\z1,#\z2
.endm
.macro OJ z0,z1,z2,z3
ldp x\z0,x\z1,[x\z2,#\z3]
.endm
.macro OK z0,z1,z2
ldp x\z0,x\z1,[sp,#\z2]
.endm
.macro OL z0,z1
mov x\z0,x\z1
.endm
.macro OM z0,z1,z2
umulh x\z0,x\z1,x\z2
.endm
.macro ON z0,z1,z2
lsr x\z0,x\z1,x\z2
.endm
.macro OO z0,z1,z2
sub x\z0,x\z1,x\z2
.endm
.macro OP z0
mov x\z0,xzr
.endm
.macro OQ z0,z1,z2
mul x\z0,x\z1,x\z2
.endm
.macro OR z0,z1,z2
add x\z0,x\z1,#\z2
.endm
.macro OS z0,z1
str x\z0,[sp,#\z1]
.endm
.macro OT z0,z1,z2
add x\z0,x\z1,x\z2
.endm
.macro OU z0
stp xzr,xzr,[sp,#\z0]
.endm
.macro OV z0,z1
adc x\z0,x\z1,xzr
.endm
.macro OW z0,z1
ld64b x\z0,[x\z1]
.endm
.macro OX z0,z1
adcs x\z0,x\z1,xzr
.endm
.macro OY z0,z1
staddb w\z0,[x\z1]
.endm
.macro OZ z0,z1,z2
ldr x\z0,[x\z1,#\z2]
.endm
.macro Oa z0,z1,z2
orr x\z0,x\z1,x\z2
.endm
.macro Ob z0,z1
cmp x\z0,x\z1
.endm
.macro Oc z0,z1,z2
lsr x\z0,x\z1,#\z2
.endm
.macro Od z0,z1,z2
stp x\z0,x\z1,[sp,#\z2]!
.endm
.macro Oe z0,z1,z2,z3
stp x\z0,x\z1,[x\z2],#\z3
.endm
.macro Of z0,z1
cmp x\z0,#\z1
.endm
.macro Og z0,z1,z2
str x\z0,[x\z1],#\z2
.endm
.macro Oh z0,z1,z2
smulh x\z0,x\z1,x\z2
.endm
.macro Oi z0
str xzr,[sp,#\z0]
.endm
.macro Oj z0,z1,z2
adds x\z0,x\z1,x\z2
.endm
.macro Ok z0
adc x\z0,xzr,xzr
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
.macro N8
Nk 3,19,25,4,20,5,21
Nr 19,22,23,20,21
Nk 6,19,25,7,20,29,21
ldr x0,[x8,x3,lsl #3]; ldr x1,[x9,x3,lsl #3]; cmp x0,x1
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
.macro NH
Ob 0,1
ccmp x2,x3,#0,hs
ccmp x4,x5,#0,hs
ccmp x6,x7,#0,hs
.endm
.macro NI
O8 12,9,10,15,11
O8 16,9,13,17,14
.endm
.macro NJ
O8 12,8,10,15,11
O8 16,8,13,17,14
.endm
.macro NK
Nr 19,22,23,20,21
.endm
.macro NL
ldr x0,[x17,x5,lsl #3]; ldr x1,[x30,x5,lsl #3]; ccmp x0,x1,#0,hs
ldr x0,[x8,x6,lsl #3]; ldr x1,[x9,x6,lsl #3]; ccmp x0,x1,#0,hs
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
.macro NS
ldr x0,[x17,x29,lsl #3]; ldr x1,[x30,x29,lsl #3]; ccmp x0,x1,#0,hs
.endm
.macro NT
ldr x10,[x10,x6,lsl #3]
.endm
.macro NU
adds x29,x19,x8; cneg x29,x29,mi
.endm
.macro NV
adds x29,x20,x8; cneg x29,x29,mi
.endm
.macro NW
adds x29,x21,x8; cneg x29,x29,mi
.endm
.macro NX
st64b x0,[x11]; add x11,x11,#64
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
.macro GZ
OW 0,11
str x16,[x0],#8; sub x16,x16,#1; str x16,[x1],#8; sub x16,x16,#1
str x16,[x2],#8; sub x16,x16,#1; str x16,[x3],#8; sub x16,x16,#1
str x16,[x4],#8; sub x16,x16,#1; str x16,[x5],#8; sub x16,x16,#1
str x16,[x6],#8; sub x16,x16,#1; str x16,[x7],#8; sub x16,x16,#1
NX
.endm
.macro Gb
ldp x0,x1,[x11]; str x16,[x0],#8; sub x16,x16,#1
str x16,[x1],#8; sub x16,x16,#1; stp x0,x1,[x11],#16
.endm
.macro Gd
ldr x14,[x11]; str x16,[x14],#8; str x14,[x11],#8; sub x16,x16,#1
.endm
.macro Ge
OW 0,11
str x16,[x0],#8; add x16,x16,#1; str x16,[x1],#8; add x16,x16,#1
str x16,[x2],#8; add x16,x16,#1; str x16,[x3],#8; add x16,x16,#1
str x16,[x4],#8; add x16,x16,#1; str x16,[x5],#8; add x16,x16,#1
str x16,[x6],#8; add x16,x16,#1; str x16,[x7],#8; add x16,x16,#1
NX
.endm
.macro Gh
ldp x0,x1,[x11]; str x16,[x0],#8; add x16,x16,#1
str x16,[x1],#8; add x16,x16,#1; stp x0,x1,[x11],#16
.endm
.macro Gi
ldr x14,[x11]; str x16,[x14],#8; str x14,[x11],#8; add x16,x16,#1
.endm
.macro Gj a,c,e,f
adds \a,\c,\e
b.mi 1f
sub \a,\a,\f
1:
.endm
.macro Gk
Gj x27,x19,x20,x21
Gj x28,x27,x20,x21
Gj x29,x28,x20,x21
Nt 12,19,25,0,22,3,1,23
Nt 12,27,25,2,22,3,3,23
Nt 12,28,25,4,22,3,5,23
Nt 12,29,25,6,22,3,7,23
NH
b.hs 9f
adr x12,9f
b .L4f
9:
Gj x19,x29,x20,x21
.endm
.macro Gl
Gj x8,x19,x20,x21
Gj x11,x8,x20,x21
Gj x15,x11,x20,x21
Nk 12,19,27,13,8,16,11
adds x17,x15,x27; cneg x17,x17,mi
ldr x0,[x23,x12,lsl #3]; ldr x1,[x24,x12,lsl #3]; cmp x0,x1
ldr x2,[x25,x12,lsl #3]; ldr x3,[x26,x12,lsl #3]; ccmp x2,x3,#0,hs
ldr x4,[x23,x13,lsl #3]; ldr x5,[x24,x13,lsl #3]; ccmp x4,x5,#0,hs
ldr x6,[x25,x13,lsl #3]; ldr x7,[x26,x13,lsl #3]; ccmp x6,x7,#0,hs
ldr x0,[x23,x16,lsl #3]; ldr x1,[x24,x16,lsl #3]; ccmp x0,x1,#0,hs
ldr x2,[x25,x16,lsl #3]; ldr x3,[x26,x16,lsl #3]; ccmp x2,x3,#0,hs
ldr x0,[x23,x17,lsl #3]; ldr x1,[x24,x17,lsl #3]; ccmp x0,x1,#0,hs
ldr x2,[x25,x17,lsl #3]; ldr x3,[x26,x17,lsl #3]; ccmp x2,x3,#0,hs
b.hs 9f
adr x12,9f
b .L28
9:
Gj x19,x15,x20,x21
.endm
.macro Gm
NU
ldr x0,[x24,x29,lsl #3]; ldr x1,[x25,x29,lsl #3]
NV
ldr x2,[x24,x29,lsl #3]; ldr x3,[x25,x29,lsl #3]
NW
ldr x4,[x24,x29,lsl #3]; ldr x5,[x25,x29,lsl #3]
NK
NU
ldr x6,[x24,x29,lsl #3]; ldr x7,[x25,x29,lsl #3]
NV
ldr x9,[x24,x29,lsl #3]; ldr x11,[x25,x29,lsl #3]
NW
ldr x14,[x24,x29,lsl #3]; ldr x15,[x25,x29,lsl #3]
NH
ccmp x9,x11,#0,hs
ccmp x14,x15,#0,hs
b.hs 9f
adr x12,9f
b .L25
9:
NK
.endm
.macro Gn
N8
ldr x0,[x11,x3,lsl #3]; ldr x1,[x14,x3,lsl #3]; ccmp x0,x1,#0,hs
ldr x0,[x15,x4,lsl #3]; ldr x1,[x16,x4,lsl #3]; ccmp x0,x1,#0,hs
NL
ldr x0,[x11,x6,lsl #3]; ldr x1,[x14,x6,lsl #3]; ccmp x0,x1,#0,hs
ldr x0,[x15,x7,lsl #3]; ldr x1,[x16,x7,lsl #3]; ccmp x0,x1,#0,hs
NS
b.hs 9f
adr x12,9f
b .L2b
9:
NK
.endm
.macro Go
N8
ldr x0,[x11,x4,lsl #3]; ldr x1,[x14,x4,lsl #3]; ccmp x0,x1,#0,hs
ldr x0,[x15,x5,lsl #3]; ldr x1,[x16,x5,lsl #3]; ccmp x0,x1,#0,hs
NL
ldr x0,[x11,x7,lsl #3]; ldr x1,[x14,x7,lsl #3]; ccmp x0,x1,#0,hs
ldr x0,[x15,x29,lsl #3]; ldr x1,[x16,x29,lsl #3]; ccmp x0,x1,#0,hs
NS
b.hs 9f
adr x12,9f
b .L2e
9:
NK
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
.macro Gs
3: sub x21,x21,x2
OR 25,25,1
Nl 22,1,23,2,24,4
ldp x26,x27,[x5]
OL 28,3
mov w10,w6
Nv 8,9,24,0,11,14,16
Nv 15,16,24,32,17,30,48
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
.macro Gx
stp x19,x20,[x0]
str x21,[x0,#16]
Nu 27,28,80,25,26,64
O7 29,30,112
.endm
.macro Gy
Ny 29,30,-112
OH 23,24,48
Nm 25,26,64,27,28,80,0,96
Oc 25,2,1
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
.macro J3
Ny 29,30,-96
O9 27,28,80
.endm
.macro J4
Nu 27,28,80,25,26,64
O7 29,30,96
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
.macro JE
ldp x9,x11,[x0]
OZ 14,0,16
Ob 9,2
ccmp x11,x2,#2,lo
ccmp x14,x2,#2,lo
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
.macro JH
mov x13,#8
OO 12,13,12
Ob 10,12
csel x12,x10,x12,lo
OO 10,10,12
.endm
.macro JI
O3 19,20,5,16,21,8
Nl 25,22,26,23,27,24
.endm
.macro JJ
O3 19,20,5,16,21,8
Nl 26,22,27,23,28,24
.endm
.macro JK
O6 3,4,-32,5,12,16
ldp x0,x1,[x24,#0]; ldr x9,[x0,x3,lsl #3]; ldr x14,[x1,x3,lsl #3]; sub x14,x14,x9
ldp x2,x6,[x24,#16]; ldr x0,[x2,x3,lsl #3]; ldr x1,[x6,x3,lsl #3]; sub x1,x1,x0
.endm
.macro JL
Nk 3,19,25,4,20,5,21
ldr x0,[x8,x3,lsl #3]; ldr x1,[x9,x3,lsl #3]; cmp x0,x1
.endm
.macro JM
Nr 19,22,23,20,21
OI 28,28,1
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
.macro JX
OW 0,9
st64b x0,[x10]
OR 9,9,64
OR 10,10,64
.endm
.macro JY
Oe 19,20,5,16
Nl 24,21,25,22,26,23
.endm
.macro JZ
O4 10,4,16,3
add x11,x0,x1,lsl #3
and x12,x1,#7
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
.macro Jc
OG 5,16
ldp x2,x3,[x24,#32]; ldr x9,[x2,x5,lsl #3]; ldr x14,[x3,x5,lsl #3]; sub x14,x14,x9
ldp x2,x3,[x24,#48]; ldr x0,[x2,x5,lsl #3]; ldr x1,[x3,x5,lsl #3]; sub x1,x1,x0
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
.macro Jh
Oc 12,10,6
and x10,x10,#63
add x13,x11,x12,lsl #9
.endm
.macro Ji
Oc 12,10,4
and x10,x10,#15
add x13,x11,x12,lsl #7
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
.macro Jv
Nl 20,1,21,2,22,3
.endm
.macro Jw
ldr x9,[x23,x13,lsl #3]; ldr x14,[x24,x13,lsl #3]; sub x14,x14,x9
ldr x0,[x25,x13,lsl #3]; ldr x1,[x26,x13,lsl #3]; sub x1,x1,x0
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
.macro M6
OG 4,8
adds x6,x20,x25; cneg x6,x6,mi
.endm
.macro M7
O6 0,1,-80,12,13,64
.endm
.macro M8
O6 3,4,-32,5,12,16
.endm
.macro M9
O3 19,20,5,16,21,8
.endm
.macro MA
OG 0,96
Gx
.endm
.macro MB
OY 10,0
OY 10,1
.endm
.macro MC
OT 22,22,4
OO 23,23,4
.endm
.macro MD
Ob 23,4
csel x4,x23,x4,lo
.endm
.macro ME
GE x28,x30,x2,x3,x6,x0
Gw
.endm
.macro MF
OO 10,2,1
Ob 4,10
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
.macro MP
OI 28,28,32
.endm
.macro MQ
OK 9,10,80
.endm
.macro MR
ldr x0,[x17,x5,lsl #3]; ldr x1,[x30,x5,lsl #3]; ccmp x0,x1,#0,hs
.endm
.macro MS
mov x13,x27; adr x12,.L7e; b .L60
.endm
.macro MT
b .L33
.endm
.macro MU
ldr x0,[x2,x6,lsl #3]; ldr x1,[x3,x6,lsl #3]; sub x1,x1,x0
.endm
.macro MV
ldr x0,[x2,x6,lsl #3]; ldr x1,[x7,x6,lsl #3]; sub x1,x1,x0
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
.macro MZ
Ob 1,2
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
.macro Mi
OO 19,19,2
.endm
.macro Mj
ldp x9,x14,[sp,#16]; sub x14,x14,x9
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
.macro Mn
ldp x9,x14,[sp,#0]; sub x14,x14,x9
.endm
.macro Mo
1: sub x19,x19,x2
.endm
.macro Mp
2: sub x20,x20,x2
.endm
.macro Mq
OG 10,16
.endm
.macro Mr
Of 9,2
.endm
.macro Ms
adds x28,x28,#32
.endm
.macro Mt
adds x6,x21,x25; cneg x6,x6,mi
.endm
.macro Mu
Ob 11,13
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
.macro N2
mov x9,x0; sub x14,x1,x0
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
.globl w18_b15_build_b0row_fwd_ls64
.type w18_b15_build_b0row_fwd_ls64,%function
w18_b15_build_b0row_fwd_ls64:
.L47:
cbz x4,.La3
MZ
b.hs .La3
MF
b.hi .La3
JZ
cbz x12,.Lb2
JH
tbz x12,#2,.Lb3
Gh; Gh
.Lb3:
tbz x12,#1,.Lab
Gh
.Lab:
tbz x12,#0,.Lb2
Gi
.Lb2:
Of 10,64
b.lo .L83
Jh
.p2align 4
.L82:
Ge; Ge; Ge; Ge
Ge; Ge; Ge; Ge
Mu
b.lo .L82
.L83:
Of 10,16
b.lo .La4
Ji
.L6a:
Ge; Ge
Mu
b.lo .L6a
.La4:
tbz x10,#3,.L9e
Ge
.L9e:
tbz x10,#2,.La6
Gh; Gh
.La6:
tbz x10,#1,.L9c
Gh
.L9c:
tbz x10,#0,.La3
Gi
.La3:
N4
.size w18_b15_build_b0row_fwd_ls64,.-w18_b15_build_b0row_fwd_ls64
.p2align 4
.globl w18_b15_build_b0row_rev_ls64
.type w18_b15_build_b0row_rev_ls64,%function
w18_b15_build_b0row_rev_ls64:
.L4b:
cbz x4,.L92
MZ
b.hs .L92
MF
b.hi .L92
JZ
cbz x12,.L99
JH
tbz x12,#2,.L9f
Gb; Gb
.L9f:
tbz x12,#1,.Laf
Gb
.Laf:
tbz x12,#0,.L99
Gd
.L99:
Of 10,64
b.lo .L7c
Jh
.p2align 4
.L66:
GZ; GZ; GZ; GZ
GZ; GZ; GZ; GZ
Mu
b.lo .L66
.L7c:
Of 10,16
b.lo .La5
Ji
.L81:
GZ; GZ
Mu
b.lo .L81
.La5:
tbz x10,#3,.La9
GZ
.La9:
tbz x10,#2,.La0
Gb; Gb
.La0:
tbz x10,#1,.L9b
Gb
.L9b:
tbz x10,#0,.L92
Gd
.L92:
N4
.size w18_b15_build_b0row_rev_ls64,.-w18_b15_build_b0row_rev_ls64
.p2align 4
.globl w18_b15_build_b0row_fold_ls64
.type w18_b15_build_b0row_fold_ls64,%function
w18_b15_build_b0row_fold_ls64:
cbz x4,.L56
cbz x2,.L56
tbz x2,#0,.L56
MZ
b.hs .L56
Oc 5,2,1
OR 5,5,1
Ob 1,5
b.hs .L29
OO 6,5,1
Ob 4,6
b.hi .L44
OL 2,5
b .L47
.L29:
OO 6,2,1
Ob 4,6
b.hi .L44
OT 6,1,4
OO 1,2,6
OR 1,1,1
OT 3,3,4
sub x3,x3,#1
OL 2,5
b .L4b
.L44:
JN
OL 19,0
Jv
OL 23,4
Oc 24,2,1
OR 24,24,1
.L8a:
Ob 20,24
b.hs .L5b
OO 4,24,20
MD
Ng 0,19,1,20,2,24,3,22
OT 20,20,4
MC
bl .L47
cbnz x23,.L8a
b .L6f
.L5b:
OO 4,21,20
MD
OT 5,20,4
OO 1,21,5
OR 1,1,1
OT 3,22,4
sub x3,x3,#1
Nl 0,19,2,24,20,5
Ob 20,21
csel x20,xzr,x20,eq
MC
bl .L4b
cbnz x23,.L8a
.L6f:
JO
.L56:
N4
.size w18_b15_build_b0row_fold_ls64,.-w18_b15_build_b0row_fold_ls64
.p2align 4
.globl _w18_b15_fold_snap_ls64_asm
.type _w18_b15_fold_snap_ls64_asm,%function
_w18_b15_fold_snap_ls64_asm:
cbz x2,.L98
Nl 9,1,10,0,11,2
OI 11,11,64
b.lo .L36
.p2align 4
.L5d:
.rept 8
JX
.endr
OI 11,11,64
b.hs .L5d
.L36:
adds x11,x11,#64
b.eq .L98
OI 11,11,8
b.lo .L3b
.L89:
JX
OI 11,11,8
b.hs .L89
.L3b:
adds x11,x11,#8
b.eq .L98
OI 11,11,2
b.lo .L2a
.L8b:
Mk
Oe 0,1,10,16
OI 11,11,2
b.hs .L8b
.L2a:
adds x11,x11,#2
b.eq .L98
ldr x0,[x9]
str x0,[x10]
.L98:
N4
.size _w18_b15_fold_snap_ls64_asm,.-_w18_b15_fold_snap_ls64_asm
.p2align 4
.globl _w18_b15_fold_z12_1span_line_asm
.type _w18_b15_fold_z12_1span_line_asm,%function
_w18_b15_fold_z12_1span_line_asm:
cbz x3,.L38
cbz x2,.L38
tbz x2,#0,.L38
Ob 0,2
b.hs .L38
MZ
b.hs .L38
J3
Oc 25,2,1
OT 19,0,25
Ob 19,2
b.lo 1f
Mi
1:
Mi
OR 25,25,1
Ng 20,1,21,2,22,4,23,5
OL 24,3
mov w10,w6
Oc 26,24,5
cbz x26,.L3e
.p2align 4
.L4d:
.rept 8
Gk
.endr
OI 26,26,1
b.ne .L4d
.L3e:
ands x24,x24,#31
b.eq .L49
.L4c:
Oj 12,19,25
cneg x12,x12,mi
Nw 9,22,12,3,14,23
MN
b.ls 2f
adr x12,2f
b .L8c
2:
Gj x19,x19,x20,x21
OI 24,24,1
b.ne .L4c
.L49:
Oj 0,19,25
b.pl 3f
OT 0,0,21
3:
J4
.L38:
N4
.L8c:
OL 0,9
mov x1,#0
b .L5e
.L4f:
O6 4,5,-48,6,7,16
OS 12,32
N3
OO 14,1,0
OL 0,2
OO 1,3,2
adr x12,.L79
b .L5e
.L79:
Ml
OK 0,1,16
OO 14,14,9
OO 1,1,0
OE 12,32,48
b .L5e
.size _w18_b15_fold_z12_1span_line_asm,.-_w18_b15_fold_z12_1span_line_asm
.p2align 4
.globl _w18_b15_fold_z12_2span_line_asm
.type _w18_b15_fold_z12_2span_line_asm,%function
_w18_b15_fold_z12_2span_line_asm:
cbz x3,.L42
cbz x2,.L42
tbz x2,#0,.L42
Ob 0,2
b.hs .L42
MZ
b.hs .L42
J3
Oc 27,2,1
OT 19,0,27
Ob 19,2
b.lo 1f
Mi
1:
Mi
OR 27,27,1
Jv
Nv 23,24,4,0,25,26,16
mov w10,w5
Oc 28,22,5
cbz x28,.L3d
.p2align 4
.L48:
.rept 8
Gl
.endr
OI 28,28,1
b.ne .L48
.L3d:
ands x22,x22,#31
b.eq .L53
.L50:
Oj 12,19,27
cneg x12,x12,mi
Nw 9,23,12,3,14,24
MN
Nw 0,25,12,3,1,26
ccmp x0,x1,#0,ls
b.hs 2f
OO 1,1,0
adr x12,2f
b .L5e
2:
Gj x19,x19,x20,x21
OI 22,22,1
b.ne .L50
.L53:
Oj 0,19,27
b.pl 3f
OT 0,0,21
3:
J4
.L42:
N4
.L28:
O6 8,11,-32,15,12,16
adds x13,x19,x27; cneg x13,x13,mi
Jw
adr x12,.L3a; b .L5e
.L3a:
O5 13,0,27
adr x12,.L40; b .L5e
.L40:
O5 13,8,27
adr x12,.L39; b .L5e
.L39:
O5 13,16,27
adr x12,.L37; b .L5e
.L37:
No 8,11,0,15,12,16,32
Md
.size _w18_b15_fold_z12_2span_line_asm,.-_w18_b15_fold_z12_2span_line_asm
.p2align 4
.globl _w18_b15_fold_z3_all1_line_asm
.type _w18_b15_fold_z3_all1_line_asm,%function
_w18_b15_fold_z3_all1_line_asm:
cbz x3,.L55
cbz x2,.L55
tbz x2,#0,.L55
MZ
b.hs .L55
JE
b.hs .L55
J1
OS 0,96
Oc 8,2,1
add x19,x9,x8; cmp x19,x2; b.lo 1f; sub x19,x19,x2
Mo
add x20,x11,x8; cmp x20,x2; b.lo 2f; sub x20,x20,x2
Mp
add x21,x14,x8; cmp x21,x2; b.lo 3f; sub x21,x21,x2
3: sub x21,x21,x2
OR 8,8,1
Ng 22,1,23,2,24,4,25,5
ldp x26,x27,[x6]
OL 28,3
mov w10,w7
MP
b.lo .L63
.p2align 4
.L78:
.rept 16
Gm
.endr
MP
b.hs .L78
.L63:
Ms
b.eq .L80
.L8d:
Nt 29,19,8,0,24,3,1,25
Nt 29,20,8,2,24,3,3,25
Nt 29,21,8,4,24,3,5,25
cmp x0,x1; ccmp x2,x3,#0,hs; ccmp x4,x5,#0,hs
b.hs 4f
adr x12,4f
b .L24
4:
JM
b.ne .L8d
.L80:
adds x19,x19,x8; b.pl 5f; add x19,x19,x23
5: adds x20,x20,x8; b.pl 6f; add x20,x20,x23
6: adds x21,x21,x8; b.pl 7f; add x21,x21,x23
7:
MA
.L55:
N4
.L25:
Od 2,3,-96
Mm
Ns 9,11,32,14,15,48
OH 8,12,64
N2
mov x0,x6; sub x1,x7,x6
adr x12,.L91; b .L5e
.L91:
Mn
ldp x0,x1,[sp,#32]; sub x1,x1,x0
mov x13,x26; adr x12,.L88; b .L60
.L88:
Mj
ldp x0,x1,[sp,#48]; sub x1,x1,x0
mov x13,x27; adr x12,.L6c; b .L60
.L6c:
OK 8,12,64
add sp,sp,#96
Md
.L24:
Od 2,3,-48
Mm
OH 8,12,32
N2
mov x0,x9; mov x1,#0
adr x12,.L90; b .L5e
.L90:
Mn
mov x0,x9; mov x1,#0; mov x13,x26
adr x12,.L71; b .L60
.L71:
Mj
mov x0,x9; mov x1,#0; mov x13,x27
adr x12,.L76; b .L60
.L76:
OK 8,12,32
add sp,sp,#48
Md
.size _w18_b15_fold_z3_all1_line_asm,.-_w18_b15_fold_z3_all1_line_asm
.p2align 4
.globl _w18_b15_fold_z3_r0_2s_line_asm
.type _w18_b15_fold_z3_r0_2s_line_asm,%function
_w18_b15_fold_z3_r0_2s_line_asm:
cbz x3,.L46
cbz x2,.L46
tbz x2,#0,.L46
MZ
b.hs .L46
JE
b.hs .L46
Gy
add x19,x9,x25; cmp x19,x2; b.lo 1f; sub x19,x19,x2
Mo
add x20,x11,x25; cmp x20,x2; b.lo 2f; sub x20,x20,x2
Mp
add x21,x14,x25; cmp x21,x2; b.lo 3f; sub x21,x21,x2
Gs
MP
b.lo .L54
.p2align 4
.L62:
.rept 16
Gn
.endr
MP
b.hs .L62
.L54:
Ms
b.eq .L64
.L5f:
JL
ldr x0,[x11,x3,lsl #3]; ldr x1,[x14,x3,lsl #3]; ccmp x0,x1,#0,hs
ldr x0,[x15,x4,lsl #3]; ldr x1,[x16,x4,lsl #3]; ccmp x0,x1,#0,hs
MR
b.hs 4f
adr x12,4f
b .L2c
4:
JM
b.ne .L5f
.L64:
adds x19,x19,x25; b.pl 5f; add x19,x19,x23
5: adds x20,x20,x25; b.pl 6f; add x20,x20,x23
6: adds x21,x21,x25; b.pl 7f; add x21,x21,x23
7:
MA
.L46:
N4
.L2b:
JK
adr x12,.L84; b .L5e
.L84:
adds x3,x19,x25; cneg x3,x3,mi
ldp x0,x1,[x24,#0]; ldr x9,[x0,x3,lsl #3]; ldr x14,[x1,x3,lsl #3]; sub x14,x14,x9
ldp x2,x6,[x24,#16]; ldr x0,[x2,x3,lsl #3]; ldr x1,[x6,x3,lsl #3]; sub x1,x1,x0
adr x12,.L7b; b .L5e
.L7b:
M6
Nx 2,3,24,32,9,4,3,14
MU
mov x13,x26; adr x12,.L65; b .L60
.L65:
OG 5,16
Mt
Nx 2,3,24,48,9,5,3,14
MU
MS
.L7e:
ldr x12,[sp,#24]; add sp,sp,#32
ldp x8,x9,[x24,#0]; ldp x11,x14,[x24,#16]
ldp x15,x16,[x24,#32]; ldp x17,x30,[x24,#48]
Md
.L2c:
JK
adr x12,.L86; b .L5e
.L86:
OG 4,8
ldp x2,x3,[x24,#32]; ldr x9,[x2,x4,lsl #3]; ldr x14,[x3,x4,lsl #3]; sub x14,x14,x9
mov x0,x9; mov x1,#0; mov x13,x26; adr x12,.L75; b .L60
.L75:
OG 5,16
ldp x2,x3,[x24,#48]; ldr x9,[x2,x5,lsl #3]; ldr x14,[x3,x5,lsl #3]; sub x14,x14,x9
mov x0,x9; mov x1,#0; mov x13,x27; adr x12,.L7e; b .L60
.size _w18_b15_fold_z3_r0_2s_line_asm,.-_w18_b15_fold_z3_r0_2s_line_asm
.p2align 4
.globl _w18_b15_fold_z3_r2_2s_line_asm
.type _w18_b15_fold_z3_r2_2s_line_asm,%function
_w18_b15_fold_z3_r2_2s_line_asm:
cbz x3,.L45
cbz x2,.L45
tbz x2,#0,.L45
MZ
b.hs .L45
JE
b.hs .L45
Gy
add x19,x9,x25; cmp x19,x2; b.lo 1f; sub x19,x19,x2
Mo
add x20,x11,x25; cmp x20,x2; b.lo 2f; sub x20,x20,x2
Mp
add x21,x14,x25; cmp x21,x2; b.lo 3f; sub x21,x21,x2
Gs
MP
b.lo .L4e
.p2align 4
.L5c:
.rept 16
Go
.endr
MP
b.hs .L5c
.L4e:
Ms
b.eq .L59
.L57:
JL
ldr x0,[x11,x4,lsl #3]; ldr x1,[x14,x4,lsl #3]; ccmp x0,x1,#0,hs
ldr x0,[x15,x5,lsl #3]; ldr x1,[x16,x5,lsl #3]; ccmp x0,x1,#0,hs
MR
b.hs 4f
adr x12,4f
b .L31
4:
JM
b.ne .L57
.L59:
adds x19,x19,x25; b.pl 5f; add x19,x19,x23
5: adds x20,x20,x25; b.pl 6f; add x20,x20,x23
6: adds x21,x21,x25; b.pl 7f; add x21,x21,x23
7:
MA
.L45:
N4
.L2e:
M8
adds x6,x19,x25; cneg x6,x6,mi
Nx 2,7,24,0,9,3,3,14
MV
adr x12,.L69; b .L5e
.L69:
M6
Nx 2,7,24,16,9,4,3,14
MV
mov x13,x26; adr x12,.L85; b .L60
.L85:
Jc
mov x13,x27; adr x12,.L6e; b .L60
.L6e:
Mt
ldp x2,x3,[x24,#32]; ldr x9,[x2,x6,lsl #3]; ldr x14,[x3,x6,lsl #3]; sub x14,x14,x9
ldp x2,x3,[x24,#48]; ldr x0,[x2,x6,lsl #3]; ldr x1,[x3,x6,lsl #3]; sub x1,x1,x0
MS
.L31:
M8
ldp x2,x7,[x24,#0]; ldr x9,[x2,x3,lsl #3]; ldr x14,[x7,x3,lsl #3]; sub x14,x14,x9
mov x0,x9; mov x1,#0; adr x12,.L7a; b .L5e
.L7a:
OG 4,8
ldp x2,x7,[x24,#16]; ldr x9,[x2,x4,lsl #3]; ldr x14,[x7,x4,lsl #3]; sub x14,x14,x9
mov x0,x9; mov x1,#0; mov x13,x26; adr x12,.L6b; b .L60
.L6b:
Jc
MS
.size _w18_b15_fold_z3_r2_2s_line_asm,.-_w18_b15_fold_z3_r2_2s_line_asm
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
