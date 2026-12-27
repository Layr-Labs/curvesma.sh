.macro ZV320
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
Yb 3,3,5
.endm
.arch armv8.7-a+ls64
.macro Y5 a,b,c
add x\a,x\b,x\c
.endm
.macro Y8 a,b,c
adds x\a,x\b,x\c
.endm
.macro Y9 a,b,c
adcs x\a,x\b,x\c
.endm
.macro YC a,b,c
sub x\a,x\b,x\c
.endm
.macro YE a,b,c
subs x\a,x\b,x\c
.endm
.macro YH a,b,c
mul x\a,x\b,x\c
.endm
.macro YI a,b,c
umulh x\a,x\b,x\c
.endm
.macro YM a,b
ldr x\a,[sp,#\b]
.endm
.macro YO a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro YP a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro YQ a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro YR a,b,c
add x\a,x\b,#\c
.endm
.macro YS a,b,c
subs x\a,x\b,#\c
.endm
.macro YU a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro E i,j,k
ldr x\i,[x\j,#\k]
.endm
.macro F i,j,k
J8 \i,\j
b.lo \k
.endm
.macro e i,j,k,l
YU \i,\j,\k,\l
.endm
.macro x i,j,k,l
Jx \i,\j
U \k,\i
JD \i,\j,\l
U \k,\i
.endm
.macro W i,j
YR \i,\i,\j
.endm
.macro JW i,j,k,l,o
U \i,\j
U \i,\k
U \i,\l
U \i,\o
.endm
.macro JZ i,j,k,l
Jv \i,\j
U \k,\i
Jv \l,\j
U \k,\l
.endm
.macro J0 i,j
mov x\i,#\j
.endm
.macro Y6 i,j,k,l
Y3 \i,\j
Y3 \j,\k
Y3 \k,\l
.endm
.macro Y7 i,j,k,l
Y2 \i,\j
Y2 \j,\k
Y2 \k,\l
.endm
.macro p i,j
ld64b x\i,[x\j]
.endm
.macro d i,j,k,l
stp x\i,x\j,[x\k,#\l]
.endm
.macro Yd
b.pl .Lk0_top
b .Ltop_2
.endm
.macro Yf
V 0,1,15,16
stp x0,x1,[x8,#-16]!
.endm
.macro J2 i,j,k,l
stp x\i,x\j,[x\k],#\l
.endm
.macro Yj i,j
adr x\i,\j
b emit_direct_flush
.endm
.macro J5 i,j
YE \i,\i,\j
.endm
.macro u i,j
Y4 \i
Y4 \j
.endm
.macro g i,j,k
str x\i,[x\j,#\k]
.endm
.macro Yn
JE 19,20
J7 20,28
JE 21,29
JE 22,29
J7 24,4
J7 25,13
.endm
.macro c i,j
str x\i,[x\j]
.endm
.macro Yt
C 2,10
C 3,11
C 4,12
C 5,13
C 6,14
C 7,15
.endm
.macro Yv
ldp x15,x16,[x19],#16
J7 15,24
J7 16,24
blr x22
.endm
.macro Y i,j,k
YC \i,\j,\k
.endm
.macro Z i,j,k
YH \i,\j,\k
.endm
.macro YK
T 0,19,64
JW 21,0,1,2,3
JW 21,4,5,6,7
.endm
.macro YL
T 0,15,64
JW 29,0,1,2,3
JW 29,4,5,6,7
.endm
.macro v i,j
asr x\i,x\i,#\j
.endm
.macro YZ
ldadd x22,xzr,[x7]
n 0,13,64
.endm
.macro U i,j
staddb w\i,[x\j]
.endm
.macro T i,j,k
ld64b x\i,[x\j]
YR \j,\j,\k
.endm
.macro C i,j
orr x\i,x\i,x\j
.endm
.macro J3
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
.endm
.macro J4 a,b,c,d,e,f,g
YC \a,\a,\b
ldadd x\c,x\d,[x\a]
Y5 \e,\a,\f
ldadd x\c,x\d,[x\e]
Y8 \g,\e,\f
.endm
.macro a i,j,k,l
Y5 \i,\j,\k
YC \l,\j,\k
.endm
.macro n i,j,k
st64b x\i,[x\j]
YR \j,\j,\k
.endm
.macro D i,j
ldr x\i,[x\j]
.endm
.macro G i,j,k,l
ldp x\i,x\j,[x\k,#\l]
.endm
.macro Jd
YH 2,0,1
YC 2,3,2
YH 1,1,2
.endm
.macro V i,j,k,l
ldp x\i,x\j,[x\k],#\l
.endm
.macro N i,j,k
YO \i,\j,\k
.endm
.macro J7 i,j
Y5 \i,\i,\j
.endm
.macro h i,j,k,l
Y5 \i,\j,\k
YC \i,\i,\l
.endm
.macro P i,j,k,l
ldr x\i,[x\j,x\k,lsl #\l]
.endm
.macro S i,j,k
madd x\i,x\j,x\k,x\i
.endm
.macro R i,j,k
str x\i,[x\j],#\k
.endm
.macro J8 i,j
cmp x\i,x\j
.endm
.macro A i,j
mov x\i,x\j
.endm
.macro w i,j,k,l
Y8 \i,\i,\j
adc x\k,x\k,x\l
.endm
.macro M i,j,k
ldr x\i,[x\j],#\k
.endm
.macro Jr a,b,c,d,e,f
ldadd x\a,x\b,[x\c]
str x\d,[x\b]
ldadd x\a,x\b,[x\e]
str x\f,[x\b]
.endm
.macro H i,j,k
Y5 \i,\j,\k
.endm
.macro Jv i,j
Y5 \i,\j,\i
.endm
.macro Jx i,j
add x\i,x\i,w\j,uxtw
.endm
.macro Jy
YU 2,2,26,1
YU 5,5,27,1
.endm
.macro JA i,j
YS \i,\i,\j
.endm
.macro JE i,j
YC \i,\i,\j
.endm
.macro JD i,j,k
add x\i,x\i,x\j,lsr #\k
.endm
.macro y i,j,k
sub x\i,x\i,x\j,lsl #\k
.endm
.macro X i,j,k
ldp x\i,x\j,[x\k]
.endm
.macro q i,j,k
YP \i,\j,\k
.endm
.macro JF i,j,k
YE \i,\j,\k
.endm
.macro s i,j
YM \i,\j
.endm
.macro JN
bfi w6,w14,#23,#3
ldr x8,[x10,w6,sxtw #3]
.endm
.macro r i,j
YS \i,\i,\j
.endm
.macro Yw
st64b x20,[x14]
W 14,64
J2 28,29,15,16
r 17,1
.endm
.macro YA
p 0,16
W 16,64
p 20,14
ldp x28,x29,[x15]
.endm
.macro YG i
Y9 \i,\i,\i
.endm
.macro YX i,j,k
YP \i,\j,\k
.endm
.macro YY i,j,k
YO \i,\j,\k
.endm
.macro T5 o,i,b,j,k
\o x8,\i,x19
\o x9,\b,x19
\o x10,\j,x19
\o x11,\k,x19
.endm
.macro T6 a,b,c,d,e,f,g,h,i
adds \a,\a,\f
adcs \b,\b,\g
adcs \c,\c,\h
adcs \d,\d,\i
adc \e,\e,xzr
.endm
.macro T7 i,b,j,k
adds \i,\i,x8
adcs \b,\b,x9
adcs \j,\j,x10
adc \k,\k,x11
.endm
.macro J a,c
mov x\a,x\c
.endm
.macro I a,c,e,f
J \a,\c
J \e,\f
.endm
.macro A5 a,c
cmp x\a,#\c
.endm
.macro Af a
sub sp,sp,#\a
.endm
.macro A6 a
b.ne \a
.endm
.text
.macro Jo a,p,i
ldrh w\a,[x\p,x\i,lsl #1]
.endm
.macro Yb a,b,c
YI \a,\b,\c
.endm
.macro R0 a,i
cmp x\a,#\i
.endm
.macro QB a,b,p,o
ldp x\a,x\b,[x\p,#\o]
.endm
.macro QD a,b,o
YO \a,\b,\o
.endm
.macro QR a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro Y4 i
.La0_\i:
Y8 0,7,20
b.mi .Lb0_\i
.Ln0_\i:
ldadd x22,xzr,[x0]
.La1_\i:
Y8 1,0,20
b.mi .Lb1_\i
.Ln1_\i:
ldadd x22,xzr,[x1]
.La2_\i:
Y8 2,1,20
b.mi .Lb2_\i
.Ln2_\i:
ldadd x22,xzr,[x2]
.La3_\i:
Y8 3,2,20
b.mi .Lb3_\i
.Ln3_\i:
ldadd x22,xzr,[x3]
.La4_\i:
Y8 4,3,20
b.mi .Lb4_\i
.Ln4_\i:
ldadd x22,xzr,[x4]
.La5_\i:
Y8 5,4,20
b.mi .Lb5_\i
.Ln5_\i:
ldadd x22,xzr,[x5]
.La6_\i:
Y8 6,5,20
b.mi .Lb6_\i
.Ln6_\i:
ldadd x22,xzr,[x6]
.La7_\i:
Y8 7,6,20
b.mi .Lb7_\i
.Ln7_\i:
ldadd x22,xzr,[x7]
st64b x0,[x13]
YR 13,13,64
.endm
.macro Y3 i,j
.Lb0_\i:
YC 0,0,12
ldadd x22,xzr,[x0]
Y5 1,0,20
ldadd x22,xzr,[x1]
Y8 2,1,20
b.pl .Ln2_\i
.Lb2_\i:
YC 2,2,12
ldadd x22,xzr,[x2]
Y5 3,2,20
ldadd x22,xzr,[x3]
Y8 4,3,20
b.pl .Ln4_\i
.Lb4_\i:
YC 4,4,12
ldadd x22,xzr,[x4]
Y5 5,4,20
ldadd x22,xzr,[x5]
Y8 6,5,20
b.pl .Ln6_\i
.Lb6_\i:
YC 6,6,12
ldadd x22,xzr,[x6]
Y5 7,6,20
ldadd x22,xzr,[x7]
st64b x0,[x13]
YR 13,13,64
Y8 0,7,20
b.pl .Ln0_\j
.endm
.macro Y2 i,j
.Lb1_\i:
YC 1,1,12
ldadd x22,xzr,[x1]
Y5 2,1,20
ldadd x22,xzr,[x2]
Y8 3,2,20
b.pl .Ln3_\i
.Lb3_\i:
YC 3,3,12
ldadd x22,xzr,[x3]
Y5 4,3,20
ldadd x22,xzr,[x4]
Y8 5,4,20
b.pl .Ln5_\i
.Lb5_\i:
YC 5,5,12
ldadd x22,xzr,[x5]
Y5 6,5,20
ldadd x22,xzr,[x6]
Y8 7,6,20
b.pl .Ln7_\i
.Lb7_\i:
YC 7,7,12
ldadd x22,xzr,[x7]
st64b x0,[x13]
YR 13,13,64
Y5 0,7,20
ldadd x22,xzr,[x0]
Y8 1,0,20
b.pl .Ln1_\j
.endm
.macro K_DH i
add x3,x2,\i,lsr #17
ldadd x1,x0,[x3]
str \i,[x0]
.endm
.macro Y0 a,b,c,d,e,f
//@seg top_\a
seg_top_\a:
.Ltop_\a:
add x30,sp,#\b
ldr x0,[sp,#\c]
ldp x1,x2,[x30,#96]
add x0,x0,#1
cmp x0,x1
b.gt \d
ldrh w9,[sp,#\e]
add x10,sp,#\f,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#\e]
//@end
.endm
.macro Y1 k,i
//@seg body_\k
seg_body_\k:
.Lent_\k:
ldr x3,[sp]
tbnz x3,#\k,.Lexact_\k
str x0,[sp,#\i]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ld64b x4,[x30]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
subs x6,x6,x3
b.lo .Ltop_\k
msub x2,x8,x0,x7
.endm
.macro K_BT a,b,c,d,e,f
stp x6,x7,[x30,#-240]
ldp x12,x13,[x30,#80]
ldp x20,x21,[x30,#128]
madd x12,x0,x20,x12
madd x13,x0,x21,x13
stp x12,x13,[x30,#-176]
umulh x12,x6,x9
ldr x13,[x16,x12,lsl #3]
add x0,x2,x11
sub x0,x0,x13
asr x0,x0,#32
add x1,x2,x10
add x1,x1,x13
asr x1,x1,#32
cmp x0,x1
b.gt .Ltop_\a
stp x1,x2,[x30,#-160]
add x30,sp,#\c
ldr x13,[sp,#8]
ldrb w9,[x13,w0,sxtw]
ldrh w12,[sp,#\d]
add x13,sp,#\e,lsl #12
add x13,x13,x9,lsl #11
ldrh w12,[x13,x12,lsl #1]
strh w12,[sp,#\f]
b .Lent_\b
//@end
.endm
Y0 11,2624,120,.LF,3862,22
Y1 11,120
ldr x12,[x30,#176]
mneg x7,x12,x0
K_BT 11,10,2368,3862,20,3860
Y0 10,2368,112,.Ltop_11,3860,20
Y1 10,112
YM 12,120
QB 13,14,30,176
mneg x7,x13,x0
QR 7,14,12,7
K_BT 10,9,2112,3860,18,3858
Y0 9,2112,104,.Ltop_10,3858,18
Y1 9,104
QD 12,13,112
QB 14,15,30,176
mneg x7,x14,x0
QR 7,15,12,7
ldr x14,[x30,#192]
QR 7,14,13,7
K_BT 9,8,1856,3858,16,3856
Y0 8,1856,96,.Ltop_9,3856,16
Y1 8,96
QD 12,13,104
YM 14,120
QB 15,19,30,176
mneg x7,x15,x0
QR 7,19,12,7
QB 15,19,30,192
QR 7,15,13,7
QR 7,19,14,7
K_BT 8,7,1600,3856,14,3854
Y0 7,1600,88,.Ltop_8,3854,14
Y1 7,88
QD 12,13,96
QD 14,15,112
QB 19,20,30,176
mneg x7,x19,x0
QR 7,20,12,7
QB 19,20,30,192
QR 7,19,13,7
QR 7,20,14,7
ldr x19,[x30,#208]
QR 7,19,15,7
K_BT 7,6,1344,3854,12,3852
Y0 6,1344,80,.Ltop_7,3852,12
Y1 6,80
QD 12,13,88
QD 14,15,104
YM 19,120
QB 20,21,30,176
mneg x7,x20,x0
QR 7,21,12,7
QB 20,21,30,192
QR 7,20,13,7
QR 7,21,14,7
QB 20,21,30,208
QR 7,20,15,7
QR 7,21,19,7
K_BT 6,5,1088,3852,10,3850
Y0 5,1088,72,.Ltop_6,3850,10
Y1 5,72
QD 12,13,80
QD 14,15,96
QD 19,20,112
QB 21,22,30,176
mneg x7,x21,x0
QR 7,22,12,7
QB 21,22,30,192
QR 7,21,13,7
QR 7,22,14,7
QB 21,22,30,208
QR 7,21,15,7
QR 7,22,19,7
ldr x21,[x30,#224]
QR 7,21,20,7
K_BT 5,4,832,3850,8,3848
Y0 4,832,64,.Ltop_5,3848,8
Y1 4,64
QB 12,13,30,80
QB 14,15,30,128
madd x12,x0,x14,x12
madd x13,x0,x15,x13
stp x12,x13,[x30,#-240]
Yb 12,6,9
YQ 13,16,12
Y5 0,2,11
YC 0,0,13
asr x0,x0,#32
Y5 1,2,10
Y5 1,1,13
asr x1,x1,#32
cmp x0,x1
b.gt .Ltop_4
stp x1,x2,[x30,#-224]
QD 20,21,64
QD 22,23,80
QD 24,25,96
QD 3,5,112
YR 19,30,192
ld64b x8,[x19]
.macro K
mneg x7,x8,x20
QR 7,9,21,7
QR 7,10,22,7
QR 7,11,23,7
QR 7,12,24,7
QR 7,13,25,7
QR 7,14,3,7
QR 7,15,5,7
.endm
K
stp x6,x7,[x30,#-304]
add x30,sp,#512
YM 11,8
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3848]
add x11,sp,#6,lsl #12
YU 11,11,9,11
Jo 10,11,10
strh w10,[sp,#3846]
YR 19,30,192
ld64b x8,[x19]
K
YR 19,30,256
ld64b x8,[x19]
mneg x4,x8,x20
QR 4,9,21,4
QR 4,10,22,4
QR 4,11,23,4
QR 4,12,24,4
QR 4,13,25,4
QR 4,14,3,4
QR 4,15,5,4
stp x7,x4,[x30,#40]
b .Lent_3
//@end
Y0 3,512,24,.Ltop_4,3846,6
//@seg body_3
seg_body_3:
.Lent_3:
ldr x3,[sp]
tbnz x3,#3,.Lexact_3
str x0,[sp,#24]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ld64b x4,[x30]
subs x3,x3,x4
ZV320
subs x6,x6,x3
b.lo .Ltop_3
ldr x23,[x30,#64]
QR 2,8,0,7
QR 7,11,0,9
QR 4,23,0,10
stp x6,x7,[sp,#336]
E 9,30,72
str x4,[sp,#376]
G 10,11,30,80
G 20,21,30,128
S 10,0,20
S 11,0,21
q 10,11,384
Yb 10,6,9
P 11,16,10,3
G 8,9,30,64
h 0,2,9,11
v 0,32
H 1,2,8
J7 1,11
v 1,32
J8 0,1
b.gt .Ltop_3
q 1,2,304
s 11,8
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3846]
add x11,sp,#4,lsl #12
add x11,x11,x9,lsl #11
Jo 10,11,10
strh w10,[sp,#3844]
N 11,12,128
J0 1,8
s 10,408
b .Lent_2
//@end
//@seg top_2
seg_top_2:
.Ltop_2:
s 0,16
N 14,2,304
W 0,1
J8 0,14
b.gt .Ltop_3
ldrh w9,[sp,#3844]
add x7,sp,#4,lsl #12
Jo 9,7,9
strh w9,[sp,#3844]
//@end
//@seg body_2
seg_body_2:
.Lent_2:
str x0,[sp,#16]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
N 4,5,320
J5 3,4
ZV320
N 6,7,336
J5 6,3
b.lo .Ltop_2
N 8,9,352
QR 2,8,0,7
N 8,21,368
QR 21,8,0,21
Yb 7,6,9
P 5,16,7,3
N 8,9,272
h 14,2,9,5
v 14,32
H 3,2,8
J7 3,5
v 3,32
J8 14,3
b.gt .Ltop_2
N 8,9,208
Y 23,3,14
madd x7,x23,x8,x9
add x19,x6,x7,lsr #32
subs x3,x2,x14,lsl #32
cneg x4,x3,mi
lsr x4,x4,#13
mul x4,x4,x4
N 8,9,224
Yb 4,4,8
JE 19,4
N 8,30,240
sub x5,x8,x3,lsl #1
Z 7,5,9
smulh x8,x5,x9
extr x20,x8,x7,#32
QR 7,29,14,21
N 8,9,256
H 21,7,8
H 22,7,9
N 24,25,384
N 3,4,432
S 24,0,3
S 25,0,4
N 4,13,160
S 24,14,4
S 25,14,13
ldr x8,[sp,#8]
ldrb w9,[x8,w14,sxtw]
ldrh w3,[sp,#3844]
add x8,sp,#2,lsl #12
add x8,x8,x9,lsl #11
Jo 14,8,3
str w14,[sp,#192]
//@end
//@seg k0_body
seg_k0_body:
.Lk0_top:
N 10,15,176
ldr w14,[sp,#192]
Jo 14,15,14
str w14,[sp,#192]
s 13,168
tbnz x19,#63,.Lt
Yb 8,19,30
ldr x8,[x16,x8,lsl #3]
Y 6,21,8
v 6,32
H 7,22,8
v 7,32
JF 0,7,6
b.lt .Lt
madd x2,x6,x26,x24
madd x5,x6,x27,x25
Yn
JA 23,1
//@end
.ifdef FP_TEST
J2 2,5,15,16
J2 6,7,15,16
.endif
.L01:
//@seg wheel_disp4
wheel_disp4:
JN
ldr x9,[x8,w0,uxtw #3]
br x9
//@end
//@seg k0_back
seg_k0_back:
.L02:
b.pl .Lk0_top
//@end
//@seg k1_exit
seg_k1_exit:
b .Ltop_2
//@end
//@seg chord_chunk
seg_chord_chunk:
.L03:
str x30,[sp,#488]
sbfx x6,x6,#0,#23
q 10,14,496
.LK:
add x7,x2,x26,lsl #7
e 8,5,27,7
q 7,8,448
sub x7,x0,#128
add x8,x6,#128
q 7,8,464
JN
E 9,8,6248
blr x9
N 10,14,496
N 2,5,448
N 0,6,464
R0 0,127
b.hi .LK
s 30,488
R0 23,0
b wheel_disp4
//@end
//@seg k0_skip
seg_k0_skip:
.Lt:
Yn
JA 23,1
Yd
//@end
orbit_done:
.LF:
b fp_orbit_done
.Lexact_3:
.Lexact_4:
.Lexact_5:
.Lexact_6:
.Lexact_7:
.Lexact_8:
.Lexact_9:
.Lexact_10:
.Lexact_11:
b fp_exact_node
.global pass0
//@seg chord_enter
chord_enter:
//@end
//@seg wheel_skip1_stub
wheel_skip1_stub:
J7 2,26
J7 5,27
//@end
//@seg emit9_step1
emit9_step1:
J3
tbnz x0,#15,.Lfl_s1
.Lcont_s1:
J7 2,26
J7 5,27
//@end
//@seg emit9_step2
emit9_step2:
J3
tbnz x0,#15,.LL
.LM:
Jy
//@end
//@seg emit9_step3
emit9_step3:
J3
tbnz x0,#15,.LZ
.L00:
J7 2,16
J7 5,17
//@end
//@seg emit9_last
emit9_last:
J3
tbnz x0,#15,.Lfl_last
//@end
.Lcont_last:
Yd
//@seg wheel_skip2_stub
wheel_skip2_stub:
Jy
//@end
//@seg emit8_step1
emit8_step1:
J3
J7 2,26
J7 5,27
//@end
//@seg emit8_step2
emit8_step2:
J3
Jy
//@end
//@seg emit8_step3
emit8_step3:
J3
J7 2,16
J7 5,17
//@end
//@seg emit8_last
emit8_last:
J3
//@end
Yd
//@seg emit8_apply
e8_sync_apply:
A 19,28
H 20,19,11
lsr x10,x11,#6
e 12,19,10,6
and x11,x10,#255
sub x13,x26,x11,lsl #5
y 13,11,3
br x13
e8_apply:
.rept 256
YK
.endr
e8_apply_end:
J8 19,12
b.lo e8_apply
Y 14,20,19
Y 13,27,14
br x13
.rept 7
M 0,19,8
U 21,0
.endr
e8_sync_ret:
ret
//@end
//@seg emit_fl_s1
.Lfl_s1:
Yj 9,.Lcont_s1
//@end
.LL:
Yj 9,.LM
.LZ:
Yj 9,.L00
.Lfl_last:
Yj 9,.Lcont_last
.L04:
.L05:
.L06:
.L07:
Yd
.altmacro
.macro E8 a
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
.if \a == 1
Y5 2,2,26
Y5 5,5,27
.elseif \a == 2
YU 2,2,26,1
YU 5,5,27,1
.elseif \a == 3
Y5 2,2,16
Y5 5,5,17
.endif
.endm
.macro E9 a,b
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
tbnz x0,#15,.Lfl_g_\b
.Lct_g_\b:
.if \a == 1
Y5 2,2,26
Y5 5,5,27
.elseif \a == 2
YU 2,2,26,1
YU 5,5,27,1
.elseif \a == 3
Y5 2,2,16
Y5 5,5,17
.endif
.endm
.macro T0 a
.Lfl_g_\a:
adr x9,.Lct_g_\a
b emit_direct_flush
.endm
.macro T1 i,j,k
e8_s\i\()_p\j\()_k\k:
.if \i == 1
Y5 2,2,26
Y5 5,5,27
.elseif \i == 2
YU 2,2,26,1
YU 5,5,27,1
.endif
.if \j == 0
.rept \k - 1
E8 1
.endr
.elseif \j == 3
.rept \k - 1
E8 3
.endr
.elseif \j == 1
.set _k,0
.rept \k - 1
.if (((\k - 1) - _k) & 1) == 1
E8 1
.else
E8 2
.endif
.set _k,_k + 1
.endr
.elseif \j == 2
.set _k,0
.rept \k - 1
.if (((\k - 1) - _k) & 1) == 1
E8 2
.else
E8 1
.endif
.set _k,_k + 1
.endr
.endif
E8 0
b.pl .Lk0_top
b .Ltop_2
.endm
.set _gid,0
.macro T2 sk,pat,nk
e9_s\sk\()_p\pat\()_k\nk:
.set _s0,_gid
.if \sk == 1
Y5 2,2,26
Y5 5,5,27
.elseif \sk == 2
YU 2,2,26,1
YU 5,5,27,1
.endif
.if \pat == 0
.rept \nk - 1
E9 1,%_gid
.set _gid,_gid + 1
.endr
.elseif \pat == 3
.rept \nk - 1
E9 3,%_gid
.set _gid,_gid + 1
.endr
.elseif \pat == 1
.set _k,0
.rept \nk - 1
.if (((\nk - 1) - _k) & 1) == 1
E9 1,%_gid
.else
E9 2,%_gid
.endif
.set _gid,_gid + 1
.set _k,_k + 1
.endr
.elseif \pat == 2
.set _k,0
.rept \nk - 1
.if (((\nk - 1) - _k) & 1) == 1
E9 2,%_gid
.else
E9 1,%_gid
.endif
.set _gid,_gid + 1
.set _k,_k + 1
.endr
.endif
E9 0,%_gid
.set _gid,_gid + 1
b.pl .Lk0_top
b .Ltop_2
.set _c,_s0
.rept \nk
T0 %_c
.set _c,_c + 1
.endr
.endm
wheel_skip1_emit8_last:
T1 1,0,1
wheel_skip2_emit8_last:
T1 2,0,1
wheel_skip1_emit9_last:
T2 1,0,1
wheel_skip2_emit9_last:
T2 2,0,1
e8_s0_p0: T1 0,0,128
e8_s0_p1: T1 0,1,86
e8_s0_p2: T1 0,2,86
e8_s0_p3: T1 0,3,43
e9_s0_p0: T2 0,0,128
e9_s0_p1: T2 0,1,86
e9_s0_p2: T2 0,2,86
e9_s0_p3: T2 0,3,43
.set _n,1
.rept 85
T1 1,1,%_n
T1 1,2,%_n
.set _n,_n + 1
.endr
.set _n,1
.rept 43
T1 1,3,%_n
T1 2,3,%_n
.set _n,_n + 1
.endr
.set _n,1
.rept 85
T2 1,1,%_n
T2 1,2,%_n
.set _n,_n + 1
.endr
.set _n,1
.rept 43
T2 1,3,%_n
T2 2,3,%_n
.set _n,_n + 1
.endr
.macro T3 i,j,k
c8_s\i\()_p\j\()_k\k:
.if \i == 1
Y5 2,2,26
Y5 5,5,27
.elseif \i == 2
YU 2,2,26,1
YU 5,5,27,1
.endif
.if \j == 0
.rept \k - 1
E8 1
.endr
.elseif \j == 3
.rept \k - 1
E8 3
.endr
.elseif \j == 1
.set _k,0
.rept \k - 1
.if (((\k - 1) - _k) & 1) == 1
E8 1
.else
E8 2
.endif
.set _k,_k + 1
.endr
.elseif \j == 2
.set _k,0
.rept \k - 1
.if (((\k - 1) - _k) & 1) == 1
E8 2
.else
E8 1
.endif
.set _k,_k + 1
.endr
.endif
E8 0
ret
.endm
.macro T4 sk,pat,nk
c9_s\sk\()_p\pat\()_k\nk:
.set _s0,_gid
.if \sk == 1
Y5 2,2,26
Y5 5,5,27
.elseif \sk == 2
YU 2,2,26,1
YU 5,5,27,1
.endif
.if \pat == 0
.rept \nk - 1
E9 1,%_gid
.set _gid,_gid + 1
.endr
.elseif \pat == 3
.rept \nk - 1
E9 3,%_gid
.set _gid,_gid + 1
.endr
.elseif \pat == 1
.set _k,0
.rept \nk - 1
.if (((\nk - 1) - _k) & 1) == 1
E9 1,%_gid
.else
E9 2,%_gid
.endif
.set _gid,_gid + 1
.set _k,_k + 1
.endr
.elseif \pat == 2
.set _k,0
.rept \nk - 1
.if (((\nk - 1) - _k) & 1) == 1
E9 2,%_gid
.else
E9 1,%_gid
.endif
.set _gid,_gid + 1
.set _k,_k + 1
.endr
.endif
E9 0,%_gid
.set _gid,_gid + 1
ret
.set _c,_s0
.rept \nk
T0 %_c
.set _c,_c + 1
.endr
.endm
T3 0,0,128
T3 0,1,86
T3 0,1,85
T3 1,2,85
T3 0,3,43
T3 1,3,43
T3 2,3,42
T4 0,0,128
T4 0,1,86
T4 0,1,85
T4 1,2,85
T4 0,3,43
T4 1,3,43
T4 2,3,42
.noaltmacro
//@seg emit_direct_flush
emit_direct_flush:
sub x3,x0,#8,lsl #12
D 7,3
cbz x7,.Ledf_dummy
J0 7,4089
s 8,480
g 7,3,8
g 8,3,16
stp x28,x30,[sp,#-16]!
A 0,3
s 28,416
bl e9_spill_push
ldp x28,x30,[sp],#16
br x9
.Ledf_dummy:
add x0,x3,#64
c 0,2
br x9
//@end
//@seg lat_apply_page
apply_page:
X 11,21,28
add x19,x28,#56
e 20,19,11,3
cbz x11,.Lu
lsr x10,x11,#3
and x11,x10,#127
e 12,19,10,6
adr x13,apply_end
y 13,11,5
y 13,11,3
br x13
//@end
//@seg lat_apply
apply:
.rept 128
YK
.endr
apply_end:
J8 19,12
b.lo apply
J8 19,20
b.hs .Lu
.L16:
M 0,19,8
U 21,0
F 19,20,.L16
.Lu:
A 4,19
ret
//@end
//@seg x16_bfi_copy
x16_bfi_copy:
.rept 16
T 0,15,64
n 0,25,64
.endr
copy_end:
J8 15,16
b.lo x16_bfi_copy
tbz x11,#2,.Lcp_s2
Yf
Yf
.Lcp_s2:
tbz x11,#1,.L15
Yf
.L15:
tbz x11,#0,copy_ret
M 0,15,8
str x0,[x8,#-8]!
copy_ret:
ret
//@end
//@seg x16_nobfi_pos
seg_x16_nobfi_pos:
.L13:
.rept 16
T 0,22,64
JZ 0,10,19,1
JZ 2,10,19,3
JZ 4,10,19,5
JZ 6,10,19,7
.endr
.L14:
F 22,23,.L13
//@end
//@seg init4_u8
init4_u8:
.rept 4
n 0,20,64
.endr
J8 20,28
b.lo init4_u8
ret
//@end
//@seg init8_u8
init8_u8:
.rept 64
n 0,20,64
.endr
J8 20,28
b.lo init8_u8
ret
//@end
//@seg scan8_u8
scan8_u8:
T 0,20,64
.rept 63
T 8,20,64
C 0,8
C 1,9
Yt
.endr
C 0,1
C 2,3
C 4,5
C 6,7
C 0,2
C 4,6
C 0,4
tst x0,x19
b.ne .L0W
J8 20,28
b.lo scan8_u8
ret
.L0W:
ret
//@end
//@seg b1_apply
b1_apply:
.rept 1024
YL
.endr
b1_apply_end:
J8 15,12
b.lo b1_apply
Y 10,16,15
adr x9,b1_sync_ret
JE 9,10
br x9
.rept 7
M 0,15,8
U 29,0
.endr
b1_sync_ret:
br x28
//@end
//@seg delta_b1_copy
delta_b1_copy:
.rept 4
T 0,15,64
n 0,25,64
.endr
delta_b1_copy_end:
J8 15,16
b.lo delta_b1_copy
ret
//@end
//@seg delta_b1_copy_tail
delta_b1_copy_tail:
Y 14,9,15
tbz x14,#5,1f
V 0,1,15,16
J2 0,1,25,16
V 2,3,15,16
J2 2,3,25,16
1:
tbz x14,#4,2f
V 0,1,15,16
J2 0,1,25,16
2:
tbz x14,#3,3f
M 0,15,8
R 0,25,8
3:
tbz x14,#2,4f
ldr w0,[x15],#4
str w0,[x25],#4
4:
ret
//@end
//@seg delta_b1_apply
delta_b1_apply:
.rept 4
T 0,19,64
x 22,0,21,32
x 22,1,21,32
x 22,2,21,32
x 22,3,21,32
x 22,4,21,32
x 22,5,21,32
x 22,6,21,32
x 22,7,21,32
.endr
delta_b1_apply_end:
J8 19,20
b.lo delta_b1_apply
ret
//@end
//@seg delta_b1_apply_tail
delta_b1_apply_tail:
J8 19,9
b.hs .L0V
.L0U:
ldr w0,[x19],#4
Jx 22,0
U 21,22
F 19,9,.L0U
.L0V:
ret
//@end
//@seg inv64_odd
inv64_odd:
mov x1,#1
J0 3,2
Jd
Jd
Jd
Jd
Jd
Jd
ret
//@end
.macro L
ret
ret
ret
.endm
L
L
L
L
L
L
L
ret
//@seg desc_zero16
seg_desc_zero16:
.L0x:
.rept 16
n 2,0,64
.endr
F 0,1,.L0x
//@end
ret
//@seg desc_scan8_u8
seg_desc_scan8_u8:
.L0w:
T 2,0,64
.rept 3
T 10,0,64
Yt
C 8,16
C 9,17
.endr
C 2,3
C 4,5
C 6,7
C 8,9
C 2,4
C 6,8
C 2,6
tst x2,x19
b.ne .L0v
F 0,1,.L0w
//@end
.L0v:
ret
//@seg desc_sieve_hit8
seg_desc_sieve_hit8:
T 8,5,64
K_DH x8
K_DH x9
K_DH x10
K_DH x11
K_DH x12
K_DH x13
K_DH x14
K_DH x15
//@end
.L1:
L
.macro K_M5R
ldr x5,[x6],#8
YH 10,0,5
YH 11,1,5
YH 12,2,5
YH 13,3,5
YH 14,4,5
Y8 15,15,10
Y9 16,16,11
Y9 17,17,12
Y9 27,27,13
Y9 19,19,14
adcs x20,x20,xzr
adc x21,xzr,xzr
YI 10,0,5
YI 11,1,5
YI 12,2,5
YI 13,3,5
YI 14,4,5
Y8 16,16,10
Y9 17,17,11
Y9 27,27,12
Y9 19,19,13
Y9 20,20,14
adc x21,x21,xzr
YH 9,15,7
YH 10,9,22
YH 11,9,23
YH 12,9,24
YH 13,9,25
YH 14,9,26
adds xzr,x15,x10
Y9 15,16,11
Y9 16,17,12
Y9 17,27,13
Y9 27,19,14
adcs x19,x20,xzr
adc x20,x21,xzr
YI 10,9,22
YI 11,9,23
YI 12,9,24
YI 13,9,25
YI 14,9,26
Y8 15,15,10
Y9 16,16,11
Y9 17,17,12
Y9 27,27,13
Y9 19,19,14
adc x20,x20,xzr
.endm
.rept 4
K_M5R
.endr
//@seg list_p1
seg_list_p1:
.Lv:
u 0,1
u 2,3
u 4,5
u 6,7
u 8,9
u 10,11
u 12,13
u 14,15
F 13,14,.Lv
ret
Y6 0,1,2,3
Y6 3,4,5,6
Y6 6,7,8,9
Y6 9,10,11,12
Y6 12,13,14,15
.Lb0_15:
J4 0,12,22,zr,1,20,2
b.pl .Ln2_15
.Lb2_15:
J4 2,12,22,zr,3,20,4
b.pl .Ln4_15
.Lb4_15:
J4 4,12,22,zr,5,20,6
b.pl .Ln6_15
.Lb6_15:
JE 6,12
ldadd x22,xzr,[x6]
H 7,6,20
YZ
F 13,14,.Lv
ret
Y7 0,1,2,3
Y7 3,4,5,6
Y7 6,7,8,9
Y7 9,10,11,12
Y7 12,13,14,15
.Lb1_15:
J4 1,12,22,zr,2,20,3
b.pl .Ln3_15
.Lb3_15:
J4 3,12,22,zr,4,20,5
b.pl .Ln5_15
.Lb5_15:
J4 5,12,22,zr,6,20,7
b.pl .Ln7_15
.Lb7_15:
JE 7,12
YZ
J8 13,14
b.hs .LY
H 0,7,20
ldadd x22,xzr,[x0]
adds x1,x0,x20
b.pl .Ln1_0
b .Lb1_0
.LY:
ret
//@end
//@seg list_b1_p2
seg_list_b1_p2:
.L1h:
.rept 32
T 0,19,64
T 8,20,64
Jr 22,16,0,8,1,9
Jr 22,16,2,10,3,11
Jr 22,16,4,12,5,13
Jr 22,16,6,14,7,15
.endr
F 19,21,.L1h
ret
//@end
//@seg bcast_ls64
seg_bcast_ls64:
.LX:
.rept 16
T 0,19,64
n 0,20,64
.endr
F 19,21,.LX
ret
//@end
//@seg b1_row_sec
seg_b1_row_sec:
A 23,30
JA 21,16
b.lo .LW
.LV:
.rept 16
Yv
.endr
JA 21,16
b.hs .LV
.LW:
W 21,16
cbz x21,.LU
.L1j:
Yv
JA 21,1
b.ne .L1j
.LU:
ret x23
//@end
//@seg e8_owner_drain
.global e8_owner_drain
e8_owner_drain:
D 20,22
JF 11,20,23
b.eq .LT
c 23,22
A 28,23
b e8_sync_apply
.LT:
ret
//@end
//@seg e9_spill_push
.global e9_spill_push
e9_spill_push:
stp x12,x13,[sp,#-16]!
E 12,0,24
E 13,28,8
add x13,x13,x12,lsl #3
D 12,13
g 12,0,32
c 0,13
E 12,0,24
D 13,28
add x0,x13,#16,lsl #12
c 0,28
c 2,13
g 12,13,24
add x0,x13,#64
c 0,2
ldp x12,x13,[sp],#16
ret
//@end
//@seg e9_owner_drain
.global e9_owner_drain
e9_owner_drain:
D 15,22
cbnz x15,.LS
D 20,24
JF 11,20,25
b.eq .LR
.LS:
sub sp,sp,#32
q 29,30,0
str x21,[sp,#16]
cbz x15,.LQ
g zr,22,0
A 29,15
.LP:
add x28,x29,#8
ldr x29,[x29,#32]
bl apply_page
cbnz x29,.LP
.LQ:
D 20,24
and x11,x20,#65535
Y 23,20,11
W 23,64
JF 11,20,23
b.eq .LO
s 21,16
A 28,23
bl e8_sync_apply
.LO:
c 25,24
N 29,30,0
add sp,sp,#32
.LR:
ret
//@end
L
L
L
//@seg desc_apply_neg
.globl desc_apply_neg
desc_apply_neg:
eor x0,x0,#1
staddb w21,[x0]
//@end
//@seg tgcsr_ext32_loop
.macro O a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro AR a,c,e
umulh x\a,x\c,x\e
.endm
.macro A8 a,c
mov x\a,#\c
.endm
.macro Ae a,c
lsr x\a,x\a,#\c
.endm
.macro AF a,c
cmp x\a,x\c
.endm
.p2align 4
.globl _tgcsr_ext32_loop
_tgcsr_ext32_loop:
cbz x1,.LqD
Af 112
stp x2,x3,[sp]
YX 19,20,16
YX 21,22,32
YX 23,24,48
YX 25,26,64
YX 27,28,80
YX 29,30,96
I 12,0,13,1
.Lw:
ldr x9,[x12],#8
ldp x14,x16,[sp]
and x19,x9,#255
Ae 9,8
add x16,x16,x9,lsl #10
add x15,x14,#1024
J0 17,16
A5 19,4
b.hi .Lx
.LqF:
YA
.rept 2
adds x0,x0,x0
YG 1
YG 2
YG 3
adds x4,x4,x4
YG 5
YG 6
YG 7
.endr
T6 x20,x21,x22,x23,x28,x0,x1,x2,x3
T6 x24,x25,x26,x27,x29,x4,x5,x6,x7
Yw
A6 .LqF
r 13,1
A6 .Lw
b .LqE
.Lx:
YA
T5 mul,x0,x1,x2,x3
T6 x20,x21,x22,x23,x28,x8,x9,x10,x11
T5 umulh,x0,x1,x2,x3
T7 x21,x22,x23,x28
T5 mul,x4,x5,x6,x7
T6 x24,x25,x26,x27,x29,x8,x9,x10,x11
T5 umulh,x4,x5,x6,x7
T7 x25,x26,x27,x29
Yw
A6 .Lx
r 13,1
A6 .Lw
.LqE:
YY 29,30,96
YY 27,28,80
YY 25,26,64
YY 23,24,48
YY 21,22,32
YY 19,20,16
add sp,sp,#112
.LqD:
ret
//@end

.global s2_wf_upper_step
s2_wf_upper_step:
O 3,4,0,0
W 3,1
AF 3,4
b.gt .Lh
str x3,[x0,#0]
O 5,6,0,16
subs x7,x5,x3,lsl #32
cneg x7,x7,mi
J5 7,6
csel x7,x7,xzr,hi
Ae 7,13
YH 7,7,7
O 8,9,0,32
Yb 7,7,8
J5 9,7
b.lo .Lh
O 10,11,0,48
QR 10,11,3,10
O 11,12,0,64
AR 13,9,11
clz x14,x13
lsl x13,x13,x14
Ae 13,53
orr x13,x13,x14,lsl #11
YQ 13,1,13
E 14,0,80
Y5 15,10,12
YC 15,15,13
v 15,32
Y5 14,10,14
Y5 14,14,13
v 14,32
AF 15,14
b.gt .Lh
O 5,6,0,88
O 7,8,0,104
madd x5,x3,x7,x5
madd x6,x3,x8,x6
d 15,14,0,120
d 9,10,0,136
d 5,6,0,152
J0 0,1
ret
.Lh:
A8 0,0
ret
.noaltmacro
.noaltmacro
.macro Jk a,b,c
YR \a,\b,\c
.endm
.macro f
ldp w10,w11,[x19],#8
ldr x15,[x24,w10,uxtw #3]
ldr x16,[x24,w11,uxtw #3]
blr x22
.endm
.align 4
.globl w18_b1_row_sec_2sided_reg
w18_b1_row_sec_2sided_reg:
.L0:
mov x23,x30
YS 21,21,64
b.lo .L21
.align 4
.L18:
.rept 64
f
.endr
YS 21,21,64
b.hs .L18
.L21:
Jk 21,21,64
adr x12,.L2b
sub x12,x12,x21,lsl #4
br x12
.rept 63
f
.endr
.L2b:
ret x23
.macro Za a,b,c,d
ldp x\a,x\b,[x\c,#\d]
.endm
.macro Zc a,b
Y9 \a,\a,\b
.endm
.macro Zd a,b
mov x\a,x\b
.endm
.macro i
YP 19,20,16
YP 21,22,32
YP 23,24,48
YP 25,26,64
YP 27,28,80
.endm
.macro Zj a,b
Y8 \a,\a,\b
.endm
.macro Zl a,b
adc x\a,x\a,x\b
.endm
.macro j
Zd 19,0
Zd 20,1
Zd 21,2
Zd 22,3
.endm
.macro Zt a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro Zu a,b,c,d,e,f
Za \a,\b,\c,\d
Zc \e,\a
Zc \f,\b
.endm
.macro o
Za 5,6,30,160
Zj 0,5
Zc 1,6
Zu 5,6,30,176,2,3
Zt 5,30,192
Zl 4,5
.endm
.macro k
Za 5,6,1,0
Za 14,15,2,0
.endm
.macro l
Zd 2,22
Zd 3,23
bl .Lw8
.endm
.p2align 4

