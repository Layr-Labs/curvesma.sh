.arch armv8.7-a+ls64
.text
.macro Zq n
.p2align 4
.globl \n
\n:
.endm
.macro SYM_END n
.endm
.macro ZP
F 19,19,29
F 20,20,29
F 21,21,29
.endm
.macro ZO
M 23,5
mov w25,w6
R 1,96
R 0,144
N 14,8
.endm
.macro ZN
and x14,x0,#0xffff
lsr x15,x0,#16
E 15,23,15
.endm
.macro ZM
O 0,0,1
O 2,2,3
O 4,4,5
O 6,6,7
O 0,0,2
O 4,4,6
.endm
.macro ZL
L 0,22,19
Zd
W 19,19,20
m 2f
F 19,19,21
2:
G 24,24,1
.endm
.macro ZK
sub x26,x19,x20,lsl #3
W 27,26,21
csel x26,x27,x26,mi
N 27,8
.endm
.macro ZJ
L 0,22,19
Zd
L 0,28,19
Zw
W 19,19,20
m 3f
F 19,19,21
3:
G 24,24,1
.endm
.macro Zs
staddb w25,[x0]
G 14,14,1
.endm
.macro A a,c,e
add x\a,x\c,x\e
.endm
.macro a a,c,e
add x\a,x\c,#\e
.endm
.macro F a,c,e
sub x\a,x\c,x\e
.endm
.macro G a,c,e
subs x\a,x\c,#\e
.endm
.macro W a,c,e
adds x\a,x\c,x\e
.endm
.macro O a,c,e
orr x\a,x\c,x\e
.endm
.macro M a,c
mov x\a,x\c
.endm
.macro N a,c
mov x\a,#\c
.endm
.macro H a,c
cbz x\a,\c
.endm
.macro K a,c
cbnz x\a,\c
.endm
.macro L a,c,e
ldr x\a,[x\c,x\e,lsl #3]
.endm
.macro J a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro Y a,c
ldr x\a,[sp,#\c]
.endm
.macro R a,c
str x\a,[sp,#\c]
.endm
.macro y a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro r a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro T a,c
adr x\a,\c
.endm
.macro C a,c
cmp x\a,x\c
.endm
.macro U a,c
tbnz x\a,#63,\c
.endm
.macro E a,c,e
add x\a,x\c,x\e,lsl #3
.endm
.macro e a
stp xzr,xzr,[x8,#\a]
.endm
.macro n a
b.ne \a
.endm
.macro m a
b.mi \a
.endm
.macro h a
b.hs \a
.endm
.macro c a
b.lo \a
.endm
.macro k a
b.eq \a
.endm
.macro w a
b.pl \a
.endm
.macro Q3 f
stp x29,x30,[sp,#-\f]!
r 19,20,16
r 21,22,32
r 23,24,48
r 25,26,64
r 27,28,80
.endm
.macro Zk f
y 27,28,80
y 25,26,64
y 23,24,48
y 21,22,32
y 19,20,16
ldp x29,x30,[sp],#\f
.endm
.macro Q5
ZM
O 16,0,4
.endm
.macro Zu
ZM
O 0,0,4
O 16,16,0
.endm
.macro MO p
ld64b x0,[x\p]
Zu
.endm
.macro NO a,c,e,f
J 0,1,8,\a
J 2,3,8,\c
J 4,5,8,\e
J 6,7,8,\f
Zu
.endm
.macro NZ a,c,e,f
e \a
e \c
e \e
e \f
.endm
.macro Z7 r,p,y
F \r,\r,\p
U 11,1f
F 14,14,\p
F 13,13,\p
F 12,12,\p
F 11,11,\p
U 10,\y
F 10,10,\p
U 9,\y
F 9,9,\p
U 8,\y
F 8,8,\p
b \y
1:
U 14,\y
F 14,14,\p
U 13,\y
F 13,13,\p
U 12,\y
F 12,12,\p
b \y
.endm
.macro Q4 t,r,l,d,p
sub x15,x\l,#1
mul x15,x15,x\d
udiv x16,x15,x\p
msub x15,x16,x\p,x15
subs x\t,x\r,x15
h 9f
A \t,\t,\p
9:
.endm
.macro Q1 e
H 3,\e
H 2,\e
tbz x2,#0,\e
C 1,2
h \e
J 9,11,0,0
ldr x14,[x0,#16]
C 9,2
ccmp x11,x2,#0,lo
ccmp x14,x2,#0,lo
h \e
Q3 224
r 0,1,96
r 9,11,152
R 14,168
M 29,2
M 23,5
J 26,27,6,0
mov w25,w7
.endm
.macro Zi r,d
A 8,\r,\d
A 9,8,\d
A 10,9,\d
A 11,10,\d
A 12,11,\d
A 13,12,\d
A 14,13,\d
W \r,14,\d
.endm
.macro ZV r,t,w,y
L 0,\t,\r
Zi \r,22
w \w
\y:
L 1,\t,8
L 2,\t,9
L 3,\t,10
L 4,\t,11
L 5,\t,12
L 6,\t,13
L 7,\t,14
.endm
.macro ZW r,t,w,y
ZV \r,\t,\w,\y
Q5
.endm
.macro Zj r,t,w,y
ZV \r,\t,\w,\y
Zu
.endm
.macro LF a,c
L 2,\a,8
L 3,\c,8
L 4,\a,9
L 5,\c,9
L 6,\a,10
L 7,\c,10
O 2,2,3
O 4,4,5
O 6,6,7
O 16,16,2
O 4,4,6
O 16,16,4
L 0,\a,11
L 1,\c,11
L 2,\a,12
L 3,\c,12
L 4,\a,13
L 5,\c,13
L 6,\a,14
L 7,\c,14
Zu
.endm
.macro Qp r,a,c,w,y
L 0,\a,\r
L 1,\c,\r
Zi \r,22
w \w
\y:
O 16,0,1
LF \a,\c
.endm
.macro Qq r,a,c,w,y
L 0,\a,\r
L 1,\c,\r
Zi \r,22
w \w
\y:
O 0,0,1
O 16,16,0
LF \a,\c
.endm
.macro Zv o
Y 14,\o
A 14,14,15
C 14,29
c 1f
F 14,14,29
1:
R 14,\o
.endm
.macro ZX l
Y 13,144
a 13,13,1
R 13,144
Y 15,104
Zv 152
Zv 160
Zv 168
b \l
.endm
.macro ZD t,o
Y 9,\o
Q4 \t,9,28,22,29
.endm
.macro ZB t,o
subs x15,x\t,x22
h 4f
A 15,15,29
4:
R 15,\o
.endm
.macro Zy u
Y 13,144
Y 8,112
C 13,8
h \u
y 11,12,128
C 13,12
cinc x28,x11,lo
Y 10,120
H 10,1f
ZD 19,152
ZD 20,160
ZD 21,168
C 13,12
n 3f
ZB 19,176
ZB 20,184
ZB 21,192
b 3f
1:
y 19,20,152
Y 21,168
3:
ZP
.endm
.macro ZY
Y 10,120
K 10,1f
y 12,13,136
C 13,12
n 1f
A 14,19,29
A 15,20,29
r 14,15,176
A 14,21,29
R 14,192
1:
.endm
.macro ZZ u,e
\u:
Y 0,96
y 14,15,176
stp x14,x15,[x0,#0]
Y 14,192
str x14,[x0,#16]
Zk 224
\e:
ret
.endm
.macro ZC t
sub x\t,x\t,x22,lsl #3
W 0,\t,29
csel x\t,x0,x\t,mi
.endm
.macro Z_
ZC 19
ZC 20
ZC 21
.endm
.macro Zz
W 19,19,22
m 4f
F 19,19,29
4:
W 20,20,22
m 5f
F 20,20,29
5:
W 21,21,22
m 6f
F 21,21,29
6:
.endm
.macro Q0
y 19,20,152
Y 21,168
ZP
M 22,1
M 28,3
.endm
.macro Q2
Y 0,96
A 19,19,29
A 20,20,29
A 21,21,29
stp x19,x20,[x0,#0]
str x21,[x0,#16]
Zk 224
ret
.endm
.macro Zx a,c,e,f
L 0,22,19
Zi 19,20
w \a
\c:
L 1,22,8
L 2,22,9
L 3,22,10
L 4,22,11
L 5,22,12
L 6,22,13
L 7,22,14
Q5
K 16,\e
\f:
.endm
.macro Zt a,c,e,f,h,y
cmp x\a,x9,lsl #3
b.ls \c
M \e,9
r 8,10,\f
udiv x11,x3,x8
msub x12,x11,x8,x3
r 11,12,\h
str xzr,[sp,#\y]
.endm
.macro ZR a
H 3,\a
H 2,\a
tbz x2,#0,\a
C 0,2
h \a
C 1,2
h \a
Q3 176
M 21,2
.endm
.macro ZS a,c,e
Y 13,136
Y 8,104
C 13,8
h \a
y 11,12,120
C 13,12
cinc x24,x11,lo
Y 14,144
Y 10,112
H 10,\c
Q4 19,14,24,20,21
C 13,12
n \e
subs x15,x19,x20
h 1f
A 15,15,21
1:
R 15,152
b \e
\c:
M 19,14
\e:
F 19,19,21
.endm
.macro ZQ a,c,e,f
Y 10,112
K 10,\a
y 13,14,128
C 14,13
n \a
A 15,19,21
R 15,152
\a:
Y 13,136
a 13,13,1
R 13,136
Y 14,144
Y 15,96
A 14,14,15
C 14,21
c 1f
F 14,14,21
1:
R 14,144
b \c
\e:
Y 0,152
Zk 176
\f:
ret
.endm
.macro Zd
H 0,1f
T 12,1f
b .La
1:
.endm
.macro Zw
H 0,2f
T 12,2f
b .La
2:
.endm
.macro Qm r
H 0,2f
M 13,\r
T 12,2f
b .Lc
2:
.endm
.macro Qn r
H 0,3f
M 13,\r
T 12,3f
b .Lc
3:
.endm
.macro Qo o
H 0,2f
Y 13,\o
T 12,2f
b .Lc
2:
.endm
.macro ZT o
H 0,3f
Y 13,\o
T 12,3f
b .Lc
3:
.endm
.macro ZU o
H 0,4f
Y 13,\o
T 12,4f
b .Lc
4:
.endm
.macro R0 a,c
L 0,17,19
Zd
L 0,24,19
Zw
L 0,26,20
ZT \a
L 0,27,21
ZU \c
Zz
.endm
.macro R2 a,c
L 0,26,19
Zd
L 0,27,20
Qo \a
L 0,17,21
ZT \c
L 0,24,21
ZU \c
Zz
.endm
.macro ZA
L 0,24,19
Zd
L 0,24,20
Qm 26
L 0,24,21
Qn 27
Zz
.endm
.macro Q6 a,b,c,d,e,f,g,h,i,j,k,m,n,o,p,q,r,s,t
\d:
adds x28,x28,#8
k \f
\g:
\a 200,208
G 28,28,1
n \g
\f:
ZY
ZX \b
ZZ \c,\h
\i:
Z7 19,29,\j
\k:
Z7 20,29,\m
\n:
Z7 21,29,\o
\p:
stp x19,x20,[sp,#-32]!
r 21,28,16
Z_
N 28,8
\r:
\a 232,240
G 28,28,1
n \r
y 21,28,16
ldp x19,x20,[sp],#32
b \q
\s:
Q0
\t:
\a 200,208
G 28,28,1
n \t
Q2
.endm
.macro ZG a,b,c,d,e,f,g,h
Q1 \a
r 26,27,200
R 4,216
N 14,12
T 12,\b
b .Lf
\b:
Y 4,216
J \c,\d,4,0
J \e,\f,4,16
E \c,\c,29
E \d,\d,29
E \e,\e,29
E \f,\f,29
Zt 29,\g,22,112,128,144
\h:
.endm
.macro Qi
staddb w10,[x3]
add x3,x3,x13
staddb w10,[x3]
add x3,x3,x15
staddb w10,[x3]
staddb w10,[x4]
add x4,x4,x13
staddb w10,[x4]
add x4,x4,x15
staddb w10,[x4]
staddb w10,[x5]
add x5,x5,x13
staddb w10,[x5]
add x5,x5,x15
staddb w10,[x5]
staddb w10,[x6]
.endm
.macro Qj
add x9,x9,#64
staddb w10,[x0]
add x0,x0,x13
staddb w10,[x0]
add x0,x0,x15
staddb w10,[x0]
staddb w10,[x1]
add x1,x1,x13
staddb w10,[x1]
add x1,x1,x15
staddb w10,[x1]
staddb w10,[x2]
add x2,x2,x13
staddb w10,[x2]
add x2,x2,x15
staddb w10,[x2]
.endm
.macro Qk
Qj
Qi
add x6,x6,x13
staddb w10,[x6]
add x6,x6,x15
staddb w10,[x6]
staddb w10,[x7]
add x7,x7,x13
.endm
.macro ZH
Qk
staddb w10,[x7]
add x7,x7,x15
staddb w10,[x7]
.endm
.macro Zr
ldr x0,[x15],#8
.endm
.macro Ze
G 28,28,8
.endm
w26_h0:
.La:
ZN
.Lm:
H 14,.Lr
tst x15,#63
k .Lo
Zr
Zs
n .Lm
br x12
.Lo:
G 14,14,8
c .Lq
.Lv:
ld64b x0,[x15]
a 15,15,64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
staddb w25,[\r]
.endr
G 14,14,8
h .Lv
.Lq:
adds x14,x14,#8
k .Lr
.Lx:
Zr
Zs
n .Lx
.Lr:
br x12
.Lc:
ZN
.Lz:
H 14,.Lt
tst x15,#63
k .LB
Zr
A 0,0,13
Zs
n .Lz
br x12
.LB:
G 14,14,8
c .LC
.LD:
ld64b x0,[x15]
a 15,15,64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
add \r,\r,x13
staddb w25,[\r]
.endr
G 14,14,8
h .LD
.LC:
adds x14,x14,#8
k .Lt
.LF:
Zr
A 0,0,13
Zs
n .LF
.Lt:
br x12
.Lf:
H 1,.Lu
lsr x13,x3,#5
H 13,.Lu
C 13,14
csel x13,x14,x13,hi
F 14,2,1
C 1,14
cset x15,hi
csel x9,x14,x1,hi
M 11,2
N 14,0
N 8,1
N 10,0
.LK:
H 9,.Lw
udiv x16,x11,x9
madd x17,x16,x8,x14
C 17,13
b.hi .Lw
msub x11,x16,x9,x11
M 16,9
M 9,11
M 11,16
M 14,8
M 8,17
eor x10,x10,#1
b .LK
.Lw:
eor x10,x10,x15
cmp x2,x9,lsl #3
b.hi .LL
.Lu:
N 8,1
M 9,1
N 10,0
.LL:
br x12
SYM_END w26_scanzero_postidx_nols64_asm
Zq w26_b15_unfold_z12_1span_dir_asm
ZR .Lg
E 22,4,2
ZO
T 12,.LM
b .Lf
.LM:
Zt 21,.LP,20,104,120,136
.LQ:
ZS .Lfk,.Lfm,.Ly
G 24,24,16
c .LS
.p2align 4
.LU:
Zx .LW,.Lfu,.LX,.Lfy
Zx .LZ,.Lgc,.Lge,.Lgf
G 24,24,16
h .LU
.LS:
adds x24,x24,#16
G 24,24,8
c .Lgg
.Lgh:
Zx .Lgk,.Lgm,.Lgn,.Lgr
G 24,24,8
h .Lgh
.Lgg:
adds x24,x24,#8
k .Lgt
.Lgu:
ZL
n .Lgu
.Lgt:
ZQ .Laa,.LQ,.Lfk,.Lg
.LW:
Z7 19,21,.Lfu
.LZ:
Z7 19,21,.Lgc
.Lgk:
Z7 19,21,.Lgm
.LX:
T 28,.Lfy
b .Le
.Lge:
T 28,.Lgf
b .Le
.Lgn:
T 28,.Lgr
.Le:
ZK
.Lgw:
L 0,22,26
Zd
W 26,26,20
m 2f
F 26,26,21
2:
G 27,27,1
n .Lgw
br x28
.LP:
F 19,0,21
M 20,1
M 24,3
.Lgy:
ZL
n .Lgy
A 0,19,21
Zk 176
ret
SYM_END w26_b15_unfold_z12_1span_dir_asm
Zq w26_b15_unfold_z12_2span_dir_asm
ZR .Lh
J 22,28,4,0
E 22,22,2
E 28,28,2
ZO
T 12,.Lha
b .Lf
.Lha:
Zt 21,.Lhc,20,104,120,136
.Lhe:
ZS .Lhf,.Lhg,.Lae
G 24,24,8
c .Lhh
.p2align 4
.Lhk:
L 0,22,19
L 1,28,19
Zi 19,20
w .Lhm
.Lhn:
O 16,0,1
LF 22,28
K 16,.Lhr
.Lht:
G 24,24,8
h .Lhk
.Lhh:
adds x24,x24,#8
k .Lhu
.Lhw:
ZJ
n .Lhw
.Lhu:
ZQ .Laf,.Lhe,.Lhf,.Lh
.Lhm:
Z7 19,21,.Lhn
.Lhr:
ZK
.Lhy:
L 0,22,26
Zd
L 0,28,26
Zw
W 26,26,20
m 3f
F 26,26,21
3:
G 27,27,1
n .Lhy
b .Lht
.Lhc:
F 19,0,21
M 20,1
M 24,3
.Lka:
ZJ
n .Lka
A 0,19,21
Zk 176
ret
SYM_END w26_b15_unfold_z12_2span_dir_asm
Zq w26_b15_unfold_z3_all1_dir_asm
Q1 .Lkc
E 24,4,2
N 14,12
T 12,.Lke
b .Lf
.Lke:
Zt 29,.Lkf,22,112,128,144
.Lkg:
Zy .Lkh
Ze
c .Lkk
.p2align 4
.Lkm:
ZW 19,24,.Lkn,.Lkr
Zj 20,24,.Lkt,.Lku
Zj 21,24,.Lkw,.Lky
K 16,.Lma
.Lmc:
Ze
h .Lkm
.Lkk:
adds x28,x28,#8
k .Lme
.Lmf:
ZA
G 28,28,1
n .Lmf
.Lme:
ZY
ZX .Lkg
ZZ .Lkh,.Lkc
.Lkn:
Z7 19,29,.Lkr
.Lkt:
Z7 20,29,.Lku
.Lkw:
Z7 21,29,.Lky
.Lma:
r 19,20,200
R 21,216
Z_
N 30,8
.Lmg:
ZA
G 30,30,1
n .Lmg
y 19,20,200
Y 21,216
b .Lmc
.Lkf:
Q0
.Lmh:
ZA
G 28,28,1
n .Lmh
Q2
SYM_END w26_b15_unfold_z3_all1_dir_asm
Zq w26_b15_unfold_z3_r0_2s_dir_asm
ZG .Lmk,.Lmm,17,24,26,27,.Lmn,.Lmr
Zy .Lmt
Ze
c .Lmu
.p2align 4
.Lmw:
Qp 19,17,24,.Lmy,.Lna
Zj 20,26,.Lnc,.Lne
Zj 21,27,.Lnf,.Lng
K 16,.Lnh
.Lnk:
Ze
h .Lmw
Q6 R0,.Lmr,.Lmt,.Lmu,.Lnm,.Lnm,.Lnn,.Lmk,.Lmy,.Lna,.Lnc,.Lne,.Lnf,.Lng,.Lnh,.Lnk,.Lnr,.Lmn,.Lnt
SYM_END w26_b15_unfold_z3_r0_2s_dir_asm
Zq w26_b15_unfold_z3_r2_2s_dir_asm
ZG .Lnu,.Lnw,26,27,17,24,.Lny,.Lra
Zy .Lrc
Ze
c .Lre
.p2align 4
.Lrf:
ZW 19,26,.Lrg,.Lrh
Zj 20,27,.Lrk,.Lrm
Qq 21,17,24,.Lrn,.Lrr
K 16,.Lrt
.Lru:
Ze
h .Lrf
Q6 R2,.Lra,.Lrc,.Lre,.Lrw,.Lrw,.Lry,.Lnu,.Lrg,.Lrh,.Lrk,.Lrm,.Lrn,.Lrr,.Lrt,.Lru,.Lta,.Lny,.Ltc
SYM_END w26_b15_unfold_z3_r2_2s_dir_asm
.macro ZF a,b,c
ld64b x0,[\c]
st64b x0,[\a]
stp x1,x0,[\b,#-16]!
stp x3,x2,[\b,#-16]!
stp x5,x4,[\b,#-16]!
stp x7,x6,[\b,#-16]!
add \c,\c,#64
add \a,\a,#64
.endm
.macro ZI
ZF x19,x20,x21
ZF x22,x23,x24
.endm
.p2align 4
.globl w25_b15_snap_2par_ls64_asm
w25_b15_snap_2par_ls64_asm:
cbz x4,.L00
stp x19,x20,[sp,#-64]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
mov x19,x0
add x20,x0,x4,lsl #4
mov x21,x1
mov x22,x2
add x23,x2,x4,lsl #4
mov x24,x3
mov x25,x4
subs x25,x25,#64
b.lo .L01
.p2align 4
.L02:
.rept 8
ZI
.endr
subs x25,x25,#64
b.hs .L02
.L01:
adds x25,x25,#64
b.eq .Li
subs x25,x25,#8
b.lo .L03
.L04:
ZI
subs x25,x25,#8
b.hs .L04
.L03:
adds x25,x25,#8
b.eq .Li
.L05:
ldr x0,[x21],#8
str x0,[x19],#8
str x0,[x20,#-8]!
ldr x1,[x24],#8
str x1,[x22],#8
str x1,[x23,#-8]!
subs x25,x25,#1
b.ne .L05
.Li:
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#64
.L00:
ret
.macro Qs a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ld64b x8,[\a]
adds \b,\b,x8
adcs \c,\c,x9
adcs \d,\d,x10
adcs \e,\e,x11
adcs \f,\f,x12
adcs \g,\g,x13
adcs \h,\h,x14
adcs \i,\i,x15
add \a,\a,#64
ld64b x8,[\a]
adcs \j,x8,xzr
adcs \k,x9,xzr
adcs \m,x10,xzr
adcs \n,x11,xzr
adcs \p,x12,xzr
adc \q,x13,xzr
.endm
.macro Zo a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ld64b x8,[\a]
adds \b,\b,x8
adcs \c,\c,x9
adcs \d,\d,x10
adcs \e,\e,x11
adcs \f,\f,x12
adcs \g,\g,x13
adcs \h,\h,x14
adcs \i,\i,x15
add \a,\a,#64
ld64b x8,[\a]
adcs \j,\j,x8
adcs \k,\k,x9
adcs \m,\m,x10
adcs \n,\n,x11
adcs \p,\p,x12
adc \q,\q,x13
.endm
.macro Qt a,b,c,d,e,f,g,h,i,j,k,m,n,p
ldp x14,x17,[x28],#112
ldp x15,x16,[x29,#0]
umulh x12,x14,x15
add x26,x26,x12
umulh x12,x17,x16
add x26,x26,x12
ubfx x15,x14,#0,#50
lsr x25,x14,#50
ldr x16,[x30,#0]
add x16,x16,x15,lsl #7
Qs x16,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
.endm
.macro Zp a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r,s,t
ldp x14,x17,[x28,#\a]
ldp x15,x16,[x29,#\b]
umulh x12,x14,x15
add x26,x26,x12
umulh x12,x17,x16
add x26,x26,x12
ubfx x15,x14,#0,#50
lsr x14,x14,#50
orr x25,x25,x14,lsl #\d
ldr x16,[x30,#\c]
add x16,x16,x15,lsl #7
Zo x16,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s,\t
.endm
.macro Qu a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r,s
ldp x14,x17,[x28,#\a]
ldp x15,x16,[x29,#\b]
umulh x12,x14,x15
add x26,x26,x12
umulh x12,x17,x16
add x26,x26,x12
ubfx x15,x14,#0,#50
lsr x25,x14,#50
ldr x16,[x30,#\c]
add x16,x16,x15,lsl #7
Zo x16,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r,\s
.endm
.macro Zh a,b,c,d,e,f,g,h,i,j,k,m,n,p,q,r
ubfx x15,x17,#0,#50
lsr x14,x17,#50
orr x25,x25,x14,lsl #\b
ldr x16,[x30,#\a]
add x16,x16,x15,lsl #7
Zo x16,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q,\r
.endm
.macro Qv a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ubfx x15,x17,#0,#50
lsr x25,x17,#50
ldr x16,[x30,#\a]
add x16,x16,x15,lsl #7
Zo x16,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q
.endm
.macro ZE a,b,c,d,e,f,g,h,i,j,k,m,n,p,q
ldr x16,[x30,#\a]
add x16,x16,x25,lsl #7
Zo x16,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p,\q
.endm
.macro Zc a,b,c,d,e,f,g,h,i,j,k,m,n,p
mov x26,#32
Qt \a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zh 8,9,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zp -96,16,16,18,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zh 24,27,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zp -80,32,32,36,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
ZE 112,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Qv 40,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zp -64,48,48,9,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zh 56,19,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zp -48,64,64,29,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zh 72,39,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
ZE 120,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Qu -32,80,80,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zh 88,10,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zp -16,96,96,20,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
Zh 104,30,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
ZE 128,\a,\b,\c,\d,\e,\f,\g,\h,\i,\j,\k,\m,\n,\p
lsr x26,x26,#56
add x16,x29,#128
add x16,x16,x26,lsl #7
ld64b x8,[x16]
subs \a,\a,x8
sbcs \b,\b,x9
sbcs \c,\c,x10
sbcs \d,\d,x11
sbcs \e,\e,x12
sbcs \f,\f,x13
sbcs \g,\g,x14
sbcs \h,\h,x15
add x16,x16,#64
ld64b x8,[x16]
sbcs \i,\i,x8
sbcs \j,\j,x9
sbcs \k,\k,x10
sbcs \m,\m,x11
sbcs \n,\n,x12
sbc \p,\p,x13
stp \a,\b,[x27],#16
stp \c,\d,[x27],#16
stp \e,\f,[x27],#16
.endm
.p2align 4
.globl w25_crt14_p51_priv50_u384_ls64_asm
w25_crt14_p51_priv50_u384_ls64_asm:
cbz x1,.L06
sub sp,sp,#128
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
str x1,[sp,#96]
mov x27,x0
mov x28,x2
mov x29,x3
mov x30,x4
mov x0,xzr
mov x1,xzr
mov x2,xzr
mov x3,xzr
mov x4,xzr
mov x5,xzr
mov x6,xzr
mov x7,xzr
ldr x16,[sp,#96]
cmp x16,#7
b.lo .Lw25c_t1_chk
.p2align 4
.Lw25c_w:
Zc x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24
Zc x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5
Zc x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22
Zc x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1,x2,x3
Zc x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7,x19,x20
Zc x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24,x0,x1
Zc x19,x20,x21,x22,x23,x24,x0,x1,x2,x3,x4,x5,x6,x7
ldr x16,[sp,#96]
sub x16,x16,#7
str x16,[sp,#96]
cmp x16,#7
b.hs .Lw25c_w
.Lw25c_t1_chk:
ldr x16,[sp,#96]
cbz x16,.L07
.L08:
Zc x0,x1,x2,x3,x4,x5,x6,x7,x19,x20,x21,x22,x23,x24
mov x0,x6
mov x1,x7
mov x2,x19
mov x3,x20
mov x4,x21
mov x5,x22
mov x6,x23
mov x7,x24
ldr x16,[sp,#96]
subs x16,x16,#1
str x16,[sp,#96]
b.ne .L08
.L07:
stp x0,x1,[x27,#0]
stp x2,x3,[x27,#16]
stp x4,x5,[x27,#32]
stp x6,x7,[x27,#48]
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp,#0]
add sp,sp,#128
.L06:
ret
.macro Q7 a,b
add \a,\a,\b,lsl #6
ld64b x8,[\a]
add x0,x26,x8
add x1,x26,x9
add x2,x26,x10
add x3,x26,x11
add x4,x26,x12
add x5,x26,x13
add x6,x26,x14
.endm
.macro Z3 a,b
add x\a,x\a,x\b,lsl #6
ld64b x8,[x\a]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
.endm
.macro Z2 a,b
ldp x8,x9,[x30,#\b]
umulh x16,x\a,x9
msub x\a,x16,x8,x\a
.endm
.p2align 4
.globl w25_pack14_p51_priv47_u384_ls64_asm
w25_pack14_p51_priv47_u384_ls64_asm:
cbz x2,.L09
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x7,x2
mov x27,x0
mov x28,x1
mov x29,x3
mov x30,x4
.p2align 4
.Lw25p_w:
ldp x0,x1,[x28],#48
ldp x2,x3,[x28,#-32]
ldp x4,x5,[x28,#-16]
ubfx x26,x0,#0,#55
extr x19,x1,x0,#55
and x19,x19,#0x7fffffffffff
extr x20,x2,x1,#38
and x20,x20,#0x7fffffffffff
extr x21,x3,x2,#21
and x21,x21,#0x7fffffffffff
ubfx x22,x3,#4,#47
extr x23,x4,x3,#51
and x23,x23,#0x7fffffffffff
extr x24,x5,x4,#34
and x24,x24,#0x7fffffffffff
lsr x25,x5,#17
ldp x16,x17,[x29,#0]
Q7 x16,x19
Z3 17,20
ldp x16,x17,[x29,#16]
Z3 16,21
Z3 17,22
ldp x16,x17,[x29,#32]
Z3 16,23
Z3 17,24
ldp x16,x17,[x29,#48]
Z3 16,25
Z2 0,0
Z2 1,16
Z2 2,32
Z2 3,48
Z2 4,64
Z2 5,80
Z2 6,96
stp x0,x1,[x27],#112
stp x2,x3,[x27,#-96]
stp x4,x5,[x27,#-80]
str x6,[x27,#-64]
Q7 x17,x19
ldp x16,x17,[x29,#64]
Z3 16,20
Z3 17,21
ldp x16,x17,[x29,#80]
Z3 16,22
Z3 17,23
ldp x16,x17,[x29,#96]
Z3 16,24
Z3 17,25
Z2 0,112
Z2 1,128
Z2 2,144
Z2 3,160
Z2 4,176
Z2 5,192
Z2 6,208
stp x0,x1,[x27,#-56]
stp x2,x3,[x27,#-40]
stp x4,x5,[x27,#-24]
str x6,[x27,#-8]
subs x7,x7,#1
b.ne .Lw25p_w
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp,#0]
add sp,sp,#112
.L09:
ret
.p2align 4
.globl _w26_b15_apply_c3_fused_ls64_asm
_w26_b15_apply_c3_fused_ls64_asm:
subs x14,x1,x0
b.ls .L2
mov w10,w2
mov x13,x3
mov x15,x4
mov x9,x0
subs x14,x14,#1024
b.lo .L0a
.L0b:
.rept 16
ld64b x0,[x9]
ZH
.endr
subs x14,x14,#1024
b.hs .L0b
.L0a:
adds x14,x14,#1024
b.eq .L2
subs x14,x14,#64
b.lo .L0c
.L0d:
ld64b x0,[x9]
ZH
subs x14,x14,#64
b.hs .L0d
.L0c:
adds x14,x14,#64
b.eq .L2
.L0e:
ldr x0,[x9],#8
staddb w10,[x0]
add x0,x0,x13
staddb w10,[x0]
add x0,x0,x15
staddb w10,[x0]
subs x14,x14,#8
b.ne .L0e
.L2:
ret
.macro Q9 a,b,c
subs x\a,x\b,#\c
.endm
.macro Qh a
.p2align 4
.globl \a
\a:
.endm
.macro Z0 a,c,e
add x\a,x\c,#\e
.endm
.macro Z1 a,c,e
orr x\a,x\c,x\e
.endm
.macro Z9 a,c,e
ldp x\a,x\c,[x8,#\e]
.endm
.macro Z4 a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro Z5 a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro Qg f
stp x29,x30,[sp,#-\f]!
Z4 19,20,16
Z4 21,22,32
Z4 23,24,48
Z4 25,26,64
Z4 27,28,80
.endm
.macro Qe f
Z5 27,28,80
Z5 25,26,64
Z5 23,24,48
Z5 21,22,32
Z5 19,20,16
ldp x29,x30,[sp],#\f
.endm
.macro Qd
Z1 0,0,1
Z1 2,2,3
Z1 4,4,5
Z1 6,6,7
Z1 0,0,2
Z1 4,4,6
.endm
.macro Zm
Qd
Z1 16,0,4
.endm
.macro Qr
Qd
Z1 0,0,4
Z1 16,16,0
.endm
.macro Zg p
ld64b x0,[x\p]
Qr
.endm
.macro SZ_MT p
st64b x20,[x\p]
.endm
.macro SZ_MA p
Z0 \p,\p,768
.endm
.macro Za q,a,c,e,f
\q \a
\q \c
\q \e
\q \f
.endm
.macro Q8 q
Za \q,8,9,10,11
Za \q,12,13,14,15
Za \q,19,28,29,30
.endm
.macro Z8 h,y
ld64b x0,[x8]
Zm
Zg 9
Zg 10
Zg 11
Za MO,12,13,14,15
Za MO,19,28,29,30
tst x16,#0x8080808080808080
b.ne \h
\y:
Q8 SZ_MT
Q8 SZ_MA
.endm
.macro Zb g,o
and x16,x\g,#0x8080808080808080
cbz x16,1f
2:
rbit x13,x16
clz x13,x13
add x14,x8,x12
Z0 14,14,\o
add x14,x14,x13,lsr #3
str w14,[x10,x11,lsl #2]
Z0 11,11,1
sub x13,x16,#1
ands x16,x16,x13
b.ne 2b
1:
.endm
.macro Qb
Zb 0,0
Zb 1,8
Zb 2,16
Zb 3,24
Zb 4,32
Zb 5,40
Zb 6,48
Zb 7,56
.endm
.macro SZ_L a,c,k
\a:
adr x16,\c
mov x0,x8
mov x1,#\k
b .L0f
.endm
.macro Qc a,c,e,f
stp xzr,xzr,[x8,#\a]
stp xzr,xzr,[x8,#\c]
stp xzr,xzr,[x8,#\e]
stp xzr,xzr,[x8,#\f]
.endm
.macro Qa a
\a -448,-432,-416,-400
\a -384,-368,-352,-336
\a -320,-304,-288,-272
\a -256,-240,-224,-208
\a -192,-176,-160,-144
\a -128,-112,-96,-80
\a -64,-48,-32,-16
\a 0,16,32,48
\a 64,80,96,112
\a 128,144,160,176
\a 192,208,224,240
\a 256,272,288,304
\a 320,336,352,368
\a 384,400,416,432
\a 448,464,480,496
.endm
.macro Zl h,y
Z9 0,1,-512
Z9 2,3,-496
Z9 4,5,-480
Z9 6,7,-464
Zm
Qa NO
tst x16,#0x8080808080808080
b.ne \h
\y:
Qc -512,-496,-480,-464
Qa NZ
Z0 8,8,1024
.endm
.macro Zn a,c
\a:
adr x15,\c
b .L0g
.endm
.macro SZ_AC8
Z9 0,1,0
Z9 2,3,16
Z9 4,5,32
Z9 6,7,48
.endm
.macro SZ_LD8
ld64b x0,[x8]
.endm
.macro Qf u
5:
\u
Z1 13,0,1
Z1 14,2,3
Z1 16,4,5
Z1 13,13,14
Z1 14,6,7
Z1 16,16,14
Z1 16,16,13
tst x16,#0x8080808080808080
b.eq 6f
Qb
6:
Z0 8,8,64
Q9 9,9,1
b.ne 5b
.endm
Qh w27_scanzero_12x8_ls64_asm
.macro Z6 a
Q9 17,17,\a
.endm
.macro Zf a
adds x17,x17,\a
.endm
cbz x0,.Lj
cbz x1,.Lj
Qg 192
sub x4,x3,x0
Z4 2,4,96
str xzr,[sp,#112]
mov x17,x1
.irp k,20,21,22,23,24,25,26,27
mov x\k,#0
.endr
mov x8,x0
Z6 12
b.lo .L0h
Z0 9,8,64
Z0 10,9,64
Z0 11,10,64
Z0 12,11,64
Z0 13,12,64
Z0 14,13,64
Z0 15,14,64
Z0 19,15,64
Z0 28,19,64
Z0 29,28,64
Z0 30,29,64
Z6 84
b.lo .L0i
.p2align 4
.L0j:
Z8 .Lsz27_h0,.Lsz27_r0
Z8 .Lsz27_h1,.Lsz27_r1
Z8 .Lsz27_h2,.Lsz27_r2
Z8 .Lsz27_h3,.Lsz27_r3
Z8 .Lsz27_h4,.Lsz27_r4
Z8 .Lsz27_h5,.Lsz27_r5
Z8 .Lsz27_h6,.Lsz27_r6
Z8 .Lsz27_h7,.Lsz27_r7
Z6 96
b.hs .L0j
.L0i:
Zf #84
b.lo .L0k
.p2align 4
.L0l:
Z8 .Lsz27_h8,.Lsz27_r8
Z6 12
b.hs .L0l
.L0k:
Zf #12
b.eq .L0
Z6 8
b.lo .L0m
ld64b x0,[x8]
Zm
Zg 9
Zg 10
Zg 11
Za MO,12,13,14,15
tst x16,#0x8080808080808080
b.ne .Lsz27_c18
.L0n:
Za SZ_MT,8,9,10,11
Za SZ_MT,12,13,14,15
Z0 8,8,512
cbz x17,.L0
b .Ld
.L0h:
Zf #12
b.eq .L0
b .Ld
.L0m:
Zf #8
b.eq .L0
.Ld:
SZ_LD8
Zm
tst x16,#0x8080808080808080
b.ne .L0o
.L0p:
SZ_MT 8
Z0 8,8,64
Z6 1
b.ne .Ld
.L0:
ldr x0,[sp,#112]
Qe 192
ret
.Lj:
mov x0,#0
ret
SZ_L .Lsz27_h0,.Lsz27_r0,12
SZ_L .Lsz27_h1,.Lsz27_r1,12
SZ_L .Lsz27_h2,.Lsz27_r2,12
SZ_L .Lsz27_h3,.Lsz27_r3,12
SZ_L .Lsz27_h4,.Lsz27_r4,12
SZ_L .Lsz27_h5,.Lsz27_r5,12
SZ_L .Lsz27_h6,.Lsz27_r6,12
SZ_L .Lsz27_h7,.Lsz27_r7,12
SZ_L .Lsz27_h8,.Lsz27_r8,12
SZ_L .Lsz27_c18,.L0n,8
.L0o:
adr x16,.L0p
mov x0,x8
mov x1,#1
.L0f:
Z4 8,9,120
Z4 10,11,136
Z4 12,13,152
Z4 14,16,168
mov x8,x0
mov x9,x1
Z5 10,12,96
ldr x11,[sp,#112]
Qf SZ_LD8
str x11,[sp,#112]
Z5 14,16,168
Z5 12,13,152
Z5 10,11,136
Z5 8,9,120
br x16
Qh w27_scanzero_64l_nols64_asm
cbz x0,.Lk
cbz x1,.Lk
Qg 112
sub x12,x3,x0
mov x10,x2
mov x11,#0
mov x17,x1
Z0 8,0,512
Z6 64
b.lo .L0q
.p2align 4
.L0r:
Zl .Lsz27_c24,.Lsz27_c25
Zl .Lsz27_c26,.Lsz27_c27
Zl .Lsz27_c28,.Lsz27_c29
Zl .Lsz27_c30,.Lsz27_c31
Z6 64
b.hs .L0r
.L0q:
Zf #64
Z6 16
b.lo .L0s
.p2align 4
.L0t:
Zl .Lsz27_c34,.Lsz27_c35
Z6 16
b.hs .L0t
.L0s:
sub x8,x8,#512
Zf #16
b.eq .L0u
.L0v:
SZ_AC8
Zm
tst x16,#0x8080808080808080
b.ne .L0w
.L0x:
Qc 0,16,32,48
Z0 8,8,64
Z6 1
b.ne .L0v
.L0u:
mov x0,x11
Qe 112
ret
.Lk:
mov x0,#0
ret
Zn .Lsz27_c24,.Lsz27_c25
Zn .Lsz27_c26,.Lsz27_c27
Zn .Lsz27_c28,.Lsz27_c29
Zn .Lsz27_c30,.Lsz27_c31
Zn .Lsz27_c34,.Lsz27_c35
.L0g:
Z4 8,9,96
sub x8,x8,#512
mov x9,#16
Qf SZ_AC8
Z5 8,9,96
br x15
.L0w:
SZ_AC8
Qb
b .L0x
.macro W9_HD p1
.p2align 4
.globl w9_\p1
w9_\p1:
.L_w9_\p1:
.endm
.macro W9_Td_ls64
add x9,x9,#64
ld64b x0,[x9]
br x0
.endm
.macro W9_Td_nols64
add x9,x9,#64
ldp x0,x1,[x9]
ldp x2,x3,[x9,#16]
ldp x4,x5,[x9,#32]
ldp x6,x7,[x9,#48]
br x0
.endm
.macro W9_Td_v80
W9_Td_nols64
.endm
.macro W9_Te_ls64
br x29
.endm
.macro W9_Te_nols64
br x29
.endm
.macro W9_Te_v80
br x29
.endm
.macro W9_1L o,a,b
\o \a,x24,\a
\o \b,x25,\b
ldadd x21,x0,[\a]
str \b,[x0]
.endm
.macro W9_1V o,a,b
\o \a,x24,\a
\o \b,x25,\b
ldr x0,[\a]
add x8,x0,#8
str x8,[\a]
str \b,[x0]
.endm
.macro W9_2L o,a,b,c
\o \a,x24,\a
mov x8,#16
ldadd x8,x0,[\a]
\o \b,x25,\b
\o \c,x25,\c
stp \b,\c,[x0]
.endm
.macro W9_2V o,a,b,c
\o \a,x24,\a
ldr x0,[\a]
add x8,x0,#16
str x8,[\a]
\o \b,x25,\b
\o \c,x25,\c
stp \b,\c,[x0]
.endm
.macro W9_3L o,a,b,c,d
\o \a,x24,\a
mov x8,#24
ldadd x8,x0,[\a]
\o \b,x25,\b
\o \c,x25,\c
\o \d,x25,\d
stp \b,\c,[x0]
str \d,[x0,#16]
.endm
.macro W9_3V o,a,b,c,d
\o \a,x24,\a
ldr x0,[\a]
add x8,x0,#24
str x8,[\a]
\o \b,x25,\b
\o \c,x25,\c
\o \d,x25,\d
stp \b,\c,[x0]
str \d,[x0,#16]
.endm
.macro W9_R4 o
\o x2,x25,x2
\o x3,x25,x3
\o x4,x25,x4
\o x5,x25,x5
.endm
.macro W9_4L o
\o x1,x24,x1
mov x8,#32
ldadd x8,x0,[x1]
W9_R4 \o
stp x2,x3,[x0]
stp x4,x5,[x0,#16]
.endm
.macro W9_4V o
\o x1,x24,x1
ldr x0,[x1]
add x8,x0,#32
str x8,[x1]
W9_R4 \o
stp x2,x3,[x0]
stp x4,x5,[x0,#16]
.endm
.macro W9_5L o
\o x1,x24,x1
mov x8,#40
ldadd x8,x0,[x1]
W9_R4 \o
\o x6,x25,x6
stp x2,x3,[x0]
stp x4,x5,[x0,#16]
str x6,[x0,#32]
.endm
.macro W9_5V o
\o x1,x24,x1
ldr x0,[x1]
add x8,x0,#40
str x8,[x1]
W9_R4 \o
\o x6,x25,x6
stp x2,x3,[x0]
stp x4,x5,[x0,#16]
str x6,[x0,#32]
.endm
.macro W9_6L o
\o x1,x24,x1
mov x8,#48
ldadd x8,x0,[x1]
W9_R4 \o
\o x6,x25,x6
\o x7,x25,x7
stp x2,x3,[x0]
stp x4,x5,[x0,#16]
stp x6,x7,[x0,#32]
.endm
.macro W9_6V o
\o x1,x24,x1
ldr x0,[x1]
add x8,x0,#48
str x8,[x1]
W9_R4 \o
\o x6,x25,x6
\o x7,x25,x7
stp x2,x3,[x0]
stp x4,x5,[x0,#16]
stp x6,x7,[x0,#32]
.endm
.macro W9_22L o
mov x8,#16
\o x1,x24,x1
ldadd x8,x0,[x1]
\o x2,x25,x2
\o x3,x25,x3
stp x2,x3,[x0]
\o x4,x24,x4
ldadd x8,x0,[x4]
\o x5,x25,x5
\o x6,x25,x6
stp x5,x6,[x0]
.endm
.macro W9_22V o
W9_2V \o,x1,x2,x3
W9_2V \o,x4,x5,x6
.endm
.macro W9_MX m,s,o,t
W9_HD \s\()_c6\t
W9_6\m \o
W9_T\t
W9_HD \s\()_c5\t
W9_5\m \o
W9_T\t
W9_HD \s\()_c41\t
W9_4\m \o
W9_1\m \o,x6,x7
W9_T\t
W9_HD \s\()_c4\t
W9_4\m \o
W9_T\t
W9_HD \s\()_c32\t
W9_3\m \o,x1,x2,x3,x4
W9_2\m \o,x5,x6,x7
W9_T\t
W9_HD \s\()_c31\t
W9_3\m \o,x1,x2,x3,x4
W9_1\m \o,x5,x6
W9_T\t
W9_HD \s\()_c3\t
W9_3\m \o,x1,x2,x3,x4
W9_T\t
W9_HD \s\()_c22\t
W9_22\m \o
W9_T\t
W9_HD \s\()_c211\t
W9_2\m \o,x1,x2,x3
W9_1\m \o,x4,x5
W9_1\m \o,x6,x7
W9_T\t
W9_HD \s\()_c21\t
W9_2\m \o,x1,x2,x3
W9_1\m \o,x4,x5
W9_T\t
W9_HD \s\()_c2\t
W9_2\m \o,x1,x2,x3
W9_T\t
W9_HD \s\()_c13\t
W9_1\m \o,x1,x2
W9_1\m \o,x3,x4
W9_1\m \o,x5,x6
W9_T\t
W9_HD \s\()_c12\t
W9_1\m \o,x1,x2
W9_1\m \o,x3,x4
W9_T\t
W9_HD \s\()_c11\t
W9_1\m \o,x1,x2
W9_T\t
.endm
.macro W9_ML s,o,t
W9_MX L,\s,\o,\t
.endm
.macro W9_MV s,o,t
W9_MX V,\s,\o,\t
.endm
W9_ML p,add,d_ls64
W9_ML p,add,e_ls64
W9_ML n,sub,d_ls64
W9_ML n,sub,e_ls64
W9_ML p,add,d_nols64
W9_ML p,add,e_nols64
W9_ML n,sub,d_nols64
W9_ML n,sub,e_nols64
W9_MV p,add,d_v80
W9_MV p,add,e_v80
W9_MV n,sub,d_v80
W9_MV n,sub,e_v80
.p2align 4
.globl w9_polx_7d_get_stub_ptr
w9_polx_7d_get_stub_ptr:
cmp x0,#167
b.hi .Lw9_bad
adr x2,.Lw9_jt
ldrsw x3,[x2,x0,lsl #2]
add x0,x2,x3
ret
.Lw9_bad:
mov x0,#0
ret
.macro W9_JT s,t
.long .L_w9_\s\()_c6\t-.Lw9_jt,.L_w9_\s\()_c5\t-.Lw9_jt,.L_w9_\s\()_c41\t-.Lw9_jt,.L_w9_\s\()_c4\t-.Lw9_jt,.L_w9_\s\()_c32\t-.Lw9_jt,.L_w9_\s\()_c31\t-.Lw9_jt,.L_w9_\s\()_c3\t-.Lw9_jt
.long .L_w9_\s\()_c22\t-.Lw9_jt,.L_w9_\s\()_c211\t-.Lw9_jt,.L_w9_\s\()_c21\t-.Lw9_jt,.L_w9_\s\()_c2\t-.Lw9_jt,.L_w9_\s\()_c13\t-.Lw9_jt,.L_w9_\s\()_c12\t-.Lw9_jt,.L_w9_\s\()_c11\t-.Lw9_jt
.endm
.p2align 2
.Lw9_jt:
W9_JT p,d_ls64
W9_JT p,e_ls64
W9_JT n,d_ls64
W9_JT n,e_ls64
W9_JT p,d_nols64
W9_JT p,e_nols64
W9_JT n,d_nols64
W9_JT n,e_nols64
W9_JT p,d_v80
W9_JT p,e_v80
W9_JT n,d_v80
W9_JT n,e_v80
