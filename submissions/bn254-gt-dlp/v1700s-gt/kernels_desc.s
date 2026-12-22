.arch armv8.7-a+ls64
.text
.macro JR
J3 19,20,16
J3 21,22,32
J3 23,24,48
J3 25,26,64
J3 27,28,80
.endm
.macro JS
J2 27,28,80
J2 25,26,64
J2 23,24,48
J2 21,22,32
J2 19,20,16
.endm
.macro M i
b.ne \i
.endm
.macro J0 i,j,k
J5 \i,\j
b.lo \k
.endm
.macro J1 i,j,k
sub x\i,x\j,x\k
.endm
.macro g i,j,k
add x\i,x\j,#\k
.endm
.macro Y2
JS
Ju 29,30,112
ret
.endm
.macro z i,j,k
str x\i,[x\j],#\k
.endm
.macro a i,j,k,l
F \i,\j
F \k,\l
.endm
.macro Y7
Jr 29,30,-112
JR
.endm
.macro Z i,j
cbz x\i,\j
.endm
.macro Yg i,j
asr x\i,x\i,#\j
.endm
.macro Yl i,j,k
add x\i,x\i,x\j,lsl #\k
.endm
.macro Yq i
add sp,sp,#\i
.endm
.macro Yt i,j,k
ldr x\i,[x\j,x\i,lsl #\k]
.endm
.macro A i,j
ldr x\i,[sp,#\j]
.endm
.macro J2 i,j,k
ldp x\i,x\j,[sp,#\k]
.endm
.macro J3 i,j,k
stp x\i,x\j,[sp,#\k]
.endm
.macro E i,j,k,l
ldp x\i,x\j,[x\k,#\l]
.endm
.macro C i,j,k
umulh x\i,x\j,x\k
.endm
.macro G i,j
add x\i,x\i,#\j
.endm
.macro H i,j
str x\i,[sp,#\j]
.endm
.macro J4 i,j
sub x\i,x\i,x\j
.endm
.macro N i,j
add x\i,x\i,x\j
.endm
.macro F i,j
mov x\i,x\j
.endm
.macro D i,j,k
mul x\i,x\j,x\k
.endm
.macro Y i,j,k
madd x\i,x\j,x\k,x\i
.endm
.macro U i,j,k
ldr x\i,[x\j,#\k]
.endm
.macro J5 i,j
cmp x\i,x\j
.endm
.macro J6 i,j
subs x\i,x\i,x\j
.endm
.macro T i,j,k
subs x\i,x\j,x\k
.endm
.macro f i,j,k,l
stp x\i,x\j,[x\k,#\l]
.endm
.macro Jr i,j,k
stp x\i,x\j,[sp,#\k]!
.endm
.macro Ju i,j,k
ldp x\i,x\j,[sp],#\k
.endm
.macro J7 i,j
add x\i,x\j,x\i
.endm
.macro R i,j,k
add x\i,x\j,x\k
.endm
.macro s i,j
subs x\i,x\i,#\j
.endm
.macro x i,j
subs x\i,x\j,x\i
.endm
.macro JB i,j,k,l
ldr x\i,[x\j,x\k,lsl #\l]
.endm
.macro Q i,j
mov x\i,#\j
.endm
.macro P i,j
cmp x\i,#\j
.endm
.macro u i,j
lsr x\i,x\i,#\j
.endm
.macro JJ i,j,k
msub x\i,x\j,x\k,x\i
.endm
.macro J8 i,j,k,l
madd x\i,x\j,x\k,x\l
.endm
.macro T7 i,l,o,m0,m3,j,k
msub \i,\l,\l,\o
ldr \m0,[\m3,\i,lsl \j]
neg \k,\m0
.endm
.macro Tr
ld64b x0,[x22]
add x22,x22,#64
.rept 3
ld64b x8,[x22]
add x22,x22,#64
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
.endr
add x0,x0,x1
add x2,x2,x3
add x4,x4,x5
add x6,x6,x7
add x0,x0,x2
add x4,x4,x6
add x0,x0,x4
ldr x8,[x23],#8
cmp x0,x8
b.ne .LT
.endm
.macro K_TOP_W4 k,x30o,spo,up,sp_u3p
//@seg top_\k\()_w4
.Ltop_w4_\k:
add x30,sp,#\x30o
ldr x0,[sp,#\spo]
ldp x1,x2,[x30,#96]
add x0,x0,#1
cmp x0,x1
b.gt \up
ldr x9,[sp,#\sp_u3p]
ldr x9,[x9]
str x9,[sp,#\sp_u3p]
//@end
.endm
.macro K_BH_W4 k,spo
//@seg body_\k\()_w4
.Lent_w4_\k:
str x0,[sp,#\spo]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ld64b x4,[x30]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
subs x6,x6,x3
b.lo .Ltop_w4_\k
msub x2,x8,x0,x7
//@end
.endm
.macro J a,c
add x\a,x\a,#\c
.endm
.macro I a,c
mov x\a,x\c
.endm
.macro K a,c
add x\a,sp,#\c
.endm
.macro O a,c
cmp x\a,#\c
.endm
.macro CA a,c,e,f,g,j
eor x\a,x\c,x\e,asr #\f
asr x\g,x\e,#\f
eor x\j,x\e,x\e,asr #\f
.endm
.macro d a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro q a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro L a,c
mov w\a,#\c
.endm
.macro A1 a,c,e
ldr x\a,[x\c,x\e]
.endm
.macro t a,c,e,f
ldr x\a,[x\c,x\e,lsl #\f]
.endm
.macro V a
b.ne \a
.endm
.macro S a,c
cmp x\a,x\c
.endm
.macro w a,c,e
madd x\a,x\c,x\e,x\a
.endm
.macro y a,c,e,f
add x\a,x\c,x\e,lsl #\f
.endm
.macro A5 a,c,e,f
str x\a,[x\c,x\e,lsl #\f]
.endm
.macro AC a,c,e,f,g
str x\a,[x\c,x\e]
J \e,\f
O \e,\g
.endm
.macro W a,c
mov w\a,w\c
.endm
.macro Az a,c,e,f,g,j,k
CA \a,\c,\e,\f,\g,\j
subs x\e,x\a,x\e,asr #\k
sbc x\a,x\j,x\g
.endm
.macro E9
q 20,19,80
q 22,21,64
q 24,23,48
q 26,25,32
q 28,27,16
.endm
.macro A3 a,c
sbcs xzr,x\a,x\c
.endm
.macro A4 a,c
ldr x\a,[sp,#\c]
.endm
.macro v a,c,e
mul x\a,x\c,x\e
.endm
.macro Ce
K 0,4016
K 1,1328
K 2,2484
.endm
.macro X a,c
mov x\a,#\c
.endm
.macro h a,c,e
asr x\a,x\c,#\e
.endm
.macro A2 a,c,e
umulh x\a,x\c,x\e
.endm
.macro Cu
L 11,96
smaddl x10,w10,w11,x3
smaddl x9,w9,w11,x3
W 11,5
.endm
.macro CE a,c,e
udiv x\a,x\c,x\e
msub x\c,x\a,x\e,x\c
.endm
.macro AA a,c,e
csel x\a,x\c,x\e,lt
.endm
.macro Cf a,c,e
umaddl x\a,w\c,w\e,x1
ldr x\a,[x\a,x\c,lsl #3]
.endm
.macro AZ a,c
csel x\a,x\c,x\a,lt
.endm
.macro Cw
ldr x12,[x10],#8
ldr x13,[x9]
subs x11,x11,#1
.endm
.macro CF a,c,e,f,g
subs x\a,x\a,x\c,asr #\e
sbc x\f,x\g,x\f
.endm
.macro Cx
d 26,25,32
d 24,23,48
d 22,21,64
d 20,19,80
.endm
.macro p a,c
cmp w\a,#\c
.endm
.macro C0 a,c,e
v \a,\c,\e
smulh x\e,x\c,x\e
.endm
.macro AM a,c
str x\a,[sp,#\c]
.endm
.macro CG a,c,e,f
orr x\a,x\c,x\a,lsr #\e
cbnz x\a,\f
.endm
.macro CX
I 6,25
bl gso_row_g64
.endm
.macro AE a,c,e,f
str x\a,[x\c],#\e
V \f
.endm
.macro Cg
I 0,24
I 1,23
I 2,22
I 3,21
.endm
.macro EA
bl round_div_i128
A2 8,21,0
h 9,0,63
L 14,96
w 8,21,9
v 9,21,0
w 8,20,0
S 24,8
.endm
.macro CK
bl div_q_64_exact
.endm
.macro AF a,c
add w\a,w\a,#\c
.endm
.macro EC
clz x12,x12
J 9,1
J 10,96
sub w12,w11,w12
cmp w12,w8
csel w8,w12,w8,hi
.endm
.macro Cy
msub x0,x11,x19,x14
mul x11,x0,x11
.endm
.macro AR a,c
subs x\a,x\a,x\c
.endm
.macro CN a,c,e,f
adds x\a,x\c,x\a
adc x\e,x\f,x\e
.endm
.macro Cz
stp x29,x30,[sp,#-96]!
d 28,27,16
.endm
.macro EE
A1 14,10,13
J 13,8
O 14,0
cneg x14,x14,mi
O 13,96
orr x12,x14,x12
.endm
.macro AP a,c,e
ldrb w\a,[x\c,x\e]
.endm
.macro AW a,c
mul x\a,x\a,x\c
.endm
.macro E0
Ce
K 3,176
K 4,80
K 6,76
K 7,72
.endm
.macro AX a,c,e
ldur x\a,[x\c,#\e]
.endm
.macro E1
str x21,[sp]
bl run_lll_stage
.endm
.macro E2
umaddl x22,w22,w10,x1
I 23,zr
.endm
.macro Aa a,c,e,f
umaddl x\a,w\c,w\e,x\f
.endm
.macro AG a,c,e,f
madd x\a,x\c,x\e,x\f
.endm
.macro Ck a
ldr x9,[x8,w\a,sxtw #3]
.endm
.macro Aw a,c
str w\a,[sp,#\c]
.endm
.macro Cn a,c,e
str x8,[x\a,x\c]
J \c,8
O \c,\e
.endm
.macro EF
A1 6,1,4
A1 7,0,4
msub x6,x6,x5,x7
AC 6,0,4,8,96
.endm
.macro C1 a
sub sp,sp,#\a
.endm
.macro C2 a
add sp,sp,#\a
.endm
.macro E3 a
bl size_reduce_g64
cbnz w0,\a
.endm
.macro Ak a,c
add x\a,x\c,x\a
.endm
.macro Am a,c
adc x\a,x\a,x\c
.endm
.macro CP a,c,e
add x\a,x\a,x\c,lsl #\e
.endm
.macro E4
E9
ldp x29,x30,[sp],#96
.endm
.macro A0 a,c
cbz x\a,\c
.endm
.macro CR a
J \a,1
O \a,12
.endm
.macro Ac a,c,e
ldp x\a,x\c,[x\e]
.endm
.macro Ax a,c
cneg x\a,x\c,mi
.endm
.macro Ap a,c
lsl x\a,x\a,#\c
.endm
.macro CY a
sbcs xzr,x\a,xzr
.endm
.macro C3 a,c,e
extr x\a,x\c,x\a,#\e
.endm
.macro A8 a,c,e,f,g
A1 \a,\c,\e
A1 \f,\g,\e
.endm
.macro C4 a,c,e
extr x\a,x\a,x\c,#\e
.endm
.macro E5
bl gram_lagrange_12
.endm
.macro C5 a,c,e
madd x\a,x\c,x\a,x\e
.endm
.macro C6 a,c,e,f
I \a,\c
I \e,\c
I \f,\c
.endm
.macro Aq a,c,e
stp x\a,x\c,[x\e]
.endm
.macro E6
p 5,1
A5 15,12,11,3
.endm
.macro EG
X 10,-4611686018427387904
X 11,-1
.endm
.macro A6 a
b.lo \a
.endm
.macro A7 a
b.lt \a
.endm
.macro C7 a
O 9,12
V \a
.endm
.macro Cp
J 8,8
O 8,96
.endm
.macro Ae a,c,e
sbcs x\a,x\c,x\e
.endm
.macro E7
bl round_div_i128
.endm
.macro EK
I 9,zr
W 8,zr
K 10,4016
L 11,64
.endm
.macro EM
I 4,zr
X 5,2305843009213693952
.endm
.macro E8
L 8,96
K 9,2920
.endm
.macro AK a,c
L 0,\a
b \c
.endm
.macro EN
I 0,28
I 1,24
I 2,23
I 3,22
.endm
.macro A9 a
b.eq \a
.endm
.macro Ay a,c
ldr x\a,[x\c]
.endm
.macro AY a,c,e
lsr x\a,x\c,#\e
.endm
.macro CZ a,c
ldp x\a,x\c,[x\c]
.endm
.macro C8 a
cbnz w0,\a
.endm
.macro CT a,c
asr x\a,x\a,#\c
.endm
.macro CU a,c
sub w\a,w\c,w\a
.endm
.macro Cq a,c
csel x\a,x\a,x\c,lt
.endm
.macro EP
W 8,20
stur x8,[x29,#-8]
.endm
.macro Ca a,c
ldr w\a,[sp,#\c]
.endm
.macro Cd a,c
smulh x\a,x\a,x\c
.endm
.macro CW a,c
sbc x\a,x\a,x\c
.endm
.macro Ar a,c
O \a,12
V \c
.endm
.macro Cr a,c,e,f,g
h \a,\c,\e
eor x\f,x\c,x\c,asr #\g
.endm
.macro Af a,c,e
add x\a,x\c,x\e
.endm
.macro C9 a,c,e
smulh x\a,x\c,x\e
.endm
.macro Ag a,c,e
add x\a,x\c,#\e
.endm
.macro Ct a,c,e
add x\a,x\c,x\c,lsl #\e
.endm
.macro m
//@end
.endm
.macro n
I 8,zr
.endm
.macro r
I 9,zr
.endm
.macro ER
J 8,1
.endm
.macro EU
AX 8,29,-8
.endm
.macro EY
X 19,2305843009213693952
.endm
.macro EZ p0
AC 17,12,16,8,96
AE 17,14,96,\p0
E6
.endm
.macro ET
J 9,1
.endm
.macro EW
K 12,2496
.endm
.align 4
.globl desc_fp_lv210
.type desc_fp_lv210,%function
desc_fp_lv210:
Y7
H 2,96
a 17,0,16,1
F 12,2
E 3,4,17,0
E 9,14,17,16
U 11,17,88
E 13,15,17,160
E 26,27,17,176
E 28,29,17,192
U 30,17,208
E 1,10,17,216
sub x1,x1,#1
//@seg desc_top_2
seg_desc_top_2_w8b:
.L7:
add x1,x1,#1
J5 1,10
b.gt .LW
m
//@seg desc_body2_bh
seg_desc_body2_bh_w8b:
subs x2,x3,x1,lsl #32
cneg x2,x2,mi
J6 2,4
csel x2,x2,xzr,hi
u 2,13
mul x2,x2,x2
umulh x2,x2,x9
T 6,14,2
b.lo .L7
m
//@seg desc_body2_enter
seg_desc_body2_enter_w8b:
E 7,8,17,32
msub x2,x8,x1,x7
E 7,8,17,48
C 5,6,7
Yt 5,16,3
U 7,17,64
R 0,2,8
J4 0,5
Yg 0,32
J7 7,2
N 7,5
Yg 7,32
T 23,7,0
b.lt .L7
E 7,8,17,72
madd x7,x23,x7,x8
add x19,x6,x7,lsr #32
subs x2,x2,x0,lsl #32
cneg x5,x2,mi
u 5,13
mul x5,x5,x5
umulh x5,x5,x11
J4 19,5
movz x8,#0x8000,lsl #16
J1 5,8,2
D 2,5,28
smulh x8,x5,x28
extr x20,x8,x2,#32
E 7,8,17,96
JJ 7,8,1
JJ 7,29,0
E 5,8,17,112
R 21,7,5
R 22,7,8
E 24,25,17,128
E 5,6,17,144
Y 24,1,5
Y 25,1,6
Y 24,0,13
Y 25,0,15
m
//@seg desc_k0_body
seg_desc_k0_body_w8b:
.LV:
tbnz x19,#63,.LU
C 8,19,30
Yt 8,16,3
J1 6,21,8
Yg 6,32
R 7,22,8
Yg 7,32
T 0,7,6
b.lt .Lm
J8 2,6,26,24
J8 5,6,27,25
stp x2,x5,[x12],#16
z 0,12,8
.Lm:
J4 19,20
N 20,28
J4 21,29
J4 22,29
N 24,13
N 25,15
s 23,1
m
//@seg desc_k0_back
seg_desc_k0_back_w8b:
b.pl .LV
m
//@seg desc_k1_exit
seg_desc_k1_exit_w8b:
b .L7
m
//@seg desc_k0_neg
seg_desc_k0_neg_w8b:
.LU:
tbz x20,#63,.L7
b .Lm
m
.LW:
A 1,96
J1 0,12,1
Q 3,24
udiv x0,x0,x3
Y2
.globl desc_fp_upper_step
.type desc_fp_upper_step,%function
desc_fp_upper_step:
//@seg desc_top_k
seg_desc_top_k_w8b:
ldp x3,x4,[x0,#0]
G 3,1
J5 3,4
b.gt .L9
str x3,[x0,#0]
m
//@seg desc_bodyk_bh
seg_desc_bodyk_bh_w8b:
E 5,6,0,16
subs x7,x5,x3,lsl #32
cneg x7,x7,mi
J6 7,6
csel x7,x7,xzr,hi
u 7,13
mul x7,x7,x7
E 8,9,0,32
umulh x7,x7,x8
J6 9,7
b.lo .L9
m
//@seg desc_bodyk_bt
seg_desc_bodyk_bt_w8b:
E 10,11,0,48
JJ 10,11,3
E 11,12,0,64
C 13,9,11
Yt 13,1,3
U 14,0,80
R 15,10,12
J4 15,13
Yg 15,32
J7 14,10
N 14,13
Yg 14,32
J5 15,14
b.gt .L9
E 5,6,0,88
E 7,8,0,104
Y 5,3,7
Y 6,3,8
f 15,14,2,0
f 9,10,2,16
f 5,6,2,32
Q 0,1
ret
m
.L9:
mov x0,#0
ret
.align 4
.globl desc_pt_lv210
.type desc_pt_lv210,%function
desc_pt_lv210:
Y7
H 5,96
F 12,5
//@seg desc_pt_node
ldp x6,x7,[x0,#0]
ubfx x8,x6,#27,#5
lsr x9,x7,#31
P 9,127
Q 10,127
csel x9,x10,x9,hi
orr x8,x9,x8,lsl #7
JB 10,1,8,3
ubfx x13,x10,#32,#16
Z 13,.LS
ubfx x8,x10,#0,#32
R 14,2,8
asr x9,x10,#48
add x10,x9,x6,asr #32
E 26,27,0,104
E 28,29,0,16
E 20,21,0,32
U 23,0,48
JJ 28,20,10
JJ 29,21,10
E 24,25,0,56
E 16,17,0,72
Y 24,10,16
Y 25,10,17
E 1,2,0,88
m
//@seg desc_pt_cand
.LQ:
ldrb w15,[x14],#1
ubfx x5,x28,#28,#4
orr x15,x15,x5,lsl #6
ldr x10,[x3,x15,lsl #3]
lsr x11,x10,#32
Z 11,.LH
asr x8,x28,#32
msub x22,x23,x8,x29
ubfx x10,x10,#0,#32
add x19,x4,x10,lsl #5
J8 0,8,1,24
J8 30,8,2,25
m
//@seg desc_pt_row
.LR:
ldp x5,x6,[x19],#32
N 5,22
N 6,22
Yg 5,32
Yg 6,32
T 7,6,5
b.lt .LP
E 8,9,19,-16
R 6,0,8
R 10,30,9
Y 6,5,26
Y 10,5,27
stp x6,x10,[x12],#16
z 7,12,8
.LP:
s 11,1
M .LR
m
//@seg desc_pt_cand_next
.LH:
J4 28,20
J4 29,21
N 24,16
N 25,17
s 13,1
M .LQ
m
.LS:
A 5,96
J1 0,12,5
Q 6,24
udiv x0,x0,x6
Y2
//@seg e8_drain_sweep32_w4
.globl e8_drain_sweep32_w4
e8_drain_sweep32_w4:
.LO:
.rept 4
Tr
.endr
J0 22,24,.LO
ret
.LT:
sub x19,x22,#256
br x25
m
//@seg e8_owner_drain_w4
.globl d1_enum_w4
.type d1_enum_w4,%function
d1_enum_w4:
Jr 29,30,-96
JR
Q 8,0
Q 9,0
JB 10,1,0,3
neg x11,x10
.LN:
T7 x12,x11,x0,x13,x1,#3,x14
.LM:
T7 x15,x14,x12,x16,x1,#3,x17
.LL:
T7 x19,x17,x15,x20,x1,#3,x21
.LK:
T7 x24,x21,x19,x27,x1,#3,x28
.LJ:
msub x4,x28,x28,x24
JB 5,1,4,3
J1 6,zr,5
g 7,5,1
Yl 8,5,1
G 8,1
G 9,1
G 28,1
J5 28,27
b.le .LJ
G 21,1
J5 21,20
b.le .LK
G 17,1
J5 17,16
b.le .LL
G 14,1
J5 14,13
b.le .LM
G 11,1
J5 11,10
b.le .LN
f 9,8,2,0
JS
Ju 29,30,96
ret
m
.globl _w4_pt_l3_check_stub
_w4_pt_l3_check_stub:
K_TOP_W4 3,512,24,.LI,3840
K_BH_W4 3,24
//@seg handoff3c_w4
pt_handoff3c_w4:
Yq 256
ld64b x10,[sp]
msub x21,x10,x5,x7
msub x22,x12,x5,x4
Y 20,5,16
Y 23,5,17
J2 11,9,16
ldrsw x11,[x11,w5,sxtw #2]
ldr x30,[x9,x11]
sub x0,sp,#128
ld64b x10,[x0]
m
.LI:
ret
.purgem a
.purgem x
.text
.text
.file	"s2_prered_lll_w13_prod.c"
.globl s2_prered_lll_w13
.type s2_prered_lll_w13,@function
s2_prered_lll_w13:
I 6,0
L 0,-1
A0 2,.L4
A0 3,.L4
A0 4,.L4
A0 5,.L4
O 1,3
b.hi .L4
O 6,3
sbcs xzr,x1,xzr
A6 .L4
Cz
mov x29,sp
Cx
C1 4096
C1 1088
r
K 8,3648
I 10,4
.L1c:
I 11,zr
.L1b:
ldr w12,[x10,x11]
sub w12,w12,#1024,lsl #12
cmn w12,#2048,lsl #12
b.ls .Lu
J 11,4
O 11,24
V .L1b
ET
J 10,24
O 9,6
V .L1c
r
K 10,4016
.L1h:
I 11,zr
.L0i:
AC zr,10,11,8,96
V .L0i
ET
J 10,96
C7 .L1h
K 10,3648
r
Aq 6,1,8
L 8,104
J 10,16
K 11,3840
L 12,1
K 13,4016
.L13:
t 15,3,9,3
t 14,2,9,3
CA 16,14,15,63,17,0
CF 16,15,63,17,0
S 16,6
Ae zr,17,1
b.hs .Lu
y 16,11,9,4
y 17,10,9,4
ET
str x12,[x13,x8]
O 9,11
J 8,104
Aq 14,15,16
Aq 14,15,17
V .L13
K 8,4016
d 6,1,16
W 17,zr
J 8,8
d 5,4,32
K 28,3648
AM 8,48
L 0,96
.Lz:
r
W 8,zr
I 10,zr
I 11,zr
L 19,-1
.L0z:
y 12,28,9,4
ldp x12,x13,[x12]
CA 14,12,13,63,15,16
orr x12,x12,x13
CF 14,13,63,15,16
orr x16,x15,x14,lsr #62
O 16,0
csinc w8,w8,wzr,eq
S 14,10
A3 15,11
ccmp w19,#0,#8,hs
cset w16,lt
p 16,0
csel x13,x15,x11,ne
csel x14,x14,x10,ne
csel w15,w9,w19,ne
O 12,0
ET
csel x10,x10,x14,eq
csel x11,x11,x13,eq
csel w19,w19,w15,eq
C7 .L0z
cbz w8,.La
tbnz w19,#31,.La
K 8,4016
Aa 21,19,0,8
I 20,zr
L 8,1
Aw 17,60
.L2y:
Aw 8,64
A4 8,48
AG 22,20,0,8
.L2x:
S 20,19
A9 .Lv
y 27,28,20,4
Ac 24,23,27
CA 8,24,23,63,9,10
CF 8,23,63,9,10
orr x8,x9,x8,lsr #61
A0 8,.Lv
y 8,28,19,4
I 0,24
I 1,23
Ac 26,25,8
I 2,26
I 3,25
E7
cbnz x0,.L2w
.Lv:
J 20,1
J 22,96
Ar 20,.L2x
b .L2n
.L2w:
A2 8,26,0
h 9,0,63
w 8,26,9
v 9,26,0
w 8,25,0
subs x9,x24,x9
sbc x8,x23,x8
Aq 9,8,27
L 8,8
.L2o:
A1 9,21,8
Ay 10,22
Cp
msub x9,x9,x0,x10
AE 9,22,8,.L2o
J 20,1
W 8,zr
L 0,96
Ar 20,.L2y
Ca 17,60
AF 17,1
p 17,6
A9 .La
b .Lz
.L2n:
ldp w17,w9,[sp,#60]
L 0,96
AF 17,1
p 17,6
cset w8,eq
orr w8,w9,w8
tbz w8,#0,.Lz
.La:
n
K 9,3648
EG
X 12,-9223372036854775807
K 13,4016
.L2m:
ldp x14,x15,[x9],#16
adds x16,x14,x10
Am 15,11
S 16,12
A3 15,11
A6 .L1Y
AC 14,13,8,96,1152
V .L2m
W 8,zr
L 9,96
K 10,4016
X 11,-1152921504606846976
X 12,-1
X 13,-2305843009213693951
.L2l:
I 17,zr
W 16,zr
L 14,-1
X 15,-1
K 0,4016
.L2k:
ldr x1,[x0],#96
O 1,0
Ax 2,1
S 2,15
cset w3,lo
csel x2,x2,x15,lo
O 1,0
cset w1,ne
cinc w16,w16,ne
csel x15,x2,x15,ne
tst w1,w3
csel w14,w17,w14,ne
CR 17
V .L2k
p 16,2
A6 .Lc
tbnz w14,#31,.Lc
Aa 0,14,9,10
I 17,zr
I 2,zr
Ay 16,0
.L2j:
A1 1,0,17
J 17,8
O 1,0
cneg x1,x1,mi
O 17,96
orr x2,x1,x2
V .L2j
K 0,4016
Aa 1,14,9,0
clz x3,x2
AY 2,15,1
I 17,zr
W 4,zr
sub w3,w3,#75
.L2i:
S 17,14
A9 .Lb
v 5,17,9
ldr x5,[x10,x5]
O 5,0
Ax 6,5
S 6,2
add x6,x6,x2
ccmp x15,x6,#2,hi
b.ls .L2h
.Lb:
J 17,1
J 0,96
O 17,12
A9 .L2b
b .L2i
.L2h:
udiv x6,x6,x15
eor x5,x5,x16
O 5,0
clz x7,x6
cneg x5,x6,lt
add w7,w3,w7
p 7,53
b.hi .L2f
I 4,zr
.L2g:
EF
V .L2g
b .L2c
.L2f:
I 6,zr
.L2e:
A8 7,1,6,20,0
v 19,5,7
h 21,20,63
smulh x7,x5,x7
subs x19,x20,x19
sbc x7,x21,x7
adds x19,x19,x11
Am 7,12
S 19,13
A3 7,12
A6 .Lb
J 6,8
O 6,96
V .L2e
I 4,zr
.L2d:
EF
V .L2d
.L2c:
L 4,1
b .Lb
.L2b:
cbz w4,.Lc
AF 8,1
p 8,64
V .L2l
.Lc:
EK
.L2a:
I 13,zr
I 12,zr
.L29:
EE
V .L29
EC
C7 .L2a
p 8,28
b.ls .Lt
n
K 9,4016
K 10,2496
.L28:
C6 13,zr,11,12
.L27:
A1 14,9,13
J 13,8
mul x15,x14,x14
smulh x14,x14,x14
CN 11,15,12,14
O 13,96
V .L27
y 13,10,8,4
ER
J 9,96
O 8,12
Aq 11,12,13
V .L28
W 11,zr
EW
X 13,-1
X 26,1152921504606846975
X 27,2305843009213693950
K 28,1328
.L26:
n
.L25:
Af 9,12,8
CZ 10,9
orr x9,x9,x10,lsr #54
cbnz x9,.L24
J 8,16
O 8,192
V .L25
b .Lk
.L24:
I 23,zr
K 25,4016
stp w11,wzr,[sp,#60]
.L23:
I 22,zr
K 19,4016
.L1a:
S 23,22
A9 .L6
y 8,12,22,4
y 21,12,23,4
Ac 2,3,8
Ac 24,20,21
subs x8,x2,#1
adc x9,x3,x13
S 8,24
Ae zr,9,20
b.hs .L6
C6 8,zr,0,1
.L19:
A8 9,25,8,10,19
J 8,8
C0 11,10,9
CN 0,11,1,9
O 8,96
V .L19
E7
A0 0,.L1V
n
X 13,-1
.L18:
A1 9,19,8
v 10,9,0
C9 11,9,0
A1 9,25,8
h 12,9,63
AR 9,10
sbc x10,x12,x11
adds x11,x9,x26
cinc x10,x10,hs
S 27,11
ngcs xzr,x10
A6 .L1U
str x9,[x28,x8]
Cp
V .L18
C6 10,zr,8,9
.L17:
A1 11,28,10
J 10,8
mul x12,x11,x11
smulh x11,x11,x11
CN 8,12,9,11
O 10,96
V .L17
S 8,24
EW
Ae zr,9,20
b.hs .L6
I 10,zr
.L1W:
A1 11,28,10
AC 11,25,10,8,96
V .L1W
orr x10,x9,x8,lsr #54
Aq 8,9,21
A0 10,.L22
L 8,1
Aw 8,64
b .L6
.L1V:
EW
X 13,-1
b .L6
.L1U:
EW
.L6:
J 22,1
J 19,96
Ar 22,.L1a
CR 23
A9 .L21
.L1T:
J 25,96
b .L23
.L22:
CR 23
A9 .L1Z
L 8,1
Aw 8,64
b .L1T
.L21:
ldp w11,w8,[sp,#60]
cbz w8,.Lk
.L20:
AF 11,1
p 11,16
A9 .Lk
b .L26
.L1Z:
Ca 11,60
b .L20
.Lu:
L 0,-1
.L2:
C2 4096
C2 1088
E4
.L4:
ret
.L1Y:
AK -2,.L2
.Lk:
EK
.L1X:
I 13,zr
I 12,zr
.L1w:
EE
V .L1w
EC
C7 .L1X
p 8,30
b.ls .Lt
.L1v:
AK -3,.L2
.Lt:
p 8,28
L 8,4
r
K 10,4016
csel w8,w8,wzr,hi
L 11,1
L 12,96
K 13,2496
.L1u:
AG 15,9,12,13
I 14,zr
K 16,4016
.L1t:
C6 1,zr,0,17
.L1s:
A8 2,10,1,3,16
J 1,8
C0 4,3,2
CN 0,4,17,2
O 1,96
V .L1s
lsl x1,x17,#1
mvn w2,w8
lsr x0,x0,x8
lsl x1,x1,x2
asr x2,x17,x8
orr x17,x1,x0
Cr 1,2,63,3,63
eor x0,x17,x2,asr #63
CF 0,2,63,1,3
CG 0,1,62,.L1v
AG 0,14,12,13
A5 17,15,14,3
J 14,1
S 14,11
J 16,96
A5 17,0,9,3
V .L1t
ET
J 11,1
J 10,96
C7 .L1u
r
K 10,2484
.L1r:
strb w9,[x10,x9]
ET
C7 .L1r
L 9,18
L 19,1
K 0,4016
CU 8,9
K 1,2496
K 2,2484
lsl x4,x19,x8
L 3,32
X 5,4611686018427387904
K 21,4016
E5
I 22,zr
L 23,96
K 24,176
K 25,1328
.L1q:
n
.L1p:
A1 9,21,8
sub x9,x9,#128,lsl #12
cmn x9,#256,lsl #12
b.ls .Lr
Cp
V .L1p
K 20,4016
AG 1,22,23,20
A4 0,40
K 2,176
bl g12_mv64
n
.L1o:
C6 11,zr,9,10
.L1n:
A8 12,20,11,13,24
J 11,8
C0 14,13,12
CN 9,14,10,12
O 11,96
V .L1n
Az 11,9,10,63,12,13,63
CG 10,11,61,.Lr
AG 10,22,23,25
J 20,96
AG 11,8,23,25
A5 9,10,8,3
ER
S 8,19
A5 9,11,22,3
V .L1o
J 22,1
J 19,1
J 21,96
Ar 22,.L1q
Ce
L 3,10
EM
K 19,2484
E5
K 21,68
E0
L 5,950
AM zr,72
Aw zr,68
E1
and w8,w0,#0xffffffef
cmn w8,#24
V .Ls
W 20,zr
.L1m:
ldrb w8,[sp,#2495]
r
.L1l:
Af 10,19,9
Ag 12,9,11
sub x9,x9,#1
ldrb w11,[x10,#10]
O 12,1
strb w11,[x10,#11]
b.hi .L1l
Ce
L 3,12
EM
strb w8,[sp,#2484]
E5
E0
L 5,750
E1
C8 .L1k
E0
L 5,950
E1
.L1k:
p 20,1
b.hi .Ls
and w8,w0,#0xffffffef
AF 20,1
cmn w8,#24
A9 .L1m
.Ls:
C8 .L2
W 23,zr
L 19,-1
.L1j:
K 0,1328
K 1,2484
K 2,176
K 3,80
K 6,68
W 4,23
L 5,1
bl gso_row_g64
C8 .Lq
W 24,19
cbz w23,.L1g
.L1i:
Ce
K 3,176
K 6,72
W 4,23
W 5,24
E3 .Lq
sub w24,w24,#1
cmn w24,#1
V .L1i
.L1g:
AF 23,1
AF 19,1
p 23,12
V .L1j
A4 12,32
n
K 9,2484
L 10,96
K 11,4016
.L1f:
AP 13,9,8
I 14,zr
umaddl x13,w13,w10,x11
.L1e:
A1 15,13,14
AC 15,12,14,8,96
V .L1e
ER
J 12,96
O 8,12
V .L1f
ldp w9,w8,[sp,#72]
q 3,0,24
K 4,3840
A4 2,16
str x8,[x0,#1152]
str x9,[x0,#1160]
bl verify_membership_L
cbz w0,.L1d
AK -14,.L2
.Lr:
AK -4,.L2
.Lq:
AK -9,.L2
.L1d:
q 3,0,24
A4 2,16
bl verify_det_B_eq_p
cbz w0,.L1S
AK -13,.L2
.L1S:
q 1,0,32
bl verify_interval_lll_15_16
L 8,-15
p 0,0
csel w0,wzr,w8,eq
b .L2
.L31:
.type round_div_i128,@function
round_div_i128:
I 8,0
orr x9,x0,x1
I 0,zr
A0 9,.Lp
orr x9,x2,x3
A0 9,.Lp
eor x8,x8,x1,asr #63
Cr 9,1,63,10,63
CA 12,2,3,63,13,14
subs x8,x8,x1,asr #63
sbc x11,x10,x9
subs x9,x12,x3,asr #63
sbc x10,x14,x13
extr x12,x10,x9,#1
AY 13,10,1
S 12,8
A3 13,11
b.hs .Lj
clz x12,x11
L 13,128
clz x14,x8
L 15,64
CU 12,13
O 11,0
CU 14,15
clz x16,x10
csel w12,w14,w12,eq
clz x14,x9
sub w13,w13,w16
CU 14,15
O 10,0
csel w13,w14,w13,eq
subs w12,w12,#63
csel w12,wzr,w12,lo
sub w14,w13,w12
sub w13,w13,#62
p 14,62
csel w12,w13,w12,gt
cbz w12,.L1R
p 12,127
b.hi .Lj
p 12,64
A6 .L1P
lsr x8,x11,x12
lsr x9,x10,x12
.L1R:
A0 9,.Lj
.L1Q:
add x8,x8,x9,lsr #1
AY 10,3,63
X 11,1152921504606846975
udiv x8,x8,x9
AY 9,1,63
S 8,11
csel x8,x8,x11,lo
cmp w9,w10
cneg x0,x8,ne
.Lp:
ret
.L1P:
Ap 11,1
Ap 10,1
mvn w13,w12
lsr x8,x8,x12
lsr x9,x9,x12
lsl x11,x11,x13
lsl x10,x10,x13
orr x8,x11,x8
orr x9,x10,x9
cbnz x9,.L1Q
.Lj:
I 0,zr
ret
.L30:
.type gram_lagrange_12,@function
gram_lagrange_12:
C1 208
Aw 3,120
W 3,zr
L 13,4095
L 9,1
L 10,96
X 11,288230376151711743
K 12,16
AM 30,112
d 28,27,128
d 26,25,144
d 24,23,160
d 22,21,176
d 20,19,192
AM 4,8
.L1O:
I 14,zr
L 15,1
.L1N:
AP 16,2,15
I 6,14
Cf 17,16,10
.L1M:
AP 7,2,6
Cf 19,7,10
S 19,17
b.le .L1L
Ag 19,6,1
Af 20,2,6
sub x6,x6,#1
O 19,1
strb w7,[x20,#1]
b.gt .L1M
I 17,zr
b .L0w
.L1L:
Ag 17,6,1
.L0w:
J 15,1
J 14,1
strb w16,[x2,w17,sxtw]
Ar 15,.L1N
A4 8,8
A0 8,.L0v
ldrb w14,[x2,#11]
A4 8,8
Aa 15,14,10,1
ldr x14,[x15,x14,lsl #3]
S 14,8
A7 .LG
.L0v:
W 14,zr
L 15,1
Aw 3,124
.L0u:
AP 16,2,15
I 21,zr
Ct 19,16,1
lsl w6,w9,w16
lsl x7,x16,#3
y 20,1,16,3
y 17,1,19,5
add x19,x0,x19,lsl #5
t 23,17,16,3
.L0t:
AP 22,2,21
orr w25,w14,w13
lsl w24,w9,w22
orr w24,w24,w6
tst w24,w25
A9 .L1
Aa 24,22,10,1
t 26,24,22,3
O 26,1
ccmp x26,x23,#0,ge
b.ge .L1
Aa 24,16,10,1
t 27,24,22,3
O 27,0
Ax 24,27
cmp x24,x26,lsr #1
b.ls .L1
AY 28,26,58
AY 25,26,1
cbnz x28,.Li
Af 28,25,26
S 24,28
b.hi .Li
S 23,11
b.gt .Li
sub x24,x23,x24,lsl #1
add x24,x24,x26
O 24,1
A7 .L1
S 24,23
b.ge .L1
Aa 23,22,10,0
O 27,0
b.le .L0m
I 25,zr
.L0s:
A8 26,23,25,27,19
sub x26,x27,x26
AC 26,19,25,8,96
V .L0s
E2
I 25,20
.L0r:
A8 26,17,23,27,22
sub x26,x26,x27
AC 26,17,23,8,96
AE 26,25,96,.L0r
b .Lo
.Li:
tbnz x27,#63,.L0q
Af 24,27,25
udiv x25,x24,x26
cbnz x25,.L0p
b .L1
.L0q:
sub x24,x25,x27
udiv x24,x24,x26
neg x25,x24
A0 25,.L1
.L0p:
v 28,25,26
h 8,25,63
A2 30,25,26
v 24,27,25
A2 3,28,25
w 30,8,26
Cd 27,25
C5 8,28,3
v 3,28,25
C4 27,24,63
subs x24,x23,x24,lsl #1
w 8,30,25
ngc x27,x27
adds x24,x24,x3
Am 27,8
O 24,1
CY 27
A7 .L1
S 24,23
CY 27
b.ge .L1
AY 8,26,50
cbnz x8,.Ln
Ag 8,25,15
O 8,30
b.hi .Ln
Aa 23,22,10,0
I 26,zr
.L0o:
A8 8,23,26,3,19
msub x8,x8,x25,x3
Cn 19,26,96
V .L0o
E2
I 26,20
.L0n:
A8 8,22,23,3,17
msub x8,x8,x25,x3
Cn 17,23,96
AE 8,26,96,.L0n
b .Lo
.L0m:
I 25,zr
.L0l:
A8 26,23,25,27,19
Ak 26,27
AC 26,19,25,8,96
V .L0l
E2
I 25,20
.L0k:
A8 26,17,23,27,22
Ak 26,27
AC 26,17,23,8,96
AE 26,25,96,.L0k
.Lo:
A5 24,17,16,3
.L0j:
orr w14,w14,w6
I 23,24
.L1:
J 21,1
S 21,15
V .L0t
b .L0c
.Ln:
Aa 26,22,10,1
I 27,zr
.L0h:
S 7,27
V .L0g
A5 24,12,16,3
b .L0f
.L0g:
A8 8,26,27,28,17
v 3,8,25
h 30,28,63
Cd 8,25
AR 28,3
sbc x8,x30,x8
Az 3,28,8,63,30,4,63
S 8,5
CY 3
b.hs .L1
str x28,[x12,x27]
.L0f:
J 27,8
O 27,96
V .L0h
umaddl x22,w22,w10,x0
I 23,zr
.L0e:
A8 8,22,23,3,19
msub x8,x8,x25,x3
Cn 19,23,96
V .L0e
I 22,zr
I 23,20
.L0d:
A1 8,12,22
Cn 17,22,96
AE 8,23,96,.L0d
b .L0j
.L0c:
CR 15
V .L0u
Ca 3,124
cbz w14,.LG
Ca 8,120
AF 3,1
W 13,14
cmp w3,w8
V .L1O
.LG:
n
L 9,1
L 10,96
.L0b:
AP 11,2,9
I 13,8
Cf 12,11,10
.L0a:
AP 14,2,13
Cf 15,14,10
S 15,12
b.le .L09
Ag 15,13,1
Af 16,2,13
sub x13,x13,#1
O 15,1
strb w14,[x16,#1]
b.gt .L0a
I 12,zr
b .L08
.L09:
Ag 12,13,1
.L08:
ET
ER
strb w11,[x2,w12,sxtw]
C7 .L0b
q 20,19,192
A4 30,112
q 22,21,176
q 24,23,160
q 26,25,144
q 28,27,128
C2 208
ret
.L2X:
.type g12_mv64,@function
g12_mv64:
n
L 9,441
L 10,250
.L1K:
C6 12,zr,11,13
I 14,1
.L1J:
ldrsw x15,[x0,x12]
Ay 16,14
J 12,4
ldr x17,[x14,#48]
O 12,24
J 14,8
w 13,16,15
w 11,17,15
V .L1J
v 12,13,9
y 13,2,8,3
ER
O 8,6
J 0,24
AW 11,10
str x12,[x13]
str x11,[x13,#48]
V .L1K
ret
.L2Z:
.type run_lll_stage,@function
run_lll_stage:
C1 176
d 29,30,80
K 29,80
d 26,25,112
ldr x25,[x29,#96]
I 26,7
d 28,27,96
W 27,5
I 28,0
d 24,23,128
I 23,2
I 24,1
d 22,21,144
I 21,4
I 22,3
d 20,19,160
I 19,6
I 0,1
I 1,2
I 2,3
I 3,4
W 4,zr
W 5,zr
CX
C8 .L5
Cg
L 4,1
W 5,zr
CX
C8 .L5
Ag 8,22,96
L 20,1
W 9,27
AM 8,8
W 8,20
AM 19,24
stp x9,x8,[x29,#-16]
stur x26,[x29,#-24]
AM 28,40
.L1I:
sxtw x27,w20
EN
W 4,20
sub x28,x27,#1
I 6,26
W 5,28
E3 .Ll
L 8,96
t 11,21,27,3
smaddl x19,w27,w8,x22
t 8,21,28,3
t 26,19,28,3
mul x9,x26,x26
smulh x10,x26,x26
C3 9,10,44
v 10,9,8
Cd 9,8
C4 9,10,44
Af 20,11,9
O 20,1
A7 .Ll
AX 12,29,-16
L 10,1000
A2 9,20,10
mul x10,x20,x10
v 11,8,12
Cd 8,12
S 10,11
Ae zr,9,8
b.ge .L1H
A4 10,24
ldr w8,[x10]
AF 8,1
p 8,700
str w8,[x10]
b.hi .L10
AP 8,23,27
AP 9,23,28
strb w8,[x23,x28]
clz x8,x20
strb w9,[x23,x27]
L 9,33
ldr w15,[x10]
subs w8,w9,w8
t 0,21,27,3
csel w8,wzr,w8,lo
p 15,349
b.hi .LF
lsr x10,x20,x8
A0 10,.LF
lsr x9,x0,x8
t 12,21,28,3
A0 9,.LE
h 13,12,63
AY 11,20,48
cmp x12,x20,lsl #16
A3 13,11
b.hs .LE
X 11,4611686018427387904
lsr x8,x12,x8
stur x12,[x29,#-32]
udiv x10,x11,x10
AM 13,32
v 11,8,10
umulh x8,x8,x10
v 12,10,9
umulh x9,x10,x9
C4 8,11,18
v 10,8,26
Cd 8,26
extr x16,x9,x12,#18
extr x0,x8,x10,#44
b .L1B
.L1H:
AX 26,29,-24
A4 28,40
p 27,2
A7 .L1F
sub w20,w27,#1
.L1G:
sub w20,w20,#1
EN
W 4,27
W 5,20
I 6,26
E3 .Ll
p 20,1
b.ge .L1G
.L1F:
EU
add w20,w27,#1
cmp w27,w8
A7 .Lf
p 27,11
A9 .Lf
Cg
W 4,20
W 5,zr
CX
cbz w0,.LD
cmn w27,#1
A7 .LD
W 28,zr
add w19,w27,#2
.L1E:
Cg
W 4,28
L 5,1
CX
C8 .L5
AF 28,1
cmp w19,w28
V .L1E
EP
b .L14
.LF:
t 12,21,28,3
.LE:
I 1,20
stur x12,[x29,#-32]
Aw 15,20
CK
AX 8,29,-32
I 16,0
h 9,8,63
AM 9,32
A0 26,.L1D
v 0,8,26
I 2,20
I 3,zr
str x19,[sp]
I 19,16
C9 1,8,26
E7
I 16,19
ldr x19,[sp]
b .L1C
.L1D:
I 0,zr
.L1C:
Ca 15,20
.L1B:
p 27,2
A7 .L1z
L 9,96
W 10,28
AG 8,28,9,22
smaddl x9,w27,w9,x22
.L1A:
Ay 11,9
Ay 12,8
subs x10,x10,#1
str x11,[x8],#8
AE 12,9,8,.L1A
.L1z:
EU
cmp w27,w8
b.ge .L1x
L 8,96
AX 9,29,-8
A4 11,8
smull x8,w27,w8
sxtw x9,w9
y 10,8,28,3
L 8,104
sub x9,x9,x27
smaddl x8,w27,w8,x11
Ak 10,11
.L1y:
Ay 11,8
Ay 14,10
subs x9,x9,#1
v 12,11,26
C9 13,11,26
C3 12,13,44
sub x12,x14,x12
v 13,12,0
str x12,[x8],#96
C9 14,12,0
C3 13,14,44
add x11,x11,x13
AE 11,10,96,.L1y
.L1x:
AX 10,29,-32
h 9,16,63
tst w15,#0x3f
A5 20,21,28,3
A2 8,10,16
w 8,10,9
A4 9,32
w 8,9,16
v 9,10,16
C4 8,9,44
A5 8,21,27,3
A5 0,19,28,3
A9 .Lh
O 8,1
A7 .Lh
X 8,-72057594037927936
X 9,-144115188075855871
Ak 8,0
S 8,9
A6 .Lh
AX 26,29,-24
p 15,351
A6 .Lg
and w8,w15,#0xf
cbz w8,.L16
b .Lg
.Lh:
AX 26,29,-24
.L16:
EU
tbnz w8,#31,.Lg
EU
W 20,zr
add w19,w8,#1
.L15:
Cg
W 4,20
L 5,1
CX
C8 .L12
AF 20,1
cmp w19,w20
V .L15
.Lg:
p 27,1
csinc w20,w28,wzr,gt
.L14:
A4 28,40
.Lf:
p 20,12
A7 .L1I
b .L11
.LD:
EP
b .Lf
.Ll:
AK -6,.L5
.L12:
L 0,-8
.L5:
q 20,19,160
q 22,21,144
q 24,23,128
q 26,25,112
q 28,27,96
q 29,30,80
C2 176
ret
.L11:
W 0,zr
b .L5
.L10:
AK -7,.L5
.L2Y:
.type gso_row_g64,@function
gso_row_g64:
C1 224
ldr w8,[x6]
d 29,30,128
K 29,128
d 28,27,144
AF 8,1
d 26,25,160
p 8,512
d 24,23,176
d 22,21,192
d 20,19,208
AM 3,24
str w8,[x6]
b.ls .L0Z
AK -21,.L8
.L0Z:
sxtw x19,w4
ldrb w9,[x1,w4,sxtw]
I 23,1
p 4,0
b.le .L0S
L 8,96
W 22,5
I 24,2
Aa 26,9,8,0
I 27,zr
W 25,4
X 28,-1
K 21,32
I 20,2
d 9,0,8
.L0Y:
AP 8,23,27
t 0,26,8,3
h 8,0,63
A0 27,.L07
r
.L0X:
t 10,20,9,3
t 11,21,9,3
ET
C0 12,11,10
extr x11,x10,x12,#44
CT 10,44
AR 0,11
CW 8,10
S 27,9
V .L0X
.L07:
X 9,-4611686018427387904
X 10,-9223372036854775807
adds x9,x0,x9
Am 8,28
S 9,10
Ae zr,8,28
A6 .LC
A4 8,24
A5 0,21,27,3
t 1,8,27,3
O 1,1
A7 .L0R
cbz w22,.L0W
CK
.Le:
O 0,0
Ax 8,0
lsr x8,x8,#58
cbnz x8,.LC
L 8,96
J 20,96
smaddl x8,w19,w8,x24
A5 0,8,27,3
J 27,1
S 27,25
V .L0Y
b .L0Q
.L0W:
A0 0,.Le
O 0,0
Ax 8,0
S 8,1
b.hs .L0V
r
b .L0U
.L0V:
CE 9,8,1
Ap 9,44
.L0U:
AY 10,1,41
clz x11,x1
L 12,23
CU 11,12
O 10,0
csel x11,x11,xzr,ne
lsr x10,x1,x11
A0 10,.L0T
lsr x8,x8,x11
O 0,0
Ap 8,22
CE 11,8,10
CP 9,11,22
Ap 8,22
add x8,x8,x10,lsr #1
udiv x8,x8,x10
Ak 8,9
cneg x0,x8,lt
b .Le
.L0T:
I 0,zr
b .Le
.L0S:
L 8,96
umaddl x8,w9,w8,x0
ldr x8,[x8,x9,lsl #3]
h 9,8,63
b .L0O
.LC:
AK -23,.L8
.L0R:
AK -22,.L8
.L0Q:
q 10,8,8
L 9,96
K 11,32
umaddl x8,w10,w9,x8
ldr x8,[x8,x10,lsl #3]
smaddl x10,w19,w9,x24
h 9,8,63
.L0P:
ldr x12,[x10],#8
ldr x13,[x11],#8
C0 14,13,12
extr x13,x12,x14,#44
CT 12,44
AR 8,13
CW 9,12
subs x25,x25,#1
V .L0P
.L0O:
EG
X 12,-4611686018427387903
adds x10,x8,x10
Am 9,11
S 10,12
Ae zr,9,11
b.hs .L06
AK -24,.L8
.L06:
A4 9,24
W 0,zr
A5 8,9,19,3
.L8:
q 20,19,208
q 22,21,192
q 24,23,176
q 26,25,160
q 28,27,144
q 29,30,128
C2 224
ret
.L2U:
.type size_reduce_g64,@function
size_reduce_g64:
L 8,96
X 10,8796093022208
X 12,1
smaddl x8,w4,w8,x3
movk x12,#4096,lsl #32
Ck 5
Af 11,9,10
S 11,12
A6 .LB
sub x10,x10,x9
CT 11,44
O 9,0
lsr x10,x10,#44
csneg x14,x11,x10,ge
A0 14,.LB
ldr w9,[x6]
AF 9,1
p 9,3000
str w9,[x6]
b.ls .L05
L 0,-6
ret
.LB:
W 0,zr
ret
.L05:
stp x20,x19,[sp,#-16]!
sxtw x9,w4
sxtw x10,w5
smulh x4,x14,x14
AP 11,2,9
AP 15,2,10
mul x2,x14,x14
Ct 16,11,1
Ct 17,15,1
y 12,1,16,5
y 13,1,17,5
t 6,12,15,3
ldr x15,[x13,x15,lsl #3]
A2 19,2,15
h 20,15,63
C0 7,14,6
w 19,2,20
t 20,12,11,3
AW 2,15
C4 6,7,63
subs x7,x20,x7,lsl #1
madd x4,x4,x15,x19
h 15,20,63
sbc x6,x15,x6
adds x15,x7,x2
X 2,-2305843009213693952
X 7,-2305843009213693951
adc x4,x6,x4
adds x2,x15,x2
X 6,-1
Am 4,6
S 2,7
A3 4,6
b.hs .L04
.LA:
AK -6,.L2N
.L04:
add x16,x0,x16,lsl #5
add x17,x0,x17,lsl #5
O 14,1
A9 .LZ
cmn x14,#1
V .L2M
I 14,zr
.L03:
A8 0,17,14,2,16
Ak 0,2
AC 0,16,14,8,96
V .L03
y 14,1,11,3
I 16,zr
.L02:
A8 17,12,16,0,13
Ak 17,0
EZ .L02
A7 .L00
Cu
.L01:
Cw
Ak 12,13
AE 12,9,8,.L01
.L00:
Ck 5
X 10,17592186044416
b .L2P
.LZ:
I 14,zr
.LY:
A8 0,17,14,2,16
sub x0,x2,x0
AC 0,16,14,8,96
V .LY
y 14,1,11,3
I 16,zr
.LX:
A8 17,12,16,0,13
sub x17,x17,x0
EZ .LX
A7 .L2Q
Cu
.L2R:
Cw
sub x12,x13,x12
AE 12,9,8,.L2R
.L2Q:
Ck 5
X 10,-17592186044416
.L2P:
add x9,x9,x10
.L2O:
W 0,zr
str x9,[x8,w5,sxtw #3]
.L2N:
ldp x20,x19,[sp],#16
ret
.L2M:
I 0,zr
.L2L:
A1 2,17,0
v 4,2,14
C9 6,2,14
A1 2,16,0
h 7,2,63
AR 2,4
sbc x4,x7,x6
Az 6,2,4,63,7,19,63
CG 4,6,24,.LA
Ag 4,0,8
str x2,[x16,x0]
O 4,96
I 0,4
V .L2L
y 16,1,11,3
I 17,zr
.L2K:
A1 0,13,17
v 1,0,14
C9 2,0,14
A1 0,12,17
h 4,0,63
AR 0,1
sbc x1,x4,x2
Az 2,0,1,63,4,6,63
CG 1,2,61,.LA
Ag 1,17,8
str x0,[x12,x17]
O 1,96
I 17,1
AE 0,16,96,.L2K
E6
A7 .L2I
Cu
.L2J:
Cw
msub x12,x12,x14,x13
AE 12,9,8,.L2J
.L2I:
Ck 5
sub x9,x9,x14,lsl #44
b .L2O
.L2T:
.type verify_membership_L,@function
verify_membership_L:
Cz
I 28,0
X 27,-33554431
d 26,25,32
I 25,zr
X 26,-16777216
d 22,21,64
I 21,2
L 14,96
d 20,19,80
I 19,4
I 20,3
I 22,0
d 24,23,48
mov x29,sp
.L2H:
n
.L2G:
A1 9,22,8
add x9,x9,x26
S 9,27
A6 .Lx
Cp
V .L2G
v 8,25,14
L 9,8
A1 23,28,8
I 8,19
h 24,23,63
.L2F:
A1 10,22,9
Ay 11,8
J 9,8
A2 12,11,10
h 13,10,63
w 12,11,13
ldr x13,[x8,#8]
J 8,16
AW 11,10
C5 10,13,12
AR 23,11
CW 24,10
O 9,96
V .L2F
orr x8,x23,x24
A0 8,.Ly
I 0,23
I 1,24
I 2,21
I 3,20
EA
ccmp x23,x9,#0,eq
A9 .Ly
AR 23,9
I 2,21
I 3,20
CW 24,8
I 0,23
I 1,24
EA
ccmp x23,x9,#0,eq
V .Lx
.Ly:
J 25,1
J 22,96
Ar 25,.L2H
W 0,zr
b .L2E
.Lx:
L 0,-1
.L2E:
E4
ret
.L2W:
.type verify_det_B_eq_p,@function
verify_det_B_eq_p:
str x30,[sp,#-96]!
d 28,27,16
Cx
C1 2352
n
K 9,48
.L0N:
I 10,zr
.L0M:
t 11,0,10,3
y 12,9,10,4
CR 10
h 13,11,63
Aq 11,13,12
V .L0M
ER
J 0,96
J 9,192
O 8,12
V .L0N
K 9,48
n
I 16,zr
L 24,1
L 20,12
Ag 23,9,208
L 13,192
L 14,2
X 15,-4611686018427387904
X 17,-1
X 1,-9223372036854775807
K 4,48
L 0,1
.L0L:
I 5,4
I 11,8
.L0K:
AG 10,11,13,9
y 12,10,8,4
ldp x12,x10,[x12]
orr x10,x12,x10
cbnz x10,.L0J
J 11,1
J 5,192
Ar 11,.L0K
b .L3
.L0J:
cmp x8,w11,uxtw
A9 .L2p
I 11,20
I 6,4
.L0I:
Ac 12,10,5
subs x11,x11,#1
Ac 19,7,6
stp x12,x10,[x6],#16
stp x19,x7,[x5],#16
V .L0I
.L2p:
AG 11,8,13,9
O 8,11
CP 11,8,4
Ac 6,5,11
A9 .L0D
eor x11,x0,x16,asr #63
Cr 0,16,63,10,63
CF 11,16,63,0,10
cbnz x0,.L3
adds x0,x6,x15
adc x10,x5,x17
S 0,1
A3 10,17
A6 .L3
rbit x0,x11
d 23,20,16
d 24,2,32
clz x7,x0
AM 3,2360
lsr x19,x11,x7
sub w22,w7,#64
msub x11,x19,x19,x14
AW 11,19
Cy
Cy
Cy
msub x0,x11,x19,x14
v 20,0,11
lsl x11,x17,x7
mvn x21,x11
.L0H:
AG 11,24,13,9
CP 11,8,4
Ac 25,26,11
adds x11,x25,x15
adc x0,x26,x17
S 11,1
Ae zr,0,17
A6 .L3
L 27,1
I 28,23
.L0G:
Ac 11,0,28
adds x2,x11,x15
adc x3,x0,x17
S 2,1
A3 3,17
A6 .L3
y 2,4,27,4
Ac 30,3,2
adds x2,x30,x15
adc x10,x3,x17
S 2,1
A3 10,17
A6 .L3
A2 10,11,6
v 2,30,25
w 10,11,5
AW 11,6
w 10,0,6
A2 0,30,25
AR 11,2
w 0,30,26
w 0,3,25
sbc x30,x10,x0
A0 8,.L0E
eor x10,x11,x30,asr #63
Cr 11,30,63,2,63
subs x0,x10,x30,asr #63
sbc x11,x2,x11
A0 7,.Lw
tst x0,x21
V .L3
O 7,64
A6 .L0F
lsr x0,x11,x22
I 11,zr
b .Lw
.L0F:
lsl x10,x11,#1
mvn w2,w7
lsr x0,x0,x7
lsr x11,x11,x7
lsl x10,x10,x2
orr x0,x10,x0
.Lw:
v 3,0,20
A2 10,3,19
AR 11,10
A6 .L3
AW 11,20
L 0,-1
A2 10,11,19
AY 12,11,60
S zr,10
cset w2,ne
cbnz x12,.Ld
tbnz w2,#0,.Ld
eor x10,x30,x16
negs x12,x3
ngc x0,x11
O 10,0
AA 30,0,11
AA 11,12,3
.L0E:
J 27,1
stp x11,x30,[x28],#16
Af 10,8,27
Ar 10,.L0G
J 24,1
J 23,192
O 24,12
V .L0H
q 20,24,24
ER
A4 23,16
A4 3,2360
J 4,208
A4 2,40
I 0,6
I 16,5
J 24,1
sub x20,x20,#1
J 23,208
b .L0L
.L3:
L 0,-1
.Ld:
C2 2352
E9
ldr x30,[sp],#96
ret
.L0D:
CA 8,6,5,63,9,10
CF 8,5,63,9,10
eor x8,x8,x2
eor x9,x9,x3
orr x8,x8,x9
O 8,0
csetm w0,ne
b .Ld
.L2V:
.type verify_interval_lll_15_16,@function
verify_interval_lll_15_16:
Cz
mov x29,sp
Cx
C1 4080
I 19,1
I 20,0
I 21,zr
L 22,1
L 23,96
K 24,1768
K 25,2920
.L0C:
AG 1,21,23,19
K 2,1768
I 0,20
bl g12_mv64
n
I 9,19
.L0B:
C6 12,zr,10,11
.L0A:
A8 13,9,12,14,24
J 12,8
C0 15,14,13
CN 10,15,11,13
O 12,96
V .L0A
Az 12,10,11,63,13,14,63
CG 11,12,60,.L0
AG 11,21,23,25
J 9,96
AG 12,8,23,25
A5 10,11,8,3
ER
S 8,22
A5 10,12,21,3
V .L0B
J 21,1
J 22,1
Ar 21,.L0C
I 27,zr
EY
K 22,224
K 23,32
X 21,-1
K 20,616
K 24,1768
.L2q:
A0 27,.L0y
d 24,20,8
I 25,zr
K 24,1768
K 28,616
.L2r:
E8
C5 8,27,9
t 19,8,25,3
h 8,19,63
A0 25,.L2t
I 10,zr
I 20,19
I 9,8
.L2s:
y 11,22,10,4
y 15,23,10,4
t 12,24,10,3
t 2,28,10,3
J 10,1
CZ 13,11
h 16,12,63
CZ 0,15
h 3,2,63
A2 14,13,12
A2 1,0,12
w 14,13,16
C5 16,0,1
A2 1,13,2
v 17,13,12
w 14,11,12
w 16,15,12
w 1,13,3
mul x12,x0,x12
madd x11,x11,x2,x1
A2 1,0,2
S 12,17
AW 13,2
A3 16,14
AA 4,12,17
w 1,0,3
AA 3,16,14
S 17,12
A3 14,16
AW 0,2
AZ 14,16
Cq 12,17
S 13,4
madd x15,x15,x2,x1
A3 11,3
AA 16,11,3
AA 17,13,4
S 12,13
A3 14,11
Cq 11,14
AZ 12,13
S 0,17
A3 15,16
AA 13,0,17
AA 14,15,16
S 12,0
A3 11,15
C3 13,14,44
CT 14,44
AZ 12,0
AZ 11,15
C3 12,11,44
eor x11,x21,x11,asr #44
mvn x12,x12
adds x19,x19,x12
Am 8,11
subs x11,x20,x13
CW 9,14
adds x20,x11,#1
cinc x9,x9,hs
S 25,10
V .L2s
b .L2u
.L2t:
I 20,19
I 9,8
.L2u:
K 12,520
y 10,22,25,4
y 11,23,25,4
t 21,12,25,3
Aq 19,8,10
O 21,1
Aq 20,9,11
A7 .L0
K 10,424
t 22,10,25,3
S 22,21
A7 .L0
Az 10,19,8,63,11,12,63
S 21,8
ngcs xzr,x10
A6 .L0
Az 11,20,9,63,12,13,63
S 21,9
ngcs xzr,x11
A6 .L0
CG 8,10,61,.L0
orr x8,x11,x9,lsr #61
cbnz x8,.L0
Ct 8,27,1
K 9,1768
I 0,19
I 1,21
y 26,9,8,5
K 9,616
add x8,x9,x8,lsl #5
AM 8,24
CK
I 23,0
I 0,19
I 1,22
CK
I 19,0
I 0,20
I 1,21
CK
I 21,0
I 0,20
I 1,22
CK
S 19,23
K 22,224
AA 8,19,23
csel x9,x19,x23,gt
K 23,32
S 21,8
AZ 8,21
S 21,9
csel x9,x21,x9,gt
S 0,8
X 21,-1
AZ 8,0
S 0,9
csel x9,x0,x9,gt
O 9,0
Ax 10,9
O 8,0
lsr x10,x10,#42
Ax 11,8
add x10,x10,x11,lsr #42
X 11,-8796093022208
J 10,8
sub x8,x8,x10
A5 8,26,25,3
S 8,11
Af 8,10,9
A4 9,24
A5 8,9,25,3
A7 .L0
X 9,8796093022208
S 8,9
b.gt .L0
J 25,1
J 24,96
J 28,96
S 25,27
V .L2r
E8
I 12,zr
C5 8,27,9
q 24,20,8
EY
ldr x8,[x8,x27,lsl #3]
h 10,8,63
I 9,8
I 11,10
.L2v:
y 13,22,12,4
y 17,23,12,4
t 14,24,12,3
t 4,20,12,3
J 12,1
CZ 15,13
h 0,14,63
CZ 2,17
h 5,4,63
A2 16,15,14
A2 3,2,14
w 16,15,0
C5 0,2,3
A2 3,15,4
v 1,15,14
w 16,13,14
w 0,17,14
w 3,15,5
mul x14,x2,x14
madd x13,x13,x4,x3
A2 3,2,4
S 14,1
AW 15,4
Ae zr,0,16
AA 6,14,1
w 3,2,5
AA 5,0,16
S 1,14
Ae zr,16,0
AW 2,4
AZ 16,0
Cq 14,1
S 15,6
madd x17,x17,x4,x3
A3 13,5
AA 0,13,5
AA 1,15,6
S 14,15
A3 16,13
Cq 13,16
AZ 14,15
S 2,1
Ae zr,17,0
AA 15,2,1
AA 16,17,0
S 14,2
A3 13,17
C3 15,16,44
CT 16,44
AZ 14,2
AZ 13,17
C3 14,13,44
eor x13,x21,x13,asr #44
mvn x14,x14
adds x9,x9,x14
Am 11,13
AR 8,15
CW 10,16
adds x8,x8,#1
cinc x10,x10,hs
S 27,12
V .L2v
b .L0x
.L0y:
E8
C5 8,27,9
t 9,8,27,3
h 11,9,63
I 8,9
I 10,11
.L0x:
O 9,1
CY 11
A7 .L0
S 8,19
CY 10
b.ge .L0
K 10,520
J 24,96
J 20,96
A5 9,10,27,3
K 9,424
A5 8,9,27,3
CR 27
V .L2q
A4 14,520
K 9,520
K 10,1768
K 11,616
n
J 9,8
J 10,96
J 11,96
K 12,424
L 13,15
.L2D:
ldr x15,[x11],#104
t 0,12,8,3
ldr x16,[x10],#104
neg x17,x15
lsl x3,x0,#4
and x15,x17,x15,asr #63
O 16,0
h 17,14,63
csel x15,x16,x15,gt
mul x16,x15,x15
umulh x15,x15,x15
C4 15,16,44
A2 16,15,14
w 16,15,17
AW 15,14
t 14,9,8,3
h 1,14,63
extr x17,x16,x15,#44
CT 16,44
C9 15,0,13
sub x0,x3,x0
adds x2,x17,x14
Am 16,1
lsl x17,x2,#4
C4 16,2,60
S 17,0
A3 16,15
A7 .L2C
O 8,10
ER
V .L2D
.L2C:
S 17,0
A3 16,15
csetm w0,lt
b .L2B
.L0:
L 0,-1
.L2B:
C2 4080
E4
ret
.L2S:
.type div_q_64_exact,@function
div_q_64_exact:
A0 0,.L2A
AY 8,1,51
clz x9,x1
L 10,13
CU 9,10
O 8,0
csel x9,x9,xzr,ne
lsr x8,x1,x9
A0 8,.L2z
O 0,0
Ax 10,0
O 0,0
CE 11,10,1
lsr x9,x10,x9
Ap 9,11
CE 10,9,8
Ap 9,11
CE 12,9,8
Ap 9,11
CE 13,9,8
Ap 9,11
add x9,x9,x8,lsr #1
udiv x8,x9,x8
lsl x9,x10,#33
CP 9,11,44
CP 9,12,22
CP 9,13,11
Ak 8,9
cneg x0,x8,lt
.L2A:
ret
.L2z:
I 0,zr
ret
.L32:
.ident	"Apple clang version 21.0.0 (clang-2100.5.3.3)"
.addrsig
