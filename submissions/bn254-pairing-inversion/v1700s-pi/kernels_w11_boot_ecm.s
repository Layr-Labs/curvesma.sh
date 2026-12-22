.macro A a,c
mov x\a,x\c
.endm
.macro V a,c,e,f
mul x\a,x\c,x\e
umulh x\f,x\c,x\e
.endm
.macro K a,c
adcs x\a,x\a,x\c
.endm
.macro N a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro M a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro G a,c
add x\a,x\a,#\c
.endm
.macro E a,c
add x\a,sp,#\c
.endm
.macro H a,c
ldr x\a,[sp,#\c]
.endm
.macro S a,c
adds x\a,x\a,x\c
.endm
.macro Y a
adc x\a,x\a,xzr
.endm
.macro F a,c
cmp x\a,#\c
.endm
.macro C2
N 20,19,80
N 22,21,64
N 24,23,48
N 26,25,32
N 28,27,16
ldp x29,x30,[sp],#96
.endm
.macro D a,c
mov w\a,#\c
.endm
.macro Cw
adcs x26,x27,x10
adcs x27,x28,x11
adcs x28,x29,x12
adcs x29,x30,x13
adc x30,x14,xzr
.endm
.macro K2
stp x29,x30,[sp,#-96]!
M 28,27,16
mov x29,sp
M 26,25,32
M 24,23,48
M 22,21,64
.endm
.macro Q a,c,e,f
add x\a,x\c,x\e,lsl #\f
.endm
.macro P a,c
str x\a,[sp,#\c]
.endm
.macro I a,c,e
add x\a,x\c,#\e
.endm
.macro T a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro p a,c,e,f
ldr x\a,[x\c,x\e,lsl #\f]
.endm
.macro Fy
V 8,6,20,10
K 26,8
V 8,6,21,11
K 27,8
V 8,6,22,12
K 28,8
V 8,6,23,13
K 29,8
V 8,6,24,14
K 30,8
.endm
.macro C a,c,e,f
A \a,\c
A \e,\f
.endm
.macro u a,c,e,f
str x\a,[x\c,x\e,lsl #\f]
.endm
.macro O a,c
cmp x\a,x\c
.endm
.macro J a,c
cbz x\a,\c
.endm
.macro L a
b.ne \a
.endm
.macro i a,c,e,f,g
V \a,\c,\e,\f
K \g,\a
.endm
.macro v a,c
sub x\a,x\a,#\c
.endm
.macro U a,c,e
add x\a,x\c,x\e
.endm
.macro q a,c,e
mul x\a,x\c,x\e
.endm
.macro EC
ldr x10,[x8]
adds x10,x10,#1
ccmp x9,x26,#2,hs
G 9,1
str x10,[x8],#8
.endm
.macro EE a,c,e,f
adc x\a,x\a,x\c
S \e,\f
adc x\f,x\a,x\c
.endm
.macro A4 a,c
adds x\a,x\c,x\a
.endm
.macro EF
M 21,22,16
M 23,24,32
M 25,26,48
M 27,28,64
.endm
.macro Fz
N 27,28,64
N 25,26,48
N 23,24,32
N 21,22,16
.endm
.macro EZ
adcs x24,x25,x11
adcs x25,x26,x13
adc x26,x15,xzr
.endm
.macro R a,c
mov w\a,w\c
.endm
.macro Ap
bl ecm_mont_mul_w15
.endm
.macro X a,c,e
sub x\a,x\c,#\e
.endm
.macro AP
bl prop_c15_slow
.endm
.macro y a,c,e
ldr x\a,[x\c,x\e]
.endm
.macro s a,c
ldr x\a,[x\c]
.endm
.macro z a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro A8 a
add sp,sp,#\a
.endm
.macro A5 a,c
subs x\a,x\a,#\c
.endm
.macro w a,c,e
ldp x\a,x\c,[x\e]
.endm
.macro A6 a,c,e
madd x\a,x\c,x\e,x\a
.endm
.macro A3 a,c,e
str x\a,[x\c],#\e
.endm
.macro A9 a
sub sp,sp,#\a
.endm
.macro G0
i 8,7,20,10,26
i 8,7,21,11,27
i 8,7,22,12,28
i 8,7,23,13,29
i 8,7,24,14,30
Y 14
.endm
.macro A2 a,c
add x\a,x\a,x\c
.endm
.macro o a,c,e
lsl x\a,x\c,#\e
.endm
.macro A0 a
mov x\a,sp
.endm
.macro l a,c,e
O \a,\c
b.hs \e
.endm
.macro C3
bl ecm_addmul1_asm
.endm
.macro F7
i 8,6,20,11,24
i 8,6,21,13,25
i 8,6,22,15,26
Y 15
.endm
.macro CT a,c,e
ldp x\a,x\c,[sp],#\e
ret
.endm
.macro t a,c,e
A \a,\c
A \e,\c
.endm
.macro F8
V 8,6,19,9
S 25,8
Fy
Y 14
A4 15,25
adcs x25,x26,x9
.endm
.macro AG a,c,e,f
str x\a,[x\c,x\e]
G \e,\f
.endm
.macro C7 a,c
stp x\a,x\c,[x0],#16
.endm
.macro G1
S 23,8
i 8,6,20,10,24
i 8,6,21,11,25
i 8,6,22,12,26
Y 12
A4 15,23
adcs x23,x24,x9
adcs x24,x25,x10
adcs x25,x26,x11
adc x26,x12,xzr
.endm
.macro Z a,c
cbnz x\a,\c
.endm
.macro Cx
bl ecm_mod_sub_asm
.endm
.macro F9
N 20,19,96
N 22,21,80
N 24,23,64
N 26,25,48
N 28,27,32
N 29,30,16
.endm
.macro EG a,c,e,f,g,j,k
q \a,\c,\e
str x\a,[x\f,#\g]
umulh x\j,x\a,x\k
.endm
.macro Aq a,c,e
stp x\a,x\c,[sp,#\e]!
.endm
.macro Cy a,c,e,f,g,j,k
q \a,\c,\e
V \f,\a,\g,\j
adds x\k,x\c,x\f
.endm
.macro EK
s 10,8
adds x10,x10,#1
A3 10,8,8
.endm
.macro EM a,c,e,f
E \a,\c
E \e,\f
bl strip_tz_limbs
.endm
.macro C8
bl sf_mul
.endm
.macro AK a,c
ldr w\a,[sp,#\c]
.endm
.macro C9 a,c
ldp x\a,x\c,[x1],#16
.endm
.macro G2
A0 0
C 1,19,2,20
C 3,22,4,21
bl redc_fused_w15
R 0,zr
A8 512
N 20,19,48
H 28,16
N 22,21,32
ldp x29,x30,[sp],#64
.endm
.macro Ar a,c,e
add x\a,x\a,x\c,lsl #\e
.endm
.macro CU
F 10,0
cset w0,eq
.endm
.macro Ag a,c,e
stp x\a,x\a,[x\c,#\e]
.endm
.macro G3
Aq 19,20,-96
EF
M 29,30,80
T 19,20,2,0
T 21,22,2,16
T 23,24,2,32
t 25,zr,26
t 27,zr,28
t 29,zr,30
F 3,2
.endm
.macro W a
b.lo \a
.endm
.macro AE a,c
lsr x\a,x\a,x\c
.endm
.macro CW a
v 3,2
F 3,2
b.hs \a
.endm
.macro AR a,c
sub x\a,x\a,x\c
.endm
.macro G4 a,c
bl sub_limbs_inplace
P 0,\a
EM 0,\c,1,\a
.endm
.macro CA a,c
movk w\a,#\c,lsl #16
.endm
.macro AW a,c
add x\a,x\c,x\a
.endm
.macro Aw
bl sf_add
.endm
.macro CX
bl mod_add_w15
.endm
.macro h a
b.eq \a
.endm
.macro CE
K2
M 20,19,80
.endm
.macro Cz
bl ecm_addmul2_asm
.endm
.macro Ea a,c,e
V 0,16,\a,1
S \c,0
EE 1,zr,\c,\e
.endm
.macro A7 a,c,e
lsr x\a,x\c,#\e
.endm
.macro Aa a,c
add w\a,w\a,#\c
.endm
.macro C4 a,c,e
ldr x\a,[x\c],#\e
.endm
.macro E0
bl ecm_add_ip_asm
.endm
.macro EN a,c
bl chk_dom15
cbz w0,\a
D 0,\c
.endm
.macro FA
C 1,22,2,20
A 4,19
bl ecm_mont_sqr_w15
.endm
.macro A1 a,c
cmp w\a,#\c
.endm
.macro Ay a,c
str w\a,[sp,#\c]
.endm
.macro AF a,c
E 0,\a
E 1,\c
.endm
.macro G5
T 10,11,0,16
T 12,13,0,32
S 8,25
K 9,26
K 10,27
K 11,28
K 12,29
K 13,30
.endm
.macro AX a,c,e
stp x\a,x\c,[x\e]
.endm
.macro Ak a
cset x\a,hs
.endm
.macro G6
w 15,16,0
F8
Cw
V 8,7,19,9
S 25,8
G0
A4 16,25
adcs x25,x26,x9
Cw
C7 15,16
.endm
.macro AY a,c,e
adds x\a,x\c,x\e
.endm
.macro AZ a,c,e,f
madd x\a,x\c,x\e,x\f
.endm
.macro Ac a,c,e
umulh x\a,x\c,x\e
.endm
.macro FC
sbcs x6,x6,x8
sbcs x7,x7,x9
C7 6,7
.endm
.macro Ax a,c,e
ldur x\a,[x\c,#\e]
.endm
.macro G7
E 1,2736
E 4,432
E 5,240
A 0,23
bl build_gso_from_B
cbnz w0,.L1
.endm
.macro Az a,c
sub w\a,w\a,#\c
.endm
.macro FE
adcs x12,x13,x9
adc x13,x11,xzr
.endm
.macro G8
Aq 19,20,-80
EF
T 19,20,2,0
T 21,22,2,16
t 23,zr,24
t 25,zr,26
.endm
.macro G9
sub w13,w16,w24
clz x12,x12
cmp w12,w13
csel w12,w12,w13,lo
.endm
.macro EP
bl ecm_add_n_asm
.endm
.macro GA
EG 16,4,2,3,0,17,10
F 4,1
Y 17
Ea 11,5,17
V 0,16,12,1
S 6,0
.endm
.macro FF
N 20,19,80
H 27,16
N 22,21,64
.endm
.macro FG
o 23,20,1
U 24,19,8
U 25,22,8
.endm
.macro GC
p 9,23,10,3
S 8,0
u 8,23,28,3
cinc x8,x9,hs
u 8,23,10,3
.endm
.macro C5 a,c,e,f,g,j,k,m
V \a,\c,\e,\f
S \g,\a
i \a,\c,\j,\k,\m
.endm
.macro FK
str x9,[x25,x8]
G 8,8
F 8,96
.endm
.macro FM
lsl x8,x8,#6
clz x9,x9
AR 8,9
.endm
.macro Cn a,c,e,f
ldr x\a,[x\c,w\e,uxtw #\f]
.endm
.macro E1 a,c,e
ldr x\a,[x\a,x\c,lsl #\e]
.endm
.macro AC a,c,e
G \a,\c
G \e,\c
.endm
.macro CY a,c
sub w\a,w\a,w\c
.endm
.macro Ec
bl ecm_sqr_tri4_asm
.endm
.macro Ed
bl barrett_u128_q60
.endm
.macro GF
Aq 29,30,-64
P 28,16
A0 29
M 22,21,32
M 20,19,48
A9 512
.endm
.macro Ee
C 2,21,3,20
A 5,19
.endm
.macro Ef
bl ecm_addmul6_asm
.endm
.macro GG
N 24,23,96
N 26,25,80
N 28,27,64
N 29,30,48
A8 144
.endm
.macro Eg a,c,e
ldr x\a,[x\a,#32]
tbnz x\a,#\c,\e
.endm
.macro FN
sbcs x6,x6,x8
str x6,[x0]
.endm
.macro CF a,c
cneg x\a,x\c,mi
.endm
.macro d
ret
.endm
.macro Ek
S 8,0
EE 1,zr,8,17
.endm
.macro Em
C8
A 3,1
neg x2,x0
.endm
.macro AM a,c,e
adc x\a,x\c,x\e
.endm
.macro En
bl ecm_sub_ip_asm
.endm
.macro E2
bl copy_n15
.endm
.macro FP
C9 6,7
ldp x8,x9,[x2],#16
.endm
.macro GK
E 0,840
E 2,584
C 1,21,3,22
G4 576,840
H 21,576
.endm
.macro GM
E 0,584
E 2,840
C 1,22,3,21
G4 568,584
H 22,568
.endm
.macro CG a
cset w\a,hs
.endm
.macro ER a,c,e,f,g
Cy \a,\c,2,8,4,9,zr
i 8,\a,\e,\f,\g
.endm
.macro FR
C 0,24,1,21
C 2,25,3,20
.endm
.macro FT
N 29,30,80
Fz
CT 19,20,96
.endm
.macro CK a,c
lsl x\a,x\a,x\c
.endm
.macro CN a,c
adc x\a,x\c,x\a
.endm
.macro Ep
bl mul_base_fast
.endm
.macro ET a,c,e
q \a,\c,\e
umulh x\c,x\c,x\e
.endm
.macro CZ a,c,e
ccmp x\a,x\c,#\e,eq
.endm
.macro EU
A 8,0
D 0,-1
.endm
.macro FU
S 26,9
K 27,10
K 28,11
.endm
.macro GN
N 24,23,48
N 26,25,32
ldp x29,x30,[sp],#96
.endm
.macro E3 a,c
F \a,12
L \c
G 8,1
.endm
.macro Ca a,c
cneg x\a,x\c,lt
.endm
.macro Er
bl svp_score_gt
.endm
.macro FW
N 22,21,48
N 24,23,32
.endm
.macro FX
bl ecm_redc_step4_asm
.endm
.macro GP
D 8,48576
A 9,zr
movk w8,#65520,lsl #16
.endm
.macro GR
EG 16,5,2,3,8,17,10
F 5,1
Y 17
Ea 11,6,17
.endm
.macro GU
V 8,6,19,9
AY 15,25,8
Fy
Y 14
AY 25,26,9
Cw
.endm
.macro Cd a
cset w\a,eq
.endm
.macro EW a,c,e
ldr x\a,[x\c,x\a,lsl #\e]
.endm
.macro Et
C8
C 2,0,3,1
.endm
.macro FY
E 2,1792
C 3,21,4,19
.endm
.macro FZ
C 2,22,3,20
A 5,19
Ap
.endm
.macro Fa
sub sp,sp,#1,lsl #12
.endm
.macro Ce a,c
sub w\a,w\c,w\a
.endm
.macro Cf a,c,e,f
umaddl x\a,w\c,w\e,x\f
.endm
.macro Fc
add sp,sp,#1,lsl #12
.endm
.macro Fd
bl eval_Z_exact_u256
.endm
.macro Fe
bl ecm_mul6_init_asm
.endm
.macro Ff
bl ecm_mul4_init_asm
.endm
.macro Cg a,c
orr x\a,x\c,x\a
.endm
.macro C0 a,c,e
subs x\a,x\c,x\e
.endm
.macro Fg
bl ecm_sqr_tri6_asm
.endm
.macro Cp a,c,e,f
C 0,\a,1,\c
C 2,\e,3,\f
.endm
.macro Eu
C 3,22,4,19
Cx
.endm
.macro Cq a,c,e
csel x\a,x\c,x\e,eq
.endm
.macro AA a
b.hs \a
.endm
.macro CP a,c,e
ldr x\a,[x\c,#\e]
.endm
.macro E4 a,c
umulh x\a,x\c,x\a
.endm
.macro Ck a,c
adc x\a,x\a,x\c
.endm
.macro Ew
adds x8,x8,#1
.endm
.macro Fk
y 9,24,8
y 10,25,8
.endm
.macro GW
i 8,7,21,13,25
i 8,7,22,15,26
Y 15
.endm
.macro GX
C 0,3,1,4
A 2,5
C 19,5,20,4
A 21,3
.endm
.macro Fm
bl ecm_addmul4_asm
.endm
.macro GY
C5 8,6,4,9,12,5,11,13
Y 11
A4 14,12
.endm
.macro Ey a
stp xzr,xzr,[x\a]
.endm
.macro Ez a
u zr,\a,8,3
G 8,1
.endm
.macro F0
Fz
CT 19,20,80
.endm
.macro Fn
adcs x23,x24,x9
EZ
.endm
.macro F1
K 16,zr
Y 17
.endm
.macro F2
O 9,26
G 9,1
.endm
.macro GZ
D 26,48576
D 25,48576
t 24,zr,23
.endm
.macro Fp
bl ecm_csub_n_asm
.endm
.macro E5 a
ldr x\a,[sp]
.endm
.macro Cr a,c
add w\a,w\c,w\a
.endm
.macro Ae a,c
mov x\a,#\c
.endm
.macro Af a,c
cmn x\a,#\c
.endm
.macro EY a,c,e
add x\a,sp,#\c,lsl #\e
.endm
.macro Ga
EG 16,6,2,3,16,17,10
F 6,1
Y 17
.endm
.macro Fq
adds xzr,xzr,xzr
.endm
.macro Fr
subs xzr,xzr,xzr
.endm
.macro Gc
p 9,28,8,3
p 10,27,8,3
O 9,10
.endm
.macro Gd
I 1,22,256
C 2,22,3,21
A 4,19
.endm
.macro Ct a,c
mul x\a,x\a,x\c
.endm
.macro CR a,c,e
J \a,\c
J \e,\c
.endm
.macro Cu a,c,e
C 0,\a,1,\c
A 2,\e
.endm
.macro Gf
p 10,9,8,3
u 10,19,8,3
G 8,1
.endm
.macro Ft
bl flush_U_to_B
.endm
.macro F3 a,c
stp x\a,x\a,[sp,#\c]
.endm
.macro Fu
bl mul_base_w15
.endm
.macro Gg
U 8,21,19
E 9,32
Q 10,9,8,3
.endm
.macro Gk
Et
C 0,23,1,25
Aw
C 23,0,25,1
.endm
.macro Gm
V 8,6,19,9
S 23,8
F7
A4 27,23
.endm
.macro C1 a,c,e
sub x\a,x\c,x\e
.endm
.macro E6 a,c
J 3,\a
C4 \c,1,8
.endm
.macro F4 a,c,e,f
y \a,\c,\e
mvn x\a,x\a
S \f,\a
.endm
.macro Gn
w 6,7,0
ldp x8,x9,[x1],#16
.endm
.macro Gp
C4 13,11,8
A5 12,1
A3 13,10,8
.endm
.macro E7 a,c
lsl x\a,x\c,x\a
.endm
.macro E8 a
clz x\a,x\a
.endm
.macro Gq
z 10,11,0,16
z 12,13,0,32
.endm
.macro Gr
R 6,24
bl lincomb_shr_abs
.endm
.macro Gu
C 0,20,2,22
bl prop_carry
.endm
.macro F5 a
cinc x\a,x\a,hs
.endm
.macro Gw
T 10,11,1,0
T 12,13,1,16
.endm
.macro Gx
Q 10,19,9,3
sub x8,x9,x8
.endm
.macro E9 a,c
lsr x\a,x\a,#\c
.endm
.macro F6 a
cneg x\a,x8,ge
.endm
.macro Am a,c,e
H \a,\c
J \a,\e
.endm
.macro EA a,c,e
M \a,\c,\e
E \a,\e
.endm
.macro Fw a,c,e
clz x\a,x\c
neg w\e,w\e
CY \e,\a
.endm
.macro Gy
N 20,19,128
N 22,21,112
.endm
.macro Gz
C8
C 2,23,3,20
bl sf_div
.endm
.macro K0
K 6,8
K 7,9
C7 6,7
v 4,1
.endm
.macro C6 a,c,e
asr x\a,x\c,#\e
.endm
.macro K1 a,c
strh w\a,[sp,#\c]
bl svp_heap_sift_down
.endm
.macro Fx a
F 8,12
L \a
A 8,zr
.endm
.file	"boot_w10_kernels.c"
.text
.macro _A z0
.globl \z0
.type \z0,%function
\z0:
.endm
.macro _F z0
.globl \z0
.type \z0,%function
\z0:
.endm
_A boot_prered_lll_w10
CE
Fa
A9 416
R 28,3
C 23,0,8,zr
D 17,-10
E 9,2736
D 10,10
P 2,136
.L0H:
C4 11,1,8
J 11,.L0I
F 11,0
CF 12,11
clz x13,x12
A7 14,12,53
A7 16,12,54
add w15,w13,w17
Ce 13,10
E7 15,12
F 14,0
lsr x14,x12,x13
csel x12,x12,x15,ne
csel w15,wzr,w13,ne
F 16,0
csel x14,x12,x14,eq
csel w12,w15,w13,eq
F 11,0
Ca 11,14
b .L0v
.L0I:
D 12,48576
CA 12,65520
.L0v:
U 13,9,8
G 8,16
F 8,576
AX 11,12,13
L .L0H
H 11,136
D 10,53
D 13,10
E 14,432
R 21,zr
R 22,zr
clz x8,x11
R 12,zr
D 15,19
eor w9,w8,#0x3f
F 8,10
CY 13,8
CY 10,9
D 16,2
D 17,20
Cq 8,zr,10
lsr x10,x11,x13
A1 9,53
E7 8,11
I 9,14,8
D 0,99
P 9,120
I 9,14,200
D 26,480
P 9,32
csel x14,x10,x8,hi
X 27,29,48
D 9,-36
D 10,432
Ay zr,60
Ay 28,132
P 23,168
M 14,13,8
.L1I:
cmp w21,w28
AA .L0e
A1 22,191
b.hi .L0e
Am 8,136,.L1q
madd w8,w12,w9,w10
A1 12,12
csel w8,w8,wzr,lo
add w8,w8,w13
M 14,8,152
b .L2K
.L1q:
D 8,48576
movk w8,#65520,lsl #16
M zr,8,152
.L2K:
A 8,zr
E 9,3312
.L2c:
A 10,zr
.L2d:
O 8,10
Cd 11
u 11,9,10,3
G 10,1
E3 10,.L2d
G 9,96
F 8,12
L .L2c
A1 12,13
N 2,3,152
csinc x8,x15,xzr,eq
Cq 9,17,16
A1 12,14
Cq 20,0,8
D 8,100
E 1,2736
E 4,432
E 5,240
A 0,23
Ay 12,28
Cq 19,8,9
bl build_gso_from_B
cbnz w0,.L1
clz x8,x20
D 11,-10
clz x9,x19
add w10,w8,w11
Cr 11,9
R 15,zr
E7 10,20
Aa 22,1
D 13,1
E 20,432
D 12,192
Ay zr,148
P 10,104
D 10,10
Ce 8,10
P 8,96
lsl x8,x19,x11
P 8,88
sub w8,w10,w9
P 8,80
.L2e:
cmp w21,w28
AA .Lg
A1 22,191
b.hi .Lg
subs w14,w13,#1
Ay 22,196
Ay 21,180
P 13,200
P 14,184
b.lt .LK
D 8,96
E 9,3312
Cf 21,14,26,23
Cf 24,14,8,9
R 2,13
Cf 25,13,8,9
H 8,120
Cf 9,13,12,8
Cf 22,14,12,8
A 8,14
P 9,216
.L2f:
Cf 9,2,12,20
A 3,8
Q 26,9,8,4
s 0,26
J 0,.Le
CP 1,26,8
cmn w1,#54
b.lt .Le
F 0,0
CF 8,0
cmn w1,#54
L .L2g
F 0,0
Ae 9,-1
cneg x19,x9,ge
Ae 9,1
movk x9,#32,lsl #48
l 8,9,.L2j
b .Le
.L2g:
cmn w1,#28
cset w9,lt
b.lt .L2h
A1 1,1
b.ge .L0q
cbz w1,.L6W
.L2h:
mvn w10,w1
D 11,1
E7 10,11
neg w11,w1
AW 8,10
AE 8,11
.L2i:
F 0,0
Ca 19,8
J 19,.Le
cbz w9,.Lu
.L2j:
A 8,zr
D 10,134217727
Ae 11,2251799813685247
D 12,268435454
Ae 13,4503599627370495
.L2k:
y 9,24,8
A2 9,10
O 9,12
b.hi .Lu
y 9,25,8
A2 9,11
l 9,13,.Lu
G 8,8
F 8,96
L .L2k
F 19,1
h .L6X
Af 19,1
L .L7m
A 8,zr
.L6V:
Fk
AW 9,10
FK
L .L6V
b .LH
.L6W:
R 9,zr
b .L2i
.L6X:
A 8,zr
.L7l:
Fk
sub x9,x10,x9
FK
L .L7l
b .LH
.L7m:
A 8,zr
.L7n:
Fk
msub x9,x9,x19,x10
FK
L .L7n
.LH:
F 19,0
A 23,3
P 2,208
CF 8,19
A7 10,8,54
clz x9,x8
J 10,.L7o
D 10,10
Ce 9,10
AE 8,9
b .LJ
.L7o:
A7 10,8,53
Z 10,.L7u
D 10,-10
Cr 10,9
CK 8,10
D 10,10
Ce 9,10
b .LJ
.L7u:
R 9,zr
.LJ:
F 19,0
R 20,9
Ca 19,8
A 3,20
neg x2,x19
Aw
F 23,1
AX 0,1,26
b.lt .L0p
P 23,112
A 26,23
H 23,216
A 28,22
.L7v:
T 2,3,28,-8
C 0,19,1,20
C8
A 3,1
T 8,1,23,-8
neg x2,x0
A 0,8
Aw
A5 26,1
z 0,1,23,-8
AC 23,16,28
L .L7v
N 13,2,200
D 15,1
AK 28,132
H 23,168
E 20,432
H 14,184
H 3,112
D 12,192
.Le:
X 8,3,1
v 24,96
v 22,192
v 21,480
Z 3,.L2f
.LK:
smaddl x8,w13,w12,x20
E 20,240
R 24,28
add x9,x20,w14,sxtw #4
R 28,15
A 21,13
add x8,x8,w14,sxtw #4
w 19,22,9
w 25,26,8
M 9,8,40
C 0,25,1,26
C 2,25,3,26
C8
C 2,19,3,22
add x21,x20,w21,sxtw #4
C8
A 2,0
w 0,8,21
A 3,1
A 1,8
M 8,0,64
Aw
F 0,1
b.lt .L1
C 23,0,20,1
P 26,216
N 1,0,80
C 2,23,3,20
P 25,112
C8
C 25,0,26,1
A 2,19
N 1,0,96
A 3,22
Em
C 0,25,1,26
Aw
tbnz x0,#63,.L0i
H 13,200
H 23,168
E 20,432
AK 21,180
AK 22,196
D 26,480
Aa 13,1
R 15,28
R 28,24
b .Lf
.Lu:
R 20,zr
.L7C:
AK 22,196
D 26,480
cbz w15,.L7D
E 1,3312
C 0,23,25,3
A 24,2
Ft
cbnz w0,.L1
C 2,24,3,25
Ay zr,148
.L7D:
F 19,0
Cf 8,2,26,23
A 9,zr
CF 10,19
A 12,21
D 17,40
E8 10
CY 10,20
A 11,8
Aa 10,252
.L7E:
AZ 13,3,26,23
A6 13,9,17
Eg 13,63,.L7G
A 13,zr
.L7F:
y 14,12,13
AG 14,27,13,8
F 13,40
L .L7F
b .L7I
.L7G:
A 13,zr
D 14,1
.L7H:
F4 15,12,13,14
AG 14,27,13,8
CG 14
F 13,40
L .L7H
.L7I:
D 14,4
D 13,-320
.L0J:
Cn 15,27,14,3
Z 15,.L0K
adds w13,w13,#64
Az 14,1
L .L0J
b .L0L
.L0K:
Fw 14,15,13
.L0L:
Cf 14,2,26,23
A6 14,9,17
Eg 14,63,.L0N
A 14,zr
.L0M:
y 15,11,14
AG 15,27,14,8
F 14,40
L .L0M
b .L0P
.L0N:
A 14,zr
D 15,1
.L0O:
F4 16,11,14,15
AG 15,27,14,8
CG 15
F 14,40
L .L0O
.L0P:
D 15,4
D 14,-320
.L0Q:
Cn 16,27,15,3
Z 16,.L0R
adds w14,w14,#64
Az 15,1
L .L0Q
cbz w13,.L0d
R 14,zr
b .L0S
.L0R:
Fw 15,16,14
cbz w13,.L0T
.L0S:
cmp w13,w10
D 0,-1
b.gt .Lh
A1 14,317
b.gt .Lh
b .L0d
.L0T:
A1 14,317
b.gt .L1
.L0d:
G 9,1
AC 12,40,11
F 9,12
L .L7E
lsr w10,w20,#6
A 9,zr
R 11,20
neg x12,x19
E 20,432
ubfiz x10,x10,#3,#32
.L0U:
A 13,zr
tbnz x19,#63,.L0W
t 17,zr,16
C 0,zr,14,21
A 15,10
.L0V:
E9 0,1
C4 1,14,8
mvn w2,w11
lsl x3,x1,x11
AE 0,2
Cg 0,3
y 3,8,15
ET 2,0,19
S 2,13
AM 13,0,17
C0 17,3,2
A 0,1
subs x16,x17,x16
str x16,[x8,x15]
G 15,8
cset w17,lo
O 3,2
cinc x16,x17,lo
F 15,40
A 17,zr
L .L0V
b .L0Y
.L0W:
t 15,zr,16
C 17,zr,14,10
.L0X:
E9 17,1
y 0,21,13
mvn w1,w11
G 13,8
lsl x2,x0,x11
AE 17,1
Cg 17,2
y 2,8,14
q 1,17,12
S 15,2
umulh x17,x17,x12
F5 16
S 15,1
str x15,[x8,x14]
G 14,8
AM 15,16,17
F 14,40
C 17,0,16,zr
L .L0X
.L0Y:
G 9,1
AC 8,40,21
F 9,12
L .L0U
N 2,3,152
G7
AK 21,180
H 13,200
R 15,zr
Aa 22,1
b .Lf
.L0i:
H 8,184
D 9,96
E 10,3312
sxtw x28,w8
H 8,200
sxtw x24,w8
smaddl x8,w28,w9,x10
smaddl x9,w24,w9,x10
A 10,zr
.L0j:
y 11,9,10
y 12,8,10
str x11,[x8,x10]
AG 12,9,10,8
F 10,96
L .L0j
H 0,112
H 1,216
C 2,19,3,22
Gz
N 3,2,64
C 25,0,26,1
C 0,19,1,22
Gz
F 0,1
b.lt .L1
H 8,40
H 11,112
A 19,25
AX 0,1,21
AX 23,20,8
H 8,200
A1 8,2
H 8,48
AX 25,26,8
b.lt .L0l
E 9,432
D 10,192
smaddl x8,w28,w10,x9
smaddl x9,w24,w10,x9
H 10,184
.L0k:
w 11,12,9
A5 10,1
w 14,13,8
stp x11,x12,[x8],#16
stp x14,x13,[x9],#16
L .L0k
H 8,200
H 11,112
A1 8,10
b.hi .L0n
.L0l:
D 8,192
D 10,208
H 9,32
smull x8,w24,w8
P 19,208
smaddl x23,w24,w10,x9
Ar 8,28,4
X 28,24,11
U 24,9,8
.L0m:
T 21,22,23,-8
A 0,11
T 19,20,24,-8
A 25,11
H 1,216
C 2,21,3,22
Em
A 0,19
H 19,208
A 1,20
Aw
C 2,0,3,1
z 0,1,23,-8
C 0,19,1,26
Et
C 0,21,1,22
Aw
adds x28,x28,#1
z 0,1,24,-8
A 11,25
AC 23,192,24
W .L0m
.L0n:
H 13,200
H 8,184
AK 9,148
A1 13,1
csel w13,w8,w13,gt
AK 8,60
A1 9,126
Aa 8,1
Ay 8,60
b.le .L0o
H 23,168
E 1,3312
C 19,13,0,23
Ft
AK 28,132
AK 21,180
D 26,480
AK 22,196
cbnz w0,.L1
N 2,3,152
G7
Ay zr,148
R 15,zr
Aa 22,1
E 20,432
A 13,19
b .Lf
.L0o:
Aa 9,1
AK 28,132
H 23,168
AK 21,180
AK 22,196
D 15,1
Ay 9,148
E 20,432
D 26,480
.Lf:
A1 13,12
Aa 21,1
D 12,192
b.lt .L2e
b .Lg
.L0p:
H 13,200
H 14,184
D 15,1
E 20,432
D 12,192
b .LK
.L0q:
A1 1,256
D 8,256
A 19,0
csel w20,w1,w8,lo
b .L7C
.Lg:
cbz w15,.L0r
E 1,3312
A 0,23
Ft
cbnz w0,.L1
.L0r:
AK 12,28
N 14,13,8
D 15,19
D 16,2
D 17,20
Aa 12,1
D 0,99
D 9,-36
A1 12,15
D 10,432
L .L1I
.L0e:
AK 8,60
A1 22,191
ccmp w21,w28,#2,ls
bfi w8,w21,#16,#16
csinv w0,w8,wzr,lo
b .Lh
.L1:
D 0,-1
.Lh:
Fc
A8 416
C2
d
.L7J:
.type build_gso_from_B,@function
build_gso_from_B:
CE
Fa
A9 2912
EY 10,1,12
A 8,zr
D 9,192
G 10,600
D 11,40
D 12,480
E 13,88
D 14,10
D 15,74
A 16,0
M 4,5,24
M 2,3,40
.L0s:
AZ 2,8,9,10
C 17,zr,4,16
AZ 3,8,12,0
.L0t:
AZ 5,17,11,3
Eg 5,63,.L0w
A 6,zr
.L0u:
y 7,4,6
AG 7,13,6,8
F 6,40
L .L0u
b .L0y
.L0w:
A 6,zr
D 7,1
.L0x:
F4 19,4,6,7
AG 7,13,6,8
CG 7
F 6,40
L .L0x
.L0y:
Q 6,2,17,4
R 19,zr
D 20,3
.L0z:
add w7,w20,#1
Cn 21,13,7,3
Z 21,.L0A
Az 19,64
Az 20,1
cmn w19,#320
L .L0z
D 7,48576
A 5,zr
CA 7,65520
b .L0F
.L0A:
clz x22,x21
sub w7,w19,w22
add w23,w7,#256
cmn w23,#10
b.lt .L0B
A7 23,21,53
J 23,.L0C
sub w19,w14,w22
lsr x19,x21,x19
b .L0f
.L0B:
H 20,88
Ce 19,22
Az 19,266
E7 19,20
b .L0f
.L0C:
cmn w19,#256
L .L0D
A 19,zr
b .L0E
.L0D:
Cn 19,13,20,3
C1 20,15,22
AE 19,20
.L0E:
sub w20,w22,#10
E7 20,21
orr x19,x19,x20
.L0f:
F 5,0
Aa 7,266
Ca 5,19
.L0F:
G 17,1
G 4,40
AX 5,7,6
E3 17,.L0t
G 16,480
F 8,12
L .L0s
I 8,1,8
A 9,zr
P 8,8
EY 8,1,12
G 8,600
G 8,104
P 8,72
.L0G:
add x8,x9,x9,lsl #1
P 9,16
E 9,3544
H 21,8
A 22,zr
Q 10,9,8,5
E 9,2392
add x8,x9,x8,lsl #5
M 8,10,56
.L0Z:
H 20,72
GZ
D 19,6
CA 26,65520
CA 25,65520
P 21,80
.L10:
T 27,28,21,-8
T 2,3,20,-104
C 0,27,1,28
Et
C 0,24,1,26
Aw
T 2,3,20,-8
C 24,0,26,1
C 0,27,1,28
Gk
A5 19,1
AC 21,16,20
L .L10
N 9,8,56
H 21,80
G 21,96
Ar 8,22,4
Ar 9,22,4
G 22,1
F 22,6
AX 24,26,8
AX 23,25,9
L .L0Z
H 9,16
H 8,72
G 9,1
G 8,192
F 9,12
P 8,72
L .L0G
EY 8,1,12
D 9,1
E 28,3544
G 8,600
E 21,2392
F3 zr,64
G 8,104
P 9,56
P 8,16
.L11:
H 19,16
A 22,zr
.L12:
H 27,72
GZ
D 20,6
CA 26,65520
CA 25,65520
P 19,80
.L13:
U 8,28,27
T 2,3,19,-104
w 0,1,8
Et
C 0,24,1,26
Aw
U 8,21,27
C 24,0,26,1
ldp x0,x8,[x8]
T 2,3,19,-8
A 1,8
Gk
A5 20,1
AC 27,16,19
L .L13
H 20,64
D 8,192
E 27,88
N 0,1,40
A 2,24
madd x8,x20,x8,x27
A 3,26
Q 19,8,22,4
C8
C 2,23,3,25
Aw
D 8,192
AX 0,1,19
H 9,56
madd x8,x22,x8,x27
H 19,80
G 22,1
O 22,9
G 19,192
Ar 8,20,4
AX 0,1,8
L .L12
H 8,64
G 8,1
P 8,64
F 8,12
H 8,56
G 8,1
P 8,56
H 8,72
G 8,96
P 8,72
L .L11
N 9,8,24
D 10,48576
A 20,zr
CA 10,65520
D 27,192
I 19,9,8
G 8,8
M 19,8,56
.L14:
D 8,12
A 9,19
.L15:
A5 8,1
stur xzr,[x9,#-8]
str w10,[x9],#16
L .L15
E 8,88
A6 8,20,27
Ar 8,20,4
w 21,22,8
J 20,.L1v
H 26,56
A 25,zr
M 19,20,72
.L16:
E 8,88
A 28,26
A6 8,20,27
H 27,64
A 20,25
Ar 8,25,4
w 23,24,8
J 25,.L18
.L17:
T 0,1,28,-8
T 2,3,27,-8
C8
A 2,0
T 0,8,19,-8
A 3,1
A 1,8
Em
C 0,23,1,24
Aw
C 23,0,24,1
A5 20,1
AC 27,16,28
G 19,16
L .L17
.L18:
N 8,9,24
D 27,192
H 20,80
C 0,23,1,24
A6 8,20,27
Ar 9,25,4
w 2,3,9
Q 19,8,25,4
bl sf_div
C 2,23,3,24
AX 0,1,19
Em
C 0,21,1,22
Aw
G 25,1
H 19,72
C 21,0,22,1
O 25,20
G 26,192
L .L16
.L1v:
H 8,32
F 21,1
D 10,48576
G 19,192
CA 10,65520
Ar 8,20,4
G 20,1
ccmp x20,#12,#4,ge
AX 21,22,8
L .L14
F 21,1
csetm w0,lt
Fc
A8 2912
C2
d
.L7O:
.type flush_U_to_B,@function
flush_U_to_B:
str x30,[sp,#-32]!
M 20,19,16
Fa
A9 1952
EY 13,1,12
A 8,zr
D 9,40
D 10,480
A0 11
D 12,24
G 13,1664
A 14,0
.L1w:
AZ 16,8,10,0
C 15,zr,2,14
AZ 17,8,12,13
.L1x:
AZ 3,15,9,16
Eg 3,63,.L1z
A 3,zr
.L1y:
y 4,2,3
AG 4,11,3,8
F 3,40
L .L1y
b .L1B
.L1z:
A 3,zr
D 4,1
.L1A:
F4 5,2,3,4
AG 4,11,3,8
CG 4
F 3,40
L .L1A
.L1B:
D 4,4
D 3,-320
.L1C:
Cn 5,11,4,3
Z 5,.L1D
adds w3,w3,#64
Az 4,1
L .L1C
b .L1E
.L1D:
Fw 4,5,3
.L1E:
strh w3,[x17,x15,lsl #1]
G 15,1
G 2,40
E3 15,.L1x
G 14,480
Fx .L1w
D 9,96
.L1F:
AZ 11,8,9,1
EY 12,1,12
A 10,zr
G 12,1664
.L1G:
p 14,11,10,3
J 14,.L1K
F 14,0
A 13,zr
cneg x14,x14,mi
E8 14
.L1H:
ldrh w15,[x12,x13]
cbz w15,.L1J
CY 15,14
Az 15,251
cmn w15,#315
W .L1e
.L1J:
G 13,2
F 13,24
L .L1H
.L1K:
G 10,1
G 12,24
E3 10,.L1G
Fx .L1F
A0 9
D 10,96
.L1L:
C 11,zr,12,9
.L1M:
A 13,zr
.L1N:
AG zr,12,13,8
F 13,40
L .L1N
G 11,1
G 12,40
F 11,12
L .L1M
AZ 12,8,10,1
C 11,zr,13,0
.L1O:
p 14,12,11,3
J 14,.L19
A 15,zr
neg x16,x14
C 17,13,2,9
.L1P:
F 14,0
b.le .L1R
t 3,zr,4
A 5,zr
.L1Q:
y 6,17,3
y 19,2,3
q 7,6,14
S 4,19
F5 5
umulh x6,x6,x14
S 4,7
AG 4,2,3,8
AM 4,5,6
F 3,40
A 5,zr
L .L1Q
b .L1T
.L1R:
t 3,zr,4
t 6,zr,5
.L1S:
y 7,17,3
y 20,2,3
ET 19,7,16
S 19,4
AM 4,7,6
C0 6,20,19
subs x5,x6,x5
AG 5,2,3,8
cset w6,lo
O 20,19
cinc x5,x6,lo
F 3,40
A 6,zr
L .L1S
.L1T:
G 15,1
AC 2,40,17
F 15,12
L .L1P
.L19:
G 11,1
G 13,480
E3 11,.L1O
G 9,480
Fx .L1L
A0 9
.L1a:
C 10,zr,11,9
A 12,0
.L1b:
A 13,zr
.L1c:
y 14,11,13
AG 14,12,13,8
F 13,40
L .L1c
G 10,1
AC 12,40,11
F 10,12
L .L1b
A 10,zr
.L1d:
O 8,10
Cd 11
u 11,1,10,3
G 10,1
E3 10,.L1d
AC 0,480,9
F 8,12
G 1,96
L .L1a
R 0,zr
b .L1f
.L1e:
D 0,-1
.L1f:
Fc
A8 1952
N 20,19,16
ldr x30,[sp],#32
d
.L7K:
.type sf_mul,@function
sf_mul:
GP
CR 0,.L0g,2
F 0,0
add w11,w3,w1
CF 8,0
F 2,0
CF 9,2
q 10,9,8
E4 8,9
extr x8,x8,x10,#53
eor x10,x2,x0
A7 9,8,54
F 9,0
cset w9,ne
lsr x9,x8,x9
D 8,53
cinc w8,w8,ne
F 10,0
Cr 8,11
cneg x9,x9,lt
.L0g:
C 0,9,1,8
d
.L7L:
.type sf_add,@function
sf_add:
J 0,.L9
J 2,.L1g
R 8,3
cmp w1,w3
b.ge .L1h
R 11,1
C 9,2,10,0
b .L1i
.L1g:
C 2,0,3,1
b .L9
.L1h:
R 11,8
R 8,1
C 9,0,10,2
C 2,0,3,1
.L1i:
Ce 11,8
A1 11,56
b.gt .L9
neg x12,x10
F 10,0
AE 12,11
lsr x11,x10,x11
csneg x10,x11,x12,ge
A4 9,10
h .L1j
F 9,0
CF 10,9
A7 12,10,54
clz x11,x10
J 12,.L1k
D 12,10
Ce 11,12
AE 10,11
Cr 8,11
b .L0h
.L1j:
D 3,48576
A 2,zr
CA 3,65520
b .L9
.L1k:
A7 12,10,53
Z 12,.L0h
Az 11,10
CK 10,11
CY 8,11
.L0h:
F 9,0
R 3,8
Ca 2,10
.L9:
C 0,2,1,3
d
.L7M:
.type sf_div,@function
sf_div:
GP
CR 0,.LN,2
F 0,0
CF 10,0
F 2,0
CF 9,2
O 10,9
csel x11,x9,xzr,hs
CG 8
AR 10,11
D 11,6
.L1l:
lsl x10,x10,#9
subs w11,w11,#1
udiv x12,x10,x9
msub x10,x12,x9,x10
orr x8,x12,x8,lsl #9
L .L1l
A7 9,8,54
D 11,-53
sub w12,w1,w3
F 9,0
eor x9,x2,x0
cset w10,ne
lsr x10,x8,x10
D 8,-54
csel w8,w11,w8,ne
F 9,0
Cr 8,12
Ca 9,10
.LN:
C 0,9,1,8
d
.L7N:
_A boot_svp_score_w10
CE
A9 1584
C 21,4,22,3
A 8,zr
I 16,0,248
E 12,72
E 13,328
P 6,8
P 5,64
M 1,2,32
.L1m:
F 8,12
h .L1X
M 16,8,48
A 15,zr
Ae 8,-2305843009213693952
.L1n:
F 15,48
h .L1t
T 4,17,16,-224
Ax 3,16,-232
C6 0,17,63
cmp x17,x17,asr #63
CZ 3,0,0
CZ 4,0,0
h .L1o
F 17,0
F6 17
b .L1p
.L1o:
Ax 0,16,-240
F 17,0
F6 3
cmp x17,x0,asr #63
Cq 17,0,3
.L1p:
T 4,0,16,16
CP 3,16,8
str x17,[x12,x15]
A7 6,3,32
C6 5,0,63
cmp x4,x0,asr #63
R 4,5
CZ 0,5,0
CZ 6,4,0
h .L1r
F 0,0
F6 17
b .L1s
.L1r:
s 17,16
F 0,0
extr x17,x3,x17,#32
F6 3
cmp x0,x17,asr #63
csel x17,x17,x3,eq
.L1s:
AG 17,13,15,8
G 16,40
b .L1n
.L1t:
H 8,56
D 9,96
E 10,424
N 4,5,32
A 15,zr
AZ 16,8,9,10
I 17,16,24
I 0,16,48
I 3,16,72
.L1u:
F 15,3
h .L1W
t 26,zr,23
t 27,zr,24
t 28,zr,7
t 25,zr,6
A 19,zr
.L1U:
F 26,48
h .L1V
y 20,4,26
y 30,12,26
y 11,5,26
y 1,13,26
G 26,8
q 10,30,20
smulh x9,x30,x20
smulh x2,x30,x11
A4 23,10
Ct 30,11
CN 27,9
smulh x8,x1,x20
mul x20,x1,x20
A4 24,30
q 14,1,11
CN 28,2
smulh x11,x1,x11
A4 7,20
CN 25,8
A4 6,14
CN 19,11
b .L1U
.L1V:
extr x20,x27,x23,#40
extr x23,x28,x24,#40
extr x7,x25,x7,#40
extr x6,x19,x6,#40
u 20,16,15,3
G 5,48
u 23,17,15,3
G 4,48
u 7,0,15,3
u 6,3,15,3
G 15,1
b .L1u
.L1W:
N 16,8,48
G 8,1
G 16,480
b .L1m
.L1X:
H 19,64
A 20,zr
E 23,424
.L1Y:
F 20,1152
h .L1Z
U 0,23,20
C 4,22,5,21
I 1,0,24
I 2,0,48
I 3,0,72
A 6,19
Fd
G 20,96
G 19,32
b .L1Y
.L1Z:
D 9,1
A 8,zr
E 25,328
D 23,12
P 9,16
D 24,96
E 26,424
.L20:
F 8,12
h .L2u
AZ 9,8,24,26
H 20,16
M 9,8,24
.L21:
F 20,12
h .L2t
AZ 9,20,24,26
R 3,zr
M 9,20,40
.L22:
A1 3,2
h .L2s
H 1,24
H 2,40
E 0,72
Ay 3,56
bl svp_vec_addsub
R 8,23
H 9,64
E 0,72
sxtw x8,w8
C 4,22,5,21
add w19,w23,#1
Q 6,9,8,5
E 8,72
I 1,8,24
I 2,8,48
I 3,8,72
Fd
R 23,19
.L23:
F 20,11
h .L2r
G 20,1
sxtw x8,w23
H 9,64
AZ 28,20,24,26
R 27,zr
Aa 23,2
Q 19,9,8,5
.L2q:
A1 27,2
h .L23
AF 328,72
A 2,28
R 3,27
bl svp_vec_addsub
E 0,328
I 1,25,24
I 2,25,48
I 3,25,72
C 4,22,5,21
A 6,19
Fd
Aa 27,1
G 19,32
b .L2q
.L2r:
AK 3,56
H 8,32
H 20,48
Aa 3,1
b .L22
.L2s:
G 20,1
b .L21
.L2t:
H 9,16
AC 8,1,9
P 9,16
b .L20
.L2u:
H 22,64
R 24,zr
R 21,zr
E 25,72
.L2v:
A1 21,1024
h .L2A
A1 24,127
b.gt .L2x
add w20,w24,#1
strh w21,[x25,w24,sxtw #1]
.L2w:
subs w8,w24,#1
b.lt .L2z
lsr w26,w8,#1
ldrh w19,[x25,w24,uxtw #1]
A 0,22
ldrh w22,[x25,w26,uxtw #1]
R 1,19
R 2,22
Er
cbz w0,.L2y
strh w19,[x25,w26,uxtw #1]
strh w22,[x25,w24,uxtw #1]
H 22,64
R 24,26
b .L2w
.L2x:
ldrh w1,[sp,#72]
A 0,22
R 2,21
Er
cbz w0,.LO
E 1,72
A 0,22
D 2,128
K1 21,72
b .LO
.L2y:
H 22,64
.L2z:
R 24,20
.LO:
Aa 21,1
b .L2v
.L2A:
sbfiz x8,x24,#1,#32
sub w19,w24,#1
D 21,127
E 22,72
X 20,8,2
tbnz w21,#31,.L2C
.L2B:
ldrh w9,[x22,x20]
H 10,8
E 1,72
H 0,64
ldrh w8,[sp,#72]
R 2,19
strh w8,[x10,w21,uxtw #1]
K1 9,72
Az 21,1
Az 19,1
v 20,2
tbz w21,#31,.L2B
.L2C:
R 0,23
A8 1584
C2
d
.L7T:
.type eval_Z_exact_u256,@function
eval_Z_exact_u256:
A9 336
M 22,21,304
A 22,zr
EA 29,30,240
M 28,27,256
M 26,25,272
M 24,23,288
M 20,19,320
M 6,0,8
M 4,5,48
M 2,3,32
P 1,24
.L2D:
F 22,3
h .L2E
N 8,9,16
D 7,1
E1 8,22,3
E1 9,22,3
C6 10,8,63
C6 11,9,63
AY 12,9,8
smulh x25,x9,x8
AM 13,11,10
C0 14,8,9
Ac 15,12,14
sbc x10,x10,x11
q 2,12,14
madd x10,x12,x10,x15
N 11,15,32
q 24,9,8
E1 11,22,3
E1 15,22,3
AZ 23,13,14,10
C6 12,11,63
C6 16,15,63
AY 17,15,11
smulh x9,x11,x15
AM 10,16,12
C0 13,11,15
o 6,24,1
Ac 14,17,13
sbc x8,x12,x16
P 6,64
q 12,11,15
madd x8,x17,x8,x14
AZ 28,10,13,8
H 8,48
extr x9,x9,x12,#63
q 10,17,13
Ar 8,22,4
M 12,9,88
w 27,19,8
M 2,10,72
H 10,56
C 0,27,1,19
Ar 10,22,4
w 21,20,10
C 4,21,5,20
bl signed_mul_lo_carry
Ac 8,23,27
extr x24,x25,x24,#63
sbfx x25,x25,#62,#1
C6 26,23,63
N 6,12,72
Ac 9,21,24
H 2,64
C 4,21,5,20
R 7,zr
A6 8,23,19
q 10,23,27
A6 9,21,25
A6 8,26,27
A4 10,12
q 11,21,24
A6 9,20,24
CN 8,28
S 10,0
A 0,27
Ck 8,1
A 1,19
O 10,11
sbc x28,x8,x9
bl signed_mul_lo_carry
Ac 9,21,23
N 12,13,88
Ac 8,24,27
A6 9,21,26
A6 8,24,19
q 11,21,23
q 10,24,27
A6 9,20,23
adds x11,x11,x12,lsl #1
A6 8,25,27
smulh x12,x28,x28
Ck 9,13
A4 10,11
CN 8,9
cmn x10,x0
mul x9,x28,x28
Ck 8,1
mul x10,x8,x8
smulh x8,x8,x8
S 9,10
CN 8,12
F 9,1
csinc x10,x9,xzr,hi
F 8,0
csinc x9,x9,xzr,ne
csel x9,x10,x9,eq
X 10,29,32
u 9,10,22,3
X 9,29,56
u 8,9,22,3
G 22,1
b .L2D
.L2E:
T 11,12,29,-32
A 9,zr
T 15,14,29,-56
t 8,zr,10
F3 zr,136
Ac 0,12,11
F3 zr,120
F3 zr,104
q 16,14,11
q 13,12,11
E4 11,14
S 16,0
Ac 1,15,12
q 17,15,14
mul x12,x15,x12
E4 14,15
CG 15
A4 11,1
CG 0
S 11,17
cinc x17,x0,hs
A4 12,16
K 11,15
z 13,12,29,-88
E 13,104
AM 12,14,17
z 11,12,29,-72
Ax 11,29,-16
X 12,29,88
.L2F:
F 9,32
h .L2G
y 14,12,9
q 15,11,14
E4 14,11
S 15,8
AG 15,13,9,8
AM 8,14,10
A 10,zr
b .L2F
.L2G:
Ax 11,29,-40
t 9,zr,10
A 13,zr
P 8,136
E 8,104
X 12,29,88
.L2H:
F 9,32
h .L2I
y 14,12,9
U 16,8,9
G 9,8
CP 17,16,8
q 15,11,14
S 10,17
E4 14,11
F5 13
A4 15,10
str x15,[x16,#8]
AM 10,13,14
A 13,zr
b .L2H
.L2I:
H 8,136
orr x8,x8,x10
J 8,.L2J
Ae 8,-1
Ae 9,-1
Ae 10,-1
Ae 11,-1
b .L2L
.L2J:
N 8,9,104
N 10,11,120
.L2L:
H 12,8
N 20,19,320
N 22,21,304
N 24,23,288
AX 8,9,12
z 10,11,12,16
N 26,25,272
N 28,27,256
N 29,30,240
A8 336
d
.L7U:
.type svp_vec_addsub,@function
svp_vec_addsub:
A 8,zr
.L2M:
F 8,4
h .L25
A 9,zr
.L2N:
F 9,24
h .L24
y 10,2,9
y 11,1,9
A1 3,0
cneg x10,x10,ne
AW 10,11
AG 10,0,9,8
b .L2N
.L24:
G 8,1
AC 0,24,1
G 2,24
b .L2M
.L25:
d
.L7P:
.type svp_score_gt,@function
svp_score_gt:
and x8,x2,#0xffff
and x9,x1,#0xffff
D 10,3
add x8,x0,x8,lsl #5
add x9,x0,x9,lsl #5
.L26:
Cn 11,8,10,3
Cn 12,9,10,3
O 11,12
L .L27
Az 10,1
cmn w10,#1
h .LP
b .L26
.L27:
AA .LP
D 0,1
d
.LP:
w 10,13,9
w 11,12,8
ldp x14,x9,[x9,#16]
O 11,10
ldp x10,x8,[x8,#16]
CZ 12,13,0
CZ 10,14,0
CZ 8,9,0
and w8,w1,#0xffff
and w9,w2,#0xffff
ccmp w9,w8,#2,eq
cset w0,lo
d
.L7Q:
.type svp_heap_sift_down,@function
svp_heap_sift_down:
Aq 29,30,-80
M 24,23,32
R 23,zr
A0 29
M 22,21,48
A 21,0
M 20,19,64
R 19,2
A 20,1
P 25,16
.L28:
sxtw x22,w23
D 25,1
R 24,23
bfi x25,x22,#1,#63
cmp w25,w19
b.ge .L29
ldrh w2,[x20,x22,lsl #1]
ldrh w1,[x20,x25,lsl #1]
A 0,21
Er
A1 0,0
csel w24,w23,w25,eq
.L29:
sbfiz x8,x23,#1,#32
add w25,w8,#2
cmp w25,w19
b.ge .L2a
ldrh w2,[x20,w24,sxtw #1]
ldrh w1,[x20,w25,sxtw #1]
A 0,21
Er
A1 0,0
csel w24,w24,w25,eq
.L2a:
cmp w24,w23
h .L2b
ldrh w8,[x20,w24,sxtw #1]
ldrh w9,[x20,x22,lsl #1]
R 23,24
strh w8,[x20,x22,lsl #1]
strh w9,[x20,w24,sxtw #1]
b .L28
.L2b:
N 20,19,64
H 25,16
FW
CT 29,30,80
.L7R:
.type signed_mul_lo_carry,@function
signed_mul_lo_carry:
negs x8,x4
ngc x9,x5
A1 7,0
csel x9,x5,x9,eq
csel x8,x4,x8,eq
F 9,0
cneg x8,x8,lt
ET 10,8,6
Ca 11,10
F 10,0
csetm x10,ne
C0 12,10,8
sbc x10,x10,xzr
F 9,0
csel x8,x12,x8,lt
F 1,0
and x9,x10,x9,asr #63
Ca 12,0
ET 13,12,2
F 13,0
csetm x14,ne
C0 15,14,12
sbc x14,x14,xzr
F 1,0
cneg x13,x13,lt
and x14,x14,x1,asr #63
csel x12,x15,x12,lt
cmn x13,x11
adcs x10,x12,xzr
cinc x11,x14,hs
AY 0,10,8
AM 1,11,9
d
.L7S:
.addrsig
.text
.align 4
_F ecm_mul6_init_asm
G3
W .L2m
.L2l:
C9 6,7
GU
V 8,7,19,9
AY 16,25,8
G0
AY 25,26,9
Cw
C7 15,16
CW .L2l
.L2m:
E6 .L55,6
GU
A3 15,0,8
.L55:
z 25,26,0,0
z 27,28,0,16
z 29,30,0,32
FT
.align 4
_F ecm_addmul6_asm
G3
W .L5O
.L68:
C9 6,7
G6
CW .L68
.L5O:
E6 .L76,6
s 15,0
F8
Cw
A3 15,0,8
.L76:
T 8,9,0,0
G5
z 8,9,0,0
Gq
Ak 0
FT
.align 4
_F ecm_mul4_init_asm
G8
F 3,2
W .L7g
.L7f:
C9 6,7
V 8,6,19,9
AY 27,23,8
F7
AY 23,24,9
EZ
V 8,7,19,9
AY 28,23,8
i 8,7,20,11,24
GW
C7 27,28
AY 23,24,9
EZ
CW .L7f
.L7g:
E6 .L7h,6
V 8,6,19,9
AY 27,23,8
F7
A3 27,0,8
AY 23,24,9
EZ
.L7h:
z 23,24,0,0
z 25,26,0,16
F0
.align 4
_F ecm_addmul4_asm
G8
F 3,2
W .L7j
.L7i:
C9 6,7
w 27,28,0
Gm
Fn
C5 8,7,19,9,23,20,11,24
GW
A4 28,23
C7 27,28
Fn
CW .L7i
.L7j:
E6 .L7k,6
s 27,0
Gm
A3 27,0,8
Fn
.L7k:
T 8,9,0,0
T 10,11,0,16
S 8,23
K 9,24
K 10,25
K 11,26
z 8,9,0,0
z 10,11,0,16
Ak 0
F0
.align 4
_F ecm_addmul2_asm
T 4,5,2,0
t 12,zr,13
F 3,2
W .L6z
.L6y:
C9 6,7
w 14,15,0
GY
FE
C5 8,7,4,9,12,5,11,13
Y 11
A4 15,12
C7 14,15
FE
CW .L6y
.L6z:
E6 .L6A,6
s 14,0
GY
A3 14,0,8
FE
.L6A:
T 8,9,0,0
S 8,12
K 9,13
z 8,9,0,0
Ak 0
d
.align 4
_F ecm_addmul1_asm
t 4,zr,5
F 3,2
W .L6C
.L6B:
C9 6,7
w 8,9,0
V 10,6,2,11
V 12,7,2,13
S 10,4
K 12,11
AM 4,13,zr
adds xzr,x5,#-1
K 8,10
K 9,12
Ak 5
stp x8,x9,[x0],#16
CW .L6B
.L6C:
E6 .L6D,6
s 8,0
V 10,6,2,11
S 10,4
AM 4,11,zr
adds xzr,x5,#-1
K 8,10
Ak 5
A3 8,0,8
.L6D:
s 8,0
S 4,5
Ak 6
S 8,4
str x8,[x0]
AM 0,6,zr
d
.align 4
_F ecm_add_n_asm
Fq
A7 4,3,1
J 4,.L6F
.L6E:
FP
K0
Z 4,.L6E
.L6F:
tbz x3,#0,.L6G
s 6,1
s 8,2
K 6,8
str x6,[x0]
.L6G:
Ak 0
d
.align 4
_F ecm_add_ip_asm
Fq
A7 4,2,1
J 4,.L6I
.L6H:
Gn
K0
Z 4,.L6H
.L6I:
tbz x2,#0,.L6J
s 6,0
s 8,1
K 6,8
str x6,[x0]
.L6J:
Ak 0
d
.align 4
_F ecm_sub_ip_asm
Fr
A7 4,2,1
J 4,.L6L
.L6K:
Gn
FC
v 4,1
Z 4,.L6K
.L6L:
tbz x2,#0,.L6M
s 6,0
s 8,1
FN
.L6M:
cset x0,lo
d
.align 4
_F ecm_csub_n_asm
C 5,0,10,1
A 11,4
Fr
A7 12,4,1
J 12,.L6O
.L6N:
FP
FC
v 12,1
Z 12,.L6N
.L6O:
tbz x4,#0,.L6P
s 6,1
s 8,2
FN
.L6P:
sbcs xzr,x3,xzr
AA .LG
A7 12,11,1
J 12,.L6R
.L6Q:
ldp x6,x7,[x10],#16
stp x6,x7,[x5],#16
v 12,1
Z 12,.L6Q
.L6R:
tbz x11,#0,.LG
s 6,10
str x6,[x5]
.LG:
d
.align 4
_F ecm_redc_m6_asm
T 4,5,0,0
T 6,7,0,16
T 8,9,0,32
Gw
T 14,15,1,32
GA
EE 1,zr,6,17
Ea 13,7,17
V 0,16,14,1
Ek
A6 9,16,15
A2 9,17
GR
V 0,16,12,1
S 7,0
EE 1,zr,7,17
V 0,16,13,1
Ek
A6 9,16,14
A2 9,17
Ga
Ea 11,7,17
V 0,16,12,1
Ek
A6 9,16,13
A2 9,17
EG 16,7,2,3,24,17,10
F 7,1
Y 17
V 0,16,11,1
Ek
A6 9,16,12
A2 9,17
EG 16,8,2,3,32,17,10
F 8,1
Y 17
A6 9,16,11
A2 9,17
q 16,9,2
str x16,[x3,#40]
d
.align 4
_F ecm_redc_m4_asm
T 4,5,0,0
T 6,7,0,16
Gw
GA
EE 1,zr,6,17
A6 7,16,13
A2 7,17
GR
A6 7,16,12
A2 7,17
Ga
A6 7,16,11
A2 7,17
q 16,7,2
str x16,[x3,#24]
d
.file	"w11_ecm_kernels.c"
.text
_A ecm_mont_mul_karat_w10
CE
A9 1072
X 8,5,33
P 3,24
Af 8,31
AA .L6S
D 0,-1
b .Lp
.L6S:
s 8,2
C 20,2,24,0
D 0,-1
tbz w8,#0,.Lp
H 9,24
Ct 8,9
Af 8,1
L .Lp
o 26,5,1
C 19,5,28,1
F 5,22
P 4,16
AA .L6T
E 0,32
C 1,24,2,28
A 3,19
Ep
F 19,6
AA .Lj
t 21,zr,23
b .L5k
.L6T:
A7 22,19,1
E 0,32
C 1,24,2,28
sub x23,x19,x19,lsr #1
E 21,32
A 3,22
Ep
and x25,x19,#0x3e
Q 27,28,22,3
A 3,23
Q 0,21,25,3
Q 21,24,22,3
C 2,27,1,21
P 0,8
Ep
X 0,29,136
C 1,24,2,21
A 3,22
EP
A 21,0
E 0,808
C 1,28,2,27
A 3,22
EP
cmp x23,x19,lsr #1
A 27,0
b.ls .L6U
p 8,24,25,3
F 21,0
p 9,28,25,3
X 10,29,136
A2 8,21
A2 9,27
u 8,10,22,3
ccmp x8,#0,#0,ne
E 8,808
Cd 21
F 27,0
u 9,8,22,3
ccmp x9,#0,#0,ne
Cd 27
.L6U:
E 0,544
X 1,29,136
E 2,808
C 3,23,28,22
E 22,544
Ep
J 21,.L4U
Q 0,22,23,3
E 1,808
A 2,23
E0
A 24,0
J 27,.LQ
.L2n:
E 8,544
X 1,29,136
A 2,23
Q 0,8,23,3
E0
AW 24,0
.LQ:
F 27,0
o 8,23,4
E 22,544
ccmp x21,#0,#4,ne
E 0,544
E 1,32
A 2,25
o 21,23,1
cinc x9,x24,ne
str x9,[x22,x8]
E 23,32
En
J 0,.Li
O 25,21
b.hi .Li
E 8,544
.L2o:
p 9,8,25,3
X 10,9,1
u 10,8,25,3
Z 9,.Li
O 25,21
G 25,1
W .L2o
.Li:
H 1,8
E 0,544
A 2,21
En
orr x8,x21,#0x1
p 9,22,21,3
C1 10,26,28
A2 8,28
E 1,544
cmp x8,x19,lsl #1
Q 8,23,28,3
AR 9,0
u 9,22,21,3
csinc x21,x10,x21,hi
C 0,8,2,21
E0
U 9,21,28
cmp x9,x19,lsl #1
AA .Lj
J 0,.Lj
E 8,32
Ar 8,9,3
G 9,1
.L2p:
EC
W .L2p
.Lj:
E 25,32
t 23,zr,24
Q 8,25,19,3
I 27,19,6
I 28,19,7
I 22,8,48
.L2O:
Q 21,25,24,3
H 2,24
E 3,544
C 1,20,0,21
bl ecm_redc_m6_asm
E 2,544
C 0,21,1,20
A 3,19
Ef
J 0,.L05
U 8,27,24
A 9,28
O 8,26
A 8,22
AA .L05
.L5j:
EC
W .L5j
CU
.L05:
I 8,24,11
I 21,24,6
AW 23,0
O 8,19
G 28,6
G 22,48
A 24,21
W .L2O
.L5k:
I 8,21,3
l 8,19,.L5m
E 8,32
H 2,24
E 3,544
Q 22,8,21,3
C 1,20,0,22
bl ecm_redc_m4_asm
E 2,544
C 0,22,1,20
A 3,19
Fm
H 24,16
J 0,.L06
U 8,19,21
G 8,4
l 8,26,.L06
Gg
I 9,8,5
I 8,10,32
.L5l:
EC
W .L5l
CU
.L06:
AW 23,0
G 21,4
b .L5n
.L5m:
H 24,16
.L5n:
I 8,21,1
l 8,19,.L5p
E 9,32
H 14,24
E 2,544
Q 0,9,21,3
w 13,12,20
EW 8,9,3
C 1,20,3,19
s 10,0
q 11,10,14
q 9,13,11
P 11,544
A6 8,12,11
Ac 12,13,11
cmn x9,x10
Ck 8,12
Ct 8,14
P 8,552
Cz
J 0,.L07
U 8,19,21
G 8,2
l 8,26,.L07
Gg
I 9,8,3
I 8,10,16
.L5o:
EC
W .L5o
CU
.L07:
AW 23,0
G 21,2
.L5p:
l 21,19,.L5s
E 22,32
H 9,24
A 1,20
Q 0,22,21,3
A 3,19
s 8,0
q 2,8,9
C3
U 8,19,21
F 0,0
G 8,1
ccmp x8,x26,#2,ne
AA .L5r
U 8,21,19
Q 10,22,8,3
I 9,8,2
I 8,10,8
.L5q:
EC
W .L5q
CU
.L5r:
AW 23,0
.L5s:
E 8,32
C 0,24,2,20
Q 1,8,19,3
C 3,23,4,19
Fp
R 0,zr
.Lp:
A8 1072
C2
d
.L4U:
A 24,zr
Z 27,.L2n
b .LQ
.L7Z:
_A ecm_lehmer_gcd_w10
X 8,3,33
Af 8,31
AA .L4V
D 0,-1
d
.L4V:
CE
A9 1104
C 20,3,19,2
A 8,zr
E 9,840
E 10,584
.L4W:
p 11,0,8,3
p 12,1,8,3
u zr,19,8,3
u 11,9,8,3
u 12,10,8,3
G 8,1
O 20,8
L .L4W
E 9,840
A 8,20
X 28,9,8
.L4X:
Q 10,9,8,3
ldur x10,[x10,#-8]
Z 10,.L4Y
A5 8,1
L .L4X
.L4Y:
E 10,584
A 9,20
P 8,576
X 27,10,8
.L4Z:
Q 11,10,9,3
ldur x11,[x11,#-8]
Z 11,.L50
A5 9,1
L .L4Z
Z 8,.L08
b .Ld
.L50:
P 9,568
J 8,.L53
J 9,.L08
E 0,840
EM 1,576,25,840
A 22,0
E 0,584
EM 1,568,26,584
H 21,576
O 22,0
csel x24,x22,x0,lo
H 22,568
F 21,1
b.hi .L09
F 22,2
AA .L09
.L3:
J 21,.L5D
J 22,.L5F
H 8,840
H 9,584
.L51:
O 8,9
h .L6o
C1 10,9,8
C0 11,8,9
rbit x12,x10
rbit x13,x11
E8 12
E8 13
AE 10,12
AE 11,13
csel x8,x8,x11,ls
csel x9,x10,x9,ls
b .L51
.L08:
E 9,840
.L52:
C4 10,9,8
A5 8,1
A3 10,19,8
L .L52
b .Ld
.L53:
J 9,.Ld
A 8,zr
E 10,584
.L54:
p 11,10,8,3
u 11,19,8,3
G 8,1
O 9,8
L .L54
b .Ld
.L09:
o 8,20,2
A 10,zr
D 16,59
str x24,[sp]
G 8,8
P 8,24
.L0a:
H 8,24
O 10,8
h .L5N
J 21,.L56
X 8,21,1
p 9,25,8,3
FM
I 14,8,64
b .L57
.L56:
A 14,zr
.L57:
P 10,32
J 22,.L58
X 8,22,1
p 9,26,8,3
FM
I 15,8,64
b .L59
.L58:
A 15,zr
.L59:
O 14,15
csel x10,x14,x15,hi
O 21,22
csel x23,x21,x22,hi
F 10,65
W .L3
X 8,10,64
A7 11,8,6
l 11,21,.L5a
p 8,25,11,3
b .L5b
.L5a:
A 8,zr
.L5b:
and w12,w10,#0x3f
cbz w12,.L5e
I 9,11,1
l 9,21,.L5c
EW 9,25,3
b .L5d
.L5c:
A 9,zr
.L5d:
neg w13,w12
AE 8,10
CK 9,13
Cg 8,9
.L5e:
l 11,22,.L5f
p 9,26,11,3
cbnz w12,.L5g
b .L0b
.L5f:
A 9,zr
cbz w12,.L0b
.L5g:
G 11,1
l 11,22,.L5h
EW 11,26,3
b .L5i
.L5h:
A 11,zr
.L5i:
neg w12,w12
AE 9,10
lsl x10,x11,x12
Cg 9,10
.L0b:
O 8,9
L .L5u
O 21,22
L .L0c
A 8,22
J 22,.Lx
.L5t:
Gc
L .L0c
v 8,1
J 8,.Lx
b .L5t
.L5u:
H 10,840
H 11,584
A 5,zr
M 15,14,8
E 15,584
E 14,840
A 25,zr
R 24,zr
D 26,1
D 4,1
.L5v:
tbnz w10,#0,.L5x
rbit x12,x10
G9
F 10,0
csel w12,w13,w12,eq
AE 10,12
AE 8,12
.L5w:
CK 26,12
CK 25,12
orr x13,x8,x10
Cr 24,12
J 13,.Lq
b .L5A
.L5x:
tbnz w11,#0,.L5y
rbit x12,x11
G9
F 11,0
csel w12,w13,w12,eq
AE 11,12
AE 9,12
b .L5z
.L5y:
C0 12,8,9
AA .L5B
AR 9,8
AR 11,10
AR 25,4
E9 9,1
E9 11,1
AR 26,5
D 12,1
.L5z:
CK 4,12
CK 5,12
Cr 24,12
.L5A:
orr x12,x9,x11
J 12,.Lq
A1 24,59
W .L5v
b .Lq
.L5B:
AR 10,11
A7 8,12,1
AR 4,25
E9 10,1
AR 5,26
D 12,1
b .L5w
.Lq:
O 22,21
b.ls .L5Z
Q 8,14,21,3
C1 9,23,21
.L5C:
A5 9,1
A3 zr,8,8
L .L5C
.L5Z:
O 21,22
b.ls .L61
Q 8,15,22,3
C1 9,23,22
.L60:
A5 9,1
A3 zr,8,8
L .L60
.L61:
AF 312,840
E 2,584
A 3,23
Gr
A 22,0
P 0,48
AF 56,840
E 2,584
C 3,23,4,25
A 5,26
Gr
A 21,0
P 0,40
J 22,.L62
EM 0,312,1,48
.L62:
E5 24
E 25,840
E 26,584
J 21,.L63
EM 0,56,1,40
.L63:
Am 21,48,.L64
X 8,21,1
E 9,312
E1 9,8,3
FM
G 8,64
b .L65
.L0c:
b.ls .L6i
GK
b .L6j
.L64:
A 8,zr
.L65:
N 15,14,8
D 16,59
Am 22,40,.L66
X 9,22,1
E 10,56
E1 10,9,3
lsl x9,x9,#6
E8 10
AR 9,10
G 9,64
Z 21,.L67
b .Lv
.L66:
A 9,zr
J 21,.Lv
.L67:
E 10,840
E 11,312
A 12,21
.L69:
Gp
L .L69
.Lv:
C0 10,23,21
b.ls .L6b
Q 11,25,21,3
.L6a:
A5 10,1
A3 zr,11,8
L .L6a
.L6b:
J 22,.L6d
E 10,584
E 11,56
A 12,22
.L6c:
Gp
L .L6c
.L6d:
C0 10,23,22
b.ls .L6f
Q 11,26,22,3
.L6e:
A5 10,1
A3 zr,11,8
L .L6e
.L6f:
CR 21,.L3,22
AW 8,9
U 9,15,14
l 8,9,.L6g
H 10,32
R 8,zr
b .L6m
.L6g:
O 21,22
L .Lw
A 8,21
J 21,.Lz
.L6h:
Gc
L .Lw
v 8,1
J 8,.Lz
b .L6h
.L6i:
GM
.L6j:
H 10,32
D 16,59
CR 21,.L3,22
b .L6n
.Lw:
b.ls .L6k
GK
b .L6l
.L6k:
GM
.L6l:
F 21,0
H 10,32
D 16,59
ccmp x22,#0,#4,ne
Cd 8
.L6m:
tbnz w8,#0,.L3
.L6n:
F 21,1
G 10,1
b.hi .L0a
F 22,1
b.hi .L0a
b .L3
.L6o:
D 21,1
str x8,[x19]
b .Lc
.L5D:
J 22,.L5H
A 8,zr
E 9,584
.L5E:
Gf
O 22,8
L .L5E
A 21,22
b .Lc
.Lx:
A 21,22
J 22,.Lc
.L5F:
A 8,zr
E 9,840
.L5G:
Gf
O 21,8
L .L5G
b .Lc
.L5H:
A 21,zr
.Lc:
R 0,zr
CR 24,.Ls,21
A7 8,24,6
o 10,20,3
and w9,w24,#0x3f
D 12,64
neg x11,x24,lsr #6
X 13,20,1
sub x14,x10,x8,lsl #3
and x10,x24,#0x3f
CY 12,9
v 14,8
.L5I:
l 13,8,.L5J
A 15,zr
b .Lr
.L5J:
U 16,11,13
l 16,21,.L5K
y 15,19,14
cbnz w9,.L5L
b .Lr
.L5K:
A 15,zr
cbz w9,.Lr
.L5L:
J 16,.Ly
U 16,11,13
v 16,1
l 16,21,.L5M
U 16,19,14
ldur x16,[x16,#-8]
b .Ly
.L5M:
A 16,zr
.Ly:
CK 15,10
AE 16,12
Cg 15,16
.Lr:
u 15,19,13,3
v 13,1
v 14,8
Af 13,1
L .L5I
.Ld:
R 0,zr
.Ls:
A8 1104
C2
d
.Lz:
A 22,zr
b .L3
.L5N:
D 0,-1
b .Ls
.L8g:
.type trim_len,@function
trim_len:
J 1,.LA
X 8,0,8
.L5P:
p 9,8,1,3
Z 9,.LA
A5 1,1
L .L5P
.LA:
A 0,1
d
.L8h:
.type strip_tz_limbs,@function
strip_tz_limbs:
Aq 29,30,-32
M 20,19,16
A 19,1
ldr x1,[x1]
t 8,zr,9
A0 29
.L5Q:
O 1,9
h .L5R
p 10,0,9,3
Z 10,.L5S
G 9,1
v 8,64
b .L5Q
.L5R:
t 0,zr,20
b .L5T
.L5S:
rbit x9,x10
E8 9
C0 20,9,8
h .L5U
A 2,20
bl rshift_limbs
.L5T:
str x0,[x19]
.L5U:
A 0,20
N 20,19,16
CT 29,30,32
.L8i:
.type sub_limbs_inplace,@function
sub_limbs_inplace:
t 8,zr,9
.L5V:
O 3,8
h .L5W
p 10,2,8,3
p 11,0,8,3
A4 9,10
CG 10
subs x9,x11,x9
u 9,0,8,3
ngcs xzr,x10
G 8,1
cset w9,lo
b .L5V
.L5W:
F 9,0
cset w8,ne
tbz w8,#0,.LB
.L5X:
l 3,1,.LB
p 8,0,3,3
F 8,0
X 9,8,1
u 9,0,3,3
Cd 8
G 3,1
tbnz w8,#0,.L5X
.LB:
b trim_len
.L8j:
.type lincomb_shr_abs,@function
lincomb_shr_abs:
J 3,.LC
A9 288
C6 11,5,63
C6 12,4,63
t 9,zr,10
A 8,zr
E 13,8
P 30,272
.L5Y:
p 14,1,8,3
p 17,2,8,3
Ac 15,14,4
q 16,14,4
madd x14,x14,x12,x15
Ac 15,17,5
A4 9,16
q 7,17,5
CN 10,14
A6 15,17,11
AY 14,9,7
u 14,13,8,3
G 8,1
AM 9,10,15
O 3,8
C6 10,9,63
L .L5Y
E 8,8
u 9,8,3,3
tbz x10,#63,.L6q
I 9,3,1
E 11,8
F 9,1
D 9,1
csinc x10,x9,x3,ls
.L6p:
s 12,11
mvn x12,x12
A4 12,9
CG 9
A5 10,1
A3 12,11,8
L .L6p
.L6q:
D 10,64
H 11,8
R 9,6
CY 10,6
G 8,8
C 12,3,13,0
.L6r:
lsr x14,x11,x9
C4 11,8,8
A5 12,1
lsl x15,x11,x10
Cg 14,15
A3 14,13,8
L .L6r
H 30,272
X 8,0,8
A8 288
.L6s:
p 9,8,3,3
Z 9,.LC
A5 3,1
L .L6s
.LC:
A 0,3
d
.L8k:
.type mul_base_fast,@function
mul_base_fast:
A9 112
M 24,23,64
A 23,1
F 3,6
M 22,21,80
A 21,2
M 20,19,96
C 19,3,20,0
EA 29,30,16
M 28,27,32
M 26,25,48
W .L6u
Cp 20,21,23,19
Fe
o 22,19,1
I 8,19,6
D 26,6
.L6t:
l 8,22,.LD
Ez 20
b .L6t
.L6u:
F 19,3
b.ls .L6w
Cp 20,21,23,19
Ff
o 22,19,1
I 8,19,4
D 26,4
.L6v:
l 8,22,.LD
Ez 20
b .L6v
.L6w:
o 22,19,1
C 8,20,9,22
J 9,.L6Y
.L6x:
A3 zr,8,8
v 9,1
Z 9,.L6x
.L6Y:
A 26,zr
.LD:
o 24,26,3
I 27,19,6
A 25,20
.L6Z:
I 8,26,5
l 8,19,.L70
U 0,25,24
U 2,23,24
C 1,21,3,19
Ef
A 3,0
U 1,27,26
Gu
G 26,6
AC 23,48,25
b .L6Z
.L70:
P 21,8
A 27,zr
U 28,23,24
U 21,25,24
.L71:
I 8,26,3
l 8,19,.L72
H 1,8
U 0,21,27
U 2,28,27
A 3,19
Fm
G 26,4
A 3,0
A 0,20
U 1,26,19
A 2,22
bl prop_carry
G 27,32
b .L71
.L72:
U 8,23,24
U 9,25,24
U 10,19,26
H 21,8
U 25,8,27
U 24,9,27
I 23,10,1
.L73:
I 8,26,1
l 8,19,.L74
C 0,24,1,21
C 2,25,3,19
Cz
A 3,0
I 1,23,1
Gu
AC 26,2,23
AC 24,16,25
b .L73
.L74:
l 26,19,.L75
s 2,25
C 0,24,1,21
A 3,19
C3
A 3,0
Cu 20,23,22
F9
A8 112
b prop_carry
.L75:
F9
A8 112
d
.L8l:
.type prop_carry,@function
prop_carry:
J 3,.Lt
l 1,2,.Lt
Q 8,0,1,3
I 9,1,1
.L77:
EK
W .Lt
O 9,2
G 9,1
W .L77
.Lt:
d
.L8m:
.type rshift_limbs,@function
rshift_limbs:
cmp x1,x2,lsr #6
b.ls .LE
A7 9,2,6
and w10,w2,#0x3f
C1 8,1,9
cbz w10,.L7d
Q 12,0,9,3
D 11,64
and x9,x2,#0x3f
Ce 10,11
A 13,0
I 11,12,8
D 12,1
.L78:
l 12,8,.L7a
T 14,15,11,-8
G 11,8
G 12,1
AE 14,9
CK 15,10
Cg 14,15
A3 14,13,8
b .L78
.LE:
J 1,.L79
A3 zr,0,8
v 1,1
b .LE
.L79:
A 0,zr
d
.L7a:
Q 10,0,1,3
ldur x10,[x10,#-8]
lsr x9,x10,x9
Q 10,0,8,3
stur x9,[x10,#-8]
.LF:
A 9,8
.L7b:
l 9,1,.L7c
u zr,0,9,3
G 9,1
b .L7b
.L7c:
A 1,8
b trim_len
.L7d:
C 10,0,11,8
J 11,.LF
.L7e:
p 12,10,9,3
v 11,1
A3 12,10,8
Z 11,.L7e
b .LF
.L8n:
.addrsig
.text
.align 4
_F ecm_sqr_dbl_diag_asm
J 2,.L7A
t 3,zr,4
.L7B:
C4 5,1,8
w 6,7,0
mul x8,x5,x5
umulh x9,x5,x5
o 10,6,1
orr x10,x10,x3
extr x11,x7,x6,#63
A7 3,7,63
adds xzr,x4,#-1
adcs x6,x10,x8
adcs x7,x11,x9
Ak 4
C7 6,7
A5 2,1
L .L7B
.L7A:
d
.align 4
_F ecm_sqr_tri6_asm
Aq 19,20,-80
EF
T 2,3,1,0
T 4,5,1,16
T 6,7,1,32
V 19,2,3,8
V 20,2,4,9
V 21,2,5,10
V 22,2,6,11
V 23,2,7,24
S 20,8
K 21,9
K 22,10
K 23,11
Y 24
V 8,3,4,12
V 9,3,5,13
V 10,3,6,14
V 11,3,7,25
S 21,8
K 22,9
K 23,10
K 24,11
Y 25
S 22,12
K 23,13
K 24,14
Y 25
V 8,4,5,12
V 9,4,6,13
V 10,4,7,26
S 23,8
K 24,9
K 25,10
Y 26
S 24,12
K 25,13
Y 26
V 8,5,6,12
V 9,5,7,27
S 25,8
K 26,9
Y 27
S 26,12
Y 27
V 8,6,7,28
S 27,8
Y 28
T 8,9,0,8
T 10,11,0,24
T 12,13,0,40
T 14,15,0,56
T 16,17,0,72
S 8,19
K 9,20
K 10,21
K 11,22
K 12,23
K 13,24
K 14,25
K 15,26
K 16,27
K 17,28
z 8,9,0,8
z 10,11,0,24
z 12,13,0,40
z 14,15,0,56
z 16,17,0,72
Ak 0
F0
.align 4
_F ecm_mod_sub_asm
C 5,0,10,4
Fr
A7 11,4,1
J 11,.L7t
.L7s:
FP
FC
v 11,1
Z 11,.L7s
.L7t:
tbz x4,#0,.L7r
s 6,1
s 8,2
FN
.L7r:
AA .LI
Fq
A7 11,10,1
J 11,.L7q
.L7p:
w 6,7,5
ldp x8,x9,[x3],#16
K 6,8
K 7,9
stp x6,x7,[x5],#16
v 11,1
Z 11,.L7p
.L7q:
tbz x10,#0,.LI
s 6,5
s 8,3
K 6,8
str x6,[x5]
.LI:
d
.align 4
.align 4
_F ecm_sqr_tri4_asm
w 2,3,1
T 4,5,1,16
V 6,2,3,12
V 7,2,4,13
V 8,2,5,9
S 7,12
K 8,13
Ck 9,zr
V 12,3,4,13
V 14,3,5,10
S 8,12
K 9,14
Y 10
S 9,13
Y 10
V 12,4,5,11
S 10,12
Y 11
T 12,13,0,8
T 14,15,0,24
T 16,17,0,40
S 12,6
K 13,7
K 14,8
K 15,9
K 16,10
K 17,11
Ak 2
z 12,13,0,8
z 14,15,0,24
z 16,17,0,40
A 0,2
d
.align 4
_F ecm_redc_step4_asm
Aq 19,20,-80
EF
w 23,24,0
T 25,26,0,16
w 5,6,1
T 7,8,1,16
Cy 19,23,2,13,5,14,zr
i 13,19,6,15,24
i 13,19,7,16,25
i 13,19,8,17,26
AM 27,17,zr
S 24,14
K 25,15
K 26,16
K 27,zr
adc x28,xzr,xzr
Cy 20,24,2,13,5,14,zr
i 13,20,6,15,25
i 13,20,7,16,26
K 27,16
Y 28
S 25,14
K 26,15
K 27,zr
Y 28
Cy 21,25,2,13,5,14,zr
i 13,21,6,15,26
K 27,15
Y 28
S 26,14
K 27,zr
Y 28
Cy 22,26,2,13,5,14,zr
K 27,14
Y 28
C 23,27,24,28
t 25,zr,26
V 13,6,22,14
S 23,13
K 24,14
Y 25
C5 13,7,21,14,23,22,15,24
K 25,15
Y 26
S 24,14
K 25,zr
Y 26
C5 13,8,20,14,23,21,15,24
i 13,8,22,16,25
Ck 26,16
S 24,14
K 25,15
Y 26
AC 0,32,1
A5 3,4
h .LL
F 3,2
W .L7x
.L7w:
C9 6,7
w 15,16,0
V 8,6,19,9
G1
C5 8,7,19,9,23,20,10,24
i 8,7,21,11,25
i 8,7,22,12,26
Y 12
A4 16,23
adcs x23,x24,x9
adcs x24,x25,x10
adcs x25,x26,x11
AM 26,12,zr
C7 15,16
CW .L7w
.L7x:
J 3,.LL
s 6,1
s 15,0
V 8,6,19,9
G1
A3 15,0,8
.LL:
w 13,14,0
T 15,16,0,16
S 13,23
K 14,24
K 15,25
K 16,26
Ak 2
AX 13,14,0
z 15,16,0,16
A 0,2
F0
.align 4
_F ecm_redc_step6_asm
Aq 19,20,-96
EF
M 29,30,80
w 25,26,0
T 27,28,0,16
T 29,30,0,32
w 4,5,1
T 6,7,1,16
ER 19,25,5,10,26
i 8,19,6,11,27
i 8,19,7,12,28
T 14,15,1,32
i 8,19,14,13,29
i 8,19,15,16,30
Y 16
FU
K 29,12
K 30,13
K 16,zr
adc x17,xzr,xzr
ER 20,26,5,10,27
i 8,20,6,11,28
i 8,20,7,12,29
i 8,20,14,13,30
K 16,13
Y 17
S 27,9
K 28,10
K 29,11
K 30,12
F1
ER 21,27,5,10,28
i 8,21,6,11,29
i 8,21,7,12,30
K 16,12
Y 17
S 28,9
K 29,10
K 30,11
F1
ER 22,28,5,10,29
i 8,22,6,11,30
K 16,11
Y 17
S 29,9
K 30,10
F1
ER 23,29,5,10,30
K 16,10
Y 17
S 30,9
F1
Cy 24,30,2,8,4,9,zr
K 16,9
Y 17
C 25,16,26,17
t 27,zr,28
t 29,zr,30
V 8,5,24,9
S 25,8
K 26,9
Y 27
C5 8,6,23,9,25,24,10,26
K 27,10
Y 28
S 26,9
K 27,zr
Y 28
C5 8,7,22,9,25,23,10,26
i 8,7,24,11,27
K 28,11
Y 29
S 26,9
K 27,10
K 28,zr
Y 29
C5 8,14,21,9,25,22,10,26
i 8,14,23,11,27
i 8,14,24,12,28
K 29,12
Y 30
FU
K 29,zr
Y 30
C5 8,15,20,9,25,21,10,26
i 8,15,22,11,27
i 8,15,23,12,28
i 8,15,24,13,29
Ck 30,13
FU
K 29,12
Y 30
AC 0,48,1
A5 3,6
h .LM
F 3,2
W .L7z
.L7y:
C9 6,7
G6
CW .L7y
.L7z:
J 3,.LM
s 6,1
s 15,0
F8
Cw
A3 15,0,8
.LM:
w 8,9,0
G5
Ak 2
AX 8,9,0
Gq
A 0,2
FT
_A ecm_mont_mul_w15
EU
CR 8,.L4,1
CR 4,.L4,2
X 9,5,33
Af 9,31
W .L4
s 9,2
tbz w9,#0,.L4
Ct 9,3
Af 9,1
L .L4
GF
A 9,1
A0 0
C 1,8,19,2
C 2,9,20,3
A 3,5
C 21,5,22,4
bl mul_karat_w15
G2
.L4:
d
.L7V:
.type chk_dom15,@function
chk_dom15:
EU
J 8,.LV
X 9,2,33
Af 9,31
W .LV
ldr x8,[x8]
q 9,8,1
Af 9,1
D 9,-1
csetm w10,ne
tst w8,#0x1
csel w0,w9,w10,eq
.LV:
d
.L7W:
.type mul_karat_w15,@function
mul_karat_w15:
CE
A9 528
C 21,3,27,2
A 28,1
F 3,17
A 19,0
b.hi .L3P
Cp 19,28,27,21
A8 528
C2
b mul_base_w15
.L3P:
A7 20,21,1
Cp 19,28,27,20
C1 24,21,20
Fu
and x23,x21,#0xfffffffffffffffe
o 26,20,3
A 3,24
Q 22,19,23,3
U 1,28,26
U 2,27,26
A 0,22
Fu
X 0,29,136
U 2,28,26
C 1,28,3,20
EP
A 25,0
E 0,264
U 2,27,26
C 1,27,3,20
EP
O 24,20
A 26,0
b.ls .L3Q
p 8,28,23,3
F 25,0
p 9,27,23,3
X 10,29,136
A2 8,25
A2 9,26
u 8,10,20,3
ccmp x8,#0,#0,ne
E 8,264
Cd 25
F 26,0
u 9,8,20,3
ccmp x9,#0,#0,ne
Cd 26
.L3Q:
A0 0
X 1,29,136
E 2,264
A 3,24
A0 27
Fu
J 25,.L3n
Q 0,27,24,3
E 1,264
A 2,24
E0
A 27,0
J 26,.LW
.L3R:
A0 8
X 1,29,136
A 2,24
Q 0,8,24,3
E0
AW 27,0
.LW:
F 26,0
o 8,24,4
A0 0
ccmp x25,#0,#4,ne
A0 25
C 1,19,2,23
lsl x24,x24,#1
cinc x9,x27,ne
str x9,[x25,x8]
En
J 0,.Ll
O 23,24
b.hi .Ll
A0 8
.L3l:
p 9,8,23,3
X 10,9,1
u 10,8,23,3
Z 9,.Ll
O 23,24
G 23,1
W .L3l
.Ll:
A0 0
C 1,22,2,24
En
orr x8,x24,#0x1
lsl x21,x21,#1
p 9,25,24,3
A2 8,20
A0 1
C1 10,21,20
O 8,21
Q 8,19,20,3
csinc x22,x10,x24,hi
AR 9,0
u 9,25,24,3
C 0,8,2,22
E0
Z 0,.L3O
.L3m:
A8 528
C2
d
.L3n:
A 27,zr
Z 26,.L3R
b .LW
.L3O:
U 1,22,20
C 0,19,2,21
AP
b .L3m
.L88:
.type redc_fused_w15,@function
redc_fused_w15:
A9 144
M 26,25,80
A 25,1
F 4,8
M 24,23,96
A 23,2
M 20,19,128
C 19,3,20,0
EA 29,30,48
M 28,27,64
M 22,21,112
L .L4r
Cu 20,25,23
D 3,8
FX
Z 0,.L4x
.L3W:
I 0,20,32
C 1,25,2,23
D 3,8
FX
A 3,0
I 1,20,64
C 0,19,2,25
Gy
D 4,8
GG
b ecm_csub_n_asm
.L4r:
o 26,4,1
Q 8,20,4,3
A 21,4
F 4,6
A 28,20
M 8,19,8
W .L3S
t 24,zr,27
I 9,21,6
I 22,21,7
I 20,8,48
P 9,24
b .L4y
.LZ:
CU
.L00:
I 8,27,11
I 19,27,6
AW 24,0
O 8,21
G 22,6
G 20,48
A 27,19
AA .L3T
.L4y:
Q 0,28,27,3
C 1,25,2,23
A 3,21
bl ecm_redc_step6_asm
J 0,.L00
H 8,24
A 9,22
A2 8,27
O 8,26
A 8,20
AA .L00
.L4z:
EK
W .LZ
F2
W .L4z
b .LZ
.L3S:
t 19,zr,24
.L3T:
I 8,19,3
l 8,21,.L3X
Q 0,28,19,3
C 1,25,2,23
A 3,21
FX
J 0,.LX
U 8,21,19
G 8,4
l 8,26,.LX
U 8,19,21
Q 10,28,8,3
I 9,8,5
I 8,10,32
.L3U:
EK
W .L3V
F2
W .L3U
.L3V:
CU
.LX:
AW 24,0
G 19,4
.L3X:
I 8,19,1
l 8,21,.L4q
Q 0,28,19,3
w 11,12,25
EW 8,28,3
X 2,29,16
A 1,25
s 9,0
A 3,21
q 10,9,23
Ac 13,11,10
Ct 11,10
A6 8,12,10
cmn x11,x9
Ck 8,13
Ct 8,23
z 10,8,29,-16
Cz
J 0,.LY
U 8,21,19
G 8,2
l 8,26,.LY
U 8,19,21
Q 10,28,8,3
I 9,8,3
I 8,10,16
.L4o:
EK
W .L4p
F2
W .L4o
.L4p:
CU
.LY:
AW 24,0
G 19,2
.L4q:
l 19,21,.L4v
Q 0,28,19,3
C 1,25,3,21
s 8,0
q 2,8,23
C3
U 8,19,21
N 1,11,8
I 9,8,1
F 0,0
ccmp x9,x26,#2,ne
AA .L4u
Q 10,28,8,3
I 9,8,2
I 8,10,8
.L4s:
EK
W .L4t
F2
W .L4s
.L4t:
CU
.L4u:
AW 24,0
b .L4w
.L4v:
N 1,11,8
.L4w:
C 0,11,2,25
C 3,24,4,21
Fp
Gy
GG
d
.L4x:
A 0,20
D 1,12
D 2,16
AP
b .L3W
.L89:
_A ecm_mont_sqr_w15
EU
CR 8,.L8,3
J 1,.L8
X 9,4,33
Af 9,31
W .L8
s 9,1
tbz w9,#0,.L8
Ct 9,2
Af 9,1
L .L8
GF
A0 0
A 19,1
C 1,8,20,2
A 2,4
C 21,4,22,3
bl sqr_base_w15
G2
.L8:
d
.L8a:
.type sqr_base_w15,@function
sqr_base_w15:
A9 112
M 28,27,32
A 28,1
subs x8,x2,#8
M 20,19,96
A 20,0
EA 29,30,16
M 26,25,48
M 24,23,64
M 22,21,80
P 8,8
L .L3Z
I 0,20,32
I 1,28,32
A 2,28
D 3,4
Ey 20
Ag zr,20,16
Ff
C 0,20,1,28
Ag zr,20,96
Ag zr,20,112
Ec
Z 0,.L48
.L4G:
I 0,20,64
I 1,28,32
Ec
Z 0,.L49
D 21,8
b .L0
.L3Z:
A 21,2
F 2,7
W .L4D
X 23,21,6
I 0,20,48
I 1,28,48
C 2,28,3,23
Ey 20
Ag zr,20,16
Ag zr,20,32
Fe
o 22,21,1
I 8,21,6
l 8,22,.L01
F 23,2
W .L4A
Q 10,20,21,3
and x9,x23,#0xfffffffffffffffe
A2 8,9
A 11,9
G 10,56
.L4g:
A5 11,2
Ag zr,10,-8
G 10,16
L .L4g
O 23,9
h .L01
.L4A:
Q 9,20,8,3
AR 8,22
.L4B:
Ew
A3 zr,9,8
W .L4B
.L01:
C 0,20,1,28
Fg
Z 0,.L4a
.L4C:
D 19,6
b .Lm
.L4D:
F 21,5
W .L4H
o 22,21,1
A 8,zr
.L4E:
Ez 20
O 22,8
L .L4E
C 0,20,1,28
Ec
Z 0,.L4b
F 21,5
L .L4c
.L4F:
CP 2,28,32
I 0,20,32
A 1,28
D 3,4
C3
J 0,.L0
A 0,20
D 1,9
D 2,10
b .L04
.L4H:
J 21,.L02
F 21,1
Ey 20
h .L02
F 21,2
Ag zr,20,16
L .L47
.L02:
A 19,zr
.Lm:
I 8,19,6
l 8,21,.L3Y
o 8,21,1
A 26,28
Q 23,28,19,3
o 28,19,1
C1 9,21,19
str x8,[sp]
Q 8,20,19,4
X 25,9,6
I 24,8,48
.L4I:
o 22,19,1
F 25,3
W .L4J
I 1,23,48
C 0,24,2,23
A 3,25
Ef
J 0,.Ln
U 8,22,25
I 1,8,12
b .L03
.L4J:
H 8,8
O 8,19
L .L4K
I 2,23,48
C 0,24,1,23
D 3,6
Cz
J 0,.Ln
I 1,22,14
b .L03
.L4K:
Q 8,26,19,3
C 0,24,1,23
D 3,6
CP 2,8,48
C3
Z 0,.L4N
.Ln:
Q 0,20,22,3
A 1,23
Fg
Z 0,.L4M
.L4L:
I 27,19,6
I 8,19,12
G 23,48
G 28,12
O 8,21
G 24,96
v 25,6
A 19,27
W .L4I
b .L40
.L4M:
E5 2
I 1,22,11
A 0,20
AP
b .L4L
.L4N:
I 1,28,13
.L03:
E5 2
A 0,20
AP
A 22,28
b .Ln
.L3Y:
C 26,28,27,19
.L40:
C1 25,21,27
F 25,6
L .L41
Q 0,20,27,4
Q 1,26,27,3
A 28,26
Fg
J 0,.L0
o 8,27,1
o 2,21,1
A 0,20
I 1,8,11
.L04:
AP
b .L0
.L41:
F 25,3
A 28,26
b.ls .L43
Q 23,20,27,4
Q 24,28,27,3
o 19,27,1
C 0,23,1,24
Ec
o 22,21,1
Z 0,.L4e
F 25,5
L .L0
.L42:
CP 2,24,32
I 0,23,32
A 1,24
D 3,4
C3
J 0,.L0
I 1,19,9
C 0,20,2,22
b .L04
.L43:
I 25,27,1
l 25,21,.L0
Q 8,28,27,3
Q 9,20,27,4
o 22,21,1
mvn x19,x27
I 23,8,8
I 24,9,8
.L44:
Ax 2,23,-8
U 3,21,19
C 0,24,1,23
C3
Z 0,.L46
.L45:
G 25,1
G 23,8
G 24,16
O 21,25
v 19,1
L .L44
b .L0
.L46:
U 1,21,25
C 0,20,2,22
AP
b .L45
.L47:
F 21,3
A 19,zr
Ag zr,20,32
h .Lm
Ag zr,20,48
b .Lm
.L48:
A 0,20
D 1,7
D 2,16
AP
b .L4G
.L49:
A 0,20
D 1,15
D 2,16
AP
D 21,8
b .L0
.L4a:
A 0,20
D 1,11
A 2,22
AP
b .L4C
.L4b:
A 0,20
D 1,7
A 2,22
AP
F 21,5
h .L4F
.L4c:
I 0,20,32
I 2,28,32
A 1,28
D 3,4
Cz
Z 0,.L4f
.L4d:
T 8,9,28,32
q 10,9,8
E4 8,9
T 9,11,20,72
A4 9,10
CP 10,20,88
K 8,11
z 9,8,20,72
cinc x8,x10,hs
str x8,[x20,#88]
.L0:
Cu 20,28,21
F9
A8 112
b ecm_sqr_dbl_diag_asm
.L4e:
I 1,19,7
C 0,20,2,22
AP
F 25,5
h .L42
b .L0
.L4f:
A 0,20
D 1,10
D 2,12
AP
b .L4d
.L8b:
_A ecm_edwards_dbl_w15
J 0,.L4h
Aq 29,30,-64
M 28,23,16
A0 29
M 22,21,32
M 20,19,48
A9 2048
C 20,2,21,0
t 22,1,0
A 1,2
A 2,3
R 23,4
A 19,3
EN .L4i,-1
b .L4k
.L4h:
D 0,-1
d
.L4i:
X 3,29,256
C 0,21,1,22
C 2,20,4,19
bl ecm_mont_sqr_w15
I 0,21,256
E 3,1536
FA
I 0,21,512
E 3,1280
FA
E 0,1280
E 1,1280
E 2,1280
C 3,22,4,19
CX
A0 0
I 2,21,256
C 1,21,3,22
A 4,19
CX
A0 0
E 3,1024
FA
E 0,1024
E 1,1024
X 2,29,256
Eu
E 0,1024
E 1,1024
E 2,1536
Eu
AF 512,1536
X 2,29,256
Eu
AF 768,512
E 2,1280
Eu
A0 0
X 1,29,256
E 2,1536
C 3,22,4,19
CX
E 0,256
A0 1
C 2,22,3,19
bl mod_neg_w15
AF 1024,768
C 2,22,3,20
C 4,21,5,19
Ap
AF 512,256
I 4,21,256
FZ
AF 768,512
I 4,21,512
FZ
cbz w23,.L4j
AF 1024,256
I 4,21,768
FZ
.L4j:
R 0,zr
.L4k:
A8 2048
N 20,19,48
N 22,21,32
N 28,23,16
CT 29,30,64
.L8c:
.type mod_add_w15,@function
mod_add_w15:
A9 304
M 28,21,272
A 21,0
A0 0
M 20,19,288
A 20,3
A 3,4
EA 29,30,256
A 19,4
EP
A 3,0
A0 1
C 0,21,2,20
A 4,19
Fp
N 20,19,288
N 28,21,272
N 29,30,256
A8 304
d
.L8d:
.type mod_neg_w15,@function
mod_neg_w15:
t 8,zr,9
.L4l:
O 3,9
h .L4n
p 10,1,9,3
G 9,1
Cg 8,10
b .L4l
.L4n:
J 8,.L4Q
A 8,zr
.L4O:
O 3,8
h .L4m
p 9,2,8,3
u 9,0,8,3
G 8,1
b .L4O
.L4P:
A3 zr,0,8
v 3,1
.L4Q:
Z 3,.L4P
d
.L4m:
A 2,3
b ecm_sub_ip_asm
.L8e:
_A ecm_edwards_madd_w15
Aq 29,30,-80
M 28,25,16
A0 29
M 24,23,32
M 22,21,48
M 20,19,64
A9 2560
A 22,0
D 0,-1
J 22,.Lo
A 24,1
J 1,.Lo
R 23,2
GX
EN .L4R,-1
b .Lo
.L4R:
E 0,256
Gd
Cx
A0 0
Gd
CX
I 8,24,256
A1 23,0
E 0,256
Cq 1,24,8
X 4,29,256
Ee
Cq 25,8,24
Ap
A0 0
E 4,2048
C 1,25,2,21
C 3,20,5,19
Ap
I 0,22,768
I 1,24,512
E 4,1792
Ee
Ap
E 0,1536
I 1,22,512
I 2,22,512
C 3,21,4,19
CX
AF 1280,2048
X 2,29,256
C 3,21,4,19
Cx
AF 1024,1536
FY
cbz w23,.L4S
CX
AF 768,1536
FY
Cx
b .L4T
.L4S:
Cx
AF 768,1536
FY
CX
.L4T:
AF 512,2048
X 2,29,256
C 3,21,4,19
CX
AF 1280,1024
C 2,21,3,20
C 4,22,5,19
Ap
AF 768,512
I 4,22,256
Ee
Ap
AF 1024,768
I 4,22,512
Ee
Ap
R 0,zr
.Lo:
A8 2560
N 20,19,64
FW
N 28,25,16
CT 29,30,80
.L8f:
_A ecm_batch_inv_prefix_w15
Aq 29,30,-80
M 24,23,32
A 23,0
D 0,-1
M 26,25,16
A0 29
M 22,21,48
M 20,19,64
J 23,.La
A 22,1
J 1,.La
A 24,2
J 2,.La
GX
EN .L2P,-1
b .La
.L2P:
Cu 23,22,19
E2
o 25,19,3
X 26,24,1
J 26,.L2R
.L2Q:
A2 22,25
U 24,23,25
Cp 23,22,21,20
C 4,24,5,19
Ap
v 26,1
A 23,24
Z 26,.L2Q
.L2R:
R 0,zr
.La:
N 20,19,64
FW
N 26,25,16
CT 29,30,80
.L7X:
.type copy_n15,@function
copy_n15:
J 2,.L2T
.L2S:
C4 8,1,8
v 2,1
A3 8,0,8
Z 2,.L2S
.L2T:
d
.L7Y:
_A ecm_batch_inv_finish_w15
CE
A9 528
EU
str x8,[sp]
J 8,.L6
A 25,1
J 1,.L6
A 23,2
J 2,.L6
A 24,3
J 3,.L6
A 26,4
J 4,.L6
Cu 5,6,7
C 19,7,21,6
A 22,5
EN .L2V,-1
b .L6
.L2V:
X 8,26,2
v 26,1
neg x27,x19,lsl #3
mul x8,x19,x8
o 20,19,3
q 9,19,26
Ar 25,8,3
o 28,9,3
.L2W:
E 0,264
C 1,24,2,19
E2
J 26,.L2U
E5 8
E 0,264
C 1,25,2,22
C 3,21,5,19
U 4,8,28
Ap
E 0,264
U 1,23,28
E 4,8
C 2,22,3,21
A 5,19
E 24,8
Ap
A2 25,27
v 26,1
AR 28,20
b .L2W
.L2U:
E5 0
E 1,264
A 2,19
E2
R 0,zr
.L6:
A8 528
C2
d
.L80:
_A ecm_s2_mod_primes_w16
A9 176
EA 29,30,80
EU
M 28,27,96
M 26,25,112
M 24,23,128
M 22,21,144
M 20,19,160
M 7,5,24
P 6,40
stur x4,[x29,#-32]
z 8,1,29,-16
CR 8,.L5,3
Ax 8,29,-32
J 8,.L5
Am 8,32,.L5
Am 8,24,.L5
X 8,2,33
A 25,2
Af 8,31
W .L5
H 8,40
v 8,129
Af 8,128
W .L5
Ax 8,29,-16
o 21,25,3
A 10,zr
X 19,25,1
v 8,16
M 8,3,8
.L3r:
H 8,40
O 10,8
h .LR
p 27,3,10,3
Ae 8,-288230376151711745
Ae 9,-2
movk x9,#3071,lsl #48
AW 8,27
O 8,9
b.hi .LR
Ax 8,29,-8
Ax 9,29,-32
A 23,zr
H 22,8
stur x10,[x29,#-24]
mul x8,x10,x8
p 28,9,10,3
H 9,32
p 24,9,10,3
H 9,24
Q 20,9,8,3
.L2X:
Ax 8,29,-8
O 23,8
h .L3q
q 8,23,25
Ax 9,29,-16
C 1,zr,2,27
A 3,28
add x8,x9,x8,lsl #3
p 0,8,19,3
Ed
A 8,25
.L3o:
subs x26,x8,#1
h .L3p
q 9,0,24
EW 8,22,3
C 2,27,3,28
Ac 10,0,24
AY 0,9,8
cinc x1,x10,hs
Ed
A 8,26
b .L3o
.L3p:
u 0,20,23,3
G 23,1
A2 22,21
b .L2X
.L3q:
Ax 10,29,-24
H 3,16
G 10,1
b .L3r
.LR:
H 8,40
O 10,8
csetm w0,lo
.L5:
N 20,19,160
N 22,21,144
N 24,23,128
N 26,25,112
N 28,27,96
N 29,30,80
A8 176
d
.L81:
.type barrett_u128_q60,@function
barrett_u128_q60:
extr x8,x1,x0,#58
ET 9,8,3
extr x8,x8,x9,#62
msub x8,x8,x2,x0
O 2,8
csel x9,xzr,x2,hi
AR 8,9
O 8,2
csel x9,xzr,x2,lo
C1 0,8,9
d
.L82:
_A ecm_s2_explicit_crt_modN_w16
CE
A9 672
X 8,2,129
A 19,0
D 0,-1
Af 8,128
P 7,24
M 6,5,56
M 4,3,72
M 2,1,40
W .L2
J 19,.L2
Am 8,80,.L2
Am 8,72,.L2
Am 8,64,.L2
Am 8,56,.L2
Am 8,24,.L2
CP 8,29,120
P 8,32
J 8,.L2
T 20,28,29,104
CP 21,29,96
Cu 21,20,28
bl chk_dom15
cbnz w0,.L3t
Ae 9,1
H 10,80
H 11,40
Ae 8,-1152921504606846976
movk x9,#62464,lsl #48
.L3s:
J 11,.L3u
C4 12,10,8
v 11,1
A2 12,8
l 12,9,.L3s
.L3t:
D 0,-1
.L2:
A8 672
C2
d
.L3u:
H 8,48
o 9,28,1
A 22,zr
E 23,136
M 21,20,8
o 10,8,3
o 8,28,3
str x9,[sp]
M 8,10,104
I 8,28,1
P 8,120
.L3v:
H 8,48
O 22,8
h .L3C
A 8,zr
.L3w:
O 9,8
h .L3x
Ez 23
b .L3w
.L3x:
M 22,19,88
N 20,24,56
N 22,26,72
A 25,zr
H 27,40
A 21,19
P zr,128
J 27,.L3A
.L3y:
s 19,26
s 0,21
A 23,28
s 28,22
O 0,19
W .L3z
C 1,zr,2,19
A 3,28
Ed
.L3z:
C4 9,24,8
C 2,19,3,28
V 8,9,0,1
A 0,8
Ed
q 8,0,28
C 2,0,1,20
A 3,23
Ac 9,0,28
E 0,136
A 28,23
extr x8,x9,x8,#60
E9 9,60
A4 25,8
H 8,128
CN 8,9
P 8,128
C3
E 23,136
H 10,120
v 27,1
p 8,23,28,3
AC 26,8,22
GC
N 8,10,104
A2 21,10
A2 20,8
Z 27,.L3y
.L3A:
Ae 8,576460752303423488
H 9,128
A4 8,25
F5 9
extr x2,x9,x8,#60
J 2,.L3B
H 1,24
E 0,136
A 3,28
C3
H 10,120
p 8,23,28,3
GC
.L3B:
H 22,88
H 9,32
E 0,136
N 1,2,8
A 4,28
q 8,22,28
Q 3,9,8,3
bl redc_fused_w15
H 19,96
E5 9
G 22,1
G 19,8
b .L3v
.L3C:
R 0,zr
b .L2
.L83:
_A ecm_s2_diff_prod_ckpt_w16
CE
A9 576
A 22,0
D 0,-1
M 6,4,32
P 3,24
P 2,48
J 22,.L7
A 20,1
J 1,.L7
Am 8,48,.L7
Am 8,40,.L7
Am 8,32,.L7
T 28,27,29,96
A 0,7
C 19,7,21,5
C 1,28,2,27
EN .L3G,-1
b .L7
.L3G:
Cu 20,22,27
P 20,8
E2
o 20,27,3
t 24,zr,23
P 21,16
.LS:
O 23,21
h .L3F
q 8,23,27
N 9,25,40
H 21,24
Q 26,9,8,3
J 21,.L3E
.L3D:
E 0,312
C 1,26,2,25
C 3,19,4,27
Cx
E 1,312
E 4,56
C 0,22,2,19
C 3,28,5,27
Ap
E 1,56
C 0,22,2,27
E2
v 21,1
A2 25,20
Z 21,.L3D
.L3E:
H 8,32
G 24,1
H 21,16
G 23,1
O 24,8
CZ 23,21,2
AA .LS
H 0,8
C 1,22,2,27
E2
A 24,zr
b .LS
.L3F:
R 0,zr
.L7:
A8 576
C2
d
.L84:
_A ecm_s2_diff_prod_w15
A9 304
A 9,5
C 5,4,8,6
F 5,1
A 4,3
A 3,2
A 2,1
csinc x6,x5,xzr,hi
stp x8,x7,[sp]
E 1,16
A 7,9
M 29,30,272
P 28,288
E 29,272
bl ecm_s2_diff_prod_ckpt_w16
N 29,30,272
H 28,288
A8 304
d
.L85:
.type mul_base_w15,@function
mul_base_w15:
Aq 29,30,-96
M 24,23,48
subs x23,x3,#6
A0 29
M 22,21,64
C 21,2,22,1
M 20,19,80
C 20,3,19,0
P 27,16
M 26,25,32
AA .L3J
.L3H:
F 20,3
b.ls .L3i
Cp 19,21,22,20
Ff
o 8,20,1
I 9,20,4
l 9,8,.L3h
X 10,20,4
F 10,2
W .LT
Q 12,19,20,3
and x11,x10,#0xfffffffffffffffe
A2 9,11
A 13,11
G 12,40
.L3g:
A5 13,2
Ag zr,12,-8
G 12,16
L .L3g
O 10,11
L .LT
.L3h:
D 26,4
b .Lk
.L3i:
J 20,.L3I
F 20,1
Ey 19
L .L3N
.L3I:
A 26,zr
b .Lb
.L3J:
F 20,8
h .L3H
Cp 19,21,22,20
Fe
o 8,20,1
I 9,20,6
l 9,8,.L3L
F 23,2
W .LU
Q 11,19,20,3
and x10,x23,#0xfffffffffffffffe
A2 9,10
A 12,10
G 11,56
.L3K:
A5 12,2
Ag zr,11,-8
G 11,16
L .L3K
O 23,10
L .LU
.L3L:
D 26,6
b .Lk
.LT:
Gx
D 26,4
.L3M:
Ew
A3 zr,10,8
W .L3M
b .Lk
.L3N:
F 20,2
A 26,zr
Ag zr,19,16
h .Lb
Ag zr,19,32
b .Lb
.LU:
Gx
D 26,6
.L2Y:
Ew
A3 zr,10,8
W .L2Y
.Lk:
F 20,8
L .Lb
I 0,19,32
I 2,22,32
A 1,21
FF
D 3,8
GN
b ecm_addmul4_asm
.Lb:
I 8,26,5
l 8,20,.L32
o 8,26,3
FG
.L2Z:
FR
Ef
Z 0,.L31
.L30:
I 8,26,11
I 27,26,6
G 24,48
O 8,20
G 25,48
A 26,27
W .L2Z
b .L33
.L31:
U 8,20,26
C 0,19,2,23
I 1,8,6
AP
b .L30
.L32:
A 27,26
.L33:
I 8,27,3
l 8,20,.L37
o 8,27,3
FG
.L34:
FR
Fm
Z 0,.L36
.L35:
I 8,27,7
I 26,27,4
G 24,32
O 8,20
G 25,32
A 27,26
W .L34
b .L38
.L36:
U 8,20,27
C 0,19,2,23
I 1,8,4
AP
b .L35
.L37:
A 26,27
.L38:
orr x8,x26,#0x1
l 8,20,.L3c
o 8,26,3
FG
.L39:
FR
Cz
Z 0,.L3b
.L3a:
I 8,26,3
I 27,26,2
G 24,16
O 8,20
G 25,16
A 26,27
W .L39
b .L3d
.L3b:
U 8,20,26
C 0,19,2,23
I 1,8,2
AP
b .L3a
.L3c:
A 27,26
.L3d:
l 27,20,.L3e
o 8,27,3
C 1,21,3,20
y 2,22,8
U 0,19,8
C3
Z 0,.L3f
.L3e:
FF
N 24,23,48
N 26,25,32
CT 29,30,96
.L3f:
o 2,20,1
U 8,20,27
A 0,19
FF
I 1,8,1
GN
b prop_c15_slow
.L86:
.type prop_c15_slow,@function
prop_c15_slow:
.L3j:
l 1,2,.L3k
p 8,0,1,3
Ew
u 8,0,1,3
G 1,1
AA .L3j
.L3k:
d
.L87:
