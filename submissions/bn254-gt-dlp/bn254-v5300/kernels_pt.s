.arch armv8.7-a+ls64
.text
.macro k a
E 26,25,\a
.endm
.macro AA a
b.ne \a
.endm
.macro AB a
b.eq \a
.endm
.macro AS a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro e a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro q a,b,c
add x\a,x\b,x\c
.endm
.macro z a,b,c
sub x\a,x\b,x\c
.endm
.macro r a,b,p
stp x\a,x\b,[x\p]
.endm
.macro Q a,b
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
.macro AF a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro i a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro J a,b,i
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
.macro As a,b,c
c \a,\a,\b
c \c,\c,\b
.endm
.macro BU
i 21,22,32
i 23,24,48
i 25,26,64
.endm
.macro BE
BU
i 27,28,80
.endm
.macro BF
AF 21,22,32
AF 19,20,16
ldp x29,x30,[sp],#48
.endm
.macro AU
J 17,17,1
.endm
.macro AN
J 16,16,1
.endm
.macro BC
stp x29,x30,[sp,#-96]!
i 19,20,16
.endm
.macro BI
As 19,8,20
As 21,8,22
As 23,8,24
.endm
.purgem A
.purgem E
.purgem C2
.purgem Dq
.macro Bd a,b,c,d
sub x10,x10,\a
ldp x12,x13,[\b,#\c]
smulh x14,x10,x13
mul x10,x10,x12
msub x10,x14,\d,x10
.endm
.macro A a,b,c
adcs x\a,x\b,x\c
.endm
.macro C a,b,c
umulh x\a,x\b,x\c
.endm
.macro E a,b,c
mul x\a,x\b,x\c
.endm
.macro F a,b
adcs x\a,x\b,xzr
.endm
.macro I a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro K a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro L a,b,c,d
Bd x\a,x\b,\d,x\c
.endm
.macro M a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro N a,b
adc x\a,x\b,xzr
.endm
.macro O a,b,c
adds x\a,x\b,x\c
.endm
.macro R a,b,c,d
ldr x\a,[x\b,x\c,lsl #\d]
.endm
.macro T a
stp xzr,xzr,[sp,#\a]
.endm
.macro Ar
C 17,8,10
A 22,22,17
C 17,8,11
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
.macro A8 p
ld64b x8,[\p]
.endm
.macro A9 p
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
.macro Av a,b
W21_T8R \a
W21_T8R \b
.endm
.macro Aw a,b
W21_T8F \a
W21_T8F \b
.endm
.p2align 4
.globl w21_b15_build_batch_fwd_ls64
w21_b15_build_batch_fwd_ls64:
Zt 1,.L7
Zt 3,.L7
BC
BE
a 29,0
a 30,1
.macro B7
lsr x16,x30,#3
.endm
.macro BK
a 27,3
a 19,2
c 20,2,1
c 21,2,2
c 22,2,3
c 23,2,4
c 24,2,5
c 25,2,6
c 26,2,7
B7
.endm
BK
Zt 16,.L6
lsr x17,x27,#3
Zt 17,.Ld
.p2align 4
.Ls:
a 28,29
B7
.Lt:
A8 x28
Aw x8,x9
Aw x10,x11
Aw x12,x13
Aw x14,x15
A9 x28
c 28,28,64
AN
b.ne .Lt
BI
As 25,8,26
AU
b.ne .Ls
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
p 8,28
AN
b.ne .Ln
c 19,19,1
AU
b.ne .Lu
.L6:
and x16,x30,#7
Zt 16,.Lh
.macro BR
bic x15,x30,#7
AS 28,29,15,3
z 19,19,27
.endm
BR
Zt 15,.La
b .L4
.La:
q 19,19,27
.L4:
l 8,28
a 17,27
a 15,19
.Lg:
l 0,8
p 15,0
p 0,8
c 15,15,1
AU
b.ne .Lg
p 8,28
AN
b.ne .L4
.Lh:
.macro BO
AF 25,26,64
AF 23,24,48
AF 21,22,32
AF 19,20,16
.endm
.macro BL
AF 27,28,80
BO
ldp x29,x30,[sp],#96
.endm
BL
.L7:
ret
.p2align 4
.globl w21_b15_build_batch_rev_ls64
w21_b15_build_batch_rev_ls64:
Zt 1,.L9
Zt 3,.L9
BC
BE
a 29,0
a 30,1
BK
Zt 16,.L8
lsr x17,x27,#3
Zt 17,.Le
.p2align 4
.Lv:
a 28,29
B7
.Lw:
A8 x28
Av x8,x9
Av x10,x11
Av x12,x13
Av x14,x15
A9 x28
c 28,28,64
AN
b.ne .Lw
BI
As 25,8,26
AU
b.ne .Lv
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
p 8,28
AN
b.ne .Lo
c 19,19,1
AU
b.ne .Lx
.L8:
and x16,x30,#7
Zt 16,.Lj
BR
Zt 15,.Lb
b .L5
.Lb:
q 19,19,27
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
AU
b.ne .Li
p 8,28
AN
b.ne .L5
.Lj:
BL
.L9:
ret
.p2align 4
.globl w21_pt_build_rem3_fill_ls64_asm
w21_pt_build_rem3_fill_ls64_asm:
Zt 1,.LB
.macro BN
stp x29,x30,[sp,#-48]!
i 19,20,16
i 21,22,32
.endm
BN
a 9,0
a 10,1
a 11,2
a 12,3
a 13,4
mov x14,#0
.LF:
ldr x0,[x12,x14,lsl #3]
Zt 14,.LG
sub x15,x14,#1
ldr x15,[x11,x15,lsl #3]
b .Lp
.LG:
mov x15,#0
.Lp:
cmp x14,x13
b.hs .LA
ldr x16,[x11,x14,lsl #3]
cmp x16,x10
e 16,10,16,hi
b .Lq
.LA:
a 16,10
.Lq:
cmp x15,x16
b.hs .Lm
AS 17,9,15,3
z 19,16,15
and x20,x15,#7
Zt 20,.Lk
mov x21,#8
z 20,21,20
cmp x19,x20
e 20,19,20,lo
z 19,19,20
.LH:
p 0,17
J 20,20,1
b.ne .LH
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
lsr x20,x19,#6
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
J 20,20,1
b.ne .LI
.Ll:
and x19,x19,#7
Zt 19,.Lm
.LM:
p 0,17
J 19,19,1
b.ne .LM
.Lm:
c 14,14,1
cmp x14,x13
b.ls .LF
BF
.LB:
ret
.p2align 4
.globl w21_pt_build_cost_q38_batch_asm
w21_pt_build_cost_q38_batch_asm:
Zt 1,.LC
BN
mov x8,#37
z 9,8,5
mov x12,#1
c 10,5,1
lsl x13,x12,x10
sub x15,x13,#1
mov x20,#(1 << 38)
mov x21,#0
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
J 1,1,1
b.ne .Lcq_loop
a 0,21
BF
ret
.LC:
mov x0,#0
ret
.p2align 4
.globl w30_pt16_cell_1pass_ls64_asm
w30_pt16_cell_1pass_ls64_asm:
stp x29,x30,[sp,#-80]!
i 19,20,16
BU
a 19,0
a 20,1
a 21,2
a 22,3
a 23,4
a 24,5
a 25,6
mov x26,#1
lsl x26,x26,x7
sub x17,x26,#1
mov x15,#38
z 15,15,7
mov x16,#1
lsl x16,x16,#38
.macro A6 a
mov x\a,#-1
.endm
A6 0
A6 1
A6 2
A6 3
A6 4
A6 5
A6 6
A6 7
lsr x8,x26,#4
a 9,24
.Lp0:
j x9
c 9,9,64
J 8,8,1
AA .Lp0
Zt 20,.Lp5
a 8,19
a 9,21
mov x11,#0
mov x29,#0
.Lp1:
ldp w0,w12,[x8],#8
cbz w12,.Lp4
ldr x13,[x22,x0,lsl #3]
subs x14,x16,x13
b.lt .Lp3
.Lp2:
ldrh w1,[x9],#2
ldr x2,[x23,x1,lsl #3]
cmp x2,x14
b.hi .Lp6
q 2,2,13
lsr x3,x2,x15
cmp x3,x17
e 3,17,3,hi
ldr w4,[x24,x3,lsl #2]
str w4,[x25,x11,lsl #2]
str w11,[x24,x3,lsl #2]
c 29,29,1
.Lp6:
c 11,11,1
J 12,12,1
AA .Lp2
b .Lp4
.Lp3:
AS 9,9,12,1
q 11,11,12
.Lp4:
J 20,20,1
AA .Lp1
a 0,29
b .Lp7
.Lp5:
mov x0,#0
.Lp7:
BO
ldp x29,x30,[sp],#80
ret
.macro BH l
\l:
AS 12,3,11,4
ldp x13,x14,[x12]
stp x13,x14,[x7],#16
c 6,6,1
ldr w11,[x2,x11,lsl #2]
cmn w11,#1
AA \l
.endm
.p2align 4
.globl w30_pt16_walk_pack_ls64_asm
w30_pt16_walk_pack_ls64_asm:
Zt 1,.Lw5
mov x6,#0
a 7,4
lsr x8,x1,#1
A6 9
.Lw0:
o 10,0
cmp x10,x9
AB .Lw4
Q 11,10
cmn w11,#1
AB .Lw2
BH .Lw1
.Lw2:
Q 15,6
lsr x11,x10,#32
cmn w11,#1
AB .Lw3
BH .Lw6
.Lw3:
stp w15,w6,[x5],#8
.macro BZ
J 8,8,1
AA .Lw0
a 0,6
ret
.endm
BZ
.Lw4:
stp w6,w6,[x5],#8
BZ
.Lw5:
mov x0,#0
ret
.p2align 4
.macro Z1 a,b,c
add x\a,x\b,#\c
.endm
.macro Z3 a,b
mov x\a,#\b
.endm
.macro Z4 a,b
mov x\a,x\b
.endm
.macro W49P1 r,k
cmp \r,#0
cneg \r,\r,lt
subs \r,\r,x22
csel \r,\r,xzr,hi
lsr \r,\r,#13
mul x8,\r,\r
umulh x8,x8,x23
add x8,x8,x24
cmp x8,x16
b.hs .Lp9e\k
lsr x9,x8,x17
.Lp9i\k:
ldr w10,[x28,x9,lsl #2]
str w10,[x29,x13,lsl #2]
str w13,[x28,x9,lsl #2]
lsr x10,x9,#4
strb w14,[x27,x10]
.Lp9s\k:
add x13,x13,#1
.endm
.macro W49PE k
.Lp9e\k:
b.hi .Lp9s\k
sub x9,x30,#1
b .Lp9i\k
.endm
.macro W49P2 r,w,k
cbnz \r,.Lp9h\k
str x14,[x24],#8
b .Lp9d\k
.Lp9h\k:
cbz \w,.Lp9z\k
mov w11,\w
.Lp9a\k:
ldr x12,[x20,x11,lsl #3]
str x12,[x23],#8
add x22,x22,#1
ldr w11,[x29,x11,lsl #2]
cbnz w11,.Lp9a\k
lsr x11,\r,#32
cbnz x11,.Lp9b\k
orr x14,x22,x22,lsl #32
str x14,[x24],#8
b .Lp9d\k
.Lp9z\k:
lsr x11,\r,#32
.Lp9b\k:
str w22,[x24],#4
.Lp9c\k:
ldr x12,[x20,x11,lsl #3]
str x12,[x23],#8
add x22,x22,#1
ldr w11,[x29,x11,lsl #2]
cbnz w11,.Lp9c\k
str w22,[x24],#4
orr x14,x22,x22,lsl #32
.Lp9d\k:
.endm
.p2align 4
.globl w49_pt16_fused_ls64_asm
w49_pt16_fused_ls64_asm:
sub sp,sp,#352
stp x29,x30,[sp,#0]
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
mov x19,x0
sub x20,x1,#8
mov x21,x2
mov x22,x3
mov x23,x4
mov x24,x5
ldp x25,x26,[x7,#0]
ldr x28,[x7,#24]
ldr x29,[x7,#32]
sub x29,x29,#4
mov x8,#38
sub x17,x8,x6
mov x14,#1
lsl x30,x14,x6
add x27,sp,#96
mov x9,x27
lsr x10,x30,#8
.Lp9cg:
stp xzr,xzr,[x9],#16
subs x10,x10,#1
b.ne .Lp9cg
mov x0,#0
mov x1,#0
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x7,#0
mov x9,x28
lsr x10,x30,#6
.Lp9cl:
st64b x0,[x9]
add x9,x9,#64
st64b x0,[x9]
add x9,x9,#64
st64b x0,[x9]
add x9,x9,#64
st64b x0,[x9]
add x9,x9,#64
subs x10,x10,#1
b.ne .Lp9cl
mov x16,#1
lsl x16,x16,#38
mov x13,#1
lsr x12,x21,#3
cbz x12,.Lp9t1
.p2align 4
.Lp9b8:
ld64b x0,[x19]
add x19,x19,#64
W49P1 x0,0
W49P1 x1,1
W49P1 x2,2
W49P1 x3,3
W49P1 x4,4
W49P1 x5,5
W49P1 x6,6
W49P1 x7,7
subs x12,x12,#1
b.ne .Lp9b8
b .Lp9t1
W49PE 0
W49PE 1
W49PE 2
W49PE 3
W49PE 4
W49PE 5
W49PE 6
W49PE 7
.Lp9t1:
and x12,x21,#7
cbz x12,.Lp9p2
.Lp9tl:
ldr x0,[x19],#8
cmp x0,#0
cneg x0,x0,lt
subs x0,x0,x22
csel x0,x0,xzr,hi
lsr x0,x0,#13
mul x8,x0,x0
umulh x8,x8,x23
add x8,x8,x24
cmp x8,x16
b.hi .Lp9ts
lsr x9,x8,x17
sub x10,x30,#1
cmp x9,x10
csel x9,x10,x9,hi
ldr w10,[x28,x9,lsl #2]
str w10,[x29,x13,lsl #2]
str w13,[x28,x9,lsl #2]
lsr x10,x9,#4
strb w14,[x27,x10]
.Lp9ts:
add x13,x13,#1
subs x12,x12,#1
b.ne .Lp9tl
.Lp9p2:
mov x23,x25
mov x24,x26
mov x22,#0
mov x14,#0
mov x0,#0
mov x1,#0
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x7,#0
lsr x26,x30,#7
.p2align 4
mov x19,#0
.Lp9c128:
ldr x15,[x27],#8
cbnz x15,.Lp9nz128
cbnz x19,.Lp9sy128
.Lp9e128:
st64b x0,[x24]
add x24,x24,#64
st64b x0,[x24]
add x24,x24,#64
st64b x0,[x24]
add x24,x24,#64
st64b x0,[x24]
add x24,x24,#64
st64b x0,[x24]
add x24,x24,#64
st64b x0,[x24]
add x24,x24,#64
st64b x0,[x24]
add x24,x24,#64
st64b x0,[x24]
add x24,x24,#64
add x28,x28,#512
subs x26,x26,#1
b.ne .Lp9c128
b .Lp9ret
.Lp9sy128:
mov x0,x14
mov x1,x14
mov x2,x14
mov x3,x14
mov x4,x14
mov x5,x14
mov x6,x14
mov x7,x14
mov x19,#0
b .Lp9e128
.Lp9nz128:
mov x16,#8
.Lp9glp:
tst x15,#0xff
b.ne .Lp9gnz
cbnz x19,.Lp9sy16
.Lp9e16:
st64b x0,[x24]
add x24,x24,#64
add x28,x28,#64
b .Lp9gnx
.Lp9sy16:
mov x0,x14
mov x1,x14
mov x2,x14
mov x3,x14
mov x4,x14
mov x5,x14
mov x6,x14
mov x7,x14
mov x19,#0
b .Lp9e16
.Lp9gnz:
ld64b x0,[x28]
add x28,x28,#64
W49P2 x0,w0,0
W49P2 x1,w1,1
W49P2 x2,w2,2
W49P2 x3,w3,3
W49P2 x4,w4,4
W49P2 x5,w5,5
W49P2 x6,w6,6
W49P2 x7,w7,7
mov x19,#1
.Lp9gnx:
lsr x15,x15,#8
subs x16,x16,#1
b.ne .Lp9glp
subs x26,x26,#1
b.ne .Lp9c128
.Lp9ret:
mov x0,x22
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp,#0]
add sp,sp,#352
ret
