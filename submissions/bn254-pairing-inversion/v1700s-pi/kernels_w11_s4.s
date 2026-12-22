.arch armv8.7-a+ls64
.text
.macro Y0
subs x16,x16,x14
add x14,x14,x15
.endm
.macro Y1
add x24,x24,x2
add x25,x25,x3
.endm
.macro Y2
ldrsw x6,[x5,x7,lsl #2]
add x0,x5,x6
.endm
.macro Y3
b.hi .Lwob
sub x1,x1,#1
.endm
.macro Y4
extr w3,w3,w11,#30
extr w3,w3,w10,#30
.endm
.macro Y5
subs x4,x4,#1
b.eq .L_w17s4_ub_skip
.endm
.macro Zz s
.size \s,.-\s
.endm
.macro Zs s,e
.size \s,\e-\s
.endm
.macro Za4 s
.align 4
.globl \s
.type \s,%function
\s:
.endm
.macro Zg s
.globl \s
.p2align 2
.type \s,@function
\s:
.endm
.macro Zf s
.p2align 2
.type \s,@function
\s:
.endm
.macro W7_D8
ld64b x0,[x9]
add x9,x9,#64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
staddb w10,[\r]
.endr
.endm
.macro H a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro C a,c
mov x\a,x\c
.endm
.macro E a,c
add x\a,x\a,#\c
.endm
.macro K a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro G a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro L a,c
ldr x\a,[sp,#\c]
.endm
.macro J a,c
add x\a,sp,#\c
.endm
.macro A a,c
mov w\a,#\c
.endm
.macro F a,c
cmp x\a,#\c
.endm
.macro Q a,c
str x\a,[sp,#\c]
.endm
.macro D a,c
mov w\a,w\c
.endm
.macro T a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro R a,c
add x\a,x\a,x\c
.endm
.macro I a,c
cmp x\a,x\c
.endm
.macro W a,c,e
madd x\a,x\c,x\e,x\a
.endm
.macro Z a,c,e,f
add x\a,x\c,x\e,lsl #\f
.endm
.macro g a,c,e
smaddl x\a,w\c,w\e,x\a
.endm
.macro E7
H 20,19,80
H 22,21,64
H 24,23,48
H 26,25,32
H 28,27,16
ldp x29,x30,[sp],#96
.endm
.macro e a,c,e,f
ldpsw x\a,x\c,[x\e,#\f]
.endm
.macro E8 a,c,e,f,g
ldr w\a,[x\c,#\e]
sub w\a,w\f,w\a
str w\a,[x\g,#\e]
.endm
.macro E9 a,c,e,f,g
ldr w\a,[x\c,#\e]
add w\a,w\f,w\a
str w\a,[x\g,#\e]
.endm
.macro Ep a,c,e
E \a,3
str x\a,[x\c],#8
E \a,3
str x\a,[x\e],#8
.endm
.macro AE a,c
smaddl x\a,w\c,w\c,x\a
.endm
.macro r a,c,e,f
ldr x\a,[x\c,x\e,lsl #\f]
.endm
.macro O a,c
cmp w\a,#\c
.endm
.macro M a
b.ne \a
.endm
.macro X a,c,e
ldr x\a,[x\c,#\e]
.endm
.macro c a,c,e
ldp x\a,x\c,[x\e]
.endm
.macro s a,c
sub x\a,x\a,x\c
.endm
.macro Fq
stp x29,x30,[sp,#-96]!
K 28,27,16
mov x29,sp
K 26,25,32
K 24,23,48
K 22,21,64
.endm
.macro o a,c,e
msub x\a,x\c,x\e,x\a
.endm
.macro A6 a
subs x\a,x\a,#1
.endm
.macro Er
ld64b x0,[x11]
str x21,[x0],#8
E 21,3
str x21,[x1],#8
Ep 21,2,3
Ep 21,4,5
Ep 21,6,7
E 21,3
st64b x0,[x11]
E 11,64
.endm
.macro k a,c,e,f
madd x\a,x\c,x\e,x\f
.endm
.macro P a,c
mov x\a,#\c
.endm
.macro d a,c,e
add x\a,x\c,x\e
.endm
.macro CU
subs x17,x11,x13
ccmp x10,x8,#6,le
.endm
.macro m a,c,e
stp x\a,x\c,[x\e]
.endm
.macro n a,c,e
ldr x\a,[x\c,x\e]
.endm
.macro A7 a,c,e
movk x\a,#\c,lsl #\e
.endm
.macro A8 a,c,e,f
str x\a,[x\c,x\e,lsl #\f]
.endm
.macro C7 a,c,e,f
asr x\a,x\c,#\e
eor x\f,x\c,x\c,asr #\e
.endm
.macro A2 a,c
sub x\a,x\a,#\c
.endm
.macro t a,c,e
ldrb w\a,[x\c,x\e]
.endm
.macro A4 a,c
ldr w\a,[sp,#\c]
.endm
.macro S a
b.lt \a
.endm
.macro x a,c,e
sub x\a,x\c,x\e
.endm
.macro h a,c,e
mul x\a,x\c,x\e
.endm
.macro A0 a,c
add w\a,w\a,#\c
.endm
.macro AF a,c,e
msub x\a,x\a,x\c,x\e
.endm
.macro Et
H 25,26,64
H 23,24,48
H 21,22,32
H 19,20,16
.endm
.macro AR a,c
subs x\a,x\a,x\c
.endm
.macro AW a,c
str w\a,[sp,#\c]
.endm
.macro u a,c,e
str x\a,[x\c,#\e]
.endm
.macro v a,c,e
umulh x\a,x\c,x\e
.endm
.macro AX a,c
adds x\a,x\a,x\c
.endm
.macro A5 a,c
lsr x\a,x\a,#\c
.endm
.macro A1 a,c,e,f
msub x\a,x\c,x\e,x\f
.endm
.macro f a,c,e
add x\a,x\c,#\e
.endm
.macro i a,c,e
sub x\a,x\c,#\e
.endm
.macro j a,c,e
lsr x\a,x\c,#\e
.endm
.macro Aq a,c,e
add x\a,x\c,x\a,lsl #\e
.endm
.macro AG a,c
add x\a,x\c,x\a
.endm
.macro Eu
adds x17,x15,x16
ccmp x14,x9,#0,le
.endm
.macro AK a,c
sub w\a,w\c,w\a
.endm
.macro U a,c
cbz x\a,\c
.endm
.macro Aa a,c,e,f
umaddl x\a,w\c,w\e,x\f
.endm
.macro ER
J 0,1608
J 1,312
J 2,216
J 4,112
.endm
.macro Cn a,c,e,f,g,j,k,m,n,o
G \a,\c,\e,\f
T \g,\j,\e,\k
G \m,\n,\o,\f
x \g,\a,\m
x \j,\c,\n
.endm
.macro Cp a,c,e,f,g,j,k,m,n,o
G \a,\c,\e,\f
T \g,\j,\e,\k
G \m,\n,\o,\f
d \g,\a,\m
d \j,\c,\n
.endm
.macro Ag a,c
sbcs xzr,x\a,x\c
.endm
.macro p a,c,e
orr x\a,x\c,x\e
.endm
.macro Cq
bl build_f3_3_add17
.endm
.macro Ew
stp w10,w14,[x23],#8
x 17,14,10
R 24,17
A6 22
.endm
.macro Ey
K 19,20,16
K 21,22,32
K 23,24,48
K 25,26,64
.endm
.macro Ap a,c,e
str x\a,[x\c,x\e]
.endm
.macro Ez
A 0,1
A 1,0
stp w0,w1,[x23],#8
A2 24,1
A6 22
.endm
.macro l a,c
cbnz x\a,\c
.endm
.macro FC
s 6,22
E 6,1
X 2,30,8
X 3,30,24
G 4,5,30,32
k 25,20,6,2
k 17,5,6,4
k 26,17,6,3
.endm
.macro FE
ldr w9,[x8,w10,sxtw #2]
ldr w11,[x8,w6,sxtw #2]
cmp w9,w11
csel w9,w9,w11,gt
.endm
.macro FF
R 10,17
A5 10,1
msub x17,x10,x10,x11
cmp x17,x10,lsl #1
ccmp x10,x27,#2,ls
.endm
.macro V a
b.eq \a
.endm
.macro F0 a,c,e,f,g,j
ldr w\a,[x\c,x\e]
E \e,\f
O \a,\c
cneg w\a,w\a,mi
F \e,\g
orr w\j,w\a,w\j
.endm
.macro Az a
sub sp,sp,#\a
.endm
.macro C0 a
add sp,sp,#\a
.endm
.macro CW a,c,e
ldr x\a,[x\a,x\c,lsl #\e]
.endm
.macro AY a,c,e
asr x\a,x\c,#\e
.endm
.macro CX a,c,e,f
ldp w\a,w\c,[x\e,#\f]
.endm
.macro C1 a,c
sub w\a,w\a,w\c
.endm
.macro ET
C 11,17
s 13,29
A2 10,1
.endm
.macro Ak a,c
ldr x\a,[x\c]
.endm
.macro Cr
bl u128_mul256
.endm
.macro C2 a,c
subs x\a,x\c,x\a
.endm
.macro FG
O 9,20
AG 11,7
str x11,[x3,w6,sxtw #3]
S .L01
C 11,zr
D 9,zr
.endm
.macro CF a,c
ldrb w\a,[x\c,x\a]
.endm
.macro CG a,c,e,f
str w\a,[x\c,x\e,lsl #\f]
.endm
.macro N a,c,e,f
C \a,\c
C \e,\f
.endm
.macro EU
H 14,5,232
A7 17,1,16
.endm
.macro CY a,c,e
add x\a,x\a,x\c,lsl #\e
.endm
.macro C8 a,c
staddb w\a,[x\c]
.endm
.macro Ar a,c
orr x\a,x\a,x\c
.endm
.macro F1
A1 13,12,9,11
mul x12,x13,x12
.endm
.macro Aw a
clz x\a,x\a
.endm
.macro C3 a,c
mul x\a,x\a,x\c
.endm
.macro F2 a,c,e,f
stp x\a,x\c,[sp]
bl bareiss_mul2_slow
cbnz w\e,\f
.endm
.macro C4 a,c
lsl x\a,x\a,#\c
.endm
.macro C5 a,c
orr x\a,x\c,x\a
.endm
.macro FK
F 12,1
S .L2
I 12,25
b.ge .L2
Aa 8,13,10,19
F 21,1
.endm
.macro FM
Ak 14,11
str x21,[x14],#8
str x14,[x11],#8
E 21,3
.endm
.macro CK a,c,e
extr x\a,x\c,x\a,#\e
.endm
.macro CN a,c,e
extr x\a,x\a,x\c,#\e
.endm
.macro A9 a,c,e
E \a,\c
F \a,\e
.endm
.macro CZ a,c,e
stp x\a,x\c,[sp,#\e]!
.endm
.macro q a
b.gt \a
.endm
.macro Ct a,c,e
strb w\a,[x\c,w\e,uxtw]
.endm
.macro Am a,c,e
sbc x\a,x\c,x\e
.endm
.macro FN
G 17,2,30,80
T 13,14,30,64
ldp x0,x8,[x8,#80]
.endm
.macro C9 a,c
sub x\a,x\c,x\a
.endm
.macro CP a,c,e
madd x\a,x\c,x\a,x\e
.endm
.macro AA a,c
cmp w\a,w\c
.endm
.macro y a
b.hi \a
.endm
.macro Cu a,c,e
ldp x\a,x\c,[sp],#\e
.endm
.macro Cw a,c,e
umaddl x\a,w\a,w\c,x\e
.endm
.macro w a
b.lo \a
.endm
.macro F3
Ap 13,5,8
E 8,8
F 8,96
.endm
.macro FP
J 0,1608
J 1,1560
J 2,312
J 5,116
D 3,27
.endm
.macro Ac a,c,e
lsl x\a,x\c,#\e
.endm
.macro EA a,c,e
ldr w\a,[x\c,x\e,lsl #2]
.endm
.macro F4
orr w26,w26,w4
A 8,1
.endm
.macro Y
ret
.endm
.macro EW
bl gso_row_i32
.endm
.macro Ae a,c,e
C \a,\c
C \e,\c
.endm
.macro FR
ldr x12,[x4],#8
Ak 13,11
subs x9,x9,#1
.endm
.macro CR a,c
lsl x\a,x\a,x\c
.endm
.macro AZ a,c
cbnz w\a,\c
.endm
.macro EY a,c,e
h \a,\c,\e
smulh x\e,x\c,x\e
.endm
.macro F5
E 8,1
E 9,96
F 8,12
.endm
.macro FT
G 17,0,5,80
T 8,13,5,64
G 14,8,24,80
.endm
.macro Cx a,c
ldr x\a,[x\a,#\c]
.endm
.macro FU
A4 8,360
A0 8,1
O 8,256
AW 8,360
y .L0
.endm
.macro A3 a
b.le \a
.endm
.macro Ca a,c,e
csel w\a,w\c,w\e,eq
.endm
.macro Cd a,c,e
csel w\a,w\c,w\e,ls
.endm
.macro CA a,c,e
ldr w\a,[x\c,#\e]
.endm
.macro EC a,c,e
sub x\a,x\c,x\a,lsl #\e
.endm
.macro EE a
cinc x\a,x\a,hs
.endm
.macro FW
k 11,19,13,25
k 14,11,13,26
F 14,0
.endm
.macro FX
ldp w11,w12,[x0]
ldr w9,[x1]
O 6,1
.endm
.macro z a,c
cbz w\a,\c
.endm
.macro EF a,c,e
add x\a,x\c,x\c,lsl #\e
.endm
.macro F6 a,c,e,f,g,j,k,m,n
smulh x\a,x\c,x\e
n \c,\f,\g
AY \j,\c,\k
AR \c,\m
Am \m,\j,\a
adds x\a,x\c,x\n
.endm
.macro FY
G 14,2,5,16
m 8,13,5
G 17,0,24,16
.endm
.macro EZ a,c
add x\a,x\a,x\a,lsl #\c
.endm
.macro Ea
Fq
K 20,19,80
.endm
.macro F7
C1 8,1
O 8,1
S .LC
.endm
.macro Cy a,c,e
madd x\a,x\a,x\c,x\e
.endm
.macro Cz a,c,e
movk w\a,#\c,lsl #\e
.endm
.macro E0 a,c,e,f
subs x\a,x\c,x\e,asr #\f
.endm
.macro FZ
c 14,2,5
T 13,8,30,80
c 17,0,24
.endm
.macro Af a,c
clz x\a,x\c
.endm
.macro AC a
b.hs \a
.endm
.macro EG a,c,e
eor x\a,x\a,x\c,asr #\e
.endm
.macro Fa
N 14,10,15,11
d 16,13,29
b .LH
.endm
.macro Fc
A 22,72
A 23,92
A 25,96
A 26,6
.endm
.macro Ce a,c
mul x\a,x\c,x\c
.endm
.macro Cf a,c
sbc x\a,x\c,x\a
.endm
.macro Ec a
sbcs xzr,x\a,xzr
.endm
.macro EK a,c,e,f
ldr x\a,[x\c,w\e,sxtw #\f]
.endm
.macro Fd
N 14,10,15,11
C 16,13
s 13,29
.endm
.macro AM a
b.ls \a
.endm
.macro AP a
b.ge \a
.endm
.macro CT a,c,e
str w\a,[x\c,#\e]
.endm
.macro EM a
mul x\a,x\a,x\a
.endm
.macro F8
AE 12,14
AE 12,13
.endm
.macro EN a,c
stp x\a,x\a,[x\c]
.endm
.macro Ed a,c,e,f
AY \a,\c,\e
eor x\f,x\c,x\a
s \f,\a
.endm
.macro CE a,c,e
udiv x\a,x\c,x\e
.endm
.macro Ax a,c,e
add w\a,w\c,w\e
.endm
.macro E1 a,c,e
csel x\a,x\c,x\e,ls
.endm
.macro E2 a,c
cneg x\a,x\c,mi
.endm
.macro Ay a,c,e
lsr x\a,x\c,x\e
.endm
.macro E3 a,c,e
ldpsw x\a,x\c,[x\e]
.endm
.macro Cg a
mov x\a,sp
.endm
.macro E4 a,c,e
cmp x\a,x\c,lsl #\e
.endm
.macro E5 a,c
sub w\a,w\a,#\c
.endm
.macro E6 a,c
mul x\a,x\c,x\a
.endm
.macro Ee a
U 0,\a
U 1,\a
.endm
.macro Fe
AX 13,29
ccmp x10,x9,#0,lt
.endm
.macro Ff
bl size_reduce_kj
AZ 0,.L1
.endm
.macro Ef a,c,e
add x\a,x\c,w\a,uxtw #\e
.endm
.macro Fg
C 15,17
R 16,29
E 14,1
Eu
.endm
.macro F9
bl dot12_i128
.endm
.macro Eg a,c,e
subs x\a,x\a,x\c,asr #\e
.endm
.macro Ek a
Ap 9,\a,8
E 8,8
.endm
.macro FA a,c
I 8,\a
ccmp x9,x\c,#0,eq
.endm
.macro Fk
N 4,20,5,23
N 6,21,7,22
.endm
.macro Fm
subs x2,x9,x12
Am 3,8,zr
.endm
.macro Fn
H 27,28,80
Et
Cu 29,30,96
.endm
.macro EP a,c
sdiv x\a,x\a,x\c
.endm
.macro C6 a,c,e
add w\a,w\c,#\e
.endm
.macro Ck a,c,e
ldr x\a,[x\c],#\e
.endm
.macro Fp
bl hensel_init_hadamard
.endm
.macro Em a,c,e,f,g,j,k
CX \a,\c,\e,\f
E8 \g,\j,\f,\a,\e
E8 \g,\j,\k,\c,\e
.endm
.macro En a,c,e,f,g,j,k
CX \a,\c,\e,\f
E9 \g,\j,\f,\a,\e
E9 \g,\j,\k,\c,\e
.endm
.p2align 4
.globl w15_s4_q2_ellipse_scan
.type w15_s4_q2_ellipse_scan,%function
w15_s4_q2_ellipse_scan:
Ee .L0d
CZ 29,30,-96
Ey
K 27,28,80
C 30,0
G 19,2,0,0
G 20,3,0,16
G 4,5,0,32
G 6,7,0,48
X 21,0,64
F 19,0
A3 .Li
F 5,0
S .Li
I 6,7
q .Li
U 21,.Li
x 22,7,6
E 22,1
N 23,1,24,22
Ac 29,19,1
p 8,19,5
A5 8,20
l 8,.L9
Ed 8,20,63,9
A5 9,21
l 9,.L9
Ed 8,2,63,9
Ed 8,4,63,10
Ar 9,10
A5 9,28
l 9,.L9
Ed 8,3,63,9
A5 9,35
l 9,.L9
f 8,6,512
f 9,7,512
Ar 8,9
F 8,1024
y .L9
Ac 25,19,2
Ce 8,20
o 8,25,5
h 9,2,20
C4 9,1
o 9,25,4
Ce 10,2
o 10,25,3
A2 6,1
k 11,8,6,9
Cy 11,6,10
Ac 13,8,1
k 12,13,6,9
R 12,8
Ac 14,29,32
k 17,20,6,2
s 14,17
i 26,29,1
P 27,0x7fffffff
P 15,0
P 25,0
.p2align 4
.L0h:
ldp w8,w9,[x21],#8
AX 11,12
R 12,13
s 14,20
S .L0g
adds x17,x15,x25
csel x17,x17,x15,gt
CE 10,11,17
FF
y .L5j
.LG:
x 25,10,15
C 15,10
d 16,14,15
x 10,14,15
R 10,26
udiv x16,x16,x29
udiv x10,x10,x29
AA 10,8
csel w10,w8,w10,lt
AA 16,9
csel w16,w9,w16,gt
subs w17,w16,w10
S .L0g
stp w10,w16,[x23],#8
add x24,x24,w17,uxtw
A6 22
M .L0h
b .L5
.L0g:
Ez
M .L0h
b .L5
.L5j:
U 11,.L5m
U 10,.L5i
I 10,27
AM .L5k
.L5i:
Af 17,11
P 10,64
C9 17,10
A5 17,1
P 10,1
CR 10,17
.L5k:
CE 17,11,10
FF
AM .LG
.L5l:
CE 17,11,10
AG 17,10
A5 17,1
I 17,10
AC .LG
C 10,17
b .L5l
.L5m:
P 10,0
b .LG
.L9:
k 25,20,6,2
k 8,5,6,4
k 26,8,6,3
k 27,5,6,8
R 27,5
Ac 28,5,1
.LF:
ldpsw x8,x9,[x21],#8
I 8,9
q .LE
neg x10,x25
EP 10,29
I 10,8
csel x10,x8,x10,lt
I 10,9
csel x10,x9,x10,gt
k 11,19,10,25
k 12,11,10,26
F 12,0
A3 .L0f
I 10,8
A3 .L0e
i 13,10,1
FW
q .L0e
N 10,13,12,14
b .L0f
.L0e:
I 10,9
AP .LE
f 13,10,1
FW
q .LE
N 10,13,12,14
.L0f:
N 11,12,14,10
C 15,12
k 13,29,10,25
d 16,13,19
s 13,19
CU
A3 .L5g
.L5f:
ET
CU
q .L5f
.L5g:
Eu
AP .L5e
.L5h:
Fg
S .L5h
.L5e:
Ew
V .L5
.p2align 4
.L0l:
ldpsw x8,x9,[x21],#8
I 10,8
ccmp x9,x14,#8,ge
S .L5v
W 11,20,10
AX 11,27
R 13,20
q .L5u
CU
A3 .L0i
.L5n:
ET
CU
q .L5n
.L0i:
W 15,20,14
AX 15,27
R 16,20
R 27,28
q .LI
.LH:
Eu
AP .L0j
.L5o:
Fg
S .L5o
.L0j:
Ew
M .L0l
b .L5
.LI:
s 16,29
AR 15,16
A2 14,1
q .LI
Ew
M .L0l
b .L5
.L5u:
AX 13,29
AP .L5p
I 10,9
AP .L7
.L5t:
AX 11,13
E 10,1
A3 .L5q
Fe
S .L5t
b .L7
.L5q:
I 14,10
AP .L0i
R 27,28
Fa
.L5p:
AR 13,29
A3 .L7
.L5s:
I 10,8
A3 .L7
AR 11,13
A2 10,1
A3 .L5r
AR 13,29
q .L5s
b .L7
.L5r:
R 27,28
Fd
.L0k:
CU
A3 .L0j
ET
b .L0k
.L5v:
I 8,9
q .L7
X 6,30,56
FC
W 11,20,10
R 11,27
R 13,20
W 15,20,14
R 15,27
R 16,20
R 27,28
I 10,8
S .L5y
I 10,9
q .L5B
.L5w:
F 11,0
q .L5G
CU
A3 .LJ
.L5A:
ET
CU
q .L5A
b .LJ
.L5y:
C 10,8
k 17,19,10,25
k 11,17,10,26
k 13,29,10,25
s 13,19
b .L5w
.L5B:
A2 21,8
b .LF
.L5G:
AX 13,29
AP .L5C
I 10,9
AP .La
.L5F:
AX 11,13
E 10,1
A3 .LJ
Fe
S .L5F
b .La
.L5C:
AR 13,29
A3 .La
.L5E:
I 10,8
A3 .La
AR 11,13
A2 10,1
A3 .L5D
AR 13,29
q .L5E
b .La
.L5D:
Fd
b .L0k
.LJ:
I 14,10
S .L5H
I 14,9
q .L5z
.L5x:
F 15,0
q .LI
b .LH
.L5H:
Fa
.L5z:
C 14,9
k 17,19,14,25
k 15,17,14,26
k 16,29,14,25
R 16,19
b .L5x
.L7:
R 27,28
.La:
R 27,28
Ez
V .L5
X 6,30,56
FC
b .LF
.LE:
Ez
V .L5
R 25,20
R 26,27
R 27,28
b .LF
.L5:
C 0,24
Fn
Y
.Li:
Fn
.L0d:
P 0,-1
Y
Zz w15_s4_q2_ellipse_scan
Zg w17_s4_wheel_init
Ea
Az 2528
N 19,4,20,3
C 21,2
D 22,1
D 8,zr
D 9,zr
A 10,4
A 11,2
i 12,29,35
.L4f:
O 8,3
V .L4v
O 8,0
A 14,3
Ca 13,10,zr
z 14,.L4u
.L4t:
O 14,3
C6 15,9,1
E5 14,1
Ca 16,11,zr
orr w16,w16,w13
Ct 16,12,15
C6 15,9,2
orr w17,w16,#0x1
Ct 17,12,9
A0 9,3
Ct 16,12,15
AZ 14,.L4t
.L4u:
A0 8,1
b .L4f
.L4v:
A 24,27
i 1,29,62
udiv w23,w0,w24
msub w0,w23,w24,w0
Cq
i 1,29,89
D 0,23
Cq
udiv w23,w22,w24
i 1,29,116
msub w0,w23,w24,w22
i 22,29,116
Cq
i 1,29,143
D 0,23
Cq
C 8,zr
i 9,29,170
.L4w:
F 8,27
V .L4x
t 10,22,8
CF 10,22
strb w10,[x9,x8]
E 8,1
b .L4w
.L4x:
C 23,zr
A 24,27
J 25,2250
J 26,2142
.L4y:
F 23,108
V .L4g
ldr w8,[x21],#4
d 1,25,23
udiv w22,w8,w24
msub w0,w22,w24,w8
Cq
d 1,26,23
D 0,22
Cq
E 23,27
b .L4y
.L4g:
J 9,2250
C 8,zr
i 10,29,62
i 11,29,35
J 12,2115
f 13,9,81
J 14,2088
J 15,1980
J 16,1872
J 17,1764
J 0,1656
.L4h:
F 8,27
V .L4i
t 1,10,8
t 2,9,8
d 3,13,8
ldurb w4,[x3,#-54]
t 5,11,1
CF 1,10
lsl w2,w2,#6
CG 2,15,8,2
ldurb w2,[x3,#-27]
ldrb w3,[x3]
CF 1,11
lsl w4,w4,#6
strb w5,[x12,x8]
strb w1,[x14,x8]
lsl w1,w2,#6
lsl w2,w3,#6
CG 4,16,8,2
CG 1,17,8,2
CG 2,0,8,2
E 8,1
b .L4h
.L4i:
C 8,zr
J 9,1400
J 10,1144
J 11,888
i 12,29,35
J 13,2115
A 14,2
J 15,2088
A 16,4
J 17,888
J 0,1144
J 1,1400
.L4j:
F 8,8
V .L4m
Z 3,9,8,5
Z 4,10,8,5
Z 5,11,8,5
C 2,zr
u zr,3,24
u zr,4,24
u zr,5,24
.L4k:
F 2,27
V .L4l
t 3,12,2
t 4,13,2
tst w8,w3
t 3,15,2
cset w5,ne
tst w8,w4
strb w5,[x1,x2]
Ca 4,zr,14
tst w8,w3
strb w4,[x0,x2]
Ca 3,zr,16
strb w3,[x17,x2]
E 2,1
b .L4k
.L4l:
E 8,1
E 1,32
E 0,32
E 17,32
b .L4j
.L4m:
J 11,24
C 8,zr
i 9,29,89
i 10,29,35
E 11,16
J 12,1400
J 13,1144
J 14,888
.L4n:
F 8,27
V .L4o
t 15,9,8
t 16,10,8
E 8,1
t 17,9,15
CF 15,10
Aq 16,12,5
Aq 15,13,5
CF 17,10
c 0,1,16
c 2,4,15
Aq 17,14,5
ldp x3,x16,[x16,#16]
ldp x5,x15,[x15,#16]
C5 0,2
C5 1,4
c 2,4,17
C5 3,5
Ar 15,16
Ar 0,2
ldp x2,x17,[x17,#16]
Ar 1,4
T 0,1,11,-16
p 16,3,2
Ar 15,17
stp x16,x15,[x11],#32
b .L4n
.L4o:
J 9,2142
C 8,zr
f 10,19,16
f 11,9,27
f 13,9,81
J 14,24
Q 11,16
f 11,9,54
i 15,29,143
A 16,1728
i 17,29,116
i 0,29,170
J 1,1980
J 2,1872
J 3,1764
J 4,1656
J 5,24
Q 11,8
.L4p:
F 8,27
V .L4s
J 9,2142
t 24,15,8
t 23,13,8
t 7,9,8
H 9,11,8
t 25,15,24
Cw 23,16,19
Aq 24,14,5
Cw 7,16,19
N 6,zr,26,10
t 21,11,8
t 22,9,8
Aq 25,14,5
Cw 21,16,19
Cw 22,16,19
.L4q:
F 6,27
V .L4r
t 27,17,6
t 28,0,6
t 30,5,6
ldr w9,[x1,x6,lsl #2]
EA 11,2,6
EA 12,3,6
CF 27,24
CF 28,25
AG 9,7
AG 11,21
C4 27,14
T 9,11,26,-16
d 9,22,12
orr x27,x27,x30,lsl #11
EA 30,4,6
E 6,1
orr x11,x27,x28,lsl #17
d 12,23,30
m 9,12,26
d 9,11,20
u 9,26,16
E 26,64
b .L4q
.L4r:
E 8,1
E 5,32
E 10,1728
b .L4p
.L4s:
C0 2528
E7
Y
.L5a:
Zs w17_s4_wheel_init,.L5a
Zf build_f3_3_add17
A 10,3641
D 8,zr
D 9,zr
mul w11,w0,w10
lsr w10,w11,#15
lsl w12,w10,#3
add w11,w12,w11,lsr #15
sub w12,w0,w11
A 11,171
mul w11,w12,w11
lsr w11,w11,#9
sub w13,w11,w11,lsl #2
add w12,w13,w12
O 12,2
csinc w13,wzr,w12,eq
O 13,2
csinc w14,wzr,w13,eq
.L4z:
O 8,3
V .L4C
Ax 15,8,10
D 17,11
sub w16,w15,#3
O 15,2
csel w15,w16,w15,hi
A 16,3
add w15,w15,w15,lsl #3
z 16,.L4B
.L4A:
sub w0,w17,#3
O 17,2
C6 2,9,1
csel w0,w0,w17,hi
E5 16,1
A0 17,1
add w0,w0,w0,lsl #1
add w0,w0,w15
Ax 3,0,13
Ct 3,1,2
C6 2,9,2
Ax 3,0,12
Ct 3,1,9
add w0,w0,w14
Ct 0,1,2
A0 9,3
AZ 16,.L4A
.L4B:
A0 8,1
b .L4z
.L4C:
Y
.L5b:
Zs build_f3_3_add17,.L5b
Zg w17_s4_pt_build_2z16
Ea
sub sp,sp,#5,lsl #12
Az 336
X 8,0,48
X 13,0,96
D 10,3
G 11,5,0,16
P 17,34464
Q 8,160
G 9,8,0,64
X 12,0,32
A7 17,1,16
C 24,zr
A7 17,3392,32
Q 2,288
A 27,48
K 9,1,112
G 9,14,0,80
Q 12,152
A7 17,3,48
A 28,64
K 13,14,192
G 14,15,0,120
K 9,8,96
EZ 8,1
EZ 9,1
K 14,10,264
G 14,13,0,136
Ac 10,8,1
Ac 8,9,1
d 9,11,5
K 8,10,48
A 8,-1
K 14,15,208
x 14,8,5
s 8,9
K 13,11,176
X 13,0,152
x 9,5,11
K 9,8,32
A 9,-1073741823
Q 13,88
neg x13,x12
C 8,zr
Q 9,64
K 14,5,232
.L4D:
Q 8,136
E 8,1
add x12,sp,#1,lsl #12
K 13,8,72
C4 8,30
A 16,48032
Ae 9,zr,11
C 10,zr
E 12,72
C 15,5
Cz 16,13,16
b .L4U
.L4K:
C 0,zr
.L4O:
j 1,17,33
m 0,14,12
E 10,1
T 15,11,12,16
F 10,80
add w0,w1,w1,lsl #3
u 9,12,32
CT zr,12,100
AK 0,16
E5 16,3
CT 0,12,80
P 0,-43691
E 12,104
A7 0,21845,16
R 17,0
L 0,184
R 15,0
R 14,0
P 0,4294967296
R 13,0
H 0,2,192
s 11,2
s 9,0
V .L54
.L4U:
F 13,1
S .L4K
j 0,13,13
L 1,160
EM 0
umulh x0,x0,x1
P 1,1
A7 1,64,32
I 0,1
S .L4O
.L54:
D 11,10
P 16,12619
L 0,64
Q 11,144
A 11,104
A7 16,43692,16
umull x10,w10,w11
A 11,48032
A7 16,3392,32
H 13,17,32
Cz 11,13,16
H 15,14,192
C 9,zr
A0 11,3
P 12,4294967296
A7 16,3,48
b .L57
.L55:
C 1,zr
.L56:
add x2,sp,#1,lsl #12
P 3,4294967296
E 9,1
E 2,72
R 12,3
R 0,3
R 2,10
A 3,43691
E 10,104
m 1,17,2
j 1,16,33
Cz 3,43690,16
R 16,3
H 3,4,184
add w1,w1,w1,lsl #3
T 13,14,2,16
F 9,79
u 15,2,32
AK 1,11
s 17,3
R 15,4
CT 1,2,80
L 1,200
A0 11,3
s 13,3
CT zr,2,100
R 14,1
V .L4E
.L57:
I 12,8
L 2,152
csel x1,xzr,x0,lo
s 1,2
F 1,1
S .L55
A5 1,13
L 2,160
EM 1
umulh x1,x1,x2
P 2,274877906944
I 1,2
A3 .L56
.L4E:
L 8,144
C 25,zr
R 8,9
Q 8,128
b .L4H
.L4F:
P 17,34464
L 8,176
EU
A7 17,3392,32
str x8,[x12]
u 8,12,32
A7 17,3,48
u 8,12,64
u 8,12,96
.L4G:
L 25,168
H 13,8,72
A9 25,1,16
V .L52
.L4H:
F 25,7
y .L4I
P 8,8589934591
J 9,328
orr x19,x8,x25,lsl #33
b .LB
.L4I:
F 25,11
J 9,328
y .L4J
P 8,-51539607553
Z 19,8,25,34
b .LB
.L4J:
F 25,15
M .L4L
P 19,274877906944
b .LB
.L4L:
P 8,-240518168577
Z 19,8,25,35
.LB:
H 21,20,104
A 8,1
H 23,22,88
add x0,sp,#1,lsl #12
L 26,144
AW 8,324
D 1,zr
J 8,324
E 0,72
C 3,19
D 2,26
Fk
Q 8,16
AW zr,8
str x9,[sp]
bl add_rad_half17
D 8,0
add x0,sp,#1,lsl #12
J 9,324
E 0,72
D 1,26
L 2,128
C 3,19
J 19,328
Fk
Q 9,16
AW 8,8
str x19,[sp]
bl add_rad_half17
L 8,136
L 9,120
Q 25,168
orr x8,x8,x25,lsl #4
Z 12,9,8,3
z 0,.L4F
A 8,24
P 17,34464
L 11,176
Aa 10,0,8,19
EU
A4 8,324
C 9,zr
A7 17,3392,32
C 13,24
A 21,56
A7 17,3,48
Fc
AW 8,252
Q 10,280
Q 12,224
b .L4N
.L4M:
C 24,13
.L07:
Ac 8,9,5
E 9,1
C 13,24
F 9,4
Ap 11,12,8
V .L4G
.L4N:
A4 8,252
lsr w8,w8,w9
tbz w8,#0,.L4M
C 5,zr
D 4,zr
D 6,zr
C 24,13
D 30,zr
D 19,zr
D 20,zr
D 2,zr
Ae 7,zr,0
Ae 16,zr,14
J 3,328
Q 13,256
Q 9,296
b .L0a
.L08:
O 8,6
csel w1,w8,w26,lt
O 4,1
V .L4P
AZ 4,.L4Q
A 4,1
N 16,11,7,12
D 20,15
D 30,1
F7
b .L09
.L4P:
A 4,2
N 14,11,0,12
D 2,15
D 19,1
F7
b .L09
.L4Q:
AW 15,308
AA 30,19
D 4,30
Q 11,312
C 11,24
D 13,19
N 22,7,6,0
N 23,16,21,14
D 15,20
D 24,2
AM .L4R
D 4,19
D 13,30
N 22,0,6,7
N 23,14,21,16
D 15,2
D 24,20
.L4R:
AA 13,1
C 10,16
D 16,19
E1 27,6,12
C 9,12
E1 19,12,6
L 12,312
D 17,30
C 30,7
D 7,20
D 20,2
C 2,0
E1 28,21,12
csel x21,x12,x21,ls
A4 12,308
C 0,14
Cd 25,13,1
Cd 5,1,13
Cd 14,24,12
Cd 6,12,24
L 12,272
AA 4,25
Cd 13,4,25
csel w25,w25,w4,ls
E1 26,22,27
csel x22,x27,x22,ls
E1 27,23,28
E1 24,28,23
Cd 28,15,14
Cd 23,14,15
I 11,12
AC .Lh
A 12,7
D 4,zr
sub w14,w12,w13
A 12,8
sub w15,w12,w13
A 12,9
mul w15,w15,w14
C1 12,13
AK 13,25
mul w12,w15,w12
A 15,1
orr w14,w15,w14,lsl #1
A 15,43691
mul w12,w12,w15
C1 14,13
A4 15,308
mul w13,w14,w13
add w14,w23,w23,lsl #3
A 23,92
add w12,w25,w12,lsr #18
A 25,96
AK 12,5
add w12,w12,w13,lsr #1
L 13,288
Z 5,13,11,6
A 13,81
madd w13,w28,w13,w6
C6 6,12,56
A 28,64
lsl w12,w6,#9
T 22,24,5,48
A 22,72
T 26,21,5,16
A 21,56
A 26,6
add w13,w13,w14
L 14,264
T 13,27,5,32
A 27,48
Ef 12,14,3
C 14,0
C 0,2
D 2,20
D 20,7
C 7,30
m 12,19,5
f 12,11,1
D 19,16
N 24,12,16,10
L 10,280
C 12,9
L 9,296
L 11,312
D 30,17
F7
.L09:
C 9,12
H 12,13,48
R 9,13
R 11,12
C 12,9
L 9,296
b .L08
.L0a:
CX 8,15,3,8
ldp w13,w17,[x3]
I 9,8
cinc w13,w13,hs
I 9,15
cinc w15,w17,hs
subs w13,w15,w13
AP .L4S
.LC:
E 3,24
I 3,10
w .L0a
b .L4T
.L4S:
X 15,3,16
I 9,8
csel x8,x28,x27,hs
csel x17,x22,x21,hs
csel x1,x25,x23,hs
n 12,15,8
n 11,15,17
ldr w15,[x15,x1]
C6 8,13,1
b .L08
.L4T:
O 4,1
V .L4V
AZ 4,.L4W
U 5,.L50
lsl w8,w6,#9
H 12,11,256
add w8,w8,#7,lsl #12
Ef 8,11,3
L 11,288
CY 11,12,6
str x8,[x5]
b .L51
.L4V:
L 8,272
I 24,8
AC .Lh
L 13,288
lsl w12,w30,#3
L 14,208
C6 11,20,810
Z 8,13,24,6
E5 12,8
E 24,1
Ef 12,14,3
T 11,16,8,32
L 11,256
T 7,zr,8,16
m 12,zr,8
Aq 11,13,6
stp xzr,xzr,[x8,#48]
b .L4Z
.L4W:
AA 30,19
AM .L4X
N 3,0,1,14
N 8,16,17,7
D 0,20
D 11,30
L 12,272
I 24,12
w .L4Y
b .Lh
.L4X:
N 8,14,1,16
N 17,0,3,7
D 0,2
D 2,20
D 11,19
D 19,30
L 12,272
I 24,12
AC .Lh
.L4Y:
A 13,14
sub w12,w19,#1
C1 11,19
C1 13,19
add w14,w2,w2,lsl #3
L 15,288
mul w12,w12,w13
Z 13,15,24,6
E 24,1
add w11,w11,w12,lsr #1
Ax 12,0,14
L 14,216
A0 12,729
T 3,zr,13,16
lsl w11,w11,#6
T 12,1,13,32
T 17,8,13,48
Ef 11,14,3
m 11,zr,13
L 11,256
Aq 11,15,6
.L4Z:
P 17,34464
EU
L 12,224
L 10,280
A7 17,3392,32
L 9,296
A 27,48
A7 17,3,48
A 28,64
A 21,56
Fc
b .L07
.L50:
L 11,176
.L51:
P 17,34464
EU
L 12,224
A7 17,3392,32
A7 17,3,48
b .L07
.L52:
A 9,1073741824
P 10,-1073741824
F 8,4
R 13,9
L 9,64
R 9,10
Q 9,64
M .L4D
b .L53
.Lh:
A 24,-1
.L53:
D 0,24
add sp,sp,#5,lsl #12
C0 336
E7
Y
.L5c:
Zs w17_s4_pt_build_2z16,.L5c
Zf add_rad_half17
str x30,[sp,#-96]!
L 9,112
A4 8,104
AA 1,2
K 28,27,16
ldr w10,[x9]
K 26,25,32
K 24,23,48
K 22,21,64
K 20,19,80
AC .LD
A 13,104
D 12,2
L 11,96
umaddl x13,w1,w13,x0
sub x12,x12,w1,uxtw
A 17,37856
A 0,43691
A 14,1073741823
A 15,4
A 16,1
Cz 17,4,16
Cz 0,43690,16
A 1,24
b .L59
.L0b:
d 2,25,17
G 27,28,13,24
h 26,2,0
CT 16,13,100
W 27,25,6
W 28,25,7
A5 26,33
T 25,27,13,40
sub w25,w26,w26,lsl #2
d 26,27,6
add w2,w25,w2
CA 25,13,80
T 28,26,13,56
O 2,2
d 27,28,7
csinc w26,wzr,w2,eq
u 27,13,72
stp w2,w26,[x13,#84]
add w2,w25,w2
add w25,w25,w26
stp w2,w25,[x13,#92]
.L0c:
Aa 2,8,1,11
orr w10,w23,w10
A0 8,1
orr w10,w10,w24
stp w20,w19,[x2]
stp w21,w22,[x2,#8]
u 13,2,16
.L58:
A6 12
E 13,104
V .LD
.L59:
Ak 19,13
C2 19,3
b.mi .LD
umulh x19,x19,x4
E 19,1
Af 20,19
CR 19,20
CK 19,20,53
G 21,20,13,8
ldr x19,[x5,x19,lsl #3]
R 20,14
d 23,19,20
x 24,21,19
lsr w22,w23,#30
j 19,23,32
j 20,24,32
O 22,0
cinc w21,w19,ne
AA 21,20
S .L58
sub w21,w15,w24,lsr #30
lsr w25,w24,#30
AK 22,15
lsr w27,w23,#30
lsl w28,w16,w22
CA 30,13,100
lsl w26,w16,w21
O 25,0
AY 25,24,32
Ca 23,zr,26
O 27,0
csel w24,w28,wzr,ne
z 30,.L0b
X 26,13,40
I 25,26
V .L0c
A2 26,1
I 25,26
M .L0b
G 26,27,13,48
A 17,2
CX 2,30,13,80
x 28,27,7
T 26,27,13,64
s 26,6
sub w27,w30,#1
O 30,0
u 28,13,56
CA 28,13,92
csel w27,w17,w27,eq
A 17,37856
add w2,w2,w27
Cz 17,4,16
stp w27,w30,[x13,#84]
stp w2,w28,[x13,#92]
T 25,26,13,40
b .L0c
.LD:
H 20,19,80
D 0,8
H 22,21,64
str w10,[x9]
H 24,23,48
H 26,25,32
H 28,27,16
ldr x30,[sp],#96
Y
.L5d:
Zs add_rad_half17,.L5d
Zg s4_prered_lll_w17
P 8,-1152921504606846976
P 9,-1152921504606846973
AG 8,0
I 8,9
AC .L1t
A 0,-1
Y
.L1t:
Ea
Az 3456
j 8,0,1
neg x9,x0,lsr #1
N 19,2,12,0
C 10,zr
A 0,-1
.L1z:
n 11,1,10
I 11,8
q .Lr
I 11,9
S .Lr
A9 10,8,88
M .L1z
N 8,zr,9,19
.L1R:
C 10,zr
.L1S:
Ap zr,9,10
A9 10,8,96
M .L1S
F5
M .L1R
A 8,104
A 9,96
A 10,1
Q 12,88
str x12,[x19]
.L0Y:
Ck 11,1,8
Ap 11,19,9
A9 9,96,1152
Ap 10,19,8
E 8,104
M .L0Y
D 8,zr
A 9,96
P 10,-1152921504606846976
P 11,-1
P 12,-2305843009213693951
.L17:
Ae 16,zr,15
P 13,-1
A 14,-1
C 17,19
.L1d:
Ck 0,17,96
F 0,0
cneg x0,x0,mi
cset w1,ne
I 0,15
csel x15,x0,x15,hi
I 0,13
cset w2,lo
tst w1,w2
csel w14,w16,w14,ne
E 16,1
csel x13,x0,x13,ne
F 16,12
M .L1d
tbnz w14,#31,.Le
cmp x15,#8,lsl #12
AM .Le
Aa 15,14,9,19
C 17,zr
A 16,8
.L1s:
n 0,15,16
E 16,8
F 0,0
cneg x0,x0,mi
F 16,96
C5 17,0
M .L1s
I 13,17
AM .Le
Aa 16,14,9,19
Af 1,17
j 0,13,1
C 15,zr
D 4,zr
E5 1,75
C 2,19
Ak 17,16
.L1u:
I 15,14
V .Lp
k 3,15,9,19
Ak 6,3
F 6,0
E2 5,6
I 5,0
R 5,0
ccmp x13,x5,#2,hi
AM .L1v
.Lp:
E 15,1
E 2,96
F 15,12
M .L1u
b .L1y
.L1v:
udiv x5,x5,x13
eor x7,x6,x17
F 7,0
Af 21,5
cneg x5,x5,lt
Ax 7,1,21
O 7,54
w .L1x
C 7,zr
.L1w:
n 21,16,7
n 23,2,7
h 22,5,21
AY 24,23,63
smulh x21,x5,x21
C2 22,23
Cf 21,24
AX 22,10
adc x21,x21,x11
I 22,12
Ag 21,11
w .Lp
A9 7,8,96
M .L1w
.L1x:
c 4,7,16
AF 4,5,6
G 6,21,3,8
o 6,7,5
G 7,22,16,16
AF 7,5,21
G 21,23,3,24
o 21,22,5
G 22,24,16,32
m 4,6,3
G 4,6,3,72
AF 22,5,23
G 23,25,3,40
o 23,24,5
G 24,26,16,48
T 7,21,3,16
X 21,3,88
AF 24,5,25
G 25,27,3,56
o 25,26,5
G 26,28,16,64
T 22,23,3,32
AF 26,5,27
G 27,7,16,80
o 4,28,5
T 24,25,3,48
o 6,27,5
msub x5,x7,x5,x21
T 26,4,3,64
A 4,1
T 6,5,3,80
b .Lp
.L1y:
z 4,.Le
A0 8,1
O 8,40
M .L17
.Le:
C 9,zr
D 8,zr
A 10,64
C 11,19
.L1A:
Ae 13,zr,12
.L1B:
n 14,11,13
E 13,8
F 14,0
cneg x14,x14,mi
F 13,96
C5 12,14
M .L1B
Aw 12
E 9,1
E 11,96
AK 12,10
AA 12,8
csel w8,w12,w8,hi
F 9,12
M .L1A
O 8,30
AM .L1D
.L1C:
C 0,19
bl p0a_lagrange_i128
z 0,.LP
.Lq:
A 0,-1
.Lr:
C0 3456
E7
Y
.L1D:
M .LP
N 8,zr,9,19
.L1E:
Ae 11,zr,10
.L1F:
n 12,9,11
A9 11,8,96
madd x10,x12,x12,x10
M .L1F
A5 10,61
l 10,.L1C
F5
M .L1E
.LP:
J 8,312
AW zr,76
f 9,19,48
E 8,8
A 15,1
A 10,96
Q 8,64
J 16,2296
J 11,2284
.L1G:
Ae 8,zr,12
C 13,zr
A 14,1
.L1H:
k 23,13,10,19
N 24,9,25,8
N 26,12,27,14
c 17,0,23
G 1,2,23,16
G 3,4,23,32
G 5,6,23,48
G 7,21,23,64
ldp x22,x23,[x23,#80]
.L1I:
G 28,30,24,-48
A6 27
C3 28,17
W 28,30,0
G 30,20,24,-32
W 28,30,1
Cy 20,2,28
G 28,30,24,-16
W 20,28,3
W 20,30,4
c 28,30,24
W 20,28,5
W 20,30,6
G 28,30,24,16
W 20,28,7
W 20,30,21
G 28,30,24,32
E 24,96
W 20,28,22
W 20,30,23
Ap 20,16,25
E 25,8
Ap 20,16,26
E 26,96
M .L1I
E 13,1
E 14,1
E 12,8
F 13,12
E 8,96
M .L1H
C 8,zr
.L1J:
strb w8,[x11,x8]
A9 8,1,12
M .L1J
D 3,zr
A 22,4095
J 23,120
P 28,4611686018427387903
.L1K:
C 8,zr
A 12,1
.L1L:
t 13,11,12
C 17,8
Aa 14,13,10,16
CW 14,13,3
.L1M:
t 0,11,17
Aa 1,0,10,16
CW 1,0,3
I 1,14
A3 .L1N
f 1,17,1
d 2,11,17
A2 17,1
F 1,1
strb w0,[x2,#1]
q .L1M
C 14,zr
b .L1O
.L1N:
f 14,17,1
.L1O:
E 12,1
E 8,1
strb w13,[x11,w14,sxtw]
F 12,12
M .L1L
ldrb w8,[sp,#2295]
Aa 12,8,10,16
ldr x8,[x12,x8,lsl #3]
cmp x8,#1,lsl #12
S .LN
Aw 8
A 12,129
D 1,zr
AK 8,12
stp w3,w8,[sp,#80]
A 3,1
.L1P:
t 7,11,3
C 6,zr
D 8,zr
orr w26,w1,w22
EF 12,7,1
lsl w4,w15,w7
Ac 27,7,3
Z 5,16,12,5
Z 30,19,12,5
r 25,5,7,3
.L1Q:
t 13,11,6
lsl w12,w15,w13
orr w12,w12,w4
tst w12,w26
V .L2
Aa 24,13,10,16
r 14,24,13,3
F 14,1
S .Lq
I 14,25
AP .L2
r 21,5,13,3
F 21,0
E2 12,21
cmp x12,x14,lsr #1
AM .L2
j 0,14,58
j 17,14,1
l 0,.Ls
d 0,17,14
I 12,0
y .Ls
j 0,25,58
l 0,.Ls
EC 12,25,1
R 12,14
FK
S .L1V
c 13,0,30
c 14,17,8
s 13,14
G 14,20,8,16
C9 17,0
G 2,0,30,16
m 13,17,30
x 13,2,14
x 14,0,20
Cn 17,20,30,32,13,14,16,0,2,8
Cn 17,20,30,48,13,14,32,0,2,8
Cn 17,20,30,64,13,14,48,0,2,8
FN
x 13,17,0
C9 8,2
FZ
x 8,14,17
x 13,2,0
FY
x 8,14,17
x 13,2,0
Cn 14,2,5,32,8,13,16,17,0,24
Cn 14,2,5,48,8,13,32,17,0,24
Cn 14,2,5,64,8,13,48,17,0,24
FT
C9 14,17
C9 8,0
b .L1W
.Ls:
j 0,14,56
l 0,.Lt
Z 0,17,14,1
I 12,0
q .Lt
j 0,25,56
l 0,.Lt
EC 12,25,2
CY 12,14,2
FK
S .L1Y
C 13,zr
.L1T:
n 14,8,13
n 17,30,13
EC 14,17,1
Ap 14,30,13
A9 13,8,96
M .L1T
C 8,zr
.L1U:
n 13,24,8
n 14,5,8
EC 13,14,1
F3
M .L1U
b .L0S
.Lt:
AG 17,12
I 14,17
y .L2
Q 27,104
CE 27,17,14
j 17,14,52
F 21,0
AW 22,100
cneg x22,x27,lt
l 17,.LQ
j 17,25,52
F 27,15
ccmp x17,#0,#0,ls
M .LQ
h 17,27,14
EC 12,17,1
Cy 12,27,25
F 12,1
ccmp x12,x25,#0,ge
S .L1X
b .Lu
.L1V:
c 13,0,30
c 14,17,8
R 13,14
G 14,20,8,16
AG 17,0
G 2,0,30,16
m 13,17,30
d 13,2,14
d 14,0,20
Cp 17,20,30,32,13,14,16,0,2,8
Cp 17,20,30,48,13,14,32,0,2,8
Cp 17,20,30,64,13,14,48,0,2,8
FN
d 13,17,0
AG 8,2
FZ
d 8,14,17
d 13,2,0
FY
d 8,14,17
d 13,2,0
Cp 14,2,5,32,8,13,16,17,0,24
Cp 14,2,5,48,8,13,32,17,0,24
Cp 14,2,5,64,8,13,48,17,0,24
FT
AG 14,17
AG 8,0
.L1W:
T 14,8,5,80
F4
A8 12,5,7,3
b .Lv
.LQ:
h 12,22,14
AY 0,22,63
AY 20,21,63
v 17,22,14
subs x12,x12,x21,lsl #1
W 17,0,14
v 2,12,22
CP 0,12,2
extr x2,x20,x21,#63
C3 12,22
sbc x17,x17,x2
C3 17,22
AX 12,25
adc x17,x0,x17
F 12,1
Ec 17
S .Lu
I 12,25
Ec 17
AP .Lu
.L1X:
A4 17,84
Aw 14
AW 1,60
AK 14,17
Af 17,27
lsr w14,w14,#1
C1 14,17
A0 14,64
O 14,60
y .L0T
Aa 20,13,10,19
c 13,14,30
orr w26,w26,w4
c 8,17,20
G 0,2,20,16
AF 8,22,13
Q 8,48
A1 8,17,22,14
G 14,17,30,16
o 14,0,22
Q 8,40
A1 8,2,22,17
G 17,0,20,32
G 2,27,30,32
Q 8,32
A1 8,17,22,2
G 2,28,30,48
Q 8,24
A1 8,0,22,27
G 17,0,20,48
A1 27,17,22,2
Q 8,16
A1 8,0,22,28
G 28,1,30,64
Q 8,8
G 0,8,20,64
AF 8,22,1
o 28,0,22
str x8,[sp]
G 8,1,20,80
G 20,23,30,80
A1 25,8,22,20
c 8,13,5
A1 21,1,22,23
c 20,23,24
A1 2,20,22,8
A1 1,23,22,13
G 20,23,24,16
G 8,13,5,16
u 21,30,88
A1 0,20,22,8
L 8,48
str x8,[x30]
L 8,40
A1 17,23,22,13
G 20,23,24,32
m 2,1,5
T 8,14,30,8
L 8,32
X 2,24,80
u 8,30,24
G 8,13,5,32
A1 14,20,22,8
L 8,24
T 0,17,5,16
X 17,24,88
u 8,30,32
L 8,16
o 13,23,22
G 20,23,24,48
T 8,27,30,40
L 8,8
T 8,28,30,56
G 27,8,5,48
AF 20,22,27
ldr x27,[sp]
T 14,13,5,32
P 28,4611686018427387903
T 27,25,30,72
G 27,21,24,64
o 8,23,22
G 23,25,5,64
A1 1,21,22,25
G 0,21,5,80
o 23,27,22
T 20,8,5,48
A 8,1
o 0,2,22
A1 13,17,22,21
T 23,1,5,64
J 23,120
T 0,13,5,80
A8 12,5,7,3
b .L0Z
.Lu:
A4 22,100
L 27,104
.L2:
C 12,25
.Lv:
E 6,1
C 25,12
I 6,3
M .L1Q
b .L11
.L1Y:
C 13,zr
.L1Z:
n 14,8,13
n 17,30,13
Aq 14,17,1
Ap 14,30,13
A9 13,8,96
M .L1Z
C 8,zr
.L0R:
n 13,24,8
n 14,5,8
Aq 13,14,1
F3
M .L0R
.L0S:
A8 12,5,7,3
F4
b .Lv
.L0T:
Aa 14,13,10,16
L 27,104
C 17,zr
.L0U:
I 27,17
M .L0V
A8 12,23,7,3
b .L0W
.L0V:
n 0,14,17
h 1,0,22
F6 2,0,22,5,17,20,63,1,28
P 20,9223372036854775806
EE 1
I 20,2
ngcs xzr,x1
w .L10
Ap 0,23,17
.L0W:
A9 17,8,96
M .L0U
Cw 13,10,19
c 17,0,30
G 21,23,30,32
C 8,zr
G 24,25,30,48
c 14,1,13
G 27,28,30,64
AF 14,22,17
G 17,20,13,16
o 0,1,22
G 1,2,30,16
AF 17,22,1
A1 1,20,22,2
G 2,20,13,32
m 14,0,30
X 0,13,80
AF 2,22,21
AF 20,22,23
G 21,23,13,48
T 17,1,30,16
G 17,1,30,80
o 17,0,22
AF 21,22,24
T 2,20,30,32
AF 23,22,25
G 24,25,13,64
Cx 13,88
AF 24,22,27
A1 14,25,22,28
T 21,23,30,48
J 23,120
AF 13,22,1
T 24,14,30,64
T 17,13,30,80
.L0X:
n 13,23,8
F3
M .L0X
F4
P 28,4611686018427387903
.L0Z:
A4 22,100
A4 1,60
L 27,104
b .Lv
.L10:
A4 22,100
A4 1,60
b .L2
.L11:
z 8,.L13
Z 8,16,7,3
C 12,zr
.L12:
n 13,5,12
A9 12,8,96
str x13,[x8],#96
M .L12
orr w1,w4,w1
.L13:
A9 3,1,12
M .L1P
A4 3,80
z 1,.LN
A0 3,1
D 22,1
O 3,24
M .L1K
.LN:
C 8,zr
J 12,1708
.L14:
t 14,11,8
C 13,zr
D 15,zr
Cw 14,10,19
.L15:
r 16,14,13,3
F 16,0
E2 17,16
A5 17,21
l 17,.Lq
O 16,0
CG 16,12,13,2
E 13,1
cneg w16,w16,mi
F 13,12
orr w15,w16,w15
M .L15
A 13,48
J 14,1708
E 12,48
CP 13,8,14
clz w14,w15
J 15,1608
A8 13,15,8,3
A 13,32
C1 13,14
J 14,1560
CG 13,14,8,2
A9 8,1,12
M .L14
A4 25,76
N 24,9,8,zr
J 9,408
J 10,312
.L16:
Ek 10
E 9,96
F 8,96
M .L16
ER
D 3,zr
J 20,312
Q zr,112
EW
AZ 0,.L1
ER
A 3,1
EW
z 0,.L1a
.L1:
O 25,2
V .Lq
N 8,zr,12,19
C 9,24
A 15,1
A 10,96
J 16,2296
J 11,2284
.L18:
J 13,1608
C 14,zr
CW 13,8,3
.L19:
ldrsw x17,[x13,x14,lsl #2]
A8 17,12,14,3
A9 14,1,12
M .L19
E 8,1
E 12,96
F 8,12
M .L18
A4 8,76
A0 8,1
AW 8,76
b .L1G
.L1a:
A 22,1
D 26,zr
D 23,22
.L1b:
sxtw x27,w23
EK 21,20,23,3
P 9,-2147483649
P 10,-4294967298
i 28,27,1
r 8,21,28,3
AG 9,8
I 9,10
y .L1c
FP
D 4,28
Ff
r 8,21,28,3
.L1c:
Ce 10,8
J 13,216
r 9,13,28,3
smulh x11,x8,x8
CK 10,11,32
r 11,13,27,3
h 12,10,9
smulh x10,x10,x9
CN 10,12,32
AG 10,11
F 10,1
S .L1
p 12,10,9
P 13,36028797018963967
I 12,13
q .L1f
A 12,500
A 13,401
E6 12,10
E6 13,9
I 12,13
S .L1g
.L1e:
O 27,11
C6 23,27,1
V .Lo
AA 27,22
S .Lo
ER
D 3,23
EW
D 22,23
AZ 0,.L1
b .Lo
.L1f:
A 13,500
A 15,401
v 12,10,13
E6 13,10
EY 14,9,15
I 13,14
Ag 12,15
AP .L1e
.L1g:
A0 26,1
O 26,900
y .L1
J 15,1608
Af 14,10
J 17,1560
r 12,15,27,3
r 13,15,28,3
J 16,312
A8 12,15,28,3
A 12,34
J 20,312
A8 13,15,27,3
subs w13,w12,w14
EA 14,17,27
csel w13,wzr,w13,lo
r 12,16,28,3
EA 15,17,28
CG 14,17,28,2
Ay 14,10,13
A8 21,16,28,3
CG 15,17,27,2
A8 12,16,27,3
U 14,.L1
asr x15,x9,x13
A 16,2147483647
I 15,16
q .L1h
C4 15,32
EP 15,14
b .L1i
.L1h:
sdiv x15,x9,x10
A 16,67108863
I 15,16
q .L1
A1 16,15,10,9
asr x16,x16,x13
C4 16,32
EP 16,14
Aq 15,16,32
.L1i:
F 15,1
S .L1
v 16,15,8
AY 17,8,63
AA 27,22
h 0,15,8
madd w15,w15,w17,w16
CN 15,0,32
AP .L1k
L 16,64
sxtw x17,w22
CY 16,27,3
s 17,27
.L1j:
Ck 0,16,8
A6 17
r 1,0,27,3
r 4,0,28,3
h 2,1,8
smulh x3,x1,x8
CK 2,3,32
C9 2,4
A8 2,0,27,3
h 3,2,15
smulh x4,x2,x15
CK 3,4,32
R 1,3
A8 1,0,28,3
M .L1j
.L1k:
asr x8,x11,x13
A8 15,12,28,3
C4 8,32
EP 8,14
h 11,8,9
smulh x8,x8,x9
J 9,216
A8 10,9,28,3
CN 8,11,32
A8 8,9,27,3
F 8,1
S .L1l
P 8,4398046511103
P 9,8796093022207
AG 8,15
I 8,9
and w8,w26,#0xff
ccmp w8,#0,#4,lo
M .LO
.L1l:
tbnz w22,#31,.LO
D 23,zr
C6 21,22,1
.L1m:
ER
D 3,23
EW
AZ 0,.L1
A0 23,1
AA 21,23
M .L1m
.LO:
O 27,1
csinc w23,w28,wzr,gt
.Lo:
O 23,12
S .L1b
C 21,zr
A 27,1
.L1n:
r 22,20,27,3
C 23,21
.L1o:
r 8,22,23,3
P 9,-2147483649
R 8,9
P 9,-4294967298
I 8,9
y .L1p
FP
D 4,23
Ff
.L1p:
f 8,23,1
A2 23,1
F 8,1
q .L1o
E 27,1
E 21,1
F 27,12
M .L1n
N 8,zr,9,19
.L1q:
J 10,1608
C 11,zr
CW 10,8,3
.L1r:
ldrsw x12,[x10,x11,lsl #2]
A8 12,9,11,3
A9 11,1,12
M .L1r
F5
M .L1q
A4 9,116
L 0,88
D 8,26
J 1,1608
C 2,19
u 8,19,3664
u 9,19,3672
bl bareiss_verify_and_polish
z 0,.Lr
b .L1
.L3X:
Zs s4_prered_lll_w17,.L3X
Zf p0a_lagrange_i128
Az 432
K 22,21,400
J 21,128
K 20,19,416
N 20,0,19,zr
K 29,30,336
J 29,336
K 28,27,352
K 26,25,368
K 24,23,384
Q 0,16
.L2v:
F 19,192
V .L2F
Ae 0,20,1
F9
d 8,21,19
E 19,16
E 20,96
m 0,1,8
b .L2v
.L2F:
D 8,zr
J 10,128
J 26,32
P 28,2305843009213693950
.L2G:
O 8,8
V .L2C
L 19,16
C 23,zr
stp w8,wzr,[sp]
.L2H:
F 23,12
V .L2B
A 8,96
L 20,16
C 25,zr
CP 8,23,20
Q 8,8
Z 8,10,23,4
Q 8,24
.L2I:
F 25,12
V .L2A
I 23,25
V .L8
Z 8,10,25,4
c 22,21,8
p 8,22,21
U 8,.L8
L 8,24
c 27,24,8
I 22,27
Ag 21,24
AC .L8
H 0,8,8
A 9,96
k 1,25,9,8
F9
N 2,22,3,21
bl round_div_i128
U 0,.L00
C 8,zr
P 13,1152921504606846975
.L2w:
F 8,96
V .L2x
n 9,20,8
h 10,9,0
F6 11,9,0,19,8,12,63,10,13
EE 10
I 28,11
ngcs xzr,x10
w .L00
Ek 26
b .L2w
.L00:
J 10,128
.L8:
E 25,1
E 20,96
b .L2I
.L2x:
J 0,32
J 1,32
F9
I 0,27
J 10,128
sbcs xzr,x1,x24
AC .L8
C 8,zr
.L2y:
F 8,96
V .L2z
n 9,26,8
Ek 19
b .L2y
.L2z:
L 9,24
A 8,1
AW 8,4
m 0,1,9
b .L8
.L2A:
E 23,1
E 19,96
b .L2H
.L2B:
ldp w8,w9,[sp]
A0 8,1
AZ 9,.L2G
.L2C:
C 10,zr
J 8,128
.L2D:
C 9,10
F 10,12
V .L2E
Z 10,8,9,4
ldp x11,x10,[x10]
orr x11,x10,x11,lsr #61
f 10,9,1
U 11,.L2D
.L2E:
H 20,19,416
F 9,12
H 22,21,400
csetm w0,lo
H 24,23,384
H 26,25,368
H 28,27,352
H 29,30,336
C0 432
Y
.L3Y:
Zs p0a_lagrange_i128,.L3Y
Zf gso_row_i32
ldr w8,[x4]
A0 8,1
O 8,1536
str w8,[x4]
AM .L2P
A 0,-1
Y
.L2P:
Az 192
EK 9,0,3,3
EK 8,1,3,3
O 3,0
Q 30,96
K 28,27,112
K 26,25,128
K 24,23,144
K 22,21,160
K 20,19,176
A3 .L2L
E3 19,10,9
e 11,12,9,8
e 14,13,9,16
e 6,5,9,24
e 4,17,9,32
e 16,15,9,40
C 7,zr
D 20,3
Cg 21
A 22,2147483647
A 23,-2
.L2R:
r 25,0,7,3
E3 26,27,25
smull x26,w26,w19
g 26,27,10
e 28,27,25,8
g 26,28,11
g 26,27,12
e 28,27,25,16
g 26,28,14
g 26,27,13
e 28,27,25,24
g 26,28,6
g 26,27,5
e 28,27,25,32
g 26,28,4
ldpsw x28,x25,[x25,#40]
g 26,27,17
g 26,28,16
smaddl x25,w25,w15,x26
C4 25,16
U 7,.L2T
r 26,1,7,3
C 27,zr
.L2S:
r 28,26,27,3
r 30,21,27,3
E 27,1
I 7,27
EY 24,30,28
CK 24,28,32
s 25,24
M .L2S
.L2T:
r 26,2,7,3
A8 25,21,7,3
F 26,1
S .Ly
d 24,25,22
I 24,23
y .L2J
Ac 24,25,32
sdiv x25,x24,x26
b .L2K
.L2J:
sdiv x27,x25,x26
F 27,0
E2 24,27
A5 24,26
l 24,.Ly
A1 24,27,26,25
Af 25,26
A 28,34
C9 25,28
asr x28,x24,x25
lsr x25,x26,x25
C4 24,32
C4 28,32
EP 24,26
A5 26,31
F 26,0
sdiv x25,x28,x25
csel x24,x25,x24,ne
Z 25,24,27,32
.L2K:
A8 25,8,7,3
E 7,1
I 7,20
M .L2R
b .L2M
.L2L:
e 10,11,9,4
e 12,14,9,12
e 13,6,9,20
e 5,4,9,28
e 17,16,9,36
ldrsw x15,[x9,#44]
.L2M:
ldrsw x9,[x9]
O 3,1
smull x9,w9,w9
AE 9,10
AE 9,11
AE 9,12
AE 9,14
AE 9,13
AE 9,6
AE 9,5
AE 9,4
AE 9,17
AE 9,16
AE 9,15
C4 9,16
S .L2O
D 10,3
Cg 11
.L2N:
Ck 12,8,8
A6 10
Ck 13,11,8
EY 14,13,12
CN 12,14,32
s 9,12
M .L2N
.L2O:
F 9,1
S .Ly
D 0,zr
str x9,[x2,w3,sxtw #3]
b .L2Q
.Ly:
A 0,-1
.L2Q:
H 20,19,176
L 30,96
H 22,21,160
H 24,23,144
H 26,25,128
H 28,27,112
C0 192
Y
.L47:
Zs gso_row_i32,.L47
Zf size_reduce_kj
D 10,3
ldr w11,[x5]
ldr x3,[x2,w3,sxtw #3]
A0 11,1
EK 7,3,4,3
O 11,2400
str w11,[x5]
AM .L30
.L2U:
A 0,-1
Y
.L30:
i 11,7,1
C 9,0
D 6,4
A5 11,31
C 8,1
ldr x0,[x0,w10,sxtw #3]
EK 1,9,4,3
ldr x4,[x2,w4,sxtw #3]
F 11,2
y .L35
FX
AK 9,11
str w9,[x0]
E8 9,1,4,12,0
CX 11,12,0,8
E8 9,1,8,11,0
E8 9,1,12,12,0
Em 11,12,0,16,9,1,20
Em 11,12,0,24,9,1,28
Em 11,12,0,32,9,1,36
Em 11,12,0,40,9,1,44
S .L33
D 9,6
C 11,3
.L32:
FR
C9 12,13
str x12,[x11],#8
M .L32
.L33:
FE
P 11,-4294967296
FG
.L34:
F0 12,0,11,4,48,9
M .L34
b .L2Y
.L35:
P 9,-8589934592
A7 9,32768,16
I 7,9
w .L31
FX
add w9,w11,w9
str w9,[x0]
E9 9,1,4,12,0
CX 11,12,0,8
E9 9,1,8,11,0
E9 9,1,12,12,0
En 11,12,0,16,9,1,20
En 11,12,0,24,9,1,28
En 11,12,0,32,9,1,36
En 11,12,0,40,9,1,44
S .L2W
D 9,6
C 11,3
.L2V:
FR
AG 12,13
str x12,[x11],#8
M .L2V
.L2W:
FE
P 11,4294967296
FG
.L2X:
F0 12,0,11,4,48,9
M .L2X
.L2Y:
lsr w11,w9,#21
AZ 11,.L2U
clz w9,w9
A 11,32
AK 9,11
b .L2Z
.L01:
A0 9,1
.L2Z:
D 0,zr
str w9,[x8,w10,sxtw #2]
Y
.L31:
C 2,8
D 5,10
b size_reduce_general
.L48:
Zs size_reduce_kj,.L48
Zf bareiss_verify_and_polish
Ea
Az 1280
N 19,2,21,1
Ae 9,zr,8
f 15,2,1152
J 10,400
.L36:
n 11,21,9
E3 12,13,11
smull x12,w12,w12
AE 12,13
e 14,13,11,8
F8
e 14,13,11,16
F8
e 14,13,11,24
F8
e 14,13,11,32
AE 12,14
ldpsw x14,x11,[x11,#40]
AE 12,13
AE 12,14
smaddl x11,w11,w11,x12
F 11,1
S .L0
Ap 11,10,9
I 11,8
E 9,8
csel x8,x11,x8,gt
F 9,96
M .L36
L 10,400
A 27,1
u zr,19,1160
u 27,19,1152
Aw 8
A 11,64
AY 9,10,63
u 10,19,1168
J 24,496
AK 8,11
Q 10,344
f 10,19,1168
u 9,19,1176
f 7,19,1360
f 28,19,1568
Ak 9,21
AW 8,180
f 8,24,96
Q 15,192
f 25,19,1552
A 4,1568
K 0,10,32
A 5,11
C 23,25
E3 10,11,9
e 12,13,9,8
e 14,15,9,16
e 16,17,9,24
e 0,1,9,32
e 2,3,9,40
Q 8,216
f 8,24,40
A 9,192
Q 8,200
A 8,2
C 22,28
K 8,7,328
D 8,27
Q 8,352
K 11,10,144
K 13,12,128
K 15,14,112
K 17,16,96
K 1,0,80
K 3,2,64
K 25,28,48
.L3j:
r 8,21,27,3
K 5,4,160
k 4,27,9,7
A 26,1
Q 27,320
E3 9,5,8
K 5,9,304
smull x9,w10,w9
e 10,6,8,8
g 9,11,5
Q 4,360
K 6,10,288
g 9,12,10
e 10,11,8,16
g 9,13,6
K 11,10,272
g 9,14,10
e 10,12,8,24
g 9,15,11
K 12,10,256
g 9,16,10
e 10,11,8,32
g 9,17,12
K 11,10,240
g 9,0,10
e 10,12,8,40
smaddl x8,w1,w11,x9
g 8,2,10
K 12,10,224
g 8,3,12
AY 9,8,63
m 8,9,4
f 8,27,1
Q 8,208
Z 8,24,27,6
Q 8,184
.L3n:
I 26,27
AC .L3u
r 8,21,26,3
H 12,11,304
E3 9,10,8
smull x9,w9,w11
g 9,10,12
H 12,13,288
e 11,10,8,8
g 9,11,13
g 9,10,12
H 12,14,272
e 11,10,8,16
g 9,11,14
g 9,10,12
H 12,15,256
e 11,10,8,24
g 9,11,15
g 9,10,12
L 12,248
e 11,10,8,32
g 9,11,12
L 12,240
ldpsw x11,x8,[x8,#40]
g 9,10,12
L 10,232
g 9,11,10
L 10,224
smaddl x8,w8,w10,x9
b .L3z
.L3u:
J 8,400
CW 8,27,3
.L3z:
A 9,192
H 11,14,344
E6 9,26
smulh x10,x8,x11
C3 8,11
L 11,360
ldr x9,[x7,x9]
ldr x11,[x11]
h 12,9,11
smulh x9,x9,x11
subs x4,x8,x12
Am 5,10,9
AA 26,14
csel w8,w26,w14,lt
O 8,2
S .L3a
AA 14,26
L 10,216
C 8,zr
csel w9,w14,w26,lt
ubfiz x9,x9,#4,#32
A2 9,16
.L37:
d 11,19,8
n 12,22,8
n 13,28,8
Cx 11,1184
E6 11,4
o 11,13,12
Z 12,24,8,2
ldr w12,[x12,#112]
z 12,.L38
X 13,10,8
tst x13,x11
M .L0
lsr x11,x11,x12
Ak 13,10
E6 11,13
CR 11,12
asr x4,x11,x12
b .L39
.L38:
Ak 12,10
h 4,12,11
.L39:
E 8,16
E 10,64
I 9,8
M .L37
AY 5,4,63
.L3a:
cmp x26,w14,sxtw
A3 .L3e
sxtw x20,w14
L 8,200
Z 27,8,20,6
.L3b:
CA 8,27,12
O 8,2
M .L3c
Z 8,19,20,4
Z 11,23,20,4
Z 12,25,20,4
X 9,8,1168
Cx 8,1176
Ak 13,12
v 10,9,4
W 10,9,5
C3 9,4
k 14,8,4,10
c 8,10,11
v 11,13,8
CP 10,13,11
X 11,12,8
h 12,13,8
Cy 11,8,10
CA 8,27,8
subs x10,x9,x12
Am 9,14,11
z 8,.L3d
Ak 11,27
tst x11,x10
M .L0
neg w11,w8
lsr x10,x10,x8
lsl x11,x9,x11
lsr x9,x9,x8
C5 10,11
G 12,11,27,-24
v 13,12,10
h 4,12,10
CP 9,12,13
W 9,11,10
CR 9,8
asr x5,x9,x8
b .L02
.L3c:
Z 8,19,20,4
Z 9,23,20,4
Z 10,25,20,4
i 0,27,40
A 24,-1
X 3,8,1176
X 2,8,1168
c 6,7,9
c 8,9,10
J 10,384
Q 10,24
AW 24,16
F2 8,9,0,.L05
H 4,5,384
b .L02
.L3d:
ldur x8,[x27,#-24]
v 11,8,10
h 4,8,10
CP 9,8,11
ldur x11,[x27,#-16]
k 5,11,10,9
.L02:
E 20,1
E 27,64
I 20,26
S .L3b
.L3e:
L 27,320
L 7,336
J 24,496
I 26,27
AC .L3f
L 8,360
CY 8,26,4
m 4,5,8
b .L03
.L3f:
F 4,1
Ec 5
S .L0
L 9,192
L 8,208
F 27,11
Aq 8,9,4
m 4,5,8
V .L03
Z 8,9,27,4
Af 9,5
Af 10,4
L 20,184
F 5,0
A4 5,180
c 2,3,8
A 8,128
C1 8,9
A 9,64
C 0,20
C1 9,10
D 6,zr
Ca 4,9,8
Fp
L 9,352
cmp x27,w9,uxtw
M .L3g
CA 8,20,52
O 8,1
L 8,208
csel w9,w8,w9,eq
Q 9,352
.L3g:
L 7,336
.L03:
L 8,328
E 26,1
E 28,192
E 25,192
I 26,8
M .L3n
H 5,4,160
N 8,5,9,4
.L3h:
d 10,19,9
subs x8,x8,#1
E 9,16
EN zr,10
M .L3h
L 8,328
H 11,10,144
H 13,12,128
E 22,192
H 15,14,112
E 8,1
H 17,16,96
E 23,192
H 1,0,80
F 8,13
H 3,2,64
E 4,208
H 25,28,48
A2 5,1
L 27,208
A 9,192
Q 8,328
M .L3j
A 8,1360
.L3i:
d 9,19,8
A9 8,16,1552
EN zr,9
M .L3i
f 8,19,1360
A 9,1
A 13,192
AW zr,360
Q 8,320
.L3k:
subs w21,w9,#1
K 21,9,344
S .L3r
A 8,96
D 14,9
Aa 28,9,8,19
Q 14,328
Aa 20,21,8,19
L 8,320
Aa 27,21,13,8
umaddl x8,w9,w13,x8
Q 8,312
.L3l:
L 8,336
umaddl x8,w14,w13,x8
Z 26,8,21,4
c 25,24,26
p 8,25,24
U 8,.L04
L 8,40
C7 9,24,63,10
CY 8,21,4
c 23,22,8
eor x8,x25,x24,asr #63
Eg 8,24,63
extr x11,x22,x23,#1
j 12,22,1
Cf 9,10
I 11,8
sbcs xzr,x12,x9
AC .L04
N 0,25,1,24
N 2,23,3,22
bl round_div_i128
U 0,.L3q
F 0,0
A 8,16777216
A 14,268435455
E2 10,0
A 15,536870910
I 10,8
y .L0
FU
C 8,zr
.L3m:
n 9,20,8
h 11,9,0
F6 12,9,0,28,8,13,63,11,14
EE 11
I 15,12
ngcs xzr,x11
w .L0
Ek 28
F 8,96
M .L3m
AY 8,0,63
F 21,1
S .L3p
L 1,312
C 9,zr
Aw 10
A 16,128
A 17,64
.L3o:
Z 12,27,9,4
ldp x12,x11,[x12]
eor x13,x12,x11,asr #63
C7 14,11,63,15
Eg 13,11,63
sbcs x14,x15,x14
Aw 14
Aw 13
AK 14,16
AK 13,17
csel w13,w13,w14,eq
C1 13,10
E5 13,61
cmn w13,#125
w .L0
v 13,12,0
Z 14,1,9,4
E 9,1
W 13,12,8
C3 12,0
Cy 11,0,13
c 13,15,14
C2 12,13
Cf 11,15
I 21,9
m 12,11,14
M .L3o
c 25,24,26
.L3p:
v 9,23,0
CP 8,23,9
h 9,23,0
W 8,22,0
C2 9,25
Cf 8,24
m 9,8,26
.L3q:
L 14,328
A 13,192
.L04:
F 21,0
A2 21,1
A2 20,96
A2 27,192
q .L3l
.L3r:
L 21,352
H 8,22,336
g 8,21,13
L 13,192
sxtw x10,w21
add x9,x13,w22,sxtw #4
f 20,10,1
add x11,x13,w21,sxtw #4
add x8,x8,w22,sxtw #4
c 0,1,9
Z 9,13,20,4
ldp x8,x12,[x8]
c 2,3,11
c 4,5,9
EG 8,12,63
C7 10,12,63,11
E0 6,8,12,63
J 8,368
Am 7,11,10
Q 8,8
J 8,384
str x8,[sp]
bl lovasz_45_fast
AZ 0,.L3s
FU
H 2,3,384
C 0,19
H 4,5,368
D 1,21
bl bareiss_polish_swap
AZ 0,.L0
O 21,1
csinc w20,w22,wzr,gt
.L3s:
O 20,12
D 9,20
A 13,192
S .L3k
X 8,19,1152
X 9,19,1160
A4 10,360
eor x8,x8,#0x1
mov w10,w10
Ar 8,9
u 10,19,3680
l 8,.L0
L 9,32
X 10,19,1352
X 11,19,1344
umulh x8,x9,x9
EM 9
I 10,8
ccmp x11,x9,#0,eq
M .L0
C 8,zr
f 9,19,1168
.L3t:
d 10,9,8
ldp x11,x10,[x10]
F 11,1
Ec 10
S .L0
A9 8,16,192
M .L3t
A4 8,360
z 8,.L3y
f 8,19,1168
f 9,19,1552
A 10,1
.L3v:
C 11,zr
.L3w:
Z 12,9,11,4
Z 16,8,11,4
ldp x12,x13,[x12]
EG 12,13,63
C7 14,13,63,15
Eg 12,13,63
Am 13,15,14
c 14,15,16
CN 13,12,63
E4 14,12,1
Ag 15,13
w .L0
E 11,1
I 10,11
M .L3w
E 10,1
E 9,192
F 10,12
M .L3v
C 1,zr
f 21,19,1184
f 22,19,1552
P 23,-11
A 0,1
.L3x:
ldp x9,x8,[x22],#208
G 20,19,21,-16
ldp x4,x5,[x21],#16
EG 9,8,63
C7 10,8,63,11
N 2,20,3,19
stp xzr,xzr,[sp]
E0 6,9,8,63
Am 7,11,10
bl lovasz_45_fast
z 0,.L0
adds x23,x23,#1
N 0,20,1,19
w .L3x
.L3y:
D 24,zr
b .L05
.L0:
A 24,-1
.L05:
D 0,24
C0 1280
E7
Y
.L49:
Zs bareiss_verify_and_polish,.L49
Zf dot12_i128
Ae 10,zr,8
C 9,zr
.L3A:
F 10,96
V .L3B
n 11,0,10
n 12,1,10
E 10,8
EY 13,12,11
adds x8,x13,x8
adc x9,x11,x9
b .L3A
.L3B:
N 0,8,1,9
Y
.L4a:
Zs dot12_i128,.L4a
Zf round_div_i128
C 8,0
p 9,0,1
C 0,zr
U 9,.L3D
CZ 29,30,-80
K 22,21,48
C 21,3
p 9,2,3
K 20,19,64
C 20,2
Cg 29
Q 25,16
K 24,23,32
U 9,.LA
EG 8,1,63
C7 11,1,63,12
extr x9,x21,x20,#1
j 10,21,1
C 19,1
Eg 8,1,63
Cf 11,12
I 9,8
Ag 10,11
AC .Lz
adds x12,x9,x20
adc x13,x10,x21
I 12,8
Ag 13,11
AC .L3H
adds x22,x9,x8
adc x23,x10,x11
l 23,.L3I
CE 8,22,20
.L3G:
F 19,0
cneg x0,x8,lt
b .LA
.L3H:
F 19,0
P 8,-1
cneg x0,x8,ge
b .LA
.L3I:
Af 8,21
A 9,128
Af 10,20
A 11,64
AK 8,9
F 21,0
sub w9,w11,w10
Af 10,23
csel w8,w9,w8,eq
Ax 9,8,10
O 9,69
w .Lz
subs w8,w8,#32
N 0,22,1,23
csel w24,wzr,w8,lo
D 2,24
bl u128_shr
l 1,.Lz
C 25,0
N 0,20,1,21
D 2,24
bl u128_shr
f 8,0,1
udiv x8,x25,x8
v 9,20,8
h 10,20,8
W 9,21,8
.L3C:
I 22,10
sbcs xzr,x23,x9
AC .L3E
AR 10,20
A2 8,1
sbc x9,x9,x21
b .L3C
.Lz:
C 0,zr
.LA:
H 20,19,64
L 25,16
H 22,21,48
H 24,23,32
Cu 29,30,80
.L3D:
Y
.L3E:
C2 10,22
Cf 9,23
.L3F:
I 10,20
sbcs xzr,x9,x21
w .L3G
AR 10,20
E 8,1
sbc x9,x9,x21
b .L3F
.L4b:
Zs round_div_i128,.L4b
Zf u128_shr
z 2,.L3M
O 2,127
AM .L3J
C 0,zr
b .L3K
.L3J:
O 2,64
w .L3L
Ay 0,1,2
.L3K:
C 1,zr
Y
.L3L:
Ac 8,1,1
D 9,2
mvn w10,w2
lsr x9,x0,x9
lsr x1,x1,x2
CR 8,10
p 0,8,9
.L3M:
Y
.L4c:
Zs u128_shr,.L4c
Zf row_max_bl32
C 9,zr
D 8,zr
.L3N:
F0 10,0,9,4,48,8
M .L3N
clz w8,w8
A 9,32
sub w0,w9,w8
Y
.L4d:
Zs row_max_bl32,.L4d
Zf size_reduce_general
CZ 29,30,-96
A 8,-2147483648
A 9,-2147483648
tst x7,#0x8000000000000000
s 8,7
AG 9,7
K 28,27,16
neg x8,x8,lsr #32
A5 9,32
K 26,25,32
K 24,23,48
Cg 29
csel x27,x8,x9,ne
K 22,21,64
K 20,19,80
U 27,.L3W
F 27,0
C 26,0
A 9,64
E2 8,27
ldr w0,[x2,w6,sxtw #2]
C 20,7
Aw 8
D 19,6
D 23,5
sub w28,w9,w8
N 22,4,21,3
Ax 8,0,28
N 24,2,25,1
O 8,22
S .L3S
C 0,25
bl row_max_bl32
Ax 8,0,28
str w0,[x24,w19,sxtw #2]
O 8,22
y .L3V
.L3S:
C 8,zr
.L3T:
F 8,48
V .L3U
ldr w9,[x25,x8]
ldr w10,[x26,x8]
msub w9,w9,w27,w10
str w9,[x26,x8]
E 8,4
b .L3T
.L3U:
ldr w8,[x24,w23,sxtw #2]
Ax 9,0,28
AA 8,9
csel w8,w8,w9,gt
O 8,19
A3 .L3O
C 0,26
bl row_max_bl32
O 0,21
AM .L3P
.L3V:
A 0,-1
b .L06
.L3W:
D 0,zr
b .L06
.L3O:
C6 0,8,1
.L3P:
bic w8,w19,w19,asr #31
C 9,21
str w0,[x24,w23,sxtw #2]
U 8,.L3R
.L3Q:
Ck 10,22,8
Ak 11,9
A2 8,1
AF 10,27,11
str x10,[x9],#8
l 8,.L3Q
.L3R:
D 0,zr
sub x8,x20,x27,lsl #32
str x8,[x21,w19,sxtw #3]
.L06:
E7
Y
.L4e:
Zs size_reduce_general,.L4e
Zf bareiss_mul2_slow
Az 176
p 8,2,3
K 29,30,80
J 29,80
F 8,0
p 8,4,5
j 10,3,63
j 11,5,63
ccmp x8,#0,#4,ne
Q 27,96
G 9,8,29,96
cset w27,eq
AA 10,11
A 10,1
K 26,25,112
K 20,19,160
C 19,0
D 26,zr
p 11,6,7
cneg w25,w10,ne
K 24,23,128
K 22,21,144
U 11,.LT
p 10,9,8
U 10,.LT
j 10,7,63
j 11,8,63
CA 12,29,112
AA 10,11
cneg w26,w12,ne
.LT:
eor x10,x6,x7,asr #63
C7 11,7,63,12
EG 9,8,63
AY 13,8,63
X 24,29,120
E0 20,10,7,63
eor x10,x8,x8,asr #63
stp xzr,xzr,[x29,#-16]
Am 21,12,11
E0 22,9,8,63
stp xzr,xzr,[x29,#-32]
Am 23,10,13
z 27,.L26
AZ 26,.L27
Ae 2,zr,3
Ae 4,zr,5
D 25,zr
b .Lf
.L26:
eor x8,x4,x5,asr #63
C7 9,5,63,10
eor x11,x2,x3,asr #63
C7 12,3,63,13
E0 2,8,5,63
i 4,29,16
i 5,29,32
Am 8,10,9
E0 0,11,3,63
Am 1,13,12
C 3,8
Cr
z 26,.L21
.L27:
J 4,32
J 5,16
N 0,20,1,21
N 2,22,3,23
Cr
z 27,.L20
H 2,3,32
H 4,5,16
.L28:
D 25,26
b .Lf
.L20:
G 9,8,29,-16
AA 25,26
G 13,12,29,-32
H 11,10,32
H 15,14,16
M .L22
adds x9,x11,x9
adc x8,x10,x8
adds x4,x15,x13
adcs x5,x14,x12
adcs x2,x9,xzr
cinc x3,x8,hs
b .Lf
.L21:
G 2,3,29,-16
G 4,5,29,-32
b .Lf
.L22:
I 11,9
sbcs xzr,x10,x8
w .L23
FA 10,11
M .LS
I 13,15
Ag 12,14
w .LS
.L23:
subs x4,x13,x15
Am 5,12,14
Ag 12,14
cset w12,lo
AR 9,11
sbc x8,x8,x10
Fm
.Lf:
p 8,2,4
p 9,3,5
Ar 8,9
l 8,.L24
D 0,zr
EN zr,24
b .LR
.L24:
Cg 6
C 0,19
bl hensel_div256_ctx
z 0,.L25
A 0,-1
b .LR
.L25:
ldp x8,x9,[sp]
negs x10,x8
ngc x11,x9
O 25,0
csel x8,x10,x8,lt
csel x9,x11,x9,lt
m 8,9,24
.LR:
H 20,19,160
L 27,96
H 22,21,144
H 24,23,128
H 26,25,112
H 29,30,80
C0 176
Y
.LS:
subs x4,x15,x13
Am 5,14,12
Ag 14,12
cset w12,lo
C2 9,11
Cf 8,10
Fm
b .L28
.L3Z:
Zs bareiss_mul2_slow,.L3Z
Zf hensel_init_hadamard
rbit x8,x3
rbit x9,x2
F 2,0
C 10,3
Aw 8
Aw 9
A0 8,64
csel w8,w8,w9,eq
C 9,2
z 8,.LV
O 8,127
AM .L2a
C 9,zr
b .L2b
.L2a:
O 8,64
w .L2c
Ay 9,3,8
.L2b:
C 10,zr
b .LV
.L2c:
Ac 9,3,1
mvn w10,w8
Ay 11,2,8
CR 9,10
Ay 10,3,8
Ar 9,11
.LV:
A 11,2
msub x12,x9,x9,x11
O 8,64
m 2,3,0
CT 8,0,48
C3 12,9
F1
F1
F1
o 11,12,9
C3 11,12
P 12,-1
lsl x13,x12,x8
csinv x12,x12,x13,hs
O 8,0
Ax 13,5,4
csel x12,xzr,x12,eq
T 11,12,0,32
Ax 12,13,8
AZ 6,.Lw
O 8,63
y .Lw
O 12,62
y .Lw
A 8,1
stp xzr,xzr,[x0,#16]
CT 8,0,52
Y
.Lw:
v 13,9,11
C3 9,11
Cy 10,11,13
A 13,2
AR 13,9
v 9,13,11
ngc x10,x10
O 8,63
W 9,10,11
h 10,13,11
y .LU
O 12,126
y .LU
A 8,2
b .L29
.LU:
A 8,3
.L29:
CT 8,0,52
T 10,9,0,16
Y
.L40:
Zs hensel_init_hadamard,.L40
Zf lovasz_45_fast
str x19,[sp,#-16]!
p 8,5,7
p 9,3,1
p 11,2,0
p 12,4,6
p 10,9,8
Ar 11,12
H 8,9,16
orr x12,x10,x11,lsr #62
l 12,.L2d
h 10,4,0
Ce 14,6
h 12,6,7
umulh x13,x6,x6
AX 10,14
A 14,5
v 11,4,0
Ce 15,2
R 13,12
umulh x16,x2,x2
AG 12,13
EF 13,10,2
adc x11,x11,x12
umulh x14,x10,x14
EF 12,11,2
E4 13,15,2
CN 16,15,62
AG 12,14
Ag 12,16
AC .LW
D 0,zr
U 8,.LX
EN zr,8
m 10,11,9
b .LX
.L2d:
Af 12,10
A 13,128
Aw 11
A 14,64
AK 12,13
F 10,0
AK 11,14
Ca 10,11,12
O 10,59
w .L2e
A 12,122
sub w11,w10,#58
sub w13,w10,#122
AK 10,12
Ay 14,0,11
Ay 12,4,11
lsl x15,x1,x10
lsl x16,x5,x10
Ay 19,5,13
Ay 17,1,13
O 11,64
C5 14,15
C5 12,16
Ay 15,6,11
lsl x16,x7,x10
csel x12,x12,x19,lo
Ay 19,7,13
csel x14,x14,x17,lo
lsr x11,x2,x11
lsl x10,x3,x10
C5 15,16
v 17,12,14
lsr x13,x3,x13
Ar 10,11
C3 12,14
csel x14,x15,x19,lo
csel x10,x10,x13,lo
E 10,1
Ce 11,14
umulh x15,x14,x14
Ce 13,10
adds x11,x12,x11
A 12,5
umulh x10,x10,x10
adc x14,x17,x15
umulh x12,x11,x12
EZ 14,2
EZ 11,2
E4 11,13,2
CN 10,13,62
R 12,14
Ag 12,10
AC .LW
.L2e:
K 8,9,16
ldr x19,[sp],#16
b lovasz_45_u256
.LW:
A 0,1
.LX:
ldr x19,[sp],#16
Y
.L41:
Zs lovasz_45_fast,.L41
Zf bareiss_polish_swap
Az 320
K 20,19,304
sxtw x20,w1
f 9,0,1152
K 24,23,272
add x19,x9,w1,sxtw #4
A 8,192
i 24,20,1
smaddl x10,w1,w8,x0
K 26,25,256
CY 9,24,4
C 26,3
K 29,30,224
c 8,3,19
J 29,224
ldp x9,x11,[x9]
CY 10,24,4
K 28,27,240
N 28,5,25,4
K 22,21,288
C 23,0
X 21,10,1368
K 9,11,80
G 9,11,19,16
X 22,10,1360
C 27,2
i 0,29,80
C 2,8
A 4,128
D 5,zr
A 6,1
K 9,11,64
Fp
i 0,29,80
i 6,29,96
N 2,27,3,26
N 4,25,5,28
bl hensel_div256_ctx
D 8,0
A 0,-1
AZ 8,.Lx
G 10,9,29,-96
p 8,10,9
U 8,.Lx
A 8,96
K 10,9,40
A 9,12
smaddl x8,w20,w8,x23
U 9,.L2h
.L2g:
Ak 10,8
ldur x11,[x8,#-96]
A2 9,1
stur x10,[x8,#-96]
str x11,[x8],#8
l 9,.L2g
.L2h:
A 8,192
smaddl x9,w20,w8,x23
bic w8,w24,w24,asr #31
E 9,1168
U 8,.L2j
.L2i:
G 10,11,9,192
A2 8,1
c 13,12,9
m 10,11,9
T 13,12,9,192
E 9,16
l 8,.L2i
.L2j:
A 8,208
Q 19,56
i 27,20,11
smaddl x8,w20,w8,x23
A 19,1
A 20,-1
f 28,8,1552
U 27,.L2f
.L2k:
G 26,24,28,-16
J 8,112
c 25,23,28
i 0,29,80
Q 8,24
H 8,9,80
N 2,26,3,24
N 4,22,5,21
N 6,25,7,23
AW 19,16
F2 8,9,0,.LY
H 4,5,64
J 8,96
i 0,29,80
N 2,26,3,24
N 6,25,7,23
Q 8,24
AW 20,16
F2 22,21,0,.LY
H 9,8,112
E 27,1
T 9,8,28,-16
H 10,8,96
stp x10,x8,[x28],#192
l 27,.L2k
.L2f:
H 10,9,40
D 0,zr
L 8,56
m 10,9,8
b .Lx
.LY:
A 0,-1
.Lx:
H 20,19,304
H 22,21,288
H 24,23,272
H 26,25,256
H 28,27,240
H 29,30,224
C0 320
Y
.L42:
Zs bareiss_polish_swap,.L42
Zf u128_shl
z 2,.L2n
O 2,127
AM .L2l
Ae 0,zr,1
Y
.L2l:
O 2,64
w .L2m
lsl x1,x0,x2
C 0,zr
Y
.L2m:
j 8,0,1
D 9,2
mvn w10,w2
lsl x9,x1,x9
CR 0,2
lsr x8,x8,x10
p 1,9,8
.L2n:
Y
.L43:
Zs u128_shl,.L43
Zf u128_mul256
v 9,2,0
h 11,3,0
v 10,3,0
h 14,3,1
AX 9,11
v 12,2,1
cset w11,hs
v 13,3,1
AX 10,14
h 15,2,1
h 8,2,0
EE 13
AX 10,12
cinc x12,x13,hs
AX 9,15
m 8,9,5
adcs x8,x10,x11
cinc x9,x12,hs
m 8,9,4
Y
.L44:
Zs u128_mul256,.L44
Zf hensel_div256_ctx
Az 128
p 8,5,3
p 9,4,2
K 20,19,112
C 19,6
C5 8,9
K 29,30,32
Q 27,48
J 29,32
K 26,25,64
K 24,23,80
K 22,21,96
U 8,.L2o
CA 26,0,48
N 21,5,20,4
N 23,3,22,2
C 24,0
z 26,.L2p
A 8,128
N 0,20,1,21
sub w25,w8,w26
D 2,25
bl u128_shl
p 8,0,1
U 8,.L2q
A 0,-1
b .Lg
.L2o:
D 0,zr
EN zr,19
b .Lg
.L2p:
N 8,20,9,21
b .L2r
.L2q:
N 0,20,1,21
D 2,26
bl u128_shr
N 26,0,27,1
N 0,22,1,23
D 2,25
bl u128_shl
p 9,1,27
p 8,0,26
.L2r:
G 3,10,24,8
J 4,16
Ak 2,24
Cg 5
v 11,10,8
h 26,10,8
CP 9,10,11
X 11,24,24
k 25,11,8,9
N 0,26,1,25
Cr
H 9,8,16
A 0,-1
FA 23,22
M .Lg
ldp x9,x8,[sp]
FA 21,20
M .Lg
D 0,zr
m 26,25,19
.Lg:
H 20,19,112
L 27,48
H 22,21,96
H 24,23,80
H 26,25,64
H 29,30,32
C0 128
Y
.L45:
Zs hensel_div256_ctx,.L45
Zf lovasz_45_u256
Az 160
K 29,30,96
J 29,96
N 8,5,9,4
K 24,23,112
X 23,29,64
K 20,19,144
N 19,3,20,2
i 4,29,16
i 5,29,32
N 2,9,3,8
K 22,21,128
N 21,7,22,6
Cr
J 4,48
J 5,32
N 0,22,1,21
N 2,22,3,21
Cr
G 9,8,29,-16
H 10,11,48
H 12,15,32
G 13,14,29,-32
adds x9,x10,x9
adc x16,x11,x8
adds x11,x12,x13
adcs x10,x15,x14
adcs x8,x9,xzr
cinc x9,x16,hs
U 23,.L2s
X 12,29,72
m 8,9,23
m 11,10,12
.L2s:
A 12,5
EF 13,10,2
EF 21,11,2
umulh x12,x11,x12
extr x14,x10,x11,#62
CK 10,8,62
E4 21,11,2
J 4,16
Cg 5
N 0,20,1,19
N 2,20,3,19
d 22,12,13
extr x12,x9,x8,#62
Ag 22,14
cset w11,lo
AX 8,11
EE 9
adds x23,x8,x10
adc x24,x9,x12
Cr
H 8,10,8
L 11,24
extr x9,x10,x8,#62
CK 10,11,62
I 9,23
Ag 10,24
AC .L2t
A 0,1
b .LZ
.L2t:
I 24,10
ccmp x23,x9,#0,eq
M .L2u
ldr x9,[sp]
Ac 10,9,2
CN 8,9,62
I 21,10
sbcs xzr,x22,x8
cset w0,hs
b .LZ
.L2u:
D 0,zr
.LZ:
H 20,19,144
H 22,21,128
H 24,23,112
H 29,30,96
C0 160
Y
.L46:
Zs lovasz_45_u256,.L46
Za4 w17_s4_l2loop_2z16
P 2,1
b .L0G
Zz w17_s4_l2loop_2z16
Za4 w17_s4_l2loop_batch_2z16
.L0G:
U 2,.L0F
CZ 29,30,-128
Ey
K 27,28,80
K 1,2,96
C 20,0
CX 8,9,20,64
X 12,20,144
CA 22,20,72
G 26,27,20,152
Ac 23,27,1
d 13,27,23
P 30,8
.L0O:
L 1,96
X 21,1,0
U 21,.Ld
G 19,16,1,8
G 14,15,1,24
G 10,11,1,40
G 24,25,1,56
X 17,1,72
X 6,20,168
AY 1,10,32
o 11,6,1
AY 2,11,32
G 6,7,20,176
W 24,1,6
W 25,1,7
W 24,2,26
W 25,2,27
F 15,0
S .L4
F 16,0
S .L4
F 14,0
AP .Ln
U 15,.L4
AY 1,14,30
cmn x1,#1
S .L4
j 1,15,31
l 1,.L4
sub x0,x15,x14,lsl #1
j 1,0,31
l 1,.L4
EM 0
v 2,15,16
l 2,.Ln
h 3,15,16
j 2,3,61
l 2,.Ln
E4 0,3,3
y .L4
.Ln:
adr x29,.L0N
C2 16,19
b.pl .LL
F 14,0
AP .Ld
P 0,0
.L5S:
.Ll2_ff_loop:
subs x21,x21,#1
b.eq .Ll2_on
add x0,x0,#1
subs x16,x16,x14
b.pl .Ll2_fd
adds x14,x14,x15
b.mi .Ll2_ff_loop
.L5R:
.Ll2_ff_end:
b .Ld
.Ll2_fd:
.L5Q:
R 14,15
uxtw x1,w10
uxtw x2,w8
W 1,0,2
D 10,1
j 2,1,32
x 3,0,2
uxtw x1,w11
uxtw x4,w9
W 1,3,4
uxtw x4,w22
W 1,2,4
D 11,1
j 3,1,32
G 4,5,20,80
W 24,0,4
W 25,0,5
G 4,5,20,176
W 24,2,4
W 25,2,5
W 24,3,26
W 25,3,27
P 6,3
CE 4,2,6
o 2,4,6
CE 4,3,6
o 3,4,6
CE 4,0,6
o 0,4,6
E 0,6
s 0,2
s 0,3
CE 4,0,6
o 0,4,6
U 0,.L0J
.L0I:
Cx 17,0
subs x0,x0,#1
M .L0I
.L0J:
U 3,.L0L
.L0K:
Cx 17,8
A6 3
M .L0K
.L0L:
U 2,.L0H
.L0M:
Cx 17,16
A6 2
M .L0M
.L0H:
F 16,0
b .LL
.L0N:
.Ll2_next:
subs x21,x21,#1
b.eq .Ll2_on
adds w10,w10,w8
b.cs .Ll2_c1
adds w11,w11,w9
b.cs .Ll2_c01
ldr x17,[x17,#0]
ldp x2,x3,[x20,#80]
Y1
Y0
.L5U:
.Ll2_step_leaf0_end:
.LL:
.Ll2_loop:
b.mi .Ll2_on
lsr x3,x16,#33
ldrb w3,[x20,x3]
Y4
ldr x19,[x12,x3,lsl #3]
ld64b x0,[x19]
ldr x28,[x17,#32]
ldrh w4,[x28,x4,lsl #1]
ldr x0,[x0,x4,lsl #3]
br x0
.L5T:
.Ll2_loop_end:
.L5N:
.Ll2_c01:
ldr x17,[x17,#8]
ldp x2,x3,[x20,#96]
Y1
Y0
b .Ll2_loop
.L5O:
.Ll2_c1:
adds w11,w11,w22
b.cs .Ll2_c11
ldr x17,[x17,#16]
ldp x2,x3,[x20,#112]
Y1
Y0
b .Ll2_loop
.L5P:
.Ll2_c11:
ldr x17,[x17,#24]
ldp x2,x3,[x20,#128]
Y1
Y0
b .Ll2_loop
.L4:
.Ll2_go_safe:
Q 19,112
adr x29,.LM
C2 16,19
b .L0P
.LM:
A6 21
V .Ld
adds w10,w10,w8
adc w0,wzr,wzr
csel w1,w22,w9,cs
adds w11,w11,w1
adc w0,w0,w0
CW 17,0,3
Z 1,20,0,4
G 2,3,1,80
R 24,2
R 25,3
AR 16,14
R 14,15
.L0P:
b.mi .L0Q
L 0,112
I 16,0
csel x3,x0,x16,gt
A5 3,33
CF 3,20
Y4
r 19,12,3,3
ld64b x0,[x19]
X 28,17,32
ldrh w4,[x28,x4,lsl #1]
CW 0,4,3
br x0
.L0Q:
F 14,0
S .LM
.Ll2_on:
.Ld:
H 1,2,96
E 1,80
A6 2
K 1,2,96
M .L0O
H 27,28,80
Et
Cu 29,30,128
.L0F:
Y
Zz w17_s4_l2loop_batch_2z16
Za4 w17_s4_upper_loop_v6_batch
U 1,.L0C
CZ 29,30,-80
Ey
N 25,0,26,1
C 1,2
Ae 2,3,29
.L0B:
X 4,25,0
U 4,.Ll
G 3,5,25,8
G 6,7,25,24
G 8,9,25,40
G 10,11,25,56
X 12,25,80
G 19,20,25,88
G 21,22,25,104
x 23,11,10
W 10,3,12
o 19,3,21
o 20,3,22
F 8,0
S .L3
F 6,0
S .L3
F 7,0
AP .Lk
U 8,.L3
AY 14,7,30
cmn x14,#1
S .L3
j 14,8,31
l 14,.L3
sub x13,x8,x7,lsl #1
j 14,13,31
l 14,.L3
EM 13
v 15,8,6
l 15,.Lk
h 16,8,6
j 15,16,61
l 15,.Lk
E4 13,16,3
y .L3
.Lk:
C2 6,5
b.pl .L0A
F 7,0
AP .Ll
.L5I:
.L_w17s4_u_ff:
Y5
add x3,x3,#1
subs x6,x6,x7
b.pl .L_w17s4_u_ff_enter
adds x7,x7,x8
b.mi .L_w17s4_u_ff
.L5J:
.L_w17s4_u_ff_end:
b .L_w17s4_ub_skip
.L5K:
.L_w17s4_u_ff_enter:
add x7,x7,x8
cmp x6,#0
.L0A:
.L_w17s4_u_loop:
b.mi .L_w17s4_ub_skip
umulh x13,x6,x9
clz x14,x13
lsl x13,x13,x14
extr x13,x14,x13,#53
ldr x13,[x1,x13,lsl #3]
msub x16,x3,x12,x10
add x11,x16,x23
sub x14,x16,x13
asr x14,x14,#32
add x15,x11,x13
asr x15,x15,#32
cmp x14,x15
b.gt .L_w17s4_u_next
madd x17,x3,x21,x19
madd x24,x3,x22,x20
stp w3,w14,[x2],#48
stp x15,x6,[x2,#-40]
stp x11,x17,[x2,#-24]
str x24,[x2,#-8]
.L5L:
.L_w17s4_u_next:
Y5
add x3,x3,#1
subs x6,x6,x7
add x7,x7,x8
b .L_w17s4_u_loop
.L5M:
.L_w17s4_u_step_end:
.L3:
C2 6,5
b .L0D
.Lm:
A6 4
V .Ll
E 3,1
AR 6,7
R 7,8
.L0D:
b.mi .L0E
I 6,5
csel x30,x5,x6,gt
v 13,30,9
Af 14,13
CR 13,14
CK 13,14,53
ldr x13,[x1,x13,lsl #3]
A1 16,3,12,10
d 11,16,23
x 14,16,13
asr x14,x14,#32
d 15,11,13
asr x15,x15,#32
I 14,15
q .Lm
k 17,3,21,19
k 24,3,22,20
stp w3,w14,[x2],#48
T 15,30,2,-40
T 11,17,2,-24
u 24,2,-8
b .Lm
.L0E:
F 7,0
S .Lm
.L_w17s4_ub_skip:
.Ll:
E 25,120
A6 26
M .L0B
x 0,2,29
P 4,48
udiv x0,x0,x4
Et
Cu 29,30,80
Y
.L0C:
P 0,0
Y
Zz w17_s4_upper_loop_v6_batch
Za4 w17_s4_b1_apply_ls64
Ee .L6
AR 1,0
AM .L6
A5 1,3
b .LK
Zz w17_s4_b1_apply_ls64
Za4 w17_s4_owner_drain
U 0,.L6
.LK:
U 1,.L6
C 9,0
D 10,2
C 12,1
j 11,12,9
U 11,.L0w
.L0u:
.rept 64
W7_D8
.endr
A6 11
M .L0u
.L0w:
ubfx x11,x12,#3,#6
U 11,.L0x
.L0v:
ld64b x0,[x9]
E 9,64
C8 10,0
C8 10,1
C8 10,2
C8 10,3
C8 10,4
C8 10,5
C8 10,6
C8 10,7
A6 11
M .L0v
.L0x:
and x11,x12,#7
U 11,.L6
.L0y:
Ck 0,9,8
C8 10,0
A6 11
M .L0y
.L6:
Y
Zz w17_s4_owner_drain
Za4 w17_s4_b1_apply_mb8_ls64
Ee .Lj
O 2,7
y .Lj
CZ 29,30,-48
K 19,20,16
K 21,22,32
N 19,0,20,1
D 21,2
D 22,3
P 13,0
.L0z:
tst w21,w13
M .Lc
r 0,19,13,3
r 1,20,13,3
Ee .Lc
AR 1,0
AM .Lc
A5 1,3
D 2,22
bl .LK
.Lc:
A9 13,1,8
w .L0z
H 21,22,32
H 19,20,16
Cu 29,30,48
.Lj:
Y
Zz w17_s4_b1_apply_mb8_ls64
Za4 w17_s4_b1_build_mb8_row_ls64
U 0,.Lb
U 2,.Lb
U 4,.Lb
I 1,2
AC .Lb
CZ 19,20,-32
K 21,22,16
N 19,0,9,1
N 20,2,21,3
C 22,4
.L0r:
x 10,20,9
I 22,10
csel x10,x22,x10,lo
s 22,10
Z 11,19,9,3
R 9,10
I 9,20
csel x9,xzr,x9,eq
and x12,x11,#63
U 12,.L0m
P 13,64
C9 12,13
A5 12,3
I 10,12
csel x12,x10,x12,lo
s 10,12
.L0o:
FM
A6 12
M .L0o
.L0m:
F 10,16
w .L0n
j 12,10,4
and x10,x10,#15
Z 13,11,12,7
.L0p:
Er
Er
I 11,13
w .L0p
.L0n:
F 10,8
w .L0s
A2 10,8
Er
.L0s:
U 10,.L0q
.L0t:
FM
A6 10
M .L0t
.L0q:
l 22,.L0r
H 21,22,16
Cu 19,20,32
.Lb:
Y
Zz w17_s4_b1_build_mb8_row_ls64
.altmacro
.macro W7_L64 base_reg
ld64b x0,[\base_reg]
.endm
.macro W7_TL l
.if \l == 1
br x29
.else
add x19,x19,#64
W7_L64 x19
ldrh w4,[x28,x4,lsl #1]
ldr x0,[x0,x4,lsl #3]
br x0
.endif
.endm
.macro W7_EP p_pos
.set _wd,\p_pos-_wa
.if _wd == 1
add x2,x2,x26
.elseif _wd == 2
add x2,x2,x26,lsl #1
.elseif _wd == 3
add x2,x2,x26
add x2,x2,x26,lsl #1
.endif
.set _wa,\p_pos
.if (\p_pos-_wb) > 3
add x5,x5,x27,lsl #2
.set _wb,_wb + 4
.endif
ldadd x30,x0,[x2]
.if (\p_pos-_wb) == 0
ldr x4,[x5]
.elseif (\p_pos-_wb) == 1
ldr x4,[x5,x27]
.elseif (\p_pos-_wb) == 2
ldr x4,[x5,x23]
.else
ldr x4,[x5,x13]
.endif
str x4,[x0]
.endm
.macro W7_EC reg_a,reg_b,p_mask,p_m
.set _ws,0
.set _wp,0
.rept \p_m
.if ((\p_mask >> (_wp % 3)) & 1) == 0
.set _ws,_ws + 1
.endif
.set _wp,_wp + 1
.endr
.if _ws == 0
.elseif _ws == 1 && ((\p_mask & 1) == 0)
add x2,\reg_a,x24
ldadd x30,x0,[x2]
ldr x4,[x25,\reg_b]
str x4,[x0]
.elseif _ws == 2 && ((\p_mask & 3) == 0) && (\p_m>=2)
add x2,\reg_a,x24
add x5,\reg_b,x25
ldadd x30,x0,[x2]
ldr x4,[x5]
str x4,[x0]
add x2,x2,x26
ldadd x30,x0,[x2]
ldr x4,[x5,x27]
str x4,[x0]
.else
add x2,\reg_a,x24
add x5,\reg_b,x25
.set _wa,0
.set _wb,0
.set _wq,0
.rept \p_m
.if ((\p_mask >> (_wq % 3)) & 1) == 0
W7_EP %_wq
.endif
.set _wq,_wq + 1
.endr
.endif
.endm
.macro W7_DS a,x
.align 2
.Lsg_\a\()_\x:
W7_EC x2,x5,\x,\a
br x29
.endm
.irp a,1,2,3,4,5,6
.irp x,0,1,2,3,4,5,6,7
W7_DS \a,\x
.endr
.endr
.macro W7_DP a,b,x,y
.align 2
.Lpr_\a\()_\b\()_\x\()_\y:
W7_EC x2,x5,\x,\a
W7_EC x6,x7,\y,\b
br x29
.endm
.macro W7_DPG a,b
.irp x,0,1,2,3,4,5,6,7
.irp y,0,1,2,3,4,5,6,7
W7_DP \a,\b,\x,\y
.endr
.endr
.endm
.irp a,1,2,3,4,5,6
.irp b,1,2,3,4,5,6
.if \b>=\a
W7_DPG \a,\b
.endif
.endr
.endr
.macro W7_DT l,a,b,c,x,y,z
.align 2
.Lt3_\l\()_\a\()_\b\()_\c\()_\x\()_\y\()_\z:
W7_EC x2,x5,\x,\a
W7_EC x6,x7,\y,\b
W7_EC x1,x3,\z,\c
W7_TL \l
.endm
.macro W7_DTG l,a,b,c
.irp x,0,1,2,3,4,5,6,7
.irp y,0,1,2,3,4,5,6,7
.irp z,0,1,2,3,4,5,6,7
W7_DT \l,\a,\b,\c,\x,\y,\z
.endr
.endr
.endr
.endm
.irp l,0,1
.irp a,1,2,3,4,5,6
.irp b,1,2,3,4,5,6
.if \b>=\a
.irp c,1,2,3,4,5,6
.if \c>=\b
W7_DTG \l,\a,\b,\c
.endif
.endr
.endif
.endr
.endr
.endr
.align 2
w17d_dn:
br x29
Za4 w17_s4_get_tri_stub_ptr
cmp x4,#1
b.hi .Lwob
orr x5,x1,x2
orr x5,x5,x3
cbz x5,.Lwdn
cbz x1,.Lwob
cmp x1,#6
b.hi .Lwob
cmp x2,#6
b.hi .Lwob
cmp x3,#6
b.hi .Lwob
cbz x2,.Lwsg
cbz x3,.Lwpr
cmp x0,#511
b.hi .Lwob
cmp x1,x2
b.hi .Lwob
cmp x2,x3
Y3
sub x2,x2,#1
sub x3,x3,#1
mov x5,#6
sub x6,x5,x1
add x7,x6,#1
mul x7,x6,x7
add x5,x6,#2
mul x7,x7,x5
mov x5,#6
udiv x7,x7,x5
mov x5,#56
sub x7,x5,x7
sub x5,x2,x1
lsl x6,x6,#1
add x6,x6,#1
sub x6,x6,x5
mul x6,x5,x6
add x7,x7,x6,lsr #1
sub x5,x3,x2
add x7,x7,x5
mov x6,#56
madd x7,x4,x6,x7
orr x7,x0,x7,lsl #9
adr x5,.Lt3_tbl
Y2
ret
.Lwpr:
cbz x4,.Lwob
cmp x0,#63
b.hi .Lwob
cmp x1,x2
Y3
sub x2,x2,#1
mov x6,#13
sub x6,x6,x1
mul x7,x1,x6
lsr x7,x7,#1
sub x6,x2,x1
add x7,x7,x6
orr x7,x0,x7,lsl #6
adr x5,.Lpr_tbl
Y2
ret
.Lwsg:
cbnz x3,.Lwob
cbz x4,.Lwob
cmp x0,#7
Y3
orr x7,x0,x1,lsl #3
adr x5,.Lsg_tbl
Y2
ret
.Lwdn:
cbnz x0,.Lwob
adr x0,w17d_dn
ret
.Lwob:
mov x0,#0
ret
Zz w17_s4_get_tri_stub_ptr
.macro W7_SE a,x
.word .Lsg_\a\()_\x-.Lsg_tbl
.endm
.align 2
.Lsg_tbl:
.irp a,1,2,3,4,5,6
.irp x,0,1,2,3,4,5,6,7
W7_SE \a,\x
.endr
.endr
.macro W7_PE a,b,x,y
.word .Lpr_\a\()_\b\()_\x\()_\y-.Lpr_tbl
.endm
.macro W7_PGT a,b
.irp x,0,1,2,3,4,5,6,7
.irp y,0,1,2,3,4,5,6,7
W7_PE \a,\b,\x,\y
.endr
.endr
.endm
.align 2
.Lpr_tbl:
.irp a,1,2,3,4,5,6
.irp b,1,2,3,4,5,6
.if \b>=\a
W7_PGT \a,\b
.endif
.endr
.endr
.macro W7_TE l,a,b,c,x,y,z
.word .Lt3_\l\()_\a\()_\b\()_\c\()_\x\()_\y\()_\z-.Lt3_tbl
.endm
.macro W7_TGT l,a,b,c
.irp x,0,1,2,3,4,5,6,7
.irp y,0,1,2,3,4,5,6,7
.irp z,0,1,2,3,4,5,6,7
W7_TE \l,\a,\b,\c,\x,\y,\z
.endr
.endr
.endr
.endm
.align 2
.Lt3_tbl:
.irp l,0,1
.irp a,1,2,3,4,5,6
.irp b,1,2,3,4,5,6
.if \b>=\a
.irp c,1,2,3,4,5,6
.if \c>=\b
W7_TGT \l,\a,\b,\c
.endif
.endr
.endif
.endr
.endr
.endr
.section ".note.GNU-stack","",@progbits
