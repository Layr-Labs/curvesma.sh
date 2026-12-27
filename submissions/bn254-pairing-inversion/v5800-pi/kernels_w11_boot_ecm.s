.text
.macro Cw a,b,c,d
ldr x\a,[x\b,w\c,uxtw #\d]
.endm
.macro AV a,b
cmp w\a,w\b
.endm
.macro FK a
stp xzr,xzr,[sp,#\a]
.endm
.macro E6 a,b,c
movk x\a,#\b,lsl #\c
.endm
.macro gL
AL 23,24,9
AL 24,25,10
AL 25,26,11
.endm
.macro FG
V 10,9,8
Ce 8,9
.endm
.macro gM
t 10,11,0,16
t 12,13,0,32
.endm
.macro gN
A 3,20
bl ecm_add_n_asm
.endm
.macro gO
Am 29,30,-80
I 24,23,32
.endm
.macro gn
S 8,6,19,9
x 27,23,8
EY
.endm
.macro go
A3 6,7,14,16
A3 8,9,14,16
.endm
.macro Z a
B \a,1
.endm
.macro W a,b,c
FC \a,\b,\c,3
.endm
.macro A7 a
A \a,19
.endm
.macro l a
L \a,0
.endm
.macro Ag a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro C3 a,b,c
sbcs x\a,x\b,x\c
.endm
.macro B6 a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro CZ a,b,c
Ag \a,\b,\c,eq
.endm
.macro AL a,b,c
adcs x\a,x\b,x\c
.endm
.macro AU a,b,i
asr x\a,x\b,#\i
.endm
.macro Af a,b,c
add w\a,w\b,w\c
.endm
.macro A2 a,b,c
sub w\a,w\b,w\c
.endm
.macro CP a,p,i
ldr w\a,[x\p,x\i,lsl #2]
.endm
.macro Ax a,b,c
subs x\a,x\b,x\c
.endm
.macro S a,b,c,d
mul x\a,x\b,x\c
umulh x\d,x\b,x\c
.endm
.macro A a,b
mov x\a,x\b
.endm
.macro F a,b
adcs x\a,x\a,x\b
.endm
.macro J a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro I a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro B a,b
add x\a,x\a,#\b
.endm
.macro C a,b
add x\a,sp,#\b
.endm
.macro E a,b
ldr x\a,[sp,#\b]
.endm
.macro P a,b
adds x\a,x\a,x\b
.endm
.macro Y a
adc x\a,x\a,xzr
.endm
.macro FM
J 20,19,80
J 22,21,64
J 24,23,48
J 26,25,32
J 28,27,16
ldp x29,x30,[sp],#96
.endm
.macro Cg
AL 26,27,10
AL 27,28,11
AL 28,29,12
AL 29,30,13
adc x30,x14,xzr
.endm
.macro L a,b
cmp x\a,#\b
.endm
.macro N a,b
str x\a,[sp,#\b]
.endm
.macro s a,b,c,d
str x\a,[x\b,x\c,lsl #\d]
.endm
.macro FC a,b,c,d
ldr x\a,[x\b,x\c,lsl #\d]
.endm
.macro O a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro H a,b
mov w\a,#\b
.endm
.macro K a,b,c
add x\a,x\b,#\c
.endm
.macro FT
S 8,6,20,10
F 26,8
S 8,6,21,11
F 27,8
S 8,6,22,12
F 28,8
S 8,6,23,13
F 29,8
S 8,6,24,14
F 30,8
.endm
.macro e a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro f a,b
adds x\a,x\b,x\a
.endm
.macro G a,b
cbz x\a,\b
.endm
.macro A4 a
add x\a,sp,#1,lsl #12
.endm
.macro D a,b,c,d
A \a,\b
A \c,\d
.endm
.macro i a,b
sub x\a,x\a,#\b
.endm
.macro V a,b,c
mul x\a,x\b,x\c
.endm
.macro A9 a,b,c,d
ldp x\a,x\b,[x\c],#\d
.endm
.macro M a,b
cmp x\a,x\b
.endm
.macro o a,b,c,d,e
S \a,\b,\c,\d
F \e,\a
.endm
.macro R a,b
mov w\a,w\b
.endm
.macro g a,b
ldr x\a,[x\b]
.endm
.macro Cz
I 21,22,16
I 23,24,32
I 25,26,48
I 27,28,64
.endm
.macro FU
J 27,28,64
J 25,26,48
J 23,24,32
J 21,22,16
.endm
.macro A3 a,b,c,d
stp x\a,x\b,[x\c],#\d
.endm
.macro E7
AL 24,25,11
AL 25,26,13
adc x26,x15,xzr
.endm
.macro AZ
bl ecm_mont_mul_w15
.endm
.macro AM a
bl prop_c15_slow
b \a
.endm
.macro AK a
add sp,sp,#\a
.endm
.macro t a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro Q a
b.eq \a
.endm
.macro a a,b
cmp w\a,#\b
.endm
.macro q a,b,c
smulh x\a,x\b,x\c
.endm
.macro n a,b,c
ldp x\a,x\b,[x\c]
.endm
.macro c a,b
cbnz x\a,\b
.endm
.macro h a,b,c
sub x\a,x\b,#\c
.endm
.macro A5 a
sub sp,sp,#\a
.endm
.macro Ca a,b,c
A \a,\b
A \c,\b
.endm
.macro FW
o 8,7,20,10,26
o 8,7,21,11,27
o 8,7,22,12,28
o 8,7,23,13,29
o 8,7,24,14,30
Y 14
.endm
.macro Ed
C3 6,6,8
C3 7,7,9
.endm
.macro EY
o 8,6,20,11,24
o 8,6,21,13,25
o 8,6,22,15,26
Y 15
.endm
.macro u a,b
adc x\a,x\b,x\a
.endm
.macro C6
bl ecm_mod_add_w18_asm
.endm
.macro C7
bl ecm_mod_sub_w18_asm
.endm
.macro Ee
S 8,6,19,9
P 25,8
FT
Y 14
f 15,25
AL 25,26,9
.endm
.macro AB a,b
ldr w\a,[sp,#\b]
.endm
.macro AP a,b,c
madd x\a,x\b,x\c,x\a
.endm
.macro C8 a,b,c
ldp x\a,x\b,[sp],#\c
ret
.endm
.macro EM
C 4,344
C 5,152
D 0,23,1,21
D 2,26,3,22
bl build_gso_q40_from_B
a 0,1
.endm
.macro w a,b,c
str x\a,[x\b],#\c
.endm
.macro FX
P 23,8
o 8,6,20,10,24
o 8,6,21,11,25
o 8,6,22,12,26
Y 12
f 15,23
gL
adc x26,x12,xzr
.endm
.macro x a,b,c
adds x\a,x\b,x\c
.endm
.macro Am a,b,c
stp x\a,x\b,[sp,#\c]!
.endm
.macro y a
mov x\a,sp
.endm
.macro z a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro Cy
A9 6,7,1,16
A9 8,9,2,16
.endm
.macro C9
bl ecm_addmul1_asm
.endm
.macro k a,b,c
add x\a,x\b,x\c
.endm
.macro AC a,b
str w\a,[sp,#\b]
.endm
.macro AW a,b
add x\a,x\a,x\b
.endm
.macro A8 a,b,c
ldr x\a,[x\b,x\c]
.endm
.macro AA a
cset x\a,hs
.endm
.macro AJ a,b
C 0,\a
C 1,\b
.endm
.macro FY
Am 19,20,-96
Cz
I 29,30,80
O 19,20,2,0
O 21,22,2,16
O 23,24,2,32
Ca 25,zr,26
Ca 27,zr,28
Ca 29,zr,30
L 3,2
.endm
.macro B1 a,b,c
q \a,\b,\c
mul x\b,x\b,x\c
.endm
.macro AX a,b
add w\a,w\a,#\b
.endm
.macro d a
b.hs \a
.endm
.macro U a
b.ne \a
.endm
.macro Ap a,b,c
add x\a,x\a,x\b,lsl #\c
.endm
.macro E8
g 10,8
adds x10,x10,#1
w 10,8,8
.endm
.macro p a,b,c
lsr x\a,x\b,#\c
.endm
.macro FZ
mov x10,#-2305843009213693952
cneg x10,x10,ge
cmp x8,x9,asr #63
CZ 0,9,10
ret
.endm
.macro v a,b,c
lsl x\a,x\b,#\c
.endm
.macro CA a,b,c
V \a,\b,\c
umulh x\b,x\b,x\c
.endm
.macro Ef
mov x12,#549755813888
movk x17,#256,lsl #32
.endm
.macro Aq a,b,c,d
str w\a,[x\b,x\c,lsl #\d]
.endm
.macro Ay a,b
lsr x\a,x\a,x\b
.endm
.macro C2
stp x29,x30,[sp,#-96]!
I 28,27,16
mov x29,sp
I 26,25,32
I 24,23,48
I 22,21,64
I 20,19,80
.endm
.macro AF a,b
cneg x\a,x\b,mi
.endm
.macro AR a,b
subs x\a,x\a,#\b
.endm
.macro B5 a
ldr x\a,[x1],#8
.endm
.macro Eg
D 1,22,2,20
A 4,19
bl ecm_mont_sqr_w15
.endm
.macro E0 a,b
V \a,\b,2
S 8,\a,4,9
x zr,\b,8
.endm
.macro FN
g 6,1
g 8,2
C3 6,6,8
str x6,[x0]
.endm
.macro Fa
n 15,16,0
Ee
Cg
S 8,7,19,9
P 25,8
FW
f 16,25
AL 25,26,9
Cg
A3 15,16,0,16
.endm
.macro CB a
i 3,2
L 3,2
d \a
.endm
.macro E1 a,b
bl chk_dom15
cbz w0,\a
H 0,\b
.endm
.macro Fc
O 10,11,0,16
O 12,13,0,32
P 8,25
F 9,26
F 10,27
F 11,28
F 12,29
F 13,30
.endm
.macro AD a,b,c
str x\a,[x\b,x\c]
.endm
.macro T
ret
.endm
.macro j a
b.lo \a
.endm
.macro r a,b,c
adc x\a,x\b,x\c
.endm
.macro CX
bl bl320_abs
.endm
.macro Fd
Am 19,20,-80
Cz
O 19,20,2,0
O 21,22,2,16
Ca 23,zr,24
Ca 25,zr,26
.endm
.macro A1 a,b
mov x\a,#\b
.endm
.macro CR a,b
lsl x\a,x\a,x\b
.endm
.macro Aa a,b
mul x\a,x\b,x\a
.endm
.macro E9 a
bl ecm_sqr_tri4_asm
c 0,\a
.endm
.macro Cf
F 6,8
F 7,9
.endm
.macro Ek
J 20,19,80
E 27,16
J 22,21,64
.endm
.macro Fe
AK 512
J 20,19,48
E 28,16
J 22,21,32
ldp x29,x30,[sp],#64
.endm
.macro Ff
W 9,23,10
P 8,0
s 8,23,28,3
cinc x8,x9,hs
s 8,23,10,3
.endm
.macro AG a,b,c
umulh x\a,x\b,x\c
.endm
.macro EA
bl barrett_u128_q60
.endm
.macro Fg
y 0
D 1,22,2,21
D 3,20,4,19
bl redc_fused_w15
R 0,zr
.endm
.macro Fk
Am 29,30,-64
N 28,16
y 29
I 22,21,32
I 20,19,48
A5 512
.endm
.macro Em
AL 12,13,9
r 13,11,zr
.endm
.macro EC
D 2,21,3,20
A7 5
.endm
.macro EE
bl ecm_addmul2_asm
.endm
.macro Fn
o 8,7,20,11,24
o 8,7,21,13,25
o 8,7,22,15,26
Y 15
.endm
.macro Fp
J 24,23,96
J 26,25,80
J 28,27,64
J 29,30,48
AK 144
.endm
.macro Fq
AB 19,92
C 24,1640
AB 20,108
E 21,80
H 25,1
E 23,96
.endm
.macro B4 a
cset w\a,eq
.endm
.macro ET a,b
sub x\a,x\a,x\b
.endm
.macro Ak a,b
str x\a,[x\b]
.endm
.macro Ck a,b,c
ldr x\a,[x\a,x\b,lsl #\c]
.endm
.macro C1 a,b
add x\a,x\b,x\a
.endm
.macro Cn
bl copy_n15
.endm
.macro En
movk w1,#65520,lsl #16
T
.endm
.macro Q7
l 8
A1 8,-2305843009213693952
cneg x0,x8,ge
T
.endm
.macro Ce a,b
umulh x\a,x\b,x\a
.endm
.macro Ep
D 0,24,1,21
D 2,25,3,20
.endm
.macro Er
J 29,30,80
FU
C8 19,20,96
.endm
.macro Ar a,b,c
ldur x\a,[x\b,#\c]
.endm
.macro EZ
adds xzr,xzr,xzr
.endm
.macro Ea
subs xzr,xzr,xzr
.endm
.macro CC a
ldr x\a,[sp]
.endm
.macro Z0
S 8,6,4,9
P 12,8
o 8,6,5,11,13
Y 11
f 14,12
.endm
.macro B7 a,b,c
extr x\a,x\a,x\b,#\c
.endm
.macro Et
tbnz w0,#31,.L0
A1 17,1
.endm
.macro E2
A 8,0
H 0,-1
.endm
.macro Eu
P 26,9
F 27,10
F 28,11
.endm
.macro Z1
J 24,23,48
J 26,25,32
ldp x29,x30,[sp],#96
.endm
.macro EF
bl svp_score_gt
.endm
.macro Ew
J 22,21,48
J 24,23,32
.endm
.macro Z3
C 1,1640
C 2,1736
A 0,23
bl flush_U_to_B
.endm
.macro Cq a,b
csel w\a,w\b,w\a,gt
.endm
.macro CE a,b,c
extr x\a,x\b,x\a,#\c
.endm
.macro Ez
bl ecm_redc_step4_asm
.endm
.macro Z7
H 8,48576
A 9,zr
movk w8,#65520,lsl #16
.endm
.macro Zh
S 8,6,19,9
x 15,25,8
FT
Y 14
x 25,26,9
Cg
.endm
.macro B8 a,b
sub w\a,w\a,#\b
.endm
.macro F0
C 2,1792
D 3,21,4,19
.endm
.macro F1
D 2,22,3,20
A 5,19
AZ
.endm
.macro Cr a,b
Ag \a,\b,\a,eq
.endm
.macro F2
add x8,sp,#1,lsl #12
.endm
.macro Cd a
clz x\a,x\a
.endm
.macro F3
bl eval_Z_exact_u256
.endm
.macro B3 a,b
tbz x\a,#0,\b
.endm
.macro CF a,b,c
ccmp x\a,x\b,#\c,eq
.endm
.macro F4
bl ecm_sqr_tri6_asm
.endm
.macro gr a,b,c,d,e
s \a,\b,\c,\d
B \c,\e
.endm
.macro Zn
Ed
C3 10,10,12
C3 11,11,13
.endm
.macro gE
v 23,20,1
e 24,19,26,3
e 25,22,26,3
.endm
.macro Ct a,b,c
add x\a,x\b,x\a,lsl #\c
.endm
.macro B2 a,b,c
stp x\a,x\b,[x\c]
.endm
.macro EW a
A 8,zr
C 9,\a
.endm
.macro F5
C 16,344
C 15,1592
.endm
.macro FR
n 6,7,5
A9 8,9,3,16
.endm
.macro gF
D 0,3,1,4
A 2,5
D 19,5,20,4
A 21,3
.endm
.macro Cu a,b,c,d
ldr x\a,[x\b,w\c,sxtw #\d]
.endm
.macro CU a,b
orr x\a,x\b,x\a
.endm
.macro gG
movk w11,#65520,lsl #16
H 19,192
.endm
.macro EG
FU
C8 19,20,80
.endm
.macro F6
AL 23,24,9
E7
.endm
.macro Ec
Ed
A3 6,7,0,16
.endm
.macro EK
F 16,zr
Y 17
.endm
.macro EN
M 9,26
B 9,1
.endm
.macro F9
bl ecm_add_ip_asm
.endm
.macro CH a,b
mul x\a,x\a,x\b
.endm
.macro ER a
cmp x8,x\a,lsl #1
.endm
.macro gH
C 16,344
E6 17,256,32
.endm
.macro gI
A3 6,7,0,16
A3 10,11,0,16
i 15,1
.endm
.macro E3
bl sf_mul
.endm
.macro E4 a
cneg x\a,x\a,lt
.endm
.macro CK a,b,c
D 0,\a,1,\b
A 2,\c
.endm
.macro CN a,b,c
S 8,\a,\b,9
P \c,8
.endm
.macro gJ
K 1,22,256
D 2,22,3,21
A7 4
.endm
.macro gx a
lsl x\a,x\a,#1
.endm
.macro FA
bl mul_base_w15
.endm
.macro AS a,b,c
B \a,\b
B \c,\b
.endm
.macro gK
Cy
A9 10,11,1,16
A9 12,13,2,16
.endm
.macro X a
A \a,zr
.endm
.macro AY a,b,c
gr \a,\b,\c,3,1
.endm
.macro A0 a,b
D 0,\a,1,\b
.endm
.macro m a,b
Ca \a,zr,\b
.endm
.macro AE a,b
D 1,\a,2,\b
.endm
.macro Az a
I 20,19,\a
.endm
.macro B0 a
J 20,19,\a
.endm
.macro Ba a,b
cinc x\a,x\b,hs
.endm
.macro C0 a
D 3,\a,4,19
.endm
.macro AH a,b
D 2,\a,3,\b
.endm
.macro A6 a
L \a,12
.endm
.macro B9 a,b,c
csel \a,\b,\c,eq
.endm
.macro AO a,b,c,d,e,f,g,h
o \a,\b,\c,\d,\e
o \a,\b,\f,\g,\h
.endm
.macro CG a
AK \a
FM
T
.endm
.globl boot_prered_lll_w18
boot_prered_lll_w18:
C2
A5 2896
R 19,3
D 21,1,23,0
R 20,zr
R 27,zr
C 13,1736
C 24,1640
C 14,440
F5
H 25,1
H 17,12
N 2,64
AC zr,44
AC zr,76
N 0,96
.L0n:
AV 20,19
d .Lu
a 27,47
b.hi .Lu
EW 1736
.L0A:
e 11,8,8,1
.macro AI
A 8,zr
.endm
.macro AT
H 0,-1
.endm
.macro C4
A9 6,7,1,16
.endm
.macro AN
A 0,20
.endm
.macro Ac
R 0,zr
.endm
.macro C5
A 10,zr
.endm
.macro Ae
L 10,0
.endm
.macro Cx
A3 6,7,5,16
.endm
.macro Aw
L 0,0
.endm
.macro CT
AX 27,1
.endm
C5
Aq 25,15,8,2
e 12,13,11,5
Ct 11,14,5
s 12,24,8,3
s 11,16,8,3
.L0F:
M 8,10
B4 11
AY 11,9,10
A6 10
U .L0F
Z 8
B 9,96
A6 8
U .L0A
AB 22,76
E 0,64
subs w8,w17,w22
add w8,w8,w8,lsl #3
lsl w8,w8,#2
csel w1,w8,wzr,hi
bl sf_norm_u64
a 22,13
H 8,19
H 9,2
H 10,20
csinc x8,x8,xzr,eq
A 26,0
Cr 9,10
a 22,14
H 10,99
CZ 11,10,8
H 8,100
A 22,1
CZ 8,8,9
CT
I 8,11,48
.L0Q:
EM
U .L0o
CT
a 27,49
U .L0Q
b .L0
.L0o:
Et
R 1,zr
H 28,1
F5
Ef
AC zr,40
AC 19,92
N 21,80
I 22,26,24
.L0p:
AV 20,19
d .Le
a 27,47
b.hi .Le
sxtw x13,w28
Cu 21,16,28,3
subs w14,w28,#1
AC 20,108
N 14,128
N 28,112
b.lt .Lq
H 8,480
AC 27,124
umaddl x24,w14,w8,x23
C 8,1640
Cu 25,8,28,3
A 8,14
.L0q:
W 23,21,8
A 26,8
k 8,23,12
M 8,17
j .Lo
sub x9,x12,x23
AU 8,8,40
l 23
p 9,9,40
csneg x22,x8,x9,ge
G 22,.Lo
l 22
AF 8,22
p 9,8,19
clz x28,x8
c 9,.Lp
CP 8,15,26
H 9,64
A2 20,9,28
CP 9,15,13
Af 8,8,20
AV 9,8
csel w9,w9,w8,gt
a 9,51
b.le .L0r
D 0,25,27,13
AC 1,136
bl row_max_bl_i64
C 8,1640
W 19,8,26
C 8,1592
Aq 0,8,27,2
A7 0
bl row_max_bl_i64
C 15,1592
A 13,27
Af 9,0,20
Aq 0,15,26,2
AB 1,136
E 14,128
CP 8,15,13
AB 27,124
A1 17,1
E6 17,256,32
A1 12,549755813888
C 16,344
AV 8,9
Cq 9,8
a 9,53
d .Lp
b .L0s
.L0r:
C 8,1640
W 19,8,26
.L0s:
W 8,16,26
C5
AX 9,1
Aq 9,15,13,2
.L0t:
A8 9,19,10
A8 11,25,10
msub x9,x9,x22,x11
AD 9,25,10
B 10,8
L 10,96
U .L0t
sub x9,x23,x22,lsl #40
s 9,21,26,3
G 26,.L0E
X 9
.L0u:
W 10,8,9
W 11,21,9
msub x10,x10,x22,x11
AY 10,21,9
M 26,9
U .L0u
H 1,1
.Lo:
h 8,26,1
i 24,480
c 26,.L0q
b .Lq
.Lp:
E 19,96
cbz w1,.L0w
C 1,1640
C 2,1736
D 0,19,20,13
bl flush_U_to_B
cbnz w0,.L0
EW 1736
C 10,1640
C 11,1592
H 12,1
.L0v:
s 9,10,8,3
B 9,96
Aq 12,11,8,2
Z 8
A6 8
U .L0v
A 13,20
AC zr,40
.L0w:
H 8,480
add w21,w28,#252
H 23,12
smaddl x25,w13,w8,x19
D 20,24,19,25
.L0x:
AN
CX
R 26,0
A7 0
CX
R 8,0
cbz w26,.L0y
AV 26,21
AT
b.gt .Lf
a 8,317
b.gt .Lf
b .L0z
.L0y:
a 8,317
b.gt .L0
.L0z:
AR 23,1
AS 20,40,19
U .L0x
X 20
neg x19,x22
.L0B:
k 1,24,20
D 0,25,2,19
R 3,zr
bl i320_addmul_i64_sh
AS 20,40,25
L 20,480
U .L0B
J 22,26,24
AI
AB 19,92
AB 20,108
C 9,440
E 21,80
C 10,344
.L0C:
AD 9,10,8
B 8,8
B 9,96
L 8,96
U .L0C
E 23,96
CT
C 24,1640
H 25,1
.L0D:
EM
U .L0L
CT
a 27,49
Q .L0
b .L0D
.L0E:
H 1,1
.Lq:
C 8,152
add x24,x8,w14,sxtw #4
e 28,8,13,4
z 26,24,8
z 25,28,8
subs w8,w25,w26
b.gt .Ls
Cu 22,21,14,3
g 19,24
neg w11,w8
g 20,28
l 22
AF 9,22
lsr x11,x20,x11
cmn w8,#59
V 10,9,9
AG 9,9,9
B7 9,10,40
CA 10,9,19
extr x8,x9,x10,#40
csel x9,xzr,x11,lt
k 0,9,8
J 8,9,48
Aa 8,0
Aa 9,19
M 8,9
b.ge .Ls
R 1,26
N 13,136
bl sf_norm_u64
L 0,1
b.lt .L0
E 11,136
C 10,1640
N 20,16
E 20,128
D 12,0,13,1
W 8,10,11
A0 19,26
Cu 9,10,20,3
str x8,[x10,w20,sxtw #3]
C 8,344
s 9,10,11,3
Cu 9,8,20,3
C 10,1592
str x21,[x8,w20,sxtw #3]
AH 12,13
N 9,8
D 21,12,23,13
s 9,8,11,3
CP 8,10,11
ldr w9,[x10,w20,sxtw #2]
str w8,[x10,w20,sxtw #2]
Aq 9,10,11,2
bl sf_div
E 2,16
D 3,25,26,0
A 19,1
E3
L 0,1
b.lt .L0
A 25,0
C 2,144
A 0,26
A 26,1
A7 1
bl sf_to_q40
E 8,144
A 1,20
B2 21,23,24
B2 25,26,28
V 9,8,22
q 8,8,22
B7 8,9,40
E 9,8
str x8,[x9,w20,sxtw #3]
cbz w0,.L0J
E 28,112
AB 8,44
C 24,1640
J 22,26,24
H 25,1
a 28,1
AB 19,92
AB 20,108
E 21,80
E 23,96
AX 8,1
Cq 28,1
AC 8,44
.Lr:
Z3
cbnz w0,.L0
EW 440
C 10,1736
C 11,344
C 12,1592
.L0G:
s 10,24,8,3
B 10,96
s 9,11,8,3
B 9,96
Aq 25,12,8,2
Z 8
A6 8
U .L0G
CT
.L0H:
EM
U .L0I
CT
a 27,49
Q .L0
b .L0H
.Ls:
E 28,112
Fq
AX 28,1
.Lt:
a 28,12
AX 20,1
b.lt .L0p
b .Le
.L0I:
Et
R 1,zr
C 16,344
Ef
AC zr,40
b .L0O
.L0J:
E 9,112
Fq
E 26,32
a 9,10
b.gt .L0M
E 28,136
A1 17,1
R 9,zr
gH
K 10,28,1
.L0K:
W 11,16,10
Z 10
W 12,11,28
Cu 15,11,1,3
V 13,12,22
q 14,12,22
CE 13,14,40
Ax 13,15,13
s 13,11,28,3
V 14,13,8
q 15,13,8
CE 14,15,40
AW 12,14
AF 14,13
str x12,[x11,w1,sxtw #3]
l 12
AF 15,12
CU 14,15
p 14,14,57
l 14
csinc w9,w9,wzr,eq
A6 10
U .L0K
a 9,0
cset w8,ne
b .L0N
.L0L:
Et
E 28,112
R 1,zr
F5
Ef
b .Lt
.L0M:
A1 17,1
R 8,zr
gH
.L0N:
AB 9,44
E 28,112
A1 12,549755813888
E 22,24
AX 9,1
a 28,1
AC 9,44
AB 9,40
Cq 28,1
tbnz w8,#0,.Lr
a 9,511
b.ge .Lr
AX 9,1
H 1,1
AC 9,40
.L0O:
C 15,1592
b .Lt
.Le:
cbz w1,.L0P
Z3
C 15,1592
C 16,344
cbnz w0,.L0
.L0P:
AB 8,76
C 13,1736
C 14,440
H 17,12
AX 8,1
a 8,15
AC 8,76
U .L0n
.Lu:
AB 8,44
a 27,47
ccmp w20,w19,#2,ls
bfi w8,w20,#16,#16
csinv w0,w8,wzr,lo
b .Lf
.L0:
AT
.Lf:
CG 2896
.L30:
sf_norm_u64:
G 0,.L1J
clz x8,x0
H 9,53
H 11,10
eor w10,w8,#0x3f
L 8,10
A2 8,11,8
A2 9,9,10
lsr x11,x0,x8
Af 8,8,1
lsl x12,x0,x9
A2 9,1,9
B9 w9,w1,w9
Cr 12,0
a 10,54
csel w1,w9,w8,lo
Ag 0,12,11,lo
T
.L1J:
H 1,48576
En
.L31:
build_gso_q40_from_B:
C2
A5 4096
A5 3232
A4 22
A4 28
D 24,0,19,zr
B 22,2648
B 28,2072
N 5,48
stp x4,x0,[sp]
I 2,3,64
N 1,192
.L1R:
R 27,zr
R 26,zr
H 23,6
A 25,24
.L1X:
A 0,25
CX
AV 0,27
Cq 27,0
K 0,25,240
CX
AV 0,26
B 25,40
Cq 26,0
AR 23,1
U .L1X
a 27,54
H 9,54
A 21,28
csel w8,w27,w9,gt
a 26,54
A 20,22
sub w25,w8,#54
F2
Cq 9,26
B 8,2024
sub w26,w9,#54
Aq 25,8,19,2
F2
B 8,1976
Aq 26,8,19,2
.L2a:
k 27,24,23
R 1,25
A 0,27
bl i320_shr_i64
w 0,20,8
K 0,27,240
R 1,26
bl i320_shr_i64
B 23,40
w 0,21,8
L 23,240
U .L2a
Z 19
B 24,480
B 22,48
A6 19
B 28,48
U .L1R
E 8,192
A4 14
A4 16
m 9,12
H 13,64
B 8,24
B 14,2072
B 16,2648
N 8,16
.L2b:
AI
R 2,zr
R 3,zr
.L2c:
A8 10,14,8
A8 15,16,8
B 8,8
Ae
AF 11,10
Ae
Cd 11
A2 11,13,11
B9 w10,wzr,w11
l 15
AF 11,15
l 15
Cd 11
A2 11,13,11
B9 w11,wzr,w11
AV 11,2
csel w2,w11,w2,hi
AV 10,3
csel w3,w10,w3,hi
L 8,48
U .L2c
I 16,14,24
subs w10,w2,#36
A4 14
csel w15,wzr,w10,lo
subs w10,w3,#36
B 14,776
e 8,12,12,1
A4 11
Aq 15,14,12,2
csel w14,wzr,w10,lo
A4 10
B 11,2648
B 10,2072
Ap 11,8,4
N 15,192
Ct 8,10,4
A4 10
N 12,40
B 10,728
N 9,56
Aq 14,10,12,2
g 10,11
I 10,14,176
z 10,11,8
N 10,168
A2 10,13,15
H 15,6
N 10,160
g 10,8
N 10,152
z 10,8,8
N 10,144
A2 10,13,14
N 10,136
z 10,11,16
N 10,128
z 10,11,24
N 10,120
z 10,8,16
N 10,112
z 10,8,24
N 10,104
z 10,11,32
N 10,96
z 10,11,40
N 10,88
O 10,11,8,32
A 8,9
N 10,80
E 10,16
.L1S:
O 12,14,10,-24
E 28,80
J 0,13,168
J 20,6,120
J 23,7,104
q 9,13,12
J 30,26,88
V 16,13,12
J 4,13,144
q 17,13,12
Aa 12,13
B1 13,0,14
q 1,4,14
Aa 14,4
O 4,19,10,-8
f 16,0
u 9,13
V 22,6,4
q 5,6,4
f 12,14
r 14,1,17
q 6,7,4
f 16,22
Aa 4,7
u 9,5
B1 7,20,19
f 12,4
q 21,23,19
u 14,6
Aa 19,23
O 23,24,10,8
f 16,20
B 10,48
u 9,7
B1 25,26,23
f 12,19
u 14,21
q 27,28,23
Aa 23,28
f 16,26
V 13,30,24
u 9,25
q 28,30,24
f 12,23
V 17,11,24
u 14,27
P 13,16
E 16,192
q 0,11,24
u 9,28
lsr x16,x13,x16
f 12,17
E 17,160
u 14,0
CR 9,17
E 17,184
E 0,136
a 2,37
lsr x17,x12,x17
orr x9,x9,x16
A4 16
CR 14,0
Ag 9,13,9,lo
B 16,1400
a 3,37
AD 9,16,8
orr x13,x14,x17
A4 14
B 14,824
Ag 9,12,13,lo
AR 15,1
AD 9,14,8
B 8,8
U .L1S
J 14,12,32
H 13,64
E 16,24
E 9,56
Z 12
AS 16,48,14
A6 12
B 9,48
U .L2b
A4 14
A4 15
A4 19
B 14,2648
B 15,2072
m 20,21
X 13
K 16,14,40
K 22,15,24
H 1,4
B 19,2024
N 16,56
.L1T:
A4 11
e 8,13,13,1
add x9,sp,#1,lsl #12
B 11,776
B 9,1400
CP 10,19,13
CP 11,11,13
Ap 9,8,4
A4 12
B 12,824
add x0,sp,#1,lsl #12
N 13,24
Af 10,10,11
Ct 8,12,4
A4 12
AC 10,152
O 11,10,9,32
B 12,1976
B 0,728
X 23
CP 12,12,13
CP 13,0,13
X 28
O 2,0,9,16
I 10,11,136
O 11,10,8,32
I 21,20,32
N 1,192
I 0,2,176
O 2,0,8,16
I 10,11,120
n 8,10,8
I 0,2,160
I 8,10,104
n 10,8,9
I 8,10,88
Af 8,12,13
AC 8,80
.L1U:
J 10,13,96
k 12,16,23
A8 8,14,23
A8 11,15,23
k 16,22,23
E 0,88
J 7,3,176
q 9,8,10
J 26,4,160
E 2,112
E 27,144
E 30,128
Aa 10,8
B1 8,11,13
O 13,14,12,-32
B1 15,13,0
O 17,0,16,-16
B1 1,17,2
f 10,13
u 9,15
z 15,16,16
B1 2,14,3
f 11,17
q 3,0,4
u 8,1
CH 0,4
O 4,5,12,-16
g 12,12
f 10,14
u 9,2
B1 6,4,7
n 7,24,16
E 16,120
f 11,0
u 8,3
B1 25,7,26
f 10,4
u 9,6
B1 26,5,27
f 11,7
q 27,24,30
u 8,25
CH 24,30
E 30,136
f 10,5
q 13,12,30
u 9,26
CH 12,30
f 11,24
V 14,15,16
u 8,27
q 15,15,16
x 0,12,10
r 1,13,9
ldr w9,[x19,x28]
x 24,14,11
r 25,15,8
AB 8,152
Af 2,9,8
bl sf_norm_i128
AH 0,1
J 0,1,64
E3
F2
AB 9,80
A 26,0
B 8,1976
D 27,1,0,24
ldr w8,[x8,x28]
A 1,25
C 25,2520
Af 2,8,9
bl sf_norm_i128
AH 0,1
A0 26,27
k 24,25,21
bl sf_add
k 8,25,20
B2 0,1,24
A4 19
B2 0,1,8
E 1,192
E 16,56
A4 15
A4 14
B 28,4
B 19,2024
B 15,2072
B 14,2648
B 21,16
M 1,28
B 20,192
B 23,48
U .L1U
J 13,21,24
B 1,4
E 20,40
Z 13
B 21,192
B 20,16
A6 13
U .L1T
ldp x21,x25,[sp]
C 9,216
E 8,48
H 11,48576
X 27
K 10,9,8
h 28,9,8
A1 9,-1
h 26,25,480
B 8,8
gG
I 9,8,168
N 10,136
.L1V:
W 9,21,27
AI
N 10,192
.L1W:
AD zr,9,8
B 8,8
L 8,96
stur xzr,[x10,#-8]
str w11,[x10],#16
U .L1W
C 8,2520
AP 8,27,19
Ap 8,27,4
n 23,22,8
E 8,48
Ap 8,27,4
G 27,.L23
E 20,136
N 26,160
X 26
I 8,28,144
N 25,8
N 27,184
.L1Y:
C 8,2520
E 21,176
A 28,20
AP 8,27,19
E 19,192
A 27,26
Ap 8,26,4
n 24,25,8
G 26,.L20
.L1Z:
O 0,1,28,-8
O 2,3,21,-8
E3
A 2,0
O 0,8,19,-8
A 3,1
A 1,8
E3
A 3,1
neg x2,x0
A0 24,25
bl sf_add
D 24,0,25,1
AR 27,1
AS 21,16,28
B 19,16
U .L1Z
.L20:
E 8,48
A0 24,25
Ap 8,26,4
n 2,3,8
bl sf_div
E 27,184
C 8,216
H 19,192
AH 24,25
AP 8,27,19
Ap 8,26,4
B2 0,1,8
E3
A 3,1
neg x2,x0
A0 23,22
bl sf_add
Z 26
D 23,0,22,1
M 26,27
B 20,192
U .L1Y
J 8,28,144
L 23,1
J 26,20,160
ldp x21,x25,[sp]
B2 23,22,8
D 19,28,22,26
b.lt .Lh
.L21:
O 23,24,19,-8
C 2,208
A0 23,24
bl sf_to_q40
cbz w0,.L22
C 2,204
A0 23,24
bl sf_round_shifted
c 0,.L25
.L22:
W 8,21,27
E 9,208
K 10,20,1
L 10,1
i 19,16
i 22,480
s 9,8,20,3
i 20,1
b.gt .L21
b .L24
.L23:
L 23,1
B2 23,22,8
b.lt .Lh
.L24:
E 10,192
E 8,168
Z 27
H 11,48576
AS 25,480,26
A6 27
B 10,192
Z 8
B 28,208
gG
N 8,168
U .L1V
Ac
b .Lb
.L25:
Aw
AB 20,204
A 23,0
AF 8,0
X 19
Cd 8
A2 8,20,8
add w24,w8,#64
.L26:
k 0,22,19
CX
R 21,0
k 0,25,19
CX
R 8,0
cbz w21,.L27
Af 9,24,21
AT
a 9,316
b.gt .Lb
a 8,317
b.gt .Lb
b .L28
.L27:
a 8,317
b.gt .Lh
.L28:
B 19,40
L 19,480
U .L26
neg x21,x23
H 19,12
.L29:
CK 25,22,21
R 3,20
bl i320_addmul_i64_sh
AR 19,1
AS 25,40,22
U .L29
H 0,1
b .Lb
.Lh:
AT
.Lb:
AK 4096
CG 3232
.L3c:
row_max_bl_i64:
m 9,8
.L2d:
L 9,96
Q .L2e
A8 10,0,9
B 9,8
Ae
AF 10,10
CU 8,10
b .L2d
.L2e:
Cd 8
H 9,64
A2 0,9,8
T
.L3h:
flush_U_to_B:
C2
A5 4096
A5 1984
A4 24
D 19,2,26,1
D 21,0,23,zr
B 24,1688
A 25,0
.L2f:
A6 23
Q .L2E
D 20,zr,22,25
.L2q:
L 20,24
Q .L2D
A 0,22
CX
strh w0,[x24,x20]
B 20,2
B 22,40
b .L2q
.L2D:
Z 23
B 25,480
B 24,24
b .L2f
.L2E:
AI
.L2F:
A6 8
Q .L2j
W 10,26,8
A4 11
X 9
B 11,1688
.L2G:
A6 9
Q .L2g
W 13,10,9
G 13,.LB
l 13
X 12
AF 13,13
Cd 13
.LA:
L 12,24
Q .LB
ldrh w14,[x11,x12]
B 12,2
cbz w14,.LA
A2 14,14,13
B8 14,251
cmn w14,#315
d .LA
b .L2h
.LB:
Z 9
B 11,24
b .L2G
.L2g:
Z 8
b .L2F
.L2h:
AT
.L2i:
AK 4096
CG 1984
.L2j:
X 23
C 24,24
I 26,21,8
.L2k:
A6 23
Q .L2u
D 8,zr,9,24
.L2l:
A6 8
Q .L2o
C5
.L2m:
L 10,40
Q .L2n
AD zr,9,10
B 10,8
b .L2m
.L2n:
Z 8
B 9,40
b .L2l
.L2o:
Ck 26,23,3
A4 20
X 25
B 20,1688
A 28,21
.L2p:
A6 25
Q .L2t
W 22,26,25
G 22,.LC
D 21,zr,27,20
.L2r:
L 21,480
Q .LC
ldrh w8,[x27]
cbz w8,.L2s
k 0,24,21
k 1,28,21
A 2,22
bl i320_addmul_i64
.L2s:
B 21,40
B 27,2
b .L2r
.LC:
Z 25
B 20,24
B 28,480
b .L2p
.L2t:
J 26,21,8
Z 23
B 24,480
b .L2k
.L2u:
AI
C 9,24
.L2v:
A6 8
Q .L2C
D 10,zr,11,9
A 12,21
.L2w:
A6 10
Q .L2z
X 13
.L2x:
L 13,40
Q .L2y
A8 14,11,13
AD 14,12,13
B 13,8
b .L2x
.L2y:
Z 10
AS 12,40,11
b .L2w
.L2z:
C5
.L2A:
A6 10
Q .L2B
M 8,10
B4 11
AY 11,19,10
b .L2A
.L2B:
Z 8
AS 21,480,9
B 19,96
b .L2v
.L2C:
Ac
b .L2i
.L3i:
bl320_abs:
z 8,0,32
tbnz x8,#63,.L2N
H 9,4
H 8,320
tbnz w9,#31,.L2M
.L2L:
Cw 10,0,9,3
c 10,.L2I
B8 9,1
B8 8,64
tbz w9,#31,.L2L
.L2M:
Ac
T
.L2N:
A5 48
AI
H 10,1
C 9,8
.L2O:
L 8,40
Q .L2P
A8 11,0,8
mvn x11,x11
P 10,11
AD 10,9,8
B 8,8
cset w10,hs
b .L2O
.L2P:
H 9,4
H 8,320
C 10,8
tbnz w9,#31,.L2H
.L2Q:
Cw 11,10,9,3
c 11,.L2J
B8 9,1
B8 8,64
tbz w9,#31,.L2Q
.L2H:
Ac
b .L2K
.L2I:
clz x9,x10
A2 0,8,9
T
.L2J:
clz x9,x11
A2 0,8,9
.L2K:
AK 48
T
.L3j:
i320_addmul_i64_sh:
G 2,.Lc
a 3,319
b.gt .Lc
asr w11,w3,#6
L 2,1
b.lt .L2S
R 8,3
sxtw x9,w11
m 13,10
X 12
mvn w11,w8
.L2R:
L 9,4
b.gt .Lc
p 13,13,1
B5 14
W 16,0,9
lsl x15,x14,x8
Ay 13,11
P 10,16
CU 13,15
Ba 12,12
CA 15,13,2
P 10,15
AY 10,0,9
r 10,12,13
D 13,14,12,zr
b .L2R
.L2S:
R 9,3
sxtw x10,w11
m 15,12
m 8,14
neg x11,x2
mvn w13,w9
.L2T:
L 10,4
b.gt .Lc
p 15,15,1
B5 16
W 2,0,10
lsl x17,x16,x9
Ay 15,13
CU 15,17
CA 17,15,11
P 17,8
r 8,15,14
Ax 14,2,17
A 15,16
Ax 12,14,12
AY 12,0,10
cset w14,lo
M 2,17
cinc x12,x14,lo
X 14
b .L2T
.Lc:
T
.L3k:
sf_div:
Z7
G 0,.LD
G 2,.LD
Aw
A1 11,18014398509481984
AF 8,0
l 2
AF 9,2
p 10,9,27
Z 10
udiv x10,x11,x10
V 11,10,9
Ce 9,10
B7 9,11,26
A1 11,72057594037927936
sub x9,x11,x9
CA 11,9,10
B7 9,11,28
A2 11,1,3
sub w13,w11,#54
FG
B7 8,10,54
eor x10,x2,x0
p 9,8,53
v 12,8,1
p 14,8,54
p 15,8,1
l 9
sub w9,w11,#55
B8 11,53
Ag 8,8,12,ne
csel w9,w13,w9,ne
l 14
CZ 12,8,15
B9 w8,w9,w11
Ae
cneg x9,x12,lt
.LD:
A0 9,8
T
.L3l:
sf_mul:
Z7
G 0,.LE
G 2,.LE
Aw
Af 11,3,1
AF 8,0
l 2
AF 9,2
FG
B7 8,10,53
eor x10,x2,x0
p 9,8,54
l 9
cset w9,ne
lsr x9,x8,x9
H 8,53
cinc w8,w8,ne
Ae
Af 8,11,8
E4 9
.LE:
A0 9,8
T
.L3m:
sf_to_q40:
G 0,.L2V
cmn w1,#34
b.le .L2W
.L2U:
H 0,1
T
.L2V:
AI
b .L2Z
.L2W:
Aw
AF 8,0
cmn w1,#40
j .L2X
K 9,1,40
CR 8,9
p 9,8,58
c 9,.L2U
b .L2Y
.L2X:
H 9,-40
cmn w1,#103
A2 9,9,1
Ay 8,9
csel x8,xzr,x8,lo
.L2Y:
Aw
E4 8
.L2Z:
Ac
Ak 8,2
T
.L3n:
.globl boot_svp_score_w18
boot_svp_score_w18:
C2
A5 1584
D 21,4,22,3
D 19,0,8,zr
C 27,72
C 28,328
N 6,8
N 5,64
I 1,2,32
.L0R:
A6 8
Q .L0U
X 20
I 19,8,48
.L16:
L 20,48
Q .L1d
A7 0
bl i320_shr64
AD 0,27,20
K 0,19,240
bl i320_shr96
AD 0,28,20
B 20,8
B 19,40
b .L16
.L1d:
E 9,56
H 10,96
C 11,424
J 13,14,32
AI
B6 9,9,10,11
K 10,9,24
K 11,9,48
K 12,9,72
.L1e:
L 8,3
Q .L0T
m 3,0
m 4,1
m 5,16
m 2,15
X 17
.L1f:
L 3,48
Q .L0S
A8 6,13,3
A8 7,27,3
A8 20,14,3
A8 24,28,3
B 3,8
V 30,7,6
q 19,7,6
q 23,7,20
f 0,30
CH 7,20
u 4,19
q 25,24,6
Aa 6,24
f 1,7
V 26,24,20
u 5,23
q 20,24,20
f 16,6
u 2,25
f 15,26
u 17,20
b .L1f
.L0S:
CE 0,4,40
CE 1,5,40
CE 16,2,40
CE 15,17,40
s 0,9,8,3
B 14,48
s 1,10,8,3
B 13,48
s 16,11,8,3
AY 15,12,8
b .L1e
.L0T:
J 19,8,48
Z 8
B 19,480
b .L0R
.L0U:
E 19,64
X 20
C 23,424
.L0V:
L 20,1152
Q .L0W
k 0,23,20
D 4,22,5,21
K 1,0,24
K 2,0,48
K 3,0,72
A7 6
F3
B 20,96
B 19,32
b .L0V
.L0W:
H 9,1
E 19,64
AI
C 25,328
H 23,12
N 9,16
H 24,96
C 26,424
.L0X:
A6 8
Q .L15
B6 9,8,24,26
E 20,16
I 9,8,24
.L0Y:
A6 20
Q .L14
B6 9,20,24,26
R 3,zr
I 9,20,40
.L0Z:
a 3,2
Q .L13
E 1,24
E 2,40
C 0,72
AC 3,56
bl svp_vec_addsub
R 8,23
C 0,72
A 4,22
sxtw x8,w8
A 5,21
e 6,19,8,5
C 8,72
add w19,w23,#1
K 1,8,24
K 2,8,48
K 3,8,72
F3
R 23,19
.L10:
L 20,11
Q .L12
Z 20
sxtw x8,w23
E 9,64
B6 28,20,24,26
R 27,zr
AX 23,2
e 19,9,8,5
.L11:
a 27,2
Q .L10
AJ 328,72
A 2,28
R 3,27
bl svp_vec_addsub
C 0,328
K 1,25,24
K 2,25,48
K 3,25,72
D 4,22,5,21
A7 6
F3
CT
B 19,32
b .L11
.L12:
AB 3,56
E 19,64
E 8,32
E 20,48
AX 3,1
b .L0Z
.L13:
Z 20
b .L0Y
.L14:
E 9,16
AS 8,1,9
N 9,16
b .L0X
.L15:
R 24,zr
R 21,zr
C 25,72
.L17:
a 21,1024
Q .L1a
a 24,127
b.gt .L19
add w20,w24,#1
strh w21,[x25,w24,sxtw #1]
.L18:
subs w8,w24,#1
b.lt .Lv
lsr w26,w8,#1
ldrh w19,[x25,w24,uxtw #1]
E 0,64
ldrh w22,[x25,w26,uxtw #1]
R 1,19
R 2,22
EF
cbz w0,.Lv
strh w19,[x25,w26,uxtw #1]
strh w22,[x25,w24,uxtw #1]
R 24,26
b .L18
.L19:
ldrh w1,[sp,#72]
A7 0
R 2,21
EF
cbz w0,.Lw
C 1,72
A7 0
H 2,128
strh w21,[sp,#72]
bl svp_heap_sift_down
b .Lw
.Lv:
E 19,64
R 24,20
.Lw:
AX 21,1
b .L17
.L1a:
sbfiz x8,x24,#1,#32
sub w19,w24,#1
H 21,127
C 22,72
h 20,8,2
tbnz w21,#31,.L1c
.L1b:
ldrh w9,[x22,x20]
E 10,8
C 1,72
E 0,64
ldrh w8,[sp,#72]
R 2,19
strh w8,[x10,w21,uxtw #1]
strh w9,[sp,#72]
bl svp_heap_sift_down
B8 21,1
B8 19,1
i 20,2
tbz w21,#31,.L1b
.L1c:
R 0,23
CG 1584
.L32:
i320_shr64:
O 11,8,0,24
z 10,0,16
AU 9,8,63
cmp x8,x8,asr #63
CF 10,9,0
CF 11,9,0
Q .L1g
Q7
.L1g:
z 9,0,8
l 8
FZ
.L33:
i320_shr96:
O 10,8,0,24
z 9,0,16
p 12,9,32
AU 11,8,63
cmp x10,x8,asr #63
R 10,11
CF 8,11,0
CF 12,10,0
Q .L1h
Q7
.L1h:
z 10,0,8
l 8
B7 9,10,32
FZ
.L34:
eval_Z_exact_u256:
A5 336
I 22,21,304
X 22
I 29,30,240
C 29,240
I 28,27,256
I 26,25,272
I 24,23,288
Az 320
I 6,0,8
I 4,5,48
I 2,3,32
N 1,24
.L1i:
L 22,3
Q .L1l
J 8,9,16
H 7,1
Ck 8,22,3
Ck 9,22,3
AU 10,8,63
AU 11,9,63
x 12,9,8
q 25,9,8
r 13,11,10
Ax 14,8,9
AG 15,12,14
sbc x10,x10,x11
V 2,12,14
B6 10,12,10,15
J 11,15,32
V 24,9,8
Ck 11,22,3
Ck 15,22,3
B6 23,13,14,10
AU 12,11,63
AU 16,15,63
x 17,15,11
q 9,11,15
r 10,16,12
Ax 13,11,15
v 6,24,1
AG 14,17,13
sbc x8,x12,x16
N 6,64
V 12,11,15
B6 8,17,8,14
B6 28,10,13,8
E 8,48
B7 9,12,63
V 10,17,13
Ap 8,22,4
I 12,9,88
n 27,19,8
I 2,10,72
E 10,56
A0 27,19
Ap 10,22,4
n 21,20,10
D 4,21,5,20
bl signed_mul_lo_carry
AG 8,23,27
CE 24,25,63
sbfx x25,x25,#62,#1
AU 26,23,63
J 6,12,72
AG 9,21,24
E 2,64
D 4,21,5,20
R 7,zr
AP 8,23,19
V 10,23,27
AP 9,21,25
AP 8,26,27
f 10,12
V 11,21,24
AP 9,20,24
u 8,28
P 10,0
A 0,27
r 8,8,1
A7 1
M 10,11
sbc x28,x8,x9
bl signed_mul_lo_carry
AG 9,21,23
J 12,13,88
AG 8,24,27
AP 9,21,26
AP 8,24,19
V 11,21,23
V 10,24,27
AP 9,20,23
adds x11,x11,x12,lsl #1
AP 8,25,27
q 12,28,28
r 9,9,13
f 10,11
u 8,9
cmn x10,x0
V 9,28,28
r 8,8,1
V 10,8,8
q 8,8,8
P 9,10
u 8,12
L 9,1
csinc x10,x9,xzr,hi
l 8
csinc x9,x9,xzr,ne
Cr 9,10
h 10,29,32
s 9,10,22,3
h 9,29,56
AY 8,9,22
b .L1i
.L1l:
O 11,12,29,-32
X 9
O 15,14,29,-56
m 8,10
FK 136
AG 0,12,11
FK 120
FK 104
V 16,14,11
V 13,12,11
Ce 11,14
P 16,0
AG 1,15,12
V 17,15,14
Aa 12,15
Ce 14,15
cset w15,hs
f 11,1
cset w0,hs
P 11,17
Ba 17,0
f 12,16
F 11,15
t 13,12,29,-88
C 13,104
r 12,14,17
t 11,12,29,-72
Ar 11,29,-16
h 12,29,88
.L1m:
L 9,32
Q .L1n
A8 14,12,9
V 15,11,14
Ce 14,11
P 15,8
AD 15,13,9
B 9,8
r 8,14,10
C5
b .L1m
.L1n:
Ar 11,29,-40
m 9,10
X 13
N 8,136
C 8,104
h 12,29,88
.L1o:
L 9,32
Q .L1p
A8 14,12,9
k 16,8,9
B 9,8
z 17,16,8
V 15,11,14
P 10,17
Ce 14,11
Ba 13,13
f 15,10
str x15,[x16,#8]
r 10,13,14
X 13
b .L1o
.L1p:
E 8,136
orr x8,x8,x10
G 8,.L1j
A1 8,-1
A1 9,-1
A1 10,-1
A1 11,-1
b .L1k
.L1j:
J 8,9,104
J 10,11,120
.L1k:
E 12,8
B0 320
J 22,21,304
J 24,23,288
B2 8,9,12
t 10,11,12,16
J 26,25,272
J 28,27,256
J 29,30,240
AK 336
T
.L35:
svp_vec_addsub:
AI
.L1q:
L 8,4
Q .L1t
X 9
.L1r:
L 9,24
Q .L1s
A8 10,2,9
A8 11,1,9
a 3,0
cneg x10,x10,ne
C1 10,11
AD 10,0,9
B 9,8
b .L1r
.L1s:
Z 8
AS 0,24,1
B 2,24
b .L1q
.L1t:
T
.L36:
svp_score_gt:
and x8,x2,#0xffff
and x9,x1,#0xffff
H 10,3
Ct 8,0,5
Ct 9,0,5
.L1u:
Cw 11,8,10,3
Cw 12,9,10,3
M 11,12
U .L1v
B8 10,1
cmn w10,#1
Q .Lx
b .L1u
.L1v:
d .Lx
H 0,1
T
.Lx:
n 10,13,9
n 11,12,8
O 14,9,9,16
M 11,10
O 10,8,8,16
CF 12,13,0
CF 10,14,0
CF 8,9,0
and w8,w1,#0xffff
and w9,w2,#0xffff
ccmp w9,w8,#2,eq
cset w0,lo
T
.L37:
svp_heap_sift_down:
gO
R 23,zr
y 29
I 22,21,48
A 21,0
Az 64
R 19,2
A 20,1
N 25,16
.L1w:
sxtw x22,w23
H 25,1
R 24,23
bfi x25,x22,#1,#63
AV 25,19
b.ge .L1x
ldrh w2,[x20,x22,lsl #1]
ldrh w1,[x20,x25,lsl #1]
A 0,21
EF
a 0,0
B9 w24,w23,w25
.L1x:
sbfiz x8,x23,#1,#32
add w25,w8,#2
AV 25,19
b.ge .L1y
ldrh w2,[x20,w24,sxtw #1]
ldrh w1,[x20,w25,sxtw #1]
A 0,21
EF
a 0,0
B9 w24,w24,w25
.L1y:
AV 24,23
Q .L1z
ldrh w8,[x20,w24,sxtw #1]
ldrh w9,[x20,x22,lsl #1]
R 23,24
strh w8,[x20,x22,lsl #1]
strh w9,[x20,w24,sxtw #1]
b .L1w
.L1z:
B0 64
E 25,16
Ew
C8 29,30,80
.L38:
i320_shr_i64:
a 1,0
b.le .L1A
a 1,319
b.ls .L1B
AI
b .Lg
.L1A:
g 8,0
b .Lg
.L1B:
lsr w10,w1,#6
ands w9,w1,#0x3f
Cw 8,0,10,3
Q .Lg
Ay 8,9
a 1,255
b.hi .L1C
AX 10,1
Cw 10,0,10,3
b .L1D
.L1C:
z 10,0,32
AU 10,10,63
.L1D:
neg w9,w9
lsl x9,x10,x9
CU 8,9
.Lg:
A 0,8
T
.L39:
sf_norm_i128:
orr x8,x0,x1
G 8,.L1E
eor x8,x0,x1,asr #63
AU 9,1,63
eor x10,x1,x1,asr #63
subs x8,x8,x1,asr #63
C3 9,10,9
H 10,63
clz x11,x9
clz x12,x8
eor w11,w11,#0x7f
A2 10,10,12
H 12,53
B9 w10,w10,w11
A2 11,12,10
v 12,9,1
subs w13,w10,#53
lsl x11,x8,x11
mvn w14,w13
CR 12,14
Cr 11,8
Ay 8,13
subs w13,w10,#117
Ay 9,13
CU 8,12
Ag 8,8,9,lo
a 10,54
Af 9,2,10
Ag 8,11,8,lt
l 1
sub w1,w9,#53
cneg x0,x8,lt
T
.L1E:
H 1,48576
X 0
En
.L3a:
sf_add:
G 0,.Ly
A 8,1
G 2,.L1F
R 1,3
AV 8,3
b.ge .L1G
R 11,8
D 9,2,10,0
b .L1H
.L1F:
AH 0,8
b .Ly
.L1G:
R 11,1
R 1,8
D 9,0,10,2
AH 0,8
.L1H:
A2 8,1,11
a 8,56
b.le .L1I
.Ly:
A0 2,3
T
.L1I:
neg x11,x10
Ae
Ay 11,8
lsr x8,x10,x8
csneg x8,x8,x11,ge
k 0,8,9
b sf_norm_i64
.L3b:
sf_round_shifted:
AI
str wzr,[x2]
G 0,.La
cmn w1,#54
b.lt .La
Aw
AF 8,0
cmn w1,#54
U .L1K
A1 10,1
Aw
A1 9,-1
E6 10,32,48
cneg x9,x9,ge
M 8,10
csel x8,xzr,x9,lo
b .La
.L1K:
a 1,1
b.lt .L1L
a 1,256
H 8,256
csel w8,w1,w8,lo
str w8,[x2]
A 8,0
b .La
.L1L:
cbz w1,.L1M
mvn w9,w1
H 10,1
lsl x9,x10,x9
neg w10,w1
C1 8,9
Ay 8,10
.L1M:
Aw
E4 8
.La:
A 0,8
T
.L3d:
sf_norm_i64:
G 0,.L1N
Aw
H 12,10
AF 8,0
clz x9,x8
p 10,8,53
sub w11,w9,#10
A2 9,12,9
p 12,8,54
lsl x13,x8,x11
Ae
A2 10,1,11
lsr x11,x8,x9
csel w10,w1,w10,ne
Af 9,9,1
Ag 8,8,13,ne
l 12
CZ 8,8,11
B9 w1,w10,w9
Aw
cneg x0,x8,lt
T
.L1N:
H 1,48576
En
.L3e:
i320_addmul_i64:
L 2,1
b.lt .L1P
m 8,9
.L1O:
C5
L 8,40
Q .Lz
A8 11,1,8
A8 13,0,8
V 12,11,2
P 9,13
Ba 10,10
AG 11,11,2
f 12,9
AD 12,0,8
B 8,8
r 9,10,11
b .L1O
.L1P:
m 8,11
m 9,12
neg x10,x2
.L1Q:
L 8,40
Q .Lz
A8 13,1,8
A8 15,0,8
CA 14,13,10
P 14,9
r 9,13,12
Ax 12,15,14
Ax 11,12,11
AD 11,0,8
B 8,8
cset w12,lo
M 15,14
cinc x11,x12,lo
X 12
b .L1Q
.Lz:
T
.L3f:
signed_mul_lo_carry:
negs x8,x4
ngc x9,x5
a 7,0
Cr 9,5
Cr 8,4
l 9
E4 8
CA 10,8,6
cneg x11,x10,lt
Ae
csetm x10,ne
Ax 12,10,8
sbc x10,x10,xzr
l 9
Ag 8,12,8,lt
l 1
and x9,x10,x9,asr #63
cneg x12,x0,lt
CA 13,12,2
l 13
csetm x14,ne
Ax 15,14,12
sbc x14,x14,xzr
l 1
E4 13
and x14,x14,x1,asr #63
Ag 12,15,12,lt
cmn x13,x11
adcs x10,x12,xzr
Ba 11,14
x 0,10,8
r 1,11,9
T
.L3g:
.align 4
.globl ecm_mul6_init_asm
ecm_mul6_init_asm:
FY
j .L5U
.L5T:
C4
Zh
S 8,7,19,9
x 16,25,8
FW
x 25,26,9
Cg
A3 15,16,0,16
CB .L5T
.L5U:
G 3,.L5S
B5 6
Zh
w 15,0,8
.L5S:
t 25,26,0,0
t 27,28,0,16
t 29,30,0,32
Er
.align 4
.globl ecm_addmul6_asm
ecm_addmul6_asm:
FY
j .L5R
.L5Q:
C4
Fa
CB .L5Q
.L5R:
G 3,.L5P
B5 6
g 15,0
Ee
Cg
w 15,0,8
.L5P:
O 8,9,0,0
Fc
t 8,9,0,0
gM
AA 0
Er
.align 4
.globl ecm_mul4_init_asm
ecm_mul4_init_asm:
Fd
L 3,2
j .L65
.L64:
C4
gn
x 23,24,9
E7
S 8,7,19,9
x 28,23,8
Fn
A3 27,28,0,16
x 23,24,9
E7
CB .L64
.L65:
G 3,.L63
B5 6
gn
w 27,0,8
x 23,24,9
E7
.L63:
t 23,24,0,0
t 25,26,0,16
EG
.align 4
.globl ecm_addmul4_asm
ecm_addmul4_asm:
Fd
L 3,2
j .L0j
.L0i:
C4
n 27,28,0
CN 6,19,23
EY
f 27,23
F6
CN 7,19,23
Fn
f 28,23
A3 27,28,0,16
F6
CB .L0i
.L0j:
G 3,.L0h
B5 6
g 27,0
CN 6,19,23
EY
f 27,23
w 27,0,8
F6
.L0h:
O 8,9,0,0
O 10,11,0,16
P 8,23
F 9,24
F 10,25
F 11,26
t 8,9,0,0
t 10,11,0,16
AA 0
EG
.align 4
.globl ecm_addmul2_asm
ecm_addmul2_asm:
O 4,5,2,0
m 12,13
L 3,2
j .L0d
.L0c:
C4
n 14,15,0
Z0
Em
S 8,7,4,9
P 12,8
o 8,7,5,11,13
Y 11
f 15,12
A3 14,15,0,16
Em
CB .L0c
.L0d:
G 3,.L0b
B5 6
g 14,0
Z0
w 14,0,8
Em
.L0b:
O 8,9,0,0
P 8,12
F 9,13
t 8,9,0,0
AA 0
T
.align 4
.globl ecm_addmul1_asm
ecm_addmul1_asm:
m 4,5
L 3,2
j .L0a
.L09:
C4
n 8,9,0
S 10,6,2,11
S 12,7,2,13
P 10,4
F 12,11
r 4,13,zr
adds xzr,x5,#-1
F 8,10
F 9,12
AA 5
A3 8,9,0,16
CB .L09
.L0a:
G 3,.L08
B5 6
g 8,0
S 10,6,2,11
P 10,4
r 4,11,zr
adds xzr,x5,#-1
F 8,10
AA 5
w 8,0,8
.L08:
g 8,0
P 4,5
AA 6
P 8,4
Ak 8,0
r 0,6,zr
T
.align 4
.globl ecm_add_n_asm
ecm_add_n_asm:
EZ
p 4,3,1
G 4,.L0m
.L0l:
Cy
Cf
A3 6,7,0,16
i 4,1
c 4,.L0l
.L0m:
B3 3,.L0k
g 6,1
g 8,2
F 6,8
Ak 6,0
.L0k:
AA 0
T
.align 4
.globl ecm_add_ip_asm
ecm_add_ip_asm:
EZ
p 4,2,1
G 4,.L0g
.L0f:
n 6,7,0
A9 8,9,1,16
Cf
A3 6,7,0,16
i 4,1
c 4,.L0f
.L0g:
B3 2,.L0e
g 6,0
g 8,1
F 6,8
Ak 6,0
.L0e:
AA 0
T
.align 4
.globl ecm_sub_ip_asm
ecm_sub_ip_asm:
Ea
p 4,2,1
G 4,.L6q
.L6p:
n 6,7,0
A9 8,9,1,16
Ec
i 4,1
c 4,.L6p
.L6q:
B3 2,.L6o
g 6,0
g 8,1
C3 6,6,8
Ak 6,0
.L6o:
cset x0,lo
T
.align 4
.globl ecm_csub_n_asm
ecm_csub_n_asm:
D 5,0,10,1
A 11,4
Ea
p 12,4,1
G 12,.L3s
.L3r:
Cy
Ec
i 12,1
c 12,.L3r
.L3s:
B3 4,.L3o
FN
.L3o:
sbcs xzr,x3,xzr
d .LF
p 12,11,1
G 12,.L3q
.L3p:
A9 6,7,10,16
Cx
i 12,1
c 12,.L3p
.L3q:
B3 11,.LF
g 6,10
Ak 6,5
.LF:
T
.align 4
trim_len:
h 8,0,8
G 1,.L03
.L7k:
W 9,8,1
c 9,.L03
i 1,1
c 1,.L7k
.L03:
A 0,1
T
.L7Q:
strip_tz_limbs:
Am 29,30,-32
Az 16
A 19,1
g 1,1
m 8,9
y 29
.L7l:
M 1,9
Q .L7m
W 10,0,9
c 10,.L7n
Z 9
i 8,64
b .L7l
.L7m:
m 0,20
b .L7o
.L7n:
rbit x9,x10
Cd 9
Ax 20,9,8
Q .L7p
A 2,20
bl rshift_limbs
.L7o:
Ak 0,19
.L7p:
AN
B0 16
C8 29,30,32
.L7R:
top64_at:
h 9,2,64
A 8,0
p 10,9,6
and w9,w2,#0x3f
M 10,1
d .L7r
W 0,8,10
cbnz w9,.L7s
.L7q:
T
.L7r:
X 0
cbz w9,.L7q
.L7s:
Z 10
M 10,1
d .L7t
Ck 8,10,3
b .L7u
.L7t:
AI
.L7u:
neg w9,w9
lsr x10,x0,x2
CR 8,9
orr x0,x8,x10
T
.L7S:
cmp_limbs:
M 1,3
U .L7w
h 8,0,8
h 9,2,8
.L7v:
G 1,.L7x
W 10,8,1
W 11,9,1
i 1,1
M 10,11
Q .L7v
.L7w:
H 8,1
cneg w0,w8,ls
T
.L7x:
Ac
T
.L7T:
sub_limbs_inplace:
m 8,9
.L7y:
M 3,8
Q .L7z
W 10,2,8
W 11,0,8
f 9,10
cset w10,hs
Ax 9,11,9
s 9,0,8,3
ngcs xzr,x10
Z 8
cset w9,lo
b .L7y
.L7z:
l 9
cset w8,ne
tbz w8,#0,.L04
.L7A:
M 3,1
d .L04
W 8,0,3
l 8
h 9,8,1
s 9,0,3,3
B4 8
Z 3
tbnz w8,#0,.L7A
.L04:
b trim_len
.L7U:
lincomb_shr_abs:
A5 288
AU 11,5,63
AU 12,4,63
m 8,9
C5
C 13,8
N 30,272
.L7B:
M 3,8
Q .L7C
W 14,1,8
W 17,2,8
AG 15,14,4
V 16,14,4
B6 14,14,12,15
AG 15,17,5
f 9,16
V 7,17,5
u 10,14
AP 15,17,11
x 14,9,7
AY 14,13,8
r 9,10,15
AU 10,9,63
b .L7B
.L7C:
C 8,8
s 9,8,3,3
tbnz x10,#63,.L7F
.L05:
H 10,64
X 9
R 11,6
A2 10,10,6
.L7D:
M 3,9
Q .L7E
e 12,8,9,3
K 14,9,1
n 13,12,12
Ay 13,11
CR 12,10
orr x12,x12,x13
s 12,0,9,3
A 9,14
b .L7D
.L7E:
E 30,272
A 1,3
AK 288
b trim_len
.L7F:
K 9,3,1
C 10,8
H 11,1
G 9,.L05
.L7G:
g 12,10
i 9,1
mvn x12,x12
f 12,11
cset w11,hs
w 12,10,8
c 9,.L7G
b .L05
.L7V:
rshift_limbs:
cmp x1,x2,lsr #6
b.ls .L06
p 9,2,6
and w10,w2,#0x3f
sub x8,x1,x9
cbz w10,.L7J
e 12,0,9,3
H 11,64
and x9,x2,#0x3f
A2 10,11,10
A 13,0
K 11,12,8
H 12,1
.L7L:
M 12,8
d .L7N
O 14,15,11,-8
B 11,8
Z 12
Ay 14,9
CR 15,10
CU 14,15
w 14,13,8
b .L7L
.L06:
G 1,.L7M
w zr,0,8
i 1,1
b .L06
.L7M:
X 0
T
.L7N:
e 10,0,1,3
Ar 10,10,-8
lsr x9,x10,x9
e 10,0,8,3
stur x9,[x10,#-8]
.L07:
A 9,8
.L7H:
M 9,1
d .L7I
AY zr,0,9
b .L7H
.L7I:
A 1,8
b trim_len
.L7J:
D 10,0,11,8
G 11,.L07
.L7K:
W 12,10,9
i 11,1
w 12,10,8
c 11,.L7K
b .L07
.L7W:
.align 4
.globl ecm_sqr_dbl_diag_asm
ecm_sqr_dbl_diag_asm:
G 2,.L6m
m 3,4
.L6n:
B5 5
n 6,7,0
V 8,5,5
AG 9,5,5
v 10,6,1
orr x10,x10,x3
extr x11,x7,x6,#63
p 3,7,63
adds xzr,x4,#-1
AL 6,10,8
AL 7,11,9
AA 4
A3 6,7,0,16
AR 2,1
U .L6n
.L6m:
T
.align 4
.globl ecm_sqr_tri6_asm
ecm_sqr_tri6_asm:
Am 19,20,-80
Cz
O 2,3,1,0
O 4,5,1,16
O 6,7,1,32
S 19,2,3,8
S 20,2,4,9
S 21,2,5,10
S 22,2,6,11
S 23,2,7,24
P 20,8
F 21,9
F 22,10
F 23,11
Y 24
S 8,3,4,12
S 9,3,5,13
S 10,3,6,14
S 11,3,7,25
P 21,8
F 22,9
F 23,10
F 24,11
Y 25
P 22,12
F 23,13
F 24,14
Y 25
S 8,4,5,12
S 9,4,6,13
S 10,4,7,26
P 23,8
F 24,9
F 25,10
Y 26
P 24,12
F 25,13
Y 26
S 8,5,6,12
S 9,5,7,27
P 25,8
F 26,9
Y 27
P 26,12
Y 27
S 8,6,7,28
P 27,8
Y 28
O 8,9,0,8
O 10,11,0,24
O 12,13,0,40
O 14,15,0,56
O 16,17,0,72
P 8,19
F 9,20
F 10,21
F 11,22
F 12,23
F 13,24
F 14,25
F 15,26
F 16,27
F 17,28
t 8,9,0,8
t 10,11,0,24
t 12,13,0,40
t 14,15,0,56
t 16,17,0,72
AA 0
EG
.align 4
.globl ecm_sqr_tri4_asm
ecm_sqr_tri4_asm:
n 2,3,1
O 4,5,1,16
S 6,2,3,12
S 7,2,4,13
S 8,2,5,9
P 7,12
F 8,13
adc x9,x9,xzr
S 12,3,4,13
S 14,3,5,10
P 8,12
F 9,14
Y 10
P 9,13
Y 10
S 12,4,5,11
P 10,12
Y 11
O 12,13,0,8
O 14,15,0,24
O 16,17,0,40
P 12,6
F 13,7
F 14,8
F 15,9
F 16,10
F 17,11
AA 2
t 12,13,0,8
t 14,15,0,24
t 16,17,0,40
A 0,2
T
.align 4
.globl ecm_redc_step4_asm
ecm_redc_step4_asm:
Am 19,20,-80
Cz
n 23,24,0
O 25,26,0,16
n 5,6,1
O 7,8,1,16
V 19,23,2
S 13,19,5,14
x zr,23,13
AO 13,19,6,15,24,7,16,25
o 13,19,8,17,26
r 27,17,zr
P 24,14
F 25,15
F 26,16
F 27,zr
adc x28,xzr,xzr
V 20,24,2
S 13,20,5,14
x zr,24,13
AO 13,20,6,15,25,7,16,26
F 27,16
Y 28
P 25,14
F 26,15
F 27,zr
Y 28
V 21,25,2
S 13,21,5,14
x zr,25,13
o 13,21,6,15,26
F 27,15
Y 28
P 26,14
F 27,zr
Y 28
V 22,26,2
S 13,22,5,14
x zr,26,13
F 27,14
Y 28
D 23,27,24,28
m 25,26
S 13,6,22,14
P 23,13
F 24,14
Y 25
S 13,7,21,14
P 23,13
o 13,7,22,15,24
F 25,15
Y 26
P 24,14
F 25,zr
Y 26
S 13,8,20,14
P 23,13
AO 13,8,21,15,24,22,16,25
r 26,26,16
P 24,14
F 25,15
Y 26
AS 0,32,1
AR 3,4
Q .LT
L 3,2
j .L6j
.L6i:
C4
n 15,16,0
S 8,6,19,9
FX
CN 7,19,23
AO 8,7,20,10,24,21,11,25
o 8,7,22,12,26
Y 12
f 16,23
gL
r 26,12,zr
A3 15,16,0,16
CB .L6i
.L6j:
G 3,.LT
g 6,1
g 15,0
S 8,6,19,9
FX
w 15,0,8
.LT:
n 13,14,0
O 15,16,0,16
P 13,23
F 14,24
F 15,25
F 16,26
AA 2
B2 13,14,0
t 15,16,0,16
A 0,2
EG
.align 4
.globl ecm_redc_step6_asm
ecm_redc_step6_asm:
Am 19,20,-96
Cz
I 29,30,80
n 25,26,0
O 27,28,0,16
O 29,30,0,32
n 4,5,1
O 6,7,1,16
E0 19,25
AO 8,19,5,10,26,6,11,27
o 8,19,7,12,28
O 14,15,1,32
AO 8,19,14,13,29,15,16,30
Y 16
Eu
F 29,12
F 30,13
F 16,zr
adc x17,xzr,xzr
E0 20,26
AO 8,20,5,10,27,6,11,28
AO 8,20,7,12,29,14,13,30
F 16,13
Y 17
P 27,9
F 28,10
F 29,11
F 30,12
EK
E0 21,27
AO 8,21,5,10,28,6,11,29
o 8,21,7,12,30
F 16,12
Y 17
P 28,9
F 29,10
F 30,11
EK
E0 22,28
AO 8,22,5,10,29,6,11,30
F 16,11
Y 17
P 29,9
F 30,10
EK
E0 23,29
o 8,23,5,10,30
F 16,10
Y 17
P 30,9
EK
V 24,30,2
S 8,24,4,9
x zr,30,8
F 16,9
Y 17
D 25,16,26,17
m 27,28
m 29,30
S 8,5,24,9
P 25,8
F 26,9
Y 27
CN 6,23,25
o 8,6,24,10,26
F 27,10
Y 28
P 26,9
F 27,zr
Y 28
CN 7,22,25
AO 8,7,23,10,26,24,11,27
F 28,11
Y 29
P 26,9
F 27,10
F 28,zr
Y 29
CN 14,21,25
AO 8,14,22,10,26,23,11,27
o 8,14,24,12,28
F 29,12
Y 30
Eu
F 29,zr
Y 30
CN 15,20,25
AO 8,15,21,10,26,22,11,27
AO 8,15,23,12,28,24,13,29
r 30,30,13
Eu
F 29,12
Y 30
AS 0,48,1
AR 3,6
Q .LU
L 3,2
j .L6l
.L6k:
C4
Fa
CB .L6k
.L6l:
G 3,.LU
g 6,1
g 15,0
Ee
Cg
w 15,0,8
.LU:
n 8,9,0
Fc
AA 2
B2 8,9,0
gM
A 0,2
Er
.align 4
.globl ecm_mod_add_w18_asm
ecm_mod_add_w18_asm:
G 4,.LQ
L 4,32
b.hi .LQ
A5 256
A 14,0
y 5
X 16
A1 17,1
p 15,4,2
G 15,.L62
.L60:
gK
L 16,1
Cf
F 10,12
F 11,13
AA 16
Cx
A3 10,11,5,16
A9 8,9,3,16
A9 12,13,3,16
L 17,1
Zn
AA 17
gI
c 15,.L60
.L62:
tbz x4,#1,.L61
Cy
L 16,1
Cf
AA 16
Cx
A9 8,9,3,16
L 17,1
Ed
AA 17
A3 6,7,0,16
.L61:
B3 4,.L5V
g 6,1
g 8,2
L 16,1
F 6,8
AA 16
Ak 6,5
g 8,3
L 17,1
C3 6,6,8
AA 17
Ak 6,0
.L5V:
orr x16,x16,x17
c 16,.LR
y 5
p 15,4,3
G 15,.L5Y
.L5Z:
A9 6,7,5,16
A9 8,9,5,16
A9 10,11,5,16
A9 12,13,5,16
go
A3 10,11,14,16
A3 12,13,14,16
i 15,1
c 15,.L5Z
.L5Y:
tbz x4,#2,.L5X
A9 6,7,5,16
A9 8,9,5,16
go
.L5X:
tbz x4,#1,.L5W
A9 6,7,5,16
A3 6,7,14,16
.L5W:
B3 4,.LR
g 6,5
Ak 6,14
.LR:
AK 256
.LQ:
T
.align 4
.globl ecm_mod_sub_w18_asm
ecm_mod_sub_w18_asm:
G 4,.Lm
A 5,0
Ea
p 15,4,2
G 15,.L6c
.L6a:
gK
Zn
gI
c 15,.L6a
.L6c:
tbz x4,#1,.L6b
Cy
Ec
.L6b:
B3 4,.L69
FN
.L69:
d .Lm
EZ
p 15,4,2
G 15,.L68
.L66:
FR
O 10,11,5,16
A9 12,13,3,16
Cf
F 10,12
F 11,13
Cx
A3 10,11,5,16
i 15,1
c 15,.L66
.L68:
tbz x4,#1,.L67
FR
Cf
Cx
.L67:
B3 4,.Lm
g 6,5
g 8,3
F 6,8
Ak 6,5
.Lm:
T
.globl ecm_mont_mul_w15
ecm_mont_mul_w15:
E2
G 8,.L3t
Fk
A 22,2
A 2,1
G 1,.L5
A 20,4
G 4,.L5
AT
G 22,.L5
h 9,5,33
A 19,5
cmn x9,#31
j .L5
g 9,22
tbz w9,#0,.L5
CH 9,3
A 21,3
cmn x9,#1
U .L5
y 0
D 1,8,3,19
bl mul_karat_w15
Fg
.L5:
Fe
.L3t:
T
.L5x:
chk_dom15:
E2
G 8,.LJ
h 9,2,33
cmn x9,#31
j .LJ
g 8,8
V 9,8,1
cmn x9,#1
H 9,-1
csetm w10,ne
tst w8,#0x1
B9 w0,w9,w10
.LJ:
T
.L5y:
mul_karat_w15:
C2
A5 528
D 21,3,27,2
A 28,1
L 3,23
A 19,0
b.hi .L4n
A0 19,28
AH 27,21
AK 528
FM
b mul_base_w15
.L4n:
p 20,21,1
CK 19,28,27
sub x24,x21,x21,lsr #1
A 3,20
FA
and x23,x21,#0xfffffffffffffffe
e 25,28,20,3
e 26,27,20,3
e 22,19,23,3
D 3,24,1,25
D 2,26,0,22
FA
h 0,29,136
AE 28,25
gN
A 25,0
C 0,264
AE 27,26
gN
cmp x24,x21,lsr #1
A 26,0
b.ls .L4o
W 8,28,23
l 25
W 9,27,23
h 10,29,136
AW 8,25
AW 9,26
s 8,10,20,3
ccmp x8,#0,#0,ne
C 8,264
B4 25
l 26
s 9,8,20,3
ccmp x9,#0,#0,ne
B4 26
.L4o:
y 0
h 1,29,136
C 2,264
A 3,24
y 27
FA
G 25,.L4l
e 0,27,24,3
C 1,264
A 2,24
F9
A 27,0
G 26,.LK
.L4p:
y 8
h 1,29,136
A 2,24
e 0,8,24,3
F9
C1 27,0
.LK:
l 26
v 8,24,4
y 0
ccmp x25,#0,#4,ne
y 25
AE 19,23
gx 24
cinc x9,x27,ne
AD 9,25,8
bl ecm_sub_ip_asm
G 0,.Lj
M 23,24
b.hi .Lj
y 8
.L4j:
W 9,8,23
h 10,9,1
s 10,8,23,3
c 9,.Lj
M 23,24
Z 23
j .L4j
.Lj:
y 0
AE 22,24
bl ecm_sub_ip_asm
orr x8,x24,#0x1
v 22,21,1
W 9,25,24
AW 8,20
y 1
sub x10,x22,x20
ER 21
e 8,19,20,3
csinc x21,x10,x24,hi
ET 9,0
s 9,25,24,3
D 0,8,2,21
F9
c 0,.L4m
.L4k:
CG 528
.L4l:
X 27
c 26,.L4p
b .LK
.L4m:
k 1,21,20
D 0,19,2,22
AM .L4k
.L5H:
redc_fused_w15:
A5 144
I 26,25,80
A 25,1
L 4,8
I 24,23,96
A 23,2
Az 128
D 19,3,20,0
I 29,30,48
C 29,48
I 28,27,64
I 22,21,112
U .L4z
CK 20,25,23
H 3,8
Ez
c 0,.L4F
.L4u:
K 0,20,32
AE 25,23
H 3,8
Ez
A 3,0
K 1,20,64
D 0,19,2,25
B0 128
J 22,21,112
H 4,8
Fp
b ecm_csub_n_asm
.L4z:
v 26,4,1
e 8,20,4,3
A 21,4
L 4,6
A 28,20
I 8,19,8
j .L4q
m 24,27
K 9,21,6
K 22,21,7
K 20,8,48
N 9,24
.L4G:
e 0,28,27,3
AE 25,23
A 3,21
bl ecm_redc_step6_asm
G 0,.LL
E 8,24
A 9,22
AW 8,27
M 8,26
A 8,20
d .LL
.L4H:
E8
j .L4I
EN
j .L4H
.L4I:
Ae
B4 0
.LL:
K 8,27,11
K 19,27,6
C1 24,0
M 8,21
B 22,6
B 20,48
A7 27
j .L4G
b .L4r
.L4q:
m 19,24
.L4r:
K 8,19,3
M 8,21
d .L4v
e 0,28,19,3
AE 25,23
A 3,21
Ez
G 0,.LM
k 8,21,19
B 8,4
M 8,26
d .LM
k 8,19,21
e 10,28,8,3
K 9,8,5
K 8,10,32
.L4s:
E8
j .L4t
EN
j .L4s
.L4t:
Ae
B4 0
.LM:
C1 24,0
B 19,4
.L4v:
K 8,19,1
M 8,21
d .L4y
e 0,28,19,3
n 11,12,25
FC 8,28,8,3
h 2,29,16
A 1,25
g 9,0
A 3,21
V 10,9,23
AG 13,11,10
CH 11,10
AP 8,12,10
cmn x11,x9
r 8,8,13
CH 8,23
t 10,8,29,-16
EE
G 0,.LN
k 8,21,19
B 8,2
M 8,26
d .LN
k 8,19,21
e 10,28,8,3
K 9,8,3
K 8,10,16
.L4w:
E8
j .L4x
EN
j .L4w
.L4x:
Ae
B4 0
.LN:
C1 24,0
B 19,2
.L4y:
M 19,21
d .L4D
e 0,28,19,3
D 1,25,3,21
g 8,0
V 2,8,23
C9
k 8,19,21
J 1,11,8
K 9,8,1
Aw
ccmp x9,x26,#2,ne
d .L4C
e 10,28,8,3
K 9,8,2
K 8,10,8
.L_:
E8
j .L4B
EN
j .L_
.L4B:
Ae
B4 0
.L4C:
C1 24,0
b .L4E
.L4D:
J 1,11,8
.L4E:
D 0,11,2,25
D 3,24,4,21
bl ecm_csub_n_asm
B0 128
J 22,21,112
Fp
T
.L4F:
AN
H 1,12
H 2,16
AM .L4u
.L5I:
.globl ecm_mont_sqr_w15
ecm_mont_sqr_w15:
E2
G 8,.L4J
Fk
A 20,3
G 3,.L8
A 22,1
AT
G 1,.L8
h 9,4,33
A 19,4
cmn x9,#31
j .L8
g 9,22
tbz w9,#0,.L8
CH 9,2
A 21,2
cmn x9,#1
U .L8
y 0
AE 8,19
bl sqr_base_w15
Fg
.L8:
Fe
.L4J:
T
.L5J:
sqr_base_w15:
A5 112
I 26,25,48
A 25,1
subs x26,x2,#8
Az 96
A 20,0
I 29,30,16
C 29,16
I 28,27,32
I 24,23,64
I 22,21,80
U .L53
K 0,20,32
K 1,25,32
A 2,25
H 3,4
stp xzr,xzr,[x20]
stp xzr,xzr,[x20,#16]
bl ecm_mul4_init_asm
A0 20,25
stp xzr,xzr,[x20,#96]
stp xzr,xzr,[x20,#112]
E9 .L5d
.L4Q:
K 0,20,64
K 1,25,32
E9 .L5e
.L4W:
H 21,8
b .L2
.L53:
v 19,2,1
A 21,2
L 2,7
j .L4M
AI
.L5h:
AD zr,20,8
B 8,8
L 8,48
U .L5h
h 23,21,6
K 0,20,48
K 1,25,48
AH 25,23
bl ecm_mul6_init_asm
K 8,21,6
ER 21
d .L4K
e 8,20,21,3
B 8,48
.L5k:
AR 23,1
w zr,8,8
U .L5k
.L4K:
A0 20,25
F4
str x19,[sp]
c 0,.L5f
.L4L:
H 19,6
b .LO
.L4M:
L 21,5
j .L4P
AI
.L4N:
AY zr,20,8
M 19,8
U .L4N
A0 20,25
E9 .L5g
.L4O:
L 21,5
U .L4S
z 2,25,32
K 0,20,32
A 1,25
H 3,4
C9
G 0,.L2
AN
H 1,9
H 2,10
b .L56
.L4P:
str x19,[sp]
G 21,.L4U
A 8,20
.L4R:
AR 19,1
w zr,8,8
U .L4R
b .LO
.L4S:
K 0,20,32
K 2,25,32
A 1,25
H 3,4
EE
c 0,.L5j
.L4T:
O 8,9,25,32
FG
O 9,11,20,72
f 9,10
z 10,20,88
F 8,11
t 9,8,20,72
Ba 8,10
str x8,[x20,#88]
b .L2
.L4U:
X 19
.LO:
K 8,19,6
N 25,8
M 8,21
d .L52
e 8,20,19,4
e 23,25,19,3
v 28,19,1
sub x9,x21,x19
K 24,8,48
h 25,9,6
.L4V:
v 22,19,1
L 25,3
j .L4X
K 1,23,48
D 0,24,2,23
A 3,25
bl ecm_addmul6_asm
G 0,.Lk
k 8,22,25
K 1,8,12
b .LP
.L4X:
M 26,19
U .L4Y
K 2,23,48
A0 24,23
H 3,6
EE
G 0,.Lk
K 1,22,14
b .LP
.L4Y:
E 8,8
A0 24,23
H 3,6
Ap 8,19,3
z 2,8,48
C9
c 0,.L51
.Lk:
e 0,20,22,3
A 1,23
F4
c 0,.L50
.L4Z:
K 27,19,6
K 8,19,12
B 23,48
B 28,12
M 8,21
B 24,96
i 25,6
A 19,27
j .L4V
b .L54
.L50:
CC 2
K 1,22,11
AN
AM .L4Z
.L51:
K 1,28,13
.LP:
CC 2
AN
bl prop_c15_slow
A 22,28
b .Lk
.L52:
A7 27
.L54:
sub x22,x21,x27
L 22,6
U .L57
E 25,8
e 0,20,27,4
e 1,25,27,3
F4
G 0,.L2
v 8,27,1
K 1,8,11
.L55:
CC 2
AN
.L56:
AM .L2
.L57:
E 25,8
L 22,3
b.ls .L59
e 23,20,27,4
e 24,25,27,3
v 19,27,1
A0 23,24
E9 .L5i
.L58:
L 22,5
U .L2
z 2,24,32
K 0,23,32
A 1,24
H 3,4
C9
G 0,.L2
K 1,19,9
b .L55
.L59:
K 22,27,1
M 22,21
d .L2
e 8,25,27,3
e 9,20,27,4
mvn x19,x27
K 23,8,8
K 24,9,8
.L5a:
Ar 2,23,-8
k 3,21,19
A0 24,23
C9
c 0,.L5c
.L5b:
Z 22
B 23,8
B 24,16
M 21,22
i 19,1
U .L5a
b .L2
.L5c:
CC 2
k 1,21,22
AN
AM .L5b
.L2:
CK 20,25,21
B0 96
J 22,21,80
J 24,23,64
J 26,25,48
J 28,27,32
J 29,30,16
AK 112
b ecm_sqr_dbl_diag_asm
.L5d:
AN
H 1,7
H 2,16
AM .L4Q
.L5e:
AN
H 1,15
H 2,16
AM .L4W
.L5f:
AN
H 1,11
A7 2
AM .L4L
.L5g:
AN
H 1,7
A7 2
AM .L4O
.L5i:
CC 2
K 1,19,7
AN
AM .L58
.L5j:
AN
H 1,10
H 2,12
AM .L4T
.L5K:
.globl ecm_edwards_dbl_w15
ecm_edwards_dbl_w15:
G 0,.L5l
Am 29,30,-64
I 28,23,16
y 29
I 22,21,32
Az 48
A5 2048
D 20,2,21,0
Ca 22,1,0
A 1,2
A 2,3
R 23,4
A 19,3
E1 .L5m,-1
b .L5o
.L5l:
AT
T
.L5m:
h 3,29,256
A0 21,22
D 2,20,4,19
bl ecm_mont_sqr_w15
K 0,21,256
C 3,1536
Eg
K 0,21,512
C 3,1280
Eg
C 0,1280
C 1,1280
C 2,1280
C0 22
C6
y 0
K 2,21,256
D 1,21,3,22
A7 4
C6
y 0
C 3,1024
Eg
C 0,256
h 1,29,256
C 2,1536
C0 22
C6
C 0,1024
C 1,1024
C 2,256
C0 22
C7
AJ 512,1536
h 2,29,256
C0 22
C7
AJ 768,1280
C 2,512
C0 22
C7
AJ 1024,768
AH 22,20
D 4,21,5,19
AZ
AJ 512,256
K 4,21,256
F1
AJ 768,512
K 4,21,512
F1
cbz w23,.L5n
AJ 1024,256
K 4,21,768
F1
.L5n:
Ac
.L5o:
AK 2048
B0 48
J 22,21,32
J 28,23,16
C8 29,30,64
.L5L:
.globl ecm_edwards_madd_w15
ecm_edwards_madd_w15:
Am 29,30,-80
I 28,25,16
y 29
I 24,23,32
I 22,21,48
Az 64
A5 2560
A 22,0
AT
G 22,.Ll
A 24,1
G 1,.Ll
R 23,2
gF
E1 .L5p,-1
b .Ll
.L5p:
C 0,256
gJ
C7
y 0
gJ
C6
K 8,24,256
a 23,0
C 0,256
CZ 1,24,8
h 4,29,256
EC
CZ 25,8,24
AZ
y 0
C 4,2048
AE 25,21
D 3,20,5,19
AZ
K 0,22,768
K 1,24,512
C 4,1792
EC
AZ
C 0,1536
K 1,22,512
K 2,22,512
C0 21
C6
AJ 1280,2048
h 2,29,256
C0 21
C7
AJ 1024,1536
F0
cbz w23,.L5q
C6
AJ 768,1536
F0
C7
b .L5r
.L5q:
C7
AJ 768,1536
F0
C6
.L5r:
AJ 512,2048
h 2,29,256
C0 21
C6
AJ 1280,1024
AH 21,20
D 4,22,5,19
AZ
AJ 768,512
K 4,22,256
EC
AZ
AJ 1024,768
K 4,22,512
EC
AZ
Ac
.Ll:
AK 2560
B0 64
Ew
J 28,25,16
C8 29,30,80
.L5M:
.globl ecm_batch_inv_prefix_w15
ecm_batch_inv_prefix_w15:
gO
A 23,0
AT
I 26,25,16
y 29
I 22,21,48
Az 64
G 23,.Ld
A 22,1
G 1,.Ld
A 24,2
G 2,.Ld
gF
E1 .L5s,-1
b .Ld
.L5s:
CK 23,22,19
Cn
v 25,19,3
h 26,24,1
G 26,.L5u
.L5t:
AW 22,25
k 24,23,25
A0 23,22
AH 21,20
D 4,24,5,19
AZ
i 26,1
A 23,24
c 26,.L5t
.L5u:
Ac
.Ld:
B0 64
Ew
J 26,25,16
C8 29,30,80
.L5N:
copy_n15:
G 2,.L5w
.L5v:
ldr x8,[x1],#8
i 2,1
w 8,0,8
c 2,.L5v
.L5w:
T
.L5O:
.globl ecm_batch_inv_finish_w15
ecm_batch_inv_finish_w15:
C2
A5 528
E2
str x8,[sp]
G 8,.L6
A 25,1
G 1,.L6
A 23,2
G 2,.L6
A 24,3
G 3,.L6
A 26,4
G 4,.L6
CK 5,6,7
D 19,7,21,6
A 22,5
E1 .L3v,-1
b .L6
.L3v:
h 8,26,2
i 26,1
neg x27,x19,lsl #3
Aa 8,19
v 20,19,3
V 9,19,26
Ap 25,8,3
v 28,9,3
.L3w:
C 0,264
AE 24,19
Cn
G 26,.L3u
CC 8
C 0,264
AE 25,22
D 3,21,5,19
k 4,8,28
AZ
C 0,264
k 1,23,28
C 4,8
AH 22,21
A7 5
C 24,8
AZ
AW 25,27
i 26,1
ET 28,20
b .L3w
.L3u:
CC 0
C 1,264
A7 2
Cn
Ac
.L6:
CG 528
.L5z:
.globl ecm_s2_mod_primes_w16
ecm_s2_mod_primes_w16:
A5 176
I 29,30,80
C 29,80
E2
I 28,27,96
I 26,25,112
I 24,23,128
I 22,21,144
Az 160
I 7,5,24
N 6,40
stur x4,[x29,#-32]
t 8,1,29,-16
G 8,.L4
G 3,.L4
Ar 8,29,-32
G 8,.L4
E 8,32
G 8,.L4
E 8,24
G 8,.L4
h 8,2,33
A 25,2
cmn x8,#31
j .L4
E 8,40
i 8,129
cmn x8,#128
j .L4
Ar 8,29,-16
v 21,25,3
C5
h 19,25,1
i 8,16
I 8,3,8
.L3B:
E 8,40
M 10,8
Q .LG
W 27,3,10
A1 8,-288230376151711745
A1 9,-2
E6 9,3071,48
C1 8,27
M 8,9
b.hi .LG
Ar 8,29,-8
Ar 9,29,-32
X 23
E 22,8
stur x10,[x29,#-24]
Aa 8,10
W 28,9,10
E 9,32
W 24,9,10
E 9,24
e 20,9,8,3
.L3x:
Ar 8,29,-8
M 23,8
Q .L3A
V 8,23,25
Ar 9,29,-16
AE zr,27
A 3,28
Ct 8,9,3
W 0,8,19
EA
A 8,25
.L3y:
subs x26,x8,#1
Q .L3z
V 9,0,24
FC 8,22,8,3
AH 27,28
AG 10,0,24
x 0,9,8
Ba 1,10
EA
A 8,26
b .L3y
.L3z:
AY 0,20,23
AW 22,21
b .L3x
.L3A:
Ar 10,29,-24
E 3,16
Z 10
b .L3B
.LG:
E 8,40
M 10,8
csetm w0,lo
.L4:
B0 160
J 22,21,144
J 24,23,128
J 26,25,112
J 28,27,96
J 29,30,80
AK 176
T
.L5A:
barrett_u128_q60:
extr x8,x1,x0,#58
CA 9,8,3
B7 8,9,62
msub x8,x8,x2,x0
M 2,8
csel x9,xzr,x2,hi
ET 8,9
M 8,2
csel x9,xzr,x2,lo
sub x0,x8,x9
T
.L5B:
.globl ecm_s2_explicit_crt_modN_w16
ecm_s2_explicit_crt_modN_w16:
C2
A5 672
h 8,2,129
A 19,0
AT
cmn x8,#128
N 7,24
I 6,5,56
I 4,3,72
I 2,1,40
j .L1
G 19,.L1
E 8,80
G 8,.L1
E 8,72
G 8,.L1
E 8,64
G 8,.L1
E 8,56
G 8,.L1
E 8,24
G 8,.L1
z 8,29,120
N 8,32
G 8,.L1
O 20,28,29,104
z 21,29,96
CK 21,20,28
bl chk_dom15
cbnz w0,.L3D
A1 9,1
E 10,80
E 11,40
A1 8,-1152921504606846976
E6 9,62464,48
.L3C:
G 11,.L3E
ldr x12,[x10],#8
i 11,1
AW 12,8
M 12,9
d .L3C
.L3D:
AT
.L1:
CG 672
.L3E:
E 8,48
v 9,28,1
X 22
C 23,136
I 21,20,8
v 10,8,3
v 8,28,3
str x9,[sp]
I 8,10,104
K 8,28,1
N 8,120
.L3F:
E 8,48
M 22,8
Q .L3M
AI
.L3G:
M 9,8
Q .L3H
AY zr,23,8
b .L3G
.L3H:
I 22,19,88
J 20,24,56
J 22,26,72
X 25
E 27,40
A7 21
N zr,128
G 27,.L3K
.L3I:
g 19,26
g 0,21
A 23,28
g 28,22
M 0,19
j .L3J
AE zr,19
A 3,28
EA
.L3J:
ldr x9,[x24],#8
AH 19,28
S 8,9,0,1
A 0,8
EA
V 8,0,28
D 2,0,1,20
A 3,23
AG 9,0,28
C 0,136
A 28,23
CE 8,9,60
p 9,9,60
f 25,8
E 8,128
u 8,9
N 8,128
C9
C 23,136
E 10,120
i 27,1
W 8,23,28
AS 26,8,22
Ff
J 8,10,104
AW 21,10
AW 20,8
c 27,.L3I
.L3K:
A1 8,576460752303423488
E 9,128
f 8,25
Ba 9,9
extr x2,x9,x8,#60
G 2,.L3L
E 1,24
C 0,136
A 3,28
C9
E 10,120
W 8,23,28
Ff
.L3L:
E 22,88
E 9,32
C 0,136
J 1,2,8
A 4,28
V 8,22,28
e 3,9,8,3
bl redc_fused_w15
E 19,96
CC 9
Z 22
B 19,8
b .L3F
.L3M:
Ac
b .L1
.L5C:
.globl ecm_s2_diff_prod_ckpt_w16
ecm_s2_diff_prod_ckpt_w16:
C2
A5 576
A 22,0
AT
I 6,4,32
N 3,24
N 2,48
G 22,.L7
A 20,1
G 1,.L7
E 8,48
G 8,.L7
E 8,40
G 8,.L7
E 8,32
G 8,.L7
O 28,27,29,96
A 0,7
D 19,7,21,5
AE 28,27
E1 .L3Q,-1
b .L7
.L3Q:
CK 20,22,27
N 20,8
Cn
v 20,27,3
m 24,23
N 21,16
.LH:
M 23,21
Q .L3P
V 8,23,27
J 9,25,40
E 21,24
e 26,9,8,3
G 21,.L3O
.L3N:
C 0,312
AE 26,25
D 3,19,4,27
C7
C 1,312
C 4,56
D 0,22,2,19
D 3,28,5,27
AZ
C 1,56
D 0,22,2,27
Cn
i 21,1
AW 25,20
c 21,.L3N
.L3O:
E 8,32
Z 24
E 21,16
Z 23
M 24,8
CF 23,21,2
d .LH
E 0,8
AE 22,27
Cn
X 24
b .LH
.L3P:
Ac
.L7:
CG 576
.L5D:
.globl ecm_s2_diff_prod_w15
ecm_s2_diff_prod_w15:
A5 304
A 9,5
D 5,4,8,6
L 5,1
A 4,3
A 3,2
A 2,1
csinc x6,x5,xzr,hi
stp x8,x7,[sp]
C 1,16
A 7,9
I 29,30,272
N 28,288
C 29,272
bl ecm_s2_diff_prod_ckpt_w16
J 29,30,272
E 28,288
AK 304
T
.L5E:
mul_base_w15:
Am 29,30,-96
I 24,23,48
subs x23,x3,#6
y 29
I 22,21,64
D 21,2,22,1
Az 80
D 20,3,19,0
N 27,16
I 26,25,32
d .L4g
.L3R:
L 20,3
b.ls .L4d
A0 19,21
AH 22,20
bl ecm_mul4_init_asm
K 8,20,4
ER 20
d .L3T
e 9,19,20,3
h 8,20,4
H 26,4
B 9,32
.L4c:
AR 8,1
w zr,9,8
U .L4c
b .Li
.L4d:
G 20,.L4f
v 8,20,1
A7 9
.L4e:
AR 8,1
w zr,9,8
U .L4e
.L4f:
X 26
b .LI
.L4g:
L 20,8
Q .L3R
A0 19,21
AH 22,20
bl ecm_mul6_init_asm
K 8,20,6
ER 20
d .L3U
e 8,19,20,3
H 26,6
B 8,48
.L3S:
AR 23,1
w zr,8,8
U .L3S
b .Li
.L3T:
H 26,4
b .Li
.L3U:
H 26,6
.Li:
L 20,8
U .LI
K 0,19,32
K 2,22,32
A 1,21
Ek
H 3,8
Z1
b ecm_addmul4_asm
.LI:
K 8,26,5
M 8,20
d .L3Y
gE
.L3V:
Ep
bl ecm_addmul6_asm
c 0,.L3X
.L3W:
K 8,26,11
K 27,26,6
B 24,48
M 8,20
B 25,48
A 26,27
d .L3Z
b .L3V
.L3X:
k 8,20,26
D 0,19,2,23
K 1,8,6
AM .L3W
.L3Y:
A 27,26
.L3Z:
K 8,27,3
M 8,20
d .L43
v 23,20,1
e 24,19,27,3
e 25,22,27,3
.L40:
Ep
bl ecm_addmul4_asm
c 0,.L42
.L41:
K 8,27,7
K 26,27,4
B 24,32
M 8,20
B 25,32
A 27,26
d .L44
b .L40
.L42:
k 8,20,27
D 0,19,2,23
K 1,8,4
AM .L41
.L43:
A 26,27
.L44:
orr x8,x26,#0x1
M 8,20
d .L48
gE
.L45:
Ep
EE
c 0,.L47
.L46:
K 8,26,3
K 27,26,2
B 24,16
M 8,20
B 25,16
A 26,27
j .L45
b .L49
.L47:
k 8,20,26
D 0,19,2,23
K 1,8,2
AM .L46
.L48:
A 27,26
.L49:
M 27,20
d .L4a
e 0,19,27,3
W 2,22,27
D 1,21,3,20
C9
c 0,.L4b
.L4a:
Ek
J 24,23,48
J 26,25,32
C8 29,30,96
.L4b:
v 2,20,1
k 8,20,27
A7 0
Ek
K 1,8,1
Z1
b prop_c15_slow
.L5F:
prop_c15_slow:
.L4h:
M 1,2
d .L4i
W 8,0,1
adds x8,x8,#1
s 8,0,1,3
Z 1
d .L4h
.L4i:
T
.L5G:
