.arch armv8.7-a+ls64+lse
.text
.macro A5 a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro A2 a,b
ld64b x\a,[x\b]
.endm
.macro AA a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro Aa a,b
st64b x\a,[x\b]
.endm
.macro Ac a,b
adc x\a,x\b,xzr
.endm
.macro C0 a,b,c
ldp x\a,x\b,[sp],#\c
.endm
.macro Ai a,b
ldr x\a,[sp,#\b]
.endm
.macro Ak a,b,c,d
orr x\a,x\b,x\c,lsl #\d
.endm
.macro YF
A5 25,26,64
A5 23,24,48
A5 21,22,32
A5 19,20,16
.endm
.macro gI
clz x14,x17
J 15,128
AB 15,15,14
J 13,64
AB 13,13,14
lsl x17,x17,x14
lsr x4,x16,x13
AR 17,17,4
lsl x16,x16,x14
.endm
.macro Y1
ldp x16,x17,[x19],#16
A2 0,16
h
.endm
.macro AP
L 0,0,6
a 1,1,7
.endm
.macro YK
Aa 20,14
Q 14,14,64
stp x28,x29,[x15],#16
.endm
.macro BB
V 4,19,21,5
H 21,21,4
.endm
.macro gJ
A1 4,19,6
V 4,4,6,19
Aq 4,4,20
A1 5,4,6
V 4,5,6,4
A7 4,2
YE .L_o
.endm
.macro BE
D 27,0
D 28,1
.endm
.macro YN
AY 4,0,25
AY 5,1,26
AR 4,4,5
.endm
.macro gK
clz x14,x16
lsl x17,x16,x14
J 16,0
J 15,64
AB 15,15,14
.endm
.macro gL
I 10,9,19
H 11,9,20
I 12,9,20
L 10,10,11
Ac 12,12
.endm
.macro gM
l 0,1,2,3,20,21,22,23,28
l 4,5,6,7,24,25,26,27,29
.endm
.macro gN
Aq 8,8,6
A9 8,8,1
Av 8,6
b.hs .L_L
D 6,8
.endm
.macro gO
A2 0,16
Q 16,16,64
A2 20,14
Aw 28,29,15
.endm
.macro gP
AB 5,5,4
A9 5,5,1
J 6,1
lsl x6,x6,x5
.endm
.macro gQ
S 17,17,16,63
j 16,16,1
AZ 15,15,1
.endm
.macro gR
O 0,0,4
K 1,1,5
K 2,2,6
K 3,3,7
.endm
.macro gS
A5 27,28,80
YF
C0 29,30,112
.endm
.macro YR
D 23,0
D 24,1
.endm
.macro gT
and x17,x9,#255
A9 9,9,8
.endm
.macro gU
A5 16,17,112
bl .L_V
BE
.endm
.macro Y7
A2 0,17
h
.endm
.macro AC a
AZ \a,\a,1
.endm
.macro Y8 a
sub \a,\a,#1
.endm
.macro AU a,b,c
ldur x\a,[x\b,#\c]
.endm
.macro Af a,b,c
stur x\a,[x\b,#\c]
.endm
.macro B a,b,c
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
B \i,\i,\j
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
B \i,\j,\i
.endm
.macro R i,j,k
B \i,\j,\k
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
B 0,0,8
B 1,1,9
B 2,2,10
B 3,3,11
B 4,4,12
B 5,5,13
B 6,6,14
B 7,7,15
.endr
B 0,0,1
B 2,2,3
B 4,4,5
B 6,6,7
B 0,0,2
B 4,4,6
B 0,0,4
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
E1 3,14
.endm
.macro AH
AG 11,-4611686018427387904
.endm
.macro AI
R 17,17,14,0
.endm
.macro AJ
gX 14,24,63
.endm
.macro B5
AB 16,16,17
.endm
.macro AO
Aq 16,17,16
.endm
.macro AQ
R 8,8,3,11
.endm
.macro AT
Aq 8,11,8
.endm
.macro AV
U 12,13,23
.endm
.macro AW
AB 8,8,11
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
A7 0,0
.endm
.macro BA
E1 8,96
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
.macro Al i,j
mov x\i,x\j
.endm
.macro A7 i,j
cmp x\i,#\j
.endm
.macro YD i,j,k
adc x\i,x\j,x\k
.endm
.macro C2 i,j
sbcs xzr,x\i,x\j
.endm
.macro AF i,j,k,l
stp x\i,x\j,[x\k,#\l]
.endm
.macro A6 i
mov x\i,xzr
.endm
.macro E1 i,j
mov w\i,#\j
.endm
.macro Aq i,j,k
add x\i,x\j,x\k
.endm
.macro gV i,j,k,l
madd x\i,x\j,x\k,x\l
.endm
.macro gW i,j,k
str x\i,[x\j,x\k,lsl #3]
.endm
.macro AB i,j,k
sub x\i,x\j,x\k
.endm
.macro Av i,j
cmp x\i,x\j
.endm
.macro Ax i,j,k,l
add x\i,x\j,x\k,lsl #\l
.endm
.macro AG i,j
mov x\i,#\j
.endm
.macro Aw i,j,k
ldp x\i,x\j,[x\k]
.endm
.macro YT i,j,k
cneg x\i,x\j,\k
.endm
.macro gX i,j,k
asr x\i,x\j,#\k
.endm
.macro C1 i,j
ldr x\i,[x\j]
.endm
.macro AM i,j,k
ldr w\i,[x\j,#\k]
.endm
.macro AR i,j,k
orr x\i,x\j,x\k
.endm
.macro gp i,j,k,l
orr x\i,x\j,x\k,lsr #\l
.endm
.macro AL i,j
str x\i,[x\j]
.endm
.macro gq i,j,k
subs x\i,x\j,x\k
.endm
.macro AE i,j,k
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
.macro E0 i
b.ls \i
.endm
.macro go i,j,k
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
.macro Yr i,j,k,l
smaddl x\i,w\j,w\k,x\l
.endm
.macro Au i,j,k
ldr x\i,[x\j,x\k]
.endm
.macro AK i
b.lo \i
.endm
.macro YE i
b.eq \i
.endm
.macro A8 i,j
cbnz x\i,\j
.endm
.macro CN i,j
ldr w\i,[sp,#\j]
.endm
.macro Ay i,j
str w\i,[sp,#\j]
.endm
.macro gY i,j
mov w\i,w\j
.endm
.macro A4 i
b.ne \i
.endm
.macro gn i,j,k
lsl x\i,x\j,#\k
.endm
.macro AY i,j,k
eor x\i,x\j,x\k
.endm
.macro BF i,j,k,l
subs x\i,x\j,x\k,asr #\l
.endm
.macro A9 i,j,k
lsr x\i,x\j,#\k
.endm
.macro A3 i,j
cbz x\i,\j
.endm
.macro E2 i,j,k
add w\i,w\j,#\k
.endm
.macro A1 i,j,k
udiv x\i,x\j,x\k
.endm
.macro AZ i,j,k
subs x\i,x\j,#\k
.endm
.macro Ar i
b.lt \i
.endm
.macro Ab
sub w8,w8,#1024,lsl #12
cmn w8,#2048,lsl #12
E0 .L0
A 8,192
.endm
.macro BI
E1 11,96
Yr 10,10,11,3
Yr 9,9,11,3
gY 11,5
.endm
.macro BJ
N 0,3024
N 1,1664
N 2,2820
N 3,512
.endm
.macro BK
Al 0,24
Al 1,23
Al 2,22
Al 3,21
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
AF 14,0,16,48
F 14,17,17,80
AF 2,4,16,64
F 0,2,16,80
.endm
.macro BY
AF 2,4,16,16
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
AZ 11,11,1
U 12,12,14
AB 12,13,12
str x12,[x9],#8
.endm
.macro Bd
M 8,24,8
stur x8,[x19,#96]
C 8,24,16
C 11,28,16
.endm
.macro Be
AF 14,17,16,80
gn 14,15,3
Aw 16,0,11
C1 17,13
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
E0 .L2
.endm
.macro B6
Y 12,12,14
AG 14,-1
YD 13,13,14
Av 12,24
C2 13,14
AK .Lh
.endm
.macro BN
Al 6,25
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
AL 8,24
gW 8,1,17
C 8,28,8
.endm
.macro BP
A 11,312
M 8,24,64
AL 8,11
.endm
.macro BQ
A 11,104
M 8,24,72
AL 8,11
.endm
.macro BR
A 11,96
M 8,24,80
AL 8,11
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
AF 8,20,23,32
F 20,21,23,56
F 8,4,30,56
.endm
.macro Bz
AF 14,0,16,32
F 14,0,17,48
F 6,7,17,64
.endm
.macro C4
go 8,11,23
F 22,11,30,24
F 8,20,23,24
.endm
.macro C5
C 8,30,88
F 20,4,30,72
F 22,21,23,72
.endm
.macro G6
Aw 2,4,16
F 6,7,17,16
F 19,20,16,16
.endm
.macro C6
ldr x12,[x10],#8
C1 13,9
AZ 11,11,1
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
AF 11,8,23,80
Aw 11,4,24
C1 8,28
.endm
.macro C9
YT 13,13,mi
A7 14,0
YT 14,14,mi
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
gp 8,8,9,54
A8 8,.Lq
.endm
.macro BC
T 13,13,23
gq 12,24,12
AG 24,-2305843009213693951
AE 13,14,13
AG 14,-1152921504606846976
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
AL 8,6
.endm
.macro CE
AG 6,-1
AG 7,-9223372036854775807
.endm
.macro B1
sub x8,x8,#128,lsl #12
cmn x8,#256,lsl #12
E0 .L1g
A 8,104
E1 10,96
N 9,3024
gV 8,8,10,9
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
YD 13,13,10
Av 11,12
C2 13,10
AK .Ld
.endm
.macro M2
Y 14,9,11
YD 13,13,10
Av 14,12
C2 13,10
AK .Ld
.endm
.macro BU
M 8,24,48
AL 8,0
.endm
.macro k n
stp x29,x30,[sp,#-\n]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
.endm
.macro gF n
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#\n
ret
.endm
.macro f a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro m a,b,c,d
stp x\a,x\b,[x\c,#\d]
.endm
.macro H a,b,c
mul x\a,x\b,x\c
.endm
.macro I a,b,c
umulh x\a,x\b,x\c
.endm
.macro i a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro V a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro L a,b,c
adds x\a,x\b,x\c
.endm
.macro X a,b,c
adcs x\a,x\b,x\c
.endm
.macro a a,b,c
adc x\a,x\b,x\c
.endm
.macro O a,b,c
subs x\a,x\b,x\c
.endm
.macro K a,b,c
sbcs x\a,x\b,x\c
.endm
.macro gx a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro W a,b,c,d
csel x\a,x\b,x\c,\d
.endm
.macro S a,b,c,d
extr x\a,x\b,x\c,#\d
.endm
.macro D a,b
mov x\a,x\b
.endm
.macro J a,b
mov x\a,#\b
.endm
.macro Q a,b,c
add x\a,x\b,#\c
.endm
.macro j a,b,c
lsl x\a,x\b,#\c
.endm
.macro n a,b,c,d,e,f,g,h
adds x\a,x\a,x\e
adcs x\b,x\b,x\f
adcs x\c,x\c,x\g
adc x\d,x\d,x\h
.endm
.macro g a,b,c,d,e,f,g,h,i
adds x\a,x\a,x\f
adcs x\b,x\b,x\g
adcs x\c,x\c,x\h
adcs x\d,x\d,x\i
adc x\e,x\e,xzr
.endm
.macro h
n 8,9,10,11,0,1,2,3
n 12,13,14,15,4,5,6,7
.endm
.macro gC
g 20,21,22,23,28,8,9,10,11
g 24,25,26,27,29,12,13,14,15
.endm
.macro gD
S 3,3,2,62
S 2,2,1,62
S 1,1,0,62
j 0,0,2
S 7,7,6,62
S 6,6,5,62
S 5,5,4,62
j 4,4,2
g 20,21,22,23,28,0,1,2,3
g 24,25,26,27,29,4,5,6,7
.endm
.macro l a,b,c,d,e,f,g,h,i
H 8,\a,17
H 9,\b,17
H 10,\c,17
H 11,\d,17
g \e,\f,\g,\h,\i,8,9,10,11
I 8,\a,17
I 9,\b,17
I 10,\c,17
I 11,\d,17
n \f,\g,\h,\i,8,9,10,11
.endm
.macro o a,b,c
S 4,26,25,\a
udiv x6,x4,x27
S 26,26,25,\b
j 25,25,\c
H 7,6,19
I 8,6,19
i 8,6,20,8
O 25,25,7
sbc x26,x26,x8
O 7,25,19
K 8,26,20
W 25,7,25,hs
W 26,8,26,hs
.endm
.macro gB
L 0,0,0
a 1,1,1
O 4,0,19
K 5,1,20
W 0,4,0,hs
W 1,5,1,hs
O 0,19,0
sbc x1,x20,x1
.endm
.macro c d,s,a,b
H 2,\a,\b
I 3,\a,\b
L \d,\s,7
adc x3,x3,xzr
L \d,\d,2
adc x7,x3,xzr
.endm
.macro gw
J 8,0
J 9,0
J 10,0
J 11,0
J 12,0
J 13,0
J 14,0
J 15,0
.endm
.macro gH a
H 4,0,\a
H 5,1,\a
H 6,2,\a
H 7,3,\a
I 14,0,\a
I 15,1,\a
I 16,2,\a
I 17,3,\a
L 5,5,14
X 6,6,15
X 7,7,16
adc x17,x17,xzr
.endm
.macro gG a,b,c,d,e,f,g
H 1,\a,0
H 4,1,20
H 5,1,21
H 6,1,22
H 7,1,23
adds xzr,x\a,x4
X \b,\b,5
X \c,\c,6
X \d,\d,7
adcs x\e,x\e,xzr
adc x\f,\g,xzr
I 4,1,20
I 5,1,21
I 6,1,22
I 7,1,23
g \b,\c,\d,\e,\f,4,5,6,7
.endm
.macro gr a,b,c,d
O 4,\a,20
K 5,\b,21
K 6,\c,22
K 7,\d,23
.endm
.macro gu a,b,c,d
W \a,4,\a,hs
W \b,5,\b,hs
W \c,6,\c,hs
W \d,7,\d,hs
.endm
.macro gE
f 5,6,19,128
L 0,0,5
X 1,1,6
f 5,6,19,144
X 2,2,5
X 3,3,6
ldr x5,[x19,#160]
a 4,4,5
.endm
.p2align 4
.globl w5170_la_unit4_ls64_asm
w5170_la_unit4_ls64_asm:
A3 1,.L_4
k 112
str x2,[sp,#96]
D 19,0
A2 20,2
f 28,29,2,64
AZ 30,1,10
AK .L_1
.L_0:
ldp x16,x17,[x19],#16
A2 8,16
Y7
Y1
Y7
Y1
gC
A2 8,17
Y1
Y7
Y1
Y7
gC
AZ 30,30,10
b.hs .L_0
.L_1:
adds x30,x30,#10
YE .L_3
.L_2:
p 16,19,8
A2 0,16
g 20,21,22,23,28,0,1,2,3
g 24,25,26,27,29,4,5,6,7
AC 30
A4 .L_2
.L_3:
Ai 16,96
Aa 20,16
m 28,29,16,64
gS
.L_4:
ret
.p2align 4
.globl w5170_la_tgcsr_ext32_ls64_asm
w5170_la_tgcsr_ext32_ls64_asm:
A3 1,.L_d
k 112
D 14,2
Q 15,2,1024
A7 1,1
A4 .L_7
C1 9,0
gT
Ax 16,3,9,10
J 30,16
A7 17,4
b.hi .L_6
.L_5:
gO
gD
YK
AC 30
A4 .L_5
b .L_c
.L_6:
gO
gM
YK
AC 30
A4 .L_6
b .L_c
.L_7:
AA 0,1,96
D 19,3
J 30,16
.L_8:
A2 20,14
Aw 28,29,15
A5 12,13,96
.L_9:
p 9,12,8
gT
Ax 16,19,9,10
A2 0,16
A7 17,4
b.hi .L_a
gD
AC 13
A4 .L_9
b .L_b
.L_a:
gM
AC 13
A4 .L_9
.L_b:
YK
Q 19,19,64
AC 30
A4 .L_8
.L_c:
gS
.L_d:
ret
.p2align 4
.globl w5170_la_row_tail_z6_ls64_asm
w5170_la_row_tail_z6_ls64_asm:
A3 2,.L_h
k 144
A2 20,3
D 28,1
D 29,0
D 30,2
D 19,3
.L_e:
Q 16,28,192
A2 8,16
Q 16,28,128
A2 0,16
O 14,0,4
K 15,1,5
K 16,2,6
K 17,3,7
K 12,12,13
A2 0,28
gR
K 4,8,9
O 0,0,14
K 1,1,15
K 2,2,16
K 3,3,17
K 4,4,12
tbz x4,#63,.L_g
gE
.L_g:
AA 0,1,96
AA 2,3,112
D 9,4
Q 8,28,64
A2 0,8
gR
K 4,10,11
L 0,0,14
X 1,1,15
X 2,2,16
X 3,3,17
a 4,4,12
tbz x4,#63,.L_f
gE
.L_f:
S 5,4,3,61
I 5,5,24
H 6,5,20
H 7,5,21
H 10,5,22
H 11,5,23
I 14,5,20
I 15,5,21
I 16,5,22
L 7,7,14
X 10,10,15
a 11,11,16
O 0,0,6
K 1,1,7
K 2,2,10
AE 3,3,11
A5 4,5,96
A5 6,7,112
H 12,9,25
I 13,9,25
H 8,4,25
H 9,5,25
H 10,6,25
H 11,7,25
I 14,4,25
I 15,5,25
I 16,6,25
I 4,7,25
g 9,10,11,12,13,14,15,16,4
f 14,15,19,192
L 8,8,14
X 9,9,15
f 14,15,19,208
X 10,10,14
X 11,11,15
f 14,15,19,224
X 12,12,14
a 13,13,15
gH 26
O 8,8,4
K 9,9,5
K 10,10,6
K 11,11,7
K 12,12,17
sbc x13,x13,xzr
gH 27
O 9,9,4
K 10,10,5
K 11,11,6
K 12,12,7
AE 13,13,17
ldr x0,[x19,#64]
gG 8,9,10,11,12,13,x13
gG 9,10,11,12,13,14,xzr
gr 10,11,12,13
sbcs xzr,x14,xzr
gu 10,11,12,13
stp x10,x11,[x29],#16
stp x12,x13,[x29],#16
Q 28,28,256
AC 30
A4 .L_e
A5 27,28,80
YF
C0 29,30,144
.L_h:
ret
.p2align 4
.globl w5170_sm_mont8_ls64_asm
w5170_sm_mont8_ls64_asm:
k 112
AA 0,1,96
D 19,4
D 29,2
A2 20,3
gw
J 28,0
J 17,0
.L_i:
Ai 16,104
gx 16,16,17
J 7,0
f 0,1,29,0
H 2,16,0
I 3,16,0
L 8,8,2
Ac 7,3
c 9,9,16,1
f 0,1,29,16
c 10,10,16,0
c 11,11,16,1
f 0,1,29,32
c 12,12,16,0
c 13,13,16,1
f 0,1,29,48
c 14,14,16,0
c 15,15,16,1
L 28,28,7
adc x4,xzr,xzr
H 6,8,19
I 7,6,20
A7 8,1
Ac 7,7
c 8,9,6,21
c 9,10,6,22
c 10,11,6,23
c 11,12,6,24
c 12,13,6,25
c 13,14,6,26
c 14,15,6,27
L 15,28,7
Ac 28,4
Q 17,17,1
A7 17,8
AK .L_i
O 0,8,20
K 1,9,21
K 2,10,22
K 3,11,23
K 4,12,24
K 5,13,25
K 6,14,26
K 7,15,27
sbcs xzr,x28,xzr
W 8,0,8,hs
W 9,1,9,hs
W 10,2,10,hs
W 11,3,11,hs
W 12,4,12,hs
W 13,5,13,hs
W 14,6,14,hs
W 15,7,15,hs
Ai 16,96
Aa 8,16
gF 112
.p2align 4
.globl w5170_fb_roots_p68_ls64_asm
w5170_fb_roots_p68_ls64_asm:
tbz x0,#0,.L_j
tbz x0,#2,.L_k
.L_j:
J 0,0
ret
.L_k:
k 144
D 19,0
D 20,1
D 22,2
D 21,19
J 5,2
BB
BB
BB
BB
BB
neg x21,x21
S 27,20,19,26
Q 27,27,1
J 25,0
J 26,1
o 4,42,22
o 4,42,22
o 6,44,20
tbnz x19,#1,.L_u
sub x4,x19,#1
rbit x5,x4
clz x5,x5
str x5,[sp,#96]
J 6,64
AB 6,6,5
lsr x16,x4,x5
lsl x7,x20,x6
AR 16,16,7
lsr x17,x20,x5
AA 16,17,112
A9 16,16,1
Ak 16,16,17,63
A9 17,17,1
bl .L_Q
BE
gB
AA 0,1,128
D 2,27
D 3,28
bl .L_O
YN
A3 4,.L_t
YR
J 6,3
gJ
J 6,5
gJ
A7 4,3
YE .L_o
J 6,7
A1 4,19,6
V 4,4,6,19
Ax 4,4,20,1
A1 5,4,6
V 4,5,6,4
AG 5,0x68
lsr x5,x5,x4
tbnz x5,#0,.L_o
J 6,11
.L_l:
str x6,[sp,#104]
gU
Ai 16,96
Y8 x16
.L_m:
A3 16,.L_n
bl .L_N
Y8 x16
b .L_m
.L_n:
YN
A8 4,.L_p
Ai 6,104
Q 6,6,2
b .L_l
.L_o:
gU
.L_p:
AY 4,23,25
AY 5,24,26
AR 4,4,5
A3 4,.L_t
D 0,23
D 1,24
J 16,0
.L_q:
bl .L_N
Q 16,16,1
YN
A8 4,.L_q
Ai 17,96
str x16,[sp,#96]
AB 17,17,16
Y8 x17
D 0,27
D 1,28
.L_r:
A3 17,.L_s
bl .L_N
Y8 x17
b .L_r
.L_s:
BE
A5 2,3,128
bl .L_O
AA 0,1,128
D 0,27
D 1,28
bl .L_N
BE
D 2,23
D 3,24
bl .L_O
YR
b .L_p
.L_t:
A5 0,1,128
b .L_v
.L_u:
adds x16,x19,#1
Ac 17,20
S 16,17,16,2
A9 17,17,2
bl .L_Q
.L_v:
J 2,1
J 3,0
bl .L_O
L 4,0,0
a 5,1,1
subs xzr,x4,x19
C2 5,20
AK .L_w
O 0,19,0
AE 1,20,1
.L_w:
YR
D 0,19
D 1,20
bl .L_H
D 6,0
D 0,19
D 1,20
D 2,23
D 3,24
.L_x:
A3 3,.L_A
S 7,1,0,4
S 8,3,2,4
Q 8,8,1
A1 9,7,8
H 10,9,2
I 11,9,2
i 11,9,3,11
O 0,0,10
AE 1,1,11
.L_y:
O 10,0,2
K 11,1,3
AK .L_z
D 0,10
D 1,11
b .L_y
.L_z:
D 10,0
D 11,1
D 0,2
D 1,3
D 2,10
D 3,11
b .L_x
.L_A:
A3 1,.L_D
.L_B:
S 7,1,0,4
A9 8,2,4
Q 8,8,1
A1 9,7,8
A3 9,.L_C
H 10,9,2
I 11,9,2
O 0,0,10
AE 1,1,11
A8 1,.L_B
b .L_D
.L_C:
O 0,0,2
sbc x1,x1,xzr
A8 1,.L_C
.L_D:
Av 2,6
E0 .L_E
A1 9,0,2
V 10,9,2,0
D 0,2
D 2,10
b .L_D
.L_E:
D 25,2
H 4,2,2
I 5,2,2
O 4,19,4
AE 5,20,5
tbnz x4,#0,.L_F
S 0,5,4,1
A9 1,5,1
BE
bl .L_H
D 7,0
H 8,7,7
I 9,7,7
AY 8,8,27
AY 9,9,28
AR 8,8,9
A8 8,.L_F
J 12,19
A1 8,25,12
V 8,8,12,25
A1 9,7,12
V 9,9,12,7
Ax 10,9,9,1
j 10,10,1
Aq 4,8,10
A1 11,4,12
V 4,11,12,4
Q 5,8,114
AB 5,5,10
A1 11,5,12
V 5,11,12,5
movz x13,#0x1982
movk x13,#0x4,lsl #16
lsr x14,x13,x4
and x14,x14,#1
lsr x15,x13,x5
and x15,x15,#1
Ak 0,14,15,1
A3 0,.L_G
m 23,24,22,0
m 25,7,22,16
b .L_G
.L_F:
J 0,0
.L_G:
gF 144
.L_H:
AR 4,0,1
A3 4,.L_M
A8 1,.L_J
clz x4,x0
J 5,65
gP
.L_I:
A1 8,0,6
gN
b .L_I
.L_J:
clz x4,x1
J 5,129
gP
S 4,1,0,28
and x5,x0,#0xfffffff
.L_K:
A1 8,4,6
V 9,8,6,4
Ak 9,5,9,28
A1 10,9,6
Ax 8,10,8,28
gN
b .L_K
.L_L:
D 0,6
ret
.L_M:
J 0,0
ret
.L_N:
H 4,0,0
I 5,0,0
H 7,0,1
I 6,0,1
L 7,7,7
X 6,6,6
adc x8,xzr,xzr
L 5,5,7
a 6,6,8
i 6,1,1,6
b .L_P
.L_O:
H 4,0,2
I 5,0,2
H 7,0,3
I 6,0,3
L 5,5,7
Ac 6,6
H 7,1,2
I 8,1,2
L 5,5,7
a 6,6,8
i 6,1,3,6
.L_P:
H 9,4,21
gL
A7 4,1
X 5,5,10
X 6,6,12
adc x7,xzr,xzr
H 9,5,21
gL
A7 5,1
X 0,6,10
a 1,7,12
O 4,0,19
K 5,1,20
W 0,4,0,hs
W 1,5,1,hs
ret
.L_Q:
stp x29,x30,[sp,#-16]!
D 0,25
D 1,26
A8 17,.L_R
A3 16,.L_U
gK
b .L_S
.L_R:
gI
.L_S:
bl .L_N
tbz x17,#63,.L_T
gB
.L_T:
gQ
A4 .L_S
.L_U:
C0 29,30,16
ret
.L_V:
stp x29,x30,[sp,#-16]!
D 27,6
S 28,20,19,26
Q 28,28,1
D 0,25
D 1,26
A8 17,.L_W
A3 16,.L_Z
gK
b .L_X
.L_W:
gI
.L_X:
bl .L_N
tbz x17,#63,.L_Y
H 4,0,27
I 5,0,27
i 5,1,27,5
S 6,5,4,26
A1 7,6,28
H 8,7,19
I 9,7,19
i 9,7,20,9
O 0,4,8
AE 1,5,9
O 8,0,19
K 9,1,20
W 0,8,0,hs
W 1,9,1,hs
.L_Y:
gQ
A4 .L_X
.L_Z:
C0 29,30,16
ret
.p2align 4
.globl w5170_desc_direct_hit8_ls64_asm
w5170_desc_direct_hit8_ls64_asm:
//@seg w5170_desc_direct_hit8
ld64b x8,[x5]
Q 5,5,64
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
AA 19,20,16
AA 21,22,32
AA 23,24,48
AA 25,26,64
D 19,0
D 20,1
D 21,2
A2 8,19
A3 21,.L8
.L1:
ldp x3,x4,[x20],#16
and x22,x3,#0xffff
ubfx x23,x3,#16,#16
D 0,8
J 1,0
H 6,9,23
I 7,9,23
AP
ubfx x5,x3,#32,#16
H 6,10,5
I 7,10,5
AP
A9 5,3,48
H 6,11,5
I 7,11,5
AP
and x5,x4,#0xffff
H 6,12,5
I 7,12,5
AP
ubfx x5,x4,#16,#16
H 6,13,5
I 7,13,5
AP
ubfx x5,x4,#32,#16
H 6,14,5
I 7,14,5
AP
A9 5,4,48
H 6,15,5
I 7,15,5
AP
H 6,1,23
L 0,0,6
csinc x7,xzr,xzr,cc
i 0,7,23,0
A1 6,0,22
V 0,6,22,0
A8 0,.L6
.L3:
Aa 8,19
J 24,0
Q 25,19,64
J 26,8
.L4:
ldr x0,[x25,#-8]!
A9 5,0,32
Ak 5,5,24,32
A1 6,5,22
V 24,6,22,5
and x5,x0,#0xffffffff
Ak 5,5,24,32
A1 7,5,22
V 24,7,22,5
Ak 0,7,6,32
AL 0,25
AC 26
A4 .L4
A8 24,.L5
A2 8,19
b .L3
.L5:
Aa 8,19
.L6:
AC 21
A4 .L1
.L8:
Aa 8,19
YF
C0 29,30,96
ret
