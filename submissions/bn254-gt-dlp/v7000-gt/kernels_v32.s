.macro Y8 a,b
ldadd x\a,xzr,[x\b]
.endm
.macro Jd a,b,c
mneg x\a,x\b,x\c
.endm
.macro YI
Y8 22,7
st64b x0,[x13]
t 13,13,64
.endm
.macro YH
b.pl .Lc
b .Ltop_2
.endm
.macro gx a,b,c,d,e,f
T \a,\a,\b
Y8 \c,\a
A \d,\a,\e
Y8 \c,\d
I \f,\d,\e
.endm
.macro Y7 a,b,c,d,e,f,g,h,i,j
s \a,\b,\c,\d
Jd \e,\a,\f
C \e,\b,\g,\e
s \a,\b,\c,\h
C \e,\a,\i,\e
C \e,\b,\j,\e
.endm
.macro J8 a,b,c
gx \a,12,22,\b,20,\c
.endm
.macro V a
Y8 22,\a
.endm
.macro Z a,b
C 7,\a,\b,7
.endm
.macro Zc
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
A5 3,3,5
.endm
.arch armv8.7-a+ls64
.macro A a,b,c
add x\a,x\b,x\c
.endm
.macro I a,b,c
adds x\a,x\b,x\c
.endm
.macro G a,b,c
adcs x\a,x\b,x\c
.endm
.macro T a,b,c
sub x\a,x\b,x\c
.endm
.macro Yd a,b,c
subs x\a,x\b,x\c
.endm
.macro M a,b,c
mul x\a,x\b,x\c
.endm
.macro R a,b,c
umulh x\a,x\b,x\c
.endm
.macro JZ a,b
ldr x\a,[sp,#\b]
.endm
.macro YC a,b,c
ldp x\a,x\b,[sp,#\c]
.endm
.macro z a,b,c
stp x\a,x\b,[sp,#\c]
.endm
.macro Yj a,b,c
ldr x\a,[x\b,x\c,lsl #3]
.endm
.macro t a,b,c
add x\a,x\b,#\c
.endm
.macro T5 a,b,c
subs x\a,x\b,#\c
.endm
.macro L a,b,c,d
add x\a,x\b,x\c,lsl #\d
.endm
.macro U i,j,k
ldr x\i,[x\j,#\k]
.endm
.macro X i,j,k
J \i,\j
b.lo \k
.endm
.macro e i,j,k,l
L \i,\j,\k,\l
.endm
.macro x i,j,k,l
YU \i,\j
Q \k,\i
gA \i,\j,\l
Q \k,\i
.endm
.macro J2 i,j
t \i,\i,\j
.endm
.macro Jx i,j,k,l,o
Q \i,\j
Q \i,\k
Q \i,\l
Q \i,\o
.endm
.macro Jy i,j,k,l
YS \i,\j
Q \k,\i
YS \l,\j
Q \k,\l
.endm
.macro J0 i,j
mov x\i,#\j
.endm
.macro JN i,j,k,l
Y3 \i,\j
Y3 \j,\k
Y3 \k,\l
.endm
.macro JW i,j,k,l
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
.macro T6
YH
.endm
.macro YE
R0 0,1,15,16
stp x0,x1,[x8,#-16]!
.endm
.macro AR i,j,k,l
stp x\i,x\j,[x\k],#\l
.endm
.macro Y5 i,j
adr x\i,\j
b emit_direct_flush
.endm
.macro Jr i,j
Yd \i,\i,\j
.endm
.macro v i,j
Y4 \i
Y4 \j
.endm
.macro g i,j,k
str x\i,[x\j,#\k]
.endm
.macro Yt
A8 19,20
H 20,28
A8 21,29
A8 22,29
H 24,4
H 25,13
.endm
.macro c i,j
str x\i,[x\j]
.endm
.macro Yv
E 2,10
E 3,11
E 4,12
E 5,13
E 6,14
E 7,15
.endm
.macro Yw
ldp x15,x16,[x19],#16
H 15,24
H 16,24
blr x22
.endm
.macro Y i,j,k
T \i,\j,\k
.endm
.macro gE i,j,k
M \i,\j,\k
.endm
.macro Yf
O 0,19,64
Jx 21,0,1,2,3
Jx 21,4,5,6,7
.endm
.macro y i,j
asr x\i,x\i,#\j
.endm
.macro Yn
V 7
A6 0,13,64
.endm
.macro Q i,j
staddb w\i,[x\j]
.endm
.macro O i,j,k
ld64b x\i,[x\j]
t \j,\j,\k
.endm
.macro E i,j
orr x\i,x\i,x\j
.endm
.macro q
ldadd x1,x0,[x2]
ldr x3,[x5]
c 3,0
.endm
.macro Ae a,b,c,d,e,f,g
T \a,\a,\b
ldadd x\c,x\d,[x\a]
A \e,\a,\f
ldadd x\c,x\d,[x\e]
I \g,\e,\f
.endm
.macro a i,j,k,l
A \i,\j,\k
T \l,\j,\k
.endm
.macro A6 i,j,k
st64b x\i,[x\j]
t \j,\j,\k
.endm
.macro D i,j
ldr x\i,[x\j]
.endm
.macro Jo i,j,k,l
ldp x\i,x\j,[x\k,#\l]
.endm
.macro Af
M 2,0,1
T 2,3,2
M 1,1,2
.endm
.macro R0 i,j,k,l
ldp x\i,x\j,[x\k],#\l
.endm
.macro F i,j,k
YC \i,\j,\k
.endm
.macro H i,j
A \i,\i,\j
.endm
.macro h i,j,k,l
A \i,\j,\k
T \i,\i,\l
.endm
.macro YX i,j,k,l
ldr x\i,[x\j,x\k,lsl #\l]
.endm
.macro E8 i,j,k
madd x\i,x\j,x\k,x\i
.endm
.macro gC i,j,k
str x\i,[x\j],#\k
.endm
.macro J i,j
cmp x\i,x\j
.endm
.macro W i,j
mov x\i,x\j
.endm
.macro w i,j,k,l
I \i,\i,\j
adc x\k,x\k,x\l
.endm
.macro JF i,j,k
ldr x\i,[x\j],#\k
.endm
.macro QB a,b,c,d,e,f
ldadd x\a,x\b,[x\c]
c \d,\b
ldadd x\a,x\b,[x\e]
c \f,\b
.endm
.macro n i,j,k
A \i,\j,\k
.endm
.macro YS i,j
A \i,\j,\i
.endm
.macro YU i,j
add x\i,x\i,w\j,uxtw
.endm
.macro YA
L 2,2,26,1
L 5,5,27,1
.endm
.macro JD i,j
T5 \i,\i,\j
.endm
.macro A8 i,j
T \i,\i,\j
.endm
.macro gA i,j,k
add x\i,x\i,x\j,lsr #\k
.endm
.macro YM i,j,k
sub x\i,x\i,x\j,lsl #\k
.endm
.macro YZ i,j,k
ldp x\i,x\j,[x\k]
.endm
.macro JA i,j,k
z \i,\j,\k
.endm
.macro Jv i,j,k
Yd \i,\j,\k
.endm
.macro u i,j
JZ \i,\j
.endm
.macro YR
bfi w6,w14,#23,#3
ldr x8,[x10,w6,sxtw #3]
.endm
.macro YK i,j
T5 \i,\i,\j
.endm
.macro Za
st64b x20,[x14]
J2 14,64
AR 28,29,15,16
YK 17,1
.endm
.macro Yb
p 0,16
J2 16,64
p 20,14
YZ 28,29,15
.endm
.macro J3 i
G \i,\i,\i
.endm
.macro J4 i,j,k
z \i,\j,\k
.endm
.macro J5 i,j,k
YC \i,\j,\k
.endm
.macro QD o,i,b,j,k
\o x8,\i,x19
\o x9,\b,x19
\o x10,\j,x19
\o x11,\k,x19
.endm
.macro QR a,b,c,d,e,f,g,h,i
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
.macro YQ a,c
W \a,\c
.endm
.macro Zu a,c,e,f
YQ \a,\c
YQ \e,\f
.endm
.macro YO a,c
cmp x\a,#\c
.endm
.macro Zl a
sub sp,sp,#\a
.endm
.macro Jk a
b.ne \a
.endm
.text
.macro JE a,p,i
ldrh w\a,[x\p,x\i,lsl #1]
.endm
.macro A5 a,b,c
R \a,\b,\c
.endm
.macro YY a,i
YO \a,\i
.endm
.macro s a,b,p,o
Jo \a,\b,\p,\o
.endm
.macro P a,b,o
YC \a,\b,\o
.endm
.macro C a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro Y4 i
.La0_\i:
I 0,7,20
b.mi .Lb0_\i
.Ln0_\i:
V 0
.La1_\i:
I 1,0,20
b.mi .Lb1_\i
.Ln1_\i:
V 1
.La2_\i:
I 2,1,20
b.mi .Lb2_\i
.Ln2_\i:
V 2
.La3_\i:
I 3,2,20
b.mi .Lb3_\i
.Ln3_\i:
V 3
.La4_\i:
I 4,3,20
b.mi .Lb4_\i
.Ln4_\i:
V 4
.La5_\i:
I 5,4,20
b.mi .Lb5_\i
.Ln5_\i:
V 5
.La6_\i:
I 6,5,20
b.mi .Lb6_\i
.Ln6_\i:
V 6
.La7_\i:
I 7,6,20
b.mi .Lb7_\i
.Ln7_\i:
YI
.endm
.macro Y3 i,j
.Lb0_\i:
J8 0,1,2
b.pl .Ln2_\i
.Lb2_\i:
J8 2,3,4
b.pl .Ln4_\i
.Lb4_\i:
J8 4,5,6
b.pl .Ln6_\i
.Lb6_\i:
T 6,6,12
V 6
A 7,6,20
YI
I 0,7,20
b.pl .Ln0_\j
.endm
.macro Y2 i,j
.Lb1_\i:
J8 1,2,3
b.pl .Ln3_\i
.Lb3_\i:
J8 3,4,5
b.pl .Ln5_\i
.Lb5_\i:
J8 5,6,7
b.pl .Ln7_\i
.Lb7_\i:
T 7,7,12
YI
A 0,7,20
V 0
I 1,0,20
b.pl .Ln1_\j
.endm
.macro r i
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
.macro AF a,b,c,d,e,f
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
U 12,30,176
Jd 7,12,0
AF 11,10,2368,3862,20,3860
Y0 10,2368,112,.Ltop_11,3860,20
Y1 10,112
JZ 12,120
s 13,14,30,176
Jd 7,13,0
Z 14,12
AF 10,9,2112,3860,18,3858
Y0 9,2112,104,.Ltop_10,3858,18
Y1 9,104
P 12,13,112
s 14,15,30,176
Jd 7,14,0
Z 15,12
U 14,30,192
Z 14,13
AF 9,8,1856,3858,16,3856
Y0 8,1856,96,.Ltop_9,3856,16
Y1 8,96
P 12,13,104
JZ 14,120
Y7 15,19,30,176,7,0,12,192,13,14
AF 8,7,1600,3856,14,3854
Y0 7,1600,88,.Ltop_8,3854,14
Y1 7,88
P 12,13,96
P 14,15,112
Y7 19,20,30,176,7,0,12,192,13,14
U 19,30,208
Z 19,15
AF 7,6,1344,3854,12,3852
Y0 6,1344,80,.Ltop_7,3852,12
Y1 6,80
P 12,13,88
P 14,15,104
JZ 19,120
Y7 20,21,30,176,7,0,12,192,13,14
s 20,21,30,208
Z 20,15
Z 21,19
AF 6,5,1088,3852,10,3850
Y0 5,1088,72,.Ltop_6,3850,10
Y1 5,72
P 12,13,80
P 14,15,96
P 19,20,112
Y7 21,22,30,176,7,0,12,192,13,14
s 21,22,30,208
Z 21,15
Z 22,19
U 21,30,224
Z 21,20
AF 5,4,832,3850,8,3848
Y0 4,832,64,.Ltop_5,3848,8
Y1 4,64
s 12,13,30,80
s 14,15,30,128
madd x12,x0,x14,x12
madd x13,x0,x15,x13
d 12,13,30,-240
A5 12,6,9
Yj 13,16,12
A 0,2,11
T 0,0,13
asr x0,x0,#32
A 1,2,10
A 1,1,13
asr x1,x1,#32
J 0,1
b.gt .Ltop_4
d 1,2,30,-224
P 20,21,64
P 22,23,80
P 24,25,96
P 3,5,112
t 19,30,192
p 8,19
.macro K
mneg x7,x8,x20
C 7,9,21,7
C 7,10,22,7
C 7,11,23,7
C 7,12,24,7
C 7,13,25,7
C 7,14,3,7
C 7,15,5,7
.endm
K
d 6,7,30,-304
add x30,sp,#512
JZ 11,8
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3848]
add x11,sp,#6,lsl #12
L 11,11,9,11
JE 10,11,10
strh w10,[sp,#3846]
t 19,30,192
p 8,19
K
t 19,30,256
p 8,19
Jd 4,8,20
C 4,9,21,4
C 4,10,22,4
C 4,11,23,4
C 4,12,24,4
C 4,13,25,4
C 4,14,3,4
C 4,15,5,4
d 7,4,30,40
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
Zc
subs x6,x6,x3
b.lo .Ltop_3
ldr x23,[x30,#64]
C 2,8,0,7
C 7,11,0,9
C 4,23,0,10
stp x6,x7,[sp,#336]
U 9,30,72
str x4,[sp,#376]
Jo 10,11,30,80
Jo 20,21,30,128
E8 10,0,20
E8 11,0,21
JA 10,11,384
A5 10,6,9
YX 11,16,10,3
Jo 8,9,30,64
h 0,2,9,11
y 0,32
n 1,2,8
H 1,11
y 1,32
J 0,1
b.gt .Ltop_3
JA 1,2,304
u 11,8
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3846]
add x11,sp,#4,lsl #12
add x11,x11,x9,lsl #11
JE 10,11,10
strh w10,[sp,#3844]
F 11,12,128
J0 1,8
u 10,408
b .Lent_2
//@end
//@seg top_2
seg_top_2:
.Ltop_2:
u 0,16
F 14,2,304
J2 0,1
J 0,14
b.gt .Ltop_3
ldrh w9,[sp,#3844]
add x7,sp,#4,lsl #12
JE 9,7,9
strh w9,[sp,#3844]
//@end
//@seg body_2
seg_body_2:
.Lent_2:
str x0,[sp,#16]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
F 4,5,320
Jr 3,4
Zc
F 6,7,336
Jr 6,3
b.lo .Ltop_2
F 8,9,352
C 2,8,0,7
F 8,21,368
C 21,8,0,21
A5 7,6,9
YX 5,16,7,3
F 8,9,272
h 14,2,9,5
y 14,32
n 3,2,8
H 3,5
y 3,32
J 14,3
b.gt .Ltop_2
F 8,9,208
Y 23,3,14
madd x7,x23,x8,x9
add x19,x6,x7,lsr #32
subs x3,x2,x14,lsl #32
cneg x4,x3,mi
lsr x4,x4,#13
mul x4,x4,x4
F 8,9,224
A5 4,4,8
A8 19,4
F 8,30,240
sub x5,x8,x3,lsl #1
gE 7,5,9
smulh x8,x5,x9
extr x20,x8,x7,#32
C 7,29,14,21
F 8,9,256
n 21,7,8
n 22,7,9
F 24,25,384
F 3,4,432
E8 24,0,3
E8 25,0,4
F 4,13,160
E8 24,14,4
E8 25,14,13
ldr x8,[sp,#8]
ldrb w9,[x8,w14,sxtw]
ldrh w3,[sp,#3844]
add x8,sp,#2,lsl #12
add x8,x8,x9,lsl #11
JE 14,8,3
str w14,[sp,#192]
//@end
//@seg k0_body
seg_k0_body:
.Lc:
F 10,15,176
ldr w14,[sp,#192]
JE 14,15,14
str w14,[sp,#192]
u 13,168
tbnz x19,#63,.Lt
A5 8,19,30
ldr x8,[x16,x8,lsl #3]
Y 6,21,8
y 6,32
n 7,22,8
y 7,32
Jv 0,7,6
b.lt .Lt
madd x2,x6,x26,x24
madd x5,x6,x27,x25
Yt
JD 23,1
//@end
.ifdef FP_TEST
AR 2,5,15,16
AR 6,7,15,16
.endif
.L01:
//@seg wheel_disp4
wheel_disp4:
YR
ldr x9,[x8,w0,uxtw #3]
br x9
//@end
//@seg k0_back
seg_k0_back:
.L02:
b.pl .Lc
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
JA 10,14,496
.LK:
add x7,x2,x26,lsl #7
e 8,5,27,7
JA 7,8,448
sub x7,x0,#128
add x8,x6,#128
JA 7,8,464
YR
U 9,8,6248
blr x9
F 10,14,496
F 2,5,448
F 0,6,464
YY 0,127
b.hi .LK
u 30,488
YY 23,0
b wheel_disp4
//@end
//@seg k0_skip
seg_k0_skip:
.Lt:
Yt
JD 23,1
T6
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
H 2,26
H 5,27
//@end
//@seg emit9_step1
emit9_step1:
q
tbnz x0,#15,.Lf
.Ld:
H 2,26
H 5,27
//@end
//@seg emit9_step2
emit9_step2:
q
tbnz x0,#15,.LL
.LM:
YA
//@end
//@seg emit9_step3
emit9_step3:
q
tbnz x0,#15,.LZ
.L00:
H 2,16
H 5,17
//@end
//@seg emit9_last
emit9_last:
q
tbnz x0,#15,.Le
//@end
.L2:
T6
//@seg wheel_skip2_stub
wheel_skip2_stub:
YA
//@end
//@seg emit8_step1
emit8_step1:
q
H 2,26
H 5,27
//@end
//@seg emit8_step2
emit8_step2:
q
YA
//@end
//@seg emit8_step3
emit8_step3:
q
H 2,16
H 5,17
//@end
//@seg emit8_last
emit8_last:
q
//@end
T6
//@seg emit8_apply
e8_sync_apply:
W 19,28
n 20,19,11
lsr x10,x11,#6
e 12,19,10,6
and x11,x10,#255
sub x13,x26,x11,lsl #5
YM 13,11,3
br x13
e8_apply:
.rept 256
Yf
.endr
e8_apply_end:
J 19,12
b.lo e8_apply
Y 14,20,19
Y 13,27,14
br x13
.rept 7
JF 0,19,8
Q 21,0
.endr
e8_sync_ret:
ret
//@end
//@seg emit_fl_s1
.Lf:
Y5 9,.Ld
//@end
.LL:
Y5 9,.LM
.LZ:
Y5 9,.L00
.Le:
Y5 9,.L2
.L04:
.L05:
.L06:
.L07:
T6
.altmacro
.macro N a
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
.if \a == 1
A 2,2,26
A 5,5,27
.elseif \a == 2
L 2,2,26,1
L 5,5,27,1
.elseif \a == 3
A 2,2,16
A 5,5,17
.endif
.endm
.macro E9 a,b
ldadd x1,x0,[x2]
D 3,5
c 3,0
tbnz x0,#15,.Lfl_g_\b
.Lct_g_\b:
.if \a == 1
A 2,2,26
A 5,5,27
.elseif \a == 2
L 2,2,26,1
L 5,5,27,1
.elseif \a == 3
A 2,2,16
A 5,5,17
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
A 2,2,26
A 5,5,27
.elseif \i == 2
L 2,2,26,1
L 5,5,27,1
.endif
.if \j == 0
.rept \k - 1
N 1
.endr
.elseif \j == 3
.rept \k - 1
N 3
.endr
.elseif \j == 1
.set _k,0
.rept \k - 1
.if (((\k - 1) - _k) & 1) == 1
N 1
.else
N 2
.endif
.set _k,_k + 1
.endr
.elseif \j == 2
.set _k,0
.rept \k - 1
.if (((\k - 1) - _k) & 1) == 1
N 2
.else
N 1
.endif
.set _k,_k + 1
.endr
.endif
N 0
YH
.endm
.set _gid,0
.macro T2 sk,pat,nk
e9_s\sk\()_p\pat\()_k\nk:
.set _s0,_gid
.if \sk == 1
A 2,2,26
A 5,5,27
.elseif \sk == 2
L 2,2,26,1
L 5,5,27,1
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
YH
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
A 2,2,26
A 5,5,27
.elseif \i == 2
L 2,2,26,1
L 5,5,27,1
.endif
.if \j == 0
.rept \k - 1
N 1
.endr
.elseif \j == 3
.rept \k - 1
N 3
.endr
.elseif \j == 1
.set _k,0
.rept \k - 1
.if (((\k - 1) - _k) & 1) == 1
N 1
.else
N 2
.endif
.set _k,_k + 1
.endr
.elseif \j == 2
.set _k,0
.rept \k - 1
.if (((\k - 1) - _k) & 1) == 1
N 2
.else
N 1
.endif
.set _k,_k + 1
.endr
.endif
N 0
ret
.endm
.macro T4 sk,pat,nk
c9_s\sk\()_p\pat\()_k\nk:
.set _s0,_gid
.if \sk == 1
A 2,2,26
A 5,5,27
.elseif \sk == 2
L 2,2,26,1
L 5,5,27,1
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
cbz x7,.La
J0 7,4089
u 8,480
g 7,3,8
g 8,3,16
stp x28,x30,[sp,#-16]!
W 0,3
u 28,416
bl e9_spill_push
ldp x28,x30,[sp],#16
br x9
.La:
add x0,x3,#64
c 0,2
br x9
//@end
//@seg lat_apply_page
apply_page:
YZ 11,21,28
add x19,x28,#56
e 20,19,11,3
cbz x11,.Lu
lsr x10,x11,#3
and x11,x10,#127
e 12,19,10,6
adr x13,apply_end
YM 13,11,5
YM 13,11,3
br x13
//@end
//@seg lat_apply
apply:
.rept 128
Yf
.endr
apply_end:
J 19,12
b.lo apply
J 19,20
b.hs .Lu
.L16:
JF 0,19,8
Q 21,0
X 19,20,.L16
.Lu:
W 4,19
ret
//@end
//@seg x16_bfi_copy
x16_bfi_copy:
.rept 16
O 0,15,64
A6 0,25,64
.endr
copy_end:
J 15,16
b.lo x16_bfi_copy
tbz x11,#2,.Lcp_s2
YE
YE
.Lcp_s2:
tbz x11,#1,.L15
YE
.L15:
tbz x11,#0,copy_ret
JF 0,15,8
str x0,[x8,#-8]!
copy_ret:
ret
//@end
//@seg x16_nobfi_pos
seg_x16_nobfi_pos:
.L13:
.rept 16
O 0,22,64
Jy 0,10,19,1
Jy 2,10,19,3
Jy 4,10,19,5
Jy 6,10,19,7
.endr
.L14:
X 22,23,.L13
//@end
//@seg init4_u8
init4_u8:
.rept 4
A6 0,20,64
.endr
J 20,28
b.lo init4_u8
ret
//@end
//@seg init8_u8
init8_u8:
.rept 64
A6 0,20,64
.endr
J 20,28
b.lo init8_u8
ret
//@end
//@seg scan8_u8
scan8_u8:
O 0,20,64
.rept 63
O 8,20,64
E 0,8
E 1,9
Yv
.endr
E 0,1
E 2,3
E 4,5
E 6,7
E 0,2
E 4,6
E 0,4
tst x0,x19
b.ne .L0W
J 20,28
b.lo scan8_u8
ret
.L0W:
ret
//@end
//@seg b1_apply
b1_apply:
.rept 1024
O 0,15,64
Jx 29,0,1,2,3
Jx 29,4,5,6,7
.endr
b1_apply_end:
J 15,12
b.lo b1_apply
Y 10,16,15
adr x9,b1_sync_ret
A8 9,10
br x9
.rept 7
JF 0,15,8
Q 29,0
.endr
b1_sync_ret:
br x28
//@end
//@seg delta_b1_copy
delta_b1_copy:
.rept 4
O 0,15,64
A6 0,25,64
.endr
delta_b1_copy_end:
J 15,16
b.lo delta_b1_copy
ret
//@end
//@seg delta_b1_copy_tail
delta_b1_copy_tail:
Y 14,9,15
tbz x14,#5,1f
R0 0,1,15,16
AR 0,1,25,16
R0 2,3,15,16
AR 2,3,25,16
1:
tbz x14,#4,2f
R0 0,1,15,16
AR 0,1,25,16
2:
tbz x14,#3,3f
JF 0,15,8
gC 0,25,8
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
O 0,19,64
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
J 19,20
b.lo delta_b1_apply
ret
//@end
//@seg delta_b1_apply_tail
delta_b1_apply_tail:
J 19,9
b.hs .Lg
.L0U:
ldr w0,[x19],#4
YU 22,0
Q 21,22
X 19,9,.L0U
.Lg:
ret
//@end
//@seg inv64_odd
inv64_odd:
mov x1,#1
J0 3,2
Af
Af
Af
Af
Af
Af
ret
//@end
.macro S
ret
ret
ret
.endm
S
S
S
S
S
S
S
ret
//@seg desc_zero16
seg_desc_zero16:
.L0x:
.rept 16
A6 2,0,64
.endr
X 0,1,.L0x
//@end
ret
//@seg desc_scan8_u8
seg_desc_scan8_u8:
.Lj:
O 2,0,64
.rept 3
O 10,0,64
Yv
E 8,16
E 9,17
.endr
E 2,3
E 4,5
E 6,7
E 8,9
E 2,4
E 6,8
E 2,6
tst x2,x19
b.ne .Li
X 0,1,.Lj
//@end
.Li:
ret
//@seg desc_sieve_hit8
seg_desc_sieve_hit8:
O 8,5,64
r x8
r x9
r x10
r x11
r x12
r x13
r x14
r x15
//@end
.L1:
S
.rept 4
ldr x5,[x6],#8
M 10,0,5
M 11,1,5
M 12,2,5
M 13,3,5
M 14,4,5
I 15,15,10
G 16,16,11
G 17,17,12
G 27,27,13
G 19,19,14
adcs x20,x20,xzr
adc x21,xzr,xzr
R 10,0,5
R 11,1,5
R 12,2,5
R 13,3,5
R 14,4,5
I 16,16,10
G 17,17,11
G 27,27,12
G 19,19,13
G 20,20,14
adc x21,x21,xzr
M 9,15,7
M 10,9,22
M 11,9,23
M 12,9,24
M 13,9,25
M 14,9,26
adds xzr,x15,x10
G 15,16,11
G 16,17,12
G 17,27,13
G 27,19,14
adcs x19,x20,xzr
adc x20,x21,xzr
R 10,9,22
R 11,9,23
R 12,9,24
R 13,9,25
R 14,9,26
I 15,15,10
G 16,16,11
G 17,17,12
G 27,27,13
G 19,19,14
adc x20,x20,xzr
.endr
//@seg list_p1
seg_list_p1:
.Lv:
v 0,1
v 2,3
v 4,5
v 6,7
v 8,9
v 10,11
v 12,13
v 14,15
X 13,14,.Lv
ret
JN 0,1,2,3
JN 3,4,5,6
JN 6,7,8,9
JN 9,10,11,12
JN 12,13,14,15
.Lb0_15:
Ae 0,12,22,zr,1,20,2
b.pl .Ln2_15
.Lb2_15:
Ae 2,12,22,zr,3,20,4
b.pl .Ln4_15
.Lb4_15:
Ae 4,12,22,zr,5,20,6
b.pl .Ln6_15
.Lb6_15:
A8 6,12
ldadd x22,xzr,[x6]
n 7,6,20
Yn
X 13,14,.Lv
ret
JW 0,1,2,3
JW 3,4,5,6
JW 6,7,8,9
JW 9,10,11,12
JW 12,13,14,15
.Lb1_15:
Ae 1,12,22,zr,2,20,3
b.pl .Ln3_15
.Lb3_15:
Ae 3,12,22,zr,4,20,5
b.pl .Ln5_15
.Lb5_15:
Ae 5,12,22,zr,6,20,7
b.pl .Ln7_15
.Lb7_15:
A8 7,12
Yn
J 13,14
b.hs .LY
n 0,7,20
ldadd x22,xzr,[x0]
adds x1,x0,x20
b.pl .Ln1_0
b .Lb1_0
.LY:
ret
//@end
//@seg list_b1_p2
seg_list_b1_p2:
.Lk:
.rept 32
O 0,19,64
O 8,20,64
QB 22,16,0,8,1,9
QB 22,16,2,10,3,11
QB 22,16,4,12,5,13
QB 22,16,6,14,7,15
.endr
X 19,21,.Lk
ret
//@end
//@seg bcast_ls64
seg_bcast_ls64:
.LX:
.rept 16
O 0,19,64
A6 0,20,64
.endr
X 19,21,.LX
ret
//@end
//@seg b1_row_sec
seg_b1_row_sec:
W 23,30
JD 21,16
b.lo .LW
.LV:
.rept 16
Yw
.endr
JD 21,16
b.hs .LV
.LW:
J2 21,16
cbz x21,.LU
.Lm:
Yw
JD 21,1
b.ne .Lm
.LU:
ret x23
//@end
//@seg e8_owner_drain
.global e8_owner_drain
e8_owner_drain:
D 20,22
Jv 11,20,23
b.eq .LT
c 23,22
W 28,23
b e8_sync_apply
.LT:
ret
//@end
//@seg e9_spill_push
.global e9_spill_push
e9_spill_push:
stp x12,x13,[sp,#-16]!
U 12,0,24
U 13,28,8
add x13,x13,x12,lsl #3
D 12,13
g 12,0,32
c 0,13
U 12,0,24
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
Jv 11,20,25
b.eq .LR
.LS:
sub sp,sp,#32
JA 29,30,0
str x21,[sp,#16]
cbz x15,.LQ
g zr,22,0
W 29,15
.LP:
add x28,x29,#8
ldr x29,[x29,#32]
bl apply_page
cbnz x29,.LP
.LQ:
D 20,24
and x11,x20,#65535
Y 23,20,11
J2 23,64
Jv 11,20,23
b.eq .LO
u 21,16
W 28,23
bl e8_sync_apply
.LO:
c 25,24
F 29,30,0
add sp,sp,#32
.LR:
ret
//@end
S
S
S
//@seg desc_apply_neg
.globl desc_apply_neg
desc_apply_neg:
eor x0,x0,#1
staddb w21,[x0]
//@end
//@seg tgcsr_ext32_loop
.macro m a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro Y9 a,c
lsr x\a,x\a,#\c
.endm
.macro YP a,c
cmp x\a,x\c
.endm
.p2align 4
.globl _tgcsr_ext32_loop
_tgcsr_ext32_loop:
cbz x1,.Lo
Zl 112
stp x2,x3,[sp]
J4 19,20,16
J4 21,22,32
J4 23,24,48
J4 25,26,64
J4 27,28,80
J4 29,30,96
Zu 12,0,13,1
.Lw:
ldr x9,[x12],#8
ldp x14,x16,[sp]
and x19,x9,#255
Y9 9,8
add x16,x16,x9,lsl #10
add x15,x14,#1024
J0 17,16
YO 19,4
b.hi .Lx
.LqF:
Yb
.rept 2
adds x0,x0,x0
J3 1
J3 2
J3 3
adds x4,x4,x4
J3 5
J3 6
J3 7
.endr
QR x20,x21,x22,x23,x28,x0,x1,x2,x3
QR x24,x25,x26,x27,x29,x4,x5,x6,x7
Za
Jk .LqF
YK 13,1
Jk .Lw
b .LqE
.Lx:
Yb
QD mul,x0,x1,x2,x3
QR x20,x21,x22,x23,x28,x8,x9,x10,x11
QD umulh,x0,x1,x2,x3
T7 x21,x22,x23,x28
QD mul,x4,x5,x6,x7
QR x24,x25,x26,x27,x29,x8,x9,x10,x11
QD umulh,x4,x5,x6,x7
T7 x25,x26,x27,x29
Za
Jk .Lx
YK 13,1
Jk .Lw
.LqE:
J5 29,30,96
J5 27,28,80
J5 25,26,64
J5 23,24,48
J5 21,22,32
J5 19,20,16
add sp,sp,#112
.Lo:
ret
//@end
.global s2_wf_upper_step
s2_wf_upper_step:
m 3,4,0,0
J2 3,1
YP 3,4
b.gt .Lh
g 3,0,0
m 5,6,0,16
subs x7,x5,x3,lsl #32
cneg x7,x7,mi
Jr 7,6
csel x7,x7,xzr,hi
Y9 7,13
M 7,7,7
m 8,9,0,32
A5 7,7,8
Jr 9,7
b.lo .Lh
m 10,11,0,48
C 10,11,3,10
m 11,12,0,64
R 13,9,11
clz x14,x13
lsl x13,x13,x14
Y9 13,53
orr x13,x13,x14,lsl #11
Yj 13,1,13
U 14,0,80
A 15,10,12
T 15,15,13
y 15,32
A 14,10,14
A 14,14,13
y 14,32
YP 15,14
b.gt .Lh
m 5,6,0,88
m 7,8,0,104
madd x5,x3,x7,x5
madd x6,x3,x8,x6
d 15,14,0,120
d 9,10,0,136
d 5,6,0,152
J0 0,1
ret
.Lh:
J0 0,0
ret
.noaltmacro
.noaltmacro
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
W 23,30
T5 21,21,64
b.lo .L21
.align 4
.L18:
.rept 64
f
.endr
T5 21,21,64
b.hs .L18
.L21:
t 21,21,64
adr x12,.L2b
sub x12,x12,x21,lsl #4
br x12
.rept 63
f
.endr
.L2b:
ret x23
.macro Y6 a,b,c,d
m \a,\b,\c,\d
.endm
.macro YG a,b
G \a,\a,\b
.endm
.macro J7 a,b
W \a,\b
.endm
.macro i
z 19,20,16
z 21,22,32
z 23,24,48
z 25,26,64
z 27,28,80
.endm
.macro gF a,b
I \a,\a,\b
.endm
.macro gG a,b
adc x\a,x\a,x\b
.endm
.macro j
J7 19,0
J7 20,1
J7 21,2
J7 22,3
.endm
.macro Zt a,b,c
ldr x\a,[x\b,#\c]
.endm
.macro gw a,b,c,d,e,f
Y6 \a,\b,\c,\d
YG \e,\a
YG \f,\b
.endm
.macro o
Y6 5,6,30,160
gF 0,5
YG 1,6
gw 5,6,30,176,2,3
Zt 5,30,192
gG 4,5
.endm
.macro k
Y6 5,6,1,0
Y6 14,15,2,0
.endm
.macro l
J7 2,22
J7 3,23
bl .Lw8
.endm
.p2align 4
