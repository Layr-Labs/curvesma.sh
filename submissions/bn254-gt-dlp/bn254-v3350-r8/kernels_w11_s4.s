.macro Zy a,b,c
add x\a,x\b,x\c
.endm
.macro Qd a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro Zh a,b,c
ldadd x\a,x\b,[x\c]
.endm
.macro ZI a,b,c
str x\a,[x\b],#\c
.endm
.macro ZJ a,b,c
smulh x\a,x\b,x\c
.endm
.macro ZS a,b,c,d
smaddl x\a,w\b,w\c,x\d
.endm
.macro Zt a,b,c,d
umaddl x\a,w\b,w\c,x\d
.endm
.macro Za a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro B a,b,c
sub x\a,x\b,x\c
.endm
.macro Z4 a,b
str x\a,[x\b]
.endm
.macro ZM a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro ZQ a,b
cneg \a,\b,mi
.endm
.macro Qf a,b
sbcs xzr,x\a,x\b
.endm
.arch armv8.7-a+ls64
.text
.macro a a,b,c
Zy \a,\b,\c
.endm
.macro ZH a,b,c
subs x\a,x\b,x\c
.endm
.macro ZY a,b,c
umulh x\a,x\b,x\c
.endm
.macro Zi a,b,p,o
ldp x\a,x\b,[x\p,#\o]
.endm
.macro Qn a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro Z5 a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro ZR a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro Zw a,b,c,s
extr x\a,x\b,x\c,#\s
.endm
.macro Qc a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro Zx a,b,c
udiv x\a,x\b,x\c
.endm
.macro G a,b,c
Qd \a,\b,\c
.endm
.macro A a,b
mov x\a,x\b
.endm
.macro D a,b
add x\a,x\a,#\b
.endm
.macro J a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro H a,b
ldr x\a,[sp,#\b]
.endm
.macro C a,b
mov w\a,#\b
.endm
.macro L a,b
add x\a,sp,#\b
.endm
.macro E a,b
mov w\a,w\b
.endm
.macro P a,b
str x\a,[sp,#\b]
.endm
.macro F a,b
cmp x\a,#\b
.endm
.macro N a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro U a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro I a,b
cmp x\a,x\b
.endm
.macro Qu
G 20,19,80
G 22,21,64
G 24,23,48
G 26,25,32
G 28,27,16
ldp x29,x30,[sp],#96
.endm
.macro V a,b
Zy \a,\a,\b
.endm
.macro X a,b,c
madd x\a,x\b,x\c,x\a
.endm
.macro g a,b,c
add x\a,sp,#\b,lsl #\c
.endm
.macro f a,b,c
ZS \a,\b,\c,\a
.endm
.macro l a,b,c,d
ldr x\a,[x\b,x\c,lsl #\d]
.endm
.macro d a,b,c,d
ldpsw x\a,x\b,[x\c,#\d]
.endm
.macro Zj a,b
ZS \a,\b,\b,\a
.endm
.macro Qq a,b
D \a,3
ZI \a,\b,8
.endm
.macro O a,b
cmp w\a,#\b
.endm
.macro m a,b
sub x\a,x\a,x\b
.endm
.macro c a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro Z a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro R a,b
mov x\a,#\b
.endm
.macro y a,b
subs x\a,x\a,#\b
.endm
.macro M a
b.ne \a
.endm
.macro h a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro t a,b
str w\a,[sp,#\b]
.endm
.macro Qg
subs x17,x11,x13
ccmp x10,x8,#6,le
.endm
.macro z a,b
ldr w\a,[sp,#\b]
.endm
.macro Zk a,b,c,d
str x\a,[x\b,x\c,lsl #\d]
.endm
.macro ZZ a,b,c,d
asr x\a,x\b,#\c
eor x\d,x\b,x\b,asr #\c
.endm
.macro Zd a,b
sub x\a,x\a,#\b
.endm
.macro Q a
b.eq \a
.endm
.macro Y a,b,c
sub x\a,x\b,#\c
.endm
.macro K a,b,c,d
A \a,\b
A \c,\d
.endm
.macro q a,b,c
ldp x\a,x\b,[x\c]
.endm
.macro S a,b
cbz x\a,\b
.endm
.macro ZT a,b,c
add x\a,x\b,x\a,lsl #\c
.endm
.macro T a
b.lt \a
.endm
.macro Zb a,b
add w\a,w\a,#\b
.endm
.macro u a,b,c
stp x\a,x\b,[x\c]
.endm
.macro i a,b,c
mul x\a,x\b,x\c
.endm
.macro Zc a,b
lsr x\a,x\a,#\b
.endm
.macro QZ
G 25,26,64
G 23,24,48
G 21,22,32
G 19,20,16
.endm
.macro v a,b,c
str x\a,[x\b,#\c]
.endm
.macro w a,b,c
umulh x\a,x\b,x\c
.endm
.macro Zm a,b
subs x\a,x\a,x\b
.endm
.macro Zf a,b
Zy \a,\b,\a
.endm
.macro e a,b,c
add x\a,x\b,#\c
.endm
.macro Zr a,b
adds x\a,x\a,x\b
.endm
.macro QP
stp w10,w14,[x23],#8
B 17,14,10
V 24,17
y 22,1
.endm
.macro QC
adds x17,x15,x16
ccmp x14,x9,#0,le
.endm
.macro j a,b,c
Zy \a,\b,\c
.endm
.macro Qz a,b
ldrb w\a,[x\b,x\a]
.endm
.macro Z_ a,b,c
add x\a,x\a,x\b,lsl #\c
.endm
.macro Z7 a,b,c
ldr x\a,[x\b,x\c]
.endm
.macro k a,b,c
lsr x\a,x\b,#\c
.endm
.macro Qs a,b,c
ldrb w\a,[x\b,x\c]
.endm
.macro ZC a
add sp,sp,#\a
.endm
.macro QD
L 0,1432
L 1,136
L 2,40
L 4,32
.endm
.macro QQ
C 0,1
C 1,0
stp w0,w1,[x23],#8
Zd 24,1
y 22,1
.endm
.macro Q_
J 19,20,16
J 21,22,32
J 23,24,48
J 25,26,64
.endm
.macro ZK a
sub sp,sp,#\a
.endm
.macro o a,b,c
orr x\a,x\b,x\c
.endm
.macro V0
m 6,22
D 6,1
Z 2,30,8
Z 3,30,24
N 4,5,30,32
h 25,20,6,2
h 17,5,6,4
h 26,17,6,3
.endm
.macro Zn a,b,c
ldr w\a,[x\b,#\c]
.endm
.macro V1
ldr w9,[x8,w10,sxtw #2]
ldr w11,[x8,w6,sxtw #2]
cmp w9,w11
csel w9,w9,w11,gt
.endm
.macro ZD a,b
sbcs xzr,x\a,x\b
.endm
.macro ZE a,b,c
msub x\a,x\a,x\b,x\c
.endm
.macro V2
V 10,17
Zc 10,1
msub x17,x10,x10,x11
cmp x17,x10,lsl #1
ccmp x10,x27,#2,ls
.endm
.macro Zu a,b
sub w\a,w\b,w\a
.endm
.macro ZU a,b
subs x\a,x\b,x\a
.endm
.macro Q0 a,b,c,d
ldr x\a,[x\b,w\c,sxtw #\d]
.endm
.macro Q5 a,b,c,d
str x\a,[x\b,w\c,sxtw #\d]
.endm
.macro V3
ldr w12,[x0,x11]
D 11,4
O 12,0
cneg w12,w12,mi
F 11,48
orr w9,w12,w9
.endm
.macro V4
G 20,19,112
G 22,21,96
G 24,23,80
G 26,25,64
G 28,27,48
G 29,30,32
.endm
.macro n a,b
cbnz x\a,\b
.endm
.macro Q6
bl u128_shr
.endm
.macro Qo a,b,c
msub x\a,x\b,x\c,x\a
.endm
.macro QE
A 11,17
m 13,29
Zd 10,1
.endm
.macro Qr
bl u128_mul256
.endm
.macro V5
G 20,19,64
H 25,16
G 22,21,48
G 24,23,32
ldp x29,x30,[sp],#80
.endm
.macro QM a,b,c
asr x\a,x\b,#\c
.endm
.macro Vm a,b,c
H \a,\b
mul x\c,x\c,x\c
umulh x\c,x\c,x\a
.endm
.macro QR
msub x10,x9,x0,x8
mul x9,x10,x9
.endm
.macro QS
ld64b x0,[x11]
ZI 21,0,8
D 21,3
ZI 21,1,8
Qq 21,2
Qq 21,3
Qq 21,4
Qq 21,5
Qq 21,6
Qq 21,7
D 21,3
st64b x0,[x11]
D 11,64
.endm
.macro r a,b
cmp w\a,w\b
.endm
.macro Q7 a,b,c
add x\a,x\b,x\b,lsl #\c
.endm
.macro Qv a
str x9,[x\a,x8]
D 8,8
.endm
.macro ZV a,b,c
ldrb w\a,[x\b,#\c]
.endm
.macro Zz a,b
ldr x\a,[x\b]
.endm
.macro QT
C 17,48
C 1,64
C 2,56
C 4,72
.endm
.macro Q1 a,b,c,d
add x\a,x\b,w\c,sxtw #\d
.endm
.macro Qp a,b,c
csel w\a,w\b,w\c,eq
.endm
.macro ZF a
clz x\a,x\a
.endm
.macro Q2 a,b
staddb w\a,[x\b]
.endm
.macro Qe a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro QF a
ldr x8,[x\a,w8,uxtw #3]
.endm
.macro Q3 a,b,c
extr x\a,x\b,x\a,#\c
.endm
.macro Qh a,b
madd x\a,x\b,x\b,x\a
.endm
.macro V6
Zz 14,11
ZI 21,14,8
ZI 14,11,8
D 21,3
.endm
.macro V7
R 3,4611686018427387903
R 4,9223372036854775806
.endm
.macro ZG a,b,c
str w\a,[x\b,#\c]
.endm
.macro QG
bl subq_row12_i64
.endm
.macro QU a
bl bareiss_mul2_slow
cbnz w0,\a
.endm
.macro QV
C 21,108
C 22,112
C 24,6
.endm
.macro ZW a,b
lsl x\a,x\a,#\b
.endm
.macro Qw a,b,c
i \a,\b,\c
ZJ \c,\b,\c
.endm
.macro V8
ldrsw x12,[x10,x11,lsl #2]
Zk 12,9,11,3
D 11,1
.endm
.macro V9
Qz 11,2
Qz 12,3
ZT 10,6,11
Z_ 10,11,14
Z_ 10,12,17
.endm
.macro Va
O 9,20
Zf 11,7
Q5 11,3,6,3
T .LY
A 11,zr
E 9,zr
.endm
.macro p a
b.gt \a
.endm
.macro QB
stp x29,x30,[sp,#-96]!
J 28,27,16
mov x29,sp
J 26,25,32
J 24,23,48
J 22,21,64
J 20,19,80
.endm
.macro W
ret
.endm
.macro QO a,b,c
strb w\a,[x\b,w\c,uxtw]
.endm
.macro Zo a,b,c
sbc x\a,x\b,x\c
.endm
.macro Vn a
movk x\a,#64,lsl #32
.endm
.macro Z6 a
b.hi \a
.endm
.macro x a
b.ge \a
.endm
.macro Q4 a,b
mul x\a,x\b,x\a
.endm
.macro QH
bl gso_row_i32
.endm
.macro Zs a,b,c
sub w\a,w\b,#\c
.endm
.macro s a,b
cbz w\a,\b
.endm
.macro Vb
z 8,360
Zb 8,1
O 8,256
t 8,360
Z6 .L0
.endm
.macro Vc
h 11,19,13,25
h 14,11,13,26
F 14,0
.endm
.macro Q8 a,b
mul x\a,x\b,x\b
.endm
.macro Vd
G 27,28,80
QZ
ldp x29,x30,[sp],#96
.endm
.macro Z8 a
b.hs \a
.endm
.macro Zq a,b
cbnz w\a,\b
.endm
.macro Z9 a
b.lo \a
.endm
.macro Qx a
cinc x\a,x\a,hs
.endm
.macro QI
D 8,1
D 9,96
.endm
.macro Q9 a,b
sbc x\a,x\b,x\a
.endm
.macro Qa a,b
mul x\a,x\a,x\b
.endm
.macro Ve
ldr w11,[x1,x9]
ldr w12,[x0,x9]
.endm
.macro Ze a
b.le \a
.endm
.macro QJ a
stp xzr,xzr,[x\a]
.endm
.macro Zv a,b,c
A \a,\b
A \c,\b
.endm
.macro Vf
K 14,10,15,11
j 16,13,29
b .LE
.endm
.macro Vg
K 3,28,4,21
K 5,23,6,22
A 7,19
.endm
.macro QA a,b
orr x\a,x\a,x\b
.endm
.macro Qt a,b
orr x\a,x\b,x\a
.endm
.macro Qb a
mov x\a,sp
.endm
.macro Vh
K 14,10,15,11
A 16,13
m 13,29
.endm
.macro Vi
ldr x12,[x4],#8
Zz 13,11
y 9,1
.endm
.macro Zg a
b.ls \a
.endm
.macro ZA a,b,c
add w\a,w\b,w\c
.endm
.macro Qi a,b,c
madd x\a,x\b,x\a,x\c
.endm
.macro QW
Zj 12,14
Zj 12,13
.endm
.macro Vj
str w11,[x0,x9]
D 9,4
F 9,48
.endm
.macro Qj a,b
sub x\a,x\b,x\a
.endm
.macro QK a
sbcs xzr,x\a,xzr
.endm
.macro ZX a,b,c
adds x\a,x\b,x\c
.endm
.macro Qk a,b
lsl x\a,x\a,x\b
.endm
.macro Qy a,b
csel w\a,w\b,w\a,eq
.endm
.macro Ql a,b
sub w\a,w\a,w\b
.endm
.macro Vk
Zr 13,29
ccmp x10,x9,#0,lt
.endm
.macro Vl
C 20,48
L 21,1532
C 22,32
.endm
.macro ZL a,b,c
lsl x\a,x\b,#\c
.endm
.macro Z0 a
A \a,zr
.endm
.macro Z1 a
E \a,zr
.endm
.macro ZN a
J 24,23,\a
.endm
.macro ZO a
J 22,21,\a
.endm
.macro ZP a
J 20,19,\a
.endm
.macro Z3 a
I 10,\a
.endm
.macro Zl a,b
K 0,\a,1,\b
.endm
.macro Z2 a
D \a,1
.endm
.macro Zp a,b
QM \a,\b,63
.endm
.macro ZB
C 0,-1
.endm
.macro QL a,b,c,d
Vm \a,\b,\c
R \a,\d
Vn \a
I \c,\a
.endm
.macro Qm
V 27,28
.endm
.p2align 4
.globl w15_s4_q2_ellipse_scan
w15_s4_q2_ellipse_scan:
S 0,.L08
S 1,.L08
Qe 29,30,-96
Q_
J 27,28,80
A 30,0
N 19,2,0,0
N 20,3,0,16
N 4,5,0,32
N 6,7,0,48
Z 21,0,64
F 19,0
Ze .Li
F 5,0
T .Li
I 6,7
p .Li
S 21,.Li
B 22,7,6
Z2 22
K 23,1,24,22
ZL 29,19,1
o 8,19,5
Zc 8,20
n 8,.L9
Zp 8,20
eor x9,x20,x8
m 9,8
Zc 9,21
n 9,.L9
Zp 8,2
eor x9,x2,x8
m 9,8
Zp 8,4
eor x10,x4,x8
m 10,8
QA 9,10
Zc 9,28
n 9,.L9
Zp 8,3
eor x9,x3,x8
m 9,8
Zc 9,35
n 9,.L9
e 8,6,512
e 9,7,512
QA 8,9
F 8,1024
Z6 .L9
ZL 25,19,2
Q8 8,20
Qo 8,25,5
i 9,2,20
ZW 9,1
Qo 9,25,4
Q8 10,2
Qo 10,25,3
Zd 6,1
h 11,8,6,9
Z5 11,11,6,10
ZL 13,8,1
h 12,13,6,9
V 12,8
ZL 14,29,32
h 17,20,6,2
m 14,17
Y 26,29,1
R 27,0x7fffffff
R 15,0
R 25,0
.p2align 4
.L0c:
ldp w8,w9,[x21],#8
Zr 11,12
V 12,13
m 14,20
T .L0b
ZX 17,15,25
Za 17,17,15,gt
Zx 10,11,17
V2
Z6 .L5O
.LD:
B 25,10,15
A 15,10
j 16,14,15
B 10,14,15
V 10,26
Zx 16,16,29
Zx 10,10,29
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
QQ
M .L0c
b .L5
.L5O:
S 11,.L5R
S 10,.L5N
Z3 27
Zg .L5P
.L5N:
clz x17,x11
R 10,64
Qj 17,10
Zc 17,1
R 10,1
Qk 10,17
.L5P:
Zx 17,11,10
V2
Zg .LD
.L5Q:
Zx 17,11,10
Zf 17,10
Zc 17,1
I 17,10
Z8 .LD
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
ZL 28,5,1
.LC:
ldpsw x8,x9,[x21],#8
I 8,9
p .LB
neg x10,x25
sdiv x10,x10,x29
Z3 8
Za 10,8,10,lt
Z3 9
Za 10,9,10,gt
h 11,19,10,25
h 12,11,10,26
F 12,0
Ze .L0a
Z3 8
Ze .L09
Y 13,10,1
Vc
p .L09
K 10,13,12,14
b .L0a
.L09:
Z3 9
x .LB
e 13,10,1
Vc
p .LB
K 10,13,12,14
.L0a:
K 11,12,14,10
A 15,12
h 13,29,10,25
j 16,13,19
m 13,19
Qg
Ze .L5L
.L5K:
QE
Qg
p .L5K
.L5L:
QC
x .L5J
.L5M:
A 15,17
V 16,29
Z2 14
QC
T .L5M
.L5J:
QP
Q .L5
.p2align 4
.L0g:
ldpsw x8,x9,[x21],#8
Z3 8
ccmp x9,x14,#8,ge
T .L60
X 11,20,10
Zr 11,27
V 13,20
p .L5Z
Qg
Ze .L0d
.L5S:
QE
Qg
p .L5S
.L0d:
X 15,20,14
Zr 15,27
V 16,20
Qm
p .LF
.LE:
QC
x .L0e
.L5T:
A 15,17
V 16,29
Z2 14
QC
T .L5T
.L0e:
QP
M .L0g
b .L5
.LF:
m 16,29
Zm 15,16
Zd 14,1
p .LF
QP
M .L0g
b .L5
.L5Z:
Zr 13,29
x .L5U
Z3 9
x .L7
.L5Y:
Zr 11,13
Z2 10
Ze .L5V
Vk
T .L5Y
b .L7
.L5V:
I 14,10
x .L0d
Qm
Vf
.L5U:
Zm 13,29
Ze .L7
.L5X:
Z3 8
Ze .L7
Zm 11,13
Zd 10,1
Ze .L5W
Zm 13,29
p .L5X
b .L7
.L5W:
Qm
Vh
.L0f:
Qg
Ze .L0e
QE
b .L0f
.L60:
I 8,9
p .L7
Z 6,30,56
V0
X 11,20,10
V 11,27
V 13,20
X 15,20,14
V 15,27
V 16,20
Qm
Z3 8
T .L63
Z3 9
p .L66
.L61:
F 11,0
p .L6b
Qg
Ze .LG
.L65:
QE
Qg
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
Zd 21,8
b .LC
.L6b:
Zr 13,29
x .L67
Z3 9
x .La
.L6a:
Zr 11,13
Z2 10
Ze .LG
Vk
T .L6a
b .La
.L67:
Zm 13,29
Ze .La
.L69:
Z3 8
Ze .La
Zm 11,13
Zd 10,1
Ze .L68
Zm 13,29
p .L69
b .La
.L68:
Vh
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
Vf
.L64:
A 14,9
h 17,19,14,25
h 15,17,14,26
h 16,29,14,25
V 16,19
b .L62
.L7:
Qm
.La:
Qm
QQ
Q .L5
Z 6,30,56
V0
b .LC
.LB:
QQ
Q .L5
V 25,20
V 26,27
Qm
b .LC
.L5:
A 0,24
Vd
W
.Li:
Vd
.L08:
R 0,-1
W
.p2align 4
w18_wheel_pm_row_asm:
R 9,9
.L6e:
ZV 10,1,0
ZV 11,4,0
ZV 12,5,0
V9
ZV 13,1,1
ZV 14,4,1
ZV 15,5,1
Qz 14,2
Qz 15,3
ZT 13,6,11
Z_ 13,14,14
Z_ 13,15,17
c 10,13,0,0
ZV 10,1,2
ZV 11,4,2
ZV 12,5,2
V9
v 10,0,16
D 0,24
D 1,3
D 4,3
D 5,3
y 9,1
M .L6e
W
.p2align 4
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
Zf 11,5
Zf 12,6
Zf 13,7
Zf 14,8
l 15,2,11,3
ZT 11,3,6
c 11,15,0,0
l 16,2,12,3
ZT 12,3,6
c 12,16,0,16
l 15,2,13,3
ZT 13,3,6
c 13,15,0,32
l 16,2,14,3
ZT 14,3,6
c 14,16,0,48
D 0,64
y 9,1
M .L6d
W
build_f3_3_add18:
C 10,3641
Z1 8
Z1 9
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
ZA 15,8,10
E 17,11
Zs 16,15,3
O 15,2
csel w15,w16,w15,hi
C 16,3
add w15,w15,w15,lsl #3
s 16,.L4L
.L4K:
Zs 0,17,3
O 17,2
add w2,w9,#1
csel w0,w0,w17,hi
sub w16,w16,#1
Zb 17,1
add w0,w0,w0,lsl #1
add w0,w0,w15
ZA 3,0,13
QO 3,1,2
add w2,w9,#2
ZA 3,0,12
QO 3,1,9
add w0,w0,w14
QO 0,1,2
Zb 9,3
Zq 16,.L4K
.L4L:
Zb 8,1
b .L4J
.L4M:
W
.L5G:
.globl w18_s4_pt_build_2z16
w18_s4_pt_build_2z16:
QB
sub sp,sp,#28672
ZK 2368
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
Z0 15
Z 4,0,32
Zv 14,zr,16
P 10,120
Z 10,0,96
Z0 17
P 11,144
Z 11,0,72
Z1 1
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
QL 21,120,19,1
x .L56
.L4Z:
Z2 14
Zs 19,1,3
O 1,0
c 3,7,0,-24
V 2,6
V 3,8
c 16,17,0,-8
m 16,9
m 17,10
ZG 1,0,16
Qp 1,4,19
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
ZB
Zv 16,zr,15
Qj 17,0
m 13,8
C 0,3
R 1,4294967296
D 2,2872
R 3,4294967296
.L5d:
F 14,1
T .L5o
k 4,14,13
QL 5,120,4,1
x .L5w
.L5o:
j 4,2,16
Z2 15
O 0,6
ZG 0,4,40
Zb 0,3
D 16,48
c 11,12,4,16
V 11,9
V 12,10
v 3,4,32
Qy 0,zr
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
Z0 14
ZM 8,8,8,1
ZM 9,9,9,1
C 0,1
P 20,192
ZW 8,1
P 8,40
ZL 8,9,1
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
Z0 25
D 9,56
ZW 8,30
.L4O:
Z 11,10,8
H 12,80
ZU 11,8
csel x11,x11,xzr,gt
m 11,12
F 11,1
T .L4P
Zc 11,13
QL 12,120,11,1
x .L03
b .L4Q
.L4P:
Z0 11
.L4Q:
N 12,13,10,-24
Z2 25
ZG zr,9,116
u 11,12,9
N 11,12,10,-8
c 13,11,9,16
Zn 11,10,16
D 10,48
v 12,9,32
ZG 11,9,96
H 11,88
D 9,120
I 11,25
M .L4O
H 8,88
E 25,8
b .L03
.L4R:
Z1 25
.L03:
H 8,176
t 25,188
Z2 8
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
Zt 9,25,9,8
ZA 8,12,25
Qj 10,0
.L4S:
Z 13,11,8
Zf 13,10
F 13,1
T .L4T
Zc 13,13
QL 14,120,13,1
x .L4V
b .L4U
.L4T:
Z0 13
.L4U:
N 14,15,11,-24
y 12,1
ZG zr,9,116
u 13,14,9
N 13,14,11,-8
c 15,13,9,16
Zn 13,11,16
D 11,48
v 14,9,32
z 14,188
ZG 13,9,96
D 9,120
Zb 14,1
t 14,188
M .L4S
t 8,188
.L4V:
A 14,16
.L4W:
Z0 9
P 25,168
.L4X:
F 9,7
P 14,240
Z6 .L4Y
R 8,8589934591
orr x28,x8,x9,lsl #33
b .Ly
.L4Y:
F 9,11
Z6 .L50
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
Qy 8,zr
Z1 1
L 26,304
L 27,308
D 0,56
E 2,25
Vg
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
Vg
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
QT
O 13,15
QV
M .L54
Zs 8,12,16
U 9,20,12,3
QF 20
Z4 8,9
Zs 8,12,12
QF 20
v 8,9,32
Zs 8,12,8
QF 20
v 8,9,64
Zs 8,12,4
QF 20
b .L53
.L52:
U 8,20,12,3
H 9,128
H 14,240
Z4 9,8
v 9,8,32
v 9,8,64
A 8,9
.L53:
H 9,96
C 0,1
Zk 8,9,12,3
b .L5u
.L54:
C 8,24
H 9,128
Z0 10
Zt 11,0,8,19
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
Zs 8,16,16
ldr x9,[x20,w8,uxtw #3]
.L57:
Zk 9,20,16,3
b .L5t
.L58:
z 15,228
tst w15,w8
Q .L57
Z0 7
Z1 6
Z1 28
Z1 20
Z1 9
Z1 30
Z1 23
Zv 27,zr,26
Zv 0,zr,25
L 5,312
J 16,14,232
.L59:
ldp w8,w13,[x5,#8]
ldp w12,w15,[x5]
Z3 8
cinc w12,w12,hs
Z3 13
cinc w13,w15,hs
subs w12,w13,w12
x .L5b
.L5a:
D 5,24
I 5,11
Z9 .L59
b .L5j
.L5b:
Z 13,5,16
Z3 8
add w19,w12,#1
Za 8,1,17,hs
Za 15,4,2,hs
Za 16,22,21,hs
ldr x8,[x13,x8]
ldr x15,[x13,x15]
ldr w13,[x13,x16]
.L5c:
O 19,6
csel w3,w19,w24,lt
O 6,1
Q .L5e
Zq 6,.L5f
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
Zg .L5g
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
Zg .L5h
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
Za 21,4,22,ls
Za 4,22,4,ls
Za 22,15,2,ls
Za 15,2,15,ls
I 16,1
Z8 .Lz
Zs 1,24,1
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
Zu 13,7
R 7,5376
Zu 24,25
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
ZA 28,13,1
E 20,6
lsl w13,w28,#9
c 21,12,7,16
H 12,248
c 4,15,7,48
Z1 6
e 14,16,1
add w8,w8,w17
add x12,x12,w13,uxtw #3
z 13,284
c 8,22,7,32
H 8,272
QT
u 12,8,7
G 15,8,288
QV
.L04:
Ql 19,3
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
Zq 6,.L5l
S 7,.L5q
lsl w8,w28,#9
G 12,9,240
add w8,w8,#7,lsl #12
add x8,x9,w8,uxtw #3
H 9,264
Z_ 9,12,6
Z4 8,7
b .L5r
.L5k:
H 8,256
I 14,8
Z8 .Lz
lsl w9,w20,#3
H 13,264
H 15,104
add w12,w30,#810
sub w9,w9,#8
U 8,13,14,6
Z2 14
add x9,x15,w9,uxtw #3
c 27,zr,8,16
u 9,zr,8
H 9,240
c 12,0,8,32
stp xzr,xzr,[x8,#48]
ZT 9,13,6
b .L5p
.L5l:
r 20,9
Zg .L5m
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
Z8 .Lz
C 17,14
Zs 13,9,1
Ql 8,9
Ql 17,9
H 0,264
add w9,w23,w23,lsl #3
mul w13,w13,w17
U 17,0,14,6
add w9,w16,w9
Z2 14
Zb 9,729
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
QT
QV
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
Zk 9,20,8,3
.L5t:
Z2 10
F 10,4
M .L55
.L5u:
H 9,216
H 25,168
Z2 9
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
add sp,sp,#28672
ZC 2368
Qu
W
.L5H:
add_rad_half18:
str x30,[sp,#-96]!
G 10,9,112
r 1,2
z 8,104
J 28,27,16
J 26,25,32
ldr w11,[x10]
ldr w12,[x9]
ZN 48
ZO 64
ZP 80
P 9,8
Z8 .L07
C 15,120
E 14,2
H 13,96
Zt 15,1,15,0
sub x14,x14,w1,uxtw
C 16,1073741823
C 17,4
C 0,1
C 21,-1
.L5C:
Zz 20,15
ZU 20,3
b.mi .L07
ZY 20,20,4
Z2 20
clz x22,x20
Qk 20,22
Q3 20,22,53
N 23,22,15,8
Qc 20,5,20
V 22,16
j 28,20,22
B 27,23,20
lsr w24,w28,#30
k 22,28,32
k 23,27,32
O 24,0
cinc w20,w22,ne
r 20,23
T .L5D
sub w24,w17,w27,lsr #30
sub w25,w17,w28,lsr #30
Zn 26,15,116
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
Zn 20,15,80
Zn 30,15,88
r 20,23
M .L5y
r 24,30
M .L05
Zn 1,15,84
E 30,24
r 1,22
M .L05
Zn 1,15,92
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
Qp 30,1,zr
.L5z:
Zn 1,15,92
Zn 20,15,84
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
QM 30,27,32
stp w23,w22,[x15,#80]
O 9,0
lsl w9,w0,w25
stp w24,w25,[x15,#88]
Qp 28,zr,1
O 2,0
orr w1,w26,#0x2
csel w27,w9,wzr,ne
ZG 1,15,116
tbnz w26,#0,.L5B
.L5A:
C 9,37856
C 1,43691
movk w9,#4,lsl #16
movk w1,#43690,lsl #16
Zf 9,30
N 2,19,15,24
Q4 1,9
X 2,30,6
X 19,30,7
Zc 1,33
sub w1,w1,w1,lsl #2
c 30,2,15,40
V 2,6
add w9,w1,w9
Zn 1,15,96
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
ZG 9,15,116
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
B 2,1,7
c 9,1,15,64
m 9,6
Zs 1,19,1
O 19,0
v 2,15,56
Zn 2,15,108
Qy 1,26
c 30,9,15,40
stp w1,w19,[x15,#100]
add w1,w20,w1
stp w1,w2,[x15,#108]
.L06:
C 9,24
orr w1,w28,w27
Zt 9,8,9,13
Zb 8,1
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
.globl s4_prered_lll_w18
s4_prered_lll_w18:
R 8,-1152921504606846976
R 9,-1152921504606846973
Zf 8,0
I 8,9
Z9 .L1f
k 8,0,1
neg x9,x0,lsr #1
K 15,2,10,zr
.L15:
F 10,88
Q .L1m
Z7 11,1,10
D 10,8
I 11,8
ccmp x11,x9,#8,le
x .L15
.L1f:
ZB
W
.L1m:
QB
ZK 2128
K 8,zr,9,15
.L1r:
F 8,12
Q .L0S
Z0 10
.L1B:
F 10,96
Q .L0M
str xzr,[x9,x10]
D 10,8
b .L1B
.L0M:
QI
b .L1r
.L0S:
C 8,96
C 9,104
C 10,1
Z4 0,15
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
Z1 16
C 17,96
R 24,-1152921504606846976
R 25,-1
R 26,-2305843009213693951
str x0,[sp]
P 15,16
.L12:
O 16,40
Q .Lf
Zv 10,zr,9
C 8,-1
R 27,-1
A 11,15
.L13:
F 10,12
Q .L14
ldr x12,[x11],#96
F 12,0
ZQ x12,x12
cset w13,ne
I 12,9
Za 9,12,9,hi
I 12,27
cset w14,lo
tst w13,w14
Za 27,12,27,ne
csel w8,w10,w8,ne
Z2 10
b .L13
.L14:
tbnz w8,#31,.Lf
cmp x9,#8,lsl #12
Zg .Lf
Zt 10,8,17,15
Z0 9
E 28,8
C 8,8
.L16:
F 8,96
Q .L17
Z7 11,10,8
D 8,8
F 11,0
ZQ x11,x11
Qt 9,11
b .L16
.L17:
I 27,9
Zg .Lf
Zt 21,28,17,15
ZF 9
k 22,27,1
Z0 20
Z1 8
Zs 23,9,75
A 19,15
t 16,12
Zz 10,21
P 10,24
.L18:
F 20,12
Q .L1c
I 20,28
Q .Lo
h 0,20,17,15
Zz 9,0
F 9,0
ZQ x10,x9
Z3 22
V 10,22
ccmp x27,x10,#2,hi
Z6 .Lo
Zx 10,10,27
H 11,24
eor x9,x9,x11
F 9,0
clz x11,x10
cneg x2,x10,lt
ZA 9,23,11
O 9,54
Z8 .L1a
.L19:
A 1,21
QG
H 15,16
C 17,96
C 8,1
b .Lo
.L1a:
Z0 9
.L1b:
F 9,96
Q .L19
Z7 10,21,9
Z7 12,19,9
D 9,8
i 11,2,10
Zp 13,12
ZJ 10,2,10
ZU 11,12
Q9 10,13
Zr 11,24
adc x10,x10,x25
I 11,26
ZD 10,25
Z8 .L1b
.Lo:
Z2 20
D 19,96
b .L18
.L1c:
z 16,12
Zb 16,1
Zq 8,.L12
.Lf:
Z0 9
Z1 8
C 10,64
A 11,15
.L1d:
F 9,12
Q .L1g
Zv 13,zr,12
.L1e:
Z7 14,11,13
D 13,8
F 14,0
ZQ x14,x14
F 13,96
Qt 12,14
M .L1e
ZF 12
Z2 9
D 11,96
Zu 12,10
r 12,8
csel w8,w12,w8,hi
b .L1d
.L1g:
O 8,30
Zg .L1j
.L1h:
A 0,15
bl p0a_lagrange_i128
H 15,16
s 0,.Lq
.Lp:
ZB
.L1i:
ZC 2128
Qu
W
.L1j:
M .Lq
K 8,zr,9,15
.L1k:
F 8,12
Q .Lq
Zv 11,zr,10
.L1l:
F 11,96
Q .L1n
Z7 12,9,11
D 11,8
Qh 10,12
b .L1l
.L1n:
Zc 10,61
QI
S 10,.L1k
b .L1h
.Lq:
Z1 23
Y 24,29,20
L 25,1432
L 26,136
L 19,1384
C 28,96
Vl
.L1o:
Y 1,29,20
A 0,15
bl p0b_gram_lagrange_w18
Zq 0,.Lp
H 15,16
Z0 8
L 9,1532
.L1p:
F 8,12
Q .L1t
Qs 11,24,8
Z0 10
Z1 12
Zt 11,11,28,15
.L1q:
F 10,12
Q .L1s
l 13,11,10,3
F 13,0
ZQ x14,x13
Zc 14,21
n 14,.Lp
O 13,0
str w13,[x9,x10,lsl #2]
Z2 10
ZQ w14,w13
orr w12,w14,w12
b .L1q
.L1s:
h 10,8,20,21
clz w11,w12
D 9,48
Zu 11,22
str w11,[x19,x8,lsl #2]
Zk 10,25,8,3
Z2 8
b .L1p
.L1t:
Z0 8
L 9,232
.L1u:
F 8,96
Q .L1v
Qv 26
D 9,96
b .L1u
.L1v:
QD
Z1 3
P zr,32
QH
Zq 0,.L1
QD
C 3,1
QH
s 0,.L1A
.L1:
O 23,2
Q .Lp
H 15,16
Z0 8
L 19,1384
Vl
A 9,15
.L1w:
F 8,12
Q .L1z
l 10,25,8,3
Z0 11
.L1x:
F 11,12
Q .L1y
V8
b .L1x
.L1y:
QI
b .L1w
.L1z:
Zb 23,1
b .L1o
.L1A:
C 21,1
C 8,1
t zr,12
P 8,24
.LK:
L 8,40
Q1 17,26,21,3
Z0 27
Q1 16,8,21,3
E 20,21
Zs 1,21,1
.LL:
j 22,20,27
O 22,11
p .L0P
l 3,17,27,3
j 21,1,27
R 9,-2147483649
R 10,-4294967298
Q0 8,3,21,3
Zf 9,8
I 9,10
Z6 .L1C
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
Zq 0,.L1
Q0 8,3,21,3
.L1C:
Q8 9,8
L 11,40
l 12,16,27,3
ldr x11,[x11,w21,sxtw #3]
ZJ 10,8,8
Q3 9,10,32
i 10,9,11
ZJ 9,9,11
Zw 9,9,10,32
Zf 9,12
F 9,1
T .L1
o 10,9,11
R 13,36028797018963967
Z3 13
p .L1D
C 10,500
C 13,401
Q4 10,9
Q4 13,11
Z3 13
T .LM
b .L1E
.L1D:
C 13,500
C 15,401
w 10,9,13
Q4 13,9
Qw 14,11,15
I 13,14
ZD 10,15
T .LM
.L1E:
Y 8,22,11
Z2 27
s 8,.LL
H 8,24
r 22,8
T .LL
ZA 21,20,27
QD
E 3,21
QH
E 8,21
P 8,24
s 0,.LK
b .L1
.LM:
z 10,12
Zb 10,1
O 10,900
t 10,12
Z6 .L1
Q1 14,25,20,3
clz x13,x9
C 1,34
L 0,1384
subs w13,w1,w13
Q1 15,26,20,3
l 17,14,27,3
Q0 16,25,21,3
csel w13,wzr,w13,lo
Q5 17,25,21,3
Q1 17,0,20,2
Q0 10,26,21,3
Zk 16,14,27,3
lsr x14,x9,x13
ldr w16,[x0,w21,sxtw #2]
Q5 3,26,21,3
Zk 10,15,27,3
ldr w15,[x17,x27,lsl #2]
str w15,[x0,w21,sxtw #2]
str w16,[x17,x27,lsl #2]
S 14,.L1
asr x15,x11,x13
C 16,2147483647
I 15,16
p .L1F
ZW 15,32
sdiv x15,x15,x14
b .L1G
.L1F:
sdiv x15,x11,x9
C 16,67108863
I 15,16
p .L1
ZR 16,15,9,11
asr x16,x16,x13
ZW 16,32
sdiv x16,x16,x14
ZT 15,16,32
.L1G:
F 15,1
T .L1
asr x12,x12,x13
w 13,15,8
sxtw x0,w20
L 5,40
Zs 1,20,1
add x16,x27,w20,sxtw
ZW 12,32
i 17,15,8
j 19,20,27
sdiv x12,x12,x14
Qw 14,12,11
Zp 12,8
madd w15,w15,w12,w13
Q1 12,5,20,3
j 20,1,27
Zw 13,11,14,32
H 14,24
Zw 11,15,17,32
ZL 15,0,3
sxtw x14,w14
.L1H:
I 16,14
x .L1I
U 17,26,16,3
Z2 16
ldr x17,[x17,#8]
j 0,17,15
Q0 4,17,21,3
l 1,0,27,3
i 2,1,8
ZJ 3,1,8
Q3 2,3,32
Qj 2,4
Zk 2,0,27,3
i 3,2,11
ZJ 4,2,11
Q3 3,4,32
j 0,1,3
Q5 0,17,21,3
b .L1H
.L1I:
F 13,1
Q5 9,5,21,3
Zk 13,12,27,3
Q5 11,10,21,3
T .Ln
z 8,12
tst w8,#0xff
Q .Ln
R 8,-4398046511104
R 9,-8796093022208
Zf 8,11
I 8,9
Zg .Ln
.L0N:
O 19,1
csinc w21,w20,wzr,gt
b .LK
.Ln:
Z1 21
.L0O:
H 8,24
r 21,8
p .L0N
QD
E 3,21
QH
Zb 21,1
s 0,.L0O
b .L1
.L0P:
Z0 19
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
Z8 .L0T
L 0,1432
L 1,1384
L 2,136
L 5,36
E 3,21
E 4,22
bl size_reduce_kj
Zq 0,.L1
.L0T:
Zd 22,1
b .L0R
.L0U:
Z2 21
Z2 19
b .L0Q
.L0V:
H 9,16
Z0 8
.L0W:
F 8,12
Q .L0Z
l 10,25,8,3
Z0 11
.L0X:
F 11,12
Q .L0Y
V8
b .L0X
.L0Y:
QI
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
subq_row12_i64:
q 8,9,1
q 10,11,0
N 12,13,0,16
ZE 8,2,10
N 14,15,0,32
N 16,17,0,48
ZE 9,2,11
N 10,11,1,16
N 3,4,0,64
ZE 10,2,12
ZE 11,2,13
N 12,13,1,32
u 8,9,0
ZE 12,2,14
ZE 13,2,15
N 14,15,1,48
c 10,11,0,16
N 9,10,1,80
ZE 14,2,16
ZE 15,2,17
N 16,17,1,64
c 12,13,0,32
ZR 8,17,2,4
N 11,17,0,80
ZE 16,2,3
c 14,15,0,48
ZE 9,2,11
ZE 10,2,17
c 16,8,0,64
c 9,10,0,80
W
.L46:
p0a_lagrange_i128:
ZK 432
ZO 400
L 21,128
ZP 416
K 20,0,19,zr
J 29,30,336
L 29,336
J 28,27,352
J 26,25,368
ZN 384
P 0,16
.L2m:
F 19,192
Q .L2w
Zv 0,20,1
bl dot12_i128
j 8,21,19
D 19,16
D 20,96
u 0,1,8
b .L2m
.L2w:
Z1 8
L 10,128
L 26,32
R 28,2305843009213693950
.L2x:
O 8,8
Q .L2t
H 19,16
Z0 23
stp w8,wzr,[sp]
.L2y:
F 23,12
Q .L2s
C 8,96
H 20,16
Z0 25
Qi 8,23,20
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
ZD 21,24
Z8 .L8
G 0,8,8
C 9,96
h 1,25,9,8
bl dot12_i128
K 2,22,3,21
bl round_div_i128
S 0,.LW
Z0 8
R 13,1152921504606846975
.L2n:
F 8,96
Q .L2o
Z7 9,20,8
i 10,9,0
ZJ 11,9,0
Z7 9,19,8
Zp 12,9
Zm 9,10
Zo 10,12,11
ZX 11,9,13
Qx 10
I 28,11
ngcs xzr,x10
Z9 .LW
Qv 26
b .L2n
.LW:
L 10,128
.L8:
Z2 25
D 20,96
b .L2z
.L2o:
L 0,32
L 1,32
bl dot12_i128
I 0,27
L 10,128
Qf 1,24
Z8 .L8
Z0 8
.L2p:
F 8,96
Q .L2q
Z7 9,26,8
Qv 19
b .L2p
.L2q:
H 9,24
C 8,1
t 8,4
u 0,1,9
b .L8
.L2r:
Z2 23
D 19,96
b .L2y
.L2s:
ldp w8,w9,[sp]
Zb 8,1
Zq 9,.L2x
.L2t:
Z0 10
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
ZC 432
W
.L4h:
p0b_gram_lagrange_w18:
QB
ZK 1424
K 19,1,30,0
Z0 8
L 9,264
e 10,0,48
L 11,168
L 12,264
L 13,264
.L2A:
Q7 21,8,1
U 7,30,21,5
ZT 21,9,5
q 14,15,7
Q8 16,14
Z5 0,15,15,16
N 16,17,7,16
Qh 0,16
Z5 2,17,17,0
N 0,1,7,32
Qh 2,0
Z5 4,1,1,2
N 2,3,7,48
Qh 4,2
Z5 6,3,3,4
N 4,5,7,64
Qh 6,4
Z5 22,5,5,6
Zi 6,7,7,80
Qh 22,6
Qh 22,7
Zk 22,21,8,3
Zk 22,11,8,3
S 8,.L2M
K 21,zr,22,10
A 23,13
.L2H:
N 24,25,22,-48
Qa 24,14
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
Zk 24,12,21,3
Z2 21
I 8,21
ZI 24,23,96
M .L2H
.L2M:
Z2 8
D 13,8
D 12,96
F 8,12
M .L2A
Z0 8
.L2W:
strb w8,[x19,x8]
Z2 8
F 8,12
M .L2W
Z1 16
C 8,4095
C 1,1
L 26,168
L 20,264
C 17,129
L 2,72
V7
t 8,28
P 30,16
.L2X:
Z0 8
C 9,1
.L2Y:
Qs 10,19,9
A 12,8
l 11,26,10,3
.L2B:
Qs 13,19,12
l 14,26,13,3
I 14,11
Ze .L2C
e 14,12,1
j 15,19,12
Zd 12,1
F 14,1
strb w13,[x15,#1]
p .L2B
Z0 11
b .L2D
.L2C:
e 11,12,1
.L2D:
Z2 9
Z2 8
strb w10,[x19,w11,sxtw]
F 9,12
M .L2Y
ZV 8,19,11
Qc 8,26,8
cmp x8,#2,lsl #12
T .L2V
ZF 8
Z1 11
C 27,11
Zu 8,17
stp w16,w8,[sp,#8]
.L2E:
Qs 5,19,27
Z1 8
t 11,44
P 27,32
Q7 10,5,1
lsl w24,w1,w5
ZL 6,5,3
l 9,26,5,3
P 5,64
U 12,30,10,5
U 21,20,10,5
z 10,28
orr w28,w11,w10
J 12,6,48
.L2F:
Y 25,27,1
Qs 10,19,25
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
ZQ x14,x12
cmp x14,x11,lsr #1
Zg .L2
k 15,11,58
k 13,11,1
n 15,.Lt
j 15,13,11
I 14,15
Z6 .Lt
k 15,9,58
n 15,.Lt
sub x13,x9,x14,lsl #1
j 22,13,11
F 22,1
T .L2
I 22,9
x .L2
Q7 20,10,1
F 12,1
R 8,-1
cneg x23,x8,ge
.L2G:
U 1,30,20,5
H 0,48
A 2,23
QG
L 8,264
K 0,21,2,23
U 1,8,20,5
L 20,264
QG
G 6,5,56
R 4,9223372036854775806
H 30,16
R 3,4611686018427387903
L 2,72
C 1,1
orr w28,w28,w24
C 8,1
Zk 22,21,5,3
A 9,22
b .L2
.Lt:
Zf 13,14
I 11,13
Zg .L2I
.L2:
F 27,1
A 27,25
p .L2F
b .L2Q
.L2I:
Zx 13,13,11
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
Zp 16,23
Zp 0,12
w 15,23,11
subs x14,x14,x12,lsl #1
X 15,16,11
Q3 12,0,63
w 17,14,23
Qi 16,14,17
Q9 12,15
Qa 14,23
Qa 12,23
ZX 22,14,9
adc x12,x16,x12
F 22,1
QK 12
T .L2
I 22,9
QK 12
x .L2
.L2J:
z 12,12
ZF 11
Zu 11,12
clz x12,x13
lsr w11,w11,#1
Ql 11,12
Zb 11,64
O 11,60
Z6 .L2K
Q7 20,10,1
b .L2G
.L2K:
C 11,96
Z0 12
Zt 11,10,11,20
.L2L:
I 6,12
M .L2N
Zk 22,2,5,3
b .L2O
.L2N:
Z7 13,11,12
i 14,13,23
ZJ 15,13,23
Z7 13,21,12
Zp 16,13
Zm 13,14
Zo 14,16,15
ZX 15,13,3
Qx 14
I 4,15
ngcs xzr,x14
Z9 .L2
str x13,[x2,x12]
.L2O:
D 12,8
F 12,96
M .L2L
C 8,96
H 0,48
A 2,23
Zt 1,10,8,30
A 20,30
QG
L 2,72
Z0 8
.L2P:
Z7 9,2,8
Qv 21
F 8,96
M .L2P
G 6,5,56
orr w28,w28,w24
C 8,1
K 9,22,30,20
C 1,1
L 20,264
V7
b .L2
.L2Q:
s 8,.L2S
U 10,20,5,3
z 11,44
H 27,32
Z0 8
Zk 9,26,5,3
.L2R:
Z7 9,21,8
D 8,8
F 8,96
ZI 9,10,96
M .L2R
orr w11,w24,w11
b .L2T
.L2S:
z 11,44
H 27,32
.L2T:
y 27,1
Z6 .L2E
z 16,8
Z1 0
s 11,.Lu
Zb 16,1
C 17,129
t 11,28
O 16,22
M .L2X
b .Lu
.L2U:
ZB
.Lu:
ZC 1424
Qu
W
.L2V:
Z1 0
b .Lu
.L4i:
gso_row_i32:
ldr w8,[x4]
Zb 8,1
O 8,1536
str w8,[x4]
Zg .L35
ZB
W
.L35:
ZK 192
Q0 9,0,3,3
Q0 8,1,3,3
O 3,0
P 30,96
J 28,27,112
J 26,25,128
ZN 144
ZO 160
ZP 176
Ze .L31
ldpsw x19,x10,[x9]
d 11,12,9,8
d 14,13,9,16
d 6,5,9,24
d 4,17,9,32
d 16,15,9,40
Z0 7
E 20,3
Qb 21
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
ZS 25,25,15,26
ZW 25,16
S 7,.L39
l 26,1,7,3
Z0 27
.L38:
l 28,26,27,3
l 30,21,27,3
Z2 27
I 7,27
Qw 24,30,28
Q3 24,28,32
m 25,24
M .L38
.L39:
l 26,2,7,3
Zk 25,21,7,3
F 26,1
T .Lv
j 24,25,22
I 24,23
Z6 .L2Z
ZL 24,25,32
sdiv x25,x24,x26
b .L30
.L2Z:
sdiv x27,x25,x26
F 27,0
ZQ x24,x27
Zc 24,26
n 24,.Lv
ZR 24,27,26,25
clz x25,x26
C 28,34
Qj 25,28
asr x28,x24,x25
lsr x25,x26,x25
ZW 24,32
ZW 28,32
sdiv x24,x24,x26
Zc 26,31
F 26,0
sdiv x25,x28,x25
Za 24,25,24,ne
U 25,24,27,32
.L30:
Zk 25,8,7,3
Z2 7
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
Zj 9,10
Zj 9,11
Zj 9,12
Zj 9,14
Zj 9,13
Zj 9,6
Zj 9,5
Zj 9,4
Zj 9,17
Zj 9,16
Zj 9,15
ZW 9,16
T .L34
E 10,3
Qb 11
.L33:
ldr x12,[x8],#8
y 10,1
ldr x13,[x11],#8
Qw 14,13,12
Zw 12,12,14,32
m 9,12
M .L33
.L34:
F 9,1
T .Lv
Z1 0
Q5 9,2,3,3
b .L36
.Lv:
ZB
.L36:
G 20,19,176
H 30,96
G 22,21,160
G 24,23,144
G 26,25,128
G 28,27,112
ZC 192
W
.L4j:
size_reduce_kj:
E 10,3
ldr w11,[x5]
ldr x3,[x2,w3,sxtw #3]
Zb 11,1
Q0 7,3,4,3
O 11,2400
str w11,[x5]
Zg .L3h
.L3a:
ZB
W
.L3h:
Y 11,7,1
A 9,0
E 6,4
Zc 11,31
A 8,1
ldr x0,[x0,w10,sxtw #3]
Q0 1,9,4,3
ldr x4,[x2,w4,sxtw #3]
F 11,2
Z6 .L3c
Z0 9
.L3l:
Ve
Zu 11,12
Vj
M .L3l
O 6,1
T .L3n
E 9,6
A 11,3
.L3m:
Vi
Qj 12,13
ZI 12,11,8
M .L3m
.L3n:
V1
R 11,-4294967296
Va
.L3b:
V3
M .L3b
b .L3i
.L3c:
R 9,-8589934592
movk x9,#32768,lsl #16
I 7,9
Z9 .L3k
Z0 9
.L3d:
Ve
add w11,w12,w11
Vj
M .L3d
O 6,1
T .L3f
E 9,6
A 11,3
.L3e:
Vi
Zf 12,13
ZI 12,11,8
M .L3e
.L3f:
V1
R 11,4294967296
Va
.L3g:
V3
M .L3g
.L3i:
lsr w11,w9,#21
Zq 11,.L3a
clz w9,w9
C 11,32
Zu 9,11
b .L3j
.LY:
Zb 9,1
.L3j:
Z1 0
str w9,[x8,w10,sxtw #2]
W
.L3k:
A 2,8
E 5,10
b size_reduce_general
.L4k:
bareiss_verify_and_polish:
QB
ZK 1280
K 19,2,21,1
Zv 9,zr,8
e 15,2,1152
L 10,400
.L3o:
Z7 11,21,9
ldpsw x12,x13,[x11]
smull x12,w12,w12
Zj 12,13
d 14,13,11,8
QW
d 14,13,11,16
QW
d 14,13,11,24
QW
d 14,13,11,32
Zj 12,14
ldpsw x14,x11,[x11,#40]
Zj 12,13
Zj 12,14
ZS 11,11,11,12
F 11,1
T .L0
str x11,[x10,x9]
I 11,8
D 9,8
Za 8,11,8,gt
F 9,96
M .L3o
H 10,400
C 27,1
v zr,19,1160
v 27,19,1152
ZF 8
C 11,64
Zp 9,10
v 10,19,1168
L 24,496
Zu 8,11
P 10,344
e 10,19,1168
v 9,19,1176
e 7,19,1360
e 28,19,1568
Zz 9,21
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
ZS 8,1,11,9
f 8,2,10
J 12,10,224
f 8,3,12
Zp 9,8
u 8,9,4
e 8,27,1
P 8,208
U 8,24,27,6
P 8,184
.L3F:
I 26,27
Z8 .L3M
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
ZS 8,8,10,9
b .L3R
.L3M:
L 8,400
Qc 8,8,27
.L3R:
C 9,192
G 11,14,344
Q4 9,26
ZJ 10,8,11
Qa 8,11
H 11,360
ldr x9,[x7,x9]
ldr x11,[x11]
i 12,9,11
ZJ 9,9,11
ZH 4,8,12
Zo 5,10,9
r 26,14
csel w8,w26,w14,lt
O 8,2
T .L3s
r 14,26
H 10,216
Z0 8
csel w9,w14,w26,lt
ubfiz x9,x9,#4,#32
Zd 9,16
.L3p:
j 11,19,8
Z7 12,22,8
Z7 13,28,8
ldr x11,[x11,#1184]
Q4 11,4
Qo 11,13,12
U 12,24,8,2
ldr w12,[x12,#112]
s 12,.L3q
Z 13,10,8
tst x13,x11
M .L0
lsr x11,x11,x12
Zz 13,10
Q4 11,13
Qk 11,12
asr x4,x11,x12
b .L3r
.L3q:
Zz 12,10
i 4,12,11
.L3r:
D 8,16
D 10,64
I 9,8
M .L3p
Zp 5,4
.L3s:
cmp x26,w14,sxtw
Ze .L3w
sxtw x20,w14
H 8,200
U 27,8,20,6
.L3t:
Zn 8,27,12
O 8,2
M .L3u
U 8,19,20,4
U 11,23,20,4
U 12,25,20,4
Z 9,8,1168
ldr x8,[x8,#1176]
Zz 13,12
w 10,9,4
X 10,9,5
Qa 9,4
h 14,8,4,10
q 8,10,11
w 11,13,8
Qi 10,13,11
Z 11,12,8
i 12,13,8
Z5 11,11,8,10
Zn 8,27,8
ZH 10,9,12
Zo 9,14,11
s 8,.L3v
Zz 11,27
tst x11,x10
M .L0
neg w11,w8
lsr x10,x10,x8
lsl x11,x9,x11
lsr x9,x9,x8
Qt 10,11
N 12,11,27,-24
w 13,12,10
i 4,12,10
Qi 9,12,13
X 9,11,10
Qk 9,8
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
QU .L02
G 4,5,384
b .LZ
.L3v:
ldur x8,[x27,#-24]
w 11,8,10
i 4,8,10
Qi 9,8,11
ldur x11,[x27,#-16]
h 5,11,10,9
.LZ:
Z2 20
D 27,64
I 20,26
T .L3t
.L3w:
H 27,320
H 7,336
L 24,496
I 26,27
Z8 .L3x
H 8,360
Z_ 8,26,4
u 4,5,8
b .L00
.L3x:
F 4,1
QK 5
T .L0
H 9,192
H 8,208
F 27,11
ZT 8,9,4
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
Ql 8,9
C 9,64
A 0,20
Ql 9,10
Z1 6
Qp 4,9,8
bl hensel_init_hadamard
H 9,352
cmp x27,w9,uxtw
M .L3y
Zn 8,20,52
O 8,1
H 8,208
Qy 9,8
P 9,352
.L3y:
H 7,336
.L00:
H 8,328
Z2 26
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
QJ 10
M .L3z
H 8,328
G 11,10,144
G 13,12,128
D 22,192
G 15,14,112
Z2 8
G 17,16,96
D 23,192
G 1,0,80
F 8,13
G 3,2,64
D 4,208
G 25,28,48
Zd 5,1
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
Zt 28,9,8,19
P 14,328
Zt 20,21,8,19
H 8,320
Zt 27,21,13,8
Zt 8,9,13,8
P 8,312
.L3D:
H 8,336
Zt 8,14,13,8
U 26,8,21,4
q 25,24,26
o 8,25,24
S 8,.L01
H 8,40
ZZ 9,24,63,10
Z_ 8,21,4
q 23,22,8
eor x8,x25,x24,asr #63
subs x8,x8,x24,asr #63
Zw 11,22,23,1
k 12,22,1
Q9 9,10
I 11,8
Qf 12,9
Z8 .L01
Zl 25,24
K 2,23,3,22
bl round_div_i128
S 0,.L3I
F 0,0
C 8,16777216
C 14,268435455
ZQ x10,x0
C 15,536870910
Z3 8
Z6 .L0
Vb
Z0 8
.L3E:
Z7 9,20,8
i 11,9,0
ZJ 12,9,0
Z7 9,28,8
Zp 13,9
Zm 9,11
Zo 11,13,12
ZX 12,9,14
Qx 11
I 15,12
ngcs xzr,x11
Z9 .L0
Qv 28
F 8,96
M .L3E
Zp 8,0
F 21,1
T .L3H
H 1,312
Z0 9
ZF 10
C 16,128
C 17,64
.L3G:
U 12,27,9,4
ldp x12,x11,[x12]
eor x13,x12,x11,asr #63
ZZ 14,11,63,15
subs x13,x13,x11,asr #63
sbcs x14,x15,x14
ZF 14
ZF 13
Zu 14,16
Zu 13,17
csel w13,w13,w14,eq
Ql 13,10
sub w13,w13,#61
cmn w13,#125
Z9 .L0
w 13,12,0
U 14,1,9,4
Z2 9
X 13,12,8
Qa 12,0
Z5 11,11,0,13
q 13,15,14
ZU 12,13
Q9 11,15
I 21,9
u 12,11,14
M .L3G
q 25,24,26
.L3H:
w 9,23,0
Qi 8,23,9
i 9,23,0
X 8,22,0
ZU 9,25
Q9 8,24
u 9,8,26
.L3I:
H 14,328
C 13,192
.L01:
F 21,0
Zd 21,1
Zd 20,96
Zd 27,192
p .L3D
.L3J:
H 21,352
G 8,22,336
f 8,21,13
H 13,192
sxtw x10,w21
Q1 9,13,22,4
e 20,10,1
Q1 11,13,21,4
add x8,x8,w22,sxtw #4
q 0,1,9
U 9,13,20,4
ldp x8,x12,[x8]
q 2,3,11
q 4,5,9
eor x8,x8,x12,asr #63
ZZ 10,12,63,11
subs x6,x8,x12,asr #63
L 8,368
Zo 7,11,10
P 8,8
L 8,384
str x8,[sp]
bl lovasz_45_fast
Zq 0,.L3K
Vb
G 2,3,384
A 0,19
G 4,5,368
E 1,21
bl bareiss_polish_swap
Zq 0,.L0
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
QA 8,9
v 10,19,3680
n 8,.L0
H 9,32
Z 10,19,1352
Z 11,19,1344
ZY 8,9,9
mul x9,x9,x9
Z3 8
ccmp x11,x9,#0,eq
M .L0
Z0 8
e 9,19,1168
.L3L:
j 10,9,8
ldp x11,x10,[x10]
F 11,1
QK 10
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
Z0 11
.L3O:
U 12,9,11,4
U 16,8,11,4
ldp x12,x13,[x12]
eor x12,x12,x13,asr #63
ZZ 14,13,63,15
subs x12,x12,x13,asr #63
Zo 13,15,14
q 14,15,16
Zw 13,13,12,63
cmp x14,x12,lsl #1
ZD 15,13
Z9 .L0
Z2 11
Z3 11
M .L3O
Z2 10
D 9,192
F 10,12
M .L3N
Z0 1
e 21,19,1184
e 22,19,1552
R 23,-11
C 0,1
.L3P:
ldp x9,x8,[x22],#208
N 20,19,21,-16
ldp x4,x5,[x21],#16
eor x9,x9,x8,asr #63
ZZ 10,8,63,11
K 2,20,3,19
stp xzr,xzr,[sp]
subs x6,x9,x8,asr #63
Zo 7,11,10
bl lovasz_45_fast
s 0,.L0
adds x23,x23,#1
Zl 20,19
Z9 .L3P
.L3Q:
Z1 24
b .L02
.L0:
C 24,-1
.L02:
E 0,24
ZC 1280
Qu
W
.L4l:
dot12_i128:
Zv 10,zr,8
Z0 9
.L3S:
F 10,96
Q .L3T
Z7 11,0,10
Z7 12,1,10
D 10,8
Qw 13,12,11
adds x8,x13,x8
adc x9,x11,x9
b .L3S
.L3T:
Zl 8,9
W
.L4m:
round_div_i128:
A 8,0
o 9,0,1
Z0 0
S 9,.L3V
Qe 29,30,-80
ZO 48
A 21,3
o 9,2,3
ZP 64
A 20,2
Qb 29
P 25,16
ZN 32
S 9,.Lx
eor x8,x8,x1,asr #63
ZZ 11,1,63,12
Zw 9,21,20,1
k 10,21,1
A 19,1
subs x8,x8,x1,asr #63
Q9 11,12
I 9,8
ZD 10,11
Z8 .Lw
ZX 12,9,20
adc x13,x10,x21
I 12,8
ZD 13,11
Z8 .L3Z
ZX 22,9,8
adc x23,x10,x11
n 23,.L40
Zx 8,22,20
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
Zu 8,9
F 21,0
sub w9,w11,w10
clz x10,x23
Qy 8,9
ZA 9,8,10
O 9,69
Z9 .Lw
subs w8,w8,#32
Zl 22,23
csel w24,wzr,w8,lo
E 2,24
Q6
n 1,.Lw
A 25,0
Zl 20,21
E 2,24
Q6
e 8,0,1
Zx 8,25,8
w 9,20,8
i 10,20,8
X 9,21,8
.L3U:
I 22,10
Qf 23,9
Z8 .L3W
Zm 10,20
Zd 8,1
sbc x9,x9,x21
b .L3U
.Lw:
Z0 0
.Lx:
V5
.L3V:
W
.L3W:
ZU 10,22
Q9 9,23
.L3X:
Z3 20
Qf 9,21
Z9 .L3Y
Zm 10,20
Z2 8
sbc x9,x9,x21
b .L3X
.L4n:
u128_shr:
s 2,.L44
O 2,127
Zg .L41
Z0 0
b .L42
.L41:
O 2,64
Z9 .L43
lsr x0,x1,x2
.L42:
Z0 1
W
.L43:
ZL 8,1,1
E 9,2
mvn w10,w2
lsr x9,x0,x9
lsr x1,x1,x2
Qk 8,10
o 0,8,9
.L44:
W
.L4o:
row_max_bl32:
Z0 9
Z1 8
.L1J:
ldr w10,[x0,x9]
D 9,4
O 10,0
ZQ w10,w10
F 9,48
orr w8,w10,w8
M .L1J
clz w8,w8
C 9,32
sub w0,w9,w8
W
.L47:
size_reduce_general:
Qe 29,30,-96
C 8,-2147483648
C 9,-2147483648
tst x7,#0x8000000000000000
m 8,7
Zf 9,7
J 28,27,16
neg x8,x8,lsr #32
Zc 9,32
J 26,25,32
ZN 48
Qb 29
Za 27,8,9,ne
ZO 64
ZP 80
S 27,.L1S
F 27,0
A 26,0
C 9,64
ZQ x8,x27
ldr w0,[x2,w6,sxtw #2]
A 20,7
ZF 8
E 19,6
E 23,5
sub w28,w9,w8
K 22,4,21,3
ZA 8,0,28
K 24,2,25,1
O 8,22
T .L1O
A 0,25
bl row_max_bl32
ZA 8,0,28
str w0,[x24,w19,sxtw #2]
O 8,22
Z6 .L1R
.L1O:
Z0 8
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
ZA 9,0,28
r 8,9
csel w8,w8,w9,gt
O 8,19
Ze .L1K
A 0,26
bl row_max_bl32
O 0,21
Zg .L1L
.L1R:
ZB
b .LN
.L1S:
Z1 0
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
Zz 11,9
Zd 8,1
ZE 10,27,11
ZI 10,9,8
n 8,.L1M
.L1N:
Z1 0
sub x8,x20,x27,lsl #32
Q5 8,21,19,3
.LN:
Qu
W
.L48:
bareiss_mul2_slow:
ZK 176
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
ZP 160
A 19,0
Z1 26
o 11,6,7
cneg w25,w10,ne
ZN 128
ZO 144
S 11,.LQ
o 10,9,8
S 10,.LQ
k 10,7,63
k 11,8,63
Zn 12,29,112
r 10,11
cneg w26,w12,ne
.LQ:
eor x10,x6,x7,asr #63
ZZ 11,7,63,12
eor x9,x9,x8,asr #63
Zp 13,8
Z 24,29,120
subs x20,x10,x7,asr #63
eor x10,x8,x8,asr #63
stp xzr,xzr,[x29,#-16]
Zo 21,12,11
subs x22,x9,x8,asr #63
stp xzr,xzr,[x29,#-32]
Zo 23,10,13
s 27,.L1Z
Zq 26,.L20
Zv 2,zr,3
Zv 4,zr,5
Z1 25
b .Lg
.L1Z:
eor x8,x4,x5,asr #63
ZZ 9,5,63,10
eor x11,x2,x3,asr #63
ZZ 12,3,63,13
subs x2,x8,x5,asr #63
Y 4,29,16
Y 5,29,32
Zo 8,10,9
subs x0,x11,x3,asr #63
Zo 1,13,12
A 3,8
Qr
s 26,.L1U
.L20:
L 4,32
L 5,16
Zl 20,21
K 2,22,3,23
Qr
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
ZX 4,15,13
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
Qf 10,8
Z9 .L1W
I 8,10
ccmp x9,x11,#0,eq
M .LP
I 13,15
ZD 12,14
Z9 .LP
.L1W:
ZH 4,13,15
Zo 5,12,14
ZD 12,14
cset w12,lo
Zm 9,11
sbc x8,x8,x10
ZH 2,9,12
Zo 3,8,zr
.Lg:
o 8,2,4
o 9,3,5
QA 8,9
n 8,.L1X
Z1 0
QJ 24
b .LO
.L1X:
Qb 6
A 0,19
bl hensel_div256_ctx
s 0,.L1Y
ZB
b .LO
.L1Y:
ldp x8,x9,[sp]
negs x10,x8
ngc x11,x9
O 25,0
Za 8,10,8,lt
Za 9,11,9,lt
u 8,9,24
.LO:
G 20,19,160
H 27,96
G 22,21,144
G 24,23,128
G 26,25,112
G 29,30,80
ZC 176
W
.LP:
ZH 4,15,13
Zo 5,14,12
ZD 14,12
cset w12,lo
ZU 9,11
Q9 8,10
ZH 2,9,12
Zo 3,8,zr
b .L21
.L49:
hensel_init_hadamard:
Qe 29,30,-80
rbit x8,x3
rbit x9,x2
F 2,0
ZP 64
A 19,0
A 0,2
ZF 8
ZF 9
P 25,16
Zb 8,64
K 25,2,1,3
Qp 20,8,9
ZN 32
Qb 29
E 2,20
ZO 48
E 21,6
E 22,5
E 23,4
A 24,3
Q6
C 8,2
ZR 9,0,0,8
O 20,64
u 25,24,19
ZG 20,19,48
Qa 9,0
QR
QR
QR
Qo 8,9,0
Qa 8,9
R 9,-1
lsl x10,x9,x20
csinv x9,x9,x10,hs
O 20,0
ZA 10,22,23
csel x9,xzr,x9,eq
c 8,9,19,32
ZA 9,10,20
Zq 21,.Lr
O 20,63
Z6 .Lr
O 9,62
Z6 .Lr
C 8,1
stp xzr,xzr,[x19,#16]
ZG 8,19,52
b .L23
.Lr:
w 10,0,8
C 12,2
i 11,0,8
X 10,1,8
ZU 11,12
w 12,11,8
ngc x10,x10
O 20,63
Z5 10,10,8,12
Q4 8,11
Z6 .LR
O 9,126
Z6 .LR
C 9,2
b .L22
.LR:
C 9,3
.L22:
ZG 9,19,52
c 8,10,19,16
.L23:
V5
W
.L4a:
lovasz_45_fast:
ZK 128
J 29,30,32
L 29,32
o 8,5,7
J 28,27,48
o 9,3,1
o 10,2,0
J 26,25,64
o 11,4,6
Qt 8,9
ZN 80
o 9,10,11
A 25,0
ZO 96
orr x10,x8,x9,lsr #62
A 21,7
ZP 112
K 20,6,22,4
N 15,16,29,96
A 19,2
n 10,.L24
i 8,22,25
Q8 12,20
i 10,20,21
ZY 11,20,20
Zr 8,12
C 12,5
w 9,22,25
Q8 13,19
V 11,10
ZY 14,19,19
Zf 10,11
Q7 11,8,2
adc x9,x9,x10
ZY 12,8,12
Q7 10,9,2
cmp x11,x13,lsl #2
Zw 14,14,13,62
Zf 10,12
ZD 10,14
Z8 .LS
Z1 0
S 15,.LT
QJ 15
u 8,9,16
b .LT
.L24:
clz x10,x8
C 11,128
ZF 9
C 12,64
Zu 10,11
F 8,0
Zu 9,12
K 23,5,24,3
Qp 8,9,10
A 26,1
O 8,59
Z9 .L25
Zs 27,8,58
Zl 25,26
E 2,27
stur x15,[x29,#-8]
P 16,16
Q6
P 0,8
Zl 22,23
E 2,27
Q6
str x0,[sp]
Zl 20,21
E 2,27
Q6
A 28,0
Zl 19,24
E 2,27
Q6
G 9,16,8
Q8 11,28
ldr x10,[sp]
e 12,0,1
ldur x15,[x29,#-8]
Q8 13,12
w 8,10,9
Q4 9,10
ZY 10,28,28
ZY 12,12,12
adds x9,x11,x9
C 11,5
ZY 11,9,11
ZM 9,9,9,2
adc x8,x10,x8
ZM 8,8,8,2
cmp x9,x13,lsl #2
Zw 10,12,13,62
Zf 8,11
Qf 8,10
Z8 .LS
.L25:
c 15,16,29,96
Zl 25,26
K 2,19,3,24
K 4,22,5,23
K 6,20,7,21
V4
ZC 128
b lovasz_45_u256
.LS:
C 0,1
.LT:
V4
ZC 128
W
.L4b:
bareiss_polish_swap:
ZK 320
ZP 304
sxtw x20,w1
e 9,0,1152
ZN 272
Q1 19,9,1,4
C 8,192
Y 24,20,1
ZS 10,1,8,0
J 26,25,256
Z_ 9,24,4
A 26,3
J 29,30,224
q 8,3,19
L 29,224
ldp x9,x11,[x9]
Z_ 10,24,4
J 28,27,240
K 28,5,25,4
ZO 288
A 23,0
Z 21,10,1368
J 9,11,80
N 9,11,19,16
Z 22,10,1360
A 27,2
Y 0,29,80
A 2,8
C 4,128
Z1 5
C 6,1
J 9,11,64
bl hensel_init_hadamard
Y 0,29,80
Y 6,29,96
K 2,27,3,26
K 4,25,5,28
bl hensel_div256_ctx
E 8,0
ZB
Zq 8,.Ls
N 10,9,29,-96
o 8,10,9
S 8,.Ls
C 8,96
J 10,9,40
C 9,12
ZS 8,20,8,23
S 9,.L28
.L27:
Zz 10,8
ldur x11,[x8,#-96]
Zd 9,1
stur x10,[x8,#-96]
ZI 11,8,8
n 9,.L27
.L28:
C 8,192
ZS 9,20,8,23
bic w8,w24,w24,asr #31
D 9,1168
S 8,.L2a
.L29:
N 10,11,9,192
Zd 8,1
q 13,12,9
u 10,11,9
c 13,12,9,192
D 9,16
n 8,.L29
.L2a:
C 8,208
P 19,56
Y 27,20,11
ZS 8,20,8,23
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
QU .LU
G 4,5,64
L 8,96
Y 0,29,80
K 2,26,3,24
K 6,25,7,23
P 8,24
t 20,16
stp x22,x21,[sp]
QU .LU
G 9,8,112
Z2 27
c 9,8,28,-16
G 10,8,96
stp x10,x8,[x28],#192
n 27,.L2b
.L26:
G 10,9,40
Z1 0
H 8,56
u 10,9,8
b .Ls
.LU:
ZB
.Ls:
G 20,19,304
G 22,21,288
G 24,23,272
G 26,25,256
G 28,27,240
G 29,30,224
ZC 320
W
.L4c:
u128_shl:
s 2,.L2e
O 2,127
Zg .L2c
Zv 0,zr,1
W
.L2c:
O 2,64
Z9 .L2d
lsl x1,x0,x2
Z0 0
W
.L2d:
k 8,0,1
E 9,2
mvn w10,w2
lsl x9,x1,x9
Qk 0,2
lsr x8,x8,x10
o 1,9,8
.L2e:
W
.L4d:
u128_mul256:
w 9,2,0
i 11,3,0
w 10,3,0
i 14,3,1
Zr 9,11
w 12,2,1
cset w11,hs
w 13,3,1
Zr 10,14
i 15,2,1
i 8,2,0
Qx 13
Zr 10,12
cinc x12,x13,hs
Zr 9,15
u 8,9,5
adcs x8,x10,x11
cinc x9,x12,hs
u 8,9,4
W
.L4e:
hensel_div256_ctx:
ZK 128
o 8,5,3
o 9,4,2
ZP 112
A 19,6
Qt 8,9
J 29,30,32
P 27,48
L 29,32
J 26,25,64
ZN 80
ZO 96
S 8,.L2f
Zn 26,0,48
K 21,5,20,4
K 23,3,22,2
A 24,0
s 26,.L2g
C 8,128
Zl 20,21
sub w25,w8,w26
E 2,25
bl u128_shl
o 8,0,1
S 8,.L2h
ZB
b .Lh
.L2f:
Z1 0
QJ 19
b .Lh
.L2g:
K 8,20,9,21
b .L2i
.L2h:
Zl 20,21
E 2,26
Q6
K 26,0,27,1
Zl 22,23
E 2,25
bl u128_shl
o 9,1,27
o 8,0,26
.L2i:
N 3,10,24,8
L 4,16
Zz 2,24
Qb 5
w 11,10,8
i 26,10,8
Qi 9,10,11
Z 11,24,24
h 25,11,8,9
Zl 26,25
Qr
G 9,8,16
ZB
I 8,23
ccmp x9,x22,#0,eq
M .Lh
ldp x9,x8,[sp]
I 8,21
ccmp x9,x20,#0,eq
M .Lh
Z1 0
u 26,25,19
.Lh:
G 20,19,112
H 27,48
G 22,21,96
G 24,23,80
G 26,25,64
G 29,30,32
ZC 128
W
.L4f:
lovasz_45_u256:
ZK 160
J 29,30,96
L 29,96
K 8,5,9,4
ZN 112
Z 23,29,64
ZP 144
K 19,3,20,2
Y 4,29,16
Y 5,29,32
K 2,9,3,8
ZO 128
K 21,7,22,6
Qr
L 4,48
L 5,32
Zl 22,21
K 2,22,3,21
Qr
N 9,8,29,-16
G 10,11,48
G 12,15,32
N 13,14,29,-32
adds x9,x10,x9
adc x16,x11,x8
ZX 11,12,13
adcs x10,x15,x14
adcs x8,x9,xzr
cinc x9,x16,hs
S 23,.L2j
Z 12,29,72
u 8,9,23
u 11,10,12
.L2j:
C 12,5
Q7 13,10,2
Q7 21,11,2
ZY 12,11,12
Zw 14,10,11,62
Q3 10,8,62
cmp x21,x11,lsl #2
L 4,16
Qb 5
Zl 20,19
K 2,20,3,19
j 22,12,13
Zw 12,9,8,62
ZD 22,14
cset w11,lo
Zr 8,11
Qx 9
ZX 23,8,10
adc x24,x9,x12
Qr
G 8,10,8
H 11,24
Zw 9,10,8,62
Q3 10,11,62
I 9,23
ZD 10,24
Z8 .L2k
C 0,1
b .LV
.L2k:
I 24,10
ccmp x23,x9,#0,eq
M .L2l
ldr x9,[sp]
ZL 10,9,2
Zw 8,8,9,62
I 21,10
Qf 22,8
cset w0,hs
b .LV
.L2l:
Z1 0
.LV:
G 20,19,144
G 22,21,128
G 24,23,112
G 29,30,96
ZC 160
W
.L4g:
.align 4
.align 4
.align 4
.globl w18_s4_upper_loop_v7_batch
w18_s4_upper_loop_v7_batch:
S 1,.L0x
Qe 29,30,-80
Q_
K 25,0,26,1
A 1,2
Zv 2,3,29
.L0w:
Z 4,25,0
S 4,.Ld
N 3,5,25,8
N 6,7,25,24
N 8,9,25,40
N 10,11,25,56
Z 12,25,80
B 23,11,10
Qo 10,4,12
neg x4,x4
F 8,0
T .L3
F 6,0
T .L3
F 7,0
x .Lk
S 8,.L3
QM 14,7,30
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
Z6 .L3
.Lk:
ZU 6,5
b.pl .L0v
F 7,0
x .Ld
.L6f:
.L_w18s4_u_ff:
adds x4,x4,#1
b.eq .L0C
ZH 6,6,7
b.pl .L0A
adds x7,x7,x8
b.mi .L_w18s4_u_ff
.L6g:
.L_w18s4_u_ff_end:
b .L0C
.L6h:
.L0A:
a 7,7,8
.L0v:
.L_w18s4_u_loop:
ZY 13,6,9
clz x14,x13
lsl x13,x13,x14
Zw 13,14,13,53
Qc 13,1,13
ZR 16,4,12,10
a 11,16,23
sub x14,x16,x13
asr x14,x14,#32
a 15,11,13
asr x15,x15,#32
cmp x14,x15
b.gt .L_w18s4_u_next
stp w4,w14,[x2],#24
str w15,[x2,#-16]
str x6,[x2,#-8]
.L6i:
.L_w18s4_u_next:
adds x4,x4,#1
b.eq .L0C
ZH 6,6,7
a 7,7,8
b.pl .L_w18s4_u_loop
.L6j:
.L_w18s4_u_step_end:
b .Ld
.L3:
ZU 6,5
b .L0y
.Ll:
adds x4,x4,#1
Q .Ld
Zm 6,7
V 7,8
.L0y:
b.mi .L0z
I 6,5
Za 30,5,6,gt
w 13,30,9
clz x14,x13
Qk 13,14
Q3 13,14,53
Qc 13,1,13
ZR 16,4,12,10
j 11,16,23
B 14,16,13
asr x14,x14,#32
j 15,11,13
asr x15,x15,#32
I 14,15
p .Ll
stp w4,w14,[x2],#24
ZG 15,2,-16
v 30,2,-8
b .Ll
.L0z:
F 7,0
T .Ll
.L0C:
.Ld:
D 25,120
y 26,1
M .L0w
B 0,2,29
R 4,24
Zx 0,0,4
QZ
ldp x29,x30,[sp],#80
W
.L0x:
R 0,0
W
.align 4
.globl w18_s4_b1_apply_ls64
w18_s4_b1_apply_ls64:
S 0,.L6
S 1,.L6
Zm 1,0
Zg .L6
Zc 1,3
b .LH
.align 4
.globl w18_s4_owner_drain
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
ld64b x0,[x9]
add x9,x9,#64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
staddb w10,[\r]
.endr
.endr
y 11,1
M .L0p
.L0r:
ubfx x11,x12,#3,#6
S 11,.L0s
.L0q:
ld64b x0,[x9]
D 9,64
Q2 10,0
Q2 10,1
Q2 10,2
Q2 10,3
Q2 10,4
Q2 10,5
Q2 10,6
Q2 10,7
y 11,1
M .L0q
.L0s:
and x11,x12,#7
S 11,.L6
.L0t:
ldr x0,[x9],#8
Q2 10,0
y 11,1
M .L0t
.L6:
W
.align 4
.globl w18_s4_b1_apply_mb8_ls64
w18_s4_b1_apply_mb8_ls64:
S 0,.Lj
S 1,.Lj
O 2,7
Z6 .Lj
Qe 29,30,-48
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
Zm 1,0
Zg .Lc
Zc 1,3
E 2,22
bl .LH
.Lc:
Z2 13
F 13,8
Z9 .L0u
G 21,22,32
G 19,20,16
ldp x29,x30,[sp],#48
.Lj:
W
.align 4
.globl w18_s4_b1_build_mb8_row_ls64
w18_s4_b1_build_mb8_row_ls64:
S 0,.Lb
S 2,.Lb
S 4,.Lb
I 1,2
Z8 .Lb
Qe 19,20,-32
J 21,22,16
K 19,0,9,1
K 20,2,21,3
A 22,4
.L0m:
B 10,20,9
I 22,10
Za 10,22,10,lo
m 22,10
U 11,19,9,3
V 9,10
I 9,20
csel x9,xzr,x9,eq
and x12,x11,#63
S 12,.L0h
R 13,64
Qj 12,13
Zc 12,3
Z3 12
Za 12,10,12,lo
m 10,12
.L0j:
V6
y 12,1
M .L0j
.L0h:
F 10,16
Z9 .L0i
k 12,10,4
and x10,x10,#15
U 13,11,12,7
.L0k:
QS
QS
I 11,13
Z9 .L0k
.L0i:
F 10,8
Z9 .L0n
Zd 10,8
QS
.L0n:
S 10,.L0l
.L0o:
V6
y 10,1
M .L0o
.L0l:
n 22,.L0m
G 21,22,16
ldp x19,x20,[sp],#32
.Lb:
W
.macro LD64_0 p
ld64b x0,[\p]
.endm
.macro QX a
.globl \a
\a:
.endm
.macro SYM_END a
.endm
.macro QN a,b,c
.if \c == 0
.elseif \c == 1
add x2,\a,x24
Zh 30,0,2
ldr x4,[x25,\b]
Z4 4,0
.elseif \c == 2
add x2,\a,x24
Zy 2,2,26
Zh 30,0,2
add x5,\b,x25
ldr x4,[x5,x27]
Z4 4,0
.elseif \c == 3
add x2,\a,x24
add x5,\b,x25
Zh 30,0,2
ldr x4,[x5]
Z4 4,0
Zy 2,2,26
Zh 30,0,2
ldr x4,[x5,x27]
Z4 4,0
.elseif \c == 4
add x2,\a,x24
ZM 2,2,26,1
Zh 30,0,2
add x5,\b,x25
ldr x4,[x5,x23]
Z4 4,0
.elseif \c == 5
add x2,\a,x24
add x5,\b,x25
Zh 30,0,2
ldr x4,[x5]
Z4 4,0
ZM 2,2,26,1
Zh 30,0,2
ldr x4,[x5,x23]
Z4 4,0
.elseif \c == 6
add x2,\a,x24
add x5,\b,x25
Zy 2,2,26
Zh 30,0,2
ldr x4,[x5,x27]
Z4 4,0
Zy 2,2,26
Zh 30,0,2
ldr x4,[x5,x23]
Z4 4,0
.else
add x2,\a,x24
add x5,\b,x25
Zh 30,0,2
ldr x4,[x5]
Z4 4,0
Zy 2,2,26
Zh 30,0,2
ldr x4,[x5,x27]
Z4 4,0
Zy 2,2,26
Zh 30,0,2
ldr x4,[x5,x23]
Z4 4,0
.endif
.endm
.macro Vu a,b,c
.if \c != 0
add x2,\a,x24
add x5,\b,x25
.if (\c & 1) != 0
Zh 30,0,2
ldr x4,[x5]
Z4 4,0
.endif
.if (\c & 2) != 0
Zy 0,2,26
Zh 30,0,0
ldr x4,[x5,x27]
Z4 4,0
.endif
.if (\c & 4) != 0
ZM 0,2,26,1
Zh 30,0,0
ldr x4,[x5,x23]
Z4 4,0
.endif
.if (\c & 8) != 0
Zy 0,2,26
ZM 0,0,26,1
Zh 30,0,0
ldr x4,[x5,x13]
Z4 4,0
.endif
.if (\c & 48) != 0
ZM 2,2,26,2
ZM 5,5,27,2
.if (\c & 16) != 0
Zh 30,0,2
ldr x4,[x5]
Z4 4,0
.endif
.if (\c & 32) != 0
Zy 0,2,26
Zh 30,0,0
ldr x4,[x5,x27]
Z4 4,0
.endif
.endif
.endif
.endm
.macro QY a
.if \a == 1
br x29
.else
ldr x0,[x19,#64]!
ldr x0,[x28,x0]
br x0
.endif
.endm
.macro Vo is_last,sm0,sm1,sm2
.L4t\is_last\()_\sm0\()_\sm1\()_\sm2:
LD64_0 x19
QN x2,x5,\sm0
QN x6,x7,\sm1
QN x1,x3,\sm2
QY \is_last
.endm
.macro Vt a,b,c
.irp sm2,0,1,2,3,4,5,6,7
Vo \a,\b,\c,\sm2
.endr
.endm
.macro Vs a,b
.irp sm1,0,1,2,3,4,5,6,7
Vt \a,\b,\sm1
.endr
.endm
.macro Vp is_last,sm0
.L4s\is_last\()_\sm0:
ldp x2,x5,[x19,#16]
Vu x2,x5,\sm0
QY \is_last
.endm
.p2align 4
QX w20_s4_get_pp3_ptr
cmp x2,#1
b.hi .Lm
cmp x0,#2
b.eq .L0K
cbz x0,.L0J
cmp x0,#1
b.ne .Lm
cmp x1,#63
b.hi .Lm
orr x3,x1,x2,lsl #6
adr x4,.L4p
ldrsw x5,[x4,x3,lsl #2]
a 0,4,5
ret
.L0J:
cmp x1,#511
b.hi .Lm
orr x3,x1,x2,lsl #9
adr x4,.L4r
ldrsw x5,[x4,x3,lsl #2]
a 0,4,5
ret
.L0K:
adr x0,.L0B
ret
.Lm:
mov x0,#0
ret
SYM_END w20_s4_get_pp3_ptr
.L0B:
br x29
.macro Vq is_last,sm0,sm1,sm2
.long .L4t\is_last\()_\sm0\()_\sm1\()_\sm2 - .L4r
.endm
.macro Vw a,b,c
.irp sm0,0,1,2,3,4,5,6,7
Vq \a,\sm0,\c,\b
.endr
.endm
.macro Vv a,b
.irp sm1,0,1,2,3,4,5,6,7
Vw \a,\b,\sm1
.endr
.endm
.L4r:
.irp is_last,0,1
.irp sm2,0,1,2,3,4,5,6,7
Vv \is_last,\sm2
.endr
.endr
.macro Vr is_last,sm0
.long .L4s\is_last\()_\sm0 - .L4p
.endm
.L4p:
.irp is_last,0,1
.irp sm0,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63
Vr \is_last,\sm0
.endr
.endr
.irp is_last,0,1
.irp sm0,0,1,2,3,4,5,6,7
Vs \is_last,\sm0
.endr
.endr
.irp is_last,0,1
.irp sm0,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63
Vp \is_last,\sm0
.endr
.endr
.p2align 4
QX w20_s4_wheel_init_p2
cbz x0,.L0H
cbz x1,.L0H
cbz x2,.L0H
cbz x3,.L0H
mov x4,#0
.L4q:
lsl x5,x4,#6
a 6,0,5
lsl x7,x4,#4
a 8,3,7
.irp c,0,1,2,3
ldr w9,[x8,#(4*\c)]
ZM 10,0,9,6
Qc 11,1,9
stp x10,x11,[x6,#(16*\c)]
.endr
add x4,x4,#1
cmp x4,x2
b.lo .L4q
.L0H:
ret
SYM_END w20_s4_wheel_init_p2
.p2align 4
QX w20_s4_l2loop_pp3_batch_2z16
cbz x2,.L0G
cbz x0,.L0G
cbz x1,.L0G
stp x29,x30,[sp,#-128]!
Qn 19,20,16
Qn 21,22,32
Qn 23,24,48
Qn 25,26,64
Qn 27,28,80
Qn 1,2,96
mov x20,x0
ldp w8,w9,[x20,#64]
ldr x12,[x20,#144]
ldr w22,[x20,#72]
Zi 26,27,20,152
lsl x23,x27,#1
a 13,27,23
mov x30,#8
.L0I:
ldr x1,[sp,#96]
ldr x21,[x1,#0]
cbz x21,.L0D
Zi 19,16,1,8
Zi 14,15,1,24
Zi 10,11,1,40
Zi 24,25,1,56
Zi 17,28,1,72
ldr x6,[x20,#168]
asr x1,x10,#32
ZR 11,6,1,11
asr x2,x11,#32
Zi 6,7,20,176
Z5 24,1,6,24
Z5 25,1,7,25
Z5 24,2,26,24
Z5 25,2,27,25
adr x29,.Lw20s4_l2_next
ZH 16,19,16
b.pl .Lw20s4_l2_loop
cmp x14,#0
b.ge .L0D
mov x0,#0
.Lw20s4_l2_ff_loop:
subs x21,x21,#1
b.eq .Le
add x0,x0,#1
ZH 16,16,14
b.pl .L0F
adds x14,x14,x15
b.mi .Lw20s4_l2_ff_loop
.Lw20s4_l2_ff_end:
b .L0D
.L0F:
a 14,14,15
uxtw x1,w10
uxtw x2,w8
Z5 1,0,2,1
mov w10,w1
lsr x2,x1,#32
B 3,0,2
uxtw x1,w11
uxtw x4,w9
Z5 1,3,4,1
uxtw x4,w22
Z5 1,2,4,1
mov w11,w1
lsr x3,x1,#32
Zi 4,5,20,80
Z5 24,0,4,24
Z5 25,0,5,25
Zi 4,5,20,176
Z5 24,2,4,24
Z5 25,2,5,25
Z5 24,3,26,24
Z5 25,3,27,25
mov x6,#6
Zx 4,2,6
ZR 2,4,6,2
Zx 4,3,6
ZR 3,4,6,3
Zx 4,0,6
ZR 0,4,6,0
add x0,x0,#12
B 0,0,2
B 0,0,3
Zx 4,0,6
ZR 0,4,6,0
cbz x0,1f
0: ldp x17,x28,[x17,#0]
subs x0,x0,#1
b.ne 0b
1: cbz x3,2f
0: ldp x17,x28,[x17,#16]
subs x3,x3,#1
b.ne 0b
2: cbz x2,.Lw20s4_l2_loop
0: ldp x17,x28,[x17,#32]
subs x2,x2,#1
b.ne 0b
b .Lw20s4_l2_loop
.p2align 4
.Lw20s4_l2_next:
subs x21,x21,#1
b.eq .Le
adds w10,w10,w8
b.cs .Lw20s4_l2_c1
adds w11,w11,w9
b.cs .Lw20s4_l2_c01
Zi 17,28,17,0
Zi 2,3,20,80
a 24,24,2
a 25,25,3
ZH 16,16,14
a 14,14,15
b.mi .Le
.Lw20s4_l2_step_leaf0_end:
.Lw20s4_l2_loop:
lsr x3,x16,#33
ldrb w3,[x20,x3]
extr w3,w3,w11,#30
extr w3,w3,w10,#30
Qc 19,12,3
Qc 0,28,3
br x0
.Lw20s4_l2_loop_end:
.Lw20s4_l2_c01:
Zi 17,28,17,16
Zi 2,3,20,96
.macro J0
a 24,24,2
a 25,25,3
ZH 16,16,14
a 14,14,15
b.pl .Lw20s4_l2_loop
.endm
J0
.Lw20s4_l2_c01_end:
b .Le
.Lw20s4_l2_c1:
adds w11,w11,w22
b.cs .Lw20s4_l2_c11
Zi 17,28,17,32
Zi 2,3,20,112
J0
.Lw20s4_l2_c1_end:
b .Le
.Lw20s4_l2_c11:
Zi 17,28,17,48
Zi 2,3,20,128
J0
.Lw20s4_l2_c11_end:
.Le:
.L0D:
Qd 1,2,96
add x1,x1,#96
subs x2,x2,#1
Qn 1,2,96
b.ne .L0I
Qd 27,28,80
Qd 25,26,64
Qd 23,24,48
Qd 21,22,32
Qd 19,20,16
ldp x29,x30,[sp],#128
.L0G:
ret
SYM_END w20_s4_l2loop_pp3_batch_2z16
