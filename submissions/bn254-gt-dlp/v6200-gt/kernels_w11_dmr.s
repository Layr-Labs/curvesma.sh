.arch armv8.7-a+ls64
.text
.macro u a,b,c
adcs x\a,x\b,x\c
.endm
.macro ZK a,b,c
sbcs x\a,x\b,x\c
.endm
.macro hY
Q9 4,10,19
ZK 16,11,20
ZK 17,12,21
ZK 25,13,22
ZK 26,14,23
ZK 28,15,24
sbcs xzr,x27,xzr
.endm
.macro hZ
v 5,19,20
v 6,19,21
v 7,19,22
.endm
.macro gS
o 0,128
k 27,28,0,0
.endm
.macro ha
hZ
v 8,19,23
v 9,19,24
.endm
.macro N a,b
Qa \a,19,\b
.endm
.macro hd a,b,c
gX x4,\a,x19,x19
Q3 5,5,\b
Z8 x20,\c,\a,x6,x7
Z8 x21,\c,\a,x8,x9
.endm
.macro Z7 a
S 19,20,\a,0,21,22,16
.endm
.macro gT a,b,c,d
ZN \a
Qb x21,\b,11,\c,21,0,\d
ZQ x19,x20,x21
b \d
.endm
.macro gU a,b,c
Qb x20,\a,11,\b,20,0,\c
gY x19,x20
b \c
.endm
.macro R a,b
a \a,0
ZM \b
.endm
.macro Zh a,b
gW \a,\b,0
gW \a,\b,1
gW \a,\b,2
.endm
.macro hU a,b,c
Q7 5,5,1
hd \a,\b,\c
Z8 x22,\c,\a,x10,x11
Z8 x23,\c,\a,x12,x13
.endm
.macro Zi a,b,c
Qu 24,\a,\b,24
Qu 25,\a,\c,25
.endm
.macro gJ a,b
MM 19,20,0
MM \a,\b,64
MM 21,22,16
.endm
.macro gK
Zq x25,x26,x27,x28
.endm
.macro gL a,b
go 10,10,12,\a
go 10,10,13,\b
.endm
.macro hV a
WLT4_L \a,0
WLT4_L \a,1
WLT4_L \a,2
WLT4_L \a,3
.endm
.macro gM a
S 23,24,\a,32,25,26,48
.endm
.macro ZL a
lsr \a,\a,x5
.endm
.macro gN
S 4,6,1,0,7,9,16
.endm
.macro Z6
o 0,128
.endm
.macro Qc a
p \a,\a,1
.endm
.macro Zj a
m 21,16
m \a,80
.endm
.macro Zk a
m 23,32
m \a,96
.endm
.macro gO a,b
gZ
o 21,16
b \a
Q6 \b,3,192
.endm
.macro Zl
l 27,28,80
.endm
.macro hW a,b
W27_DIRECT_SLAB \a,\b,W27_D0_LSE,W27_DS_LSE
.endm
.macro gP a,b
Zd \a,2
gZ
b \b
Q6 \a,2,128
.endm
.macro gQ a,b
Zd \a,4
ZP
b \b
Q6 \a,4,256
.endm
.macro Zm
b .Lg6_k6
.endm
.macro Zn
b .Lg8_k6
.endm
.macro Zp
b .Lg8_k8
.endm
.macro hX a,b,c,d
O x22,\a
Qb x23,\b,11,\c,23,0,\d
ZR 19
Z9 x23,\d
.endm
.macro gR a,b,c,d,e
R \a,\b
gY \c,\d
b \b
Q \e,2,128
.endm
.macro gV
k 14,15,0,32
.endm
.macro ML a,b,c
stp x\a,xzr,[x\b,#\c]
.endm
.macro ZM a
b.ge \a
.endm
.macro Qu a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro Qs a
sub sp,sp,#\a
.endm
.macro Q9 a,b,c
subs x\a,x\b,x\c
.endm
.macro ZI a,b
stp xzr,xzr,[x\a,#\b]
.endm
.macro q a,b,c
csel x\a,x\b,x\c,hs
.endm
.macro Q7 a,b,c
lsl x\a,x\b,#\c
.endm
.macro go a,b,c,d
orr w\a,w\b,w\c,lsl #\d
.endm
.macro ZG a,b,c,d
adds x\a,x\b,x\c,lsl #\d
.endm
.macro hG
l 23,24,48
l 21,22,32
l 19,20,16
.endm
.macro gD
s 2,3,9,16
s 4,5,9,32
s 6,7,9,48
.endm
.macro hH
i 19,20,16
i 21,22,32
i 23,24,48
i 25,26,64
i 27,28,80
.endm
.macro hI
gJ 25,26
MM 27,28,80
.endm
.macro hJ
ldrb w14,[x8]
add w14,w14,w23
strb w14,[x8]
.endm
.macro gF
P 19,20,0
P 21,22,16
.endm
.macro hK
gr
Qp x7,x9
Qp x9,x11
Qp x11,x12
.endm
.macro gG
k 4,6,0,0
WC 7,9
.endm
.macro ZE
n 0,1
ret
.endm
.macro gH
MN 0
i 21,22,16
.endm
.macro hL
C 16,7
csel x16,x7,x16,hi
.endm
.macro ZF
ZD 27
hz
.endm
.macro hM
Zf
i 25,26,48
i 16,17,112
.endm
.macro gI
gB
Z2 x14,x15
.endm
.macro hN
Zl
l 25,26,64
hG
.endm
.macro hO
n 2,1
movz x3,#1,lsl #32
.endm
.macro hP
r 3,10,7
C 3,2
b.hs .Lf
.endm
.macro hQ
MN 0
WD
Zj 29
.endm
.macro hR
MN 0
Zg
Zj 27
.endm
.macro hS
Z 27
ZN 28
O x21,x29
.endm
.macro hT
Q8
Zf
m 25,48
m 16,112
.endm
.macro Qb a,b,c,d,e,f,g
hF \a,\b
Qf \c,\d
a \e,\f
ZM \g
.endm
.macro Z9 a,b
ngcs \a,\a
b \b
.endm
.macro ZH a
subs \a,\a,#1
.endm
.macro I a,b,c
sub x\a,x\b,x\c
.endm
.macro Q0 a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro G a,b,c
add x\a,x\b,#\c
.endm
.macro M a,b,c
lsr x\a,x\b,#\c
.endm
.macro Qt a,b
adc x\a,x\b,xzr
.endm
.macro t a,p,o
str x\a,[x\p],#\o
.endm
.macro P a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro MM a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro C a,b
cmp x\a,x\b
.endm
.macro w a,p,i
ldrh w\a,[x\p,x\i,lsl #1]
.endm
.macro H a,b,c,s
add x\a,x\b,x\c,lsl #\s
.endm
.macro Y a,l
cbz x\a,\l
.endm
.macro Qf a,l
cbnz x\a,\l
.endm
.macro W a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro ZS a,p,i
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
G \a,\b,\i
.endm
.macro r a,b,c
add x\a,x\b,x\c
.endm
.macro Q3 a,b,c
adds x\a,x\b,x\c
.endm
.macro v a,b,c
mul x\a,x\b,x\c
.endm
.macro Qa a,b,c
umulh x\a,x\b,x\c
.endm
.macro s a,b,p,o
ldp x\a,x\b,[x\p,#\o]
.endm
.macro k a,b,p,o
Q0 \a,\b,\p,\o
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
.macro ZA a,b,c,s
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
.macro Wr a
ld64b x2,[\a]
.endm
.macro MJ a,b
ldadd x21,\a,[\b]
.endm
.macro f
ld64b x0,[x11]
t 16,0,8
G 16,16,1
t 16,1,8
G 16,16,1
t 16,2,8
G 16,16,1
t 16,3,8
G 16,16,1
t 16,4,8
G 16,16,1
t 16,5,8
G 16,16,1
t 16,6,8
G 16,16,1
t 16,7,8
G 16,16,1
st64b x0,[x11]
G 11,11,64
.endm
.macro e
ldp x0,x1,[x11]
t 16,0,8
G 16,16,1
t 16,1,8
G 16,16,1
stp x0,x1,[x11],#16
.endm
.macro c
ldr x14,[x11]
t 16,14,8
t 14,11,8
G 16,16,1
.endm
.macro y a
adc x\a,xzr,xzr
.endm
.macro MN a
i 19,20,\a
.endm
.macro Q5 a,b
add \a,sp,\b
.endm
.macro z a
mov x\a,xzr
.endm
.macro WC a,b
k \a,\b,0,16
.endm
.macro WN a,b,c
ZA \a,\b,\c,63
.endm
.macro Qr a
eor x5,x5,\a
.endm
.macro ZD a
l \a,28,64
.endm
.macro Qj
stp xzr,xzr,[x0,#32]
.endm
.macro Qk a,b,c,d
WN \a,\a,\b
WN \b,\b,\c
WN \c,\c,\d
.endm
.macro Qm
b .LT
.endm
.macro gY a,b
negs \a,\a
ngcs \b,\b
.endm
.macro gz
Qc 2
I 7,7,12
I 4,4,12
r 5,5,21
r 6,6,22
Q9 3,3,20
.endm
.macro U a,b,c,d
Qa \a,\b,\c
Q3 \d,\d,\a
.endm
.macro Zy
Z6
ML 2,0,0
.endm
.macro WD
i 27,28,64
.endm
.macro V a,b,c,d
v \a,\b,\c
Q3 \d,\d,\a
.endm
.macro hA
Q9 5,5,13
ZS 5,0,3
cinc x9,x9,lo
Qc 10
.endm
.macro Zz
udiv x3,x1,x2
x 1,3,2,1
.endm
.macro _q
udiv x3,x2,x1
x 2,3,1,2
.endm
.macro gZ
l 19,20,0
.endm
.macro S a,b,c,d,e,f,g
s \a,\b,\c,\d
s \e,\f,\c,\g
.endm
.macro Z_
b .LR
.endm
.macro Zg
i 25,26,64
.endm
.macro hz
l 29,30,80
.endm
.macro ZB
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
I 10,15,9
C 17,10
csel x10,x17,x10,lo
I 17,17,10
H 11,8,9,3
and x12,x9,#7
Y 12,.LC
n 13,8
I 12,13,12
C 10,12
csel x12,x10,x12,lo
I 10,10,12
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
M 12,10,6
and x10,x10,#63
H 13,11,12,9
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
M 12,10,4
and x10,x10,#15
H 13,11,12,7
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
Qf 17,.LS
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
MN 16
i 21,22,32
i 25,26,48
WD
A 25,0
A 26,1
A 27,2
A 17,3
A 28,3
.L04:
s 2,19,25,8
a 19,0
b.lt .Lw20us
S 3,20,25,24,8,9,40
a 8,0
b.le .Lw20us
Q9 3,19,3
b.lt .L05
.macro gq
s 7,4,25,56
ldr x12,[x25,#80]
S 5,6,25,88,21,22,104
.endm
gq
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
ZH x26
b.ne .L04
I 0,17,28
M 0,0,6
ZD 27
l 25,26,48
l 21,22,32
l 19,20,16
ldp x29,x30,[sp],#80
ret
.LF:
C 3,19
csel x16,x19,x3,gt
Qa 13,16,9
clz x14,x13
lsl x13,x13,x14
ZA 13,14,13,53
W 13,27,13
I 14,7,13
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
gz
r 20,20,8
ZM .LF
b .Lw20us
.L05:
R 20,.Lw20us
gq
.L08:
gz
r 20,20,8
ZM .Lw20um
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
MJ \d,\b
str \c,[\d]
.endm
.macro WE1 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
MJ \d,\b
str \c,[\d]
.endm
.macro WE2 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #1
\a \c,\c,x27,lsl #1
MJ \d,\b
str \c,[\d]
.endm
.macro WE3 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x12
\a \c,\c,x13
MJ \d,\b
str \c,[\d]
.endm
.macro WE4 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
MJ \d,\b
str \c,[\d]
.endm
.macro WE5 a,b,c,d
\a \b,x24,\b
\a \c,x25,\c
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
MJ \d,\b
str \c,[\d]
.endm
.macro WK1 a,b,c,d
\a \b,\b,x26
\a \c,\c,x27
MJ \d,\b
str \c,[\d]
.endm
.macro WK2 a,b,c,d
\a \b,\b,x26,lsl #1
\a \c,\c,x27,lsl #1
MJ \d,\b
str \c,[\d]
.endm
.macro WK3 a,b,c,d
\a \b,\b,x12
\a \c,\c,x13
MJ \d,\b
str \c,[\d]
.endm
.macro WK4 a,b,c,d
\a \b,\b,x26,lsl #2
\a \c,\c,x27,lsl #2
MJ \d,\b
str \c,[\d]
.endm
.macro Zu0 a,b,c,d
\a \b,\b,x12,lsl #1
\a \c,\c,x13,lsl #1
MJ \d,\b
str \c,[\d]
.endm
.macro WTL0_A
Wr x1
br x8
.endm
.macro WTL0_B
LD64_0 x9
br x0
.endm
.macro WTL04_A
add x0,x9,#64
Wr x0
br x1
.endm
.macro WTL04_B
G 8,1,64
LD64_0 x8
br x9
.endm
.macro hq
G 9,0,64
LD64_0 x9
br x0
.endm
.macro ho
G 1,8,64
Wr x1
br x8
.endm
.macro Qg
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
WE2 \o,\a,\b,\r
.elseif \k==3
WE3 \o,\a,\b,\r
.elseif \k==4
WE4 \o,\a,\b,\r
.elseif \k==5
WK1 \o,\a,\b,\r
.elseif \k==6
WK2 \o,\a,\b,\r
.elseif \k==7
WK3 \o,\a,\b,\r
.elseif \k==8
WK4 \o,\a,\b,\r
.elseif \k==9
Zu0 \o,\a,\b,\r
.endif
.endm
.macro hk o,a,b,r,v
.irp s,0,4,8,12,16,20,24,28,32,36,40,44,48,52,56,60
_d \o,\a,\b,\r,((\v>>\s)&15)
.endr
.endm
.macro WP0 o,a,b,r
.endm
.macro hn n,v
.macro WP\n o,a,b,r
hk \o,\a,\b,\r,\v
.endm
.endm
.macro he v
hn %_n,\v
.set _n,_n+1
.endm
.set _n,1
.irp v,1,81,1,1361,81,97,2,21841,1377,1617,113,349521,1617,22097,113,5592401,22097,25953,114,89478481,353633,415313,1905,1431655761,415313,5658193,1905,22906492241,5658193,6645089,1906,366503875921,90531169,106321489,30577,5864062014801,106321489,1448498769,30577,93824992236881,1448498769,1701143905,30578,1501199875790161,23175980385,27218302545,489329,24019198012642641,27218302545,370815686225,489329,384307168202282321,370815686225,435492840801,489330,6148914691236517201,5933050979681,6967885452881,7829361,97,3,1633,98,129,4,1633,129,99,4,26209,2145,1665,145,26209,1665,2145,145,419425,2146,26721,146,419425,2147,26721,147,6710881,26722,34433,148,6710881,34433,26723,148,107374177,551009,427649,2449,107374177,427649,551009,2449,1717986913,551010,6842465,2450,1717986913,551011,6842465,2451
he \v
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
Qg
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
Qg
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
.macro WL a,b,c
.irp pa,0,1,2,3,4,5,6,7
WT3_B \a,\b,\c,\pa
.endr
.endm
WL 0,add,0
WL 0,add,1
WL 0,add,2
WL 1,sub,0
WL 1,sub,1
WL 1,sub,2
.macro WT4_ALL s,op,pa,pb,pc,pd
.Lw20_t4_\s\()_0_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x2,x3,x0
WP\pb \op,x4,x5,x0
WP\pc \op,x6,x7,x0
WP\pd \op,x8,x9,x0
Qg
.Lw20_t4_\s\()_1_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x0,x1,x9
WP\pb \op,x2,x3,x9
WP\pc \op,x4,x5,x9
WP\pd \op,x6,x7,x9
Qg
.Lw20_t4_\s\()_2_\pa\()_\pb\()_\pc\()_\pd:
WP\pb \op,x2,x3,x8
WP\pc \op,x4,x5,x8
WP\pd \op,x6,x7,x8
ldr x0,[x9,#64]
WP\pa \op,x0,x1,x8
Qg
.Lw20_t4_\s\()_3_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x2,x3,x1
WP\pb \op,x4,x5,x1
WP\pc \op,x6,x7,x1
WP\pd \op,x8,x9,x1
hq
.Lw20_t4_\s\()_4_\pa\()_\pb\()_\pc\()_\pd:
WP\pa \op,x0,x1,x9
WP\pb \op,x2,x3,x9
WP\pc \op,x4,x5,x9
WP\pd \op,x6,x7,x9
ho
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
.macro gy a,b
.irp pa,0,1,2,3
WT4_B \a,\b,\pa
.endr
.endm
gy 0,add
gy 1,sub
.macro Qn s,op,pid
.Lw20_pat_\s\()_0_\pid:
WP\pid \op,x2,x3,x8
WTL0_A
.Lw20_pat_\s\()_1_\pid:
WP\pid \op,x2,x3,x8
Qg
.Lw20_pat_\s\()_2_\pid:
WP\pid \op,x2,x3,x0
WTL0_B
.Lw20_pat_\s\()_3_\pid:
WP\pid \op,x2,x3,x0
Qg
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
Qg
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
.macro gW s,w,t
.irp pa,0,1,2,3,4,5,6,7
WLT3_B \s,\w,\t,\pa
.endr
.endm
Zh 0,a
Zh 0,b
Zh 1,a
Zh 1,b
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
hV 0
WLT4_L 0,4
hV 1
WLT4_L 1,4
.LM:
.macro hl s,m,p
.long .Lw20_pat_\s\()_\m\()_\p-.LM
.endm
.macro T s,m
.set .Lzz,0
.rept 110
hl \s,\m,%.Lzz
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
H 0,0,0,1
r 0,0,1
Q7 0,0,9
H 0,0,2,6
H 0,0,3,3
r 0,0,4
adr x6,.LK
.macro ZU
ldrsw x7,[x6,x0,lsl #2]
r 0,6,7
ret
.endm
ZU
SYM_END w20_get_pp3_t3_ptr
.p2align 4
Zt w20_get_pp3_t4_ptr
Q7 0,0,8
H 0,0,1,6
H 0,0,2,4
H 0,0,3,2
r 0,0,4
adr x6,.LL
ZU
SYM_END w20_get_pp3_t4_ptr
.p2align 4
Zt w20_get_pp3_pat_ptr
n 5,110
Qu 0,0,5,1
adr x6,.LM
ZU
SYM_END w20_get_pp3_pat_ptr
.p2align 4
Zt w20_get_pp3_sp_ptr
adr x6,.Lz
ZU
SYM_END w20_get_pp3_sp_ptr
.p2align 4
Zt w20_polx_init_p2_ring
Y 0,.Lk
stp x29,x30,[sp,#-96]!
MN 16
i 21,22,32
i 23,24,48
Zg
i 27,28,80
Qs 4096
Qs 1056
A 29,0
S 20,21,29,0,22,23,16
S 24,25,29,32,26,27,48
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
gL 1,2
strb w10,[sp,x19]
.macro ZV
Qc 19
a 19,729
.endm
ZV
b.lt .Lm
Q5 x30,#736
n 19,0
.Ln:
ldrb w10,[sp,x19]
w 11,25,19
ldrb w12,[sp,x11]
w 11,25,11
ldrb w13,[sp,x11]
gL 3,6
strh w10,[x30,x19,lsl #1]
ZV
b.lt .Ln
Q5 x14,#2208
n 19,0
.Lo:
w 10,30,19
w 11,26,19
w 12,30,11
w 11,26,11
w 13,30,11
gL 9,18
ldr w15,[x20,x10,lsl #2]
cmn w15,#1
b.eq .L6
str w15,[x14,x19,lsl #2]
ZV
b.lt .Lo
s 8,9,29,64
ldr x15,[x8]
n 19,0
.Lp:
H 2,27,19,4
ldp x0,x1,[x2]
H 20,28,19,10
n 23,0
A 24,0
A 25,15
.Lq:
a 23,4
csel x24,x1,x24,eq
and x3,x24,#0xFFFF
M 24,24,16
and x4,x25,#7
M 25,25,8
ldr w7,[x14,x3,lsl #2]
Q7 7,7,3
Qu 10,7,22,21
H 12,28,3,10
H 30,20,23,4
.macro ZJ a
ldrb w6,[x9,x5]
Qu 7,6,22,10
H 11,12,5,7
Q0 7,11,30,\a
.endm
A 5,4
ZJ 0
Qr #1
ZJ 128
Qr #2
ZJ 384
Qr #1
ZJ 256
p 30,30,512
Qr #4
ZJ 256
Qr #1
ZJ 384
Qr #2
ZJ 128
Qr #1
ZJ 0
.purgem ZJ
Qc 23
a 23,8
b.lt .Lq
ZV
b.lt .Lp
n 0,0
b .Li
.L6:
n 0,-1
.Li:
Q5 sp,#4096
Q5 sp,#1056
Zl
ZB
hG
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
Zi 0,4,5
Zi 1,6,7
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
Zi 2,26,27
.endm
.macro W22_W1
o 9,112
.endm
.macro W22_W2
s 4,5,9,200
Zi 2,4,5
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
Wr x1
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
Wr x1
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
Wr x0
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
.macro ZP
gF
.endm
.macro MP k
.Lg8_retB_\k:
ldr x0,[sp,#128]
Q0 27,28,0,0
Q0 29,30,0,16
Q0 14,15,0,32
Q0 16,17,0,48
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
.macro Zq a,b,c,d
negs \a,\a
ngcs \b,\b
ngcs \c,\c
ngcs \d,\d
.endm
.macro Z2 a,b
ngcs \a,\a
ngcs \b,\b
.endm
.macro Qo k,ab,r0,r1,r2,r3
.Lg4_ret\ab\()_\k:
Z6
stp \r0,\r1,[x0,#0]
stp \r2,\r3,[x0,#16]
b .LR
.endm
.macro Ql k,ab,r0,r1,r2,r3,r4,r5
.Lg6_ret\ab\()_\k:
Z6
stp \r0,\r1,[x0,#0]
stp \r2,\r3,[x0,#16]
stp \r4,\r5,[x0,#32]
b .LT
.endm
.macro MO k
.Lg8_retA_\k:
ldr x0,[sp,#128]
Q0 19,20,0,0
Q0 21,22,0,16
Q0 23,24,0,32
Q0 25,26,0,48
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
M 1,2,32
mov w2,w3
M 3,3,32
A 11,4
.endm
.macro Qh w,k,ab,r,nb
.Lg\w\()_fb\ab\()_\k:
mov x4,\r
n 3,\nb
I 3,3,2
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
.macro gx
gJ 23,24
MM 25,26,80
.endm
.macro gw
hI
MM 23,24,32
MM 29,30,96
.endm
.macro ZZ
hI
.endm
.macro Q8
gJ 27,28
MM 29,30,80
.endm
.macro gu
MM 23,24,32
MM 25,26,48
.endm
.macro Zw
gF
P 23,24,32
P 25,26,48
.endm
.macro Zx
gF
P 23,24,32
.endm
.macro gX a,b,c,d
mul \a,\c,\d
umulh \b,\c,\d
.endm
.macro j1 a,b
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
.macro O a,b
mul x6,\a,x0
umulh x7,\a,x0
mul x8,\b,x1
umulh x9,\b,x1
Q9 6,6,8
sbc x7,x7,x9
Q3 10,6,4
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
.macro hF a,b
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
// W41_SRT_OPT
mul x15,\a,x3
cmp \a,#1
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
Qt 16,\h
.endm
.macro ZO a,b,c,d,e,f,g,h,i,j
mul x26,\a,x3
cmp \a,#1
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
Qt 27,\j
.endm
.macro ZC a,b,c,d,e,f,g,h,i,j,k,l
mul x0,\a,x3
cmp \a,#1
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
Qt 2,\l
.endm
.macro Z8 a,b,c,d,e
mul \b,\a,\a
adcs \d,\d,\b
umulh \c,\a,\a
adcs \e,\e,\c
.endm
.macro Qp a,b
lsr \a,\a,x5
lsl x10,\b,x8
orr \a,\a,x10
.endm
.macro ZR a
Zq x\a,x20,x21,x22
.endm
.macro J a,b,c
E x0,x\a,x\b,x\c
.endm
.macro L a,b,c
F x1,x\a,x\b,x\c
.endm
.macro Z a
j1 x19,x\a
.endm
.macro Q a,b,c
Qh \a,\b,A,x0,\c
.endm
.macro Q6 a,b,c
Qh \a,\b,B,x1,\c
.endm
.macro ZN a
O x20,x\a
.endm
.macro gB
Zq x27,x28,x29,x30
.endm
.macro hB
gX x13,x5,x6,x5
Q3 13,13,9
Qt 9,5
W 5,0,3
.endm
.macro ZQ a,b,c
negs \a,\a
Z2 \b,\c
.endm
.macro gr
Qp x4,x6
Qp x6,x7
.endm
.globl _w20_strip2_asm
_w20_strip2_asm:
.Ld:
ldr x4,[x1,#0]
Y 4,.Ly
rbit x5,x4
clz x5,x5
Qf 5,.LY
z 9
.LAe:
ldp x6,x7,[x1],#16
stp x6,x7,[x0],#16
p 9,9,2
C 9,2
b.lo .LAe
ZE
.LY:
neg x8,x5
a 2,8
b.eq .LAh
a 2,6
b.eq .LAg
a 2,4
b.ne .Ly
gN
gr
Qp x7,x9
ZL x9
gG
ZE
.LAg:
gN
s 11,12,1,32
hK
ZL x12
gG
k 11,12,0,32
ZE
.LAh:
gN
S 11,12,1,32,13,14,48
hK
Qp x12,x13
Qp x13,x14
ZL x14
gG
k 11,12,0,32
k 13,14,0,48
ZE
.Ly:
z 3
.LAY:
C 3,2
b.hs .LAZ
W 4,1,3
Qf 4,.LAI
Qc 3
b .LAY
.LAZ:
z 4
.LAJ:
C 4,2
b.hs .LAb
str xzr,[x0,x4,lsl #3]
Qc 4
b .LAJ
.LAb:
z 0
ret
.LAI:
rbit x5,x4
clz x5,x5
I 6,2,3
H 7,1,3,3
Y 5,.LAk
neg x8,x5
z 9
sub x10,x6,#1
.LAi:
C 9,10
b.hs .LAG
W 11,7,9
p 12,9,1
W 13,7,12
ZL x11
lsl x13,x13,x8
orr x11,x11,x13
ZS 11,0,9
A 9,12
b .LAi
.LAG:
W 11,7,10
ZL x11
ZS 11,0,10
b .LAa
.LAk:
z 9
.LAf:
C 9,6
b.hs .LAa
W 11,7,9
ZS 11,0,9
Qc 9
b .LAf
.LAa:
A 9,6
.LAj:
C 9,2
b.hs .LAl
str xzr,[x0,x9,lsl #3]
Qc 9
b .LAj
.LAl:
ZE
.globl _w20_mont_sqr4_asm
_w20_mont_sqr4_asm:
.L0o:
n 14,2
b .L0p
.L2:
n 14,1
.L0p:
Qs 32
gH
Z7 1
.L0j:
hZ
N 12,20
N 13,21
N 8,22
Q3 6,6,12
u 7,7,13
Qt 8,8
V 12,20,21,7
E x12,x20,x22,x8
y 9
U 13,20,21,8
F x13,x20,x22,x9
V 12,21,22,9
y 10
U 13,21,22,10
M 11,10,63
Qk 10,9,8,7
WN 7,7,6
WN 6,6,5
Q7 5,5,1
hd x13,13,x12
v 12,22,22
u 10,10,12
Qa 13,22,22
adc x11,x11,x13
Z7 2
Q2 x4,x5,x6,x7,x8,xzr,x16,16
Q2 x5,x6,x7,x8,x9,x16,x17,17
Q2 x6,x7,x8,x9,x10,x16,x17,17
Q2 x7,x8,x9,x10,x11,x16,x17,17
subs x14,x14,#1
b.eq .L0i
A 19,8
A 20,9
A 21,10
A 22,11
b .L0j
.L0i:
k 8,9,0,0
WC 10,11
ZP
Q5 sp,#32
ret
.globl _w20_mont_sqr6_asm
_w20_mont_sqr6_asm:
.L0m:
n 17,6
b .L0n
.L1:
n 17,1
.L0n:
Qs 96
gH
gu
WD
m 17,80
Z7 1
s 23,24,1,32
A 1,17
.L0g:
ha
N 16,20
N 17,21
N 25,22
N 26,23
N 10,24
Q3 6,6,16
u 7,7,17
u 8,8,25
u 9,9,26
Qt 10,10
V 16,20,21,7
E x16,x20,x22,x8
E x16,x20,x23,x9
E x16,x20,x24,x10
y 11
U 17,20,21,8
F x17,x20,x22,x9
F x17,x20,x23,x10
F x17,x20,x24,x11
V 16,21,22,9
E x16,x21,x23,x10
E x16,x21,x24,x11
y 12
U 17,21,22,10
F x17,x21,x23,x11
F x17,x21,x24,x12
V 16,22,23,11
E x16,x22,x24,x12
y 13
U 17,22,23,12
F x17,x22,x24,x13
V 16,23,24,13
y 14
U 17,23,24,14
M 15,14,63
Qk 14,13,12,11
Qk 11,10,9,8
Qk 8,7,6,5
hU x17,17,x16
v 16,24,24
u 14,14,16
Qa 17,24,24
adc x15,x15,x17
Z7 2
s 23,24,2,32
ZO x4,x5,x6,x7,x8,x9,x10,xzr,x27,27
ZO x5,x6,x7,x8,x9,x10,x11,x27,x28,28
ZO x6,x7,x8,x9,x10,x11,x12,x27,x28,28
ZO x7,x8,x9,x10,x11,x12,x13,x27,x28,28
ZO x8,x9,x10,x11,x12,x13,x14,x27,x28,28
ZO x9,x10,x11,x12,x13,x14,x15,x27,x28,28
subs x1,x1,#1
b.eq .LO
hY
q 19,4,10
q 20,16,11
q 21,17,12
q 22,25,13
q 23,26,14
q 24,28,15
b .L0g
.LO:
o 1,80
a 1,6
b.eq .L0h
hY
q 10,4,10
q 11,16,11
q 12,17,12
q 13,25,13
q 14,26,14
q 15,28,15
.L0h:
k 10,11,0,0
WC 12,13
gV
Zw
ZD 27
Q5 sp,#96
ret
.globl _w20_mont_sqr8_asm
_w20_mont_sqr8_asm:
.L0k:
n 17,6
b .L0l
.L0:
n 17,1
.L0l:
Qs 112
gH
gu
WD
i 29,30,80
m 17,96
A 29,0
A 30,2
Z7 1
gM 1
.L0f:
ha
v 10,19,25
v 11,19,26
N 0,20
N 1,21
N 2,22
N 13,23
N 14,24
N 15,25
N 12,26
Q3 6,6,0
u 7,7,1
u 8,8,2
u 9,9,13
u 10,10,14
u 11,11,15
Qt 12,12
V 0,20,21,7
J 20,22,8
J 20,23,9
J 20,24,10
J 20,25,11
J 20,26,12
y 13
U 1,20,21,8
L 20,22,9
L 20,23,10
L 20,24,11
L 20,25,12
L 20,26,13
V 0,21,22,9
J 21,23,10
J 21,24,11
J 21,25,12
J 21,26,13
y 14
U 1,21,22,10
L 21,23,11
L 21,24,12
L 21,25,13
L 21,26,14
V 0,22,23,11
J 22,24,12
J 22,25,13
J 22,26,14
y 15
U 1,22,23,12
L 22,24,13
L 22,25,14
L 22,26,15
V 0,23,24,13
J 23,25,14
J 23,26,15
y 16
U 1,23,24,14
L 23,25,15
L 23,26,16
V 0,24,25,15
J 24,26,16
y 17
U 1,24,25,16
L 24,26,17
V 0,25,26,17
y 27
U 1,25,26,27
M 28,27,63
Qk 27,17,16,15
Qk 15,14,13,12
Qk 12,11,10,9
Qk 9,8,7,6
WN 6,6,5
hU x1,1,x0
Z8 x24,x0,x1,x14,x15
Z8 x25,x0,x1,x16,x17
v 0,26,26
u 27,27,0
Qa 1,26,26
adc x28,x28,x1
Z7 30
gM 30
ZC x4,x5,x6,x7,x8,x9,x10,x11,x12,xzr,x2,2
ZC x5,x6,x7,x8,x9,x10,x11,x12,x13,x2,x4,4
ZC x6,x7,x8,x9,x10,x11,x12,x13,x14,x2,x4,4
ZC x7,x8,x9,x10,x11,x12,x13,x14,x15,x2,x4,4
ZC x8,x9,x10,x11,x12,x13,x14,x15,x16,x2,x4,4
ZC x9,x10,x11,x12,x13,x14,x15,x16,x17,x2,x4,4
ZC x10,x11,x12,x13,x14,x15,x16,x17,x27,x2,x4,4
ZC x11,x12,x13,x14,x15,x16,x17,x27,x28,x2,x4,4
o 0,96
subs x0,x0,#1
b.eq .L0e
m 0,96
A 19,12
A 20,13
A 21,14
A 22,15
A 23,16
A 24,17
A 25,27
A 26,28
b .L0f
.L0e:
k 12,13,29,0
k 14,15,29,16
k 16,17,29,32
k 27,28,29,48
Zw
ZF
Q5 sp,#112
ret
.LH:
hO
.LV:
T
T
T
T
b .LV
.LP:
z 4
br x12
.LE:
n 4,1
br x12
.LB:
hO
udiv x4,x1,x0
x 1,4,0,1
Qu 3,4,2,3
C 1,5
b.lo .LE
b .LV
.LG:
sub x5,x2,#1
.Lh:
W 6,1,5
Qf 6,.Lj
Y 5,.Lc
sub x5,x5,#1
b .Lh
.Lc:
z 0
br x12
.Lj:
clz x8,x6
p 9,5,1
Q7 7,9,6
I 7,7,8
I 9,3,7
sub x3,x9,#32
Y 8,.Ll
lsl x7,x6,x8
Y 5,.L7
sub x10,x5,#1
W 11,1,10
neg x10,x8
lsr x11,x11,x10
orr x7,x7,x11
b .L7
.Ll:
A 7,6
.L7:
M 7,7,32
Qc 7
udiv x6,x4,x7
M 7,3,6
and x8,x3,#63
z 9
z 10
Y 8,.Lb
z 4
neg x11,x8
.Le:
hP
W 13,1,10
lsl x5,x13,x8
lsr x4,x4,x11
orr x5,x5,x4
A 4,13
hB
hA
b .Le
.Lb:
hP
W 5,1,10
hB
hA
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
S 23,24,2,0,25,26,16
Zb 4,4,x22,x26,x21,x25,.Lg4_k3
Z 23
ZN 24
O x21,x25
hF x22,x26
MQ 4,4,x19,x20,x21,x22,x23,x24,x25,x26
Q 4,4,256
gx
gQ 4,.Lg4_k4
gx
Zc 4,4
P 23,24,64
P 25,26,80
b .Lg4_k4
Qo 4,A,x19,x20,x21,x22
Qo 4,B,x23,x24,x25,x26
Zb 4,3,x21,x25,x20,x24,.Lg4_k2
Z 23
gT 24,x25,.LAL,.Lg4_k3
.LAL:
R 25,.Lg4_k3
ZQ x23,x24,x25
b .Lg4_k3
Q 4,3,192
.macro ZY
MN 0
i 23,24,64
.endm
ZY
Zj 25
Zd 4,3
gO .Lg4_k3,4
ZY
Zj 25
Zc 4,3
l 23,24,64
o 25,80
b .Lg4_k3
.Lg4_retA_3:
.macro D
o 0,128
k 19,20,0,0
.endm
.macro _s
D
ML 21,0,16
.endm
.macro Wm
D
WC 21,22
.endm
_s
Z_
.Lg4_retB_3:
Z6
k 23,24,0,0
ML 25,0,16
Z_
Zb 4,2,x20,x24,x19,x23,.LAm
Z 23
gU x24,.LAK,.Lg4_k2
.LAK:
gR 24,.Lg4_k2,x23,x24,4
ZY
gP 4,.Lg4_k2
ZY
Zc 4,2
l 23,24,64
b .Lg4_k2
.Lg4_retA_2:
D
ZI 0,16
Z_
.Lg4_retB_2:
Z6
k 23,24,0,0
ZI 0,16
Z_
.LAm:
A 1,19
A 2,23
Y 1,.LI
Y 2,.LAB
.LAA:
Zz
Y 1,.LI
_q
Qf 2,.LAA
.LAB:
A 2,1
.LI:
Zy
ZI 0,16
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
S 25,26,2,0,27,28,16
s 29,30,2,32
Zb 6,6,x24,x30,x23,x29,.Lg6_k5
.macro Zv
Z 25
ZN 26
O x21,x27
.endm
Zv
O x22,x28
O x23,x29
Qb x24,x30,11,.LAQ,24,0,.Lg6_k6
.macro ZW
ZR 19
Z2 x23,x24
.endm
ZW
Zm
.LAQ:
R 30,.Lg6_k6
gK
Z2 x29,x30
Zm
Q 6,6,384
gw
Zd 6,6
Zx
Zm
Q6 6,6,384
gw
Zc 6,6
P 25,26,64
P 27,28,80
P 29,30,96
Zm
Ql 6,A,x19,x20,x21,x22,x23,x24
Ql 6,B,x25,x26,x27,x28,x29,x30
Zb 6,5,x23,x29,x22,x28,.Lg6_k4
Zv
hX x28,x29,.LAP,.Lg6_k5
.LAP:
R 29,.Lg6_k5
gK
Z9 x29,.Lg6_k5
Q 6,5,320
ZZ
Zk 29
Zd 6,5
ZP
o 23,32
b .Lg6_k5
Q6 6,5,320
ZZ
Zk 29
Zc 6,5
ZB
Zl
o 29,96
b .Lg6_k5
.Lg6_retA_5:
Wm
ML 23,0,32
Qm
.Lg6_retB_5:
.macro Ze
Z6
k 25,26,0,0
.endm
Ze
WC 27,28
ML 29,0,32
Qm
Zb 6,4,x22,x28,x21,x27,.Lg6_k3
Zv
Qb x22,x28,11,.LAO,22,0,.Lg6_k4
ZR 19
b .Lg6_k4
.LAO:
R 28,.Lg6_k4
gK
b .Lg6_k4
Q 6,4,256
ZZ
gQ 6,.Lg6_k4
ZZ
Zc 6,4
ZB
Zl
b .Lg6_k4
.Lg6_retA_4:
Wm
Qj
Qm
.Lg6_retB_4:
Ze
WC 27,28
Qj
Qm
Zb 6,3,x21,x27,x20,x26,.Lg6_k2
Z 25
gT 26,x27,.LAN,.Lg6_k3
.LAN:
R 27,.Lg6_k3
ZQ x25,x26,x27
b .Lg6_k3
Q 6,3,192
hR
Zd 6,3
gO .Lg6_k3,6
hR
Zc 6,3
ZB
o 27,80
b .Lg6_k3
.Lg6_retA_3:
_s
Qj
Qm
.Lg6_retB_3:
Ze
ML 27,0,16
Qj
Qm
Zb 6,2,x20,x26,x19,x25,.LAn
Z 25
gU x26,.LAM,.Lg6_k2
.LAM:
gR 26,.Lg6_k2,x25,x26,6
MN 0
Zg
gP 6,.Lg6_k2
MN 0
Zg
Zc 6,2
ZB
b .Lg6_k2
.Lg6_retA_2:
D
.macro Z5
stp xzr,xzr,[x0,#16]
stp xzr,xzr,[x0,#32]
.endm
Z5
Qm
.Lg6_retB_2:
Ze
Z5
Qm
.LAn:
A 1,19
A 2,25
Y 1,.LJ
Y 2,.LAD
.LAC:
Zz
Y 1,.LJ
_q
Qf 2,.LAC
.LAD:
A 2,1
.LJ:
Zy
Z5
.LT:
h
.globl _w20_gcd8_lehmer_asm
_w20_gcd8_lehmer_asm:
.L5:
K
gM 1
S 27,28,2,0,29,30,16
S 14,15,2,32,16,17,48
Zb 8,8,x26,x17,x25,x16,.Lg8_k7
Z 27
.macro Zs
O x20,x28
O x21,x29
O x22,x30
O x23,x14
.endm
Zs
O x24,x15
O x25,x16
Qb x26,x17,11,.LAX,26,0,.Lg8_k8
ZW
Z2 x25,x26
Zp
.LAX:
R 17,.Lg8_k8
gI
Z2 x16,x17
Zp
Q 8,8,512
Q8
.macro Zf
i 23,24,32
i 14,15,96
.endm
hM
Zd 8,8
Zw
Zp
Q6 8,8,512
Q8
hM
Zc 8,8
P 27,28,64
P 29,30,80
P 14,15,96
P 16,17,112
Zp
MO 8
MP 8
Zb 8,7,x25,x16,x24,x15,.Lg8_k6
Z 27
Zs
O x24,x15
Qb x25,x16,11,.LAW,25,0,.Lg8_k7
ZW
Z9 x25,.Lg8_k7
.LAW:
R 16,.Lg8_k7
gI
Z9 x16,.Lg8_k7
Q 8,7,448
hT
Zd 8,7
Zx
o 25,48
b .Lg8_k7
Q6 8,7,448
hT
Zc 8,7
ZF
l 14,15,96
o 16,112
b .Lg8_k7
.Lg8_retA_7:
Wm
k 23,24,0,32
ML 25,0,48
b .LA
.Lg8_retB_7:
.macro ZT
gS
k 29,30,0,16
.endm
ZT
gV
ML 16,0,48
b .LA
Zb 8,6,x24,x15,x23,x14,.Lg8_k5
Z 27
Zs
Qb x24,x15,11,.LAV,24,0,.Lg8_k6
ZW
Zn
.LAV:
R 15,.Lg8_k6
gI
Zn
Q 8,6,384
Q8
Zf
Zd 8,6
Zx
Zn
Q6 8,6,384
Q8
Zf
Zc 8,6
ZF
l 14,15,96
Zn
.Lg8_retA_6:
Wm
k 23,24,0,32
.macro Q1
ZI 0,48
b .LA
.endm
Q1
.Lg8_retB_6:
ZT
gV
Q1
Zb 8,5,x23,x14,x22,x30,.Lg8_k4
hS
hX x30,x14,.LAU,.Lg8_k5
.LAU:
R 14,.Lg8_k5
gB
Z9 x14,.Lg8_k5
Q 8,5,320
Q8
Zk 14
Zd 8,5
ZP
o 23,32
b .Lg8_k5
Q6 8,5,320
Q8
Zk 14
Zc 8,5
ZF
o 14,96
b .Lg8_k5
.Lg8_retA_5:
Wm
ML 23,0,32
Q1
.Lg8_retB_5:
ZT
ML 14,0,32
Q1
Zb 8,4,x22,x30,x21,x29,.Lg8_k3
hS
Qb x22,x30,11,.LAT,22,0,.Lg8_k4
ZR 19
b .Lg8_k4
.LAT:
R 30,.Lg8_k4
gB
b .Lg8_k4
Q 8,4,256
Q8
gQ 8,.Lg8_k4
Q8
Zc 8,4
ZF
b .Lg8_k4
.Lg8_retA_4:
Wm
Qj
Q1
.Lg8_retB_4:
ZT
Qj
Q1
Zb 8,3,x21,x29,x20,x28,.Lg8_k2
Z 27
gT 28,x29,.LAS,.Lg8_k3
.LAS:
R 29,.Lg8_k3
ZQ x27,x28,x29
b .Lg8_k3
Q 8,3,192
hQ
Zd 8,3
gO .Lg8_k3,8
hQ
Zc 8,3
ZD 27
o 29,80
b .Lg8_k3
.Lg8_retA_3:
_s
Qj
Q1
.Lg8_retB_3:
gS
ML 29,0,16
Qj
Q1
Zb 8,2,x20,x28,x19,x27,.LAo
Z 27
gU x28,.LAR,.Lg8_k2
.LAR:
gR 28,.Lg8_k2,x27,x28,8
MN 0
WD
gP 8,.Lg8_k2
MN 0
WD
Zc 8,2
ZD 27
b .Lg8_k2
.Lg8_retA_2:
D
Z5
Q1
.Lg8_retB_2:
gS
Z5
Q1
.LAo:
A 1,19
A 2,27
Y 1,.LN
Y 2,.LAF
.LAE:
Zz
Y 1,.LN
_q
Qf 2,.LAE
.LAF:
A 2,1
.LN:
Zy
Z5
ZI 0,48
.LA:
h
.globl _w20_srt_leaf_198_asm
_w20_srt_leaf_198_asm:
.L8:
.macro Zr
Qs 112
i 19,20,64
i 29,30,80
A 19,0
A 20,1
mov x0,sp
A 1,2
A 2,20
.endm
Zr
bl .L0o
.macro gE
A 0,19
A 1,20
mov x2,sp
.endm
gE
bl .L3
.macro _w
l 19,20,64
l 29,30,80
add sp,sp,#112
ret
.endm
_w
.globl _w20_srt_leaf_383_asm
_w20_srt_leaf_383_asm:
.L9:
Zr
bl .L0m
gE
bl .L4
_w
.globl _w20_srt_leaf_472_asm
_w20_srt_leaf_472_asm:
.La:
Zr
bl .L0k
gE
bl .L5
_w
Zt _w27_o4_strip_dispatch_asm
r 9,0,1
r 10,0,2
tbnz x9,#63,.L0c
Qa 11,9,3
Qa 16,10,3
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
Qa 16,10,3
hL
.macro gp
asr x9,x9,#3
asr x10,x10,#3
I 10,10,9
G 10,10,1
M 4,4,3
.endm
gp
neg x15,x9
I 17,4,9
b .L9P
.L0d:
hL
C 11,16
b.hi .L9B
gp
n 15,0
G 17,11,1
v 17,17,4
I 17,17,9
.L9P:
C 17,10
csel x14,x10,x17,hi
ldrh w1,[x12,x15,lsl #1]
I 0,14,15
sub x0,x0,#1
r 1,13,1
H 0,1,0,48
ldr x1,[x6,x11,lsl #3]
stp x0,x5,[x1],#16
str x1,[x6,x11,lsl #3]
A 15,14
r 17,17,4
G 11,11,1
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
hJ
.endm
.macro W27_DS_LSE a
add x8,x8,\a
staddb w23,[x8]
.endm
.macro W27_DS_V80 a
add x8,x8,\a
hJ
.endm
.macro W27_LD_LS64
ld64b x0,[x9]
G 9,9,64
.endm
.macro W27_LD_NOLS64
s 0,1,9,0
gD
G 9,9,64
.endm
.macro Qq dm,ds,r
\dm x\r
\ds x16
\ds x15
\ds x16
.endm
.macro hD dm,ds
Qq \dm,\ds,1
Qq \dm,\ds,2
Qq \dm,\ds,3
Qq \dm,\ds,4
Qq \dm,\ds,5
Qq \dm,\ds,6
Qq \dm,\ds,7
.endm
.macro W27_DIRECT_SLAB nm,ldm,d0m,dsm
.p2align 4
Zt \nm
cbz x1,.L_\nm\()_z
stp x29,x30,[sp,#-96]!
hH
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
ZH x25
b.ge .L_\nm\()_da
.L_\nm\()_pkt:
ZH x28
b.lt .L_\nm\()_done
ldp x10,x24,[x20],#16
M 25,10,48
ubfx x10,x10,#0,#48
H 9,27,10,6
.L_\nm\()_da:
\ldm
br x0
.L_\nm\()_done:
hN
ldp x29,x30,[sp],#96
.L_\nm\()_z:
ret
W27_TL \nm,\ldm,\d0m
.p2align 4
.L_\nm\()_r6d:
hD \d0m,\dsm
\ldm
br x0
.p2align 4
.L_\nm\()_r6e:
hD \d0m,\dsm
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
hW _w27_slab_direct_t7_ls64_asm,W27_LD_LS64
hW _w27_slab_direct_t7_nols64_asm,W27_LD_NOLS64
W27_DIRECT_SLAB _w27_slab_direct_t7_v80_asm,W27_LD_NOLS64,W27_D0_V80,W27_DS_V80
Zt _w29_o4_fastpush_asm
ldr x1,[x6]
stp x8,x5,[x1],#16
str x1,[x6]
ret
SYM_END _w29_o4_fastpush_asm
.macro hC
M 3,16,32
ZA 3,3,11,62
ZA 3,3,10,61
ZA 3,3,28,61
W 9,23,3
LD64_0 x9
br x0
.endm
.macro Qe o
l 2,4,\o
r 24,24,2
r 25,25,4
hC
.endm
.macro Qd a,b
s 4,5,0,\a
i 4,5,\b
.endm
.p2align 4
Zt w22_dl3_fast_w9
Y 2,.L3r
Qs 320
i 29,30,0
hH
i 1,2,96
m 0,112
Qd 64,192
Qd 80,208
Qd 96,224
Qd 112,240
Qd 128,256
Qd 144,272
Qd 160,288
Qd 176,304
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
ZH x2
b.eq .L3t
p 1,1,88
i 1,2,96
.L3p:
W22_PO .L3u,W22_W1,9,W22_W2
hC
.p2align 4
.L3m:
Q9 16,16,14
b.lt .L3u
r 14,14,15
ZG 28,28,28,32
b.cs .L31
ZG 10,10,10,32
b.cs .L32
ZG 11,11,11,32
b.cs .L33
Qe 192
.L33:
Qe 208
.L32:
ZG 11,11,30,32
b.cs .L34
Qe 224
.L34:
Qe 240
.L31:
ZG 10,10,22,32
b.cs .L35
Q3 11,11,17
b.cs .L36
Qe 256
.L36:
Qe 272
.L35:
Q3 11,11,20
b.cs .L37
Qe 288
.L37:
Qe 304
.L3t:
hN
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
H 9,27,10,6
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
.macro W43L a
add x16,x24,\a
staddb w23,[x16]
.endm
.macro W43V a
add x16,x24,\a
ldrb w17,[x16]
add w17,w17,w23
strb w17,[x16]
.endm
.macro L0L
ld64b x0,[x19]
.endm
.macro L1L
G 19,19,64
ld64b x8,[x19]
.endm
.macro L2L
G 19,19,64
ld64b x0,[x19]
.endm
.macro L0N
s 0,1,19,0
s 2,3,19,16
s 4,5,19,32
s 6,7,19,48
.endm
.macro L1N
ldp x8,x9,[x19,#64]!
s 10,11,19,16
s 12,13,19,32
s 14,15,19,48
.endm
.macro L2N
ldp x0,x1,[x19,#64]!
s 2,3,19,16
s 4,5,19,32
s 6,7,19,48
.endm
.macro gA n,l0
ZH x28
b.lt .L_\n\()_d
ldp x19,x24,[x20],#16
\l0
br x0
.endm
.macro R0 d
.endm
.macro R1 d
\d x1
.endm
.macro R2 d
\d x2
\d x1
.endm
.macro R3 d
\d x3
R2 \d
.endm
.macro R4 d
\d x4
R3 \d
.endm
.macro R5 d
\d x5
R4 \d
.endm
.macro R6 d
\d x6
R5 \d
.endm
.macro R7 d
\d x7
R6 \d
.endm
.macro WS n,l0,l1,d,rm,pf
.irp c,32,31,30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1
.L_\n\()_\pf\()c\c:
\l1
.irp r,8,9,10,11,12,13,14,15
\d x\r
.endr
.endr
\rm \d
gA \n,\l0
.endm
.macro W43Q n,l0,l1,l2,d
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
gA \n,\l0
WS \n,\l0,\l1,\d,R0,
WS \n,\l0,\l1,\d,R1,r1_
WS \n,\l0,\l1,\d,R2,r2_
WS \n,\l0,\l1,\d,R3,r3_
WS \n,\l0,\l1,\d,R4,r4_
WS \n,\l0,\l1,\d,R5,r5_
WS \n,\l0,\l1,\d,R6,r6_
WS \n,\l0,\l1,\d,R7,r7_
.L_\n\()_c32h:
.irp c,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32
\l1
.irp r,8,9,10,11,12,13,14,15
\d x\r
.endr
.endr
\l2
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
gA \n,\l0
.L_\n\()_d:
l 27,28,48
l 23,24,32
l 19,20,16
ldp x29,x30,[sp],#64
.L_\n\()_z:
ret
SYM_END \n
.endm
W43Q _w43_slab_t8_ls64_asm,L0L,L1L,L2L,W43L
W43Q _w43_slab_t8_nols64_asm,L0N,L1N,L2N,W43L
W43Q _w43_slab_t8_v80_asm,L0N,L1N,L2N,W43V
