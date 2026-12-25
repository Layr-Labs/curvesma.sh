.arch armv8.7-a+ls64
.text
.macro AQ a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro AS a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro AT a,b,c
stur x\a,[x\b,#-\c]
.endm
.macro AU a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro Zh a,b,c
add x\a,x\b,x\c
.endm
.macro Zi a,b,c
sub x\a,x\b,x\c
.endm
.macro Zs a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro y a,b,p
stp x\a,x\b,[x\p]
.endm
.macro Z6 a,b
mov w\a,w\b
.endm
.macro Zn a,b,c,d
msub x\a,x\b,x\c,x\d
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
.macro r a,b
adcs x\a,x\b,xzr
.endm
.macro a a,b
mov x\a,x\b
.endm
.macro c a,b,i
add x\a,x\b,#\i
.endm
.macro e a,b,c
adds x\a,x\b,x\c
.endm
.macro f a,b,c
sbcs x\a,x\b,x\c
.endm
.macro g a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro i a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro j a,p,o
ldr x\a,[x\p,#\o]
.endm
.macro k a,b,i
subs x\a,x\b,#\i
.endm
.macro l a,p
ldr x\a,[x\p]
.endm
.macro n a,o
ldr x\a,[sp,#\o]
.endm
.macro A a,b
mov x\a,x\b
.endm
.macro C a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro E a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro F a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro G a,b
ldr x\a,[sp,#\b]
.endm
.macro I a,b,c
sub x\a,x\b,#\c
.endm
.macro K a
mov x\a,xzr
.endm
.macro L a,b,c,d
AQ \a,\b,\c,\d
.endm
.macro M a,b
str x\a,[sp,#\b]
.endm
.macro N a,b
add x\a,sp,#\b
.endm
.macro O a,b,c
ccmp x\a,x\b,#\c,eq
.endm
.macro P a,b
csel x\a,xzr,x\b,lo
.endm
.macro R a,b,c
orr x\a,x\b,x\c
.endm
.macro T a,b
sbcs xzr,x\a,x\b
.endm
.macro U a,b
mov w\a,#\b
.endm
.macro W a,b
cmp x\a,x\b
.endm
.macro X a,b,c
ldp x\a,x\b,[x\c]
.endm
.macro Y a,b,c,d
extr x\a,x\b,x\c,#\d
.endm
.macro Z a,b
cmp x\a,#\b
.endm
.macro Aa a,b,c
umulh x\a,x\b,x\c
.endm
.macro Ab a,b,c
ldur x\a,[x\b,#\c]
.endm
.macro Ac a,b,c
subs x\a,x\b,x\c
.endm
.macro Ad a,b,c
adds x\a,x\b,x\c
.endm
.macro Ae a,b,c
mul x\a,x\b,x\c
.endm
.macro Af a,b,c
ldp x\a,x\b,[sp],#\c
.endm
.macro Ag a,b
cmp w\a,#\b
.endm
.macro Ah a,b,c
adc x\a,x\b,x\c
.endm
.macro Ai a
mov w\a,wzr
.endm
.macro Aj a,b,c,d
str x\a,[x\b,w\c,uxtw #\d]
.endm
.macro Ak a,b,c
lsr x\a,x\b,#\c
.endm
.macro Al a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro Am a,b,c
add w\a,w\b,#\c
.endm
.macro An a,b
ldr w\a,[sp,#\b]
.endm
.macro Ao a,b,c
sbc x\a,x\b,x\c
.endm
.macro Ap a
sub sp,sp,#\a
.endm
.macro Ar a
add sp,sp,#\a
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
.macro AW a
sbcs xzr,x11,x\a
.endm
.macro AX a
j 11,17,\a
.endm
.macro AZ a
mov x\a,xzr
.endm
.macro CB a,b
cinc x\a,x\b,hs
.endm
.macro CC a,b
csel x\a,x\b,xzr,lo
.endm
.macro CD a,b
subs \a,\b,#1
.endm
.macro CE a,b
eor x\a,x\b,#0x1
.endm
.macro CH
i 12,13,192
ldp x14,x15,[x17]
j 7,17,16
str x7,[sp,#208]
.endm
.macro CJ
c 17,17,64
.endm
.macro CK a,b,c
c \a,\a,\b
c \c,\c,\b
.endm
.macro CL
n 12,104
AQ 0,1,12,0
AQ 2,3,12,16
AQ 4,5,12,32
.endm
.macro E0 a,b,c,d,e
AX \a
f \b,\c,\b
AX \d
f \e,\c,\e
.endm
.macro E2
i 21,22,32
i 23,24,48
i 25,26,64
i 27,28,80
.endm
.macro E3
g 21,22,32
g 19,20,16
ldp x29,x30,[sp],#48
.endm
.macro E4 a,b
r \a,\a
r \b,\b
.endm
.macro E5
k 17,17,1
.endm
.macro E6
k 16,16,1
.endm
.macro E8
stp x29,x30,[sp,#-96]!
i 19,20,16
.endm
.macro E9
AW 2
AX 24
AW 3
AX 32
AW 4
AX 40
.endm
.macro ED
l 11,17
subs x0,x11,x0
E0 8,1,11,16,2
E0 24,3,11,32,4
.endm
.macro EE
ngcs xzr,x22
.endm
.macro EH
CK 19,8,20
CK 21,8,22
CK 23,8,24
.endm
.macro EI
o 11,17
o 12,17
o 13,17
o 14,17
.endm
.macro EJ
n 17,96
g 19,20,112
g 21,22,128
.endm
.globl w19_fb_roots_p66
.p2align 2
w19_fb_roots_p66:
DV
Ap 896
U 26,-1
Zt 3,.Lc
Zt 4,.Lc
Zt 5,.Lc
A 28,6
Zt 6,.Lc
Zt 7,.Lc
DD
Z 1,3
b.hi .Lc
Ec
tbz w23,#0,.Lc
Z 23,23
sbcs xzr,x22,xzr
b.lo .Lc
U 8,5
Ai 26
str wzr,[x7]
and x8,x23,x8
Z 8,1
b.ne .Lc
U 8,2
Zn 9,23,23,8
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
Zn 10,9,23,8
Ae 9,10,9
Zn 10,9,23,8
Ae 9,10,9
lsl x10,x23,#2
L 10,11,29,-192
Zn 8,9,23,8
Ae 8,8,9
mov x9,#-2
Zs 9,8,23,9
Ae 8,9,8
I 9,29,248
orr x9,x9,#0x4
M 9,192
AT 8,29,176
Zt 22,.L03
K 0
U 1,1
b .L04
.L03:
neg x8,x23
K 1
udiv x9,x8,x23
Zn 0,9,23,8
.L04:
and x8,x23,#0x7
U 21,16
L 0,1,29,-160
M 8,232
.L05:
CO
CP
CN
CD w21,w21
b.ne .L05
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
Zt 0,.Lc
F 0,1,29,-160
CP
M 25,240
CO
CN
F 25,21,29,-144
Z 26,1
E 1,0,288
b.ne .L06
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
b .L07
.L06:
adds x0,x23,#1
CB 1,22
Dg
CS
C3
Dh
CM
E 1,0,272
stp xzr,xzr,[sp,#32]
stp xzr,xzr,[sp,#16]
stp xzr,xzr,[sp,#64]
.L07:
adds x0,x19,#1
M 26,80
cset w1,hs
W 0,23
T 1,22
b.lo .L08
Dc
C6
Dy
.L08:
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
EE
AU 0,8,9,lo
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
k 8,23,3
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
.L09:
ldr w9,[x9]
str w8,[sp,#200]
cbz w9,.L0g
C 20,25,168
tbnz w8,#0,.L0a
C 2,3,168
Dx
CP
CQ
DO
DX
.L0a:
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
Zt 8,.LF1I
G 8,80
DO
DX
Z 8,1
b.ne .L0b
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
Zt 8,.LF1I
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
Zt 8,.LF1I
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
b .L0c
.L0b:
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
.L0c:
K 28
E 0,1,432
.L0d:
N 8,400
F 19,21,29,-160
Zh 8,8,28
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
b.gt .L0e
CZ
DP
DQ
CW
C 9,8,240
str x0,[x9,w26,sxtw #3]
str x1,[x8,w26,sxtw #3]
Am 26,26,1
.L0e:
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
Zt 8,.Lf
CZ
Dj
A 20,1
CW
Dc
C6
bl jacobi_66
Ag 0,1
b.ne .Lf
G 8,232
Z 8,3
b.ne .L0f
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
b.ne .Lf
An 8,204
Am 19,8,2
Ag 19,12
b.hi .Lf
CZ
Dn
DR
Z6 20,8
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
b .Lf
.L0f:
CZ
N 3,304
C4
C_
bl fp_sqrt
cbz w0,.Lf
C 9,8,304
R 10,9,8
Zt 10,.Lf
An 11,228
Ag 11,5
b.gt .Lf
N 10,528
add x10,x10,w11,sxtw #4
Am 11,11,1
str w11,[sp,#228]
y 9,8,10
.Lf:
c 28,28,16
Z 28,48
b.ne .L0d
G 28,160
.L0g:
G 9,192
An 10,200
Ai 8
tbnz w10,#0,.L09
An 8,228
Ag 8,1
b.lt .LN
G 1,536
G 0,528
CD w21,w8
E 0,1,400
b.eq .L0i
An 8,228
N 9,400
N 10,528
c 19,9,16
c 20,10,16
Z6 8,8
I 24,8,1
.L0h:
ldp x2,x3,[x20],#16
CS
CM
k 24,24,1
stp x0,x1,[x19],#16
b.ne .L0h
.L0i:
N 8,400
CZ
add x8,x8,w21,uxtw #4
X 0,1,8
CW
Dc
C6
Ds
Dr
Zt 8,.LN
F 2,3,29,-144
CS
CM
An 27,228
Do
A 20,1
Ag 27,1
b.eq .L0k
N 8,400
N 9,528
N 10,304
AS 8,8,21,4
AS 24,9,21,4
AS 21,10,21,4
I 25,8,16
.L0j:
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
b.gt .L0j
.L0k:
CZ
DB
C_
CW
An 9,228
G 15,184
K 8
N 10,304
E 0,1,304
Z6 9,9
.L0l:
An 14,204
Am 11,14,2
Ag 11,12
b.hi .L0m
AS 12,10,8,4
str w11,[sp,#204]
X 13,12,12
Aj 13,15,14,3
Aj 12,28,14,3
Am 14,14,1
Ac 13,23,13
Aj 13,15,14,3
Ao 12,22,12
Aj 12,28,14,3
.L0m:
c 8,8,1
W 9,8
b.ne .L0l
.LN:
G 8,152
An 9,204
str w9,[x8]
b .Lc
.LF1I:
Ai 26
.Lc:
Z6 0,26
Ar 896
C 20,19,80
C 22,21,64
C 24,23,48
C 26,25,32
C 28,27,16
Af 29,30,96
ret
.p2align 2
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
b.ne .L0n
adds x8,x23,#1
C0
CB 9,24
Y 0,9,8,2
Ak 1,9,2
bl fp_pow_neg2
C0
DA
DS
CR
W 1,22
O 0,21,0
b.ne .L0p
U 0,1
y 24,23,19
b .L0q
.L0n:
k 0,23,1
Dp
Ah 1,24,8
.L0o:
A 8,0
Y 0,1,0,1
Ak 1,1,1
tbz w8,#0,.L0o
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
.L0p:
Ai 0
.L0q:
CV
Dt
ret
.p2align 2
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
AU 1,11,1,lo
AU 8,10,0,lo
Zt 26,.LO
R 9,8,1
Zt 9,.LO
Di
A 2,26
.L0r:
DX
A 24,8
cbnz x1,.L0s
Ae 8,24,25
Aa 9,24,24
Ae 10,24,24
Zh 9,9,8
Zh 8,9,8
W 10,27
T 8,26
b.lo .L0v
.L0s:
A 1,2
C8
Du
Dy
A 8,0
Zt 25,.L0t
R 9,8,1
Dn
C3
cbnz x9,.L0r
.L0t:
Dn
b .L0u
.LO:
Di
.L0u:
R 9,8,1
A 24,8
Zt 9,.Ly
.L0v:
Eb
b.hs .LP
.L0w:
Ac 10,27,8
K 25
Ao 11,26,9
tbnz w10,#0,.Ly
Y 12,11,10,3
Zt 12,.L0y
clz x13,x12
U 14,65
Zi 13,14,13
U 14,1
Ak 13,13,1
lsl x14,x14,x13
.L0x:
A 13,14
udiv x14,x12,x14
Zh 14,14,13
Ak 14,14,1
W 14,13
b.lo .L0x
lsl x28,x13,#1
b .L0z
.LP:
Eb
b.lo .L0w
udiv x8,x0,x24
Zn 8,8,24,0
Dn
A 24,8
Zt 8,.Ly
b .LP
.L0y:
K 28
.L0z:
Y 10,11,10,1
Ak 11,11,1
sub w12,w28,#19
M 19,8
.L0A:
c 28,28,1
Am 12,12,1
Ae 13,28,28
Aa 14,28,28
W 10,13
T 11,14
b.hs .L0A
neg w19,w12
I 13,28,1
.L0B:
Ae 12,13,13
A 0,13
I 28,28,1
Am 19,19,1
Aa 14,13,13
I 13,13,1
W 10,12
T 11,14
b.lo .L0B
Y 10,14,12,63
adds x8,x8,x12,lsl #1
Ah 9,10,9
W 9,26
O 8,27,0
b.ne .Ly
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
b.ne .L0C
msub w10,w10,w8,w28
b .L0D
.L0C:
Ad 11,0,24
Ah 12,1,25
W 12,26
O 11,27,0
b.ne .Ly
Zn 11,10,8,28
U 12,19
madd w10,w10,w12,w19
Z 11,0
csel w10,wzr,w10,eq
.L0D:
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
b .L0E
.Ly:
Ai 0
.L0E:
C 20,19,96
C 22,21,80
C 24,23,64
C 26,25,48
C 28,27,32
C 29,30,16
Ar 112
ret
.p2align 2
u128_mod_small:
udiv x8,x0,x2
Zn 0,8,2,0
Zt 1,.L0F
DU
Zs 8,8,1,0
udiv x9,x8,x2
Zn 0,9,2,8
.L0F:
ret
.p2align 2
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
Zi 9,1,9
add x11,x11,x8,lsr #1
Ae 12,9,12
Zi 11,0,11
Zh 9,9,11
Z 9,2
cset w9,hi
adds x8,x12,x8,lsr #1
cset w11,hs
Ad 0,8,9
Ah 1,11,10
ret
.p2align 2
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
b.ne .L0G
adds x8,x22,#1
C0
CB 9,23
Y 0,9,8,2
Ak 1,9,2
bl fp_pow_neg3
C0
Ec
DD
CR
W 1,24
O 0,21,0
b.ne .L0I
U 0,1
y 23,22,19
b .L0J
.L0G:
k 0,22,1
Dp
Ah 1,23,8
.L0H:
A 8,0
Y 0,1,0,1
Ak 1,1,1
tbz w8,#0,.L0H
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
.L0I:
Ai 0
.L0J:
CV
Dt
ret
.p2align 2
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
fp_sub:
Ac 8,0,2
Ao 9,1,3
T 1,3
CC 10,4
CC 11,5
Ad 0,8,10
Ah 1,9,11
ret
.p2align 2
u128_rem_66:
A 9,0
cbnz x3,.LQ
udiv x8,x9,x2
Zn 0,8,2,9
cbnz x1,.L0K
K 8
b .LR
.LQ:
A 0,9
A 8,1
Ac 9,9,2
Ao 1,1,3
T 8,3
b.hs .LQ
b .LR
.L0K:
DU
Ae 9,1,8
Aa 8,1,8
Ad 9,9,0
CB 10,8
.L0L:
A 0,9
A 8,10
Ac 9,9,2
Ao 10,10,3
T 8,3
b.hs .L0L
.LR:
A 1,8
ret
.p2align 2
fp_mul:
Ae 9,2,0
j 8,4,48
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
CB 10,10
Ad 8,9,8
Zh 9,11,14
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
cbrt_fp:
Ap 192
X 8,9,2
E 28,27,112
E 26,25,128
DG
Dj
E 22,21,160
A 22,2
k 27,8,1
Dp
E 20,19,176
Ah 28,9,8
U 20,-1
E 29,30,96
E 24,23,144
N 29,96
str x3,[sp]
.L0M:
Di
DF
U 2,3
CY
cbnz x0,.L0N
Di
DF
Dg
A 27,0
A 28,1
Am 20,20,1
b .L0M
.L0N:
Z 0,2
b.ne .L0O
k 0,27,2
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
b.lo .LS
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
b .LT
.L0O:
k 0,27,1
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
b.lo .LS
CX
Dh
CT
CM
C7
CR
b .LT
.LS:
F 0,1,22,64
.LT:
F 24,8,22,64
E 26,25,8
E 1,0,40
W 1,8
AT 8,29,16
O 0,24,0
b.eq .LF6
ldr w8,[x22,#192]
Am 26,20,1
cbz w8,.LFI
F 28,8,22,144
AT 8,29,8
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
Z6 0,21
K 1
CT
CM
DJ
DZ
CT
DK
b .LF4
.LFe:
Z6 0,21
DJ
DZ
CT
bl fp_pow_small
.LF4:
Do
DS
Ag 26,2
Z6 25,20
AT 0,29,24
AT 1,29,8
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
CD w25,w25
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
.L0P:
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
CD w19,w19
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
AT 2,29,24
AT 3,29,8
CM
Dj
DS
CD w19,w20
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
CD w19,w19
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
b .L0Q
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
.L0Q:
Ab 27,29,-16
Z6 26,20
W 23,27
O 25,24,0
b.ne .L0P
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
y 19,20,8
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
fp_inv_std:
Dr
Zt 8,.LFx
CE 9,0
K 8
R 10,9,1
U 9,1
Zt 10,.LU
CE 10,2
R 10,10,3
Zt 10,.LU
K 11
K 10
K 8
U 9,1
A 13,2
A 12,3
.L0R:
tbnz w0,#0,.L0T
.L0S:
sbfx x14,x9,#0,#1
and x15,x14,x2
and x14,x14,x3
Ad 9,15,9
Z6 15,0
Y 0,1,0,1
Ah 8,14,8
Ak 1,1,1
Y 9,8,9,1
Ak 8,8,1
tbz w15,#1,.L0S
.L0T:
tbnz w13,#0,.L0V
.L0U:
sbfx x14,x11,#0,#1
and x15,x14,x2
and x14,x14,x3
Ad 11,15,11
Z6 15,13
Y 13,12,13,1
Ah 10,14,10
Ak 12,12,1
Y 11,10,11,1
Ak 10,10,1
tbz w15,#1,.L0U
.L0V:
W 0,13
T 1,12
b.hs .L0W
Ac 11,11,9
Ao 14,10,8
T 10,8
CC 10,3
CC 15,2
Ac 13,13,0
Ao 12,12,1
Ad 11,11,15
R 15,13,12
Ah 10,14,10
Zt 15,.LFx
b .LF1
.L0W:
Ac 9,9,11
Ao 14,8,10
T 8,10
CC 8,3
CC 15,2
Ac 0,0,13
Ao 1,1,12
Ad 9,9,15
R 15,0,1
Ah 8,14,8
Zt 15,.LFx
.LF1:
CE 14,0
R 14,14,1
Zt 14,.LFT
CE 14,13
R 14,14,12
cbnz x14,.L0R
b .LFT
.LFx:
Dx
ret
.LU:
A 11,8
A 10,8
.LFT:
CE 12,0
R 12,12,1
Z 12,0
AU 1,8,10,eq
AU 0,9,11,eq
ret
.p2align 2
fp_from_mont:
j 8,2,48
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
CB 13,14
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
cbrt_cardano_lucas_p2mod3:
DV
Ap 704
F 19,25,29,96
A 20,3
A 23,2
R 8,4,5
A 26,0
X 27,22,19
Zt 8,.L0X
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
Zt 8,.Lr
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
Zt 8,.Lr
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
CB 24,20
DW
U 2,3
A 1,24
CY
M 27,192
M 26,144
M 21,160
Zt 0,.L0Y
A 28,0
Ai 25
b .LFq
.L0X:
DW
C_
CX
CW
DJ
C6
Ds
Dr
Zt 8,.Lr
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
y 0,1,25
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
b .LV
.L0Y:
Ai 25
.L0Z:
DW
A 1,24
Dg
U 2,3
Ec
Dz
Am 25,25,1
CY
Zt 0,.L0Z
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
b.lo .LJ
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
Zt 8,.LJ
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
.LJ:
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
b.ne .Lr
F 11,8,26,16
C 10,9,416
W 9,8
O 10,11,0
b.ne .Lr
G 8,48
U 0,1
y 20,21,8
L 23,22,8,16
b .LV
.LFK:
F 8,9,29,-176
mvn w10,w20
add w21,w25,w10
Ag 21,1
E 8,9,368
F 8,11,29,-160
E 8,11,384
b.lt .LFh
.L10:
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
CD w21,w21
E 8,9,368
C 8,10,416
E 8,10,384
b.ne .L10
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
CD w21,w20
C 11,10,416
b.le .L11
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
CD w21,w21
C 11,10,320
b.ne .LFc
.L11:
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
Z6 25,20
F 11,10,29,-240
L 8,9,29,-176
C 12,8,352
W 10,28
O 11,23,0
L 12,8,29,-160
b.ne .LFr
F 9,8,29,-224
Z6 25,20
R 8,9,8
Zt 8,.LJ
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
Zt 9,.LK
Ag 25,2
b.lo .LK
.L12:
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
Zt 10,.LK
b.lo .L12
.LK:
tbz w8,#0,.Lr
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
.L13:
Ae 21,20,20
G 2,192
c 27,21,3
W 27,2
EE
b.hs .LFn
K 1
b .LFb
.LFn:
Di
K 1
C6
Dy
Dr
Zt 8,.LF7
A 27,0
.LFb:
G 2,192
Di
C6
M 1,136
Ds
Dr
Zt 8,.LF7
C 2,3,176
CU
M 27,104
CM
G 27,192
E 1,0,152
M 20,168
W 21,27
EE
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
.L14:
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
CD w20,w20
DD
b.ne .L14
.LFX:
C 9,8,120
W 22,9
O 21,8,0
b.ne .LFi
G 22,200
G 20,168
G 23,40
.LF7:
c 20,20,1
Z 20,512
b.ne .L13
.Lr:
Ai 0
.LV:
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
AS 8,8,8,1
lsl x0,x8,#2
W 0,24
EE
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
fp_sqr:
Ae 8,0,0
j 10,2,48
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
CB 10,10
Ad 8,9,8
Zh 9,11,17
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
jacobi_66:
R 9,0,1
Zt 9,.LFN
A 8,0
U 0,1
.L15:
Z 8,2
sbcs xzr,x1,xzr
b.lo .LFF
R 9,1,3
Zt 9,.L19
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
AU 8,11,8,ne
tbz w9,#0,.LW
and x9,x2,#0x7
Z 9,5
b.eq .L16
Z 9,3
b.ne .LW
.L16:
neg w0,w0
.LW:
CE 9,8
R 9,9,1
Zt 9,.LFF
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
cbnz x10,.L15
.LFN:
Ai 0
.LFF:
ret
.LF3:
rbit x9,x8
clz x9,x9
Zt 9,.LFA
tbz w9,#0,.LFP
and x10,x2,#0x7
Z 10,5
b.eq .L17
Z 10,3
b.ne .LFP
.L17:
neg w0,w0
.LFP:
lsr x8,x8,x9
Z 8,1
b.eq .LFF
.LFA:
W 8,2
b.hs .L18
and w9,w2,w8
mvn w9,w9
tst x9,#0x3
A 9,2
A 2,8
cneg w0,w0,eq
b .LFw
.L18:
A 9,8
.LFw:
Ac 8,9,2
b.eq .LFN
.L19:
Z 8,2
b.lo .LFF
b .LF3
.p2align 2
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
Zt 8,.LX
A 20,4
A 23,3
A 22,2
Dz
Dj
.L1a:
tbz w22,#0,.L1b
DN
Da
C3
Dm
A 4,20
CM
Dv
A 19,1
.L1b:
CE 8,22
R 8,8,23
Zt 8,.LX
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
cbnz x8,.L1a
.LX:
DN
Da
G 27,16
C 20,19,80
DL
ret
.p2align 2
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
b.ne .L1c
adds x8,x8,#1
DH
C_
CB 9,10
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
b.ne .L1d
U 0,1
y 24,23,19
b .L1e
.L1c:
ldr w9,[x21,#132]
cbz w9,.L1f
F 9,8,21,96
b .L1h
.L1d:
Ai 0
.L1e:
CV
Dt
ret
.L1f:
k 9,8,1
Dp
Ah 8,10,8
Ai 10
tbnz w9,#0,.LFd
A 11,9
.L1g:
Y 9,8,11,1
Ak 8,8,1
Z6 12,11
Am 10,10,1
A 11,9
tbz w12,#1,.L1g
.LFd:
L 9,8,21,96
str w10,[x21,#128]
.L1h:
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
fp_pow_neg2:
Al 29,30,-80
E 20,19,64
Dr
A 20,2
M 25,16
Dd
E 24,23,32
E 22,21,48
Zt 8,.L1k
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
b.lt .LY
.L1i:
C0
I 24,25,1
CR
I 8,25,65
lsr x9,x21,x24
Z 25,64
lsr x8,x19,x8
AU 8,8,9,hi
tbz w8,#0,.L1j
CO
CP
CN
CO
Dx
CP
CQ
.L1j:
c 8,24,1
A 25,24
Z 8,1
b.hi .L1i
b .LY
.L1k:
F 0,1,20,64
.LY:
C 20,19,64
G 25,16
C 22,21,48
C 24,23,32
Dt
ret
.p2align 2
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
.L1l:
A 0,26
DQ
C7
CR
Ag 19,1
U 24,1
cset w8,gt
W 1,21
O 0,23,0
b.eq .LL
Ag 19,2
b.lt .LL
.L1m:
C7
CR
Am 24,24,1
cmp w24,w19
cset w8,lt
W 1,21
O 0,23,0
b.eq .LL
cmp w24,w19
b.lt .L1m
.LL:
cbz w8,.LZ
mvn w8,w24
add w19,w19,w8
Ag 19,1
b.lt .LFU
.L1n:
Di
DF
C7
CR
A 27,0
CD w19,w19
A 28,1
b.ne .L1n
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
Z6 19,24
L 0,1,29,-16
b.ne .L1l
.LFy:
F 20,19,29,-16
C7
DP
Da
CR
C 9,8,16
W 1,9
O 0,8,0
b.ne .LZ
G 8,8
U 0,1
y 20,19,8
b .LFZ
.LZ:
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
fp_ts_prepare:
ldr w8,[x0,#132]
cbz w8,.L1o
ret
.L1o:
Al 29,30,-64
E 24,23,16
Dp
Dd
E 22,21,32
X 22,23,0
E 20,19,48
Do
k 21,22,1
Ah 20,23,8
Ai 8
tbnz w21,#0,.L1q
A 9,21
.L1p:
Y 21,20,9,1
Ak 20,20,1
Z6 10,9
Am 8,8,1
A 9,21
tbz w10,#1,.L1p
.L1q:
DH
DT
U 2,3
L 21,20,19,96
U 24,3
str w8,[x19,#128]
CY
Z 0,2
b.eq .LD
DH
DT
U 2,5
U 24,5
CY
and x8,x0,#0xe
Z 8,2
b.eq .LD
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
.LD:
Z6 0,24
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
b.eq .LD
Z 0,10
b.hi .L00
U 8,1
U 9,1408
lsl x8,x8,x0
tst x8,x9
b.eq .L00
U 24,11
b .LD
.L00:
U 24,13
.L1r:
Dn
K 1
C7
D_
bl jacobi_66
cmn w0,#1
b.eq .LFg
c 24,24,1
Z 24,512
b.ne .L1r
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
Zt 8,.LFL
A 20,3
A 24,2
clz x8,x3
clz x9,x2
F 2,3,19,80
X 22,28,19
U 10,63
stur w0,[x29,#-4]
Z6 0,0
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
.L1s:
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
AU 8,8,9,hi
tbz w8,#0,.L1y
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
b.eq .L1t
Ag 20,3
b.ne .L1u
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
b .L1x
.L1t:
A 25,27
A 26,28
b .L1w
.L1u:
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
b.ne .L1v
C3
DC
CT
A 5,21
CQ
b .LFB
.L1v:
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
.L1w:
A 28,21
.L1x:
ldr x20,[sp]
.L1y:
c 8,23,1
Z 8,1
b.hi .L1s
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
fp_pow_neg3:
Al 29,30,-96
E 20,19,80
Dr
A 20,2
M 27,16
Dd
Dk
Zt 8,.L1B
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
b.lt .L01
.L1z:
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
AU 8,8,9,hi
tbz w8,#0,.L1A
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
.L1A:
c 8,26,1
A 27,26
Z 8,1
b.hi .L1z
b .L01
.L1B:
F 24,25,20,64
.L01:
Dn
DQ
G 27,16
C 20,19,80
DL
ret
.p2align 2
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
y 0,1,8
C 24,23,64
C 28,27,32
C 29,30,16
Ar 112
ret
.p2align 2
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
Zt 8,.L02
clz x8,x25
clz x9,x21
U 10,63
eor w8,w8,#0x7f
sub w9,w10,w9
Z 25,0
csel w20,w9,w8,eq
tbnz w20,#31,.L02
E 26,24,32
A 27,0
A 28,1
G 26,40
L 22,21,29,-40
E 1,0,16
L 23,19,29,-24
M 25,48
.L1C:
Ab 9,29,-32
lsr x8,x25,x20
Z 20,63
Di
DF
Dc
lsr x9,x9,x20
DE
A 4,26
AU 25,8,9,hi
CM
F 2,3,29,-24
G 21,32
Ab 22,29,-40
C2
C5
CQ
Dz
AT 0,29,8
tbnz w25,#0,.L1D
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
b .L1E
.L1D:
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
.L1E:
G 25,48
Z 20,0
I 20,20,1
A 27,0
A 28,24
b.gt .L1C
b .L1F
.L02:
Dz
.L1F:
G 8,8
C 22,21,160
C 26,25,128
y 0,24,8
C 28,27,112
L 23,19,8,16
C 20,19,176
C 24,23,144
C 29,30,96
Ar 192
ret
.p2align 2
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
AT 8,29,8
CM
F 22,19,24,16
A 4,26
F 23,24,23,16
AT 0,29,16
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
y 0,1,23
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
.macro GS a,b,c,d
sub x10,x10,\a
ldp x12,x13,[\b,#\c]
smulh x14,x10,x13
mul x10,x10,x12
msub x10,x14,\d,x10
.endm
.macro GP a,b,c,d,e,f,g
umulh x14,\b,x20
umulh x15,\c,x22
Zh 14,14,15
madd \a,\c,x21,\b
umulh x15,\d,x24
madd \a,\d,x23,\a
Zh 14,14,15
umulh x15,\e,x26
madd \a,\e,x25,\a
Zh 14,14,15
umulh x15,\f,x28
madd \a,\f,x27,\a
Zh 14,14,15
umulh x15,\g,x30
madd \a,\g,x29,\a
Zh 14,14,15
msub \a,x14,x19,\a
umulh x14,\a,x20
msub \a,x14,x19,\a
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
GS x\a,x\b,\d,x\c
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
.globl _w22_crt14_priv2x30_u384_ls64_asm
_w22_crt14_priv2x30_u384_ls64_asm:
cbz x1,.Lw22c_ret
sub sp,sp,#128
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x3,x4,[sp,#96]
str x1,[sp,#112]
mov x27,x0
mov x28,x2
mov x0,xzr
mov x1,xzr
mov x2,xzr
mov x3,xzr
mov x4,xzr
mov x5,xzr
mov x6,xzr
mov x7,xzr
.p2align 4
.Lw22c_w:
mov x19,xzr
mov x20,xzr
mov x21,xzr
mov x22,xzr
mov x23,xzr
mov x24,xzr
mov x26,#32
ldp x29,x30,[sp,#96]
mov x25,#14
.Lw22c_p:
ldr x14,[x28],#8
ldr x15,[x29],#8
umulh x12,x14,x15
add x26,x26,x12
ubfx x15,x14,#0,#30
lsr x14,x14,#30
ldp x16,x17,[x30],#16
add x16,x16,x15,lsl #7
add x17,x17,x14,lsl #7
ld64b x8,[x16]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adcs x6,x6,x14
adcs x7,x7,x15
add x16,x16,#64
ld64b x8,[x16]
adcs x19,x19,x8
adcs x20,x20,x9
adcs x21,x21,x10
adcs x22,x22,x11
adcs x23,x23,x12
adc x24,x24,x13
ld64b x8,[x17]
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adcs x5,x5,x13
adcs x6,x6,x14
adcs x7,x7,x15
add x17,x17,#64
ld64b x8,[x17]
adcs x19,x19,x8
adcs x20,x20,x9
adcs x21,x21,x10
adcs x22,x22,x11
adcs x23,x23,x12
adc x24,x24,x13
subs x25,x25,#1
b.ne .Lw22c_p
add x29,x29,#16
lsr x26,x26,#56
add x16,x29,x26,lsl #7
ld64b x8,[x16]
subs x0,x0,x8
sbcs x1,x1,x9
sbcs x2,x2,x10
sbcs x3,x3,x11
sbcs x4,x4,x12
sbcs x5,x5,x13
sbcs x6,x6,x14
sbcs x7,x7,x15
add x16,x16,#64
ld64b x8,[x16]
sbcs x19,x19,x8
sbcs x20,x20,x9
sbcs x21,x21,x10
sbcs x22,x22,x11
sbcs x23,x23,x12
sbc x24,x24,x13
stp x0,x1,[x27],#16
stp x2,x3,[x27],#16
stp x4,x5,[x27],#16
mov x0,x6
mov x1,x7
mov x2,x19
mov x3,x20
mov x4,x21
mov x5,x22
mov x6,x23
mov x7,x24
ldr x16,[sp,#112]
subs x16,x16,#1
str x16,[sp,#112]
b.ne .Lw22c_w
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
.Lw22c_ret:
ret
.p2align 4
.globl _w19_pack_shoup_6w384_asm
_w19_pack_shoup_6w384_asm:
Zt 2,.Lz
sub sp,sp,#96
M 29,30,0
M 19,20,16
M 21,22,32
M 23,24,48
M 25,26,64
M 27,28,80
a 16,0
a 17,1
lsl x4,x2,#1
I 19,20,3,0
lsr x20,x20,#56
I 21,22,3,16
I 23,24,3,32
I 25,26,3,48
I 27,28,3,64
I 29,30,3,80
.p2align 4
.LE:
ld64b x8,[x17]
CJ
a 6,14
a 7,15
GP x0,x8,x9,x10,x11,x12,x13
ld64b x8,[x17]
CJ
a 2,12
a 3,13
a 5,14
a 12,15
GP x1,x6,x7,x8,x9,x10,x11
a 6,12
ld64b x8,[x17]
CJ
stp x0,x1,[x16],#16
a 0,14
a 1,15
GP x2,x2,x3,x5,x6,x8,x9
GP x3,x10,x11,x12,x13,x0,x1
stp x2,x3,[x16],#16
k 4,4,1
b.ne .LE
K 27,28,80
K 25,26,64
K 23,24,48
K 21,22,32
K 19,20,16
K 29,30,0
add sp,sp,#96
.Lz:
ret
.macro A4 a,b,c,d,e,f,g,h
mul \f,\b,\c
smulh \g,\b,\c
mul \h,\f,\e
smulh \h,\h,\d
sub \a,\g,\h
.endm
.macro A7 a,b,c,d,e,f,g
smulh \f,\b,\d
mul \g,\b,\c
msub \a,\f,\e,\g
.endm
.macro A5 is_first
ld64b x0,[x17]
add x17,x17,#64
Zs 8,20,0,19
Zs 8,21,1,8
Zs 8,22,2,8
Zs 8,23,3,8
Zs 8,24,4,8
Zs 9,26,0,25
Zs 9,27,1,9
Zs 9,28,2,9
Zs 9,29,3,9
Zs 9,30,4,9
A4 x8,x8,x8,x14,x15,x0,x1,x2
A4 x9,x9,x9,x14,x15,x0,x1,x2
A7 x8,x8,x5,x6,x14,x0,x1
Zh 8,8,9
.if \is_first
mov x16,x8
.else
A4 x16,x16,x8,x14,x15,x0,x1,x2
.endif
.endm
.macro A6 is_first
ld64b x0,[x17]
add x17,x17,#64
Zs 8,20,0,19
Zs 8,21,1,8
Zs 8,22,2,8
Zs 8,23,3,8
Zs 8,24,4,8
Zs 9,26,0,25
Zs 9,27,1,9
Zs 9,28,2,9
Zs 9,29,3,9
Zs 9,30,4,9
A4 x8,x8,x8,x14,x15,x0,x1,x2
A4 x9,x9,x9,x14,x15,x0,x1,x2
ld64b x0,[x17]
add x17,x17,#64
A7 x10,x9,x0,x1,x14,x12,x13
Zi 10,8,10
A7 x11,x9,x2,x3,x14,x12,x13
Zi 11,8,11
A7 x12,x9,x4,x5,x14,x0,x1
Zi 12,8,12
A7 x13,x9,x6,x7,x14,x0,x1
Zi 13,8,13
A4 x10,x10,x11,x14,x15,x0,x1,x2
A4 x12,x12,x13,x14,x15,x0,x1,x2
A4 x10,x10,x12,x14,x15,x0,x1,x2
.if \is_first
mov x16,x10
.else
A4 x16,x16,x10,x14,x15,x0,x1,x2
.endif
.endm
.macro A0 a,b,c
ldp x0,x1,[x17],#16
sub x2,\a,\b
smulh x3,x2,x1
mul x4,x2,x0
msub \a,x3,\c,x4
.endm
.macro A3 a,b
add x0,\a,\b
cmp \a,#0
csel \a,x0,\a,lt
subs x0,\a,\b
csel \a,x0,\a,hs
.endm
.macro A1 a,b
ldr x11,[x17],#8
mul x12,\b,x11
umulh x13,\b,x11
adds x12,x12,x10
adc x13,x13,xzr
adds \a,\a,x12
adc x10,x13,xzr
.endm
.macro A2 a,b
ldr x11,[x17],#8
mul x12,\b,x11
umulh x10,\b,x11
adds \a,\a,x12
adc x10,x10,xzr
.endm
.macro AV a,b,c
A0 x\a,x\b,x\c
.endm
.macro AY a,b
A1 x\a,x\b
.endm
.macro CA a
A2 x0,x\a
.endm
.macro CF a,b,c,d,e,f,g
AV \a,\b,\c
AV \d,\b,\e
AV \f,\b,\g
.endm
.macro CG a,b,c,d
r \a,\a
CA \b
AY \c,\b
AY \d,\b
.endm
.macro CI
A3 x20,x8
CF 21,20,9,22,10,23,11
CF 24,20,12,25,13,26,14
.endm
.macro E1 a,b,c,d,e,f
CG \a,\b,\c,\d
AY \e,\b
AY \f,\b
.endm
.macro E7
A3 x22,x10
CF 23,22,11,24,12,25,13
.endm
.p2align 4
.globl _w20_norm_g_full_asm
_w20_norm_g_full_asm:
.macro H
stp x19,x20,[sp,#-240]!
i 21,22,16
i 23,24,32
i 25,26,48
i 27,28,64
i 29,30,80
i 3,4,96
ldrsh x19,[x0,#0]
ldrsh x20,[x0,#2]
ldrsh x21,[x0,#4]
.endm
H
.macro D
ldrsh x22,[x0,#6]
ldrsh x23,[x0,#8]
ldrsh x24,[x0,#10]
ldrsh x25,[x1,#0]
ldrsh x26,[x1,#2]
ldrsh x27,[x1,#4]
ldrsh x28,[x1,#6]
ldrsh x29,[x1,#8]
ldrsh x30,[x1,#10]
a 17,2
.endm
D
add x13,sp,#112
mov x12,#9
.L0:
CH
CJ
A5 1
A5 0
A5 0
A5 0
A5 0
A5 0
n 7,208
.macro J
A4 x16,x16,x7,x14,x15,x0,x1,x2
Zh 0,16,14
cmp x16,#0
AU 16,0,16,lt
g 12,13,192
p 16,13
.endm
J
k 12,12,1
b.ne .L0
EJ
g 23,24,144
g 25,26,160
n 27,176
o 8,17
o 9,17
o 10,17
EI
o 15,17
CF 20,19,8,21,9,22,10
CF 23,19,11,24,12,25,13
AV 26,19,14
AV 27,19,15
CI
AV 27,20,15
A3 x21,x9
CF 22,21,10,23,11,24,12
CF 25,21,13,26,14,27,15
E7
AV 26,22,14
AV 27,22,15
A3 x23,x11
CF 24,23,12,25,13,26,14
AV 27,23,15
A3 x24,x12
CF 25,24,13,26,14,27,15
A3 x25,x13
AV 26,25,14
AV 27,25,15
A3 x26,x14
AV 27,26,15
A3 x27,x15
a 0,19
AZ 1
AZ 2
AZ 3
AZ 4
AZ 5
AZ 6
AZ 7
CA 20
e 1,1,10
E4 2,3
E4 4,5
E4 6,7
CA 21
AY 1,21
e 2,2,10
E4 3,4
E4 5,6
CG 7,22,1,2
e 3,3,10
E4 4,5
r 6,6
CG 7,23,1,2
AY 3,23
e 4,4,10
E4 5,6
E1 7,24,1,2,3,4
e 5,5,10
r 6,6
E1 7,25,1,2,3,4
e 5,5,10
r 6,6
E1 7,26,1,2,3,4
AY 5,26
e 6,6,10
E1 7,27,1,2,3,4
AY 5,27
AY 6,27
e 7,7,10
l 11,17
subs xzr,x11,x0
AX 8
AW 1
AX 16
E9
AW 5
AX 48
AW 6
AX 56
AW 7
b.hs .L1
CJ
ED
E0 40,5,11,48,6
AX 56
f 7,11,7
.L1:
CL
AQ 6,7,12,48
g 29,30,80
.macro m
g 27,28,64
g 25,26,48
g 23,24,32
g 21,22,16
ldp x19,x20,[sp],#240
ret
.endm
m
.p2align 4
.globl _w20_norm_f_full_asm
_w20_norm_f_full_asm:
H
D
add x13,sp,#112
mov x12,#8
.L2:
CH
CJ
A6 1
A6 0
A6 0
A6 0
A6 0
A6 0
n 7,208
J
k 12,12,1
b.ne .L2
EJ
g 23,24,144
g 25,26,160
o 8,17
o 9,17
o 10,17
EI
CF 20,19,8,21,9,22,10
CF 23,19,11,24,12,25,13
AV 26,19,14
CI
A3 x21,x9
CF 22,21,10,23,11,24,12
AV 25,21,13
AV 26,21,14
E7
AV 26,22,14
A3 x23,x11
CF 24,23,12,25,13,26,14
A3 x24,x12
AV 25,24,13
AV 26,24,14
A3 x25,x13
AV 26,25,14
A3 x26,x14
a 0,19
AZ 1
AZ 2
AZ 3
AZ 4
AZ 5
AZ 6
CA 20
e 1,1,10
E4 2,3
E4 4,5
r 6,6
CA 21
AY 1,21
e 2,2,10
E4 3,4
r 5,5
CG 6,22,1,2
e 3,3,10
E4 4,5
CG 6,23,1,2
AY 3,23
e 4,4,10
r 5,5
E1 6,24,1,2,3,4
e 5,5,10
E1 6,25,1,2,3,4
e 5,5,10
E1 6,26,1,2,3,4
AY 5,26
e 6,6,10
l 11,17
subs xzr,x11,x0
AX 8
AW 1
AX 16
E9
AW 5
AX 48
AW 6
b.hs .L3
c 17,17,56
ED
E0 40,5,11,48,6
.L3:
CL
str x6,[x12,#48]
g 29,30,80
m
.macro LD64_0 p
ld64b x0,[\p]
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
.macro EF a,b
W21_T8R \a
W21_T8R \b
.endm
.macro EG a,b
W21_T8F \a
W21_T8F \b
.endm
.p2align 4
.globl w21_b15_build_batch_fwd_ls64
w21_b15_build_batch_fwd_ls64:
Zt 1,.L7
Zt 3,.L7
E8
E2
a 29,0
a 30,1
.macro V
a 27,3
a 19,2
c 20,2,1
c 21,2,2
c 22,2,3
c 23,2,4
c 24,2,5
c 25,2,6
c 26,2,7
lsr x16,x30,#3
.endm
V
Zt 16,.L6
lsr x17,x27,#3
Zt 17,.Ld
.p2align 4
.Ls:
a 28,29
lsr x16,x30,#3
.Lt:
A8 x28
EG x8,x9
EG x10,x11
EG x12,x13
EG x14,x15
A9 x28
c 28,28,64
E6
b.ne .Lt
EH
CK 25,8,26
E5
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
E6
b.ne .Ln
c 19,19,1
E5
b.ne .Lu
.L6:
and x16,x30,#7
Zt 16,.Lh
bic x15,x30,#7
AS 28,29,15,3
Zi 19,19,27
Zt 15,.La
b .L4
.La:
Zh 19,19,27
.L4:
l 8,28
a 17,27
a 15,19
.Lg:
l 0,8
p 15,0
p 0,8
c 15,15,1
E5
b.ne .Lg
p 8,28
E6
b.ne .L4
.Lh:
.macro h
g 27,28,80
g 25,26,64
g 23,24,48
g 21,22,32
g 19,20,16
ldp x29,x30,[sp],#96
.endm
h
.L7:
ret
.p2align 4
.globl w21_b15_build_batch_rev_ls64
w21_b15_build_batch_rev_ls64:
Zt 1,.L9
Zt 3,.L9
E8
E2
a 29,0
a 30,1
V
Zt 16,.L8
lsr x17,x27,#3
Zt 17,.Le
.p2align 4
.Lv:
a 28,29
lsr x16,x30,#3
.Lw:
A8 x28
EF x8,x9
EF x10,x11
EF x12,x13
EF x14,x15
A9 x28
c 28,28,64
E6
b.ne .Lw
EH
CK 25,8,26
E5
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
E6
b.ne .Lo
c 19,19,1
E5
b.ne .Lx
.L8:
and x16,x30,#7
Zt 16,.Lj
bic x15,x30,#7
AS 28,29,15,3
Zi 19,19,27
Zt 15,.Lb
b .L5
.Lb:
Zh 19,19,27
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
E5
b.ne .Li
p 8,28
E6
b.ne .L5
.Lj:
h
.L9:
ret
.p2align 4
.globl w21_pt_build_rem3_fill_ls64_asm
w21_pt_build_rem3_fill_ls64_asm:
Zt 1,.LB
stp x29,x30,[sp,#-48]!
i 19,20,16
i 21,22,32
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
AU 16,10,16,hi
b .Lq
.LA:
a 16,10
.Lq:
cmp x15,x16
b.hs .Lm
AS 17,9,15,3
Zi 19,16,15
and x20,x15,#7
Zt 20,.Lk
mov x21,#8
Zi 20,21,20
cmp x19,x20
AU 20,19,20,lo
Zi 19,19,20
.LH:
p 0,17
k 20,20,1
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
ST64_0 x17
CJ
k 20,20,1
b.ne .LI
.Ll:
and x19,x19,#7
Zt 19,.Lm
.LM:
p 0,17
k 19,19,1
b.ne .LM
.Lm:
c 14,14,1
cmp x14,x13
b.ls .LF
E3
.LB:
ret
.p2align 4
.globl w21_pt_build_cost_q38_batch_asm
w21_pt_build_cost_q38_batch_asm:
Zt 1,.LC
stp x29,x30,[sp,#-48]!
i 19,20,16
i 21,22,32
mov x8,#37
Zi 9,8,5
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
k 1,1,1
b.ne .Lcq_loop
a 0,21
E3
ret
.LC:
mov x0,#0
ret
