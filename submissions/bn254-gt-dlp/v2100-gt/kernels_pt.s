.arch armv8.7-a+ls64
.text
.macro A p1,p2
mov x\p1,x\p2
.endm
.macro C p1,p2,p3
ldp x\p1,x\p2,[sp,#\p3]
.endm
.macro E p1,p2,p3
stp x\p1,x\p2,[sp,#\p3]
.endm
.macro F p1,p2,p3,p4
ldp x\p1,x\p2,[x\p3,#\p4]
.endm
.macro G p1,p2
ldr x\p1,[sp,#\p2]
.endm
.macro I p1,p2,p3
sub x\p1,x\p2,#\p3
.endm
.macro K p1
mov x\p1,xzr
.endm
.macro L p1,p2,p3,p4
stp x\p1,x\p2,[x\p3,#\p4]
.endm
.macro M p1,p2
str x\p1,[sp,#\p2]
.endm
.macro N p1,p2
add x\p1,sp,#\p2
.endm
.macro O p1,p2,p3
ccmp x\p1,x\p2,#\p3,eq
.endm
.macro P p1,p2
csel x\p1,xzr,x\p2,lo
.endm
.macro R p1,p2,p3
orr x\p1,x\p2,x\p3
.endm
.macro T p1,p2
sbcs xzr,x\p1,x\p2
.endm
.macro U p1,p2
mov w\p1,#\p2
.endm
.macro W p1,p2
cmp x\p1,x\p2
.endm
.macro X p1,p2,p3
ldp x\p1,x\p2,[x\p3]
.endm
.macro Y p1,p2,p3,p4
extr x\p1,x\p2,x\p3,#\p4
.endm
.macro Z p1,p2
cmp x\p1,#\p2
.endm
.macro Aa p1,p2,p3
umulh x\p1,x\p2,x\p3
.endm
.macro Ab p1,p2,p3
ldur x\p1,[x\p2,#\p3]
.endm
.macro Ac p1,p2,p3
subs x\p1,x\p2,x\p3
.endm
.macro Ad p1,p2,p3
adds x\p1,x\p2,x\p3
.endm
.macro Ae p1,p2,p3
mul x\p1,x\p2,x\p3
.endm
.macro Af p1,p2,p3
ldp x\p1,x\p2,[sp],#\p3
.endm
.macro Ag p1,p2
cmp w\p1,#\p2
.endm
.macro Ah p1,p2,p3
adc x\p1,x\p2,x\p3
.endm
.macro Ai p1
mov w\p1,wzr
.endm
.macro Aj p1,p2,p3,p4
str x\p1,[x\p2,w\p3,uxtw #\p4]
.endm
.macro Ak p1,p2,p3
lsr x\p1,x\p2,#\p3
.endm
.macro Al p1,p2,p3
stp x\p1,x\p2,[sp,#\p3]!
.endm
.macro Am p1,p2,p3
add w\p1,w\p2,#\p3
.endm
.macro An p1,p2
ldr w\p1,[sp,#\p2]
.endm
.macro Ao p1,p2,p3
sbc x\p1,x\p2,x\p3
.endm
.macro Ap p1
sub sp,sp,#\p1
.endm
.macro Ar p1
add sp,sp,#\p1
.endm
.macro CM
bl fp_mul
.endm
.macro CN
bl fp_add
.endm
.macro CO
A 2,0
A 3,1
.endm
.macro CP
A 4,23
A 5,22
.endm
.macro CQ
bl fp_sub
.endm
.macro CR
bl fp_sqr
.endm
.macro CS
I 4,29,224
.endm
.macro CT
A 4,22
.endm
.macro CU
A 4,19
.endm
.macro CV
C 20,19,64
C 22,21,48
C 24,23,32
C 26,25,16
.endm
.macro CW
bl fp_from_mont
.endm
.macro CX
A 2,19
.endm
.macro CY
bl u128_mod_small
.endm
.macro CZ
I 2,29,224
.endm
.macro C0
A 2,20
.endm
.macro C1
bl fp2_mul
.endm
.macro C2
A 4,21
.endm
.macro C3
A 2,25
.endm
.macro C4
A 0,25
.endm
.macro C5
A 5,22
.endm
.macro C6
A 3,22
.endm
.macro C7
A 2,22
.endm
.macro C8
A 2,24
.endm
.macro C9
bl fp2_sqr
.endm
.macro C_
A 1,20
.endm
.macro Da
A 1,19
.endm
.macro Db
I 8,29,48
.endm
.macro Dc
A 2,23
.endm
.macro Dd
mov x29,sp
.endm
.macro De
bl fp_half
.endm
.macro Df
I 0,29,48
.endm
.macro Dg
bl u128_div3
.endm
.macro Dh
A 3,21
.endm
.macro Di
A 0,27
.endm
.macro Dj
A 25,0
.endm
.macro Dk
E 26,25,32
E 24,23,48
E 22,21,64
.endm
.macro Dl
A 2,21
.endm
.macro Dm
A 3,24
.endm
.macro Dn
A 0,24
.endm
.macro Do
A 19,0
.endm
.macro Dp
mov x8,#-1
.endm
.macro Dq
A 5,20
.endm
.macro Dr
R 8,0,1
.endm
.macro Ds
bl fp_inv_std
.endm
.macro Dt
Af 29,30,80
.endm
.macro Du
A 3,25
.endm
.macro Dv
A 21,0
.endm
.macro Dw
A 4,27
.endm
.macro Dx
K 0
K 1
.endm
.macro Dy
bl u128_rem_66
.endm
.macro Dz
A 24,1
.endm
.macro DA
A 24,0
.endm
.macro DB
A 0,19
.endm
.macro DC
A 3,26
.endm
.macro DD
A 22,1
.endm
.macro DE
A 3,19
.endm
.macro DF
A 1,28
.endm
.macro DG
A 26,1
.endm
.macro DH
A 0,22
.endm
.macro DI
A 1,26
.endm
.macro DJ
A 2,27
.endm
.macro DK
bl fp_pow
.endm
.macro DL
C 22,21,64
C 24,23,48
C 26,25,32
Af 29,30,96
.endm
.macro DM
cbz w0,.LF1I
.endm
.macro DN
A 0,21
.endm
.macro DO
A 20,0
.endm
.macro DP
A 0,20
.endm
.macro DQ
A 1,25
.endm
.macro DR
A 1,27
.endm
.macro DS
A 23,1
.endm
.macro DT
A 1,23
.endm
.macro DU
neg x8,x2
udiv x9,x8,x2
msub x8,x9,x2,x8
.endm
.macro DV
Al 29,30,-96
E 28,27,16
Dd
Dk
E 20,19,80
.endm
.macro DW
A 0,23
.endm
.macro DX
A 25,1
.endm
.macro DY
A 1,21
.endm
.macro DZ
A 3,28
.endm
.macro D_
A 3,23
.endm
.macro Ea
L 20,21,29,-48
.endm
.macro Eb
Ae 8,24,24
Aa 9,24,24
W 8,27
T 9,26
.endm
.macro Ec
A 23,0
.endm
.globl w19_fb_roots_p66
.p2align 2
.type w19_fb_roots_p66,@function
w19_fb_roots_p66:
DV
Ap 896
U 26,-1
cbz x3,.LF2m
cbz x4,.LF2m
cbz x5,.LF2m
A 28,6
cbz x6,.LF2m
cbz x7,.LF2m
DD
Z 1,3
b.hi .LF2m
Ec
tbz w23,#0,.LF2m
Z 23,23
sbcs xzr,x22,xzr
b.lo .LF2m
U 8,5
Ai 26
str wzr,[x7]
and x8,x23,x8
Z 8,1
b.ne .LF2m
U 8,2
msub x9,x23,x23,x8
lsl x24,x23,#1
Y 20,22,23,63
Y 11,22,23,62
A 25,3
A 19,2
M 5,184
M 7,152
L 23,22,29,-224
Ae 9,9,23
L 24,20,29,-208
stur wzr,[x29,#-92]
stur wzr,[x29,#-32]
M 4,248
msub x10,x9,x23,x8
Ae 9,10,9
msub x10,x9,x23,x8
Ae 9,10,9
lsl x10,x23,#2
L 10,11,29,-192
msub x8,x9,x23,x8
Ae 8,8,9
mov x9,#-2
madd x9,x8,x23,x9
Ae 8,9,8
I 9,29,248
orr x9,x9,#0x4
M 9,192
stur x8,[x29,#-176]
cbz x22,.LF2e
K 0
U 1,1
b .LF2z
.LF2e:
neg x8,x23
K 1
udiv x9,x8,x23
msub x0,x9,x23,x8
.LF2z:
and x8,x23,#0x7
U 21,16
L 0,1,29,-160
M 8,232
.LF1X:
CO
CP
CN
subs w21,w21,#1
b.ne .LF1X
CZ
CR
CZ
CR
L 0,1,29,-144
I 0,29,224
I 1,29,240
bl fp_sqrt_neg2
DM
F 0,1,29,-240
I 8,29,248
CZ
I 3,29,248
orr x4,x8,#0x4
stur xzr,[x29,#-248]
E 0,1,168
bl cornacchia_neg2_artin19
DM
ldp w8,w9,[x29,#-248]
orr w8,w8,w9
cbz w8,.LF1I
DW
A 1,22
U 2,3
CY
A 26,0
cbz x0,.LF2m
F 0,1,29,-160
CP
M 25,240
CO
CN
F 25,21,29,-144
Z 26,1
E 1,0,288
b.ne .LF2C
orr x0,x24,#0x1
C_
Dg
CS
C3
Dh
CM
E 1,0,272
I 0,29,224
N 1,624
str xzr,[sp,#632]
str xzr,[sp,#624]
bl fp_sqrt_neg3
DM
F 21,20,29,-160
A 4,23
G 24,632
G 25,624
C5
C4
A 1,24
Dl
A 3,20
CQ
Dc
C6
De
E 1,0,64
DN
C_
C3
Dm
CP
E 25,24,32
CN
CO
Dx
CP
CQ
Dc
C6
De
E 1,0,16
b .LF1Q
.LF2C:
adds x0,x23,#1
cinc x1,x22,hs
Dg
CS
C3
Dh
CM
E 1,0,272
stp xzr,xzr,[sp,#32]
stp xzr,xzr,[sp,#16]
stp xzr,xzr,[sp,#64]
.LF1Q:
adds x0,x19,#1
M 26,80
cset w1,hs
W 0,23
T 1,22
b.lo .LF2f
Dc
C6
Dy
.LF2f:
F 20,19,29,-144
CS
C0
DE
CM
U 8,25
E 1,0,256
CS
Ac 9,8,23
C0
DE
ngc x10,x22
ngcs xzr,x22
csel x0,x8,x9,lo
P 1,10
CM
E 1,0,136
CS
U 0,18
K 1
C0
DE
CM
E 1,0,120
CS
U 0,5
K 1
C0
DE
CM
E 1,0,104
C 1,0,288
CP
CO
CN
subs x8,x23,#3
mov x9,#-1
Ai 26
Ah 9,22,9
E 1,0,88
Y 10,9,8,2
Ak 8,9,2
I 9,29,248
str wzr,[sp,#204]
E 8,10,208
U 8,1
str wzr,[sp,#228]
M 28,160
.LF2l:
ldr w9,[x9]
str w8,[sp,#200]
cbz w9,.LF24
C 20,25,168
tbnz w8,#0,.LF2F
C 2,3,168
Dx
CP
CQ
DO
DX
.LF2F:
DP
DQ
C0
Du
CP
CN
C0
Du
CP
CN
A 2,0
F 0,8,29,-160
A 3,1
CP
A 1,8
CN
A 27,0
A 28,1
CS
C 1,0,120
C0
Du
CM
CO
A 4,23
C 1,0,136
C5
CN
Dv
A 19,1
CS
C 1,0,88
C0
Du
CM
CO
A 4,23
C 1,0,104
C5
CQ
CO
CP
DO
Dz
CN
C0
Dm
CP
CN
R 8,27,28
cbz x8,.LF1I
G 8,80
DO
DX
Z 8,1
b.ne .LF2q
C 2,3,32
CS
DP
DQ
CM
Dl
DE
CP
CQ
Dc
C6
De
Dr
cbz x8,.LF1I
CZ
N 3,304
bl cbrt_fp
DM
C 21,19,304
CZ
DN
Da
CW
Dc
C6
Ds
Dr
cbz x8,.LF1I
F 2,3,29,-144
CS
CM
CO
CS
Di
DF
CM
Dj
A 3,1
DN
E 1,25,48
Da
C3
CP
CN
E 0,1,400
C 1,0,64
CS
Dl
DE
CM
C 20,28,16
C3
G 25,48
DA
A 27,1
CS
A 0,28
C_
Du
CM
CO
Dn
DR
CP
CN
E 0,1,416
CS
A 0,28
C_
Dl
DE
CM
Do
A 21,1
G 2,56
C 1,0,64
CS
Du
CM
CO
DB
DY
CP
CN
b .LF1y
.LF2q:
Dx
Dl
DE
CP
CQ
Dc
C6
De
DA
M 28,56
A 28,27
A 27,1
DP
DQ
Dc
C6
De
N 8,304
G 3,56
M 0,512
M 8,8
N 0,496
A 2,28
C2
A 5,19
A 6,20
A 7,25
I 8,29,224
E 24,27,496
M 1,520
str x8,[sp]
bl cbrt_cardano_lucas_p2mod3
DM
C 24,21,320
A 4,23
C 20,19,304
C5
Dn
DY
C8
Dh
CN
C8
Dh
CP
CN
Dv
Dz
Dx
C0
DE
CP
CQ
Dj
A 27,1
DP
Da
C0
DE
CP
CN
E 0,1,400
C4
DR
Dl
Dm
CP
CN
E 0,1,416
C4
DR
Dl
Dm
CP
CQ
.LF1y:
K 28
E 0,1,432
.LF1A:
N 8,400
F 19,21,29,-160
add x8,x8,x28
CP
X 0,1,8
CX
Dh
CN
C 3,2,272
CS
CM
DO
Ag 26,5
DX
b.gt .LF2b
CZ
DP
DQ
CW
C 9,8,240
str x0,[x9,w26,sxtw #3]
str x1,[x8,w26,sxtw #3]
Am 26,26,1
.LF2b:
CZ
DP
DQ
CR
DA
A 27,1
DB
DY
C0
Du
CP
CQ
CS
C8
A 3,27
CM
CX
Dh
CP
CQ
CS
C0
Du
CM
C 27,24,288
CP
C8
A 3,27
CQ
CS
C0
Du
CM
CO
CS
C 1,0,256
CM
C8
A 3,27
CP
CN
CO
Dx
CP
CQ
Dr
cbz x8,.LF1H
CZ
Dj
A 20,1
CW
Dc
C6
bl jacobi_66
Ag 0,1
b.ne .LF1H
G 8,232
Z 8,3
b.ne .LF22
C 3,2,208
CS
C4
C_
DK
CZ
DA
A 27,1
CR
CO
CS
C4
C_
CM
W 1,21
O 0,19,0
b.ne .LF1H
An 8,204
Am 19,8,2
Ag 19,12
b.hi .LF1H
CZ
Dn
DR
mov w20,w8
CW
G 11,184
G 10,160
Am 8,20,1
Ac 9,23,0
str w19,[sp,#204]
Aj 0,11,20,3
Aj 1,10,20,3
Aj 9,11,8,3
Ao 9,22,1
Aj 9,10,8,3
b .LF1H
.LF22:
CZ
N 3,304
C4
C_
bl fp_sqrt
cbz w0,.LF1H
C 9,8,304
R 10,9,8
cbz x10,.LF1H
An 11,228
Ag 11,5
b.gt .LF1H
N 10,528
add x10,x10,w11,sxtw #4
Am 11,11,1
str w11,[sp,#228]
stp x9,x8,[x10]
.LF1H:
add x28,x28,#16
Z 28,48
b.ne .LF1A
G 28,160
.LF24:
G 9,192
An 10,200
Ai 8
tbnz w10,#0,.LF2l
An 8,228
Ag 8,1
b.lt .LF23
G 1,536
G 0,528
subs w21,w8,#1
E 0,1,400
b.eq .LF1Z
An 8,228
N 9,400
N 10,528
add x19,x9,#16
add x20,x10,#16
mov w8,w8
I 24,8,1
.LF1q:
ldp x2,x3,[x20],#16
CS
CM
subs x24,x24,#1
stp x0,x1,[x19],#16
b.ne .LF1q
.LF1Z:
N 8,400
CZ
add x8,x8,w21,uxtw #4
X 0,1,8
CW
Dc
C6
Ds
Dr
cbz x8,.LF23
F 2,3,29,-144
CS
CM
An 27,228
Do
A 20,1
Ag 27,1
b.eq .LF2x
N 8,400
N 9,528
N 10,304
add x8,x8,x21,lsl #4
add x24,x9,x21,lsl #4
add x21,x10,x21,lsl #4
I 25,8,16
.LF28:
ldp x2,x3,[x25],#-16
CS
DB
C_
CM
CZ
CW
ldp x2,x3,[x24],#-16
stp x0,x1,[x21],#-16
CS
DB
C_
CM
sub w27,w27,#1
Do
A 20,1
Ag 27,1
b.gt .LF28
.LF2x:
CZ
DB
C_
CW
An 9,228
G 15,184
K 8
N 10,304
E 0,1,304
mov w9,w9
.LF2d:
An 14,204
Am 11,14,2
Ag 11,12
b.hi .LF2a
add x12,x10,x8,lsl #4
str w11,[sp,#204]
X 13,12,12
Aj 13,15,14,3
Aj 12,28,14,3
Am 14,14,1
Ac 13,23,13
Aj 13,15,14,3
Ao 12,22,12
Aj 12,28,14,3
.LF2a:
add x8,x8,#1
W 9,8
b.ne .LF2d
.LF23:
G 8,152
An 9,204
str w9,[x8]
b .LF2m
.LF1I:
Ai 26
.LF2m:
mov w0,w26
Ar 896
C 20,19,80
C 22,21,64
C 24,23,48
C 26,25,32
C 28,27,16
Af 29,30,96
ret
.p2align 2
.type fp_sqrt_neg2,@function
fp_sqrt_neg2:
Al 29,30,-80
E 24,23,32
X 23,24,0
E 20,19,64
A 19,1
DO
F 0,1,0,64
Dd
A 4,23
A 5,24
E 26,25,16
E 22,21,48
mvn w22,w23
CO
CN
CO
Dx
A 4,23
A 5,24
CQ
Dv
tst x22,#0x3
DD
b.ne .LF2L
adds x8,x23,#1
C0
cinc x9,x24,hs
Y 0,9,8,2
Ak 1,9,2
bl fp_pow_neg2
C0
DA
DS
CR
W 1,22
O 0,21,0
b.ne .LF2P
U 0,1
stp x24,x23,[x19]
b .LF2N
.LF2L:
subs x0,x23,#1
Dp
Ah 1,24,8
.LF2U:
A 8,0
Y 0,1,0,1
Ak 1,1,1
tbz w8,#0,.LF2U
C0
bl fp_pow_neg2
CO
A 4,23
A 5,24
Dj
DG
CN
CO
Dx
A 4,23
A 5,24
CQ
C3
DC
A 4,20
Ec
Dz
CM
CO
DW
A 1,24
C2
C5
A 6,20
A 7,19
CV
Dt
b fp_ts_finish
.LF2P:
Ai 0
.LF2N:
CV
Dt
ret
.p2align 2
.type cornacchia_neg2_artin19,@function
cornacchia_neg2_artin19:
Ap 112
E 28,27,32
E 26,25,48
X 27,26,2
E 29,30,16
N 29,16
E 24,23,64
Ec
E 22,21,80
A 21,2
DD
E 20,19,96
A 19,4
A 20,3
CW
Y 8,26,27,1
Ak 9,26,1
Ac 10,27,0
Ao 11,26,1
W 8,0
T 9,1
csel x1,x11,x1,lo
csel x8,x10,x0,lo
cbz x26,.LF2Q
R 9,8,1
cbz x9,.LF2Q
Di
A 2,26
.LF2W:
DX
A 24,8
cbnz x1,.LF30
Ae 8,24,25
Aa 9,24,24
Ae 10,24,24
add x9,x9,x8
add x8,x9,x8
W 10,27
T 8,26
b.lo .LF26
.LF30:
A 1,2
C8
Du
Dy
A 8,0
cbz x25,.LF2V
R 9,8,1
Dn
C3
cbnz x9,.LF2W
.LF2V:
Dn
b .LF2K
.LF2Q:
Di
.LF2K:
R 9,8,1
A 24,8
cbz x9,.LF1J
.LF26:
Eb
b.hs .LF1o
.LF2D:
Ac 10,27,8
K 25
Ao 11,26,9
tbnz w10,#0,.LF1J
Y 12,11,10,3
cbz x12,.LF1s
clz x13,x12
U 14,65
sub x13,x14,x13
U 14,1
Ak 13,13,1
lsl x14,x14,x13
.LF2h:
A 13,14
udiv x14,x12,x14
add x14,x14,x13
Ak 14,14,1
W 14,13
b.lo .LF2h
lsl x28,x13,#1
b .LF1C
.LF1o:
Eb
b.lo .LF2D
udiv x8,x0,x24
msub x8,x8,x24,x0
Dn
A 24,8
cbz x8,.LF1J
b .LF1o
.LF1s:
K 28
.LF1C:
Y 10,11,10,1
Ak 11,11,1
sub w12,w28,#19
M 19,8
.LF1B:
add x28,x28,#1
Am 12,12,1
Ae 13,28,28
Aa 14,28,28
W 10,13
T 11,14
b.hs .LF1B
neg w19,w12
I 13,28,1
.LF1N:
Ae 12,13,13
A 0,13
I 28,28,1
Am 19,19,1
Aa 14,13,13
I 13,13,1
W 10,12
T 11,14
b.lo .LF1N
Y 10,14,12,63
adds x8,x8,x12,lsl #1
Ah 9,10,9
W 9,26
O 8,27,0
b.ne .LF1J
K 1
Dc
C6
C2
CM
mov x9,#17247
W 1,25
movk x9,#3449,lsl #16
O 0,24,0
movk x9,#13797,lsl #32
movk x9,#55188,lsl #48
Aa 8,28,9
Ak 10,8,4
U 8,19
b.ne .LF2y
msub w10,w10,w8,w28
b .LF1O
.LF2y:
Ad 11,0,24
Ah 12,1,25
W 12,26
O 11,27,0
b.ne .LF1J
msub x11,x10,x8,x28
U 12,19
madd w10,w10,w12,w19
Z 11,0
csel w10,wzr,w10,eq
.LF1O:
add w10,w10,w10,lsl #1
Aa 9,24,9
U 12,27
U 0,1
lsl w10,w10,#1
and w11,w10,#0xfe
mul w11,w11,w12
Ak 9,9,4
msub w9,w9,w8,w24
lsr w11,w11,#9
msub w8,w11,w8,w10
sub w10,w9,w8,uxtb
add w8,w9,w8,uxtb
Am 11,10,19
Ag 11,19
csel w9,w11,w10,lo
U 11,6530
subs w10,w8,#19
movk w11,#4,lsl #16
csel w8,w8,w10,lo
lsr w9,w11,w9
lsr w8,w11,w8
and w9,w9,#0x1
and w8,w8,#0x1
str w9,[x20]
G 9,8
str w8,[x9]
b .LF2w
.LF1J:
Ai 0
.LF2w:
C 20,19,96
C 22,21,80
C 24,23,64
C 26,25,48
C 28,27,32
C 29,30,16
Ar 112
ret
.p2align 2
.type u128_mod_small,@function
u128_mod_small:
udiv x8,x0,x2
msub x0,x8,x2,x0
cbz x1,.LF2X
DU
madd x8,x8,x1,x0
udiv x9,x8,x2
msub x0,x9,x2,x8
.LF2X:
ret
.p2align 2
.type fp_add,@function
fp_add:
Ad 8,2,0
Ah 9,3,1
W 8,4
T 9,5
P 10,4
P 11,5
Ac 0,8,10
Ao 1,9,11
ret
.p2align 2
.type u128_div3,@function
u128_div3:
mov x8,#-6148914691236517206
movk x8,#43691
Aa 9,1,8
Aa 8,0,8
Ak 10,9,1
lsl x11,x10,#1
Ak 12,8,1
add x9,x11,x9,lsr #1
lsl x11,x12,#1
mov x12,#6148914691236517205
sub x9,x1,x9
add x11,x11,x8,lsr #1
Ae 12,9,12
sub x11,x0,x11
add x9,x9,x11
Z 9,2
cset w9,hi
adds x8,x12,x8,lsr #1
cset w11,hs
Ad 0,8,9
Ah 1,11,10
ret
.p2align 2
.type fp_sqrt_neg3,@function
fp_sqrt_neg3:
Al 29,30,-80
E 24,23,32
Dd
E 22,21,48
X 22,23,0
F 24,21,0,64
E 20,19,64
A 19,1
DO
E 26,25,16
CT
A 5,23
mvn w25,w22
Dn
DY
C8
Dh
CN
C8
Dh
CT
A 5,23
CN
CO
Dx
CT
A 5,23
CQ
Dv
tst x25,#0x3
Dz
b.ne .LF2O
adds x8,x22,#1
C0
cinc x9,x23,hs
Y 0,9,8,2
Ak 1,9,2
bl fp_pow_neg3
C0
Ec
DD
CR
W 1,24
O 0,21,0
b.ne .LF2Z
U 0,1
stp x23,x22,[x19]
b .LF2S
.LF2O:
subs x0,x22,#1
Dp
Ah 1,23,8
.LF2Y:
A 8,0
Y 0,1,0,1
Ak 1,1,1
tbz w8,#0,.LF2Y
C0
bl fp_pow_neg3
CO
CT
A 5,23
Dj
DG
CN
C3
DC
CT
A 5,23
CN
CO
Dx
CT
A 5,23
CQ
C3
DC
A 4,20
A 22,0
DS
CM
CO
DH
DT
C2
A 5,24
A 6,20
A 7,19
CV
Dt
b fp_ts_finish
.LF2Z:
Ai 0
.LF2S:
CV
Dt
ret
.p2align 2
.type fp_half,@function
fp_half:
sbfx x8,x0,#0,#1
and x9,x8,x2
and x8,x8,x3
Ad 9,9,0
Ah 8,8,1
Y 0,8,9,1
Ak 1,8,1
ret
.p2align 2
.type fp_sub,@function
fp_sub:
Ac 8,0,2
Ao 9,1,3
T 1,3
csel x10,x4,xzr,lo
csel x11,x5,xzr,lo
Ad 0,8,10
Ah 1,9,11
ret
.p2align 2
.type u128_rem_66,@function
u128_rem_66:
A 9,0
cbnz x3,.LF2T
udiv x8,x9,x2
msub x0,x8,x2,x9
cbnz x1,.LF31
K 8
b .LF2R
.LF2T:
A 0,9
A 8,1
Ac 9,9,2
Ao 1,1,3
T 8,3
b.hs .LF2T
b .LF2R
.LF31:
DU
Ae 9,1,8
Aa 8,1,8
Ad 9,9,0
cinc x10,x8,hs
.LF2M:
A 0,9
A 8,10
Ac 9,9,2
Ao 10,10,3
T 8,3
b.hs .LF2M
.LF2R:
A 1,8
ret
.p2align 2
.type fp_mul,@function
fp_mul:
Ae 9,2,0
ldr x8,[x4,#48]
X 16,17,4
Ae 12,3,0
Ae 14,2,1
Ae 8,8,9
Aa 10,2,0
Ad 12,14,12
Aa 11,3,0
Aa 13,2,1
Ae 15,3,1
Aa 0,16,8
Ah 11,13,11
Ad 10,12,10
Aa 14,17,8
F 13,12,4,32
Ah 11,15,11
Z 9,0
Ae 8,17,8
cset w9,ne
Ad 9,10,9
cset w10,hs
Ad 9,9,0
cinc x10,x10,hs
Ad 8,9,8
add x9,x11,x14
Ah 9,9,10
W 8,13
T 9,12
P 10,13
F 11,13,4,16
P 12,12
Ac 8,8,10
Ao 9,9,12
W 8,11
T 9,13
P 10,11
P 11,13
Ac 8,8,10
Ao 9,9,11
W 8,16
T 9,17
P 10,16
P 11,17
Ac 0,8,10
Ao 1,9,11
ret
.p2align 2
.type cbrt_fp,@function
cbrt_fp:
Ap 192
X 8,9,2
E 28,27,112
E 26,25,128
DG
Dj
E 22,21,160
A 22,2
subs x27,x8,#1
Dp
E 20,19,176
Ah 28,9,8
U 20,-1
E 29,30,96
E 24,23,144
N 29,96
str x3,[sp]
.LF2B:
Di
DF
U 2,3
CY
cbnz x0,.LF2o
Di
DF
Dg
A 27,0
A 28,1
Am 20,20,1
b .LF2B
.LF2o:
Z 0,2
b.ne .LF2H
subs x0,x27,#2
Dp
Ah 1,28,8
Dg
CO
C4
DI
CT
DK
Do
Dz
C4
DI
CX
Dm
CT
CM
Am 8,20,1
L 1,0,29,-40
Ag 8,2
b.lo .LF2n
C3
DC
CT
CM
Dv
DS
DB
A 1,24
C7
CR
CO
DN
DT
CT
CM
b .LF2J
.LF2H:
subs x0,x27,#1
Dp
Ah 1,28,8
Dg
CO
C4
DI
CT
DK
C7
Do
A 21,1
CR
CO
C4
DI
CT
CM
Am 8,20,1
L 1,0,29,-40
Ag 8,2
b.lo .LF2n
CX
Dh
CT
CM
C7
CR
b .LF2J
.LF2n:
F 0,1,22,64
.LF2J:
F 24,8,22,64
E 26,25,8
E 1,0,40
W 1,8
stur x8,[x29,#-16]
O 0,24,0
b.eq .LF6
ldr w8,[x22,#192]
Am 26,20,1
cbz w8,.LFI
F 28,8,22,144
stur x8,[x29,#-8]
b .LFz
.LFI:
U 21,2
.LF9:
Ag 21,11
b.eq .LFe
and w8,w21,#0x1fe
Ag 8,2
b.eq .LFe
U 8,509
and w8,w21,w8
Ag 8,5
b.eq .LFe
F 2,3,22,80
mov w0,w21
K 1
CT
CM
DJ
DZ
CT
DK
b .LF4
.LFe:
mov w0,w21
DJ
DZ
CT
bl fp_pow_small
.LF4:
Do
DS
Ag 26,2
mov w25,w20
stur x0,[x29,#-24]
stur x1,[x29,#-8]
b.lo .LFG
.LFo:
DB
DT
C7
CR
CX
D_
CT
CM
Do
subs w25,w25,#1
DS
b.ne .LFo
.LFG:
Ab 8,29,-16
W 23,8
O 19,24,0
b.ne .LFv
Am 21,21,1
Ag 21,512
b.ne .LF9
b .LFY
.LFv:
Ab 28,29,-24
Ab 8,29,-8
L 28,8,22,144
U 8,1
str w8,[x22,#192]
.LFz:
C 23,25,40
Ab 27,29,-16
.LF1b:
C4
DT
C7
CR
C3
D_
CT
CM
Ag 26,1
U 20,1
cset w8,hi
W 1,27
O 0,24,0
b.eq .LFO
Ag 26,2
b.lo .LFO
Do
A 21,1
.LF5:
DB
DY
C7
CR
CX
Dh
CT
CM
Am 20,20,1
cmp w20,w26
cset w8,lo
W 1,27
O 0,24,0
b.eq .LFO
Do
A 21,1
cmp w20,w26
b.lo .LF5
.LFO:
cbz w8,.LFY
mvn w8,w20
Ab 21,29,-8
A 27,28
add w19,w26,w8
Ag 19,1
b.lt .LFV
.LFC:
Di
DY
C7
CR
DJ
Dh
CT
CM
A 27,0
subs w19,w19,#1
A 21,1
b.ne .LFC
.LFV:
Di
DY
C7
CR
DJ
Dh
CT
E 1,0,24
CM
CO
C4
DT
CT
E 23,25,40
stur x2,[x29,#-24]
stur x3,[x29,#-8]
CM
Dj
DS
subs w19,w20,#1
A 28,0
DG
b.le .LF2
A 28,25
A 26,23
.LF0:
A 0,28
DI
C7
CR
A 2,28
DC
CT
CM
A 28,0
subs w19,w19,#1
DG
b.ne .LF0
.LF2:
Ab 8,29,-16
W 26,8
O 28,24,0
b.ne .LFs
F 1,0,29,-40
DJ
Dh
CT
CM
Ab 28,29,-24
L 1,0,29,-40
b .LF1f
.LFs:
F 1,0,29,-40
CT
C 3,2,24
CM
Ab 28,29,-24
L 1,0,29,-40
C7
Ab 1,29,-8
A 0,28
CR
CO
CT
C 1,0,40
CM
Dj
DS
.LF1f:
Ab 27,29,-16
mov w26,w20
W 23,27
O 25,24,0
b.ne .LF1b
.LF6:
F 20,19,29,-40
C7
DB
C_
CR
CX
A 3,20
CT
CM
C 9,8,8
W 1,9
O 0,8,0
b.ne .LFY
ldr x8,[sp]
U 0,1
stp x19,x20,[x8]
b .LFJ
.LFY:
Ai 0
.LFJ:
C 20,19,176
C 22,21,160
C 24,23,144
C 26,25,128
C 28,27,112
C 29,30,96
Ar 192
ret
.p2align 2
.type fp_inv_std,@function
fp_inv_std:
Dr
cbz x8,.LFx
eor x9,x0,#0x1
K 8
R 10,9,1
U 9,1
cbz x10,.LF10
eor x10,x2,#0x1
R 10,10,3
cbz x10,.LF10
K 11
K 10
K 8
U 9,1
A 13,2
A 12,3
.LF1M:
tbnz w0,#0,.LF27
.LF1K:
sbfx x14,x9,#0,#1
and x15,x14,x2
and x14,x14,x3
Ad 9,15,9
mov w15,w0
Y 0,1,0,1
Ah 8,14,8
Ak 1,1,1
Y 9,8,9,1
Ak 8,8,1
tbz w15,#1,.LF1K
.LF27:
tbnz w13,#0,.LF1P
.LF2r:
sbfx x14,x11,#0,#1
and x15,x14,x2
and x14,x14,x3
Ad 11,15,11
mov w15,w13
Y 13,12,13,1
Ah 10,14,10
Ak 12,12,1
Y 11,10,11,1
Ak 10,10,1
tbz w15,#1,.LF2r
.LF1P:
W 0,13
T 1,12
b.hs .LF1h
Ac 11,11,9
Ao 14,10,8
T 10,8
csel x10,x3,xzr,lo
csel x15,x2,xzr,lo
Ac 13,13,0
Ao 12,12,1
Ad 11,11,15
R 15,13,12
Ah 10,14,10
cbz x15,.LFx
b .LF1
.LF1h:
Ac 9,9,11
Ao 14,8,10
T 8,10
csel x8,x3,xzr,lo
csel x15,x2,xzr,lo
Ac 0,0,13
Ao 1,1,12
Ad 9,9,15
R 15,0,1
Ah 8,14,8
cbz x15,.LFx
.LF1:
eor x14,x0,#0x1
R 14,14,1
cbz x14,.LFT
eor x14,x13,#0x1
R 14,14,12
cbnz x14,.LF1M
b .LFT
.LFx:
Dx
ret
.LF10:
A 11,8
A 10,8
.LFT:
eor x12,x0,#0x1
R 12,12,1
Z 12,0
csel x1,x8,x10,eq
csel x0,x9,x11,eq
ret
.p2align 2
.type fp_from_mont,@function
fp_from_mont:
ldr x8,[x2,#48]
X 9,10,2
Z 0,0
Ae 8,8,0
cset w13,ne
Ad 13,1,13
cset w14,hs
Aa 11,9,8
Ae 12,10,8
Aa 8,10,8
Ad 11,13,11
cinc x13,x14,hs
Ad 11,11,12
Ah 8,8,13
W 11,9
T 8,10
P 9,9
P 10,10
Ac 0,11,9
Ao 1,8,10
ret
.p2align 2
.type cbrt_cardano_lucas_p2mod3,@function
cbrt_cardano_lucas_p2mod3:
DV
Ap 704
F 19,25,29,96
A 20,3
A 23,2
R 8,4,5
A 26,0
X 27,22,19
cbz x8,.LF2p
A 0,4
A 1,5
A 2,6
A 3,7
CU
CM
M 22,200
CO
G 5,200
Dw
Dv
DD
CN
C6
G 22,200
Dl
Dw
C5
CN
CO
Dx
Dw
C5
CQ
Dr
cbz x8,.LF1k
Dv
Dz
DW
C_
Dl
Dm
CU
CM
CX
CW
DJ
C6
Ds
Dr
cbz x8,.LF1k
F 2,3,19,80
CU
M 25,48
E 2,3,176
CM
Dl
Dm
CU
A 22,0
DX
CM
DA
A 28,1
DH
DQ
Dc
A 3,20
CU
CM
Dv
DD
DW
C_
CX
CR
Dc
A 3,20
CU
CM
DO
DS
Dn
DF
CX
CR
C8
DZ
CU
E 28,24,56
CM
DA
DX
DP
DT
Dl
C6
G 20,200
CU
CM
E 1,0,120
I 8,29,80
A 0,26
Da
C9
F 0,1,29,-80
C8
Du
CU
CM
Dv
F 0,8,29,-64
DD
C8
Du
CU
A 1,8
CM
M 0,136
DN
Dl
M 1,168
A 1,22
C6
Dw
Dq
M 22,152
CN
adds x23,x27,#1
A 22,0
M 1,112
cinc x24,x20,hs
DW
U 2,3
A 1,24
CY
M 27,192
M 26,144
M 21,160
cbz x0,.LF1V
A 28,0
Ai 25
b .LFq
.LF2p:
DW
C_
CX
CW
DJ
C6
Ds
Dr
cbz x8,.LF1k
F 2,3,19,80
CU
CM
X 2,3,26
DO
A 21,1
Dx
Dw
C5
CQ
C0
Dh
CU
CM
stp x0,x1,[x25]
Dx
F 2,3,26,16
Dw
C5
CQ
C0
Dh
CU
CM
A 8,0
U 0,1
L 8,1,25,16
b .LF17
.LF1V:
Ai 25
.LF1Y:
DW
A 1,24
Dg
U 2,3
Ec
Dz
Am 25,25,1
CY
cbz x0,.LF1Y
A 28,0
.LFq:
Z 28,2
mov x8,#-2
cinc x8,x8,ne
Ad 0,23,8
Dp
Ah 1,24,8
Dg
G 20,112
CO
I 8,29,112
DH
CU
C_
bl lucas_pair
F 26,21,29,-112
G 27,192
F 8,9,29,-96
M 22,72
DJ
G 22,200
A 0,26
DY
C6
E 8,9,80
De
G 2,72
E 1,0,96
A 0,26
DY
A 3,20
CU
CM
DJ
C6
De
C 2,3,80
Dw
C5
CQ
C 3,2,120
CU
CM
Z 28,2
b.ne .LFH
G 28,136
G 8,168
L 0,1,29,-160
C 21,20,152
Df
L 28,8,29,-32
I 1,29,176
C 9,8,96
Ea
L 8,9,29,-176
I 8,29,144
b .LFm
.LFH:
C 8,9,96
L 0,1,29,-32
Df
Da
L 9,8,29,-48
I 8,29,208
C9
C 21,20,152
Df
G 8,168
G 28,136
I 1,29,208
L 28,8,29,-32
I 8,29,144
Ea
.LFm:
CX
C1
G 26,144
Ag 25,2
b.lo .LF11
Db
I 0,29,144
Da
C9
I 8,29,176
Df
I 1,29,144
CX
C1
G 3,168
Dx
A 2,28
Dw
C5
CQ
L 0,1,29,-32
I 8,29,240
I 0,29,176
I 1,29,48
CX
Ea
C1
F 14,11,29,-240
F 8,28,19,64
F 13,12,29,-224
W 11,28
M 8,80
O 14,8,0
b.ne .LFE
R 8,13,12
cbz x8,.LF11
.LFE:
ldr w8,[x19,#192]
cbz w8,.LFu
.LFt:
F 8,9,19,160
W 11,28
G 23,80
L 8,9,29,-176
F 8,10,19,176
O 14,23,0
L 8,10,29,-160
b.ne .LFr
R 8,13,12
cbnz x8,.LFr
.LF11:
F 2,3,29,-128
K 0
F 20,21,29,-144
K 1
Dw
C5
CQ
L 0,1,29,-32
I 8,29,176
I 1,29,48
A 0,26
CX
Ea
C1
C 23,22,56
CU
F 0,1,29,-176
C7
D_
CM
DO
F 0,8,29,-160
A 21,1
C7
D_
CU
A 1,8
CM
Ec
DD
E 0,1,320
Db
N 0,304
Da
E 20,21,304
C9
N 8,400
Df
N 1,304
CX
C1
X 11,8,26
C 10,9,400
W 9,8
O 10,11,0
b.ne .LF1k
F 11,8,26,16
C 10,9,416
W 9,8
O 10,11,0
b.ne .LF1k
G 8,48
U 0,1
stp x20,x21,[x8]
L 23,22,8,16
b .LF17
.LFK:
F 8,9,29,-176
mvn w10,w20
add w21,w25,w10
Ag 21,1
E 8,9,368
F 8,11,29,-160
E 8,11,384
b.lt .LFh
.LF1d:
Db
N 0,368
Da
C9
N 8,400
Df
N 1,368
CX
C1
C 8,9,400
subs w21,w21,#1
E 8,9,368
C 8,10,416
E 8,10,384
b.ne .LF1d
.LFh:
Db
N 0,368
Da
C9
N 8,336
Df
N 1,368
CX
C1
N 8,400
I 0,29,240
N 1,336
CX
C1
C 9,8,400
subs w21,w20,#1
C 11,10,416
b.le .LF1m
.LFc:
E 9,8,272
Db
N 0,272
Da
E 11,10,288
C9
N 8,304
Df
N 1,272
CX
C1
C 9,8,304
subs w21,w21,#1
C 11,10,320
b.ne .LFc
.LF1m:
W 8,28
O 9,23,0
b.ne .LFl
R 8,11,10
cbnz x8,.LFl
Db
I 0,29,144
N 1,368
CX
C1
F 8,9,29,-48
L 8,9,29,-144
F 8,10,29,-32
L 8,10,29,-128
C 9,8,400
L 9,8,29,-240
C 10,8,416
L 10,8,29,-224
b .LFk
.LFl:
N 8,240
N 0,368
Da
C9
Db
I 0,29,144
N 1,240
CX
C1
F 8,9,29,-48
N 0,336
Da
L 8,9,29,-144
F 8,10,29,-32
L 8,10,29,-128
N 8,208
C9
Db
I 0,29,240
N 1,208
CX
C1
F 8,9,29,-48
L 8,9,29,-240
F 8,10,29,-32
L 8,10,29,-224
.LFk:
C 8,9,336
mov w25,w20
F 11,10,29,-240
L 8,9,29,-176
C 12,8,352
W 10,28
O 11,23,0
L 12,8,29,-160
b.ne .LFr
F 9,8,29,-224
mov w25,w20
R 8,9,8
cbz x8,.LF11
.LFr:
Db
I 0,29,240
Da
C9
N 8,432
Df
I 1,29,240
CX
C1
C 8,9,432
Ag 25,1
C 11,10,448
U 20,1
eor x9,x9,x28
eor x8,x8,x23
R 8,8,9
R 9,11,10
R 9,8,9
cset w8,hi
cbz x9,.LF1i
Ag 25,2
b.lo .LF1i
.LF1c:
Db
N 0,432
Da
C9
N 8,400
Df
N 1,432
CX
C1
C 9,8,400
Am 20,20,1
C 11,10,416
cmp w20,w25
eor x12,x8,x28
eor x13,x9,x23
E 9,8,432
R 12,13,12
E 11,10,448
R 10,11,10
R 10,12,10
cset w8,lo
cbz x10,.LF1i
b.lo .LF1c
.LF1i:
tbz w8,#0,.LF1k
b .LFK
.LFu:
G 20,80
DF
DZ
Dw
C5
E 14,13,8
DP
C0
E 12,11,24
CN
C0
DZ
Dw
C5
E 1,0,120
M 28,72
CN
A 26,0
A 28,1
sub w8,w25,#1
U 20,1
str w8,[sp,#112]
M 23,40
.LF1e:
Ae 21,20,20
G 2,192
add x27,x21,#3
W 27,2
ngcs xzr,x22
b.hs .LFn
K 1
b .LFb
.LFn:
Di
K 1
C6
Dy
Dr
cbz x8,.LF7
A 27,0
.LFb:
G 2,192
Di
C6
M 1,136
Ds
Dr
cbz x8,.LF7
C 2,3,176
CU
M 27,104
CM
G 27,192
E 1,0,152
M 20,168
W 21,27
ngcs xzr,x22
b.hs .LFM
K 1
b .LFR
.LFM:
DN
K 1
DJ
C6
Dy
Dv
.LFR:
C 2,3,176
DN
CU
CM
A 2,26
DZ
Dw
C5
CQ
C 3,2,152
CU
CM
CO
Dw
C5
CN
Db
Dc
Dm
CU
E 1,0,152
bl lucas_pair
F 21,8,29,-48
Ag 25,2
An 20,112
A 23,22
A 22,8
E 21,8,88
b.lt .LFX
.LF1l:
DN
A 1,22
CX
CR
A 2,26
DZ
Dw
A 5,23
CQ
CO
DN
A 1,22
CU
CM
Dv
subs w20,w20,#1
DD
b.ne .LF1l
.LFX:
C 9,8,120
W 22,9
O 21,8,0
b.ne .LFi
G 22,200
G 20,168
G 23,40
.LF7:
add x20,x20,#1
Z 20,512
b.ne .LF1e
.LF1k:
Ai 0
.LF17:
Ar 704
C 20,19,80
C 22,21,64
C 24,23,48
C 26,25,32
C 28,27,16
Af 29,30,96
ret
.LFi:
C 2,3,176
CU
G 0,104
G 1,136
CM
G 8,168
C 24,22,192
DO
A 21,1
K 1
add x8,x8,x8,lsl #1
lsl x0,x8,#2
W 0,24
ngcs xzr,x22
b.lo .LFQ
C8
C6
Dy
.LFQ:
G 26,144
G 28,72
C8
C6
Ds
C 2,3,176
CU
CM
CO
DP
DY
CU
CM
CO
Dx
A 4,24
C5
CQ
C 23,20,88
C8
F 22,21,29,-32
G 3,200
E 1,0,176
DW
C_
De
C 3,2,152
DA
A 27,1
DW
C_
CU
CM
C 2,3,192
De
C7
C 4,22,192
Dh
C5
CQ
C 3,2,176
CU
CM
C 12,11,24
U 8,1
C 14,13,8
L 24,27,19,160
G 27,192
L 0,1,19,176
str w8,[x19,#192]
b .LFt
.p2align 2
.type fp_sqr,@function
fp_sqr:
Ae 8,0,0
ldr x10,[x2,#48]
X 14,15,2
Ae 11,1,0
Aa 12,1,0
Aa 9,0,0
Ae 10,10,8
Y 12,12,11,63
Ae 13,1,1
adds x9,x9,x11,lsl #1
Aa 16,14,10
Aa 17,15,10
Ah 11,13,12
Z 8,0
F 13,12,2,32
Ae 8,15,10
cset w10,ne
Ad 9,9,10
cset w10,hs
Ad 9,9,16
cinc x10,x10,hs
Ad 8,9,8
add x9,x11,x17
Ah 9,9,10
W 8,13
T 9,12
P 10,13
F 11,13,2,16
P 12,12
Ac 8,8,10
Ao 9,9,12
W 8,11
T 9,13
P 10,11
P 11,13
Ac 8,8,10
Ao 9,9,11
W 8,14
T 9,15
P 10,14
P 11,15
Ac 0,8,10
Ao 1,9,11
ret
.p2align 2
.type jacobi_66,@function
jacobi_66:
R 9,0,1
cbz x9,.LFN
A 8,0
U 0,1
.LF2s:
Z 8,2
sbcs xzr,x1,xzr
b.lo .LFF
R 9,1,3
cbz x9,.LF1a
rbit x9,x1
rbit x10,x8
Z 8,0
clz x9,x9
clz x10,x10
orr w9,w9,#0x40
csel w9,w9,w10,eq
cbz w9,.LFD
lsl x10,x1,#1
mvn w11,w9
lsr x8,x8,x9
tst x9,#0x40
lsl x10,x10,x11
lsr x11,x1,x9
R 8,10,8
csel x1,xzr,x11,ne
csel x8,x11,x8,ne
tbz w9,#0,.LF2A
and x9,x2,#0x7
Z 9,5
b.eq .LF2v
Z 9,3
b.ne .LF2A
.LF2v:
neg w0,w0
.LF2A:
eor x9,x8,#0x1
R 9,9,1
cbz x9,.LFF
.LFD:
W 8,2
T 1,3
b.hs .LFa
and w9,w2,w8
A 10,8
mvn w9,w9
tst x9,#0x3
A 9,1
cneg w0,w0,eq
b .LFW
.LFa:
A 10,2
A 9,3
A 2,8
A 3,1
.LFW:
Ac 8,2,10
A 2,10
Ao 1,3,9
A 3,9
R 10,8,1
cbnz x10,.LF2s
.LFN:
Ai 0
.LFF:
ret
.LF3:
rbit x9,x8
clz x9,x9
cbz x9,.LFA
tbz w9,#0,.LFP
and x10,x2,#0x7
Z 10,5
b.eq .LF1g
Z 10,3
b.ne .LFP
.LF1g:
neg w0,w0
.LFP:
lsr x8,x8,x9
Z 8,1
b.eq .LFF
.LFA:
W 8,2
b.hs .LF1n
and w9,w2,w8
mvn w9,w9
tst x9,#0x3
A 9,2
A 2,8
cneg w0,w0,eq
b .LFw
.LF1n:
A 9,8
.LFw:
Ac 8,9,2
b.eq .LFN
.LF1a:
Z 8,2
b.lo .LFF
b .LF3
.p2align 2
.type fp_pow,@function
fp_pow:
Al 29,30,-96
E 22,21,64
R 8,2,3
Dd
E 20,19,80
F 21,19,4,64
M 27,16
E 26,25,32
E 24,23,48
cbz x8,.LF1u
A 20,4
A 23,3
A 22,2
Dz
Dj
.LF1v:
tbz w22,#0,.LF2i
DN
Da
C3
Dm
A 4,20
CM
Dv
A 19,1
.LF2i:
eor x8,x22,#0x1
R 8,8,23
cbz x8,.LF1u
C4
A 1,24
C0
Y 26,23,22,1
Ak 27,23,1
CR
Dj
Dz
R 8,22,23
A 22,26
A 23,27
cbnz x8,.LF1v
.LF1u:
DN
Da
G 27,16
C 20,19,80
DL
ret
.p2align 2
.type fp_sqrt,@function
fp_sqrt:
Al 29,30,-80
X 8,10,2
Dd
E 22,21,48
A 21,2
A 22,0
E 20,19,64
A 19,3
A 20,1
mvn w9,w8
E 26,25,16
tst x9,#0x3
E 24,23,32
b.ne .LF1w
adds x8,x8,#1
DH
C_
cinc x9,x10,hs
C2
Y 2,9,8,2
Ak 3,9,2
DK
Dl
DA
DS
CR
W 1,20
O 0,22,0
b.ne .LF1F
U 0,1
stp x24,x23,[x19]
b .LF1E
.LF1w:
ldr w9,[x21,#132]
cbz w9,.LF1L
F 9,8,21,96
b .LF1j
.LF1F:
Ai 0
.LF1E:
CV
Dt
ret
.LF1L:
subs x9,x8,#1
Dp
Ah 8,10,8
Ai 10
tbnz w9,#0,.LFd
A 11,9
.LF1x:
Y 9,8,11,1
Ak 8,8,1
mov w12,w11
Am 10,10,1
A 11,9
tbz w12,#1,.LF1x
.LFd:
L 9,8,21,96
str w10,[x21,#128]
.LF1j:
Y 2,8,9,1
Ak 3,8,1
DH
C_
C2
DK
Ec
Dz
DH
C_
Dc
Dm
C2
CM
Dc
Dm
C2
Dj
DG
CM
CO
C4
DI
CT
Dq
A 6,21
A 7,19
CV
Dt
b fp_ts_finish
.p2align 2
.type fp_pow_neg2,@function
fp_pow_neg2:
Al 29,30,-80
E 20,19,64
Dr
A 20,2
M 25,16
Dd
E 24,23,32
E 22,21,48
cbz x8,.LF1r
A 19,1
Dv
clz x8,x1
X 23,22,20
clz x9,x0
F 0,1,20,64
U 10,63
eor w24,w8,#0x7f
sub w25,w10,w9
CP
CO
CN
CO
Dx
CP
CQ
Z 19,0
csel w25,w25,w24,eq
Ag 25,1
b.lt .LF2g
.LF2u:
C0
I 24,25,1
CR
I 8,25,65
lsr x9,x21,x24
Z 25,64
lsr x8,x19,x8
csel x8,x8,x9,hi
tbz w8,#0,.LF2j
CO
CP
CN
CO
Dx
CP
CQ
.LF2j:
add x8,x24,#1
A 25,24
Z 8,1
b.hi .LF2u
b .LF2g
.LF1r:
F 0,1,20,64
.LF2g:
C 20,19,64
G 25,16
C 22,21,48
C 24,23,32
Dt
ret
.p2align 2
.type fp_ts_finish,@function
fp_ts_finish:
Ap 144
F 9,8,6,64
E 29,30,48
E 22,21,112
N 29,48
A 22,6
E 28,27,64
W 3,8
E 26,25,80
O 2,9,0
E 24,23,96
E 20,19,128
E 7,5,8
M 4,24
L 0,1,29,-16
b.eq .LFy
DH
A 25,3
A 26,2
bl fp_ts_prepare
F 23,21,22,64
W 25,21
O 26,23,0
b.eq .LFy
F 27,28,22,112
ldr w19,[x22,#128]
.LF1W:
A 0,26
DQ
C7
CR
Ag 19,1
U 24,1
cset w8,gt
W 1,21
O 0,23,0
b.eq .LF25
Ag 19,2
b.lt .LF25
.LF2c:
C7
CR
Am 24,24,1
cmp w24,w19
cset w8,lt
W 1,21
O 0,23,0
b.eq .LF25
cmp w24,w19
b.lt .LF2c
.LF25:
cbz w8,.LF16
mvn w8,w24
add w19,w19,w8
Ag 19,1
b.lt .LFU
.LF1G:
Di
DF
C7
CR
A 27,0
subs w19,w19,#1
A 28,1
b.ne .LF1G
.LFU:
Di
DF
C7
CR
Do
A 20,1
A 0,26
DQ
CX
A 3,20
CT
CM
A 26,0
DX
DJ
F 0,1,29,-16
DZ
CT
CM
W 25,21
A 27,19
A 28,20
O 26,23,0
mov w19,w24
L 0,1,29,-16
b.ne .LF1W
.LFy:
F 20,19,29,-16
C7
DP
Da
CR
C 9,8,16
W 1,9
O 0,8,0
b.ne .LF16
G 8,8
U 0,1
stp x20,x19,[x8]
b .LFZ
.LF16:
Ai 0
.LFZ:
C 20,19,128
C 22,21,112
C 24,23,96
C 26,25,80
C 28,27,64
C 29,30,48
Ar 144
ret
.p2align 2
.type fp_ts_prepare,@function
fp_ts_prepare:
ldr w8,[x0,#132]
cbz w8,.LF1D
ret
.LF1D:
Al 29,30,-64
E 24,23,16
Dp
Dd
E 22,21,32
X 22,23,0
E 20,19,48
Do
subs x21,x22,#1
Ah 20,23,8
Ai 8
tbnz w21,#0,.LF1t
A 9,21
.LF2k:
Y 21,20,9,1
Ak 20,20,1
mov w10,w9
Am 8,8,1
A 9,21
tbz w10,#1,.LF2k
.LF1t:
DH
DT
U 2,3
L 21,20,19,96
U 24,3
str w8,[x19,#128]
CY
Z 0,2
b.eq .LF1S
DH
DT
U 2,5
U 24,5
CY
and x8,x0,#0xe
Z 8,2
b.eq .LF1S
DH
DT
U 2,7
U 24,7
CY
Z 0,6
b.hi .LF8
U 8,1
U 9,104
lsl x8,x8,x0
tst x8,x9
b.eq .LF8
.LF1S:
mov w0,w24
Dl
A 3,20
CU
bl fp_pow_small
.LFj:
U 8,1
L 0,1,19,112
str w8,[x19,#132]
C 20,19,48
C 22,21,32
C 24,23,16
Af 29,30,64
ret
.LF8:
DH
DT
U 2,11
U 24,11
CY
and x8,x0,x24
Z 8,2
b.eq .LF1S
Z 0,10
b.hi .LF13
U 8,1
U 9,1408
lsl x8,x8,x0
tst x8,x9
b.eq .LF13
U 24,11
b .LF1S
.LF13:
U 24,13
.LF18:
Dn
K 1
C7
D_
bl jacobi_66
cmn w0,#1
b.eq .LFg
add x24,x24,#1
Z 24,512
b.ne .LF18
.LFg:
F 2,3,19,80
Dn
K 1
CU
CM
Dl
A 3,20
CU
DK
b .LFj
.p2align 2
.type fp_pow_small,@function
fp_pow_small:
Ap 112
E 20,19,96
A 19,4
R 8,2,3
E 29,30,16
N 29,16
E 28,27,32
E 26,25,48
E 24,23,64
E 22,21,80
cbz x8,.LFL
A 20,3
A 24,2
clz x8,x3
clz x9,x2
F 2,3,19,80
X 22,28,19
U 10,63
stur w0,[x29,#-4]
mov w0,w0
K 1
CU
eor w23,w8,#0x7f
sub w26,w10,w9
CM
Z 20,0
Dj
csel w23,w26,w23,eq
DG
Ag 23,1
b.lt .LFf
str x20,[sp]
.LF1p:
C4
DI
CX
A 27,23
I 23,23,1
CR
I 8,27,65
lsr x9,x24,x23
Z 27,64
lsr x8,x20,x8
Dj
DG
csel x8,x8,x9,hi
tbz w8,#0,.LF14
CT
C4
DI
C3
DC
A 5,28
A 21,28
CN
ldur w20,[x29,#-4]
A 27,0
A 28,1
Ag 20,2
b.eq .LF2I
Ag 20,3
b.ne .LF1R
Di
DF
C3
DC
CT
A 5,21
A 28,21
CN
Dj
DG
b .LF12
.LF2I:
A 25,27
A 26,28
b .LF15
.LF1R:
Di
DF
DJ
DZ
CT
A 5,21
CN
Ag 20,5
b.ne .LFp
C3
DC
b .LFS
.LFp:
CO
CT
A 5,21
CN
Ag 20,7
b.ne .LF19
C3
DC
CT
A 5,21
CQ
b .LFB
.LF19:
DO
Di
A 27,1
DF
C3
DC
CT
A 5,21
CN
CO
DP
DR
.LFS:
CT
A 5,21
CN
.LFB:
Dj
DG
.LF15:
A 28,21
.LF12:
ldr x20,[sp]
.LF14:
add x8,x23,#1
Z 8,1
b.hi .LF1p
b .LFf
.LFL:
F 25,26,19,64
.LFf:
C4
DI
C 20,19,96
C 22,21,80
C 24,23,64
C 26,25,48
C 28,27,32
C 29,30,16
Ar 112
ret
.p2align 2
.type fp_pow_neg3,@function
fp_pow_neg3:
Al 29,30,-96
E 20,19,80
Dr
A 20,2
M 27,16
Dd
Dk
cbz x8,.LF2G
X 23,22,20
A 19,1
F 25,24,20,64
Dv
clz x8,x1
clz x9,x0
U 10,63
CP
eor w26,w8,#0x7f
C4
A 1,24
C3
Dm
sub w27,w10,w9
CN
C3
Dm
CP
CN
CO
Dx
CP
CQ
Z 19,0
DA
DX
csel w27,w27,w26,eq
Ag 27,1
b.lt .LF1U
.LF29:
Dn
DQ
C0
I 26,27,1
CR
I 8,27,65
lsr x9,x21,x26
Z 27,64
lsr x8,x19,x8
DA
DX
csel x8,x8,x9,hi
tbz w8,#0,.LF2E
Dn
DQ
C8
Du
CP
CN
C8
Du
CP
CN
CO
Dx
CP
CQ
DA
DX
.LF2E:
add x8,x26,#1
A 27,26
Z 8,1
b.hi .LF29
b .LF1U
.LF2G:
F 24,25,20,64
.LF1U:
Dn
DQ
G 27,16
C 20,19,80
DL
ret
.p2align 2
.type fp2_sqr,@function
fp2_sqr:
Ap 112
E 24,23,64
F 24,23,0,16
E 22,21,80
DD
E 20,19,96
X 21,20,1
E 26,25,48
Dj
Dn
DT
C8
D_
C2
Dq
E 29,30,16
E 28,27,32
N 29,16
M 8,8
CN
C8
D_
C2
Dq
CN
X 25,27,25
A 28,1
str x0,[sp]
C8
D_
C2
Dq
C4
DR
CN
ldr x2,[sp]
Do
DG
C4
DR
DZ
C2
Dq
CQ
CO
DB
DI
CT
CM
Do
DG
C4
DR
C8
D_
CT
CM
CO
C2
Dq
CN
A 22,0
DS
DB
DI
C7
D_
C2
Dq
CN
G 8,8
C 20,19,96
C 26,25,48
L 22,23,8,16
C 22,21,80
stp x0,x1,[x8]
C 24,23,64
C 28,27,32
C 29,30,16
Ar 112
ret
.p2align 2
.type lucas_pair,@function
lucas_pair:
Ap 192
E 26,25,128
A 25,3
E 24,23,144
Ec
A 24,4
E 22,21,160
X 26,22,4
E 20,19,176
A 19,1
A 21,2
F 0,1,4,64
E 29,30,96
A 4,26
C5
E 28,27,112
N 29,96
M 8,8
CO
CN
R 8,21,25
cbz x8,.LF1T
clz x8,x25
clz x9,x21
U 10,63
eor w8,w8,#0x7f
sub w9,w10,w9
Z 25,0
csel w20,w9,w8,eq
tbnz w20,#31,.LF1T
E 26,24,32
A 27,0
A 28,1
G 26,40
L 22,21,29,-40
E 1,0,16
L 23,19,29,-24
M 25,48
.LF21:
Ab 9,29,-32
lsr x8,x25,x20
Z 20,63
Di
DF
Dc
lsr x9,x9,x20
DE
A 4,26
csel x25,x8,x9,hi
CM
F 2,3,29,-24
G 21,32
Ab 22,29,-40
C2
C5
CQ
Dz
stur x0,[x29,#-8]
tbnz w25,#0,.LF1z
Di
DF
A 2,26
CR
C 3,2,16
C2
C5
CQ
Ab 23,29,-8
A 19,24
Dz
b .LF2t
.LF1z:
DW
Da
A 2,26
CR
C 3,2,16
C2
C5
CQ
Ec
Ab 0,29,-8
A 19,1
.LF2t:
G 25,48
Z 20,0
I 20,20,1
A 27,0
A 28,24
b.gt .LF21
b .LF20
.LF1T:
Dz
.LF20:
G 8,8
C 22,21,160
C 26,25,128
stp x0,x24,[x8]
C 28,27,112
L 23,19,8,16
C 20,19,176
C 24,23,144
C 29,30,96
Ar 192
ret
.p2align 2
.type fp2_mul,@function
fp2_mul:
Ap 144
E 28,27,64
X 28,27,0
E 26,25,80
A 26,2
X 25,3,1
A 4,26
E 22,21,112
E 20,19,128
X 21,20,2
E 29,30,48
N 29,48
C3
E 24,23,96
DS
DA
A 0,28
DR
str x3,[sp]
stur x8,[x29,#-8]
CM
F 22,19,24,16
A 4,26
F 23,24,23,16
stur x0,[x29,#-16]
M 1,24
DH
Da
Dc
Dm
CM
E 1,0,8
A 0,28
DR
C7
DE
C2
Dq
CN
DD
ldr x1,[sp]
Do
C4
Dc
Dm
C2
Dq
CN
CO
DB
A 1,22
A 4,26
CM
C 26,25,8
Do
DD
C2
Dq
C4
DI
C3
DC
CN
C3
DC
C2
Dq
CN
Ab 24,29,-16
G 27,24
CO
C2
Dq
Dn
DR
CQ
Ab 23,29,-8
C8
A 3,27
C2
Dq
stp x0,x1,[x23]
DB
A 1,22
CQ
C3
DC
C2
Dq
CQ
L 0,1,23,16
C 20,19,128
C 22,21,112
C 24,23,96
C 26,25,80
C 28,27,64
C 29,30,48
Ar 144
ret
.purgem A
.purgem C
.purgem E
.purgem F
.purgem G
.purgem I
.purgem K
.purgem L
.purgem M
.purgem N
.purgem O
.purgem P
.purgem R
.purgem T
.purgem U
.purgem W
.purgem X
.purgem Y
.purgem Z
.purgem Aa
.purgem Ab
.purgem Ac
.purgem Ad
.purgem Ae
.purgem Af
.purgem Ag
.purgem Ah
.purgem Ai
.purgem Aj
.purgem Ak
.purgem Al
.purgem Am
.purgem An
.purgem Ao
.purgem Ap
.purgem Ar
.purgem CM
.purgem CN
.purgem CO
.purgem CP
.purgem CQ
.purgem CR
.purgem CS
.purgem CT
.purgem CU
.purgem CV
.purgem CW
.purgem CX
.purgem CY
.purgem CZ
.purgem C0
.purgem C1
.purgem C2
.purgem C3
.purgem C4
.purgem C5
.purgem C6
.purgem C7
.purgem C8
.purgem C9
.purgem C_
.purgem Da
.purgem Db
.purgem Dc
.purgem Dd
.purgem De
.purgem Df
.purgem Dg
.purgem Dh
.purgem Di
.purgem Dj
.purgem Dk
.purgem Dl
.purgem Dm
.purgem Dn
.purgem Do
.purgem Dp
.purgem Dq
.purgem Dr
.purgem Ds
.purgem Dt
.purgem Du
.purgem Dv
.purgem Dw
.purgem Dx
.purgem Dy
.purgem Dz
.purgem DA
.purgem DB
.purgem DC
.purgem DD
.purgem DE
.purgem DF
.purgem DG
.purgem DH
.purgem DI
.purgem DJ
.purgem DK
.purgem DL
.purgem DM
.purgem DN
.purgem DO
.purgem DP
.purgem DQ
.purgem DR
.purgem DS
.purgem DT
.purgem DU
.purgem DV
.purgem DW
.purgem DX
.purgem DY
.purgem DZ
.purgem D_
.purgem Ea
.purgem Eb
.purgem Ec
.p2align 2
.macro GS vr,br,off,mr
sub x10,x10,\vr
ldp x12,x13,[\br,#\off]
smulh x14,x10,x13
mul x10,x10,x12
msub x10,x14,\mr,x10
.endm
.macro GU vr,dr,br,off,mr
add x10,x10,\mr,lsl #2
sub x10,x10,\vr
ldp x12,x13,[\br,#\off]
umulh x14,x10,x13
mul x10,x10,x12
msub x10,x14,\mr,x10
subs x14,x10,\mr
csel \dr,x14,x10,hs
.endm
.macro GP rd,w0,w1,w2,w3,w4,w5
umulh x14,\w0,x20
umulh x15,\w1,x22
add x14,x14,x15
madd \rd,\w1,x21,\w0
umulh x15,\w2,x24
madd \rd,\w2,x23,\rd
add x14,x14,x15
umulh x15,\w3,x26
madd \rd,\w3,x25,\rd
add x14,x14,x15
umulh x15,\w4,x28
madd \rd,\w4,x27,\rd
add x14,x14,x15
umulh x15,\w5,x30
madd \rd,\w5,x29,\rd
add x14,x14,x15
msub \rd,x14,x19,\rd
umulh x14,\rd,x20
msub \rd,x14,x19,\rd
.endm
.macro A p1,p2,p3
adcs x\p1,x\p2,x\p3
.endm
.macro C p1,p2,p3
umulh x\p1,x\p2,x\p3
.endm
.macro E p1,p2,p3
mul x\p1,x\p2,x\p3
.endm
.macro F p1,p2
adcs x\p1,x\p2,xzr
.endm
.macro I p1,p2,p3,p4
ldp x\p1,x\p2,[x\p3,#\p4]
.endm
.macro K p1,p2,p3
ldp x\p1,x\p2,[sp,#\p3]
.endm
.macro L p1,p2,p3,p4
GS x\p1,x\p2,\p4,x\p3
.endm
.macro M p1,p2,p3
stp x\p1,x\p2,[sp,#\p3]
.endm
.macro N p1,p2
adc x\p1,x\p2,xzr
.endm
.macro O p1,p2,p3
adds x\p1,x\p2,x\p3
.endm
.macro R p1,p2,p3,p4
ldr x\p1,[x\p2,x\p3,lsl #\p4]
.endm
.macro T p1
stp xzr,xzr,[sp,#\p1]
.endm
.macro Aq
O 20,20,17
C 17,7,10
A 21,21,17
.endm
.macro Ar
C 17,8,10
A 22,22,17
C 17,8,11
A 23,23,17
.endm
.macro As
E 17,7,9
O 19,19,17
E 17,7,10
.endm
.macro At
A 22,22,17
E 17,8,12
A 23,23,17
E 17,8,13
A 24,24,17
.endm
.macro Au
F 25,25
F 26,26
N 27,27
.endm
.macro Av
A 20,20,17
E 17,7,11
A 21,21,17
.endm
.macro Aw
E 17,8,9
O 20,20,17
E 17,8,10
A 21,21,17
.endm
.macro Ax
C 17,8,9
O 21,21,17
.endm
.macro Ay
A 23,23,17
E 17,7,14
A 24,24,17
.endm
.macro Az
Av
E 17,7,12
A 22,22,17
E 17,7,13
Ay
.endm
.macro AA
C 17,7,11
A 22,22,17
C 17,7,12
.endm
.macro AB
C 17,7,13
A 24,24,17
C 17,7,14
.endm
.macro AC
A 24,24,17
C 17,8,13
A 25,25,17
C 17,8,14
A 26,26,17
.endm
.macro AD
At
E 17,8,14
A 25,25,17
.endm
.macro AE
AB
A 25,25,17
C 17,7,15
A 26,26,17
C 17,7,16
.endm
.macro AF
AD
E 17,8,15
A 26,26,17
E 17,8,16
A 27,27,17
.endm
.macro AG
E 17,7,15
A 25,25,17
E 17,7,16
.endm
.macro AH
C 17,8,15
A 27,27,17
C 17,8,16
A 28,28,17
.endm
.macro AI
E 17,7,29
A 27,27,17
E 17,7,30
A 28,28,17
.endm
.macro AJ
As
Az
AG
A 26,26,17
.endm
.p2align 4
.globl _w19_garner_m14_u384_asm
.type _w19_garner_m14_u384_asm,%function
_w19_garner_m14_u384_asm:
cbz x1,.Lm14_ret
sub sp,sp,#288
M 29,30,192
M 19,20,208
M 21,22,224
M 23,24,240
M 25,26,256
M 27,28,272
mov x4,x2
mov x5,x3
mov x6,#0
T 128
T 144
T 160
T 176
I 2,3,0,0
M 0,1,96
M 2,3,112
.p2align 4
.Lm14_loop:
add x17,x4,#448
I 7,16,4,0
R 9,2,6,3
and x10,x7,x9,asr #63
add x9,x9,x10
subs x10,x9,x7
csel x19,x10,x9,hs
R 10,3,6,3
GU x19,x20,x17,0,x16
I 8,15,0,16
I 11,16,4,16
R 10,8,6,3
L 19,17,11,16
GU x20,x21,x17,32,x11
R 10,15,6,3
L 19,17,16,48
L 20,17,16,64
GU x21,x22,x17,80,x16
I 8,15,0,32
I 11,16,4,32
R 10,8,6,3
L 19,17,11,96
L 20,17,11,112
L 21,17,11,128
GU x22,x23,x17,144,x11
R 10,15,6,3
L 19,17,16,160
L 20,17,16,176
L 21,17,16,192
L 22,17,16,208
GU x23,x24,x17,224,x16
I 8,15,0,48
I 11,16,4,48
R 10,8,6,3
L 19,17,11,240
L 20,17,11,256
L 21,17,11,272
L 22,17,11,288
L 23,17,11,304
GU x24,x25,x17,320,x11
R 10,15,6,3
L 19,17,16,336
L 20,17,16,352
L 21,17,16,368
L 22,17,16,384
L 23,17,16,400
L 24,17,16,416
GU x25,x26,x17,432,x16
I 8,15,0,64
I 11,16,4,64
R 10,8,6,3
L 19,17,11,448
L 20,17,11,464
L 21,17,11,480
L 22,17,11,496
add x17,x17,#512
L 23,17,11,0
L 24,17,11,16
L 25,17,11,32
GU x26,x27,x17,48,x11
R 10,15,6,3
L 19,17,16,64
L 20,17,16,80
L 21,17,16,96
L 22,17,16,112
L 23,17,16,128
L 24,17,16,144
L 25,17,16,160
L 26,17,16,176
GU x27,x28,x17,192,x16
I 8,15,0,80
I 11,16,4,80
R 10,8,6,3
L 19,17,11,208
L 20,17,11,224
L 21,17,11,240
L 22,17,11,256
L 23,17,11,272
L 24,17,11,288
L 25,17,11,304
L 26,17,11,320
L 27,17,11,336
GU x28,x29,x17,352,x11
R 10,15,6,3
L 19,17,16,368
L 20,17,16,384
L 21,17,16,400
L 22,17,16,416
L 23,17,16,432
L 24,17,16,448
L 25,17,16,464
L 26,17,16,480
L 27,17,16,496
add x17,x17,#512
L 28,17,16,0
GU x29,x30,x17,16,x16
I 8,15,0,96
I 11,16,4,96
R 10,8,6,3
L 19,17,11,32
L 20,17,11,48
L 21,17,11,64
L 22,17,11,80
L 23,17,11,96
L 24,17,11,112
L 25,17,11,128
L 26,17,11,144
L 27,17,11,160
L 28,17,11,176
L 29,17,11,192
GU x30,x2,x17,208,x11
R 10,15,6,3
L 19,17,16,224
L 20,17,16,240
L 21,17,16,256
L 22,17,16,272
L 23,17,16,288
L 24,17,16,304
L 25,17,16,320
L 26,17,16,336
L 27,17,16,352
L 28,17,16,368
L 29,17,16,384
L 30,17,16,400
GU x2,x3,x17,416,x16
ldr x9,[x4,#16]
E 13,22,9
C 14,22,9
O 13,13,21
N 14,14
M 13,14,0
ldr x9,[x4,#32]
E 13,24,9
C 14,24,9
O 13,13,23
N 14,14
M 13,14,16
ldr x9,[x4,#48]
E 13,26,9
C 14,26,9
O 13,13,25
N 14,14
M 13,14,32
ldr x9,[x4,#64]
E 13,28,9
C 14,28,9
O 13,13,27
N 14,14
M 13,14,48
ldr x9,[x4,#80]
E 13,30,9
C 14,30,9
O 13,13,29
N 14,14
M 13,14,64
ldr x9,[x4,#96]
E 13,3,9
C 14,3,9
O 13,13,2
N 14,14
M 13,14,80
ldr x9,[x4,#0]
E 7,20,9
C 8,20,9
O 7,7,19
N 8,8
K 19,20,128
K 21,22,144
K 23,24,160
K 25,26,176
O 19,19,7
A 20,20,8
F 21,21
F 22,22
F 23,23
F 24,24
F 25,25
F 26,26
adc x27,xzr,xzr
mov x28,#0
mov x0,#0
mov x1,#0
mov x2,#0
mov x3,#0
K 7,8,0
I 9,10,4,112
As
A 20,20,17
F 21,21
F 22,22
F 23,23
F 24,24
Au
C 17,7,9
Aq
F 22,22
F 23,23
F 24,24
Au
Aw
F 22,22
F 23,23
F 24,24
Au
Ax
C 17,8,10
A 22,22,17
F 23,23
F 24,24
Au
K 7,8,16
I 9,10,4,128
I 11,12,4,144
As
Av
E 17,7,12
A 22,22,17
F 23,23
F 24,24
Au
C 17,7,9
Aq
AA
A 23,23,17
F 24,24
Au
Aw
E 17,8,11
A 22,22,17
E 17,8,12
A 23,23,17
F 24,24
Au
Ax
Ar
C 17,8,12
A 24,24,17
Au
K 7,8,32
I 9,10,4,160
I 11,12,4,176
I 13,14,4,192
As
Az
Au
C 17,7,9
Aq
AA
A 23,23,17
AB
A 25,25,17
F 26,26
N 27,27
Aw
E 17,8,11
AD
F 26,26
N 27,27
Ax
Ar
C 17,8,12
AC
N 27,27
K 7,8,48
I 9,10,4,208
I 11,12,4,224
I 13,14,4,240
I 15,16,4,256
AJ
F 27,27
N 28,28
C 17,7,9
Aq
AA
A 23,23,17
AE
A 27,27,17
N 28,28
Aw
E 17,8,11
AF
N 28,28
Ax
Ar
C 17,8,12
AC
AH
K 7,8,64
I 9,10,4,272
I 11,12,4,288
I 13,14,4,304
I 15,16,4,320
I 29,30,4,336
AJ
AI
F 0,0
N 1,1
C 17,7,9
Aq
AA
A 23,23,17
AE
A 27,27,17
C 17,7,29
A 28,28,17
C 17,7,30
A 0,0,17
N 1,1
Aw
E 17,8,11
AF
E 17,8,29
A 28,28,17
E 17,8,30
A 0,0,17
N 1,1
Ax
Ar
C 17,8,12
AC
AH
C 17,8,29
A 0,0,17
C 17,8,30
A 1,1,17
K 7,8,80
I 9,10,4,352
I 11,12,4,368
I 13,14,4,384
I 15,16,4,400
AJ
I 29,30,4,416
AI
I 29,30,4,432
E 17,7,29
A 0,0,17
E 17,7,30
A 1,1,17
F 2,2
N 3,3
C 17,7,9
Aq
AA
A 23,23,17
AE
A 27,27,17
I 29,30,4,416
C 17,7,29
A 28,28,17
C 17,7,30
A 0,0,17
I 29,30,4,432
C 17,7,29
A 1,1,17
C 17,7,30
A 2,2,17
N 3,3
Aw
E 17,8,11
AF
I 29,30,4,416
E 17,8,29
A 28,28,17
E 17,8,30
A 0,0,17
I 29,30,4,432
E 17,8,29
A 1,1,17
E 17,8,30
A 2,2,17
N 3,3
Ax
Ar
C 17,8,12
AC
AH
I 29,30,4,416
C 17,8,29
A 0,0,17
C 17,8,30
A 1,1,17
I 29,30,4,432
C 17,8,29
A 2,2,17
C 17,8,30
A 3,3,17
stp x19,x20,[x5],#16
stp x21,x22,[x5],#16
stp x23,x24,[x5],#16
M 25,26,128
M 27,28,144
M 0,1,160
M 2,3,176
K 0,1,96
K 2,3,112
add x6,x6,#1
cmp x6,x1
b.lo .Lm14_loop
K 9,10,128
K 11,12,144
K 13,14,160
K 15,16,176
stp x9,x10,[x5,#0]
stp x11,x12,[x5,#16]
stp x13,x14,[x5,#32]
stp x15,x16,[x5,#48]
K 27,28,272
K 25,26,256
K 23,24,240
K 21,22,224
K 19,20,208
K 29,30,192
add sp,sp,#288
.Lm14_ret:
ret
.size _w19_garner_m14_u384_asm,.-_w19_garner_m14_u384_asm
.p2align 4
.globl _w19_pack_shoup_6w384_asm
.type _w19_pack_shoup_6w384_asm,%function
_w19_pack_shoup_6w384_asm:
cbz x2,.Lp6w_ret
sub sp,sp,#96
M 29,30,0
M 19,20,16
M 21,22,32
M 23,24,48
M 25,26,64
M 27,28,80
mov x16,x0
mov x17,x1
lsl x4,x2,#1
I 19,20,3,0
lsr x20,x20,#56
I 21,22,3,16
I 23,24,3,32
I 25,26,3,48
I 27,28,3,64
I 29,30,3,80
.p2align 4
.Lp6w_lp:
ld64b x8,[x17]
add x17,x17,#64
mov x6,x14
mov x7,x15
GP x0,x8,x9,x10,x11,x12,x13
ld64b x8,[x17]
add x17,x17,#64
mov x2,x12
mov x3,x13
mov x5,x14
mov x12,x15
GP x1,x6,x7,x8,x9,x10,x11
mov x6,x12
ld64b x8,[x17]
add x17,x17,#64
stp x0,x1,[x16],#16
mov x0,x14
mov x1,x15
GP x2,x2,x3,x5,x6,x8,x9
GP x3,x10,x11,x12,x13,x0,x1
stp x2,x3,[x16],#16
subs x4,x4,#1
b.ne .Lp6w_lp
K 27,28,80
K 25,26,64
K 23,24,48
K 21,22,32
K 19,20,16
K 29,30,0
add sp,sp,#96
.Lp6w_ret:
ret
.size _w19_pack_shoup_6w384_asm,.-_w19_pack_shoup_6w384_asm
.macro W20_SMONT pr,pa,pb,pq,pi,pt,pu,pv
mul \pt,\pa,\pb
smulh \pu,\pa,\pb
mul \pv,\pt,\pi
smulh \pv,\pv,\pq
sub \pr,\pu,\pv
.endm
.macro W20_SHOUP pr,px,pc,ps,pq,pt,pu
smulh \pt,\px,\ps
mul \pu,\px,\pc
msub \pr,\pt,\pq,\pu
.endm
.macro W20_NG_ROOT is_first
ld64b x0,[x17]
add x17,x17,#64
madd x8,x20,x0,x19
madd x8,x21,x1,x8
madd x8,x22,x2,x8
madd x8,x23,x3,x8
madd x8,x24,x4,x8
madd x9,x26,x0,x25
madd x9,x27,x1,x9
madd x9,x28,x2,x9
madd x9,x29,x3,x9
madd x9,x30,x4,x9
W20_SMONT x8,x8,x8,x14,x15,x0,x1,x2
W20_SMONT x9,x9,x9,x14,x15,x0,x1,x2
W20_SHOUP x8,x8,x5,x6,x14,x0,x1
add x8,x8,x9
.if \is_first
mov x16,x8
.else
W20_SMONT x16,x16,x8,x14,x15,x0,x1,x2
.endif
.endm
.macro W20_NF_ROOT is_first
ld64b x0,[x17]
add x17,x17,#64
madd x8,x20,x0,x19
madd x8,x21,x1,x8
madd x8,x22,x2,x8
madd x8,x23,x3,x8
madd x8,x24,x4,x8
madd x9,x26,x0,x25
madd x9,x27,x1,x9
madd x9,x28,x2,x9
madd x9,x29,x3,x9
madd x9,x30,x4,x9
W20_SMONT x8,x8,x8,x14,x15,x0,x1,x2
W20_SMONT x9,x9,x9,x14,x15,x0,x1,x2
ld64b x0,[x17]
add x17,x17,#64
W20_SHOUP x10,x9,x0,x1,x14,x12,x13
sub x10,x8,x10
W20_SHOUP x11,x9,x2,x3,x14,x12,x13
sub x11,x8,x11
W20_SHOUP x12,x9,x4,x5,x14,x0,x1
sub x12,x8,x12
W20_SHOUP x13,x9,x6,x7,x14,x0,x1
sub x13,x8,x13
W20_SMONT x10,x10,x11,x14,x15,x0,x1,x2
W20_SMONT x12,x12,x13,x14,x15,x0,x1,x2
W20_SMONT x10,x10,x12,x14,x15,x0,x1,x2
.if \is_first
mov x16,x10
.else
W20_SMONT x16,x16,x10,x14,x15,x0,x1,x2
.endif
.endm
.macro W20_GSTEP pr,px,pq
ldp x0,x1,[x17],#16
sub x2,\pr,\px
smulh x3,x2,x1
mul x4,x2,x0
msub \pr,x3,\pq,x4
.endm
.macro W20_GCANON pr,pq
add x0,\pr,\pq
cmp \pr,#0
csel \pr,x0,\pr,lt
subs x0,\pr,\pq
csel \pr,x0,\pr,hs
.endm
.macro W20_MLIMB pa,px
ldr x11,[x17],#8
mul x12,\px,x11
umulh x13,\px,x11
adds x12,x12,x10
adc x13,x13,xzr
adds \pa,\pa,x12
adc x10,x13,xzr
.endm
.macro W20_MLIMB_FIRST pa,px
ldr x11,[x17],#8
mul x12,\px,x11
umulh x10,\px,x11
adds \pa,\pa,x12
adc x10,x10,xzr
.endm
.p2align 4
.globl _w20_norm_g_full_asm
.type _w20_norm_g_full_asm,%function
_w20_norm_g_full_asm:
stp x19,x20,[sp,#-240]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x3,x4,[sp,#96]
ldrsh x19,[x0,#0]
ldrsh x20,[x0,#2]
ldrsh x21,[x0,#4]
ldrsh x22,[x0,#6]
ldrsh x23,[x0,#8]
ldrsh x24,[x0,#10]
ldrsh x25,[x1,#0]
ldrsh x26,[x1,#2]
ldrsh x27,[x1,#4]
ldrsh x28,[x1,#6]
ldrsh x29,[x1,#8]
ldrsh x30,[x1,#10]
mov x17,x2
add x13,sp,#112
mov x12,#9
.L__w20_norm_g_full_asm_ploop:
stp x12,x13,[sp,#192]
ldp x14,x15,[x17]
ldr x7,[x17,#16]
str x7,[sp,#208]
add x17,x17,#64
W20_NG_ROOT 1
W20_NG_ROOT 0
W20_NG_ROOT 0
W20_NG_ROOT 0
W20_NG_ROOT 0
W20_NG_ROOT 0
ldr x7,[sp,#208]
W20_SMONT x16,x16,x7,x14,x15,x0,x1,x2
add x0,x16,x14
cmp x16,#0
csel x16,x0,x16,lt
ldp x12,x13,[sp,#192]
str x16,[x13],#8
subs x12,x12,#1
b.ne .L__w20_norm_g_full_asm_ploop
ldr x17,[sp,#96]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldr x27,[sp,#176]
ldr x8,[x17],#8
ldr x9,[x17],#8
ldr x10,[x17],#8
ldr x11,[x17],#8
ldr x12,[x17],#8
ldr x13,[x17],#8
ldr x14,[x17],#8
ldr x15,[x17],#8
W20_GSTEP x20,x19,x8
W20_GSTEP x21,x19,x9
W20_GSTEP x22,x19,x10
W20_GSTEP x23,x19,x11
W20_GSTEP x24,x19,x12
W20_GSTEP x25,x19,x13
W20_GSTEP x26,x19,x14
W20_GSTEP x27,x19,x15
W20_GCANON x20,x8
W20_GSTEP x21,x20,x9
W20_GSTEP x22,x20,x10
W20_GSTEP x23,x20,x11
W20_GSTEP x24,x20,x12
W20_GSTEP x25,x20,x13
W20_GSTEP x26,x20,x14
W20_GSTEP x27,x20,x15
W20_GCANON x21,x9
W20_GSTEP x22,x21,x10
W20_GSTEP x23,x21,x11
W20_GSTEP x24,x21,x12
W20_GSTEP x25,x21,x13
W20_GSTEP x26,x21,x14
W20_GSTEP x27,x21,x15
W20_GCANON x22,x10
W20_GSTEP x23,x22,x11
W20_GSTEP x24,x22,x12
W20_GSTEP x25,x22,x13
W20_GSTEP x26,x22,x14
W20_GSTEP x27,x22,x15
W20_GCANON x23,x11
W20_GSTEP x24,x23,x12
W20_GSTEP x25,x23,x13
W20_GSTEP x26,x23,x14
W20_GSTEP x27,x23,x15
W20_GCANON x24,x12
W20_GSTEP x25,x24,x13
W20_GSTEP x26,x24,x14
W20_GSTEP x27,x24,x15
W20_GCANON x25,x13
W20_GSTEP x26,x25,x14
W20_GSTEP x27,x25,x15
W20_GCANON x26,x14
W20_GSTEP x27,x26,x15
W20_GCANON x27,x15
mov x0,x19
mov x1,xzr
mov x2,xzr
mov x3,xzr
mov x4,xzr
mov x5,xzr
mov x6,xzr
mov x7,xzr
W20_MLIMB_FIRST x0,x20
adds x1,x1,x10
adcs x2,x2,xzr
adcs x3,x3,xzr
adcs x4,x4,xzr
adcs x5,x5,xzr
adcs x6,x6,xzr
adcs x7,x7,xzr
W20_MLIMB_FIRST x0,x21
W20_MLIMB x1,x21
adds x2,x2,x10
adcs x3,x3,xzr
adcs x4,x4,xzr
adcs x5,x5,xzr
adcs x6,x6,xzr
adcs x7,x7,xzr
W20_MLIMB_FIRST x0,x22
W20_MLIMB x1,x22
W20_MLIMB x2,x22
adds x3,x3,x10
adcs x4,x4,xzr
adcs x5,x5,xzr
adcs x6,x6,xzr
adcs x7,x7,xzr
W20_MLIMB_FIRST x0,x23
W20_MLIMB x1,x23
W20_MLIMB x2,x23
W20_MLIMB x3,x23
adds x4,x4,x10
adcs x5,x5,xzr
adcs x6,x6,xzr
adcs x7,x7,xzr
W20_MLIMB_FIRST x0,x24
W20_MLIMB x1,x24
W20_MLIMB x2,x24
W20_MLIMB x3,x24
W20_MLIMB x4,x24
adds x5,x5,x10
adcs x6,x6,xzr
adcs x7,x7,xzr
W20_MLIMB_FIRST x0,x25
W20_MLIMB x1,x25
W20_MLIMB x2,x25
W20_MLIMB x3,x25
W20_MLIMB x4,x25
adds x5,x5,x10
adcs x6,x6,xzr
adcs x7,x7,xzr
W20_MLIMB_FIRST x0,x26
W20_MLIMB x1,x26
W20_MLIMB x2,x26
W20_MLIMB x3,x26
W20_MLIMB x4,x26
W20_MLIMB x5,x26
adds x6,x6,x10
adcs x7,x7,xzr
W20_MLIMB_FIRST x0,x27
W20_MLIMB x1,x27
W20_MLIMB x2,x27
W20_MLIMB x3,x27
W20_MLIMB x4,x27
W20_MLIMB x5,x27
W20_MLIMB x6,x27
adds x7,x7,x10
ldr x11,[x17]
subs xzr,x11,x0
ldr x11,[x17,#8]
sbcs xzr,x11,x1
ldr x11,[x17,#16]
sbcs xzr,x11,x2
ldr x11,[x17,#24]
sbcs xzr,x11,x3
ldr x11,[x17,#32]
sbcs xzr,x11,x4
ldr x11,[x17,#40]
sbcs xzr,x11,x5
ldr x11,[x17,#48]
sbcs xzr,x11,x6
ldr x11,[x17,#56]
sbcs xzr,x11,x7
b.hs .L__w20_norm_g_full_asm_store
add x17,x17,#64
ldr x11,[x17]
subs x0,x11,x0
ldr x11,[x17,#8]
sbcs x1,x11,x1
ldr x11,[x17,#16]
sbcs x2,x11,x2
ldr x11,[x17,#24]
sbcs x3,x11,x3
ldr x11,[x17,#32]
sbcs x4,x11,x4
ldr x11,[x17,#40]
sbcs x5,x11,x5
ldr x11,[x17,#48]
sbcs x6,x11,x6
ldr x11,[x17,#56]
sbcs x7,x11,x7
.L__w20_norm_g_full_asm_store:
ldr x12,[sp,#104]
stp x0,x1,[x12,#0]
stp x2,x3,[x12,#16]
stp x4,x5,[x12,#32]
stp x6,x7,[x12,#48]
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#240
ret
.size _w20_norm_g_full_asm,.-_w20_norm_g_full_asm
.p2align 4
.globl _w20_norm_f_full_asm
.type _w20_norm_f_full_asm,%function
_w20_norm_f_full_asm:
stp x19,x20,[sp,#-240]!
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x3,x4,[sp,#96]
ldrsh x19,[x0,#0]
ldrsh x20,[x0,#2]
ldrsh x21,[x0,#4]
ldrsh x22,[x0,#6]
ldrsh x23,[x0,#8]
ldrsh x24,[x0,#10]
ldrsh x25,[x1,#0]
ldrsh x26,[x1,#2]
ldrsh x27,[x1,#4]
ldrsh x28,[x1,#6]
ldrsh x29,[x1,#8]
ldrsh x30,[x1,#10]
mov x17,x2
add x13,sp,#112
mov x12,#8
.L__w20_norm_f_full_asm_ploop:
stp x12,x13,[sp,#192]
ldp x14,x15,[x17]
ldr x7,[x17,#16]
str x7,[sp,#208]
add x17,x17,#64
W20_NF_ROOT 1
W20_NF_ROOT 0
W20_NF_ROOT 0
W20_NF_ROOT 0
W20_NF_ROOT 0
W20_NF_ROOT 0
ldr x7,[sp,#208]
W20_SMONT x16,x16,x7,x14,x15,x0,x1,x2
add x0,x16,x14
cmp x16,#0
csel x16,x0,x16,lt
ldp x12,x13,[sp,#192]
str x16,[x13],#8
subs x12,x12,#1
b.ne .L__w20_norm_f_full_asm_ploop
ldr x17,[sp,#96]
ldp x19,x20,[sp,#112]
ldp x21,x22,[sp,#128]
ldp x23,x24,[sp,#144]
ldp x25,x26,[sp,#160]
ldr x8,[x17],#8
ldr x9,[x17],#8
ldr x10,[x17],#8
ldr x11,[x17],#8
ldr x12,[x17],#8
ldr x13,[x17],#8
ldr x14,[x17],#8
W20_GSTEP x20,x19,x8
W20_GSTEP x21,x19,x9
W20_GSTEP x22,x19,x10
W20_GSTEP x23,x19,x11
W20_GSTEP x24,x19,x12
W20_GSTEP x25,x19,x13
W20_GSTEP x26,x19,x14
W20_GCANON x20,x8
W20_GSTEP x21,x20,x9
W20_GSTEP x22,x20,x10
W20_GSTEP x23,x20,x11
W20_GSTEP x24,x20,x12
W20_GSTEP x25,x20,x13
W20_GSTEP x26,x20,x14
W20_GCANON x21,x9
W20_GSTEP x22,x21,x10
W20_GSTEP x23,x21,x11
W20_GSTEP x24,x21,x12
W20_GSTEP x25,x21,x13
W20_GSTEP x26,x21,x14
W20_GCANON x22,x10
W20_GSTEP x23,x22,x11
W20_GSTEP x24,x22,x12
W20_GSTEP x25,x22,x13
W20_GSTEP x26,x22,x14
W20_GCANON x23,x11
W20_GSTEP x24,x23,x12
W20_GSTEP x25,x23,x13
W20_GSTEP x26,x23,x14
W20_GCANON x24,x12
W20_GSTEP x25,x24,x13
W20_GSTEP x26,x24,x14
W20_GCANON x25,x13
W20_GSTEP x26,x25,x14
W20_GCANON x26,x14
mov x0,x19
mov x1,xzr
mov x2,xzr
mov x3,xzr
mov x4,xzr
mov x5,xzr
mov x6,xzr
W20_MLIMB_FIRST x0,x20
adds x1,x1,x10
adcs x2,x2,xzr
adcs x3,x3,xzr
adcs x4,x4,xzr
adcs x5,x5,xzr
adcs x6,x6,xzr
W20_MLIMB_FIRST x0,x21
W20_MLIMB x1,x21
adds x2,x2,x10
adcs x3,x3,xzr
adcs x4,x4,xzr
adcs x5,x5,xzr
adcs x6,x6,xzr
W20_MLIMB_FIRST x0,x22
W20_MLIMB x1,x22
W20_MLIMB x2,x22
adds x3,x3,x10
adcs x4,x4,xzr
adcs x5,x5,xzr
adcs x6,x6,xzr
W20_MLIMB_FIRST x0,x23
W20_MLIMB x1,x23
W20_MLIMB x2,x23
W20_MLIMB x3,x23
adds x4,x4,x10
adcs x5,x5,xzr
adcs x6,x6,xzr
W20_MLIMB_FIRST x0,x24
W20_MLIMB x1,x24
W20_MLIMB x2,x24
W20_MLIMB x3,x24
W20_MLIMB x4,x24
adds x5,x5,x10
adcs x6,x6,xzr
W20_MLIMB_FIRST x0,x25
W20_MLIMB x1,x25
W20_MLIMB x2,x25
W20_MLIMB x3,x25
W20_MLIMB x4,x25
adds x5,x5,x10
adcs x6,x6,xzr
W20_MLIMB_FIRST x0,x26
W20_MLIMB x1,x26
W20_MLIMB x2,x26
W20_MLIMB x3,x26
W20_MLIMB x4,x26
W20_MLIMB x5,x26
adds x6,x6,x10
ldr x11,[x17]
subs xzr,x11,x0
ldr x11,[x17,#8]
sbcs xzr,x11,x1
ldr x11,[x17,#16]
sbcs xzr,x11,x2
ldr x11,[x17,#24]
sbcs xzr,x11,x3
ldr x11,[x17,#32]
sbcs xzr,x11,x4
ldr x11,[x17,#40]
sbcs xzr,x11,x5
ldr x11,[x17,#48]
sbcs xzr,x11,x6
b.hs .L__w20_norm_f_full_asm_store
add x17,x17,#56
ldr x11,[x17]
subs x0,x11,x0
ldr x11,[x17,#8]
sbcs x1,x11,x1
ldr x11,[x17,#16]
sbcs x2,x11,x2
ldr x11,[x17,#24]
sbcs x3,x11,x3
ldr x11,[x17,#32]
sbcs x4,x11,x4
ldr x11,[x17,#40]
sbcs x5,x11,x5
ldr x11,[x17,#48]
sbcs x6,x11,x6
.L__w20_norm_f_full_asm_store:
ldr x12,[sp,#104]
stp x0,x1,[x12,#0]
stp x2,x3,[x12,#16]
stp x4,x5,[x12,#32]
str x6,[x12,#48]
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#240
ret
.size _w20_norm_f_full_asm,.-_w20_norm_f_full_asm
.macro LD64_0 p
ld64b x0,[\p]
.endm
.macro ST64_0 p
st64b x0,[\p]
.endm
.macro LD64_8 p
ld64b x8,[\p]
.endm
.macro ST64_8 p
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
ST64_0 \p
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
ST64_0 \p
.endm
.p2align 4
.globl w21_b15_build_batch_fwd_ls64
.type w21_b15_build_batch_fwd_ls64,%function
w21_b15_build_batch_fwd_ls64:
cbz x1,.Lw21_f_ret0
cbz x3,.Lw21_f_ret0
stp x29,x30,[sp,#-96]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
mov x29,x0
mov x30,x1
mov x27,x3
mov x19,x2
add x20,x2,#1
add x21,x2,#2
add x22,x2,#3
add x23,x2,#4
add x24,x2,#5
add x25,x2,#6
add x26,x2,#7
lsr x16,x30,#3
cbz x16,.Lw21_f_remp
lsr x17,x27,#3
cbz x17,.Lw21_f_tail_a
.p2align 4
.Lw21_f_a8:
mov x28,x29
lsr x16,x30,#3
.Lw21_f_g8:
LD64_8 x28
W21_T8F x8
W21_T8F x9
W21_T8F x10
W21_T8F x11
W21_T8F x12
W21_T8F x13
W21_T8F x14
W21_T8F x15
ST64_8 x28
add x28,x28,#64
subs x16,x16,#1
b.ne .Lw21_f_g8
add x19,x19,#8
add x20,x20,#8
add x21,x21,#8
add x22,x22,#8
add x23,x23,#8
add x24,x24,#8
add x25,x25,#8
add x26,x26,#8
subs x17,x17,#1
b.ne .Lw21_f_a8
.Lw21_f_tail_a:
and x17,x27,#7
cbz x17,.Lw21_f_remp
.Lw21_f_a1:
mov x28,x29
bic x16,x30,#7
.Lw21_f_a1p:
ldr x8,[x28]
ldr x0,[x8]
str x19,[x0],#8
str x0,[x8],#8
str x8,[x28],#8
subs x16,x16,#1
b.ne .Lw21_f_a1p
add x19,x19,#1
subs x17,x17,#1
b.ne .Lw21_f_a1
.Lw21_f_remp:
and x16,x30,#7
cbz x16,.Lw21_f_done
bic x15,x30,#7
add x28,x29,x15,lsl #3
sub x19,x19,x27
cbz x15,.Lw21_f_rp_reset
b .Lw21_f_rp_loop
.Lw21_f_rp_reset:
add x19,x19,x27
.Lw21_f_rp_loop:
ldr x8,[x28]
mov x17,x27
mov x15,x19
.Lw21_f_rp_a:
ldr x0,[x8]
str x15,[x0],#8
str x0,[x8],#8
add x15,x15,#1
subs x17,x17,#1
b.ne .Lw21_f_rp_a
str x8,[x28],#8
subs x16,x16,#1
b.ne .Lw21_f_rp_loop
.Lw21_f_done:
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
.Lw21_f_ret0:
ret
.size w21_b15_build_batch_fwd_ls64,.-w21_b15_build_batch_fwd_ls64
.p2align 4
.globl w21_b15_build_batch_rev_ls64
.type w21_b15_build_batch_rev_ls64,%function
w21_b15_build_batch_rev_ls64:
cbz x1,.Lw21_r_ret0
cbz x3,.Lw21_r_ret0
stp x29,x30,[sp,#-96]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
mov x29,x0
mov x30,x1
mov x27,x3
mov x19,x2
add x20,x2,#1
add x21,x2,#2
add x22,x2,#3
add x23,x2,#4
add x24,x2,#5
add x25,x2,#6
add x26,x2,#7
lsr x16,x30,#3
cbz x16,.Lw21_r_remp
lsr x17,x27,#3
cbz x17,.Lw21_r_tail_a
.p2align 4
.Lw21_r_a8:
mov x28,x29
lsr x16,x30,#3
.Lw21_r_g8:
LD64_8 x28
W21_T8R x8
W21_T8R x9
W21_T8R x10
W21_T8R x11
W21_T8R x12
W21_T8R x13
W21_T8R x14
W21_T8R x15
ST64_8 x28
add x28,x28,#64
subs x16,x16,#1
b.ne .Lw21_r_g8
add x19,x19,#8
add x20,x20,#8
add x21,x21,#8
add x22,x22,#8
add x23,x23,#8
add x24,x24,#8
add x25,x25,#8
add x26,x26,#8
subs x17,x17,#1
b.ne .Lw21_r_a8
.Lw21_r_tail_a:
and x17,x27,#7
cbz x17,.Lw21_r_remp
.Lw21_r_a1:
mov x28,x29
bic x16,x30,#7
.Lw21_r_a1p:
ldr x8,[x28]
sub x8,x8,#8
ldr x0,[x8]
str x19,[x0],#8
str x0,[x8]
str x8,[x28],#8
subs x16,x16,#1
b.ne .Lw21_r_a1p
add x19,x19,#1
subs x17,x17,#1
b.ne .Lw21_r_a1
.Lw21_r_remp:
and x16,x30,#7
cbz x16,.Lw21_r_done
bic x15,x30,#7
add x28,x29,x15,lsl #3
sub x19,x19,x27
cbz x15,.Lw21_r_rp_reset
b .Lw21_r_rp_loop
.Lw21_r_rp_reset:
add x19,x19,x27
.Lw21_r_rp_loop:
ldr x8,[x28]
mov x17,x27
mov x15,x19
.Lw21_r_rp_a:
sub x8,x8,#8
ldr x0,[x8]
str x15,[x0],#8
str x0,[x8]
add x15,x15,#1
subs x17,x17,#1
b.ne .Lw21_r_rp_a
str x8,[x28],#8
subs x16,x16,#1
b.ne .Lw21_r_rp_loop
.Lw21_r_done:
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
.Lw21_r_ret0:
ret
.size w21_b15_build_batch_rev_ls64,.-w21_b15_build_batch_rev_ls64
.p2align 4
.globl w21_pt_build_rem3_fill_ls64_asm
.type w21_pt_build_rem3_fill_ls64_asm,%function
w21_pt_build_rem3_fill_ls64_asm:
cbz x1,.Lpf_done
stp x29,x30,[sp,#-48]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
mov x9,x0
mov x10,x1
mov x11,x2
mov x12,x3
mov x13,x4
mov x14,#0
.Lpf_seg:
ldr x0,[x12,x14,lsl #3]
cbz x14,.Lpf_lo0
sub x15,x14,#1
ldr x15,[x11,x15,lsl #3]
b .Lpf_got_lo
.Lpf_lo0:
mov x15,#0
.Lpf_got_lo:
cmp x14,x13
b.hs .Lpf_last
ldr x16,[x11,x14,lsl #3]
cmp x16,x10
csel x16,x10,x16,hi
b .Lpf_got_hi
.Lpf_last:
mov x16,x10
.Lpf_got_hi:
cmp x15,x16
b.hs .Lpf_next
add x17,x9,x15,lsl #3
sub x19,x16,x15
and x20,x15,#7
cbz x20,.Lpf_aligned
mov x21,#8
sub x20,x21,x20
cmp x19,x20
csel x20,x19,x20,lo
sub x19,x19,x20
.Lpf_pre:
str x0,[x17],#8
subs x20,x20,#1
b.ne .Lpf_pre
.Lpf_aligned:
cmp x19,#8
b.lo .Lpf_tail
mov x1,x0
mov x2,x0
mov x3,x0
mov x4,x0
mov x5,x0
mov x6,x0
mov x7,x0
lsr x20,x19,#6
cbz x20,.Lpf_b8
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
cbz x20,.Lpf_tail
.Lpf_b8l:
ST64_0 x17
add x17,x17,#64
subs x20,x20,#1
b.ne .Lpf_b8l
.Lpf_tail:
and x19,x19,#7
cbz x19,.Lpf_next
.Lpf_tl:
str x0,[x17],#8
subs x19,x19,#1
b.ne .Lpf_tl
.Lpf_next:
add x14,x14,#1
cmp x14,x13
b.ls .Lpf_seg
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#48
.Lpf_done:
ret
.size w21_pt_build_rem3_fill_ls64_asm,.-w21_pt_build_rem3_fill_ls64_asm
.p2align 4
.globl w21_pt_build_cost_q38_batch_asm
.type w21_pt_build_cost_q38_batch_asm,%function
w21_pt_build_cost_q38_batch_asm:
cbz x1,.Lcq_zero
stp x29,x30,[sp,#-48]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
mov x8,#37
sub x9,x8,x5
mov x12,#1
add x10,x5,#1
lsl x13,x12,x10
sub x15,x13,#1
mov x20,#(1 << 38)
mov x21,#0
.Lcq_loop:
ldr x7,[x0],#8
cmp x7,#0
cneg x7,x7,lt
subs x7,x7,x2
b.ls .Lcq_zero_c0
lsr x7,x7,#13
mul x16,x7,x7
umulh x16,x16,x3
add x16,x16,x4
b .Lcq_bin
.Lcq_zero_c0:
mov x16,x4
.Lcq_bin:
cmp x16,x20
b.hi .Lcq_skip
lsr x17,x16,x9
cmp x17,x15
csel x17,x15,x17,hi
str w17,[x6,x21,lsl #2]
add x21,x21,#1
.Lcq_skip:
subs x1,x1,#1
b.ne .Lcq_loop
mov x0,x21
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#48
ret
.Lcq_zero:
mov x0,#0
ret
.size w21_pt_build_cost_q38_batch_asm,.-w21_pt_build_cost_q38_batch_asm
