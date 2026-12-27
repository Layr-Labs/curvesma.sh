.arch armv8.7-a+ls64
.text
.macro gn a,b,c,d
add x\a,x\b,#\c,lsl #\d
.endm
.macro go a,b
cbz x\a,\b
.endm
.macro gp a
b.lt \a
.endm
.macro gq a,b
ldr x\a,[sp,#\b]
.endm
.macro gr a
b.ne \a
.endm
.macro gu a,b
st64b x\a,[x\b]
.endm
.macro gw a,b,c
str x\a,[x\b,x\c]
.endm
.macro gx a,b
csel x\a,x\b,xzr,gt
.endm
.macro gA a,b,c
asr x\a,x\b,x\c
.endm
.macro gB a,b,c
lsl x\a,x\b,x\c
.endm
.macro gC a
b.ge \a
.endm
.macro gD a,b,c
str x\a,[x\b,#\c]
.endm
.macro gE a,b,c
lsr x\a,x\b,x\c
.endm
.macro gF a,b,c
ldp x\a,x\b,[x\c]
.endm
.macro gG a,b,c
sdiv x\a,x\b,x\c
.endm
.macro gH a,b
str x\a,[sp,#\b]
.endm
.macro gI a,b
cbnz x\a,\b
.endm
.macro gJ a,b
clz x\a,x\b
.endm
.macro gK a,b,c,d
stp x\a,x\b,[x\c],#\d
.endm
.macro gL a,b,c
eor x\a,x\b,x\c
.endm
.macro gM
n 0,16
YL
gu 8,16
gu 0,17
Ya 0,1,16,64
Ya 2,3,17,64
Yi 2,3,16,64
Yi 0,1,17,64
Ya 0,1,16,80
Ya 2,3,17,80
Yi 2,3,16,80
Yi 0,1,17,80
.endm
.macro gN
K4 1,5,20,21
Kb
K4 6,7,8,9
K4 4,5,10,11
K4 2,3,12,13
K4 0,1,14,15
.endm
.macro gO
Y5 9,3,5
Y0 10,3,5
Y3 7,7,9
Y8 8,8,10
Y5 9,4,6
Y0 10,4,6
Y3 7,7,9
Y8 8,8,10
.endm
.macro gP
Y5 7,3,5
Y0 8,3,5
Y3 0,0,7
Y8 1,1,8
Y5 7,4,6
Y0 8,4,6
Y3 0,0,7
Y8 1,1,8
.endm
.macro gQ
gn 6,5,2048,12
Yr 6,6,24
.endm
.macro gR
Yo 0,1
Yq 0,0,26
Yu 6,0
Yw 6,0,6,gt
neg x0,x0
Yu 6,0
Yw 6,0,6,lt
.endm
.macro gS
n 0,17
Ys 17,17,128
YL
Y6 8,0,8
Y6 9,1,9
Y6 10,2,10
Y6 11,3,11
.endm
.macro gT
Yn 0,27
Yj 26,27,48
YU
ret
.endm
.macro gU
Y2 0,30,8,0
Y2 1,30,9,1
Y2 2,30,10,2
Y2 3,30,11,3
.endm
.macro gV
Y5 8,5,5
Yr 8,8,24
Y5 8,8,6
Yr 8,8,24
Y6 8,7,8
.endm
.macro gW
A4 20,21,28,64
A4 22,23,28,80
A4 24,25,28,96
.endm
.macro gX
Ys 25,25,1
Yv 25,12
.endm
.macro gY
Ys 26,26,1
Yv 26,12
.endm
.macro gZ
Yn 2,26
Yn 3,27
bl .Lw48_div128_rnd
.endm
.macro ha
YC 16,15,15,1
YC 16,24,16,4
Yo 6,0
.endm
.macro hd
Y7 6,6,4
Yu 6,5
Yw 5,6,5,gt
b .Lp
.endm
.macro he
gE 0,0,5
gB 4,1,6
.endm
.macro hg
gJ 4,1
Yo 5,66
Y7 5,5,4
Yv 5,64
.endm
.macro hj
Yo 6,64
Y7 6,6,5
.endm
.macro hn
Ys 7,7,1
Yv 7,12
.endm
.macro ho
YZ
Y4 0,0,10
sbc x1,x1,x11
YX
.endm
.macro hq
AG 4,0,24
Yq 5,1,40
Yx 4,4,5
.endm
.macro hr
Yo 24,0
Yo 25,0
.endm
.macro hu
Ys 5,5,1
Yv 5,6
.endm
.macro hv
gn 22,21,1,12
Jg 22,22,0x600
.endm
.macro hy
gn 23,21,1,12
Jg 23,23,0x400
.endm
.macro hz
gu 8,16
Ys 16,16,128
gu 0,16
.endm
.macro hA
udiv x0,x0,x2
gB 0,0,5
b .Ll
.endm
.macro hB a,b,c
Yn \a,\b
Yn \b,\c
Yn \c,\a
.endm
.macro hC a,b,c,d,e,f,g
Y1 \a,\b,\c,\a
Ya \d,\c,\e,\f
Y1 \a,\g,\d,\a
.endm
.macro hD a
Yo \a,0
.endm
.macro hF a
Yz \a,\a,1
.endm
.macro hG a,b
Ys \a,\a,\b
.endm
.macro hH a,b,c,d
YC \a,\b,\b,\c
Yq \a,\a,\d
.endm
.macro hI a,b,c,d
Y5 \a,\b,\c
Y0 \d,\b,\c
.endm
.macro hJ a,b,c
YC \a,19,\b,\c
.endm
.macro hK a,b,c
Yu \a,\b
Yw \b,\a,\b,\c
.endm
.macro hL a,b
hF \a
gr \b
.endm
.macro hM a
hG \a,1
.endm
.macro hN a,b,c
hM \a
Yv \a,\b
gp \c
.endm
.macro hO a,b
Y6 \a,\b,\a
.endm
.macro hP a,b,c
YC \a,\b,\b,\c
Yq \a,\a,\c
.endm
.macro hQ a
Yr \a,\a,24
.endm
.macro hR a,b,c
Y1 \a,\b,\c,\a
.endm
.macro hS a,b,c
Y2 \a,\b,\c,\a
.endm
.macro hT a,b,c,d
Y4 \a,\a,\b
sbc \c,\c,\d
.endm
.macro hU a,b,c
gA \a,\a,\b
Yq \a,\a,\c
.endm
.macro hV a,b,c,d,e
gE \a,\a,\b
gB \c,\d,\e
Yx \a,\a,\c
.endm
.macro hW a,b
hJ \a,\b,7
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
gN
.endm
.macro T1
L 0,27
u 27,64
K6 0
K4 0,4,20,21
gN
.endm
.macro T2
K6 0
K4 0,4,20,21
G 0,19
gN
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
gq 28,112
gW
L 8,28
Jg 29,30,64
mov x16,#4
.p2align 4
.L\p\()1:
gH 16,128
Ki \m1
L 8,28
Ki \m1
gq 16,128
JC 16,1
b.eq .L\p\()2
L 8,28
b .L\p\()1
.L\p\()2:
gH 27,136
Jg 27,30,64
Az 29,28,96
gq 28,120
mov x16,#8
.p2align 4
.L\p\()3:
gH 16,128
L 8,28
gW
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
gq 16,128
JC 16,1
g .L\p\()3
u 29,3584
gH 29,96
gq 27,136
gq 16,104
JC 16,1
gH 16,104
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
m 7,.L0z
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
.L0B:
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
b.eq .L0A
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
b .L0B
.L0A:
Az 27,28,272
Az 25,26,256
Az 23,24,240
Az 21,22,224
Az 19,20,208
Az 29,30,192
add sp,sp,#320
.L0z:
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
m 1,.L0w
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
i .L0y
.p2align 4
.L0v:
N4
N4
JC 29,2
c .L0v
.L0y:
f 29,29,2
b.eq .L0x
N4
.L0x:
Ka 112
.L0w:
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
gq 30,96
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
gq 11,16
K9 112
gH 11,96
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
m 5,.L0s
K9 112
D 20,0,23,1
D 24,2,25,3
D 26,4,27,5
D 19,6,28,7
JC 27,4
i .L0u
.p2align 4
.L0r:
AF 21,22,28,16
Nh 23
AF 21,22,28,16
Nh 24
AF 21,22,28,16
Nh 25
AF 21,22,28,16
Nh 26
JC 27,4
c .L0r
.L0u:
f 27,27,4
b.eq .L0t
.L0q:
AF 21,22,28,16
Nh 23
JC 27,1
g .L0q
.L0t:
Ka 112
.L0s:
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
gL 3,3,4
gL 3,3,5
gL 1,1,3
gL 2,2,3
gL 6,6,3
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
gJ 4,24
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
gG 5,5,9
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
hv
Zl 1,22
.endm
.macro Vk
Zc 9,5,6
gG 9,9,8
Zc 10,7,6
gG 10,10,8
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
he
Ar 0,0,4
.endm
.macro Vp
Z6 4,14,26
V3
Zk 6,0
.endm
.macro Vq
Ar 5,5,6
gG 7,5,22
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
.macro Y0 a,b,c
B \a,\b,\c
.endm
.macro Y1 a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro Y2 a,b,c,d
P \a,\b,\c,\d
.endm
.macro Y3 a,b,c
adds x\a,x\b,x\c
.endm
.macro Y4 a,b,c
subs x\a,x\b,x\c
.endm
.macro Y5 a,b,c
mul x\a,x\b,x\c
.endm
.macro Y6 a,b,c
add x\a,x\b,x\c
.endm
.macro Y7 a,b,c
sub x\a,x\b,x\c
.endm
.macro Y8 a,b,c
adc x\a,x\b,x\c
.endm
.macro Ya a,b,c,d
A4 \a,\b,\c,\d
.endm
.macro Yi a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro Yj a,b,c
Az \a,\b,\c
.endm
.macro Yk a,b,c
B1 \a,\b,\c
.endm
.macro Yl a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro Yn a,b
mov x\a,x\b
.endm
.macro Yo a,b
mov x\a,#\b
.endm
.macro Yq a,b,c
lsl x\a,x\b,#\c
.endm
.macro Yr a,b,c
asr x\a,x\b,#\c
.endm
.macro Ys a,b,c
Jg \a,\b,\c
.endm
.macro Yu a,b
cmp x\a,x\b
.endm
.macro Yv a,b
cmp x\a,#\b
.endm
.macro Yw a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro Yx a,b,c
Ar \a,\b,\c
.endm
.macro Yz a,b,c
subs x\a,x\b,#\c
.endm
.macro YA a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro YB a,b,c
str x\a,[x\b,x\c,lsl #3]
.endm
.macro YC a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro YD
stp x29,x30,[sp,#-64]!
Yk 22,23,16
Yk 24,25,32
Yk 26,27,48
.endm
.macro YE
add x25,x21,#1,lsl #12
.endm
.macro YF
Jg 24,21,0x0F00
.endm
.macro YG
Jg 25,25,0x400
.endm
.macro YH
gn 29,21,1,12
Jg 29,29,0x580
.endm
.macro YI
hv
.endm
.macro YJ
Jg 23,21,0x0A00
.endm
.macro YK
Yj 24,25,32
Yj 22,23,16
.endm
.macro YL
n 8,17
.endm
.macro YM
AF 8,9,10,16
AF 2,3,11,16
hS 5,8,2
hS 5,9,3
.endm
.macro YN
subs x0,xzr,x0
sbc x1,xzr,x1
.endm
.macro YO
hR 13,9,12
str x13,[x14],#8
hG 10,96
hF 17
.endm
.macro YP
n 0,17
hG 17,64
gu 0,16
hG 16,64
.endm
.macro YQ
ldr x8,[x10],#8
ldr x9,[x11],#8
hS 5,8,9
hF 6
.endm
.macro YR
Y5 9,5,6
gG 9,9,8
Y5 10,7,6
gG 10,10,8
.endm
.macro YS
ldr x0,[x8],#104
Yu 0,24
Yw 24,0,24,gt
Yz 7,7,1
.endm
.macro YT
Yj 28,30,32
Yj 21,22,16
ldp x19,x20,[sp],#64
.endm
.macro YU
YK
ldp x29,x30,[sp],#64
.endm
.macro YV
Yo 4,1
Yw 9,9,4,ge
gG 5,5,9
YB 5,13,15
.endm
.macro YW
Yr 4,5,24
YB 4,29,15
YA 9,25,15
Yv 9,1
.endm
.macro YX
hM 6
.endm
.macro YY
Ak 8,10
Ak 2,11
hS 5,8,2
.endm
.macro YZ
hI 10,8,9,11
.endm
.Lw48_div128_rnd:
gI 3,.Lk
Yr 4,0,63
Yu 4,1
gr .Lk
Yr 7,0,63
gL 5,0,7
Y7 5,5,7
Yx 6,5,2
tst x6,#0xC000000000000000
gr .Lk
add x5,x5,x2,lsr #1
udiv x0,x5,x2
go 7,.L14
neg x0,x0
.L14:
ret
.Lk:
Yr 7,1,63
go 7,.L0V
YN
.L0V:
Y3 4,0,0
Y8 5,1,1
Yu 5,3
b.lo .L0l
b.hi .L1u
Yu 4,2
b.ls .L0l
.L1u:
go 3,.L1s
gJ 4,3
Yo 5,72
Y7 5,5,4
go 1,.Lp
gJ 4,1
Yo 6,66
hd
.L1s:
go 1,.L0P
hg
gC .Lj
gE 6,2,5
Yv 6,1024
b.lo .Lj
gJ 4,2
Yo 6,8
hd
.L0P:
gJ 4,2
Yo 5,8
Y4 5,5,4
b.le .L1h
.Lp:
Yv 5,64
gC .L1m
hj
hV 2,5,4,3,6
he
Yx 0,0,4
gI 2,.L7
Yo 0,1
b .Ll
.L1m:
BS 5,5,64
gE 2,3,5
gE 0,1,5
b .L7
.L1h:
gI 1,.Lj
tst x0,#0xC000000000000000
b.eq .L7
AG 0,0,2
AG 2,2,2
b .L7
.Lj:
hg
gC .L1o
hj
he
Yx 0,0,4
hA
.L1o:
BS 6,5,64
gE 0,1,6
hA
.L7:
add x0,x0,x2,lsr #1
udiv x0,x0,x2
.Ll:
go 7,.L0T
neg x0,x0
.L0T:
ret
.L0l:
hD 0
ret
.p2align 4
.L02:
hD 16
.L2F:
hW 3,16
YC 14,1,16,7
Ya 4,5,3,0
Ya 6,7,3,16
Ya 8,9,3,32
Yo 17,6
Yn 10,0
.L21:
Ya 11,12,10,0
Y5 13,4,11
hC 13,5,12,11,10,16,6
hC 13,7,12,11,10,32,8
YO
gr .L21
Yv 2,6
b.eq .L2u
Ya 4,5,3,48
Ya 6,7,3,64
Ya 8,9,3,80
Yo 17,6
.L2C:
Ya 11,12,10,48
Y5 13,4,11
hC 13,5,12,11,10,64,6
hC 13,7,12,11,10,80,8
YO
gr .L2C
.L2u:
hM 16
Yu 16,2
gp .L2F
ret
.p2align 4
.L00:
gJ 4,24
Yo 17,34
Y4 17,17,4
gx 17,17
YJ
YF
YE
YG
YH
hD 14
.L2r:
hH 13,14,1,4
Y6 12,23,13
hO 13,24
hD 15
Yn 16,24
.L1R:
Yu 15,14
gC .L2s
YA 5,12,15
hU 5,17,24
go 15,.L1J
Yn 10,29
Yn 11,16
Yn 6,15
.L2x:
YQ
gr .L2x
.L1J:
YW
YV
hG 16,48
hM 15
b .L1R
.L2s:
YA 5,12,14
hU 5,17,24
go 14,.L11
Yn 10,29
Yn 11,13
Yn 6,14
.L2a:
YQ
gr .L2a
.L11:
hQ 5
YB 5,25,14
hN 14,6,.L2r
Yn 0,17
ret
.p2align 4
.L0d:
YF
YE
YG
Yo 14,1
hD 15
.L0p:
Yv 14,6
gC .L4
hP 16,14,1
BS 17,14,1
.L2A:
Yv 17,0
gp .L23
Y6 4,16,17
YA 5,24,4
gQ
go 6,.L0m
YC 7,19,14,7
hW 8,17
.irp off,0,16,32
ldp x9,x10,[x7,#\off]
ldp x11,x12,[x8,#\off]
Y2 9,6,11,9
Y2 10,6,12,10
stp x9,x10,[x7,#\off]
.endr
sub x5,x5,x6,lsl #24
YB 5,24,4
go 17,.L0m
YC 7,24,16,3
YC 8,17,17,1
YC 8,24,8,4
Yn 9,17
.L2j:
Ak 11,7
ldr x13,[x8],#8
hS 11,6,13
str x11,[x7],#8
hL 9,.L2j
.L0m:
BS 17,17,1
b .L2A
.L23:
BS 17,14,1
Y6 4,16,17
YA 5,24,4
YA 6,25,17
YA 7,25,14
gV
Yv 6,0
b.le .L1Q
Yo 9,48
Y5 9,6,9
Yr 9,9,6
Yu 8,9
gC .L2b
.L1Q:
hW 10,14
hW 11,17
.irp off,0,16,32
ldp x0,x1,[x10,#\off]
ldp x2,x3,[x11,#\off]
stp x2,x3,[x10,#\off]
stp x0,x1,[x11,#\off]
.endr
hM 15
Yv 15,80
gC .L4
Yv 8,0
b.le .L4
Yv 6,0
b.le .L4
YR
YB 8,25,17
YB 10,25,14
go 17,.L0Y
YC 11,24,16,3
YC 12,17,17,1
YC 12,24,12,4
Yn 13,17
.L2k:
Ak 0,11
Ak 1,12
str x1,[x11],#8
str x0,[x12],#8
hL 13,.L2k
.L0Y:
YB 9,24,4
Ys 12,14,1
Yv 12,6
gC .L1x
hH 13,12,1,4
hO 13,24
YC 13,13,17,3
Yo 0,6
Y7 0,0,12
.L1I:
gF 1,2,13
Y5 3,5,2
hQ 3
Y7 3,1,3
Y5 11,9,3
hQ 11
hO 11,2
gK 11,3,13,48
hL 0,.L1I
.L1x:
Yv 10,0
b.le .L4
Yv 14,1
BS 4,14,1
Yw 14,4,14,gt
b .L0p
.L2b:
hM 14
b .L0p
.L4:
Yn 0,15
ret
.p2align 4
.L01:
stp x29,x30,[sp,#-48]!
Yk 22,23,16
Yk 24,25,32
Yn 0,20
YI
Yn 1,22
Yo 2,6
bl .L02
YJ
hr
.L2q:
hW 29,25
Ya 0,1,29,0
Ya 2,3,29,16
Ya 4,5,29,32
hP 16,25,1
hD 14
.L1U:
YC 17,22,14,7
Ya 6,7,17,0
Y5 15,0,6
hC 15,1,7,6,17,16,2
hC 15,3,7,6,17,32,4
hR 15,5,7
Y6 8,16,14
YB 15,23,8
hP 9,14,1
Y6 9,9,25
YB 15,23,9
Yu 25,14
gr .L28
hK 15,24,gt
.L28:
hM 14
Yu 14,25
b.le .L1U
hN 25,6,.L2q
bl .L00
YK
ldp x29,x30,[sp],#48
ret
.p2align 4
.L1i:
YD
YJ
gF 0,1,23
Yl 2,23,104
Y5 3,4,1
Y6 5,0,3
Y6 6,5,3
Y6 6,6,2
stp x6,x5,[x23]
Yi 5,0,23,96
Yo 7,2
Ys 8,23,192
Ys 9,23,96
.L2E:
YA 0,23,7
YA 1,9,7
Y1 2,4,1,0
YB 2,23,7
YB 0,9,7
stp x2,x0,[x8]
hG 8,96
hn
gp .L2E
YE
YG
Yl 27,25,136
gA 10,6,27
AG 11,10,30
gI 11,.Li
Yv 10,16
gp .Li
YF
gD 10,25,0
gA 11,5,27
Yq 12,11,24
gG 12,12,10
gD 12,24,96
Yl 0,23,104
hU 0,27,24
hS 0,11,12
Yr 13,0,24
Yv 13,16
gp .Li
gD 13,25,8
Ys 8,23,192
Ys 9,24,192
Yo 7,10
.L1X:
AF 0,1,8,96
gA 0,0,27
Yq 2,0,24
gG 2,2,10
hU 1,27,24
hS 1,0,12
gG 3,1,13
gK 2,3,9,96
hL 7,.L1X
gT
.Li:
hD 24
Yo 7,12
Yn 8,23
.L2v:
YS
gr .L2v
b .L1
.p2align 4
.L1j:
YD
YJ
gn 8,21,2,12
Jg 9,8,0x500
Yn 10,23
Yo 7,72
Yv 3,3
gr .L0j
.L2B:
AF 0,1,8,16
AF 2,3,9,16
YC 0,2,0,1
YC 1,3,1,1
gK 0,1,10,16
hL 7,.L2B
b .L1P
.L0j:
AF 0,1,8,16
AF 2,3,9,16
YC 0,0,2,1
YC 1,1,3,1
gK 0,1,10,16
hL 7,.L0j
.L1P:
hD 24
Yo 7,12
Yn 8,23
.L1H:
YS
gr .L1H
b .L1
.p2align 4
.L2:
YD
hD 4
hD 5
.L0O:
hW 6,5
n 8,6
.irp r,x8,x9,x10,x11,x12,x13,x14,x15
eor x7,\r,\r,asr #63
Yx 4,4,7
.endr
Ya 8,9,6,64
Ya 10,11,6,80
.irp r,x8,x9,x10,x11
eor x7,\r,\r,asr #63
Yx 4,4,7
.endr
hN 5,12,.L0O
AG 26,4,13
Ys 0,20,1152
YI
Yn 1,22
Yo 2,12
bl .L02
YJ
gI 26,.LV
hr
hD 16
.L1L:
hW 29,25
n 0,29
hD 26
.L20:
YC 17,22,26,7
YL
Y5 27,0,8
hR 27,1,9
hR 27,2,10
hR 27,3,11
hR 27,4,12
hR 27,5,13
Y5 8,6,14
hR 8,7,15
Ya 9,10,29,64
Ya 11,12,17,64
hR 8,9,11
hR 8,10,12
Ya 9,10,29,80
Ya 11,12,17,80
hR 8,9,11
hR 8,10,12
Y6 13,27,8
YC 14,16,26,3
hH 15,26,1,5
YC 15,15,25,3
gw 13,23,14
gw 13,23,15
gn 9,21,2,12
gw 27,9,14
gw 27,9,15
Jg 9,9,0x500
gw 8,9,14
gw 8,9,15
Yu 25,26
gr .L26
hK 13,24,gt
.L26:
hM 26
Yu 26,25
b.le .L20
hG 16,96
gX
gp .L1L
b .LG
.LV:
hD 10
hD 11
hD 25
.L0L:
hW 29,25
YC 17,22,25,7
hD 12
hD 13
hD 2
.L0F:
YA 3,29,2
YA 4,17,2
hI 5,3,4,6
Y3 12,12,5
Y8 13,13,6
hN 2,12,.L0F
Yu 13,11
gp .Lc
b.gt .L0G
Yu 12,10
b.ls .Lc
.L0G:
Yn 10,12
Yn 11,13
.Lc:
gX
gp .L0L
go 11,.LI
gJ 4,11
Yo 5,72
Y7 14,5,4
b .L6
.LI:
go 10,.LY
gJ 4,10
Yo 5,8
Y4 14,5,4
gx 14,14
b .L6
.LY:
hD 14
.L6:
Yo 15,64
Y7 15,15,14
hr
hD 16
.L0M:
hW 29,25
hD 26
.L0N:
YC 17,22,26,7
Ya 3,4,29,0
Ya 5,6,17,0
hI 0,3,5,1
hI 7,4,6,8
Y3 0,0,7
Y8 1,1,8
Ya 3,4,29,16
Ya 5,6,17,16
gP
Ya 3,4,29,32
Ya 5,6,17,32
gP
Ya 3,4,29,48
Ya 5,6,17,48
hI 7,3,5,8
hI 9,4,6,10
Y3 7,7,9
Y8 8,8,10
Ya 3,4,29,64
Ya 5,6,17,64
gO
Ya 3,4,29,80
Ya 5,6,17,80
gO
Y3 9,0,7
Y8 10,1,8
go 14,.Ld
Yv 14,64
gC .LH
hV 0,14,3,1,15
hV 7,14,3,8,15
hV 9,14,3,10,15
b .Ld
.LH:
BS 3,14,64
gA 0,1,3
gA 7,8,3
gA 9,10,3
.Ld:
YC 11,16,26,3
hH 12,26,1,5
YC 12,12,25,3
gw 9,23,11
gw 9,23,12
gn 13,21,2,12
gw 0,13,11
gw 0,13,12
Jg 13,13,0x500
gw 7,13,11
gw 7,13,12
Yu 25,26
gr .L0H
hK 9,24,gt
.L0H:
hM 26
Yu 26,25
b.le .L0N
hG 16,96
gX
gp .L0M
.LG:
Yv 28,2
gr .L1
gq 0,56
gI 0,.L1
gn 0,21,1,12
Jg 0,0,0x400
Yl 0,0,144
gI 0,.L1
hD 22
.L22:
Yn 25,22
Yo 8,104
Y5 9,22,8
Y6 11,23,9
ldr x6,[x11],#104
Ys 7,22,1
.L2t:
ldr x10,[x11],#104
Yu 10,6
gC .L2m
Yn 6,10
Yn 25,7
.L2m:
hn
gp .L2t
Yu 25,22
b.eq .L1z
hW 16,22
hW 17,25
gM
Yo 8,96
Y5 16,22,8
hO 16,23
Y5 17,25,8
hO 17,23
.irp off,0,16,32,48,64,80
ldp x0,x1,[x16,#\off]
ldp x2,x3,[x17,#\off]
stp x2,x3,[x16,#\off]
stp x0,x1,[x17,#\off]
.endr
Yo 7,12
Yn 9,23
.L1T:
YA 0,9,22
YA 1,9,25
YB 1,9,22
YB 0,9,25
hG 9,96
hL 7,.L1T
.L1z:
hN 22,11,.L22
.L1:
gJ 4,24
Yo 27,34
Y4 27,27,4
gx 27,27
YF
YE
YG
gD 27,25,136
YH
hD 26
Yn 12,23
Yn 13,24
.L1N:
hD 15
Yn 16,24
.L2z:
Yu 15,26
gC .L1W
YA 5,12,15
hU 5,27,24
go 15,.L0n
Yn 10,29
Yn 11,16
AG 6,15,1
go 6,.L2i
.L25:
YM
hL 6,.L25
.L2i:
tbz x15,#0,.L0n
YY
.L0n:
YW
YV
hG 16,96
hM 15
b .L2z
.L1W:
YA 5,12,26
hU 5,27,24
go 26,.L05
Yn 10,29
Yn 11,13
AG 6,26,1
go 6,.L1w
.L1c:
YM
hL 6,.L1c
.L1w:
tbz x26,#0,.L05
YY
.L05:
hQ 5
Yv 5,16
gp .Lx
YB 5,25,26
hG 12,96
hG 13,96
gY
gp .L1N
gT
.Lx:
stp x19,x20,[sp,#-64]!
Yk 21,22,16
Yk 28,30,32
YF
YE
YG
YH
hD 26
Yn 19,23
Yn 20,24
.L0C:
hD 22
Yn 28,24
.L0D:
Yu 22,26
gC .Lr
YA 5,19,22
Yq 0,5,24
Yr 1,5,40
hD 6
.L0E:
Yu 6,22
gC .LT
YA 8,29,6
YA 9,28,6
ho
b .L0E
.LT:
hq
YB 4,29,22
YA 2,25,22
Yv 2,1
Yo 4,1
Yw 2,2,4,ge
hD 3
bl .Lw48_div128_rnd
YB 0,20,22
hG 28,96
hM 22
b .L0D
.Lr:
YA 5,19,26
Yq 0,5,24
Yr 1,5,40
hD 6
.LN:
Yu 6,26
gC .Ly
YA 8,29,6
YA 9,20,6
ho
b .LN
.Ly:
hq
Yv 4,256
gC .LE
go 26,.L9
gq 15,0
hD 12
BS 22,26,1
.LL:
YA 5,20,22
gQ
go 6,.L8
Yo 12,1
gR
YC 16,15,26,7
YC 17,15,22,7
hD 7
.LJ:
YA 8,16,7
YA 9,17,7
hS 8,6,9
YB 8,16,7
hn
gp .LJ
sub x5,x5,x6,lsl #24
YB 5,20,22
go 22,.L8
hH 16,22,1,5
hO 16,24
hD 7
.LK:
YA 8,20,7
YA 9,16,7
hS 8,6,9
YB 8,20,7
hM 7
Yu 7,22
gp .LK
.L8:
hF 22
gC .LL
go 12,.L9
YT
Yj 26,27,48
YU
b .L2
.L9:
Yv 4,1
Yo 5,1
Yw 4,4,5,ge
.LE:
YB 4,25,26
hG 19,96
hG 20,96
gY
gp .L0C
hD 4
hD 6
.LO:
YA 5,25,6
hK 5,4,gt
YX
Yv 6,12
gp .LO
gJ 5,4
Yo 27,34
Y4 27,27,5
gx 27,27
gD 27,25,136
go 27,.LA
hD 6
Yo 7,1
.LR:
YA 5,25,6
gA 5,5,27
Yv 5,1
Yw 5,5,7,ge
YB 5,25,6
YX
Yv 6,12
gp .LR
.LA:
YT
gT
.p2align 4
.L06:
gD 30,23,128
gD 24,23,152
gR
Yn 30,6
sub x5,x5,x6,lsl #24
YB 5,25,26
hW 16,24
hW 17,26
n 0,16
YL
gU
hS 4,30,12
hS 5,30,13
hS 6,30,14
hS 7,30,15
gu 0,16
Ya 0,1,16,64
Ya 2,3,16,80
Ya 8,9,17,64
Ya 10,11,17,80
gU
Yi 0,1,16,64
Yi 2,3,16,80
go 26,.L0e
Yn 16,25
hH 17,26,1,5
hO 17,22
AG 9,26,1
go 9,.L2d
.L2l:
gF 0,1,16
AF 2,3,17,16
hS 0,30,2
hS 1,30,3
gK 0,1,16,16
hL 9,.L2l
.L2d:
tbz x26,#0,.L0e
Ak 0,16
Ak 2,17
hS 0,30,2
str x0,[x16]
.L0e:
Yl 30,23,128
ret
.p2align 4
.globl w48_dq_p6_copy_ls64_asm
w48_dq_p6_copy_ls64_asm:
Yn 16,0
Yn 17,1
go 2,.L1Z
gS
hO 12,4
hO 13,5
hO 14,6
hO 15,7
hz
BS 17,17,64
gS
BS 16,16,64
hz
hG 16,64
hG 17,64
Yo 10,20
b .L0k
.L1Z:
Yo 10,24
.L0k:
YP
hL 10,.L0k
go 3,.L1v
Yn 16,4
Yn 17,5
Yn 10,3
.L2w:
YP
hL 10,.L2w
.L1v:
ret
.p2align 4
.globl w48_hnf_lll12_ls64_asm
w48_hnf_lll12_ls64_asm:
stp x29,x30,[sp,#-96]!
Yk 19,20,16
Yk 21,22,32
Yk 23,24,48
Yk 25,26,64
Yk 27,28,80
Yn 19,0
Yn 20,1
Yn 21,2
gI 3,.L1k
Yn 29,4
hD 8
hD 9
hD 10
hD 11
hD 12
hD 13
hD 14
hD 15
Yn 5,19
Yo 6,24
.L1S:
gu 8,5
hG 5,64
hL 6,.L1S
Yo 5,1
Yo 6,2
.L1V:
Yq 7,6,7
YC 7,7,6,3
gw 5,19,7
YX
Yv 6,12
gp .L1V
gF 8,9,29
Ya 10,11,29,16
hD 12
Yo 13,1
Yo 14,1
Yq 14,14,50
.L2h:
Yr 16,9,63
gL 5,8,16
gL 6,9,16
hT 5,16,x6,x16
Yr 17,11,63
gL 7,10,17
gL 15,11,17
hT 7,17,x15,x17
Yx 22,6,15
gI 22,.L1n
Yu 5,14
ccmp x7,x14,#2,ls
b.ls .Ls
.L1n:
Yu 6,15
b.hi .L03
b.lo .L1q
Yu 5,7
b.hs .L03
.L1q:
hB 22,8,10
hB 22,9,11
hB 22,12,13
hB 22,5,7
hB 22,6,15
hB 22,16,17
.L03:
Yx 22,7,15
go 22,.Ls
go 6,.L09
gJ 22,6
Yo 23,66
Y7 22,23,22
Yv 22,64
gC .L09
Yo 23,64
Y7 23,23,22
gE 24,5,22
gB 25,6,23
Yx 24,24,25
gE 25,7,22
gB 26,15,23
Yx 25,25,26
go 25,.L1g
udiv x26,x24,x25
b .L5
.L1g:
AG 24,5,32
Yq 25,6,32
Yx 24,24,25
udiv x26,x24,x7
Yq 26,26,32
gI 26,.L5
Yo 26,1
b .L5
.L09:
udiv x26,x5,x7
tbnz x7,#63,.L5
tbnz x7,#62,.L5
Y2 24,26,7,5
Y6 24,24,24
Yu 24,7
cinc x26,x26,hi
.L5:
go 26,.Ls
gL 22,16,17
go 22,.L0R
sub x26,xzr,x26
.L0R:
Y5 22,26,10
umulh x23,x26,x10
hR 23,26,11
Yv 26,0
gC .L1l
Y7 23,23,10
.L1l:
hT 8,22,x9,x23
hS 12,26,13
b .L2h
.Ls:
Yn 22,8
Yn 23,12
Yn 24,10
Yn 25,13
.L1K:
Y5 8,22,22
Y0 9,22,22
Y5 4,23,23
Y0 5,23,23
Y3 8,8,4
Y8 9,9,5
Y5 10,24,24
Y0 11,24,24
Y5 4,25,25
Y0 5,25,25
Y3 10,10,4
Y8 11,11,5
Yu 9,11
b.hi .L07
b.lo .L15
Yu 8,10
b.hs .L07
.L15:
hB 4,22,24
hB 4,23,25
hB 4,8,10
hB 4,9,11
.L07:
Yx 4,10,11
go 4,.L0b
hI 0,22,24,1
hI 4,23,25,5
Y3 0,0,4
Y8 1,1,5
Yn 2,10
Yn 3,11
bl .Lw48_div128_rnd
go 0,.L0b
hS 22,0,24
hS 23,0,25
b .L1K
.L0b:
stp x22,x23,[x19]
Yi 24,25,19,128
hI 4,22,25,5
hI 6,23,24,7
hT 4,6,x5,x7
AG 28,5,63
gF 26,27,29
Yo 14,2
.L2p:
Yq 15,14,4
hO 15,29
gF 8,9,15
Y5 0,8,25
umulh x1,x8,x25
Yr 4,25,63
and x4,x4,x8
Y7 1,1,4
hR 1,9,25
go 28,.L16
YN
.L16:
gZ
Yn 16,0
Y5 0,8,23
umulh x1,x8,x23
Yr 4,23,63
and x4,x4,x8
Y7 1,1,4
hR 1,9,23
gI 28,.L1a
YN
.L1a:
gZ
Yn 17,0
hS 8,16,22
hS 8,17,24
Y5 9,16,23
hR 9,17,25
neg x9,x9
Yq 15,14,7
hO 15,19
stp x8,x9,[x15]
hN 14,12,.L2p
Yo 28,6
.L1b:
hD 4
hD 5
.L1O:
hW 6,5
Yo 7,6
.L2g:
ldr x8,[x6],#8
Yv 8,0
cneg x8,x8,lt
hK 8,4,gt
hL 7,.L2g
hu
gp .L1O
go 4,.L0c
gJ 5,4
hj
Yv 6,14
b.le .L0c
Yz 22,6,21
gx 22,22
Yo 23,8
Yv 6,21
gx 23,23
gn 14,21,1,12
Jg 14,14,0x600
hD 5
.L1Y:
hW 6,5
YC 7,14,5,6
Ya 8,9,6,0
gA 8,8,22
gA 9,9,22
Yi 8,9,7,0
Ya 8,9,6,16
gB 8,8,23
gB 9,9,23
Yi 8,9,7,16
Ya 8,9,6,32
gB 8,8,23
gB 9,9,23
Yi 8,9,7,32
hu
gp .L1Y
Jg 15,21,0x0A00
hD 24
hD 5
.L2o:
YC 6,14,5,6
Ya 0,1,6,0
Ya 2,3,6,16
Ya 4,10,6,32
hP 16,5,1
hD 7
.L2y:
YC 8,14,7,6
Ya 11,12,8,0
Y5 13,0,11
hC 13,1,12,11,8,16,2
hC 13,3,12,11,8,32,4
hR 13,10,12
Y6 8,16,7
YB 13,15,8
hP 9,7,1
Y6 9,9,5
YB 13,15,9
Yu 5,7
gr .L2n
hK 13,24,gt
.L2n:
hM 7
Yu 7,5
b.le .L2y
hu
gp .L2o
bl .L00
bl .L0d
hL 28,.L1b
.L0c:
bl .L01
Yn 27,0
bl .L0d
bl .L01
Yn 27,0
.L2G:
YI
YF
YE
YG
gn 28,21,1,12
Jg 28,28,0x500
Yo 26,6
.L1M:
hW 14,26
hD 15
.L29:
YC 16,22,15,7
Ya 2,3,14,0
Ya 4,5,16,0
hI 0,2,4,1
hI 6,3,5,7
Y3 0,0,6
Y8 1,1,7
go 27,.L2f
Yo 6,64
Y7 6,6,27
hV 0,27,7,1,6
gA 1,1,27
.L2f:
go 15,.L0X
ha
.L24:
YA 8,16,6
YA 9,28,6
Ys 7,28,64
YA 10,7,6
Y5 11,8,9
umulh x12,x8,x9
Yr 13,8,63
and x13,x13,x9
Y7 12,12,13
hR 12,8,10
AG 11,11,24
Yq 13,12,40
Yx 11,11,13
hQ 12
hT 0,11,x1,x12
YX
Yu 6,15
gp .L24
.L0X:
YB 0,28,15
Ys 7,28,64
YB 1,7,15
hN 15,6,.L29
Yo 15,5
.L2D:
YA 0,28,15
Ys 7,28,64
YA 1,7,15
YA 2,25,15
hD 3
bl .Lw48_div128_rnd
go 0,.L0o
Yn 8,0
hW 16,15
.irp off,0,16,32
ldp x9,x10,[x14,#\off]
ldp x11,x12,[x16,#\off]
Y2 9,8,11,9
Y2 10,8,12,10
stp x9,x10,[x14,#\off]
.endr
go 15,.L0o
ha
.L27:
YA 9,16,6
YA 10,25,6
Y5 9,9,10
hQ 9
YZ
YA 12,28,6
Ys 7,28,64
YA 13,7,6
hT 12,10,x13,x11
YB 12,28,6
YB 13,7,6
YX
Yu 6,15
gp .L27
.L0o:
hF 15
gC .L2D
gY
gp .L1M
.L1k:
hD 27
Yo 28,2
hy
gD 3,23,144
Yv 3,2
b.eq .L2c
Yv 3,3
gC .L1y
bl .L2
b .L0a
.L2c:
bl .L1i
b .L0a
.L1y:
bl .L1j
.L0a:
Jg 22,21,0x0F00
hy
.L0S:
Yn 29,27
str xzr,[x23,#152]
Yo 24,1
.L04:
Yv 24,12
gC .L0Q
hH 25,24,1,5
hO 25,22
BS 26,24,1
YA 5,25,26
gQ
go 6,.L1r
bl .L06
YA 5,25,26
.L1r:
YA 6,23,26
YA 7,23,24
gV
Yo 9,60
Yv 28,2
gr .L08
Yl 10,23,144
gI 10,.L08
Yo 9,48
.L08:
Y5 9,6,9
Yr 9,9,6
Yu 8,9
gp .L12
hF 26
gp .L1t
.L2e:
YA 5,25,26
gQ
go 6,.L0W
bl .L06
.L0W:
hF 26
gC .L2e
.L1t:
hM 24
b .L04
.L12:
Yi 5,6,23,96
Yi 7,8,23,112
hW 16,24
hW 17,26
gM
hM 27
Yv 27,650
gC .Ln
Ya 5,6,23,96
Ya 7,8,23,112
Yv 8,0
b.le .L0i
YR
YB 8,23,26
YB 10,23,24
go 26,.L0f
Yn 13,25
hH 14,26,1,5
hO 14,22
AG 12,26,1
go 12,.L0Z
.L1e:
gF 0,1,13
gF 2,3,14
gK 2,3,13,16
gK 0,1,14,16
hL 12,.L1e
.L0Z:
tbz x26,#0,.L0f
Ak 0,13
Ak 1,14
str x1,[x13]
str x0,[x14]
.L0f:
YB 9,25,26
Ys 12,24,1
Yv 12,12
gC .L13
Ys 14,25,96
YC 14,14,26,3
Yo 13,12
Y7 13,13,12
.L1A:
gF 0,1,14
Y5 2,5,1
hQ 2
Y7 2,0,2
Y5 3,9,2
hQ 3
hO 3,1
gK 3,2,14,96
hL 13,.L1A
.L13:
Yl 4,23,136
Yv 4,0
Yo 5,16
Yo 6,1
Yw 5,5,6,gt
Yu 10,5
gp .L0i
tst x27,#255
gr .L10
.L0i:
bl .L2
.L10:
Yv 24,1
BS 4,24,1
Yw 24,4,24,gt
b .L04
.L0Q:
hF 28
b.eq .Lh
Y7 4,27,29
Yl 5,23,144
gI 5,.L1f
go 4,.Lh
b .L0U
.L1f:
Yv 4,16
gp .Lh
.L0U:
bl .L2
b .L0S
.Lh:
Yl 4,23,144
gI 4,.Ln
Yu 27,29
gr .L1p
Yl 4,23,152
go 4,.Ln
.L1p:
bl .L2
.Ln:
Yn 0,27
Yj 27,28,80
Yj 25,26,64
Yj 23,24,48
Yj 21,22,32
Yj 19,20,16
ldp x29,x30,[sp],#96
ret
