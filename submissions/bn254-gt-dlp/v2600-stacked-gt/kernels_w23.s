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
R 0,19,0
bl _w23_mont_inv64_asm
A 22,0
BY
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
R 0,19,0
bl _w23_mont_inv64_asm
A 22,0
BY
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
.macro Bc p
ld64b x0,[\p]
z 0,0,1
z 2,2,3
z 4,4,5
z 6,6,7
z 0,0,2
z 4,4,6
z 0,0,4
z 16,16,0
.endm
Ba w23_scanzero_fast_ls64_asm
Z8 0,.Ll
Z8 1,.Ll
B6
A 19,0
A 28,1
A 29,2
sub x30,x3,x0
C 17,0
C 20,0
C 21,0
C 22,0
C 23,0
C 24,0
C 25,0
C 26,0
C 27,0
W 28,28,8
b.lo .LZ
A 8,19
E 9,8,64
E 10,9,64
E 11,10,64
E 12,11,64
E 13,12,64
E 14,13,64
E 15,14,64
.p2align 4
.LX:
ld64b x0,[x8]
BT
.irp p,x9,x10,x11,x12,x13,x14,x15
Bc \p
.endr
tst x16,#0x8080808080808080
b.ne .L03
.LY:
.irp p,x8,x9,x10,x11,x12,x13,x14,x15
st64b x20,[\p]
.endr
.irp p,x8,x9,x10,x11,x12,x13,x14,x15
add \p,\p,#512
.endr
W 28,28,8
b.hs .LX
A 19,8
.LZ:
adds x28,x28,#8
b.eq .L02
.L00:
ld64b x0,[x19]
BT
tst x16,#0x8080808080808080
b.ne .L06
.L01:
st64b x20,[x19]
E 19,19,64
W 28,28,1
b.ne .L00
.L02:
A 0,17
B7
ret
.L03:
u 0,8,30
A 1,8
C 2,512
.L04:
ldrb w3,[x1],#1
tbz w3,#7,.L05
J4
.L05:
E 0,0,1
W 2,2,1
b.ne .L04
b .LY
.L06:
u 0,19,30
A 1,19
C 2,64
.L07:
ldrb w3,[x1],#1
tbz w3,#7,.L08
J4
.L08:
E 0,0,1
W 2,2,1
b.ne .L07
b .L01
.Ll:
C 0,0
ret
.macro Bd
ld64b x0,[x9]
st64b x0,[x10]
stp x1,x0,[x12,#-16]!
stp x3,x2,[x12,#-16]!
stp x5,x4,[x12,#-16]!
stp x7,x6,[x12,#-16]!
add x9,x9,#64
add x10,x10,#64
.endm
Ba w23_b15_snap_pack8_ls64_asm
Z8 0,.L3
Z8 1,.L3
Z8 2,.L3
A 10,0
A 9,1
Z 12,0,2,4
A 11,2
W 11,11,64
b.lo .L0a
.p2align 4
.L09:
.rept 8
Bd
.endr
W 11,11,64
b.hs .L09
.L0a:
adds x11,x11,#64
b.eq .L3
W 11,11,8
b.lo .L0c
.L0b:
Bd
W 11,11,8
b.hs .L0b
.L0c:
adds x11,x11,#8
b.eq .L3
.L0d:
ldr x0,[x9],#8
str x0,[x10],#8
str x0,[x12,#-8]!
W 11,11,1
b.ne .L0d
.L3:
ret
.macro Be dst,src,stp,pp
adds \dst,\src,\stp
b.mi 1f
sub \dst,\dst,\pp
1:
.endm
.L14:
J1
.L0e:
Z8 14,.Lm
tst x15,#63
b.eq .L0f
J2
BO
b.ne .L0e
br x12
.L0f:
W 14,14,8
b.lo .L0h
.L0g:
ld64b x0,[x15]
E 15,15,64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
staddb w25,[\r]
.endr
W 14,14,8
b.hs .L0g
.L0h:
adds x14,x14,#8
b.eq .Lm
.L0i:
J2
BO
b.ne .L0i
.Lm:
br x12
.L15:
J1
.L0j:
Z8 14,.Ln
tst x15,#63
b.eq .L0k
J2
u 0,0,13
BO
b.ne .L0j
br x12
.L0k:
W 14,14,8
b.lo .L0m
.L0l:
ld64b x0,[x15]
E 15,15,64
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
add \r,\r,x13
staddb w25,[\r]
.endr
W 14,14,8
b.hs .L0l
.L0m:
adds x14,x14,#8
b.eq .Ln
.L0n:
J2
u 0,0,13
BO
b.ne .L0n
.Ln:
br x12
.macro Bf
Be x27,x19,x20,x21
Be x28,x27,x20,x21
Be x29,x28,x20,x21
Zb 0,22,19
Zb 2,22,27
Zb 4,22,28
Zb 6,22,29
z 1,0,2
z 5,4,6
z 1,1,5
cbz x1,9f
adr x12,9f
b .L12
9:
Be x19,x29,x20,x21
.endm
Ba w24_b15_unfold_z12_1span_pack8_asm
Z8 3,.L4
Z8 2,.L4
tbz x2,#0,.L4
cmp x0,x2
b.hs .L4
cmp x1,x2
b.hs .L4
B6
sub x19,x0,x2
A 20,1
A 21,2
Z 22,4,2,3
A 23,5
A 24,3
mov w25,w6
B2 26,24,5
Z8 26,.L0p
.p2align 4
.L0o:
.rept 8
Bf
.endr
W 26,26,1
b.ne .L0o
.L0p:
ands x24,x24,#31
b.eq .L0r
.L0q:
Z4 0,22,19
Z8 0,.Lo
adr x12,.Lo
b .L14
.Lo:
Be x19,x19,x20,x21
W 24,24,1
b.ne .L0q
.L0r:
u 0,19,21
B7
.L4:
ret
.macro Bg off
ldr x0,[sp,#\off]
cbz x0,1f
adr x12,1f
b .L14
1:
.endm
.macro Bh off,sh
ldr x0,[sp,#\off]
cbz x0,1f
mov x13,x\sh
adr x12,1f
b .L15
1:
.endm
.L12:
stp x2,x4,[sp,#-32]!
P 6,12,16
cbz x0,1f
adr x12,1f
b .L14
1:
Bg 0
Bg 8
B0 0,16
B0 12,24
add sp,sp,#32
cbz x0,4f
b .L14
4:
br x12
.macro Bi
Be x8,x19,x20,x21
Be x9,x8,x20,x21
Be x10,x9,x20,x21
Zb 0,22,19
Zb 1,24,19
Zb 2,22,8
Zb 3,24,8
Zb 4,22,9
Zb 5,24,9
Zb 6,22,10
Zb 7,24,10
z 11,0,1
z 13,2,3
z 14,4,5
z 15,6,7
z 11,11,13
z 14,14,15
z 11,11,14
cbz x11,9f
adr x12,9f
b .L13
9:
Be x19,x10,x20,x21
.endm
Ba w24_b15_unfold_z12_2span_pack8_asm
Z8 3,.L5
Z8 2,.L5
tbz x2,#0,.L5
cmp x0,x2
b.hs .L5
cmp x1,x2
b.hs .L5
B6
sub x19,x0,x2
A 20,1
A 21,2
M 22,24,4,0
Z 22,22,2,3
Z 24,24,2,3
A 23,5
A 26,3
mov w25,w6
B2 27,26,5
Z8 27,.L0t
.p2align 4
.L0s:
.rept 8
Bi
.endr
W 27,27,1
b.ne .L0s
.L0t:
ands x26,x26,#31
b.eq .L0v
.L0u:
Z4 0,22,19
Z8 0,.Lp
adr x12,.Lp
b .L14
.Lp:
Z4 0,24,19
Z8 0,.Lq
adr x12,.Lq
b .L14
.Lq:
Be x19,x19,x20,x21
W 26,26,1
b.ne .L0u
.L0v:
u 0,19,21
B7
.L5:
ret
.L13:
.macro D
stp x1,x2,[sp,#-64]!
P 3,4,16
P 5,6,32
P 7,12,48
cbz x0,1f
adr x12,1f
.endm
D
b .L14
1:
.irp off,0,8,16,24,32,40
ldr x0,[sp,#\off]
cbz x0,2f
adr x12,2f
b .L14
2:
.endr
.macro V
B0 0,48
B0 12,56
add sp,sp,#64
.endm
V
cbz x0,3f
b .L14
3:
br x12
.macro Bj
Be x8,x19,x22,x29
Be x9,x20,x22,x29
Be x10,x21,x22,x29
Zb 0,24,19
Zb 1,24,20
Zb 2,24,21
Zb 3,24,8
Zb 4,24,9
Zb 5,24,10
z 6,0,1
z 7,2,3
z 11,4,5
z 6,6,7
z 6,6,11
cbz x6,9f
adr x12,9f
b .L16
9:
Be x19,x8,x22,x29
Be x20,x9,x22,x29
Be x21,x10,x22,x29
.endm
Ba w24_b15_unfold_z3_all1_pack8_asm
Z8 3,.L6
Z8 2,.L6
tbz x2,#0,.L6
cmp x1,x2
b.hs .L6
M 9,11,0,0
R 14,0,16
cmp x9,x2
ccmp x11,x2,#0,lo
ccmp x14,x2,#0,lo
b.hs .L6
B8
B1 0,96
sub x19,x9,x2
sub x20,x11,x2
sub x21,x14,x2
A 22,1
A 29,2
Z 24,4,2,3
A 23,5
M 26,27,6,0
A 28,3
mov w25,w7
J0
b.lo .L0x
.p2align 4
.L0w:
.rept 16
Bj
.endr
J0
b.hs .L0w
.L0x:
adds x28,x28,#32
b.eq .L0z
.L0y:
Z4 0,24,19
cbz x0,1f
adr x12,1f
b .L14
1:
Z4 0,24,20
cbz x0,2f
A 13,26
adr x12,2f
b .L15
2:
Z4 0,24,21
cbz x0,3f
J6
adr x12,3f
b .L15
3:
.macro H
Be x19,x19,x22,x29
Be x20,x20,x22,x29
Be x21,x21,x22,x29
W 28,28,1
.endm
H
b.ne .L0y
.L0z:
B0 0,96
u 19,19,29
u 20,20,29
u 21,21,29
stp x19,x20,[x0,#0]
str x21,[x0,#16]
B9
.L6:
ret
.L16:
stp x1,x2,[sp,#-48]!
P 3,4,16
P 5,12,32
cbz x0,1f
adr x12,1f
b .L14
1:
Bh 0,26
Bh 8,27
Bg 16
Bh 24,26
B0 0,32
B0 12,40
add sp,sp,#48
cbz x0,6f
J6
b .L15
6:
br x12
.macro Bk a0,a1,a2,a3,c0,c1,c2,c3,hl
Be x8,x19,x22,x29
Be x9,x20,x22,x29
Be x10,x21,x22,x29
ldr x0,[x16,\a0,lsl #3]
ldr x1,[x17,\a1,lsl #3]
ldr x2,[x24,\a2,lsl #3]
ldr x3,[x30,\a3,lsl #3]
ldr x4,[x16,\c0,lsl #3]
ldr x5,[x17,\c1,lsl #3]
ldr x6,[x24,\c2,lsl #3]
ldr x7,[x30,\c3,lsl #3]
z 11,0,1
z 13,2,3
z 14,4,5
z 15,6,7
z 11,11,13
z 14,14,15
z 11,11,14
cbz x11,9f
adr x12,9f
b \hl
9:
Be x19,x8,x22,x29
Be x20,x9,x22,x29
Be x21,x10,x22,x29
.endm
.macro Bl lr0
cbz x3,\lr0
cbz x2,\lr0
tbz x2,#0,\lr0
cmp x1,x2
b.hs \lr0
ldp x9,x11,[x0,#0]
ldr x14,[x0,#16]
cmp x9,x2
ccmp x11,x2,#0,lo
ccmp x14,x2,#0,lo
b.hs \lr0
B8
B1 0,96
sub x19,x9,x2
sub x20,x11,x2
sub x21,x14,x2
mov x22,x1
mov x29,x2
ldp x16,x17,[x4,#0]
ldp x24,x30,[x4,#16]
B5 16,16,2,3
B5 17,17,2,3
B5 24,24,2,3
B5 30,30,2,3
mov x23,x5
ldp x26,x27,[x6,#0]
mov x28,x3
mov w25,w7
.endm
.macro Bm ldn,lr0
\ldn:
B0 0,96
u 19,19,29
u 20,20,29
u 21,21,29
stp x19,x20,[x0,#0]
str x21,[x0,#16]
B9
\lr0:
ret
.endm
Ba w24_b15_unfold_z3_r0_2s_pack8_asm
Bl .Lk7d
J0
b.lo .L0B
.p2align 4
.L0A:
.rept 16
Bk x19,x19,x20,x21,x8,x8,x9,x10,.L0D
.endr
J0
b.hs .L0A
.L0B:
adds x28,x28,#32
b.eq .Lk79
.L0C:
Z4 0,16,19
cbz x0,1f
adr x12,1f
b .L14
1:
Z4 0,17,19
cbz x0,2f
adr x12,2f
b .L14
2:
Z4 0,24,20
cbz x0,3f
A 13,26
adr x12,3f
b .L15
3:
Z4 0,30,21
cbz x0,4f
J6
adr x12,4f
b .L15
4:
H
b.ne .L0C
Bm .Lk79,.Lk7d
.L0D:
D
b .L14
1:
Bg 0
Bh 8,26
Bh 16,27
Bg 24
Bg 32
Bh 40,26
V
cbz x0,8f
J6
b .L15
8:
br x12
Ba w24_b15_unfold_z3_r2_2s_pack8_asm
Bl .Lk83
J0
b.lo .L0F
.p2align 4
.L0E:
.rept 16
Bk x19,x20,x21,x21,x8,x9,x10,x10,.L0H
.endr
J0
b.hs .L0E
.L0F:
adds x28,x28,#32
b.eq .Lk7f
.L0G:
Z4 0,16,19
cbz x0,1f
adr x12,1f
b .L14
1:
Z4 0,17,20
cbz x0,2f
A 13,26
adr x12,2f
b .L15
2:
Z4 0,24,21
cbz x0,3f
J6
adr x12,3f
b .L15
3:
Z4 0,30,21
cbz x0,4f
J6
adr x12,4f
b .L15
4:
H
b.ne .L0G
Bm .Lk7f,.Lk83
.L0H:
D
b .L14
1:
Bh 0,26
Bh 8,27
Bh 16,27
Bg 24
Bh 32,26
Bh 40,27
V
cbz x0,8f
J6
b .L15
8:
br x12
//W25_START
.macro Bn p
ld64b x8,[\p]
G 0,0,8
B 1,1,9
B 2,2,10
B 3,3,11
B 4,4,12
B 5,5,13
B 6,6,14
B 7,7,15
add \p,\p,#64
ld64b x8,[\p]
B 19,19,8
B 20,20,9
B 21,21,10
B 22,22,11
B 23,23,12
adc x24,x24,x13
.endm
.macro Bo i,h
R 14,28,\i
R 15,29,\i
L 12,14,15
F 26,26,12
ubfx x15,x14,#0,#50
lsr \h,x14,#50
R 16,30,\i
B5 16,16,15,7
Bn x16
.endm
.macro Bp i,h,s
R 14,28,\i
R 15,29,\i
L 12,14,15
F 26,26,12
ubfx x15,x14,#0,#50
B2 14,14,50
orr \h,\h,x14,lsl #\s
R 16,30,\i
B5 16,16,15,7
Bn x16
.endm
Ba w24_crt14_priv50x10_u384_ls64_asm
cbz x1,.L11
sub sp,sp,#128
BQ
B1 1,96
A 27,0
A 28,2
A 29,3
A 30,4
mov x0,xzr
mov x1,xzr
mov x2,xzr
mov x3,xzr
mov x4,xzr
mov x5,xzr
mov x6,xzr
mov x7,xzr
.p2align 4
.Lw24c_w:
mov x19,xzr
mov x20,xzr
mov x21,xzr
mov x22,xzr
mov x23,xzr
mov x24,xzr
C 26,32
Bo 0,x25
Bp 8,x25,10
Bp 16,x25,20
Bp 24,x25,30
Bp 32,x25,40
R 16,30,112
J3
Bo 40,x25
Bp 48,x25,10
Bp 56,x25,20
Bp 64,x25,30
Bp 72,x25,40
R 16,30,120
J3
Bo 80,x25
Bp 88,x25,10
Bp 96,x25,20
Bp 104,x25,30
R 16,30,128
J3
E 28,28,112
B2 26,26,56
E 16,29,128
B5 16,16,26,7
ld64b x8,[x16]
X 0,0,8
I 1,1,9
I 2,2,10
I 3,3,11
I 4,4,12
I 5,5,13
I 6,6,14
I 7,7,15
E 16,16,64
ld64b x8,[x16]
I 19,19,8
I 20,20,9
I 21,21,10
I 22,22,11
I 23,23,12
sbc x24,x24,x13
stp x0,x1,[x27],#16
stp x2,x3,[x27],#16
stp x4,x5,[x27],#16
A 0,6
A 1,7
A 2,19
A 3,20
A 4,21
A 5,22
A 6,23
A 7,24
c 16,96
W 16,16,1
B1 16,96
b.ne .Lw24c_w
N 0,1,27,0
N 2,3,27,16
N 4,5,27,32
N 6,7,27,48
BR
add sp,sp,#128
.L11:
ret
.macro Bq o,r
R 16,29,\o
add x16,x16,\r,lsl #6
ld64b x8,[x16]
F 0,0,8
F 1,1,9
F 2,2,10
F 3,3,11
F 4,4,12
F 5,5,13
F 6,6,14
.endm
.macro Br r,o
M 8,9,30,\o
umulh x16,\r,x9
msub \r,x16,x8,\r
.endm
.macro Bs a0,a1,a2,a3,a4,a5,a6,p0,p1,p2,p3,p4,p5,p6,k0,k1,k2,k3
A 0,26
A 1,26
A 2,26
A 3,26
A 4,26
A 5,26
A 6,26
Bq \a0,x19
Bq \a1,x20
Bq \a2,x21
Bq \a3,x22
Bq \a4,x23
Bq \a5,x24
Bq \a6,x25
Br x0,\p0
Br x1,\p1
Br x2,\p2
Br x3,\p3
Br x4,\p4
Br x5,\p5
Br x6,\p6
N 0,1,27,\k0
N 2,3,27,\k1
N 4,5,27,\k2
str x6,[x27,#\k3]
.endm
Ba w24_pack14_priv47_u384_ls64_asm
cbz x2,.L10
sub sp,sp,#112
BQ
B1 2,96
A 27,0
A 28,1
A 29,3
A 30,4
.p2align 4
.Lw24p_w:
M 0,1,28,0
M 2,3,28,16
M 4,5,28,32
E 28,28,48
ubfx x26,x0,#0,#55
B3 19,1,0,55
and x19,x19,#0x7fffffffffff
B3 20,2,1,38
and x20,x20,#0x7fffffffffff
B3 21,3,2,21
and x21,x21,#0x7fffffffffff
ubfx x22,x3,#4,#47
B3 23,4,3,51
and x23,x23,#0x7fffffffffff
B3 24,5,4,34
and x24,x24,#0x7fffffffffff
B2 25,5,17
Bs 0,8,16,24,32,40,48,0,16,32,48,64,80,96,0,16,32,48
Bs 56,64,72,80,88,96,104,112,128,144,160,176,192,208,56,72,88,104
E 27,27,112
c 16,96
W 16,16,1
B1 16,96
b.ne .Lw24p_w
BR
add sp,sp,#112
.L10:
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
