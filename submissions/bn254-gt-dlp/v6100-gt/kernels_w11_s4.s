.macro l a,b,c
lsl w\a,w\b,w\c
.endm
.macro QS a,b,c,d
stp w\a,w\b,[x\c,#\d]
.endm
.macro V6 a,b,c
ldp x\a,x\b,[sp],#\c
.endm
.macro Zn
ldrsw x5,[x4,x3,lsl #2]
a 0,4,5
ret
.endm
.macro Zm
E 15,17
A 16,29
Qg 14
Vw
.endm
.macro Q8 a,b,c
F \a,\b
F \c,\b
.endm
.macro Vt a,b,c
h \a,19,\b,25
h \c,\a,\b,26
.endm
.macro ZH a,b,c
QY \a,.L9
Zg 8,\b
eor x9,\c,x8
T 9,8
.endm
.macro ZI a,b,c
Vu \a,2,\b,3
Vk \b,3,6
c \b,\a,0,\c
.endm
.macro Qn
q 30,0,2
ldr x4,[x5]
Qq 4,0
.endm
.macro QZ
ldr x4,[x5,x27]
Qq 4,0
.endm
.macro Q_
Q3 2,2,26
q 30,0,2
.endm
.macro Qo
ldr x4,[x5,x23]
Qq 4,0
.endm
.macro Q3 a,b,c
add x\a,x\b,x\c
.endm
.macro QE a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro q a,b,c
ldadd x\a,x\b,[x\c]
.endm
.macro Qz a,b,c
str x\a,[x\b],#\c
.endm
.macro Zt a,b,c,d
umaddl x\a,w\b,w\c,x\d
.endm
.macro Qj a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro M a,b,c
sub x\a,x\b,x\c
.endm
.macro Qq a,b
str x\a,[x\b]
.endm
.macro QQ a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.arch armv8.7-a+ls64
.text
.macro a a,b,c
Q3 \a,\b,\c
.endm
.macro u a,b,c
subs x\a,x\b,x\c
.endm
.macro Zf a,b,c
umulh x\a,x\b,x\c
.endm
.macro I a,b,p,o
ldp x\a,x\b,[x\p,#\o]
.endm
.macro QO a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro P a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro m a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro Zh a,b,c,s
extr x\a,x\b,x\c,#\s
.endm
.macro Qc a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro k a,b,c
udiv x\a,x\b,x\c
.endm
.macro O a,b,c
QE \a,\b,\c
.endm
.macro E a,b
mov x\a,x\b
.endm
.macro D a,b
add x\a,x\a,#\b
.endm
.macro Q a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro Vv a,b
ldr x\a,[sp,#\b]
.endm
.macro N a,b
mov w\a,#\b
.endm
.macro e a,b
mov w\a,w\b
.endm
.macro B a,b
cmp x\a,#\b
.endm
.macro R a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro Vh a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro G a,b
cmp x\a,x\b
.endm
.macro A a,b
Q3 \a,\a,\b
.endm
.macro Qe a,b,c
madd x\a,x\b,x\c,x\a
.endm
.macro Vu a,b,c,d
ldr x\a,[x\b,x\c,lsl #\d]
.endm
.macro d a,b,c,d
ldpsw x\a,x\b,[x\c,#\d]
.endm
.macro Qd a,b
D \a,3
Qz \a,\b,8
.endm
.macro V a,b
cmp w\a,#\b
.endm
.macro T a,b
sub x\a,x\a,x\b
.endm
.macro c a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro X a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro H a,b
mov x\a,#\b
.endm
.macro U a,b
subs x\a,x\a,#\b
.endm
.macro C a
b.ne \a
.endm
.macro h a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro QM
subs x17,x11,x13
ccmp x10,x8,#6,le
.endm
.macro y a,b
sub x\a,x\a,#\b
.endm
.macro t a
b.eq \a
.endm
.macro Y a,b,c
sub x\a,x\b,#\c
.endm
.macro K a,b,c,d
E \a,\b
E \c,\d
.endm
.macro F a,b
cbz x\a,\b
.endm
.macro Vk a,b,c
Vh \a,\b,\a,\c
.endm
.macro J a
b.lt \a
.endm
.macro Vr a,b
add w\a,w\a,#\b
.endm
.macro i a,b,c
mul x\a,x\b,x\c
.endm
.macro Z a,b
lsr x\a,x\a,#\b
.endm
.macro ZR
O 25,26,64
O 23,24,48
O 21,22,32
O 19,20,16
.endm
.macro V9 a,b,c
str x\a,[x\b,#\c]
.endm
.macro w a,b,c
umulh x\a,x\b,x\c
.endm
.macro g a,b
u \a,\a,\b
.endm
.macro Qk a,b
Q3 \a,\b,\a
.endm
.macro V2 a,b,c
add x\a,x\b,#\c
.endm
.macro z a,b
adds x\a,x\a,x\b
.endm
.macro Z3
stp w10,w14,[x23],#8
M 17,14,10
A 24,17
U 22,1
.endm
.macro Vw
adds x17,x15,x16
ccmp x14,x9,#0,le
.endm
.macro Qm a,b,c
Q3 \a,\b,\c
.endm
.macro Vf a,b
ldrb w\a,[x\b,x\a]
.endm
.macro Vq a,b,c
Vh \a,\a,\b,\c
.endm
.macro QA a,b,c
lsr x\a,x\b,#\c
.endm
.macro Z4
N 0,1
N 1,0
stp w0,w1,[x23],#8
y 24,1
U 22,1
.endm
.macro ZT
Q 19,20,16
Q 21,22,32
Q 23,24,48
Q 25,26,64
.endm
.macro o a,b,c
orr x\a,x\b,x\c
.endm
.macro ZV
T 6,22
D 6,1
X 2,30,8
X 3,30,24
R 4,5,30,32
h 25,20,6,2
h 17,5,6,4
h 26,17,6,3
.endm
.macro j a,b,c
ldr w\a,[x\b,#\c]
.endm
.macro ZW
A 10,17
Z 10,1
m 17,10,10,11
cmp x17,x10,lsl #1
ccmp x10,x27,#2,ls
.endm
.macro ZG a,b
u \a,\b,\a
.endm
.macro QY a,b
cbnz x\a,\b
.endm
.macro Vd a,b,c
m \a,\b,\c,\a
.endm
.macro Vc
E 11,17
T 13,29
y 10,1
.endm
.macro QC a,b,c
asr x\a,x\b,#\c
.endm
.macro Z5
ld64b x0,[x11]
Qz 21,0,8
D 21,3
Qz 21,1,8
Qd 21,2
Qd 21,3
Qd 21,4
Qd 21,5
Qd 21,6
Qd 21,7
D 21,3
st64b x0,[x11]
D 11,64
.endm
.macro r a,b
cmp w\a,w\b
.endm
.macro n a,b,c
ldrb w\a,[x\b,#\c]
.endm
.macro Zi a,b
ldr x\a,[x\b]
.endm
.macro Z8 a,b,c
csel w\a,w\b,w\c,eq
.endm
.macro Q2 a,b
staddb w\a,[x\b]
.endm
.macro Qp a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro ZL a,b,c
Zh \a,\b,\a,\c
.endm
.macro ZX
Zi 14,11
Qz 21,14,8
Qz 14,11,8
D 21,3
.endm
.macro ZA a,b,c
str w\a,[x\b,#\c]
.endm
.macro ZY
Vf 11,2
Vf 12,3
Vk 10,6,11
Vq 10,11,14
Vq 10,12,17
.endm
.macro p a
b.gt \a
.endm
.macro W
ret
.endm
.macro Z2 a,b,c
strb w\a,[x\b,w\c,uxtw]
.endm
.macro QP a
b.hi \a
.endm
.macro x a
b.ge \a
.endm
.macro Q4 a,b
mul x\a,x\b,x\a
.endm
.macro V0 a,b,c
sub w\a,w\b,#\c
.endm
.macro s a,b
cbz w\a,\b
.endm
.macro Z_
Vt 11,13,14
B 14,0
.endm
.macro ZM a,b
i \a,\b,\b
.endm
.macro Za
O 27,28,80
ZR
V6 29,30,96
.endm
.macro Z9 a
b.hs \a
.endm
.macro Qy a
b.lo \a
.endm
.macro L a
b.le \a
.endm
.macro Zb
K 14,10,15,11
Qm 16,13,29
b .LE
.endm
.macro ZN a,b
o \a,\a,\b
.endm
.macro Zc
K 14,10,15,11
E 16,13
T 13,29
.endm
.macro Vs a
b.ls \a
.endm
.macro f a,b,c
add w\a,w\b,w\c
.endm
.macro ZU a,b
M \a,\b,\a
.endm
.macro Z6 a,b
lsl x\a,x\a,x\b
.endm
.macro Zd
z 13,29
ccmp x10,x9,#0,lt
.endm
.macro v a,b,c
lsl x\a,x\b,#\c
.endm
.macro Ze a
e \a,zr
.endm
.macro ZO a
Q 22,21,\a
.endm
.macro S a
G 10,\a
.endm
.macro Qg a
D \a,1
.endm
.macro Zg a,b
QC \a,\b,63
.endm
.macro QN
A 27,28
.endm
.p2align 4
.globl w15_s4_q2_ellipse_scan
w15_s4_q2_ellipse_scan:
Q8 0,.L08,1
Qp 29,30,-96
ZT
Q 27,28,80
E 30,0
R 19,2,0,0
R 20,3,0,16
R 4,5,0,32
R 6,7,0,48
X 21,0,64
B 19,0
L .Li
B 5,0
J .Li
G 6,7
p .Li
F 21,.Li
M 22,7,6
Qg 22
K 23,1,24,22
v 29,19,1
o 8,19,5
Z 8,20
ZH 8,20,x20
Z 9,21
ZH 9,2,x2
Zg 8,4
eor x10,x4,x8
T 10,8
ZN 9,10
Z 9,28
ZH 9,3,x3
Z 9,35
QY 9,.L9
V2 8,6,512
V2 9,7,512
ZN 8,9
B 8,1024
QP .L9
v 25,19,2
ZM 8,20
Vd 8,25,5
i 9,2,20
lsl x9,x9,#1
Vd 9,25,4
ZM 10,2
Vd 10,25,3
y 6,1
h 11,8,6,9
P 11,11,6,10
v 13,8,1
h 12,13,6,9
A 12,8
v 14,29,32
h 17,20,6,2
T 14,17
Y 26,29,1
H 27,0x7fffffff
H 15,0
H 25,0
.p2align 4
.L0c:
ldp w8,w9,[x21],#8
z 11,12
A 12,13
T 14,20
J .L0b
adds x17,x15,x25
Qj 17,17,15,gt
k 10,11,17
ZW
QP .L5O
.LD:
M 25,10,15
E 15,10
Qm 16,14,15
M 10,14,15
A 10,26
k 16,16,29
k 10,10,29
r 10,8
csel w10,w8,w10,lt
r 16,9
csel w16,w9,w16,gt
subs w17,w16,w10
J .L0b
stp w10,w16,[x23],#8
add x24,x24,w17,uxtw
U 22,1
C .L0c
b .L5
.L0b:
Z4
C .L0c
b .L5
.L5O:
F 11,.L5R
F 10,.L5N
S 27
Vs .L5P
.L5N:
clz x17,x11
H 10,64
ZU 17,10
Z 17,1
H 10,1
Z6 10,17
.L5P:
k 17,11,10
ZW
Vs .LD
.L5Q:
k 17,11,10
Qk 17,10
Z 17,1
G 17,10
Z9 .LD
E 10,17
b .L5Q
.L5R:
H 10,0
b .LD
.L9:
h 25,20,6,2
h 8,5,6,4
h 26,8,6,3
h 27,5,6,8
A 27,5
v 28,5,1
.LC:
ldpsw x8,x9,[x21],#8
G 8,9
p .LB
neg x10,x25
sdiv x10,x10,x29
S 8
Qj 10,8,10,lt
S 9
Qj 10,9,10,gt
Vt 11,10,12
B 12,0
L .L0a
S 8
L .L09
Y 13,10,1
Z_
p .L09
K 10,13,12,14
b .L0a
.L09:
S 9
x .LB
V2 13,10,1
Z_
p .LB
K 10,13,12,14
.L0a:
K 11,12,14,10
E 15,12
h 13,29,10,25
Qm 16,13,19
T 13,19
QM
L .L5L
.L5K:
Vc
QM
p .L5K
.L5L:
Vw
x .L5J
.L5M:
Zm
J .L5M
.L5J:
Z3
t .L5
.p2align 4
.L0g:
ldpsw x8,x9,[x21],#8
S 8
ccmp x9,x14,#8,ge
J .L60
Qe 11,20,10
z 11,27
A 13,20
p .L5Z
QM
L .L0d
.L5S:
Vc
QM
p .L5S
.L0d:
Qe 15,20,14
z 15,27
A 16,20
QN
p .LF
.LE:
Vw
x .L0e
.L5T:
Zm
J .L5T
.L0e:
Z3
C .L0g
b .L5
.LF:
T 16,29
g 15,16
y 14,1
p .LF
Z3
C .L0g
b .L5
.L5Z:
z 13,29
x .L5U
S 9
x .L7
.L5Y:
z 11,13
Qg 10
L .L5V
Zd
J .L5Y
b .L7
.L5V:
G 14,10
x .L0d
QN
Zb
.L5U:
g 13,29
L .L7
.L5X:
S 8
L .L7
g 11,13
y 10,1
L .L5W
g 13,29
p .L5X
b .L7
.L5W:
QN
Zc
.L0f:
QM
L .L0e
Vc
b .L0f
.L60:
G 8,9
p .L7
X 6,30,56
ZV
Qe 11,20,10
A 11,27
A 13,20
Qe 15,20,14
A 15,27
A 16,20
QN
S 8
J .L63
S 9
p .L66
.L61:
B 11,0
p .L6b
QM
L .LG
.L65:
Vc
QM
p .L65
b .LG
.L63:
E 10,8
Vt 17,10,11
h 13,29,10,25
T 13,19
b .L61
.L66:
y 21,8
b .LC
.L6b:
z 13,29
x .L67
S 9
x .La
.L6a:
z 11,13
Qg 10
L .LG
Zd
J .L6a
b .La
.L67:
g 13,29
L .La
.L69:
S 8
L .La
g 11,13
y 10,1
L .L68
g 13,29
p .L69
b .La
.L68:
Zc
b .L0f
.LG:
G 14,10
J .L6c
G 14,9
p .L64
.L62:
B 15,0
p .LF
b .LE
.L6c:
Zb
.L64:
E 14,9
Vt 17,14,15
h 16,29,14,25
A 16,19
b .L62
.L7:
QN
.La:
QN
Z4
t .L5
X 6,30,56
ZV
b .LC
.LB:
Z4
t .L5
A 25,20
A 26,27
QN
b .LC
.L5:
E 0,24
Za
W
.Li:
Za
.L08:
H 0,-1
W
.p2align 4
w18_wheel_pm_row_asm:
H 9,9
.L6e:
n 10,1,0
n 11,4,0
n 12,5,0
ZY
n 13,1,1
n 14,4,1
n 15,5,1
Vf 14,2
Vf 15,3
Vk 13,6,11
Vq 13,14,14
Vq 13,15,17
c 10,13,0,0
n 10,1,2
n 11,4,2
n 12,5,2
ZY
V9 10,0,16
D 0,24
D 1,3
D 4,3
D 5,3
U 9,1
C .L6e
W
.p2align 4
w18_wheel_emit_row_asm:
ldp w5,w6,[x4,#0]
ldp w7,w8,[x4,#8]
H 9,27
.L6d:
ldr w10,[x1],#4
and x11,x10,#0xff
ubfx x12,x10,#8,#8
ubfx x13,x10,#16,#8
QA 14,10,24
Qk 11,5
Qk 12,6
Qk 13,7
Qk 14,8
ZI 15,11,0
Vu 16,2,12,3
Vk 12,3,6
c 12,16,0,16
ZI 15,13,32
ZI 16,14,48
D 0,64
U 9,1
C .L6d
W
build_f3_3_add18:
N 10,3641
Ze 8
Ze 9
mul w11,w0,w10
lsr w10,w11,#15
lsl w12,w10,#3
add w11,w12,w11,lsr #15
sub w12,w0,w11
N 11,171
mul w11,w12,w11
lsr w11,w11,#9
sub w13,w11,w11,lsl #2
f 12,13,12
V 12,2
csinc w13,wzr,w12,eq
V 13,2
csinc w14,wzr,w13,eq
.L4J:
V 8,3
t .L4M
f 15,8,10
e 17,11
V0 16,15,3
V 15,2
csel w15,w16,w15,hi
N 16,3
add w15,w15,w15,lsl #3
s 16,.L4L
.L4K:
V0 0,17,3
V 17,2
add w2,w9,#1
csel w0,w0,w17,hi
V0 16,16,1
Vr 17,1
add w0,w0,w0,lsl #1
f 0,0,15
f 3,0,13
Z2 3,1,2
add w2,w9,#2
f 3,0,12
Z2 3,1,9
f 0,0,14
Z2 0,1,2
Vr 9,3
cbnz w16,.L4K
.L4L:
Vr 8,1
b .L4J
.L4M:
W
.L5G:
add_rad_half18:
str x30,[sp,#-96]!
O 10,9,112
r 1,2
ldr w8,[sp,#104]
Q 28,27,16
Q 26,25,32
ldr w11,[x10]
ldr w12,[x9]
Q 24,23,48
ZO 64
Q 20,19,80
str x9,[sp,#8]
Z9 .L07
N 15,120
e 14,2
Vv 13,96
Zt 15,1,15,0
sub x14,x14,w1,uxtw
N 16,1073741823
N 17,4
N 0,1
N 21,-1
.L5C:
Zi 20,15
ZG 20,3
b.mi .L07
Zf 20,20,4
Qg 20
clz x22,x20
Z6 20,22
ZL 20,22,53
R 23,22,15,8
Qc 20,5,20
A 22,16
Qm 28,20,22
M 27,23,20
lsr w24,w28,#30
QA 22,28,32
QA 23,27,32
V 24,0
cinc w20,w22,ne
r 20,23
J .L5D
sub w24,w17,w27,lsr #30
sub w25,w17,w28,lsr #30
j 26,15,116
s 12,.LA
tbnz w26,#1,.L5E
l 20,21,24
l 30,21,25
r 23,22
bic w1,w20,w30
orn w20,w20,w30
and w1,w1,w12
and w12,w20,w12
csel w1,wzr,w1,lt
csel w12,w12,w1,gt
b .LA
.L5E:
j 20,15,80
j 30,15,88
r 20,23
C .L5y
r 24,30
C .L05
j 1,15,84
e 30,24
r 1,22
C .L05
j 1,15,92
e 30,24
r 25,1
t .LA
.L05:
l 1,21,24
l 20,21,30
eon w30,w20,w1
b .L5z
.L5y:
l 1,21,24
l 30,21,30
V0 20,20,1
r 20,23
bic w1,w1,w30
Z8 30,1,zr
.L5z:
j 1,15,92
j 20,15,84
l 2,21,25
l 1,21,1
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
l 1,0,24
lsr w2,w28,#30
QC 30,27,32
QS 23,22,15,80
V 9,0
l 9,0,25
QS 24,25,15,88
Z8 28,zr,1
V 2,0
orr w1,w26,#0x2
csel w27,w9,wzr,ne
ZA 1,15,116
tbnz w26,#0,.L5B
.L5A:
N 9,37856
N 1,43691
movk w9,#4,lsl #16
movk w1,#43690,lsl #16
Qk 9,30
R 2,19,15,24
Q4 1,9
Qe 2,30,6
Qe 19,30,7
Z 1,33
sub w1,w1,w1,lsl #2
c 30,2,15,40
A 2,6
f 9,1,9
j 1,15,96
c 19,2,15,56
V 9,2
A 19,7
csinc w2,wzr,w9,eq
V9 19,15,72
QS 9,2,15,100
f 9,1,9
f 1,1,2
QS 9,1,15,108
orr w9,w26,#0x3
ZA 9,15,116
b .L06
.L5B:
X 20,15,40
G 30,20
t .L06
Y 9,20,1
G 30,9
C .L5A
R 9,1,15,48
N 26,2
ldp w20,w19,[x15,#96]
M 2,1,7
c 9,1,15,64
T 9,6
V0 1,19,1
V 19,0
V9 2,15,56
j 2,15,108
Z8 1,26,1
c 30,9,15,40
QS 1,19,15,100
f 1,20,1
QS 1,2,15,108
.L06:
N 9,24
orr w1,w28,w27
Zt 9,8,9,13
Vr 8,1
orr w11,w1,w11
stp w23,w22,[x9]
QS 24,25,9,8
V9 15,9,16
.L5D:
U 14,1
D 15,120
C .L5C
.L07:
e 0,8
Vv 8,8
str w11,[x10]
O 20,19,80
O 22,21,64
str w12,[x8]
O 24,23,48
O 26,25,32
O 28,27,16
ldr x30,[sp],#96
W
.L5I:
.align 4
.globl w18_s4_upper_loop_v7_batch
w18_s4_upper_loop_v7_batch:
F 1,.L0x
Qp 29,30,-80
ZT
K 25,0,26,1
E 1,2
E 2,3
E 29,3
.L0w:
X 4,25,0
F 4,.Ld
R 3,5,25,8
R 6,7,25,24
R 8,9,25,40
R 10,11,25,56
X 12,25,80
M 23,11,10
Vd 10,4,12
neg x4,x4
B 8,0
J .L3
B 6,0
J .L3
B 7,0
x .Lk
F 8,.L3
QC 14,7,30
cmn x14,#1
J .L3
QA 14,8,31
QY 14,.L3
sub x13,x8,x7,lsl #1
QA 14,13,31
QY 14,.L3
i 13,13,13
w 15,8,6
QY 15,.Lk
i 16,8,6
QA 15,16,61
QY 15,.Lk
cmp x13,x16,lsl #3
QP .L3
.Lk:
ZG 6,5
b.pl .L0v
B 7,0
x .Ld
.L6f:
.L_w18s4_u_ff:
adds x4,x4,#1
b.eq .L0C
u 6,6,7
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
Zf 13,6,9
clz x14,x13
lsl x13,x13,x14
Zh 13,14,13,53
Qc 13,1,13
m 16,4,12,10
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
u 6,6,7
a 7,7,8
b.pl .L_w18s4_u_loop
.L6j:
.L_w18s4_u_step_end:
b .Ld
.L3:
ZG 6,5
b .L0y
.Ll:
adds x4,x4,#1
t .Ld
g 6,7
A 7,8
.L0y:
b.mi .L0z
G 6,5
Qj 30,5,6,gt
w 13,30,9
clz x14,x13
Z6 13,14
ZL 13,14,53
Qc 13,1,13
m 16,4,12,10
Qm 11,16,23
M 14,16,13
QC 14,14,32
Qm 15,11,13
QC 15,15,32
G 14,15
p .Ll
stp w4,w14,[x2],#24
ZA 15,2,-16
V9 30,2,-8
b .Ll
.L0z:
B 7,0
J .Ll
.L0C:
.Ld:
D 25,120
U 26,1
C .L0w
M 0,2,29
H 4,24
k 0,0,4
ZR
V6 29,30,80
W
.L0x:
H 0,0
W
.align 4
.globl w18_s4_b1_apply_ls64
w18_s4_b1_apply_ls64:
Q8 0,.L6,1
g 1,0
Vs .L6
Z 1,3
b .LH
.align 4
.globl w18_s4_owner_drain
w18_s4_owner_drain:
F 0,.L6
.LH:
F 1,.L6
E 9,0
e 10,2
E 12,1
QA 11,12,9
F 11,.L0r
.L0p:
.rept 64
ld64b x0,[x9]
add x9,x9,#64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
staddb w10,[\r]
.endr
.endr
U 11,1
C .L0p
.L0r:
ubfx x11,x12,#3,#6
F 11,.L0s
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
U 11,1
C .L0q
.L0s:
and x11,x12,#7
F 11,.L6
.L0t:
ldr x0,[x9],#8
Q2 10,0
U 11,1
C .L0t
.L6:
W
.align 4
.globl w18_s4_b1_apply_mb8_ls64
w18_s4_b1_apply_mb8_ls64:
Q8 0,.Lj,1
V 2,7
QP .Lj
Qp 29,30,-48
Q 19,20,16
Q 21,22,32
K 19,0,20,1
e 21,2
e 22,3
H 13,0
.L0u:
tst w21,w13
C .Lc
Vu 0,19,13,3
Vu 1,20,13,3
Q8 0,.Lc,1
g 1,0
Vs .Lc
Z 1,3
e 2,22
bl .LH
.Lc:
Qg 13
B 13,8
Qy .L0u
O 21,22,32
O 19,20,16
V6 29,30,48
.Lj:
W
.align 4
.globl w18_s4_b1_build_mb8_row_ls64
w18_s4_b1_build_mb8_row_ls64:
Q8 0,.Lb,2
F 4,.Lb
G 1,2
Z9 .Lb
Qp 19,20,-32
Q 21,22,16
K 19,0,9,1
K 20,2,21,3
E 22,4
.L0m:
M 10,20,9
G 22,10
Qj 10,22,10,lo
T 22,10
Vh 11,19,9,3
A 9,10
G 9,20
csel x9,xzr,x9,eq
and x12,x11,#63
F 12,.L0h
H 13,64
ZU 12,13
Z 12,3
S 12
Qj 12,10,12,lo
T 10,12
.L0j:
ZX
U 12,1
C .L0j
.L0h:
B 10,16
Qy .L0i
QA 12,10,4
and x10,x10,#15
Vh 13,11,12,7
.L0k:
Z5
Z5
G 11,13
Qy .L0k
.L0i:
B 10,8
Qy .L0n
y 10,8
Z5
.L0n:
F 10,.L0l
.L0o:
ZX
U 10,1
C .L0o
.L0l:
QY 22,.L0m
O 21,22,16
V6 19,20,32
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
.macro Z1 a,b,c
.if \c == 0
.elseif \c == 1
add x2,\a,x24
q 30,0,2
ldr x4,[x25,\b]
Qq 4,0
.elseif \c == 2
add x2,\a,x24
Q_
add x5,\b,x25
QZ
.elseif \c == 3
add x2,\a,x24
add x5,\b,x25
Qn
Q_
QZ
.elseif \c == 4
add x2,\a,x24
QQ 2,2,26,1
q 30,0,2
add x5,\b,x25
Qo
.elseif \c == 5
add x2,\a,x24
add x5,\b,x25
Qn
QQ 2,2,26,1
q 30,0,2
Qo
.elseif \c == 6
add x2,\a,x24
add x5,\b,x25
Q_
QZ
Q_
Qo
.else
add x2,\a,x24
add x5,\b,x25
Qn
Q_
QZ
Q_
Qo
.endif
.endm
.macro Zx a,b,c
.if \c != 0
add x2,\a,x24
add x5,\b,x25
.if (\c & 1) != 0
Qn
.endif
.if (\c & 2) != 0
Q3 0,2,26
q 30,0,0
QZ
.endif
.if (\c & 4) != 0
QQ 0,2,26,1
q 30,0,0
Qo
.endif
.if (\c & 8) != 0
Q3 0,2,26
QQ 0,0,26,1
q 30,0,0
ldr x4,[x5,x13]
Qq 4,0
.endif
.if (\c & 48) != 0
QQ 2,2,26,2
QQ 5,5,27,2
.if (\c & 16) != 0
Qn
.endif
.if (\c & 32) != 0
Q3 0,2,26
q 30,0,0
QZ
.endif
.endif
.endif
.endm
.macro ZP a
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
Z1 x2,x5,\sm0
Z1 x6,x7,\sm1
Z1 x1,x3,\sm2
ZP \is_last
.endm
.macro Zw a,b,c
.irp sm2,0,1,2,3,4,5,6,7
Vo \a,\b,\c,\sm2
.endr
.endm
.macro Zv a,b
.irp sm1,0,1,2,3,4,5,6,7
Zw \a,\b,\sm1
.endr
.endm
.macro Vp is_last,sm0
.L4s\is_last\()_\sm0:
R 2,5,19,16
Zx x2,x5,\sm0
ZP \is_last
.endm
.p2align 4
QX w20_s4_get_pp3_ptr
B 2,1
QP .Lm
B 0,2
t .L0K
F 0,.L0J
B 0,1
C .Lm
B 1,63
QP .Lm
orr x3,x1,x2,lsl #6
adr x4,.L4p
Zn
.L0J:
B 1,511
QP .Lm
orr x3,x1,x2,lsl #9
adr x4,.L4r
Zn
.L0K:
adr x0,.L0B
ret
.Lm:
H 0,0
ret
SYM_END w20_s4_get_pp3_ptr
.L0B:
br x29
.macro Zr is_last,sm0,sm1,sm2
.long .L4t\is_last\()_\sm0\()_\sm1\()_\sm2 - .L4r
.endm
.macro Zz a,b,c
.irp sm0,0,1,2,3,4,5,6,7
Zr \a,\sm0,\c,\b
.endr
.endm
.macro Zy a,b
.irp sm1,0,1,2,3,4,5,6,7
Zz \a,\b,\sm1
.endr
.endm
.L4r:
.irp is_last,0,1
.irp sm2,0,1,2,3,4,5,6,7
Zy \is_last,\sm2
.endr
.endr
.macro Zs is_last,sm0
.long .L4s\is_last\()_\sm0 - .L4p
.endm
.L4p:
.irp is_last,0,1
.irp sm0,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63
Zs \is_last,\sm0
.endr
.endr
.irp is_last,0,1
.irp sm0,0,1,2,3,4,5,6,7
Zv \is_last,\sm0
.endr
.endr
.irp is_last,0,1
.irp sm0,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63
Vp \is_last,\sm0
.endr
.endr
.p2align 4
QX w20_s4_wheel_init_p2
Q8 0,.L0H,1
Q8 2,.L0H,3
H 4,0
.L4q:
v 5,4,6
a 6,0,5
v 7,4,4
a 8,3,7
.irp c,0,1,2,3
ldr w9,[x8,#(4*\c)]
QQ 10,0,9,6
Qc 11,1,9
stp x10,x11,[x6,#(16*\c)]
.endr
V2 4,4,1
G 4,2
Qy .L4q
.L0H:
ret
SYM_END w20_s4_wheel_init_p2
.p2align 4
QX w20_s4_l2loop_pp3_batch_2z16
Q8 2,.L0G,0
F 1,.L0G
Qp 29,30,-128
QO 19,20,16
QO 21,22,32
QO 23,24,48
QO 25,26,64
QO 27,28,80
QO 1,2,96
E 20,0
ldp w8,w9,[x20,#64]
X 12,20,144
j 22,20,72
I 26,27,20,152
v 23,27,1
a 13,27,23
H 30,8
.L0I:
Vv 1,96
X 21,1,0
F 21,.L0D
I 19,16,1,8
I 14,15,1,24
I 10,11,1,40
I 24,25,1,56
I 17,28,1,72
X 6,20,168
QC 1,10,32
m 11,6,1,11
QC 2,11,32
I 6,7,20,176
P 24,1,6,24
P 25,1,7,25
P 24,2,26,24
P 25,2,27,25
adr x29,.Lw20s4_l2_next
u 16,19,16
b.pl .Lw20s4_l2_loop
B 14,0
x .L0D
H 0,0
.Lw20s4_l2_ff_loop:
subs x21,x21,#1
b.eq .Le
add x0,x0,#1
u 16,16,14
b.pl .L0F
adds x14,x14,x15
b.mi .Lw20s4_l2_ff_loop
.Lw20s4_l2_ff_end:
b .L0D
.L0F:
a 14,14,15
uxtw x1,w10
uxtw x2,w8
P 1,0,2,1
mov w10,w1
lsr x2,x1,#32
M 3,0,2
uxtw x1,w11
uxtw x4,w9
P 1,3,4,1
uxtw x4,w22
P 1,2,4,1
mov w11,w1
lsr x3,x1,#32
I 4,5,20,80
P 24,0,4,24
P 25,0,5,25
I 4,5,20,176
P 24,2,4,24
P 25,2,5,25
P 24,3,26,24
P 25,3,27,25
mov x6,#6
k 4,2,6
m 2,4,6,2
k 4,3,6
m 3,4,6,3
k 4,0,6
m 0,4,6,0
add x0,x0,#12
M 0,0,2
M 0,0,3
k 4,0,6
m 0,4,6,0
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
I 17,28,17,0
I 2,3,20,80
a 24,24,2
a 25,25,3
u 16,16,14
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
I 17,28,17,16
I 2,3,20,96
.macro J0
a 24,24,2
a 25,25,3
u 16,16,14
a 14,14,15
b.pl .Lw20s4_l2_loop
.endm
J0
.Lw20s4_l2_c01_end:
b .Le
.Lw20s4_l2_c1:
adds w11,w11,w22
b.cs .Lw20s4_l2_c11
I 17,28,17,32
I 2,3,20,112
J0
.Lw20s4_l2_c1_end:
b .Le
.Lw20s4_l2_c11:
I 17,28,17,48
I 2,3,20,128
J0
.Lw20s4_l2_c11_end:
.Le:
.L0D:
QE 1,2,96
V2 1,1,96
subs x2,x2,#1
QO 1,2,96
C .L0I
QE 27,28,80
QE 25,26,64
QE 23,24,48
QE 21,22,32
QE 19,20,16
V6 29,30,128
.L0G:
ret
SYM_END w20_s4_l2loop_pp3_batch_2z16
