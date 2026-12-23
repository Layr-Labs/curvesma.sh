.arch armv8.7-a+ls64
.text
.macro W7_D8
ld64b x0,[x9]
add x9,x9,#64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
staddb w10,[\r]
.endr
.endm
.macro G p0,p1,p2
ldp x\p0,x\p1,[sp,#\p2]
.endm
.macro A p0,p1
mov x\p0,x\p1
.endm
.macro D p0,p1
add x\p0,x\p0,#\p1
.endm
.macro J p0,p1,p2
stp x\p0,x\p1,[sp,#\p2]
.endm
.macro H p0,p1
ldr x\p0,[sp,#\p1]
.endm
.macro C p0,p1
mov w\p0,#\p1
.endm
.macro L p0,p1
add x\p0,sp,#\p1
.endm
.macro E p0,p1
mov w\p0,w\p1
.endm
.macro P p0,p1
str x\p0,[sp,#\p1]
.endm
.macro F p0,p1
cmp x\p0,#\p1
.endm
.macro N p0,p1,p2,p3
ldp x\p0,x\p1,[x\p2,#\p3]
.endm
.macro U p0,p1,p2,p3
add x\p0,x\p1,x\p2,lsl #\p3
.endm
.macro I p0,p1
cmp x\p0,x\p1
.endm
.macro Cd
G 20,19,80
G 22,21,64
G 24,23,48
G 26,25,32
G 28,27,16
ldp x29,x30,[sp],#96
.endm
.macro V p0,p1
add x\p0,x\p0,x\p1
.endm
.macro X p0,p1,p2
madd x\p0,x\p1,x\p2,x\p0
.endm
.macro g p0,p1,p2
add x\p0,sp,#\p1,lsl #\p2
.endm
.macro f p0,p1,p2
smaddl x\p0,w\p1,w\p2,x\p0
.endm
.macro Ew
stp x29,x30,[sp,#-96]!
J 28,27,16
mov x29,sp
J 26,25,32
J 24,23,48
J 22,21,64
.endm
.macro l p0,p1,p2,p3
ldr x\p0,[x\p1,x\p2,lsl #\p3]
.endm
.macro d p0,p1,p2,p3
ldpsw x\p0,x\p1,[x\p2,#\p3]
.endm
.macro AC p0,p1
smaddl x\p0,w\p1,w\p1,x\p0
.endm
.macro Ce p0,p1
D \p0,3
str x\p0,[x\p1],#8
.endm
.macro O p0,p1
cmp w\p0,#\p1
.endm
.macro m p0,p1
sub x\p0,x\p0,x\p1
.endm
.macro c p0,p1,p2,p3
stp x\p0,x\p1,[x\p2,#\p3]
.endm
.macro Z p0,p1,p2
ldr x\p0,[x\p1,#\p2]
.endm
.macro R p0,p1
mov x\p0,#\p1
.endm
.macro y p0,p1
subs x\p0,x\p0,#\p1
.endm
.macro M p0
b.ne \p0
.endm
.macro h p0,p1,p2,p3
madd x\p0,x\p1,x\p2,x\p3
.endm
.macro t p0,p1
str w\p0,[sp,#\p1]
.endm
.macro CU
subs x17,x11,x13
ccmp x10,x8,#6,le
.endm
.macro Ey
ld64b x0,[x11]
str x21,[x0],#8
D 21,3
str x21,[x1],#8
Ce 21,2
Ce 21,3
Ce 21,4
Ce 21,5
Ce 21,6
Ce 21,7
.endm
.macro z p0,p1
ldr w\p0,[sp,#\p1]
.endm
.macro AE p0,p1,p2,p3
str x\p0,[x\p1,x\p2,lsl #\p3]
.endm
.macro C2 p0,p1,p2,p3
asr x\p0,x\p1,#\p2
eor x\p3,x\p1,x\p1,asr #\p2
.endm
.macro A7 p0,p1
sub x\p0,x\p0,#\p1
.endm
.macro Q p0
b.eq \p0
.endm
.macro Y p0,p1,p2
sub x\p0,x\p1,#\p2
.endm
.macro K p0,p1,p2,p3
A \p0,\p1
A \p2,\p3
.endm
.macro q p0,p1,p2
ldp x\p0,x\p1,[x\p2]
.endm
.macro S p0,p1
cbz x\p0,\p1
.endm
.macro AZ p0,p1,p2
add x\p0,x\p1,x\p0,lsl #\p2
.endm
.macro T p0
b.lt \p0
.endm
.macro A1 p0,p1
add w\p0,w\p0,#\p1
.endm
.macro u p0,p1,p2
stp x\p0,x\p1,[x\p2]
.endm
.macro i p0,p1,p2
mul x\p0,x\p1,x\p2
.endm
.macro A3 p0,p1
lsr x\p0,x\p0,#\p1
.endm
.macro E6
G 25,26,64
G 23,24,48
G 21,22,32
G 19,20,16
.endm
.macro v p0,p1,p2
str x\p0,[x\p1,#\p2]
.endm
.macro w p0,p1,p2
umulh x\p0,x\p1,x\p2
.endm
.macro AF p0,p1
subs x\p0,x\p0,x\p1
.endm
.macro A9 p0,p1
add x\p0,x\p1,x\p0
.endm
.macro e p0,p1,p2
add x\p0,x\p1,#\p2
.endm
.macro AR p0,p1
adds x\p0,x\p0,x\p1
.endm
.macro E7
stp w10,w14,[x23],#8
sub x17,x14,x10
V 24,17
y 22,1
.endm
.macro Cu
adds x17,x15,x16
ccmp x14,x9,#0,le
.endm
.macro j p0,p1,p2
add x\p0,x\p1,x\p2
.endm
.macro Ay p0,p1
ldrb w\p0,[x\p1,x\p0]
.endm
.macro C3 p0,p1,p2
add x\p0,x\p0,x\p1,lsl #\p2
.endm
.macro A4 p0,p1,p2
ldr x\p0,[x\p1,x\p2]
.endm
.macro k p0,p1,p2
lsr x\p0,x\p1,#\p2
.endm
.macro AG p0,p1,p2
ldrb w\p0,[x\p1,x\p2]
.endm
.macro Aa p0
add sp,sp,#\p0
.endm
.macro Cf
bl build_f3_3_add18
.endm
.macro Cw
L 0,1432
L 1,136
L 2,40
L 4,32
.endm
.macro E8
C 0,1
C 1,0
stp w0,w1,[x23],#8
A7 24,1
y 22,1
.endm
.macro E9
J 19,20,16
J 21,22,32
J 23,24,48
J 25,26,64
.endm
.macro Af p0
sub sp,sp,#\p0
.endm
.macro o p0,p1,p2
orr x\p0,x\p1,x\p2
.endm
.macro EM
m 6,22
D 6,1
Z 2,30,8
Z 3,30,24
N 4,5,30,32
h 25,20,6,2
h 17,5,6,4
h 26,17,6,3
.endm
.macro AK p0,p1,p2
ldr w\p0,[x\p1,#\p2]
.endm
.macro EN
ldr w9,[x8,w10,sxtw #2]
ldr w11,[x8,w6,sxtw #2]
cmp w9,w11
csel w9,w9,w11,gt
.endm
.macro Ag p0,p1
sbcs xzr,x\p0,x\p1
.endm
.macro Ak p0,p1,p2
msub x\p0,x\p0,x\p1,x\p2
.endm
.macro EP
V 10,17
A3 10,1
msub x17,x10,x10,x11
cmp x17,x10,lsl #1
ccmp x10,x27,#2,ls
.endm
.macro AX p0,p1
sub w\p0,w\p1,w\p0
.endm
.macro Am p0,p1
subs x\p0,x\p1,x\p0
.endm
.macro C4 p0,p1,p2,p3
ldr x\p0,[x\p1,w\p2,sxtw #\p3]
.endm
.macro C9 p0,p1,p2,p3
str x\p0,[x\p1,w\p2,sxtw #\p3]
.endm
.macro ER
ldr w12,[x0,x11]
D 11,4
O 12,0
cneg w12,w12,mi
F 11,48
orr w9,w12,w9
.endm
.macro ET
G 20,19,112
G 22,21,96
G 24,23,80
G 26,25,64
G 28,27,48
G 29,30,32
.endm
.macro n p0,p1
cbnz x\p0,\p1
.endm
.macro CA
bl u128_shr
.endm
.macro Ax p0,p1,p2
msub x\p0,x\p1,x\p2,x\p0
.endm
.macro Cx
A 11,17
m 13,29
A7 10,1
.endm
.macro Cg
bl u128_mul256
.endm
.macro EU
G 20,19,64
H 25,16
G 22,21,48
G 24,23,32
ldp x29,x30,[sp],#80
.endm
.macro A2 p0,p1,p2
asr x\p0,x\p1,#\p2
.endm
.macro Cy p0,p1,p2
H \p0,\p1
mul x\p2,x\p2,x\p2
umulh x\p2,x\p2,x\p0
.endm
.macro EA
msub x10,x9,x0,x8
mul x9,x10,x9
.endm
.macro EC
Ey
D 21,3
st64b x0,[x11]
D 11,64
.endm
.macro r p0,p1
cmp w\p0,w\p1
.endm
.macro CE p0,p1,p2
add x\p0,x\p1,x\p1,lsl #\p2
.endm
.macro Cn p0
str x9,[x\p0,x8]
D 8,8
.endm
.macro Ap p0,p1,p2
ldrb w\p0,[x\p1,#\p2]
.endm
.macro Ac p0,p1
ldr x\p0,[x\p1]
.endm
.macro EE
C 17,48
C 1,64
C 2,56
C 4,72
.endm
.macro C5 p0,p1,p2,p3
add x\p0,x\p1,w\p2,sxtw #\p3
.endm
.macro Az p0,p1,p2
csel w\p0,w\p1,w\p2,eq
.endm
.macro Aq p0
clz x\p0,x\p0
.endm
.macro C6 p0,p1
staddb w\p0,[x\p1]
.endm
.macro CF p0,p1,p2
stp x\p0,x\p1,[sp,#\p2]!
.endm
.macro Cz p0
ldr x8,[x\p0,w8,uxtw #3]
.endm
.macro C7 p0,p1,p2
extr x\p0,x\p1,x\p0,#\p2
.endm
.macro CW p0,p1
madd x\p0,x\p1,x\p1,x\p0
.endm
.macro EW
Ac 14,11
str x21,[x14],#8
str x14,[x11],#8
D 21,3
.endm
.macro EY
R 3,4611686018427387903
R 4,9223372036854775806
.endm
.macro Ar p0,p1,p2
str w\p0,[x\p1,#\p2]
.endm
.macro E0
bl subq_row12_i64
.endm
.macro EF p0
bl bareiss_mul2_slow
cbnz w0,\p0
.endm
.macro EG
C 21,108
C 22,112
C 24,6
.endm
.macro C0 p0,p1
lsl x\p0,x\p0,#\p1
.endm
.macro Cp p0,p1,p2
i \p0,\p1,\p2
smulh x\p2,x\p1,x\p2
.endm
.macro EZ
ldrsw x12,[x10,x11,lsl #2]
AE 12,9,11,3
D 11,1
.endm
.macro Ea
Ay 11,2
Ay 12,3
AZ 10,6,11
C3 10,11,14
C3 10,12,17
.endm
.macro Ec
O 9,20
A9 11,7
C9 11,3,6,3
T .LY
A 11,zr
E 9,zr
.endm
.macro p p0
b.gt \p0
.endm
.macro Cq
Ew
J 20,19,80
.endm
.macro W
ret
.endm
.macro Ck p0,p1,p2
strb w\p0,[x\p1,w\p2,uxtw]
.endm
.macro AM p0,p1,p2
sbc x\p0,x\p1,x\p2
.endm
.macro E1 p0
movk x\p0,#64,lsl #32
.endm
.macro A0 p0
b.hi \p0
.endm
.macro x p0
b.ge \p0
.endm
.macro C8 p0,p1
mul x\p0,x\p1,x\p0
.endm
.macro E2
bl gso_row_i32
.endm
.macro AW p0,p1,p2
sub w\p0,w\p1,#\p2
.endm
.macro s p0,p1
cbz w\p0,\p1
.endm
.macro Ed
z 8,360
A1 8,1
O 8,256
t 8,360
A0 .L0
.endm
.macro Ee
h 11,19,13,25
h 14,11,13,26
F 14,0
.endm
.macro CG p0,p1
mul x\p0,x\p1,x\p1
.endm
.macro Ef
G 27,28,80
E6
ldp x29,x30,[sp],#96
.endm
.macro A5 p0
b.hs \p0
.endm
.macro AP p0,p1
cbnz w\p0,\p1
.endm
.macro A6 p0
b.lo \p0
.endm
.macro Cr p0
cinc x\p0,x\p0,hs
.endm
.macro E3
D 8,1
D 9,96
.endm
.macro CK p0,p1
sbc x\p0,x\p1,x\p0
.endm
.macro CN p0,p1
mul x\p0,x\p0,x\p1
.endm
.macro Eg
ldr w11,[x1,x9]
ldr w12,[x0,x9]
.endm
.macro A8 p0
b.le \p0
.endm
.macro E4 p0
stp xzr,xzr,[x\p0]
.endm
.macro AY p0,p1,p2
A \p0,\p1
A \p2,\p1
.endm
.macro Ek
K 14,10,15,11
j 16,13,29
b .LE
.endm
.macro Em
K 3,28,4,21
K 5,23,6,22
A 7,19
.endm
.macro CP p0,p1
orr x\p0,x\p0,x\p1
.endm
.macro CR p0,p1
orr x\p0,x\p1,x\p0
.endm
.macro CT p0
mov x\p0,sp
.endm
.macro En
K 14,10,15,11
A 16,13
m 13,29
.endm
.macro Ep
ldr x12,[x4],#8
Ac 13,11
y 9,1
.endm
.macro AA p0
b.ls \p0
.endm
.macro Ae p0,p1,p2
add w\p0,w\p1,w\p2
.endm
.macro CX p0,p1,p2
madd x\p0,x\p1,x\p0,x\p2
.endm
.macro EK
AC 12,14
AC 12,13
.endm
.macro Er
str w11,[x0,x9]
D 9,4
F 9,48
.endm
.macro CY p0,p1
sub x\p0,x\p1,x\p0
.endm
.macro E5 p0
sbcs xzr,x\p0,xzr
.endm
.macro C1 p0,p1,p2
adds x\p0,x\p1,x\p2
.endm
.macro CZ p0,p1
lsl x\p0,x\p0,x\p1
.endm
.macro Ct p0,p1
csel w\p0,w\p1,w\p0,eq
.endm
.macro Ca p0,p1
sub w\p0,w\p0,w\p1
.endm
.macro Et
AR 13,29
ccmp x10,x9,#0,lt
.endm
.macro Eu
C 20,48
L 21,1532
C 22,32
.endm
.macro Aw p0,p1,p2
lsl x\p0,x\p1,#\p2
.endm
.p2align 4
.globl w15_s4_q2_ellipse_scan
.type w15_s4_q2_ellipse_scan,%function
w15_s4_q2_ellipse_scan:
S 0,.L08
S 1,.L08
CF 29,30,-96
E9
J 27,28,80
A 30,0
N 19,2,0,0
N 20,3,0,16
N 4,5,0,32
N 6,7,0,48
Z 21,0,64
F 19,0
A8 .Li
F 5,0
T .Li
I 6,7
p .Li
S 21,.Li
sub x22,x7,x6
D 22,1
K 23,1,24,22
Aw 29,19,1
o 8,19,5
A3 8,20
n 8,.L9
A2 8,20,63
eor x9,x20,x8
m 9,8
A3 9,21
n 9,.L9
A2 8,2,63
eor x9,x2,x8
m 9,8
A2 8,4,63
eor x10,x4,x8
m 10,8
CP 9,10
A3 9,28
n 9,.L9
A2 8,3,63
eor x9,x3,x8
m 9,8
A3 9,35
n 9,.L9
e 8,6,512
e 9,7,512
CP 8,9
F 8,1024
A0 .L9
Aw 25,19,2
CG 8,20
Ax 8,25,5
i 9,2,20
C0 9,1
Ax 9,25,4
CG 10,2
Ax 10,25,3
A7 6,1
h 11,8,6,9
madd x11,x11,x6,x10
Aw 13,8,1
h 12,13,6,9
V 12,8
Aw 14,29,32
h 17,20,6,2
m 14,17
Y 26,29,1
R 27,0x7fffffff
R 15,0
R 25,0
.p2align 4
.L0c:
ldp w8,w9,[x21],#8
AR 11,12
V 12,13
m 14,20
T .L0b
C1 17,15,25
csel x17,x17,x15,gt
udiv x10,x11,x17
EP
A0 .L5O
.LD:
sub x25,x10,x15
A 15,10
j 16,14,15
sub x10,x14,x15
V 10,26
udiv x16,x16,x29
udiv x10,x10,x29
r 10,8
csel w10,w8,w10,lt
r 16,9
csel w16,w9,w16,gt
subs w17,w16,w10
T .L0b
stp w10,w16,[x23],#8
add x24,x24,w17,uxtw
y 22,1
M .L0c
b .L5
.L0b:
E8
M .L0c
b .L5
.L5O:
S 11,.L5R
S 10,.L5N
I 10,27
AA .L5P
.L5N:
clz x17,x11
R 10,64
CY 17,10
A3 17,1
R 10,1
CZ 10,17
.L5P:
udiv x17,x11,x10
EP
AA .LD
.L5Q:
udiv x17,x11,x10
A9 17,10
A3 17,1
I 17,10
A5 .LD
A 10,17
b .L5Q
.L5R:
R 10,0
b .LD
.L9:
h 25,20,6,2
h 8,5,6,4
h 26,8,6,3
h 27,5,6,8
V 27,5
Aw 28,5,1
.LC:
ldpsw x8,x9,[x21],#8
I 8,9
p .LB
neg x10,x25
sdiv x10,x10,x29
I 10,8
csel x10,x8,x10,lt
I 10,9
csel x10,x9,x10,gt
h 11,19,10,25
h 12,11,10,26
F 12,0
A8 .L0a
I 10,8
A8 .L09
Y 13,10,1
Ee
p .L09
K 10,13,12,14
b .L0a
.L09:
I 10,9
x .LB
e 13,10,1
Ee
p .LB
K 10,13,12,14
.L0a:
K 11,12,14,10
A 15,12
h 13,29,10,25
j 16,13,19
m 13,19
CU
A8 .L5L
.L5K:
Cx
CU
p .L5K
.L5L:
Cu
x .L5J
.L5M:
A 15,17
V 16,29
D 14,1
Cu
T .L5M
.L5J:
E7
Q .L5
.p2align 4
.L0g:
ldpsw x8,x9,[x21],#8
I 10,8
ccmp x9,x14,#8,ge
T .L60
X 11,20,10
AR 11,27
V 13,20
p .L5Z
CU
A8 .L0d
.L5S:
Cx
CU
p .L5S
.L0d:
X 15,20,14
AR 15,27
V 16,20
V 27,28
p .LF
.LE:
Cu
x .L0e
.L5T:
A 15,17
V 16,29
D 14,1
Cu
T .L5T
.L0e:
E7
M .L0g
b .L5
.LF:
m 16,29
AF 15,16
A7 14,1
p .LF
E7
M .L0g
b .L5
.L5Z:
AR 13,29
x .L5U
I 10,9
x .L7
.L5Y:
AR 11,13
D 10,1
A8 .L5V
Et
T .L5Y
b .L7
.L5V:
I 14,10
x .L0d
V 27,28
Ek
.L5U:
AF 13,29
A8 .L7
.L5X:
I 10,8
A8 .L7
AF 11,13
A7 10,1
A8 .L5W
AF 13,29
p .L5X
b .L7
.L5W:
V 27,28
En
.L0f:
CU
A8 .L0e
Cx
b .L0f
.L60:
I 8,9
p .L7
Z 6,30,56
EM
X 11,20,10
V 11,27
V 13,20
X 15,20,14
V 15,27
V 16,20
V 27,28
I 10,8
T .L63
I 10,9
p .L66
.L61:
F 11,0
p .L6b
CU
A8 .LG
.L65:
Cx
CU
p .L65
b .LG
.L63:
A 10,8
h 17,19,10,25
h 11,17,10,26
h 13,29,10,25
m 13,19
b .L61
.L66:
A7 21,8
b .LC
.L6b:
AR 13,29
x .L67
I 10,9
x .La
.L6a:
AR 11,13
D 10,1
A8 .LG
Et
T .L6a
b .La
.L67:
AF 13,29
A8 .La
.L69:
I 10,8
A8 .La
AF 11,13
A7 10,1
A8 .L68
AF 13,29
p .L69
b .La
.L68:
En
b .L0f
.LG:
I 14,10
T .L6c
I 14,9
p .L64
.L62:
F 15,0
p .LF
b .LE
.L6c:
Ek
.L64:
A 14,9
h 17,19,14,25
h 15,17,14,26
h 16,29,14,25
V 16,19
b .L62
.L7:
V 27,28
.La:
V 27,28
E8
Q .L5
Z 6,30,56
EM
b .LC
.LB:
E8
Q .L5
V 25,20
V 26,27
V 27,28
b .LC
.L5:
A 0,24
Ef
W
.Li:
Ef
.L08:
R 0,-1
W
.size w15_s4_q2_ellipse_scan,.-w15_s4_q2_ellipse_scan
.p2align 4
.type w18_wheel_pm_row_asm,%function
w18_wheel_pm_row_asm:
R 9,9
.L6e:
Ap 10,1,0
Ap 11,4,0
Ap 12,5,0
Ea
Ap 13,1,1
Ap 14,4,1
Ap 15,5,1
Ay 14,2
Ay 15,3
AZ 13,6,11
C3 13,14,14
C3 13,15,17
c 10,13,0,0
Ap 10,1,2
Ap 11,4,2
Ap 12,5,2
Ea
v 10,0,16
D 0,24
D 1,3
D 4,3
D 5,3
y 9,1
M .L6e
W
.size w18_wheel_pm_row_asm,.-w18_wheel_pm_row_asm
.p2align 4
.type w18_wheel_emit_row_asm,%function
w18_wheel_emit_row_asm:
ldp w5,w6,[x4,#0]
ldp w7,w8,[x4,#8]
R 9,27
.L6d:
ldr w10,[x1],#4
and x11,x10,#0xff
ubfx x12,x10,#8,#8
ubfx x13,x10,#16,#8
k 14,10,24
A9 11,5
A9 12,6
A9 13,7
A9 14,8
l 15,2,11,3
AZ 11,3,6
c 11,15,0,0
l 16,2,12,3
AZ 12,3,6
c 12,16,0,16
l 15,2,13,3
AZ 13,3,6
c 13,15,0,32
l 16,2,14,3
AZ 14,3,6
c 14,16,0,48
D 0,64
y 9,1
M .L6d
W
.size w18_wheel_emit_row_asm,.-w18_wheel_emit_row_asm
.globl w18_s4_wheel_init
.p2align 2
.type w18_s4_wheel_init,@function
w18_s4_wheel_init:
Cq
sub sp,sp,#1,lsl #12
Af 3936
K 21,5,19,4
K 20,3,22,2
E 23,1
E 8,zr
E 9,zr
C 10,4
C 11,2
Y 12,29,27
.L4p:
O 8,3
Q .L4F
O 8,0
C 14,3
Az 13,10,zr
s 14,.L4E
.L4D:
O 14,3
add w15,w9,#1
sub w14,w14,#1
Az 16,11,zr
orr w16,w16,w13
Ck 16,12,15
add w15,w9,#2
orr w17,w16,#0x1
Ck 17,12,9
A1 9,3
Ck 16,12,15
AP 14,.L4D
.L4E:
A1 8,1
b .L4p
.L4F:
C 25,27
Y 1,29,54
udiv w24,w0,w25
msub w0,w24,w25,w0
Cf
Y 1,29,81
E 0,24
Cf
udiv w24,w23,w25
Y 1,29,108
msub w0,w24,w25,w23
Y 23,29,108
Cf
Y 1,29,135
E 0,24
Cf
A 8,zr
Y 9,29,162
.L4G:
F 8,27
Q .L4H
AG 10,23,8
Ay 10,23
strb w10,[x9,x8]
D 8,1
b .L4G
.L4H:
g 26,1,12
g 27,1,12
A 24,zr
C 25,27
D 26,3666
D 27,3558
.L4I:
F 24,108
Q .L4q
ldr w8,[x22],#4
j 1,26,24
udiv w23,w8,w25
msub w0,w23,w25,w8
Cf
j 1,27,24
E 0,23
Cf
D 24,27
b .L4I
.L4q:
g 9,1,12
g 12,1,12
g 14,1,12
D 9,3666
D 12,3396
g 15,1,12
A 8,zr
Y 10,29,54
e 11,9,81
D 12,3
Y 13,29,27
D 14,3531
D 15,3504
.L4r:
F 8,27
Q .L4s
AG 16,10,8
AG 17,9,8
j 0,11,8
ldurb w1,[x0,#-54]
sturb w17,[x12,#-3]
AG 17,13,16
Ay 16,10
strb w17,[x14,x8]
ldurb w17,[x0,#-27]
Ay 16,13
sturb w1,[x12,#-2]
strb w16,[x15,x8]
ldrb w16,[x0]
D 8,1
sturb w17,[x12,#-1]
strb w16,[x12],#4
b .L4r
.L4s:
g 9,1,12
g 10,1,12
g 11,1,12
g 13,1,12
g 15,1,12
g 17,1,12
g 0,1,12
g 1,1,12
A 8,zr
D 9,3136
D 10,2880
D 11,2624
Y 12,29,27
D 13,3531
C 14,2
D 15,3504
C 16,4
D 17,2624
D 0,2880
D 1,3136
.L4t:
F 8,8
Q .L4w
U 3,9,8,5
U 4,10,8,5
U 5,11,8,5
A 2,zr
v zr,3,24
v zr,4,24
v zr,5,24
.L4u:
F 2,27
Q .L4v
AG 3,12,2
AG 4,13,2
tst w8,w3
AG 3,15,2
cset w5,ne
tst w8,w4
strb w5,[x1,x2]
Az 4,zr,14
tst w8,w3
strb w4,[x0,x2]
Az 3,zr,16
strb w3,[x17,x2]
D 2,1
b .L4u
.L4v:
D 8,1
D 1,32
D 0,32
D 17,32
b .L4t
.L4w:
g 11,1,12
g 12,1,12
g 13,1,12
D 11,1760
g 14,1,12
A 8,zr
Y 9,29,81
Y 10,29,27
D 11,16
D 12,3136
D 13,2880
D 14,2624
.L4x:
F 8,27
Q .L4y
AG 15,9,8
AG 16,10,8
D 8,1
AG 17,9,15
Ay 15,10
AZ 16,12,5
AZ 15,13,5
Ay 17,10
q 0,1,16
q 2,4,15
AZ 17,14,5
ldp x3,x16,[x16,#16]
ldp x5,x15,[x15,#16]
CR 0,2
CR 1,4
q 2,4,17
CR 3,5
CP 15,16
CP 0,2
ldp x2,x17,[x17,#16]
CP 1,4
c 0,1,11,-16
o 16,3,2
CP 15,17
stp x16,x15,[x11],#32
b .L4x
.L4y:
F 21,0
L 8,24
g 25,1,12
csel x21,x8,x21,eq
g 22,1,12
A 24,zr
D 25,1760
Y 26,29,135
D 22,1760
A 23,21
.L4z:
F 24,27
Q .L4A
AG 8,26,24
Y 4,29,108
Y 5,29,162
K 0,23,1,22
A 6,20
AG 9,26,8
U 2,25,8,5
U 3,25,9,5
bl w18_wheel_pm_row_asm
D 24,1
D 23,216
D 22,32
b .L4z
.L4A:
g 23,1,12
K 22,zr,20,19
D 23,3558
.L4B:
F 22,27
Q .L4C
j 8,23,22
g 1,1,12
L 4,8
ldrb w9,[x8]
Ap 10,8,27
Ap 11,8,54
ldrb w8,[x8,#81]
D 1,3396
A 0,20
mul w9,w9,w24
K 2,21,3,19
mul w10,w10,w24
mul w11,w11,w24
mul w8,w8,w24
stp w9,w10,[sp,#8]
stp w11,w8,[sp,#16]
bl w18_wheel_emit_row_asm
D 22,1
D 20,1728
b .L4B
.L4C:
add sp,sp,#1,lsl #12
Aa 3936
Cd
W
.L5F:
.size w18_s4_wheel_init,.L5F-w18_s4_wheel_init
.p2align 2
.type build_f3_3_add18,@function
build_f3_3_add18:
C 10,3641
E 8,zr
E 9,zr
mul w11,w0,w10
lsr w10,w11,#15
lsl w12,w10,#3
add w11,w12,w11,lsr #15
sub w12,w0,w11
C 11,171
mul w11,w12,w11
lsr w11,w11,#9
sub w13,w11,w11,lsl #2
add w12,w13,w12
O 12,2
csinc w13,wzr,w12,eq
O 13,2
csinc w14,wzr,w13,eq
.L4J:
O 8,3
Q .L4M
Ae 15,8,10
E 17,11
AW 16,15,3
O 15,2
csel w15,w16,w15,hi
C 16,3
add w15,w15,w15,lsl #3
s 16,.L4L
.L4K:
AW 0,17,3
O 17,2
add w2,w9,#1
csel w0,w0,w17,hi
sub w16,w16,#1
A1 17,1
add w0,w0,w0,lsl #1
add w0,w0,w15
Ae 3,0,13
Ck 3,1,2
add w2,w9,#2
Ae 3,0,12
Ck 3,1,9
add w0,w0,w14
Ck 0,1,2
A1 9,3
AP 16,.L4K
.L4L:
A1 8,1
b .L4J
.L4M:
W
.L5G:
.size build_f3_3_add18,.L5G-build_f3_3_add18
.globl w18_s4_pt_build_2z16
.p2align 2
.type w18_s4_pt_build_2z16,@function
w18_s4_pt_build_2z16:
Cq
sub sp,sp,#7,lsl #12
Af 2368
E 8,3
N 10,9,0,80
N 3,5,0,120
A 20,1
Z 11,0,64
J 8,2,256
g 2,6,12
P 10,160
Z 10,0,48
D 2,2616
P 3,248
N 3,6,0,136
N 8,13,0,16
A 15,zr
Z 4,0,32
AY 14,zr,16
P 10,120
Z 10,0,96
A 17,zr
P 11,144
Z 11,0,72
E 1,zr
ldr x0,[x0,#152]
J 3,5,104
C 3,-1
P 11,152
K 11,9,12,10
J 6,0,128
e 0,2,24
neg x2,x4
P 4,80
m 3,13
C 4,6
R 5,-4294967296
R 6,4294967296
A 7,13
.L4N:
F 2,1
T .L4Z
k 19,2,13
Cy 21,120,19
R 21,1
E1 21
I 19,21
x .L56
.L4Z:
D 14,1
AW 19,1,3
O 1,0
c 3,7,0,-24
V 2,6
V 3,8
c 16,17,0,-8
m 16,9
m 17,10
Ar 1,0,16
Az 1,4,19
F 14,80
v 15,0,8
D 0,48
V 15,5
V 7,8
M .L4N
.L56:
mov w14,w14
H 0,80
j 17,8,13
P 14,88
C 14,1
g 2,5,12
m 14,0
C 0,-1
AY 16,zr,15
CY 17,0
m 13,8
C 0,3
R 1,4294967296
D 2,2872
R 3,4294967296
.L5d:
F 14,1
T .L5o
k 4,14,13
Cy 5,120,4
R 5,1
E1 5
I 4,5
x .L5w
.L5o:
j 4,2,16
D 15,1
O 0,6
Ar 0,4,40
A1 0,3
D 16,48
c 11,12,4,16
V 11,9
V 12,10
v 3,4,32
Ct 0,zr
V 3,1
V 14,1
F 15,79
u 17,13,4
m 17,8
m 13,8
M .L5d
.L5w:
G 8,9,152
e 10,20,96
P 10,96
g 10,6,12
E 11,15
D 10,2616
P zr,176
A 14,zr
add x8,x8,x8,lsl #1
add x9,x9,x9,lsl #1
C 0,1
P 20,192
C0 8,1
P 8,40
Aw 8,9,1
e 9,10,24
J 9,11,56
P 8,32
g 8,5,12
D 8,2872
D 8,24
P 8,48
.L5x:
H 8,88
s 8,.L4R
H 8,176
g 9,1,12
H 10,56
A 25,zr
D 9,56
C0 8,30
.L4O:
Z 11,10,8
H 12,80
Am 11,8
csel x11,x11,xzr,gt
m 11,12
F 11,1
T .L4P
A3 11,13
Cy 12,120,11
R 12,1
E1 12
I 11,12
x .L03
b .L4Q
.L4P:
A 11,zr
.L4Q:
N 12,13,10,-24
D 25,1
Ar zr,9,116
u 11,12,9
N 11,12,10,-8
c 13,11,9,16
AK 11,10,16
D 10,48
v 12,9,32
Ar 11,9,96
H 11,88
D 9,120
I 11,25
M .L4O
H 8,88
E 25,8
b .L03
.L4R:
E 25,zr
.L03:
H 8,176
t 25,188
D 8,1
P 8,72
H 8,64
s 8,.L4W
G 9,8,72
A 16,14
H 12,64
H 11,48
t 25,188
U 10,8,9,30
g 8,1,12
C 9,120
D 8,56
umaddl x9,w25,w9,x8
Ae 8,12,25
CY 10,0
.L4S:
Z 13,11,8
A9 13,10
F 13,1
T .L4T
A3 13,13
Cy 14,120,13
R 14,1
E1 14
I 13,14
x .L4V
b .L4U
.L4T:
A 13,zr
.L4U:
N 14,15,11,-24
y 12,1
Ar zr,9,116
u 13,14,9
N 13,14,11,-8
c 15,13,9,16
AK 13,11,16
D 11,48
v 14,9,32
z 14,188
Ar 13,9,96
D 9,120
A1 14,1
t 14,188
M .L4S
t 8,188
.L4V:
A 14,16
.L4W:
A 9,zr
P 25,168
.L4X:
F 9,7
P 14,240
A0 .L4Y
R 8,8589934591
orr x28,x8,x9,lsl #33
b .Ly
.L4Y:
F 9,11
A0 .L50
R 8,-51539607553
U 28,8,9,34
b .Ly
.L50:
F 9,15
M .L51
R 28,274877906944
b .Ly
.L51:
R 8,-240518168577
U 28,8,9,35
.Ly:
G 23,21,136
F 9,0
G 22,19,152
C 8,15
t 0,308
g 0,1,12
Ct 8,zr
E 1,zr
L 26,304
L 27,308
D 0,56
E 2,25
Em
L 24,312
t 8,304
J 27,26,16
t zr,8
str x24,[sp]
P 9,216
bl add_rad_half18
E 8,0
g 0,1,12
z 2,188
D 0,56
E 1,25
Em
J 27,26,16
L 19,312
t 8,8
str x24,[sp]
bl add_rad_half18
H 8,176
H 9,216
U 12,8,9,4
s 0,.L52
z 13,304
H 14,240
EE
O 13,15
EG
M .L54
AW 8,12,16
U 9,20,12,3
Cz 20
str x8,[x9]
AW 8,12,12
Cz 20
v 8,9,32
AW 8,12,8
Cz 20
v 8,9,64
AW 8,12,4
Cz 20
b .L53
.L52:
U 8,20,12,3
H 9,128
H 14,240
str x9,[x8]
v 9,8,32
v 9,8,64
A 8,9
.L53:
H 9,96
C 0,1
AE 8,9,12,3
b .L5u
.L54:
C 8,24
H 9,128
A 10,zr
umaddl x11,w0,w8,x19
z 8,308
C 0,1
P 12,208
t 8,228
t 13,204
.L55:
lsl w8,w0,w10
U 16,12,10,2
tst w8,w13
Q .L58
AW 8,16,16
ldr x9,[x20,w8,uxtw #3]
.L57:
AE 9,20,16,3
b .L5t
.L58:
z 15,228
tst w15,w8
Q .L57
A 7,zr
E 6,zr
E 28,zr
E 20,zr
E 9,zr
E 30,zr
E 23,zr
AY 27,zr,26
AY 0,zr,25
L 5,312
J 16,14,232
.L59:
ldp w8,w13,[x5,#8]
ldp w12,w15,[x5]
I 10,8
cinc w12,w12,hs
I 10,13
cinc w13,w15,hs
subs w12,w13,w12
x .L5b
.L5a:
D 5,24
I 5,11
A6 .L59
b .L5j
.L5b:
Z 13,5,16
I 10,8
add w19,w12,#1
csel x8,x1,x17,hs
csel x15,x4,x2,hs
csel x16,x22,x21,hs
ldr x8,[x13,x8]
ldr x15,[x13,x15]
ldr w13,[x13,x16]
.L5c:
O 19,6
csel w3,w19,w24,lt
O 6,1
Q .L5e
AP 6,.L5f
C 6,1
K 0,15,27,8
E 30,13
E 20,3
b .L04
.L5e:
C 6,2
K 25,15,26,8
E 23,13
E 9,3
b .L04
.L5f:
P 15,288
A 16,14
r 20,9
E 6,20
E 7,9
K 4,27,14,26
K 15,0,12,25
E 17,30
E 28,23
AA .L5g
E 6,9
E 7,20
K 4,26,14,27
K 15,25,12,0
E 17,23
E 28,30
.L5g:
r 7,3
P 8,296
t 13,284
AA .L5h
G 2,22,288
E 8,3
E 1,13
b .L5i
.L5h:
K 22,14,2,12
E 8,7
G 12,14,288
E 7,3
E 1,28
E 28,13
.L5i:
r 6,8
csel w24,w6,w8,ls
csel w13,w8,w6,ls
csel w8,w17,w1,ls
csel w17,w1,w17,ls
H 1,256
csel x21,x4,x22,ls
csel x4,x22,x4,ls
csel x22,x15,x2,ls
csel x15,x2,x15,ls
I 16,1
A5 .Lz
AW 1,24,1
sub w2,w13,w24
E 6,20
add w24,w2,w1,lsl #1
A 20,27
E 27,30
A 30,11
A 11,0
E 0,9
E 9,23
A 23,26
A 26,25
C 25,13
AX 13,7
R 7,5376
AX 24,25
lsl w1,w1,#3
movk x7,#11812,lsl #16
mul w2,w24,w2
movk x7,#14132,lsl #32
add w17,w17,w17,lsl #3
lsr x1,x7,x1
P 14,272
A 25,26
A 26,23
E 23,9
E 9,0
add w13,w13,w2,lsr #1
H 2,264
and w1,w1,#0x3f
A 0,11
A 11,30
E 30,27
U 7,2,16,6
C 2,81
A 27,20
madd w8,w8,w2,w28
Ae 28,13,1
E 20,6
lsl w13,w28,#9
c 21,12,7,16
H 12,248
c 4,15,7,48
E 6,zr
e 14,16,1
add w8,w8,w17
add x12,x12,w13,uxtw #3
z 13,284
c 8,22,7,32
H 8,272
EE
u 12,8,7
G 15,8,288
EG
.L04:
Ca 19,3
O 19,1
T .L5a
A 12,8
H 8,40
V 12,8
H 8,32
V 15,8
A 8,12
b .L5c
.L5j:
O 6,1
Q .L5k
AP 6,.L5l
S 7,.L5q
lsl w8,w28,#9
G 12,9,240
add w8,w8,#7,lsl #12
add x8,x9,w8,uxtw #3
H 9,264
C3 9,12,6
str x8,[x7]
b .L5r
.L5k:
H 8,256
I 14,8
A5 .Lz
lsl w9,w20,#3
H 13,264
H 15,104
add w12,w30,#810
sub w9,w9,#8
U 8,13,14,6
D 14,1
add x9,x15,w9,uxtw #3
c 27,zr,8,16
u 9,zr,8
H 9,240
c 12,0,8,32
stp xzr,xzr,[x8,#48]
AZ 9,13,6
b .L5p
.L5l:
r 20,9
AA .L5m
K 12,0,15,27
E 16,30
E 8,20
b .L5n
.L5m:
A 12,25
K 25,0,15,26
A 26,27
E 16,23
E 23,30
E 8,9
E 9,20
.L5n:
H 13,256
I 14,13
A5 .Lz
C 17,14
AW 13,9,1
Ca 8,9
Ca 17,9
H 0,264
add w9,w23,w23,lsl #3
mul w13,w13,w17
U 17,0,14,6
add w9,w16,w9
D 14,1
A1 9,729
add w8,w8,w13,lsr #1
H 13,112
c 9,25,17,32
c 26,zr,17,16
lsl w8,w8,#6
c 15,12,17,48
add x8,x13,w8,uxtw #3
u 8,zr,17
H 8,240
U 9,0,8,6
.L5p:
H 20,192
C 0,1
EE
EG
b .L5s
.L5q:
H 9,128
.L5r:
H 20,192
C 0,1
.L5s:
H 12,208
z 13,204
H 8,232
AE 9,20,8,3
.L5t:
D 10,1
F 10,4
M .L55
.L5u:
H 9,216
H 25,168
D 9,1
F 9,16
M .L4X
H 8,72
F 8,4
P 8,176
Q .L5v
b .L5x
.Lz:
C 14,-1
.L5v:
E 0,14
add sp,sp,#7,lsl #12
Aa 2368
Cd
W
.L5H:
.size w18_s4_pt_build_2z16,.L5H-w18_s4_pt_build_2z16
.p2align 2
.type add_rad_half18,@function
add_rad_half18:
str x30,[sp,#-96]!
G 10,9,112
r 1,2
z 8,104
J 28,27,16
J 26,25,32
ldr w11,[x10]
ldr w12,[x9]
J 24,23,48
J 22,21,64
J 20,19,80
P 9,8
A5 .L07
C 15,120
E 14,2
H 13,96
umaddl x15,w1,w15,x0
sub x14,x14,w1,uxtw
C 16,1073741823
C 17,4
C 0,1
C 21,-1
.L5C:
Ac 20,15
Am 20,3
b.mi .L07
umulh x20,x20,x4
D 20,1
clz x22,x20
CZ 20,22
C7 20,22,53
N 23,22,15,8
ldr x20,[x5,x20,lsl #3]
V 22,16
j 28,20,22
sub x27,x23,x20
lsr w24,w28,#30
k 22,28,32
k 23,27,32
O 24,0
cinc w20,w22,ne
r 20,23
T .L5D
sub w24,w17,w27,lsr #30
sub w25,w17,w28,lsr #30
AK 26,15,116
s 12,.LA
tbnz w26,#1,.L5E
lsl w20,w21,w24
lsl w30,w21,w25
r 23,22
bic w1,w20,w30
orn w20,w20,w30
and w1,w1,w12
and w12,w20,w12
csel w1,wzr,w1,lt
csel w12,w12,w1,gt
b .LA
.L5E:
AK 20,15,80
AK 30,15,88
r 20,23
M .L5y
r 24,30
M .L05
AK 1,15,84
E 30,24
r 1,22
M .L05
AK 1,15,92
E 30,24
r 25,1
Q .LA
.L05:
lsl w1,w21,w24
lsl w20,w21,w30
eon w30,w20,w1
b .L5z
.L5y:
lsl w1,w21,w24
lsl w30,w21,w30
sub w20,w20,#1
r 20,23
bic w1,w1,w30
Az 30,1,zr
.L5z:
AK 1,15,92
AK 20,15,84
lsl w2,w21,w25
lsl w1,w21,w1
add w19,w20,#1
r 19,22
bic w9,w1,w2
eon w1,w2,w1
csel w9,w9,wzr,eq
r 20,22
csel w9,w9,w1,ne
and w9,w30,w9
and w12,w9,w12
.LA:
lsr w9,w27,#30
lsl w1,w0,w24
lsr w2,w28,#30
A2 30,27,32
stp w23,w22,[x15,#80]
O 9,0
lsl w9,w0,w25
stp w24,w25,[x15,#88]
Az 28,zr,1
O 2,0
orr w1,w26,#0x2
csel w27,w9,wzr,ne
Ar 1,15,116
tbnz w26,#0,.L5B
.L5A:
C 9,37856
C 1,43691
movk w9,#4,lsl #16
movk w1,#43690,lsl #16
A9 9,30
N 2,19,15,24
C8 1,9
X 2,30,6
X 19,30,7
A3 1,33
sub w1,w1,w1,lsl #2
c 30,2,15,40
V 2,6
add w9,w1,w9
AK 1,15,96
c 19,2,15,56
O 9,2
V 19,7
csinc w2,wzr,w9,eq
v 19,15,72
stp w9,w2,[x15,#100]
add w9,w1,w9
add w1,w1,w2
stp w9,w1,[x15,#108]
orr w9,w26,#0x3
Ar 9,15,116
b .L06
.L5B:
Z 20,15,40
I 30,20
Q .L06
Y 9,20,1
I 30,9
M .L5A
N 9,1,15,48
C 26,2
ldp w20,w19,[x15,#96]
sub x2,x1,x7
c 9,1,15,64
m 9,6
AW 1,19,1
O 19,0
v 2,15,56
AK 2,15,108
Ct 1,26
c 30,9,15,40
stp w1,w19,[x15,#100]
add w1,w20,w1
stp w1,w2,[x15,#108]
.L06:
C 9,24
orr w1,w28,w27
umaddl x9,w8,w9,x13
A1 8,1
orr w11,w1,w11
stp w23,w22,[x9]
stp w24,w25,[x9,#8]
v 15,9,16
.L5D:
y 14,1
D 15,120
M .L5C
.L07:
E 0,8
H 8,8
str w11,[x10]
G 20,19,80
G 22,21,64
str w12,[x8]
G 24,23,48
G 26,25,32
G 28,27,16
ldr x30,[sp],#96
W
.L5I:
.size add_rad_half18,.L5I-add_rad_half18
.globl s4_prered_lll_w18
.p2align 2
.type s4_prered_lll_w18,@function
s4_prered_lll_w18:
R 8,-1152921504606846976
R 9,-1152921504606846973
A9 8,0
I 8,9
A6 .L1f
k 8,0,1
neg x9,x0,lsr #1
K 15,2,10,zr
.L15:
F 10,88
Q .L1m
A4 11,1,10
D 10,8
I 11,8
ccmp x11,x9,#8,le
x .L15
.L1f:
C 0,-1
W
.L1m:
Cq
Af 2128
K 8,zr,9,15
.L1r:
F 8,12
Q .L0S
A 10,zr
.L1B:
F 10,96
Q .L0M
str xzr,[x9,x10]
D 10,8
b .L1B
.L0M:
E3
b .L1r
.L0S:
C 8,96
C 9,104
C 10,1
str x0,[x15]
.L10:
F 8,1152
Q .L11
ldr x11,[x1],#8
str x11,[x15,x8]
D 8,96
str x10,[x15,x9]
D 9,104
b .L10
.L11:
E 16,zr
C 17,96
R 24,-1152921504606846976
R 25,-1
R 26,-2305843009213693951
str x0,[sp]
P 15,16
.L12:
O 16,40
Q .Lf
AY 10,zr,9
C 8,-1
R 27,-1
A 11,15
.L13:
F 10,12
Q .L14
ldr x12,[x11],#96
F 12,0
cneg x12,x12,mi
cset w13,ne
I 12,9
csel x9,x12,x9,hi
I 12,27
cset w14,lo
tst w13,w14
csel x27,x12,x27,ne
csel w8,w10,w8,ne
D 10,1
b .L13
.L14:
tbnz w8,#31,.Lf
cmp x9,#8,lsl #12
AA .Lf
umaddl x10,w8,w17,x15
A 9,zr
E 28,8
C 8,8
.L16:
F 8,96
Q .L17
A4 11,10,8
D 8,8
F 11,0
cneg x11,x11,mi
CR 9,11
b .L16
.L17:
I 27,9
AA .Lf
umaddl x21,w28,w17,x15
Aq 9
k 22,27,1
A 20,zr
E 8,zr
AW 23,9,75
A 19,15
t 16,12
Ac 10,21
P 10,24
.L18:
F 20,12
Q .L1c
I 20,28
Q .Lo
h 0,20,17,15
Ac 9,0
F 9,0
cneg x10,x9,mi
I 10,22
V 10,22
ccmp x27,x10,#2,hi
A0 .Lo
udiv x10,x10,x27
H 11,24
eor x9,x9,x11
F 9,0
clz x11,x10
cneg x2,x10,lt
Ae 9,23,11
O 9,54
A5 .L1a
.L19:
A 1,21
E0
H 15,16
C 17,96
C 8,1
b .Lo
.L1a:
A 9,zr
.L1b:
F 9,96
Q .L19
A4 10,21,9
A4 12,19,9
D 9,8
i 11,2,10
A2 13,12,63
smulh x10,x2,x10
Am 11,12
CK 10,13
AR 11,24
adc x10,x10,x25
I 11,26
Ag 10,25
A5 .L1b
.Lo:
D 20,1
D 19,96
b .L18
.L1c:
z 16,12
A1 16,1
AP 8,.L12
.Lf:
A 9,zr
E 8,zr
C 10,64
A 11,15
.L1d:
F 9,12
Q .L1g
AY 13,zr,12
.L1e:
A4 14,11,13
D 13,8
F 14,0
cneg x14,x14,mi
F 13,96
CR 12,14
M .L1e
Aq 12
D 9,1
D 11,96
AX 12,10
r 12,8
csel w8,w12,w8,hi
b .L1d
.L1g:
O 8,30
AA .L1j
.L1h:
A 0,15
bl p0a_lagrange_i128
H 15,16
s 0,.Lq
.Lp:
C 0,-1
.L1i:
Aa 2128
Cd
W
.L1j:
M .Lq
K 8,zr,9,15
.L1k:
F 8,12
Q .Lq
AY 11,zr,10
.L1l:
F 11,96
Q .L1n
A4 12,9,11
D 11,8
CW 10,12
b .L1l
.L1n:
A3 10,61
E3
S 10,.L1k
b .L1h
.Lq:
E 23,zr
Y 24,29,20
L 25,1432
L 26,136
L 19,1384
C 28,96
Eu
.L1o:
Y 1,29,20
A 0,15
bl p0b_gram_lagrange_w18
AP 0,.Lp
H 15,16
A 8,zr
L 9,1532
.L1p:
F 8,12
Q .L1t
AG 11,24,8
A 10,zr
E 12,zr
umaddl x11,w11,w28,x15
.L1q:
F 10,12
Q .L1s
l 13,11,10,3
F 13,0
cneg x14,x13,mi
A3 14,21
n 14,.Lp
O 13,0
str w13,[x9,x10,lsl #2]
D 10,1
cneg w14,w13,mi
orr w12,w14,w12
b .L1q
.L1s:
h 10,8,20,21
clz w11,w12
D 9,48
AX 11,22
str w11,[x19,x8,lsl #2]
AE 10,25,8,3
D 8,1
b .L1p
.L1t:
A 8,zr
L 9,232
.L1u:
F 8,96
Q .L1v
Cn 26
D 9,96
b .L1u
.L1v:
Cw
E 3,zr
P zr,32
E2
AP 0,.L1
Cw
C 3,1
E2
s 0,.L1A
.L1:
O 23,2
Q .Lp
H 15,16
A 8,zr
L 19,1384
Eu
A 9,15
.L1w:
F 8,12
Q .L1z
l 10,25,8,3
A 11,zr
.L1x:
F 11,12
Q .L1y
EZ
b .L1x
.L1y:
E3
b .L1w
.L1z:
A1 23,1
b .L1o
.L1A:
C 21,1
C 8,1
t zr,12
P 8,24
.LK:
L 8,40
C5 17,26,21,3
A 27,zr
C5 16,8,21,3
E 20,21
AW 1,21,1
.LL:
j 22,20,27
O 22,11
p .L0P
l 3,17,27,3
j 21,1,27
R 9,-2147483649
R 10,-4294967298
C4 8,3,21,3
A9 9,8
I 9,10
A0 .L1C
L 0,1432
A 28,1
L 1,1384
L 2,136
L 5,36
A 26,3
E 3,22
E 4,21
E 19,23
K 23,16,24,17
bl size_reduce_kj
A 3,26
L 26,136
A 1,28
C 28,96
A 17,24
Y 24,29,20
A 16,23
E 23,19
AP 0,.L1
C4 8,3,21,3
.L1C:
CG 9,8
L 11,40
l 12,16,27,3
ldr x11,[x11,w21,sxtw #3]
smulh x10,x8,x8
C7 9,10,32
i 10,9,11
smulh x9,x9,x11
extr x9,x9,x10,#32
A9 9,12
F 9,1
T .L1
o 10,9,11
R 13,36028797018963967
I 10,13
p .L1D
C 10,500
C 13,401
C8 10,9
C8 13,11
I 10,13
T .LM
b .L1E
.L1D:
C 13,500
C 15,401
w 10,9,13
C8 13,9
Cp 14,11,15
I 13,14
Ag 10,15
T .LM
.L1E:
Y 8,22,11
D 27,1
s 8,.LL
H 8,24
r 22,8
T .LL
Ae 21,20,27
Cw
E 3,21
E2
E 8,21
P 8,24
s 0,.LK
b .L1
.LM:
z 10,12
A1 10,1
O 10,900
t 10,12
A0 .L1
C5 14,25,20,3
clz x13,x9
C 1,34
L 0,1384
subs w13,w1,w13
C5 15,26,20,3
l 17,14,27,3
C4 16,25,21,3
csel w13,wzr,w13,lo
C9 17,25,21,3
C5 17,0,20,2
C4 10,26,21,3
AE 16,14,27,3
lsr x14,x9,x13
ldr w16,[x0,w21,sxtw #2]
C9 3,26,21,3
AE 10,15,27,3
ldr w15,[x17,x27,lsl #2]
str w15,[x0,w21,sxtw #2]
str w16,[x17,x27,lsl #2]
S 14,.L1
asr x15,x11,x13
C 16,2147483647
I 15,16
p .L1F
C0 15,32
sdiv x15,x15,x14
b .L1G
.L1F:
sdiv x15,x11,x9
C 16,67108863
I 15,16
p .L1
msub x16,x15,x9,x11
asr x16,x16,x13
C0 16,32
sdiv x16,x16,x14
AZ 15,16,32
.L1G:
F 15,1
T .L1
asr x12,x12,x13
w 13,15,8
sxtw x0,w20
L 5,40
AW 1,20,1
add x16,x27,w20,sxtw
C0 12,32
i 17,15,8
j 19,20,27
sdiv x12,x12,x14
Cp 14,12,11
A2 12,8,63
madd w15,w15,w12,w13
C5 12,5,20,3
j 20,1,27
extr x13,x11,x14,#32
H 14,24
extr x11,x15,x17,#32
Aw 15,0,3
sxtw x14,w14
.L1H:
I 16,14
x .L1I
U 17,26,16,3
D 16,1
ldr x17,[x17,#8]
j 0,17,15
C4 4,17,21,3
l 1,0,27,3
i 2,1,8
smulh x3,x1,x8
C7 2,3,32
CY 2,4
AE 2,0,27,3
i 3,2,11
smulh x4,x2,x11
C7 3,4,32
j 0,1,3
C9 0,17,21,3
b .L1H
.L1I:
F 13,1
C9 9,5,21,3
AE 13,12,27,3
C9 11,10,21,3
T .Ln
z 8,12
tst w8,#0xff
Q .Ln
R 8,-4398046511104
R 9,-8796093022208
A9 8,11
I 8,9
AA .Ln
.L0N:
O 19,1
csinc w21,w20,wzr,gt
b .LK
.Ln:
E 21,zr
.L0O:
H 8,24
r 21,8
p .L0N
Cw
E 3,21
E2
A1 21,1
s 0,.L0O
b .L1
.L0P:
A 19,zr
C 21,1
.L0Q:
F 21,12
Q .L0V
l 20,26,21,3
A 22,19
.L0R:
e 8,22,1
F 8,1
T .L0U
l 8,20,22,3
R 9,-2147483649
V 8,9
R 9,-4294967297
I 8,9
A5 .L0T
L 0,1432
L 1,1384
L 2,136
L 5,36
E 3,21
E 4,22
bl size_reduce_kj
AP 0,.L1
.L0T:
A7 22,1
b .L0R
.L0U:
D 21,1
D 19,1
b .L0Q
.L0V:
H 9,16
A 8,zr
.L0W:
F 8,12
Q .L0Z
l 10,25,8,3
A 11,zr
.L0X:
F 11,12
Q .L0Y
EZ
b .L0X
.L0Y:
E3
b .L0W
.L0Z:
z 8,12
z 9,36
L 1,1432
H 2,16
ldr x0,[sp]
mov w8,w8
v 8,2,3664
v 9,2,3672
bl bareiss_verify_and_polish
Y 24,29,20
C 28,96
L 26,136
s 0,.L1i
b .L1
.L45:
.size s4_prered_lll_w18,.L45-s4_prered_lll_w18
.p2align 2
.type subq_row12_i64,@function
subq_row12_i64:
q 8,9,1
q 10,11,0
N 12,13,0,16
Ak 8,2,10
N 14,15,0,32
N 16,17,0,48
Ak 9,2,11
N 10,11,1,16
N 3,4,0,64
Ak 10,2,12
Ak 11,2,13
N 12,13,1,32
u 8,9,0
Ak 12,2,14
Ak 13,2,15
N 14,15,1,48
c 10,11,0,16
N 9,10,1,80
Ak 14,2,16
Ak 15,2,17
N 16,17,1,64
c 12,13,0,32
msub x8,x17,x2,x4
N 11,17,0,80
Ak 16,2,3
c 14,15,0,48
Ak 9,2,11
Ak 10,2,17
c 16,8,0,64
c 9,10,0,80
W
.L46:
.size subq_row12_i64,.L46-subq_row12_i64
.p2align 2
.type p0a_lagrange_i128,@function
p0a_lagrange_i128:
Af 432
J 22,21,400
L 21,128
J 20,19,416
K 20,0,19,zr
J 29,30,336
L 29,336
J 28,27,352
J 26,25,368
J 24,23,384
P 0,16
.L2m:
F 19,192
Q .L2w
AY 0,20,1
bl dot12_i128
j 8,21,19
D 19,16
D 20,96
u 0,1,8
b .L2m
.L2w:
E 8,zr
L 10,128
L 26,32
R 28,2305843009213693950
.L2x:
O 8,8
Q .L2t
H 19,16
A 23,zr
stp w8,wzr,[sp]
.L2y:
F 23,12
Q .L2s
C 8,96
H 20,16
A 25,zr
CX 8,23,20
P 8,8
U 8,10,23,4
P 8,24
.L2z:
F 25,12
Q .L2r
I 23,25
Q .L8
U 8,10,25,4
q 22,21,8
o 8,22,21
S 8,.L8
H 8,24
q 27,24,8
I 22,27
Ag 21,24
A5 .L8
G 0,8,8
C 9,96
h 1,25,9,8
bl dot12_i128
K 2,22,3,21
bl round_div_i128
S 0,.LW
A 8,zr
R 13,1152921504606846975
.L2n:
F 8,96
Q .L2o
A4 9,20,8
i 10,9,0
smulh x11,x9,x0
A4 9,19,8
A2 12,9,63
AF 9,10
AM 10,12,11
C1 11,9,13
Cr 10
I 28,11
ngcs xzr,x10
A6 .LW
Cn 26
b .L2n
.LW:
L 10,128
.L8:
D 25,1
D 20,96
b .L2z
.L2o:
L 0,32
L 1,32
bl dot12_i128
I 0,27
L 10,128
sbcs xzr,x1,x24
A5 .L8
A 8,zr
.L2p:
F 8,96
Q .L2q
A4 9,26,8
Cn 19
b .L2p
.L2q:
H 9,24
C 8,1
t 8,4
u 0,1,9
b .L8
.L2r:
D 23,1
D 19,96
b .L2y
.L2s:
ldp w8,w9,[sp]
A1 8,1
AP 9,.L2x
.L2t:
A 10,zr
L 8,128
.L2u:
A 9,10
F 10,12
Q .L2v
U 10,8,9,4
ldp x11,x10,[x10]
orr x11,x10,x11,lsr #61
e 10,9,1
S 11,.L2u
.L2v:
G 20,19,416
F 9,12
G 22,21,400
csetm w0,lo
G 24,23,384
G 26,25,368
G 28,27,352
G 29,30,336
Aa 432
W
.L4h:
.size p0a_lagrange_i128,.L4h-p0a_lagrange_i128
.p2align 2
.type p0b_gram_lagrange_w18,@function
p0b_gram_lagrange_w18:
Cq
Af 1424
K 19,1,30,0
A 8,zr
L 9,264
e 10,0,48
L 11,168
L 12,264
L 13,264
.L2A:
CE 21,8,1
U 7,30,21,5
AZ 21,9,5
q 14,15,7
CG 16,14
madd x0,x15,x15,x16
N 16,17,7,16
CW 0,16
madd x2,x17,x17,x0
N 0,1,7,32
CW 2,0
madd x4,x1,x1,x2
N 2,3,7,48
CW 4,2
madd x6,x3,x3,x4
N 4,5,7,64
CW 6,4
madd x22,x5,x5,x6
ldp x6,x7,[x7,#80]
CW 22,6
CW 22,7
AE 22,21,8,3
AE 22,11,8,3
S 8,.L2M
K 21,zr,22,10
A 23,13
.L2H:
N 24,25,22,-48
CN 24,14
X 24,25,15
N 25,26,22,-32
X 24,25,16
X 24,26,17
N 25,26,22,-16
X 24,25,0
X 24,26,1
q 25,26,22
X 24,25,2
X 24,26,3
N 25,26,22,16
X 24,25,4
X 24,26,5
N 25,26,22,32
D 22,96
X 24,25,6
X 24,26,7
AE 24,12,21,3
D 21,1
I 8,21
str x24,[x23],#96
M .L2H
.L2M:
D 8,1
D 13,8
D 12,96
F 8,12
M .L2A
A 8,zr
.L2W:
strb w8,[x19,x8]
D 8,1
F 8,12
M .L2W
E 16,zr
C 8,4095
C 1,1
L 26,168
L 20,264
C 17,129
L 2,72
EY
t 8,28
P 30,16
.L2X:
A 8,zr
C 9,1
.L2Y:
AG 10,19,9
A 12,8
l 11,26,10,3
.L2B:
AG 13,19,12
l 14,26,13,3
I 14,11
A8 .L2C
e 14,12,1
j 15,19,12
A7 12,1
F 14,1
strb w13,[x15,#1]
p .L2B
A 11,zr
b .L2D
.L2C:
e 11,12,1
.L2D:
D 9,1
D 8,1
strb w10,[x19,w11,sxtw]
F 9,12
M .L2Y
Ap 8,19,11
ldr x8,[x26,x8,lsl #3]
cmp x8,#2,lsl #12
T .L2V
Aq 8
E 11,zr
C 27,11
AX 8,17
stp w16,w8,[sp,#8]
.L2E:
AG 5,19,27
E 8,zr
t 11,44
P 27,32
CE 10,5,1
lsl w24,w1,w5
Aw 6,5,3
l 9,26,5,3
P 5,64
U 12,30,10,5
U 21,20,10,5
z 10,28
orr w28,w11,w10
J 12,6,48
.L2F:
Y 25,27,1
AG 10,19,25
lsl w11,w1,w10
orr w11,w11,w24
tst w11,w28
Q .L2
l 11,26,10,3
F 11,1
T .L2U
I 11,9
x .L2
l 12,21,10,3
F 12,0
cneg x14,x12,mi
cmp x14,x11,lsr #1
AA .L2
k 15,11,58
k 13,11,1
n 15,.Lt
j 15,13,11
I 14,15
A0 .Lt
k 15,9,58
n 15,.Lt
sub x13,x9,x14,lsl #1
j 22,13,11
F 22,1
T .L2
I 22,9
x .L2
CE 20,10,1
F 12,1
R 8,-1
cneg x23,x8,ge
.L2G:
U 1,30,20,5
H 0,48
A 2,23
E0
L 8,264
K 0,21,2,23
U 1,8,20,5
L 20,264
E0
G 6,5,56
R 4,9223372036854775806
H 30,16
R 3,4611686018427387903
L 2,72
C 1,1
orr w28,w28,w24
C 8,1
AE 22,21,5,3
A 9,22
b .L2
.Lt:
A9 13,14
I 11,13
AA .L2I
.L2:
F 27,1
A 27,25
p .L2F
b .L2Q
.L2I:
udiv x13,x13,x11
k 15,11,52
F 12,0
cneg x23,x13,lt
n 15,.LX
k 15,9,52
F 13,15
ccmp x15,#0,#0,ls
M .LX
i 12,13,11
sub x12,x12,x14,lsl #1
h 22,12,13,9
F 22,1
ccmp x22,x9,#0,ge
x .L2
b .L2J
.LX:
i 14,23,11
A2 16,23,63
A2 0,12,63
w 15,23,11
subs x14,x14,x12,lsl #1
X 15,16,11
C7 12,0,63
w 17,14,23
CX 16,14,17
CK 12,15
CN 14,23
CN 12,23
C1 22,14,9
adc x12,x16,x12
F 22,1
E5 12
T .L2
I 22,9
E5 12
x .L2
.L2J:
z 12,12
Aq 11
AX 11,12
clz x12,x13
lsr w11,w11,#1
Ca 11,12
A1 11,64
O 11,60
A0 .L2K
CE 20,10,1
b .L2G
.L2K:
C 11,96
A 12,zr
umaddl x11,w10,w11,x20
.L2L:
I 6,12
M .L2N
AE 22,2,5,3
b .L2O
.L2N:
A4 13,11,12
i 14,13,23
smulh x15,x13,x23
A4 13,21,12
A2 16,13,63
AF 13,14
AM 14,16,15
C1 15,13,3
Cr 14
I 4,15
ngcs xzr,x14
A6 .L2
str x13,[x2,x12]
.L2O:
D 12,8
F 12,96
M .L2L
C 8,96
H 0,48
A 2,23
umaddl x1,w10,w8,x30
A 20,30
E0
L 2,72
A 8,zr
.L2P:
A4 9,2,8
Cn 21
F 8,96
M .L2P
G 6,5,56
orr w28,w28,w24
C 8,1
K 9,22,30,20
C 1,1
L 20,264
EY
b .L2
.L2Q:
s 8,.L2S
U 10,20,5,3
z 11,44
H 27,32
A 8,zr
AE 9,26,5,3
.L2R:
A4 9,21,8
D 8,8
F 8,96
str x9,[x10],#96
M .L2R
orr w11,w24,w11
b .L2T
.L2S:
z 11,44
H 27,32
.L2T:
y 27,1
A0 .L2E
z 16,8
E 0,zr
s 11,.Lu
A1 16,1
C 17,129
t 11,28
O 16,22
M .L2X
b .Lu
.L2U:
C 0,-1
.Lu:
Aa 1424
Cd
W
.L2V:
E 0,zr
b .Lu
.L4i:
.size p0b_gram_lagrange_w18,.L4i-p0b_gram_lagrange_w18
.p2align 2
.type gso_row_i32,@function
gso_row_i32:
ldr w8,[x4]
A1 8,1
O 8,1536
str w8,[x4]
AA .L35
C 0,-1
W
.L35:
Af 192
C4 9,0,3,3
C4 8,1,3,3
O 3,0
P 30,96
J 28,27,112
J 26,25,128
J 24,23,144
J 22,21,160
J 20,19,176
A8 .L31
ldpsw x19,x10,[x9]
d 11,12,9,8
d 14,13,9,16
d 6,5,9,24
d 4,17,9,32
d 16,15,9,40
A 7,zr
E 20,3
CT 21
C 22,2147483647
C 23,-2
.L37:
l 25,0,7,3
ldpsw x26,x27,[x25]
smull x26,w26,w19
f 26,27,10
d 28,27,25,8
f 26,28,11
f 26,27,12
d 28,27,25,16
f 26,28,14
f 26,27,13
d 28,27,25,24
f 26,28,6
f 26,27,5
d 28,27,25,32
f 26,28,4
ldpsw x28,x25,[x25,#40]
f 26,27,17
f 26,28,16
smaddl x25,w25,w15,x26
C0 25,16
S 7,.L39
l 26,1,7,3
A 27,zr
.L38:
l 28,26,27,3
l 30,21,27,3
D 27,1
I 7,27
Cp 24,30,28
C7 24,28,32
m 25,24
M .L38
.L39:
l 26,2,7,3
AE 25,21,7,3
F 26,1
T .Lv
j 24,25,22
I 24,23
A0 .L2Z
Aw 24,25,32
sdiv x25,x24,x26
b .L30
.L2Z:
sdiv x27,x25,x26
F 27,0
cneg x24,x27,mi
A3 24,26
n 24,.Lv
msub x24,x27,x26,x25
clz x25,x26
C 28,34
CY 25,28
asr x28,x24,x25
lsr x25,x26,x25
C0 24,32
C0 28,32
sdiv x24,x24,x26
A3 26,31
F 26,0
sdiv x25,x28,x25
csel x24,x25,x24,ne
U 25,24,27,32
.L30:
AE 25,8,7,3
D 7,1
I 7,20
M .L37
b .L32
.L31:
d 10,11,9,4
d 12,14,9,12
d 13,6,9,20
d 5,4,9,28
d 17,16,9,36
ldrsw x15,[x9,#44]
.L32:
ldrsw x9,[x9]
O 3,1
smull x9,w9,w9
AC 9,10
AC 9,11
AC 9,12
AC 9,14
AC 9,13
AC 9,6
AC 9,5
AC 9,4
AC 9,17
AC 9,16
AC 9,15
C0 9,16
T .L34
E 10,3
CT 11
.L33:
ldr x12,[x8],#8
y 10,1
ldr x13,[x11],#8
Cp 14,13,12
extr x12,x12,x14,#32
m 9,12
M .L33
.L34:
F 9,1
T .Lv
E 0,zr
C9 9,2,3,3
b .L36
.Lv:
C 0,-1
.L36:
G 20,19,176
H 30,96
G 22,21,160
G 24,23,144
G 26,25,128
G 28,27,112
Aa 192
W
.L4j:
.size gso_row_i32,.L4j-gso_row_i32
.p2align 2
.type size_reduce_kj,@function
size_reduce_kj:
E 10,3
ldr w11,[x5]
ldr x3,[x2,w3,sxtw #3]
A1 11,1
C4 7,3,4,3
O 11,2400
str w11,[x5]
AA .L3h
.L3a:
C 0,-1
W
.L3h:
Y 11,7,1
A 9,0
E 6,4
A3 11,31
A 8,1
ldr x0,[x0,w10,sxtw #3]
C4 1,9,4,3
ldr x4,[x2,w4,sxtw #3]
F 11,2
A0 .L3c
A 9,zr
.L3l:
Eg
AX 11,12
Er
M .L3l
O 6,1
T .L3n
E 9,6
A 11,3
.L3m:
Ep
CY 12,13
str x12,[x11],#8
M .L3m
.L3n:
EN
R 11,-4294967296
Ec
.L3b:
ER
M .L3b
b .L3i
.L3c:
R 9,-8589934592
movk x9,#32768,lsl #16
I 7,9
A6 .L3k
A 9,zr
.L3d:
Eg
add w11,w12,w11
Er
M .L3d
O 6,1
T .L3f
E 9,6
A 11,3
.L3e:
Ep
A9 12,13
str x12,[x11],#8
M .L3e
.L3f:
EN
R 11,4294967296
Ec
.L3g:
ER
M .L3g
.L3i:
lsr w11,w9,#21
AP 11,.L3a
clz w9,w9
C 11,32
AX 9,11
b .L3j
.LY:
A1 9,1
.L3j:
E 0,zr
str w9,[x8,w10,sxtw #2]
W
.L3k:
A 2,8
E 5,10
b size_reduce_general
.L4k:
.size size_reduce_kj,.L4k-size_reduce_kj
.p2align 2
.type bareiss_verify_and_polish,@function
bareiss_verify_and_polish:
Cq
Af 1280
K 19,2,21,1
AY 9,zr,8
e 15,2,1152
L 10,400
.L3o:
A4 11,21,9
ldpsw x12,x13,[x11]
smull x12,w12,w12
AC 12,13
d 14,13,11,8
EK
d 14,13,11,16
EK
d 14,13,11,24
EK
d 14,13,11,32
AC 12,14
ldpsw x14,x11,[x11,#40]
AC 12,13
AC 12,14
smaddl x11,w11,w11,x12
F 11,1
T .L0
str x11,[x10,x9]
I 11,8
D 9,8
csel x8,x11,x8,gt
F 9,96
M .L3o
H 10,400
C 27,1
v zr,19,1160
v 27,19,1152
Aq 8
C 11,64
A2 9,10,63
v 10,19,1168
L 24,496
AX 8,11
P 10,344
e 10,19,1168
v 9,19,1176
e 7,19,1360
e 28,19,1568
Ac 9,21
t 8,180
e 8,24,96
P 15,192
e 25,19,1552
C 4,1568
J 0,10,32
C 5,11
A 23,25
ldpsw x10,x11,[x9]
d 12,13,9,8
d 14,15,9,16
d 16,17,9,24
d 0,1,9,32
d 2,3,9,40
P 8,216
e 8,24,40
C 9,192
P 8,200
C 8,2
A 22,28
J 8,7,328
E 8,27
P 8,352
J 11,10,144
J 13,12,128
J 15,14,112
J 17,16,96
J 1,0,80
J 3,2,64
J 25,28,48
.L3B:
l 8,21,27,3
J 5,4,160
h 4,27,9,7
C 26,1
P 27,320
ldpsw x9,x5,[x8]
J 5,9,304
smull x9,w10,w9
d 10,6,8,8
f 9,11,5
P 4,360
J 6,10,288
f 9,12,10
d 10,11,8,16
f 9,13,6
J 11,10,272
f 9,14,10
d 10,12,8,24
f 9,15,11
J 12,10,256
f 9,16,10
d 10,11,8,32
f 9,17,12
J 11,10,240
f 9,0,10
d 10,12,8,40
smaddl x8,w1,w11,x9
f 8,2,10
J 12,10,224
f 8,3,12
A2 9,8,63
u 8,9,4
e 8,27,1
P 8,208
U 8,24,27,6
P 8,184
.L3F:
I 26,27
A5 .L3M
l 8,21,26,3
G 12,11,304
ldpsw x9,x10,[x8]
smull x9,w9,w11
f 9,10,12
G 12,13,288
d 11,10,8,8
f 9,11,13
f 9,10,12
G 12,14,272
d 11,10,8,16
f 9,11,14
f 9,10,12
G 12,15,256
d 11,10,8,24
f 9,11,15
f 9,10,12
H 12,248
d 11,10,8,32
f 9,11,12
H 12,240
ldpsw x11,x8,[x8,#40]
f 9,10,12
H 10,232
f 9,11,10
H 10,224
smaddl x8,w8,w10,x9
b .L3R
.L3M:
L 8,400
ldr x8,[x8,x27,lsl #3]
.L3R:
C 9,192
G 11,14,344
C8 9,26
smulh x10,x8,x11
CN 8,11
H 11,360
ldr x9,[x7,x9]
ldr x11,[x11]
i 12,9,11
smulh x9,x9,x11
subs x4,x8,x12
AM 5,10,9
r 26,14
csel w8,w26,w14,lt
O 8,2
T .L3s
r 14,26
H 10,216
A 8,zr
csel w9,w14,w26,lt
ubfiz x9,x9,#4,#32
A7 9,16
.L3p:
j 11,19,8
A4 12,22,8
A4 13,28,8
ldr x11,[x11,#1184]
C8 11,4
Ax 11,13,12
U 12,24,8,2
ldr w12,[x12,#112]
s 12,.L3q
Z 13,10,8
tst x13,x11
M .L0
lsr x11,x11,x12
Ac 13,10
C8 11,13
CZ 11,12
asr x4,x11,x12
b .L3r
.L3q:
Ac 12,10
i 4,12,11
.L3r:
D 8,16
D 10,64
I 9,8
M .L3p
A2 5,4,63
.L3s:
cmp x26,w14,sxtw
A8 .L3w
sxtw x20,w14
H 8,200
U 27,8,20,6
.L3t:
AK 8,27,12
O 8,2
M .L3u
U 8,19,20,4
U 11,23,20,4
U 12,25,20,4
Z 9,8,1168
ldr x8,[x8,#1176]
Ac 13,12
w 10,9,4
X 10,9,5
CN 9,4
h 14,8,4,10
q 8,10,11
w 11,13,8
CX 10,13,11
Z 11,12,8
i 12,13,8
madd x11,x11,x8,x10
AK 8,27,8
subs x10,x9,x12
AM 9,14,11
s 8,.L3v
Ac 11,27
tst x11,x10
M .L0
neg w11,w8
lsr x10,x10,x8
lsl x11,x9,x11
lsr x9,x9,x8
CR 10,11
N 12,11,27,-24
w 13,12,10
i 4,12,10
CX 9,12,13
X 9,11,10
CZ 9,8
asr x5,x9,x8
b .LZ
.L3u:
U 8,19,20,4
U 9,23,20,4
U 10,25,20,4
Y 0,27,40
C 24,-1
Z 3,8,1176
Z 2,8,1168
q 6,7,9
q 8,9,10
L 10,384
P 10,24
t 24,16
stp x8,x9,[sp]
EF .L02
G 4,5,384
b .LZ
.L3v:
ldur x8,[x27,#-24]
w 11,8,10
i 4,8,10
CX 9,8,11
ldur x11,[x27,#-16]
h 5,11,10,9
.LZ:
D 20,1
D 27,64
I 20,26
T .L3t
.L3w:
H 27,320
H 7,336
L 24,496
I 26,27
A5 .L3x
H 8,360
C3 8,26,4
u 4,5,8
b .L00
.L3x:
F 4,1
E5 5
T .L0
H 9,192
H 8,208
F 27,11
AZ 8,9,4
u 4,5,8
Q .L00
U 8,9,27,4
clz x9,x5
clz x10,x4
H 20,184
F 5,0
z 5,180
q 2,3,8
C 8,128
Ca 8,9
C 9,64
A 0,20
Ca 9,10
E 6,zr
Az 4,9,8
bl hensel_init_hadamard
H 9,352
cmp x27,w9,uxtw
M .L3y
AK 8,20,52
O 8,1
H 8,208
Ct 9,8
P 9,352
.L3y:
H 7,336
.L00:
H 8,328
D 26,1
D 28,192
D 25,192
I 26,8
M .L3F
G 5,4,160
K 8,5,9,4
.L3z:
j 10,19,9
y 8,1
D 9,16
E4 10
M .L3z
H 8,328
G 11,10,144
G 13,12,128
D 22,192
G 15,14,112
D 8,1
G 17,16,96
D 23,192
G 1,0,80
F 8,13
G 3,2,64
D 4,208
G 25,28,48
A7 5,1
H 27,208
C 9,192
P 8,328
M .L3B
C 8,1360
.L3A:
j 9,19,8
D 8,16
F 8,1552
stp xzr,xzr,[x9]
M .L3A
e 8,19,1360
C 9,1
C 13,192
t zr,360
P 8,320
.L3C:
subs w21,w9,#1
J 21,9,344
T .L3J
C 8,96
E 14,9
umaddl x28,w9,w8,x19
P 14,328
umaddl x20,w21,w8,x19
H 8,320
umaddl x27,w21,w13,x8
umaddl x8,w9,w13,x8
P 8,312
.L3D:
H 8,336
umaddl x8,w14,w13,x8
U 26,8,21,4
q 25,24,26
o 8,25,24
S 8,.L01
H 8,40
C2 9,24,63,10
C3 8,21,4
q 23,22,8
eor x8,x25,x24,asr #63
subs x8,x8,x24,asr #63
extr x11,x22,x23,#1
k 12,22,1
CK 9,10
I 11,8
sbcs xzr,x12,x9
A5 .L01
K 0,25,1,24
K 2,23,3,22
bl round_div_i128
S 0,.L3I
F 0,0
C 8,16777216
C 14,268435455
cneg x10,x0,mi
C 15,536870910
I 10,8
A0 .L0
Ed
A 8,zr
.L3E:
A4 9,20,8
i 11,9,0
smulh x12,x9,x0
A4 9,28,8
A2 13,9,63
AF 9,11
AM 11,13,12
C1 12,9,14
Cr 11
I 15,12
ngcs xzr,x11
A6 .L0
Cn 28
F 8,96
M .L3E
A2 8,0,63
F 21,1
T .L3H
H 1,312
A 9,zr
Aq 10
C 16,128
C 17,64
.L3G:
U 12,27,9,4
ldp x12,x11,[x12]
eor x13,x12,x11,asr #63
C2 14,11,63,15
subs x13,x13,x11,asr #63
sbcs x14,x15,x14
Aq 14
Aq 13
AX 14,16
AX 13,17
csel w13,w13,w14,eq
Ca 13,10
sub w13,w13,#61
cmn w13,#125
A6 .L0
w 13,12,0
U 14,1,9,4
D 9,1
X 13,12,8
CN 12,0
madd x11,x11,x0,x13
q 13,15,14
Am 12,13
CK 11,15
I 21,9
u 12,11,14
M .L3G
q 25,24,26
.L3H:
w 9,23,0
CX 8,23,9
i 9,23,0
X 8,22,0
Am 9,25
CK 8,24
u 9,8,26
.L3I:
H 14,328
C 13,192
.L01:
F 21,0
A7 21,1
A7 20,96
A7 27,192
p .L3D
.L3J:
H 21,352
G 8,22,336
f 8,21,13
H 13,192
sxtw x10,w21
C5 9,13,22,4
e 20,10,1
C5 11,13,21,4
add x8,x8,w22,sxtw #4
q 0,1,9
U 9,13,20,4
ldp x8,x12,[x8]
q 2,3,11
q 4,5,9
eor x8,x8,x12,asr #63
C2 10,12,63,11
subs x6,x8,x12,asr #63
L 8,368
AM 7,11,10
P 8,8
L 8,384
str x8,[sp]
bl lovasz_45_fast
AP 0,.L3K
Ed
G 2,3,384
A 0,19
G 4,5,368
E 1,21
bl bareiss_polish_swap
AP 0,.L0
O 21,1
csinc w20,w22,wzr,gt
.L3K:
O 20,12
E 9,20
C 13,192
T .L3C
Z 8,19,1152
Z 9,19,1160
z 10,360
eor x8,x8,#0x1
mov w10,w10
CP 8,9
v 10,19,3680
n 8,.L0
H 9,32
Z 10,19,1352
Z 11,19,1344
umulh x8,x9,x9
mul x9,x9,x9
I 10,8
ccmp x11,x9,#0,eq
M .L0
A 8,zr
e 9,19,1168
.L3L:
j 10,9,8
ldp x11,x10,[x10]
F 11,1
E5 10
T .L0
D 8,16
F 8,192
M .L3L
z 8,360
s 8,.L3Q
e 8,19,1168
e 9,19,1552
C 10,1
.L3N:
A 11,zr
.L3O:
U 12,9,11,4
U 16,8,11,4
ldp x12,x13,[x12]
eor x12,x12,x13,asr #63
C2 14,13,63,15
subs x12,x12,x13,asr #63
AM 13,15,14
q 14,15,16
extr x13,x13,x12,#63
cmp x14,x12,lsl #1
Ag 15,13
A6 .L0
D 11,1
I 10,11
M .L3O
D 10,1
D 9,192
F 10,12
M .L3N
A 1,zr
e 21,19,1184
e 22,19,1552
R 23,-11
C 0,1
.L3P:
ldp x9,x8,[x22],#208
N 20,19,21,-16
ldp x4,x5,[x21],#16
eor x9,x9,x8,asr #63
C2 10,8,63,11
K 2,20,3,19
stp xzr,xzr,[sp]
subs x6,x9,x8,asr #63
AM 7,11,10
bl lovasz_45_fast
s 0,.L0
adds x23,x23,#1
K 0,20,1,19
A6 .L3P
.L3Q:
E 24,zr
b .L02
.L0:
C 24,-1
.L02:
E 0,24
Aa 1280
Cd
W
.L4l:
.size bareiss_verify_and_polish,.L4l-bareiss_verify_and_polish
.p2align 2
.type dot12_i128,@function
dot12_i128:
AY 10,zr,8
A 9,zr
.L3S:
F 10,96
Q .L3T
A4 11,0,10
A4 12,1,10
D 10,8
Cp 13,12,11
adds x8,x13,x8
adc x9,x11,x9
b .L3S
.L3T:
K 0,8,1,9
W
.L4m:
.size dot12_i128,.L4m-dot12_i128
.p2align 2
.type round_div_i128,@function
round_div_i128:
A 8,0
o 9,0,1
A 0,zr
S 9,.L3V
CF 29,30,-80
J 22,21,48
A 21,3
o 9,2,3
J 20,19,64
A 20,2
CT 29
P 25,16
J 24,23,32
S 9,.Lx
eor x8,x8,x1,asr #63
C2 11,1,63,12
extr x9,x21,x20,#1
k 10,21,1
A 19,1
subs x8,x8,x1,asr #63
CK 11,12
I 9,8
Ag 10,11
A5 .Lw
C1 12,9,20
adc x13,x10,x21
I 12,8
Ag 13,11
A5 .L3Z
C1 22,9,8
adc x23,x10,x11
n 23,.L40
udiv x8,x22,x20
.L3Y:
F 19,0
cneg x0,x8,lt
b .Lx
.L3Z:
F 19,0
R 8,-1
cneg x0,x8,ge
b .Lx
.L40:
clz x8,x21
C 9,128
clz x10,x20
C 11,64
AX 8,9
F 21,0
sub w9,w11,w10
clz x10,x23
Ct 8,9
Ae 9,8,10
O 9,69
A6 .Lw
subs w8,w8,#32
K 0,22,1,23
csel w24,wzr,w8,lo
E 2,24
CA
n 1,.Lw
A 25,0
K 0,20,1,21
E 2,24
CA
e 8,0,1
udiv x8,x25,x8
w 9,20,8
i 10,20,8
X 9,21,8
.L3U:
I 22,10
sbcs xzr,x23,x9
A5 .L3W
AF 10,20
A7 8,1
sbc x9,x9,x21
b .L3U
.Lw:
A 0,zr
.Lx:
EU
.L3V:
W
.L3W:
Am 10,22
CK 9,23
.L3X:
I 10,20
sbcs xzr,x9,x21
A6 .L3Y
AF 10,20
D 8,1
sbc x9,x9,x21
b .L3X
.L4n:
.size round_div_i128,.L4n-round_div_i128
.p2align 2
.type u128_shr,@function
u128_shr:
s 2,.L44
O 2,127
AA .L41
A 0,zr
b .L42
.L41:
O 2,64
A6 .L43
lsr x0,x1,x2
.L42:
A 1,zr
W
.L43:
Aw 8,1,1
E 9,2
mvn w10,w2
lsr x9,x0,x9
lsr x1,x1,x2
CZ 8,10
o 0,8,9
.L44:
W
.L4o:
.size u128_shr,.L4o-u128_shr
.p2align 2
.type row_max_bl32,@function
row_max_bl32:
A 9,zr
E 8,zr
.L1J:
ldr w10,[x0,x9]
D 9,4
O 10,0
cneg w10,w10,mi
F 9,48
orr w8,w10,w8
M .L1J
clz w8,w8
C 9,32
sub w0,w9,w8
W
.L47:
.size row_max_bl32,.L47-row_max_bl32
.p2align 2
.type size_reduce_general,@function
size_reduce_general:
CF 29,30,-96
C 8,-2147483648
C 9,-2147483648
tst x7,#0x8000000000000000
m 8,7
A9 9,7
J 28,27,16
neg x8,x8,lsr #32
A3 9,32
J 26,25,32
J 24,23,48
CT 29
csel x27,x8,x9,ne
J 22,21,64
J 20,19,80
S 27,.L1S
F 27,0
A 26,0
C 9,64
cneg x8,x27,mi
ldr w0,[x2,w6,sxtw #2]
A 20,7
Aq 8
E 19,6
E 23,5
sub w28,w9,w8
K 22,4,21,3
Ae 8,0,28
K 24,2,25,1
O 8,22
T .L1O
A 0,25
bl row_max_bl32
Ae 8,0,28
str w0,[x24,w19,sxtw #2]
O 8,22
A0 .L1R
.L1O:
A 8,zr
.L1P:
F 8,48
Q .L1Q
ldr w9,[x25,x8]
ldr w10,[x26,x8]
msub w9,w9,w27,w10
str w9,[x26,x8]
D 8,4
b .L1P
.L1Q:
ldr w8,[x24,w23,sxtw #2]
Ae 9,0,28
r 8,9
csel w8,w8,w9,gt
O 8,19
A8 .L1K
A 0,26
bl row_max_bl32
O 0,21
AA .L1L
.L1R:
C 0,-1
b .LN
.L1S:
E 0,zr
b .LN
.L1K:
add w0,w8,#1
.L1L:
bic w8,w19,w19,asr #31
A 9,21
str w0,[x24,w23,sxtw #2]
S 8,.L1N
.L1M:
ldr x10,[x22],#8
Ac 11,9
A7 8,1
Ak 10,27,11
str x10,[x9],#8
n 8,.L1M
.L1N:
E 0,zr
sub x8,x20,x27,lsl #32
C9 8,21,19,3
.LN:
Cd
W
.L48:
.size size_reduce_general,.L48-size_reduce_general
.p2align 2
.type bareiss_mul2_slow,@function
bareiss_mul2_slow:
Af 176
o 8,2,3
J 29,30,80
L 29,80
F 8,0
o 8,4,5
k 10,3,63
k 11,5,63
ccmp x8,#0,#4,ne
P 27,96
N 9,8,29,96
cset w27,eq
r 10,11
C 10,1
J 26,25,112
J 20,19,160
A 19,0
E 26,zr
o 11,6,7
cneg w25,w10,ne
J 24,23,128
J 22,21,144
S 11,.LQ
o 10,9,8
S 10,.LQ
k 10,7,63
k 11,8,63
AK 12,29,112
r 10,11
cneg w26,w12,ne
.LQ:
eor x10,x6,x7,asr #63
C2 11,7,63,12
eor x9,x9,x8,asr #63
A2 13,8,63
Z 24,29,120
subs x20,x10,x7,asr #63
eor x10,x8,x8,asr #63
stp xzr,xzr,[x29,#-16]
AM 21,12,11
subs x22,x9,x8,asr #63
stp xzr,xzr,[x29,#-32]
AM 23,10,13
s 27,.L1Z
AP 26,.L20
AY 2,zr,3
AY 4,zr,5
E 25,zr
b .Lg
.L1Z:
eor x8,x4,x5,asr #63
C2 9,5,63,10
eor x11,x2,x3,asr #63
C2 12,3,63,13
subs x2,x8,x5,asr #63
Y 4,29,16
Y 5,29,32
AM 8,10,9
subs x0,x11,x3,asr #63
AM 1,13,12
A 3,8
Cg
s 26,.L1U
.L20:
L 4,32
L 5,16
K 0,20,1,21
K 2,22,3,23
Cg
s 27,.L1T
G 2,3,32
G 4,5,16
.L21:
E 25,26
b .Lg
.L1T:
N 9,8,29,-16
r 25,26
N 13,12,29,-32
G 11,10,32
G 15,14,16
M .L1V
adds x9,x11,x9
adc x8,x10,x8
C1 4,15,13
adcs x5,x14,x12
adcs x2,x9,xzr
cinc x3,x8,hs
b .Lg
.L1U:
N 2,3,29,-16
N 4,5,29,-32
b .Lg
.L1V:
I 11,9
sbcs xzr,x10,x8
A6 .L1W
I 8,10
ccmp x9,x11,#0,eq
M .LP
I 13,15
Ag 12,14
A6 .LP
.L1W:
subs x4,x13,x15
AM 5,12,14
Ag 12,14
cset w12,lo
AF 9,11
sbc x8,x8,x10
subs x2,x9,x12
AM 3,8,zr
.Lg:
o 8,2,4
o 9,3,5
CP 8,9
n 8,.L1X
E 0,zr
E4 24
b .LO
.L1X:
CT 6
A 0,19
bl hensel_div256_ctx
s 0,.L1Y
C 0,-1
b .LO
.L1Y:
ldp x8,x9,[sp]
negs x10,x8
ngc x11,x9
O 25,0
csel x8,x10,x8,lt
csel x9,x11,x9,lt
u 8,9,24
.LO:
G 20,19,160
H 27,96
G 22,21,144
G 24,23,128
G 26,25,112
G 29,30,80
Aa 176
W
.LP:
subs x4,x15,x13
AM 5,14,12
Ag 14,12
cset w12,lo
Am 9,11
CK 8,10
subs x2,x9,x12
AM 3,8,zr
b .L21
.L49:
.size bareiss_mul2_slow,.L49-bareiss_mul2_slow
.p2align 2
.type hensel_init_hadamard,@function
hensel_init_hadamard:
CF 29,30,-80
rbit x8,x3
rbit x9,x2
F 2,0
J 20,19,64
A 19,0
A 0,2
Aq 8
Aq 9
P 25,16
A1 8,64
K 25,2,1,3
Az 20,8,9
J 24,23,32
CT 29
E 2,20
J 22,21,48
E 21,6
E 22,5
E 23,4
A 24,3
CA
C 8,2
msub x9,x0,x0,x8
O 20,64
u 25,24,19
Ar 20,19,48
CN 9,0
EA
EA
EA
Ax 8,9,0
CN 8,9
R 9,-1
lsl x10,x9,x20
csinv x9,x9,x10,hs
O 20,0
Ae 10,22,23
csel x9,xzr,x9,eq
c 8,9,19,32
Ae 9,10,20
AP 21,.Lr
O 20,63
A0 .Lr
O 9,62
A0 .Lr
C 8,1
stp xzr,xzr,[x19,#16]
Ar 8,19,52
b .L23
.Lr:
w 10,0,8
C 12,2
i 11,0,8
X 10,1,8
Am 11,12
w 12,11,8
ngc x10,x10
O 20,63
madd x10,x10,x8,x12
C8 8,11
A0 .LR
O 9,126
A0 .LR
C 9,2
b .L22
.LR:
C 9,3
.L22:
Ar 9,19,52
c 8,10,19,16
.L23:
EU
W
.L4a:
.size hensel_init_hadamard,.L4a-hensel_init_hadamard
.p2align 2
.type lovasz_45_fast,@function
lovasz_45_fast:
Af 128
J 29,30,32
L 29,32
o 8,5,7
J 28,27,48
o 9,3,1
o 10,2,0
J 26,25,64
o 11,4,6
CR 8,9
J 24,23,80
o 9,10,11
A 25,0
J 22,21,96
orr x10,x8,x9,lsr #62
A 21,7
J 20,19,112
K 20,6,22,4
N 15,16,29,96
A 19,2
n 10,.L24
i 8,22,25
CG 12,20
i 10,20,21
umulh x11,x20,x20
AR 8,12
C 12,5
w 9,22,25
CG 13,19
V 11,10
umulh x14,x19,x19
A9 10,11
CE 11,8,2
adc x9,x9,x10
umulh x12,x8,x12
CE 10,9,2
cmp x11,x13,lsl #2
extr x14,x14,x13,#62
A9 10,12
Ag 10,14
A5 .LS
E 0,zr
S 15,.LT
E4 15
u 8,9,16
b .LT
.L24:
clz x10,x8
C 11,128
Aq 9
C 12,64
AX 10,11
F 8,0
AX 9,12
K 23,5,24,3
Az 8,9,10
A 26,1
O 8,59
A6 .L25
AW 27,8,58
K 0,25,1,26
E 2,27
stur x15,[x29,#-8]
P 16,16
CA
P 0,8
K 0,22,1,23
E 2,27
CA
str x0,[sp]
K 0,20,1,21
E 2,27
CA
A 28,0
K 0,19,1,24
E 2,27
CA
G 9,16,8
CG 11,28
ldr x10,[sp]
e 12,0,1
ldur x15,[x29,#-8]
CG 13,12
w 8,10,9
C8 9,10
umulh x10,x28,x28
umulh x12,x12,x12
adds x9,x11,x9
C 11,5
umulh x11,x9,x11
add x9,x9,x9,lsl #2
adc x8,x10,x8
add x8,x8,x8,lsl #2
cmp x9,x13,lsl #2
extr x10,x12,x13,#62
A9 8,11
sbcs xzr,x8,x10
A5 .LS
.L25:
c 15,16,29,96
K 0,25,1,26
K 2,19,3,24
K 4,22,5,23
K 6,20,7,21
ET
Aa 128
b lovasz_45_u256
.LS:
C 0,1
.LT:
ET
Aa 128
W
.L4b:
.size lovasz_45_fast,.L4b-lovasz_45_fast
.p2align 2
.type bareiss_polish_swap,@function
bareiss_polish_swap:
Af 320
J 20,19,304
sxtw x20,w1
e 9,0,1152
J 24,23,272
C5 19,9,1,4
C 8,192
Y 24,20,1
smaddl x10,w1,w8,x0
J 26,25,256
C3 9,24,4
A 26,3
J 29,30,224
q 8,3,19
L 29,224
ldp x9,x11,[x9]
C3 10,24,4
J 28,27,240
K 28,5,25,4
J 22,21,288
A 23,0
Z 21,10,1368
J 9,11,80
N 9,11,19,16
Z 22,10,1360
A 27,2
Y 0,29,80
A 2,8
C 4,128
E 5,zr
C 6,1
J 9,11,64
bl hensel_init_hadamard
Y 0,29,80
Y 6,29,96
K 2,27,3,26
K 4,25,5,28
bl hensel_div256_ctx
E 8,0
C 0,-1
AP 8,.Ls
N 10,9,29,-96
o 8,10,9
S 8,.Ls
C 8,96
J 10,9,40
C 9,12
smaddl x8,w20,w8,x23
S 9,.L28
.L27:
Ac 10,8
ldur x11,[x8,#-96]
A7 9,1
stur x10,[x8,#-96]
str x11,[x8],#8
n 9,.L27
.L28:
C 8,192
smaddl x9,w20,w8,x23
bic w8,w24,w24,asr #31
D 9,1168
S 8,.L2a
.L29:
N 10,11,9,192
A7 8,1
q 13,12,9
u 10,11,9
c 13,12,9,192
D 9,16
n 8,.L29
.L2a:
C 8,208
P 19,56
Y 27,20,11
smaddl x8,w20,w8,x23
C 19,1
C 20,-1
e 28,8,1552
S 27,.L26
.L2b:
N 26,24,28,-16
L 8,112
q 25,23,28
Y 0,29,80
P 8,24
G 8,9,80
K 2,26,3,24
K 4,22,5,21
K 6,25,7,23
t 19,16
stp x8,x9,[sp]
EF .LU
G 4,5,64
L 8,96
Y 0,29,80
K 2,26,3,24
K 6,25,7,23
P 8,24
t 20,16
stp x22,x21,[sp]
EF .LU
G 9,8,112
D 27,1
c 9,8,28,-16
G 10,8,96
stp x10,x8,[x28],#192
n 27,.L2b
.L26:
G 10,9,40
E 0,zr
H 8,56
u 10,9,8
b .Ls
.LU:
C 0,-1
.Ls:
G 20,19,304
G 22,21,288
G 24,23,272
G 26,25,256
G 28,27,240
G 29,30,224
Aa 320
W
.L4c:
.size bareiss_polish_swap,.L4c-bareiss_polish_swap
.p2align 2
.type u128_shl,@function
u128_shl:
s 2,.L2e
O 2,127
AA .L2c
AY 0,zr,1
W
.L2c:
O 2,64
A6 .L2d
lsl x1,x0,x2
A 0,zr
W
.L2d:
k 8,0,1
E 9,2
mvn w10,w2
lsl x9,x1,x9
CZ 0,2
lsr x8,x8,x10
o 1,9,8
.L2e:
W
.L4d:
.size u128_shl,.L4d-u128_shl
.p2align 2
.type u128_mul256,@function
u128_mul256:
w 9,2,0
i 11,3,0
w 10,3,0
i 14,3,1
AR 9,11
w 12,2,1
cset w11,hs
w 13,3,1
AR 10,14
i 15,2,1
i 8,2,0
Cr 13
AR 10,12
cinc x12,x13,hs
AR 9,15
u 8,9,5
adcs x8,x10,x11
cinc x9,x12,hs
u 8,9,4
W
.L4e:
.size u128_mul256,.L4e-u128_mul256
.p2align 2
.type hensel_div256_ctx,@function
hensel_div256_ctx:
Af 128
o 8,5,3
o 9,4,2
J 20,19,112
A 19,6
CR 8,9
J 29,30,32
P 27,48
L 29,32
J 26,25,64
J 24,23,80
J 22,21,96
S 8,.L2f
AK 26,0,48
K 21,5,20,4
K 23,3,22,2
A 24,0
s 26,.L2g
C 8,128
K 0,20,1,21
sub w25,w8,w26
E 2,25
bl u128_shl
o 8,0,1
S 8,.L2h
C 0,-1
b .Lh
.L2f:
E 0,zr
E4 19
b .Lh
.L2g:
K 8,20,9,21
b .L2i
.L2h:
K 0,20,1,21
E 2,26
CA
K 26,0,27,1
K 0,22,1,23
E 2,25
bl u128_shl
o 9,1,27
o 8,0,26
.L2i:
N 3,10,24,8
L 4,16
Ac 2,24
CT 5
w 11,10,8
i 26,10,8
CX 9,10,11
Z 11,24,24
h 25,11,8,9
K 0,26,1,25
Cg
G 9,8,16
C 0,-1
I 8,23
ccmp x9,x22,#0,eq
M .Lh
ldp x9,x8,[sp]
I 8,21
ccmp x9,x20,#0,eq
M .Lh
E 0,zr
u 26,25,19
.Lh:
G 20,19,112
H 27,48
G 22,21,96
G 24,23,80
G 26,25,64
G 29,30,32
Aa 128
W
.L4f:
.size hensel_div256_ctx,.L4f-hensel_div256_ctx
.p2align 2
.type lovasz_45_u256,@function
lovasz_45_u256:
Af 160
J 29,30,96
L 29,96
K 8,5,9,4
J 24,23,112
Z 23,29,64
J 20,19,144
K 19,3,20,2
Y 4,29,16
Y 5,29,32
K 2,9,3,8
J 22,21,128
K 21,7,22,6
Cg
L 4,48
L 5,32
K 0,22,1,21
K 2,22,3,21
Cg
N 9,8,29,-16
G 10,11,48
G 12,15,32
N 13,14,29,-32
adds x9,x10,x9
adc x16,x11,x8
C1 11,12,13
adcs x10,x15,x14
adcs x8,x9,xzr
cinc x9,x16,hs
S 23,.L2j
Z 12,29,72
u 8,9,23
u 11,10,12
.L2j:
C 12,5
CE 13,10,2
CE 21,11,2
umulh x12,x11,x12
extr x14,x10,x11,#62
C7 10,8,62
cmp x21,x11,lsl #2
L 4,16
CT 5
K 0,20,1,19
K 2,20,3,19
j 22,12,13
extr x12,x9,x8,#62
Ag 22,14
cset w11,lo
AR 8,11
Cr 9
C1 23,8,10
adc x24,x9,x12
Cg
G 8,10,8
H 11,24
extr x9,x10,x8,#62
C7 10,11,62
I 9,23
Ag 10,24
A5 .L2k
C 0,1
b .LV
.L2k:
I 24,10
ccmp x23,x9,#0,eq
M .L2l
ldr x9,[sp]
Aw 10,9,2
extr x8,x8,x9,#62
I 21,10
sbcs xzr,x22,x8
cset w0,hs
b .LV
.L2l:
E 0,zr
.LV:
G 20,19,144
G 22,21,128
G 24,23,112
G 29,30,96
Aa 160
W
.L4g:
.size lovasz_45_u256,.L4g-lovasz_45_u256
.align 4
.globl w18_s4_l2loop_2z16
.type w18_s4_l2loop_2z16,%function
w18_s4_l2loop_2z16:
R 2,1
b .L0B
.size w18_s4_l2loop_2z16,.-w18_s4_l2loop_2z16
.align 4
.globl w18_s4_l2loop_batch_2z16
.type w18_s4_l2loop_batch_2z16,%function
w18_s4_l2loop_batch_2z16:
.L0B:
S 2,.L0A
CF 29,30,-128
E9
J 27,28,80
J 1,2,96
A 20,0
ldp w8,w9,[x20,#64]
Z 12,20,144
AK 22,20,72
N 26,27,20,152
Aw 23,27,1
j 13,27,23
R 30,8
.L0J:
H 1,96
Z 21,1,0
S 21,.Le
N 19,16,1,8
N 14,15,1,24
N 10,11,1,40
N 24,25,1,56
N 17,28,1,72
Z 6,20,168
A2 1,10,32
Ax 11,6,1
A2 2,11,32
N 6,7,20,176
X 24,1,6
X 25,1,7
X 24,2,26
X 25,2,27
F 15,0
T .L4
F 16,0
T .L4
F 14,0
x .Lm
S 15,.L4
A2 1,14,30
cmn x1,#1
T .L4
k 1,15,31
n 1,.L4
sub x0,x15,x14,lsl #1
k 1,0,31
n 1,.L4
mul x0,x0,x0
w 2,15,16
n 2,.Lm
i 3,15,16
k 2,3,61
n 2,.Lm
cmp x0,x3,lsl #3
A0 .L4
.Lm:
adr x29,.L0I
Am 16,19
b.pl .LI
F 14,0
x .Le
R 0,0
.L6s:
.Ll2_ff_loop:
subs x21,x21,#1
b.eq .Ll2_on
add x0,x0,#1
subs x16,x16,x14
b.pl .Ll2_fd
adds x14,x14,x15
b.mi .Ll2_ff_loop
.L6r:
.Ll2_ff_end:
b .Le
.Ll2_fd:
.L6q:
V 14,15
uxtw x1,w10
uxtw x2,w8
X 1,0,2
E 10,1
k 2,1,32
sub x3,x0,x2
uxtw x1,w11
uxtw x4,w9
X 1,3,4
uxtw x4,w22
X 1,2,4
E 11,1
k 3,1,32
N 4,5,20,80
X 24,0,4
X 25,0,5
N 4,5,20,176
X 24,2,4
X 25,2,5
X 24,3,26
X 25,3,27
R 6,3
udiv x4,x2,x6
Ax 2,4,6
udiv x4,x3,x6
Ax 3,4,6
udiv x4,x0,x6
Ax 0,4,6
D 0,6
m 0,2
m 0,3
udiv x4,x0,x6
Ax 0,4,6
S 0,.L0E
.L0D:
ldp x17,x28,[x17,#0]
y 0,1
M .L0D
.L0E:
S 3,.L0G
.L0F:
ldp x17,x28,[x17,#16]
y 3,1
M .L0F
.L0G:
S 2,.L0C
.L0H:
ldp x17,x28,[x17,#32]
y 2,1
M .L0H
.L0C:
b .LI
.L0I:
.Ll2_next:
subs x21,x21,#1
b.eq .Ll2_on
adds w10,w10,w8
b.cs .Ll2_c1
adds w11,w11,w9
b.cs .Ll2_c01
ldp x17,x28,[x17,#0]
ldp x2,x3,[x20,#80]
add x24,x24,x2
add x25,x25,x3
subs x16,x16,x14
add x14,x14,x15
b.mi .Ll2_on
.L6u:
.Ll2_step_leaf0_end:
.LI:
.Ll2_loop:
lsr x3,x16,#33
ldrb w3,[x20,x3]
extr w3,w3,w11,#30
extr w3,w3,w10,#30
ldr x19,[x12,x3,lsl #3]
ld64b x0,[x19]
ldrh w4,[x28,x4,lsl #1]
ldr x0,[x0,x4,lsl #3]
br x0
.L6t:
.Ll2_loop_end:
.L6k:
.Ll2_c01:
ldp x17,x28,[x17,#16]
ldp x2,x3,[x20,#96]
add x24,x24,x2
add x25,x25,x3
subs x16,x16,x14
add x14,x14,x15
b.pl .Ll2_loop
.L6l:
.Ll2_c01_end:
b .Ll2_on
.L6m:
.Ll2_c1:
adds w11,w11,w22
b.cs .Ll2_c11
ldp x17,x28,[x17,#32]
ldp x2,x3,[x20,#112]
add x24,x24,x2
add x25,x25,x3
subs x16,x16,x14
add x14,x14,x15
b.pl .Ll2_loop
.L6p:
.Ll2_c1_end:
b .Ll2_on
.L6n:
.Ll2_c11:
ldp x17,x28,[x17,#48]
ldp x2,x3,[x20,#128]
add x24,x24,x2
add x25,x25,x3
subs x16,x16,x14
add x14,x14,x15
b.pl .Ll2_loop
.L6o:
.Ll2_c11_end:
b .Ll2_on
.L4:
.Ll2_go_safe:
P 19,112
adr x29,.LJ
Am 16,19
b .L0K
.LJ:
y 21,1
Q .Le
adds w10,w10,w8
adc w0,wzr,wzr
csel w1,w22,w9,cs
adds w11,w11,w1
adc w0,w0,w0
U 1,17,0,4
q 17,28,1
U 1,20,0,4
N 2,3,1,80
V 24,2
V 25,3
AF 16,14
V 14,15
.L0K:
b.mi .L0L
H 0,112
I 16,0
csel x3,x0,x16,gt
A3 3,33
Ay 3,20
extr w3,w3,w11,#30
extr w3,w3,w10,#30
l 19,12,3,3
ld64b x0,[x19]
ldrh w4,[x28,x4,lsl #1]
ldr x0,[x0,x4,lsl #3]
br x0
.L0L:
F 14,0
T .LJ
.Ll2_on:
.Le:
G 1,2,96
D 1,96
y 2,1
J 1,2,96
M .L0J
G 27,28,80
E6
ldp x29,x30,[sp],#128
.L0A:
W
.size w18_s4_l2loop_batch_2z16,.-w18_s4_l2loop_batch_2z16
.align 4
.globl w18_s4_upper_loop_v7_batch
.type w18_s4_upper_loop_v7_batch,%function
w18_s4_upper_loop_v7_batch:
S 1,.L0x
CF 29,30,-80
E9
K 25,0,26,1
A 1,2
AY 2,3,29
.L0w:
Z 4,25,0
S 4,.Ld
N 3,5,25,8
N 6,7,25,24
N 8,9,25,40
N 10,11,25,56
Z 12,25,80
sub x23,x11,x10
Ax 10,4,12
neg x4,x4
F 8,0
T .L3
F 6,0
T .L3
F 7,0
x .Lk
S 8,.L3
A2 14,7,30
cmn x14,#1
T .L3
k 14,8,31
n 14,.L3
sub x13,x8,x7,lsl #1
k 14,13,31
n 14,.L3
mul x13,x13,x13
w 15,8,6
n 15,.Lk
i 16,8,6
k 15,16,61
n 15,.Lk
cmp x13,x16,lsl #3
A0 .L3
.Lk:
Am 6,5
b.pl .L0v
F 7,0
x .Ld
.L6f:
.L_w18s4_u_ff:
adds x4,x4,#1
b.eq .L_w18s4_ub_skip
subs x6,x6,x7
b.pl .L_w18s4_u_ff_enter
adds x7,x7,x8
b.mi .L_w18s4_u_ff
.L6g:
.L_w18s4_u_ff_end:
b .L_w18s4_ub_skip
.L6h:
.L_w18s4_u_ff_enter:
add x7,x7,x8
.L0v:
.L_w18s4_u_loop:
umulh x13,x6,x9
clz x14,x13
lsl x13,x13,x14
extr x13,x14,x13,#53
ldr x13,[x1,x13,lsl #3]
msub x16,x4,x12,x10
add x11,x16,x23
sub x14,x16,x13
asr x14,x14,#32
add x15,x11,x13
asr x15,x15,#32
cmp x14,x15
b.gt .L_w18s4_u_next
stp w4,w14,[x2],#24
str w15,[x2,#-16]
str x6,[x2,#-8]
.L6i:
.L_w18s4_u_next:
adds x4,x4,#1
b.eq .L_w18s4_ub_skip
subs x6,x6,x7
add x7,x7,x8
b.pl .L_w18s4_u_loop
.L6j:
.L_w18s4_u_step_end:
b .Ld
.L3:
Am 6,5
b .L0y
.Ll:
adds x4,x4,#1
Q .Ld
AF 6,7
V 7,8
.L0y:
b.mi .L0z
I 6,5
csel x30,x5,x6,gt
w 13,30,9
clz x14,x13
CZ 13,14
C7 13,14,53
ldr x13,[x1,x13,lsl #3]
msub x16,x4,x12,x10
j 11,16,23
sub x14,x16,x13
asr x14,x14,#32
j 15,11,13
asr x15,x15,#32
I 14,15
p .Ll
stp w4,w14,[x2],#24
Ar 15,2,-16
v 30,2,-8
b .Ll
.L0z:
F 7,0
T .Ll
.L_w18s4_ub_skip:
.Ld:
D 25,120
y 26,1
M .L0w
sub x0,x2,x29
R 4,24
udiv x0,x0,x4
E6
ldp x29,x30,[sp],#80
W
.L0x:
R 0,0
W
.size w18_s4_upper_loop_v7_batch,.-w18_s4_upper_loop_v7_batch
.align 4
.globl w18_s4_b1_apply_ls64
.type w18_s4_b1_apply_ls64,%function
w18_s4_b1_apply_ls64:
S 0,.L6
S 1,.L6
AF 1,0
AA .L6
A3 1,3
b .LH
.size w18_s4_b1_apply_ls64,.-w18_s4_b1_apply_ls64
.align 4
.globl w18_s4_owner_drain
.type w18_s4_owner_drain,%function
w18_s4_owner_drain:
S 0,.L6
.LH:
S 1,.L6
A 9,0
E 10,2
A 12,1
k 11,12,9
S 11,.L0r
.L0p:
.rept 64
W7_D8
.endr
y 11,1
M .L0p
.L0r:
ubfx x11,x12,#3,#6
S 11,.L0s
.L0q:
ld64b x0,[x9]
D 9,64
C6 10,0
C6 10,1
C6 10,2
C6 10,3
C6 10,4
C6 10,5
C6 10,6
C6 10,7
y 11,1
M .L0q
.L0s:
and x11,x12,#7
S 11,.L6
.L0t:
ldr x0,[x9],#8
C6 10,0
y 11,1
M .L0t
.L6:
W
.size w18_s4_owner_drain,.-w18_s4_owner_drain
.align 4
.globl w18_s4_b1_apply_mb8_ls64
.type w18_s4_b1_apply_mb8_ls64,%function
w18_s4_b1_apply_mb8_ls64:
S 0,.Lj
S 1,.Lj
O 2,7
A0 .Lj
CF 29,30,-48
J 19,20,16
J 21,22,32
K 19,0,20,1
E 21,2
E 22,3
R 13,0
.L0u:
tst w21,w13
M .Lc
l 0,19,13,3
l 1,20,13,3
S 0,.Lc
S 1,.Lc
AF 1,0
AA .Lc
A3 1,3
E 2,22
bl .LH
.Lc:
D 13,1
F 13,8
A6 .L0u
G 21,22,32
G 19,20,16
ldp x29,x30,[sp],#48
.Lj:
W
.size w18_s4_b1_apply_mb8_ls64,.-w18_s4_b1_apply_mb8_ls64
.align 4
.globl w18_s4_b1_build_mb8_row_ls64
.type w18_s4_b1_build_mb8_row_ls64,%function
w18_s4_b1_build_mb8_row_ls64:
S 0,.Lb
S 2,.Lb
S 4,.Lb
I 1,2
A5 .Lb
CF 19,20,-32
J 21,22,16
K 19,0,9,1
K 20,2,21,3
A 22,4
.L0m:
sub x10,x20,x9
I 22,10
csel x10,x22,x10,lo
m 22,10
U 11,19,9,3
V 9,10
I 9,20
csel x9,xzr,x9,eq
and x12,x11,#63
S 12,.L0h
R 13,64
CY 12,13
A3 12,3
I 10,12
csel x12,x10,x12,lo
m 10,12
.L0j:
EW
y 12,1
M .L0j
.L0h:
F 10,16
A6 .L0i
k 12,10,4
and x10,x10,#15
U 13,11,12,7
.L0k:
EC
EC
I 11,13
A6 .L0k
.L0i:
F 10,8
A6 .L0n
A7 10,8
EC
.L0n:
S 10,.L0l
.L0o:
EW
y 10,1
M .L0o
.L0l:
n 22,.L0m
G 21,22,16
ldp x19,x20,[sp],#32
.Lb:
W
.size w18_s4_b1_build_mb8_row_ls64,.-w18_s4_b1_build_mb8_row_ls64
.altmacro
.macro W7_L64 base_reg
ld64b x0,[\base_reg]
.endm
.macro W7_TL p_last
.if \p_last == 1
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
.set _wd,\p_pos - _wa
.if _wd == 1
add x2,x2,x26
.elseif _wd == 2
add x2,x2,x26,lsl #1
.elseif _wd == 3
add x2,x2,x26
add x2,x2,x26,lsl #1
.endif
.set _wa,\p_pos
.if (\p_pos - _wb) > 3
add x5,x5,x27,lsl #2
.set _wb,_wb + 4
.endif
ldadd x30,x0,[x2]
.if (\p_pos - _wb) == 0
ldr x4,[x5]
.elseif (\p_pos - _wb) == 1
ldr x4,[x5,x27]
.elseif (\p_pos - _wb) == 2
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
.elseif _ws == 2 && ((\p_mask & 3) == 0) && (\p_m >= 2)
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
.macro W7_DS p_m0,p_mk0
.align 2
.Lsg_\p_m0\()_\p_mk0:
W7_EC x2,x5,\p_mk0,\p_m0
br x29
.endm
.irp q_m0,1,2,3,4,5,6
.irp q_mk0,0,1,2,3,4,5,6,7
W7_DS \q_m0,\q_mk0
.endr
.endr
.macro W7_DP p_m0,p_m1,p_mk0,p_mk1
.align 2
.Lpr_\p_m0\()_\p_m1\()_\p_mk0\()_\p_mk1:
W7_EC x2,x5,\p_mk0,\p_m0
W7_EC x6,x7,\p_mk1,\p_m1
br x29
.endm
.macro W7_DPG p_m0,p_m1
.irp q_mk0,0,1,2,3,4,5,6,7
.irp q_mk1,0,1,2,3,4,5,6,7
W7_DP \p_m0,\p_m1,\q_mk0,\q_mk1
.endr
.endr
.endm
.irp q_m0,1,2,3,4,5,6
.irp q_m1,1,2,3,4,5,6
.if \q_m1 >= \q_m0
W7_DPG \q_m0,\q_m1
.endif
.endr
.endr
.macro W7_DT p_last,p_m0,p_m1,p_m2,p_mk0,p_mk1,p_mk2
.align 2
.Lt3_\p_last\()_\p_m0\()_\p_m1\()_\p_m2\()_\p_mk0\()_\p_mk1\()_\p_mk2:
W7_EC x2,x5,\p_mk0,\p_m0
W7_EC x6,x7,\p_mk1,\p_m1
W7_EC x1,x3,\p_mk2,\p_m2
W7_TL \p_last
.endm
.macro W7_DTG p_last,p_m0,p_m1,p_m2
.irp q_mk0,0,1,2,3,4,5,6,7
.irp q_mk1,0,1,2,3,4,5,6,7
.irp q_mk2,0,1,2,3,4,5,6,7
W7_DT \p_last,\p_m0,\p_m1,\p_m2,\q_mk0,\q_mk1,\q_mk2
.endr
.endr
.endr
.endm
.irp q_last,0,1
.irp q_m0,1,2,3,4,5,6
.irp q_m1,1,2,3,4,5,6
.if \q_m1 >= \q_m0
.irp q_m2,1,2,3,4,5,6
.if \q_m2 >= \q_m1
W7_DTG \q_last,\q_m0,\q_m1,\q_m2
.endif
.endr
.endif
.endr
.endr
.endr
.align 2
w17d_dn:
br x29
.align 4
.globl w18_s4_get_tri_stub_ptr
.type w18_s4_get_tri_stub_ptr,%function
w18_s4_get_tri_stub_ptr:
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
b.hi .Lwob
sub x1,x1,#1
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
ldrsw x6,[x5,x7,lsl #2]
add x0,x5,x6
ret
.Lwpr:
cbz x4,.Lwob
cmp x0,#63
b.hi .Lwob
cmp x1,x2
b.hi .Lwob
sub x1,x1,#1
sub x2,x2,#1
mov x6,#13
sub x6,x6,x1
mul x7,x1,x6
lsr x7,x7,#1
sub x6,x2,x1
add x7,x7,x6
orr x7,x0,x7,lsl #6
adr x5,.Lpr_tbl
ldrsw x6,[x5,x7,lsl #2]
add x0,x5,x6
ret
.Lwsg:
cbnz x3,.Lwob
cbz x4,.Lwob
cmp x0,#7
b.hi .Lwob
sub x1,x1,#1
orr x7,x0,x1,lsl #3
adr x5,.Lsg_tbl
ldrsw x6,[x5,x7,lsl #2]
add x0,x5,x6
ret
.Lwdn:
cbnz x0,.Lwob
adr x0,w17d_dn
ret
.Lwob:
mov x0,#0
ret
.size w18_s4_get_tri_stub_ptr,.-w18_s4_get_tri_stub_ptr
.macro W7_SE p_m0,p_mk0
.word .Lsg_\p_m0\()_\p_mk0 - .Lsg_tbl
.endm
.align 2
.Lsg_tbl:
.irp q_m0,1,2,3,4,5,6
.irp q_mk0,0,1,2,3,4,5,6,7
W7_SE \q_m0,\q_mk0
.endr
.endr
.macro W7_PE p_m0,p_m1,p_mk0,p_mk1
.word .Lpr_\p_m0\()_\p_m1\()_\p_mk0\()_\p_mk1 - .Lpr_tbl
.endm
.macro W7_PGT p_m0,p_m1
.irp q_mk0,0,1,2,3,4,5,6,7
.irp q_mk1,0,1,2,3,4,5,6,7
W7_PE \p_m0,\p_m1,\q_mk0,\q_mk1
.endr
.endr
.endm
.align 2
.Lpr_tbl:
.irp q_m0,1,2,3,4,5,6
.irp q_m1,1,2,3,4,5,6
.if \q_m1 >= \q_m0
W7_PGT \q_m0,\q_m1
.endif
.endr
.endr
.macro W7_TE p_last,p_m0,p_m1,p_m2,p_mk0,p_mk1,p_mk2
.word .Lt3_\p_last\()_\p_m0\()_\p_m1\()_\p_m2\()_\p_mk0\()_\p_mk1\()_\p_mk2 - .Lt3_tbl
.endm
.macro W7_TGT p_last,p_m0,p_m1,p_m2
.irp q_mk0,0,1,2,3,4,5,6,7
.irp q_mk1,0,1,2,3,4,5,6,7
.irp q_mk2,0,1,2,3,4,5,6,7
W7_TE \p_last,\p_m0,\p_m1,\p_m2,\q_mk0,\q_mk1,\q_mk2
.endr
.endr
.endr
.endm
.align 2
.Lt3_tbl:
.irp q_last,0,1
.irp q_m0,1,2,3,4,5,6
.irp q_m1,1,2,3,4,5,6
.if \q_m1 >= \q_m0
.irp q_m2,1,2,3,4,5,6
.if \q_m2 >= \q_m1
W7_TGT \q_last,\q_m0,\q_m1,\q_m2
.endif
.endr
.endif
.endr
.endr
.endr
.section ".note.GNU-stack","",@progbits
