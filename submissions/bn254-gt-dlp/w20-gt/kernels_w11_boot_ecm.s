.text
.macro T k0,k1,k2,k3
mul x\k0,x\k1,x\k2
umulh x\k3,x\k1,x\k2
.endm
.macro A k0,k1
mov x\k0,x\k1
.endm
.macro J k0,k1
adcs x\k0,x\k0,x\k1
.endm
.macro M k0,k1,k2
ldp x\k0,x\k1,[sp,#\k2]
.endm
.macro L k0,k1,k2
stp x\k0,x\k1,[sp,#\k2]
.endm
.macro C k0,k1
add x\k0,x\k0,#\k1
.endm
.macro F k0,k1
add x\k0,sp,#\k1
.endm
.macro G k0,k1
ldr x\k0,[sp,#\k1]
.endm
.macro S k0,k1
adds x\k0,x\k0,x\k1
.endm
.macro Y k0
adc x\k0,x\k0,xzr
.endm
.macro Am
M 20,19,80
M 22,21,64
M 24,23,48
M 26,25,32
M 28,27,16
ldp x29,x30,[sp],#96
.endm
.macro CU
adcs x26,x27,x10
adcs x27,x28,x11
adcs x28,x29,x12
adcs x29,x30,x13
adc x30,x14,xzr
.endm
.macro E k0,k1
cmp x\k0,#\k1
.endm
.macro O k0,k1
str x\k0,[sp,#\k1]
.endm
.macro Fr
stp x29,x30,[sp,#-96]!
L 28,27,16
mov x29,sp
L 26,25,32
L 24,23,48
L 22,21,64
.endm
.macro m k0,k1,k2,k3
str x\k0,[x\k1,x\k2,lsl #\k3]
.endm
.macro X k0,k1,k2,k3
ldr x\k0,[x\k1,x\k2,lsl #\k3]
.endm
.macro Q k0,k1,k2,k3
ldp x\k0,x\k1,[x\k2,#\k3]
.endm
.macro I k0,k1
mov w\k0,#\k1
.endm
.macro K k0,k1,k2
add x\k0,x\k1,#\k2
.endm
.macro F1
T 8,6,20,10
J 26,8
T 8,6,21,11
J 27,8
T 8,6,22,12
J 28,8
T 8,6,23,13
J 29,8
T 8,6,24,14
J 30,8
.endm
.macro e k0,k1,k2,k3
add x\k0,x\k1,x\k2,lsl #\k3
.endm
.macro f k0,k1
adds x\k0,x\k1,x\k0
.endm
.macro H k0,k1
cbz x\k0,\k1
.endm
.macro y k0
add x\k0,sp,#1,lsl #12
.endm
.macro D k0,k1,k2,k3
A \k0,\k1
A \k2,\k3
.endm
.macro i k0,k1
sub x\k0,x\k0,#\k1
.endm
.macro Z k0,k1,k2
mul x\k0,x\k1,x\k2
.endm
.macro q k0,k1,k2,k3
ldp x\k0,x\k1,[x\k2],#\k3
.endm
.macro N k0,k1
cmp x\k0,x\k1
.endm
.macro V k0,k1,k2,k3,k4
T \k0,\k1,\k2,\k3
J \k4,\k0
.endm
.macro P k0,k1
mov w\k0,w\k1
.endm
.macro g k0,k1
ldr x\k0,[x\k1]
.endm
.macro CW k0,k1,k2,k3
adc x\k0,x\k0,x\k1
S \k2,\k3
adc x\k3,x\k0,x\k1
.endm
.macro Cn
L 21,22,16
L 23,24,32
L 25,26,48
L 27,28,64
.endm
.macro F2
M 27,28,64
M 25,26,48
M 23,24,32
M 21,22,16
.endm
.macro n k0,k1,k2,k3
stp x\k0,x\k1,[x\k2],#\k3
.endm
.macro Cy
adcs x24,x25,x11
adcs x25,x26,x13
adc x26,x15,xzr
.endm
.macro AY
bl ecm_mont_mul_w15
.endm
.macro AK k0
bl prop_c15_slow
b \k0
.endm
.macro A2 k0
add sp,sp,#\k0
.endm
.macro o k0,k1,k2,k3
stp x\k0,x\k1,[x\k2,#\k3]
.endm
.macro R k0
b.eq \k0
.endm
.macro a k0,k1
cmp w\k0,#\k1
.endm
.macro A3 k0,k1,k2
smulh x\k0,x\k1,x\k2
.endm
.macro r k0,k1,k2
ldp x\k0,x\k1,[x\k2]
.endm
.macro c k0,k1
cbnz x\k0,\k1
.endm
.macro h k0,k1,k2
sub x\k0,x\k1,#\k2
.endm
.macro A6 k0
sub sp,sp,#\k0
.endm
.macro k k0,k1,k2
A \k0,\k1
A \k2,\k1
.endm
.macro F3
V 8,7,20,10,26
V 8,7,21,11,27
V 8,7,22,12,28
V 8,7,23,13,29
V 8,7,24,14,30
Y 14
.endm
.macro EG
sbcs x6,x6,x8
sbcs x7,x7,x9
.endm
.macro Cz
V 8,6,20,11,24
V 8,6,21,13,25
V 8,6,22,15,26
Y 15
.endm
.macro s k0,k1
adc x\k0,x\k1,x\k0
.endm
.macro C3
bl ecm_mod_add_w18_asm
.endm
.macro C4
bl ecm_mod_sub_w18_asm
.endm
.macro EK
T 8,6,19,9
S 25,8
F1
Y 14
f 15,25
adcs x25,x26,x9
.endm
.macro AA k0,k1
ldr w\k0,[sp,#\k1]
.endm
.macro A4 k0,k1,k2
madd x\k0,x\k1,x\k2,x\k0
.endm
.macro C5 k0,k1,k2
ldp x\k0,x\k1,[sp],#\k2
ret
.endm
.macro EM
F 4,344
F 5,152
D 0,23,1,21
D 2,26,3,22
bl build_gso_q40_from_B
a 0,1
.endm
.macro w k0,k1,k2
str x\k0,[x\k1],#\k2
.endm
.macro F4
S 23,8
V 8,6,20,10,24
V 8,6,21,11,25
V 8,6,22,12,26
Y 12
f 15,23
adcs x23,x24,x9
adcs x24,x25,x10
adcs x25,x26,x11
adc x26,x12,xzr
.endm
.macro x k0,k1,k2
adds x\k0,x\k1,x\k2
.endm
.macro AZ k0,k1,k2
stp x\k0,x\k1,[sp,#\k2]!
.endm
.macro u k0
mov x\k0,sp
.endm
.macro v k0,k1,k2
ldr x\k0,[x\k1,#\k2]
.endm
.macro CX
q 6,7,1,16
q 8,9,2,16
.endm
.macro C6
bl ecm_addmul1_asm
.endm
.macro l k0,k1,k2
add x\k0,x\k1,x\k2
.endm
.macro Cp k0,k1,k2,k3,k4,k5,k6
Z \k0,\k1,\k2
str x\k0,[x\k3,#\k4]
umulh x\k5,x\k0,x\k6
.endm
.macro AE k0,k1
str w\k0,[sp,#\k1]
.endm
.macro A7 k0,k1
add x\k0,x\k0,x\k1
.endm
.macro z k0,k1,k2
ldr x\k0,[x\k1,x\k2]
.endm
.macro CY
bl strip_tz_limbs
.endm
.macro A9 k0
cset x\k0,hs
.endm
.macro A0 k0,k1
F 0,\k0
F 1,\k1
.endm
.macro F5
AZ 19,20,-96
Cn
L 29,30,80
Q 19,20,2,0
Q 21,22,2,16
Q 23,24,2,32
k 25,zr,26
k 27,zr,28
k 29,zr,30
E 3,2
.endm
.macro Ap k0,k1,k2
A3 \k0,\k1,\k2
mul x\k1,x\k1,x\k2
.endm
.macro AC k0,k1
add w\k0,w\k0,#\k1
.endm
.macro d k0
b.hs \k0
.endm
.macro W k0
b.ne \k0
.endm
.macro Ae k0,k1,k2
add x\k0,x\k0,x\k1,lsl #\k2
.endm
.macro E0
g 10,8
adds x10,x10,#1
w 10,8,8
.endm
.macro p k0,k1,k2
lsr x\k0,x\k1,#\k2
.endm
.macro F6
mov x10,#-2305843009213693952
cneg x10,x10,ge
cmp x8,x9,asr #63
csel x0,x9,x10,eq
ret
.endm
.macro t k0,k1,k2
lsl x\k0,x\k1,#\k2
.endm
.macro C7 k0,k1,k2
Z \k0,\k1,\k2
umulh x\k1,x\k1,x\k2
.endm
.macro EN
mov x12,#549755813888
movk x17,#256,lsl #32
.endm
.macro Af k0,k1,k2,k3
str w\k0,[x\k1,x\k2,lsl #\k3]
.endm
.macro AF k0,k1
lsr x\k0,x\k0,x\k1
.endm
.macro Ay
Fr
L 20,19,80
.endm
.macro AM k0,k1
cneg x\k0,x\k1,mi
.endm
.macro AP k0,k1
subs x\k0,x\k0,#\k1
.endm
.macro EP
F 0,856
F 2,600
D 1,21,3,22
.endm
.macro F7
Cp 16,4,2,3,0,17,10
E 4,1
Y 17
T 0,16,11,1
S 5,0
CW 1,zr,5,17
T 0,16,12,1
S 6,0
.endm
.macro F8
F 0,600
F 2,856
D 1,22,3,21
bl sub_limbs_inplace
O 0,584
A0 600,584
CY
G 22,584
.endm
.macro Az k0
ldr x\k0,[x1],#8
.endm
.macro ER
D 1,22,2,20
A 4,19
bl ecm_mont_sqr_w15
.endm
.macro Cq k0,k1
Z \k0,\k1,2
T 8,\k0,4,9
x zr,\k1,8
.endm
.macro ET
g 6,1
g 8,2
sbcs x6,x6,x8
str x6,[x0]
.endm
.macro F9
r 15,16,0
EK
CU
T 8,7,19,9
S 25,8
F3
f 16,25
adcs x25,x26,x9
CU
n 15,16,0,16
.endm
.macro C8 k0
i 3,2
E 3,2
d \k0
.endm
.macro Cr k0,k1
bl chk_dom15
cbz w0,\k0
I 0,\k1
.endm
.macro FA
Q 10,11,0,16
Q 12,13,0,32
S 8,25
J 9,26
J 10,27
J 11,28
J 12,29
J 13,30
.endm
.macro AG k0,k1,k2
str x\k0,[x\k1,x\k2]
.endm
.macro EU
lsl x8,x8,#6
clz x9,x9
sub x8,x8,x9
.endm
.macro U
ret
.endm
.macro j k0
b.lo \k0
.endm
.macro A8 k0,k1,k2
adc x\k0,x\k1,x\k2
.endm
.macro CR
bl bl320_abs
.endm
.macro FC
AZ 19,20,-80
Cn
Q 19,20,2,0
Q 21,22,2,16
k 23,zr,24
k 25,zr,26
.endm
.macro A1 k0,k1
mov x\k0,#\k1
.endm
.macro FE
sub w11,w12,w24
clz x10,x10
cmp w10,w11
csel w10,w10,w11,lo
.endm
.macro FF
Cp 16,5,2,3,8,17,10
E 5,1
Y 17
T 0,16,11,1
S 6,0
CW 1,zr,6,17
.endm
.macro Aa k0,k1
lsl x\k0,x\k0,x\k1
.endm
.macro Ac k0,k1
mul x\k0,x\k1,x\k0
.endm
.macro E1 k0
bl ecm_sqr_tri4_asm
c 0,\k0
.endm
.macro CT
J 6,8
J 7,9
.endm
.macro EW
M 20,19,80
G 27,16
M 22,21,64
.endm
.macro FG
A2 512
M 20,19,48
G 28,16
M 22,21,32
ldp x29,x30,[sp],#64
.endm
.macro FK
X 9,23,10,3
S 8,0
m 8,23,28,3
cinc x8,x9,hs
m 8,23,10,3
.endm
.macro AR k0,k1,k2
umulh x\k0,x\k1,x\k2
.endm
.macro E2
bl barrett_u128_q60
.endm
.macro FM
u 0
D 1,22,2,21
D 3,20,4,19
bl redc_fused_w15
P 0,zr
.endm
.macro FN
AZ 29,30,-64
O 28,16
u 29
L 22,21,32
L 20,19,48
A6 512
.endm
.macro FP
EP
bl sub_limbs_inplace
O 0,592
A0 856,592
CY
G 21,592
.endm
.macro EY
adcs x12,x13,x9
A8 13,11,zr
.endm
.macro E3
D 2,21,3,20
A 5,19
.endm
.macro E4
bl ecm_addmul2_asm
.endm
.macro FR
V 8,7,20,11,24
V 8,7,21,13,25
V 8,7,22,15,26
Y 15
.endm
.macro FT
M 24,23,96
M 26,25,80
M 28,27,64
M 29,30,48
A2 144
.endm
.macro FU
AA 19,92
F 24,1640
AA 20,108
G 21,80
I 25,1
G 23,96
.endm
.macro Aq k0
cset w\k0,eq
.endm
.macro Ag k0,k1
sub x\k0,x\k0,x\k1
.endm
.macro AW k0,k1
str x\k0,[x\k1]
.endm
.macro E5
S 8,0
CW 1,zr,8,17
.endm
.macro CZ k0,k1,k2
ldr x\k0,[x\k0,x\k1,lsl #\k2]
.endm
.macro Ar k0,k1
add x\k0,x\k1,x\k0
.endm
.macro Ca
bl copy_n15
.endm
.macro EZ
movk w1,#65520,lsl #16
U
.endm
.macro FW
E 8,0
A1 8,-2305843009213693952
cneg x0,x8,ge
U
.endm
.macro C9 k0,k1
umulh x\k0,x\k1,x\k0
.endm
.macro Ea
D 0,24,1,21
D 2,25,3,20
.endm
.macro Ec
M 29,30,80
F2
C5 19,20,96
.endm
.macro Aw k0,k1,k2
ldur x\k0,[x\k1,#\k2]
.endm
.macro E6
adds xzr,xzr,xzr
.endm
.macro E7
subs xzr,xzr,xzr
.endm
.macro CA k0
ldr x\k0,[sp]
.endm
.macro FX
T 8,6,4,9
S 12,8
V 8,6,5,11,13
Y 11
f 14,12
.endm
.macro C0 k0,k1,k2
extr x\k0,x\k0,x\k1,#\k2
.endm
.macro Ed
tbnz w0,#31,.L0
A1 17,1
.endm
.macro Ct
A 8,0
I 0,-1
.endm
.macro Ee
S 26,9
J 27,10
J 28,11
.endm
.macro FY
M 24,23,48
M 26,25,32
ldp x29,x30,[sp],#96
.endm
.macro E8
bl svp_score_gt
.endm
.macro Ef
M 22,21,48
M 24,23,32
.endm
.macro FZ
F 1,1640
F 2,1736
A 0,23
bl flush_U_to_B
.endm
.macro Cd k0,k1
csel w\k0,w\k1,w\k0,gt
.endm
.macro CE k0,k1,k2
extr x\k0,x\k1,x\k0,#\k2
.endm
.macro Eg
bl ecm_redc_step4_asm
.endm
.macro Fa
I 8,48576
A 9,zr
movk w8,#65520,lsl #16
.endm
.macro Fc
T 8,6,19,9
x 15,25,8
F1
Y 14
x 25,26,9
CU
.endm
.macro C1 k0,k1
sub w\k0,w\k0,#\k1
.endm
.macro Ek
F 2,1792
D 3,21,4,19
.endm
.macro Em
D 2,22,3,20
A 5,19
AY
.endm
.macro Ce k0,k1
csel x\k0,x\k1,x\k0,eq
.endm
.macro En
add x8,sp,#1,lsl #12
.endm
.macro C2 k0
clz x\k0,x\k0
.endm
.macro Ep
bl eval_Z_exact_u256
.endm
.macro Ak k0,k1
tbz x\k0,#0,\k1
.endm
.macro CF k0,k1,k2
ccmp x\k0,x\k1,#\k2,eq
.endm
.macro Er
bl ecm_sqr_tri6_asm
.endm
.macro A5 k0,k1,k2,k3,k4
m \k0,\k1,\k2,\k3
C \k2,\k4
.endm
.macro Fd
EG
sbcs x10,x10,x12
sbcs x11,x11,x13
.endm
.macro Fe
t 23,20,1
e 24,19,26,3
e 25,22,26,3
.endm
.macro Cf k0,k1,k2
add x\k0,x\k1,x\k0,lsl #\k2
.endm
.macro Ax k0,k1,k2
stp x\k0,x\k1,[x\k2]
.endm
.macro Cg k0
A 8,zr
F 9,\k0
.endm
.macro Et
F 16,344
F 15,1592
.endm
.macro Eu
r 6,7,5
q 8,9,3,16
.endm
.macro Ff
D 0,3,1,4
A 2,5
D 19,5,20,4
A 21,3
.endm
.macro Ck k0,k1,k2,k3
ldr x\k0,[x\k1,w\k2,sxtw #\k3]
.endm
.macro CG k0,k1
orr x\k0,x\k1,x\k0
.endm
.macro Fg
movk w11,#65520,lsl #16
I 19,192
.endm
.macro E9
F2
C5 19,20,80
.endm
.macro Ew
adcs x23,x24,x9
Cy
.endm
.macro EA
EG
n 6,7,0,16
.endm
.macro Ey
S 7,0
CW 1,zr,7,17
.endm
.macro EC
J 16,zr
Y 17
.endm
.macro EE
N 9,26
C 9,1
.endm
.macro Ez
bl ecm_add_ip_asm
.endm
.macro CK k0,k1
mul x\k0,x\k0,x\k1
.endm
.macro EF k0
cmp x8,x\k0,lsl #1
.endm
.macro Fk
F 16,344
movk x17,#256,lsl #32
.endm
.macro Fm
Cp 16,6,2,3,16,17,10
E 6,1
Y 17
.endm
.macro Fn
n 6,7,0,16
n 10,11,0,16
i 15,1
.endm
.macro Cu
bl sf_mul
.endm
.macro Cw k0
cneg x\k0,x\k0,lt
.endm
.macro CN k0,k1,k2
D 0,\k0,1,\k1
A 2,\k2
.endm
.macro CP k0,k1,k2
T 8,\k0,\k1,9
S \k2,8
.endm
.macro Fp
K 1,22,256
D 2,22,3,21
A 4,19
.endm
.macro Cx k0
lsl x\k0,x\k0,#1
.endm
.macro F0
bl mul_base_w15
.endm
.macro AX k0,k1,k2
C \k0,\k1
C \k2,\k1
.endm
.macro Fq
CX
q 10,11,1,16
q 12,13,2,16
.endm
.globl boot_prered_lll_w18
.p2align 2
.type boot_prered_lll_w18,@function
boot_prered_lll_w18:
Ay
A6 2896
P 19,3
D 21,1,23,0
P 20,zr
P 27,zr
F 13,1736
F 24,1640
F 14,440
Et
I 25,1
I 17,12
O 2,64
AE zr,44
AE zr,76
O 0,96
.L0n:
cmp w20,w19
d .Lu
a 27,47
b.hi .Lu
Cg 1736
.L0A:
add x11,x8,x8,lsl #1
A 10,zr
Af 25,15,8,2
e 12,13,11,5
Cf 11,14,5
m 12,24,8,3
m 11,16,8,3
.L0F:
N 8,10
Aq 11
A5 11,9,10,3,1
E 10,12
W .L0F
C 8,1
C 9,96
E 8,12
W .L0A
AA 22,76
G 0,64
subs w8,w17,w22
add w8,w8,w8,lsl #3
lsl w8,w8,#2
csel w1,w8,wzr,hi
bl sf_norm_u64
a 22,13
I 8,19
I 9,2
I 10,20
csinc x8,x8,xzr,eq
A 26,0
Ce 9,10
a 22,14
I 10,99
csel x11,x10,x8,eq
I 8,100
A 22,1
csel x8,x8,x9,eq
AC 27,1
L 8,11,48
.L0Q:
EM
W .L0o
AC 27,1
a 27,49
W .L0Q
b .L0
.L0o:
Ed
P 1,zr
I 28,1
Et
EN
AE zr,40
AE 19,92
O 21,80
L 22,26,24
.L0p:
cmp w20,w19
d .Le
a 27,47
b.hi .Le
sxtw x13,w28
Ck 21,16,28,3
subs w14,w28,#1
AE 20,108
O 14,128
O 28,112
b.lt .Lq
I 8,480
AE 27,124
umaddl x24,w14,w8,x23
F 8,1640
Ck 25,8,28,3
A 8,14
.L0q:
X 23,21,8,3
A 26,8
l 8,23,12
N 8,17
j .Lo
sub x9,x12,x23
asr x8,x8,#40
E 23,0
lsr x9,x9,#40
csneg x22,x8,x9,ge
H 22,.Lo
E 22,0
AM 8,22
p 9,8,19
clz x28,x8
c 9,.Lp
ldr w8,[x15,x26,lsl #2]
I 9,64
sub w20,w9,w28
ldr w9,[x15,x13,lsl #2]
add w8,w8,w20
cmp w9,w8
csel w9,w9,w8,gt
a 9,51
b.le .L0r
D 0,25,27,13
AE 1,136
bl row_max_bl_i64
F 8,1640
X 19,8,26,3
F 8,1592
Af 0,8,27,2
A 0,19
bl row_max_bl_i64
F 15,1592
A 13,27
add w9,w0,w20
Af 0,15,26,2
AA 1,136
G 14,128
ldr w8,[x15,x13,lsl #2]
AA 27,124
A1 17,1
movk x17,#256,lsl #32
A1 12,549755813888
F 16,344
cmp w8,w9
Cd 9,8
a 9,53
d .Lp
b .L0s
.L0r:
F 8,1640
X 19,8,26,3
.L0s:
X 8,16,26,3
A 10,zr
AC 9,1
Af 9,15,13,2
.L0t:
z 9,19,10
z 11,25,10
msub x9,x9,x22,x11
AG 9,25,10
C 10,8
E 10,96
W .L0t
sub x9,x23,x22,lsl #40
m 9,21,26,3
H 26,.L0E
A 9,zr
.L0u:
X 10,8,9,3
X 11,21,9,3
msub x10,x10,x22,x11
A5 10,21,9,3,1
N 26,9
W .L0u
I 1,1
.Lo:
h 8,26,1
i 24,480
c 26,.L0q
b .Lq
.Lp:
G 19,96
cbz w1,.L0w
F 1,1640
F 2,1736
D 0,19,20,13
bl flush_U_to_B
cbnz w0,.L0
Cg 1736
F 10,1640
F 11,1592
I 12,1
.L0v:
m 9,10,8,3
C 9,96
Af 12,11,8,2
C 8,1
E 8,12
W .L0v
A 13,20
AE zr,40
.L0w:
I 8,480
add w21,w28,#252
I 23,12
smaddl x25,w13,w8,x19
D 20,24,19,25
.L0x:
A 0,20
CR
P 26,0
A 0,19
CR
P 8,0
cbz w26,.L0y
cmp w26,w21
I 0,-1
b.gt .Lf
a 8,317
b.gt .Lf
b .L0z
.L0y:
a 8,317
b.gt .L0
.L0z:
AP 23,1
AX 20,40,19
W .L0x
A 20,zr
neg x19,x22
.L0B:
l 1,24,20
D 0,25,2,19
P 3,zr
bl i320_addmul_i64_sh
AX 20,40,25
E 20,480
W .L0B
M 22,26,24
A 8,zr
AA 19,92
AA 20,108
F 9,440
G 21,80
F 10,344
.L0C:
AG 9,10,8
C 8,8
C 9,96
E 8,96
W .L0C
G 23,96
AC 27,1
F 24,1640
I 25,1
.L0D:
EM
W .L0L
AC 27,1
a 27,49
R .L0
b .L0D
.L0E:
I 1,1
.Lq:
F 8,152
add x24,x8,w14,sxtw #4
e 28,8,13,4
v 26,24,8
v 25,28,8
subs w8,w25,w26
b.gt .Ls
Ck 22,21,14,3
g 19,24
neg w11,w8
g 20,28
E 22,0
AM 9,22
lsr x11,x20,x11
cmn w8,#59
mul x10,x9,x9
umulh x9,x9,x9
C0 9,10,40
C7 10,9,19
extr x8,x9,x10,#40
csel x9,xzr,x11,lt
l 0,9,8
M 8,9,48
Ac 8,0
Ac 9,19
N 8,9
b.ge .Ls
P 1,26
O 13,136
bl sf_norm_u64
E 0,1
b.lt .L0
G 11,136
F 10,1640
O 20,16
G 20,128
D 12,0,13,1
X 8,10,11,3
D 0,19,1,26
Ck 9,10,20,3
str x8,[x10,w20,sxtw #3]
F 8,344
m 9,10,11,3
Ck 9,8,20,3
F 10,1592
str x21,[x8,w20,sxtw #3]
D 2,12,3,13
O 9,8
D 21,12,23,13
m 9,8,11,3
ldr w8,[x10,x11,lsl #2]
ldr w9,[x10,w20,sxtw #2]
str w8,[x10,w20,sxtw #2]
Af 9,10,11,2
bl sf_div
G 2,16
D 3,25,26,0
A 19,1
Cu
E 0,1
b.lt .L0
A 25,0
F 2,144
A 0,26
A 26,1
A 1,19
bl sf_to_q40
G 8,144
A 1,20
Ax 21,23,24
Ax 25,26,28
Z 9,8,22
smulh x8,x8,x22
C0 8,9,40
G 9,8
str x8,[x9,w20,sxtw #3]
cbz w0,.L0J
G 28,112
AA 8,44
F 24,1640
M 22,26,24
I 25,1
a 28,1
AA 19,92
AA 20,108
G 21,80
G 23,96
AC 8,1
Cd 28,1
AE 8,44
.Lr:
FZ
cbnz w0,.L0
Cg 440
F 10,1736
F 11,344
F 12,1592
.L0G:
m 10,24,8,3
C 10,96
m 9,11,8,3
C 9,96
Af 25,12,8,2
C 8,1
E 8,12
W .L0G
AC 27,1
.L0H:
EM
W .L0I
AC 27,1
a 27,49
R .L0
b .L0H
.Ls:
G 28,112
FU
AC 28,1
.Lt:
a 28,12
AC 20,1
b.lt .L0p
b .Le
.L0I:
Ed
P 1,zr
F 16,344
EN
AE zr,40
b .L0O
.L0J:
G 9,112
FU
G 26,32
a 9,10
b.gt .L0M
G 28,136
A1 17,1
P 9,zr
Fk
K 10,28,1
.L0K:
X 11,16,10,3
C 10,1
X 12,11,28,3
Ck 15,11,1,3
Z 13,12,22
A3 14,12,22
CE 13,14,40
subs x13,x15,x13
m 13,11,28,3
Z 14,13,8
A3 15,13,8
CE 14,15,40
A7 12,14
AM 14,13
str x12,[x11,w1,sxtw #3]
E 12,0
AM 15,12
CG 14,15
lsr x14,x14,#57
E 14,0
csinc w9,w9,wzr,eq
E 10,12
W .L0K
a 9,0
cset w8,ne
b .L0N
.L0L:
Ed
G 28,112
P 1,zr
Et
EN
b .Lt
.L0M:
A1 17,1
P 8,zr
Fk
.L0N:
AA 9,44
G 28,112
A1 12,549755813888
G 22,24
AC 9,1
a 28,1
AE 9,44
AA 9,40
Cd 28,1
tbnz w8,#0,.Lr
a 9,511
b.ge .Lr
AC 9,1
I 1,1
AE 9,40
.L0O:
F 15,1592
b .Lt
.Le:
cbz w1,.L0P
FZ
F 15,1592
F 16,344
cbnz w0,.L0
.L0P:
AA 8,76
F 13,1736
F 14,440
I 17,12
AC 8,1
a 8,15
AE 8,76
W .L0n
.Lu:
AA 8,44
a 27,47
ccmp w20,w19,#2,ls
bfi w8,w20,#16,#16
csinv w0,w8,wzr,lo
b .Lf
.L0:
I 0,-1
.Lf:
A2 2896
Am
U
.L30:
.size boot_prered_lll_w18,.L30-boot_prered_lll_w18
.p2align 2
.type sf_norm_u64,@function
sf_norm_u64:
H 0,.L1J
clz x8,x0
I 9,53
I 11,10
eor w10,w8,#0x3f
E 8,10
sub w8,w11,w8
sub w9,w9,w10
lsr x11,x0,x8
add w8,w8,w1
lsl x12,x0,x9
sub w9,w1,w9
csel w9,w1,w9,eq
Ce 12,0
a 10,54
csel w1,w9,w8,lo
csel x0,x12,x11,lo
U
.L1J:
I 1,48576
EZ
.L31:
.size sf_norm_u64,.L31-sf_norm_u64
.p2align 2
.type build_gso_q40_from_B,@function
build_gso_q40_from_B:
Ay
sub sp,sp,#1,lsl #12
A6 3232
y 22
y 28
D 24,0,19,zr
C 22,2648
C 28,2072
O 5,48
stp x4,x0,[sp]
L 2,3,64
O 1,192
.L1R:
P 27,zr
P 26,zr
I 23,6
A 25,24
.L1X:
A 0,25
CR
cmp w0,w27
Cd 27,0
K 0,25,240
CR
cmp w0,w26
C 25,40
Cd 26,0
AP 23,1
W .L1X
a 27,54
I 9,54
A 21,28
csel w8,w27,w9,gt
a 26,54
A 20,22
sub w25,w8,#54
En
Cd 9,26
C 8,2024
sub w26,w9,#54
Af 25,8,19,2
En
C 8,1976
Af 26,8,19,2
.L2a:
l 27,24,23
P 1,25
A 0,27
bl i320_shr_i64
w 0,20,8
K 0,27,240
P 1,26
bl i320_shr_i64
C 23,40
w 0,21,8
E 23,240
W .L2a
C 19,1
C 24,480
C 22,48
E 19,12
C 28,48
W .L1R
G 8,192
y 14
y 16
k 9,zr,12
I 13,64
C 8,24
C 14,2072
C 16,2648
O 8,16
.L2b:
A 8,zr
P 2,zr
P 3,zr
.L2c:
z 10,14,8
z 15,16,8
C 8,8
E 10,0
AM 11,10
E 10,0
C2 11
sub w11,w13,w11
csel w10,wzr,w11,eq
E 15,0
AM 11,15
E 15,0
C2 11
sub w11,w13,w11
csel w11,wzr,w11,eq
cmp w11,w2
csel w2,w11,w2,hi
cmp w10,w3
csel w3,w10,w3,hi
E 8,48
W .L2c
L 16,14,24
subs w10,w2,#36
y 14
csel w15,wzr,w10,lo
subs w10,w3,#36
C 14,776
add x8,x12,x12,lsl #1
y 11
Af 15,14,12,2
csel w14,wzr,w10,lo
y 10
C 11,2648
C 10,2072
Ae 11,8,4
O 15,192
Cf 8,10,4
y 10
O 12,40
C 10,728
O 9,56
Af 14,10,12,2
g 10,11
L 10,14,176
v 10,11,8
O 10,168
sub w10,w13,w15
I 15,6
O 10,160
g 10,8
O 10,152
v 10,8,8
O 10,144
sub w10,w13,w14
O 10,136
v 10,11,16
O 10,128
v 10,11,24
O 10,120
v 10,8,16
O 10,112
v 10,8,24
O 10,104
v 10,11,32
O 10,96
v 10,11,40
O 10,88
Q 10,11,8,32
A 8,9
O 10,80
G 10,16
.L1S:
Q 12,14,10,-24
G 28,80
M 0,13,168
M 20,6,120
M 23,7,104
A3 9,13,12
M 30,26,88
Z 16,13,12
M 4,13,144
A3 17,13,12
Ac 12,13
Ap 13,0,14
A3 1,4,14
Ac 14,4
Q 4,19,10,-8
f 16,0
s 9,13
Z 22,6,4
A3 5,6,4
f 12,14
A8 14,1,17
A3 6,7,4
f 16,22
Ac 4,7
s 9,5
Ap 7,20,19
f 12,4
A3 21,23,19
s 14,6
Ac 19,23
Q 23,24,10,8
f 16,20
C 10,48
s 9,7
Ap 25,26,23
f 12,19
s 14,21
A3 27,28,23
Ac 23,28
f 16,26
Z 13,30,24
s 9,25
A3 28,30,24
f 12,23
Z 17,11,24
s 14,27
S 13,16
G 16,192
A3 0,11,24
s 9,28
lsr x16,x13,x16
f 12,17
G 17,160
s 14,0
Aa 9,17
G 17,184
G 0,136
a 2,37
lsr x17,x12,x17
orr x9,x9,x16
y 16
Aa 14,0
csel x9,x13,x9,lo
C 16,1400
a 3,37
AG 9,16,8
orr x13,x14,x17
y 14
C 14,824
csel x9,x12,x13,lo
AP 15,1
AG 9,14,8
C 8,8
W .L1S
M 14,12,32
I 13,64
G 16,24
G 9,56
C 12,1
AX 16,48,14
E 12,12
C 9,48
W .L2b
y 14
y 15
y 19
C 14,2648
C 15,2072
k 20,zr,21
A 13,zr
K 16,14,40
K 22,15,24
I 1,4
C 19,2024
O 16,56
.L1T:
y 11
add x8,x13,x13,lsl #1
add x9,sp,#1,lsl #12
C 11,776
C 9,1400
ldr w10,[x19,x13,lsl #2]
ldr w11,[x11,x13,lsl #2]
Ae 9,8,4
y 12
C 12,824
add x0,sp,#1,lsl #12
O 13,24
add w10,w10,w11
Cf 8,12,4
y 12
AE 10,152
Q 11,10,9,32
C 12,1976
C 0,728
A 23,zr
ldr w12,[x12,x13,lsl #2]
ldr w13,[x0,x13,lsl #2]
A 28,zr
Q 2,0,9,16
L 10,11,136
Q 11,10,8,32
L 21,20,32
O 1,192
L 0,2,176
Q 2,0,8,16
L 10,11,120
ldp x8,x10,[x8]
L 0,2,160
L 8,10,104
r 10,8,9
L 8,10,88
add w8,w12,w13
AE 8,80
.L1U:
M 10,13,96
l 12,16,23
z 8,14,23
z 11,15,23
l 16,22,23
G 0,88
M 7,3,176
A3 9,8,10
M 26,4,160
G 2,112
G 27,144
G 30,128
Ac 10,8
Ap 8,11,13
Q 13,14,12,-32
Ap 15,13,0
Q 17,0,16,-16
Ap 1,17,2
f 10,13
s 9,15
v 15,16,16
Ap 2,14,3
f 11,17
A3 3,0,4
s 8,1
CK 0,4
Q 4,5,12,-16
ldr x12,[x12]
f 10,14
s 9,2
Ap 6,4,7
r 7,24,16
G 16,120
f 11,0
s 8,3
Ap 25,7,26
f 10,4
s 9,6
Ap 26,5,27
f 11,7
A3 27,24,30
s 8,25
CK 24,30
G 30,136
f 10,5
A3 13,12,30
s 9,26
CK 12,30
f 11,24
Z 14,15,16
s 8,27
smulh x15,x15,x16
x 0,12,10
A8 1,13,9
ldr w9,[x19,x28]
x 24,14,11
A8 25,15,8
AA 8,152
add w2,w9,w8
bl sf_norm_i128
D 2,0,3,1
M 0,1,64
Cu
En
AA 9,80
A 26,0
C 8,1976
D 27,1,0,24
ldr w8,[x8,x28]
A 1,25
F 25,2520
add w2,w8,w9
bl sf_norm_i128
D 2,0,3,1
D 0,26,1,27
l 24,25,21
bl sf_add
l 8,25,20
Ax 0,1,24
y 19
Ax 0,1,8
G 1,192
G 16,56
y 15
y 14
C 28,4
C 19,2024
C 15,2072
C 14,2648
C 21,16
N 1,28
C 20,192
C 23,48
W .L1U
M 13,21,24
C 1,4
G 20,40
C 13,1
C 21,192
C 20,16
E 13,12
W .L1T
ldp x21,x25,[sp]
F 9,216
G 8,48
I 11,48576
A 27,zr
K 10,9,8
h 28,9,8
A1 9,-1
h 26,25,480
C 8,8
Fg
L 9,8,168
O 10,136
.L1V:
X 9,21,27,3
A 8,zr
O 10,192
.L1W:
AG zr,9,8
C 8,8
E 8,96
stur xzr,[x10,#-8]
str w11,[x10],#16
W .L1W
F 8,2520
A4 8,27,19
Ae 8,27,4
r 23,22,8
G 8,48
Ae 8,27,4
H 27,.L23
G 20,136
O 26,160
A 26,zr
L 8,28,144
O 25,8
O 27,184
.L1Y:
F 8,2520
G 21,176
A 28,20
A4 8,27,19
G 19,192
A 27,26
Ae 8,26,4
r 24,25,8
H 26,.L20
.L1Z:
Q 0,1,28,-8
Q 2,3,21,-8
Cu
A 2,0
Q 0,8,19,-8
A 3,1
A 1,8
Cu
A 3,1
neg x2,x0
D 0,24,1,25
bl sf_add
D 24,0,25,1
AP 27,1
AX 21,16,28
C 19,16
W .L1Z
.L20:
G 8,48
D 0,24,1,25
Ae 8,26,4
r 2,3,8
bl sf_div
G 27,184
F 8,216
I 19,192
D 2,24,3,25
A4 8,27,19
Ae 8,26,4
Ax 0,1,8
Cu
A 3,1
neg x2,x0
D 0,23,1,22
bl sf_add
C 26,1
D 23,0,22,1
N 26,27
C 20,192
W .L1Y
M 8,28,144
E 23,1
M 26,20,160
ldp x21,x25,[sp]
Ax 23,22,8
D 19,28,22,26
b.lt .Lh
.L21:
Q 23,24,19,-8
F 2,208
D 0,23,1,24
bl sf_to_q40
cbz w0,.L22
F 2,204
D 0,23,1,24
bl sf_round_shifted
c 0,.L25
.L22:
X 8,21,27,3
G 9,208
K 10,20,1
E 10,1
i 19,16
i 22,480
m 9,8,20,3
i 20,1
b.gt .L21
b .L24
.L23:
E 23,1
Ax 23,22,8
b.lt .Lh
.L24:
G 10,192
G 8,168
C 27,1
I 11,48576
AX 25,480,26
E 27,12
C 10,192
C 8,1
C 28,208
Fg
O 8,168
W .L1V
P 0,zr
b .Lb
.L25:
E 0,0
AA 20,204
A 23,0
AM 8,0
A 19,zr
C2 8
sub w8,w20,w8
add w24,w8,#64
.L26:
l 0,22,19
CR
P 21,0
l 0,25,19
CR
P 8,0
cbz w21,.L27
add w9,w24,w21
I 0,-1
a 9,316
b.gt .Lb
a 8,317
b.gt .Lb
b .L28
.L27:
a 8,317
b.gt .Lh
.L28:
C 19,40
E 19,480
W .L26
neg x21,x23
I 19,12
.L29:
CN 25,22,21
P 3,20
bl i320_addmul_i64_sh
AP 19,1
AX 25,40,22
W .L29
I 0,1
b .Lb
.Lh:
I 0,-1
.Lb:
add sp,sp,#1,lsl #12
A2 3232
Am
U
.L3c:
.size build_gso_q40_from_B,.L3c-build_gso_q40_from_B
.p2align 2
.type row_max_bl_i64,@function
row_max_bl_i64:
k 9,zr,8
.L2d:
E 9,96
R .L2e
z 10,0,9
C 9,8
E 10,0
cneg x10,x10,mi
CG 8,10
b .L2d
.L2e:
C2 8
I 9,64
sub w0,w9,w8
U
.L3h:
.size row_max_bl_i64,.L3h-row_max_bl_i64
.p2align 2
.type flush_U_to_B,@function
flush_U_to_B:
Ay
sub sp,sp,#1,lsl #12
A6 1984
y 24
D 19,2,26,1
D 21,0,23,zr
C 24,1688
A 25,0
.L2f:
E 23,12
R .L2E
D 20,zr,22,25
.L2q:
E 20,24
R .L2D
A 0,22
CR
strh w0,[x24,x20]
C 20,2
C 22,40
b .L2q
.L2D:
C 23,1
C 25,480
C 24,24
b .L2f
.L2E:
A 8,zr
.L2F:
E 8,12
R .L2j
X 10,26,8,3
y 11
A 9,zr
C 11,1688
.L2G:
E 9,12
R .L2g
X 13,10,9,3
H 13,.LB
E 13,0
A 12,zr
cneg x13,x13,mi
C2 13
.LA:
E 12,24
R .LB
ldrh w14,[x11,x12]
C 12,2
cbz w14,.LA
sub w14,w14,w13
C1 14,251
cmn w14,#315
d .LA
b .L2h
.LB:
C 9,1
C 11,24
b .L2G
.L2g:
C 8,1
b .L2F
.L2h:
I 0,-1
.L2i:
add sp,sp,#1,lsl #12
A2 1984
Am
U
.L2j:
A 23,zr
F 24,24
L 26,21,8
.L2k:
E 23,12
R .L2u
D 8,zr,9,24
.L2l:
E 8,12
R .L2o
A 10,zr
.L2m:
E 10,40
R .L2n
AG zr,9,10
C 10,8
b .L2m
.L2n:
C 8,1
C 9,40
b .L2l
.L2o:
CZ 26,23,3
y 20
A 25,zr
C 20,1688
A 28,21
.L2p:
E 25,12
R .L2t
X 22,26,25,3
H 22,.LC
D 21,zr,27,20
.L2r:
E 21,480
R .LC
ldrh w8,[x27]
cbz w8,.L2s
l 0,24,21
l 1,28,21
A 2,22
bl i320_addmul_i64
.L2s:
C 21,40
C 27,2
b .L2r
.LC:
C 25,1
C 20,24
C 28,480
b .L2p
.L2t:
M 26,21,8
C 23,1
C 24,480
b .L2k
.L2u:
A 8,zr
F 9,24
.L2v:
E 8,12
R .L2C
D 10,zr,11,9
A 12,21
.L2w:
E 10,12
R .L2z
A 13,zr
.L2x:
E 13,40
R .L2y
z 14,11,13
AG 14,12,13
C 13,8
b .L2x
.L2y:
C 10,1
AX 12,40,11
b .L2w
.L2z:
A 10,zr
.L2A:
E 10,12
R .L2B
N 8,10
Aq 11
A5 11,19,10,3,1
b .L2A
.L2B:
C 8,1
AX 21,480,9
C 19,96
b .L2v
.L2C:
P 0,zr
b .L2i
.L3i:
.size flush_U_to_B,.L3i-flush_U_to_B
.p2align 2
.type bl320_abs,@function
bl320_abs:
v 8,0,32
tbnz x8,#63,.L2N
I 9,4
I 8,320
tbnz w9,#31,.L2M
.L2L:
ldr x10,[x0,w9,uxtw #3]
c 10,.L2I
C1 9,1
C1 8,64
tbz w9,#31,.L2L
.L2M:
P 0,zr
U
.L2N:
A6 48
A 8,zr
I 10,1
F 9,8
.L2O:
E 8,40
R .L2P
z 11,0,8
mvn x11,x11
S 10,11
AG 10,9,8
C 8,8
cset w10,hs
b .L2O
.L2P:
I 9,4
I 8,320
F 10,8
tbnz w9,#31,.L2H
.L2Q:
ldr x11,[x10,w9,uxtw #3]
c 11,.L2J
C1 9,1
C1 8,64
tbz w9,#31,.L2Q
.L2H:
P 0,zr
b .L2K
.L2I:
clz x9,x10
sub w0,w8,w9
U
.L2J:
clz x9,x11
sub w0,w8,w9
.L2K:
A2 48
U
.L3j:
.size bl320_abs,.L3j-bl320_abs
.p2align 2
.type i320_addmul_i64_sh,@function
i320_addmul_i64_sh:
H 2,.Lc
a 3,319
b.gt .Lc
asr w11,w3,#6
E 2,1
b.lt .L2S
P 8,3
sxtw x9,w11
k 13,zr,10
A 12,zr
mvn w11,w8
.L2R:
E 9,4
b.gt .Lc
lsr x13,x13,#1
Az 14
X 16,0,9,3
lsl x15,x14,x8
AF 13,11
S 10,16
CG 13,15
cinc x12,x12,hs
C7 15,13,2
S 10,15
A5 10,0,9,3,1
A8 10,12,13
D 13,14,12,zr
b .L2R
.L2S:
P 9,3
sxtw x10,w11
k 15,zr,12
k 8,zr,14
neg x11,x2
mvn w13,w9
.L2T:
E 10,4
b.gt .Lc
lsr x15,x15,#1
Az 16
X 2,0,10,3
lsl x17,x16,x9
AF 15,13
CG 15,17
C7 17,15,11
S 17,8
A8 8,15,14
subs x14,x2,x17
A 15,16
subs x12,x14,x12
A5 12,0,10,3,1
cset w14,lo
N 2,17
cinc x12,x14,lo
A 14,zr
b .L2T
.Lc:
U
.L3k:
.size i320_addmul_i64_sh,.L3k-i320_addmul_i64_sh
.p2align 2
.type sf_div,@function
sf_div:
Fa
H 0,.LD
H 2,.LD
E 0,0
A1 11,18014398509481984
AM 8,0
E 2,0
AM 9,2
p 10,9,27
C 10,1
udiv x10,x11,x10
Z 11,10,9
C9 9,10
C0 9,11,26
A1 11,72057594037927936
sub x9,x11,x9
C7 11,9,10
C0 9,11,28
sub w11,w1,w3
sub w13,w11,#54
Z 10,9,8
C9 8,9
C0 8,10,54
eor x10,x2,x0
p 9,8,53
t 12,8,1
p 14,8,54
p 15,8,1
E 9,0
sub w9,w11,#55
C1 11,53
csel x8,x8,x12,ne
csel w9,w13,w9,ne
E 14,0
csel x12,x8,x15,eq
csel w8,w9,w11,eq
E 10,0
cneg x9,x12,lt
.LD:
D 0,9,1,8
U
.L3l:
.size sf_div,.L3l-sf_div
.p2align 2
.type sf_mul,@function
sf_mul:
Fa
H 0,.LE
H 2,.LE
E 0,0
add w11,w3,w1
AM 8,0
E 2,0
AM 9,2
Z 10,9,8
C9 8,9
C0 8,10,53
eor x10,x2,x0
p 9,8,54
E 9,0
cset w9,ne
lsr x9,x8,x9
I 8,53
cinc w8,w8,ne
E 10,0
add w8,w11,w8
Cw 9
.LE:
D 0,9,1,8
U
.L3m:
.size sf_mul,.L3m-sf_mul
.p2align 2
.type sf_to_q40,@function
sf_to_q40:
H 0,.L2V
cmn w1,#34
b.le .L2W
.L2U:
I 0,1
U
.L2V:
A 8,zr
b .L2Z
.L2W:
E 0,0
AM 8,0
cmn w1,#40
j .L2X
K 9,1,40
Aa 8,9
p 9,8,58
c 9,.L2U
b .L2Y
.L2X:
I 9,-40
cmn w1,#103
sub w9,w9,w1
AF 8,9
csel x8,xzr,x8,lo
.L2Y:
E 0,0
Cw 8
.L2Z:
P 0,zr
AW 8,2
U
.L3n:
.size sf_to_q40,.L3n-sf_to_q40
.globl boot_svp_score_w18
.p2align 2
.type boot_svp_score_w18,@function
boot_svp_score_w18:
Ay
A6 1584
D 21,4,22,3
D 19,0,8,zr
F 27,72
F 28,328
O 6,8
O 5,64
L 1,2,32
.L0R:
E 8,12
R .L0U
A 20,zr
L 19,8,48
.L16:
E 20,48
R .L1d
A 0,19
bl i320_shr64
AG 0,27,20
K 0,19,240
bl i320_shr96
AG 0,28,20
C 20,8
C 19,40
b .L16
.L1d:
G 9,56
I 10,96
F 11,424
M 13,14,32
A 8,zr
madd x9,x9,x10,x11
K 10,9,24
K 11,9,48
K 12,9,72
.L1e:
E 8,3
R .L0T
k 3,zr,0
k 4,zr,1
k 5,zr,16
k 2,zr,15
A 17,zr
.L1f:
E 3,48
R .L0S
z 6,13,3
z 7,27,3
z 20,14,3
z 24,28,3
C 3,8
Z 30,7,6
A3 19,7,6
A3 23,7,20
f 0,30
CK 7,20
s 4,19
A3 25,24,6
Ac 6,24
f 1,7
Z 26,24,20
s 5,23
smulh x20,x24,x20
f 16,6
s 2,25
f 15,26
s 17,20
b .L1f
.L0S:
CE 0,4,40
CE 1,5,40
CE 16,2,40
CE 15,17,40
m 0,9,8,3
C 14,48
m 1,10,8,3
C 13,48
m 16,11,8,3
A5 15,12,8,3,1
b .L1e
.L0T:
M 19,8,48
C 8,1
C 19,480
b .L0R
.L0U:
G 19,64
A 20,zr
F 23,424
.L0V:
E 20,1152
R .L0W
l 0,23,20
D 4,22,5,21
K 1,0,24
K 2,0,48
K 3,0,72
A 6,19
Ep
C 20,96
C 19,32
b .L0V
.L0W:
I 9,1
G 19,64
A 8,zr
F 25,328
I 23,12
O 9,16
I 24,96
F 26,424
.L0X:
E 8,12
R .L15
madd x9,x8,x24,x26
G 20,16
L 9,8,24
.L0Y:
E 20,12
R .L14
madd x9,x20,x24,x26
P 3,zr
L 9,20,40
.L0Z:
a 3,2
R .L13
G 1,24
G 2,40
F 0,72
AE 3,56
bl svp_vec_addsub
P 8,23
F 0,72
A 4,22
sxtw x8,w8
A 5,21
e 6,19,8,5
F 8,72
add w19,w23,#1
K 1,8,24
K 2,8,48
K 3,8,72
Ep
P 23,19
.L10:
E 20,11
R .L12
C 20,1
sxtw x8,w23
G 9,64
madd x28,x20,x24,x26
P 27,zr
AC 23,2
e 19,9,8,5
.L11:
a 27,2
R .L10
A0 328,72
A 2,28
P 3,27
bl svp_vec_addsub
F 0,328
K 1,25,24
K 2,25,48
K 3,25,72
D 4,22,5,21
A 6,19
Ep
AC 27,1
C 19,32
b .L11
.L12:
AA 3,56
G 19,64
G 8,32
G 20,48
AC 3,1
b .L0Z
.L13:
C 20,1
b .L0Y
.L14:
G 9,16
AX 8,1,9
O 9,16
b .L0X
.L15:
P 24,zr
P 21,zr
F 25,72
.L17:
a 21,1024
R .L1a
a 24,127
b.gt .L19
add w20,w24,#1
strh w21,[x25,w24,sxtw #1]
.L18:
subs w8,w24,#1
b.lt .Lv
lsr w26,w8,#1
ldrh w19,[x25,w24,uxtw #1]
G 0,64
ldrh w22,[x25,w26,uxtw #1]
P 1,19
P 2,22
E8
cbz w0,.Lv
strh w19,[x25,w26,uxtw #1]
strh w22,[x25,w24,uxtw #1]
P 24,26
b .L18
.L19:
ldrh w1,[sp,#72]
A 0,19
P 2,21
E8
cbz w0,.Lw
F 1,72
A 0,19
I 2,128
strh w21,[sp,#72]
bl svp_heap_sift_down
b .Lw
.Lv:
G 19,64
P 24,20
.Lw:
AC 21,1
b .L17
.L1a:
sbfiz x8,x24,#1,#32
sub w19,w24,#1
I 21,127
F 22,72
h 20,8,2
tbnz w21,#31,.L1c
.L1b:
ldrh w9,[x22,x20]
G 10,8
F 1,72
G 0,64
ldrh w8,[sp,#72]
P 2,19
strh w8,[x10,w21,uxtw #1]
strh w9,[sp,#72]
bl svp_heap_sift_down
C1 21,1
C1 19,1
i 20,2
tbz w21,#31,.L1b
.L1c:
P 0,23
A2 1584
Am
U
.L32:
.size boot_svp_score_w18,.L32-boot_svp_score_w18
.p2align 2
.type i320_shr64,@function
i320_shr64:
Q 11,8,0,24
v 10,0,16
asr x9,x8,#63
cmp x8,x8,asr #63
CF 10,9,0
CF 11,9,0
R .L1g
FW
.L1g:
v 9,0,8
E 8,0
F6
.L33:
.size i320_shr64,.L33-i320_shr64
.p2align 2
.type i320_shr96,@function
i320_shr96:
Q 10,8,0,24
v 9,0,16
p 12,9,32
asr x11,x8,#63
cmp x10,x8,asr #63
P 10,11
CF 8,11,0
CF 12,10,0
R .L1h
FW
.L1h:
v 10,0,8
E 8,0
C0 9,10,32
F6
.L34:
.size i320_shr96,.L34-i320_shr96
.p2align 2
.type eval_Z_exact_u256,@function
eval_Z_exact_u256:
A6 336
L 22,21,304
A 22,zr
L 29,30,240
F 29,240
L 28,27,256
L 26,25,272
L 24,23,288
L 20,19,320
L 6,0,8
L 4,5,48
L 2,3,32
O 1,24
.L1i:
E 22,3
R .L1l
M 8,9,16
I 7,1
CZ 8,22,3
CZ 9,22,3
asr x10,x8,#63
asr x11,x9,#63
x 12,9,8
A3 25,9,8
A8 13,11,10
subs x14,x8,x9
AR 15,12,14
sbc x10,x10,x11
Z 2,12,14
madd x10,x12,x10,x15
M 11,15,32
Z 24,9,8
CZ 11,22,3
CZ 15,22,3
madd x23,x13,x14,x10
asr x12,x11,#63
asr x16,x15,#63
x 17,15,11
A3 9,11,15
A8 10,16,12
subs x13,x11,x15
t 6,24,1
AR 14,17,13
sbc x8,x12,x16
O 6,64
Z 12,11,15
madd x8,x17,x8,x14
madd x28,x10,x13,x8
G 8,48
C0 9,12,63
Z 10,17,13
Ae 8,22,4
L 12,9,88
r 27,19,8
L 2,10,72
G 10,56
D 0,27,1,19
Ae 10,22,4
r 21,20,10
D 4,21,5,20
bl signed_mul_lo_carry
AR 8,23,27
CE 24,25,63
sbfx x25,x25,#62,#1
asr x26,x23,#63
M 6,12,72
AR 9,21,24
G 2,64
D 4,21,5,20
P 7,zr
A4 8,23,19
Z 10,23,27
A4 9,21,25
A4 8,26,27
f 10,12
Z 11,21,24
A4 9,20,24
s 8,28
S 10,0
A 0,27
adc x8,x8,x1
A 1,19
N 10,11
sbc x28,x8,x9
bl signed_mul_lo_carry
AR 9,21,23
M 12,13,88
AR 8,24,27
A4 9,21,26
A4 8,24,19
Z 11,21,23
Z 10,24,27
A4 9,20,23
adds x11,x11,x12,lsl #1
A4 8,25,27
smulh x12,x28,x28
adc x9,x9,x13
f 10,11
s 8,9
cmn x10,x0
mul x9,x28,x28
adc x8,x8,x1
mul x10,x8,x8
smulh x8,x8,x8
S 9,10
s 8,12
E 9,1
csinc x10,x9,xzr,hi
E 8,0
csinc x9,x9,xzr,ne
Ce 9,10
h 10,29,32
m 9,10,22,3
h 9,29,56
A5 8,9,22,3,1
b .L1i
.L1l:
Q 11,12,29,-32
A 9,zr
Q 15,14,29,-56
k 8,zr,10
stp xzr,xzr,[sp,#136]
AR 0,12,11
stp xzr,xzr,[sp,#120]
stp xzr,xzr,[sp,#104]
Z 16,14,11
Z 13,12,11
C9 11,14
S 16,0
AR 1,15,12
Z 17,15,14
Ac 12,15
C9 14,15
cset w15,hs
f 11,1
cset w0,hs
S 11,17
cinc x17,x0,hs
f 12,16
J 11,15
o 13,12,29,-88
F 13,104
A8 12,14,17
o 11,12,29,-72
Aw 11,29,-16
h 12,29,88
.L1m:
E 9,32
R .L1n
z 14,12,9
Z 15,11,14
C9 14,11
S 15,8
AG 15,13,9
C 9,8
A8 8,14,10
A 10,zr
b .L1m
.L1n:
Aw 11,29,-40
k 9,zr,10
A 13,zr
O 8,136
F 8,104
h 12,29,88
.L1o:
E 9,32
R .L1p
z 14,12,9
l 16,8,9
C 9,8
v 17,16,8
Z 15,11,14
S 10,17
C9 14,11
cinc x13,x13,hs
f 15,10
str x15,[x16,#8]
A8 10,13,14
A 13,zr
b .L1o
.L1p:
G 8,136
orr x8,x8,x10
H 8,.L1j
A1 8,-1
A1 9,-1
A1 10,-1
A1 11,-1
b .L1k
.L1j:
M 8,9,104
M 10,11,120
.L1k:
G 12,8
M 20,19,320
M 22,21,304
M 24,23,288
Ax 8,9,12
o 10,11,12,16
M 26,25,272
M 28,27,256
M 29,30,240
A2 336
U
.L35:
.size eval_Z_exact_u256,.L35-eval_Z_exact_u256
.p2align 2
.type svp_vec_addsub,@function
svp_vec_addsub:
A 8,zr
.L1q:
E 8,4
R .L1t
A 9,zr
.L1r:
E 9,24
R .L1s
z 10,2,9
z 11,1,9
a 3,0
cneg x10,x10,ne
Ar 10,11
AG 10,0,9
C 9,8
b .L1r
.L1s:
C 8,1
AX 0,24,1
C 2,24
b .L1q
.L1t:
U
.L36:
.size svp_vec_addsub,.L36-svp_vec_addsub
.p2align 2
.type svp_score_gt,@function
svp_score_gt:
and x8,x2,#0xffff
and x9,x1,#0xffff
I 10,3
Cf 8,0,5
Cf 9,0,5
.L1u:
ldr x11,[x8,w10,uxtw #3]
ldr x12,[x9,w10,uxtw #3]
N 11,12
W .L1v
C1 10,1
cmn w10,#1
R .Lx
b .L1u
.L1v:
d .Lx
I 0,1
U
.Lx:
r 10,13,9
r 11,12,8
ldp x14,x9,[x9,#16]
N 11,10
ldp x10,x8,[x8,#16]
CF 12,13,0
CF 10,14,0
CF 8,9,0
and w8,w1,#0xffff
and w9,w2,#0xffff
ccmp w9,w8,#2,eq
cset w0,lo
U
.L37:
.size svp_score_gt,.L37-svp_score_gt
.p2align 2
.type svp_heap_sift_down,@function
svp_heap_sift_down:
AZ 29,30,-80
L 24,23,32
P 23,zr
u 29
L 22,21,48
A 21,0
L 20,19,64
P 19,2
A 20,1
O 25,16
.L1w:
sxtw x22,w23
I 25,1
P 24,23
bfi x25,x22,#1,#63
cmp w25,w19
b.ge .L1x
ldrh w2,[x20,x22,lsl #1]
ldrh w1,[x20,x25,lsl #1]
A 0,21
E8
a 0,0
csel w24,w23,w25,eq
.L1x:
sbfiz x8,x23,#1,#32
add w25,w8,#2
cmp w25,w19
b.ge .L1y
ldrh w2,[x20,w24,sxtw #1]
ldrh w1,[x20,w25,sxtw #1]
A 0,21
E8
a 0,0
csel w24,w24,w25,eq
.L1y:
cmp w24,w23
R .L1z
ldrh w8,[x20,w24,sxtw #1]
ldrh w9,[x20,x22,lsl #1]
P 23,24
strh w8,[x20,x22,lsl #1]
strh w9,[x20,w24,sxtw #1]
b .L1w
.L1z:
M 20,19,64
G 25,16
Ef
C5 29,30,80
.L38:
.size svp_heap_sift_down,.L38-svp_heap_sift_down
.p2align 2
.type i320_shr_i64,@function
i320_shr_i64:
a 1,0
b.le .L1A
a 1,319
b.ls .L1B
A 8,zr
b .Lg
.L1A:
g 8,0
b .Lg
.L1B:
lsr w10,w1,#6
ands w9,w1,#0x3f
ldr x8,[x0,w10,uxtw #3]
R .Lg
AF 8,9
a 1,255
b.hi .L1C
AC 10,1
ldr x10,[x0,w10,uxtw #3]
b .L1D
.L1C:
v 10,0,32
asr x10,x10,#63
.L1D:
neg w9,w9
lsl x9,x10,x9
CG 8,9
.Lg:
A 0,8
U
.L39:
.size i320_shr_i64,.L39-i320_shr_i64
.p2align 2
.type sf_norm_i128,@function
sf_norm_i128:
orr x8,x0,x1
H 8,.L1E
eor x8,x0,x1,asr #63
asr x9,x1,#63
eor x10,x1,x1,asr #63
subs x8,x8,x1,asr #63
sbcs x9,x10,x9
I 10,63
clz x11,x9
clz x12,x8
eor w11,w11,#0x7f
sub w10,w10,w12
I 12,53
csel w10,w10,w11,eq
sub w11,w12,w10
t 12,9,1
subs w13,w10,#53
lsl x11,x8,x11
mvn w14,w13
Aa 12,14
Ce 11,8
AF 8,13
subs w13,w10,#117
AF 9,13
CG 8,12
csel x8,x8,x9,lo
a 10,54
add w9,w2,w10
csel x8,x11,x8,lt
E 1,0
sub w1,w9,#53
cneg x0,x8,lt
U
.L1E:
I 1,48576
A 0,zr
EZ
.L3a:
.size sf_norm_i128,.L3a-sf_norm_i128
.p2align 2
.type sf_add,@function
sf_add:
H 0,.Ly
A 8,1
H 2,.L1F
P 1,3
cmp w8,w3
b.ge .L1G
P 11,8
D 9,2,10,0
b .L1H
.L1F:
D 2,0,3,8
b .Ly
.L1G:
P 11,1
P 1,8
D 9,0,10,2
D 2,0,3,8
.L1H:
sub w8,w1,w11
a 8,56
b.le .L1I
.Ly:
D 0,2,1,3
U
.L1I:
neg x11,x10
E 10,0
AF 11,8
lsr x8,x10,x8
csneg x8,x8,x11,ge
l 0,8,9
b sf_norm_i64
.L3b:
.size sf_add,.L3b-sf_add
.p2align 2
.type sf_round_shifted,@function
sf_round_shifted:
A 8,zr
str wzr,[x2]
H 0,.La
cmn w1,#54
b.lt .La
E 0,0
AM 8,0
cmn w1,#54
W .L1K
A1 10,1
E 0,0
A1 9,-1
movk x10,#32,lsl #48
cneg x9,x9,ge
N 8,10
csel x8,xzr,x9,lo
b .La
.L1K:
a 1,1
b.lt .L1L
a 1,256
I 8,256
csel w8,w1,w8,lo
str w8,[x2]
A 8,0
b .La
.L1L:
cbz w1,.L1M
mvn w9,w1
I 10,1
lsl x9,x10,x9
neg w10,w1
Ar 8,9
AF 8,10
.L1M:
E 0,0
Cw 8
.La:
A 0,8
U
.L3d:
.size sf_round_shifted,.L3d-sf_round_shifted
.p2align 2
.type sf_norm_i64,@function
sf_norm_i64:
H 0,.L1N
E 0,0
I 12,10
AM 8,0
clz x9,x8
p 10,8,53
sub w11,w9,#10
sub w9,w12,w9
p 12,8,54
lsl x13,x8,x11
E 10,0
sub w10,w1,w11
lsr x11,x8,x9
csel w10,w1,w10,ne
add w9,w9,w1
csel x8,x8,x13,ne
E 12,0
csel x8,x8,x11,eq
csel w1,w10,w9,eq
E 0,0
cneg x0,x8,lt
U
.L1N:
I 1,48576
EZ
.L3e:
.size sf_norm_i64,.L3e-sf_norm_i64
.p2align 2
.type i320_addmul_i64,@function
i320_addmul_i64:
E 2,1
b.lt .L1P
k 8,zr,9
.L1O:
A 10,zr
E 8,40
R .Lz
z 11,1,8
z 13,0,8
Z 12,11,2
S 9,13
cinc x10,x10,hs
umulh x11,x11,x2
f 12,9
AG 12,0,8
C 8,8
A8 9,10,11
b .L1O
.L1P:
k 8,zr,11
k 9,zr,12
neg x10,x2
.L1Q:
E 8,40
R .Lz
z 13,1,8
z 15,0,8
C7 14,13,10
S 14,9
A8 9,13,12
subs x12,x15,x14
subs x11,x12,x11
AG 11,0,8
C 8,8
cset w12,lo
N 15,14
cinc x11,x12,lo
A 12,zr
b .L1Q
.Lz:
U
.L3f:
.size i320_addmul_i64,.L3f-i320_addmul_i64
.p2align 2
.type signed_mul_lo_carry,@function
signed_mul_lo_carry:
negs x8,x4
ngc x9,x5
a 7,0
Ce 9,5
Ce 8,4
E 9,0
Cw 8
C7 10,8,6
cneg x11,x10,lt
E 10,0
csetm x10,ne
subs x12,x10,x8
sbc x10,x10,xzr
E 9,0
csel x8,x12,x8,lt
E 1,0
and x9,x10,x9,asr #63
cneg x12,x0,lt
C7 13,12,2
E 13,0
csetm x14,ne
subs x15,x14,x12
sbc x14,x14,xzr
E 1,0
Cw 13
and x14,x14,x1,asr #63
csel x12,x15,x12,lt
cmn x13,x11
adcs x10,x12,xzr
cinc x11,x14,hs
x 0,10,8
A8 1,11,9
U
.L3g:
.size signed_mul_lo_carry,.L3g-signed_mul_lo_carry
.align 4
.globl ecm_mul6_init_asm
.type ecm_mul6_init_asm,%function
ecm_mul6_init_asm:
F5
j .L5U
.L5T:
q 6,7,1,16
Fc
T 8,7,19,9
x 16,25,8
F3
x 25,26,9
CU
n 15,16,0,16
C8 .L5T
.L5U:
H 3,.L5S
Az 6
Fc
w 15,0,8
.L5S:
o 25,26,0,0
o 27,28,0,16
o 29,30,0,32
Ec
.size ecm_mul6_init_asm,.-ecm_mul6_init_asm
.align 4
.globl ecm_addmul6_asm
.type ecm_addmul6_asm,%function
ecm_addmul6_asm:
F5
j .L5R
.L5Q:
q 6,7,1,16
F9
C8 .L5Q
.L5R:
H 3,.L5P
Az 6
g 15,0
EK
CU
w 15,0,8
.L5P:
Q 8,9,0,0
FA
o 8,9,0,0
o 10,11,0,16
o 12,13,0,32
A9 0
Ec
.size ecm_addmul6_asm,.-ecm_addmul6_asm
.align 4
.globl ecm_mul4_init_asm
.type ecm_mul4_init_asm,%function
ecm_mul4_init_asm:
FC
E 3,2
j .L65
.L64:
q 6,7,1,16
T 8,6,19,9
x 27,23,8
Cz
x 23,24,9
Cy
T 8,7,19,9
x 28,23,8
FR
n 27,28,0,16
x 23,24,9
Cy
C8 .L64
.L65:
H 3,.L63
Az 6
T 8,6,19,9
x 27,23,8
Cz
w 27,0,8
x 23,24,9
Cy
.L63:
o 23,24,0,0
o 25,26,0,16
E9
.size ecm_mul4_init_asm,.-ecm_mul4_init_asm
.align 4
.globl ecm_addmul4_asm
.type ecm_addmul4_asm,%function
ecm_addmul4_asm:
FC
E 3,2
j .L0j
.L0i:
q 6,7,1,16
r 27,28,0
CP 6,19,23
Cz
f 27,23
Ew
CP 7,19,23
FR
f 28,23
n 27,28,0,16
Ew
C8 .L0i
.L0j:
H 3,.L0h
Az 6
g 27,0
CP 6,19,23
Cz
f 27,23
w 27,0,8
Ew
.L0h:
Q 8,9,0,0
Q 10,11,0,16
S 8,23
J 9,24
J 10,25
J 11,26
o 8,9,0,0
o 10,11,0,16
A9 0
E9
.size ecm_addmul4_asm,.-ecm_addmul4_asm
.align 4
.globl ecm_addmul2_asm
.type ecm_addmul2_asm,%function
ecm_addmul2_asm:
Q 4,5,2,0
k 12,zr,13
E 3,2
j .L0d
.L0c:
q 6,7,1,16
r 14,15,0
FX
EY
T 8,7,4,9
S 12,8
V 8,7,5,11,13
Y 11
f 15,12
n 14,15,0,16
EY
C8 .L0c
.L0d:
H 3,.L0b
Az 6
g 14,0
FX
w 14,0,8
EY
.L0b:
Q 8,9,0,0
S 8,12
J 9,13
o 8,9,0,0
A9 0
U
.size ecm_addmul2_asm,.-ecm_addmul2_asm
.align 4
.globl ecm_addmul1_asm
.type ecm_addmul1_asm,%function
ecm_addmul1_asm:
k 4,zr,5
E 3,2
j .L0a
.L09:
q 6,7,1,16
r 8,9,0
T 10,6,2,11
T 12,7,2,13
S 10,4
J 12,11
A8 4,13,zr
adds xzr,x5,#-1
J 8,10
J 9,12
A9 5
n 8,9,0,16
C8 .L09
.L0a:
H 3,.L08
Az 6
g 8,0
T 10,6,2,11
S 10,4
A8 4,11,zr
adds xzr,x5,#-1
J 8,10
A9 5
w 8,0,8
.L08:
g 8,0
S 4,5
A9 6
S 8,4
AW 8,0
A8 0,6,zr
U
.size ecm_addmul1_asm,.-ecm_addmul1_asm
.align 4
.globl ecm_add_n_asm
.type ecm_add_n_asm,%function
ecm_add_n_asm:
E6
p 4,3,1
H 4,.L0m
.L0l:
CX
CT
n 6,7,0,16
i 4,1
c 4,.L0l
.L0m:
Ak 3,.L0k
g 6,1
g 8,2
J 6,8
AW 6,0
.L0k:
A9 0
U
.size ecm_add_n_asm,.-ecm_add_n_asm
.align 4
.globl ecm_add_ip_asm
.type ecm_add_ip_asm,%function
ecm_add_ip_asm:
E6
p 4,2,1
H 4,.L0g
.L0f:
r 6,7,0
q 8,9,1,16
CT
n 6,7,0,16
i 4,1
c 4,.L0f
.L0g:
Ak 2,.L0e
g 6,0
g 8,1
J 6,8
AW 6,0
.L0e:
A9 0
U
.size ecm_add_ip_asm,.-ecm_add_ip_asm
.align 4
.globl ecm_sub_ip_asm
.type ecm_sub_ip_asm,%function
ecm_sub_ip_asm:
E7
p 4,2,1
H 4,.L6q
.L6p:
r 6,7,0
q 8,9,1,16
EA
i 4,1
c 4,.L6p
.L6q:
Ak 2,.L6o
g 6,0
g 8,1
sbcs x6,x6,x8
AW 6,0
.L6o:
cset x0,lo
U
.size ecm_sub_ip_asm,.-ecm_sub_ip_asm
.align 4
.globl ecm_csub_n_asm
.type ecm_csub_n_asm,%function
ecm_csub_n_asm:
D 5,0,10,1
A 11,4
E7
p 12,4,1
H 12,.L3s
.L3r:
CX
EA
i 12,1
c 12,.L3r
.L3s:
Ak 4,.L3o
ET
.L3o:
sbcs xzr,x3,xzr
d .LF
p 12,11,1
H 12,.L3q
.L3p:
q 6,7,10,16
n 6,7,5,16
i 12,1
c 12,.L3p
.L3q:
Ak 11,.LF
g 6,10
AW 6,5
.LF:
U
.size ecm_csub_n_asm,.-ecm_csub_n_asm
.align 4
.globl ecm_redc_m6_asm
.type ecm_redc_m6_asm,%function
ecm_redc_m6_asm:
Q 4,5,0,0
Q 6,7,0,16
Q 8,9,0,32
Q 10,11,1,0
Q 12,13,1,16
Q 14,15,1,32
F7
CW 1,zr,6,17
T 0,16,13,1
Ey
T 0,16,14,1
E5
A4 9,16,15
A7 9,17
FF
T 0,16,12,1
Ey
T 0,16,13,1
E5
A4 9,16,14
A7 9,17
Fm
T 0,16,11,1
Ey
T 0,16,12,1
E5
A4 9,16,13
A7 9,17
Cp 16,7,2,3,24,17,10
E 7,1
Y 17
T 0,16,11,1
E5
A4 9,16,12
A7 9,17
Cp 16,8,2,3,32,17,10
E 8,1
Y 17
A4 9,16,11
A7 9,17
Z 16,9,2
str x16,[x3,#40]
U
.size ecm_redc_m6_asm,.-ecm_redc_m6_asm
.align 4
.globl ecm_redc_m4_asm
.type ecm_redc_m4_asm,%function
ecm_redc_m4_asm:
Q 4,5,0,0
Q 6,7,0,16
Q 10,11,1,0
Q 12,13,1,16
F7
CW 1,zr,6,17
A4 7,16,13
A7 7,17
FF
A4 7,16,12
A7 7,17
Fm
A4 7,16,11
A7 7,17
Z 16,7,2
str x16,[x3,#24]
U
.size ecm_redc_m4_asm,.-ecm_redc_m4_asm
.globl ecm_mont_mul_karat_w10
.p2align 2
.type ecm_mont_mul_karat_w10,@function
ecm_mont_mul_karat_w10:
b ecm_mont_mul_w15
.L7O:
.size ecm_mont_mul_karat_w10,.L7O-ecm_mont_mul_karat_w10
.globl ecm_lehmer_gcd_w10
.p2align 2
.type ecm_lehmer_gcd_w10,@function
ecm_lehmer_gcd_w10:
h 8,3,33
cmn x8,#31
d .L6A
I 0,-1
U
.L6A:
Ay
A6 1120
D 22,3,19,2
Cg 856
F 10,600
.L6H:
N 22,8
R .L6S
X 11,0,8,3
X 12,1,8,3
m zr,19,8,3
m 11,9,8,3
A5 12,10,8,3,1
b .L6H
.L6S:
F 0,856
A 1,22
bl trim_len
A 21,0
O 0,592
F 0,600
A 1,22
bl trim_len
O 0,584
H 21,.L76
H 0,.L78
A0 856,592
F 28,856
CY
A 23,0
A0 600,584
F 20,600
CY
t 8,22,2
O 22,16
G 21,592
N 23,0
G 22,584
A 25,zr
csel x9,x23,x0,lo
K 26,8,8
O 9,8
O 26,24
.L00:
subs x8,x21,#1
ccmp x22,#2,#2,ls
j .L3
N 25,26
R .L7a
H 21,.L6x
X 9,28,8,3
EU
K 10,8,64
H 22,.L6y
.L6w:
h 8,22,1
X 9,20,8,3
EU
C 8,64
b .L6z
.L6x:
A 10,zr
c 22,.L6w
.L6y:
A 8,zr
.L6z:
N 10,8
csel x24,x10,x8,hi
N 21,22
csel x23,x21,x22,hi
E 24,65
j .L3
F 0,856
D 1,21,2,24
L 8,10,40
C 25,1
bl top64_at
A 27,0
F 0,600
D 1,22,2,24
bl top64_at
N 27,0
W .L6B
EP
bl cmp_limbs
cbz w0,.L7b
a 0,1
b.lt .L71
FP
H 21,.L3
b .L72
.L6B:
G 8,856
G 9,600
A 5,zr
O 25,32
A 25,zr
P 24,zr
I 26,1
I 4,1
I 12,59
.L6C:
tbnz w8,#0,.L6D
rbit x10,x8
FE
E 8,0
csel w10,w11,w10,eq
AF 8,10
AF 27,10
Aa 25,10
Aa 26,10
b .LX
.L6D:
tbnz w9,#0,.L6E
rbit x10,x9
FE
E 9,0
csel w10,w11,w10,eq
AF 9,10
AF 0,10
Aa 4,10
Aa 5,10
b .LX
.L6E:
subs x10,x27,x0
d .L6F
sub x10,x0,x27
Ag 9,8
Ag 25,4
p 0,10,1
lsr x9,x9,#1
Ag 26,5
Cx 4
Cx 5
b .L6G
.L6F:
Ag 8,9
p 27,10,1
Ag 4,25
lsr x8,x8,#1
Ag 5,26
Cx 25
Cx 26
.L6G:
I 10,1
.LX:
orr x11,x27,x8
add w24,w10,w24
H 11,.LY
orr x10,x0,x9
H 10,.LY
a 24,59
j .L6C
.LY:
F 27,328
.L6I:
N 23,21
R .L6K
A5 zr,28,21,3,1
b .L6I
.L6J:
A5 zr,20,22,3,1
.L6K:
N 23,22
W .L6J
A0 328,856
F 2,600
A 3,23
P 6,24
bl lincomb_shr_abs
A 22,0
O 0,64
A0 72,856
F 2,600
D 3,23,4,25
A 5,26
P 6,24
bl lincomb_shr_abs
A 21,0
O 0,56
H 22,.L6L
F 0,328
F 1,64
CY
.L6L:
M 26,25,24
F 24,72
H 21,.L6M
A0 72,56
CY
.L6M:
G 21,64
H 21,.L6N
h 8,21,1
X 9,27,8,3
EU
C 8,64
b .L6O
.L6N:
A 8,zr
.L6O:
G 22,56
H 22,.L6P
h 9,22,1
X 10,24,9,3
lsl x9,x9,#6
C2 10
Ag 9,10
C 9,64
b .L6Q
.L6P:
A 9,zr
.L6Q:
A 10,zr
.L6R:
N 21,10
R .L6T
X 11,27,10,3
A5 11,28,10,3,1
b .L6R
.L6T:
A 10,21
.L6U:
N 10,23
d .L6V
A5 zr,28,10,3,1
b .L6U
.L6V:
A 10,zr
.L6W:
N 22,10
R .L6X
X 11,24,10,3
A5 11,20,10,3,1
b .L6W
.L6X:
A 10,22
.L6Y:
N 10,23
d .L6Z
A5 zr,20,10,3,1
b .L6Y
.L6Z:
H 21,.L3
H 22,.L3
M 11,10,40
Ar 8,9
Ar 10,11
N 8,10
d .L70
P 8,zr
b .L75
.L70:
EP
bl cmp_limbs
cbz w0,.L7c
a 0,1
b.lt .L73
FP
b .L74
.L71:
F8
H 21,.L3
.L72:
c 22,.L00
b .L3
.L73:
F8
.L74:
E 21,0
ccmp x22,#0,#4,ne
Aq 8
.L75:
tbz w8,#0,.L00
b .L3
.L76:
F 8,600
H 0,.L9
.L77:
ldr x9,[x8],#8
i 0,1
w 9,19,8
H 0,.L9
b .L77
.L78:
F 8,856
H 21,.LZ
.L79:
ldr x9,[x8],#8
i 21,1
w 9,19,8
c 21,.L79
.LZ:
P 0,zr
.L9:
A2 1120
Am
U
.L7a:
I 0,-1
b .L9
.L7b:
G 11,8
c 21,.LW
A 22,zr
b .L7g
.L7c:
A 22,zr
.L3:
H 21,.L7f
G 11,8
H 22,.LW
G 8,856
G 9,600
G 13,16
.L01:
subs x10,x8,x9
R .L7e
b.hi .L7d
Ag 9,8
rbit x10,x9
C2 10
AF 9,10
b .L01
.L7d:
rbit x8,x10
C2 8
lsr x8,x10,x8
b .L01
.L7e:
I 21,1
AW 8,19
b .L02
.L7f:
G 11,8
.L7g:
Cg 600
.L7h:
N 22,8
R .L7i
X 10,9,8,3
A5 10,19,8,3,1
b .L7h
.L7i:
G 13,16
A 21,22
.L02:
P 0,zr
H 11,.L9
H 21,.L9
p 8,11,6
t 10,13,3
and w9,w11,#0x3f
I 12,64
sub x14,x10,x8,lsl #3
and x10,x11,#0x3f
neg x11,x11,lsr #6
sub w12,w12,w9
.L7j:
i 13,1
i 14,8
cmn x13,#1
R .LZ
N 13,8
d .L6r
A 15,zr
b .Ln
.L6r:
l 16,11,13
N 16,21
d .L6s
z 15,19,14
cbnz w9,.L6t
b .Ln
.L6s:
A 15,zr
cbz w9,.Ln
.L6t:
H 16,.LV
l 16,11,13
i 16,1
N 16,21
d .L6u
l 16,19,14
ldur x16,[x16,#-8]
b .LV
.L6u:
A 16,zr
.LV:
Aa 15,10
AF 16,12
CG 15,16
.Ln:
m 15,19,13,3
b .L7j
.LW:
G 13,16
Cg 856
.L6v:
N 21,8
R .L02
X 10,9,8,3
A5 10,19,8,3,1
b .L6v
.L7P:
.size ecm_lehmer_gcd_w10,.L7P-ecm_lehmer_gcd_w10
.p2align 2
.type trim_len,@function
trim_len:
h 8,0,8
H 1,.L03
.L7k:
X 9,8,1,3
c 9,.L03
i 1,1
c 1,.L7k
.L03:
A 0,1
U
.L7Q:
.size trim_len,.L7Q-trim_len
.p2align 2
.type strip_tz_limbs,@function
strip_tz_limbs:
AZ 29,30,-32
L 20,19,16
A 19,1
ldr x1,[x1]
k 8,zr,9
u 29
.L7l:
N 1,9
R .L7m
X 10,0,9,3
c 10,.L7n
C 9,1
i 8,64
b .L7l
.L7m:
k 0,zr,20
b .L7o
.L7n:
rbit x9,x10
C2 9
subs x20,x9,x8
R .L7p
A 2,20
bl rshift_limbs
.L7o:
AW 0,19
.L7p:
A 0,20
M 20,19,16
C5 29,30,32
.L7R:
.size strip_tz_limbs,.L7R-strip_tz_limbs
.p2align 2
.type top64_at,@function
top64_at:
h 9,2,64
A 8,0
p 10,9,6
and w9,w2,#0x3f
N 10,1
d .L7r
X 0,8,10,3
cbnz w9,.L7s
.L7q:
U
.L7r:
A 0,zr
cbz w9,.L7q
.L7s:
C 10,1
N 10,1
d .L7t
CZ 8,10,3
b .L7u
.L7t:
A 8,zr
.L7u:
neg w9,w9
lsr x10,x0,x2
Aa 8,9
orr x0,x8,x10
U
.L7S:
.size top64_at,.L7S-top64_at
.p2align 2
.type cmp_limbs,@function
cmp_limbs:
N 1,3
W .L7w
h 8,0,8
h 9,2,8
.L7v:
H 1,.L7x
X 10,8,1,3
X 11,9,1,3
i 1,1
N 10,11
R .L7v
.L7w:
I 8,1
cneg w0,w8,ls
U
.L7x:
P 0,zr
U
.L7T:
.size cmp_limbs,.L7T-cmp_limbs
.p2align 2
.type sub_limbs_inplace,@function
sub_limbs_inplace:
k 8,zr,9
.L7y:
N 3,8
R .L7z
X 10,2,8,3
X 11,0,8,3
f 9,10
cset w10,hs
subs x9,x11,x9
m 9,0,8,3
ngcs xzr,x10
C 8,1
cset w9,lo
b .L7y
.L7z:
E 9,0
cset w8,ne
tbz w8,#0,.L04
.L7A:
N 3,1
d .L04
X 8,0,3,3
E 8,0
h 9,8,1
m 9,0,3,3
Aq 8
C 3,1
tbnz w8,#0,.L7A
.L04:
b trim_len
.L7U:
.size sub_limbs_inplace,.L7U-sub_limbs_inplace
.p2align 2
.type lincomb_shr_abs,@function
lincomb_shr_abs:
A6 288
asr x11,x5,#63
asr x12,x4,#63
k 8,zr,9
A 10,zr
F 13,8
O 30,272
.L7B:
N 3,8
R .L7C
X 14,1,8,3
X 17,2,8,3
AR 15,14,4
Z 16,14,4
madd x14,x14,x12,x15
AR 15,17,5
f 9,16
Z 7,17,5
s 10,14
A4 15,17,11
x 14,9,7
A5 14,13,8,3,1
A8 9,10,15
asr x10,x9,#63
b .L7B
.L7C:
F 8,8
m 9,8,3,3
tbnz x10,#63,.L7F
.L05:
I 10,64
A 9,zr
P 11,6
sub w10,w10,w6
.L7D:
N 3,9
R .L7E
e 12,8,9,3
K 14,9,1
ldp x13,x12,[x12]
AF 13,11
Aa 12,10
orr x12,x12,x13
m 12,0,9,3
A 9,14
b .L7D
.L7E:
G 30,272
A 1,3
A2 288
b trim_len
.L7F:
K 9,3,1
F 10,8
I 11,1
H 9,.L05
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
.size lincomb_shr_abs,.L7V-lincomb_shr_abs
.p2align 2
.type rshift_limbs,@function
rshift_limbs:
cmp x1,x2,lsr #6
b.ls .L06
p 9,2,6
and w10,w2,#0x3f
sub x8,x1,x9
cbz w10,.L7J
e 12,0,9,3
I 11,64
and x9,x2,#0x3f
sub w10,w11,w10
A 13,0
K 11,12,8
I 12,1
.L7L:
N 12,8
d .L7N
Q 14,15,11,-8
C 11,8
C 12,1
AF 14,9
Aa 15,10
CG 14,15
w 14,13,8
b .L7L
.L06:
H 1,.L7M
w zr,0,8
i 1,1
b .L06
.L7M:
A 0,zr
U
.L7N:
e 10,0,1,3
ldur x10,[x10,#-8]
lsr x9,x10,x9
e 10,0,8,3
stur x9,[x10,#-8]
.L07:
A 9,8
.L7H:
N 9,1
d .L7I
A5 zr,0,9,3,1
b .L7H
.L7I:
A 1,8
b trim_len
.L7J:
D 10,0,11,8
H 11,.L07
.L7K:
X 12,10,9,3
i 11,1
w 12,10,8
c 11,.L7K
b .L07
.L7W:
.size rshift_limbs,.L7W-rshift_limbs
.align 4
.globl ecm_sqr_dbl_diag_asm
.type ecm_sqr_dbl_diag_asm,%function
ecm_sqr_dbl_diag_asm:
H 2,.L6m
k 3,zr,4
.L6n:
Az 5
r 6,7,0
mul x8,x5,x5
umulh x9,x5,x5
t 10,6,1
orr x10,x10,x3
extr x11,x7,x6,#63
p 3,7,63
adds xzr,x4,#-1
adcs x6,x10,x8
adcs x7,x11,x9
A9 4
n 6,7,0,16
AP 2,1
W .L6n
.L6m:
U
.size ecm_sqr_dbl_diag_asm,.-ecm_sqr_dbl_diag_asm
.align 4
.globl ecm_sqr_tri6_asm
.type ecm_sqr_tri6_asm,%function
ecm_sqr_tri6_asm:
AZ 19,20,-80
Cn
Q 2,3,1,0
Q 4,5,1,16
Q 6,7,1,32
T 19,2,3,8
T 20,2,4,9
T 21,2,5,10
T 22,2,6,11
T 23,2,7,24
S 20,8
J 21,9
J 22,10
J 23,11
Y 24
T 8,3,4,12
T 9,3,5,13
T 10,3,6,14
T 11,3,7,25
S 21,8
J 22,9
J 23,10
J 24,11
Y 25
S 22,12
J 23,13
J 24,14
Y 25
T 8,4,5,12
T 9,4,6,13
T 10,4,7,26
S 23,8
J 24,9
J 25,10
Y 26
S 24,12
J 25,13
Y 26
T 8,5,6,12
T 9,5,7,27
S 25,8
J 26,9
Y 27
S 26,12
Y 27
T 8,6,7,28
S 27,8
Y 28
Q 8,9,0,8
Q 10,11,0,24
Q 12,13,0,40
Q 14,15,0,56
Q 16,17,0,72
S 8,19
J 9,20
J 10,21
J 11,22
J 12,23
J 13,24
J 14,25
J 15,26
J 16,27
J 17,28
o 8,9,0,8
o 10,11,0,24
o 12,13,0,40
o 14,15,0,56
o 16,17,0,72
A9 0
E9
.size ecm_sqr_tri6_asm,.-ecm_sqr_tri6_asm
.align 4
.globl ecm_mod_sub_asm
.type ecm_mod_sub_asm,%function
ecm_mod_sub_asm:
D 5,0,10,4
E7
p 11,4,1
H 11,.L6h
.L6g:
CX
EA
i 11,1
c 11,.L6g
.L6h:
Ak 4,.L6f
ET
.L6f:
d .LS
E6
p 11,10,1
H 11,.L6e
.L6d:
Eu
CT
n 6,7,5,16
i 11,1
c 11,.L6d
.L6e:
Ak 10,.LS
g 6,5
g 8,3
J 6,8
AW 6,5
.LS:
U
.size ecm_mod_sub_asm,.-ecm_mod_sub_asm
.align 4
.align 4
.globl ecm_sqr_tri4_asm
.type ecm_sqr_tri4_asm,%function
ecm_sqr_tri4_asm:
r 2,3,1
Q 4,5,1,16
T 6,2,3,12
T 7,2,4,13
T 8,2,5,9
S 7,12
J 8,13
adc x9,x9,xzr
T 12,3,4,13
T 14,3,5,10
S 8,12
J 9,14
Y 10
S 9,13
Y 10
T 12,4,5,11
S 10,12
Y 11
Q 12,13,0,8
Q 14,15,0,24
Q 16,17,0,40
S 12,6
J 13,7
J 14,8
J 15,9
J 16,10
J 17,11
A9 2
o 12,13,0,8
o 14,15,0,24
o 16,17,0,40
A 0,2
U
.size ecm_sqr_tri4_asm,.-ecm_sqr_tri4_asm
.align 4
.globl ecm_redc_step4_asm
.type ecm_redc_step4_asm,%function
ecm_redc_step4_asm:
AZ 19,20,-80
Cn
r 23,24,0
Q 25,26,0,16
r 5,6,1
Q 7,8,1,16
Z 19,23,2
T 13,19,5,14
x zr,23,13
V 13,19,6,15,24
V 13,19,7,16,25
V 13,19,8,17,26
A8 27,17,zr
S 24,14
J 25,15
J 26,16
J 27,zr
adc x28,xzr,xzr
Z 20,24,2
T 13,20,5,14
x zr,24,13
V 13,20,6,15,25
V 13,20,7,16,26
J 27,16
Y 28
S 25,14
J 26,15
J 27,zr
Y 28
Z 21,25,2
T 13,21,5,14
x zr,25,13
V 13,21,6,15,26
J 27,15
Y 28
S 26,14
J 27,zr
Y 28
Z 22,26,2
T 13,22,5,14
x zr,26,13
J 27,14
Y 28
D 23,27,24,28
k 25,zr,26
T 13,6,22,14
S 23,13
J 24,14
Y 25
T 13,7,21,14
S 23,13
V 13,7,22,15,24
J 25,15
Y 26
S 24,14
J 25,zr
Y 26
T 13,8,20,14
S 23,13
V 13,8,21,15,24
V 13,8,22,16,25
adc x26,x26,x16
S 24,14
J 25,15
Y 26
AX 0,32,1
AP 3,4
R .LT
E 3,2
j .L6j
.L6i:
q 6,7,1,16
r 15,16,0
T 8,6,19,9
F4
CP 7,19,23
V 8,7,20,10,24
V 8,7,21,11,25
V 8,7,22,12,26
Y 12
f 16,23
adcs x23,x24,x9
adcs x24,x25,x10
adcs x25,x26,x11
A8 26,12,zr
n 15,16,0,16
C8 .L6i
.L6j:
H 3,.LT
g 6,1
g 15,0
T 8,6,19,9
F4
w 15,0,8
.LT:
r 13,14,0
Q 15,16,0,16
S 13,23
J 14,24
J 15,25
J 16,26
A9 2
Ax 13,14,0
o 15,16,0,16
A 0,2
E9
.size ecm_redc_step4_asm,.-ecm_redc_step4_asm
.align 4
.globl ecm_redc_step6_asm
.type ecm_redc_step6_asm,%function
ecm_redc_step6_asm:
AZ 19,20,-96
Cn
L 29,30,80
r 25,26,0
Q 27,28,0,16
Q 29,30,0,32
r 4,5,1
Q 6,7,1,16
Cq 19,25
V 8,19,5,10,26
V 8,19,6,11,27
V 8,19,7,12,28
Q 14,15,1,32
V 8,19,14,13,29
V 8,19,15,16,30
Y 16
Ee
J 29,12
J 30,13
J 16,zr
adc x17,xzr,xzr
Cq 20,26
V 8,20,5,10,27
V 8,20,6,11,28
V 8,20,7,12,29
V 8,20,14,13,30
J 16,13
Y 17
S 27,9
J 28,10
J 29,11
J 30,12
EC
Cq 21,27
V 8,21,5,10,28
V 8,21,6,11,29
V 8,21,7,12,30
J 16,12
Y 17
S 28,9
J 29,10
J 30,11
EC
Cq 22,28
V 8,22,5,10,29
V 8,22,6,11,30
J 16,11
Y 17
S 29,9
J 30,10
EC
Cq 23,29
V 8,23,5,10,30
J 16,10
Y 17
S 30,9
EC
Z 24,30,2
T 8,24,4,9
x zr,30,8
J 16,9
Y 17
D 25,16,26,17
k 27,zr,28
k 29,zr,30
T 8,5,24,9
S 25,8
J 26,9
Y 27
CP 6,23,25
V 8,6,24,10,26
J 27,10
Y 28
S 26,9
J 27,zr
Y 28
CP 7,22,25
V 8,7,23,10,26
V 8,7,24,11,27
J 28,11
Y 29
S 26,9
J 27,10
J 28,zr
Y 29
CP 14,21,25
V 8,14,22,10,26
V 8,14,23,11,27
V 8,14,24,12,28
J 29,12
Y 30
Ee
J 29,zr
Y 30
CP 15,20,25
V 8,15,21,10,26
V 8,15,22,11,27
V 8,15,23,12,28
V 8,15,24,13,29
adc x30,x30,x13
Ee
J 29,12
Y 30
AX 0,48,1
AP 3,6
R .LU
E 3,2
j .L6l
.L6k:
q 6,7,1,16
F9
C8 .L6k
.L6l:
H 3,.LU
g 6,1
g 15,0
EK
CU
w 15,0,8
.LU:
r 8,9,0
FA
A9 2
Ax 8,9,0
o 10,11,0,16
o 12,13,0,32
A 0,2
Ec
.size ecm_redc_step6_asm,.-ecm_redc_step6_asm
.align 4
.globl ecm_mod_add_w18_asm
.type ecm_mod_add_w18_asm,%function
ecm_mod_add_w18_asm:
H 4,.LQ
E 4,32
b.hi .LQ
A6 256
A 14,0
u 5
A 16,zr
A1 17,1
p 15,4,2
H 15,.L62
.L60:
Fq
E 16,1
CT
J 10,12
J 11,13
A9 16
n 6,7,5,16
n 10,11,5,16
q 8,9,3,16
q 12,13,3,16
E 17,1
Fd
A9 17
Fn
c 15,.L60
.L62:
tbz x4,#1,.L61
CX
E 16,1
CT
A9 16
n 6,7,5,16
q 8,9,3,16
E 17,1
EG
A9 17
n 6,7,0,16
.L61:
Ak 4,.L5V
g 6,1
g 8,2
E 16,1
J 6,8
A9 16
AW 6,5
g 8,3
E 17,1
sbcs x6,x6,x8
A9 17
AW 6,0
.L5V:
orr x16,x16,x17
c 16,.LR
u 5
p 15,4,3
H 15,.L5Y
.L5Z:
q 6,7,5,16
q 8,9,5,16
q 10,11,5,16
q 12,13,5,16
n 6,7,14,16
n 8,9,14,16
n 10,11,14,16
n 12,13,14,16
i 15,1
c 15,.L5Z
.L5Y:
tbz x4,#2,.L5X
q 6,7,5,16
q 8,9,5,16
n 6,7,14,16
n 8,9,14,16
.L5X:
tbz x4,#1,.L5W
q 6,7,5,16
n 6,7,14,16
.L5W:
Ak 4,.LR
g 6,5
AW 6,14
.LR:
A2 256
.LQ:
U
.size ecm_mod_add_w18_asm,.-ecm_mod_add_w18_asm
.align 4
.globl ecm_mod_sub_w18_asm
.type ecm_mod_sub_w18_asm,%function
ecm_mod_sub_w18_asm:
H 4,.Lm
A 5,0
E7
p 15,4,2
H 15,.L6c
.L6a:
Fq
Fd
Fn
c 15,.L6a
.L6c:
tbz x4,#1,.L6b
CX
EA
.L6b:
Ak 4,.L69
ET
.L69:
d .Lm
E6
p 15,4,2
H 15,.L68
.L66:
Eu
Q 10,11,5,16
q 12,13,3,16
CT
J 10,12
J 11,13
n 6,7,5,16
n 10,11,5,16
i 15,1
c 15,.L66
.L68:
tbz x4,#1,.L67
Eu
CT
n 6,7,5,16
.L67:
Ak 4,.Lm
g 6,5
g 8,3
J 6,8
AW 6,5
.Lm:
U
.size ecm_mod_sub_w18_asm,.-ecm_mod_sub_w18_asm
.globl ecm_mont_mul_w15
.p2align 2
.type ecm_mont_mul_w15,@function
ecm_mont_mul_w15:
Ct
H 8,.L3t
FN
A 22,2
A 2,1
H 1,.L5
A 20,4
H 4,.L5
I 0,-1
H 22,.L5
h 9,5,33
A 19,5
cmn x9,#31
j .L5
g 9,22
tbz w9,#0,.L5
CK 9,3
A 21,3
cmn x9,#1
W .L5
u 0
D 1,8,3,19
bl mul_karat_w15
FM
.L5:
FG
.L3t:
U
.L5x:
.size ecm_mont_mul_w15,.L5x-ecm_mont_mul_w15
.p2align 2
.type chk_dom15,@function
chk_dom15:
Ct
H 8,.LJ
h 9,2,33
cmn x9,#31
j .LJ
ldr x8,[x8]
Z 9,8,1
cmn x9,#1
I 9,-1
csetm w10,ne
tst w8,#0x1
csel w0,w9,w10,eq
.LJ:
U
.L5y:
.size chk_dom15,.L5y-chk_dom15
.p2align 2
.type mul_karat_w15,@function
mul_karat_w15:
Ay
A6 528
D 21,3,27,2
A 28,1
E 3,23
A 19,0
b.hi .L4n
D 0,19,1,28
D 2,27,3,21
A2 528
Am
b mul_base_w15
.L4n:
p 20,21,1
CN 19,28,27
sub x24,x21,x21,lsr #1
A 3,20
F0
and x23,x21,#0xfffffffffffffffe
e 25,28,20,3
e 26,27,20,3
e 22,19,23,3
D 3,24,1,25
D 2,26,0,22
F0
h 0,29,136
D 1,28,2,25
A 3,20
bl ecm_add_n_asm
A 25,0
F 0,264
D 1,27,2,26
A 3,20
bl ecm_add_n_asm
cmp x24,x21,lsr #1
A 26,0
b.ls .L4o
X 8,28,23,3
E 25,0
X 9,27,23,3
h 10,29,136
A7 8,25
A7 9,26
m 8,10,20,3
ccmp x8,#0,#0,ne
F 8,264
Aq 25
E 26,0
m 9,8,20,3
ccmp x9,#0,#0,ne
Aq 26
.L4o:
u 0
h 1,29,136
F 2,264
A 3,24
u 27
F0
H 25,.L4l
e 0,27,24,3
F 1,264
A 2,24
Ez
A 27,0
H 26,.LK
.L4p:
u 8
h 1,29,136
A 2,24
e 0,8,24,3
Ez
Ar 27,0
.LK:
E 26,0
t 8,24,4
u 0
ccmp x25,#0,#4,ne
u 25
D 1,19,2,23
Cx 24
cinc x9,x27,ne
AG 9,25,8
bl ecm_sub_ip_asm
H 0,.Lj
N 23,24
b.hi .Lj
u 8
.L4j:
X 9,8,23,3
h 10,9,1
m 10,8,23,3
c 9,.Lj
N 23,24
C 23,1
j .L4j
.Lj:
u 0
D 1,22,2,24
bl ecm_sub_ip_asm
orr x8,x24,#0x1
t 22,21,1
X 9,25,24,3
A7 8,20
u 1
sub x10,x22,x20
EF 21
e 8,19,20,3
csinc x21,x10,x24,hi
Ag 9,0
m 9,25,24,3
D 0,8,2,21
Ez
c 0,.L4m
.L4k:
A2 528
Am
U
.L4l:
A 27,zr
c 26,.L4p
b .LK
.L4m:
l 1,21,20
D 0,19,2,22
AK .L4k
.L5H:
.size mul_karat_w15,.L5H-mul_karat_w15
.p2align 2
.type redc_fused_w15,@function
redc_fused_w15:
A6 144
L 26,25,80
A 25,1
E 4,8
L 24,23,96
A 23,2
L 20,19,128
D 19,3,20,0
L 29,30,48
F 29,48
L 28,27,64
L 22,21,112
W .L4z
CN 20,25,23
I 3,8
Eg
c 0,.L4F
.L4u:
K 0,20,32
D 1,25,2,23
I 3,8
Eg
A 3,0
K 1,20,64
D 0,19,2,25
M 20,19,128
M 22,21,112
I 4,8
FT
b ecm_csub_n_asm
.L4z:
t 26,4,1
e 8,20,4,3
A 21,4
E 4,6
A 28,20
L 8,19,8
j .L4q
k 24,zr,27
K 9,21,6
K 22,21,7
K 20,8,48
O 9,24
.L4G:
e 0,28,27,3
D 1,25,2,23
A 3,21
bl ecm_redc_step6_asm
H 0,.LL
G 8,24
A 9,22
A7 8,27
N 8,26
A 8,20
d .LL
.L4H:
E0
j .L4I
EE
j .L4H
.L4I:
E 10,0
Aq 0
.LL:
K 8,27,11
K 19,27,6
Ar 24,0
N 8,21
C 22,6
C 20,48
A 27,19
j .L4G
b .L4r
.L4q:
k 19,zr,24
.L4r:
K 8,19,3
N 8,21
d .L4v
e 0,28,19,3
D 1,25,2,23
A 3,21
Eg
H 0,.LM
l 8,21,19
C 8,4
N 8,26
d .LM
l 8,19,21
e 10,28,8,3
K 9,8,5
K 8,10,32
.L4s:
E0
j .L4t
EE
j .L4s
.L4t:
E 10,0
Aq 0
.LM:
Ar 24,0
C 19,4
.L4v:
K 8,19,1
N 8,21
d .L4y
e 0,28,19,3
r 11,12,25
ldr x8,[x28,x8,lsl #3]
h 2,29,16
A 1,25
g 9,0
A 3,21
Z 10,9,23
AR 13,11,10
CK 11,10
A4 8,12,10
cmn x11,x9
adc x8,x8,x13
CK 8,23
o 10,8,29,-16
E4
H 0,.LN
l 8,21,19
C 8,2
N 8,26
d .LN
l 8,19,21
e 10,28,8,3
K 9,8,3
K 8,10,16
.L4w:
E0
j .L4x
EE
j .L4w
.L4x:
E 10,0
Aq 0
.LN:
Ar 24,0
C 19,2
.L4y:
N 19,21
d .L4D
e 0,28,19,3
D 1,25,3,21
g 8,0
Z 2,8,23
C6
l 8,19,21
M 1,11,8
K 9,8,1
E 0,0
ccmp x9,x26,#2,ne
d .L4C
e 10,28,8,3
K 9,8,2
K 8,10,8
.L4A:
E0
j .L4B
EE
j .L4A
.L4B:
E 10,0
Aq 0
.L4C:
Ar 24,0
b .L4E
.L4D:
M 1,11,8
.L4E:
D 0,11,2,25
D 3,24,4,21
bl ecm_csub_n_asm
M 20,19,128
M 22,21,112
FT
U
.L4F:
A 0,20
I 1,12
I 2,16
AK .L4u
.L5I:
.size redc_fused_w15,.L5I-redc_fused_w15
.globl ecm_mont_sqr_w15
.p2align 2
.type ecm_mont_sqr_w15,@function
ecm_mont_sqr_w15:
Ct
H 8,.L4J
FN
A 20,3
H 3,.L8
A 22,1
I 0,-1
H 1,.L8
h 9,4,33
A 19,4
cmn x9,#31
j .L8
g 9,22
tbz w9,#0,.L8
CK 9,2
A 21,2
cmn x9,#1
W .L8
u 0
D 1,8,2,19
bl sqr_base_w15
FM
.L8:
FG
.L4J:
U
.L5J:
.size ecm_mont_sqr_w15,.L5J-ecm_mont_sqr_w15
.p2align 2
.type sqr_base_w15,@function
sqr_base_w15:
A6 112
L 26,25,48
A 25,1
subs x26,x2,#8
L 20,19,96
A 20,0
L 29,30,16
F 29,16
L 28,27,32
L 24,23,64
L 22,21,80
W .L53
K 0,20,32
K 1,25,32
A 2,25
I 3,4
stp xzr,xzr,[x20]
stp xzr,xzr,[x20,#16]
bl ecm_mul4_init_asm
D 0,20,1,25
stp xzr,xzr,[x20,#96]
stp xzr,xzr,[x20,#112]
E1 .L5d
.L4Q:
K 0,20,64
K 1,25,32
E1 .L5e
.L4W:
I 21,8
b .L2
.L53:
t 19,2,1
A 21,2
E 2,7
j .L4M
A 8,zr
.L5h:
AG zr,20,8
C 8,8
E 8,48
W .L5h
h 23,21,6
K 0,20,48
K 1,25,48
D 2,25,3,23
bl ecm_mul6_init_asm
K 8,21,6
EF 21
d .L4K
e 8,20,21,3
C 8,48
.L5k:
AP 23,1
w zr,8,8
W .L5k
.L4K:
D 0,20,1,25
Er
str x19,[sp]
c 0,.L5f
.L4L:
I 19,6
b .LO
.L4M:
E 21,5
j .L4P
A 8,zr
.L4N:
A5 zr,20,8,3,1
N 19,8
W .L4N
D 0,20,1,25
E1 .L5g
.L4O:
E 21,5
W .L4S
v 2,25,32
K 0,20,32
A 1,25
I 3,4
C6
H 0,.L2
A 0,20
I 1,9
I 2,10
b .L56
.L4P:
str x19,[sp]
H 21,.L4U
A 8,20
.L4R:
AP 19,1
w zr,8,8
W .L4R
b .LO
.L4S:
K 0,20,32
K 2,25,32
A 1,25
I 3,4
E4
c 0,.L5j
.L4T:
Q 8,9,25,32
Z 10,9,8
C9 8,9
Q 9,11,20,72
f 9,10
v 10,20,88
J 8,11
o 9,8,20,72
cinc x8,x10,hs
str x8,[x20,#88]
b .L2
.L4U:
A 19,zr
.LO:
K 8,19,6
O 25,8
N 8,21
d .L52
e 8,20,19,4
e 23,25,19,3
t 28,19,1
sub x9,x21,x19
K 24,8,48
h 25,9,6
.L4V:
t 22,19,1
E 25,3
j .L4X
K 1,23,48
D 0,24,2,23
A 3,25
bl ecm_addmul6_asm
H 0,.Lk
l 8,22,25
K 1,8,12
b .LP
.L4X:
N 26,19
W .L4Y
K 2,23,48
D 0,24,1,23
I 3,6
E4
H 0,.Lk
K 1,22,14
b .LP
.L4Y:
G 8,8
D 0,24,1,23
I 3,6
Ae 8,19,3
v 2,8,48
C6
c 0,.L51
.Lk:
e 0,20,22,3
A 1,23
Er
c 0,.L50
.L4Z:
K 27,19,6
K 8,19,12
C 23,48
C 28,12
N 8,21
C 24,96
i 25,6
A 19,27
j .L4V
b .L54
.L50:
CA 2
K 1,22,11
A 0,20
AK .L4Z
.L51:
K 1,28,13
.LP:
CA 2
A 0,20
bl prop_c15_slow
A 22,28
b .Lk
.L52:
A 27,19
.L54:
sub x22,x21,x27
E 22,6
W .L57
G 25,8
e 0,20,27,4
e 1,25,27,3
Er
H 0,.L2
t 8,27,1
K 1,8,11
.L55:
CA 2
A 0,20
.L56:
AK .L2
.L57:
G 25,8
E 22,3
b.ls .L59
e 23,20,27,4
e 24,25,27,3
t 19,27,1
D 0,23,1,24
E1 .L5i
.L58:
E 22,5
W .L2
v 2,24,32
K 0,23,32
A 1,24
I 3,4
C6
H 0,.L2
K 1,19,9
b .L55
.L59:
K 22,27,1
N 22,21
d .L2
e 8,25,27,3
e 9,20,27,4
mvn x19,x27
K 23,8,8
K 24,9,8
.L5a:
Aw 2,23,-8
l 3,21,19
D 0,24,1,23
C6
c 0,.L5c
.L5b:
C 22,1
C 23,8
C 24,16
N 21,22
i 19,1
W .L5a
b .L2
.L5c:
CA 2
l 1,21,22
A 0,20
AK .L5b
.L2:
CN 20,25,21
M 20,19,96
M 22,21,80
M 24,23,64
M 26,25,48
M 28,27,32
M 29,30,16
A2 112
b ecm_sqr_dbl_diag_asm
.L5d:
A 0,20
I 1,7
I 2,16
AK .L4Q
.L5e:
A 0,20
I 1,15
I 2,16
AK .L4W
.L5f:
A 0,20
I 1,11
A 2,19
AK .L4L
.L5g:
A 0,20
I 1,7
A 2,19
AK .L4O
.L5i:
CA 2
K 1,19,7
A 0,20
AK .L58
.L5j:
A 0,20
I 1,10
I 2,12
AK .L4T
.L5K:
.size sqr_base_w15,.L5K-sqr_base_w15
.globl ecm_edwards_dbl_w15
.p2align 2
.type ecm_edwards_dbl_w15,@function
ecm_edwards_dbl_w15:
H 0,.L5l
AZ 29,30,-64
L 28,23,16
u 29
L 22,21,32
L 20,19,48
A6 2048
D 20,2,21,0
k 22,1,0
A 1,2
A 2,3
P 23,4
A 19,3
Cr .L5m,-1
b .L5o
.L5l:
I 0,-1
U
.L5m:
h 3,29,256
D 0,21,1,22
D 2,20,4,19
bl ecm_mont_sqr_w15
K 0,21,256
F 3,1536
ER
K 0,21,512
F 3,1280
ER
F 0,1280
F 1,1280
F 2,1280
D 3,22,4,19
C3
u 0
K 2,21,256
D 1,21,3,22
A 4,19
C3
u 0
F 3,1024
ER
F 0,256
h 1,29,256
F 2,1536
D 3,22,4,19
C3
F 0,1024
F 1,1024
F 2,256
D 3,22,4,19
C4
A0 512,1536
h 2,29,256
D 3,22,4,19
C4
A0 768,1280
F 2,512
D 3,22,4,19
C4
A0 1024,768
D 2,22,3,20
D 4,21,5,19
AY
A0 512,256
K 4,21,256
Em
A0 768,512
K 4,21,512
Em
cbz w23,.L5n
A0 1024,256
K 4,21,768
Em
.L5n:
P 0,zr
.L5o:
A2 2048
M 20,19,48
M 22,21,32
M 28,23,16
C5 29,30,64
.L5L:
.size ecm_edwards_dbl_w15,.L5L-ecm_edwards_dbl_w15
.globl ecm_edwards_madd_w15
.p2align 2
.type ecm_edwards_madd_w15,@function
ecm_edwards_madd_w15:
AZ 29,30,-80
L 28,25,16
u 29
L 24,23,32
L 22,21,48
L 20,19,64
A6 2560
A 22,0
I 0,-1
H 22,.Ll
A 24,1
H 1,.Ll
P 23,2
Ff
Cr .L5p,-1
b .Ll
.L5p:
F 0,256
Fp
C4
u 0
Fp
C3
K 8,24,256
a 23,0
F 0,256
csel x1,x24,x8,eq
h 4,29,256
E3
csel x25,x8,x24,eq
AY
u 0
F 4,2048
D 1,25,2,21
D 3,20,5,19
AY
K 0,22,768
K 1,24,512
F 4,1792
E3
AY
F 0,1536
K 1,22,512
K 2,22,512
D 3,21,4,19
C3
A0 1280,2048
h 2,29,256
D 3,21,4,19
C4
A0 1024,1536
Ek
cbz w23,.L5q
C3
A0 768,1536
Ek
C4
b .L5r
.L5q:
C4
A0 768,1536
Ek
C3
.L5r:
A0 512,2048
h 2,29,256
D 3,21,4,19
C3
A0 1280,1024
D 2,21,3,20
D 4,22,5,19
AY
A0 768,512
K 4,22,256
E3
AY
A0 1024,768
K 4,22,512
E3
AY
P 0,zr
.Ll:
A2 2560
M 20,19,64
Ef
M 28,25,16
C5 29,30,80
.L5M:
.size ecm_edwards_madd_w15,.L5M-ecm_edwards_madd_w15
.globl ecm_batch_inv_prefix_w15
.p2align 2
.type ecm_batch_inv_prefix_w15,@function
ecm_batch_inv_prefix_w15:
AZ 29,30,-80
L 24,23,32
A 23,0
I 0,-1
L 26,25,16
u 29
L 22,21,48
L 20,19,64
H 23,.Ld
A 22,1
H 1,.Ld
A 24,2
H 2,.Ld
Ff
Cr .L5s,-1
b .Ld
.L5s:
CN 23,22,19
Ca
t 25,19,3
h 26,24,1
H 26,.L5u
.L5t:
A7 22,25
l 24,23,25
D 0,23,1,22
D 2,21,3,20
D 4,24,5,19
AY
i 26,1
A 23,24
c 26,.L5t
.L5u:
P 0,zr
.Ld:
M 20,19,64
Ef
M 26,25,16
C5 29,30,80
.L5N:
.size ecm_batch_inv_prefix_w15,.L5N-ecm_batch_inv_prefix_w15
.p2align 2
.type copy_n15,@function
copy_n15:
H 2,.L5w
.L5v:
ldr x8,[x1],#8
i 2,1
w 8,0,8
c 2,.L5v
.L5w:
U
.L5O:
.size copy_n15,.L5O-copy_n15
.globl ecm_batch_inv_finish_w15
.p2align 2
.type ecm_batch_inv_finish_w15,@function
ecm_batch_inv_finish_w15:
Ay
A6 528
Ct
str x8,[sp]
H 8,.L6
A 25,1
H 1,.L6
A 23,2
H 2,.L6
A 24,3
H 3,.L6
A 26,4
H 4,.L6
CN 5,6,7
D 19,7,21,6
A 22,5
Cr .L3v,-1
b .L6
.L3v:
h 8,26,2
i 26,1
neg x27,x19,lsl #3
Ac 8,19
t 20,19,3
Z 9,19,26
Ae 25,8,3
t 28,9,3
.L3w:
F 0,264
D 1,24,2,19
Ca
H 26,.L3u
CA 8
F 0,264
D 1,25,2,22
D 3,21,5,19
l 4,8,28
AY
F 0,264
l 1,23,28
F 4,8
D 2,22,3,21
A 5,19
F 24,8
AY
A7 25,27
i 26,1
Ag 28,20
b .L3w
.L3u:
CA 0
F 1,264
A 2,19
Ca
P 0,zr
.L6:
A2 528
Am
U
.L5z:
.size ecm_batch_inv_finish_w15,.L5z-ecm_batch_inv_finish_w15
.globl ecm_s2_mod_primes_w16
.p2align 2
.type ecm_s2_mod_primes_w16,@function
ecm_s2_mod_primes_w16:
A6 176
L 29,30,80
F 29,80
Ct
L 28,27,96
L 26,25,112
L 24,23,128
L 22,21,144
L 20,19,160
L 7,5,24
O 6,40
stur x4,[x29,#-32]
o 8,1,29,-16
H 8,.L4
H 3,.L4
Aw 8,29,-32
H 8,.L4
G 8,32
H 8,.L4
G 8,24
H 8,.L4
h 8,2,33
A 25,2
cmn x8,#31
j .L4
G 8,40
i 8,129
cmn x8,#128
j .L4
Aw 8,29,-16
t 21,25,3
A 10,zr
h 19,25,1
i 8,16
L 8,3,8
.L3B:
G 8,40
N 10,8
R .LG
X 27,3,10,3
A1 8,-288230376151711745
A1 9,-2
movk x9,#3071,lsl #48
Ar 8,27
N 8,9
b.hi .LG
Aw 8,29,-8
Aw 9,29,-32
A 23,zr
G 22,8
stur x10,[x29,#-24]
Ac 8,10
X 28,9,10,3
G 9,32
X 24,9,10,3
G 9,24
e 20,9,8,3
.L3x:
Aw 8,29,-8
N 23,8
R .L3A
Z 8,23,25
Aw 9,29,-16
D 1,zr,2,27
A 3,28
Cf 8,9,3
X 0,8,19,3
E2
A 8,25
.L3y:
subs x26,x8,#1
R .L3z
Z 9,0,24
ldr x8,[x22,x8,lsl #3]
D 2,27,3,28
AR 10,0,24
x 0,9,8
cinc x1,x10,hs
E2
A 8,26
b .L3y
.L3z:
A5 0,20,23,3,1
A7 22,21
b .L3x
.L3A:
Aw 10,29,-24
G 3,16
C 10,1
b .L3B
.LG:
G 8,40
N 10,8
csetm w0,lo
.L4:
M 20,19,160
M 22,21,144
M 24,23,128
M 26,25,112
M 28,27,96
M 29,30,80
A2 176
U
.L5A:
.size ecm_s2_mod_primes_w16,.L5A-ecm_s2_mod_primes_w16
.p2align 2
.type barrett_u128_q60,@function
barrett_u128_q60:
extr x8,x1,x0,#58
C7 9,8,3
C0 8,9,62
msub x8,x8,x2,x0
N 2,8
csel x9,xzr,x2,hi
Ag 8,9
N 8,2
csel x9,xzr,x2,lo
sub x0,x8,x9
U
.L5B:
.size barrett_u128_q60,.L5B-barrett_u128_q60
.globl ecm_s2_explicit_crt_modN_w16
.p2align 2
.type ecm_s2_explicit_crt_modN_w16,@function
ecm_s2_explicit_crt_modN_w16:
Ay
A6 672
h 8,2,129
A 19,0
I 0,-1
cmn x8,#128
O 7,24
L 6,5,56
L 4,3,72
L 2,1,40
j .L1
H 19,.L1
G 8,80
H 8,.L1
G 8,72
H 8,.L1
G 8,64
H 8,.L1
G 8,56
H 8,.L1
G 8,24
H 8,.L1
v 8,29,120
O 8,32
H 8,.L1
Q 20,28,29,104
v 21,29,96
CN 21,20,28
bl chk_dom15
cbnz w0,.L3D
A1 9,1
G 10,80
G 11,40
A1 8,-1152921504606846976
movk x9,#62464,lsl #48
.L3C:
H 11,.L3E
ldr x12,[x10],#8
i 11,1
A7 12,8
N 12,9
d .L3C
.L3D:
I 0,-1
.L1:
A2 672
Am
U
.L3E:
G 8,48
t 9,28,1
A 22,zr
F 23,136
L 21,20,8
t 10,8,3
t 8,28,3
str x9,[sp]
L 8,10,104
K 8,28,1
O 8,120
.L3F:
G 8,48
N 22,8
R .L3M
A 8,zr
.L3G:
N 9,8
R .L3H
A5 zr,23,8,3,1
b .L3G
.L3H:
L 22,19,88
M 20,24,56
M 22,26,72
A 25,zr
G 27,40
A 21,19
O zr,128
H 27,.L3K
.L3I:
g 19,26
g 0,21
A 23,28
g 28,22
N 0,19
j .L3J
D 1,zr,2,19
A 3,28
E2
.L3J:
ldr x9,[x24],#8
D 2,19,3,28
T 8,9,0,1
A 0,8
E2
Z 8,0,28
D 2,0,1,20
A 3,23
AR 9,0,28
F 0,136
A 28,23
CE 8,9,60
lsr x9,x9,#60
f 25,8
G 8,128
s 8,9
O 8,128
C6
F 23,136
G 10,120
i 27,1
X 8,23,28,3
AX 26,8,22
FK
M 8,10,104
A7 21,10
A7 20,8
c 27,.L3I
.L3K:
A1 8,576460752303423488
G 9,128
f 8,25
cinc x9,x9,hs
extr x2,x9,x8,#60
H 2,.L3L
G 1,24
F 0,136
A 3,28
C6
G 10,120
X 8,23,28,3
FK
.L3L:
G 22,88
G 9,32
F 0,136
M 1,2,8
A 4,28
Z 8,22,28
e 3,9,8,3
bl redc_fused_w15
G 19,96
CA 9
C 22,1
C 19,8
b .L3F
.L3M:
P 0,zr
b .L1
.L5C:
.size ecm_s2_explicit_crt_modN_w16,.L5C-ecm_s2_explicit_crt_modN_w16
.globl ecm_s2_diff_prod_ckpt_w16
.p2align 2
.type ecm_s2_diff_prod_ckpt_w16,@function
ecm_s2_diff_prod_ckpt_w16:
Ay
A6 576
A 22,0
I 0,-1
L 6,4,32
O 3,24
O 2,48
H 22,.L7
A 20,1
H 1,.L7
G 8,48
H 8,.L7
G 8,40
H 8,.L7
G 8,32
H 8,.L7
Q 28,27,29,96
A 0,7
D 19,7,21,5
D 1,28,2,27
Cr .L3Q,-1
b .L7
.L3Q:
CN 20,22,27
O 20,8
Ca
t 20,27,3
k 24,zr,23
O 21,16
.LH:
N 23,21
R .L3P
Z 8,23,27
M 9,25,40
G 21,24
e 26,9,8,3
H 21,.L3O
.L3N:
F 0,312
D 1,26,2,25
D 3,19,4,27
C4
F 1,312
F 4,56
D 0,22,2,19
D 3,28,5,27
AY
F 1,56
D 0,22,2,27
Ca
i 21,1
A7 25,20
c 21,.L3N
.L3O:
G 8,32
C 24,1
G 21,16
C 23,1
N 24,8
CF 23,21,2
d .LH
G 0,8
D 1,22,2,27
Ca
A 24,zr
b .LH
.L3P:
P 0,zr
.L7:
A2 576
Am
U
.L5D:
.size ecm_s2_diff_prod_ckpt_w16,.L5D-ecm_s2_diff_prod_ckpt_w16
.globl ecm_s2_diff_prod_w15
.p2align 2
.type ecm_s2_diff_prod_w15,@function
ecm_s2_diff_prod_w15:
A6 304
A 9,5
D 5,4,8,6
E 5,1
A 4,3
A 3,2
A 2,1
csinc x6,x5,xzr,hi
stp x8,x7,[sp]
F 1,16
A 7,9
L 29,30,272
O 28,288
F 29,272
bl ecm_s2_diff_prod_ckpt_w16
M 29,30,272
G 28,288
A2 304
U
.L5E:
.size ecm_s2_diff_prod_w15,.L5E-ecm_s2_diff_prod_w15
.p2align 2
.type mul_base_w15,@function
mul_base_w15:
AZ 29,30,-96
L 24,23,48
subs x23,x3,#6
u 29
L 22,21,64
D 21,2,22,1
L 20,19,80
D 20,3,19,0
O 27,16
L 26,25,32
d .L4g
.L3R:
E 20,3
b.ls .L4d
D 0,19,1,21
D 2,22,3,20
bl ecm_mul4_init_asm
K 8,20,4
EF 20
d .L3T
e 9,19,20,3
h 8,20,4
I 26,4
C 9,32
.L4c:
AP 8,1
w zr,9,8
W .L4c
b .Li
.L4d:
H 20,.L4f
t 8,20,1
A 9,19
.L4e:
AP 8,1
w zr,9,8
W .L4e
.L4f:
A 26,zr
b .LI
.L4g:
E 20,8
R .L3R
D 0,19,1,21
D 2,22,3,20
bl ecm_mul6_init_asm
K 8,20,6
EF 20
d .L3U
e 8,19,20,3
I 26,6
C 8,48
.L3S:
AP 23,1
w zr,8,8
W .L3S
b .Li
.L3T:
I 26,4
b .Li
.L3U:
I 26,6
.Li:
E 20,8
W .LI
K 0,19,32
K 2,22,32
A 1,21
EW
I 3,8
FY
b ecm_addmul4_asm
.LI:
K 8,26,5
N 8,20
d .L3Y
Fe
.L3V:
Ea
bl ecm_addmul6_asm
c 0,.L3X
.L3W:
K 8,26,11
K 27,26,6
C 24,48
N 8,20
C 25,48
A 26,27
d .L3Z
b .L3V
.L3X:
l 8,20,26
D 0,19,2,23
K 1,8,6
AK .L3W
.L3Y:
A 27,26
.L3Z:
K 8,27,3
N 8,20
d .L43
t 23,20,1
e 24,19,27,3
e 25,22,27,3
.L40:
Ea
bl ecm_addmul4_asm
c 0,.L42
.L41:
K 8,27,7
K 26,27,4
C 24,32
N 8,20
C 25,32
A 27,26
d .L44
b .L40
.L42:
l 8,20,27
D 0,19,2,23
K 1,8,4
AK .L41
.L43:
A 26,27
.L44:
orr x8,x26,#0x1
N 8,20
d .L48
Fe
.L45:
Ea
E4
c 0,.L47
.L46:
K 8,26,3
K 27,26,2
C 24,16
N 8,20
C 25,16
A 26,27
j .L45
b .L49
.L47:
l 8,20,26
D 0,19,2,23
K 1,8,2
AK .L46
.L48:
A 27,26
.L49:
N 27,20
d .L4a
e 0,19,27,3
X 2,22,27,3
D 1,21,3,20
C6
c 0,.L4b
.L4a:
EW
M 24,23,48
M 26,25,32
C5 29,30,96
.L4b:
t 2,20,1
l 8,20,27
A 0,19
EW
K 1,8,1
FY
b prop_c15_slow
.L5F:
.size mul_base_w15,.L5F-mul_base_w15
.p2align 2
.type prop_c15_slow,@function
prop_c15_slow:
.L4h:
N 1,2
d .L4i
X 8,0,1,3
adds x8,x8,#1
m 8,0,1,3
C 1,1
d .L4h
.L4i:
U
.L5G:
.size prop_c15_slow,.L5G-prop_c15_slow
.section ".note.GNU-stack","",@progbits
