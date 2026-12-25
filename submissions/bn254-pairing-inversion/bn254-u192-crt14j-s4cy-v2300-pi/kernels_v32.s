.arch armv8.7-a+ls64
.macro E i,j,k
ldr x\i,[x\j,#\k]
.endm
.macro F i,j,k
J8 \i,\j
b.lo \k
.endm
.macro e i,j,k,l
add x\i,x\j,x\k,lsl #\l
.endm
.macro x i,j,k,l
Jx \i,\j
U \k,\i
JD \i,\j,\l
U \k,\i
.endm
.macro W i,j
add x\i,x\i,#\j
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
K_LPBE \i,\j
K_LPBE \j,\k
K_LPBE \k,\l
.endm
.macro Y7 i,j,k,l
K_LPBO \i,\j
K_LPBO \j,\k
K_LPBO \k,\l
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
.macro r i,j
subs x\i,x\i,#\j
.endm
.macro J2 i,j,k,l
stp x\i,x\j,[x\k],#\l
.endm
.macro Yj i,j
adr x\i,\j
b emit_direct_flush
.endm
.macro J5 i,j
subs x\i,x\i,x\j
.endm
.macro u i,j
K_LPA \i
K_LPA \j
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
.macro Y i,j,k
sub x\i,x\j,x\k
.endm
.macro Z i,j,k
mul x\i,x\j,x\k
.endm
.macro YG i
adcs x\i,x\i,x\i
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
.macro YX i,j,k
stp x\i,x\j,[sp,#\k]
.endm
.macro YY i,j,k
ldp x\i,x\j,[sp,#\k]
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
add x\j,x\j,#\k
.endm
.macro C i,j
orr x\i,x\i,x\j
.endm
.macro J3
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
.endm
.macro J4 i,l,o,m0,m1,j,k
sub x\i,x\i,x\l
ldadd x\o,x\m0,[x\i]
add x\m1,x\i,x\j
ldadd x\o,x\m0,[x\m1]
adds x\k,x\m1,x\j
.endm
.macro a i,j,k,l
add x\i,x\j,x\k
sub x\l,x\j,x\k
.endm
.macro n i,j,k
st64b x\i,[x\j]
add x\j,x\j,#\k
.endm
.macro D i,j
ldr x\i,[x\j]
.endm
.macro G i,j,k,l
ldp x\i,x\j,[x\k,#\l]
.endm
.macro Jd
mul x2,x0,x1
sub x2,x3,x2
mul x1,x1,x2
.endm
.macro V i,j,k,l
ldp x\i,x\j,[x\k],#\l
.endm
.macro N i,j,k
ldp x\i,x\j,[sp,#\k]
.endm
.macro Q i,j
csel x\i,x\j,x\i,hs
.endm
.macro J7 i,j
add x\i,x\i,x\j
.endm
.macro h i,j,k,l
add x\i,x\j,x\k
sub x\i,x\i,x\l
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
adds x\i,x\i,x\j
adc x\k,x\k,x\l
.endm
.macro M i,j,k
ldr x\i,[x\j],#\k
.endm
.macro Jr i,k,l,o,m0,j
ldadd x\i,x\k,[x\l]
str x\o,[x\k]
ldadd x\i,x\k,[x\m0]
str x\j,[x\k]
.endm
.macro H i,j,k
add x\i,x\j,x\k
.endm
.macro Jv i,j
add x\i,x\j,x\i
.endm
.macro Jx i,j
add x\i,x\i,w\j,uxtw
.endm
.macro Jy
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
.endm
.macro JA i,j
subs x\i,x\i,#\j
.endm
.macro JE i,j
sub x\i,x\i,x\j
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
stp x\i,x\j,[sp,#\k]
.endm
.macro JF i,j,k
subs x\i,x\j,x\k
.endm
.macro s i,j
ldr x\i,[sp,#\j]
.endm
.macro JN
bfi w6,w14,#23,#3
ldr x8,[x10,w6,sxtw #3]
.endm
.text
.macro K_LPA i
.La0_\i:
adds x0,x7,x20
b.mi .Lb0_\i
.Ln0_\i:
ldadd x22,xzr,[x0]
.La1_\i:
adds x1,x0,x20
b.mi .Lb1_\i
.Ln1_\i:
ldadd x22,xzr,[x1]
.La2_\i:
adds x2,x1,x20
b.mi .Lb2_\i
.Ln2_\i:
ldadd x22,xzr,[x2]
.La3_\i:
adds x3,x2,x20
b.mi .Lb3_\i
.Ln3_\i:
ldadd x22,xzr,[x3]
.La4_\i:
adds x4,x3,x20
b.mi .Lb4_\i
.Ln4_\i:
ldadd x22,xzr,[x4]
.La5_\i:
adds x5,x4,x20
b.mi .Lb5_\i
.Ln5_\i:
ldadd x22,xzr,[x5]
.La6_\i:
adds x6,x5,x20
b.mi .Lb6_\i
.Ln6_\i:
ldadd x22,xzr,[x6]
.La7_\i:
adds x7,x6,x20
b.mi .Lb7_\i
.Ln7_\i:
ldadd x22,xzr,[x7]
st64b x0,[x13]
add x13,x13,#64
.endm
.macro K_LPBE i,j
.Lb0_\i:
sub x0,x0,x12
ldadd x22,xzr,[x0]
add x1,x0,x20
ldadd x22,xzr,[x1]
adds x2,x1,x20
b.pl .Ln2_\i
.Lb2_\i:
sub x2,x2,x12
ldadd x22,xzr,[x2]
add x3,x2,x20
ldadd x22,xzr,[x3]
adds x4,x3,x20
b.pl .Ln4_\i
.Lb4_\i:
sub x4,x4,x12
ldadd x22,xzr,[x4]
add x5,x4,x20
ldadd x22,xzr,[x5]
adds x6,x5,x20
b.pl .Ln6_\i
.Lb6_\i:
sub x6,x6,x12
ldadd x22,xzr,[x6]
add x7,x6,x20
ldadd x22,xzr,[x7]
st64b x0,[x13]
add x13,x13,#64
adds x0,x7,x20
b.pl .Ln0_\j
.endm
.macro K_LPBO i,j
.Lb1_\i:
sub x1,x1,x12
ldadd x22,xzr,[x1]
add x2,x1,x20
ldadd x22,xzr,[x2]
adds x3,x2,x20
b.pl .Ln3_\i
.Lb3_\i:
sub x3,x3,x12
ldadd x22,xzr,[x3]
add x4,x3,x20
ldadd x22,xzr,[x4]
adds x5,x4,x20
b.pl .Ln5_\i
.Lb5_\i:
sub x5,x5,x12
ldadd x22,xzr,[x5]
add x6,x5,x20
ldadd x22,xzr,[x6]
adds x7,x6,x20
b.pl .Ln7_\i
.Lb7_\i:
sub x7,x7,x12
ldadd x22,xzr,[x7]
st64b x0,[x13]
add x13,x13,#64
add x0,x7,x20
ldadd x22,xzr,[x0]
adds x1,x0,x20
b.pl .Ln1_\j
.endm
.macro K_DH i
ldadd x1,x0,[x2]
str \i,[x0]
tbnz x0,#14,.L1
add x2,x2,x26
.endm
.macro K_TOP k,x30o,spo,up,sp2,sh
//@seg top_\k
seg_top_\k:
.Ltop_\k:
add x30,sp,#\x30o
ldr x0,[sp,#\spo]
ldp x1,x2,[x30,#96]
add x0,x0,#1
cmp x0,x1
b.gt \up
ldrh w9,[sp,#\sp2]
add x10,sp,#\sh,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#\sp2]
//@end
.endm
.macro K_BH k,i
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
.macro K_BT k,i,j,l,o,m0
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
b.gt .Ltop_\k
stp x1,x2,[x30,#-160]
add x30,sp,#\j
ldr x13,[sp,#8]
ldrb w9,[x13,w0,sxtw]
ldrh w12,[sp,#\l]
add x13,sp,#\o,lsl #12
add x13,x13,x9,lsl #11
ldrh w12,[x13,x12,lsl #1]
strh w12,[sp,#\m0]
b .Lent_\i
//@end
.endm
K_TOP 11,2624,120,.L1d,3862,22
K_BH 11,120
ldr x12,[x30,#176]
mneg x7,x12,x0
K_BT 11,10,2368,3862,20,3860
K_TOP 10,2368,112,.Ltop_11,3860,20
K_BH 10,112
ldr x12,[sp,#120]
ldp x13,x14,[x30,#176]
mneg x7,x13,x0
msub x7,x14,x12,x7
K_BT 10,9,2112,3860,18,3858
K_TOP 9,2112,104,.Ltop_10,3858,18
K_BH 9,104
ldp x12,x13,[sp,#112]
ldp x14,x15,[x30,#176]
mneg x7,x14,x0
msub x7,x15,x12,x7
ldr x14,[x30,#192]
msub x7,x14,x13,x7
K_BT 9,8,1856,3858,16,3856
K_TOP 8,1856,96,.Ltop_9,3856,16
K_BH 8,96
ldp x12,x13,[sp,#104]
ldr x14,[sp,#120]
ldp x15,x19,[x30,#176]
mneg x7,x15,x0
msub x7,x19,x12,x7
ldp x15,x19,[x30,#192]
msub x7,x15,x13,x7
msub x7,x19,x14,x7
K_BT 8,7,1600,3856,14,3854
K_TOP 7,1600,88,.Ltop_8,3854,14
K_BH 7,88
ldp x12,x13,[sp,#96]
ldp x14,x15,[sp,#112]
ldp x19,x20,[x30,#176]
mneg x7,x19,x0
msub x7,x20,x12,x7
ldp x19,x20,[x30,#192]
msub x7,x19,x13,x7
msub x7,x20,x14,x7
ldr x19,[x30,#208]
msub x7,x19,x15,x7
K_BT 7,6,1344,3854,12,3852
K_TOP 6,1344,80,.Ltop_7,3852,12
K_BH 6,80
ldp x12,x13,[sp,#88]
ldp x14,x15,[sp,#104]
ldr x19,[sp,#120]
ldp x20,x21,[x30,#176]
mneg x7,x20,x0
msub x7,x21,x12,x7
ldp x20,x21,[x30,#192]
msub x7,x20,x13,x7
msub x7,x21,x14,x7
ldp x20,x21,[x30,#208]
msub x7,x20,x15,x7
msub x7,x21,x19,x7
K_BT 6,5,1088,3852,10,3850
K_TOP 5,1088,72,.Ltop_6,3850,10
K_BH 5,72
ldp x12,x13,[sp,#80]
ldp x14,x15,[sp,#96]
ldp x19,x20,[sp,#112]
ldp x21,x22,[x30,#176]
mneg x7,x21,x0
msub x7,x22,x12,x7
ldp x21,x22,[x30,#192]
msub x7,x21,x13,x7
msub x7,x22,x14,x7
ldp x21,x22,[x30,#208]
msub x7,x21,x15,x7
msub x7,x22,x19,x7
ldr x21,[x30,#224]
msub x7,x21,x20,x7
K_BT 5,4,832,3850,8,3848
K_TOP 4,832,64,.Ltop_5,3848,8
K_BH 4,64
ldp x12,x13,[x30,#80]
ldp x14,x15,[x30,#128]
madd x12,x0,x14,x12
madd x13,x0,x15,x13
stp x12,x13,[x30,#-240]
umulh x12,x6,x9
ldr x13,[x16,x12,lsl #3]
add x0,x2,x11
sub x0,x0,x13
asr x0,x0,#32
add x1,x2,x10
add x1,x1,x13
asr x1,x1,#32
cmp x0,x1
b.gt .Ltop_4
stp x1,x2,[x30,#-224]
ldp x20,x21,[sp,#64]
ldp x22,x23,[sp,#80]
ldp x24,x25,[sp,#96]
ldp x3,x5,[sp,#112]
add x19,x30,#192
ld64b x8,[x19]
mneg x7,x8,x20
msub x7,x9,x21,x7
msub x7,x10,x22,x7
msub x7,x11,x23,x7
msub x7,x12,x24,x7
msub x7,x13,x25,x7
msub x7,x14,x3,x7
msub x7,x15,x5,x7
stp x6,x7,[x30,#-304]
add x30,sp,#512
ldr x11,[sp,#8]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3848]
add x11,sp,#6,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3846]
add x19,x30,#192
ld64b x8,[x19]
mneg x7,x8,x20
msub x7,x9,x21,x7
msub x7,x10,x22,x7
msub x7,x11,x23,x7
msub x7,x12,x24,x7
msub x7,x13,x25,x7
msub x7,x14,x3,x7
msub x7,x15,x5,x7
add x19,x30,#256
ld64b x8,[x19]
mneg x4,x8,x20
msub x4,x9,x21,x4
msub x4,x10,x22,x4
msub x4,x11,x23,x4
msub x4,x12,x24,x4
msub x4,x13,x25,x4
msub x4,x14,x3,x4
msub x4,x15,x5,x4
stp x7,x4,[x30,#40]
b .Lent_3
//@end
K_TOP 3,512,24,.Ltop_4,3846,6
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
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
subs x6,x6,x3
b.lo .Ltop_3
ldr x23,[x30,#64]
msub x2,x8,x0,x7
msub x7,x11,x0,x9
msub x4,x23,x0,x10
stp x6,x7,[sp,#336]
E 9,30,72
str x4,[sp,#376]
G 10,11,30,80
G 20,21,30,128
S 10,0,20
S 11,0,21
q 10,11,384
umulh x10,x6,x9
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
ldrh w10,[x11,x10,lsl #1]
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
ldrh w9,[x7,x9,lsl #1]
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
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
N 6,7,336
J5 6,3
b.lo .Ltop_2
N 8,9,352
msub x2,x8,x0,x7
N 8,21,368
msub x21,x8,x0,x21
umulh x7,x6,x9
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
umulh x4,x4,x8
JE 19,4
N 8,30,240
sub x5,x8,x3,lsl #1
Z 7,5,9
smulh x8,x5,x9
extr x20,x8,x7,#32
msub x7,x29,x14,x21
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
ldrh w14,[x8,x3,lsl #1]
str w14,[sp,#192]
//@end
//@seg k0_body
seg_k0_body:
.Lk0_top:
N 10,15,176
ldr w14,[sp,#192]
ldrh w14,[x15,x14,lsl #1]
str w14,[sp,#192]
s 13,168
tbnz x19,#63,.Lv8
umulh x8,x19,x30
ldr x8,[x16,x8,lsl #3]
Y 6,21,8
v 6,32
H 7,22,8
v 7,32
JF 0,7,6
b.lt .Lv8
madd x2,x6,x26,x24
madd x5,x6,x27,x25
Yn
JA 23,1
//@end
.ifdef FP_TEST
J2 2,5,15,16
J2 6,7,15,16
.endif
.Lchord_split:
//@seg wheel_disp4
wheel_disp4:
JN
ldr x9,[x8,w0,uxtw #3]
br x9
//@end
//@seg k0_back
seg_k0_back:
.Lv9c:
b.pl .Lk0_top
//@end
//@seg k1_exit
seg_k1_exit:
b .Ltop_2
//@end
//@seg chord_chunk
seg_chord_chunk:
.Lv9d:
str x30,[sp,#488]
sbfx x6,x6,#0,#23
q 10,14,496
.Lchunk_loop:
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
cmp x0,#127
b.hi .Lchunk_loop
s 30,488
cmp x23,#0
b wheel_disp4
//@end
//@seg k0_skip
seg_k0_skip:
.Lv8:
Yn
JA 23,1
Yd
//@end
orbit_done:
.L1d:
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
pass0:
.L1c:
V 8,9,0,16
sxth x10,w8
Z 11,10,20
sbfx x10,x8,#16,#16
S 11,10,21
sbfx x10,x8,#32,#16
S 11,10,22
asr x10,x8,#48
S 11,10,23
sxth x10,w9
S 11,10,24
sbfx x10,x9,#16,#16
S 11,10,25
J7 11,26
umulh x12,x11,x27
msub x11,x12,x5,x11
JF 12,11,5
Q 11,12
.L1i:
M 13,2,8
str x11,[x3,x13,lsl #3]
J7 11,4
JF 12,11,5
Q 11,12
tbz x13,#61,.L1i
F 0,1,.L1c
ret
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
tbnz x0,#15,.Lfl_s2
.Lcont_s2:
Jy
//@end
//@seg emit9_step3
emit9_step3:
J3
tbnz x0,#15,.Lfl_s3
.Lcont_s3:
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
.Lfl_s2:
Yj 9,.Lcont_s2
.Lfl_s3:
Yj 9,.Lcont_s3
.Lfl_last:
Yj 9,.Lcont_last
.Lmask0:
.Lv9e:
.Lv9f:
.Lchain_entry:
Yd
.altmacro
.macro E8 stride
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
.if \stride == 1
add x2,x2,x26
add x5,x5,x27
.elseif \stride == 2
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
.elseif \stride == 3
add x2,x2,x16
add x5,x5,x17
.endif
.endm
.macro E9 stride,id
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
tbnz x0,#15,.Lfl_g_\id
.Lct_g_\id:
.if \stride == 1
add x2,x2,x26
add x5,x5,x27
.elseif \stride == 2
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
.elseif \stride == 3
add x2,x2,x16
add x5,x5,x17
.endif
.endm
.macro T0 id
.Lfl_g_\id:
adr x9,.Lct_g_\id
b emit_direct_flush
.endm
.macro T1 i,j,k
e8_s\i\()_p\j\()_k\k:
.if \i == 1
add x2,x2,x26
add x5,x5,x27
.elseif \i == 2
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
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
add x2,x2,x26
add x5,x5,x27
.elseif \sk == 2
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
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
add x2,x2,x26
add x5,x5,x27
.elseif \i == 2
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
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
add x2,x2,x26
add x5,x5,x27
.elseif \sk == 2
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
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
cbz x11,.Lla_ret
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
b.hs .Lla_ret
.L16:
M 0,19,8
U 21,0
F 19,20,.L16
.Lla_ret:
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
.rept 256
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
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
ret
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
ret
ret
ret
.macro K_M5R
ldr x5,[x6],#8
mul x10,x0,x5
mul x11,x1,x5
mul x12,x2,x5
mul x13,x3,x5
mul x14,x4,x5
adds x15,x15,x10
adcs x16,x16,x11
adcs x17,x17,x12
adcs x27,x27,x13
adcs x19,x19,x14
adcs x20,x20,xzr
adc x21,xzr,xzr
umulh x10,x0,x5
umulh x11,x1,x5
umulh x12,x2,x5
umulh x13,x3,x5
umulh x14,x4,x5
adds x16,x16,x10
adcs x17,x17,x11
adcs x27,x27,x12
adcs x19,x19,x13
adcs x20,x20,x14
adc x21,x21,xzr
mul x9,x15,x7
mul x10,x9,x22
mul x11,x9,x23
mul x12,x9,x24
mul x13,x9,x25
mul x14,x9,x26
adds xzr,x15,x10
adcs x15,x16,x11
adcs x16,x17,x12
adcs x17,x27,x13
adcs x27,x19,x14
adcs x19,x20,xzr
adc x20,x21,xzr
umulh x10,x9,x22
umulh x11,x9,x23
umulh x12,x9,x24
umulh x13,x9,x25
umulh x14,x9,x26
adds x15,x15,x10
adcs x16,x16,x11
adcs x17,x17,x12
adcs x27,x27,x13
adcs x19,x19,x14
adc x20,x20,xzr
.endm
.rept 4
K_M5R
.endr
//@seg list_p1
seg_list_p1:
.Lvf:
u 0,1
u 2,3
u 4,5
u 6,7
u 8,9
u 10,11
u 12,13
u 14,15
F 13,14,.Lvf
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
F 13,14,.Lvf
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
ret
ret
ret
ret
ret
ret
ret
ret
ret
//@seg desc_apply_neg
.globl desc_apply_neg
desc_apply_neg:
eor x0,x0,#1
staddb w21,[x0]
//@end
.macro T5 o,i,b,j,k
\o x8,\i,x19
\o x9,\b,x19
\o x10,\j,x19
\o x11,\k,x19
.endm
.macro T6 i,b,j,k,l,o,m0,m1,m2
adds \i,\i,\o
adcs \b,\b,\m0
adcs \j,\j,\m1
adcs \k,\k,\m2
adc \l,\l,xzr
.endm
.macro T7 i,b,j,k
adds \i,\i,x8
adcs \b,\b,x9
adcs \j,\j,x10
adc \k,\k,x11
.endm
//@seg tgcsr_ext32_loop
.macro J a,c
mov x\a,x\c
.endm
.macro I a,c,e,f
J \a,\c
J \e,\f
.endm
.macro O a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro A5 a,c
cmp x\a,#\c
.endm
.macro AR a,c,e
umulh x\a,x\c,x\e
.endm
.macro A8 a,c
mov x\a,#\c
.endm
.macro Af a
sub sp,sp,#\a
.endm
.macro A6 a
b.ne \a
.endm
.macro Ae a,c
lsr x\a,x\a,#\c
.endm
.macro AF a,c
cmp x\a,x\c
.endm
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
.Lqd:
ldr x9,[x12],#8
ldp x14,x16,[sp]
and x19,x9,#255
Ae 9,8
add x16,x16,x9,lsl #10
add x15,x14,#1024
J0 17,16
A5 19,4
b.hi .Lqa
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
A6 .Lqd
b .LqE
.Lqa:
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
A6 .Lqa
r 13,1
A6 .Lqd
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
b.gt .Lq3
str x3,[x0,#0]
O 5,6,0,16
subs x7,x5,x3,lsl #32
cneg x7,x7,mi
J5 7,6
csel x7,x7,xzr,hi
Ae 7,13
mul x7,x7,x7
O 8,9,0,32
umulh x7,x7,x8
J5 9,7
b.lo .Lq3
O 10,11,0,48
msub x10,x11,x3,x10
O 11,12,0,64
AR 13,9,11
clz x14,x13
lsl x13,x13,x14
Ae 13,53
orr x13,x13,x14,lsl #11
ldr x13,[x1,x13,lsl #3]
E 14,0,80
add x15,x10,x12
sub x15,x15,x13
v 15,32
add x14,x10,x14
add x14,x14,x13
v 14,32
AF 15,14
b.gt .Lq3
O 5,6,0,88
O 7,8,0,104
madd x5,x3,x7,x5
madd x6,x3,x8,x6
d 15,14,0,120
d 9,10,0,136
d 5,6,0,152
J0 0,1
ret
.Lq3:
A8 0,0
ret
.noaltmacro
.noaltmacro
.macro JO z0,z1,z2,z3,z4,z5,z6
orr x\z0,x\z0,x\z1;lsr x\z2,x\z3,x\z4;lsl x\z1,x\z5,x\z6;orr x\z2,x\z2,x\z1
.endm
.macro JP z0,z1,z2,z3,z4
mul x\z0,x\z1,x\z2;umulh x\z3,x\z1,x\z2;adds x\z4,x\z4,x\z0;adc x\z1,x\z3,xzr
.endm
.macro JQ z0,z1,z2,z3,z4,z5
st64b x\z0,[x\z1];add x\z1,x\z1,#\z2;add x\z3,x\z3,#\z2;subs x\z4,x\z4,#\z5
.endm
.macro JR z0,z1,z2,z3,z4,z5,z6
mul x\z0,x\z1,x\z2;umulh x\z3,x\z1,x\z2;adds x\z4,x\z5,x\z0;adc x\z6,x\z3,xzr
.endm
.macro JS z0,z1,z2,z3,z4,z5
ldp x\z0,x\z1,[sp,#\z2];ldp x\z3,x\z4,[sp,#\z5]
.endm
.macro JT z0,z1,z2,z3,z4,z5
stp x\z0,x\z1,[sp,#\z2];stp x\z3,x\z4,[sp,#\z5]
.endm
.macro JU z0,z1,z2,z3
ldr x\z0,[sp,#\z1];ldr x\z2,[sp,#\z3]
.endm
.macro JV z0,z1,z2,z3,z4,z5,z6
ldp x\z0,x\z1,[x\z2,#\z3];ldp x\z4,x\z5,[x\z2,#\z6]
.endm
.macro JX z0,z1,z2
ldr x\z0,[x\z1,#\z2];JR 11,22,9,12,7,21,8
.endm
.macro JY z0,z1,z2,z3
mul x\z0,x\z1,x\z2;umulh x\z3,x\z1,x\z2
.endm
.macro Ja z0,z1,z2,z3
mov x\z0,x\z1;mov x\z2,x\z3
.endm
.macro Jb z0,z1,z2
umulh x\z0,x\z1,x\z2
.endm
.macro Jc z0,z1,z2
mul x\z0,x\z1,x\z2
.endm
.macro Je z0,z1
ldr x\z0,[sp,#\z1]
.endm
.macro Jf z0,z1,z2,z3
ldp x\z0,x\z1,[x\z2,#\z3]
.endm
.macro Jg z0,z1
str x\z0,[sp,#\z1]
.endm
.macro Jh z0,z1,z2
ldr x\z0,[x\z1,#\z2]
.endm
.macro Ji z0,z1,z2
ldp x\z0,x\z1,[sp,#\z2]
.endm
.macro Jj z0
stp xzr,xzr,[sp,#\z0]
.endm
.macro Jk z0,z1,z2
add x\z0,x\z1,#\z2
.endm
.macro Jl z0,z1,z2
ldp x\z0,x\z1,[x\z2]
.endm
.macro Jm z0,z1,z2
stp x\z0,x\z1,[sp,#\z2]
.endm
.macro Jn z0,z1,z2
add x\z0,x\z1,x\z2
.endm
.macro JH
JV 9,10,4,176,11,12,192
JV 13,14,4,208,15,16,224
.endm
.macro JI
Jn 16,16,17
.endm
.macro JJ
ldr x10,[x15,x6,lsl #3]
.endm
.macro JK
ldr x10,[x8,x6,lsl #3]
.endm
.macro JL
Jb 17,7,14
.endm
.macro JM
Jc 17,7,14
.endm
.macro f
ldp w10,w11,[x19],#8
ldr x15,[x24,w10,uxtw #3]
ldr x16,[x24,w11,uxtw #3]
blr x22
.endm
.macro m a,c,e,f
sub x10,x10,\a
ldp x12,x13,[\c,#\e]
smulh x14,x10,x13
Jc 10,10,12
msub x10,x14,\f,x10
.endm
.macro G0 a,c,e,f,g
add x10,x10,\g,lsl #1
sub x10,x10,\a
ldp x12,x13,[\e,#\f]
Jb 14,10,13
Jc 10,10,12
msub x10,x14,\g,x10
subs x14,x10,\g
csel \c,x14,x10,hs
.endm
.macro G1 a
Jk 17,4,240
Jf 7,16,4,0
ldr x9,[x2,x6,lsl #3]
and x10,x7,x9,asr #63
Jn 9,9,10
subs x10,x9,x7
csel x19,x10,x9,hs
ldr x10,[x3,x6,lsl #3]
G0 x19,x20,x17,0,x16
Jf 8,15,0,16
Jf 11,16,4,16
JK
m x19,x17,16,x11
G0 x20,x21,x17,32,x11
JJ
m x19,x17,48,x16
m x20,x17,64,x16
G0 x21,x22,x17,80,x16
Jf 8,15,0,32
Jf 11,16,4,32
JK
m x19,x17,96,x11
m x20,x17,112,x11
m x21,x17,128,x11
G0 x22,x23,x17,144,x11
JJ
m x19,x17,160,x16
m x20,x17,176,x16
m x21,x17,192,x16
m x22,x17,208,x16
G0 x23,x24,x17,224,x16
Jk 17,4,480
Jf 8,15,0,48
Jf 11,16,4,48
JK
m x19,x17,0,x11
m x20,x17,16,x11
m x21,x17,32,x11
m x22,x17,48,x11
m x23,x17,64,x11
G0 x24,x25,x17,80,x11
JJ
m x19,x17,96,x16
m x20,x17,112,x16
m x21,x17,128,x16
m x22,x17,144,x16
m x23,x17,160,x16
m x24,x17,176,x16
G0 x25,x26,x17,192,x16
.if \a == 9
Jh 8,0,64
Jh 11,4,64
.else
Jf 8,15,0,64
Jf 11,16,4,64
.endif
JK
m x19,x17,208,x11
m x20,x17,224,x11
m x21,x17,240,x11
m x22,x17,256,x11
m x23,x17,272,x11
m x24,x17,288,x11
m x25,x17,304,x11
G0 x26,x27,x17,320,x11
.if \a == 10
JJ
m x19,x17,336,x16
m x20,x17,352,x16
m x21,x17,368,x16
m x22,x17,384,x16
m x23,x17,400,x16
m x24,x17,416,x16
m x25,x17,432,x16
m x26,x17,448,x16
G0 x27,x28,x17,464,x16
.endif
.endm
.macro G2 a,c,e,f,g,m,n
Jf 10,11,4,80
Jc 12,7,11
Jc 13,8,10
adds x12,x12,x13
Jb 13,7,11
Jb 14,8,10
adcs x13,x13,x14
Jb 14,8,11
adc x14,x14,xzr
Jb 15,7,10
adds x12,x12,x15
Jc 15,8,11
adcs x13,x13,x15
adc x14,x14,xzr
Jc 15,7,10
adds \a,\a,x15
adcs \c,\c,x12
adcs \e,\e,x13
adcs \f,\f,x14
adcs \g,\g,xzr
adcs \m,\m,xzr
adc \n,\n,xzr
.endm
.macro G3 a,c,e,f,g,m,n
JV 10,11,4,96,13,14,112
Jc 12,7,10
Jc 15,7,11
Jc 16,7,13
JM
adds \a,\a,x12
adcs \c,\c,x15
adcs \e,\e,x16
adcs \f,\f,x17
adcs \g,\g,xzr
adcs \m,\m,xzr
adc \n,\n,xzr
Jb 12,7,10
Jb 15,7,11
Jb 16,7,13
JL
adds \c,\c,x12
adcs \e,\e,x15
adcs \f,\f,x16
adcs \g,\g,x17
adcs \m,\m,xzr
adc \n,\n,xzr
Jc 12,8,10
Jc 15,8,11
Jc 16,8,13
Jc 17,8,14
adds \c,\c,x12
adcs \e,\e,x15
adcs \f,\f,x16
adcs \g,\g,x17
adcs \m,\m,xzr
adc \n,\n,xzr
Jb 12,8,10
Jb 15,8,11
Jb 16,8,13
Jb 17,8,14
adds \e,\e,x12
adcs \f,\f,x15
adcs \g,\g,x16
adcs \m,\m,x17
adc \n,\n,xzr
.endm
.macro G4 a,c,e,f,g,m,n,o
JV 10,11,4,128,12,13,144
Jf 14,15,4,160
Jc 16,7,10
adds \a,\a,x16
Jc 16,7,11
adcs \c,\c,x16
Jc 16,7,12
adcs \e,\e,x16
Jc 16,7,13
adcs \f,\f,x16
Jc 16,7,14
adcs \g,\g,x16
Jc 16,7,15
adcs \m,\m,x16
adcs \n,\n,xzr
adc \o,xzr,xzr
Jb 16,7,10
adds \c,\c,x16
Jb 16,7,11
adcs \e,\e,x16
Jb 16,7,12
adcs \f,\f,x16
Jb 16,7,13
adcs \g,\g,x16
Jb 16,7,14
adcs \m,\m,x16
Jb 16,7,15
adcs \n,\n,x16
adc \o,\o,xzr
Jc 16,8,10
adds \c,\c,x16
Jc 16,8,11
adcs \e,\e,x16
Jc 16,8,12
adcs \f,\f,x16
Jc 16,8,13
adcs \g,\g,x16
Jc 16,8,14
adcs \m,\m,x16
Jc 16,8,15
adcs \n,\n,x16
adc \o,\o,xzr
Jb 16,8,10
adds \e,\e,x16
Jb 16,8,11
adcs \f,\f,x16
Jb 16,8,12
adcs \g,\g,x16
Jb 16,8,13
adcs \m,\m,x16
Jb 16,8,14
adcs \n,\n,x16
Jb 16,8,15
adc \o,\o,x16
.endm
.macro G5 a,c,e,f,g,m,n,o,p
JH
Jc 17,7,9
adds \a,\a,x17
Jc 17,7,10
adcs \c,\c,x17
Jc 17,7,11
adcs \e,\e,x17
Jc 17,7,12
adcs \f,\f,x17
Jc 17,7,13
adcs \g,\g,x17
JM
adcs \m,\m,x17
Jc 17,7,15
adcs \n,\n,x17
Jc 17,7,16
adcs \o,\o,x17
adc \p,xzr,xzr
Jb 17,7,9
adds \c,\c,x17
Jb 17,7,10
adcs \e,\e,x17
Jb 17,7,11
adcs \f,\f,x17
Jb 17,7,12
adcs \g,\g,x17
Jb 17,7,13
adcs \m,\m,x17
JL
adcs \n,\n,x17
Jb 17,7,15
adcs \o,\o,x17
Jb 17,7,16
adc \p,\p,x17
.endm
.macro G6 a,c,e,f,g,m,n,o,p,r
JH
Jc 17,7,9
adds \a,\a,x17
Jc 17,7,10
adcs \c,\c,x17
Jc 17,7,11
adcs \e,\e,x17
Jc 17,7,12
adcs \f,\f,x17
Jc 17,7,13
adcs \g,\g,x17
JM
adcs \m,\m,x17
Jc 17,7,15
adcs \n,\n,x17
Jc 17,7,16
adcs \o,\o,x17
adc \p,xzr,xzr
Jb 17,7,9
adds \c,\c,x17
Jb 17,7,10
adcs \e,\e,x17
Jb 17,7,11
adcs \f,\f,x17
Jb 17,7,12
adcs \g,\g,x17
Jb 17,7,13
adcs \m,\m,x17
JL
adcs \n,\n,x17
Jb 17,7,15
adcs \o,\o,x17
Jb 17,7,16
adcs \p,\p,x17
adc \r,xzr,xzr
Jc 17,8,9
adds \c,\c,x17
Jc 17,8,10
adcs \e,\e,x17
Jc 17,8,11
adcs \f,\f,x17
Jc 17,8,12
adcs \g,\g,x17
Jc 17,8,13
adcs \m,\m,x17
Jc 17,8,14
adcs \n,\n,x17
Jc 17,8,15
adcs \o,\o,x17
Jc 17,8,16
adcs \p,\p,x17
adc \r,\r,xzr
Jb 17,8,9
adds \e,\e,x17
Jb 17,8,10
adcs \f,\f,x17
Jb 17,8,11
adcs \g,\g,x17
Jb 17,8,12
adcs \m,\m,x17
Jb 17,8,13
adcs \n,\n,x17
Jb 17,8,14
adcs \o,\o,x17
Jb 17,8,15
adcs \p,\p,x17
Jb 17,8,16
adc \r,\r,x17
.endm
.macro G7 a,c,e
umulh x16,\c,x20
umulh x17,\e,x22
JI
madd \a,\e,x21,\c
msub \a,x16,x19,\a
subs x16,\a,x23
csel \a,x16,\a,hs
.endm
.macro G8 a,c,e,f
umulh x16,\c,x20
umulh x17,\e,x22
JI
madd \a,\e,x21,\c
umulh x17,\f,x24
madd \a,\f,x23,\a
JI
msub \a,x16,x19,\a
umulh x16,\a,x20
msub \a,x16,x19,\a
.endm
.macro G9 a,c,e,f,g,m,n,o
umulh x16,\c,x20
umulh x30,\m,x20
umulh x17,\e,x22
JI
umulh x17,\n,x22
Jn 30,30,17
madd \a,\e,x21,\c
madd \g,\n,x21,\m
umulh x17,\f,x24
madd \a,\f,x23,\a
JI
umulh x17,\o,x24
madd \g,\o,x23,\g
Jn 30,30,17
msub \a,x16,x19,\a
msub \g,x30,x19,\g
umulh x16,\a,x20
umulh x30,\g,x20
msub \a,x16,x19,\a
msub \g,x30,x19,\g
.endm
.macro GA a,c,e,f,g
umulh x16,\c,x20
umulh x17,\e,x22
JI
madd \a,\e,x21,\c
umulh x17,\f,x24
madd \a,\f,x23,\a
JI
umulh x17,\g,x26
madd \a,\g,x25,\a
JI
msub \a,x16,x19,\a
umulh x16,\a,x20
msub \a,x16,x19,\a
.endm
.macro GB a,c,e,f
mul x16,\c,\f
umulh x17,\c,\f
extr \a,x17,x16,#58
msub x16,\a,\e,xzr
umulh x17,x16,\f
lsr x17,x17,#58
add \a,\a,x17
msub x16,x17,\e,x16
cmp x16,\e
cinc \a,\a,hs
.endm
.macro GC a,c,e
umulh x16,\c,x20
umulh x17,\e,x22
add x16,x17,x16,lsr #58
madd \a,\e,x21,\c
msub \a,x16,x19,\a
sub \a,\a,x19
.endm
.macro GD a,c,e,f
umulh x16,\c,x20
umulh x17,\e,x22
JI
madd \a,\e,x21,\c
umulh x17,\f,x24
madd \a,\f,x23,\a
JI
msub \a,x16,x19,\a
umulh x16,\a,x20
msub \a,x16,x19,\a
.endm
.macro GE a,c,e,f,g
umulh x16,\c,x20
umulh x17,\e,x22
JI
madd \a,\e,x21,\c
umulh x17,\f,x24
madd \a,\f,x23,\a
JI
umulh x17,\g,x26
madd \a,\g,x25,\a
JI
msub \a,x16,x19,\a
umulh x16,\a,x20
msub \a,x16,x19,\a
.endm
.macro GF
Jb 12,22,9
adds x7,x21,x11
adc x8,x12,xzr
G2 x19,x20,x23,x24,x25,x26,x27
Ji 21,22,0
JX 9,4,32
G3 x19,x20,x23,x24,x25,x26,x27
Ji 21,22,16
.endm
.macro GG
stp x29,x30,[sp,#-96]!
JT 19,20,16,21,22,32
JT 23,24,48,25,26,64
Jm 27,28,80
Ja 27,0,28,1
mov x29,x2
JV 19,20,3,0,21,22,16
Jf 23,24,3,32
.endm
.macro GH
JT 19,20,112,21,22,128
JT 23,24,144,25,26,160
JT 27,28,176,29,30,192
Ja 4,2,5,3
Jg 5,96
Jf 2,3,0,0
mov x6,xzr
Jj 48
.endm
.macro GI
adds x14,x14,x16
adc x15,x15,x17
JP 16,15,10,17,14
extr x16,x15,x14,#58
Jb 17,16,13
msub x14,x17,x9,x14
sub x14,x14,x9
ldr x16,[x7],#8
str x14,[x16,x20,lsl #3]
.endm
.macro GJ
Jc 11,22,9
GF
JX 9,4,48
G4 x19,x20,x23,x24,x25,x26,x27,x28
.endm
.macro GK
Jh 13,6,32
Jk 6,6,48
JY 14,22,10,15
adds x14,x14,x21
adc x15,x15,xzr
JY 16,23,11,17
.endm
.macro GL
lsr x21,x13,x10
lsl x9,x14,x12
JO 21,9,22,14,10,15,12
lsr x23,x15,x10
lsl x9,x16,x12
.endm
.macro GM
lsr x8,x13,x10
lsl x9,x14,x12
JO 8,9,13,14,10,15,12
lsr x14,x15,x10
lsl x9,x16,x12
.endm
.macro GN
cbz x1,.L3a
cbz x0,.L3a
cbz x2,.L3a
cbz x3,.L3a
sub sp,sp,#208
GH
Jj 64
Jj 80
.endm
.macro GO
JS 19,20,176,0,1,96
cmp x20,x1
b.hs .L37
JS 25,26,112,27,28,128
.endm
.macro GP
JU 20,184,9,200
Jn 20,20,9
Jg 20,184
Je 1,104
Jk 9,20,8
.endm
.macro GQ
JS 27,28,80,25,26,64
JS 23,24,48,21,22,32
Ji 19,20,16
ldp x29,x30,[sp],#96
.endm
.macro GR
JP 11,20,7,12,19
JS 10,11,48,23,24,64
.endm
.macro GS
Jb 17,8,24
madd x2,x8,x23,x2
Jn 16,25,17
msub x2,x16,x19,x2
Jb 16,2,20
msub x2,x16,x19,x2
.endm
.macro GT
csel x7,x10,x7,hi
Jg 7,192
lsl x7,x7,#3
Jg 7,200
JU 0,96,2,112
.endm
.macro GU
and x15,x15,x4
stp x8,x13,[x6],#32
stp x14,x15,[x6,#-16]
Jn 3,3,2
subs x7,x7,#1
b.ne .L32
.endm
.macro GV
and x14,x14,x5
stp x8,x13,[x6],#24
str x14,[x6,#-8]
Jn 3,3,2
subs x7,x7,#1
b.ne .L34
.endm
.macro GW
adds x19,x19,x10
adcs x20,x20,x11
adcs x23,x23,xzr
adcs x24,x24,xzr
adcs x25,x25,xzr
.endm
.macro GX
lsr x7,x1,#3
Jg 7,192
lsl x9,x7,#3
Jg 9,200
lsl x3,x9,#7
.endm
.macro GY
and x13,x13,x4
stp x8,x13,[x6],#16
Jn 3,3,2
subs x7,x7,#1
b.ne .L36
.endm
.macro GZ
JQ 0,27,64,28,29,1
.endm
.macro Ga
JU 1,104,9,184
sub x7,x1,x9
lsr x7,x7,#3
.endm
.macro Gb
stp x19,x20,[x5],#16
stp x23,x24,[x5],#16
JT 25,26,48,27,28,64
.endm
.macro Gc
JS 10,11,48,12,13,64
stp x10,x11,[x5],#16
stp x12,x13,[x5],#16
.endm
.macro Gd
Jb 16,14,20
Jb 17,15,22
Jn 25,16,17
madd x2,x15,x21,x14
.endm
.macro Ge
neg x12,x10
Jl 13,14,11
Jf 15,16,11,16
Jh 17,11,32
.endm
.macro Gf
JQ 0,27,64,30,26,1
.endm
.macro Gg
Jh 27,29,64
Jk 29,29,72
Je 30,168
.endm
.macro Gh
lsr x9,x19,#6
and x10,x19,#63
add x11,x0,x9,lsl #3
.endm
.macro Gi
lsr x9,x3,#6
and x10,x3,#63
add x11,x0,x9,lsl #3
.endm
.macro Gj
Jn 19,19,25
Jk 20,20,1
cmp x20,x1
.endm
.macro Gk
JT 19,20,16,21,22,32
Jm 23,24,48
.endm
.macro Gl
JS 23,24,48,21,22,32
Ji 19,20,16
.endm
.macro Gm
Ja 6,27,7,28
mov x8,x26
.endm
.macro Gn
Jl 19,20,29
JV 21,22,29,16,23,24,32
.endm
.macro Go
neg x12,x10
Jl 13,14,11
Jf 15,16,11,16
.endm
.macro Gp
Jg 3,176
add x29,sp,#256
Je 28,120
.endm
.macro Gq
neg x12,x10
Jl 13,14,11
Jh 15,11,16
.endm
.macro Gr
Jk 28,28,64
ld64b x8,[x28]
.endm
.macro Gs
Jk 30,30,64
ld64b x8,[x30]
.endm
.macro Gt
Je 1,104
cmp x1,#8
.endm
.macro Gu
JT 23,24,0,25,26,16
.endm
.macro Gv
JU 3,176,4,144
.endm
.macro Gw
str x27,[x29,#-8]
subs x28,x28,#1
.endm
.macro Gx
Je 0,96
Jg 0,168
.endm
.macro Gy
Jl 21,22,11
.endm
.macro Gz
Je 6,168
.endm
.macro J1
Jl 8,13,11
.endm
.macro J6
lsr x20,x20,#56
.endm
.macro J9
Jl 9,10,6
.endm
.macro JB
ld64b x8,[x28]
.endm
.macro JC
ld64b x8,[x30]
.endm
.macro JG
subs x8,x8,#1
.endm
/* Register-ABI production entry matching kernels_v32.s seg_b1_row_sec:
* x19 = idx_pairs (uint32_t pairs {c_idx,u_idx}),x21 = n_runs (u64),
* x24 = hdr_p (u64*),x22 = apply_fn (preserves x19,x21,x22,x23,x24).
* Exact instruction count for every n_runs >= 0: 8 + 2*floor(n/64) + 4*n.
* Band-1b (n=53.525): 222.10 <= 6 + 4.13*53.525 = 227.06 (PASS,-4.96 ops)
* Band-1a (n=396.8): 1607.20 <= 6 + 4.13*396.8 = 1644.78 (PASS,-37.58 ops)
*/
.align 4
.globl w18_b1_row_sec_2sided_reg
w18_b1_row_sec_2sided_reg:
.L0:
mov x23,x30
subs x21,x21,#64
b.lo .L21
.align 4
.L18:
.rept 64
f
.endr
subs x21,x21,#64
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
.align 4
.globl w18_b1_row_sec_2sided
w18_b1_row_sec_2sided:
cbz x1,.L2f
cbz x0,.L2f
cbz x2,.L2f
cbz x3,.L2f
stp x29,x30,[sp,#-64]!
Gk
Ja 19,0,21,1
Ja 24,2,22,3
bl .L0
Gl
ldp x29,x30,[sp],#64
.L2f:
ret
.p2align 4
.globl _w18_garner_m9_u256_asm
_w18_garner_m9_u256_asm:
GN
.p2align 4
.L12:
G1 9
Gu
Jg 27,32
GR
Je 25,80
GW
adc x26,xzr,xzr
mov x27,xzr
Jh 9,4,16
GJ
Je 7,32
G5 x19,x20,x23,x24,x25,x26,x27,x28,x29
Gb
Jg 29,80
Jk 6,6,1
cmp x6,x1
b.lo .L12
Gc
Je 14,80
str x14,[x5],#8
b .L29
.p2align 4
.globl _w18_garner_m10_u256_asm
_w18_garner_m10_u256_asm:
GN
.p2align 4
.L11:
G1 10
Gu
Jm 27,28,32
GR
Ji 25,26,80
GW
adcs x26,x26,xzr
adc x27,xzr,xzr
Jh 9,4,16
GJ
Ji 21,22,32
JX 9,4,64
G6 x19,x20,x23,x24,x25,x26,x27,x28,x29,x30
Gb
Jm 29,30,80
Jk 6,6,1
cmp x6,x1
b.lo .L11
Gc
Ji 14,15,80
stp x14,x15,[x5],#16
b .L29
.L29:
Je 10,96
sub x0,x5,x10
lsr x0,x0,#3
JS 29,30,192,27,28,176
JS 25,26,160,23,24,144
JS 21,22,128,19,20,112
add sp,sp,#208
ret
.L3a:
mov x0,xzr
ret
.align 4
.globl _w10_pack_shoup_2w128_asm
_w10_pack_shoup_2w128_asm:
cbz x2,.L27
stp x29,x30,[sp,#-80]!
Gk
Jm 27,28,64
Ja 27,0,28,1
mov x29,x2
JV 19,20,3,0,21,22,16
J6
Jn 23,19,19
.L2d:
JB
G7 x0,x8,x9
G7 x1,x10,x11
G7 x2,x12,x13
G7 x3,x14,x15
Gr
G7 x4,x8,x9
G7 x5,x10,x11
G7 x6,x12,x13
G7 x7,x14,x15
GZ
b.ne .L2d
Ji 27,28,64
Gl
ldp x29,x30,[sp],#80
.L27:
ret
.globl _w10_pack_shoup_3w192_asm
_w10_pack_shoup_3w192_asm:
cbz x2,.L24
GG
J6
.L31:
JB
G9 x0,x8,x9,x10,x1,x11,x12,x13
Gd
Gr
GS
G9 x3,x9,x10,x11,x4,x12,x13,x14
mov x25,x15
Gr
G8 x5,x25,x8,x9
G9 x6,x10,x11,x12,x7,x13,x14,x15
GZ
b.ne .L31
GQ
.L24:
ret
.globl _w10_pack_shoup_4w256_asm
_w10_pack_shoup_4w256_asm:
cbz x2,.L26
GG
Jf 25,26,3,48
J6
.L2e:
JB
GA x0,x8,x9,x10,x11
GA x1,x12,x13,x14,x15
Gr
GA x2,x8,x9,x10,x11
GA x3,x12,x13,x14,x15
Gr
GA x4,x8,x9,x10,x11
GA x5,x12,x13,x14,x15
Gr
GA x6,x8,x9,x10,x11
GA x7,x12,x13,x14,x15
GZ
b.ne .L2e
GQ
.L26:
ret
.globl _w10_u_bitpack_modq_asm
_w10_u_bitpack_modq_asm:
cbz x1,.L38
cbz x3,.L38
sub sp,sp,#20480
JT 19,20,0,21,22,16
JT 23,24,32,25,26,48
JT 27,28,64,29,30,80
JT 0,1,96,2,3,112
Jm 4,5,128
add x9,sp,#1087
and x9,x9,#-64
Jg 9,168
Jj 176
and x10,x2,#63
mov x11,#1
lsl x11,x11,x10
sub x11,x11,#1
cbnz x10,.L40
mov x11,#-1
.L40:
Jg 11,144
cmp x1,#8
b.lo .L35
add x9,sp,#256
Ja 10,4,11,5
mov x12,x3
.L3e:
Jl 19,21,10
Jf 23,25,10,16
Jh 20,10,32
Jk 10,10,48
GB x22,x21,x19,x20
cmp x2,#128
b.ls .L1e
GB x24,x23,x19,x20
cmp x2,#192
b.ls .L17
GB x26,x25,x19,x20
.L17:
lsr x20,x20,#58
.L1e:
ldr x13,[x11],#8
stp x19,x20,[x9]
stp x21,x22,[x9,#16]
stp x23,x24,[x9,#32]
stp x25,x26,[x9,#48]
str x13,[x9,#64]
Jk 9,9,72
subs x12,x12,#1
b.ne .L3e
.L35:
Je 2,112
cmp x2,#128
b.ls .L1a
cmp x2,#192
b.hi .L20
b .L1f
.p2align 4
.L1a:
Gt
b.lo .La
cmp x2,#128
b.ne .L9
GX
Gx
b .Ld
.L9:
Ga
cmp x7,#120
mov x10,#120
GT
Gv
Gz
.L36:
Gi
cbz x10,.Lf
Gq
lsr x8,x13,x10
lsl x9,x14,x12
JO 8,9,13,14,10,15,12
GY
b .Ld
.Lf:
J1
GY
.Ld:
Gp
Je 25,192
.L3f:
Jl 19,20,29
Jf 21,22,29,16
Gg
mov x26,x25
.L25:
JC
GC x0,x8,x9
GC x1,x10,x11
GC x2,x12,x13
GC x3,x14,x15
Gs
GC x4,x8,x9
GC x5,x10,x11
GC x6,x12,x13
GC x7,x14,x15
Gf
b.ne .L25
Gw
b.ne .L3f
GP
cmp x9,x1
b.ls .L9
.La:
GO
.L6:
Gh
cbz x10,.L22
Gq
lsr x21,x13,x10
lsl x9,x14,x12
JO 21,9,22,14,10,15,12
b .L33
.L22:
Gy
.L33:
Je 9,144
and x22,x22,x9
Gm
.L2a:
J9
Jh 13,6,32
Jk 6,6,48
JY 14,22,10,15
adds x14,x14,x21
adc x15,x15,xzr
JP 16,15,10,17,14
extr x16,x15,x14,#58
Jb 17,16,13
msub x14,x17,x9,x14
sub x14,x14,x9
ldr x16,[x7],#8
str x14,[x16,x20,lsl #3]
JG
b.ne .L2a
Gj
b.lo .L6
b .L37
.p2align 4
.L1f:
Gt
b.lo .L7
cmp x2,#192
b.ne .L2
GX
add x3,x3,x9,lsl #6
Gx
b .Lb
.L2:
Ga
cmp x7,#80
mov x10,#80
GT
JU 3,176,5,144
Gz
.L34:
Gi
cbz x10,.L10
Go
GM
orr x14,x14,x9
GV
b .Lb
.L10:
J1
Jh 14,11,16
GV
.Lb:
Gp
.L3c:
Gn
Gg
Je 26,192
.L30:
JC
GD x0,x8,x9,x10
GD x1,x11,x12,x13
Gd
Gs
GS
GD x3,x9,x10,x11
GD x4,x12,x13,x14
mov x25,x15
Gs
GD x5,x25,x8,x9
GD x6,x10,x11,x12
GD x7,x13,x14,x15
Gf
b.ne .L30
Gw
b.ne .L3c
GP
cmp x9,x1
b.ls .L2
.L7:
GO
.L8:
Gh
cbz x10,.L19
Go
GL
orr x23,x23,x9
b .L39
.L19:
Gy
Jh 23,11,16
.L39:
Je 10,144
and x23,x23,x10
Gm
.L23:
J9
Jh 11,6,16
GK
GI
JG
b.ne .L23
Gj
b.lo .L8
b .L37
.p2align 4
.L20:
Gt
b.lo .L4
.L3:
Ga
cmp x7,#60
mov x10,#60
csel x7,x10,x7,hi
Jg 7,192
lsl x7,x7,#3
Jg 7,200
Gz
JU 0,96,2,112
Gv
.L32:
Gi
cbz x10,.Le
Ge
GM
JO 14,9,15,16,10,17,12
GU
b .Lc
.Le:
J1
Jf 14,15,11,16
GU
.Lc:
Jg 3,176
add x29,sp,#256
Je 16,120
Jg 16,208
.L3d:
Gn
Jf 25,26,29,48
Gg
Je 28,192
.L2c:
JC
GE x0,x8,x9,x10,x11
GE x1,x12,x13,x14,x15
Gs
GE x2,x8,x9,x10,x11
GE x3,x12,x13,x14,x15
Gs
GE x4,x8,x9,x10,x11
GE x5,x12,x13,x14,x15
Gs
GE x6,x8,x9,x10,x11
GE x7,x12,x13,x14,x15
JQ 0,27,64,30,28,1
b.ne .L2c
str x27,[x29,#-8]
Je 16,208
subs x16,x16,#1
Jg 16,208
b.ne .L3d
GP
cmp x9,x1
b.ls .L3
.L4:
GO
.L5:
Gh
cbz x10,.L1b
Ge
GL
JO 23,9,24,16,10,17,12
b .L3b
.L1b:
Gy
Jf 23,24,11,16
.L3b:
Je 9,144
and x24,x24,x9
Gm
.L28:
J9
Jf 11,12,6,16
GK
adds x14,x14,x16
adc x15,x15,x17
JY 16,24,12,17
GI
JG
b.ne .L28
Gj
b.lo .L5
.L37:
JS 19,20,0,21,22,16
JS 23,24,32,25,26,48
JS 27,28,64,29,30,80
add sp,sp,#20480
.L38:
ret
.macro Za p0,p1,p2,p3
ldp x\p0,x\p1,[x\p2,#\p3]
.endm
.macro Zc p0,p1
adcs x\p0,x\p0,x\p1
.endm
.macro Zd p0,p1
mov x\p0,x\p1
.endm
.macro Ze p0,p1,p2,p3
stp x\p0,x\p1,[x\p2,#\p3]
.endm
.macro Zf p0,p1
add x\p0,sp,#\p1
.endm
.macro i
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
.endm
.macro Zg
ldp x19,x20,[sp,#16]
ldp x21,x22,[sp,#32]
ldp x23,x24,[sp,#48]
ldp x25,x26,[sp,#64]
ldp x27,x28,[sp,#80]
.endm
.macro Zh p0,p1,p2
umulh x\p0,x\p1,x\p2
.endm
.macro Zi p0,p1,p2,p3
mul x\p0,x\p1,x\p2
Zc \p3,\p0
.endm
.macro Zj p0,p1
adds x\p0,x\p0,x\p1
.endm
.macro Zk p0,p1
sbcs x\p0,x\p0,x\p1
.endm
.macro Zl p0,p1
adc x\p0,x\p0,x\p1
.endm
.macro Zm
Zd 3,22
Zd 4,23
bl .Lw0
.endm
.macro Zn
extr x5,x4,x3,#61
umulh x5,x5,x26
mul x6,x5,x19
mul x7,x5,x20
mul x8,x5,x21
mul x9,x5,x22
Zh 10,5,19
Zh 11,5,20
Zh 12,5,21
Zj 7,10
.endm
.macro Zo p0,p1,p2,p3,p4,p5,p6,p7
Za \p0,\p1,\p2,\p3
Ze \p4,\p5,\p6,\p7
Ze \p0,\p1,\p6,\p3
.endm
.macro Zp p0,p1
csel x\p0,x\p1,x\p0,hs
.endm
.macro Zr
Zd 0,25
Zd 1,21
bl .Lw3
.endm
.macro Zs p0,p1,p2,p3,p4,p5,p6,p7
Za \p0,\p1,\p2,\p3
Zo \p4,\p5,\p2,\p6,\p0,\p1,\p7,\p3
.endm
.macro j
Zd 19,0
Zd 20,1
Zd 21,2
Zd 22,3
.endm
.macro Zt p0,p1,p2
ldr x\p0,[x\p1,#\p2]
.endm
.macro Zu p0,p1,p2,p3,p4,p5
Za \p0,\p1,\p2,\p3
Zc \p4,\p0
Zc \p5,\p1
.endm
.macro Zv p0,p1,p2,p3
Zh \p0,\p1,\p2
Zc \p3,\p0
.endm
.macro Zw p0
sub x\p0,x\p0,#1
.endm
.macro Zx
Zd 0,19
Zd 1,19
.endm
.macro Zy
Ze 5,6,0,0
Ze 7,8,0,16
.endm
.macro o
Za 5,6,30,160
Zj 0,5
Zc 1,6
Zu 5,6,30,176,2,3
Zt 5,30,192
Zl 4,5
.endm
.macro Zz p0,p1
sbcs x\p0,x\p1,x\p0
.endm
.macro ZA
Zc 8,11
Zl 9,12
subs x0,x0,x6
Zk 1,7
Zk 2,8
sbc x3,x3,x9
.endm
.macro ZC
Zr
lsl x27,x27,#1
orr x27,x27,x0
add x28,x28,#1
Zw 25
.endm
.macro ZE p0,p1,p2
mul x\p0,x\p1,x\p2
.endm
.macro ZF
Zd 3,22
bl .Lw1
.endm
.macro ZG p0,p1,p2
add x\p0,x\p1,#\p2
.endm
.macro ZH
Zf 0,256
Zf 1,256
.endm
.macro ZI
Zs 5,6,24,0,7,8,16,19
Zs 5,6,24,32,7,8,48,19
.endm
.macro k
Za 5,6,1,0
Za 14,15,2,0
.endm
.macro ZJ
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
.endm
.macro ZK
ldp x19,x20,[sp,#16]
ldp x21,x22,[sp,#32]
.endm
.macro ZL
Zs 5,6,1,0,7,8,16,19
Zs 5,6,1,32,7,8,48,19
.endm
.macro ZM p0,p1,p2,p3,p4
Zf \p0,\p1
add x\p2,x\p0,x\p3,lsl #\p4
.endm
.macro l
Zd 2,22
Zd 3,23
bl .Lw8
.endm
.macro ZN
stp x29,x30,[sp,#0]
i
j
Zd 23,4
Zd 24,5
.endm
.macro ZP
subs x0,x0,x5
Zk 1,6
Zk 2,7
Zk 3,8
Zk 4,9
.endm
.macro ZQ p0
subs x\p0,x\p0,#1
.endm
.macro ZR p0
mov x\p0,#1
.endm
.macro ZS
lsr x27,x27,#1
Zw 28
add x25,x25,#1
.endm
.macro ZT p0,p1,p2
sbcs x\p0,x\p1,x\p2
.endm
.macro ZU
Zd 1,20
ZG 2,20,64
.endm
.macro ZV p0,p1,p2,p3,p4
Zh \p0,\p1,\p2
adcs x\p3,x\p4,x\p0
.endm
.macro ZW
Za 9,10,1,32
Zu 14,15,2,32,9,10
.endm
.macro ZX
Za 7,8,1,16
Zu 14,15,2,16,7,8
.endm
.p2align 4
.global _w19_mont8_mul_asm
_w19_mont8_mul_asm:
.Lw0:
stp x29,x30,[sp,#-96]!
i
Za 6,7,2,0
Za 8,9,2,16
Za 10,11,2,32
Za 12,13,2,48
Zd 19,zr
Zd 20,zr
Zd 21,zr
Zd 22,zr
Zd 23,zr
Zd 24,zr
Zd 25,zr
Zd 26,zr
Zd 27,zr
ZG 2,1,64
.Lww:
ldr x5,[x1],#8
ZE 14,5,6
Zj 19,14
Zi 14,5,7,20
Zi 14,5,8,21
Zi 14,5,9,22
Zi 14,5,10,23
Zi 14,5,11,24
Zi 14,5,12,25
Zi 14,5,13,26
Zl 27,zr
Zh 14,5,6
Zj 20,14
Zv 14,5,7,21
Zv 14,5,8,22
Zv 14,5,9,23
Zv 14,5,10,24
Zv 14,5,11,25
Zv 14,5,12,26
Zv 14,5,13,27
adc x28,xzr,xzr
ZE 5,19,4
Za 16,17,3,0
ZE 14,5,16
adds xzr,x19,x14
Zi 14,5,17,20
Za 16,17,3,16
Zi 14,5,16,21
Zi 14,5,17,22
Za 16,17,3,32
Zi 14,5,16,23
Zi 14,5,17,24
Za 16,17,3,48
Zi 14,5,16,25
Zi 14,5,17,26
Zc 27,zr
Zl 28,zr
Za 16,17,3,0
Zh 14,5,16
adds x19,x20,x14
ZV 14,5,17,20,21
Za 16,17,3,16
ZV 14,5,16,21,22
ZV 14,5,17,22,23
Za 16,17,3,32
ZV 14,5,16,23,24
ZV 14,5,17,24,25
Za 16,17,3,48
ZV 14,5,16,25,26
ZV 14,5,17,26,27
adc x27,x28,xzr
cmp x1,x2
b.ne .Lww
Za 6,7,3,0
Za 8,9,3,16
Za 10,11,3,32
Za 12,13,3,48
subs x6,x19,x6
Zz 7,20
Zz 8,21
Zz 9,22
Zz 10,23
Zz 11,24
Zz 12,25
Zz 13,26
Zz zr,27
Zp 19,6
Zp 20,7
Zp 21,8
Zp 22,9
Zp 23,10
Zp 24,11
Zp 25,12
Zp 26,13
Ze 19,20,0,0
Ze 21,22,0,16
Ze 23,24,0,32
Ze 25,26,0,48
Zg
ldp x29,x30,[sp],#96
ret
.Lw1:
k
Zj 5,14
Zc 6,15
ZX
ZW
Za 11,12,1,48
Zu 14,15,2,48,11,12
adc x13,xzr,xzr
Za 14,15,3,0
subs x16,x5,x14
ZT 17,6,15
Ze 16,17,0,0
Za 14,15,3,16
ZT 16,7,14
ZT 17,8,15
Ze 16,17,0,16
Za 14,15,3,32
ZT 16,9,14
ZT 17,10,15
Ze 16,17,0,32
Za 14,15,3,48
ZT 16,11,14
ZT 17,12,15
Ze 16,17,0,48
Zz zr,13
b.hs .Lwu
Zy
Ze 9,10,0,32
Ze 11,12,0,48
.Lwu:
ret
.Lwb:
k
subs x5,x5,x14
Zk 6,15
Za 7,8,1,16
Za 14,15,2,16
Zk 7,14
Zk 8,15
Za 9,10,1,32
Za 14,15,2,32
Zk 9,14
Zk 10,15
Za 11,12,1,48
Za 14,15,2,48
Zk 11,14
Zk 12,15
b.hs .Lwp
Za 14,15,3,0
Zj 5,14
Zc 6,15
Zu 14,15,3,16,7,8
Zu 14,15,3,32,9,10
Za 14,15,3,48
Zc 11,14
Zl 12,15
.Lwp:
Zy
Ze 9,10,0,32
Ze 11,12,0,48
ret
.Lw2:
k
Zj 5,14
Zc 6,15
Ze 5,6,0,0
ZX
Ze 7,8,0,16
ZW
Ze 9,10,0,32
Za 11,12,1,48
Za 14,15,2,48
Zc 11,14
Zl 12,15
Ze 11,12,0,48
ret
.global _w19_r2_sqr_asm
_w19_r2_sqr_asm:
.Lw8:
stp x29,x30,[sp,#-320]!
ZJ
j
Zf 0,192
ZU
bl .Lw2
Zf 0,256
ZG 1,20,64
ZG 2,20,64
bl .Lw2
ZH
Zf 2,256
bl .Lw2
ZH
Zf 2,192
bl .Lw2
Zf 0,64
ZU
Zd 3,21
Zd 4,22
bl .Lw0
Zf 0,128
Zf 1,192
Zf 2,256
Zd 3,21
Zd 4,22
bl .Lw0
ZG 0,19,64
Zf 1,64
Zf 2,64
Zd 3,21
bl .Lw1
Zf 0,192
ZG 1,19,64
ZG 2,19,64
Zd 3,21
bl .Lw1
Zf 0,256
Zf 1,192
ZG 2,19,64
Zd 3,21
bl .Lw1
Zd 0,19
Zf 1,128
Zf 2,256
Zd 3,21
bl .Lwb
ZK
ldp x29,x30,[sp],#320
ret
.global _w19_r2_mul_asm
_w19_r2_mul_asm:
.Lwc:
stp x29,x30,[sp,#-384]!
ZJ
str x23,[sp,#48]
j
Zd 23,4
Zf 0,256
ZU
bl .Lw2
Zf 0,320
Zd 1,21
ZG 2,21,64
bl .Lw2
Zf 0,64
Zd 1,20
Zd 2,21
Zm
Zf 0,128
ZG 1,20,64
ZG 2,21,64
Zm
Zf 0,192
Zf 1,256
Zf 2,320
Zm
Zf 0,320
Zf 1,64
Zf 2,128
ZF
ZG 0,19,64
Zf 1,192
Zf 2,320
Zd 3,22
bl .Lwb
Zf 0,256
Zf 1,128
Zf 2,128
ZF
ZH
Zf 2,256
ZF
ZH
Zf 2,128
ZF
Zd 0,19
Zf 1,64
Zf 2,256
ZF
ZK
ldr x23,[sp,#48]
ldp x29,x30,[sp],#384
ret
.Lw3:
lsr x14,x0,#6
ldr x15,[x1,x14,lsl #3]
and x14,x0,#63
lsr x15,x15,x14
and x0,x15,#1
ret
.global _w19_r2_pow_w4_asm
_w19_r2_pow_w4_asm:
sub sp,sp,#1280
ZN
Zf 0,224
Zd 1,20
Za 5,6,1,0
Za 7,8,1,16
Zy
Zs 5,6,1,32,7,8,48,0
Zs 5,6,1,64,7,8,80,0
Zs 5,6,1,96,7,8,112,0
Zf 0,96
Zf 1,224
l
ZR 25
.LwA:
ZM 14,224,0,25,7
sub x1,x0,#128
Zf 2,96
Zd 3,22
Zd 4,23
bl .Lwc
add x25,x25,#1
cmp x25,#8
b.lt .LwA
mov x25,#255
.Lwm:
Zr
cbnz x0,.Lwi
ZQ 25
b.ge .Lwm
ZI
stp xzr,xzr,[x19,#64]
stp xzr,xzr,[x19,#80]
stp xzr,xzr,[x19,#96]
stp xzr,xzr,[x19,#112]
b .Lw9
.Lwi:
mov x26,#0
.Lw6:
cmp x25,#0
b.lt .Lw9
Zr
cbnz x0,.Lwj
Zx
l
Zw 25
b .Lw6
.Lwj:
ZR 27
ZR 28
Zw 25
.Lws:
cmp x28,#4
b.ge .Lw4
cmp x25,#0
b.lt .Lw4
ZC
b .Lws
.Lw4:
tbnz x27,#0,.Lwy
ZS
b .Lw4
.Lwy:
lsr x27,x27,#1
cbnz x26,.Lwt
ZM 14,224,1,27,7
ZL
Zs 5,6,1,64,7,8,80,19
Zs 5,6,1,96,7,8,112,19
ZR 26
b .Lw6
.Lwt:
.Lwq:
Zx
l
ZQ 28
b.gt .Lwq
ZM 14,224,2,27,7
Zx
Zd 3,22
Zd 4,23
bl .Lwc
b .Lw6
.Lw9:
Zg
ldp x29,x30,[sp,#0]
add sp,sp,#1280
ret
.global _w19_mont8_pow_w4_asm
_w19_mont8_pow_w4_asm:
sub sp,sp,#704
ZN
Zf 0,160
Za 5,6,20,0
Za 7,8,20,16
Zy
Zs 5,6,20,32,7,8,48,0
Zf 0,96
Zf 1,160
Zf 2,160
Zm
ZR 25
.Lwz:
ZM 14,160,0,25,6
sub x1,x0,#64
Zf 2,96
Zm
add x25,x25,#1
cmp x25,#8
b.lt .Lwz
mov x25,#255
.Lwn:
Zr
cbnz x0,.Lwk
ZQ 25
b.ge .Lwn
ZI
b .Lwa
.Lwk:
mov x26,#0
.Lw7:
cmp x25,#0
b.lt .Lwa
Zr
cbnz x0,.Lwl
Zx
Zd 2,19
Zm
Zw 25
b .Lw7
.Lwl:
ZR 27
ZR 28
Zw 25
.Lwo:
cmp x28,#4
b.ge .Lw5
cmp x25,#0
b.lt .Lw5
ZC
b .Lwo
.Lw5:
tbnz x27,#0,.Lwx
ZS
b .Lw5
.Lwx:
lsr x27,x27,#1
cbnz x26,.Lwv
ZM 14,160,1,27,6
ZL
ZR 26
b .Lw7
.Lwv:
.Lwr:
Zx
Zd 2,19
Zm
ZQ 28
b.gt .Lwr
ZM 14,160,2,27,6
Zx
Zm
b .Lw7
.Lwa:
Zg
ldp x29,x30,[sp,#0]
add sp,sp,#704
ret
.p2align 4
.global _w19_la_row_tail_z6_batch_asm
_w19_la_row_tail_z6_batch_asm:
stp x29,x30,[sp,#-96]!
i
cbz x2,.Lwh
Zd 27,0
Zd 28,1
Zd 29,2
Zd 30,3
Za 19,20,30,0
Za 21,22,30,16
Za 23,24,30,32
Za 25,26,30,48
.Lwg:
Za 0,1,28,80
Za 2,3,28,96
Zt 4,28,112
Za 5,6,28,160
Zj 0,5
Zc 1,6
Zu 5,6,28,176,2,3
Zt 5,28,192
Zl 4,5
Za 5,6,28,120
Za 7,8,28,136
Zt 9,28,152
Za 10,11,28,200
Zj 5,10
Zc 6,11
Zu 10,11,28,216,7,8
Zt 10,28,232
Zl 9,10
ZP
b.hs .Lwe
o
.Lwe:
Zn
ZA
ZE 5,0,23
ZE 6,1,23
ZE 7,2,23
ZE 8,3,23
Zh 12,0,23
Zj 6,12
Zv 12,1,23,7
Zv 12,2,23,8
Zh 9,3,23
Zl 9,zr
ZE 12,0,24
Zj 6,12
Zi 12,1,24,7
Zi 12,2,24,8
Zi 12,3,24,9
adc x10,xzr,xzr
Zh 12,0,24
Zj 7,12
Zv 12,1,24,8
Zv 12,2,24,9
Zv 12,3,24,10
adc x11,xzr,xzr
ZE 12,0,25
Zj 7,12
Zi 12,1,25,8
Zi 12,2,25,9
Zi 12,3,25,10
Zl 11,zr
Zh 12,0,25
Zj 8,12
Zv 12,1,25,9
Zv 12,2,25,10
Zh 12,3,25
Zl 11,12
Za 0,1,28,0
Za 2,3,28,16
Zt 4,28,32
Za 12,13,28,200
Zj 0,12
Zc 1,13
Zu 12,13,28,216,2,3
Zt 12,28,232
Zl 4,12
Za 12,13,28,40
Za 14,15,28,56
Zt 16,28,72
Zt 17,28,160
Zj 12,17
Zt 17,28,168
Zc 13,17
Zt 17,28,176
Zc 14,17
Zt 17,28,184
Zc 15,17
Zt 17,28,192
Zl 16,17
subs x0,x0,x12
Zk 1,13
Zk 2,14
Zk 3,15
Zk 4,16
b.hs .Lwf
Za 12,13,30,160
Zj 0,12
Zc 1,13
Zu 12,13,30,176,2,3
Zt 12,30,192
Zl 4,12
.Lwf:
adds x0,x5,x0
adcs x1,x6,x1
adcs x2,x7,x2
adcs x3,x8,x3
Zc 9,4
Zc 10,zr
Zl 11,zr
Zd 4,zr
Za 12,13,30,64
Za 14,15,30,80
ZE 16,9,12
Zj 0,16
Zi 16,9,13,1
Zi 16,9,14,2
Zi 16,9,15,3
Zl 4,zr
Zh 16,9,12
Zj 1,16
Zv 16,9,13,2
Zv 16,9,14,3
Zh 16,9,15
Zl 4,16
Za 12,13,30,128
Za 14,15,30,144
ZE 16,11,12
Zj 0,16
Zi 16,11,13,1
Zi 16,11,14,2
Zi 16,11,15,3
Zl 4,zr
Zh 16,11,12
Zj 1,16
Zv 16,11,13,2
Zv 16,11,14,3
Zh 16,11,15
Zl 4,16
Za 12,13,30,96
Za 14,15,30,112
ZE 5,10,12
ZE 6,10,13
ZE 7,10,14
ZE 8,10,15
Zh 16,10,12
Zj 6,16
Zv 16,10,13,7
Zv 16,10,14,8
Zh 9,10,15
Zl 9,zr
ZP
b.hs .Lwd
o
.Lwd:
Zn
ZA
subs x6,x0,x19
ZT 7,1,20
ZT 8,2,21
ZT 9,3,22
Zp 0,6
Zp 1,7
Zp 2,8
Zp 3,9
stp x0,x1,[x27],#16
stp x2,x3,[x27],#16
add x28,x28,#240
ZQ 29
b.ne .Lwg
.Lwh:
Zg
ldp x29,x30,[sp],#96
ret
.macro W23_A5 a,c,e,f,g
adds x0,x0,\a
adcs x1,x1,\c
adcs x2,x2,\e
adcs x3,x3,\f
adc x4,x4,\g
.endm
.macro W23_S5 a,c,e,f,g
subs x0,x0,\a
sbcs x1,x1,\c
sbcs x2,x2,\e
sbcs x3,x3,\f
sbc x4,x4,\g
.endm
.macro W23_B5
ldp x0,x1,[x30,#72]
ldp x2,x3,[x30,#88]
ldr x4,[x30,#104]
.endm
.macro W23_MZA z,a0,a1,a2,a3,c0,c1
mul x12,x0,\z
adds \a0,\a0,x12
mul x12,x1,\z
adcs \a1,\a1,x12
mul x12,x2,\z
adcs \a2,\a2,x12
mul x12,x3,\z
adcs \a3,\a3,x12
adc \c0,\c1,xzr
umulh x12,x0,\z
adds \a1,\a1,x12
umulh x12,x1,\z
adcs \a2,\a2,x12
umulh x12,x2,\z
adcs \a3,\a3,x12
.endm
.macro W23_CF sc,oa,ob
ldp x12,x13,[x30,#\oa]
ldp x14,x15,[x30,#\ob]
mul x16,\sc,x12
adds x0,x0,x16
mul x16,\sc,x13
adcs x1,x1,x16
mul x16,\sc,x14
adcs x2,x2,x16
mul x16,\sc,x15
adcs x3,x3,x16
adcs x4,x4,xzr
adc x5,x5,xzr
umulh x16,\sc,x12
adds x1,x1,x16
umulh x16,\sc,x13
adcs x2,x2,x16
umulh x16,\sc,x14
adcs x3,x3,x16
umulh x16,\sc,x15
adcs x4,x4,x16
adc x5,x5,xzr
.endm
.macro W23_CS a,c,e,f,ta,tc,te,tf,m0,m1,m2,m3
subs \ta,\a,\m0
sbcs \tc,\c,\m1
sbcs \te,\e,\m2
sbcs \tf,\f,\m3
csel \a,\ta,\a,hs
csel \c,\tc,\c,hs
csel \e,\te,\e,hs
csel \f,\tf,\f,hs
.endm
.macro W23_MR
mul x9,x15,x7
mul x10,x9,x22
mul x11,x9,x23
mul x12,x9,x24
mul x13,x9,x25
adds xzr,x15,x10
adcs x15,x16,x11
adcs x16,x17,x12
adcs x17,x27,x13
adc x27,x19,xzr
umulh x10,x9,x22
umulh x11,x9,x23
umulh x12,x9,x24
umulh x13,x9,x25
adds x15,x15,x10
adcs x16,x16,x11
adcs x17,x17,x12
adc x27,x27,x13
.endm
.macro W23_M4_STEP la
mul x10,x0,\la
mul x11,x1,\la
mul x12,x2,\la
mul x13,x3,\la
adds x15,x15,x10
adcs x16,x16,x11
adcs x17,x17,x12
adcs x27,x27,x13
adc x19,xzr,xzr
umulh x10,x0,\la
umulh x11,x1,\la
umulh x12,x2,\la
umulh x13,x3,\la
adds x16,x16,x10
adcs x17,x17,x11
adcs x27,x27,x12
adc x19,x19,x13
W23_MR
.endm
.p2align 4
.global _w23_la_row_tail_u192_batch_asm
_w23_la_row_tail_u192_batch_asm:
cbz x2,.Lw23t_ret
stp x29,x30,[sp,#-96]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x26,[sp,#64]
stp x27,x28,[sp,#80]
mov x27,x0
mov x28,x1
mov x29,x2
mov x30,x3
ldp x19,x20,[x30,#0]
ldp x21,x22,[x30,#16]
ldp x23,x24,[x30,#32]
ldp x25,x26,[x30,#48]
.p2align 4
.Lw23t_lp:
ldp x13,x14,[x28,#160]
ldp x15,x16,[x28,#176]
ldp x17,x0,[x28,#192]
ldp x1,x2,[x28,#208]
ldp x3,x4,[x28,#224]
subs x13,x13,x0
sbcs x14,x14,x1
sbcs x15,x15,x2
sbcs x16,x16,x3
sbc x17,x17,x4
W23_B5
W23_A5 x13,x14,x15,x16,x17
ldp x5,x6,[x28,#80]
ldp x7,x8,[x28,#96]
ldp x9,x10,[x28,#112]
W23_A5 x5,x6,x7,x8,x9
ldp x5,x6,[x28,#128]
ldp x7,x8,[x28,#144]
W23_S5 x10,x5,x6,x7,x8
extr x5,x4,x3,#61
umulh x5,x5,x26
mul x6,x5,x19
mul x7,x5,x20
mul x8,x5,x21
mul x9,x5,x22
umulh x10,x5,x19
umulh x11,x5,x20
umulh x12,x5,x21
adds x7,x7,x10
adcs x8,x8,x11
adc x9,x9,x12
subs x0,x0,x6
sbcs x1,x1,x7
sbcs x2,x2,x8
sbc x3,x3,x9
mul x5,x0,x23
mul x6,x1,x23
mul x7,x2,x23
mul x8,x3,x23
umulh x12,x0,x23
adds x6,x6,x12
umulh x12,x1,x23
adcs x7,x7,x12
umulh x12,x2,x23
adcs x8,x8,x12
umulh x9,x3,x23
adc x9,x9,xzr
W23_MZA x24,x6,x7,x8,x9,x10,xzr
umulh x12,x3,x24
adcs x10,x10,x12
adc x11,xzr,xzr
W23_MZA x25,x7,x8,x9,x10,x11,x11
umulh x12,x3,x25
adc x11,x11,x12
W23_B5
W23_S5 x13,x14,x15,x16,x17
ldp x12,x13,[x28,#0]
ldp x14,x15,[x28,#16]
ldp x16,x17,[x28,#32]
W23_A5 x12,x13,x14,x15,x16
ldp x12,x13,[x28,#48]
ldp x14,x15,[x28,#64]
W23_S5 x17,x12,x13,x14,x15
adds x0,x0,x5
adcs x1,x1,x6
adcs x2,x2,x7
adcs x3,x3,x8
adcs x4,x4,x9
adcs x10,x10,xzr
adc x11,x11,xzr
mov x5,xzr
W23_CF x10,112,128
W23_CF x11,144,160
extr x6,x4,x3,#61
extr x7,x5,x4,#61
ldr x8,[x30,#64]
umulh x10,x6,x8
mul x12,x6,x26
adds x10,x10,x12
umulh x9,x6,x26
adc x9,x9,xzr
mul x12,x7,x8
adds x10,x10,x12
umulh x11,x7,x8
adcs x9,x9,x11
adc x11,xzr,xzr
mul x12,x7,x26
adds x9,x9,x12
umulh x12,x7,x26
adc x11,x11,x12
mul x12,x9,x19
mul x13,x9,x20
mul x14,x9,x21
mul x15,x9,x22
umulh x16,x9,x19
adds x13,x13,x16
umulh x16,x9,x20
adcs x14,x14,x16
umulh x16,x9,x21
adc x15,x15,x16
mul x16,x11,x19
adds x13,x13,x16
mul x16,x11,x20
adcs x14,x14,x16
mul x16,x11,x21
adc x15,x15,x16
umulh x16,x11,x19
adds x14,x14,x16
umulh x16,x11,x20
adc x15,x15,x16
subs x0,x0,x12
sbcs x1,x1,x13
sbcs x2,x2,x14
sbc x3,x3,x15
W23_CS x0,x1,x2,x3,x6,x7,x8,x9,x19,x20,x21,x22
stp x0,x1,[x27],#16
stp x2,x3,[x27],#16
add x28,x28,#240
subs x29,x29,#1
b.ne .Lw23t_lp
ldp x27,x28,[sp,#80]
ldp x25,x26,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#96
.Lw23t_ret:
ret
.p2align 4
.global _w23_mont4_r254_batch_asm
_w23_mont4_r254_batch_asm:
cbz x3,.Lw23m_ret
stp x29,x30,[sp,#-80]!
stp x19,x20,[sp,#16]
stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48]
stp x25,x27,[sp,#64]
mov x20,x0
mov x6,x1
mov x21,x2
mov x8,x3
ldp x22,x23,[x4,#0]
ldp x24,x25,[x4,#16]
ldr x7,[x4,#32]
.p2align 4
.Lw23m_lp:
ldp x0,x1,[x21],#16
ldp x2,x3,[x21],#16
ldp x4,x5,[x6],#16
mul x15,x0,x4
mul x16,x1,x4
mul x17,x2,x4
mul x27,x3,x4
umulh x10,x0,x4
umulh x11,x1,x4
umulh x12,x2,x4
umulh x13,x3,x4
adds x16,x16,x10
adcs x17,x17,x11
adcs x27,x27,x12
adc x19,x13,xzr
W23_MR
W23_M4_STEP x5
ldp x4,x5,[x6],#16
W23_M4_STEP x4
W23_M4_STEP x5
W23_CS x15,x16,x17,x27,x10,x11,x12,x13,x22,x23,x24,x25
stp x15,x16,[x20],#16
stp x17,x27,[x20],#16
subs x8,x8,#1
b.ne .Lw23m_lp
ldp x25,x27,[sp,#64]
ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32]
ldp x19,x20,[sp,#16]
ldp x29,x30,[sp],#80
.Lw23m_ret:
ret
