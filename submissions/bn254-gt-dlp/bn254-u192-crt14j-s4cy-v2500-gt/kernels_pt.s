.arch armv8.7-a+ls64
.text
.macro _AA p1,p2,p3
adcs x\p1,x\p2,x\p3
.endm
.macro _AC p1
mov x\p1,xzr
.endm
.macro _AE p1,p2,p3
stp x\p1,x\p2,[sp,#\p3]
.endm
.macro _AF p1,p2,p3
ldp x\p1,x\p2,[sp,#\p3]
.endm
.macro _AG p1,p2,p3
str x\p1,[x\p2],#\p3
.endm
.macro _AH p1,p2,p3
sbcs x\p1,x\p2,x\p3
.endm
.macro _AI p1,p2
adcs x\p1,x\p2,xzr
.endm
.macro _AJ p1,p2,p3
add x\p1,x\p2,#\p3
.endm
.macro _AK p1,p2
mov x\p1,x\p2
.endm
.macro _AL p1,p2,p3,p4
madd x\p1,x\p2,x\p3,x\p4
.endm
.macro _AM p1,p2,p3
adds x\p1,x\p2,x\p3
.endm
.macro _AN p1,p2,p3
csel x\p1,x\p2,x\p3,hs
.endm
.macro _AO p1,p2,p3,p4
add x\p1,x\p2,x\p3,lsl #\p4
.endm
.macro _AP p1,p2,p3,p4
stp x\p1,x\p2,[x\p3],#\p4
.endm
.macro _AQ p1,p2,p3,p4
ldp x\p1,x\p2,[x\p3],#\p4
.endm
.macro _AR p1,p2,p3
lsr x\p1,x\p2,#\p3
.endm
.macro _AT p1,p2,p3
add x\p1,x\p2,x\p3
.endm
.macro _p
_s 12,13,192
ldp x14,x15,[x17]
_G 7,17,16
str x7,[sp,#208]
_a 17,17,64
.endm
.macro _t
ldr x17,[sp,#96]
_l 19,20,112
_l 21,22,128
_l 23,24,144
_l 25,26,160
.endm
.macro _v
_B 27,28,80
_B 25,26,64
_B 23,24,48
P5
ldp x29,x30,[sp],#96
.endm
.macro _w
_c 22,10
_g 23,22,11
_g 24,22,12
_g 25,22,13
_g 26,22,14
.endm
.macro _x
add x0,sp,#192
add x1,sp,#192
_H 2,19
_H 3,20
bl _w24_mont_sqr4_cios_asm
.endm
.macro _y
W20_MLIMB_FIRST x0,x21
W20_MLIMB x1,x21
_d 2,2,10
p5
p0
.endm
.macro _z
W20_MLIMB_FIRST x0,x20
_d 1,1,10
_f 2,2
p5
p0
.endm
.macro kA
_I 8,0
_I 9,0
_I 10,0
_I 11,0
_I 12,0
.endm
.macro kB
CX
C1
F 8,9,29,-48
.endm
.macro kC
C3
DC
.endm
.macro kD
C7
CR
.endm
.macro kE
CP
CN
.endm
.macro kF
A 27,0
A 28,1
.endm
.macro kG
Dc
C6
.endm
.macro kH
CM
CO
.endm
.macro _a a,b,c
add x\a,x\b,#\c
.endm
.macro _b a,b,c
subs x\a,x\b,#\c
.endm
.macro _e a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro _f a,b
adcs x\a,x\b,xzr
.endm
.macro _i a,b
adcs x\a,xzr,x\b
.endm
.macro _j
Ac 0,8,10
Ao 1,9,11
ret
.endm
.macro _k
Dw
C5
CQ
.endm
.macro _m
C2
Dq
.endm
.macro _n
CT
A 5,23
.endm
.macro _o
CT
A 5,21
.endm
.macro _A a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro _B a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro _C a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro _D a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro _E a,b,c
sbcs x\a,x\b,x\c
.endm
.macro _F a,b,c
sub x\a,x\b,x\c
.endm
.macro _G a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro _H a,b
mov x\a,x\b
.endm
.macro _I a,b
mov x\a,#\b
.endm
.macro _J
C 20,19,80
C 22,21,64
C 24,23,48
C 26,25,32
C 28,27,16
Af 29,30,96
.endm
.macro _K
P 12,12
Ac 8,8,10
Ao 9,9,12
W 8,11
T 9,13
P 10,11
.endm
.macro _L
stp x19,x20,[sp,#-240]!
_s 21,22,16
_s 23,24,32
_s 25,26,48
_s 27,28,64
_s 29,30,80
.endm
.macro _M
_L
_s 3,4,96
ldrsh x19,[x0,#0]
ldrsh x20,[x0,#2]
ldrsh x21,[x0,#4]
ldrsh x22,[x0,#6]
.endm
.macro _N
_M
ldrsh x23,[x0,#8]
ldrsh x24,[x0,#10]
ldrsh x25,[x1,#0]
ldrsh x26,[x1,#2]
ldrsh x27,[x1,#4]
.endm
.macro _O
_N
ldrsh x28,[x1,#6]
ldrsh x29,[x1,#8]
ldrsh x30,[x1,#10]
_H 17,2
add x13,sp,#112
.endm
.macro _P
ldr x7,[sp,#208]
_SM x16,x16,x7,x14,x15,x0,x1,x2
_AT 0,16,14
cmp x16,#0
csel x16,x0,x16,lt
_l 12,13,192
.endm
.macro _Q
C 20,19,128
C 22,21,112
C 24,23,96
C 26,25,80
C 28,27,64
C 29,30,48
.endm
.macro _R
_g 20,19,8
_g 21,19,9
_g 22,19,10
_g 23,19,11
_g 24,19,12
_g 25,19,13
.endm
.macro _S
_c 20,8
_g 21,20,9
_g 22,20,10
_g 23,20,11
_g 24,20,12
_g 25,20,13
.endm
.macro _T
_c 21,9
_g 22,21,10
_g 23,21,11
_g 24,21,12
_g 25,21,13
_g 26,21,14
.endm
.macro _U
_H 0,19
_AC 1
_AC 2
_AC 3
_AC 4
_AC 5
.endm
.macro _V
W20_MLIMB_FIRST x0,x22
W20_MLIMB x1,x22
W20_MLIMB x2,x22
_d 3,3,10
_AI 4,4
p0
.endm
.macro _W
W20_MLIMB_FIRST x0,x23
W20_MLIMB x1,x23
W20_MLIMB x2,x23
W20_MLIMB x3,x23
_d 4,4,10
p0
.endm
.macro _X
W20_MLIMB_FIRST x0,x24
W20_MLIMB x1,x24
W20_MLIMB x2,x24
W20_MLIMB x3,x24
W20_MLIMB x4,x24
p6
.endm
.macro _Y
W20_MLIMB_FIRST x0,x25
W20_MLIMB x1,x25
W20_MLIMB x2,x25
W20_MLIMB x3,x25
W20_MLIMB x4,x25
p6
.endm
.macro _Z
W20_MLIMB_FIRST x0,x26
W20_MLIMB x1,x26
W20_MLIMB x2,x26
W20_MLIMB x3,x26
W20_MLIMB x4,x26
W20_MLIMB x5,x26
.endm
.macro mA
ldr x11,[x17]
subs xzr,x11,x0
_G 11,17,8
sbcs xzr,x11,x1
_G 11,17,16
sbcs xzr,x11,x2
.endm
.macro mB
mA
_G 11,17,24
sbcs xzr,x11,x3
_G 11,17,32
sbcs xzr,x11,x4
_G 11,17,40
.endm
.macro mC
ldr x11,[x17]
subs x0,x11,x0
_G 11,17,8
_E 1,11,1
_G 11,17,16
_E 2,11,2
.endm
.macro mD
mC
_G 11,17,24
_E 3,11,3
_G 11,17,32
_E 4,11,4
_G 11,17,40
.endm
.macro mE
_l 29,30,80
_l 27,28,64
_l 25,26,48
_l 23,24,32
_l 21,22,16
ldp x19,x20,[sp],#240
.endm
.macro mF
stp x29,x30,[sp,#-96]!
P4
_A 23,24,48
_A 25,26,64
_A 27,28,80
_H 29,0
.endm
.macro mG
mF
_H 30,1
_H 27,3
_H 19,2
_AJ 20,2,1
_AJ 21,2,2
.endm
.macro mH
mG
_AJ 22,2,3
_AJ 23,2,4
_AJ 24,2,5
_AJ 25,2,6
_AJ 26,2,7
.endm
.macro mI
_AJ 19,19,8
_AJ 20,20,8
_AJ 21,21,8
_AJ 22,22,8
_AJ 23,23,8
_AJ 24,24,8
.endm
.macro mJ
_A 19,20,0
_A 21,22,16
_A 23,24,32
_A 25,26,48
_A 27,28,64
_A 29,30,80
.endm
.macro mK
_B 29,30,80
_B 27,28,64
_B 25,26,48
_B 23,24,32
_B 21,22,16
_B 19,20,0
.endm
.macro mL
_r 9,17
_r 10,17
_r 11,17
_r 12,17
_r 13,17
_r 14,17
.endm
.macro mM
C 20,19,96
C 22,21,80
C 24,23,64
C 26,25,48
P2
.endm
.macro mN
CT
CM
.endm
.macro P0
CN
CO
Dx
CP
CQ
.endm
.macro P1
A 7,19
CV
Dt
b fp_ts_finish
.endm
.macro P2
C 28,27,32
C 29,30,16
Ar 112
.endm
.macro P3
stp x0,x1,[x27,#0]
stp x2,x3,[x27,#16]
.endm
.macro P4
_AE 19,20,16
_AE 21,22,32
.endm
.macro P5
_AF 21,22,32
_AF 19,20,16
.endm
.macro P6
_AG 8,28,8
subs x16,x16,#1
.endm
.macro P7
CU
CM
.endm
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
cbz w0,.L0c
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
w19_fb_roots_p66:
DV
Ap 896
U 26,-1
cbz x3,.LK
cbz x4,.LK
cbz x5,.LK
A 28,6
cbz x6,.LK
cbz x7,.LK
DD
Z 1,3
b.hi .LK
Ec
tbz w23,#0,.LK
Z 23,23
sbcs xzr,x22,xzr
b.lo .LK
U 8,5
Ai 26
str wzr,[x7]
and x8,x23,x8
Z 8,1
b.ne .LK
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
_AL 9,8,23,9
Ae 8,9,8
I 9,29,248
orr x9,x9,#0x4
M 9,192
stur x8,[x29,#-176]
cbz x22,.L0B
K 0
U 1,1
b .L0C
.L0B:
neg x8,x23
K 1
udiv x9,x8,x23
msub x0,x9,x23,x8
.L0C:
and x8,x23,#0x7
U 21,16
L 0,1,29,-160
M 8,232
.L0D:
CO
kE
subs w21,w21,#1
b.ne .L0D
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
cbz w8,.L0c
DW
A 1,22
U 2,3
CY
A 26,0
cbz x0,.LK
F 0,1,29,-160
CP
M 25,240
CO
CN
F 25,21,29,-144
Z 26,1
E 1,0,288
b.ne .L0E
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
kG
De
E 1,0,64
DN
C_
C3
Dm
CP
E 25,24,32
P0
kG
De
E 1,0,16
b .L0F
.L0E:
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
.L0F:
adds x0,x19,#1
M 26,80
cset w1,hs
W 0,23
T 1,22
b.lo .L0G
kG
Dy
.L0G:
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
_b 8,23,3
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
.L0H:
ldr w9,[x9]
str w8,[sp,#200]
cbz w9,.L0I
C 20,25,168
tbnz w8,#0,.L0J
C 2,3,168
Dx
CP
CQ
DO
DX
.L0J:
DP
DQ
C0
Du
kE
C0
Du
kE
A 2,0
F 0,8,29,-160
A 3,1
CP
A 1,8
CN
kF
CS
C 1,0,120
C0
Du
kH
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
kH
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
kE
R 8,27,28
cbz x8,.L0c
G 8,80
DO
DX
Z 8,1
b.ne .L0K
C 2,3,32
CS
DP
DQ
CM
Dl
DE
CP
CQ
kG
De
Dr
cbz x8,.L0c
CZ
N 3,304
bl cbrt_fp
DM
C 21,19,304
CZ
DN
Da
CW
kG
Ds
Dr
cbz x8,.L0c
F 2,3,29,-144
CS
kH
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
kE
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
kH
Dn
DR
kE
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
kH
DB
DY
kE
b .L0L
.L0K:
Dx
Dl
DE
CP
CQ
kG
De
DA
M 28,56
A 28,27
A 27,1
DP
DQ
kG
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
kE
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
kE
E 0,1,400
C4
DR
Dl
Dm
kE
E 0,1,416
C4
DR
Dl
Dm
CP
CQ
.L0L:
K 28
E 0,1,432
.L0M:
N 8,400
F 19,21,29,-160
_AT 8,8,28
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
b.gt .L0N
CZ
DP
DQ
CW
C 9,8,240
str x0,[x9,w26,sxtw #3]
str x1,[x8,w26,sxtw #3]
Am 26,26,1
.L0N:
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
kH
CS
C 1,0,256
CM
C8
A 3,27
CP
P0
Dr
cbz x8,.L04
CZ
Dj
A 20,1
CW
kG
bl jacobi_66
Ag 0,1
b.ne .L04
G 8,232
Z 8,3
b.ne .L0O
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
b.ne .L04
An 8,204
Am 19,8,2
Ag 19,12
b.hi .L04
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
b .L04
.L0O:
CZ
N 3,304
C4
C_
bl fp_sqrt
cbz w0,.L04
C 9,8,304
R 10,9,8
cbz x10,.L04
An 11,228
Ag 11,5
b.gt .L04
N 10,528
add x10,x10,w11,sxtw #4
Am 11,11,1
str w11,[sp,#228]
stp x9,x8,[x10]
.L04:
_a 28,28,16
Z 28,48
b.ne .L0M
G 28,160
.L0I:
G 9,192
An 10,200
Ai 8
tbnz w10,#0,.L0H
An 8,228
Ag 8,1
b.lt .L0l
G 1,536
G 0,528
subs w21,w8,#1
E 0,1,400
b.eq .L0P
An 8,228
N 9,400
N 10,528
_a 19,9,16
_a 20,10,16
mov w8,w8
I 24,8,1
.L0Q:
_AQ 2,3,20,16
CS
CM
_b 24,24,1
_AP 0,1,19,16
b.ne .L0Q
.L0P:
N 8,400
CZ
add x8,x8,w21,uxtw #4
X 0,1,8
CW
kG
Ds
Dr
cbz x8,.L0l
F 2,3,29,-144
CS
CM
An 27,228
Do
A 20,1
Ag 27,1
b.eq .L0R
N 8,400
N 9,528
N 10,304
_e 8,8,21,4
_e 24,9,21,4
_e 21,10,21,4
I 25,8,16
.L0S:
_AQ 2,3,25,-16
CS
DB
C_
CM
CZ
CW
_AQ 2,3,24,-16
_AP 0,1,21,-16
CS
DB
C_
CM
sub w27,w27,#1
Do
A 20,1
Ag 27,1
b.gt .L0S
.L0R:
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
.L0T:
An 14,204
Am 11,14,2
Ag 11,12
b.hi .L0U
_e 12,10,8,4
str w11,[sp,#204]
X 13,12,12
Aj 13,15,14,3
Aj 12,28,14,3
Am 14,14,1
Ac 13,23,13
Aj 13,15,14,3
Ao 12,22,12
Aj 12,28,14,3
.L0U:
_a 8,8,1
W 9,8
b.ne .L0T
.L0l:
G 8,152
An 9,204
str w9,[x8]
b .LK
.L0c:
Ai 26
.LK:
mov w0,w26
Ar 896
_J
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
b.ne .L0V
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
b.ne .L0W
U 0,1
stp x24,x23,[x19]
b .L0X
.L0V:
_b 0,23,1
Dp
Ah 1,24,8
.L0Y:
A 8,0
Y 0,1,0,1
Ak 1,1,1
tbz w8,#0,.L0Y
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
kC
A 4,20
Ec
Dz
kH
DW
A 1,24
C2
C5
A 6,20
P1
.L0W:
Ai 0
.L0X:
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
csel x1,x11,x1,lo
csel x8,x10,x0,lo
cbz x26,.L0m
R 9,8,1
cbz x9,.L0m
Di
A 2,26
.L0Z:
DX
A 24,8
cbnz x1,.L10
Ae 8,24,25
Aa 9,24,24
Ae 10,24,24
_AT 9,9,8
_AT 8,9,8
W 10,27
T 8,26
b.lo .L11
.L10:
A 1,2
C8
Du
Dy
A 8,0
cbz x25,.L12
R 9,8,1
Dn
C3
cbnz x9,.L0Z
.L12:
Dn
b .L13
.L0m:
Di
.L13:
R 9,8,1
A 24,8
cbz x9,.L0d
.L11:
Eb
b.hs .L0n
.L14:
Ac 10,27,8
K 25
Ao 11,26,9
tbnz w10,#0,.L0d
Y 12,11,10,3
cbz x12,.L15
clz x13,x12
U 14,65
_F 13,14,13
U 14,1
Ak 13,13,1
lsl x14,x14,x13
.L16:
A 13,14
udiv x14,x12,x14
_AT 14,14,13
Ak 14,14,1
W 14,13
b.lo .L16
lsl x28,x13,#1
b .L17
.L0n:
Eb
b.lo .L14
udiv x8,x0,x24
msub x8,x8,x24,x0
Dn
A 24,8
cbz x8,.L0d
b .L0n
.L15:
K 28
.L17:
Y 10,11,10,1
Ak 11,11,1
sub w12,w28,#19
M 19,8
.L18:
_a 28,28,1
Am 12,12,1
Ae 13,28,28
Aa 14,28,28
W 10,13
T 11,14
b.hs .L18
neg w19,w12
I 13,28,1
.L19:
Ae 12,13,13
A 0,13
I 28,28,1
Am 19,19,1
Aa 14,13,13
I 13,13,1
W 10,12
T 11,14
b.lo .L19
Y 10,14,12,63
adds x8,x8,x12,lsl #1
Ah 9,10,9
W 9,26
O 8,27,0
b.ne .L0d
K 1
kG
C2
CM
_I 9,17247
W 1,25
movk x9,#3449,lsl #16
O 0,24,0
movk x9,#13797,lsl #32
movk x9,#55188,lsl #48
Aa 8,28,9
Ak 10,8,4
U 8,19
b.ne .L1a
msub w10,w10,w8,w28
b .L1b
.L1a:
Ad 11,0,24
Ah 12,1,25
W 12,26
O 11,27,0
b.ne .L0d
msub x11,x10,x8,x28
U 12,19
madd w10,w10,w12,w19
Z 11,0
csel w10,wzr,w10,eq
.L1b:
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
b .L1c
.L0d:
Ai 0
.L1c:
mM
ret
.p2align 2
u128_mod_small:
udiv x8,x0,x2
msub x0,x8,x2,x0
cbz x1,.L1d
DU
_AL 8,8,1,0
udiv x9,x8,x2
msub x0,x9,x2,x8
.L1d:
ret
.p2align 2
fp_add:
Ad 8,2,0
Ah 9,3,1
W 8,4
T 9,5
P 10,4
P 11,5
_j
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
_I 12,6148914691236517205
_F 9,1,9
add x11,x11,x8,lsr #1
Ae 12,9,12
_F 11,0,11
_AT 9,9,11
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
_n
mvn w25,w22
Dn
DY
C8
Dh
CN
C8
Dh
_n
CN
CO
Dx
_n
CQ
Dv
tst x25,#0x3
Dz
b.ne .L1e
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
b.ne .L1f
U 0,1
stp x23,x22,[x19]
b .L1g
.L1e:
_b 0,22,1
Dp
Ah 1,23,8
.L1h:
A 8,0
Y 0,1,0,1
Ak 1,1,1
tbz w8,#0,.L1h
C0
bl fp_pow_neg3
CO
_n
Dj
DG
CN
kC
_n
CN
CO
Dx
_n
CQ
kC
A 4,20
A 22,0
DS
kH
DH
DT
C2
A 5,24
A 6,20
P1
.L1f:
Ai 0
.L1g:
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
csel x10,x4,xzr,lo
csel x11,x5,xzr,lo
Ad 0,8,10
Ah 1,9,11
ret
.p2align 2
u128_rem_66:
A 9,0
cbnz x3,.L0o
udiv x8,x9,x2
msub x0,x8,x2,x9
cbnz x1,.L1i
K 8
b .L0p
.L0o:
A 0,9
A 8,1
Ac 9,9,2
Ao 1,1,3
T 8,3
b.hs .L0o
b .L0p
.L1i:
DU
Ae 9,1,8
Aa 8,1,8
Ad 9,9,0
cinc x10,x8,hs
.L1j:
A 0,9
A 8,10
Ac 9,9,2
Ao 10,10,3
T 8,3
b.hs .L1j
.L0p:
A 1,8
ret
.p2align 2
fp_mul:
Ae 9,2,0
_G 8,4,48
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
_AT 9,11,14
Ah 9,9,10
W 8,13
T 9,12
P 10,13
F 11,13,4,16
_K
P 11,13
Ac 8,8,10
Ao 9,9,11
W 8,16
T 9,17
P 10,16
P 11,17
_j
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
_b 27,8,1
Dp
E 20,19,176
Ah 28,9,8
U 20,-1
E 29,30,96
E 24,23,144
N 29,96
str x3,[sp]
.L1k:
Di
DF
U 2,3
CY
cbnz x0,.L1l
Di
DF
Dg
kF
Am 20,20,1
b .L1k
.L1l:
Z 0,2
b.ne .L1m
_b 0,27,2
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
mN
Am 8,20,1
L 1,0,29,-40
Ag 8,2
b.lo .L0q
kC
mN
Dv
DS
DB
A 1,24
kD
CO
DN
DT
mN
b .L0r
.L1m:
_b 0,27,1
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
mN
Am 8,20,1
L 1,0,29,-40
Ag 8,2
b.lo .L0q
CX
Dh
mN
kD
b .L0r
.L0q:
F 0,1,22,64
.L0r:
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
mN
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
kD
CX
D_
mN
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
.L1n:
C4
DT
kD
C3
D_
mN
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
kD
CX
Dh
mN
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
kD
DJ
Dh
mN
A 27,0
subs w19,w19,#1
A 21,1
b.ne .LFC
.LFV:
Di
DY
kD
DJ
Dh
CT
E 1,0,24
kH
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
kD
A 2,28
DC
mN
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
mN
Ab 28,29,-24
L 1,0,29,-40
b .L1o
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
.L1o:
Ab 27,29,-16
mov w26,w20
W 23,27
O 25,24,0
b.ne .L1n
.LF6:
F 20,19,29,-40
C7
DB
C_
CR
CX
A 3,20
mN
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
fp_inv_std:
Dr
cbz x8,.LFx
eor x9,x0,#0x1
K 8
R 10,9,1
U 9,1
cbz x10,.L0s
eor x10,x2,#0x1
R 10,10,3
cbz x10,.L0s
K 11
K 10
K 8
U 9,1
A 13,2
A 12,3
.L1p:
tbnz w0,#0,.L1q
.L1r:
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
tbz w15,#1,.L1r
.L1q:
tbnz w13,#0,.L1s
.L1t:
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
tbz w15,#1,.L1t
.L1s:
W 0,13
T 1,12
b.hs .L1u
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
.L1u:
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
cbnz x14,.L1p
b .LFT
.LFx:
Dx
ret
.L0s:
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
fp_from_mont:
_G 8,2,48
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
cbrt_cardano_lucas_p2mod3:
DV
Ap 704
F 19,25,29,96
A 20,3
A 23,2
R 8,4,5
A 26,0
X 27,22,19
cbz x8,.L1v
A 0,4
A 1,5
A 2,6
A 3,7
P7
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
_k
Dr
cbz x8,.L0b
Dv
Dz
DW
C_
Dl
Dm
P7
CX
CW
DJ
C6
Ds
Dr
cbz x8,.L0b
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
P7
Dv
DD
DW
C_
CX
CR
Dc
A 3,20
P7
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
P7
E 1,0,120
I 8,29,80
A 0,26
Da
C9
F 0,1,29,-80
C8
Du
P7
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
cbz x0,.L1w
A 28,0
Ai 25
b .LFq
.L1v:
DW
C_
CX
CW
DJ
C6
Ds
Dr
cbz x8,.L0b
F 2,3,19,80
P7
X 2,3,26
DO
A 21,1
Dx
_k
C0
Dh
P7
stp x0,x1,[x25]
Dx
F 2,3,26,16
_k
C0
Dh
P7
A 8,0
U 0,1
L 8,1,25,16
b .L0t
.L1w:
Ai 25
.L1x:
DW
A 1,24
Dg
U 2,3
Ec
Dz
Am 25,25,1
CY
cbz x0,.L1x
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
P7
DJ
C6
De
C 2,3,80
_k
C 3,2,120
P7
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
b.lo .L0g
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
_k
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
cbz x8,.L0g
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
.L0g:
F 2,3,29,-128
K 0
F 20,21,29,-144
K 1
_k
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
b.ne .L0b
F 11,8,26,16
C 10,9,416
W 9,8
O 10,11,0
b.ne .L0b
G 8,48
U 0,1
stp x20,x21,[x8]
L 23,22,8,16
b .L0t
.LFK:
F 8,9,29,-176
mvn w10,w20
add w21,w25,w10
Ag 21,1
E 8,9,368
F 8,11,29,-160
E 8,11,384
b.lt .LFh
.L1y:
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
b.ne .L1y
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
b.le .L1z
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
.L1z:
W 8,28
O 9,23,0
b.ne .LFl
R 8,11,10
cbnz x8,.LFl
Db
I 0,29,144
N 1,368
kB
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
kB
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
kB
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
cbz x8,.L0g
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
cbz x9,.L0h
Ag 25,2
b.lo .L0h
.L1A:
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
cbz x10,.L0h
b.lo .L1A
.L0h:
tbz w8,#0,.L0b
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
.L1B:
Ae 21,20,20
G 2,192
_a 27,21,3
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
P7
A 2,26
DZ
_k
C 3,2,152
P7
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
.L1C:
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
P7
Dv
subs w20,w20,#1
DD
b.ne .L1C
.LFX:
C 9,8,120
W 22,9
O 21,8,0
b.ne .LFi
G 22,200
G 20,168
G 23,40
.LF7:
_a 20,20,1
Z 20,512
b.ne .L1B
.L0b:
Ai 0
.L0t:
Ar 704
_J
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
_e 8,8,8,1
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
P7
CO
DP
DY
P7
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
P7
C 2,3,192
De
C7
C 4,22,192
Dh
C5
CQ
C 3,2,176
P7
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
_G 10,2,48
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
_AT 9,11,17
Ah 9,9,10
W 8,13
T 9,12
P 10,13
F 11,13,2,16
_K
P 11,13
Ac 8,8,10
Ao 9,9,11
W 8,14
T 9,15
P 10,14
P 11,15
_j
.p2align 2
jacobi_66:
R 9,0,1
cbz x9,.LFN
A 8,0
U 0,1
.L1D:
Z 8,2
sbcs xzr,x1,xzr
b.lo .LFF
R 9,1,3
cbz x9,.L1E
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
tbz w9,#0,.L0u
and x9,x2,#0x7
Z 9,5
b.eq .L1F
Z 9,3
b.ne .L0u
.L1F:
neg w0,w0
.L0u:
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
cbnz x10,.L1D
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
b.eq .L1G
Z 10,3
b.ne .LFP
.L1G:
neg w0,w0
.LFP:
lsr x8,x8,x9
Z 8,1
b.eq .LFF
.LFA:
W 8,2
b.hs .L1H
and w9,w2,w8
mvn w9,w9
tst x9,#0x3
A 9,2
A 2,8
cneg w0,w0,eq
b .LFw
.L1H:
A 9,8
.LFw:
Ac 8,9,2
b.eq .LFN
.L1E:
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
cbz x8,.L0v
A 20,4
A 23,3
A 22,2
Dz
Dj
.L1I:
tbz w22,#0,.L1J
DN
Da
C3
Dm
A 4,20
CM
Dv
A 19,1
.L1J:
eor x8,x22,#0x1
R 8,8,23
cbz x8,.L0v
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
cbnz x8,.L1I
.L0v:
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
b.ne .L1K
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
b.ne .L1L
U 0,1
stp x24,x23,[x19]
b .L1M
.L1K:
ldr w9,[x21,#132]
cbz w9,.L1N
F 9,8,21,96
b .L1O
.L1L:
Ai 0
.L1M:
CV
Dt
ret
.L1N:
_b 9,8,1
Dp
Ah 8,10,8
Ai 10
tbnz w9,#0,.LFd
A 11,9
.L1P:
Y 9,8,11,1
Ak 8,8,1
mov w12,w11
Am 10,10,1
A 11,9
tbz w12,#1,.L1P
.LFd:
L 9,8,21,96
str w10,[x21,#128]
.L1O:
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
kH
C4
DI
CT
Dq
A 6,21
P1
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
cbz x8,.L1Q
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
P0
Z 19,0
csel w25,w25,w24,eq
Ag 25,1
b.lt .L0w
.L1R:
C0
I 24,25,1
CR
I 8,25,65
lsr x9,x21,x24
Z 25,64
lsr x8,x19,x8
csel x8,x8,x9,hi
tbz w8,#0,.L1S
CO
CP
P0
.L1S:
_a 8,24,1
A 25,24
Z 8,1
b.hi .L1R
b .L0w
.L1Q:
F 0,1,20,64
.L0w:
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
.L1T:
A 0,26
DQ
kD
Ag 19,1
U 24,1
cset w8,gt
W 1,21
O 0,23,0
b.eq .L0i
Ag 19,2
b.lt .L0i
.L1U:
kD
Am 24,24,1
cmp w24,w19
cset w8,lt
W 1,21
O 0,23,0
b.eq .L0i
cmp w24,w19
b.lt .L1U
.L0i:
cbz w8,.L0x
mvn w8,w24
add w19,w19,w8
Ag 19,1
b.lt .LFU
.L1V:
Di
DF
kD
A 27,0
subs w19,w19,#1
A 28,1
b.ne .L1V
.LFU:
Di
DF
kD
Do
A 20,1
A 0,26
DQ
CX
A 3,20
mN
A 26,0
DX
DJ
F 0,1,29,-16
DZ
mN
W 25,21
A 27,19
A 28,20
O 26,23,0
mov w19,w24
L 0,1,29,-16
b.ne .L1T
.LFy:
F 20,19,29,-16
C7
DP
Da
CR
C 9,8,16
W 1,9
O 0,8,0
b.ne .L0x
G 8,8
U 0,1
stp x20,x19,[x8]
b .LFZ
.L0x:
Ai 0
.LFZ:
_Q
Ar 144
ret
.p2align 2
fp_ts_prepare:
ldr w8,[x0,#132]
cbz w8,.L1W
ret
.L1W:
Al 29,30,-64
E 24,23,16
Dp
Dd
E 22,21,32
X 22,23,0
E 20,19,48
Do
_b 21,22,1
Ah 20,23,8
Ai 8
tbnz w21,#0,.L1X
A 9,21
.L1Y:
Y 21,20,9,1
Ak 20,20,1
mov w10,w9
Am 8,8,1
A 9,21
tbz w10,#1,.L1Y
.L1X:
DH
DT
U 2,3
L 21,20,19,96
U 24,3
str w8,[x19,#128]
CY
Z 0,2
b.eq .L0f
DH
DT
U 2,5
U 24,5
CY
and x8,x0,#0xe
Z 8,2
b.eq .L0f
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
.L0f:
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
b.eq .L0f
Z 0,10
b.hi .L0y
U 8,1
U 9,1408
lsl x8,x8,x0
tst x8,x9
b.eq .L0y
U 24,11
b .L0f
.L0y:
U 24,13
.L1Z:
Dn
K 1
C7
D_
bl jacobi_66
cmn w0,#1
b.eq .LFg
_a 24,24,1
Z 24,512
b.ne .L1Z
.LFg:
F 2,3,19,80
Dn
K 1
P7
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
.L20:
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
tbz w8,#0,.L21
CT
C4
DI
kC
A 5,28
A 21,28
CN
ldur w20,[x29,#-4]
kF
Ag 20,2
b.eq .L22
Ag 20,3
b.ne .L23
Di
DF
kC
_o
A 28,21
CN
Dj
DG
b .L24
.L22:
A 25,27
A 26,28
b .L25
.L23:
Di
DF
DJ
DZ
_o
CN
Ag 20,5
b.ne .LFp
kC
b .LFS
.LFp:
CO
_o
CN
Ag 20,7
b.ne .L26
kC
_o
CQ
b .LFB
.L26:
DO
Di
A 27,1
DF
kC
_o
CN
CO
DP
DR
.LFS:
_o
CN
.LFB:
Dj
DG
.L25:
A 28,21
.L24:
ldr x20,[sp]
.L21:
_a 8,23,1
Z 8,1
b.hi .L20
b .LFf
.LFL:
F 25,26,19,64
.LFf:
C4
DI
mM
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
cbz x8,.L27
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
P0
Z 19,0
DA
DX
csel w27,w27,w26,eq
Ag 27,1
b.lt .L0z
.L28:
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
tbz w8,#0,.L29
Dn
DQ
C8
Du
kE
C8
Du
CP
P0
DA
DX
.L29:
_a 8,26,1
A 27,26
Z 8,1
b.hi .L28
b .L0z
.L27:
F 24,25,20,64
.L0z:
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
_m
E 29,30,16
E 28,27,32
N 29,16
M 8,8
CN
C8
D_
_m
CN
X 25,27,25
A 28,1
str x0,[sp]
C8
D_
_m
C4
DR
CN
ldr x2,[sp]
Do
DG
C4
DR
DZ
_m
CQ
CO
DB
DI
mN
Do
DG
C4
DR
C8
D_
mN
CO
_m
CN
A 22,0
DS
DB
DI
C7
D_
_m
CN
G 8,8
C 20,19,96
C 26,25,48
L 22,23,8,16
C 22,21,80
stp x0,x1,[x8]
C 24,23,64
P2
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
cbz x8,.L0A
clz x8,x25
clz x9,x21
U 10,63
eor w8,w8,#0x7f
sub w9,w10,w9
Z 25,0
csel w20,w9,w8,eq
tbnz w20,#31,.L0A
E 26,24,32
kF
G 26,40
L 22,21,29,-40
E 1,0,16
L 23,19,29,-24
M 25,48
.L2a:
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
tbnz w25,#0,.L2b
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
b .L2c
.L2b:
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
.L2c:
G 25,48
Z 20,0
I 20,20,1
A 27,0
A 28,24
b.gt .L2a
b .L2d
.L0A:
Dz
.L2d:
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
_m
CN
DD
ldr x1,[sp]
Do
C4
Dc
Dm
_m
CN
CO
DB
A 1,22
A 4,26
CM
C 26,25,8
Do
DD
_m
C4
DI
kC
CN
kC
_m
CN
Ab 24,29,-16
G 27,24
CO
_m
Dn
DR
CQ
Ab 23,29,-8
C8
A 3,27
_m
stp x0,x1,[x23]
DB
A 1,22
CQ
kC
_m
CQ
L 0,1,23,16
_Q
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
.macro GP rd,w0,w1,w2,w3,w4,w5
umulh x14,\w0,x20
umulh x15,\w1,x22
_AT 14,14,15
madd \rd,\w1,x21,\w0
umulh x15,\w2,x24
madd \rd,\w2,x23,\rd
_AT 14,14,15
umulh x15,\w3,x26
madd \rd,\w3,x25,\rd
_AT 14,14,15
umulh x15,\w4,x28
madd \rd,\w4,x27,\rd
_AT 14,14,15
umulh x15,\w5,x30
madd \rd,\w5,x29,\rd
_AT 14,14,15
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
_AE 19,20,0
_AE 21,22,16
_AE 23,24,32
_AE 25,26,48
_AE 27,28,64
_AE 29,30,80
_AE 3,4,96
str x1,[sp,#112]
_AK 27,0
_AK 28,2
_AC 0
_AC 1
_AC 2
_AC 3
_AC 4
_AC 5
_AC 6
_AC 7
.p2align 4
.Lw22c_w:
_AC 19
_AC 20
_AC 21
_AC 22
_AC 23
_AC 24
mov x26,#32
_AF 29,30,96
mov x25,#14
.Lw22c_p:
ldr x14,[x28],#8
ldr x15,[x29],#8
umulh x12,x14,x15
_AT 26,26,12
ubfx x15,x14,#0,#30
_AR 14,14,30
_AQ 16,17,30,16
_AO 16,16,15,7
_AO 17,17,14,7
ld64b x8,[x16]
_AM 0,0,8
_AA 1,1,9
_AA 2,2,10
_AA 3,3,11
_AA 4,4,12
_AA 5,5,13
_AA 6,6,14
_AA 7,7,15
_AJ 16,16,64
ld64b x8,[x16]
_AA 19,19,8
_AA 20,20,9
_AA 21,21,10
_AA 22,22,11
_AA 23,23,12
adc x24,x24,x13
ld64b x8,[x17]
_AM 0,0,8
_AA 1,1,9
_AA 2,2,10
_AA 3,3,11
_AA 4,4,12
_AA 5,5,13
_AA 6,6,14
_AA 7,7,15
_AJ 17,17,64
ld64b x8,[x17]
_AA 19,19,8
_AA 20,20,9
_AA 21,21,10
_AA 22,22,11
_AA 23,23,12
adc x24,x24,x13
subs x25,x25,#1
b.ne .Lw22c_p
_AJ 29,29,16
_AR 26,26,56
_AO 16,29,26,7
ld64b x8,[x16]
subs x0,x0,x8
_AH 1,1,9
_AH 2,2,10
_AH 3,3,11
_AH 4,4,12
_AH 5,5,13
_AH 6,6,14
_AH 7,7,15
_AJ 16,16,64
ld64b x8,[x16]
_AH 19,19,8
_AH 20,20,9
_AH 21,21,10
_AH 22,22,11
_AH 23,23,12
sbc x24,x24,x13
_AP 0,1,27,16
_AP 2,3,27,16
_AP 4,5,27,16
_AK 0,6
_AK 1,7
_AK 2,19
_AK 3,20
_AK 4,21
_AK 5,22
_AK 6,23
_AK 7,24
ldr x16,[sp,#112]
subs x16,x16,#1
str x16,[sp,#112]
b.ne .Lw22c_w
stp x0,x1,[x27,#0]
stp x2,x3,[x27,#16]
stp x4,x5,[x27,#32]
stp x6,x7,[x27,#48]
_AF 29,30,80
_AF 27,28,64
_AF 25,26,48
_AF 23,24,32
_AF 21,22,16
_AF 19,20,0
add sp,sp,#128
.Lw22c_ret:
ret
.p2align 4
.globl _w19_pack_shoup_6w384_asm
_w19_pack_shoup_6w384_asm:
cbz x2,.LX
sub sp,sp,#96
M 29,30,0
M 19,20,16
M 21,22,32
M 23,24,48
M 25,26,64
M 27,28,80
_H 16,0
_H 17,1
lsl x4,x2,#1
I 19,20,3,0
_AR 20,20,56
I 21,22,3,16
I 23,24,3,32
I 25,26,3,48
I 27,28,3,64
I 29,30,3,80
.p2align 4
.L05:
ld64b x8,[x17]
_a 17,17,64
_H 6,14
_H 7,15
GP x0,x8,x9,x10,x11,x12,x13
ld64b x8,[x17]
_a 17,17,64
_H 2,12
_H 3,13
_H 5,14
_H 12,15
GP x1,x6,x7,x8,x9,x10,x11
_H 6,12
ld64b x8,[x17]
_a 17,17,64
_AP 0,1,16,16
_H 0,14
_H 1,15
GP x2,x2,x3,x5,x6,x8,x9
GP x3,x10,x11,x12,x13,x0,x1
_AP 2,3,16,16
_b 4,4,1
b.ne .L05
K 27,28,80
K 25,26,64
K 23,24,48
K 21,22,32
K 19,20,16
K 29,30,0
add sp,sp,#96
.LX:
ret
.macro _SM pr,pa,pb,pq,pi,pt,pu,pv
mul \pt,\pa,\pb
smulh \pu,\pa,\pb
mul \pv,\pt,\pi
smulh \pv,\pv,\pq
sub \pr,\pu,\pv
.endm
.macro _SH pr,px,pc,ps,pq,pt,pu
smulh \pt,\px,\ps
mul \pu,\px,\pc
msub \pr,\pt,\pq,\pu
.endm
.macro _NR is_first
ld64b x0,[x17]
_AJ 17,17,64
_AL 8,20,0,19
_AL 8,21,1,8
_AL 8,22,2,8
_AL 8,23,3,8
_AL 8,24,4,8
_AL 9,26,0,25
_AL 9,27,1,9
_AL 9,28,2,9
_AL 9,29,3,9
_AL 9,30,4,9
_SM x8,x8,x8,x14,x15,x0,x1,x2
_SM x9,x9,x9,x14,x15,x0,x1,x2
_SH x8,x8,x5,x6,x14,x0,x1
_AT 8,8,9
.if \is_first
_AK 16,8
.else
_SM x16,x16,x8,x14,x15,x0,x1,x2
.endif
.endm
.macro _NF is_first
ld64b x0,[x17]
_AJ 17,17,64
_AL 8,20,0,19
_AL 8,21,1,8
_AL 8,22,2,8
_AL 8,23,3,8
_AL 8,24,4,8
_AL 9,26,0,25
_AL 9,27,1,9
_AL 9,28,2,9
_AL 9,29,3,9
_AL 9,30,4,9
_SM x8,x8,x8,x14,x15,x0,x1,x2
_SM x9,x9,x9,x14,x15,x0,x1,x2
ld64b x0,[x17]
_AJ 17,17,64
_SH x10,x9,x0,x1,x14,x12,x13
sub x10,x8,x10
_SH x11,x9,x2,x3,x14,x12,x13
sub x11,x8,x11
_SH x12,x9,x4,x5,x14,x0,x1
sub x12,x8,x12
_SH x13,x9,x6,x7,x14,x0,x1
sub x13,x8,x13
_SM x10,x10,x11,x14,x15,x0,x1,x2
_SM x12,x12,x13,x14,x15,x0,x1,x2
_SM x10,x10,x12,x14,x15,x0,x1,x2
.if \is_first
_AK 16,10
.else
_SM x16,x16,x10,x14,x15,x0,x1,x2
.endif
.endm
.macro _GS pr,px,pq
_AQ 0,1,17,16
sub x2,\pr,\px
smulh x3,x2,x1
mul x4,x2,x0
msub \pr,x3,\pq,x4
.endm
.macro _GC pr,pq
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
_AM 12,12,10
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
.macro _g p1,p2,p3
_GS x\p1,x\p2,x\p3
.endm
.macro _c p1,p2
_GC x\p1,x\p2
.endm
.macro _q p1,p2,p3
adcs x\p1,x\p2,x\p3
.endm
.macro _d p1,p2,p3
adds x\p1,x\p2,x\p3
.endm
.macro _u p1,p2,p3
mul x\p1,x\p2,x\p3
.endm
.macro _h p1,p2,p3
umulh x\p1,x\p2,x\p3
.endm
.macro _s p1,p2,p3
stp x\p1,x\p2,[sp,#\p3]
.endm
.macro _l p1,p2,p3
ldp x\p1,x\p2,[sp,#\p3]
.endm
.macro _r p1,p2
ldr x\p1,[x\p2],#8
.endm
.macro p0
_AI 5,5
_AI 6,6
.endm
.macro p5
_AI 3,3
_AI 4,4
.endm
.macro p6
_d 5,5,10
_AI 6,6
.endm
.globl _w20_norm_g_full_asm
_w20_norm_g_full_asm:
_O
_I 12,9
.L0j:
_p
_NR 1
.rept 5
_NR 0
.endr
_P
_AG 16,13,8
_b 12,12,1
b.ne .L0j
_t
ldr x27,[sp,#176]
_r 8,17
mL
_r 15,17
_R
_g 26,19,14
_g 27,19,15
_S
_g 26,20,14
_g 27,20,15
_T
_g 27,21,15
_w
_g 27,22,15
_c 23,11
_g 24,23,12
_g 25,23,13
_g 26,23,14
_g 27,23,15
_c 24,12
_g 25,24,13
_g 26,24,14
_g 27,24,15
_c 25,13
_g 26,25,14
_g 27,25,15
_c 26,14
_g 27,26,15
_c 27,15
_U
_AC 6
_AC 7
_z
_f 7,7
_y
_f 7,7
_V
_f 7,7
_W
_f 7,7
_X
_f 7,7
_Y
_f 7,7
_Z
_d 6,6,10
_f 7,7
W20_MLIMB_FIRST x0,x27
W20_MLIMB x1,x27
W20_MLIMB x2,x27
W20_MLIMB x3,x27
W20_MLIMB x4,x27
W20_MLIMB x5,x27
W20_MLIMB x6,x27
_d 7,7,10
mB
sbcs xzr,x11,x5
_G 11,17,48
sbcs xzr,x11,x6
_G 11,17,56
sbcs xzr,x11,x7
b.hs .L0
_a 17,17,64
mD
_E 5,11,5
_G 11,17,48
_E 6,11,6
_G 11,17,56
_E 7,11,7
.L0:
ldr x12,[sp,#104]
_C 0,1,12,0
_C 2,3,12,16
_C 4,5,12,32
_C 6,7,12,48
mE
ret
.p2align 4
.globl _w20_norm_f_full_asm
_w20_norm_f_full_asm:
_O
_I 12,8
.L0k:
_p
_NF 1
.rept 5
_NF 0
.endr
_P
_AG 16,13,8
_b 12,12,1
b.ne .L0k
_t
_r 8,17
mL
_R
_g 26,19,14
_S
_g 26,20,14
_T
_w
_c 23,11
_g 24,23,12
_g 25,23,13
_g 26,23,14
_c 24,12
_g 25,24,13
_g 26,24,14
_c 25,13
_g 26,25,14
_c 26,14
_U
_AC 6
_z
_y
_V
_W
_X
_Y
_Z
_d 6,6,10
mB
sbcs xzr,x11,x5
_G 11,17,48
sbcs xzr,x11,x6
b.hs .L2
_a 17,17,56
mD
_E 5,11,5
_G 11,17,48
_E 6,11,6
.L2:
ldr x12,[sp,#104]
_C 0,1,12,0
_C 2,3,12,16
_C 4,5,12,32
str x6,[x12,#48]
mE
ret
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
_AG 19,0,8
_AG 20,1,8
_AG 21,2,8
_AG 22,3,8
_AG 23,4,8
_AG 24,5,8
_AG 25,6,8
_AG 26,7,8
ST64_0 \p
add \p,\p,#64
.endm
.macro W21_T8R p
sub \p,\p,#64
LD64_0 \p
_AG 26,0,8
_AG 25,1,8
_AG 24,2,8
_AG 23,3,8
_AG 22,4,8
_AG 21,5,8
_AG 20,6,8
_AG 19,7,8
ST64_0 \p
.endm
.p2align 4
.globl w21_b15_build_batch_fwd_ls64
w21_b15_build_batch_fwd_ls64:
cbz x1,.Ld
cbz x3,.Ld
mH
_AR 16,30,3
cbz x16,.Le
_AR 17,27,3
cbz x17,.Lk
.p2align 4
.LL:
_H 28,29
_AR 16,30,3
.LM:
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
_a 28,28,64
_b 16,16,1
b.ne .LM
mI
_a 25,25,8
_a 26,26,8
_b 17,17,1
b.ne .LL
.Lk:
and x17,x27,#7
cbz x17,.Le
.LP:
_H 28,29
bic x16,x30,#7
.LB:
ldr x8,[x28]
ldr x0,[x8]
_AG 19,0,8
_AG 0,8,8
P6
b.ne .LB
_a 19,19,1
_b 17,17,1
b.ne .LP
.Le:
and x16,x30,#7
cbz x16,.Lo
bic x15,x30,#7
_e 28,29,15,3
_F 19,19,27
cbz x15,.Lf
b .La
.Lf:
_AT 19,19,27
.La:
ldr x8,[x28]
_H 17,27
_H 15,19
.Lq:
ldr x0,[x8]
_AG 15,0,8
_AG 0,8,8
_a 15,15,1
_b 17,17,1
b.ne .Lq
P6
b.ne .La
.Lo:
_v
.Ld:
ret
.p2align 4
.globl w21_b15_build_batch_rev_ls64
w21_b15_build_batch_rev_ls64:
cbz x1,.Lg
cbz x3,.Lg
mH
_AR 16,30,3
cbz x16,.Lh
_AR 17,27,3
cbz x17,.Lm
.p2align 4
.LQ:
_H 28,29
_AR 16,30,3
.LS:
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
_a 28,28,64
_b 16,16,1
b.ne .LS
mI
_a 25,25,8
_a 26,26,8
_b 17,17,1
b.ne .LQ
.Lm:
and x17,x27,#7
cbz x17,.Lh
.LU:
_H 28,29
bic x16,x30,#7
.LC:
ldr x8,[x28]
sub x8,x8,#8
ldr x0,[x8]
_AG 19,0,8
str x0,[x8]
P6
b.ne .LC
_a 19,19,1
_b 17,17,1
b.ne .LU
.Lh:
and x16,x30,#7
cbz x16,.Lt
bic x15,x30,#7
_e 28,29,15,3
_F 19,19,27
cbz x15,.Li
b .Lc
.Li:
_AT 19,19,27
.Lc:
ldr x8,[x28]
_H 17,27
_H 15,19
.Lu:
sub x8,x8,#8
ldr x0,[x8]
_AG 15,0,8
str x0,[x8]
_a 15,15,1
_b 17,17,1
b.ne .Lu
P6
b.ne .Lc
.Lt:
_v
.Lg:
ret
.p2align 4
.globl w21_pt_build_rem3_fill_ls64_asm
w21_pt_build_rem3_fill_ls64_asm:
cbz x1,.LZ
stp x29,x30,[sp,#-48]!
P4
_AK 9,0
_AK 10,1
_AK 11,2
_AK 12,3
_AK 13,4
mov x14,#0
.L06:
ldr x0,[x12,x14,lsl #3]
cbz x14,.L07
sub x15,x14,#1
ldr x15,[x11,x15,lsl #3]
b .LD
.L07:
mov x15,#0
.LD:
cmp x14,x13
b.hs .L00
ldr x16,[x11,x14,lsl #3]
cmp x16,x10
csel x16,x10,x16,hi
b .LF
.L00:
_AK 16,10
.LF:
cmp x15,x16
b.hs .Lx
_AO 17,9,15,3
sub x19,x16,x15
and x20,x15,#7
cbz x20,.Lv
mov x21,#8
sub x20,x21,x20
cmp x19,x20
csel x20,x19,x20,lo
sub x19,x19,x20
.L08:
_AG 0,17,8
subs x20,x20,#1
b.ne .L08
.Lv:
cmp x19,#8
b.lo .Lz
_AK 1,0
_AK 2,0
_AK 3,0
_AK 4,0
_AK 5,0
_AK 6,0
_AK 7,0
_AR 20,19,6
cbz x20,.Lpf_b8
.Lpf_b64:
ST64_0 x17
_AJ 17,17,64
ST64_0 x17
_AJ 17,17,64
ST64_0 x17
_AJ 17,17,64
ST64_0 x17
_AJ 17,17,64
ST64_0 x17
_AJ 17,17,64
ST64_0 x17
_AJ 17,17,64
ST64_0 x17
_AJ 17,17,64
ST64_0 x17
_AJ 17,17,64
subs x20,x20,#1
b.ne .Lpf_b64
.Lpf_b8:
ubfx x20,x19,#3,#3
cbz x20,.Lz
.Lpf_b8l:
ST64_0 x17
_AJ 17,17,64
subs x20,x20,#1
b.ne .Lpf_b8l
.Lz:
and x19,x19,#7
cbz x19,.Lx
.L0e:
_AG 0,17,8
subs x19,x19,#1
b.ne .L0e
.Lx:
_AJ 14,14,1
cmp x14,x13
b.ls .L06
P5
ldp x29,x30,[sp],#48
.LZ:
ret
.p2align 4
.globl w21_pt_build_cost_q38_batch_asm
w21_pt_build_cost_q38_batch_asm:
cbz x1,.L01
stp x29,x30,[sp,#-48]!
P4
mov x8,#37
sub x9,x8,x5
mov x12,#1
_AJ 10,5,1
lsl x13,x12,x10
sub x15,x13,#1
mov x20,#(1 << 38)
mov x21,#0
.Lcq_loop:
ldr x7,[x0],#8
cmp x7,#0
cneg x7,x7,lt
subs x7,x7,x2
b.ls .Lw
_AR 7,7,13
mul x16,x7,x7
umulh x16,x16,x3
_AT 16,16,4
b .L09
.Lw:
_AK 16,4
.L09:
cmp x16,x20
b.hi .Lcq_skip
lsr x17,x16,x9
cmp x17,x15
csel x17,x15,x17,hi
str w17,[x6,x21,lsl #2]
_AJ 21,21,1
.Lcq_skip:
subs x1,x1,#1
b.ne .Lcq_loop
_AK 0,21
P5
ldp x29,x30,[sp],#48
ret
.L01:
_I 0,0
ret
// === Wave-24 Kernels (L16B-K1 COF-GAP-MR + L16B-K2a CRT6-varT + L13-K1a Aligned CRT) ===
.macro W0 sh
_AF 29,30,96
ldr x14,[x28],#8
ldr x15,[x29],#8
umulh x26,x14,x15
_AJ 26,26,32
ubfx x15,x14,#0,#30
_AR 14,14,30
_AQ 16,17,30,16
add x16,x16,x15,lsl #\sh
add x17,x17,x14,lsl #\sh
.endm
.macro W1 sh
ldr x14,[x28],#8
ldr x15,[x29],#8
umulh x12,x14,x15
_AT 26,26,12
ubfx x15,x14,#0,#30
_AR 14,14,30
_AQ 16,17,30,16
add x16,x16,x15,lsl #\sh
add x17,x17,x14,lsl #\sh
.endm
.macro vP
sub sp,sp,#112
_AE 19,20,0
_AE 21,22,16
_AE 23,24,32
_AE 25,26,48
_AE 27,28,64
_AE 29,30,80
_AE 3,4,96
_AK 27,0
_AK 28,2
_AK 25,1
.endm
.macro vE
_AF 29,30,80
_AF 27,28,64
_AF 25,26,48
_AF 23,24,32
_AF 21,22,16
_AF 19,20,0
add sp,sp,#112
.endm
.macro W5 p1
ld64b x8,[\p1]
_AM 0,0,8
_AA 1,1,9
_AA 2,2,10
_AA 3,3,11
_AA 4,4,12
.endm
.macro W8 p1
W5 \p1
_AA 5,5,13
_AA 6,6,14
_AA 7,7,15
.endm
.macro A5
ld64b x8,[x16]
subs x0,x0,x8
_AH 1,1,9
_AH 2,2,10
_AH 3,3,11
_AH 4,4,12
.endm
.macro A8
A5
_AH 5,5,13
_AH 6,6,14
_AH 7,7,15
.endm
.macro c7 p1
W5 \p1
_AA 5,5,13
adc x6,x6,x14
.endm
.macro c9 p1
W8 \p1
ldr x8,[\p1,#64]
adc x19,x19,x8
.endm
.macro cA p1
W8 \p1
ldp x8,x9,[\p1,#64]
_AA 19,19,8
adc x20,x20,x9
.endm
.macro cE p1
W8 \p1
add \p1,\p1,#64
ld64b x8,[\p1]
_AA 19,19,8
_AA 20,20,9
_AA 21,21,10
_AA 22,22,11
_AA 23,23,12
adc x24,x24,x13
.endm
.macro vO sh,fn
W1 \sh
\fn x16
\fn x17
.endm
.macro z3
_AC 0
_AC 1
_AC 2
.endm
.macro z5
z3
_AC 3
_AC 4
.endm
.macro st2
_AP 0,1,27,16
_AG 2,27,8
.endm
.macro st4
_AP 0,1,27,16
_AP 2,3,27,16
.endm
.macro vQ sh
_AR 26,26,56
add x16,x29,x26,lsl #\sh
.endm
.macro vM3
_AK 0,3
_AK 1,4
_AK 2,5
.endm
.macro vM4
_AK 0,4
_AK 1,5
_AK 2,6
_AK 3,7
.endm
.macro CV6_ADD
ld64b x8,[x16]
_AM 0,0,8
_AA 1,1,9
_AA 2,2,10
_AA 3,3,11
_AA 4,4,12
adc x5,x5,x13
ld64b x8,[x17]
_AM 0,0,8
_AA 1,1,9
_AA 2,2,10
_AA 3,3,11
_AA 4,4,12
adc x5,x5,x13
.endm
.macro W2 a
lsl x10,\a,x23
orr x10,x24,x10
_AG 10,27,8
lsr x11,\a,#1
lsr x24,x11,x19
.endm
.p2align 4
.globl _w24_crt6_vart_priv2x30_ls64_asm
_w24_crt6_vart_priv2x30_ls64_asm:
cbz x1,.L4
sub sp,sp,#144
mJ
_A 3,4,96
sub x6,x5,#128
_I 7,63
_F 7,7,6
_I 8,1
lsl x8,x8,x6
sub x8,x8,#1
_A 6,7,112
str x8,[sp,#128]
_H 27,0
_H 28,2
_H 25,1
_I 24,0
_I 23,0
z5
_AC 5
.L5:
_I 26,32
_B 29,30,96
_I 19,3
.L3:
_AQ 20,21,28,16
_AQ 22,7,29,16
umulh x12,x20,x22
umulh x13,x21,x7
_AT 26,26,12
_AT 26,26,13
ubfx x15,x20,#0,#30
_AR 14,20,30
_AQ 16,17,30,16
_e 16,16,15,6
_e 17,17,14,6
CV6_ADD
ubfx x15,x21,#0,#30
_AR 14,21,30
_AQ 16,17,30,16
_e 16,16,15,6
_e 17,17,14,6
CV6_ADD
_b 19,19,1
b.ne .L3
_a 29,29,16
vQ 6
A5
sbc x5,x5,x13
_I 19,63
_F 19,19,23
W2 x0
W2 x1
_B 6,7,112
ldr x8,[sp,#128]
and x9,x2,x8
lsl x10,x9,x23
orr x24,x24,x10
_AT 23,23,6
cmp x23,#64
b.lt .L1
_AG 24,27,8
_AR 11,9,1
lsr x24,x11,x19
sub x23,x23,#64
.L1:
lsr x0,x2,x6
lsl x10,x3,#1
lsl x10,x10,x7
orr x0,x0,x10
lsr x1,x3,x6
lsl x10,x4,#1
lsl x10,x10,x7
orr x1,x1,x10
lsr x2,x4,x6
lsl x10,x5,#1
lsl x10,x10,x7
orr x2,x2,x10
lsr x3,x5,x6
_I 4,0
_I 5,0
_b 25,25,1
b.ne .L5
_I 19,63
_F 19,19,23
W2 x0
W2 x1
W2 x2
W2 x3
_AG 24,27,8
mK
add sp,sp,#144
.L4:
ret
.p2align 4
.globl _w24_crt7_priv2x30_ls64_asm
_w24_crt7_priv2x30_ls64_asm:
cbz x1,.L2k
vP
z3
_AC 3
.L2l:
W0 6
ld64b x8,[x16]
_AM 0,0,8
_AA 1,1,9
_AA 2,2,10
_AA 3,3,11
_i 4,12
_i 5,13
adc x6,xzr,x14
c7 x17
.rept 6
vO 6,c7
.endr
_a 29,29,8
vQ 6
A5
_E 5,5,13
sbc x6,x6,x14
st2
vM3
_H 3,6
_b 25,25,1
b.ne .L2l
P3
vE
.L2k:
ret
.p2align 4
.globl _w24_crt9_priv2x30_ls64_asm
_w24_crt9_priv2x30_ls64_asm:
cbz x1,.L2m
vP
z5
.L2n:
W0 7
W5 x16
_i 5,13
_i 6,14
_i 7,15
_G 8,16,64
adc x19,xzr,x8
c9 x17
.rept 8
vO 7,c9
.endr
_a 29,29,56
vQ 7
A8
_G 8,16,64
sbc x19,x19,x8
st4
vM4
_H 4,19
_b 25,25,1
b.ne .L2n
P3
str x4,[x27,#32]
vE
.L2m:
ret
.p2align 4
.globl _w24_crt10_priv2x30_ls64_asm
_w24_crt10_priv2x30_ls64_asm:
cbz x1,.L2g
vP
z5
_AC 5
.L2h:
W0 7
W5 x16
_AA 5,5,13
_i 6,14
_i 7,15
_D 8,9,16,64
_i 19,8
adc x20,xzr,x9
cA x17
.rept 9
vO 7,cA
.endr
_a 29,29,48
vQ 7
A8
_D 8,9,16,64
_E 19,19,8
sbc x20,x20,x9
st4
vM4
_H 4,19
_H 5,20
_b 25,25,1
b.ne .L2h
P3
_C 4,5,27,32
vE
.L2g:
ret
.p2align 4
.globl _w24_crt14_priv2x30_opt_ls64_asm
_w24_crt14_priv2x30_opt_ls64_asm:
cbz x1,.L2i
vP
z5
_AC 5
_AC 6
_AC 7
.L2j:
W0 7
W8 x16
_a 16,16,64
ld64b x8,[x16]
_i 19,8
_i 20,9
_i 21,10
_i 22,11
_i 23,12
adc x24,xzr,x13
cE x17
.rept 13
vO 7,cE
.endr
_a 29,29,16
vQ 7
A8
_a 16,16,64
ld64b x8,[x16]
_E 19,19,8
_E 20,20,9
_E 21,21,10
_E 22,22,11
_E 23,23,12
sbc x24,x24,x13
st4
_AP 4,5,27,16
_H 0,6
_H 1,7
_H 2,19
_H 3,20
_H 4,21
_H 5,22
_H 6,23
_H 7,24
_b 25,25,1
b.ne .L2j
P3
_C 4,5,27,32
_C 6,7,27,48
vE
.L2i:
ret
.p2align 4
.globl _w24_cof_gap_filter_v2200_asm
_w24_cof_gap_filter_v2200_asm:
cbnz x3,.L8
cbnz x2,.L7
cbnz x1,.L6
_I 0,0
ret
.L6:
clz x4,x1
_I 5,128
_F 4,5,4
cmp x4,#66
b.le .L9
cmp x4,#124
b.lt .Lb
_I 0,2
ret
.L7:
clz x4,x2
_I 5,192
_F 4,5,4
cmp x4,#132
b.le .Lj
cmp x4,#185
b.lt .Lb
_I 0,3
ret
.L8:
clz x4,x3
_I 5,256
_F 4,5,4
cmp x4,#198
b.le .Ll
.Lb:
_I 0,1
ret
.L9:
_I 0,0
ret
.Lj:
_I 0,2
ret
.Ll:
_I 0,3
ret
.p2align 4
.globl _w24_mont_inv64_asm
_w24_mont_inv64_asm:
_H 1,0
_I 3,2
.rept 5
mul x2,x0,x1
_F 2,3,2
mul x1,x1,x2
.endr
neg x0,x1
ret
.p2align 4
.globl _w24_mont_r2_mod_n_asm
_w24_mont_r2_mod_n_asm:
stp x19,x20,[sp,#-32]!
_A 21,22,16
_D 8,9,1,0
_D 10,11,1,16
_I 12,0
_I 13,0
_I 14,0
_I 15,0
cmp x3,#1
b.eq .L03
cmp x3,#2
b.eq .L0a
cmp x3,#3
b.eq .L2e
_H 12,4
b .L02
.L03:
_H 13,4
b .L02
.L0a:
_H 14,4
b .L02
.L2e:
_H 15,4
.L02:
cbz x2,.LY
.L2f:
_AM 12,12,12
_AA 13,13,13
_AA 14,14,14
adc x15,x15,x15
subs x19,x12,x8
_E 20,13,9
_E 21,14,10
_E 22,15,11
_AN 12,19,12
_AN 13,20,13
_AN 14,21,14
_AN 15,22,15
_b 2,2,1
b.ne .L2f
.LY:
_C 12,13,0,0
_C 14,15,0,16
_B 21,22,16
ldp x19,x20,[sp],#32
ret
.macro W3 a
mul x13,x19,\a
umulh x14,x19,\a
_AM 8,8,13
_AI 14,14
mul x13,x20,\a
umulh x15,x20,\a
_AM 9,9,13
_AI 15,15
_AM 9,9,14
_AI 15,15
mul x13,x21,\a
umulh x14,x21,\a
_AM 10,10,13
_AI 14,14
_AM 10,10,15
_AI 14,14
mul x13,x22,\a
umulh x15,x22,\a
_AM 11,11,13
_AI 15,15
_AM 11,11,14
adc x12,x12,x15
mul x16,x8,x4
mul x13,x23,x16
umulh x14,x23,x16
adds xzr,x8,x13
_AI 14,14
mul x13,x24,x16
umulh x15,x24,x16
_AM 8,9,13
_AI 15,15
_AM 8,8,14
_AI 15,15
mul x13,x25,x16
umulh x14,x25,x16
_AM 9,10,13
_AI 14,14
_AM 9,9,15
_AI 14,14
mul x13,x26,x16
umulh x15,x26,x16
_AM 10,11,13
_AI 15,15
_AM 10,10,14
_AI 15,15
_AM 11,12,15
adc x12,xzr,xzr
.endm
.macro W4
stp x29,x30,[sp,#-80]!
_AE 19,20,16
_AE 21,22,32
_AE 23,24,48
_AE 25,26,64
.endm
.macro W6
subs x13,x8,x23
_AH 14,9,24
_AH 15,10,25
_AH 16,11,26
sbcs xzr,x12,xzr
_AN 8,13,8
_AN 9,14,9
_AN 10,15,10
_AN 11,16,11
stp x8,x9,[x0,#0]
stp x10,x11,[x0,#16]
_AF 25,26,64
_AF 23,24,48
_AF 21,22,32
_AF 19,20,16
ldp x29,x30,[sp],#80
ret
.endm
.p2align 4
.globl _w24_mont_mul4_cios_asm
_w24_mont_mul4_cios_asm:
W4
_D 19,20,1,0
_D 21,22,1,16
_D 23,24,3,0
_D 25,26,3,16
kA
_G 17,2,0
W3 x17
_G 17,2,8
W3 x17
_G 17,2,16
W3 x17
_G 17,2,24
W3 x17
W6
.p2align 4
.globl _w24_mont_sqr4_cios_asm
_w24_mont_sqr4_cios_asm:
W4
_H 4,3
_D 19,20,1,0
_D 21,22,1,16
_D 23,24,2,0
_D 25,26,2,16
kA
W3 x19
W3 x20
W3 x21
W3 x22
W6
.macro W7
_AM 8,8,8
_AA 9,9,9
_AA 10,10,10
adc x11,x11,x11
subs x12,x8,x23
_AH 13,9,24
_AH 14,10,25
_AH 15,11,26
_AN 8,12,8
_AN 9,13,9
_AN 10,14,10
_AN 11,15,11
.endm
.macro W9 a,b,c
ldp x12,x13,[sp,#\a]
ldp x14,x15,[sp,#\b]
eor x12,x8,x12
eor x13,x9,x13
eor x14,x10,x14
eor x15,x11,x15
orr x12,x12,x13
orr x14,x14,x15
orr x12,x12,x14
cbz x12,\c
.endm
.p2align 4
.globl _w24_mont_mr_base2_asm
_w24_mont_mr_base2_asm:
sub sp,sp,#256
mJ
_H 19,0
_D 23,24,19,0
_D 25,26,19,16
_H 0,23
bl _w24_mont_inv64_asm
_H 20,0
cbnz x26,.LN
cbnz x25,.LJ
cbnz x24,.LI
clz x4,x23
_I 5,63
_F 5,5,4
b .LR
.LI:
clz x4,x24
_I 5,127
_F 5,5,4
b .LR
.LJ:
clz x4,x25
_I 5,191
_F 5,5,4
b .LR
.LN:
clz x4,x26
_I 5,255
_F 5,5,4
.LR:
_AR 3,5,6
and x6,x5,#63
_I 4,1
lsl x4,x4,x6
_I 2,512
_F 2,2,5
add x0,sp,#96
_H 1,19
bl _w24_mont_r2_mod_n_asm
_I 8,1
stp x8,xzr,[sp,#192]
stp xzr,xzr,[sp,#208]
add x0,sp,#128
add x1,sp,#192
add x2,sp,#96
_H 3,19
_H 4,20
bl _w24_mont_mul4_cios_asm
_B 8,9,128
_B 10,11,144
subs x12,x23,x8
_E 13,24,9
_E 14,25,10
sbc x15,x26,x11
_A 12,13,160
_A 14,15,176
W7
_A 8,9,192
_A 10,11,208
sub x8,x23,#1
_H 9,24
_H 10,25
_H 11,26
_I 21,0
.Ls:
tbnz x8,#0,.Ln
extr x8,x9,x8,#1
extr x9,x10,x9,#1
extr x10,x11,x10,#1
_AR 11,11,1
_a 21,21,1
b .Ls
.Ln:
_A 8,9,224
_A 10,11,240
cbnz x11,.LG
cbnz x10,.LE
cbnz x9,.LA
clz x4,x8
_I 22,63
_F 22,22,4
b .LH
.LA:
clz x4,x9
_I 22,127
_F 22,22,4
b .LH
.LE:
clz x4,x10
_I 22,191
_F 22,22,4
b .LH
.LG:
clz x4,x11
_I 22,255
_F 22,22,4
.LH:
_b 22,22,1
b.lt .Lp
.Ly:
_x
_AR 6,22,6
add x7,sp,#224
ldr x8,[x7,x6,lsl #3]
and x9,x22,#63
lsr x8,x8,x9
tbz x8,#0,.LO
_B 8,9,192
_B 10,11,208
W7
_A 8,9,192
_A 10,11,208
.LO:
_b 22,22,1
b.pl .Ly
.Lp:
_B 8,9,192
_B 10,11,208
W9 128,144,.LT
W9 160,176,.LT
_b 21,21,1
b.le .Lr
.LW:
_x
_B 8,9,192
_B 10,11,208
W9 160,176,.LT
_b 21,21,1
b.ne .LW
.Lr:
_I 0,0
b .LV
.LT:
_I 0,1
.LV:
mK
add sp,sp,#256
ret
.macro W23_A14 ptr
ld64b x8,[\ptr]
_AM 0,0,8
_AA 1,1,9
_AA 2,2,10
_AA 3,3,11
_AA 4,4,12
_AA 5,5,13
_AA 6,6,14
_AA 7,7,15
add \ptr,\ptr,#64
ld64b x8,[\ptr]
_AA 19,19,8
_AA 20,20,9
_AA 21,21,10
_AA 22,22,11
_AA 23,23,12
adc x24,x24,x13
.endm
.macro W23_HD
_AQ 8,9,28,16
_AQ 10,11,29,16
_AQ 16,17,30,16
umulh x12,x8,x10
umulh x13,x9,x11
_AT 26,26,12
_AT 26,26,13
and x14,x8,#0x3ffffffffffff
and x15,x9,#0x3ffffffffffff
_AO 16,16,14,7
_AO 17,17,15,7
_AR 8,8,50
_AR 9,9,50
.endm
.macro W23_P0 shb
W23_HD
orr x25,x8,x9,lsl #\shb
W23_A14 x16
W23_A14 x17
.endm
.macro W23_PP sha,shb
W23_HD
orr x25,x25,x8,lsl #\sha
orr x25,x25,x9,lsl #\shb
W23_A14 x16
W23_A14 x17
.endm
.macro W23_JH
ldr x16,[x30],#8
_AO 16,16,25,7
W23_A14 x16
.endm
.p2align 4
.globl _w23_crt14_jhi50_u384_ls64_asm
_w23_crt14_jhi50_u384_ls64_asm:
cbz x1,.Lw23c_ret
sub sp,sp,#128
_AE 19,20,0
_AE 21,22,16
_AE 23,24,32
_AE 25,26,48
_AE 27,28,64
_AE 29,30,80
_AE 3,4,96
_AO 16,1,1,1
_AO 16,0,16,4
str x16,[sp,#112]
_AK 27,0
_AK 28,2
_AC 0
_AC 1
_AC 2
_AC 3
_AC 4
_AC 5
_AC 6
_AC 7
.p2align 4
.Lw23c_w:
_AC 19
_AC 20
_AC 21
_AC 22
_AC 23
_AC 24
mov x26,#32
_AF 29,30,96
W23_P0 10
W23_PP 20,30
W23_PP 40,50
ldr x16,[x30],#8
and x14,x25,#0x3ffffffffffff
_AR 25,25,50
_AO 16,16,14,7
W23_A14 x16
W23_PP 10,20
W23_PP 30,40
W23_JH
W23_P0 10
W23_PP 20,30
W23_JH
_AJ 29,29,16
_AR 26,26,56
_AO 16,29,26,7
ld64b x8,[x16]
subs x0,x0,x8
_AH 1,1,9
_AH 2,2,10
_AH 3,3,11
_AH 4,4,12
_AH 5,5,13
_AH 6,6,14
_AH 7,7,15
_AJ 16,16,64
ld64b x8,[x16]
_AH 19,19,8
_AH 20,20,9
_AH 21,21,10
_AH 22,22,11
_AH 23,23,12
sbc x24,x24,x13
_AP 0,1,27,16
_AP 2,3,27,16
_AP 4,5,27,16
_AK 0,6
_AK 1,7
_AK 2,19
_AK 3,20
_AK 4,21
_AK 5,22
_AK 6,23
_AK 7,24
ldr x16,[sp,#112]
cmp x27,x16
b.ne .Lw23c_w
stp x0,x1,[x27,#0]
stp x2,x3,[x27,#16]
stp x4,x5,[x27,#32]
stp x6,x7,[x27,#48]
_AF 29,30,80
_AF 27,28,64
_AF 25,26,48
_AF 23,24,32
_AF 21,22,16
_AF 19,20,0
add sp,sp,#128
.Lw23c_ret:
ret
