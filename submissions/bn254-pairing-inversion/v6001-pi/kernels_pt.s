.arch armv8.7-a+ls64
.text
.macro R a,b,c
str x\a,[x\b],#\c
.endm
.macro J a,b,c
sub x\a,x\b,#\c
.endm
.macro Bd a,b,c
str w\a,[x\b],#\c
.endm
.macro AA
R 17,23,8
S 19,19,22
.endm
.macro g
Q 17,20,16,3
AA
.endm
.macro O
Bd 19,24,4
.endm
.macro F a,b
mov x\a,#\b
.endm
.macro I a,b,c
lsr x\a,x\b,#\c
.endm
.macro q
st64b x0,[x9]
V 9,9,64
.endm
.macro Z
p 8,28
y
.endm
.macro BK
a 28,29
bic x16,x30,#7
.endm
.macro BL
l 8,28
a 17,27
a 15,19
.endm
.macro BU a
n \a,\a,1
.endm
.macro H a,b
BU \a
C \b
.endm
.macro k a
E 26,25,\a
.endm
.macro C a
b.ne \a
.endm
.macro s a
b.eq \a
.endm
.macro T a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro A9 a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro S a,b,c
add x\a,x\b,x\c
.endm
.macro z a,b,c
sub x\a,x\b,x\c
.endm
.macro r a,b,p
stp x\a,x\b,[x\p]
.endm
.macro A8 a,b
mov w\a,w\b
.endm
.macro Zt a,l
cbz x\a,\l
.endm
.macro o a,p
ldr x\a,[x\p],#8
.endm
.macro p a,p
str x\a,[x\p],#8
.endm
.macro a a,b
mov x\a,x\b
.endm
.macro c a,b,i
add x\a,x\b,#\i
.endm
.macro N a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro i a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro n a,b,i
subs x\a,x\b,#\i
.endm
.macro l a,p
ldr x\a,[x\p]
.endm
.macro A a,b
mov x\a,x\b
.endm
.macro E a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro C2
A 4,21
.endm
.macro Dq
A 5,20
.endm
.macro d
C2
Dq
.endm
.macro U a,b,c
c \a,\a,\b
c \c,\c,\b
.endm
.macro BF
i 21,22,32
i 23,24,48
i 25,26,64
.endm
.macro AS
BF
i 27,28,80
.endm
.macro AU
N 21,22,32
N 19,20,16
ldp x29,x30,[sp],#48
.endm
.macro P
n 17,17,1
.endm
.macro y
n 16,16,1
.endm
.macro AN
stp x29,x30,[sp,#-96]!
i 19,20,16
.endm
.macro As
U 19,8,20
U 21,8,22
U 23,8,24
.endm
.purgem A
.purgem E
.purgem C2
.purgem Dq
.macro A a,b,c
adcs x\a,x\b,x\c
.endm
.macro E a,b,c
mul x\a,x\b,x\c
.endm
.macro BN a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro K a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro BR a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro Q a,b,c,d
ldr x\a,[x\b,x\c,lsl #\d]
.endm
.p2align 4
.macro LD64_0 p
ld64b x0,[\p]
.endm
.macro j p
st64b x0,[\p]
.endm
.macro ST64_0 p
st64b x0,[\p]
.endm
.macro AB p
ld64b x8,[\p]
.endm
.macro AF p
st64b x8,[\p]
.endm
.macro W21_T8F p
LD64_0 \p
str x19,[x0],#8
str x20,[x1],#8
str x21,[x2],#8
str x22,[x3],#8
str x23,[x4],#8
str x24,[x5],#8
str x25,[x6],#8
str x26,[x7],#8
j \p
add \p,\p,#64
.endm
.macro W21_T8R p
sub \p,\p,#64
LD64_0 \p
str x26,[x0],#8
str x25,[x1],#8
str x24,[x2],#8
str x23,[x3],#8
str x22,[x4],#8
str x21,[x5],#8
str x20,[x6],#8
str x19,[x7],#8
j \p
.endm
.macro e a,b
W21_T8R \a
W21_T8R \b
.endm
.macro f a,b
W21_T8F \a
W21_T8F \b
.endm
.p2align 4
.globl w21_b15_build_batch_fwd_ls64
w21_b15_build_batch_fwd_ls64:
Zt 1,.L7
Zt 3,.L7
AN
AS
a 29,0
a 30,1
.macro A6
lsr x16,x30,#3
.endm
.macro Av
a 27,3
a 19,2
c 20,2,1
c 21,2,2
c 22,2,3
c 23,2,4
c 24,2,5
c 25,2,6
c 26,2,7
A6
.endm
Av
Zt 16,.L6
I 17,27,3
Zt 17,.Ld
.p2align 4
.Ls:
a 28,29
A6
.Lt:
AB x28
f x8,x9
f x10,x11
f x12,x13
f x14,x15
AF x28
c 28,28,64
y
C .Lt
As
U 25,8,26
P
C .Ls
.Ld:
and x17,x27,#7
Zt 17,.L6
.Lu:
BK
.Ln:
l 8,28
l 0,8
p 19,0
p 0,8
Z
C .Ln
c 19,19,1
P
C .Lu
.L6:
and x16,x30,#7
Zt 16,.Lh
.macro BE
bic x15,x30,#7
T 28,29,15,3
z 19,19,27
.endm
BE
Zt 15,.La
b .L4
.La:
S 19,19,27
.L4:
BL
.Lg:
l 0,8
p 15,0
p 0,8
c 15,15,1
P
C .Lg
Z
C .L4
.Lh:
.macro BC
N 25,26,64
N 23,24,48
N 21,22,32
N 19,20,16
.endm
.macro Aw
N 27,28,80
BC
ldp x29,x30,[sp],#96
.endm
Aw
.L7:
ret
.p2align 4
.globl w21_b15_build_batch_rev_ls64
w21_b15_build_batch_rev_ls64:
Zt 1,.L9
Zt 3,.L9
AN
AS
a 29,0
a 30,1
Av
Zt 16,.L8
I 17,27,3
Zt 17,.Le
.p2align 4
.Lv:
a 28,29
A6
.Lw:
AB x28
e x8,x9
e x10,x11
e x12,x13
e x14,x15
AF x28
c 28,28,64
y
C .Lw
As
U 25,8,26
P
C .Lv
.Le:
and x17,x27,#7
Zt 17,.L8
.Lx:
BK
.Lo:
l 8,28
J 8,8,8
l 0,8
p 19,0
str x0,[x8]
Z
C .Lo
c 19,19,1
P
C .Lx
.L8:
and x16,x30,#7
Zt 16,.Lj
BE
Zt 15,.Lb
b .L5
.Lb:
S 19,19,27
.L5:
BL
.Li:
J 8,8,8
l 0,8
p 15,0
str x0,[x8]
c 15,15,1
P
C .Li
Z
C .L5
.Lj:
Aw
.L9:
ret
.p2align 4
.globl w21_pt_build_rem3_fill_ls64_asm
w21_pt_build_rem3_fill_ls64_asm:
Zt 1,.LB
.macro B7
stp x29,x30,[sp,#-48]!
i 19,20,16
i 21,22,32
.endm
B7
a 9,0
a 10,1
a 11,2
a 12,3
a 13,4
F 14,0
.LF:
Q 0,12,14,3
Zt 14,.LG
J 15,14,1
Q 15,11,15,3
b .Lp
.LG:
F 15,0
.Lp:
cmp x14,x13
b.hs .LA
Q 16,11,14,3
cmp x16,x10
A9 16,10,16,hi
b .Lq
.LA:
a 16,10
.Lq:
cmp x15,x16
b.hs .Lm
T 17,9,15,3
z 19,16,15
and x20,x15,#7
Zt 20,.Lk
F 21,8
z 20,21,20
cmp x19,x20
A9 20,19,20,lo
z 19,19,20
.LH:
p 0,17
H 20,.LH
.Lk:
cmp x19,#8
b.lo .Ll
a 1,0
a 2,0
a 3,0
a 4,0
a 5,0
a 6,0
a 7,0
I 20,19,6
Zt 20,.Lpf_b8
.Lpf_b64:
ST64_0 x17
add x17,x17,#64
ST64_0 x17
add x17,x17,#64
ST64_0 x17
add x17,x17,#64
ST64_0 x17
add x17,x17,#64
ST64_0 x17
add x17,x17,#64
ST64_0 x17
add x17,x17,#64
ST64_0 x17
add x17,x17,#64
ST64_0 x17
add x17,x17,#64
subs x20,x20,#1
b.ne .Lpf_b64
.Lpf_b8:
ubfx x20,x19,#3,#3
Zt 20,.Ll
.LI:
j x17
c 17,17,64
H 20,.LI
.Ll:
and x19,x19,#7
Zt 19,.Lm
.LM:
p 0,17
H 19,.LM
.Lm:
c 14,14,1
cmp x14,x13
b.ls .LF
AU
.LB:
ret
.p2align 4
.globl w21_pt_build_cost_q38_batch_asm
w21_pt_build_cost_q38_batch_asm:
Zt 1,.LC
B7
F 8,37
z 9,8,5
F 12,1
c 10,5,1
lsl x13,x12,x10
J 15,13,1
mov x20,#(1 << 38)
F 21,0
.Lcq_loop:
ldr x7,[x0],#8
cmp x7,#0
cneg x7,x7,lt
subs x7,x7,x2
b.ls .L1G
lsr x7,x7,#13
mul x16,x7,x7
umulh x16,x16,x3
add x16,x16,x4
b .L1H
.L1G:
mov x16,x4
.L1H:
cmp x16,x20
b.hi .Lcq_skip
lsr x17,x16,x9
cmp x17,x15
csel x17,x15,x17,hi
str w17,[x6,x21,lsl #2]
add x21,x21,#1
.Lcq_skip:
H 1,.Lcq_loop
a 0,21
AU
ret
.LC:
F 0,0
ret
.p2align 4
.globl w30_pt16_cell_1pass_ls64_asm
w30_pt16_cell_1pass_ls64_asm:
stp x29,x30,[sp,#-80]!
i 19,20,16
BF
a 19,0
a 20,1
a 21,2
a 22,3
a 23,4
a 24,5
a 25,6
F 26,1
lsl x26,x26,x7
J 17,26,1
F 15,38
z 15,15,7
F 16,1
lsl x16,x16,#38
.macro L a
mov x\a,#-1
.endm
L 0
L 1
L 2
L 3
L 4
L 5
L 6
L 7
I 8,26,4
a 9,24
.Lp0:
j x9
c 9,9,64
H 8,.Lp0
Zt 20,.Lp5
a 8,19
a 9,21
F 11,0
F 29,0
.Lp1:
ldp w0,w12,[x8],#8
cbz w12,.Lp4
Q 13,22,0,3
subs x14,x16,x13
b.lt .Lp3
.Lp2:
ldrh w1,[x9],#2
Q 2,23,1,3
cmp x2,x14
b.hi .Lp6
S 2,2,13
lsr x3,x2,x15
cmp x3,x17
A9 3,17,3,hi
ldr w4,[x24,x3,lsl #2]
str w4,[x25,x11,lsl #2]
str w11,[x24,x3,lsl #2]
c 29,29,1
.Lp6:
c 11,11,1
H 12,.Lp2
b .Lp4
.Lp3:
T 9,9,12,1
S 11,11,12
.Lp4:
H 20,.Lp1
a 0,29
b .Lp7
.Lp5:
F 0,0
.Lp7:
BC
ldp x29,x30,[sp],#80
ret
.macro BH l
\l:
T 12,3,11,4
ldp x13,x14,[x12]
stp x13,x14,[x7],#16
c 6,6,1
ldr w11,[x2,x11,lsl #2]
cmn w11,#1
C \l
.endm
.p2align 4
.globl w30_pt16_walk_pack_ls64_asm
w30_pt16_walk_pack_ls64_asm:
Zt 1,.Lw5
F 6,0
a 7,4
I 8,1,1
L 9
.Lw0:
o 10,0
cmp x10,x9
s .Lw4
A8 11,10
cmn w11,#1
s .Lw2
BH .Lw1
.Lw2:
A8 15,6
I 11,10,32
cmn w11,#1
s .Lw3
BH .Lw6
.Lw3:
stp w15,w6,[x5],#8
.macro BI
n 8,8,1
C .Lw0
a 0,6
ret
.endm
BI
.Lw4:
stp w6,w6,[x5],#8
BI
.Lw5:
F 0,0
ret
.p2align 4
.macro V a,b,c
add x\a,x\b,#\c
.endm
.macro G a,b
mov x\a,#\b
.endm
.macro M a,b
a \a,\b
.endm
.macro P1 r,k
cmp \r,#0
cneg \r,\r,lt
subs \r,\r,x21
csel \r,\r,xzr,hi
lsr \r,\r,#13
mul x8,\r,\r
umulh x8,x8,x22
adds x8,x8,x23
b.ge .Lp9e\k
asr x9,x8,x17
.Lp9i\k:
ldr w10,[x24,x9,lsl #2]
cbnz w10,.Lp9c\k
str w13,[x24,x9,lsl #2]
.Lp9s\k:
V 13,13,1
.endm
.macro PE k
.Lp9e\k:
cbnz x8,.Lp9s\k
mov x9,#-1
b .Lp9i\k
.Lp9c\k:
bic w10,w10,#0x80000000
str w10,[x25,x13,lsl #2]
orr w10,w13,#0x80000000
str w10,[x24,x9,lsl #2]
b .Lp9s\k
.endm
.macro EM r,m
ldr x17,[x20,\r,\m #3]
str x17,[x23],#8
add x19,x19,x22
ldr w16,[x25,\r,\m #2]
.endm
.macro EC r,k
bic w16,\r,#0x80000000
.Lp9l\k:
EM x16,lsl
cbnz w16,.Lp9l\k
.endm
.macro PH a,b,c,d,k
.Lp9h\k:
cbz \a,.Lp9rb\k
cbz \b,.Lp9ah\k
tbnz \b,#31,.Lp9c0\k
ldr x17,[x20,\b,uxtw #3]
AA
.Lp9a1\k:
orr x16,\c,\a,lsr #32
cbnz x16,.Lp9n1\k
stp x19,x19,[x24],#16
b .Lp9r\k
.Lp9c0\k:
EC \b,0\k
b .Lp9a1\k
.Lp9n1\k:
O
lsr x16,\a,#32
cbz x16,.Lp9n1e\k
.Lp9a2\k:
tbnz w16,#31,.Lp9c1\k
g
.Lp9a3\k:
O
cbnz \c,.Lp9bb\k
R 19,24,8
b .Lp9r\k
.Lp9n1e\k:
O
b .Lp9bb\k
.Lp9c1\k:
EC w16,1\k
b .Lp9a3\k
.Lp9ah\k:
lsr x16,\a,#32
tbnz w16,#31,.Lp9c1h\k
g
cbnz \c,.Lp9n2\k
J 17,19,1
stp x17,x19,[x24],#16
b .Lp9r\k
.Lp9n2\k:
J 17,19,1
R 17,24,8
b .Lp9bb\k
.Lp9c1h\k:
O
EC w16,1h\k
b .Lp9a3\k
.Lp9rb\k:
R 19,24,8
.Lp9bb\k:
cbz \d,.Lp9bh\k
tbnz \d,#31,.Lp9c2\k
ldr x17,[x20,\d,uxtw #3]
AA
.Lp9b1\k:
lsr x16,\c,#32
cbnz x16,.Lp9n3\k
R 19,24,8
b .Lp9r\k
.Lp9c2\k:
EC \d,2\k
b .Lp9b1\k
.Lp9n3\k:
O
tbnz w16,#31,.Lp9c3n\k
g
.Lp9b3\k:
O
b .Lp9r\k
.Lp9c3n\k:
EC w16,3n\k
b .Lp9b3\k
.Lp9bh\k:
lsr x16,\c,#32
tbnz w16,#31,.Lp9c3\k
g
J 17,19,1
R 17,24,8
b .Lp9r\k
.Lp9c3\k:
O
EC w16,3\k
b .Lp9b3\k
.endm
.macro PQ a,b,k
orr x0,\a,\b
cbnz x0,.Lp9h\k
stp x19,x19,[x24],#16
.Lp9r\k:
.endm
.macro gA j
ld64b x8,[x21]
V 21,21,64
PQ x8,x9,\j\()0
PQ x10,x11,\j\()1
PQ x12,x13,\j\()2
PQ x14,x15,\j\()3
.endm
.macro Z1 j
PH x8,w8,x9,w9,\j\()0
PH x10,w10,x11,w11,\j\()1
PH x12,w12,x13,w13,\j\()2
PH x14,w14,x15,w15,\j\()3
.endm
.p2align 4
.globl w49_pt16_fused_ls64_asm
w49_pt16_fused_ls64_asm:
stp x19,x20,[sp,#-64]!
BR 21,22,16
BR 23,24,32
str x25,[sp,#48]
M 19,0
J 20,1,8
M 14,2
M 21,3
M 22,4
movz x16,#0x40,lsl #32
z 23,5,16
M 15,7
BN 11,25,7,24
J 25,25,4
G 8,38
z 17,8,6
G 16,1
lsl x16,x16,x6
G 0,0
G 1,0
G 2,0
G 3,0
G 4,0
G 5,0
G 6,0
G 7,0
M 9,11
I 10,16,8
Zt 10,.Lf
.Ly:
.rept 16
st64b x0,[x9]
V 9,9,64
.endr
H 10,.Ly
.Lr:
T 24,11,16,2
G 13,1
I 12,14,3
Zt 12,.L1
.L3:
ld64b x0,[x19]
V 19,19,64
P1 x0,0
P1 x1,1
P1 x2,2
P1 x3,3
P1 x4,4
P1 x5,5
P1 x6,6
P1 x7,7
H 12,.L3
.L1:
and x12,x14,#7
Zt 12,.L0
.Lz:
ldr x0,[x19],#8
P1 x0,t
H 12,.Lz
.L0:
M 21,11
BN 23,24,15,0
G 22,1
orr x22,x22,x22,lsl #32
G 19,0
I 1,16,7
.Lc:
.irp j,u,v,w,z,a,b,c,d
gA \j
.endr
H 1,.Lc
.LD:
A8 0,19
ldr x25,[sp,#48]
K 23,24,32
K 21,22,16
ldp x19,x20,[sp],#64
ret
.Lf:
I 10,16,6
.L2:
q
q
q
q
H 10,.L2
b .Lr
.irp j,0,1,2,3,4,5,6,7,t
PE \j
.endr
.irp j,u,v,w,z,a,b,c,d
Z1 \j
.endr
