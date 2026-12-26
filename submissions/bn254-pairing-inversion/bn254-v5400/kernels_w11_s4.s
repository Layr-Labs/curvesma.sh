.macro MS0
Zh 30,0,2
ldr x4,[x5]
Z4 4,0
.endm
.macro MS1
ldr x4,[x5,x27]
Z4 4,0
.endm
.macro MS2
Zy 2,2,26
Zh 30,0,2
.endm
.macro MS3
ldr x4,[x5,x23]
Z4 4,0
.endm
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
.macro V a,b
Zy \a,\a,\b
.endm
.macro X a,b,c
madd x\a,x\b,x\c,x\a
.endm
.macro l a,b,c,d
ldr x\a,[x\b,x\c,lsl #\d]
.endm
.macro d a,b,c,d
ldpsw x\a,x\b,[x\c,#\d]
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
.macro Qg
subs x17,x11,x13
ccmp x10,x8,#6,le
.endm
.macro z a,b
ldr w\a,[sp,#\b]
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
.macro k a,b,c
lsr x\a,x\b,#\c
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
.macro V2
V 10,17
Zc 10,1
msub x17,x10,x10,x11
cmp x17,x10,lsl #1
ccmp x10,x27,#2,ls
.endm
.macro ZU a,b
subs x\a,x\b,x\a
.endm
.macro n a,b
cbnz x\a,\b
.endm
.macro Qo a,b,c
msub x\a,x\b,x\c,x\a
.endm
.macro QE
A 11,17
m 13,29
Zd 10,1
.endm
.macro QM a,b,c
asr x\a,x\b,#\c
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
.macro ZV a,b,c
ldrb w\a,[x\b,#\c]
.endm
.macro Zz a,b
ldr x\a,[x\b]
.endm
.macro Qp a,b,c
csel w\a,w\b,w\c,eq
.endm
.macro Q2 a,b
staddb w\a,[x\b]
.endm
.macro Qe a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro Q3 a,b,c
extr x\a,x\b,x\a,#\c
.endm
.macro V6
Zz 14,11
ZI 21,14,8
ZI 14,11,8
D 21,3
.endm
.macro ZG a,b,c
str w\a,[x\b,#\c]
.endm
.macro ZW a,b
lsl x\a,x\a,#\b
.endm
.macro V9
Qz 11,2
Qz 12,3
ZT 10,6,11
Z_ 10,11,14
Z_ 10,12,17
.endm
.macro p a
b.gt \a
.endm
.macro W
ret
.endm
.macro QO a,b,c
strb w\a,[x\b,w\c,uxtw]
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
.macro Zs a,b,c
sub w\a,w\b,#\c
.endm
.macro s a,b
cbz w\a,\b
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
.macro Ze a
b.le \a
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
.macro QA a,b
orr x\a,x\a,x\b
.endm
.macro Vh
K 14,10,15,11
A 16,13
m 13,29
.endm
.macro Zg a
b.ls \a
.endm
.macro ZA a,b,c
add w\a,w\b,w\c
.endm
.macro Qj a,b
sub x\a,x\b,x\a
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
.macro Vk
Zr 13,29
ccmp x10,x9,#0,lt
.endm
.macro ZL a,b,c
lsl x\a,x\b,#\c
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
.macro Z2 a
D \a,1
.endm
.macro Zp a,b
QM \a,\b,63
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
MS2
add x5,\b,x25
MS1
.elseif \c == 3
add x2,\a,x24
add x5,\b,x25
MS0
MS2
MS1
.elseif \c == 4
add x2,\a,x24
ZM 2,2,26,1
Zh 30,0,2
add x5,\b,x25
MS3
.elseif \c == 5
add x2,\a,x24
add x5,\b,x25
MS0
ZM 2,2,26,1
Zh 30,0,2
MS3
.elseif \c == 6
add x2,\a,x24
add x5,\b,x25
MS2
MS1
MS2
MS3
.else
add x2,\a,x24
add x5,\b,x25
MS0
MS2
MS1
MS2
MS3
.endif
.endm
.macro Vu a,b,c
.if \c != 0
add x2,\a,x24
add x5,\b,x25
.if (\c & 1) != 0
MS0
.endif
.if (\c & 2) != 0
Zy 0,2,26
Zh 30,0,0
MS1
.endif
.if (\c & 4) != 0
ZM 0,2,26,1
Zh 30,0,0
MS3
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
MS0
.endif
.if (\c & 32) != 0
Zy 0,2,26
Zh 30,0,0
MS1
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
