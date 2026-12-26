.macro ZW230
R 0,19,0
bl _w23_mont_inv64_asm
A 22,0
BY
.endm
.text
.macro B a,b,c
adcs x\a,x\b,x\c
.endm
.macro X a,b,c
subs x\a,x\b,x\c
.endm
.macro B0 a,b
ldr x\a,[sp,#\b]
.endm
.macro B1 a,b
str x\a,[sp,#\b]
.endm
.macro B2 a,b,c
lsr x\a,x\b,#\c
.endm
.macro B3 a,b,c,d
extr x\a,x\b,x\c,#\d
.endm
.macro B4 a,b
cmp x\a,#\b
.endm
.macro B5 a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro u a,b,c
add x\a,x\b,x\c
.endm
.macro z a,b,c
orr x\a,x\b,x\c
.endm
.macro Zb a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro Z a,b,c,s
add x\a,x\b,x\c,lsl #\s
.endm
.macro h a,b
clz x\a,x\b
.endm
.macro l a,b
sbcs x\a,x\b,xzr
.endm
.macro m a,b,c
adcs x\a,x\b,x\c
.endm
.macro w a,b,c
orr x\a,x\b,x\c
.endm
.macro Z4 a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro Z8 a,l
cbz x\a,\l
.endm
.macro B6
stp x29,x30,[sp,#-96]!
P 19,20,16
P 21,22,32
P 23,24,48
P 25,26,64
P 27,28,80
.endm
.macro B7
O 27,28,80
O 25,26,64
O 23,24,48
O 21,22,32
O 19,20,16
ldp x29,x30,[sp],#96
.endm
.macro B8
stp x29,x30,[sp,#-112]!
P 19,20,16
P 21,22,32
P 23,24,48
P 25,26,64
P 27,28,80
.endm
.macro B9
O 27,28,80
O 25,26,64
O 23,24,48
O 21,22,32
O 19,20,16
ldp x29,x30,[sp],#112
.endm
.macro F a,b,c
add x\a,x\b,x\c
.endm
.macro Y a,b,c
sub x\a,x\b,x\c
.endm
.macro a a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro c a,o
ldr x\a,[sp,#\o]
.endm
.macro e a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro f a,p,i
add x\a,x\p,x\i,lsl #3
.endm
.macro g a,b
adc x\a,x\b,xzr
.endm
.macro A a,b
mov x\a,x\b
.endm
.macro C a,i
mov x\a,#\i
.endm
.macro E a,b,i
add x\a,x\b,#\i
.endm
.macro G a,b,c
adds x\a,x\b,x\c
.endm
.macro I a,b,c
sbcs x\a,x\b,x\c
.endm
.macro K a,b,c
mul x\a,x\b,x\c
.endm
.macro L a,b,c
umulh x\a,x\b,x\c
.endm
.macro M a,b,p,o
ldp x\a,x\b,[x\p,#\o]
.endm
.macro N a,b,p,o
stp x\a,x\b,[x\p,#\o]
.endm
.macro O a,b,o
ldp x\a,x\b,[sp,#\o]
.endm
.macro P a,b,o
stp x\a,x\b,[sp,#\o]
.endm
.macro R a,p,o
ldr x\a,[x\p,#\o]
.endm
.macro T a,b,c
eor x\a,x\b,x\c
.endm
.macro U a,b,c
orr x\a,x\b,x\c
.endm
.macro W a,b,i
subs x\a,x\b,#\i
.endm
.macro Ba name
.p2align 4
.globl \name
\name:
.endm
Ba _w23_cof_gap_filter_asm
cbnz x3,.Lv
cbnz x2,.Lt
cbnz x1,.Lr
C 0,0
ret
.Lr:
B4 1,4
b.lo .Li
b.hi .Ls
Z8 0,.Li
.Ls:
C 4,1
lsl x4,x4,#59
cmp x1,x4
b.lo .L2
b.hi .Le
Z8 0,.L2
.Le:
C 0,2
ret
.Lt:
B4 2,16
b.lo .Le
b.hi .Lu
U 4,1,0
Z8 4,.Le
.Lu:
C 4,1
lsl x4,x4,#56
cmp x2,x4
b.lo .L2
C 0,3
ret
.Lv:
B4 3,64
b.lo .Lw
b.hi .L2
U 4,2,1
U 4,4,0
cbnz x4,.L2
.Lw:
C 0,3
ret
.Li:
C 0,0
ret
.L2:
C 0,1
ret
Ba _w23_mont_inv64_asm
A 1,0
C 2,2
.macro BN
T 13,5,25
T 14,6,26
T 15,7,27
T 16,8,28
U 13,13,14
U 15,15,16
U 13,13,15
.endm
.macro BO
staddb w25,[x0]
W 14,14,1
.endm
.macro BP
g 13,11
G 6,6,12
g 12,13
.endm
.macro BQ
P 19,20,0
P 21,22,16
P 23,24,32
P 25,26,48
P 27,28,64
P 29,30,80
.endm
.macro BR
O 29,30,80
O 27,28,64
O 25,26,48
O 23,24,32
O 21,22,16
O 19,20,0
.endm
.macro BS
a 3,0,1,2
K 1,1,3
.endm
.macro BT
w 0,0,1
w 2,2,3
w 4,4,5
w 6,6,7
w 0,0,2
w 4,4,6
w 16,0,4
.endm
.macro BU
T 11,5,25
T 12,6,26
T 13,7,27
U 11,11,12
U 11,11,13
.endm
.macro BV
C 14,63
Y 14,14,9
.endm
.macro BW
g 13,11
G 7,7,12
g 12,13
.endm
.macro BX
G 5,5,10
g 12,11
.endm
.macro BY
M 5,6,19,0
.endm
.macro BZ
M 5,6,21,0
.endm
.macro J0
W 28,28,32
.endm
.macro J1
and x14,x0,#0xffff
B2 15,0,16
Z 15,23,15,3
.endm
.macro J2
ldr x0,[x15],#8
.endm
.macro J3
B5 16,16,25,7
Bn x16
.endm
.macro J4
str w0,[x29,x17,lsl #2]
E 17,17,1
.endm
.macro J5
G 5,6,10
g 13,11
G 5,5,12
g 12,13
.endm
.macro J6
A 13,27
.endm
.macro J7
G 10,10,10
m 11,11,11
m 12,12,12
.endm
BS
BS
BS
BS
BS
neg x0,x1
ret
Ba _w23_mont_mul3_asm
B6
M 19,20,2,0
R 21,2,16
M 22,23,3,0
R 24,3,16
C 5,0
C 6,0
C 7,0
C 8,0
C 25,0
.Lx:
e 9,1,25
K 10,9,19
L 11,9,19
BX
K 10,9,20
L 11,9,20
G 6,6,10
BP
K 10,9,21
L 11,9,21
G 7,7,10
BW
G 8,8,12
adc x26,xzr,xzr
K 9,5,4
K 10,9,22
L 11,9,22
BX
K 10,9,23
L 11,9,23
J5
K 10,9,24
L 11,9,24
G 6,7,10
BP
G 7,8,12
g 8,26
E 25,25,1
B4 25,3
b.lo .Lx
X 10,5,22
I 11,6,23
I 12,7,24
l 13,8
b.lo .Ly
A 5,10
A 6,11
A 7,12
.Ly:
N 5,6,0,0
str x7,[x0,#16]
B7
ret
Ba _w23_mont_mul4_asm
B8
P 0,1,96
M 19,20,2,0
M 21,22,2,16
M 23,24,3,0
M 25,26,3,16
C 5,0
C 6,0
C 7,0
C 8,0
C 9,0
C 27,0
.Lz:
c 0,104
e 14,0,27
K 10,14,19
L 11,14,19
BX
K 10,14,20
L 11,14,20
G 6,6,10
BP
K 10,14,21
L 11,14,21
G 7,7,10
BW
K 10,14,22
L 11,14,22
G 8,8,10
g 13,11
G 8,8,12
g 12,13
G 9,9,12
adc x28,xzr,xzr
K 14,5,4
K 10,14,23
L 11,14,23
BX
K 10,14,24
L 11,14,24
J5
K 10,14,25
L 11,14,25
G 6,7,10
BP
K 10,14,26
L 11,14,26
G 7,8,10
BW
G 8,9,12
g 9,28
E 27,27,1
B4 27,4
b.lo .Lz
X 10,5,23
I 11,6,24
I 12,7,25
I 13,8,26
l 14,9
b.lo .LA
A 5,10
A 6,11
A 7,12
A 8,13
.LA:
c 0,96
N 5,6,0,0
N 7,8,0,16
B9
ret
Ba _w23_mr3_base2_asm
B6
A 19,0
A 21,1
E 20,21,64
BY
R 7,19,16
C 10,0
C 11,0
C 12,0
C 13,1
cbnz x7,.L8
cbnz x6,.L7
h 8,5
C 9,63
Y 9,9,8
lsl x10,x13,x9
E 8,8,129
b .L1
.L7:
h 8,6
C 9,63
Y 9,9,8
lsl x11,x13,x9
E 8,8,65
b .L1
.L8:
h 8,7
C 9,63
Y 9,9,8
lsl x12,x13,x9
E 8,8,1
.L1:
J7
adc x13,xzr,xzr
X 14,10,5
I 15,11,6
I 16,12,7
l 17,13
b.lo .L9
A 10,14
A 11,15
A 12,16
.L9:
W 8,8,1
b.ne .L1
N 10,11,20,0
str x12,[x20,#16]
ZW230
R 7,19,16
sub x5,x5,#1
C 23,0
.LB:
tbnz x5,#0,.LC
B3 5,6,5,1
B3 6,7,6,1
B2 7,7,1
E 23,23,1
b .LB
.LC:
N 5,6,21,32
str x7,[x21,#48]
cbnz x7,.LE
cbnz x6,.LD
h 24,5
C 8,63
Y 24,8,24
b .Lj
.LD:
h 24,6
C 8,127
Y 24,8,24
b .Lj
.LE:
h 24,7
C 8,191
Y 24,8,24
.Lj:
M 5,6,20,0
R 7,20,16
N 5,6,21,0
str x7,[x21,#16]
.LF:
.macro J
A 0,21
A 1,21
A 2,21
A 3,19
A 4,22
.endm
J
bl _w23_mont_mul3_asm
B2 8,24,6
R 9,21,32
B4 8,1
b.ne .LG
R 9,21,40
b .Lk
.LG:
B4 8,2
b.ne .Lk
R 9,21,48
.Lk:
and x10,x24,#63
lsr x9,x9,x10
tbz x9,#0,.LI
BZ
R 7,21,16
G 5,5,5
m 6,6,6
m 7,7,7
adc x8,xzr,xzr
M 9,10,19,0
R 11,19,16
X 12,5,9
I 13,6,10
I 14,7,11
l 15,8
b.lo .LH
A 5,12
A 6,13
A 7,14
.LH:
N 5,6,21,0
str x7,[x21,#16]
.LI:
W 24,24,1
b.ge .LF
BY
R 7,19,16
M 8,9,20,0
R 10,20,16
X 25,5,8
I 26,6,9
sbc x27,x7,x10
BZ
R 7,21,16
T 11,5,8
T 12,6,9
T 13,7,10
U 11,11,12
U 11,11,13
Z8 11,.Lf
BU
Z8 11,.Lf
W 23,23,1
b.le .LK
.LJ:
J
bl _w23_mont_mul3_asm
BZ
R 7,21,16
BU
Z8 11,.Lf
W 23,23,1
b.gt .LJ
.LK:
C 0,0
b .LL
.Lf:
C 0,1
.LL:
B7
ret
Ba _w23_mr4_base2_asm
B6
A 19,0
A 21,1
E 20,21,64
BY
M 7,8,19,16
C 10,0
C 11,0
C 12,0
C 13,0
C 15,1
cbnz x8,.Lc
cbnz x7,.Lb
cbnz x6,.La
h 9,5
BV
lsl x10,x15,x14
E 9,9,193
b .L0
.La:
h 9,6
BV
lsl x11,x15,x14
E 9,9,129
b .L0
.Lb:
h 9,7
BV
lsl x12,x15,x14
E 9,9,65
b .L0
.Lc:
h 9,8
BV
lsl x13,x15,x14
E 9,9,1
.L0:
J7
m 13,13,13
adc x14,xzr,xzr
X 15,10,5
I 16,11,6
I 17,12,7
I 23,13,8
l 24,14
b.lo .Ld
A 10,15
A 11,16
A 12,17
A 13,23
.Ld:
W 9,9,1
b.ne .L0
N 10,11,20,0
N 12,13,20,16
ZW230
M 7,8,19,16
sub x5,x5,#1
C 23,0
.LM:
tbnz x5,#0,.LN
B3 5,6,5,1
B3 6,7,6,1
B3 7,8,7,1
B2 8,8,1
E 23,23,1
b .LM
.LN:
N 5,6,21,32
N 7,8,21,48
cbnz x8,.LQ
cbnz x7,.LP
cbnz x6,.LO
h 24,5
C 9,63
Y 24,9,24
b .Lg
.LO:
h 24,6
C 9,127
Y 24,9,24
b .Lg
.LP:
h 24,7
C 9,191
Y 24,9,24
b .Lg
.LQ:
h 24,8
C 9,255
Y 24,9,24
.Lg:
M 5,6,20,0
M 7,8,20,16
N 5,6,21,0
N 7,8,21,16
.LR:
J
bl _w23_mont_mul4_asm
B2 8,24,6
E 9,21,32
e 9,9,8
and x10,x24,#63
lsr x9,x9,x10
tbz x9,#0,.LT
BZ
M 7,8,21,16
G 5,5,5
m 6,6,6
m 7,7,7
m 8,8,8
adc x9,xzr,xzr
M 10,11,19,0
M 12,13,19,16
X 14,5,10
I 15,6,11
I 16,7,12
I 17,8,13
l 9,9
b.lo .LS
A 5,14
A 6,15
A 7,16
A 8,17
.LS:
N 5,6,21,0
N 7,8,21,16
.LT:
W 24,24,1
b.ge .LR
BY
M 7,8,19,16
M 9,10,20,0
M 11,12,20,16
X 25,5,9
I 26,6,10
I 27,7,11
sbc x28,x8,x12
BZ
M 7,8,21,16
T 13,5,9
T 14,6,10
T 15,7,11
T 16,8,12
U 13,13,14
U 15,15,16
U 13,13,15
Z8 13,.Lh
BN
Z8 13,.Lh
W 23,23,1
b.le .LV
.LU:
J
bl _w23_mont_mul4_asm
BZ
M 7,8,21,16
BN
Z8 13,.Lh
W 23,23,1
b.gt .LU
.LV:
C 0,0
b .LW
.Lh:
C 0,1
.LW:
B7
ret
.macro Bb rk,rb
mul x27,x\rk,x\rb
umulh x28,x\rk,x\rb
adds x22,x22,x27
adc x23,x23,x28
.endm
Ba w23_d5_strip68_u472_asm
Z8 0,.Lka
Z8 1,.Lka
Z8 2,.Lka
Z8 3,.Lka
B6
A 19,0
A 20,1
A 21,2
A 24,3
A 25,4
C 26,0
ld64b x0,[x19]
.p2align 4
.Lk8:
ld64b x8,[x20]
E 20,20,64
A 22,0
C 23,0
Bb 1,9
Bb 2,10
Bb 3,11
Bb 4,12
Bb 5,13
Bb 6,14
Bb 7,15
A 29,8
ld64b x8,[x21]
E 21,21,64
udiv x27,x23,x29
msub x23,x27,x29,x23
B3 27,23,22,57
umulh x27,x27,x8
lsl x27,x27,#1
msub x22,x27,x29,x22
udiv x27,x22,x29
msub x22,x27,x29,x22
udiv x27,x22,x9
msub x28,x27,x9,x22
Z8 28,.Lk5
.Lk3:
udiv x27,x22,x11
msub x28,x27,x11,x22
Z8 28,.Lk6
.Lk4:
Z8 13,.Lk9
udiv x27,x22,x13
msub x28,x27,x13,x22
Z8 28,.Lk7
.Lk9:
W 24,24,1
b.ne .Lk8
A 0,26
B7
ret
.Lk5:
str x9,[x25,x26,lsl #3]
E 26,26,1
b .Lk3
.Lk6:
str x11,[x25,x26,lsl #3]
E 26,26,1
b .Lk4
.Lk7:
str x13,[x25,x26,lsl #3]
E 26,26,1
b .Lk9
.Lka:
C 0,0
ret
.macro Bt
ld64b x0,[x9]
.endm
.macro Bu
M 0,1,9,0
M 2,3,9,16
M 4,5,9,32
M 6,7,9,48
.endm
.macro Bv e2,e1,e0,br,cm,pm
lsr x3,x16,#\br
extr x3,x3,x11,#\e0
extr x3,x3,x10,#\e1
extr x3,x3,x28,#\e2
M 19,17,17,\cm
e 9,23,3
\pm
e 8,19,0
br x8
.endm
.macro Bw so,e2,e1,e0,br,cm,pm
O 2,4,\so
F 24,24,2
F 25,25,4
Bv \e2,\e1,\e0,\br,\cm,\pm
.endm
.macro Kc a,b
M 4,5,0,\a
P 4,5,\b
.endm
.macro Bx sym,e2,e1,e0,br,pm
Ba \sym
cbz x2,.L_\sym\()_r
sub sp,sp,#336
P 29,30,0
P 19,20,16
P 21,22,32
P 23,24,48
P 25,26,64
P 27,28,80
P 1,2,96
M 4,5,0,216
P 4,5,112
R 4,0,232
ldr w5,[x0,#0]
lsl x5,x5,#32
P 4,5,128
ldp w4,w5,[x0,#8]
lsl x4,x4,#32
lsl x5,x5,#32
P 4,5,144
M 4,5,0,256
P 4,5,160
M 4,5,0,240
P 4,5,176
Kc 64,192
Kc 80,208
Kc 96,224
Kc 112,240
Kc 128,256
Kc 144,272
Kc 160,288
Kc 176,304
C 21,8
R 23,0,192
M 26,27,0,200
adr x29,.L_\sym\()_m
B5 12,26,26,1
B5 13,27,27,1
M 22,30,0,16
and x20,x22,#0xffffffff00000000
b .L_\sym\()_p
.L_\sym\()_u:
O 1,2,96
W 2,2,1
b.eq .L_\sym\()_t
E 1,1,88
P 1,2,96
.L_\sym\()_p:
R 3,1,8
B4 3,0
b.lt .L_\sym\()_u
M 16,14,1,16
M 15,8,1,32
B4 15,0
b.le .L_\sym\()_u
X 16,3,16
b.lt .L_\sym\()_u
M 10,11,1,48
M 24,25,1,64
R 17,1,80
O 4,5,112
O 6,9,128
asr x0,x8,#32
a 10,4,0,10
asr x1,x10,#32
a 11,5,0,11
a 11,6,1,11
asr x2,x11,#32
O 4,5,160
O 6,7,176
madd x24,x0,x4,x24
madd x25,x0,x5,x25
madd x24,x1,x6,x24
madd x25,x1,x7,x25
madd x24,x2,x26,x24
madd x25,x2,x27,x25
O 4,5,144
B3 28,8,9,32
B3 10,10,4,32
B3 11,11,5,32
Bv \e2,\e1,\e0,\br,0,\pm
.p2align 4
.L_\sym\()_m:
X 16,16,14
b.lt .L_\sym\()_u
F 14,14,15
adds x28,x28,x28,lsl #32
b.cs .L_\sym\()_1
adds x10,x10,x10,lsl #32
b.cs .L_\sym\()_01
adds x11,x11,x11,lsl #32
b.cs .L_\sym\()_001
Bw 192,\e2,\e1,\e0,\br,0,\pm
.L_\sym\()_001:
Bw 208,\e2,\e1,\e0,\br,16,\pm
.L_\sym\()_01:
adds x11,x11,x30,lsl #32
b.cs .L_\sym\()_011
Bw 224,\e2,\e1,\e0,\br,32,\pm
.L_\sym\()_011:
Bw 240,\e2,\e1,\e0,\br,48,\pm
.L_\sym\()_1:
adds x10,x10,x22,lsl #32
b.cs .L_\sym\()_11
adds x11,x11,x20
b.cs .L_\sym\()_101
Bw 256,\e2,\e1,\e0,\br,64,\pm
.L_\sym\()_101:
Bw 272,\e2,\e1,\e0,\br,80,\pm
.L_\sym\()_11:
and x2,x30,#0xffffffff00000000
G 11,11,2
b.cs .L_\sym\()_111
Bw 288,\e2,\e1,\e0,\br,96,\pm
.L_\sym\()_111:
Bw 304,\e2,\e1,\e0,\br,112,\pm
.L_\sym\()_t:
O 27,28,80
O 25,26,64
O 23,24,48
O 21,22,32
O 19,20,16
O 29,30,0
add sp,sp,#336
.L_\sym\()_r:
ret
.endm
.macro By sfx,pm
Bx w5_dl3_666_11_\sfx,58,58,58,26,\pm
Bx w5_dl3_655_11_\sfx,58,59,59,26,\pm
Bx w5_dl3_555_11_\sfx,59,59,59,26,\pm
Bx w5_dl3_554_11_\sfx,59,59,60,26,\pm
Bx w5_dl3_544_11_\sfx,59,60,60,26,\pm
Bx w5_dl3_444_11_\sfx,60,60,60,26,\pm
Bx w5_dl3_444_10_\sfx,60,60,60,27,\pm
Bx w5_dl3_443_10_\sfx,60,60,61,27,\pm
Bx w5_dl3_433_10_\sfx,60,61,61,27,\pm
Bx w5_dl3_333_10_\sfx,61,61,61,27,\pm
Bx w5_dl3_333_9_\sfx,61,61,61,28,\pm
Bx w5_dl3_332_8_\sfx,61,61,62,29,\pm
Bx w5_dl3_322_8_\sfx,61,62,62,29,\pm
Bx w5_dl3_8k_\sfx,61,61,62,32,\pm
.endm
By ls64,Bt
By nols64,Bu
.macro Bz
st64b x0,[x17]
.endm
.macro BA
N 0,1,17,0
N 2,3,17,16
N 4,5,17,32
N 6,7,17,48
.endm
.macro BB sym,sm
Ba \sym
cbz x1,.L_\sym\()_z
stp x29,x30,[sp,#-80]!
P 19,20,16
P 21,22,32
P 25,26,48
P 27,28,64
A 25,0
A 26,1
A 27,2
A 17,3
A 28,3
.L_\sym\()_o:
M 2,19,25,8
B4 19,0
b.lt .L_\sym\()_s
M 3,20,25,24
M 8,9,25,40
B4 8,0
b.le .L_\sym\()_s
X 3,19,3
b.lt .L_\sym\()_r
M 7,4,25,56
R 12,25,80
M 5,6,25,88
M 21,22,25,104
add x0,x19,#2048,lsl #12
tst x0,#-0x4000000000
b.ne .L_\sym\()_c
.p2align 4
.L_\sym\()_m:
L 13,3,9
B2 13,13,7
e 13,27,13
Y 14,7,13
asr x0,x14,#32
F 15,4,13
cmp x0,x15,asr #32
b.gt .L_\sym\()_mn
asr x1,x15,#32
\sm
E 17,17,64
.L_\sym\()_mn:
E 2,2,1
Y 7,7,12
Y 4,4,12
F 5,5,21
F 6,6,22
X 3,3,20
F 20,20,8
b.ge .L_\sym\()_m
.L_\sym\()_s:
E 25,25,120
W 26,26,1
b.ne .L_\sym\()_o
Y 0,17,28
B2 0,0,6
O 27,28,64
O 25,26,48
O 21,22,32
O 19,20,16
ldp x29,x30,[sp],#80
ret
.L_\sym\()_c:
cmp x3,x19
csel x16,x19,x3,gt
L 13,16,9
B2 13,13,7
e 13,27,13
Y 14,7,13
asr x0,x14,#32
F 15,4,13
cmp x0,x15,asr #32
b.gt .L_\sym\()_cn
asr x1,x15,#32
A 10,3
A 3,16
\sm
A 3,10
E 17,17,64
.L_\sym\()_cn:
E 2,2,1
Y 7,7,12
Y 4,4,12
F 5,5,21
F 6,6,22
X 3,3,20
F 20,20,8
b.ge .L_\sym\()_c
b .L_\sym\()_s
.L_\sym\()_r:
B4 20,0
b.ge .L_\sym\()_s
M 7,4,25,56
R 12,25,80
M 5,6,25,88
M 21,22,25,104
.L_\sym\()_rl:
E 2,2,1
Y 7,7,12
Y 4,4,12
F 5,5,21
F 6,6,22
X 3,3,20
F 20,20,8
b.ge .L_\sym\()_c
B4 20,0
b.lt .L_\sym\()_rl
b .L_\sym\()_s
.L_\sym\()_z:
C 0,0
ret
.endm
BB w5_upper_lut14_batch_ls64,Bz
BB w5_upper_lut14_batch_nols64,BA
.macro BC o,a,b,d
\o \a,x24,\a
\o \b,x25,\b
ldadd x21,\d,[\a]
str \b,[\d]
.endm
.macro BD o
BC \o,x2,x3,x0
BC \o,x4,x5,x0
BC \o,x6,x7,x0
.endm
.macro BE p
ld64b x2,[\p]
.endm
.macro BF p
ld64b x0,[\p]
.endm
.macro BG p
ldp x2,x3,[\p,#0]
ldp x4,x5,[\p,#16]
ldp x6,x7,[\p,#32]
ldp x8,x9,[\p,#48]
.endm
.macro BH p
ldp x0,x1,[\p,#0]
ldp x2,x3,[\p,#16]
ldp x4,x5,[\p,#32]
ldp x6,x7,[\p,#48]
.endm
.macro BI o,l2,l0
\l2 x1
BD \o
\l0 x9
BC \o,x8,x0,x9
BD \o
.endm
.macro BJ o,l2
\l2 x1
BD \o
BC \o,x8,x9,x0
br x29
.endm
.macro BK o,l2,l0
\l2 x1
BD \o
\l0 x9
e 8,19,0
br x8
.endm
.macro BL s,o,m,l2,l0
Ba w5_polx_\s\()_t7e_\m
.L5_\s\()_t7e_\m:
BD \o
BJ \o,\l2
Ba w5_polx_\s\()_t10e_\m
.L5_\s\()_t10e_\m:
BD \o
BI \o,\l2,\l0
br x29
Ba w5_polx_\s\()_t14e_\m
.L5_\s\()_t14e_\m:
BD \o
BI \o,\l2,\l0
BJ \o,\l2
Ba w5_polx_\s\()_t17e_\m
.L5_\s\()_t17e_\m:
BD \o
BI \o,\l2,\l0
BI \o,\l2,\l0
br x29
Ba w5_polx_\s\()_t21e_\m
.L5_\s\()_t21e_\m:
BD \o
BI \o,\l2,\l0
BI \o,\l2,\l0
BJ \o,\l2
Ba w5_polx_\s\()_t10d_\m
.L5_\s\()_t10d_\m:
BD \o
BI \o,\l2,\l0
A 9,1
\l0 x9
e 8,19,0
br x8
Ba w5_polx_\s\()_t13d_\m
.L5_\s\()_t13d_\m:
BD \o
BI \o,\l2,\l0
BK \o,\l2,\l0
Ba w5_polx_\s\()_t20d_\m
.L5_\s\()_t20d_\m:
BD \o
BI \o,\l2,\l0
BI \o,\l2,\l0
BK \o,\l2,\l0
Ba w5_polx_\s\()_t27d_\m
.L5_\s\()_t27d_\m:
BD \o
BI \o,\l2,\l0
BI \o,\l2,\l0
BI \o,\l2,\l0
BK \o,\l2,\l0
.endm
BL p,add,ls64,BE,BF
BL n,sub,ls64,BE,BF
BL p,add,nols64,BG,BH
BL n,sub,nols64,BG,BH
Ba w5_polx_pp_get_stub_ptr
B4 0,35
b.hi .L5j_b
adr x2,.L5j
ldrsw x3,[x2,x0,lsl #2]
F 0,2,3
ret
.L5j_b:
C 0,0
ret
.p2align 2
.L5j:
.macro BM s,m
.long .L5_\s\()_t7e_\m-.L5j
.long .L5_\s\()_t10e_\m-.L5j
.long .L5_\s\()_t14e_\m-.L5j
.long .L5_\s\()_t17e_\m-.L5j
.long .L5_\s\()_t21e_\m-.L5j
.long .L5_\s\()_t10d_\m-.L5j
.long .L5_\s\()_t13d_\m-.L5j
.long .L5_\s\()_t20d_\m-.L5j
.long .L5_\s\()_t27d_\m-.L5j
.endm
BM p,ls64
BM n,ls64
BM p,nols64
BM n,nols64
.macro AE a,b,c
adcs x\a,x\b,x\c
.endm
.macro AF a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro AG a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro AH a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro AI
ldr x17,[sp,#96]
add x13,sp,#112
add x16,x17,#16
ldr x12,[x13],#8
.endm
.macro AJ
stp x20,x21,[x16,#0]
stp x22,x23,[x16,#16]
stp x24,x25,[x16,#32]
.endm
.macro AK
ldp x10,x11,[x16],#16
.endm
.macro AL
csel x16,x0,x16,lt
str x16,[x13],#8
.endm
.macro A8 a
.p2align 4
.globl \a
.globl _\a
\a:
_\a:
.endm
.macro AA a
.endm
.macro NW_L a,b,c,d,e,f,g,h
mul \f,\b,\c
smulh \g,\b,\c
mul \h,\f,\e
smulh \h,\h,\d
sub \a,\g,\h
.endm
.macro A2 a,b,c,d,e,f,g
smulh \f,\b,\d
mul \g,\b,\c
msub \a,\f,\e,\g
.endm
.macro A4
AF 8,20,0,19
AF 8,21,1,8
AF 8,22,2,8
AF 8,23,3,8
AF 8,24,4,8
AF 9,26,0,25
AF 9,27,1,9
AF 9,28,2,9
AF 9,29,3,9
AF 9,30,4,9
.endm
.macro A5
ld64b x0,[x17]
add x17,x17,#64
A4
A2 x10,x8,x5,x6,x14,x0,x1
sub x8,x9,x10
add x9,x9,x10
NW_L x8,x8,x9,x14,x15,x0,x1,x2
.endm
.macro W27_NG_ROOT0
A5
mov x16,x8
.endm
.macro A0
A5
NW_L x16,x16,x8,x14,x15,x0,x1,x2
.endm
.macro A3
ld64b x0,[x17]
add x17,x17,#64
A4
NW_L x8,x8,x8,x14,x15,x0,x1,x2
NW_L x9,x9,x9,x14,x15,x0,x1,x2
ld64b x0,[x17]
add x17,x17,#64
A2 x10,x9,x0,x1,x14,x10,x11
sub x10,x8,x10
A2 x11,x9,x2,x3,x14,x0,x1
sub x11,x8,x11
NW_L x10,x10,x11,x14,x15,x0,x1,x2
A2 x11,x9,x4,x5,x14,x0,x1
sub x11,x8,x11
A2 x0,x9,x6,x7,x14,x1,x2
sub x0,x8,x0
NW_L x11,x11,x0,x14,x15,x1,x2,x3
NW_L x10,x10,x11,x14,x15,x0,x1,x2
.endm
.macro W27_NF_ROOT0
A3
mov x16,x10
.endm
.macro A1
A3
NW_L x16,x16,x10,x14,x15,x0,x1,x2
.endm
.macro AC
stp x19,x20,[sp,#-192]!
AG 21,22,16
AG 23,24,32
AG 25,26,48
AG 27,28,64
AG 29,30,80
AG 3,4,96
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
.endm
.macro AB
ldp x29,x30,[sp,#80]
ldp x27,x28,[sp,#64]
ldp x25,x26,[sp,#48]
ldp x23,x24,[sp,#32]
ldp x21,x22,[sp,#16]
ldp x19,x20,[sp],#192
ret
.endm
.macro A6
adds x20,x20,x0
AE 21,21,1
AE 22,22,2
AE 23,23,3
AE 24,24,4
AE 25,25,5
AE 26,26,6
adc x27,x27,x7
.endm
.macro A7
adds x20,x20,x0
AE 21,21,1
AE 22,22,2
AE 23,23,3
AE 24,24,4
AE 25,25,5
adc x26,x26,x6
.endm
.macro AD a,b,c,d,e,f,g,h,i,j,k,m,n,o,p,q,r,s,t,u,v,w,x,y
subs \a,\i,\r
sbcs \b,\j,\s
sbcs \c,\k,\t
sbcs \d,\m,\u
sbcs \e,\n,\v
sbcs \f,\o,\w
sbcs \g,\p,\x
sbcs \h,\q,\y
.endm
.macro A9 a,b,c,d,e,f,g,h,i,j,k,m,n,o,p,q,r,s,t,u,v
subs \a,\h,\p
sbcs \b,\i,\q
sbcs \c,\j,\r
sbcs \d,\k,\s
sbcs \e,\m,\t
sbcs \f,\n,\u
sbcs \g,\o,\v
.endm
.macro W27_CSEL8 a
csel x20,x8,x20,\a
csel x21,x9,x21,\a
csel x22,x10,x22,\a
csel x23,x11,x23,\a
csel x24,x12,x24,\a
csel x25,x13,x25,\a
csel x26,x14,x26,\a
csel x27,x15,x27,\a
.endm
.macro W27_CSEL7 a
csel x20,x8,x20,\a
csel x21,x9,x21,\a
csel x22,x10,x22,\a
csel x23,x11,x23,\a
csel x24,x12,x24,\a
csel x25,x13,x25,\a
csel x26,x14,x26,\a
.endm
A8 w27_norm_g_split_ls64_asm
AC
mov x12,#9
.Lw27ng_p:
ldp x14,x15,[x17]
ldr x11,[x17,#16]
add x17,x17,#64
W27_NG_ROOT0
A0
A0
A0
A0
A0
NW_L x16,x16,x11,x14,x15,x0,x1,x2
add x0,x16,x14
cmp x16,#0
AL
subs x12,x12,#1
b.ne .Lw27ng_p
AI
and x8,x12,#0x7ffffff
lsr x9,x12,#27
AK
AH 8,10,8,6
ld64b x20,[x8]
AH 9,11,9,6
ld64b x0,[x9]
A6
mov x15,#8
.Lw27ng_c:
ldr x12,[x13],#8
and x8,x12,#0x7ffffff
lsr x9,x12,#27
AK
AH 8,10,8,6
ld64b x0,[x8]
A6
AH 9,11,9,6
ld64b x0,[x9]
A6
subs x15,x15,#1
b.ne .Lw27ng_c
ldp x16,x19,[x17]
umulh x8,x27,x16
AH 8,19,8,6
ld64b x0,[x8]
AD x20,x21,x22,x23,x24,x25,x26,x27,x20,x21,x22,x23,x24,x25,x26,x27,x0,x1,x2,x3,x4,x5,x6,x7
add x19,x19,#64
ld64b x0,[x19]
AD x8,x9,x10,x11,x12,x13,x14,x15,x20,x21,x22,x23,x24,x25,x26,x27,x0,x1,x2,x3,x4,x5,x6,x7
W27_CSEL8 hs
ldr x16,[sp,#104]
AJ
stp x26,x27,[x16,#48]
AB
AA w27_norm_g_split_ls64_asm
A8 w27_norm_f_ls64_asm
AC
mov x12,#7
.Lw27nf_p:
ldp x14,x15,[x17]
ldr x7,[x17,#16]
str x7,[sp,#184]
add x17,x17,#64
W27_NF_ROOT0
A1
A1
A1
A1
A1
ldr x7,[sp,#184]
NW_L x16,x16,x7,x14,x15,x0,x1,x2
add x0,x16,x14
cmp x16,#0
AL
subs x12,x12,#1
b.ne .Lw27nf_p
AI
and x8,x12,#0xfffffff
lsr x9,x12,#28
AK
AH 8,10,8,6
ld64b x20,[x8]
AH 9,11,9,6
ld64b x0,[x9]
A7
mov x15,#6
.Lw27nf_c:
ldr x12,[x13],#8
and x8,x12,#0xfffffff
lsr x9,x12,#28
AK
AH 8,10,8,6
ld64b x0,[x8]
A7
AH 9,11,9,6
ld64b x0,[x9]
A7
subs x15,x15,#1
b.ne .Lw27nf_c
ldp x16,x19,[x17]
umulh x8,x26,x16
AH 8,19,8,6
ld64b x0,[x8]
A9 x20,x21,x22,x23,x24,x25,x26,x20,x21,x22,x23,x24,x25,x26,x0,x1,x2,x3,x4,x5,x6
add x19,x19,#64
ld64b x0,[x19]
A9 x8,x9,x10,x11,x12,x13,x14,x20,x21,x22,x23,x24,x25,x26,x0,x1,x2,x3,x4,x5,x6
W27_CSEL7 hs
ldr x16,[sp,#104]
AJ
str x26,[x16,#48]
AB
AA w27_norm_f_ls64_asm
