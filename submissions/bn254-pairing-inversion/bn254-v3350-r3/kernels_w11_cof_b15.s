.arch armv8.7-a+ls64
.text
.macro P a
b.lo \a
.endm
.macro J a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro J0 a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro JK a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro JL a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro n a,b
staddb w\a,[x\b]
.endm
.macro A a,b,c
smulh x\a,x\b,x\c
.endm
.macro C a,b,c
mul x\a,x\b,x\c
.endm
.macro d a,b,p
ldp x\a,x\b,[x\p],#16
.endm
.macro y a,b,c
add x\a,x\b,x\c
.endm
.macro Jg a,b,i
add x\a,x\b,#\i
.endm
.macro JY a,b,i
sub x\a,x\b,#\i
.endm
.macro JB a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro J4 a,l
cbz x\a,\l
.endm
.macro e a,p,i
ldr x\a,[x\p,x\i,lsl #3]
.endm
.macro f a,b,i
adds x\a,x\b,#\i
.endm
.macro k a,p,i
add x\a,x\p,x\i,lsl #3
.endm
.macro JD a,p
ldr x\a,[x\p],#8
.endm
.macro Yb a,b
mov x\a,x\b
.endm
.macro Yc a,b,c
subs x\a,x\b,x\c
.endm
.macro Yd a,b,p,o
J0 \a,\b,\p,\o
.endm
.macro Ye a,b,o
JK \a,\b,\o
.endm
.macro Yf a,b,o
JL \a,\b,\o
.endm
.macro T a,b,i
subs x\a,x\b,#\i
.endm
.macro a a,o
ldr x\a,[sp,#\o]
.endm
.macro JJ a,e,f,g,i
A \a,\e,\f
mul x\e,x\e,x\g
J \e,\a,\i,\e
.endm
.macro O a,e,f
sub x\a,x\a,x\e
add x\e,x\a,x\e,lsl #\f
.endm
.macro j a,e,f,g,i,k
ldr x\a,[x\e,x\f,lsl #\g]
ldr x\i,[x\k,x\f,lsl #\g]
.endm
.macro t a,e,f
JK \a,\e,\f
.endm
.macro z a,e
mov x\a,x\e
.endm
.macro s a,e,f
JL \a,\e,\f
.endm
.macro JM
C 14,26,14
C 15,27,15
J 0,0,19,8
J 1,1,19,9
J 2,2,19,10
J 3,3,19,11
J 4,4,19,12
J 5,5,19,13
J 6,6,19,14
J 7,7,19,15
.endm
.macro Jh a,e
adcs x\a,x\a,x\e
.endm
.macro J5 a,e,f,g
J0 \a,\e,\f,\g
.endm
.macro J8
ld64b x0,[x17]
A 0,20,0
A 1,21,1
A 2,22,2
A 3,23,3
A 4,24,4
A 5,25,5
A 6,26,6
A 7,27,7
ld64b x8,[x16]
.endm
.macro Ji
C 9,21,9
C 10,22,10
C 11,23,11
C 12,24,12
C 13,25,13
JM
st64b x0,[x28]
y 28,28,29
Jg 16,16,64
Jg 17,17,64
.endm
.macro JE
O 0,8,1
O 1,9,1
O 2,10,1
O 3,11,1
O 4,12,1
O 5,13,1
O 6,14,1
O 7,15,1
.endm
.macro JH a,e,f,g,i,j
JJ \a,\e,\f,\g,\i
JJ \a,\j,\f,\g,\i
.endm
.macro u a,e
add x\a,x\a,#\e
.endm
.macro JC a,e
subs x\a,x\a,#\e
.endm
.macro q a,e,f,g,i
J0 \a,\e,\a,\f
J0 \g,\i,\g,\f
.endm
.macro G a,e
add x\a,x\a,x\e
.endm
.macro L a,e
ld64b x\a,[x\e]
.endm
.macro v a,e
st64b x\a,[x\e]
.endm
.macro o a,e,f,g
add x\a,x\e,x\f,lsl #\g
.endm
.macro I a,e,f
add x\a,x\e,x\f
.endm
.macro JZ a,e,f
stp x\a,x\e,[sp,#\f]!
.endm
.macro Jj
J8
C 8,20,8
Ji
L 20,30
J8
C 8,20,8
Ji
JY 30,30,64
L 20,30
u 30,64
.endm
.macro H a,e
cmp x\a,x\e
.endm
.macro JN
sbcs x6,x6,x13
sbcs x7,x7,x14
stp x6,x7,[x8],#16
.endm
.macro m a,e
cbz x\a,\e
.endm
.macro Y a
sub x\a,x\a,#1
.endm
.macro l a,e,f
ldr x\a,[x\e],#\f
.endm
.macro r a,e
mov x\a,#\e
.endm
.macro N a,e
JC \a,1
b.ne \e
.endm
.macro w a,e,f
ldp x\a,x\e,[x\f]
.endm
.macro J_ a
add sp,sp,#\a
.endm
.macro x a,e,f
sub x\a,x\e,x\f
.endm
.macro JO
H 4,3
b.hs .L0
JB 6,0,4
adds x6,x6,#1
str x6,[x0,x4,lsl #3]
u 4,1
.endm
.macro Z a,e,f,g
ldp x\a,x\e,[x\f],#\g
.endm
.macro h a,e
cmp x\a,#\e
.endm
.macro Jo
JB 6,0,4
JC 6,1
str x6,[x0,x4,lsl #3]
u 4,1
.endm
.macro Jp
w 6,7,8
Z 13,14,12,16
Jh 6,13
Jh 7,14
stp x6,x7,[x8],#16
.endm
.macro c a
b.hs \a
.endm
.macro i a
b.lo \a
.endm
.macro U a,e
cbnz x\a,\e
.endm
.macro D a,e,f,g
z \a,\e
z \f,\g
.endm
.macro Q a,e
add x\a,x\e,x\a
.endm
.macro g a
b.ne \a
.endm
.macro Y0 a,e
orr x\a,x\a,x\e
.endm
.macro Jq
sbcs x6,x6,x13
str x6,[x8],#8
Y 5
.endm
.macro M
ret
.endm
.macro J6 a,e,f
lsr x\a,x\e,#\f
.endm
.macro R a,e,f,g,i,j,k,m
JH \a,\e,\f,\g,\i,\j
JH \a,\k,\f,\g,\i,\m
.endm
.macro Js
Z 6,7,9,16
stp x6,x7,[x8],#16
.endm
.macro Y1 a
sub sp,sp,#\a
.endm
.macro Jt
Z 6,7,9,16
Z 13,14,10,16
JN
.endm
.macro V a,e
mul x\a,x\e,x\a
.endm
.macro JI a,e
ldr x\a,[x\e]
.endm
.macro Ju
w 6,7,8
Z 13,14,9,16
JN
.endm
.macro J9
D 8,0,5,3
.endm
.align 4
.globl _w11_4step_tr8x8_fast_ls64_asm
_w11_4step_tr8x8_fast_ls64_asm:
Y1 288
s 29,30,192
s 19,20,208
s 21,22,224
s 23,24,240
s 25,26,256
s 27,28,272
D 19,4,28,0
D 29,3,16,5
D 17,6,20,1
I 21,20,2
I 22,21,2
I 23,22,2
I 24,23,2
I 25,24,2
I 26,25,2
I 27,26,2
add x30,sp,#63
and x30,x30,#-64
v 20,30
u 30,64
q 20,0,0,21,1
q 22,2,0,23,3
q 24,4,0,25,5
q 26,6,0,27,7
v 0,30
Jj
q 20,0,16,21,1
q 22,2,16,23,3
q 24,4,16,25,5
q 26,6,16,27,7
v 0,30
Jj
q 20,0,32,21,1
q 22,2,32,23,3
q 24,4,32,25,5
q 26,6,32,27,7
v 0,30
Jj
q 20,0,48,21,1
q 22,2,48,23,3
q 24,4,48,25,5
q 26,6,48,27,7
v 0,30
J8
V 8,20
Ji
L 20,30
J8
V 8,20
V 9,21
V 10,22
V 11,23
V 12,24
V 13,25
JM
v 0,28
t 27,28,272
t 25,26,256
t 23,24,240
t 21,22,224
t 19,20,208
t 29,30,192
J_ 288
M
.p2align 4
.globl _w15_r3_dit_x8_ls64_asm
_w15_r3_dit_x8_ls64_asm:
m 1,.Lc
JZ 29,30,-96
s 19,20,16
s 21,22,32
s 23,24,48
s 25,26,64
s 27,28,80
D 19,3,20,0
I 21,20,2
I 22,21,2
J5 27,28,4,0
J5 29,30,4,16
J5 23,24,4,32
J5 25,26,4,48
z 17,1
.p2align 4
.Ld:
L 0,21
R 16,0,28,27,19,1,2,3
R 16,4,28,27,19,5,6,7
L 8,22
R 16,8,30,29,19,9,10,11
R 16,12,30,29,19,13,14,15
JE
R 16,0,24,23,19,1,2,3
R 16,4,24,23,19,5,6,7
v 0,22
v 8,21
L 0,20
Q 8,0
Q 9,1
Q 10,2
Q 11,3
Q 12,4
Q 13,5
Q 14,6
Q 15,7
v 8,20
L 8,21
R 16,8,26,25,19,9,10,11
R 16,12,26,25,19,13,14,15
G 0,8
G 1,9
G 2,10
G 3,11
G 4,12
G 5,13
G 6,14
G 7,15
L 8,22
JE
v 8,21
v 0,22
u 20,64
u 21,64
u 22,64
N 17,.Ld
t 27,28,80
t 25,26,64
t 23,24,48
t 21,22,32
t 19,20,16
ldp x29,x30,[sp],#96
.Lc:
M
.p2align 4
.globl w14_wrap_fold_eac_asm
w14_wrap_fold_eac_asm:
m 0,.La
m 1,.La
m 3,.La
H 2,3
i .La
D 8,0,9,1
J6 5,3,2
m 5,.Le
.Lg:
Js
Js
N 5,.Lg
.Le:
and x5,x3,#3
m 5,.Lm
.Lo:
l 6,9,8
str x6,[x8],#8
N 5,.Lo
.Lm:
z 10,3
.Lv:
H 10,2
c .Lw
x 11,2,10
H 11,3
csel x11,x3,x11,hi
o 12,1,10,3
z 8,0
r 4,0
J6 5,11,2
adds xzr,xzr,xzr
m 5,.Lz
.LB:
Jp
Jp
u 4,4
Y 5
U 5,.LB
.Lz:
and x5,x11,#3
m 5,.LC
.LD:
JI 6,8
l 13,12,8
Jh 6,13
str x6,[x8],#8
u 4,1
Y 5
U 5,.LD
.LC:
b.cc .Lt
.LF:
JO
b.cs .LF
b .Lt
.L0:
r 4,0
.LM:
JO
b.cs .LM
.Lt:
G 10,11
b .Lv
.Lw:
J9
r 6,-1
.LP:
l 7,8,8
and x6,x6,x7
N 5,.LP
cmn x6,#1
g .LQ
J9
.LS:
str xzr,[x8],#8
N 5,.LS
.LQ:
r 0,0
M
.La:
r 0,-1
M
.p2align 4
.globl w14_wrap_sub_eac_asm
w14_wrap_sub_eac_asm:
m 0,.Lb
m 1,.Lb
m 2,.Lb
m 3,.Lb
D 8,0,9,1
z 10,2
J6 5,3,2
cmp xzr,xzr
m 5,.LU
.LW:
Jt
Jt
Y 5
U 5,.LW
.LU:
and x5,x3,#3
m 5,.LX
.LZ:
l 6,9,8
l 13,10,8
Jq
U 5,.LZ
.LX:
b.cs .Lu
r 4,0
.L17:
H 4,3
c .Lu
Jo
b.cc .L17
.Lu:
J9
r 6,-1
.L18:
l 7,8,8
and x6,x6,x7
N 5,.L18
cmn x6,#1
g .L19
J9
.L1d:
str xzr,[x8],#8
N 5,.L1d
.L19:
r 0,0
M
.Lb:
r 0,-1
M
.p2align 4
.globl w14_cond_sub_mod_asm
w14_cond_sub_mod_asm:
m 0,.L3
m 1,.L3
m 3,.L3
H 2,3
i .L3
D 8,1,5,3
r 6,0
.L0g:
l 7,8,8
Y0 6,7
N 5,.L0g
m 6,.L3
r 15,0
.L1B:
z 4,3
.L0K:
H 4,2
c .L0h
e 6,0,4
U 6,.Lf
u 4,1
b .L0K
.L0h:
z 4,3
.L0I:
m 4,.Lf
Y 4
j 6,0,4,3,7,1
H 6,7
b.hi .Lf
i .L0J
b .L0I
.Lf:
h 15,3
c .L3
D 8,0,9,1
J6 5,3,2
cmp xzr,xzr
m 5,.L1D
.L1E:
Ju
Ju
Y 5
U 5,.L1E
.L1D:
and x5,x3,#3
m 5,.L1F
.L1C:
JI 6,8
l 13,9,8
Jq
U 5,.L1C
.L1F:
b.cs .Lq
z 4,3
.L1G:
H 4,2
c .Lq
Jo
b.cc .L1G
.Lq:
u 15,1
b .L1B
.L0J:
z 0,15
M
.L3:
r 0,-1
M
.macro Jb a,b,c,d,e,f,g
msub x\a,x\b,x\c,x\a;smulh x\b,x\d,x\e;madd x\f,x\d,x\g,x\f;msub x\f,x\b,x\c,x\f
.endm
.macro Jc a,b,c,d,e,f
msub x\a,x\b,x\c,x\a;smulh x\b,x\d,x\e;mul x\d,x\d,x\f;msub x\d,x\b,x\c,x\d
.endm
.macro Jd a,b,c,d,e,f
msub x\a,x\b,x\c,x\a;umulh x\b,x\d,x\e;mul x\d,x\d,x\f;msub x\d,x\b,x\c,x\d
.endm
.macro Jm a,b,c,d,e,f,g,h
mov x\a,x\b;mov x\c,x\d;mov x\e,x\f;mov x\g,x\h
.endm
.macro Je a,b,c,d,e,f,g
msub x\a,x\b,x\c,x\a;smulh x\b,x\d,x\e;mul x\f,x\d,x\g;msub x\f,x\b,x\c,x\f
.endm
.macro Jw a,b,c,d,e,f
stp x\a,x\b,[sp,#\c];stp x\d,x\e,[sp,#\f]
.endm
.macro Jx a,b,c,d,e,f
ldp x\a,x\b,[sp,#\c];ldp x\d,x\e,[sp,#\f]
.endm
.macro JR a,b,c,d,e,f,g
ldp x\a,x\b,[x\c,#\d];ldp x\e,x\f,[x\c,#\g]
.endm
.macro Jy a,b,c
stp x\a,x\b,[sp,#\c]!;Jw 19,20,16,21,22,32
.endm
.macro JS a,b,c
Jx 23,24,48,21,22,32;ldp x\a,x\b,[sp,#\c]
.endm
.macro Yh a,b,c,d,e
umulh x\a,x\b,x\c;umulh x\d,x\b,x\e
.endm
.macro JT a,b,c,d
mov x\a,x\b;mov x\c,x\d
.endm
.macro JU a,b,c
JS 19,20,16;ldp x\a,x\b,[sp],#\c
.endm
.macro Jz a,b,c
Jw 23,24,48,25,26,64;stp x\a,x\b,[sp,#\c]
.endm
.macro J1 a,b,c,d
smulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro J2 a,b,c,d
umulh x\a,x\b,x\c;mul x\b,x\b,x\d
.endm
.macro Jn a,b
ldr x\a,[sp,#\b]
.endm
.macro W a,b,c
subs x\a,x\b,#\c
.endm
.macro JV a,b,c,d
J0 \a,\b,\c,\d
.endm
.macro Jf a,b,c
mul x\a,x\b,x\c
.endm
.macro X a,b,c
add x\a,x\b,#\c
.endm
.macro JW a,b
str x\a,[sp,#\b]
.endm
.macro J3 U0,U1
ld64b x\U0,[x\U1]
.endm
.macro JA a,b,c
orr x\a,x\b,x\c
.endm
.macro JX a,b,c
lsr x\a,x\b,#\c
.endm
.macro S a,b,c
A \a,\b,\c
.endm
.macro Yg a,c,e,f=x11
sub x10,x10,\a
ldp x12,x13,[\c,#\e]
J1 14,10,13,12
msub x10,x14,\f,x10
.endm
.macro p a,c,e,f,g=x11
add x10,x10,\g,lsl #1
sub x10,x10,\a
ldp x12,x13,[\e,#\f]
J2 14,10,13,12
msub x10,x14,\g,x10
subs x14,x10,\g
csel \c,x14,x10,hs
.endm
.macro Jr a,c
ld64b x8,[\c]
add \c,\c,#64
S 16,0,9
Jf 8,0,8
Je 8,16,19,1,11,9,10
S 16,2,13
Jf 10,2,12
Je 10,16,19,3,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
ld64b x8,[\c]
add \c,\c,#64
S 16,4,9
Jf 8,4,8
Je 8,16,19,5,11,9,10
S 16,6,13
Jf 10,6,12
Je 10,16,19,7,15,11,14
stp x8,x9,[\a],#16
stp x10,x11,[\a],#16
.endm
.macro Y7 a,c
ld64b x8,[\c]
add \c,\c,#64
J1 16,0,9,8
Jc 0,16,19,1,11,10
J1 16,2,13,12
Jc 2,16,19,3,15,14
ld64b x8,[\c]
add \c,\c,#64
J1 16,4,9,8
Jc 4,16,19,5,11,10
J1 16,6,13,12
Jc 6,16,19,7,15,14
st64b x0,[\a]
add \a,\a,#64
.endm
.macro E
J3 0,24
st64b x0,[x20]
X 24,24,64
X 20,20,64
Jr x21,x26
Jr x22,x27
Y7 x23,x28
.endm
.macro Jk a,c
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
S 16,29,9
madd x0,x29,x8,x0
Jb 0,16,19,30,11,1,10
ldp x29,x30,[\a],#16
S 16,29,13
madd x2,x29,x12,x2
Jb 2,16,19,30,15,3,14
ld64b x8,[\c]
add \c,\c,#64
ldp x29,x30,[\a],#16
S 16,29,9
madd x4,x29,x8,x4
Jb 4,16,19,30,11,5,10
ldp x29,x30,[\a],#16
S 16,29,13
madd x6,x29,x12,x6
Jb 6,16,19,30,15,7,14
.endm
.macro F
J3 0,21
X 21,21,64
Jk x22,x26
Jk x23,x27
Jk x24,x28
st64b x0,[x20]
X 20,20,64
.endm
.macro K
J3 0,17
J3 8,19
J3 20,29
J2 16,0,20,8
Jd 0,16,28,1,21,9
J2 16,2,22,10
Jd 2,16,28,3,23,11
J2 16,4,24,12
Jd 4,16,28,5,25,13
J2 16,6,26,14
Jd 6,16,28,7,27,15
st64b x0,[x17]
X 17,17,64
X 19,19,64
X 29,29,64
.endm
.macro Y8
Jn 9,0
Jn 10,8
Jy 29,30,-112
Jz 27,28,80
Jm 20,0,21,1,22,2,23,3
.endm
.macro Jv
Y8
Jm 24,4,25,5,19,6,26,7
JT 27,9,28,10
W 25,25,8
.endm
.macro Jl
Jx 27,28,80,25,26,64
JU 29,30,112
.endm
.p2align 4
.globl _w10_4ary_zpad_dif2_ls64_asm
_w10_4ary_zpad_dif2_ls64_asm:
J4 5,.Laa
Jv
P .L30
.L8e:
E
E
E
E
E
E
E
E
W 25,25,8
b.hs .L8e
.L30:
f 25,25,8
b.eq .L9d
.La1:
E
W 25,25,1
b.ne .La1
.L9d:
Jl
.Laa:
ret
.align 4
.globl _w10_4ary_oprun_dit2_ls64_asm
_w10_4ary_oprun_dit2_ls64_asm:
J4 5,.L72
Jv
P .L27
.L5a:
F
F
F
F
F
F
F
F
W 25,25,8
b.hs .L5a
.L27:
f 25,25,8
b.eq .L73
.L70:
F
W 25,25,1
b.ne .L70
.L73:
Jl
.L72:
ret
.p2align 4
.globl w10_pw_mul_shoup_ls64
w10_pw_mul_shoup_ls64:
J4 3,.Lb4
Jy 29,30,-112
Jz 27,28,80
JW 3,96
Jm 17,0,19,1,29,2,28,4
JX 30,3,3
J4 30,.L58
.p2align 4
.Lb6:
K
K
K
K
K
K
K
K
W 30,30,1
b.ne .Lb6
.L58:
Jn 30,96
and x30,x30,#7
J4 30,.La8
.Lb5:
K
W 30,30,1
b.ne .Lb5
.La8:
Jl
.Lb4:
ret
.p2align 4
.globl _w12_b1_p2_nondiv_asm
_w12_b1_p2_nondiv_asm:
JR 1,2,0,0,3,4,16
JV 5,6,0,32
eor x3,x3,x4
eor x3,x3,x5
eor x1,x1,x3
eor x2,x2,x3
eor x6,x6,x3
JA 1,1,2
JA 1,1,6
and x0,x1,#1
ret
.macro LD64_0 p
ld64b x0,[\p]
.endm
.macro Yi name
.globl \name
\name:
.endm
.macro SYM_END name
.endm
.macro JG
LD64_0 x9
Jg 9,9,64
n 10,0
n 10,1
n 10,2
n 10,3
n 10,4
n 10,5
n 10,6
n 10,7
.endm
.macro JF
LD64_0 x9
Jg 9,9,64
y 0,0,13
n 10,0
y 1,1,13
n 10,1
y 2,2,13
n 10,2
y 3,3,13
n 10,3
y 4,4,13
n 10,4
y 5,5,13
n 10,5
y 6,6,13
n 10,6
y 7,7,13
n 10,7
.endm
.p2align 4
.L1:
cmp x14,#0
b.le .Lh
cmp x14,#64
P .Lj
.macro J7
T 14,14,2048
.endm
J7
P .Lx
.p2align 4
.LG:
.rept 32
JG
.endr
J7
b.hs .LG
.Lx:
f 14,14,2048
b.eq .Lh
T 14,14,64
P .LI
.LH:
JG
T 14,14,64
b.hs .LH
.LI:
f 14,14,64
b.eq .Lh
.Lj:
JD 0,9
n 10,0
T 14,14,8
b.ne .Lj
.Lh:
br x12
.p2align 4
.L2:
cmp x14,#0
b.le .Li
cmp x14,#64
P .Lk
J7
P .Ly
.p2align 4
.LJ:
.rept 32
JF
.endr
J7
b.hs .LJ
.Ly:
f 14,14,2048
b.eq .Li
T 14,14,64
P .LL
.LK:
JF
T 14,14,64
b.hs .LK
.LL:
f 14,14,64
b.eq .Li
.Lk:
JD 0,9
y 0,0,13
n 10,0
T 14,14,8
b.ne .Lk
.Li:
br x12
.purgem z
.purgem C
.purgem s
.purgem t
.purgem m
.purgem J5
.purgem D
.purgem Yb
.purgem u
.purgem Jh
.purgem Yc
.purgem L
.purgem v
.purgem Yh
.purgem Yd
.purgem G
.purgem Ye
.purgem H
.purgem Yf
.purgem M
.purgem JC
.purgem I
.purgem r
.purgem T
.purgem Yg
.purgem a
.purgem c
.purgem d
.purgem e
.purgem f
.purgem g
.purgem h
.purgem i
.purgem j
.purgem k
.purgem l
.purgem U
.purgem o
.purgem p
.purgem N
.purgem O
.purgem q
.purgem JD
.purgem w
.purgem x
.purgem Yi
.purgem SYM_END
