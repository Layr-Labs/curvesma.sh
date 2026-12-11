.arch armv8.7-a+ls64
.macro K_h a,b,c
add x\a,x\b,x\c
.endm
.macro K_i a,b,c
sub x\a,x\b,x\c
.endm
.macro K_j a,b,c
adds x\a,x\b,x\c
.endm
.macro K_k a,b,c
subs x\a,x\b,x\c
.endm
.macro K_l a,b,c
sbcs x\a,x\b,x\c
.endm
.macro K_m a,b,c,d
madd x\a,x\b,x\c,x\d
.endm
.macro K_n a,b,c,d
msub x\a,x\b,x\c,x\d
.endm
.macro K_o a,b
mov x\a,x\b
.endm
.macro K_p a,b
cmp x\a,x\b
.endm
.macro K_q a,b,c
add x\a,x\b,#\c
.endm
.macro K_r a,b
mov x\a,#\b
.endm
.macro K_a a,b,c,d
ldp \a,\b,[\c,#\d]
.endm
.macro K_b a,b,c,d
stp \a,\b,[\c,#\d]
.endm
.macro K_c a,b,c
ldr \a,[\b,#\c]
.endm
.macro K_d a,b,c
str \a,[\b,#\c]
.endm
.macro K_e a,b,c
ldr \a,[\b,\c,lsl #3]
.endm
.macro K_f a,b
staddb \a,[\b]
.endm
.macro K_g a,b
ld64b \a,[\b]
.endm
.macro K_S21
staddb w21,[x22]
.endm
.macro K_A25
add x2,x2,x26
add x5,x5,x27
.endm
.macro K_A25L
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
.endm
.macro K_V0 a,b,c
st64b \a,[\b]
add \b,\b,\c
.endm
.macro K_V1
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
.endm
.macro K_V2 a,b,c,d,e,f,g,h
ldp \a,\b,[\c,\d]
mneg \e,\a,\f
msub \e,\b,\g,\e
ldp \a,\b,[\c,\h]
msub \e,\a,x13,\e
msub \e,\b,x14,\e
.endm
.macro K_V3 a,b,c,d,e,f,g,h
mneg \a,\b,\c
msub \a,\d,\e,\a
msub \a,\f,\g,\a
msub \a,\h,x23,\a
msub \a,x12,x24,\a
msub \a,x13,x25,\a
msub \a,x14,x3,\a
msub \a,x15,x5,\a
.endm
.macro K_V4
ldp x0,x1,[x24],#16
add x0,x10,x0
staddb w19,[x0]
add x1,x10,x1
staddb w19,[x1]
.endm
.macro K_V5
ldp x11,x12,[x5],#16
ldp x13,x14,[x5],#16
.endm
.macro K_V6 a,b,c,d
add \a,\a,\b
subs \c,\c,\d
.endm
.macro K_V7
orr x0,x0,x1
orr x2,x2,x3
orr x4,x4,x5
orr x6,x6,x7
orr x0,x0,x2
orr x4,x4,x6
orr x0,x0,x4
tst x0,x19
.endm
.macro K_V8 a,b,c,d,e,f,g,h
ldr \a,[sp,\b]
ldrb \c,[\a,\d,sxtw]
ldrh \e,[sp,\f]
add \a,sp,\g,lsl \h
add \a,\a,x9,lsl #11
.endm
.macro K_V9
cmp x0,x24
.endm
.macro K_V10
ldp x8,x28,[x21],#16
add x8,x9,x8
.endm
.macro K_V11 a,b,c,d,e,f
sub \a,\a,\b
asr \a,\a,\c
add \d,\e,\f
add \d,\d,\b
asr \d,\d,\c
cmp \a,\d
.endm
.macro K_V12
ld64b x0,[x20]
.endm
.macro K_V13
ldp x16,x17,[x23],#16
.endm
.macro K_V14
str x5,[x0],#8
str x6,[x1],#8
str x7,[x2],#8
.endm
.macro K_V15
ldp x0,x1,[x20]
ldp x2,x3,[x21]
.endm
.macro K_V16
sub x19,x19,x20
add x20,x20,x28
sub x21,x21,x29
sub x22,x22,x29
add x24,x24,x4
.endm
.macro K_V17
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
.endm
.macro K_V18
ldr x5,[x0]
ldr x6,[x1]
ldr x7,[x2]
ldp x8,x9,[x3],#16
ldp x10,x11,[x3],#16
.endm
.macro K_V19
ldp x0,x1,[x15],#16
stp x0,x1,[x8,#-16]!
.endm
.macro K_V20 a,b,c,d
csel \a,\b,\a,hs
csel \c,\d,\c,hs
.endm
.macro K_V21
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
.endm
.macro K_V22
ldp x16,x17,[x22],#16
ldp x8,x9,[x22],#16
ldp x10,x11,[x22],#16
mov x21,#2
.endm
.macro K_V23
stp x0,x1,[x20],#16
stp x2,x3,[x21],#16
stp x4,x5,[x22],#16
subs x27,x27,#2
.endm
.macro K_V24 a,b,c,d,e,f
ldp \a,\b,[sp,\c]
ldp \d,\e,[sp,\f]
.endm
.macro K_V25
ldp x16,x17,[x26,#16]
.endm
.macro K_V26 a,b,c,d,e
add \a,\b,\c
sub \c,\b,\c
sub \b,\d,\e
add \d,\d,\e
mov \e,\a
.endm
.macro K_V27
ldp x16,x17,[x26,#0]
.endm
.macro K_V28 a,b,c,d,e
add \a,\b,\c
add \d,\b,\e
sub \d,\d,\c
.endm
.macro K_V29
ldr x6,[x0]
ldr x7,[x1]
ldr x8,[x2]
ldr x9,[x3]
ldr x10,[x4]
.endm
.macro K_V30
str x7,[x1],#8
str x8,[x2],#8
str x9,[x3],#8
str x10,[x4],#8
.endm
.macro K_V31 a,b,c
add \a,\a,\b
cmp \a,\c
.endm
.macro K_V32 a,b,c
sub \a,\b,\c
add \c,\b,\c
.endm
.macro K_V33
stp x2,x3,[x20],#16
stp x0,x1,[x21],#16
subs x27,x27,#2
.endm
.text
.macro K_Z0
ld64b x0,[x19]
add x19,x19,#64
.endm
.macro K_Z1
staddb w21,[x0]
staddb w21,[x1]
staddb w21,[x2]
staddb w21,[x3]
staddb w21,[x4]
staddb w21,[x5]
.endm
.macro K_Z2
add x15,x15,#64
staddb w29,[x0]
staddb w29,[x1]
staddb w29,[x2]
staddb w29,[x3]
staddb w29,[x4]
.endm
.macro K_Z3
add x20,x20,#64
.endm
.macro K_Z4
orr x2,x2,x10
orr x3,x3,x11
orr x4,x4,x12
orr x5,x5,x13
orr x6,x6,x14
orr x7,x7,x15
.endm
.macro K_Z5
ld64b x0,[x15]
K_Z2
staddb w29,[x5]
staddb w29,[x6]
staddb w29,[x7]
.endm
.macro K_Z6
K_V13
K_SQ x1,x16,x17
K_V13
K_SQ x2,x16,x17
K_V13
K_SQ x3,x16,x17
.endm
.macro K_Z7
ld64b x0,[x15]
add x15,x15,#64
st64b x0,[x25]
add x25,x25,#64
.endm
.macro K_Z9
ldp x15,x16,[x19],#16
add x15,x15,x24
add x16,x16,x24
blr x22
.endm
.macro K_Z10
b.pl .Lk0_top
b .Ltop_2
.endm
.macro K_Z11
stp x0,x1,[x20,#0]
stp x2,x3,[x20,#16]
K_V6 x20,#32,x27,#4
.endm
.macro K_Z12
ldp x15,x16,[x12]
subs x17,x16,x15
b.ne b1c_sync_enter
.endm
.macro K_Z13
add x2,x10,x0
staddb w19,[x2]
.endm
.macro K_Z14
tbz x5,#0,6f
ldr x0,[x22],#8
.endm
.macro K_Z15
ld64b x8,[x20]
K_Z3
orr x0,x0,x8
orr x1,x1,x9
K_Z4
.endm
.macro K_Z16
ld64b x8,[x19]
K_V3 x7,x8,x20,x9,x21,x10,x22,x11
.endm
.macro K_Z17
b emit_direct_flush
.endm
.macro K_Z18
add x22,x13,x14
add x7,x6,x16
str x7,[x0],#8
.endm
.macro K_Z19
mov x30,x3
mov x19,x4
mov x17,#0
cmp x19,#8
.endm
.macro K_MU u,v,a,b
mul \u,\a,\b
umulh \v,\a,\b
.endm
.macro K_L1 a,p,t
adds \a,\p,x20
b.mi .Lb\t
.Lc\t:
ldadd x22,xzr,[\a]
.endm
.macro K_L2 a,b,c,t,u
.Lb\t:
sub \a,\a,x12
ldadd x22,xzr,[\a]
add \b,\a,x20
ldadd x22,xzr,[\b]
adds \c,\b,x20
b.pl .Lc\u
.endm
.macro K_LA b
.La\b:
K_L1 x0,x7,0_\b
K_L1 x1,x0,1_\b
K_L1 x2,x1,2_\b
K_L1 x3,x2,3_\b
K_L1 x4,x3,4_\b
K_L1 x5,x4,5_\b
K_L1 x6,x5,6_\b
K_L1 x7,x6,7_\b
st64b x0,[x13]
add x13,x13,#64
.endm
.macro K_LEH p
K_L2 x0,x1,x2,0_\p,2_\p
K_L2 x2,x3,x4,2_\p,4_\p
K_L2 x4,x5,x6,4_\p,6_\p
.Lb6_\p:
sub x6,x6,x12
ldadd x22,xzr,[x6]
add x7,x6,x20
ldadd x22,xzr,[x7]
st64b x0,[x13]
add x13,x13,#64
.endm
.macro K_LE p,q
K_LEH \p
adds x0,x7,x20
b.pl .Lc0_\q
.endm
.macro K_LOH p
K_L2 x1,x2,x3,1_\p,3_\p
K_L2 x3,x4,x5,3_\p,5_\p
K_L2 x5,x6,x7,5_\p,7_\p
.Lb7_\p:
sub x7,x7,x12
ldadd x22,xzr,[x7]
st64b x0,[x13]
add x13,x13,#64
.endm
.macro K_LO p,q
K_LOH \p
add x0,x7,x20
ldadd x22,xzr,[x0]
adds x1,x0,x20
b.pl .Lc1_\q
.endm
.macro K_SC va,wm,wp,pm,t1,t2
smulh \t1,\va,\wp
mul \va,\va,\wm
msub \va,\t1,\pm,\va
add \t2,\va,\pm
cmp \va,#0
csel \va,\t2,\va,lt
subs \t2,\va,\pm
csel \va,\t2,\va,hs
.endm
.macro K_SU va,wm,wp,pm,t1
smulh \t1,\va,\wp
mul \va,\va,\wm
msub \va,\t1,\pm,\va
.endm
.macro K_SM a,b
mul x12,\a,\b
smulh x13,\a,\b
mul x12,x12,x29
smulh x12,x12,x28
sub \a,x13,x12
.endm
.macro K_DH xr
ldadd x1,x0,[x2]
str \xr,[x0]
tbnz x0,#14,.LU
add x2,x2,x26
.endm
.macro K_BS op,a0,a1,a2,a3,a4,a5,a6,a7,b0,b1,b2,b3,b4,b5,b6,b7
subs x19,\a0,\b0
sbcs x20,\a1,\b1
sbcs x21,\a2,\b2
sbcs x22,\a3,\b3
sbcs x23,\a4,\b4
sbcs x24,\a5,\b5
sbcs x25,\a6,\b6
\op x26,\a7,\b7
.endm
.macro K_EX d0,d1,d2,d3,d4,d5,d6,d7
extr \d0,\d1,\d0,#1
extr \d1,\d2,\d1,#1
extr \d2,\d3,\d2,#1
extr \d3,\d4,\d3,#1
extr \d4,\d5,\d4,#1
extr \d5,\d6,\d5,#1
extr \d6,\d7,\d6,#1
lsr \d7,\d7,#1
.endm
.macro K_TOP k,x30o,spo,up,sp2,sh
//@seg top_\k
seg_top_\k:
.Ltop_\k:
add x30,sp,#\x30o
ldr x0,[sp,#\spo]
ldp x1,x2,[x30,#64]
add x0,x0,#1
cmp x0,x1
b.gt \up
ldrh w9,[sp,#\sp2]
add x10,sp,#\sh,lsl #12
ldrh w9,[x10,x9,lsl #1]
strh w9,[sp,#\sp2]
//@end
.endm
.macro K_BH k,spo
//@seg body_\k
seg_body_\k:
.Lent_\k:
ldr x3,[sp,#128]
tbnz x3,#\k,.Lexact_\k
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
b.lo .Ltop_\k
msub x2,x8,x0,x7
.endm
.macro K_BT k,nxt,x30n,sp1,sh1,sp2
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
stp x1,x2,[x30,#-192]
add x30,sp,#\x30n
ldr x13,[sp,#136]
ldrb w9,[x13,w0,sxtw]
ldrh w12,[sp,#\sp1]
add x13,sp,#\sh1,lsl #12
add x13,x13,x9,lsl #11
ldrh w12,[x13,x12,lsl #1]
strh w12,[sp,#\sp2]
b .Lent_\nxt
//@end
.endm
.macro K_SS va,wm,wp
smulh x15,\va,\wp
mul \va,\va,\wm
msub \va,x15,x19,\va
.endm
.macro K_SR r
smulh x15,\r,x20
msub \r,x15,x19,\r
.endm
.macro K_4N a,b,c,d,u,v,w,z
K_SS \b,x9,x10
K_SS \c,x11,x12
K_SS \d,x13,x14
sub \u,\a,\c
add \v,\a,\c
sub \w,\b,\d
add \z,\b,\d
K_SS \z,x22,x23
add \a,\u,\w
sub \c,\u,\w
add \b,\v,\z
sub \d,\v,\z
.endm
.macro K_4C a,b,c,d
K_SR \a
K_4N \a,\b,\c,\d,x27,x28,x29,x21
.endm
.macro K_4L
ldp x5,x16,[x0]
ldp x6,x17,[x1]
ldp x7,x25,[x2]
ldp x8,x26,[x3]
.endm
.macro K_4S
stp x5,x16,[x0],#16
stp x6,x17,[x1],#16
stp x7,x25,[x2],#16
stp x8,x26,[x3],#16
.endm
.macro K_RC
K_4L
K_4C x5,x6,x7,x8
K_4C x16,x17,x25,x26
K_4S
.endm
.macro K_RN
K_4L
K_4N x5,x6,x7,x8,x27,x28,x29,x21
K_4N x16,x17,x25,x26,x27,x28,x29,x21
K_4S
.endm
.macro K_RS a,b,c,d
smulh x15,\a,x29
msub \a,x15,x19,\a
smulh x15,\b,x29
msub \b,x15,x19,\b
smulh x15,\c,x30
madd \c,x15,x19,\c
smulh x15,\d,x30
madd \d,x15,x19,\d
add x12,\a,\c
sub x13,\a,\c
add x14,\b,\d
sub x16,\b,\d
smulh x15,x16,x3
mul x16,x16,x2
msub x16,x15,x19,x16
add \a,x12,x14
sub \c,x12,x14
add \b,x13,x16
sub \d,x13,x16
.endm
K_TOP 11,2624,216,.Lorbit_done,3862,22
K_BH 11,216
K_c x12,x30,176
mneg x7,x12,x0
K_BT 11,10,2368,3862,20,3860
K_TOP 10,2368,208,.Ltop_11,3860,20
K_BH 10,208
K_c x12,sp,216
K_a x13,x14,x30,176
mneg x7,x13,x0
K_n 7,14,12,7
K_BT 10,9,2112,3860,18,3858
K_TOP 9,2112,200,.Ltop_10,3858,18
K_BH 9,200
K_a x12,x13,sp,208
K_a x14,x15,x30,176
mneg x7,x14,x0
K_n 7,15,12,7
K_c x14,x30,192
K_n 7,14,13,7
K_BT 9,8,1856,3858,16,3856
K_TOP 8,1856,192,.Ltop_9,3856,16
K_BH 8,192
K_a x12,x13,sp,200
K_c x14,sp,216
K_V2 x15,x19,x30,#176,x7,x0,x12,#192
K_BT 8,7,1600,3856,14,3854
K_TOP 7,1600,184,.Ltop_8,3854,14
K_BH 7,184
K_V24 x12,x13,#192,x14,x15,#208
K_V2 x19,x20,x30,#176,x7,x0,x12,#192
K_c x19,x30,208
K_n 7,19,15,7
K_BT 7,6,1344,3854,12,3852
K_TOP 6,1344,176,.Ltop_7,3852,12
K_BH 6,176
K_V24 x12,x13,#184,x14,x15,#200
K_c x19,sp,216
K_V2 x20,x21,x30,#176,x7,x0,x12,#192
K_a x20,x21,x30,208
K_n 7,20,15,7
K_n 7,21,19,7
K_BT 6,5,1088,3852,10,3850
K_TOP 5,1088,168,.Ltop_6,3850,10
K_BH 5,168
K_V24 x12,x13,#176,x14,x15,#192
K_a x19,x20,sp,208
K_V2 x21,x22,x30,#176,x7,x0,x12,#192
K_a x21,x22,x30,208
K_n 7,21,15,7
K_n 7,22,19,7
K_c x21,x30,224
K_n 7,21,20,7
K_BT 5,4,832,3850,8,3848
K_TOP 4,832,160,.Ltop_5,3848,8
K_BH 4,160
K_a x12,x13,x30,80
K_a x20,x21,x30,128
K_m 12,0,20,12
K_m 13,0,21,13
K_b x12,x13,x30,-240
umulh x12,x6,x9
K_e x13,x16,x12
K_h 0,2,11
K_V11 x0,x13,#32,x1,x2,x10
b.gt .Ltop_4
K_b x1,x2,x30,-256
add x30,sp,#512
K_V8 x13,#136,w9,w0,w12,#3848,#6,#12
ldrh w12,[x13,x12,lsl #1]
strh w12,[sp,#3846]
K_V24 x20,x21,#160,x22,x23,#176
K_V24 x24,x25,#192,x3,x5,#208
K_q 19,30,512
K_Z16
K_b x6,x7,x30,16
K_q 19,30,192
K_Z16
K_q 19,30,256
K_g x8,x19
K_V3 x4,x8,x20,x9,x21,x10,x22,x11
K_b x7,x4,x30,96
b .Lent_3
//@end
K_TOP 3,512,152,.Ltop_4,3846,6
//@seg body_3
seg_body_3:
.Lent_3:
K_c x3,sp,128
tbnz x3,#3,.Lexact_3
K_d x0,sp,152
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
K_g x4,x30
K_V21
K_k 6,6,3
b.lo .Ltop_3
K_n 2,8,0,7
K_a x7,x4,x30,96
K_n 7,10,0,7
K_n 4,11,0,4
K_b x6,x7,sp,336
K_d x4,sp,376
K_a x10,x11,x30,80
K_a x20,x21,x30,128
K_m 10,0,20,10
K_m 11,0,21,11
K_b x10,x11,sp,384
umulh x10,x6,x9
K_e x11,x16,x10
K_a x8,x9,x30,112
K_h 0,2,9
K_V11 x0,x11,#32,x1,x2,x8
b.gt .Ltop_3
K_b x1,x2,sp,304
K_V8 x11,#136,w9,w0,w10,#3846,#4,#12
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3844]
K_a x11,x12,sp,0
K_r 1,8
K_c x10,sp,408
b .Lent_2
//@end
//@seg top_2
seg_top_2:
.Ltop_2:
K_c x0,sp,144
K_a x14,x2,sp,304
K_V31 x0,#1,x14
b.gt .Ltop_3
ldrh w9,[sp,#3844]
add x7,sp,#4,lsl #12
ldrh w9,[x7,x9,lsl #1]
strh w9,[sp,#3844]
//@end
//@seg body_2
seg_body_2:
.Lent_2:
K_d x0,sp,144
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
K_a x4,x5,sp,320
K_V21
K_a x6,x7,sp,336
K_k 6,6,3
b.lo .Ltop_2
K_a x8,x9,sp,352
K_n 2,8,0,7
K_a x8,x21,sp,368
K_n 21,8,0,21
umulh x7,x6,x9
K_e x5,x16,x7
K_a x8,x9,sp,272
K_h 14,2,9
K_V11 x14,x5,#32,x3,x2,x8
b.gt .Ltop_2
K_a x8,x9,sp,64
K_i 23,3,14
K_m 7,23,8,9
add x19,x6,x7,lsr #32
subs x3,x2,x14,lsl #32
cneg x4,x3,mi
lsr x4,x4,#13
mul x4,x4,x4
K_a x8,x9,sp,224
umulh x4,x4,x8
K_i 19,19,4
K_a x8,x30,sp,240
sub x5,x8,x3,lsl #1
mul x7,x5,x9
smulh x8,x5,x9
extr x20,x8,x7,#32
K_n 7,29,14,21
K_a x8,x9,sp,256
K_h 21,7,8
K_h 22,7,9
K_V24 x24,x25,#384,x3,x4,#432
K_m 24,0,3,24
K_m 25,0,4,25
K_a x4,x13,sp,16
K_m 24,14,4,24
K_m 25,14,13,25
K_V8 x8,#136,w9,w14,w3,#3844,#2,#12
ldrh w14,[x8,x3,lsl #1]
K_d w14,sp,48
//@end
//@seg k0_body
seg_k0_body:
.Lk0_top:
K_a x10,x15,sp,32
K_c w14,sp,48
ldrh w14,[x15,x14,lsl #1]
K_d w14,sp,48
K_c x13,sp,24
tbnz x19,#63,.L5
umulh x8,x19,x30
K_e x8,x16,x8
K_i 6,21,8
asr x6,x6,#32
K_h 7,22,8
asr x7,x7,#32
K_k 0,7,6
b.lt .L5
K_m 2,6,26,24
K_m 5,6,27,25
K_V16
K_V6 x25,x13,x23,#1
//@end
.ifdef FP_TEST
stp x2,x5,[x15],#16
stp x6,x7,[x15],#16
.endif
.Lchord_split:
//@seg wheel_disp4
wheel_disp4:
bfi w6,w14,#23,#3
ldr x8,[x10,w6,sxtw #3]
ldr x9,[x8,w0,uxtw #3]
br x9
//@end
//@seg k0_back
seg_k0_back:
.L09:
b.pl .Lk0_top
//@end
//@seg k1_exit
seg_k1_exit:
b .Ltop_2
//@end
//@seg chord_chunk
seg_chord_chunk:
.Lchord_chunk:
K_d x30,sp,488
sbfx x6,x6,#0,#23
K_b x10,x14,sp,496
.Lchunk_loop:
add x7,x2,x26,lsl #7
add x8,x5,x27,lsl #7
K_b x7,x8,sp,448
sub x7,x0,#128
K_q 8,6,128
K_b x7,x8,sp,464
bfi w6,w14,#23,#3
ldr x8,[x10,w6,sxtw #3]
K_c x9,x8,6248
blr x9
K_V24 x10,x14,#496,x2,x5,#448
K_a x0,x6,sp,464
cmp x0,#127
b.hi .Lchunk_loop
K_c x30,sp,488
cmp x23,#0
b wheel_disp4
//@end
//@seg k0_skip
seg_k0_skip:
.L5:
K_V16
K_V6 x25,x13,x23,#1
K_Z10
//@end
orbit_done:
.Lorbit_done:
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
.LW:
ldp  x8,x9,[x0],#16
sxth x10,w8
mul  x11,x10,x20
sbfx x10,x8,#16,#16
K_m 11,10,21,11
sbfx x10,x8,#32,#16
K_m 11,10,22,11
asr  x10,x8,#48
K_m 11,10,23,11
sxth x10,w9
K_m 11,10,24,11
sbfx x10,x9,#16,#16
K_m 11,10,25,11
add  x11,x11,x26
umulh x12,x11,x27
K_n 11,12,5,11
K_k 12,11,5
csel x11,x12,x11,hs
.LZ:
ldr  x13,[x2],#8
str  x11,[x3,x13,lsl #3]
add  x11,x11,x4
K_k 12,11,5
csel x11,x12,x11,hs
tbz  x13,#61,.LZ
cmp  x0,x1
b.lo .LW
ret
//@seg chord_enter
chord_enter:
//@end
//@seg wheel_skip1_stub
wheel_skip1_stub:
K_A25
//@end
//@seg emit9_step1
emit9_step1:
K_V1
tbnz x0,#15,.Lfl_s1
.Lcont_s1:
K_A25
//@end
//@seg emit9_step2
emit9_step2:
K_V1
tbnz x0,#15,.Lfl_s2
.Lcont_s2:
K_V17
//@end
//@seg emit9_step3
emit9_step3:
K_V1
tbnz x0,#15,.Lfl_s3
.Lcont_s3:
K_h 2,2,16
K_h 5,5,17
//@end
//@seg emit9_last
emit9_last:
K_V1
tbnz x0,#15,.Lfl_last
//@end
.Lcont_last:
K_Z10
//@seg wheel_skip2_stub
wheel_skip2_stub:
K_V17
//@end
//@seg emit8_step1
emit8_step1:
K_V1
K_A25
//@end
//@seg emit8_step2
emit8_step2:
K_V1
K_V17
//@end
//@seg emit8_step3
emit8_step3:
K_V1
K_h 2,2,16
K_h 5,5,17
//@end
//@seg emit8_last
emit8_last:
K_V1
//@end
K_Z10
//@seg emit8_epoch_flush
emit8_epoch_flush:
K_o 29,30
.Lw:
ldur x22,[x23,#-64]
ldr x20,[x22]
K_k 11,20,23
b.eq .Lm
str x23,[x22]
ldur x14,[x23,#-40]
bl e8_sync_apply
.Lm:
K_V31 x23,x24,x25
b.lo .Lw
K_o 30,29
ret
//@end
.macro K_EP sk
ldur x8,[x23,#-64]
ldr x20,[x8]
tst x20,x15
b.eq \sk
sub x11,x20,x23
str x23,[x8]
ldur x14,[x23,#-40]
.endm
.macro K_EU sk
K_EP \sk
bl e8_sync_apply
\sk:
add x23,x23,x24
.endm
.macro K_EG r,s,n
tst \r,x15
b.eq \s
bl .LO
b \n
\s:
add x23,x23,x24,lsl #3
\n:
.endm
.macro K_EV dst
ld64b x0,[x22]
add x22,x22,#64
ldr x8,[x0]
ldr x9,[x1]
ldr x10,[x2]
ldr x11,[x3]
ldr x12,[x4]
ldr x13,[x5]
ldr x14,[x6]
ldr x16,[x7]
orr \dst,x8,x9
orr \dst,\dst,x10
orr \dst,\dst,x11
orr \dst,\dst,x12
orr \dst,\dst,x13
orr \dst,\dst,x14
orr \dst,\dst,x16
.endm
//@seg emit8_lazy_flush
emit8_lazy_flush:
K_o 29,30
K_p 22,25
b.hs .L2
.L4:
K_EV x20
K_EV x28
K_EV x30
K_EV x17
orr x0,x20,x28
orr x1,x30,x17
orr x0,x0,x1
tst x0,x15
b.ne .LI
add x23,x23,x24,lsl #5
K_p 22,25
b.lo .L4
b .L2
.LI:
stp x28,x30,[sp,#-32]!
K_b x19,x17,sp,16
K_EG x20,.L05,.L0c
K_c x20,sp,0
K_EG x20,.L06,.L0d
K_c x20,sp,8
K_EG x20,.L07,.L0e
K_EG x17,.L08,.L01
K_c x19,sp,16
add sp,sp,#32
K_p 22,25
b.lo .L4
.L2:
K_p 23,19
b.hs .Lx
K_EP .Ln
stp x19,x15,[sp,#-16]!
bl e8_sync_apply
ldp x19,x15,[sp],#16
.Ln:
K_h 23,23,24
b .L2
.LO:
K_o 16,30
K_EU .L0f
K_EU .L0g
K_EU .L0h
K_EU .L0i
K_EU .L0j
K_EU .L0k
K_EU .L0l
K_EU .L0m
K_o 30,16
ret
.Lx:
K_o 30,29
ret
//@end
//@seg emit8_apply
e8_sync_apply:
adr x26,e8_apply_end
adr x27,e8_sync_ret
K_o 19,23
K_h 20,19,11
lsr x10,x11,#6
add x12,x19,x10,lsl #6
and x11,x10,#255
sub x13,x26,x11,lsl #5
sub x13,x13,x11,lsl #3
br x13
e8_apply:
.rept 256
K_Z0
K_Z1
K_f w21,x6
K_f w21,x7
.endr
e8_apply_end:
K_p 19,12
b.lo e8_apply
K_i 14,20,19
K_i 13,27,14
br x13
.rept 7
ldr x0,[x19],#8
K_f w21,x0
.endr
e8_sync_ret:
ret
//@end
//@seg emit_fl_s1
.Lfl_s1:
adr x9,.Lcont_s1
K_Z17
//@end
.Lfl_s2:
adr x9,.Lcont_s2
K_Z17
.Lfl_s3:
adr x9,.Lcont_s3
K_Z17
.Lfl_last:
adr x9,.Lcont_last
K_Z17
.Lmask0:
.Lchunk128_m0:
.Lchunk128_s0:
.Lchain_entry:
K_Z10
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
.macro E9C id
.Lfl_g_\id:
adr x9,.Lct_g_\id
b emit_direct_flush
.endm
.macro STUB8 sk,pat,nk
e8_s\sk\()_p\pat\()_k\nk:
.if \sk == 1
add x2,x2,x26
add x5,x5,x27
.elseif \sk == 2
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
.endif
.if \pat == 0
.rept \nk - 1
E8 1
.endr
.elseif \pat == 3
.rept \nk - 1
E8 3
.endr
.elseif \pat == 1
.set _k,0
.rept \nk - 1
.if (((\nk - 1) - _k) & 1) == 1
E8 1
.else
E8 2
.endif
.set _k,_k + 1
.endr
.elseif \pat == 2
.set _k,0
.rept \nk - 1
.if (((\nk - 1) - _k) & 1) == 1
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
.macro STUB9 sk,pat,nk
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
E9C %_c
.set _c,_c + 1
.endr
.endm
wheel_skip1_emit8_last:
STUB8 1,0,1
wheel_skip2_emit8_last:
STUB8 2,0,1
wheel_skip1_emit9_last:
STUB9 1,0,1
wheel_skip2_emit9_last:
STUB9 2,0,1
e8_s0_p0: STUB8 0,0,128
e8_s0_p1: STUB8 0,1,86
e8_s0_p2: STUB8 0,2,86
e8_s0_p3: STUB8 0,3,43
e9_s0_p0: STUB9 0,0,128
e9_s0_p1: STUB9 0,1,86
e9_s0_p2: STUB9 0,2,86
e9_s0_p3: STUB9 0,3,43
.set _n,1
.rept 85
STUB8 1,1,%_n
STUB8 1,2,%_n
.set _n,_n + 1
.endr
.set _n,1
.rept 43
STUB8 1,3,%_n
STUB8 2,3,%_n
.set _n,_n + 1
.endr
.set _n,1
.rept 85
STUB9 1,1,%_n
STUB9 1,2,%_n
.set _n,_n + 1
.endr
.set _n,1
.rept 43
STUB9 1,3,%_n
STUB9 2,3,%_n
.set _n,_n + 1
.endr
.macro CHUNK8 sk,pat,nk
c8_s\sk\()_p\pat\()_k\nk:
.if \sk == 1
add x2,x2,x26
add x5,x5,x27
.elseif \sk == 2
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
.endif
.if \pat == 0
.rept \nk - 1
E8 1
.endr
.elseif \pat == 3
.rept \nk - 1
E8 3
.endr
.elseif \pat == 1
.set _k,0
.rept \nk - 1
.if (((\nk - 1) - _k) & 1) == 1
E8 1
.else
E8 2
.endif
.set _k,_k + 1
.endr
.elseif \pat == 2
.set _k,0
.rept \nk - 1
.if (((\nk - 1) - _k) & 1) == 1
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
.macro CHUNK9 sk,pat,nk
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
E9C %_c
.set _c,_c + 1
.endr
.endm
CHUNK8 0,0,128
CHUNK8 0,1,86
CHUNK8 0,1,85
CHUNK8 1,2,85
CHUNK8 0,3,43
CHUNK8 1,3,43
CHUNK8 2,3,42
CHUNK9 0,0,128
CHUNK9 0,1,86
CHUNK9 0,1,85
CHUNK9 1,2,85
CHUNK9 0,3,43
CHUNK9 1,3,43
CHUNK9 2,3,42
.noaltmacro
//@seg emit_direct_flush
emit_direct_flush:
sub x3,x0,#8,lsl #12
ldr x7,[x3]
cbz x7,.Ledf_dummy
K_q 3,3,8
K_r 7,4089
K_c x8,sp,480
stp x7,x8,[x3]
stp x29,x30,[sp,#-16]!
bl lat_sync_apply
ldp x29,x30,[sp],#16
K_q 0,3,56
str x0,[x2]
br x9
.Ledf_dummy:
K_q 0,3,64
str x0,[x2]
br x9
//@end
//@seg lat_sync_apply
.global lat_sync_apply
lat_sync_apply:
K_c x7,x3,16
ldr x8,[x7]
K_d x8,x3,24
str x3,[x7]
K_c x0,sp,2904
str x7,[x0],#8
K_d x0,sp,2904
K_c x0,sp,2896
ldr x8,[x0]
K_d x7,x8,24
sub x3,x3,#8
ldr x7,[x3]
str x7,[x8]
str x3,[x0],#8
K_d x0,sp,2896
K_q 3,8,8
K_c x7,sp,2912
K_i 0,0,7
cbz x0,.Llsa_epoch
ret
.Llsa_epoch:
b lat_epoch_barrier
//@end
//@seg lat_drain_list
lat_drain_list:
stp x29,x30,[sp,#-16]!
K_o 29,28
ldr x28,[x29]
K_d xzr,x29,0
.Lldl_loop:
cbz x28,.Lldl_done
K_c x29,x28,24
bl apply_page
K_o 28,29
b .Lldl_loop
.Lldl_done:
ldp x29,x30,[sp],#16
ret
//@end
//@seg lat_apply_page
apply_page:
ldp x11,x21,[x28]
K_q 19,28,56
add x20,x19,x11,lsl #3
cbz x11,.Lla_ret
lsr x10,x11,#3
and x11,x10,#127
add x12,x19,x10,lsl #6
adr x13,apply_end
sub x13,x13,x11,lsl #5
sub x13,x13,x11,lsl #3
br x13
//@end
//@seg lat_apply
apply:
.rept 128
K_Z0
K_Z1
K_f w21,x6
K_f w21,x7
.endr
apply_end:
K_p 19,12
b.lo apply
K_p 19,20
b.hs .Lla_ret
.Latail:
ldr x0,[x19],#8
K_f w21,x0
K_p 19,20
b.lo .Latail
.Lla_ret:
K_o 4,19
ret
//@end
//@seg x16_bfi_copy_page
x16_bfi_copy_page:
cbz x11,copy_ret
lsr x12,x11,#3
add x16,x15,x12,lsl #6
and x13,x12,#15
adr x14,copy_end
sub x14,x14,x13,lsl #4
br x14
//@end
//@seg x16_bfi_copy
x16_bfi_copy:
.rept 16
K_Z7
.endr
copy_end:
K_p 15,16
b.lo x16_bfi_copy
tbz x11,#2,.Lcp_s2
K_V19
K_V19
.Lcp_s2:
tbz x11,#1,.Lcp_s1
K_V19
.Lcp_s1:
tbz x11,#0,copy_ret
ldr x0,[x15],#8
str x0,[x8,#-8]!
copy_ret:
ret
//@end
//@seg x16_nobfi_pos_pre
seg_x16_nobfi_pos_pre:
K_i 15,23,22
lsr x15,x15,#6
and x14,x15,#15
adr x13,.Le
sub x13,x13,x14,lsl #6
sub x13,x13,x14,lsl #3
br x13
//@end
//@seg x16_nobfi_pos
seg_x16_nobfi_pos:
.Lr:
.rept 16
K_g x0,x22
K_q 22,22,64
K_h 0,10,0
K_f w19,x0
K_h 1,10,1
K_f w19,x1
K_h 2,10,2
K_f w19,x2
K_h 3,10,3
K_f w19,x3
K_h 4,10,4
K_f w19,x4
K_h 5,10,5
K_f w19,x5
K_h 6,10,6
K_f w19,x6
K_h 7,10,7
K_f w19,x7
.endr
.Le:
K_p 22,23
b.lo .Lr
//@end
//@seg x16_nobfi_pos_tail
.L00:
K_i 14,25,24
tbz x14,#5,4f
K_V4
K_V4
4:
tbz x14,#4,5f
K_V4
5:
tbz x14,#3,6f
ldr x0,[x24],#8
K_h 0,10,0
K_f w19,x0
6:
ret
//@end
.macro K_NP lbl
sub x5,x23,x22
lsr x5,x5,#3
bic x21,x5,#15
add x21,x22,x21,lsl #3
cmp x22,x21
b.hs \lbl
.endm
.macro K_N1 cc
ldp x0,x1,[x22],#16
cmp x25,x0
b.\cc 1f
add x2,x10,x0
staddb w19,[x2]
1:
cmp x25,x1
b.\cc 2f
add x3,x10,x1
staddb w19,[x3]
2:
.endm
.macro K_N2
ldp x0,x1,[x22],#16
lsr x6,x0,x24
sub w6,w6,w25
cmp w6,w26
b.hi 1f
add x2,x10,x0
staddb w19,[x2]
1:
lsr x7,x1,x24
sub w7,w7,w25
cmp w7,w26
b.hi 2f
add x3,x10,x1
staddb w19,[x3]
2:
.endm
//@seg x16_nobfi_bnd1_hi_pre
seg_x16_nobfi_bnd1_hi_pre:
K_NP .L8
//@end
//@seg x16_nobfi_bnd1_hi
seg_x16_nobfi_bnd1_hi:
.Lb:
.rept 8
K_N1 lo
.endr
K_p 22,21
b.lo .Lb
//@end
//@seg x16_nobfi_bnd1_hi_tail
.L8:
tbz x5,#3,3f
.rept 4
K_N1 lo
.endr
3:
tbz x5,#2,4f
.rept 2
K_N1 lo
.endr
4:
tbz x5,#1,5f
K_N1 lo
5:
K_Z14
K_p 25,0
b.lo 6f
K_Z13
6:
ret
//@end
//@seg x16_nobfi_bnd1_lo_pre
seg_x16_nobfi_bnd1_lo_pre:
K_NP .L9
//@end
//@seg x16_nobfi_bnd1_lo
seg_x16_nobfi_bnd1_lo:
.Lc:
.rept 8
K_N1 hi
.endr
K_p 22,21
b.lo .Lc
//@end
//@seg x16_nobfi_bnd1_lo_tail
.L9:
tbz x5,#3,3f
.rept 4
K_N1 hi
.endr
3:
tbz x5,#2,4f
.rept 2
K_N1 hi
.endr
4:
tbz x5,#1,5f
K_N1 hi
5:
K_Z14
K_p 25,0
b.hi 6f
K_Z13
6:
ret
//@end
//@seg x16_nobfi_bnd2_pre
seg_x16_nobfi_bnd2_pre:
K_NP .La
//@end
//@seg x16_nobfi_bnd2
seg_x16_nobfi_bnd2:
.Lk:
.rept 8
K_N2
.endr
K_p 22,21
b.lo .Lk
//@end
//@seg x16_nobfi_bnd2_tail
.La:
tbz x5,#3,3f
.rept 4
K_N2
.endr
3:
tbz x5,#2,4f
.rept 2
K_N2
.endr
4:
tbz x5,#1,5f
K_N2
5:
K_Z14
lsr x6,x0,x24
sub w6,w6,w25
cmp w6,w26
b.hi 6f
K_Z13
6:
ret
//@end
//@seg init8_u8
init8_u8:
.rept 64
st64b x0,[x20]
K_Z3
.endr
K_p 20,28
b.lo init8_u8
ret
//@end
//@seg scan8_u8
scan8_u8:
K_V12
K_Z3
.rept 63
K_Z15
.endr
K_V7
b.ne .Lu
K_p 20,28
b.lo scan8_u8
ret
.Lu:
ret
//@end
//@seg init1_u8
init1_u8:
.rept 8
st64b x0,[x20]
K_Z3
.endr
K_p 20,28
b.lo init1_u8
ret
//@end
//@seg scan1_u8
scan1_u8:
K_V12
K_Z3
.rept 7
K_Z15
.endr
K_V7
b.ne .Lt
K_p 20,28
b.lo scan1_u8
ret
.Lt:
ret
//@end
//@seg b1_line
b1_line:
ldp x10,x11,[x1]
ldp x12,x13,[x2]
sbfx x14,x10,#0,#16
mul x15,x14,x12
sbfx x14,x10,#16,#16
K_m 15,14,13,15
K_a x12,x13,x2,16
sbfx x14,x10,#32,#16
K_m 15,14,12,15
sbfx x14,x10,#48,#16
K_m 15,14,13,15
K_a x12,x13,x2,32
sbfx x14,x11,#0,#16
K_m 15,14,12,15
sbfx x14,x11,#16,#16
K_m 15,14,13,15
K_h 15,15,7
udiv x16,x15,x5
K_n 15,16,5,15
ldr x12,[x2]
K_k 16,15,12
K_h 17,16,5
csel x15,x16,x17,hs
lsl x21,x15,x6
lsl x22,x12,x6
stp x21,x22,[x20]
ret
//@end
//@seg b1_row
b1_row:
ldp x21,x22,[x20]
K_a x23,x24,x20,16
K_h 21,21,22
K_k 11,21,23
csel x21,x11,x21,hs
str x21,[x20],#32
K_h 12,24,21
ldr x15,[x12,x13]
ldr x16,[x12,x14]
K_k 17,16,15
b.eq b1_next
adr x28,b1_next
b b1_sync_apply
b1_next:
K_p 20,27
b.lo b1_row
ret
//@end
//@seg b1_sync_apply
b1_sync_apply:
lsr x10,x17,#6
add x12,x15,x10,lsl #6
and x11,x10,#255
adr x9,b1_apply_end
sub x9,x9,x11,lsl #5
sub x9,x9,x11,lsl #3
br x9
//@end
//@seg b1_apply
b1_apply:
.rept 256
K_Z5
.endr
b1_apply_end:
K_p 15,12
b.lo b1_apply
K_i 10,16,15
adr x9,b1_sync_ret
K_i 9,9,10
br x9
.rept 7
ldr x0,[x15],#8
K_f w29,x0
.endr
b1_sync_ret:
br x28
//@end
.macro K_S2 a,b
staddb w29,[\a]
staddb w29,[\b]
.endm
.macro K_L4
ldp x0,x1,[x15]
ldp x2,x3,[x15,#16]
.endm
.macro K_S4
K_S2 x0,x1
K_S2 x2,x3
.endm
.macro K_BR
tbz x11,#5,b1c_r1
add x11,x11,#32
cmp x11,x10
b.lo b1c_row
ret
.endm
//@seg b1c_row
b1c_row:
K_g x20,x11
K_h 20,20,21
K_k 12,20,22
csel x20,x12,x20,hs
K_h 12,23,20
K_Z12
b1c_r1:
K_h 24,24,25
K_k 12,24,26
csel x24,x12,x24,hs
K_V0 x20,x11,#32
K_h 12,27,24
K_Z12
K_V31 x11,#32,x10
b.lo b1c_row
ret
b1c_sync_enter:
and x12,x16,#0xffffffffffffffc0
ubfx x19,x17,#6,#8
K_e x13,x8,x19
br x13
//@end
//@seg b1c_apply
b1c_apply:
.rept 256
K_Z5
.endr
b1c_apply_end:
K_p 15,12
b.lo b1c_apply
K_i 14,16,15
ldr x13,[x9,x14]
br x13
b1c_t0:
K_BR
b1c_t1:
ldr x0,[x15]
K_f w29,x0
K_BR
b1c_t2:
ldp x0,x1,[x15]
K_S2 x0,x1
K_BR
b1c_t3:
ldp x0,x1,[x15]
K_c x2,x15,16
K_S2 x0,x1
K_f w29,x2
K_BR
b1c_t4:
K_L4
K_S4
K_BR
b1c_t5:
K_L4
K_c x4,x15,32
K_S4
K_f w29,x4
K_BR
b1c_t6:
K_L4
K_a x4,x5,x15,32
K_S4
K_S2 x4,x5
K_BR
b1c_t7:
K_L4
K_a x4,x5,x15,32
K_c x6,x15,48
K_S4
K_S2 x4,x5
K_f w29,x6
K_BR
//@end
//@seg delta_b1_copy
delta_b1_copy:
.rept 4
K_Z7
.endr
delta_b1_copy_end:
K_p 15,16
b.lo delta_b1_copy
ret
//@end
//@seg delta_b1_copy_tail
delta_b1_copy_tail:
K_i 14,9,15
tbz x14,#5,1f
ldp x0,x1,[x15],#16
stp x0,x1,[x25],#16
ldp x2,x3,[x15],#16
stp x2,x3,[x25],#16
1:
tbz x14,#4,2f
ldp x0,x1,[x15],#16
stp x0,x1,[x25],#16
2:
tbz x14,#3,3f
ldr x0,[x15],#8
str x0,[x25],#8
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
K_Z0
add x22,x22,w0,uxtw
K_S21
add x22,x22,x0,lsr #32
K_S21
add x22,x22,w1,uxtw
K_S21
add x22,x22,x1,lsr #32
K_S21
add x22,x22,w2,uxtw
K_S21
add x22,x22,x2,lsr #32
K_S21
add x22,x22,w3,uxtw
K_S21
add x22,x22,x3,lsr #32
K_S21
add x22,x22,w4,uxtw
K_S21
add x22,x22,x4,lsr #32
K_S21
add x22,x22,w5,uxtw
K_S21
add x22,x22,x5,lsr #32
K_S21
add x22,x22,w6,uxtw
K_S21
add x22,x22,x6,lsr #32
K_S21
add x22,x22,w7,uxtw
K_S21
add x22,x22,x7,lsr #32
K_S21
.endr
delta_b1_apply_end:
K_p 19,20
b.lo delta_b1_apply
ret
//@end
//@seg delta_b1_apply_tail
delta_b1_apply_tail:
K_p 19,9
b.hs .Lv
.Ll:
ldr w0,[x19],#4
add x22,x22,w0,uxtw
K_S21
K_p 19,9
b.lo .Ll
.Lv:
ret
//@end
.macro K_MC ra,rb
K_MU x14,x15,\ra,\rb
adds x11,x11,x14
adcs x12,x12,x15
adc x13,x13,xzr
.endm
.macro K_SH off
str x11,[x2,#\off]
mov x11,x12
mov x12,x13
mov x13,#0
.endm
//@seg mul4_sb
mul4_sb:
ldp x3,x4,[x0]
K_a x5,x6,x0,16
ldp x7,x8,[x1]
K_a x9,x10,x1,16
K_MU x11,x12,x3,x7
K_r 13,0
str x11,[x2]
K_o 11,12
K_r 12,0
K_MC x3,x8
K_MC x4,x7
K_SH 8
K_MC x3,x9
K_MC x4,x8
K_MC x5,x7
K_SH 16
K_MC x3,x10
K_MC x4,x9
K_MC x5,x8
K_MC x6,x7
K_SH 24
K_MC x4,x10
K_MC x5,x9
K_MC x6,x8
K_SH 32
K_MC x5,x10
K_MC x6,x9
K_d x11,x2,40
K_o 11,12
K_o 12,13
K_MU x14,x15,x6,x10
K_j 11,11,14
adc x12,x12,x15
K_b x11,x12,x2,48
ret
//@end
//@seg srt_odd_norm8_find
srt_odd_norm8_find:
K_e x3,x0,x2
cbnz x3,srt_odd_norm8_mid
K_V31 x2,#1,#8
b.lo srt_odd_norm8_find
//@end
//@seg srt_odd_norm8_mid
srt_odd_norm8_mid:
rbit x4,x3
clz x4,x4
K_r 5,64
K_i 5,5,4
K_r 6,0
//@end
//@seg srt_odd_norm8_shift
srt_odd_norm8_shift:
K_h 7,6,2
cmp x7,#8
b.hs srt_odd_zero_limb
K_e x8,x0,x7
lsr x8,x8,x4
K_q 9,7,1
cmp x9,#8
b.hs srt_odd_no_hi
K_e x10,x0,x9
lsl x10,x10,x5
tst x4,x4
csel x10,x10,xzr,ne
orr x8,x8,x10
srt_odd_no_hi:
b srt_odd_store
srt_odd_zero_limb:
K_r 8,0
srt_odd_store:
str x8,[x1,x6,lsl #3]
K_V31 x6,#1,#8
b.lo srt_odd_norm8_shift
//@end
.macro K_I6
mul x2,x0,x1
sub x2,x3,x2
mul x1,x1,x2
.endm
//@seg inv64_odd
inv64_odd:
K_r 1,1
K_r 3,2
K_I6
K_I6
K_I6
K_I6
K_I6
K_I6
ret
//@end
//@seg cios8_setup
cios8_setup:
ldp x19,x20,[x1]
K_a x21,x22,x1,16
K_a x23,x24,x1,32
K_a x25,x26,x1,48
K_r 8,0
K_r 9,0
K_r 10,0
K_r 11,0
K_r 12,0
K_r 13,0
K_r 14,0
K_r 15,0
K_r 16,0
K_r 5,0
//@end
//@seg cios8_outer_pre
cios8_outer_pre:
K_e x6,x0,x5
//@end
.macro K_8M op,a0,a1,a2,a3,a4,a5,a6,a7
\op x27,x6,x19
adds \a0,\a0,x27
\op x27,x6,x20
adcs \a1,\a1,x27
\op x27,x6,x21
adcs \a2,\a2,x27
\op x27,x6,x22
adcs \a3,\a3,x27
\op x27,x6,x23
adcs \a4,\a4,x27
\op x27,x6,x24
adcs \a5,\a5,x27
\op x27,x6,x25
adcs \a6,\a6,x27
\op x27,x6,x26
adcs \a7,\a7,x27
.endm
.macro K_8R op,off,d0,s0,d1,s1
ldp x27,x28,[x2,#\off]
\op x29,x6,x27
\op x30,x6,x28
adcs \d0,\s0,x29
adcs \d1,\s1,x30
.endm
//@seg cios8_inner_mul
cios8_inner_mul:
K_8M mul,x8,x9,x10,x11,x12,x13,x14,x15
adcs x16,x16,xzr
adc x7,xzr,xzr
K_8M umulh,x9,x10,x11,x12,x13,x14,x15,x16
adc x7,x7,xzr
//@end
//@seg cios8_outer_mid
cios8_outer_mid:
mul x6,x8,x3
//@end
//@seg cios8_inner_red
cios8_inner_red:
ldp x27,x28,[x2]
mul x29,x6,x27
mul x30,x6,x28
adds xzr,x8,x29
adcs x9,x9,x30
K_8R mul,16,x10,x10,x11,x11
K_8R mul,32,x12,x12,x13,x13
K_8R mul,48,x14,x14,x15,x15
adcs x16,x16,xzr
adc x7,x7,xzr
ldp x27,x28,[x2]
umulh x29,x6,x27
umulh x30,x6,x28
K_j 8,9,29
adcs x9,x10,x30
K_8R umulh,16,x10,x11,x11,x12
K_8R umulh,32,x12,x13,x13,x14
K_8R umulh,48,x14,x15,x15,x16
adc x16,x7,xzr
//@end
//@seg cios8_outer_post
cios8_outer_post:
K_V31 x5,#1,#8
b.lo cios8_outer_pre
//@end
//@seg cios8_csub_init
cios8_csub_init:
ldp x27,x28,[x2]
K_k 19,8,27
K_l 20,9,28
K_a x27,x28,x2,16
K_l 21,10,27
K_l 22,11,28
//@end
//@seg cios8_csub_loop
cios8_csub_loop:
K_a x27,x28,x2,32
K_l 23,12,27
K_l 24,13,28
K_a x27,x28,x2,48
K_l 25,14,27
K_l 26,15,28
//@end
//@seg cios8_csel_init
cios8_csel_init:
sbcs xzr,x16,xzr
K_V20 x8,x19,x9,x20
K_V20 x10,x21,x11,x22
//@end
//@seg cios8_csel_loop
cios8_csel_loop:
K_V20 x12,x23,x13,x24
K_V20 x14,x25,x15,x26
stp x8,x9,[x17]
K_b x10,x11,x17,16
K_b x12,x13,x17,32
K_b x14,x15,x17,48
//@end
//@seg bingcd8_io
bingcd8_io:
ldp x0,x1,[x25]
K_a x2,x3,x25,16
K_a x4,x5,x25,32
K_a x6,x7,x25,48
ldp x8,x9,[x26]
K_a x10,x11,x26,16
K_a x12,x13,x26,32
K_a x14,x15,x26,48
stp x0,x1,[x27]
K_b x2,x3,x27,16
K_b x4,x5,x27,32
K_b x6,x7,x27,48
ret
//@end
//@seg bingcd8_chk
bingcd8_loop:
orr x16,x8,x9
orr x17,x10,x11
orr x16,x16,x17
orr x17,x12,x13
orr x16,x16,x17
orr x17,x14,x15
orr x16,x16,x17
cbz x16,bingcd8_done
//@end
//@seg bingcd8_odd_sub
bingcd8_odd_sub:
tbz x8,#0,bingcd8_shr_v
K_k 16,8,0
K_l 17,9,1
K_l 19,10,2
K_l 20,11,3
K_l 21,12,4
K_l 22,13,5
K_l 23,14,6
K_l 24,15,7
b.hs bingcd8_shr_d
//@end
//@seg bingcd8_swap
bingcd8_swap:
K_k 16,0,8
K_l 17,1,9
K_l 19,2,10
K_l 20,3,11
K_l 21,4,12
K_l 22,5,13
K_l 23,6,14
K_l 24,7,15
K_o 0,8
K_o 1,9
K_o 2,10
K_o 3,11
K_o 4,12
K_o 5,13
K_o 6,14
K_o 7,15
//@end
//@seg bingcd8_shr_d
bingcd8_shr_d:
extr x8,x17,x16,#1
extr x9,x19,x17,#1
extr x10,x20,x19,#1
extr x11,x21,x20,#1
extr x12,x22,x21,#1
extr x13,x23,x22,#1
extr x14,x24,x23,#1
lsr x15,x24,#1
b bingcd8_loop
//@end
//@seg bingcd8_shr_v
bingcd8_shr_v:
K_EX x8,x9,x10,x11,x12,x13,x14,x15
b bingcd8_loop
bingcd8_done:
//@end
//@seg hensel_div8_outer
hensel_div8_outer:
K_e x10,x21,x8
mul x9,x10,x1
str x9,[x23,x8,lsl #3]
K_r 11,0
K_r 12,0
K_r 10,0
K_r 14,8
K_i 14,14,8
//@end
//@seg hensel_div8_inner
hensel_div8_inner:
K_e x13,x22,x10
K_h 15,8,10
K_e x16,x21,x15
K_MU x17,x7,x9,x13
K_j 17,17,11
adc x11,x7,xzr
K_k 16,16,17
cset x7,lo
K_k 16,16,12
cset x17,lo
orr x12,x7,x17
str x16,[x21,x15,lsl #3]
K_V31 x10,#1,x14
b.lo hensel_div8_inner
//@end
//@seg r4_4clamp_inner_tw
seg_r4_4clamp_inner_tw:
.LA:
ldr x5,[x0]
ldr x6,[x1]
ldr x7,[x2]
ldr x8,[x3]
ldp x9,x10,[x4],#16
ldp x11,x12,[x4],#16
ldp x13,x14,[x4],#16
K_SR x5
K_4N x5,x6,x7,x8,x9,x10,x11,x12
K_V14
str x8,[x3],#8
K_V9
b.lo .LA
//@end
ret
//@seg r4_4clamp_hoist_tw_x2
seg_r4_4clamp_hoist_tw_x2:
.Lz:
K_RC
K_V9
b.lo .Lz
//@end
ret
//@seg r4_4clamp_hoist_tw_x4
seg_r4_4clamp_hoist_tw_x4:
.Li:
.rept 2
K_RC
.endr
K_V9
b.lo .Li
//@end
ret
//@seg r4_4clamp_hoist_tw_x8
seg_r4_4clamp_hoist_tw_x8:
.Lj:
.rept 4
K_RC
.endr
K_V9
b.lo .Lj
//@end
ret
//@seg r4_4clamp_hoist_tw_x16
seg_r4_4clamp_hoist_tw_x16:
.Lf:
.rept 8
K_RC
.endr
K_V9
b.lo .Lf
//@end
ret
//@seg r4_noclamp_hoist_tw_x2
seg_r4_noclamp_hoist_tw_x2:
.LB:
K_RN
K_V9
b.lo .LB
//@end
ret
//@seg r4_noclamp_hoist_tw_x4
seg_r4_noclamp_hoist_tw_x4:
.LC:
.rept 2
K_RN
.endr
K_V9
b.lo .LC
//@end
ret
//@seg r4_noclamp_hoist_tw_x8
seg_r4_noclamp_hoist_tw_x8:
.LD:
.rept 4
K_RN
.endr
K_V9
b.lo .LD
//@end
ret
//@seg r4_noclamp_hoist_tw_x16
seg_r4_noclamp_hoist_tw_x16:
.Ls:
.rept 8
K_RN
.endr
K_V9
b.lo .Ls
//@end
ret
//@seg r4_s0_signed_x4
seg_r4_s0_signed_x4:
.LT:
K_g x4,x0
K_q 1,0,64
K_g x20,x1
K_RS x4,x5,x6,x7
K_RS x8,x9,x10,x11
K_RS x20,x21,x22,x23
K_RS x24,x25,x26,x27
st64b x4,[x0]
st64b x20,[x1]
K_V31 x0,#128,x28
b.lo .LT
//@end
ret
.macro K_AS u,v,a,b
add \u,\a,\b
sub \v,\a,\b
.endm
//@seg r2_s0_fwd_ls64
seg_r2_s0_fwd_ls64:
.LR:
K_g x4,x0
K_AS x20,x21,x4,x5
K_AS x22,x23,x6,x7
K_AS x24,x25,x8,x9
K_AS x26,x27,x10,x11
K_V0 x20,x0,#64
K_p 0,28
b.lo .LR
//@end
ret
//@seg r2_s0_inv_ls64
seg_r2_s0_inv_ls64:
.LS:
K_g x4,x0
K_SR x4
K_SR x5
K_SR x6
K_SR x7
K_SR x8
K_SR x9
K_SR x10
K_SR x11
K_AS x22,x23,x4,x5
K_AS x24,x25,x6,x7
K_AS x26,x27,x8,x9
K_AS x28,x29,x10,x11
K_V0 x22,x0,#64
K_p 0,16
b.lo .LS
//@end
ret
.macro K_40
ldp x5,x6,[x0]
ldp x7,x8,[x0,#16]
add x9,x5,x7
subs x15,x9,x20
csel x9,x15,x9,hs
add x10,x5,x20
sub x10,x10,x7
subs x15,x10,x20
csel x10,x15,x10,hs
add x11,x6,x8
subs x15,x11,x20
csel x11,x15,x11,hs
add x12,x6,x20
sub x12,x12,x8
umulh x15,x12,x23
mul x12,x12,x22
msub x12,x15,x19,x12
add x5,x9,x11
add x7,x9,x20
sub x7,x7,x11
add x6,x10,x12
add x8,x10,x20
sub x8,x8,x12
stp x5,x6,[x0],#16
stp x7,x8,[x0],#16
.endm
//@seg r4_s0
seg_r4_s0:
.LY:
K_40
K_V9
b.lo .LY
//@end
ret
//@seg r4_s0_x2
seg_r4_s0_x2:
.LE:
.rept 2
K_40
.endr
K_V9
b.lo .LE
//@end
ret
//@seg r2_s0_x2
seg_r2_s0_x2:
.LX:
ldp x5,x6,[x0]
K_a x7,x8,x0,16
K_V28 x9,x5,x6,x10,x20
K_V28 x11,x7,x8,x12,x20
stp x9,x10,[x0],#16
stp x11,x12,[x0],#16
K_V9
b.lo .LX
//@end
ret
.macro K_S5 va,wm,wp
umulh x15,\va,\wp
mul \va,\va,\wm
msub \va,x15,x19,\va
.endm
.macro K_C2 va
subs x15,\va,x20
csel \va,x15,\va,hs
.endm
.macro K_L5S r,o
ldp x25,x26,[x21,#\o]
K_SS \r,x25,x26
.endm
.macro K_L5U r,o
ldp x25,x26,[x21,#\o]
K_S5 \r,x25,x26
.endm
.macro K_A2 d,a,b
add \d,\a,\b
K_C2 \d
.endm
.macro K_S2A d,a,b
add \d,\a,x20
sub \d,\d,\b
K_C2 \d
.endm
//@seg r3_shoup_signed
seg_r3_shoup_signed:
.Ly:
K_V18
K_SR x5
K_SS x6,x8,x9
K_SS x7,x10,x11
K_h 12,6,7
K_i 13,6,7
smulh x15,x12,x22
mul x14,x12,x21
K_n 14,15,19,14
K_SS x13,x23,x25
K_h 14,5,14
K_h 5,5,12
K_h 6,14,13
K_i 7,14,13
K_V14
K_V9
b.lo .Ly
//@end
ret
//@seg r5_shoup_signed
seg_r5_shoup_signed:
.LF:
K_V29
K_V5
K_SR x6
K_SS x7,x11,x12
K_SS x8,x13,x14
K_V5
K_SS x9,x11,x12
K_SS x10,x13,x14
K_h 11,7,10
K_h 12,8,9
K_i 13,7,10
K_i 14,8,9
K_h 16,11,12
K_i 17,11,12
K_Z18
K_L5S x16,0
K_L5S x17,16
K_h 16,6,16
K_h 27,16,17
K_i 28,16,17
K_L5S x22,32
K_L5S x13,48
K_L5S x14,64
K_h 29,22,13
K_h 23,22,14
K_h 7,27,29
K_i 10,27,29
K_h 8,28,23
K_i 9,28,23
K_V30
K_V9
b.lo .LF
//@end
ret
//@seg r3_shoup_bfly
seg_r3_shoup_bfly:
.LL:
K_V18
K_C2 x5
K_S5 x6,x8,x9
K_S5 x7,x10,x11
K_A2 x12,x6,x7
K_h 13,6,20
K_i 13,13,7
umulh x15,x12,x22
mul x14,x12,x21
K_n 14,15,19,14
K_S5 x13,x23,x25
K_A2 x14,x5,x14
K_h 5,5,12
K_V28 x6,x14,x13,x7,x20
K_V14
K_V9
b.lo .LL
//@end
ret
//@seg r5_shoup_bfly
seg_r5_shoup_bfly:
.LM:
K_V29
K_V5
K_C2 x6
K_S5 x7,x11,x12
K_S5 x8,x13,x14
K_V5
K_S5 x9,x11,x12
K_S5 x10,x13,x14
K_A2 x11,x7,x10
K_A2 x12,x8,x9
K_S2A x13,x7,x10
K_S2A x14,x8,x9
K_A2 x16,x11,x12
K_h 17,11,20
K_i 17,17,12
K_Z18
K_L5U x16,0
K_L5U x17,16
K_A2 x16,x6,x16
K_A2 x27,x16,x17
K_S2A x28,x16,x17
K_L5U x22,32
K_L5U x13,48
K_L5U x14,64
K_A2 x29,x22,x13
K_A2 x23,x22,x14
K_V28 x7,x27,x29,x10,x20
K_V28 x8,x28,x23,x9,x20
K_V30
K_V9
b.lo .LM
//@end
ret
//@seg ntt_pwise_mont
seg_ntt_pwise_mont:
.LK:
K_g x4,x0
K_g x20,x1
K_q 0,0,64
K_q 1,1,64
K_SM x4,x20
K_SM x5,x21
K_SM x6,x22
K_SM x7,x23
K_SM x8,x24
K_SM x9,x25
K_SM x10,x26
K_SM x11,x27
K_V0 x4,x2,#64
K_p 0,3
b.lo .LK
//@end
ret
.macro K_C2G a,b,o
K_SC \a,x21,x22,x19,x5,x6
K_SU \b,x23,x25,x20,x5
sub x8,\b,\a
K_SC x8,x26,x27,x20,x5,x6
K_MU x9,x10,x8,x19
adds x9,x9,\a
adc x10,x10,xzr
adds x9,x9,x11
adc x10,x10,x12
and \o,x9,x28
.endm
//@seg ntt2_crt_garner
seg_ntt2_crt_garner:
.L0C:
ldp x3,x14,[x0],#16
ldp x4,x15,[x1],#16
K_C2G x3,x4,x13
extr x11,x10,x9,#50
lsr x12,x10,#50
K_C2G x14,x15,x16
stp x13,x16,[x2],#16
extr x11,x10,x9,#50
lsr x12,x10,#50
K_V9
b.lo .L0C
//@end
ret
//@seg ntt3_crt_garner
seg_ntt3_crt_garner:
.L0D:
ldr x4,[x0],#8
ldr x5,[x1],#8
ldr x6,[x2],#8
ldp x15,x16,[x14]
K_SC x4,x15,x16,x19,x7,x8
K_a x15,x16,x14,16
K_SU x5,x15,x16,x20,x7
K_a x15,x16,x14,32
K_SU x6,x15,x16,x21,x7
K_i 5,5,4
K_SC x5,x22,x23,x20,x7,x8
K_i 6,6,4
K_SU x6,x25,x26,x21,x7
K_i 6,6,5
K_SC x6,x27,x28,x21,x7,x8
K_MU x9,x10,x5,x19
K_j 9,9,4
adc x10,x10,xzr
K_MU x7,x8,x6,x29
K_j 9,9,7
adcs x10,x10,x8
adc x11,xzr,xzr
K_MU x7,x8,x6,x30
K_j 10,10,7
adc x11,x11,x8
K_j 9,9,12
adcs x12,x10,x13
adc x13,x11,xzr
str x9,[x3],#8
K_p 0,17
b.lo .L0D
//@end
ret
//@seg desc_zero16
seg_desc_zero16:
.LH:
.rept 16
st64b x2,[x0]
K_q 0,0,64
.endr
K_p 0,1
b.lo .LH
//@end
ret
.macro K_O8 d
ld64b x2,[x0]
add x0,x0,#64
orr x2,x2,x3
orr x4,x4,x5
orr x6,x6,x7
orr x8,x8,x9
orr x2,x2,x4
orr x6,x6,x8
orr \d,x2,x6
.endm
//@seg desc_scan8_u8
seg_desc_scan8_u8:
.LG:
K_O8 x10
.rept 7
K_O8 x2
orr x10,x10,x2
.endr
tst x10,x19
b.ne .LN
K_p 0,1
b.lo .LG
//@end
.LN:
ret
//@seg desc_sieve_hit8
seg_desc_sieve_hit8:
K_g x8,x5
K_DH x8
K_DH x9
K_DH x10
K_DH x11
K_DH x12
K_DH x13
K_DH x14
K_DH x15
K_q 5,5,64
//@end
.LU:
ret
.macro K_E8 a,b,c,d,e,f,g,h
extr \a,x20,x19,#1
extr \b,x21,x20,#1
extr \c,x22,x21,#1
extr \d,x23,x22,#1
extr \e,x24,x23,#1
extr \f,x25,x24,#1
extr \g,x26,x25,#1
lsr \h,x26,#1
.endm
.macro K_Z8 a,b,c,d,e,f,g,h
orr x16,\a,\b
orr x17,\c,\d
orr x16,x16,\e
orr x17,x17,\f
orr x16,x16,\g
orr x17,x17,\h
orr x16,x16,x17
.endm
.macro K_P8 o,r,a,b,c,d,e,f,g,h
\o \a,\b,[\r,#0]
\o \c,\d,[\r,#16]
\o \e,\f,[\r,#32]
\o \g,\h,[\r,#48]
.endm
//@seg reg_bingcd8_io
seg_reg_bingcd8_io:
K_P8 ldp,x28,x0,x1,x2,x3,x4,x5,x6,x7
K_P8 ldp,x29,x8,x9,x10,x11,x12,x13,x14,x15
K_Z8 x8,x9,x10,x11,x12,x13,x14,x15
cbz x16,.L0r
//@end
//@seg reg_bingcd8_u_odd_chk
seg_reg_bingcd8_u_odd_chk:
.L0:
tbz x8,#0,.L0y
//@end
//@seg reg_bingcd8_u_odd_ge
seg_reg_bingcd8_u_odd_ge:
K_BS sbcs,x8,x9,x10,x11,x12,x13,x14,x15,x0,x1,x2,x3,x4,x5,x6,x7
b.lo .L0x
K_E8 x8,x9,x10,x11,x12,x13,x14,x15
K_Z8 x8,x9,x10,x11,x12,x13,x14,x15
cbnz x16,.L0
b .L0r
//@end
//@seg reg_bingcd8_u_odd_lt
seg_reg_bingcd8_u_odd_lt:
.L0x:
K_BS sbc,x0,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15
K_E8 x0,x1,x2,x3,x4,x5,x6,x7
b .L1
//@end
//@seg reg_bingcd8_v_even
seg_reg_bingcd8_v_even:
.L0y:
K_EX x8,x9,x10,x11,x12,x13,x14,x15
b .L0
//@end
//@seg reg_bingcd8_v_odd_chk
seg_reg_bingcd8_v_odd_chk:
.L1:
tbz x0,#0,.L0w
//@end
//@seg reg_bingcd8_v_odd_ge
seg_reg_bingcd8_v_odd_ge:
K_BS sbcs,x0,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15
b.lo .L0z
K_E8 x0,x1,x2,x3,x4,x5,x6,x7
K_Z8 x0,x1,x2,x3,x4,x5,x6,x7
cbnz x16,.L1
b .L0s
//@end
//@seg reg_bingcd8_v_odd_lt
seg_reg_bingcd8_v_odd_lt:
.L0z:
K_BS sbc,x8,x9,x10,x11,x12,x13,x14,x15,x0,x1,x2,x3,x4,x5,x6,x7
K_E8 x8,x9,x10,x11,x12,x13,x14,x15
b .L0
//@end
//@seg reg_bingcd8_u_even
seg_reg_bingcd8_u_even:
.L0w:
K_EX x0,x1,x2,x3,x4,x5,x6,x7
b .L1
//@end
//@seg reg_bingcd8_done_u
seg_reg_bingcd8_done_u:
.L0r:
K_P8 stp,x27,x0,x1,x2,x3,x4,x5,x6,x7
//@end
ret
//@seg reg_bingcd8_done_v
seg_reg_bingcd8_done_v:
.L0s:
K_P8 stp,x27,x8,x9,x10,x11,x12,x13,x14,x15
//@end
ret
.macro K_M5 o,m,a,b,c,d,e
\o x10,\a,\m
\o x11,\b,\m
\o x12,\c,\m
\o x13,\d,\m
\o x14,\e,\m
.endm
.macro K_A5 a,b,c,d,e
adds \a,\a,x10
adcs \b,\b,x11
adcs \c,\c,x12
adcs \d,\d,x13
adcs \e,\e,x14
.endm
.macro K_M5R o
\o x10,x9,x22
\o x11,x9,x23
\o x12,x9,x24
\o x13,x9,x25
\o x14,x9,x26
.endm
.macro K_5R
ldr x5,[x6],#8
K_M5 mul,x5,x0,x1,x2,x3,x4
K_A5 x15,x16,x17,x27,x19
adcs x20,x20,xzr
adc x21,xzr,xzr
K_M5 umulh,x5,x0,x1,x2,x3,x4
K_A5 x16,x17,x27,x19,x20
adc x21,x21,xzr
mul x9,x15,x7
K_M5R mul
adds xzr,x15,x10
adcs x15,x16,x11
adcs x16,x17,x12
adcs x17,x27,x13
adcs x27,x19,x14
adcs x19,x20,xzr
adc x20,x21,xzr
K_M5R umulh
K_A5 x15,x16,x17,x27,x19
adc x20,x20,xzr
.endm
//@seg mont5_cios_prologue
seg_mont5_cios:
sub sp,sp,#80
K_b x19,x20,sp,0
K_b x21,x22,sp,16
K_b x23,x24,sp,32
K_b x25,x26,sp,48
K_d x27,sp,64
K_a x0,x1,x5,0
K_a x2,x3,x5,16
K_c x4,x5,32
K_a x22,x23,x9,0
K_a x24,x25,x9,16
K_c x26,x9,32
K_r 15,0
K_r 16,0
K_r 17,0
K_r 27,0
K_r 19,0
K_r 20,0
//@end
//@seg mont5_cios_round
K_5R
//@end
.rept 4
K_5R
.endr
//@seg mont5_cios_epilogue
K_k 10,15,22
K_l 11,16,23
K_l 12,17,24
K_l 13,27,25
K_l 14,19,26
sbcs xzr,x20,xzr
K_V20 x15,x10,x16,x11
K_V20 x17,x12,x27,x13
csel x19,x14,x19,hs
K_b x15,x16,x8,0
K_b x17,x27,x8,16
K_d x19,x8,32
K_V24 x19,x20,#0,x21,x22,#16
K_V24 x23,x24,#32,x25,x26,#48
K_c x27,sp,64
add sp,sp,#80
ret
//@end
.macro K_2R ca,cb
mul x11,x7,x6
K_MU x12,x13,x11,x4
K_MU x14,x15,x11,x5
adds xzr,x7,x12
adcs x7,x8,x14
adcs x8,x9,xzr
adc x9,\ca,\cb
adds x7,x7,x13
adcs x8,x8,x15
adc x9,x9,xzr
.endm
//@seg mont2_cios
seg_mont2_cios:
K_MU x7,x8,x0,x2
K_MU x9,x10,x1,x2
K_j 8,8,9
adc x9,x10,xzr
K_2R xzr,xzr
K_MU x10,x11,x0,x3
K_MU x12,x13,x1,x3
K_j 7,7,10
adcs x8,x8,x12
adcs x9,x9,xzr
adc x10,xzr,xzr
K_j 8,8,11
adcs x9,x9,x13
adc x10,x10,xzr
K_2R x10,xzr
K_k 10,7,4
K_l 11,8,5
sbcs xzr,x9,xzr
csel x0,x10,x7,hs
csel x1,x11,x8,hs
ret
//@end
//@seg bingcd_gen_loop
seg_bingcd_gen:
.L0v:
K_o 3,1
K_o 4,2
K_r 5,0
.L0B:
ldr x6,[x3],#8
orr x5,x5,x6
sub x4,x4,#1
cbnz x4,.L0B
cbz x5,.L0q
ldr x6,[x1]
tbnz x6,#0,.L0n
sub x4,x2,#1
K_r 7,0
.L0A:
K_e x6,x1,x4
lsr x8,x6,#1
orr x8,x8,x7
str x8,[x1,x4,lsl #3]
lsl x7,x6,#63
subs x4,x4,#1
b.pl .L0A
b .L0v
.L0n:
sub x4,x2,#1
.L0o:
K_e x6,x0,x4
K_e x7,x1,x4
K_p 6,7
b.ne .L0p
subs x4,x4,#1
b.pl .L0o
b .L0q
.L0p:
b.hs .L0u
K_o 9,0
K_o 0,1
K_o 1,9
.L0u:
K_o 3,0
K_o 4,1
K_o 5,2
subs xzr,xzr,xzr
.L0t:
ldr x6,[x3]
ldr x7,[x4],#8
K_l 8,6,7
str x8,[x3],#8
sub x5,x5,#1
cbnz x5,.L0t
K_o 9,0
K_o 0,1
K_o 1,9
sub x4,x2,#1
K_r 7,0
b .L0A
.L0q:
ret
//@end
.macro K_CM a,b
mul x16,x28,\a
adcs \b,\b,x16
.endm
.macro K_CU a,b
umulh x16,x28,\a
adcs \b,\b,x16
.endm
.macro K_G4
ldp x8,x9,[x29],#16
ldp x10,x11,[x29],#16
ldp x20,x21,[x30]
ldp x22,x23,[x30,#16]
mul x16,x28,x8
adds x20,x20,x16
K_CM x9,x21
K_CM x10,x22
K_CM x11,x23
umulh x11,x28,x11
adc x11,x11,xzr
adds x20,x20,x17
K_CU x8,x21
K_CU x9,x22
K_CU x10,x23
adc x17,x11,xzr
.endm
.macro K_G8
ld64b x8,[x29]
add x29,x29,#64
ld64b x20,[x30]
mul x16,x28,x8
adds x20,x20,x16
K_CM x9,x21
K_CM x10,x22
K_CM x11,x23
K_CM x12,x24
K_CM x13,x25
K_CM x14,x26
K_CM x15,x27
umulh x15,x28,x15
adc x15,x15,xzr
adds x20,x20,x17
K_CU x8,x21
K_CU x9,x22
K_CU x10,x23
K_CU x11,x24
K_CU x12,x25
K_CU x13,x26
K_CU x14,x27
adc x17,x15,xzr
.endm
.macro K_G1 l
K_MU x15,x16,x28,x8
adds x15,x15,x17
adc x16,x16,xzr
adds x15,x15,x9
adc x17,x16,xzr
str x15,[x30],#8
subs x19,x19,#1
b.ne \l
.endm
.macro K_8S
stp x21,x22,[x30,#0]
stp x23,x24,[x30,#16]
stp x25,x26,[x30,#32]
str x27,[x30,#48]
add x30,x30,#64
sub x19,x19,#8
cmp x19,#8
.endm
//@seg cios_gen_setup
seg_cios_gen:
K_o 30,3
K_q 19,4,2
.Lcg_z:
str xzr,[x30],#8
subs x19,x19,#1
b.ne .Lcg_z
K_r 7,0
//@end
//@seg cios_gen_outer
.Lcg_outer:
K_e x28,x0,x7
K_o 29,1
K_Z19
b.lo .Lcg_mtail
//@end
//@seg cios_gen_mul_inner
.Lcg_mul8:
K_G8
K_V0 x20,x30,#64
sub x19,x19,#8
cmp x19,#8
b.hs .Lcg_mul8
.Lcg_mtail:
cmp x19,#4
b.lo .Lcg_m1chk
K_G4
stp x20,x21,[x30],#16
stp x22,x23,[x30],#16
sub x19,x19,#4
.Lcg_m1chk:
cbz x19,.Lcg_mdone
.Lcg_m1:
ldr x8,[x29],#8
ldr x9,[x30]
K_G1 .Lcg_m1
.Lcg_mdone:
//@end
//@seg cios_gen_mid
ldr x9,[x30]
K_j 9,9,17
str x9,[x30]
adc x16,xzr,xzr
K_d x16,x30,8
ldr x9,[x3]
mul x28,x9,x5
K_o 29,2
K_Z19
b.lo .Lcg_rtail0
K_G8
K_8S
b.lo .Lcg_rtail
//@end
//@seg cios_gen_red_inner
.Lcg_red8:
K_G8
sub x16,x30,#8
str x20,[x16]
K_8S
b.hs .Lcg_red8
.Lcg_rtail:
cmp x19,#4
b.lo .Lcg_r1pre
K_G4
sub x16,x30,#8
str x20,[x16]
K_b x21,x22,x30,0
K_d x23,x30,16
K_q 30,30,32
sub x19,x19,#4
.Lcg_r1pre:
sub x30,x30,#8
cbz x19,.Lcg_rdone
.Lcg_r1:
ldr x8,[x29],#8
K_c x9,x30,8
K_G1 .Lcg_r1
b .Lcg_rdone
.Lcg_rtail0:
K_G4
K_b x21,x22,x30,0
K_d x23,x30,16
K_q 30,30,24
sub x19,x19,#4
cbz x19,.Lcg_rdone
b .Lcg_r1
.Lcg_rdone:
//@end
//@seg cios_gen_outer_end
K_c x9,x30,8
K_j 9,9,17
str x9,[x30]
K_c x16,x30,16
adc x16,x16,xzr
K_d x16,x30,8
K_d xzr,x30,16
K_V31 x7,#1,x4
b.lo .Lcg_outer
//@end
//@seg cios_gen_epilogue
K_o 29,2
K_o 30,3
K_o 15,6
K_o 19,4
subs xzr,xzr,xzr
.Lcg_sub:
ldr x9,[x30],#8
ldr x8,[x29],#8
K_l 16,9,8
str x16,[x15],#8
sub x19,x19,#1
cbnz x19,.Lcg_sub
ldr x9,[x30]
sbcs xzr,x9,xzr
b.hs .Lcg_done
K_o 30,3
K_o 15,6
K_o 19,4
.Lcg_cpy:
ldr x9,[x30],#8
str x9,[x15],#8
sub x19,x19,#1
cbnz x19,.Lcg_cpy
.Lcg_done:
ret
//@end
.macro K_MH r,l
\l:
ldr x9,[\r,x7,lsl #3]
lsr x11,x9,#1
orr x11,x11,x10
str x11,[\r,x7,lsl #3]
lsl x10,x9,#63
subs x7,x7,#1
b.pl \l
.endm
.macro K_ML a,b,o1,o2,l
mov x6,\a
mov x7,\b
mov x8,x2
\o1 xzr,xzr,xzr
\l:
ldr x9,[x6]
ldr x10,[x7],#8
\o2 x11,x9,x10
str x11,[x6],#8
sub x8,x8,#1
cbnz x8,\l
.endm
//@seg modinv_gen_loop
seg_modinv_gen:
.LQ:
K_o 6,1
K_o 7,2
K_r 8,0
.LV:
ldr x9,[x6],#8
orr x8,x8,x9
sub x7,x7,#1
cbnz x7,.LV
cbz x8,.L6
ldr x9,[x1]
tbnz x9,#0,.Lg
.L3:
sub x7,x2,#1
K_r 10,0
K_MH x1,.L0a
ldr x9,[x4]
K_r 10,0
tbz x9,#0,.Lh
K_o 6,4
K_o 7,5
K_o 8,2
adds xzr,xzr,xzr
.Lq:
ldr x9,[x6]
ldr x11,[x7],#8
adcs x9,x9,x11
str x9,[x6],#8
sub x8,x8,#1
cbnz x8,.Lq
adc x10,xzr,xzr
lsl x10,x10,#63
.Lh:
sub x7,x2,#1
K_MH x4,.L03
b .LQ
.Lg:
sub x7,x2,#1
.LP:
K_e x9,x0,x7
K_e x10,x1,x7
K_p 9,10
b.ne .Lo
subs x7,x7,#1
b.pl .LP
b .L6
.Lo:
b.lo .Lp
K_o 12,0
K_o 0,1
K_o 1,12
K_o 12,3
K_o 3,4
K_o 4,12
.Lp:
K_ML x1,x0,subs,sbcs,.L0b
K_ML x4,x3,subs,sbcs,.L04
b.hs .L3
K_ML x4,x5,adds,adcs,.L02
b .L3
.L6:
ret
//@end
//@seg list_p1
seg_list_p1:
.L7:
K_LA 0
K_LA 1
K_LA 2
K_LA 3
K_LA 4
K_LA 5
K_LA 6
K_LA 7
K_LA 8
K_LA 9
K_LA 10
K_LA 11
K_LA 12
K_LA 13
K_LA 14
K_LA 15
K_p 13,14
b.lo .L7
ret
K_LE 0,1
K_LE 1,2
K_LE 2,3
K_LE 3,4
K_LE 4,5
K_LE 5,6
K_LE 6,7
K_LE 7,8
K_LE 8,9
K_LE 9,10
K_LE 10,11
K_LE 11,12
K_LE 12,13
K_LE 13,14
K_LE 14,15
K_LEH 15
K_p 13,14
b.lo .L7
ret
K_LO 0,1
K_LO 1,2
K_LO 2,3
K_LO 3,4
K_LO 4,5
K_LO 5,6
K_LO 6,7
K_LO 7,8
K_LO 8,9
K_LO 9,10
K_LO 10,11
K_LO 11,12
K_LO 12,13
K_LO 13,14
K_LO 14,15
K_LOH 15
K_p 13,14
b.hs .LJ
K_h 0,7,20
ldadd x22,xzr,[x0]
K_j 1,0,20
b.pl .Lc1_0
b .Lb1_0
.LJ:
ret
//@end
//@seg list_b1_p2
seg_list_b1_p2:
.Lb1:
.rept 32
K_Z0
K_g x8,x20
K_Z3
ldadd x22,x16,[x0]
str x8,[x16]
ldadd x22,x16,[x1]
str x9,[x16]
ldadd x22,x16,[x2]
str x10,[x16]
ldadd x22,x16,[x3]
str x11,[x16]
ldadd x22,x16,[x4]
str x12,[x16]
ldadd x22,x16,[x5]
str x13,[x16]
ldadd x22,x16,[x6]
str x14,[x16]
ldadd x22,x16,[x7]
str x15,[x16]
.endr
K_p 19,21
b.lo .Lb1
ret
//@end
//@seg bcast_ls64
seg_bcast_ls64:
.Lbc64:
.rept 16
K_Z0
st64b x0,[x20]
K_Z3
.endr
K_p 19,21
b.lo .Lbc64
ret
//@end
//@seg b1_row_sec
seg_b1_row_sec:
K_o 23,30
subs x21,x21,#32
b.lo .Lbrs_t
.Lbrs32:
.rept 32
K_Z9
.endr
subs x21,x21,#32
b.hs .Lbrs32
.Lbrs_t:
K_q 21,21,32
cbz x21,.Lbrs_done
.Lbrs1:
K_Z9
subs x21,x21,#1
b.ne .Lbrs1
.Lbrs_done:
ret x23
//@end
.macro K_CN r,p
add x3,\r,\p
cmp \r,#0
csel \r,x3,\r,lt
subs x3,\r,\p
csel \r,x3,\r,ge
.endm
.macro K_ST8
str x0,[x21]
str x1,[x21,#64]
str x2,[x21,#128]
str x3,[x21,#192]
str x4,[x21,#256]
str x5,[x21,#320]
str x6,[x21,#384]
str x7,[x21,#448]
.endm
.macro K_MT5 a,b
mul x16,\a,\b
smulh x17,\a,\b
mul x16,x16,x22
smulh x28,x16,x19
sub \a,x17,x28
.endm
.macro K_M8A
K_MT5 x0,x8
K_MT5 x1,x9
K_MT5 x2,x10
K_MT5 x3,x11
K_MT5 x4,x12
K_MT5 x5,x13
K_MT5 x6,x14
K_MT5 x7,x15
.endm
.macro K_M8B
K_MT5 x8,x0
K_MT5 x9,x1
K_MT5 x10,x2
K_MT5 x11,x3
K_MT5 x12,x4
K_MT5 x13,x5
K_MT5 x14,x6
K_MT5 x15,x7
.endm
.macro K_B2 a,b,c,d
sub \a,\a,\b
add \b,\a,\b,lsl #1
sub \c,\c,\d
add \d,\c,\d,lsl #1
.endm
.macro K_M4L o
\o x0,x1,[x20,#0]
\o x2,x3,[x20,#32]
\o x4,x5,[x20,#64]
\o x6,x7,[x20,#96]
.endm
.macro K_M4Q
K_SQ x2,x16,x17
K_SQ x3,x16,x17
K_SQ x4,x8,x9
K_SQ x5,x8,x9
K_SQ x6,x10,x11
K_SQ x7,x10,x11
.endm
.macro K_R3K
K_B2 x2,x4,x3,x5
ldp x16,x17,[x26,#48]
K_SQ x2,x16,x17
K_SQ x3,x16,x17
ldp x16,x17,[x26,#32]
smulh x28,x4,x17
mul x6,x4,x16
msub x6,x28,x19,x6
smulh x28,x5,x17
mul x7,x5,x16
msub x7,x28,x19,x7
add x6,x0,x6
add x7,x1,x7
add x0,x0,x4
add x1,x1,x5
.endm
.macro K_SQ r,s,h
smulh x28,\r,\h
mul \r,\r,\s
msub \r,x28,x19,\r
.endm
.macro K_SL r,h
smulh x28,\r,\h
msub \r,x28,x19,\r
.endm
.macro K_SS0
K_SQ x0,x16,x17
K_SQ x1,x16,x17
K_SQ x2,x16,x17
K_SQ x3,x16,x17
K_SQ x4,x16,x17
K_SQ x5,x16,x17
K_SQ x6,x16,x17
K_SQ x7,x16,x17
.endm
.macro K_SS8
K_SQ x8,x16,x17
K_SQ x9,x16,x17
K_SQ x10,x16,x17
K_SQ x11,x16,x17
K_SQ x12,x16,x17
K_SQ x13,x16,x17
K_SQ x14,x16,x17
K_SQ x15,x16,x17
.endm
.macro K_SC0
K_SL x0,x17
K_SL x1,x17
K_SL x2,x17
K_SL x3,x17
K_SL x4,x17
K_SL x5,x17
K_SL x6,x17
K_SL x7,x17
.endm
.macro K_SC8
K_SL x8,x17
K_SL x9,x17
K_SL x10,x17
K_SL x11,x17
K_SL x12,x17
K_SL x13,x17
K_SL x14,x17
K_SL x15,x17
.endm
.macro K_SBF
sub x0,x0,x8
add x8,x0,x8,lsl #1
sub x1,x1,x9
add x9,x1,x9,lsl #1
sub x2,x2,x10
add x10,x2,x10,lsl #1
sub x3,x3,x11
add x11,x3,x11,lsl #1
sub x4,x4,x12
add x12,x4,x12,lsl #1
sub x5,x5,x13
add x13,x5,x13,lsl #1
sub x6,x6,x14
add x14,x6,x14,lsl #1
sub x7,x7,x15
add x15,x7,x15,lsl #1
.endm
.macro K_PW a,b
mul x24,\a,\b
smulh x25,\a,\b
mul x24,x24,x22
smulh x26,x24,x19
sub \a,x25,x26
.endm
.macro K_IR r
umulh x28,\r,x17
msub \r,x28,x19,\r
.endm
.macro K_G2H o1,o2,o3,r0,r1,r2,r3,a0,a1,a2,a3,a4
mul x8,\r0,x22
mul x25,\r1,x22
mul x26,\r2,x22
mul x27,\r3,x22
\o1 \a0,\a0,x8
\o2 \a1,\a1,x25
\o2 \a2,\a2,x26
\o2 \a3,\a3,x27
\o3 \a4,\a4,xzr
umulh x8,\r0,x22
umulh x25,\r1,x22
umulh x26,\r2,x22
umulh x27,\r3,x22
\o1 \a1,\a1,x8
\o2 \a2,\a2,x25
\o2 \a3,\a3,x26
\o3 \a4,\a4,x27
.endm
.macro K_G2 o1,o2,o3
ld64b x0,[x8]
ldr w22,[x23],#4
K_G2H \o1,\o2,\o3,x0,x1,x2,x3,x10,x11,x12,x13,x14
K_G2H \o1,\o2,\o3,x4,x5,x6,x7,x15,x16,x17,x19,x20
.endm
.macro K_G2L lb,o1,o2,o3
\lb:
K_V10
K_G2 \o1,\o2,\o3
add x8,x9,x28
K_G2 \o1,\o2,\o3
K_V10
K_G2 \o1,\o2,\o3
add x8,x9,x28
K_G2 \o1,\o2,\o3
subs x24,x24,#4
b.hs \lb
ret
.endm
.macro K_SD1
ld64b x0,[x21]
K_V27
K_SS0
ld64b x8,[x23]
ldp x16,x17,[x26,#32]
K_SS8
K_SBF
st64b x0,[x24]
ldp x16,x17,[x26,#48]
K_SS8
st64b x8,[x25]
K_V12
.endm
.macro K_SD2 lb
ld64b x8,[x22]
K_V25
K_SS8
K_SBF
st64b x8,[x21]
ld64b x8,[x24]
K_SBF
K_V0 x8,x20,#64
K_V0 x0,x22,#64
ld64b x0,[x21]
ld64b x8,[x25]
K_SBF
K_V0 x8,x21,#64
K_V0 x0,x23,#64
subs x27,x27,#8
b.ne \lb
ret
.endm
.macro K_R3Q
K_V27
K_SQ x2,x16,x17
K_SQ x3,x16,x17
K_V25
K_SQ x4,x16,x17
K_SQ x5,x16,x17
.endm
.macro K_GNR o,d,s,m
ldp x6,x7,[x26,\o]
smulh x8,\s,x7
mul \d,\s,x6
msub \d,x8,\m,\d
.endm
.macro K_M4E lb,l2
K_M4L stp
K_V6 x20,#16,x21,#1
b.ne \lb
K_V6 x20,#96,x27,#16
b.ne \l2
ret
.endm
//@seg ntt_in_red_ls64
.Lss_ir:
K_V12
K_IR x0
K_IR x1
K_IR x2
K_IR x3
K_IR x4
K_IR x5
K_IR x6
K_IR x7
st64b x0,[x21]
K_Z3
K_V6 x21,#64,x27,#8
b.ne .Lss_ir
ret
//@end
//@seg ntt_scale_ls64
.Lss_sc:
K_V12
K_SS0
K_V0 x0,x20,#64
subs x27,x27,#8
b.ne .Lss_sc
ret
//@end
//@seg ntt_ss_r4_dit_c_ls64
.Lss_dc:
K_SD1
K_r 17,12
K_SC0
K_SD2 .Lss_dc
//@end
//@seg ntt_ss_r4_dit_nc_ls64
.Lss_dn:
K_SD1
K_SD2 .Lss_dn
//@end
//@seg ntt_ss_r4_dif_c_ls64
.Lss_fc:
K_V12
K_g x8,x22
K_SBF
st64b x0,[x24]
st64b x8,[x25]
K_g x0,x21
K_g x8,x23
K_SBF
K_a x16,x17,x26,48
K_SS0
st64b x0,[x21]
K_g x0,x25
K_SBF
K_r 17,12
K_SC8
K_V0 x8,x20,#64
K_V25
K_SS0
K_V0 x0,x22,#64
K_g x0,x24
K_g x8,x21
K_SBF
K_V27
K_SS8
K_V0 x8,x21,#64
K_a x16,x17,x26,32
K_SS0
K_V0 x0,x23,#64
subs x27,x27,#8
b.ne .Lss_fc
ret
//@end
//@seg ntt_ss_r4_dit_m4
.Lss_dm4:
K_V22
.Lss_dm4i:
K_M4L ldp
K_SL x0,x26
K_SL x1,x26
K_M4Q
K_B2 x0,x4,x1,x5
K_B2 x2,x6,x3,x7
K_SQ x6,x24,x25
K_SQ x7,x24,x25
K_V26 x12,x4,x6,x0,x2
K_V26 x13,x5,x7,x1,x3
K_M4E .Lss_dm4i,.Lss_dm4
//@end
//@seg ntt_ss_r4_dit_m1
.Lss_dm1:
K_a x0,x1,x20,0
K_a x2,x3,x20,16
K_SL x0,x26
K_Z6
K_B2 x0,x2,x1,x3
K_SQ x3,x24,x25
K_V26 x16,x2,x3,x0,x1
K_Z11
b.ne .Lss_dm1
ret
//@end
//@seg ntt_ss_r4_dif_m1
.Lss_fm1:
K_a x0,x1,x20,0
K_a x2,x3,x20,16
K_B2 x0,x2,x1,x3
K_SQ x1,x24,x25
K_h 16,2,3
K_i 2,2,3
K_V32 x3,x0,x1
smulh x28,x16,x26
K_n 0,28,19,16
K_Z6
K_Z11
b.ne .Lss_fm1
ret
//@end
//@seg ntt_ss_r4_dif_m4
.Lss_fm4:
K_V22
.Lss_fm4i:
K_M4L ldp
K_B2 x0,x4,x1,x5
K_B2 x2,x6,x3,x7
K_SQ x2,x24,x25
K_SQ x3,x24,x25
K_h 12,4,6
K_i 4,4,6
K_V32 x6,x0,x2
K_h 13,5,7
K_i 5,5,7
K_V32 x7,x1,x3
smulh x28,x12,x26
K_n 0,28,19,12
smulh x28,x13,x26
K_n 1,28,19,13
K_M4Q
K_M4E .Lss_fm4i,.Lss_fm4
//@end
//@seg ntt_pwise_mont_ls64
.Lss_pw:
K_V12
K_g x8,x21
K_q 21,21,64
K_PW x0,x8
K_PW x1,x9
K_PW x2,x10
K_PW x3,x11
K_PW x4,x12
K_PW x5,x13
K_PW x6,x14
K_PW x7,x15
K_V0 x0,x20,#64
subs x23,x23,#8
b.ne .Lss_pw
ret
//@end
//@seg ntt_ss_r2_dit
.Lss_r2d:
K_V15
K_SQ x2,x16,x17
K_i 0,0,2
add x2,x0,x2,lsl #1
K_SQ x3,x16,x17
K_i 1,1,3
add x3,x1,x3,lsl #1
K_V33
b.ne .Lss_r2d
ret
//@end
//@seg ntt_ss_r2_dif
.Lss_r2f:
K_V15
K_B2 x0,x2,x1,x3
K_SL x2,x26
K_SL x3,x26
K_SQ x0,x16,x17
K_SQ x1,x16,x17
K_V33
b.ne .Lss_r2f
ret
//@end
//@seg ntt_ss_r3_dit
.Lss_r3d:
K_V15
ldp x4,x5,[x22]
K_r 17,12
K_SL x0,x17
K_SL x1,x17
K_R3Q
K_R3K
K_V32 x4,x6,x2
K_V32 x5,x7,x3
K_V23
b.ne .Lss_r3d
ret
//@end
//@seg ntt_ss_r3_dif
.Lss_r3f:
K_V15
ldp x4,x5,[x22]
K_R3K
K_r 17,12
K_SL x0,x17
K_SL x1,x17
K_V32 x4,x6,x2
K_V32 x5,x7,x3
K_R3Q
K_V23
b.ne .Lss_r3f
ret
//@end
//@seg ntt_crt3_garner
.Lss_c3:
ldr x0,[x20],#8
K_CN x0,x27
ldr x1,[x21],#8
K_CN x1,x28
ldr x2,[x22],#8
K_c x4,x26,0
K_CN x2,x4
K_i 5,1,0
K_GNR #8,x5,x5,x28
K_CN x5,x28
mul x9,x5,x27
umulh x10,x5,x27
K_j 9,9,0
adc x10,x10,xzr
K_GNR #24,x11,x5,x4
K_h 11,11,0
K_i 11,2,11
K_GNR #40,x11,x11,x4
K_CN x11,x4
K_a x12,x13,x26,56
mul x14,x11,x12
umulh x15,x11,x12
mul x16,x11,x13
umulh x17,x11,x13
K_j 15,15,16
adc x17,x17,xzr
K_j 9,9,14
adcs x10,x10,x15
adc x17,x17,xzr
K_j 9,9,24
adcs x24,x10,x25
adc x25,x17,xzr
str x9,[x19],#8
subs x23,x23,#1
b.ne .Lss_c3
ret
//@end
//@seg ntt_4step_tw_tpose8x8_ls64
K_g x8,x24
.Lss_4tw:
K_V12
K_h 20,20,23
K_M8A
K_ST8
K_g x0,x25
K_M8B
K_V6 x21,#8,x27,#1
b.ne .Lss_4tw
st64b x8,[x24]
ret
//@end
//@seg ntt_4step_tw_stream8x8_ls64
K_g x8,x24
.Lss_4ts:
K_g x0,x21
K_q 21,21,64
K_M8A
K_V0 x0,x23,x26
K_g x0,x25
K_M8B
subs x27,x27,#1
b.ne .Lss_4ts
st64b x8,[x24]
ret
//@end
//@seg ntt_4step_tpose8x8_ls64
.Lss_4tp:
K_V12
K_h 20,20,22
K_ST8
K_V6 x21,#8,x27,#1
b.ne .Lss_4tp
ret
//@end
//@seg ntt_4step_tile_stream_ls64
.Lss_4st:
K_g x0,x21
K_q 21,21,64
K_V0 x0,x23,x26
subs x27,x27,#1
b.ne .Lss_4st
ret
//@end
//@seg gen_run1_2v_z6
K_G2L .Lg2vp,adds,adcs,adc
//@end
//@seg gen_run1_2v_neg_z6
K_G2L .Lg2vn,subs,sbcs,sbc
//@end
