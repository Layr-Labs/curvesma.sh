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
.macro m
//@end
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
.purgem A
.purgem C
.purgem D
.purgem E
.purgem F
.purgem G
.purgem H
.purgem J0
.purgem J1
.purgem J2
.purgem J3
.purgem J4
.purgem J5
.purgem J6
.purgem J7
.purgem J8
.purgem JB
.purgem JJ
.purgem JR
.purgem JS
.purgem Jr
.purgem Ju
.purgem K_BH_W4
.purgem K_TOP_W4
.purgem M
.purgem N
.purgem P
.purgem Q
.purgem R
.purgem T
.purgem T7
.purgem Tr
.purgem U
.purgem Y
.purgem Y2
.purgem Y7
.purgem Yg
.purgem Yl
.purgem Yq
.purgem Yt
.purgem Z
.purgem f
.purgem g
.purgem m
.purgem s
.purgem u
.purgem z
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
.macro A4 i,j
sbcs xzr,x\i,x\j
.endm
.macro A5 i,j,k,l
stp x\i,x\j,[x\k,#\l]
.endm
.macro A6 i
mov x\i,xzr
.endm
.macro A7 i,j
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
.macro AF i,j,k,l
add x\i,x\j,x\k,lsl #\l
.endm
.macro AG i,j
mov x\i,#\j
.endm
.macro AM i,j,k
ldp x\i,x\j,[x\k]
.endm
.macro AN i,j,k
cneg x\i,x\j,\k
.endm
.macro AP i,j,k
asr x\i,x\j,#\k
.endm
.macro AR i,j
ldr x\i,[x\j]
.endm
.macro AU i,j,k
ldr w\i,[x\j,#\k]
.endm
.macro AY i,j,k
orr x\i,x\j,x\k
.endm
.macro AZ i,j,k,l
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
.macro C4 i,j,k,l
eor x\i,x\j,x\k,asr #\l
.endm
.macro C5 i
mov w\i,wzr
.endm
.macro C6 i
b.ls \i
.endm
.macro C7 i,j,k
stp x\i,x\j,[x\k]
.endm
.macro C8 i,j,k
umulh x\i,x\j,x\k
.endm
.macro C9 i,j
cmp w\i,#\j
.endm
.macro CA i,j,k,l
extr x\i,x\j,x\k,#\l
.endm
.macro CC i,j,k,l
smaddl x\i,w\j,w\k,x\l
.endm
.macro CE i,j,k
ldr x\i,[x\j,x\k]
.endm
.macro CF i
b.lo \i
.endm
.macro CG i
b.eq \i
.endm
.macro CM i,j
cbnz x\i,\j
.endm
.macro CN i,j
ldr w\i,[sp,#\j]
.endm
.macro CP i,j
str w\i,[sp,#\j]
.endm
.macro CR i,j
mov w\i,w\j
.endm
.macro CT i
b.ne \i
.endm
.macro CU i,j,k
lsl x\i,x\j,#\k
.endm
.macro CY i,j,k
eor x\i,x\j,x\k
.endm
.macro CZ i,j,k,l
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
.macro E3 i,j,k
udiv x\i,x\j,x\k
.endm
.macro E4 i,j,k
subs x\i,x\j,#\k
.endm
.macro E5 i
b.lt \i
.endm
.macro E6
sub w8,w8,#1024,lsl #12
cmn w8,#2048,lsl #12
C6 .L0
A 8,192
.endm
.macro E7
C1 12,24,12
AG 24,-2305843009213693951
C2 13,14,13
AG 14,-1152921504606846976
.endm
.macro E8
sub x8,x8,#128,lsl #12
cmn x8,#256,lsl #12
C6 .L1g
A 8,104
.endm
.macro E9
Y 12,12,14
AG 14,-1
A3 13,13,14
AE 12,24
.endm
.macro EA
Y 11,8,11
A3 13,13,10
AE 11,12
A4 13,10
.endm
.macro EC
Y 14,9,11
A3 13,13,10
AE 14,12
A4 13,10
.endm
.macro EE
A7 11,96
CC 10,10,11,3
CC 9,9,11,3
CR 11,5
.endm
.macro EF
N 0,3024
N 1,1664
N 2,2820
N 3,512
.endm
.macro EG
A1 0,24
A1 1,23
A1 2,22
A1 3,21
.endm
.macro EM
E 20,19,80
E 22,21,64
bl OUTLINED_FUNCTION_2
ldp x29,x30,[sp],#96
.endm
.macro EN
clz x12,x12
sub w12,w11,w12
cmp w12,w8
csel w8,w12,w8,hi
.endm
.macro EP
A5 14,0,16,48
F 14,17,17,80
A5 2,4,16,64
F 0,2,16,80
.endm
.macro ER
A5 2,4,16,16
F 0,6,17,32
F 2,4,16,48
F 19,20,16,64
.endm
.macro ET
M 8,24,16
stur x8,[x19,#192]
C 8,24,24
C 11,28,24
.endm
.macro EU
E4 11,11,1
U 12,12,14
AC 12,13,12
str x12,[x9],#8
.endm
.macro EY
M 8,24,8
stur x8,[x19,#96]
C 8,24,16
C 11,28,16
.endm
.macro EZ
A5 14,17,16,80
CU 14,15,3
AM 16,0,11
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
.macro F3
M 16,11,40
M 16,15,480
C 16,11,48
C 17,13,48
.endm
.macro F4
M 16,11,48
M 16,15,576
C 16,11,56
C 17,13,56
.endm
.macro F5
M 16,11,56
M 16,15,672
C 16,11,64
C 17,13,64
.endm
.macro F6
M 16,11,64
M 16,15,768
C 16,11,72
C 17,13,72
.endm
.macro F7
M 16,11,72
M 16,15,864
C 16,11,80
C 17,13,80
.endm
.macro F8
M 16,11,80
M 16,15,960
C 16,11,88
C 13,13,88
.endm
.macro F9
P 28,27,16
mov x29,sp
P 26,25,32
P 24,23,48
.endm
.macro FA
bl iv_mul_q44
E 8,9,32
Z 21,21,1
E 10,11,48
.endm
.macro FC
M 16,11,8
M 16,15,96
C 16,11,16
C 17,13,16
.endm
.macro FE
M 8,24,24
M 8,19,288
C 8,24,32
C 11,28,32
.endm
.macro FF
sub w9,w9,#1024,lsl #12
cmn w9,#2048,lsl #12
C6 .L2
.endm
.macro FG
A7 10,96
N 9,3024
A9 8,8,10,9
.endm
.macro FM
E9
A4 13,14
CF .Lh
.endm
.macro FN
A1 6,25
bl gso_row_g64
cbnz w0,.L4m
.endm
.macro FP
bl round_div_i128
bl OUTLINED_FUNCTION_0
ccmp x23,x9,#0,eq
.endm
.macro FR
R 9,8,17,4
U 8,9,8
R 9,8,17,4
.endm
.macro FT
C0 8,24
AA 8,1,17
C 8,28,8
.endm
.macro FU
A 11,312
M 8,24,64
C0 8,11
.endm
.macro FY
A 11,104
M 8,24,72
C0 8,11
.endm
.macro FZ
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
.macro G3
A5 14,0,16,32
F 14,0,17,48
F 6,7,17,64
.endm
.macro G4
C7 8,11,23
F 22,11,30,24
F 8,20,23,24
.endm
.macro G5
C 8,30,88
F 20,4,30,72
F 22,21,23,72
.endm
.macro G6
AM 2,4,16
F 6,7,17,16
F 19,20,16,16
.endm
.macro G7
ldr x12,[x10],#8
AR 13,9
E4 11,11,1
.endm
.macro G8
E 24,23,48
E 26,25,32
E 28,27,16
.endm
.macro G9
E 20,19,48
E 22,21,32
E 24,23,16
.endm
.macro GA
A5 11,8,23,80
AM 11,4,24
AR 8,28
.endm
.macro GC
AN 13,13,mi
A2 14,0
AN 14,14,mi
.endm
.macro GE
M 8,19,384
C 8,24,40
C 11,28,40
.endm
.macro GF
M 8,19,480
C 8,24,48
C 11,28,48
.endm
.macro GG
AZ 8,8,9,54
CM 8,.Lq
.endm
.macro GM
T 13,13,23
E7
.endm
.macro GN
str x19,[sp]
bl run_lll_stage
.endm
.macro GP
stp x29,x30,[sp,#-96]!
bl OUTLINED_FUNCTION_1
.endm
.macro GR
sub w8,w8,#1024,lsl #12
cmn w8,#2048,lsl #12
.endm
.macro GT
M 8,24,56
C0 8,6
.endm
.macro GU
AG 6,-1
AG 7,-9223372036854775807
.endm
.macro GY
E8
FG
.endm
.macro GZ
A 11,88
M 8,24,88
.endm
.macro M0
bl size_reduce_g64
cbnz w0,.L4k
.endm
.macro M1
EA
CF .Ld
.endm
.macro M2
EC
CF .Ld
.endm
.macro M3
M 8,24,48
C0 8,0
.endm
.globl s2_prered_lll_w13
.p2align 2
.type s2_prered_lll_w13,@function
s2_prered_lll_w13:
A1 8,0
A7 0,-1
E1 2,.L2
E1 3,.L2
E1 4,.L2
E1 5,.L2
A2 1,3
b.hi .L2
A2 8,3
sbcs xzr,x1,xzr
CF .L2
ldr w9,[x4]
FF
AU 9,4,4
FF
AU 9,4,8
FF
AU 9,4,12
FF
AU 9,4,16
FF
AU 9,4,20
FF
AU 9,4,24
FF
AU 9,4,28
FF
AU 9,4,32
FF
AU 9,4,36
FF
AU 9,4,40
FF
stp x29,x30,[sp,#-96]!
F9
P 22,21,64
P 20,19,80
sub sp,sp,#1,lsl #12
sub sp,sp,#96
P 8,1,208
AU 8,4,44
G 5,200
GR
C6 .L0
AU 8,4,48
G 4,192
E6
AU 8,8,52
E6
AU 8,8,56
E6
AU 8,8,60
E6
AU 8,8,64
E6
AU 8,8,68
E6
AU 8,8,72
E6
AU 8,8,76
E6
AU 8,8,80
E6
AU 8,8,84
E6
AU 8,8,88
E6
AU 8,8,92
E6
AU 8,8,96
E6
AU 8,8,100
E6
AU 8,8,104
E6
AU 8,8,108
E6
AU 8,8,112
E6
AU 8,8,116
E6
AU 8,8,120
E6
AU 8,8,124
E6
AU 8,8,128
E6
AU 8,8,132
E6
AU 8,8,136
E6
AU 8,8,140
GR
b.hi .L3
.L0:
A7 0,-1
.L1:
add sp,sp,#1,lsl #12
add sp,sp,#96
E 20,19,80
E 22,21,64
G8
ldp x29,x30,[sp],#96
.L2:
ret
.L3:
A6 8
N 9,224
.L4:
A0 10,3,8
A0 11,2,8
AP 12,10,63
CY 13,11,12
CY 14,10,12
C1 13,13,12
C2 14,14,12
E 15,12,208
AE 13,15
A4 14,12
b.hs .L0
AF 12,9,8,4
Z 8,8,1
A2 8,11
C7 11,10,12
CT .L4
A6 8
N 9,3024
.L5:
A8 10,9,8
Z 8,8,96
A2 8,1152
stp xzr,xzr,[x10]
stp xzr,xzr,[x10,#16]
stp xzr,xzr,[x10,#32]
stp xzr,xzr,[x10,#48]
stp xzr,xzr,[x10,#64]
stp xzr,xzr,[x10,#80]
CT .L5
E 10,9,224
N 26,2832
A 8,208
str wzr,[sp,#176]
G 9,2856
G 10,2848
E 10,9,240
G 8,2832
A7 8,1
G 8,3128
G 9,2872
G 10,2864
E 10,9,256
G 8,3232
G 8,3336
G 9,2888
G 10,2880
E 10,9,272
G 8,3440
G 8,3544
G 9,2904
G 10,2896
E 10,9,288
G 8,3648
G 8,3752
G 9,2920
G 10,2912
E 10,9,304
G 8,3856
G 8,3960
G 9,2936
G 10,2928
E 9,10,320
G 8,4064
G 8,4168
G 9,2944
G 10,2952
E 9,10,336
G 9,2960
G 10,2968
E 9,10,352
G 9,2976
G 10,2984
E 10,9,368
G 9,3000
G 10,2992
E 10,9,384
G 9,3016
N 9,3024
Z 8,9,48
G 10,3008
G 8,168
A 8,216
G 8,2840
b .Lq7
.L6:
CN 8,176
CN 9,184
E2 8,8,1
C9 8,6
CP 8,176
cset w8,eq
orr w8,w9,w8
tbnz w8,#0,.Lc
.Lq7:
A6 9
C5 8
A6 10
A6 11
A7 28,-1
.L8:
AF 12,26,9,4
AM 12,13,12
AP 14,13,63
CY 15,12,14
CY 16,13,14
AY 12,12,13
C1 15,15,14
C2 14,16,14
AZ 16,14,15,62
A2 16,0
csinc w8,w8,wzr,eq
AE 15,10
A4 14,11
ccmp w28,#0,#8,hs
cset w16,lt
C9 16,0
C3 13,14,11,ne
C3 14,15,10,ne
csel w15,w9,w28,ne
A2 12,0
Z 9,9,1
C3 10,10,14,eq
C3 11,11,13,eq
csel w28,w28,w15,eq
A2 9,12
CT .L8
cbz w8,.Lc
tbnz w28,#31,.Lc
A7 9,96
N 8,3024
A6 25
umaddl x27,w28,w9,x8
A7 8,1
CP 8,184
.Lq9:
A7 9,96
A 8,168
A9 24,25,9,8
b .Lb
.La:
Z 25,25,1
Z 24,24,96
A2 25,12
CG .L6
.Lb:
AE 28,25
CG .La
AF 23,26,25,4
AM 20,19,23
AP 8,19,63
CY 9,20,8
CY 10,19,8
C1 9,9,8
C2 8,10,8
AZ 8,8,9,61
E1 8,.La
AF 8,26,28,4
A1 0,20
A1 1,19
AM 22,21,8
A1 2,22
A1 3,21
bl round_div_i128
E1 0,.La
ldur x8,[x27,#8]
F 9,10,24,-40
C 11,24,40
str wzr,[sp,#184]
R 8,8,0,9
stur x8,[x24,#-40]
ldur x8,[x27,#16]
R 8,8,0,10
F 9,10,24,-24
stur x8,[x24,#-32]
ldur x8,[x27,#24]
R 8,8,0,9
stur x8,[x24,#-24]
ldur x8,[x27,#32]
R 8,8,0,10
F 9,10,24,-8
stur x8,[x24,#-16]
ldur x8,[x27,#40]
R 8,8,0,9
stur x8,[x24,#-8]
ldur x8,[x27,#48]
R 8,8,0,10
F 9,10,24,8
C0 8,24
ldur x8,[x27,#56]
R 8,8,0,9
M 8,24,8
ldur x8,[x27,#64]
R 8,8,0,10
F 9,10,24,24
M 8,24,16
ldur x8,[x27,#72]
R 8,8,0,9
M 8,24,24
C8 8,22,0
ldur x9,[x27,#80]
R 9,9,0,10
AP 10,0,63
A9 8,22,10,8
U 10,22,0
M 9,24,32
ldur x9,[x27,#88]
A9 8,21,0,8
R 9,9,0,11
C1 10,20,10
C2 8,19,8
A2 25,11
Z 25,25,1
C7 10,8,23
M 9,24,40
CT .Lq9
CN 8,176
E2 8,8,1
C9 8,6
CP 8,176
CT .Lq7
.Lc:
A 9,2832
A 8,2840
AG 11,-4611686018427387904
AG 10,-1
AG 12,-9223372036854775807
Y 13,9,11
A3 8,8,10
AE 13,12
A4 8,10
CF .Ld
A 8,2848
A 13,2856
G 9,3024
M1
A 9,2864
A 13,2872
AG 11,-4611686018427387904
G 8,3120
M2
A 8,2880
A 13,2888
G 9,3216
M1
A 9,2896
A 13,2904
AG 11,-4611686018427387904
G 8,3312
M2
A 8,2912
A 13,2920
G 9,3408
M1
A 9,2928
A 13,2936
AG 11,-4611686018427387904
G 8,3504
M2
A 8,2944
A 13,2952
G 9,3600
M1
A 9,2960
A 13,2968
AG 11,-4611686018427387904
G 8,3696
M2
A 8,2976
A 13,2984
G 9,3792
M1
A 9,2992
A 13,3000
AG 11,-4611686018427387904
G 8,3888
M2
A 13,3008
A 8,3016
G 9,3984
Y 11,13,11
A3 8,8,10
AE 11,12
A4 8,10
b.hs .Le
.Ld:
A7 0,-2
b .L1
.Le:
N 9,3024
C5 8
G 13,4080
Z 9,9,48
G 9,176
.Lf:
A6 10
A6 9
C5 11
A7 15,-1
AG 16,-1
N 12,3024
.Lg:
ldr x14,[x12],#96
A2 14,0
AN 17,14,mi
AE 17,16
csel w0,w10,w15,lo
C3 1,17,16,lo
AE 17,9
C3 17,17,9,hi
A2 14,0
Z 10,10,1
csel w15,w15,w0,eq
cinc w11,w11,ne
C3 16,16,1,eq
C3 9,9,17,eq
A2 10,12
CT .Lg
C9 11,2
E5 .Lqm
tbnz w15,#31,.Lqm
E0 9,9,22
E1 9,.Lqm
A7 10,96
N 9,3024
A 27,176
umaddl x17,w15,w10,x9
A7 28,12
str wzr,[sp,#184]
AR 0,17
A1 1,17
A1 2,17
ldr x9,[x1,#8]!
A1 3,17
ldr x10,[x2,#16]!
A2 0,0
A1 4,17
ldr x11,[x3,#24]!
AN 14,0,mi
A2 9,0
A1 5,17
ldr x12,[x4,#32]!
AN 9,9,mi
A2 10,0
A1 6,17
A1 7,17
ldr x19,[x5,#40]!
AN 10,10,mi
A2 11,0
ldr x20,[x6,#48]!
AN 11,11,mi
A2 12,0
AY 9,9,14
AN 12,12,mi
A2 19,0
AY 10,10,11
ldr x21,[x7,#56]!
AN 14,19,mi
A2 20,0
A1 19,17
AY 9,9,10
AN 11,20,mi
A2 21,0
A1 20,17
ldr x22,[x19,#64]!
AN 10,21,mi
ldr x23,[x20,#72]!
A1 21,17
A2 22,0
ldr x25,[x21,#80]!
AY 12,12,14
AN 14,22,mi
A2 23,0
A1 22,17
AY 10,10,14
AN 14,23,mi
A2 25,0
ldr x23,[x22,#88]!
AY 11,12,11
AY 10,10,14
AN 12,25,mi
AY 9,9,11
AY 10,10,12
A2 23,0
AY 9,9,10
AN 10,23,mi
E0 25,16,1
AY 9,9,10
clz x9,x9
sub w26,w9,#75
b .Li
.Lh:
E4 28,28,1
sub x15,x15,#1
Z 27,27,96
CG .Ll
.Li:
E1 15,.Lh
ldur x30,[x27,#-48]
A2 30,0
AN 9,30,mi
AE 9,25
C6 .Lh
A8 9,9,25
AE 16,9
b.hi .Lh
E3 9,9,16
CY 10,30,0
A2 10,0
clz x11,x9
AN 23,9,lt
add w10,w26,w11
C9 10,53
b.hi .Lk
AR 9,17
F 10,11,27,-40
R 9,9,23,30
stur x9,[x27,#-48]
AR 9,1
R 9,9,23,10
stur x9,[x27,#-40]
AR 9,2
R 9,9,23,11
F 10,11,27,-24
stur x9,[x27,#-32]
AR 9,3
R 9,9,23,10
stur x9,[x27,#-24]
AR 9,4
R 9,9,23,11
F 10,11,27,-8
stur x9,[x27,#-16]
AR 9,5
R 9,9,23,10
stur x9,[x27,#-8]
AR 9,6
R 9,9,23,11
F 10,11,27,8
C0 9,27
AR 9,7
R 9,9,23,10
M 9,27,8
AR 9,19
R 9,9,23,11
F 10,11,27,24
M 9,27,16
AR 9,20
R 9,9,23,10
C 10,27,40
M 9,27,24
AR 9,21
R 9,9,23,11
M 9,27,32
AR 9,22
R 9,9,23,10
M 9,27,40
.Lj:
A7 9,1
CP 9,184
b .Lh
.Lk:
AR 10,17
AP 12,30,63
AG 13,-2305843009213693951
U 9,10,23
T 11,10,23
C1 9,30,9
C2 11,12,11
AG 12,-1152921504606846976
Y 9,9,12
AG 12,-1
A3 11,11,12
AE 9,13
A4 11,12
CF .Lh
AR 9,1
ldur x11,[x27,#-40]
AG 24,-2305843009213693951
U 12,9,23
AP 13,11,63
T 14,9,23
C1 12,11,12
C2 13,13,14
AG 14,-1152921504606846976
FM
AR 12,2
ldur x24,[x27,#-32]
U 13,12,23
G 12,168
AP 14,24,63
G 24,160
T 12,12,23
C1 13,24,13
AG 24,-2305843009213693951
C2 12,14,12
AG 14,-1152921504606846976
Y 13,13,14
AG 14,-1
A3 12,12,14
AE 13,24
A4 12,14
CF .Lh
AR 13,3
ldur x24,[x27,#-24]
U 12,13,23
G 13,152
AP 14,24,63
G 24,144
GM
FM
AR 13,4
ldur x24,[x27,#-16]
U 12,13,23
G 13,136
AP 14,24,63
G 24,128
GM
FM
AR 13,5
ldur x24,[x27,#-8]
U 12,13,23
G 13,120
AP 14,24,63
G 24,112
GM
FM
AR 13,6
AR 24,27
U 12,13,23
G 13,104
AP 14,24,63
G 24,96
GM
FM
AR 13,7
C 24,27,8
U 12,13,23
G 13,88
AP 14,24,63
G 24,80
GM
FM
AR 13,19
C 24,27,16
U 12,13,23
G 13,72
AP 14,24,63
G 24,64
GM
FM
AR 13,20
C 24,27,24
U 12,13,23
G 13,56
AP 14,24,63
G 24,48
GM
FM
AR 13,21
C 24,27,32
U 12,13,23
G 13,40
AP 14,24,63
G 24,32
GM
FM
AR 13,22
C 24,27,40
U 12,13,23
G 13,24
AP 14,24,63
G 24,16
GM
FM
R 10,10,23,30
G 10,184
R 10,9,23,11
E 11,9,160
R 9,9,23,11
G 9,168
E 12,9,144
R 12,9,23,12
E 13,9,128
R 13,9,23,13
E 14,9,112
R 14,9,23,14
E 24,9,96
R 24,9,23,24
E 30,9,80
A5 13,14,27,-16
R 30,9,23,30
E 11,9,64
R 9,9,23,11
A 11,184
A5 11,10,27,-48
E 11,10,48
C7 24,30,27
R 10,10,23,11
A 11,168
A5 11,12,27,-32
E 12,11,32
R 11,11,23,12
E 13,12,16
A5 9,10,27,16
R 12,12,23,13
A5 11,12,27,32
b .Lj
.Ll:
CN 9,184
cbz w9,.Lqm
E2 8,8,1
C9 8,64
CT .Lf
.Lqm:
A6 9
C5 8
N 10,3024
A7 11,64
.Ln:
A8 12,10,9
Z 9,9,96
AM 13,14,12
F 15,16,12,16
F 17,0,12,32
A2 13,0
F 1,2,12,48
GC
A2 15,0
AN 15,15,mi
A2 16,0
AY 13,14,13
AN 16,16,mi
A2 17,0
AN 14,17,mi
A2 0,0
AY 15,15,16
AN 0,0,mi
A2 1,0
AY 13,13,15
AN 16,1,mi
F 17,1,12,64
A2 2,0
F 15,12,12,80
AN 2,2,mi
AY 14,14,0
A2 17,0
AY 14,14,16
AN 17,17,mi
A2 1,0
AY 13,13,14
AY 17,2,17
AN 0,1,mi
A2 15,0
AY 16,17,0
AN 15,15,mi
A2 12,0
AY 14,16,15
AN 12,12,mi
AY 13,13,14
AY 12,13,12
EN
A2 9,1152
CT .Ln
C9 8,29
CF .L13
N 9,3024
A6 8
N 10,1664
Z 9,9,48
.Lo:
F 11,12,9,-48
F 15,16,9,-32
F 1,2,9,-16
T 13,11,11
AM 5,6,9
F 20,21,9,16
U 11,11,11
T 14,12,12
U 12,12,12
T 17,15,15
U 15,15,15
Y 11,12,11
T 0,16,16
A3 13,14,13
F 12,14,9,32
Z 9,9,96
U 16,16,16
Y 11,11,15
T 3,1,1
A3 13,13,17
U 1,1,1
Y 11,11,16
T 4,2,2
A3 13,13,0
U 2,2,2
Y 11,11,1
T 7,5,5
A3 13,13,3
U 5,5,5
Y 11,11,2
T 19,6,6
A3 13,13,4
U 6,6,6
Y 11,11,5
T 22,20,20
A3 13,13,7
U 20,20,20
Y 11,11,6
T 23,21,21
A3 13,13,19
U 21,21,21
Y 11,11,20
T 15,12,12
A3 13,13,22
U 12,12,12
Y 11,11,21
U 16,14,14
A3 13,13,23
T 14,14,14
Y 11,11,12
A3 12,13,15
A8 13,10,8
Z 8,8,16
Y 11,11,16
A3 12,12,14
A2 8,192
C7 11,12,13
CT .Lo
str wzr,[sp,#72]
.Lp:
A 8,1664
A 9,1672
AZ 8,9,8,54
CM 8,.Lq
A 8,1688
A 9,1680
GG
A 8,1704
A 9,1696
GG
A 8,1720
A 9,1712
GG
A 8,1736
A 9,1728
GG
A 8,1752
A 9,1744
GG
A 8,1768
A 9,1760
GG
A 8,1784
A 9,1776
GG
A 8,1800
A 9,1792
GG
A 8,1816
A 9,1808
GG
A 8,1832
A 9,1824
GG
A 8,1848
A 9,1840
AZ 8,8,9,54
E1 8,.L10
.Lq:
N 19,3024
str xzr,[sp,#184]
str wzr,[sp,#80]
b .Lt
.Lr:
A 8,184
Z 8,8,1
A2 8,12
G 8,184
CG .Ly
.Ls:
Z 19,19,96
.Lt:
A 9,184
A7 8,96
N 10,3024
A6 23
N 20,3024
A9 24,9,8,10
b .Lv
.Lu:
Z 23,23,1
Z 20,20,96
A2 23,12
CG .Lr
.Lv:
A 8,184
AE 8,23
CG .Lu
A 10,184
N 9,1664
AF 8,9,23,4
AF 9,9,10,4
AM 2,3,8
AM 11,10,9
E4 8,2,1
P 9,11,160
AG 9,-1
A3 9,3,9
AE 8,11
G 10,176
A4 9,10
b.hs .Lu
A7 8,96
N 9,3024
A9 8,23,8,9
AM 11,12,24
F 15,16,24,16
F 0,1,24,32
F 6,7,24,48
F 26,21,24,64
AM 10,13,8
T 9,10,11
U 11,10,11
T 10,13,12
G 9,152
U 12,13,12
F 13,17,8,16
T 9,17,16
U 16,17,16
F 17,4,8,32
Y 11,12,11
T 14,13,15
P 9,10,136
F 9,12,24,80
U 15,13,15
E 13,10,144
T 5,17,0
A3 10,13,10
A 13,136
U 17,17,0
Y 11,11,15
T 0,4,1
A3 10,10,14
Y 11,11,16
A3 10,10,13
U 1,4,1
F 4,30,8,48
Y 11,11,17
A3 10,10,5
T 25,4,6
U 4,4,6
Y 11,11,1
A3 10,10,0
T 6,30,7
U 7,30,7
F 30,27,8,64
F 22,8,8,80
Y 11,11,4
A3 10,10,25
T 28,30,26
U 26,30,26
Y 11,11,7
A3 10,10,6
T 30,27,21
U 21,27,21
Y 11,11,26
T 27,22,9
A3 10,10,28
U 9,22,9
Y 11,11,21
U 13,8,12
A3 10,10,30
T 8,8,12
Y 9,11,9
A3 10,10,27
Y 0,9,13
A3 1,10,8
bl round_div_i128
E1 0,.Lu
A6 8
.Lw:
CE 9,20,8
U 10,9,0
T 11,9,0
CE 9,19,8
AP 12,9,63
C1 9,9,10
C2 10,12,11
AG 11,1152921504606846975
AG 12,2305843009213693950
Y 11,9,11
cinc x10,x10,hs
AE 12,11
ngcs xzr,x10
CF .Lu
N 10,512
str x9,[x10,x8]
Z 8,8,8
A2 8,96
CT .Lw
A 8,512
A 9,520
A 26,536
A 13,552
A 12,544
A 14,560
T 10,8,8
P 9,8,96
A 15,568
A 16,576
A 17,584
A 0,592
U 11,8,8
T 8,9,9
U 3,9,9
U 25,12,12
P 10,8,144
A 8,528
T 22,12,12
G 8,88
Y 6,3,11
A 3,600
T 1,8,8
E 2,11,144
U 10,8,8
A3 11,11,2
T 8,26,26
U 27,13,13
U 30,14,14
P 10,8,128
U 10,26,26
A 2,128
T 8,13,13
Y 6,6,2
A3 11,11,1
T 28,14,14
U 7,15,15
P 8,10,112
A 1,120
T 8,15,15
Y 2,6,1
A 1,136
U 4,16,16
T 9,16,16
A3 11,11,1
Y 2,2,25
A 1,112
A3 11,11,22
Y 2,2,27
U 10,17,17
A3 11,11,1
Y 1,2,30
T 5,17,17
A3 11,11,28
Y 1,1,7
A3 8,11,8
Y 11,1,4
U 6,0,0
A3 8,8,9
Y 9,11,10
T 21,0,0
A3 8,8,5
U 22,3,3
Y 9,9,6
T 2,3,3
A3 8,8,21
Y 1,9,22
A3 2,8,2
E 9,8,168
AE 1,9
A4 2,8
b.hs .Lu
E 8,9,96
A5 12,13,24,32
A5 14,15,24,48
A5 16,17,24,64
C7 9,8,24
A 8,88
A 9,160
A5 0,3,24,80
A5 8,26,24,16
AZ 8,2,1,54
C7 1,2,9
E1 8,.Lx
A7 8,1
CP 8,80
b .Lu
.Lx:
A 8,184
Z 8,8,1
A2 8,12
G 8,184
CG .Lz
A7 8,1
CP 8,80
b .Ls
.Ly:
CN 8,80
cbz w8,.L10
.Lz:
CN 8,72
E2 8,8,1
C9 8,16
CP 8,72
CT .Lp
.L10:
N 9,3024
C5 8
A7 10,12
Z 9,9,48
A7 11,64
.L11:
F 12,13,9,-48
F 14,15,9,-32
F 16,17,9,-16
A2 12,0
AM 0,1,9
AN 12,12,mi
A2 13,0
GC
A2 15,0
AY 12,13,12
AN 15,15,mi
A2 16,0
AN 13,16,mi
A2 17,0
AY 14,14,15
AN 17,17,mi
A2 0,0
AY 12,12,14
AN 15,0,mi
F 16,0,9,16
A2 1,0
AY 13,13,17
AN 1,1,mi
AY 13,13,15
A2 16,0
AY 12,12,13
AN 16,16,mi
A2 0,0
AN 17,0,mi
F 14,0,9,32
AY 16,1,16
Z 9,9,96
AY 15,16,17
A2 14,0
AN 14,14,mi
A2 0,0
AY 13,15,14
AY 12,12,13
AN 13,0,mi
AY 12,12,13
EN
E4 10,10,1
CT .L11
C9 8,30
C6 .L13
.L12:
A7 0,-3
b .L1
.L13:
AG 9,256
A7 10,2312
C9 8,17
movk x9,#770,lsl #16
movk w10,#2826,lsl #16
N 11,2820
movk x9,#1284,lsl #32
CP 10,2828
movk x9,#1798,lsl #48
C0 9,11
CF .L16
N 9,3024
N 10,1664
G 10,112
Z 10,9,48
A7 9,1
stp xzr,x9,[sp,#96]
N 9,1664
P 10,9,80
.L14:
A 9,96
A7 11,96
N 10,3024
E 22,23,80
A6 16
A9 21,9,11,10
AM 10,9,21
P 9,10,176
F 10,9,21,16
P 9,10,160
F 10,9,21,32
P 9,10,144
F 10,9,21,48
P 9,10,128
F 9,19,21,64
F 20,21,21,80
G 9,120
.L15:
F 25,26,22,-48
A 5,120
E 9,10,176
F 28,30,22,-32
F 12,15,22,-16
T 24,25,10
E 13,11,144
E 2,1,128
U 27,25,10
T 25,26,9
U 26,26,9
E 9,10,160
T 14,28,10
U 28,28,10
Y 26,26,27
F 6,27,22,32
A3 24,25,24
T 10,30,9
U 30,30,9
Y 25,26,28
T 9,12,11
A3 14,24,14
U 12,12,11
Y 24,25,30
T 11,15,13
A3 10,14,10
U 15,15,13
AM 13,17,22
Y 12,24,12
T 7,6,20
A3 9,10,9
T 0,13,1
Y 10,12,15
U 13,13,1
A3 9,9,11
T 1,17,2
U 17,17,2
F 2,3,22,16
Y 10,10,13
U 6,6,20
A3 9,9,0
T 4,2,5
Y 10,10,17
U 2,2,5
A3 9,9,1
T 5,3,19
U 3,3,19
Y 10,10,2
U 12,27,21
A3 9,9,4
T 11,27,21
Y 10,10,3
A3 9,9,5
Y 10,10,6
A3 9,9,7
Y 10,10,12
A3 9,9,11
C9 8,28
AP 11,9,4
CA 12,9,10,4
C3 9,11,9,hi
C3 24,12,10,hi
AP 11,9,63
CY 10,24,11
CY 9,9,11
C1 10,10,11
C2 9,9,11
AZ 9,9,10,62
CM 9,.L12
E 9,10,104
Z 22,22,96
AA 24,10,16
Z 16,16,1
AE 9,16
str x24,[x23],#96
CT .L15
A 9,96
Z 9,9,1
G 9,96
A2 9,12
A 9,104
Z 10,9,1
A 9,88
Z 9,9,8
G 9,88
A 9,112
Z 9,9,96
P 10,9,104
CT .L14
C9 8,28
A7 8,1073741824
A7 9,67108864
C3 4,9,8,hi
N 0,3024
N 1,1664
N 2,2820
A7 3,14
AG 5,4611686018427387904
bl gram_lagrange_12
.L16:
N 8,3024
N 9,1664
Z 8,8,48
G 8,88
A7 8,1
P 8,9,176
N 8,1664
stp x8,xzr,[sp,#96]
.L17:
A 8,104
A7 10,96
N 9,3024
A9 1,8,10,9
AR 8,1
GY
C 8,8,8
GY
C 8,8,16
GY
C 8,8,24
GY
C 8,8,32
GY
C 8,8,40
GY
C 8,8,48
GY
C 8,8,56
GY
C 8,8,64
GY
C 8,8,72
GY
C 8,8,80
GY
C 8,8,88
sub x8,x8,#128,lsl #12
cmn x8,#256,lsl #12
C6 .L1g
A 0,192
N 2,512
bl g12_mv64
A 10,512
A 9,520
A6 8
E 3,4,88
A 17,576
P 9,10,160
A 10,528
A 9,536
A 0,584
A 1,592
A 2,600
P 9,10,144
A 10,544
A 9,552
P 9,10,128
A 10,560
A 9,568
P 9,10,112
.L18:
F 6,7,3,-48
E 9,10,160
F 27,28,3,-32
F 25,24,3,-16
T 5,6,10
AM 21,23,3
U 26,6,10
T 6,7,9
U 7,7,9
E 9,10,144
T 30,27,10
U 27,27,10
Y 7,7,26
F 15,26,3,32
A3 5,6,5
T 22,28,9
U 28,28,9
E 9,10,128
Y 6,7,27
A3 5,5,30
T 16,15,1
T 20,25,10
Y 6,6,28
U 25,25,10
E 11,10,112
A3 5,5,22
T 19,24,9
U 24,24,9
Y 6,6,25
T 9,21,10
A3 5,5,20
U 21,21,10
Y 6,6,24
T 10,23,11
A3 5,5,19
U 23,23,11
F 11,12,3,16
Y 6,6,21
U 15,15,1
A3 9,5,9
T 13,11,17
Y 5,6,23
U 11,11,17
A3 9,9,10
T 14,12,0
U 12,12,0
Y 10,5,11
U 7,26,2
A3 9,9,13
T 6,26,2
Y 10,10,12
A3 9,9,14
Y 10,10,15
A3 9,9,16
Y 5,10,7
A3 9,9,6
AP 10,9,63
CY 11,5,10
CY 9,9,10
C1 11,11,10
C2 9,9,10
AZ 9,9,11,61
CM 9,.L1g
E 9,10,176
Z 3,3,96
AA 5,10,8
Z 8,8,1
AE 9,8
str x5,[x4],#96
CT .L18
A 8,104
Z 8,8,1
G 8,104
A2 8,12
A 8,176
Z 9,8,1
A 8,96
Z 8,8,8
G 8,96
A 8,184
Z 8,8,96
P 9,8,176
CT .L17
N 0,3024
N 1,1664
N 2,2820
A7 3,14
A6 4
AG 5,2305843009213693952
bl gram_lagrange_12
N 19,404
EF
G0
A7 5,966
str xzr,[sp,#408]
str wzr,[sp,#404]
GN
and w8,w0,#0xffffffef
cmn w8,#24
CT .L1b
C5 20
.L19:
ldrb w8,[sp,#2830]
ldrh w9,[sp,#2828]
N 12,2820
ldrb w10,[sp,#2831]
ldrh w11,[sp,#2826]
N 0,3024
strb w8,[sp,#2831]
ldrh w8,[sp,#2824]
N 1,1664
sturh w9,[x12,#9]
ldrh w9,[sp,#2822]
N 2,2820
sturh w8,[x12,#5]
ldrh w8,[sp,#2820]
A7 3,12
A6 4
AG 5,2305843009213693952
sturh w11,[x12,#7]
sturh w9,[x12,#3]
sturh w8,[x12,#1]
strb w10,[sp,#2820]
bl gram_lagrange_12
EF
G0
A7 5,768
GN
cbnz w0,.L1a
EF
G0
A7 5,973
GN
.L1a:
C9 20,1
b.hi .L1b
and w8,w0,#0xffffffef
E2 20,20,1
cmn w8,#24
CG .L19
.L1b:
cbnz w0,.L1
C5 19
A7 21,-1
.L1c:
N 0,1664
N 1,2820
N 2,512
N 3,416
N 6,404
CR 4,19
C5 5
bl gso_row_g64
cbnz w0,.L1h
CR 20,21
cbz w19,.L1e
.L1d:
EF
N 6,408
CR 4,19
CR 5,20
bl size_reduce_g64
cbnz w0,.L1h
sub w20,w20,#1
cmn w20,#1
CT .L1d
.L1e:
E2 19,19,1
E2 21,21,1
C9 19,12
CT .L1c
A 9,200
A6 8
N 10,2820
A7 11,96
N 12,3024
Z 9,9,48
.L1f:
ldrb w13,[x10,x8]
Z 8,8,1
A2 8,12
umaddl x13,w13,w11,x12
AM 14,15,13
A5 14,15,9,-48
F 14,16,13,16
A5 14,16,9,-32
F 14,15,13,32
A5 14,15,9,-16
F 14,16,13,48
C7 14,16,9
F 15,14,13,64
F 16,13,13,80
A5 15,14,9,16
A5 16,13,9,32
Z 9,9,96
CT .L1f
E 0,2,200
N 4,224
CN 8,412
CN 9,408
A 3,216
M 8,0,1152
M 9,0,1160
bl verify_membership_L
cbz w0,.L1i
A7 0,-14
b .L1
.L1g:
A7 0,-4
b .L1
.L1h:
A7 0,-9
b .L1
.L1i:
E 0,2,200
A 3,216
bl verify_det_B_eq_p
cbz w0,.L1j
A7 0,-13
b .L1
.L1j:
E 0,1,192
bl verify_interval_lll_15_16
A7 8,-15
C9 0,0
csel w0,wzr,w8,eq
b .L1
.L1k:
.size s2_prered_lll_w13,.L1k-s2_prered_lll_w13
.p2align 2
.type verify_membership_L,@function
verify_membership_L:
stp x29,x30,[sp,#-96]!
P 28,27,16
A7 14,96
AG 27,-16777216
P 26,25,32
A1 26,0
A6 25
P 22,21,64
A1 21,2
AG 28,-33554431
P 20,19,80
A1 19,4
A1 20,3
A1 22,0
P 24,23,48
mov x29,sp
.L1l:
A2 25,12
CG .L1r
A6 8
.L1m:
A2 8,96
CG .L1n
CE 9,22,8
Z 8,8,8
A8 9,9,27
AE 9,28
b.hs .L1m
b .L1r
.L1n:
U 8,25,14
A7 9,8
CE 23,26,8
A1 8,19
AP 24,23,63
.L1o:
A2 9,96
CG .L1p
CE 10,22,9
AR 11,8
Z 9,9,8
C8 12,11,10
AP 13,10,63
A9 12,11,13,12
C 13,8,8
Z 8,8,16
U 11,11,10
A9 10,13,10,12
C1 23,23,11
C2 24,24,10
b .L1o
.L1p:
AY 8,23,24
E1 8,.L1q
A1 0,23
A1 1,24
A1 2,21
A1 3,20
FP
CG .L1q
C1 23,23,9
A1 2,21
A1 3,20
C2 24,24,8
A1 0,23
A1 1,24
FP
CT .L1r
.L1q:
Z 25,25,1
Z 22,22,96
b .L1l
.L1r:
A2 25,12
E 20,19,80
E 22,21,64
csetm w0,lo
bl OUTLINED_FUNCTION_2
ldp x29,x30,[sp],#96
ret
.L1s:
.size verify_membership_L,.L1s-verify_membership_L
.p2align 2
.type verify_det_B_eq_p,@function
verify_det_B_eq_p:
GP
sub sp,sp,#2416
A6 8
N 9,96
.L1t:
A2 8,12
CG .L1w
A6 10
.L1u:
A2 10,12
CG .L1v
A0 11,0,10
AF 12,9,10,4
Z 10,10,1
AP 13,11,63
C7 11,13,12
b .L1u
.L1v:
Z 8,8,1
Z 0,0,96
Z 9,9,192
b .L1t
.L1w:
N 20,96
A6 22
A7 16,1
A7 17,12
Z 0,20,208
A7 1,192
A7 4,2
AG 5,-4611686018427387904
GU
N 23,96
A7 8,1
str xzr,[sp,#72]
.L1x:
A1 9,23
A1 10,22
.L1y:
A2 10,12
CG .L29
A9 11,10,1,20
AF 11,11,22,4
AM 11,12,11
AY 11,11,12
CM 11,.L1z
Z 10,10,1
Z 9,9,192
b .L1y
.L1z:
cmp x22,w10,uxtw
CT .L26
.L20:
A9 9,22,1,20
A2 22,11
AF 9,9,22,4
AM 26,21,9
CG .L2b
A 11,72
C4 8,8,11,63
AP 9,11,63
C4 10,11,11,63
CZ 8,8,11,63
C2 9,10,9
CM 9,.L29
Y 9,26,5
A3 10,21,6
AE 9,7
A4 10,6
CF .L29
rbit x9,x8
P 17,2,8
A1 28,0
A1 10,16
P 3,0,24
clz x2,x9
G 16,40
lsr x17,x8,x2
R 8,17,17,4
U 8,8,17
FR
U 8,9,8
FR
U 24,9,8
lsl x8,x6,x2
mvn x8,x8
G 8,64
.L21:
A2 10,12
CG .L28
A9 8,10,1,20
AF 8,8,22,4
AM 9,11,8
Y 8,9,5
P 11,9,80
A3 9,11,6
AE 8,7
A4 9,6
CF .L29
A7 27,1
P 10,28,48
.L22:
A8 8,22,27
A2 8,12
CG .L25
AM 8,9,28
Y 10,8,5
A3 11,9,6
AE 10,7
A4 11,6
CF .L29
AF 10,23,27,4
AM 11,10,10
Y 12,11,5
A3 13,10,6
AE 12,7
A4 13,6
CF .L29
C8 12,8,26
E 16,13,80
A9 12,8,21,12
U 8,8,26
A9 9,9,26,12
C8 12,11,13
A9 12,11,16,12
U 11,11,13
A9 10,10,13,12
C1 8,8,11
C2 25,9,10
E1 22,.L24
C4 8,8,25,63
AP 9,25,63
C4 10,25,25,63
CZ 0,8,25,63
C2 1,10,9
E1 2,.L23
A 8,64
and x8,x0,x8
CM 8,.L29
.L23:
A1 20,2
A1 19,17
bl u128_shr
U 8,24,0
C8 9,8,19
C1 9,1,9
CF .L29
U 9,9,24
A1 17,19
A7 0,-1
C8 10,9,19
E0 11,9,60
cmp xzr,x10
cset w10,ne
CM 11,.L2a
tbnz w10,#0,.L2a
A 10,72
negs x11,x8
AG 5,-4611686018427387904
ngc x12,x9
GU
CY 10,25,10
A1 2,20
A2 10,0
C3 25,12,9,lt
C3 8,11,8,lt
.L24:
stp x8,x25,[x28],#16
Z 27,27,1
b .L22
.L25:
E 10,28,48
A7 1,192
E 0,16,32
A7 4,2
N 20,96
Z 10,10,1
Z 28,28,192
b .L21
.L26:
A1 10,23
A1 11,17
E1 11,.L20
.L27:
AM 12,13,9
sub x11,x11,#1
AM 15,14,10
stp x12,x13,[x10],#16
stp x15,x14,[x9],#16
CM 11,.L27
b .L20
.L28:
E 17,2,8
Z 22,22,1
A 3,24
Z 16,16,1
Z 23,23,208
Z 0,0,208
A1 8,26
G 21,72
sub x17,x17,#1
b .L1x
.L29:
A7 0,-1
.L2a:
add sp,sp,#2416
EM
ret
.L2b:
C4 8,26,21,63
AP 9,21,63
C4 10,21,21,63
CZ 8,8,21,63
C2 9,10,9
CY 8,8,2
CY 9,9,3
AY 8,8,9
A2 8,0
csetm w0,ne
b .L2a
.L2c:
.size verify_det_B_eq_p,.L2c-verify_det_B_eq_p
.p2align 2
.type verify_interval_lll_15_16,@function
verify_interval_lll_15_16:
GP
sub sp,sp,#1,lsl #12
sub sp,sp,#16
A1 19,1
A1 20,0
A6 21
A7 22,1
A7 23,96
N 24,1800
N 25,2952
.L2d:
A2 21,12
CG .L2i
A9 1,21,23,19
N 2,1800
A1 0,20
bl g12_mv64
A6 8
A1 9,19
.L2e:
AE 8,22
CG .L2h
A6 12
A6 10
A6 11
.L2f:
A2 12,96
CG .L2g
CE 13,9,12
CE 14,24,12
Z 12,12,8
U 15,14,13
T 13,14,13
Y 10,15,10
A3 11,13,11
b .L2f
.L2g:
C4 12,10,11,63
AP 13,11,63
C4 14,11,11,63
CZ 11,12,11,63
C2 12,14,13
AZ 11,12,11,60
CM 11,.L2q
A9 11,21,23,25
Z 9,9,96
A9 12,8,23,25
AA 10,11,8
Z 8,8,1
AA 10,12,21
b .L2e
.L2h:
Z 21,21,1
Z 22,22,1
b .L2d
.L2i:
A6 27
N 28,64
N 24,648
N 25,1800
.L2j:
A2 27,12
CG .L2s
stp x25,x24,[sp]
A6 25
N 26,1800
N 24,648
G 27,24
.L2k:
A 27,24
AE 25,27
CG .L2n
bl OUTLINED_FUNCTION_3
N 22,256
A0 20,8,25
AP 23,20,63
A1 19,20
A1 27,23
.L2l:
AE 25,21
CG .L2m
AF 8,22,21,4
AF 9,28,21,4
A0 0,26,21
A0 1,24,21
N 6,48
N 7,32
AM 2,3,8
AM 4,5,9
FA
C1 20,20,8
C2 23,23,9
C1 19,19,10
C2 27,27,11
b .L2l
.L2m:
N 9,552
AF 8,22,25,4
N 10,456
A0 22,9,25
A0 21,10,25
AF 9,28,25,4
C7 20,23,8
A2 22,1
C7 19,27,9
ccmp x21,x22,#8,ge
E5 .L2q
C4 8,20,23,63
AP 9,23,63
C4 10,23,23,63
CZ 8,8,23,63
C2 9,10,9
AE 22,8
ngcs xzr,x9
CF .L2q
C4 10,19,27,63
AP 11,27,63
C4 12,27,27,63
CZ 10,10,27,63
C2 11,12,11
AE 22,10
ngcs xzr,x11
CF .L2q
AZ 8,9,8,61
CM 8,.L2q
AZ 8,11,10,61
CM 8,.L2q
A 8,24
N 9,1800
A1 0,20
A1 1,22
AF 8,8,8,1
AF 27,9,8,5
N 9,648
AF 8,9,8,5
G 8,16
bl div_q_64_exact
A1 23,0
A1 0,20
A1 1,21
bl div_q_64_exact
A1 20,0
A1 0,19
A1 1,22
bl div_q_64_exact
A1 22,0
A1 0,19
A1 1,21
bl div_q_64_exact
AE 20,23
Z 26,26,96
Z 24,24,96
C3 8,20,23,lt
C3 9,20,23,gt
AE 22,8
C3 8,22,8,lt
AE 22,9
C3 9,22,9,gt
AE 0,8
C3 8,0,8,lt
AE 0,9
C3 9,0,9,gt
A2 9,0
AN 10,9,mi
A2 8,0
E0 10,10,42
AN 11,8,mi
add x10,x10,x11,lsr #42
Z 10,10,8
AC 8,8,10
A8 9,10,9
AG 10,-8796093022208
AA 8,27,25
AE 8,10
A 8,16
AA 9,8,25
AG 8,8796093022208
Z 25,25,1
ccmp x9,x8,#0,ge
b.gt .L2q
b .L2k
.L2n:
bl OUTLINED_FUNCTION_3
ldp x25,x24,[sp]
A0 19,8,27
AP 22,19,63
A1 20,19
A1 23,22
.L2o:
AE 27,21
CG .L2p
N 8,256
AF 9,28,21,4
A0 0,25,21
AF 8,8,21,4
A0 1,24,21
N 6,48
AM 4,5,9
N 7,32
AM 2,3,8
FA
C1 19,19,8
C2 22,22,9
C1 20,20,10
C2 23,23,11
b .L2o
.L2p:
A2 19,1
sbcs xzr,x22,xzr
E5 .L2q
AG 8,2305843009213693952
AE 20,8
sbcs xzr,x23,xzr
b.ge .L2q
N 8,552
Z 25,25,96
Z 24,24,96
AA 19,8,27
N 8,456
AA 20,8,27
Z 27,27,1
b .L2j
.L2q:
A7 0,-1
.L2r:
add sp,sp,#1,lsl #12
add sp,sp,#16
EM
ret
.L2s:
N 8,552
N 9,1800
N 10,648
Z 8,8,8
Z 9,9,96
Z 10,10,96
N 11,456
A7 14,1
A7 12,15
.L2t:
A1 13,14
A2 14,12
CG .L2u
ldr x14,[x10],#104
ldr x15,[x9],#104
neg x16,x14
and x14,x16,x14,asr #63
A2 15,0
ldur x16,[x8,#-8]
C3 14,15,14,gt
AP 17,16,63
U 15,14,14
C8 14,14,14
CA 14,14,15,44
C8 15,14,16
A9 15,14,17,15
ldr x17,[x11],#8
U 14,14,16
ldr x16,[x8],#8
AP 0,16,63
T 1,17,12
CA 14,15,14,44
AP 15,15,44
Y 14,14,16
CU 16,17,4
A3 15,15,0
CU 0,14,4
CA 14,15,14,60
AC 15,16,17
AE 0,15
A4 14,1
Z 14,13,1
b.ge .L2t
.L2u:
A2 13,12
csetm w0,lo
b .L2r
.L2v:
.size verify_interval_lll_15_16,.L2v-verify_interval_lll_15_16
.p2align 2
.type round_div_i128,@function
round_div_i128:
A1 8,0
AY 9,0,1
A6 0
E1 9,.L2y
stp x29,x30,[sp,#-64]!
P 20,19,48
A1 19,3
AY 9,2,3
P 24,23,16
mov x29,sp
P 22,21,32
E1 9,.L2x
C4 8,8,1,63
AP 9,1,63
C4 10,1,1,63
C4 11,2,19,63
C4 12,19,19,63
A1 20,1
CZ 21,8,1,63
AP 8,19,63
C2 22,10,9
CZ 0,11,19,63
C2 1,12,8
CA 8,1,0,1
E0 9,1,1
AE 8,21
A4 9,22
b.hs .L2w
clz x8,x22
A7 9,128
clz x10,x21
A7 11,64
sub w8,w9,w8
A2 22,0
sub w10,w11,w10
clz x12,x1
csel w8,w10,w8,eq
clz x10,x0
sub w9,w9,w12
sub w10,w11,w10
A2 1,0
csel w9,w10,w9,eq
subs w8,w8,#63
csel w8,wzr,w8,lo
sub w10,w9,w8
sub w9,w9,#62
C9 10,62
csel w23,w9,w8,gt
CR 2,23
bl u128_shr
E1 0,.L2x
A1 24,0
A1 0,21
A1 1,22
CR 2,23
E0 20,20,63
E0 19,19,63
bl u128_shr
add x8,x0,x24,lsr #1
AG 9,1152921504606846975
E3 8,8,24
AE 8,9
C3 8,8,9,lo
cmp w20,w19
AN 0,8,ne
b .L2x
.L2w:
A6 0
.L2x:
G9
ldp x29,x30,[sp],#64
.L2y:
ret
.L2z:
.size round_div_i128,.L2z-round_div_i128
.p2align 2
.type gram_lagrange_12,@function
gram_lagrange_12:
sub sp,sp,#400
AR 8,1
C 9,1,104
C5 12
C 10,1,208
C 11,1,1040
A7 13,4095
P 8,9,208
C 8,1,312
C 9,1,416
P 28,27,320
A1 27,0
P 10,8,224
C 8,1,520
C 10,1,624
G 30,304
P 9,8,240
C 8,1,728
C 9,1,832
P 26,25,336
P 10,8,256
C 8,1,936
N 10,208
P 24,23,352
P 9,8,272
C 8,1,1144
A7 9,1
P 22,21,368
P 20,19,384
CP 3,20
P 11,8,288
G 0,40
G 4,24
.L30:
A6 8
A7 11,1
CP 12,36
b .L33
.L31:
Z 15,16,1
.L32:
Z 11,11,1
Z 8,8,1
strb w14,[x2,w15,sxtw]
A2 11,12
CG .L35
.L33:
ldrb w14,[x2,x11]
A1 16,8
A0 15,10,14
.L34:
ldrb w17,[x2,x16]
A0 3,10,17
AE 3,15
b.le .L31
Z 3,16,1
A8 12,2,16
sub x16,x16,#1
A2 3,1
strb w17,[x12,#1]
b.gt .L34
A6 15
b .L32
.L35:
E1 4,.L36
ldrb w8,[x2,#11]
A0 8,10,8
AE 8,4
E5 .L3s
.L36:
C5 14
A7 15,1
b .L38
.L37:
Z 15,15,1
A2 15,12
CG .L3m
.L38:
ldrb w17,[x2,x15]
A6 16
AF 8,17,17,1
CU 12,17,3
lsl w7,w9,w17
CU 11,8,5
A8 19,1,12
CE 8,10,12
G 12,80
Z 0,19,576
Z 6,19,672
A8 23,27,11
A8 24,1,11
Z 11,19,864
G 11,104
Z 11,19,960
Z 12,19,768
G 11,96
Z 11,19,1056
G 12,312
G 11,88
b .L3c
.L39:
A8 8,11,8
F 11,21,23,8
F 4,20,30,8
A8 11,11,4
A8 4,21,20
G4
A8 8,8,22
A5 4,8,23,16
A8 8,20,11
F 21,11,30,40
F 22,4,23,40
A8 20,22,21
A8 11,4,11
G2
A8 8,20,8
A5 11,8,23,48
A8 11,21,4
G5
A8 20,22,20
C 22,23,88
A5 11,20,23,64
A8 11,21,4
A8 8,22,8
GA
A8 8,8,11
FT
A8 8,8,4
EY
A8 8,11,8
ET
A8 8,11,8
FE
A8 8,11,8
M 8,24,32
GE
A8 8,11,8
M 8,24,40
GF
A8 8,11,8
M3
C 8,24,56
C 11,28,56
A8 8,11,8
GT
C 8,24,64
C 11,28,64
A8 8,11,8
FU
C 8,24,72
C 11,28,72
A8 8,11,8
FY
C 8,24,80
C 11,28,80
A8 8,11,8
FZ
C 8,24,88
C 11,28,88
A8 8,11,8
.L3a:
GZ
orr w14,w14,w7
AA 3,10,17
C0 8,11
A1 8,3
AA 3,24,17
.L3b:
Z 16,16,1
AE 16,15
CG .L37
.L3c:
ldrb w28,[x2,x16]
orr w3,w14,w13
lsl w11,w9,w28
orr w11,w11,w7
tst w11,w3
CG .L3b
A0 11,10,28
A2 11,1
E5 .L3b
AE 11,8
b.ge .L3b
A0 4,24,28
E0 3,11,1
A2 4,0
AN 20,4,mi
AE 20,3
C6 .L3b
AF 28,28,28,1
E0 21,11,58
CU 28,28,5
A8 30,27,28
A8 28,1,28
CM 21,.L3d
A8 21,3,11
AE 20,21
b.hi .L3d
AG 12,288230376151711743
AE 8,12
b.gt .L3d
sub x3,x8,x20,lsl #1
A8 3,3,11
A2 3,1
E5 .L3b
AE 3,8
b.ge .L3b
AR 8,30
AR 11,23
A2 4,0
b.le .L39
AC 8,11,8
F 11,21,23,8
F 4,20,30,8
AC 11,11,4
AC 4,21,20
G4
AC 8,8,22
A5 4,8,23,16
AC 8,20,11
F 21,11,30,40
F 22,4,23,40
AC 20,22,21
AC 11,4,11
G2
AC 8,20,8
A5 11,8,23,48
AC 11,21,4
G5
AC 20,22,20
C 22,23,88
A5 11,20,23,64
AC 11,21,4
AC 8,22,8
GA
AC 8,11,8
FT
AC 8,4,8
EY
AC 8,8,11
ET
AC 8,8,11
FE
AC 8,8,11
M 8,24,32
GE
AC 8,8,11
M 8,24,40
GF
AC 8,8,11
M3
C 8,24,56
C 11,28,56
AC 8,8,11
GT
C 8,24,64
C 11,28,64
AC 8,8,11
FU
C 8,24,72
C 11,28,72
AC 8,8,11
FY
C 8,24,80
C 11,28,80
AC 8,8,11
FZ
C 8,24,88
C 11,28,88
AC 8,8,11
b .L3a
.L3d:
tbnz x4,#63,.L3e
A8 3,4,3
E3 3,3,11
CM 3,.L3f
b .L3b
.L3e:
AC 3,3,4
E3 3,3,11
neg x3,x3
E1 3,.L3b
.L3f:
U 21,3,11
AP 25,3,63
C8 22,3,11
U 20,4,3
C8 26,21,3
A9 22,25,11,22
T 4,4,3
A9 25,21,25,26
U 21,21,3
CA 4,4,20,63
subs x20,x8,x20,lsl #1
A9 22,22,3,25
ngc x25,x4
Y 4,20,21
A3 20,25,22
A2 4,1
sbcs xzr,x20,xzr
E5 .L3b
AE 4,8
A 22,80
N 21,112
sbcs xzr,x20,xzr
b.ge .L3b
E0 11,11,50
P 6,0,64
CM 11,.L3g
Z 11,3,15
A2 11,30
b.hi .L3g
AM 8,11,30
A1 0,5
AM 20,21,23
orr w14,w14,w7
F 22,25,23,16
AA 4,10,17
R 8,8,3,20
F 26,27,23,32
F 12,5,23,48
R 11,11,3,21
F 20,21,30,16
R 20,20,3,22
G 8,56
R 21,21,3,25
F 22,25,30,32
R 8,22,3,26
R 25,25,3,27
F 26,27,30,48
A5 20,21,23,16
F 20,21,23,80
R 12,26,3,12
G 8,48
F 8,6,23,64
R 22,27,3,5
F 26,27,30,64
A 5,56
C7 5,11,23
R 11,27,3,6
A1 5,0
F 0,6,30,80
R 8,26,3,8
A5 12,22,23,48
R 0,0,3,20
E 27,20,40
R 6,6,3,21
A5 20,25,23,32
A5 8,11,23,64
A5 0,6,23,80
E 6,0,64
AR 8,28
AM 11,12,24
R 8,8,3,11
FT
R 8,8,3,12
M 8,24,8
stur x8,[x19,#96]
C 8,28,16
C 11,24,16
R 8,8,3,11
M 8,24,16
stur x8,[x19,#192]
C 8,28,24
C 11,24,24
R 8,8,3,11
M 8,24,24
M 8,19,288
C 8,28,32
C 11,24,32
R 8,8,3,11
M 8,24,32
M 8,19,384
C 8,28,40
C 11,24,40
R 8,8,3,11
M 8,24,40
M 8,19,480
C 8,28,48
C 11,24,48
R 8,8,3,11
M3
C 8,28,56
C 11,24,56
R 8,8,3,11
GT
C 8,28,64
C 11,24,64
R 8,8,3,11
FU
C 8,28,72
C 11,24,72
R 8,8,3,11
FY
C 8,28,80
C 11,24,80
R 8,8,3,11
FZ
C 8,28,88
C 11,24,88
R 8,8,3,11
GZ
C0 8,11
A1 8,4
AA 4,24,17
b .L3b
.L3g:
A6 11
b .L3j
.L3h:
AA 4,21,17
.L3i:
Z 11,11,8
A2 11,96
CG .L3k
.L3j:
AE 22,11
CG .L3h
CE 12,28,11
CE 0,24,11
U 20,12,3
AP 6,0,63
T 12,12,3
C1 20,0,20
C2 12,6,12
AP 6,12,63
CY 0,20,6
CY 12,12,6
C1 0,0,6
C2 12,12,6
AE 0,5
sbcs xzr,x12,xzr
b.hs .L3l
str x20,[x21,x11]
b .L3i
.L3k:
AM 8,11,30
orr w14,w14,w7
F 12,0,30,16
AA 4,10,17
AM 21,22,23
U 11,11,3
U 8,8,3
U 12,12,3
AC 11,22,11
F 22,25,23,16
U 27,0,3
F 0,6,30,32
AC 8,21,8
F 20,21,30,48
C7 8,11,23
U 0,0,3
AC 8,22,12
F 26,12,30,64
U 6,6,3
AC 11,25,27
A 27,40
F 22,25,23,32
A5 8,11,23,16
U 20,20,3
U 11,12,3
AC 12,22,0
AC 0,25,6
F 8,22,30,80
U 21,21,3
A5 12,0,23,32
F 6,12,23,48
U 26,26,3
AC 0,6,20
F 6,20,23,64
U 8,8,3
AC 12,12,21
A5 0,12,23,48
U 3,22,3
AC 12,6,26
AC 11,20,11
F 6,0,23,80
A5 12,11,23,64
AC 8,6,8
AC 11,0,3
E 6,0,64
A5 8,11,23,80
E 12,8,112
C7 12,8,24
stur x8,[x19,#96]
E 11,8,128
AA 12,1,17
A 12,312
M 11,24,16
stur x11,[x19,#192]
M 8,24,24
M 8,19,288
E 11,8,144
M 11,24,32
M 11,19,384
M 8,24,40
M 8,19,480
E 11,8,160
M 11,24,48
C0 11,0
GT
E 11,8,176
M 11,24,64
C0 11,12
A 12,104
M 8,24,72
C0 8,12
E 11,8,192
A 12,96
M 11,24,80
C0 11,12
GZ
C0 8,11
A1 8,4
b .L3b
.L3l:
E 6,0,64
b .L3b
.L3m:
A 4,24
cbz w14,.L3s
CN 12,36
sub w8,w14,#1
and w8,w14,w8
C9 12,7
ccmp w8,#0,#0,hi
ccmp x4,#0,#0,eq
CG .L3n
CN 8,20
E2 12,12,1
CR 13,14
cmp w12,w8
CT .L30
.L3n:
A6 8
A7 9,1
N 10,208
b .L3q
.L3o:
Z 12,13,1
.L3p:
Z 9,9,1
Z 8,8,1
strb w11,[x2,w12,sxtw]
A2 9,12
CG .L3s
.L3q:
ldrb w11,[x2,x9]
A1 13,8
A0 12,10,11
.L3r:
ldrb w14,[x2,x13]
A0 15,10,14
AE 15,12
b.le .L3o
Z 15,13,1
A8 16,2,13
sub x13,x13,#1
A2 15,1
strb w14,[x16,#1]
b.gt .L3r
A6 12
b .L3p
.L3s:
E 20,19,384
A 30,304
E 22,21,368
E 24,23,352
E 26,25,336
E 28,27,320
add sp,sp,#400
ret
.L3t:
.size gram_lagrange_12,.L3t-gram_lagrange_12
.p2align 2
.type g12_mv64,@function
g12_mv64:
A6 8
A7 9,441
A7 10,250
.L3u:
A2 8,6
CG .L3x
A6 13
A6 12
A6 11
A1 14,1
.L3v:
A2 13,24
CG .L3w
ldrsw x15,[x0,x13]
AR 16,14
Z 13,13,4
C 17,14,48
Z 14,14,8
A9 12,16,15,12
A9 11,17,15,11
b .L3v
.L3w:
U 12,12,9
AF 13,2,8,3
Z 8,8,1
Z 0,0,24
U 11,11,10
C0 12,13
M 11,13,48
b .L3u
.L3x:
ret
.L3y:
.size g12_mv64,.L3y-g12_mv64
.p2align 2
.type run_lll_stage,@function
run_lll_stage:
sub sp,sp,#192
P 29,30,96
N 29,96
P 26,25,128
C 25,29,96
A1 26,7
P 28,27,112
CR 27,5
A1 28,0
P 24,23,144
A1 23,2
A1 24,1
P 22,21,160
A1 21,4
A1 22,3
P 20,19,176
A1 19,6
A1 0,1
A1 1,2
A1 2,3
A1 3,4
C5 4
C5 5
FN
EG
A7 4,1
C5 5
FN
Z 8,22,96
A7 20,1
CR 9,27
G 8,16
CR 8,20
G 19,40
A5 9,8,29,-16
stur x26,[x29,#-24]
stur x28,[x29,#-40]
.L3z:
sxtw x27,w20
A1 0,28
A1 1,24
A1 2,23
A1 3,22
CR 4,20
sub x28,x27,#1
A1 6,26
CR 5,28
M0
A7 8,96
CU 26,28,3
A0 11,21,27
CC 15,27,8,22
CE 8,21,26
CE 19,15,26
U 9,19,19
T 10,19,19
CA 9,10,9,44
U 10,9,8
T 9,9,8
CA 9,9,10,44
A8 20,11,9
A2 20,1
E5 .L4k
ldur x10,[x29,#-16]
E0 11,20,54
U 9,8,10
T 8,8,10
CU 10,20,10
AE 10,9
A4 11,8
b.ge .L40
A 10,40
ldr w8,[x10]
E2 8,8,1
C9 8,700
str w8,[x10]
b.hi .L4n
ldrb w8,[x23,x27]
ldrb w9,[x23,x28]
strb w8,[x23,x28]
clz x8,x20
strb w9,[x23,x27]
A7 9,33
ldr w16,[x10]
subs w8,w9,w8
A0 0,21,27
csel w8,wzr,w8,lo
C9 16,349
b.hi .L44
lsr x10,x20,x8
E1 10,.L44
lsr x9,x0,x8
A0 12,21,28
E1 9,.L45
AP 13,12,63
E0 11,20,48
cmp x12,x20,lsl #16
A4 13,11
b.hs .L45
AG 11,4611686018427387904
lsr x8,x12,x8
stur x12,[x29,#-32]
E3 10,11,10
G 13,48
U 11,8,10
C8 8,8,10
U 12,10,9
C8 9,10,9
CA 8,8,11,18
U 10,8,19
T 8,8,19
CA 17,9,12,18
CA 0,8,10,44
b .L48
.L40:
ldur x26,[x29,#-24]
ldur x28,[x29,#-40]
C9 27,2
E5 .L42
sub w20,w27,#1
.L41:
sub w20,w20,#1
A1 0,28
A1 1,24
A1 2,23
A1 3,22
CR 4,27
CR 5,20
A1 6,26
M0
C9 20,1
b.ge .L41
.L42:
ldur x8,[x29,#-8]
E2 20,27,1
cmp w27,w8
E5 .L4i
C9 27,11
CG .L4i
EG
CR 4,20
C5 5
A1 6,25
bl gso_row_g64
cbz w0,.L4j
cmn w27,#1
E5 .L4j
C5 28
E2 19,27,2
.L43:
EG
CR 4,28
A7 5,1
FN
E2 28,28,1
cmp w19,w28
CT .L43
CR 8,20
stur x8,[x29,#-8]
b .L4h
.L44:
A0 12,21,28
.L45:
A1 1,20
stur x12,[x29,#-32]
CP 16,28
G 15,32
bl div_q_64_exact
ldur x8,[x29,#-32]
A1 17,0
AP 9,8,63
G 9,48
E1 19,.L46
U 0,8,19
A1 2,20
A6 3
G 26,8
A1 26,17
T 1,8,19
bl round_div_i128
A1 17,26
A 26,8
b .L47
.L46:
A6 0
.L47:
A 15,32
CN 16,28
.L48:
C9 27,2
E5 .L4a
A7 9,96
CR 10,28
A9 8,28,9,22
CC 9,27,9,22
.L49:
AR 11,9
AR 12,8
E4 10,10,1
str x11,[x8],#8
str x12,[x9],#8
CT .L49
.L4a:
ldur x8,[x29,#-8]
cmp w27,w8
b.ge .L4c
A7 8,96
ldur x9,[x29,#-8]
A 11,16
smull x8,w27,w8
sxtw x9,w9
AF 10,8,28,3
A7 8,104
AC 9,9,27
CC 8,27,8,11
A8 10,11,10
.L4b:
AR 11,8
AR 14,10
E4 9,9,1
U 12,11,19
T 13,11,19
CA 12,13,12,44
AC 12,14,12
U 13,12,0
str x12,[x8],#96
T 14,12,0
CA 13,14,13,44
A8 11,11,13
str x11,[x10],#96
CT .L4b
.L4c:
ldur x10,[x29,#-32]
AP 9,17,63
tst w16,#0x7f
AA 20,21,28
C8 8,10,17
A9 8,10,9,8
A 9,48
A9 8,9,17,8
U 9,10,17
CA 8,8,9,44
AA 8,21,27
str x0,[x15,x26]
CG .L4d
A2 8,1
E5 .L4d
AG 8,-72057594037927936
AG 9,-144115188075855871
A8 8,0,8
AE 8,9
CF .L4d
ldur x26,[x29,#-24]
C9 16,351
CF .L4g
and w8,w16,#0xf
cbnz w8,.L4g
ldur x8,[x29,#-8]
tbz w8,#31,.L4e
b .L4g
.L4d:
ldur x26,[x29,#-24]
ldur x8,[x29,#-8]
tbnz w8,#31,.L4g
.L4e:
ldur x8,[x29,#-8]
C5 20
E2 19,8,1
.L4f:
EG
CR 4,20
A7 5,1
A1 6,25
bl gso_row_g64
cbnz w0,.L4l
E2 20,20,1
cmp w19,w20
CT .L4f
.L4g:
C9 27,1
csinc w20,w28,wzr,gt
.L4h:
ldur x28,[x29,#-40]
.L4i:
C9 20,12
C5 0
E5 .L3z
b .L4m
.L4j:
CR 8,20
stur x8,[x29,#-8]
b .L4i
.L4k:
A7 0,-6
b .L4m
.L4l:
A7 0,-8
.L4m:
E 20,19,176
E 22,21,160
E 24,23,144
E 26,25,128
E 28,27,112
E 29,30,96
add sp,sp,#192
ret
.L4n:
A7 0,-7
b .L4m
.L4o:
.size run_lll_stage,.L4o-run_lll_stage
.p2align 2
.type gso_row_g64,@function
gso_row_g64:
sub sp,sp,#224
ldr w8,[x6]
P 29,30,128
N 29,128
P 28,27,144
E2 8,8,1
P 26,25,160
C9 8,512
P 24,23,176
P 22,21,192
P 20,19,208
G 3,24
str w8,[x6]
C6 .L4p
A7 0,-21
b .L55
.L4p:
sxtw x24,w4
A1 23,1
C9 4,0
ldrb w9,[x1,x24]
b.le .L4y
A7 8,96
CR 22,5
A1 19,2
umaddl x26,w9,w8,x0
A6 27
CR 25,4
AG 28,-1
N 21,32
A1 20,2
P 9,0,8
.L4q:
ldrb w8,[x23,x27]
A0 0,26,8
AP 8,0,63
E1 27,.L4s
A6 9
.L4r:
A0 10,20,9
A0 11,21,9
Z 9,9,1
U 12,11,10
T 10,11,10
CA 11,10,12,44
AP 10,10,44
C1 0,0,11
C2 8,8,10
AE 27,9
CT .L4r
.L4s:
AG 9,-4611686018427387904
AG 10,-9223372036854775807
Y 9,0,9
A3 8,8,28
AE 9,10
A4 8,28
CF .L4z
A 8,24
AA 0,21,27
A0 1,8,27
A2 1,1
E5 .L50
cbz w22,.L4u
bl div_q_64_exact
.L4t:
A2 0,0
AN 8,0,mi
E0 8,8,58
CM 8,.L4z
A7 8,96
Z 20,20,96
CC 8,24,8,19
AA 0,8,27
Z 27,27,1
AE 27,25
CT .L4q
b .L51
.L4u:
E1 0,.L4t
A2 0,0
AN 8,0,mi
AE 8,1
b.hs .L4v
A6 9
b .L4w
.L4v:
E3 9,8,1
R 8,9,1,8
CU 9,9,44
.L4w:
E0 10,1,41
clz x11,x1
A7 12,23
sub w11,w12,w11
A2 10,0
csel x11,x11,xzr,ne
lsr x10,x1,x11
E1 10,.L4x
lsr x8,x8,x11
A2 0,0
CU 8,8,22
E3 11,8,10
R 8,11,10,8
AF 9,9,11,22
CU 8,8,22
add x8,x8,x10,lsr #1
E3 8,8,10
A8 8,9,8
AN 0,8,lt
b .L4t
.L4x:
A6 0
b .L4t
.L4y:
A7 8,96
umaddl x8,w9,w8,x0
A0 8,8,9
AP 9,8,63
b .L53
.L4z:
A7 0,-23
b .L55
.L50:
A7 0,-22
b .L55
.L51:
E 10,8,8
A7 9,96
N 11,32
umaddl x8,w10,w9,x8
A0 8,8,10
CC 10,24,9,19
AP 9,8,63
.L52:
ldr x12,[x10],#8
ldr x13,[x11],#8
U 14,13,12
T 12,13,12
CA 13,12,14,44
AP 12,12,44
C1 8,8,13
C2 9,9,12
E4 25,25,1
CT .L52
.L53:
AG 10,-4611686018427387904
AG 11,-1
AG 12,-4611686018427387903
Y 10,8,10
A3 9,9,11
AE 10,12
A4 9,11
b.hs .L54
A7 0,-24
b .L55
.L54:
A 9,24
C5 0
AA 8,9,24
.L55:
E 20,19,208
E 22,21,192
E 24,23,176
E 26,25,160
E 28,27,144
E 29,30,128
add sp,sp,#224
ret
.L56:
.size gso_row_g64,.L56-gso_row_g64
.p2align 2
.type size_reduce_g64,@function
size_reduce_g64:
A7 8,96
AG 10,8796093022208
AG 12,1
CC 8,4,8,3
movk x12,#4096,lsl #32
ldr x9,[x8,w5,sxtw #3]
A8 11,9,10
AE 11,12
CF .L57
AC 10,10,9
AP 11,11,44
A2 9,0
E0 10,10,44
csneg x14,x11,x10,ge
E1 14,.L57
ldr w9,[x6]
E2 9,9,1
C9 9,3000
str w9,[x6]
C6 .L58
A7 0,-6
ret
.L57:
C5 0
ret
.L58:
str x25,[sp,#-64]!
sxtw x10,w5
sxtw x9,w4
U 4,14,14
P 20,19,48
ldrb w12,[x2,x10]
ldrb w15,[x2,x9]
T 6,14,14
P 24,23,16
AF 13,12,12,1
AF 11,15,15,1
P 22,21,32
CU 17,13,5
CU 16,11,5
A8 13,1,17
A8 11,1,16
A0 2,13,12
A0 7,11,12
C8 19,4,2
AP 20,2,63
U 12,14,7
T 7,14,7
A9 19,4,20,19
U 20,4,2
A0 4,11,15
CA 7,7,12,63
A9 6,6,2,19
AP 19,4,63
subs x12,x4,x12,lsl #1
C2 7,19,7
AG 19,-2305843009213693952
Y 12,12,20
AG 20,-2305843009213693951
A3 6,7,6
Y 7,12,19
AG 19,-1
A3 6,6,19
AE 7,20
A4 6,19
b.hs .L5a
.L59:
A7 0,-6
b .L5i
.L5a:
A2 14,1
A8 16,0,16
A8 17,0,17
CG .L5d
cmn x14,#1
CT .L5j
AM 14,0,17
C9 5,0
G6
A8 14,2,14
A8 0,4,0
C7 14,0,16
A8 2,19,6
A8 4,20,7
F 14,7,16,32
ER
A8 14,14,0
A8 0,7,6
G3
A8 14,2,14
A8 0,4,0
A8 2,19,6
A8 4,20,7
EP
A8 14,0,14
A8 17,2,17
EZ
A8 15,1,14
A8 16,17,16
C0 16,11
C0 16,15
C 16,13,8
A8 16,16,0
FC
A8 16,17,16
F0
A8 16,17,16
F1
A8 16,17,16
F2
A8 16,17,16
F3
A8 16,17,16
F4
A8 16,17,16
F5
A8 16,17,16
F6
A8 16,17,16
F7
A8 16,17,16
F8
A8 13,13,16
G1
b.le .L5c
EE
.L5b:
G7
A8 12,13,12
str x12,[x9],#8
CT .L5b
.L5c:
ldr x9,[x8,w5,sxtw #3]
AG 10,17592186044416
b .L5g
.L5d:
AM 14,0,17
C9 5,1
G6
AC 14,2,14
AC 0,4,0
C7 14,0,16
AC 2,19,6
AC 4,20,7
F 14,7,16,32
ER
AC 14,14,0
AC 0,7,6
G3
AC 14,2,14
AC 0,4,0
AC 2,19,6
AC 4,20,7
EP
AC 14,0,14
AC 17,2,17
EZ
A8 15,1,14
AC 16,16,17
C0 16,11
C0 16,15
C 16,13,8
AC 16,0,16
FC
AC 16,16,17
F0
AC 16,16,17
F1
AC 16,16,17
F2
AC 16,16,17
F3
AC 16,16,17
F4
AC 16,16,17
F5
AC 16,16,17
F6
AC 16,16,17
F7
AC 16,16,17
F8
AC 13,16,13
G1
E5 .L5f
EE
.L5e:
G7
AC 12,13,12
str x12,[x9],#8
CT .L5e
.L5f:
ldr x9,[x8,w5,sxtw #3]
AG 10,-17592186044416
.L5g:
A8 9,9,10
.L5h:
C5 0
str x9,[x8,w5,sxtw #3]
.L5i:
G9
ldr x25,[sp],#64
ret
.L5j:
Z 0,14,15
A2 0,30
b.hi .L5l
AG 0,1125899906842623
AE 4,0
b.gt .L5l
AG 0,1125899906842624
AE 2,0
b.ge .L5l
AM 0,6,17
AM 2,4,16
R 2,0,14,2
F 0,20,17,16
R 4,6,14,4
F 6,7,16,16
R 19,0,14,6
A2 2,0
R 6,20,14,7
F 7,20,16,32
C7 2,4,16
AN 2,2,mi
A2 4,0
F 0,21,17,32
AN 4,4,mi
A2 19,0
AY 2,4,2
AN 4,19,mi
A5 19,6,16,16
R 0,0,14,7
A2 6,0
F 22,23,17,48
AN 6,6,mi
R 7,21,14,20
F 20,21,16,48
AY 4,6,4
R 20,22,14,20
F 22,24,16,64
A2 0,0
AY 2,4,2
R 21,23,14,21
A5 0,7,16,32
AN 0,0,mi
A2 7,0
F 23,19,17,64
AN 6,7,mi
A2 20,0
AY 0,6,0
AN 7,20,mi
A5 20,21,16,48
R 22,23,14,22
A2 21,0
F 23,17,17,80
AN 4,21,mi
R 19,19,14,24
F 24,25,16,80
AY 0,7,0
R 23,23,14,24
AY 0,0,2
A2 22,0
R 17,17,14,25
AN 6,22,mi
A2 19,0
AY 4,6,4
A5 22,19,16,64
AN 6,19,mi
A2 23,0
AY 4,6,4
AN 6,23,mi
AY 2,6,4
A2 17,0
A5 23,17,16,80
AY 0,2,0
AN 2,17,mi
AY 0,2,0
E0 0,0,24
CM 0,.L59
AR 16,13
AM 17,0,11
CU 15,15,3
C9 5,1
R 17,16,14,17
A8 16,1,15
C0 17,11
C0 17,16
C 17,13,8
R 17,17,14,0
M 17,11,8
M 17,16,96
C 17,13,16
C 0,11,16
R 17,17,14,0
M 17,11,16
M 17,16,192
C 17,13,24
C 0,11,24
R 17,17,14,0
M 17,11,24
M 17,16,288
C 17,13,32
C 0,11,32
R 17,17,14,0
M 17,11,32
M 17,16,384
C 17,13,40
C 0,11,40
R 17,17,14,0
M 17,11,40
M 17,16,480
C 17,13,48
C 0,11,48
R 17,17,14,0
M 17,11,48
M 17,16,576
C 17,13,56
C 0,11,56
R 17,17,14,0
M 17,11,56
M 17,16,672
C 17,13,64
C 0,11,64
R 17,17,14,0
M 17,11,64
M 17,16,768
C 17,13,72
C 0,11,72
R 17,17,14,0
M 17,11,72
M 17,16,864
C 17,13,80
C 0,11,80
R 17,17,14,0
M 17,11,80
M 17,16,960
C 13,13,88
C 17,11,88
R 13,13,14,17
M 13,11,88
M 13,16,1056
str x12,[x11,x15]
E5 .L5p
EE
.L5k:
ldr x12,[x10],#8
AR 13,9
EU
CT .L5k
b .L5p
.L5l:
A6 0
.L5m:
CE 2,17,0
U 4,2,14
T 6,2,14
CE 2,16,0
AP 7,2,63
C1 2,2,4
C2 4,7,6
AP 6,4,63
CY 7,2,6
CY 4,4,6
C1 7,7,6
C2 4,4,6
AZ 4,4,7,24
CM 4,.L59
Z 4,0,8
str x2,[x16,x0]
A2 4,96
A1 0,4
CT .L5m
AF 16,1,15,3
A6 17
.L5n:
CE 0,13,17
U 1,0,14
T 2,0,14
CE 0,11,17
AP 4,0,63
C1 0,0,1
C2 1,4,2
AP 2,1,63
CY 4,0,2
CY 1,1,2
C1 4,4,2
C2 1,1,2
AZ 1,1,4,61
CM 1,.L59
Z 1,17,8
str x0,[x11,x17]
A2 1,96
A1 17,1
str x0,[x16],#96
CT .L5n
C9 5,1
AA 12,11,15
E5 .L5p
EE
.L5o:
ldr x12,[x10],#8
AR 13,9
EU
CT .L5o
.L5p:
ldr x9,[x8,w5,sxtw #3]
sub x9,x9,x14,lsl #44
b .L5h
.L5q:
.size size_reduce_g64,.L5q-size_reduce_g64
.p2align 2
.type u128_shr,@function
u128_shr:
cbz w2,.L5t
C9 2,127
C6 .L5r
A6 0
A6 1
ret
.L5r:
C9 2,64
CF .L5s
lsr x0,x1,x2
A6 1
ret
.L5s:
CU 8,1,1
CR 9,2
mvn w10,w2
lsr x9,x0,x9
lsr x1,x1,x2
lsl x8,x8,x10
AY 0,8,9
.L5t:
ret
.L5u:
.size u128_shr,.L5u-u128_shr
.p2align 2
.type div_q_64_exact,@function
div_q_64_exact:
E1 0,.L5v
E0 8,1,51
clz x9,x1
A7 10,13
sub w9,w10,w9
A2 8,0
csel x9,x9,xzr,ne
lsr x8,x1,x9
E1 8,.L5w
A2 0,0
AN 10,0,mi
A2 0,0
E3 11,10,1
R 10,11,1,10
lsr x9,x10,x9
CU 9,9,11
E3 10,9,8
R 9,10,8,9
CU 9,9,11
E3 12,9,8
R 9,12,8,9
CU 9,9,11
E3 13,9,8
R 9,13,8,9
CU 9,9,11
add x9,x9,x8,lsr #1
E3 8,9,8
CU 9,10,33
AF 9,9,11,44
AF 9,9,12,22
AF 9,9,13,11
A8 8,9,8
AN 0,8,lt
.L5v:
ret
.L5w:
A6 0
ret
.L5x:
.size div_q_64_exact,.L5x-div_q_64_exact
.p2align 2
.type iv_mul_q44,@function
iv_mul_q44:
C8 9,2,0
AP 10,0,63
AP 13,1,63
AG 8,-1
C8 11,4,0
A9 9,2,10,9
A9 10,4,10,11
C8 11,2,1
U 12,2,0
U 14,4,0
A9 9,3,0,9
A9 10,5,0,10
AE 14,12
A9 11,2,13,11
C8 15,4,1
A4 10,9
U 16,2,1
C3 17,14,12,lt
A9 11,3,1,11
A9 13,4,13,15
C3 15,10,9,lt
AE 12,14
A4 9,10
U 0,4,1
C3 9,10,9,lt
C3 10,14,12,lt
AE 16,17
A9 12,5,1,13
A4 11,15
C3 13,11,15,lt
C3 14,16,17,lt
AE 10,16
A4 9,11
C3 9,11,9,lt
C3 10,16,10,lt
AE 0,14
A4 12,13
C3 11,0,14,lt
C3 13,12,13,lt
AE 10,0
A4 9,12
CA 11,13,11,44
C3 10,0,10,lt
C3 9,12,9,lt
AP 12,13,44
E4 11,11,1
CA 10,9,10,44
AP 9,9,44
A3 8,12,8
C7 11,8,6
adds x8,x10,#1
cinc x9,x9,hs
C7 8,9,7
ret
.L5y:
.size iv_mul_q44,.L5y-iv_mul_q44
.p2align 2
.type OUTLINED_FUNCTION_0,@function
OUTLINED_FUNCTION_0:
C8 8,21,0
AP 9,0,63
A7 14,96
A9 8,21,9,8
U 9,21,0
A9 8,20,0,8
AE 24,8
ret
.L5z:
.size OUTLINED_FUNCTION_0,.L5z-OUTLINED_FUNCTION_0
.p2align 2
.type OUTLINED_FUNCTION_1,@function
OUTLINED_FUNCTION_1:
F9
P 22,21,64
P 20,19,80
ret
.L60:
.size OUTLINED_FUNCTION_1,.L60-OUTLINED_FUNCTION_1
.p2align 2
.type OUTLINED_FUNCTION_2,@function
OUTLINED_FUNCTION_2:
G8
ret
.L61:
.size OUTLINED_FUNCTION_2,.L61-OUTLINED_FUNCTION_2
.p2align 2
.type OUTLINED_FUNCTION_3,@function
OUTLINED_FUNCTION_3:
A7 8,96
N 9,2952
A6 21
A9 8,27,8,9
ret
.L62:
.size OUTLINED_FUNCTION_3,.L62-OUTLINED_FUNCTION_3
