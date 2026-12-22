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
.macro L a,c,e
ldp x\a,x\c,[sp,#\e]
.endm
.macro K a,c,e
stp x\a,x\c,[sp,#\e]
.endm
.macro I a,c,e,f
J \a,\c
J \e,\f
.endm
.macro t
bl fp_mul
.endm
.macro O a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro z a,c
str x\a,[sp,#\c]
.endm
.macro A7
bl fp_add
.endm
.macro A2 a,c
ldr x\a,[sp,#\c]
.endm
.macro A3
bl fp_sub
.endm
.macro A0 a,c,e
sub x\a,x\c,#\e
.endm
.macro AG a,c
I 0,\a,1,\c
I 2,\a,3,\c
.endm
.macro A4 a,c,e,f
stp x\a,x\c,[x\e,#\f]
.endm
.macro Ap
J 0,zr
I 1,zr,4,25
J 5,24
.endm
.macro A9 a,c,e,f
I 0,\a,1,\c
I 2,\e,3,\f
.endm
.macro A1 a,c
mov w\a,#\c
.endm
.macro AM
t
I 2,0,3,1
.endm
.macro AZ
I 4,25,5,24
A7
.endm
.macro Ar a,c,e
cmp x1,x\a
ccmp x0,x\c,#0,eq
b.eq \e
.endm
.macro AC a,c
add x\a,sp,#\c
.endm
.macro C5 a,c,e,f
movk x\a,#\c,lsl #16
movk x\a,#\e,lsl #32
movk x\a,#\f,lsl #48
.endm
.macro AA a,c,e
ldp x\a,x\c,[x\e]
.endm
.macro C8
L 20,19,80
L 22,21,64
L 24,23,48
L 26,25,32
L 28,27,16
ldp x29,x30,[sp],#96
.endm
.macro AK a,c,e
ldur x\a,[x\c,#\e]
.endm
.macro A5 a,c
cmp x\a,#\c
.endm
.macro C9
L 24,23,272
L 26,25,256
L 28,27,240
L 29,30,224
add sp,sp,#320
ret
.endm
.macro C6 a,c,e
lsr x\a,x\c,#\e
lsl x\a,x\a,#\e
add x\c,x\a,x\c,lsr #\e
.endm
.macro AW a,c,e
csel x\a,x\c,x\e,lo
.endm
.macro Aq
I 4,27,5,26
A7
.endm
.macro AP a,c,e
stur x\a,[x\c,#\e]
.endm
.macro CA
L 26,25,128
L 28,27,112
L 29,30,96
add sp,sp,#192
ret
.endm
.macro Aa
bl fp_pow
.endm
.macro Ac a,c
str w\a,[sp,#\c]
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
.macro AX a,c,e,f
A0 4,\a,\c
I 2,\e,3,\f
.endm
.macro Ag a,c
umulh x\a,x\c,x\a
.endm
.macro Aw a,c,e,f,g
extr x\a,x\c,x\e,#\f
lsr x\g,x\c,#\f
.endm
.macro Ay a
stp xzr,xzr,[sp,#\a]
.endm
.macro Az a
bl fp_sqrt
cbz w0,\a
.endm
.macro CE
A8 10,-3689348814741910324
movk x10,#52429
.endm
.macro Ak a,c
ldr w\a,[sp,#\c]
.endm
.macro Ae a,c
lsr x\a,x\a,#\c
.endm
.macro C7
A0 4,29,128
I 2,0,3,1
.endm
.macro Ax
A7
I 2,0,3,1
.endm
.macro CF
I 4,21,5,20
A3
I 2,24,3,28
I 4,21,5,20
.endm
.macro AY a,c
t
I \a,0,\c,1
.endm
.macro CG a,c
lsr w\a,w\c,#2
lsl w\a,w\a,#2
add w\c,w\a,w\c,lsr #2
.endm
.macro C0
I 4,25,5,24
A3
.endm
.macro AE a,c
mov w\a,w\c
.endm
.macro CK
msub x10,x9,x25,x8
mul x9,x10,x9
.endm
.macro CN
subs x0,x8,x10
sbc x1,x9,x11
ret
.endm
.macro CP
K 29,30,224
AC 29,224
K 24,23,272
.endm
.macro AF a,c
cmp x\a,x\c
.endm
.macro CR
and x9,x8,x21
and x8,x8,x20
.endm
.macro C1 a
subs w\a,w\a,#1
.endm
.macro C2 a
cinc x\a,x\a,hs
.endm
.macro C3 a
add w\a,w\a,#1
.endm
.macro CT
L 20,19,176
L 22,21,160
.endm
.macro CU
L 20,19,304
L 22,21,288
.endm
.macro CW
and x10,x10,#0x6
A5 10,2
.endm
.macro Am a,c,e
stp x\a,x\c,[x\e]
.endm
.macro C4 a,c,e
J 4,\a
L 1,0,\c
J \e,24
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
.type s2_wf_upper_step,%function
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
.file	"w13_fb_roots_p66.c"
.globl w13_fb_roots_p66
.type w13_fb_roots_p66,@function
w13_fb_roots_p66:
stp x29,x30,[sp,#-96]!
K 28,27,16
mov x29,sp
K 26,25,32
K 24,23,48
K 22,21,64
K 20,19,80
Af 704
A1 28,-1
z 3,336
cbz x3,.Lq0
cbz x4,.Lq0
J 27,5
cbz x5,.Lq0
J 26,6
cbz x6,.Lq0
J 23,7
cbz x7,.Lq0
J 24,1
A5 1,3
b.hi .Lq0
J 25,0
tbz w25,#0,.Lq0
A5 25,23
sbcs xzr,x24,xzr
b.lo .Lq0
A1 8,5
AE 28,zr
str wzr,[x23]
and x8,x25,x8
A5 8,1
A6 .Lq0
A1 8,2
msub x9,x25,x25,x8
A5 24,0
A1 11,128
A1 12,64
J 19,2
csel w11,w12,w11,eq
A1 12,1
z 4,312
A4 25,24,29,-128
stur wzr,[x29,#-28]
mul x9,x9,x25
CK
CK
csel x10,x25,x24,eq
clz x10,x10
msub x8,x9,x25,x8
mul x8,x8,x9
A8 9,-2
madd x9,x8,x25,x9
mul x8,x9,x8
sub w9,w11,w10
lsl x12,x12,x9
tst x9,#0x40
and x9,x25,#0x7
z 9,328
sub w9,w10,w11
csel x10,xzr,x12,ne
csel x11,x12,xzr,ne
add w22,w9,#128
subs x20,x10,x25
sbc x21,x11,x24
AP 8,29,-112
.Lq0k:
AG 20,21
AZ
J 20,0
C1 22
J 21,1
A6 .Lq0k
A1 22,32
I 0,20,1,21
A4 20,21,29,-96
.Lq0j:
I 2,0,3,1
AZ
C1 22
A6 .Lq0j
C7
t
C7
t
A4 0,1,29,-80
AG 20,21
AZ
I 2,0,3,1
Ap
K 3,2,360
A3
A0 2,29,128
A0 3,29,144
Az .Lqb
A8 8,-6148914691236517206
stp xzr,xzr,[x29,#-160]
movk x8,#43691
Ag 8,25
C6 9,8,1
sub x8,x25,x8
add x9,x24,x8
subs x10,x9,#3
csel x9,x9,x10,lo
A5 24,0
csel x20,x9,x8,ne
A5 20,1
A6 .LqR
O 2,3,29,-96
C4 25,360,5
Ax
Ap
A3
A0 2,29,128
A0 3,29,160
Az .Lq6
z 20,216
subs x20,x25,#1
A8 8,-1
adc x21,x24,x8
J 0,20
K 27,26,264
J 1,21
z 23,8
bl u128_div3
O 8,9,29,-160
K 1,0,120
K 8,9,88
adds x8,x25,#1
z 8,392
cinc x22,x24,hs
b .LqC
.LqR:
A5 20,2
A6 .Lqb
adds x0,x25,#1
z 20,216
cinc x22,x24,hs
K 27,26,264
J 1,22
z 23,8
z 0,392
bl u128_div3
subs x20,x25,#1
A8 8,-1
K 1,0,120
adc x21,x24,x8
Ay 88
.LqC:
A1 8,25
O 26,23,29,-80
subs x9,x8,x25
A0 4,29,128
ngc x10,x24
ngcs xzr,x24
AW 0,8,9
AW 1,zr,10
I 2,26,3,23
t
K 1,0,200
A0 4,29,128
A1 0,18
I 1,zr,2,26
J 3,23
t
K 1,0,184
A0 4,29,128
A1 0,5
I 1,zr,2,26
J 3,23
t
K 1,0,168
L 1,0,360
I 4,25,5,24
I 2,0,3,1
Ax
I 4,25,5,24
I 23,0,27,1
A7
I 2,23,3,27
AZ
AK 15,29,-136
adds x13,x19,#1
A8 9,-1
cset w14,hs
subs x10,x25,#2
AE 28,zr
z 15,248
AK 15,29,-144
adc x8,x24,x9
K 8,10,280
subs x8,x25,#3
z 15,240
A2 15,392
adc x9,x24,x9
extr x8,x9,x8,#2
AF 13,25
K 1,0,72
extr x15,x22,x15,#1
sbcs xzr,x14,x24
Ay 344
z 8,304
lsr x8,x9,#2
cset w10,lo
z 15,64
lsr x15,x22,#1
AW 11,zr,24
AW 12,zr,25
A5 24,0
z 8,296
z 15,56
extr x15,x21,x20,#1
csinc w8,w10,wzr,eq
Ac 8,52
subs x8,x13,x12
z 15,384
lsr x15,x21,#1
z 8,40
sbc x8,x14,x11
z 8,32
A1 8,1
Ay 104
Ac zr,160
Ac zr,324
z 15,376
K 14,13,16
K 27,23,224
.LqB:
L 20,21,240
Ac 8,260
tbnz w8,#0,.LqA
L 2,3,240
Ap
A3
I 20,0,21,1
.LqA:
L 1,0,184
AX 29,128,20,21
AM
C4 25,200,5
Ax
Ap
A3
L 27,22,224
I 23,0,19,1
AX 29,128,20,21
z 20,392
I 0,22,1,27
AM
C4 25,168,5
A3
A2 8,216
I 20,0,26,1
A5 8,1
A6 .Lqz
AG 20,26
AZ
I 2,20,3,26
AZ
L 2,3,88
A0 4,29,128
AM
I 0,23,1,19
AZ
I 2,0,3,1
A0 4,29,128
I 0,22,1,27
t
orr x8,x0,x1
cbz x8,.Lq7
L 3,2,120
A0 4,29,128
Aa
O 9,8,29,-96
AF 1,8
ccmp x0,x9,#0,eq
b.eq .Lqy
b .Lq7
.Lqz:
A0 4,29,128
A9 22,27,23,19
AY 19,23
A0 4,29,128
L 1,0,72
I 2,20,3,26
t
L 5,4,120
I 2,0,3,1
A0 6,29,128
I 0,19,1,23
bl fp2_cardano_splits
cbz w0,.Lq7
.Lqy:
Ak 8,160
cbnz w8,.Lqv
L 1,0,32
Ak 8,52
tbnz w8,#0,.Lqw
L 10,9,16
udiv x8,x9,x25
msub x0,x8,x25,x9
cbz x10,.Lqx
A8 8,-1
udiv x8,x8,x25
mneg x9,x8,x25
mul x8,x8,x25
AF 9,25
csneg x8,xzr,x8,eq
madd x8,x8,x10,x0
udiv x9,x8,x25
msub x0,x9,x25,x8
.Lqx:
J 1,zr
.Lqw:
O 20,19,29,-80
AX 29,128,20,19
t
K 1,0,344
L 1,0,56
AX 29,128,20,19
t
K 1,0,104
.Lqv:
O 19,23,29,-96
J 3,21
A2 20,392
I 4,25,5,24
I 0,19,1,23
J 2,20
A7
A4 0,1,29,-208
J 0,zr
I 1,zr,2,20
I 3,21,4,25
J 5,24
A3
K 1,0,152
I 2,19,3,23
A4 0,1,29,-192
Ap
A3
AE 22,zr
J 20,zr
J 26,zr
K 1,0,136
A4 0,1,29,-176
stp xzr,xzr,[x29,#-224]
.Lqu:
L 3,2,376
A0 6,29,128
A2 4,392
AC 7,432
I 0,20,1,26
J 5,21
bl poly3_pow_lin_m1
L 0,1,432
I 2,19,3,23
C0
K 0,1,432
A0 0,29,208
AC 1,432
A0 2,29,128
A0 3,29,224
bl poly3_split_root
AE 27,0
A9 20,26,19,23
AZ
cmp w22,#62
b.hi .Lqt
I 20,0,26,1
C3 22
cbz w27,.Lqu
.Lqt:
cbz w27,.Lq6
O 21,19,29,-224
J 4,25
L 1,0,136
I 5,24,2,21
J 3,19
A7
AX 29,128,21,19
I 22,0,23,1
AM
C4 25,152,5
A7
z 0,392
J 26,1
A0 4,29,128
AG 22,23
AY 27,20
A2 2,392
L 1,0,224
A0 4,29,128
J 3,26
AM
I 0,27,1,20
C0
A0 2,29,128
AC 3,416
Az .Lq6
J 0,zr
I 1,zr,2,22
I 3,23,4,25
J 5,24
A3
L 26,23,416
I 4,25,5,24
I 20,0,22,1
K 21,19,432
I 2,26,3,23
A7
L 21,19,104
AX 29,128,19,21
t
K 0,1,448
A9 20,22,26,23
C0
AX 29,128,19,21
t
J 27,zr
K 0,1,464
.Lqs:
AC 8,432
cmp w28,#5
add x8,x8,x27
AA 23,19,8
b.gt .Lqr
A0 4,29,128
I 0,23,1,19
A1 2,1
J 3,zr
t
A2 8,336
str x0,[x8,w28,sxtw #3]
A2 8,312
str x1,[x8,w28,sxtw #3]
C3 28
.Lqr:
A0 4,29,128
AG 23,19
t
O 22,21,29,-96
I 20,0,26,1
I 2,23,3,19
I 4,25,5,24
I 0,22,1,21
A3
AX 29,128,20,26
t
I 2,22,3,21
C0
AX 29,128,23,19
t
L 26,20,360
I 4,25,5,24
I 2,20,3,26
A3
AX 29,128,23,19
AM
A0 4,29,128
L 1,0,344
t
I 2,20,3,26
AZ
I 2,0,3,1
Ap
A3
orr x8,x0,x1
cbz x8,.Lq2
A2 8,328
I 26,0,23,1
A5 8,3
A6 .Lqq
L 3,2,296
A0 4,29,128
I 0,26,1,23
Aa
C7
I 19,0,20,1
AM
A0 4,29,128
I 0,26,1,23
t
Ar 21,22,.Lqp
b .Lq2
.Lqq:
A0 2,29,128
AC 3,400
I 0,26,1,23
Az .Lq2
L 0,1,400
A0 4,29,128
L 3,2,280
Aa
I 19,0,20,1
.Lqp:
Ak 22,324
add w21,w22,#2
cmp w21,#12
b.hi .Lq2
A0 4,29,128
I 0,19,1,20
A1 2,1
J 3,zr
t
L 11,10,264
add w8,w22,#1
subs x9,x25,x0
Ac 21,324
str x0,[x11,w22,uxtw #3]
str x1,[x10,w22,uxtw #3]
str x9,[x11,w8,uxtw #3]
sbc x9,x24,x1
str x9,[x10,w8,uxtw #3]
.Lq2:
add x27,x27,#16
A5 27,48
A6 .Lqs
A1 8,1
Ac 8,160
.Lq7:
Ak 9,260
AE 8,zr
tbnz w9,#0,.LqB
A2 8,8
Ak 9,324
str w9,[x8]
b .Lq0
.Lqb:
AE 28,zr
b .Lq0
.Lq6:
A1 28,-2
.Lq0:
AE 0,28
add sp,sp,#704
C8
ret
.Lq0n:
.type fp_add,@function
fp_add:
adds x8,x2,x0
adc x9,x3,x1
AF 8,4
sbcs xzr,x9,x5
AW 10,zr,4
AW 11,zr,5
CN
.Lq0m:
.type fp_sub,@function
fp_sub:
subs x8,x0,x2
sbc x9,x1,x3
sbcs xzr,x1,x3
AW 10,4,zr
AW 11,5,zr
adds x0,x8,x10
adc x1,x9,x11
ret
.Lq0l:
.type fp_sqrt,@function
fp_sqrt:
Af 144
K 20,19,128
J 19,3
orr x8,x0,x1
K 29,30,48
AC 29,48
K 28,27,64
K 26,25,80
K 24,23,96
K 22,21,112
cbz x8,.Lqo
ldr x8,[x2]
I 21,1,20,0
J 22,2
mvn w9,w8
tst x9,#0x3
A6 .Lqn
ldr x9,[x22,#8]
adds x8,x8,#1
I 0,20,1,21
J 4,22
C2 9
Aw 2,9,8,2,3
Aa
I 2,0,3,1
I 4,22,23,0
J 24,1
t
Ar 21,20,.Lq9
b .Lq4
.Lqo:
J 23,zr
J 24,zr
b .Lq9
.Lqn:
J 0,22
z 19,24
bl fp_ts_prepare
O 8,9,22,64
I 0,20,1,21
J 4,22
Aw 2,9,8,1,3
Aa
I 25,0,26,1
A9 20,21,25,26
J 4,22
K 21,20,8
t
I 2,25,3,26
J 4,22
A4 1,0,29,-16
t
O 23,21,22,32
Ar 21,23,.Lqi
O 27,28,22,80
J 25,0
ldr w19,[x22,#96]
J 26,1
.Lqm:
AG 25,26
J 4,22
t
cmp w19,#1
A1 24,1
cset w8,gt
Ar 21,23,.Lq5
cmp w19,#2
b.lt .Lq5
.Lql:
I 2,0,3,1
J 4,22
t
C3 24
cmp w24,w19
cset w8,lt
Ar 21,23,.Lq5
cmp w24,w19
b.lt .Lql
.Lq5:
cbz w8,.Lq4
mvn w8,w24
add w19,w19,w8
cmp w19,#1
b.lt .Lqj
.Lqk:
AG 27,28
J 4,22
t
J 27,0
C1 19
J 28,1
A6 .Lqk
.Lqj:
AG 27,28
J 4,22
AY 19,20
A9 25,26,19,20
J 4,22
AY 25,26
J 2,27
O 1,0,29,-16
I 3,28,4,22
t
AF 26,21
I 27,19,28,20
ccmp x25,x23,#0,eq
AE 19,24
A4 1,0,29,-16
A6 .Lqm
.Lqi:
O 24,23,29,-16
I 4,22,0,23
I 1,24,2,23
J 3,24
t
L 9,8,8
A2 19,24
AF 1,9
ccmp x0,x8,#0,eq
A6 .Lq4
.Lq9:
A1 0,1
Am 23,24,19
b .Lqh
.Lq4:
AE 0,zr
.Lqh:
L 20,19,128
L 22,21,112
L 24,23,96
L 26,25,80
L 28,27,64
L 29,30,48
add sp,sp,#144
ret
.Lq0w:
.type u128_div3,@function
u128_div3:
A8 8,-6148914691236517206
subs x10,x1,#3
A8 11,6148914691236517205
movk x8,#43691
csel x10,x1,x10,lo
A5 1,2
Ag 8,0
mul x11,x10,x11
lsr x9,x8,#1
lsl x9,x9,#1
add x9,x9,x8,lsr #1
sub x9,x0,x9
add x9,x10,x9
cset x10,hi
A5 9,2
cset w9,hi
adds x8,x11,x8,lsr #1
C2 10
adds x0,x8,x9
cinc x1,x10,hs
ret
.Lq0v:
.type fp_mul,@function
fp_mul:
mul x9,x2,x0
ldr x8,[x4,#16]
AR 10,2,0
AR 11,3,0
mul x14,x8,x9
mul x12,x3,x0
AA 17,0,4
mul x15,x2,x1
AR 13,2,1
mul x16,x3,x1
adds x12,x15,x12
AR 1,17,14
adc x11,x13,x11
adds x10,x12,x10
mul x3,x0,x14
adc x11,x16,x11
AR 2,0,14
adds x10,x1,x10
mul x14,x17,x14
cset w12,hs
adds x10,x10,x3
C2 12
adds x11,x2,x11
cset w13,hs
cmn x14,x9
adcs x9,x10,xzr
mul x8,x8,x9
adcs x11,x11,x12
AR 10,17,8
AR 15,0,8
mul x14,x0,x8
mul x8,x17,x8
adc x12,x15,x13
adds x10,x10,x11
cset w11,hs
adds x10,x10,x14
C2 11
cmn x8,x9
adcs x8,x10,xzr
adc x9,x11,x12
AF 8,17
sbcs xzr,x9,x0
AW 10,zr,17
AW 11,zr,0
CN
.Lq0u:
.type fp_pow,@function
fp_pow:
stp x29,x30,[sp,#-80]!
K 22,21,48
orr x8,x2,x3
mov x29,sp
K 20,19,64
O 21,20,4,32
K 26,25,16
K 24,23,32
cbz x8,.Lq0g
I 19,4,22,3
I 24,2,23,1
J 25,0
A1 26,1
.Lq0i:
tbz w24,#0,.Lq0h
A9 21,20,25,23
J 4,19
AY 21,20
.Lq0h:
AG 25,23
J 4,19
t
lsr x8,x22,#1
AF 26,24
extr x24,x22,x24,#1
I 25,0,23,1
ngcs xzr,x22
J 22,8
b.lo .Lq0i
.Lq0g:
I 0,21,1,20
L 20,19,64
L 22,21,48
L 24,23,32
L 26,25,16
ldp x29,x30,[sp],#80
ret
.Lq0t:
.type fp2_cardano_splits,@function
fp2_cardano_splits:
Af 192
clz x8,x5
clz x9,x4
A1 10,63
eor w8,w8,#0x7f
sub w9,w10,w9
A5 5,0
K 28,27,112
csel w28,w9,w8,eq
K 29,30,96
AC 29,96
cmp w28,#1
K 24,23,144
J 23,2
K 20,19,176
J 20,3
K 26,25,128
K 22,21,160
A4 4,5,29,-40
b.lt .Lq0d
AA 27,26,6
I 25,0,22,1
AP 6,29,-24
stp x0,x1,[sp]
K 23,20,16
AP 26,29,-16
.Lq0f:
A0 8,28,1
AG 23,20
I 4,27,5,26
AP 8,29,-8
A7
I 2,23,3,20
Aq
I 19,0,21,1
A9 25,22,23,20
Aq
AK 5,29,-16
I 24,0,26,1
A9 25,22,19,21
J 4,27
A3
I 2,0,3,1
I 0,24,1,26
O 24,26,29,-24
J 4,24
AY 19,21
A9 25,22,23,20
J 4,24
AM
Aq
I 23,0,20,1
A9 19,21,23,20
Aq
O 9,10,29,-40
A0 8,28,65
A5 28,64
I 25,0,22,1
lsr x8,x10,x8
AK 10,29,-8
lsr x9,x9,x10
csel x8,x8,x9,hi
tbz w8,#0,.Lq0e
ldp x21,x28,[sp]
I 0,25,1,22
I 4,24,2,21
J 3,28
t
J 26,22
J 22,25
K 1,0,40
L 25,19,16
I 0,23,1,20
I 4,24,2,25
J 3,19
t
z 1,32
J 1,26
AK 26,29,-16
J 24,0
I 0,22,2,23
I 3,20,4,27
J 5,26
A7
I 20,0,22,1
A9 21,28,25,19
Aq
AK 4,29,-24
I 2,0,3,1
I 0,20,1,22
t
A2 19,32
I 20,0,23,1
J 0,24
I 2,24,4,27
J 1,19
I 3,19,5,26
A7
I 2,24,3,19
Aq
L 28,21,40
I 2,0,3,1
I 4,27,5,26
I 0,21,1,28
A3
I 25,0,22,1
A9 20,23,21,28
I 4,27,5,26
A3
I 2,24,3,19
I 4,27,5,26
A3
I 23,0,20,1
.Lq0e:
AK 28,29,-8
add x8,x28,#1
A5 8,1
b.hi .Lq0f
.Lq0d:
orr x8,x23,x20
CT
A5 8,0
L 24,23,144
cset w0,eq
CA
.Lq0s:
.type poly3_pow_lin_m1,@function
poly3_pow_lin_m1:
Af 320
O 9,8,6,32
clz x10,x2
A1 11,62
AA 12,13,6
sub w10,w11,w10
A5 3,0
A1 11,63
CP
csel w24,w10,w11,eq
K 22,21,288
J 21,0
K 20,19,304
J 20,1
K 28,27,240
K 26,25,256
A4 4,5,29,-96
A4 0,1,29,-64
A4 9,8,29,-48
z 13,88
K 2,12,72
stp xzr,xzr,[x29,#-32]
tbnz w24,#31,.Lq08
J 22,6
K 7,6,8
K 21,20,56
.Lq0c:
O 2,3,29,-96
A0 0,29,64
A0 5,29,64
J 4,22
bl poly3_sqr_m1
A2 8,72
lsr x8,x8,x24
tbz w8,#0,.Lq09
O 8,9,29,-48
J 4,22
O 23,19,29,-32
O 2,3,29,-96
O 25,26,29,-64
AP 8,29,-104
orr x8,x21,x20
I 0,23,1,19
z 9,112
z 8,104
t
L 28,27,80
I 20,0,21,1
A9 23,19,20,21
I 4,28,5,27
Ax
J 0,zr
I 1,zr,4,28
J 5,27
A3
z 0,96
I 0,25,2,20
AP 1,29,-80
I 1,26,3,21
I 4,28,5,27
z 25,24
z 26,48
A7
J 21,0
AP 1,29,-72
AK 0,29,-104
A2 1,112
I 2,23,3,19
I 4,28,5,27
K 23,19,32
A7
A2 8,104
I 19,0,20,1
cbz x8,.Lq0b
L 27,26,56
J 4,22
L 25,23,80
A2 2,24
A2 3,48
I 0,27,1,26
AM
A2 0,96
AK 1,29,-80
I 4,25,5,23
A7
AK 2,29,-104
A2 3,112
J 28,0
AP 1,29,-80
I 0,27,1,26
J 4,22
t
J 3,1
AK 1,29,-72
J 2,0
I 0,21,4,25
J 5,23
A7
L 2,3,32
J 21,0
AP 1,29,-72
I 0,27,1,26
J 4,22
AM
I 0,19,1,20
I 4,25,5,23
A7
I 19,0,20,1
b .Lq0a
.Lq0b:
A2 28,96
.Lq0a:
O 9,8,29,-80
A4 19,20,29,-32
A2 22,16
A4 21,8,29,-48
L 21,20,56
A4 28,9,29,-64
.Lq09:
A5 24,0
sub x24,x24,#1
b.gt .Lq0c
O 21,20,29,-64
A2 7,8
O 9,8,29,-48
O 11,10,29,-32
b .Lq07
.Lq08:
J 11,zr
J 10,zr
.Lq07:
Am 21,20,7
CU
A4 9,8,7,16
A4 11,10,7,32
C9
.Lq0r:
.type poly3_split_root,@function
poly3_split_root:
Af 320
AA 10,9,0
CP
O 13,12,0,32
K 20,19,304
A4 10,9,29,-80
J 20,2
O 11,9,0,16
K 28,27,240
AA 24,23,2
K 26,25,256
K 22,21,288
A4 11,9,29,-64
O 9,8,2,32
A4 13,12,29,-48
Ay 128
A4 9,8,29,-32
AA 10,8,1
K 10,8,80
O 9,8,1,16
K 9,8,96
O 10,8,1,32
AC 9,80
K 10,8,112
A1 8,2
.Lq06:
add x10,x9,w8,uxtw #4
ldp x10,x11,[x10]
orr x10,x10,x11
cbnz x10,.Lq05
sub w8,w8,#1
cmn w8,#1
A6 .Lq06
b .Lq1
.Lq05:
cbz w8,.Lq1
subs x26,x24,#2
A8 9,-1
z 3,16
adc x3,x23,x9
stp x13,x12,[sp]
A1 19,3
AC 16,80
z 3,32
.LqT:
AE 22,8
add x8,x16,w8,uxtw #4
I 2,26,4,20
AA 0,1,8
Aa
bic w8,w22,w22,asr #31
I 27,0,28,1
J 21,zr
ubfiz x9,x8,#4,#32
add w8,w8,#1
K 22,8,40
add x22,x9,#16
.LqU:
AC 8,80
I 2,27,3,28
add x25,x8,x21
J 4,20
AA 0,1,25
t
add x21,x21,#16
AC 16,80
Am 0,1,25
AF 22,21
A6 .LqU
A2 0,40
subs w8,w19,w0
Ac 8,76
b.ge .LqV
A0 17,29,80
b .LqZ
.LqV:
sxtw x10,w19
sxtw x8,w0
A0 17,29,80
z 26,24
z 8,56
.LqW:
add x8,x17,x10,lsl #4
A0 9,29,80
z 10,64
AA 28,27,8
orr x8,x28,x27
cbz x8,.LqY
Ak 8,76
A2 22,48
AC 21,80
add x26,x9,w8,sxtw #4
.LqX:
ldp x2,x3,[x21],#16
AA 25,19,26
I 0,28,1,27
J 4,20
AM
I 0,25,1,19
I 4,24,5,23
A3
subs x22,x22,#1
stp x0,x1,[x26],#16
A6 .LqX
.LqY:
L 8,9,56
A0 17,29,80
AF 9,8
Ak 8,76
A0 19,9,1
J 10,19
sub w8,w8,#1
Ac 8,76
b.gt .LqW
A2 26,24
A2 0,40
AC 16,80
.LqZ:
AE 8,19
tbnz w19,#31,.Lqg
.Lq00:
add x9,x17,w8,uxtw #4
ldp x9,x10,[x9]
orr x9,x9,x10
cbnz x9,.Lq01
cmp w8,#0
sub w8,w8,#1
b.gt .Lq00
b .Lqg
.Lq01:
J 9,zr
.Lq02:
add x10,x16,x9
add x13,x17,x9
add x9,x9,#16
AA 11,12,10
A5 9,64
AA 15,14,13
Am 11,12,13
Am 15,14,10
A6 .Lq02
A2 3,32
AE 19,0
cbz w8,.Lq1
b .LqT
.Lqg:
cmp w0,#2
b.eq .Lq03
cmp w0,#1
A6 .Lq1
L 2,3,80
J 0,zr
J 1,zr
b .Lq04
.Lq1:
AE 0,zr
b .LqS
.Lq03:
L 0,1,96
ldp x2,x3,[sp]
.Lq04:
I 4,24,5,23
A3
A2 8,16
Am 0,1,8
A1 0,1
.LqS:
CU
C9
.Lq0q:
.type fp_ts_prepare,@function
fp_ts_prepare:
ldr w8,[x0,#100]
cbz w8,.LqQ
ret
.LqQ:
stp x29,x30,[sp,#-96]!
K 24,23,48
A8 9,-1
AE 10,zr
K 22,21,64
AA 22,23,0
K 20,19,80
J 19,0
mov x29,sp
K 28,27,16
subs x8,x22,#1
K 26,25,32
adc x9,x23,x9
tbnz w8,#0,.LqO
I 11,8,20,9
.LqP:
extr x21,x20,x11,#1
Ae 20,1
AE 12,11
C3 10
J 11,21
tbz w12,#1,.LqP
b .LqN
.LqO:
I 21,8,20,9
.LqN:
A8 11,-6148914691236517206
str w10,[x19,#96]
movk x11,#43691
A4 21,20,19,64
AR 12,22,11
C6 13,12,1
sub x10,x22,x12
cbz x23,.LqM
add x10,x10,x23
A8 12,-6148914691236517206
madd x10,x10,x11,x12
A8 11,6148914691236517205
AF 10,11
b.lo .LqL
CE
AR 11,22,10
C6 12,11,2
sub x11,x22,x11
add x11,x11,x23
Ag 10,11
CG 12,10
sub w10,w11,w10
CW
b.eq .LqJ
A8 10,9363
C5 10,37449,18724,9362
Ag 10,22
sub x11,x22,x10
add x10,x10,x11,lsr #1
Ae 10,2
sub x10,x10,x10,lsl #3
add x10,x22,x10
add x10,x10,x23,lsl #1
b .Lqf
.LqM:
A5 10,2
A6 .LqK
.LqL:
A1 0,3
b .Lq8
.LqK:
CE
Ag 10,22
CG 11,10
sub w10,w22,w10
CW
J 10,22
A6 .Lqf
.LqJ:
A1 0,5
b .Lq8
.Lqf:
A8 11,9363
C5 11,37449,18724,9362
Ag 11,10
sub x12,x10,x11
add x11,x11,x12,lsr #1
A1 12,104
Ae 11,2
sub x11,x11,x11,lsl #3
add x10,x10,x11
A1 11,1
lsl x11,x11,x10
A5 10,6
and x10,x11,x12
ccmp x10,#0,#4,ls
b.eq .LqI
A1 0,7
.Lq8:
O 2,3,19,48
I 1,zr,4,19
AY 26,27
.Lqe:
A9 26,27,21,20
J 4,19
Aa
A1 8,1
A4 0,1,19,80
str w8,[x19,#100]
C8
ret
.LqI:
A8 11,35747
A1 12,11
C5 11,47662,41704,11915
AR 10,22,11
Ae 10,1
msub x10,x10,x12,x22
cbz x23,.LqH
add x12,x23,x23,lsl #2
add x10,x12,x10
A1 12,11
Ag 11,10
Ae 11,1
msub x10,x11,x12,x10
.LqH:
sub x10,x10,#2
A5 10,8
b.hi .Lqc
A1 11,369
lsr w10,w11,w10
tbz w10,#0,.Lqc
A1 0,11
b .Lq8
.Lqc:
O 2,3,19,48
A1 0,13
I 1,zr,4,19
Aw 24,9,8,1,25
AY 26,27
A1 28,243
.LqG:
I 0,26,1,27
I 2,24,3,25
J 4,19
Aa
O 9,8,19,32
AF 1,8
ccmp x0,x9,#0,eq
A6 .Lqe
I 2,0,3,1
I 0,26,1,27
I 4,22,5,23
A7
J 26,0
C1 28
J 27,1
A6 .LqG
b .Lqe
.Lq0p:
.type poly3_sqr_m1,@function
poly3_sqr_m1:
Af 192
K 28,27,112
K 26,25,128
AA 26,25,0
K 22,21,160
K 20,19,176
AA 21,20,4
z 3,48
O 28,3,0,32
K 29,30,96
AC 29,96
J 1,25
K 24,23,144
O 23,22,0,16
AP 5,29,-40
I 24,4,0,26
z 2,40
I 2,28,4,21
J 5,20
AP 3,29,-24
A7
I 19,0,27,1
AG 26,25
J 4,24
t
A4 1,0,29,-16
A9 19,27,23,22
I 4,21,5,20
Ax
J 4,24
t
z 0,32
I 26,1,0,19
I 1,27,2,23
I 3,22,4,21
J 5,20
A3
I 2,0,3,1
J 4,24
AY 19,25
AG 23,22
I 4,21,5,20
A7
AK 22,29,-24
I 2,28,4,24
J 3,22
t
J 27,0
z 1,16
AG 28,22
J 4,24
t
A2 28,32
A4 1,0,29,-32
I 1,26,2,19
I 3,25,4,21
I 0,28,5,20
A7
sbfx x8,x0,#0,#1
I 2,19,3,25
I 4,21,5,20
CR
adds x9,x9,x0
J 0,28
adc x8,x8,x1
J 1,26
Aw 22,8,9,1,23
A3
sbfx x8,x0,#0,#1
A2 25,16
I 2,27,4,21
I 5,20,19,27
CR
J 3,25
adds x9,x9,x0
adc x8,x8,x1
Aw 0,8,9,1,1
A3
O 3,2,29,-16
J 4,21
K 1,0,24
I 0,22,1,23
J 5,20
A3
O 28,27,29,-32
I 4,21,5,20
I 2,27,3,28
A3
z 0,8
I 26,1,0,19
I 1,25,2,27
I 3,28,4,21
J 5,20
A7
J 23,1
I 1,28,22,0
L 19,28,40
I 0,27,4,24
I 2,19,3,28
AY 25,27
A9 22,23,19,28
J 4,24
t
J 24,0
A2 0,8
J 28,1
I 1,26,2,25
I 3,27,4,21
J 5,20
A7
I 2,22,3,23
I 4,21,5,20
A7
O 19,3,29,-40
J 4,21
AK 2,29,-24
J 5,20
A4 0,1,19,32
L 1,0,24
A3
I 2,25,3,27
CF
A7
A4 0,1,19,16
O 1,0,29,-16
I 2,22,3,23
CF
A3
Am 0,1,19
CT
L 24,23,144
CA
.Lq0o:
.ident	"Apple clang version 21.0.0 (clang-2100.5.3.3)"
.addrsig
