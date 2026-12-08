.arch armv8.7-a+ls64
.text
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
ldr x12,[x30,#176]
mneg x7,x12,x0
K_BT 11,10,2368,3862,20,3860
K_TOP 10,2368,208,.Ltop_11,3860,20
K_BH 10,208
ldr x12,[sp,#216]
ldp x13,x14,[x30,#176]
mneg x7,x13,x0
msub x7,x14,x12,x7
K_BT 10,9,2112,3860,18,3858
K_TOP 9,2112,200,.Ltop_10,3858,18
K_BH 9,200
ldp x12,x13,[sp,#208]
ldp x14,x15,[x30,#176]
mneg x7,x14,x0
msub x7,x15,x12,x7
ldr x14,[x30,#192]
msub x7,x14,x13,x7
K_BT 9,8,1856,3858,16,3856
K_TOP 8,1856,192,.Ltop_9,3856,16
K_BH 8,192
ldp x12,x13,[sp,#200]
ldr x14,[sp,#216]
ldp x15,x19,[x30,#176]
mneg x7,x15,x0
msub x7,x19,x12,x7
ldp x15,x19,[x30,#192]
msub x7,x15,x13,x7
msub x7,x19,x14,x7
K_BT 8,7,1600,3856,14,3854
K_TOP 7,1600,184,.Ltop_8,3854,14
K_BH 7,184
ldp x12,x13,[sp,#192]
ldp x14,x15,[sp,#208]
ldp x19,x20,[x30,#176]
mneg x7,x19,x0
msub x7,x20,x12,x7
ldp x19,x20,[x30,#192]
msub x7,x19,x13,x7
msub x7,x20,x14,x7
ldr x19,[x30,#208]
msub x7,x19,x15,x7
K_BT 7,6,1344,3854,12,3852
K_TOP 6,1344,176,.Ltop_7,3852,12
K_BH 6,176
ldp x12,x13,[sp,#184]
ldp x14,x15,[sp,#200]
ldr x19,[sp,#216]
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
K_TOP 5,1088,168,.Ltop_6,3850,10
K_BH 5,168
ldp x12,x13,[sp,#176]
ldp x14,x15,[sp,#192]
ldp x19,x20,[sp,#208]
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
K_TOP 4,832,160,.Ltop_5,3848,8
K_BH 4,160
ldp x12,x13,[x30,#80]
ldp x20,x21,[x30,#128]
madd x12,x0,x20,x12
madd x13,x0,x21,x13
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
stp x1,x2,[x30,#-256]
add x30,sp,#512
ldr x13,[sp,#136]
ldrb w9,[x13,w0,sxtw]
ldrh w12,[sp,#3848]
add x13,sp,#6,lsl #12
add x13,x13,x9,lsl #11
ldrh w12,[x13,x12,lsl #1]
strh w12,[sp,#3846]
ldp x20,x21,[sp,#160]
ldp x22,x23,[sp,#176]
ldp x24,x25,[sp,#192]
ldp x3,x5,[sp,#208]
add x19,x30,#512
ld64b x8,[x19]
mneg x7,x8,x20
msub x7,x9,x21,x7
msub x7,x10,x22,x7
msub x7,x11,x23,x7
msub x7,x12,x24,x7
msub x7,x13,x25,x7
msub x7,x14,x3,x7
msub x7,x15,x5,x7
stp x6,x7,[x30,#16]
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
stp x7,x4,[x30,#96]
b .Lent_3
//@end
K_TOP 3,512,152,.Ltop_4,3846,6
//@seg body_3
seg_body_3:
.Lent_3:
ldr x3,[sp,#128]
tbnz x3,#3,.Lexact_3
str x0,[sp,#152]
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
msub x2,x8,x0,x7
ldp x7,x4,[x30,#96]
msub x7,x10,x0,x7
msub x4,x11,x0,x4
stp x6,x7,[sp,#336]
str x4,[sp,#376]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[sp,#384]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#112]
add x0,x2,x9
sub x0,x0,x11
asr x0,x0,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x0,x1
b.gt .Ltop_3
stp x1,x2,[sp,#304]
ldr x11,[sp,#136]
ldrb w9,[x11,w0,sxtw]
ldrh w10,[sp,#3846]
add x11,sp,#4,lsl #12
add x11,x11,x9,lsl #11
ldrh w10,[x11,x10,lsl #1]
strh w10,[sp,#3844]
ldp x11,x12,[sp,#0]
mov x1,#8
ldr x10,[sp,#408]
b .Lent_2
//@end
//@seg top_2
seg_top_2:
.Ltop_2:
ldr x0,[sp,#144]
ldp x14,x2,[sp,#304]
add x0,x0,#1
cmp x0,x14
b.gt .Ltop_3
ldrh w9,[sp,#3844]
add x7,sp,#4,lsl #12
ldrh w9,[x7,x9,lsl #1]
strh w9,[sp,#3844]
//@end
//@seg body_2
seg_body_2:
.Lent_2:
str x0,[sp,#144]
subs x3,x2,x0,lsl #32
cneg x3,x3,mi
ldp x4,x5,[sp,#320]
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
ldp x6,x7,[sp,#336]
subs x6,x6,x3
b.lo .Ltop_2
ldp x8,x9,[sp,#352]
msub x2,x8,x0,x7
ldp x8,x21,[sp,#368]
msub x21,x8,x0,x21
umulh x7,x6,x9
ldr x5,[x16,x7,lsl #3]
ldp x8,x9,[sp,#272]
add x14,x2,x9
sub x14,x14,x5
asr x14,x14,#32
add x3,x2,x8
add x3,x3,x5
asr x3,x3,#32
cmp x14,x3
b.gt .Ltop_2
ldp x8,x9,[sp,#64]
sub x23,x3,x14
madd x7,x23,x8,x9
add x19,x6,x7,lsr #32
subs x3,x2,x14,lsl #32
cneg x4,x3,mi
lsr x4,x4,#13
mul x4,x4,x4
ldp x8,x9,[sp,#224]
umulh x4,x4,x8
sub x19,x19,x4
ldp x8,x30,[sp,#240]
sub x5,x8,x3,lsl #1
mul x7,x5,x9
smulh x8,x5,x9
extr x20,x8,x7,#32
msub x7,x29,x14,x21
ldp x8,x9,[sp,#256]
add x21,x7,x8
add x22,x7,x9
ldp x24,x25,[sp,#384]
ldp x3,x4,[sp,#432]
madd x24,x0,x3,x24
madd x25,x0,x4,x25
ldp x4,x13,[sp,#16]
madd x24,x14,x4,x24
madd x25,x14,x13,x25
ldr x8,[sp,#136]
ldrb w9,[x8,w14,sxtw]
ldrh w3,[sp,#3844]
add x8,sp,#2,lsl #12
add x8,x8,x9,lsl #11
ldrh w14,[x8,x3,lsl #1]
str w14,[sp,#48]
//@end
//@seg k0_body
seg_k0_body:
.Lk0_top:
ldp x10,x15,[sp,#32]
ldr w14,[sp,#48]
ldrh w14,[x15,x14,lsl #1]
str w14,[sp,#48]
ldr x13,[sp,#24]
tbnz x19,#63,.L5
umulh x8,x19,x30
ldr x8,[x16,x8,lsl #3]
sub x6,x21,x8
asr x6,x6,#32
add x7,x22,x8
asr x7,x7,#32
subs x0,x7,x6
b.lt .L5
madd x2,x6,x26,x24
madd x5,x6,x27,x25
sub x19,x19,x20
add x20,x20,x28
sub x21,x21,x29
sub x22,x22,x29
add x24,x24,x4
add x25,x25,x13
subs x23,x23,#1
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
str x30,[sp,#488]
sbfx x6,x6,#0,#23
stp x10,x14,[sp,#496]
.Lchunk_loop:
add x7,x2,x26,lsl #7
add x8,x5,x27,lsl #7
stp x7,x8,[sp,#448]
sub x7,x0,#128
add x8,x6,#128
stp x7,x8,[sp,#464]
bfi w6,w14,#23,#3
ldr x8,[x10,w6,sxtw #3]
ldr x9,[x8,#6248]
blr x9
ldp x10,x14,[sp,#496]
ldp x2,x5,[sp,#448]
ldp x0,x6,[sp,#464]
cmp x0,#127
b.hi .Lchunk_loop
ldr x30,[sp,#488]
cmp x23,#0
b wheel_disp4
//@end
//@seg k0_skip
seg_k0_skip:
.L5:
sub x19,x19,x20
add x20,x20,x28
sub x21,x21,x29
sub x22,x22,x29
add x24,x24,x4
add x25,x25,x13
subs x23,x23,#1
b.pl .Lk0_top
b .Ltop_2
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
madd x11,x10,x21,x11
sbfx x10,x8,#32,#16
madd x11,x10,x22,x11
asr  x10,x8,#48
madd x11,x10,x23,x11
sxth x10,w9
madd x11,x10,x24,x11
sbfx x10,x9,#16,#16
madd x11,x10,x25,x11
add  x11,x11,x26
umulh x12,x11,x27
msub x11,x12,x5,x11
subs x12,x11,x5
csel x11,x12,x11,hs
.LZ:
ldr  x13,[x2],#8
str  x11,[x3,x13,lsl #3]
add  x11,x11,x4
subs x12,x11,x5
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
add x2,x2,x26
add x5,x5,x27
//@end
//@seg emit9_step1
emit9_step1:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
tbnz x0,#15,.Lfl_s1
.Lcont_s1:
add x2,x2,x26
add x5,x5,x27
//@end
//@seg emit9_step2
emit9_step2:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
tbnz x0,#15,.Lfl_s2
.Lcont_s2:
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
//@end
//@seg emit9_step3
emit9_step3:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
tbnz x0,#15,.Lfl_s3
.Lcont_s3:
add x2,x2,x16
add x5,x5,x17
//@end
//@seg emit9_last
emit9_last:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
tbnz x0,#15,.Lfl_last
//@end
.Lcont_last:
b.pl .Lk0_top
b .Ltop_2
//@seg wheel_skip2_stub
wheel_skip2_stub:
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
//@end
//@seg emit8_step1
emit8_step1:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
add x2,x2,x26
add x5,x5,x27
//@end
//@seg emit8_step2
emit8_step2:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
add x2,x2,x26,lsl #1
add x5,x5,x27,lsl #1
//@end
//@seg emit8_step3
emit8_step3:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
add x2,x2,x16
add x5,x5,x17
//@end
//@seg emit8_last
emit8_last:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
//@end
b.pl .Lk0_top
b .Ltop_2
//@seg emit8_epoch_flush
emit8_epoch_flush:
mov x29,x30
.Lw:
ldur x22,[x23,#-64]
ldr x20,[x22]
subs x11,x20,x23
b.eq .Lm
str x23,[x22]
ldur x14,[x23,#-40]
bl e8_rpc_send
.Lm:
add x23,x23,x24
cmp x23,x25
b.lo .Lw
mov x30,x29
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
bl e8_rpc_send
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
mov x29,x30
cmp x22,x25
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
cmp x22,x25
b.lo .L4
b .L2
.LI:
stp x28,x30,[sp,#-32]!
stp x19,x17,[sp,#16]
K_EG x20,.L05,.L0c
ldr x20,[sp,#0]
K_EG x20,.L06,.L0d
ldr x20,[sp,#8]
K_EG x20,.L07,.L0e
K_EG x17,.L08,.L01
ldr x19,[sp,#16]
add sp,sp,#32
cmp x22,x25
b.lo .L4
.L2:
cmp x23,x19
b.hs .Lx
K_EP .Ln
stp x19,x15,[sp,#-16]!
bl e8_rpc_send
ldp x19,x15,[sp],#16
.Ln:
add x23,x23,x24
b .L2
.LO:
mov x16,x30
K_EU .L0f
K_EU .L0g
K_EU .L0h
K_EU .L0i
K_EU .L0j
K_EU .L0k
K_EU .L0l
K_EU .L0m
mov x30,x16
ret
.Lx:
mov x30,x29
ret
//@end
//@seg emit8_rpc_send
e8_rpc_send:
stp x11,x21,[x23,#-56]
mov x12,#1
dmb ish
stur x12,[x23,#-32]
.Le8_ack:
ldur x12,[x23,#-32]
cbnz x12,.Le8_ack
dmb ish
ret
//@end
//@seg emit8_apply
e8_rpc_recv:
dmb ish
ldp x11,x21,[x23,#-56]
adr x26,e8_apply_end
adr x27,e8_sync_ret
e8_sync_apply:
mov x19,x23
add x20,x19,x11
lsr x10,x11,#6
add x12,x19,x10,lsl #6
and x11,x10,#255
sub x13,x26,x11,lsl #5
sub x13,x13,x11,lsl #3
br x13
e8_apply:
.rept 256
ld64b x0,[x19]
add x19,x19,#64
staddb w21,[x0]
staddb w21,[x1]
staddb w21,[x2]
staddb w21,[x3]
staddb w21,[x4]
staddb w21,[x5]
staddb w21,[x6]
staddb w21,[x7]
.endr
e8_apply_end:
cmp x19,x12
b.lo e8_apply
sub x14,x20,x19
sub x13,x27,x14
br x13
.rept 7
ldr x0,[x19],#8
staddb w21,[x0]
.endr
e8_sync_ret:
dmb ish
stur xzr,[x23,#-32]
ret
//@end
//@seg emit_fl_s1
.Lfl_s1:
adr x9,.Lcont_s1
b emit_direct_flush
//@end
.Lfl_s2:
adr x9,.Lcont_s2
b emit_direct_flush
.Lfl_s3:
adr x9,.Lcont_s3
b emit_direct_flush
.Lfl_last:
adr x9,.Lcont_last
b emit_direct_flush
.Lmask0:
.Lchunk128_m0:
.Lchunk128_s0:
.Lchain_entry:
b.pl .Lk0_top
b .Ltop_2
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
add x3,x3,#8
mov x7,#4089
ldr x8,[sp,#480]
stp x7,x8,[x3]
stp x29,x30,[sp,#-16]!
bl lat_sync_apply
ldp x29,x30,[sp],#16
add x0,x3,#56
str x0,[x2]
br x9
.Ledf_dummy:
add x0,x3,#64
str x0,[x2]
br x9
//@end
//@seg lat_sync_apply
.global lat_sync_apply
lat_sync_apply:
stp x12,x14,[sp,#-16]!
ldr x14,[x3,#16]
mov x12,#1
dmb ish
str x12,[x3,#24]
.Llat_ack:
ldr x12,[x3,#24]
cbnz x12,.Llat_ack
dmb ish
ldp x12,x14,[sp],#16
ret
//@end
//@seg lat_rpc_recv
lat_rpc_recv:
dmb ish
mov x29,x30
bl apply_page
mov x30,x29
dmb ish
str xzr,[x28,#24]
ret
//@end
//@seg lat_apply_page
apply_page:
ldp x11,x21,[x28]
add x19,x28,#56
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
ld64b x0,[x19]
add x19,x19,#64
staddb w21,[x0]
staddb w21,[x1]
staddb w21,[x2]
staddb w21,[x3]
staddb w21,[x4]
staddb w21,[x5]
staddb w21,[x6]
staddb w21,[x7]
.endr
apply_end:
cmp x19,x12
b.lo apply
cmp x19,x20
b.hs .Lla_ret
.Latail:
ldr x0,[x19],#8
staddb w21,[x0]
cmp x19,x20
b.lo .Latail
.Lla_ret:
mov x4,x19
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
ld64b x0,[x15]
add x15,x15,#64
st64b x0,[x25]
add x25,x25,#64
.endr
copy_end:
cmp x15,x16
b.lo x16_bfi_copy
tbz x11,#2,.Lcp_s2
ldp x0,x1,[x15],#16
stp x0,x1,[x8,#-16]!
ldp x0,x1,[x15],#16
stp x0,x1,[x8,#-16]!
.Lcp_s2:
tbz x11,#1,.Lcp_s1
ldp x0,x1,[x15],#16
stp x0,x1,[x8,#-16]!
.Lcp_s1:
tbz x11,#0,copy_ret
ldr x0,[x15],#8
str x0,[x8,#-8]!
copy_ret:
ret
//@end
//@seg x16_nobfi_pos_pre
seg_x16_nobfi_pos_pre:
sub x15,x23,x22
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
ld64b x0,[x22]
add x22,x22,#64
add x0,x10,x0
staddb w19,[x0]
add x1,x10,x1
staddb w19,[x1]
add x2,x10,x2
staddb w19,[x2]
add x3,x10,x3
staddb w19,[x3]
add x4,x10,x4
staddb w19,[x4]
add x5,x10,x5
staddb w19,[x5]
add x6,x10,x6
staddb w19,[x6]
add x7,x10,x7
staddb w19,[x7]
.endr
.Le:
cmp x22,x23
b.lo .Lr
//@end
//@seg x16_nobfi_pos_tail
.L00:
sub x14,x25,x24
tbz x14,#5,4f
ldp x0,x1,[x24],#16
add x0,x10,x0
staddb w19,[x0]
add x1,x10,x1
staddb w19,[x1]
ldp x0,x1,[x24],#16
add x0,x10,x0
staddb w19,[x0]
add x1,x10,x1
staddb w19,[x1]
4:
tbz x14,#4,5f
ldp x0,x1,[x24],#16
add x0,x10,x0
staddb w19,[x0]
add x1,x10,x1
staddb w19,[x1]
5:
tbz x14,#3,6f
ldr x0,[x24],#8
add x0,x10,x0
staddb w19,[x0]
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
cmp x22,x21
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
tbz x5,#0,6f
ldr x0,[x22],#8
cmp x25,x0
b.lo 6f
add x2,x10,x0
staddb w19,[x2]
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
cmp x22,x21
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
tbz x5,#0,6f
ldr x0,[x22],#8
cmp x25,x0
b.hi 6f
add x2,x10,x0
staddb w19,[x2]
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
cmp x22,x21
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
tbz x5,#0,6f
ldr x0,[x22],#8
lsr x6,x0,x24
sub w6,w6,w25
cmp w6,w26
b.hi 6f
add x2,x10,x0
staddb w19,[x2]
6:
ret
//@end
//@seg init8_u8
init8_u8:
.rept 64
st64b x0,[x20]
add x20,x20,#64
.endr
cmp x20,x28
b.lo init8_u8
ret
//@end
//@seg scan8_u8
scan8_u8:
ld64b x0,[x20]
add x20,x20,#64
.rept 63
ld64b x8,[x20]
add x20,x20,#64
orr x0,x0,x8
orr x1,x1,x9
orr x2,x2,x10
orr x3,x3,x11
orr x4,x4,x12
orr x5,x5,x13
orr x6,x6,x14
orr x7,x7,x15
.endr
orr x0,x0,x1
orr x2,x2,x3
orr x4,x4,x5
orr x6,x6,x7
orr x0,x0,x2
orr x4,x4,x6
orr x0,x0,x4
tst x0,x19
b.ne .Lu
cmp x20,x28
b.lo scan8_u8
ret
.Lu:
ret
//@end
//@seg init1_u8
init1_u8:
.rept 8
st64b x0,[x20]
add x20,x20,#64
.endr
cmp x20,x28
b.lo init1_u8
ret
//@end
//@seg scan1_u8
scan1_u8:
ld64b x0,[x20]
add x20,x20,#64
.rept 7
ld64b x8,[x20]
add x20,x20,#64
orr x0,x0,x8
orr x1,x1,x9
orr x2,x2,x10
orr x3,x3,x11
orr x4,x4,x12
orr x5,x5,x13
orr x6,x6,x14
orr x7,x7,x15
.endr
orr x0,x0,x1
orr x2,x2,x3
orr x4,x4,x5
orr x6,x6,x7
orr x0,x0,x2
orr x4,x4,x6
orr x0,x0,x4
tst x0,x19
b.ne .Lt
cmp x20,x28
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
madd x15,x14,x13,x15
ldp x12,x13,[x2,#16]
sbfx x14,x10,#32,#16
madd x15,x14,x12,x15
sbfx x14,x10,#48,#16
madd x15,x14,x13,x15
ldp x12,x13,[x2,#32]
sbfx x14,x11,#0,#16
madd x15,x14,x12,x15
sbfx x14,x11,#16,#16
madd x15,x14,x13,x15
add x15,x15,x7
udiv x16,x15,x5
msub x15,x16,x5,x15
ldr x12,[x2]
subs x16,x15,x12
add x17,x16,x5
csel x15,x16,x17,hs
lsl x21,x15,x6
lsl x22,x12,x6
stp x21,x22,[x20]
ret
//@end
//@seg b1_row
b1_row:
ldp x21,x22,[x20]
ldp x23,x24,[x20,#16]
add x21,x21,x22
subs x11,x21,x23
csel x21,x11,x21,hs
str x21,[x20],#32
add x12,x24,x21
ldr x15,[x12,x13]
ldr x16,[x12,x14]
subs x17,x16,x15
b.eq b1_next
adr x28,b1_next
b b1_sync_apply
b1_next:
cmp x20,x27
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
ld64b x0,[x15]
add x15,x15,#64
staddb w29,[x0]
staddb w29,[x1]
staddb w29,[x2]
staddb w29,[x3]
staddb w29,[x4]
staddb w29,[x5]
staddb w29,[x6]
staddb w29,[x7]
.endr
b1_apply_end:
cmp x15,x12
b.lo b1_apply
sub x10,x16,x15
adr x9,b1_sync_ret
sub x9,x9,x10
br x9
.rept 7
ldr x0,[x15],#8
staddb w29,[x0]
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
ld64b x20,[x11]
add x20,x20,x21
subs x12,x20,x22
csel x20,x12,x20,hs
add x12,x23,x20
ldp x15,x16,[x12]
subs x17,x16,x15
b.ne b1c_sync_enter
b1c_r1:
add x24,x24,x25
subs x12,x24,x26
csel x24,x12,x24,hs
st64b x20,[x11]
add x11,x11,#32
add x12,x27,x24
ldp x15,x16,[x12]
subs x17,x16,x15
b.ne b1c_sync_enter
add x11,x11,#32
cmp x11,x10
b.lo b1c_row
ret
b1c_sync_enter:
and x12,x16,#0xffffffffffffffc0
ubfx x19,x17,#6,#8
ldr x13,[x8,x19,lsl #3]
br x13
//@end
//@seg b1c_apply
b1c_apply:
.rept 256
ld64b x0,[x15]
add x15,x15,#64
staddb w29,[x0]
staddb w29,[x1]
staddb w29,[x2]
staddb w29,[x3]
staddb w29,[x4]
staddb w29,[x5]
staddb w29,[x6]
staddb w29,[x7]
.endr
b1c_apply_end:
cmp x15,x12
b.lo b1c_apply
sub x14,x16,x15
ldr x13,[x9,x14]
br x13
b1c_t0:
K_BR
b1c_t1:
ldr x0,[x15]
staddb w29,[x0]
K_BR
b1c_t2:
ldp x0,x1,[x15]
K_S2 x0,x1
K_BR
b1c_t3:
ldp x0,x1,[x15]
ldr x2,[x15,#16]
K_S2 x0,x1
staddb w29,[x2]
K_BR
b1c_t4:
K_L4
K_S4
K_BR
b1c_t5:
K_L4
ldr x4,[x15,#32]
K_S4
staddb w29,[x4]
K_BR
b1c_t6:
K_L4
ldp x4,x5,[x15,#32]
K_S4
K_S2 x4,x5
K_BR
b1c_t7:
K_L4
ldp x4,x5,[x15,#32]
ldr x6,[x15,#48]
K_S4
K_S2 x4,x5
staddb w29,[x6]
K_BR
//@end
//@seg delta_b1_copy
delta_b1_copy:
.rept 4
ld64b x0,[x15]
add x15,x15,#64
st64b x0,[x25]
add x25,x25,#64
.endr
delta_b1_copy_end:
cmp x15,x16
b.lo delta_b1_copy
ret
//@end
//@seg delta_b1_copy_tail
delta_b1_copy_tail:
sub x14,x9,x15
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
ld64b x0,[x19]
add x19,x19,#64
add x22,x22,w0,uxtw
staddb w21,[x22]
add x22,x22,x0,lsr #32
staddb w21,[x22]
add x22,x22,w1,uxtw
staddb w21,[x22]
add x22,x22,x1,lsr #32
staddb w21,[x22]
add x22,x22,w2,uxtw
staddb w21,[x22]
add x22,x22,x2,lsr #32
staddb w21,[x22]
add x22,x22,w3,uxtw
staddb w21,[x22]
add x22,x22,x3,lsr #32
staddb w21,[x22]
add x22,x22,w4,uxtw
staddb w21,[x22]
add x22,x22,x4,lsr #32
staddb w21,[x22]
add x22,x22,w5,uxtw
staddb w21,[x22]
add x22,x22,x5,lsr #32
staddb w21,[x22]
add x22,x22,w6,uxtw
staddb w21,[x22]
add x22,x22,x6,lsr #32
staddb w21,[x22]
add x22,x22,w7,uxtw
staddb w21,[x22]
add x22,x22,x7,lsr #32
staddb w21,[x22]
.endr
delta_b1_apply_end:
cmp x19,x20
b.lo delta_b1_apply
ret
//@end
//@seg delta_b1_apply_tail
delta_b1_apply_tail:
cmp x19,x9
b.hs .Lv
.Ll:
ldr w0,[x19],#4
add x22,x22,w0,uxtw
staddb w21,[x22]
cmp x19,x9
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
ldp x5,x6,[x0,#16]
ldp x7,x8,[x1]
ldp x9,x10,[x1,#16]
K_MU x11,x12,x3,x7
mov x13,#0
str x11,[x2]
mov x11,x12
mov x12,#0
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
str x11,[x2,#40]
mov x11,x12
mov x12,x13
K_MU x14,x15,x6,x10
adds x11,x11,x14
adc x12,x12,x15
stp x11,x12,[x2,#48]
ret
//@end
//@seg srt_odd_norm8_find
srt_odd_norm8_find:
ldr x3,[x0,x2,lsl #3]
cbnz x3,srt_odd_norm8_mid
add x2,x2,#1
cmp x2,#8
b.lo srt_odd_norm8_find
//@end
//@seg srt_odd_norm8_mid
srt_odd_norm8_mid:
rbit x4,x3
clz x4,x4
mov x5,#64
sub x5,x5,x4
mov x6,#0
//@end
//@seg srt_odd_norm8_shift
srt_odd_norm8_shift:
add x7,x6,x2
cmp x7,#8
b.hs srt_odd_zero_limb
ldr x8,[x0,x7,lsl #3]
lsr x8,x8,x4
add x9,x7,#1
cmp x9,#8
b.hs srt_odd_no_hi
ldr x10,[x0,x9,lsl #3]
lsl x10,x10,x5
tst x4,x4
csel x10,x10,xzr,ne
orr x8,x8,x10
srt_odd_no_hi:
b srt_odd_store
srt_odd_zero_limb:
mov x8,#0
srt_odd_store:
str x8,[x1,x6,lsl #3]
add x6,x6,#1
cmp x6,#8
b.lo srt_odd_norm8_shift
//@end
.macro K_I6
mul x2,x0,x1
sub x2,x3,x2
mul x1,x1,x2
.endm
//@seg inv64_odd
inv64_odd:
mov x1,#1
mov x3,#2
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
ldp x21,x22,[x1,#16]
ldp x23,x24,[x1,#32]
ldp x25,x26,[x1,#48]
mov x8,#0
mov x9,#0
mov x10,#0
mov x11,#0
mov x12,#0
mov x13,#0
mov x14,#0
mov x15,#0
mov x16,#0
mov x5,#0
//@end
//@seg cios8_outer_pre
cios8_outer_pre:
ldr x6,[x0,x5,lsl #3]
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
adds x8,x9,x29
adcs x9,x10,x30
K_8R umulh,16,x10,x11,x11,x12
K_8R umulh,32,x12,x13,x13,x14
K_8R umulh,48,x14,x15,x15,x16
adc x16,x7,xzr
//@end
//@seg cios8_outer_post
cios8_outer_post:
add x5,x5,#1
cmp x5,#8
b.lo cios8_outer_pre
//@end
//@seg cios8_csub_init
cios8_csub_init:
ldp x27,x28,[x2]
subs x19,x8,x27
sbcs x20,x9,x28
ldp x27,x28,[x2,#16]
sbcs x21,x10,x27
sbcs x22,x11,x28
//@end
//@seg cios8_csub_loop
cios8_csub_loop:
ldp x27,x28,[x2,#32]
sbcs x23,x12,x27
sbcs x24,x13,x28
ldp x27,x28,[x2,#48]
sbcs x25,x14,x27
sbcs x26,x15,x28
//@end
//@seg cios8_csel_init
cios8_csel_init:
sbcs xzr,x16,xzr
csel x8,x19,x8,hs
csel x9,x20,x9,hs
csel x10,x21,x10,hs
csel x11,x22,x11,hs
//@end
//@seg cios8_csel_loop
cios8_csel_loop:
csel x12,x23,x12,hs
csel x13,x24,x13,hs
csel x14,x25,x14,hs
csel x15,x26,x15,hs
stp x8,x9,[x17]
stp x10,x11,[x17,#16]
stp x12,x13,[x17,#32]
stp x14,x15,[x17,#48]
//@end
//@seg bingcd8_io
bingcd8_io:
ldp x0,x1,[x25]
ldp x2,x3,[x25,#16]
ldp x4,x5,[x25,#32]
ldp x6,x7,[x25,#48]
ldp x8,x9,[x26]
ldp x10,x11,[x26,#16]
ldp x12,x13,[x26,#32]
ldp x14,x15,[x26,#48]
stp x0,x1,[x27]
stp x2,x3,[x27,#16]
stp x4,x5,[x27,#32]
stp x6,x7,[x27,#48]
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
subs x16,x8,x0
sbcs x17,x9,x1
sbcs x19,x10,x2
sbcs x20,x11,x3
sbcs x21,x12,x4
sbcs x22,x13,x5
sbcs x23,x14,x6
sbcs x24,x15,x7
b.hs bingcd8_shr_d
//@end
//@seg bingcd8_swap
bingcd8_swap:
subs x16,x0,x8
sbcs x17,x1,x9
sbcs x19,x2,x10
sbcs x20,x3,x11
sbcs x21,x4,x12
sbcs x22,x5,x13
sbcs x23,x6,x14
sbcs x24,x7,x15
mov x0,x8
mov x1,x9
mov x2,x10
mov x3,x11
mov x4,x12
mov x5,x13
mov x6,x14
mov x7,x15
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
ldr x10,[x21,x8,lsl #3]
mul x9,x10,x1
str x9,[x23,x8,lsl #3]
mov x11,#0
mov x12,#0
mov x10,#0
mov x14,#8
sub x14,x14,x8
//@end
//@seg hensel_div8_inner
hensel_div8_inner:
ldr x13,[x22,x10,lsl #3]
add x15,x8,x10
ldr x16,[x21,x15,lsl #3]
K_MU x17,x7,x9,x13
adds x17,x17,x11
adc x11,x7,xzr
subs x16,x16,x17
cset x7,lo
subs x16,x16,x12
cset x17,lo
orr x12,x7,x17
str x16,[x21,x15,lsl #3]
add x10,x10,#1
cmp x10,x14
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
str x5,[x0],#8
str x6,[x1],#8
str x7,[x2],#8
str x8,[x3],#8
cmp x0,x24
b.lo .LA
//@end
ret
//@seg r4_4clamp_hoist_tw_x2
seg_r4_4clamp_hoist_tw_x2:
.Lz:
K_RC
cmp x0,x24
b.lo .Lz
//@end
ret
//@seg r4_4clamp_hoist_tw_x4
seg_r4_4clamp_hoist_tw_x4:
.Li:
.rept 2
K_RC
.endr
cmp x0,x24
b.lo .Li
//@end
ret
//@seg r4_4clamp_hoist_tw_x8
seg_r4_4clamp_hoist_tw_x8:
.Lj:
.rept 4
K_RC
.endr
cmp x0,x24
b.lo .Lj
//@end
ret
//@seg r4_4clamp_hoist_tw_x16
seg_r4_4clamp_hoist_tw_x16:
.Lf:
.rept 8
K_RC
.endr
cmp x0,x24
b.lo .Lf
//@end
ret
//@seg r4_noclamp_hoist_tw_x2
seg_r4_noclamp_hoist_tw_x2:
.LB:
K_RN
cmp x0,x24
b.lo .LB
//@end
ret
//@seg r4_noclamp_hoist_tw_x4
seg_r4_noclamp_hoist_tw_x4:
.LC:
.rept 2
K_RN
.endr
cmp x0,x24
b.lo .LC
//@end
ret
//@seg r4_noclamp_hoist_tw_x8
seg_r4_noclamp_hoist_tw_x8:
.LD:
.rept 4
K_RN
.endr
cmp x0,x24
b.lo .LD
//@end
ret
//@seg r4_noclamp_hoist_tw_x16
seg_r4_noclamp_hoist_tw_x16:
.Ls:
.rept 8
K_RN
.endr
cmp x0,x24
b.lo .Ls
//@end
ret
//@seg r4_s0_signed_x4
seg_r4_s0_signed_x4:
.LT:
ld64b x4,[x0]
add x1,x0,#64
ld64b x20,[x1]
K_RS x4,x5,x6,x7
K_RS x8,x9,x10,x11
K_RS x20,x21,x22,x23
K_RS x24,x25,x26,x27
st64b x4,[x0]
st64b x20,[x1]
add x0,x0,#128
cmp x0,x28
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
ld64b x4,[x0]
K_AS x20,x21,x4,x5
K_AS x22,x23,x6,x7
K_AS x24,x25,x8,x9
K_AS x26,x27,x10,x11
st64b x20,[x0]
add x0,x0,#64
cmp x0,x28
b.lo .LR
//@end
ret
//@seg r2_s0_inv_ls64
seg_r2_s0_inv_ls64:
.LS:
ld64b x4,[x0]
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
st64b x22,[x0]
add x0,x0,#64
cmp x0,x16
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
cmp x0,x24
b.lo .LY
//@end
ret
//@seg r4_s0_x2
seg_r4_s0_x2:
.LE:
.rept 2
K_40
.endr
cmp x0,x24
b.lo .LE
//@end
ret
//@seg r2_s0_x2
seg_r2_s0_x2:
.LX:
ldp x5,x6,[x0]
ldp x7,x8,[x0,#16]
add x9,x5,x6
add x10,x5,x20
sub x10,x10,x6
add x11,x7,x8
add x12,x7,x20
sub x12,x12,x8
stp x9,x10,[x0],#16
stp x11,x12,[x0],#16
cmp x0,x24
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
ldr x5,[x0]
ldr x6,[x1]
ldr x7,[x2]
ldp x8,x9,[x3],#16
ldp x10,x11,[x3],#16
K_SR x5
K_SS x6,x8,x9
K_SS x7,x10,x11
add x12,x6,x7
sub x13,x6,x7
smulh x15,x12,x22
mul x14,x12,x21
msub x14,x15,x19,x14
K_SS x13,x23,x25
add x14,x5,x14
add x5,x5,x12
add x6,x14,x13
sub x7,x14,x13
str x5,[x0],#8
str x6,[x1],#8
str x7,[x2],#8
cmp x0,x24
b.lo .Ly
//@end
ret
//@seg r5_shoup_signed
seg_r5_shoup_signed:
.LF:
ldr x6,[x0]
ldr x7,[x1]
ldr x8,[x2]
ldr x9,[x3]
ldr x10,[x4]
ldp x11,x12,[x5],#16
ldp x13,x14,[x5],#16
K_SR x6
K_SS x7,x11,x12
K_SS x8,x13,x14
ldp x11,x12,[x5],#16
ldp x13,x14,[x5],#16
K_SS x9,x11,x12
K_SS x10,x13,x14
add x11,x7,x10
add x12,x8,x9
sub x13,x7,x10
sub x14,x8,x9
add x16,x11,x12
sub x17,x11,x12
add x22,x13,x14
add x7,x6,x16
str x7,[x0],#8
K_L5S x16,0
K_L5S x17,16
add x16,x6,x16
add x27,x16,x17
sub x28,x16,x17
K_L5S x22,32
K_L5S x13,48
K_L5S x14,64
add x29,x22,x13
add x23,x22,x14
add x7,x27,x29
sub x10,x27,x29
add x8,x28,x23
sub x9,x28,x23
str x7,[x1],#8
str x8,[x2],#8
str x9,[x3],#8
str x10,[x4],#8
cmp x0,x24
b.lo .LF
//@end
ret
//@seg r3_shoup_bfly
seg_r3_shoup_bfly:
.LL:
ldr x5,[x0]
ldr x6,[x1]
ldr x7,[x2]
ldp x8,x9,[x3],#16
ldp x10,x11,[x3],#16
K_C2 x5
K_S5 x6,x8,x9
K_S5 x7,x10,x11
K_A2 x12,x6,x7
add x13,x6,x20
sub x13,x13,x7
umulh x15,x12,x22
mul x14,x12,x21
msub x14,x15,x19,x14
K_S5 x13,x23,x25
K_A2 x14,x5,x14
add x5,x5,x12
add x6,x14,x13
add x7,x14,x20
sub x7,x7,x13
str x5,[x0],#8
str x6,[x1],#8
str x7,[x2],#8
cmp x0,x24
b.lo .LL
//@end
ret
//@seg r5_shoup_bfly
seg_r5_shoup_bfly:
.LM:
ldr x6,[x0]
ldr x7,[x1]
ldr x8,[x2]
ldr x9,[x3]
ldr x10,[x4]
ldp x11,x12,[x5],#16
ldp x13,x14,[x5],#16
K_C2 x6
K_S5 x7,x11,x12
K_S5 x8,x13,x14
ldp x11,x12,[x5],#16
ldp x13,x14,[x5],#16
K_S5 x9,x11,x12
K_S5 x10,x13,x14
K_A2 x11,x7,x10
K_A2 x12,x8,x9
K_S2A x13,x7,x10
K_S2A x14,x8,x9
K_A2 x16,x11,x12
add x17,x11,x20
sub x17,x17,x12
add x22,x13,x14
add x7,x6,x16
str x7,[x0],#8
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
add x7,x27,x29
add x10,x27,x20
sub x10,x10,x29
add x8,x28,x23
add x9,x28,x20
sub x9,x9,x23
str x7,[x1],#8
str x8,[x2],#8
str x9,[x3],#8
str x10,[x4],#8
cmp x0,x24
b.lo .LM
//@end
ret
//@seg ntt_pwise_mont
seg_ntt_pwise_mont:
.LK:
ld64b x4,[x0]
ld64b x20,[x1]
add x0,x0,#64
add x1,x1,#64
K_SM x4,x20
K_SM x5,x21
K_SM x6,x22
K_SM x7,x23
K_SM x8,x24
K_SM x9,x25
K_SM x10,x26
K_SM x11,x27
st64b x4,[x2]
add x2,x2,#64
cmp x0,x3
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
cmp x0,x24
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
ldp x15,x16,[x14,#16]
K_SU x5,x15,x16,x20,x7
ldp x15,x16,[x14,#32]
K_SU x6,x15,x16,x21,x7
sub x5,x5,x4
K_SC x5,x22,x23,x20,x7,x8
sub x6,x6,x4
K_SU x6,x25,x26,x21,x7
sub x6,x6,x5
K_SC x6,x27,x28,x21,x7,x8
K_MU x9,x10,x5,x19
adds x9,x9,x4
adc x10,x10,xzr
K_MU x7,x8,x6,x29
adds x9,x9,x7
adcs x10,x10,x8
adc x11,xzr,xzr
K_MU x7,x8,x6,x30
adds x10,x10,x7
adc x11,x11,x8
adds x9,x9,x12
adcs x12,x10,x13
adc x13,x11,xzr
str x9,[x3],#8
cmp x0,x17
b.lo .L0D
//@end
ret
//@seg desc_zero16
seg_desc_zero16:
.LH:
.rept 16
st64b x2,[x0]
add x0,x0,#64
.endr
cmp x0,x1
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
cmp x0,x1
b.lo .LG
//@end
.LN:
ret
//@seg desc_sieve_hit8
seg_desc_sieve_hit8:
ld64b x8,[x5]
K_DH x8
K_DH x9
K_DH x10
K_DH x11
K_DH x12
K_DH x13
K_DH x14
K_DH x15
add x5,x5,#64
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
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
str x27,[sp,#64]
ldp x0,x1,[x5,#0]
ldp x2,x3,[x5,#16]
ldr x4,[x5,#32]
ldp x22,x23,[x9,#0]
ldp x24,x25,[x9,#16]
ldr x26,[x9,#32]
mov x15,#0
mov x16,#0
mov x17,#0
mov x27,#0
mov x19,#0
mov x20,#0
//@end
//@seg mont5_cios_round
K_5R
//@end
.rept 4
K_5R
.endr
//@seg mont5_cios_epilogue
subs x10,x15,x22
sbcs x11,x16,x23
sbcs x12,x17,x24
sbcs x13,x27,x25
sbcs x14,x19,x26
sbcs xzr,x20,xzr
csel x15,x10,x15,hs
csel x16,x11,x16,hs
csel x17,x12,x17,hs
csel x27,x13,x27,hs
csel x19,x14,x19,hs
stp x15,x16,[x8,#0]
stp x17,x27,[x8,#16]
str x19,[x8,#32]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldr x27,[sp,#64]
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
adds x8,x8,x9
adc x9,x10,xzr
K_2R xzr,xzr
K_MU x10,x11,x0,x3
K_MU x12,x13,x1,x3
adds x7,x7,x10
adcs x8,x8,x12
adcs x9,x9,xzr
adc x10,xzr,xzr
adds x8,x8,x11
adcs x9,x9,x13
adc x10,x10,xzr
K_2R x10,xzr
subs x10,x7,x4
sbcs x11,x8,x5
sbcs xzr,x9,xzr
csel x0,x10,x7,hs
csel x1,x11,x8,hs
ret
//@end
//@seg bingcd_gen_loop
seg_bingcd_gen:
.L0v:
mov x3,x1
mov x4,x2
mov x5,#0
.L0B:
ldr x6,[x3],#8
orr x5,x5,x6
sub x4,x4,#1
cbnz x4,.L0B
cbz x5,.L0q
ldr x6,[x1]
tbnz x6,#0,.L0n
sub x4,x2,#1
mov x7,#0
.L0A:
ldr x6,[x1,x4,lsl #3]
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
ldr x6,[x0,x4,lsl #3]
ldr x7,[x1,x4,lsl #3]
cmp x6,x7
b.ne .L0p
subs x4,x4,#1
b.pl .L0o
b .L0q
.L0p:
b.hs .L0u
mov x9,x0
mov x0,x1
mov x1,x9
.L0u:
mov x3,x0
mov x4,x1
mov x5,x2
subs xzr,xzr,xzr
.L0t:
ldr x6,[x3]
ldr x7,[x4],#8
sbcs x8,x6,x7
str x8,[x3],#8
sub x5,x5,#1
cbnz x5,.L0t
mov x9,x0
mov x0,x1
mov x1,x9
sub x4,x2,#1
mov x7,#0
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
mov x30,x3
add x19,x4,#2
.Lcg_z:
str xzr,[x30],#8
subs x19,x19,#1
b.ne .Lcg_z
mov x7,#0
//@end
//@seg cios_gen_outer
.Lcg_outer:
ldr x28,[x0,x7,lsl #3]
mov x29,x1
mov x30,x3
mov x19,x4
mov x17,#0
cmp x19,#8
b.lo .Lcg_mtail
//@end
//@seg cios_gen_mul_inner
.Lcg_mul8:
K_G8
st64b x20,[x30]
add x30,x30,#64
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
adds x9,x9,x17
str x9,[x30]
adc x16,xzr,xzr
str x16,[x30,#8]
ldr x9,[x3]
mul x28,x9,x5
mov x29,x2
mov x30,x3
mov x19,x4
mov x17,#0
cmp x19,#8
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
stp x21,x22,[x30,#0]
str x23,[x30,#16]
add x30,x30,#32
sub x19,x19,#4
.Lcg_r1pre:
sub x30,x30,#8
cbz x19,.Lcg_rdone
.Lcg_r1:
ldr x8,[x29],#8
ldr x9,[x30,#8]
K_G1 .Lcg_r1
b .Lcg_rdone
.Lcg_rtail0:
K_G4
stp x21,x22,[x30,#0]
str x23,[x30,#16]
add x30,x30,#24
sub x19,x19,#4
cbz x19,.Lcg_rdone
b .Lcg_r1
.Lcg_rdone:
//@end
//@seg cios_gen_outer_end
ldr x9,[x30,#8]
adds x9,x9,x17
str x9,[x30]
ldr x16,[x30,#16]
adc x16,x16,xzr
str x16,[x30,#8]
str xzr,[x30,#16]
add x7,x7,#1
cmp x7,x4
b.lo .Lcg_outer
//@end
//@seg cios_gen_epilogue
mov x29,x2
mov x30,x3
mov x15,x6
mov x19,x4
subs xzr,xzr,xzr
.Lcg_sub:
ldr x9,[x30],#8
ldr x8,[x29],#8
sbcs x16,x9,x8
str x16,[x15],#8
sub x19,x19,#1
cbnz x19,.Lcg_sub
ldr x9,[x30]
sbcs xzr,x9,xzr
b.hs .Lcg_done
mov x30,x3
mov x15,x6
mov x19,x4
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
mov x6,x1
mov x7,x2
mov x8,#0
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
mov x10,#0
K_MH x1,.L0a
ldr x9,[x4]
mov x10,#0
tbz x9,#0,.Lh
mov x6,x4
mov x7,x5
mov x8,x2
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
ldr x9,[x0,x7,lsl #3]
ldr x10,[x1,x7,lsl #3]
cmp x9,x10
b.ne .Lo
subs x7,x7,#1
b.pl .LP
b .L6
.Lo:
b.lo .Lp
mov x12,x0
mov x0,x1
mov x1,x12
mov x12,x3
mov x3,x4
mov x4,x12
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
cmp x13,x14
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
cmp x13,x14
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
cmp x13,x14
b.hs .LJ
add x0,x7,x20
ldadd x22,xzr,[x0]
adds x1,x0,x20
b.pl .Lc1_0
b .Lb1_0
.LJ:
ret
//@end
//@seg list_b1_p2
seg_list_b1_p2:
.Lb1:
.rept 32
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x20]
add x20,x20,#64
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
cmp x19,x21
b.lo .Lb1
ret
//@end
//@seg bcast_ls64
seg_bcast_ls64:
.Lbc64:
.rept 16
ld64b x0,[x19]
add x19,x19,#64
st64b x0,[x20]
add x20,x20,#64
.endr
cmp x19,x21
b.lo .Lbc64
ret
//@end
//@seg b1_row_sec
seg_b1_row_sec:
mov x23,x30
subs x21,x21,#32
b.lo .Lbrs_t
.Lbrs32:
.rept 32
ldp x15,x16,[x19],#16
add x15,x15,x24
add x16,x16,x24
blr x22
.endr
subs x21,x21,#32
b.hs .Lbrs32
.Lbrs_t:
add x21,x21,#32
cbz x21,.Lbrs_done
.Lbrs1:
ldp x15,x16,[x19],#16
add x15,x15,x24
add x16,x16,x24
blr x22
subs x21,x21,#1
b.ne .Lbrs1
.Lbrs_done:
ret x23
//@end
