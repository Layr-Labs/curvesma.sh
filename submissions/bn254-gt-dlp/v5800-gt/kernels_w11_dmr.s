.arch armv8.7-a+ls64
.text
.macro Q1 a,b,c
stp x\a,xzr,[x\b,#\c]
.endm
.macro I a
b.ge \a
.endm
.macro MM a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro Z8 a
sub sp,sp,#\a
.endm
.macro Q9 a,b,c
subs x\a,x\b,x\c
.endm
.macro Ze a,b
stp xzr,xzr,[x\a,#\b]
.endm
.macro Z9 a,b,c
csel x\a,x\b,x\c,hs
.endm
.macro Q7 a,b,c
lsl x\a,x\b,#\c
.endm
.macro ZA a,b,c,d
orr w\a,w\b,w\c,lsl #\d
.endm
.macro ZM a,b,c,d
adds x\a,x\b,x\c,lsl #\d
.endm
.macro gM
l 23,24,48
l 21,22,32
l 19,20,16
.endm
.macro Zs
s 2,3,9,16
s 4,5,9,32
s 6,7,9,48
.endm
.macro gN
i 19,20,16
i 21,22,32
i 23,24,48
i 25,26,64
i 27,28,80
.endm
.macro gO
L 19,20,0
L 25,26,64
L 21,22,16
L 27,28,80
.endm
.macro Zu
A 0,19
A 1,20
q x2,#64
.endm
.macro gP
ldrb w14,[x8]
add w14,w14,w23
strb w14,[x8]
.endm
.macro Zv
S 19,20,0
S 21,22,16
.endm
.macro Za
A 2,20
A 3,21
.endm
.macro gQ
_s
Qm x7,x9
Qm x9,x11
Qm x11,x12
.endm
.macro Zw
k 4,6,0,0
Qt 7,9
.endm
.macro ZK
n 0,1
ret
.endm
.macro Zx
Q3 0
i 21,22,16
.endm
.macro gR
C 16,7
csel x16,x7,x16,hi
.endm
.macro ZL
ZF 27
gr
.endm
.macro gS
ZH
i 25,26,48
i 16,17,112
.endm
.macro Zy
Zr
Z6 x14,x15
.endm
.macro gT
l 27,28,80
l 25,26,64
gM
.endm
.macro gU
n 2,1
movz x3,#1,lsl #32
.endm
.macro gV
r 3,10,7
C 3,2
b.hs .Lf
.endm
.macro gW
Q3 0
Qu
m 21,16
m 29,80
.endm
.macro gX
Q3 0
Z_
m 21,16
m 27,80
.endm
.macro V a,b,c,d,e,f,g
gL \a,\b
Qe \c,\d
a \e,\f
I \g
.endm
.macro Z7 a,b
ngcs \a,\a
b \b
.endm
.macro ZN a
subs \a,\a,#1
.endm
.macro R a,b,c
sub x\a,x\b,x\c
.endm
.macro Q6 a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro H a,b,c
add x\a,x\b,#\c
.endm
.macro U a,b,c
lsr x\a,x\b,#\c
.endm
.macro ZZ a,b
adc x\a,x\b,xzr
.endm
.macro t a,p,o
str x\a,[x\p],#\o
.endm
.macro S a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro L a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro C a,b
cmp x\a,x\b
.endm
.macro w a,p,i
ldrh w\a,[x\p,x\i,lsl #1]
.endm
.macro J a,b,c,s
add x\a,x\b,x\c,lsl #\s
.endm
.macro Y a,l
cbz x\a,\l
.endm
.macro Qe a,l
cbnz x\a,\l
.endm
.macro Z a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro ZP a,p,i
str x\a,[x\p,x\i,lsl #3]
.endm
.macro a a,i
cmp x\a,#\i
.endm
.macro A a,b
mov x\a,x\b
.endm
.macro n a,i
mov x\a,#\i
.endm
.macro p a,b,i
H \a,\b,\i
.endm
.macro r a,b,c
add x\a,x\b,x\c
.endm
.macro Qa a,b,c
adds x\a,x\b,x\c
.endm
.macro v a,b,c
mul x\a,x\b,x\c
.endm
.macro Qb a,b,c
umulh x\a,x\b,x\c
.endm
.macro s a,b,p,o
ldp x\a,x\b,[x\p,#\o]
.endm
.macro k a,b,p,o
Q6 \a,\b,\p,\o
.endm
.macro l a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro i a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro x a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro o a,o
ldr x\a,[sp,#\o]
.endm
.macro m a,o
str x\a,[sp,#\o]
.endm
.macro ZD a,b,c,s
extr x\a,x\b,x\c,#\s
.endm
.macro Zt a
.globl \a
\a:
.endm
.macro SYM_END a
.endm
.macro LD64_0 a
ld64b x0,[\a]
.endm
.macro Z5 a
ld64b x2,[\a]
.endm
.macro Q0 a,b
ldadd x21,\a,[\b]
.endm
.macro f
ld64b x0,[x11]
t 16,0,8
H 16,16,1
t 16,1,8
H 16,16,1
t 16,2,8
H 16,16,1
t 16,3,8
H 16,16,1
t 16,4,8
H 16,16,1
t 16,5,8
H 16,16,1
t 16,6,8
H 16,16,1
t 16,7,8
H 16,16,1
st64b x0,[x11]
H 11,11,64
.endm
.macro e
ldp x0,x1,[x11]
t 16,0,8
H 16,16,1
t 16,1,8
H 16,16,1
stp x0,x1,[x11],#16
.endm
.macro c
ldr x14,[x11]
t 16,14,8
t 14,11,8
H 16,16,1
.endm
.macro z a
adc x\a,xzr,xzr
.endm
.macro Q3 a
i 19,20,\a
.endm
.macro q a,b
add \a,sp,\b
.endm
.macro MN a
mov x\a,xzr
.endm
.macro Qt a,b
k \a,\b,0,16
.endm
.macro WL a,b,c
ZD \a,\b,\c,63
.endm
.macro Qs a
eor x5,x5,\a
.endm
.macro ZF a
l \a,28,64
.endm
.macro Qg
stp xzr,xzr,[x0,#32]
.endm
.macro Qj a,b,c,d
WL \a,\a,\b
WL \b,\b,\c
WL \c,\c,\d
.endm
.macro Qk
b .LT
.endm
.macro WN a,b
negs \a,\a
ngcs \b,\b
.endm
.macro gG
p 2,2,1
R 7,7,12
R 4,4,12
r 5,5,21
r 6,6,22
Q9 3,3,20
.endm
.macro MJ a,b,c,d
Qb \a,\b,\c
Qa \d,\d,\a
.endm
.macro Zk
o 0,128
Q1 2,0,0
.endm
.macro Qu
i 27,28,64
.endm
.macro ML a,b,c,d
v \a,\b,\c
Qa \d,\d,\a
.endm
.macro gH
Q9 5,5,13
ZP 5,0,3
cinc x9,x9,lo
p 10,10,1
.endm
.macro Zl
udiv x3,x1,x2
x 1,3,2,1
.endm
.macro Zm
udiv x3,x2,x1
x 2,3,1,2
.endm
.macro Wr
l 19,20,0
.endm
.macro G a,b,c,d,e,f,g
s \a,\b,\c,\d
s \e,\f,\c,\g
.endm
.macro ZW
b .LR
.endm
.macro ZY
q x0,#64
q x1,#0
.endm
.macro Z_
i 25,26,64
.endm
.macro gr
l 29,30,80
.endm
.macro ZE
l 25,26,64
.endm
.p2align 4
Zt b15_c3_build_b0row_ls64
Y 4,.LQ
A 8,0
A 9,1
A 15,2
A 16,3
A 17,4
.LS:
R 10,15,9
C 17,10
csel x10,x17,x10,lo
R 17,17,10
J 11,8,9,3
and x12,x9,#7
Y 12,.LC
n 13,8
R 12,13,12
C 10,12
csel x12,x10,x12,lo
R 10,10,12
tbz x12,#2,.Lr
e
e
.Lr:
tbz x12,#1,.Ls
e
.Ls:
tbz x12,#0,.LC
c
.LC:
a 10,64
b.lo .Lt
U 12,10,6
and x10,x10,#63
J 13,11,12,9
.p2align 4
.LU:
f
f
f
f
f
f
f
f
C 11,13
b.lo .LU
.Lt:
a 10,16
b.lo .LW
U 12,10,4
and x10,x10,#15
J 13,11,12,7
.Lu:
f
f
C 11,13
b.lo .Lu
.LW:
tbz x10,#3,.Lv
f
.Lv:
tbz x10,#2,.Lw
e
e
.Lw:
tbz x10,#1,.Lx
e
.Lx:
tbz x10,#0,.LX
c
.LX:
n 9,0
Qe 17,.LS
.LQ:
ret
SYM_END b15_c3_build_b0row_ls64
.p2align 4
Zt w15_e8_owner_drain
cbz x1,.LD
A 9,0
mov w10,w2
A 12,1
lsr x11,x12,#11
cbz x11,.LZ
.L00:
.rept 256
ld64b x0,[x9]
p 9,9,64
staddb w10,[x0]
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
.endr
subs x11,x11,#1
b.ne .L00
.LZ:
ubfx x11,x12,#3,#8
cbz x11,.Ldt
.L01:
ld64b x0,[x9]
p 9,9,64
staddb w10,[x0]
staddb w10,[x1]
staddb w10,[x2]
staddb w10,[x3]
staddb w10,[x4]
staddb w10,[x5]
staddb w10,[x6]
staddb w10,[x7]
subs x11,x11,#1
b.ne .L01
.Ldt:
and x11,x12,#7
cbz x11,.LD
.L02:
ldr x0,[x9],#8
staddb w10,[x0]
subs x11,x11,#1
b.ne .L02
.LD:
ret
SYM_END w15_e8_owner_drain
.p2align 4
Zt w20_s2_upper_level_loop_pb_batch
Y 1,.L03
stp x29,x30,[sp,#-80]!
Q3 16
i 21,22,32
i 25,26,48
Qu
A 25,0
A 26,1
A 27,2
A 17,3
A 28,3
.L04:
s 2,19,25,8
a 19,0
b.lt .Lw20us
G 3,20,25,24,8,9,40
a 8,0
b.le .Lw20us
Q9 3,19,3
b.lt .L05
.macro _q
s 7,4,25,56
ldr x12,[x25,#80]
G 5,6,25,88,21,22,104
.endm
_q
add x0,x19,#(1<<23)
tst x0,#-0x4000000000
b.ne .LF
.p2align 4
.Lw20um:
umulh x13,x3,x9
clz x14,x13
lsl x13,x13,x14
extr x13,x14,x13,#53
ldr x13,[x27,x13,lsl #3]
sub x14,x7,x13
asr x0,x14,#32
add x15,x4,x13
cmp x0,x15,asr #32
b.gt .L06
asr x1,x15,#32
st64b x0,[x17]
add x17,x17,#64
.L06:
add x2,x2,#1
sub x7,x7,x12
sub x4,x4,x12
add x5,x5,x21
add x6,x6,x22
subs x3,x3,x20
add x20,x20,x8
b.ge .Lw20um
.Lw20us:
p 25,25,120
ZN x26
b.ne .L04
R 0,17,28
U 0,0,6
ZF 27
l 25,26,48
l 21,22,32
l 19,20,16
ldp x29,x30,[sp],#80
ret
.LF:
C 3,19
csel x16,x19,x3,gt
Qb 13,16,9
clz x14,x13
lsl x13,x13,x14
ZD 13,14,13,53
Z 13,27,13
R 14,7,13
asr x0,x14,#32
r 15,4,13
cmp x0,x15,asr #32
b.gt .L07
asr x1,x15,#32
A 10,3
A 3,16
st64b x0,[x17]
A 3,10
p 17,17,64
.L07:
gG
r 20,20,8
I .LF
b .Lw20us
.L05:
a 20,0
I .Lw20us
_q
.L08:
gG
r 20,20,8
I .Lw20um
a 20,0
b.lt .L08
b .Lw20us
.L03:
n 0,0
ret
SYM_END w20_s2_upper_level_loop_pb_batch
.macro WE0 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
Q0 \d,\b
str \c,[\d]
.endm
.macro WE1 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
Q0 \d,\b
str \c,[\d]
.endm
.macro gx a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #1
\a \c,\c,x27,lsl #1
Q0 \d,\b
str \c,[\d]
.endm
.macro gy a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x12
\a \c,\c,x13
Q0 \d,\b
str \c,[\d]
.endm
.macro gz a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
Q0 \d,\b
str \c,[\d]
.endm
.macro WE5 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
Q0 \d,\b
str \c,[\d]
.endm
.macro WK1 a,b,c,d
\a \b,\b,x26
\a \c,\c,x27
Q0 \d,\b
str \c,[\d]
.endm
.macro WK2 a,b,c,d
\a \b,\b,x26,lsl #1
\a \c,\c,x27,lsl #1
Q0 \d,\b
str \c,[\d]
.endm
.macro WK3 a,b,c,d
\a \b,\b,x12
\a \c,\c,x13
Q0 \d,\b
str \c,[\d]
.endm
.macro ha a,b,c,d
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
Q0 \d,\b
str \c,[\d]
.endm
.macro j1 a,b,c,d
\a \b,\b,x12,lsl #1
\a \c,\c,x13,lsl #1
Q0 \d,\b
str \c,[\d]
.endm
.macro WTL0_A
Z5 x1
br x8
.endm
.macro WTL0_B
LD64_0 x9
br x0
.endm
.macro WTL04_A
add x0,x9,#64
Z5 x0
br x1
.endm
.macro WTL04_B
H 8,1,64
LD64_0 x8
br x9
.endm
.macro gn
H 9,0,64
LD64_0 x9
br x0
.endm
.macro gZ
H 1,8,64
Z5 x1
br x8
.endm
.macro Qf
br x29
.endm
.macro d o,a,b,r,xs:vararg
.irp x,\xs
W\x \o,\a,\b,\r
.endr
.endm
.altmacro
.macro _d o,a,b,r,k
.if \k==1
WE0 \o,\a,\b,\r
.elseif \k==2
gx \o,\a,\b,\r
.elseif \k==3
gy \o,\a,\b,\r
.elseif \k==4
gz \o,\a,\b,\r
.elseif \k==5
WK1 \o,\a,\b,\r
.elseif \k==6
WK2 \o,\a,\b,\r
.elseif \k==7
WK3 \o,\a,\b,\r
.elseif \k==8
ha \o,\a,\b,\r
.elseif \k==9
j1 \o,\a,\b,\r
.endif
.endm
.macro WE3 o,a,b,r,v
.irp s,0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60
_d \o,\a,\b,\r,((\v>>\s)&15)
.endr
.endm
.macro WP0 o,a,b,r
.endm
.macro WK4 n,v
.macro WP\n o,a,b,r
WE3 \o,\a,\b,\r,\v
.endm
.endm
.macro WE2 v
WK4 %_n,\v
.set _n,_n+1
.endm
.set _n,1
.irp v,1,81,1,1361,81,97,2,21841,1377,1617,113,349521,1617,22097,113,5592401,22097,25953,114,89478481,353633,415313,1905,1431655761,415313,5658193,1905,22906492241,5658193,6645089,1906,366503875921,90531169,106321489,30577,5864062014801,106321489,1448498769,30577,93824992236881,1448498769,1701143905,30578,1501199875790161,23175980385,27218302545,489329,24019198012642641,27218302545,370815686225,489329,384307168202282321,370815686225,435492840801,489330,6148914691236517201,5933050979681,6967885452881,7829361,97,3,1633,98,129,4,1633,129,99,4,26209,2145,1665,145,26209,1665,2145,145,419425,2146,26721,146,419425,2147,26721,147,6710881,26722,34433,148,6710881,34433,26723,148,107374177,551009,427649,2449,107374177,427649,551009,2449,1717986913,551010,6842465,2450,1717986913,551011,6842465,2451
WE2 \v
.endr
.noaltmacro
.macro WT3_PAIR s,op,t,pa,pb,pc
.Lw20_t3a_\s\()_\t\()_\pa\()_\pb\()_\pc:
WP\pa \op,x2,x3,x8
WP\pb \op,x4,x5,x8
WP\pc \op,x6,x7,x8
.if \t == 0
WTL0_A
.elseif \t == 1
Qf
.else
WTL04_A
.endif
.Lw20_t3b_\s\()_\t\()_\pa\()_\pb\()_\pc:
WP\pa \op,x2,x3,x0
WP\pb \op,x4,x5,x0
WP\pc \op,x6,x7,x0
.if \t == 0
WTL0_B
.elseif \t == 1
Qf
.else
WTL04_B
.endif
.endm
.macro WT3_C a,b,c,d,e
.irp pc,0,1,2,3,4,5,6,7
WT3_PAIR \a,\b,\c,\d,\e,\pc
.endr
.endm
.macro WT3_B a,b,c,d
.irp pb,0,1,2,3,4,5,6,7
WT3_C \a,\b,\c,\d,\pb
.endr
.endm
.macro WD a,b,c
.irp pa,0,1,2,3,4,5,6,7
WT3_B \a,\b,\c,\pa
.endr
.endm
WD 0,add,0
WD 0,add,1
WD 0,add,2
WD 1,sub,0
WD 1,sub,1
WD 1,sub,2
.macro WT4_ALL s,op,pa,pb,pc,pd
.Lw20_t4_\s\()_0_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x2,x3,x0
WP\pb \op,x4,x5,x0
WP\pc \op,x6,x7,x0
WP\pd \op,x8,x9,x0
Qf
.Lw20_t4_\s\()_1_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x0,x1,x9
WP\pb \op,x2,x3,x9
WP\pc \op,x4,x5,x9
WP\pd \op,x6,x7,x9
Qf
.Lw20_t4_\s\()_2_\pa\()_\pb\()_\pc\()_\pd:
WP\pb \op,x2,x3,x8
WP\pc \op,x4,x5,x8
WP\pd \op,x6,x7,x8
ldr x0,[x9,#64]
WP\pa \op,x0,x1,x8
Qf
.Lw20_t4_\s\()_3_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x2,x3,x1
WP\pb \op,x4,x5,x1
WP\pc \op,x6,x7,x1
WP\pd \op,x8,x9,x1
gn
.Lw20_t4_\s\()_4_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x0,x1,x9
WP\pb \op,x2,x3,x9
WP\pc \op,x4,x5,x9
WP\pd \op,x6,x7,x9
gZ
.endm
.macro WT4_D a,b,c,d,e
.irp pd,0,1,2,3
WT4_ALL \a,\b,\c,\d,\e,\pd
.endr
.endm
.macro WT4_C a,b,c,d
.irp pc,0,1,2,3
WT4_D \a,\b,\c,\d,\pc
.endr
.endm
.macro WT4_B a,b,c
.irp pb,0,1,2,3
WT4_C \a,\b,\c,\pb
.endr
.endm
.macro gF a,b
.irp pa,0,1,2,3
WT4_B \a,\b,\pa
.endr
.endm
gF 0,add
gF 1,sub
.macro Qn s,op,pid
.Lw20_pat_\s\()_0_\pid:
WP\pid \op,x2,x3,x8
WTL0_A
.Lw20_pat_\s\()_1_\pid:
WP\pid \op,x2,x3,x8
Qf
.Lw20_pat_\s\()_2_\pid:
WP\pid \op,x2,x3,x0
WTL0_B
.Lw20_pat_\s\()_3_\pid:
WP\pid \op,x2,x3,x0
Qf
.endm
.altmacro
.macro _qa i
Qn 0,add,\i
Qn 1,sub,\i
.endm
.set .Lzz,0
.rept 110
_qa %.Lzz
.set .Lzz,.Lzz+1
.endr
.L09:
WTL0_A
.L0a:
WTL0_B
.L0b:
Qf
.LK:
.macro WLT3_C s,w,t,pa,pb
.irp pc,0,1,2,3,4,5,6,7
.long .Lw20_t3\w\()_\s\()_\t\()_\pa\()_\pb\()_\pc - .LK
.endr
.endm
.macro WLT3_B a,b,c,d
.irp pb,0,1,2,3,4,5,6,7
WLT3_C \a,\b,\c,\d,\pb
.endr
.endm
.macro y s,w,t
.irp pa,0,1,2,3,4,5,6,7
WLT3_B \s,\w,\t,\pa
.endr
.endm
y 0,a,0
y 0,a,1
y 0,a,2
y 0,b,0
y 0,b,1
y 0,b,2
y 1,a,0
y 1,a,1
y 1,a,2
y 1,b,0
y 1,b,1
y 1,b,2
.LL:
.macro WLT4_D s,m,pa,pb,pc
.irp pd,0,1,2,3
.long .Lw20_t4_\s\()_\m\()_\pa\()_\pb\()_\pc\()_\pd - .LL
.endr
.endm
.macro WLT4_C a,b,c,d
.irp pc,0,1,2,3
WLT4_D \a,\b,\c,\d,\pc
.endr
.endm
.macro WLT4_B a,b,c
.irp pb,0,1,2,3
WLT4_C \a,\b,\c,\pb
.endr
.endm
.macro WLT4_L s,m
.irp pa,0,1,2,3
WLT4_B \s,\m,\pa
.endr
.endm
WLT4_L 0,0
WLT4_L 0,1
WLT4_L 0,2
WLT4_L 0,3
WLT4_L 0,4
WLT4_L 1,0
WLT4_L 1,1
WLT4_L 1,2
WLT4_L 1,3
WLT4_L 1,4
.LM:
.macro WE4 s,m,p
.long .Lw20_pat_\s\()_\m\()_\p-.LM
.endm
.macro T s,m
.set .Lzz,0
.rept 110
WE4 \s,\m,%.Lzz
.set .Lzz,.Lzz+1
.endr
.endm
T 0,0
T 0,1
T 0,2
T 0,3
T 1,0
T 1,1
T 1,2
T 1,3
.noaltmacro
.Lz:
.long .L09 - .Lz
.long .L0a - .Lz
.long .L0b - .Lz
.p2align 4
Zt w20_get_pp3_t3_ptr
J 0,0,0,1
r 0,0,1
Q7 0,0,9
J 0,0,2,6
J 0,0,3,3
r 0,0,4
adr x6,.LK
.macro ZR
ldrsw x7,[x6,x0,lsl #2]
r 0,6,7
ret
.endm
ZR
SYM_END w20_get_pp3_t3_ptr
.p2align 4
Zt w20_get_pp3_t4_ptr
Q7 0,0,8
J 0,0,1,6
J 0,0,2,4
J 0,0,3,2
r 0,0,4
adr x6,.LL
ZR
SYM_END w20_get_pp3_t4_ptr
.p2align 4
Zt w20_get_pp3_pat_ptr
n 5,110
MM 0,0,5,1
adr x6,.LM
ZR
SYM_END w20_get_pp3_pat_ptr
.p2align 4
Zt w20_get_pp3_sp_ptr
adr x6,.Lz
ZR
SYM_END w20_get_pp3_sp_ptr
.p2align 4
Zt w20_polx_init_p2_ring
Y 0,.Lk
stp x29,x30,[sp,#-96]!
Q3 16
i 21,22,32
i 23,24,48
Z_
i 27,28,80
Z8 4096
Z8 1056
A 29,0
G 20,21,29,0,22,23,16
G 24,25,29,32,26,27,48
ldr x28,[x29,#80]
Y 20,.L6
Y 21,.L6
Y 23,.L6
Y 28,.L6
n 19,0
.Lm:
ldrb w10,[x23,x19]
w 11,24,19
ldrb w12,[x23,x11]
w 11,24,11
ldrb w13,[x23,x11]
ZA 10,10,12,1
ZA 10,10,13,2
strb w10,[sp,x19]
.macro ZS
p 19,19,1
a 19,729
.endm
ZS
b.lt .Lm
q x30,#736
n 19,0
.Ln:
ldrb w10,[sp,x19]
w 11,25,19
ldrb w12,[sp,x11]
w 11,25,11
ldrb w13,[sp,x11]
ZA 10,10,12,3
ZA 10,10,13,6
strh w10,[x30,x19,lsl #1]
ZS
b.lt .Ln
q x14,#2208
n 19,0
.Lo:
w 10,30,19
w 11,26,19
w 12,30,11
w 11,26,11
w 13,30,11
ZA 10,10,12,9
ZA 10,10,13,18
ldr w15,[x20,x10,lsl #2]
cmn w15,#1
b.eq .L6
str w15,[x14,x19,lsl #2]
ZS
b.lt .Lo
s 8,9,29,64
ldr x15,[x8]
n 19,0
.Lp:
J 2,27,19,4
ldp x0,x1,[x2]
J 20,28,19,10
n 23,0
A 24,0
A 25,15
.Lq:
a 23,4
csel x24,x1,x24,eq
and x3,x24,#0xFFFF
U 24,24,16
and x4,x25,#7
U 25,25,8
ldr w7,[x14,x3,lsl #2]
Q7 7,7,3
MM 10,7,22,21
J 12,28,3,10
J 30,20,23,4
.macro ZJ a
ldrb w6,[x9,x5]
MM 7,6,22,10
J 11,12,5,7
Q6 7,11,30,\a
.endm
A 5,4
ZJ 0
Qs #1
ZJ 128
Qs #2
ZJ 384
Qs #1
ZJ 256
p 30,30,512
Qs #4
ZJ 256
Qs #1
ZJ 384
Qs #2
ZJ 128
Qs #1
ZJ 0
.purgem ZJ
p 23,23,1
a 23,8
b.lt .Lq
ZS
b.lt .Lp
n 0,0
b .Li
.L6:
n 0,-1
.Li:
q sp,#4096
q sp,#1056
l 27,28,80
ZE
gM
ldp x29,x30,[sp],#96
ret
.Lk:
n 0,-1
ret
SYM_END w20_polx_init_p2_ring
.macro W22_END a,b,c,d,e,f
lsr x3,x16,#(\e - 1)
extr x3,x3,x11,#(32 + \d)
extr x3,x3,x10,#(32 + \c)
extr x3,x3,x28,#(32 + \b)
ldp x19,x17,[x17,#(16 * \f)]
ldr x9,[x23,x3,lsl #3]
LD64_0 x9
br x0
.endm
.macro W22_LEAF a,b,c,d,e,f,g
ldp x2,x4,[x20,#\b]
add x24,x24,x2
add x25,x25,x4
W22_END \a,\c,\d,\e,\f,\g
.endm
.macro W22_PO pu,m2,c0,c1
ldr x3,[x1,#8]
tbnz x3,#63,\pu
s 16,14,1,16
s 15,8,1,32
a 15,0
b.le \pu
Q9 16,3,16
b.lt \pu
s 10,11,1,48
s 24,25,1,64
\m2
s 4,5,\c0,216
ldr x6,[x\c0,#232]
asr x0,x8,#32
x 10,4,0,10
asr x1,x10,#32
x 11,5,0,11
x 11,6,1,11
asr x2,x11,#32
s 4,5,\c0,256
s 6,7,\c0,240
MM 24,0,4,24
MM 25,0,5,25
MM 24,1,6,24
MM 25,1,7,25
\c1
ldr w28,[x\c0,#0]
bfi x28,x8,#32,#32
ldp w4,w5,[x\c0,#8]
Q7 10,10,32
orr x10,x10,x4
Q7 11,11,32
orr x11,x11,x5
.endm
.macro W22_F1
ldr x17,[x1,#80]
.endm
.macro W22_F2
MM 24,2,26,24
MM 25,2,27,25
.endm
.macro W22_W1
o 9,112
.endm
.macro W22_W2
s 4,5,9,200
MM 24,2,4,24
MM 25,2,5,25
.endm
.macro W22_DL3_FAST pb,c2,c1,c0,cr,nb
.p2align 4
Zt \pb
Y 2,.L_\pb\()_ret
stp x29,x30,[sp,#-128]!
i 19,20,16
i 21,22,32
i 23,24,48
i 25,26,64
i 27,28,80
i 1,2,96
A 20,0
n 21,8
ldr x23,[x20,#192]
s 26,27,20,200
adr x29,.L_\pb\()_mp
s 22,30,20,16
and x12,x22,#0xffffffff00000000
and x13,x30,#0xffffffff00000000
b .L_\pb\()_po
.L_\pb\()_pu:
l 1,2,96
subs x2,x2,#1
b.eq .L_\pb\()_t
p 1,1,88
i 1,2,96
.L_\pb\()_po:
W22_PO .L_\pb\()_pu,W22_F1,20,W22_F2
W22_END \pb,\c2,\c1,\c0,\cr,0
.p2align 4
.L_\pb\()_mp:
subs x16,x16,x14
b.lt .L_\pb\()_pu
add x14,x14,x15
adds x28,x28,x28,lsl #32
b.cs .L_\pb\()_c1
adds x10,x10,x10,lsl #32
b.cs .L_\pb\()_c01
adds x11,x11,x11,lsl #32
b.cs .L_\pb\()_c001
W22_LEAF \pb,64,\c2,\c1,\c0,\cr,0
.L_\pb\()_c001:
W22_LEAF \pb,80,\c2,\c1,\c0,\cr,1
.L_\pb\()_c01:
adds x11,x11,x30,lsl #32
b.cs .L_\pb\()_c011
W22_LEAF \pb,96,\c2,\c1,\c0,\cr,2
.L_\pb\()_c011:
W22_LEAF \pb,112,\c2,\c1,\c0,\cr,3
.L_\pb\()_c1:
adds x10,x10,x22,lsl #32
b.cs .L_\pb\()_c11
adds x11,x11,x12
b.cs .L_\pb\()_c101
W22_LEAF \pb,128,\c2,\c1,\c0,\cr,4
.L_\pb\()_c101:
W22_LEAF \pb,144,\c2,\c1,\c0,\cr,5
.L_\pb\()_c11:
adds x11,x11,x13
b.cs .L_\pb\()_c111
W22_LEAF \pb,160,\c2,\c1,\c0,\cr,6
.L_\pb\()_c111:
W22_LEAF \pb,176,\c2,\c1,\c0,\cr,7
.L_\pb\()_t:
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#128
.L_\pb\()_ret:
ret
SYM_END \pb
.endm
.macro W21_T6_DAG_BODY a,b,c
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
Z5 x1
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
LD64_0 x9
br x0
.endm
.macro W21_T6_END_BODY a,b,c
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
Z5 x1
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
br x29
.endm
.macro W21_T11_END_BODY a,b
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
add x0,x9,#64
Z5 x0
WE0 \a,x1,x2,x0
WE0 \a,x3,x4,x0
WE0 \a,x5,x6,x0
WE0 \a,x7,x8,x0
LD64_0 x9
WE0 \a,x0,x1,x8
WE0 \a,x2,x3,x8
WE0 \a,x4,x5,x8
WE0 \a,x6,x7,x8
br x29
.endm
.macro W21_T3_END_BODY a,b
WE0 \a,x2,x3,x0
WE0 \a,x4,x5,x0
WE0 \a,x6,x7,x0
br x29
.endm
.macro Qi k,op
.p2align 4
.Lw21_\k\()_t6d:
W21_T6_DAG_BODY \op,0,0
.p2align 4
.Lw21_\k\()_t6e:
W21_T6_END_BODY \op,0,0
.p2align 4
.Lw21_\k\()_t11e:
W21_T11_END_BODY \op,0
.p2align 4
.Lw21_\k\()_t3e:
W21_T3_END_BODY \op,0
.endm
Qi p,add
Qi n,sub
.p2align 4
Zt w21_polx_t6_get_stub_ptr
a 0,7
b.hi .Lw21_bad
adr x2,.Lw21_jt
ldrsw x3,[x2,x0,lsl #2]
r 0,2,3
ret
.Lw21_bad:
n 0,0
ret
.Lw21_jt:
.long .Lw21_p_t6d - .Lw21_jt
.long .Lw21_p_t6e - .Lw21_jt
.long .Lw21_p_t11e - .Lw21_jt
.long .Lw21_p_t3e - .Lw21_jt
.long .Lw21_n_t6d - .Lw21_jt
.long .Lw21_n_t6e - .Lw21_jt
.long .Lw21_n_t11e - .Lw21_jt
.long .Lw21_n_t3e - .Lw21_jt
SYM_END w21_polx_t6_get_stub_ptr
W22_DL3_FAST w22_dl3_fast_666_11,26,26,26,27,29
W22_DL3_FAST w22_dl3_fast_655_11,26,27,27,27,27
W22_DL3_FAST w22_dl3_fast_555_11,27,27,27,27,26
W22_DL3_FAST w22_dl3_fast_554_11,27,27,28,27,25
W22_DL3_FAST w22_dl3_fast_544_11,27,28,28,27,24
W22_DL3_FAST w22_dl3_fast_444_11,28,28,28,27,23
W22_DL3_FAST w22_dl3_fast_444_10,28,28,28,28,22
W22_DL3_FAST w22_dl3_fast_443_10,28,28,29,28,21
W22_DL3_FAST w22_dl3_fast_443_8,28,28,29,30,19
W22_DL3_FAST w22_dl3_fast_433_10,28,29,29,28,20
W22_DL3_FAST w22_dl3_fast_433_8,28,29,29,30,18
W22_DL3_FAST w22_dl3_fast_333_10,29,29,29,28,19
W22_DL3_FAST w22_dl3_fast_333_9,29,29,29,29,18
W22_DL3_FAST w22_dl3_fast_333_8,29,29,29,30,17
W22_DL3_FAST w22_dl3_fast_332_8,29,29,30,30,16
W22_DL3_FAST w22_dl3_fast_332_7,29,29,30,31,15
W22_DL3_FAST w22_dl3_fast_322_8,29,30,30,30,15
W22_DL3_FAST w22_dl3_fast_322_7,29,30,30,31,14
W22_DL3_FAST w22_dl3_fast_222_7,30,30,30,31,13
W22_DL3_FAST w22_dl3_fast_8k,29,29,30,33,13
.purgem T
.macro WC
Zv
.endm
.macro go
S 23,24,64
S 25,26,80
.endm
.macro gq
S 27,28,64
S 29,30,80
S 14,15,96
S 16,17,112
.endm
.macro gu d,a,b,c
mul \d,\a,\b
adds \d,\d,\c
umulh \c,\a,\b
adc \c,\c,xzr
.endm
.macro MP k
.Lg8_retB_\k:
ldr x0,[sp,#128]
Q6 27,28,0,0
Q6 29,30,0,16
Q6 14,15,0,32
Q6 16,17,0,48
b .LA
.endm
.macro MQ w,k,a0,a1,a2,a3,r4,r5,r6,r7
cbnz x11,.Lg\w\()_chkB_\k
cmp \a3,#0
b.ge .Lg\w\()_k\k
negs \a0,\a0
ngcs \a1,\a1
ngcs \a2,\a2
ngcs \a3,\a3
b .Lg\w\()_k\k
.Lg\w\()_chkB_\k:
cmp \r7,#0
b.ge .Lg\w\()_k\k
negs \r4,\r4
ngcs \r5,\r5
ngcs \r6,\r6
ngcs \r7,\r7
b .Lg\w\()_k\k
.endm
.macro ZI a,b,c,d
negs \a,\a
ngcs \b,\b
ngcs \c,\c
ngcs \d,\d
.endm
.macro Z6 a,b
ngcs \a,\a
ngcs \b,\b
.endm
.macro Qo k,ab,r0,r1,r2,r3
.Lg4_ret\ab\()_\k:
o 0,128
stp \r0,\r1,[x0,#0]
stp \r2,\r3,[x0,#16]
b .LR
.endm
.macro Ql k,ab,r0,r1,r2,r3,r4,r5
.Lg6_ret\ab\()_\k:
o 0,128
stp \r0,\r1,[x0,#0]
stp \r2,\r3,[x0,#16]
stp \r4,\r5,[x0,#32]
b .LT
.endm
.macro MO k
.Lg8_retA_\k:
ldr x0,[sp,#128]
Q6 19,20,0,0
Q6 21,22,0,16
Q6 23,24,0,32
Q6 25,26,0,48
b .LA
.endm
.macro Zb w,k,ah,bh,al,bl,nx
.Lg\w\()_k\k:
orr x0,\ah,\bh
cbz x0,\nx
clz x2,x0
cbz x2,.Lg\w\()_sh0_\k
neg x3,x2
lsl x0,\ah,x2
lsr x4,\al,x3
orr x0,x0,x4
lsl x1,\bh,x2
lsr x4,\bl,x3
orr x1,x1,x4
b .Lg\w\()_chk_\k
.Lg\w\()_sh0_\k:
mov x0,\ah
mov x1,\bh
.Lg\w\()_chk_\k:
movz x5,#1,lsl #32
C 0,1
b.lo .Lg\w\()_ba_\k
C 1,5
b.lo .Lg\w\()_fbA_\k
adr x12,.Lg\w\()_post_\k
b .LH
.Lg\w\()_ba_\k:
C 0,5
b.lo .Lg\w\()_fbB_\k
adr x12,.Lg\w\()_post_\k
b .LB
.Lg\w\()_post_\k:
mov w0,w2
U 1,2,32
mov w2,w3
U 3,3,32
A 11,4
.endm
.macro Qh w,k,ab,r,nb
.Lg\w\()_fb\ab\()_\k:
mov x4,\r
n 3,\nb
R 3,3,2
.endm
.macro Zd w,k
mov x0,sp
add x1,sp,#64
n 2,\k
adr x12,.Lg\w\()_fbAret_\k
b .LG
.Lg\w\()_fbAret_\k:
cbz x0,.Lg\w\()_retA_\k
.endm
.macro Zc w,k
add x0,sp,#64
mov x1,sp
n 2,\k
adr x12,.Lg\w\()_fbBret_\k
b .LG
.Lg\w\()_fbBret_\k:
cbz x0,.Lg\w\()_retB_\k
.endm
.macro gE
L 19,20,0
L 23,24,64
L 21,22,16
L 25,26,80
.endm
.macro gD
gO
L 23,24,32
L 29,30,96
.endm
.macro ZV
gO
.endm
.macro Q5
L 19,20,0
L 27,28,64
L 21,22,16
L 29,30,80
.endm
.macro _w
L 23,24,32
L 25,26,48
.endm
.macro Zi
Zv
S 23,24,32
S 25,26,48
.endm
.macro Zj
Zv
S 23,24,32
.endm
.macro gp
S 25,26,64
S 27,28,80
S 29,30,96
.endm
.macro Qr a,b,c,d
mul \a,\c,\d
umulh \b,\c,\d
.endm
.macro gw a,b
mul x6,\a,x0
umulh x7,\a,x0
mul x8,\b,x1
umulh x9,\b,x1
Q9 10,6,8
sbc x4,x7,x9
mul x6,\b,x3
umulh x7,\b,x3
mul x8,\a,x2
umulh x9,\a,x2
subs \b,x6,x8
sbc x5,x7,x9
mov \a,x10
.endm
.macro M a,b
mul x6,\a,x0
umulh x7,\a,x0
mul x8,\b,x1
umulh x9,\b,x1
Q9 6,6,8
sbc x7,x7,x9
Qa 10,6,4
asr x12,x4,#63
adc x4,x7,x12
mul x6,\b,x3
umulh x7,\b,x3
mul x8,\a,x2
umulh x9,\a,x2
Q9 6,6,8
sbc x7,x7,x9
adds \b,x6,x5
asr x12,x5,#63
adc x5,x7,x12
mov \a,x10
.endm
.macro gL a,b
madd x6,\a,x0,x4
msub x10,\b,x1,x6
madd x6,\b,x3,x5
msub \b,\a,x2,x6
mov \a,x10
.endm
.macro T
udiv x4,x0,x1
msub x0,x4,x1,x0
madd x2,x4,x3,x2
C 0,5
b.lo .LP
udiv x4,x1,x0
msub x1,x4,x0,x1
madd x3,x4,x2,x3
C 1,5
b.lo .LE
.endm
.macro E a,b,c,d
mul \a,\b,\c
adcs \d,\d,\a
.endm
.macro F a,b,c,d
umulh \a,\b,\c
adcs \d,\d,\a
.endm
.macro Q2 a,b,c,d,e,f,g,h
mul x15,\a,x3
mul x13,x15,x19
adds xzr,\a,x13
E x13,x15,x20,\b
E x13,x15,x21,\c
E x13,x15,x22,\d
adcs \e,\e,\f
adc \g,xzr,xzr
umulh x13,x15,x19
adds \b,\b,x13
F x13,x15,x20,\c
F x13,x15,x21,\d
F x13,x15,x22,\e
ZZ 16,\h
.endm
.macro ZO a,b,c,d,e,f,g,h,i,j
mul x26,\a,x3
mul x17,x26,x19
adds xzr,\a,x17
E x17,x26,x20,\b
E x17,x26,x21,\c
E x17,x26,x22,\d
E x17,x26,x23,\e
E x17,x26,x24,\f
adcs \g,\g,\h
adc \i,xzr,xzr
umulh x17,x26,x19
adds \b,\b,x17
F x17,x26,x20,\c
F x17,x26,x21,\d
F x17,x26,x22,\e
F x17,x26,x23,\f
F x17,x26,x24,\g
ZZ 27,\j
.endm
.macro ZC a,b,c,d,e,f,g,h,i,j,k,l
mul x0,\a,x3
mul x1,x0,x19
adds xzr,\a,x1
E x1,x0,x20,\b
E x1,x0,x21,\c
E x1,x0,x22,\d
E x1,x0,x23,\e
E x1,x0,x24,\f
E x1,x0,x25,\g
E x1,x0,x26,\h
adcs \i,\i,\j
adc \k,xzr,xzr
umulh x1,x0,x19
adds \b,\b,x1
F x1,x0,x20,\c
F x1,x0,x21,\d
F x1,x0,x22,\e
F x1,x0,x23,\f
F x1,x0,x24,\g
F x1,x0,x25,\h
F x1,x0,x26,\i
ZZ 2,\l
.endm
.macro u a,b,c,d,e
mul \b,\a,\a
adcs \d,\d,\b
umulh \c,\a,\a
adcs \e,\e,\c
.endm
.macro Qm a,b
lsr \a,\a,x5
lsl x10,\b,x8
orr \a,\a,x10
.endm
.macro ZG a
ZI x\a,x20,x21,x22
.endm
.macro N a,b,c
E x0,x\a,x\b,x\c
.endm
.macro O a,b,c
F x1,x\a,x\b,x\c
.endm
.macro W a
gw x19,x\a
.endm
.macro MI a,b,c
gu x\a,x19,x\b,x\c
.endm
.macro P a,b,c
Qh \a,\b,A,x0,\c
.endm
.macro Q a,b,c
Qh \a,\b,B,x1,\c
.endm
.macro Qq a
M x20,x\a
.endm
.macro Zr
ZI x27,x28,x29,x30
.endm
.macro gI
Qr x13,x5,x6,x5
Qa 13,13,9
ZZ 9,5
Z 5,0,3
.endm
.macro Z2 a,b,c
negs \a,\a
Z6 \b,\c
.endm
.macro _s
Qm x4,x6
Qm x6,x7
.endm
.globl _w20_strip2_asm
_w20_strip2_asm:
.Ld:
ldr x4,[x1,#0]
Y 4,.Ly
rbit x5,x4
clz x5,x5
Qe 5,.LY
MN 9
.LAe:
ldp x6,x7,[x1],#16
stp x6,x7,[x0],#16
p 9,9,2
C 9,2
b.lo .LAe
ZK
.LY:
neg x8,x5
a 2,8
b.eq .LAh
a 2,6
b.eq .LAg
a 2,4
b.ne .Ly
G 4,6,1,0,7,9,16
_s
Qm x7,x9
lsr x9,x9,x5
Zw
ZK
.LAg:
G 4,6,1,0,7,9,16
s 11,12,1,32
gQ
lsr x12,x12,x5
Zw
k 11,12,0,32
ZK
.LAh:
G 4,6,1,0,7,9,16
G 11,12,1,32,13,14,48
gQ
Qm x12,x13
Qm x13,x14
lsr x14,x14,x5
Zw
k 11,12,0,32
k 13,14,0,48
ZK
.Ly:
MN 3
.LAY:
C 3,2
b.hs .LAZ
Z 4,1,3
Qe 4,.LAI
p 3,3,1
b .LAY
.LAZ:
MN 4
.LAJ:
C 4,2
b.hs .LAb
str xzr,[x0,x4,lsl #3]
p 4,4,1
b .LAJ
.LAb:
MN 0
ret
.LAI:
rbit x5,x4
clz x5,x5
R 6,2,3
J 7,1,3,3
Y 5,.LAk
neg x8,x5
MN 9
sub x10,x6,#1
.LAi:
C 9,10
b.hs .LAG
Z 11,7,9
p 12,9,1
Z 13,7,12
lsr x11,x11,x5
lsl x13,x13,x8
orr x11,x11,x13
ZP 11,0,9
A 9,12
b .LAi
.LAG:
Z 11,7,10
lsr x11,x11,x5
ZP 11,0,10
b .LAa
.LAk:
MN 9
.LAf:
C 9,6
b.hs .LAa
Z 11,7,9
ZP 11,0,9
p 9,9,1
b .LAf
.LAa:
A 9,6
.LAj:
C 9,2
b.hs .LAl
str xzr,[x0,x9,lsl #3]
p 9,9,1
b .LAj
.LAl:
ZK
.globl _w20_mont_sqr4_asm
_w20_mont_sqr4_asm:
.L2:
Z8 32
Zx
G 19,20,1,0,21,22,16
Qr x5,x14,x19,x20
MI 6,21,14
MI 7,22,14
A 8,14
ML 12,20,21,7
E x12,x20,x22,x8
z 9
MJ 13,20,21,8
F x13,x20,x22,x9
ML 12,21,22,9
z 10
MJ 13,21,22,10
U 11,10,63
Qj 10,9,8,7
WL 7,7,6
WL 6,6,5
Q7 5,5,1
Qr x4,x13,x19,x19
Qa 5,5,13
u x20,x12,x13,x6,x7
u x21,x12,x13,x8,x9
v 12,22,22
adcs x10,x10,x12
Qb 13,22,22
adc x11,x11,x13
G 19,20,2,0,21,22,16
Q2 x4,x5,x6,x7,x8,xzr,x16,16
Q2 x5,x6,x7,x8,x9,x16,x17,17
Q2 x6,x7,x8,x9,x10,x16,x17,17
Q2 x7,x8,x9,x10,x11,x16,x17,17
k 8,9,0,0
Qt 10,11
WC
q sp,#32
ret
.globl _w20_mont_sqr6_asm
_w20_mont_sqr6_asm:
.L1:
Z8 80
Zx
_w
Qu
G 19,20,1,0,21,22,16
s 23,24,1,32
Qr x5,x25,x19,x20
MI 6,21,25
MI 7,22,25
MI 8,23,25
MI 9,24,25
A 10,25
ML 16,20,21,7
E x16,x20,x22,x8
E x16,x20,x23,x9
E x16,x20,x24,x10
z 11
MJ 17,20,21,8
F x17,x20,x22,x9
F x17,x20,x23,x10
F x17,x20,x24,x11
ML 16,21,22,9
E x16,x21,x23,x10
E x16,x21,x24,x11
z 12
MJ 17,21,22,10
F x17,x21,x23,x11
F x17,x21,x24,x12
ML 16,22,23,11
E x16,x22,x24,x12
z 13
MJ 17,22,23,12
F x17,x22,x24,x13
ML 16,23,24,13
z 14
MJ 17,23,24,14
U 15,14,63
Qj 14,13,12,11
Qj 11,10,9,8
Qj 8,7,6,5
Q7 5,5,1
Qr x4,x17,x19,x19
Qa 5,5,17
u x20,x16,x17,x6,x7
u x21,x16,x17,x8,x9
u x22,x16,x17,x10,x11
u x23,x16,x17,x12,x13
v 16,24,24
adcs x14,x14,x16
Qb 17,24,24
adc x15,x15,x17
G 19,20,2,0,21,22,16
s 23,24,2,32
ZO x4,x5,x6,x7,x8,x9,x10,xzr,x27,27
ZO x5,x6,x7,x8,x9,x10,x11,x27,x28,28
ZO x6,x7,x8,x9,x10,x11,x12,x27,x28,28
ZO x7,x8,x9,x10,x11,x12,x13,x27,x28,28
ZO x8,x9,x10,x11,x12,x13,x14,x27,x28,28
ZO x9,x10,x11,x12,x13,x14,x15,x27,x28,28
Q9 1,10,19
sbcs x16,x11,x20
sbcs x17,x12,x21
sbcs x25,x13,x22
sbcs x26,x14,x23
sbcs x28,x15,x24
sbcs xzr,x27,xzr
Z9 10,1,10
Z9 11,16,11
Z9 12,17,12
Z9 13,25,13
Z9 14,26,14
Z9 15,28,15
k 10,11,0,0
Qt 12,13
k 14,15,0,32
Zi
ZF 27
q sp,#80
ret
.globl _w20_mont_sqr8_asm
_w20_mont_sqr8_asm:
.L0:
Z8 96
Zx
_w
Qu
i 29,30,80
A 29,0
A 30,2
G 19,20,1,0,21,22,16
G 23,24,1,32,25,26,48
Qr x5,x2,x19,x20
MI 6,21,2
MI 7,22,2
MI 8,23,2
MI 9,24,2
MI 10,25,2
MI 11,26,2
A 12,2
ML 0,20,21,7
N 20,22,8
N 20,23,9
N 20,24,10
N 20,25,11
N 20,26,12
z 13
MJ 1,20,21,8
O 20,22,9
O 20,23,10
O 20,24,11
O 20,25,12
O 20,26,13
ML 0,21,22,9
N 21,23,10
N 21,24,11
N 21,25,12
N 21,26,13
z 14
MJ 1,21,22,10
O 21,23,11
O 21,24,12
O 21,25,13
O 21,26,14
ML 0,22,23,11
N 22,24,12
N 22,25,13
N 22,26,14
z 15
MJ 1,22,23,12
O 22,24,13
O 22,25,14
O 22,26,15
ML 0,23,24,13
N 23,25,14
N 23,26,15
z 16
MJ 1,23,24,14
O 23,25,15
O 23,26,16
ML 0,24,25,15
N 24,26,16
z 17
MJ 1,24,25,16
O 24,26,17
ML 0,25,26,17
z 27
MJ 1,25,26,27
U 28,27,63
Qj 27,17,16,15
Qj 15,14,13,12
Qj 12,11,10,9
Qj 9,8,7,6
WL 6,6,5
Q7 5,5,1
Qr x4,x1,x19,x19
Qa 5,5,1
u x20,x0,x1,x6,x7
u x21,x0,x1,x8,x9
u x22,x0,x1,x10,x11
u x23,x0,x1,x12,x13
u x24,x0,x1,x14,x15
u x25,x0,x1,x16,x17
v 0,26,26
adcs x27,x27,x0
Qb 1,26,26
adc x28,x28,x1
G 19,20,30,0,21,22,16
G 23,24,30,32,25,26,48
ZC x4,x5,x6,x7,x8,x9,x10,x11,x12,xzr,x2,2
ZC x5,x6,x7,x8,x9,x10,x11,x12,x13,x2,x4,4
ZC x6,x7,x8,x9,x10,x11,x12,x13,x14,x2,x4,4
ZC x7,x8,x9,x10,x11,x12,x13,x14,x15,x2,x4,4
ZC x8,x9,x10,x11,x12,x13,x14,x15,x16,x2,x4,4
ZC x9,x10,x11,x12,x13,x14,x15,x16,x17,x2,x4,4
ZC x10,x11,x12,x13,x14,x15,x16,x17,x27,x2,x4,4
ZC x11,x12,x13,x14,x15,x16,x17,x27,x28,x2,x4,4
k 12,13,29,0
k 14,15,29,16
k 16,17,29,32
k 27,28,29,48
Zi
ZL
q sp,#96
ret
.LH:
gU
.LV:
T
T
T
T
b .LV
.LP:
MN 4
br x12
.LE:
n 4,1
br x12
.LB:
gU
udiv x4,x1,x0
x 1,4,0,1
MM 3,4,2,3
C 1,5
b.lo .LE
b .LV
.LG:
sub x5,x2,#1
.Lh:
Z 6,1,5
Qe 6,.Lj
Y 5,.Lc
sub x5,x5,#1
b .Lh
.Lc:
MN 0
br x12
.Lj:
clz x8,x6
p 9,5,1
Q7 7,9,6
R 7,7,8
R 9,3,7
sub x3,x9,#32
Y 8,.Ll
lsl x7,x6,x8
Y 5,.L7
sub x10,x5,#1
Z 11,1,10
neg x10,x8
lsr x11,x11,x10
orr x7,x7,x11
b .L7
.Ll:
A 7,6
.L7:
U 7,7,32
p 7,7,1
udiv x6,x4,x7
U 7,3,6
and x8,x3,#63
MN 9
MN 10
Y 8,.Lb
MN 4
neg x11,x8
.Le:
gV
Z 13,1,10
lsl x5,x13,x8
lsr x4,x4,x11
orr x5,x5,x4
A 4,13
gI
gH
b .Le
.Lb:
gV
Z 5,1,10
gI
gH
b .Lb
.Lf:
n 0,1
br x12
.globl _w20_gcd4_lehmer_asm
_w20_gcd4_lehmer_asm:
.L3:
.macro K
sub sp,sp,#240
i 19,20,144
i 21,22,160
i 23,24,176
i 25,26,192
i 27,28,208
i 29,30,224
m 0,128
s 19,20,1,0
s 21,22,1,16
.endm
K
G 23,24,2,0,25,26,16
Zb 4,4,x22,x26,x21,x25,.Lg4_k3
W 23
Qq 24
M x21,x25
gL x22,x26
MQ 4,4,x19,x20,x21,x22,x23,x24,x25,x26
P 4,4,256
gE
Zd 4,4
WC
b .Lg4_k4
Q 4,4,256
gE
Zc 4,4
go
b .Lg4_k4
Qo 4,A,x19,x20,x21,x22
Qo 4,B,x23,x24,x25,x26
Zb 4,3,x21,x25,x20,x24,.Lg4_k2
W 23
Qq 24
V x21,x25,11,.LAL,21,0,.Lg4_k3
Z2 x19,x20,x21
b .Lg4_k3
.LAL:
a 25,0
I .Lg4_k3
Z2 x23,x24,x25
b .Lg4_k3
P 4,3,192
.macro ZU
Q3 0
i 23,24,64
.endm
ZU
m 21,16
m 25,80
Zd 4,3
Wr
o 21,16
b .Lg4_k3
Q 4,3,192
ZU
m 21,16
m 25,80
Zc 4,3
l 23,24,64
o 25,80
b .Lg4_k3
.Lg4_retA_3:
.macro D
o 0,128
k 19,20,0,0
.endm
.macro Zn
D
Q1 21,0,16
.endm
.macro Wm
D
Qt 21,22
.endm
Zn
ZW
.Lg4_retB_3:
o 0,128
k 23,24,0,0
Q1 25,0,16
ZW
Zb 4,2,x20,x24,x19,x23,.LAm
W 23
V x20,x24,11,.LAK,20,0,.Lg4_k2
WN x19,x20
b .Lg4_k2
.LAK:
a 24,0
I .Lg4_k2
WN x23,x24
b .Lg4_k2
P 4,2,128
ZU
Zd 4,2
Wr
b .Lg4_k2
Q 4,2,128
ZU
Zc 4,2
l 23,24,64
b .Lg4_k2
.Lg4_retA_2:
D
Ze 0,16
ZW
.Lg4_retB_2:
o 0,128
k 23,24,0,0
Ze 0,16
ZW
.LAm:
A 1,19
A 2,23
Y 1,.LI
Y 2,.LAB
.LAA:
Zl
Y 1,.LI
Zm
Qe 2,.LAA
.LAB:
A 2,1
.LI:
Zk
Ze 0,16
.LR:
.macro h
l 19,20,144
l 21,22,160
l 23,24,176
l 25,26,192
l 27,28,208
l 29,30,224
add sp,sp,#240
ret
.endm
h
.globl _w20_gcd6_lehmer_asm
_w20_gcd6_lehmer_asm:
.L4:
K
s 23,24,1,32
G 25,26,2,0,27,28,16
s 29,30,2,32
Zb 6,6,x24,x30,x23,x29,.Lg6_k5
.macro Zh
W 25
Qq 26
M x21,x27
.endm
Zh
M x22,x28
M x23,x29
V x24,x30,11,.LAQ,24,0,.Lg6_k6
.macro ZT
ZG 19
Z6 x23,x24
.endm
ZT
b .Lg6_k6
.LAQ:
a 30,0
I .Lg6_k6
ZI x25,x26,x27,x28
Z6 x29,x30
b .Lg6_k6
P 6,6,384
gD
Zd 6,6
Zj
b .Lg6_k6
Q 6,6,384
gD
Zc 6,6
gp
b .Lg6_k6
Ql 6,A,x19,x20,x21,x22,x23,x24
Ql 6,B,x25,x26,x27,x28,x29,x30
Zb 6,5,x23,x29,x22,x28,.Lg6_k4
Zh
M x22,x28
V x23,x29,11,.LAP,23,0,.Lg6_k5
ZG 19
Z7 x23,.Lg6_k5
.LAP:
a 29,0
I .Lg6_k5
ZI x25,x26,x27,x28
Z7 x29,.Lg6_k5
P 6,5,320
ZV
m 23,32
m 29,96
Zd 6,5
WC
o 23,32
b .Lg6_k5
Q 6,5,320
ZV
m 23,32
m 29,96
Zc 6,5
ZE
l 27,28,80
o 29,96
b .Lg6_k5
.Lg6_retA_5:
Wm
Q1 23,0,32
Qk
.Lg6_retB_5:
.macro ZX
o 0,128
k 25,26,0,0
.endm
ZX
Qt 27,28
Q1 29,0,32
Qk
Zb 6,4,x22,x28,x21,x27,.Lg6_k3
Zh
V x22,x28,11,.LAO,22,0,.Lg6_k4
ZG 19
b .Lg6_k4
.LAO:
a 28,0
I .Lg6_k4
ZI x25,x26,x27,x28
b .Lg6_k4
P 6,4,256
ZV
Zd 6,4
WC
b .Lg6_k4
Q 6,4,256
ZV
Zc 6,4
ZE
l 27,28,80
b .Lg6_k4
.Lg6_retA_4:
Wm
Qg
Qk
.Lg6_retB_4:
ZX
Qt 27,28
Qg
Qk
Zb 6,3,x21,x27,x20,x26,.Lg6_k2
W 25
Qq 26
V x21,x27,11,.LAN,21,0,.Lg6_k3
Z2 x19,x20,x21
b .Lg6_k3
.LAN:
a 27,0
I .Lg6_k3
Z2 x25,x26,x27
b .Lg6_k3
P 6,3,192
gX
Zd 6,3
Wr
o 21,16
b .Lg6_k3
Q 6,3,192
gX
Zc 6,3
ZE
o 27,80
b .Lg6_k3
.Lg6_retA_3:
Zn
Qg
Qk
.Lg6_retB_3:
ZX
Q1 27,0,16
Qg
Qk
Zb 6,2,x20,x26,x19,x25,.LAn
W 25
V x20,x26,11,.LAM,20,0,.Lg6_k2
WN x19,x20
b .Lg6_k2
.LAM:
a 26,0
I .Lg6_k2
WN x25,x26
b .Lg6_k2
P 6,2,128
Q3 0
Z_
Zd 6,2
Wr
b .Lg6_k2
Q 6,2,128
Q3 0
Z_
Zc 6,2
ZE
b .Lg6_k2
.Lg6_retA_2:
D
.macro ZB
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
.endm
ZB
Qk
.Lg6_retB_2:
ZX
ZB
Qk
.LAn:
A 1,19
A 2,25
Y 1,.LJ
Y 2,.LAD
.LAC:
Zl
Y 1,.LJ
Zm
Qe 2,.LAC
.LAD:
A 2,1
.LJ:
Zk
ZB
.LT:
h
.globl _w20_gcd8_lehmer_asm
_w20_gcd8_lehmer_asm:
.L5:
K
G 23,24,1,32,25,26,48
G 27,28,2,0,29,30,16
G 14,15,2,32,16,17,48
Zb 8,8,x26,x17,x25,x16,.Lg8_k7
W 27
.macro Zg
M x20,x28
M x21,x29
M x22,x30
M x23,x14
.endm
Zg
M x24,x15
M x25,x16
V x26,x17,11,.LAX,26,0,.Lg8_k8
ZT
Z6 x25,x26
b .Lg8_k8
.LAX:
a 17,0
I .Lg8_k8
Zy
Z6 x16,x17
b .Lg8_k8
P 8,8,512
Q5
.macro ZH
i 23,24,32
i 14,15,96
.endm
gS
Zd 8,8
Zi
b .Lg8_k8
Q 8,8,512
Q5
gS
Zc 8,8
gq
b .Lg8_k8
MO 8
MP 8
Zb 8,7,x25,x16,x24,x15,.Lg8_k6
W 27
Zg
M x24,x15
V x25,x16,11,.LAW,25,0,.Lg8_k7
ZT
Z7 x25,.Lg8_k7
.LAW:
a 16,0
I .Lg8_k7
Zy
Z7 x16,.Lg8_k7
P 8,7,448
Q5
ZH
m 25,48
m 16,112
Zd 8,7
Zj
o 25,48
b .Lg8_k7
Q 8,7,448
Q5
ZH
m 25,48
m 16,112
Zc 8,7
ZL
l 14,15,96
o 16,112
b .Lg8_k7
.Lg8_retA_7:
Wm
k 23,24,0,32
Q1 25,0,48
b .LA
.Lg8_retB_7:
.macro ZQ
o 0,128
k 27,28,0,0
k 29,30,0,16
.endm
ZQ
k 14,15,0,32
Q1 16,0,48
b .LA
Zb 8,6,x24,x15,x23,x14,.Lg8_k5
W 27
Zg
V x24,x15,11,.LAV,24,0,.Lg8_k6
ZT
b .Lg8_k6
.LAV:
a 15,0
I .Lg8_k6
Zy
b .Lg8_k6
P 8,6,384
Q5
ZH
Zd 8,6
Zj
b .Lg8_k6
Q 8,6,384
Q5
ZH
Zc 8,6
ZL
l 14,15,96
b .Lg8_k6
.Lg8_retA_6:
Wm
k 23,24,0,32
.macro Q8
stp xzr,xzr,[x0,#48]
b .LA
.endm
Q8
.Lg8_retB_6:
ZQ
k 14,15,0,32
Q8
Zb 8,5,x23,x14,x22,x30,.Lg8_k4
W 27
Qq 28
M x21,x29
M x22,x30
V x23,x14,11,.LAU,23,0,.Lg8_k5
ZG 19
Z7 x23,.Lg8_k5
.LAU:
a 14,0
I .Lg8_k5
Zr
Z7 x14,.Lg8_k5
P 8,5,320
Q5
m 23,32
m 14,96
Zd 8,5
WC
o 23,32
b .Lg8_k5
Q 8,5,320
Q5
m 23,32
m 14,96
Zc 8,5
ZL
o 14,96
b .Lg8_k5
.Lg8_retA_5:
Wm
Q1 23,0,32
Q8
.Lg8_retB_5:
ZQ
Q1 14,0,32
Q8
Zb 8,4,x22,x30,x21,x29,.Lg8_k3
W 27
Qq 28
M x21,x29
V x22,x30,11,.LAT,22,0,.Lg8_k4
ZG 19
b .Lg8_k4
.LAT:
a 30,0
I .Lg8_k4
Zr
b .Lg8_k4
P 8,4,256
Q5
Zd 8,4
WC
b .Lg8_k4
Q 8,4,256
Q5
Zc 8,4
ZL
b .Lg8_k4
.Lg8_retA_4:
Wm
Qg
Q8
.Lg8_retB_4:
ZQ
Qg
Q8
Zb 8,3,x21,x29,x20,x28,.Lg8_k2
W 27
Qq 28
V x21,x29,11,.LAS,21,0,.Lg8_k3
Z2 x19,x20,x21
b .Lg8_k3
.LAS:
a 29,0
I .Lg8_k3
Z2 x27,x28,x29
b .Lg8_k3
P 8,3,192
gW
Zd 8,3
Wr
o 21,16
b .Lg8_k3
Q 8,3,192
gW
Zc 8,3
ZF 27
o 29,80
b .Lg8_k3
.Lg8_retA_3:
Zn
Qg
Q8
.Lg8_retB_3:
o 0,128
k 27,28,0,0
Q1 29,0,16
Qg
Q8
Zb 8,2,x20,x28,x19,x27,.LAo
W 27
V x20,x28,11,.LAR,20,0,.Lg8_k2
WN x19,x20
b .Lg8_k2
.LAR:
a 28,0
I .Lg8_k2
WN x27,x28
b .Lg8_k2
P 8,2,128
Q3 0
Qu
Zd 8,2
Wr
b .Lg8_k2
Q 8,2,128
Q3 0
Qu
Zc 8,2
ZF 27
b .Lg8_k2
.Lg8_retA_2:
D
ZB
Q8
.Lg8_retB_2:
o 0,128
k 27,28,0,0
ZB
Q8
.LAo:
A 1,19
A 2,27
Y 1,.LN
Y 2,.LAF
.LAE:
Zl
Y 1,.LN
Zm
Qe 2,.LAE
.LAF:
A 2,1
.LN:
Zk
ZB
Ze 0,48
.LA:
h
.globl _w20_srt_leaf_198_asm
_w20_srt_leaf_198_asm:
.L8:
.macro Zf
sub sp,sp,#176
i 19,20,128
i 21,22,144
i 29,30,160
A 19,0
A 20,1
ldr x4,[x1,#0]
A 5,4
n 6,2
x 7,4,5,6
.endm
Zf
.macro g
v 5,5,7
x 7,4,5,6
v 5,5,7
x 7,4,5,6
v 5,5,7
x 7,4,5,6
v 5,5,7
x 7,4,5,6
v 5,5,7
neg x21,x5
.endm
g
.macro Zo
mov x0,sp
A 1,2
Za
.endm
Zo
bl .L2
ZY
Za
bl .L2
Zu
bl .L3
.macro Zp
l 19,20,128
l 21,22,144
l 29,30,160
add sp,sp,#176
ret
.endm
Zp
.globl _w20_srt_leaf_383_asm
_w20_srt_leaf_383_asm:
.L9:
Zf
g
Zo
bl .L1
ZY
Za
bl .L1
.macro gY
q x0,#0
q x1,#64
A 2,20
A 3,21
bl .L1
ZY
A 2,20
A 3,21
bl .L1
.endm
gY
gY
Zu
bl .L4
Zp
.globl _w20_srt_leaf_472_asm
_w20_srt_leaf_472_asm:
.La:
Zf
g
Zo
bl .L0
ZY
Za
bl .L0
.macro j
add x0,sp,#0
add x1,sp,#64
A 2,20
A 3,21
bl .L0
add x0,sp,#64
add x1,sp,#0
A 2,20
A 3,21
bl .L0
.endm
j
j
Zu
bl .L5
Zp
Zt _w27_o4_strip_dispatch_asm
r 9,0,1
r 10,0,2
tbnz x9,#63,.L0c
Qb 11,9,3
Qb 16,10,3
C 11,16
b.ne .L0d
C 11,7
b.hi .L9B
ldr x1,[x6,x11,lsl #3]
stp x8,x5,[x1],#16
str x1,[x6,x11,lsl #3]
ret
.L0c:
tbnz x10,#63,.L9B
n 11,0
Qb 16,10,3
gR
.macro Zz
asr x9,x9,#3
asr x10,x10,#3
sub x10,x10,x9
add x10,x10,#1
lsr x4,x4,#3
.endm
Zz
neg x15,x9
R 17,4,9
b .L9P
.L0d:
gR
C 11,16
b.hi .L9B
Zz
n 15,0
H 17,11,1
v 17,17,4
R 17,17,9
.L9P:
C 17,10
csel x14,x10,x17,hi
ldrh w1,[x12,x15,lsl #1]
R 0,14,15
sub x0,x0,#1
r 1,13,1
J 0,1,0,48
ldr x1,[x6,x11,lsl #3]
stp x0,x5,[x1],#16
str x1,[x6,x11,lsl #3]
A 15,14
r 17,17,4
H 11,11,1
C 11,16
b.ls .L9P
.L9B:
ret
SYM_END _w27_o4_strip_dispatch_asm
.macro W27_D0_LSE a
add x8,x24,\a
staddb w23,[x8]
.endm
.macro W27_D0_V80 a
add x8,x24,\a
gP
.endm
.macro W27_DS_LSE a
add x8,x8,\a
staddb w23,[x8]
.endm
.macro W27_DS_V80 a
add x8,x8,\a
gP
.endm
.macro W27_LD_LS64
ld64b x0,[x9]
H 9,9,64
.endm
.macro W27_LD_NOLS64
s 0,1,9,0
Zs
H 9,9,64
.endm
.macro Qp dm,ds,r
\dm x\r
\ds x16
\ds x15
\ds x16
.endm
.macro gK dm,ds
Qp \dm,\ds,1
Qp \dm,\ds,2
Qp \dm,\ds,3
Qp \dm,\ds,4
Qp \dm,\ds,5
Qp \dm,\ds,6
Qp \dm,\ds,7
.endm
.macro W27_DIRECT_SLAB nm,ldm,d0m,dsm
.p2align 4
Zt \nm
cbz x1,.L_\nm\()_z
stp x29,x30,[sp,#-96]!
gN
A 20,0
A 28,1
A 27,2
mov w23,w3
A 15,4
Q7 16,15,1
adr x29,.L_\nm\()_ret
b .L_\nm\()_pkt
.p2align 4
.L_\nm\()_ret:
ZN x25
b.ge .L_\nm\()_da
.L_\nm\()_pkt:
ZN x28
b.lt .L_\nm\()_done
ldp x10,x24,[x20],#16
U 25,10,48
ubfx x10,x10,#0,#48
J 9,27,10,6
.L_\nm\()_da:
\ldm
br x0
.L_\nm\()_done:
gT
ldp x29,x30,[sp],#96
.L_\nm\()_z:
ret
W27_TL \nm,\ldm,\d0m
.p2align 4
.L_\nm\()_r6d:
gK \d0m,\dsm
\ldm
br x0
.p2align 4
.L_\nm\()_r6e:
gK \d0m,\dsm
br x29
SYM_END \nm
.endm
.macro W27_TL nm,ldm,dm
.p2align 4
.L_\nm\()_t7d:
\dm x1
\dm x2
\dm x3
\dm x4
\dm x5
\dm x6
\dm x7
\ldm
br x0
.p2align 4
.L_\nm\()_t7e:
\dm x7
.L_\nm\()_t6e:
\dm x6
.L_\nm\()_t5e:
\dm x5
.L_\nm\()_t4e:
\dm x4
.L_\nm\()_t3e:
\dm x3
.L_\nm\()_t2e:
\dm x2
.L_\nm\()_t1e:
\dm x1
br x29
.endm
W27_DIRECT_SLAB _w27_slab_direct_t7_ls64_asm,W27_LD_LS64,W27_D0_LSE,W27_DS_LSE
W27_DIRECT_SLAB _w27_slab_direct_t7_nols64_asm,W27_LD_NOLS64,W27_D0_LSE,W27_DS_LSE
W27_DIRECT_SLAB _w27_slab_direct_t7_v80_asm,W27_LD_NOLS64,W27_D0_V80,W27_DS_V80
Zt _w29_o4_fastpush_asm
ldr x1,[x6]
stp x8,x5,[x1],#16
str x1,[x6]
ret
SYM_END _w29_o4_fastpush_asm
.macro gJ
U 3,16,32
ZD 3,3,11,62
ZD 3,3,10,61
ZD 3,3,28,61
Z 9,23,3
LD64_0 x9
br x0
.endm
.macro Qd o
l 2,4,\o
r 24,24,2
r 25,25,4
gJ
.endm
.macro Qc a,b
s 4,5,0,\a
i 4,5,\b
.endm
.p2align 4
Zt w22_dl3_fast_w9
Y 2,.L3r
Z8 320
i 29,30,0
gN
i 1,2,96
m 0,112
Qc 64,192
Qc 80,208
Qc 96,224
Qc 112,240
Qc 128,256
Qc 144,272
Qc 160,288
Qc 176,304
ldr x23,[x0,#192]
s 22,30,0,16
and x17,x22,#0xffffffff00000000
and x20,x30,#0xffffffff00000000
n 21,8
n 12,16
n 13,24
n 19,32
n 26,40
n 27,48
adr x29,.L3m
b .L3p
.L3u:
l 1,2,96
ZN x2
b.eq .L3t
p 1,1,88
i 1,2,96
.L3p:
W22_PO .L3u,W22_W1,9,W22_W2
gJ
.p2align 4
.L3m:
Q9 16,16,14
b.lt .L3u
r 14,14,15
ZM 28,28,28,32
b.cs .L31
ZM 10,10,10,32
b.cs .L32
ZM 11,11,11,32
b.cs .L33
Qd 192
.L33:
Qd 208
.L32:
ZM 11,11,30,32
b.cs .L34
Qd 224
.L34:
Qd 240
.L31:
ZM 10,10,22,32
b.cs .L35
Qa 11,11,17
b.cs .L36
Qd 256
.L36:
Qd 272
.L35:
Qa 11,11,20
b.cs .L37
Qd 288
.L37:
Qd 304
.L3t:
gT
l 29,30,0
add sp,sp,#320
.L3r:
ret
SYM_END w22_dl3_fast_w9
.macro Q4 nm,ldm,dm
.p2align 4
Zt \nm
Y 1,.L_\nm\()_z
stp x29,x30,[sp,#-64]!
i 19,20,16
i 23,24,32
i 27,28,48
A 20,0
A 28,1
A 27,2
mov w23,w3
adr x29,.L_\nm\()_ret
.p2align 4
.L_\nm\()_ret:
subs x28,x28,#1
b.lt .L_\nm\()_done
ldp x10,x24,[x20],#16
J 9,27,10,6
\ldm
br x0
.L_\nm\()_done:
l 27,28,48
l 23,24,32
l 19,20,16
ldp x29,x30,[sp],#64
.L_\nm\()_z:
ret
W27_TL \nm,\ldm,\dm
SYM_END \nm
.endm
Q4 _w42_slab_npk1_off_ls64_asm,W27_LD_LS64,W27_D0_LSE
Q4 _w42_slab_npk1_off_nols64_asm,W27_LD_NOLS64,W27_D0_LSE
Q4 _w42_slab_npk1_off_v80_asm,W27_LD_NOLS64,W27_D0_V80
Zt _w42_o4_inline_push_asm
stp x8,x5,[x1],#16
ret
SYM_END _w42_o4_inline_push_asm
.macro L0L
ld64b x0,[x9]
.endm
.macro L1L
H 9,9,64
ld64b x0,[x9]
.endm
.macro L0N
s 0,1,9,0
Zs
.endm
.macro L1N
ldp x0,x1,[x9,#64]!
Zs
.endm
.macro Zq n,l0
ZN x28
b.lt .L_\n\()_d
ldp x9,x24,[x20],#16
\l0
br x0
.endm
.macro W43H n,l,d,c
.L_\n\()_r7_c\c:
\d x7
.L_\n\()_r6_c\c:
\d x6
.L_\n\()_r5_c\c:
\d x5
.L_\n\()_r4_c\c:
\d x4
.L_\n\()_r3_c\c:
\d x3
.L_\n\()_r2_c\c:
\d x2
.L_\n\()_r1_c\c:
\d x1
.if \c!=16
b .L_\n\()_c\c
.endif
.endm
.macro W43C n,l1,d,c
.L_\n\()_c\c:
\l1
.irp r,0,1,2,3,4,5,6,7
\d x\r
.endr
.endm
.macro W43Q n,l0,l1,d
.p2align 4
Zt \n
Y 1,.L_\n\()_z
stp x29,x30,[sp,#-64]!
i 19,20,16
i 23,24,32
i 27,28,48
A 20,0
A 28,1
A 27,2
mov w23,w3
.p2align 4
.L_\n\()_r:
Zq \n,\l0
.irp c,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
W43H \n,\l1,\d,\c
.endr
.irp c,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1
W43C \n,\l1,\d,\c
.endr
Zq \n,\l0
.L_\n\()_c16h:
.irp c,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
\l1
.irp r,0,1,2,3,4,5,6,7
\d x\r
.endr
.endr
\l1
br x0
.L_\n\()_t7e:
\d x7
.L_\n\()_t6e:
\d x6
.L_\n\()_t5e:
\d x5
.L_\n\()_t4e:
\d x4
.L_\n\()_t3e:
\d x3
.L_\n\()_t2e:
\d x2
.L_\n\()_t1e:
\d x1
Zq \n,\l0
.L_\n\()_d:
l 27,28,48
l 23,24,32
l 19,20,16
ldp x29,x30,[sp],#64
.L_\n\()_z:
ret
SYM_END \n
.endm
W43Q _w43_slab_t8_ls64_asm,L0L,L1L,W27_D0_LSE
W43Q _w43_slab_t8_nols64_asm,L0N,L1N,W27_D0_LSE
W43Q _w43_slab_t8_v80_asm,L0N,L1N,W27_D0_V80
