.arch armv8.7-a+ls64+lse
.text
.macro AU a,b,c
ldur x\a,[x\b,#\c]
.endm
.macro Af a,b,c
stur x\a,[x\b,#\c]
.endm
.macro AB a,b,c
add x\a,x\b,x\c
.endm
.macro e a,p,i
ldrb w\a,[x\p,x\i]
.endm
.macro p a,p,o
ldr x\a,[x\p],#\o
.endm
.macro d a,p,o
str x\a,[x\p],#\o
.endm
.macro D
n 19,20,16
n 21,22,32
n 23,24,48
n 25,26,64
n 27,28,80
.endm
.macro H
l 27,28,80
l 25,26,64
l 23,24,48
l 21,22,32
l 19,20,16
.endm
.macro M i
b.ne \i
.endm
.macro Q i,j,k
h \i,\j
b.lo \k
.endm
.macro m i,j,k
sub x\i,x\j,x\k
.endm
.macro g i,j,k
add x\i,x\j,#\k
.endm
.macro K
H
J 29,30,112
ret
.endm
.macro y i,j,k
str x\i,[x\j],#\k
.endm
.macro a i,j,k,l
F \i,\j
F \k,\l
.endm
.macro L
I 29,30,-112
D
.endm
.macro Z i,j
cbz x\i,\j
.endm
.macro j i,j
asr x\i,x\i,#\j
.endm
.macro S i,j,k
add x\i,x\i,x\j,lsl #\k
.endm
.macro V i
add sp,sp,#\i
.endm
.macro v i,j,k
ldr x\i,[x\j,x\i,lsl #\k]
.endm
.macro A i,j
ldr x\i,[sp,#\j]
.endm
.macro l i,j,k
ldp x\i,x\j,[sp,#\k]
.endm
.macro n i,j,k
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
.macro w i,j
str x\i,[sp,#\j]
.endm
.macro i i,j
sub x\i,x\i,x\j
.endm
.macro N i,j
AB \i,\i,\j
.endm
.macro F i,j
mov x\i,x\j
.endm
.macro O i,j,k
mul x\i,x\j,x\k
.endm
.macro Y i,j,k
madd x\i,x\j,x\k,x\i
.endm
.macro U i,j,k
ldr x\i,[x\j,#\k]
.endm
.macro h i,j
cmp x\i,x\j
.endm
.macro t i,j
subs x\i,x\i,x\j
.endm
.macro T i,j,k
subs x\i,x\j,x\k
.endm
.macro f i,j,k,l
stp x\i,x\j,[x\k,#\l]
.endm
.macro I i,j,k
stp x\i,x\j,[sp,#\k]!
.endm
.macro J i,j,k
ldp x\i,x\j,[sp],#\k
.endm
.macro z i,j
AB \i,\j,\i
.endm
.macro R i,j,k
AB \i,\j,\k
.endm
.macro r i,j
subs x\i,x\i,#\j
.endm
.macro x i,j
subs x\i,x\j,x\i
.endm
.macro u i,j,k,l
ldr x\i,[x\j,x\k,lsl #\l]
.endm
.macro k i,j
mov x\i,#\j
.endm
.macro P i,j
cmp x\i,#\j
.endm
.macro s i,j
lsr x\i,x\i,#\j
.endm
.macro o i,j,k
msub x\i,x\j,x\k,x\i
.endm
.macro q i,j,k,l
madd x\i,x\j,x\k,x\l
.endm
.macro T7 a,b,c,d,e,f,g
msub \a,\b,\b,\c
ldr \d,[\e,\a,lsl \f]
neg \g,\d
.endm
.macro Tr
ld64b x0,[x22]
add x22,x22,#64
.rept 3
ld64b x8,[x22]
add x22,x22,#64
AB 0,0,8
AB 1,1,9
AB 2,2,10
AB 3,3,11
AB 4,4,12
AB 5,5,13
AB 6,6,14
AB 7,7,15
.endr
AB 0,0,1
AB 2,2,3
AB 4,4,5
AB 6,6,7
AB 0,0,2
AB 4,4,6
AB 0,0,4
ldr x8,[x23],#8
cmp x0,x8
b.ne .LT
.endm
.macro X k,x30o,spo,up,sp_u3p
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
.macro W k,spo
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
.macro c
//@end
.endm
.align 4
.macro AD
N 0,3024
N 1,1664
N 2,2820
B 3,14
.endm
.macro AH
A7 11,-4611686018427387904
.endm
.macro AI
R 17,17,14,0
.endm
.macro AJ
AP 14,24,63
.endm
.macro B5
AC 16,16,17
.endm
.macro AO
A8 16,17,16
.endm
.macro AQ
R 8,8,3,11
.endm
.macro AT
A8 8,11,8
.endm
.macro AV
U 12,13,23
.endm
.macro AW
AC 8,8,11
.endm
.macro AX
R 9,9,23,11
.endm
.macro Ad
Z 8,8,1
.endm
.macro B8
N 9,3024
.endm
.macro BH
R 9,9,23,10
.endm
.macro Aj
A2 0,0
.endm
.macro BA
B 8,96
.endm
.macro Ao
Z 9,9,96
.endm
.globl desc_fp_lv210
desc_fp_lv210:
L
w 2,96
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
h 1,10
b.gt .LW
c
//@seg desc_body2_bh
seg_desc_body2_bh_w8b:
subs x2,x3,x1,lsl #32
cneg x2,x2,mi
t 2,4
csel x2,x2,xzr,hi
s 2,13
mul x2,x2,x2
umulh x2,x2,x9
T 6,14,2
b.lo .L7
c
//@seg desc_body2_enter
seg_desc_body2_enter_w8b:
E 7,8,17,32
msub x2,x8,x1,x7
E 7,8,17,48
C 5,6,7
v 5,16,3
U 7,17,64
R 0,2,8
i 0,5
j 0,32
z 7,2
N 7,5
j 7,32
T 23,7,0
b.lt .L7
E 7,8,17,72
madd x7,x23,x7,x8
add x19,x6,x7,lsr #32
subs x2,x2,x0,lsl #32
cneg x5,x2,mi
s 5,13
mul x5,x5,x5
umulh x5,x5,x11
i 19,5
movz x8,#0x8000,lsl #16
m 5,8,2
O 2,5,28
smulh x8,x5,x28
extr x20,x8,x2,#32
E 7,8,17,96
o 7,8,1
o 7,29,0
E 5,8,17,112
R 21,7,5
R 22,7,8
E 24,25,17,128
E 5,6,17,144
Y 24,1,5
Y 25,1,6
Y 24,0,13
Y 25,0,15
c
//@seg desc_k0_body
seg_desc_k0_body_w8b:
.LV:
tbnz x19,#63,.LU
C 8,19,30
v 8,16,3
m 6,21,8
j 6,32
R 7,22,8
j 7,32
T 0,7,6
b.lt .Lm
q 2,6,26,24
q 5,6,27,25
stp x2,x5,[x12],#16
y 0,12,8
.Lm:
i 19,20
N 20,28
i 21,29
i 22,29
N 24,13
N 25,15
r 23,1
c
//@seg desc_k0_back
seg_desc_k0_back_w8b:
b.pl .LV
c
//@seg desc_k1_exit
seg_desc_k1_exit_w8b:
b .L7
c
//@seg desc_k0_neg
seg_desc_k0_neg_w8b:
.LU:
tbz x20,#63,.L7
b .Lm
c
.LW:
A 1,96
m 0,12,1
k 3,24
udiv x0,x0,x3
K
.globl desc_fp_upper_step
desc_fp_upper_step:
//@seg desc_top_k
seg_desc_top_k_w8b:
ldp x3,x4,[x0,#0]
G 3,1
h 3,4
b.gt .L9
str x3,[x0,#0]
c
//@seg desc_bodyk_bh
seg_desc_bodyk_bh_w8b:
E 5,6,0,16
subs x7,x5,x3,lsl #32
cneg x7,x7,mi
t 7,6
csel x7,x7,xzr,hi
s 7,13
mul x7,x7,x7
E 8,9,0,32
umulh x7,x7,x8
t 9,7
b.lo .L9
c
//@seg desc_bodyk_bt
seg_desc_bodyk_bt_w8b:
E 10,11,0,48
o 10,11,3
E 11,12,0,64
C 13,9,11
v 13,1,3
U 14,0,80
R 15,10,12
i 15,13
j 15,32
z 14,10
N 14,13
j 14,32
h 15,14
b.gt .L9
E 5,6,0,88
E 7,8,0,104
Y 5,3,7
Y 6,3,8
f 15,14,2,0
f 9,10,2,16
f 5,6,2,32
k 0,1
ret
c
.L9:
mov x0,#0
ret
.align 4
.globl desc_pt_lv210
desc_pt_lv210:
L
w 5,96
F 12,5
//@seg desc_pt_node
ldp x6,x7,[x0,#0]
ubfx x8,x6,#27,#5
lsr x9,x7,#31
P 9,127
k 10,127
csel x9,x10,x9,hi
orr x8,x9,x8,lsl #7
u 10,1,8,3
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
o 28,20,10
o 29,21,10
E 24,25,0,56
E 16,17,0,72
Y 24,10,16
Y 25,10,17
E 1,2,0,88
c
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
q 0,8,1,24
q 30,8,2,25
c
//@seg desc_pt_row
.LR:
ldp x5,x6,[x19],#32
N 5,22
N 6,22
j 5,32
j 6,32
T 7,6,5
b.lt .LP
E 8,9,19,-16
R 6,0,8
R 10,30,9
Y 6,5,26
Y 10,5,27
stp x6,x10,[x12],#16
y 7,12,8
.LP:
r 11,1
M .LR
c
//@seg desc_pt_cand_next
.LH:
i 28,20
i 29,21
N 24,16
N 25,17
r 13,1
M .LQ
c
.LS:
A 5,96
m 0,12,5
k 6,24
udiv x0,x0,x6
K
//@seg e8_drain_sweep32_w4
.globl e8_drain_sweep32_w4
e8_drain_sweep32_w4:
.LO:
.rept 4
Tr
.endr
Q 22,24,.LO
ret
.LT:
sub x19,x22,#256
br x25
c
//@seg e8_owner_drain_w4
.globl d1_enum_w4
d1_enum_w4:
I 29,30,-96
D
k 8,0
k 9,0
u 10,1,0,3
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
u 5,1,4,3
m 6,zr,5
g 7,5,1
S 8,5,1
G 8,1
G 9,1
G 28,1
h 28,27
b.le .LJ
G 21,1
h 21,20
b.le .LK
G 17,1
h 17,16
b.le .LL
G 14,1
h 14,13
b.le .LM
G 11,1
h 11,10
b.le .LN
f 9,8,2,0
H
J 29,30,96
ret
c
.globl _w4_pt_l3_check_stub
_w4_pt_l3_check_stub:
X 3,512,24,.LI,3840
W 3,24
//@seg handoff3c_w4
pt_handoff3c_w4:
V 256
ld64b x10,[sp]
msub x21,x10,x5,x7
msub x22,x12,x5,x4
Y 20,5,16
Y 23,5,17
l 11,9,16
ldrsw x11,[x11,w5,sxtw #2]
ldr x30,[x9,x11]
sub x0,sp,#128
ld64b x10,[x0]
c
.LI:
ret
.purgem a
.purgem x
.text
.text
.file	"s2_prered_lll_w13_prod.c"
.purgem A
.purgem C
.purgem O
.purgem E
.purgem F
.purgem G
.purgem w
.purgem Q
.purgem m
.purgem l
.purgem n
.purgem i
.purgem h
.purgem t
.purgem z
.purgem q
.purgem u
.purgem o
.purgem D
.purgem H
.purgem I
.purgem J
.purgem W
.purgem X
.purgem M
.purgem N
.purgem P
.purgem k
.purgem R
.purgem T
.purgem T7
.purgem Tr
.purgem U
.purgem Y
.purgem K
.purgem L
.purgem j
.purgem S
.purgem V
.purgem v
.purgem Z
.purgem f
.purgem g
.purgem c
.purgem r
.purgem s
.purgem y
.macro A i,j
ldr x\i,[sp,#\j]
.endm
.macro C i,j,k
ldr x\i,[x\j,#\k]
.endm
.macro E i,j,k
ldp x\i,x\j,[sp,#\k]
.endm
.macro F i,j,k,l
ldp x\i,x\j,[x\k,#\l]
.endm
.macro G i,j
str x\i,[sp,#\j]
.endm
.macro M i,j,k
str x\i,[x\j,#\k]
.endm
.macro N i,j
add x\i,sp,#\j
.endm
.macro P i,j,k
stp x\i,x\j,[sp,#\k]
.endm
.macro R i,j,k,l
msub x\i,x\j,x\k,x\l
.endm
.macro T i,j,k
smulh x\i,x\j,x\k
.endm
.macro U i,j,k
mul x\i,x\j,x\k
.endm
.macro Y i,j,k
adds x\i,x\j,x\k
.endm
.macro Z i,j,k
add x\i,x\j,#\k
.endm
.macro A0 i,j,k
ldr x\i,[x\j,x\k,lsl #3]
.endm
.macro A1 i,j
mov x\i,x\j
.endm
.macro A2 i,j
cmp x\i,#\j
.endm
.macro A3 i,j,k
adc x\i,x\j,x\k
.endm
.macro AZ i,j
sbcs xzr,x\i,x\j
.endm
.macro A5 i,j,k,l
stp x\i,x\j,[x\k,#\l]
.endm
.macro A6 i
mov x\i,xzr
.endm
.macro B i,j
mov w\i,#\j
.endm
.macro A8 i,j,k
add x\i,x\j,x\k
.endm
.macro A9 i,j,k,l
madd x\i,x\j,x\k,x\l
.endm
.macro AA i,j,k
str x\i,[x\j,x\k,lsl #3]
.endm
.macro AC i,j,k
sub x\i,x\j,x\k
.endm
.macro AE i,j
cmp x\i,x\j
.endm
.macro AY i,j,k,l
add x\i,x\j,x\k,lsl #\l
.endm
.macro A7 i,j
mov x\i,#\j
.endm
.macro AK i,j,k
ldp x\i,x\j,[x\k]
.endm
.macro A4 i,j,k
cneg x\i,x\j,\k
.endm
.macro AP i,j,k
asr x\i,x\j,#\k
.endm
.macro AR i,j
ldr x\i,[x\j]
.endm
.macro AM i,j,k
ldr w\i,[x\j,#\k]
.endm
.macro AF i,j,k
orr x\i,x\j,x\k
.endm
.macro Av i,j,k,l
orr x\i,x\j,x\k,lsr #\l
.endm
.macro C0 i,j
str x\i,[x\j]
.endm
.macro C1 i,j,k
subs x\i,x\j,x\k
.endm
.macro C2 i,j,k
sbc x\i,x\j,x\k
.endm
.macro C3 i,j,k,l
csel x\i,x\j,x\k,\l
.endm
.macro As i,j,k,l
eor x\i,x\j,x\k,asr #\l
.endm
.macro Ah i
mov w\i,wzr
.endm
.macro Ax i
b.ls \i
.endm
.macro Al i,j,k
stp x\i,x\j,[x\k]
.endm
.macro Am i,j,k
umulh x\i,x\j,x\k
.endm
.macro AN i,j
cmp w\i,#\j
.endm
.macro Ap i,j,k,l
extr x\i,x\j,x\k,#\l
.endm
.macro BE i,j,k,l
smaddl x\i,w\j,w\k,x\l
.endm
.macro Au i,j,k
ldr x\i,[x\j,x\k]
.endm
.macro Ac i
b.lo \i
.endm
.macro AG i
b.eq \i
.endm
.macro Aq i,j
cbnz x\i,\j
.endm
.macro CN i,j
ldr w\i,[sp,#\j]
.endm
.macro Ay i,j
str w\i,[sp,#\j]
.endm
.macro Aa i,j
mov w\i,w\j
.endm
.macro AL i
b.ne \i
.endm
.macro Ai i,j,k
lsl x\i,x\j,#\k
.endm
.macro Ak i,j,k
eor x\i,x\j,x\k
.endm
.macro BF i,j,k,l
subs x\i,x\j,x\k,asr #\l
.endm
.macro E0 i,j,k
lsr x\i,x\j,#\k
.endm
.macro E1 i,j
cbz x\i,\j
.endm
.macro E2 i,j,k
add w\i,w\j,#\k
.endm
.macro Aw i,j,k
udiv x\i,x\j,x\k
.endm
.macro BB i,j,k
subs x\i,x\j,#\k
.endm
.macro Ar i
b.lt \i
.endm
.macro Ab
sub w8,w8,#1024,lsl #12
cmn w8,#2048,lsl #12
Ax .L0
A 8,192
.endm
.macro BI
B 11,96
BE 10,10,11,3
BE 9,9,11,3
Aa 11,5
.endm
.macro BJ
N 0,3024
N 1,1664
N 2,2820
N 3,512
.endm
.macro BK
A1 0,24
A1 1,23
A1 2,22
A1 3,21
.endm
.macro BV
E 20,19,80
E 22,21,64
bl OUTLINED_FUNCTION_2
ldp x29,x30,[sp],#96
.endm
.macro BW
clz x12,x12
sub w12,w11,w12
cmp w12,w8
csel w8,w12,w8,hi
.endm
.macro BX
A5 14,0,16,48
F 14,17,17,80
A5 2,4,16,64
F 0,2,16,80
.endm
.macro BY
A5 2,4,16,16
F 0,6,17,32
F 2,4,16,48
F 19,20,16,64
.endm
.macro BZ
M 8,24,16
stur x8,[x19,#192]
C 8,24,24
C 11,28,24
.endm
.macro Ba
BB 11,11,1
U 12,12,14
AC 12,13,12
str x12,[x9],#8
.endm
.macro Bd
M 8,24,8
stur x8,[x19,#96]
C 8,24,16
C 11,28,16
.endm
.macro Be
A5 14,17,16,80
Ai 14,15,3
AK 16,0,11
AR 17,13
.endm
.macro F0
M 16,11,16
M 16,15,192
C 16,11,24
C 17,13,24
.endm
.macro F1
M 16,11,24
M 16,15,288
C 16,11,32
C 17,13,32
.endm
.macro F2
M 16,11,32
M 16,15,384
C 16,11,40
C 17,13,40
.endm
.macro Bg
M 16,11,40
M 16,15,480
C 16,11,48
C 17,13,48
.endm
.macro Bh
M 16,11,48
M 16,15,576
C 16,11,56
C 17,13,56
.endm
.macro Bm
M 16,11,56
M 16,15,672
C 16,11,64
C 17,13,64
.endm
.macro Bn
M 16,11,64
M 16,15,768
C 16,11,72
C 17,13,72
.endm
.macro Bo
M 16,11,72
M 16,15,864
C 16,11,80
C 17,13,80
.endm
.macro Bp
M 16,11,80
M 16,15,960
C 16,11,88
C 13,13,88
.endm
.macro Br
P 28,27,16
mov x29,sp
P 26,25,32
P 24,23,48
.endm
.macro Bs
bl iv_mul_q44
E 8,9,32
Z 21,21,1
E 10,11,48
.endm
.macro Bt
M 16,11,8
M 16,15,96
C 16,11,16
C 17,13,16
.endm
.macro Bu
M 8,24,24
M 8,19,288
C 8,24,32
C 11,28,32
.endm
.macro Az
sub w9,w9,#1024,lsl #12
cmn w9,#2048,lsl #12
Ax .L2
.endm
.macro B6
Y 12,12,14
A7 14,-1
A3 13,13,14
AE 12,24
AZ 13,14
Ac .Lh
.endm
.macro BN
A1 6,25
bl gso_row_g64
cbnz w0,.LF
.endm
.macro Bv
bl round_div_i128
bl OUTLINED_FUNCTION_0
ccmp x23,x9,#0,eq
.endm
.macro Bw
R 9,8,17,4
U 8,9,8
R 9,8,17,4
.endm
.macro BO
C0 8,24
AA 8,1,17
C 8,28,8
.endm
.macro BP
A 11,312
M 8,24,64
C0 8,11
.endm
.macro BQ
A 11,104
M 8,24,72
C0 8,11
.endm
.macro BR
A 11,96
M 8,24,80
C0 8,11
.endm
.macro G0
N 4,416
N 6,412
N 7,408
.endm
.macro G1
M 13,11,88
M 13,15,1056
str x12,[x11,x14]
.endm
.macro G2
A5 8,20,23,32
F 20,21,23,56
F 8,4,30,56
.endm
.macro Bz
A5 14,0,16,32
F 14,0,17,48
F 6,7,17,64
.endm
.macro C4
Al 8,11,23
F 22,11,30,24
F 8,20,23,24
.endm
.macro C5
C 8,30,88
F 20,4,30,72
F 22,21,23,72
.endm
.macro G6
AK 2,4,16
F 6,7,17,16
F 19,20,16,16
.endm
.macro C6
ldr x12,[x10],#8
AR 13,9
BB 11,11,1
.endm
.macro C7
E 24,23,48
E 26,25,32
E 28,27,16
.endm
.macro C8
E 20,19,48
E 22,21,32
E 24,23,16
.endm
.macro GA
A5 11,8,23,80
AK 11,4,24
AR 8,28
.endm
.macro C9
A4 13,13,mi
A2 14,0
A4 14,14,mi
.endm
.macro CA
M 8,19,384
C 8,24,40
C 11,28,40
.endm
.macro CB
M 8,19,480
C 8,24,48
C 11,28,48
.endm
.macro B7
Av 8,8,9,54
Aq 8,.Lq
.endm
.macro BC
T 13,13,23
C1 12,24,12
A7 24,-2305843009213693951
C2 13,14,13
A7 14,-1152921504606846976
.endm
.macro BS
str x19,[sp]
bl run_lll_stage
.endm
.macro CC
stp x29,x30,[sp,#-96]!
bl OUTLINED_FUNCTION_1
.endm
.macro CD
sub w8,w8,#1024,lsl #12
cmn w8,#2048,lsl #12
.endm
.macro BL
M 8,24,56
C0 8,6
.endm
.macro CE
A7 6,-1
A7 7,-9223372036854775807
.endm
.macro B1
sub x8,x8,#128,lsl #12
cmn x8,#256,lsl #12
Ax .L1g
A 8,104
B 10,96
N 9,3024
A9 8,8,10,9
.endm
.macro BT
A 11,88
M 8,24,88
.endm
.macro M0
bl size_reduce_g64
cbnz w0,.L4k
.endm
.macro M1
Y 11,8,11
A3 13,13,10
AE 11,12
AZ 13,10
Ac .Ld
.endm
.macro M2
Y 14,9,11
A3 13,13,10
AE 14,12
AZ 13,10
Ac .Ld
.endm
.macro BU
M 8,24,48
C0 8,0
.endm
.macro YP n
stp x29,x30,[sp,#-\n]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
.endm
.macro YE n
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#\n
ret
.endm
.macro Yp a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro Ys a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro Ym a,b,c
mul x\a,x\b,x\c
.endm
.macro Yh a,b,c
umulh x\a,x\b,x\c
.endm
.macro Yd a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro Yu a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro Ya a,b,c
adds x\a,x\b,x\c
.endm
.macro Yc a,b,c
adcs x\a,x\b,x\c
.endm
.macro Yk a,b,c
adc x\a,x\b,x\c
.endm
.macro Yb a,b,c
subs x\a,x\b,x\c
.endm
.macro Yq a,b,c
sbcs x\a,x\b,x\c
.endm
.macro Yr a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro Ye a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro Yx a,b,c,d
extr x\a,x\b,x\c,#\d
.endm
.macro Yv a,b
mov x\a,x\b
.endm
.macro Yi a,b
mov x\a,#\b
.endm
.macro Yg a,b,c
add x\a,x\b,#\c
.endm
.macro Yl a,b,c
lsl x\a,x\b,#\c
.endm
.macro Y4 a,b,c,d,e,f,g,h
adds x\a,x\a,x\e
adcs x\b,x\b,x\f
adcs x\c,x\c,x\g
adc x\d,x\d,x\h
.endm
.macro Y5 a,b,c,d,e,f,g,h,i
adds x\a,x\a,x\f
adcs x\b,x\b,x\g
adcs x\c,x\c,x\h
adcs x\d,x\d,x\i
adc x\e,x\e,xzr
.endm
.macro Y6
Y4 8,9,10,11,0,1,2,3
Y4 12,13,14,15,4,5,6,7
.endm
.macro Y7
Y5 20,21,22,23,28,8,9,10,11
Y5 24,25,26,27,29,12,13,14,15
.endm
.macro Y8
Yx 3,3,2,62
Yx 2,2,1,62
Yx 1,1,0,62
Yl 0,0,2
Yx 7,7,6,62
Yx 6,6,5,62
Yx 5,5,4,62
Yl 4,4,2
Y5 20,21,22,23,28,0,1,2,3
Y5 24,25,26,27,29,4,5,6,7
.endm
.macro Y9 a,b,c,d,e,f,g,h,i
Ym 8,\a,17
Ym 9,\b,17
Ym 10,\c,17
Ym 11,\d,17
Y5 \e,\f,\g,\h,\i,8,9,10,11
Yh 8,\a,17
Yh 9,\b,17
Yh 10,\c,17
Yh 11,\d,17
Y4 \f,\g,\h,\i,8,9,10,11
.endm
.macro Y0 a,b,c
Yx 4,26,25,\a
udiv x6,x4,x27
Yx 26,26,25,\b
Yl 25,25,\c
Ym 7,6,19
Yh 8,6,19
Yd 8,6,20,8
Yb 25,25,7
sbc x26,x26,x8
Yb 7,25,19
Yq 8,26,20
Ye 25,7,25,hs
Ye 26,8,26,hs
.endm
.macro Y1
Ya 0,0,0
Yk 1,1,1
Yb 4,0,19
Yq 5,1,20
Ye 0,4,0,hs
Ye 1,5,1,hs
Yb 0,19,0
sbc x1,x20,x1
.endm
.macro YC d,s,a,b
Ym 2,\a,\b
Yh 3,\a,\b
Ya \d,\s,7
adc x3,x3,xzr
Ya \d,\d,2
adc x7,x3,xzr
.endm
.macro YN
Yi 8,0
Yi 9,0
Yi 10,0
Yi 11,0
Yi 12,0
Yi 13,0
Yi 14,0
Yi 15,0
.endm
.macro YT a
Ym 4,0,\a
Ym 5,1,\a
Ym 6,2,\a
Ym 7,3,\a
Yh 14,0,\a
Yh 15,1,\a
Yh 16,2,\a
Yh 17,3,\a
Ya 5,5,14
Yc 6,6,15
Yc 7,7,16
adc x17,x17,xzr
.endm
.macro YR a,b,c,d,e,f,g
Ym 1,\a,0
Ym 4,1,20
Ym 5,1,21
Ym 6,1,22
Ym 7,1,23
adds xzr,x\a,x4
Yc \b,\b,5
Yc \c,\c,6
Yc \d,\d,7
adcs x\e,x\e,xzr
adc x\f,\g,xzr
Yh 4,1,20
Yh 5,1,21
Yh 6,1,22
Yh 7,1,23
Y5 \b,\c,\d,\e,\f,4,5,6,7
.endm
.macro YF a,b,c,d
Yb 4,\a,20
Yq 5,\b,21
Yq 6,\c,22
Yq 7,\d,23
.endm
.macro YK a,b,c,d
Ye \a,4,\a,hs
Ye \b,5,\b,hs
Ye \c,6,\c,hs
Ye \d,7,\d,hs
.endm
.macro YD
Yp 5,6,19,128
Ya 0,0,5
Yc 1,1,6
Yp 5,6,19,144
Yc 2,2,5
Yc 3,3,6
ldr x5,[x19,#160]
Yk 4,4,5
.endm
.p2align 4
.globl w5170_la_unit4_ls64_asm
w5170_la_unit4_ls64_asm:
cbz x1,.L_4
YP 112
str x2,[sp,#96]
Yv 19,0
ld64b x20,[x2]
Yp 28,29,2,64
subs x30,x1,#10
b.lo .L_1
.L_0:
ldp x16,x17,[x19],#16
ld64b x8,[x16]
ld64b x0,[x17]
Y6
ldp x16,x17,[x19],#16
ld64b x0,[x16]
Y6
ld64b x0,[x17]
Y6
ldp x16,x17,[x19],#16
ld64b x0,[x16]
Y6
Y7
ld64b x8,[x17]
ldp x16,x17,[x19],#16
ld64b x0,[x16]
Y6
ld64b x0,[x17]
Y6
ldp x16,x17,[x19],#16
ld64b x0,[x16]
Y6
ld64b x0,[x17]
Y6
Y7
subs x30,x30,#10
b.hs .L_0
.L_1:
adds x30,x30,#10
b.eq .L_3
.L_2:
ldr x16,[x19],#8
ld64b x0,[x16]
Y5 20,21,22,23,28,0,1,2,3
Y5 24,25,26,27,29,4,5,6,7
subs x30,x30,#1
b.ne .L_2
.L_3:
ldr x16,[sp,#96]
st64b x20,[x16]
Ys 28,29,16,64
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#112
.L_4:
ret
.p2align 4
.globl w5170_la_tgcsr_ext32_ls64_asm
w5170_la_tgcsr_ext32_ls64_asm:
cbz x1,.L_d
YP 112
Yv 14,2
Yg 15,2,1024
cmp x1,#1
b.ne .L_7
ldr x9,[x0]
and x17,x9,#255
lsr x9,x9,#8
add x16,x3,x9,lsl #10
Yi 30,16
cmp x17,#4
b.hi .L_6
.L_5:
ld64b x0,[x16]
Yg 16,16,64
ld64b x20,[x14]
ldp x28,x29,[x15]
Y8
st64b x20,[x14]
Yg 14,14,64
stp x28,x29,[x15],#16
subs x30,x30,#1
b.ne .L_5
b .L_c
.L_6:
ld64b x0,[x16]
Yg 16,16,64
ld64b x20,[x14]
ldp x28,x29,[x15]
Y9 0,1,2,3,20,21,22,23,28
Y9 4,5,6,7,24,25,26,27,29
st64b x20,[x14]
Yg 14,14,64
stp x28,x29,[x15],#16
subs x30,x30,#1
b.ne .L_6
b .L_c
.L_7:
stp x0,x1,[sp,#96]
Yv 19,3
Yi 30,16
.L_8:
ld64b x20,[x14]
ldp x28,x29,[x15]
ldp x12,x13,[sp,#96]
.L_9:
ldr x9,[x12],#8
and x17,x9,#255
lsr x9,x9,#8
add x16,x19,x9,lsl #10
ld64b x0,[x16]
cmp x17,#4
b.hi .L_a
Y8
subs x13,x13,#1
b.ne .L_9
b .L_b
.L_a:
Y9 0,1,2,3,20,21,22,23,28
Y9 4,5,6,7,24,25,26,27,29
subs x13,x13,#1
b.ne .L_9
.L_b:
st64b x20,[x14]
Yg 14,14,64
stp x28,x29,[x15],#16
Yg 19,19,64
subs x30,x30,#1
b.ne .L_8
.L_c:
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#112
.L_d:
ret
.p2align 4
.globl w5170_la_row_tail_z6_ls64_asm
w5170_la_row_tail_z6_ls64_asm:
cbz x2,.L_h
YP 144
ld64b x20,[x3]
Yv 28,1
Yv 29,0
Yv 30,2
Yv 19,3
.L_e:
Yg 16,28,192
ld64b x8,[x16]
Yg 16,28,64
ld64b x0,[x16]
Yg 16,28,128
ldp x14,x15,[x16]
Ya 0,0,14
Yc 1,1,15
Yp 14,15,16,16
Yc 2,2,14
Yc 3,3,15
Yk 10,10,12
Yp 14,15,16,32
Ya 4,4,14
Yc 5,5,15
Yp 14,15,16,48
Yc 6,6,14
Yc 7,7,15
Yk 11,11,13
Yb 0,0,4
Yq 1,1,5
Yq 2,2,6
Yq 3,3,7
Yq 4,10,11
b.hs .L_f
YD
.L_f:
Yx 5,4,3,61
Yh 5,5,24
Ym 6,5,20
Ym 7,5,21
Ym 10,5,22
Ym 11,5,23
Yh 14,5,20
Yh 15,5,21
Yh 16,5,22
Ya 7,7,14
Yc 10,10,15
Yk 11,11,16
Yb 0,0,6
Yq 1,1,7
Yq 2,2,10
sbc x3,x3,x11
YF 0,1,2,3
YK 0,1,2,3
stp x0,x1,[sp,#96]
stp x2,x3,[sp,#112]
ld64b x0,[x28]
Yg 16,28,128
Yp 14,15,16,32
Ya 0,0,14
Yc 1,1,15
Yp 14,15,16,48
Yc 2,2,14
Yc 3,3,15
Yk 8,8,13
ldp x14,x15,[x16]
Ya 4,4,14
Yc 5,5,15
Yp 14,15,16,16
Yc 6,6,14
Yc 7,7,15
Yk 9,9,12
Yb 0,0,4
Yq 1,1,5
Yq 2,2,6
Yq 3,3,7
Yq 4,8,9
b.hs .L_g
YD
.L_g:
Ym 8,0,25
Ym 9,1,25
Ym 10,2,25
Ym 11,3,25
Ym 12,4,25
Yh 14,0,25
Yh 15,1,25
Yh 16,2,25
Yh 17,3,25
Yh 13,4,25
Y5 9,10,11,12,13,14,15,16,17
Yp 14,15,19,192
Ya 8,8,14
Yc 9,9,15
Yp 14,15,19,208
Yc 10,10,14
Yc 11,11,15
Yp 14,15,19,224
Yc 12,12,14
Yk 13,13,15
ldp x0,x1,[sp,#96]
ldp x2,x3,[sp,#112]
YT 26
Yb 8,8,4
Yq 9,9,5
Yq 10,10,6
Yq 11,11,7
Yq 12,12,17
sbc x13,x13,xzr
YT 27
Yb 9,9,4
Yq 10,10,5
Yq 11,11,6
Yq 12,12,7
sbc x13,x13,x17
ldr x0,[x19,#64]
YR 8,9,10,11,12,13,x13
YR 9,10,11,12,13,14,xzr
YF 10,11,12,13
sbcs xzr,x14,xzr
YK 10,11,12,13
stp x10,x11,[x29],#16
stp x12,x13,[x29],#16
Yg 28,28,256
subs x30,x30,#1
b.ne .L_e
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#144
.L_h:
ret
.p2align 4
.globl w5170_sm_mont8_ls64_asm
w5170_sm_mont8_ls64_asm:
YP 112
stp x0,x1,[sp,#96]
Yv 19,4
Yv 29,2
ld64b x20,[x3]
YN
Yi 28,0
Yi 17,0
.L_i:
ldr x16,[sp,#104]
Yr 16,16,17
Yi 7,0
Yp 0,1,29,0
Ym 2,16,0
Yh 3,16,0
Ya 8,8,2
adc x7,x3,xzr
YC 9,9,16,1
Yp 0,1,29,16
YC 10,10,16,0
YC 11,11,16,1
Yp 0,1,29,32
YC 12,12,16,0
YC 13,13,16,1
Yp 0,1,29,48
YC 14,14,16,0
YC 15,15,16,1
Ya 28,28,7
adc x4,xzr,xzr
Ym 6,8,19
Yh 7,6,20
cmp x8,#1
adc x7,x7,xzr
YC 8,9,6,21
YC 9,10,6,22
YC 10,11,6,23
YC 11,12,6,24
YC 12,13,6,25
YC 13,14,6,26
YC 14,15,6,27
Ya 15,28,7
adc x28,x4,xzr
Yg 17,17,1
cmp x17,#8
b.lo .L_i
Yb 0,8,20
Yq 1,9,21
Yq 2,10,22
Yq 3,11,23
Yq 4,12,24
Yq 5,13,25
Yq 6,14,26
Yq 7,15,27
sbcs xzr,x28,xzr
Ye 8,0,8,hs
Ye 9,1,9,hs
Ye 10,2,10,hs
Ye 11,3,11,hs
Ye 12,4,12,hs
Ye 13,5,13,hs
Ye 14,6,14,hs
Ye 15,7,15,hs
ldr x16,[sp,#96]
st64b x8,[x16]
YE 112
.p2align 4
.globl w5170_fb_roots_p68_ls64_asm
w5170_fb_roots_p68_ls64_asm:
tbz x0,#0,.L_j
tbz x0,#2,.L_k
.L_j:
Yi 0,0
ret
.L_k:
YP 144
Yv 19,0
Yv 20,1
Yv 22,2
Yv 21,19
Yi 5,2
Yu 4,19,21,5
Ym 21,21,4
Yu 4,19,21,5
Ym 21,21,4
Yu 4,19,21,5
Ym 21,21,4
Yu 4,19,21,5
Ym 21,21,4
Yu 4,19,21,5
Ym 21,21,4
neg x21,x21
Yx 27,20,19,26
Yg 27,27,1
Yi 25,0
Yi 26,1
Y0 4,42,22
Y0 4,42,22
Y0 6,44,20
tbnz x19,#1,.L_u
sub x4,x19,#1
rbit x5,x4
clz x5,x5
str x5,[sp,#96]
Yi 6,64
sub x6,x6,x5
lsr x16,x4,x5
lsl x7,x20,x6
orr x16,x16,x7
lsr x17,x20,x5
stp x16,x17,[sp,#112]
lsr x16,x16,#1
orr x16,x16,x17,lsl #63
lsr x17,x17,#1
bl .L_Q
Yv 27,0
Yv 28,1
Y1
stp x0,x1,[sp,#128]
Yv 2,27
Yv 3,28
bl .L_O
eor x4,x0,x25
eor x5,x1,x26
orr x4,x4,x5
cbz x4,.L_t
Yv 23,0
Yv 24,1
Yi 6,3
udiv x4,x19,x6
Yu 4,4,6,19
add x4,x4,x20
udiv x5,x4,x6
Yu 4,5,6,4
cmp x4,#2
b.eq .L_o
Yi 6,5
udiv x4,x19,x6
Yu 4,4,6,19
add x4,x4,x20
udiv x5,x4,x6
Yu 4,5,6,4
cmp x4,#2
b.eq .L_o
cmp x4,#3
b.eq .L_o
Yi 6,7
udiv x4,x19,x6
Yu 4,4,6,19
add x4,x4,x20,lsl #1
udiv x5,x4,x6
Yu 4,5,6,4
mov x5,#0x68
lsr x5,x5,x4
tbnz x5,#0,.L_o
Yi 6,11
.L_l:
str x6,[sp,#104]
ldp x16,x17,[sp,#112]
bl .L_V
Yv 27,0
Yv 28,1
ldr x16,[sp,#96]
sub x16,x16,#1
.L_m:
cbz x16,.L_n
bl .L_N
sub x16,x16,#1
b .L_m
.L_n:
eor x4,x0,x25
eor x5,x1,x26
orr x4,x4,x5
cbnz x4,.L_p
ldr x6,[sp,#104]
Yg 6,6,2
b .L_l
.L_o:
ldp x16,x17,[sp,#112]
bl .L_V
Yv 27,0
Yv 28,1
.L_p:
eor x4,x23,x25
eor x5,x24,x26
orr x4,x4,x5
cbz x4,.L_t
Yv 0,23
Yv 1,24
Yi 16,0
.L_q:
bl .L_N
Yg 16,16,1
eor x4,x0,x25
eor x5,x1,x26
orr x4,x4,x5
cbnz x4,.L_q
ldr x17,[sp,#96]
str x16,[sp,#96]
sub x17,x17,x16
sub x17,x17,#1
Yv 0,27
Yv 1,28
.L_r:
cbz x17,.L_s
bl .L_N
sub x17,x17,#1
b .L_r
.L_s:
Yv 27,0
Yv 28,1
ldp x2,x3,[sp,#128]
bl .L_O
stp x0,x1,[sp,#128]
Yv 0,27
Yv 1,28
bl .L_N
Yv 27,0
Yv 28,1
Yv 2,23
Yv 3,24
bl .L_O
Yv 23,0
Yv 24,1
b .L_p
.L_t:
ldp x0,x1,[sp,#128]
b .L_v
.L_u:
adds x16,x19,#1
adc x17,x20,xzr
Yx 16,17,16,2
lsr x17,x17,#2
bl .L_Q
.L_v:
Yi 2,1
Yi 3,0
bl .L_O
Ya 4,0,0
Yk 5,1,1
subs xzr,x4,x19
sbcs xzr,x5,x20
b.lo .L_w
Yb 0,19,0
sbc x1,x20,x1
.L_w:
Yv 23,0
Yv 24,1
Yv 0,19
Yv 1,20
bl .L_H
Yv 6,0
Yv 0,19
Yv 1,20
Yv 2,23
Yv 3,24
.L_x:
cbz x3,.L_A
Yx 7,1,0,4
Yx 8,3,2,4
Yg 8,8,1
udiv x9,x7,x8
Ym 10,9,2
Yh 11,9,2
Yd 11,9,3,11
Yb 0,0,10
sbc x1,x1,x11
.L_y:
Yb 10,0,2
Yq 11,1,3
b.lo .L_z
Yv 0,10
Yv 1,11
b .L_y
.L_z:
Yv 10,0
Yv 11,1
Yv 0,2
Yv 1,3
Yv 2,10
Yv 3,11
b .L_x
.L_A:
cbz x1,.L_D
.L_B:
Yx 7,1,0,4
lsr x8,x2,#4
Yg 8,8,1
udiv x9,x7,x8
cbz x9,.L_C
Ym 10,9,2
Yh 11,9,2
Yb 0,0,10
sbc x1,x1,x11
cbnz x1,.L_B
b .L_D
.L_C:
Yb 0,0,2
sbc x1,x1,xzr
cbnz x1,.L_C
.L_D:
cmp x2,x6
b.ls .L_E
udiv x9,x0,x2
Yu 10,9,2,0
Yv 0,2
Yv 2,10
b .L_D
.L_E:
Yv 25,2
Ym 4,2,2
Yh 5,2,2
Yb 4,19,4
sbc x5,x20,x5
tbnz x4,#0,.L_F
Yx 0,5,4,1
lsr x1,x5,#1
Yv 27,0
Yv 28,1
bl .L_H
Yv 7,0
Ym 8,7,7
Yh 9,7,7
eor x8,x8,x27
eor x9,x9,x28
orr x8,x8,x9
cbnz x8,.L_F
Yi 12,19
udiv x8,x25,x12
Yu 8,8,12,25
udiv x9,x7,x12
Yu 9,9,12,7
add x10,x9,x9,lsl #1
Yl 10,10,1
add x4,x8,x10
udiv x11,x4,x12
Yu 4,11,12,4
Yg 5,8,114
sub x5,x5,x10
udiv x11,x5,x12
Yu 5,11,12,5
movz x13,#0x1982
movk x13,#0x4,lsl #16
lsr x14,x13,x4
and x14,x14,#1
lsr x15,x13,x5
and x15,x15,#1
orr x0,x14,x15,lsl #1
cbz x0,.L_G
Ys 23,24,22,0
Ys 25,7,22,16
b .L_G
.L_F:
Yi 0,0
.L_G:
YE 144
.L_H:
orr x4,x0,x1
cbz x4,.L_M
cbnz x1,.L_J
clz x4,x0
Yi 5,65
sub x5,x5,x4
lsr x5,x5,#1
Yi 6,1
lsl x6,x6,x5
.L_I:
udiv x8,x0,x6
add x8,x8,x6
lsr x8,x8,#1
cmp x8,x6
b.hs .L_L
Yv 6,8
b .L_I
.L_J:
clz x4,x1
Yi 5,129
sub x5,x5,x4
lsr x5,x5,#1
Yi 6,1
lsl x6,x6,x5
Yx 4,1,0,28
and x5,x0,#0xfffffff
.L_K:
udiv x8,x4,x6
Yu 9,8,6,4
orr x9,x5,x9,lsl #28
udiv x10,x9,x6
add x8,x10,x8,lsl #28
add x8,x8,x6
lsr x8,x8,#1
cmp x8,x6
b.hs .L_L
Yv 6,8
b .L_K
.L_L:
Yv 0,6
ret
.L_M:
Yi 0,0
ret
.L_N:
Ym 4,0,0
Yh 5,0,0
Ym 7,0,1
Yh 6,0,1
Ya 7,7,7
Yc 6,6,6
adc x8,xzr,xzr
Ya 5,5,7
Yk 6,6,8
Yd 6,1,1,6
b .L_P
.L_O:
Ym 4,0,2
Yh 5,0,2
Ym 7,0,3
Yh 6,0,3
Ya 5,5,7
adc x6,x6,xzr
Ym 7,1,2
Yh 8,1,2
Ya 5,5,7
Yk 6,6,8
Yd 6,1,3,6
.L_P:
Ym 9,4,21
Yh 10,9,19
Ym 11,9,20
Yh 12,9,20
Ya 10,10,11
adc x12,x12,xzr
cmp x4,#1
Yc 5,5,10
Yc 6,6,12
adc x7,xzr,xzr
Ym 9,5,21
Yh 10,9,19
Ym 11,9,20
Yh 12,9,20
Ya 10,10,11
adc x12,x12,xzr
cmp x5,#1
Yc 0,6,10
Yk 1,7,12
Yb 4,0,19
Yq 5,1,20
Ye 0,4,0,hs
Ye 1,5,1,hs
ret
.L_Q:
stp x29,x30,[sp,#-16]!
Yv 0,25
Yv 1,26
cbnz x17,.L_R
cbz x16,.L_U
clz x14,x16
lsl x17,x16,x14
Yi 16,0
Yi 15,64
sub x15,x15,x14
b .L_S
.L_R:
clz x14,x17
Yi 15,128
sub x15,x15,x14
Yi 13,64
sub x13,x13,x14
lsl x17,x17,x14
lsr x4,x16,x13
orr x17,x17,x4
lsl x16,x16,x14
.L_S:
bl .L_N
tbz x17,#63,.L_T
Y1
.L_T:
Yx 17,17,16,63
Yl 16,16,1
subs x15,x15,#1
b.ne .L_S
.L_U:
ldp x29,x30,[sp],#16
ret
.L_V:
stp x29,x30,[sp,#-16]!
Yv 27,6
Yx 28,20,19,26
Yg 28,28,1
Yv 0,25
Yv 1,26
cbnz x17,.L_W
cbz x16,.L_Z
clz x14,x16
lsl x17,x16,x14
Yi 16,0
Yi 15,64
sub x15,x15,x14
b .L_X
.L_W:
clz x14,x17
Yi 15,128
sub x15,x15,x14
Yi 13,64
sub x13,x13,x14
lsl x17,x17,x14
lsr x4,x16,x13
orr x17,x17,x4
lsl x16,x16,x14
.L_X:
bl .L_N
tbz x17,#63,.L_Y
Ym 4,0,27
Yh 5,0,27
Yd 5,1,27,5
Yx 6,5,4,26
udiv x7,x6,x28
Ym 8,7,19
Yh 9,7,19
Yd 9,7,20,9
Yb 0,4,8
sbc x1,x5,x9
Yb 8,0,19
Yq 9,1,20
Ye 0,8,0,hs
Ye 1,9,1,hs
.L_Y:
Yx 17,17,16,63
Yl 16,16,1
subs x15,x15,#1
b.ne .L_X
.L_Z:
ldp x29,x30,[sp],#16
ret
.p2align 4
.globl w5170_desc_direct_hit8_ls64_asm
w5170_desc_direct_hit8_ls64_asm:
//@seg w5170_desc_direct_hit8
ld64b x8,[x5]
Yg 5,5,64
staddb w1,[x8]
staddb w1,[x9]
staddb w1,[x10]
staddb w1,[x11]
staddb w1,[x12]
staddb w1,[x13]
staddb w1,[x14]
staddb w1,[x15]
//@end
ret
.p2align 4
.globl w5170_desc_norm_td_ls64_asm
w5170_desc_norm_td_ls64_asm:
stp x29,x30,[sp,#-96]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
Yv 19,0
Yv 20,1
Yv 21,2
ld64b x8,[x19]
cbz x21,.L_05
.L_00:
ldp x3,x4,[x20],#16
and x22,x3,#0xffff
ubfx x23,x3,#16,#16
Yv 0,8
Yi 1,0
Ym 6,9,23
Yh 7,9,23
Ya 0,0,6
Yk 1,1,7
ubfx x5,x3,#32,#16
Ym 6,10,5
Yh 7,10,5
Ya 0,0,6
Yk 1,1,7
lsr x5,x3,#48
Ym 6,11,5
Yh 7,11,5
Ya 0,0,6
Yk 1,1,7
and x5,x4,#0xffff
Ym 6,12,5
Yh 7,12,5
Ya 0,0,6
Yk 1,1,7
ubfx x5,x4,#16,#16
Ym 6,13,5
Yh 7,13,5
Ya 0,0,6
Yk 1,1,7
ubfx x5,x4,#32,#16
Ym 6,14,5
Yh 7,14,5
Ya 0,0,6
Yk 1,1,7
lsr x5,x4,#48
Ym 6,15,5
Yh 7,15,5
Ya 0,0,6
Yk 1,1,7
Ym 6,1,23
Ya 0,0,6
csinc x7,xzr,xzr,cc
Yd 0,7,23,0
udiv x6,x0,x22
Yu 0,6,22,0
cbnz x0,.L_04
.L_01:
st64b x8,[x19]
Yi 24,0
Yg 25,19,64
Yi 26,8
.L_02:
ldr x0,[x25,#-8]!
lsr x5,x0,#32
orr x5,x5,x24,lsl #32
udiv x6,x5,x22
Yu 24,6,22,5
and x5,x0,#0xffffffff
orr x5,x5,x24,lsl #32
udiv x7,x5,x22
Yu 24,7,22,5
orr x0,x7,x6,lsl #32
str x0,[x25]
subs x26,x26,#1
b.ne .L_02
cbnz x24,.L_03
ld64b x8,[x19]
b .L_01
.L_03:
st64b x8,[x19]
.L_04:
subs x21,x21,#1
b.ne .L_00
.L_05:
st64b x8,[x19]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
ret
