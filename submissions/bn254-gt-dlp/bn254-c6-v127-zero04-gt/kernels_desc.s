.arch armv8.7-a+ls64
.text
//@seg d_pro
d_seg_pro:
.Ld_pro:
add x9,sp,#2880
stp x19,x20,[x9]
stp x21,x22,[x9,#16]
stp x23,x24,[x9,#32]
stp x25,x30,[x9,#48]
add x30,sp,#2624
b .Lde_11
//@end
.macro D_TOP k,x30o,spo,up
//@seg d_top_\k
d_seg_top_\k:
.Ldt_\k:
add x30,sp,#\x30o
ldr x0,[sp,#\spo]
ldp x1,x2,[x30,#96]
add x0,x0,#1
cmp x0,x1
b.gt \up
//@end
.endm
.macro D_BH k,spo
//@seg d_body_\k
d_seg_body_\k:
.Lde_\k:
ldr x3,[sp]
tbnz x3,#\k,.Ldx_\k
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
b.lo .Ldt_\k
msub x2,x8,x0,x7
.endm
.macro D_BT k,nxt,x30n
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
b.gt .Ldt_\k
stp x1,x2,[x30,#-160]
add x30,sp,#\x30n
b .Lde_\nxt
//@end
.endm
D_TOP 11,2624,120,.Ld_epi
D_BH 11,120
ldr x12,[x30,#176]
mneg x7,x12,x0
D_BT 11,10,2368
D_TOP 10,2368,112,.Ldt_11
D_BH 10,112
ldr x12,[sp,#120]
ldp x13,x14,[x30,#176]
mneg x7,x13,x0
msub x7,x14,x12,x7
D_BT 10,9,2112
D_TOP 9,2112,104,.Ldt_10
D_BH 9,104
ldp x12,x13,[sp,#112]
ldp x14,x15,[x30,#176]
mneg x7,x14,x0
msub x7,x15,x12,x7
ldr x14,[x30,#192]
msub x7,x14,x13,x7
D_BT 9,8,1856
D_TOP 8,1856,96,.Ldt_9
D_BH 8,96
ldp x12,x13,[sp,#104]
ldr x14,[sp,#120]
ldp x15,x19,[x30,#176]
mneg x7,x15,x0
msub x7,x19,x12,x7
ldp x15,x19,[x30,#192]
msub x7,x15,x13,x7
msub x7,x19,x14,x7
D_BT 8,7,1600
D_TOP 7,1600,88,.Ldt_8
D_BH 7,88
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
D_BT 7,6,1344
D_TOP 6,1344,80,.Ldt_7
D_BH 6,80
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
D_BT 6,5,1088
D_TOP 5,1088,72,.Ldt_6
D_BH 5,72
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
D_BT 5,4,832
.macro D_DOT8 dst,off
add x19,x30,#\off
ld64b x8,[x19]
mneg \dst,x8,x20
msub \dst,x9,x21,\dst
msub \dst,x10,x22,\dst
msub \dst,x11,x23,\dst
msub \dst,x12,x24,\dst
msub \dst,x13,x25,\dst
msub \dst,x14,x3,\dst
msub \dst,x15,x5,\dst
.endm
D_TOP 4,832,64,.Ldt_5
D_BH 4,64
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
b.gt .Ldt_4
stp x1,x2,[x30,#-224]
ldp x20,x21,[sp,#64]
ldp x22,x23,[sp,#80]
ldp x24,x25,[sp,#96]
ldp x3,x5,[sp,#112]
D_DOT8 x7,192
stp x6,x7,[x30,#-304]
add x30,sp,#512
D_DOT8 x7,192
D_DOT8 x4,256
stp x7,x4,[x30,#40]
b .Lde_3
//@end
//@seg d_body_3
d_seg_body_3:
.Lde_3:
ldr x3,[sp]
tbnz x3,#3,.Ldx_3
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
b.lo .Ldt_3
ldr x23,[x30,#64]
msub x2,x8,x0,x7
msub x7,x11,x0,x9
msub x4,x23,x0,x10
stp x6,x7,[sp,#144]
ldr x9,[x30,#72]
str x4,[sp,#184]
ldp x10,x11,[x30,#80]
ldp x20,x21,[x30,#128]
madd x10,x0,x20,x10
madd x11,x0,x21,x11
stp x10,x11,[sp,#272]
umulh x10,x6,x9
ldr x11,[x16,x10,lsl #3]
ldp x8,x9,[x30,#112]
add x22,x2,x9
sub x22,x22,x11
asr x22,x22,#32
add x1,x2,x8
add x1,x1,x11
asr x1,x1,#32
cmp x22,x1
b.gt .Ldt_3
stp x1,x2,[sp,#320]
add x17,sp,#128
add x12,sp,#192
add x14,sp,#256
ldp x13,x30,[sp,#32]
ldr x15,[sp,#48]
mov x1,#8
b .Lde_2
//@end
//@seg d_body_2
d_seg_body_2:
.Lde_2:
ld64b x4,[x17]
subs x3,x2,x22,lsl #32
cneg x3,x3,mi
subs x3,x3,x4
csel x3,x3,xzr,hi
lsr x3,x3,#13
mul x3,x3,x3
umulh x3,x3,x5
subs x19,x6,x3
b.lo .Ldt_2
msub x2,x8,x22,x7
msub x21,x10,x22,x11
umulh x7,x19,x9
ldr x0,[x16,x7,lsl #3]
ld64b x4,[x12]
add x3,x2,x4
sub x3,x3,x0
asr x3,x3,#32
add x5,x2,x5
add x5,x5,x0
asr x5,x5,#32
cmp x3,x5
b.gt .Ldt_2
sub x23,x5,x3
madd x7,x23,x6,x7
add x19,x19,x7,lsr #32
subs x5,x2,x3,lsl #32
cneg x4,x5,mi
lsr x4,x4,#13
mul x4,x4,x4
umulh x4,x4,x8
sub x19,x19,x4
sub x5,x10,x5,lsl #1
mul x7,x5,x9
smulh x8,x5,x9
extr x20,x8,x7,#32
ld64b x4,[x14]
msub x21,x29,x3,x21
add x21,x21,x10
madd x24,x22,x8,x6
madd x25,x22,x9,x7
madd x24,x3,x4,x24
madd x25,x3,x13,x25
//@end
//@seg d_k0_body
d_seg_k0_body:
.Ldk0_top:
tbnz x19,#63,.Ldk0_skip
umulh x8,x19,x30
ldr x8,[x16,x8,lsl #3]
sub x6,x21,x8
asr x6,x6,#32
add x7,x21,x11
add x7,x7,x8
asr x7,x7,#32
subs x0,x7,x6
b.lt .Ldk0_skip
madd x2,x6,x26,x24
madd x5,x6,x27,x25
sub x19,x19,x20
add x20,x20,x28
sub x21,x21,x29
add x24,x24,x4
add x25,x25,x13
subs x23,x23,#1
ldr x9,[x15,x0,lsl #3]
br x9
//@end
//@seg d_k0_skip
d_seg_k0_skip:
.Ldk0_skip:
sub x19,x19,x20
add x20,x20,x28
sub x21,x21,x29
add x24,x24,x4
add x25,x25,x13
subs x23,x23,#1
//@end
//@seg d_k0_back
d_seg_k0_back:
.Ldk0_back:
b.pl .Ldk0_top
//@end
//@seg d_top_2
d_seg_top_2:
.Ldt_2:
ldp x0,x2,[sp,#320]
add x22,x22,#1
cmp x22,x0
b.le .Lde_2
//@end
//@seg d_top_3
d_seg_top_3:
.Ldt_3:
add x30,sp,#512
ldr x0,[sp,#24]
ldp x1,x2,[x30,#96]
add x0,x0,#1
cmp x0,x1
b.gt .Ldt_4
b .Lde_3
//@end
.altmacro
.macro D_E9S n
.Ld_e9_\n:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
tbnz x0,#15,.Ld_e9_fl_\n
.Ld_e9_ct_\n:
add x2,x2,x26
add x5,x5,x27
.endm
.macro D_E9C n
.Ld_e9_fl_\n:
adr x9,.Ld_e9_ct_\n
b .Ld_e9_fl
.endm
//@seg d_e9
d_seg_e9:
.set _de9,255
.rept 255
D_E9S %_de9
.set _de9,_de9 - 1
.endr
.Ld_e9_0:
ldadd x1,x0,[x2]
ldr x3,[x5]
str x3,[x0]
tbnz x0,#15,.Ld_e9_fl_0
.Ld_e9_ct_0:
b.pl .Ldk0_top
b .Ldt_2
//@end
//@seg d_e9_cold
.set _de9,255
.rept 256
D_E9C %_de9
.set _de9,_de9 - 1
.endr
//@end
.noaltmacro
//@seg d_e9_fl
.Ld_e9_fl:
sub x3,x0,#8,lsl #12
ldr x7,[x3]
cbz x7,.Ld_e9_dum
mov x7,#4089
ldr x8,[sp,#480]
str x7,[x3,#8]
str x8,[x3,#16]
ldr x7,[sp,#416]
ldr x8,[sp,#488]
str x3,[x8]
add x8,x8,#8
str x8,[sp,#488]
str x2,[x7]
add x0,x7,#64
str x0,[x2]
add x7,x7,#16,lsl #12
str x7,[sp,#416]
br x9
.Ld_e9_dum:
add x0,x3,#64
str x0,[x2]
br x9
//@end
//@seg d_epi
.Ldx_11:
.Ldx_10:
.Ldx_9:
.Ldx_8:
.Ldx_7:
.Ldx_6:
.Ldx_5:
.Ldx_4:
.Ldx_3:
d_seg_epi:
.Ld_epi:
add x9,sp,#2880
ldp x19,x20,[x9]
ldp x21,x22,[x9,#16]
ldp x23,x24,[x9,#32]
ldp x25,x30,[x9,#48]
.Ld_done:
ret
//@end
