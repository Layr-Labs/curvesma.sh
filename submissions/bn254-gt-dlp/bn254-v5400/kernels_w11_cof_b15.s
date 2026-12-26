.arch armv8.7-a+ls64
.text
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
K4 1,5,20,21
Kb
K4 6,7,8,9
K4 4,5,10,11
K4 2,3,12,13
K4 0,1,14,15
.endm
.macro T1
L 0,27
u 27,64
K6 0
K4 0,4,20,21
K4 1,5,20,21
Kb
K4 6,7,8,9
K4 4,5,10,11
K4 2,3,12,13
K4 0,1,14,15
.endm
.macro T2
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
ldr x28,[sp,#112]
A4 20,21,28,64
A4 22,23,28,80
A4 24,25,28,96
L 8,28
Jg 29,30,64
mov x16,#4
.p2align 4
.L\p\()1:
str x16,[sp,#128]
Ki \m1
L 8,28
Ki \m1
ldr x16,[sp,#128]
JC 16,1
b.eq .L\p\()2
L 8,28
b .L\p\()1
.L\p\()2:
str x27,[sp,#136]
Jg 27,30,64
Az 29,28,96
ldr x28,[sp,#120]
mov x16,#8
.p2align 4
.L\p\()3:
str x16,[sp,#128]
L 8,28
A4 20,21,28,64
A4 22,23,28,80
A4 24,25,28,96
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
ldr x16,[sp,#128]
JC 16,1
g .L\p\()3
u 29,3584
str x29,[sp,#96]
ldr x27,[sp,#136]
ldr x16,[sp,#104]
JC 16,1
str x16,[sp,#104]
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
m 7,.L52trd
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
str x7,[x30,#128]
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
.L52trl:
Ku 0
Kv
Ku 16
Kv
Ku 32
Kv
Ku 48
ldr x8,[x30,#64]
JC 8,1
str x8,[x30,#64]
b.eq .L52tre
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
b .L52trl
.L52tre:
Az 27,28,272
Az 25,26,256
Az 23,24,240
Az 21,22,224
Az 19,20,208
Az 29,30,192
add sp,sp,#320
.L52trd:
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
m 1,.L52r3d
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
i .L52r3t
.p2align 4
.L52r32:
N4
N4
JC 29,2
c .L52r32
.L52r3t:
f 29,29,2
b.eq .L52r3e
N4
.L52r3e:
Ka 112
.L52r3d:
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
ldr x30,[sp,#96]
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
ldr x11,[sp,#16]
K9 112
str x11,[sp,#96]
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
add x\d,x\d,#64
.endm
.p2align 4
.globl w52_pw_mul_shoup_fan4_ls64_asm
w52_pw_mul_shoup_fan4_ls64_asm:
m 5,.L52pwd
K9 112
D 20,0,23,1
D 24,2,25,3
D 26,4,27,5
D 19,6,28,7
JC 27,4
i .L52pwt
.p2align 4
.L52pw4:
AF 21,22,28,16
Nh 23
AF 21,22,28,16
Nh 24
AF 21,22,28,16
Nh 25
AF 21,22,28,16
Nh 26
JC 27,4
c .L52pw4
.L52pwt:
f 27,27,4
b.eq .L52pwe
.L52pw1:
AF 21,22,28,16
Nh 23
JC 27,1
g .L52pw1
.L52pwe:
Ka 112
.L52pwd:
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
eor x3,x3,x4
eor x3,x3,x5
eor x1,x1,x3
eor x2,x2,x3
eor x6,x6,x3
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
ldp x\a,x\b,[x\c,#\d]
.endm
.macro Z3 a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro Z4 a,b,c
add x\a,x\b,#\c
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
msub x\a,x\b,x\c,x\d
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
clz x4,x24
Zk 27,34
Za 27,27,4
csel x27,x27,xzr,gt
add x24,x21,#0x0F00
add x25,x21,#1,lsl #12
add x25,x25,#0x400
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
sdiv x5,x5,x9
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
stp x22,x23,[sp,#16]
stp x24,x25,[sp,#32]
stp x26,x27,[sp,#48]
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
add x6,x6,#2048,lsl #12
lsr x6,x6,#24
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
add x22,x21,#1,lsl #12
add x22,x22,#0x600
Zl 1,22
.endm
.macro Vk
Zc 9,5,6
sdiv x9,x9,x8
Zc 10,7,6
sdiv x10,x10,x8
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
lsr x0,x0,x5
lsl x4,x1,x6
orr x0,x0,x4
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
add x23,x21,#0x0A00
Zk 24,0
Zk 25,0
.endm
.p2align 4
.macro Y0 a,b,c
smulh x\a,x\b,x\c
.endm
.macro Y1 a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro Y2 a,b,c,d
msub x\a,x\b,x\c,x\d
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
ldp x\a,x\b,[x\c,#\d]
.endm
.macro Yi a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro Yj a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro Yk a,b,c
stp x\a,x\b,[sp,#\c]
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
add x\a,x\b,#\c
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
orr x\a,x\b,x\c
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
add x24,x21,#0x0F00
.endm
.macro YG
add x25,x25,#0x400
.endm
.macro YH
add x29,x21,#1,lsl #12
add x29,x29,#0x580
.endm
.macro YI
add x22,x21,#1,lsl #12
add x22,x22,#0x600
.endm
.macro YJ
add x23,x21,#0x0A00
.endm
.macro YK
Yj 24,25,32
Yj 22,23,16
.endm
.macro YL
ld64b x8,[x17]
.endm
.macro YM
ldp x8,x9,[x10],#16
ldp x2,x3,[x11],#16
Y2 5,8,2,5
Y2 5,9,3,5
.endm
.macro YN
subs x0,xzr,x0
sbc x1,xzr,x1
.endm
.macro YO
Y1 13,9,12,13
str x13,[x14],#8
Ys 10,10,96
Yz 17,17,1
.endm
.macro YP
ld64b x0,[x17]
Ys 17,17,64
st64b x0,[x16]
Ys 16,16,64
.endm
.macro YQ
ldr x8,[x10],#8
ldr x9,[x11],#8
Y2 5,8,9,5
Yz 6,6,1
.endm
.macro YR
Y5 9,5,6
sdiv x9,x9,x8
Y5 10,7,6
sdiv x10,x10,x8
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
sdiv x5,x5,x9
YB 5,13,15
.endm
.macro YW
Yr 4,5,24
YB 4,29,15
YA 9,25,15
Yv 9,1
.endm
.macro YX
Ys 6,6,1
.endm
.macro YY
ldr x8,[x10]
ldr x2,[x11]
Y2 5,8,2,5
.endm
.macro YZ
Y5 10,8,9
Y0 11,8,9
.endm
.Lw48_div128_rnd:
cbnz x3,.L80p
Yr 4,0,63
Yu 4,1
b.ne .L80p
Yr 7,0,63
eor x5,x0,x7
Y7 5,5,7
Yx 6,5,2
tst x6,#0xC000000000000000
b.ne .L80p
add x5,x5,x2,lsr #1
udiv x0,x5,x2
cbz x7,.L80R
neg x0,x0
.L80R:
ret
.L80p:
Yr 7,1,63
cbz x7,.L80F
YN
.L80F:
Y3 4,0,0
Y8 5,1,1
Yu 5,3
b.lo .L81k
b.hi .L813
Yu 4,2
b.ls .L81k
.L813:
cbz x3,.L80w
clz x4,x3
Yo 5,72
Y7 5,5,4
cbz x1,.L812
clz x4,x1
Yo 6,66
Y7 6,6,4
Yu 6,5
Yw 5,6,5,gt
b .L812
.L80w:
cbz x1,.L805
clz x4,x1
Yo 5,66
Y7 5,5,4
Yv 5,64
b.ge .L80i
lsr x6,x2,x5
Yv 6,1024
b.lo .L80i
clz x4,x2
Yo 6,8
Y7 6,6,4
Yu 6,5
Yw 5,6,5,gt
b .L812
.L805:
clz x4,x2
Yo 5,8
Y4 5,5,4
b.le .L80d
.L812:
Yv 5,64
b.ge .L80m
Yo 6,64
Y7 6,6,5
lsr x2,x2,x5
lsl x4,x3,x6
Yx 2,2,4
lsr x0,x0,x5
lsl x4,x1,x6
Yx 0,0,4
cbnz x2,.L80C
Yo 0,1
b .L80z
.L80m:
sub x5,x5,#64
lsr x2,x3,x5
lsr x0,x1,x5
b .L80C
.L80d:
cbnz x1,.L80i
tst x0,#0xC000000000000000
b.eq .L80C
lsr x0,x0,#2
lsr x2,x2,#2
b .L80C
.L80i:
clz x4,x1
Yo 5,66
Y7 5,5,4
Yv 5,64
b.ge .L80o
Yo 6,64
Y7 6,6,5
lsr x0,x0,x5
lsl x4,x1,x6
Yx 0,0,4
udiv x0,x0,x2
lsl x0,x0,x5
b .L80z
.L80o:
sub x6,x5,#64
lsr x0,x1,x6
udiv x0,x0,x2
lsl x0,x0,x5
b .L80z
.L80C:
add x0,x0,x2,lsr #1
udiv x0,x0,x2
.L80z:
cbz x7,.L80B
neg x0,x0
.L80B:
ret
.L81k:
Yo 0,0
ret
.p2align 4
.L806:
Yo 16,0
.L82i:
YC 3,19,16,7
YC 14,1,16,7
Ya 4,5,3,0
Ya 6,7,3,16
Ya 8,9,3,32
Yo 17,6
Yn 10,0
.L81Y:
Ya 11,12,10,0
Y5 13,4,11
Y1 13,5,12,13
Ya 11,12,10,16
Y1 13,6,11,13
Y1 13,7,12,13
Ya 11,12,10,32
Y1 13,8,11,13
YO
b.ne .L81Y
Yv 2,6
b.eq .L826
Ya 4,5,3,48
Ya 6,7,3,64
Ya 8,9,3,80
Yo 17,6
.L82e:
Ya 11,12,10,48
Y5 13,4,11
Y1 13,5,12,13
Ya 11,12,10,64
Y1 13,6,11,13
Y1 13,7,12,13
Ya 11,12,10,80
Y1 13,8,11,13
YO
b.ne .L82e
.L826:
Ys 16,16,1
Yu 16,2
b.lt .L82i
ret
.p2align 4
.L800:
clz x4,x24
Yo 17,34
Y4 17,17,4
csel x17,x17,xzr,gt
YJ
YF
YE
YG
YH
Yo 14,0
.L823:
YC 13,14,14,1
Yq 13,13,4
Y6 12,23,13
Y6 13,24,13
Yo 15,0
Yn 16,24
.L81M:
Yu 15,14
b.ge .L824
YA 5,12,15
asr x5,x5,x17
Yq 5,5,24
cbz x15,.L81D
Yn 10,29
Yn 11,16
Yn 6,15
.L829:
YQ
b.ne .L829
.L81D:
YW
YV
Ys 16,16,48
Ys 15,15,1
b .L81M
.L824:
YA 5,12,14
asr x5,x5,x17
Yq 5,5,24
cbz x14,.L80O
Yn 10,29
Yn 11,13
Yn 6,14
.L81h:
YQ
b.ne .L81h
.L80O:
Yr 5,5,24
YB 5,25,14
Ys 14,14,1
Yv 14,6
b.lt .L823
Yn 0,17
ret
.p2align 4
.L80v:
YF
YE
YG
Yo 14,1
Yo 15,0
.L82h:
Yv 14,6
b.ge .L80X
YC 16,14,14,1
Yq 16,16,1
sub x17,x14,#1
.L82c:
Yv 17,0
b.lt .L81a
Y6 4,16,17
YA 5,24,4
add x6,x5,#2048,lsl #12
Yr 6,6,24
cbz x6,.L81m
YC 7,19,14,7
YC 8,19,17,7
.irp off,0,16,32
ldp x9,x10,[x7,#\off]
ldp x11,x12,[x8,#\off]
Y2 9,6,11,9
Y2 10,6,12,10
stp x9,x10,[x7,#\off]
.endr
sub x5,x5,x6,lsl #24
YB 5,24,4
cbz x17,.L81m
YC 7,24,16,3
YC 8,17,17,1
YC 8,24,8,4
Yn 9,17
.L81t:
ldr x11,[x7]
ldr x13,[x8],#8
Y2 11,6,13,11
str x11,[x7],#8
Yz 9,9,1
b.ne .L81t
.L81m:
sub x17,x17,#1
b .L82c
.L81a:
sub x17,x14,#1
Y6 4,16,17
YA 5,24,4
YA 6,25,17
YA 7,25,14
Y5 8,5,5
Yr 8,8,24
Y5 8,8,6
Yr 8,8,24
Y6 8,7,8
Yv 6,0
b.le .L81L
Yo 9,48
Y5 9,6,9
Yr 9,9,6
Yu 8,9
b.ge .L81i
.L81L:
YC 10,19,14,7
YC 11,19,17,7
.irp off,0,16,32
ldp x0,x1,[x10,#\off]
ldp x2,x3,[x11,#\off]
stp x2,x3,[x10,#\off]
stp x0,x1,[x11,#\off]
.endr
Ys 15,15,1
Yv 15,80
b.ge .L80X
Yv 8,0
b.le .L80X
Yv 6,0
b.le .L80X
YR
YB 8,25,17
YB 10,25,14
cbz x17,.L80K
YC 11,24,16,3
YC 12,17,17,1
YC 12,24,12,4
Yn 13,17
.L81v:
ldr x0,[x11]
ldr x1,[x12]
str x1,[x11],#8
str x0,[x12],#8
Yz 13,13,1
b.ne .L81v
.L80K:
YB 9,24,4
Ys 12,14,1
Yv 12,6
b.ge .L817
YC 13,12,12,1
Yq 13,13,4
Y6 13,24,13
YC 13,13,17,3
Yo 0,6
Y7 0,0,12
.L81C:
ldp x1,x2,[x13]
Y5 3,5,2
Yr 3,3,24
Y7 3,1,3
Y5 11,9,3
Yr 11,11,24
Y6 11,2,11
stp x11,x3,[x13],#48
Yz 0,0,1
b.ne .L81C
.L817:
Yv 10,0
b.le .L80X
Yv 14,1
sub x4,x14,#1
Yw 14,4,14,gt
b .L82h
.L81i:
Ys 14,14,1
b .L82h
.L80X:
Yn 0,15
ret
.p2align 4
.L803:
stp x29,x30,[sp,#-48]!
Yk 22,23,16
Yk 24,25,32
Yn 0,20
YI
Yn 1,22
Yo 2,6
bl .L806
YJ
Yo 24,0
Yo 25,0
.L822:
YC 29,19,25,7
Ya 0,1,29,0
Ya 2,3,29,16
Ya 4,5,29,32
YC 16,25,25,1
Yq 16,16,1
Yo 14,0
.L81R:
YC 17,22,14,7
Ya 6,7,17,0
Y5 15,0,6
Y1 15,1,7,15
Ya 6,7,17,16
Y1 15,2,6,15
Y1 15,3,7,15
Ya 6,7,17,32
Y1 15,4,6,15
Y1 15,5,7,15
Y6 8,16,14
YB 15,23,8
YC 9,14,14,1
Yq 9,9,1
Y6 9,9,25
YB 15,23,9
Yu 25,14
b.ne .L81f
Yu 15,24
Yw 24,15,24,gt
.L81f:
Ys 14,14,1
Yu 14,25
b.le .L81R
Ys 25,25,1
Yv 25,6
b.lt .L822
bl .L800
YK
ldp x29,x30,[sp],#48
ret
.p2align 4
.L80e:
YD
YJ
ldp x0,x1,[x23]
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
.L82g:
YA 0,23,7
YA 1,9,7
Y1 2,4,1,0
YB 2,23,7
YB 0,9,7
stp x2,x0,[x8]
Ys 8,8,96
Ys 7,7,1
Yv 7,12
b.lt .L82g
YE
YG
Yl 27,25,136
asr x10,x6,x27
lsr x11,x10,#30
cbnz x11,.L80c
Yv 10,16
b.lt .L80c
YF
str x10,[x25,#0]
asr x11,x5,x27
Yq 12,11,24
sdiv x12,x12,x10
str x12,[x24,#96]
Yl 0,23,104
asr x0,x0,x27
Yq 0,0,24
Y2 0,11,12,0
Yr 13,0,24
Yv 13,16
b.lt .L80c
str x13,[x25,#8]
Ys 8,23,192
Ys 9,24,192
Yo 7,10
.L81U:
ldp x0,x1,[x8],#96
asr x0,x0,x27
Yq 2,0,24
sdiv x2,x2,x10
asr x1,x1,x27
Yq 1,1,24
Y2 1,0,12,1
sdiv x3,x1,x13
stp x2,x3,[x9],#96
Yz 7,7,1
b.ne .L81U
Yn 0,27
Yj 26,27,48
YU
ret
.L80c:
Yo 24,0
Yo 7,12
Yn 8,23
.L827:
YS
b.ne .L827
b .L801
.p2align 4
.L80f:
YD
YJ
add x8,x21,#2,lsl #12
add x9,x8,#0x500
Yn 10,23
Yo 7,72
Yv 3,3
b.ne .L81O
.L82d:
ldp x0,x1,[x8],#16
ldp x2,x3,[x9],#16
YC 0,2,0,1
YC 1,3,1,1
stp x0,x1,[x10],#16
Yz 7,7,1
b.ne .L82d
b .L81K
.L81O:
ldp x0,x1,[x8],#16
ldp x2,x3,[x9],#16
YC 0,0,2,1
YC 1,1,3,1
stp x0,x1,[x10],#16
Yz 7,7,1
b.ne .L81O
.L81K:
Yo 24,0
Yo 7,12
Yn 8,23
.L81B:
YS
b.ne .L81B
b .L801
.p2align 4
.L804:
YD
Yo 4,0
Yo 5,0
.L84mb:
YC 6,19,5,7
ld64b x8,[x6]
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
Ys 5,5,1
Yv 5,12
b.lt .L84mb
lsr x26,x4,#13
Ys 0,20,1152
YI
Yn 1,22
Yo 2,12
bl .L806
YJ
cbnz x26,.L84_128
Yo 24,0
Yo 25,0
Yo 16,0
.L81G:
YC 29,19,25,7
ld64b x0,[x29]
Yo 26,0
.L81X:
YC 17,22,26,7
YL
Y5 27,0,8
Y1 27,1,9,27
Y1 27,2,10,27
Y1 27,3,11,27
Y1 27,4,12,27
Y1 27,5,13,27
Y5 8,6,14
Y1 8,7,15,8
Ya 9,10,29,64
Ya 11,12,17,64
Y1 8,9,11,8
Y1 8,10,12,8
Ya 9,10,29,80
Ya 11,12,17,80
Y1 8,9,11,8
Y1 8,10,12,8
Y6 13,27,8
YC 14,16,26,3
YC 15,26,26,1
Yq 15,15,5
YC 15,15,25,3
str x13,[x23,x14]
str x13,[x23,x15]
add x9,x21,#2,lsl #12
str x27,[x9,x14]
str x27,[x9,x15]
add x9,x9,#0x500
str x8,[x9,x14]
str x8,[x9,x15]
Yu 25,26
b.ne .L81d
Yu 13,24
Yw 24,13,24,gt
.L81d:
Ys 26,26,1
Yu 26,25
b.le .L81X
Ys 16,16,96
Ys 25,25,1
Yv 25,12
b.lt .L81G
b .L84_done
.L84_128:
Yo 10,0
Yo 11,0
Yo 25,0
.L84_d:
YC 29,19,25,7
YC 17,22,25,7
Yo 12,0
Yo 13,0
Yo 2,0
.L84_dc:
YA 3,29,2
YA 4,17,2
Y5 5,3,4
Y0 6,3,4
Y3 12,12,5
Y8 13,13,6
Ys 2,2,1
Yv 2,12
b.lt .L84_dc
Yu 13,11
b.lt .L84_dn
b.gt .L84_du
Yu 12,10
b.ls .L84_dn
.L84_du:
Yn 10,12
Yn 11,13
.L84_dn:
Ys 25,25,1
Yv 25,12
b.lt .L84_d
cbz x11,.L84_shlo
clz x4,x11
Yo 5,72
Y7 14,5,4
b .L84_shok
.L84_shlo:
cbz x10,.L84_sh0
clz x4,x10
Yo 5,8
Y4 14,5,4
csel x14,x14,xzr,gt
b .L84_shok
.L84_sh0:
Yo 14,0
.L84_shok:
Yo 15,64
Y7 15,15,14
Yo 24,0
Yo 25,0
Yo 16,0
.L84_i:
YC 29,19,25,7
Yo 26,0
.L84_j:
YC 17,22,26,7
Ya 3,4,29,0
Ya 5,6,17,0
Y5 0,3,5
Y0 1,3,5
Y5 7,4,6
Y0 8,4,6
Y3 0,0,7
Y8 1,1,8
Ya 3,4,29,16
Ya 5,6,17,16
Y5 7,3,5
Y0 8,3,5
Y3 0,0,7
Y8 1,1,8
Y5 7,4,6
Y0 8,4,6
Y3 0,0,7
Y8 1,1,8
Ya 3,4,29,32
Ya 5,6,17,32
Y5 7,3,5
Y0 8,3,5
Y3 0,0,7
Y8 1,1,8
Y5 7,4,6
Y0 8,4,6
Y3 0,0,7
Y8 1,1,8
Ya 3,4,29,48
Ya 5,6,17,48
Y5 7,3,5
Y0 8,3,5
Y5 9,4,6
Y0 10,4,6
Y3 7,7,9
Y8 8,8,10
Ya 3,4,29,64
Ya 5,6,17,64
Y5 9,3,5
Y0 10,3,5
Y3 7,7,9
Y8 8,8,10
Y5 9,4,6
Y0 10,4,6
Y3 7,7,9
Y8 8,8,10
Ya 3,4,29,80
Ya 5,6,17,80
Y5 9,3,5
Y0 10,3,5
Y3 7,7,9
Y8 8,8,10
Y5 9,4,6
Y0 10,4,6
Y3 7,7,9
Y8 8,8,10
Y3 9,0,7
Y8 10,1,8
cbz x14,.L84_ns
Yv 14,64
b.ge .L84_ge64
lsr x0,x0,x14
lsl x3,x1,x15
Yx 0,0,3
lsr x7,x7,x14
lsl x3,x8,x15
Yx 7,7,3
lsr x9,x9,x14
lsl x3,x10,x15
Yx 9,9,3
b .L84_ns
.L84_ge64:
sub x3,x14,#64
asr x0,x1,x3
asr x7,x8,x3
asr x9,x10,x3
.L84_ns:
YC 11,16,26,3
YC 12,26,26,1
Yq 12,12,5
YC 12,12,25,3
str x9,[x23,x11]
str x9,[x23,x12]
add x13,x21,#2,lsl #12
str x0,[x13,x11]
str x0,[x13,x12]
add x13,x13,#0x500
str x7,[x13,x11]
str x7,[x13,x12]
Yu 25,26
b.ne .L84_jn
Yu 9,24
Yw 24,9,24,gt
.L84_jn:
Ys 26,26,1
Yu 26,25
b.le .L84_j
Ys 16,16,96
Ys 25,25,1
Yv 25,12
b.lt .L84_i
.L84_done:
Yv 28,2
b.ne .L801
ldr x0,[sp,#56]
cbnz x0,.L801
add x0,x21,#1,lsl #12
add x0,x0,#0x400
Yl 0,0,144
cbnz x0,.L801
Yo 22,0
.L81Z:
Yn 25,22
Yo 8,104
Y5 9,22,8
Y6 11,23,9
ldr x6,[x11],#104
Ys 7,22,1
.L825:
ldr x10,[x11],#104
Yu 10,6
b.ge .L81y
Yn 6,10
Yn 25,7
.L81y:
Ys 7,7,1
Yv 7,12
b.lt .L825
Yu 25,22
b.eq .L819
YC 16,19,22,7
YC 17,19,25,7
ld64b x0,[x16]
YL
st64b x8,[x16]
st64b x0,[x17]
Ya 0,1,16,64
Ya 2,3,17,64
Yi 2,3,16,64
Yi 0,1,17,64
Ya 0,1,16,80
Ya 2,3,17,80
Yi 2,3,16,80
Yi 0,1,17,80
Yo 8,96
Y5 16,22,8
Y6 16,23,16
Y5 17,25,8
Y6 17,23,17
.irp off,0,16,32,48,64,80
ldp x0,x1,[x16,#\off]
ldp x2,x3,[x17,#\off]
stp x2,x3,[x16,#\off]
stp x0,x1,[x17,#\off]
.endr
Yo 7,12
Yn 9,23
.L81Q:
YA 0,9,22
YA 1,9,25
YB 1,9,22
YB 0,9,25
Ys 9,9,96
Yz 7,7,1
b.ne .L81Q
.L819:
Ys 22,22,1
Yv 22,11
b.lt .L81Z
.L801:
clz x4,x24
Yo 27,34
Y4 27,27,4
csel x27,x27,xzr,gt
YF
YE
YG
str x27,[x25,#136]
YH
Yo 26,0
Yn 12,23
Yn 13,24
.L81I:
Yo 15,0
Yn 16,24
.L82b:
Yu 15,26
b.ge .L81T
YA 5,12,15
asr x5,x5,x27
Yq 5,5,24
cbz x15,.L81s
Yn 10,29
Yn 11,16
lsr x6,x15,#1
cbz x6,.L81r
.L81c:
YM
Yz 6,6,1
b.ne .L81c
.L81r:
tbz x15,#0,.L81s
YY
.L81s:
YW
YV
Ys 16,16,96
Ys 15,15,1
b .L82b
.L81T:
YA 5,12,26
asr x5,x5,x27
Yq 5,5,24
cbz x26,.L80G
Yn 10,29
Yn 11,13
lsr x6,x26,#1
cbz x6,.L816
.L80Y:
YM
Yz 6,6,1
b.ne .L80Y
.L816:
tbz x26,#0,.L80G
YY
.L80G:
Yr 5,5,24
Yv 5,16
b.lt .L801_128
YB 5,25,26
Ys 12,12,96
Ys 13,13,96
Ys 26,26,1
Yv 26,12
b.lt .L81I
Yn 0,27
Yj 26,27,48
YU
ret
.L801_128:
stp x19,x20,[sp,#-64]!
Yk 21,22,16
Yk 28,30,32
YF
YE
YG
YH
Yo 26,0
Yn 19,23
Yn 20,24
.L81C_i:
Yo 22,0
Yn 28,24
.L81C_j:
Yu 22,26
b.ge .L81C_diag
YA 5,19,22
Yq 0,5,24
Yr 1,5,40
Yo 6,0
.L81C_t:
Yu 6,22
b.ge .L81C_td
YA 8,29,6
YA 9,28,6
YZ
Y4 0,0,10
sbc x1,x1,x11
YX
b .L81C_t
.L81C_td:
lsr x4,x0,#24
Yq 5,1,40
Yx 4,4,5
YB 4,29,22
YA 2,25,22
Yv 2,1
Yo 4,1
Yw 2,2,4,ge
Yo 3,0
bl .Lw48_div128_rnd
YB 0,20,22
Ys 28,28,96
Ys 22,22,1
b .L81C_j
.L81C_diag:
YA 5,19,26
Yq 0,5,24
Yr 1,5,40
Yo 6,0
.L81C_dt:
Yu 6,26
b.ge .L81C_dtd
YA 8,29,6
YA 9,20,6
YZ
Y4 0,0,10
sbc x1,x1,x11
YX
b .L81C_dt
.L81C_dtd:
lsr x4,x0,#24
Yq 5,1,40
Yx 4,4,5
Yv 4,256
b.ge .L81C_rok
cbz x26,.L81C_r1
ldr x15,[sp,#0]
Yo 12,0
sub x22,x26,#1
.L81C_br:
YA 5,20,22
add x6,x5,#2048,lsl #12
Yr 6,6,24
cbz x6,.L81C_bn
Yo 12,1
Yo 0,1
Yq 0,0,26
Yu 6,0
Yw 6,0,6,gt
neg x0,x0
Yu 6,0
Yw 6,0,6,lt
YC 16,15,26,7
YC 17,15,22,7
Yo 7,0
.L81C_bc:
YA 8,16,7
YA 9,17,7
Y2 8,6,9,8
YB 8,16,7
Ys 7,7,1
Yv 7,12
b.lt .L81C_bc
sub x5,x5,x6,lsl #24
YB 5,20,22
cbz x22,.L81C_bn
YC 16,22,22,1
Yq 16,16,5
Y6 16,24,16
Yo 7,0
.L81C_bm:
YA 8,20,7
YA 9,16,7
Y2 8,6,9,8
YB 8,20,7
Ys 7,7,1
Yu 7,22
b.lt .L81C_bm
.L81C_bn:
Yz 22,22,1
b.ge .L81C_br
cbz x12,.L81C_r1
YT
Yj 26,27,48
YU
b .L804
.L81C_r1:
Yv 4,1
Yo 5,1
Yw 4,4,5,ge
.L81C_rok:
YB 4,25,26
Ys 19,19,96
Ys 20,20,96
Ys 26,26,1
Yv 26,12
b.lt .L81C_i
Yo 4,0
Yo 6,0
.L81C_mr:
YA 5,25,6
Yu 5,4
Yw 4,5,4,gt
YX
Yv 6,12
b.lt .L81C_mr
clz x5,x4
Yo 27,34
Y4 27,27,5
csel x27,x27,xzr,gt
str x27,[x25,#136]
cbz x27,.L81C_out
Yo 6,0
Yo 7,1
.L81C_sr:
YA 5,25,6
asr x5,x5,x27
Yv 5,1
Yw 5,5,7,ge
YB 5,25,6
YX
Yv 6,12
b.lt .L81C_sr
.L81C_out:
YT
Yn 0,27
Yj 26,27,48
YU
ret
.p2align 4
.L80I:
str x30,[x23,#128]
str x24,[x23,#152]
Yo 0,1
Yq 0,0,26
Yu 6,0
Yw 6,0,6,gt
neg x0,x0
Yu 6,0
Yw 6,0,6,lt
Yn 30,6
sub x5,x5,x6,lsl #24
YB 5,25,26
YC 16,19,24,7
YC 17,19,26,7
ld64b x0,[x16]
YL
Y2 0,30,8,0
Y2 1,30,9,1
Y2 2,30,10,2
Y2 3,30,11,3
Y2 4,30,12,4
Y2 5,30,13,5
Y2 6,30,14,6
Y2 7,30,15,7
st64b x0,[x16]
Ya 0,1,16,64
Ya 2,3,16,80
Ya 8,9,17,64
Ya 10,11,17,80
Y2 0,30,8,0
Y2 1,30,9,1
Y2 2,30,10,2
Y2 3,30,11,3
Yi 0,1,16,64
Yi 2,3,16,80
cbz x26,.L80y
Yn 16,25
YC 17,26,26,1
Yq 17,17,5
Y6 17,22,17
lsr x9,x26,#1
cbz x9,.L81l
.L81w:
ldp x0,x1,[x16]
ldp x2,x3,[x17],#16
Y2 0,30,2,0
Y2 1,30,3,1
stp x0,x1,[x16],#16
Yz 9,9,1
b.ne .L81w
.L81l:
tbz x26,#0,.L80y
ldr x0,[x16]
ldr x2,[x17]
Y2 0,30,2,0
str x0,[x16]
.L80y:
Yl 30,23,128
ret
.p2align 4
.globl w48_dq_p6_copy_ls64_asm
w48_dq_p6_copy_ls64_asm:
Yn 16,0
Yn 17,1
cbz x2,.L81W
ld64b x0,[x17]
Ys 17,17,128
YL
Y6 8,0,8
Y6 9,1,9
Y6 10,2,10
Y6 11,3,11
Y6 12,4,12
Y6 13,5,13
Y6 14,6,14
Y6 15,7,15
st64b x8,[x16]
Ys 16,16,128
st64b x0,[x16]
sub x17,x17,#64
ld64b x0,[x17]
Ys 17,17,128
YL
Y6 8,0,8
Y6 9,1,9
Y6 10,2,10
Y6 11,3,11
sub x16,x16,#64
st64b x8,[x16]
Ys 16,16,128
st64b x0,[x16]
Ys 16,16,64
Ys 17,17,64
Yo 10,20
b .L81P
.L81W:
Yo 10,24
.L81P:
YP
Yz 10,10,1
b.ne .L81P
cbz x3,.L814
Yn 16,4
Yn 17,5
Yn 10,3
.L828:
YP
Yz 10,10,1
b.ne .L828
.L814:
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
cbnz x3,.L80h
Yn 29,4
Yo 8,0
Yo 9,0
Yo 10,0
Yo 11,0
Yo 12,0
Yo 13,0
Yo 14,0
Yo 15,0
Yn 5,19
Yo 6,24
.L81N:
st64b x8,[x5]
Ys 5,5,64
Yz 6,6,1
b.ne .L81N
Yo 5,1
Yo 6,2
.L81S:
Yq 7,6,7
YC 7,7,6,3
str x5,[x19,x7]
YX
Yv 6,12
b.lt .L81S
ldp x8,x9,[x29]
Ya 10,11,29,16
Yo 12,0
Yo 13,1
Yo 14,1
Yq 14,14,50
.L81q:
Yr 16,9,63
eor x5,x8,x16
eor x6,x9,x16
Y4 5,5,16
sbc x6,x6,x16
Yr 17,11,63
eor x7,x10,x17
eor x15,x11,x17
Y4 7,7,17
sbc x15,x15,x17
Yx 22,6,15
cbnz x22,.L80n
Yu 5,14
ccmp x7,x14,#2,ls
b.ls .L81u
.L80n:
Yu 6,15
b.hi .L808
b.lo .L80r
Yu 5,7
b.hs .L808
.L80r:
Yn 22,8
Yn 8,10
Yn 10,22
Yn 22,9
Yn 9,11
Yn 11,22
Yn 22,12
Yn 12,13
Yn 13,22
Yn 22,5
Yn 5,7
Yn 7,22
Yn 22,6
Yn 6,15
Yn 15,22
Yn 22,16
Yn 16,17
Yn 17,22
.L808:
Yx 22,7,15
cbz x22,.L81u
cbz x6,.L80j
clz x22,x6
Yo 23,66
Y7 22,23,22
Yv 22,64
b.ge .L80j
Yo 23,64
Y7 23,23,22
lsr x24,x5,x22
lsl x25,x6,x23
Yx 24,24,25
lsr x25,x7,x22
lsl x26,x15,x23
Yx 25,25,26
cbz x25,.L80b
udiv x26,x24,x25
b .L80g
.L80b:
lsr x24,x5,#32
Yq 25,6,32
Yx 24,24,25
udiv x26,x24,x7
Yq 26,26,32
cbnz x26,.L80g
Yo 26,1
b .L80g
.L80j:
udiv x26,x5,x7
tbnz x7,#63,.L80g
tbnz x7,#62,.L80g
Y2 24,26,7,5
Y6 24,24,24
Yu 24,7
cinc x26,x26,hi
.L80g:
cbz x26,.L81u
eor x22,x16,x17
cbz x22,.L809
sub x26,xzr,x26
.L809:
Y5 22,26,10
umulh x23,x26,x10
Y1 23,26,11,23
Yv 26,0
b.ge .L80k
Y7 23,23,10
.L80k:
Y4 8,8,22
sbc x9,x9,x23
Y2 12,26,13,12
b .L81q
.L81u:
Yn 22,8
Yn 23,12
Yn 24,10
Yn 25,13
.L81E:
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
b.hi .L80N
b.lo .L80S
Yu 8,10
b.hs .L80N
.L80S:
Yn 4,22
Yn 22,24
Yn 24,4
Yn 4,23
Yn 23,25
Yn 25,4
Yn 4,8
Yn 8,10
Yn 10,4
Yn 4,9
Yn 9,11
Yn 11,4
.L80N:
Yx 4,10,11
cbz x4,.L80s
Y5 0,22,24
Y0 1,22,24
Y5 4,23,25
Y0 5,23,25
Y3 0,0,4
Y8 1,1,5
Yn 2,10
Yn 3,11
bl .Lw48_div128_rnd
cbz x0,.L80s
Y2 22,0,24,22
Y2 23,0,25,23
b .L81E
.L80s:
stp x22,x23,[x19]
Yi 24,25,19,128
Y5 4,22,25
Y0 5,22,25
Y5 6,23,24
Y0 7,23,24
Y4 4,4,6
sbc x5,x5,x7
lsr x28,x5,#63
ldp x26,x27,[x29]
Yo 14,2
.L821:
Yq 15,14,4
Y6 15,29,15
ldp x8,x9,[x15]
Y5 0,8,25
umulh x1,x8,x25
Yr 4,25,63
and x4,x4,x8
Y7 1,1,4
Y1 1,9,25,1
cbz x28,.L80U
YN
.L80U:
Yn 2,26
Yn 3,27
bl .Lw48_div128_rnd
Yn 16,0
Y5 0,8,23
umulh x1,x8,x23
Yr 4,23,63
and x4,x4,x8
Y7 1,1,4
Y1 1,9,23,1
cbnz x28,.L80V
YN
.L80V:
Yn 2,26
Yn 3,27
bl .Lw48_div128_rnd
Yn 17,0
Y2 8,16,22,8
Y2 8,17,24,8
Y5 9,16,23
Y1 9,17,25,9
neg x9,x9
Yq 15,14,7
Y6 15,19,15
stp x8,x9,[x15]
Ys 14,14,1
Yv 14,12
b.lt .L821
Yo 28,6
.L80W:
Yo 4,0
Yo 5,0
.L81J:
YC 6,19,5,7
Yo 7,6
.L81p:
ldr x8,[x6],#8
Yv 8,0
cneg x8,x8,lt
Yu 8,4
Yw 4,8,4,gt
Yz 7,7,1
b.ne .L81p
Ys 5,5,1
Yv 5,6
b.lt .L81J
cbz x4,.L80u
clz x5,x4
Yo 6,64
Y7 6,6,5
Yv 6,14
b.le .L80u
Yz 22,6,21
csel x22,x22,xzr,gt
Yo 23,8
Yv 6,21
csel x23,x23,xzr,gt
add x14,x21,#1,lsl #12
add x14,x14,#0x600
Yo 5,0
.L81V:
YC 6,19,5,7
YC 7,14,5,6
Ya 8,9,6,0
asr x8,x8,x22
asr x9,x9,x22
Yi 8,9,7,0
Ya 8,9,6,16
lsl x8,x8,x23
lsl x9,x9,x23
Yi 8,9,7,16
Ya 8,9,6,32
lsl x8,x8,x23
lsl x9,x9,x23
Yi 8,9,7,32
Ys 5,5,1
Yv 5,6
b.lt .L81V
add x15,x21,#0x0A00
Yo 24,0
Yo 5,0
.L820:
YC 6,14,5,6
Ya 0,1,6,0
Ya 2,3,6,16
Ya 4,10,6,32
YC 16,5,5,1
Yq 16,16,1
Yo 7,0
.L82a:
YC 8,14,7,6
Ya 11,12,8,0
Y5 13,0,11
Y1 13,1,12,13
Ya 11,12,8,16
Y1 13,2,11,13
Y1 13,3,12,13
Ya 11,12,8,32
Y1 13,4,11,13
Y1 13,10,12,13
Y6 8,16,7
YB 13,15,8
YC 9,7,7,1
Yq 9,9,1
Y6 9,9,5
YB 13,15,9
Yu 5,7
b.ne .L81z
Yu 13,24
Yw 24,13,24,gt
.L81z:
Ys 7,7,1
Yu 7,5
b.le .L82a
Ys 5,5,1
Yv 5,6
b.lt .L820
bl .L800
bl .L80v
Yz 28,28,1
b.ne .L80W
.L80u:
bl .L803
Yn 27,0
bl .L80v
bl .L803
Yn 27,0
.L80x:
YI
YF
YE
YG
add x28,x21,#1,lsl #12
add x28,x28,#0x500
Yo 26,6
.L81H:
YC 14,19,26,7
Yo 15,0
.L81g:
YC 16,22,15,7
Ya 2,3,14,0
Ya 4,5,16,0
Y5 0,2,4
Y0 1,2,4
Y5 6,3,5
Y0 7,3,5
Y3 0,0,6
Y8 1,1,7
cbz x27,.L81o
Yo 6,64
Y7 6,6,27
lsr x0,x0,x27
lsl x7,x1,x6
Yx 0,0,7
asr x1,x1,x27
.L81o:
cbz x15,.L80J
YC 16,15,15,1
YC 16,24,16,4
Yo 6,0
.L81b:
YA 8,16,6
YA 9,28,6
Ys 7,28,64
YA 10,7,6
Y5 11,8,9
umulh x12,x8,x9
Yr 13,8,63
and x13,x13,x9
Y7 12,12,13
Y1 12,8,10,12
lsr x11,x11,#24
Yq 13,12,40
Yx 11,11,13
Yr 12,12,24
Y4 0,0,11
sbc x1,x1,x12
YX
Yu 6,15
b.lt .L81b
.L80J:
YB 0,28,15
Ys 7,28,64
YB 1,7,15
Ys 15,15,1
Yv 15,6
b.lt .L81g
Yo 15,5
.L82f:
YA 0,28,15
Ys 7,28,64
YA 1,7,15
YA 2,25,15
Yo 3,0
bl .Lw48_div128_rnd
cbz x0,.L81x
Yn 8,0
YC 16,19,15,7
.irp off,0,16,32
ldp x9,x10,[x14,#\off]
ldp x11,x12,[x16,#\off]
Y2 9,8,11,9
Y2 10,8,12,10
stp x9,x10,[x14,#\off]
.endr
cbz x15,.L81x
YC 16,15,15,1
YC 16,24,16,4
Yo 6,0
.L81e:
YA 9,16,6
YA 10,25,6
Y5 9,9,10
Yr 9,9,24
YZ
YA 12,28,6
Ys 7,28,64
YA 13,7,6
Y4 12,12,10
sbc x13,x13,x11
YB 12,28,6
YB 13,7,6
YX
Yu 6,15
b.lt .L81e
.L81x:
Yz 15,15,1
b.ge .L82f
Ys 26,26,1
Yv 26,12
b.lt .L81H
.L80h:
Yo 27,0
Yo 28,2
add x23,x21,#1,lsl #12
add x23,x23,#0x400
str x3,[x23,#144]
Yv 3,2
b.eq .L81j
Yv 3,3
b.ge .L818
bl .L804
b .L80l
.L81j:
bl .L80e
b .L80l
.L818:
bl .L80f
.L80l:
add x22,x21,#0x0F00
add x23,x21,#1,lsl #12
add x23,x23,#0x400
.L80A:
Yn 29,27
str xzr,[x23,#152]
Yo 24,1
.L80E:
Yv 24,12
b.ge .L807
YC 25,24,24,1
Yq 25,25,5
Y6 25,22,25
sub x26,x24,#1
YA 5,25,26
add x6,x5,#2048,lsl #12
Yr 6,6,24
cbz x6,.L80t
bl .L80I
YA 5,25,26
.L80t:
YA 6,23,26
YA 7,23,24
Y5 8,5,5
Yr 8,8,24
Y5 8,8,6
Yr 8,8,24
Y6 8,7,8
Yo 9,60
Yv 28,2
b.ne .L80T
Yl 10,23,144
cbnz x10,.L80T
Yo 9,48
.L80T:
Y5 9,6,9
Yr 9,9,6
Yu 8,9
b.lt .L80P
Yz 26,26,1
b.lt .L811
.L81n:
YA 5,25,26
add x6,x5,#2048,lsl #12
Yr 6,6,24
cbz x6,.L80H
bl .L80I
.L80H:
Yz 26,26,1
b.ge .L81n
.L811:
Ys 24,24,1
b .L80E
.L80P:
Yi 5,6,23,96
Yi 7,8,23,112
YC 16,19,24,7
YC 17,19,26,7
ld64b x0,[x16]
YL
st64b x8,[x16]
st64b x0,[x17]
Ya 0,1,16,64
Ya 2,3,17,64
Yi 2,3,16,64
Yi 0,1,17,64
Ya 0,1,16,80
Ya 2,3,17,80
Yi 2,3,16,80
Yi 0,1,17,80
Ys 27,27,1
Yv 27,650
b.ge .L810
Ya 5,6,23,96
Ya 7,8,23,112
Yv 8,0
b.le .L81F
YR
YB 8,23,26
YB 10,23,24
cbz x26,.L815
Yn 13,25
YC 14,26,26,1
Yq 14,14,5
Y6 14,22,14
lsr x12,x26,#1
cbz x12,.L80L
.L80Z:
ldp x0,x1,[x13]
ldp x2,x3,[x14]
stp x2,x3,[x13],#16
stp x0,x1,[x14],#16
Yz 12,12,1
b.ne .L80Z
.L80L:
tbz x26,#0,.L815
ldr x0,[x13]
ldr x1,[x14]
str x1,[x13]
str x0,[x14]
.L815:
YB 9,25,26
Ys 12,24,1
Yv 12,12
b.ge .L80Q
Ys 14,25,96
YC 14,14,26,3
Yo 13,12
Y7 13,13,12
.L81A:
ldp x0,x1,[x14]
Y5 2,5,1
Yr 2,2,24
Y7 2,0,2
Y5 3,9,2
Yr 3,3,24
Y6 3,1,3
stp x3,x2,[x14],#96
Yz 13,13,1
b.ne .L81A
.L80Q:
Yl 4,23,136
Yv 4,0
Yo 5,16
Yo 6,1
Yw 5,5,6,gt
Yu 10,5
b.lt .L81F
tst x27,#255
b.ne .L80M
.L81F:
bl .L804
.L80M:
Yv 24,1
sub x4,x24,#1
Yw 24,4,24,gt
b .L80E
.L807:
Yz 28,28,1
b.eq .L802
Y7 4,27,29
Yl 5,23,144
cbnz x5,.L80a
cbz x4,.L802
b .L80D
.L80a:
Yv 4,16
b.lt .L802
.L80D:
bl .L804
b .L80A
.L802:
Yl 4,23,144
cbnz x4,.L810
Yu 27,29
b.ne .L80q
Yl 4,23,152
cbz x4,.L810
.L80q:
bl .L804
.L810:
Yn 0,27
Yj 27,28,80
Yj 25,26,64
Yj 23,24,48
Yj 21,22,32
Yj 19,20,16
ldp x29,x30,[sp],#96
ret
