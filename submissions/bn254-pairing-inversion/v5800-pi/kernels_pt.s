.arch armv8.7-a+ls64
.text
.macro G a,b
mov x\a,#\b
.endm
.macro J a,b,c
lsr x\a,x\b,#\c
.endm
.macro y
st64b x0,[x9]
e 9,9,64
.endm
.macro A6
p 8,28
AA
.endm
.macro BZ a
n \a,\a,1
.endm
.macro I a,b
BZ \a
C \b
.endm
.macro k a
E 26,25,\a
.endm
.macro C a
b.ne \a
.endm
.macro A9 a
b.eq \a
.endm
.macro U a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro AN a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro A8 a,b,c
add x\a,x\b,x\c
.endm
.macro z a,b,c
sub x\a,x\b,x\c
.endm
.macro r a,b,p
stp x\a,x\b,[x\p]
.endm
.macro AF a,b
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
.macro Q a,b,o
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
.macro V a,b,c
c \a,\a,\b
c \c,\c,\b
.endm
.macro BL
i 21,22,32
i 23,24,48
i 25,26,64
.endm
.macro Av
BL
i 27,28,80
.endm
.macro Aw
Q 21,22,32
Q 19,20,16
ldp x29,x30,[sp],#48
.endm
.macro R
n 17,17,1
.endm
.macro AA
n 16,16,1
.endm
.macro As
stp x29,x30,[sp,#-96]!
i 19,20,16
.endm
.macro B7
V 19,8,20
V 21,8,22
V 23,8,24
.endm
.purgem A
.purgem E
.purgem C2
.purgem Dq
.macro BR a,b,c,d
sub x10,x10,\a
ldp x12,x13,[\b,#\c]
smulh x14,x10,x13
mul x10,x10,x12
msub x10,x14,\d,x10
.endm
.macro A a,b,c
adcs x\a,x\b,x\c
.endm
.macro BO a,b,c
umulh x\a,x\b,x\c
.endm
.macro E a,b,c
mul x\a,x\b,x\c
.endm
.macro F a,b
adcs x\a,x\b,xzr
.endm
.macro BU a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro K a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro L a,b,c,d
BR x\a,x\b,\d,x\c
.endm
.macro S a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro N a,b
adc x\a,x\b,xzr
.endm
.macro O a,b,c
adds x\a,x\b,x\c
.endm
.macro Z a,b,c,d
ldr x\a,[x\b,x\c,lsl #\d]
.endm
.macro T a
stp xzr,xzr,[sp,#\a]
.endm
.macro Ar
BO 17,8,10
A 22,22,17
BO 17,8,11
A 23,23,17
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
.macro AS p
ld64b x8,[\p]
.endm
.macro AU p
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
.macro f a,b
W21_T8R \a
W21_T8R \b
.endm
.macro g a,b
W21_T8F \a
W21_T8F \b
.endm
.p2align 4
.globl w21_b15_build_batch_fwd_ls64
w21_b15_build_batch_fwd_ls64:
Zt 1,.L7
Zt 3,.L7
As
Av
a 29,0
a 30,1
.macro AB
lsr x16,x30,#3
.endm
.macro BC
a 27,3
a 19,2
c 20,2,1
c 21,2,2
c 22,2,3
c 23,2,4
c 24,2,5
c 25,2,6
c 26,2,7
AB
.endm
BC
Zt 16,.L6
J 17,27,3
Zt 17,.Ld
.p2align 4
.Ls:
a 28,29
AB
.Lt:
AS x28
g x8,x9
g x10,x11
g x12,x13
g x14,x15
AU x28
c 28,28,64
AA
C .Lt
B7
V 25,8,26
R
C .Ls
.Ld:
and x17,x27,#7
Zt 17,.L6
.Lu:
a 28,29
bic x16,x30,#7
.Ln:
l 8,28
l 0,8
p 19,0
p 0,8
A6
C .Ln
c 19,19,1
R
C .Lu
.L6:
and x16,x30,#7
Zt 16,.Lh
.macro BK
bic x15,x30,#7
U 28,29,15,3
z 19,19,27
.endm
BK
Zt 15,.La
b .L4
.La:
A8 19,19,27
.L4:
l 8,28
a 17,27
a 15,19
.Lg:
l 0,8
p 15,0
p 0,8
c 15,15,1
R
C .Lg
A6
C .L4
.Lh:
.macro BI
Q 25,26,64
Q 23,24,48
Q 21,22,32
Q 19,20,16
.endm
.macro BE
Q 27,28,80
BI
ldp x29,x30,[sp],#96
.endm
BE
.L7:
ret
.p2align 4
.globl w21_b15_build_batch_rev_ls64
w21_b15_build_batch_rev_ls64:
Zt 1,.L9
Zt 3,.L9
As
Av
a 29,0
a 30,1
BC
Zt 16,.L8
J 17,27,3
Zt 17,.Le
.p2align 4
.Lv:
a 28,29
AB
.Lw:
AS x28
f x8,x9
f x10,x11
f x12,x13
f x14,x15
AU x28
c 28,28,64
AA
C .Lw
B7
V 25,8,26
R
C .Lv
.Le:
and x17,x27,#7
Zt 17,.L8
.Lx:
a 28,29
bic x16,x30,#7
.Lo:
l 8,28
sub x8,x8,#8
l 0,8
p 19,0
str x0,[x8]
A6
C .Lo
c 19,19,1
R
C .Lx
.L8:
and x16,x30,#7
Zt 16,.Lj
BK
Zt 15,.Lb
b .L5
.Lb:
A8 19,19,27
.L5:
l 8,28
a 17,27
a 15,19
.Li:
sub x8,x8,#8
l 0,8
p 15,0
str x0,[x8]
c 15,15,1
R
C .Li
A6
C .L5
.Lj:
BE
.L9:
ret
.p2align 4
.globl w21_pt_build_rem3_fill_ls64_asm
w21_pt_build_rem3_fill_ls64_asm:
Zt 1,.LB
.macro BF
stp x29,x30,[sp,#-48]!
i 19,20,16
i 21,22,32
.endm
BF
a 9,0
a 10,1
a 11,2
a 12,3
a 13,4
G 14,0
.LF:
Z 0,12,14,3
Zt 14,.LG
sub x15,x14,#1
Z 15,11,15,3
b .Lp
.LG:
G 15,0
.Lp:
cmp x14,x13
b.hs .LA
Z 16,11,14,3
cmp x16,x10
AN 16,10,16,hi
b .Lq
.LA:
a 16,10
.Lq:
cmp x15,x16
b.hs .Lm
U 17,9,15,3
z 19,16,15
and x20,x15,#7
Zt 20,.Lk
G 21,8
z 20,21,20
cmp x19,x20
AN 20,19,20,lo
z 19,19,20
.LH:
p 0,17
I 20,.LH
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
J 20,19,6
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
I 20,.LI
.Ll:
and x19,x19,#7
Zt 19,.Lm
.LM:
p 0,17
I 19,.LM
.Lm:
c 14,14,1
cmp x14,x13
b.ls .LF
Aw
.LB:
ret
.p2align 4
.globl w21_pt_build_cost_q38_batch_asm
w21_pt_build_cost_q38_batch_asm:
Zt 1,.LC
BF
G 8,37
z 9,8,5
G 12,1
c 10,5,1
lsl x13,x12,x10
sub x15,x13,#1
mov x20,#(1 << 38)
G 21,0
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
I 1,.Lcq_loop
a 0,21
Aw
ret
.LC:
G 0,0
ret
.p2align 4
.globl w30_pt16_cell_1pass_ls64_asm
w30_pt16_cell_1pass_ls64_asm:
stp x29,x30,[sp,#-80]!
i 19,20,16
BL
a 19,0
a 20,1
a 21,2
a 22,3
a 23,4
a 24,5
a 25,6
G 26,1
lsl x26,x26,x7
sub x17,x26,#1
G 15,38
z 15,15,7
G 16,1
lsl x16,x16,#38
.macro M a
mov x\a,#-1
.endm
M 0
M 1
M 2
M 3
M 4
M 5
M 6
M 7
J 8,26,4
a 9,24
.Lp0:
j x9
c 9,9,64
I 8,.Lp0
Zt 20,.Lp5
a 8,19
a 9,21
G 11,0
G 29,0
.Lp1:
ldp w0,w12,[x8],#8
cbz w12,.Lp4
Z 13,22,0,3
subs x14,x16,x13
b.lt .Lp3
.Lp2:
ldrh w1,[x9],#2
Z 2,23,1,3
cmp x2,x14
b.hi .Lp6
A8 2,2,13
lsr x3,x2,x15
cmp x3,x17
AN 3,17,3,hi
ldr w4,[x24,x3,lsl #2]
str w4,[x25,x11,lsl #2]
str w11,[x24,x3,lsl #2]
c 29,29,1
.Lp6:
c 11,11,1
I 12,.Lp2
b .Lp4
.Lp3:
U 9,9,12,1
A8 11,11,12
.Lp4:
I 20,.Lp1
a 0,29
b .Lp7
.Lp5:
G 0,0
.Lp7:
BI
ldp x29,x30,[sp],#80
ret
.macro BH l
\l:
U 12,3,11,4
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
G 6,0
a 7,4
J 8,1,1
M 9
.Lw0:
o 10,0
cmp x10,x9
A9 .Lw4
AF 11,10
cmn w11,#1
A9 .Lw2
BH .Lw1
.Lw2:
AF 15,6
J 11,10,32
cmn w11,#1
A9 .Lw3
BH .Lw6
.Lw3:
stp w15,w6,[x5],#8
.macro BN
n 8,8,1
C .Lw0
a 0,6
ret
.endm
BN
.Lw4:
stp w6,w6,[x5],#8
BN
.Lw5:
G 0,0
ret
.p2align 4
.macro e a,b,c
add x\a,x\b,#\c
.endm
.macro H a,b
mov x\a,#\b
.endm
.macro P a,b
a \a,\b
.endm
.macro P1 r,k
cmp \r,#0
cneg \r,\r,lt
subs \r,\r,x22
csel \r,\r,xzr,hi
lsr \r,\r,#13
mul x8,\r,\r
umulh x8,x8,x23
adds x8,x8,x24
b.ge .Lp9e\k
asr x9,x8,x17
.Lp9i\k:
ldr w10,[x28,x9,lsl #2]
str w10,[x29,x13,lsl #2]
str w13,[x28,x9,lsl #2]
.Lp9s\k:
e 13,13,1
.endm
.macro PE k
.Lp9e\k:
cbnz x8,.Lp9s\k
mov x9,#-1
b .Lp9i\k
.endm
.macro EM r,m
ldr x17,[x20,\r,\m #3]
str x17,[x23],#8
add x19,x19,x22
ldr w16,[x29,\r,\m #2]
.endm
.macro PD a,b,k,l
cbz \b,.Lp9ah\k
EM \b,uxtw
cbz w16,.Lp9a1\k
.Lp9al\k:
EM x16,lsl
cbnz w16,.Lp9al\k
.Lp9a1\k:
lsr x16,\a,#32
cbnz x16,.Lp9a2\k
str x19,[x24],#8
b \l
.Lp9ah\k:
lsr x16,\a,#32
.Lp9a2\k:
str w19,[x24],#4
.Lp9am\k:
EM x16,lsl
cbnz w16,.Lp9am\k
str w19,[x24],#4
b \l
.endm
.macro PH a,b,c,d,k
.Lp9h\k:
cbz \a,.Lp9rb\k
cbz \b,.Lp9ah\k
EM \b,uxtw
cbz w16,.Lp9a1\k
.Lp9al\k:
EM x16,lsl
cbnz w16,.Lp9al\k
.Lp9a1\k:
lsr x16,\a,#32
cbnz x16,.Lp9a2\k
cbnz \c,.Lp9ab\k
stp x19,x19,[x24],#16
b .Lp9r\k
.Lp9ab\k:
str x19,[x24],#8
b .Lp9bb\k
.Lp9ah\k:
lsr x16,\a,#32
.Lp9a2\k:
str w19,[x24],#4
.Lp9am\k:
EM x16,lsl
cbnz w16,.Lp9am\k
str w19,[x24],#4
cbnz \c,.Lp9bb\k
str x19,[x24],#8
b .Lp9r\k
.Lp9rb\k:
str x19,[x24],#8
.Lp9bb\k:
PD \c,\d,b\k,.Lp9r\k
.endm
.macro PQ a,b,k
orr x0,\a,\b
cbnz x0,.Lp9h\k
stp x19,x19,[x24],#16
.Lp9r\k:
.endm
.macro s j
ld64b x8,[x28]
e 28,28,64
PQ x8,x9,\j\()0
PQ x10,x11,\j\()1
PQ x12,x13,\j\()2
PQ x14,x15,\j\()3
.endm
.macro q j
PH x8,w8,x9,w9,\j\()0
PH x10,w10,x11,w11,\j\()1
PH x12,w12,x13,w13,\j\()2
PH x14,w14,x15,w15,\j\()3
.endm
.macro P2 a,k
cbnz \a,.Lp9g\k
str x19,[x24],#8
.Lp9q\k:
.endm
.macro H2 a,b,k
.Lp9g\k:
PD \a,\b,c\k,.Lp9q\k
.endm
.p2align 4
.globl w49_pt16_fused_ls64_asm
w49_pt16_fused_ls64_asm:
sub sp,sp,#96
S 29,30,0
S 19,20,16
S 21,22,32
S 23,24,48
S 25,26,64
S 27,28,80
P 19,0
sub x20,x1,#8
P 21,2
P 22,3
P 23,4
H 16,1
lsl x16,x16,#38
z 24,5,16
BU 25,26,7,0
ldr x28,[x7,#24]
ldr x29,[x7,#32]
sub x29,x29,#4
H 8,38
z 17,8,6
H 14,1
lsl x30,x14,x6
H 0,0
H 1,0
H 2,0
H 3,0
H 4,0
H 5,0
H 6,0
H 7,0
P 9,28
J 10,30,8
Zt 10,.Lf
.Ly:
.rept 16
st64b x0,[x9]
e 9,9,64
.endr
I 10,.Ly
b .Lr
.Lf:
J 10,30,6
.L2:
y
y
y
y
I 10,.L2
.Lr:
P 27,28
U 28,28,30,2
H 13,1
J 12,21,3
Zt 12,.L1
.L3:
ld64b x0,[x19]
e 19,19,64
P1 x0,0
P1 x1,1
P1 x2,2
P1 x3,3
P1 x4,4
P1 x5,5
P1 x6,6
P1 x7,7
I 12,.L3
b .L1
PE 0
PE 1
PE 2
PE 3
PE 4
PE 5
PE 6
PE 7
.L1:
and x12,x21,#7
Zt 12,.L0
.Lz:
ldr x0,[x19],#8
P1 x0,t
I 12,.Lz
b .L0
PE t
.L0:
P 28,27
P 23,25
P 24,26
H 22,1
orr x22,x22,x22,lsl #32
H 19,0
J 26,30,6
.Lc:
s u
s v
s w
s z
I 26,.Lc
.LD:
AF 0,19
K 27,28,80
K 25,26,64
K 23,24,48
K 21,22,32
K 19,20,16
K 29,30,0
add sp,sp,#96
ret
q u
q v
q w
q z
