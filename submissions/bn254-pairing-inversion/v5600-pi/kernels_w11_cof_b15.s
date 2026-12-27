.arch armv8.7-a+ls64
.text
.macro gn a,b,c,d
add x\a,x\b,#\c,lsl #\d
.endm
.macro go a,b
cbz x\a,\b
.endm
.macro gp a,b
st64b x\a,[x\b]
.endm
.macro gq a
b.lt \a
.endm
.macro gr a
b.ne \a
.endm
.macro gu a,b
ldr x\a,[sp,#\b]
.endm
.macro gw a,b,c
str x\a,[x\b,x\c]
.endm
.macro gx a,b
csel x\a,x\b,xzr,gt
.endm
.macro gy a
b.ge \a
.endm
.macro gz a,b,c
ldp x\a,x\b,[x\c]
.endm
.macro gA a,b,c,d
stp x\a,x\b,[x\c],#\d
.endm
.macro gB a,b,c
asr x\a,x\b,x\c
.endm
.macro gC a,b,c
lsl x\a,x\b,x\c
.endm
.macro gD a,b,c
str x\a,[x\b,#\c]
.endm
.macro gE a,b,c
lsr x\a,x\b,x\c
.endm
.macro gF a,b
str x\a,[sp,#\b]
.endm
.macro gG a,b
cbnz x\a,\b
.endm
.macro gH a,b
clz x\a,x\b
.endm
.macro gI a,b,c
eor x\a,x\b,x\c
.endm
.macro gJ a,b,c
sdiv x\a,x\b,x\c
.endm
.macro gK
n 0,16
t
gp 8,16
gp 0,17
I 0,1,16,64
I 2,3,17,64
i 2,3,16,64
i 0,1,17,64
I 0,1,16,80
I 2,3,17,80
i 2,3,16,80
i 0,1,17,80
.endm
.macro gL
K4 1,5,20,21
Kb
K4 6,7,8,9
K4 4,5,10,11
K4 2,3,12,13
K4 0,1,14,15
.endm
.macro gM
gn 6,5,2048,12
U 6,6,24
.endm
.macro gN
gz 0,1,14
M 2,5,1
U 2,2,24
g 2,0,2
M 3,9,2
U 3,3,24
T 3,1,3
gA 3,2,14,96
f 13,13,1
.endm
.macro gO
M 8,5,5
U 8,8,24
M 8,8,6
U 8,8,24
T 8,7,8
.endm
.macro gP
M 9,3,5
h 10,3,5
m 7,7,9
l 8,8,10
M 9,4,6
h 10,4,6
m 7,7,9
l 8,8,10
.endm
.macro gQ
H 25,24,24,1
a 25,25,5
T 25,22,25
.endm
.macro gR
M 7,3,5
h 8,3,5
m 0,0,7
l 1,1,8
M 7,4,6
h 8,4,6
m 0,0,7
l 1,1,8
.endm
.macro gS
C 0,1
a 0,0,26
O 6,0
j 6,0,6,gt
neg x0,x0
O 6,0
j 6,0,6,lt
.endm
.macro gT
n 0,17
G 17,17,128
t
T 8,0,8
T 9,1,9
T 10,2,10
T 11,3,11
.endm
.macro gU
gz 0,1,13
gz 2,3,14
gA 2,3,13,16
gA 0,1,14,16
f 12,12,1
.endm
.macro gV
i 5,6,23,96
i 7,8,23,112
H 16,19,24,7
H 17,19,26,7
gK
.endm
.macro gW
D 13,25
H 14,26,26,1
a 14,14,5
T 14,22,14
AG 12,26,1
.endm
.macro gX
e 0,30,8,0
e 1,30,9,1
e 2,30,10,2
e 3,30,11,3
.endm
.macro gY
A4 20,21,28,64
A4 22,23,28,80
A4 24,25,28,96
.endm
.macro gZ
D 0,27
o 26,27,48
z
ret
.endm
.macro ha
G 14,25,96
H 14,14,26,3
C 13,12
g 13,13,12
.endm
.macro hd
Ak 0,13
Ak 1,14
str x1,[x13]
str x0,[x14]
.endm
.macro he
D 2,26
D 3,27
bl .Lw48_div128_rnd
.endm
.macro hg
M 7,5,5
U 7,7,24
M 7,7,6
U 7,7,24
.endm
.macro hj
G 25,25,1
L 25,12
.endm
.macro hn
G 26,26,1
L 26,12
.endm
.macro ho
gE 0,0,5
gC 4,1,6
.endm
.macro hq
H 16,15,15,1
H 16,24,16,4
C 6,0
.endm
.macro hr
I 5,6,23,96
I 7,8,23,112
L 8,0
.endm
.macro hu
g 6,6,4
O 6,5
j 5,6,5,gt
b .Ls
.endm
.macro hv
gH 4,1
C 5,66
g 5,5,4
L 5,64
.endm
.macro hy
gn 22,21,1,12
Jg 22,22,0x600
.endm
.macro hz
gn 23,21,1,12
Jg 23,23,0x400
.endm
.macro hA
udiv x0,x0,x2
gC 0,0,5
b .Lr
.endm
.macro P a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro A4 a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro Az a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro B1 a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro B a,b,c
smulh x\a,x\b,x\c
.endm
.macro C a,b,c
mul x\a,x\b,x\c
.endm
.macro d a,b,p
ldp x\a,x\b,[x\p],#16
.endm
.macro Jg a,b,i
add x\a,x\b,#\i
.endm
.macro BS a,b,i
sub x\a,x\b,#\i
.endm
.macro As a,p,i
ldr x\a,[x\p,x\i,lsl #3]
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
.macro JD a,p
ldr x\a,[x\p],#8
.endm
.macro Yb a,b
mov x\a,x\b
.endm
.macro Yc a,b,c
subs x\a,x\b,x\c
.endm
.macro Yd a,b,p,o
A4 \a,\b,\p,\o
.endm
.macro Ye a,b,o
Az \a,\b,\o
.endm
.macro Yf a,b,o
B1 \a,\b,\o
.endm
.macro T a,b,i
subs x\a,x\b,#\i
.endm
.macro a a,o
ldr x\a,[sp,#\o]
.endm
.macro O a,e,f
sub x\a,x\a,x\e
add x\e,x\a,x\e,lsl #\f
.endm
.macro j a,e,f,g,i,k
ldr x\a,[x\e,x\f,lsl #\g]
ldr x\i,[x\k,x\f,lsl #\g]
.endm
.macro t a,e,f
Az \a,\e,\f
.endm
.macro z a,e
mov x\a,x\e
.endm
.macro s a,e,f
B1 \a,\e,\f
.endm
.macro Jh a,e
adcs x\a,x\a,x\e
.endm
.macro J5 a,e,f,g
A4 \a,\e,\f,\g
.endm
.macro u a,e
add x\a,x\a,#\e
.endm
.macro JC a,e
subs x\a,x\a,#\e
.endm
.macro q a,e,f,g,i
A4 \a,\e,\a,\f
A4 \g,\i,\g,\f
.endm
.macro G a,e
add x\a,x\a,x\e
.endm
.macro L a,e
ld64b x\a,[x\e]
.endm
.macro v a,e
st64b x\a,[x\e]
.endm
.macro o a,e,f,g
add x\a,x\e,x\f,lsl #\g
.endm
.macro I a,e,f
add x\a,x\e,x\f
.endm
.macro H a,e
cmp x\a,x\e
.endm
.macro Qa
stp x6,x7,[x8],#16
.endm
.macro B5
sbcs x6,x6,x13
sbcs x7,x7,x14
Qa
.endm
.macro m a,e
cbz x\a,\e
.endm
.macro Z a
sub x\a,x\a,#1
.endm
.macro l a,e,f
ldr x\a,[x\e],#\f
.endm
.macro r a,e
mov x\a,#\e
.endm
.macro N a,e
JC \a,1
b.ne \e
.endm
.macro w a,e,f
ldp x\a,x\e,[x\f]
.endm
.macro x a,e,f
sub x\a,x\e,x\f
.endm
.macro Qb
str x6,[x0,x4,lsl #3]
u 4,1
.endm
.macro Am
H 4,3
b.hs .L0
As 6,0,4
adds x6,x6,#1
Qb
.endm
.macro AF a,e,f,g
ldp x\a,x\e,[x\f],#\g
.endm
.macro h a,e
cmp x\a,#\e
.endm
.macro B6
As 6,0,4
JC 6,1
Qb
.endm
.macro Ao
w 6,7,8
AF 13,14,12,16
Jh 6,13
Jh 7,14
Qa
.endm
.macro c a
b.hs \a
.endm
.macro i a
b.lo \a
.endm
.macro U a,e
cbnz x\a,\e
.endm
.macro D a,e,f,g
z \a,\e
z \f,\g
.endm
.macro g a
b.ne \a
.endm
.macro BU a,e
orr x\a,x\a,x\e
.endm
.macro Qc
str x6,[x8],#8
.endm
.macro Ap
sbcs x6,x6,x13
Qc
Z 5
.endm
.macro M
ret
.endm
.macro AG a,e,f
lsr x\a,x\e,#\f
.endm
.macro B8
AF 6,7,9,16
Qa
.endm
.macro Aq
AF 6,7,9,16
AF 13,14,10,16
B5
.endm
.macro Ak a,e
ldr x\a,[x\e]
.endm
.macro BA
w 6,7,8
AF 13,14,9,16
B5
.endm
.macro AM
D 8,0,5,3
.endm
.macro U8 m
\m 0
\m 1
\m 2
\m 3
\m 4
\m 5
\m 6
\m 7
.endm
.macro K1 m,a,b
\m 0,\a,\b
\m 1,\a,\b
\m 2,\a,\b
\m 3,\a,\b
\m 4,\a,\b
\m 5,\a,\b
\m 6,\a,\b
\m 7,\a,\b
.endm
.macro K2 m,a,b
\m 8,\a,\b
\m 9,\a,\b
\m 10,\a,\b
\m 11,\a,\b
\m 12,\a,\b
\m 13,\a,\b
\m 14,\a,\b
\m 15,\a,\b
.endm
.macro K3 m
\m 0,8
\m 1,9
\m 2,10
\m 3,11
\m 4,12
\m 5,13
\m 6,14
\m 7,15
.endm
.macro K4 a,b,c,d
B 16,\b,\d
P 17,\b,\c,\a
madd x\b,x16,x19,x17
sub x\a,x\b,x\a,lsl #1
.endm
.macro K5 a,b,c,d
B 16,\b,\d
madd x17,x\b,x\c,x\a
P \b,16,19,17
sub x\a,x\b,x\a,lsl #1
.endm
.macro K6 r
B 16,\r,26
P \r,16,19,\r
.endm
.macro K7 r
add x\r,x\r,x19,lsl #2
.endm
.macro K8
U8 K7
.endm
.macro K9 n
stp x29,x30,[sp,#-\n]!
B1 19,20,16
B1 21,22,32
B1 23,24,48
B1 25,26,64
B1 27,28,80
.endm
.macro Ka n
Az 27,28,80
Az 25,26,64
Az 23,24,48
Az 21,22,32
Az 19,20,16
ldp x29,x30,[sp],#\n
.endm
.macro Kb
K4 2,6,20,21
K4 3,7,20,21
K5 4,6,22,23
K5 5,7,22,23
K5 0,2,24,25
K5 1,3,24,25
.endm
.macro Kc
L 0,27
u 27,64
K6 0
K4 0,4,20,21
G 0,19
K4 1,5,20,21
Kb
K4 6,7,8,9
K4 4,5,10,11
K4 2,3,12,13
K4 0,1,14,15
.endm
.macro Kd
Kc
K8
.endm
.macro Ke
L 0,27
u 27,64
K6 0
K6 1
K4 0,4,20,21
G 0,19
K4 1,5,20,21
G 1,19
Kb
K4 6,7,8,9
G 6,19
K4 4,5,10,11
G 4,19
K4 2,3,12,13
G 2,19
K4 0,1,14,15
G 0,19
.endm
.macro Kf
Ke
K8
.endm
.macro Kg a,b,c,d,e,f,g,h
stp x15,x7,[x29,#\a]
stp x14,x6,[x29,#\b]
stp x13,x5,[x29,#\c]
stp x12,x4,[x29,#\d]
stp x11,x3,[x29,#\e]
stp x10,x2,[x29,#\f]
stp x9,x1,[x29,#\g]
stp x8,x0,[x29,#\h]
.endm
.macro Kh m,a,b,c,d,e,f,g,h
\m
v 0,30
\m
L 8,30
Kg \a,\b,\c,\d,\e,\f,\g,\h
.endm
.macro Ki m
Kh \m,0,64,128,192,256,320,384,448
L 8,28
Kh \m,16,80,144,208,272,336,400,464
L 8,28
Kh \m,32,96,160,224,288,352,416,480
L 8,28
Kh \m,48,112,176,240,304,368,432,496
u 29,512
.endm
.macro Kj nm,m,p
.p2align 4
.globl \nm
\nm:
m 2,.L\p\()d
K9 224
add x30,sp,#159
and x30,x30,#-64
D 29,0,27,1
D 19,3,26,4
z 28,5
A4 20,21,28,64
A4 22,23,28,80
A4 24,25,28,96
L 8,28
T 16,2,2
i .L\p\()t
.p2align 4
.L\p\()l:
str x16,[x30,#64]
Ki \m
L 8,28
Ki \m
ldr x16,[x30,#64]
JC 16,2
i .L\p\()0
L 8,28
b .L\p\()l
.L\p\()0:
f 16,16,2
b.eq .L\p\()e
L 8,28
b .L\p\()1
.L\p\()t:
f 16,16,2
b.eq .L\p\()e
.L\p\()1:
Ki \m
.L\p\()e:
Ka 224
.L\p\()d:
M
.endm
Kj w52_ntt_r8_di_ls64_asm,Kc,52r8
Kj w52_ntt_r8_di_out_ls64_asm,Kd,52ro
Kj w52_ntt_r8_hi_ls64_asm,Ke,52h8
Kj w52_ntt_r8_hi_out_ls64_asm,Kf,52ho
.macro T0
L 0,27
u 27,64
K4 0,4,20,21
gL
.endm
.macro T1
L 0,27
u 27,64
K6 0
K4 0,4,20,21
gL
.endm
.macro T2
K6 0
K4 0,4,20,21
G 0,19
gL
.endm
.macro T3
K6 0
K6 1
K4 0,4,20,21
G 0,19
K4 1,5,20,21
G 1,19
Kb
K4 6,7,8,9
G 6,19
K4 4,5,10,11
G 4,19
K4 2,3,12,13
G 2,19
K4 0,1,14,15
G 0,19
.endm
.macro T4
T2
K8
.endm
.macro T5
T3
K8
.endm
.macro T6 m
L 0,27
u 27,512
\m
v 0,29
u 29,512
.endm
.macro T7 nm,m1,m2,p
.p2align 4
.globl \nm
\nm:
m 2,.L\p\()d
sub sp,sp,#4096
sub sp,sp,#384
B1 29,30,0
B1 19,20,16
B1 21,22,32
B1 23,24,48
B1 25,26,64
B1 27,28,80
B1 0,2,96
B1 5,6,112
add x30,sp,#255
and x30,x30,#-64
D 27,1,19,3
z 26,4
.p2align 4
.L\p\()b:
gu 28,112
gY
L 8,28
Jg 29,30,64
mov x16,#4
.p2align 4
.L\p\()1:
gF 16,128
Ki \m1
L 8,28
Ki \m1
gu 16,128
JC 16,1
b.eq .L\p\()2
L 8,28
b .L\p\()1
.L\p\()2:
gF 27,136
Jg 27,30,64
Az 29,28,96
gu 28,120
mov x16,#8
.p2align 4
.L\p\()3:
gF 16,128
L 8,28
gY
u 28,128
T6 \m2
T6 \m2
T6 \m2
T6 \m2
T6 \m2
T6 \m2
T6 \m2
T6 \m2
BS 27,27,4032
BS 29,29,4032
gu 16,128
JC 16,1
g .L\p\()3
u 29,3584
gF 29,96
gu 27,136
gu 16,104
JC 16,1
gF 16,104
g .L\p\()b
Az 27,28,80
Az 25,26,64
Az 23,24,48
Az 21,22,32
Az 19,20,16
Az 29,30,0
add sp,sp,#384
add sp,sp,#4096
.L\p\()d:
M
.endm
T7 w52_ntt_r64_lo_ls64_asm,T0,T2,526l
T7 w52_ntt_r64_lo_out_ls64_asm,T0,T4,526o
T7 w52_ntt_r64_di_ls64_asm,T1,T2,526d
T7 w52_ntt_r64_di_out_ls64_asm,T1,T4,526e
T7 w52_ntt_r64_hi_ls64_asm,Ke,T3,526h
T7 w52_ntt_r64_hi_out_ls64_asm,Ke,T5,526i
.macro Kk
L 0,27
O 0,4,1
O 1,5,1
O 2,6,1
O 3,7,1
.endm
.macro Kl
O 4,6,1
O 5,7,1
K5 0,2,20,21
K5 1,3,20,21
.endm
.macro Km
O 6,7,1
K5 4,5,20,21
K5 2,3,22,23
K5 0,1,24,25
v 0,27
u 27,64
.endm
.macro Kn
Kk
Kl
K6 6
K6 7
Km
.endm
.macro Ko
Kk
K6 4
K6 5
K6 6
K6 7
Kl
K6 0
K6 2
K6 6
K6 7
Km
.endm
.macro Kp nm,m,p
.p2align 4
.globl \nm
\nm:
m 1,.L\p\()d
K9 96
D 27,0,29,1
z 19,2
A4 20,21,3,0
A4 22,23,3,16
A4 24,25,3,32
ldr x26,[x3,#48]
JC 29,8
i .L\p\()t
.p2align 4
.L\p\()8:
\m
\m
\m
\m
\m
\m
\m
\m
JC 29,8
c .L\p\()8
.L\p\()t:
f 29,29,8
b.eq .L\p\()e
.L\p\()1:
\m
JC 29,1
g .L\p\()1
.L\p\()e:
Ka 96
.L\p\()d:
M
.endm
Kp w52_ntt_leaf8_di_ls64_asm,Kn,52ld
Kp w52_ntt_leaf8_hi_ls64_asm,Ko,52lh
.macro Kq a,b
umulh x\a,x\b,x\a
.endm
.macro Kr a,b
C \a,\b,\a
.endm
.macro Ks a,b
P \a,\a,19,\b
.endm
.macro Kt
L 0,17
Kq 0,20
Kq 1,21
Kq 2,22
Kq 3,23
Kq 4,24
Kq 5,25
Kq 6,26
Kq 7,27
L 8,16
Kr 8,20
Kr 9,21
Kr 10,22
Kr 11,23
Kr 12,24
Kr 13,25
Kr 14,26
Kr 15,27
K3 Ks
v 0,28
G 28,29
u 16,64
u 17,64
.endm
.macro Ku o
ldp x20,x0,[x20,#\o]
ldp x21,x1,[x21,#\o]
ldp x22,x2,[x22,#\o]
ldp x23,x3,[x23,#\o]
ldp x24,x4,[x24,#\o]
ldp x25,x5,[x25,#\o]
ldp x26,x6,[x26,#\o]
ldp x27,x7,[x27,#\o]
v 0,30
Kt
L 20,30
Kt
.endm
.macro Kv
BS 30,30,64
L 20,30
u 30,64
.endm
.p2align 4
.globl _w11_4step_tr8x8_fast_ls64_asm
_w11_4step_tr8x8_fast_ls64_asm:
m 7,.L0B
sub sp,sp,#320
B1 29,30,192
B1 19,20,208
B1 21,22,224
B1 23,24,240
B1 25,26,256
B1 27,28,272
D 19,4,28,0
D 29,3,16,5
z 17,6
add x30,sp,#63
and x30,x30,#-64
gD 7,30,128
z 20,1
I 21,20,2
I 22,21,2
I 23,22,2
I 24,23,2
I 25,24,2
I 26,25,2
I 27,26,2
v 20,30
u 30,64
.p2align 4
.L0D:
Ku 0
Kv
Ku 16
Kv
Ku 32
Kv
Ku 48
ldr x8,[x30,#64]
JC 8,1
gD 8,30,64
b.eq .L0C
BS 30,30,64
L 20,30
u 20,64
u 21,64
u 22,64
u 23,64
u 24,64
u 25,64
u 26,64
u 27,64
v 20,30
u 30,64
b .L0D
.L0C:
Az 27,28,272
Az 25,26,256
Az 23,24,240
Az 21,22,224
Az 19,20,208
Az 29,30,192
add sp,sp,#320
.L0B:
M
.macro Kw r,c,d
umulh x16,x\r,x\d
C \r,\r,\c
P \r,16,19,\r
.endm
.macro Kx r
subs x16,x\r,x19
csel x\r,x16,x\r,hs
.endm
.macro Ky r,c,d
Kw \r,\c,\d
Kx \r
.endm
.macro Kz r
umulh x16,x\r,x30
P \r,16,19,\r
.endm
.macro N0 r
Kz \r
Kx \r
.endm
.macro N1 r,s
sub x\r,x\r,x\s
add x\s,x\r,x\s,lsl #1
add x\r,x\r,x19,lsl #1
.endm
.macro N2 r,s
add x16,x\r,x19,lsl #2
add x\r,x\r,x\s,lsl #1
sub x\s,x16,x\s
.endm
.macro N3 r,s
O \s,\r,1
.endm
.macro N4
L 0,21
K1 Ky,23,24
L 8,22
K2 Ky,25,26
K3 N1
K1 Kw,27,28
v 0,22
L 0,20
U8 N0
K3 N2
v 0,20
L 0,22
K3 N3
v 0,21
v 8,22
u 20,64
u 21,64
u 22,64
.endm
.p2align 4
.globl _w15_r3_dit_x8_ls64_asm
_w15_r3_dit_x8_ls64_asm:
m 1,.L0y
K9 112
D 19,3,20,0
I 21,20,2
I 22,21,2
A4 23,24,4,0
A4 25,26,4,16
A4 27,28,4,32
ldr x30,[x4,#48]
z 29,1
JC 29,2
i .L0A
.p2align 4
.L0x:
N4
N4
JC 29,2
c .L0x
.L0A:
f 29,29,2
b.eq .L0z
N4
.L0z:
Ka 112
.L0y:
M
.macro N5 a,b,c,d,e,f,g
P \a,\b,\c,\a
umulh x\b,x\d,x\e
C \f,\d,\g
P \f,\b,\c,\f
.endm
.macro N6 a,b,c,d,e,f
P \a,\b,\c,\a
umulh x\b,x\d,x\e
C \d,\d,\f
P \d,\b,\c,\d
.endm
.macro N7 a,c
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x0,x9
C 8,0,8
N5 8,16,19,1,11,9,10
umulh x16,x2,x13
C 10,2,12
N5 10,16,19,3,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x4,x9
C 8,4,8
N5 8,16,19,5,11,9,10
umulh x16,x6,x13
C 10,6,12
N5 10,16,19,7,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
.endm
.macro N8 a,c
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x0,x9
C 0,0,8
N6 0,16,19,1,11,10
umulh x16,x2,x13
C 2,2,12
N6 2,16,19,3,15,14
ld64b x8,[\c]
add \c,\c,#64
umulh x16,x4,x9
C 4,4,8
N6 4,16,19,5,11,10
umulh x16,x6,x13
C 6,6,12
N6 6,16,19,7,15,14
st64b x0,[\a]
add \a,\a,#64
.endm
.macro N9
L 0,24
v 0,20
u 24,64
u 20,64
N7 x21,x26
N7 x22,x27
N8 x23,x28
.endm
.macro Na a,b,c,d,e,f,g
P \a,\b,\c,\a
umulh x\b,x\d,x\e
madd x\f,x\d,x\g,x\f
P \f,\b,\c,\f
.endm
.macro Nb a,c
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x0,x29,x8,x0
Na 0,16,19,30,11,1,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x2,x29,x12,x2
Na 2,16,19,30,15,3,14
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
umulh x16,x29,x9
madd x4,x29,x8,x4
Na 4,16,19,30,11,5,10
ldp x29,x30,[\a],#16
umulh x16,x29,x13
madd x6,x29,x12,x6
Na 6,16,19,30,15,7,14
.endm
.macro Nc
L 0,21
u 21,64
gu 30,96
U8 Kz
Nb x22,x26
Nb x23,x27
Nb x24,x28
v 0,20
u 20,64
.endm
.macro Nd
D 20,0,21,1
D 22,2,23,3
D 24,4,25,5
D 19,6,26,7
D 27,9,28,10
.endm
.macro Ne m,p
JC 25,4
i .L\p\()t
.p2align 4
.L\p\()4:
\m
\m
\m
\m
JC 25,4
c .L\p\()4
.L\p\()t:
f 25,25,4
b.eq .L\p\()e
.L\p\()1:
\m
JC 25,1
g .L\p\()1
.L\p\()e:
Ka 112
.L\p\()d:
M
.endm
.p2align 4
.globl _w10_4ary_zpad_dif2_ls64_asm
_w10_4ary_zpad_dif2_ls64_asm:
m 5,.L52zpd
Az 9,10,0
K9 112
Nd
Ne N9,52zp
.p2align 4
.globl _w10_4ary_oprun_dit2_ls64_asm
_w10_4ary_oprun_dit2_ls64_asm:
m 5,.L52opd
Az 9,10,0
gu 11,16
K9 112
gF 11,96
Nd
Ne Nc,52op
.macro Nf a,b
umulh x\a,x\b,x22
.endm
.macro Ng a,b
C \b,\b,21
.endm
.macro Nh d
L 8,20
u 20,64
K3 Nf
K3 Ng
K3 Ks
v 0,\d
Jg \d,\d,64
.endm
.p2align 4
.globl w52_pw_mul_shoup_fan4_ls64_asm
w52_pw_mul_shoup_fan4_ls64_asm:
m 5,.L0u
K9 112
D 20,0,23,1
D 24,2,25,3
D 26,4,27,5
D 19,6,28,7
JC 27,4
i .L0w
.p2align 4
.L0t:
AF 21,22,28,16
Nh 23
AF 21,22,28,16
Nh 24
AF 21,22,28,16
Nh 25
AF 21,22,28,16
Nh 26
JC 27,4
c .L0t
.L0w:
f 27,27,4
b.eq .L0v
.L0s:
AF 21,22,28,16
Nh 23
JC 27,1
g .L0s
.L0v:
Ka 112
.L0u:
M
.p2align 4
.globl w14_wrap_fold_eac_asm
w14_wrap_fold_eac_asm:
m 0,.La
m 1,.La
m 3,.La
H 2,3
i .La
D 8,0,9,1
AG 5,3,2
m 5,.Le
.Lg:
B8
B8
N 5,.Lg
.Le:
and x5,x3,#3
m 5,.Lm
.Lo:
l 6,9,8
Qc
N 5,.Lo
.Lm:
z 10,3
.Lv:
H 10,2
c .Lw
x 11,2,10
H 11,3
csel x11,x3,x11,hi
o 12,1,10,3
z 8,0
r 4,0
AG 5,11,2
adds xzr,xzr,xzr
m 5,.Lz
.LB:
Ao
Ao
u 4,4
Z 5
U 5,.LB
.Lz:
and x5,x11,#3
m 5,.LC
.LD:
Ak 6,8
l 13,12,8
Jh 6,13
Qc
u 4,1
Z 5
U 5,.LD
.LC:
b.cc .Lt
.LF:
Am
b.cs .LF
b .Lt
.L0:
r 4,0
.LM:
Am
b.cs .LM
.Lt:
G 10,11
b .Lv
.Lw:
AM
r 6,-1
.LP:
l 7,8,8
and x6,x6,x7
N 5,.LP
cmn x6,#1
g .LQ
AM
.LS:
str xzr,[x8],#8
N 5,.LS
.LQ:
r 0,0
M
.La:
r 0,-1
M
.p2align 4
.globl w14_wrap_sub_eac_asm
w14_wrap_sub_eac_asm:
m 0,.Lb
m 1,.Lb
m 2,.Lb
m 3,.Lb
D 8,0,9,1
z 10,2
AG 5,3,2
cmp xzr,xzr
m 5,.LU
.LW:
Aq
Aq
Z 5
U 5,.LW
.LU:
and x5,x3,#3
m 5,.LX
.LZ:
l 6,9,8
l 13,10,8
Ap
U 5,.LZ
.LX:
b.cs .Lu
r 4,0
.L17:
H 4,3
c .Lu
B6
b.cc .L17
.Lu:
AM
r 6,-1
.L18:
l 7,8,8
and x6,x6,x7
N 5,.L18
cmn x6,#1
g .L19
AM
.L1d:
str xzr,[x8],#8
N 5,.L1d
.L19:
r 0,0
M
.Lb:
r 0,-1
M
.p2align 4
.globl w14_cond_sub_mod_asm
w14_cond_sub_mod_asm:
m 0,.L3
m 1,.L3
m 3,.L3
H 2,3
i .L3
D 8,1,5,3
r 6,0
.L0g:
l 7,8,8
BU 6,7
N 5,.L0g
m 6,.L3
r 15,0
.L1B:
z 4,3
.L0K:
H 4,2
c .L0h
e 6,0,4
U 6,.Lf
u 4,1
b .L0K
.L0h:
z 4,3
.L0I:
m 4,.Lf
Z 4
j 6,0,4,3,7,1
H 6,7
b.hi .Lf
i .L0J
b .L0I
.Lf:
h 15,3
c .L3
D 8,0,9,1
AG 5,3,2
cmp xzr,xzr
m 5,.L1D
.L1E:
BA
BA
Z 5
U 5,.L1E
.L1D:
and x5,x3,#3
m 5,.L1F
.L1C:
Ak 6,8
l 13,9,8
Ap
U 5,.L1C
.L1F:
b.cs .Lq
z 4,3
.L1G:
H 4,2
c .Lq
B6
b.cc .L1G
.Lq:
u 15,1
b .L1B
.L0J:
z 0,15
M
.L3:
r 0,-1
M
.macro BO a,b,c,d,e,f,g
ldp x\a,x\b,[x\c,#\d];ldp x\e,x\f,[x\c,#\g]
.endm
.macro Yh a,b,c,d,e
umulh x\a,x\b,x\c;umulh x\d,x\b,x\e
.endm
.macro A6 a,b,c,d
smulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro A7 a,b,c,d
umulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro BQ a,b,c,d
A4 \a,\b,\c,\d
.endm
.macro n a,b
ld64b x\a,[x\b]
.endm
.macro Ar a,b,c
orr x\a,x\b,x\c
.endm
.macro Yg a,c,e,f=x11
sub x10,x10,\a
ldp x12,x13,[\c,#\e]
A6 14,10,13,12
msub x10,x14,\f,x10
.endm
.macro p a,c,e,f,g=x11
add x10,x10,\g,lsl #1
sub x10,x10,\a
ldp x12,x13,[\e,#\f]
A7 14,10,13,12
msub x10,x14,\g,x10
subs x14,x10,\g
csel \c,x14,x10,hs
.endm
.p2align 4
.globl _w12_b1_p2_nondiv_asm
_w12_b1_p2_nondiv_asm:
BO 1,2,0,0,3,4,16
BQ 5,6,0,32
gI 3,3,4
gI 3,3,5
gI 1,1,3
gI 2,2,3
gI 6,6,3
Ar 1,1,2
Ar 1,1,6
and x0,x1,#1
ret
.macro Yi a
.globl 
:
.endm
.macro SYM_END a
.endm
.purgem z
.purgem Yi
.purgem C
.purgem s
.purgem t
.purgem m
.purgem J5
.purgem D
.purgem Yb
.purgem u
.purgem Jh
.purgem Yc
.purgem L
.purgem v
.purgem Yh
.purgem Yd
.purgem G
.purgem Ye
.purgem H
.purgem Yf
.purgem M
.purgem JC
.purgem I
.purgem r
.purgem T
.purgem Yg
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
.purgem U
.purgem o
.purgem p
.purgem N
.purgem O
.purgem q
.purgem JD
.purgem w
.purgem x
.macro Z0 a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro Z1 a,b,c
str x\a,[x\b,x\c,lsl #3]
.endm
.macro Z2 a,b,c,d
A4 \a,\b,\c,\d
.endm
.macro Z3 a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro Z4 a,b,c
Jg \a,\b,\c
.endm
.macro Z6 a,b,c
add x\a,x\b,x\c
.endm
.macro Z7 a,b,c
sub x\a,x\b,x\c
.endm
.macro Za a,b,c
subs x\a,x\b,x\c
.endm
.macro Zc a,b,c
mul x\a,x\b,x\c
.endm
.macro Zf a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro Zg a,b,c,d
P \a,\b,\c,\d
.endm
.macro Zh a,b,c
lsl x\a,x\b,#\c
.endm
.macro Zj a,b,c
asr x\a,x\b,#\c
.endm
.macro Zk a,b
mov x\a,#\b
.endm
.macro Zl a,b
mov x\a,x\b
.endm
.macro Zm a,b
cmp x\a,#\b
.endm
.macro Zn a,b
cmp x\a,x\b
.endm
.macro V0
gH 4,24
Zk 27,34
Za 27,27,4
gx 27,27
Jg 24,21,0x0F00
gn 25,21,1,12
Jg 25,25,0x400
Zk 26,0
.endm
.macro V1
Zj 8,8,24
Z0 9,25,6
Zg 5,8,9,5
Z4 6,6,1
.endm
.macro V2
Z0 9,25,15
Zm 9,1
Zk 4,1
csel x9,x9,x4,ge
gJ 5,5,9
Z6 4,14,15
Z1 5,24,4
Z4 15,15,1
.endm
.macro V3
Z0 5,23,4
asr x5,x5,x27
Zh 5,5,24
.endm
.macro V4
Zf 27,1,7,27
Z2 6,7,17,16
Zf 27,2,6,27
Zf 27,3,7,27
Z2 6,7,17,32
Zf 27,4,6,27
Zf 27,5,7,27
Z6 8,16,26
.endm
.macro V5
Z6 7,14,6
Z0 8,24,7
Z6 7,16,6
Z0 9,24,7
Zc 8,8,9
V1
.endm
.macro V6
Zc 8,5,5
Zj 8,8,24
Zc 8,8,6
Zj 8,8,24
Z6 8,7,8
.endm
.macro V7
Z3 16,15,15,1
Zh 16,16,1
Zk 6,0
.endm
.macro V8
stp x29,x30,[sp,#-64]!
B1 22,23,16
B1 24,25,32
B1 26,27,48
.endm
.macro V9
Z3 17,22,26,7
Z2 6,7,17,0
Zc 27,0,6
V4
Z1 27,23,8
Z3 9,26,26,1
Zh 9,9,1
Z6 9,9,25
.endm
.macro Va
Zc 10,15,8
umulh x11,x15,x8
Zj 12,15,63
and x12,x12,x8
Z7 11,11,12
Zf 11,15,9,11
.endm
.macro Vb
Z3 29,19,25,7
Z2 0,1,29,0
Z2 2,3,29,16
Z2 4,5,29,32
Z3 16,25,25,1
Zh 16,16,1
.endm
.macro Vc
Z0 12,21,7
Z0 13,24,7
Za 12,12,10
sbc x13,x13,x11
Z1 12,21,7
Z1 13,24,7
.endm
.macro Vd
Zf 13,8,11,13
Zf 13,9,12,13
Z1 13,14,17
Z4 10,10,96
Z4 17,17,1
.endm
.macro Ve
Z6 7,14,6
Z0 8,24,7
Zc 8,8,8
V1
.endm
.macro Vf
Zj 5,5,24
Z1 5,25,26
Z4 26,26,1
.endm
.macro Vg
gn 6,6,2048,12
AG 6,6,24
Zm 5,0
cneg x6,x6,lt
.endm
.macro Vh
Zc 2,5,1
Zj 2,2,24
Z7 2,0,2
Zc 3,9,2
Zj 3,3,24
Z6 3,1,3
.endm
.macro Vi
Zn 27,24
csel x24,x27,x24,gt
.endm
.macro Vj
hy
Zl 1,22
.endm
.macro Vk
Zc 9,5,6
gJ 9,9,8
Zc 10,7,6
gJ 10,10,8
.endm
.macro Vl
Z6 4,25,26
Z0 5,22,4
Z0 6,23,26
Z0 7,23,24
V6
.endm
.macro Vm
Z4 7,7,1
Zm 7,12
.endm
.macro Vn
Zm 5,0
cneg x6,x5,lt
cmp x6,#2048,lsl #12
.endm
.macro Vo
ho
Ar 0,0,4
.endm
.macro Vp
Z6 4,14,26
V3
Zk 6,0
.endm
.macro Vq
orr x5,x5,x6
sdiv x7,x5,x22
Zh 7,7,8
.endm
.macro Vr
Z1 27,23,9
Zn 25,26
.endm
.macro Vs
Z4 26,26,1
Zn 26,25
.endm
.macro Vt
Jg 23,21,0x0A00
Zk 24,0
Zk 25,0
.endm
.p2align 4
.macro h a,b,c
smulh x\a,x\b,x\c
.endm
.macro c a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro e a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro m a,b,c
adds x\a,x\b,x\c
.endm
.macro p a,b,c
subs x\a,x\b,x\c
.endm
.macro M a,b,c
mul x\a,x\b,x\c
.endm
.macro T a,b,c
add x\a,x\b,x\c
.endm
.macro g a,b,c
sub x\a,x\b,x\c
.endm
.macro l a,b,c
adc x\a,x\b,x\c
.endm
.macro I a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro i a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro o a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro q a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro r a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro D a,b
mov x\a,x\b
.endm
.macro C a,b
mov x\a,#\b
.endm
.macro a a,b,c
lsl x\a,x\b,#\c
.endm
.macro U a,b,c
asr x\a,x\b,#\c
.endm
.macro G a,b,c
add x\a,x\b,#\c
.endm
.macro O a,b
cmp x\a,x\b
.endm
.macro L a,b
cmp x\a,#\b
.endm
.macro j a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro k a,b,c
orr x\a,x\b,x\c
.endm
.macro f a,b,c
subs x\a,x\b,#\c
.endm
.macro N a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro d a,b,c
str x\a,[x\b,x\c,lsl #3]
.endm
.macro H a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro YD
stp x29,x30,[sp,#-64]!
q 22,23,16
q 24,25,32
q 26,27,48
.endm
.macro w
add x25,x21,#1,lsl #12
.endm
.macro v
add x24,x21,#0x0F00
.endm
.macro u
add x25,x25,#0x400
.endm
.macro YH
gn 29,21,1,12
Jg 29,29,0x580
.endm
.macro YI
hy
.endm
.macro x
add x23,x21,#0x0A00
.endm
.macro YK
o 24,25,32
o 22,23,16
.endm
.macro t
ld64b x8,[x17]
.endm
.macro YM
AF 8,9,10,16
AF 2,3,11,16
e 5,8,2,5
e 5,9,3,5
.endm
.macro YN
subs x0,xzr,x0
sbc x1,xzr,x1
.endm
.macro YO
c 13,9,12,13
str x13,[x14],#8
G 10,10,96
f 17,17,1
.endm
.macro YP
n 0,17
G 17,17,64
gp 0,16
G 16,16,64
.endm
.macro YQ
ldr x8,[x10],#8
ldr x9,[x11],#8
e 5,8,9,5
f 6,6,1
.endm
.macro YR
M 9,5,6
gJ 9,9,8
M 10,7,6
gJ 10,10,8
.endm
.macro YS
ldr x0,[x8],#104
O 0,24
j 24,0,24,gt
f 7,7,1
.endm
.macro YT
o 28,30,32
o 21,22,16
ldp x19,x20,[sp],#64
.endm
.macro z
YK
ldp x29,x30,[sp],#64
.endm
.macro YV
C 4,1
j 9,9,4,ge
gJ 5,5,9
d 5,13,15
.endm
.macro YW
U 4,5,24
d 4,29,15
N 9,25,15
L 9,1
.endm
.macro s
G 6,6,1
.endm
.macro YY
Ak 8,10
Ak 2,11
e 5,8,2,5
.endm
.macro YZ
M 10,8,9
h 11,8,9
.endm
.Lw48_div128_rnd:
gG 3,.Lp
U 4,0,63
O 4,1
gr .Lp
U 7,0,63
gI 5,0,7
g 5,5,7
k 6,5,2
tst x6,#0xC000000000000000
gr .Lp
add x5,x5,x2,lsr #1
udiv x0,x5,x2
go 7,.L1m
neg x0,x0
.L1m:
ret
.Lp:
U 7,1,63
go 7,.L1c
YN
.L1c:
m 4,0,0
l 5,1,1
O 5,3
b.lo .L0n
b.hi .L1O
O 4,2
b.ls .L0n
.L1O:
go 3,.L1M
gH 4,3
C 5,72
g 5,5,4
go 1,.Ls
gH 4,1
C 6,66
hu
.L1M:
go 1,.L13
hv
gy .Ln
gE 6,2,5
L 6,1024
b.lo .Ln
gH 4,2
C 6,8
hu
.L13:
gH 4,2
C 5,8
p 5,5,4
b.le .L1v
.Ls:
L 5,64
gy .L1A
C 6,64
g 6,6,5
gE 2,2,5
gC 4,3,6
k 2,2,4
ho
k 0,0,4
gG 2,.L7
C 0,1
b .Lr
.L1A:
BS 5,5,64
gE 2,3,5
gE 0,1,5
b .L7
.L1v:
gG 1,.Ln
tst x0,#0xC000000000000000
b.eq .L7
AG 0,0,2
AG 2,2,2
b .L7
.Ln:
hv
gy .L1I
C 6,64
g 6,6,5
ho
k 0,0,4
hA
.L1I:
BS 6,5,64
gE 0,1,6
hA
.L7:
add x0,x0,x2,lsr #1
udiv x0,x0,x2
.Lr:
go 7,.L1a
neg x0,x0
.L1a:
ret
.L0n:
C 0,0
ret
.p2align 4
.L05:
C 16,0
.L2T:
H 3,19,16,7
H 14,1,16,7
I 4,5,3,0
I 6,7,3,16
I 8,9,3,32
C 17,6
D 10,0
.L2f:
I 11,12,10,0
M 13,4,11
c 13,5,12,13
I 11,12,10,16
c 13,6,11,13
c 13,7,12,13
I 11,12,10,32
c 13,8,11,13
YO
gr .L2f
L 2,6
b.eq .L2I
I 4,5,3,48
I 6,7,3,64
I 8,9,3,80
C 17,6
.L2Q:
I 11,12,10,48
M 13,4,11
c 13,5,12,13
I 11,12,10,64
c 13,6,11,13
c 13,7,12,13
I 11,12,10,80
c 13,8,11,13
YO
gr .L2Q
.L2I:
G 16,16,1
O 16,2
gq .L2T
ret
.p2align 4
.L03:
gH 4,24
C 17,34
p 17,17,4
gx 17,17
x
v
w
u
YH
C 14,0
.L2F:
H 13,14,14,1
a 13,13,4
T 12,23,13
T 13,24,13
C 15,0
D 16,24
.L25:
O 15,14
gy .L2G
N 5,12,15
gB 5,5,17
a 5,5,24
go 15,.L1X
D 10,29
D 11,16
D 6,15
.L2L:
YQ
gr .L2L
.L1X:
YW
YV
G 16,16,48
G 15,15,1
b .L25
.L2G:
N 5,12,14
gB 5,5,17
a 5,5,24
go 14,.L1j
D 10,29
D 11,13
D 6,14
.L2o:
YQ
gr .L2o
.L1j:
U 5,5,24
d 5,25,14
G 14,14,1
L 14,6
gq .L2F
D 0,17
ret
.p2align 4
.L0f:
v
w
u
C 14,1
C 15,0
.L0r:
L 14,6
gy .L4
H 16,14,14,1
a 16,16,1
BS 17,14,1
.L2O:
L 17,0
gq .L2h
T 4,16,17
N 5,24,4
gM
go 6,.L0o
H 7,19,14,7
H 8,19,17,7
.irp off,0,16,32
ldp x9,x10,[x7,#\off]
ldp x11,x12,[x8,#\off]
e 9,6,11,9
e 10,6,12,10
stp x9,x10,[x7,#\off]
.endr
sub x5,x5,x6,lsl #24
d 5,24,4
go 17,.L0o
H 7,24,16,3
H 8,17,17,1
H 8,24,8,4
D 9,17
.L2x:
Ak 11,7
ldr x13,[x8],#8
e 11,6,13,11
str x11,[x7],#8
f 9,9,1
gr .L2x
.L0o:
BS 17,17,1
b .L2O
.L2h:
BS 17,14,1
T 4,16,17
N 5,24,4
N 6,25,17
N 7,25,14
gO
L 6,0
b.le .L24
C 9,48
M 9,6,9
U 9,9,6
O 8,9
gy .L2p
.L24:
H 10,19,14,7
H 11,19,17,7
.irp off,0,16,32
ldp x0,x1,[x10,#\off]
ldp x2,x3,[x11,#\off]
stp x2,x3,[x10,#\off]
stp x0,x1,[x11,#\off]
.endr
G 15,15,1
L 15,80
gy .L4
L 8,0
b.le .L4
L 6,0
b.le .L4
YR
d 8,25,17
d 10,25,14
go 17,.L1g
H 11,24,16,3
H 12,17,17,1
H 12,24,12,4
D 13,17
.L2y:
Ak 0,11
Ak 1,12
str x1,[x11],#8
str x0,[x12],#8
f 13,13,1
gr .L2y
.L1g:
d 9,24,4
G 12,14,1
L 12,6
gy .L1R
H 13,12,12,1
a 13,13,4
T 13,24,13
H 13,13,17,3
C 0,6
g 0,0,12
.L1W:
gz 1,2,13
M 3,5,2
U 3,3,24
g 3,1,3
M 11,9,3
U 11,11,24
T 11,2,11
gA 11,3,13,48
f 0,0,1
gr .L1W
.L1R:
L 10,0
b.le .L4
L 14,1
BS 4,14,1
j 14,4,14,gt
b .L0r
.L2p:
G 14,14,1
b .L0r
.L4:
D 0,15
ret
.p2align 4
.L04:
stp x29,x30,[sp,#-48]!
q 22,23,16
q 24,25,32
D 0,20
YI
D 1,22
C 2,6
bl .L05
x
C 24,0
C 25,0
.L2E:
H 29,19,25,7
I 0,1,29,0
I 2,3,29,16
I 4,5,29,32
H 16,25,25,1
a 16,16,1
C 14,0
.L28:
H 17,22,14,7
I 6,7,17,0
M 15,0,6
c 15,1,7,15
I 6,7,17,16
c 15,2,6,15
c 15,3,7,15
I 6,7,17,32
c 15,4,6,15
c 15,5,7,15
T 8,16,14
d 15,23,8
H 9,14,14,1
a 9,9,1
T 9,9,25
d 15,23,9
O 25,14
gr .L2m
O 15,24
j 24,15,24,gt
.L2m:
G 14,14,1
O 14,25
b.le .L28
G 25,25,1
L 25,6
gq .L2E
bl .L03
YK
ldp x29,x30,[sp],#48
ret
.p2align 4
.L1w:
YD
x
gz 0,1,23
r 2,23,104
M 3,4,1
T 5,0,3
T 6,5,3
T 6,6,2
stp x6,x5,[x23]
i 5,0,23,96
C 7,2
G 8,23,192
G 9,23,96
.L2S:
N 0,23,7
N 1,9,7
c 2,4,1,0
d 2,23,7
d 0,9,7
stp x2,x0,[x8]
G 8,8,96
G 7,7,1
L 7,12
gq .L2S
w
u
r 27,25,136
gB 10,6,27
AG 11,10,30
gG 11,.Ll
L 10,16
gq .Ll
v
gD 10,25,0
gB 11,5,27
a 12,11,24
gJ 12,12,10
gD 12,24,96
r 0,23,104
gB 0,0,27
a 0,0,24
e 0,11,12,0
U 13,0,24
L 13,16
gq .Ll
gD 13,25,8
G 8,23,192
G 9,24,192
C 7,10
.L2b:
AF 0,1,8,96
gB 0,0,27
a 2,0,24
gJ 2,2,10
gB 1,1,27
a 1,1,24
e 1,0,12,1
gJ 3,1,13
gA 2,3,9,96
f 7,7,1
gr .L2b
gZ
.Ll:
C 24,0
C 7,12
D 8,23
.L2J:
YS
gr .L2J
b .L2
.p2align 4
.L1x:
YD
x
gn 8,21,2,12
Jg 9,8,0x500
D 10,23
C 7,72
L 3,3
gr .L0l
.L2P:
AF 0,1,8,16
AF 2,3,9,16
H 0,2,0,1
H 1,3,1,1
gA 0,1,10,16
f 7,7,1
gr .L2P
b .L23
.L0l:
AF 0,1,8,16
AF 2,3,9,16
H 0,0,2,1
H 1,1,3,1
gA 0,1,10,16
f 7,7,1
gr .L0l
.L23:
C 24,0
C 7,12
D 8,23
.L1V:
YS
gr .L1V
b .L2
.p2align 4
.L1:
YD
C 4,0
C 5,0
.L10:
H 6,19,5,7
n 8,6
.irp r,x8,x9,x10,x11,x12,x13,x14,x15
eor x7,\r,\r,asr #63
k 4,4,7
.endr
I 8,9,6,64
I 10,11,6,80
.irp r,x8,x9,x10,x11
eor x7,\r,\r,asr #63
k 4,4,7
.endr
G 5,5,1
L 5,12
gq .L10
AG 26,4,13
G 0,20,1152
YI
D 1,22
C 2,12
bl .L05
x
gG 26,.L00
C 24,0
C 25,0
C 16,0
.L1Z:
H 29,19,25,7
n 0,29
C 26,0
.L2e:
H 17,22,26,7
t
M 27,0,8
c 27,1,9,27
c 27,2,10,27
c 27,3,11,27
c 27,4,12,27
c 27,5,13,27
M 8,6,14
c 8,7,15,8
I 9,10,29,64
I 11,12,17,64
c 8,9,11,8
c 8,10,12,8
I 9,10,29,80
I 11,12,17,80
c 8,9,11,8
c 8,10,12,8
T 13,27,8
H 14,16,26,3
H 15,26,26,1
a 15,15,5
H 15,15,25,3
gw 13,23,14
gw 13,23,15
gn 9,21,2,12
gw 27,9,14
gw 27,9,15
Jg 9,9,0x500
gw 8,9,14
gw 8,9,15
O 25,26
gr .L2k
O 13,24
j 24,13,24,gt
.L2k:
G 26,26,1
O 26,25
b.le .L2e
G 16,16,96
hj
gq .L1Z
b .LI
.L00:
C 10,0
C 11,0
C 25,0
.L0X:
H 29,19,25,7
H 17,22,25,7
C 12,0
C 13,0
C 2,0
.L0H:
N 3,29,2
N 4,17,2
M 5,3,4
h 6,3,4
m 12,12,5
l 13,13,6
G 2,2,1
L 2,12
gq .L0H
O 13,11
gq .Ld
b.gt .L0L
O 12,10
b.ls .Ld
.L0L:
D 10,12
D 11,13
.Ld:
hj
gq .L0X
go 11,.LK
gH 4,11
C 5,72
g 14,5,4
b .L6
.LK:
go 10,.L01
gH 4,10
C 5,8
p 14,5,4
gx 14,14
b .L6
.L01:
C 14,0
.L6:
C 15,64
g 15,15,14
C 24,0
C 25,0
C 16,0
.L0Y:
H 29,19,25,7
C 26,0
.L0Z:
H 17,22,26,7
I 3,4,29,0
I 5,6,17,0
M 0,3,5
h 1,3,5
M 7,4,6
h 8,4,6
m 0,0,7
l 1,1,8
I 3,4,29,16
I 5,6,17,16
gR
I 3,4,29,32
I 5,6,17,32
gR
I 3,4,29,48
I 5,6,17,48
M 7,3,5
h 8,3,5
M 9,4,6
h 10,4,6
m 7,7,9
l 8,8,10
I 3,4,29,64
I 5,6,17,64
gP
I 3,4,29,80
I 5,6,17,80
gP
m 9,0,7
l 10,1,8
go 14,.Lh
L 14,64
gy .LJ
gE 0,0,14
gC 3,1,15
k 0,0,3
gE 7,7,14
gC 3,8,15
k 7,7,3
gE 9,9,14
gC 3,10,15
k 9,9,3
b .Lh
.LJ:
BS 3,14,64
gB 0,1,3
gB 7,8,3
gB 9,10,3
.Lh:
H 11,16,26,3
H 12,26,26,1
a 12,12,5
H 12,12,25,3
gw 9,23,11
gw 9,23,12
gn 13,21,2,12
gw 0,13,11
gw 0,13,12
Jg 13,13,0x500
gw 7,13,11
gw 7,13,12
O 25,26
gr .L0M
O 9,24
j 24,9,24,gt
.L0M:
G 26,26,1
O 26,25
b.le .L0Z
G 16,16,96
hj
gq .L0Y
.LI:
L 28,2
gr .L2
gu 0,56
gG 0,.L2
gn 0,21,1,12
Jg 0,0,0x400
r 0,0,144
gG 0,.L2
C 22,0
.L2g:
D 25,22
C 8,104
M 9,22,8
T 11,23,9
ldr x6,[x11],#104
G 7,22,1
.L2H:
ldr x10,[x11],#104
O 10,6
gy .L2A
D 6,10
D 25,7
.L2A:
G 7,7,1
L 7,12
gq .L2H
O 25,22
b.eq .L1T
H 16,19,22,7
H 17,19,25,7
gK
C 8,96
M 16,22,8
T 16,23,16
M 17,25,8
T 17,23,17
.irp off,0,16,32,48,64,80
ldp x0,x1,[x16,#\off]
ldp x2,x3,[x17,#\off]
stp x2,x3,[x16,#\off]
stp x0,x1,[x17,#\off]
.endr
C 7,12
D 9,23
.L27:
N 0,9,22
N 1,9,25
d 1,9,22
d 0,9,25
G 9,9,96
f 7,7,1
gr .L27
.L1T:
G 22,22,1
L 22,11
gq .L2g
.L2:
gH 4,24
C 27,34
p 27,27,4
gx 27,27
v
w
u
gD 27,25,136
YH
C 26,0
D 12,23
D 13,24
.L21:
C 15,0
D 16,24
.L2N:
O 15,26
gy .L2a
N 5,12,15
gB 5,5,27
a 5,5,24
go 15,.L0p
D 10,29
D 11,16
AG 6,15,1
go 6,.L2w
.L2j:
YM
f 6,6,1
gr .L2j
.L2w:
tbz x15,#0,.L0p
YY
.L0p:
YW
YV
G 16,16,96
G 15,15,1
b .L2N
.L2a:
N 5,12,26
gB 5,5,27
a 5,5,24
go 26,.L08
D 10,29
D 11,13
AG 6,26,1
go 6,.L1Q
.L1r:
YM
f 6,6,1
gr .L1r
.L1Q:
tbz x26,#0,.L08
YY
.L08:
U 5,5,24
L 5,16
gq .LA
d 5,25,26
G 12,12,96
G 13,13,96
hn
gq .L21
gZ
.LA:
stp x19,x20,[sp,#-64]!
q 21,22,16
q 28,30,32
v
w
u
YH
C 26,0
D 19,23
D 20,24
.L0E:
C 22,0
D 28,24
.L0F:
O 22,26
gy .Lx
N 5,19,22
a 0,5,24
U 1,5,40
C 6,0
.L0G:
O 6,22
gy .LY
N 8,29,6
N 9,28,6
YZ
p 0,0,10
sbc x1,x1,x11
s
b .L0G
.LY:
AG 4,0,24
a 5,1,40
k 4,4,5
d 4,29,22
N 2,25,22
L 2,1
C 4,1
j 2,2,4,ge
C 3,0
bl .Lw48_div128_rnd
d 0,20,22
G 28,28,96
G 22,22,1
b .L0F
.Lx:
N 5,19,26
a 0,5,24
U 1,5,40
C 6,0
.LR:
O 6,26
gy .LE
N 8,29,6
N 9,20,6
YZ
p 0,0,10
sbc x1,x1,x11
s
b .LR
.LE:
AG 4,0,24
a 5,1,40
k 4,4,5
L 4,256
gy .LH
go 26,.Lc
gu 15,0
C 12,0
BS 22,26,1
.LO:
N 5,20,22
gM
go 6,.L9
C 12,1
gS
H 16,15,26,7
H 17,15,22,7
C 7,0
.LL:
N 8,16,7
N 9,17,7
e 8,6,9,8
d 8,16,7
G 7,7,1
L 7,12
gq .LL
sub x5,x5,x6,lsl #24
d 5,20,22
go 22,.L9
H 16,22,22,1
a 16,16,5
T 16,24,16
C 7,0
.LN:
N 8,20,7
N 9,16,7
e 8,6,9,8
d 8,20,7
G 7,7,1
O 7,22
gq .LN
.L9:
f 22,22,1
gy .LO
go 12,.Lc
YT
o 26,27,48
z
b .L1
.Lc:
L 4,1
C 5,1
j 4,4,5,ge
.LH:
d 4,25,26
G 19,19,96
G 20,20,96
hn
gq .L0E
C 4,0
C 6,0
.LT:
N 5,25,6
O 5,4
j 4,5,4,gt
s
L 6,12
gq .LT
gH 5,4
C 27,34
p 27,27,5
gx 27,27
gD 27,25,136
go 27,.LG
C 6,0
C 7,1
.LV:
N 5,25,6
gB 5,5,27
L 5,1
j 5,5,7,ge
d 5,25,6
s
L 6,12
gq .LV
.LG:
YT
gZ
.p2align 4
.Lk:
gD 30,23,128
gD 24,23,152
gS
D 30,6
sub x5,x5,x6,lsl #24
d 5,25,26
H 16,19,24,7
H 17,19,26,7
n 0,16
t
gX
e 4,30,12,4
e 5,30,13,5
e 6,30,14,6
e 7,30,15,7
gp 0,16
I 0,1,16,64
I 2,3,16,80
I 8,9,17,64
I 10,11,17,80
gX
i 0,1,16,64
i 2,3,16,80
go 26,.L0i
D 16,25
H 17,26,26,1
a 17,17,5
T 17,22,17
AG 9,26,1
go 9,.L2r
.L2z:
gz 0,1,16
AF 2,3,17,16
e 0,30,2,0
e 1,30,3,1
gA 0,1,16,16
f 9,9,1
gr .L2z
.L2r:
tbz x26,#0,.L0i
Ak 0,16
Ak 2,17
e 0,30,2,0
str x0,[x16]
.L0i:
r 30,23,128
ret
.p2align 4
.globl w48_dq_p6_copy_ls64_asm
w48_dq_p6_copy_ls64_asm:
D 16,0
D 17,1
go 2,.L2d
gT
T 12,4,12
T 13,5,13
T 14,6,14
T 15,7,15
gp 8,16
G 16,16,128
gp 0,16
BS 17,17,64
gT
BS 16,16,64
gp 8,16
G 16,16,128
gp 0,16
G 16,16,64
G 17,17,64
C 10,20
b .L0m
.L2d:
C 10,24
.L0m:
YP
f 10,10,1
gr .L0m
go 3,.L1P
D 16,4
D 17,5
D 10,3
.L2K:
YP
f 10,10,1
gr .L2K
.L1P:
ret
.p2align 4
.globl w48_hnf_lll12_ls64_asm
w48_hnf_lll12_ls64_asm:
stp x29,x30,[sp,#-96]!
q 19,20,16
q 21,22,32
q 23,24,48
q 25,26,64
q 27,28,80
D 19,0
D 20,1
D 21,2
gG 3,.L1y
D 29,4
C 8,0
C 9,0
C 10,0
C 11,0
C 12,0
C 13,0
C 14,0
C 15,0
D 5,19
C 6,24
.L26:
gp 8,5
G 5,5,64
f 6,6,1
gr .L26
C 5,1
C 6,2
.L29:
a 7,6,7
H 7,7,6,3
gw 5,19,7
s
L 6,12
gq .L29
gz 8,9,29
I 10,11,29,16
C 12,0
C 13,1
C 14,1
a 14,14,50
.L2v:
U 16,9,63
gI 5,8,16
gI 6,9,16
p 5,5,16
sbc x6,x6,x16
U 17,11,63
gI 7,10,17
gI 15,11,17
p 7,7,17
sbc x15,x15,x17
k 22,6,15
gG 22,.L1H
O 5,14
ccmp x7,x14,#2,ls
b.ls .Ly
.L1H:
O 6,15
b.hi .L06
b.lo .L1K
O 5,7
b.hs .L06
.L1K:
D 22,8
D 8,10
D 10,22
D 22,9
D 9,11
D 11,22
D 22,12
D 12,13
D 13,22
D 22,5
D 5,7
D 7,22
D 22,6
D 6,15
D 15,22
D 22,16
D 16,17
D 17,22
.L06:
k 22,7,15
go 22,.Ly
go 6,.L0b
gH 22,6
C 23,66
g 22,23,22
L 22,64
gy .L0b
C 23,64
g 23,23,22
gE 24,5,22
gC 25,6,23
k 24,24,25
gE 25,7,22
gC 26,15,23
k 25,25,26
go 25,.L1u
udiv x26,x24,x25
b .L5
.L1u:
AG 24,5,32
a 25,6,32
k 24,24,25
udiv x26,x24,x7
a 26,26,32
gG 26,.L5
C 26,1
b .L5
.L0b:
udiv x26,x5,x7
tbnz x7,#63,.L5
tbnz x7,#62,.L5
e 24,26,7,5
T 24,24,24
O 24,7
cinc x26,x26,hi
.L5:
go 26,.Ly
gI 22,16,17
go 22,.L15
sub x26,xzr,x26
.L15:
M 22,26,10
umulh x23,x26,x10
c 23,26,11,23
L 26,0
gy .L1z
g 23,23,10
.L1z:
p 8,8,22
sbc x9,x9,x23
e 12,26,13,12
b .L2v
.Ly:
D 22,8
D 23,12
D 24,10
D 25,13
.L1Y:
M 8,22,22
h 9,22,22
M 4,23,23
h 5,23,23
m 8,8,4
l 9,9,5
M 10,24,24
h 11,24,24
M 4,25,25
h 5,25,25
m 10,10,4
l 11,11,5
O 9,11
b.hi .L09
b.lo .L1n
O 8,10
b.hs .L09
.L1n:
D 4,22
D 22,24
D 24,4
D 4,23
D 23,25
D 25,4
D 4,8
D 8,10
D 10,4
D 4,9
D 9,11
D 11,4
.L09:
k 4,10,11
go 4,.L0d
M 0,22,24
h 1,22,24
M 4,23,25
h 5,23,25
m 0,0,4
l 1,1,5
D 2,10
D 3,11
bl .Lw48_div128_rnd
go 0,.L0d
e 22,0,24,22
e 23,0,25,23
b .L1Y
.L0d:
stp x22,x23,[x19]
i 24,25,19,128
M 4,22,25
h 5,22,25
M 6,23,24
h 7,23,24
p 4,4,6
sbc x5,x5,x7
AG 28,5,63
gz 26,27,29
C 14,2
.L2D:
a 15,14,4
T 15,29,15
gz 8,9,15
M 0,8,25
umulh x1,x8,x25
U 4,25,63
and x4,x4,x8
g 1,1,4
c 1,9,25,1
go 28,.L1o
YN
.L1o:
he
D 16,0
M 0,8,23
umulh x1,x8,x23
U 4,23,63
and x4,x4,x8
g 1,1,4
c 1,9,23,1
gG 28,.L1p
YN
.L1p:
he
D 17,0
e 8,16,22,8
e 8,17,24,8
M 9,16,23
c 9,17,25,9
neg x9,x9
a 15,14,7
T 15,19,15
stp x8,x9,[x15]
G 14,14,1
L 14,12
gq .L2D
C 28,6
.L1q:
C 4,0
C 5,0
.L22:
H 6,19,5,7
C 7,6
.L2u:
ldr x8,[x6],#8
L 8,0
cneg x8,x8,lt
O 8,4
j 4,8,4,gt
f 7,7,1
gr .L2u
G 5,5,1
L 5,6
gq .L22
go 4,.L0e
gH 5,4
C 6,64
g 6,6,5
L 6,14
b.le .L0e
f 22,6,21
gx 22,22
C 23,8
L 6,21
gx 23,23
gn 14,21,1,12
Jg 14,14,0x600
C 5,0
.L2c:
H 6,19,5,7
H 7,14,5,6
I 8,9,6,0
gB 8,8,22
gB 9,9,22
i 8,9,7,0
I 8,9,6,16
gC 8,8,23
gC 9,9,23
i 8,9,7,16
I 8,9,6,32
gC 8,8,23
gC 9,9,23
i 8,9,7,32
G 5,5,1
L 5,6
gq .L2c
Jg 15,21,0x0A00
C 24,0
C 5,0
.L2C:
H 6,14,5,6
I 0,1,6,0
I 2,3,6,16
I 4,10,6,32
H 16,5,5,1
a 16,16,1
C 7,0
.L2M:
H 8,14,7,6
I 11,12,8,0
M 13,0,11
c 13,1,12,13
I 11,12,8,16
c 13,2,11,13
c 13,3,12,13
I 11,12,8,32
c 13,4,11,13
c 13,10,12,13
T 8,16,7
d 13,15,8
H 9,7,7,1
a 9,9,1
T 9,9,5
d 13,15,9
O 5,7
gr .L2B
O 13,24
j 24,13,24,gt
.L2B:
G 7,7,1
O 7,5
b.le .L2M
G 5,5,1
L 5,6
gq .L2C
bl .L03
bl .L0f
f 28,28,1
gr .L1q
.L0e:
bl .L04
D 27,0
bl .L0f
bl .L04
D 27,0
.L2U:
YI
v
w
u
gn 28,21,1,12
Jg 28,28,0x500
C 26,6
.L20:
H 14,19,26,7
C 15,0
.L2n:
H 16,22,15,7
I 2,3,14,0
I 4,5,16,0
M 0,2,4
h 1,2,4
M 6,3,5
h 7,3,5
m 0,0,6
l 1,1,7
go 27,.L2t
C 6,64
g 6,6,27
gE 0,0,27
gC 7,1,6
k 0,0,7
gB 1,1,27
.L2t:
go 15,.L1f
hq
.L2i:
N 8,16,6
N 9,28,6
G 7,28,64
N 10,7,6
M 11,8,9
umulh x12,x8,x9
U 13,8,63
and x13,x13,x9
g 12,12,13
c 12,8,10,12
AG 11,11,24
a 13,12,40
k 11,11,13
U 12,12,24
p 0,0,11
sbc x1,x1,x12
s
O 6,15
gq .L2i
.L1f:
d 0,28,15
G 7,28,64
d 1,7,15
G 15,15,1
L 15,6
gq .L2n
C 15,5
.L2R:
N 0,28,15
G 7,28,64
N 1,7,15
N 2,25,15
C 3,0
bl .Lw48_div128_rnd
go 0,.L0q
D 8,0
H 16,19,15,7
.irp off,0,16,32
ldp x9,x10,[x14,#\off]
ldp x11,x12,[x16,#\off]
e 9,8,11,9
e 10,8,12,10
stp x9,x10,[x14,#\off]
.endr
go 15,.L0q
hq
.L2l:
N 9,16,6
N 10,25,6
M 9,9,10
U 9,9,24
YZ
N 12,28,6
G 7,28,64
N 13,7,6
p 12,12,10
sbc x13,x13,x11
d 12,28,6
d 13,7,6
s
O 6,15
gq .L2l
.L0q:
f 15,15,1
gy .L2R
hn
gq .L20
.L1y:
C 27,0
C 28,2
hz
gD 3,23,144
L 3,2
b.eq .L2q
L 3,3
gy .L1S
bl .L1
b .L0c
.L2q:
bl .L1w
b .L0c
.L1S:
bl .L1x
.L0c:
Jg 22,21,0x0F00
hz
.L16:
D 29,27
str xzr,[x23,#152]
C 24,1
.L07:
L 24,12
gy .L14
gQ
BS 26,24,1
N 5,25,26
gM
go 6,.L1L
bl .Lk
N 5,25,26
.L1L:
N 6,23,26
N 7,23,24
gO
C 9,60
L 28,2
gr .L0a
r 10,23,144
gG 10,.L0a
C 9,48
.L0a:
M 9,6,9
U 9,9,6
O 8,9
gq .L1k
f 26,26,1
gq .L1N
.L2s:
N 5,25,26
gM
go 6,.L1e
bl .Lk
.L1e:
f 26,26,1
gy .L2s
.L1N:
G 24,24,1
b .L07
.L1k:
gV
G 27,27,1
L 27,650
gy .L8
hr
b.le .L0k
YR
d 8,23,26
d 10,23,24
go 26,.L0j
gW
go 12,.L1h
.L1s:
gU
gr .L1s
.L1h:
tbz x26,#0,.L0j
hd
.L0j:
d 9,25,26
G 12,24,1
L 12,12
gy .L1l
ha
.L1U:
gN
gr .L1U
.L1l:
r 4,23,136
L 4,0
C 5,16
C 6,1
j 5,5,6,gt
O 10,5
gq .L0k
tst x27,#255
gr .L1i
.L0k:
bl .L1
.L1i:
L 24,1
BS 4,24,1
j 24,4,24,gt
b .L07
.L14:
f 28,28,1
b.eq .Lj
g 4,27,29
r 5,23,144
gG 5,.L1t
go 4,.Lj
b .L1b
.L1t:
L 4,16
gq .Lj
.L1b:
bl .L1
b .L16
.Lj:
r 4,23,144
gG 4,.L8
O 27,29
gr .L1J
r 4,23,152
go 4,.L0R
.L1J:
bl .L1
.L0R:
C 28,0
C 24,1
.L8d_lp:
L 24,12
gy .L8
L 28,16
gy .L8
gQ
BS 26,24,1
.L0Q:
N 5,25,26
gM
go 6,.L0P
bl .Lk
.L0P:
f 26,26,1
gy .L0Q
N 8,23,24
C 10,0
.L11:
N 5,25,10
N 6,23,10
hg
T 8,8,7
G 10,10,1
O 10,24
gq .L11
C 26,0
.L12:
N 6,23,26
a 9,6,7
g 9,9,6
U 9,9,7
O 8,9
gq .L02
N 5,25,26
hg
g 8,8,7
G 26,26,1
O 26,24
gq .L12
G 24,24,1
b .L8d_lp
.L02:
D 29,26
.L0S:
BS 26,24,1
gQ
N 5,25,26
N 6,23,26
N 7,23,24
gO
gV
hr
b.le .L0N
YR
d 8,23,26
d 10,23,24
go 26,.Li
gW
go 12,.L0T
.L0W:
gU
gr .L0W
.L0T:
tbz x26,#0,.Li
hd
.Li:
d 9,25,26
G 12,24,1
L 12,12
gy .L0U
ha
.L0V:
gN
gr .L0V
.L0U:
L 10,16
gy .L0O
.L0N:
bl .L1
.L0O:
D 24,26
O 24,29
b.gt .L0S
G 28,28,1
G 27,27,1
C 4,1
O 29,4
j 24,29,4,gt
b .L8d_lp
.L8:
D 0,27
o 27,28,80
o 25,26,64
o 23,24,48
o 21,22,32
o 19,20,16
ldp x29,x30,[sp],#96
ret
