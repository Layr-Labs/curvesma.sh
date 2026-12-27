.arch armv8.7-a+ls64
.text
.macro I a,b,c
sub x\a,x\b,#\c
.endm
.macro AB a,b,c
str w\a,[x\b],#\c
.endm
.macro BU
I 17,19,1
str x17,[x24],#8
.endm
.macro Bd
ld64b x0,[x19]
P 19,19,64
.endm
.macro Z1
and x12,x14,#7
Zt 12,.L0
.endm
.macro U
EM x16,lsl
.endm
.macro V
AB 19,24,4
.endm
.macro F a,b
mov x\a,#\b
.endm
.macro H a,b,c
lsr x\a,x\b,#\c
.endm
.macro q
st64b x0,[x9]
P 9,9,64
.endm
.macro Z
p 8,28
y
.endm
.macro BL
a 28,29
bic x16,x30,#7
.endm
.macro BN
l 8,28
a 17,27
a 15,19
.endm
.macro gB a
n \a,\a,1
.endm
.macro G a,b
gB \a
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
.macro R a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro A9 a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro e a,b,c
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
.macro O a,b,o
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
.macro S a,b,c
c \a,\a,\b
c \c,\c,\b
.endm
.macro BI
i 21,22,32
i 23,24,48
i 25,26,64
.endm
.macro AU
BI
i 27,28,80
.endm
.macro As
O 21,22,32
O 19,20,16
ldp x29,x30,[sp],#48
.endm
.macro Q
n 17,17,1
.endm
.macro y
n 16,16,1
.endm
.macro AS
stp x29,x30,[sp,#-96]!
i 19,20,16
.endm
.macro Av
S 19,8,20
S 21,8,22
S 23,8,24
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
.macro BR a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro K a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro AA a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro T a,b,c,d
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
.macro AF p
ld64b x8,[\p]
.endm
.macro AN p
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
AS
AU
a 29,0
a 30,1
.macro A6
lsr x16,x30,#3
.endm
.macro Aw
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
Aw
Zt 16,.L6
H 17,27,3
Zt 17,.Ld
.p2align 4
.Ls:
a 28,29
A6
.Lt:
AF x28
g x8,x9
g x10,x11
g x12,x13
g x14,x15
AN x28
c 28,28,64
y
C .Lt
Av
S 25,8,26
Q
C .Ls
.Ld:
and x17,x27,#7
Zt 17,.L6
.Lu:
BL
.Ln:
l 8,28
l 0,8
p 19,0
p 0,8
Z
C .Ln
c 19,19,1
Q
C .Lu
.L6:
and x16,x30,#7
Zt 16,.Lh
.macro BF
bic x15,x30,#7
R 28,29,15,3
z 19,19,27
.endm
BF
Zt 15,.La
b .L4
.La:
e 19,19,27
.L4:
BN
.Lg:
l 0,8
p 15,0
p 0,8
c 15,15,1
Q
C .Lg
Z
C .L4
.Lh:
.macro BE
O 25,26,64
O 23,24,48
O 21,22,32
O 19,20,16
.endm
.macro B7
O 27,28,80
BE
ldp x29,x30,[sp],#96
.endm
B7
.L7:
ret
.p2align 4
.globl w21_b15_build_batch_rev_ls64
w21_b15_build_batch_rev_ls64:
Zt 1,.L9
Zt 3,.L9
AS
AU
a 29,0
a 30,1
Aw
Zt 16,.L8
H 17,27,3
Zt 17,.Le
.p2align 4
.Lv:
a 28,29
A6
.Lw:
AF x28
f x8,x9
f x10,x11
f x12,x13
f x14,x15
AN x28
c 28,28,64
y
C .Lw
Av
S 25,8,26
Q
C .Lv
.Le:
and x17,x27,#7
Zt 17,.L8
.Lx:
BL
.Lo:
l 8,28
I 8,8,8
l 0,8
p 19,0
str x0,[x8]
Z
C .Lo
c 19,19,1
Q
C .Lx
.L8:
and x16,x30,#7
Zt 16,.Lj
BF
Zt 15,.Lb
b .L5
.Lb:
e 19,19,27
.L5:
BN
.Li:
I 8,8,8
l 0,8
p 15,0
str x0,[x8]
c 15,15,1
Q
C .Li
Z
C .L5
.Lj:
B7
.L9:
ret
.p2align 4
.globl w21_pt_build_rem3_fill_ls64_asm
w21_pt_build_rem3_fill_ls64_asm:
Zt 1,.LB
.macro BC
stp x29,x30,[sp,#-48]!
i 19,20,16
i 21,22,32
.endm
BC
a 9,0
a 10,1
a 11,2
a 12,3
a 13,4
F 14,0
.LF:
T 0,12,14,3
Zt 14,.LG
I 15,14,1
T 15,11,15,3
b .Lp
.LG:
F 15,0
.Lp:
cmp x14,x13
b.hs .LA
T 16,11,14,3
cmp x16,x10
A9 16,10,16,hi
b .Lq
.LA:
a 16,10
.Lq:
cmp x15,x16
b.hs .Lm
R 17,9,15,3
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
G 20,.LH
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
H 20,19,6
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
G 20,.LI
.Ll:
and x19,x19,#7
Zt 19,.Lm
.LM:
p 0,17
G 19,.LM
.Lm:
c 14,14,1
cmp x14,x13
b.ls .LF
As
.LB:
ret
.p2align 4
.globl w21_pt_build_cost_q38_batch_asm
w21_pt_build_cost_q38_batch_asm:
Zt 1,.LC
BC
F 8,37
z 9,8,5
F 12,1
c 10,5,1
lsl x13,x12,x10
I 15,13,1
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
G 1,.Lcq_loop
a 0,21
As
ret
.LC:
F 0,0
ret
.p2align 4
.globl w30_pt16_cell_1pass_ls64_asm
w30_pt16_cell_1pass_ls64_asm:
stp x29,x30,[sp,#-80]!
i 19,20,16
BI
a 19,0
a 20,1
a 21,2
a 22,3
a 23,4
a 24,5
a 25,6
F 26,1
lsl x26,x26,x7
I 17,26,1
F 15,38
z 15,15,7
F 16,1
lsl x16,x16,#38
.macro J a
mov x\a,#-1
.endm
J 0
J 1
J 2
J 3
J 4
J 5
J 6
J 7
H 8,26,4
a 9,24
.Lp0:
j x9
c 9,9,64
G 8,.Lp0
Zt 20,.Lp5
a 8,19
a 9,21
F 11,0
F 29,0
.Lp1:
ldp w0,w12,[x8],#8
cbz w12,.Lp4
T 13,22,0,3
subs x14,x16,x13
b.lt .Lp3
.Lp2:
ldrh w1,[x9],#2
T 2,23,1,3
cmp x2,x14
b.hi .Lp6
e 2,2,13
lsr x3,x2,x15
cmp x3,x17
A9 3,17,3,hi
ldr w4,[x24,x3,lsl #2]
str w4,[x25,x11,lsl #2]
str w11,[x24,x3,lsl #2]
c 29,29,1
.Lp6:
c 11,11,1
G 12,.Lp2
b .Lp4
.Lp3:
R 9,9,12,1
e 11,11,12
.Lp4:
G 20,.Lp1
a 0,29
b .Lp7
.Lp5:
F 0,0
.Lp7:
BE
ldp x29,x30,[sp],#80
ret
.macro BH l
\l:
R 12,3,11,4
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
H 8,1,1
J 9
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
H 11,10,32
cmn w11,#1
s .Lw3
BH .Lw6
.Lw3:
stp w15,w6,[x5],#8
.macro BK
n 8,8,1
C .Lw0
a 0,6
ret
.endm
BK
.Lw4:
stp w6,w6,[x5],#8
BK
.Lw5:
F 0,0
ret
.p2align 4
.macro P a,b,c
add x\a,x\b,#\c
.endm
.macro N a,b
mov x\a,#\b
.endm
.macro M a,b
a \a,\b
.endm
.macro P1B r,k,p
lsr \r,\r,#13
mul x8,\r,\r
umulh x8,x8,x22
adds x8,x8,x23
b.ge .Lp9e\p\k
asr x9,x8,x17
.Lp9i\p\k:
ldr w10,[x24,x9,lsl #2]
str w10,[x25,x13,lsl #2]
str w13,[x24,x9,lsl #2]
.Lp9s\p\k:
P 13,13,1
.endm
.macro P1 r,k
cmp \r,#0
cneg \r,\r,lt
subs \r,\r,x21
csel \r,\r,xzr,hi
P1B \r,\k,d
.endm
.macro L r,k
cmp \r,#0
cneg \r,\r,lt
P1B \r,\k,z
.endm
.macro PE k,p
.Lp9e\p\k:
cbnz x8,.Lp9s\p\k
mov x9,#-1
b .Lp9i\p\k
.endm
.macro EM r,m
ldr x17,[x20,\r,\m #3]
str x17,[x23],#8
add x19,x19,x22
ldr w16,[x25,\r,\m #2]
.endm
.macro EC r,k
.Lp9l\k:
U
cbnz w16,.Lp9l\k
.endm
.macro PH a,b,c,d,k
.Lp9ha\k:
cbz \b,.Lp9ah\k
EM \b,uxtw
cbnz w16,.Lp9c0\k
.Lp9a1\k:
orr x16,\c,\a,lsr #32
cbnz x16,.Lp9n1\k
stp x19,x19,[x24],#16
b .Lp9r\k
.Lp9c0\k:
EC \b,0\k
b .Lp9a1\k
.Lp9n1\k:
V
lsr x16,\a,#32
cbz x16,.Lp9n1e\k
.Lp9a2\k:
U
cbnz w16,.Lp9c1\k
.Lp9a3\k:
V
cbnz \c,.Lp9bb\k
str x19,[x24],#8
b .Lp9r\k
.Lp9n1e\k:
V
b .Lp9bb\k
.Lp9c1\k:
EC w16,1\k
b .Lp9a3\k
.Lp9ah\k:
lsr x16,\a,#32
U
cbnz w16,.Lp9c1h\k
cbnz \c,.Lp9n2\k
I 17,19,1
stp x17,x19,[x24],#16
b .Lp9r\k
.Lp9n2\k:
BU
b .Lp9bb\k
.Lp9c1h\k:
I 17,19,1
AB 17,24,4
EC w16,1h\k
b .Lp9a3\k
.Lp9hb\k:
str x19,[x24],#8
.Lp9bb\k:
cbz \d,.Lp9bh\k
EM \d,uxtw
cbnz w16,.Lp9c2\k
.Lp9b1\k:
lsr x16,\c,#32
cbnz x16,.Lp9n3\k
str x19,[x24],#8
b .Lp9r\k
.Lp9c2\k:
EC \d,2\k
b .Lp9b1\k
.Lp9n3\k:
V
U
cbnz w16,.Lp9c3n\k
.Lp9b3\k:
V
b .Lp9r\k
.Lp9c3n\k:
EC w16,3n\k
b .Lp9b3\k
.Lp9bh\k:
lsr x16,\c,#32
U
cbnz w16,.Lp9c3\k
BU
b .Lp9r\k
.Lp9c3\k:
I 17,19,1
AB 17,24,4
EC w16,3\k
b .Lp9b3\k
.endm
.macro PQ a,b,k
cbnz \a,.Lp9ha\k
cbnz \b,.Lp9hb\k
stp x19,x19,[x24],#16
.Lp9r\k:
.endm
.macro gC j
ld64b x8,[x21]
P 21,21,64
PQ x8,x9,\j\()0
PQ x10,x11,\j\()1
PQ x12,x13,\j\()2
PQ x14,x15,\j\()3
.endm
.macro gA j
PH x8,w8,x9,w9,\j\()0
PH x10,w10,x11,w11,\j\()1
PH x12,w12,x13,w13,\j\()2
PH x14,w14,x15,w15,\j\()3
.endm
.macro SS j
ld64b x8,[x21]
P 21,21,64
orr x16,x8,x9
orr x17,x10,x11
orr x16,x16,x12
orr x17,x17,x13
orr x16,x16,x14
orr x17,x17,x15
orr x16,x16,x17
cbnz x16,.Lsf_h\j
st64b x0,[x24]
P 24,24,64
.Lsf_r\j:
.endm
.macro S_HIT j
.Lsf_h\j:
adr x26,.Lsf_r\j
b .LE
.endm
.p2align 4
.globl w49_pt16_fused_ls64_asm
w49_pt16_fused_ls64_asm:
stp x19,x20,[sp,#-80]!
AA 21,22,16
AA 23,24,32
AA 25,26,48
str x27,[sp,#64]
M 19,0
I 20,1,8
M 14,2
M 21,3
M 22,4
movz x16,#0x40,lsl #32
z 23,5,16
M 15,7
BR 11,25,7,24
I 25,25,4
N 8,38
z 17,8,6
N 16,1
lsl x16,x16,x6
.irp r,0,1,2,3,4,5,6,7
N \r,0
.endr
M 9,11
H 10,16,8
Zt 10,.Lf
.Ly:
.rept 16
st64b x0,[x9]
P 9,9,64
.endr
G 10,.Ly
.Lr:
R 24,11,16,2
N 13,1
Zt 21,.LJ
H 12,14,3
Zt 12,.L1
.L3:
Bd
P1 x0,0
P1 x1,1
P1 x2,2
P1 x3,3
P1 x4,4
P1 x5,5
P1 x6,6
P1 x7,7
G 12,.L3
.L1:
Z1
.Lz:
ldr x0,[x19],#8
P1 x0,t
G 12,.Lz
b .L0
.LJ:
H 12,14,3
Zt 12,.L1z
.L3z:
Bd
L x0,0
L x1,1
L x2,2
L x3,3
L x4,4
L x5,5
L x6,6
L x7,7
G 12,.L3z
.L1z:
Z1
.Lzz:
ldr x0,[x19],#8
L x0,t
G 12,.Lzz
.L0:
M 21,11
BR 23,24,15,0
N 22,1
orr x22,x22,x22,lsl #32
N 19,0
H 27,16,7
lsl x14,x14,#7
cmp x16,x14
b.hi .Lsp
.Lc:
.irp j,u,v,w,z,a,b,c,d
gC \j
.endr
G 27,.Lc
.LD:
A8 0,19
ldr x27,[sp,#64]
K 25,26,48
K 23,24,32
K 21,22,16
ldp x19,x20,[sp],#80
ret
.Lsp:
.irp r,0,1,2,3,4,5,6,7
N \r,0
.endr
.Lsc:
.irp j,0,1,2,3,4,5,6,7
SS \j
.endr
G 27,.Lsc
b .LD
.LE:
PQ x8,x9,k0
PQ x10,x11,k1
PQ x12,x13,k2
PQ x14,x15,k3
.irp r,0,1,2,3,4,5,6,7
M \r,19
.endr
br x26
.Lf:
H 10,16,6
.L2:
q
q
q
q
G 10,.L2
b .Lr
.irp j,0,1,2,3,4,5,6,7,t
PE \j,d
PE \j,z
.endr
.irp j,u,v,w,z,a,b,c,d
gA \j
.endr
gA k
.irp j,0,1,2,3,4,5,6,7
S_HIT \j
.endr
